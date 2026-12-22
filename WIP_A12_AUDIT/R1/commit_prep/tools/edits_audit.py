import os
S7, CDATE = os.environ["A12_S7"], os.environ["A12_CDATE"]
EDITS = [
    ("every finding resolved in Revision 1 (section 15.2); not yet reviewed by ChatGPT (step 7); not approved.",
     "every finding resolved in Revision 1 (section 15.2; D-63); passed by ChatGPT's step-7 review (" + S7 + "); not approved."),
    ("KNOWN DEFECT (provisional) given 4 and contested 9, so 4 to 13 (section 14).",
     "KNOWN DEFECT (provisional) given 4 and contested 9, so 4 to 13 (section 14). At the commit, " + CDATE + ", after ChatGPT's step-7 review passed Revision 1: the Status lines of this AUDIT and its evidence file and section 15.2 brought up to date for that review and for D-63; no record, result, label or count changed."),
    ("Two helpers in place of one for the second step is Rama's own instruction; it is to be recorded in the Decision Register with the AUDIT's commit, as D-62 did for the STUDY.",
     "Two helpers in place of one for the second step is Rama's own instruction; it is recorded, with the change of models, as D-63."),
    ("and D-62 (the STUDY's check and the count of 19); Rama's instructions of 22-Dec-2026 on the check (section 15.2);",
     "D-62 (the STUDY's check and the count of 19) and D-63 (this AUDIT's check: its models and helpers); Rama's instructions of 22-Dec-2026 on the check (section 15.2);"),
]
