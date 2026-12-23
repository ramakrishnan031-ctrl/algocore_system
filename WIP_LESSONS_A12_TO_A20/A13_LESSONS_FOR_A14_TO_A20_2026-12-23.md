# A13 lessons for A14 to A20

Written by Claude, 23-Dec-2026 (IST), after A13's closure commit (e4227f87). Working note, not a project record; never merged into
main. Read it with the A11 lessons (L-01 to L-12), the A12 lessons (K-, C-) and the README in this folder.

**Result:** A13 ran from 22-Dec-2026, 16:26 IST, to its closure commit on 23-Dec-2026, 10:21 IST, in six commits on main:
opening 30e7ccc6, STUDY 42ea5a15, AUDIT 8ff645b0, registers 0feddade, approval 4aca1633, closure e4227f87.
ChatGPT asked for corrections or a resend seven times: the opening (two rounds), the STUDY (nine corrections), the issue sheet (one
sentence, two rounds), the register commit message (one sentence), the topic package (two files had not reached it) and the approval
diff (closure wording). The AUDIT and the closure diff passed the first time.

## Correct from the start

- D-01 Do not start topic work before the opening commit is verified. A13's early STUDY drafts had to be set aside and written again.
- D-02 "Findings applied" must be proved by comparing the whole content of every finding with the final text. A script that only sees
  a changed line at the named place proves nothing; this cost A13 one full STUDY round. Two helpers do the comparison in about 30
  minutes. For the AUDIT it was done before the first submission, and the AUDIT passed at once.
- D-03 Do not reuse A12's sentence "the topic closes once ChatGPT has verified the approval commit". The sequence is: approval commit;
  ChatGPT verifies it; separate closure commit (Topic Completion Register only), reviewed, approved, pushed and verified; only then is
  the topic CLOSED and may the next one start. Check D-nn (Exact decision and Status), the record's section 23, the register's
  Status and version entry, and the commit message.
- D-04 Older texts are a model for structure, not proof that a sentence is right. Read every reused sentence against the current rule.
- D-05 When one finding differs from its group, say so in every total ("47 findings across G1 to G11, excluding KE-14").
- D-06 In numbers of register entries, separate "entries that name the topic" from "entries that are OPEN".
- D-07 The reconciled record shows the owner of each ISSUE, and names every ID that was withdrawn.
- D-08 Ask Rama to check that all file names appear in ChatGPT's chat before sending. Two files were lost once.
- D-09 Send the closure diff only after PUSH VERIFIED of the approval commit. This replaces A12's K-03 for this gate. Prepare and
  rehearse it while waiting, so that it can go out within a minute.
- D-10 The main working clone can be shallow. Build the Sources files from a fresh full clone; otherwise "last changed at" is wrong.
- D-11 Use validate_algocore_workspace_2026-11-04.py (95 checks). validate_base_files_2026-11-04.py fails on main by design.
- D-12 L-10 and C-12 again: Claude ran short Python commands from standard input several times in A13, for its own working files.
  Nothing in the repository or the legacy clone was changed. Write the script to a file first.

## Rama's standing choices

- E-01 "One combined" issue sheet means one instance, not one file: split it when a limit is met.
- E-02 All historical questions of A01 to A20 are answered in Phase 2. List them, expect OPEN, never infer an answer, and offer one
  suggestion for the future system per question.
- E-03 Two helpers at a time; the next two only after both finish; each finding is saved to the temporary branch at once.
- E-04 Where Rama's file and ChatGPT's suggestion differ on a point, name it and let Rama choose, with choice and read-back on one card.

## Delivery

- F-01 One approval card covered both the approval and its commit. For the closure, one card posted with the request saved a round.
- F-02 A13 used 84 of the thread's 96 attachments up to the closure report, and needs 8 more for the Sources refresh.

## Reusable scripts (project files, a13/)

- study_new_tools/ (findings map), audit/work_tools/, issue_sheet/tools/, registers/tools/, m5/tools/ (record builder and checks),
  m5/approval_tools/, m5/closure_tools/ (closure diff, check, request, reports, Sources builder). Change the topic, commit IDs,
  version numbers and file lists, then rehearse.
