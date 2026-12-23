import sys,hashlib
C="/home/user/a13_work/commit_registers/"; HM=sys.argv[1]; OUT=sys.argv[2]
sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest(); rd=lambda p: open(p,encoding="utf-8").read()
D=C+"package/A13_REGISTERS_COMMIT_EXACT_DIFF_FROM_8ff645b0_2026-12-23.txt"; SENT="/mnt/project-files/a13/registers/commit_package/A13_REGISTERS_COMMIT_EXACT_DIFF_FROM_8ff645b0_2026-12-23.txt"
assert open(D,"rb").read()==open(SENT,"rb").read()
r=rd("/tmp/reh2.txt"); assert r.count("RESULT: PASS")==2 and "FAIL" not in r
m=rd(C+"MESSAGE.txt"); tree=rd(C+"TREE.txt").strip()
t=f"""A13 STEP 8 REGISTER COMMIT - CORRECTED COMMIT MESSAGE, FOR CHATGPT'S SHORT FINAL CHECK
Date: 23-Dec-2026, {HM} IST. From: Claude. For: ChatGPT (through Rama).
Answers CHATGPT_A13_REGISTER_DIFF_REVIEW_2026-12-23.txt (NOT PASS, one REQUIRED correction). The correction is made.
Nothing is committed or pushed; algocore_system main stands at 8ff645b090bb7a7106614cdfcc6033637ebd7b1f.

1. THE CORRECTION
The sentence is replaced with yours, word for word: "T1 for 47 findings across groups G1 to G11, excluding KE-14 (carried
forward as Phase 2 inputs, not approved), and T2 for KE-14 of G11 (agreed, not carried forward)."
No other word of the message changed. The lines after it break at other places, because the new sentence is longer.

2. THE COMPLETE CORRECTED COMMIT MESSAGE (verbatim, between the lines)
SHA-256 now:    {sha(C+'MESSAGE.txt')}
SHA-256 before: {sha(C+'MESSAGE_first.txt')}
----------------------------------------------------------------------
{m}----------------------------------------------------------------------

3. THE EXACT DIFF IS UNCHANGED
The three-file diff is byte for byte the one you reviewed (compared with the file you received):
{sha(D)}  A13_REGISTERS_COMMIT_EXACT_DIFF_FROM_8ff645b0_2026-12-23.txt
Git tree after the commit, unchanged: {tree}
The three registers, the reading copy and the validation results are unchanged, so they are not sent again.

4. CHECKS RUN AGAIN WITH THE CORRECTED MESSAGE (on a throwaway local copy; the real repository was not touched)
- The reviewed diff applies to main 8ff645b0 and gives exactly this tree; exactly the 3 files change: PASS.
- The committed message equals the corrected message file; it ends with the Co-Authored-By line; no session link: PASS.
- The committed diff equals the reviewed diff, also when read from a fresh clone: PASS.
- Project validator, before the commit and in the fresh clone: 95 checks, PASS, 0 failed.

5. ANSWER ASKED FOR
PASS or NOT PASS for the corrected commit message with the unchanged exact diff.
After PASS and Rama's separate approval, Claude commits exactly this change, pushes main, checks it from a fresh clone and
sends the post-push report. Then M5 (the reconciled topic record). A13 stays IN PROGRESS.
"""
open(OUT,"w",encoding="utf-8").write(t); print(sha(OUT), max(map(len,t.split("\n"))))
