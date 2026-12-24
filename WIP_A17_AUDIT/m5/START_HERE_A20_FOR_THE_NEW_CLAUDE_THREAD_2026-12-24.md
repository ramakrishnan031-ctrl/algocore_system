# A20 opening: where it stands (24-Dec-2026, 11:27 IST, prepared in "Discussion - 28")

A20: Pre-flight orchestration and readiness checks. **Nothing is started, drafted or committed for A20.**
A17 is CLOSED: closure commit `98a73c92d71d6ededa187d1f087f1c072b25da5f` = algocore_system main, PUSH VERIFIED by ChatGPT (24-Dec-2026, 11:26 IST).
Order fixed by D-67: A20, A18, A14, A15, A19. Rama's $100 plan ends on 24-Dec-2026: work fast, save often.

**ChatGPT's A20 direction ARRIVED 24-Dec-2026, 11:39 IST:** `chatgpt/CHATGPT_A17_SOURCES_VERIFIED_AND_A20_OPENING_DIRECTION_2026-12-24.txt`
(sha256 735d07af; read Parts 2 and 3 in full first). Compared with the approved index: its 21 files are the 21 of Appendix A, and its order,
prerequisites and boundaries agree with the A20 entry; its handoff lists of A13, A16 and A17 equal those that `inherited.py` gives. It does not
list the other topics' handoffs (see "Inherited"). Part 1 confirms the 7 replaced Sources files (7 of 7 hashes, 25 files).
Not checked yet, for the opening: the 21 paths in the baseline's own tree; the proposed folder name against Document 07.

**A20 still waits for Rama's explicit instruction to start, with the method and the helpers.** A card asks for it in "Discussion - 28" (posted
24-Dec-2026, 11:41 IST: two helpers, three helpers, or not yet). Use the answer that is given there; do not ask it again. ChatGPT: no
fieldwork, topic folder, STUDY or evidence file, or helper before it.

## Steps
1. Read ChatGPT's direction in full, then the A20 entry of the index (section "### A20"), Document 04 and Document 10.
2. Opening checkpoint for ChatGPT: exact file inventory, inherited handoff list, exclusions, STUDY evidence plan, scope ambiguities, helper
   and checking method. Rama authorises the opening and the method on one card. A17's three helpers (D-70, D3) do not pass on: the rule is
   two, unless Rama says otherwise.
3. Opening commit: Decision Register 54th (D-72), Topic Completion Register 173rd; the index only if the direction needs it.
   ChatGPT's PASS on the exact diff, Rama's card, commit, push, fresh-clone check, PUSH VERIFIED. No STUDY work before that.
4. Then STUDY, AUDIT, one combined issue sheet with one register commit, topic package with the approval commit, separate closure commit.
Next free numbers: D-72 (DR 54th), TCR 173rd, OIR A20-01 (96th), AFR 87th.

## Scope in the approved index
- 21 files: `scripts/preflight/` (20) and `scripts/premarket_healthcheck.py` (deprecated predecessor, a historical boundary). Count of 23-Dec at
  970aabf3: 3,648 lines, 168 functions. `scripts/preflight_scanner_check.py` stays A06's.
- Prerequisites A01 to A13, A16 and A17: all CLOSED.
- A16 owns the schedule, registry entries and invocation; A02, A03, A04, A06, A13 and A17 own the modules that the checks touch.

## Inherited (from the approved records and registers at 98a73c92, by `a16/opening/tools/inherited.py REPO A20`)
- 65 entries in the A20 owner rows (D-03 and D-15 of A03 appear twice): A01 5, A02 12, A03 16, A04 10, A05 5, A06 3, A13 2, A16 8, A17 4; none
  in A09's row. The script prints no line for A07, A08, A10, A11 and A12: check these records by hand (lines that
  name A20: 2, 3, 3, 2 and 0).
- 10 Open Issues Register entries by Owner: A01-15, A01-22, A03-10, A03-11, A03-17, A04-11, A04-13, A04-28, A05-23, A06-10. Six more name A20
  elsewhere in the entry: A13-01 to A13-06.
- 11 Audit Findings Register rows name A20 (A02 1, A03 1, A04 2, A05 1, A06 1, A16 1, A17 4).
Count them again at the opening; these numbers are a start, not study evidence.

## Rules that matter most
- D-07 stays in force: names and locations only. Exclude `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` from every search
  and open none of them. Never open or search `docs/web_claude/05_deployment/step2_cleanup_env_files.txt`.
- The legacy clone (`trading-system-prod-snapshot`, 970aabf3) is read-only. Run, import and test nothing in it; no pre-flight check is run.
- A committed check, hook or unit is a declaration. Write "is written to ... when it is run". What ran on the machine is UNKNOWN / NOT
  ESTABLISHED without surviving evidence.
- T1 is agreement to the treatment only: "T1 AGREED — CARRIED FORWARD TO PHASE 2". Never suggest or preselect Rama's issue-sheet answers.

## Lessons and tools
Branch `wip/lessons-a12-to-a20` (aa12cfaa), newest `A17_LESSONS_FOR_A20_AND_LATER_2026-12-24.md`; copy in `/mnt/project-files/a17/lessons/`.
Newest scripts: `/mnt/project-files/a17/opening/tools/`, `a17/m5/` (tools, approval, closure, requests), `a17/registers/tools/`.
Memory notes: `phase1_lessons_a12_a20`, `agent_execution_rules`, `core_topics_a12_a20`, `chatgpt_handover`.
In a new clone set git's author to Rama's name and GitHub noreply address before any commit, wip branches included.
