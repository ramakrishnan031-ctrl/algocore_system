"""AUDIT Revision 2: ChatGPT's step-7 review of 22-Dec-2026 (R1, R2, P5). Exact once-only replacements in the drafts."""
D = "/home/user/a12_work/audit/draft/"
def sub(name, pairs):
    p = D + name; t = open(p, encoding="utf-8").read()
    for old, new in pairs:
        n = t.count(old)
        assert n == 1, (name, n, old[:90])
        t = t.replace(old, new)
    open(p, "w", encoding="utf-8").write(t); print(name, len(pairs))

sub("front.md", [
 ("(Document 04, section 4, step 6; D-61, M3), Revision 1; checked independently on 22-Dec-2026, every finding resolved in Revision 1 (section 15.2); not yet reviewed by ChatGPT (step 7); not approved.",
  "(Document 04, section 4, step 6; D-61, M3), Revision 2; checked independently on 22-Dec-2026, every finding resolved in Revision 1 (section 15.2); ChatGPT's step-7 review of 22-Dec-2026 of Revision 1 found no further required technical correction and required two corrections to the record of the check, made in this Revision 2 (section 15.4); its confirmation of Revision 2 is pending; not approved."),
 ("KNOWN DEFECT (provisional) given 4 and contested 9, so 4 to 13 (section 14).",
  "KNOWN DEFECT (provisional) given 4 and contested 9, so 4 to 13 (section 14). Revision 2, 22-Dec-2026, after ChatGPT's step-7 review of Revision 1 (section 15.4): section 15.2 and the D-61 line of section 1.5 state the sequence of the check exactly and what the first helper's report lacks; the draft question Q-03 names its two cases (sections 6.8 and 11.1); section 15.4 added; no record, result, label or count changed; the intent-sources file is unchanged (Revision 1)."),
 ("The independent check ran on Rama's GO, from a brief and a SHA-256 list (direction, R3; section 15.2); the helpers wrote findings only.",
  "The independent check by one helper ran on Rama's GO, from a brief and a SHA-256 list (direction, R3); two further helpers then verified its findings on sections 5 to 8, on Rama's instruction (section 15.2); none of the three drafted."),
])
Q_OLD = "When an exit of the end of the day, or an emergency exit of the reconciler, cannot use a limit price (no price available, or a limit has not filled in time), what should happen: a market order with a protection band, or stop and alert you?"
Q_NEW = "An exit of the end of the day, or an emergency exit of the reconciler, can be left without a working limit order in two cases: (i) no usable price is available; (ii) a limit order has not filled before its deadline. What should happen in each case: a market order with a protection band, or stop and alert you? The answer may be the same for both cases or different."
sub("back_a.md", [(Q_OLD, Q_NEW)])
sub("part_EQ.md", [(Q_OLD, Q_NEW)])

b = open(D + "back_b.md", encoding="utf-8").read()
def line(start):
    L = [l for l in b.split("\n") if l.startswith(start)]
    assert len(L) == 1, (start, len(L)); return L[0]
sub("back_b.md", [
 (", which replaced the brief's \"Opus 5.5\".", ", which replaced the \"Opus 5.5\" of the brief and of D-61 D2."),
 (line("- **The check.** One helper"),
  "- **The first check (one helper, as D-61 M3 provides).** One helper, started at 09:06 IST, worked through the first version (AUDIT SHA-256 `b9b34c82...`, intent-sources file `b1100826...`) against the baseline. Its findings C-001 to C-149 (98 REQUIRED, 51 MINOR) stand under a heading for each part of the submission: sections 5, 6, 7 and 8, section 4, the intent-sources file with section 3, sections 1 to 3 and 9 to 16, and the completeness of the 13 A12 files, whose reading its working notes record file by file. At 11:40 IST Rama stopped the run because of the delay and wrote: \"please use 2 agents at a time instead of I was already selected 1 agent option, getting so much delay\". The 149 findings were written by then; the last 21, in the helper's working file since 11:38 IST, were added to the findings file and saved by Claude after the stop, unchanged.\n"
  "- **What the first check did not write.** The run was stopped before its closing part. Its file still carries the interim header, and it has no end time, no counts of what was checked, no list of the records and rows checked without a finding, no re-derived totals (the brief's steps A1, A2 and A6 and section 14) and no list of what was not re-checked. Its coverage is therefore documented by its headings, findings and working notes, not record by record. Claude's close-out note (working material, D-17) lists each missing item and what the surviving records support; the helper's own file is not changed."),
 (line("- **The verification.** On Rama's instruction"),
  "- **The added verification (two helpers at the same time).** On Rama's instruction of 11:40 IST two further helpers ran together, 11:43 to 12:47 IST. They did not replace the first check and did not repeat it: each re-read the baseline for its share of the first check's findings on sections 5 to 8. A (parts AM and EQ), 64 findings: 44 confirmed, 20 confirmed with a correction, none refuted, 6 further points (CA-001 to CA-006). B (parts AR and EJ), 56 findings: 28 confirmed, 28 confirmed with a correction, none refuted, 6 further points (CB-001 to CB-006).\n"
  "- **Claude's own verification.** The other 29 findings (C-100 to C-128: section 4, the intent-sources file with section 3, and sections 1 to 3 and 9 to 16) were re-verified by Claude, the author of this AUDIT, not by a second helper."),
 (line("- **Departure from D-61 M3.**"),
  "- **Against D-61.** The one checker of D-61 M3 ran; its closing part was not completed. The verification by two helpers is an addition to D-61 M3, and the change of models a change to D-61 D2, both on Rama's instruction. The Decision Register is to record them, with the unfinished closing part, at the AUDIT's commit (proposed D-63)."),
 ("and applied in this Revision 1;", "and applied in Revision 1;"),
 ("\n## 16. Evidence index",
  "\n### 15.4 ChatGPT's step-7 review of Revision 1 (22-Dec-2026)\n\n"
  "- **Result:** \"NOT PASS YET\". The six hashes sent matched. The review found no further required technical correction in the AUDIT or the intent-sources file; it is a review of documents and evidence, not a second reading of the legacy code. It required two corrections to the record of the check: R1, a close-out note for the first helper's unfinished report, and R2, the exact sequence of the check in section 15.2 and in the proposed D-63. Both are made: section 15.2, Claude's close-out note and the draft of D-63.\n"
  "- **Its answers to the points of section 15.3.** Points 1 and 2: the four KNOWN DEFECTs stay given (provisional) and the nine contested records stay contested, with both readings and outcomes carried into the combined issue sheet. Point 5: the committed STUDY is not revised now; section 13 stays the record of the 29 additions and corrections, and the relevant ones go into a revised STUDY at D-61 M5 only if the final package review and Rama's approval support it. Point 4: the columns of section 12 are accepted; the remaining fields and Rama's treatment and status are added at M5. Point 7: the five questions are accepted; on its suggestion Q-03 now names its two cases separately. None of these answers is a decision of Rama's.\n"
  "\n## 16. Evidence index"),
 ("the check's brief, findings, two verification files and resolution file,",
  "the check's two briefs, findings, two verification files, close-out note and resolution file, ChatGPT's reviews,"),
])
