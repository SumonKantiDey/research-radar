"""Topic folders and High/Medium/Low relevance labels, computed from title + abstract."""
from __future__ import annotations

import re


def _has(term: str, text: str) -> bool:
    return re.search(r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])", text) is not None


def _any(terms, text: str) -> bool:
    return any(_has(x, text) for x in terms or [])


def _text(p: dict) -> str:
    return (p.get("title", "") + " " + p.get("abstract", "")).lower()


def assign(p: dict, cfg: dict) -> list[str]:
    """Slugs of every topic folder this paper belongs to ("other" if none).

    A folder matches when the paper mentions one of its `terms` and, if the folder has a
    `requires` list, also one of those (e.g. interpretability folders require a multilingual angle).
    """
    t = _text(p)
    slugs = [tp["slug"] for tp in cfg.get("topics", [])
             if _any(tp["terms"], t) and (not tp.get("requires") or _any(tp["requires"], t))]
    return slugs or ["other"]


_RANK = {"High": 3, "Medium": 2, "Low": 1}


def relevance(p: dict, cfg: dict) -> str:
    if p.get("relevance") in _RANK and p.get("summary_by") == "claude":
        return p["relevance"]
    t = _text(p)
    rel = dict(cfg.get("relevance", {}))
    ai = rel.pop("ai_terms", None)
    if ai and not _any(ai, t):
        return "Low"
    tracks = rel.get("tracks") or {"default": rel}
    best = "Low"
    for dims in tracks.values():
        hits = sum(1 for terms in dims.values() if _any(terms, t))
        label = "High" if hits >= 3 else "Medium" if hits == 2 else "Low"
        if _RANK[label] > _RANK[best]:
            best = label
    return best


def topic_list(cfg: dict) -> list[dict]:
    return list(cfg.get("topics", [])) + [{"name": "Other", "slug": "other", "terms": []}]
