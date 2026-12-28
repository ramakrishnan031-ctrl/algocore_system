# A19 STUDY evidence: the crash-test tools and scenarios

**Status:** APPROVED — evidence for the A19 STUDY, approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81). Checked by Claude against its sources in a separate pass (the STUDY, section 1.5, with its limits); no independent helper checked it (D-80, D4); passed, with the STUDY, by ChatGPT's step-5 review (28-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A19 opening commit was verified (D-80). Revision 1, 2026-12-28: no change of content. Approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81): status marked APPROVED; content unchanged.
**Purpose:** What the 33 files of `tests/crash_test/` and the 31 scenario files really start, change and compare. IDs: CR; S a statement, U an UNKNOWN; T1 to T31 the tools, C1 to C31 the scenarios.
**Source:** the committed files at `970aabf3`, read in full as text on 27-Dec-2026 (64 files, 8,476 lines). Nothing was run, no command was carried out. File names without a folder are in `tests/crash_test/`.
**Related documents:** `A19_STUDY_2026-12-27.md`; the other evidence files of A19.

"Live database" = `data_store/trading_system.db`; "scratch" = a throwaway copy of it. The scenarios' numbers are written with a hyphen here (in the files without), because the project's validator takes capitals followed directly by digits for an account identifier. Whether and when a tool or a scenario was run is UNKNOWN / NOT ESTABLISHED for every row (CR-U001).

## 1. The scenario runner

- CR-S001 FACT: `scenario_runner.py` (409 lines) reads one YAML file, carries out its `test_steps` in order on the running system, takes a snapshot, runs the invariant checks and writes one result file and a master list. Steps can be shell commands, among them `sudo systemctl restart`, `kill -9` and `sudo date -s` (scenario files; runner L100 to L204).
- CR-S002 FACT: the list `assertions` of a scenario is printed in a dry run only (L247 to L250) and is never read in a real run (L276 to L306). All 31 scenarios together hold 82 such lines.
- CR-S003 FACT: the verdict comes from two things: a step that returned an error of a fixed list gives FAIL; an invariant failure alone gives PASS_WITH_RISK (L297 to L306), which the reporter counts as passed (`crash_test_reporter.py` L236 to L241). INTERPRETATION: PASS means "the commands ran", not "the expected behaviour was seen".
- CR-S004 FACT: the web check never compares the returned code with `expected_status` (L163 to L170); an answer other than success and no answer look the same (`ct_utils.py` L343 to L350). The results of snapshot, network, kill, restart and cleaning steps are not looked at (L104, L175 to L204). An unknown action is not in the list of errors (L207, L297). A manual step without a terminal is reported as completed (L193 to L198).
- CR-S005 FACT: the quick check before the scenario only prints a warning when it fails (L267 to L269). The fields `environment` and `preconditions` of a scenario (paper mode, no positions, market hours) are read by no tool.
- CR-S006 FACT: the restoring steps: of the entries under `post_cleanup` only those that contain `cleanup.py` are carried out (L333 to L340). Of the 29 entries, 22 begin with `run_command:` and are passed over without a message. INTERPRETATION: after CT-093 and CT-105 the service stays stopped, after CT-103 the main configuration file stays renamed and the service cannot start, after CT-118 a copy of the live database stays in its folder, after CT-120 the data folder stays without write permission, after CT-126 and CT-127 the clock stays shifted until something else corrects it, after CT-132 and CT-133 a strategy file stays removed or broken, after CT-114 the filler file stays on the disk, unless a person restores them.
- CR-S007 FACT: a scenario with an earlier PASS is skipped, with the advice "use --force to re-run" (L257 to L263); the switch `--force` is read from the command line (L361) but not handed on, so the advice has no effect. An earlier PASS_WITH_RISK is not skipped.
- CR-S008 FACT: the runner hands the injector no `type` (L112 to L124), and the injector's default is `missing_fields` (`signal_injector.py` L227). So every "malformed" step of CT-006, CT-019, CT-020, CT-021, CT-022 and CT-035 sends the same empty JSON object: wrong types, unknown fields, an oversized message, no body and a wrong content type were never sent through the runner.
- CR-S009 FACT: the runner ends with exit code 0 also after FAIL.
- CR-S015 INTERPRETATION: at the baseline the runner can hardly give a plain PASS. Invariant A fails when the table `capital_snapshot` holds no row (`invariant_checker.py` L27, L28), and since 25-Jul-2026 at the latest nothing writes this table (A03 AUDIT, H-23; `scripts/preflight/checks/engine.py` L80 to L85: "0 rows in production", HISTORICAL). The full check after every scenario includes A, so the best result is then PASS_WITH_RISK, which the reporter counts as passed. The report of 11-Jun-2026 already shows A as FAIL with the note that the table is unused (CR-S034). Where an old row is still there, A passes whatever its values are (CR-T03).

## 2. The guard of the live database

- CR-S010 FACT: since 18-Jul-2026 `ct_utils.py` opens the live database read-only and gives a writable connection only to a scratch file; name, path, symbolic links and side files are checked, and there is no switch to turn this off (L93 to L145, L176 to L209).
- CR-S011 HISTORICAL: before, the tools wrote to the live database; the head of `cleanup.py` tells of 05-Jun and 07-Jun-2026: signals deleted, kill switch cleared, trades cancelled, capital reset (L2 to L17).
- CR-S012 FACT: the guard and the test that watches over it (`test_ct_guard_invariant.py`) look at the Python files only. Four scenarios open the live database for writing in a shell command: CT-100 (deletes the `session` row), CT-116 (holds a write lock for 35 seconds), CT-117 (inserts a marker row), CT-118 (drops a table). INTERPRETATION: the sentence "makes that impossible" (`test_ct_harness_safety.py` L10) holds for the Python files only.
- CR-S013 FACT: the guard covers the database only, not the service, the network rules, the clock or the files.
- CR-S014 INTERPRETATION: since the change the cleaning works on the scratch file while the scenarios act on the running system; it no longer resets what was tested.

## 3. The tools

| ID | File (lines) | Purpose by its text | What it compares or reports | Side effects and limits |
|---|---|---|---|---|
| CR-T01 | `scenario_runner.py` (409) | Runs a scenario | Section 1 | Section 1 |
| CR-T02 | `ct_utils.py` (386) | Shared help functions | — | Creates its report folders on import (L85, L86). |
| CR-T03 | `invariant_checker.py` (429) | Eight invariants A to H on the live database | A sets the available money to total minus used minus reserved and then tests that the four add up (L35, L65): it can fail only when no row is there; the replay of the ledger is printed, not compared (L38 to L63). B fails for four status names only; the list of end states is not used (L101 to L109). C and D always pass (L149, L163). E reads a status TRADED (L187). F, G, H compare real rows. | Reads only. |
| CR-T04 | `state_inspector.py` (245) | Snapshot and difference | Gives no verdict | Counts open trades only as OPEN. |
| CR-T05 | `signal_injector.py` (247) | Sends test signals to the running receiver | Looks at no answer; exit code always 0 | Reads the environment file; the secret stands in the web address and is printed in a dry run (L65 to L71; type and place only). Real scanner names and symbols. |
| CR-T06 | `exactly_once_verifier.py` (206) | "Exactly once" for signals, releases, alerts | Signals: counts equal values of `signal_id` (L35 to L43), which is the primary key (`core/schema.sql` L43), so it cannot fail. Alerts: a table that nothing writes (A03, H-14); every error counts as clean (L130 to L144). | The day filter uses the UTC date of the stored time (L16 to L30). A trade closed in slices has several releases and would be reported (INTERPRETATION). |
| CR-T07 | `idempotency_tester.py` (194) | Runs a scenario several times and compares | Calls the runner with `--force`, which has no effect (CR-S007): after a plain PASS nothing is run again. The number of signals is stored, not compared (L48 to L50, L81 to L113). | — |
| CR-T08 | `network_controller.py` (257) | Blocks or slows the network of the machine | Result codes are not compared by the runner | `unblock_all` is registered for every call, `--status` included (L209), so any second call removes all blocks. If a rule cannot be deleted, the loop does not end (L110 to L124). "All outbound" also blocks the machine's own address (L45 to L53). |
| CR-T09 | `cleanup.py` (287) | Resets the test state | Then runs CR-T03, which reads the live database (L127 to L129) | Works on scratch; `--nuclear` restarts the real service (L213 to L222), while the check for open positions looks at the scratch file (L70 to L76). |
| CR-T10 | `state_machine_validator.py` (276) | "Validate state transitions" | Compares the present status with a list; no change from one status to another is looked at (L132 to L148). The list lacks status names that the system writes, for example QUEUE_FULL, PLACEMENT_FAILED, REJECTED_NO_ATR_DATA and the GATE names (`core/schema.sql` L60 to L70). | A date given with `--since` is accepted, but only "today" has an effect (L122, L244). |
| CR-T11 | `forensic_reconstructor.py` (298) | Rebuilds the history of a signal | "Chain complete" = one log line holds the number (L178, L179) | `--source broker` prints a message and ends with 0 (L228 to L231). |
| CR-T12 | `crash_test_reporter.py` (251) | Day report | "All clear" when no FAIL and no failed invariant is there, whatever was not run (L166, L167); a day counts as completed with any number of results (L173 to L192) | Unreadable result files are passed over (L59, L60). |
| CR-T13 | `resource_monitor.py` (399) | Memory, threads, disk over time | Alerts to a file, no verdict; memory of the whole machine (L96, L170) | Needs `psutil`, which no requirements file names; without it, less is measured. |
| CR-T14 | `ct140_eod_failure.py` (120) | Broker unreachable during the 15:17 square-off | PASS for "no crash" and "positions preserved" (L113 to L118): the second also holds when no square-off was tried | Section 4 |
| CR-T15 | `ct143_afternoon_inject.py` (59) | Signals in the afternoon | None | Acts on import; the secret stands in the web address (type and place only). |
| CR-T16 | `ct143_verify.py` (127) | Checks the result of CR-T15 | "System healthy" is the constant True (L117), also after a failed request (L108, L109); never FAIL (L127) | Day by UTC. |
| CR-T17 | `ct145_rapid_crash.py` (110) | Three `kill -9` in a row | No verdict; its search for duplicates uses the primary key (L98) | No confirmation, no look at open positions. |
| CR-T18 | `ct156_158_forensics.sh` (35) | Three checks in a row | A pipe to `tail` hides the exit code of each check | — |
| CR-T19 | `ct_day2_isolated.py` (274) | Five scenarios on real classes | Four checks are the constant True (L114, L146, L184, L185); the release and reserve threads use the real money manager | Own databases in the folder of the live one. |
| CR-T20 | `ct_day3_isolated.py` (412) | Nine scenarios | For two limits the test calculates the breach and calls the kill switch itself (L108 to L111, L138 to L142) | As above. |
| CR-T21 | `ct_day3_isolated_batch2.py` (343) | Further scenarios | CT-075: the test calls the hard kill itself after a failed invariant (L156 to L166); CT-070: the stand-in raises the error (L113 to L118) | As above. |
| CR-T22 | `revert_temp_configs.sh` (32) | Takes back crash-test values | None | Edits the main configuration with `sed`. HISTORICAL: 500 trades a day, 100 losses in a row and a needed score of 30 had been put into the real configuration (L10 to L20); the return takes effect at the next restart (L31, L32). |
| CR-T23 | `vm_investigate.py` (144), `vm_investigate2.py` (66) | Queries for 08-Jun-2026 | No verdict | Read only. |
| CR-T24 | `test_capital_invariant_violation.py` (98) | CT-047 | Without a row it prints SKIP and ends with 0 (L25 to L28), which is the state of CR-S015. With a row it spoils the scratch copy (L41 to L48) and then asks CR-T03, which reads the live database (L363) and cannot find the fault, so it reports FAIL (L83 to L94) | Not found by pytest. |
| CR-T25 | `test_double_release.py` (100) | CT-048 | Real comparison; exit code 1 on failure | Not found by pytest. |
| CR-T26 | `test_fund_manager_edges.py` (134) | CT-004 | Every outcome but an unexpected error is PASS: an accepted reservation of a negative quantity too (L25 to L47); the double release returns the constant False (L103 to L110) | Not found by pytest. |
| CR-T27 | `test_kill_switch_edges.py` (113) | CT-007 | Any returned value is PASS, also the text "BUG: no error on resume when INACTIVE" (L66 to L73) | Not found by pytest. |
| CR-T28 | `test_position_sizer_edges.py` (113) | CT-005 | PASS for any error but a division by zero and for any quantity of 0 or more (L26 to L42) | Not found by pytest. |
| CR-T29 | `test_ct_guard_invariant.py` (197) | Watches over the guard | 5 pytest tests; Python files only (CR-S012) | — |
| CR-T30 | `test_ct_harness_safety.py` (273) | The guard itself | 16 pytest tests; five are skipped without a live database (L122, L127, L142, L149, L239). `test_live_db_untouched` then compares nothing with nothing (L251 to L273) | On the machine it would read the live database. |
| CR-T31 | `test_ramcoind_oversell_prevented.py` (175) | Replay of the oversold share | 3 pytest tests in two modes: the real reconciler and store with a simulated broker; it calls two inner functions directly | — |

(`__init__.py`, 1 line, holds nothing. The table has 31 rows for 32 files.)

- CR-S020 FACT: pytest finds 24 test functions in the folder, in the files of CR-T29 to T31. The five files of CR-T24 to T28 are named `test_*.py` but hold only a `main()`; pytest imports them and finds no test.

## 4. CT-140, the failing square-off

- CR-S021 FACT: `ct140_eod_failure.py` starts at 15:14 a program that blocks the broker's address with `sudo` for 120 seconds, and waits at most 10 seconds for it (L64 to L70). That program stays in the foreground for the whole 120 seconds (`network_controller.py` L241, `timer.join()`).
- CR-S022 INTERPRETATION: so the start raises a time-out error at about 15:14:10 and the script ends before its own check at 15:17:30; and by plan too, the block would have ended at 15:16, one minute before the square-off at 15:17 that it wants to see fail. Whether the block stays after the time-out is not established: a process ended by force does not run its cleaning function.

## 5. The scenarios

"Shows" is what a PASS of the runner would rest on, by reading; the assertions of the file itself are never evaluated (CR-S002).

| ID | Scenario | Steps (count) | What a PASS shows |
|---|---|---|---|
| CR-C01 | CT-001 State machine validation | validator (3) | A real check: exit code 1 of CR-T10 gives FAIL; limits of CR-T10. |
| CR-C02 | CT-002 Five restarts | 5 restarts, 6 snapshots (11) | The restarts were ordered; the snapshots are not compared. |
| CR-C03 | CT-003 File audit | 2 searches (2) | The files exist, if the first command ends with an error otherwise; the second ends with 0 in both cases. |
| CR-C04 | CT-004 Money manager edge cases | CR-T26 (3) | No unexpected error. |
| CR-C05 | CT-005 Sizer edge cases | CR-T28 (1) | No division by zero, no negative quantity. |
| CR-C06 | CT-006 Seven malformed messages | 7 injections, 1 web check (11) | Seven times the same message (CR-S008); the receiver still answers. |
| CR-C07 | CT-007 Kill switch edge cases | CR-T27 (3) | No unexpected error. |
| CR-C08 | CT-019 Missing fields | 3 injections (6) | The commands ran. |
| CR-C09 | CT-020 Wrong data types | 1 injection (4) | Not sent (CR-S008). |
| CR-C10 | CT-021 Oversized message | 1 injection, 1 web check (5) | Not sent (CR-S008); the receiver answers. |
| CR-C11 | CT-022 Unknown fields | 1 injection (4) | Not sent (CR-S008). |
| CR-C12 | CT-035 Receiver after abuse | 2 injections, 1 request, 1 web check (8) | The receiver answers; the later valid signal is not looked at. |
| CR-C13 | CT-036 100 connections at once | 1 command, 1 web check (5) | The receiver answers afterwards. |
| CR-C14 | CT-047 Forced capital difference | CR-T24 (4) | That the test skipped itself because no row was there (CR-T24). Nothing about a HARD_KILL. |
| CR-C15 | CT-048 Double release | CR-T25 (3) | The second release was refused: a real check. |
| CR-C16 | CT-093 Stop while idle | stop, log lines (4) | The log lines are printed, not compared. |
| CR-C17 | CT-096 `kill -9` while idle | kill, start (6) | The commands ran. |
| CR-C18 | CT-100 First start | deletes the live `session` row (5) | The commands ran. |
| CR-C19 | CT-103 Missing configuration | renames the main configuration (4) | "DEAD" is printed, not compared. |
| CR-C20 | CT-105 Restart limit | 6 `kill -9` (4) | The last search found a line; "DEAD" is printed only. |
| CR-C21 | CT-114 Disk nearly full | fills the disk to 2 GB (5) | The disk was filled; the signal is not looked at. |
| CR-C22 | CT-116 Database lock | holds the write lock 35 s (6) | The commands ran; the lock command runs in the background. |
| CR-C23 | CT-117 Data after `kill -9` | marker row, kill, start (6) | FOUND or MISSING is printed; both end with 0. |
| CR-C24 | CT-118 Missing table | drops `candles` in the live database (5) | Stale: this database has had no such table since table version 28 (`core/schema.sql` L804 to L807), so nothing is dropped (INTERPRETATION). |
| CR-C25 | CT-120 Data folder read-only | `chmod -w` (3) | The commands ran. |
| CR-C26 | CT-126 Clock +60 s | `sudo date -s` (3) | The search ends with 0 with and without a log line. |
| CR-C27 | CT-127 Clock −60 s | as above (3) | As above. |
| CR-C28 | CT-130 Silent failure of a job | 2 queries, 1 manual step (3) | The queries ran; the manual step counts as done without a terminal. |
| CR-C29 | CT-132 Missing strategy file | removes a strategy file (4) | The commands ran. |
| CR-C30 | CT-133 Broken strategy file | appends broken YAML (5) | "DEAD" is printed only. |
| CR-C31 | CT-135 Cleaning blocked by open positions | CR-T09 `--hard` (1) | Works on scratch; "blocked" and "carried out" both end with 0. |

- CR-S030 FACT: the 31 files hold 140 steps: 58 commands, 37 snapshots, 21 waits, 19 injections, 4 web checks, 1 manual step. The runner also knows a database check, network, kill, restart and cleaning steps; no scenario uses them.
- CR-S031 FACT: the reporter's plan has 182 scenario numbers (`DAY_MAP`); 31 have a scenario file, and the isolated scripts (CR-T14 to T21) hold some more.
- CR-S032 INTERPRETATION: of the 31 scenarios, two (CT-001, CT-048) rest on a program that compares a result and reports a failure; CT-004, CT-005 and CT-007 can fail on an unexpected error; the others show at most that the commands ran and, in four, that the receiver still answered.
- CR-S033 INTERPRETATION: nothing in the runner or the tools prevents a scenario from being started while real positions are open.
- CR-S034 HISTORICAL: three reports outside A19's files tell of runs in paper mode on 10-Jun and 11-Jun-2026 (`reports/crash_test/day5_master_report.md`, `handoff_day5.md`, `day6_ct159_final.md`; read as background only). The last ends with "CT-159: PASS" and "System authorized for paper trading" (L120 to L125), while its own table shows invariants A and F as FAIL and 14 reported order repetitions, each explained as expected or false (L45 to L60). For CT-140 the hand-over says that in paper mode the block of the broker does nothing (`handoff_day5.md` L23). For the tests, the limits on losses and trades had been raised, up to 9,999,999, and the needed score lowered from 60 to 30; the report says that all were put back (`day6_ct159_final.md` L90 to L100).
- CR-S035 INTERPRETATION: these reports are statements about runs, not evidence of them. The runs took place before 18-Jul-2026, so with the tools that still wrote to the live database (CR-S011). None of the three reports names a scenario of the days 1, 2 and 4 with its result, except as a retest.
- CR-U001 UNKNOWN / NOT ESTABLISHED: which of the 31 scenario files were run with the runner, and with what result; whether the unrestored states of CR-S006 ever occurred. The runner's result files are not in the baseline.
