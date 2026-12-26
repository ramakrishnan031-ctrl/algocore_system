"""Read-only parsing of the committed A14 files and registers at A14_BASE (git show, never the working tree)."""
import os, re, subprocess, hashlib
REPO = os.environ.get("A14_REPO", "/home/user/algocore_system")
BASE = os.environ.get("A14_BASE", "0ed7ac69f5ae7e6f807f3b0350f8e7b739dcfb63")
TD = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/"
RD = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
P = {
    "STUDY": TD + "A14_STUDY_2026-12-24.md",
    "AUDIT": TD + "A14_AUDIT_2026-12-25.md",
    "IS": TD + "evidence/A14_AUDIT_INTENT_SOURCES_2026-12-25.md",
    "NS": TD + "evidence/A14_SEND_PATH_AND_SETTINGS_2026-12-24.md",
    "SW": TD + "evidence/A14_CRITICAL_FILES_WATCHER_AND_SERVICE_2026-12-24.md",
    "CM": TD + "evidence/A14_CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24.md",
    "CS": TD + "evidence/A14_ALERT_CALL_SITES_IN_OTHER_TOPICS_2026-12-24.md",
    "SR": TD + "evidence/A14_STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24.md",
    "FI": TD + "evidence/A14_SOURCE_FILE_INVENTORY_2026-12-24.md",
    "PI": TD + "evidence/A14_PRIOR_TOPIC_HANDOFFS_2026-12-24.md",
    "AFR": RD + "AUDIT_FINDINGS_REGISTER_2026-11-06.md",
    "OIR": RD + "OPEN_ISSUES_REGISTER_2026-11-05.md",
    "DR": RD + "DECISION_REGISTER_2026-11-04.md",
    "TCR": RD + "TOPIC_COMPLETION_REGISTER_2026-11-04.md",
}
_raw = {k: subprocess.run(["git", "-C", REPO, "show", f"{BASE}:{p}"], check=True, capture_output=True).stdout
        for k, p in P.items()}
SHA = {k: hashlib.sha256(v).hexdigest() for k, v in _raw.items()}
T = {k: v.decode("utf-8") for k, v in _raw.items()}
L = {k: v.split("\n") for k, v in T.items()}
HEAD = re.compile(r"^##### ((?:SV|DV|WT|OW|NC|JN|TE)-\d\d) — (.*)$")
FIELD = re.compile(r"^- \*\*(.+?):\*\* (.*)$")
FIELDS = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path",
          "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact",
          "Owner", "Cross-reference", "Rama"]
PARTS = ["SV", "DV", "WT", "OW", "NC", "JN", "TE"]
EV = ("NS", "SW", "CM", "CS", "SR", "FI", "PI")


def cells(l):
    return [x.strip().replace("\\|", "|") for x in re.split(r"(?<!\\)\|", l)[1:-1]]


def section(doc, start, stop=None):
    """lines (n, text) from the heading that starts with `start` up to the next heading of the same or higher level"""
    ls = L[doc]
    i = next(k for k, l in enumerate(ls) if l.startswith(start))
    lev = len(start) - len(start.lstrip("#"))
    out = []
    for n in range(i, len(ls)):
        l = ls[n]
        if n > i and re.match(r"^#{1,%d} " % lev, l):
            break
        out.append((n + 1, l))
    return out


def records():
    R, cur = {}, None
    for n, l in enumerate(L["AUDIT"], 1):
        m = HEAD.match(l)
        if m:
            cur = m[1]
            assert cur not in R, cur
            R[cur] = {"title": m[2], "line": n, "f": {}}
            continue
        if l.startswith("#"):
            cur = None
        if cur:
            f = FIELD.match(l)
            if f:
                assert f[1] not in R[cur]["f"], (cur, f[1])
                R[cur]["f"][f[1]] = (n, f[2].strip())
    return R


def match_rows():
    M = {}
    for sec in ("### 5.3 ", "### 6.3 ", "### 7.3 ", "### 8.3 ", "### 9.3 ", "### 10.3 ", "### 11.3 "):
        for n, l in section("AUDIT", sec):
            m = re.match(r"^\| ((?:SV|DV|WT|OW|NC|JN|TE)-\d\d) \|", l)
            if m:
                assert m[1] not in M, m[1]
                M[m[1]] = (n, cells(l))
    return M


def section15():
    out = {}
    for n, l in section("AUDIT", "## 15. "):
        if re.match(r"^\| (SV|DV|WT|OW|NC|JN|TE)-\d\d \|", l):
            c = cells(l)
            assert len(c) == 7, (n, len(c))
            out[c[0]] = dict(line=n, comp=c[1], finding=c[2], result=c[3], cat=c[4], owner=c[5], rama=c[6])
    return out


def afr_section():
    ls = L["AFR"]
    i = next(k for k, l in enumerate(ls) if l.startswith("## A14 — "))
    j = next((k for k in range(i + 1, len(ls)) if ls[k].startswith("## ")), len(ls))
    return [(k + 1, ls[k]) for k in range(i, j)]


def afr_rows():
    out = {}
    for n, l in afr_section():
        if re.match(r"^\| (SV|DV|WT|OW|NC|JN|TE)-\d\d \|", l):
            c = cells(l)
            assert len(c) == 15, (n, len(c))
            assert c[0] not in out
            out[c[0]] = (n, c)
    return out


GRP = re.compile(r"^- \*\*Group (G\d+) — (.+?) \((\d+) findings?: ([^)]*)\)\.\*\* (.*)$")


def groups():
    G = []
    for n, l in afr_section():
        m = GRP.match(l)
        if m:
            G.append(dict(id=m[1], name=m[2], n=int(m[3]), ids=[x.strip() for x in m[4].split(",")], text=m[5], line=n))
    return G


def oir_section():
    ls = L["OIR"]
    i = next(k for k, l in enumerate(ls) if l.startswith("## A14 — "))
    j = next((k for k in range(i + 1, len(ls)) if ls[k].startswith("## ")), len(ls))
    return [(k + 1, ls[k]) for k in range(i, j)]


def oir():
    summ, ent, cur = {}, {}, None
    for n, l in oir_section():
        m = re.match(r"^\| (A14-\d\d) \|", l)
        if m:
            summ[m[1]] = (n, cells(l))
            continue
        m = re.match(r"^### (A14-\d\d) — (.*)$", l)
        if m:
            cur = m[1]
            ent[cur] = {"title": m[2], "line": n, "f": {}}
            continue
        if cur and l.startswith("| ") and not l.startswith("| Field") and not l.startswith("|---"):
            c = cells(l)
            if len(c) == 2:
                ent[cur]["f"][c[0]] = c[1]
    return summ, ent


def points():
    """25 points and nine UNKNOWN items as defined in the evidence files (line starts '- XX-Pnn:' or a table row)"""
    P_, U_ = {}, {}
    for k, pre in ((k, k) for k in EV):
        for n, l in enumerate(L[k], 1):
            m = re.match(r"^(?:- |\| )(%s-([PU])\d\d)\b(.*)$" % pre, l)
            if m:
                d = P_ if m[2] == "P" else U_
                assert m[1] not in d, (m[1], n)
                d[m[1]] = (k, n, m[3].strip(" :|"))
    return P_, U_


def statements():
    S = {}
    for k in EV:
        for n, l in enumerate(L[k], 1):
            m = re.match(r"^(?:- |\| )(%s-S\d\d\d)\b" % k, l)
            if m:
                assert m[1] not in S, (m[1], n)
                S[m[1]] = (k, n)
    return S


def is_rows():
    out, ic = {}, {}
    for n, l in enumerate(L["IS"], 1):
        m = re.match(r"^\| (IS-\d\d\d) \|", l)
        if m:
            assert m[1] not in out
            out[m[1]] = (n, cells(l))
        m = re.match(r"^\| (IC-\d\d) \|", l)
        if m:
            assert m[1] not in ic
            ic[m[1]] = (n, cells(l))
    return out, ic


def expand(text, pre):
    """IDs of a prefix pattern in a text, ranges 'X to Y' expanded"""
    ids = set()
    for a, b in re.findall(r"\b(%s\d+) to (%s\d+)\b" % (pre, pre), text):
        w = len(re.search(r"\d+$", a)[0])
        stem = a[:-w]
        for k in range(int(a[-w:]), int(b[-w:]) + 1):
            ids.add(f"{stem}{k:0{w}d}")
    ids |= set(re.findall(r"\b%s\d+\b" % pre, text))
    return ids
