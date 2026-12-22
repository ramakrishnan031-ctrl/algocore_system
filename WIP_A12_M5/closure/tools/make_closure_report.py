"""A12 closure post-push report for ChatGPT. Usage: python3 -I -B make_closure_report.py HH:MM OUT_DIR"""
import hashlib, os, re, sys
C = "/home/user/a12_work/m5/closure/"
HM, O = sys.argv[1], sys.argv[2]
os.makedirs(O, exist_ok=True)
rd = lambda p: open(p, encoding="utf-8").read().rstrip("\n")
com, post = rd(C + "run/commit_run.txt"), rd(C + "run/post_push_run.txt")
assert com.endswith("RESULT: PASS") and post.endswith("RESULT: PASS") and "FAIL" not in com + post
assert all(f"K{i} PASS" in com for i in range(10)) and all(f"F{i} PASS" in post for i in range(7))
N = "c6945056564d0776865d7ec4999f1a7f5462bef9"
assert N in com and N in post
line = "-" * 91
t = f"""A12 CLOSURE COMMIT c6945056: POST-PUSH REPORT FOR PUSH VERIFIED
Date: 22-Dec-2026, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).

1. Authority: your PUSH VERIFIED of 199eef5d and PASS for the closure diff and message
   (CHATGPT_A12_PUSH_VERIFIED_AND_CLOSURE_DIFF_PASS_2026-12-22.txt, received 15:57 IST), then Rama's separate go-ahead: Rama chose
   "Yes, close A12 after ChatGPT's PASS" on the closure card on 22-Dec-2026, 16:03 IST, before the commit.
2. Commit  {N}
   Tree    5b330d8f81381c8e9610b6af15552f3f376da124 (the reviewed tree)
   Parent  199eef5dec27c329360899e38cd700f1c0756614
   Date    Tue, 22 Dec 2026 16:03:42 +0530
   File    1 modified, 4 lines: TOPIC_COMPLETION_REGISTER_2026-11-04.md (154th version),
           sha256 faf60e2f32199d21f867ff5c7df2a760da2ebfb71fe6148966840a16d626143c
   The diff applied is the file you passed (sha256 dda88a489ed6cac36809d996de01b9b3c6cbe80e25b28ddbcdbd86d49051ee68); the staged diff
   (K3), the committed diff (K7) and the fresh-clone diff (F2) are each byte-identical to it.
   Message: the reviewed message, word for word (sha256 a8fcba93cd70a5853257609d2beb2da0fae4e448ded1e78d3f64f3a0aea35277), ending with
   the Co-Authored-By line only; no session link. Author and committer: Rama's GitHub noreply identity.
3. Unchanged at c6945056: the Decision Register (46th version), the Open Issues Register (89th), the Audit Findings Register (80th),
   the A12 topic folder and every other file.
4. Validator on the staged state (K5) and on the fresh clone (F5): 95 checks, PASS, 0 failed.
5. A12 is CLOSED in the Topic Completion Register. A12-01 to A12-15 and the five UNKNOWN / NOT ESTABLISHED records stay open and
   visible; the 13 Phase 2 considerations are carried forward, not approved. No Phase 2 work is authorised. A13 is not opened.

ANSWER ASKED FOR
PUSH VERIFIED or not, for {N}.
After it, Claude sends Rama the refresh of your Sources: 7 files replaced one for one by copies at c6945056 (the four registers, the
A12 STUDY, the A12 AUDIT with its intent sources, and the A01 to A12 reconciled records combined). The count stays at 25.

APPENDIX A. COMMIT AND PUSH OUTPUT (verbatim)
{line}
{com}

APPENDIX B. POST-PUSH VERIFICATION OUTPUT FROM THE FRESH CLONE (verbatim)
{line}
{post}
END
"""
assert not re.search(r"/(home|tmp|mnt)/", t)
q = os.path.join(O, "A12_CLOSURE_POST_PUSH_REPORT_2026-12-22.txt")
open(q, "w", encoding="utf-8").write(t)
print(hashlib.sha256(open(q, "rb").read()).hexdigest(), t.count("\n"))
