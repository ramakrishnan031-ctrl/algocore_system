# A11 PART P2 — PROTECTION FAILURE, RETRIES AND EMERGENCY EXIT (STUDY DRAFT, Round 1, P2 writer)

Topic: A11 (position management, protection and trade exits), Phase 1. Part P2 of plan Revision 1, section D.
Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only). Project records at
1c164c94082b37d2eb473807416bcba953c5b878 (main). Writer: P2 writer helper. Date: 11-Dec-2026 (IST).
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
A10 records are leads only ("lead: A10 <ID>"); every fact is proved from the baseline with file:line.
No ISSUE / MATCH classification, no V2 design, no recommendation, no fix.

Conventions. Paths are at the baseline, relative to the legacy repository root. Abbreviations: TRM
orders/tgt_retry_manager.py; OP orders/order_placer.py; FEE orders/full_entry_engine.py; LIM
orders/order_protocol_limit.py; OM orders/order_manager.py; SS core/state_store.py; MW core/market_windows.py; KS
capital/kill_switch.py; CL core/config_loader.py; SYS config/system_config.yaml; ZA broker/zerodha_adapter.py; ORC
orders/order_reconciler.py. "L123" alone means a line of the file named at the head of that sub-section. A10 statements
are always written with their topic ("A10 P5-S009") and are leads only; this part's statements are P2-Snnn. Where a
statement compares code with a comment or docstring, the comparison is recorded as a fact or a point for the AUDIT, never
as ISSUE or MATCH.

## 1. The TGT-retry manager (construction and wiring, thread and schedule, selection, retry, backoff, exhaustion, flag writes, time rules, alerts, health)
STATUS: DONE (11-Dec-2026). Statements P2-S001 to P2-S046. File: TRM, 394 lines, 15 functions (plan annex 1).

### 1.1 Construction and wiring (A01: call sites only)
- P2-S001 [FACT] TRM defines one class, TGTRetryManager (TRM L50-394). __init__ (L53-98) takes keyword-only
  arguments: state_store, order_placer, notifier=None, kill_switch=None, logger=None, poll_interval_sec=30,
  max_attempts=5, backoff_base_sec=30, enabled=True, mode="LIVE", market_hours_guard=True, crash_alert_threshold=3,
  crash_realert_interval_sec=3600 (L53-69).
- P2-S002 [FACT] The constructor clamps poll_interval_sec, max_attempts and backoff_base_sec with max(1, int(...))
  (L78-80) and the two crash-alert values the same way (L90-91); enabled is coerced with bool() (L81); mode and
  market_hours_guard are stored as given (L82-83). It resolves the effect-telemetry counter "tgt_retry" (L76;
  core/effect_telemetry.py L102-115), and creates a threading.Event, an empty thread slot and a non-reentrant
  threading.Lock named _cycle_lock (L96-98). The constructor makes no database, broker or network call (L70-98).
- P2-S003 [FACT] main.py builds the one instance inside _main_locked (def at main.py L2193): tgt_cfg =
  app_config.system.tgt_retry (main.py L3143); TGTRetryManager(state_store=store, order_placer=order_placer,
  notifier=notifier, kill_switch=kill_switch, logger=get_logger("tgt_retry_manager"), poll_interval_sec,
  max_attempts, backoff_base_sec and enabled from tgt_cfg, mode=mode_label) (main.py L3144-3155). It passes no
  market_hours_guard, crash_alert_threshold or crash_realert_interval_sec, so the code defaults True, 3 and 3600 apply
  (TRM L66-68). The objects passed are built at main.py L2233 (StateStore), L2243 (KillSwitch), L2628
  (TelegramNotifier) and L3061 (OrderPlacer).
- P2-S004 [FACT] mode_label is str(args.mode or "live").upper() (main.py L2241, refreshed at L2645). The manager uses
  self._mode only inside alert titles (TRM L153, L206, L338, L368). TRM has no paper or live branch (L1-394); its
  docstring says "no paper/live special-casing here" (L31-32).
- P2-S005 [FACT] Start: main.py L3977 calls tgt_retry_manager.start() after signal_processor.start() (L3974),
  entry_gate.start() (L3975) and smart_tgt.start() (L3976). Stop: _shutdown (def main.py L1599; parameter L1613)
  calls tgt_retry_manager.stop() inside a try whose exception is logged as "tgt_retry_manager.stop error" (main.py
  L1756-1760); the shutdown call passes the instance at main.py L4265 (call L4252-4277). Health: main.py passes
  tgt_retry_manager.health_snapshot as tgt_retry_provider to start_healthcheck_server (main.py L4074-4082, at L4080).

### 1.2 Thread and schedule (H30)
- P2-S006 [FACT] start() (TRM L102-120): if not enabled it logs "tgt_retry_manager.disabled" and returns without a
  thread (L103-105); if a thread exists and is alive it returns (L106-107); otherwise it clears the stop event and
  starts a daemon threading.Thread named "tgt-retry-manager" with target _loop (L108-112), then logs
  "tgt_retry_manager.started" with the three schedule values (L113-120).
- P2-S007 [FACT] _loop (TRM L129-138) repeats while the stop event is not set: run_once(); an Exception goes to
  _record_cycle_failure (L134-135), otherwise _record_cycle_success runs (L136-137); then it waits on the stop event
  for poll_interval seconds (L138). The first cycle runs as soon as the thread starts (L130-133). Only Exception is
  caught (L134); a BaseException that is not an Exception would end the thread.
- P2-S008 [FACT] stop() (TRM L122-127) sets the stop event, joins the thread for at most 5.0 s if it is alive, and sets
  the thread slot to None whether or not the join finished.
- P2-S009 [INTERPRETATION] If stop() is called while a cycle is inside retry_tgt_for_trade (which makes broker calls,
  section 2) for longer than 5 s, stop() returns while the daemon thread is still finishing that cycle; the thread
  leaves at the next loop test (TRM L131), and as a daemon thread it does not hold the process open (L110). Whether
  this happened at runtime is UNKNOWN / NOT ESTABLISHED.
- P2-S010 [FACT] run_once (TRM L260-267) takes _cycle_lock without blocking; if the lock is held it returns [] at once
  (L262-263), and _loop counts that as a clean cycle (L136-137). The only non-test caller of run_once is _loop (TRM
  L133; a git grep of the non-test Python files found no other caller).

### 1.3 Per-cycle guards: kill switch and market hours (time rules; ledger L1-001 and L1-006)
- P2-S011 [FACT] When a kill switch was given, _run_once_locked first calls self._kill_switch.is_active() with no
  argument (TRM L273-276); True ends the cycle with an empty list (L276); an exception from the call is swallowed and the
  cycle continues ("fail-open", L277-278).
- P2-S012 [FACT] (A13 contract relied on; call only) KillSwitch.is_active(intent="entry") (KS L510) returns True for
  SOFT_KILL or HARD_KILL when the intent is "entry" or "any" (KS L519-520) and True only for HARD_KILL when the intent is
  "exit" (KS L521-522). The manager passes no intent, so the default "entry" applies and the cycle is skipped under
  SOFT_KILL as well as HARD_KILL.
- P2-S013 [INTERPRETATION] TRM's docstring says the manager "Skips while the kill switch is active (a flatten is in
  progress, not a target)" (TRM L29-30); the code also skips under SOFT_KILL, for which the kill switch's own docstring
  says "soft_kill allows exits" (KS L515). Recorded for the AUDIT; no classification.
- P2-S014 [FACT] The market-hours guard: now = now_ist() (TRM L282), which returns datetime.now(tz=IST), a tz-aware
  +05:30 value (core/time_authority.py L58-59, L94-99). When market_hours_guard is True and
  is_within_market_hours(now.time(), DEFAULT_MARKET_OPEN, DEFAULT_MARKET_CLOSE) is False, the cycle returns an empty
  list (TRM L287-290). The manager imports only these three names from MW (TRM L41-45).
- P2-S015 [FACT] is_within_market_hours (MW L263-266) returns open_t <= now_t <= close_t: a time-of-day comparison with
  both bounds inclusive; DEFAULT_MARKET_OPEN is time(9, 15) and DEFAULT_MARKET_CLOSE is time(15, 30) (MW L25-26). The
  manager passes the time of day of an IST-aware datetime (now.time()), so the wall-clock value compared is IST.
- P2-S016 [FACT] The shared derivation, MarketWindows.is_market_open (MW L132-141), returns False on a weekend or a
  configured holiday (is_trading_holiday, MW L93-106), uses a special session's times for that date (MW L75-91, L139)
  and tests market_open <= t < market_close (MW L141). main.py builds the shared instance from the configured
  trading_hours, holidays and special sessions (main.py L2317-2329). The TGT-retry manager is given no MarketWindows
  instance (main.py L3144-3155) and does not import the class (TRM L41-45).
- P2-S017 [FACT] Differences of the manager's rule from the shared derivation, from the code: (a) no weekend or holiday
  test: on a Saturday, a Sunday or a configured holiday, a cycle between 09:15:00 and 15:30:00 IST passes the guard
  (TRM L287-290; MW L263-266); (b) no special-session substitution: a special session outside 09:15-15:30 is outside
  the manager's window (SYS L116-121 holds only a commented example, so no special session is committed); (c) the close
  bound is inclusive, so only the instant 15:30:00.000000 differs from is_market_open's half-open interval; (d) the
  bounds are the module constants, not the configured trading_hours.market_open and market_close (committed "09:15"
  and "15:30", SYS L103-104; loader defaults "09:15" and "15:30", CL L92-93): at the committed values the bounds are
  equal, and a changed trading_hours setting would not reach the manager.
- P2-S018 [FACT] Outside the window the loop neither stops nor sleeps longer: the cycle returns [] (TRM L290), _loop
  counts it as a clean cycle (L136-137) and waits one poll interval (L138). Outside the window no candidate is read, no
  attempt is made or counted and no flag is written (L287-293).
- P2-S019 [INTERPRETATION] The backoff clock (tgt_last_retry_at) keeps running outside the window, so a candidate that
  becomes due after 15:30 is attempted at the first cycle after 09:15 on the next day on which the process runs, if its
  trade is still OPEN or PARTIAL then (TRM L248-258, L306; SS L1695-1696). Whether the process runs across days or on
  non-trading days is UNKNOWN / NOT ESTABLISHED (A01 runtime).
- P2-S020 [FACT] (ledger L1-006) The TGT-retry manager is not a caller of the MarketWindows class: it calls the module
  function is_within_market_hours with the time of day of now_ist(), an IST-aware value (P2-S014). No other P2 code
  calls MarketWindows or is_within_market_hours: in OP the only use is the entry cut-off check in A10's place path
  (OP L1076-1077, which passes now_ist()), outside P2's functions; LIM and FEE have none (grep of the three files).

### 1.4 Candidate selection (A03: reads and predicates)
- P2-S021 [FACT] The candidate read is self._store.get_tgt_retry_candidates() (TRM L293): SELECT trade_id, symbol,
  tgt_retry_count, tgt_last_retry_at FROM trades WHERE needs_tgt_retry = 1 AND status IN ('OPEN', 'PARTIAL') ORDER BY
  tgt_last_retry_at (SS L1687-1699). There is no filter on date, product, protocol, broker state or kill state.
- P2-S022 [FACT] An exception from the candidate read is caught, logged as ERROR "tgt_retry_manager.candidate_query_failed"
  and the cycle returns [] (TRM L292-299). No exception then reaches _loop, so _record_cycle_success runs, resets the
  consecutive-failure count and stamps last_clean_cycle_at (L136-137, L160-162): a persistent read failure gives one
  ERROR log per cycle, no crash-loop alert, and health_snapshot keeps reporting "running" (L222-231).
- P2-S023 [FACT] For each candidate, in the order read: trade_id, symbol, retry_count = int(tgt_retry_count or 0) and
  last_retry_at = tgt_last_retry_at (TRM L301-305); the due test _is_due(retry_count, last_retry_at, now) (L306) uses
  the single now read at the start of the cycle (L282) for every candidate.
- P2-S024 [FACT] The flag is set by StateStore.mark_needs_tgt_retry: UPDATE trades SET needs_tgt_retry = 1,
  tgt_retry_count = 0, tgt_last_retry_at = now, updated_at = now WHERE trade_id = ? (SS L1639-1656). Its callers are
  (a) OP._persist_sl_only_protected after the SL-only position is persisted (OP L2614-2629; P1's FH-13; a failure is
  logged as WARNING "order_placer.tgt_retry_flag_failed" and the path continues, OP L2625-2629), and (b) A12's
  reconciler recovery step "Owe a TGT -> flag TGTRetryManager" (ORC L4458-4463; A12; pointer only). The manager never
  sets the flag: its only flag writes are clear_needs_tgt_retry (TRM L330, L348, L358) and bump_tgt_retry (L356).

### 1.5 What is retried, and the backoff (E19)
- P2-S025 [FACT] _backoff_for(retry_count) returns backoff_base * 2 ** max(0, int(retry_count)) (TRM L244-246).
  _is_due returns True when last_retry_at is empty or None (L251-252) or cannot be parsed by datetime.fromisoformat
  (ValueError or TypeError, L253-256); otherwise it returns (now - last).total_seconds() >= _backoff_for(retry_count)
  (L257-258). The subtraction at L257 is outside the try.
- P2-S026 [FACT] Both writers of tgt_last_retry_at store datetime.now(_IST).isoformat(), which carries the +05:30 offset
  (SS L67, L70-74, L1650 with L1654, L1676 with L1679), and now is tz-aware (TRM L282), so L257 subtracts two aware
  datetimes. A naive stored value would raise TypeError at L257, which nothing in _run_once_locked catches; the cycle
  would end through _loop's handler (L134-135). A git grep of the non-test code found no other writer of
  tgt_last_retry_at (SS L1650, L1676 only; the schema column is TEXT, NULL by default, core/schema.sql L200).
- P2-S027 [FACT] Schedule at the committed values (backoff_base_sec 30, max_attempts 5, poll_interval_sec 30; SYS
  L486-490): the flag stamps tgt_last_retry_at = now with count 0 (SS L1649-1650), so attempt 1 is due 30 s after the
  flag (30 * 2**0); each counted attempt stamps now and the new count n (SS L1673-1679), so attempt n+1 is due 30 * 2**n
  s after attempt n: 60, 120, 240 and 480 s; the fifth counted attempt makes the count 5 and gives up (TRM L356-358).
  The waits derived from the code are 30, 60, 120, 240 and 480 s; the texts state "30/60/120/240/480" (TRM L26-27; CL
  L1938; SYS L490). Real attempt times are rounded up to the 30 s poll (TRM L138) and depend on cycle duration, which
  is UNKNOWN / NOT ESTABLISHED.
- P2-S028 [FACT] The retried action: for a due candidate the manager increments the telemetry counter (TRM L312;
  EffectCounter.inc only adds 1 to an int slot, core/effect_telemetry.py L84-87) and calls
  self._placer.retry_tgt_for_trade(trade_id) (TRM L313), that is OP.retry_tgt_for_trade (section 2). Any exception
  from the call is logged as ERROR "tgt_retry_manager.retry_raised" with the traceback and becomes the outcome "failed"
  (L314-320). The outcome is appended and passed to _apply_outcome with the count read at selection (L321-322).
- P2-S029 [FACT] The manager passes only trade_id. Every placement guard (trade status, SL standing, an existing TGT,
  the band, the price) is inside retry_tgt_for_trade (section 2). The manager's own guards are the kill switch, the
  market-hours window, the candidate predicate and the due test (TRM L273-307); it has no guard of its own on the
  trade's protocol, product, quantity, broker position or order state.

### 1.6 Outcomes, exhaustion and the flag writes (E19; ledger L1-020, L1-090)
- P2-S030 [FACT] _apply_outcome (TRM L326-383), outcome "placed": clear_needs_tgt_retry(trade_id) (L330), INFO log
  "tgt_retry_manager.placed" with attempts = prior_count + 1 (L331-335) and an INFO notification "TGT placed on retry"
  (L336-343).
- P2-S031 [FACT] Outcomes "skipped_closed", "skipped_no_sl" and "skipped_has_tgt": clear_needs_tgt_retry (L348) and an
  INFO log "tgt_retry_manager.cleared" (L349-352); no notification. The comment above says "(DEBUG only)" (L347) and
  the call is self._log.info (L349).
- P2-S032 [FACT] Every other outcome string (the comment names "failed" and "skipped_unplaceable", L355): new_count =
  bump_tgt_retry(trade_id) (L356); if new_count >= max_attempts: clear_needs_tgt_retry (L358), WARNING log
  "tgt_retry_manager.gave_up" (L359-365) and a WARNING notification "TGT retry gave up ... position remains
  SL-protected (exits via SL or EOD square-off)" (L366-374); otherwise an INFO log "tgt_retry_manager.attempt_failed"
  with next_backoff_sec (L376-383).
- P2-S033 [FACT] Exhaustion: after the give-up the flag is 0 and the count is kept (clear_needs_tgt_retry sets only
  needs_tgt_retry and updated_at, SS L1658-1666), so the candidate read no longer selects the trade (SS L1695). Nothing
  in the manager re-arms it; only another mark_needs_tgt_retry call (P2-S024) does, and that resets the count to 0 (SS
  L1649). At give-up the manager takes no other action: no exit, no kill-switch call, no SL change (TRM L356-374). The
  position keeps whatever SL leg stands; the manager does not check it.
- P2-S034 [FACT] (ledger L1-020) The store writes reached from TRM L330-358: clear_needs_tgt_retry is UPDATE trades SET
  needs_tgt_retry = 0, updated_at = ? WHERE trade_id = ? (SS L1662-1665); bump_tgt_retry is UPDATE trades SET
  tgt_retry_count = tgt_retry_count + 1, tgt_last_retry_at = ?, updated_at = ? WHERE trade_id = ?, then SELECT
  tgt_retry_count (SS L1671-1685; it returns 0 when no row exists). Neither has a status predicate or a
  needs_tgt_retry predicate; each sets updated_at to the current IST time; each runs in its own store transaction (SS
  L1661, L1671).
- P2-S035 [FACT] The only status filter on this path is the candidate SELECT at the start of the cycle (SS L1696).
  Between that read and the write, retry_tgt_for_trade runs (TRM L313), and other threads can change the trade's status
  (the exit-retry, hard-kill and emergency paths write EXITING, sections 3 to 5; P4's exit-fill path closes the trade).
  A write at TRM L330, L348, L356 or L358 then lands on the row whatever its status is at that moment, EXITING or
  CLOSED included. The outcome "skipped_closed" is returned when the re-read trade row is missing, when its status is
  not OPEN or PARTIAL (OP L2679-2681), or when its qty_filled is 0 or less (OP L2683-2685); in the second case the clear
  at TRM L348 writes a row whose status is no longer OPEN or PARTIAL and moves its updated_at; in the first case the
  UPDATE matches no row (SS L1663).
- P2-S036 [FACT] (A12 and A03 pointer) The stuck-EXITING reader selects trades WHERE t.status = 'EXITING' AND
  t.updated_at <= cutoff (SS L1468-1508, predicate at L1503-1504), called from ORC _check_stuck_exiting (ORC L1500, call
  at L1527); its docstring calls updated_at "the moment they entered EXITING" (SS L1470-1471).
- P2-S037 [INTERPRETATION] A TGT-retry write that lands on an EXITING row (P2-S035) moves updated_at forward, so the
  EXITING age measured by that reader restarts at the write and the reader's cutoff is reached later. Static evidence
  only; whether it happened is UNKNOWN / NOT ESTABLISHED.
- P2-S038 [FACT] (ledger L1-090) The manager writes only the trade_ids that the same cycle's SELECT returned, and the
  SELECT requires OPEN or PARTIAL at that moment (P2-S021): a row already CLOSED before a cycle's SELECT is not
  selected and not written by the manager. A trade that stays OPEN or PARTIAL across days with the flag set is
  selected on the later day and its updated_at moves on that day (it is not a closed row at selection).
- P2-S039 [INTERPRETATION] (ledger L1-090) A manager write on a CLOSED row needs the close to happen between the SELECT
  and the write of the same cycle (P2-S035). A cycle starts only inside 09:15-15:30 IST (P2-S014), and the manager puts
  no time limit on a cycle (TRM L260-324 has no timeout), so a write on a later IST date than the close would need one
  cycle to run past midnight: the code does not show it, and whether it can happen is UNKNOWN / NOT ESTABLISHED.

### 1.7 Errors inside the cycle, alerts and health (H32)
- P2-S040 [FACT] _apply_outcome is called outside the per-trade try (TRM L309-322). An exception from
  clear_needs_tgt_retry or bump_tgt_retry ends the cycle (later candidates are not processed in that cycle), releases
  _cycle_lock in run_once's finally (L266-267) and is counted by _loop as a cycle failure (L134-135).
- P2-S041 [INTERPRETATION] If bump_tgt_retry raises after an attempt was dispatched, that attempt is not counted and
  tgt_last_retry_at is not moved, so the trade stays due and is attempted again at the next cycle, 30 s later (TRM
  L248-258, L356; P2-S027); three such cycles in a row reach the crash-alert threshold (P2-S042).
- P2-S042 [FACT] _record_cycle_failure (TRM L164-181) increments _consecutive_failures, logs ERROR
  "tgt_retry_manager.cycle_error" with the traceback (L168-176), and calls _fire_crash_alert when the count is at least
  crash_alert_threshold (3) and _crash_alert_due() is True (L177-181). _crash_alert_due is True when no alert has been
  sent (L186-187), or when at least crash_realert_interval_sec (3600 s) has passed since the last one (L188-192; an
  exception there returns True, L190-191). _fire_crash_alert stamps the time, logs CRITICAL "tgt_retry_manager.crash_loop"
  and sends a CRITICAL notification "TGT retry manager crash-looping ... The TGT safety net is DOWN" (L194-214).
- P2-S043 [FACT] _record_cycle_success (TRM L142-162): if the count had reached the threshold it logs WARNING
  "tgt_retry_manager.recovered" and sends an INFO notification (L146-159); it then sets the count to 0, clears the last
  alert time and stamps last_clean_cycle_at = now_ist() (L160-162). Every early return counts as clean: the busy lock
  (L263), an active kill switch (L276), outside the window (L290) and a failed candidate read (L299).
- P2-S044 [FACT] _notify (TRM L385-394) does nothing when notifier is None; otherwise it calls notifier.send(severity,
  title, body, source_module="tgt_retry_manager") on the manager thread, inside the cycle, and logs any exception as
  ERROR "tgt_retry_manager.notify_failed" and swallows it. Notifications are sent for "placed" (INFO, L336), "gave up"
  (WARNING, L366), "crash-looping" (CRITICAL, L204) and "recovered" (INFO, L151); none for a single failed attempt
  (INFO log only, L376-383) or a cleared flag (L349-352).
- P2-S045 [FACT] health_snapshot (TRM L216-240): disabled gives ok True, state "disabled"; enabled with no live thread
  gives ok False, "dead"; a count at or above the threshold gives ok False, "crash_loop"; otherwise ok True, "running";
  it adds consecutive_failures and last_clean_cycle_at. It reads _enabled, _thread, _consecutive_failures and
  _last_clean_cycle_at without a lock (L221-239), from the caller's thread. The health server (boundary;
  scripts/healthcheck_server.py L99-104) stores it as checks["tgt_retry"] and overall_ok is the AND of every check's
  "ok" (scripts/healthcheck_server.py L120).
- P2-S046 [INTERPRETATION] Because a failed candidate read is a "clean" cycle (P2-S022, P2-S043), the crash-loop alert
  and the health state cover exceptions that escape run_once (for example a store write in _apply_outcome, P2-S040, or
  L257) but not a persistent failure of the candidate read itself, which shows only as ERROR logs. Recorded for the
  AUDIT.

## 2. The TGT-only re-placement chain
STATUS: IN PROGRESS

## 3. The exit-retry mechanism (state, registration, tick callback, retry, LTP-validation errors, verification at L3763)
STATUS: IN PROGRESS

## 4. Protection failure: the hard-kill path, marking the trade exiting, cancelling resting exits
STATUS: IN PROGRESS

## 5. The emergency market exit (quantity, price, order, writes, failures)
STATUS: IN PROGRESS

## 6. Cancels in the failure and retry paths (FH-17, P2 side)
STATUS: IN PROGRESS

## 7. Duplicate-action and ordering guards inside P2's code (E20)
STATUS: IN PROGRESS

## 8. FH-35 as used, and the configuration keys read (H29)
STATUS: IN PROGRESS

## 9. Locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11)
STATUS: IN PROGRESS

## 10. The cited-only row FH-36 (pointers; any fact relied on, proved)
STATUS: IN PROGRESS

## 11. Inherited items, M1 records and the M2 pointer (ID -> statements)
STATUS: IN PROGRESS

## 12. UNKNOWNs (H34) and points for the AUDIT
STATUS: IN PROGRESS

## 13. Boundary pointers met and scope questions
STATUS: IN PROGRESS
