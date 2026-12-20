#!/usr/bin/env python3
"""C99 — the drafting helper's self-check (A11 step 9; read-only). Results form, section 7.

Reads: the results file (draft/A11_STEP9_RESULTS_2026-12-19.txt); every committed file at 35a0516 (git show
listings and git show of each file, through work/lib.py); the five registers at 7b83e37, the commit before A11 opened
(git show 7b83e37:<path>, for quotations of an earlier wording); inputs/COMMITTED_PINS.tsv (paths only); the
provenance copies under inputs/provenance/ and the two briefs (only to tell where a quotation that is not in a
committed file comes from); the raw files in draft/raw/. Writes raw/C99_selfcheck.txt. Deterministic; no timestamps.

  A. raw files: SHA-256 now against the values printed before every script was run again (all scripts were run again
     from the shell just before this one; the values below were printed before that run);
  B. quotations: every straight-quoted string of the results file, joined across its line wraps, white space
     collapsed; quotation marks are paired as opening and closing marks (a quotation inside a quotation is paired
     inside it). From the results text around it (quoted text left out): the line numbers it gives within 160
     characters before or after the quotation ("line N", "lines N-M, K and J", "L<n>" with 3 to 5 digits,
     "<register> N", "N:"), and the files the text names within 300 characters before it, in the parenthesis right
     after it, or earlier in its own section (AUDIT, STUDY, a register's short or full name, "register", D-nn for
     the Decision Register, Annn-nn entries for the Open Issues Register, a document number, "brief", "provenance",
     a raw file). The quotation is looked up word for word in the named files first, then in every committed file,
     the registers at 7b83e37, the provenance copies, the briefs and the raw files. AT A CITED LINE: its first piece
     begins within three lines of a line number given near it. An elided quotation ("..." or "…") is looked up piece
     by piece, in order. A quotation holding a placeholder (<...>, "line N", "L<n>", "Bnn", "L..") is a form, not a
     quotation: its literal parts are looked up. A quotation not found as written is looked up again with markup
     (** and backquotes, backslashes) removed and typographic quotation marks made straight; that is said.
  C. IDs: every token of the form PREFIX-NN named in the results file, looked up in the AUDIT's records, the Open
     Issues Register's A11 entries, the results file's own S9 items, or the committed text;
  D. counts: every number in the text of each check section C01 to C15 and of sections 1 and 3 to 6 that is not a
     line number, date, time, section number or ID, looked up as a token in the raw files that the section names
     (sections 1 and 3 to 6: also the raw files named in the check sections they cite);
  E. form: line lengths, statuses, the S9 items defined and listed, words the briefs keep out, quotation marks in
     pairs, and forms the briefs do not allow (addresses, long hexadecimal strings, absolute paths).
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
PARENT = "7b83e37"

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


REGS = [lib.AFR, lib.OIR, lib.TCR, lib.DR, lib.SI]
LINES = dict(COMMITTED)
KIND = {p: "committed" for p in COMMITTED}
for rp in REGS:
    LINES[PARENT + ":" + rp] = lib.show_bytes(rp, PARENT).decode("utf-8").split("\n")
    KIND[PARENT + ":" + rp] = "history"
for kind, D in (("provenance", read_tree(os.path.join(ROOT, "inputs", "provenance"))),
                ("brief", read_tree(os.path.join(ROOT, "briefs")))):
    for p in sorted(D):
        LINES[p] = D[p]
        KIND[p] = kind
for n in sorted(os.listdir(RAWD)):
    if n == "C99_selfcheck.txt":
        continue
    with open(os.path.join(RAWD, n), encoding="utf-8") as f:
        LINES["draft/raw/" + n] = f.read().split("\n")
    KIND["draft/raw/" + n] = "raw"
SRC = {p: Src(L) for p, L in LINES.items()}
KORDER = ["committed", "history", "provenance", "brief", "raw"]
ORDER = sorted(SRC, key=lambda p: (KORDER.index(KIND[p]), p))


def strip_mk(s):
    s = s.replace("**", "").replace("`", "").replace("\\", "")
    for a, b in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"')):
        s = s.replace(a, b)
    return s


SSRC = {}


def ssrc(p):
    if p not in SSRC:
        SSRC[p] = Src([strip_mk(x) for x in LINES[p]])
    return SSRC[p]


SHORT = {lib.AUDIT: "AUDIT", lib.STUDY: "STUDY", lib.INTENT: "INTENT-SOURCES", lib.AFR: "AFR", lib.OIR: "OIR",
         lib.TCR: "TCR", lib.DR: "DR", lib.SI: "SI"}


def short(p):
    if p is None:
        return "-"
    if p in SHORT:
        return SHORT[p]
    k = KIND.get(p)
    if k == "committed":
        return ("A11/" + p[len(lib.A11DIR):]) if p.startswith(lib.A11DIR) else p
    if k == "history":
        return "%s %s" % (SHORT[p.split(":", 1)[1]], "at " + PARENT)
    if k == "raw":
        return "raw/" + os.path.basename(p)
    return "%s:%s" % (k, os.path.basename(p))


PINS = {}
with open(os.path.join(ROOT, "inputs", "COMMITTED_PINS.tsv"), encoding="utf-8") as f:
    for ln in f:
        c = ln.rstrip("\n").split("\t")
        if c and c[0] and not c[0].startswith("#") and "/" in c[0]:
            PINS[os.path.basename(c[0])] = c[0]


def byname(base):
    if base in PINS and PINS[base] in COMMITTED:
        return PINS[base]
    hits = [p for p in sorted(COMMITTED) if os.path.basename(p) == base]
    return hits[0] if hits else None


HINTS = [(re.compile(r"\bAUDIT\b"), [lib.AUDIT]), (re.compile(r"\bSTUDY\b"), [lib.STUDY]),
         (re.compile(r"\bAFR\b|Audit Findings Register"), [lib.AFR]),
         (re.compile(r"\bOIR\b|Open Issues Register|\bA\d\d-\d\d\b"), [lib.OIR]),
         (re.compile(r"\bTCR\b|Topic Completion Register"), [lib.TCR]),
         (re.compile(r"\bDR\b|Decision Register|\bD-\d\d\b"), [lib.DR]),
         (re.compile(r"\bSI\b|Source Inventory"), [lib.SI]),
         (re.compile(r"(?i)intent-sources|intent sources"), [lib.INTENT]),
         (re.compile(r"\bDocument 04\b"), [byname("04_TOPIC_INVESTIGATION_WORKFLOW_AND_AI_CONTINUITY_PROTOCOL_"
                                                  "2026-11-03.md")]),
         (re.compile(r"\bDocument 05\b"), [byname("05_PROJECT_GOVERNANCE_AND_DECISION_CONTROL_2026-11-03.md")]),
         (re.compile(r"\bDocument 07\b"), [byname("07_REPOSITORY_DOCUMENTATION_AND_RECORD_MANAGEMENT_2026-11-03.md")]),
         (re.compile(r"\bDocument 08\b"), [byname("08_LEGACY_STUDY_AND_AUDIT_METHODOLOGY_2026-11-03.md")]),
         (re.compile(r"(?i)\bregisters?\b"), REGS),
         (re.compile(r"\b1c164c9\b|\b%s\b|\bold line\b" % PARENT), [PARENT + ":" + rp for rp in REGS]),
         (re.compile(r"(?i)\bbriefs?\b"), [p for p in ORDER if KIND[p] == "brief"]),
         (re.compile(r"(?i)\bprovenance\b"), [p for p in ORDER if KIND[p] == "provenance"])]
EVID = re.compile(r"\b(A11_[A-Z][A-Z_]+_2026-12-\d\d\.md)")
RAWN = re.compile(r"raw/(C\d\d[A-Za-z0-9_]*\.txt)")
TOPIC_AUDIT = re.compile(r"\b(A\d\d)(?:'s)? AUDIT\b")


def named(text):
    """Files the text names, nearest the end of the text first (each list of a hint in its own order)."""
    hits = []
    for rx, paths in HINTS:
        for m in rx.finditer(text):
            hits.append((m.start(), [x for x in paths if x]))
    for m in EVID.finditer(text):
        p = byname(m.group(1))
        if p:
            hits.append((m.start(), [p]))
    for m in RAWN.finditer(text):
        p = "draft/raw/" + m.group(1)
        if p in SRC:
            hits.append((m.start(), [p]))
    for m in TOPIC_AUDIT.finditer(text):
        ps_ = [p for p in sorted(COMMITTED) if os.path.basename(p).startswith(m.group(1) + "_AUDIT_")]
        if ps_:
            hits.append((m.start(), ps_[:1]))
    seq = []
    for _, paths in sorted(hits, key=lambda h: -h[0]):
        for x in paths:
            if x not in seq:
                seq.append(x)
    return seq


# ------------------------------------------------------------------------------------------------------------- results text
with open(RES, encoding="utf-8") as f:
    RL = f.read().split("\n")
RESTXT = "\n".join(RL)
line_starts = []
parts_j = []
o = 0
for ln in RL:
    s = ln.strip()
    line_starts.append(o)
    parts_j.append(s)
    o += len(s) + 1
joined = " ".join(parts_j)


def res_line(off):
    return bisect.bisect_right(line_starts, off)


SECT_HEADS = []
for i, ln in enumerate(RL):
    m = re.match(r"^(C\d\d)\. ", ln) or re.match(r"^(\d)\. [A-Z]", ln)
    if m:
        SECT_HEADS.append((i + 1, m.group(1)))


def sect_of(lno):
    s, start = "top", 1
    for n, c in SECT_HEADS:
        if n <= lno:
            s, start = c, n
        else:
            break
    return s, start


OPEN_PREV = set(" ([{'\"/\u2014\u2013-")
CLOSE_NEXT = set(" .,;:)]}!?'\"/\u2014\u2013-")


def pair_quotes(t):
    """Pairs (opening index, closing index) of straight quotation marks, nested pairs included; unpaired marks."""
    stack = []
    pairs = []
    ambig = []
    unpaired = []
    for i, ch in enumerate(t):
        if ch != '"':
            continue
        prev = t[i - 1] if i > 0 else " "
        nxt = t[i + 1] if i + 1 < len(t) else " "
        can_open = prev in OPEN_PREV and not nxt.isspace() and (nxt not in ")]},.;:" or t[i + 1:i + 4] == "...")
        can_close = nxt in CLOSE_NEXT and not prev.isspace()
        if can_open and not can_close:
            closing = False
        elif can_close and not can_open:
            closing = True
        else:
            ambig.append(i)
            closing = bool(stack)
        if closing and stack:
            pairs.append((stack.pop(), i))
        elif closing:
            unpaired.append(i)
        else:
            stack.append(i)
    unpaired.extend(stack)
    return sorted(pairs), sorted(ambig), sorted(unpaired)


PAIRS, ODD, UNPAIRED = pair_quotes(joined)
mk = list(joined)
for a, b in PAIRS:
    for i in range(a + 1, b):
        mk[i] = " "
masked = "".join(mk)

NUMSEQ = r"(\d{1,5}(?:\s?(?:-|to)\s?\d{1,5})?(?:(?:,\s?|\sand\s)\d{1,5}(?:\s?(?:-|to)\s?\d{1,5})?)*)"
LINE_TOK = re.compile(r"\b(?:lines?\s?|L(?=\d{3,5}\b))" + NUMSEQ)
REGSEQ = r"(\d{2,5}(?![.\d])(?:\s?-\s?\d{1,5})?(?:(?:,\s?|\sand\s)\d{2,5}(?![.\d])(?:\s?-\s?\d{1,5})?)*)"
REG_TOK = re.compile(r"\b(?:AFR|OIR|TCR|DR|SI)\s(?:line\s)?" + REGSEQ)
COLON_TOK = re.compile(r"(?<![\w.,:-])(\d{3,5})(?:-(\d{3,5}))?:(?=\s)")


def fix_range(a, b):
    a = int(a)
    if b is None:
        return (a, a)
    sa, sb = str(a), str(b)
    bb = int(sb)
    if bb < a and len(sb) < len(sa):
        bb = int(sa[:len(sa) - len(sb)] + sb)
    return (a, bb)


def ranges(seq):
    res = []
    for part in re.split(r",\s?|\sand\s", seq):
        m = re.match(r"(\d{1,5})(?:\s?(?:-|to)\s?(\d{1,5}))?$", part.strip())
        if m:
            res.append(fix_range(m.group(1), m.group(2)))
    return res


def cited_near(text):
    res = []
    for t in LINE_TOK.finditer(text):
        res += ranges(t.group(1))
    for t in REG_TOK.finditer(text):
        res += ranges(t.group(1))
    for t in COLON_TOK.finditer(text):
        res.append(fix_range(t.group(1), t.group(2)))
    return sorted(set(res))


def pieces(q):
    ps = [x.strip() for x in re.split(r"\s*(?:\.\.\.|…)\s*", q)]
    return [x for x in ps if len(x) >= 4]


def find_seq(src, ps, limit=20000):
    """Every in-order occurrence of the pieces ps in src.text: list of (first line, last line)."""
    t = src.text
    res = []
    k = t.find(ps[0])
    while k >= 0 and len(res) < limit:
        cur = k + len(ps[0])
        last = cur - 1
        ok = True
        for x in ps[1:]:
            j = t.find(x, cur)
            if j < 0:
                ok = False
                break
            cur = j + len(x)
            last = cur - 1
        if not ok:
            break
        res.append((src.line_at(k), src.line_at(last)))
        k = t.find(ps[0], k + 1)
    return res


def near(m, cited):
    return any(a - 3 <= m[0] <= b + 3 for (a, b) in cited)


def cand_order(seq):
    res = []
    seen = set()
    for p in list(seq) + ORDER:
        if p in SRC and p not in seen:
            seen.add(p)
            res.append(p)
    return res


def lookup(ps, cited, nseq):
    """(at a cited line?, path, matches, stripped, named?) for the pieces ps; path None if not found.
    The files named near the quotation or earlier in its section are searched first (committed files, then the
    registers at 7b83e37, provenance copies, briefs, raw files; nearest name first within each kind); every other
    file after them."""
    cache = {}

    def ms(p, stripped):
        if (p, stripped) not in cache:
            if stripped:
                cache[(p, stripped)] = find_seq(ssrc(p), [strip_mk(x) for x in ps])
            else:
                cache[(p, stripped)] = find_seq(SRC[p], ps)
        return cache[(p, stripped)]

    nset = set(nseq)
    named_order = sorted([p for p in nseq if p in SRC], key=lambda p: (KORDER.index(KIND[p]), nseq.index(p)))
    rest = [p for p in ORDER if p not in nset]
    for group, is_named in ((named_order, True), (rest, False)):
        if cited:
            for p in group:
                for stripped in (False, True):
                    at = [m for m in ms(p, stripped) if near(m, cited)]
                    if at:
                        return True, p, at, stripped, is_named
        for p in group:
            for stripped in (False, True):
                if ms(p, stripped):
                    return False, p, ms(p, stripped), stripped, is_named
    return False, None, [], False, False


FORM_RX = re.compile(r"<[^<>\"]{1,40}>|\bline N\b|L<n>|\bBnn\b|\bL\.\.")

# ------------------------------------------------------------------------------------------------------------- B
W("=" * 100)
W("B. QUOTATIONS (straight double quotes, paired; joined across line wraps; white space collapsed)")
W("  quotation marks in the results file: %d; pairs: %d; marks paired by position alone: %d %s" % (
    joined.count('"'), len(PAIRS), len(ODD), ["results line %d" % res_line(i) for i in ODD]))
LONGP = [(res_line(a), res_line(b)) for a, b in PAIRS if b - a > 400]
W("  pairs longer than 400 characters (results lines): %s" % (LONGP or "none"))
W("  unpaired marks: %s" % (["results line %d" % res_line(i) for i in UNPAIRED] or "none"))
rows_b = []
short_q = []
done_outer = []
inner_ok = 0
for (a, b) in PAIRS:
    off, end = a + 1, b
    qn = norm(joined[off:end])
    rl = res_line(off)
    sc, s0 = sect_of(rl)
    blank = any(RL[i].strip() == "" for i in range(rl - 1, res_line(end)))
    outer = [x for x in done_outer if x[0] < a and b < x[1]]
    if outer:
        inner_ok += 1
        continue
    if len(qn) < 4:
        short_q.append((rl, qn))
        continue
    cited = cited_near(masked[max(0, a - 160):a] + " | " + masked[b + 1:b + 161])
    mpar = re.match(r"\s*[.,;:]?\s*\(([^()]{0,160})", masked[b + 1:b + 200])
    near_names = named(mpar.group(1) if mpar else "") + named(masked[max(0, a - 300):a])
    sect_names = named(masked[line_starts[s0 - 1]:a])
    nseq = []
    for x in near_names + sect_names:
        if x not in nseq:
            nseq.append(x)
    nset = set(nseq)
    ps = pieces(qn) or [qn]
    if FORM_RX.search(qn):
        # a placeholder-like word may be the file's own words: a verbatim match in a named file is taken first
        at, p, mm, stripped, isn = lookup(ps, cited, nseq)
        if p is not None and isn:
            done_outer.append((a, b))
            rows_b.append((rl, sc, ("AT A CITED LINE" if at else "IN A NAMED FILE") + (
                "" if KIND[p] == "committed" else " (%s)" % KIND[p].upper()), "%s:%s [the form's words are the "
                "file's own]" % (short(p), ",".join(str(m[0]) for m in mm[:6])), qn, cited, near_names, blank,
                len(mm)))
            continue
        lits = [x.strip(" ,;:.") for x in re.split(FORM_RX.pattern + r"|\.\.\.|…", qn)]
        lits = [x for x in lits if len(x) >= 4]
        where = None
        for p in sorted([x for x in nseq if x in SRC], key=lambda x: (KORDER.index(KIND[x]), nseq.index(x))) + [
                x for x in ORDER if x not in nset]:
            if lits and all(x in SRC[p].text for x in lits):
                where = p
                break
        if where:
            det = "literal parts %s found in %s%s" % (lits, short(where), "" if where in nset else
                                                        " (file not named)")
        elif not lits:
            det = "no literal part of 4 characters"
        else:
            det = "literal parts %s not found together in any file read" % lits
        rows_b.append((rl, sc, "FORM", det, qn, cited, near_names, blank, 0))
        continue
    at, p, mm, stripped, isn = lookup(ps, cited, nseq)
    if p is None:
        rows_b.append((rl, sc, "NOT FOUND", "-", qn, cited, near_names, blank, 0))
        continue
    done_outer.append((a, b))
    kind = KIND[p]
    if at:
        st = "AT A CITED LINE" + ("" if isn else ", FILE NOT NAMED")
    elif isn:
        st = "IN A NAMED FILE"
    else:
        st = "IN A FILE NOT NAMED"
    if kind != "committed":
        st += " (%s)" % kind.upper()
    flag = []
    if stripped:
        flag.append("found once markup is removed")
    tight = min(mm, key=lambda m: m[1] - m[0])
    if len(ps) > 1 and tight[1] - tight[0] > 20:
        flag.append("pieces %d lines apart" % (tight[1] - tight[0]))
    if not at and len(mm) >= 5:
        flag.append("%s%d occurrences in the file" % ("" if len(mm) < 400 else "at least ", len(mm)))
    det = "%s:%s%s" % (short(p), ",".join(str(m[0]) for m in mm[:6]) + (" ..." if len(mm) > 6 else ""),
                       (" [" + "; ".join(flag) + "]") if flag else "")
    rows_b.append((rl, sc, st, det, qn, cited, near_names, blank, len(mm)))


def group_b(r):
    rl, sc, st, det, qn, cited, nn, blank, nm = r
    if st == "NOT FOUND":
        return "a"
    if st == "FORM":
        return "b"
    if "(" in st:
        return "c"
    if "NOT NAMED" in st:
        return "d"
    if "markup" in det or blank:
        return "g"
    if st == "IN A NAMED FILE" and cited:
        return "e" if nm < 5 else "f"
    return None


GROUPS = [("a", "not found"),
          ("b", "forms (a placeholder in the quotation): literal parts looked up"),
          ("c", "found only outside the committed files at 35a0516 (registers at 7b83e37, provenance copies, briefs, "
                "raw files)"),
          ("d", "found in a committed file that the text does not name near it or earlier in its section"),
          ("e", "in a named committed file, fewer than 5 occurrences, not within three lines of a line number given "
                "near it"),
          ("f", "in a named committed file, 5 or more occurrences (a label, status word or recurring phrase), not "
                "within three lines of a line number given near it"),
          ("g", "found only once markup is removed, or spanning a blank line")]
W("")
W("  B.1 Listed for review (every quotation that is not at a line cited near it in a named committed file, and not")
W("      in a named committed file with no line number near it):")
for g, title in GROUPS:
    rows = [r for r in rows_b if group_b(r) == g]
    W("")
    W("  B.1%s %s: %d" % (g, title, len(rows)))
    for r in rows:
        rl, sc, st, det, qn, cited, nn, blank, nm = r
        W("    results line %d [%s] | %s | %s | lines given near it %s | names near it %s%s" % (
            rl, sc, st, det, ",".join("%d-%d" % c if c[0] != c[1] else str(c[0]) for c in cited) or "-",
            ",".join(short(x) for x in nn[:3]) + (" ..." if len(nn) > 3 else "") or "-",
            " | SPANS A BLANK LINE" if blank else ""))
        W("        \"%s\"" % qn[:220])
W("")
W("  B.2 Summary:")
stats = {}
for r in rows_b:
    key = r[2] + (" (markup removed)" if "markup" in r[3] else "")
    stats[key] = stats.get(key, 0) + 1
for k in sorted(stats):
    W("    %-48s %d" % (k, stats[k]))
for g, title in GROUPS:
    W("    %-48s %d" % ("listed in B.1%s" % g, sum(1 for r in rows_b if group_b(r) == g)))
W("    %-48s %d" % ("inside a quotation found as a whole (not apart)", inner_ok))
W("    %-48s %d" % ("short (under 4 characters), not looked up", len(short_q)))
W("    %-48s %d" % ("quotation pairs in all", len(PAIRS)))
W("    short ones: %s" % "; ".join("line %d \"%s\"" % (x, y) for x, y in short_q))
W("")
W("  B.3 Every quotation looked up, by results line: status | file:first line of each match | first 70 characters")
for (rl, sc, st, det, qn, cited, nn, blank, nm) in rows_b:
    W("    %4d %-4s %-34s %-36s \"%s\"" % (rl, sc, st[:34], det.split(" [")[0][:36], qn[:70]))
W("")

# ------------------------------------------------------------------------------------------------------------- C
W("=" * 100)
W("C. IDs NAMED IN THE RESULTS FILE")
A = COMMITTED[lib.AUDIT]
recs = lib.parse_audit_records(A)
ids = lib.audit_ids(A, recs)
summ, ents = lib.parse_oir_a11(COMMITTED[lib.OIR])
defined_s9 = set(re.findall(r"^(S9-[DP]\d\d)\b", RESTXT, re.M))
TOK = re.compile(r"(?<![\w-])([A-Z][A-Z0-9]{0,5}-\d{1,3}[a-c]?)(?![\w-])")
ASR = "\n".join(SRC[p].text for p in [lib.AUDIT, lib.STUDY] + REGS)
A11F = "\n".join(SRC[p].text for p in ORDER if KIND[p] == "committed" and p.startswith(lib.A11DIR))
allc = "\n".join(SRC[p].text for p in ORDER if KIND[p] == "committed")


def has(t, text):
    return re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(t), text) is not None


kinds = {}
notfound = []
where_other = {}
for t in sorted(set(TOK.findall(RESTXT))):
    pre = t.split("-")[0]
    if re.fullmatch(r"L\d+", pre):
        k = "line range L<n>-<n> (not an ID)"
        ok = True
    elif re.fullmatch(r"FP|RQ|SB|XF|GT|SH|LC", pre):
        k = "record (AUDIT block or n.4 row)"
        ok = t in ids or has(t, SRC[lib.AUDIT].text)
    elif pre == "A11":
        k = "entry A11-nn (OIR summary row and entry)"
        ok = t in ents and t in summ
    elif pre == "D":
        k = "decision D-nn (Decision Register heading; else a D-n label in the AUDIT or registers)"
        ok = any(re.match(r"## %s\b" % re.escape(t), ln) for ln in COMMITTED[lib.DR])
        if not ok and has(t, ASR):
            ok = True
            where_other.setdefault("AUDIT/STUDY/registers as a label, not a decision heading", []).append(t)
    elif pre == "C":
        k = "deviation C-n (AUDIT or registers)"
        ok = has(t, ASR)
    elif re.fullmatch(r"A\d\d", pre):
        k = "earlier topic's entry Ann-nn (OIR)"
        ok = has(t, SRC[lib.OIR].text)
    else:
        k = "other ID (AUDIT, STUDY or registers; else A11 files; else any committed file)"
        if has(t, ASR):
            ok, w = True, "AUDIT/STUDY/registers"
        elif has(t, A11F):
            ok, w = True, "A11 evidence files"
        elif has(t, allc):
            ok, w = True, "another committed file"
        else:
            ok, w = False, "-"
        where_other.setdefault(w, []).append(t)
    kinds.setdefault(k, [0, 0])
    kinds[k][0] += 1
    if ok:
        kinds[k][1] += 1
    else:
        notfound.append((k, t))
for k in sorted(kinds):
    W("  %-82s named %4d, found %4d" % (k, kinds[k][0], kinds[k][1]))
for w in sorted(where_other):
    W("  other IDs found in %s: %s" % (w, ", ".join(where_other[w])))
W("  records named that are not a block or an n.4 row but are named in the AUDIT: %s" % (
    ", ".join(t for t in sorted(set(TOK.findall(RESTXT))) if re.fullmatch(r"(?:FP|RQ|SB|XF|GT|SH|LC)-\d+[a-c]?", t)
              and t not in ids) or "none"))
W("  not found (each with the results text around it):")
for k, t in notfound:
    for m in re.finditer(r"(?<![\w-])%s(?![\w-])" % re.escape(t), joined):
        W("    %s (%s), results line %d: ...%s..." % (t, k, res_line(m.start()),
                                                    joined[max(0, m.start() - 90):m.end() + 40]))
if not notfound:
    W("    none")
W("  S9 items defined (sections 3 and 4): %s" % ", ".join(sorted(defined_s9)))
named_s9 = sorted(set(re.findall(r"\bS9-[DP]\d\d\b", RESTXT)))
W("  S9 items named anywhere in the results file: %s; named and not defined: %s" % (
    ", ".join(named_s9), [x for x in named_s9 if x not in defined_s9] or "none"))
W("")

# ------------------------------------------------------------------------------------------------------------- D
W("=" * 100)
W("D. COUNTS: NUMBERS IN EACH SECTION LOOKED UP IN THE RAW FILES IT NAMES")
NUM = re.compile(r"(?<![\w.:/#-])(\d{1,3}(?:,\d{3})+|\d+)(?![\w:/-]|\.\d)")
SKIP_BEFORE = re.compile(r"(?:\blines?|\bline\(s\)|\bL|\bl\.|\brows?|\bitems?|\bsections?|\bRounds?|\bbatch(?:es)?|"
                         r"\bpart|\bpoints?|\bsteps?|\bclauses?|\bRevision|\bto|\bversion|\(|\bfirst|\bpage|"
                         r"\bnumber|\bstage)\s*$")
blocks = []
heads = [(i, m.group(1)) for i, ln in enumerate(RL) for m in [re.match(r"^(C\d\d)\. ", ln)] if m]
closing = [(i, m.group(1)) for i, ln in enumerate(RL) for m in [re.match(r"^(\d)\. [A-Z]", ln)] if m]
allheads = sorted(heads + closing)
for j, (i0, cid) in enumerate(allheads):
    i1 = allheads[j + 1][0] if j + 1 < len(allheads) else len(RL)
    if cid in ("2", "7"):
        continue
    blocks.append((cid, i0, i1))
raw_of = {}
for cid, i0, i1 in blocks:
    raw_of[cid] = sorted(set(re.findall(r"raw/(C\d\d[A-Za-z0-9_]*\.txt)", "\n".join(RL[i0:i1]))))
tot_d = [0, 0]
for cid, i0, i1 in blocks:
    text = "\n".join(RL[i0:i1])
    raws = set(raw_of[cid])
    if not cid.startswith("C"):
        for c in set(re.findall(r"\b(C\d\d)\b", text)):
            raws |= set(raw_of.get(c, []))
        if cid == "1":
            raws.add("C00_pins.txt")
    raws = sorted(raws)
    rawtok = set()
    for r in raws:
        p = os.path.join(RAWD, r)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                rawtok |= set(x.replace(",", "") for x in re.findall(r"\d[\d,]*", f.read()))
    # quotations are checked in B; numbers inside them are not counts of this section
    tq = re.sub(r'"[^"]*"', " ", re.sub(r"\s*\n\s*", " ", text))
    # line numbers: a "line(s) N, M and K" / "lines N-M" / "L<n>" list, or "<register> N" (a register line)
    lspans = [(t.start(1), t.end(1)) for t in LINE_TOK.finditer(tq)] + [(t.start(1), t.end(1))
                                                                        for t in REG_TOK.finditer(tq)]
    miss = []
    n = 0
    for m in NUM.finditer(tq):
        if any(x <= m.start() < y for x, y in lspans):
            continue
        if SKIP_BEFORE.search(tq[max(0, m.start() - 14):m.start()]):
            continue
        v = m.group(1).replace(",", "")
        if len(v) >= 6:
            continue
        n += 1
        if v not in rawtok:
            miss.append((v, norm(tq[max(0, m.start() - 60):m.end() + 30])))
    tot_d[0] += n
    tot_d[1] += n - len(miss)
    W("  %s: raw files %s; numbers %d; in the raw files %d; not in them %d" % (
        cid if cid.startswith("C") else "section " + cid, ", ".join(raws) or "none", n, n - len(miss), len(miss)))
    for v, ctx in miss:
        W("     %s | ...%s..." % (v, ctx))
W("  D.summary: numbers %d; found in the section's raw files %d; not found %d (each listed above)" % (
    tot_d[0], tot_d[1], tot_d[0] - tot_d[1]))
W("")
W("  D.2 The numbers not found as a token, settled one by one:")


def rawtext(name):
    with open(os.path.join(RAWD, name), encoding="utf-8") as f:
        return f.read()


d2 = []
r3 = rawtext("C03_severity.txt")
held = [x for x in ("XF-61", "LC-25") if re.search(r"^%s \|[^\n]*\| latent \|" % x, r3, re.M)]
d2.append(("C03", "127", "raw/C03_severity.txt 'total latent counted 129' %s; the two held records the sentence names "
           "(XF-61, LC-25) carry 'latent' there: %s; 129 - 2 = %d" % ("total latent counted 129" in r3, held,
                                                                       129 - len(held)),
           "total latent counted 129" in r3 and len(held) == 2))
r1 = rawtext("C01_records.txt")
d2.append(("C03", "208", "raw/C01_records.txt 'ISSUE + UNKNOWN blocks: 208' (C01's count, which C03 uses): %s" % (
    "ISSUE + UNKNOWN blocks: 208" in r1), "ISSUE + UNKNOWN blocks: 208" in r1))
for sec, n in (("6.2.1", 2749), ("7.2.1", 4337), ("8.2.1", 6165), ("9.2.1", 7992), ("10.2.1", 9610),
               ("11.2.1", 10578)):
    ok = COMMITTED[lib.AUDIT][n - 1].startswith("#### %s " % sec)
    d2.append(("C06", str(n), "a line number: AUDIT line %d is the heading '#### %s ...': %s" % (n, sec, ok), ok))
m12 = re.search(r"^Statement lines per evidence file: (.*)$", rawtext("C12_evidence_refs.txt"), re.M)
parts12 = [int(x) for x in re.findall(r"EV-\w+ (\d+)", m12.group(1))] if m12 else []
d2.append(("C12", "1149", "sum of raw/C12_evidence_refs.txt 'Statement lines per evidence file' %s = %d" % (
    parts12, sum(parts12)), sum(parts12) == 1149))
ok = COMMITTED[lib.AFR][1902].startswith("**Source")  or "Source" in COMMITTED[lib.AFR][1902][:40]
d2.append(("C13", "1903", "a line number: AFR line 1903 begins %r: %s" % (COMMITTED[lib.AFR][1902][:30], ok), ok))
r14 = rawtext("C14_registers.txt")
b14 = r14[r14.index("B. A11 ENTRIES"):r14.index("\nC. ")]
tcr_n = [int(x) for x in re.findall(r"^\s+TCR: (\d+) sentence\(s\)$", b14, re.M)]
d2.append(("C14", "256", "sum of raw/C14_registers.txt section B 'TCR: N sentence(s)' over %d entries = %d" % (
    len(tcr_n), sum(tcr_n)), len(tcr_n) == 84 and sum(tcr_n) == 256))
for sec, v, how, ok in d2:
    W("    %s %s: %s -> %s" % (sec, v, how, "SETTLED" if ok else "NOT SETTLED"))
W("    settled: %d of %d" % (sum(1 for x in d2 if x[3]), len(d2)))
W("")

# ------------------------------------------------------------------------------------------------------------- E
W("=" * 100)
W("E. FORM")
longl = [i + 1 for i, ln in enumerate(RL) if len(ln) > 120]
W("  lines over 120 characters: %s" % (longl or "none"))
W("  check headings: %s" % ", ".join(c for _, c in heads))
W("  closing section headings: %s" % ", ".join(c for _, c in closing))
W("  'STATUS:' lines: %s" % [(i + 1, ln) for i, ln in enumerate(RL) if ln.startswith("STATUS:")])
W("  'Result:' lines: %d" % sum(1 for ln in RL if ln.startswith("Result:")))
listed = set(re.findall(r"\bS9-[DP]\d\d\b", "\n".join(RL[next(i for i, ln in enumerate(RL)
                                                               if ln.startswith("5.10 ")):])))
W("  S9 items listed in 5.10 and after: %s" % ", ".join(sorted(listed)))
W("  masked earlier-topic status wording in the results file: %d" % len(ELIDE.findall(RESTXT)))
W("  'Handling: FOR CLAUDE.' lines: %d" % sum(1 for ln in RL if ln.strip() == "Handling: FOR CLAUDE."))
W("  unpaired quotation marks: %s" % (["results line %d" % res_line(i) for i in UNPAIRED] or "none"))
EMAIL = re.compile(r"[\w.+-]+\x40[\w-]+\.[A-Za-z]{2,}")
IPV4 = re.compile(r"(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.])")
HEX = re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{9,}(?![0-9a-fA-F])")
ABS = re.compile(r"(?<![\w.])/(?:home|Users|mnt|root|var|opt|srv|etc)/[^\s\"')]*")
WIN = re.compile(r"[A-Za-z]:" + "\\" * 2)
CID = re.compile(r"\b[A-Z]{2}[0-9]{3,}\b")
for name, rx in (("e-mail form", EMAIL), ("IPv4 form", IPV4), ("absolute path", ABS), ("drive-letter path", WIN),
                 ("two capitals and 3+ digits", CID)):
    hits = [(i + 1, m.group(0)) for i, ln in enumerate(RL) for m in rx.finditer(ln)]
    W("  %s: %s" % (name, hits or "none"))
hx = [(i + 1, m.group(0)) for i, ln in enumerate(RL) for m in HEX.finditer(ln) if len(m.group(0)) not in (40, 64)]
W("  hexadecimal strings of 9 or more characters that are not 40 or 64 long: %s" % (hx or "none"))
print("C99: wrote", out.close())
