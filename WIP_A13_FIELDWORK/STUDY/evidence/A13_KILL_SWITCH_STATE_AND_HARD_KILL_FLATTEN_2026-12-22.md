# A13 evidence: kill-switch state, its transitions and the HARD_KILL flatten

**Status:** DRAFT — evidence for the A13 STUDY; not yet checked by the independent helpers.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from static reading of the baseline (method M2 of D-61, applied to A13 by D-65).
**Purpose and scope:** The facts, with file and line references, of `capital/kill_switch.py`: the modes and the stored state, the start-up load, the setters, the clears, the API-failure counter, the locks and the HARD_KILL flatten. Statement IDs KL-S001 onward. The callers, breakers and enforcement points are in `A13_BREAKERS_CALLBACKS_AND_ENFORCEMENT_POINTS_2026-12-22.md` (BR-S); the halt gate, the resume routes, the restart and the token watcher's contract in `A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md` (HR-S).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed and read-only `git` commands. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. No credential file was opened (D-07).
**Related documents:** the A13 STUDY; the other A13 evidence files; the Decision Register, D-07, D-21, D-25, D-28 and D-65; the Master System Investigation Index, entries A01, A03, A04 and A13.

## 0. Conventions

- File abbreviations: KS `capital/kill_switch.py`; MAIN `main.py`; PH `broker/position_helpers.py`; CON `core/constants.py`; SS `core/state_store.py`; SCH `core/schema.sql`; EOD `orders/eod_squareoff.py`; ORC `orders/order_reconciler.py`; OM `broker/order_monitor.py`; SC `utils/startup_checks.py`. "L" is a line of the file named; all lines are at `970aabf3`.
- Labels (Document 04): FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, OPEN QUESTION. The STUDY classifies nothing as ISSUE or KNOWN DEFECT; the points for the AUDIT are in section 10.
- "Persisted" means committed to the SQLite table `kill_switch_state`; "in memory" means the attributes of the process's one `KillSwitch` object.

## 1. Modes and stored state

- KL-S001 FACT: `KillState` has three values: INACTIVE, SOFT_KILL and HARD_KILL (KS L175-179). There is no separate pause, resume-pending or acknowledged state.
- KL-S002 FACT: the object holds one state, one `_reason`, one `_triggered_at`, one `_triggered_by` and one `_api_failure_count` (KS L286-291). There is no list of active reasons, no owner field other than the free text `triggered_by`, and no history.
- KL-S003 FACT: the persisted form is one row (`CHECK (id = 1)`) with `state` (constrained to the three values), `reason`, `triggered_at` (ISO text) and `triggered_by`, all NOT NULL (SCH L566-573). Each write is `INSERT OR REPLACE` of that row (KS L964-970), so the previous kill's reason is overwritten.
- KL-S004 FACT: the breaker counter, the per-trade exit-alert times, the IP-allowlist alert time and the flatten state are in memory only (KS L291-310); none is persisted.
- KL-S005 FACT: `FlattenState` (IDLE, RUNNING, DRAINING, COMPLETE) describes the flatten worker, apart from the kill state (KS L182-198, L308-310).
- KL-S006 FACT: a second classification exists beside the mode: a reason is "scheduled" when it equals one of two literals, `circuit_breaker_force_close_15:15` or `EOD_SQUAREOFF` (KS L122-125, L139-141); every other reason is treated as an emergency. It decides the alert's severity (KL-S020) and the same-day automatic clear (KL-S030).
- KL-S007 FACT: the literal `circuit_breaker_force_close_15:15` is fixed text, also written by the force-close callback (MAIN L698-701); it does not follow the configured `circuit_breaker.force_close_time`.

## 2. Loading the state at start

- KL-S008 FACT: the constructor starts INACTIVE and then calls `_load_state_from_store` (KS L286-313). A row that holds SOFT_KILL or HARD_KILL sets the state, reason and `triggered_by`, and is logged CRITICAL ("operator must call resume() to clear") (KS L1033-1047).
- KL-S009 FACT: if the read raises, the error is logged and the object stays INACTIVE (KS L1010-1020). If the stored state is not one of the three values, an ERROR is logged and the object stays INACTIVE (KS L1025-1032). No row also gives INACTIVE (L1022-1023). No alert is sent and no caller is told.
- KL-S010 INTERPRETATION: a kill that is stored but cannot be read at start is treated as no kill. The table's CHECK makes an unknown text unlikely; a read failure on this row alone, with the rest of the start succeeding, is the narrower case (HR-S013 gives what the start does next).
- KL-S011 FACT: a `triggered_at` that cannot be parsed becomes None while the kill stays active (KS L1038-1041). `clear_stale_state` then returns False (KS L333-334), and the start-up scenario reads the kill as same-day (HR-S012).
- KL-S012 FACT: each `KillSwitch` object loads the row once, at construction; no method reads the table again. A change made by another process (the resume script, the System Manager, the P&L reconciliation script) is not seen by a running trading process, and a running process that later writes replaces the row whatever it holds.

## 3. SOFT_KILL

- KL-S013 FACT: `soft_kill(reason, triggered_by="system")` acts only from INACTIVE. From HARD_KILL it logs a WARNING and returns (no downgrade) (KS L578-584). From SOFT_KILL it logs at DEBUG and returns (KS L573-577).
- KL-S014 FACT: on the no-op path from SOFT_KILL the new reason and `triggered_by` are not stored, no event is published and no alert is sent (KS L573-577; the publish, the CRITICAL log and the alert are after the locked block, L598-688).
- KL-S015 INTERPRETATION: the first reason wins. When a scheduled soft kill is active (from 15:15 on a normal day; A12 EJ-08), a later emergency soft kill leaves only a DEBUG line from the kill switch: the stored reason stays "scheduled", so (a) the emergency alert body, the MISSING_EXITS one included (KL-S021), is not sent by the kill switch, and (b) a same-day restart with no live trade clears the kill automatically (KL-S030), although an emergency reason was raised while it was active. Callers that send their own alert still do so (BR section 3). In the other order an emergency reason stays and the later scheduled call is dropped.
- KL-S016 FACT: the order on activation is: persist, then set memory, both under the lock; then, outside the lock, publish `KillSwitchActivated`, log CRITICAL and send the alert (KS L572-688). If the persist raises, nothing changes in memory, nothing is published or sent, and the exception goes to the caller (KS L589-590; docstring L569-570).
- KL-S017 INTERPRETATION: a kill therefore needs a working database write. When the failure that calls for the kill is itself a database failure, for example the entry-order persist failure that calls `hard_kill` (BR-S018), the kill can fail for the same reason; the callers log it and continue (BR section 3). In that case no kill is active in memory and no flatten starts (KL-S024).
- KL-S018 FACT: the persist runs inside the lock that `is_active()` takes, with the store's 30-second busy timeout (KS L942-961; SS L112). A persist of one second or more is logged as a WARNING (KS L136, L980-994). HISTORICAL: the docstring says that production logs showed no busy timeout "against 25 real kills" (KS L950-953).
- KL-S019 FACT: the store opens each write with `BEGIN IMMEDIATE` and says nested transactions are not supported (SS `transaction`). A kill call made on a thread that already holds an open transaction on its connection would raise at the BEGIN. No kill call inside an open `transaction()` block was found by reading the call sites of the table in BR-S022.
- KL-S020 FACT: the soft-kill alert goes to the notifier if one is wired: severity WARNING with the title "SOFT KILL — scheduled (reason)" for the two scheduled reasons, otherwise CRITICAL with "SOFT KILL ACTIVATED" (KS L634-646). A send failure is logged and swallowed (L687-688).
- KL-S021 FACT: the body says new signals are blocked and intraday positions are "managed to SL/TGT/EOD"; for a reason that starts with `MISSING_EXITS` it says instead that no exit order is at the broker and manual flattening may be required (KS L158-168, L661-684).

## 4. HARD_KILL

- KL-S022 FACT: `hard_kill(reason, triggered_by)` acts from INACTIVE and from SOFT_KILL (an upgrade); it persists, sets memory, publishes and logs CRITICAL (KS L720-751). When already HARD_KILL it logs a WARNING, keeps the first reason and calls the cancel path again (KS L738-744, L753).
- KL-S023 FACT: `hard_kill` sends no alert. The module header says that it "does not send Telegram alerts (logger CRITICAL is the signal)" (KS L65), but `soft_kill` does. What reaches the operator on a hard kill is each caller's own message, or the flatten's failure alerts (BR-S039; KL-S051).
- KL-S024 FACT: with an adapter wired, `_run_cancel` starts the flatten worker and returns a report marked `dispatched=True` with zero counts (KS L1115-1121). Without an adapter it calls the injected cancel function, or returns an empty report if there is none (KS L1123-1141). MAIN passes no cancel function (L2243-2251) and wires the adapter later (L2653). INTERPRETATION: a hard kill between those two points would set the state and flatten nothing; every hard-kill caller of the table in BR-S022 is built or wired after L2653.
- KL-S025 FACT: the callers ignore the returned report (KS L217-219 says so; confirmed at each call site, BR section 3).

## 5. Reading the state

- KL-S026 FACT: `is_active("entry")` and `is_active("any")` are True for both kills; `is_active("exit")` only for HARD_KILL; another intent raises `ValueError` (KS L510-526). The default is "entry". The result depends on the in-memory state only.
- KL-S027 FACT: `status()` and `get_kill_info()` return the state, reason, time and `triggered_by` (KS L533-558).

## 6. Clearing the state

- KL-S028 FACT: three methods set INACTIVE: `resume` (KS L756-789), `clear_stale_state` (L315-364) and `auto_clear_scheduled_kill` (L366-429). None takes or checks which component raised the kill; `resume` stores the caller's text as `triggered_by`.
- KL-S029 FACT: `resume(reason, resumed_by)` accepts any active state, HARD_KILL included, without a condition on the reason, the time, open trades, the flatten worker or the caller; it raises only for an empty `resumed_by` or an INACTIVE state (KS L763-789). Its docstring says "Manual operator action only"; one caller is EOD's automatic step 8 (EOD L536-543; A12 EQ-01, EQ-02).
- KL-S030 FACT: `auto_clear_scheduled_kill` clears a SOFT_KILL only if the stored reason is one of the two scheduled literals and no trade is OPEN, PARTIAL or PENDING_FILL; HARD_KILL is never cleared here; the date is not checked (KS L375-429). A count failure counts as one open trade (L440-441).
- KL-S031 INTERPRETATION: the count omits EXITING trades (KS L433-436) and includes delivery (CNC) trades. A same-day restart after 15:15 with only an EXITING trade clears the scheduled kill; one with a carried delivery trade does not, and the start halts (HR-S011).
- KL-S032 FACT: `clear_stale_state(today)` clears any kill, SOFT or HARD, whose `triggered_at` date is before today, whatever the reason and whatever trades are open (KS L330-364). HISTORICAL: the docstring calls this the "HEADLESS GUARANTEE (Rama's 2026-06-20 decision)" (L317-324).
- KL-S033 FACT: the two automatic clears persist first and add a `system_events` row KILL_AUTO_CLEARED with the previous state, reason, `triggered_by`, time and classification, best-effort (KS L356-358, L422-424, L443-478). They publish no event. `resume` publishes the event with `kill_type="resume"` and logs INFO, and writes no `system_events` row (KS L785-789).
- KL-S034 FACT: neither `resume` nor the clears reset `_api_failure_count`. INTERPRETATION: after a clear in the same process the counter keeps its value; the only in-process clear is EOD's (KL-S029), after which one more counted failure trips the soft kill again if the count was already at the threshold. A restart builds a new object with 0.
- KL-S035 FACT: clearing does not touch the flatten worker: a worker that is running goes on after `resume` sets INACTIVE (no code path links the two; KS L756-789, L1165-1227).

## 7. The API-failure counter (KS7)

- KL-S036 FACT: `record_api_failure(exc)` ignores a `BrokerAuthError` (CRITICAL log, and one IP-allowlist alert an hour when the message matches), ignores every other exception that is not a `BrokerTimeoutError` or a `BrokerRateLimitError` (WARNING log), and counts those two and `None` (KS L816-850, L887-928).
- KL-S037 FACT: at `count >= threshold`, with auto-trip enabled and the state INACTIVE, it calls `soft_kill` with the reason "Auto-trip: N consecutive API failures" and `triggered_by="auto_trip"`, outside the lock (KS L860-880). Threshold 3 and auto-trip true come from the configuration (BR-S001, BR-S003).
- KL-S038 FACT: the only reset is `record_success()` (KS L882-885). A search of the whole tree finds no call outside the class and its tests (the dashboard's `record_success` is a different class). INTERPRETATION: the "consecutive" count is in effect the count since the process started: three counted failures spread over a day trip the soft kill, whatever succeeded between them. A04's record states the same fact (A04 RL-02, added point).
- KL-S039 FACT: there is no time window in the counter (KS L856-872).

## 8. The flatten worker

- KL-S040 FACT: one worker at a time: `_dispatch_flatten_worker` returns without action while the state is RUNNING or DRAINING; after COMPLETE a repeated `hard_kill` starts a new one (KS L1179-1202). The thread is non-daemon. If the thread cannot start, the flatten runs on the caller's thread (KS L1204-1222).
- KL-S041 FACT: the worker body runs the flatten once and sets COMPLETE in a `finally`, on success, on failed trades and on a crash alike (KS L1229-1258). A crash, or trades reported as failed, gives a CRITICAL log and no message from the worker itself.
- KL-S042 FACT: `drain_flatten(timeout)` joins the worker; it returns False on a time-out or when the flatten runs inline (KS L1260-1306). `_shutdown` calls it first, with 15 seconds, and on False logs CRITICAL that positions may remain open, then continues the shutdown (MAIN L1632-1660, L1075). The shutdown event is set before the drain, so a broker call of the flatten that has to wait for a rate-limit token during it is aborted (`broker/rate_limiter.py` L234-244; A01 C17).
- KL-S043 FACT: the trades selected are those in OPEN, PARTIAL or PENDING_FILL, with the ENTRY or CO leg's product (KS L93, L1692-1704). If the query fails, the flatten returns "fetch_failed" and does not reach the broker-position sweep (KS L1705-1710).
- KL-S044 FACT: a trade with `qty_filled` 0 is skipped and its symbol marked handled (KS L1734-1739), so the later sweep skips every broker row of that symbol too (L1921-1922). INTERPRETATION: an entry that filled at the broker but is not yet recorded as filled is not flattened by the kill switch; the reconciler's in-flight check is the later route (ORC L2030, a section of A12's file).
- KL-S045 FACT: the flatten cancels resting SL and TGT orders of the trade, once, in the first pass (KS L1598-1668, L1858), and Cover Order brackets (L1764-1838). It finds them in the `orders` table, so a protective order without a row, or one placed after that pass, is not cancelled. No statement in `kill_switch.py` cancels an ENTRY order: the resting-exit query selects legs SL and TGT only (L1608-1613), and the cancel function that the legacy path would call is not wired (KL-S024). INTERPRETATION: a pending entry, or the unfilled rest of a partly filled one, stays at the broker after a hard kill until another component cancels it (BR-S042) or the day ends; if it fills after the sweep, a position exists under a hard kill.
- KL-S046 FACT: a CNC trade is spared (KS L1748-1760), with its resting orders and GTT left as they are; NULL, NRML or unknown products are flattened with a CRITICAL alert (L1839-1844); a CO trade is closed only by cancelling its bracket, and refused with a CRITICAL alert when there is none (L1762-1838).
- KL-S047 FACT: for the other trades the flatten cancels the resting exits, reads the broker's net quantity for the symbol, summed over all products (PH L26-47; A04 PR-10), and sends one exit for that net under the trade's product intent; a failed read falls back to the local quantity and direction (PH L50-75). "Flat" at the broker marks the trade EXITING without an order (KS L1869-1875).
- KL-S048 INTERPRETATION: with two live trades in one symbol, each reads the same net: the first exit can still be unfilled when the second is computed, and the second then sends the full net again. Whether two live trades in one symbol can exist is bounded by the entry rules (A06, A09), not by this code. With a delivery row in the same symbol, the net contains it, so the intraday exit also sells shares that KL-S046 spares. HISTORICAL: `docs/audit/kill_drill_03aug2026.md` section 4 measured this case with a mocked adapter (an exit of 15 for an intraday position of 10) and recorded it as not fixed; the helper still sums every product (KL-S047).
- KL-S049 FACT: exits are a LIMIT at the last price less or plus `emergency_exit_buffer_pct` (0.01), or MARKET when no last price is available (KS L1366-1383, L1877-1890). An accepted order ID counts as success: the trade is marked EXITING and logged "exited successfully" (L1895-1902). The fill is not read, the order is not written to `orders`, no closure source is stored, and it is not given to the order monitor. The MARKET form carries no protection value (A04 OA-16).
- KL-S050 INTERPRETATION: "all N attempted position(s) flat", the worker's closing log (KS L1246-1249), means that N exits were accepted or found flat, not that they filled. An accepted LIMIT exit that does not fill leaves the position open and the trade EXITING, outside the flatten's own selection; the later path is the reconciler's stuck-EXITING check (A12).
- KL-S051 FACT: failed exits are retried after 5, 15 and then every 45 seconds, for at most 2 hours, reading the broker net again each time (KS L2015-2140); at the deadline a CRITICAL alert per trade is sent (KS L1478-1519, L2025-2040). Nothing in the loop reads market hours.
- KL-S052 FACT: after the local pass, a sweep reads the broker positions and exits every non-CNC, non-CO row whose symbol was not handled, whoever opened it, under its own product (KS L1911-2011). INTERPRETATION: a position that belongs to a trade already EXITING (for example, an MIS or EOD exit still working) is not in the local selection, so the sweep can send a second exit for it.
- KL-S053 FACT: a failure of the sweep's position read, or any other exception in the sweep, is one ERROR log line; no retry, no alert, and the report still counts the local pass only (KS L2012-2013). `get_positions` also turns an unexpected response into an empty list (A04 RD-05), which this code cannot tell from "no positions".
- KL-S054 FACT: the resting-exit cancel does not read the cancel result: a refused cancel that returns a result object is written CANCELLED locally (KS L1637-1660; A04 CS-01).

## 9. Texts in the module that differ from the code

- KL-S055 FACT: the header's KS11 and KS13 ("no cancel logic inside") carry a superseded note (KS L36-55); `_run_cancel`'s docstring still says "MARKET orders" and "retried infinitely" (L1077-1081), against KL-S049 and KL-S051; `hard_kill`'s docstring says "attempt to cancel open broker orders" (L694), against KL-S045; the usage example shows a cancel callback and says `is_active()` blocks "new entry orders" (L240-250).
- KL-S056 FACT: `_is_position_flat` (KS L1308-1343) has no caller in the module; the retry loop uses `determine_close_direction` (L2089-2093 says so).

## 10. UNKNOWN / NOT ESTABLISHED items of this file

- KL-U01: whether a persisted kill was ever unreadable at a start (KL-S009).
- KL-U02: whether an emergency soft kill was ever dropped while a scheduled one was active (KL-S015).
- KL-U03: whether a kill's persist ever failed (KL-S016 to KL-S018).
- KL-U04: whether a hard kill ever ran in production, and with what flatten result (KL-S040 to KL-S053). HISTORICAL: `docs/decisions/11_absolute_kill_ladder.md` section 4 counts no "HARD_KILL ACTIVATED" line in the logs of 29-Jun to 28-Jul-2026, and `docs/audit/kill_drill_03aug2026.md` section 2 says that HARD_KILL "has never fired" (03-Aug-2026).
- KL-U05: whether a pending entry ever filled after a hard kill (KL-S045).

## 11. Points for the AUDIT from this file (no classification)

- KL-P01: the fail-open load (KL-S009, KL-S010) against KS3.
- KL-P02: the first reason wins; the emergency reason and alert lost under a scheduled kill (KL-S014, KL-S015).
- KL-P03: persist-first makes the kill depend on the database that may have failed (KL-S016, KL-S017).
- KL-P04: no alert on HARD_KILL from the module (KL-S023).
- KL-P05: `resume` without conditions or ownership; the count and the running worker left as they are (KL-S028, KL-S029, KL-S034, KL-S035).
- KL-P06: the open-trade count's status set, EXITING out and CNC in (KL-S031).
- KL-P07: the breaker that is never reset (KL-S038).
- KL-P08: ENTRY orders not cancelled on HARD_KILL (KL-S045) against KS1, KS6 and Rule 13.
- KL-P09: "exited successfully" on acceptance; no order row (KL-S049, KL-S050).
- KL-P10: "fetch_failed" skips the sweep; a failed sweep is one ERROR line (KL-S043, KL-S053).
- KL-P11: zero-filled symbols excluded from the sweep (KL-S044); EXITING trades' positions included in it (KL-S052).
- KL-P12: texts that differ from the code; unused `_is_position_flat` (KL-S055, KL-S056); the fixed 15:15 literal (KL-S007).
- KL-P13: another process's change of the row is not seen, and is overwritten (KL-S012).
- KL-P14: the flatten's net quantity takes in a delivery row of the same symbol, against the rule that a HARD_KILL spares delivery (KL-S046, KL-S048; with A04 PR-10).
