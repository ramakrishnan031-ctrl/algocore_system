## 6. Part EQ — End-of-day square-off: triggers, the fire sequence, restart recovery, the daily summary and the MIS–EOD interaction (STUDY sections 2.4 and 4; evidence file `A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md`, sections 4 to 6)

### 6.1 Scope, method and the intent-source search record

- Scope: `orders/eod_squareoff.py` (EOD) with its wiring in `main.py` (MAIN L774-815, L3300-3321, L3866, L4094-4100), the market-windows due test (MW L194-205) and the store queries it calls (cited at the interface, A03).
- Method: as section 5.1; every branch of EM-S036 to EM-S068, EM-S074 and EM-S077 compared with its sources.
- Intent-source search record: EOD's docstrings and comments (IS-013 to IS-019, IS-196 to IS-199); the module instruction M22 (IS-070 to IS-075, IS-204); the locked decisions EOD1 to EOD12 and P1 (IS-092, IS-094 to IS-096); configuration (IS-050, IS-053, IS-054); the M-O5, B1 and F1 design entries (IS-123); the 03-Sep incident and design records (IS-117, IS-118); the closure vocabulary (IS-112); the broker rule (IS-151); the operator documents (IS-130, IS-133); the paper-mode crash-test report (IS-140, HISTORICAL, paper); the kill switch's `resume` docstring (KS L756-765, IS-043; A13's file, contract only); the start gate's texts, the V3 step-9 gap map, the M-O5 record and the other texts added in Revision 1 (IS-193 to IS-195, IS-200 to IS-203, IS-205). Search terms: "EOD", "square", "15:17", "15:30", "fire_now", "auto_resume", "LIMIT_THEN_MARKET", "residual", "IN_PROGRESS", "EOD_EXIT_FAILED", "reset_daily_pnl" over `docs/`, `config/` and EOD.

### 6.2 Disposition of every allocated item

#### 6.2.1 STUDY points allocated to EQ

| Point | Subject (short) | Record(s) | Result |
|---|---|---|---|
| EM-P04 (EOD part) | no upper bound for the EOD due test; in-memory flag | EQ-21 | ISSUE; KNOWN DEFECT (provisional) |
| EM-P07 (EOD part) | unused state machine; docstring order and step labels | EQ-16 | ISSUE (minor) |
| EM-P08 | `auto_resume_kill_switch` not consumed; the resume rule | EQ-01 | ISSUE (latent part) |
| EM-P09 | symbol-keyed, sign-dropping broker map; promotion read without product filter | EQ-09 | ISSUE, with latent parts; KNOWN DEFECT contested |
| EM-P10 | LIMIT price to 2 decimals; adapter tick fallback 0.05 | EQ-10 | ISSUE (minor, latent) |
| EM-P11 | EOD MARKET exits and promotions without `market_protection` | EQ-08 | ISSUE (OPEN FOR RAMA) |
| EM-P12 | an order-row insert failure after a placed order counted as a failed exit | EQ-11 | ISSUE (latent) |
| EM-P13 | the CO cancel marker row stays 'OPEN' | EQ-12 | ISSUE (minor, latent) |
| EM-P14 | working entries (whole or part-filled) not cancelled | EQ-13 | ISSUE; KNOWN DEFECT (provisional) |
| EM-P15 | `_mark_exit_failed` changes only `exit_reason` | EQ-38 | MATCH (the missing alert and retry: EQ-25, EQ-18) |
| EM-P16 | IN_PROGRESS recovery without time bound; recovery before the startup reconcile; uncaught `_fire` in the due branch | EQ-03, EQ-23 | ISSUE |
| EM-P17 | mid-day `fire_now`: P&L reset, 15:17 blocked, resume-then-soft-kill | EQ-07 | ISSUE (with MATCH parts) |
| EM-P18 | the daily summary counts EXITING as closed | EQ-15 | ISSUE |
| EM-P22 | `fire_now` re-entry and concurrency; the daily-loss fire under the fund manager's lock | EQ-06 | ISSUE |
| EM-P23 | unguarded fire steps: IN_PROGRESS and a 5 s retry; the boot recovery exception | EQ-04, EQ-03 | ISSUE |
| EM-P24 | the entry cancel sets CANCELLED without predicate or fill check | EQ-14 | ISSUE (latent) |
| EM-P25 | EOD's resume ends kills that others raised during the fire | EQ-02 | ISSUE; KNOWN DEFECT contested |
| EM-P26 | promotion quantity from the pre-cancel read; same-day restart after a failed `fire_now`; MIS and EOD both fill | EQ-19, EQ-05, EQ-20 | ISSUE; EQ-19 KNOWN DEFECT contested |

#### 6.2.2 STUDY UNKNOWN items allocated to EQ

| Item | Record | Result |
|---|---|---|
| EM-U03 | EQ-13, EQ-22 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| EM-U04 | EQ-09, EQ-22 | UNKNOWN / NOT ESTABLISHED (A07, A09 and A10's admission rules decide; occurrence) |
| EM-U05 (the EOD part) | EQ-03, EQ-21, EQ-22 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| EM-U07 | EQ-14, EQ-22 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| EM-U08 | EQ-19, EQ-22 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| EM-U09 | EQ-20, EQ-22 | UNKNOWN / NOT ESTABLISHED (occurrence) |

### 6.3 ISSUE and UNKNOWN records

##### EQ-01 — `eod_squareoff.auto_resume_kill_switch` is not read: EOD resumes the kill it set whatever the key says, while M22, its tests and the locked EOD4 make the resume conditional on the key (ISSUE; latent part)
- **Area and flow:** the end of `_fire` (EOD L536-544); the EOD constructor (EOD L120-160) and MAIN L3300-3319.
- **Issue category:** intended against actual (a configured value ignored); weakness (a configuration key without effect) (examined: flow and state, consistency).
- **Intended behaviour and source:** CFG L362 `auto_resume_kill_switch: true  # if true, resume SOFT_KILL after EOD fire completes` (IS-054); M22 EOD5 and EOD12: resume only if the SOFT_KILL was set by this module; `auto_resume_kill_switch` (default true) (IS-071, IS-075); its test: "kill_switch resumed to INACTIVE after fire (if auto_resume_kill_switch=true)" (M22 L246-247, IS-075); LD P2 ("NO 'namesake' config values", L257) and LD EOD12 (L1557-1563) (IS-201); LD EOD4: "if cfg.auto_resume_kill_switch is True AND _we_set_soft_kill is True, call kill_switch.resume()" (IS-094). HISTORICAL.
- **Actual code path:** EOD L536-544 (`if self._we_set_soft_kill: self._ks.resume(...)`); the key is not a constructor parameter; `core/config_loader.py` L645-649 (a field of a Pydantic model, only loaded).
- **Actual behaviour and effective value:** FACT: the resume depends only on `_we_set_soft_kill` (EM-S047). With the committed value true the behaviour coincides with the sources; with false it would not.
- **Evidence:** EM-S002, EM-S047; A02 K-14 (inherited, R).
- **Result and classification:** ISSUE (latent part: the divergence needs a value other than the committed one). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails for the divergence (the committed value true does not produce it). Not given.
- **Severity or impact:** latent: basis — only `auto_resume_kill_switch: false` would show a difference.
- **Owner:** A12 (EOD); A02 (the key; A02 K-14 as recorded).
- **Cross-reference:** EM-P08; A02 K-14; EQ-02.
- **Rama:** not needed.

##### EQ-02 — EOD's resume clears whatever kill state is active at the end of the fire, a HARD_KILL raised by another component during the fire included, although the sources want no other kill overridden (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the soft kill at the start of `_fire` (EOD L380-392) and the resume at its end (EOD L536-544); the kill switch's `soft_kill`, `hard_kill` and `resume` (KS L565-590, L700-735, L756-789; A13's code, contract only).
- **Issue category:** flow and state (a state cleared that another component set); intended against actual; consistency across components (examined: failure handling, weakness).
- **Intended behaviour and source:** LD EOD4: "If operator had previously HARD_KILL'd, we do not interfere"; its rationale "Conditional resume avoids overriding an operator's deliberate kill"; its decision text makes the stored flag the only condition ("... AND _we_set_soft_kill is True, call kill_switch.resume()") (IS-094); M22 EOD5 step 7: "Set kill_switch back to INACTIVE via resume() ONLY IF it was set to SOFT_KILL by THIS module (check stored flag). Don't auto-resume if operator had triggered hard_kill." (M22 L159-161, IS-071) and its test "kill_switch NOT auto-resumed if operator already had it in HARD_KILL (or different reason)" (M22 L248-249, IS-075); the kill switch's `resume` docstring: "Manual operator action only" (KS L756-765, IS-043). HISTORICAL.
- **Actual code path:** EOD L380-392 (`_we_set_soft_kill` set when `is_active("any")` was false at the start); KS L573-577 (a later `soft_kill` on SOFT is a no-op); KS L721-733 (`hard_kill` escalates SOFT to HARD); EOD L536-544 → KS L756-789 (`resume` sets INACTIVE from any state other than INACTIVE).
- **Actual behaviour and effective value:** FACT: when EOD set the soft kill, its resume runs at the end of the fire and sets INACTIVE even if, during the fire (2 s pause, up to 120 s grace, the sweep), another component escalated to HARD_KILL (EM-S047). FACT: a soft kill asked for by another component during the fire is a no-op while EOD's is active (KS L573-577), so it is not stored, and after the resume nothing holds it. INTERPRETATION: a HARD_KILL raised in that window is cleared by EOD; the next boot then sees no same-day kill to halt on (SN-S110).
- **Evidence:** EM-S041, EM-S047; SN-S083, SN-S110; the lines above.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT contested: (a) holds: the `_we_set_soft_kill` guard exists to avoid overriding another kill; (b) fails on the reading of section 1.6 (the other kill must be raised by another thread during the fire) and holds if the case is taken as "another kill is active at the resume", because `resume` sets INACTIVE from any state; (c) holds: HARD_KILL is raised by system components only (MAIN L736; OP L1545, L3803; FM L1025, L2495; DH L243), on other threads, and the fire lasts at least 2 s and up to the 120 s grace; (d) holds: the outcome contradicts M22 EOD5 step 7, the rationale of LD EOD4 and the `resume` docstring; LD EOD4's decision text and M22's test speak only of an earlier kill, which the code respects (EOD L382). Not given; both outcomes stated (section 15.3). On a normal day the force-close soft kill is already active at 15:17, EOD sets none and does not resume (SN-S083); the case is reached on a day the force close had not fired before 15:17 or on a `fire_now`.
- **Severity or impact:** not minor: a HARD_KILL can be cleared without an operator. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD's resume); A13 (the kill states and `resume`, unchanged).
- **Cross-reference:** EM-P25; EQ-01; EJ-08 (the force-close kill held after EOD).
- **Rama:** not needed to classify.

##### EQ-03 — The IN_PROGRESS restart recovery fires at any time of the day that the start gates let through, before the startup reconcile, on the boot thread, and an exception from the due-branch recovery fire ends the start-up (ISSUE)
- **Area and flow:** `_check_restart_recovery` (EOD L1736-1887) from `post_wire_init` (MAIN L3866), before the startup `reconcile_once` (MAIN L3880) and sweep (MAIN L3891).
- **Issue category:** failure handling (restart recovery); flow and state (step order); intended against actual (a conflict the code resolves one way, IC-04) (examined: logic, weakness).
- **Intended behaviour and source:** EOD9 (docstring, EOD L27-28; M22 EOD9 and its tests L265-268; LD EOD9): recovery only before 15:30, "After 15:30 broker RMS auto-square-off should have fired; placing additional MARKET orders risks double-exit" (IS-013, IS-073, IS-075, IS-096); LD EOD3: "if row exists for today, set flag (no re-fire)" (IS-094); LD EOD8: "INSERT OR REPLACE so recovery fire on same date overwrites the partial row" (L1504, IS-096); the later M-3 write-ahead text: "status=IN_PROGRESS -> prior fire crashed; recover (fire again)" (EOD L1740-1744, IS-016 family; undated in the file). HISTORICAL. Conflict IC-04: M-3's unqualified IN_PROGRESS recovery against LD EOD3 (no re-fire when a row exists) and EOD9's 15:30 rationale.
- **Actual code path:** EOD L1777-1815 (IN_PROGRESS: CRITICAL, flag, `_fire(recovery_fire=True)` with no due-time or market-close check; failure kept with CRITICAL and an alert); EOD L1879-1887 (the due branch: `_fire` with no `try`); MAIN L3866 outside any `try` in `_main_locked`, L2187-2190.
- **Actual behaviour and effective value:** FACT: when the day's row is IN_PROGRESS, a start between 08:00 and 18:15 (or with a bypass) runs a full fire, synchronously on the boot path (2 s pause, up to 120 s grace), before the startup reconcile and sweep, if the HALT gate lets it through (EM-S064, EM-S065; MAIN L2157-2176, L2260-2290). The gate stops every start while a kill of that day is stored; it first clears a scheduled kill (the 15:15 one or EOD's own) when no OPEN, PARTIAL or PENDING_FILL trade exists (KS L388-404, L431-441). So without `--resume` the recovery meets an open trade only if no kill had been stored before the crash (EQ-23). FACT: an exception from the due branch's fire ends the start-up; the row stays IN_PROGRESS with zero counts, so the next start fires again (EM-S065, EM-S077).
- **Evidence:** EM-S041, EM-S064, EM-S065, EM-S077.
- **Result and classification:** ISSUE (including a conflict between sources that the code resolves one way, IC-04). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails: M-3's text supports the IN_PROGRESS fire, so the outcome does not contradict every source. Not given.
- **Severity or impact:** not minor: exit orders can go out after the close, with `--resume` at any hour (it also bypasses the start window) and up to 18:15 when no kill was stored; otherwise PASS 2 has no row and only the residual sweep can place an order; an exception in the due branch ends the start-up. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U05).
- **Owner:** A12 (EOD); A01 (the boot order and its guards; A01 C13 and C15 as recorded, inherited).
- **Cross-reference:** EM-P16, EM-P23; A01 C13, C15 (section 4); EQ-21. EQ-23.
- **Rama:** not needed to classify.

##### EQ-04 — Unguarded steps of the fire leave the log row IN_PROGRESS with zero counts and, on the scheduled path, the poll re-runs the whole fire every 5 s while the error lasts, against M-3's "no auto-retry loop" (ISSUE)
- **Area and flow:** `_fire` (EOD L326-570) on the scheduled path (`check_and_fire`, EOD L202-236; the poll, EOD L290-312).
- **Issue category:** failure handling (an exception path that repeats orders' preparation and kill calls; no safe stop) (examined: flow and state, intended against actual).
- **Intended behaviour and source:** M-3: "Recovery of a recovery that also fails stays IN_PROGRESS and alerts the operator (no auto-retry loop)" (EOD L358-362, IS-016); `check_and_fire`'s comment: "If _fire() later raises, we reset the flag ... so check_and_fire() can retry on the next poll" (EOD L224-226, IS-016). HISTORICAL; the two texts describe different paths and neither bounds the scheduled retry.
- **Actual code path:** EOD L380-392 (kill calls, unguarded; `soft_kill` raises on a failed persist, KS L589-590), L873, L1063 (the two store reads that start PASS 1 and PASS 2, unguarded); EOD L229-235 (reset and re-raise); EOD L300-306 (the poll calls again every 5 s).
- **Actual behaviour and effective value:** FACT: an exception from one of those steps ends `_fire` with the write-ahead row IN_PROGRESS and zero counts and skips every later step; the scheduled path resets the flag and the poll calls `_fire` again every 5 s, each time re-writing the row (EM-S077). INTERPRETATION: a persistent failure (for example the kill-switch persist failing) repeats the clears, the write-ahead and the soft-kill attempt every 5 s until it clears or the process ends; the steps that would place exits are not reached while the error is before them. INTERPRETATION: when the failing step is PASS 2's store read (L1063), PASS 1 has already cancelled the SL and TGT legs; the open positions then have no stop and no exit until a later try reads them or the reconciler's next cycle places a new stop (G5b, ORC L999-1005, L3159-3404), which the next try cancels again. FACT: on the scheduled path nobody is alerted; the poll only logs the exception (L300-306).
- **Evidence:** EM-S041, EM-S077.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails (a raising step is not certain). Not given.
- **Severity or impact:** not minor: the close's alerting relies on the row and the summary, which are skipped. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD); A13 (the kill persist, unchanged).
- **Cross-reference:** EM-P23; EQ-03.
- **Rama:** not needed.

##### EQ-05 — A same-day restart after a mid-day `fire_now` with failures skips the 15:17 run, whereas in the same process those failures re-arm it; a re-armed 15:17 fire replaces the `fire_now` row (ISSUE)
- **Area and flow:** `fire_now`'s re-arm (EOD L282-287) against the restart recovery's COMPLETE branch (EOD L1763-1775) and the one-row-per-date log (SS L1358-1406).
- **Issue category:** flow and state (two routes give different outcomes for the same day); consistency across components (examined: intended against actual, failure handling).
- **Intended behaviour and source:** M-O5 (22-Jul): reset the flag "when positions_failed>0 or cancels_failed>0" so the 15:17 squareoff runs (IS-123); EOD9 and LD EOD3: a row with failures gives a WARNING, no re-fire (IS-013, IS-094); LD EOD8: one row per trading day, "INSERT OR REPLACE so recovery fire on same date overwrites the partial row" (L1504, IS-096); against it "One row per fire" (EOD L26, IS-013; M22 L179, IS-204; IC-23). HISTORICAL; M-O5 is later than EOD9 and does not name the restart path (IC-05).
- **Actual code path:** EOD L282-287; EOD L1763-1775; SS L1358-1368, L1386-1406.
- **Actual behaviour and effective value:** FACT: in-process, failures in a `fire_now` re-arm the 15:17 fire; after a restart the same day, the `fire_now`'s COMPLETE row (with failures) sets the flag and only a WARNING is logged; a re-armed 15:17 fire replaces the earlier row and its counts (EM-S064).
- **Evidence:** EM-S039, EM-S064.
- **Result and classification:** ISSUE (a later source, M-O5, not carried to the restart route; IC-05). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (EOD9 supports the restart route's outcome). Not given.
- **Severity or impact:** not minor: intraday positions left by a failed `fire_now` are not retried at 15:17 after a restart; the replaced row loses the earlier fire's counts. Occurrence: UNKNOWN / NOT ESTABLISHED (no daily-loss breach is evidenced; IS-123 records "0 daily-loss breaches in 30 d" as HISTORICAL).
- **Owner:** A12.
- **Cross-reference:** EM-P26 (part ii); EQ-06, EQ-07.
- **Rama:** not needed.

##### EQ-06 — `fire_now` has no re-entry guard: it sets the flag without testing it and runs `_fire` outside the lock, so it can run concurrently with, or after, another fire; the daily-loss `fire_now` runs synchronously inside the fund manager's lock on the thread that released capital (ISSUE)
- **Area and flow:** `fire_now` (EOD L238-288) from the daily-loss callback (MAIN L774-815), invoked by `FundManager.release_used` (A09's code at the interface).
- **Issue category:** flow and state (the same item processed concurrently or twice); failure handling (a long blocking call under a shared lock) (examined: intended against actual, consistency).
- **Intended behaviour and source:** EOD's docstring: "with the lock already ensuring single execution" (EOD L330-331, IS-015); M22 EOD10: `fire_now` "marks _fired_for_date" (IS-074); LD EOD2: `fire_now` "bypasses all time/holiday gates; logs CRITICAL; marks the already-fired flag" (L1419-1420, IS-094); MIS's serialisation note: overlap of two exit passes reverses positions (IS-005, by analogy only). HISTORICAL.
- **Actual code path:** EOD L269-274 (flag set without a test; `_fire` outside the lock); EOD L229-230; MAIN L774-815 (no guard); FM L354, L1261, L1345-1361 (the callback inside the `RLock`, A09's); OP L1767-1786, L2449, ORC L1366, L2470, `orders/cnc_gtt_monitor.py` L582 (the releasing threads).
- **Actual behaviour and effective value:** FACT: a `fire_now` during another fire starts a second concurrent `_fire`; one after a completed fire runs a full second fire (EM-S039). FACT (A09 interface): the callback runs on every release while the day's realised net is at or below the limit, on the releasing thread with the fund manager's lock held; on the order monitor's thread no order status is polled during the fire, on which EOD's 2 s pause relies (EM-S039, EM-S043). INTERPRETATION: two concurrent fires can place two exits for one position (the E.5 filter reads the broker before either exit fills).
- **Evidence:** EM-S039, EM-S040, EM-S043.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails (concurrency is not certain). Not given. Whether `reset_daily_pnl` changes the read that re-triggers the callback is A09's (EM-S039).
- **Severity or impact:** not minor: duplicate exits and a blocked fund manager during the fire are possible. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD); A09 (the callback's invocation, unchanged).
- **Cross-reference:** EM-P22; EQ-05, EQ-07.
- **Rama:** not needed to classify.

##### EQ-07 — A mid-day `fire_now` resets the daily P&L mid-day and, when it succeeds, blocks the 15:17 run; between EOD's resume and the callback's own soft kill the kill state is INACTIVE (ISSUE, with MATCH parts)
- **Area and flow:** the daily-loss callback (MAIN L774-815) and `fire_now` (EOD L238-288).
- **Issue category:** intended against actual (a source that says the reset must not move earlier); flow and state (examined: failure handling, consistency).
- **Intended behaviour and source:** CFG L49-53: 15:17 "does the WAL checkpoint and fund_manager.reset_daily_pnl, so it must NOT be moved earlier: any 15:07-15:17 realised P&L would be booked AFTER the day's RESET_PNL row" (IS-050); M-O5: the flag "STAYS set on full success" (IS-123); B1: a re-armed fire writes a second RESET_PNL row (IS-123); M22 EOD10: `fire_now` "Does NOT skip the kill_switch SOFT_KILL step" (M22 L199, IS-074). HISTORICAL. Conflict IC-06: the configuration comment against M-O5's acceptance of a mid-day reset.
- **Actual code path:** EOD L530-534 (`reset_daily_pnl`), L536-544 (resume), L271, L282-287 (flag); MAIN L811-814 (the callback's soft kill after `fire_now` returns).
- **Actual behaviour and effective value:** FACT: a successful daily-loss `fire_now` resets the daily P&L at that time and keeps the flag, so the scheduled 15:17 fire (with its sweep, WAL checkpoint and reset) does not run that day (EM-S040, EM-S041). FACT: if the fire set the soft kill it resumes it; the callback then sets its own soft kill (EM-S040).
- **Evidence:** EM-S039 to EM-S041.
- **Result and classification:** ISSUE, with MATCH parts (the flag staying set on success, as M-O5 states; the soft-kill step kept, as M22 EOD10 states). ISSUE parts: (i) the reset runs mid-day, against CFG L49-53 (IC-06); (ii) a short INACTIVE window between the resume and the callback's soft kill. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (M-O5 supports the outcome). Not given.
- **Severity or impact:** not established (the effect of the reset on the daily-loss gate is A09's).
- **Owner:** A12 (EOD; the callback's EOD call); A09 (the reset's effect, unchanged); A13 (the kill).
- **Cross-reference:** EM-P17; EQ-05, EQ-06.
- **Rama:** not needed to classify.

##### EQ-08 — EOD's MARKET orders (the no-LTP fallback and every promotion) carry no `market_protection`, which the broker's published rule from 1-Apr-2026 and the legacy's own records say is rejected (ISSUE, with a MATCH part; OPEN FOR RAMA)
- **Area and flow:** PASS 2's exit placement (EOD L1300-1308) and `_promote_limits_to_market` (EOD L1592-1722).
- **Issue category:** intended against actual (an external rule; the legacy's own design); failure handling (examined: consistency across components, weakness).
- **Intended behaviour and source:** FACT (web, 21-Dec-2026): market orders require a non-zero market protection from 1 April 2026, "otherwise they will be rejected" (IS-151); the reconciler's T2 classifier treats "market orders without market protection" as TERMINAL (ORC L2712-2725, IS-028); the 03-Sep design: "The no-LTP fallback must NOT be raw MARKET ... guaranteed to be rejected" (IS-118); the 03-Sep incident: EOD "converts — the 26 successful 15:17 exits are LIMIT" (IS-117). Earlier: LD EOD5 "MARKET orders guarantee fill" and M22 EOD5 (MARKET exits) (IS-095, IS-071), written before the rule. HISTORICAL apart from the web fact.
- **Actual code path:** EOD L1134-1150 (a quote failure sends every row MARKET); L1300-1308 (`place_order` without `market_protection`); L1666-1700 (promotion MARKET, no protection); ZA L639-654 (the field omitted when None; A04's).
- **Actual behaviour and effective value:** FACT: with an LTP the first exit is a LIMIT at LTP ∓ 1 % (MATCH part, EQ-36); without one, and at every promotion after the 120 s grace, the order is a MARKET without `market_protection` (EM-S051, EM-S056, EM-S059; SN-S090). INTERPRETATION: under the published rule those MARKET orders are rejected; whether any was rejected on a given day is UNKNOWN / NOT ESTABLISHED (SN-U03).
- **Evidence:** EM-S051, EM-S056, EM-S058, EM-S059; SN-S090 to SN-S093.
- **Result and classification:** ISSUE, with a MATCH part (the LIMIT first phase). FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds; (c) not established: the broker's answer is established only from a published page and legacy HISTORICAL records, not from the documented set-up (the A09 reading). Not given.
- **Severity or impact:** not minor: an unfilled EOD LIMIT is promoted to an order the broker rejects, leaving the intraday position to the broker's own square-off.
- **Owner:** A12 (EOD); A04 (the adapter field, unchanged).
- **Cross-reference:** EM-P11; SN-P11 (disposed of in section 8.2.1 to this record and AR-16); RC-P15 (AR-16). EQ-24 (the 15:15-15:20 window). IC-16 (the type of EOD's first exit).
- **Rama:** OPEN FOR RAMA: question Q-03 (whether EOD's MARKET fallback should exist at all, with protection, or be replaced by an escalation).

##### EQ-09 — EOD keys broker quantities by symbol and drops the sign; the promotion re-reads positions with no product filter; two OPEN intraday trades in one symbol would each take the whole broker quantity; a direction other than "LONG" exits with BUY (ISSUE, with latent parts; KNOWN DEFECT contested)
- **Area and flow:** `_exit_open_positions` (EOD L1070-1094, L1257-1260, L1169) and `_promote_limits_to_market` (EOD L1612-1616).
- **Issue category:** logic (sign and quantity); consistency across components (the reconciler defaults an empty direction to LONG, RC-S015) (examined: flow and state, weakness).
- **Intended behaviour and source:** LD EOD6: side from direction, quantity from `qty_filled` (IS-095), replaced in the code by Audit 5.2: the broker's quantity when it was read (EOD L1053-1058, IS-196; IC-15); M25 RC19: positions carry product and side (IS-079); M-O5: "the E.5 broker-position filter re-queries broker truth so a retry cannot double-square" (IS-123). HISTORICAL. FIX-015 in the same module: "EOD6 design mandates DELIVERY (CNC/NRML) positions are never touched ... we must exclude delivery to avoid using their qty or symbol presence" (EOD L1073-1077); the promotion's docstring: "Trades whose LIMIT fully filled during the grace window are skipped" (L1606-1607) (IS-236); the legacy item M-O4 on the promotion: "has no product filter" (04-Jul), "OPEN | 0 fix commits" (14-Jul), "LOW but LIVE NOW, not behind the delivery flip", consequence "HIGH (naked reverse ...)" (22-Jul) (IS-235); on the sign: H5b of 07-Aug and the 24-Jul note ("A mechanism that could take −1 → −2 would be a real defect regardless of size —", which goes on that the EOD path is not that mechanism for a correctly labelled short) (IS-231). HISTORICAL.
- **Actual code path:** EOD L1070-1094 (`{symbol: abs(qty)}` for MIS and CO rows); L1257-1260 (broker quantity used when read); L1169 (SELL for "LONG", BUY otherwise); L1612-1616 (no product filter).
- **Actual behaviour and effective value:** FACT: as stated in the title (EM-S049, EM-S052, EM-S057, EM-S059). INTERPRETATION: a broker position whose sign is opposite to the local direction (for example after an oversell) is exited in the local direction for its absolute size, doubling it; a promotion counts a CNC quantity of the same symbol; two trades in one symbol over-close. INTERPRETATION (the promotion): when a LIMIT has filled in the grace window and the broker shows another row for the symbol (a human's CNC trade, or the -N row of a delivery sale of that day), the promotion takes that row for the remainder and sends a MIS MARKET order for its size in the exit direction (EOD L1612-1616, L1633-1641, L1663-1671). The residual sweep skips the symbol, because it was handled in the same fire (L1419, L1461).
- **Evidence:** EM-S049, EM-S052, EM-S055, EM-S057, EM-S059; RC-S015.
- **Result and classification:** ISSUE, with latent parts. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT contested for the promotion: (a), (b) and (d) hold (the filled-LIMIT test fails for certain when a second row exists; every source found says that nothing is to be sent); (c) holds if FIX-015's comment, the docstring and the 22-Jul record (HISTORICAL: the case can arise) are enough, and is not established under the reading that a same-symbol CNC position at 15:17 must be shown under the documented set-up. For the other parts: (c) not established (a sign reversal or two same-symbol intraday trades). Not given; both outcomes stated (section 15.3).
- **Severity or impact:** not minor for the promotion: a position in the wrong direction after 15:17. Latent for the other parts: basis: each needs a state (a reversed position, two trades in one symbol) that the committed admission rules are not established to produce (EM-U04).
- **Owner:** A12; A07, A09, A10 (admission of a second same-symbol trade; their records unchanged).
- **Cross-reference:** EM-P09; EM-U04; AR-01 (the reconciler's symbol-keyed snapshot). AR-29 (the CNC row of a delivery sale).
- **Rama:** not needed.

##### EQ-10 — EOD rounds its LIMIT price to two decimals and relies on the adapter's tick snap, whose fallback tick is 0.05 when the tick is unknown, while the residual exits price to the tick themselves (ISSUE (minor, latent))
- **Area and flow:** the LIMIT price (EOD L1275-1285) and the adapter's snap (ZA L564-569, L1383-1463; A04's).
- **Issue category:** logic (rounding); consistency across components (two pricing routes in one module) (examined: weakness).
- **Intended behaviour and source:** CFG L364 `limit_aggressive_pct: 0.01  # LTP ± 1% for the initial exit limit` (IS-054); the 03-Sep design RC-1: one exit constructor `marketable_limit_price(side, ltp, EMERGENCY_EXIT_BUFFER_PCT, tick)` (IS-118). HISTORICAL.
- **Actual code path:** EOD L1275-1285 (`round(ltp*(1∓0.01), 2)`); EOD L1516-1590 (residual exits through `marketable_limit_price`); ZA L564-569 (A04's snap; the comment at ZA L566 against its fallback is A04's).
- **Actual behaviour and effective value:** FACT: two pricing routes in EOD; the PASS 2 LIMIT relies on the adapter for tick validity (EM-S055, EM-S061).
- **Evidence:** EM-S055, EM-S061.
- **Result and classification:** ISSUE (minor, latent). FACT; HISTORICAL. KNOWN DEFECT considered: (a) holds (the snap with its fallback tick); (c) not established (an unknown tick with a true tick other than 0.05). Not given.
- **Severity or impact:** minor and latent: basis — the adapter snaps every LIMIT price to a tick before sending; only an unknown tick with a tick other than 0.05 differs, and the price stays marketable (1 % from the LTP).
- **Owner:** A12 (EOD's route); A04 (the snap, unchanged).
- **Cross-reference:** EM-P10; A02 K-07 (inherited, section 4).
- **Rama:** not needed.

##### EQ-11 — A tracking or `orders`-row failure after the exit was placed is handled as a failed exit: the trade is marked EOD_EXIT_FAILED and counted failed while its exit is working; on a `fire_now` that count re-arms a second fire (ISSUE (latent))
- **Area and flow:** PASS 2's per-row `try` (EOD L1300-1376).
- **Issue category:** failure handling (a success reported as a failure; a retry that can repeat an order) (examined: flow and state).
- **Intended behaviour and source:** LD EOD5: MARKET exit, tracking, "INSERT OR IGNORE into orders (leg='EOD')"; "On any failure: log CRITICAL, _mark_exit_failed(), continue (never abort the loop)." (L1464-1466, IS-095); M-O5: failures re-arm the 15:17 run (IS-123). HISTORICAL.
- **Actual code path:** EOD L1300-1350 (placement, `track`, insert in one `try`); L1360-1376 (failure handling); L1398-1403, L1662-1716 (the promotion's counts and its own `try`).
- **Actual behaviour and effective value:** FACT: an exception after the order was placed marks the trade EOD_EXIT_FAILED and counts it failed although its exit works (EM-S056). After a failed `track` the LIMIT is neither watched nor promoted. After a failed insert it is watched and promoted without a row; if that promotion fails, the trade is counted failed a second time and one is taken from the succeeded count, to which it was never added (L1398-1403). The promotion's own `try` has the same defect: a MARKET order that was placed counts as a failed promotion when `track` or its insert fails (L1662-1716). INTERPRETATION: on a `fire_now` the failure count re-arms the 15:17 fire, which may place a second exit if the first has not filled when E.5 reads the broker.
- **Evidence:** EM-S039, EM-S056.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established (a tracking or insert failure after a successful placement is not established under the documented set-up; the A03 record of the same fact, R-05, reads (c) as failing). Not given.
- **Severity or impact:** latent: basis — needs a store write failure after a successful placement.
- **Owner:** A12.
- **Cross-reference:** EM-P12; EQ-05. A03 R-05 (inherited).
- **Rama:** not needed.

##### EQ-12 — The CO square-off: a missing entry broker ID raises instead of the commented "fall through to MARKET reverse", and the "<entry>_CO_CANCEL" marker row is written 'OPEN' with no broker ID of its own and is not tracked, although the comment says the order monitor will pick it up (ISSUE (minor, latent))
- **Area and flow:** the CO branch of PASS 2 (EOD L1166-1233).
- **Issue category:** intended against actual (a comment the code contradicts); flow and state (a status never updated) (examined: weakness).
- **Intended behaviour and source:** EOD L1174-1177 ("fall through to MARKET reverse") and EOD L1209-1214 ("order_monitor will pick up CANCELLED + qty_filled=0 on poll") (IS-018); EOD6 (CO positions are exited, IS-013). HISTORICAL. The CO route is unreachable at the committed wiring (A10 AS-01, as recorded; "CO has never been placed in production", MIS L86-87, HISTORICAL).
- **Actual code path:** EOD L1173-1186; L1198; L1216-1233.
- **Actual behaviour and effective value:** FACT: as stated in the title (EM-S053, EM-S054). FACT: no poll of the running process moves the row; once the trade is terminal the stale-order sweep, or on a later day `eod_cleanup` (EC L148-157), sets it CANCELLED; after a restart the monitor polls an ID that is no broker order.
- **Evidence:** EM-S053, EM-S054; RC-S067.
- **Result and classification:** ISSUE (minor, latent). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails (the committed wiring produces no CO trade, A10 AS-01). Not given.
- **Severity or impact:** minor and latent: basis — no CO trade is produced at the committed wiring.
- **Owner:** A12.
- **Cross-reference:** EM-P13; A10 AS-01 (as recorded). A03 R-06 (inherited).
- **Rama:** not needed.

##### EQ-13 — EOD's PASS 1 cancels no working entry order, whole or part-filled, because it reads trades in PENDING_FILL, while the trade of a working entry is PENDING (FIX-071) (ISSUE; KNOWN DEFECT (provisional))
- **Area and flow:** `_cancel_pending_entries` (EOD L399-400, L864-945) in every fire; above all the mid-day `fire_now` of the daily-loss callback (MAIN L774-815); `_cancel_pending_exit_legs` (EOD L947-1025) for the part-filled case.
- **Issue category:** intended against actual; flow and state (a status that another step has replaced; partial-fill handling); consistency across components (examined: failure handling).
- **Intended behaviour and source:** M22 EOD5 step 3: "Cancel all pending intraday entry orders" (L134, IS-071) and its test "Pending INTRADAY orders cancelled" (L250, IS-075); M22 EOD1: "Cancels pending intraday orders first, then exits filled positions with staggered MARKET orders." (L88-90, IS-070); LD EOD5 step 1 (IS-095); the daily-loss callback's docstring and alert: "Cancel pending entries → Market-close all positions → SOFT_KILL" (MAIN L767, L787) and EOD L866: "Cancel all pending intraday entry orders" (IS-197); the force-close comment: "force-cancel all pending entries" (CFG L738-740, IS-059). HISTORICAL.
- **Actual code path:** OP L1060-1071 (the trade is set PENDING before the broker call), L4637-4706 (the ENTRY row after it); `orders/order_manager.py` L236 (the only production write of PENDING_FILL), L393-421 (OPEN at the fill, whole or in part); SS L1015-1039 (`t.status = 'PENDING_FILL'`); EOD L873-874; SS L1135-1167 (SL and TGT legs only); OM L910-940.
- **Actual behaviour and effective value:** FACT: PASS 1's query returns no row for an entry that is working at the broker, unless the FIX-071 status write failed (a WARNING); PASS 1 then counts 0 entries and 0 failures. FACT: no code sets a trade to PARTIAL (repository search; `docs/design/terminal_state_write_guard_design_07jul2026.md` L38 says the same); a part-filled entry's trade is PENDING until the order monitor cancels the remainder at the first partial fill and the trade becomes OPEN. INTERPRETATION: if that cancel is refused, the order is no longer watched and the trade stays PENDING (OM L931-939), so neither PASS 1 nor PASS 2 sees it. INTERPRETATION: a working entry stays live through the fire; if it fills before the residual sweep, that sweep may flatten it (EOD L1409-1423); if it fills later, a new position (with the stop and target that the fill handler places) stands after the "Market-close all positions", and when no failure was counted the 15:17 run is off for the day (EQ-07). FACT: when the daily-loss callback runs on the order monitor's own thread, the monitor's 60 s entry timeout is not handled until the fire ends (EM-S039). At 15:17 the case needs an entry that outlived the 15:15 force close (OM L827-858).
- **Evidence:** EM-S039, EM-S041, EM-S044, EM-S045; SN-S081; the lines above; the A10 AUDIT's IC-027 and AL-14 (the same status rule).
- **Result and classification:** ISSUE; KNOWN DEFECT (provisional). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT test: (a) holds: PASS 1 and its query are the mechanism; (b) holds: `= 'PENDING_FILL'` can never match a trade that the placer has set to PENDING; (c) holds: every source names pending entries, and an entry can be working when the daily-loss callback fires; (d) holds: no source supports leaving it (FIX-182's comment, EOD L1409-1413, only deals with the consequence). Given (provisional), for ChatGPT's review. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U03).
- **Severity or impact:** not minor: orders and positions: a position can open or grow after the square-off.
- **Owner:** A12 (EOD's cancel); A03 (the query, P-07) and A10 (FIX-071), unchanged; A04 (the 15:15 cancel, unchanged).
- **Cross-reference:** EM-P14; EM-U03; EQ-06, EQ-07, EQ-14, EQ-18; AR-14 (CHECK6's query has the same predicate, SS L1875-1901); A03 P-07; A10 IC-027, AL-14; A01 C23; section 13 (a STUDY addition; also at RC-S044 and SN-S054).
- **Rama:** not needed to classify.

##### EQ-14 — EOD's entry cancel sets the trade and its ENTRY row CANCELLED with no status predicate and without reading the filled quantity, then releases the reservation (ISSUE (latent))
- **Area and flow:** `_cancel_pending_entries` (EOD L864-945).
- **Issue category:** flow and state (premature closure; a status set over a newer one); failure handling (examined: intended against actual, consistency).
- **Intended behaviour and source:** M22 L137-138: "On success: state_machine transition to CANCELLED, fund_manager.release(reservation_id, "EOD_CANCEL")" (IS-071); LD EOD10: "ENTRY order cancellations update trades.status='CANCELLED' directly in DB." (IS-095); FIX-063: a fill that arrives as the cancel is sent shall "Appear in the OPEN positions query below" (EOD L417-423, IS-016); FIX-182 (EOD L1409-1413, IS-019). HISTORICAL.
- **Actual code path:** EOD L884-905 (two UPDATEs without a status predicate; no filled-quantity read); the release by `get_reservation_id_for_signal`.
- **Actual behaviour and effective value:** FACT: as stated (EM-S044). INTERPRETATION: an entry that filled in part, or whose fill moved the trade to OPEN or PARTIAL after the read, ends CANCELLED with its reservation released while a broker position exists; the residual sweep may flatten it later in the fire (EM-S060). FACT: at the baseline PASS 1 reaches this write only for a trade left in PENDING_FILL by a failed FIX-071 write (EQ-13). FACT: CANCELLED is terminal (SCH L291-299), so after PASS 1's write a late fill can no longer be recorded as OPEN, and PASS 2 does not see it, against FIX-063's text; the fill handler then finds no reservation and `commit_to_used` raises a HARD_KILL (FM L935-939, L1025), which EOD's own resume can clear (EQ-02). FACT: an exception between the CANCELLED commit and the release leaves the reservation held (A09 FL-12, inherited).
- **Evidence:** EM-S044, EM-S060.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (FIX-063's pause and second read); (b) fails (a racing fill is not certain); (c) fails (the write is reached only after a failed FIX-071 write). Not given. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U07).
- **Severity or impact:** latent: basis: the write is reached only after a failed FIX-071 write; otherwise not minor (stored status, capital, a kill).
- **Owner:** A12.
- **Cross-reference:** EM-P24; EM-U07; AR-14 (CHECK6's similar blind write). EQ-13; A03 R-02 and A09 FL-06, FL-12 (inherited).
- **Rama:** not needed.

##### EQ-15 — The daily summary counts EXITING trades as closed (ISSUE)
- **Area and flow:** the daily summary (EOD L576-862).
- **Issue category:** consistency across components (and across sources: the meaning of a status); intended against actual (examined: logic).
- **Intended behaviour and source:** the stuck-EXITING design: EXITING is an active exit, not a close (SYSTEM_MAP L1885-1897, IS-124); SCH L155-157: EXITING is "transitional". Against it FIX-182: "EXITING covers a close still in flight at EOD" (EOD L576-582) and ""closed" now spans CLOSED / CLOSED_MANUAL / EXITING so manual and RMS closes appear in the summary" (EOD L653-656) (IS-198). HISTORICAL. Conflict IC-17.
- **Actual code path:** EOD L582 (CLOSED, CLOSED_MANUAL and EXITING as closed); a missing `net_pnl` counts 0.0. EOD L630-644 (the human-order lookup filters by `DATE(ts)`, the UTC date).
- **Actual behaviour and effective value:** FACT: an EXITING trade is reported as a closed trade with net 0.0 if `net_pnl` is unset (EM-S063). FACT: `DATE(ts)` in the human-order lookup gives the UTC date, so a row stamped before 05:30 IST falls on the day before (latent; A03 R-12, inherited).
- **Evidence:** EM-S063; RC-S026 to RC-S029.
- **Result and classification:** ISSUE (a conflict between sources that the code resolves one way). FACT; HISTORICAL. KNOWN DEFECT considered: (a) holds (the status set is the mechanism and does what FIX-182 says); (d) fails (FIX-182 supports the outcome). Not given.
- **Severity or impact:** not minor: the operator's daily summary can report a trade as closed that is still open (operator awareness).
- **Owner:** A12.
- **Cross-reference:** EM-P18; AR-30 (stuck EXITING). A03 R-12 (inherited); EJ-14 (the after-close checks and EXITING).
- **Rama:** not needed.

##### EQ-16 — Texts of the EOD module that the code does not follow: the unused state machine and its "Register exit order with state_machine"; the docstring's fire order and the duplicated "Step 8" labels (ISSUE (minor))
- **Area and flow:** the EOD constructor (EOD L137) and `_fire`'s texts (EOD L21-22, L459, L536, L1048).
- **Issue category:** intended against actual (documentation); weakness (an unused dependency) (examined: consistency).
- **Intended behaviour and source:** EOD5 docstring: "soft_kill -> cancel entries -> exit positions -> log summary -> publish EodSquareoffComplete -> optional resume" (EOD L21-22, IS-013); EOD L1048 (IS-017). HISTORICAL. LD EOD10 (L1527-1540, IS-095): leaving the state machine out is a stated deviation for cancelled ENTRY orders; it does not cover "Register exit order with state_machine".
- **Actual code path:** EOD L137 (stored, never used); L326-570 (order: clears and write-ahead before the soft kill; reset between publish and resume; summary after resume).
- **Actual behaviour and effective value:** FACT: as stated (EM-S037, EM-S042). FACT: texts of a broker square-off at 15:20 remain at EOD L423, L1047, L1162, L1625, L1712, LD P1 (L223) and `docs/CONFIG_GUIDE.md` L194, although CFG L54-57 says that 15:20 matches none of the broker's published cutoffs (AM-10). FACT: `EodSquareoffComplete` is published before the P&L reset and the resume, although the event's text says "after the full EOD fire sequence completes" (EV L173-176; EOD L512-536; A01 M-12, inherited).
- **Evidence:** EM-S037, EM-S041, EM-S042.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails.
- **Severity or impact:** minor: basis — no order, state or alert depends on the texts or the unused field.
- **Owner:** A12.
- **Cross-reference:** EM-P07 (EOD part). A01 M-12 (inherited).
- **Rama:** not needed.

##### EQ-17 — EOD's exits close no local trade by themselves in the process that placed them: the trade stays OPEN until CHECK1 marks it CLOSED_MANUAL (exit reason MANUAL), against EOD1's "PositionClosed via order_monitor fill flow" and the vocabulary's table, which names `eod_squareoff` as the writer of OWN_EOD (ISSUE; the follow-up owner stays OPEN FOR RAMA under OIR A11-03)
- **Area and flow:** EOD exits (EOD L1300-1350, L1683-1700, L1516-1590) and the close of the local trade (ORC L1194-1498; A11's fill handler at the interface).
- **Issue category:** intended against actual; flow and state (closure without the stated route); incorrect closure-source attribution (examined: consistency across components).
- **Intended behaviour and source:** EOD1 docstring: "Publishes PositionClosed via order_monitor fill flow (not directly)" and "Does NOT call fund_manager on exit fills (order_monitor's flow)" (EOD L11-13, L36-40, IS-013); M22 L271-272: the fund manager is called on the fill by the order monitor (IS-075); the closure-source table: OWN_EOD, "our EOD square-off leg filled", written by `eod_squareoff` (IS-112); OP L403-404: EOD "is a valid value today even though eod_squareoff does not currently populate _fill_map" (IS-200). HISTORICAL.
- **Actual code path:** EOD L1312-1323 (`track(leg="EOD")`); `orders/order_manager.py` L148-163; OP L1774-1780 (orders not in `_fill_map` ignored); ORC L1230-1258, L1339-1343, L1365-1430.
- **Actual behaviour and effective value:** FACT: an EOD exit's fill updates its 'EOD' row (when one exists) but closes no trade; CHECK1 later marks the trade CLOSED_MANUAL with `exit_reason` 'MANUAL', releases capital and publishes `PositionClosed`; `closure_source` is OWN_EOD only when an 'EOD' row is COMPLETE or broker-named and the evidence is not contradictory or ambiguous (RC-S071; lead 2, re-proved). FACT: no EOD code writes `closure_source` (repository search). FACT: after a restart the 'EOD' row is put into the fill map (OP L773-839), and its fill can then close the trade through the exit-fill handler, under the condition stated in EJ-11.
- **Evidence:** RC-S011, RC-S013, RC-S017, RC-S020, RC-S022, RC-S071; HO section 2, lead 2.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds: the fill handler knows the leg EOD (OP L410-419, L2275-2299); (b) fails: that mechanism is not wired for EOD's orders in the process that places them (the A09 reading for unwired mechanisms). Not given. Who should follow A12's exits stays OPEN FOR RAMA under OIR A11-03 (carried; not resolved here).
- **Severity or impact:** not minor: stored exit reason and closure attribution of the system's own exits; capital release waits for the reconciler.
- **Owner:** A12 (EOD and CHECK1); A11 (the fill handler; records unchanged).
- **Cross-reference:** AR-05, AR-07, AR-08; lead 2 and lead 6 (section 4.3); OIR A11-03. EJ-11.
- **Rama:** carried question under OIR A11-03 (section 11).

##### EQ-18 — The residual sweep counts a symbol whose PASS 2 exit failed as handled, so it is not retried, against FIX-182's "that we did not already exit"; its exits write no row and no trade link (ISSUE, with MATCH parts)
- **Area and flow:** `_sweep_residual_broker_positions` (EOD L1409-1514).
- **Issue category:** intended against actual; flow and state (residual-position handling) (examined: failure handling, consistency).
- **Intended behaviour and source:** two texts of FIX-182 (IC-18): the comment: "Flatten any non-zero MIS/CO broker position that the system placed ... but that we did not already exit" (EOD L1414-1415), and the docstring: "flatten residual broker MIS/CO positions not covered by the local-trade exit loop." (EOD L1431-1432); "Human / untracked positions ... are left alone per the system-trades-only policy" (EOD L1409-1417); a read failure treats all residuals as system-owned, "safer to over-square" (EOD L1474-1480) (IS-019). HISTORICAL.
- **Actual code path:** EOD L1418-1420 (`handled_symbols` = every PASS 2 row's symbol, failed exits included); L1456-1480; L1516-1590 (no `orders` row).
- **Actual behaviour and effective value:** FACT: as stated (EM-S060, EM-S061). MATCH parts: a residual whose symbol has no trade row created today is skipped; on a failed trades read all residuals are flattened, as the docstring states. FACT: a position that a person opened in a symbol the system traded today is flattened as the system's own (EOD L1466-1495; SS L2596-2602).
- **Evidence:** EM-S060, EM-S061.
- **Result and classification:** ISSUE (two texts of FIX-182 conflict; the code follows the docstring), with MATCH parts. FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails (no mechanism retries a failed exit).
- **Severity or impact:** not minor: a system position whose EOD exit failed is left open at the broker after the sweep.
- **Owner:** A12.
- **Cross-reference:** AM-03 (the policy question); AR-07 (no row: external classification). EQ-26 (a kill-switch exit still working).
- **Rama:** the policy part is in Q-01 (OPEN FOR RAMA with AM-03 and AR-10).

##### EQ-19 — The promotion's MARKET quantity is the one read before the LIMIT's cancel, so a LIMIT that fills between that read and its cancel is followed by a MARKET for the full quantity; a failed cancel is followed by the MARKET "anyway" (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `_promote_limits_to_market` (EOD L1592-1722).
- **Issue category:** logic (quantity basis); failure handling (a retry that can repeat an order) (examined: flow and state).
- **Intended behaviour and source:** CFG L365: "seconds to wait before promoting unfilled LIMITs to MARKET" (IS-054); the promotion comment: proceed "with MARKET anyway" after a rejected cancel (EOD L1645-1660, IS-019); the 03-Sep design, section 2: "every exit attempt must re-read the broker's position for that symbol immediately before submitting, and abort if flat or if quantity differs" (L63-66, IS-118); MIS's own statement of the both-fill hazard (IS-008, by analogy). HISTORICAL.
- **Actual code path:** EOD L1612-1616 (read), L1633, L1645-1666 (cancel, then MARKET for the read quantity).
- **Actual behaviour and effective value:** FACT: as stated (EM-S059). INTERPRETATION: over-close or reversed position when the LIMIT fills late or the cancel fails while the LIMIT is still working.
- **Evidence:** EM-S058, EM-S059.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT contested for the late fill: (a), (c) and (d) hold; (b) fails on the reading of section 1.6 and holds if the case is taken as "the LIMIT filled between the read and its cancel". The failed-cancel part: (d) fails (the comment "with MARKET anyway"). Not given; both outcomes stated (section 15.3). Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U08).
- **Severity or impact:** not minor: reversed positions at the close are possible (although the MARKET itself may be rejected, EQ-08).
- **Owner:** A12.
- **Cross-reference:** EM-P26 (part i); EM-U08; AM-08.
- **Rama:** not needed.

##### EQ-20 — The MIS and EOD paths share no state: a MIS exit still working at 15:17 has no row, so EOD neither cancels it nor sees it, and both exits for one position can fill (ISSUE)
- **Area and flow:** the MIS passes (15:03, 15:06) and EOD (15:17) on separate threads (EM-S066).
- **Issue category:** consistency across components (a mismatch between the MIS and EOD paths); flow and state (duplicate exits) (examined: intended against actual).
- **Intended behaviour and source:** MIS's statement that two exits in flight reverse a position (MIS L64-72, L703-712, IS-005, IS-008); the 03-Sep design: a MIS exit "rests at the broker INVISIBLE to the local store" (IS-118); M-O5's "E.5 ... cannot double-square" (IS-123), which assumes the broker quantity reflects every working exit. HISTORICAL.
- **Actual code path:** EM-S066 (no shared lock, flag or read); EOD PASS 1 selects local rows only (EM-S044, EM-S046); E.5 and the sizing use broker quantities (EM-S049, EM-S050, EM-S055).
- **Actual behaviour and effective value:** FACT: as stated (EM-S066, EM-S067). INTERPRETATION: an unfilled MIS exit does not reduce the broker quantity, so EOD places a second exit for the same quantity.
- **Evidence:** EM-S029, EM-S066, EM-S067.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails (a MIS exit still working at 15:17 is not certain). Not given. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U09).
- **Severity or impact:** not minor: duplicate exits are possible.
- **Owner:** A12.
- **Cross-reference:** EM-P26 (part iii); EM-U09; AM-05. EQ-26, EQ-27.
- **Rama:** not needed.

##### EQ-21 — A start after 15:30 on a trading day with no log row: the restart recovery declines to fire (and alerts "EOD Squareoff Missed" when the count of open intraday trades is not 0), but it leaves the day's flag unset, and the EOD scheduler's first poll a few seconds later runs the full fire, because the due test has no upper bound (ISSUE; KNOWN DEFECT (provisional); found at the AUDIT)
- **Area and flow:** `_check_restart_recovery`'s late branch (EOD L1818-1877) followed by the scheduler (MAIN L4094-4100; EOD L290-312; `check_and_fire`, EOD L202-236; MW L194-205).
- **Issue category:** intended against actual; flow and state (a guard on one route undone by another); failure handling (restart) (examined: logic, consistency).
- **Intended behaviour and source:** EOD9 docstring: "Recovery-fire only if no log row AND now past EOD AND before 15:30" (EOD L27-28, IS-013); M-3 text: "no row AND past 15:30 -> CRITICAL alert, do not fire" (EOD L1744, IS-016); LD EOD9: "If past 15:30 and no log row: log CRITICAL ..., no fire ... placing additional MARKET orders risks double-exit" (IS-096); M22 EOD9 and its test "Restart at 15:31 with no log row -> WARNING but no fire (past market close)" (M22 L267-268; IS-073, IS-075); the code's own alert body: "Broker RMS will auto-squareoff. Review tomorrow." (EOD L1863). HISTORICAL.
- **Actual code path:** EOD L1824-1877 (the late branch returns without `self._fired_for_date[today_date] = True`, unlike the COMPLETE branch at L1763 and the due branch at L1884-1886); MAIN L3866 (recovery) then L4094-4100 (scheduler thread always started); EOD L202-236 (`check_and_fire`: due and not a holiday and flag unset → claim and `_fire(recovery_fire=False)`); MW L194-205 (`now.time() >= eod_squareoff`, no upper bound).
- **Actual behaviour and effective value:** FACT (re-read at the AUDIT, 21-Dec-2026): after the late branch's CRITICAL, event and alert, the poll finds the EOD due and the flag unset and runs `_fire`: the soft kill, PASS 1 cancels (with the trades set CANCELLED and reservations released), PASS 2 exits (LIMIT or MARKET), the 120 s grace and promotion, the residual sweep, the log row, the publish and `reset_daily_pnl`. The STUDY recorded the late branch (EM-S064) but not the unset flag; section 13 records this addition. INTERPRETATION: orders placed after 15:30 are expected to be refused by the broker for a closed market (not established), while the local state changes. The soft kill and its resume, the WAL checkpoint, the P&L reset, the COMPLETE row, the event and the summary happen in any case; cancels, exits and failure marks only for trades still open after the startup reconcile (MAIN L3880) and, for exits, kept by the E.5 filter.
- **Evidence:** EM-S007, EM-S036, EM-S038, EM-S064; the lines above (re-read at the baseline).
- **Result and classification:** ISSUE; KNOWN DEFECT (provisional). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT test: (a) holds: the code implements a mechanism for the case (the late branch's "do not fire"); (b) holds: by the code's control flow the flag stays unset and the always-started scheduler's next `check_and_fire` on that date fires for certain while the process runs (the due test is true for any time after 15:17); (c) holds: the case (a start after 15:30 with no row) is one the code and its sources say they handle (EOD9, M-3, LD EOD9, M22's test), and it arises under the documented set-up when the process was down from before 15:15, or went down between 15:15 and 15:17 with no OPEN, PARTIAL or PENDING_FILL trade left, and starts between 15:30 and 18:15 (the cron registry's own comment names the process being "down at 15:17", CRG L481-482, IS-061); (d) holds: the outcome contradicts every intent source found. Given (provisional), for ChatGPT's review. The same unbounded due test also makes the scheduled first fire possible at any later time while the process runs (it ends itself from 17:35 once flat, MAIN L4129-4156; EM-P04, EOD part).
- **Severity or impact:** not minor: exit orders and local state changes after the market close, against the stated double-exit rationale. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U05).
- **Owner:** A12 (EOD); A01 (the start sequence, unchanged).
- **Cross-reference:** EM-P04 (EOD part); EM-U05; EQ-03; AM-04; section 13 (STUDY addition). EQ-23.
- **Rama:** not needed to classify.

##### EQ-22 — Runtime of the EOD square-off: on which days it fired, with what counts and failures, and whether any of the races and partial-fill cases occurred, is not established (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the EOD square-off at runtime.
- **Issue category:** UNKNOWN (runtime evidence needed).
- **Intended behaviour and source:** as EQ-01 to EQ-21 and EQ-23 to EQ-29.
- **Actual code path:** as EQ-01 to EQ-21 and EQ-23 to EQ-29.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no runtime database or log survives (INV-S015). The legacy records state that the 15:17 path's exits were LIMIT and completed (27 of 27 'EOD' orders, IS-117) and the paper-mode crash-test report records EOD passes at 15:17 and 15:19 (IS-140, HISTORICAL, paper, earlier code); neither proves a live run at the baseline.
- **Evidence:** EM-U03, EM-U04, EM-U05, EM-U07, EM-U08, EM-U09; INV-S015; SN-S085.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. HISTORICAL.
- **Severity or impact:** not established.
- **Owner:** A12.
- **Cross-reference:** HO-U01; EQ-23 to EQ-29; EQ-09, EQ-13, EQ-14, EQ-19, EQ-20, EQ-21.
- **Rama:** not needed.

##### EQ-23 — After a crash with an intraday trade open, the kill of the same day stops the restart before EOD's recovery can run, so the recovery cannot act in the case it was written for (ISSUE)
- **Area and flow:** the start gate (MAIN L2257-2292), EOD's restart recovery (MAIN L3866; EOD L1736-1887) and the MIS unit's start (MAIN L3343-3380).
- **Issue category:** intended against actual (a conflict between sources that the code resolves one way); failure handling (restart recovery); flow and state (examined: consistency).
- **Intended behaviour and source:** for the recovery: M-3, "prior fire crashed; recover (fire again)" (EOD L1740-1744, IS-016); EOD9, LD EOD3 and EOD9 (IS-013, IS-094, IS-096); M22 L265: "Restart at 15:18 with no log row for today -> recovery fire" (IS-075); the V3 step-9 gap map, L20: "never a silent orphan or a position left open past intended flat" (IS-193). For the stop: FIX-154, "as long as no open positions" (MAIN L2262-2264; KS L366-372) and `deploy/systemd/trading-system.service` L30-31 (IS-195); the daily runbook (IS-131); `docs/decisions/ACTIONS_not_decisions.md` L63-68, K1 (IS-194). HISTORICAL. Conflict IC-14.
- **Actual code path:** OM L794-867 and MAIN L698-701 (the 15:15 kill is stored); MAIN L2260-2290 (`return 4`); KS L397-404, L431-441; `utils/startup_checks.py` L262-286; `deploy/systemd/trading-system.service` L33-35; `deploy/token_watcher.sh` L146-150.
- **Actual behaviour and effective value:** FACT: with a kill of that day stored and an OPEN, PARTIAL or PENDING_FILL trade of any product, a start without `--resume` returns 4 before the MIS unit, the recovery and the reconciler are started; neither systemd nor the watcher starts it again that day. FACT: `docs/decisions/ACTIONS_not_decisions.md` records the same outcome for other kills and leaves it open ("In that window there is no exit management and no 15:15 / EOD squareoff"). INTERPRETATION: the open intraday positions then get no exit from this system until an operator clears the kill; before 15:30 (or with an IN_PROGRESS row at any time) the recovery then fires.
- **Evidence:** SN-S083, SN-S110 to SN-S112; EM-S047, EM-S064; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the recovery); (b) holds (the start returns for certain); (c) holds (M-3 names the crash; the unit file restarts a crash); (d) fails (FIX-154 and the runbook support the stop). Not given.
- **Severity or impact:** not minor: intraday positions stay open past the square-off; the only alert is the watcher's one WARNING message of the day (`scripts/liveness_probe.py` L184-187 treats a stored kill as parked by the operator). Occurrence: UNKNOWN / NOT ESTABLISHED (SN-U04, EM-U05).
- **Owner:** A12 (the recovery); A01 and A13 (the gate and the clears, unchanged).
- **Cross-reference:** EQ-03, EQ-21, EQ-42; AM-04; EJ-08, EJ-10; A01 C7b; section 13 (a STUDY addition).
- **Rama:** not needed to classify.

##### EQ-24 — EOD's exits at 15:17 fall in the 15:15-15:20 window in which, by the configuration's own comment, closing-auction (F&O-listed) stocks accept no orders, although 15:17 is called the "EMERGENCY BACKSTOP" (ISSUE; the real rule UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** PASS 2, the promotion and the residual sweep of the 15:17 fire (EOD L1027-1590), for F&O-listed equities.
- **Issue category:** intended against actual (a configured time against its own stated external basis); consistency across components (examined: logic).
- **Intended behaviour and source:** CFG L49: "EOD ACCOUNTING + EMERGENCY BACKSTOP" (IS-050); CFG L71-73: "Published set: CAS 15:10-15:12 / non-CAS 15:25 / F&O 15:26 / MCX close-10m. CAS also accepts NO orders 15:15-15:20."; CFG L80-81: CAS = "F&O-listed equities" (IS-051); MIS L18-21: the continuous trading of these stocks "ends at 15:15" (IS-001). HISTORICAL.
- **Actual code path:** MW L194-205 (one time for every symbol); EOD L1300-1308 (exits), L1392-1397 and L1663-1671 (promotions after 120 s).
- **Actual behaviour and effective value:** FACT: EOD places its exits at 15:17 and its promotions about two minutes later for every open intraday trade, with no test for closing-auction stocks. INTERPRETATION: by the comment, orders for such a stock are refused at both times; by the same comment the broker has squared the position off by then, and E.5 drops the row. In either case the fire is no backstop for these stocks.
- **Evidence:** EM-S005, EM-S051, EM-S058; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the exit step); (c) not established (the exchange's and the broker's answer in that window). Not given.
- **Severity or impact:** not established (it depends on that rule); not minor: it concerns exit orders.
- **Owner:** A12.
- **Cross-reference:** AM-10 (the broker's times); EQ-08, EQ-36; EM-U01; section 13 (a STUDY addition).
- **Rama:** not needed to classify (the schedule itself is in Q-02).

##### EQ-25 — EOD's failed cancels, exits, promotions and position reads raise no alert of their own, and the daily summary names neither them nor the positions left open (ISSUE, with a MATCH part)
- **Area and flow:** the failure branches of the fire (EOD L887-943, L960-968, L985-1023, L1360-1376, L1446-1454, L1584-1590, L1617-1627, L1707-1716) and the daily summary (EOD L646-708).
- **Issue category:** failure handling (errors only logged; Document 04, section 5.3); weakness (alerting) (examined: intended against actual).
- **Intended behaviour and source:** for the log line and the mark: M22 EOD5: "On cancel failure: log CRITICAL, leave for reconciler" (L139) and L151-152 (IS-071); LD EOD5 (L1465-1466, IS-095). Against a log line alone: "If those are log-only when the unit first executes live, nobody learns until someone next looks." (the MIS notifier, `alerts/mis_squareoff_notifier.py` L8-9, IS-190); the V3 step-9 gap map, L20: "retry + CRITICAL; never a silent orphan" (IS-193); EOD's own late branch alerts when positions remain (EOD L1856-1874). For the summary: FIX-182 changed it because it "reported "No closed trades" on manual-close days" (EOD L653-655, IS-198). HISTORICAL.
- **Actual code path:** EOD L682-687, L703-708, L1802, L1866 (all notifier calls); EOD L582, L671-688 (what the summary counts); `core/logger.py` (file and stdout handlers only).
- **Actual behaviour and effective value:** FACT: each of these failures is a CRITICAL log line and, mostly, a count in `eod_squareoff_log`. The summary counts CLOSED, CLOSED_MANUAL and EXITING trades; without one it says "No closed trades today." and "Attempted today: N"; it never names a failed exit or an open position. INTERPRETATION: the summary leaves the fire before CHECK1 has closed the trades just exited. What a person may still see: CHECK1's CRITICAL once the broker has closed the position (RC-S018, RC-S023), RP's alert at 15:45 when broker and system differ, EVF's INFO message at 15:55 with the number of trades still OPEN, and the AI log review at 16:20 (`scripts/gemini_log_review.py`; CRG L641-654), which may mention the line.
- **Evidence:** EM-S041, EM-S044, EM-S046, EM-S059 to EM-S063, EM-S074; SN-S033, SN-S103; the lines above.
- **Result and classification:** ISSUE, with a MATCH part (the log line, the mark and the counts are what M22 and LD EOD5 ask for). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (there is no alert mechanism for these cases).
- **Severity or impact:** not minor: it concerns alerts on positions left open. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD); A14 (the notifier, unchanged).
- **Cross-reference:** EQ-15, EQ-28, EQ-38; AR-21; EJ-09; section 13 (a STUDY addition).
- **Rama:** not needed to classify.

##### EQ-26 — EOD's residual sweep and both MIS passes place their exit without testing for an exit of the kill switch that is still working, so one position can get two exits (ISSUE)
- **Area and flow:** EOD L1409-1590; MIS L702-899; the HARD_KILL flatten (KS L1670-2151, A13's code at the interface).
- **Issue category:** flow and state (duplicate exits); consistency across components; weakness (a missing guard) (examined: intended against actual).
- **Intended behaviour and source:** KS L1522-1524: the EXITING mark "keeps a concurrent flatten path (the OPEN/PARTIAL/PENDING_FILL query) from re-selecting and double-selling" (FIX-190, IS-202); MIS L64-72 and L710-712: two exits in flight reverse a position (IS-005, IS-008); EOD L1414-1415: flatten what "we did not already exit" (IS-019). HISTORICAL.
- **Actual code path:** KS L1877-1901, L1990-2004, L2094-2127; SS L1207-1249, L2596-2602; EOD L1418-1420, L1456-1508; MIS L592-606, L717-733, L859-878.
- **Actual behaviour and effective value:** FACT: the flatten places a LIMIT (or MARKET), marks the trade EXITING at once and writes no `orders` row. FACT: the sweep acts on every broker MIS or CO position that PASS 2 did not handle and whose symbol has a trade row created today in any status, EXITING included; the MIS passes act on every MIS position. Neither reads the broker's open orders for another component's exit (the PASS_2 gate looks up only PASS_1's own order IDs). FACT: after 30 minutes a trade whose position is still held goes back to OPEN (ORC L1500-1608), and EOD's PASS 2 then selects it as well. INTERPRETATION: an unfilled exit of the kill switch does not reduce the broker quantity, so a second exit for the same quantity goes out; both can fill and reverse the position. The same holds for a HARD_KILL raised during the fire (KS L1165-1227). The same holds for a flatten of A11's structure-exit manager that is still working, which also marks the trade EXITING (A11 XF-03, inherited).
- **Evidence:** EM-S018, EM-S021, EM-S048, EM-S060, EM-S061; RC-S026 to RC-S029; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (nothing in EOD or MIS tests for the other exit; a missing guard is not a failing mechanism).
- **Severity or impact:** not minor: duplicate exits and a reversed position are possible. Occurrence: UNKNOWN / NOT ESTABLISHED; the legacy wrote on 01-Aug-2026 "HARD_KILL has never fired" (`docs/MASTER_PENDING_01-Aug-2026.md` L1656, HISTORICAL).
- **Owner:** A12 (EOD, MIS); A13 (the flatten, unchanged).
- **Cross-reference:** EQ-18, EQ-20, EQ-34; AM-07; AR-07, AR-30, AR-26; section 13 (a STUDY addition).
- **Rama:** not needed to classify.

##### EQ-27 — EOD places its exit although a protective leg may still be live: after a refused or raising leg cancel, after a failed read of the leg list, after an accepted cancel that nobody confirmed, and for an entry that filled during the pause (ISSUE)
- **Area and flow:** PASS 1's leg cancel and PASS 2 (EOD L402-432, L947-1025, L1249-1350).
- **Issue category:** intended against actual (a conflict between sources that the code resolves one way); flow and state (duplicate exits); failure handling (examined: consistency).
- **Intended behaviour and source:** for the exit in every case: "Failures here are logged but do not abort Step 4 -- the MARKET exit still runs so positions don't ride through the gap." (EOD L405-406, Audit #6). Against an exit beside a live leg: the same comment (EOD L402-404), the docstring (EOD L951-955: "a naked overnight position") and SS L1140-1142 (IS-199); MIS L710-712 (IS-008), MIS L847 "A double exit is worse than a late one. Do NOT submit blindly." (IS-183) and MIS L1178 "'Cancel accepted' is not 'cancel effective'" (IS-185). For the pause: FIX-063, "The 2s sleep gives the fill enough time" (EOD L417-423, IS-016). HISTORICAL. Conflict IC-19.
- **Actual code path:** the lines above; OP L2152-2163 (an entry that fills in the pause gets a new SL and TGT); MIS L841-857 (MIS places no exit in the same case).
- **Actual behaviour and effective value:** FACT: in all four cases PASS 2 places the exit and does not look at the legs again. FACT: an accepted cancel is written CANCELLED by order ID only, without asking the broker and without a status test, so a leg that filled in the gap and was stored COMPLETE is overwritten (EOD L994-1000; A03 R-03, inherited). INTERPRETATION: the exit and the live leg can both fill and leave a reversed position; CHECK1's later cancel limits the case only for a leg that is still open in the local table (ORC L1696-1701). FACT (inherited; A03 P-06): EOD's leg query also returns EXPIRED rows as resting (SS L1165); their cancel is refused and PASS 2 goes on.
- **Evidence:** EM-S041, EM-S043, EM-S046; RC-S014; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (PASS 1's leg cancel); (b) fails (that both orders fill is not certain); (d) fails (EOD L405-406 wants the exit). Not given. The unguarded CANCELLED write is A03 R-03's ISSUE (owner A12), inherited and counted there.
- **Severity or impact:** not minor: a reversed position at the close is possible. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD).
- **Cross-reference:** EQ-14, EQ-19, EQ-33; AM-07, AM-08, AM-15; AR-18; A03 R-03; section 13 (a STUDY addition).
- **Rama:** not needed to classify.

##### EQ-28 — Failed reads, and exits that fail after they were placed, are not counted as failures, so EOD stores a COMPLETE row without failures and a `fire_now` does not re-arm the 15:17 run (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the counts of the fire (EOD L399-497) and `fire_now`'s re-arm (EOD L273-288).
- **Issue category:** failure handling (a silent fallback); intended against actual; flow and state (a stored status) (examined: consistency).
- **Intended behaviour and source:** `fire_now`'s docstring: the flag is reset when `_fire` "returns having left positions/cancels un-squared" (EOD L245-247), and its comment (EOD L281-284) (IS-014); the M-O5 record: ""Fired" is not "successfully squared everything."" (`docs/audit/mo5_investigation_22jul2026.md` L97, IS-203; IS-123). For part (2) only: "leave LIMITs in place ... Don't reclassify counts." (EOD L1624-1626, IS-019). HISTORICAL.
- **Actual code path:** EOD L960-968 (1: the leg list cannot be read); L1609-1627 (2: the promotion cannot read the positions); L1446-1454 (3: the sweep cannot read the positions); L1352, L1583, L1701 (4: counted when placed); L285-287; L459-497.
- **Actual behaviour and effective value:** FACT: in cases (1) to (3) the failure is a CRITICAL log line and the counts show none; in case (4) nothing takes back the count. The row is COMPLETE with these counts. FACT: the counts are read by `fire_now`'s re-arm and by the restart WARNING only; a scheduled fire resets its flag only on an exception (EOD L229-235). INTERPRETATION: after a `fire_now` the 15:17 run is then off for the day, although legs or positions may be left.
- **Evidence:** EM-S039, EM-S046, EM-S059 to EM-S061, EM-S064; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT contested for (1) and (3): by the docstring's words all four conditions hold; by the M-O5 record's own definition of the case ("`_fire` returns normally with `positions_failed>0`", L95-97) the mechanism works as its source says and (b) fails. (2): (d) fails (the comment wants the counts left as they are). (4): (a) fails (nothing corrects the count). Not given; both outcomes stated (section 15.3).
- **Severity or impact:** not minor: a stored status, and after a `fire_now` the only later EOD run of the day. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD).
- **Cross-reference:** EQ-05, EQ-07, EQ-08, EQ-18, EQ-25, EQ-41, EQ-44; section 13 (a STUDY addition).
- **Rama:** not needed to classify.

##### EQ-29 — EOD reads an empty positions answer as "no positions -> all DB rows are stale-closed", although the adapter also returns an empty list for an answer without a usable list, so every exit of the fire can be dropped with a WARNING (ISSUE (latent))
- **Area and flow:** the E.5 broker filter of PASS 2 (EOD L1062-1120).
- **Issue category:** failure handling (a silent fallback); consistency across components (the adapter's contract against the caller's reading) (examined: logic).
- **Intended behaviour and source:** EOD L1068-1069: "broker_qty=None signals "fetch failed -> trust DB"; {} signals "fetch ok, no positions -> all DB rows are stale-closed""; the E.5 comment, EOD L1096-1103 (IS-196); MIS's rule "A FAILURE IS NEVER FLAT" (IS-192, by analogy). HISTORICAL.
- **Actual code path:** EOD L1070-1116; ZA L1277 (`net` is [] when the answer is no dictionary).
- **Actual behaviour and effective value:** FACT: a broker exception gives None and the local quantities are used; an answer of another shape gives {} and every row is skipped with a WARNING, not counted as a failure (EM-S049, EM-S050). INTERPRETATION: in that case no exit is placed and the row is COMPLETE with 0 attempted.
- **Evidence:** EM-S049, EM-S050; the lines above; A04 RD-05.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds; (c) not established (whether the broker's client ever gives such an answer; as A04 RD-05). Not given.
- **Severity or impact:** latent: basis: it needs a server answer whose form is not established; if it came, no intraday position would be exited, so it is not minor.
- **Owner:** A12 (EOD's reading); A04 (the adapter's empty list, RD-05, unchanged).
- **Cross-reference:** A04 RD-05 (inherited, section 4.4); AM-16; AR-09; EQ-28.
- **Rama:** not needed.

### 6.4 MATCH records

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; owner; cross-reference |
|---|---|---|---|---|---|
| EQ-30 | The scheduler and the once-a-day gate | M22 EOD3, EOD4 (IS-071 family); LD EOD2, EOD3 (IS-094); LD P1_market_windows_api: the caller edge-triggers (IS-092) | MAIN L4094-4100 one daemon thread, 5 s; EOD L202-236: due, not a holiday, flag claimed under the lock; reset and re-raise on an exception | EM-S036, EM-S038 | MATCH (the unbounded due test is EQ-21; the retry loop EQ-04). Owner A12; A01 W-15 (inherited) |
| EQ-31 | The soft kill at the start of the fire | LD EOD4 first sentence; M22 L131: "Set kill_switch to SOFT_KILL with reason="EOD_SQUAREOFF"" (IS-094, IS-071) | EOD L380-392: `soft_kill` only when no kill is active; `_we_set_soft_kill` tracked | EM-S047 | MATCH (the resume is EQ-01, EQ-02). Owner A12; A13 |
| EQ-33 | Cancelling the exit legs before the exits | Audit #6: EOD L402-406 and L949-958, SS L1140-1142 (IS-199); the 2 s settle comment (IS-016) | EOD L947-1025: SL and TGT legs of OPEN or PARTIAL intraday trades cancelled; rows set CANCELLED; then `time.sleep(2)` | EM-S041, EM-S043, EM-S046 | MATCH for the order of the steps only (an exit beside a live leg, and the unguarded CANCELLED write of A03 R-03: EQ-27; the order monitor's role in the pause is A04's). Owner A12 |
| EQ-34 | Selection of positions; delivery not touched | EOD6 (docstring L23-24; M22 EOD6; IS-013, IS-072); the operator alert texts (IS-133) | SS L1207-1249 via EOD L1063: OPEN or PARTIAL, `qty_filled > 0`, MIS or CO ENTRY; EXITING not selected | EM-S048 | MATCH (the position of an EXITING trade falls to the residual sweep, EQ-26; EXITING itself is AR-30's; the daily runbook's opposite text, "Closes all open positions", is EJ-08's). Owner A12 |
| EQ-35 | The E.5 broker filter and broker-sized exits | the filter: M-O5: "the E.5 broker-position filter re-queries broker truth so a retry cannot double-square" (IS-123) and the E.5 comment; the broker sizing: the Audit 5.2 docstring (EOD L1053-1058, L1096-1103, IS-196). LD EOD6's "Qty from qty_filled column" (IS-095) is the earlier rule; the code uses it only when the broker read failed (IC-15) | EOD L1104-1120: rows absent at the broker dropped (WARNING); L1257-1260: broker quantity used when read; a failed read falls back to `qty_filled` | EM-S050, EM-S055, EM-S067 | MATCH (its limits are EQ-09, EQ-20, EQ-29). Owner A12 |
| EQ-36 | LIMIT first, then promotion after the grace | CFG L363-365 (`LIMIT_THEN_MARKET`, 1 %, 120 s; "Audit 3.3", IS-054); the 03-Sep records: the LIMIT exits work (IS-117); earlier texts ask for a MARKET exit at once and no waiting for fills (LD EOD5, IS-095; M22, IS-070, IS-071, IS-204; EOD L11-12, L35, IS-013); the configuration replaced them (IC-16) | EOD L1134-1150, L1275-1285 (LIMIT at LTP ∓ 1 %); L1386-1407 (one 120 s sleep, then promotion) | EM-S051, EM-S055, EM-S058 | MATCH (the MARKET parts are EQ-08; the quantity basis EQ-19). Owner A12 |
| EQ-37 | Order fields, tracking and the 'EOD' row | LD EOD5, EOD6 (side from direction; tag EOD_SQUAREOFF; tracking; INSERT OR IGNORE leg 'EOD', IS-095) | EOD L1169, L1300-1350: side, tag, `track(leg="EOD")`, row leg 'EOD' status 'OPEN' | EM-S052, EM-S056 | MATCH (the insert inside the placement `try` is EQ-11; product 'MIS' fixed for the row). Owner A12 |
| EQ-38 | Per-row failure isolation and pacing; the failure mark | LD EOD5 ("On any failure: log CRITICAL, _mark_exit_failed(), continue (never abort the loop)."), EOD7; M22 L151-152 ("log CRITICAL, mark position as EOD_EXIT_FAILED in state_store. Reconciler picks up.") (IS-095, IS-071) | EOD L1360-1380: per-row catch, `_mark_exit_failed` (sets `exit_reason='EOD_EXIT_FAILED'`, status unchanged, L1724-1734), continue; 500 ms between rows | EM-S062, EM-S074 | MATCH: the status stays OPEN, so the reconciler still acts on the trade: CHECK1 marks it CLOSED_MANUAL once the broker is flat, and while the position is open G5b places a new SL when it finds none (ORC L999-1005, L3159-3404; RC-S053). Nothing reads EOD_EXIT_FAILED except a report, and nothing tries the exit again (EQ-18, AR-18). Owner A12 (EM-P15) |
| EQ-39 | The write-ahead and completion rows | M-3 (EOD L358-362, IS-016); LD EOD8 (IS-096) | EOD L363-378 (write-ahead, failure logged and continue); L459-497 (completion UPDATE, fallback INSERT, CRITICAL if both fail) | EM-S041 | MATCH for the normal route. The fallback for a failed write-ahead never runs, because an UPDATE that matches no row raises nothing: ISSUE, KNOWN DEFECT (provisional) as A03 P-01, inherited and counted there. A12's side (INTERPRETATION): the day has no row, so a restart before 15:30 fires a second time and one after 15:30 reports the EOD as missed; if the write-ahead of a fire after a `fire_now` failed, its UPDATE overwrites the earlier fire's counts. Owner A12 (the fallback, the recovery); A03 |
| EQ-40 | The tail of the fire: sweep, WAL checkpoint, publish, P&L reset | CFG L49-53 (15:17 does the WAL checkpoint and the reset, IS-050); M22 EOD5 (the event, IS-071) | EOD L442-447, L500-534 (each guarded) | EM-S041 | MATCH (mid-day reset is EQ-07). FACT: step 0, the entry-gate clear of FIX-046 (EOD L340-347), never runs, because MAIN passes no gate (MAIN L3300-3319; EM-S036, EM-S041; A07 EG-02, unchanged). INTERPRETATION: at 15:17 too, the P&L of exits that fill or are closed after the reset is booked after the day's RESET_PNL row, the effect CFG L49-53 warns of; `docs/report_data_contract.md` L233-239 calls the reset "by-design" (IS-205). Owner A12; A03 D-14 (inherited) |
| EQ-41 | Restart with a COMPLETE row | EOD9; LD EOD3 ("if row exists for today, set flag (no re-fire)"; IS-013, IS-094) | EOD L1763-1775: flag set; WARNING when the row shows failures | EM-S064 | MATCH; the WARNING shows only the counted failures (EQ-28); the in-process difference is EQ-05. Owner A12 |
| EQ-42 | Restart with no row, past 15:17, before 15:30 | EOD9; LD EOD9; M22 L265: "Restart at 15:18 with no log row for today -> recovery fire" (IS-096, IS-075); M22 EOD9 also says "Do NOT auto-fire on restart even if past 15:17" (IC-24) | EOD L1879-1887: WARNING, flag, recovery fire | EM-S064 | MATCH where the start passes the HALT gate: no kill of that day stored; or a scheduled kill with no OPEN, PARTIAL or PENDING_FILL trade left; or `--resume`. Otherwise no recovery fire occurs (EQ-23). The log line is a WARNING where M22 L189-190 asks for CRITICAL; the missing `try` is EQ-03. Owner A12 |
| EQ-43 | The late branch's alerting | LD EOD9 (CRITICAL, "EOD missed, broker RMS may have auto-squared"; IS-096); M22 L267-268 asks only for a WARNING (IS-075) | EOD L1825-1877: CRITICAL; open-row count; EOD_SKIPPED_LATE event and a CRITICAL alert when the count is not 0 | EM-S064 | MATCH for the alerting (the unset flag is EQ-21). Owner A12 |
| EQ-44 | `fire_now`'s re-arm on failure | M-O5 (IS-123) | EOD L276-287: reset on an exception or on `positions_failed > 0` or `cancels_failed > 0`; set on success | EM-S039 | MATCH for the counted failures (the uncounted ones: EQ-28; re-entry is EQ-06; the restart route EQ-05). Owner A12 |
| EQ-45 | A position MIS closed in part, at EOD | the filter: M-O5 (IS-123); the broker quantity: the Audit 5.2 docstring (EOD L1053-1058, IS-196; IC-15) | EOD sizes from the broker quantity, so only the remainder is exited; a flat symbol is dropped by E.5 | EM-S067 | MATCH (working MIS exits are EQ-20). Owner A12 |
| EQ-46 | The clear of parked retest candidates at the start of the fire | EOD L349-350: "so none survive into the next session" (IS-247) | EOD L351-356; MAIN L3769-3794 | EM-S041 | MATCH for the clear; it does not run at the committed configuration (CFG L529 false); the missing final status is A08 RT-08, unchanged. Owner A12; A08 |

### 6.5 Handoffs to other topics

- A09: whether `reset_daily_pnl` changes the read that re-triggers the daily-loss callback (EQ-06, EQ-07): A09's; not re-checked.
- A13: `KillSwitch.resume` accepts a HARD_KILL from an automatic caller despite its "Manual operator action only" docstring (EQ-02), and its HARD_KILL flatten writes no row that EOD or MIS could see (EQ-26): A13 records its own side; A12 records its call and its missing test.
- A01: the boot order (recovery fire before the startup reconcile), the unguarded `post_wire_init` (EQ-03) and the HALT gate before the recovery (EQ-23): A01 C7b, C13 and C15 as recorded.

### 6.6 Totals

EQ records: ISSUE 28 (EQ-01 to EQ-21 and EQ-23 to EQ-29), UNKNOWN / NOT ESTABLISHED 1 (EQ-22), MATCH 16 (EQ-30, EQ-31 and EQ-33 to EQ-46). KNOWN DEFECT (provisional) given 2 (EQ-13, EQ-21), contested 4 (EQ-02, EQ-09, EQ-19, EQ-28). OPEN FOR RAMA 2 (EQ-08, EQ-17). The first version's MATCH row EQ-32 ("Cancelling pending intraday entries") was wrong and is withdrawn; its subject is EQ-13, and the ID is not used again.

### 6.7 Could not establish

- The broker's answer to regular orders placed after 15:30 (EQ-21) and to unprotected MARKET orders on particular days (EQ-08; SN-U03).
- Whether two same-symbol intraday trades can be admitted in any route (EQ-09; EM-U04): A07's, A09's and A10's; the legacy's Ruling 2 of 07-Aug-2026 allows one open position per symbol (IS-232, HISTORICAL).

### 6.8 Draft questions about intent for Rama (plain wording; not asked here)

- Q-03 (OPEN FOR RAMA; EQ-08, AR-16): An exit of the end of the day, or an emergency exit of the reconciler, can be left without a working limit order in two cases: (i) no usable price is available; (ii) a limit order has not filled before its deadline. What should happen in each case: a market order with a protection band, or stop and alert you? The answer may be the same for both cases or different.
