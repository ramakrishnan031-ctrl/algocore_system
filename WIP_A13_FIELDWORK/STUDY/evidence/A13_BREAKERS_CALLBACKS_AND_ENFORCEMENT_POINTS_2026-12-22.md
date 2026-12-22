# A13 evidence: circuit breakers, failure callbacks and the points that enforce a kill

**Status:** DRAFT — evidence for the A13 STUDY; not yet checked by the independent helpers.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from static reading of the baseline (method M2 of D-61, applied to A13 by D-65).
**Purpose and scope:** The facts, with file and line references, of (a) the failure thresholds that raise a kill, (b) the failure callbacks of `main.py`, (c) every call that raises a kill, with its own alert, and (d) every point that reads the kill state to block or change an action. Statement IDs BR-S001 onward. The kill switch itself is in `A13_KILL_SWITCH_STATE_AND_HARD_KILL_FLATTEN_2026-12-22.md` (KL-S); halt, resume and restart in `A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md` (HR-S).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed and read-only `git` commands; the repository-wide searches for callers excluded `tests/`, `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A13 STUDY; the other A13 evidence files; the Decision Register, D-07, D-21, D-25, D-28 and D-65; the Master System Investigation Index, entries A01, A04, A05, A06, A09 to A13 and A16.

## 0. Conventions

- File abbreviations: KS `capital/kill_switch.py`; MAIN `main.py`; OM `broker/order_monitor.py`; TM `broker/token_monitor.py`; TA `core/time_authority.py`; LF `data/live_feed.py`; SP `signals/signal_processor.py`; WR `signals/webhook_receiver.py`; RE `capital/risk_engine.py`; FM `capital/fund_manager.py`; DH `capital/drift_handler.py`; OP `orders/order_placer.py`; ORC `orders/order_reconciler.py`; GTM `orders/cnc_gtt_monitor.py`; TRM `orders/tgt_retry_manager.py`; EOD `orders/eod_squareoff.py`; SM `scripts/system_manager.py`; RP `scripts/reconcile_pnl.py`; CFG `config/system_config.yaml`. "L" is a line of the file named; all lines are at `970aabf3`.
- Labels (Document 04): FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, OPEN QUESTION. The STUDY classifies nothing as ISSUE or KNOWN DEFECT; the points for the AUDIT are in section 7.
- Boundaries (D-65 D3): files of other topics are read at the interface only, except where they hold a breaker's own logic. The owner of each trigger's file is named in the table of section 3.

## 1. Thresholds and their configuration

- BR-S001 FACT: two breakers count broker API failures. (a) The kill switch's own counter, fed by the signal processor, gives SOFT_KILL (KL-S036 to KL-S039). (b) The order monitor's counter gives HARD_KILL (BR-S006). They share no state, and each has its own key: `kill_switch.api_failure_threshold` 3 (CFG L355) and `circuit_breaker.max_api_failures` 3 (CFG L741).
- BR-S002 FACT: the first counter is fed only by the signal processor, at 16 call sites around sizing, risk approval, reservation and placement (SP L1124 to L2580, grep of 22-Dec-2026). Broker failures seen by any other component (the reconciler, the exits, the GTT monitor, the quote reads) do not feed it.
- BR-S003 FACT: `kill_switch.enable_auto_trip` is true (CFG L356) and is read by the kill switch only (MAIN L2247-2248). No key switches the order monitor's breaker off.
- BR-S004 FACT: configured thresholds: the drift ladder 250 / 1,000 / 2,500 rupees and 3 consecutive cycles (CFG L726-730); `circuit_breaker.force_close_time` "15:15" (L740); `clock.halt_skew_sec` 30 (L186); `daily_loss_limit_pct` 0.03 (L316); live-feed reconnect attempts 10 (the `live_feed` block). Fixed in code: the reconciler's 3 auth-error cycles (ORC L729-734), the order monitor's 3 auth failures (OM L648), the feed gap of 600 s (LF L415-423), the clock's minimum of 3 samples (TA L71), and the flatten's 2-hour limit (KS L85).
- BR-S005 FACT: the per-strategy breaker (`strategy_circuit_breaker`, CFG L732-736; `capital/strategy_governor.py`) pauses one strategy and calls no kill (MAIN L846-866); A09 owns it (A09 GA-02). The consecutive-loss and daily-loss gates before an entry are risk-engine checks that reject the entry and raise no kill (A09). The broker rate limiter has no kill step, although decision G7 names one (A04 RL-01).

## 2. The breakers in detail

- BR-S006 FACT: the order monitor counts, per polled order and not per cycle: three consecutive `BrokerAuthError` (OM L640-654), or three consecutive other errors that are not `BrokerTimeoutError` (L664-689), call the critical callback, then set the monitor's stop event. A successful poll resets both (L702-703). A broker time-out is not counted (L656-663).
- BR-S007 FACT: the counters advance only while an order is watched; with nothing watched no history call is made. The loop over the watched orders does not look at the stop event, so in one cycle each further failing order calls the callback again (OM L617-628; A04 MO-07).
- BR-S008 FACT: after the breaker fires the monitor's thread ends (OM L596-600) and no code starts it again; `start()` has one caller, at boot (MAIN L3960). INTERPRETATION: from then on fills, the flatten's own exits included, are seen only by the reconciler, and the 15:15 force close of that process does not run (it is checked in the same loop, OM L615).
- BR-S009 FACT: a `BrokerAuthError` trips HARD_KILL through this breaker, while the token monitor's rejection gives SOFT_KILL (BR-S021) and the reconciler's three auth-error cycles give SOFT_KILL (BR-S017). INTERPRETATION: which level an authentication loss reaches depends on whether an order is being watched. With the token rejected, the flatten's broker calls fail for the same reason, for up to 2 hours (KL-S051).
- BR-S010 FACT: the force close runs once per process and calendar day, at the first poll at or after 15:15: it cancels every watched order whose leg is not SL, TGT or EOD, then calls the callback, which soft-kills with the scheduled reason (OM L794-868; MAIN L688-724). The date flag is in memory: a start after 15:15 fires it again (A04 MO-17). The method reads no trading calendar.
- BR-S011 FACT: the drift ladder (DH; A09 owns the file) escalates only events whose source is one of three fund-manager sources (DH L66-70, L147-163): SOFT at 1,000 rupees or after 3 log-only events, HARD at 2,500 rupees, each on one sample (DH L225-260). Its exceptions are logged and swallowed. No alert of its own is sent (DH imports no notifier).
- BR-S012 FACT: the daily-loss breach (`_make_daily_loss_cb`, MAIN L756-817) alerts ("Closing all positions and halting new trades", sent before anything is closed), runs `fire_now`, which leaves delivery positions alone (EOD6), and then soft-kills with `daily_loss_limit_breached`. A failed `fire_now`, or one not wired, is logged and the soft kill still follows (L790-815). Within `fire_now` EOD raises and resumes its own `EOD_SQUAREOFF` kill (EOD L381-393, L536-543), so the final soft kill is a fresh activation; if another kill was active before, EOD leaves it and the final call is dropped (KL-S013). If the final `soft_kill` raises, the exception goes to the fund manager's caller path (A09 FL-10 records the lock and the thread).
- BR-S013 FACT: the clock breaker: a 60-second probe feeds a rolling window; when the average skew is 30 s or more with at least 3 samples, the callback soft-kills (TA L207-245; MAIN L360-378). A probe error is logged and the cycle skipped (`broker/clock_skew_probe.py` L109-130), so a broker clock that cannot be read never trips it.
- BR-S014 FACT: the live feed calls the critical callback on a gap of more than 600 s, on exhausted reconnects in market hours, and on a stale-tick watchdog (LF L415-425, L470-478, L765-785), and the callback soft-kills (MAIN L2928-2938, L657-685). Its own direct `soft_kill` calls (LF L312, L483, L663) need a `kill_switch` argument that MAIN does not pass (MAIN L2928-2938; A05 LF-02), so the queue-full and dead-consumer cases log "no kill_switch configured" and raise no kill.
- BR-S015 FACT: the same callback marks the token for invalidation when its reason contains "BrokerAuthError" (MAIN L664-667). Its only user is the live feed, whose three reason texts do not contain that word (LF L423, L478, L775; A01 C3).
- BR-S016 FACT: the watchdog arms only once a tick has been received (LF L735-740). HISTORICAL: the legacy records call the tick path dormant by decision (LF L58-61). Whether any live-feed breaker could fire in production is A05's and is UNKNOWN / NOT ESTABLISHED here.
- BR-S017 FACT: the reconciler soft-kills after three consecutive cycles with a `BrokerAuthError` (ORC L710-737) and again on each later cycle (a no-op, KL-S013). The call has no guard of its own.
- BR-S018 FACT: capital and order-record breaches: `commit_to_used` failure and a capital-invariant violation hard-kill (FM L1003-1041, L2473-2521); an entry whose database rows cannot be written after the broker accepted it hard-kills (OP L1531-1560); a broken exit protection hard-kills through one helper with 13 call sites (OP L3780-3816; for example L2579, L2944, L3647).
- BR-S019 FACT: the reconciler soft-kills on a naked position, after its own emergency exit attempt (ORC L2914-2926; CHECK 9), and the GTT monitor when one trade has more than one active GTT (GTM L131-142, L720-728).
- BR-S020 FACT: an order that the monitor cannot cancel at its fill time-out, or that the broker no longer returns, calls the orphan callback, which soft-kills and alerts (OM L870-876, L1112-1126; MAIN L820-843).
- BR-S021 FACT: the token monitor (every 30 minutes, market hours) soft-kills with "token_expired" on a confirmed rejection (MAIN L3387-3402); its latch is set before the callback and re-armed only by a later valid check (TM L195-224; A04 AU-09).

## 3. Every call that raises a kill

- BR-S022 FACT: the table lists every call of `soft_kill` or `hard_kill` outside `capital/kill_switch.py`, tests excluded (grep of 22-Dec-2026). "Guard" says whether the call is inside its own `try`; "own alert" is a message sent by the caller, apart from the kill switch's own soft-kill alert (KL-S020).

| # | Site | Mode | Reason text | Guard | Own alert | File's owner |
|---|---|---|---|---|---|---|
| 1 | MAIN L366 clock skew | SOFT | `clock_skew_critical: …` | no | no | A01 |
| 2 | MAIN L669 critical failure (live feed) | SOFT | `live_feed: …` | no | yes, after the kill | A13 callback |
| 3 | MAIN L698 force close | SOFT | `circuit_breaker_force_close_15:15` | no (caught by OM L860-868) | yes, WARNING, after the kill | A13 callback |
| 4 | MAIN L736 API failure | HARD | `circuit_breaker_api_failure: …` | yes | yes, CRITICAL | A13 callback |
| 5 | MAIN L811 daily loss | SOFT | `daily_loss_limit_breached` | no | yes, before the kill | A13 callback |
| 6 | MAIN L827 orphan order | SOFT | `orphan_order:…` | no | yes, after the kill | A13 callback |
| 7 | MAIN L3390 token expired | SOFT | `token_expired` | in TM L216-224 | TM's own | A13 callback |
| 8 | DH L243 drift | HARD | `capital drift HARD: …` | yes | no | A09 |
| 9 | DH L251 drift | SOFT | `capital drift SOFT…: …` | yes | no | A09 |
| 10 | FM L1025 commit failure | HARD | `commit_to_used failed …` | yes | no | A09 |
| 11 | FM L2495 invariant | HARD | `capital_invariant_violated: …` | yes | no (BR-S026) | A09 |
| 12 | OP L1545 entry persist failure | HARD | `persist_entry_orders failed …` | yes | see BR-S027 | A10 |
| 13 | OP L3803 exits failed | HARD | `LIMIT_TRIPLE exits failed …` | yes | see BR-S027 | A10, A11 |
| 14 | ORC L731 auth cycles | SOFT | `order_reconciler: 3 consecutive …` | no | no | A12 |
| 15 | ORC L2918 naked position | SOFT | `MISSING_EXITS: …` | yes | yes, CRITICAL | A12 |
| 16 | GTM L723 GTT ambiguity | SOFT | `cnc_gtt_monitor: …` | yes | yes, CRITICAL | A11 |
| 17 | EOD L383 end-of-day | SOFT | `EOD_SQUAREOFF` | no | no | A12 |
| 18 | SM L960 end-of-day audit | SOFT | `System Manager EOD <day>: …` | yes | the report, CRITICAL | A15 |
| 19 | RP L276 P&L variance | SOFT | `pnl_reconciliation_variance_…` | yes | yes | A12 |
| 20-22 | LF L312, L483, L663 | SOFT | `LIVEFEED_…` | no | L483 only | A05; never reached as wired (BR-S014) |

- BR-S023 FACT: no operator command raises a kill: no script, route or dashboard control calls `soft_kill` or `hard_kill` for the operator. The incident guide lists "Manual trigger" as a cause of HARD_KILL (`docs/05_incident_response.md`, HARD_KILL section); older procedures name routes that never existed (A06 WI-25), and `docs/RUNBOOK.md` section 4 uses `systemctl stop` or `kill -9` as the emergency stop. HISTORICAL: an operator control for the running process ("F2") was studied in July 2026 and dropped by Rama on 25-Jul-2026 (`docs/audit/f2_dropped_and_halt_reality_25jul2026.md`); the same record states that stopping the service is the only halt that works and that nothing blocks new entries while open positions stay managed. On 16-Jul-2026 an operator pause was made by stopping the service, storing a SOFT_KILL and starting it again, which ended in exit 4 (`docs/audit/morning_verify_16jul2026.md`).
- BR-S024 FACT: seven of the reachable rows, 1, 2, 3, 5, 6, 14 and 17, have no guard at the call; the exception of row 3 is caught and logged by the order monitor (OM L860-868). In rows 2, 3 and 6 the alert follows the kill, so when the kill's database write raises (KL-S016), that alert is not sent. Row 4 guards the kill and alerts in either case, with a text that does not say whether the kill was set.
- BR-S025 FACT: the two hard-kill texts of row 4 say "3 consecutive broker API failures detected" also for the authentication case, with the monitor's reason below it (MAIN L742-748; OM L649).
- BR-S026 FACT: the fund manager's second notification path, `on_critical_failure`, is not wired in MAIN (constructor call at MAIN L2718-2736). Rows 8, 10 and 11 therefore send no message to the operator: the module sends none for a hard kill (KL-S023), and the caller has none. Their evidence is CRITICAL log lines, the state row and, if exits fail, the flatten's alerts (KL-S051).
- BR-S027 FACT: row 12 sends no message naming the kill; the placement-failure helper sends its WARNING "ORDER REJECTED" with the exception text (OP L4424-4437). For row 13, the emergency-exit helper that several sites call first sends "EMERGENCY EXIT" when its order is placed (OP L4006-4024); no site's text says that a HARD_KILL was set. OPEN QUESTION for the AUDIT's per-site check: the sites without the emergency exit (for example L2579, L2611, L2988).
- BR-S028 FACT: rows 18 and 19 run in their own processes and write the row only (KL-S012). Row 18 runs at 18:45 on weekdays (`deploy/cron/trading-system.cron` L144-145), after the trading process's 17:35 end; its docstring says "Trip SOFT_KILL for tomorrow" (SM L950). When a kill is already active it sets nothing and reports success (SM L956-958), so on a normal day, with the 15:15 kill still stored, its findings are not in the row. Row 19 needs a run by hand (A12: the script is not scheduled). HR-S016 gives what the next morning's start does with it.

## 4. What reads the state, and what is blocked

- BR-S029 FACT: entry side, both kills: the webhook answers 403 (WR L567-568; end-of-day scanners are routed before this check, L562-564); the signal processor rejects at six points (SP L906, L1389, L2038, L2206, L2397, L2519); the risk engine's first check fails (RE L367-369, L515-519); the order placer checks before the placement work and again just before the broker call (OP L1050, L1335). All entries go through `OrderPlacer.place` (three callers, SP L1446, L2251, L2553).
- BR-S030 FACT: a rejected entry releases its reservation and marks the trade FAILED (OP L1050-1058, L1335-1344). A signal rejected under a kill is not queued again.
- BR-S031 FACT: under either kill the TGT retry sweep stops (TRM L272-279, default intent "entry"); an exception in that read lets the sweep continue.
- BR-S032 FACT: `is_active("exit")` has two callers, both in the reconciler: an in-flight filled entry (ORC L2030) and the recovery set (ORC L4218-4222, L4428) are flattened under HARD_KILL instead of being adopted. A read error counts as "not active".
- BR-S033 FACT: the start stops when a kill is active after the first reconciliation (MAIN L3894-3899; HR-S008).
- BR-S034 FACT: no kill check exists in the broker adapter, the MIS square-off, the EOD exits, the trailing, breakeven, structure-exit and stop-breach managers, the GTT code or the placement of SL and TGT after an entry fill. INTERPRETATION: HARD_KILL does not "block ALL orders" (KS1): new entries are refused, and every exit path goes on beside the flatten. An entry that fills after a hard kill gets its normal SL and TGT if the order monitor still runs, not a flatten.
- BR-S035 FACT: entries that were already sent to the broker when a kill starts are not cancelled by the kill (KL-S045). They end by the order monitor's fill time-out, the 15:15 force close, EOD's cancel or the shutdown cancel (OM L530-592; MAIN L1764-1772), as far as the monitor still runs (BR-S008).
- BR-S036 FACT: under SOFT_KILL open positions keep their SL, TGT, trailing and end-of-day exits; no code reduces or closes them because of the kill. This matches the alert text (KL-S021).

## 5. Exceptions and missing data at the breakers

- BR-S037 INTERPRETATION: inputs that do not trip a breaker: time-outs at the order monitor (BR-S006); any exception other than a time-out or a rate limit at the kill switch's counter (KL-S036), so an unreachable broker that raises another class is only logged there; an unreadable broker clock (BR-S013); an auth error in a cycle without a watched order (BR-S007).
- BR-S038 FACT: a client-side rate-limit wait counts as a failure in both counters, and a shutdown abort in the order monitor's (A04 RL-02, RL-03).
- BR-S039 FACT: what a hard kill leaves for the operator: the kill switch's CRITICAL logs, the callback's or caller's message where the table shows one, `/health` with the state and reason (`scripts/healthcheck_server.py` L48-62) and the exit-failure alerts at the 2-hour deadline.
- BR-S040 FACT: a HARD_KILL callback runs on the thread that detected the failure; since the flatten moved to its own thread, only the state write and the publish run there (KS L690-754). The publish delivers `KillSwitchActivated` to one subscriber, which logs it (MAIN L3847, L1586-1592).
- BR-S041 INTERPRETATION: a trade whose flatten exit was accepted but not filled stays EXITING; after 30 minutes the reconciler returns it to OPEN (ORC L1500-1580; A12), with its SL and TGT already cancelled by the flatten (KL-S045). Its docstring expects "an active kill switch's own flatten loop" to close it, but a finished flatten runs again only on a new `hard_kill` call (KL-S040). The next step is the reconciler's missing-exit check (BR-S019).
- BR-S042 FACT: the paths that can cancel a pending entry after a HARD_KILL are those of BR-S035; the reconciler's flatten of an in-flight filled entry (BR-S032) acts only after the broker shows the position.
- BR-S043 FACT: two discrepancies that the reconciler finds raise no kill. A broker quantity above the local one (CHECK5, ORC L2545-2590) is logged, published as `CapitalDriftDetected` with share quantities and recorded, without an alert; a broker cash figure away from the expected one (G3, ORC L3693-3965) is published and alerted as CRITICAL. Both publish as `order_reconciler`, which the drift handler logs at INFO and does not escalate (DH L66-70, L147-163). The files are A12's and A09's; the records are A12 AR-13 and AR-42 (OIR A12-05 stays OPEN).
- BR-S044 INTERPRETATION: the reactions by family of failure, from the statements above: (a) broker or API failures: soft at the kill switch's counter and at the reconciler's three auth cycles, hard at the order monitor (BR-S001, BR-S006, BR-S017); (b) order failures: hard when an accepted order or an exit protection cannot be recorded (BR-S018), soft for a naked position, a double GTT and an orphan order (BR-S019, BR-S020), none for a rejected entry (BR-S030); (c) data failures: soft for the live feed and the clock (BR-S013, BR-S014); (d) capital: hard for a commit failure or a broken invariant (BR-S018), soft or hard by size for the fund manager's own drift (BR-S011), soft for the daily loss (BR-S012), none for the broker's cash figure (BR-S043); (e) quantity: none (BR-S043). No text in the code states the rule by which a family is soft, hard or neither.

## 6. UNKNOWN / NOT ESTABLISHED items of this file

- BR-U01: which breakers ever fired in production, apart from the scheduled 15:15 and end-of-day kills. HISTORICAL: `docs/decisions/11_absolute_kill_ladder.md` section 4 reports that the 19 "SOFT_KILL ACTIVATED" lines of 29-Jun to 28-Jul-2026 were all scheduled; no log survives in the clone.
- BR-U02: whether three failures ever fell in one monitor cycle (BR-S007).
- BR-U03: whether the kill switch's counter ever tripped (KL-S038).
- BR-U04: whether the operator received a message for a hard kill of rows 8, 10 or 11 by another route (for example the log-watching scripts; A14, A15).

## 7. Points for the AUDIT from this file (no classification)

- BR-P01: two breakers with the same number and name of failure, different levels, and different ideas of a failure (BR-S001, BR-S006, BR-S037).
- BR-P02: an authentication loss becomes HARD_KILL or SOFT_KILL by circumstance; the flatten then cannot work (BR-S009).
- BR-P03: the monitor stops for good after its breaker, and with it the force close and fill tracking (BR-S008).
- BR-P04: the live feed's direct kills are never wired (BR-S014; with A05 LF-02).
- BR-P05: unguarded kill calls whose alert is lost when the write fails (BR-S024).
- BR-P06: hard kills with no operator message (BR-S026, BR-S027).
- BR-P07: no operator control to raise a kill (BR-S023): the "Manual trigger" text against the later decision to drop the control.
- BR-P08: HARD_KILL does not block all orders (BR-S034) against KS1 and Rule 13.
- BR-P09: pending entries under a kill (BR-S035, BR-S042).
- BR-P10: EXITING returned to OPEN under a finished flatten (BR-S041).
- BR-P11: the "for tomorrow" kill at 18:45 (BR-S028; HR-S016).
- BR-P12: `force_close_time` configurable, the reason text and alert fixed at 15:15 (KL-S007; MAIN L713-716).
- BR-P13: TGT retry fails open on a kill read error (BR-S031).
- BR-P14: quantity and capital discrepancies raise no kill, and no rule states which failure is soft, hard or neither (BR-S043, BR-S044; with A12 AR-13 and AR-42, whose question A12-05 stays OPEN).
