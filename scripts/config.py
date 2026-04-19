"""Configuration loader. Reads all settings from os.environ.

This repo has NO .env file. In GitHub Actions, sensitive values come from
Secrets and non-sensitive strategy values come from Repository Variables.
Both arrive as environment variables at runtime.
"""
from __future__ import annotations

import os

ANTHROPIC_MODEL = "claude-sonnet-4-6"


def _require(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(
            f"Missing required environment variable: {name}. "
            "In GitHub Actions, add it under Settings -> Secrets and variables -> Actions. "
            "Locally, export it in your shell before running the script."
        )
    return value


def anthropic_api_key() -> str:
    return _require("ANTHROPIC_API_KEY")
