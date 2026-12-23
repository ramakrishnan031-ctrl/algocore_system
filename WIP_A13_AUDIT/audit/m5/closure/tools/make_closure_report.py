"""A13 closure post-push report for ChatGPT. arg: IST HH:MM"""
import hashlib, os, re, sys
C="/home/user/a13_work/m5/closure/"; O="/mnt/project-files/a13/m5/closure_report/"; os.makedirs(O,exist_ok=True)
rd=lambda p: open(p,encoding="utf-8").read().rstrip("\n"); sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
com,post=rd(C+"out/commit.log"),rd(C+"out/post.log"); N="e4227f877f3121a7b8ba1b6d9f8cbb7f1799e0a8"
assert com.endswith("RESULT: PASS") and post.endswith("RESULT: PASS") and not re.search(r"\bFAIL(ED)?\b",com+post)
assert all(f"K{i} PASS" in com for i in range(10)) and all(f"F{i} PASS" in post for i in range(7)) and N in com and N in post
D=sha(C+"package/A13_CLOSURE_EXACT_DIFF_2026-12-23.diff"); M=sha(C+"package/COMMIT_MESSAGE_A13_CLOSURE.txt"); T=sha(C+"package/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md"); assert T in post
line="-"*91
t=f"""A13 CLOSURE COMMIT e4227f87: POST-PUSH REPORT FOR PUSH VERIFIED
Date: 23-Dec-2026, {sys.argv[1]} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).

1. Authority: your PUSH VERIFIED of 4aca1633; your PASS for the closure diff and message
   (CHATGPT_A13_CLOSURE_DIFF_REVIEW_PASS_2026-12-23.txt); then Rama's separate approval: "Option A", sent to Claude together with your
   PASS on 23-Dec-2026, 10:20 IST, before the commit. Option A is the first option of Claude's closure card, "Yes, close A13 after
   ChatGPT's PASS".
2. Commit  {N}
   Tree    3ebd14aff638c5c17e6f9b28314fc3f6a11602da (the reviewed tree)
   Parent  4aca1633c1cf73884a96c70065b9fb2d04736209
   Date    Wed, 23 Dec 2026 10:21:14 +0530
   File    1 modified, 4 lines: TOPIC_COMPLETION_REGISTER_2026-11-04.md (160th version),
           sha256 {T}
   The diff applied is the file you passed (sha256 {D});
   the staged diff (K3), the committed diff (K7) and the fresh-clone diff (F2) are each byte-identical to it.
   Message: the reviewed message, word for word (sha256 {M}), ending
   with the Co-Authored-By line only; no session link. Author and committer: Rama's GitHub noreply identity.
3. Unchanged at e4227f87: the Decision Register (48th version), the Open Issues Register (91st), the Audit Findings Register (82nd), the
   A13 topic folder and every other file.
4. Validator on the staged state (K5) and on the fresh clone (F5): 95 checks, PASS, 0 failed.
5. The Topic Completion Register records A13 as CLOSED by this commit; the closure is complete with your PUSH VERIFIED. A13-01 to A13-06
   stay OPEN; KE-19, BK-10 and RV-16 stay UNKNOWN / NOT ESTABLISHED; the 14 Phase 2 considerations are carried forward, not approved.
   No Phase 2 work is authorised. A14 is not opened.

ANSWER ASKED FOR
PUSH VERIFIED or not, for {N}.
After it, Claude sends Rama the refresh of your Sources: 7 files replaced one for one by copies at e4227f87 (the four registers, the
A13 STUDY, the A13 AUDIT with its intent sources, and the A01 to A13 reconciled records combined). The count stays at 25. Nothing in
your Sources changes before that. A14 then waits for your opening direction and Rama's instruction.

APPENDIX A. COMMIT AND PUSH OUTPUT (verbatim)
{line}
{com}

APPENDIX B. POST-PUSH VERIFICATION OUTPUT FROM THE FRESH CLONE (verbatim)
{line}
{post}
END
"""
assert not re.search(r"/(home|tmp|mnt)/",t)
q=O+"A13_CLOSURE_POST_PUSH_REPORT_2026-12-23.txt"; open(q,"w",encoding="utf-8").write(t); print(sha(q),t.count("\n"))
