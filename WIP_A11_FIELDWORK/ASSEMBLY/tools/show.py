#!/usr/bin/env python3
"""Print statement blocks (statement text up to its Check line; with --all, also the Draft wording) from an
evidence file, with line numbers. Usage: python3 -I -B show.py <evidence file> <ID>[,<ID>...] [--all]"""
import sys

path, ids = sys.argv[1], sys.argv[2].split(",")
full = "--all" in sys.argv
lines = open(path, encoding="utf-8").read().splitlines()
for sid in ids:
    start = next((i for i, ln in enumerate(lines) if ln.startswith("- " + sid + " ") or ln.startswith("- " + sid + ":")
                  or ln == "- " + sid), None)
    if start is None:
        print("NOT FOUND", sid)
        continue
    j = start + 1
    while j < len(lines) and not lines[j].startswith("- ") and not lines[j].startswith("#"):
        if not full and lines[j].startswith("  Check ("):
            print("%5d| %s" % (j + 1, lines[j][:300]))
            j += 1
            break
        j += 1
    end = j
    for k in range(start, end):
        if full or not lines[k].startswith("  Check ("):
            print("%5d| %s" % (k + 1, lines[k]))
    print("-----")
