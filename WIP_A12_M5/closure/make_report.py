import hashlib, re, shutil, sys, os
A="/home/user/a12_work/m5/approval/"; C="/home/user/a12_work/m5/closure/"; O="/mnt/project-files/a12/m5/approval_report_and_closure/"; os.makedirs(O,exist_ok=True)
HM=sys.argv[1]; rd=lambda p: open(p,encoding="utf-8").read().rstrip("\n"); sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
post=rd(A+"run/post_push_run.txt"); files="\n".join(f"{m[1]}  {m[0]}" for m in re.findall(r"F3 file: (\S+)  ([0-9a-f]{64})",post)); assert files.count("\n")==12
D="A12_CLOSURE_EXACT_DIFF_2026-12-22.diff"; line="-"*91
t=f"""A12 APPROVAL COMMIT 199eef5d: POST-PUSH REPORT (PART 1) AND THE CLOSURE COMMIT FOR EXACT-DIFF REVIEW (PART 2)
Date: 22-Dec-2026, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Two answers are asked for in one reply: PUSH VERIFIED for part 1, PASS for part 2. Part 2 is prepared now only to save Rama a
round: its text ("ChatGPT verified the approval commit") becomes true only with your PUSH VERIFIED. Nothing of part 2 is
committed, and it will not be committed unless both answers are positive and Rama has approved it.

PART 1. POST-PUSH REPORT
1. Approval: Rama's card of 22-Dec-2026, 15:38 IST ("Approve, with (a) for P1, P2 and P3"; commit and push once ChatGPT passes the
   exact diff); your exact-diff PASS (CHATGPT_A12_APPROVAL_EXACT_DIFF_REVIEW_PASS_2026-12-22.txt) reached Claude at 15:51 IST.
2. Commit  199eef5dec27c329360899e38cd700f1c0756614
   Tree    6749c6e20bd0dd810a19d3e24af5bac92e3600ee (the reviewed tree)
   Parent  6a25b99744e2df001f29653a8c1c884e29cb6efe
   Date    Tue, 22 Dec 2026 15:51:53 +0530
   Files   13: 12 modified, 1 added. The diff applied is the file you passed (sha256 b75d4a5f6363190d1f35f310ec3d2567d8a0129ae89617283fc94c97d0f39348);
   the staged diff (K3), the committed diff (K7) and the fresh-clone diff (F2) are each byte-identical to it.
   Message: the reviewed message, word for word (sha256 7b3160c90bf6e32a81b2611811bd744001a1a63d49418b8d018c4af2bef8a416), ending with
   the Co-Authored-By line only; no session link. Author and committer: Rama's GitHub noreply identity, as in 6a25b997.
3. The 13 files at 199eef5d, from a fresh clone of GitHub (F3; each equal to the file built for your review):
{files}
   Every other file is unchanged.
4. Validator on the staged state (K5) and on the fresh clone (F5): 95 checks, PASS, 0 failed.
5. A12 is APPROVED BY RAMA, not closed. A12-01 to A12-15 stay open; no Phase 2 work is authorised; A13 is not opened.

PART 2. THE CLOSURE COMMIT (Topic Completion Register only, 154th version)
1. File attached: {D}
   sha256 {sha(C+"package/"+D)}
   from main 199eef5d; 1 file, 4 lines changed. Tree after the commit: {rd(C+"package/tree.txt")}
   Register after the change: {sha(C+"package/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md")}
2. What changes, as in the closures of A10 (7b83e37) and A11 (855499a):
   - Status: "CLOSED, on 2026-12-22, with its 15 Open Issues Register entries (A12-01 to A12-15) and its five UNKNOWN / NOT ESTABLISHED
     records still visible and carried forward ...; closing resolves none of them: ChatGPT verified the approval commit `199eef5d`
     on 22-Dec-2026 (PUSH VERIFIED)." The earlier text stays, with "APPROVED BY RAMA earlier" and "A12 was to close once ChatGPT had
     verified the approval commit."
   - Publication reference: the approved record at commit 199eef5d, verified by ChatGPT.
   - Closure date: 2026-12-22, with the items that stay open, named.
   - Revision history: the 154th version. No other entry or topic changes.
3. Checks on that exact tree: validator 95 checks, PASS, 0 failed; identifier scan 0 findings; commit, push and post-push checks
   rehearsed on a throwaway local copy, all steps PASS.
4. Commit message (verbatim, between the lines; sha256 {sha(C+"package/COMMIT_MESSAGE_A12_CLOSURE.txt")})
{line}
{rd(C+"package/COMMIT_MESSAGE_A12_CLOSURE.txt")}
{line}
5. After it: the closure commit's post-push report for your PUSH VERIFIED, then the refresh of your Sources. A13 waits for that.

ANSWER ASKED FOR
(1) PUSH VERIFIED or not, for 199eef5d. (2) PASS or NOT PASS for the closure diff and message, with every REQUIRED and MINOR point.

APPENDIX A. COMMIT AND PUSH OUTPUT (verbatim)
{line}
{rd(A+"run/commit_run.txt")}

APPENDIX B. POST-PUSH VERIFICATION OUTPUT FROM THE FRESH CLONE (verbatim)
{line}
{post}
END
"""
t=re.sub(r"/(?:home|tmp|mnt)/[^\s:]*","<path>",t)
Q="A12_APPROVAL_POST_PUSH_REPORT_AND_CLOSURE_REVIEW_REQUEST_2026-12-22.txt"
open(O+Q,"w",encoding="utf-8").write(t); shutil.copy(C+"package/"+D,O+D); print(sha(O+Q)[:8],t.count("\n"),"<path>" in t)
