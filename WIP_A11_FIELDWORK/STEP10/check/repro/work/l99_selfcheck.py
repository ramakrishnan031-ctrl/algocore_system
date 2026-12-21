#!/usr/bin/env python3
"""A11 step 10, drafting helper, l99: the scripted parts of the self-check R1 to R10 (drafter brief, section 4).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l99_selfcheck.py
Inputs: the record (draft/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md); the raw files in draft/raw/; the committed files
at 10a51ac (lib, SHA-256 checked); the drafting helper's cached copies (draft/work/cache/, SHA-256 checked here
against inputs/COMMITTED_PINS.tsv); PROGRESS_LOG.md (read only).
Checks (each prints its evidence; nothing in the record or the raw files is changed, except that R10 re-runs the
list scripts, which rewrite their own raw files):
R1 the AUDIT records in the record's tables: ISSUE rows (L09_ISSUES_AU1..7), UNKNOWN rows (L08_UNKNOWN_RECORDS) and
   MATCH IDs (L02_MATCH) against lib.audit_records: each record once, all 333; FP-41 named as retired.
R2 the register entries: L07_OIR_CLOSURE against the register's 85 entries; L14_GROUPS and L14_UNKNOWN against the
   Audit Findings Register's 208 rows, with status and treatment cells equal to the register's cells 14 and 15.
R3 the figures of the 23.2 table and other key counts against their raw files (fixed phrases in each).
R4 every double-quoted passage of 20 characters or more in the record's prose and in its table rows not made by a
   script (quotation marks paired in order along the line; an escaped bar also read as a bar; rows of script-made
   blocks left out, l95_insert.py checks them verbatim) found word for word in a committed file (split at an
   ellipsis); passages
   that are a file name or a command are listed apart, not checked; every "<file> line(s) N" citation within the
   file's length.
R5 the parts' headings in order, with their sections.
R6 phrases to review: "AGREED in part", "approved" and "requirement" in the prose, each line listed.
R7 L07_OIR_CLOSURE: the five fields present in every row.
R8 the labels S9-P01, S9-P04, S9-X02 and S9-X03 in 23.2; each deviation row's pointer resolving to a line that names
   it.
R9 PROGRESS_LOG.md: the drafting helper's backup lines, each "SAVED AND VERIFIED".
R10 every list script re-run twice; the SHA-256 of its raw output before, after the first and after the second run.
Output: raw/L99_selfcheck.txt.
"""
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l04_afr  # noqa: E402
import l07_oir  # noqa: E402

DRAFT = os.path.join(lib.F, "draft")
WORK = os.path.join(lib.F, "check", "repro", "work")
REC = os.path.join(DRAFT, "A11_RECONCILED_TOPIC_RECORD_2026-12-20.md")
CACHE = os.path.join(WORK, "cache")
ID = re.compile(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d)\b")
NOTQ = re.compile(r"^(?:[A-Za-z0-9_./-]+\.(?:txt|md|py|tsv|csv|yaml|json)|(?:git|python3) [^ ].*)$")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def tables():
    T = {}
    for n in sorted(os.listdir(lib.RAW)):
        if not n.endswith(".txt") or n == "L99_selfcheck.txt":
            continue
        with open(os.path.join(lib.RAW, n), encoding="utf-8") as f:
            L = f.read().split("\n")
        cur = None
        for l in L:
            if l.startswith("BEGIN TABLE "):
                cur = l[12:].strip()
                T[cur] = []
            elif l.startswith("END TABLE "):
                cur = None
            elif cur and l.startswith("|") and not lib.is_sep_row(l):
                T[cur].append(lib.split_row(l))
    return {k: v[1:] for k, v in T.items()}  # header row dropped


def main():
    out = ["L99 self-check (scripted parts), record %s" % os.path.basename(REC), ""]
    with open(REC, encoding="utf-8") as f:
        R = f.read().split("\n")
    T = tables()
    A = lib.lines_of("AUDIT")
    recs = lib.audit_records(A)
    allids = {r["id"]: lib.record_result(r) for r in recs}
    # R1
    iss = [r[0] for k in sorted(T) if k.startswith("L09_ISSUES_AU") for r in T[k]]
    unk = [r[0] for r in T["L08_UNKNOWN_RECORDS"]]
    mat = []
    for r in T["L02_MATCH"]:
        if r[0].strip() == "Total":
            continue
        mat.extend(ID.findall(" ".join(r[2:])))
    union = iss + unk + mat
    ok1 = (len(iss) == len(set(iss)) == 194 and len(unk) == len(set(unk)) == 14 and len(mat) == len(set(mat)) == 125
           and len(union) == len(set(union)) == 333 and set(union) == set(allids)
           and all(allids[x] == "ISSUE" for x in iss) and all(allids[x] == "UNKNOWN / NOT ESTABLISHED" for x in unk)
           and all(allids[x] == "MATCH" for x in mat))
    fp41 = [i + 1 for i, l in enumerate(R) if "FP-41" in l and "retired" in l]
    out.append("R1 ISSUE rows %d (distinct %d); UNKNOWN rows %d; MATCH IDs %d; union %d, equal to the AUDIT's records "
               "with matching results: %s; lines naming FP-41 as retired: %d" % (
                   len(iss), len(set(iss)), len(unk), len(mat), len(set(union)), "yes" if ok1 else "NO", len(fp41)))
    # R1 field mapping: each ISSUE and UNKNOWN row's result as headed and its title against the record's AUDIT
    # heading, re-read here ("##### <ID> — " lines, assembly markers removed); the heading's KNOWN DEFECT phrase
    # against the derived class (L03_KD_DERIVED); the heading's severity words against 14.2's printed lists
    # (L03_KD_PRINTED)
    heads = {}
    for j, l in enumerate(A):
        m = re.match(r"^##### ((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d) — (.*)$", l)
        if m:
            heads.setdefault(m.group(1), []).append(m.group(2))
    rows1 = [(r[0], r[1], r[2]) for k in sorted(T) if k.startswith("L09_ISSUES_AU") for r in T[k]]
    rows1 += [(r[0], r[2], r[3]) for r in T["L08_UNKNOWN_RECORDS"]]
    badh = [rid for rid, note, title in rows1
            if not any(lib.strip_markers(h).strip() == "%s (%s)" % (title, note) for h in heads.get(rid, []))]
    out.append("R1 rows of L09_ISSUES_AU1..7 and L08_UNKNOWN_RECORDS: %d; result as headed and title equal to the "
               "record's AUDIT heading (markers removed): %d; not equal: %s" % (
                   len(rows1), len(rows1) - len(badh), badh or "none"))
    kd = {}
    for r in T["L03_KD_DERIVED"]:
        for x in ID.findall(r[4]):
            kd[x] = r[0]
    nkd, badkd = 0, []
    for rid, note, title in rows1:
        m = re.search(r"KNOWN DEFECT (contested|considered, not given|not considered|given)", note)
        if m:
            nkd += 1
            if kd.get(rid) != m.group(1):
                badkd.append((rid, m.group(1), kd.get(rid)))
    out.append("R1 headings naming a KNOWN DEFECT position: %d; equal to the record's class in L03_KD_DERIVED: %d; "
               "not equal: %s" % (nkd, nkd - len(badkd), badkd or "none"))
    lat, mino = set(), set()
    for r in T["L03_KD_PRINTED"]:
        if r[0].startswith("AU"):
            lat |= set(ID.findall(r[6]))
            mino |= set(ID.findall(r[7]))
    nsev, badsev = 0, []
    for rid, note, title in rows1:
        for w, S in (("latent", lat), ("minor", mino)):
            if re.search(r"\b%s\b" % w, note, re.I):
                nsev += 1
                if rid not in S:
                    badsev.append((rid, w))
    out.append("R1 severity words in the headings' result notes (latent, minor; case ignored): %d; the record in "
               "14.2's printed list for that word: %d; not in it: %s" % (nsev, nsev - len(badsev), badsev or "none"))
    # R2
    O = lib.lines_of("OIR")
    _, _, _, entries = l07_oir.parse(O)
    clos = [r[0] for r in T["L07_OIR_CLOSURE"]]
    ok2a = clos == [e["id"] for e in entries] and len(clos) == 85
    q = [r[0] for r in T["L07_OIR_Q"]] + [r[0] for r in T["L07_OIR_B22"]]
    ok2b = q == ["A11-%02d" % n for n in range(1, 84)]
    AF = lib.lines_of("AFR")
    _, _, frows = l04_afr.afr_rows(AF)
    afr = {c[0].strip(): (c[13].strip(), c[14].strip()) for _, c in frows}
    g = []
    bad = []
    for r in T["L14_GROUPS"]:
        for x in r[2].split(", "):
            g.append(x)
            if afr.get(x, ("", ""))[1] != r[5]:
                bad.append(x)
    for r in T["L14_UNKNOWN"]:
        g.append(r[0])
        if afr.get(r[0]) != (r[2], r[3]):
            bad.append(r[0])
    ok2c = len(g) == len(set(g)) == 208 and set(g) == set(afr) and not bad
    out.append("R2 OIR entries in L07_OIR_CLOSURE: %d, equal to the register's in order: %s; L07_OIR_Q + L07_OIR_B22 = "
               "A11-01..A11-83 in order: %s; AFR entries in L14_GROUPS + L14_UNKNOWN: %d distinct, equal to the "
               "register's 208 with equal status/treatment cells: %s %s" % (
                   len(clos), "yes" if ok2a else "NO", "yes" if ok2b else "NO", len(set(g)), "yes" if ok2c else "NO",
                   bad or ""))
    # R3
    checks = [
        ("L02_records.txt", "Total: script 194 / 14 / 125 / 333", "| 333 records | 333 |"),
        ("L05_points.txt", "rows with a key A-nnn: 197; distinct keys: 197", "| 197 points | 197 |"),
        ("L12_handoffs.txt", "rows 169; distinct 169", "| 169 inherited items | 169 |"),
        ("L12_handoffs.txt", "rows 29; distinct 29", "| 29 earlier-topic entries | 29 |"),
        ("L04_afr.txt", "208 rows; distinct 208", "| 208 Audit Findings Register entries | 208 |"),
        ("L03_kd_severity.txt", "Printed totals: latent 129 records; minor 13 records", "| 129 \"latent\" | 129 |"),
        ("L10_ic_rs.txt", "IC rows 32; distinct 32", "| IC-001 to IC-032 | 32, each once |"),
        ("L10_ic_rs.txt", "RS rows 15; distinct 15", "| RS-01 to RS-15 | 15, each once |"),
        ("L07_oir.txt", "entries (### headings): 85; distinct: 85", "| A11-01 to A11-85 | 85, each once, in order |"),
        ("L13_decisions.txt", "records named in treatment answers: 194; distinct 194",
         "194 records named in treatment"),
        ("L13_decisions.txt", "treatment groups (distinct Bnn-TGn): 80", "80 treatment groups"),
        ("L14_treatments.txt", "treatment cells in the standard form: 193; other wording: 1", "193 records have the"),
        ("L15_open.txt", "rows 18; numbered 1 to 18 in order: yes", "18 rows (unit: rows of AUDIT 15.4)"),
        ("L16_carried.txt", "named in some 2.3 row: 7 of 14", "7 are named in some 2.3 row"),
        ("L17_deviations.txt", "rows: 58", "58 rows (unit: deviation and event rows)"),
        ("L21_closure.txt", "(ranges expanded): 85", "(85 entries, ranges expanded)"),
    ]
    rec_text = "\n".join(R)
    n3 = 0
    for fn, rawp, recp in checks:
        with open(os.path.join(lib.RAW, fn), encoding="utf-8") as f:
            rt = f.read()
        ok = rawp in rt and recp in rec_text
        n3 += ok
        out.append("R3 %s: raw \"%s\" %s; record \"%s\" %s" % (fn, rawp, "found" if rawp in rt else "NOT FOUND", recp,
                                                              "found" if recp in rec_text else "NOT FOUND"))
    out.append("R3 checks passed: %d of %d" % (n3, len(checks)))
    # R4
    pins = {}
    with open(os.path.join(lib.F, "inputs", "COMMITTED_PINS.tsv"), encoding="utf-8") as f:
        for line in f:
            if line.strip() and not line.startswith("#"):
                c = line.rstrip("\n").split("\t")
                pins[os.path.basename(c[0])] = c[1]
    texts = {}
    for n in sorted(os.listdir(CACHE)):
        p = os.path.join(CACHE, n)
        if pins.get(n) != sha(p):
            out.append("R4 cache file %s: SHA-256 MISMATCH" % n)
            continue
        with open(p, encoding="utf-8") as f:
            texts[n] = f.read()
    allt = "\n".join(texts.values())
    nq = 0
    miss = []
    notq = []
    nested = []
    blocklines = set()
    for n in sorted(os.listdir(lib.RAW)):
        if not n.endswith(".txt") or n in ("L99_selfcheck.txt", "L95_insert.txt"):
            continue
        with open(os.path.join(lib.RAW, n), encoding="utf-8") as f:
            inb = False
            for x in f.read().split("\n"):
                if x.startswith("BEGIN TABLE "):
                    inb = True
                elif x.startswith("END TABLE "):
                    inb = False
                elif inb:
                    blocklines.add(x)
    hand_rows = 0
    for i, l in enumerate(R):
        if l.startswith("|"):
            if l in blocklines or lib.is_sep_row(l):
                continue
            hand_rows += 1
        # quotation marks paired in order along the line (1st with 2nd, 3rd with 4th, ...); a pair whose inner text
        # ends in a space, followed by a pair whose inner text starts with a space or a punctuation mark, is a
        # quotation with a quoted word inside it ("A "B" C"): the two pairs are joined and checked as one passage
        ms = list(re.finditer(r'"([^"]*)"', l))
        spans = []
        k = 0
        while k < len(ms):
            s, e = ms[k].start(1), ms[k].end(1)
            while (l[s:e].endswith(" ") and k + 1 < len(ms)
                   and re.match(r"[ ,.;:)]", ms[k + 1].group(1) or "x")):
                k += 1
                e = ms[k].end(1)
                nested.append(i + 1)
            spans.append(l[s:e])
            k += 1
        for qt in spans:
            if len(qt) < 20:
                continue
            if NOTQ.match(qt):
                notq.append((i + 1, qt))
                continue
            nq += 1
            parts = [p.strip(" .") for p in re.split(r"\.\.\.|…|\[\.\.\.\]", qt) if len(p.strip(" .")) >= 12]
            if not parts or not all(p in allt or p.replace("\\|", "|") in allt for p in parts):
                miss.append((i + 1, qt[:100]))
    out.append("R4 quoted passages checked (quotation marks paired in order along each prose line and each table row "
               "not made by a script, %d such rows; inner text of 20 characters or more): %d; not found word for word: "
               "%d" % (hand_rows, nq, len(miss)))
    for ln, qt in miss:
        out.append("R4   record line %d: \"%s\"" % (ln, qt))
    out.append("R4 file names and commands in quotation marks (not quotations, not checked): %d %s" % (
        len(notq), notq or ""))
    out.append("R4 quotations with a quoted word inside, joined and checked as one passage: %d, record lines %s" % (
        len(nested), sorted(set(nested))))
    lens = {"AUDIT": len(A), "OIR": len(O), "AFR": len(AF), "TCR": len(lib.lines_of("TCR")),
            "Decision Register": len(lib.lines_of("DR")), "STUDY": len(lib.lines_of("STUDY")),
            "intent-sources file": len(lib.lines_of("ISF"))}
    nc = 0
    badc = []
    for i, l in enumerate(R):
        for m in re.finditer(r"\b(AUDIT|OIR|AFR|TCR|Decision Register|STUDY|intent-sources file) lines? (\d+)", l):
            nc += 1
            if int(m.group(2)) > lens[m.group(1)]:
                badc.append((i + 1, m.group(0)))
    out.append("R4 line citations checked: %d; beyond the file's length: %d %s" % (nc, len(badc), badc or ""))
    # R5
    heads = [(i + 1, l) for i, l in enumerate(R) if l.startswith("# PART ") or l.startswith("## ")]
    order = [l for _, l in heads]
    nums = [int(re.match(r"## (\d+)\.", l).group(1)) for l in order if re.match(r"## (\d+)\.", l)]
    parts = [l for l in order if l.startswith("# PART ")]
    out.append("R5 part headings: %s; numbered sections in order 1 to 25: %s" % (
        "; ".join(p[2:] for p in parts), "yes" if nums == list(range(1, 26)) else "NO %s" % nums))
    pos = {l: i for i, l in enumerate(order)}
    pa = [pos[p] for p in parts]
    sec_at = {int(re.match(r"## (\d+)\.", l).group(1)): pos[l] for l in order if re.match(r"## (\d+)\.", l)}
    ok5 = len(pa) == 4 and pa[0] < sec_at[3] and sec_at[8] < pa[1] < sec_at[9] and sec_at[15] < pa[2] < sec_at[16] \
        and sec_at[18] < pa[3] < sec_at[19]
    out.append("R5 Part A before 3, Part B between 8 and 9, Part C between 15 and 16, Part D between 18 and 19: %s"
               % ("yes" if ok5 else "NO"))
    # R6
    for word in ("AGREED in part", "approved", "requirement"):
        hits = [i + 1 for i, l in enumerate(R) if not l.startswith("|") and word in l]
        out.append("R6 prose lines with \"%s\": %d %s" % (word, len(hits), hits))
    st = [i + 1 for i, l in enumerate(R) if l.startswith("STATUS:")]
    out.append("R6 lines opening \"STATUS:\": %d" % len(st))
    # R7
    rows7 = T["L07_OIR_CLOSURE"]
    ok7 = all(all(c.startswith("present (L") for c in r[1:6]) for r in rows7)
    out.append("R7 L07_OIR_CLOSURE rows %d; five fields present in every row: %s" % (
        len(rows7), "yes" if ok7 else "NO"))
    # R8
    a = next(i for i, l in enumerate(R) if l.startswith("### 23.2 "))
    b = next(i for i, l in enumerate(R) if l.startswith("## 24. "))
    sub = "\n".join(R[a:b])
    out.append("R8 labels in 23.2: " + "; ".join("%s %s" % (x, "yes" if x in sub else "NO")
                                                for x in ("S9-P01", "S9-P04", "S9-X02", "S9-X03")))
    files = {"AUDIT": A, "OIR": O, "TCR": lib.lines_of("TCR"), "Decision Register": lib.lines_of("DR")}
    bad8 = []
    for r in T["L17_DEVIATIONS"]:
        idc, ptr = r[0], r[5]
        key = idc if idc.startswith("C-") else None
        ok = False
        m = re.search(r"AUDIT 1\.11, lines (\d+) to (\d+)", ptr)
        m1 = re.search(r"AUDIT 1\.11, line (\d+)", ptr)
        m2 = re.search(r"OIR line (\d+)", ptr)
        m3 = re.search(r"TCR line (\d+)", ptr)
        m4 = re.search(r"AUDIT 15\.4, line (\d+)", ptr)
        if m and key:
            ok = any(re.search(r"\b%s\b" % key, A[j - 1]) for j in range(int(m.group(1)), int(m.group(2)) + 1))
        elif m1 and key:
            ok = re.search(r"\b%s\b" % key, A[int(m1.group(1)) - 1]) is not None
        elif m2:
            t = O[int(m2.group(1)) - 1]
            ok = (re.search(r"\b%s\b" % key, t) is not None) if key else ("Noted, not numbered" in t)
        elif m3:
            ok = "here-document writes" in files["TCR"][int(m3.group(1)) - 1]
        elif m4:
            ok = A[int(m4.group(1)) - 1].startswith("| %s |" % idc.split()[-1])
        if not ok:
            bad8.append(idc)
    out.append("R8 deviation rows %d; pointers resolving to a line that names the row: %d; not resolved: %s" % (
        len(T["L17_DEVIATIONS"]), len(T["L17_DEVIATIONS"]) - len(bad8), bad8 or "none"))
    # R9
    with open(os.path.join(lib.F, "PROGRESS_LOG.md"), encoding="utf-8") as f:
        P = f.read().split("\n")
    bl = [l for l in P if "step10-drafter backup" in l]
    sv = [l for l in bl if "SAVED AND VERIFIED" in l]
    out.append("R9 PROGRESS_LOG backup lines of step10-drafter: %d; with SAVED AND VERIFIED: %d" % (len(bl), len(sv)))
    # R10
    scripts = sorted(n for n in os.listdir(WORK) if re.match(r"^l\d\d_[a-z0-9_]+\.py$", n) and n not in (
        "l99_selfcheck.py", "l19_evidence.py", "l95_insert.py"))
    scripts += ["l19_evidence.py", "l95_insert.py"]
    allsame = True
    for n in scripts:
        src = open(os.path.join(WORK, n), encoding="utf-8").read()
        m = re.search(r"write_raw\(\"([A-Za-z0-9_]+\.txt)\"", src) or re.search(r"\"(L\d\d_[A-Za-z0-9_]+\.txt)\"", src)
        rawp = os.path.join(lib.RAW, m.group(1))
        before = sha(rawp)
        res = []
        for _ in range(2):
            r = subprocess.run([sys.executable, "-I", "-B", os.path.join(WORK, n)], capture_output=True, text=True)
            res.append((r.returncode, sha(rawp)))
        same = before == res[0][1] == res[1][1] and res[0][0] == res[1][0] == 0
        allsame = allsame and same
        out.append("R10 %s -> raw/%s: before %s; run 1 %s (exit %d); run 2 %s (exit %d): %s" % (
            n, m.group(1), before[:16], res[0][1][:16], res[0][0], res[1][1][:16], res[1][0],
            "same bytes" if same else "DIFFERENT"))
    out.append("R10 all list scripts re-run twice with the same bytes: %s" % ("yes" if allsame else "NO"))
    lib.write_raw("L99_selfcheck.txt", out)


if __name__ == "__main__":
    main()
