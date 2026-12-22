# A12 lessons for A13 to A20

Written by Claude, 22-Dec-2026 (IST), after A12 closed (closure commit c6945056). Working note, not a project record; never merged
into main. Read it with the A11 lessons (L-01 to L-12) and the README in this folder.

**Result:** A12 ran from 21-Dec-2026, 17:28 IST, to its closure commit on 22-Dec-2026, 16:03 IST, in six commits on main:
opening 0d819dce, STUDY b3bea6fd, AUDIT b5fb9a17, registers 6a25b997, approval 199eef5d, closure c6945056. ChatGPT sent three
submissions back: the method decision sheet (one clarification to D3), the AUDIT at step 7 (two process-record corrections) and the
first register diff at step 8 (two corrections). It also raised early flags on the first STUDY draft, before the formal review.

## Keep doing

- K-01 Lean method (D-61): M1 opening, M2 STUDY, M3 AUDIT, M4 one combined issue sheet and one register commit, M5 record, approval
  and closure. Settle the method for the new topic in its opening decision; D-61 is A12's decision only.
- K-02 Two helpers at once, split by file, for the STUDY check and for the AUDIT check. A12's AUDIT check began with one helper and
  ran about 2.5 hours before Rama asked for two. Offer two from the start; never more than two.
- K-03 Prepare the next gate's package while ChatGPT reviews the current one, and send both together when nothing is committed
  early. A12 sent the approval's post-push report with the closure diff, and ChatGPT answered both in one reply.
- K-04 One decision card can cover the approval and the commit that follows ChatGPT's exact-diff PASS, if the card's own text says
  so. ChatGPT checks the screenshot for Rama's choice, so the card must be answered before the commit.
- K-05 Rehearse the commit, push and post-push scripts on a throwaway local origin before sending an exact diff.
- K-06 Ask all of Rama's choices for a gate on one card, each with a recommended option.

## Correct from the start

- C-01 A helper that is stopped early needs a close-out note, and the AUDIT must state the exact sequence of the checks (who, when,
  what each covered). Missing in A12's first AUDIT
  submission, which was sent back.
- C-02 After every build, scan the saved text for braces and code words, and recompute every ID list from its source. An unexpanded
  template expression reached ChatGPT in the first register diff, which was sent back.
- C-03 Every commit that moves the topic forward also updates the topic's entry in the Topic Completion Register. Missing in the
  same register diff.
- C-04 Status wording follows Document 10's order (UNDER REVIEW before RECONCILED before APPROVED); check the order of events in each
  sentence, not only the status word.
- C-05 Texts carry the commit's date. If a gate slips to the next day, rebuild the package before committing.
- C-06 Drafts go only into throwaway clones or the wip branch, never as untracked files in the main clone.
- C-07 For wip commits, pass Rama's GitHub noreply identity explicitly; one A12 wip commit went out with another author address.
- C-10 "Interface only" for files outside the topic's list must not exclude logic that the topic owns. Say so in the opening
  decision and settle doubtful cases from the code (A12's case: the 15:15 force-close).
- C-11 State what a status proves and no more: an UNKNOWN reconciliation does not show that a position is open (a STUDY flag).
- C-12 L-10 still applies: Claude ran a Python command that reads from standard input twice in A12, by slip. Nothing was changed.

## Delivery

- C-08 A thread holds 96 attachments and a message about 6. A12 reached 96 at its very last file. Count the attachments when the
  topic package goes out (step 11), and keep about 20 free for the approval, the closure and the Sources refresh (8 files); otherwise
  ask for a continuation thread before that point.
- C-09 The Sources refresh replaces 7 files one for one (limit 25): four registers, the topic's STUDY, its AUDIT with the intent
  sources, and the combined reconciled records. Build it from the closure commit, and send it after PUSH VERIFIED.

## Reusable scripts (project files, a12/m5/)

- approval_tools/ (approval diff, checks, commit, post-push), closure_tools/ (closure diff, report, commit, post-push),
  sources_tools/ (Sources refresh and its list). Change the topic, commit IDs, version numbers and file lists, then rehearse.
