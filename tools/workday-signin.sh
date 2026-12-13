#!/usr/bin/env bash
# Runs tools/workday_signin.py with Homebrew's Python in its own virtual environment.
# First run sets everything up; later runs start straight away.
#   ./tools/workday-signin.sh --save-password
#   ./tools/workday-signin.sh --from-queue [--pick]
set -euo pipefail

VENV="$HOME/.workday-helper-venv"
HERE="$(cd "$(dirname "$0")" && pwd)"

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew not found. Install it from https://brew.sh first." >&2
  exit 1
fi

PY="$(brew --prefix)/bin/python3"
if [ ! -x "$PY" ]; then
  echo "Installing Python with Homebrew..."
  brew install python
fi

if [ ! -d "/Applications/Google Chrome.app" ]; then
  echo "Installing Google Chrome with Homebrew..."
  brew install --cask google-chrome
fi

if [ ! -x "$VENV/bin/python" ]; then
  echo "Setting up the helper environment in $VENV (one time)..."
  "$PY" -m venv "$VENV"
  "$VENV/bin/pip" install --quiet --upgrade pip
  "$VENV/bin/pip" install --quiet playwright keyring
fi

exec "$VENV/bin/python" "$HERE/workday_signin.py" "$@"
