#!/usr/bin/env python3
"""Add a bot to a department roster. Usage: roster.py add "Bot Name" "Section Name" [--file departments.md]
Section must match a '## ' heading. Idempotent: adding an existing bot is a no-op.
Why a script: a roster that depends on an agent remembering to edit it drifts. Whoever creates a bot runs this in the same turn."""
import argparse, datetime, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("cmd", choices=["add"]); ap.add_argument("name"); ap.add_argument("section")
ap.add_argument("--file", default="departments.md")
a = ap.parse_args()
lines = open(a.file).read().split("\n")
if any(a.name in l for l in lines if not l.startswith("#")):
    print("already listed"); sys.exit(0)
try:
    i = next(k for k, l in enumerate(lines) if l.strip().lower() == "## " + a.section.lower())
except StopIteration:
    sys.exit("no such section: " + a.section)
j = i + 1
while j < len(lines) and not lines[j].strip():
    j += 1
last = j
while last + 1 < len(lines) and lines[last + 1].strip() and not lines[last + 1].startswith("#"):
    last += 1
lines[last] += ", " + a.name
txt = re.sub(r"Last updated .*?\.$", "Last updated " + datetime.datetime.now().strftime("%Y-%m-%d %H:%M") + ".",
             "\n".join(lines), count=1, flags=re.M)
open(a.file, "w").write(txt)
print("added", a.name, "to", a.section)
