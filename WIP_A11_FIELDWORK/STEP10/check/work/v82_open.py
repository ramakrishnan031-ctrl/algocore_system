#!/usr/bin/env python3
"""V82 (part D): the record's open and carried items, each re-read from the committed files: 23.1 (N1 to N5) and
23.2 (S9-P01, S9-P04, S9-X02, S9-X03); and the kinds of POINT behind the record's "none raised".

Own code (my lib and my v01 parser of the AUDIT's records). Inputs: the committed files from check/work/cache
(SHA-256 checked against the pins); read-only git in REPO (rev-parse, show, log) for the AUDIT at 35a05164 and the
history of the P6 evidence file; the record. Output: check/raw/V82_open.txt. Facts only: no handling is proposed.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402
import v01_records as V1  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


def ex(line, n=230):
    return lib.excerpt(line, 0, n)


def data_tables(L, st, en):
    """tables between lines st and en (1-based, inclusive): (header line, first data line, last data line, rows)"""
    res = []
    i = st
    while i < en:
        a, b = L[i - 1], L[i]
        if a.startswith("|") and re.match(r"^\|[\s:|-]+\|\s*$", b):
            j = i + 2
            rows = []
            while j <= en and L[j - 1].startswith("|"):
                rows.append(j)
                j += 1
            res.append((i, rows[0] if rows else None, rows[-1] if rows else None, len(rows)))
            i = j
            continue
        i += 1
    return res


ORDER = ["disposition in AU", "cited only", "not applicable", "reference only", "stays as recorded",
         "allocation note", "OPEN FOR RAMA", "CORRECTED", "EXTENDED", "NARROWED", "CONFIRMED", "pointer",
         "read in full", "answered"]
FOUR = ["CONFIRMED", "EXTENDED", "NARROWED", "CORRECTED"]


def kind143(text):
    """AUDIT 14.3's order rule (line 12779), as I applied it under R03 (my v03_counts.py)"""
    for w in ORDER:
        for m in re.finditer(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(w), text):
            if w == "cited only":
                before = text[max(0, m.start() - 12):m.start()]
                if re.search(r"[A-Z]{1,3}-\d+,? $", before) or text[m.end():m.end() + 3] == " by":
                    continue
            return w
    return "record outcome"


def opening(text):
    best = None
    for w in FOUR:
        m = re.search(r"\b%s\b" % w, text)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), w)
    return best[1] if best else "none"


def main():
    A = lib.lines("AUDIT")
    R = lib.record_lines()
    out("V82 OPEN AND CARRIED ITEMS - part D (step10-checker, own script); record SHA-256 %s" % lib.RECORD_SHA)
    out("")
    # ---- the AUDIT at 35a05164 -------------------------------------------------------------------------------------
    nm = lib.name_map()
    full = lib.git("rev-parse", "--verify", "35a05164^{commit}").decode().strip()
    b35 = lib.run(["git", "-C", lib.REPO, "show", "%s:%s" % (full, nm["AUDIT"])])
    pin = lib.pins()[nm["AUDIT"]][0]
    out("AUDIT at %s (the notes' line numbers): SHA-256 %s; equal to the pinned AUDIT at %s: %s" % (
        full, hashlib.sha256(b35).hexdigest(), lib.COMMIT_FULL, hashlib.sha256(b35).hexdigest() == pin))
    out("")
    # ---- N1, N2 --------------------------------------------------------------------------------------------------
    out("N1, N2: AUDIT 2.3's table of the part-level H34 lists (header line 432) and each part's n.2.2 subsection")
    out("  header: %s" % ex(A[431]))
    cells = {}
    for ln in range(434, 441):
        c = lib.split_row(A[ln - 1])
        cells[c[0]] = (ln, c[1], c[2])
    for part, sec, pfx in lib.PARTS:
        ln, place, val = cells[part]
        st, en = lib.find_section(A, "%d.2.2" % sec)
        T = data_tables(A, st, en)
        out("  %s line %d: committed %s | %d.2.2 at lines %d to %d: %d table(s), data rows %s, lines %s" % (
            part, ln, val, sec, st, en, len(T), [t[3] for t in T], ["%s-%s" % (t[1], t[2]) for t in T]))
    au3 = [lib.split_row(A[i - 1])[0] for i in range(411, 429) if lib.split_row(A[i - 1])[1].startswith("AU3")]
    out("  2.3 rows (lines 411 to 428) whose place is AU3: %s (%d)" % (au3, len(au3)))
    per = {}
    for i in range(411, 429):
        per.setdefault(lib.split_row(A[i - 1])[1][:3], []).append(lib.split_row(A[i - 1])[0])
    out("  2.3 rows by the part of their place: %s" % "; ".join("%s %d" % (k, len(v)) for k, v in sorted(per.items())))
    out("")
    # ---- N3 ------------------------------------------------------------------------------------------------------
    out("N3: AUDIT 2.2 row A-097 (line 305), the disposition column of AU4's 8.2.1 table (line 6176), A-118 (line 326)")
    c305 = lib.split_row(A[304])
    h2 = 208
    while h2 > 190 and not re.match(r"^\|[\s:|-]+\|\s*$", A[h2 - 1]):
        h2 -= 1
    out("  2.2 header (line %d): %s" % (h2 - 1, ex(A[h2 - 2], 200)))
    out("  line 305, cells 1, 2 and 4: %s | %s | %s" % (c305[0], c305[1], c305[3]))
    h = 6175
    while h > 6000 and not re.match(r"^\|[\s:|-]+\|\s*$", A[h]):
        h -= 1
    out("  8.2.1 table header (line %d): %s" % (h, ex(A[h - 1], 200)))
    out("  line 6176: %s" % ex(A[6175], 220))
    out("  line 326, cells 1 and 4: %s | %s" % (lib.split_row(A[325])[0], lib.split_row(A[325])[3]))
    out("")
    # ---- N4 and S9-P01 ---------------------------------------------------------------------------------------------
    rows22 = []
    for i in range(209, 406):
        if A[i - 1].startswith("| A-"):
            rows22.append((i, lib.split_row(A[i - 1])))
    kinds, opens, kinds_alt = {}, {}, {}
    info = {}
    for ln, c in rows22:
        txt = re.sub(r"^AU\d: ", "", lib.strip_markers(c[3]))
        k, o = kind143(txt), opening(txt)
        info[c[0]] = (k, o, [w for w in FOUR if re.search(r"\b%s\b" % w, txt)])
        kinds[k] = kinds.get(k, 0) + 1
        opens[o] = opens.get(o, 0) + 1
        alt = "CONFIRMED (KNOWN DEFECT considered, not given)" if c[0] == "A-097" else txt
        ka = kind143(alt)
        kinds_alt[ka] = kinds_alt.get(ka, 0) + 1
    srt = lambda d: "; ".join("%s %d" % (k, v) for k, v in sorted(d.items(), key=lambda x: -x[1]))  # noqa: E731
    out("N4 / S9-P01: AUDIT 2.2 rows: %d (lines 209 to 405)" % len(rows22))
    out("  14.3's rule (line 12779): %s" % ex(A[12778], 400))
    out("  row A (line 12783): %s" % ex(A[12782], 330))
    out("  by 14.3's order rule: %s" % srt(kinds))
    out("  the kinds of one point: %s" % "; ".join("%s: %s" % (k, [x for x, v in info.items() if v[0] == k])
                                                   for k in kinds if kinds[k] == 1))
    out("  by the opening word: %s; none: %s" % (srt(opens), [x for x, v in info.items() if v[1] == "none"]))
    comb = [x for x, v in info.items() if len(v[2]) >= 2]
    ck = {}
    for x in comb:
        ck[info[x][0]] = ck.get(info[x][0], 0) + 1
    out("  cells naming two or more of the four words: %d; their kind by 14.3's order: %s; conventions differ on: %d" % (
        len(comb), ck, len([x for x, v in info.items() if v[0] != v[1]])))
    out("  with A-097's cell read as the candidate 'AU4: CONFIRMED (KNOWN DEFECT considered, not given)': %s" %
        srt(kinds_alt))
    out("")
    # ---- N5 ------------------------------------------------------------------------------------------------------
    p6 = "A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md"
    path6 = nm[p6]
    b = lib.load_bytes(p6)
    t = b.decode("utf-8")
    k5 = A[9559].find("L1-1735")
    out("N5: AUDIT line 9560 (heading above: %s), around 'L1-1735': %s" % (
        ex(A[max(i for i in range(1, 9561) if A[i - 1].startswith("#")) - 1], 90),
        lib.excerpt(A[9559], max(0, k5 - 110), k5 + 40) if k5 >= 0 else "not found"))
    out("  the P6 evidence file at %s: %d bytes; newline characters %d; ends with a newline: %s; lines %d" % (
        lib.COMMIT, len(b), t.count("\n"), t.endswith("\n"), t.count("\n") + (0 if t.endswith("\n") else 1)))
    log6 = lib.git("log", "--format=%H", lib.COMMIT_FULL, "--", path6).decode().split()
    out("  commits that touch it up to %s: %s" % (lib.COMMIT, log6))
    for cm in log6:
        bb = lib.run(["git", "-C", lib.REPO, "show", "%s:%s" % (cm, path6)])
        out("  at %s: SHA-256 %s, newline characters %d" % (cm, hashlib.sha256(bb).hexdigest(), bb.count(b"\n")))
    st6 = re.findall(r"^- (P6-S\d{3})\b", t, re.M)
    out("  statement lines '- P6-Snnn' in it: %d, distinct %d, from %s to %s" % (
        len(st6), len(set(st6)), st6[0] if st6 else None, st6[-1] if st6 else None))
    m6 = sorted(set(re.findall(r"^- (P6-M\d{2})\b", t, re.M)))
    out("  statement lines '- P6-Mnn' in it: %s (%d); S and M together: %d" % (m6, len(m6), len(set(st6)) + len(m6)))
    S = lib.lines("STUDY")
    out("  STUDY line 1015: %s" % ex(S[1014], 300))
    out("")
    # ---- S9-P04 --------------------------------------------------------------------------------------------------
    L, recs, order, dup = V1.parse_audit()
    blocks = [r for r in recs.values() if r["kind"] == "block"]
    cls = {}
    for r in blocks:
        cls.setdefault(V1.kd_class(r["res_text"]), []).append(r)
    out("S9-P04: AUDIT record blocks: %d (results: %s)" % (len(blocks), {k: len([r for r in blocks if r["result"] == k])
                                                                         for k in ("ISSUE", "UNKNOWN", "MATCH")}))
    for k in ("given", "contested", "considered, not given", "not considered", "not stated"):
        rs = cls.get(k, [])
        out("  %s: blocks %d; of them records (ISSUE or UNKNOWN) %d; MATCH blocks %s" % (
            k, len(rs), len([r for r in rs if r["result"] != "MATCH"]), [r["id"] for r in rs if r["result"] == "MATCH"]))
    out("  14.2's printed table (lines 12766 to 12775):")
    for i in range(12766, 12776):
        out("    %d: %s" % (i, ex(A[i - 1], 200)))
    T = lib.lines("TCR")
    q = "a count of record blocks, as in the AUDIT's section 14.2, whose 212 blocks include four MATCH records"
    out("  TCR line 208 holds %r: %s" % (q[:40] + "...", q in T[207]))
    out("")
    # ---- S9-X02 --------------------------------------------------------------------------------------------------
    F = lib.lines("AFR")
    hdr = lib.split_row(F[2135])
    row = lib.split_row(F[2224])
    out("S9-X02: AFR line 2225, cell 1 %s; cell 9 is %r; it begins: %s" % (row[0], hdr[8], ex(row[8], 120)))
    head = max(i for i in range(1, 5666) if A[i - 1].startswith("##### "))
    out("  AUDIT line 5665 (in the block headed at line %d, %s): %s" % (head, A[head - 1][6:11], ex(A[5664], 140)))
    rec_a = "- Actual behaviour and effective value (FACT about the file; Latent: no non-test code constructs SBM, SB-04): (1) A"
    rec_f = "no non-test code constructs SBM, SB-04): (1) A pass runs on whichever thread calls `on_tick`"
    out("  the record's two openings (line 1893, 1894) found at the start of the AUDIT line: %s; of AFR cell 9: %s" % (
        A[5664].startswith(rec_a), row[8].startswith(rec_f)))
    k = T[205].find("where the actual-behaviour cell of SB-45 begins")
    out("  TCR line 206: %s" % (lib.excerpt(T[205], max(0, k - 80), k + 260) if k >= 0 else "phrase not found"))
    out("")
    # ---- S9-X03 --------------------------------------------------------------------------------------------------
    lat = []
    for i in range(12766, 12776):
        m = re.search(r'"latent"[^|]*', A[i - 1])
    out("S9-X03: 14.2 lines 12771 and 12774 name XF-61 / LC-25: %s / %s" % (
        "XF-61" in A[12770], "LC-25" in A[12773]))
    for rid in ("XF-61", "LC-25"):
        r = recs[rid]
        out("  %s (block at line %d): Severity or impact: %s" % (rid, r["line"], ex(r["sev"] or "", 260)))
    out("  AUDIT line 7590: %s" % ex(A[7589], 200))
    out("  AUDIT line 11630: %s" % ex(A[11629], 200))
    O = lib.lines("OIR")
    for eid in ("A11-72", "A11-73"):
        hl = [i for i, x in enumerate(O, 1) if x.startswith("#") and eid in x]
        srow = [x for x in O if x.startswith("| %s |" % eid)]
        out("  %s: heading line %s: %s" % (eid, hl[:1], ex(O[hl[0] - 1], 200) if hl else None))
        out("  %s: summary row: %s" % (eid, ex(srow[0], 260) if srow else None))
        st = hl[0] if hl else 0
        for j in range(st, st + 40):
            if O[j - 1].startswith("| Status") or O[j - 1].startswith("- **Status") or O[j - 1].startswith("- Status"):
                out("  %s: Status (line %d): %s" % (eid, j, ex(O[j - 1], 200)))
                break
    out("")
    # ---- what the record says (23.1 and 23.2) ------------------------------------------------------------------------
    for i in (1882, 1883, 1884, 1885, 1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894, 1896, 1897, 1898, 1899):
        out("record line %d: %s" % (i, ex(R[i - 1], 260)))
    h = lib.write_raw("V82_open.txt", OUT)
    print("V82: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
