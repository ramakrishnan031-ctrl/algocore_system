# A15 opening: where it stands (26-Dec-2026, 12:20 IST, prepared in "Discussion - 30")

A15: Reports, logs, monitoring and evidence. **Nothing is started, drafted or committed for A15.**
A14 is CLOSED: closure commit `9a5c4ca3cb1c973f3ec0cf4971b55cd19fe5b7e8` = algocore_system main, PUSH VERIFIED by ChatGPT (26-Dec-2026, 12:07 IST).
ChatGPT's Sources were refreshed after it (7 of 7 checksums confirmed, 12:17 IST).

**RAMA'S INSTRUCTION, 26-Dec-2026, 12:17 IST:** "Open A15 in a new thread", on the card "Open the next topic, A15 (reports, logs and monitoring),
now?" in Discussion - 30. Thread name by the usual pattern: "Discussion - 31 (A15 to A15)". The order is settled (D-74, D1): A15, A18, A19.

**ChatGPT's A15 direction is ASKED FOR, not yet here.** Request: `A15_OPENING_DIRECTION_REQUEST_FOR_CHATGPT_2026-12-26.txt` (this folder), given to Rama in
Discussion - 30 with ChatGPT's handover 13 (`handover/`). Until the direction arrives, do nothing on A15's legacy files. When it arrives, save it
in `chatgpt/` and read it in full first.

## Open point for Rama: how deep to read
A15 has 230 files and 82,867 text lines (A14: 8 files, 2,671 lines). Section 5 (b) of the request holds Claude's suggestion: the 89 programs in full,
the pages for what they show and set off, the style sheet, images, third-party libraries and empty markers in the inventory only, the 23 documents
as historical sources, the 49 dashboard tests listed and left to A19 as tests; six parts, each saved when finished. ChatGPT gives its view; then
Rama decides, and D-76 records it. Rama, 23-Dec-2026: "For me alerts & reports (A14 & A15) not a core system importance, why? without these two
still system runs." Rama's plan is the $20 plan.

## Standing rules of Rama's (do not ask again)
- No helpers, for any topic (24-Dec-2026, 16:50 IST). Opus 5.6 at max effort only for study and audit fieldwork in the legacy repository; xhigh for
  everything else (repeated 25-Dec-2026, 13:57 IST: also for reports, packages and ChatGPT's answers).
- Save findings to a temporary GitHub branch and the project folder after every small part. Keep the restart alarm for the end of the 5-hour window
  set; if it rings and nothing is open, ignore it quietly.
- Rama prefers to answer the questions about the old system for all topics together in Phase 2: list them, expect OPEN, never infer an answer.
- Each commit has its own explicit approval by Rama, on a card that is shown only after ChatGPT's PASS of the exact diff.
- Files as attached cards, no zip, at most 6 in a message and 96 in a thread. End each handoff with the files for ChatGPT and any change of its Sources.

## Steps
1. Read ChatGPT's direction in full, then the A15 entry of the index (section "### A15" and Appendix A), Document 04 and Document 10.
2. Opening checkpoint for ChatGPT: exact file inventory, complete inherited list, boundaries, exclusions, depth of reading, evidence plan.
3. Opening commit (2 files): Decision Register 58th (D-76), Topic Completion Register 185th (A15 opened; "Topics not yet opened" becomes A18 and A19).
   ChatGPT's PASS on the exact diff, then Rama's card, commit, push, fresh-clone check, PUSH VERIFIED. No STUDY work before that.
4. Then STUDY, AUDIT, one combined issue sheet with one register commit, topic package with the approval commit, separate closure commit.
Next free numbers: D-76 (DR 58th), TCR 185th, OIR A15-01 (100th), AFR 91st.

## Inventory at 970aabf3 (names and line counts only; paths in `tools/a15_paths_from_index.txt`)
Programs and declarations 89 files, 35,295 lines: core and unit 6 / 1,710; scripts 17 / 6,388; reports 5 / 5,144; ops 14 / 1,335; dashboard backend 46 / 20,692;
the dashboard's service file 1 / 26.
Pages 33 .html / 17,276 and 3 .js / 217; style sheet 1 / 6,813; dashboard tests 49 / 20,153; documents 19 / 2,803 and 4 / 293; 2 images, one
.gitignore, 29 empty markers. Largest programs: `ops_dashboard/backend/readers/db_reader.py` 4,205, `reports/daily_trade_review.py` 2,924,
`reports/daily_report.py` 1,946, `scripts/system_manager.py` 1,355.

## Inherited, first counts (count them again; they are a start, not study evidence)
- 269 entries in the A15 owner rows (A01 16, A02 23, A03 58, A04 11, A05 22, A06 14, A07 28, A08 14, A09 18, A10 6, A12 3, A13 8, A14 15, A16 17,
  A17 11, A20 5), made with `tools/rows_a15.py CLONE`; A12's row also names A01, which is no item. A14's row also names AUDIT 11.1 and 11.4.
- 7 handoff rows in A11's AUDIT ("#### Owner topic A15", its lines 12148 to 12158).
- 31 Open Issues Register entries by Owner (listed in the request); 7 more name A15 elsewhere: A03-33, A07-12, A09-42, A10-24, A11-76, A16-11, A16-15.
- 60 Audit Findings Register rows name A15. `tools/owntext.py CLONE A15` lists the AUDIT records by Owner text (a second count that overlaps).
- Give ChatGPT the complete list in parts of at most 11,500 characters: the A14 opening was returned once because its view ended part-way.

## Rules that matter most
- D-07 stays in force: names and locations only. Exclude `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` from every search and open none of
  them. Never open or search `docs/web_claude/05_deployment/step2_cleanup_env_files.txt`. Real addresses, chat ids, labels, names and IP addresses
  stand in ordinary legacy files too: read them through a masking reader and write placeholders.
- The legacy clone (`trading-system-prod-snapshot`, 970aabf3) is read-only. Run, import and test nothing in it; contact no endpoint and no AI service.
- A committed unit, hook, schedule or report is a declaration. Write "is written to ... when it is run".
- T1 is agreement to the treatment only: "T1 AGREED — CARRIED FORWARD TO PHASE 2". Never suggest or preselect Rama's issue-sheet answers.
- An ISSUE needs a source that asks for the missing thing. Conflicts between sources without a question: D-73 decided this for A20 and D-75 (R-1) for A14
  only. Ask Rama again for A15.
- Items of closed topics that prove inexact: show them first; a change in a closed record is a commit of its own, with its own review and card.

## Lessons and tools
Branch `wip/lessons-a12-to-a20` (63d4b2f9), newest `A14_LESSONS_FOR_A15_AND_LATER_2026-12-26.md`; copy in `/mnt/project-files/a14/lessons/`.
Newest scripts: `/mnt/project-files/a14/opening/tools/` (read its README first), and branch `wip/a14-audit`, folder WIP_A14_AUDIT/m5 (package, approval,
closure, requests). D-72's opening commit (`d003bb94`) is the pattern for a two-file opening.
Memory notes: `a14_progress`, `core_topics_a12_a20`, `phase1_lessons_a12_a20`, `agent_execution_rules`, `chatgpt_handover`.
In a new clone set git's author to Rama's name and GitHub noreply address before any commit, wip branches included.
At the end of Phase 1 ask Rama about the over-broad sentence in the Audit Findings Register sections of A12, A13, A16 and A17 (note a20_progress).
