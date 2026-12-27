"""make_review.py HH:MM : the three files for ChatGPT's exact-diff review."""
import sys, hashlib, re
C = "/home/user/a15/regpkg/"; P = C + "package/"; O = C + "review/"; HM = sys.argv[1]
import os; os.makedirs(O, exist_ok=True)
rd = lambda p: open(p, encoding="utf-8").read(); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
V = dict(l.split("=") for l in rd(C + "vars.sh").split())
FS = ("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md")
D, N, Q = "A15_REGISTERS_EXACT_DIFF_FROM_54021b64_2026-12-27.txt", "A15_REGISTERS_NEW_TEXT_READING_COPY_2026-12-27.md", "A15_REGISTERS_REVIEW_REQUEST_2026-12-27.txt"
d = rd(P + D); open(O + D, "w", encoding="utf-8").write(d); assert sha(O + D) == V["DSHA"]
def span(x, y):
    i = 0
    while i < min(len(x), len(y)) and x[i] == y[i]: i += 1
    while i and x[i - 1] != " ": i -= 1
    k = 0
    while k < min(len(x), len(y)) - i and x[-1 - k] == y[-1 - k]: k += 1
    while k and x[len(x) - k] != " ": k -= 1
    assert x[:i] + x[i:len(x) - k] + x[len(x) - k:] == x and y == x[:i] + y[i:len(y) - k] + x[len(x) - k:]
    return x[i:len(x) - k].strip(), y[i:len(y) - k].strip()
out = ["# READING COPY OF THE NEW TEXT (not a repository file)", "", "The same new text as in the exact diff, without the long unchanged parts of old lines. The exact diff governs. Order: Topic Completion Register, Open Issues Register, Audit Findings Register.", ""]
def two(f):
    return rd(P + "base/" + f).split("\n"), rd(P + "built/" + f).split("\n")
b, n = two(FS[2]); ch = [k for k in range(len(b)) if b[k] != n[k]]; assert len(b) == len(n) and len(ch) == 6
out += [f"## FILE 1: {FS[2]}", "", "Six lines change: the revision history and five fields of the A15 entry.", ""]
for k in ch:
    r, w = span(b[k], n[k]); assert "-" + b[k] in d and "+" + n[k] in d
    out += [f"**Line {k+1}, {'Revision history' if k == 4 else b[k].split(' | ')[0].strip('| ')}.** Removed: " + (f"\"{r}\"" if r else "nothing") + ".", "", f"{'In its place' if r else 'Added'}: \"{w}\"", ""]
for no, f in ((2, FS[1]), (3, FS[0])):
    b, n = two(f); sec = n[len(b):-1]; assert all("+" + l in d for l in sec) and n[4].startswith(b[4])
    out += [f"## FILE {no}: {f}", "", "**Line 5, revision history.** Added at its end:", "", n[4][len(b[4]):].strip(), "", f"**After the last line of the file** (line {len(b) - 1}) an empty line and this section are added:", ""] + sec + [""]
open(O + N, "w", encoding="utf-8").write("\n".join(out + ["END OF THE READING COPY", ""]))
chk = rd(P + "check.txt"); assert chk.strip().endswith(" 0 FAIL"); np = chk.strip().split("\n")[-1].split()[0]
val = rd(P + "validator.txt"); assert "CHECKS RUN: 95" in val and "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in rd(P + "scan.txt")
reh = rd(P + "rehearsal.txt"); assert reh.count("RESULT: PASS") == 2 and "FAIL" not in reh
def dim(f):
    t = rd(O + f); L = t.rstrip("\n").split("\n"); return f"{len(t):,} characters; {len(L):,} lines; last line: {L[-1][:50]}{'...' if len(L[-1]) > 50 else ''}"
msg = rd(P + "MESSAGE.txt")
req = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15, STEP 8: THE REGISTER CHANGE WITH RAMA'S CONFIRMED ANSWERS - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW
Date: 27-Dec-2026, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your confirmation file of today ("prepare the exact proposed register diff for ChatGPT's review") and D-76 (M4).
Nothing is committed or pushed; main stands at {V['BASE']}.

1. FILES (three with this one; SHA-256; reading note)
{V['DSHA']}  {D}
    the complete exact diff, 3 files modified ({dim(D)})
{sha(O + N)}  {N}
    the new text of all three registers, easier to read than the diff
    ({dim(N)})
Your first view of a long text file can stop at about 12,000 characters. Please read both to the last line given above; if a
file cannot be read to its end, say so and Claude splits it.
The three registers, before (main 54021b64) and after:
""" + "".join(f"{sha(P + 'base/' + f)}  {f}\n{sha(P + 'built/' + f)}  after\n" for f in FS) + f"""Git tree after the commit: {V['TREE']}

2. WHAT THE CHANGE RECORDS
- G1 to G7: T3, no exception. All 35 findings have the status "OPEN QUESTION (T3: treatment OPEN, to be decided in Phase 2)".
  No treatment is called agreed or carried forward anywhere in the new text.
- L-1 to L-4: OPEN, the labels stay provisional. KD-1: OPEN, neither reading chosen. R-1: OPEN, no decision on separate entries.
- Your recommendations stand word for word, in the wording of your answers file, marked as inputs for Phase 2 consideration
  only, NOT APPROVED. They stand only in the Open Issues Register, at the end of each entry, apart from the findings.
- The seven UNKNOWN / NOT ESTABLISHED items have no treatment. The 31 inherited entries and A09-Q-07 are not changed.

3. THE THREE REGISTERS
- Audit Findings Register, 91st version: one sentence in the revision history and the new section A15 with 42 rows (35 ISSUE, 7
  UNKNOWN). The AUDIT's words stand in full, each cell with its AUDIT line, as in the A14 section.
- Open Issues Register, 100th version: one sentence in the revision history and the new section A15 with 13 entries:
  A15-01 to A15-07 the treatments of G1 to G7; A15-08 to A15-11 the labels L-1 to L-4; A15-12 KD-1; A15-13 R-1.
- Topic Completion Register, 190th version: the revision history and five fields of A15 (Status, STUDY, AUDIT, Issues raised with
  Rama, Open issues). It also records your PUSH VERIFIED of 54021b64. A15 stays IN PROGRESS; M5 is not started.
- No Decision Register entry: nothing is closed and no rule is made. Rama's later decisions go there (D-13).

4. POINTS FOR YOUR VIEW
P-1. R-1 has an entry of its own, A15-13. For A14 it had none, because Rama decided it before the topic closed. For A15 it waits
     for Phase 2, so it has to stay visible after closure (Document 05, sections 11.2 and 11.3). The entry is for the question
     only: it makes no entry for a conflict and rules none out. If you prefer A14's way, Claude takes it out.
P-2. The two sides of each conflict stand in the entry of its finding's group (for example IC-01 in A15-02), so they are visible in
     the register without a decision on R-1.
P-3. In the Audit Findings Register the cell "Component" gives the examined unit, as in the AUDIT's section 18 that you
     reviewed; the files stand in the cell "Code path".

5. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(P + 'MESSAGE.txt')})
----------------------------------------------------------------------
{msg}----------------------------------------------------------------------

6. CHECKS ON THE EXACT TREE {V['TREE'][:8]}
- Project validator: 95 checks, PASS (0 failed). Identifier scan of the five registers: 0 findings.
- Claude's own check, which reads the AUDIT, the sheet and the answers itself and does not use the builder's code: {np} of {np} PASS.
  Four deliberate errors put into copies were each found by it. No helper was used.
- The commit and the post-push checks were rehearsed on a throwaway local copy: all steps PASS. The real repository was not touched.
The list of Claude's own check:
""" + "".join("  " + l + "\n" for l in chk.strip().split("\n")) + """
7. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's separate approval Claude commits exactly this diff, checks the push from a fresh clone and reports. Then M5:
the RECONCILED TOPIC RECORD, which shows every point above as OPEN.
No change to ChatGPT's Sources at this step.

END
"""
assert "/home/" not in req and "{" not in req
open(O + Q, "w", encoding="utf-8").write(req)
for f in (Q, D, N): print(sha(O + f)[:12], dim(f), f)
