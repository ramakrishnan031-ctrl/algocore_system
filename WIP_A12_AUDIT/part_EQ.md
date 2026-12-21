## 6. Part EQ — End-of-day square-off: triggers, the fire sequence, restart recovery, the daily summary and the MIS–EOD interaction (STUDY sections 2.4 and 4; evidence file `A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md`, sections 4 to 6)

### 6.1 Scope, method and the intent-source search record

- Scope: `orders/eod_squareoff.py` (EOD) with its wiring in `main.py` (MAIN L774-815, L3300-3321, L3866, L4094-4100), the market-windows due test (MW L194-205) and the store queries it calls (cited at the interface, A03).
- Method: as section 5.1; every branch of EM-S036 to EM-S068, EM-S074 and EM-S077 compared with its sources.
- Intent-source search record: EOD's docstrings and comments (IS-013 to IS-019); the module instruction M22 (IS-070 to IS-075); the locked decisions EOD1 to EOD12 and P1 (IS-092, IS-094 to IS-096); configuration (IS-050, IS-053, IS-054); the M-O5, B1 and F1 design entries (IS-123); the 03-Sep incident and design records (IS-117, IS-118); the closure vocabulary (IS-112); the broker rule (IS-151); the operator documents (IS-130, IS-133); the paper-mode crash-test report (IS-140, HISTORICAL, paper); the kill switch's `resume` docstring (KS L756-765, IS-043; A13's file, contract only). Search terms: "EOD", "square", "15:17", "15:30", "fire_now", "auto_resume", "LIMIT_THEN_MARKET", "residual", "IN_PROGRESS", "EOD_EXIT_FAILED", "reset_daily_pnl" over `docs/`, `config/` and EOD.

### 6.2 Disposition of every allocated item

#### 6.2.1 STUDY points allocated to EQ

| Point | Subject (short) | Record(s) | Result |
|---|---|---|---|
| EM-P04 (EOD part) | no upper bound for the EOD due test; in-memory flag | EQ-21 | ISSUE; KNOWN DEFECT (provisional) |
| EM-P07 (EOD part) | unused state machine; docstring order and step labels | EQ-16 | ISSUE (minor) |
| EM-P08 | `auto_resume_kill_switch` not consumed; the resume rule | EQ-01 | ISSUE (latent part) |
| EM-P09 | symbol-keyed, sign-dropping broker map; promotion read without product filter | EQ-09 | ISSUE (latent) |
| EM-P10 | LIMIT price to 2 decimals; adapter tick fallback 0.05 | EQ-10 | ISSUE (minor, latent) |
| EM-P11 | EOD MARKET exits and promotions without `market_protection` | EQ-08 | ISSUE |
| EM-P12 | an order-row insert failure after a placed order counted as a failed exit | EQ-11 | ISSUE (latent) |
| EM-P13 | the CO cancel marker row stays 'OPEN' | EQ-12 | ISSUE (minor, latent) |
| EM-P14 | PARTIAL entries' working remainders not cancelled | EQ-13 | ISSUE |
| EM-P15 | `_mark_exit_failed` changes only `exit_reason` | EQ-38 | MATCH |
| EM-P16 | IN_PROGRESS recovery without time bound; recovery before the startup reconcile; uncaught `_fire` in the due branch | EQ-03 | ISSUE |
| EM-P17 | mid-day `fire_now`: P&L reset, 15:17 blocked, resume-then-soft-kill | EQ-07 | ISSUE (with MATCH parts) |
| EM-P18 | the daily summary counts EXITING as closed | EQ-15 | ISSUE |
| EM-P22 | `fire_now` re-entry and concurrency; the daily-loss fire under the fund manager's lock | EQ-06 | ISSUE |
| EM-P23 | unguarded fire steps: IN_PROGRESS and a 5 s retry; the boot recovery exception | EQ-04, EQ-03 | ISSUE |
| EM-P24 | the entry cancel sets CANCELLED without predicate or fill check | EQ-14 | ISSUE |
| EM-P25 | EOD's resume ends kills that others raised during the fire | EQ-02 | ISSUE; KNOWN DEFECT (provisional) |
| EM-P26 | promotion quantity from the pre-cancel read; same-day restart after a failed `fire_now`; MIS and EOD both fill | EQ-19, EQ-05, EQ-20 | ISSUE |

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
- **Issue category:** intended against actual (a configured value ignored); configuration (examined: flow and state, consistency).
- **Intended behaviour and source:** CFG L362 `auto_resume_kill_switch: true  # if true, resume SOFT_KILL after EOD fire completes` (IS-054); M22 EOD5 and EOD12: resume only if the SOFT_KILL was set by this module; `auto_resume_kill_switch` (default true) (IS-071, IS-075); M22 tests: "resumed only if auto_resume_kill_switch=true" (M22 L245-249, IS-075); LD EOD4: "if cfg.auto_resume_kill_switch is True AND _we_set_soft_kill is True, call kill_switch.resume()" (IS-094). HISTORICAL.
- **Actual code path:** EOD L536-544 (`if self._we_set_soft_kill: self._ks.resume(...)`); the key is not a constructor parameter; `core/config_loader.py` L649 (a dataclass field only).
- **Actual behaviour and effective value:** FACT: the resume depends only on `_we_set_soft_kill` (EM-S047). With the committed value true the behaviour coincides with the sources; with false it would not.
- **Evidence:** EM-S002, EM-S047; A02 K-14 (inherited, R).
- **Result and classification:** ISSUE (latent part: the divergence needs a value other than the committed one). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails for the divergence (the committed value true does not produce it). Not given.
- **Severity or impact:** latent: basis — only `auto_resume_kill_switch: false` would show a difference.
- **Owner:** A12 (EOD); A02 (the key; A02 K-14 as recorded).
- **Cross-reference:** EM-P08; A02 K-14; EQ-02.
- **Rama:** not needed.

##### EQ-02 — EOD's resume clears whatever kill state is active at the end of the fire, a HARD_KILL or another component's kill raised during the fire included, although the sources say EOD must never interfere with an operator's kill (ISSUE; KNOWN DEFECT (provisional))
- **Area and flow:** the soft kill at the start of `_fire` (EOD L380-392) and the resume at its end (EOD L536-544); the kill switch's `soft_kill`, `hard_kill` and `resume` (KS L565-590, L700-735, L756-789; A13's code, contract only).
- **Issue category:** flow and state (a state cleared that another component set); intended against actual; consistency across components (examined: failure handling, weakness).
- **Intended behaviour and source:** LD EOD4: "If operator had previously HARD_KILL'd, we do not interfere"; rationale "Conditional resume avoids overriding an operator's deliberate kill" (IS-094); M22 EOD5: "resume() ONLY IF SOFT_KILL set by THIS module; no auto-resume if operator hard_kill" and its test "not resumed if HARD_KILL or different reason" (IS-071, IS-075); the kill switch's `resume` docstring: "Manual operator action only" (KS L756-765, IS-043). HISTORICAL.
- **Actual code path:** EOD L380-392 (`_we_set_soft_kill` set when `is_active("any")` was false at the start); KS L573-577 (a later `soft_kill` on SOFT is a no-op); KS L721-733 (`hard_kill` escalates SOFT to HARD); EOD L536-544 → KS L756-789 (`resume` sets INACTIVE from any state other than INACTIVE).
- **Actual behaviour and effective value:** FACT: when EOD set the soft kill, its resume runs at the end of the fire and sets INACTIVE even if, during the fire (2 s pause, up to 120 s grace, the sweep), another component escalated to HARD_KILL or raised its own soft kill (EM-S047). INTERPRETATION: a HARD_KILL raised by A11's or A13's paths in that window is cleared by EOD; the next boot then sees no same-day kill to halt on (SN-S110).
- **Evidence:** EM-S041, EM-S047; SN-S083, SN-S110; the lines above.
- **Result and classification:** ISSUE; KNOWN DEFECT (provisional). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT test: (a) holds: the code implements the conditional resume for this case (the `_we_set_soft_kill` guard exists to avoid overriding another kill); (b) holds: `resume` sets INACTIVE from HARD_KILL or SOFT_KILL for certain, so whenever another kill is active at the resume the guard fails to protect it; (c) holds: the case is one the sources say EOD handles (LD EOD4, M22 EOD5 and its test) and it can arise under the documented set-up (the committed wiring has HARD_KILL callers on other threads, for example A11's emergency path and A13's callbacks, and the fire lasts at least 2 s and up to the 120 s grace); (d) holds: the outcome contradicts every source found (IS-043, IS-071, IS-075, IS-094). Given (provisional), for ChatGPT's review. On a normal day the force-close soft kill is already active at 15:17, EOD sets none and does not resume (SN-S083); the case is reached on a day the force close had not fired before 15:17 or on a `fire_now`.
- **Severity or impact:** not minor: a HARD_KILL can be cleared without an operator. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD's resume); A13 (the kill states and `resume`, unchanged).
- **Cross-reference:** EM-P25; EQ-01; EJ-08 (the force-close kill held after EOD).
- **Rama:** not needed to classify.

##### EQ-03 — The IN_PROGRESS restart recovery fires with no time bound and before the startup reconcile, on the boot thread, and an exception from the due-branch recovery fire ends the start-up (ISSUE)
- **Area and flow:** `_check_restart_recovery` (EOD L1736-1887) from `post_wire_init` (MAIN L3866), before the startup `reconcile_once` (MAIN L3880) and sweep (MAIN L3891).
- **Issue category:** failure handling (restart recovery); flow and state (step order); intended against actual (a conflict the code resolves one way, IC-04) (examined: logic, weakness).
- **Intended behaviour and source:** EOD9 (docstring, EOD L27-28; M22 EOD9 and its tests L265-268; LD EOD9): recovery only before 15:30, "After 15:30 broker RMS auto-square-off should have fired; placing additional MARKET orders risks double-exit" (IS-013, IS-073, IS-075, IS-096); LD EOD3: "if row exists for today, set flag (no re-fire)" (IS-094); the later M-3 write-ahead text: "status=IN_PROGRESS -> prior fire crashed; recover (fire again)" (EOD L1740-1744, IS-016 family; undated in the file). HISTORICAL. Conflict IC-04: M-3's unqualified IN_PROGRESS recovery against LD EOD3 (no re-fire when a row exists) and EOD9's 15:30 rationale.
- **Actual code path:** EOD L1777-1815 (IN_PROGRESS: CRITICAL, flag, `_fire(recovery_fire=True)` with no due-time or market-close check; failure kept with CRITICAL and an alert); EOD L1879-1887 (the due branch: `_fire` with no `try`); MAIN L3866 outside any `try` in `_main_locked`, L2187-2190.
- **Actual behaviour and effective value:** FACT: a start at any hour of a day whose row is IN_PROGRESS runs a full fire, synchronously on the boot path (2 s pause, up to 120 s grace), before the startup reconcile and sweep (EM-S064, EM-S065). FACT: an exception from the due branch's fire ends the start-up; the row stays IN_PROGRESS with zero counts, so the next start fires again (EM-S065, EM-S077).
- **Evidence:** EM-S041, EM-S064, EM-S065, EM-S077.
- **Result and classification:** ISSUE (including a conflict between sources that the code resolves one way, IC-04). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails: M-3's text supports the IN_PROGRESS fire, so the outcome does not contradict every source. Not given.
- **Severity or impact:** not minor: restart recovery places exit orders after the market close and can stop the start-up. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U05).
- **Owner:** A12 (EOD); A01 (the boot order and its guards; A01 C13 and C15 as recorded, inherited).
- **Cross-reference:** EM-P16, EM-P23; A01 C13, C15 (section 4); EQ-21.
- **Rama:** not needed to classify.

##### EQ-04 — Unguarded steps of the fire leave the log row IN_PROGRESS with zero counts and, on the scheduled path, the poll re-runs the whole fire every 5 s while the error lasts, against M-3's "no auto-retry loop" (ISSUE)
- **Area and flow:** `_fire` (EOD L326-570) on the scheduled path (`check_and_fire`, EOD L202-236; the poll, EOD L290-312).
- **Issue category:** failure handling (an exception path that repeats orders' preparation and kill calls; no safe stop) (examined: flow and state, intended against actual).
- **Intended behaviour and source:** M-3: "Recovery of a recovery that also fails stays IN_PROGRESS and alerts the operator (no auto-retry loop)" (EOD L356-361, IS-016); `check_and_fire`'s comment: "If _fire() later raises, we reset the flag ... so check_and_fire() can retry on the next poll" (EOD L221-224, IS-016). HISTORICAL; the two texts describe different paths and neither bounds the scheduled retry.
- **Actual code path:** EOD L380-392 (kill calls, unguarded; `soft_kill` raises on a failed persist, KS L589-590), L873, L1063 (the two store reads that start PASS 1 and PASS 2, unguarded); EOD L229-235 (reset and re-raise); EOD L300-306 (the poll calls again every 5 s).
- **Actual behaviour and effective value:** FACT: an exception from one of those steps ends `_fire` with the write-ahead row IN_PROGRESS and zero counts and skips every later step; the scheduled path resets the flag and the poll calls `_fire` again every 5 s, each time re-writing the row (EM-S077). INTERPRETATION: a persistent failure (for example the kill-switch persist failing) repeats the clears, the write-ahead and the soft-kill attempt every 5 s until it clears or the process ends; the steps that would place exits are not reached while the error is before them.
- **Evidence:** EM-S041, EM-S077.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails (a raising step is not certain). Not given.
- **Severity or impact:** not minor: the close's alerting relies on the row and the summary, which are skipped. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (EOD); A13 (the kill persist, unchanged).
- **Cross-reference:** EM-P23; EQ-03.
- **Rama:** not needed.

##### EQ-05 — A same-day restart after a mid-day `fire_now` with failures skips the 15:17 run, whereas in the same process those failures re-arm it; a re-armed 15:17 fire replaces the `fire_now` row (ISSUE)
- **Area and flow:** `fire_now`'s re-arm (EOD L282-287) against the restart recovery's COMPLETE branch (EOD L1763-1775) and the one-row-per-date log (SS L1358-1406).
- **Issue category:** flow and state (two routes give different outcomes for the same day); consistency across components (examined: intended against actual, failure handling).
- **Intended behaviour and source:** M-O5 (22-Jul): reset the flag "when positions_failed>0 or cancels_failed>0" so the 15:17 squareoff runs (IS-123); EOD9 and LD EOD3: a row with failures gives a WARNING, no re-fire (IS-013, IS-094); LD EOD8: one row per day, INSERT OR REPLACE, "recovery overwrites partial row" (IS-096). HISTORICAL; M-O5 is later than EOD9 and does not name the restart path (IC-05).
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
- **Intended behaviour and source:** EOD's docstring: "with the lock already ensuring single execution" (EOD L330-331, IS-015); M22 EOD10: `fire_now` "marks _fired_for_date" (IS-074); LD EOD2: `fire_now` "bypasses all gates, CRITICAL, marks flag" (IS-094 family); MIS's serialisation note: overlap of two exit passes reverses positions (IS-005, by analogy only). HISTORICAL.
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
- **Intended behaviour and source:** CFG L49-53: 15:17 "does the WAL checkpoint and fund_manager.reset_daily_pnl, so it must NOT be moved earlier: any 15:07-15:17 realised P&L would be booked AFTER the day's RESET_PNL row" (IS-050); M-O5: the flag "STAYS set on full success" (IS-123); B1: a re-armed fire writes a second RESET_PNL row (IS-123); M22 EOD10: `fire_now` "keeps SOFT_KILL step" (IS-074). HISTORICAL. Conflict IC-06: the configuration comment against M-O5's acceptance of a mid-day reset.
- **Actual code path:** EOD L530-534 (`reset_daily_pnl`), L536-544 (resume), L271, L282-287 (flag); MAIN L811-814 (the callback's soft kill after `fire_now` returns).
- **Actual behaviour and effective value:** FACT: a successful daily-loss `fire_now` resets the daily P&L at that time and keeps the flag, so the scheduled 15:17 fire (with its sweep, WAL checkpoint and reset) does not run that day (EM-S040, EM-S041). FACT: if the fire set the soft kill it resumes it; the callback then sets its own soft kill (EM-S040).
- **Evidence:** EM-S039 to EM-S041.
- **Result and classification:** ISSUE, with MATCH parts (the flag staying set on success, as M-O5 states; the soft-kill step kept, as M22 EOD10 states). ISSUE parts: (i) the reset runs mid-day, against CFG L49-53 (IC-06); (ii) a short INACTIVE window between the resume and the callback's soft kill. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (M-O5 supports the outcome). Not given.
- **Severity or impact:** not established (the effect of the reset on the daily-loss gate is A09's).
- **Owner:** A12 (EOD; the callback's EOD call); A09 (the reset's effect, unchanged); A13 (the kill).
- **Cross-reference:** EM-P17; EQ-05, EQ-06.
- **Rama:** not needed to classify.

##### EQ-08 — EOD's MARKET orders (the no-LTP fallback and every promotion) carry no `market_protection`, which the broker's published rule from 1-Apr-2026 and the legacy's own records say is rejected (ISSUE, with a MATCH part)
- **Area and flow:** PASS 2's exit placement (EOD L1300-1308) and `_promote_limits_to_market` (EOD L1592-1722).
- **Issue category:** intended against actual (an external rule; the legacy's own design); failure handling (examined: consistency across components, weakness).
- **Intended behaviour and source:** FACT (web, 21-Dec-2026): market orders require a non-zero market protection from 1 April 2026, "otherwise they will be rejected" (IS-151); the reconciler's T2 classifier treats "market orders without market protection" as TERMINAL (ORC L2712-2725, IS-028); the 03-Sep design: "The no-LTP fallback must NOT be raw MARKET ... guaranteed to be rejected" (IS-118); the 03-Sep incident: EOD "converts — the 26 successful 15:17 exits are LIMIT" (IS-117). Earlier: LD EOD5 "MARKET orders guarantee fill" and M22 EOD5 (MARKET exits) (IS-095, IS-071), written before the rule. HISTORICAL apart from the web fact.
- **Actual code path:** EOD L1134-1150 (a quote failure sends every row MARKET); L1300-1308 (`place_order` without `market_protection`); L1666-1700 (promotion MARKET, no protection); ZA L639-654 (the field omitted when None; A04's).
- **Actual behaviour and effective value:** FACT: with an LTP the first exit is a LIMIT at LTP ∓ 1 % (MATCH part, EQ-36); without one, and at every promotion after the 120 s grace, the order is a MARKET without `market_protection` (EM-S051, EM-S056, EM-S059; SN-S090). INTERPRETATION: under the published rule those MARKET orders are rejected; whether any was rejected on a given day is UNKNOWN / NOT ESTABLISHED (SN-U03).
- **Evidence:** EM-S051, EM-S056, EM-S058, EM-S059; SN-S090 to SN-S093.
- **Result and classification:** ISSUE, with a MATCH part (the LIMIT first phase). FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds; (c) not established: the broker's answer is established only from a published page and legacy HISTORICAL records, not from the documented set-up (the A09 reading). Not given.
- **Severity or impact:** not minor: an unfilled EOD LIMIT is promoted to an order the broker rejects, leaving the intraday position to the broker's own square-off.
- **Owner:** A12 (EOD); A04 (the adapter field, unchanged).
- **Cross-reference:** EM-P11; SN-P11 (disposed of in section 8.2.1 to this record and AR-16); RC-P15 (AR-16).
- **Rama:** question Q-03 (whether EOD's MARKET fallback should exist at all, with protection, or be replaced by an escalation).

##### EQ-09 — EOD keys broker quantities by symbol and drops the sign; the promotion re-reads positions with no product filter; two OPEN intraday trades in one symbol would each take the whole broker quantity; a direction other than "LONG" exits with BUY (ISSUE (latent))
- **Area and flow:** `_exit_open_positions` (EOD L1070-1094, L1257-1260, L1169) and `_promote_limits_to_market` (EOD L1612-1616).
- **Issue category:** logic (sign and quantity); consistency across components (the reconciler defaults an empty direction to LONG, RC-S015) (examined: flow and state, weakness).
- **Intended behaviour and source:** LD EOD6: side from direction, quantity from `qty_filled` (IS-095); M25 RC19: positions carry product and side (IS-079); M-O5: "the E.5 broker-position filter re-queries broker truth so a retry cannot double-square" (IS-123). HISTORICAL.
- **Actual code path:** EOD L1070-1094 (`{symbol: abs(qty)}` for MIS and CO rows); L1257-1260 (broker quantity used when read); L1169 (SELL for "LONG", BUY otherwise); L1612-1616 (no product filter).
- **Actual behaviour and effective value:** FACT: as stated in the title (EM-S049, EM-S052, EM-S057, EM-S059). INTERPRETATION: a broker position whose sign is opposite to the local direction (for example after an oversell) is exited in the local direction for its absolute size, doubling it; a promotion counts a CNC quantity of the same symbol; two trades in one symbol over-close.
- **Evidence:** EM-S049, EM-S052, EM-S055, EM-S057, EM-S059; RC-S015.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established (a sign reversal, a same-symbol CNC position at 15:17 or two same-symbol intraday trades are not established under the documented set-up). Not given.
- **Severity or impact:** latent: basis — each case needs a state (reversed position, same-symbol delivery position, two trades) that the committed admission rules are not established to produce (EM-U04).
- **Owner:** A12; A07, A09, A10 (admission of a second same-symbol trade; their records unchanged).
- **Cross-reference:** EM-P09; EM-U04; AR-01 (the reconciler's symbol-keyed snapshot).
- **Rama:** not needed.

##### EQ-10 — EOD rounds its LIMIT price to two decimals and relies on the adapter's tick snap, whose fallback tick is 0.05 when the tick is unknown, while the residual exits price to the tick themselves (ISSUE (minor, latent))
- **Area and flow:** the LIMIT price (EOD L1275-1285) and the adapter's snap (ZA L564-569, L1383-1463; A04's).
- **Issue category:** logic (rounding); consistency across components (two pricing routes in one module) (examined: weakness).
- **Intended behaviour and source:** CFG L364 `limit_aggressive_pct: 0.01  # LTP ± 1% for the initial exit limit` (IS-054); the 03-Sep design RC-1: one exit constructor `marketable_limit_price(side, ltp, EMERGENCY_EXIT_BUFFER_PCT, tick)` (IS-118). HISTORICAL.
- **Actual code path:** EOD L1275-1285 (`round(ltp*(1∓0.01), 2)`); EOD L1516-1590 (residual exits through `marketable_limit_price`); ZA L564-569 (A04's snap; the comment at ZA L566 against its fallback is A04's).
- **Actual behaviour and effective value:** FACT: two pricing routes in EOD; the PASS 2 LIMIT relies on the adapter for tick validity (EM-S055, EM-S061).
- **Evidence:** EM-S055, EM-S061.
- **Result and classification:** ISSUE (minor, latent). FACT; HISTORICAL. KNOWN DEFECT not considered.
- **Severity or impact:** minor and latent: basis — the adapter snaps every LIMIT price to a tick before sending; only an unknown tick with a tick other than 0.05 differs, and the price stays marketable (1 % from the LTP).
- **Owner:** A12 (EOD's route); A04 (the snap, unchanged).
- **Cross-reference:** EM-P10; A02 K-07 (inherited, section 4).
- **Rama:** not needed.

##### EQ-11 — An `orders`-row insert failure after the exit was placed is handled as a failed exit: the trade is marked EOD_EXIT_FAILED and counted failed while its exit is working; on a `fire_now` that count re-arms a second fire (ISSUE (latent))
- **Area and flow:** PASS 2's per-row `try` (EOD L1300-1376).
- **Issue category:** failure handling (a success reported as a failure; a retry that can repeat an order) (examined: flow and state).
- **Intended behaviour and source:** LD EOD5: MARKET exit, tracking, "INSERT OR IGNORE orders leg 'EOD'"; any failure CRITICAL, `_mark_exit_failed`, continue (IS-095); M-O5: failures re-arm the 15:17 run (IS-123). HISTORICAL.
- **Actual code path:** EOD L1300-1350 (placement, `track`, insert in one `try`); L1360-1376 (failure handling).
- **Actual behaviour and effective value:** FACT: an insert exception after a placed order marks the trade EOD_EXIT_FAILED and counts it failed (EM-S056). INTERPRETATION: on a `fire_now` the failure count re-arms the 15:17 fire, which may place a second exit if the first has not filled when E.5 reads the broker.
- **Evidence:** EM-S039, EM-S056.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established (an insert failure after a successful placement is not established under the documented set-up). Not given.
- **Severity or impact:** latent: basis — needs a store write failure after a successful placement.
- **Owner:** A12.
- **Cross-reference:** EM-P12; EQ-05.
- **Rama:** not needed.

##### EQ-12 — The CO square-off: a missing entry broker ID raises instead of the commented "fall through to MARKET reverse", and the "<entry>_CO_CANCEL" marker row is written 'OPEN' with no broker ID and no tracking, so only the sweep can ever move it (ISSUE (minor, latent))
- **Area and flow:** the CO branch of PASS 2 (EOD L1166-1233).
- **Issue category:** intended against actual (a comment the code contradicts); flow and state (a status never updated) (examined: weakness).
- **Intended behaviour and source:** EOD L1173-1186 comment ("fall through to MARKET reverse", IS-018); EOD6 (CO positions are exited, IS-013). HISTORICAL. The CO route is unreachable at the committed wiring (A10 AS-01, as recorded; "CO has never been placed in production", MIS L86-87, HISTORICAL).
- **Actual code path:** EOD L1173-1186; L1198; L1216-1233.
- **Actual behaviour and effective value:** FACT: as stated in the title (EM-S053, EM-S054).
- **Evidence:** EM-S053, EM-S054; RC-S067.
- **Result and classification:** ISSUE (minor, latent). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails (the committed wiring produces no CO trade, A10 AS-01). Not given.
- **Severity or impact:** minor and latent: basis — no CO trade is produced at the committed wiring.
- **Owner:** A12.
- **Cross-reference:** EM-P13; A10 AS-01 (as recorded).
- **Rama:** not needed.

##### EQ-13 — A partly filled intraday entry's working remainder is not cancelled at EOD: PASS 1 selects only PENDING_FILL entries and SL/TGT legs (ISSUE)
- **Area and flow:** PASS 1 (`_cancel_pending_entries`, EOD L864-945; `_cancel_pending_exit_legs`, EOD L947-1025).
- **Issue category:** flow and state (partial-fill handling; a route that skips a step); intended against actual (examined: consistency).
- **Intended behaviour and source:** M22 EOD1 and EOD5: "cancel pending intraday orders first, then exit filled positions" (IS-070, IS-071); LD EOD5 step 1 (IS-095); the force-close comment: "force-cancel all pending entries" (CFG L738-740, IS-059). HISTORICAL.
- **Actual code path:** SS L1015-1039 (PENDING_FILL only); SS L1135-1167 (SL and TGT legs only).
- **Actual behaviour and effective value:** FACT: an ENTRY order of a PARTIAL trade is selected by neither query (EM-S045). INTERPRETATION: the remainder can fill after 15:17; the 15:15 force close cancels tracked entry legs (SN-S081), which may already have removed it (A04's).
- **Evidence:** EM-S045; SN-S081.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails (the force close may cancel the remainder first). Not given. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U03).
- **Severity or impact:** not minor: a position can grow after the square-off.
- **Owner:** A12; A04 (the 15:15 cancel, unchanged).
- **Cross-reference:** EM-P14; EM-U03; A01 C23 (inherited, section 4).
- **Rama:** not needed.

##### EQ-14 — EOD's entry cancel sets the trade and its ENTRY row CANCELLED with no status predicate and without reading the filled quantity, then releases the reservation (ISSUE)
- **Area and flow:** `_cancel_pending_entries` (EOD L864-945).
- **Issue category:** flow and state (premature closure; a status set over a newer one); failure handling (examined: intended against actual, consistency).
- **Intended behaviour and source:** M22 EOD5: on a successful cancel "CANCELLED + release EOD_CANCEL" (IS-071); LD EOD10: "entry cancel updates trades.status directly" (IS-095). HISTORICAL; neither addresses a fill racing the cancel.
- **Actual code path:** EOD L884-905 (two UPDATEs without a status predicate; no filled-quantity read); the release by `get_reservation_id_for_signal`.
- **Actual behaviour and effective value:** FACT: as stated (EM-S044). INTERPRETATION: an entry that filled in part, or whose fill moved the trade to OPEN or PARTIAL after the read, ends CANCELLED with its reservation released while a broker position exists; the residual sweep may flatten it later in the fire (EM-S060).
- **Evidence:** EM-S044, EM-S060.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails (a racing fill is not certain). Not given. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U07).
- **Severity or impact:** not minor: stored status and capital can disagree with the broker.
- **Owner:** A12.
- **Cross-reference:** EM-P24; EM-U07; AR-14 (CHECK6's similar blind write).
- **Rama:** not needed.

##### EQ-15 — The daily summary counts EXITING trades as closed (ISSUE)
- **Area and flow:** the daily summary (EOD L576-862).
- **Issue category:** consistency across components (status meanings); intended against actual (examined: logic).
- **Intended behaviour and source:** the stuck-EXITING design: EXITING is an active exit, not a close (SYSTEM_MAP L1885-1897, IS-124); EVF and RP count only OPEN and PARTIAL as open (IS-035, IS-033). HISTORICAL.
- **Actual code path:** EOD L582 (CLOSED, CLOSED_MANUAL and EXITING as closed); a missing `net_pnl` counts 0.0.
- **Actual behaviour and effective value:** FACT: an EXITING trade is reported as a closed trade with net 0.0 if `net_pnl` is unset (EM-S063).
- **Evidence:** EM-S063; RC-S026 to RC-S029.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails (no mechanism for EXITING in the summary).
- **Severity or impact:** not minor: the operator's daily summary can report a trade as closed that is still open (operator awareness).
- **Owner:** A12.
- **Cross-reference:** EM-P18; AR-30 (stuck EXITING).
- **Rama:** not needed.

##### EQ-16 — Texts of the EOD module that the code does not follow: the unused state machine and its "Register exit order with state_machine"; the docstring's fire order and the duplicated "Step 8" labels (ISSUE (minor))
- **Area and flow:** the EOD constructor (EOD L137) and `_fire`'s texts (EOD L21-22, L459, L536, L1048).
- **Issue category:** intended against actual (documentation); weakness (an unused dependency) (examined: consistency).
- **Intended behaviour and source:** EOD5 docstring: "soft_kill -> cancel entries -> exit positions -> log summary -> publish EodSquareoffComplete -> optional resume" (EOD L21-22, IS-013); EOD L1048 (IS-017). HISTORICAL.
- **Actual code path:** EOD L137 (stored, never used); L326-570 (order: clears and write-ahead before the soft kill; reset between publish and resume; summary after resume).
- **Actual behaviour and effective value:** FACT: as stated (EM-S037, EM-S042).
- **Evidence:** EM-S037, EM-S041, EM-S042.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails.
- **Severity or impact:** minor: basis — no order, state or alert depends on the texts or the unused field.
- **Owner:** A12.
- **Cross-reference:** EM-P07 (EOD part).
- **Rama:** not needed.

##### EQ-17 — EOD's exits close no local trade by themselves: the trade stays OPEN until CHECK1 marks it CLOSED_MANUAL (exit reason MANUAL), against EOD1's "PositionClosed via order_monitor fill flow" and the vocabulary's "OWN_EOD written by eod_squareoff" (ISSUE; the follow-up owner stays OPEN FOR RAMA under OIR A11-03)
- **Area and flow:** EOD exits (EOD L1300-1350, L1683-1700, L1516-1590) and the close of the local trade (ORC L1194-1498; A11's fill handler at the interface).
- **Issue category:** intended against actual; flow and state (closure without the stated route); incorrect closure-source attribution (examined: consistency across components).
- **Intended behaviour and source:** EOD1 docstring: "Publishes PositionClosed via order_monitor fill flow (not directly)" and "Does NOT call fund_manager on exit fills (order_monitor's flow)" (EOD L11-13, L36-40, IS-013); M22 L271-272: the fund manager is called on the fill by the order monitor (IS-075); the vocabulary: OWN_EOD "written by eod_squareoff" (IS-112). HISTORICAL.
- **Actual code path:** EOD L1312-1323 (`track(leg="EOD")`); `orders/order_manager.py` L148-163; OP L1774-1780 (orders not in `_fill_map` ignored); ORC L1230-1258, L1339-1343, L1365-1430.
- **Actual behaviour and effective value:** FACT: an EOD exit's fill updates its 'EOD' row (when one exists) but closes no trade; CHECK1 later marks the trade CLOSED_MANUAL with `exit_reason` 'MANUAL', releases capital and publishes `PositionClosed`; `closure_source` is OWN_EOD only when an 'EOD' row is COMPLETE or broker-named and the evidence is not contradictory or ambiguous (RC-S071; lead 2, re-proved). FACT: no EOD code writes `closure_source` (repository search).
- **Evidence:** RC-S011, RC-S013, RC-S017, RC-S020, RC-S022, RC-S071; HO section 2, lead 2.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: (a) fails for the stated route (no fill-flow close mechanism exists for EOD exits). Who should follow A12's exits stays OPEN FOR RAMA under OIR A11-03 (carried; not resolved here).
- **Severity or impact:** not minor: stored exit reason and closure attribution of the system's own exits; capital release waits for the reconciler.
- **Owner:** A12 (EOD and CHECK1); A11 (the fill handler; records unchanged).
- **Cross-reference:** AR-05, AR-07, AR-08; lead 2 and lead 6 (section 4.3); OIR A11-03.
- **Rama:** carried question under OIR A11-03 (section 11).

##### EQ-18 — The residual sweep counts a symbol whose PASS 2 exit failed as handled, so it is not retried, against FIX-182's "that we did not already exit"; its exits write no row and no trade link (ISSUE, with MATCH parts)
- **Area and flow:** `_sweep_residual_broker_positions` (EOD L1409-1514).
- **Issue category:** intended against actual; flow and state (residual-position handling) (examined: failure handling, consistency).
- **Intended behaviour and source:** FIX-182: "Flatten any non-zero MIS/CO broker position that the system placed ... but that we did not already exit. Human / untracked positions ... are left alone per the system-trades-only policy" (EOD L1409-1417, IS-019); its docstring: a read failure treats all residuals as system-owned, "safer to over-square" (EOD L1430-1443, L1474-1480, IS-019). HISTORICAL.
- **Actual code path:** EOD L1418-1420 (`handled_symbols` = every PASS 2 row's symbol, failed exits included); L1456-1480; L1516-1590 (no `orders` row).
- **Actual behaviour and effective value:** FACT: as stated (EM-S060, EM-S061). MATCH parts: human residuals are skipped; on a failed trades read all residuals are flattened, as the docstring states.
- **Evidence:** EM-S060, EM-S061.
- **Result and classification:** ISSUE, with MATCH parts. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails for the failed-exit retry (no mechanism retries it). Not given.
- **Severity or impact:** not minor: a system position whose EOD exit failed is left open at the broker after the sweep.
- **Owner:** A12.
- **Cross-reference:** AM-03 (the policy question); AR-07 (no row: external classification).
- **Rama:** Q-01 covers the policy part.

##### EQ-19 — The promotion's MARKET quantity is the one read before the LIMIT's cancel, so a LIMIT that fills between that read and its cancel is followed by a MARKET for the full quantity; a failed cancel is followed by the MARKET "anyway" (ISSUE)
- **Area and flow:** `_promote_limits_to_market` (EOD L1592-1722).
- **Issue category:** logic (quantity basis); failure handling (a retry that can repeat an order) (examined: flow and state).
- **Intended behaviour and source:** CFG L365: "seconds to wait before promoting unfilled LIMITs to MARKET" (IS-054); the promotion comment: proceed "with MARKET anyway" after a rejected cancel (EOD L1645-1660, IS-019); MIS's own statement of the both-fill hazard (IS-008, by analogy). HISTORICAL.
- **Actual code path:** EOD L1612-1616 (read), L1633, L1645-1666 (cancel, then MARKET for the read quantity).
- **Actual behaviour and effective value:** FACT: as stated (EM-S059). INTERPRETATION: over-close or reversed position when the LIMIT fills late or the cancel fails while the LIMIT is still working.
- **Evidence:** EM-S058, EM-S059.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails (a late fill is not certain). Not given. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U08).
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
- **Cross-reference:** EM-P26 (part iii); EM-U09; AM-05.
- **Rama:** not needed.

##### EQ-21 — A start after 15:30 on a trading day with no log row: the restart recovery declines to fire and alerts "EOD Squareoff Missed ... Review tomorrow", but it leaves the day's flag unset, and the EOD scheduler's first poll a few seconds later runs the full fire, because the due test has no upper bound (ISSUE; KNOWN DEFECT (provisional); found at the AUDIT)
- **Area and flow:** `_check_restart_recovery`'s late branch (EOD L1818-1877) followed by the scheduler (MAIN L4094-4100; EOD L290-312; `check_and_fire`, EOD L202-236; MW L194-205).
- **Issue category:** intended against actual; flow and state (a guard on one route undone by another); failure handling (restart) (examined: logic, consistency).
- **Intended behaviour and source:** EOD9 docstring: "Recovery-fire only if no log row AND now past EOD AND before 15:30" (EOD L27-28, IS-013); M-3 text: "no row AND past 15:30 -> CRITICAL alert, do not fire" (EOD L1744, IS-016); LD EOD9: "If past 15:30 and no log row: log CRITICAL ..., no fire ... placing additional MARKET orders risks double-exit" (IS-096); M22 EOD9 and its test "15:31 no row -> WARNING no fire" (IS-073, IS-075); the code's own alert body: "Broker RMS will auto-squareoff. Review tomorrow." (EOD L1859-1862). HISTORICAL.
- **Actual code path:** EOD L1824-1877 (the late branch returns without `self._fired_for_date[today_date] = True`, unlike the COMPLETE branch at L1763 and the due branch at L1884-1886); MAIN L3866 (recovery) then L4094-4100 (scheduler thread always started); EOD L202-236 (`check_and_fire`: due and not a holiday and flag unset → claim and `_fire(recovery_fire=False)`); MW L194-205 (`now.time() >= eod_squareoff`, no upper bound).
- **Actual behaviour and effective value:** FACT (re-read at the AUDIT, 21-Dec-2026): after the late branch's CRITICAL, event and alert, the poll finds the EOD due and the flag unset and runs `_fire`: the soft kill, PASS 1 cancels (with the trades set CANCELLED and reservations released), PASS 2 exits (LIMIT or MARKET), the 120 s grace and promotion, the residual sweep, the log row, the publish and `reset_daily_pnl`. The STUDY recorded the late branch (EM-S064) but not the unset flag; section 13 records this addition. INTERPRETATION: orders placed after 15:30 are expected to be refused by the broker for a closed market (not established), while the local state changes (cancels, failure marks, the reset, a COMPLETE row) happen in any case.
- **Evidence:** EM-S007, EM-S036, EM-S038, EM-S064; the lines above (re-read at the baseline).
- **Result and classification:** ISSUE; KNOWN DEFECT (provisional). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT test: (a) holds: the code implements a mechanism for the case (the late branch's "do not fire"); (b) holds: by the code's control flow the flag stays unset and the always-started scheduler's next `check_and_fire` on that date fires for certain while the process runs (the due test is true for any time after 15:17); (c) holds: the case (a start after 15:30 with no row) is one the code and its sources say they handle (EOD9, M-3, LD EOD9, M22's test), and it arises under the documented set-up whenever the process was down at 15:17 and starts again before the day ends (the cron registry's own comment anticipates the process being down at 15:17, IS-061); (d) holds: the outcome contradicts every intent source found. Given (provisional), for ChatGPT's review. The same unbounded due test also makes the scheduled first fire possible at any later hour of the day (EM-P04, EOD part).
- **Severity or impact:** not minor: exit orders and local state changes after the market close, against the stated double-exit rationale. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U05).
- **Owner:** A12 (EOD); A01 (the start sequence, unchanged).
- **Cross-reference:** EM-P04 (EOD part); EM-U05; EQ-03; AM-04; section 13 (STUDY addition).
- **Rama:** not needed to classify.

##### EQ-22 — Runtime of the EOD square-off: on which days it fired, with what counts and failures, and whether any of the races and partial-fill cases occurred, is not established (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the EOD square-off at runtime.
- **Issue category:** UNKNOWN (runtime evidence needed).
- **Intended behaviour and source:** as EQ-01 to EQ-21.
- **Actual code path:** as EQ-01 to EQ-21.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no runtime database or log survives (INV-S015). The legacy records state that the 15:17 path's exits were LIMIT and completed (27 of 27 'EOD' orders, IS-117) and the paper-mode crash-test report records EOD passes at 15:17 and 15:19 (IS-140, HISTORICAL, paper, earlier code); neither proves a live run at the baseline.
- **Evidence:** EM-U03, EM-U04, EM-U05, EM-U07, EM-U08, EM-U09; INV-S015; SN-S085.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. HISTORICAL.
- **Severity or impact:** not established.
- **Owner:** A12.
- **Cross-reference:** HO-U01; EQ-09, EQ-13, EQ-14, EQ-19, EQ-20, EQ-21.
- **Rama:** not needed.

### 6.4 MATCH records

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; owner; cross-reference |
|---|---|---|---|---|---|
| EQ-30 | The scheduler and the once-a-day gate | M22 EOD3, EOD4 (IS-071 family); LD EOD2, EOD3 (IS-094); LD P1_market_windows_api: the caller edge-triggers (IS-092) | MAIN L4094-4100 one daemon thread, 5 s; EOD L202-236: due, not a holiday, flag claimed under the lock; reset and re-raise on an exception | EM-S036, EM-S038 | MATCH (the unbounded due test is EQ-21; the retry loop EQ-04). Owner A12; A01 W-15 (inherited) |
| EQ-31 | The soft kill at the start of the fire | LD EOD4 first sentence; M22 EOD5 "SOFT_KILL reason EOD_SQUAREOFF" (IS-094, IS-071) | EOD L380-392: `soft_kill` only when no kill is active; `_we_set_soft_kill` tracked | EM-S047 | MATCH (the resume is EQ-01, EQ-02). Owner A12; A13 |
| EQ-32 | Cancelling pending intraday entries | M22 EOD5; LD EOD5 step 1, EOD10 (IS-071, IS-095) | EOD L864-945: PENDING_FILL trades with an MIS or CO ENTRY; cancel; CANCELLED; release "EOD_CANCEL"; CRITICAL and a failed count on a rejection | EM-S044 | MATCH (the missing predicate is EQ-14; PARTIAL remainders EQ-13). Owner A12 |
| EQ-33 | Cancelling the exit legs before the exits | M22 EOD5 (legs before exits, IS-071); the 2 s settle comment (IS-016) | EOD L947-1025: SL and TGT legs of OPEN or PARTIAL intraday trades cancelled; rows set CANCELLED; then `time.sleep(2)` | EM-S041, EM-S043, EM-S046 | MATCH (the order monitor's role in the pause is A04's). Owner A12 |
| EQ-34 | Selection of positions; delivery not touched | EOD6 (docstring L23-24; M22 EOD6; IS-013, IS-072); the operator alert texts (IS-133) | SS L1207-1249 via EOD L1063: OPEN or PARTIAL, `qty_filled > 0`, MIS or CO ENTRY; EXITING not selected | EM-S048 | MATCH (EXITING is AR-30's). Owner A12 |
| EQ-35 | The E.5 broker filter and broker-sized exits | M-O5: "the E.5 broker-position filter re-queries broker truth so a retry cannot double-square" (IS-123) | EOD L1104-1120: rows absent at the broker dropped (WARNING); L1257-1260: broker quantity used when read; a failed read falls back to `qty_filled` | EM-S050, EM-S055, EM-S067 | MATCH (its limits are EQ-09, EQ-20). Owner A12 |
| EQ-36 | LIMIT first, then promotion after the grace | CFG L363-365 (`LIMIT_THEN_MARKET`, 1 %, 120 s; "Audit 3.3", IS-054); the 03-Sep records: the LIMIT exits work (IS-117) | EOD L1134-1150, L1275-1285 (LIMIT at LTP ∓ 1 %); L1386-1407 (one 120 s sleep, then promotion) | EM-S051, EM-S055, EM-S058 | MATCH (the MARKET parts are EQ-08; the quantity basis EQ-19). Owner A12 |
| EQ-37 | Order fields, tracking and the 'EOD' row | LD EOD5, EOD6 (side from direction; tag EOD_SQUAREOFF; tracking; INSERT OR IGNORE leg 'EOD', IS-095) | EOD L1169, L1300-1350: side, tag, `track(leg="EOD")`, row leg 'EOD' status 'OPEN' | EM-S052, EM-S056 | MATCH (the insert inside the placement `try` is EQ-11; product 'MIS' fixed for the row). Owner A12 |
| EQ-38 | Per-row failure isolation and pacing; the failure mark | LD EOD5 ("any failure CRITICAL, _mark_exit_failed, continue"), EOD7; M22 EOD5 ("mark EOD_EXIT_FAILED, reconciler picks up") (IS-095, IS-071) | EOD L1360-1380: per-row catch, `_mark_exit_failed` (sets `exit_reason='EOD_EXIT_FAILED'`, status unchanged, L1724-1734), continue; 500 ms between rows | EM-S062, EM-S074 | MATCH: the status stays OPEN, so the reconciler's checks still act on the trade, as M22 states. Owner A12 (EM-P15) |
| EQ-39 | The write-ahead and completion rows | M-3 (EOD L356-361, IS-016); LD EOD8 (IS-096) | EOD L363-378 (write-ahead, failure logged and continue); L459-497 (completion UPDATE, fallback INSERT, CRITICAL if both fail) | EM-S041 | MATCH (the missing-row signal is A03 P-01's, inherited). Owner A12; A03 |
| EQ-40 | The tail of the fire: sweep, WAL checkpoint, publish, P&L reset | CFG L49-53 (15:17 does the WAL checkpoint and the reset, IS-050); M22 EOD5 (the event, IS-071) | EOD L442-447, L500-534 (each guarded) | EM-S041 | MATCH (mid-day reset is EQ-07). Owner A12; A03 D-14 (inherited) |
| EQ-41 | Restart with a COMPLETE row | EOD9; LD EOD3 ("if row exists for today, set flag (no re-fire)"; IS-013, IS-094) | EOD L1763-1775: flag set; WARNING when the row shows failures | EM-S064 | MATCH (the in-process difference is EQ-05). Owner A12 |
| EQ-42 | Restart with no row, past 15:17, before 15:30 | EOD9; LD EOD9; M22 test "restart 15:18 no row -> recovery" (IS-096, IS-075) | EOD L1879-1887: WARNING, flag, recovery fire | EM-S064 | MATCH (the missing `try` is EQ-03). Owner A12 |
| EQ-43 | The late branch's alerting | LD EOD9 (CRITICAL, "EOD missed, broker RMS may have auto-squared"; IS-096) | EOD L1825-1877: CRITICAL; open-row count; EOD_SKIPPED_LATE event and a CRITICAL alert when the count is not 0 | EM-S064 | MATCH for the alerting (the unset flag is EQ-21). Owner A12 |
| EQ-44 | `fire_now`'s re-arm on failure | M-O5 (IS-123) | EOD L276-287: reset on an exception or on `positions_failed > 0` or `cancels_failed > 0`; set on success | EM-S039 | MATCH (re-entry is EQ-06; the restart route EQ-05). Owner A12 |
| EQ-45 | A position MIS closed in part, at EOD | M-O5's E.5 rationale (IS-123) | EOD sizes from the broker quantity, so only the remainder is exited; a flat symbol is dropped by E.5 | EM-S067 | MATCH (working MIS exits are EQ-20). Owner A12 |

### 6.5 Handoffs to other topics

- A09: whether `reset_daily_pnl` changes the read that re-triggers the daily-loss callback (EQ-06, EQ-07): A09's; not re-checked.
- A13: `KillSwitch.resume` accepts a HARD_KILL from an automatic caller despite its "Manual operator action only" docstring (EQ-02): A13 records its own contract; A12 records its call.
- A01: the boot order (recovery fire before the startup reconcile) and the unguarded `post_wire_init` (EQ-03): A01 C13 and C15 as recorded.

### 6.6 Totals

EQ records: ISSUE 21 (EQ-01 to EQ-21), UNKNOWN / NOT ESTABLISHED 1 (EQ-22), MATCH 16 (EQ-30 to EQ-45). KNOWN DEFECT (provisional) given 2 (EQ-02, EQ-21). IDs EQ-23 to EQ-29 are not used.

### 6.7 Could not establish

- The broker's answer to regular orders placed after 15:30 (EQ-21) and to unprotected MARKET orders on particular days (EQ-08; SN-U03).
- Whether two same-symbol intraday trades can be admitted (EQ-09; EM-U04): A07, A09 and A10's.

### 6.8 Draft questions about intent for Rama (plain wording; not asked here)

- Q-03: When the end-of-day exit cannot use a limit price (no price available, or a limit has not filled after two minutes), what should happen: a market order with a protection band, or stop and alert you?
