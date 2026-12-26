"""a06_request.py CFG : ChatGPT's review request for the separate A06 note (2 files). Run after a06/tools/build_a06.sh."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
C = runpy.run_path(sys.argv[1]); K = W + "a06/package/"; O = OUTROOT + "a06_note_package/"; os.makedirs(O, exist_ok=True); DAY, HM = now(); ISO = C["ISO"]
D = f"A06_CROSS_TOPIC_NOTE_EXACT_DIFF_{ISO}.diff"; F = "A06_RECONCILED_TOPIC_RECORD_2026-11-20.md"
P6 = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A06_SIGNAL_INTAKE_AND_WEBHOOK_LIFECYCLE/" + F
chk, reh, val = rd(K + "check.txt").rstrip(), rd(K + "rehearsal.txt"), rd(K + "validator.txt").rstrip()
assert re.search(r"\n9 PASS, 0 FAIL$", chk) and reh.count("RESULT: PASS") == 2 and val.endswith("RESULT: PASS (0 failed)") and "FINDINGS 0" in rd(K + "scan.txt") and rd(K + "alone.txt").startswith("same diff")
b = show(C["REPO"], C["BASE"], P6).decode(); n = rd(K + "built/" + F); bl, nl = b.split("\n"), n.split("\n")
note, hist = nl[127][len(bl[127]):].strip(), nl[4][len(bl[4]):].strip()
import textwrap; wrap = lambda s: "\n".join(textwrap.wrap(s, 126, initial_indent="    ", subsequent_indent="    ", break_long_words=False, break_on_hyphens=False))
t = f"""A06 CROSS-TOPIC NOTE (POINT R-2 OF A14) - REQUEST FOR CHATGPT'S EXACT-DIFF REVIEW (WITH THE COMMIT MESSAGE)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
This is REVIEW 2 OF 2: a documentation change of its own, separate from A14's approval commit (review 1 of 2), with its own verdict.
Basis: Rama's typed answer in the Claude chat, {C['DAY']}, {C['HHMM']} IST: "{C['WORDS'][1]}" and "{C['COND6']}"
The commit is NOT authorised yet: Claude asks Rama for it separately, after your PASS of this exact diff. Nothing is committed.

1. FILE (with this request, two files; SHA-256)
{sha(K + D)}  {D}
    {len(rd(K + D)):,} characters, {rd(K + D).count(chr(10))} lines; 1 file changed, 2 lines; from {F}
    before: {shb(b.encode())}
    after:  {sha(K + 'built/' + F)}
It is the diff that you reviewed today with the topic package (A06_CROSS_TOPIC_NOTE_PROPOSED_{ISO}.diff). Every changed line is
the same, letter by letter. Only the technical "index" line now gives the full object names, which the commit check needs.

2. WHAT CHANGES (only words are added; nothing of A06 is removed or replaced; no line number moves)
- Line 128, section 4.4, at the end of the statement on the `EXPIRED` alert, your text of 25-Dec-2026, word for word, in brackets:
{wrap(note)}
- Line 5, at the end of the revision history:
{wrap(hist)}
Not changed: every statement, finding, count, classification, treatment and status of A06; A06 stays CLOSED; the A06 STUDY, AUDIT and
evidence files; every register; every A14 file; every other file. A06's AUDIT says the same as the old statement in its PQ-03; it is not
changed, because by its own status line A06's record governs where the two differ.

3. ORDER OF THE TWO COMMITS
Claude proposes to commit this change after the approval commit, because the decision behind it (D-75) is in that commit. The diff is the
same on main as it stands today and on top of the approval commit (both tried). Tree after both commits: {rd(K + 'tree.txt').split()[1]}

4. CHECKS (on top of the exact approval diff of review 1)
- Project validator: 95 checks, PASS, 0 failed. Identifier scan of the diff: 0 findings.
- Commit, push and post-push checks rehearsed on a throwaway local copy: all steps PASS. This was not the real commit or push.
- The legacy call read again at the baseline (`signals/signal_processor.py`, lines 1221 to 1231): the time mark is set first (1225), then
  `send_warning` is called (1227), and every error is passed over (1230, 1231). No file of the baseline defines `send_warning`.
- Claude's check of the change (it does not use the builder's code):
{chk}

5. COMMIT MESSAGE (verbatim, between the lines; SHA-256 {sha(K + 'MESSAGE.txt')})
{LINE}
{rd(K + 'MESSAGE.txt')}{LINE}

6. ANSWER ASKED FOR
PASS or NOT PASS for this exact diff and commit message, separately from review 1, with every REQUIRED and MINOR point in one reply.
After PASS and Rama's own authorisation of this commit, Claude commits exactly this diff, pushes main, checks it from a fresh clone and
reports it for your PUSH VERIFIED. No change to your Sources now.
END
"""
shutil.copy(K + D, O + D); write(O + f"A06_CROSS_TOPIC_NOTE_REVIEW_REQUEST_{ISO}.txt", t)
