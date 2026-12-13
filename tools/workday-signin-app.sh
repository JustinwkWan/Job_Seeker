#!/bin/bash
# Launcher used inside the "Workday Sign-in" Desktop app (Contents/MacOS/launcher).
# Runs the Workday sign-in in the background: no Terminal window, a notification
# when it starts and when it ends, details in ~/Library/Logs/WorkdaySignin.log.

export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:$PATH"
LOG="$HOME/Library/Logs/WorkdaySignin.log"
mkdir -p "$(dirname "$LOG")"

notify() { osascript -e "display notification \"$1\" with title \"Workday Sign-in\"" >/dev/null 2>&1; }

find_repo() {
  for d in "$HOME/Documents/Vscode_Projects/job_seeker" "$HOME/job_seeker" "$HOME/Documents/job_seeker" "$HOME/Desktop/job_seeker" \
           "$HOME/Projects/job_seeker" "$HOME/code/job_seeker" "$HOME/Developer/job_seeker" \
           "$HOME/GitHub/job_seeker" "$HOME/Job_Seeker" "$HOME/Documents/Job_Seeker"; do
    [ -x "$d/tools/workday-signin.sh" ] && { echo "$d"; return; }
  done
  local hit; hit="$(mdfind -name workday-signin.sh 2>/dev/null | grep '/tools/workday-signin.sh$' | head -1)"
  [ -n "$hit" ] && dirname "$(dirname "$hit")"
}

# Only one run at a time.
if pgrep -f "workday_signin.py --from-queue" >/dev/null; then
  notify "Already running."
  exit 0
fi

REPO="$(find_repo)"
if [ -z "$REPO" ]; then
  notify "Couldn't find the job_seeker folder."
  exit 1
fi

notify "Signing in to Workday jobs in the background..."
cd "$REPO" && git pull --quiet >>"$LOG" 2>&1
nohup "$REPO/tools/workday-signin.sh" --from-queue >>"$LOG" 2>&1 &
exit 0
