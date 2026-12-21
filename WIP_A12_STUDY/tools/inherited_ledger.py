"""Inherited A12 items from A01-A10 owner rows, with their AFR row. Read-only.
Usage: python3 -I -B inherited_ledger.py <algocore_system_dir> <out_tsv>
For each topic record (A01..A10 RECONCILED TOPIC RECORD), expands the '| A12 |' owner-row cell into item IDs
(same rules as count_inherited.py), then looks each item up in that topic's '### Axx findings' section of the
Audit Findings Register and writes: topic, item, found(Y/N), classification, status, finding text (first 160 chars).
"""
import glob
import os
import re
import sys


def owner_items(path):
    items = []
    for line in open(path, encoding="utf-8"):
        if line.startswith("| A12 |"):
            cell = line.split("|")[2]
            for part in re.split(r"[,;]", cell):
                p = part.strip()
                if not p:
                    continue
                m = re.match(r"^([A-Z]+)-(\d+) to \1-(\d+)$", p)
                if m:
                    for n in range(int(m.group(2)), int(m.group(3)) + 1):
                        items.append(f"{m.group(1)}-{n:02d}")
                    continue
                m = re.match(r"^[A-Z]{2} \((.*)$", p)
                if m:
                    p = m.group(1)
                items.append(p.rstrip(")").strip())
    return items


def afr_sections(afr_path):
    sec = {}
    topic = None
    in_findings = False
    header = None
    for line in open(afr_path, encoding="utf-8"):
        m = re.match(r"^### (A\d\d) findings", line)
        if m:
            topic, in_findings, header = m.group(1), True, None
            sec[topic] = {}
            continue
        if line.startswith("### ") or line.startswith("## "):
            in_findings = False
            continue
        if in_findings and line.startswith("| "):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                header = cells
                continue
            if set(cells[0]) <= set("-: "):
                continue
            row = dict(zip(header, cells))
            sec[topic][cells[0]] = row
    return sec


def main():
    root, out = sys.argv[1], sys.argv[2]
    tw = os.path.join(root, "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION")
    afr = glob.glob(os.path.join(root, "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_*.md"))[0]
    sec = afr_sections(afr)
    n = found = 0
    with open(out, "w", encoding="utf-8") as fh:
        for f in sorted(glob.glob(os.path.join(tw, "A*/A*_RECONCILED_TOPIC_RECORD_*.md"))):
            t = os.path.basename(f)[:3]
            if t == "A11":
                continue
            for it in owner_items(f):
                base = re.sub(r"\s*\(.*$", "", it).strip()
                row = sec.get(t, {}).get(base)
                n += 1
                if row:
                    found += 1
                    fnd = row.get("Finding", "").replace("\t", " ")[:160]
                    fh.write(f"{t}\t{it}\tY\t{row.get('Classification','')[:80]}\t{row.get('Status','')[:80]}\t{fnd}\n")
                else:
                    txt = ""
                    for af in sorted(glob.glob(os.path.join(tw, f"{t}_*/{t}_AUDIT_*.md"))):
                        for line in open(af, encoding="utf-8"):
                            if line.startswith(f"| {base} |"):
                                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                                txt = " / ".join(cells[1:3]).replace("\t", " ")[:160]
                                break
                        if txt:
                            break
                    fh.write(f"{t}\t{it}\tN\tAUDIT row, no AFR finding\t\t{txt}\n")
    print(f"ITEMS {n}; FOUND IN AFR {found}; NOT FOUND {n - found}")


if __name__ == "__main__":
    main()
