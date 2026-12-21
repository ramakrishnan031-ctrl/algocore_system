#!/usr/bin/env python3
"""A11 step 10, drafting helper: shared read-only helpers for the work/lNN_*.py scripts.
Every committed file is read with `git -C REPO show 10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1:<path>` and its SHA-256
is checked against inputs/COMMITTED_PINS.tsv before use. Nothing here writes outside draft/raw/.
"""
import hashlib
import os
import re
import subprocess

REPO = "/home/user/a11_step10_ro/algocore_system"
COMMIT = "10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1"
F = "/home/user/a11_step10_fieldwork"
RAW = os.path.join(F, "check", "repro", "raw")
TOPIC = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
         "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/")
REG = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
P = {
    "AUDIT": TOPIC + "A11_AUDIT_2026-12-16.md",
    "STUDY": TOPIC + "A11_STUDY_2026-12-12.md",
    "ISF": TOPIC + "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md",
    "AFR": REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md",
    "OIR": REG + "OPEN_ISSUES_REGISTER_2026-11-05.md",
    "TCR": REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md",
    "DR": REG + "DECISION_REGISTER_2026-11-04.md",
    "SI": REG + "SOURCE_INVENTORY_2026-11-04.md",
}
PARTS = [("AU1", 5, "FP"), ("AU2", 6, "RQ"), ("AU3", 7, "SB"), ("AU4", 8, "XF"), ("AU5", 9, "GT"), ("AU6", 10, "SH"),
         ("AU7", 11, "LC")]
PREFIX_PART = {p: a for a, s, p in PARTS}
_PINS = None


def pins():
    global _PINS
    if _PINS is None:
        _PINS = {}
        with open(os.path.join(F, "inputs", "COMMITTED_PINS.tsv"), encoding="utf-8") as fh:
            for line in fh:
                if line.strip() and not line.startswith("#"):
                    c = line.rstrip("\n").split("\t")
                    _PINS[c[0]] = c[1]
    return _PINS


def show_bytes(path):
    data = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (COMMIT, path)], check=True,
                          capture_output=True).stdout
    sha = hashlib.sha256(data).hexdigest()
    exp = pins().get(path)
    if exp is None or sha != exp:
        raise SystemExit("PIN MISMATCH or unpinned path: %s (%s)" % (path, sha))
    return data


def lines_of(key):
    """The committed file as a list of lines; index 0 is line 1."""
    return show_bytes(P[key]).decode("utf-8").split("\n")


def sha_of(key):
    return hashlib.sha256(show_bytes(P[key])).hexdigest()


def file_sha(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def split_row(line):
    """Cells of a Markdown table row; a backslash-escaped vertical bar stays inside its cell (unescaped)."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, i = [], [], 0
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "|":
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells


def is_sep_row(line):
    return bool(re.match(r"^\|\s*:?-{3,}", line.strip()))


ID_RX = re.compile(r"^(FP|RQ|SB|XF|GT|SH|LC)-\d\d$")
HEAD_RX = re.compile(r"^##### ((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d) — (.*)$")
FIELD_NAMES = ["Area and flow", "Issue category", "Intended behaviour", "Actual code path", "Actual behaviour",
               "Evidence", "Result and classification", "Severity or impact", "Owner", "Cross-reference",
               "Depends on", "Rama"]
FIELD_START_RX = re.compile(r"^- (?:\*\*)?(%s)" % "|".join(re.escape(n) for n in FIELD_NAMES))


def parse_field_line(line):
    """(canonical field name, full name as written, text after the name's colon) for a record field line, or None.
    The name ends at the first colon outside parentheses (S9-X02: SB-45's name holds a colon inside parentheses)."""
    m = FIELD_START_RX.match(line)
    if not m:
        return None
    s = line[2:]
    bold = s.startswith("**")
    if bold:
        s = s[2:]
    depth = 0
    for j, ch in enumerate(s):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == ":" and depth == 0:
            name = s[:j].replace("**", "").strip()
            rest = s[j + 1:]
            if rest.startswith("**"):
                rest = rest[2:]
            return m.group(1), name, rest.strip()
    return None


def section_bounds(lines, number):
    """(first, last) 1-based line numbers of '## <number>.' section (to the line before the next '## ')."""
    start = None
    for i, l in enumerate(lines, 1):
        if start is None and re.match(r"^## %d\. " % number, l):
            start = i
        elif start is not None and re.match(r"^## \d+\. ", l):
            return start, i - 1
    return start, len(lines)


def subsection_bounds(lines, label):
    """(first, last) 1-based lines of '### <label> ' (to the line before the next '### ' or '## ')."""
    start = None
    for i, l in enumerate(lines, 1):
        if start is None and (l.startswith("### %s " % label) or l == "### %s" % label):
            start = i
        elif start is not None and (l.startswith("### ") or l.startswith("## ")):
            return start, i - 1
    return start, len(lines)


def strip_markers(s):
    """Remove the AUDIT's assembly markers and kept draft wordings from a text, for reading only:
    "(corrected at check: ...)", "(added at check: ...)", "(result changed at check: ...)",
    "(corrected at resolution: ...)", "(CONFLICT, ...)", "(POINT FOR CLAUDE, ...)", "(changed at Revision 1 ...)",
    and 'Draft wording: «...»', 'draft wording: «...»', 'before: «...»' (balanced)."""
    out = s
    starts = ["(corrected at check:", "(added at check:", "(result changed at check:", "(corrected at resolution:",
              "(CONFLICT, to be resolved", "(POINT FOR CLAUDE, to be resolved", "(corrected at Revision 1",
              "(changed at Revision 1", "(added at Revision 1"]
    changed = True
    while changed:
        changed = False
        for st in starts:
            k = out.find(st)
            if k >= 0:
                depth, j = 0, k
                while j < len(out):
                    if out[j] == "(":
                        depth += 1
                    elif out[j] == ")":
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                out = (out[:k].rstrip() + " " + out[j + 1:].lstrip()).strip()
                changed = True
        for st in ["Draft wording: «", "draft wording: «", "before: «"]:
            k = out.find(st)
            if k >= 0:
                depth, j = 0, k + len(st) - 1
                while j < len(out):
                    if out[j] == "«":
                        depth += 1
                    elif out[j] == "»":
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                out = (out[:k].rstrip() + " " + out[j + 1:].lstrip()).strip()
                changed = True
    return re.sub(r"\s+", " ", out).strip()


def last_paren_group(s):
    """(text before, content of the last top-level parenthetical group) or (s, None)."""
    s = s.rstrip()
    if not s.endswith(")"):
        return s, None
    depth = 0
    for j in range(len(s) - 1, -1, -1):
        if s[j] == ")":
            depth += 1
        elif s[j] == "(":
            depth -= 1
            if depth == 0:
                return s[:j].rstrip(), s[j + 1:-1]
    return s, None


def part_sections(lines):
    """For each part: dict with section number, n.3 and n.4 bounds."""
    out = {}
    for au, n, pre in PARTS:
        a, b = section_bounds(lines, n)
        s3 = subsection_bounds(lines[:b], "%d.3" % n)
        s4 = subsection_bounds(lines[:b], "%d.4" % n)
        out[au] = {"n": n, "prefix": pre, "sec": (a, b), "s3": s3, "s4": s4}
    return out


def audit_records(lines):
    """Every record of the AUDIT's part sections: blocks '##### <ID> — ' in n.3 and n.4, and n.4 table rows whose
    first cell is a record ID of the part. Returns a list of dicts in source order."""
    recs = []
    ps = part_sections(lines)
    for au, n, pre in PARTS:
        info = ps[au]
        for where in ("s3", "s4"):
            a, b = info[where]
            i = a
            while i <= b:
                l = lines[i - 1]
                m = HEAD_RX.match(l)
                if m and m.group(1).startswith(pre + "-"):
                    rid, rest = m.group(1), m.group(2)
                    j = i + 1
                    while j <= b and not lines[j - 1].startswith("#"):
                        j += 1
                    block = lines[i:j - 1]
                    fields = {}
                    cur = None
                    names = {}
                    for k, bl in enumerate(block, i + 1):
                        fm = parse_field_line(bl)
                        if fm:
                            cur = fm[0]
                            if cur in fields:
                                cur = cur + " (repeat at line %d)" % k
                            fields[cur] = [k, fm[2]]
                            names[cur] = fm[1]
                        elif cur and bl.startswith("  ") and bl.strip():
                            fields[cur][1] += " " + bl.strip()
                        elif bl.strip() == "":
                            cur = None
                    recs.append({"id": rid, "part": au, "where": "%d.%s" % (n, where[1]), "kind": "block",
                                 "line": i, "end": j - 1, "heading": rest, "fields": fields, "names": names})
                    i = j
                    continue
                if where == "s4" and l.startswith("|") and not is_sep_row(l):
                    c = split_row(l)
                    if c and ID_RX.match(c[0]) and c[0].startswith(pre + "-"):
                        recs.append({"id": c[0], "part": au, "where": "%d.4" % n, "kind": "row", "line": i,
                                     "end": i, "cells": c})
                i += 1
    return recs


def first_word_result(text):
    """The result named by the first word(s) of a result field or cell."""
    t = strip_markers(text).lstrip("*_ ")
    if t.startswith("UNKNOWN / NOT ESTABLISHED") or t.startswith("UNKNOWN"):
        return "UNKNOWN / NOT ESTABLISHED"
    if t.startswith("ISSUE"):
        return "ISSUE"
    if t.startswith("MATCH"):
        return "MATCH"
    return "OTHER: " + t[:40]


def record_result(r):
    if r["kind"] == "row":
        return first_word_result(r["cells"][-1])
    f = r["fields"].get("Result and classification")
    return first_word_result(f[1]) if f else "NO RESULT FIELD"


def write_raw(name, out_lines):
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out_lines).rstrip("\n") + "\n")
    return path
