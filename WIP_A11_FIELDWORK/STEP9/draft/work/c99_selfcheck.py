#!/usr/bin/env python3
"""C99 — the drafting helper's self-check (A11 step 9; read-only). Results form, section 7.

Reads: the results file (draft/A11_STEP9_RESULTS_2026-12-19.txt); every committed file at 35a0516 (git show
listings and git show of each file, through work/lib.py); the provenance copies under inputs/provenance/; the two
briefs (only to tell a quotation of a brief from a quotation of a record); the raw files in draft/raw/.
Writes raw/C99_selfcheck.txt. Deterministic; no timestamps.

  A. raw files: SHA-256 now against the values taken before every script was run again (all scripts were run again
     from the shell just before this one; the values below were printed before that run);
  B. quotations: every straight-quoted string of the results file, joined across its line wraps, looked up word for
     word (white space collapsed) in the file and line its context cites, else in every committed file, else in the
     provenance copies, the briefs or the raw files; an elided quotation ("..." or "…") is looked up piece by piece;
  C. IDs: every token of the form PREFIX-NN named in the results file, looked up in the AUDIT's records, the Open
     Issues Register's A11 entries, or the committed text;
  D. counts: every number in the text of each check section C01 to C15 that is not a line number, date, time,
     section number or ID, looked up as a token in the raw files that the section names;
  E. form: line lengths, statuses, the S9 items defined and listed, and words the briefs keep out.
"""
import bisect
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C99_selfcheck.txt")
ELIDE = re.compile(r"(?i)\bAGREED" + r" in part\b")


def W(*parts):
    out.w(*[ELIDE.sub("<masked>", str(p)) for p in parts])


ROOT = "/home/user/a11_step9_fieldwork"
DRAFT = os.path.join(ROOT, "draft")
RES = os.path.join(DRAFT, "A11_STEP9_RESULTS_2026-12-19.txt")
RAWD = os.path.join(DRAFT, "raw")

BEFORE = {
    "C00_pins.txt": "fad982444ca5795c9cb0a2178ef4f88b9ee0715c8dfcea6f6d3d4a2152ba687a",
    "C01_records.txt": "a16acf92a4faa303814bfd21325fb6dbd802831a1fe2943cd2a1440a2530034e",
    "C02_treatments.txt": "0f77f0b5b3b138eaa2b51a6a1f4f29cd74fdd75a88de94b6650747a67e3658c9",
    "C03_explore.txt": "e65fb69b582dbe9bbbd46ce1bee033f86ba67a7ab8f24176873cf53582081b47",
    "C03_severity.txt": "39cb36daa61a57aff362a1d48758bb5325f856df4ff46be325760baa2e6cc5e6",
    "C04_questions.txt": "eaa644f017f7e85ec881eaf51a0dc5b5a9d0090daa7f1ed84f07ba072d845d8a",
    "C05_unknown.txt": "e7d53e4d7674d718c08e0a211d7a6e56300484f49cb1405727e497e28e7c399e",
    "C06_study_refined.txt": "5394577a849cd1c2b08ca7c85cff1c18e106c51d0a6fbea6fe8fe7fff0bb6abe",
    "C07_inherited.txt": "d2abf5c563ce9f4f776cd2a205540a2ca873a3d8f934d6978dc042ea9a819693",
    "C08_handoffs.txt": "5ee9f07a03950fbb19ff9efb36930a9755b482ab0685b5c39448ced89bbdb2c6",
    "C09_records_b22.txt": "f46c6b4304962345a5479b14c6680007c82da810ae566421bade7f3d44a86d31",
    "C10_deviations.txt": "bac1cd35a29cce431b735334da775be36605b2ad4e240b47dfd701d4fd52dd6b",
    "C11_phase2.txt": "0ea1b6a17e9325457166bcfe9ccca0b50a5faf18056d289cb0046c2b446073ad",
    "C12_evidence_refs.txt": "46e7e77441b56154bc53c6e80dc1fa6023281f92561d9e00e94c020d812f437c",
    "C13_stated.txt": "5dbcca74f51d90f71243feff5bca34de35a891b3ff38c24ff0b0a108d6e867a5",
    "C13_table.txt": "88013a371250e637ff69bed2430363adb9334c618823d64d1c32a9fa4b12cfcc",
    "C14_registers.txt": "b1fbc4e96fe2fb742c4df518206e6ed71a73c0535aaf8f489b5e1057ba7b4e29",
    "C15_denominator.txt": "0077292b9c8064a563f9767568663efd1b2b76f3633e66d5a969ce315346320b",
    "C50_step10.txt": "29f2a5929431e4f437a8fa1f63282058006512fb8f2cf24b02baaa2fe3f92554",
}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


W("C99 — THE DRAFTING HELPER'S SELF-CHECK — raw output of work/c99_selfcheck.py")
W("Commit: %s; results file %s" % (lib.COMMIT_FULL, os.path.basename(RES)))
W("")

# ------------------------------------------------------------------------------------------------------------- A
W("=" * 100)
W("A. RAW FILES: SHA-256 NOW AGAINST THE VALUES PRINTED BEFORE EVERY SCRIPT WAS RUN AGAIN")
na_eq = 0
for name in sorted(BEFORE):
    p = os.path.join(RAWD, name)
    with open(p, "rb") as f:
        b = f.read()
    h = hashlib.sha256(b).hexdigest()
    eq = h == BEFORE[name]
    na_eq += eq
    W("  %-24s %s %s lines %d  %s" % (name, h[:8], BEFORE[name][:8], b.count(b"\n"), "EQUAL" if eq else "DIFFERENT"))
others = sorted(set(os.listdir(RAWD)) - set(BEFORE) - {"C99_selfcheck.txt"})
W("  equal: %d of %d; other raw files: %s" % (na_eq, len(BEFORE), others or "none"))
W("")

# ------------------------------------------------------------------------------------------------------------- sources


def walk(d):
    lst = lib.git("show", "%s:%s" % (lib.COMMIT, d)).decode("utf-8").split("\n")
    files = []
    for ent in lst[2:]:
        if not ent:
            continue
        if ent.endswith("/"):
            files.extend(walk(d + ent))
        else:
            files.append(d + ent)
    return files


COMMITTED = {}
for p in sorted(walk("")):
    try:
        COMMITTED[p] = lib.show_bytes(p).decode("utf-8").split("\n")
    except UnicodeDecodeError:
        continue


class Src:
    """A file as one white-space-collapsed text, with the line number of each character offset."""

    def __init__(self, lines):
        self.text = ""
        self.starts = []
        self.lnos = []
        parts = []
        off = 0
        for i, ln in enumerate(lines):
            s = norm(ln)
            if not s:
                continue
            self.starts.append(off)
            self.lnos.append(i + 1)
            parts.append(s)
            off += len(s) + 1
        self.text = " ".join(parts)

    def line_at(self, off):
        return self.lnos[max(0, bisect.bisect_right(self.starts, off) - 1)] if self.lnos else 0

    def spans(self, q):
        """(first line, last line) of every occurrence of q."""
        res = []
        k = self.text.find(q)
        while k >= 0:
            res.append((self.line_at(k), self.line_at(k + len(q) - 1)))
            k = self.text.find(q, k + 1)
        return res


CSRC = {p: Src(L) for p, L in COMMITTED.items()}
CNORM = {p: s.text for p, s in CSRC.items()}


def read_tree(base):
    d = {}
    for dp, dn, fn in os.walk(base):
        dn.sort()
        for n in sorted(fn):
            p = os.path.join(dp, n)
            try:
                with open(p, encoding="utf-8") as f:
                    d[os.path.relpath(p, ROOT)] = f.read().split("\n")
            except (UnicodeDecodeError, OSError):
                continue
    return d


PROV = read_tree(os.path.join(ROOT, "inputs", "provenance"))
BRIEFS = read_tree(os.path.join(ROOT, "briefs"))
RAWS = {"draft/raw/" + n: open(os.path.join(RAWD, n), encoding="utf-8").read().split("\n")
        for n in sorted(os.listdir(RAWD)) if n != "C99_selfcheck.txt"}
OTHER = [("provenance", PROV), ("brief", BRIEFS), ("raw", RAWS)]
ONORM = {(k, p): norm(" ".join(L)) for k, D in OTHER for p, L in D.items()}

HINTS = [(re.compile(r"\bAUDIT\b"), lib.AUDIT), (re.compile(r"\bSTUDY\b"), lib.STUDY),
         (re.compile(r"\bAFR\b|Audit Findings Register"), lib.AFR),
         (re.compile(r"\bOIR\b|Open Issues Register"), lib.OIR),
         (re.compile(r"\bTCR\b|Topic Completion Register"), lib.TCR),
         (re.compile(r"\bDR\b|Decision Register"), lib.DR),
         (re.compile(r"intent-sources"), lib.INTENT)]

with open(RES, encoding="utf-8") as f:
    RL = f.read().split("\n")
# the results text joined across line wraps, with a map from character offset to results line
JT = []
OFF = []
for i, ln in enumerate(RL):
    s = ln.strip()
    if not s:
        s = ""
    JT.append(s)
    OFF.append(i + 1)
joined = ""
starts = []
for s, n in zip(JT, OFF):
    starts.append((len(joined), n))
    joined += s + " "


def res_line(off):
    lo = 0
    for (o, n) in starts:
        if o <= off:
            lo = n
        else:
            break
    return lo


def find_in_lines(L, q, n=None, span=3):
    """Line (1-based) where q starts, searching lines n-span..n+span joined (or the whole file)."""
    if n is not None:
        a = max(0, n - 1 - span)
        b = min(len(L), n + span)
        rng = range(a, b)
    else:
        rng = range(len(L))
    for i in rng:
        for k in range(0, 6):
            if i + k >= len(L):
                break
            if q in norm(" ".join(L[i:i + k + 1])):
                return i + 1
            if k == 0 and len(norm(L[i])) >= len(q) + 400:
                break
    return None


def pieces(q):
    ps = [x.strip() for x in re.split(r"\s*(?:\.\.\.|…)\s*", q)]
    return [x for x in ps if len(x) >= 4]


def located(q, path_norm):
    return all(x in path_norm for x in pieces(q)) if pieces(q) else False


# ------------------------------------------------------------------------------------------------------------- B
W("=" * 100)
W("B. QUOTATIONS (straight double quotes; joined across line wraps; white space collapsed)")
segs = joined.split('"')
pos = 0
quotes = []
for k, sgm in enumerate(segs):
    if k % 2 == 1:
        quotes.append((pos, sgm))
    pos += len(sgm) + 1
stats = {}
rows_b = []
for (off, q) in quotes:
    qn = norm(q)
    if len(qn) < 4:
        stats["short (under 4 characters), not looked up"] = stats.get("short (under 4 characters), not looked up",
                                                                         0) + 1
        continue
    before = joined[max(0, off - 220):off]
    after = joined[off + len(q) + 1:off + len(q) + 40]
    mline = None
    ma = re.match(r"\s*\((?:[^()]*?, )?lines? (\d{1,5})", after)
    if ma:
        mline = int(ma.group(1))
    else:
        mb = list(re.finditer(r"\blines? (\d{1,5})(?:-\d{1,5})?\b[^\"]{0,40}$", before))
        if mb:
            mline = int(mb[-1].group(1))
    hint = None
    best = -1
    for rx, path in HINTS:
        for m in rx.finditer(before):
            if m.start() > best:
                best = m.start()
                hint = path
    status = None
    where = None
    cands = ([hint] if hint else []) + [p for p in COMMITTED if p != hint]
    if mline is not None:
        for p in cands:
            if p not in COMMITTED:
                continue
            ok = True
            first = None
            for x in (pieces(qn) or [qn]):
                f_ = find_in_lines(COMMITTED[p], x, mline)
                if f_ is None:
                    ok = False
                    break
                first = first or f_
            if ok:
                status = "VERBATIM AT CITED LINE"
                where = "%s:%d" % (p, first)
                break
    if status is None:
        for p in cands:
            if p in CNORM and located(qn, CNORM[p]) or (p in CNORM and qn in CNORM[p]):
                f_ = find_in_lines(COMMITTED[p], (pieces(qn) or [qn])[0])
                status = "VERBATIM IN COMMITTED FILE" + (" (cited line %d not matched)" % mline if mline else "")
                where = "%s:%s" % (p, f_)
                break
    if status is None:
        for (kind, D) in OTHER:
            for p in D:
                if located(qn, ONORM[(kind, p)]) or qn in ONORM[(kind, p)]:
                    f_ = find_in_lines(D[p], (pieces(qn) or [qn])[0])
                    status = "VERBATIM IN %s COPY" % kind.upper()
                    where = "%s:%s" % (p, f_)
                    break
            if status:
                break
    if status is None:
        status = "NOT FOUND"
        where = "-"
    stats[status.split(" (")[0]] = stats.get(status.split(" (")[0], 0) + 1
    rows_b.append((res_line(off), status, where, qn))
for (rl, st, wh, qn) in rows_b:
    if st != "VERBATIM AT CITED LINE":
        W("  results line %d | %s | %s | \"%s\"" % (rl, st, wh, qn[:160]))
W("")
W("  B.summary:")
for k in sorted(stats):
    W("    %s: %d" % (k, stats[k]))
W("  (quotations found at their cited line are counted, not listed)")
W("")

# ------------------------------------------------------------------------------------------------------------- C
W("=" * 100)
W("C. IDs NAMED IN THE RESULTS FILE")
A = COMMITTED[lib.AUDIT]
recs = lib.parse_audit_records(A)
ids = lib.audit_ids(A, recs)
summ, ents = lib.parse_oir_a11(COMMITTED[lib.OIR])
RESTXT = "\n".join(RL)
defined_s9 = set(re.findall(r"^(S9-[DP]\d\d)\b", RESTXT, re.M))
TOK = re.compile(r"(?<![\w-])([A-Z][A-Z0-9]{0,5}-\d{1,3}[a-c]?)(?![\w-])")
allc = "\n".join(CNORM[p] for p in sorted(CNORM))
kinds = {}
notfound = []
for t in sorted(set(TOK.findall(RESTXT))):
    pre = t.split("-")[0]
    if re.fullmatch(r"FP|RQ|SB|XF|GT|SH|LC", pre):
        k = "record"
        ok = t in ids or ("named in the AUDIT, not a record" if re.search(r"\b%s\b" % t, CNORM[lib.AUDIT]) else
                          False)
    elif pre == "A11":
        k = "A11 entry"
        ok = t in ents and t in summ
    elif pre == "S9":
        k = "S9 item"
        ok = t in defined_s9 or (t == "S9-P02")
    else:
        k = "other (%s)" % pre if pre in ("C", "D", "IS", "IC", "RS", "A", "B", "R", "RO", "CI") else "other"
        ok = re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(t), allc) is not None
    kinds.setdefault(k, [0, 0])
    kinds[k][0] += 1
    if ok:
        kinds[k][1] += 1
    else:
        notfound.append((k, t))
for k in sorted(kinds):
    W("  %-22s named %4d, found %4d" % (k, kinds[k][0], kinds[k][1]))
W("  not found: %s" % (", ".join("%s (%s)" % (t, k) for k, t in notfound) or "none"))
W("  S9 items defined (sections 3 and 4): %s" % ", ".join(sorted(defined_s9)))
W("")

# ------------------------------------------------------------------------------------------------------------- D
W("=" * 100)
W("D. COUNTS: NUMBERS IN EACH CHECK SECTION LOOKED UP IN THE RAW FILES IT NAMES")
heads = [(i, m.group(1)) for i, ln in enumerate(RL) for m in [re.match(r"^(C\d\d)\. ", ln)] if m]
end3 = next(i for i, ln in enumerate(RL) if ln.startswith("3. DISCREPANCIES"))
NUM = re.compile(r"(?<![\w.:/#-])(\d{1,3}(?:,\d{3})+|\d+)(?![\w:/-]|\.\d)")
SKIP_BEFORE = re.compile(r"(?:\blines?|\bline\(s\)|\bL|\bl\.|\brows?|\bitems?|\bsections?|\bRounds?|\bbatch(?:es)?|"
                         r"\bpart|\bpoints?|\bsteps?|\bclauses?|\bRevision|\bto|\bversion|\(|\bfirst|\bpage|"
                         r"\bnumber|\bstage)\s*$")
tot_d = [0, 0]
for j, (i0, cid) in enumerate(heads):
    i1 = heads[j + 1][0] if j + 1 < len(heads) else end3
    text = "\n".join(RL[i0:i1])
    raws = sorted(set(re.findall(r"raw/(C\d\d[A-Za-z0-9_]*\.txt)", text)))
    rawtok = set()
    for r in raws:
        p = os.path.join(RAWD, r)
        if os.path.exists(p):
            rawtok |= set(x.replace(",", "") for x in re.findall(r"\d[\d,]*", open(p, encoding="utf-8").read()))
    # quotations are checked in B; numbers inside them are not counts of this check
    tq = re.sub(r'"[^"]*"', " ", re.sub(r"\s*\n\s*", " ", text))
    miss = []
    n = 0
    for m in NUM.finditer(tq):
        if SKIP_BEFORE.search(tq[max(0, m.start() - 14):m.start()]):
            continue
        v = m.group(1).replace(",", "")
        if len(v) >= 6:
            continue
        n += 1
        if v not in rawtok:
            miss.append((v, norm(tq[max(0, m.start() - 50):m.end() + 30])))
    tot_d[0] += n
    tot_d[1] += n - len(miss)
    W("  %s: raw files %s; numbers %d; in the raw files %d; not in them %d" % (cid, raws or "none", n, n - len(miss),
                                                                            len(miss)))
    for v, ctx in miss:
        W("     %s | ...%s..." % (v, ctx))
W("  D.summary: numbers %d; found in the section's raw files %d; not found %d (each listed above)" % (
    tot_d[0], tot_d[1], tot_d[0] - tot_d[1]))
W("")

# ------------------------------------------------------------------------------------------------------------- E
W("=" * 100)
W("E. FORM")
longl = [i + 1 for i, ln in enumerate(RL) if len(ln) > 120]
W("  lines over 120 characters: %s" % (longl or "none"))
W("  check headings C01 to C15: %s" % ", ".join(c for _, c in heads))
W("  'Result:' lines: %d" % sum(1 for ln in RL if ln.startswith("Result:")))
W("  'STATUS:' lines: %s" % [(i + 1, ln) for i, ln in enumerate(RL) if ln.startswith("STATUS:")])
listed = set(re.findall(r"\bS9-[DP]\d\d\b", "\n".join(RL[next(i for i, ln in enumerate(RL)
                                                               if ln.startswith("5.10 ")):])))
W("  S9 items listed in 5.10 and after: %s" % ", ".join(sorted(listed)))
W("  masked earlier-topic status wording in the results file: %d" % len(ELIDE.findall(RESTXT)))
W("  'Handling: FOR CLAUDE.' lines: %d" % sum(1 for ln in RL if ln.strip() == "Handling: FOR CLAUDE."))
print("C99: wrote", out.close())
