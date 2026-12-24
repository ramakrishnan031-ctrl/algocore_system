"""Shared parsing of the committed A17 AUDIT (read only)."""
import re
REPO = "/home/user/algocore_system/"
AUDIT = REPO + ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
                "A17_DEPLOYMENT_ENVIRONMENT_SECURITY_CONTROLS_AND_DEPENDENCIES/A17_AUDIT_2026-12-24.md")
LINES = open(AUDIT, encoding="utf-8").read().split("\n")
HEAD = re.compile(r"^##### ((?:UN|DH|SE|DD)-\d\d) — (.*)$")
FIELD = re.compile(r"^- \*\*(.+?):\*\* (.*)$")
FIELDS = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path",
          "Actual behaviour and effective value", "Evidence", "Result and classification", "Severity or impact",
          "Owner", "Cross-reference", "Rama"]


def records():
    R, cur, extra = {}, None, []
    for n, l in enumerate(LINES, 1):
        m = HEAD.match(l)
        if m:
            cur = m[1]
            assert cur not in R
            R[cur] = {"title": m[2], "line": n, "f": {}}
            continue
        if l.startswith("#"):
            cur = None
        if cur:
            f = FIELD.match(l)
            if f:
                assert f[1] not in R[cur]["f"], (cur, f[1])
                R[cur]["f"][f[1]] = (n, f[2].strip())
            elif l.startswith("  ") and R[cur]["f"]:      # a second paragraph of a field (UN-08): joined to it
                k = list(R[cur]["f"])[-1]
                R[cur]["f"][k] = (R[cur]["f"][k][0], R[cur]["f"][k][1] + " " + l.strip())
                R[cur].setdefault("para", []).append((k, n))
            elif l.strip():
                extra.append((cur, n, l[:160]))
    return R, extra


def section12():
    i = next(k for k, l in enumerate(LINES) if l.startswith("## 12. "))
    out = {}
    for n, l in enumerate(LINES[i:], i + 1):
        if n > i + 1 and l.startswith("## "):
            break
        if re.match(r"^\| (UN|DH|SE|DD)-\d\d \|", l):
            c = [x.strip().replace("\\|", "|") for x in re.split(r"(?<!\\)\|", l)[1:-1]]
            assert len(c) == 7, (n, len(c))
            out[c[0]] = dict(line=n, comp=c[1], finding=c[2], result=c[3], cat=c[4], owner=c[5], rama=c[6])
    return out
