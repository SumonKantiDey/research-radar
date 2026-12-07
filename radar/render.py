"""Turn data/days/*.json into markdown digests and a one-page GitHub Pages site (docs/).

Site layout (everything happens on one page, no navigation):
  docs/index.html          the app: day picker, topic folders, papers that expand in place
  docs/data/index.json     list of days and topic folders
  docs/data/<date>.json    one day's papers (with topic folders and relevance label)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import yaml

from radar import topics as T


def _authors(p: dict, n: int = 4) -> str:
    a = [x for x in p.get("authors") or [] if x]
    return ", ".join(a[:n]) + (" et al." if len(a) > n else "")


def _snippet(text: str, n: int = 420) -> str:
    text = text or ""
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + " …"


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


# ----------------------------------------------------------------- one-page site

APP = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Research Radar</title><link rel="icon" href="data:,">
<style>
:root{--fg:#1b1f2a;--muted:#6b7280;--line:#e5e7eb;--accent:#2b59c3;--bar:#1f3b7a;--bg:#f2f2ee;--card:#fff;--soft:#f5f7fc}
@media (prefers-color-scheme:dark){:root{--fg:#e7e9ee;--muted:#9aa2b1;--line:#2a2f3a;--accent:#8fb0ff;--bar:#1a2a50;--bg:#0d0f13;--card:#171a21;--soft:#1c2130}}
*{box-sizing:border-box}
body{margin:0;font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--fg);background:var(--bg)}
.wrap{max-width:920px;margin:0 auto;background:var(--card);min-height:100vh}
header{background:var(--bar);color:#fff;padding:10px 16px;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
header b{font-size:1.05rem;margin-right:auto}
select,button{font:inherit;border-radius:6px;border:1px solid var(--line);padding:5px 8px;background:var(--card);color:var(--fg);cursor:pointer}
header select{border:0}
main{padding:12px 16px 48px}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.stats{display:flex;gap:10px;align-items:center;flex-wrap:wrap;color:var(--muted);font-size:.9rem;margin:2px 0 12px}
.stats label{display:flex;gap:6px;align-items:center;cursor:pointer;color:var(--fg)}
.rel{display:inline-block;font-size:.68rem;font-weight:700;border-radius:4px;padding:1px 6px;letter-spacing:.03em;min-width:58px;text-align:center}
.rel.High{background:#1f8a4c;color:#fff}.rel.Medium{background:#e0a526;color:#1b1f2a}.rel.Low{background:var(--line);color:var(--muted)}
details.folder{border:1px solid var(--line);border-radius:10px;margin:0 0 10px;overflow:hidden}
details.folder>summary{list-style:none;cursor:pointer;padding:10px 14px;display:flex;gap:10px;align-items:center;background:var(--soft)}
details.folder>summary::-webkit-details-marker{display:none}
details.folder>summary:before{content:"▸";color:var(--muted);transition:transform .15s}
details.folder[open]>summary:before{transform:rotate(90deg)}
.fname{font-weight:700}.fcount{color:var(--muted);font-size:.85rem;margin-left:auto;white-space:nowrap}
.plist{padding:4px 8px 8px}
details.paper{border-bottom:1px solid var(--line)}
details.paper:last-child{border-bottom:0}
details.paper>summary{list-style:none;cursor:pointer;padding:8px 6px;display:grid;grid-template-columns:auto 1fr;gap:4px 10px;align-items:baseline}
details.paper>summary::-webkit-details-marker{display:none}
details.paper>summary:hover{background:var(--soft)}
.ptitle{font-weight:500}.pmeta{grid-column:2;color:var(--muted);font-size:.78rem}
.pbody{padding:4px 8px 14px 82px}
.pbody h4{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:10px 0 2px}
.pbody p{margin:0}
.why{border-left:3px solid var(--accent);padding-left:10px}
.btns{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.btn{border:1px solid var(--line);border-radius:6px;padding:4px 10px;font-size:.85rem}
.btn.primary{background:var(--accent);color:#fff;border-color:var(--accent)}
.abs summary{cursor:pointer;color:var(--accent);font-size:.85rem;margin-top:10px}
.abs p{font-size:.9rem;color:var(--muted);margin-top:4px}
.empty{color:var(--muted);padding:20px 0}
@media (max-width:600px){.pbody{padding-left:8px}}
</style></head><body><div class="wrap">
<header><b>Research Radar</b><select id="day" aria-label="Day"></select></header>
<main>
<div class="stats"><span id="summary"></span>
<label><input type="checkbox" id="all"> show all papers, including LOW</label>
<button id="expand">Open all folders</button></div>
<div id="folders"></div>
</main></div>
<script>
const $=s=>document.querySelector(s), esc=s=>(s||"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let IDX, DAY;
const ORDER={High:0,Medium:1,Low:2};
function pretty(d){const x=new Date(d+"T12:00:00");return x.toLocaleDateString(undefined,{weekday:"short",month:"short",day:"numeric",year:"numeric"})}
function paper(p){
  const meta=[p.authors,p.venue,p.date].filter(Boolean).map(esc).join(" · ");
  const btn=[];
  if(p.pdf)btn.push(`<a class="btn primary" target="_blank" rel="noopener" href="${esc(p.pdf)}">PDF</a>`);
  btn.push(`<a class="btn${p.pdf?"":" primary"}" target="_blank" rel="noopener" href="${esc(p.url)}">Source</a>`);
  btn.push(`<a class="btn" target="_blank" rel="noopener" href="https://scholar.google.com/scholar?q=${encodeURIComponent(p.title)}">Scholar</a>`);
  return `<details class="paper"><summary><span class="rel ${p.rel}">${p.rel.toUpperCase()}</span><span class="ptitle">${esc(p.title)}</span><span class="pmeta">${meta}</span></summary>
  <div class="pbody">${p.summary?`<h4>${p.by==="claude"?"Summary":"Summary (from the abstract)"}</h4><p>${esc(p.summary)}</p>`:""}
  ${p.why?`<h4>Why it matters for your benchmarking</h4><p class="why">${esc(p.why)}</p>`:""}
  <div class="btns">${btn.join("")}</div>
  ${p.abstract?`<details class="abs"><summary>Full abstract</summary><p>${esc(p.abstract)}</p></details>`:""}</div></details>`;
}
function draw(){
  const all=$("#all").checked, cap=IDX.show_top;
  const ps=DAY.papers.slice().sort((a,b)=>ORDER[a.rel]-ORDER[b.rel]||b.score-a.score);
  const top=new Set(ps.filter(p=>p.rel!=="Low").slice(0,cap).map(p=>p.i));
  const shown=all?ps:ps.filter(p=>top.has(p.i));
  const hi=ps.filter(p=>p.rel==="High").length, md=ps.filter(p=>p.rel==="Medium").length;
  $("#summary").textContent=all?`Showing all ${ps.length} papers (${hi} high, ${md} medium).`
    :`Showing the top ${shown.length} of ${ps.length} papers (${hi} high, ${md} medium).`;
  const open=new Set([...document.querySelectorAll("details.folder[open]")].map(d=>d.dataset.slug));
  let html="";
  for(const t of IDX.topics){
    const fp=shown.filter(p=>p.topics.includes(t.slug));
    if(!fp.length)continue;
    const fh=fp.filter(p=>p.rel==="High").length;
    html+=`<details class="folder" data-slug="${t.slug}"${open.has(t.slug)?" open":""}><summary><span class="fname">📁 ${esc(t.name)}</span>
      <span class="fcount">${fp.length} paper${fp.length>1?"s":""}${fh?` · <span class="rel High">${fh} HIGH</span>`:""}</span></summary>
      <div class="plist">${fp.map(paper).join("")}</div></details>`;
  }
  $("#folders").innerHTML=html||`<p class="empty">No papers to show for this day${all?"":". Tick “show all” to see LOW ones"}.</p>`;
}
async function load(date){
  DAY=await (await fetch(`data/${date}.json`)).json();
  DAY.papers.forEach((p,i)=>p.i=i);
  history.replaceState(null,"",`#${date}`);
  draw();
}
(async()=>{
  IDX=await (await fetch("data/index.json")).json();
  const sel=$("#day");
  sel.innerHTML=IDX.days.map(d=>`<option value="${d.date}">${pretty(d.date)} · ${d.high} high / ${d.n}</option>`).join("");
  const want=location.hash.slice(1); if(IDX.days.some(d=>d.date===want))sel.value=want;
  sel.onchange=()=>load(sel.value);
  $("#all").onchange=draw;
  $("#expand").onclick=()=>{const f=[...document.querySelectorAll("details.folder")];const o=!f.every(d=>d.open);f.forEach(d=>d.open=o);$("#expand").textContent=o?"Close all folders":"Open all folders"};
  if(IDX.days.length)load(sel.value);else $("#folders").innerHTML='<p class="empty">No digests yet.</p>';
})();
</script></body></html>"""


def _web_paper(p: dict) -> dict:
    return {"title": p["title"], "url": p["url"], "pdf": p.get("pdf", ""), "authors": _authors(p),
            "venue": p.get("venue", ""), "date": p.get("date", ""), "score": p["score"],
            "summary": p.get("summary", ""), "why": p.get("why", ""), "by": p.get("summary_by", ""),
            "abstract": p.get("abstract", ""), "rel": p["_rel"], "topics": p["_topics"]}


def write_all(root: Path) -> None:
    cfg = yaml.safe_load((root / "config.yaml").read_text())
    tlist = T.topic_list(cfg)
    day_files = sorted((root / "data" / "days").glob("*.json"), reverse=True)
    days = [json.loads(f.read_text()) for f in day_files]
    for d in days:
        for p in d["papers"]:
            p["_topics"] = T.assign(p, cfg)
            p["_rel"] = T.relevance(p, cfg)

    docs = root / "docs"
    docs.mkdir(exist_ok=True)
    for old in docs.iterdir():  # remove older multi-page layouts
        if old.is_dir() and old.name != "data":
            shutil.rmtree(old)
    (docs / ".nojekyll").write_text("")
    (docs / "index.html").write_text(APP)
    data = docs / "data"
    data.mkdir(exist_ok=True)
    index = {"show_top": int(cfg.get("show_top", 15)),
             "topics": [{"name": t["name"], "slug": t["slug"]} for t in tlist],
             "days": [{"date": d["date"], "n": len(d["papers"]),
                       "high": sum(p["_rel"] == "High" for p in d["papers"])} for d in days]}
    (data / "index.json").write_text(json.dumps(index))
    for d in days:
        (data / f"{d['date']}.json").write_text(
            json.dumps({"date": d["date"], "papers": [_web_paper(p) for p in d["papers"]]}))

    (root / "digests").mkdir(exist_ok=True)
    if days:
        (root / "LATEST.md").write_text(markdown(days[0]))
    for d in days:
        (root / "digests" / f"{d['date']}.md").write_text(markdown(d))
