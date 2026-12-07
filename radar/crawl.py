"""Research Radar: daily crawler for new papers.

Run:  python -m radar.crawl            (uses config.yaml, writes digest + site)
      python -m radar.crawl --dry-run  (prints results, writes nothing)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

import requests
import yaml

from radar import render, summarize

ROOT = Path(__file__).resolve().parent.parent
UA = "research-radar/1.0 (daily paper digest; GitHub Actions)"
SESSION = requests.Session()
SESSION.headers["User-Agent"] = UA


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


_FAILS: dict[str, int] = {}


def get(url: str, params: dict | None = None, headers: dict | None = None, tries: int = 3):
    """GET with polite retry on rate limits and transient errors. Returns Response or None.

    After 3 failed calls in a row to the same host, that host is skipped for the rest
    of the run, so one rate-limited source can't stall the whole digest.
    """
    host = url.split("/")[2]
    if _FAILS.get(host, 0) >= 3:
        return None
    r = _get(url, params, headers, tries)
    _FAILS[host] = 0 if r is not None else _FAILS.get(host, 0) + 1
    if _FAILS[host] == 3:
        log(f"  ! {host} keeps failing; skipping it for the rest of this run")
    return r


def _get(url, params, headers, tries):
    for attempt in range(tries):
        try:
            r = SESSION.get(url, params=params, headers=headers, timeout=40)
            if r.status_code == 200:
                return r
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(5 * (attempt + 1))
                continue
            log(f"  ! {url} -> HTTP {r.status_code}")
            return None
        except requests.RequestException as e:
            log(f"  ! {url} -> {e}")
            time.sleep(3 * (attempt + 1))
    return None


# ----------------------------------------------------------------- sources

def _paper(**kw) -> dict:
    base = dict(title="", abstract="", authors=[], date="", venue="", url="",
                doi="", arxiv_id="", pdf="", source="")
    base.update(kw)
    base["title"] = re.sub(r"\s+", " ", base["title"] or "").strip()
    base["abstract"] = re.sub(r"\s+", " ", base["abstract"] or "").strip()
    return base


def fetch_arxiv(queries, since: dt.date, cats) -> list[dict]:
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    cat_q = " OR ".join(f"cat:{c}" for c in cats)
    start = since.strftime("%Y%m%d") + "0000"
    end = (dt.date.today() + dt.timedelta(days=1)).strftime("%Y%m%d") + "0000"
    # arXiv is slow, so several queries are OR-ed into one request.
    for b in range(0, len(queries), 6):
        clauses = []
        for q in queries[b:b + 6]:
            words = " AND ".join(f'all:"{w}"' if " " in w else f"all:{w}" for w in _split(q))
            clauses.append(f"({words})")
        search = f"({' OR '.join(clauses)}) AND ({cat_q}) AND submittedDate:[{start} TO {end}]"
        r = get("https://export.arxiv.org/api/query",
                {"search_query": search, "max_results": 200,
                 "sortBy": "submittedDate", "sortOrder": "descending"})
        time.sleep(3)  # arXiv asks for 3s between calls
        if not r:
            continue
        root = ET.fromstring(r.content)
        for e in root.findall("a:entry", ns):
            aid = (e.findtext("a:id", "", ns) or "").rsplit("/", 1)[-1]
            aid = re.sub(r"v\d+$", "", aid)
            out.append(_paper(
                title=e.findtext("a:title", "", ns),
                abstract=e.findtext("a:summary", "", ns),
                authors=[a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)],
                date=(e.findtext("a:published", "", ns) or "")[:10],
                venue="arXiv", url=f"https://arxiv.org/abs/{aid}", arxiv_id=aid,
                pdf=f"https://arxiv.org/pdf/{aid}",
                source="arXiv"))
    return out


def _split(q: str) -> list[str]:
    stop = {"and", "of", "the", "a", "for", "in", "on"}
    return [w for w in re.findall(r"[\w\-]+", q) if w.lower() not in stop]


def fetch_semantic_scholar(queries, since: dt.date) -> list[dict]:
    out = []
    key = os.environ.get("S2_API_KEY")
    headers = {"x-api-key": key} if key else None
    for q in queries:
        r = get("https://api.semanticscholar.org/graph/v1/paper/search",
                {"query": q, "limit": 100,
                 "publicationDateOrYear": f"{since.isoformat()}:",
                 "fields": "title,abstract,authors,publicationDate,venue,url,externalIds,openAccessPdf"},
                headers=headers)
        time.sleep(1.2 if key else 3.5)
        if not r:
            continue
        for p in r.json().get("data") or []:
            ext = p.get("externalIds") or {}
            out.append(_paper(
                title=p.get("title"), abstract=p.get("abstract"),
                authors=[a.get("name", "") for a in p.get("authors") or []],
                date=p.get("publicationDate") or "", venue=p.get("venue") or "",
                url=p.get("url") or "", doi=(ext.get("DOI") or "").lower(),
                arxiv_id=ext.get("ArXiv") or "",
                pdf=((p.get("openAccessPdf") or {}).get("url") or ""), source="Semantic Scholar"))
    return out


def _openalex_abstract(inv: dict | None) -> str:
    if not inv:
        return ""
    pos = {}
    for word, idxs in inv.items():
        for i in idxs:
            pos[i] = word
    return " ".join(pos[i] for i in sorted(pos))


def fetch_openalex(queries, since: dt.date) -> list[dict]:
    out = []
    mailto = os.environ.get("OPENALEX_MAILTO")
    for q in queries:
        params = {"search": q, "per_page": 100,
                  "filter": f"from_publication_date:{since.isoformat()},"
                            f"to_publication_date:{dt.date.today().isoformat()}"}
        if mailto:
            params["mailto"] = mailto
        r = get("https://api.openalex.org/works", params)
        time.sleep(0.3)
        if not r:
            continue
        for w in r.json().get("results") or []:
            doi = (w.get("doi") or "").replace("https://doi.org/", "").lower()
            loc = (w.get("primary_location") or {})
            src = (loc.get("source") or {})
            pdf = ((w.get("best_oa_location") or {}).get("pdf_url") or loc.get("pdf_url") or "")
            out.append(_paper(
                title=w.get("title") or w.get("display_name"),
                abstract=_openalex_abstract(w.get("abstract_inverted_index")),
                authors=[(a.get("author") or {}).get("display_name", "")
                         for a in w.get("authorships") or []],
                date=w.get("publication_date") or "", venue=src.get("display_name") or "",
                url=(f"https://doi.org/{doi}" if doi else loc.get("landing_page_url") or w.get("id")),
                doi=doi, pdf=pdf, source="OpenAlex"))
    return out


def fetch_pubmed(queries, days: int) -> list[dict]:
    out = []
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    key = os.environ.get("NCBI_API_KEY")
    extra = {"api_key": key} if key else {}
    ids: list[str] = []
    for q in queries:
        r = get(base + "esearch.fcgi", {"db": "pubmed", "term": q, "retmode": "json",
                                         "retmax": 100, "reldate": days, "datetype": "edat",
                                         **extra})
        time.sleep(0.4)
        if r:
            ids += r.json().get("esearchresult", {}).get("idlist", [])
    ids = list(dict.fromkeys(ids))
    for i in range(0, len(ids), 150):
        r = get(base + "efetch.fcgi", {"db": "pubmed", "id": ",".join(ids[i:i + 150]),
                                        "retmode": "xml", **extra})
        time.sleep(0.4)
        if not r:
            continue
        root = ET.fromstring(r.content)
        for art in root.iter("PubmedArticle"):
            pmid = art.findtext(".//PMID", "")
            a = art.find(".//Article")
            if a is None:
                continue
            title = "".join(a.find("ArticleTitle").itertext()) if a.find("ArticleTitle") is not None else ""
            abstract = " ".join("".join(t.itertext()) for t in a.findall(".//AbstractText"))
            authors = [f"{au.findtext('ForeName', '')} {au.findtext('LastName', '')}".strip()
                       for au in a.findall(".//Author")]
            doi = ""
            pmc = ""
            for aid in art.findall(".//ArticleId"):
                if aid.get("IdType") == "doi":
                    doi = (aid.text or "").lower()
                if aid.get("IdType") == "pmc":
                    pmc = aid.text or ""
            y = a.findtext(".//PubDate/Year") or ""
            out.append(_paper(title=title, abstract=abstract, authors=authors, date=y,
                              venue=a.findtext(".//Journal/Title", "") or "PubMed",
                              url=f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/", doi=doi,
                              pdf=(f"https://pmc.ncbi.nlm.nih.gov/articles/{pmc}/pdf/" if pmc else ""),
                              source="PubMed"))
    return out


ACL_URL = "https://aclanthology.org/anthology+abstracts.bib.gz"
_BIB_FIELD = re.compile(r'(\w+)\s*=\s*(?:"((?:[^"\\]|\\.)*?)"|\{((?:[^{}]|\{[^{}]*\})*)\}|(\w+))\s*,?\s*(?=\n\s*\w+\s*=|\n?\s*\}\s*$)', re.S)
_MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug",
                                       "sep", "oct", "nov", "dec"], 1)}


def _bib_clean(v: str) -> str:
    v = re.sub(r"\\[a-zA-Z]+\s*", "", v or "")
    return re.sub(r"\s+", " ", v.replace("{", "").replace("}", "").replace("``", '"').replace("''", '"')).strip()


def parse_bib(text: str):
    for chunk in re.split(r"\n(?=@)", text):
        m = re.match(r"@(\w+)\{([^,]+),", chunk)
        if not m or m.group(1).lower() in ("proceedings", "book", "string"):
            continue
        f = {k.lower(): (q or b or w)
             for k, q, b, w in _BIB_FIELD.findall(chunk)}
        yield f


def fetch_acl(state: Path, preview: bool) -> list[dict]:
    """New papers added to the ACL Anthology since the last run.

    The Anthology has no search API, so we download its full bibliography (with abstracts)
    and keep a list of paper IDs we've already seen. The very first run only records the
    IDs plus papers from the last ~2 months (so you aren't flooded with the whole back
    catalogue). With preview=True (dry run) and no saved state, all of this year is scored.
    """
    import gzip
    r = get(ACL_URL, tries=2)
    if not r:
        return []
    text = gzip.decompress(r.content).decode("utf-8", "replace")
    known = set(state.read_text().split()) if state.exists() else None
    today = dt.date.today()
    year = str(today.year)
    recent_month = 1 if preview and known is None else max(1, today.month - 1)
    out, ids = [], []
    for f in parse_bib(text):
        url = (f.get("url") or "").strip()
        pid = url.rstrip("/").rsplit("/", 1)[-1]
        if not pid or not f.get("title"):
            continue
        ids.append(pid)
        mon = _MONTHS.get((f.get("month") or "")[:3].lower())
        if known is None and not (f.get("year") == year and mon and mon >= recent_month):
            continue  # first run: only the last ~2 months, not the whole back catalogue
        if known is not None and pid in known:
            continue
        out.append(_paper(
            title=_bib_clean(f["title"]), abstract=_bib_clean(f.get("abstract", "")),
            authors=[_bib_clean(a) for a in re.split(r"\s+and\s+", f.get("author", "")) if a.strip()],
            date=f"{f.get('year', '')}-{mon:02d}" if mon else f.get("year", ""),
            venue=_bib_clean(f.get("booktitle") or f.get("journal") or "ACL Anthology"),
            url=url, pdf=url.rstrip("/") + ".pdf", doi=(f.get("doi") or "").lower(),
            source="ACL Anthology"))
    log(f"  ACL Anthology: {len(ids)} papers in the bibliography, "
        f"{'first run, recording them' if known is None else f'{len(out)} new since last run'}")
    if not preview:
        state.parent.mkdir(parents=True, exist_ok=True)
        state.write_text("\n".join(sorted(set(ids))) + "\n")
    return out


# ----------------------------------------------------------------- scoring

def norm_title(t: str) -> str:
    return re.sub(r"[^a-z0-9]", "", t.lower())[:120]


def keys_for(p: dict) -> list[str]:
    ks = []
    if p["doi"]:
        ks.append("doi:" + p["doi"])
    if p["arxiv_id"]:
        ks.append("arxiv:" + p["arxiv_id"])
    if p["title"]:
        ks.append("t:" + norm_title(p["title"]))
    return ks


def _count(term: str, text: str) -> int:
    return len(re.findall(r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])", text))


def score(p: dict, cfg: dict) -> tuple[float, list[str]]:
    title = p["title"].lower()
    abstract = p["abstract"].lower()
    total, hits, kinds = 0.0, [], set()
    for name, g in cfg["groups"].items():
        g_hits = 0
        for t in g["terms"]:
            n = 2 * min(_count(t, title), 1) + min(_count(t, abstract), 2)
            if n:
                g_hits += n
                hits.append(t)
        if g_hits:
            total += g["weight"] * min(g_hits, 4)
            kinds.add(g.get("kind", "method"))
    if {"context", "method"} <= kinds:
        total += cfg.get("combo_bonus", 0)
    focus = cfg.get("focus") or {}
    f_hits = [t for t in focus.get("terms", []) if _count(t, title + " " + abstract)]
    if f_hits:
        total += focus.get("weight", 5) * min(len(f_hits), 3)
        hits += f_hits
    for t in cfg.get("negative_terms", []):
        if _count(t, title + " " + abstract):
            total -= cfg.get("negative_weight", 4)
    return total, sorted(set(hits))


def merge(papers: list[dict]) -> list[dict]:
    """Merge duplicates found in several sources, keeping the richest record."""
    by_key: dict[str, dict] = {}
    merged: list[dict] = []
    for p in papers:
        if not p["title"]:
            continue
        found = next((by_key[k] for k in keys_for(p) if k in by_key), None)
        if found is None:
            p["sources"] = [p["source"]]
            merged.append(p)
            found = p
        else:
            if p["source"] not in found["sources"]:
                found["sources"].append(p["source"])
            for f in ("abstract", "doi", "arxiv_id", "venue", "date", "pdf"):
                if len(p[f] or "") > len(found[f] or ""):
                    found[f] = p[f]
            if not found["authors"]:
                found["authors"] = p["authors"]
        for k in keys_for(found):
            by_key[k] = found
    return merged


# ----------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--config", default=str(ROOT / "config.yaml"))
    args = ap.parse_args()

    cfg = yaml.safe_load(Path(args.config).read_text())
    today = dt.date.today()
    days = int(cfg.get("lookback_days", 3))
    since = today - dt.timedelta(days=days)
    queries = cfg["queries"]
    src = cfg.get("sources", {})

    raw: list[dict] = []
    fetchers = [
        ("arxiv", lambda: fetch_arxiv(queries, since, cfg.get("arxiv_categories", ["cs.CL"]))),
        ("semantic_scholar", lambda: fetch_semantic_scholar(queries, since)),
        ("openalex", lambda: fetch_openalex(queries, since)),
        ("pubmed", lambda: fetch_pubmed(queries, days)),
        ("acl_anthology", lambda: fetch_acl(ROOT / "data" / "acl_seen.txt", args.dry_run)),
    ]
    counts = {}
    for name, fn in fetchers:
        if not src.get(name, True):
            continue
        log(f"Fetching {name} ...")
        try:
            got = fn()
        except Exception as e:  # one broken source should not kill the run
            log(f"  ! {name} failed: {e}")
            got = []
        counts[name] = len(got)
        log(f"  {len(got)} results")
        raw += got

    papers = merge(raw)

    seen_path = ROOT / "data" / "seen.json"
    seen: dict[str, str] = json.loads(seen_path.read_text()) if seen_path.exists() else {}

    fresh = []
    for p in papers:
        if any(k in seen for k in keys_for(p)):
            continue
        s, hits = score(p, cfg)
        if s >= cfg.get("min_score", 6):
            p["score"], p["matched"] = round(s, 1), hits
            fresh.append(p)
    fresh.sort(key=lambda p: -p["score"])
    caps, used, capped = cfg.get("source_caps") or {}, {}, []
    for p in fresh:  # keep one bulk source (e.g. a whole conference landing at once) from crowding out the rest
        src = p["sources"][0] if len(p["sources"]) == 1 else None
        if src in caps and used.get(src, 0) >= caps[src]:
            continue
        used[src] = used.get(src, 0) + 1
        capped.append(p)
    fresh = capped[: int(cfg.get("max_papers", 40))]

    log(f"{len(raw)} raw, {len(papers)} unique, {len(fresh)} new and relevant")

    if args.dry_run:
        for p in fresh:
            print(f"{p['score']:5.1f}  {p['title'][:110]}  [{', '.join(p['sources'])}]")
        return 0

    summarize.add_summaries(fresh, cfg)

    for p in fresh:
        for k in keys_for(p):
            seen[k] = today.isoformat()
    # forget entries older than a year so the file stays small
    cutoff = (today - dt.timedelta(days=365)).isoformat()
    seen = {k: v for k, v in seen.items() if v >= cutoff}
    seen_path.parent.mkdir(parents=True, exist_ok=True)
    seen_path.write_text(json.dumps(seen, indent=0, sort_keys=True))

    day_file = ROOT / "data" / "days" / f"{today.isoformat()}.json"
    day_file.parent.mkdir(parents=True, exist_ok=True)
    day_file.write_text(json.dumps({"date": today.isoformat(), "counts": counts,
                                    "papers": fresh}, indent=1))

    render.write_all(ROOT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
