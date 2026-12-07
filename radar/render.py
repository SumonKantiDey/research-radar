"""Turn data/days/*.json into markdown digests and a static GitHub Pages site (docs/)."""
from __future__ import annotations

import html
import json
from pathlib import Path


def _authors(p: dict, n: int = 4) -> str:
    a = [x for x in p.get("authors") or [] if x]
    return ", ".join(a[:n]) + (" et al." if len(a) > n else "")


def _snippet(text: str, n: int = 420) -> str:
    text = text or ""
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + " …"


def markdown(day: dict) -> str:
    lines = [f"# Research Radar: {day['date']}", ""]
    papers = day["papers"]
    if not papers:
        lines.append("_No new relevant papers today._")
    else:
        lines.append(f"{len(papers)} new papers, most relevant first.")
        lines.append("")
        for i, p in enumerate(papers, 1):
            lines.append(f"### {i}. [{p['title']}]({p['url']})")
            meta = " · ".join(x for x in [_authors(p), p.get("venue"), p.get("date")] if x)
            lines.append(f"{meta}  ")
            lines.append(f"Score {p['score']} · matched: {', '.join(p['matched'][:8])} · via {', '.join(p['sources'])}")
            if p.get("summary"):
                lines += ["", f"**Summary:** {p['summary']}"]
            elif p.get("abstract"):
                lines += ["", f"> {_snippet(p['abstract'])}"]
            if p.get("why"):
                lines += ["", f"**Why it matters for your benchmarking:** {p['why']}"]
            lines.append("")
    return "\n".join(lines) + "\n"


CSS = """
:root{--fg:#1d2433;--muted:#5b6476;--line:#e3e6ec;--accent:#2f5fd0;--bg:#fbfbfd}
@media (prefers-color-scheme:dark){:root{--fg:#e6e8ee;--muted:#9aa3b5;--line:#2a3040;--accent:#7ea2ff;--bg:#12151c}}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--fg);background:var(--bg)}
main{max-width:860px;margin:0 auto;padding:32px 20px 64px}
h1{font-size:1.7rem;margin:0 0 4px}.sub{color:var(--muted);margin:0 0 24px}
input{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:transparent;color:var(--fg);font:inherit;margin-bottom:20px}
article{border-top:1px solid var(--line);padding:18px 0}
article h2{font-size:1.06rem;margin:0 0 4px;line-height:1.35}a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.meta{color:var(--muted);font-size:.88rem}.abs{margin:8px 0 6px;font-size:.95rem}
.tag{display:inline-block;font-size:.75rem;border:1px solid var(--line);border-radius:999px;padding:1px 8px;margin:2px 4px 0 0;color:var(--muted)}
.why{margin:4px 0 6px;font-size:.92rem;border-left:3px solid var(--accent);padding-left:10px}
details{font-size:.88rem;color:var(--muted);margin-bottom:4px}
.score{float:right;font-variant-numeric:tabular-nums;color:var(--muted);font-size:.85rem}
nav.archive{margin-top:40px;border-top:1px solid var(--line);padding-top:16px;font-size:.92rem}
nav.archive a{margin-right:12px;white-space:nowrap}
"""

JS = """
const q=document.getElementById('q');if(q){q.addEventListener('input',()=>{const v=q.value.toLowerCase();
document.querySelectorAll('article').forEach(a=>{a.style.display=a.textContent.toLowerCase().includes(v)?'':'none'})})}
"""


def page(day: dict, archive: list[str], is_index: bool) -> str:
    e = html.escape
    arts = []
    for p in day["papers"]:
        meta = " · ".join(e(x) for x in [_authors(p), p.get("venue") or "", p.get("date") or ""] if x)
        tags = "".join(f'<span class="tag">{e(t)}</span>' for t in p["matched"][:8])
        arts.append(
            f'<article><span class="score">{p["score"]}</span>'
            f'<h2><a href="{e(p["url"])}" target="_blank" rel="noopener">{e(p["title"])}</a></h2>'
            f'<div class="meta">{meta} · via {e(", ".join(p["sources"]))}</div>'
            f'<p class="abs">{e(p.get("summary") or _snippet(p.get("abstract", "")))}</p>'
            + (f'<p class="why"><strong>Why it matters:</strong> {e(p["why"])}</p>' if p.get("why") else "")
            + (f'<details><summary>Abstract</summary><p class="abs">{e(p["abstract"])}</p></details>'
               if p.get("summary") and p.get("abstract") else "")
            + f'{tags}</article>')
    body = "\n".join(arts) or "<p>No new relevant papers today.</p>"
    prefix = "days/" if is_index else ""
    links = " ".join(f'<a href="{prefix}{d}.html">{d}</a>' for d in archive[:60])
    home = "" if is_index else '<a href="../index.html">← Latest</a>'
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Research Radar · {day['date']}</title><style>{CSS}</style></head><body><main>
{home}<h1>Research Radar</h1>
<p class="sub">{day['date']} · {len(day['papers'])} new papers on trustworthy conversational AI for sensitive health contexts</p>
<input id="q" placeholder="Filter these papers…">
{body}
<nav class="archive"><strong>Past days:</strong> {links}</nav>
</main><script>{JS}</script></body></html>"""


def write_all(root: Path) -> None:
    day_files = sorted((root / "data" / "days").glob("*.json"), reverse=True)
    days = [json.loads(f.read_text()) for f in day_files]
    archive = [d["date"] for d in days]
    (root / "digests").mkdir(exist_ok=True)
    (root / "docs" / "days").mkdir(parents=True, exist_ok=True)
    (root / "docs" / ".nojekyll").write_text("")
    for d in days[:1] if days else []:
        md = markdown(d)
        (root / "digests" / f"{d['date']}.md").write_text(md)
        (root / "LATEST.md").write_text(md)
        (root / "docs" / "index.html").write_text(page(d, archive, True))
    for d in days:
        (root / "docs" / "days" / f"{d['date']}.html").write_text(page(d, archive, False))
        md_path = root / "digests" / f"{d['date']}.md"
        if not md_path.exists():
            md_path.write_text(markdown(d))
