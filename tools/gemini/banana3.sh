#!/usr/bin/env bash
# Wrapper: repo-root → tools/gemini/.venv + banana3.py
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
PY="$ROOT/tools/gemini/.venv/bin/python"
SCRIPT="$ROOT/tools/gemini/banana3.py"
if [[ ! -x "$PY" ]]; then
  echo "missing venv: $PY — run: python3 -m venv tools/gemini/.venv && tools/gemini/.venv/bin/pip install -r tools/gemini/requirements.txt" >&2
  exit 1
fi
exec "$PY" "$SCRIPT" "$@"
