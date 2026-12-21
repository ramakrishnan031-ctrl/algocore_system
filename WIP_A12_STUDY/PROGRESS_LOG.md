# WIP A12 STUDY: progress log (temporary branch; never merged into main)

Branch wip/a12-fieldwork holds A12 working files under Rama's rules of 21-Dec-2026 20:05 IST
(checkpoint to GitHub WIP; a helper's task is complete only when its output is verified on the remote).
Nothing here is a project record; main holds the records.

## Checkpoint 1 (21-Dec-2026, about 21:05 IST)
- draft_v1/: STUDY v1 and 5 evidence files, frozen (SHA-256 first 8: STUDY 9dedfda4; EM df903c5f; RC 545839c7;
  SN ff4e3650; INV b79233c3; HO 4f4491ab). Validator 95 PASS, identifier scan 0, check_refs 0 undefined on v1.
- checker/input/: checker brief (f3a3259e), two-helper addendum (279a2fc9), SHA list (2f108c4a), direction copy.
- checker/output/: helper A findings (70: 41 REQUIRED, 29 MINOR; EM, RC, STUDY 2-6, leads 1-5) and helper B
  findings (45: 24 REQUIRED, 21 MINOR; SN, INV, HO, STUDY 1 and 7-16, counts C1 and C3-C5 re-derived equal,
  leads 6-7), with their count scripts. Both helpers finished before this branch existed, so this push is their
  WIP record (rule 4).
- chatgpt/: ChatGPT preliminary review (7 REQUIRED flags), Claude's two responses, ChatGPT's two reviews
  (all 7 flags resolved; minor None-case wording).
- tools/: count and build scripts (C1, C3, C4, C5, HO tables, check_refs).
- prep/: preparation notes N1-N11, function map, HO table drafts.

## Next
- Resolve all 115 findings and the 7 agreed flag texts into STUDY v2 (re-verify each against the code at 970aabf).
- Checkpoint v2 sections here as they are done; then ChatGPT step-5 review; then the STUDY commit to main.

## Checkpoint 2 (21-Dec-2026, v2 in progress)
- draft_v2/evidence/: EM file revised (helper A findings re-verified and applied; EM-S075 to EM-S077 added).

## Checkpoint 3 (21-Dec-2026, about 21:17 IST)
- draft_v2/evidence/: RC, SN, INV and HO files revised (each finding re-verified against the code or the records
  before it was applied). RC adds RC-S072 to RC-S074; SN adds SN-S085 (paper-mode crash-test reports, HISTORICAL).
- HO: 20 MATCH rows now carry their AUDIT classification; row 68 (A04 CL-29) C -> A (B-029); row 38 of section 6
  C -> R (B-033); recount script tools/v2/recount_ho.py gives section 5 R 70 A 80 C 6, section 6 R 18 A 33 C 2
  (v1 recount gives the original R 70 A 79 C 7 and R 17 A 33 C 3, so the script agrees with the generator).
- Next: STUDY v2 edits (A-042 to A-070, B-036 to B-045, flags), global 8-character commit IDs, checks.

## Checkpoint 4 (21-Dec-2026, about 21:28 IST): v2 complete, ready for ChatGPT's step-5 review
- draft_v2/: STUDY v2 (cf19df63) and five evidence files (EM 4dd39fbf, RC 6cda6d7f, SN 016cb521, INV eeb78637,
  HO 6d9d0718). All 115 findings and the 7 ChatGPT flags applied (re-verified); 7 new statements; section 14 copies
  the 25 UNKNOWN items verbatim; 8-character commit IDs.
- Checks: validator 95 PASS (v2 in the algocore_system topic folder, untracked); identifier scan 0; check_refs
  352 defined, 0 undefined, 0 duplicates.
- v2_package/: resolution file (1db76134) and SHA list (3a25c14b).
- Next: Rama shares the package with ChatGPT (step 5) -> Rama's approval -> STUDY commit (TCR 150th).

## Checkpoint 5 (21-Dec-2026, 22:10 IST): STUDY DRAFT commit package (dry run)
- ChatGPT step-5 review of v2: PASS (chatgpt/CHATGPT_STEP5_REVIEW_A12_STUDY_V2_2026-12-21.txt, 783bbc4f); points A-D.
- Rama's card "Approve committing A12 STUDY v2 as DRAFT, and correct D-61's count to 19?" posted 21:57 IST; answer pending.
- Commit-ready six files: Status lines, revision notes, STUDY 1.4 and 15 updated for step 5 and D-62 (records only).
- D-62 draft (commit_tools/d62_entry.md; [TIME] = Rama's card answer), TCR 150th (commit_tools/edits_tcr.py).
- commit_package/: exact diff from 0d819dce (8 files, 1,469 lines), register diff, v2-to-commit delta, message,
  request, SHA list, built/; built with TIME-PENDING (dry run; rebuilt with the real time after Rama's answer).
- Checks on the exact tree: validator 95 PASS; scan 0 and 0; check_refs 352/0. Commit and post-push scripts
  rehearsed on a local throwaway copy: K0-K9 and F0-F6 PASS.
- Next: Rama's answer -> rebuild with the time -> ChatGPT exact-diff review -> commit -> post-push report.

## Checkpoint 6 (21-Dec-2026, 22:31 IST): final STUDY commit package for ChatGPT's exact-diff review
- Rama 22:29 IST: "Option A — Approve, record 19." (card option 0; commit with no further card after ChatGPT's PASS).
- D-62 approval clause filled (22:29); package rebuilt: exact diff 484eb279 (1,469 lines), tree 36c3c8a7, request
  733ecca0, SHA list 09dcf8ed; validator 95 PASS, scans 0/0, check_refs 352/0, placeholders 0.
- Next: ChatGPT exact-diff review -> commit_and_push_study.sh -> post_push_verify_study.sh -> post-push report.

## Checkpoint 7 (21-Dec-2026, 22:42 IST): STUDY committed to main
- ChatGPT exact-diff PASS received 22:36 IST (chatgpt/CHATGPT_REVIEW_A12_STUDY_COMMIT_EXACT_DIFF_PASS_2026-12-21.txt).
- Committed b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a (22:37:19 IST; tree 36c3c8a7; parent 0d819dce); pushed first
  attempt; K0-K9 and F0-F6 PASS; validator 95 PASS on staged state and fresh clone; scans 0, 0.
- Post-push report commit_run/report/A12_STUDY_COMMIT_POST_PUSH_REPORT_2026-12-21.txt (f8aa40e8) sent to Rama.
- Next: ChatGPT PUSH VERIFIED -> A12 AUDIT (M3).
