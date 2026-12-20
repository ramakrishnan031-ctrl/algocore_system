"""Shared helpers for the A11 step-9 drafting helper's scripts (read-only).

All repository content is read by `git -C REPO show 35a0516:<path>` through subprocess.
Nothing here writes outside /home/user/a11_step9_fieldwork/draft/raw/.
"""
import hashlib
import os
import re
import subprocess

REPO = "/home/user/a11_step9_ro/algocore_system"
COMMIT = "35a0516"
COMMIT_FULL = "35a0516495c0ed0992ceed86247fefc7bac04f56"
FIELD = "/home/user/a11_step9_fieldwork"
INPUTS = FIELD + "/inputs"
RAW = FIELD + "/check/repro/raw"

A11DIR = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
          "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/")
AUDIT = A11DIR + "A11_AUDIT_2026-12-16.md"
STUDY = A11DIR + "A11_STUDY_2026-12-12.md"
INTENT = A11DIR + "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"
REGDIR = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
AFR = REGDIR + "AUDIT_FINDINGS_REGISTER_2026-11-06.md"
OIR = REGDIR + "OPEN_ISSUES_REGISTER_2026-11-05.md"
TCR = REGDIR + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
DR = REGDIR + "DECISION_REGISTER_2026-11-04.md"
SI = REGDIR + "SOURCE_INVENTORY_2026-11-04.md"

_cache = {}


def git(*args):
    """Run a read-only git command in REPO and return stdout bytes."""
    r = subprocess.run(["git", "-C", REPO] + list(args), stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, check=False)
    if r.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace")))
    return r.stdout


def show_bytes(path, commit=COMMIT):
    key = (commit, path)
    if key not in _cache:
        _cache[key] = git("show", "%s:%s" % (commit, path))
    return _cache[key]


def show_lines(path, commit=COMMIT):
    """Lines of the file (no line endings); index 0 is line 1."""
    return show_bytes(path, commit).decode("utf-8").split("\n")


def exists(path, commit=COMMIT):
    r = subprocess.run(["git", "-C", REPO, "cat-file", "-e", "%s:%s" % (commit, path)],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return r.returncode == 0


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def norm_ws(s):
    return re.sub(r"\s+", " ", s).strip()


class Out:
    """Collects raw output lines and writes them to raw/<name> at close."""

    def __init__(self, name):
        self.name = name
        self.lines = []

    def w(self, *parts):
        self.lines.append(" ".join(str(p) for p in parts))

    def close(self):
        os.makedirs(RAW, exist_ok=True)
        p = os.path.join(RAW, self.name)
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(self.lines) + "\n")
        return p


PREFIX_PART = {"FP": "AU1", "RQ": "AU2", "SB": "AU3", "XF": "AU4", "GT": "AU5", "SH": "AU6", "LC": "AU7"}
PART_SECTION = {"AU1": 5, "AU2": 6, "AU3": 7, "AU4": 8, "AU5": 9, "AU6": 10, "AU7": 11}
PARTS = ["AU1", "AU2", "AU3", "AU4", "AU5", "AU6", "AU7"]
ID_RE = r"(?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}"
HEAD_RE = re.compile(r"^##### (" + ID_RE + r") — (.*)$")
FIELD_NAMES = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path",
               "Actual behaviour and effective value", "Evidence and reasoning", "Result and classification",
               "Severity or impact", "Owner", "Cross-reference", "Depends on", "Rama", "Draft wording"]
FIELD_RE = re.compile(r"^- (?:\*\*)?(" + "|".join(re.escape(n) for n in FIELD_NAMES) +
                      r")([^:*]*?)(?:\*\*)?:(?:\*\*)?(?: |$)(.*)$")
RESULT_RE = re.compile(r"^(?:\*\*)?(ISSUE|UNKNOWN / NOT ESTABLISHED|MATCH)")


def part_of(rid):
    return PREFIX_PART[rid[:2]]


def heading_sections(lines):
    """For each 0-based line index, the number of the last '### n.m' (or '## n.') heading at or before it."""
    sec = []
    cur = ""
    for ln in lines:
        m = re.match(r"^### (\d+\.\d+)\b", ln) or re.match(r"^## (\d+)\.", ln)
        if m:
            cur = m.group(1)
        sec.append(cur)
    return sec


def is_heading(ln):
    return re.match(r"^#{1,5} ", ln) is not None


def parse_audit_records(lines=None):
    """Every '##### <ID> — <title>' block of the AUDIT, with its fields.

    A block runs from its heading to the line before the next heading of level 1 to 5.
    A field starts at a line '- <Field name>:' or '- **<Field name>:**' and runs to the line before the next field
    line, heading or end of block (trailing blank lines dropped). Field line numbers are 1-based.
    """
    if lines is None:
        lines = show_lines(AUDIT)
    secs = heading_sections(lines)
    recs = []
    i = 0
    n = len(lines)
    while i < n:
        m = HEAD_RE.match(lines[i])
        if not m:
            i += 1
            continue
        start = i
        j = i + 1
        while j < n and not is_heading(lines[j]):
            j += 1
        rec = {"id": m.group(1), "title": m.group(2), "line": start + 1, "end": j, "section": secs[start],
               "part": part_of(m.group(1)), "fields": {}, "field_order": []}
        cur = None
        buf = []
        for k in range(start + 1, j):
            fm = FIELD_RE.match(lines[k])
            if fm:
                if cur:
                    rec["fields"].setdefault(cur[0], (cur[1], buf))
                    rec["field_order"].append((cur[0], cur[1]))
                cur = (fm.group(1), k + 1)
                buf = [fm.group(3)]
            elif cur:
                buf.append(lines[k])
        if cur:
            rec["fields"].setdefault(cur[0], (cur[1], buf))
            rec["field_order"].append((cur[0], cur[1]))
        # join field texts
        for name in list(rec["fields"]):
            ln, b = rec["fields"][name]
            while b and not b[-1].strip():
                b = b[:-1]
            rec["fields"][name] = (ln, norm_ws(" ".join(x.strip() for x in b)))
        rf = rec["fields"].get("Result and classification")
        rec["result"] = None
        if rf:
            rm = RESULT_RE.match(rf[1])
            rec["result"] = rm.group(1) if rm else "?"
        recs.append(rec)
        i = j
    return recs


def split_row(ln):
    """Cells of a markdown table row; an escaped vertical bar does not split."""
    s = ln.strip()
    if not s.startswith("|"):
        return None
    parts = re.split(r"(?<!\\)\|", s)
    if parts and parts[0] == "":
        parts = parts[1:]
    if parts and parts[-1] == "":
        parts = parts[:-1]
    return [p.strip() for p in parts]


def section_range(lines, heading_prefix):
    """(start, end) 0-based: from the heading line starting with heading_prefix to before the next heading of the
    same or a higher level."""
    level = len(heading_prefix) - len(heading_prefix.lstrip("#"))
    s = None
    for i, ln in enumerate(lines):
        if s is None:
            if ln.startswith(heading_prefix):
                s = i
        else:
            m = re.match(r"^(#+) ", ln)
            if m and len(m.group(1)) <= level:
                return s, i
    if s is None:
        return None
    return s, len(lines)


def strip_draft(s):
    """Remove kept draft wordings: 'Draft wording: «...»', 'draft wording: «...»', 'before: «...»' (nested «» kept
    balanced)."""
    out = []
    i = 0
    low = s
    pat = re.compile(r"(?:[Dd]raft wording(?: [^:«]{0,80})?|before): «")
    while True:
        m = pat.search(low, i)
        if not m:
            out.append(s[i:])
            break
        out.append(s[i:m.start()])
        k = m.end()
        depth = 1
        while k < len(s) and depth:
            if s[k] == "«":
                depth += 1
            elif s[k] == "»":
                depth -= 1
            k += 1
        i = k
    return norm_ws("".join(out))


def parse_oir_a11(lines=None):
    """Open Issues Register, A11 section: the summary table rows ('| A11-nn | AUDIT IDs | Raised | Status |') and
    the entries ('### A11-nn — title' followed by a two-column field table). Returns (summary, entries) where
    summary maps ID -> (cells, line) and entries maps ID -> {'title', 'line', 'end', 'fields': {name: (line, text)}}.
    """
    if lines is None:
        lines = show_lines(OIR)
    s, e = section_range(lines, "## A11 ")
    summary = {}
    entries = {}
    cur = None
    for i in range(s, e):
        ln = lines[i]
        m = re.match(r"^### (A11-\d\d) — (.*)$", ln)
        if m:
            cur = m.group(1)
            entries[cur] = {"title": m.group(2), "line": i + 1, "end": None, "fields": {}}
            continue
        if re.match(r"^#{1,3} ", ln):
            cur = None
            continue
        c = split_row(ln)
        if not c:
            continue
        if cur is None:
            if re.fullmatch(r"A11-\d\d", c[0]):
                summary[c[0]] = (c, i + 1)
        else:
            if len(c) >= 2 and c[0] not in ("---", "Field") and not set(c[0]) <= set("-:"):
                entries[cur]["fields"][c[0]] = (i + 1, " | ".join(c[1:]))
                entries[cur]["end"] = i + 1
    return summary, entries


def find_line(lines, pattern, start=0, end=None, regex=False):
    """1-based line number of the first match at or after 0-based index start."""
    end = len(lines) if end is None else end
    for i in range(start, end):
        if (re.search(pattern, lines[i]) if regex else pattern in lines[i]):
            return i + 1
    return None


# ---- added on resume 1 (20-Dec-2026, from C06 on); the functions above are unchanged ----

def audit_ids(lines=None, recs=None):
    """Every AUDIT record ID: the '##### <ID> — ' blocks (n.3 and n.4) and the MATCH table rows of n.4 whose first
    cell is a record ID of the part, outside record blocks (the same rule as c01_records.py, section B).
    Returns {ID: {"result", "line", "kind" ("block" or "row"), "part", "section"}}."""
    if lines is None:
        lines = show_lines(AUDIT)
    if recs is None:
        recs = parse_audit_records(lines)
    ids = {}
    for r in recs:
        ids[r["id"]] = {"result": r["result"], "line": r["line"], "kind": "block", "part": r["part"],
                        "section": r["section"]}
    ranges = [(r["line"] - 1, r["end"]) for r in recs]
    for part in PARTS:
        sec = PART_SECTION[part]
        s, e = section_range(lines, "### %d.4 " % sec)
        pref = [k for k, v in PREFIX_PART.items() if v == part][0]
        for i in range(s, e):
            if any(a <= i < b for a, b in ranges):
                continue
            cells = split_row(lines[i])
            if cells and re.fullmatch(pref + r"-\d{2}", cells[0]) and cells[0] not in ids:
                ids[cells[0]] = {"result": "MATCH", "line": i + 1, "kind": "row", "part": part,
                                 "section": "%d.4" % sec}
    return ids


def table_rows(lines, s, e):
    """Data rows of the markdown tables between 0-based s and e: (1-based line, cells); header rows (the row
    just above a separator) and separator rows are left out. Lines may carry a '> ' quotation prefix."""
    out = []
    for i in range(s, e):
        ln = lines[i]
        q = ln[2:] if ln.startswith("> ") else ln
        c = split_row(q)
        if not c:
            continue
        if all(set(x) <= set("-: ") and x for x in c):
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        nq = nxt[2:] if nxt.startswith("> ") else nxt
        nc = split_row(nq)
        if nc and all(set(x) <= set("-: ") and x for x in nc):
            continue
        out.append((i + 1, c))
    return out
