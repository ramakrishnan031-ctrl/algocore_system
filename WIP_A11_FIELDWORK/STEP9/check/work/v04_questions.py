#!/usr/bin/env python3
"""C04 Questions -- the step9-checker's own script (nothing imported, copied or adapted from draft/work/).

Sources, all at 35a0516 through lib.show (pins checked): the AUDIT sections 5.8 to 11.8 (draft questions) and 12.1;
the STUDY section 19.1; the Open Issues Register's A11 entries A11-01 to A11-61 and its A11 summary table.
Provenance copies (inputs/provenance/step8/, each checked here against inputs/PROVENANCE_PINS.tsv), used only for
which batch carried each question, the wording the sheet gave, and Rama's answer as he gave it: the batch and part
sheets and Rama's answer files.

Wording comparison: whitespace and line wrapping normalised (every run of white space -> one space; ends trimmed);
nothing else is changed. The AUDIT's wording of a question is its text with the AUDIT's own notes left out:
superseded wordings ('Draft wording: <<...>>', 'before: <<...>>', 'before Revision 1: <<...>>'), assembly markers
('(corrected at check: ...)' and the like) and parenthetical notes about the question itself (those containing
'not asked', 'split at', 'split from', 'added at check', 'corrected at check', 'corrected at resolution' or
'confirmation question', or empty once a superseded wording is left out). Every piece left out is listed.
Output: raw/V04_questions.txt
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

PROV = lib.F + "/inputs/provenance/step8/"
SHEETS = {
    "B00": "b00/A11_STEP8_BATCH_B00_FOR_RAMA_REV1_2026-12-17.txt",
    "B01": "b01/A11_STEP8_BATCH_B01_FOR_RAMA_REV1_2026-12-17.txt",
    "B02": "b02/A11_STEP8_BATCH_B02_FOR_RAMA_REV1_2026-12-18.txt",
    "B03": "b03/A11_STEP8_BATCH_B03_FOR_RAMA_REV1_2026-12-18.txt",
    "B04": "b04/A11_STEP8_BATCH_B04_FOR_RAMA_REV1_2026-12-18.txt",
    "B05": "b05/A11_STEP8_BATCH_B05_FOR_RAMA_REV1_2026-12-18.txt",
    "B06": "b06/A11_STEP8_BATCH_B06_FOR_RAMA_REV1_2026-12-18.txt",
    "B07": "b07/A11_STEP8_BATCH_B07_FOR_RAMA_REV1_2026-12-18.txt",
    "B08": "b08/A11_STEP8_BATCH_B08_FOR_RAMA_REV1_2026-12-18.txt",
    "AU4": "au4/A11_STEP8_PART_AU4_B09_TO_B12_SHEET_FOR_RAMA_REV1_2026-12-18.txt",
    "AU5": "au5/A11_STEP8_PART_AU5_B13_TO_B15_SHEET_FOR_RAMA_REV1_2026-12-18.txt",
    "AU6": "au6/A11_STEP8_PART_AU6_B16_TO_B19_SHEET_FOR_RAMA_REV1_2026-12-19.txt",
    "AU7": "au7/A11_STEP8_PART_AU7_B20_AND_B21_SHEET_FOR_RAMA_REV1_2026-12-19.txt",
}
ANSWERS = {
    "B00": ["b00/rama/883c10a9-RAMA_REPLY_TO_CLAUDE_A11_B00_ALL_OPEN_PHASE2_SUGGESTIONS_ACCEPTED_2026-12-17.txt"],
    "B01": ["b01/rama/7b30b434-A11_B01_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "B02": ["b02/rama/c147834d-A11_B02_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt"],
    "B03": ["b03/rama/a4157618-A11_B03_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "B04": ["b04/rama/a4afc7ad-A11_B04_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "B05": ["b05/rama/7ceaf4ed-A11_B05_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "B06": ["b06/rama/df16d08f-A11_STEP8_BATCH_B06_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "B07": ["b07/rama/e611a307-A11_B07_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "B08": ["b08/rama/126144b2-A11_B08_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt",
            "b08/rama/48327f68-A11_B08_READBACK_CONFIRMATION_FOR_CLAUDE_2026-12-18.txt"],
    "AU4": ["au4/rama/887cf7f1-A11_AU4_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "AU5": ["au5/rama/6a1a4d0e-A11_AU5_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt"],
    "AU6": ["au6/rama/REPLY_TO_CLAUDE_A11_AU6_RAMA_DECISIONS_2026-12-19.txt"],
    "AU7": ["au7/rama/REPLY_TO_CLAUDE_A11_AU7_RAMA_DECISIONS_2026-12-19.txt"],
}


def sheet_key(batch):
    n = int(batch[1:])
    if n <= 8:
        return batch
    if n <= 12:
        return "AU4"
    if n <= 15:
        return "AU5"
    if n <= 19:
        return "AU6"
    return "AU7"


_ppins = None
_used = {}


def prov(rel):
    global _ppins
    if _ppins is None:
        _ppins = {}
        with open(lib.F + "/inputs/PROVENANCE_PINS.tsv", encoding="utf-8") as fh:
            for ln in fh.read().split("\n"):
                if ln and not ln.startswith("#"):
                    c = ln.split("\t")
                    _ppins[c[0]] = c[1]
    with open(PROV + rel, "rb") as fh:
        b = fh.read()
    h = hashlib.sha256(b).hexdigest()
    if h != _ppins.get("provenance/step8/" + rel):
        raise RuntimeError("provenance pin mismatch: " + rel)
    _used[rel] = h[:8]
    return b.decode("utf-8")


# ------------------------------------------------------------------ cleaning
DRAFT_PAT = re.compile(r"(?:[Dd]raft wordings?(?: \([^)]*\))?[:](?:\*\*)? ?«|before(?: Revision 1)?[:] ?«)")
NOTE_KEYS = ("not asked", "split at", "split from", "added at check", "corrected at check",
             "corrected at resolution", "confirmation question")


def cut_drafts(t):
    out, cut, i = [], [], 0
    while True:
        m = DRAFT_PAT.search(t, i)
        if not m:
            out.append(t[i:])
            break
        out.append(t[i:m.start()])
        j = lib._skip_guillemets(t, m.end() - 1)
        cut.append(t[m.start():j])
        i = j
    return "".join(out), cut


def is_note(inner):
    s = inner.lower()
    if not s.strip(" ;,.:"):
        return True
    if lib.MARKER_RE.match("(" + inner):
        return True
    return any(k in s for k in NOTE_KEYS)


def cut_notes(t):
    out, cut, i, n = [], [], 0, len(t)
    while i < n:
        if t[i] == "(":
            depth, j = 0, i
            while j < n:
                if t[j] == "(":
                    depth += 1
                elif t[j] == ")":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            grp = t[i:j + 1]
            if is_note(grp[1:-1]):
                cut.append(grp)
            else:
                out.append(grp)
            i = j + 1
            continue
        out.append(t[i])
        i += 1
    return "".join(out), cut


def clean(t):
    t1, c1 = cut_drafts(t)
    t2, c2 = cut_notes(t1)
    return lib.norm(t2), c1 + c2


def short(s, n=110):
    s = lib.norm(s)
    return s if len(s) <= n else s[:n - 3] + "..."


def ids_in(s):
    return sorted(set("%s-%s" % m for m in lib.ID_RE.findall(s or "")), key=lambda x: (lib.PART_ORDER.index(
        lib.PREFIX_PART[x[:2]]), x))


def first_diff(a, b):
    wa, wb = a.split(" "), b.split(" ")
    k = 0
    while k < min(len(wa), len(wb)) and wa[k] == wb[k]:
        k += 1
    return "word %d: AUDIT ...%s... / other ...%s..." % (k + 1, " ".join(wa[max(0, k - 4):k + 6]),
                                                        " ".join(wb[max(0, k - 4):k + 6]))


# ------------------------------------------------------------------ AUDIT draft questions
ls = lib.lines(lib.AUDIT)


def subsection(key):
    s = None
    for i, l in enumerate(ls, 1):
        if s is None and l.startswith("### " + key + " "):
            s = i
        elif s is not None and (l.startswith("### ") or l.startswith("## ")):
            return s, i - 1
    return s, len(ls)


def sheet_id(part, qid):
    if part == "AU1":
        return "AU1-Q4" if qid == "Q-04" else qid
    if part in ("AU2", "AU3"):
        return qid
    if part == "AU4":
        return "AU4-Q" + qid
    if part == "AU5":
        return "AU5-Q" + qid[2:]
    if part == "AU6":
        return "AU6-Q" + qid
    return "AU7-Q" + str(int(qid[2:]))


questions = []   # dicts
pointers = []
for part, sec, _p in lib.PARTS:
    key = "%d.8" % sec
    s, e = subsection(key)
    if part in ("AU1", "AU2", "AU4", "AU5", "AU7"):
        for i in range(s, e + 1):
            l = ls[i - 1]
            if not l.startswith("| ") or l.startswith("|---"):
                continue
            c = lib.split_row(l)
            if c[0] in ("#", "ID", "No."):
                continue
            if c[0] == "(pointer)":
                pointers.append((part, i, c[1][:60], ids_in(c[2])))
                continue
            txt, cuts = clean(c[1])
            questions.append({"part": part, "sub": key, "qid": c[0], "line": i, "records": ids_in(c[2]),
                              "leadin": "", "text": txt, "cuts": cuts})
    elif part == "AU3":
        items = []
        for i in range(s, e + 1):
            l = ls[i - 1]
            if l.startswith("- Q"):
                items.append([i, l])
            elif items and l.startswith("  ") and l.strip():
                items[-1][1] += " " + l.strip()
            elif items and not l.strip():
                items.append(None) if False else None
        for i, l in items:
            m = re.match(r"^- (Q\d) \(([^)]*)\): (.*)$", l)
            label, recs, body = m.group(1), m.group(2), m.group(3)
            body_c, cuts = clean(body)
            subs = list(re.finditer(r"\b(Q\d[ab])(?: \(([^)]*)\))?: ", body_c))
            if not subs:
                questions.append({"part": part, "sub": key, "qid": label, "line": i, "records": ids_in(recs),
                                  "leadin": "", "text": body_c, "cuts": cuts})
                continue
            leadin = body_c[:subs[0].start()].strip()
            for k, sm in enumerate(subs):
                end = subs[k + 1].start() if k + 1 < len(subs) else len(body_c)
                srec = ids_in(sm.group(2)) if sm.group(2) else ids_in(recs)
                questions.append({"part": part, "sub": key, "qid": sm.group(1), "line": i, "records": srec,
                                  "leadin": leadin, "text": body_c[sm.end():end].strip(), "cuts": cuts,
                                  "label": sm.group(2) or ""})
    elif part == "AU6":
        cur = None
        for i in range(s, e + 1):
            l = ls[i - 1]
            m = re.match(r"^(\d)\. \(((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})\) (.*)$", l)
            if m:
                body_c, cuts = clean(m.group(3))
                cur = {"part": part, "sub": key, "qid": m.group(1), "line": i, "records": [m.group(2)],
                       "leadin": "", "text": body_c, "cuts": cuts}
                questions.append(cur)
                continue
            m = re.match(r"^\s+- (\d[a-c])\. (.*)$", l)
            if m and cur is not None:
                if cur["qid"] == m.group(1)[0] and cur in questions:
                    questions.remove(cur)
                    cur["is_leadin_of_split"] = True
                body_c, cuts = clean(m.group(2))
                questions.append({"part": part, "sub": key, "qid": m.group(1), "line": i,
                                  "records": cur["records"], "leadin": "", "parent_text": cur["text"],
                                  "parent_line": cur["line"], "text": body_c, "cuts": cuts + cur["cuts"]})

for q in questions:
    q["sid"] = sheet_id(q["part"], q["qid"])

# ------------------------------------------------------------------ STUDY 19.1 and AUDIT 12.1
st = lib.lines(lib.STUDY)
s191 = e191 = None
for i, l in enumerate(st, 1):
    if l.startswith("### 19.1 "):
        s191 = i
    elif s191 and e191 is None and (l.startswith("### ") or l.startswith("## ")) and i > s191:
        e191 = i - 1
study191 = lib.norm(" ".join(st[s191:e191]))          # lines after the heading
s121, e121 = subsection("12.1")
a121_lines = []
for i in range(s121 + 1, e121 + 1):
    l = ls[i - 1]
    if l.startswith(">"):
        a121_lines.append(l[1:])
audit121 = lib.norm(" ".join(a121_lines))
study191_body = lib.norm(" ".join(st[s191 + 1:e191]))   # from the line after the heading's blank line on

# ------------------------------------------------------------------ register entries
entries, summary, bounds = lib.oir_a11_entries()
P_B00 = re.compile(r"^Batch (B00), item (\d) \(the STUDY item (P7-S\d+(?: SQ\d)?), ([^)]*)\): ")
P_Q = re.compile(r"^(?:Part (AU\d), batch|Batch) (B\d\d), (intent|confirmation|recall) question (\S+) \(([^)]*)\): ")
P_R = re.compile(r"^(?:Part (AU\d), batch|Batch) (B\d\d), contested KNOWN DEFECT reading (R-\d) of record "
                 r"((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})")
TAIL = re.compile(r'" (?=A question|Recorded as|The options)')
SPLIT = re.compile(r'"(?: and |, with the STUDY\'s note | )"')


def quoted_segments(rest):
    if not rest.startswith('"'):
        return None
    t = TAIL.search(rest)
    if not t:
        return None
    return [x for x in SPLIT.split(rest[1:t.start()])]


def answer_file_text(batch):
    out = []
    for rel in ANSWERS[sheet_key(batch)]:
        out.append((rel, prov(rel)))
    return out


def find_answer(batch, sid):
    pat = re.compile(r"^(?:- |\d\. )?" + re.escape(sid) + r"(?: \((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}\))?\s*(?::|-|—)\s*"
                     r"OPEN\b.*$", re.M)
    hits = []
    for rel, txt in answer_file_text(batch):
        for m in pat.finditer(txt):
            ln = txt.count("\n", 0, m.start()) + 1
            hits.append("%s L%d %r" % (rel.split("/")[-1][:24], ln, m.group(0).strip()))
    return hits


def check_quotes_in_answers(batch, res2):
    """Every double-quoted string in the Resolution's (2) part, looked for in Rama's answer file(s)."""
    files = answer_file_text(batch)
    out = []
    for q in re.findall(r'"([^"]+)"', res2):
        found = None
        for rel, txt in files:
            if q in txt:
                found = "verbatim"
                break
            if lib.norm(q) in lib.norm(txt):
                found = "whitespace-normalised"
                break
        out.append((q, found))
    return out


reg = {}
for eid in sorted(entries):
    if int(eid[4:]) > 61:
        continue
    e = entries[eid]
    f = e["fields"]
    qln, qtxt = f["Question or discrepancy"]
    r = {"eid": eid, "line": e["line"], "title": e["title"], "qline": qln}
    tb = re.match(r"^Batch (B\d\d), ", e["title"])
    r["batch_title"] = tb.group(1) if tb else None
    m = P_B00.match(qtxt)
    if m:
        r.update(kind="routing", batch=m.group(1), sid=m.group(3), item=m.group(2), stated=m.group(4),
                 segs=quoted_segments(qtxt[m.end():]))
    else:
        m = P_Q.match(qtxt)
        if m:
            r.update(kind=m.group(3), part_word=m.group(1), batch=m.group(2), sid=m.group(4), stated=m.group(5),
                     segs=quoted_segments(qtxt[m.end():]))
            ms = re.search(r"draft question(?: (\S+?))?, section (\d+\.\d+)", m.group(5))
            r["stated_qid"] = ms.group(1) if ms and ms.group(1) else None
            r["stated_sec"] = ms.group(2) if ms else None
            r["claims_unchanged"] = "its wording unchanged" in m.group(5)
        else:
            m = P_R.match(qtxt)
            if m:
                r.update(kind="reading", part_word=m.group(1), batch=m.group(2), sid=m.group(3),
                         rec=m.group(4), segs=None)
            else:
                r.update(kind="UNPARSED", batch=None, sid=None, segs=None)
    imp = f.get("Impact", (None, ""))[1]
    mi = re.search(r"Record IDs covered by this answer: (.*?)(?:\.\s*$|$)", imp)
    r["imp_records"] = ids_in(mi.group(1)) if mi else None
    st_ln, st_txt = f.get("Status", (None, ""))
    ms = re.match(r"^(?:(History|Reading|Recollection): )?(OPEN QUESTION|OPEN FOR RAMA) \(Rama answered OPEN, "
                  r"(\d\d-[A-Z][a-z]{2}-\d{4})", st_txt)
    r["status"] = ("%s%s, Rama answered OPEN %s" % ((ms.group(1) + ": ") if ms.group(1) else "", ms.group(2),
                                                    ms.group(3))) if ms else "NOT AS EXPECTED: " + short(st_txt, 60)
    r["status_line"] = st_ln
    rw_ln, rw = f.get("Raised with Rama", (None, ""))
    md = re.match(r"^(\d\d-[A-Z][a-z]{2}-\d{4})", rw)
    r["raised"] = md.group(1) if md else None
    mb = re.search(r"\b[Bb]atch (B\d\d)\b", rw)
    r["raised_batch"] = mb.group(1) if mb else None
    rs_ln, rs = f.get("Resolution", (None, ""))
    m2 = re.search(r"\(2\) (.*?)(?= \(3\) |$)", rs)
    r["res2"] = m2.group(1) if m2 else ""
    r["res_line"] = rs_ln
    sm = summary.get(eid)
    r["summary"] = sm
    reg[eid] = r

AFR_ROWS = {c[0]: (ln, c) for ln, c in lib.afr_a11_rows()[0]}


def afr_batches(recs, batch):
    out_, ok = [], True
    for rid in recs:
        row = AFR_ROWS.get(rid)
        if row is None:
            out_.append("%s no row" % rid)
            continue
        mb2 = re.search(r"\b(B\d\d)\b", row[1][12])
        b = mb2.group(1) if mb2 else "?"
        out_.append("%s %s (line %d)" % (rid, b, row[0]))
        if b != batch:
            ok = False
    return out_, ok


def summary_ok(r, ident):
    if not r["summary"]:
        return None, False
    sl, sc = r["summary"]
    ok = ident in sc[1] and ("batch " + r["batch"] in sc[1] or "batch-" + r["batch"] in sc[1]) and \
        r["batch"] in sc[2] and "Rama answered OPEN" in sc[3]
    return sl, ok


# ------------------------------------------------------------------ sheets
sheet_txt = {k: prov(v) for k, v in SHEETS.items()}


def sheet_block(key, sid):
    """The sheet's question block: header line '<sid> (AUDIT ...' then the quoted lines up to 'Record IDs covered'."""
    lines_ = sheet_txt[key].split("\n")
    hits = []
    for i, l in enumerate(lines_, 1):
        if re.match("^" + re.escape(sid) + r" \(AUDIT ", l):
            body = []
            j = i
            while j < len(lines_) and not lines_[j].strip().startswith("Record IDs covered by this answer"):
                body.append(lines_[j])
                j += 1
            rec = lines_[j].strip() if j < len(lines_) else ""
            hits.append((i, lib.norm(" ".join(body)), rec))
    return hits


def sheet_leadin(key, sid):
    lines_ = sheet_txt[key].split("\n")
    for i, l in enumerate(lines_, 1):
        m = re.match(r"^The AUDIT's common lead-in to (\S+) and (\S+) \(wording unchanged\):$", l)
        if m and sid in (m.group(1), m.group(2)):
            body = []
            j = i
            while j < len(lines_) and lines_[j].startswith("  "):
                body.append(lines_[j])
                j += 1
            return i, lib.norm(" ".join(body))
    return None, None


def section_a_batches(key, sid):
    lines_ = sheet_txt[key].split("\n")
    cur = None
    found = []
    tok = re.compile(r"(?<![\w-])" + re.escape(sid) + r"(?![\w])")
    for i, l in enumerate(lines_, 1):
        m = re.match(r"^SECTION A, BATCH (B\d\d) - ", l)
        if m:
            cur = m.group(1)
            continue
        if l.startswith("SECTION ") and not l.startswith("SECTION A, BATCH"):
            cur = None
        if cur and tok.search(l):
            found.append("%s L%d" % (cur, i))
    return found


def unq(s):
    s = s.strip()
    if s.startswith('"') and s.endswith('"'):
        return s[1:-1]
    return None


# ------------------------------------------------------------------ assemble
out = []
out.append("V04 QUESTIONS (step9-checker, work/v04_questions.py; the checker's own script)")
out.append("Inputs at 35a0516 (git show, pins checked): %s %s; %s %s; %s %s" % (
    "AUDIT", lib.sha8(lib.show_bytes(lib.AUDIT)), "STUDY", lib.sha8(lib.show_bytes(lib.STUDY)),
    "OPEN_ISSUES_REGISTER", lib.sha8(lib.show_bytes(lib.OIR))))
out.append("Normalisation for every wording comparison: runs of white space (line wrapping included) -> one space, "
           "ends trimmed; nothing else changed.")
out.append("")
out.append("SECTION 1. AUDIT DRAFT QUESTIONS (sections 5.8 to 11.8), as delimited by this script")
order = {p: k for k, p in enumerate(lib.PART_ORDER)}
questions.sort(key=lambda q: (order[q["part"]], q["line"], q["qid"]))
for q in questions:
    out.append("%s %s (step-8 ID %s) AUDIT %s line %d; records %s" % (q["part"], q["qid"], q["sid"], q["sub"],
                                                                      q["line"], ", ".join(q["records"])))
    if q.get("leadin"):
        out.append("  lead-in: " + q["leadin"])
    if q.get("parent_text"):
        out.append("  item line %d (its own words, not part of the sub-question): %s" % (q["parent_line"],
                                                                                         q["parent_text"]))
    out.append("  wording: " + q["text"])
    for c in q["cuts"]:
        out.append("  left out: " + short(c, 100))
per_part = {}
for q in questions:
    per_part[q["part"]] = per_part.get(q["part"], 0) + 1
out.append("questions per part: " + ", ".join("%s %d" % (p, per_part.get(p, 0)) for p in lib.PART_ORDER) +
           "; total %d" % len(questions))
for p in pointers:
    out.append("pointer row (not a draft question): %s line %d: %s...; records %s" % (p[0], p[1], p[2],
                                                                                    ", ".join(p[3])))
out.append("")

# map questions to entries
by_sid = {}
for eid, r in reg.items():
    if r["kind"] in ("intent", "confirmation", "recall"):
        by_sid.setdefault(r["sid"], []).append(eid)
out.append("SECTION 2. THE 51 QUESTIONS: batch, answer, entry, wording")
table = []
n_equal = n_diff = 0
problems = []
for q in questions:
    sid = q["sid"]
    eids = by_sid.get(sid, [])
    out.append("%s %s / %s (AUDIT line %d)" % (q["part"], q["qid"], sid, q["line"]))
    if len(eids) != 1:
        out.append("  ENTRY: %s" % (eids or "NONE"))
        problems.append("%s: entries %s" % (sid, eids))
        continue
    r = reg[eids[0]]
    out.append("  entry %s (heading line %d; question cell line %d); kind '%s'; batch: title %s, cell %s, "
               "raised-with-Rama cell %s (%s)" % (r["eid"], r["line"], r["qline"], r["kind"], r["batch_title"],
                                                  r["batch"], r["raised_batch"], r["raised"]))
    # stated AUDIT id and section
    st_qid = r.get("stated_qid") or r["sid"]
    ok_id = (st_qid == q["qid"]) and (r.get("stated_sec") == q["sub"])
    out.append("  register states: AUDIT question %s, section %s, wording unchanged: %s -> %s" % (
        st_qid, r.get("stated_sec"), r.get("claims_unchanged"), "MATCHES the AUDIT's ID and section" if ok_id
        else "DOES NOT MATCH (AUDIT %s, %s)" % (q["qid"], q["sub"])))
    if not ok_id:
        problems.append("%s: stated id/section" % sid)
    # wording
    segs = [lib.norm(x) for x in (r["segs"] or [])]
    aud = ([q["leadin"]] if len(segs) == 2 else []) + [q["text"]]
    if segs == aud:
        wres = "EQUAL"
        n_equal += 1
    else:
        wres = "DIFFERENT"
        n_diff += 1
        problems.append("%s: wording" % sid)
    out.append("  register wording (%d segment%s) against the AUDIT: %s" % (len(segs), "" if len(segs) == 1 else "s",
                                                                          wres))
    if wres != "EQUAL":
        for k in range(max(len(segs), len(aud))):
            a = aud[k] if k < len(aud) else ""
            b = segs[k] if k < len(segs) else ""
            if a != b:
                out.append("    segment %d: %s" % (k + 1, first_diff(a, b)))
                out.append("    register: " + b)
    # records
    rr = r["imp_records"]
    out.append("  records: AUDIT %s; register Impact %s -> %s" % (", ".join(q["records"]), ", ".join(rr or []),
                                                                 "SAME" if rr == q["records"] else "DIFFERENT"))
    if rr != q["records"]:
        problems.append("%s: records" % sid)
    ab, aok = afr_batches(q["records"], r["batch"])
    out.append("  Audit Findings Register rows' 'Raised with Rama' batch: %s -> %s" % (
        "; ".join(ab), "SAME BATCH for every record with a row" if aok else "CHECK"))
    if not aok:
        problems.append("%s: AFR batch" % sid)
    # status
    out.append("  status cell (line %d): %s" % (r["status_line"], r["status"]))
    if r["status"].startswith("NOT AS EXPECTED"):
        problems.append("%s: status" % sid)
    # summary row
    if r["summary"]:
        sl, sc = r["summary"]
        sok = (sid in sc[1] or ("question %s" % q["qid"]) in sc[1]) and ("batch " + r["batch"]) in sc[1] and \
            "Rama answered OPEN" in sc[3] and r["batch"] in sc[2]
        out.append("  summary row line %d: %s | %s | %s -> %s" % (sl, short(sc[1], 70), short(sc[2], 45),
                                                                 short(sc[3], 60), "CONSISTENT" if sok else
                                                                 "CHECK"))
        if not sok:
            problems.append("%s: summary row" % sid)
    else:
        out.append("  summary row: NONE")
        problems.append("%s: no summary row" % sid)
    # provenance: sheet, batch, answer
    key = sheet_key(r["batch"])
    blocks = sheet_block(key, sid)
    if len(blocks) == 1:
        bl, btxt, brec = blocks[0]
        sq = unq(btxt)
        sseg = [lib.norm(sq)] if sq is not None else []
        if len(segs) == 2:
            li_ln, li = sheet_leadin(key, sid)
            sseg = [lib.norm(unq(li) or "")] + sseg
        sres = "EQUAL" if sseg == aud else "DIFFERENT"
        out.append("  sheet %s line %d (provenance): wording against the AUDIT: %s; %s" % (
            SHEETS[key].split("/")[-1][:34], bl, sres, short(brec, 70)))
        if sres != "EQUAL":
            problems.append("%s: sheet wording" % sid)
            for k in range(max(len(sseg), len(aud))):
                a = aud[k] if k < len(aud) else ""
                b = sseg[k] if k < len(sseg) else ""
                if a != b:
                    out.append("    segment %d: %s" % (k + 1, first_diff(a, b)))
    else:
        out.append("  sheet %s: question block found %d times" % (key, len(blocks)))
        problems.append("%s: sheet block count %d" % (sid, len(blocks)))
    if key.startswith("AU"):
        sa = section_a_batches(key, sid)
        out.append("  part sheet section A names it in: %s" % (", ".join(sa) if sa else "no batch section"))
    hits = find_answer(r["batch"], sid)
    out.append("  Rama's answer (provenance): %s" % ("; ".join(hits) if hits else "NOT FOUND"))
    if not hits:
        problems.append("%s: answer" % sid)
    qa = check_quotes_in_answers(r["batch"], r["res2"])
    nf = [x for x, fnd in qa if not fnd]
    out.append("  register Resolution (2) (line %d): %d quoted string(s), %d found in Rama's file (%s)%s" % (
        r["res_line"], len(qa), len(qa) - len(nf), ", ".join(sorted(set(f for _, f in qa if f))) or "-",
        "" if not nf else "; NOT FOUND: " + " | ".join(short(x, 60) for x in nf)))
    if nf:
        problems.append("%s: resolution quote" % sid)
    table.append((sid, q["part"], q["qid"], q["line"], r["batch"], r["eid"],
                  "OPEN" if hits and r["status"].find("Rama answered OPEN") >= 0 else "CHECK", wres))
out.append("")

# B00
out.append("SECTION 3. B00: THE FIVE SUB-QUESTIONS OF THE STUDY'S THREE ITEMS (STUDY 19.1; AUDIT 12.1)")
out.append("AUDIT 12.1 quotation (lines %d-%d, '>' removed) against STUDY 19.1 (lines %d-%d, after the heading): %s" % (
    s121, e121, s191, e191, "EQUAL" if audit121 == study191_body else "DIFFERENT: " + first_diff(study191_body,
                                                                                                 audit121)))
b00 = [r for r in reg.values() if r["kind"] == "routing"]
for r in sorted(b00, key=lambda x: x["eid"]):
    segs = [lib.norm(x) for x in (r["segs"] or [])]
    res = []
    for sg in segs:
        res.append("%s/%s/%s" % ("STUDY" if sg in study191 else "not-in-STUDY",
                                 "AUDIT" if sg in audit121 else "not-in-AUDIT",
                                 "sheet" if sg in lib.norm(sheet_txt["B00"]) else "not-in-sheet"))
    hits = find_answer("B00", r["sid"])
    qa = check_quotes_in_answers("B00", r["res2"])
    nf = [x for x, fnd in qa if not fnd]
    allin = all(x == "STUDY/AUDIT/sheet" for x in res) and bool(segs)
    out.append("%s (line %d) item %s %s: %d quoted segment(s), each found in: %s -> %s" % (
        r["eid"], r["line"], r["item"], r["sid"], len(segs), "; ".join(res), "FOUND VERBATIM" if allin else "CHECK"))
    out.append("  status (line %d): %s; raised %s, batch %s; Rama's answer (provenance): %s" % (
        r["status_line"], r["status"], r["raised"], r["raised_batch"], "; ".join(hits) if hits else "NOT FOUND"))
    out.append("  register Resolution (2): %d quoted string(s), %d found in Rama's file%s" % (
        len(qa), len(qa) - len(nf), "" if not nf else "; NOT FOUND: " + " | ".join(short(x, 60) for x in nf)))
    sl, sok = summary_ok(r, r["sid"])
    if r["summary"]:
        sc = r["summary"][1]
        out.append("  summary row line %d: %s | %s | %s -> %s" % (sl, short(sc[1], 70), short(sc[2], 45),
                                                                 short(sc[3], 70), "CONSISTENT" if sok else "CHECK"))
    if not allin or not hits or nf or not sok:
        problems.append("%s: B00 check" % r["eid"])
    table.append((r["sid"], "STUDY", "19.1", s191, "B00", r["eid"], "OPEN" if hits else "CHECK",
                  "FOUND VERBATIM" if allin else "CHECK"))
out.append("")

# readings
out.append("SECTION 4. THE FIVE CONTESTED KNOWN DEFECT READINGS (entries in A11-01 to A11-61; not AUDIT draft "
           "questions)")
for r in sorted([x for x in reg.values() if x["kind"] == "reading"], key=lambda x: x["eid"]):
    hits = find_answer(r["batch"], r["sid"])
    qa = check_quotes_in_answers(r["batch"], r["res2"])
    nf = [x for x, fnd in qa if not fnd]
    out.append("%s (line %d) %s of record %s, batch %s (title %s); records in Impact: %s" % (
        r["eid"], r["line"], r["sid"], r["rec"], r["batch"], r["batch_title"], ", ".join(r["imp_records"] or [])))
    out.append("  status (line %d): %s; Rama's answer (provenance): %s; Resolution (2) quotes %d, found %d%s" % (
        r["status_line"], r["status"], "; ".join(hits) if hits else "NOT FOUND", len(qa), len(qa) - len(nf),
        "" if not nf else "; NOT FOUND: " + " | ".join(short(x, 60) for x in nf)))
    ab, aok = afr_batches([r["rec"]], r["batch"])
    sl, sok = summary_ok(r, r["sid"])
    out.append("  Audit Findings Register row's batch: %s -> %s; summary row line %s -> %s" % (
        "; ".join(ab), "SAME" if aok else "CHECK", sl, "CONSISTENT" if sok else "CHECK"))
    if not hits or nf or not aok or not sok:
        problems.append("%s: reading check" % r["eid"])
    table.append((r["sid"] + " (" + r["rec"] + ")", "reading", "-", 0, r["batch"], r["eid"],
                  "OPEN" if hits else "CHECK", "n/a (a reading)"))
out.append("")

# unparsed and unmapped
batch_same = sorted(eid for eid, r in reg.items() if r["batch"] and r["batch_title"] == r["batch"] ==
                    r["raised_batch"])
batch_diff = sorted(set(reg) - set(batch_same))
for eid in batch_diff:
    problems.append("%s: batch title %s, cell %s, raised %s" % (eid, reg[eid]["batch_title"], reg[eid]["batch"],
                                                               reg[eid]["raised_batch"]))
unparsed = [eid for eid, r in reg.items() if r["kind"] == "UNPARSED"]
mapped = set()
for q in questions:
    mapped.update(by_sid.get(q["sid"], []))
extra_q = sorted(eid for eid, r in reg.items() if r["kind"] in ("intent", "confirmation", "recall") and
                 eid not in mapped)
out.append("SECTION 5. THE QUESTION TABLE (question ID | part | AUDIT line | batch | entry | answer | wording)")
for t in table:
    out.append("%s | %s %s | %s | %s | %s | %s | %s" % (t[0], t[1], t[2], t[3], t[4], t[5], t[6], t[7]))
out.append("")
kinds = {}
for r in reg.values():
    kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
statuses = {}
for r in reg.values():
    k = re.sub(r" \d\d-[A-Z][a-z]{2}-\d{4}$", "", r["status"])
    statuses[k] = statuses.get(k, 0) + 1
out.append("SECTION 6. COUNTS")
out.append("register entries A11-01 to A11-61 read: %d; by kind: %s" % (len(reg), ", ".join(
    "%s %d" % (k, kinds[k]) for k in sorted(kinds))))
out.append("status forms: " + "; ".join("%s: %d" % (k, statuses[k]) for k in sorted(statuses)))
out.append("AUDIT draft questions: %d; mapped one to one to an entry: %d; wording EQUAL %d, DIFFERENT %d" % (
    len(questions), sum(1 for q in questions if len(by_sid.get(q["sid"], [])) == 1), n_equal, n_diff))
out.append("question entries not mapped to an AUDIT question: %s; unparsed entries: %s" % (extra_q or "none",
                                                                                          unparsed or "none"))
out.append("batch: entry title = question cell = 'Raised with Rama' cell: %d of %d%s" % (
    len(batch_same), len(reg), "" if not batch_diff else "; differ: " + ", ".join(batch_diff)))
out.append("rows in the question table: %d (51 questions + 5 B00 items + 5 readings expected = 61)" % len(table))
out.append("answers OPEN in the table: %d" % sum(1 for t in table if t[6] == "OPEN"))
out.append("provenance files read (SHA-256, first 8): " + "; ".join("%s %s" % (k.split("/")[-1], v)
                                                                   for k, v in sorted(_used.items())))
out.append("items to look at: %d" % len(problems))
for p in problems:
    out.append("  " + p)
lib.write_raw("V04_questions.txt", out)
print("questions %d, entries %d, equal %d, different %d, table %d, problems %d" % (
    len(questions), len(reg), n_equal, n_diff, len(table), len(problems)))
