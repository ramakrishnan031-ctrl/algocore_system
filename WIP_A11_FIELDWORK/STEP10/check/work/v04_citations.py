#!/usr/bin/env python3
"""V04 (check R4, citations and quotations): every quotation of the record found word for word in the file and at
the place the record cites, and every citation (line, section, ID, commit) resolving at 10a51ac.

Own code. Inputs: the pinned committed files (lib.load, SHA-256 checked), the record (SHA-256 checked), REPO for
commits (git rev-parse, git merge-base --is-ancestor: read-only). Output: check/raw/V04_citations.txt.
A. prose quotations ("...", '...' around a text with double quotes, guillemets), each with its cited place;
B. quoted table cells (columns written "as written", "word for word", "quoted", "as the part states it", ...)
   against the line the row gives; C. line citations (within the file; the clause's IDs at the line);
D. section citations; E. IDs; F. hexadecimal tokens (commits and SHA-256 prefixes).
"""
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
IN_TABLE = {}
for _t in TABLES:
    for _ln in range(_t["start"], _t["end"] + 1):
        IN_TABLE[_ln] = _t
FILEWORD = [("Audit Findings Register", "AFR"), ("Open Issues Register", "OIR"), ("Topic Completion Register", "TCR"),
            ("Decision Register", "DR"), ("intent-sources file", "ISRC"), ("AUDIT", "AUDIT"), ("STUDY", "STUDY"),
            ("AFR", "AFR"), ("OIR", "OIR"), ("TCR", "TCR"), ("DR", "DR")]
CIT_RX = re.compile(r"\b(Audit Findings Register|Open Issues Register|Topic Completion Register|Decision Register|"
                    r"intent-sources file|AUDIT|STUDY|AFR|OIR|TCR|DR)(?: (?:section )?\d+(?:\.\d+)*,)? lines? "
                    r"(\d+)((?:(?:, | and | to |-)\d+)*)")
BARE_RX = re.compile(r"(?<![\w-])lines? (\d+)((?:(?:, | and | to )\d+)*)")
SHORT = dict(FILEWORD)
TEXT = {}


def flines(short):
    if short not in TEXT:
        TEXT[short] = lib.lines(short)
    return TEXT[short]


def norm(s):
    s = s.replace("\\|", "|").replace("\u2019", "'")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def norm2(s):
    return norm(s.replace("**", "").replace("`", ""))


def frags(q):
    parts = re.split(r"\s*(?:\(\u2026\)|\.\.\.|\u2026)\s*", q)
    fs = [p.strip(" ;,") for p in parts if len(p.strip(" ;,")) >= 3]
    if not fs and q.strip(" ;,"):
        fs = [q.strip(" ;,")]  # a short quotation is one fragment
    return fs


def found(q, text, n=norm):
    t = n(text)
    pos = 0
    fs = frags(n(q))
    if not fs:
        return False
    for f in fs:
        i = t.find(f, pos)
        if i < 0:
            return False
        pos = i + len(f)
    return True


def block_end(short, a):
    """the last line of the entry or record block that begins at heading line a (OIR '### ', AUDIT '##### '), else a"""
    L = flines(short)
    x = L[a - 1] if 0 < a <= len(L) else ""
    m = re.match(r"^(#{3,5}) ", x)
    if not m:
        return a
    lvl = len(m.group(1))
    for j in range(a + 1, min(len(L), a + 400) + 1):
        mm = re.match(r"^(#{2,5}) ", L[j - 1])
        if mm and len(mm.group(1)) <= lvl:
            return j - 1
    return a


def target(short, a, b):
    L = flines(short)
    if a < 1 or a > len(L):
        return None
    b = max(b, block_end(short, a))
    seg = L[max(0, a - 3):min(len(L), b + 6)]  # a heading just above a cited row, and wrapped lines below
    seg = [x[2:] if x.startswith("> ") else x for x in seg]
    return " ".join(seg)


JOIN = {}


def joined(short):
    if short not in JOIN:
        parts, starts, pos = [], [], 0
        for x in flines(short):
            y = norm(x[2:] if x.startswith("> ") else x)
            starts.append(pos)
            parts.append(y)
            pos += len(y) + 1
        JOIN[short] = (" ".join(parts), starts)
    return JOIN[short]


def where_in(short, q):
    import bisect
    text, starts = joined(short)
    fs = frags(norm(q))
    if not fs:
        return []
    hits, start = [], 0
    while len(hits) < 4:
        i = text.find(fs[0], start)
        if i < 0:
            break
        pos, ok = i + len(fs[0]), True
        for f in fs[1:]:
            j = text.find(f, pos, pos + 4000)
            if j < 0:
                ok = False
                break
            pos = j + len(f)
        if ok:
            ln = bisect.bisect_right(starts, i)
            if ln not in hits:
                hits.append(ln)
        start = i + 1
    return hits


def nums(first, rest):
    out_ = [int(first)]
    for m in re.finditer(r"(, | and | to |-)(\d+)", rest or ""):
        if m.group(1) in (" to ", "-") and out_:
            out_.append(("to", int(m.group(2))))
        else:
            out_.append(int(m.group(2)))
    # resolve ranges into (a, b) pairs
    res = []
    k = 0
    while k < len(out_):
        x = out_[k]
        if isinstance(x, tuple):
            a = res.pop()[0]
            res.append((a, x[1]))
        else:
            res.append((x, x))
        k += 1
    return res


def citations_in(line_text):
    """(start, end, short, [(a, b), ...]) for every explicit and bare line citation of a line, bare ones taking the
    file of the nearest explicit citation before them"""
    cits = []
    for m in CIT_RX.finditer(line_text):
        cits.append((m.start(), m.end(), SHORT[m.group(1)], nums(m.group(2), m.group(3))))
    explicit = [(s, e) for s, e, _, _ in cits]
    for m in BARE_RX.finditer(line_text):
        if any(s <= m.start() < e for s, e in explicit):
            continue
        prev = [c for c in cits if c[1] <= m.start()]
        if not prev:
            continue
        cits.append((m.start(), m.end(), sorted(prev, key=lambda c: c[1])[-1][2], nums(m.group(1), m.group(2))))
    return sorted(cits)


def quotes_in(line_text):
    """(start, end, text, kind) of the quotations of a line"""
    qs = []
    pos = [i for i, ch in enumerate(line_text) if ch == '"']
    for k in range(0, len(pos) - 1, 2):
        qs.append((pos[k], pos[k + 1] + 1, line_text[pos[k] + 1:pos[k + 1]], "double"))
    for m in re.finditer(r"(?<![\w'])'([^']*\"[^']*)'(?![\w])", line_text):
        qs.append((m.start(), m.end(), m.group(1), "single"))
    for m in re.finditer(r"\u00ab([^\u00bb]*)\u00bb", line_text):
        qs.append((m.start(), m.end(), m.group(1), "guillemet"))
    return qs, len(pos) % 2


def main():
    out("V04 CITATIONS AND QUOTATIONS - check R4 (step10-checker, own scripts); record SHA-256 %s" % lib.RECORD_SHA)
    out("")
    # ------------------------------------------------------------------------------------------------------------
    out("A. PROSE QUOTATIONS (record line | kind | verdict | cited place | quotation, first 90 characters)")
    stats = {}
    odd = []
    rows_a = []
    for i, ln in enumerate(R, 1):
        if i in IN_TABLE and IN_TABLE[i]["source"]:
            continue  # script-made tables: part B
        qs, o = quotes_in(ln)
        if o:
            odd.append(i)
        cits = citations_in(ln)
        for s, e, q, kind in qs:
            if len(q.strip()) < 3:
                continue
            # the cited place: the first citation after the quotation in the same sentence, else the nearest before
            after = [c for c in cits if c[0] >= e and not re.search(r"\.\s+[A-Z]", ln[e:c[0]])]
            before = [c for c in cits if c[1] <= s and not re.search(r"\.\s+[A-Z]", ln[c[1]:s])]
            cit = after[0] if after else (before[-1] if before else None)
            if cit is None:
                hits = {}
                for short in ("AUDIT", "STUDY", "AFR", "OIR", "TCR", "DR", "ISRC"):
                    h = where_in(short, q) if len(q) >= 8 else []
                    if h:
                        hits[short] = h
                verdict = "NO LINE CITED; found in %s" % ("; ".join("%s %s" % (k, v[:3]) for k, v in hits.items())
                                                         if hits else "no committed file")
                if not hits and len(q) < 25:
                    verdict = "NO LINE CITED; a term or the record's own wording (not found as a quotation)"
                place = "-"
            else:
                short, ranges = cit[2], cit[3]
                ok = False
                for a, b in ranges:
                    t = target(short, a, b)
                    if t and (found(q, t) or found(q, t, norm2)):
                        ok = True
                        break
                place = "%s %s" % (short, ",".join("%d" % a if a == b else "%d-%d" % (a, b) for a, b in ranges))
                if ok:
                    verdict = "AT PLACE"
                else:
                    h = where_in(short, q)
                    if h:
                        verdict = "NOT AT PLACE; in %s at line(s) %s" % (short, h[:4])
                    else:
                        other = {}
                        for s2 in ("AUDIT", "STUDY", "AFR", "OIR", "TCR", "DR", "ISRC"):
                            if s2 != short:
                                h2 = where_in(s2, q)
                                if h2:
                                    other[s2] = h2[:3]
                        verdict = "NOT IN THE FILE CITED; %s" % (("found in %s" % other) if other else
                                                                 "in no committed file read")
            key = verdict.split(";")[0]
            stats[key] = stats.get(key, 0) + 1
            rows_a.append((i, kind, verdict, place, q))
    for r in rows_a:
        out("A\t%d\t%s\t%s\t%s\t%s" % (r[0], r[1], r[2], r[3], r[4][:90]))
    out("prose quotations: %d; %s; lines with an odd number of double quotation marks: %s" %
        (len(rows_a), "; ".join("%s %d" % kv for kv in sorted(stats.items())), odd))

    # ------------------------------------------------------------------------------------------------------------
    out("")
    out("B. QUOTED TABLE CELLS AGAINST THE LINE THE ROW GIVES (table | rows | cells found at the line | not found)")
    CONF = [  # table, file, line column, quoted columns
        ("L05_NOT_CONFIRMED", "AUDIT", 6, [2]),
        ("L08_STUDY_U", "STUDY", 2, [1]),
        ("L08_AUDIT_2_3", "AUDIT", 5, [3, 4]),
        ("L08_UNKNOWN_RECORDS", "AUDIT", 6, [3]),
        ("L10_IC", "ISRC", -1, [3, 4]),
        ("L10_RS", "ISRC", -1, [1, 2, 3, 4, 5, 6]),
        ("L12_INHERITED", "AUDIT", -1, [2, 3, 4, 6]),
        ("L12_OIR_ENTRIES", "AUDIT", -1, [3, 4]),
        ("L13_BATCHES", "AFR", 1, [2, 6]),
        ("L14_RECOMMENDATIONS", "AFR", 3, [1, 2]),
        ("L14_BATCH_NOTES", "AFR", 1, [2]),
        ("L14_B22", "OIR", 2, [1]),
        ("L14_UNKNOWN", "AFR", 1, [2, 3]),
        ("L15_13_2_RES10", "AUDIT", 2, [1]),
        ("L15_15_4", "AUDIT", 4, [1, 2, 3]),
        ("L18_CELLS", "AUDIT", 1, [2, 3, 4]),
        ("L11_QUESTIONS", "AUDIT", 4, [1]),
        ("L07_OIR_B22", "OIR", -1, [1, 3]),
    ]
    notfound = []
    for name, short, lc, qcols in CONF:
        t = [x for x in TABLES if lib.table_name(x) == name]
        if not t:
            out("B\t%s\t(table not found)" % name)
            continue
        t = t[0]
        n_ok = n_bad = 0
        for ln, c in t["rows"]:
            try:
                cell = c[lc]
                ranges = nums(re.match(r"(\d+)", cell).group(1), cell[len(re.match(r"(\d+)", cell).group(1)):])
            except Exception:
                n_bad += 1
                notfound.append((name, ln, "(no line in the row: %s)" % c[lc][:40]))
                continue
            for qc in qcols:
                if qc >= len(c):
                    continue
                q = c[qc]
                q = re.sub(r"\s*\(\u2026\)\s*$", "", q)
                if q in ("-", "") or q.startswith("- ("):
                    continue
                okc = False
                for a, b in ranges:
                    tx = target(short, a, b)
                    if tx and (found(q, tx) or found(q, tx, norm2) or found(q.strip('"'), tx)):
                        okc = True
                        break
                if okc:
                    n_ok += 1
                else:
                    n_bad += 1
                    notfound.append((name, ln, "col %d (%s): %s" % (qc, t["header"][qc][:30], q[:150])))
        out("B\t%s\t%d rows\tfound %d\tnot found %d\t(%s, line column %d)" % (name, len(t["rows"]), n_ok, n_bad,
                                                                          short, lc))
    for x in notfound:
        out("B-\t%s\t%d\t%s" % x)
    # L13_COMMITS: every 'as written' cell in TCR line 206
    t = [x for x in TABLES if lib.table_name(x) == "L13_COMMITS"][0]
    t206 = flines("TCR")[205]
    bad = []
    for ln, c in t["rows"]:
        for qc in (1, 2, 3, 4, 5, 6):
            q = c[qc]
            if q.startswith("- (") or q == "-":
                continue
            qq = q.strip('"')
            qq = re.sub(r" \((\d\d-[A-Z][a-z]{2}-\d{4})\)$", "", qq)  # commit cell: "<id> (date)"
            if not found(qq, t206):
                bad.append((ln, qc, q[:100]))
    out("B\tL13_COMMITS\t%d rows; cells not found in TCR line 206: %d" % (len(t["rows"]), len(bad)))
    for x in bad:
        out("B-\tL13_COMMITS\t%d\tcol %d: %s" % x)

    # ------------------------------------------------------------------------------------------------------------
    out("")
    out("C. LINE CITATIONS (each resolved within its file; for a single line, an ID of the clause stands at the line)")
    IDRX = re.compile(r"\b(?:(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d|A-\d{3}|B-\d{3}|C-(?:\d\d|b\d)|D-U-\d\d|IC-\d{3}|RS-\d\d|"
                      r"IS-\d{3}|A\d\d-\d\d|P\d-S\d{3}|A11-U-\d\d|D-\d\d|[A-Z]{2}-Q\d+[a-z]?|RO-\d\d|CI-\d\d)\b")
    n_c = 0
    beyond = []
    rel_ok = rel_bad = rel_na = 0
    relbad = []
    for i, ln in enumerate(R, 1):
        for s, e, short, ranges in citations_in(ln):
            L = flines(short)
            for a, b in ranges:
                n_c += 1
                if a < 1 or b > len(L) or a > b:
                    beyond.append((i, short, a, b, len(L)))
                    continue
                if a != b:
                    continue
                clause_start = max(ln.rfind(";", 0, s), ln.rfind("(", 0, s), ln.rfind(". ", 0, s), s - 160)
                clause = ln[max(0, clause_start):e]
                ids = set(IDRX.findall(clause))
                if not ids:
                    rel_na += 1
                    continue
                tx = target(short, a, a) or ""
                tx = " ".join(flines(short)[a - 1:a + 2])
                if any(x in tx for x in ids):
                    rel_ok += 1
                else:
                    rel_bad += 1
                    relbad.append((i, short, a, ", ".join(sorted(ids))[:80], lib.excerpt(ln, s - 70, e)[:200]))
    out("C line citations: %d; outside their file: %d; single-line citations with IDs in their clause: %d, of them "
        "an ID at the line (or the next two) %d, none %d; without an ID in the clause: %d" %
        (n_c, len(beyond), rel_ok + rel_bad, rel_ok, rel_bad, rel_na))
    for x in beyond:
        out("C-beyond\t%d\t%s %d-%d (file has %d lines)" % x)
    for x in relbad:
        out("C-noid\t%d\t%s %d\tIDs of the clause: %s\t%s" % x)

    # ------------------------------------------------------------------------------------------------------------
    out("")
    out("D. SECTION CITATIONS (AUDIT n.n, STUDY n.n, Document 0n section n.n): each heading exists")
    heads = {}
    for short in ("AUDIT", "STUDY", "D04", "D05", "D06", "D07", "D08"):
        hs = set()
        for x in flines(short):
            m = re.match(r"^#{2,5} (\d+(?:\.\d+)*)\.? ", x)
            if m:
                hs.add(m.group(1))
        heads[short] = hs
    missing = []
    n_s = 0
    for i, ln in enumerate(R, 1):
        for m in re.finditer(r"\b(AUDIT|STUDY)(?: section| sections)? (\d+(?:\.\d+)*)(?![\d-])", ln):
            if re.match(r" lines? ", ln[m.end():m.end() + 7]) and "." not in m.group(2) and False:
                continue
            n_s += 1
            sec = m.group(2)
            if ln[m.start():m.end() + 6].endswith(" line ") or re.match(r"\s*line", ln[m.end():m.end() + 5]):
                pass
            if sec not in heads[m.group(1)] and not re.match(r"^ lines? ", ln[m.end() - len(sec) - 1:]):
                missing.append((i, m.group(1), sec, lib.excerpt(ln, m.start() - 30, m.end() + 30)[:120]))
        for m in re.finditer(r"\bDocuments? (0[4-8])(?:,| \()? sections? (\d+(?:\.\d+)*)", ln):
            n_s += 1
            if m.group(2) not in heads["D" + m.group(1)]:
                missing.append((i, "D" + m.group(1), m.group(2), lib.excerpt(ln, m.start() - 10, m.end() + 20)[:120]))
    out("D section citations read: %d; with no heading of that number: %d" % (n_s, len(missing)))
    for x in missing:
        out("D-\t%d\t%s %s\t%s" % x)

    # ------------------------------------------------------------------------------------------------------------
    out("")
    out("E. IDs (each found in its committed file)")
    A = flines("AUDIT")
    audit_txt = "\n".join(A)
    rec_ids = set(re.findall(r"^##### ((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d) ", audit_txt, re.M))
    for x in A:
        c = lib.split_row(x) if x.startswith("| ") else []
        if c and re.fullmatch(r"(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d", c[0]):
            rec_ids.add(c[0])
    oir = "\n".join(flines("OIR"))
    dr = "\n".join(flines("DR"))
    isrc = "\n".join(flines("ISRC"))
    study_all = "\n".join(flines("STUDY"))
    ev_txt = "\n".join("\n".join(flines(k)) for k in lib.name_map() if k.startswith("A11_") and k.endswith(".md"))
    fam = {
        "record ID": (r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d)\b", lambda x: x in rec_ids or x == "FP-41"),
        "OIR entry": (r"\b(A\d\d-\d\d)\b", lambda x: re.search(r"(?m)^(?:### %s \u2014|\| %s \|)" % (x, x), oir)),
        "decision": (r"\b(D-\d\d)\b", lambda x: re.search(r"(?m)^#+ %s\b|^\| %s \|" % (x, x), dr)),
        "IS number": (r"\b(IS-\d{3})\b", lambda x: re.search(r"(?m)^\| %s \|" % x, isrc)),
        "IC number": (r"\b(IC-\d{3})\b", lambda x: re.search(r"(?m)^\| %s \|" % x, isrc)),
        "RS number": (r"\b(RS-\d\d)\b", lambda x: re.search(r"(?m)^\| %s \|" % x, isrc)),
        "STUDY statement": (r"\b(P\d-S\d{3})\b", lambda x: x in study_all or x in ev_txt),
        "STUDY UNKNOWN item": (r"\b(A11-U-\d\d)\b", lambda x: "**%s**" % x in study_all),
        "2.2 to 2.5 key": (r"\b(A-\d{3}|B-\d{3}|C-(?:\d\d|b\d)|D-U-\d\d)\b",
                           lambda x: re.search(r"(?m)^\| %s \|" % x, audit_txt)),
    }
    rtxt = "\n".join(R)
    for name, (rx, test) in fam.items():
        ids = sorted(set(re.findall(rx, rtxt)))
        bad = [x for x in ids if not test(x)]
        out("E %s: %d distinct in the record; not found: %d %s" % (name, len(ids), len(bad), bad[:30]))

    # ------------------------------------------------------------------------------------------------------------
    out("")
    out("F. HEXADECIMAL TOKENS OF 7 TO 64 CHARACTERS (commit: resolves and is an ancestor of 10a51ac; else a SHA-256 "
        "prefix of a pinned or listed file)")
    shas = {}
    for p, (sha, _, _) in lib.pins().items():
        shas[sha] = os.path.basename(p)
    with open(os.path.join(lib.ROOT, "inputs", "PROVENANCE_PINS.tsv"), encoding="utf-8") as f:
        for x in f:
            c = x.rstrip("\n").split("\t")
            if len(c) > 2 and re.fullmatch(r"[0-9a-f]{64}", c[1]):
                shas[c[1]] = os.path.basename(c[0])
    with open(os.path.join(lib.ROOT, "inputs", "checker", "DRAFTER_OUTPUT_PINS.tsv"), encoding="utf-8") as f:
        for x in f:
            c = x.rstrip("\n").split("\t")
            if len(c) > 1 and re.fullmatch(r"[0-9a-f]{64}", c[1]):
                shas[c[1]] = c[0]
    toks = {}
    for i, ln in enumerate(R, 1):
        for m in re.finditer(r"(?<![0-9A-Za-z])([0-9a-f]{7,64})(?![0-9A-Za-z])", ln):
            tok = m.group(1)
            if not re.search(r"[a-f]", tok) or not re.search(r"\d", tok):
                continue
            toks.setdefault(tok, []).append(i)
    n_commit = n_file = n_unres = 0
    unres = []
    notanc = []
    for tok, lines_ in sorted(toks.items()):
        kind = None
        if len(tok) in (7, 8, 9, 10, 12, 40):
            try:
                full = lib.git("rev-parse", "--verify", "--quiet", tok + "^{commit}").decode().strip()
            except RuntimeError:
                full = ""
            if full:
                kind = "commit"
                anc = True
                try:
                    lib.git("merge-base", "--is-ancestor", full, lib.COMMIT_FULL)
                except RuntimeError:
                    anc = False
                if not anc:
                    notanc.append((tok, lines_[:5]))
        if kind is None:
            fm = [v for k, v in shas.items() if k.startswith(tok)]
            if fm:
                kind = "file"
        if kind == "commit":
            n_commit += 1
        elif kind == "file":
            n_file += 1
        else:
            n_unres += 1
            unres.append((tok, lines_[:6]))
    out("F distinct tokens: %d; commits %d (not an ancestor of 10a51ac: %d %s); SHA-256 prefixes of pinned or listed "
        "files %d; neither %d" % (len(toks), n_commit, len(notanc), notanc, n_file, n_unres))
    for x in unres:
        out("F-\t%s\tlines %s" % x)
    h = lib.write_raw("V04_citations.txt", OUT)
    print("V04: %d prose quotations (%s); SHA-256 %s" % (len(rows_a), stats, h))


if __name__ == "__main__":
    main()
