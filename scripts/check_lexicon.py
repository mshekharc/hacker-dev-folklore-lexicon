"""Sanity checks for README.md: TOC anchors, duplicate terms, entry format, section count."""
import re
import sys
from collections import Counter
from pathlib import Path

text = Path(__file__).resolve().parents[1].joinpath("README.md").read_text(encoding="utf-8")
errors = []


def slug(heading):
    """GitHub's anchor for a heading."""
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


headings = re.findall(r"^#{2,3} (.+)$", text, re.M)
anchors = {slug(h) for h in headings}
for target in re.findall(r"\]\(#([^)]+)\)", text):
    if target not in anchors:
        errors.append(f"TOC link #{target} has no heading")

numbered = [h for h in headings if re.match(r"\d+\. ", h)]
claim = re.search(r"across (\d+) sections", text)
if claim and int(claim.group(1)) != len(numbered):
    errors.append(f"intro says {claim.group(1)} sections, found {len(numbered)}")
for i, h in enumerate(numbered, 1):
    if not h.startswith(f"{i}. "):
        errors.append(f"section numbering: expected {i}, got '{h}'")

body = text.split("## 1. ", 1)[1].split("## On Usage", 1)[0]
entries = re.findall(r"^- (.*)$", body, re.M)
terms = []
for e in entries:
    m = re.match(r"\*\*(.+?)\*\*.*? — \S", e)
    if not m:
        errors.append(f"entry format (want '- **Term** — gloss'): {e[:70]}")
        continue
    terms.append(re.sub(r"\s+", " ", m.group(1)).lower())
for term, n in Counter(terms).items():
    if n > 1:
        errors.append(f"duplicate term: {term} ({n}x)")

print(f"{len(terms)} terms, {len(numbered)} sections")
for e in errors:
    print("ERROR", e)
sys.exit(1 if errors else 0)
