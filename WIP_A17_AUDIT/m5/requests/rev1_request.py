"""rev1_request.py REPO BASE OLD NEW ISO : focused re-review package (record Revision 1, exact diff, request)."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
import difflib
REPO, BASE, OLD, NEW, ISO = sys.argv[1:6]; DAY, HM = now(); O = OUTROOT + "package_rev1/"; os.makedirs(O, exist_ok=True)
RN = f"A17_RECONCILED_TOPIC_RECORD_{ISO}.md"; shutil.copy(NEW, O + RN); a, b = rd(OLD), rd(NEW)
d = list(difflib.unified_diff(a.splitlines(1), b.splitlines(1), "first version/" + RN, "Revision 1/" + RN, n=1))
DN = "A17_RECORD_REV1_EXACT_DIFF_AGAINST_FIRST_VERSION.txt"; open(O + DN, "w", encoding="utf-8", newline="\n").write("".join(d))
minus = sum(l.startswith("-") and not l.startswith("---") for l in d); plus = sum(l.startswith("+") and not l.startswith("+++") for l in d)
val, scan, chk, s9 = (rd(W + "out/" + f) for f in ("validator.txt", "scan.txt", "check.txt", "s9.txt"))
assert "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and "FAILS 0" in chk and "CHECKS 55 FAILS 0" in s9
t = f"""A17 STEP 11/12 - RECORD REVISION 1 AFTER M5-01: REQUEST FOR A FOCUSED RE-REVIEW
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Answers: CHATGPT_A17_M5_PACKAGE_REVIEW_NOT_PASS_2026-12-24 (one REQUIRED point, M5-01; no MINOR point).
Nothing of M5 is committed on main; main stands at {BASE}.

1. FILES
1. {RN} (Revision 1, DRAFT; replaces the first version 68ef867e...)
   {sha(O + RN)}  {b.count(chr(10)):,} lines
2. {DN}
   {sha(O + DN)}  {minus} lines out, {plus} lines in
The nine other package files are unchanged and are not sent again; you passed each of them.

2. M5-01 ACCEPTED AND CORRECTED
Every part of your required correction is in the text:
- Section 3, hook: "the declared route for a new version is one push: the committed post-receive hook is written to check out ...". It
  proves neither that the hook was installed nor that a particular push succeeded (DH-12). The unread result of the checkout and the
  "Deployment complete." after a failed one are named (DH-03; HD-S021, HD-S022).
- Section 3, installer: "the committed installer is written to copy and enable three units when it is run; whether it was run, and what
  was installed or enabled on the production machine, is UNKNOWN / NOT ESTABLISHED (UN-10)".
- Section 4.2: a first sentence, the table's last row and the lines now speak of the committed units and of what the installer is
  written to do.

3. THREE SMALL DIFFERENCES FROM YOUR SUGGESTED TEXT, SO THAT IT KEEPS TO THE EVIDENCE
a) Crontab: the hook generates and compares it at each push and only INSTALLS it when the two texts are equal (HD-S020). So the
   record says "installs the crontab only when", not "handles".
b) The unread checkout is FACT; what follows from a failed one is INTERPRETATION in HD-S021, HD-S022 and DH-03, and is so labelled.
c) "No committed program installs the security watcher, the ban setting or the log rotation file" cites UL-S027, UL-S035, UN-04 and
   DH-08. UN-10 is the record of the unknown state of the machine; it is cited for that.

4. THE SAME KIND OF WORDING ELSEWHERE, CORRECTED WITH IT
Claude read sections 3 to 8 again for a committed file given as the state of the machine. Changed for the same reason, and nothing else:
- section 3: the sentences on the manager, the token watcher, the monitor and the package list; one heading and two cells of the table;
- section 4: one sentence at its head, which sets the limit for sections 4.1 to 4.7;
- section 4.1, "What a push overwrites": "when the checkout of the committed hook succeeds";
- section 4.4, "Firewall": "the committed installer is written to open ... when it is run".
Also changed: the status line, the revision history and one row of section 23.1 (your review).
No finding, classification, count, owner, treatment, question or status changed.

5. CHECKS
Program check of the record: 0 failures. Step-9 reconciliation: 55 of 55 PASS. Validator with the record in the topic folder of a
separate copy: 95 checks, PASS. Identifier scan: 0 findings. Label check: each FACT, INTERPRETATION and HISTORICAL clause of sections
3 and 4 that cites a numbered statement has a label that the statement holds.

6. ANSWER ASKED FOR
- PASS or NOT PASS for Revision 1 of the record, and with it for the complete package of ten files.
- Any REQUIRED or MINOR point in one list, with section and exact text.
Your advice on P1 (a) and P2 (a) is noted; Rama decides both after your PASS. Nothing is committed before that.
END
"""
write(O + f"A17_STEP12_RECORD_REV1_FOCUSED_REVIEW_REQUEST_{ISO}.txt", t)
