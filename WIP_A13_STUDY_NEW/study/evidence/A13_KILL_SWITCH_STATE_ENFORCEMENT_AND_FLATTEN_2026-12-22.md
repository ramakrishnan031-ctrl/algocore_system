# A13 evidence: the kill switch itself — states, storage, enforcement, flatten and clearing

**Status:** DRAFT — evidence for the A13 STUDY, first version; not yet checked by the two independent helpers (D-65) and not yet reviewed by ChatGPT.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from static reading of the fixed baseline after the A13 opening gate (D-65; the A13 STUDY, section 1.4).
**Purpose and scope:** The facts, with file and line references, of `capital/kill_switch.py` in full: the three states, the stored row, what is read back at a start, the reading API and every place that asks it, the raising API, the HARD_KILL flatten, the four ways a kill is cleared, the alerts and events it produces, and its locks. Statement IDs KW-S001 onward. Who raises a kill is in `A13_TRIGGERS_CALLBACKS_AND_CIRCUIT_BREAKERS_2026-12-22.md` (TB-S); the halt, resume, restart and recovery steps are in `A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md` (RR-S).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed, awk and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A13 STUDY (`A13_STUDY_2026-12-22.md`); the other A13 evidence files; the Decision Register, D-07, D-21 and D-65; the Master System Investigation Index, entry A13; the approved A01 to A12 records (cited by ID).

## 0. Conventions

- File abbreviations: KS `capital/kill_switch.py`; MAIN `main.py`; SU `utils/startup_checks.py`; RSH `deploy/resume.sh`; CKS `scripts/clear_kill_switch.py`; PH `broker/position_helpers.py`; CON `core/constants.py`; EVT `core/events.py`; EXC `core/exceptions.py`; SS `core/state_store.py`; SCH `core/schema.sql`; CFG `config/system_config.yaml`; ZA `broker/zerodha_adapter.py`; RL `broker/rate_limiter.py`; OP `orders/order_placer.py`; ORC `orders/order_reconciler.py`; EOD `orders/eod_squareoff.py`; TRM `orders/tgt_retry_manager.py`; SP `signals/signal_processor.py`; WHR `signals/webhook_receiver.py`; RE `capital/risk_engine.py`; SM `scripts/system_manager.py`. "L" is a line of the file named; all lines are at `970aabf3`.
- Labels: FACT (read in the code), INTERPRETATION (a reading of facts, with its basis), UNKNOWN / NOT ESTABLISHED, HISTORICAL (a legacy comment's or document's claim about the past). What the code does when a path is reached is never given as proof that the path ran (Document 06, section 4.2).
- KS is A13's own file. Every other file is read at the interface only; its owner keeps it (the A13 STUDY, section 1.2).

## 1. The three states and where they are kept (Q1)

- KW-S001 FACT: `KillState` has three values, `INACTIVE`, `SOFT_KILL` and `HARD_KILL` (KS L175-179). There is no separate "paused", "halted" or "degraded" state: the start scenario `HALT` (SU L243-286) is a decision made from these values at a start, not a stored state (RR-S010).
- KW-S002 FACT: the running value lives in five fields of one `KillSwitch` object: state, reason, time, who raised it, and the API-failure count (KS L286-291). The comment calls the memory "authoritative after construction" (KS L286). One lock, an `RLock`, guards them (KS L284).
- KW-S003 FACT: the stored value is one row, `id = 1`, of the table `kill_switch_state` (state, reason, `triggered_at`, `triggered_by`; SCH L565-572); the column `id` allows only 1 and the column `state` only the three names (SCH L566-568). KS writes it with `INSERT OR REPLACE` (KS L963-971), so each change overwrites the one before; no history of earlier kills is kept in this table.
- KW-S004 FACT: a second, separate state describes the flatten that a HARD_KILL starts: `IDLE`, `RUNNING`, `DRAINING`, `COMPLETE` (KS L182-198, L308-310). It is in memory only; nothing stores it (KS L1188, L1258, L1294, L1305 are its only writes after construction).
- KW-S005 FACT: also in memory only: the API-failure count (KS L291), the time of the last "exit failed" alert per trade (KS L295) and the time of the last IP-allowlist alert (KS L299). A new process starts all three empty (RR-S030).
- KW-S006 FACT: the only production code that writes the table is KS `_persist_state` (search of every tracked `.py` file outside the test folders for an insert, replace, update or delete on `kill_switch_state`); `scripts/check_vm_state.py` L5 describes a former raw reset that was removed.
- KW-S007 FACT: production code constructs the class in three places: the trading process (MAIN L2243-2251), the clear script (CKS L57) and the evening report script (SM L955). The last two are separate processes with their own `EventBus()` and without notifier or adapter; what they change is the stored row only. The trading process never reads the row again after its own construction (KS L313 is the only call of `_load_state_from_store`), so a change made by another process while it runs is not seen by it.

## 2. Writing and reading the stored row (Q4, Q19)

- KW-S010 FACT: persist first: `soft_kill`, `hard_kill`, `resume` and both automatic clears write the row before they change the memory (KS L590-596, L727-733, L778-783, L349-353, L416-420). `_persist_state` does not catch a write failure (KS L934-1002, docstring "Raises on state_store failure"), so a failed write ends the call with the exception and leaves the memory as it was.
- KW-S011 FACT: consequence for `hard_kill`: the write (KS L727) comes before the flatten call (KS L753), so when the write fails, no state changes and no flatten is started; the exception goes to the caller. For `soft_kill` the entries stay unblocked in that case.
- KW-S012 FACT: the write waits for a locked database for up to 30 seconds (`busy_timeout`, SS L112) while the kill-switch lock is held; the docstring says so, and a WARNING is logged when it took 1.0 second or more (KS L136, L945-957, L982-996). During that time `is_active()` waits for the same lock (KS L518).
- KW-S013 FACT: at construction the row is read once (KS L1004-1047). A state other than `INACTIVE` is taken over with its reason, its actor and its time, and one CRITICAL line is logged (KS L1034-1047).
- KW-S014 FACT: four inputs end as `INACTIVE` or as a kill without a date: a read error is logged as ERROR and starts `INACTIVE` (KS L1015-1020); no row starts `INACTIVE` without a log line (KS L1022-1023); an unknown state name is logged as ERROR and starts `INACTIVE` (KS L1025-1032); an unreadable `triggered_at` keeps the kill with the time `None` and logs nothing about the time (KS L1038-1041).
- KW-S015 INTERPRETATION (from KW-S014 and KW-S007): after a read error at a start the process trades as if no kill existed while the stored row may still hold one; nothing at run time compares the two. A kill without a readable time is never cleared by the start-of-day clear (KW-S064) and stays until an operator clears it (RR-S013).
- KW-S016 FACT: the same loader serves the clear script: after a read error it reports "already INACTIVE" and returns 0 (CKS L57-63), and `resume.sh` then starts the service (RSH L30-38).

## 3. Reading API and the places that ask it (Q3)

- KW-S020 FACT: `is_active(intent)` returns True for "entry" and "any" in both kill states and for "exit" only in HARD_KILL; any other word raises `ValueError` (KS L510-526). The default is "entry". `current_state()`, `status()` and `get_kill_info()` return the state and the four stored fields (KS L528-557).
- KW-S021 FACT: entry checks, in the order a signal meets them: the webhook answers 403 for an intraday scanner (WHR L566-568); the signal processor rejects at pre-flight (SP L906-907) and again before placement (SP L1389) and on its other routes (SP L2038, L2206, L2397, L2519); the risk engine rejects with check 1, `KILL_SWITCH` (RE L366-369, L516-519); the order placer checks before it places (OP L1050-1058) and again just before each submit attempt (OP L1335-1343). Each refusal applies to SOFT_KILL and HARD_KILL alike.
- KW-S022 FACT: an end-of-day scanner's alert is routed away before the webhook's kill check (WHR L562-564), so it is accepted under a kill; it goes to the watchlist and not to the order queue (WHR L556-561, comment). A06 records it (WI-04).
- KW-S023 FACT: the target-retry manager stops placing missing targets while any kill is active (TRM L272-276); when the question itself fails it continues ("fail-open", TRM L277-278).
- KW-S024 FACT: `is_active("exit")` has two production callers, both in the reconciler (ORC L2030, L4220). Both use the answer to choose to flatten a recovered or in-flight entry under a HARD_KILL (TB-S064), not to stop an exit; an error in the question is taken as "no HARD_KILL" (ORC L2031-2032, L4221-4222).
- KW-S025 FACT: the code that places exits asks no kill question before it places or changes an order: the MIS auto-square-off, the end-of-day exits, the order placer's emergency exit, the exit-order protocols, the reconciler's emergency close, the breach monitor, the structure exit, the smart target and the break-even manager (a search for `is_active(` in the tracked production `.py` files finds only the callers named in KW-S021 to KW-S024 and KW-S026).
- KW-S026 FACT: the remaining callers use the answer for another purpose: the start refuses to go on (MAIN L3894-3899); the end-of-day routine decides whether to raise its own SOFT_KILL (EOD L382-392); the clear script decides whether there is something to clear (CKS L61-63); the evening script skips when a kill is already active (SM L956-958); `/health` reports it (WHR L395).
- KW-S027 INTERPRETATION (from KW-S020 to KW-S026): at the baseline both kill states block new entries at the same places, and neither blocks an exit order; what HARD_KILL adds is the flatten (section 5) and the flatten choice in the reconciler's recovery. The class text says HARD_KILL means "block ALL orders" (KS L6-7, L694), and the `is_active` text says intent "exit" is "True only for HARD_KILL" (KS L515). The comparison is the AUDIT's.
- KW-S028 FACT: a risk engine built without a kill switch skips the check with one WARNING at construction (RE L216-220); the live start refuses that wiring with exit code 3 (`check_kill_switch_present`, SU L1017-1064; MAIN L2884-2889).

## 4. Raising a kill (Q2, Q6)

- KW-S030 FACT: `soft_kill` acts only from `INACTIVE`. When the state is already SOFT_KILL it returns with a DEBUG line that holds the new reason (KS L573-577); when it is HARD_KILL it returns with a WARNING (KS L578-584). The first reason, time and actor stay; the second cause is stored nowhere.
- KW-S031 FACT: after a successful write it changes the memory, releases the lock, publishes the event, logs CRITICAL "SOFT_KILL ACTIVATED" and sends an alert when a notifier is wired (KS L593-602, L634-688). A failing notifier is logged and does not end the call (KS L687-688).
- KW-S032 FACT: `hard_kill` acts from `INACTIVE` and from SOFT_KILL; a rise from SOFT_KILL overwrites the stored reason, time and actor (KS L725-733). When the state is already HARD_KILL nothing is stored; a WARNING holds the new reason (KS L738-743).
- KW-S033 FACT: in both cases `hard_kill` then calls `_run_cancel` (KS L753), which starts the flatten (section 5). It returns a report whose counters are empty when the flatten was handed to a worker (KS L1110-1115).
- KW-S034 FACT: `hard_kill` itself sends no alert: KS calls the notifier for a SOFT_KILL (KS L637), an IP refusal (KS L917), an unknown product (KS L1412), a refused cover order (KS L1460) and exits still failed at the two-hour limit (KS L1508), and at no HARD_KILL activation. Whether the operator gets a message then depends on the caller (TB-S070).
- KW-S035 FACT: the reasons are free text. Two values are treated as scheduled, `circuit_breaker_force_close_15:15` and `EOD_SQUAREOFF`, by exact comparison (KS L122-125, L139-141), and reasons that begin with `MISSING_EXITS` get their own alert text (KS L158-168, L663-683). No other code of KS reads the reason to decide anything.
- KW-S036 FACT: one row holds one kill. There is no list of active causes, no owner field beyond `triggered_by`, and no level other than soft and hard. `triggered_by` is recorded and shown but never compared when a kill is raised or cleared (KS L563-789).

## 5. The HARD_KILL flatten (Q3, Q21)

### 5.1 How it is started

- KW-S040 FACT: with an adapter wired, `_run_cancel` starts one worker thread and returns at once (KS L1110-1115, L1165-1227). While a worker is `RUNNING` or `DRAINING` a second call starts nothing (KS L1180-1187); after `COMPLETE` a further `hard_kill` starts a new one (KS L1188-1198).
- KW-S041 FACT: the worker is a non-daemon thread (KS L1189-1197). If the thread cannot be started the flatten runs on the caller's own thread (KS L1202-1222). The worker always ends in `COMPLETE`, also after a crash, which is logged as CRITICAL (KS L1237-1258).
- KW-S042 FACT: without an adapter the call uses the older callback; the trading process passes none (MAIN L2243-2251), so before the adapter is wired (MAIN L2653) a HARD_KILL changes the state and flattens nothing (KS L1118-1119). The class example names `order_placer.cancel_all_open` (KS L245), which the order placer does not define (A10 AX-06). KS L1078-1081 still describes MARKET orders and endless retries.

### 5.2 What it selects and does

- KW-S043 FACT: first pass: trades whose status is OPEN, PARTIAL or PENDING_FILL (KS L93, L1697-1705), with the product of the entry order. If this read fails the flatten ends at once with the report "fetch_failed": no broker sweep and no retry (KS L1706-1710).
- KW-S044 FACT: a trade with a filled quantity of 0 is skipped and its symbol is marked as handled (KS L1734-1739), so the later sweep also leaves that symbol alone (KS L1921). The entry order resting at the broker is not cancelled: the flatten cancels only orders whose leg is SL or TGT (KS L1606-1611), and the bracket of a cover order (KS L1807).
- KW-S045 INTERPRETATION (from KW-S044): an entry that is still open at the broker when the HARD_KILL comes can fill afterwards; the flatten under way does not look at that symbol again.
- KW-S046 FACT: a delivery position (product CNC) is spared with a CRITICAL line, in both passes (KS L1748-1760, L1928-1937).
- KW-S047 FACT: a cover-order trade is closed by cancelling its bracket, never by a reverse order; without a bracket or an order ID it is refused with an alert and reported as failed (KS L1772-1837). In the broker sweep a cover order is always refused with an alert (KS L1938-1968). A failed bracket cancel is retried as a cancel (KS L2058-2079).
- KW-S048 FACT: any product other than MIS, CO and CNC is flattened with a CRITICAL alert (KS L1838-1844, L1969-1974; the set is CON L42). The order goes out with the intent of the product table: NRML maps to DELIVERY, an unknown or missing product to INTRADAY (KS L1852, L1984; CON L5-10).
- KW-S049 FACT: for the other trades the flatten cancels the resting SL and TGT orders found in the local `orders` table (KS L1598-1668). `cancel_order` does not raise on a refusal but returns `success=False` (ZA L1027-1029); KS does not read that result (KS L1634) and then writes `CANCELLED` on the local row unless the row is already final (KS L1649-1654).
- KW-S050 FACT: side and quantity come from the broker's current net quantity of the symbol, summed over all its rows and products (PH L27-45, L61-68; KS L1866-1868). Net 0 is taken as flat: the trade is marked EXITING and no order is sent (KS L1869-1875). When the read fails, the local side and quantity are used (PH L62-63).
- KW-S051 INTERPRETATION (from KW-S050 and A04 RD-05): an empty position list, also one that the adapter made from a missing answer, reads as net 0, so the trade is marked EXITING without an order; the log line says "already flat at broker" (KS L1870-1873). A symbol held in two products is closed by one order for the net figure under one product (A04 PR-10).
- KW-S052 FACT: the exit is a LIMIT order at the last price less or plus the configured buffer (0.01, MAIN L2250), or a MARKET order without a price band when no last price can be read (KS L1366-1383, L1879-1890). KS computes the price itself and leaves the rounding to the adapter (KS L278-281).
- KW-S037 FACT: the price read before a forced exit is the adapter's raw quote for the key `NSE:` plus the symbol; any error gives "no price" and is not logged (KS L1345-1364). A04 records that a broker 429 on this read freezes the bucket of the order calls (RD-01), so a refused price read can delay the exit order that follows it.
- KW-S038 FACT: `_is_position_flat`, a second reader of the broker position that looks at the first matching row only (KS L1308-1343), has no caller; the retry loop's comment still names it (KS L2089).
- KW-S053 FACT: an accepted order counts as an exit: the trade is marked EXITING and the log says "exited successfully" (KS L1895-1902). The flatten does not follow the order to its fill, so a LIMIT order that stays unfilled is not retried by it. The final log line "all N attempted position(s) flat" is written on the same basis (KS L1246-1249).
- KW-S054 FACT: the flatten writes no row in `orders` for its own exits (its only writes are the EXITING status, KS L1537-1543, and the CANCELLED status, KS L1649-1654). The consequences for the end-of-day code and the reconciler are recorded by A12 (EJ-10).
- KW-S055 FACT: second pass, the broker sweep: every broker position with a quantity other than 0 whose symbol was not handled in the first pass is closed, whatever the local records say (KS L1916-2011). It therefore also reaches the position of a trade that is already EXITING. A failure of the position read is logged as ERROR and the sweep is not repeated (KS L2012-2013).
- KW-S056 FACT: exits that failed are retried after 5, 15 and then every 45 seconds for up to two hours (KS L85, L2017-2047). Each retry reads the broker quantity again; a position found flat is taken off the list without marking the trade EXITING (KS L2094-2103). At the limit a CRITICAL alert per trade is sent, at most one in five minutes for the same trade (KS L2025-2040, L1478-1519).
- KW-S057 FACT: the EXITING write applies only while the trade is still OPEN, PARTIAL or PENDING_FILL; otherwise it changes nothing (KS L1521-1557). A failed write is logged and the flatten goes on.
- KW-S058 FACT: during a stop the broker calls of the flatten can be refused: the shutdown event is set before the flatten is awaited (MAIN L1629, L1643-1656), and the rate limiter raises `RateLimitAbortedError` for a call that has to wait after that (RL L236-244). What follows depends on the call that is refused: a refused order goes to the retry list (KS L1903-1909, L2132-2138); a refused position read gives the local side and quantity (PH L62-63), and a refused price read gives a MARKET order without a price band (KS L1366-1383, L1879-1890).
- KW-S059 FACT: `resume` does not look at the flatten state (KS L756-789): a kill cleared while the worker runs leaves the worker running, and entries are allowed again at the same moment. In the trading process this can only come from the end-of-day resume (KW-S062), because the operator's routes stop or precede the process.

## 6. Clearing a kill (Q6, Q12, Q24)

- KW-S060 FACT: four routes end a kill: `resume` (KS L756-789), `clear_stale_state` (KS L315-364), `auto_clear_scheduled_kill` (KS L366-429), and at a start the loader's fallbacks of KW-S014, which ignore the stored kill without changing the row.
- KW-S061 FACT: `resume` checks two things only: that a name was given and that a kill is active (KS L766-772). It accepts SOFT_KILL and HARD_KILL alike and any name; it does not read the reason, the cause, the open positions, the flatten state or the API-failure count, and does not reset that count (KS L773-789). Its docstring says "Manual operator action only" (KS L760).
- KW-S062 FACT: its three production callers are the start with `--resume` (MAIN L2291, "operator"), the clear script (CKS L74-77, "operator") and the end-of-day routine (EOD L536-544, "eod_squareoff"). The end-of-day routine calls it only when it raised a SOFT_KILL itself earlier in the same run (EOD L381-387, L537); it does not check that the kill it now clears is still its own. A12 records the effect (EM-S047, EQ-02).
- KW-S063 FACT: the end-of-day routine acts in the trading process, so its `resume` changes the running state; the clear script changes only the stored row and is meant for a stopped service (CKS L5-9).
- KW-S064 FACT: `clear_stale_state` clears any kill, soft or hard and whatever its reason, whose date is before today; a kill of today or of a later date, or without a readable time, stays (KS L330-337). It asks nothing about positions or cause. Its docstring names this the "HEADLESS GUARANTEE (Rama's 2026-06-20 decision)" (KS L318-324; HISTORICAL as a legacy attribution).
- KW-S065 FACT: `auto_clear_scheduled_kill` clears a SOFT_KILL of any date when its reason is one of the two scheduled values and the local count of open trades is 0; HARD_KILL is never cleared by it (KS L376-404). The count is of OPEN, PARTIAL and PENDING_FILL trades in the local database, delivery trades included; an error counts as 1 (KS L431-441).
- KW-S066 FACT: both automatic clears store their own text as the new reason and the time of the clear, and write one `KILL_AUTO_CLEARED` row in `system_events` with the former state, reason, actor and time (KS L343-358, L410-424, L443-478); a failure of that second write is logged and does not undo the clear. They publish no event and send no alert.
- KW-S067 FACT: `resume` publishes an event and logs INFO (KS L785-789) but writes no `system_events` row and sends no alert; the former reason is overwritten in the table (KS L778) and is not in the event or the log line, which hold the new reason and the former state only (KS L785-789).
- KW-S068 INTERPRETATION (from KW-S030, KW-S036 and KW-S061): when a second cause arises while a kill is active, clearing the first clears both, because the second was never stored; the second blocks again only if its own trigger fires again after the clear.

## 7. Counting API failures (Q8; the callers are in TB section 3)

- KW-S070 FACT: `record_api_failure` counts only `BrokerTimeoutError`, `BrokerRateLimitError` (with their subclasses) and a call without an exception (KS L842-861). `BrokerAuthError` is not counted; it is logged CRITICAL and, for an IP refusal, alerted at most once an hour (KS L816-826, L887-928). Every other type is logged and ignored (KS L845-850).
- KW-S071 FACT: when the count reaches the threshold (3, CFG L356), the automatic trip is on (CFG L357) and the state is `INACTIVE`, a SOFT_KILL follows with the reason "Auto-trip: N consecutive API failures (threshold=T)" by `auto_trip` (KS L860-880).
- KW-S072 FACT: `record_success`, the only method that sets the count back to 0, has no production caller (KS L882-885; search of the tracked `.py` files outside the tests: the other matches are KS's own docstring and an unrelated login tracker of the dashboard). The count therefore grows for the whole life of the process and only a new process starts at 0.
- KW-S073 FACT: the count also grows while a kill is active (KS L861 is before the state is asked). After a clear in the same process, the next counted failure trips again at once when the count is already at the threshold.

## 8. Alerts, events and log lines (Q26)

- KW-S080 FACT: `KillSwitchActivated` carries the kind (soft, hard, resume), the reason, the two states and the actor (EVT L146-161); it is published for each raise and each `resume` (KS L599, L746-748, L785). Its only production subscriber writes one CRITICAL log line (MAIN L1586-1592, L3847). A kill raised before that subscription reaches no subscriber. A failure to publish is logged (KS L1057-1072).
- KW-S081 FACT: the SOFT_KILL alert has severity WARNING for the two scheduled reasons and CRITICAL otherwise (KS L634-643). Its general text says "New signals: BLOCKED | Intraday positions: managed to SL/TGT/EOD" and that delivery is carried (KS L679-683).
- KW-S082 FACT: the module text says KS "does not send Telegram alerts" (KS L62) and "does not restart trading after halt (manual resume() only)" (KS L61); the code of KW-S031 and KW-S060 does both. A superseded note of 22-Jul-2026 covers the flatten texts (KS L44-54, L59-60), not these two lines.

## 9. Locks and threads (Q21)

- KW-S085 FACT: the kill-switch lock is held for the state decision and the database write only; event, log line, alert and flatten run after it is released (KS L572-602, L721-753, L768-789, L860-880). Inside the lock KS calls only the store and the logger, so no A13 code waits for the capital lock while it holds the kill-switch lock.
- KW-S086 FACT: the caller's own locks are not A13's to release. The daily-loss callback runs while the fund manager's lock is held (TB-S033); the write lock it needs is the database's own (SS L506-537).
- KW-S087 FACT: the flatten has its own lock for its state and thread handle; it is not held while joining or working (KS L301-310, L1199-1201, L1272-1306).

## 10. UNKNOWN / NOT ESTABLISHED

- KW-U01: whether any of these paths ran on a live day, and with what result. The database and logs are not in the baseline. Legacy documents make claims about past kills (HISTORICAL; the inventory, section 5).
- KW-U02: whether the stored row and the running state ever differed after a read error at a start (KW-S014).
- KW-U03: whether an accepted flatten LIMIT order ever stayed unfilled, and what followed (KW-S053).

## 11. Points for the AUDIT (no classification)

- KW-P01: "block ALL orders" against entry checks only (KW-S027).
- KW-P02: "Manual operator action only" against the automatic caller, which can also clear a HARD_KILL (KW-S061, KW-S062).
- KW-P03: a second cause is not stored and is cleared with the first (KW-S030, KW-S036, KW-S068).
- KW-P04: "consecutive" failures against a count that is never set back (KW-S072, KW-S073).
- KW-P05: a failed write leaves a HARD_KILL without state change and without flatten (KW-S011).
- KW-P06: a read error or unknown state at a start gives `INACTIVE` (KW-S014 to KW-S016).
- KW-P07: the flatten's selection: zero-filled entries, the unread cancel result, the empty position list, no follow-up to the fill, no second sweep, "fetch_failed" without retry (KW-S043 to KW-S045, KW-S049 to KW-S056).
- KW-P08: `resume` during a running flatten (KW-S059).
- KW-P09: the silent automatic clears and the missing trace of a `resume` (KW-S066, KW-S067).
- KW-P10: the module texts that no longer describe the code (KW-S042, KW-S082).
