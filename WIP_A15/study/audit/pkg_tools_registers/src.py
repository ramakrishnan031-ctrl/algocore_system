"""src.py : the sources of the A15 step-8 register change, read by program (A15 AUDIT as committed at 54021b64, final issue sheet, Rama's answers and confirmation)."""
import re
AUDIT = "/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/A15_AUDIT_2026-12-27.md"
P = "/mnt/project-files/a15/issue_sheet/"
rd = lambda p: open(p, encoding="utf-8-sig").read().replace("\r\n", "\n")
ws = lambda s: " ".join(s.split())
LINES = rd(AUDIT).split("\n")
SHEET = rd(P + "final/A15_COMBINED_ISSUE_SHEET_FINAL_2026-12-27.txt")
ANSW = rd(P + "answers/CHATGPT_A15_RAMA_ANSWERS_ALL_OPEN_AND_PHASE2_RECOMMENDATIONS_2026-12-27.txt")
CONF = rd(P + "answers/CHATGPT_A15_ANSWER_READBACK_CONFIRMATION_2026-12-27.txt")
WORDS = rd(P + "answers/RAMA_WORDS_IN_CHATGPT_CHAT_2026-12-27.txt")
FIELDS = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path", "Actual behaviour", "Evidence",
          "Result and classification", "Severity or impact", "Owner", "Cross-reference"]
R, cur, sec = {}, None, None
for n, l in enumerate(LINES, 1):
    if m := re.match(r"### (\d+\.\d+) ", l): sec = m[1]
    if m := re.match(r"#### ([A-Z]{2}-\d\d) — (.*) \(([^()]*(?:\(provisional\))?[^()]*)\)$", l):
        cur = m[1]; assert cur not in R; R[cur] = dict(title=m[2], result=m[3], line=n, sec=sec, f={}); continue
    if l.startswith("#"): cur = None
    if cur and l.strip():
        f = re.match(r"- \*\*(.+?):\*\* (.*)$", l); assert f, (n, l[:80]); R[cur]["f"][f[1]] = (n, f[2].strip())
assert all(list(r["f"]) == FIELDS for r in R.values()) and len(R) == 42
for l in LINES:                                                   # section 18, the register proposal
    if m := re.match(r"\| A15 ([A-Z]{2}-\d\d) \|", l):
        c = [x.strip() for x in re.split(r"(?<!\\)\|", l)[1:-1]]; r = R[m[1]]
        r["comp"], r["res18"] = c[1], c[3]; assert c[2] == r["title"] and c[5] == r["f"]["Owner"][1], m[1]
assert all("comp" in r for r in R.values())
ISS = [i for i in R if R[i]["result"].startswith("ISSUE")]; UNK = [i for i in R if R[i]["result"].startswith("UNKNOWN")]
GT = {m[1]: m[2] for m in re.finditer(r"(?m)^  (G\d)  (.*): \d findings$", SHEET)}
GI = {}
for g in GT:
    b = SHEET[SHEET.index(f"\n{g} - "):SHEET.index(f"Your treatment for {g} ")]
    GI[g] = re.findall(r"(?m)^\s*(?:- )?([A-Z]{2}-\d\d)\b(?=[ :.])", b)
SEC2 = ANSW[ANSW.index("2. CHATGPT'S FUTURE"):ANSW.index("3. RECOMMENDATIONS RELATED")]
SEC3 = ANSW[ANSW.index("3. RECOMMENDATIONS RELATED"):ANSW.index("4. REQUIRED HANDLING")]
REC = {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(G\d) — [^\n]*\n(.*?)\n\n", SEC2)}
REC |= {m[1]: ws(m[2]) for m in re.finditer(r"(?ms)^(L-\d|KD-1|R-1) \([^\n]*\):\n(.*?)\n\n", SEC3)}
S3 = SHEET[SHEET.index("3. FOUR LABELS"):SHEET.index("4. ONE CONTESTED LABEL")]
LAB = {}
for m in re.finditer(r"(?ms)^(L-\d)   ([A-Z]{2}-\d\d) \((G\d)\)[^\n]*\n(.*?)For the label: (.*?)Against it: (.*?)Your answer", S3):
    LAB[m[1]] = dict(rec=m[2], g=m[3], text=ws(m[4]), pro=ws(m[5]), con=ws(m[6]))
K = SHEET[SHEET.index("4. ONE CONTESTED LABEL"):SHEET.index("5. ONE POINT")]
KD = dict(ex=ws(re.search(r"(?s)(Example \(invented\).*?)\n\n", K)[1]), r1=ws(re.search(r"(?s)Reading 1 \(no label\): (.*?)Reading 2", K)[1]), r2=ws(re.search(r"(?s)Reading 2 \(label\): (.*?)OPEN means", K)[1]))
IC = {}
for l in LINES:
    if m := re.match(r"\| (IC-\d\d) \| (.*) \| (.*) \|$", l): IC[m[1]] = (m[2], re.match(r"[A-Z]{2}-\d\d", m[3])[0], m[3])
INH = re.findall(r"A\d\d-\d\d(?!\d)", SHEET[SHEET.index("not asked again: "):SHEET.index("A09-Q-07 (the caps")])
def q(t, src):
    assert t in ws(src), t
    return t
if __name__ == "__main__":
    print(len(ISS), UNK, GI, {k: len(v) for k, v in REC.items()}, LAB, KD, IC, len(INH), sep="\n")
