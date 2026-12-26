"""Shared parsing of the committed A14 AUDIT (read only)."""
import re
REPO = "/home/user/algocore_system/"
AUDIT = REPO + ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
                "A14_ALERTS_AND_NOTIFICATIONS/A14_AUDIT_2026-12-25.md")
LINES = open(AUDIT, encoding="utf-8").read().split("\n")
PRE = "SV|DV|WT|OW|NC|JN|TE"
SEC = {"SV": "5.2", "DV": "6.2", "WT": "7.2", "OW": "8.2", "NC": "9.2", "JN": "10.2", "TE": "11.2"}
HEAD = re.compile(rf"^##### ((?:{PRE})-\d\d) — (.*)$")
FIELD = re.compile(r"^- \*\*(.+?):\*\* (.*)$")
FIELDS = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path",
          "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact",
          "Owner", "Cross-reference", "Rama"]


def records():
    R, cur = {}, None
    for n, l in enumerate(LINES, 1):
        m = HEAD.match(l)
        if m:
            cur = m[1]
            assert cur not in R
            R[cur] = {"title": m[2], "line": n, "f": {}}
            continue
        if l.startswith("#"):
            cur = None
        if cur and l.strip():
            f = FIELD.match(l)
            assert f and f[1] not in R[cur]["f"], (cur, n, l[:100])
            R[cur]["f"][f[1]] = (n, f[2].strip())
    assert all(list(r["f"]) == FIELDS for r in R.values())
    return R


def section15():
    i = next(k for k, l in enumerate(LINES) if l.startswith("## 15. "))
    out = {}
    for n, l in enumerate(LINES[i:], i + 1):
        if n > i + 1 and l.startswith("## "):
            break
        if re.match(rf"^\| (?:{PRE})-\d\d \|", l):
            c = [x.strip().replace("\\|", "|") for x in re.split(r"(?<!\\)\|", l)[1:-1]]
            assert len(c) == 7, (n, len(c))
            out[c[0]] = dict(line=n, comp=c[1], finding=c[2], result=c[3], cat=c[4], owner=c[5], rama=c[6])
    return out
