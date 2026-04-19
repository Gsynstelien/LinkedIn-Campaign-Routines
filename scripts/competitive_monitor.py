"""Routine 6: weekly competitive content monitor (Claude-only, no LinkedIn API)."""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

from scripts import anthropic_client

REPORTS_DIR = Path(__file__).resolve().parent.parent / "output" / "reports"


def main() -> int:
    prompt = anthropic_client.load_prompt("competitive_content_monitor.md")
    report = anthropic_client.run_prompt(prompt, max_tokens=4000)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = REPORTS_DIR / f"competitive-{date.today().isoformat()}.md"
    out_path.write_text(f"# Competitive Content Monitor — {date.today().isoformat()}\n\n{report}\n")
    print(f"[OK] Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
