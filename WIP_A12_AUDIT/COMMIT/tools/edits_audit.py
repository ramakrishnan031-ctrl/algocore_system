import os
S7, CDATE = os.environ["A12_S7"], os.environ["A12_CDATE"]
EDITS = [
    ("made in this Revision 2 (section 15.4); its confirmation of Revision 2 is pending; not approved.",
     "made in this Revision 2 (section 15.4; D-63); passed by ChatGPT's confirming step-7 review (" + S7 + "); not approved."),
    ("no record, result, label or count changed; the intent-sources file is unchanged (Revision 1).",
     "no record, result, label or count changed; the intent-sources file is unchanged (Revision 1). At the commit, " + CDATE + ", after ChatGPT's confirming step-7 review passed Revision 2: the Status lines of this AUDIT and its evidence file, this AUDIT's Related documents line and sections 15.2 and 15.4 brought up to date for that review and for D-63; no record, result, label or count changed."),
    ("The Decision Register is to record them, with the unfinished closing part, at the AUDIT's commit (proposed D-63).",
     "The Decision Register records them, with the unfinished closing part, as D-63."),
    ("and R2, the exact sequence of the check in section 15.2 and in the proposed D-63. Both are made: section 15.2, Claude's close-out note and the draft of D-63.",
     "and R2, the exact sequence of the check in section 15.2 and in D-63. Both are made: section 15.2, Claude's close-out note and D-63; its confirming review of the same day passed Revision 2 and the draft of D-63."),
    ("and D-62 (the STUDY's check and the count of 19); Rama's instructions of 22-Dec-2026 on the check (section 15.2);",
     "D-62 (the STUDY's check and the count of 19) and D-63 (this AUDIT's check: its models and helpers); Rama's instructions of 22-Dec-2026 on the check (section 15.2);"),
]
