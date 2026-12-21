#!/usr/bin/env python3
"""v99_selfcheck.py - the checking helper's self-check of its own report (checker brief, section 3, item 10).

Run: python3 -I -B /home/user/a11_step10_fieldwork/check/work/v99_selfcheck.py
Output: check/raw/V99_selfcheck.txt

A. Quotations in the report (text in double quotation marks; text in single marks): each found word for word
   (whitespace joined) in a file that the same item of the report names, at a line that the item cites (3 lines
   either side; the record is named by default in part A, parts D and F and section 8, the AUDIT also in part D), or
   failing that anywhere in a file the item names; or listed in MANUAL_Q with its place, which this script then tests
   (the text must stand in every range listed), or marked there as my own notation or term.
B. IDs named in the report: each found in the files of its family.
C. Counts: (1) listed claims, each matched in my raw file; (2) every other number of the report that is not a line,
   section, date, time, ID or the like: present in the raw files of its section, or settled in MANUAL_N.
D. Commit IDs and SHA-256 values in my own files: tokens of a length other than 8, 40 or 64, each with its source.
E. SHA-256 and line counts of my files.
Read only: draft/, inputs/, briefs/, tools/backup_wip_step10.sh (as text), my own files; REPO and DWIP by read-only git
(rev-parse, show).
"""
import bisect
import glob
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

F = lib.ROOT
REPORT = os.path.join(lib.CHECK, "A11_STEP10_CHECK_2026-12-21.txt")
OUT = []


def say(s=""):
    OUT.append(lib.safe(s))


def rd(path):
    with open(path, "rb") as f:
        return f.read().decode("utf-8")


def sha_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# ---- texts -----------------------------------------------------------------------------------------------------
class Idx:
    def __init__(self, text):
        self.lines = text.split("\n")
        parts, starts, pos = [], [], 0
        for ln in self.lines:
            s = " ".join(ln.split())
            starts.append(pos)
            parts.append(s)
            pos += len(s) + 1
        self.text = " ".join(parts)
        self.starts = starts

    def line_of(self, off):
        return bisect.bisect_right(self.starts, off)

    def find(self, q, limit=20000):
        parts = [p for p in re.split(r"\s*(?:\.\.\.|\u2026)\s*", q) if p]
        res = []
        if not parts:
            return res
        t = self.text
        start = 0
        while len(res) < limit:
            i = t.find(parts[0], start)
            if i < 0:
                break
            end = i + len(parts[0])
            ok = True
            for p in parts[1:]:
                j = t.find(p, end, end + 3000)
                if j < 0:
                    ok = False
                    break
                end = j + len(p)
            if ok:
                res.append((self.line_of(i), self.line_of(max(i, end - 1))))
            start = i + 1
        return res


TX = {}
PIN_NOTES = []


def tsv_pins(path, sha_col, path_col):
    m = {}
    for line in rd(path).split("\n"):
        if not line or line.startswith("#"):
            continue
        c = line.split("\t")
        m[c[path_col]] = c[sha_col]
    return m


DOUT = tsv_pins(os.path.join(F, "inputs", "checker", "DRAFTER_OUTPUT_PINS.tsv"), 1, 3)
PROV = tsv_pins(os.path.join(F, "inputs", "PROVENANCE_PINS.tsv"), 1, 0)
START_SHA = {
    "briefs/BRIEF_STEP10_COMMON.md": "0330b369ba0ca54c54fb2d98bdc92e81dac780fb8d7bea0de67e67bca2c55cdc",
    "briefs/BRIEF_STEP10_CHECKER.md": "61eea79e6fe7427d8d1f1c5b0c2d12f83fedeb280886feecf8d72903cbb2c167",
    "briefs/BRIEF_STEP10_DRAFTER.md": "5d9a4570f14a2f0ca7af087a1e6fa1dbd7daebbe4feb70cdc02d7eff5862b5f4",
    "inputs/checker/DRAFTER_HANDBACK_2026-12-21.txt": "2ecdc4c236b544820be56db0aba4b2170bed9a054fc0d15febc735838e3ce94b",
    "tools/backup_wip_step10.sh": "bed2bcf48167834e9288b6adc92ebbe4cf5858abe07a1e624e59b5ca64a40d21",
}


def add_file(key, rel, expect=None):
    p = os.path.join(F, rel)
    if expect is not None:
        got = sha_file(p)
        PIN_NOTES.append("%s %s" % ("PASS" if got == expect else "FAIL", rel))
        if got != expect:
            raise RuntimeError("pin mismatch: " + rel)
    TX[key] = Idx(rd(p))


TX["record"] = Idx(lib.record_bytes().decode("utf-8"))
PIN_NOTES.append("PASS draft/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md (lib.record_bytes)")
for k in sorted(lib.name_map()):
    TX[k] = Idx(lib.load(k))
PIN_NOTES.append("PASS the 33 committed files (lib.load: SHA-256 against inputs/COMMITTED_PINS.tsv)")
add_file("plan", "inputs/provenance/step10/plan/A11_STEP10_PLAN_REV1_FOR_CHATGPT_REVIEW_2026-12-20.txt",
         PROV["provenance/step10/plan/A11_STEP10_PLAN_REV1_FOR_CHATGPT_REVIEW_2026-12-20.txt"])
add_file("step9res", "inputs/provenance/step9/resolution/A11_STEP9_RESOLUTION_REV1_2026-12-20.txt",
         PROV["provenance/step9/resolution/A11_STEP9_RESOLUTION_REV1_2026-12-20.txt"])
add_file("notes", "inputs/provenance/step9/commit2/A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES_2026-12-20.txt",
         PROV["provenance/step9/commit2/A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES_2026-12-20.txt"])
add_file("common", "briefs/BRIEF_STEP10_COMMON.md", START_SHA["briefs/BRIEF_STEP10_COMMON.md"])
add_file("checker", "briefs/BRIEF_STEP10_CHECKER.md", START_SHA["briefs/BRIEF_STEP10_CHECKER.md"])
add_file("drafter", "briefs/BRIEF_STEP10_DRAFTER.md", START_SHA["briefs/BRIEF_STEP10_DRAFTER.md"])
add_file("handback", "inputs/checker/DRAFTER_HANDBACK_2026-12-21.txt",
         START_SHA["inputs/checker/DRAFTER_HANDBACK_2026-12-21.txt"])
add_file("backup", "tools/backup_wip_step10.sh", START_SHA["tools/backup_wip_step10.sh"])
add_file("dSTART", "draft/START_LOG.md", DOUT["draft/START_LOG.md"])
add_file("dSELF", "draft/DRAFTER_SELF_CHECK_2026-12-20.txt", DOUT["draft/DRAFTER_SELF_CHECK_2026-12-20.txt"])
add_file("PLOG", "PROGRESS_LOG.md")
for p in sorted(glob.glob(os.path.join(lib.DRAFT, "raw", "*.txt")) + glob.glob(os.path.join(lib.DRAFT, "work", "*.py"))):
    rel = os.path.relpath(p, F)
    add_file("d:" + rel[len("draft/"):], rel, DOUT[rel])
add_file("repro:raw/L99_selfcheck.txt", "check/repro/raw/L99_selfcheck.txt")
for p in sorted(glob.glob(os.path.join(lib.RAW, "V*.txt"))):
    if os.path.basename(p) != "V99_selfcheck.txt":
        TX["my:" + os.path.basename(p)] = Idx(rd(p))
DWIP_PRE = lib.git("rev-parse", "8197a79a", repo=lib.DWIP).decode().strip()
TX["dwip:8197a79a:record"] = Idx(lib.git(
    "show", DWIP_PRE + ":WIP_A11_FIELDWORK/STEP10/draft/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md",
    repo=lib.DWIP).decode("utf-8"))

# ---- the report's items ----------------------------------------------------------------------------------------
REP = rd(REPORT).split("\n")
HEAD_RX = re.compile(r"^(?:\d+\. [A-Z]|R\d\d\. |S10-X\d\d )")
SECT_RX = re.compile(r"^(?:(\d+)\. ([A-Z][A-Z ,'()0-9\-]+)|(R\d\d)\. )")
ITEMS = []
cur = None
section = "title"
for n, ln in enumerate(REP, 1):
    st = ln.strip()
    m = SECT_RX.match(ln)
    if m:
        section = m.group(3) if m.group(3) else "S%s" % m.group(1)
    if not st:
        if cur:
            ITEMS.append(cur)
        cur = None
        continue
    if cur is None or st.startswith("- ") or HEAD_RX.match(ln):
        if cur:
            ITEMS.append(cur)
        cur = [n, n, st, section]
    else:
        cur[1] = n
        cur[2] += " " + st
if cur:
    ITEMS.append(cur)


def cited(text):
    out = []
    for m in re.finditer(r"\b[Ll]ines?\s+(\d+(?:\s*(?:,|and|to)\s*\d+)*)", text):
        toks = re.findall(r"\d+|to", m.group(1))
        i = 0
        while i < len(toks):
            if toks[i] == "to":
                i += 1
            elif i + 2 < len(toks) and toks[i + 1] == "to":
                out.append((int(toks[i]), int(toks[i + 2])))
                i += 3
            else:
                out.append((int(toks[i]), int(toks[i])))
                i += 1
    return out


SQ_RX = re.compile(r"(?<![A-Za-z0-9])'([^']{2,400}?)'(?![A-Za-z0-9])")


def quotes(text):
    idx = [i for i, ch in enumerate(text) if ch == '"']
    dq = None
    if len(idx) % 2 == 0:
        dq = [text[idx[k] + 1:idx[k + 1]] for k in range(0, len(idx), 2)]
    sq = [m.group(1) for m in SQ_RX.finditer(text)]
    return dq, sq


# Settled by reading, and the listed claims: my own module work/v99_data.py (written with the Write tool)
try:
    import v99_data as DATA  # noqa: E402
except ImportError:
    DATA = None
MANUAL_Q = getattr(DATA, "MANUAL_Q", {})   # normalised quotation -> place or reason (each read in the file named)
CLAIMS = getattr(DATA, "CLAIMS", [])       # (report place, raw file, pattern)
MANUAL_N = getattr(DATA, "MANUAL_N", {})   # (first report line of the item, number) -> source

say("V99 SELF-CHECK OF THE CHECKING HELPER'S REPORT (step10-checker, own script)")
say("report: check/A11_STEP10_CHECK_2026-12-21.txt, %d lines, SHA-256 %s (at this run)" % (len(REP) - 1, sha_file(REPORT)))
say("inputs read, SHA-256 checked where a pin exists:")
for s in PIN_NOTES:
    say("  " + s)
say("DWIP save before the self-check: %s (record read with git show)" % DWIP_PRE)
say()
say("A. QUOTATIONS IN THE REPORT (report lines | kind | verdict | where found | quotation, first 100 characters)")
qa = {"AT A PLACE CITED": 0, "IN A FILE NAMED (no line cited for it)": 0, "AT THE PLACE LISTED": 0,
      "MY OWN NOTATION OR TERM": 0, "TOO SHORT TO TEST": 0, "OPEN": 0}
open_q = []
unpaired = []
unnamed = []
EVID_WORDS = {"HANDOFF_RECEIPT": "P1", "PROTECTION_FAILURE": "P2", "SMART_TARGET": "P3", "STRUCTURE_EXITS": "P4",
              "CNC_GTT": "P5", "SLIPPAGE": "P6", "LIFECYCLE": "P7"}


def key_names(k):
    """the words by which my report names the file held under key k"""
    m = {"record": r"\brecord\b", "AUDIT": r"\bAUDIT\b", "OIR": r"\bOIR\b|Open Issues Register",
         "PLOG": r"PROGRESS_LOG", "plan": r"\bplan\b", "TCR": r"\bTCR\b|Topic Completion Register",
         "handback": r"hand-back", "dSTART": r"START_LOG", "AFR": r"\bAFR\b|Audit Findings Register",
         "dSELF": r"self-check", "STUDY": r"\bSTUDY\b", "drafter": r"drafter brief", "common": r"common brief",
         "checker": r"checker brief", "backup": r"backup script", "DR": r"\bDR\b|Decision Register",
         "ISRC": r"intent-sources", "SI": r"Source Inventory", "INDEX": r"Investigation Index",
         "notes": r"step-10 notes", "step9res": r"step-9 resolution"}
    if k in m:
        return m[k]
    if k.startswith("dwip:"):
        return r"8197a79a|DWIP"
    if k.startswith(("d:", "repro:", "my:")):
        base = os.path.basename(k.split(":", 1)[1])
        return re.escape(base.split("_")[0]) + r"\b|" + re.escape(base)
    if re.match(r"^A\d\d$", k):
        return r"\b" + k + r"\b"
    if re.match(r"^D0\d$", k):
        return r"\bDocuments? 0?" + k[2] + r"\b|\b" + k + r"\b"
    for w, p in EVID_WORDS.items():
        if w in k:
            return r"\b" + p + r"\b|\b" + p + r"-[SM]\d|evidence file"
    if "PRIOR_TOPIC_HANDOFFS" in k:
        return r"prior-topic|handoffs file|PRIOR_TOPIC|evidence file"
    if "SOURCE_FILE_INVENTORY" in k:
        return r"source file inventory|SOURCE_FILE_INVENTORY|evidence file"
    return re.escape(k)


for first, last, text, sect in ITEMS:
    dq, sq = quotes(text)
    if dq is None:
        unpaired.append((first, last))
        dq = []
    cites = cited(text)
    for kind, qs in (("double", dq), ("single", sq)):
        for q in qs:
            qn = " ".join(q.split())
            if not qn:
                continue
            core = re.sub(r"\s*(?:\.\.\.|\u2026)\s*", "", qn)
            if qn in MANUAL_Q:
                place, checks = MANUAL_Q[qn]
                if not checks:
                    verdict, where = "MY OWN NOTATION OR TERM", place
                else:
                    bad = []
                    for key, lo, hi in checks:
                        got = TX[key].find(qn) if key in TX else []
                        if not any(a <= hi and b >= lo for a, b in got):
                            bad.append("%s %d-%d" % (key, lo, hi))
                    if bad:
                        verdict, where = "OPEN", "not at the place listed: " + "; ".join(bad)
                        open_q.append((first, qn))
                    else:
                        verdict, where = "AT THE PLACE LISTED", place
            elif len(re.sub(r"[^A-Za-z0-9]", "", core)) < 3:
                verdict, where = "TOO SHORT TO TEST", "-"
            else:
                found = []
                for key, ix in TX.items():
                    for a, b in ix.find(qn):
                        found.append((key, a, b))
                named = set(k for k in TX if re.search(key_names(k), text))
                if re.match(r"^R\d\d$", sect) or sect in ("S5", "S7", "S8"):
                    named.add("record")   # the record is the subject of part A, parts D and F and section 8
                if sect == "S5":
                    named.add("AUDIT")    # part D: a line with no file named is a record or an AUDIT line
                hit_any = [(k, a, b) for (k, a, b) in found
                           if any(lo - 3 <= a <= hi + 3 or lo - 3 <= b <= hi + 3 for lo, hi in cites)]
                hit = [(k, a, b) for (k, a, b) in hit_any if k in named]
                in_named = [(k, a, b) for (k, a, b) in found if k in named]
                if hit:
                    verdict = "AT A PLACE CITED"
                    where = "; ".join("%s %d" % (k, a) if a == b else "%s %d-%d" % (k, a, b) for k, a, b in hit[:4])
                elif in_named:
                    verdict = "IN A FILE NAMED (no line cited for it)"
                    where = "; ".join("%s %d" % (k, a) if a == b else "%s %d-%d" % (k, a, b)
                                      for k, a, b in in_named[:4])
                    if hit_any:
                        unnamed.append((first, last, where, qn))
                else:
                    verdict = "OPEN"
                    keys = {}
                    for k, a, b in found:
                        keys.setdefault(k, []).append(a)
                    low = re.compile(r"^(?:A0\d|A10|D0\d|INDEX|SI)$")
                    order = sorted(keys, key=lambda k: (1 if low.match(k) else 0, 1 if k.startswith("my:") else 0))
                    where = "; ".join("%s %s" % (k, ",".join(str(x) for x in keys[k][:5])) for k in order[:8]) \
                        or "NOT FOUND"
                    open_q.append((first, qn))
            qa[verdict] += 1
            say("A\t%d-%d\t%s\t%s\t%s\t%s" % (first, last, kind, verdict, where, qn[:100]))
say("A quotations: %d; %s" % (sum(qa.values()), "; ".join("%s %d" % kv for kv in qa.items())))
say("A items with an odd number of double quotation marks: %d %s" % (len(unpaired), unpaired))
say("A in a file named, and also at a line cited in a file not named (a line number shared by chance): %d" % len(
    unnamed))
for u in unnamed:
    say("A-chance\t%d-%d\t%s\t%s" % (u[0], u[1], u[2], u[3][:100]))
say()

# ---- B. IDs ----------------------------------------------------------------------------------------------------
COMMITTED = [k for k in TX if k in lib.name_map()]
EVID = [k for k in COMMITTED if k.endswith("_2026-12-12.md") and k not in ("A11_STUDY_2026-12-12.md",)]
FAM = [
    ("record ID", r"\b(?:FP|RQ|SB|XF|GT|SH|LC)-\d\d\b", ["AUDIT"]),
    ("OIR entry", r"\bA\d\d-\d\d\b", ["OIR"]),
    ("STUDY UNKNOWN item", r"\bA11-U-\d\d\b", ["STUDY"]),
    ("AUDIT 2.2 to 2.5 key", r"\b(?:A|B)-\d{3}\b|\bC-b\d\b|\bD-U-\d\d\b", ["AUDIT"]),
    ("C-number", r"\bC-\d{1,2}\b", ["AUDIT", "OIR", "TCR", "DR"]),
    ("decision", r"\bD-\d\d\b", ["DR"]),
    ("step-9 item", r"\bS9-[PX]\d\d\b", ["record", "step9res"]),
    ("STUDY statement", r"\bP\d-[SM]\d{2,3}\b", EVID + ["STUDY"]),
    ("IC row", r"\bIC-\d{3}\b", ["ISRC", "AUDIT"]),
    ("RS row", r"\bRS-\d\d\b", COMMITTED),
    ("CC number", r"\bCC-\d{3}\b", ["AUDIT"]),
    ("records observation", r"\bO-\d\d\b", ["AUDIT"]),
    ("batch or group", r"\bB\d\d(?:-TG\d+)?\b", ["AFR"]),
    ("candidate cell", r"\bN[1-5]\b", ["record", "plan", "notes"]),
    ("point", r"\bP-\d\d\b", ["record"]),
    ("H34", r"\bH34\b", ["AUDIT", "STUDY"]),
    ("U-item", r"(?<![-A-Za-z])U-\d\d\b", ["STUDY", "AUDIT"]),
    ("drafter deviation", r"\bD[1-5]\b", ["dSTART"]),
    ("treatment", r"\bT[1-3]\b", ["AFR"]),
    ("check", r"\bR(?:10|[1-9])\b", ["plan"]),
]
say("B. IDs NAMED IN THE REPORT (family | distinct | found | not found)")
report_text = "\n".join(REP)
for name, rx, keys in FAM:
    ids = sorted(set(re.findall(rx, report_text)))
    miss = []
    for i in ids:
        pat = re.compile(r"(?<![A-Za-z0-9])" + re.escape(i) + r"(?![0-9])")
        if not any(pat.search(TX[k].text) for k in keys):
            miss.append(i)
    say("B\t%s\t%d\t%d\tnot found: %s" % (name, len(ids), len(ids) - len(miss), miss))
own_e = sorted(set(re.findall(r"\bE[1-9]\b", report_text)))
start_log = rd(os.path.join(lib.CHECK, "START_LOG.md"))
say("B\tmy START_LOG events (E-numbers)\t%d\t%d\tnot found: %s" % (
    len(own_e), sum(1 for e in own_e if re.search(r"^- %s," % e, start_log, re.M)),
    [e for e in own_e if not re.search(r"^- %s," % e, start_log, re.M)]))
xs = sorted(set(re.findall(r"\bS10-X\d\d\b", report_text)))
heads = set(re.findall(r"^(S10-X\d\d) \u2014 ", report_text, re.M))
say("B\tmy differences (S10-X)\t%d\t%d\tnot defined in section 8: %s; defined but not named elsewhere: %s" % (
    len(xs), len([x for x in xs if x in heads]), [x for x in xs if x not in heads],
    [x for x in sorted(heads) if len(re.findall(re.escape(x), report_text)) < 2]))
# hexadecimal tokens of 8 or 40 characters
known = {}
for k in ("inputs/COMMITTED_PINS.tsv", "inputs/PROVENANCE_PINS.tsv", "inputs/checker/DRAFTER_OUTPUT_PINS.tsv"):
    for line in rd(os.path.join(F, k)).split("\n"):
        for h in re.findall(r"\b[0-9a-f]{64}\b", line):
            known.setdefault(h, k)
for rel, h in START_SHA.items():
    known.setdefault(h, "START_LOG.md (" + rel + ")")
for p in sorted(glob.glob(os.path.join(lib.CHECK, "work", "*.py")) + glob.glob(os.path.join(lib.RAW, "*.txt"))):
    if os.path.basename(p) != "V99_selfcheck.txt":
        known.setdefault(sha_file(p), "my file " + os.path.relpath(p, lib.CHECK))
myraw_tokens = set()
for k, ix in TX.items():
    if k.startswith("my:") or k == "handback":
        myraw_tokens.update(re.findall(r"\b[0-9a-f]{8,64}\b", ix.text))
backups = set(re.findall(r"SAVED AND VERIFIED: wip/a11-fieldwork @ ([0-9a-f]{40})", TX["PLOG"].text))
hexes = sorted(set(t for t in re.findall(r"(?<![0-9A-Za-z])[0-9a-f]{8}(?:[0-9a-f]{32}(?:[0-9a-f]{24})?)?(?![0-9A-Za-z])",
                                         report_text) if re.search(r"[a-f]", t) and re.search(r"\d", t)))
res_h = {"SHA-256 of a pinned or listed file": 0, "commit in REPO": 0, "commit in DWIP": 0,
         "my backup (backup script's output)": 0, "in my raw files or the hand-back": 0, "NOT FOUND": 0}
nf = []
for t in hexes:
    if any(h.startswith(t) for h in known):
        res_h["SHA-256 of a pinned or listed file"] += 1
        continue
    hit = None
    for repo, lab in ((lib.REPO, "commit in REPO"), (lib.DWIP, "commit in DWIP")):
        try:
            full = lib.git("rev-parse", "--verify", "--quiet", t + "^{commit}", repo=repo).decode().strip()
            if full.startswith(t):
                hit = lab
                break
        except RuntimeError:
            pass
    if hit:
        res_h[hit] += 1
    elif any(b.startswith(t) for b in backups):
        res_h["my backup (backup script's output)"] += 1
    elif any(m.startswith(t) for m in myraw_tokens):
        res_h["in my raw files or the hand-back"] += 1
    else:
        res_h["NOT FOUND"] += 1
        nf.append(t)
say("B\thexadecimal tokens of 8, 40 or 64 characters\t%d\t%s\tnot found: %s" % (
    len(hexes), "; ".join("%s %d" % kv for kv in res_h.items()), nf))
say()

# ---- C. counts -------------------------------------------------------------------------------------------------
RAWT = {os.path.basename(p): rd(p) for p in glob.glob(os.path.join(lib.RAW, "*.txt"))
        if os.path.basename(p) != "V99_selfcheck.txt"}
say("C1. LISTED CLAIMS (report place | raw file | pattern | result)")
c_ok = 0
for place, raw, pat in CLAIMS:
    ok = re.search(pat, RAWT[raw], re.M) is not None
    c_ok += ok
    say("C1\t%s\t%s\t%s\t%s" % (place, raw, pat[:110], "MATCHES" if ok else "NO MATCH"))
say("C1 claims: %d; matched: %d; not matched: %d" % (len(CLAIMS), c_ok, len(CLAIMS) - c_ok))
say()
SECT_RAW = {
    "R01": ["V01_records.txt"], "R02": ["V02_entries.txt"],
    "R03": ["V03_counts.txt", "V03_inventory.txt", "V03_scan.txt"], "R04": ["V04_citations.txt"],
    "R05": ["V05_parts.txt"], "R06": ["V06_labels.txt"], "R07": ["V07_fields.txt"], "R08": ["V08_carry.txt"],
    "R09": ["V09_security.txt"], "R10": ["V10_repro.txt"],
    "S3": ["V80_repro_changes.txt", "V80_repro_compare.txt", "V80_repro_runs.txt"], "S4": ["V81_branch.txt"],
    "S5": ["V82_open.txt"], "S7": ["V84_deviations.txt"],
}
ALLRAW = sorted(RAWT)
STRIP = [
    r"\blines?\s+\d+(?:\s*(?:,|and|to)\s*\d+)*",
    r"\b\d{2}-[A-Z][a-z]{2}-\d{4}\b", r"\b\d{4}-\d{2}-\d{2}\b", r"\b\d{1,2}:\d{2}(?::\d{2})?\b",
    r"(?<![0-9A-Za-z])[0-9a-f]{7,64}(?![0-9A-Za-z])",
    r"[\w./\-]+\.(?:py|txt|md|tsv|sh)\b", r"\b[A-Za-z0-9_]*_[A-Za-z0-9_]+\b",
    r"\b(?:sections?|items?|steps?|Documents?|Revision|parts?|row|rows of|subsections?|cells?)\s+\d+(?:\.\d+)*"
    r"(?:\s*(?:,|and|to)\s*\d+(?:\.\d+)*)*",
    r"\b\d+(?:\.\d+)+(?:'s)?\b",
    r"\b(?:FP|RQ|SB|XF|GT|SH|LC|IC|RS|CC|O|C|D|A|B|P|U|N|Q|T|E|R|S9|S10|AU|L|M|H|IS|D-U|A11-U|C-b)[\-]?[A-Z]?\d+\b",
    r"\bA\d\d-\d\d\b", r"\bP\d-[SM]\d+\b", r"\b[A-Z]\d+\b", r"\(\d\)", r"\b\d+(?:st|nd|rd|th)\b",
    r"\bS10-X\d\d\b", r"\bD-\d\d\b", r"\bL1-\d+\b", r"\bH\d\d\b",
]
say("C2. OTHER NUMBERS OF THE REPORT (report lines | section | number | where present)")
n_tot = n_sect = n_any = n_man = 0
open_n = []
for first, last, text, sect in ITEMS:
    if sect in ("title", "S10"):
        continue
    t = text
    for rx in STRIP:
        t = re.sub(rx, " ", t)
    for m in re.finditer(r"(?<![\w.\-])(\d+)(?![\w\-]|\.\d|:\d)", t):
        num = m.group(1)
        n_tot += 1
        rx = re.compile(r"(?<![0-9])" + num + r"(?![0-9])")
        files = SECT_RAW.get(sect, [])
        where = None
        if any(rx.search(RAWT[f]) for f in files):
            n_sect += 1
            where = "section's raw file"
        elif any(rx.search(RAWT[f]) for f in ALLRAW):
            n_any += 1
            where = "another raw file of mine: " + ",".join(f for f in ALLRAW if rx.search(RAWT[f]))[:80]
        elif (first, num) in MANUAL_N:
            n_man += 1
            where = "BY READING: " + MANUAL_N[(first, num)]
        else:
            where = "OPEN"
            open_n.append((first, num))
        if where == "OPEN" or where.startswith("BY READING") or where.startswith("another"):
            say("C2\t%d-%d\t%s\t%s\t%s" % (first, last, sect, num, where))
say("C2 numbers: %d; in the section's raw files: %d; in another raw file of mine: %d; by reading: %d; open: %d" % (
    n_tot, n_sect, n_any, n_man, len(open_n)))
say()

# ---- C3 to C5: counts that rest on the drafting helper's files -------------------------------------------------
say("C3. THE 23 PART A ENTRIES OF S10-X07: THE LABELS THAT draft/raw/L06_study.txt LISTS FOR EACH SUBSECTION")
l06 = TX["d:raw/L06_study.txt"].lines
L06_LAB = {}
for i, ln in enumerate(l06):
    m = re.match(r"^== #+ (\d+(?:\.\d+)?)\.? ", ln)
    if m:
        for ln2 in l06[i + 1:i + 4]:
            if ln2.startswith("labels: "):
                L06_LAB[m.group(1)] = (i + 2, [x.strip() for x in ln2[len("labels: "):].split(",")])
                break
FACT_ONLY_ENTRIES = ["3.4", "4.1", "4.2", "4.3", "5.1", "5.2", "6.3", "6.4", "6.5", "7.2", "7.3", "7.4", "8.3", "9.1",
                     "9.5", "9.6", "10", "11", "12", "13"]   # record: "(FACT)" (S10-X07, side 1)
FI_ENTRIES = ["9.3", "9.4", "9.7"]                           # record: FACT and INTERPRETATION (S10-X07, side 1)
c3 = {"INTERPRETATION in any form": [], "FACT and INTERPRETATION": [], "INTERPRETATION alone": [],
      "UNKNOWN / NOT ESTABLISHED": [], "FACT only": []}
for e in FACT_ONLY_ENTRIES + FI_ENTRIES:
    ln_no, labs = L06_LAB.get(e, (0, ["MISSING"]))
    say("C3\t%s\t%s\tL06 line %d\tlabels: %s" % (e, "(FACT)" if e in FACT_ONLY_ENTRIES else "FACT and INTERPRETATION",
                                               ln_no, ", ".join(labs)))
    if e in FACT_ONLY_ENTRIES:
        if any("INTERPRETATION" in x for x in labs):
            c3["INTERPRETATION in any form"].append(e)
        if "FACT and INTERPRETATION" in labs:
            c3["FACT and INTERPRETATION"].append(e)
        if "INTERPRETATION" in labs:
            c3["INTERPRETATION alone"].append(e)
        if "UNKNOWN / NOT ESTABLISHED" in labs:
            c3["UNKNOWN / NOT ESTABLISHED"].append(e)
        if labs == ["FACT"]:
            c3["FACT only"].append(e)
say("C3 the twenty \"(FACT)\" entries: " + "; ".join("%s %d %s" % (k, len(v), v) for k, v in c3.items()))
say("C3 the three FACT and INTERPRETATION entries: " + "; ".join(
    "%s: %s" % (e, ", ".join(L06_LAB.get(e, (0, ["MISSING"]))[1])) for e in FI_ENTRIES))
say()

say("C4. PART F AND S10-X14: THE SUM OF raw/V84_deviations.txt PART G (kind | files | places)")
c4 = {}
for ln in RAWT["V84_deviations.txt"].split("\n"):
    c = ln.split("\t")
    if len(c) == 6 and c[0] == "G" and c[1].startswith("draft/"):
        k = ("raw files" if c[1].startswith("draft/raw/") else "scripts", c[2], c[3])
        c4.setdefault(k, [0, 0, []])
        c4[k][0] += 1
        c4[k][1] += int(c[4])
        if int(c[4]) >= 10:
            c4[k][2].append("%s %s" % (os.path.basename(c[1]), c[4]))
for k in sorted(c4):
    say("C4\t%s, %s of %s characters\t%d files\t%d places\tof them 10 or more: %s" % (k[0], k[1], k[2], c4[k][0],
                                                                                    c4[k][1], c4[k][2]))
doc_in = doc_out = 0
for p in sorted(glob.glob(os.path.join(lib.DRAFT, "work", "*.py"))):
    src = TX["d:work/" + os.path.basename(p)].lines
    text = "\n".join(src)
    m = re.match(r'(?:#[^\n]*\n|\s)*("""|\'\'\')', text)
    dend = -1
    if m:
        e = text.find(m.group(1), m.end())
        dend = text[:e].count("\n") + 1 if e >= 0 else -1
    for i, ln in enumerate(src, 1):
        for t in re.findall(r"(?<![0-9A-Za-z])[0-9a-f]{7}(?![0-9A-Za-z])", ln):
            if re.search(r"[a-f]", t) and re.search(r"\d", t):
                if i <= dend:
                    doc_in += 1
                else:
                    doc_out += 1
say("C4 7-character tokens in the drafting helper's scripts: inside the module docstring %d; elsewhere %d" % (
    doc_in, doc_out))
say()

say("C5. PART B AND S10-X12: draft/raw/L99_selfcheck.txt AGAINST check/repro/raw/L99_selfcheck.txt")
a5 = TX["d:raw/L99_selfcheck.txt"].lines
b5 = TX["repro:raw/L99_selfcheck.txt"].lines
diff5 = [i + 1 for i in range(max(len(a5), len(b5))) if (a5[i] if i < len(a5) else None) != (b5[i] if i < len(b5) else None)]
say("C5 lines (newline-ended): draft %d, copy %d; equal %d; differing %d %s" % (
    len(a5) - 1, len(b5) - 1, max(len(a5), len(b5)) - 1 - len(diff5), len(diff5), diff5))
for i in diff5:
    say("C5\tline %d\tdraft: %s" % (i, a5[i - 1] if i <= len(a5) else "-"))
    say("C5\tline %d\tcopy:  %s" % (i, b5[i - 1] if i <= len(b5) else "-"))
say()

# ---- D. token lengths in my own files --------------------------------------------------------------------------
say("D. COMMIT IDs AND SHA-256 VALUES IN MY OWN FILES (lengths other than 8, 40 and 64)")
drafter_text = " ".join(TX[k].text for k in TX if k in ("record", "dSTART", "dSELF", "handback")
                        or k.startswith("d:")) + " " + " ".join(TX[k].lines[i] for k in ("PLOG",)
                                                                for i in range(min(58, len(TX[k].lines))))
committed_text = " ".join(TX[k].text for k in COMMITTED)
mine = [REPORT, os.path.join(lib.CHECK, "START_LOG.md")] + \
    sorted(glob.glob(os.path.join(lib.CHECK, "work", "*.py"))) + \
    sorted(p for p in glob.glob(os.path.join(lib.RAW, "*.txt")) if os.path.basename(p) != "V99_selfcheck.txt")
tok_rx = re.compile(r"(?<![0-9A-Za-z])[0-9a-f]{7,64}(?![0-9A-Za-z])")
own_bad = []
_commit_cache = {}


def digits_commit(t):
    """an all-digit token of 7 to 39 characters that resolves as a commit in REPO"""
    if not t.isdigit() or not 7 <= len(t) <= 39:
        return False
    if t not in _commit_cache:
        try:
            full = lib.git("rev-parse", "--verify", "--quiet", t + "^{commit}").decode().strip()
            _commit_cache[t] = full.startswith(t)
        except RuntimeError:
            _commit_cache[t] = False
    return _commit_cache[t]


for p in mine + [os.path.join(F, "PROGRESS_LOG.md")]:
    lines_ = rd(p).split("\n")
    lo = 58 if p.endswith("PROGRESS_LOG.md") else 0
    cnt = {"quoted from the drafting helper's files": 0, "quoted from a committed file": 0, "MY OWN": 0}
    for i in range(lo, len(lines_)):
        for t in tok_rx.findall(lines_[i]):
            if len(t) in (8, 40, 64) or not (re.search(r"[a-f]", t) and re.search(r"\d", t)) and not digits_commit(t):
                continue
            if t in drafter_text:
                cnt["quoted from the drafting helper's files"] += 1
            elif t in committed_text:
                cnt["quoted from a committed file"] += 1
            else:
                cnt["MY OWN"] += 1
                own_bad.append((os.path.relpath(p, F), i + 1, t))
    if any(cnt.values()):
        say("D\t%s\t%s" % (os.path.relpath(p, F), "; ".join("%s %d" % kv for kv in cnt.items())))
say("D tokens of another length in my own words: %d %s" % (len(own_bad), own_bad[:20]))
say("D check/repro/ (copies of the drafting helper's files and their outputs) and check/work/cache/ (copies of committed"
    " files) are not my own words and are not counted here.")
say()

# ---- E. my files -----------------------------------------------------------------------------------------------
say("E. MY FILES (path | lines | SHA-256)")
for p in mine:
    say("E\t%s\t%d\t%s" % (os.path.relpath(p, F), rd(p).count("\n"), sha_file(p)))
say("E V99_selfcheck.txt (this file) and the final report: hashed in the hand-back.")
say()
say("SUMMARY: quotations %d (open %d); IDs and tokens not found: %d; claims not matched: %d; numbers open: %d; "
    "tokens of another length in my own words: %d" % (
        sum(qa.values()), len(open_q), len(nf), len(CLAIMS) - c_ok, len(open_n), len(own_bad)))
h = lib.write_raw("V99_selfcheck.txt", OUT)
print("V99 written: %d lines, SHA-256 %s" % (len(OUT), h))
print(OUT[-1])
