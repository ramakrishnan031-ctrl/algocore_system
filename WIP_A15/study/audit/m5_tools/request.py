import sys, hashlib, glob, subprocess, os
HM = sys.argv[1]; O = "/home/user/a15/m5/package/"; os.makedirs(O, exist_ok=True)
N = "A15_RECONCILED_TOPIC_RECORD_2026-12-27.md"; b = open("/home/user/a15/m5/out/" + N, "rb").read(); open(O + N, "wb").write(b)
T = glob.glob("/home/user/algocore_system/doc/02*/TOPIC*/A15*/")[0]
assert subprocess.run(["git", "-C", T, "status", "--porcelain"], capture_output=True).stdout == b"" and subprocess.run(["git", "-C", T, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.startswith("f01d603e")
fs = sorted(glob.glob(T + "*.md"), reverse=True) + sorted(glob.glob(T + "evidence/*.md")); assert len(fs) == 17
last = lambda x: x.decode().rstrip("\n").split("\n")[-1]
L = "\n".join(f"{n}. {f.replace(T, '')}\n   {hashlib.sha256(d := open(f, 'rb').read()).hexdigest()}  ({len(d.decode()):,} characters, {d.count(b'\n'):,} lines)" for n, f in enumerate(fs, 2))
req = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A15, STEP 11: TOPIC PACKAGE - REQUEST FOR CHATGPT'S REVIEW (STEP 12)
Date: 27-Dec-2026, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: Document 04, section 4, steps 9 to 13; Document 05, section 11.2; Document 07, section 5; Document 08, section 9; D-76 (M5); D-77.
The new record is NOT committed. main stands at f01d603e4cd774c61085c956132c12b2139bb3ed, the register commit whose PUSH VERIFIED is asked
for with its own report. If you find anything wrong with that push, please say so first; this package then waits.

1. FILES OF THE PACKAGE (SHA-256)
1. {N}   NEW, DRAFT, ATTACHED
   {hashlib.sha256(b).hexdigest()}
   {len(b.decode()):,} characters, {b.count(b'\n'):,} lines; last line begins: "{last(b)[:60]}"
   Your first view of a long text file can stop at about 12,000 characters. Please read to the last line.
Files 2 to 18 are UNCHANGED and not attached again: they are byte-identical to main (folder
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE/), and you passed them with
the STUDY (17654586) and the AUDIT (54021b64). If you cannot open one of them, name it and Rama gets it as a file.
{L}

2. WHAT IS NEW: THE RECONCILED TOPIC RECORD (24 sections, A14's layout, shorter)
- Part A (3 to 8) study findings; Part B (9 to 15) audit conclusions; Part C (16 to 18) Rama's decisions; Part D (19 to 24) open items.
- No finding is added, and no result, label, count, owner, treatment or status changes: 35 ISSUE, 7 UNKNOWN, 69 MATCH; four labels
  provisional (MD-01 memory value only, XR-01, SM-01, TW-01), TW-04 contested; T3 for G1 to G7, all OPEN; A15-01 to A15-13 OPEN.
- The limit of D-77 stands at the top and in section 2: 28 files audited, 202 set aside; not examined is no finding and no statement
  of "no defect". Section 4.10 gives study facts of the set-aside parts only.
- Your recommendations stand word for word in sections 18 and 19, marked as inputs for Phase 2 consideration only, NOT APPROVED.
- NEW WORK, please look at it closely:
  (a) section 6: 15 corrections and additions to the STUDY. Rows 1 to 4 are M-01 to M-04 of the AUDIT; rows 5 to 15 are facts that the
      AUDIT's records add. None is a new finding.
  (b) section 7: the check of the five existing technical records (Document 08, section 9), 11 rows, limited to the 28 examined files.
      The rows rest on AUDIT records or STUDY statements, the first on a text search of today. Those records stay unchanged.

3. CHECKS DONE BY CLAUDE
- Step 9 (record, section 9.3): 12 kinds of checks by program on the files committed at f01d603e, all agree; six deliberate errors were
  each detected.
- The record: tables made by program from the committed files; every cited ID exists; quotations of section 7 stand at the named lines;
  section references exist; no identifier found by the scan. Validator with the record in place, in a separate copy: 95 checks, PASS.
- NOT done: no helper checked the record (D-76, D4). Your review is its independent review.

4. TWO POINTS FOR RAMA (record, section 22.1): please advise. None is decided.
P1. The 15 corrections and additions: (a) the STUDY stays as committed and the record governs; (b) also a revised STUDY. Claude suggests
    (a), as in A12 to A14, A16, A17 and A20.
P2. Closing A15 with A15-01 to A15-13, seven UNKNOWN records and six conflicts open: (a) close with them open and visible; (b) keep A15
    open. Claude suggests (a), because Rama decides them in Phase 2.

5. WHAT FOLLOWS A PASS
Rama's approval of the package with P1 and P2; then the approval commit (files marked APPROVED, D-78) as an exact diff for your review;
then the closure commit; then the Sources refresh. A15 is not closed before that, and no Phase 2 work is authorised.

6. ANSWER ASKED FOR
- PASS or NOT PASS for the package, with a line for the record and one for the 17 unchanged files.
- Every REQUIRED and MINOR point in one list, each with section and exact text.
- Your advice on P1 and P2, and a short plain-English result for Rama.
No change to ChatGPT's Sources.
END
"""
open(O + "A15_STEP11_TOPIC_PACKAGE_REVIEW_REQUEST_2026-12-27.txt", "w").write(req); print(len(req))
