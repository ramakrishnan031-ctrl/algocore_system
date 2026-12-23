# A16 lessons for A17 and the later topics

Written by Claude, 23-Dec-2026 (IST). Working note, not a project record; never merged into main. Read it with the A11 lessons
(L-01 to L-12), the A12 lessons, the A13 lessons (D-01 to F-02) and the README in this folder.

**Result:** A16 ran on 23-Dec-2026, from 10:55 IST, in six commits on main: opening da2d1328, STUDY 7696aa92, AUDIT 4e488a30,
registers ef0e4e97, approval ac71ffad, closure 89e118ae.
ChatGPT asked for corrections three times: the opening (one sentence on ownership), the STUDY (the helpers had not read the final
text) and the topic package (one comparison not made). The AUDIT, the issue sheet, the register diff, the approval diff and the
closure diff passed the first time.

## Correct from the start

- G-01 The text submitted must be, byte for byte, the text that every helper last read with "REMAINING FINDINGS: NONE". Plan this last
  round before the first submission of the STUDY and of the AUDIT. Any later change needs a new round, a small one if the change is small.
- G-02 Before the AUDIT is submitted, list every limit of the kind "X was not compared" or "not checked", and close each one that
  work on the baseline can close. A16 left one open (the officer's e-mail reports against the three approved samples). ChatGPT returned
  the topic package for it, and the AUDIT then had to be revised after its commit.
- G-03 A revision of the AUDIT after the registers were committed can make a copied cell of the Audit Findings Register differ. Run the
  step-9 comparison again, name the difference in the record (section 9.3), and align the cell in the approval commit.
- G-04 Do not write that a topic "hands" its own parts to another topic. It keeps its files and records the interfaces.
- G-05 Keep the owner of each inherited question. A shared finding closes only the part that this topic owns; the prior topic's entry
  stays open under its own number.
- G-06 Draft the record, the approval and the closure tools while ChatGPT reviews an earlier gate. Commit nothing early. This is what
  allowed A16 to finish in one day.

## How Rama and ChatGPT reply

- H-01 ChatGPT sometimes gives its verdict only in the chat, which Rama shares as a picture. When the picture shows the verdict and the
  files reviewed, no .txt is needed. When Rama asks whether a shared file is the right one, answer yes or no first, then why.
- H-02 Offer the choices of the record's section 22 in one approval card, with the recommended option for all of them. The same card can
  approve the commit in advance, "once ChatGPT passes the exact changes". The closure commit always has its own card.
- H-03 "Combined file" means several suitable files in one go (E-01). post_message takes at most 6 files per message.
- H-04 Three helpers at a time for the AUDIT's check was a one-time permission (D-68). The rule stays two.

## Delivery

- I-01 A16 used 85 of the thread's 96 attachments up to the closure report, and needs 8 more for the Sources refresh.
- I-02 The identifier scan also reports the Co-Authored-By address and some search patterns. Keep helper briefs that hold them out of
  the temporary branch.

## Reusable scripts (project files, a16/)

- opening/tools_v2/, study_package_rev2/tools/, audit/work/, audit_package/tools/, issue_sheet/tools/, registers/tools/, and m5/ (tools,
  approval, closure_prebuilt, requests). They use full object IDs in every diff, so a diff's hash does not depend on the clone. Change
  the topic, commit IDs, version numbers and file lists, then rehearse.
- m5/closure/tools/ holds the newest closure and Sources scripts. Check every combined Sources file against the committed files: A10's
  record ends without a line break, and the builder now states the one that it adds.
