# A20 lessons for A18 and the later topics

Written by Claude, 24-Dec-2026 (IST). Working note, not a project record; never merged into main. Read it with the A11 lessons
(L-01 to L-12), the A12 lessons, the A13 lessons (D-01 to F-02), the A16 lessons (G-01 to I-02), the A17 lessons (J-01 to M-04) and the
README in this folder.

**Result:** A20 ran on one day, 24-Dec-2026, without helpers, in six commits on main: opening d003bb94, STUDY 10ee3054, AUDIT 2a64280b,
registers 35a6c674, approval 0473bc1e, closure 3bca8347.
ChatGPT asked for corrections before a PASS on the opening (two rounds), the STUDY (two points), the AUDIT (three points), the register
diff (one point) and the topic record (one point). The issue sheet, the approval diff and the closure diff passed the first time.

## What ChatGPT corrected

- N-01 Never write that a diff's text is "true before and after the commit". It describes the register as it will stand after the approved
  commit; the dates are the dates of the decision and of the version.
- N-02 A rule must not contradict its own exceptions. "This entry authorises no helper", followed by the terms on which helpers may start,
  was returned. Read each decision entry once as somebody who knows only that entry.
- N-03 The last phase to finish is not always the last one to write. Where two processes can write one file without a lock, say who wrote
  last, and allow for every writer whose timing is not established.
- N-04 An ISSUE needs a source that asks for the missing thing. The name of a function, or a wish of the auditor, is no source. What no
  source asks for is a coverage observation without a result.
- N-05 A check that passes, or is not reached, under its declared conditions is a MATCH. Do not add it to an ISSUE to make a list fuller.
- N-06 One ISSUE record holds one established fault. Leave out of it the parts that rest on another topic or on no source.
- N-07 A sentence on where a table's text comes from must hold for every column. Name each origin: the AUDIT's words, Rama's decisions,
  Claude's cross-references. (The same broad sentence stands in the register sections of A12, A13, A16 and A17: open, for Rama.)
- N-08 Conflicts between sources that no question covers: say in the record's closure position (section 23.2) for each condition of
  Document 05, section 11.2, why they need no register entry. Rama's direction for A20 (24-Dec-2026, D-73): no separate entries where the
  conflict belongs to a finding with an agreed treatment and has no question of its own. Name each conflict with its finding.

## Working alone

- O-01 No helpers any more (Rama, 24-Dec-2026, 16:50 IST, all topics). Read the whole text against the code in separate passes, one purpose
  each: every record against its lines; the sources; the wording (declared time against real run, "is written to", last writer).
- O-02 Effort: max only for study and audit fieldwork in the legacy repository; xhigh for corrections, registers and the topic package.
- O-03 Save after every small part (one command: scan, push to the temporary branch, copy to the project folder), and keep STATE.md current.
  A usage limit stopped the work for an hour on 24-Dec-2026 and nothing was lost.
- O-04 Keep the restart alarm for the end of the 5-hour window set. If it rings and nothing is open, ignore it quietly.

## Gates and answers

- P-01 ChatGPT wants the commit card shown to Rama only after its PASS on the exact diff. One card for each commit; "approve the package"
  is not "commit".
- P-02 Draft the closure change while the approval commit is being verified, with the verification day set to "NOT YET" so that no
  request can be built. Build and send it only after PUSH VERIFIED.
- P-03 The texts of a closure carry the day. If the commit slips past midnight IST, rebuild and send the diff again.
- P-04 Take each time from the clock (`TZ=Asia/Kolkata date`) at the moment of writing.

## Reusable scripts (project files, a20/)

- m5/tools, m5/requests, m5/approval and m5/closure are the newest versions (13 files at the approval, 1 at the closure). Each package has a
  cfg.py: change the topic, commit IDs, version numbers and file lists there and in the builders, then rehearse. The two run_commit.sh files
  show the last step. The build runs its checks in parallel and takes about 30 seconds.
