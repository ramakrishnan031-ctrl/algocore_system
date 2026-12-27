# N2 crash-test tools (27-Dec-2026)
## scenario_runner.py (409) tool 5
- runs steps from YAML; shell commands incl. kill, pkill main.py, `sudo systemctl restart trading-system` (L71-80, L183-191); snapshot + full invariants after; writes results json + master_tracker.
- "assertions" of a scenario only PRINTED in dry run (L247-250); never read in a real run (L276-306). Verdict = step errors + invariants (L297-306).
- assert_db compares only number of rows (L158-161); other expected keys unread; no "count" -> compares with itself.
- assert_http: expected_status only used to fail when no response at all; the status is never compared (L168-170); http_get gives body or None (ct_utils L343-350), so 4xx = None.
- rc ignored: snapshot, network_block/unblock, kill_process, restart_service, cleanup -> "OK" (L104, L175-204). UNKNOWN_ACTION is not in the error list (L207, L297) -> can PASS.
- quick invariants fail before the test = printed WARNING only (L267-269).
- manual_step without a terminal = "Manual step completed" (L193-198).
- "--force: Re-run even if already passed" parsed L361, message L261 "use --force to re-run", never passed on; skip L257-263 unconditional => KNOWN DEFECT candidate.
- exit code always 0 (main returns None) also on FAIL.
## ct_utils.py (386)
- live DB read-only by default; writable = scratch only, guard on path/symlink/sidecar/samefile, no override (L93-145, L176-209). HISTORICAL text 18-Jul-2026: earlier DB_PATH meant the live DB handed to writable openers (L64-72).
- import makes report dirs (L85-86). send_telegram reads top-level `telegram.bot_token` in system_config (L316-336): check config; http helpers.
- guard covers SQLite only, not the service, kill, network rules.
## invariant_checker.py (429) tool 1; reads the LIVE db read-only
- A: available := floor+pnl-used-reserved (L35), then tests used+reserved+available-total<1 (L65) = identity: cannot fail unless no row. Ledger replay computed (L38-63), only printed, never compared. => cannot detect any capital difference.
- B: "all signals have terminal status": `terminal` set (L101-108) never used; only 4 names counted as stuck (L109).
- C, D: always PASS ("broker parity requires running system") L149, L163.
- E: first query result unused (L173-176); looks for status TRADED (L187).
- F: chain signal/screener/RESERVE/ENTRY/SL/COMMIT for OPEN, CLOSED only.
- G: orphans; IN_PROCESS status (L294-298). H: CRASH start needs RECOVERY event (L327-336).
- exceptions -> FAIL (good). 
## state_inspector.py (245) tool 3: snapshot/diff, no verdict; counts OPEN trades only.
## signal_injector.py (247) tool 2: loads .env (L14-15), posts to http://localhost:5000/webhook with the secret in the URL (L23-30); real scanners/symbols; dry run prints the full URL incl. the secret (L65-71) [type: webhook secret; stdout]. No check of any answer; exit 0 always -> runner's rc test (runner L126) can fire only on a crash.
## exactly_once_verifier.py (206) tool 9
- signal intake: COUNT per signal_id >1 (L35-43): signal_id is the primary key -> cannot fail (check schema). Fingerprint duplicates not looked at.
- time filter: date(ts) of offset text = UTC date; window compares UTC time with typed IST (L16-30).
- telegram_alerts: no writer (A03 H-14); any exception -> clean (L130-144).
- release per reservation >1: partial closes (RELEASE_USED per slice) would count as violation (INTERPRETATION).
## idempotency_tester.py (194) tool 8
- calls scenario_runner --force (L128) N times; since --force does nothing and a PASS is skipped, runs after the first PASS do not run; result "IDEMPOTENT" = compares states of nothing. rc of runner always 0. signal_counts captured, not compared (docstring says relevant state) L48-50, L81-113.
## network_controller.py (257) tool 4: iptables rules with a comment tag; blocks are thread-timed, atexit unblock_all.
- `atexit.register(unblock_all)` L209 is registered for EVERY call incl. --status: a status or unblock call from another process removes all blocks (own reading L206-217, L106-125).
- unblock_all lists `-L OUTPUT -n --line-numbers -v` and loops until none; if a delete fails the loop never ends (rc not looked at) L110-124.
- block_all_outbound keeps ssh only, so also blocks loopback (OUTPUT DROP without -o lo exception) L45-53: localhost webhook/health blocked too.
- apply_preset fails half way -> earlier rules left until exit. exit code 0 also when apply fails (L234-251). Runner ignores rc.
- --target of latency is only logged; tc delays the whole eth0 (L141-151).
- exits 0 "SKIPPED" when not Linux (L197-206).
## cleanup.py (287) tool 7: scratch only since 18-Jul-2026; header L2-17 HISTORICAL: live writes on 05-Jun and 07-Jun 2026 (delete signals, clear kill switch, cancel trades, reset capital).
- writes scratch, then runs invariant_checker, which reads the LIVE db (L127-129, L193): message combines two databases. do_status --live.
- nuclear restarts the real service `sudo systemctl restart trading-system` (L213-222) although "scratch only"; no open-position check of the LIVE db: _check_open_positions reads scratch (L142, L70-76). => serious item.
- do_hard reads config/accounts.csv first row capital (L171-189).
- kill switch set to literal 'INACTIVE' (L88-92): check against the schema CHECK.
- --hard says "requires --force" but only if open positions.
- orphans: julianday('now') UTC vs ts with offset (julianday handles offset) ok if offset text.
- scenario_runner calls cleanup for scenarios: resets scratch, the system under test is live -> no reset of the tested system.
## state_machine_validator.py (276) tool 10: "Validate state transitions" but only the CURRENT status is looked up (L132-148); no from->to pair is ever checked; transitions sets never read as values.
- signal statuses written by the system but not in its list: RESERVED, PASSED, QUEUE_FULL, PLACEMENT_FAILED, PROCESSED_NO_PLACER, INVALID_PRICE, TIMEOUT, GATE_*, RETEST_*, DROPPED_* others -> "Unknown status" violation (schema L60-70).
- --since YYYY-MM-DD accepted by help (L244) but only 'today' is used (L122) -> all rows, silently.
- PROCESSED without trade_id = violation (L190-199).
## forensic_reconstructor.py (298) tool 11: chain from DB; log "chain_complete" = one log line contains the id (L178-179); log glob trading_system*.log* L154; --source broker prints message and exit 0 (L228-231); compare looks at the two flags only (L184-208).
## crash_test_reporter.py (251) tool 6: classes PASS_WITH_RISK, KNOWN_LIMITATION, DESIGN_GAP.. are not produced by the runner (hand edits); "All clear — proceed to next day" when no FAIL (L166-167), CANNOT_TEST etc. do not stop it; DAY_MAP by number, day completed=True for any result count (L173-192); --day required also with --scenario; unreadable result files skipped silently (L59-60).
(The masking reader prints scenario ids CTnnn in some files as [ACCOUNT-ID?]; they are scenario ids, not accounts.)
## ct140_eod_failure.py (120): one-off for a running system; blocks broker REST with sudo at 15:14, up to 120 s real iptables (L64-70) - block ends 15:16:00, BEFORE the 15:17 squareoff it wants to see fail (15:14:00 + 120 s; docstring L1 "watch squareoff fail at 15:17"; checks at 15:17:30 L76). Also network_controller runs `timer.join()` for the whole 120 s in the foreground and subprocess timeout=10 (L68) -> TimeoutExpired raised at 15:14:10, script ends before the check; whether the sudo child goes on: child is killed by subprocess.run on timeout (kill to sudo) => UNKNOWN whether block removed (SIGKILL: atexit does not run). SERIOUS. "ASSERTIONS": positions preserved = open_after >= open_before-1 counts, so PASS when the squareoff did NOT happen. dated log name system_2026-06-10 (L104).
- network_controller needs root; runs `sudo python`.
## ct143_afternoon_inject.py (59): posts scanner CT143_afternoon with 2 real symbols, secret in URL; no check. Runs at import (no main guard).
## ct143_verify.py (127): DATE('now') is UTC, triggered_at IST: before 05:30 IST differs; "System healthy": True hard-coded "checked above" (L117) even when the health call failed (L108-109); verdict PASS or PASS_WITH_RISK, never FAIL (L127); no-events only printed.
## ct145_rapid_crash.py (110): kill -9 main.py by pgrep -f, restart service x3, no flag, no open position check; duplicates by primary key (L98) cannot fail; column `timestamp` in system_events (L107): check schema (vm_investigate2 uses ts); no verdict.
## ct156_158_forensics.sh (35): `set -e` but no pipefail: `| tail` hides exit 1 of every verifier; calls exactly_once_verifier with --date.
## ct_day2_isolated.py (274): 5 scenarios on real classes with scratch dbs in data_store/. ("No crash", True) constants L114, L146, L184-185; ct040 only shows screener blocks; ct051 release+reserve threads: real FundManager.
## ct_day3_isolated.py (412): 9 scenarios on real KillSwitch/FundManager/RiskEngine. ct067/ct068: the test itself computes the breach and calls soft_kill itself (L108-111, L138-142) -> shows nothing about who trips. ct085 real rejection. constants True.
## ct_day3_isolated_batch2.py (343): ct070 time_authority mock raises the exception itself (L113-118); ct075: calls the invariant function with bad figures and the test calls hard_kill itself (L156-166) - fm built with kill_switch but not used to trip; ct084, ct086, ct087 real classes.
## revert_temp_configs.sh (32): edits live config with sed; HISTORICAL: 500 / 100 / 30 values were put into the production config for crash tests (Jun 2026); text "System restart NOT needed ... Next restart will pick up" L31-32. After revert max_consecutive_losses 4, daily trades 20.
## vm_investigate.py (144), vm_investigate2.py (66): one-off read-only queries for 08-Jun-2026; no verdict.
## resource_monitor.py (399) tool 12: psutil optional; growth of RAM is whole machine (used) not process (L96, L170); thread rise of 1 alerts every sample (L179); alerts in a file, no verdict. os.fork daemon. psutil in requirements? check.
## CORRECTIONS and additions after reading the runner to its end (L308-409) and the injector (L95-247)
- Invariant failure gives PASS_WITH_RISK, not FAIL (runner L301-306); only step errors give FAIL. The reporter counts PASS_WITH_RISK as passed (reporter L236-241). (Corrects "PASS_WITH_RISK not produced by the runner"; the other four classes are still not produced, CANNOT_TEST only when the YAML is missing, not saved.)
- **post_cleanup: only entries containing "cleanup.py" are run (L333-340); every "run_command: ..." entry is silently ignored.** Restores that therefore never run: CT103 (config/system_config.yaml moved away), CT118 (live table candles dropped; the backup copy), CT120 (data_store chmod -w), CT126/CT127 (clock), CT132 (strategy file deleted), CT133 (broken YAML appended), CT114 (disk filler), CT093/CT103/CT105/CT118/CT126/127/133 service start, CT117 marker. "--force" of an entry is dropped too ([mode] only).
- **inject_signal passes no "type" (L112-124)**; the injector default is missing_fields (L227): all seven "malformed" steps of CT006, and CT019, CT020, CT021, CT022, CT035 send the same empty JSON object {}. So oversized, wrong types, extra fields, no body, content type were never exercised through the runner.
- environment / preconditions of a scenario are never read by any tool (no reference in tests/crash_test/*.py): mode 'paper', positions_needed 0, market_hours, kill_switch not checked before sudo kill/restart/DB statements.
- Scenarios opening the LIVE database for writing by a shell python: CT100 (DELETE FROM session), CT116 (BEGIN IMMEDIATE 35 s), CT117 (INSERT/DELETE system_events), CT118 (DROP TABLE candles). The guard and its anti-decay test (test_ct_guard_invariant) scan *.py only: YAML commands are outside; the statement "makes that impossible" (test_ct_harness_safety L10) holds for the Python files only.
- CT047: capital_snapshot test on a scratch db without a row -> "SKIP", exit 0 (test_capital_invariant_violation L25-28) -> step OK; and with a row the checker it calls reads the LIVE db (invariant_checker) and its check A cannot fail. Its assertion "HARD_KILL triggered" is never looked at.
- CT126/127: `grep ... | tail -5 || echo NO_SKEW_ENTRIES`: exit code of tail is 0, so nothing is printed and the step is OK whether or not a skew was logged.
- CT135: cleanup.py --hard on scratch: BLOCKED returns no exit code; and with no open trade in scratch it is executed, "blocked without --force" not tested.
- CT093, CT096, CT103, CT105, CT118, CT133: outcome lines printed ("|| echo DEAD"), never compared.
- CT002: five snapshots, never compared by the runner. CT001 is a real check (validator exit 1 -> FAIL). CT003: file list + grep with || echo.
- 31 scenarios of ids CT001-CT135; DAY_MAP has 182 numbers; no YAML for the rest.
- Totals: 141 steps: run_command 58, wait 21, inject 19, snapshots 37, assert_http 4, manual 1; assert_db, network_block/unblock, kill_process, restart_service, cleanup are used by none. 'assertions' lines: sum see ledger.
- day results: CT ids with steps error keep going to the next step (only EXCEPTION breaks L281): CT103 `mv` still runs if stop failed.
## pytest-named files that are scripts
- test_capital_invariant_violation, test_double_release, test_fund_manager_edges, test_kill_switch_edges, test_position_sizer_edges: only a main(); pytest collects 0 tests from them (imported at collection).
- test_fund_manager_edges run_test: every outcome except an unknown exception is PASS (L25-47): an ACCEPTED reserve(qty=-1) = PASS "Returned"; double release returns the constant False (L103-110).
- test_kill_switch_edges _test: any return is PASS, incl. the text "BUG: no error on resume when INACTIVE" (L66-73) and state text not compared.
- test_position_sizer_edges: PASS for any exception but ZeroDivisionError and for any qty >= 0, incl. success with entry 0 (L26-42).
- test_double_release: real checks, exit 1.
## pytest tests of the folder: 24 functions
- test_ct_guard_invariant (5), test_ct_harness_safety (16), test_ramcoind_oversell_prevented (3 x 2 modes).
- harness_safety: 5 skips when no live DB (L122,127,142,149,239); test_live_db_untouched on a host without a live DB compares None == None (L251-273); on the VM it hashes the live DB before/after while the service may write (would fail falsely) and the hardlink test links the live DB.
- ramcoind: real OrderReconciler + real store, broker simulator own; calls `_check_duplicate_exits` and `_g5b_crash_recovery_sl` directly.
- CT118: the main schema has no table candles since schema version 28 (core/schema.sql:804-807, moved to analytics.db): "DROP TABLE IF EXISTS candles" on trading_system.db drops nothing there; scenario is stale (INTERPRETATION on whether an old live file still held one).
