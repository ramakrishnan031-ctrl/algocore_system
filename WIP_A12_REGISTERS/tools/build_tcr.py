"""build_tcr.py REGDIR OUTDIR: the A12 entry of the Topic Completion Register after step 8 (152nd version). Plain strings only."""
import sys
from pathlib import Path
F = "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
SENT = "submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit."
EDITS = [
    # Status
    ("the one combined issue sheet (step 8; D-61, M4) is next. This version of the entry was " + SENT + " |",
     "ChatGPT verified that commit (`b5fb9a17`, PUSH VERIFIED, 22-Dec-2026). The issue discussion (step 8; D-61, M4) took place on 22-Dec-2026, in one "
     "round: after ChatGPT's review of it, Claude's one combined issue sheet was put to Rama, who answered it the same day and confirmed the read-back; "
     "the answers are recorded in the fields \"Issues raised with Rama\" and \"Open issues\" below, in the Audit Findings Register (A12 section) and in "
     "the Open Issues Register (A12-01 to A12-15). Next, M5 (D-61; steps 9 to 13), not started. This version of the entry was " + SENT + " |"),
    # STUDY
    ("all carried unchanged; none of the STUDY's other points has been raised with Rama. |",
     "all carried unchanged; the STUDY's other points are disposed of in the AUDIT, whose findings and questions were raised with Rama in step 8. |"),
    # AUDIT
    ("Five draft questions for Rama (section 11; ten records, OIR A11-03 carried in two of them), not asked yet; no issue has been raised with Rama yet. |",
     "Five draft questions for Rama (section 11; ten records, OIR A11-03 carried in two of them): the five questions were asked, and the 92 ISSUE findings, "
     "the KNOWN DEFECT labels and the five UNKNOWN / NOT ESTABLISHED items put to Rama, in step 8 on 22-Dec-2026; OIR A11-03 was not asked again; the AUDIT is "
     "unchanged. |"),
    # Issues raised with Rama
    ("| Issues raised with Rama | None yet. |\n| Open issues | None yet for A12. The open issues of earlier topics",
     "| Issues raised with Rama | Step 8 (D-61, M4), 22-Dec-2026, in one round, on one combined issue sheet that ChatGPT had reviewed: the AUDIT's 92 ISSUE "
     "findings in 14 treatment groups (TG1 to TG14), its five questions (Q-01 to Q-05), its KNOWN DEFECT labels (4 given, 9 contested) and its five UNKNOWN / "
     "NOT ESTABLISHED items. Treatments: Rama chose T1 for the groups TG1 to TG13 (87 findings) and T2 for the group TG14 (5 findings: AM-01, AM-09, AM-11, "
     "EQ-16 and AR-03), no finding split out; all 92 are agreed (Audit Findings Register, A12 section, 92 entries AGREED); ChatGPT's recommendation for each "
     "of the 13 T1 groups is carried forward as a Phase 2 consideration, not approved. Questions: Rama answered all five OPEN, every part (Open Issues "
     "Register A12-01 to A12-05). KNOWN DEFECT: Rama answered the nine contested readings (KD-1 to KD-9) OPEN, neither reading chosen (A12-06 to A12-14), and "
     "agreed with the four labels given (AM-02, AM-06, EQ-13 and EQ-21), which stay provisional, as the AUDIT records them. The five UNKNOWN / NOT ESTABLISHED "
     "items (AM-10, AM-12, EQ-22, AR-24 and EJ-13) stay unchanged, with no treatment. Read-back confirmed by Rama on 22-Dec-2026. Not asked: the AUDIT's OPEN "
     "QUESTION in record EJ-07, for the broker's documentation (A12-15), which is no answer or decision of Rama's; and OIR A11-03, which stays OPEN FOR RAMA "
     "under its own A11 entry, unchanged. |\n"
     "| Open issues | A12-01 to A12-05 (step 8: the AUDIT's five questions, Q-01 to Q-05, answered OPEN, every part; the treatments of the ISSUE findings they "
     "bear on are T1, agreed). A12-06 to A12-14 (step 8: the nine contested KNOWN DEFECT readings, KD-1 to KD-9, of AM-08, EQ-02, EQ-19, EQ-09, AR-28, AR-29, "
     "AR-44, EQ-28 and AR-46, answered OPEN, neither reading chosen; the treatments of these findings are T1, agreed). A12-15 (the AUDIT's OPEN QUESTION in "
     "record EJ-07, whether the broker's `realised` figure is before or after charges: derived from the AUDIT, for the broker's documentation, not asked of "
     "Rama). The open issues of earlier topics"),
    # Revision history (the end of the 151st version)
    ("A12 stays IN PROGRESS, the combined issue sheet next. This version was " + SENT + " No other entry or topic changed.",
     "A12 stays IN PROGRESS, the combined issue sheet next. This version was " + SENT + " No other entry or topic changed. Hundred-and-fifty-second version, "
     "2026-12-22: A12's issue discussion (step 8; D-61, M4) recorded, after Rama confirmed the read-back of the answers the same day: the 92 findings with "
     "their agreed treatments (T1 for 87, T2 for 5; Audit Findings Register, A12 section), the five questions and the nine contested KNOWN DEFECT readings "
     "answered OPEN (Open Issues Register A12-01 to A12-14), and the AUDIT's OPEN QUESTION for the broker's documentation, not asked (A12-15); the A12 "
     "Status, STUDY, AUDIT, Issues raised with Rama and Open issues fields brought up to date, the Status field also for ChatGPT's verification of the AUDIT "
     "commit; A12 stays IN PROGRESS, M5 next. This version was " + SENT + " No other entry or topic changed."),
]
t = (Path(sys.argv[1]) / F).read_text(encoding="utf-8")
for a, b in EDITS:
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
(Path(sys.argv[2]) / F).write_text(t, encoding="utf-8")
print("TCR edits", len(EDITS))
