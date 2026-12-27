# A15 STUDY: state

- Started 26-Dec-2026 13:40 IST after ChatGPT's PUSH VERIFIED of the opening commit 5b4adb07 (D-76). Claude alone, max effort for fieldwork.
- Workspace /home/user/a15/study (ev = evidence drafts, root = STUDY draft, notes = per-file notes, tools). Plain copy without the D-07
  excluded files: /home/user/a15/plain (1,435 of 1,438 files; .env.example, config/accounts.csv and step2_cleanup_env_files.txt left out).
- Read legacy files only with tools/mread.py (masks e-mails, IPs, chat ids, tokens, user names). Save with tools/ckpt.sh "msg"
  (wip/a15-topic, WIP_A15/study + project folder a15/study).
- Parts: 1 core+watchman unit; 2 reports; 3 17 scripts; 4 ops/; 5 dashboard backend + gui-dashboard.service; 6 pages, docs, tests.

## Progress
- 13:43 IST: Part 1 read in full (LOG 472, EVC 700, ETL 320, DST 74, MAN 110, WMU 34 = 1,710 lines): notes/P1_CORE.md (CL-S001..S080).
  Open: cite stdlib rules (CL-P001); confirm owners of forward_shadow_record.py, output_retention.py, backup_retention.py, db_retention.py.
  Masking: account ids look like 2-4 capitals + 3-6 digits (now masked); names of people appear in account_registry comments: never copy.
- Part 2 complete: daily_report.py (1,946), daily_trade_review.py (2,924), signal_status.py (156), style_constants.py (118), __init__.py (0),
  output/.gitkeep (1) read in full: notes/P2_REPORTS.md (RP-S001..S082). Cross-checks cited: core/state_store.py get_today_closed_pnl
  (exit-date basis), cron line L114-115, cron_registry L530-574. Checkpoint e2298097 (DTR notes).
- Next: part 3, the 17 scripts (list from tools/a15_paths_from_index.txt + cat.tsv).
- Part 3 complete: the 17 scripts (6,388 lines) read in full: notes/P3_SCRIPTS.md (SP-S001..S185, corrections SP-S095, SP-S165).
  Checkpoint c05f91e4. Cross-checks cited outside A15: core/market_windows.py L263-266, capital/kill_switch.py L315-328, main.py L2180,
  L2260, L3930, L4074; core/schema.sql strategy_metrics; core/analytics_schema.sql candles.
- Next: part 4, ops/ (14 files).
- 14:05 IST: part 4 complete (ops/ 14 of 14, CT-S001..S043, CT-P001), checkpoint f3d1f8e7.
- Next: part 5, dashboard backend (46 files, 20,692 lines) + ops_dashboard/deployment/gui-dashboard.service (26). Notes in
  notes/P5_DASH.md, prefix DB. Order: small files, app.py, auth.py (mechanism names/locations only), config, readers, api, services.
About 14:16 IST (first written as 14:25 without a time check; corrected 02:35 IST 27-Dec): part 5 api complete (14 of 14 api files; DB-S105..S135), checkpoint a58547cf. Next: 22 services files (order: freshness,
summary_bar, operations, pipeline_state, strategy_meta, strategy_score, capacity, controls, audit, system_health, system_logs, trade_logs,
then analytics_period, config_view, execution_analytics, holdings, live_activity, scanner_attribution, slippage_analytics, strategy_health,
strategy_ranking, strategy_tower). Part-6 checks noted: screen 06 filtering (DB-S126), audit ref_id stability (DB-S132).
02:31 IST 27-Dec-2026 (checked against the pypi.org Date header): resumed after an API error stopped the turn at about 14:18 IST 26-Dec.
Model switched to Opus 5.6 as Rama's 26-Dec 13:04 IST rule says (5.5 only until midnight IST); tools/ckpt.sh now writes the Opus 5.6
co-author line. Continuing with the services files, notes from DB-S136.
02:44 IST 27-Dec-2026: part 5 complete (backend 46 files + gui-dashboard.service; DB-S001..S214). Next: part 6 (33 pages + components.js functional read;
19 dashboard docs + 4 dated reports historical read; 49 tests intent read; inventory items; 2 third-party JS files). Notes in notes/P6_PAGES.md, prefix DP.
03:13 IST 27-Dec-2026: part 6 complete (DP-S001..S150): 33 pages + components.js, 23 documents, 49 tests (intent), inventory items. All 230 files are read or inventoried.
Corrections found by the new text-only name check (tools/sqlnames.py): DB-S219/S220 (last successful order always empty) and SP-S154/S155 (trade journal MFE always empty).
Next: inherited items (269 owner rows + 7 A11 handoff rows, 31 OIR, 60 AFR, 114 owner-text records) mapped to the notes; handoff map; coverage ledger; then the STUDY.
METHOD EVENT (between 03:09 and 03:13 IST): one throwaway check loaded the TEXT of core/schema.sql and core/analytics_schema.sql into an empty in-memory SQLite of my own to test names. It is not used as
evidence, its script was deleted, and it was replaced by tools/sqlnames.py, which only reads text. To be stated in the package.
03:50 IST 27-Dec-2026 (pypi.org Date header 22:17:54 GMT): eight evidence files written from the notes (builders in asm/, files in ev/): logging and evidence (CL), reports (RP),
scripts (SP), Control Tower (CT), dashboard frame and readers (DB), dashboard routes and services (DB), dashboard pages (DP), documents, tests and other files (DP).
tools/idcheck.py: 780 IDs, none defined twice, none named without a definition. Next: PI (inherited items and handoffs), FI (inventory and coverage ledger), the STUDY.
08:00 IST 27-Dec-2026 (pypi.org Date header 02:30:52 GMT): evidence files done and saved: the eight of the reading parts; three of the inherited-items ledger (PI, tools/pi);
the coverage ledger (FI, tools/fi; 230 files, 82,867 lines, equal to the index's path rule and D-76 D3). NEW FACT for the AUDIT: the design texts and pictures of the 22 screens
(gui/NN. Name.txt/.png) and docs/decisions/CONTROL_PLANE_DESIGN_17-Aug-2026.md are named as authority and are in neither the snapshot nor its history (FI-S040, S041):
ask Rama in the package whether those files still exist on the PC. Next: one evidence file with the component chains (question 27) and the metric tracing (question 10);
then the STUDY section by section (root/A15_STUDY_2026-12-27.md); then the self-check: every statement against its cited lines (also the parts of the PI files not yet read in built form:
part 1 rows 25-172, part 2 tables 2.2 and 2.3, part 3 sections 5 to 9); update tools/fi/second.txt with what is read again.
08:44 IST 27-Dec-2026 (pypi.org Date header 03:13 GMT): STUDY complete (root/, 668 lines, 18 sections, 13 evidence files in ev/). Compared sentence by sentence with the statements it names.
Checks: IDs 1,009; tables 77; quotes looked at; validator 95 PASS; scan 0; rehearsal K0-K9, F0-F6 PASS. Package in /mnt/project-files/a15/study/chatgpt_package (request, 14 files, exact diff 73f43739, own-check
changes); tools in a15/study/pkg_tools; work folder /home/user/a15/pkg. NEXT: ChatGPT's two verdicts; Rama's card only after PASS; commit with tools/commit_all_study.sh (approval file); post-push report; PUSH VERIFIED; then the AUDIT.
09:42 IST 27-Dec-2026 (pypi.org Date header): Rama's new direction (ChatGPT files in a15/study/chatgpt/): the STUDY stays unchanged; GUI (ops_dashboard/) and the report generator (reports/) are set aside for ChatGPT's
review and for the AUDIT; no scope amendment now (only a proposal when the AUDIT is prepared). Navigation note written: notes/A15_NAVIGATION_NOTE_RETAINED_EXCLUDED_MIXED_2026-12-27.txt (tools in a15/study/nav).
Gaps reported: 17.1 does not name CL-U011 and SP-U003; "This agrees with CT-S013" in DP-S118 (and the pointer in DB-S154) is wrong. Boundary question: SCV, TRJ, RXC, GPB, GTC, GWP kept as retained.
09:56 IST 27-Dec-2026: ChatGPT PASS for the retained STUDY (a15/study/chatgpt/CHATGPT_A15_RETAINED_SCOPE_STUDY_REVIEW_2026-12-27.txt); five more scripts set aside (SCV, TRJ, GPB, GTC, GWP), RXC in part. Audit-start matrix written: notes/A15_AUDIT_START_COVERAGE_MATRIX_2026-12-27.md (ten units; builder a15/study/matrix). Rama: xhigh only for auditing the legacy code, high for the rest. WAITING: Rama's card on the STUDY gate; ChatGPT's view on Q1-Q4 and on the STUDY commit. No AUDIT work before the card is answered.
10:11 IST 27-Dec-2026: ChatGPT's matrix review: PASS WITH CLARIFICATIONS, planning only; Q1-Q4 accepted with limits; full STUDY step-5 review still owed; two separate commits (STUDY, then D-77/TCR 187), then the AUDIT. Request for the full review written (notes/A15_FULL_STUDY_STEP5_REVIEW_REQUEST...). D-77 + TCR 187 drafted and rehearsed on top of the STUDY commit (scope/tools, build_scope.sh); card.txt holds @PENDING@ until Rama answers the card on the five scripts; then make the request file for the exact diff.
10:19 IST 27-Dec-2026: ChatGPT: full STUDY PASS (step 5) with four MINOR points, exact diff 73f43739 PASS (chatgpt/CHATGPT_A15_FULL_STUDY_STEP5_AND_DIFF_REVIEW_2026-12-27.txt). M-01 DP-S118, M-02 DB-S154, M-03 CL-U011 and SP-U003 in 17.1, M-04 STUDY section 3 last row must be 35 files / 6,836 lines (confirmed against FI 3.4): no file changes; carry all four into the AUDIT and the RECONCILED TOPIC RECORD. ChatGPT also recommends leaving the five scripts out; Rama's own card on that is still open. Card for the STUDY commit posted. main clean at 5b4adb07.
10:21 IST 27-Dec-2026: Rama approved the STUDY commit (card 10:18 IST). COMMITTED AND PUSHED: 176545865af9131f485e19a27ead89d03f1442ed (10:18:40 IST), K0-K9 and F0-F6 PASS; main = 17654586. Post-push report in /mnt/project-files/a15/study/commit/. WAITING: ChatGPT's PUSH VERIFIED; Rama's card on the five scripts (then card.txt, build_scope.sh, request for the D-77 diff). TCR 187 now also records M-01 to M-04.
10:47 IST 27-Dec-2026: STUDY commit 17654586 PUSH VERIFIED by ChatGPT (10:44 IST). D-77 package made: request, text and changed words, exact diff 3054e784 (tree 19b7f6e3), in /mnt/project-files/a15/scope/. The five-script card is withdrawn: Rama's approval card for the D-77 commit must NAME the five scripts and the partial audit of the excursion job (D-77 text says so). WAITING: ChatGPT's verdict on the diff.
11:34 IST 27-Dec-2026: ChatGPT NOT PASS on D-77 v1 (three REQUIRED: status, agy_runner.py partial, ten units inside the six parts). REV2 made: D3 = five scripts + two partial audits (own approval of Rama), D4 STUDY not rewritten, D5 effort; 30 files/7,288 lines full, 2/783 part, 198/74,796 out; diff f0bf161e (tree 2c5fd603) in /mnt/project-files/a15/scope/. Rama's card must name the five scripts, reconstruct_excursions.py and agy_runner.py. WAITING: ChatGPT's verdict on REV2.
11:55 IST 27-Dec-2026: ChatGPT NOT PASS on REV2: Rama's new note 'prefer ChatGPT ai (instead of agy ai) ... so ignore existing agy'. ChatGPT set aside only agy_runner.py; the watchman, log review and candle check also run on agy, so a CARD asks Rama how far (option 1 recommended: runner, watchman + unit, log review out; candle check only its own comparison). REV3 drafted for option 1 (26 full/6,132; 2 part/931; 202 out/75,804; recounted); tools/card6.txt holds @PENDING@. After the answer: fill card6.txt (or rebuild for option 2/3), write the request text of section 3/4 for REV3, build, send.
11:54 IST 27-Dec-2026: Rama (ChatGPT chat): 'In new system: One & only ai is ChatGPT, nothing ekse' = Phase 2 input; ChatGPT says it does not answer the A15 AUDIT-scope card, which stays open. Added to D-77's rationale (REV3 draft).
11:57 IST 27-Dec-2026: Rama's card answer (11:54 IST): 'The AI runner, watchman and log review' = D-77 D6. REV3 built and sent: diff 6ce80c21 (tree 90ed9cd0), base 17654586; 26 full/6,132, 2 part/931 (RXC, GDI), 202 out/75,804. WAITING: ChatGPT's verdict; then Rama's card naming the five scripts and reconstruct_excursions.py (D3) with the commit.
12:14 IST 27-Dec-2026: REV3 NOT PASS (one point: A2 'programs of D6'). REV4 built: diff 4af24a47 (tree de020cca), base 17654586; only that sentence and 'two reviews'->'three reviews' changed. WAITING: ChatGPT's verdict; then Rama's card naming the five scripts and reconstruct_excursions.py (D3) with the commit.
12:25 IST 27-Dec-2026: REV4 PASS (ChatGPT, 12:22). Rama's card 12:22 IST: approved, D3 included (five scripts + reconstruct_excursions.py in part). D-77 COMMITTED: 3bacf1eb48c718ea9d83952addb269e56f9bab62 (12:23:53 IST), K0-K9 and F0-F6 PASS. WAITING: ChatGPT's PUSH VERIFIED. THEN: effort xhigh, AUDIT unit 1 (redo the matrix lists for 26/2/202 first).

## 27-Dec-2026 AUDIT (M3), started 12:40 IST after PUSH VERIFIED of D-77 (3bacf1eb)
- Folder study/audit: m2.py (rows by unit), rec.py (records of closed topics), is.tsv (intent sources, checked by tools/ischeck.py), u/Un.txt (records
  in markup @@ISSUE / @@UNKNOWN / @@MATCH / @@INH). IDs: LG U1, EV U2, TL U3, CC U4, HP U5, MD U6, XR U7, SM U8, TW U9, XU U10.
- Units 1 to 4 drafted. NEXT: unit 5 (health endpoint and probes), then 6 to 9, then 10, then consolidation.
- 27-Dec-2026, AUDIT: units 5 to 8 drafted in audit/u (HP, MD, XR, SM); IS rows up to IS-076; quotes 142, bad 0. Next: unit 9, Control Tower (ops/, 14 files), then unit 10.
- AUDIT, 27-Dec 13:15 IST: units 9 and 10 written (TW-01 to TW-38; XU-10, XU-30, XU-31); all 52 inherited rows marked A are answered (tools/inhcheck.py);
  quotes 165, 0 bad. No new finding for unit 10: that nobody notices when the probe or the disk monitor itself stops is A16 JR-11, JR-12.
  NEXT: tools/build_audit.py assembles AUDIT, intent sources and coverage ledger into audit/out/; then own check; then the package.
13:27 IST 27-Dec-2026: AUDIT finished and packaged for ChatGPT's step-7 review: audit/out (three files), package in the project folder
a15/audit/chatgpt_package (request, AUDIT, intent sources, ledger, exact diff eabbc34d from 3bacf1eb, tree 4bbd79a4; TCR 188th). Tools:
audit/pkg_tools and /home/user/a15/auditpkg (build_audit_package.sh, make_request.py, commit_and_push_audit.sh, post_push_verify_audit.sh, vars.sh).
NEXT: ChatGPT's two verdicts; card to Rama only after PASS; commit; post-push report; PUSH VERIFIED; combined issue sheet (KD-1, IC-01 to IC-06).
13:45 IST 27-Dec-2026: ChatGPT's step-7 review of the AUDIT: NOT PASS (MD-04 and TW-06 not minor; minor points). Revision 1 built: minor 10, KNOWN DEFECT
(provisional) 3 (MD-01 lost the label), ledger section 5 new, IS-092 new. Package a15/audit/chatgpt_package_rev1, exact diff 4bd4a6b8, tree d0b7a566.
NEXT: ChatGPT's two verdicts on Revision 1; card to Rama only after PASS.
14:00 IST 27-Dec-2026: ChatGPT's review of Revision 1: NOT PASS (only MD-01's reasons, IS-092). Revision 2 built: MD-01 split into three script values and
four others, IS-093 new, KNOWN DEFECT (provisional) again 4. Package a15/audit/chatgpt_package_rev2, exact diff 986f5c42, tree aebc8cef.
NEXT: ChatGPT's two verdicts on Revision 2; card to Rama only after PASS.
14:19 IST 27-Dec-2026: ChatGPT's two reviews of Revision 2 (14:08): NOT PASS (MD-01 per value; scope points that quote the FIRST draft of D-77, 10:46 IST; effort
disclosure). Revision 3 built: MD-01 label for the memory value only; TW-08 new (latent), TW-06 sentence corrected, after a re-read at xhigh of what had run at
high effort (session record: xhigh 12:39 to 13:06 IST, then high). ISSUE 35, UNKNOWN 7, MATCH 69 = 111; latent 11, minor 10; KD (provisional) 4. Scope NOT widened
(D6 stands). Package a15/audit/chatgpt_package_rev3, exact diff 84233840, tree 24967ea1. ChatGPT's Sources: Decision Register _AT_3bacf1e replaces _AT_5b4adb0.
NEXT: ChatGPT's two verdicts on Revision 3; card to Rama only after PASS.
14:40 IST 27-Dec-2026: Revision 3 PASS, both verdicts (14:34). Commit card posted; after approval: write APPROVAL.txt, run tools/commit_all_audit.sh in auditpkg.
14:37 IST 27-Dec-2026: Rama approved (14:35). A15 AUDIT COMMITTED: 02b0d6153f5461e5f18f6bd0d31f90f709307ee9 (14:36:20 IST), K0-K9 and F0-F6 PASS. Report a15/audit/commit/. WAITING: ChatGPT's PUSH VERIFIED; THEN the combined issue sheet (ask accept/reject of the 4 provisional labels, TW-04's readings, apart from treatment; IC-01 to IC-06).
14:55 IST 27-Dec-2026: ChatGPT PUSH VERIFIED 02b0d615 (14:49), with one point: TW-08 used the place of the excluded AI call. Revision 4 built in /home/user/a15/fixpkg (tools copy: audit/pkg_tools_rev4),
exact diff f3c6d680 from 02b0d615, tree b96ad4f0, TCR 189th, 3 files. Also corrected: ledger 2.2 (L302-305 -> L317-319, L328) and "All were read". Waiting for ChatGPT's review, then Rama's card,
then commit_all_audit.sh (make_report_audit.py must first be adapted: 3 files, new title, no MINOR section). Then the combined issue sheet.
15:07 IST 27-Dec-2026: Revision 4 COMMITTED AND PUSHED: 54021b64af62a7a592d2553f4eed2e2bf6c24f16 = main (TCR 189th), K and F all PASS; report in a15/audit/commit_rev4/. Waiting for PUSH VERIFIED;
the combined issue sheet (step 8) is drafted meanwhile, sent to ChatGPT only after PUSH VERIFIED. Work folder /home/user/a15/study/sheet.
15:10 IST 27-Dec-2026: combined issue sheet drafted (study/sheet: findings.txt, build_sheet.py, check_sheet.py, make_req.py; ChatGPT texts go into chatgpt.json with keys G1..G7, R-1, head) and sent for review with the request; copy a15/issue_sheet/review_v1/.
15:38 IST 27-Dec-2026: 54021b64 PUSH VERIFIED; sheet NOT PASS (3 REQUIRED, 7 MINOR), all applied in Revision 1, sent for the second review (a15/issue_sheet/review_rev1/). After PASS: chatgpt.json key 'head' = 'ChatGPT passed this sheet ...', build, give to Rama, plain message for the answers.
15:47 IST 27-Dec-2026: sheet PASS (second review); FINAL given to Rama (a15/issue_sheet/final/); waiting for Rama's answers, then read back once.
15:52 IST 27-Dec-2026: Rama's answers received (all OPEN; ChatGPT's file reads the groups as T3); read-back posted; NOTHING recorded before Rama's confirmation. Files: a15/issue_sheet/answers/.
15:55 IST 27-Dec-2026: Rama confirmed the read-back (T3 intentional). Now the register package (work folder /home/user/a15/regpkg).
16:01 IST 27-Dec-2026: register package built (exact diff 280dd13e, tree e217ba29), sent for ChatGPT's review: /mnt/project-files/a15/registers/review_v1. Next: ChatGPT PASS -> approval card -> commit.
16:09 IST: ChatGPT PASS of 280dd13e (no points). Approval card shown.
16:10 IST: registers committed after Rama's card: f01d603e4cd774c61085c956132c12b2139bb3ed = main. Post-push report given to Rama. Next: PUSH VERIFIED, then M5 (RECONCILED TOPIC RECORD).
