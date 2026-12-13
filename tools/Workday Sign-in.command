#!/usr/bin/env bash
# Double-click to sign in to every waiting Workday job and open its application page.
# Put a copy on your Desktop:  cp "tools/Workday Sign-in.command" ~/Desktop/
# Then tell Claude "Workday is ready".

# Find the job_seeker repo: next to this file, a few usual places, else Spotlight.
find_repo() {
  local here; here="$(cd "$(dirname "$0")" && pwd)"
  for d in "$here/.." "$here" "$HOME/Documents/Vscode_Projects/job_seeker" "$HOME/job_seeker" "$HOME/Documents/job_seeker" \
           "$HOME/Desktop/job_seeker" "$HOME/Projects/job_seeker" "$HOME/code/job_seeker" \
           "$HOME/Developer/job_seeker" "$HOME/GitHub/job_seeker"; do
    [ -x "$d/tools/workday-signin.sh" ] && { (cd "$d" && pwd); return; }
  done
  local hit; hit="$(mdfind -name workday-signin.sh 2>/dev/null | grep '/tools/workday-signin.sh$' | head -1)"
  [ -n "$hit" ] && dirname "$(dirname "$hit")"
}

REPO="$(find_repo)"
if [ -z "$REPO" ]; then
  echo "Couldn't find the job_seeker folder. Open this file in TextEdit and set REPO to its path."
  read -r -p "Press Return to close."
  exit 1
fi

cd "$REPO" || exit 1
git pull --quiet 2>/dev/null || true      # pick up the latest queue
echo "Signing in to Workday jobs from $REPO ..."
./tools/workday-signin.sh --from-queue "$@"
echo
read -r -p "Press Return to close this window (the Workday tabs stay open)."
