#!/usr/bin/env python3
"""V80 compare (part B, check R10): the outputs of the copies in check/repro/ against their draft/ counterparts, byte
for byte; section 25's statements against the copies and their runs; draft/ untouched.

Own code. Reads check/repro/ (raw/, work/, work/cache/, the record copy), draft/ (raw/, work/, work/cache/, the record),
inputs/checker/DRAFTER_OUTPUT_PINS.tsv and DRAFTER_HANDBACK_2026-12-21.txt, check/raw/V80_repro_changes.txt (the
changes made by work/v80_repro.py). Writes check/raw/V80_repro_compare.txt:
A. every output file of the copies against its draft/ counterpart (file, both SHA-256, EQUAL or DIFFERENT; for a
   difference the first differing lines, at most 6), and files found on one side only;
B. for each row of table L19_SCRIPTS (and l19_evidence.py, line 2091): the original's SHA-256 against the row; the copy
   equal to the original once the listed changes are undone; the command run (the row's, with draft/work/ read as
   check/repro/work/); the commit the copy's lib.py reads at; the output count of the copy's raw file against the row;
C. every file of draft/ against DRAFTER_OUTPUT_PINS.tsv after the runs (nothing written there).
"""
import difflib
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

REPRO = os.path.join(lib.CHECK, "repro")
FW = "/home/user/a11_step10_fieldwork"
OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def rd(p):
    with open(p, "rb") as f:
        return f.read()


def nlines(b):
    d = b.decode("utf-8")
    return d.count("\n") + (0 if d.endswith("\n") or not d else 1)


def files_under(root, skip=()):
    res = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if os.path.join(dp, d) not in skip]
        for f in fn:
            res.append(os.path.relpath(os.path.join(dp, f), root))
    return sorted(res)


def first_diffs(a, b, k=6):
    A = a.decode("utf-8", "replace").split("\n")
    B = b.decode("utf-8", "replace").split("\n")
    res = []
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        for d in range(max(i2 - i1, j2 - j1)):
            la = A[i1 + d] if i1 + d < i2 else "(none)"
            lb = B[j1 + d] if j1 + d < j2 else "(none)"
            res.append("    draft line %s: %s\n    copy  line %s: %s" % (
                i1 + d + 1 if i1 + d < i2 else "-", lib.excerpt(la, 0, 170),
                j1 + d + 1 if j1 + d < j2 else "-", lib.excerpt(lb, 0, 170)))
            if len(res) >= k:
                return res
    return res


def raw_tables(text):
    blocks, cur, name = {}, None, None
    for x in text.split("\n"):
        m = re.match(r"^BEGIN TABLE (\S+)$", x)
        if m:
            name, cur = m.group(1), []
            continue
        m = re.match(r"^END TABLE (\S+)$", x)
        if m and cur is not None:
            blocks[name] = cur
            cur, name = None, None
            continue
        if cur is not None:
            cur.append(x)
    return blocks


def main():
    out("V80 COMPARE - part B (step10-checker, own script): outputs of the copies in check/repro/ against draft/")
    out("")
    # A ----------------------------------------------------------------------------------------------------------
    pairs = []
    for sub in ("raw", os.path.join("work", "cache")):
        d1, d2 = os.path.join(lib.DRAFT, sub), os.path.join(REPRO, sub)
        f1 = set(os.listdir(d1)) if os.path.isdir(d1) else set()
        f2 = set(os.listdir(d2)) if os.path.isdir(d2) else set()
        out("A %s/: draft %d files; copies %d files; only in draft: %s; only in the copies: %s" % (
            sub, len(f1), len(f2), sorted(f1 - f2), sorted(f2 - f1)))
        pairs += [(os.path.join(sub, f), os.path.join(d1, f), os.path.join(d2, f)) for f in sorted(f1 & f2)]
    rn = os.path.basename(lib.RECORD)
    pairs.append((rn + " (the record; l95_insert.py's copy works on check/repro/)", lib.RECORD,
                  os.path.join(REPRO, rn)))
    n_eq = n_diff = 0
    diff_names = []
    out("A file | SHA-256 draft | SHA-256 copy | verdict")
    for name, p1, p2 in pairs:
        b1, b2 = rd(p1), rd(p2)
        ok = b1 == b2
        n_eq += ok
        n_diff += not ok
        out("A\t%s\t%s\t%s\t%s" % (name, sha_b(b1), sha_b(b2), "EQUAL" if ok else "DIFFERENT"))
        if not ok:
            diff_names.append(name)
            out("  lines: draft %d, copy %d; first differing lines:" % (nlines(b1), nlines(b2)))
            for x in first_diffs(b1, b2):
                out(x)
    out("A files compared: %d; EQUAL %d; DIFFERENT %d %s" % (len(pairs), n_eq, n_diff, diff_names))
    other = [f for f in files_under(REPRO) if not (f.startswith("raw" + os.sep) or f.startswith(
        os.path.join("work", "cache") + os.sep) or f == rn or (f.startswith("work" + os.sep) and f.endswith(".py")))]
    out("A other files under check/repro/ (not outputs compared above): %s" % other)
    out("")
    # B ----------------------------------------------------------------------------------------------------------
    R = lib.record_lines()
    t = [x for x in lib.tables(R) if lib.table_name(x) == "L19_SCRIPTS"][0]
    with open(os.path.join(lib.RAW, "V80_repro_changes.txt"), encoding="utf-8") as f:
        CH = [x.split(" | ") for x in f.read().split("\n") if re.match(r"^[a-z0-9_]+\.py \| \d+ \| ", x)]
    CH = [c for c in CH if len(c) == 4 and not re.fullmatch(r"[0-9a-f]{64}", c[2])]
    rows = [(ln, c) for ln, c in t["rows"]]
    rows.append((2091, ["l19_evidence.py", "(no row; line 2091)",
                        "python3 -I -B %s/draft/work/l19_evidence.py" % FW, "-", "-", "raw/L19_evidence.txt", "-"]))
    hb = {}
    with open(os.path.join(lib.ROOT, "inputs", "checker", "DRAFTER_HANDBACK_2026-12-21.txt"), encoding="utf-8") as f:
        for i, x in enumerate(f.read().split("\n"), 1):
            m = re.match(r"^(L[0-9]{2}_[a-z_]+) ([0-9]+) ([0-9a-f]{64})$", x)
            if m:
                hb[m.group(1) + ".txt"] = (i, int(m.group(2)), m.group(3))
    lib_copy = rd(os.path.join(REPRO, "work", "lib.py")).decode("utf-8")
    mc = re.search(r'^COMMIT = "([0-9a-f]+)"', lib_copy, re.M)
    out("B the copies' lib.py reads every committed file at COMMIT = %s (equal to the pinned commit: %s)" % (
        mc.group(1) if mc else None, bool(mc) and mc.group(1) == lib.COMMIT_FULL))
    out("B script | original's SHA-256 = row | copy = original with the listed changes undone | command run = row's "
        "(draft/work/ read as check/repro/work/) | copy's raw file: lines, tables, data rows = row (or hand-back)")
    n_all = 0
    for ln, c in rows:
        script, s256, cmd, commit, inputs, rawcell, count = c[:7]
        po = os.path.join(lib.DRAFT, "work", script)
        pc = os.path.join(REPRO, "work", script)
        bo, bc = rd(po), rd(pc)
        sha_ok = sha_b(bo) == s256 if re.fullmatch(r"[0-9a-f]{64}", s256) else "no hash in the row"
        Lc = bc.decode("utf-8").split("\n")
        for f_, line_, before, after in CH:
            if f_ == script and Lc[int(line_) - 1] == after:
                Lc[int(line_) - 1] = before
        undo_ok = "\n".join(Lc).encode("utf-8") == bo
        ran = "python3 -I -B %s/check/repro/work/%s" % (FW, script)
        cmd_ok = cmd.replace("%s/draft/work/" % FW, "%s/check/repro/work/" % FW) == ran if cmd.startswith(
            "python3 -I -B /") else "row: %s" % cmd
        m = re.match(r"^raw/(\S+)", rawcell)
        cnt = "-"
        if m:
            rp = os.path.join(REPRO, "raw", m.group(1))
            if os.path.exists(rp):
                b = rd(rp)
                blocks = raw_tables(b.decode("utf-8"))
                dr = ["%s %d" % (k, len([x for x in v if x.startswith("|")][2:])) for k, v in blocks.items()]
                mine = "lines %d; tables %d%s" % (nlines(b), len(blocks), (" (data rows: %s)" % "; ".join(dr))
                                                  if dr else "")
                if count.startswith("lines "):
                    cnt = "EQUAL" if mine == count else "DIFFERENT (row %r, copy %r)" % (count, mine)
                else:
                    h = hb.get(m.group(1))
                    cnt = "row %r; hand-back line %s gives %s lines; copy %d lines: %s" % (
                        count, h[0] if h else None, h[1] if h else None, nlines(b),
                        "EQUAL" if h and h[1] == nlines(b) else "DIFFERENT")
            else:
                cnt = "copy's raw file missing"
        ok = sha_ok in (True, "no hash in the row") and undo_ok and cmd_ok is True and (cnt == "-" or "EQUAL" in cnt
                                                                                       and "DIFFERENT" not in cnt)
        n_all += bool(ok)
        out("B\t%d\t%s\t%s\t%s\t%s\t%s" % (ln, script, sha_ok, undo_ok, cmd_ok, cnt))
    out("B rows (24, and l19_evidence.py) where every item holds: %d of %d" % (n_all, len(rows)))
    out("")
    # C ----------------------------------------------------------------------------------------------------------
    pins = {}
    with open(os.path.join(lib.ROOT, "inputs", "checker", "DRAFTER_OUTPUT_PINS.tsv"), encoding="utf-8") as f:
        for x in f:
            c = x.rstrip("\n").split("\t")
            if len(c) == 4 and c[0] == "file":
                pins[c[3]] = (c[1], int(c[2]))
    have = ["draft/" + f for f in files_under(lib.DRAFT)]
    bad = []
    for p in have:
        b = rd(os.path.join(lib.ROOT, p))
        if p not in pins:
            bad.append((p, "not in the pins"))
        elif pins[p] != (sha_b(b), len(b)):
            bad.append((p, "differs"))
    missing = [p for p in pins if p.startswith("draft/") and p not in have]
    out("C draft/ after the runs: %d files; pinned draft/ files: %d; differing or unpinned: %s; pinned but missing: %s"
        % (len(have), len([p for p in pins if p.startswith("draft/")]), bad, missing))
    h = lib.write_raw("V80_repro_compare.txt", OUT)
    print("V80 compare: written; SHA-256 %s; EQUAL %d, DIFFERENT %d" % (h, n_eq, n_diff))


if __name__ == "__main__":
    main()
