"""Optional: email today's digest. Runs only if SMTP secrets are set in the repo.

Needed repository secrets (Settings > Secrets and variables > Actions):
  SMTP_USER      e.g. your Gmail address
  SMTP_PASSWORD  a Gmail "app password" (not your normal password)
  EMAIL_TO       where to send the digest
Optional: SMTP_HOST (default smtp.gmail.com), SMTP_PORT (default 465)
"""
import os
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    user, pw, to = (os.environ.get(k) for k in ("SMTP_USER", "SMTP_PASSWORD", "EMAIL_TO"))
    if not (user and pw and to):
        print("Email not configured; skipping.")
        return 0
    latest = ROOT / "LATEST.md"
    if not latest.exists():
        return 0
    body = latest.read_text()
    site = os.environ.get("SITE_URL", "")
    if site:
        body = f"Web version: {site}\n\n" + body
    msg = EmailMessage()
    msg["Subject"] = body.splitlines()[0].lstrip("# ") if body else "Research Radar"
    msg["From"], msg["To"] = user, to
    msg.set_content(body)
    host = os.environ.get("SMTP_HOST") or "smtp.gmail.com"
    port = int(os.environ.get("SMTP_PORT") or 465)
    try:
        with smtplib.SMTP_SSL(host, port, timeout=60) as s:
            s.login(user, pw)
            s.send_message(msg)
        print(f"Emailed digest to {to}")
    except Exception as e:
        print(f"Email failed: {e}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
