"""Post-push report of the A13 approval commit. arg: IST time HH:MM"""
import hashlib, re, sys, os
A="/home/user/a13_work/m5/approval/"; O="/mnt/project-files/a13/m5/approval_report/"; os.makedirs(O,exist_ok=True)
rd=lambda p: open(p,encoding="utf-8").read().rstrip("\n"); sha=lambda p: hashlib.sha256(open(p,"rb").read()).hexdigest()
post=rd(A+"out/post.log"); com=rd(A+"out/commit.log")
assert "\nRESULT: PASS" in com and "\nRESULT: PASS" in post and not re.search(r"\bFAIL(ED)?\b",com+post)
fl=re.findall(r"F3 file: (\S+)  ([0-9a-f]{64})",post); assert len(fl)==13
for n,h in fl: assert sha(A+"package/built/"+n.split("/")[-1])==h,n
files="\n".join(f"{h}  {n}" for n,h in fl); line="-"*91
d=sha(A+"package/A13_APPROVAL_COMMIT_EXACT_DIFF_2026-12-23.diff"); m=sha(A+"package/COMMIT_MESSAGE_A13_APPROVAL.txt")
rv="/mnt/project-files/a13/m5/chatgpt/CHATGPT_A13_APPROVAL_COMMIT_EXACT_DIFF_REVIEW_PASS_2026-12-23.txt"
t=f"""A13 APPROVAL COMMIT 4aca1633: POST-PUSH REPORT, FOR CHATGPT'S PUSH VERIFIED
Date: 23-Dec-2026, {sys.argv[1]} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).

1. Authority: Rama's approval in the Claude chat, 23-Dec-2026, 09:54 IST ("Option A — Approve with (a) for both P1 and P2."; the option
   covered commit and push once you pass the exact changes); your exact-diff PASS of Revision 1 (sha256 {sha(rv)[:16]}...)
   reached Claude at 10:11 IST.
2. Commit  4aca1633c1cf73884a96c70065b9fb2d04736209
   Tree    2c876e5c0e810265685a31a21950a731be9d4bad (the reviewed tree)
   Parent  0feddade8b6707a0acc054424549c3f8cc2d2589
   Date    Wed, 23 Dec 2026 10:12:03 +0530
   Files   13: 12 modified, 1 added. The diff applied is the file you passed
           (sha256 {d});
           the staged diff (K3), the committed diff (K7) and the fresh-clone diff (F2) are each byte-identical to it.
   Message: the reviewed message, word for word (sha256 {m}),
           ending with the Co-Authored-By line only; no session link.
   Author and committer: Rama's GitHub noreply identity, as in 0feddade.
3. The 13 files at 4aca1633, from a fresh clone of GitHub (F3; each equal to the file built for your review):
{files}
   Every other file is unchanged.
4. Validator on the staged state (K5) and on the fresh clone (F5): 95 checks, PASS, 0 failed.
5. State: A13 is APPROVED BY RAMA, not closed (Topic Completion Register: "Closure date | Not closed."). A13-01 to A13-06 stay open;
   KE-19, BK-10 and RV-16 stay UNKNOWN / NOT ESTABLISHED. A14 is not opened; no Phase 2 work is authorised.

ANSWER ASKED FOR
PUSH VERIFIED or not, for 4aca1633. After PUSH VERIFIED, Claude submits the separate closure change (Topic Completion Register only,
160th version) for your exact-diff review, in the order you gave. It is not committed before your PASS and Rama's approval.

APPENDIX A. COMMIT AND PUSH OUTPUT (verbatim; local paths replaced by <path>)
{line}
{com}

APPENDIX B. POST-PUSH VERIFICATION OUTPUT FROM THE FRESH CLONE (verbatim; local paths replaced by <path>)
{line}
{post}
END
"""
t=re.sub(r"/(?:home|tmp|mnt)/[^\s:]*","<path>",t)
Q="A13_APPROVAL_POST_PUSH_REPORT_2026-12-23.txt"
open(O+Q,"w",encoding="utf-8").write(t); print(sha(O+Q)[:8],t.count("\n"))
