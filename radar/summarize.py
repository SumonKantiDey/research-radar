"""Short summaries for each paper, slanted toward the current research focus.

With ANTHROPIC_API_KEY set: a 2-3 sentence summary from Claude plus a one-line
"why it matters for your benchmarking work". Without it (or on any error): an
extractive summary built from the abstract.
"""
from __future__ import annotations

import os
import re
import sys

FOCUS_HINTS = {
    "voice/speech": ["speech", "voice", "spoken", "audio", "asr", "text-to-speech"],
    "multilingual": ["multilingual", "low-resource", "cross-lingual", "code-switching"],
    "LLM-as-a-judge": ["llm-as-a-judge", "llm as a judge", "llm judge", "judge model", "evaluator"],
    "benchmark/dataset": ["benchmark", "leaderboard", "dataset", "test set"],
    "human/stakeholder eval": ["human evaluation", "annotator", "stakeholder", "participatory", "community"],
    "health": ["health", "medical", "clinical", "patient"],
    "interpretability": ["interpretability", "logit lens", "tuned lens", "sparse autoencoder", "activation patching",
                         "neurons", "latent language", "hidden states", "internal representation", "steering"],
    "Indic/code-mixed": ["indic", "hindi", "marathi", "romanized", "code-mixed", "hinglish", "transliteration"],
    "multilingual safety": ["refusal", "jailbreak", "safety alignment"],
    "SRH/IPV": ["sexual", "reproductive", "contraception", "intimate partner", "domestic violence"],
}

KEY_SENT = re.compile(r"\b(we (propose|introduce|present|release|build|find|show)|"
                      r"results? (show|indicate|suggest)|benchmark|evaluat|outperform|"
                      r"dataset|accuracy|agreement)\b", re.I)


_LABEL = re.compile(r"^\s*(abstract|introduction|background|objectives?|purpose|aims?|context)\s*[:.\-]?\s+", re.I)


def _sentences(text: str) -> list[str]:
    text = _LABEL.sub("", text or "")
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text or "") if len(s.strip()) > 30]


def _angles(p: dict) -> list[str]:
    text = (p.get("title", "") + " " + p.get("abstract", "")).lower()
    return [name for name, terms in FOCUS_HINTS.items() if any(t in text for t in terms)]


def extractive(p: dict) -> dict:
    sents = _sentences(p.get("abstract", ""))
    if not sents:
        summary = "No abstract available."
    else:
        picked = [sents[0]] + [s for s in sents[1:] if KEY_SENT.search(s)][:2]
        summary = " ".join(picked)
        if len(summary) > 600:
            summary = summary[:600].rsplit(" ", 1)[0] + " …"
    angles = _angles(p)
    why = ("Touches on " + ", ".join(angles) + ".") if angles else ""
    return {"summary": summary, "why": why, "summary_by": "abstract"}


SYSTEM = """You write very short research digests for one researcher.
Researcher's focus: {focus}

For the paper given, reply in exactly this format and nothing else:
SUMMARY: <2-3 plain sentences: what they did, how, and the main finding. No hype.>
WHY: <1 sentence on what this offers the researcher's text/voice benchmarking work or multilingual interpretability work
(a dataset, metric, judge setup, finding, or caution). If it offers little, say so plainly.>
RELEVANCE: <High, Medium or Low for this researcher's two research lines>"""


def _client():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return None
    try:
        import anthropic
        return anthropic.Anthropic(max_retries=3)
    except Exception as e:
        print(f"  ! anthropic unavailable: {e}", file=sys.stderr)
        return None


def llm(client, p: dict, cfg: dict) -> dict | None:
    s_cfg = cfg.get("summaries", {})
    model = s_cfg.get("model", "claude-opus-5-5")
    user = f"Title: {p['title']}\nVenue: {p.get('venue', '')}\n\nAbstract:\n{p.get('abstract') or '(no abstract)'}"
    try:
        resp = client.beta.messages.create(
            model=model,
            max_tokens=2000,
            output_config={"effort": "low"},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            system=SYSTEM.format(focus=" ".join(s_cfg.get("research_focus", "").split())),
            messages=[{"role": "user", "content": user}],
        )
    except Exception as e:
        print(f"  ! summary failed for '{p['title'][:60]}': {e}", file=sys.stderr)
        return None
    if resp.stop_reason == "refusal":
        return None
    text = "".join(b.text for b in resp.content if b.type == "text")
    m_sum = re.search(r"SUMMARY:\s*(.+?)(?:\n\s*WHY:|$)", text, re.S)
    m_why = re.search(r"WHY:\s*(.+?)(?:\n\s*RELEVANCE:|$)", text, re.S)
    m_rel = re.search(r"RELEVANCE:\s*(High|Medium|Low)", text, re.I)
    if not m_sum:
        return None
    return {"summary": " ".join(m_sum.group(1).split()),
            "why": " ".join(m_why.group(1).split()) if m_why else "",
            "relevance": m_rel.group(1).capitalize() if m_rel else "",
            "summary_by": "claude"}


def add_summaries(papers: list[dict], cfg: dict) -> None:
    client = _client()
    if client is None:
        print("No ANTHROPIC_API_KEY: using abstract-based summaries.", file=sys.stderr)
    for p in papers:
        out = llm(client, p, cfg) if client else None
        p.update(out or extractive(p))
