#!/usr/bin/env bash
# Parse readylinks_env_variables.md and load every KEY="value" pair from the
# STRATEGY CONTEXT section into GitHub Actions Repository Variables.
#
# Requires: gh CLI authenticated against the target repo.
# Idempotent: re-running overwrites existing variables with the current file's values.

set -euo pipefail

DOC="$(dirname "$0")/../readylinks_env_variables.md"
if [[ ! -f "$DOC" ]]; then
  echo "error: $DOC not found" >&2
  exit 1
fi

# Extract lines that look like KEY="value" (handles multi-word quoted values).
# Skip anything before the STRATEGY CONTEXT heading so we don't accidentally
# pick up example snippets from other sections.
python3 - "$DOC" <<'PY' | while IFS=$'\t' read -r key value; do
import re, sys
text = open(sys.argv[1]).read()
anchor = "STRATEGY CONTEXT"
idx = text.find(anchor)
if idx < 0:
    sys.exit(f"Could not find '{anchor}' section in {sys.argv[1]}")
body = text[idx:]
pattern = re.compile(r'^([A-Z][A-Z0-9_]*)="([^"]*)"\s*$', re.MULTILINE)
for m in pattern.finditer(body):
    print(f"{m.group(1)}\t{m.group(2)}")
PY
  echo "  setting $key"
  gh variable set "$key" --body "$value"
done

echo "done."
