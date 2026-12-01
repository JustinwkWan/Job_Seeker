#!/usr/bin/env python3
"""Render a plain-text/markdown cover letter (paragraphs separated by blank lines) to a one-page US Letter PDF.

    python3 scripts/cover_letter_pdf.py applications/<dir>/cover_letter.md

Writes cover_letter.pdf next to the input as Justin_Wan_Cover_Letter_<Company>.pdf when --company is given.
Only blank-line paragraphs and single line breaks are honored; '#' headings and '**' are stripped.
"""
import argparse, html, pathlib, re
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("--company", default="")
a = ap.parse_args()
src = pathlib.Path(a.src)
text = src.read_text()
text = re.sub(r"^#.*\n", "", text, flags=re.M).replace("**", "")
paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
body = "".join("<p>" + "<br>".join(html.escape(l) for l in p.splitlines()) + "</p>" for p in paras)
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{font-family:Georgia,'Times New Roman',serif;font-size:11pt;line-height:1.45;margin:0;color:#111}}
p{{margin:0 0 11pt}}
</style></head><body>{body}</body></html>"""
name = f"Justin_Wan_Cover_Letter_{re.sub(r'[^A-Za-z0-9]', '', a.company)}.pdf" if a.company else "cover_letter.pdf"
out = src.with_name(name)
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.set_content(page)
    pg.pdf(path=str(out), format="Letter", margin={"top": "0.9in", "bottom": "0.9in", "left": "1in", "right": "1in"})
    b.close()
print(out)
