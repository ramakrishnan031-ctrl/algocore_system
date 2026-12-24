# A20 evidence: declared times, readers of the results, the unused tables, the predecessor and dated legacy texts

**Status:** APPROVED — evidence for the A20 STUDY, approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-72, D3); passed, with the STUDY's Revision 1, by ChatGPT's step-5 review (24-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A20 opening commit was verified (D-72). Revision 1, 2026-12-24, after ChatGPT's first review of the STUDY: PD-S006 (the result that the briefing can show), PD-S007 and PD-P01 (the phase that writes last, not the phase that finishes last). Approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73): status marked APPROVED; content unchanged.
**Purpose and scope:** What the repository declares about the times of the phases, who reads the results, the three database tables without a writer, the deprecated predecessor, and dated legacy texts that speak about real runs (questions 5, 9, 10 and 12 of the A20 opening direction). Nothing is judged here.
**Source:** trading-system-prod-snapshot, `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21), read on 24-Dec-2026 as text only, with its git history; nothing was run, imported or contacted.
**Related documents:** the A20 STUDY (`A20_STUDY_2026-12-24.md`); `A20_FRAMEWORK_PHASES_AND_RESULTS_2026-12-24.md` (conventions and short names, section 0); the other A20 evidence files; the Decision Register, D-07, D-21 and D-72.

## 0. Conventions

- Short names and labels as in the framework file, section 0. Account labels, addresses and machine paths of the legacy texts are not copied. A legacy text is HISTORICAL: it says what its writer reported on its date, not what was the case at the baseline.

## 1. Declared times (question 9)

- PD-S001 FACT, declarations: REG L230-277 and CRON L57-64 name three jobs, Monday to Friday: Phase A at 08:30, Phase B at 09:14, Phase C at 09:15 with `--watch-sec 285`. The two files agree in time and command.

| Phase | Declared time | Arguments | Log | Marker file | In REG |
|---|---|---|---|---|---|
| A | 08:30 | `--phase A` | `logs/preflight.log` | `preflight_phase_a.done` | critical false, market day only, monitored by marker |
| B | 09:14 | `--phase B` | the same | `preflight_phase_b.done` | the same |
| C | 09:15 | `--phase C --watch-sec 285` | the same | `preflight_phase_c.done` | the same |

- PD-S002 FACT: each declared line goes to the project folder, loads `.env` into the environment, starts the project's own Python and afterwards writes the exit code and the time into the marker file (CRON L58, L61, L64). The folder and the environment that A20's relative paths and credential tests need come from this line.
- PD-S003 FACT: the second route is HOOK, called at the start of the trading program (PF-S047). No other starter was found in the repository: a search for the module name gives only REG, CRON, HOOK, texts and tests.
- PD-S004 FACT: "market day only" in REG is a field for the monitors; the declared line itself runs on every weekday, and ORC's own calendar test ends the run on a holiday with code 0 (PF-S005). The marker of a holiday is therefore the same as that of a full run.
- PD-S005 FACT: neighbouring declared times: the removal of the token file 05:00 daily, the token program 08:15, a monitor 08:20, the ban list 08:35, a brief 08:55, the instrument file 09:00, the briefing 09:20 daily (CRON L43, L45-46, L51-55, L66-73; REG L169-182, L198-212, L306-319). Phase A runs before the instrument refresh (RC-S015).
- PD-S006 FACT: Phase C starts at 09:15 and watches for 285 seconds, to 09:19:45 at the earliest; then the last sample, the result file and the message follow. The briefing is declared for 09:20. No code makes the briefing wait: `get_preflight_complete_signal` compares the clock only, its text calls itself a "STUB", and its answer is not used (OFF L68-72, L925). Nothing makes sure either that Phase B has written by then. So the banner shows the result that was last successfully written when the briefing reads the file; depending on when each phase completes and writes, that can be Phase A's, Phase B's or Phase C's (A16 CW-05 records it as the phase that wrote last). Which one it was on any day is UNKNOWN / NOT ESTABLISHED (PD-U01).
- PD-S007 FACT: Phase B at 09:14 and Phase C at 09:15 are separate processes. When Phase B lasts longer than a minute, both are alive. Each writes its own update when it reaches the write operation. The overall fields then show the phase whose write is the last; that need not be the phase whose checks or whose process finish last (PF-S034, PF-S037).
- PD-S008 UNKNOWN / NOT ESTABLISHED: a declared line, a marker name or the call in MAIN proves no run. Whether these lines were in the machine's table at the baseline is UNKNOWN (A16's records hold what is known of the installed table).

## 2. Readers of the result file, the markers and the log (question 5)

- PD-S010 FACT: the result file has three readers in the code: ORC itself (PF-S033), HOOK (PF-S048) and OFF. No screen of the dashboard and no start test of the trading program reads it (search for the file name and for the module `sentinel`).
- PD-S011 FACT: the briefing takes the overall status, the three counts and the run identifier; when the file is missing or of another day it reads NOT_RUN and the briefing becomes CRITICAL (OFF L488-501, L726-733). It does not read the three phase entries, the failure lists or the time. The banner shows READY, "READY · warnings", CRITICAL or "NOT RUN — investigate" with the counts (CRR L555-583).
- PD-S012 FACT: the briefing's own severity does not rise when the file says `CRITICAL_FAILURE`; only NOT_RUN raises it (OFF L732-733; `_compute_severity`, L429-434, knows jobs and the security file only). The banner is red in that case.
- PD-S013 FACT: the markers are read by OFF (`_read_marker`, L359-372) and by the drift check. Code 0 of today is "completed"; another code is "failed" and makes the report CRITICAL; a missing marker is "no signal" and never raises anything (OFF L418-434). With PF-S006, a phase with critical results is "completed"; a phase that broke off is "failed". A phase that is still running at 09:20 has no marker of today.
- PD-S014 FACT: `logs/preflight.log` and the audit lines `logs/preflight_autofix_<day>.jsonl` have no reader in the code (search for both names; the second is recorded in A03 G-17). The log holds all phases of all days in one file; its lines carry the date in the heading of each report (RPT L129-132).
- PD-S015 FACT: nothing in the start of the trading program waits for or reads a pre-flight result. The texts say so: PKG L10-12, BRK L354-358, PFY L36-37.

## 3. The three tables without a writer (question 5)

- PD-S016 FACT: SCH L1144-1194 creates `preflight_runs`, `preflight_check_results` and `preflight_autofix_log` (schema version 33; commit `165c845`, 21-Jun-2026). No code at the baseline writes them. A search through the whole history for an insert into each of the three tables finds test data of the dashboard only. This is recorded in A03 H-15.
- PD-S017 FACT: the dashboard reads them as its source of readiness: DBR L1221-1280, L1432-1440, L3413-3426, L3444; SYH L451-475. The text at DBR L1224-1226 says: "THIS IS THE AUTHORITATIVE READINESS SOURCE" and "written by the orchestrator". With empty tables this verdict of the morning is unknown: "no preflight run has been recorded for today" (SYH L465-474). By its own text the headline of the screen comes from another function, which takes this verdict as one of two gates (SYH L454-458). The dashboard is A15's.
- PD-S018 FACT: so two records of the same thing were planned, and only the file was built: ORC writes the file, the dashboard reads the tables, and no program reads both.

## 4. The predecessor (question 10)

- PD-S020 FACT: PMH (252 lines) has five tests: eight configuration files present, three environment names set, database there and its version equal to the code's, 2 GB free disk, clock difference below 30 seconds (PMH L46-139). It ended with code 0 when all was well and 1 when not (L183-248), wrote a heartbeat only on success (L213-218) and sent one Telegram message itself (L235-246).
- PD-S021 FACT: its database test opens the `StateStore` of the trading program (PMH L89-94), which writes when it is opened (A03 D-05). At the baseline such an opening refuses an older database, because the script does not ask for the right to migrate (`core/state_store.py` L172-186, L420-427); that rule came with commit `ed1c4b9b` of 14-Jul-2026; until then opening an older database migrated it (`core/state_store.py` at commit `d1355e8d`, L327-329). The check that replaced the test reads the version directly (DBC L4-8).
- PD-S022 FACT, header: "DEPRECATED 2026-06-21 … subsumed by scripts/preflight (Phase A) … Kept (NOT cron'd) as a 2-day rollback safety net; delete after the Monday 22-Jun + Tuesday 23-Jun live proof" (PMH L3-9). The file is still there at the baseline of September 2026.
- PD-S023 FACT, evidence for the replacement in the repository: commit `d1355e8d` (21-Jun-2026) takes the job out of REG and CRON and puts the three phases in; no declaration of it is left at the baseline (search in REG and CRON); the five tests have a counterpart in Phase A (rows 24, 25, 12, 3 and 4 of the RC file). That the machine's table was changed too is a report of its day (HISTORICAL, PD-S030). No file, import or program at the baseline starts PMH; one test imports it for comparison (`tests/unit/test_preflight_parity.py` L20).
- PD-S024 FACT, differences that remain: an older database is a failure in PMH at the baseline (PD-S021) and a warning in Phase A; a failure had exit code 1 and now has 0; a clean run left a heartbeat and now a marker; PMH measured the disk of the current folder, Phase A the disk of the project folder.
- PD-S025 HISTORICAL: a legacy audit of 05-Jul-2026 calls the deletion "12 days overdue" (`docs/audit/audit_05jul2026.md` L104).

## 5. Dated legacy texts about pre-flight (HISTORICAL)

- PD-S030 HISTORICAL, build and start: `docs/SYSTEM_MAP.md` L1561-1580 (21-Jun-2026): built and activated, 55 checks in ten groups, exit code 0 always, the table on the machine installed again, Monday 22-Jun-2026 "the live proof". `docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md`: a dry run on the machine on Sunday 21-Jun-2026 with 44 checks: 33 passed, 3 critical, 2 warnings, 6 skipped; it names an instrument file seven weeks old as "the pre-flight's first real catch" and `ntplib` as not installed. The count today is 64 (RC file, section 0): seven configuration groups, the size setting and the deployment check came later.
- PD-S031 HISTORICAL, wrong alarms named by the legacy texts themselves: (1) the caps check expected 4 and 6 while the settings were 5 and 10 (`docs/SYSTEM_MAP.md` L1412-1413, 24-Jun-2026; commit `99196529`); (2) the receiver answered 401 from 17-Jul-2026 on, and Phase C reported "CRITICAL_FAILURE, readiness 33 %" on 20-Jul-2026 while the receiver worked (`docs/audit/monday_post_session_results_20jul2026.md` L265-303; commit `aff52569` of 21-Jul-2026); (3) the balance check read an empty table and warned on every run until 25-Jul-2026 (commit `a70793be`).
- PD-S032 HISTORICAL, missed cases named by them: Phase B's service check answers PASS when an old process still runs and no new start took place (`docs/audit/THURSDAY_CONTINGENCY_06-Aug-2026.md` L26-50; `docs/MASTER_PENDING_01-Aug-2026.md` L836-850); an "activating" state was already accepted then (commit `4fd3d3e3`).
- PD-S033 HISTORICAL: on 10-Aug-2026 the deployment check printed 432.3 % and answered PASS, while the start was stopped by the capital rule on the same morning (`docs/audit/fix2_preflight_capital_checks_10aug2026.md`; commit `b04c3765`); the same note gives the amounts used in RC-S033, and commit `e45f6b2e` gives Rama's floor of 2,000 rupees in quotation marks.
- PD-S034 HISTORICAL, signs of runs: thirteen days of PASS for the receiver between 30-Jun and 16-Jul-2026, read from `logs/preflight.log` (20-Jul-2026 note, as above); all three markers present on 15-Jul-2026 (`docs/audit/system_health_audit_15jul2026.md` L42); the subject "READY (1 warnings)" of a Phase C message of 24-Jul-2026, and eight pre-flight messages among 85 delivered ones (`docs/audit/alert_stream_fixes_26jul2026.md` L225-249); the log file present on 26-Aug-2026 (`docs/audit/BOOT_PROOF_75e637c_26-Aug-2026.md` L78).
- PD-S035 HISTORICAL, operator's guide: `docs/CONFIG_GUIDE.md` L553-554 says that the seven Config Sanity rows are seen in "the 09:20 pre-flight email + Telegram"; `docs/SYSTEM_MAP.md` says "email on CRITICAL/phase-C". By the code the rows belong to Phase A and are not in the message of Phase C (PF-S041).

## 6. History of the files

- PD-S040 FACT: the package began with commit `3cb17fe2` of 21-Jun-2026; eighteen commits touch it up to the baseline, and seven touch PMH from 02-Jun-2026 (`f1dc5560`) to `d1355e8d` (git log over the files; `d1355e8d` counts in both). The last change of the package is `28469888` of 09-Sep-2026 (BAS, ORC, RPT, SNT: the account label is read from the accounts file). It lies after the last deployment that the repository records (`686df1c8`, 02-Sep-2026; A17's records), so whether it was on the machine is UNKNOWN.
- PD-S041 FACT: eight of the 20 files of the package have their last change on 21-Jun-2026, the first day (FI file, section 1).

## 7. Unknown

- PD-U01 UNKNOWN / NOT ESTABLISHED: the runs, their results and their messages on every day for which no legacy text speaks, and the state of the machine's table at the baseline.
- PD-U02 UNKNOWN / NOT ESTABLISHED: whether anyone acted on a pre-flight message, and what the dashboard showed.

## 8. Points for the AUDIT

- PD-P01: the briefing takes the overall fields, which are those of the phase that wrote last, and does not become critical for `CRITICAL_FAILURE` (PD-S011, PD-S012), with PF-P02.
- PD-P02: a phase with critical results and a holiday look the same in the marker (PD-S004, PD-S013), against the stated purpose of the exit code (PF-S006).
- PD-P03: the dashboard's readiness has no source (PD-S017, PD-S018); with A03 H-15.
- PD-P04: the predecessor's stated deletion date (PD-S022, PD-S025).
- PD-P05: the guide's words on where the rows are seen (PD-S035).
