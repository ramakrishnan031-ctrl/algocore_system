"""Shared helpers of the step-10 checking helper (step10-checker). Own code; read-only on REPO, inputs/, draft/, DWIP.

Writes only under /home/user/a11_step10_fieldwork/check/ (cache copies in work/cache/, raw files in raw/).
"""
import hashlib
import os
import re
import subprocess

ROOT = "/home/user/a11_step10_fieldwork"
CHECK = os.path.join(ROOT, "check")
RAW = os.path.join(CHECK, "raw")
CACHE = os.path.join(CHECK, "work", "cache")
DRAFT = os.path.join(ROOT, "draft")
REPO = "/home/user/a11_step10_ro/algocore_system"
DWIP = "/home/user/a11_step10_ro/wip_drafter"
COMMIT = "10a51ac6"
COMMIT_FULL = "10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1"
RECORD = os.path.join(DRAFT, "A11_RECONCILED_TOPIC_RECORD_2026-12-20.md")
RECORD_SHA = "289fe6116375f5d252328426dc376b4d648c977a5a589e62b234df16246c0810"

# short names of the committed files (basename -> short name); everything else by its basename
SHORT = {
    "A11_AUDIT_2026-12-16.md": "AUDIT",
    "A11_STUDY_2026-12-12.md": "STUDY",
    "A11_AUDIT_INTENT_SOURCES_2026-12-16.md": "ISRC",
    "AUDIT_FINDINGS_REGISTER_2026-11-06.md": "AFR",
    "OPEN_ISSUES_REGISTER_2026-11-05.md": "OIR",
    "TOPIC_COMPLETION_REGISTER_2026-11-04.md": "TCR",
    "DECISION_REGISTER_2026-11-04.md": "DR",
    "SOURCE_INVENTORY_2026-11-04.md": "SI",
    "04_TOPIC_INVESTIGATION_WORKFLOW_AND_AI_CONTINUITY_PROTOCOL_2026-11-03.md": "D04",
    "05_PROJECT_GOVERNANCE_AND_DECISION_CONTROL_2026-11-03.md": "D05",
    "06_TECHNICAL_ENVIRONMENT_TOOLS_AND_RESEARCH_SOURCES_2026-11-03.md": "D06",
    "07_REPOSITORY_DOCUMENTATION_AND_RECORD_MANAGEMENT_2026-11-03.md": "D07",
    "08_LEGACY_STUDY_AND_AUDIT_METHODOLOGY_2026-11-03.md": "D08",
    "MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md": "INDEX",
}


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def run(args, cwd=None):
    r = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=cwd)
    if r.returncode != 0:
        raise RuntimeError("command failed: %s: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace")))
    return r.stdout


def git(*args, repo=REPO):
    return run(["git", "-C", repo] + list(args))


def pins():
    """path -> (sha256, bytes, last_commit) from inputs/COMMITTED_PINS.tsv"""
    out = {}
    with open(os.path.join(ROOT, "inputs", "COMMITTED_PINS.tsv"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#"):
                continue
            c = line.split("\t")
            out[c[0]] = (c[1], int(c[2]), c[3])
    return out


def name_map():
    """short name -> repo path, for every pinned file"""
    m = {}
    for path in pins():
        base = os.path.basename(path)
        key = SHORT.get(base)
        if key is None:
            mm = re.match(r"(A\d\d)_RECONCILED_TOPIC_RECORD_", base)
            key = mm.group(1) if mm else base
        m[key] = path
    return m


_text_cache = {}


def load_bytes(name):
    """bytes of `git show 10a51ac6:<path>` for a short name; cached in work/cache/, SHA-256 checked against the pins"""
    if name in _text_cache:
        return _text_cache[name]
    nm = name_map()
    path = nm[name]
    exp_sha, exp_bytes, _ = pins()[path]
    os.makedirs(CACHE, exist_ok=True)
    cpath = os.path.join(CACHE, os.path.basename(path))
    data = None
    if os.path.isfile(cpath) and not os.path.islink(cpath):
        with open(cpath, "rb") as f:
            data = f.read()
        if sha256(data) != exp_sha:
            data = None
    if data is None:
        data = git("show", "%s:%s" % (COMMIT, path))
        if sha256(data) != exp_sha or len(data) != exp_bytes:
            raise RuntimeError("pin mismatch for " + path)
        with open(cpath, "wb") as f:
            f.write(data)
        with open(cpath, "rb") as f:
            if sha256(f.read()) != exp_sha:
                raise RuntimeError("cache write mismatch for " + path)
    _text_cache[name] = data
    return data


def load(name):
    return load_bytes(name).decode("utf-8")


def lines(name):
    """list of lines; line n is lines(name)[n-1] (as sed -n 'np')"""
    return load(name).split("\n")


def record_bytes():
    with open(RECORD, "rb") as f:
        data = f.read()
    if sha256(data) != RECORD_SHA:
        raise RuntimeError("record differs from its pin")
    return data


def record_lines():
    return record_bytes().decode("utf-8").split("\n")


def split_row(line):
    """cells of a Markdown table row; an escaped bar (backslash-bar) stays in the cell as written"""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, i = [], [], 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur.append("\\|")
            i += 2
            continue
        if c == "|":
            cells.append("".join(cur).strip())
            cur = []
            i += 1
            continue
        cur.append(c)
        i += 1
    cells.append("".join(cur).strip())
    return cells


def tables(lns):
    """Markdown tables of a list of lines: dicts with start (1-based line of the header), end, header, rows
    (list of (line number, cells)), heading (last heading line before), source (the 'Source:' line after, if any)"""
    out = []
    i = 0
    heading = ""
    n = len(lns)
    while i < n:
        ln = lns[i]
        if ln.startswith("#"):
            heading = ln
        if ln.startswith("|") and i + 1 < n and re.match(r"^\|\s*:?-{3,}", lns[i + 1]):
            start = i
            header = split_row(ln)
            rows = []
            j = i + 2
            while j < n and lns[j].startswith("|"):
                rows.append((j + 1, split_row(lns[j])))
                j += 1
            src = ""
            k = j
            while k < n and k <= j + 2:
                if lns[k].startswith("Source:"):
                    src = lns[k]
                    break
                if lns[k].strip() and not lns[k].startswith("Source:"):
                    break
                k += 1
            out.append({"start": start + 1, "end": j, "header": header, "rows": rows, "heading": heading,
                        "source": src})
            i = j
            continue
        i += 1
    return out


def table_name(t):
    m = re.search(r"table (L\d\d_[A-Z0-9_]+)", t["source"])
    return m.group(1) if m else ""


LONG_RX = re.compile(r"[A-Za-z0-9]{32,}")
HEX_FULL = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")


def safe(s):
    """a run of 32 or more letters and digits that is not a full commit ID or SHA-256 value is cut to its first 8
    characters and marked (so that no output of mine holds a long token; common brief, section 5)"""
    return LONG_RX.sub(lambda m: m.group(0) if HEX_FULL.match(m.group(0)) else m.group(0)[:8] + "(cut)", s)


def excerpt(line, start, end):
    """line[start:end], widened to whitespace so that no token is cut, then made safe"""
    start = max(0, start)
    end = min(len(line), end)
    while start > 0 and not line[start - 1].isspace():
        start -= 1
    while end < len(line) and not line[end].isspace():
        end += 1
    return safe(line[start:end])


def write_raw(name, out_lines):
    os.makedirs(RAW, exist_ok=True)
    p = os.path.join(RAW, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines) + "\n")
    with open(p, "rb") as f:
        return sha256(f.read())


# ---- AUDIT helpers -------------------------------------------------------------------------------------------
PARTS = [("AU1", 5, "FP"), ("AU2", 6, "RQ"), ("AU3", 7, "SB"), ("AU4", 8, "XF"), ("AU5", 9, "GT"), ("AU6", 10, "SH"),
         ("AU7", 11, "LC")]
DRAFT_RX = re.compile(r"\s*(?:Draft wording|before):\s*\u00ab[^\u00bb]*\u00bb")
MARK_RX = re.compile(r"\s*\((?:added|corrected|result changed|labelled|moved) at [^()]*(?:\([^()]*\)[^()]*)*\)")


def strip_markers(s):
    """leave out the kept draft wordings and the correction markers (AUDIT section 14's convention)"""
    s = DRAFT_RX.sub("", s)
    s = MARK_RX.sub("", s)
    return s.strip()


def last_group(s):
    """split 'title (group)' at the last balanced parenthesised group that ends the string"""
    s = s.rstrip()
    if not s.endswith(")"):
        return s, ""
    depth = 0
    for i in range(len(s) - 1, -1, -1):
        if s[i] == ")":
            depth += 1
        elif s[i] == "(":
            depth -= 1
            if depth == 0:
                return s[:i].rstrip(), s[i + 1:-1]
    return s, ""


def section_ranges(lns):
    """(level, number, title, start line, end line) for every '#' heading of levels 2 to 4 in the AUDIT"""
    heads = []
    for i, ln in enumerate(lns, 1):
        m = re.match(r"^(#{2,4}) (\d+(?:\.\d+)*)\.? (.*)$", ln)
        if m:
            heads.append((len(m.group(1)), m.group(2), m.group(3), i))
    out = []
    for k, (lvl, num, title, st) in enumerate(heads):
        en = len(lns)
        for lvl2, _, _, st2 in heads[k + 1:]:
            if lvl2 <= lvl:
                en = st2 - 1
                break
        out.append((lvl, num, title, st, en))
    return out


def find_section(lns, num):
    for lvl, n, title, st, en in section_ranges(lns):
        if n == num:
            return st, en
    raise KeyError(num)


ID_RX = re.compile(r"\b(FP|RQ|SB|XF|GT|SH|LC)-(\d\d)\b")
