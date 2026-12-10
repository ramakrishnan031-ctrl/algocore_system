import sys
SRC='/home/claude/a10_fieldwork/STEP9/check/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
OUT='/home/claude/a10_fieldwork/STEP9/claude/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
s=open(SRC,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:90])
    s=s.replace(old,new)
# CC-01 header
rep("then checked by Claude [results of the check to be added].",
 "then checked by Claude. The checking helper made ten corrections (K-01 to K-10: citations, quotation extents, AS-08's second UNKNOWN part restored, the conditions on which AS-09 (ii) and AS-15 turn, and the registers' changes since `62d3e5e`), none changing a result, classification, severity word, latent label, KNOWN DEFECT disposition, treatment, status, count or ID. Claude's check (Claude Opus 5.5 at max effort, as Rama asked on 10-Dec-2026) added, from Claude's own step-8 working material, the facts behind points P3 and P4 (the question wording on the answer sheets; AL-M02, scheduled for batch 8 and left off its sheets), recorded ChatGPT's checks of the pushed commits `60550d9` and `0899107` (both passed on 10-Dec-2026), placed the Topic Completion Register's maintenance at the package submission, and added the AUDIT's two wordings of AE-16's condition (c) as a records point (section 22.2); none of these changes a result, classification, severity word, latent label, KNOWN DEFECT disposition, treatment, status, count or ID.")
# Sources line
rep("(ten checks, C1 to C10, by script, from the same committed files;",
 "(ten checks, C1 to C10, by script, from the same committed files, re-checked by the checking helper with its own scripts;")
# CC-02 section 2
rep("; it is then to be checked statement by statement against those sources by a second read-only helper and then by Claude [results of the check to be added].",
 "; it was then checked statement by statement against those sources by a second read-only helper, started on Rama's same decision with the same model and effort (ten corrections, K-01 to K-10), and then by Claude (header, revision history).")
# CC-03 batch 8
rep("Committed at `60550d9`; no ChatGPT check of the pushed commit is recorded in the committed files (the Topic Completion Register says \"batch 8 recorded, the last\"; step-9 results, point R4).",
 "Committed at `60550d9`; ChatGPT's check of the pushed commit passed on 10-Dec-2026 (its review file of that day; working material, D-17); the Topic Completion Register, which at `0899107` says \"batch 8 recorded, the last\", is to record it at the package submission (step-9 results, point R4; section 22.2).")
# CC-04 five rows
rep("Committed at `0899107` (`git log`; step-9 results, C1).",
 "Committed at `0899107` after ChatGPT's PASS of the exact change and Rama's approval; ChatGPT's check of the pushed commit passed on 10-Dec-2026 (working material, D-17) and is to be recorded at the package submission (`git log`; step-9 results, C1; section 22.2).")
# CC-05 P3 evidence and option (b)
rep("Whether the four texts are the wording of the answer sheets put to him cannot be settled from the committed files (the sheets are not kept, D-17).",
 "The committed files cannot show which wording was put to him (the answer sheets are not kept, D-17); Claude's own batch-1 and batch-2 sheets (working material in the project's files) show that the four entries record the sheets' wording, which is the wording Rama answered: Q4 and Q2 shortened (A10-03, A10-06), Q3 reworded as two answer fields (A10-04) and Q1 split into two answer fields with its words otherwise kept (A10-07), the sheets stating for Q3 and Q1 that \"the AUDIT's question and source wording are unchanged\". The entries' attribution of that wording to the AUDIT is therefore accurate for A10-07 apart from the split, and not for A10-03, A10-04 and A10-06.")
rep("so that each quotes the AUDIT's wording, or states that the sheet's plain wording was used, as the case is;",
 "stating that the question was put to Rama in the sheet's wording, beside the AUDIT's;")
# CC-06 P4 evidence
rep("Whether an answer sheet carried it cannot be settled from the committed files.",
 "Claude's step-8 issue-treatment manifest and coverage reconciliation report (working material in the project's files, D-17) scheduled it for Rama's awareness in batch 8 (\"Claude proposes to note it in B8\"); no batch sheet carried it, an omission by Claude in preparing batch 8. It is therefore put to Rama with this package.")
# CC-07 22.2 not settled
rep("(step-9 results, point R8): whether the register's question wordings (P3) are the answer sheets'; whether AL-M02 was surfaced on any answer sheet (P4); every runtime fact",
 "(step-9 results, point R8, as corrected at check): which question wording was put to Rama (P3) and whether AL-M02 was surfaced (P4), both settled instead from Claude's step-8 working material (section 22.1); every runtime fact")
# CC-08 register maintenance (1)
rep("(1) the Topic Completion Register's entry A10 (step-9 results, C8 and point R4):",
 "(1) at the package submission, as for A09 (its Topic Completion Register's hundred-and-eleventh version), the Topic Completion Register's entry A10, which is also to record ChatGPT's checks of the pushed commits `60550d9` and `0899107` (both passed on 10-Dec-2026) (step-9 results, C8 and point R4):")
# CC-09 records point on AE-16 (c)
anchor="- **The method deviation from D-48** (AUDIT 15.3, point 5; D-50):"
rep(anchor,
 "- **AE-16's condition (c), worded two ways in the AUDIT** (found at check): AE-16's result field says that on the second reading \"(c) fails\" (AUDIT line 890), while CD-5 of Claude's independent check (AUDIT 15.2), which governs, says that (c) \"is not established on the reading that it means delays before `place()`\" (AUDIT line 2377); this record follows CD-5 (section 10; section 22.1, point P2). On neither wording is a KNOWN DEFECT given on that reading. A records point for a later AUDIT revision, if any.\n"+anchor)
# CC-10 section 14 pointer to P3's evidence
rep("Whether the four texts are the answer sheets' wording cannot be settled from the committed files (the sheets are not kept, D-17).",
 "Whether the four texts are the answer sheets' wording cannot be settled from the committed files (the sheets are not kept, D-17); Claude's own batch-1 and batch-2 sheets show that they are (section 22.1, P3).")
open(OUT,'w',encoding='utf-8').write(s)
print('ok', s.count('\n')+1)
