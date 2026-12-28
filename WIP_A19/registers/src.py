"""src.py : the sources of the A19 step-8 register change, read by program (A19 AUDIT as committed at d43b78f2, final issue sheet, Rama's answers, the correction of the read-back)."""
import re
AUDIT = "/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/A19_AUDIT_2026-12-28.md"
P = "/mnt/project-files/a19/issue_sheet/"
rd = lambda p: open(p, encoding="utf-8-sig").read().replace("\r\n", "\n")
ws = lambda s: " ".join(s.split())
LINES = rd(AUDIT).split("\n")
SHEET = rd(P + "final/A19_COMBINED_ISSUE_SHEET_FINAL_2026-12-28.txt")
ANSW = rd(P + "answers/A19_RAMA_ANSWERS_AND_CHATGPT_PHASE2_SUGGESTIONS_2026-12-28.txt")
CORR = rd(P + "answers/A19_READBACK_CORRECTION_R1_OPEN_2026-12-28.txt")
FIELDS = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path", "Actual behaviour", "Evidence",
          "Result and classification", "Severity or impact", "Owner", "Cross-reference"]
R, cur, sec, last = {}, None, None, None
for n, l in enumerate(LINES, 1):
    if m := re.match(r"### (\d+\.\d+) ", l): sec = m[1]
    if m := re.match(r"#### ([A-Z]{2}-\d\d) — (.*) \(((?:ISSUE|UNKNOWN / NOT ESTABLISHED)(?:[;,].*)?)\)$", l):
        cur = m[1]; assert cur not in R; R[cur] = dict(title=m[2], result=m[3], line=n, sec=sec, f={}); continue
    if l.startswith("#"): assert not re.match(r"#### [A-Z]{2}-\d\d", l), l; cur = None
    if cur and l.strip():
        if l.startswith("  - "):                                  # a lettered or listed part of the field above it
            a, b, t = R[cur]["f"][last]; assert b == n - 1; R[cur]["f"][last] = (a, n, t + " " + l[4:].strip()); continue
        f = re.match(r"- \*\*(.+?):\*\* (.*)$", l); assert f, (n, l[:80]); last = f[1]; R[cur]["f"][last] = (n, n, f[2].strip())
assert all(list(r["f"]) == FIELDS for r in R.values()) and len(R) == 57, [(i, list(r["f"])) for i, r in R.items() if list(r["f"]) != FIELDS]
for l in LINES:                                                   # section 16, the register proposal
    if m := re.match(r"\| A19 ([A-Z]{2}-\d\d) \|", l):
        c = [x.strip() for x in re.split(r"(?<!\\)\|", l)[1:-1]]; r = R[m[1]]
        r["comp"], r["res16"] = c[1], c[3]; assert c[2] == r["title"] and c[3] == r["result"] and c[5] == r["f"]["Owner"][2].rstrip(), (m[1], c)
assert all("comp" in r for r in R.values())
ISS = [i for i in R if R[i]["result"].startswith("ISSUE")]; UNK = [i for i in R if R[i]["result"].startswith("UNKNOWN")]
GT = {m[1]: m[2] for m in re.finditer(r"(?m)^  (G\d)  (.*): \d findings$", SHEET)}
GI = {}
for g in GT:
    b = SHEET[SHEET.index(f"\n{g} - "):SHEET.index(f"Your treatment for {g} ")]
    GI[g] = re.findall(r"(?m)^  ([A-Z]{2}-\d\d)  ", b)
SEC2 = ANSW[ANSW.index("2. CHATGPT SUGGESTIONS"):ANSW.index("3. CHATGPT PROCESS")]
SEC3 = ANSW[ANSW.index("3. CHATGPT PROCESS"):ANSW.index("4. ITEMS THAT REMAIN")]
REC = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(G\d) — [^\n]*\n(.*?)\n\n", SEC2)}
REC |= {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(R-\d):\n(.*?)\n\n", SEC3)}
S3 = SHEET[SHEET.index('3. NINETEEN LABELS'):SHEET.index("4. TWO POINTS")]
LAB = {}
for m in re.finditer(r"(?ms)^(L-\d+) +([A-Z]{2}-\d\d) \((G\d)\)(?:: ([^\n]*))?\n(.*?)For the label: (.*?)Against it: (.*?)Your answer", S3):
    LAB[m[1]] = dict(rec=m[2], g=m[3], part=m[4], text=ws(m[5]), pro=ws(m[6]), con=ws(m[7]))
IC = {}
for l in LINES:
    if m := re.match(r"\| (IC-\d\d) \| (.*) \| ([A-Z]{2}-\d\d) \|$", l): IC[m[1]] = (m[2], m[3])
INH = ["A03-11", "A03-46", "A04-06", "A04-28"]
def q(t, src):
    assert t in ws(src), t
    return t
if __name__ == "__main__":
    print(len(ISS), UNK, GI, {k: len(v) for k, v in REC.items()}, *LAB.items(), IC, sep="\n")
    print([ (i,k,v[:2]) for i,r in R.items() for k,v in r["f"].items() if v[0]!=v[1]])
