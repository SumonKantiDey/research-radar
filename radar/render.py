"""Turn data/days/*.json into markdown digests and a static GitHub Pages site (docs/).

Site layout:
  docs/index.html            archive: one row per day
  docs/<date>/index.html     that day's topic folders
  docs/<date>/<slug>.html    one folder: compact ranked list of papers
  docs/<date>/<n>.html       one paper: relevance, summary, why it matters, abstract, links
"""
from __future__ import annotations

import datetime as dt
import html
import json
import shutil
from pathlib import Path
from urllib.parse import quote_plus, urlparse

import yaml

from radar import topics as T

e = html.escape


def _authors(p: dict, n: int = 4) -> str:
    a = [x for x in p.get("authors") or [] if x]
    return ", ".join(a[:n]) + (" et al." if len(a) > n else "")


def _snippet(text: str, n: int = 420) -> str:
    text = text or ""
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + " …"


def _domain(url: str) -> str:
    d = urlparse(url or "").netloc
    return d[4:] if d.startswith("www.") else d


def _pretty_date(iso: str) -> str:
    try:
        d = dt.date.fromisoformat(iso)
        return f"{d:%a}, {d:%b} {d.day} {d.year}"
    except ValueError:
        return iso


# ----------------------------------------------------------------- markdown

def markdown(day: dict) -> str:
    lines = [f"# Research Radar: {day['date']}", ""]
    papers = day["papers"]
    if not papers:
        lines.append("_No new relevant papers today._")
    else:
        lines += [f"{len(papers)} new papers, most relevant first.", ""]
        for i, p in enumerate(papers, 1):
            rel = f"[{p['_rel']}] " if p.get("_rel") else ""
            lines.append(f"### {i}. {rel}[{p['title']}]({p['url']})")
            meta = " · ".join(x for x in [_authors(p), p.get("venue"), p.get("date")] if x)
            lines.append(f"{meta}  ")
            links = f" · [PDF]({p['pdf']})" if p.get("pdf") else ""
            lines.append(f"Score {p['score']} · matched: {', '.join(p['matched'][:8])} · via {', '.join(p['sources'])}{links}")
            if p.get("summary"):
                lines += ["", f"**Summary:** {p['summary']}"]
            elif p.get("abstract"):
                lines += ["", f"> {_snippet(p['abstract'])}"]
            if p.get("why"):
                lines += ["", f"**Why it matters for your benchmarking:** {p['why']}"]
            lines.append("")
    return "\n".join(lines) + "\n"


# ----------------------------------------------------------------- html

CSS = """
:root{--fg:#1b1f2a;--muted:#6b7280;--line:#e5e7eb;--accent:#2b59c3;--bar:#1f3b7a;--bg:#f2f2ee;--card:#fff}
@media (prefers-color-scheme:dark){:root{--fg:#e7e9ee;--muted:#9aa2b1;--line:#2a2f3a;--accent:#8fb0ff;--bar:#1a2a50;--bg:#0d0f13;--card:#171a21}}
*{box-sizing:border-box}
body{margin:0;font:15px/1.45 Verdana,Geneva,system-ui,sans-serif;color:var(--fg);background:var(--bg)}
.wrap{max-width:900px;margin:0 auto;background:var(--card);min-height:100vh}
header{background:var(--bar);color:#fff;padding:8px 14px;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
header a{color:#fff;text-decoration:none}header .brand{font-weight:700}
header .crumb{opacity:.85;font-size:.9rem}
main{padding:10px 14px 40px}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
ol.list{margin:0;padding:0 0 0 2.4em}
ol.list li{padding:6px 0 7px}
ol.list li::marker{color:var(--muted)}
.t{color:var(--fg);font-size:1rem}.t:visited{color:var(--muted)}
.dom{color:var(--muted);font-size:.8rem}
.sub{color:var(--muted);font-size:.78rem;margin-top:2px}
.sub a{color:var(--muted)}
table.days{border-collapse:collapse;width:100%}
table.days td{padding:9px 6px;border-bottom:1px solid var(--line);vertical-align:top}
table.days .d{white-space:nowrap;font-weight:600}
table.days .n{white-space:nowrap;color:var(--muted);text-align:right}
table.days .top{color:var(--muted);font-size:.85rem}
h1{font-size:1.25rem;line-height:1.35;margin:10px 0 6px}
.meta{color:var(--muted);font-size:.85rem;margin-bottom:12px}
.btns{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0 18px}
.btn{border:1px solid var(--line);border-radius:6px;padding:6px 12px;font-size:.9rem}
.btn.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
section{margin:0 0 18px}section h2{font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:0 0 4px}
.why{border-left:3px solid var(--accent);padding-left:10px}
.tag{display:inline-block;font-size:.75rem;border:1px solid var(--line);border-radius:999px;padding:1px 8px;margin:2px 4px 0 0;color:var(--muted)}
nav.pn{display:flex;justify-content:space-between;border-top:1px solid var(--line);padding-top:10px;margin-top:24px;font-size:.9rem}
.rel{display:inline-block;font-size:.72rem;font-weight:700;border-radius:4px;padding:1px 7px;letter-spacing:.03em;vertical-align:1px}
.rel.High{background:#1f8a4c;color:#fff}.rel.Medium{background:#d89b1d;color:#1b1f2a}.rel.Low{background:var(--line);color:var(--muted)}
.folders{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px;margin-top:8px}
.folder{display:block;border:1px solid var(--line);border-radius:10px;padding:12px 14px;color:var(--fg)}
.folder:hover{border-color:var(--accent);text-decoration:none}
.folder .fn{font-weight:700;font-size:1rem}.folder .fn:before{content:"\1F4C1  "}
.folder .fc{color:var(--muted);font-size:.82rem;margin:2px 0 6px}
.folder .ft{font-size:.8rem;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.folder.empty{opacity:.5}
.decide{background:color-mix(in srgb,var(--accent) 7%,var(--card));border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin:12px 0}
.decide p{margin:4px 0 10px;font-size:1rem}.decide .why{font-size:1rem}
details summary{cursor:pointer;color:var(--accent);margin-bottom:6px}
input{width:100%;padding:8px 10px;border:1px solid var(--line);border-radius:6px;background:transparent;color:var(--fg);font:inherit;margin:4px 0 10px}
"""

FILTER_JS = """<script>const q=document.getElementById('q');q&&q.addEventListener('input',()=>{const v=q.value.toLowerCase();
document.querySelectorAll('[data-f]').forEach(r=>{r.style.display=r.textContent.toLowerCase().includes(v)?'':'none'})})</script>"""


def _shell(title: str, crumb: str, body: str, root: str) -> str:
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><style>{CSS}</style></head><body><div class="wrap">
<header><a class="brand" href="{root}index.html">Research Radar</a><span class="crumb">{crumb}</span></header>
<main>{body}</main></div>{FILTER_JS}</body></html>"""


def archive_page(days: list[dict]) -> str:
    rows = []
    for d in days:
        n = len(d["papers"])
        top = e(d["papers"][0]["title"]) if n else "No new papers"
        rows.append(f'<tr data-f><td class="d"><a href="{d["date"]}/index.html">{_pretty_date(d["date"])}</a></td>'
                    f'<td class="top">Top: {top}</td><td class="n">{n} papers'
                    + (f' · <span class="rel High">{sum(p["_rel"] == "High" for p in d["papers"])} HIGH</span>' if n else "")
                    + '</td></tr>')
    body = ('<input id="q" placeholder="Filter days…">'
            f'<table class="days">{"".join(rows) or "<tr><td>No digests yet.</td></tr>"}</table>')
    return _shell("Research Radar", "daily papers · trustworthy health conversational AI", body, "")


def _pnav(older: str | None, newer: str | None, mid: str) -> str:
    return ('<nav class="pn">'
            + (f'<a href="../{older}/index.html">← {older}</a>' if older else "<span></span>")
            + mid
            + (f'<a href="../{newer}/index.html">{newer} →</a>' if newer else "<span></span>")
            + "</nav>")


def _order(p: dict) -> tuple:
    return ({"High": 0, "Medium": 1}.get(p["_rel"], 2), -p["score"])


def day_page(d: dict, tlist: list[dict], older: str | None, newer: str | None) -> str:
    cards = []
    for tp in tlist:
        ps = sorted((p for p in d["papers"] if tp["slug"] in p["_topics"]), key=_order)
        if not ps and tp["slug"] == "other":
            continue
        hi = sum(p["_rel"] == "High" for p in ps)
        tops = "".join(f'<div class="ft">· {e(p["title"])}</div>' for p in ps[:2])
        cls = "folder" + ("" if ps else " empty")
        cards.append(f'<a class="{cls}" data-f href="{tp["slug"]}.html"><div class="fn">{e(tp["name"])}</div>'
                     f'<div class="fc">{len(ps)} papers' + (f' · <span class="rel High">{hi} HIGH</span>' if hi else "")
                     + f'</div>{tops}</a>')
    hi_all = sum(p["_rel"] == "High" for p in d["papers"])
    intro = (f'<p class="meta">{len(d["papers"])} new papers · {hi_all} marked '
             f'<span class="rel High">HIGH</span> relevance. A paper can sit in more than one folder.</p>')
    body = intro + f'<div class="folders">{"".join(cards)}</div>' + _pnav(older, newer, '<a href="../index.html">all days</a>')
    return _shell(f"Research Radar · {d['date']}", f'› {_pretty_date(d["date"])}', body, "../")


def topic_page(d: dict, tp: dict) -> str:
    ps = sorted(((i, p) for i, p in enumerate(d["papers"], 1) if tp["slug"] in p["_topics"]),
                key=lambda ip: _order(ip[1]))
    items = []
    for i, p in ps:
        sub = " · ".join(x for x in [f'{p["score"]} pts', e(_authors(p, 2)), e(p.get("venue") or "")] if x)
        pdf = f' · <a href="{e(p["pdf"])}" target="_blank" rel="noopener">pdf</a>' if p.get("pdf") else ""
        items.append(
            f'<li data-f><span class="rel {p["_rel"]}">{p["_rel"].upper()}</span> '
            f'<a class="t" href="{i}.html">{e(p["title"])}</a> '
            f'<span class="dom">({e(_domain(p["url"]))})</span>'
            f'<div class="sub">{sub} · <a href="{i}.html">summary</a>{pdf}</div></li>')
    body = ('<input id="q" placeholder="Filter these papers…">'
            + (f'<ol class="list">{"".join(items)}</ol>' if items else "<p>No papers in this folder today.</p>")
            + '<nav class="pn"><a href="index.html">← all folders</a><span></span></nav>')
    crumb = f'› <a href="index.html">{_pretty_date(d["date"])}</a> › {e(tp["name"])}'
    return _shell(f"{tp['name']} · {d['date']}", crumb, body, "../")


def paper_page(d: dict, i: int, tnames: dict) -> str:
    p = d["papers"][i - 1]
    n = len(d["papers"])
    meta = " · ".join(e(x) for x in [_authors(p, 8), p.get("venue") or "", p.get("date") or ""] if x)
    btns = []
    if p.get("pdf"):
        btns.append(f'<a class="btn primary" href="{e(p["pdf"])}" target="_blank" rel="noopener">Open PDF</a>')
    btns.append(f'<a class="btn{"" if p.get("pdf") else " primary"}" href="{e(p["url"])}" target="_blank" rel="noopener">Source page</a>')
    if p.get("doi") and "doi.org" not in (p.get("url") or ""):
        btns.append(f'<a class="btn" href="https://doi.org/{e(p["doi"])}" target="_blank" rel="noopener">DOI</a>')
    btns.append(f'<a class="btn" href="https://scholar.google.com/scholar?q={quote_plus(p["title"])}" '
                f'target="_blank" rel="noopener">Google Scholar</a>')
    rel = p["_rel"]
    label = "Summary" if p.get("summary_by") == "claude" else "Summary (from the abstract)"
    decide = (f'<div class="decide"><span class="rel {rel}">{rel.upper()} RELEVANCE</span>'
              + (f'<h2 style="margin-top:10px">{label}</h2><p>{e(p["summary"])}</p>' if p.get("summary") else "")
              + (f'<h2>Why it matters for your benchmarking</h2><p class="why">{e(p["why"])}</p>' if p.get("why") else "")
              + "</div>")
    secs = []
    if p.get("abstract"):
        secs.append(f"<section><details><summary>Full abstract</summary><p>{e(p['abstract'])}</p></details></section>")
    chips = "".join(f'<a class="tag" href="{sl}.html">{e(tnames.get(sl, sl))}</a>' for sl in p["_topics"])
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in p.get("matched", []))
    secs.append(f"<section><h2>Folders</h2>{chips}</section>")
    secs.append(f"<section><h2>Why it was picked</h2><p>Score {p['score']} · found via {e(', '.join(p['sources']))}</p>{tags}</section>")
    nav = ('<nav class="pn">'
           + (f'<a href="{i-1}.html">← previous</a>' if i > 1 else "<span></span>")
           + '<a href="index.html">all folders</a>'
           + (f'<a href="{i+1}.html">next →</a>' if i < n else "<span></span>")
           + "</nav>")
    body = (f'<h1>{e(p["title"])}</h1><div class="meta">{meta}</div>'
            f'{decide}<div class="btns">{"".join(btns)}</div>{"".join(secs)}{nav}')
    first = p["_topics"][0]
    crumb = (f'› <a href="index.html">{_pretty_date(d["date"])}</a> › '
             f'<a href="{first}.html">{e(tnames.get(first, first))}</a>')
    return _shell(p["title"], crumb, body, "../")


def write_all(root: Path) -> None:
    cfg = yaml.safe_load((root / "config.yaml").read_text())
    tlist = T.topic_list(cfg)
    tnames = {tp["slug"]: tp["name"] for tp in tlist}
    day_files = sorted((root / "data" / "days").glob("*.json"), reverse=True)
    days = [json.loads(f.read_text()) for f in day_files]
    for d in days:
        for p in d["papers"]:
            p["_topics"] = T.assign(p, cfg)
            p["_rel"] = T.relevance(p, cfg)
    docs = root / "docs"
    if (docs / "days").exists():  # old layout
        shutil.rmtree(docs / "days")
    docs.mkdir(exist_ok=True)
    (docs / ".nojekyll").write_text("")
    (docs / "index.html").write_text(archive_page(days))
    (root / "digests").mkdir(exist_ok=True)
    if days:
        (root / "LATEST.md").write_text(markdown(days[0]))
    for k, d in enumerate(days):
        newer = days[k - 1]["date"] if k > 0 else None
        older = days[k + 1]["date"] if k + 1 < len(days) else None
        ddir = docs / d["date"]
        if ddir.exists():
            shutil.rmtree(ddir)
        ddir.mkdir()
        (ddir / "index.html").write_text(day_page(d, tlist, older, newer))
        for tp in tlist:
            (ddir / f"{tp['slug']}.html").write_text(topic_page(d, tp))
        for i in range(1, len(d["papers"]) + 1):
            (ddir / f"{i}.html").write_text(paper_page(d, i, tnames))
        (root / "digests" / f"{d['date']}.md").write_text(markdown(d))
