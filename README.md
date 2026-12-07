# Research Radar

A daily digest of new papers on **trustworthy conversational AI for sensitive health contexts**:
sexual & reproductive health (SRH), intimate partner violence (IPV), health chatbots,
LLM-as-a-judge, multilingual and voice evaluation, community/stakeholder representation,
and expert correction.

Every day at 11:00 UTC, a GitHub Action searches **arXiv, Semantic Scholar, OpenAlex and PubMed**,
scores each paper against the keywords in [`config.yaml`](config.yaml), drops anything already
shown on an earlier day, and publishes:

- **Website:** https://sumonkantidey.github.io/research-radar/
- **Markdown:** [`LATEST.md`](LATEST.md) and one file per day in [`digests/`](digests/)
- **Email (optional):** see below

## One-time setup

1. The repo must be **Public** (GitHub Pages is free only for public repos).
2. **Settings → Pages → Build and deployment:** Source = *Deploy from a branch*,
   Branch = `main`, folder = `/docs`, then **Save**.
3. **Actions tab → "Daily research digest" → Run workflow** to get the first digest now.

That's it. After that it runs by itself every day.

## Changing what it looks for

Open [`config.yaml`](config.yaml) on GitHub, click the pencil icon, edit, and commit.
- `queries`: what is searched in each API.
- `groups`: terms used for scoring. Words in the title count double. A paper matching both
  a health/violence *context* and a *method* topic gets a bonus.
- `topics`: the folders on the website (name, web slug, and terms). Add or rename freely.
- `relevance`: how the High / Medium / Low label is decided.
- `focus`: your current priority (now: text and voice benchmarking). Matching papers rank higher.
- `summaries.research_focus`: tells the summarizer what to emphasize.
- `min_score`: raise it if the digest is noisy, lower it if it's thin.

## Optional extras (Settings → Secrets and variables → Actions → New repository secret)

| Secret | What it does |
|---|---|
| `SMTP_USER`, `SMTP_PASSWORD`, `EMAIL_TO` | Emails each digest. For Gmail, use a 16-character [app password](https://myaccount.google.com/apppasswords). |
| `ANTHROPIC_API_KEY` | **AI summaries.** Each paper gets a 2-3 sentence summary plus a line on why it matters for your text/voice benchmarking. Get a key at [platform.claude.com](https://platform.claude.com/settings/keys) (needs a few dollars of credit; roughly $5-10/month at 40 papers/day). Without it, summaries are pulled from the abstract. |
| `S2_API_KEY` | Free Semantic Scholar key, fewer rate-limit misses. |
| `NCBI_API_KEY` | Free PubMed key, faster. |
| `OPENALEX_MAILTO` | Any email address, puts you in OpenAlex's faster "polite pool". |

## Run locally

```bash
pip install -r requirements.txt
python -m radar.crawl --dry-run   # print today's matches without saving
```
