"""Monthly LinkedIn content generation. Writes ready-to-copy posts to output/posts/."""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

from scripts import anthropic_client

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output" / "posts"


def main() -> int:
    today = date.today()
    month_label = today.strftime("%B %Y")
    file_label = today.strftime("%Y-%m")

    prompt = anthropic_client.load_prompt(
        "monthly_content_generation.md",
        extra_vars={"MONTH": month_label},
    )
    content = anthropic_client.run_prompt(prompt, max_tokens=12000)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUTPUT_DIR / f"{file_label}-posts.md"
    header = (
        f"# ReadyLinks LinkedIn Posts — {month_label}\n\n"
        "Copy each fenced block into LinkedIn as-is. Suggested post time is in the header above the block.\n\n"
        "---\n\n"
    )
    out_path.write_text(header + content + "\n")
    print(f"[OK] Wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
