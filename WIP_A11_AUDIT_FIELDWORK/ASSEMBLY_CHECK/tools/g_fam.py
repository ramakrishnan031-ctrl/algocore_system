"""Check IS-file section 5 (family coverage) against the AUDIT's n.1.3 rows and the checks' section D family tables.
Usage: python3 -I -B g_fam.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g_check as G  # noqa: E402

AUDIT = G.F + "/ASSEMBLY/A11_AUDIT_2026-12-16.md"


def table_after(lines, start_rx, stop_rx):
    s = next((i for i, l in enumerate(lines) if re.match(start_rx, l)), None)
    if s is None:
        return []
    rows = []
    for l in lines[s + 1:]:
        if re.match(stop_rx, l):
            break
        if l.startswith("| ") and not l.startswith("|---"):
            rows.append(G.split_md(l))
    return rows if start_rx.startswith("^\\| Family") else rows[1:]  # drop header


def main():
    isrows, mapping, islines = G.parse_is()
    s5 = next(i for i, l in enumerate(islines) if l.startswith("## 5."))
    fam = []
    for l in islines[s5:]:
        if l.startswith("## 6."):
            break
        if l.startswith("| ") and not l.startswith("|---") and not l.startswith("| Family |"):
            fam.append(G.split_md(l))
    print("family rows:", len(fam))
    audit = open(AUDIT, encoding="utf-8").read().split("\n")
    part_rows = {}
    for k in range(1, 8):
        n = k + 4
        part_rows[k] = table_after(audit, r"^#### %d\.1\.3 " % n, r"^#### ")
    check_rows = {}
    for k in range(1, 8):
        txt = G.read(G.CHECKS["AU%d" % k]).split("\n")
        sd = next(i for i, l in enumerate(txt) if l.startswith("## Section D"))
        check_rows[k] = table_after(txt[sd:], r"^\| Family", r"^\s*$")
    for k in range(1, 8):
        print("AU%d: AUDIT 1.3 rows %d; check D family rows %d" % (k, len(part_rows[k]), len(check_rows[k])))
    for i, row in enumerate(fam):
        name, found, added = row[0], row[1], row[2]
        segs = re.split(r"; (?=\*\*AU[1-7]:\*\*)", found)
        flags = []
        for sg in segs:
            m = re.match(r"\*\*AU([1-7]):\*\* (.*)$", sg, re.S)
            if not m:
                flags.append("SEG?")
                continue
            k = int(m.group(1))
            t = re.sub(r" \(IS: [^)]*\)$", "", m.group(2)).rstrip()
            cut = t.endswith("…")
            t = t.rstrip("…")
            pr = part_rows[k][i] if i < len(part_rows[k]) else None
            if pr is None:
                flags.append("AU%d:NO_ROW" % k)
                continue
            cell = pr[2] if len(pr) > 2 else ""
            if not cell.startswith(t):
                # find first difference
                j = 0
                while j < min(len(t), len(cell)) and t[j] == cell[j]:
                    j += 1
                flags.append("AU%d:NOT_PREFIX@%d(row '%s')" % (k, j, pr[0][:25]))
        asegs = [x.strip() for x in added.split(";")]
        for sg in asegs:
            m = re.match(r"AU([1-7]): (.*)$", sg)
            if not m:
                continue
            k = int(m.group(1))
            cr = check_rows[k][i] if i < len(check_rows[k]) else None
            last = cr[-1] if cr else None
            if last is None or last.strip() != m.group(2).strip():
                flags.append("ADDED AU%d: '%s' vs check '%s'" % (k, m.group(2)[:40], (last or "")[:40]))
        print("FAM %d %s: %s" % (i + 1, name[:30], "; ".join(flags) or "OK"))


if __name__ == "__main__":
    main()
