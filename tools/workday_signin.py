#!/usr/bin/env python3
"""Workday sign-in helper.

Opens a Workday job posting, clicks Apply, picks how to apply, signs in with
your email and the password stored in your macOS Keychain, and leaves the
browser open on the application page so you can attach your resume and go on.

It never creates accounts, never ticks agreement boxes and never submits.

One-time setup (on your Mac, Homebrew):
    ./tools/workday-signin.sh --save-password
        (installs Python/Chrome with brew if missing, makes its own environment,
         asks for the password once and stores it in the Keychain; use
         --tenant globalhr to store a different one for one company)

Use:
    ./tools/workday-signin.sh "https://visa.wd5.myworkdayjobs.com/Visa/job/..."
    ./tools/workday-signin.sh --autofill URL          # "Autofill with Resume" page
    ./tools/workday-signin.sh --from-queue            # every Workday sign-in row in QUEUE.md
    ./tools/workday-signin.sh --from-queue --pick     # choose which rows

The script starts a separate Chrome window with its own profile folder
(~/.workday-helper-profile), so Workday sign-ins are remembered between runs and
your normal Chrome is not touched. That window stays open after the script ends.

So Claude can fill the applications afterwards (one-time): in that helper window,
install the Claude extension from https://claude.ai/chrome and sign in to the same
claude.ai account. Then run the script and tell Claude "Workday is ready".
"""

from __future__ import annotations

import argparse
import getpass
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

DEFAULT_EMAIL = "justinwan777@gmail.com"
KEYCHAIN_SERVICE = "workday-helper"
PROFILE_DIR = Path.home() / ".workday-helper-profile"
CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DEBUG_PORT = 9333
QUEUE_FILE = Path(__file__).resolve().parent.parent / "applications" / "QUEUE.md"

# Workday marks its controls with data-automation-id; these are stable across tenants.
SEL = {
    "apply": '[data-automation-id="adventureButton"], a:has-text("Apply"):visible',
    "apply_manually": '[data-automation-id="applyManually"]',
    "autofill": '[data-automation-id="autofillWithResume"]',
    "use_last": '[data-automation-id="useMyLastApplication"]',
    "sign_in_link": '[data-automation-id="signInLink"], button:has-text("Sign In"):visible',
    "email": 'input[data-automation-id="email"]',
    "password": 'input[data-automation-id="password"]',
    "verify_password": 'input[data-automation-id="verifyPassword"]',
    "sign_in_button": '[data-automation-id="signInSubmitButton"]',
    "click_filter": '[data-automation-id="click_filter"][aria-label="Sign In"]',
    "error": '[data-automation-id="errorMessage"], [role="alert"]',
    "app_page": '[data-automation-id="progressBar"], [data-automation-id="file-upload-input-ref"], '
                '[data-automation-id="applyFlowPage"]',
    "already_applied": 'text=/already applied/i',
    "not_found": 'text=/page you are looking for doesn.t exist|job.*no longer available/i',
}


# ---------------------------------------------------------------- passwords

def tenant_of(url: str) -> str:
    """'https://globalhr.wd5.myworkdayjobs.com/...' -> 'globalhr'."""
    host = urlparse(url).hostname or ""
    return host.split(".")[0]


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


# ---------------------------------------------------------------- browser steps

def first_visible(page, selector: str, timeout_ms: int = 8000):
    loc = page.locator(selector).first
    try:
        loc.wait_for(state="visible", timeout=timeout_ms)
        return loc
    except Exception:
        return None


def click_sign_in(page) -> None:
    # Workday lays a transparent div over the real button; clicking it is what works.
    overlay = first_visible(page, SEL["click_filter"], 2000)
    if overlay:
        overlay.click()
    else:
        page.locator(SEL["sign_in_button"]).first.click(force=True)


def open_job(page, url: str, mode: str, email: str) -> str:
    page.goto(url, wait_until="domcontentloaded")
    page.wait_for_timeout(2500)

    if first_visible(page, SEL["not_found"], 1500):
        return "closed (job page not found)"
    if first_visible(page, SEL["already_applied"], 1000):
        return "already applied"

    apply_btn = first_visible(page, SEL["apply"], 15000)
    if not apply_btn:
        return "no Apply button found (check the page)"
    apply_btn.click()

    # Choose how to apply (the dialog appears before or after sign-in, depending on tenant).
    def choose_mode() -> bool:
        if mode == "last" and first_visible(page, SEL["use_last"], 1500):
            page.locator(SEL["use_last"]).first.click()
            return True
        target = SEL["autofill"] if mode == "autofill" else SEL["apply_manually"]
        btn = first_visible(page, target, 4000)
        if btn:
            btn.click()
            return True
        return False

    chose = choose_mode()
    page.wait_for_timeout(2000)

    # Already signed in (session remembered in the helper profile)?
    if first_visible(page, SEL["app_page"], 3000):
        return "on application page (already signed in)"

    # Workday often opens on Create Account; switch to Sign In. Never create an account.
    if first_visible(page, SEL["verify_password"], 1500):
        link = first_visible(page, SEL["sign_in_link"], 3000)
        if link:
            link.click()
            page.wait_for_timeout(1500)

    email_box = first_visible(page, SEL["email"], 10000)
    if not email_box:
        return "sign-in form not found: finish in the window"

    password = get_password(email, tenant_of(url))
    if not password:
        return f"no Keychain password for {email}: run --save-password"

    email_box.fill(email)
    page.locator(SEL["password"]).first.fill(password)
    click_sign_in(page)
    page.wait_for_timeout(4000)

    err = first_visible(page, SEL["error"], 1500)
    if err and page.locator(SEL["password"]).first.is_visible():
        return f"sign-in failed: {err.inner_text().strip()[:120]}"

    if not chose:
        choose_mode()
        page.wait_for_timeout(2000)

    if first_visible(page, SEL["app_page"], 15000):
        return "on application page"
    return "signed in; check the window (verification step or different layout)"


# ---------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description="Sign in to Workday and open the application page.")
    ap.add_argument("urls", nargs="*", help="Workday job posting URLs")
    ap.add_argument("--email", default=DEFAULT_EMAIL)
    ap.add_argument("--autofill", action="store_true", help='use "Autofill with Resume" (resume upload page)')
    ap.add_argument("--use-last", action="store_true", help='use "Use My Last Application" when offered')
    ap.add_argument("--from-queue", action="store_true", help="open the Workday sign-in rows from QUEUE.md")
    ap.add_argument("--pick", action="store_true", help="with --from-queue, choose rows interactively")
    ap.add_argument("--save-password", action="store_true", help="store your Workday password in Keychain")
    ap.add_argument("--tenant", help="with --save-password, store it for one tenant only (e.g. globalhr)")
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

    start_helper_chrome()

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        # Attach to the helper Chrome instead of launching an automated one, so the
        # window stays a normal Chrome (Claude extension works in it) and stays open
        # after this script exits.
        browser = p.chromium.connect_over_cdp(f"http://127.0.0.1:{DEBUG_PORT}")
        ctx = browser.contexts[0]
        for n, (label, url) in enumerate(jobs, 1):
            page = ctx.new_page()              # one tab per job
            try:
                result = open_job(page, url, mode, args.email)
            except Exception as e:             # keep going with the next job
                result = f"error: {e.__class__.__name__}: {str(e)[:120]}"
            print(f"[{n}/{len(jobs)}] {label[:70]}\n        -> {result}")
    print("\nDone. The Workday tabs stay open in the helper Chrome window.")
    print('Tell Claude "Workday is ready" to have it fill these applications.')


def start_helper_chrome() -> None:
    """Start the helper Chrome (own profile, local debug port) unless it's already running."""
    import socket
    import subprocess
    import time

    def port_open() -> bool:
        with socket.socket() as s:
            s.settimeout(0.5)
            return s.connect_ex(("127.0.0.1", DEBUG_PORT)) == 0

    if port_open():
        return
    if not Path(CHROME_PATH).exists():
        sys.exit(f"Google Chrome not found at {CHROME_PATH}; set CHROME_PATH at the top of this file.")
    PROFILE_DIR.mkdir(exist_ok=True)
    subprocess.Popen(
        [CHROME_PATH, f"--user-data-dir={PROFILE_DIR}", f"--remote-debugging-port={DEBUG_PORT}",
         "--remote-debugging-address=127.0.0.1", "--no-first-run", "--no-default-browser-check"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(40):
        if port_open():
            return
        time.sleep(0.5)
    sys.exit("Helper Chrome did not start; try again.")


if __name__ == "__main__":
    main()
