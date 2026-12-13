#!/usr/bin/env python3
"""Workday sign-in helper (runs in your normal Chrome, in the background).

Signs you in to each waiting Workday job in your everyday Google Chrome, using
your email and the password stored in your macOS Keychain. It works in its own
minimized Chrome window, never brings Chrome to the front, closes that window
when done and shows a notification. Chrome then remembers the Workday sign-ins,
so Claude (Claude in Chrome) opens its own tabs to those jobs already signed in.

It never creates accounts, never ticks agreement boxes and never submits.

One-time setup:
  1. Chrome menu: View > Developer > Allow JavaScript from Apple Events (turn on).
  2. ./tools/workday-signin.sh --save-password
       (stores the password in Keychain; --tenant globalhr stores a
        different one for one company)

Use (or double-click the "Workday Sign-in" app on the Desktop):
    ./tools/workday-signin.sh --from-queue            # every Workday sign-in row in QUEUE.md
    ./tools/workday-signin.sh --from-queue --pick     # choose which rows
    ./tools/workday-signin.sh "https://x.wd5.myworkdayjobs.com/.../job/..."
    add --visible to watch it work in a normal (not minimized) window

Results go to ~/Library/Logs/WorkdaySignin.log and to the notification.
"""

from __future__ import annotations

import argparse
import datetime as dt
import getpass
import json
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

DEFAULT_EMAIL = "justinwan777@gmail.com"
KEYCHAIN_SERVICE = "workday-helper"
QUEUE_FILE = Path(__file__).resolve().parent.parent / "applications" / "QUEUE.md"
LOG_FILE = Path.home() / "Library" / "Logs" / "WorkdaySignin.log"


def log(msg: str) -> None:
    line = f"{dt.datetime.now():%Y-%m-%d %H:%M:%S}  {msg}"
    print(line, flush=True)
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a") as f:
        f.write(line + "\n")


def notify(title: str, text: str) -> None:
    osa(f"display notification {as_str(text)} with title {as_str(title)}", check=False)


# ---------------------------------------------------------------- passwords

def tenant_of(url: str) -> str:
    """'https://globalhr.wd5.myworkdayjobs.com/...' -> 'globalhr'."""
    return (urlparse(url).hostname or "").split(".")[0]


def get_password(email: str, tenant: str) -> str | None:
    import keyring
    return (keyring.get_password(KEYCHAIN_SERVICE, f"{email}@{tenant}")
            or keyring.get_password(KEYCHAIN_SERVICE, email))


def save_password(email: str, tenant: str | None) -> None:
    import keyring
    label = f"{email}@{tenant}" if tenant else email
    pw = getpass.getpass(f"Workday password for {label}: ")
    if not pw:
        sys.exit("No password entered; nothing saved.")
    keyring.set_password(KEYCHAIN_SERVICE, label, pw)
    print(f"Saved in Keychain (service '{KEYCHAIN_SERVICE}', account '{label}').")


# ---------------------------------------------------------------- queue

def workday_rows_from_queue(path: Path) -> list[tuple[str, str]]:
    """(label, url) for QUEUE.md rows on myworkdayjobs.com still waiting on a sign-in."""
    rows = []
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 9 or not cells[1].isdigit():
            continue
        num, job, url, status = cells[1], cells[2], cells[4], cells[-2].lower()
        if "myworkdayjobs.com" not in url:
            continue
        if status == "" or "justin applies" in status or status.startswith("needs you: sign-in (workday)"):
            rows.append((f"#{num} {job}", url))
    return rows


# ---------------------------------------------------------------- AppleScript bridge

class OsaError(RuntimeError):
    pass


def as_str(s: str) -> str:
    """Quote a Python string as an AppleScript string literal."""
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def osa(script: str, check: bool = True) -> str:
    # Script goes in on stdin, so nothing (like the password) shows up in the process list.
    r = subprocess.run(["osascript", "-"], input=script, capture_output=True, text=True)
    if r.returncode != 0 and check:
        raise OsaError(r.stderr.strip())
    return r.stdout.strip()


# Helpers injected into every page call. Workday marks controls with data-automation-id.
JS_HELPERS = r"""
const vis = e => !!e && e.offsetParent !== null;
const q = s => [...document.querySelectorAll(s)].find(vis);
const setVal = (el, v) => {
  const d = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value');
  el.focus(); d.set.call(el, v);
  el.dispatchEvent(new Event('input', {bubbles: true}));
  el.dispatchEvent(new Event('change', {bubbles: true}));
  el.blur();
};
"""

JS_STATE = JS_HELPERS + r"""
const t = document.body ? document.body.innerText : '';
const err = q('[data-automation-id="errorMessage"]');
return JSON.stringify({
  ready: document.readyState,
  apply: !!q('[data-automation-id="adventureButton"]'),
  manual: !!q('[data-automation-id="applyManually"]'),
  autofill: !!q('[data-automation-id="autofillWithResume"]'),
  useLast: !!q('[data-automation-id="useMyLastApplication"]'),
  email: !!q('input[data-automation-id="email"]'),
  password: !!q('input[data-automation-id="password"]'),
  verify: !!q('input[data-automation-id="verifyPassword"]'),
  signInLink: !!q('[data-automation-id="signInLink"]'),
  signedOut: !!q('[data-automation-id="utilityButtonSignIn"]'),
  flow: !!q('[data-automation-id="progressBar"]'),
  already: /already applied/i.test(t),
  notFound: /page you are looking for doesn.t exist|no longer (available|accepting)/i.test(t),
  code: /verification code|verify your (email|account)/i.test(t),
  error: err ? err.innerText.trim().slice(0, 160) : ''
});
"""


class ChromeWindow:
    """A dedicated Chrome window driven through AppleScript."""

    def __init__(self, visible: bool):
        mini = "" if visible else "\n  set minimized of w to true"
        try:
            self.wid = osa(f'''tell application "Google Chrome"
  set w to make new window{mini}
  return id of w
end tell''')
        except OsaError as e:
            sys.exit(f"Couldn't open a Chrome window: {e}")

    def _tab(self) -> str:
        return f"active tab of window id {self.wid}"

    def goto(self, url: str) -> None:
        osa(f'tell application "Google Chrome" to set URL of {self._tab()} to {as_str(url)}')

    def js(self, body: str) -> str:
        code = "(() => {" + body + "})()"
        try:
            return osa(f'tell application "Google Chrome" to execute {self._tab()} javascript {as_str(code)}')
        except OsaError as e:
            if "Apple Events" in str(e) or "turned off" in str(e):
                notify("Workday Sign-in", "Turn on Chrome > View > Developer > Allow JavaScript from Apple Events")
                sys.exit("Chrome blocks scripting: turn on View > Developer > "
                         "Allow JavaScript from Apple Events, then run again.")
            raise

    def state(self) -> dict:
        try:
            return json.loads(self.js(JS_STATE) or "{}")
        except (json.JSONDecodeError, OsaError):
            return {}

    def click(self, automation_id: str, label: str | None = None) -> bool:
        sel = f'[data-automation-id="{automation_id}"]'
        if label:
            sel += f'[aria-label="{label}"]'
        return self.js(JS_HELPERS + f"const e = q('{sel}'); if (e) e.click(); return String(!!e);") == "true"

    def close(self) -> None:
        osa(f'tell application "Google Chrome" to close window id {self.wid}', check=False)


def wait_for(win: ChromeWindow, pred, timeout: float) -> dict:
    end = time.time() + timeout
    st: dict = {}
    while time.time() < end:
        st = win.state()
        if st and st.get("ready") == "complete" and pred(st):
            return st
        time.sleep(1)
    return st


# ---------------------------------------------------------------- one job

def sign_in_job(win: ChromeWindow, url: str, mode: str, email: str) -> str:
    win.goto(url)
    st = wait_for(win, lambda s: s["apply"] or s["notFound"] or s["already"] or s["flow"], 40)
    if not st:
        return "page did not load"
    if st.get("notFound"):
        return "closed (job page not found)"
    if st.get("already"):
        return "already applied"
    if not st.get("apply"):
        return "no Apply button found"

    win.click("adventureButton")
    choice = {"autofill": "autofillWithResume", "last": "useMyLastApplication"}.get(mode, "applyManually")
    st = wait_for(win, lambda s: s["manual"] or s["email"] or (s["flow"] and not s["signedOut"]), 20)
    if st.get("manual") or st.get("useLast"):
        if not (win.click(choice) or win.click("applyManually")):
            return "couldn't pick how to apply"

    # Note: Workday shows the progress bar on the Create Account / Sign In page too,
    # so "signed in" means the flow is showing with no email/password box after a wait.
    st = wait_for(win, lambda s: s["email"] or (s["flow"] and not s["signedOut"]), 25)
    if st.get("flow") and not st.get("email") and not st.get("password"):
        return "OK: already signed in"

    if st.get("verify"):                 # Create Account form: switch to Sign In, never create.
        win.click("signInLink")
        st = wait_for(win, lambda s: s["email"] and not s["verify"], 15)
        if st.get("verify") or not st.get("email"):
            return "only Create Account offered: make that account yourself"

    if not st.get("email"):
        return "sign-in form not found"

    password = get_password(email, tenant_of(url))
    if not password:
        return f"no Keychain password for {email}: run --save-password"

    filled = win.js(JS_HELPERS + f"""
const e = q('input[data-automation-id="email"]'), p = q('input[data-automation-id="password"]');
if (!e || !p) return 'missing';
setVal(e, {json.dumps(email)}); setVal(p, {json.dumps(password)});
return 'ok';""")
    password = None
    if filled != "ok":
        return "sign-in fields not found"
    if not (win.click("click_filter", "Sign In") or win.click("signInSubmitButton")):
        return "Sign In button not found"

    st = wait_for(win, lambda s: (s["flow"] and not s["email"]) or s["error"] or s["code"], 30)
    if st.get("code"):
        return "needs the emailed verification code (do it yourself)"
    if st.get("error") and st.get("password"):
        return f"sign-in failed: {st['error']}"
    if st.get("flow") and not st.get("email"):
        return "OK: signed in"
    return "unclear: check this job yourself"


# ---------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description="Sign in to Workday jobs in your normal Chrome, in the background.")
    ap.add_argument("urls", nargs="*", help="Workday job posting URLs")
    ap.add_argument("--email", default=DEFAULT_EMAIL)
    ap.add_argument("--autofill", action="store_true", help='pick "Autofill with Resume"')
    ap.add_argument("--use-last", action="store_true", help='pick "Use My Last Application" when offered')
    ap.add_argument("--from-queue", action="store_true", help="the Workday sign-in rows from QUEUE.md")
    ap.add_argument("--pick", action="store_true", help="with --from-queue, choose rows interactively")
    ap.add_argument("--visible", action="store_true", help="don't minimize the working window")
    ap.add_argument("--save-password", action="store_true", help="store your Workday password in Keychain")
    ap.add_argument("--tenant", help="with --save-password, store it for one company only (e.g. globalhr)")
    args = ap.parse_args()

    if args.save_password:
        save_password(args.email, args.tenant)
        return

    jobs = [(u, u) for u in args.urls]
    if args.from_queue:
        rows = workday_rows_from_queue(QUEUE_FILE)
        if args.pick:
            for i, (label, _) in enumerate(rows, 1):
                print(f"{i:3}. {label}")
            chosen = input("Numbers to open (e.g. 1,3,5-7; Enter = all): ").strip()
            if chosen:
                idx = set()
                for part in chosen.split(","):
                    a, _, b = part.partition("-")
                    idx.update(range(int(a), int(b or a) + 1))
                rows = [r for i, r in enumerate(rows, 1) if i in idx]
        jobs += rows
    if not jobs:
        ap.error("give one or more Workday URLs, or --from-queue")

    mode = "last" if args.use_last else ("autofill" if args.autofill else "manual")
    log(f"Starting: {len(jobs)} Workday job(s)")
    win = ChromeWindow(visible=args.visible)
    signed_tenants: set[str] = set()
    ok = 0
    try:
        for n, (label, url) in enumerate(jobs, 1):
            try:
                result = sign_in_job(win, url, mode, args.email)
            except OsaError as e:
                result = f"error: {str(e)[:140]}"
            if result.startswith("OK"):
                ok += 1
                signed_tenants.add(tenant_of(url))
            log(f"[{n}/{len(jobs)}] {label[:70]} -> {result}")
    finally:
        win.close()
    summary = f"Signed in to {ok} of {len(jobs)} Workday jobs. Tell Claude \"Workday is ready\"."
    log(summary)
    notify("Workday Sign-in", summary)


if __name__ == "__main__":
    main()
