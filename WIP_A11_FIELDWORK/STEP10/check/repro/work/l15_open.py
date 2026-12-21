#!/usr/bin/env python3
"""A11 step 10, drafting helper, l15: the records observations and the open points (record section 20).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l15_open.py
Inputs (git show at 10a51ac, SHA-256 checked by lib): the AUDIT (sections 13.2 and 15.4) and the Open Issues Register
(the A11 summary table, parsed by l07_oir.parse).
Method:
- AUDIT 13.2: its "#### " headings with their line ranges; the items of "RESOLUTION section 10" as 13.2 quotes them
  (lines "> n. ..."), as written.
- AUDIT 15.4: the table rows "| n | ...", cells as written (# | Kind | Subject | Places | Readings | Status); the
  status cell is given whole; the readings and places are not repeated (they stand at the AUDIT line given).
- The Open Issues Register entry for each: the summary rows whose "AUDIT IDs" cell names "RESOLUTION section 10,
  item n" or "AUDIT 15.4 row n" / "AUDIT 15.4 rows a to b, c and d" (numbers expanded); none found is "no entry".
Units: 13.2 headings; RESOLUTION section 10 items; 15.4 rows; Open Issues Register entries.
Output: raw/L15_open.txt with tables L15_13_2_PARTS, L15_13_2_RES10 and L15_15_4, and the counts.
"""
import re
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l07_oir  # noqa: E402


def expand(spec):
    """'5 to 9, 16 and 17' -> [5, 6, 7, 8, 9, 16, 17]"""
    nums = []
    for part in re.split(r",\s*|\s+and\s+", spec):
        m = re.match(r"^(\d+) to (\d+)$", part.strip())
        if m:
            nums.extend(range(int(m.group(1)), int(m.group(2)) + 1))
        elif part.strip().isdigit():
            nums.append(int(part.strip()))
    return nums


def main():
    A = lib.lines_of("AUDIT")
    O = lib.lines_of("OIR")
    out = ["L15 open: AUDIT (SHA-256 %s) and OIR (SHA-256 %s) at %s" % (lib.sha_of("AUDIT"), lib.sha_of("OIR"),
                                                                      lib.COMMIT[:7]), ""]
    _, _, summary, _ = l07_oir.parse(O)
    res10 = {}
    r154 = {}
    for ln, c in summary:
        eid, ids = c[0].strip(), c[1]
        for m in re.finditer(r"RESOLUTION section 10, item (\d+)", ids):
            res10.setdefault(int(m.group(1)), []).append(eid)
        for m in re.finditer(r"AUDIT 15\.4 rows? ((?:\d+)(?:(?: to |, | and )\d+)*)", ids):
            for n in expand(m.group(1)):
                r154.setdefault(n, [])
                if eid not in r154[n]:
                    r154[n].append(eid)
    a, b = lib.subsection_bounds(A, "13.2")
    heads = [(i + 1, A[i][5:].strip()) for i in range(a - 1, b) if A[i].startswith("#### ")]
    out.append("AUDIT 13.2: lines %d to %d; headings %d" % (a, b, len(heads)))
    out.append("BEGIN TABLE L15_13_2_PARTS")
    out.append("| 13.2 heading, as written | AUDIT lines |")
    out.append("|---|---|")
    for j, (ln, h) in enumerate(heads):
        end = heads[j + 1][0] - 1 if j + 1 < len(heads) else b
        out.append("| %s | %d to %d |" % (h, ln, end))
    out.append("END TABLE L15_13_2_PARTS")
    r = next(ln for ln, h in heads if h.startswith("RESOLUTION section 10"))
    items = []
    for i in range(r, b):
        m = re.match(r"^> (\d+)\. (.*)$", A[i])
        if m and not m.group(2).startswith("RECORDS OBSERVATIONS FOR THE AUDIT COMMIT"):
            items.append((i + 1, int(m.group(1)), m.group(2)))
    out.append("RESOLUTION section 10 items quoted in 13.2: %d" % len(items))
    out.append("BEGIN TABLE L15_13_2_RES10")
    out.append("| Item | As 13.2 quotes it | AUDIT line | Open Issues Register entry |")
    out.append("|---|---|---|---|")
    for ln, n, t in items:
        out.append("| %d | %s | %d | %s |" % (n, t, ln, ", ".join(res10.get(n, [])) or "no entry"))
    out.append("END TABLE L15_13_2_RES10")
    a, b = lib.subsection_bounds(A, "15.4")
    rows = [(i + 1, lib.split_row(A[i])) for i in range(a - 1, b) if re.match(r"^\| \d+ \|", A[i])]
    nums = [int(c[0]) for _, c in rows]
    out.append("AUDIT 15.4: lines %d to %d; rows %d; numbered 1 to %d in order: %s" % (
        a, b, len(rows), len(rows), "yes" if nums == list(range(1, len(rows) + 1)) else "NO"))
    kinds = {}
    stats = {}
    out.append("BEGIN TABLE L15_15_4")
    out.append("| # | Kind | Subject | Status, as written | AUDIT line | Open Issues Register entry |")
    out.append("|---|---|---|---|---|---|")
    odd = []
    for ln, c in rows:
        n = int(c[0])
        if len(c) != 6:
            odd.append("row %d (AUDIT line %d): %d cells" % (n, ln, len(c)))
        kinds[c[1].strip()] = kinds.get(c[1].strip(), 0) + 1
        st = c[-1].strip()
        key = st if len(st) <= 40 else "other (longer status text)"
        stats[key] = stats.get(key, 0) + 1
        out.append("| %d | %s | %s | %s | %d | %s |" % (n, c[1].strip(), c[2].strip(), st, ln,
                                                       ", ".join(r154.get(n, [])) or "no entry"))
    out.append("END TABLE L15_15_4")
    out.append("15.4 rows with other than 6 cells (status taken as the last cell): %s" % (odd or "none"))
    out.append("15.4 rows by kind (unit: rows): " + "; ".join("%s %d" % (k, v) for k, v in sorted(kinds.items())))
    out.append("15.4 rows by status (unit: rows; a status over 40 characters counted as other): " +
               "; ".join("%s %d" % (k, v) for k, v in sorted(stats.items())))
    out.append("15.4 rows with an Open Issues Register entry: %s; without: %s" % (
        [n for n in nums if n in r154], [n for n in nums if n not in r154]))
    lib.write_raw("L15_open.txt", out)


if __name__ == "__main__":
    main()
