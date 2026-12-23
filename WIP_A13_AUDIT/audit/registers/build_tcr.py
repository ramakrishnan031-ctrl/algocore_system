"""build_tcr.py REGDIR OUTDIR KE14: the A13 entry of the Topic Completion Register after step 8 (158th version). Plain strings only."""
import sys
from pathlib import Path
F = "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
KE14 = sys.argv[3]
assert KE14 in ("T1", "T2")
SENT = "submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit."
TR = ("Rama chose T1 for each of the groups G1 to G11 (48 findings), no finding split out" if KE14 == "T1" else
      "Rama chose T1 for each of the groups G1 to G11 except the finding KE-14 (47 findings), and T2 (agreed, not carried forward) for KE-14")
TRH = "T1 for all 48" if KE14 == "T1" else "T1 for 47, T2 for KE-14"
EDITS = [
    # Status
    ("The AUDIT, with its intent-sources evidence file, was submitted complete for ChatGPT's review (step 7) and is committed as DRAFT only after that review has "
     "passed it and Rama has approved the commit; the one combined issue sheet (step 8; D-65, M4) is next. This version of the entry was submitted, with the AUDIT, "
     "for ChatGPT's review of its exact diff and for Rama's approval of its commit. |",
     "The AUDIT, with its intent-sources evidence file, was committed as DRAFT on 2026-12-23 (`8ff645b0`), after ChatGPT's review of the same day (step 7) had passed "
     "it and Rama had approved the commit; ChatGPT verified that commit (PUSH VERIFIED, 23-Dec-2026). The issue discussion (step 8; D-65, M4) took place on "
     "23-Dec-2026, in one round: after ChatGPT's review of it, Claude's one combined issue sheet was put to Rama, who answered it the same day and confirmed the "
     "read-back; the answers are recorded in the fields \"Issues raised with Rama\" and \"Open issues\" below, in the Audit Findings Register (A13 section) and in the "
     "Open Issues Register (A13-01 to A13-06). Next, M5 (D-65; steps 9 to 13), not started. This version of the entry was " + SENT + " |"),
    # STUDY
    ("No point has been raised with Rama; OIR A11-04, A12-05 and A12-07 are carried unchanged. |",
     "Its points are disposed of in the AUDIT, whose findings and questions were raised with Rama in step 8; OIR A11-04, A12-05 and A12-07 are carried unchanged. |"),
    # AUDIT
    ("Three questions about the intent and the three contested readings are prepared for Rama (section 10), not asked yet; no issue has been raised with Rama yet. |",
     "The three questions about the intent and the three contested readings (section 10) were asked, and the 48 ISSUE findings and the three UNKNOWN / NOT ESTABLISHED "
     "items put to Rama, in step 8 on 23-Dec-2026; the AUDIT is unchanged. |"),
    # Issues raised with Rama
    ("| Issues raised with Rama | No new A13 issue has been raised yet. |\n| Open issues | No new A13 issue has been created yet. Existing entries of earlier topics",
     "| Issues raised with Rama | Step 8 (D-65, M4), 23-Dec-2026, in one round, on one combined issue sheet that ChatGPT had reviewed: the AUDIT's 48 ISSUE findings in 11 "
     "treatment groups (G1 to G11), its three questions (Q-01 to Q-03), its three contested KNOWN DEFECT readings (KD-1 to KD-3; no label is given) and its three "
     "UNKNOWN / NOT ESTABLISHED items. Treatments: " + TR + "; all 48 are agreed (Audit Findings Register, A13 section, 48 entries AGREED); ChatGPT's recommendation for "
     "each group is carried forward as a Phase 2 consideration, not approved. Questions: Rama answered all three OPEN (Open Issues Register A13-01 to A13-03); ChatGPT's "
     "suggestion for the new system on each is recorded there, not approved. KNOWN DEFECT: Rama answered the three contested readings OPEN, neither reading chosen (A13-04 "
     "to A13-06). Rama's reason: the historical questions of A01 to A20 are to be answered together during Phase 2. The three UNKNOWN / NOT ESTABLISHED items (KE-19, "
     "BK-10 and RV-16) stay unchanged, with no treatment. Read-back confirmed by Rama on 23-Dec-2026. Not asked again: the 41 entries of earlier topics that the AUDIT's "
     "section 10.3 names. |\n"
     "| Open issues | A13-01 to A13-03 (step 8: the AUDIT's three questions, Q-01 to Q-03, answered OPEN; the treatments of the ISSUE findings they bear on, RV-07, RV-01, "
     "RV-15, BK-04 and RV-14, are T1, agreed). A13-04 to A13-06 (step 8: the three contested KNOWN DEFECT readings, KD-1 to KD-3, of KE-04, KE-09 and RV-10, answered OPEN, "
     "neither reading chosen; the treatments of these findings are T1, agreed). Existing entries of earlier topics"),
    # Revision history (the end of the 157th version)
    ("A13 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     "commit. No other entry or topic changed.",
     "A13 stays IN PROGRESS, the combined issue sheet next. This version was submitted, with the AUDIT, for ChatGPT's review of its exact diff and for Rama's approval of its "
     "commit. No other entry or topic changed. Hundred-and-fifty-eighth version, 2026-12-23: A13's issue discussion (step 8; D-65, M4) recorded, after Rama confirmed the "
     "read-back of the answers the same day: the 48 findings with their agreed treatments (" + TRH + "; Audit Findings Register, A13 section), and the three questions and "
     "the three contested KNOWN DEFECT readings answered OPEN (Open Issues Register A13-01 to A13-06); the A13 Status, STUDY, AUDIT, Issues raised with Rama and Open issues "
     "fields brought up to date, the Status field also for ChatGPT's verification of the AUDIT commit; A13 stays IN PROGRESS, M5 next. This version was " + SENT
     + " No other entry or topic changed."),
]
t = (Path(sys.argv[1]) / F).read_text(encoding="utf-8")
for a, b in EDITS:
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
(Path(sys.argv[2]) / F).write_text(t, encoding="utf-8")
print("TCR edits", len(EDITS))
