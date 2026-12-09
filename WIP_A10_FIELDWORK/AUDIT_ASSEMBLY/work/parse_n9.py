import re, sys
F = "/home/claude/a10_fieldwork"
parts = {"AE": "AUDIT_AE/A10_AUDIT_AE_DRAFT.md", "AS": "AUDIT_AS/A10_AUDIT_AS_DRAFT.md",
         "AL": "AUDIT_AL/A10_AUDIT_AL_DRAFT.md", "AX": "AUDIT_AX/A10_AUDIT_AX_DRAFT.md"}
out = []
for p, f in parts.items():
    t = open(f"{F}/{f}", encoding="utf-8").read().split("\n")
    start = [i for i, l in enumerate(t) if l.startswith(f"## {p}.9")][0]
    rows = [l for l in t[start:] if l.startswith("| ") and not l.startswith("| Source") and not l.startswith("| #") and not set(l) <= set("|- ")]
    rows = [r for r in rows if not re.match(r"^\|\s*-", r)]
    for i, r in enumerate(rows, 1):
        cells = [c.strip() for c in r.strip().strip("|").split("|")]
        out.append((p, i, cells))
with open(f"{F}/AUDIT_ASSEMBLY/work/n9_rows.tsv", "w", encoding="utf-8") as w:
    for p, i, c in out:
        w.write(f"{p}\t{i}\t" + "\t".join(c) + "\n")
for p in parts:
    print(p, sum(1 for x in out if x[0] == p))
