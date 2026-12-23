"""package_request.py REPO BASE RECORD ISO NREC : step-11 package (9 files) and its review request.
REPO, BASE: the verified register commit; RECORD: the built draft record; ISO: date in the record's name."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
REPO, BASE, RECP, ISO = sys.argv[1:5]; DAY, HM = now(); O = OUTROOT + "package/"; os.makedirs(O, exist_ok=True)
rec = rd(RECP); RN = f"A16_RECONCILED_TOPIC_RECORD_{ISO}.md"; shutil.copy(RECP, O + RN); B8 = BASE[:8]
S = "2026-12-23.md"; E_ = "evidence/"
F = [("A16_STUDY_" + S, "", "Revision 1, as committed at 7696aa92 (your step-5 PASS, PUSH VERIFIED); unchanged", "7696aa92"),
     ("A16_AUDIT_" + S, "", "as committed at 4e488a30 (your step-7 PASS, PUSH VERIFIED); unchanged", "4e488a30")]
names = subprocess.run(["git", "-C", REPO, "ls-tree", "--name-only", BASE, TOP + E_], capture_output=True, text=True, check=True).stdout.split()
assert len(names) == 6, names
for n in sorted(names, key=lambda n: ("INTENT" not in n, n)):
    f = n.split("/")[-1]; c = "4e488a30" if "INTENT" in f else "7696aa92"; F.append((f, E_, f"evidence, as committed at {c}; unchanged", c))
rows = [f"1. {RN}\n   {sha(RECP)}  {rec.count(chr(10)):,} lines\n   NEW, DRAFT, not committed: the proposed authoritative topic document"]
for i, (f, d, note, c) in enumerate(F, 2):
    b = show(REPO, BASE, TOP + d + f); assert b == show("/home/user/algocore_system", c, TOP + d + f), f
    open(O + f, "wb").write(b); rows.append(f"{i}. {f}\n   {shb(b)}  {b.count(chr(10).encode()):,} lines\n   {note}")
val, scan = rd(W + "out/validator.txt"), rd(W + "out/scan.txt"); chk = rd(W + "out/check.txt"); s9 = rd(W + "out/s9.txt")
assert "RESULT: PASS (0 failed)" in val and "FINDINGS 0" in scan and "FAILS 0" in chk and "CHECKS 53 FAILS 0" in s9, "check output"
t2 = re.search(r"met: 52 treated \(([^)]+)\)", rec).group(1)
rowsnew = "\n".join(rows)
t = f"""A16 STEP 11 - TOPIC PACKAGE: REQUEST FOR CHATGPT'S REVIEW OF EVERY FILE (STEP 12)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: Document 04, section 4, steps 9 to 13; Document 05, sections 11.2 and 11.3; Document 07, sections 5 and 6.3; Document 08,
section 9; D-67, M5. Your PUSH VERIFIED of {B8} authorised M5.
Claude had drafted the record's text in advance, from the committed STUDY and AUDIT, while Rama's answers were awaited. The record you
get was built from {B8}, with Rama's real answers, and checked after your PUSH VERIFIED. No draft was submitted or put on main before.
Nothing of M5 is committed on main. algocore_system main stands at {BASE}. The draft and its
scripts are saved on the temporary branch wip/a16-audit (never merged).

1. FILES (nine package files and this request; SHA-256)
{rowsnew}
Files 2 to 9 are byte-identical to main; the four registers are on main at {B8} (hashes in the record, section 24).

2. WHAT IS NEW: FILE 1, THE RECONCILED TOPIC RECORD (24 sections, A13's layout)
- Part A (3 to 8), study findings with 17 corrections and additions applied, each marked "[refined: ...]". Part B (9 to 15), audit
  conclusions. Part C (16 to 18), Rama's decisions. Part D (19 to 24), unresolved items, points, closure position, evidence.
- It adds no finding and changes no result, count, owner, treatment or status: 52 ISSUE, 2 UNKNOWN / NOT ESTABLISHED (SD-15 and
  JR-17), 46 MATCH; KNOWN DEFECT 0 given, 11 contested, all eleven OPEN; treatments: {t2}; A16-01 to A16-16
  open; the inherited items keep their owners and status.
- Your recommendations and your suggestions for the five questions are quoted word for word and marked CARRIED FORWARD, NOT APPROVED.
  No Phase 2 work is authorised.
- NEW WORK in this step, please review it closely:
  (a) section 6.2, rows 13 to 17: five facts that the AUDIT's records state and no STUDY statement gives. AUDIT 8 names only the
      first twelve. They were found while this record was prepared; none is a new finding.
  (b) section 7: the check of the five existing legacy technical records that Document 08, section 9 asks for. The AUDIT had not
      made it. 11 rows; no new finding; those records stay unchanged.
- YOUR EARLIER CONDITIONS, and where the record meets them:
  CW-20 closes only A16's officer side, and A07 IC-009 stays with A07, its result and status unchanged: section 10.1, last lines.
  A03 Q-20 stays with A03 (JR-04 adds only the officer's reading), the canary's audit with A15, hooks and units with A17: section 15.2,
  last paragraph.
  The helpers' process slips are disclosed, and the process is not said to have met every search rule: section 9.1.

3. CHECKS DONE BY CLAUDE
- Step 9 (section 9.3 of the record): 53 checks by program on the files committed at {B8}: 53 PASS. The known differences are
  recorded there and change nothing: AUDIT 9 names an owner for six records (CW-13, CW-20, CW-04, JR-06, SD-30, JR-14) that their
  Owner fields do not name; the Owner fields govern.
- The record, by program: every ID cited exists; all 41 points, 4 UNKNOWN items, 54 ISSUE and UNKNOWN records, 24 conflicts, 16 open
  entries and 10 groups are present; findings, results, severity texts, owners and considerations are word for word; all 17
  refinements stand in the sections named, with their record IDs; section references exist; quotations are found in their sources;
  hashes recomputed; no template text left. 0 failures.
- Part A by reading: Claude compared the clauses of sections 3 and 4 that cite numbered statements with the full text of those
  statements. None contradicted its source; several wordings and citations were made more exact.
- Validator with the record placed in the topic folder of a separate copy: 95 checks, PASS, 0 failed. Identifier scan of the record:
  0 findings.
- NOT done: no helper checked the record. D-67 (D3) and D-68 name helpers for the STUDY and for the AUDIT, none for the record; your
  review is its independent review.

4. TWO POINTS FOR RAMA (record, section 22.1): please give your advice on each. None is decided.
P1. The 17 corrections and additions to the STUDY. (a) keep the STUDY as committed, the record applies them and governs; (b) also
    issue a revised STUDY. Claude suggests (a), as Rama approved for A12 and A13 (D-64, D-66).
P2. Closing A16 with A16-01 to A16-16 open and two UNKNOWN records (Document 05, section 11.2). (a) close with them open and
    visible; (b) keep A16 open. Claude suggests (a).

5. WHAT FOLLOWS A PASS (nothing starts before it)
1. Rama's explicit approval of the package, with P1 and P2.
2. The approval commit package for your exact-diff review: the record, the STUDY, the AUDIT and the evidence files marked APPROVED;
   Decision Register D-69; Topic Completion Register 165th version; the other registers only where the approval needs it.
3. Commit, push, your PUSH VERIFIED; then the closure commit (Topic Completion Register only), verified; then the Sources refresh.
A17 does not start before that.

6. ANSWER ASKED FOR
- PASS or NOT PASS for the package, with one line for each of the nine files.
- Every REQUIRED and every MINOR point in one list, each with the file, section and exact text (one round, please).
- Your advice on P1 and P2.
- A short plain-English result for Rama: what the package says, any material defect, and what is left open.
END
"""
write(O + f"A16_STEP11_TOPIC_PACKAGE_REVIEW_REQUEST_{ISO}.txt", t)
