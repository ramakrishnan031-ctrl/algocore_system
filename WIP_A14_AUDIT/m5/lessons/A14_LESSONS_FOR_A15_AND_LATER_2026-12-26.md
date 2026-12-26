# A14 lessons for A15 and the later topics

Written by Claude, 26-Dec-2026 (IST). Working note, not a project record; never merged into main. Read it with the A11 lessons
(L-01 to L-12), the A12 lessons, the A13 lessons (D-01 to F-02), the A16 lessons (G-01 to I-02), the A17 lessons (J-01 to M-04), the A20
lessons (N-01 to P-04) and the README in this folder.

**Result:** A14 ran from 24-Dec-2026 (evening) to 26-Dec-2026, without helpers, in seven commits on main: opening db6a3384, STUDY
8c7fcaa0, AUDIT 48c7d8ea, registers 0ed7ac69, approval 3b49c3f4, the separate note in A06's record 2ca17e13, closure 9a5c4ca3.
ChatGPT asked for one correction in the whole topic: the opening (its view of the list of inherited items ended part-way). The STUDY, the
AUDIT, the issue sheet, the registers, the topic package, the approval, the A06 note and the closure passed the first time.

## Files for ChatGPT

- Q-01 ChatGPT's first view of a text file can stop at about 12,000 characters. Give a reading note with every file: number of lines and
  characters and the last line. Ask it to open the file again when it does not see that last line.
- Q-02 A register field is one very long line, so a diff of it cannot be read by eye. Give the exact words removed and added in the request,
  made by program and checked by putting the line together again.
- Q-03 Keep about 25 of the thread's 96 attachments free for the gates after the topic package.

## Study and audit

- R-01 A list of places taken from the STUDY can be too short. Search again by what follows the call, not only by names (13 became 22).
- R-02 Count the inherited items from the Owner text and from the rows, with two different programs; the older counting script missed rows
  (93 became 104). Recount A18's 101 in the same way.
- R-03 Prepare the reconciled record by comparing every AUDIT record with the STUDY's statements. The AUDIT's own notes on the STUDY were
  21; the comparison found 19 more.
- R-04 For a topic with addresses, chat ids and names in the old files: read through a masking reader, put placeholders in the text at the first
  writing, and scan every file before it leaves the work folder.

## Decisions of Rama

- S-01 A decision made for one topic is not carried over to the next without asking. The conflicts without a question were put to Rama again
  (R-1), and D-75 decides them for A14 only. Ask again for A15.
- S-02 A discrepancy with an approved record of a closed topic is shown first, and corrected only on Rama's decision, as a commit of its own:
  own diff, own review, own card, own post-push report (the A06 note).
- S-03 "Proceed" after two reviews in one message covers the first commit only. Each commit needs its own words or card.

## Reusable scripts (project files, a14/)

- m5/approval, m5/a06 (a one-file note in a closed topic's record), m5/closure and the requests on the temporary branch wip/a14-audit
  (WIP_A14_AUDIT/m5) are the newest versions (15 files at the approval, 1 at the note, 1 at the closure). closure/cfg.py now has
  two commit IDs, because the closure's base can be later than the approval commit.
- opening/tools/owntext.py and rows.py replace a16/opening/tools/inherited.py.
