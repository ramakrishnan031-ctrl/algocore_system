"""rev1_request.py REPO BASE OLD NEW ISO : focused re-review package (record Revision 1, exact diff, request)."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
import difflib
REPO, BASE, OLD, NEW, ISO = sys.argv[1:6]; DAY, HM = now(); O = OUTROOT + "package_rev1/"; os.makedirs(O, exist_ok=True)
RN = f"A20_RECONCILED_TOPIC_RECORD_{ISO}.md"; a, b = rd(OLD), rd(NEW)
assert sha(OLD) == "f2c452d1aea2440fa7e14536a6ed3a7d5a8d117eecdbf9fcf4c6ecfaadd5867e"
shutil.copy(NEW, O + RN)
d = list(difflib.unified_diff(a.splitlines(1), b.splitlines(1), "first version/" + RN, "Revision 1/" + RN, n=1))
DN = "A20_RECORD_REV1_EXACT_DIFF_AGAINST_FIRST_VERSION.txt"; open(O + DN, "w", encoding="utf-8", newline="\n").write("".join(d))
minus = sum(l.startswith("-") and not l.startswith("---") for l in d); plus = sum(l.startswith("+") and not l.startswith("+++") for l in d)
val, scan, chk, s9 = (rd(W + "out/" + f) for f in ("validator.txt", "scan.txt", "check.txt", "s9.txt"))
assert "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and "FAILS 0" in chk and "CHECKS 60 FAILS 0" in s9
t = f"""A20 STEP 12 - RECORD REVISION 1 AFTER REQUIRED-01: REQUEST FOR A FOCUSED RE-REVIEW
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Answers: CHATGPT_A20_STEP12_TOPIC_PACKAGE_REVIEW_2026-12-24 (one REQUIRED point, REQUIRED-01; no MINOR point).
Nothing of M5 is committed on main; main stands at {BASE}.

1. FILES
1. {RN} (Revision 1, DRAFT; replaces the first version f2c452d1...)
   {sha(O + RN)}  {b.count(chr(10)):,} lines
2. {DN}
   {sha(O + DN)}  {minus} lines out, {plus} lines in
The eight other package files are unchanged and are not sent again; you passed each of them.

2. RAMA'S DIRECTION ON THE GOVERNANCE INTERPRETATION
Claude put both readings of your REQUIRED-01 to Rama on a decision card in the Claude chat on 24-Dec-2026:
- "No separate entries, as you said before": "They count as part of their findings, which have your T1, not as separate issues. They
  stay shown as unresolved. I explain this in the record and send it for review."
- "Add five OPEN entries": "This changes your earlier answer. I add A20-05 to A20-09 to the Open Issues Register, with one more ChatGPT
  review and commit first."
Claude recommended the first, with the precedent of section 3, point c. Rama answered in the Claude chat at 18:42 IST: "OPTION A - NO
SEPARATE ENTRIES", and showed your advice for the same option with it. No register entry was made or changed.

3. REQUIRED-01: HOW THE RECORD NOW EXPLAINS THE DISTINCTION
a) Section 13 has a new part, "The five conflicts and the closing rule". IC-02, IC-03, IC-06, IC-08 and IC-09 each belong to one
   finding (TR-02, TR-03, CH-07, FX-01, LG-03). The finding is the issue; it was raised with Rama, and its T1 treatment is agreed.
   The conflict has no question and no treatment of its own.
b) They stay visible by number in the record, the AUDIT, the Audit Findings Register, the introduction of the A20 section of the Open
   Issues Register, and the A20 entry of the Topic Completion Register. All of this stands in the files as committed.
c) Precedent, counted by Claude in the approved records: A12 28 conflicts, 8 with a question; A13 21 and 2; A16 24 and 5; A17 18 and 3.
   So 73 of 91 had no question and no entry in the Open Issues Register when these topics were closed (D-64, D-66, D-69, D-71).
d) Section 23.2 now gives the position for each of the four conditions. The second row no longer says "met" beside an exception: it
   says what the condition covers (A20-01 to A20-04) and why the five are not separate issues for it. Points 1 to 4 of your
   advice, shown with Rama's answer, are in it: all five stay unresolved; why they need no entries; the link of each to its finding;
   Rama's instruction against separate entries. Point 5 is kept: no finding, classification, T1 treatment or register entry changed.
e) The direction resolves none of the five and chooses no side. It changes no rule of Document 05.

4. WHAT CHANGED, AND NOTHING ELSE
The status line and the revision history; section 13 (the new part); section 16 (Rama's direction); section 17 (one line); section 20
(one sentence); section 22.1, P2 (the evidence sentence); section 23.1 (the row on your review); section 23.2 (all four rows).
No finding, result, classification, severity word, count, owner, treatment, status or answer of Rama's changed. The STUDY, the AUDIT
and the six evidence files are as you passed them.

5. CHECKS
Program check of the record: 0 failures. Step-9 reconciliation: 60 of 60 PASS. Validator with the record in the topic folder of a
separate copy: 95 checks, PASS. Identifier scan: 0 findings.

6. ANSWER ASKED FOR
- PASS or NOT PASS for Revision 1 of the record, and with it for the complete package of nine files.
- Your advice on P2 again: you recommended (b) only until REQUIRED-01 is resolved.
- Any REQUIRED or MINOR point in one list, with section and exact text.
Rama decides P1 and P2 and approves the package after your PASS. Rama's direction is to be written into the Decision Register with that
entry. Nothing is committed before that. No change to your Sources.
END
"""
write(O + f"A20_STEP12_RECORD_REV1_FOCUSED_REVIEW_REQUEST_{ISO}.txt", t)
