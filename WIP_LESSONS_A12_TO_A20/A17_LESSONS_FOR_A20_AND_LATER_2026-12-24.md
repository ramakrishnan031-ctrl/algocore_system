# A17 lessons for A20 and the later topics

Written by Claude, 24-Dec-2026 (IST). Working note, not a project record; never merged into main. Read it with the A11 lessons
(L-01 to L-12), the A12 lessons, the A13 lessons (D-01 to F-02), the A16 lessons (G-01 to I-02) and the README in this folder.

**Result:** A17 ran from 23-Dec-2026, 22:42 IST, to 24-Dec-2026, in six commits on main: opening 5e79fa42, STUDY 6984ced2, AUDIT
7b4de24b, registers 761e58ae, approval ccf60017, closure 98a73c92.
ChatGPT asked for corrections before a PASS on the AUDIT (one point, UN-08), the issue sheet, the read-back, the register diff (the
definition of T1) and the topic record (M5-01). The opening, the STUDY, the approval diff and the closure diff passed the first time.

## Wording that ChatGPT checks

- J-01 A committed file is a declaration. Never write that a hook, installer or unit "puts", "opens", "installs" or "reaches" something
  on the machine. Write "the committed script is written to ... when it is run". What the machine held is UNKNOWN / NOT ESTABLISHED.
  This one fault was found three times: in the AUDIT, in the register texts and in the summary sections of the record. Before each
  first submission read every title, result, severity and SUMMARY for it; a script does not find it.
- J-02 T1 means: "agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the
  treatment only and does not finally accept the underlying finding or its interpretation". The status of a row is "T1 AGREED —
  CARRIED FORWARD TO PHASE 2", never plain AGREED. Put this text in the issue sheet, the read-back, the registers and the record.
- J-03 A plain-English line for Rama keeps the conditions of the AUDIT's text. Do not write it from the AUDIT's title alone: a title is
  shorter than its text.
- J-04 Never give an earlier topic's OPEN reading as settled.
- J-05 Test the word "minor" against its definition for each finding that carries it.
- J-06 A count in a request must match the diff: "18 lines replaced and 12 added", not "18 lines replaced by 30".

## Gates and answers

- K-01 Ask for Rama's issue-sheet answers in a plain message with the options and no recommendation. A decision card must mark one option
  as recommended, and Rama's answers are never suggested or preselected. Cards are fine for confirmations and commits.
- K-02 Rama's typed words in the Claude chat decide ("Option B", "Go"). Words in a picture of the ChatGPT chat are not an approval to push.
- K-03 The closure package is built only after PUSH VERIFIED of the approval commit. Its request lists the four conditions of Document 05,
  section 11.2, and Document 04, section 11, each with its position.
- K-04 A document that ChatGPT puts out of scope is never opened or searched again, by helpers too. Work from a copy without it.

## Work method

- M-01 Three helpers at a time was allowed for A17 only (D-70, D3). The rule for later topics stays two, unless Rama changes it.
- M-02 A17 used 77 of the thread's 96 attachments up to the closure report, and needs 8 more for the Sources refresh.
- M-03 The push scan of the temporary branch stops at `__pycache__` folders, at the validator's printout and at a commit message file with
  the Co-Authored-By address. Run Python with `-B` and leave these files out of that branch.
- M-04 Build Sources from a full clone (`git rev-parse --is-shallow-repository` must say false).

## Reusable scripts (project files, a17/)

- m5/tools, m5/approval, m5/closure and m5/requests are the newest versions. Each package has a cfg.py: change the topic, the commit IDs,
  the version numbers and the file lists there and in the builder, then rehearse. m5/closure/run_commit.sh shows the last step.
