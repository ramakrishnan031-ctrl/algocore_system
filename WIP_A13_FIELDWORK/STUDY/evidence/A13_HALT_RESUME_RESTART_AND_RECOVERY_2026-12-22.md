# A13 evidence: halt, resume, restart and recovery

**Status:** DRAFT — evidence for the A13 STUDY; not yet checked by the independent helpers.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from static reading of the baseline (method M2 of D-61, applied to A13 by D-65).
**Purpose and scope:** The facts, with file and line references, of the routes that halt, clear or resume trading: the boot sequence in `main.py` and `utils/startup_checks.py` (halt, resume and recovery effect only), `deploy/resume.sh`, `scripts/clear_kill_switch.py`, the systemd unit's restart rules, the restart contract of `deploy/token_watcher.sh`, what a restart keeps and loses, the records each event leaves, and the sources of intent. Statement IDs HR-S001 onward. The kill switch itself is in `A13_KILL_SWITCH_STATE_AND_HARD_KILL_FLATTEN_2026-12-22.md` (KL-S); the callers and enforcement points in `A13_BREAKERS_CALLBACKS_AND_ENFORCEMENT_POINTS_2026-12-22.md` (BR-S).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed and read-only `git` commands. Nothing in the clone was written, run, imported, tested or installed, no service was started, and no endpoint was contacted. No credential file was opened (D-07).
**Related documents:** the A13 STUDY; the other A13 evidence files; the Decision Register, D-07, D-21, D-25, D-28 and D-65; the Master System Investigation Index, entries A01, A03, A04, A12, A13 and A16.

## 0. Conventions

- File abbreviations: KS `capital/kill_switch.py`; RE `capital/risk_engine.py`; MAIN `main.py`; SC `utils/startup_checks.py`; RS `deploy/resume.sh`; CKS `scripts/clear_kill_switch.py`; TW `deploy/token_watcher.sh`; UNIT `deploy/systemd/trading-system.service`; EOD `orders/eod_squareoff.py`; OM `broker/order_monitor.py`; ORC `orders/order_reconciler.py`; SM `scripts/system_manager.py`; RB3 `docs/03_daily_operations_runbook.md`; IR `docs/05_incident_response.md`; LD `docs/locked_decisions.yaml`; M18 `docs/web_claude/01_module_instructions/module_18_kill_switch.txt`. "L" is a line of the file named; all lines are at `970aabf3`.
- Labels (Document 04): FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, OPEN QUESTION. The STUDY classifies nothing as ISSUE or KNOWN DEFECT; the points for the AUDIT are in section 9.
- Boundaries (D-65 D3): A01 owns the general start-up, exit codes and shutdown; A04 owns `token_watcher.sh` and everything about tokens; A12 the end-of-day steps. They are cited for the halt, resume and restart effect only.

## 1. The boot sequence for a kill

- HR-S001 FACT: the order at every start, `--status` and `--dry-run` included, is: build the kill switch, which loads the row (MAIN L2243-2251); `clear_stale_state(today)` (L2260); `auto_clear_scheduled_kill()` (L2265); `detect_startup_scenario` (L2268); on HALT, exit 4 unless `--resume` is given (L2283-2292); then the configuration-hash step and `--status` (L2295-2302). The two clears write to the database before any of the modes is looked at (A01 C5, A03 N-08).
- HR-S002 INTERPRETATION: `--status` under a same-day kill prints nothing about it and ends with exit 4, because the HALT gate comes first.
- HR-S003 FACT: `detect_startup_scenario` returns COLD when there is no session row, before it reads the kill state (SC L214-228; A01 C7b); otherwise HARD_KILL gives HALT, and SOFT_KILL gives HALT unless its date is before today (SC L243-287).
- HR-S004 INTERPRETATION: after the two clears, what reaches the gate is a same-day HARD_KILL, a same-day emergency SOFT_KILL, a same-day scheduled SOFT_KILL with a live trade (KL-S030), or a kill whose time cannot be parsed. The "condition cleared" branch (SC L264-287) is then reached only when the clear itself did not happen; no code tests whether the condition behind a kill has ended, only the date.
- HR-S005 FACT: `--resume` calls `resume("--resume flag", resumed_by="operator")` for any kill, HARD_KILL included, without a further question or check (MAIN L2291-2292). If the scenario is not HALT the flag does nothing to the kill state. It also bypasses the service start window and disarms the end-of-day self-exit (MAIN L2154-2175, L4127-4162; A01 B-05).
- HR-S006 FACT: the start refuses to go on without a kill switch: `check_kill_switch_present` raises in live mode when the object is missing, and the start closes the store and returns 3 (SC L1017-1064; MAIN L2881-2889). The guard exists because the risk engine alone logs a WARNING and skips its kill check when it has no kill switch (RE L216-218, L515-519). As wired, the object is always built first (MAIN L2243), so the guard protects against a later wiring mistake only.
- HR-S007 FACT: the start then runs its checks, builds the components, replays capital and open trades, and reconciles once before the signal pipeline starts (MAIN L3880). No step between the gate and the reconcile reads the kill state again.
- HR-S008 FACT: if a kill is active after that reconcile and the stale-order sweep, the start logs CRITICAL, closes the store and returns 1 (MAIN L3894-3899). Exit 1 is not in the unit's no-restart list (UNIT L33-35), so systemd starts the service again after 10 seconds, and that start halts with exit 4 because the kill is dated today.
- HR-S009 INTERPRETATION: a start whose first reconcile raises a kill (for example a naked position, BR-S019) ends with no process running, one restart later. The other open positions then have only what already rests at the broker: no trailing, no MIS square-off at 15:03 or 15:06, no end-of-day exit and no reconciler, until an operator resumes. The same holds for a crash after a same-day emergency kill. HISTORICAL: `docs/decisions/11_absolute_kill_ladder.md` section 3a names this window and calls it bounded to a same-day restart.
- HR-S010 FACT: this exit does not call `_shutdown`, so no SHUTDOWN record is written. If the kill was a HARD_KILL, the flatten worker is a non-daemon thread with its own database connection, so the interpreter waits for it, up to the 2-hour limit, before the process ends (KS L1194-1202; `core/state_store.py` L251-264).
- HR-S011 FACT: a scheduled kill with a live delivery trade is not cleared on a same-day restart (KL-S031), so the start halts with exit 4 although the reason is scheduled.
- HR-S012 FACT: a kill whose `triggered_at` cannot be parsed is cleared by neither clear when it is an emergency or a hard kill (KL-S011), and gives HALT on every day until an operator resumes (SC L385-397).
- HR-S013 FACT: a failure to read the row at construction gives INACTIVE (KL-S009); the scenario step then sees no kill and the start goes on. The file being unreadable as a whole stops the start earlier or at the next database call (A03).
- HR-S014 FACT: no kill check follows the second reconcile, which the background reconciler runs at its start (A01 C41). A kill raised there blocks entries by the enforcement points only (BR-S029).
- HR-S015 FACT: a capital invariant that fails while the start replays the open trades raises HARD_KILL (FM `_handle_invariant_violation`, called at `capital/fund_manager.py` L1880-1894), and the start then closes the store and returns 3 (MAIN L2814-2825). Exit 3 is not restarted by systemd (HR-S030). The adapter is already wired at that point (MAIN L2653), so the flatten is dispatched and the process waits for it as in HR-S010. INTERPRETATION: every open intraday position is then sold or bought back by a process that has no order monitor, reconciler or end-of-day job; a start on the next day clears the kill by date and replays the same trades.

## 2. Clearing by date

- HR-S016 FACT: `clear_stale_state` clears every kill dated before today, so a kill set after the trading process has ended never reaches a trading session: the System Manager's 18:45 "SOFT_KILL for tomorrow" (BR-S028) and any later P&L-variance kill are cleared by the next morning's start. HISTORICAL: `docs/expected_alarms.md` section 1a states the general rule, "a kill visible here always auto-clears".
- HR-S017 INTERPRETATION: the purpose in the System Manager's docstring and the start's rule contradict each other; the audit kill could only stop a start later on the same evening, which the start window already refuses after 18:15 unless a bypass is used (HR-S028). HISTORICAL: the record of 20-Jun-2026 says so itself: the audit kill "is dated its RUN time" and "clears as prior-day" (`docs/SYSTEM_MAP.md`, change log, 2026-06-20).
- HR-S018 FACT: the comment at the clear says "if the trigger was legitimate, startup reconciliation will re-trigger it within seconds" (MAIN L2257-2259). INTERPRETATION: only the triggers the reconcile can see again do so (a naked position, a multiple GTT, an authentication loss over three cycles, drift); an entry persist failure, a commit failure, a clock or feed kill and the System Manager's findings do not re-trigger from the reconcile.

## 3. The operator's resume routes

- HR-S019 FACT: there are three: `sudo bash deploy/resume.sh [--force]`, `python scripts/clear_kill_switch.py [--dry-run] [--force]`, and `main.py --resume`. All three end in the same method, `KillSwitch.resume` (CKS L74-77; MAIN L2291). None is a control on the running process: no signal, route or command resumes a live process.
- HR-S020 FACT: `resume.sh` stops the service, resets its failed state, runs `clear_kill_switch.py`, and starts the service only if that script returned 0 (RS L24-41). It loads the environment file but prints nothing from it.
- HR-S021 FACT: `clear_kill_switch.py` opens the database, builds a second `KillSwitch`, and: INACTIVE gives 0; HARD_KILL without `--force` gives 1; `--dry-run` reports and gives 0; otherwise it calls `resume` with `resumed_by="operator"` and gives 0 (CKS L51-82).
- HR-S022 FACT: the guard against clearing a HARD_KILL is in this script only; `main.py --resume` has none (HR-S005) and neither has `KillSwitch.resume` (KL-S029).
- HR-S023 FACT: what is checked before a resume: the state is not INACTIVE, the operator text is not empty, and in the script route `--force` for HARD_KILL. Nothing checks the reason, open or EXITING trades, broker positions, a running flatten, the time of day or the breaker that fired. The printed text tells the operator to confirm the root cause (CKS L66-67; RS L13-14).
- HR-S024 FACT: `resume.sh` passes its first argument through unread (RS L20, L30). With `--dry-run` the script reports, returns 0, and the service is started with the kill still set, which ends in HALT (HR-S001). Any unknown text makes the argument parser fail and the service stays stopped.
- HR-S025 FACT: `resume.sh` ignores a failure of the stop (`|| true`, RS L25-26), does not check that the process has ended, and ends with "Done." whatever the start gave (RS L38-41); it prints the state 3 seconds after the start.
- HR-S026 INTERPRETATION: if the old process were still running, the clear would change only the row; that process keeps its in-memory kill and overwrites the row at its next write (KL-S012), and the start command would do nothing on an active unit.
- HR-S027 FACT: the stop in step 1 is a normal stop: SIGINT, the shutdown sequence, SIGKILL after 30 seconds (UNIT L24-25). For a HARD_KILL whose flatten is running, the drain waits 15 seconds and then the shutdown goes on (KL-S042). INTERPRETATION: running `resume.sh --force` during a flatten can end the flatten unfinished, clear the kill and start trading again.
- HR-S028 FACT: the start by `resume.sh` has no `--resume` flag, so the service start window (08:00 to before 18:15, MAIN L2000-2001, L2154-2175; `core/config_loader.py` L83) and the end-of-day self-exit apply. A resume after 15:15 is followed by a new scheduled kill at the first order-monitor poll (BR-S010).
- HR-S029 FACT: end-of-day step 8 is the one automatic resume in a running process (EOD L536-543; KL-S029; A12 EQ-01, EQ-02, EJ-08). The two boot clears are the other automatic ways out.

## 4. The restart contract

- HR-S030 FACT: UNIT restarts on failure after 10 seconds, except for exit codes 3, 4 and 5 (UNIT L33-35); no start limit is declared. Exit 4 is the kill's code. The unit's comments still name 3 and 4 only in part (A01 C4).
- HR-S031 FACT: the token watcher (TW; A04 owns it) polls every 30 seconds. For a failed unit with exit status 4: if the exit is dated today it does not restart, logs, and sends one WARNING a day; if dated earlier, it starts the service when the token is fresh and the hour is between 8 and 15 (TW L144-155, L47-51). It never reads or writes the kill state.
- HR-S032 FACT: its other codes (3; 1, 2 and any other) and its limit of 3 crash restarts an hour are A04's (TW L157-178). For A13: an exit 1 after the start-up reconcile (HR-S008) is normally restarted by systemd before the watcher sees a failed unit, so the watcher meets the following exit 4.
- HR-S033 FACT: its HALT message tells the operator to run `main.py --resume` (TW L148-149), while RS L4-7, IR and RB3 direct the operator to `resume.sh` and away from `main.py --resume` (A04 TT-19).
- HR-S034 INTERPRETATION: the watcher's prior-day branch is what ends a HALT without an operator: the next trading morning it starts the service, and the start clears the kill by date (HR-S016).

## 5. What survives a restart

- HR-S035 FACT: the table gives A13-owned state across a stop and start. "Row" is `kill_switch_state`.

| State | Held in | After a normal stop | After a crash or SIGKILL | Restored from |
|---|---|---|---|---|
| Kill mode, reason, time, author | memory and row | kept in the row | kept in the row | the row, at construction |
| Earlier reasons, or a second reason | nowhere | lost | lost | — (KL-S002, KL-S014) |
| Kill switch's failure count | memory | 0 | 0 | — |
| Order monitor's two counters, stop flag | memory | 0, running | 0, running | — |
| Reconciler's auth cycles; drift counter | memory | 0 | 0 | — |
| Force-close "fired today" date | memory | lost, fires again | lost, fires again | — |
| Token monitor's latch | memory | cleared | cleared | — |
| Flatten in progress | memory | drained up to 15 s | lost | not resumed (HR-S037) |

- HR-S036 FACT: the clean evening exit (after 17:35, armed unless the start used `--resume` or another bypass, HR-S005) does not end the process while a flatten runs: it asks `is_flatten_in_progress`, treats an error in that call as "running", and logs one CRITICAL line (MAIN L1272-1277, L1490-1505, L4143-4144; KS L1152-1163). This wait has no limit of its own; the flatten's 2-hour limit bounds it. A stop from outside waits 15 seconds (KL-S042). INTERPRETATION: once the flatten has finished, a trade whose exit was accepted but not filled is EXITING, a status that the count of open trades leaves out (MAIN L1257-1264; `core/state_store.py` L697-706), so the process can end with that position open.
- HR-S037 FACT: nothing records that a flatten was running or unfinished. INTERPRETATION: after a crash during a flatten, the restart halts (HARD_KILL, same day) and does not continue it. Trades whose SL and TGT the flatten had cancelled and whose exit was not placed are then open with no resting order and no process. After a forced resume, OPEN trades are handled by the reconciler's missing-exit check, EXITING ones after 30 minutes (ORC L1500-1580; A12).
- HR-S038 FACT: the restore order is: the kill row; the clears; the gate; capital from the ledger; open trades; the first reconcile; then the order monitor's watch list and the placer's fill map from the orders table (MAIN L2243-2292, L3880, L3952-3955). The flatten's own exit orders are not in the orders table (KL-S049), so they are not watched after a restart.
- HR-S039 FACT: a partial start that ends before the kill gate changes nothing but the two clears; one that ends after it leaves the kill state as the gate left it. A `--resume` start that then fails a check has already cleared the kill, and the next start needs no flag.
- HR-S040 FACT: a same-day stop and start without a kill resets every counter of the table. INTERPRETATION: a restart is also a way to clear the failure counts.

## 6. Two reasons at once, repetition and permanence

- HR-S041 INTERPRETATION: when two independent reasons exist, one is stored (KL-S013, KL-S014) and one clear ends the kill for both (KL-S028). Whether the other reason stops trading again depends on its breaker: the clock probe, the drift event, the reconciler's checks and a third auth-error cycle call again while their condition lasts; the token monitor's latch, the once-a-day force close and the stopped order monitor do not (BR-S008, BR-S010, BR-S021). In a running process the only clear is end-of-day step 8: it runs only when end of day set the kill itself, and then ends whatever state is active, a HARD_KILL raised meanwhile included (A12 EQ-02).
- HR-S042 FACT: repetition is safe for the state itself: the setters are no-ops or re-runs (KL-S013, KL-S022), and the clears act only on an active kill. The flatten re-reads the broker's net quantity before each retry (KL-S051); the cases in which an exit can be sent twice are KL-S048 and KL-S052.
- HR-S043 INTERPRETATION: a permanent block needs an unparsable time (HR-S012) or a cause that trips again at each start. A valid halt can be ended without an operator in three ways: by date (HR-S016), by the scheduled-reason rule while an emergency reason was dropped (KL-S015), and by end-of-day step 8.

## 7. Records and messages of each event

- HR-S044 FACT: the table lists what each event leaves. "Alert" is what A13's code sends; delivery is A14's.

| Event | Row | `system_events` | Log | Alert |
|---|---|---|---|---|
| Soft kill set | new state and reason | none | CRITICAL | CRITICAL, or WARNING when scheduled |
| Soft kill refused (already active) | unchanged | none | DEBUG, or WARNING under HARD | none |
| Hard kill set | new state and reason | none | CRITICAL | none from the module (KL-S023) |
| Flatten result | none | none | CRITICAL | only for exits that fail for 2 hours, refused CO, unknown product |
| Cleared by date or as scheduled | INACTIVE | KILL_AUTO_CLEARED | WARNING | none |
| Resumed by operator or EOD | INACTIVE, new reason text | none | INFO; `--resume` adds CRITICAL | none |
| HALT at start | unchanged | none | CRITICAL | none; the watcher's daily WARNING |
| Kill after the first reconcile | as set | none | CRITICAL | the kill's own, if soft |

- HR-S045 FACT: a resume leaves no `system_events` row, and its reason text replaces the kill's reason in the row. In the script route no logging is set up (CKS imports `get_logger` only), so the INFO line of `resume` is not written to a log file; the reason of the ended kill then survives only in the earlier log lines. INTERPRETATION: the "audit trail" that `resume` requires (KS L767-768) is one overwritable row.
- HR-S046 FACT: other readers of the row: `/health` and `/metrics` (`scripts/healthcheck_server.py` L48-62, L228-235), the liveness probe, which treats an unreadable state as no reason to stay quiet (`scripts/liveness_probe.py` L138-157), the preflight check, which fails on a same-day kill and only warns when the state is unreadable (`scripts/preflight/checks/state.py` L61-86), the pre-market brief, the System Manager's report, `scripts/check_vm_state.py` and the dashboard, which is read-only. The webhook's own `/health` reads memory (`signals/webhook_receiver.py` L395-401).

## 8. Sources of intent

- HR-S047 HISTORICAL: LD G5c: "hard_kill ALWAYS requires manual --resume flag. soft_kill auto-resumes on next startup IF the original triggering condition has cleared" (LD, G5c). `docs/v2_design_spec.md` section 4.2 repeats it per cause (an API failure: check that the API is reachable; a capital invariant: require `--resume`), with a Telegram message on every resume and exit 1 for a missing flag.
- HR-S048 HISTORICAL: KS L317-324 records a later rule, "HEADLESS GUARANTEE (Rama's 2026-06-20 decision)": every prior-day kill is cleared at the start. RB3 ("every type, including HARD_KILL"), IR and `docs/expected_alarms.md` follow it. The decision is recorded in the change log of `docs/SYSTEM_MAP.md` (2026-06-20: "EVERY prior-day kill auto-clears at next-day startup regardless of type", with the end-of-day report as the new safety net); it has no entry in LD, whose G5c is unchanged. `docs/audit/STOP_PROCEDURE_06-Aug-2026.md` records a prior-day kill cleared with a position open.
- HR-S049 HISTORICAL: M18 (KS1 to KS13): HARD_KILL blocks all orders and must try to cancel all known open orders; a persisted kill is never cleared at start; only a manual `resume` clears; "N consecutive" failures reset by any successful call; no Telegram from the module.
- HR-S050 HISTORICAL: LD G5a (four start-up scenarios), G5b (an orphan position without an SL), G7 (a soft kill as the last step of the 429 ladder), OP-LM1 (the last-mile check) and EOD4 (resume after end-of-day only when EOD set the kill and the setting is true).
- HR-S051 HISTORICAL: later records: `docs/decisions/11_absolute_kill_ladder.md` (the drift thresholds kept, 28-Jul-2026), `docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` (a HARD_KILL spares delivery positions), `docs/audit/mc8_async_hardkill_16jul2026.md` (the flatten on its own thread) and `docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md` (the kill kept after an exit rejection).
- HR-S052 INTERPRETATION: where the sources disagree with each other: (a) G5c, M18 KS3 and the design spec against the 20-Jun-2026 rule on clearing a prior-day HARD_KILL; (b) the design spec's per-cause test against a date-only rule; (c) M18 KS1 "block ALL orders" against the flatten design and the delivery exception; (d) M18 KS13 "no Telegram" against the soft-kill alert added later; (e) `main.py --resume` in LD, the design spec and TW against `resume.sh` in RS, IR and RB3; (f) IR lists "Daily loss limit exceeded (5% of capital)" against the configured 3%.
- HR-S053 UNKNOWN / NOT ESTABLISHED: no source found states what a second reason during an active kill should do, whether a resume should be refused while positions or a flatten are open, or who must be told of a hard kill. (An operator control to raise a kill was considered and dropped: BR-S023.) The AUDIT compiles the full list of intent sources.

## 9. Points for the AUDIT from this file (no classification)

- HR-P01: a prior-day HARD_KILL cleared without an operator, against G5c and M18; the later rule is recorded in the change log, a docstring and the runbooks, not among the locked decisions (HR-S016, HR-S047, HR-S048).
- HR-P02: no test of the kill's cause at any resume or clear (HR-S004, HR-S023).
- HR-P03: the System Manager's kill has no effect the next day (HR-S016, HR-S017).
- HR-P04: exit 1 then exit 4, and positions without a process (HR-S008, HR-S009).
- HR-P05: `--resume` clears HARD_KILL without the script's guard (HR-S005, HR-S022).
- HR-P06: `resume.sh`: unread argument, ignored stop failure, "Done." in every case (HR-S024 to HR-S026).
- HR-P07: a resume during a flatten (HR-S027), and an interrupted flatten that is not continued (HR-S037).
- HR-P08: the flatten's exits are not watched after a restart (HR-S038).
- HR-P09: one reason stored, one clear for all (HR-S041).
- HR-P10: weak record of a resume (HR-S044, HR-S045).
- HR-P11: the unparsable time: permanent halt for an emergency kill (HR-S012).
- HR-P12: `--status` cannot show the state under a halt (HR-S002).
- HR-P13: the watcher's message against the runbooks (HR-S033; with A04 TT-19).
- HR-P14: a scheduled kill with a carried delivery trade halts a same-day restart (HR-S011).
- HR-P15: a hard kill and flatten raised by the start's own capital replay, with exit 3 (HR-S015).
- HR-P16: the clean evening exit does not wait for a flatten's accepted but unfilled exits (HR-S036; with KL-P09).

## 10. UNKNOWN / NOT ESTABLISHED items of this file

- HR-U01: whether a HALT ever left open positions without a process, and for how long (HR-S009). HISTORICAL: IR records a unit in the failed state on 21-Jul-2026 at 11:37:53.
- HR-U02: whether `main.py --resume` or `resume.sh --force` was ever used on a HARD_KILL.
- HR-U03: whether a flatten was ever interrupted (HR-S037). HISTORICAL: ORC L1502-1508 speaks of a process that died mid-exit on 19-Jun.
- HR-U04: whether the System Manager ever set its kill (HR-S016).
- HR-U05: whether the declared unit and watcher were the ones installed (A01 B-40).
