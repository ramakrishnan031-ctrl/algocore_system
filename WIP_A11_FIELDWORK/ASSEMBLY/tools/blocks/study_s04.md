## 4. Protection failure, retries and the emergency exit (P2)

Part P2 studies the TGT-retry manager (`orders/tgt_retry_manager.py`), the TGT-only re-placement chain, the exit-retry mechanism, the hard-kill helper, the EXITING mark, the cancel of resting exits and the emergency market exit in A10's files (rows FH-17 to FH-29 of ledger table L3, P2 side), with FH-36 cited only (evidence file `evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md`, EV-P2).

### 4.1 The TGT-retry manager (construction, thread, guards, selection, retry, outcomes, errors)

- FACT: one class, TGTRetryManager, built once in `main.py` from `system.tgt_retry`, started at main.py L3977 after the signal processor, the entry gate and the smart target (P2-S001 to P2-S005). Its daemon thread runs `run_once` every poll interval; `stop()` joins for at most 5 s; `run_once` skips a cycle while another holds `_cycle_lock` (P2-S006 to P2-S008, P2-S010). INTERPRETATION: a stop during a long broker call can return with the cycle still running (P2-S009).
- FACT: each cycle first asks the kill switch `is_active()` with no argument, which returns True for SOFT_KILL and HARD_KILL for the entry intent, and ends the cycle (P2-S011, P2-S012; INTERPRETATION against the docstring, P2-S013). The market-hours guard is the module function `is_within_market_hours`, an inclusive time-of-day test with no weekend or holiday test, unlike `MarketWindows.is_market_open`; outside the window the cycle returns and the backoff clock keeps running (P2-S014 to P2-S020; ledger L1-001, L1-006).
- FACT: candidates are the trades with `needs_tgt_retry = 1` and status OPEN or PARTIAL; a read failure ends the cycle as a clean one; the flag is set by `mark_needs_tgt_retry` (P2-S021 to P2-S024). The backoff is `backoff_base * 2 ** retry_count`; the schedule at the committed values is at P2-S027 (as corrected); the manager passes only the trade id, and every placement guard is inside `retry_tgt_for_trade` (P2-S025 to P2-S029).
- FACT: "placed" and the three "skipped_*" outcomes clear the flag; any other outcome bumps the count, and at `max_attempts` the manager gives up with the flag cleared and the count kept (P2-S030 to P2-S033). The flag writes filter by trade id only; the one status filter is the cycle's SELECT; a write that lands on an EXITING row moves `updated_at` and restarts the stuck-EXITING age (P2-S034 to P2-S039; ledger L1-020, L1-090).
- FACT and INTERPRETATION: `_apply_outcome` runs outside the per-trade try; cycle failures are counted, alerted at a threshold and reported by `health_snapshot`, which does not see a failed candidate read (P2-S040 to P2-S046).

### 4.2 The TGT-only re-placement chain (FH-18 to FH-20)

- FACT: `retry_tgt_for_trade(trade_id) -> str` is called by the TGT-retry manager and by the exit-retry path; it re-reads the trade and returns "skipped_closed", "skipped_no_sl" or "skipped_has_tgt" by its guards; "SL standing" is read from the local orders table only; it makes no kill-switch, market-hours or protocol check and holds no lock across its guards (P2-S047 to P2-S052).
- FACT: side, intent and price come from the trades row; the target is recomputed with `calc_tgt_price` from the stored entry, stop and ratio (FH-36, cited only; P2-S053 to P2-S055).
- FACT: OP calls `FEE.place_deferred_tgt_only`, which passes everything to `LIM.place_tgt_only`; LIM clamps into the band only when band data exists, places one LIMIT TGT and catches only BrokerError (P2-S056 to P2-S066, with P2-S060 and P2-S064 as corrected). INTERPRETATION: the "single chokepoint" wrong-side test that OP's comment relies on runs only when the quote returns band data (P2-S061, P2-S062). FACT, INTERPRETATION and UNKNOWN: the TGT-only route bypasses FEE's DELIVERY gate (P2-M02).
- FACT: after placement the outcome strings, the product resolver (outside any try), the orders row and the fill-map row with protocol "LIMIT_TRIPLE" are at P2-S067 to P2-S074; INTERPRETATION: a raise from `resolve` would leave a placed TGT unrecorded (P2-S070).
- FACT (C10): re-placement on this chain is a new TGT LIMIT order at a recomputed price (P2-S075).

### 4.3 The exit-retry mechanism (FH-21 to FH-25)

- FACT: the exit-retry state is an in-memory dict per OrderPlacer with a 180 s TTL constant (P2-S076 to P2-S079). Only LTP-validation errors (by message text and one code) enter it; SLUnplaceableError does not (P2-S080 to P2-S082).
- FACT: `_add_to_exit_retry` queues the trade and subscribes the symbol only when a live feed and an instrument cache are wired; `get_by_symbol` never returns None, so the "not in cache" branch cannot run and a missing symbol raises inside the tick callback for every pending entry (P2-S083 to P2-S087; ledger L2-01). The subscription and the dormancy counter are at P2-S088, P2-S089 (L2-09). The callback is registered once per instance through a flag; INTERPRETATION: the weak-reference test cannot detect a second registration of the same bound method, and a double registration would call it twice per batch (P2-S090 to P2-S093, P2-S093 as corrected; L2-08, L1-100).
- FACT: the tick callback runs on the feed's consumer thread, maps tokens under the lock, uses the queued prices (the tick only triggers) and has no exception handling (P2-S094 to P2-S098).
- FACT: the retry drops a stale entry after 180 s, re-reads the trade, defers to `retry_tgt_for_trade` when an SL row stands, and otherwise re-places both legs; an LTP-validation error re-queues up to three attempts, then CRITICAL, emergency exit and hard kill; any other exception goes straight to the emergency exit and the hard kill (P2-S099 to P2-S106, P2-S103 as corrected; P2-M04). FACT and HISTORICAL: the docstrings' "soft_kill" against the hard kill fired, and OP-NS5's record of the decision to keep the hard kill (P2-S107, P2-S108; ledger L1-096).
- FACT: on success a GTT result is finalized; with no product resolver the placed legs stay unrecorded; persistence failures cancel both legs and fire the hard kill; the success path does not test `tgt_placed`, so an SL-only result ends with the live SL cancelled and the hard kill fired (P2-S109 to P2-S116; INTERPRETATION P2-S115). The two store reads are outside any try (P2-M01). The verification call at OP L3763 is at P2-S117, with its history at P2-S118.

### 4.4 The hard kill, the EXITING mark and the resting-exit cancel (FH-26 to FH-28)

- FACT: `_fire_hard_kill_for_unprotected_position` calls A13's `hard_kill`, or logs CRITICAL when no kill switch is wired; its 13 callers are all in OP; the kill switch's flatten acts on OPEN, PARTIAL and PENDING_FILL trades (P2-S119 to P2-S122). It is fired after the emergency exit returns, whatever it returned (P2-S123); P2's exit paths do not consult the kill switch, so INTERPRETATION another trade's retry or emergency exit can still place orders after HARD_KILL (P2-S124 to P2-S126).
- FACT: `_mark_trade_exiting` writes EXITING without a from-status filter, subject to A03's terminal-status trigger; its callers are the emergency exit only, after the order is accepted or when the broker reports flat (P2-S127 to P2-S130).
- FACT: `_cancel_trade_resting_exits` selects SL and TGT rows not in four statuses (omitting REJECTED) and is called only by the emergency exit, which ignores the outcome (P2-S131 to P2-S133).

### 4.5 The emergency market exit

- FACT: `_emergency_market_exit` cancels resting exits, reads the broker position, prices and places one order, marks EXITING, persists and tracks an "EOD" leg and alerts; it makes no kill-switch call, no trade re-read and keeps no in-flight marker (P2-S134 to P2-S136).
- FACT (quantity; ledger L2-02, L2-03): A04's `determine_close_direction` decides side and quantity from the broker's net position, falling back to the caller's quantity when the read fails (P2-S137 to P2-S142, with P2-S140 and P2-S141 as corrected; INTERPRETATION at P2-S139 and P2-S141).
- FACT (price; ledger L1-011, L1-045, L1-084): a positive LTP gives a marketable LIMIT through A09's helper on OP's tick, else MARKET at 0.0; the helper call is outside any try and its result is not checked (P2-S143 to P2-S149, P2-S149 as corrected).
- FACT: any exception from `place_order` is a failed order and the method returns False; the MARKET branch carries no market-protection argument (P2-S150 to P2-S152; R-09).
- FACT: after acceptance: EXITING, the orders row and fill-map row with leg "EOD" (mapped to EOD_SQUAREOFF), tracking with expected price 0.0 on the MARKET branch, and a CRITICAL alert; it releases no capital and closes no trade (P2-S153 to P2-S158).

### 4.6 Cancels in the failure and retry paths (FH-17, P2 side)

- FACT: the helper reaches the engine's adapter (one shared adapter on the committed wiring), cancels with variety "regular" and reports nothing; P2's four calls, the ids passed and the consequences are at P2-S159 to P2-S169 (INTERPRETATION at P2-S164, P2-S166, P2-S167).

### 4.7 Duplicate-action and ordering guards (E20)

- FACT: where P2's code runs (P2-S170); the guards present (P2-S171); the guards absent, with the duplicate-TGT, duplicate-SL and emergency-exit windows they leave (P2-S172 to P2-S175, INTERPRETATION at P2-S173 to P2-S175); the broker action comes before the local record in each P2 path (P2-S176). What survives a restart, and the queued exit retry lost at a restart (P2-S177, P2-S178).

### 4.8 FH-35 as used, and the configuration keys read (H29)

- FACT: `_TERMINAL_ORDER_STATUSES` is read once in P2's code; the leg and product maps and the manager references are not used (P2-S179 to P2-S182). The `tgt_retry` keys, their readers, code defaults and committed values are at P2-S183, P2-S184; production values are UNKNOWN / NOT ESTABLISHED (P2-S185). The emergency exit takes the configured buffer (P2-S186; ledger L1-011).

### 4.9 Threads, locks, restart, errors and precision (H30 to H32; C11)

- FACT: the manager's thread, the feed's consumer thread and the callback registration (P2-S187 to P2-S189); INTERPRETATION: the exit retry has no timer and fires only on a tick (P2-S188). The locks taken; no lock spans a whole action on a trade (P2-S190, P2-S191). Restart: P2-S192.
- FACT: what each path catches and what escapes (P2-S193, as corrected); the notifications sent (P2-S194); the rate limiter's other exceptions (P2-M05).
- FACT: precision and invalid values: the unrounded target, a non-positive SHORT target, the emergency price, quantities, non-finite values and time values (P2-S195 to P2-S201; INTERPRETATION at P2-S200).

### 4.10 The cited-only row FH-36

- FACT: P2's carve-out calls and the facts relied on (P2-S202 to P2-S204, P2-S203 as corrected).

### 4.11 Inherited items, M1 records and the M2 pointer (P2 side)

- FACT: P2 answers eleven primary L1 and L2 items and adds its side of five more, six M1 records and the M2 pointer A04 OA-07, whose one added fact is P2-S205 (section 15; handoffs file).

### 4.12 UNKNOWNs and points for the AUDIT

- P2-S206, P2-S207 (UNKNOWN / NOT ESTABLISHED) and P2-S208 (points for the AUDIT) are carried in sections 17 and 18.

### 4.13 Boundary pointers and scope questions

- P2-S209 and P2-S210 are carried in sections 14 and 19.
