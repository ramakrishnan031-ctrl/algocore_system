"""closure_request.py CFG : ChatGPT's review request for the A14 closure commit (2 files). Run after closure/tools/build_package.sh CFG."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
C = runpy.run_path(sys.argv[1]); K = W + "closure/package/"; O = OUTROOT + "closure_package/"
ISO, BASE, APP = C["ISO"], C["BASE"], C["APP"]; B8, A8 = BASE[:8], APP[:8]; DAY, HM = now(); D = f"A14_CLOSURE_EXACT_DIFF_{ISO}.diff"
chk, reh, val = rd(K + "check.txt").rstrip(), rd(K + "rehearsal.txt"), rd(K + "validator.txt").rstrip()
assert C["PV_CONFIRMED"] is True or os.environ.get("A14_TEST"), "PUSH VERIFIED of the two commits is not recorded yet"
assert DAY == C["DAY"], "the closure day in CFG is not today"
assert chk.endswith("21 PASS, 0 FAIL") and reh.count("RESULT: PASS") == 2 and val.endswith("RESULT: PASS (0 failed)") and "FINDINGS 0" in rd(K + "scan.txt")
t = f"""A14 CLOSURE COMMIT - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: your PUSH VERIFIED of the A14 approval commit {A8} and of the A06 note commit {B8} ({C['APPPV']}).
Nothing of this change is committed. It is committed only after your PASS and Rama's approval, which Rama is asked for separately.

READING NOTE: the diff has four long lines, because each register field is one line. Your view may cut them. Each changed line is
given in section 3 as the words removed and the words added; everything else in the four lines is unchanged.

1. FILE (with this request, two files)
{sha(K + D)}  {D}
   from main {BASE}; 1 file, 4 lines changed: the Topic Completion Register, 184th version.
   Tree after the commit: {rd(K + 'tree.txt').split()[1]}
   Register after the change: {sha(K + 'built/TOPIC_COMPLETION_REGISTER_2026-11-04.md')}

2. WHAT CHANGES (A14's entry and the register's revision history only)
- Status: CLOSED, on {ISO}, by the closure commit, with A14-01 to A14-04, the five UNKNOWN / NOT ESTABLISHED records and the eleven
  conflicts still visible, unresolved and carried forward; closing resolves none of them. It names your verification of {A8}, the
  separate commit of the A06 note ({B8}) and its verification, and says that the closure is complete when you have verified the
  pushed closure commit and that A15 may start only after that, on Rama's instruction. The earlier history stays; two sentences that
  the closure makes out of date are brought up to date.
- Publication reference: the approved record at commit {A8}, verified by ChatGPT.
- Closure date: {ISO}, with everything that stays open named.
- Revision history: the 184th version is added; the earlier text is unchanged.
Not changed: every other topic and file; every finding, result, owner, treatment, issue status and count. The RECONCILED TOPIC RECORD's
section 23 stays as approved: it gives the position at the approval, and this register holds the topic's status, as for A20.

3. THE EXACT WORDS (made by program from the reviewed base and the built file; line breaks only for reading)
@@WORDS@@
4. CHECKS ON THE EXACT TREE
- Project validator: 95 checks, PASS, 0 failed. Identifier scan: 0 findings.
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS. This was not the real commit or push.
- Claude's check of the change (it does not use the builder's code):
{chk}

5. COMMIT MESSAGE (verbatim, between the lines; sha256 {sha(K + 'MESSAGE.txt')})
{LINE}
{rd(K + 'MESSAGE.txt')}{LINE}
"Reviewed by ChatGPT (PASS); Rama's go-ahead given" becomes true only with your PASS and Rama's approval; without both, no commit is made.

6. THE CLOSURE CONDITIONS, CHECKED AT THIS STEP
Document 05, section 11.2:
- Every issue raised and discussed with Rama, and Rama agrees that each unresolved one stays open: step 8, 26-Dec-2026 (all four answered
  OPEN, read-back confirmed); the closure with them agreed by Rama on 26-Dec-2026 (D-75, P2).
- Each recorded OPEN in the Open Issues Register with question, impact, evidence, owner and next action, and shown in the record:
  A14-01 to A14-04, each with these fields at {B8}; the record's section 19. The eleven conflicts are not separate issues for this
  condition (Rama's decision on R-1, D-75); each stays recorded with its finding (the record, section 13).
- The Topic Completion Register lists them: A14's field "Open issues", unchanged by this diff.
- Evidence and coverage otherwise complete: 8 of 8 files read in full, 97 records; what is missing is evidence of the machine, the
  mailbox and the channel, which the baseline does not hold (the five UNKNOWN records); no gap is bypassed or hidden.
Document 04, section 11: met as the record's section 23.1 lists; its two rows that were still to come are met by your PUSH VERIFIED
of {A8} and by this change of the topic status.

7. ANSWER ASKED FOR
PASS or NOT PASS for the closure diff and the commit message, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's approval, Claude commits exactly this diff, pushes main, checks it from a fresh clone and sends the post-push
report for your PUSH VERIFIED. Then your Sources are refreshed. A15 does not start before that PUSH VERIFIED and Rama's instruction.
END
"""
import textwrap
wr = lambda s: "\n".join(textwrap.wrap(s, 128, initial_indent="    ", subsequent_indent="    ", break_long_words=False, break_on_hyphens=False))
P = REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"; o = show(C["REPO"], BASE, P).decode().split("\n"); nw = rd(K + "built/TOPIC_COMPLETION_REGISTER_2026-11-04.md").split("\n")
import difflib
out = []; ch = [i for i in range(len(o)) if o[i] != nw[i]]; assert len(o) == len(nw) and len(ch) == 4
for i in ch:
    x, y = o[i], nw[i]; name = "Revision history" if i == 4 else x.split(" | ")[0].strip("| ")
    out.append(f"Line {i+1}, {name}:")
    if i == 4: assert y.startswith(x); out.append("  added at the end:\n" + wr(y[len(x):].strip()))
    else:   # by sentence; the parts are put together again and compared with the built line
        sp = lambda s: [q for q in re.findall(r".*?(?:(?<=[.;:])(?= )|$)", s) if q]
        A, B = sp(x), sp(y); assert "".join(A) == x and "".join(B) == y; z = ""
        for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
            r, ad = "".join(A[a1:a2]), "".join(B[b1:b2]); z += r if op == "equal" else ad
            if op == "equal": continue
            if r: out.append("  removed:\n" + wr(r.strip()))
            if ad: out.append(("  in its place:\n" if r else "  added after the unchanged words \"..." + "".join(A[:a1])[-60:].strip() + "\":\n") + wr(ad.strip()))
        assert z == y, name
    out.append("")
t = t.replace("@@WORDS@@", "\n".join(out))
os.makedirs(O, exist_ok=True); shutil.copy(K + D, O + D); write(O + f"A14_CLOSURE_COMMIT_REVIEW_REQUEST_{ISO}.txt", t)
