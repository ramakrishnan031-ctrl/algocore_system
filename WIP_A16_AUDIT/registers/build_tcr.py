"""build_tcr.py REGDIR OUTDIR ANSWERS_FILE : the A16 entry of the Topic Completion Register after step 8 (164th version). Plain strings only."""
import runpy
import sys
from pathlib import Path
F = "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
ANS = runpy.run_path(sys.argv[3])
DAY, ISO = ANS["DAY"], ANS["ISO"]
SPLIT = runpy.run_path("/home/user/a16_work/registers/tools/split.py")["split"](ANS)
SENT = "submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit."
EDITS = [
    # Status
    ("The AUDIT, with its intent-sources evidence file, was submitted complete for ChatGPT's review (step 7) and is committed as DRAFT only after that review has "
     "passed it and Rama has approved the commit; the one combined issue sheet (step 8; D-67, M4) is next. This version of the entry was submitted, with the AUDIT, "
     "for ChatGPT's review of its exact diff and for Rama's approval of its commit. |",
     "The AUDIT, with its intent-sources evidence file, was committed as DRAFT on 2026-12-23 (`4e488a30`), after ChatGPT's review of the same day (step 7) had passed "
     "it and Rama had approved the commit; ChatGPT verified that commit (PUSH VERIFIED, 23-Dec-2026). The issue discussion (step 8; D-67, M4) took place on "
     f"{DAY}, in one round: after ChatGPT's review of it, Claude's one combined issue sheet was put to Rama, whose answers were read back once and "
     "confirmed; they are recorded in the fields \"Issues raised with Rama\" and \"Open issues\" below, in the Audit Findings Register (A16 section) and in the "
     "Open Issues Register (A16-01 to A16-16). Next, M5 (D-67; steps 9 to 13), not started. This version of the entry was " + SENT + " |"),
    # STUDY
    ("No point has been raised with Rama; one point, the use of the officer's report of 01-Oct-2026 as evidence, is OPEN FOR RAMA and goes into A16's issue sheet. |",
     "Its points are disposed of in the AUDIT, whose findings and questions were raised with Rama in step 8; one point, the use of the officer's report of 01-Oct-2026 as "
     "evidence, was the AUDIT's question Q-05, answered OPEN (Open Issues Register A16-05). |"),
    # AUDIT
    ("The questions about the intent and the contested readings are prepared for Rama (section 10), not asked yet; no issue has been raised with Rama yet. |",
     "The five questions and the eleven contested readings (section 10) were asked, and the 52 ISSUE findings and the two UNKNOWN / NOT ESTABLISHED items put to Rama, in "
     f"step 8 on {DAY}; the AUDIT is unchanged. |"),
    # Issues raised with Rama
    ("| Issues raised with Rama | None yet. |\n| Open issues | No new A16 issue has been raised yet. The 19 entries",
     f"| Issues raised with Rama | Step 8 (D-67, M4), {DAY}, in one round, on one combined issue sheet that ChatGPT had reviewed: the AUDIT's 52 ISSUE findings in 10 "
     "treatment groups (G1 to G10), its five questions (Q-01 to Q-05), its eleven contested KNOWN DEFECT readings (KD-1 to KD-11; no label is given) and its two "
     f"UNKNOWN / NOT ESTABLISHED items. Treatments: {SPLIT}; all 52 are agreed (Audit Findings Register, A16 section, 52 entries AGREED); ChatGPT's recommendation for "
     "each group is recorded there, not approved. Questions: Rama answered all five OPEN (Open Issues Register A16-01 to A16-05); ChatGPT's "
     "suggestion for the new system on each is recorded there, not approved. KNOWN DEFECT: Rama answered the eleven contested readings OPEN, neither reading chosen (A16-06 "
     "to A16-16). The two UNKNOWN / NOT ESTABLISHED items (SD-15 and JR-17) stay unchanged, with no treatment. Read-back confirmed by Rama. Not asked again: the 27 entries "
     "of earlier topics that the AUDIT's section 10.3 names; A07's open question IC-009 stays with A07. |\n"
     "| Open issues | A16-01 to A16-05 (step 8: the AUDIT's five questions, Q-01 to Q-05, answered OPEN; they bear on SD-09, CW-02, JR-01, JR-05, CW-03 and JR-17). "
     "A16-06 to A16-16 (step 8: the eleven contested KNOWN DEFECT readings, KD-1 to KD-11, of SD-07, JR-07, CW-01, CW-14, CW-17, CW-20, JR-02, JR-08, JR-15, JR-18 and CW-21, "
     "in this order, answered OPEN, neither reading chosen). The treatments of these findings are agreed (Audit Findings Register). The 19 entries"),
    # Revision history (the end of the 163rd version)
    ("A16 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     "commit. No other entry or topic changed.",
     "A16 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     f"commit. No other entry or topic changed. Hundred-and-sixty-fourth version, {ISO}: A16's issue discussion (step 8; D-67, M4) recorded, after Rama confirmed the "
     f"read-back of the answers: the 52 findings with their agreed treatments ({SPLIT}; Audit Findings Register, A16 section), and the five questions and "
     "the eleven contested KNOWN DEFECT readings answered OPEN (Open Issues Register A16-01 to A16-16); the A16 Status, STUDY, AUDIT, Issues raised with Rama and Open issues "
     "fields brought up to date, the Status field also for ChatGPT's verification of the AUDIT commit; A16 stays IN PROGRESS, M5 next. This version was " + SENT
     + " No other entry or topic changed."),
]
t = (Path(sys.argv[1]) / F).read_text(encoding="utf-8")
for a, b in EDITS:
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
(Path(sys.argv[2]) / F).write_text(t, encoding="utf-8")
print("TCR edits", len(EDITS))
