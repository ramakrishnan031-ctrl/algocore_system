"""build_tcr.py REGDIR OUTDIR ANSWERS_FILE : the A20 entry of the Topic Completion Register after step 8 (176th version). Plain strings only."""
import runpy
import sys
from pathlib import Path
F = "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
ANS = runpy.run_path(sys.argv[3])
DAY, ISO = ANS["DAY"], ANS["ISO"]
SPLIT = runpy.run_path("/home/user/a20/reg/tools/split.py")["split"](ANS)
SENT = "submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit."
EDITS = [
    # Status
    ("and the AUDIT, with its intent-sources evidence file, was submitted complete for a fresh review. It is committed as DRAFT only after that review has passed it and Rama has "
     "approved the commit; the one combined issue sheet (step 8; D-72, M4) is next. This version of the entry was submitted, with the AUDIT, for ChatGPT's review of its exact diff "
     "and for Rama's approval of its commit. |",
     "and the AUDIT, with its intent-sources evidence file, was submitted complete for a fresh review. It was committed as DRAFT on 2026-12-24 (`2a64280b`), after that review of "
     "the same day had passed it and Rama had approved the commit; ChatGPT verified that commit (PUSH VERIFIED, 24-Dec-2026). The issue discussion (step 8; D-72, M4) took place on "
     f"{DAY}, in one round: after ChatGPT's review of it, Claude's one combined issue sheet was put to Rama, whose answers were read back and confirmed; they are recorded in the "
     "fields \"Issues raised with Rama\" and \"Open issues\" below, in the Audit Findings Register (A20 section) and in the Open Issues Register (A20-01 to A20-04). Next, M5 (D-72; "
     "steps 9 to 13), not started. This version of the entry was " + SENT + " |"),
    # STUDY
    ("No finding is classified in the STUDY, and no KNOWN DEFECT label is used. No point has been raised with Rama, and none is OPEN FOR RAMA at this stage. |\n"
     "| AUDIT | `A20_AUDIT_2026-12-24.md`",
     "No finding is classified in the STUDY, and no KNOWN DEFECT label is used. Its points are disposed of in the AUDIT, whose findings and questions were raised with Rama "
     "in step 8. |\n| AUDIT | `A20_AUDIT_2026-12-24.md`"),
    # AUDIT
    ("Three questions about the intent and the contested reading are prepared for Rama (section 12), not asked yet; no issue has been raised with Rama yet. |",
     "ChatGPT's fresh review of 24-Dec-2026 passed Revision 1. The three questions about the intent and the contested reading (section 12) were asked, and the 19 ISSUE findings and the "
     f"three UNKNOWN / NOT ESTABLISHED items put to Rama, in step 8 on {DAY}; the AUDIT is unchanged. |"),
    # Issues raised with Rama
    ("| Issues raised with Rama | None yet. |\n| Open issues | No new A20 issue has been raised yet. The 10 entries",
     f"| Issues raised with Rama | Step 8 (D-72, M4), {DAY}, in one round, on one combined issue sheet that ChatGPT had reviewed: the AUDIT's 19 ISSUE findings in 6 "
     "treatment groups (G1 to G6), its three questions (Q-01 to Q-03), its contested KNOWN DEFECT reading (KD-1; no label is given) and its three "
     f"UNKNOWN / NOT ESTABLISHED items. Treatments: {SPLIT}; the T1 treatment of all 19 is agreed (Audit Findings Register, A20 section, 19 entries \"T1 AGREED — CARRIED FORWARD TO "
     "PHASE 2\"), which finally accepts or approves no underlying finding, interpretation or proposed future-system treatment; ChatGPT's recommendation for "
     "each group is recorded there, accepted by Rama as a Phase 2 input for consideration only, not approved. Questions: Rama answered all three OPEN (Open Issues Register A20-01 to A20-03); ChatGPT's "
     "suggestion for the new system on each is recorded there on the same terms, not approved. KNOWN DEFECT: Rama answered the contested reading OPEN, neither reading chosen (A20-04). "
     "The three UNKNOWN / NOT ESTABLISHED items (NT-03, CH-10 and FX-04) stay unchanged, with no treatment, and stay on record for Phase 2. The five conflicts of the sources without a "
     "question (IC-02, IC-03, IC-06, IC-08 and IC-09; the AUDIT, section 12.3) were shown with their findings; they have no register entry and are carried into the RECONCILED TOPIC "
     "RECORD. Read-back confirmed by Rama. Not asked again: the ten entries of earlier topics that the field below names. |\n"
     "| Open issues | A20-01 to A20-03 (step 8: the AUDIT's three questions, Q-01 to Q-03, answered OPEN; they bear on LG-02, NT-01 and CH-04). "
     "A20-04 (step 8: the contested KNOWN DEFECT reading, KD-1, of TR-01, answered OPEN, neither reading chosen). The treatments of these findings are agreed (Audit Findings "
     "Register). The 10 entries"),
    # Revision history (the end of the 175th version)
    ("A20 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     "commit. No other entry or topic changed.",
     "A20 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     f"commit. No other entry or topic changed. Hundred-and-seventy-sixth version, {ISO}: A20's issue discussion (step 8; D-72, M4) recorded, after Rama confirmed the "
     f"read-back of the answers: the 19 findings with their agreed treatments ({SPLIT}; Audit Findings Register, A20 section), and the three questions and "
     "the contested KNOWN DEFECT reading answered OPEN (Open Issues Register A20-01 to A20-04); the A20 Status, STUDY, AUDIT, Issues raised with Rama and Open issues "
     "fields brought up to date, the Status field also for ChatGPT's verification of the AUDIT commit; A20 stays IN PROGRESS, M5 next. This version was " + SENT
     + " No other entry or topic changed."),
]
t = (Path(sys.argv[1]) / F).read_text(encoding="utf-8")
for a, b in EDITS:
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
(Path(sys.argv[2]) / F).write_text(t, encoding="utf-8")
print("TCR edits", len(EDITS))
