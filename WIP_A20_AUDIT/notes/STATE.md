# A20 AUDIT: state (read this first after a restart)

- 24-Dec-2026, 16:32 IST (work was cut off by the usage limit from 15:12 to 16:12 IST; nothing was lost). M3 AUDIT, permitted by ChatGPT's PUSH VERIFIED for the STUDY commit 10ee3054 (sent by Rama 14:00 IST).
- Model Opus 5.6, effort max (Rama, 14:03 IST). No helper so far. Rama is asked for the number of helpers, or none, for the check of the assembled AUDIT.
- Save after every small part (Rama, 12:59, 13:02 and 14:03 IST): `cd /home/user/a20/audit/au && bash tools/ckpt.sh "message"` (scan first, push, compare with the remote).
- The alarm of 24-Dec-2026 16:15 IST rang; the next one is set for 21:15 IST (Rama's rule: never remove it; ignore it quietly when nothing is open).
- Baseline: trading-system-prod-snapshot at 970aabf3, read-only. No legacy check, script or test is run. No credential file is opened or searched.
- Work folder /home/user/a20/audit/au; copy /mnt/project-files/a20/audit/work; branch wip/a20-audit, folder WIP_A20_AUDIT (never merged).

## Where it stands
- All parts are drafted: 62 records (ISSUE 21, UNKNOWN 3, MATCH 38; KNOWN DEFECT given 0, contested 1 = TR-01).
  draft/: tr_1, tr_match, nt_1, nt_match, ch_1, ch_2, ch_match, fx_1, fx_match, lg_1, lg_match. ic/ic.txt: IC-01 to IC-09.
- Sources: 196 rows in 15 groups (is_src -> is_rows by tools/mkis.py; check tools/chk_is.py).
- Second reading of every record against the code: done, 24 corrections applied. After it two gaps in the sources were filled: the days 15-Jul and 17-Jul-2026
  (IS-270 to IS-276) and the operator's documents (IS-280 to IS-282; A16 SD-14 keeps the finding on them).
- Assembly: tools/build_audit.py WORK NEWREPO OUT -> out/A20_AUDIT_2026-12-24.md and out/evidence/A20_AUDIT_INTENT_SOURCES_2026-12-24.md.
  Templates in tpl/. Section 15.1 (the check) stands ready in tpl/check_none.txt for the answer "none"; tools/setcheck.py puts it in with the time of the answer.
- Third check of all 62 records against the old code: finished 15:11 IST, 11 records made more exact, saved (0b9911f5).
- Fourth reading, wording (declared time against real run, last writer against last finisher): finished 16:27 IST, 18 records; together 34 of 62 changed.
- Checks: tools/chk_q.py (quotations in the records), tools/chk_inh.py LEDGER (inherited items), builder's own lines (points, statements, rows not cited).

## Revision 1 (after ChatGPT's review of 16:43 IST: NOT PASS, R1 CH-05, R2 CH-06, R3 CH-07; FX-03 better MATCH)
- Done 24-Dec-2026, 17:00 IST, at xhigh effort (Rama 16:50/16:51 IST: max only for study and audit fieldwork in the legacy repo; no helpers any more).
- 64 records: ISSUE 19, UNKNOWN 3, MATCH 42; CH-05 -> CH-46, FX-03 -> FX-35, rows 19 and 48 -> CH-47, CH-48; sections 7.6 and 12.3 new; 200 source rows.
- Tools and package: /home/user/a20/pkgr1 (copy /mnt/project-files/a20/audit/pkg_tools_rev1); new diff bab87df6, tree 935f7c0f, base 10ee3054.
  Five files in /mnt/project-files/a20/audit/chatgpt_package_rev1/. The reviewed first version stays in chatgpt_package/ (diff 253a114d, not used any more).
- Next: ChatGPT's fresh review (two verdicts) -> commit card to Rama -> in /home/user/a20/pkgr1: bash tools/commit_all_audit.sh APPROVAL_FILE -> report ->
  PUSH VERIFIED -> M4 sheet (au/sheet, to be adapted: 19 issues, no CH-05 and FX-03, CH-06 and CH-07 narrowed, IC conflicts of section 12.3 shown).

## AUDIT COMMITTED (24-Dec-2026, 17:17:18 IST): 2a64280ba5afad87c965a2b8f96e40edd185176e
- ChatGPT PASS on both verdicts of Revision 1; Rama's message of 17:17 IST: "Option A - Approve and commit". K0 to K9 and F0 to F6 PASS.
- Report and logs: /mnt/project-files/a20/audit/commit/. M4 sheet, first version, sent with the report: /mnt/project-files/a20/issue_sheet/review_v1/
  (built from sheet/ with commit 2a64280b; checker 20 of 20).
- Next: ChatGPT's PUSH VERIFIED and its review of the sheet (six recommendations, three suggestions) -> insert word for word -> the sheet to Rama, answers by a
  plain message -> read-back -> register commit (AFR 87th with 22 lines, OIR 96th, TCR 176th) -> M5.

## SHEET WITH RAMA (24-Dec-2026, 17:23 IST)
- ChatGPT (sent 17:21 IST): PUSH VERIFIED for 2a64280b; issue sheet PASS, no REQUIRED point; texts inserted word for word (sheet/mk_recs.py, recs.py); checker 23 of 23.
  No Open Issues Register entries for IC-02, IC-03, IC-06, IC-08, IC-09; they go into the reconciled record.
- Final sheet: /mnt/project-files/a20/issue_sheet/final/. Rama answers by a plain message. Then: read back once, he confirms, one register commit
  (AFR 87th: 22 lines; OIR 96th; TCR 176th), ChatGPT reviews the exact diff, commit card.

- Register tools ready and tried with test words (reg_tools/ here; run from /home/user/a20/reg/tools): answers.py with Rama's words (keys as answers_DRAFT.py, plus RBQ, RBIC, REQ)
  -> readback.py -> his confirmation -> build_register_package.sh answers.py -> make_review_files.py OUTDIR HH:MM ANSWERS READBACK -> ChatGPT -> card -> run_commit.sh SHA.

- 24-Dec 17:40 IST RAMA ANSWERED (file f24033de, a20/issue_sheet/answers/): T1 for G1 to G6; Q-01 to Q-03 OPEN; KD-1 OPEN; ChatGPT's recommendations and suggestions
  accepted as Phase 2 inputs only; five IC unresolved, no OIR entries. Read-back 2d50cf7b (a20/issue_sheet/readback/) sent with a card; WAITING for the confirmation. The register
  change may be prepared only AFTER it (Rama's file, section 6). readback.py now quotes the file. To do then: answers.py; MEAN in build_registers.py = Rama's own sentence.

- 24-Dec 17:44 IST RAMA CONFIRMED the read-back (file b0857b3e, a20/issue_sheet/answers/). REGISTER PACKAGE BUILT 17:46 IST: diff 62561314, tree 383e7ea5, message 625f51b4; own check 43 of 43,
  validator PASS, rehearsal PASS. Four files with Rama for ChatGPT (a20/registers/review_v1/). WAITING for ChatGPT's PASS; then a card to Rama; then
  bash /home/user/a20/reg/tools/run_commit.sh <full diff sha>; then mk_post_push_report.py.

- 24-Dec 17:51 IST CHATGPT: register diff NOT PASS, one wording correction (origin of the table cells). REVISION 1 SENT 17:55 IST: diff 331a27e2, tree 83e07069, message unchanged
  (625f51b4); own check 46 of 46; files a20/registers/review_rev1/. Next as before: PASS, card, run_commit.sh <full diff sha>, report.
- LATER (proposed to ChatGPT, not decided): the same sentence in the committed AFR sections of A12, A13, A16, A17 (lines 2361, 2500, 2590, 2684), a similar one in A06 to A11.

- 24-Dec 18:01 IST CHATGPT PASS on Revision 1; 18:02 IST Rama's card "Approve and commit". REGISTERS COMMITTED AND PUSHED: 35a6c674c22065b0528e692abdd1e3338f437f2a (K0 to K9, F0 to F6 PASS).
  Post-push report sent (a20/registers/commit/). WAITING for ChatGPT's PUSH VERIFIED; M5 must not start before it.
- LATER, separate change, to be put to Rama after A20's closure: the origin wording in the AFR sections of A12, A13, A16, A17; look at the tables of A06 to A11 first.

## What is left
1. Rama's answer to the helpers card: NONE (24-Dec-2026, 16:29 IST). The package was built with it (diff 253a114d, tree f9c3581b) and sent to Rama at 16:31 IST:
   five files in /mnt/project-files/a20/audit/chatgpt_package/. WAITING for ChatGPT's step-7 review (two verdicts), which Rama brings.
   Scripts: /home/user/a20/pkga/tools (copy /mnt/project-files/a20/audit/pkg_tools).
2. If none: write /home/user/a20/pkga/answer.txt (OPTION=none, TIME=hh:mm IST of the answer), run `bash /home/user/a20/pkga/tools/finish_package.sh`, send the
   five files of /mnt/project-files/a20/audit/chatgpt_package/. If one or two: write the briefs, one fixed SHA-256 list, own temporary branches, and
   rewrite check_none.txt, edits_tcr.py, make_request.py and MESSAGE.txt.
3. Package for ChatGPT's step-7 review: exact diff = AUDIT + sources file + TCR 175th (A20 Status up to date: STUDY commit approved by Rama 24-Dec-2026 13:56 IST,
   PUSH VERIFIED; effort max for the lead from 14:03 IST; Rama's answer on helpers). DR only if a decision is needed. Next free: D-73, OIR 96th, AFR 87th.
4. Commit card to Rama only after ChatGPT's PASS. Then commit, push, fresh-clone check, report; ChatGPT's PUSH VERIFIED.
5. M4: one combined issue sheet, answers asked by a plain message (no card, nothing recommended).

- 24-Dec 18:05 IST CHATGPT PUSH VERIFIED the register commit 35a6c674; M5 may proceed (steps 9 to 11 first). M5 STARTED. Work folder /home/user/a20/m5 (tools, draft, requests, out,
  package; save with `bash /home/user/a20/m5/ckpt.sh "message"`: branch folder WIP_A20_AUDIT/m5, copy /mnt/project-files/a20/m5/). Pattern: pattern_a17/ there (from a17/m5).
  Plan: tools/m5lib.py done (parses the commit); then step9.py, tables.py, draft/tpl_a.md, tpl_b.md, ltr_rows.py, build_record.py, check_record.py; then package and request.

## 24-Dec-2026 18:22 IST — M5: TOPIC PACKAGE READY, SENT TO RAMA FOR CHATGPT'S STEP-12 REVIEW
- Record A20_RECONCILED_TOPIC_RECORD_2026-12-24.md, f2c452d1, 585 lines; request 4ca9f6aa; package folder m5/package (9 files + request).
- Checks: step 9 60/60; check_record 0 fails; validator 95 PASS with the record in a copy; scan 0.
- Nothing of M5 is on main (35a6c674). NEXT: ChatGPT's review. After PASS: Rama's P1, P2 and approval; approval commit D-73 (DR 55th), TCR 177th.
- Rebuild: requests/build_record_package.sh REPO BASE 2026-12-24 24-Dec-2026.

## 24-Dec-2026 18:42 IST - STEP 12: NOT PASS (one point, REQUIRED-01), WAITING FOR RAMA'S CARD
- ChatGPT's review 18:36 IST: eight files PASS; the record NOT PASS, section 23.2, second condition: are the five conflicts IC-02, 03, 06, 08, 09 unresolved issues under Document 05, 11.2/11.3 (then OPEN entries) or not (then explain)? Rama's direction is needed.
- Card to Rama 18:39 IST (cmsg_017NEqp8H71QAt8oUMDxyZhrRM2SxFYGhE9PgWAjE8Lvey): "No separate entries, as you said before" (recommended) / "Add five OPEN entries". NOT ANSWERED YET.
- Precedent: A12 28 conflicts/8 with a question, A13 21/2, A16 24/5, A17 18/3; 73 of 91 closed without question and without an entry.
- Prepared, not applied: tools/apply_rev1.py (changes draft/tpl_a.md and tpl_b.md from draft/v1/), requests/build_record_package_r1.sh, requests/rev1_request.py. The trial build passed every check. The drafts are back at the first version.
- IF option 1: python3 -I -B tools/apply_rev1.py HH:MM; bash requests/build_record_package_r1.sh REPO BASE 2026-12-24 24-Dec-2026 -> /mnt/project-files/a20/m5/package_rev1/ (3 files); read the result; send.
- IF option 2: register change first (OIR 97th: A20-05 to A20-09; TCR 177th; AFR line on the five), exact diff, ChatGPT PASS, card, commit, PUSH VERIFIED; then the record is rebuilt on the new base.

## 24-Dec-2026 18:43 IST - RAMA: "OPTION A — NO SEPARATE ENTRIES" (18:42 IST); REVISION 1 OF THE RECORD BUILT AND SENT
- Package: /mnt/project-files/a20/m5/package_rev1/ (record 3f7b30cf, exact diff 60a3ac30, request). All checks pass. WAITING for ChatGPT's focused review.
- After its PASS: one card to Rama for P1, P2 and the package approval; then the approval commit (D-73 also records this direction).

## 24-Dec-2026 18:52 IST - STEP 12 PASSED; WAITING FOR RAMA'S PACKAGE APPROVAL CARD
- ChatGPT 18:48 IST: Revision 1 PASS, complete package PASS, one MINOR wording (23.2, second condition), P1 (a) and P2 (a) advised.
- Card to Rama 18:48 IST (cmsg_017NEqp8H71QAt8oUMDxyZhrN3Z9B5EByAf3177cC9Qh85): approve with the wording fix (recommended) / exactly as it stands / not yet.
- Approval change built in m5/approval (cfg.py with PENDING = True; tools/). After the answer: set HHMM, ANSWER, HOW, PENDING = False; bash tools/build_package.sh ../cfg.py from tools/; python3 -I -B ../requests/approval_request.py ../approval/cfg.py. For "exactly as it stands": take the wording replacement and its mentions out of build_approval.py, check_approval.py, mk_message.py, approval_request.py.

## 24-Dec-2026 19:33 IST - RAMA APPROVED THE PACKAGE (19:30 IST, typed: "OPTION A — Approve, with the small wording fix"); APPROVAL DIFF SENT
- Package: /mnt/project-files/a20/m5/approval_package/ (5 files; diff 9b59753b, tree 482f995b, message b3c5d60b, request 96c1f3a6). All checks and the rehearsal pass.
- WAITING for ChatGPT's exact-diff review. After its PASS: card to Rama for the commit; then a run_commit.sh like A17's (tools/commit_and_push_approval.sh, post_push_verify_approval.sh; export A20_RECORD), post-push report, PUSH VERIFIED; then the closure change (TCR 178th).

## Approval committed; closure prepared (24-Dec-2026, 19:42 IST)
- ChatGPT's exact-diff PASS and Rama's go-ahead ("Approve and commit") both reached Claude at 19:37 IST. Approval commit 0473bc1e2a6ecccf22e878a5d136d93957585490 (tree 482f995b)
  pushed 19:38 IST; fresh-clone checks F0 to F6 PASS. Post-push report cc919f03 (m5/approval_report/) sent to Rama; waiting for ChatGPT's PUSH VERIFIED.
- Closure (TCR 178th only) is prepared, not built: closure/cfg.py has APPPV = "NOT YET". When PUSH VERIFIED has arrived: set APPPV (and DAY/ISO if the day changed), then
  bash closure/tools/build_package.sh closure/cfg.py; python3 -B requests/closure_request.py closure/cfg.py; send the 2 files. A trial build passed all checks (19 of 19) and was deleted.
- After the closure is verified: closure/tools/build_sources_a20.py and make_sources_list.py (tried once on a scratch folder), 7 files + list.

## Closure sent for review (24-Dec-2026, 19:49 IST)
- ChatGPT's PUSH VERIFIED for 0473bc1e reached Claude 19:48 IST. Closure package built from it (diff 57be6606, tree 05055416, message 1bfa326f; 19 of 19 checks, validator, scan, rehearsal PASS);
  request 20d307c1 and the diff sent to Rama for ChatGPT. Nothing committed. After PASS: card to Rama, then closure/run_commit.sh, closure/authority.txt, requests/post_push_report.py closure.
- If the commit happens on 25-Dec-2026 or later: the texts say CLOSED on 24-Dec-2026; rebuild with the new day and send again.

## Closure pushed (24-Dec-2026, 20:07 IST)
- ChatGPT's PASS and Rama's go-ahead 20:06 IST; closure commit 3bca834781b41ec4bb2bbf5c31d18292a0b0c551 pushed 20:06 IST, K0 to K9 and F0 to F6 PASS; report 0da02181 sent. Waiting for PUSH VERIFIED (then A20 is CLOSED).
- Sources refresh built in m5/sources_refresh/ of the project folder (7 files and the list); send only after PUSH VERIFIED. Lessons: /home/user/a20/lessons.

## A20 CLOSED (24-Dec-2026, 20:20 IST)
- ChatGPT's PUSH VERIFIED for 3bca8347 arrived 20:20 IST (picture). Sources refresh sent in two messages 20:21 IST. Start note for A18: /mnt/project-files/a18/opening/. Lessons branch 419ffadc.
- Open: Rama's confirmation of the swap; the side point on the provenance sentence (A12, A13, A16, A17).

- 24-Dec-2026 20:45 IST: A20 CLOSED (3bca8347). Handover 12 (6a1b1f74) sent to Rama; A14 runs in Discussion - 30. Nothing open here; ignore the 21:15 alarm.
