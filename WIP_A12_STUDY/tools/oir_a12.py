"""Open Issues Register entries that name A12. Read-only.
Usage: python3 -I -B oir_a12.py <algocore_system_dir> <out_tsv>
An entry starts at a '### <ID> — <title>' heading. OWNER = its '| Owner |' row contains the token A12;
MENTION = another line of the entry contains A12 and the Owner row does not. Writes kind, ID, title (90),
question (150), status (400) and, for MENTION, whether every occurrence is an item label (LABEL: the title starts
"A12:" or the token follows "item "), not the topic; prints the counts and the ID lists.
"""
import glob
import os
import re
import sys

A12_RE = re.compile(r"\bA12\b")


def main():
    root, out = sys.argv[1], sys.argv[2]
    oir = glob.glob(os.path.join(root, "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_*.md"))[0]
    entries, cur = [], None
    for line in open(oir, encoding="utf-8"):
        m = re.match(r"^### (A\d\d-\d+) — (.*)$", line)
        if m:
            cur = {"id": m.group(1), "title": m.group(2).strip(), "lines": []}
            entries.append(cur)
            continue
        if line.startswith("## ") or line.startswith("### "):
            cur = None
            continue
        if cur is not None:
            cur["lines"].append(line)
    rows = []
    for e in entries:
        f = {}
        for ln in e["lines"]:
            if ln.startswith("| ") and ln.count("|") >= 3:
                cells = [c.strip() for c in ln.strip().strip("|").split("|", 1)]
                if len(cells) == 2:
                    f[cells[0]] = cells[1].rstrip("|").strip()
        owner = f.get("Owner", "")
        if A12_RE.search(owner):
            kind = "OWNER"
        elif any(A12_RE.search(ln) for ln in e["lines"]) or A12_RE.search(e["title"]):
            kind = "MENTION"
        else:
            continue
        label = ""
        if kind == "MENTION":
            occ = [ln[max(0, m.start() - 5):m.start()] for ln in e["lines"] for m in A12_RE.finditer(ln)]
            title_ok = not A12_RE.search(e["title"]) or e["title"].startswith("A12:")
            label = "LABEL" if title_ok and all(o.endswith("item ") for o in occ) else "TOPIC"
        rows.append((kind, e["id"], e["title"][:90], f.get("Question or discrepancy", "")[:150],
                     f.get("Status", "")[:400], label))
    with open(out, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    print(f"ENTRIES {len(entries)}")
    for k in ("OWNER", "MENTION"):
        ids = [r[1] for r in rows if r[0] == k]
        print(f"{k} {len(ids)}: {' '.join(ids)}")
    lab = [r[1] for r in rows if r[0] == "MENTION" and r[5] == "LABEL"]
    print(f"MENTION TOPIC {sum(1 for r in rows if r[0] == 'MENTION') - len(lab)}; MENTION LABEL-ONLY {len(lab)}: {' '.join(lab)}")


if __name__ == "__main__":
    main()
