import sys, hashlib, glob, subprocess, os
HM = sys.argv[1]; O = "/home/user/a19m5/package_rev1/"; os.makedirs(O, exist_ok=True)
N = "A19_RECONCILED_TOPIC_RECORD_2026-12-28.md"; b = open(N, "rb").read(); NR = N.replace(".md", "_REV1.md"); open(O + NR, "wb").write(b)
T = glob.glob("/home/user/algocore_system/doc/02*/TOPIC*/A19*/")[0]
assert subprocess.run(["git", "-C", T, "status", "--porcelain"], capture_output=True).stdout == b"" and subprocess.run(["git", "-C", T, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.startswith("df114131")
fs = sorted(glob.glob(T + "*.md"), reverse=True) + sorted(glob.glob(T + "evidence/*")); assert len(fs) == 12
last = lambda x: x.decode().rstrip("\n").split("\n")[-1]
L = "\n".join(f"{n}. {f.replace(T, '')}\n   {hashlib.sha256(d := open(f, 'rb').read()).hexdigest()}  ({len(d.decode()):,} characters, {d.count(b'\n'):,} lines)" for n, f in enumerate(fs, 2))
req = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19, STEP 11: TOPIC PACKAGE, REVISION 1 - REQUEST FOR CHATGPT'S FOCUSED RE-REVIEW (STEP 12)
Date: 28-Dec-2026, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: Document 04, section 4, steps 9 to 13; Document 05, section 11.2; Document 07, section 5; Document 08, section 9; D-80 (M5); your
PUSH VERIFIED of the step-8 registers. main stands at df1141315fcbb0733521be1c37a3f0d110cbb632. The new record is NOT committed.

0. WHAT CHANGED AFTER YOUR NOT PASS OF 28-Dec-2026 (one REQUIRED point, no MINOR point)
Checked first: your figures are right (STUDY, section 1.2; FI-S010; D-80, D3). Your correction is applied word for word. Exactly two
lines of the record differ from the version you reviewed (67919cd4...):
(1) Section 2, the bullet, now reads:
    "`ops_dashboard/tests/` (49 files, 20,153 lines) is excluded from A19 under D-80 (D3). It is not included in the 448 files, 145,134
    lines or any count in this record."
(2) The line "Revision history" at the top has one more sentence: "Revision 1, 2026-12-28: after ChatGPT's package review, the bullet on
    `ops_dashboard/tests/` in section 2; nothing else."
The totals of 448 files and 145,134 lines are unchanged. All checks of section 3 below were made again on the corrected record.

1. FILES OF THE PACKAGE (SHA-256)
1. {N}   NEW, DRAFT, Revision 1
   ATTACHED under the name {NR}, so that it is not taken for the first version;
   in the repository it will have the name without _REV1.
   {hashlib.sha256(b).hexdigest()}
   {len(b.decode()):,} characters, {b.count(b'\n'):,} lines; last line begins: "{last(b)[:60]}"
   Your first view of a long text file can stop at about 12,000 characters. Please read to the last line.
Files 2 to 13 are UNCHANGED and not attached again: they are byte-identical to main (folder doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/
TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION/), and you passed them with the STUDY (f472021b) and the
AUDIT, Revision 1 (d43b78f2). If you cannot open one of them, name it and Rama gets it as a file.
{L}

2. WHAT IS NEW: THE RECONCILED TOPIC RECORD (24 sections, A15's layout)
- Part A (3 to 8) study findings; Part B (9 to 15) audit conclusions; Part C (16 to 18) Rama's decisions; Part D (19 to 24) open items.
- No finding is added, and no result, label, count, owner, treatment or status changes: 52 ISSUE, 5 UNKNOWN, 40 MATCH; 19 provisional
  labels, all OPEN; T3 for G1 to G9, all OPEN; R-1 and R-2 OPEN; A19-01 to A19-30 OPEN.
- The depth of D-80 stands at the top and in section 2: 158 files read in full, 30 in part, 24 at single places, 202 only listed, 34 set
  aside and not opened. The two deviations of the STUDY and the effort deviation of the AUDIT are named there.
- Your suggestions stand word for word in sections 18 and 19, marked as inputs for Phase 2 consideration only, NOT APPROVED.
- NEW WORK, please look at it closely:
  (a) section 6: 26 corrections and additions to the STUDY. Rows 1 to 14 are M-01 to M-14 of the AUDIT; rows 15 to 26 are facts that the
      AUDIT's records add. None is a new finding.
  (b) section 7: the check of the five existing technical records (Document 08, section 9) for A19's files, six rows. It rests on a
      comparison with the baseline made today. Those records stay unchanged.

3. CHECKS DONE BY CLAUDE
- Step 9 (record, section 9.3): 14 kinds of checks by program on the files committed at df114131, all agree; eleven deliberate errors
  were each detected.
- The record: tables made by program from the committed files; every cited ID exists; the quotations of section 7 stand at the named
  lines; section references exist; sections 3 to 6 read again beside the STUDY and the AUDIT; no identifier found by the scan.
  Validator with the record in place, in a separate copy: 95 checks, PASS.
- NOT done: no helper checked the record (D-80, D4). Your review is its independent review. No legacy code was run.

4. TWO POINTS FOR RAMA (record, section 22.1): please advise. None is decided.
P1. The 26 corrections and additions: (a) the STUDY stays as committed and the record governs; (b) also a revised STUDY. Claude suggests
    (a), as in A12 to A17 and A20.
P2. Closing A19 with A19-01 to A19-30, five UNKNOWN records and six conflicts open, and with the 202 listed and 34 set-aside files as
    named limits: (a) close with them open and visible; (b) keep A19 open. Claude suggests (a), because Rama left all of them OPEN and
    nothing more can be established in Phase 1 without a run or a wider reading.

5. WHAT FOLLOWS A PASS
Rama's approval of the package with P1 and P2; then the approval commit (files marked APPROVED, D-81) as an exact diff for your review;
then the separate closure commit; then the Sources refresh. A19 is not closed before that, and no Phase 2 work is authorised.

6. ANSWER ASKED FOR
- PASS or NOT PASS for the package, with a line for the record and one for the 12 unchanged files.
- Every REQUIRED and MINOR point in one list, each with section and exact text.
- Your advice on P1 and P2 is received, (a) for both; please say if it changes. A short plain-English result for Rama.
No change to ChatGPT's Sources.
END
"""
open(O + "A19_STEP11_TOPIC_PACKAGE_REREVIEW_REQUEST_REV1_2026-12-28.txt", "w").write(req); print(len(req))
