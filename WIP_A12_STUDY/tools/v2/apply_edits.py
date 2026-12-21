"""Apply exact old->new replacements from an edits file to a target file.
Usage: python3 -I -B apply_edits.py <target.md> <edits.py>
The edits file defines EDITS = [(old, new), ...]; each old must occur exactly once."""
import sys, runpy
target, edits_file = sys.argv[1], sys.argv[2]
edits = runpy.run_path(edits_file)["EDITS"]
text = open(target, encoding="utf-8").read()
bad = 0
for i, (old, new) in enumerate(edits, 1):
    n = text.count(old)
    if n != 1:
        print(f"EDIT {i}: old text found {n} times: {old[:80]!r}")
        bad += 1
        continue
    text = text.replace(old, new)
if bad:
    print(f"FAILED: {bad} edit(s) not applied; file not written")
    sys.exit(1)
open(target, "w", encoding="utf-8").write(text)
print(f"APPLIED {len(edits)} edits to {target}")
