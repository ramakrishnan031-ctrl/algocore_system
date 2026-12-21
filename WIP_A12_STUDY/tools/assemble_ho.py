"""Assembles the A12 handoff evidence file from its narrative part and the three generated tables. Read-only inputs.
Usage: python3 -I -B assemble_ho.py <ho_parts.md> <table_156.md> <table_owner_text.md> <table_oir.md> <out.md>
"""
import sys

parts, t156, tot, toir, out = sys.argv[1:6]
s = open(parts, encoding="utf-8").read()
for key, path in (("{{TABLE_156}}", t156), ("{{TABLE_OT}}", tot), ("{{TABLE_OIR}}", toir)):
    assert s.count(key) == 1, key
    s = s.replace(key, open(path, encoding="utf-8").read().rstrip("\n"))
open(out, "w", encoding="utf-8").write(s)
print("WRITTEN", out.rsplit("/", 1)[-1], "LINES", s.count("\n"))
