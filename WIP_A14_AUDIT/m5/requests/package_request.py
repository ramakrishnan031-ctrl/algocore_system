"""package_request.py REPO BASE RECORD ISO : step-11 package (11 files) and its review request.
REPO, BASE: the verified register commit; RECORD: the built draft record; ISO: date in the record's name."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
REPO, BASE, RECP, ISO = sys.argv[1:5]; DAY, HM = now(); O = OUTROOT + "package/"; os.makedirs(O, exist_ok=True)
rec = rd(RECP); RN = f"A14_RECONCILED_TOPIC_RECORD_{ISO}.md"; shutil.copy(RECP, O + RN); B8 = BASE[:8]
E_ = "evidence/"
F = [("A14_STUDY_2026-12-24.md", "", "as committed at 8c7fcaa0 (your step-5 PASS, PUSH VERIFIED); unchanged", "8c7fcaa0"),
     ("A14_AUDIT_2026-12-25.md", "", "as committed at 48c7d8ea (your step-7 PASS, PUSH VERIFIED); unchanged", "48c7d8ea")]
names = subprocess.run(["git", "-C", REPO, "ls-tree", "--name-only", BASE, TOP + E_], capture_output=True, text=True, check=True).stdout.split()
assert len(names) == 8, names
for n in sorted(names, key=lambda n: ("INTENT" not in n, n)):
    f = n.split("/")[-1]; c = "48c7d8ea" if "INTENT" in f else "8c7fcaa0"; F.append((f, E_, f"evidence, as committed at {c}; unchanged", c))
def reading(b):
    t = b.decode("utf-8"); last = [l for l in t.split("\n") if l.strip()][-1]
    assert not re.search(r"/(?:home|tmp|mnt)/", last)
    return f"{len(t):,} characters, {t.count(chr(10)):,} lines; last line begins: \"{last[:60]}\""
b = open(RECP, "rb").read()
rows = [f"1. {RN}\n   {shb(b)}\n   {reading(b)}\n   NEW, DRAFT, not committed: the proposed authoritative topic document"]
for i, (f, d, note, c) in enumerate(F, 2):
    b = show(REPO, BASE, TOP + d + f); assert b == show(REPO, c, TOP + d + f), f
    open(O + f, "wb").write(b); rows.append(f"{i}. {f}\n   {shb(b)}\n   {reading(b)}\n   {note}")
assert len(rows) == 11
val, scan = rd(W + "out/validator.txt"), rd(W + "out/scan.txt"); chk = rd(W + "out/check.txt"); s9 = rd(W + "out/s9.txt")
assert "RESULT: PASS (0 failed)" in val and re.search(r"FINDINGS:? ?0|, 0 findings|findings 0", scan, re.I) and "FAILS 0" in chk and "CHECKS 71 FAILS 0" in s9, "check output"
rowsnew = "\n".join(rows)
t = f"""A14 STEP 11 - TOPIC PACKAGE: REQUEST FOR CHATGPT'S REVIEW OF EVERY FILE (STEP 12)
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).
Basis: Document 04, section 4, steps 9 to 13; Document 05, sections 11.2 and 11.3; Document 07, sections 5 and 6.3; Document 08,
section 9; D-74, M5. Your PUSH VERIFIED of {B8} (sent by Rama on 26-Dec-2026, 10:28 IST) authorised M5 and asked for this package.
Nothing of M5 is committed on main. algocore_system main stands at {BASE}. The draft and its
scripts are saved on the temporary branch wip/a14-audit (never merged).

1. FILES (eleven package files and this request; SHA-256)
READING NOTE: your first view of a long text file can stop early. Please compare the last line that you see with the one given
here for each file, and open the rest before you judge a file.
{rowsnew}
Files 2 to 11 are byte-identical to main; the four registers are on main at {B8} (hashes in the record, section 24).

2. WHAT IS NEW: FILE 1, THE RECONCILED TOPIC RECORD (24 sections, the layout of A20's approved record)
- Part A (3 to 8), study findings with 40 corrections and additions applied, each marked "[refined: ...]". Part B (9 to 15), audit
  conclusions. Part C (16 to 18), Rama's decisions. Part D (19 to 24), unresolved items, points, closure position, evidence.
- It adds no finding and changes no result, count, owner, treatment or status: 42 ISSUE, 5 UNKNOWN / NOT ESTABLISHED (DV-10, WT-14,
  OW-10, JN-10 and TE-10), 50 MATCH; KNOWN DEFECT 4 given, provisional (SV-01, DV-01, WT-01 and NC-01), 2 contested (DV-02 and WT-05),
  OPEN; two questions OPEN; A14-01 to A14-04 open; the inherited items keep their owners and statuses.
- T1 is worded as in the register: "T1 AGREED - CARRIED FORWARD TO PHASE 2", with the definition and Rama's own words that this does not
  finally approve the findings, interpretations, recommendations, requirements or design (section 18). No plain "AGREED" status.
- Your recommendations for the 8 groups and your suggestions for the two questions are quoted word for word and marked CARRIED
  FORWARD, NOT APPROVED. No Phase 2 work is authorised.
- Your three requests from earlier reviews are applied: WT-01 is given with the condition that the closing command completes, else
  WT-04 (section 6.3; also 4.3 and 10.1); acceptance by a provider and receipt by a person are kept apart (sections 4.2 and 12);
  the discrepancy with A06's approved record stands with its cross-reference (sections 4.5 and 15.2), and A06 is not changed.
- NEW WORK in this step, please review it closely:
  (a) section 6.2, rows 22 to 40: nineteen facts that the AUDIT states and the STUDY does not give, gives without the condition, or
      gives in one statement and leaves out in another. AUDIT 12 names rows 1 to 21 only. They were found while this record was
      prepared, and their lines were read again at the baseline; none is a new finding.
  (b) section 6.3, second point: which rows of the intent-sources file stand nowhere in the AUDIT's text by number.
  (c) section 7: the check of the five existing legacy technical records that Document 08, section 9 asks for. 10 rows, all found
      now; the STUDY did not look at those records. No new finding; the records stay unchanged.
- D-07: no credential, event or leak is examined; the record names no value, address, account, chat identifier or machine path.

3. NOT DECIDED YET: R-1 AND R-2. The record says so openly and does not call the closing rule met before Rama's answer.
- R-1 (the eleven conflicts without a question: IC-01, 02, 05, 07, 08, 10, 12, 13, 17, 18 and 19): section 13 lists each with its
  finding and the words "Left open"; sections 20, 22.1 and 23.2 say that their place in the registers waits for Rama.
- R-2 (the note in A06's approved record): sections 15.2 and 22.1.
- Both were put to Rama again on 26-Dec-2026 in the Claude chat, with two files: A14_R1_AND_R2_FOR_RAMAS_DECISION_2026-12-26.txt and
  A06_CROSS_TOPIC_NOTE_PROPOSED_2026-12-26.diff. They are not part of this package. The A06 note would be a change of its own, with
  your review of the exact diff and Rama's approval; it is not in A14's approval commit.
- Rama's answers, once given, go into the approval version of this record as an exact diff for your review, together with the answers
  on P1 and P2.

4. CHECKS DONE BY CLAUDE
- Step 9 (section 9.3 of the record): 71 checks by program on the files committed at {B8}: 71 PASS.
- The record, by program: every ID cited exists; all 52 points, 16 UNKNOWN items, 47 ISSUE and UNKNOWN records, 20 conflicts, four open
  entries and 8 groups are present; findings, results, severity texts, owners and considerations are word for word; all 40
  refinements stand in the sections named, with their record IDs; section references exist; quotations are found in their sources;
  hashes recomputed; no template text left. 0 failures.
- Part A by reading: Claude compared the clauses of section 4 with the text of the statements that they cite, and the 40 rows with
  the AUDIT's records; several wordings were made more exact before this version.
- Validator with the record placed in the topic folder of a separate copy: 95 checks, PASS, 0 failed. Identifier scan of the record:
  0 findings.
- NOT done: no helper checked the record, the STUDY or the AUDIT (D-74, D3). Your review is the record's independent review.

5. TWO POINTS FOR RAMA (record, section 22.1): please give your advice on each. None is decided.
P1. The 40 corrections and additions to the STUDY. (a) keep the STUDY as committed, the record applies them and governs; (b) also
    issue a revised STUDY. Claude suggests (a), as Rama approved for A12, A13, A16, A17 and A20 (D-64, D-66, D-69, D-71 and D-73).
P2. Closing A14 with A14-01 to A14-04 open, five UNKNOWN records and the eleven conflicts unresolved (Document 05, section 11.2).
    (a) close with them open and visible; (b) keep A14 open. Claude suggests (a). It cannot be judged fully before R-1 is decided.

6. WHAT FOLLOWS A PASS (nothing starts before it)
1. Rama's answers on R-1 and R-2, and Rama's explicit approval of the package, with P1 and P2.
2. The approval commit package for your exact-diff review: the record, the STUDY, the AUDIT and the evidence files marked APPROVED;
   the next Decision Register entry and Topic Completion Register version; the other registers only where a decision needs it.
3. Commit, push, your PUSH VERIFIED; then the closure commit (Topic Completion Register only), verified; then the Sources refresh.
A14 is not closed, and no other topic starts, before that.

7. ANSWER ASKED FOR
- PASS or NOT PASS for the package, with one line for each of the eleven files.
- Every REQUIRED and every MINOR point in one list, each with the file, section and exact text (one round, please).
- Your advice on P1 and P2.
- A short plain-English result for Rama: what the package says, any material defect, and what is left open.
END
"""
write(O + f"A14_STEP11_TOPIC_PACKAGE_REVIEW_REQUEST_{ISO}.txt", t)
