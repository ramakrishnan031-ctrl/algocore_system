"""package_request.py REPO BASE RECORD ISO : step-11 package (10 files) and its review request.
REPO, BASE: the verified register commit; RECORD: the built draft record; ISO: date in the record's name."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
REPO, BASE, RECP, ISO = sys.argv[1:5]; DAY, HM = now(); O = OUTROOT + "package/"; os.makedirs(O, exist_ok=True)
rec = rd(RECP); RN = f"A17_RECONCILED_TOPIC_RECORD_{ISO}.md"; shutil.copy(RECP, O + RN); B8 = BASE[:8]
E_ = "evidence/"
F = [("A17_STUDY_2026-12-23.md", "", "as committed at 6984ced2 (your step-5 PASS, PUSH VERIFIED); unchanged", "6984ced2"),
     ("A17_AUDIT_2026-12-24.md", "", "Revision 1, as committed at 7b4de24b (your step-7 PASS, PUSH VERIFIED); unchanged", "7b4de24b")]
names = subprocess.run(["git", "-C", REPO, "ls-tree", "--name-only", BASE, TOP + E_], capture_output=True, text=True, check=True).stdout.split()
assert len(names) == 7, names
for n in sorted(names, key=lambda n: ("INTENT" not in n, n)):
    f = n.split("/")[-1]; c = "7b4de24b" if "INTENT" in f else "6984ced2"; F.append((f, E_, f"evidence, as committed at {c}; unchanged", c))
rows = [f"1. {RN}\n   {sha(RECP)}  {rec.count(chr(10)):,} lines\n   NEW, DRAFT, not committed: the proposed authoritative topic document"]
for i, (f, d, note, c) in enumerate(F, 2):
    b = show(REPO, BASE, TOP + d + f); assert b == show(REPO, c, TOP + d + f), f
    open(O + f, "wb").write(b); rows.append(f"{i}. {f}\n   {shb(b)}  {b.count(chr(10).encode()):,} lines\n   {note}")
assert len(rows) == 10
val, scan = rd(W + "out/validator.txt"), rd(W + "out/scan.txt"); chk = rd(W + "out/check.txt"); s9 = rd(W + "out/s9.txt")
assert "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and "FAILS 0" in chk and "CHECKS 55 FAILS 0" in s9, "check output"
rowsnew = "\n".join(rows)
t = f"""A17 STEP 11 - TOPIC PACKAGE: REQUEST FOR CHATGPT'S REVIEW OF EVERY FILE (STEP 12)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: Document 04, section 4, steps 9 to 13; Document 05, sections 11.2 and 11.3; Document 07, sections 5 and 6.3; Document 08,
section 9; D-70, M5. Your PUSH VERIFIED of {B8} (24-Dec-2026, 10:20 IST) authorised M5 and asked for this package.
Nothing of M5 is committed on main. algocore_system main stands at {BASE}. The draft and its
scripts are saved on the temporary branch wip/a17-audit (never merged).

1. FILES (ten package files and this request; SHA-256)
{rowsnew}
Files 2 to 10 are byte-identical to main; the four registers are on main at {B8} (hashes in the record, section 24).

2. WHAT IS NEW: FILE 1, THE RECONCILED TOPIC RECORD (24 sections, the layout of A16's approved record)
- Part A (3 to 8), study findings with 23 corrections and additions applied, each marked "[refined: ...]". Part B (9 to 15), audit
  conclusions. Part C (16 to 18), Rama's decisions. Part D (19 to 24), unresolved items, points, closure position, evidence.
- It adds no finding and changes no result, count, owner, treatment or status: 41 ISSUE, 4 UNKNOWN / NOT ESTABLISHED (UN-10, DH-12,
  SE-13 and DD-10), 31 MATCH; KNOWN DEFECT 0 given, 5 contested, all five OPEN; five questions OPEN; A17-01 to A17-10 open; the
  inherited items keep their owners and statuses.
- T1 is worded as you asked in the register review: "T1 AGREED - CARRIED FORWARD TO PHASE 2", with your definition and the sentence
  that this does not accept the findings, interpretations or future-system treatments (section 18). No plain "AGREED" status.
- Your recommendations for the 11 groups and your suggestions for the five questions are quoted word for word and marked CARRIED
  FORWARD, NOT APPROVED. No Phase 2 work is authorised.
- NEW WORK in this step, please review it closely:
  (a) section 6.2, rows 16 to 23: eight facts that the AUDIT's records state and no STUDY statement gives, or gives without their
      condition. AUDIT 9 names rows 1 to 15 only. They were found while this record was prepared, and their lines were read again at
      the baseline; none is a new finding.
  (b) section 7: the check of the five existing legacy technical records that Document 08, section 9 asks for. 7 rows: the first
      four were named by the STUDY (FI-S032), the last three are added here; no new finding; those records stay unchanged.
  (c) section 11, first lines: the exact meaning of three AUDIT titles that are shorter than their text (DH-01, DH-05, SE-06). The
      AUDIT is unchanged, and the register already gives the full text of these three.
  (d) section 17: Rama's words of 24-Dec-2026 on the open items and on the deleted machine.
- D-07: no credential, event or leak is examined; the record names no value, address, account, key fingerprint or machine path.

3. CHECKS DONE BY CLAUDE
- Step 9 (section 9.3 of the record): 55 checks by program on the files committed at {B8}: 55 PASS.
- The record, by program: every ID cited exists; all 44 points, 19 UNKNOWN items, 45 ISSUE and UNKNOWN records, 18 conflicts, 10 open
  entries and 11 groups are present; findings, results, severity texts, owners and considerations are word for word; all 23
  refinements stand in the sections named, with their record IDs; section references exist; quotations are found in their sources;
  hashes recomputed; no template text left. 0 failures.
- Part A by reading: Claude compared the clauses of sections 3 and 4 that cite numbered statements with the text of those
  statements; several wordings, labels and citations were corrected before this version.
- Validator with the record placed in the topic folder of a separate copy: 95 checks, PASS, 0 failed. Identifier scan of the record:
  0 findings.
- NOT done: no helper checked the record. D-70 (D3) names helpers for the STUDY and for the AUDIT, none for the record; your review
  is its independent review.

4. TWO POINTS FOR RAMA (record, section 22.1): please give your advice on each. None is decided.
P1. The 23 corrections and additions to the STUDY. (a) keep the STUDY as committed, the record applies them and governs; (b) also
    issue a revised STUDY. Claude suggests (a), as Rama approved for A12, A13 and A16 (D-64, D-66, D-69).
P2. Closing A17 with A17-01 to A17-10 open and four UNKNOWN records (Document 05, section 11.2). (a) close with them open and
    visible; (b) keep A17 open. Claude suggests (a).

5. WHAT FOLLOWS A PASS (nothing starts before it)
1. Rama's explicit approval of the package, with P1 and P2.
2. The approval commit package for your exact-diff review: the record, the STUDY, the AUDIT and the evidence files marked APPROVED;
   Decision Register D-71; Topic Completion Register 171st version; the other registers only where the approval needs it.
3. Commit, push, your PUSH VERIFIED; then the closure commit (Topic Completion Register only), verified; then the Sources refresh.
A20 does not start before that.

6. ANSWER ASKED FOR
- PASS or NOT PASS for the package, with one line for each of the ten files.
- Every REQUIRED and every MINOR point in one list, each with the file, section and exact text (one round, please).
- Your advice on P1 and P2.
- A short plain-English result for Rama: what the package says, any material defect, and what is left open.
END
"""
write(O + f"A17_STEP11_TOPIC_PACKAGE_REVIEW_REQUEST_{ISO}.txt", t)
