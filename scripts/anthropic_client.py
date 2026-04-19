"""Anthropic client for generating LinkedIn content from prompt templates."""
from __future__ import annotations

import os
import re
from pathlib import Path

from anthropic import Anthropic

from scripts import config

PROMPTS_DIR = Path(__file__).parent / "prompts"

_VAR_PATTERN = re.compile(r"\{\{([A-Z_][A-Z0-9_]*)\}\}")


def load_prompt(name: str, extra_vars: dict[str, str] | None = None) -> str:
    """Load a prompt file and interpolate {{VAR}} from os.environ + extra_vars.

    Unknown variables are left intact so Claude can see and reason about them.
    """
    path = PROMPTS_DIR / name
    template = path.read_text()
    lookup = dict(os.environ)
    if extra_vars:
        lookup.update(extra_vars)

    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        return lookup.get(key, match.group(0))

    return _VAR_PATTERN.sub(replace, template)


def run_prompt(prompt: str, *, max_tokens: int = 8000, model: str | None = None) -> str:
    client = Anthropic(api_key=config.anthropic_api_key())
    message = client.messages.create(
        model=model or config.ANTHROPIC_MODEL,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )
    parts = [block.text for block in message.content if getattr(block, "type", None) == "text"]
    return "".join(parts)
