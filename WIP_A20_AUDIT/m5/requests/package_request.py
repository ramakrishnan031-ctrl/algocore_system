"""package_request.py REPO BASE RECORD ISO : step-11 package (9 files) and its review request.
REPO, BASE: the verified register commit; RECORD: the built draft record; ISO: date in the record's name."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
REPO, BASE, RECP, ISO = sys.argv[1:5]; DAY, HM = now(); O = OUTROOT + "package/"; os.makedirs(O, exist_ok=True)
rec = rd(RECP); RN = f"A20_RECONCILED_TOPIC_RECORD_{ISO}.md"; shutil.copy(RECP, O + RN); B8 = BASE[:8]
E_ = "evidence/"
F = [("A20_STUDY_2026-12-24.md", "", "Revision 1, as committed at 10ee3054 (your step-5 PASS, PUSH VERIFIED); unchanged", "10ee3054"),
     ("A20_AUDIT_2026-12-24.md", "", "Revision 1, as committed at 2a64280b (your step-7 PASS, PUSH VERIFIED); unchanged", "2a64280b")]
names = subprocess.run(["git", "-C", REPO, "ls-tree", "--name-only", BASE, TOP + E_], capture_output=True, text=True, check=True).stdout.split()
assert len(names) == 6, names
for n in sorted(names, key=lambda n: ("INTENT" not in n, n)):
    f = n.split("/")[-1]; c = "2a64280b" if "INTENT" in f else "10ee3054"; F.append((f, E_, f"evidence, as committed at {c}; unchanged", c))
rows = [f"1. {RN}\n   {sha(RECP)}  {rec.count(chr(10)):,} lines\n   NEW, DRAFT, not committed: the proposed authoritative topic document"]
for i, (f, d, note, c) in enumerate(F, 2):
    b = show(REPO, BASE, TOP + d + f); assert b == show(REPO, c, TOP + d + f), f
    open(O + f, "wb").write(b); rows.append(f"{i}. {f}\n   {shb(b)}  {b.count(chr(10).encode()):,} lines\n   {note}")
assert len(rows) == 9
val, scan = rd(W + "out/validator.txt"), rd(W + "out/scan.txt"); chk = rd(W + "out/check.txt"); s9 = rd(W + "out/s9.txt")
assert "RESULT: PASS (0 failed)" in val and re.search(r"FINDINGS:? ?0|, 0 findings|findings 0", scan, re.I) and "FAILS 0" in chk and re.search(r"60 .*(?:fails|FAILS) 0|CHECKS 60 FAILS 0", s9), "check output"
rowsnew = "\n".join(rows)
t = f"""A20 STEP 11 - TOPIC PACKAGE: REQUEST FOR CHATGPT'S REVIEW OF EVERY FILE (STEP 12)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: Document 04, section 4, steps 9 to 13; Document 05, sections 11.2 and 11.3; Document 07, sections 5 and 6.3; Document 08,
section 9; D-72, M5. Your PUSH VERIFIED of {B8} (sent by Rama on 24-Dec-2026, 18:05 IST) authorised M5 and asked for this package.
Nothing of M5 is committed on main. algocore_system main stands at {BASE}. The draft and its
scripts are saved on the temporary branch wip/a20-audit (never merged).

1. FILES (nine package files and this request; SHA-256)
{rowsnew}
Files 2 to 9 are byte-identical to main; the four registers are on main at {B8} (hashes in the record, section 24).

2. WHAT IS NEW: FILE 1, THE RECONCILED TOPIC RECORD (24 sections, the layout of A17's approved record)
- Part A (3 to 8), study findings with 32 corrections and additions applied, each marked "[refined: ...]". Part B (9 to 15), audit
  conclusions. Part C (16 to 18), Rama's decisions. Part D (19 to 24), unresolved items, points, closure position, evidence.
- It adds no finding and changes no result, count, owner, treatment or status: 19 ISSUE, 3 UNKNOWN / NOT ESTABLISHED (NT-03, CH-10
  and FX-04), 42 MATCH; KNOWN DEFECT 0 given, 1 contested (TR-01), OPEN; three questions OPEN; A20-01 to A20-04 open; the five
  conflicts IC-02, IC-03, IC-06, IC-08 and IC-09 stand unresolved without a register entry, as Rama answered (section 13); the
  inherited items keep their owners and statuses.
- T1 is worded as in the register: "T1 AGREED - CARRIED FORWARD TO PHASE 2", with the definition, Rama's own words and the sentence
  that this does not accept the findings, interpretations or future-system treatments (section 18). No plain "AGREED" status.
- Your recommendations for the 6 groups and your suggestions for the three questions are quoted word for word and marked CARRIED
  FORWARD, NOT APPROVED. No Phase 2 work is authorised.
- NEW WORK in this step, please review it closely:
  (a) section 6.2, rows 20 to 32: thirteen facts that the AUDIT states and the STUDY does not give, gives without the condition, or
      gives in one statement and leaves out in another. AUDIT 10 names rows 1 to 19 only. They were found while this record was
      prepared, and their lines were read again at the baseline; none is a new finding.
  (b) section 7: the check of the five existing legacy technical records that Document 08, section 9 asks for. 7 rows, all found
      now; the STUDY did not look at those records. No new finding; the records stay unchanged.
  (c) section 15.2, below the table: in six cases, in five records, the AUDIT's Owner field names a further topic that the hand-off
      table of AUDIT 11 does not show beside that record. The Owner field governs; nothing changes.
  (d) your point on A17's record (a committed file is a declaration, no proof of what ran) is applied from the start: the first
      paragraphs of sections 3 and 4 and the introduction of section 11 say so, and the clauses were read with it in mind.
- D-07: no credential, event or leak is examined; the record names no value, address, account or machine path.

3. CHECKS DONE BY CLAUDE
- Step 9 (section 9.3 of the record): 60 checks by program on the files committed at {B8}: 60 PASS.
- The record, by program: every ID cited exists; all 25 points, nine UNKNOWN items, 22 ISSUE and UNKNOWN records, nine conflicts,
  four open entries and 6 groups are present; findings, results, severity texts, owners and considerations are word for word; all 32
  refinements stand in the sections named, with their record IDs; section references exist; quotations are found in their sources;
  hashes recomputed; no template text left. 0 failures.
- Part A by reading: Claude compared the clauses of sections 3 and 4 that cite numbered statements with the text of those
  statements, and the 32 rows with the AUDIT's records; several wordings were made more exact before this version.
- Validator with the record placed in the topic folder of a separate copy: 95 checks, PASS, 0 failed. Identifier scan of the record:
  0 findings.
- NOT done: no helper checked the record, the STUDY or the AUDIT (Rama, 24-Dec-2026: no more helpers). Your review is the record's
  independent review.

4. TWO POINTS FOR RAMA (record, section 22.1): please give your advice on each. None is decided.
P1. The 32 corrections and additions to the STUDY. (a) keep the STUDY as committed, the record applies them and governs; (b) also
    issue a revised STUDY. Claude suggests (a), as Rama approved for A12, A13, A16 and A17 (D-64, D-66, D-69, D-71).
P2. Closing A20 with A20-01 to A20-04 open, five conflicts unresolved and three UNKNOWN records (Document 05, section 11.2).
    (a) close with them open and visible; (b) keep A20 open. Claude suggests (a).

5. WHAT FOLLOWS A PASS (nothing starts before it)
1. Rama's explicit approval of the package, with P1 and P2.
2. The approval commit package for your exact-diff review: the record, the STUDY, the AUDIT and the evidence files marked APPROVED;
   Decision Register D-73; Topic Completion Register 177th version; the other registers only where the approval needs it.
3. Commit, push, your PUSH VERIFIED; then the closure commit (Topic Completion Register only), verified; then the Sources refresh.
A20 is not closed, and no other topic starts, before that.

6. ANSWER ASKED FOR
- PASS or NOT PASS for the package, with one line for each of the nine files.
- Every REQUIRED and every MINOR point in one list, each with the file, section and exact text (one round, please).
- Your advice on P1 and P2.
- A short plain-English result for Rama: what the package says, any material defect, and what is left open.
END
"""
write(O + f"A20_STEP11_TOPIC_PACKAGE_REVIEW_REQUEST_{ISO}.txt", t)
