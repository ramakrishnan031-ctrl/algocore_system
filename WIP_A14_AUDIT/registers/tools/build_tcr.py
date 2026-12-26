"""build_tcr.py REGDIR OUTDIR ANSWERS_FILE : the A14 entry of the Topic Completion Register after step 8 (182nd version). Plain strings only."""
import runpy
import sys
from pathlib import Path
F = "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
ANS = runpy.run_path(sys.argv[3])
DAY, ISO = ANS["DAY"], ANS["ISO"]
SPLIT = runpy.run_path("/home/user/a14/reg/tools/split.py")["split"](ANS)
SENT = "submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit."
EDITS = [
    # Status
    ("The AUDIT, with its intent-sources evidence file, was submitted complete for ChatGPT's review. It is committed as DRAFT only after that review has passed it and Rama has "
     "approved the commit; the one combined issue sheet (step 8; M4 of D-61, D1, as D-74, D2 applies it) is next. This version of the entry was submitted, with the AUDIT, for ChatGPT's review of its exact diff "
     "and for Rama's approval of its commit. |",
     "The AUDIT, with its intent-sources evidence file, was committed as DRAFT on 2026-12-25 (`48c7d8ea`), after ChatGPT's review of the complete AUDIT package had passed it and Rama had approved the commit; "
     "ChatGPT verified that commit (PUSH VERIFIED, 25-Dec-2026). The issue discussion (step 8; M4 of D-61, D1, as D-74, D2 applies it) took place on "
     f"{DAY}, in one round: after ChatGPT's review of it, Claude's one combined issue sheet was put to Rama, whose answers were read back and confirmed; they are recorded in the "
     "fields \"Issues raised with Rama\" and \"Open issues\" below, in the Audit Findings Register (A14 section) and in the Open Issues Register (A14-01 to A14-04). Two points about the project's own records (R-1 and R-2, below) "
     "wait for Rama's decision. Next, M5 (steps 9 to 13), not started. This version of the entry was " + SENT + " |"),
    # STUDY
    ("No finding is classified in the STUDY, and it gives no KNOWN DEFECT label; the inherited items keep theirs. No point has been raised with Rama, and the STUDY adds no new question for Rama. |",
     "No finding is classified in the STUDY, and it gives no KNOWN DEFECT label; the inherited items keep theirs. Its points are disposed of in the AUDIT, whose findings and questions were raised with Rama in step 8. |"),
    # AUDIT
    ("Two questions about the intent and the two contested readings are prepared for Rama (section 14), not asked yet; no issue has been raised with Rama yet. |",
     "The two questions about the intent and the two contested readings (section 14) were asked, and the 42 ISSUE findings and the "
     f"five UNKNOWN / NOT ESTABLISHED items put to Rama, in step 8 on {DAY}; the AUDIT is unchanged. |"),
    # Issues raised with Rama; Open issues
    ("| Issues raised with Rama | None yet. |\n| Open issues | No new A14 issue has been raised yet. The 15 entries",
     f"| Issues raised with Rama | Step 8 (D-74, M4), {DAY}, in one round, on one combined issue sheet that ChatGPT had reviewed: the AUDIT's 42 ISSUE findings in 8 "
     "treatment groups (G1 to G8), its two questions (Q-01 and Q-02), its two contested KNOWN DEFECT readings (KD-1 and KD-2; no label is given), its five "
     f"UNKNOWN / NOT ESTABLISHED items and two points about the project's own records (R-1 and R-2). Treatments: {SPLIT}; the T1 treatment of all 42 is agreed (Audit Findings Register, A14 section, 42 entries \"T1 AGREED — CARRIED FORWARD TO "
     "PHASE 2\"), which finally accepts or approves no underlying finding, interpretation or proposed future-system treatment; ChatGPT's recommendation for "
     "each group is recorded there, accepted by Rama as a Phase 2 input for consideration only, not approved. Questions: Rama answered both OPEN (Open Issues Register A14-01 and A14-02); ChatGPT's "
     "suggestion for the new system on each is recorded there on the same terms, not approved. KNOWN DEFECT: Rama answered both contested readings OPEN, neither reading chosen (A14-03 and A14-04); the four labels that the AUDIT gives provisionally (SV-01, DV-01, WT-01 and NC-01) are unchanged. "
     "The five UNKNOWN / NOT ESTABLISHED items (DV-10, WT-14, OW-10, JN-10 and TE-10) stay unchanged, with no treatment, and stay on record for Phase 2. R-1 (whether the eleven conflicts of the sources without a "
     "question get entries of their own; the AUDIT, section 14.3) and R-2 (a note in A06's approved record on what NC-01 shows; the AUDIT, section 14.4): Rama answered both OPEN. Read-back confirmed by Rama. Not asked again: the 15 entries of earlier topics that the field below names. |\n"
     "| Open issues | A14-01 and A14-02 (step 8: the AUDIT's two questions, Q-01 and Q-02, answered OPEN; they bear on SV-04, DV-02 and OW-01). "
     "A14-03 and A14-04 (step 8: the contested KNOWN DEFECT readings KD-1 of DV-02 and KD-2 of WT-05, answered OPEN, neither reading chosen). The treatments of these findings are agreed (Audit Findings "
     "Register). R-1 and R-2 are OPEN too: no register entry is made or ruled out for the eleven conflicts (IC-01, IC-02, IC-05, IC-07, IC-08, IC-10, IC-12, IC-13, IC-17, IC-18 and IC-19, each with its finding in the Audit Findings Register), and no text of A06 is "
     "changed; both are to be put to Rama again before A14's topic package is approved, R-2 with the exact text of the proposed note. The 15 entries"),
    # Revision history (the end of the 181st version)
    ("A14 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     "commit. No other entry or topic changed.",
     "A14 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     f"commit. No other entry or topic changed. Hundred-and-eighty-second version, {ISO}: A14's issue discussion (step 8; D-74, M4) recorded, after Rama confirmed the "
     f"read-back of the answers: the 42 findings with their agreed treatments ({SPLIT}; Audit Findings Register, A14 section), the two questions and "
     "the two contested KNOWN DEFECT readings answered OPEN (Open Issues Register A14-01 to A14-04), and the points R-1 and R-2 left OPEN; the A14 Status, STUDY, AUDIT, Issues raised with Rama and Open issues "
     "fields brought up to date, the Status field also for ChatGPT's verification of the AUDIT commit; A14 stays IN PROGRESS, M5 next. This version was " + SENT
     + " No other entry or topic changed."),
]
t = (Path(sys.argv[1]) / F).read_text(encoding="utf-8")
for a, b in EDITS:
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
(Path(sys.argv[2]) / F).write_text(t, encoding="utf-8")
print("TCR edits", len(EDITS))
