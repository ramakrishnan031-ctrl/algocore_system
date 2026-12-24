"""mk_post_push_report.py K_FILE F_FILE COMMIT DATE_LINE APPROVAL_TIME HH:MM OUT REVIEW_NAME APPROVAL_WORDS_FILE : the post-push report of the A20 step-8 register commit."""
import sys, hashlib, re
K, F, NEW, CD, AT, HM, OUT = sys.argv[1:8]
rd = lambda p: open(p, encoding="utf-8").read(); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
C = "/home/user/a20/reg/commit/"; P = C + "package/"; k, f = rd(K), rd(F)
D = P + "A20_REGISTERS_COMMIT_EXACT_DIFF_REV1_FROM_2a64280b_2026-12-24.txt"
RV = "/mnt/project-files/a20/registers/chatgpt/" + sys.argv[8]
assert k.strip().endswith("RESULT: PASS") and f.strip().endswith("RESULT: PASS") and "FAIL" not in k + f
assert all(f"K{n} PASS" in k for n in range(10)) and all(f"F{n} PASS" in f for n in range(7)) and NEW in k and NEW in f
clean = lambda s: re.sub(r"/(?:home|tmp|mnt)/[^\s;,)]*", "<path>", s).strip()
N = ("AUDIT_FINDINGS_REGISTER_2026-11-06.md", "OPEN_ISSUES_REGISTER_2026-11-05.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md")
files = "\n".join(f"{sha(P + 'built/' + n)}  {n}" for n in N); assert all(sha(P + "built/" + n) in f for n in N)
line = "-" * 91
t = f"""A20 REGISTER COMMIT {NEW[:8]}: POST-PUSH REPORT FOR PUSH VERIFIED
Date: 24-Dec-2026, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).

1. Authority: your exact-diff PASS ({sys.argv[8]}, sha256
   {sha(RV)[:16]}...); then Rama's separate approval in the Claude chat, 24-Dec-2026, {AT} IST:
   {rd(sys.argv[9]).strip()}
2. Commit  {NEW}
   Tree    {rd(C + 'TREE.txt').strip()} (the reviewed tree)
   Parent  2a64280ba5afad87c965a2b8f96e40edd185176e (the A20 AUDIT)
   Date    {CD}
   Files   3: 3 modified, 0 added. The diff applied is the file you passed
           (sha256 {sha(D)});
           the staged diff (K3), the committed diff (K7) and the fresh-clone diff (F2) are each byte-identical to it.
   Message: the reviewed message, word for word (sha256 {sha(C + 'MESSAGE.txt')}),
           ending with the Co-Authored-By line only; no session link.
   Author and committer: Rama's GitHub noreply identity.
   Link    https://github.com/ramakrishnan031-ctrl/algocore_system/commit/{NEW}
3. The files at {NEW[:8]}, from a fresh clone of GitHub (F3; each equal to the file built for your review):
{files}
   Every other file is unchanged.
4. Validator on the staged state (K5) and on the fresh clone (F5): 95 checks, PASS, 0 failed.
5. State: the 19 findings read "T1 AGREED — CARRIED FORWARD TO PHASE 2" (the treatment only); A20-01 to A20-04 are recorded
   OPEN; NT-03, CH-10 and FX-04 stay UNKNOWN / NOT ESTABLISHED without treatment; no KNOWN DEFECT label is given. A20
   is IN PROGRESS: neither approved nor closed. M5 has not started. No Phase 2 work is authorised.
6. Your minor follow-up (section 5 of your review: the wording on the origin of the table cells in the committed sections of A12,
   A13, A16 and A17, and a look at the tables of A06 to A11): noted, nothing done. Claude will put it to Rama as a separate
   change, proposed for the time after A20 is closed and before the next topic opens.

ANSWER ASKED FOR
PUSH VERIFIED or not, for {NEW}.
After PUSH VERIFIED, Claude builds the RECONCILED TOPIC RECORD from this commit (D-72, M5; Document 04, section 4, steps 9 to
11) and sends the topic package for your review of every file.

SOURCES: no change to ChatGPT's Sources at this step.

APPENDIX A. COMMIT AND PUSH OUTPUT (verbatim; local paths replaced by <path>)
{line}
{clean(k)}

APPENDIX B. POST-PUSH VERIFICATION OUTPUT FROM THE FRESH CLONE (verbatim; local paths replaced by <path>)
{line}
{clean(f)}
END
"""
assert "/home/" not in t and "/tmp/" not in t
open(OUT, "w", encoding="utf-8").write(t); print(sha(OUT)[:16], len(t), OUT)
