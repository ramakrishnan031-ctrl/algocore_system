#!/usr/bin/env python3
"""step9-checker shared helpers (the checker's own code; nothing imported or adapted from draft/work/).

Reads committed files only through `git -C REPO show 35a0516:<path>` (subprocess), checking the SHA-256 of every
pinned file against inputs/COMMITTED_PINS.tsv. Writes nothing itself except through write_raw() into check/raw/.
"""
import hashlib
import os
import re
import subprocess

REPO = "/home/user/a11_step9_ro/algocore_system"
DWIP = "/home/user/a11_step9_ro/wip_drafter"
F = "/home/user/a11_step9_fieldwork"
CHECK = F + "/check"
RAW = CHECK + "/raw"
DRAFT = F + "/draft"
COMMIT = "35a0516"
COMMIT_FULL = "35a0516495c0ed0992ceed86247fefc7bac04f56"
TOPIC = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
         "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/")
AUDIT = TOPIC + "A11_AUDIT_2026-12-16.md"
STUDY = TOPIC + "A11_STUDY_2026-12-12.md"
INTENT = TOPIC + "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"
REG = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
AFR = REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md"
OIR = REG + "OPEN_ISSUES_REGISTER_2026-11-05.md"
TCR = REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
DR = REG + "DECISION_REGISTER_2026-11-04.md"
SI = REG + "SOURCE_INVENTORY_2026-11-04.md"

PARTS = [("AU1", 5, "FP"), ("AU2", 6, "RQ"), ("AU3", 7, "SB"), ("AU4", 8, "XF"), ("AU5", 9, "GT"), ("AU6", 10, "SH"),
         ("AU7", 11, "LC")]
PREFIX_PART = {p: a for a, _, p in PARTS}
SEC_PART = {s: a for a, s, _ in PARTS}
PART_ORDER = [a for a, _, _ in PARTS]
ID_RE = re.compile(r"\b(FP|RQ|SB|XF|GT|SH|LC)-(\d{2})\b")

_pins = None
_cache = {}


def pins():
    global _pins
    if _pins is None:
        _pins = {}
        with open(F + "/inputs/COMMITTED_PINS.tsv", encoding="utf-8") as fh:
            for ln in fh.read().split("\n"):
                if ln and not ln.startswith("#"):
                    p, s, _b, _l = ln.split("\t")
                    _pins[p] = s
    return _pins


def git(*args, repo=REPO):
    r = subprocess.run(["git", "-C", repo] + list(args), capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()))
    return r.stdout


def show_bytes(path, commit=COMMIT, repo=REPO):
    key = (repo, commit, path)
    if key not in _cache:
        b = git("show", "%s:%s" % (commit, path), repo=repo)
        if repo == REPO and commit == COMMIT and path in pins():
            if hashlib.sha256(b).hexdigest() != pins()[path]:
                raise RuntimeError("pin mismatch for " + path)
        _cache[key] = b
    return _cache[key]


def show(path, commit=COMMIT, repo=REPO):
    return show_bytes(path, commit, repo).decode("utf-8")


def lines(path, commit=COMMIT, repo=REPO):
    """List of the file's lines; element i is line i+1 (no line-end characters)."""
    t = show(path, commit, repo)
    ls = t.split("\n")
    if t.endswith("\n"):
        ls = ls[:-1]
    return ls


def write_raw(name, out):
    os.makedirs(RAW, exist_ok=True)
    with open(os.path.join(RAW, name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def sha8(b):
    return hashlib.sha256(b).hexdigest()[:8]


# ------------------------------------------------------------------ text helpers
def _skip_guillemets(t, i):
    """t[i] == '«'; return the index just past the matching '»' (nesting counted)."""
    depth = 0
    j = i
    while j < len(t):
        if t[j] == "«":
            depth += 1
        elif t[j] == "»":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(t)


def strip_draft(t):
    """Remove the superseded wordings kept after a correction marker: 'Draft wording: «...»' and 'before: «...»'
    (and 'Draft wordings: «...»'), guillemets nested or not. The markers themselves are kept."""
    out = []
    i = 0
    pat = re.compile(r"(?:[Dd]raft wordings?(?: \([^)]*\))?[:](?:\*\*)? ?«|before(?: Revision 1)?[:] ?«)")
    while True:
        m = pat.search(t, i)
        if not m:
            out.append(t[i:])
            break
        out.append(t[i:m.start()])
        j = _skip_guillemets(t, m.end() - 1)
        i = j
    return "".join(out)


MARKER_RE = re.compile(r"\((corrected at check|added at check|result changed at check|corrected at resolution|"
                       r"CONFLICT, to be resolved|POINT FOR CLAUDE, to be resolved)")


def strip_markers(t):
    """Remove the assembly markers '(corrected at check: ...)' etc., parentheses balanced."""
    out = []
    i = 0
    while True:
        m = MARKER_RE.search(t, i)
        if not m:
            out.append(t[i:])
            break
        out.append(t[i:m.start()])
        depth = 0
        j = m.start()
        while j < len(t):
            if t[j] == "(":
                depth += 1
            elif t[j] == ")":
                depth -= 1
                if depth == 0:
                    j += 1
                    break
            j += 1
        i = j
    return "".join(out)


def split_row(line):
    """Cells of a markdown table row; '\\|' is an escaped bar inside a cell (kept as '|')."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells = re.split(r"(?<!\\)\|", s)
    return [c.strip().replace("\\|", "|") for c in cells]


# ------------------------------------------------------------------ AUDIT structure
class Block:
    def __init__(self, rid, line, title, part, sub):
        self.id = rid
        self.line = line          # heading line number
        self.title = title        # heading text after "<ID> — "
        self.part = part
        self.sub = sub            # e.g. "5.3"
        self.end = None           # last line of the block
        self.fields = []          # [name, start line, [lines]]
        self.paren = {}           # name -> parenthetical after the field name, if any

    def field(self, name):
        for n, ln, body in self.fields:
            if n == name:
                return ln, " ".join(x.strip() for x in body).strip()
        return None, None

    def field_names(self):
        return [n for n, _, _ in self.fields]


FIELD_NAMES = ("Area and flow", "Issue category", "Intended behaviour and source", "Actual code path",
               "Actual behaviour and effective value", "Evidence and reasoning", "Result and classification",
               "Severity or impact", "Owner", "Cross-reference", "Depends on", "Rama")
# both forms: "- **Name:** text" (AU1, AU7) and "- Name: text" (AU2 to AU6); an optional parenthetical after the
# name, e.g. "Actual code path (970aabf):" or "Issue category (and categories examined):"
FIELD_RE = re.compile(r"^- (?:\*\*)?(" + "|".join(re.escape(n) for n in FIELD_NAMES) +
                      r")((?: \([^)]*\))?)[:](?:\*\*)?\s?(.*)$")
BLOCK_RE = re.compile(r"^##### ((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2}) — (.*)$")


def audit_structure(ls=None):
    """Return (sections, subsections, blocks, match_rows) of the AUDIT at 35a0516.
    sections: list of (num, line, title) for '## N.' headings; subsections: list of (key 'N.M', line, title);
    blocks: list of Block; match_rows: list of (id, line, cells, sub) for n.4 table rows whose first cell is a record
    ID of the part."""
    if ls is None:
        ls = lines(AUDIT)
    sections, subs = [], []
    for i, l in enumerate(ls, 1):
        m = re.match(r"^## (\d+)\. (.*)$", l)
        if m:
            sections.append((int(m.group(1)), i, m.group(2)))
        m = re.match(r"^### (\d+\.\d+) (.*)$", l)
        if m:
            subs.append((m.group(1), i, m.group(2)))

    def sec_of(n):
        cur = None
        for num, ln, _t in sections:
            if ln <= n:
                cur = num
        return cur

    def sub_of(n):
        cur = None
        for key, ln, _t in subs:
            if ln <= n:
                cur = key
        return cur

    blocks = []
    cur = None
    for i, l in enumerate(ls, 1):
        if l.startswith("#"):
            if cur is not None:
                cur.end = i - 1
                blocks.append(cur)
                cur = None
            m = BLOCK_RE.match(l)
            if m:
                s = sec_of(i)
                cur = Block(m.group(1), i, m.group(2), SEC_PART.get(s), sub_of(i))
            continue
        if cur is not None:
            m = FIELD_RE.match(l)
            if m:
                cur.fields.append([m.group(1).strip(), i, [m.group(3)]])
                cur.paren[m.group(1).strip()] = m.group(2).strip()
            elif cur.fields:
                cur.fields[-1][2].append(l)
    if cur is not None:
        cur.end = len(ls)
        blocks.append(cur)
    match_rows = []
    for i, l in enumerate(ls, 1):
        if not l.startswith("| "):
            continue
        sb = sub_of(i)
        if not sb or not sb.endswith(".4"):
            continue
        s = sec_of(i)
        if s not in SEC_PART:
            continue
        cells = split_row(l)
        m = re.fullmatch(r"((?:FP|RQ|SB|XF|GT|SH|LC)-\d{2})", cells[0]) if cells else None
        if m and PREFIX_PART.get(cells[0][:2]) == SEC_PART[s]:
            match_rows.append((cells[0], i, cells, sb))
    return sections, subs, blocks, match_rows


def result_word(block):
    ln, txt = block.field("Result and classification")
    if txt is None:
        return None
    t = strip_draft(txt).strip()
    m = re.match(r"^\W*([A-Z]+)", t)
    return m.group(1) if m else None


# ------------------------------------------------------------------ registers
def afr_a11_rows(ls=None):
    """Rows of the Audit Findings Register's A11 findings table: list of (line, cells)."""
    if ls is None:
        ls = lines(AFR)
    start = end = None
    for i, l in enumerate(ls, 1):
        if l.startswith("### A11 findings"):
            start = i
        elif start and l.startswith("### A11 counts"):
            end = i
            break
    rows = []
    for i in range(start + 1, end):
        l = ls[i - 1]
        if l.startswith("| ") and not l.startswith("| Finding ID") and not l.startswith("|---"):
            rows.append((i, split_row(l)))
    return rows, start, end


def section_bounds(ls, head_prefix, level_prefix="## "):
    """(start, end) line numbers of the section whose heading starts with head_prefix, ending before the next heading
    of the same level."""
    start = None
    for i, l in enumerate(ls, 1):
        if start is None and l.startswith(head_prefix):
            start = i
        elif start is not None and l.startswith(level_prefix) and not l.startswith(level_prefix + "#"):
            return start, i - 1
    return start, len(ls)


def oir_a11_entries(ls=None):
    """Open Issues Register A11 entries: dict id -> {'line': heading line, 'title': ..., 'fields': {name: (line, text)}}
    plus the summary-table rows: dict id -> (line, cells)."""
    if ls is None:
        ls = lines(OIR)
    s, e = section_bounds(ls, "## A11 — ")
    entries, summary = {}, {}
    cur = None
    for i in range(s, e + 1):
        l = ls[i - 1]
        m = re.match(r"^### (A11-\d{2}) — (.*)$", l)
        if m:
            cur = m.group(1)
            entries[cur] = {"line": i, "title": m.group(2), "fields": {}}
            continue
        if l.startswith("| ") and not l.startswith("|---"):
            cells = split_row(l)
            if cur is None:
                if re.fullmatch(r"A11-\d{2}", cells[0]):
                    summary[cells[0]] = (i, cells)
            elif len(cells) >= 2 and cells[0] not in ("Field",):
                entries[cur]["fields"][cells[0]] = (i, cells[1])
    return entries, summary, (s, e)
