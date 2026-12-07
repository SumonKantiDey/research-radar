"""Topic folders and High/Medium/Low relevance labels, computed from title + abstract."""
from __future__ import annotations

import re


def _has(term: str, text: str) -> bool:
    return re.search(r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])", text) is not None


def _text(p: dict) -> str:
    return (p.get("title", "") + " " + p.get("abstract", "")).lower()


def assign(p: dict, cfg: dict) -> list[str]:
    """Slugs of every topic folder this paper belongs to ("other" if none)."""
    t = _text(p)
    slugs = [tp["slug"] for tp in cfg.get("topics", []) if any(_has(x, t) for x in tp["terms"])]
    return slugs or ["other"]


def relevance(p: dict, cfg: dict) -> str:
    if p.get("relevance") in ("High", "Medium", "Low") and p.get("summary_by") == "claude":
        return p["relevance"]
    t = _text(p)
    dims = dict(cfg.get("relevance", {}))
    ai = dims.pop("ai_terms", None)
    if ai and not any(_has(x, t) for x in ai):
        return "Low"
    hits = sum(1 for terms in dims.values() if any(_has(x, t) for x in terms))
    return "High" if hits >= 3 else "Medium" if hits == 2 else "Low"


def topic_list(cfg: dict) -> list[dict]:
    return list(cfg.get("topics", [])) + [{"name": "Other", "slug": "other", "terms": []}]
