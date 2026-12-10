# Revision 2 of the A10 RECONCILED TOPIC RECORD (approval, D-51), applied to Revision 1 (sha 63ee15ac...).
import hashlib


class Rec:
    def __init__(self, s):
        self.s = s

    def rep(self, old, new, count=1):
        n = self.s.count(old)
        assert n == count, ('REC', n, old[:140])
        self.s = self.s.replace(old, new)


AE16_OLD_T = '(latent; with MATCH parts; KNOWN DEFECT contested, not given)'
AE16_NEW_T = '(with MATCH parts; KNOWN DEFECT contested, not given)'
AE36_OLD_T = '(latent; proposed ISSUE) (added at check: AE-M01)'
AE36_NEW_T = "(counted as ISSUE: Claude's independent check, CD-6) (added at check: AE-M01)"
D51 = 'D-51'


def build_record(text, hashes, audit_s, is_s, ic011_new_cell):
    r = Rec(text)
    assert hashlib.sha256(text.encode('utf-8')).hexdigest() == '63ee15ac9367a07805be46f33ac0022d756880647c028a42a6c01536a3c255a2'

    # ---- header
    r.rep("**Status:** DRAFT — the RECONCILED TOPIC RECORD of topic A10 (Document 04, section 4, steps 9 and 10), for ChatGPT's package review",
          "**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A10 (Document 04, section 4, steps 9 and 10), the topic's authoritative document, approved by Rama on 2026-12-10 with the A10 topic package (Decision Register, D-51), after ChatGPT's review of every package file")
    r.rep("section 9's note on the two records names the two table cells and IC-011; no result, classification, severity word, latent label, KNOWN DEFECT disposition, treatment, status, count or ID changed.",
          "section 9's note on the two records names the two table cells and IC-011; no result, classification, severity word, latent label, KNOWN DEFECT disposition, treatment, status, count or ID changed."
          " Revision 2, 2026-12-11, after ChatGPT's PASS of Revision 1 and Rama's approval of the package: Rama's decisions of"
          " 10-Dec-2026 on section 22.1 (P1 option (b), P2 option (a), P3 option (b), P4 option (a), P5 option (A)) recorded under"
          " each point and where they bear (sections 1.1, 9, 10, 11, 13, 14, 15.2, 19 and 22.2); under P1 (b) this record quotes"
          " AE-16's and AE-36's titles and IC-011 as the AUDIT's Revision 5 and the intent-sources file word them after the"
          " approval's alignment, the wording as committed at `c1785df` kept where this record states the difference; section 16"
          " records that the Topic Completion Register entered ChatGPT's checks of `60550d9` and `0899107` at the package"
          " submission (`90c9bc9`); sections 23 and 24 brought to the approved position (the closure wording; the hashes of the"
          " files as marked APPROVED, beside those at `0899107`); the Sources line notes that the STUDY and the AUDIT are marked"
          " APPROVED with this record, the AUDIT as Revision 5; status marked APPROVED; no finding, count, classification,"
          " treatment or open item changed.")
    r.rep("through `A10_STUDY_2026-12-09.md` (Revision 3, committed at `2a43913` as DRAFT; passed by",
          "through `A10_STUDY_2026-12-09.md` (Revision 3, committed at `2a43913` as DRAFT and marked APPROVED with this record; passed by")
    r.rep("Revision 2 and Revision 3 had not passed them; its check of the pushed commit passed on 10-Dec-2026) and the seven evidence files in this topic's `evidence/` folder (the six STUDY evidence files, committed at `2a43913`; the intent-sources file, committed at `c1785df`; section 24)",
          "Revision 2 and Revision 3 had not passed them; its check of the pushed commit passed on 10-Dec-2026; marked APPROVED with this record as Revision 5, which aligns the wording of AE-16 and AE-36 by Rama's decision on point P1, section 22.1) and the seven evidence files in this topic's `evidence/` folder (the six STUDY evidence files, committed at `2a43913`; the intent-sources file, committed at `c1785df`; all marked APPROVED with this record, the intent-sources file with IC-011 aligned under point P1; section 24)")
    r.rep("D-44 (P4), D-45, D-46, D-48, D-49 and D-50; the A01 to A09",
          "D-44 (P4), D-45, D-46, D-48, D-49, D-50 and D-51 (the approval of this package); the A01 to A09")

    # ---- 1.1
    r.rep("Where the AUDIT itself words a record's severity in two ways (AE-16 and AE-36), both are given and the difference is put to Rama (section 22.1, point P1); no severity is chosen here.",
          "Where the AUDIT as committed at `c1785df` worded a record's severity in two ways (AE-16 and AE-36), the difference was put to Rama (section 22.1, point P1); by his decision (option (b); D-51) the AUDIT's Revision 5 words both records as Claude's independent check does (CD-11: no severity word), and this record quotes that wording; no severity is chosen here.")

    # ---- 9: the AE-16 / AE-36 bullet
    r.rep("- **The AE-16 and AE-36 severity wording (records point; not resolved here).** The table above, AUDIT 11.1 and CD-11 give AE-16 and AE-36 \"no severity word\"; their severity fields say so (\"no severity word (Claude's independent check, CD-11: a delay is not a kind that the section 1.6 definition of \"latent\" lists)\" for AE-16, AUDIT line 892; \"no severity word (Claude's independent check, CD-11)\" for AE-36, AUDIT line 905). Their titles and result fields, as committed, still say \"latent\": AE-16's title ends \"(latent; with MATCH parts; KNOWN DEFECT contested, not given)\" (AUDIT line 882) and its result field opens \"ISSUE (latent), with MATCH parts.\" (AUDIT line 890); AE-36's title, before its two markers (added at check; POINT FOR CLAUDE), ends \"(latent; proposed ISSUE)\" (AUDIT line 898) and its result field, headed \"Result and classification (proposed at check)\", opens \"ISSUE (latent).\" (AUDIT line 904). AE-16's result is also repeated, with \"latent\", in two disposition cells (AUDIT 4.1 and 5.2.3, lines 356 and 633: \"AE-16 (ISSUE (latent), with MATCH parts; the IST `now` a MATCH part)\"), and the intent-sources file's IC-011 repeats AE-36's wording (section 13). The Audit Findings Register quotes the records as committed and keeps \"the difference ... for the RECONCILED TOPIC RECORD\" (Audit Findings Register, A10 \"How this section is built\"); its note names AE-16's title but not AE-36's, which also says \"latent\" (step-9 results, point R2). This record changes neither wording and chooses no severity: the point is put to Rama in section 22.1 (P1).",
          "- **The AE-16 and AE-36 severity wording (a records point, settled at approval: section 22.1, point P1, option (b)).** The table above, AUDIT 11.1 and CD-11 give AE-16 and AE-36 \"no severity word\"; their severity fields say so (\"no severity word (Claude's independent check, CD-11: a delay is not a kind that the section 1.6 definition of \"latent\" lists)\" for AE-16, AUDIT line 892; \"no severity word (Claude's independent check, CD-11)\" for AE-36, AUDIT line 905). Their titles and result fields, as committed at `c1785df`, still said \"latent\": AE-16's title ended \"(latent; with MATCH parts; KNOWN DEFECT contested, not given)\" (AUDIT line 882) and its result field opened \"ISSUE (latent), with MATCH parts.\" (AUDIT line 890); AE-36's title, before its two markers (added at check; POINT FOR CLAUDE), ended \"(latent; proposed ISSUE)\" (AUDIT line 898) and its result field, headed \"Result and classification (proposed at check)\", opened \"ISSUE (latent).\" (AUDIT line 904). AE-16's result was also repeated, with \"latent\", in two disposition cells (AUDIT 4.1 and 5.2.3, lines 356 and 633: \"AE-16 (ISSUE (latent), with MATCH parts; the IST `now` a MATCH part)\"), and the intent-sources file's IC-011 repeated AE-36's wording (section 13). The Audit Findings Register quoted the records as committed and kept \"the difference ... for the RECONCILED TOPIC RECORD\" (Audit Findings Register, A10 \"How this section is built\"); its note named AE-16's title but not AE-36's, which also said \"latent\" (step-9 results, point R2). Rama decided on 10-Dec-2026 that the records follow CD-11 and CD-6 (section 22.1, P1, option (b); D-51): the AUDIT's Revision 5 removes \"latent\" from both titles and result fields and from the two disposition cells, replaces AE-36's \"proposed\" wording (its title, its result field's heading and AUDIT 5.6, line 961) with its count as an ISSUE (CD-6), and aligns both titles where AUDIT 11.1 repeats them (lines 2244, 2245); IC-011 and the Audit Findings Register's two rows and note follow. Every line stays in place; the \"latent\" total stays 21, and no result, classification, KNOWN DEFECT disposition, treatment or count changed.")
    r.rep("D1 and D2 are put to Rama in section 22.1 (P3, P4); the other points are in section 22.2.",
          "D1 and D2 were put to Rama in section 22.1 (P3, P4) and settled by his decisions on them (D-51); the other points are in section 22.2.")

    # ---- 10: AE-16's reading
    r.rep("This record takes it up as OPEN (sections 19 and 22.1, P2); it selects no reading and gives no KNOWN DEFECT.",
          "This record took it up as OPEN (sections 19 and 22.1, P2), and Rama kept it OPEN on 10-Dec-2026 (P2, option (a); D-51): no reading is selected and no KNOWN DEFECT is given, and the entry's Next action now records that.")

    # ---- 11: the result-field note and the two rows
    r.rep("The two exceptions are AE-16 and AE-36: AUDIT 11.1 heads them with \"no severity word: Claude's independent check, CD-11\", while their result fields open \"ISSUE (latent), with MATCH parts\" (AE-16, AUDIT line 890) and \"ISSUE (latent)\" (AE-36, AUDIT line 904), and their titles, given in full below, keep \"(latent; ...)\"; the difference is stated in section 9 and put to Rama in section 22.1 (P1), and this record changes neither wording.",
          "The two exceptions, as committed at `c1785df`, were AE-16 and AE-36: AUDIT 11.1 heads them with \"no severity word: Claude's independent check, CD-11\", while their result fields opened \"ISSUE (latent), with MATCH parts\" (AE-16, AUDIT line 890) and \"ISSUE (latent)\" (AE-36, AUDIT line 904), and their titles kept \"(latent; ...)\"; by Rama's decision on point P1 (section 22.1, option (b); D-51) the AUDIT's Revision 5 aligns both, so that each result field now opens with the result that AUDIT 11.1 gives before its parenthesis \"(no severity word: ...)\" (re-checked by script on Revision 5), and their titles are given below as aligned (section 9).")
    r.rep(AE16_OLD_T + ' | 1, 1 (A10-01) |', AE16_NEW_T + ' | 1, 1 (A10-01) |')
    r.rep(AE36_OLD_T + ' (POINT FOR CLAUDE, resolved at Claude\'s independent check, section 15.2: whether it becomes a record, its classification and whether its draft question goes to Rama with Q5) | 1, 2 (A10-02) |',
          AE36_NEW_T + ' (POINT FOR CLAUDE, resolved at Claude\'s independent check, section 15.2: whether it becomes a record, its classification and whether its draft question goes to Rama with Q5) | 1, 2 (A10-02) |')

    # ---- 13: IC-011's row and the records point
    r.rep("| AE-36 (added at check: AE-M01): ISSUE (latent) proposed (POINT FOR CLAUDE, resolved at Claude's independent check of the AUDIT, its section 15.2) |",
          "| " + ic011_new_cell + " |")
    r.rep("- Records point (not resolved here): IC-011's last cell, as committed, reads \"AE-36 (added at check: AE-M01): ISSUE (latent) proposed\", the same wording as AE-36's title and result field; AUDIT 14 and CD-11 give AE-36 no severity word and count it as an ISSUE (CD-6) (sections 9 and 22.1, P1).",
          "- Records point (settled at approval): IC-011's last cell, as committed at `c1785df`, read \"AE-36 (added at check: AE-M01): ISSUE (latent) proposed\", the same wording as AE-36's title and result field, while AUDIT 14 and CD-11 give AE-36 no severity word and count it as an ISSUE (CD-6); by Rama's decision on point P1 (option (b); D-51) the cell is aligned with them, as the table above gives it (sections 9 and 22.1, P1).")

    # ---- 14: D1
    r.rep("- **Register wording (DISCREPANCY D1 of step 9; not resolved here).** Four Open Issues Register entries quote their question in words that differ from the AUDIT's while attributing the quoted text to the AUDIT: A10-03 (Q4) quotes \"Was a trade record",
          "- **Register wording (DISCREPANCY D1 of step 9; settled at approval: section 22.1, point P3, option (b)).** As committed at `0899107`, four Open Issues Register entries quoted their question in words that differ from the AUDIT's while attributing the quoted text to the AUDIT: A10-03 (Q4) quoted \"Was a trade record")
    r.rep("as for every other refusal?\"; A10-04 (Q3) says \"its question and source wording unchanged\" and gives two answer fields worded",
          "as for every other refusal?\"; A10-04 (Q3) said \"its question and source wording unchanged\" and gave two answer fields worded")
    r.rep("that the check had been skipped?\"; A10-06 (Q2) quotes \"The early build note",
          "that the check had been skipped?\"; A10-06 (Q2) quoted \"The early build note")
    r.rep("Was that early check still wanted?\"; A10-07 (Q1) splits the AUDIT's last sentence into two answer fields, \"its question and source wording unchanged\"",
          "Was that early check still wanted?\"; A10-07 (Q1) split the AUDIT's last sentence into two answer fields, \"its question and source wording unchanged\"")
    r.rep("Claude's own batch-1 and batch-2 sheets show that they are (section 22.1, P3). This record quotes the AUDIT's wording above and puts the point to Rama in section 22.1 (P3).",
          "Claude's own batch-1 and batch-2 sheets show that they are (section 22.1, P3). This record quotes the AUDIT's wording above. By Rama's decision on P3 (option (b); D-51) the four entries' \"Question or discrepancy\" cells now state that the question was put to Rama in the answer sheet's wording, and give the AUDIT's wording beside it; no answer, status, treatment or count changed.")

    # ---- 15.2: AL-M02
    r.rep("DISCREPANCY D2 of step 9: no text of the A10 sections of the Audit Findings Register or the Open Issues Register mentions AL-M02, AL-12, A03 P-07 or P-17, A09 RE-11 or RE-28 or A09-07, so no committed record shows that it was surfaced at step 8 (step-9 results, C10). This record changes no A03 or A09 record; the point is put to Rama in section 22.1 (P4).",
          "DISCREPANCY D2 of step 9: at `0899107` no text of the A10 sections of the Audit Findings Register or the Open Issues Register mentioned AL-M02, AL-12, A03 P-07 or P-17, A09 RE-11 or RE-28 or A09-07, so no committed record showed that it was surfaced at step 8 (step-9 results, C10). This record changes no A03 or A09 record; the point was put to Rama in section 22.1 (P4). Rama took note of AL-M02 with this package, for awareness only, on 10-Dec-2026 (P4, option (a); D-51): the Open Issues Register's A10 discussion note and the Topic Completion Register's entry A10 (\"Issues raised with Rama\") record that it was shown with the package; A09-07 is not reopened, no A10 issue, entry or classification is created, and no A03 or A09 record changes.")

    # ---- 16: batch 8 and the unraised UNKNOWN rows
    r.rep("the Topic Completion Register, which at `0899107` says \"batch 8 recorded, the last\", is to record it at the package submission (step-9 results, point R4; section 22.2).",
          "the Topic Completion Register, which at `0899107` said \"batch 8 recorded, the last\", recorded it at the package submission (`90c9bc9`; step-9 results, point R4; section 22.2).")
    r.rep("ChatGPT's check of the pushed commit passed on 10-Dec-2026 (working material, D-17) and is to be recorded at the package submission (`git log`; step-9 results, C1; section 22.2).",
          "ChatGPT's check of the pushed commit passed on 10-Dec-2026 (working material, D-17) and was recorded at the package submission (`90c9bc9`; `git log`; step-9 results, C1; section 22.2).")

    # ---- 19
    r.rep("they change only by Rama's later decision, recorded in the Decision Register (D-13). The KNOWN DEFECT reading is taken up again in the RECONCILED TOPIC RECORD (step 10). |",
          "they change only by Rama's later decision, recorded in the Decision Register (D-13). At the RECONCILED TOPIC RECORD (section 22.1, point P2) Rama kept the KNOWN DEFECT reading OPEN on 10-Dec-2026 (Decision Register, D-51): neither reading selected, no KNOWN DEFECT given; it is carried forward OPEN (Document 05, sections 11.2 and 11.3; D-24). |")
    r.rep("- **The register's question wording** in A10-03, A10-04, A10-06 and A10-07 differs from the AUDIT's (section 14; step-9 DISCREPANCY D1; point P3 below); the answers are not affected.",
          "- **The register's question wording** in A10-03, A10-04, A10-06 and A10-07 differed from the AUDIT's (section 14; step-9 DISCREPANCY D1); by Rama's decision on point P3 (option (b); D-51) the four entries now state that the question was put to him in the answer sheet's wording, beside the AUDIT's; the answers are not affected.")
    r.rep("- **A10-01's Next action** says that \"The KNOWN DEFECT reading is taken up again in the RECONCILED TOPIC RECORD (step 10).\" This record takes it up as OPEN, selecting no reading (section 10; point P2 below).",
          "- **A10-01's Next action** said that \"The KNOWN DEFECT reading is taken up again in the RECONCILED TOPIC RECORD (step 10).\" This record took it up as OPEN, selecting no reading (section 10), and Rama kept it OPEN (point P2, option (a); D-51); the Next action now records that, as the table gives it.")

    # ---- 22.1
    r.rep("### 22.1 Points put to Rama with the package\n\nOPEN FOR RAMA. Rama's answers",
          "### 22.1 Points put to Rama with the package\n\nDecided by Rama on 10-Dec-2026 (Decision Register, D-51); his decision is recorded under each point. Before that, OPEN FOR RAMA. Rama's answers")
    r.rep("- *Evidence, position 1 (the records' titles and result fields, as committed).*",
          "- *Evidence, position 1 (the records' titles and result fields, as committed at `c1785df`).*")
    r.rep("Each patch is prepared by Claude and reviewed by ChatGPT before it is committed. Under every option no result, KNOWN DEFECT disposition, treatment or ISSUE, MATCH or UNKNOWN count changes.\n",
          "Each patch is prepared by Claude and reviewed by ChatGPT before it is committed. Under every option no result, KNOWN DEFECT disposition, treatment or ISSUE, MATCH or UNKNOWN count changes.\n"
          "- *Rama's decision, 10-Dec-2026 (Decision Register, D-51):* Option (b): the records follow CD-11 (no severity word) and CD-6 (AE-36 a counted ISSUE). The wording-only patch over the complete scope above, IC-011 included, is made with the approval: in the AUDIT's Revision 5, \"latent\" is removed from AE-16's title and result field (lines 882, 890) and from the two disposition cells that repeat its result (lines 356, 633), and from AE-36's title and result field (lines 898, 904); AE-36's \"proposed\" wording is replaced by its count as an ISSUE (CD-6) in its title, its result field's heading and part AE's totals (line 961); both titles are aligned where AUDIT 11.1 repeats them (lines 2244, 2245); IC-011's last cell is aligned in the intent-sources file (line 324); the Audit Findings Register's AE-16 and AE-36 rows quote Revision 5, and its note records the alignment; this record quotes the aligned wording (sections 1.1, 9, 11 and 13). Kept as history: the check's draft wording (line 893), section 15.4's row 6 (line 2420) and CD-11 (line 2383). Every line stays in place, so every \"AUDIT line N\" reference still holds. The \"latent\" total stays 21; no result, classification, KNOWN DEFECT disposition, treatment or ISSUE, MATCH or UNKNOWN count changed.\n")
    r.rep("the Audit Findings Register cell and A10-01 would then be changed by a patch that Claude prepares and ChatGPT reviews first (not drafted here). Under every option the ISSUE, MATCH and UNKNOWN counts are unchanged.\n",
          "the Audit Findings Register cell and A10-01 would then be changed by a patch that Claude prepares and ChatGPT reviews first (not drafted here). Under every option the ISSUE, MATCH and UNKNOWN counts are unchanged.\n"
          "- *Rama's decision, 10-Dec-2026 (Decision Register, D-51):* Option (a): AE-16's reading stays OPEN; neither reading is selected and no KNOWN DEFECT is given; A10-01 stays OPEN QUESTION and is carried forward under Document 05, sections 11.2 and 11.3. Only A10-01's Next action is updated, wording only: its last sentence, \"The KNOWN DEFECT reading is taken up again in the RECONCILED TOPIC RECORD (step 10).\", now reads \"At the RECONCILED TOPIC RECORD (section 22.1, point P2) Rama kept the KNOWN DEFECT reading OPEN on 10-Dec-2026 (Decision Register, D-51): neither reading selected, no KNOWN DEFECT given; it is carried forward OPEN (Document 05, sections 11.2 and 11.3; D-24).\" The ISSUE, MATCH and UNKNOWN counts are unchanged.\n")
    r.rep("(b) A wording-only patch to the four entries, prepared by Claude and reviewed by ChatGPT first, stating that the question was put to Rama in the sheet's wording, beside the AUDIT's; no answer, status, treatment or count changes.\n",
          "(b) A wording-only patch to the four entries, prepared by Claude and reviewed by ChatGPT first, stating that the question was put to Rama in the sheet's wording, beside the AUDIT's; no answer, status, treatment or count changes.\n"
          "- *Rama's decision, 10-Dec-2026 (Decision Register, D-51):* Option (b): the \"Question or discrepancy\" cells of A10-03, A10-04, A10-06 and A10-07 now state that the question was put to Rama in the answer sheet's wording, and give the AUDIT's wording beside it (for A10-04 and A10-07, in place of \"its question and source wording unchanged\"); wording only; no answer, status, treatment or count changed.\n")
    r.rep("(b) AL-M02 is surfaced to Rama separately before approval, in the issue-discussion form (Claude's sheet, reviewed by ChatGPT first), for awareness only, and recorded in the registers.\n",
          "(b) AL-M02 is surfaced to Rama separately before approval, in the issue-discussion form (Claude's sheet, reviewed by ChatGPT first), for awareness only, and recorded in the registers.\n"
          "- *Rama's decision, 10-Dec-2026 (Decision Register, D-51):* Option (a); in his decisions file's words, \"I have now been shown the point and take note of it for awareness only.\" A09-07 is not reopened, no new A10 issue or classification is created, and no A03 or A09 record changes; the Open Issues Register's A10 discussion note and the Topic Completion Register's entry A10 (\"Issues raised with Rama\") record that AL-M02 was shown with the A10 package (section 15.2). No new future-system suggestion is introduced.\n")
    r.rep("(B) Keep A10 open, naming the item or items that must be resolved first; the package is not approved, and A11 does not start (D-23). Under either option no result, classification, count, treatment or status changes.\n",
          "(B) Keep A10 open, naming the item or items that must be resolved first; the package is not approved, and A11 does not start (D-23). Under either option no result, classification, count, treatment or status changes.\n"
          "- *Rama's decision, 10-Dec-2026 (Decision Register, D-51):* Option (A): the package approved for closure under Document 05, section 11.2; A10 closes once ChatGPT has verified the approval commit. In his decisions file's words, \"All 41 open entries remain visible and are carried forward; all five UNKNOWN / NOT ESTABLISHED items remain separately classified and visible. No open question, treatment, finding or UNKNOWN item is thereby resolved or converted into a V2 requirement.\"\n")

    # ---- 22.2
    r.rep("(step-9 results, point R7): AUDIT 12 gives \"to be computed at commit\" for every SHA-256, and the AUDIT's and the STUDY's Status lines still read \"for ChatGPT's review\" (AUDIT line 3) and \"submitted for ChatGPT's step-5 re-review\" (STUDY line 3), while the Topic Completion Register records both passes. Committed text, carried as it stands; section 24 gives the hashes.",
          "(step-9 results, point R7): AUDIT 12 gives \"to be computed at commit\" for every SHA-256 (committed text, carried as it stands; section 24 gives the hashes). The AUDIT's and the STUDY's Status lines, which read \"for ChatGPT's review\" (AUDIT line 3) and \"submitted for ChatGPT's step-5 re-review\" (STUDY line 3) while the Topic Completion Register recorded both passes, are marked APPROVED with this record (D-51). The SHA-256 values in STUDY 13 are those of the six evidence files at `2a43913`, before their status lines were marked APPROVED; section 24 gives both.")
    r.rep("- **Register maintenance at the package update or approval** (wording only; no answer, reading, status, treatment or count changes; each a patch that Claude prepares and ChatGPT reviews first): (1) at the package submission, as for A09 (its Topic Completion Register's hundred-and-eleventh version), the Topic Completion Register's entry A10, which is also to record ChatGPT's checks of the pushed commits `60550d9` and `0899107` (both passed on 10-Dec-2026) (step-9 results, C8 and point R4): its Status names no commit and no post-push check for batch 8 (\"batch 8 recorded, the last; the RECONCILED TOPIC RECORD (steps 9 and 10) follows\") and does not record `0899107`; its AUDIT field ends in the present tense, \"The AUDIT's questions are raised with Rama in the issue discussion (step 8).\"; its STUDY field says \"none of its questions has been raised with Rama\", while the STUDY holds no questions for Rama (section 14); its RECONCILED TOPIC RECORD field reads \"Not started (step 10).\"; (2) A10-01's Next action, after Rama's decision on P2; (3) the Audit Findings Register's note on AE-16's and AE-36's wording, after Rama's decision on P1 (it names AE-16's title only); (4) the Audit Findings Register's and the Open Issues Register's A10 Source lines (\"not approved by Rama\") and the Entries line (\"45, proposed\"), which fall to the approval-time update, as the A09 section's did (step-9 results, point R6); (5) any register wording that Rama's decisions on P3 and P4 require.",
          "- **Register maintenance at the package update and approval** (wording only; no answer, reading, status, treatment or count changes; each prepared by Claude and reviewed by ChatGPT before it was committed): (1) at the package submission, as for A09 (its Topic Completion Register's hundred-and-eleventh version), the Topic Completion Register's entry A10 recorded ChatGPT's checks of the pushed commits `60550d9` and `0899107` (both passed on 10-Dec-2026), its Status naming both commits, its AUDIT field's closing sentence in the past tense, its STUDY field stating that the STUDY holds no questions for Rama (section 14) and its RECONCILED TOPIC RECORD field naming the DRAFT record (this update committed at `90c9bc9`; PUSH VERIFIED on 10-Dec-2026; step-9 results, C8 and point R4); at the approval (D-51): (2) A10-01's Next action, after Rama's decision on P2; (3) the Audit Findings Register's note on AE-16's and AE-36's wording, with their two rows, after his decision on P1; (4) the Audit Findings Register's and the Open Issues Register's A10 Source lines (\"not approved by Rama\") and the Entries line (\"45, proposed\"), as the A09 section's were (step-9 results, point R6); (5) the wording that his decisions on P3 and P4 require: the \"Question or discrepancy\" cells of A10-03, A10-04, A10-06 and A10-07 (P3), and the record that AL-M02 was shown with the package, in the Open Issues Register's A10 discussion note and the Topic Completion Register's entry A10 (P4).")
    r.rep("which question wording was put to Rama (P3) and whether AL-M02 was surfaced (P4), both settled instead from Claude's step-8 working material (section 22.1);",
          "which question wording was put to Rama (P3) and whether AL-M02 was surfaced (P4), both settled instead from Claude's step-8 working material (section 22.1) and recorded in the registers at the approval (D-51);")

    # ---- 23 and 24: replaced as whole sections
    s = r.s
    i23 = s.index('## 23. Closure position\n')
    i24 = s.index('## 24. Evidence index\n')
    s = s[:i23] + SECTION_23 + s[i24:]
    i24 = s.index('## 24. Evidence index\n')
    s = s[:i24] + section_24(hashes, audit_s, is_s)
    assert '<<' not in s
    return s


SECTION_23 = """## 23. Closure position

A10 was IN PROGRESS at commit `0899107` (Topic Completion Register, entry A10), and UNDER REVIEW from the submission of this package for ChatGPT's review on 10-Dec-2026 (recorded at `90c9bc9`, reviewed by ChatGPT and committed on Rama's approval, as A09's was; ChatGPT's check of the pushed commit passed on 10-Dec-2026, PUSH VERIFIED). ChatGPT's package review of 10-Dec-2026 passed the core package and the UNDER REVIEW update and did not pass point P1 of Rama's points sheet, whose patch scope did not name the intent-sources file's IC-011; its focused review passed the sheet's Revision 1 and this record's Revision 1, which name the complete scope, the same day. Rama approved the package on 10-Dec-2026 with his decisions on section 22.1 (Decision Register, D-51). A10 closes when ChatGPT has verified the approval commit; A11 may then start (D-23; Document 04, section 12).

Document 04, section 11 (before closure):

| Condition | Position at approval |
|---|---|
| Required investigation is complete. | the STUDY and the AUDIT are complete for the A10 scope of the index and the 204 allocated items, within D-48 and D-49; passed by ChatGPT's steps 5 and 7, and marked APPROVED with this record (the AUDIT as Revision 5); what cannot be established is UNKNOWN / NOT ESTABLISHED by the runtime-evidence limit and the security restriction (sections 1.2, 8, 12 and 21) |
| The audit of section 5 is complete for every area and flow of the topic. | 92 items counted in four parts: 47 MATCH, 40 ISSUE, 5 UNKNOWN / NOT ESTABLISHED, with 2 records not counted; the 204 allocated items each disposed of once (section 9; AUDIT 2, 14) |
| Every issue found has been raised with Rama, and its agreed treatment or OPEN status is recorded. | all 40 ISSUE findings and the twelve intent questions raised in batches 1 to 8 (10-Dec-2026); every question answered OPEN, every treatment T3 (OPEN), the contested reading and the provisional KNOWN DEFECT kept OPEN; the five UNKNOWN items receive no treatment; AL-M02 shown to Rama with the package and noted for awareness only (sections 15.2, 16, 19 to 21); the points of section 22.1 decided by Rama on 10-Dec-2026 (D-51) |
| Study and audit findings are reconciled. | this record (sections 6, 7 and 9, with the step-9 checks C1 to C10: discrepancies D1 and D2, settled by Rama's decisions on points P3 and P4) |
| Unknowns and open questions are recorded. | Part D |
| ChatGPT has reviewed every file of the topic package and reported the result to Rama. | done (step 12): the package review of 10-Dec-2026 (the core package and the UNDER REVIEW update passed; point P1 of the points sheet not passed, for IC-011) and the focused review of P1's Revision 1 and this record's Revision 1 (PASS, 10-Dec-2026) |
| Rama has approved the topic document and package. | given on 2026-12-10 (step 13; Decision Register, D-51) |
| The approved document is committed, and ChatGPT has verified the commit. | this record is committed with the approval, and the STUDY, the AUDIT (Revision 5) and the seven evidence files are marked APPROVED in the same commit; ChatGPT's verification of that commit closes the topic |
| Topic status is updated. | IN PROGRESS at `0899107`; UNDER REVIEW from 10-Dec-2026 (recorded at `90c9bc9`); APPROVED BY RAMA at approval (2026-12-10, D-51); CLOSED after ChatGPT's verification of the approval commit (Topic Completion Register) |

Document 05, section 11.2 (closing with unresolved issues; D-24), as it applies to A10. A10 can close with open issues only on Rama's approval, and only if every condition holds (set out one by one, with the evidence, in section 22.1, point P5):

- Every issue has been raised and discussed with Rama, and he has explicitly left each unresolved part OPEN: the twelve intent questions answered OPEN, AE-16's reading and AS-08 part (i)'s provisional KNOWN DEFECT kept OPEN, and A10-41, a question only (section 19); the 40 treatments left OPEN by T3 (section 20); the design details of the accepted considerations left to Phase 2 (section 18); and the points of section 22.1 as he decided them on 10-Dec-2026 (D-51), in his decisions file's words: "All 41 open entries remain visible and are carried forward; all five UNKNOWN / NOT ESTABLISHED items remain separately classified and visible." The five UNKNOWN / NOT ESTABLISHED items were not raised; they stay UNKNOWN for want of runtime evidence and receive no treatment (sections 12, 21).
- Each such issue is recorded in the Open Issues Register with its question, impact, evidence, owner and next action, and is shown here: the 41 entries A10-01 to A10-41 meet this (sections 18 to 20); A10-01's Next action records, at approval, that Rama kept the reading OPEN (point P2; D-51).
- The topic's entry in the Topic Completion Register lists its open issues: yes (entry A10, "Open issues": A10-01 to A10-41, with the earlier entries that name or mention A10 kept under their topics).
- The evidence and the required coverage are otherwise complete: within the runtime-evidence limit (both legacy machines terminated; Document 06, section 4.2) and the security restriction (D-07) (sections 1.2, 2 and 21); ChatGPT's review passed every package file, and Rama approved the package for closure under this section (D-51). The intent-source conflicts are recorded, not resolved (section 13); the readings of conditions (b) and (c) are carried as the AUDIT records them (section 22.2).

"Closure does not mean resolution: open issues stay visible and are carried forward (section 11.3)." (Document 05, section 11.2).

"""

DRAFT_HASH = {
    'A10_STUDY_2026-12-09.md': 'dd29273f786e83eb85dd224684c953ec3764c0b68e28b71ab736b6f738ae77cd',
    'A10_AUDIT_2026-12-09.md': '38871d1b9a522e4df2d15fa50689f681bb648405e950a570e53283e335beb967',
    'A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md': '4d1def62fba63f824c8a5de332afc4e12e737a072b3b6b3d0398cb89e480612a',
    'A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md': '218006523deddf0ebea39683dc4db9ac1c254e01a2c6cece1d7f69de929dc712',
    'A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md': '08088b451c1acbc8d9079c68565d1e1e5b6b2364753dd60fd56015da686280b6',
    'A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md': 'a273cd4bd8be46192ccb95c273e96b03f0c2e72e7d9030db3946328aa9d69648',
    'A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md': '8e278e8f5d0907dc294376bfe0fdfe449330c13ccfb0a1bee7864bfb059dd338',
    'A10_SOURCE_FILE_INVENTORY_2026-12-09.md': 'b81565949f7efcbb6b63e9ae0b00dc1e67b6efbbff55702f929e7844f4de1304',
    'A10_AUDIT_INTENT_SOURCES_2026-12-09.md': '5f8b2df2404ca073dcae409cb8b3df3508e206780736beff688ed073b754461a',
}


def section_24(h, audit_s, is_s):
    def row(name, path, changed, ap, lines, what):
        return f"| `{path}` | {changed} | `{DRAFT_HASH[name]}` | `{ap}` | {lines} | {what} |\n"
    ev = 'evidence/'
    out = ("## 24. Evidence index\n\n"
           "The topic folder is `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/`. The evidence files substantiate the STUDY and the AUDIT; they are not competing narratives (Document 07, section 5). SHA-256 hashes of the files as committed with the approval (status and revision lines marked APPROVED; in the AUDIT, its Revision 5, and in the intent-sources file, IC-011, aligned under point P1; content otherwise unchanged), beside their hashes as committed at `0899107`, before the approval marking, each computed by script for this record from the file's bytes (at `0899107` by `git show 0899107:<path> | sha256sum`); the six STUDY evidence files' hashes at `0899107` equal those in STUDY 13 (checked by script for this record). Line counts are unchanged by the approval. This record cannot carry its own hash.\n\n"
           "| File | Content last changed (first committed) | SHA-256 at `0899107` (DRAFT) | SHA-256 at the approval commit (APPROVED) | Lines | What it holds |\n"
           "|---|---|---|---|---:|---|\n"
           "| `A10_RECONCILED_TOPIC_RECORD_2026-12-10.md` | the approval commit | — | — (this record) | — | this record |\n")
    out += row('A10_STUDY_2026-12-09.md', 'A10_STUDY_2026-12-09.md', '`2a43913` (`2a43913`)', h['STUDY'], '441', 'the STUDY (APPROVED, Revision 3; passed by ChatGPT\'s step-5 review, 09-Dec-2026)')
    out += row('A10_AUDIT_2026-12-09.md', 'A10_AUDIT_2026-12-09.md', 'the approval commit (`c1785df`)', h['AUDIT'], '2,435', 'the AUDIT (APPROVED, Revision 5: its Revision 4, passed by ChatGPT\'s step-7 review of 09-Dec-2026, with the wording of AE-16 and AE-36 aligned under point P1)')
    rows = [
        ('A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md', '1,002', 'P1: entry routes, construction, `place()` before submission (P1-S001 to P1-S131 and P1-M01 to P1-M07: 138; STUDY 13)'),
        ('A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md', '1,155', 'P2: protocols, engines, submission, failure handling, OrderManager writes (P2-S001 to P2-S144 and P2-M01 to P2-M07: 151; STUDY 13)'),
        ('A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md', '1,154', 'P3 and the carve-out addendum: fill map, handlers, B1, handoff, carve-out facts (P3-S001 to P3-S134, P3-M01 to P3-M06, P3A-S001 to P3A-S021 and P3A-M01: 162; STUDY 13)'),
        ('A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md', '800', 'P5: A11/A12 pointers, configuration, concurrency, restart, leads, intent sources (P5-S001 to P5-S053, P5-S058 to P5-S092 and P5-M01 to P5-M07: 95; STUDY 13)'),
        ('A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md', '375', 'the 140-item map; the eleven D-49 items; the 26 + 6 Open Issues Register entries (P5-S054 to P5-S057; STUDY 13)'),
        ('A10_SOURCE_FILE_INVENTORY_2026-12-09.md', '122', 'the 87 legacy files cited, with line counts at the baseline (INV-S01 to INV-S04; STUDY 13)'),
    ]
    for name, lines, what in rows:
        out += row(name, ev + name, '`2a43913` (`2a43913`)', h[name], lines, what + ' (APPROVED)')
    out += row('A10_AUDIT_INTENT_SOURCES_2026-12-09.md', ev + 'A10_AUDIT_INTENT_SOURCES_2026-12-09.md', 'the approval commit (`c1785df`)', h['IS'], '379',
               'the intent sources (IS-001 to IS-214), conflicts (IC-001 to IC-028) and records of Rama\'s decisions and answers and legacy attributions (RS-01 to RS-12) (AUDIT 3) (APPROVED; IC-011 aligned under point P1)')
    out += ("\nRegisters, in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`, at `0899107`: the Open Issues Register (`OPEN_ISSUES_REGISTER_2026-11-05.md`; entries A10-01 to A10-41; last changed at `60550d9`), the Audit Findings Register (`AUDIT_FINDINGS_REGISTER_2026-11-06.md`; the 45 A10 entries and the A10 treatment decisions of batches 1 to 8; last changed at `0899107`), the Topic Completion Register (`TOPIC_COMPLETION_REGISTER_2026-11-04.md`; entry A10; last changed at `60550d9`) and the Decision Register (`DECISION_REGISTER_2026-11-04.md`; D-48, D-49 and D-50, with D-13, D-17, D-21, D-23, D-24 and D-44 cited; last changed at `c1785df`) (step-9 results, C6); with the Topic Completion Register's UNDER REVIEW update (`90c9bc9`) and the approval updates of the approval commit (D-51). The A10 commits on `main`: `ac94171` (A10 opened; D-48), `2a43913` (the STUDY and its evidence; D-49), `c1785df` (the AUDIT and the intent-sources file; D-50), `4edffe8`, `99ee671`, `cc297a1`, `c1c807b`, `375c6b9`, `c4e5bfb`, `7bd51a0` and `60550d9` (issue-discussion batches 1 to 8), `0899107` (the five unraised UNKNOWN rows' wording) and `90c9bc9` (A10 UNDER REVIEW).\n\n"
            "Working material, not committed (D-17): the step-9 reconciliation results of 10-Dec-2026 and the drafting and checking helpers' briefs, scripts and progress logs.")
    return out
