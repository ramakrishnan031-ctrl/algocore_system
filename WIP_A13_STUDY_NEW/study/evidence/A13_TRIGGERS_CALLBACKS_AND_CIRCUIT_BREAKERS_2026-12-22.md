# A13 evidence: what raises a kill — triggers, callbacks and circuit breakers

**Status:** DRAFT — evidence for the A13 STUDY, first version; not yet checked by the two independent helpers (D-65) and not yet reviewed by ChatGPT.
**Date:** 2026-12-22
**Revision history:** First version, 2026-12-22: written by Claude from static reading of the fixed baseline after the A13 opening gate (D-65; the A13 STUDY, section 1.4).
**Purpose and scope:** The facts, with file and line references, of every production place that raises a kill, the seven failure callbacks of `main.py` (contents A13's, wiring A01's), and each circuit breaker: its condition, threshold, counter, state change, reset and affected operations. Statement IDs TB-S001 onward. The kill switch's own code is in `A13_KILL_SWITCH_STATE_ENFORCEMENT_AND_FLATTEN_2026-12-22.md` (KW-S); clearing at a start and the operator's routes are in `A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md` (RR-S).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed, awk and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted.
**Related documents:** the A13 STUDY (`A13_STUDY_2026-12-22.md`); the other A13 evidence files; the Decision Register, D-07, D-21 and D-65; the Master System Investigation Index, entry A13; the approved A01 to A12 records (cited by ID).

## 0. Conventions

- File abbreviations as in the KW file, section 0, and in addition: OM `broker/order_monitor.py`; TM `broker/token_monitor.py`; TA `core/time_authority.py`; CSP `broker/clock_skew_probe.py`; LF `data/live_feed.py`; FM `capital/fund_manager.py`; DH `capital/drift_handler.py`; SG `capital/strategy_governor.py`; CGM `orders/cnc_gtt_monitor.py`; RPL `scripts/reconcile_pnl.py`; BL `config/broker_limits.yaml`; CL `core/config_loader.py`. "L" is a line of the file named; all lines are at `970aabf3`.
- Labels as in the KW file, section 0.
- **Boundary:** each trigger's own detection logic belongs to the topic that owns its file; A13 studies the fragment that raises the kill, its reason, its handling of a failing kill call, and the effect. Section 8 names the exact fragments per file.

## 1. Every production call that raises a kill (Q2, Q11, Q12)

- TB-S001 FACT: 17 call sites of `soft_kill` and 6 of `hard_kill` exist in the tracked production `.py` files (search for `.soft_kill(` and `.hard_kill(` outside the test folders, without comments and docstrings). Three of the 17 need a kill switch that the wiring never passes (TB-S045) and one is called with `None` only (TB-S062), so 13 soft and 6 hard sites are wired.

| # | Call | Reason stored | `triggered_by` | Kind | Event behind it | Statement |
|---|---|---|---|---|---|---|
| 1 | MAIN L366 | "clock_skew_critical: …" | time_authority | soft | average clock skew at 30 s or more | TB-S040 |
| 2 | MAIN L669 | "live_feed: …" | auto | soft | feed gap, reconnects used up, no ticks | TB-S044 |
| 3 | MAIN L698 | "circuit_breaker_force_close_15:15" | order_monitor | soft | the daily 15:15 force close | TB-S030 |
| 4 | MAIN L811 | "daily_loss_limit_breached" | fund_manager | soft | realised day loss at the limit | TB-S032 |
| 5 | MAIN L827 | "orphan_order:…" | auto | soft | an order the broker no longer knows, or a refused time-out cancel | TB-S036 |
| 6 | MAIN L3390 | "token_expired" | token_monitor | soft | the broker rejects the token | TB-S042 |
| 7 | KS L880 | "Auto-trip: N consecutive API failures…" | auto_trip | soft | three counted entry-side failures | TB-S020 |
| 8 | EOD L383 | "EOD_SQUAREOFF" | eod_squareoff | soft | the end-of-day square-off begins | TB-S060 |
| 9 | ORC L731 | "order_reconciler: 3 consecutive BrokerAuthError cycles" | order_reconciler | soft | three reconciler cycles with an authentication error | TB-S026 |
| 10 | ORC L2918 | "MISSING_EXITS: naked position …" | order_reconciler | soft | a position without its stop at the broker | TB-S061 |
| 11 | CGM L723 | "cnc_gtt_monitor: >1 ACTIVE GTT …" | cnc_gtt_monitor | soft | two active broker triggers for one trade | TB-S061 |
| 12 | DH L251 | "capital drift SOFT…" | drift_handler | soft | capital difference of Rs 1,000 or more, or three smaller ones | TB-S050 |
| 13 | SM L960 | "System Manager EOD …" | system_manager_eod | soft | violations in the evening check | TB-S063 |
| 14 | RPL L276 | "pnl_reconciliation_variance_…" | reconcile_pnl | soft | not reached: the only caller passes no kill switch | TB-S062 |
| 15-17 | LF L312, L483, L663 | "LIVEFEED_…" | system (default) | soft | not reached: no kill switch is wired | TB-S045 |
| 18 | MAIN L736 | "circuit_breaker_api_failure: …" | order_monitor | HARD | three failed order polls in a row | TB-S022 |
| 19 | OP L1545 | "persist_entry_orders failed after broker success: …" | order_placer.place | HARD | the entry is at the broker but its row could not be written | TB-S052 |
| 20 | OP L3803 | "LIMIT_TRIPLE exits failed after ENTRY filled: …" | order_placer._place_limit_triple_exits | HARD | protection could not be placed or recorded after a fill | TB-S053 |
| 21 | FM L1025 | "commit_to_used failed for reservation_id=…" | fund_manager.commit_to_used | HARD | capital commit failed after a fill | TB-S051 |
| 22 | FM L2495 | "capital_invariant_violated: …" | fund_manager._check_invariant | HARD | the capital sums do not agree | TB-S051 |
| 23 | DH L243 | "capital drift HARD…" | drift_handler | HARD | capital difference of Rs 2,500 or more | TB-S050 |

- TB-S002 FACT: there is no operator route that raises a kill in the running service: the webhook server has only `/health` and `/webhook/<scanner_name>` (WHR L364, L406), and no other production file offers a `kill` command (same search as TB-S001). A document of April 2026 names `/kill-switch` and `/hard-kill` addresses that never existed (A01 IS-9.14, A06 WI-25). The dashboard code forwards pause, resume and stop requests to a control service that has no server in the baseline (`ops_dashboard/backend/api/operations.py` L46-87; `ops_dashboard/backend/readers/control_client.py` L49-93; search for `/control/`).
- TB-S003 FACT: the actor names do not map one to one to components: "auto" stands for the live feed and the orphan callback, "order_monitor" for a soft and a hard cause, "fund_manager" for the daily loss (rows 2 to 5 and 18).

## 2. The callbacks of `main.py` (Q16)

- TB-S010 FACT: seven fragments of MAIN hold the callbacks: `_init_time_authority` with its inner `_on_critical_skew` (L360-378), `_make_critical_failure_cb` (L657-685), `_make_force_close_cb` (L688-724), `_make_api_failure_hard_kill_cb` (L727-752), `_make_daily_loss_cb` (L756-817), `_make_orphan_cb` (L820-843) and the token monitor's lambda (L3390-3392). `_log_kill_switch_event` (L1586-1592) only logs the event. Their wiring is A01's: L2254, L2729-2734, L2930-2932, L3005-3010, L3390 and L3847.
- TB-S011 FACT: the kill call of the hard-kill callback is inside a `try` (MAIN L735-741); the soft-kill calls of the other six are not (MAIN L366, L669, L698, L811, L827, L3390). `soft_kill` raises only when its database write fails (KW-S010); what follows then depends on the caller (TB-S071).
- TB-S012 FACT: the five callback factories send their own message besides the kill switch's alert: critical failure (CRITICAL, MAIN L674-682), force close (WARNING, L704-721), API failure (CRITICAL, L744-749), daily loss (CRITICAL, L782-790) and orphan (CRITICAL, L832-840). A notifier failure is logged and does not stop the callback.
- TB-S013 FACT: the API-failure message always says "3 consecutive broker API failures detected" (MAIN L747) and is sent also when `hard_kill` raised (MAIN L740-751). The same callback receives the authentication failure of the order monitor (TB-S024).
- TB-S014 FACT: `_mark_auth_failed` is called only in the critical-failure callback, and only when the reason holds "BrokerAuthError" (MAIN L666-667). That callback is wired only to the live feed (MAIN L2930-2932), whose texts never hold that word (TB-S044). The order monitor's authentication failure goes to the hard-kill callback, which does not set the mark. A01 records the consequence, that the token rename at shutdown cannot happen (C3).

## 3. Broker and API failure breakers (Q7 to Q11)

### 3.1 The kill switch's own counter (entry side)

- TB-S020 FACT: `record_api_failure` has 16 call lines, all in the signal processor (SP L1124, L1321, L1334, L1479, L1491, L1535, L2120, L2151, L2164, L2277, L2285, L2462, L2486, L2496, L2572, L2580): sizing, risk, reservation and placement of an entry. Exits, the reconciler, the order monitor and the scripts do not feed it.
- TB-S021 FACT: threshold 3 (CFG L356), soft kill; counted types as in KW-S070; never set back (KW-S072). A placement time-out is counted and the signal is marked `TIMEOUT` (SP L1464-1484); a client-side rate-limit refusal is counted and the signal is queued again up to three times (SP L1486-1532), so one signal can add up to four counts.

### 3.2 The order monitor's two counters

- TB-S022 FACT: general errors: each failed order-history call that is neither an authentication error nor a time-out adds 1; at `max_api_failures` (3, CFG L741) the callback fires with a reason and the monitor stops itself for good (OM L663-689). The callback raises HARD_KILL (MAIN L736-739; wiring L3006, L3008).
- TB-S023 FACT: any successful poll of any order sets both counters back to 0 (OM L691-703). A time-out neither counts nor resets (OM L655-662). The count is per order polled, not per cycle (A04 MO-07).
- TB-S024 FACT: authentication errors have their own counter with the fixed value 3 (OM L640-654). It fires the same callback, so it also raises HARD_KILL under the reason "circuit_breaker_api_failure: BrokerAuthError x3 -- monitor stopping", and stops the monitor.
- TB-S025 INTERPRETATION (from TB-S022, TB-S024 and the poll loop OM L594-615): after either breaker the 15:15 check stops too, because it runs in the same loop, and the fills of later exits, those of the flatten included, are no longer polled by the monitor in that process.

### 3.3 The reconciler's authentication counter

- TB-S026 FACT: a cycle with at least one authentication error adds 1 and a cycle without one sets it to 0 (ORC L717-736); at the fixed value 3 it raises SOFT_KILL and does so again in every later cycle with the error (a no-op while the kill is active). The kill call is not wrapped; an exception ends in the cycle's own handler (ORC L652-654).

### 3.4 Broker HTTP 429

- TB-S027 FACT: the adapter reports a broker 429 as `BrokerRateLimit429Error`, a class beside `BrokerRateLimitError` and not under it (EXC L243-281). The kill switch's counter therefore ignores it (KW-S070), while the order monitor's general counter counts it (OM L663-676). The order placer retries an entry up to three times and then fails it (OP L1403-1432). No code raises a kill for lasting 429s as such; the limits file says the fourth step is "soft_kill -- handled in code, not here" (BL L5, L25-29). A04 records it (RL-01, RL-02).

### 3.5 Per-kind summary

- TB-S028 INTERPRETATION (from TB-S020 to TB-S027): one broker outage meets three separate counters with different answers: entry time-outs give SOFT_KILL after three in the whole process life; failed order polls give HARD_KILL after three in a row; three authentication failures give SOFT_KILL from the reconciler and HARD_KILL from the order monitor, whichever comes first. The counters do not know of each other.

## 4. The daily limits and the clock (Q7 to Q11)

- TB-S030 FACT: force close: once per calendar day at the configured time (15:15, CFG L740) the order monitor cancels its tracked entry orders and then calls the callback, which raises SOFT_KILL (OM L794-867; MAIN L698-701). The "already fired" mark is in memory only (OM L812-818) and is set before the work, so a failing callback is logged and not repeated that day (OM L860-867), and a restart after 15:15 fires it again (A04 MO-17). The reason text holds the literal "15:15" whatever time is configured (MAIN L699). The comment beside the configured time says that it also closes all positions (CFG L740); neither the monitor nor the callback closes any.
- TB-S031 FACT: that kill is one of the two scheduled reasons (KW-S035). It stays active after the session; it is cleared at the next start (RR-S012, RR-S014).
- TB-S032 FACT: daily loss: after each release of a closed trade the fund manager reads the day's realised net P&L from the database and, when it is at or below minus the limit (`daily_loss_limit_pct` times the current total), calls the callback (FM L1337-1361). There is no "already fired" mark: every later release on that day with the figure still below the limit calls it again.
- TB-S033 FACT: the callback runs while the fund manager's lock is held (FM L1361 is inside the locked block; A09 FL-10). It sends its alert, then runs the whole end-of-day square-off through `fire_now`, and only then raises SOFT_KILL (MAIN L774-815). A failure of the square-off is logged and the kill follows (MAIN L802-805).
- TB-S034 FACT: `fire_now` uses the end-of-day routine, which raises its own SOFT_KILL "EOD_SQUAREOFF" when none is active and clears it at its end (EOD L381-387, L536-544). The daily-loss SOFT_KILL comes after that, so between the two there is a short time without a kill.
- TB-S035 FACT: the alert says "Closing all positions" and "Market-close all positions" (MAIN L785-788), while the end-of-day routine leaves delivery positions open (EOD6; MAIN L707-714, comment). The pre-trade side of the daily-loss limit is a gate of the risk engine (A09) and raises no kill.
- TB-S036 FACT: orphan: three empty order histories in a row for one order, confirmed by a second read, or a refused cancel at the fill time-out, call the orphan callback (OM L705-757, L1107-1126). It raises SOFT_KILL. The monitor passes the internal and the broker order ID; the callback names its second value "reason" (OM L874, L1126; MAIN L825-829), so the stored reason holds two IDs and no cause (A04 MO-19).
- TB-S040 FACT: clock: a probe compares the broker's time with the local clock every 60 seconds, live only (MAIN L3905-3912; CFG L188-190; CSP L94-141). When the average of the last (up to 10) samples is 30 seconds or more, with at least 3 samples, the callback raises SOFT_KILL (TA L171-256, L66-73; CFG L186). It fires again on each such sample; the kill is a no-op while active, and nothing lifts it when the clock is right again.
- TB-S041 FACT: a probe that cannot read the broker's time skips the cycle (CSP L111-131), so a lasting failure of the source never leads to a kill. Only the highest tier has a callback (MAIN L370-378); A01 records the missing lower tiers (C30).
- TB-S042 FACT: token: every 30 minutes in market hours the monitor asks the broker for the profile; only a genuine token refusal counts, once per episode (TM L121-165, L174-224; MAIN L3388-3400). The mark is set before the kill call (TM L199, L217-224), so a failing kill is not repeated until a later valid check resets it (A04 AU-09). After the token works again the mark is reset but the kill stays (TM L139-144). The message of this trigger says "No new orders will be placed" and "Order monitor continues managing existing SL/TGT orders" (TM L200-213), while the order monitor stops itself after three authentication failures (TB-S024). The running process does not read a new token (A04 AU-11).

## 5. Market data (Q7, Q11)

- TB-S044 FACT: the live feed calls the critical-failure callback on a gap of more than 10 minutes at a reconnect (LF L416-424), when the reconnects are used up (LF L472-480) and when no tick has come for the configured time while connected (LF L740-782); each raises SOFT_KILL "live_feed: …" (MAIN L669-671).
- TB-S045 FACT: the live feed also holds three direct kill calls, for a full tick queue, used-up reconnects and a dead consumer thread (LF L311-316, L481-483, L662-667). The trading process builds the feed without a kill switch (MAIN L2927-2938) and no later line sets one, so these three only log. For the used-up reconnects the callback of TB-S044 still acts; for the full queue and the dead thread nothing else raises a kill.
- TB-S046 FACT: the configured `live_feed.max_reconnect_attempts` with the comment "trigger SOFT_KILL" (CFG L743-744) is not passed to the feed (MAIN L2927-2938); the feed uses its own default, which is also 10 (LF L45), so only a change of the configured value would show the difference.

## 6. Capital, quantity and protection (Q7, Q8, Q11)

- TB-S050 FACT: capital drift: the handler subscribes to `CapitalDriftDetected` (MAIN L3853-3858) and acts only on three fund-manager sources (DH L66-70); other sources are logged at INFO (DH L149-162). Tiers by the absolute rupee amount: below 250 nothing, 250 to below 1,000 log only, 1,000 to below 2,500 SOFT_KILL, 2,500 or more HARD_KILL (DH L132-139; CFG L726-730). Three log-only events without a smaller or larger one between them raise SOFT_KILL (DH L178-191). One sample is enough for the soft and the hard tier. A failing kill is caught (DH L238-260).
- TB-S051 FACT: capital corruption: a failed `commit_to_used` raises HARD_KILL (FM L986-1040) and a broken capital sum raises HARD_KILL (FM L2473-2511), both after the capital lock is released (FM L987-993, L2476-2481) and both with the kill call caught. The second route's `on_critical_failure` is not wired (MAIN L2718-2736).
- TB-S052 FACT: entry persistence: when the entry is at the broker but its rows cannot be written, the placer cancels the orders it knows, marks the trade failed, and raises HARD_KILL with the call caught (OP L1524-1561).
- TB-S053 FACT: protection after a fill: `_fire_hard_kill_for_unprotected_position` has 13 call sites (OP L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305, L3626, L3647, L3702). The stored reason always begins "LIMIT_TRIPLE exits failed after ENTRY filled", also for the cover-order sites (OP L3219-3305) and the persistence failures. It never raises; without a kill switch it logs CRITICAL (OP L3795-3815).
- TB-S054 FACT: on three of these routes an emergency market exit runs first (OP L2940-2944, L3622-3626, L3643-3647); the helper's comment says the position is then "normally already flat" and the kill is kept "as an anomaly circuit-breaker (halt the day …)" (OP L3788-3793). The cover-order target failure raises the kill without that exit (OP L3202-3220). The cascade as such is A11's (LC-07).
- TB-S055 INTERPRETATION (from TB-S050 to TB-S054): the seven capital and protection causes of rows 10, 12 and 19 to 23 store different words for what happened but keep no trade, bucket or reservation field of their own; the free text is the only link.

## 7. Scheduled and script triggers (Q2)

- TB-S060 FACT: the end-of-day square-off raises SOFT_KILL "EOD_SQUAREOFF" when no kill is active and clears it at its end (KW-S062). When it is raised, the scheduled 15:15 kill is normally already active (15:17 against 15:15, CFG L740; the end-of-day time is A12's), so it then neither raises nor clears.
- TB-S061 FACT: reconciler and trigger monitor: a position whose stop is missing at the broker gets an emergency close and then a SOFT_KILL, with the call caught (ORC L2915-2926; repeated each cycle while the state lasts, as a no-op); two active broker triggers for one trade raise SOFT_KILL, also caught (CGM L134-142, L720-728).
- TB-S062 FACT: `reconcile_pnl.py` can raise SOFT_KILL on a large difference (RPL L273-285), but its only caller passes `kill_switch=None` (RPL L366).
- TB-S063 FACT: the evening script raises a SOFT_KILL "for tomorrow" in the stored row, in its own process (SM L950-964, L1335). When a kill is already active it returns True and stores nothing (SM L956-958). The row carries the evening's date, so the next day's start clears it as a prior-day kill (KW-S064). The same script's report says both "manual deploy/resume.sh required" (SM L901) and, for a stored kill of an earlier date than the next trading day, "No action needed" and "do NOT run deploy/resume.sh for this" (SM L725-731).
- TB-S064 FACT: under a HARD_KILL the reconciler flattens a recovered or in-flight entry instead of adopting it, spares delivery and refuses cover orders (ORC L2008-2223, L4428-4432, L4482-4526). The kill choice is A13's interface; the recovery is A10's and A12's.

## 8. Alerts per cause and failing kill calls (Q10, Q26)

- TB-S070 FACT: a SOFT_KILL always tries an alert from the kill switch (KW-S031). A HARD_KILL has none of its own (KW-S034): the operator's message comes from the caller for row 18 only (MAIN L744-749); for rows 19 to 23 the code around the call writes CRITICAL log lines and sends no message that names the HARD_KILL (OP L1539-1561, L3795-3815; FM L1010-1040, L2493-2508; DH L208-260). Messages about the failed exit itself are A11's.
- TB-S071 FACT: when the kill's database write fails, the exception reaches: the caller's own handler in rows 8 (A12), 10, 11, 12, 13, 18 to 23; the monitor's handler in rows 3 and 6; in row 2 the watchdog's own handler on the no-tick route (LF L772-782), while the gap and used-up-reconnect routes have none in LF (L416-424, L476-480), so the exception goes back to the feed library's callback; the reconciler's cycle handler in row 9; the probe's loop handler in row 1 (CSP L98-104); the signal worker in row 7; and the release of capital in row 4 (A09 FL-10 (a)). The orphan callback of row 5 is called without a handler of its own (OM L871-875, L1125-1126), and it runs before the order is removed from the watch list on the first route.
- TB-S072 UNKNOWN: whether any of these failed calls ever happened (KW-U01).

## 9. Strategy pause (Q7, Q12)

- TB-S080 FACT: the strategy governor is a separate breaker that never touches the kill switch: it refuses the signals of one strategy when its loss today is more than 2.0 times its average losing day of the last 10 days, tested before 12:00 only (SG L49-87; CFG L732-736). The pause is in memory and only a new process empties it (SG L42, L60-61, L132); a restart before 12:00 can set it again, a restart after 12:00 cannot (SG L60-65, L144-174). It sends one WARNING when it begins (SG L142-186). A database error lets the signal pass (SG L70-72). It is asked by the signal processor (SP L985, L2088, L2427). The file is A09's; only its place among the breakers is recorded here.

- TB-S081 FACT: the risk engine holds three day limits that refuse entries without touching the kill switch: a streak of losing trades closed today (4, `risk.max_consecutive_losses`, CFG L315; RE L345-350, L673-682), the day's loss before a trade (RE L684-731) and the day's number of trades (10, `risk.max_daily_trades`, CFG L272; RE L645-671). Their figures are read at each decision and end with the day; the streak is computed from the closed trades in the database (SS L972-1009), so a restart does not reset it. While it holds, only a non-losing close of a trade that is still open ends it on the same day. The comments call the streak a "breaker" that will "halt" (RE L674-675; CFG L315); no state is stored, no kill is raised and no operator route lifts it. The loss gate uses the realised figure alone when the unrealised one is switched off, as it is in the committed file (CFG L324), or stale (RE L692-709). The gates are A09's (RE-21 for the streak); only their place among the breakers is recorded here.
- TB-S082 FACT: other failure counters found by the search only log or alert and raise no kill: the smart target's failed changes per trade (3, CFG L646; its callback is not wired, MAIN L2973-2988), the break-even manager's per trade (a WARNING each time the retries are used up, `orders/breakeven_manager.py` L348-376), the target-retry manager's failed cycles (TRM L164-181, L194-214) and the candle store's closes without real data (`data/candle_store.py` L294-305). They are A11's and A05's.

## 10. Thresholds: where each value lives (Q9)

| Breaker | Value | Configured | Fixed in code | Statement |
|---|---|---|---|---|
| entry-side API failures | 3 | `kill_switch.api_failure_threshold` (CFG L356), default 3 (KS L259) | — | TB-S021 |
| automatic trip on or off | true | `kill_switch.enable_auto_trip` (CFG L357) | — | KW-S071 |
| failed order polls | 3 | `circuit_breaker.max_api_failures` (CFG L741) | the alert text "3 consecutive" (MAIN L747) | TB-S013, TB-S022 |
| authentication, order monitor | 3 | — | OM L648 | TB-S024 |
| authentication, reconciler | 3 cycles | — | ORC L730 | TB-S026 |
| force close | 15:15 | `circuit_breaker.force_close_time` (CFG L740) | the reason and the alert text "15:15" (MAIN L699, L716) | TB-S030 |
| daily loss | percentage of the total | `risk.daily_loss_limit_pct` (A09) | — | TB-S032 |
| clock | 30 s, 3 samples of 10 | `clock.halt_skew_sec` (CFG L186) | 3 and 10 (TA L71-72) | TB-S040 |
| capital drift | Rs 250, 1,000, 2,500; 3 events | `drift_handler` (CFG L726-730); order checked (CL L1906-1918) | — | TB-S050 |
| token check | every 1,800 s | — | MAIN L3394 | TB-S042 |
| feed reconnects | 10 | `live_feed.max_reconnect_attempts` (CFG L744), not passed | 10 (LF L45) | TB-S046 |
| feed gap | 600 s | — | LF L417 | TB-S044 |
| missing-stop and double-trigger kills | first occurrence | — | — | TB-S061 |
| end-of-day resume | true | `eod_squareoff.auto_resume_kill_switch` (CFG L362), read by nothing (A02 K-14) | the resume is unconditional | KW-S062 |
| flatten retry | 5, 15, 45 s; 2 h | — | KS L85, L2017 | KW-S056 |
| strategy pause | 2.0 times, 12:00, 10 days | `strategy_circuit_breaker` (CFG L732-736) | — | TB-S080 |
| losing streak, trades a day | 4; 10 | `risk.max_consecutive_losses`, `risk.max_daily_trades` (CFG L315, L272) | — | TB-S081 |

## 11. The exact fragments read in files of other topics

MAIN: the callbacks of TB-S010 (contents A13's by the index; wiring A01's). OM L632-757, L794-875, L1100-1126 (A04: the counters and calls that end in A13's callbacks). SP: the 16 count lines and the 6 kill checks (A06). OP L1049-1058, L1319-1343, L1524-1561, L3780-3815 and the 13 call sites (A10, A11: the kill calls and checks). ORC L717-736, L2008-2223, L2915-2926, L4218-4222, L4428-4526 (A12, A10: the kill calls and the flatten choice). FM L986-1040, L1337-1361, L2473-2511 and DH in full (A09: the kill calls and the drift ladder's outcome). TM L121-224, CSP L94-141 (A04), TA L171-256 (A01), LF L302-322, L416-483, L655-667, L740-782 (A05), CGM L134-142, L720-728 (A11), EOD L380-392, L536-544 (A12), SM L693-744, L901, L950-964 (A15), RPL L273-285, L366 (A12), SG and RE L645-731 (A09). In each file the fragment falls to A13 only because it raises, asks or clears the kill.

## 12. UNKNOWN / NOT ESTABLISHED

- TB-U01: which of these triggers ever fired in live use, and how often (KW-U01).
- TB-U02: whether the counts of the entry-side breaker ever reached 3 over a day without an outage (KW-S072).

## 13. Points for the AUDIT (no classification)

- TB-P01: an authentication failure: soft or hard, by which component, and the unused token mark (TB-S014, TB-S024, TB-S026, TB-S028).
- TB-P02: 429 ladder text against the code (TB-S027).
- TB-P03: the live feed's three unwired kill calls and the unused reconnect value (TB-S045, TB-S046).
- TB-P04: reasons and messages that do not name the cause or the value (TB-S013, TB-S030, TB-S036, TB-S053, TB-S055).
- TB-P05: the daily-loss sequence: lock, repeated calls, the time without a kill, the "all positions" text (TB-S032 to TB-S035).
- TB-P06: single-sample soft and hard tiers of the drift ladder (TB-S050).
- TB-P07: no message for five of the six HARD_KILL causes (TB-S070).
- TB-P08: unwrapped soft-kill calls (TB-S011, TB-S071).
- TB-P09: the evening kill "for tomorrow" that the next start clears (TB-S063).
- TB-P10: no operator control that raises a kill (TB-S002).
- TB-P11: what stops with the order monitor after its breaker (TB-S025).
- TB-P12: fixed values beside configured ones (section 10).
- TB-P13: three kinds of stop beside the kill switch, each with its own memory, trace and end (TB-S080, TB-S081).
