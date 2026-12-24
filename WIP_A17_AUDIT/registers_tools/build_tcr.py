"""build_tcr.py REGDIR OUTDIR ANSWERS_FILE : the A17 entry of the Topic Completion Register after step 8 (170th version). Plain strings only."""
import runpy
import sys
from pathlib import Path
F = "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
ANS = runpy.run_path(sys.argv[3])
DAY, ISO = ANS["DAY"], ANS["ISO"]
SPLIT = runpy.run_path("/home/user/a17/registers/tools/split.py")["split"](ANS)
SENT = "submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit."
EDITS = [
    # Status
    ("The AUDIT, with its intent-sources evidence file, was submitted complete for ChatGPT's review (step 7), corrected after the first review of 24-Dec-2026 had not "
     "passed it, and submitted again; it is committed as DRAFT only after ChatGPT's review has passed it and Rama has approved the commit; the one combined issue sheet "
     "(step 8; D-70, M4) is next. This version of the entry was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its commit. |",
     "The AUDIT, with its intent-sources evidence file, was corrected after ChatGPT's first review of 24-Dec-2026 (step 7) had not passed it, and was committed as DRAFT "
     "on 2026-12-24 (`7b4de24b`), after ChatGPT's second review of the same day had passed it and Rama had approved the commit; ChatGPT verified that commit (PUSH "
     f"VERIFIED, 24-Dec-2026). The issue discussion (step 8; D-70, M4) took place on {DAY}, in one round: after ChatGPT's review of it, Claude's one combined issue sheet "
     "was put to Rama, whose answers were read back and confirmed; they are recorded in the fields \"Issues raised with Rama\" and \"Open issues\" below, in the "
     "Audit Findings Register (A17 section) and in the Open Issues Register (A17-01 to A17-10). Next, M5 (D-70; steps 9 to 13), not started. This version of the entry was "
     + SENT + " |"),
    # STUDY
    ("No finding is classified in the STUDY, and no KNOWN DEFECT label is used. No point has been raised with Rama, and none is OPEN FOR RAMA at this stage. |\n"
     "| AUDIT | `A17_AUDIT_2026-12-24.md`",
     "No finding is classified in the STUDY, and no KNOWN DEFECT label is used. Its points are disposed of in the AUDIT, whose findings and questions were raised with Rama "
     "in step 8. |\n| AUDIT | `A17_AUDIT_2026-12-24.md`"),
    # AUDIT
    ("and both files were submitted for a fresh review. Results: 76 records", "and ChatGPT's second review of the same day passed both files. Results: 76 records"),
    ("The questions about the intent and the contested readings are prepared for Rama (section 11), not asked yet; no issue has been raised with Rama yet. |",
     "The five questions and the five contested readings (section 11) were asked, and the 41 ISSUE findings and the four UNKNOWN / NOT ESTABLISHED items put to Rama, in "
     f"step 8 on {DAY}; the AUDIT is unchanged. |"),
    # Issues raised with Rama
    ("| Issues raised with Rama | None yet. |\n| Open issues | No new A17 issue has been raised yet. The 14 entries",
     f"| Issues raised with Rama | Step 8 (D-70, M4), {DAY}, in one round, on one combined issue sheet that ChatGPT had reviewed: the AUDIT's 41 ISSUE findings in 11 "
     "treatment groups (G1 to G11), its five questions (Q-01 to Q-05), its five contested KNOWN DEFECT readings (KD-1 to KD-5; no label is given) and its four "
     f"UNKNOWN / NOT ESTABLISHED items. Treatments: {SPLIT}; the T1 treatment of all 41 is agreed (Audit Findings Register, A17 section, 41 entries \"T1 AGREED — CARRIED FORWARD TO PHASE 2\"), which finally accepts or approves no underlying finding, interpretation or proposed future-system treatment; ChatGPT's recommendation for "
     "each group is recorded there, not approved. Questions: Rama answered all five OPEN (Open Issues Register A17-01 to A17-05); ChatGPT's "
     "suggestion for the new system on each is recorded there, not approved. KNOWN DEFECT: Rama answered the five contested readings OPEN, neither reading chosen (A17-06 "
     "to A17-10). The four UNKNOWN / NOT ESTABLISHED items (UN-10, DH-12, SE-13 and DD-10) stay unchanged, with no treatment, and stay on record for Phase 2. Read-back confirmed by Rama. Not asked again: "
     "the 20 entries of earlier topics that the AUDIT's section 11.3 names. |\n"
     "| Open issues | A17-01 to A17-05 (step 8: the AUDIT's five questions, Q-01 to Q-05, answered OPEN; they bear on UN-07, DH-01, DH-02, UN-04, DH-08, DD-01 and DD-05). "
     "A17-06 to A17-10 (step 8: the five contested KNOWN DEFECT readings, KD-1 to KD-5, of UN-06, DH-05, SE-01, SE-03 and SE-12, "
     "in this order, answered OPEN, neither reading chosen). The treatments of these findings are agreed (Audit Findings Register). The 14 entries"),
    # Revision history (the end of the 169th version)
    ("A17 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     "commit. No other entry or topic changed.",
     "A17 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     f"commit. No other entry or topic changed. Hundred-and-seventieth version, {ISO}: A17's issue discussion (step 8; D-70, M4) recorded, after Rama confirmed the "
     f"read-back of the answers: the 41 findings with their agreed treatments ({SPLIT}; Audit Findings Register, A17 section), and the five questions and "
     "the five contested KNOWN DEFECT readings answered OPEN (Open Issues Register A17-01 to A17-10); the A17 Status, STUDY, AUDIT, Issues raised with Rama and Open issues "
     "fields brought up to date, the Status field also for ChatGPT's verification of the AUDIT commit; A17 stays IN PROGRESS, M5 next. This version was " + SENT
     + " No other entry or topic changed."),
]
t = (Path(sys.argv[1]) / F).read_text(encoding="utf-8")
for a, b in EDITS:
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
(Path(sys.argv[2]) / F).write_text(t, encoding="utf-8")
print("TCR edits", len(EDITS))
