#!/usr/bin/env python3
"""V10 (check R10, the record's statements on reproducibility): section 25 against the files as they are.

Own code. Inputs: the record (SHA-256 checked); draft/work/*.py and draft/raw/*.txt (read only, hashed); the pin
lists. Output: check/raw/V10_repro.txt. The re-run of the drafting helper's scripts is part B (work/v80_repro.py).
A. L19_FILES: each committed file's SHA-256 (first 8) and last commit against COMMITTED_PINS.tsv;
B. L19_SCRIPTS: each script's SHA-256, exact command, input commit, inputs (pinned SHA-256, first 8), raw output file
   and its SHA-256, and output count (lines; tables and data rows) against the files; scripts without a row;
C. L19_WORKING against PROVENANCE_PINS.tsv;
D. every script-made table of the record (a table with a "Source: raw/<file>, table <name>" line) against the block
   "BEGIN TABLE <name>" to "END TABLE <name>" of that raw file, line by line;
E. the stated exceptions: raw outputs without a SHA-256 in section 25 (and the count line 2091 gives), their lines
   and SHA-256 in the drafting helper's hand-back (inputs/checker/) against the files; the hand-back's lists of
   scripts and raw files against the files; l19_evidence.py (no row) and lib.py (a module); the commit the
   drafting helper's lib.py reads at. B also sets each row's inputs cell against the names the script's own source
   reads (string literals of the short names, lNN imports).
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


R = lib.record_lines()
TABLES = lib.tables(R)


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def nlines(p):
    with open(p, "rb") as f:
        d = f.read().decode("utf-8")
    n = d.count("\n")
    return n + (0 if d.endswith("\n") or not d else 1)


def raw_tables(p):
    with open(p, encoding="utf-8") as f:
        L = f.read().split("\n")
    blocks, cur, name = {}, None, None
    for x in L:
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


def tab(name):
    return [x for x in TABLES if lib.table_name(x) == name][0]


def main():
    out("V10 SECTION 25 AGAINST THE FILES - check R10 (step10-checker, own scripts); record SHA-256 %s" %
        lib.RECORD_SHA)
    P = lib.pins()
    out("")
    t = tab("L19_FILES")
    bad = []
    for ln, c in t["rows"]:
        p = c[0].strip("`")
        if p not in P:
            bad.append((ln, p, "not in COMMITTED_PINS.tsv"))
            continue
        if c[1] != P[p][0][:8] or c[2] != P[p][2]:
            bad.append((ln, p, "record %s %s, pins %s %s" % (c[1], c[2], P[p][0][:8], P[p][2])))
    out("A L19_FILES: %d rows; pinned files %d; rows differing: %d %s" % (len(t["rows"]), len(P), len(bad), bad))
    out("")
    # B ---------------------------------------------------------------------------------------------------------
    t = tab("L19_SCRIPTS")
    work = sorted(f for f in os.listdir(os.path.join(lib.DRAFT, "work")) if f.endswith(".py"))
    named = [c[0] for _, c in t["rows"]]
    out("B L19_SCRIPTS: %d rows; .py files in draft/work/: %d; files without a row: %s; rows without a file: %s" % (
        len(t["rows"]), len(work), [f for f in work if f not in named], [f for f in named if f not in work]))
    short_sha = {k: P[v][0][:8] for k, v in lib.name_map().items()}
    short_sha["ISF"] = short_sha["ISRC"]  # the drafting helper's short name for the intent-sources file
    n_ok = 0
    src_notes = []
    for ln, c in t["rows"]:
        script, s256, cmd, commit, inputs, rawcell, count = c[:7]
        p = os.path.join(lib.DRAFT, "work", script)
        res = {}
        res["script SHA-256"] = os.path.exists(p) and sha(p) == s256
        res["command"] = cmd == "python3 -I -B /home/user/a11_step10_fieldwork/draft/work/%s" % script
        res["input commit"] = commit == lib.COMMIT_FULL[:7]  # the record's cell, as it writes the pinned commit
        ib = []
        for m in re.finditer(r"([A-Za-z0-9_.\-]+) \(([0-9a-f]{8})\)", inputs):
            nm, h8 = m.group(1), m.group(2)
            if nm in short_sha and short_sha[nm] != h8:
                ib.append(nm)
        res["inputs' SHA-256"] = not ib
        # inputs as named in the cell against the names the script's own source reads (string literals) and imports
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                srcx = f.read()
            read = set(re.findall(r'"(AUDIT|STUDY|ISF|AFR|OIR|TCR|DR|SI)"', srcx))
            cell = set(re.findall(r"\b(AUDIT|STUDY|ISF|AFR|OIR|TCR|DR|SI) \([0-9a-f]{8}\)", inputs))
            imp_src = set(re.findall(r"^import (l[0-9]{2}_[a-z_]+)", srcx, re.M))
            imp_cell = set(x[:-3] for x in re.findall(r"\b(l[0-9]{2}_[a-z_]+\.py)", inputs.split("imports", 1)[1])) \
                if "imports" in inputs else set()
            if read != cell or imp_src != imp_cell:
                src_notes.append((ln, script, sorted(cell), sorted(read), sorted(imp_cell), sorted(imp_src)))
        m = re.match(r"^raw/(\S+) \(([0-9a-f]{64})\)$", rawcell)
        if m:
            rp = os.path.join(lib.DRAFT, "raw", m.group(1))
            res["raw file SHA-256"] = os.path.exists(rp) and sha(rp) == m.group(2)
            mm = re.match(r"^lines (\d+); tables (\d+)(?: \(data rows: (.*)\))?$", count)
            if mm and os.path.exists(rp):
                blocks = raw_tables(rp)
                rows_ok = True
                for part in (mm.group(3) or "").split("; "):
                    if not part:
                        continue
                    nm, n = part.rsplit(" ", 1)
                    blk = blocks.get(nm, [])
                    data = [x for x in blk if x.startswith("|")][2:]
                    if len(data) != int(n):
                        rows_ok = False
                res["output count"] = (nlines(rp) == int(mm.group(1)) and len(blocks) == int(mm.group(2)) and
                                       rows_ok)
            else:
                res["output count"] = False
        else:
            res["raw file SHA-256"] = False
            res["output count"] = False
        if all(res.values()):
            n_ok += 1
        else:
            out("B-\t%d\t%s\tdiffering: %s\t(count cell %r)" % (ln, script, [k for k, v in res.items() if not v],
                                                                 count[:80]))
    out("B rows equal to the files in every column checked: %d of %d" % (n_ok, len(t["rows"])))
    out("B inputs cell against the script's own source (committed files named as string literals; lNN imports): "
        "rows where they differ: %d" % len(src_notes))
    for ln, script, cell, read, ic, isr in src_notes:
        out("B-src\t%d\t%s\tcell %s; source %s; imports in cell %s; imports in source %s" % (ln, script, cell, read,
                                                                                            ic, isr))
    i2091 = R[2090]
    out("B the record's line 2091 on the script without a row: %s" % lib.excerpt(i2091, 0, 220)[:220])
    out("")
    # E: the stated exceptions (rows without a hash; the script without a row; the module) -----------------------
    t19 = tab("L19_SCRIPTS")
    rawdir = os.path.join(lib.DRAFT, "raw")
    raw_files = sorted(f for f in os.listdir(rawdir) if f.endswith(".txt"))
    hashed = set()
    nohash = []
    for ln, c in t19["rows"]:
        m = re.match(r"^raw/(\S+) \(([0-9a-f]{64})\)$", c[5])
        if m:
            hashed.add(m.group(1))
        elif c[5].startswith("raw/"):
            nohash.append((ln, c[0], c[5], c[6]))
    norow = [f for f in raw_files if f not in hashed and f not in [re.match(r"raw/(\S+)", x[2]).group(1)
                                                                    for x in nohash]]
    out("E raw files in draft/raw/: %d; with a SHA-256 in L19_SCRIPTS: %d; rows naming a raw file without a hash: %d "
        "%s; raw files named in no row: %s" % (len(raw_files), len(hashed), len(nohash),
                                                 [(x[0], x[1], x[2], x[3]) for x in nohash], norow))
    out("E so the raw outputs that carry no SHA-256 in section 25: %d (%s)" % (
        len(nohash) + len(norow), ", ".join([re.match(r"raw/(\S+)", x[2]).group(1) for x in nohash] + norow)))
    m = re.search(r"([A-Z][a-z]+) outputs carry no hash here", i2091)
    k = i2091.find(m.group(0)) if m else 0
    out("E the record's line 2091 says: %r" % (lib.excerpt(i2091, k, k + 300) if m else None))
    hb = os.path.join(lib.ROOT, "inputs", "checker", "DRAFTER_HANDBACK_2026-12-21.txt")
    with open(hb, encoding="utf-8") as f:
        HB = f.read().split("\n")
    hb_raw, hb_py = {}, {}
    for i, x in enumerate(HB, 1):
        m = re.match(r"^(L[0-9]{2}_[a-z_]+) ([0-9]+) ([0-9a-f]{64})$", x)
        if m:
            hb_raw[m.group(1) + ".txt"] = (i, int(m.group(2)), m.group(3))
        m = re.match(r"^([a-z0-9_]+\.py) ([0-9]+) ([0-9a-f]{64})$", x)
        if m:
            hb_py[m.group(1)] = (i, int(m.group(2)), m.group(3))
    bad = []
    for f in raw_files:
        rp = os.path.join(rawdir, f)
        h = hb_raw.get(f)
        if h is None or h[1] != nlines(rp) or h[2] != sha(rp):
            bad.append((f, h, nlines(rp), sha(rp)[:8]))
    out("E hand-back's list of raw outputs: %d entries; raw files: %d; entries differing from the files (lines, "
        "SHA-256): %d %s" % (len(hb_raw), len(raw_files), len(bad), bad))
    for f in [re.match(r"raw/(\S+)", x[2]).group(1) for x in nohash] + norow:
        h = hb_raw.get(f)
        rp = os.path.join(rawdir, f)
        out("E-hash\t%s\thand-back line %s: lines %s, SHA-256 %s\tfile: lines %d, SHA-256 %s\t%s" % (
            f, h[0] if h else None, h[1] if h else None, h[2] if h else None, nlines(rp), sha(rp),
            "EQUAL" if h and h[1] == nlines(rp) and h[2] == sha(rp) else "DIFFERENT"))
    bad = []
    for f in work:
        sp = os.path.join(lib.DRAFT, "work", f)
        h = hb_py.get(f)
        if h is None or h[1] != nlines(sp) or h[2] != sha(sp):
            bad.append((f, h, nlines(sp), sha(sp)[:8]))
    out("E hand-back's list of scripts: %d entries; .py files: %d; entries differing from the files (lines, "
        "SHA-256): %d %s" % (len(hb_py), len(work), len(bad), bad))
    sp = os.path.join(lib.DRAFT, "work", "l19_evidence.py")
    with open(sp, encoding="utf-8") as f:
        s19 = f.read()
    out("E l19_evidence.py (no row; line 2091): SHA-256 %s; hand-back line %s gives %s; its source names "
        "L19_evidence.txt as output: %s; the command stated at line 2091 is the full-path form: %s" % (
            sha(sp), hb_py.get("l19_evidence.py", (None,))[0], (hb_py.get("l19_evidence.py") or (0, 0, None))[2],
            "L19_evidence.txt" in s19,
            "python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l19_evidence.py" in i2091))
    importers = []
    for f in work:
        with open(os.path.join(lib.DRAFT, "work", f), encoding="utf-8") as fh:
            if re.search(r"^import lib\b", fh.read(), re.M):
                importers.append(f)
    with open(os.path.join(lib.DRAFT, "work", "lib.py"), encoding="utf-8") as fh:
        slib = fh.read()
    out("E lib.py (row 2118: 'imported, not run'; raw 'none (a module)'; count '-'): imported by %d of %d scripts; "
        "has a __main__ block: %s; raw file named after it: %s" % (
            len(importers), len(work) - 1, "__main__" in slib, [f for f in raw_files if "lib" in f.lower()]))
    mm = re.search(r'^COMMIT = "([0-9a-f]+)"', slib, re.M)
    out("E the drafting helper's lib.py reads every committed file at COMMIT = %s; equal to the pinned commit "
        "%s: %s; the record's 'Input commit' cell in all 24 rows: %s" % (
            mm.group(1) if mm else None, lib.COMMIT_FULL, bool(mm) and mm.group(1) == lib.COMMIT_FULL,
            sorted(set(c[3] for _, c in t19["rows"]))))
    out("")
    # C ---------------------------------------------------------------------------------------------------------
    t = tab("L19_WORKING")
    prov = {}
    with open(os.path.join(lib.ROOT, "inputs", "PROVENANCE_PINS.tsv"), encoding="utf-8") as f:
        for x in f:
            c = x.rstrip("\n").split("\t")
            if len(c) > 1 and re.fullmatch(r"[0-9a-f]{64}", c[1]):
                prov[os.path.basename(c[0])] = c[1][:8]
    cb = [(ln, c[0], c[1], prov.get(c[0])) for ln, c in t["rows"] if prov.get(c[0]) != c[1]]
    out("C L19_WORKING: %d rows; differing from PROVENANCE_PINS.tsv: %s" % (len(t["rows"]), cb))
    out("")
    # D ---------------------------------------------------------------------------------------------------------
    n_t = n_eq = 0
    for t in TABLES:
        src = t["source"] or ""
        m = re.match(r"^Source: raw/(\S+), table (\S+);", src)
        if not m:
            continue
        n_t += 1
        rp = os.path.join(lib.DRAFT, "raw", m.group(1))
        blk = raw_tables(rp).get(m.group(2)) if os.path.exists(rp) else None
        rec = R[t["start"] - 1:t["end"]]
        blk_t = [x for x in (blk or [])]
        while blk_t and not blk_t[-1].strip():
            blk_t.pop()
        while blk_t and not blk_t[0].strip():
            blk_t.pop(0)
        if blk_t == rec:
            n_eq += 1
        else:
            first = next((k for k in range(min(len(blk_t), len(rec))) if blk_t[k] != rec[k]), None)
            out("D-\t%s\trecord lines %d to %d (%d lines); raw block %s (%d lines); first differing line index %s" % (
                m.group(2), t["start"], t["end"], len(rec), m.group(1), len(blk_t), first))
    out("D script-made tables (with a 'Source: raw/...' line): %d; equal to their raw block line by line: %d" % (
        n_t, n_eq))
    out("D tables without such a line: %d (%s)" % (
        len([t for t in TABLES if not re.match(r"^Source: raw/", t["source"] or "")]),
        ", ".join("line %d" % t["start"] for t in TABLES if not re.match(r"^Source: raw/", t["source"] or ""))))
    h = lib.write_raw("V10_repro.txt", OUT)
    print("V10: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
