# A11 AUDIT — PART AU5 (CNC GTT PROTECTION) — CHECKER'S CHECK

- Part: AU5 (CNC GTT protection; STUDY section 7, evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md)
- Round: 6 (run 11 of 16)
- Draft checked: /home/user/a11_audit_fieldwork/AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md
- Draft SHA-256 at checker start: 84fe85d81667d45966e626dc4a718bd3e0a322f3dd3602d2b096bc8b62d21059 (MATCH with the pinned value)
- Legacy baseline: trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf)
- Project records: algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631)
- Checker start: 15-Dec-2026 11:18 IST
- Checker end: 15-Dec-2026 13:27 IST (resumed runs: 12:23, 12:48 and 13:14 IST after three context-compaction stops; every pin and check (i) to (v) MATCH at each start, resume and the end)

## Section A — Record verdicts
STATUS: DONE (50 records: CONFIRMED 37, CORRECTED 13 (GT-01, GT-06, GT-08, GT-09, GT-10, GT-18, GT-22, GT-23, GT-25, GT-28, GT-32, GT-33, GT-35), NOT SUPPORTED 0, OUT OF SCOPE 0; no result changes; one KNOWN DEFECT classification changes, GT-18 contested -> considered and not given)

Every cited file:line below was opened at 970aabf by this checker (static reading only; every git grep carried the four
D-07 exclusions). Abbreviations as the draft: CG orders/cnc_gtt.py; CGM orders/cnc_gtt_monitor.py; FEE
orders/full_entry_engine.py; OP orders/order_placer.py; OM orders/order_manager.py; ORC orders/order_reconciler.py; SS
core/state_store.py; ZA broker/zerodha_adapter.py; PM orders/price_math.py; SYS config/system_config.yaml; CL
core/config_loader.py. "Draft" = the AU5 writer's draft (SHA-256 84fe85d8...). Checker intent sources are AU5C-IS-nnn
(section D).

| ID | Verdict | Note (file:line at 970aabf; for CORRECTED the exact change) |
|---|---|---|
| GT-01 | CORRECTED | Code facts, result (ISSUE, latent), KNOWN DEFECT test ((a) holds, (b) fails, (c) not established, not given), severity basis, owner and Depends-on (none) confirmed: CG L114-121 compute and send leg prices with no positivity, finiteness or limit-against-trigger check before ZA place_gtt (L702-754); a SELL limit is floored (PM L248-249 `round_to_tick(trigger_price * (1.0 - offset_pct), tick_size, mode="down")`); with the committed 0.03 offset only a 0.05 trigger floors to 0.0; the helper's ValueError is raised before any broker call. Three PM line references are off by one or two and change to: "PM L247-248" (SELL formula) -> PM L248-249; "PM L243-244" (ValueError for a non-positive trigger) -> PM L244-245; "PM L53-58, ROUND_FLOOR" -> PM L52-57 (ROUND_FLOOR at L53, quantize at L56; L58 is blank). Nothing else changes. |
| GT-02 | CONFIRMED | CG L247-248, L254-257, L259-262 raise `BrokerError(message)` with no context (core/exceptions.py L47-49: context is the kwargs dict, so `exc.context.get` at OP L3346 and L3351 returns None and ""); none of the three lowercased messages contains "trigger price" or "ltp cannot be validated" (OP L3353); ValueError is outside OP L3345's isinstance test. Fill path: OP L2909-2945 (classifier False -> CRITICAL, `_emergency_market_exit` L2940, hard kill L2944); exit retry: OP L3587-3648 (non-LTP branch L3629-3648); LTP-coded broker errors -> OP L2911-2919 and L3386-3395 (memory-only queue, OP L650). FEE L151-156 has no try. MATCH parts (AU5-IS-008 straddle text; AU5-IS-021 failure policy at OP L2850-2856) and the ISSUE part (one condition routed two ways by origin) are supported; KNOWN DEFECT (d) fails for the stated reason; "not minor" basis (retry vs market exit plus hard kill) is a protective-order and exit impact. Depends-on scope: see section G point 2 (the exit-retry half only; the fill-path half stands without P7-S130). |
| GT-03 | CONFIRMED | OP `_place_co_tgt_exit` L3128-3326 has no `is_gtt` test (FEE call L3190-3201, except L3202-3220, resolver L3222-3235, TGT spec from `legs.tgt_broker_order_id` L3239); the other two FEE callers test it (OP L2951, L3652). CO dispatch only on `fill_entry.order_protocol == "CO_PLUS_TGT"` (OP L1889, L2079, L2164); new trades take `self._default_protocol` (OP L961, L617) whose default is "LIMIT_TRIPLE" (OP L572), and main.py L3061-3087 passes no `default_order_protocol`; FullEntryEngine also defaults to "LIMIT_TRIPLE" (FEE L61; main.py L3040-3045 passes none). Rehydration reads a stored protocol (OP L830; FH-37 cited only). KNOWN DEFECT (a) and (c) fail as STUDY P7-S129 records; latent basis (a wiring other than the committed one) right. Depends on P7-S129: supported (the record audits exactly P7-S129's facts). |
| GT-04 | CONFIRMED | ZA L750 `str(resp.get("trigger_id") if isinstance(resp, dict) else resp)` gives "None" for a dict without the key; CG L134-149 caches, persists and (L162) returns the raw id unchecked; core/schema.sql L1220 `gtt_id INTEGER PRIMARY KEY` (a rowid alias: SQLite refuses a non-integer value with a datatype mismatch); CG L222-227 log only; OP L2546-2552 then calls OM `record_exits_verification(trade_id, 1, ...)`, which writes `exits_verified` (OM L282-287). Insert-failure route: ORC L833 prepass before the exclusion build ORC L866-870; adoption CGM L182-252; orphan sweep logs a row-less GTT only (CGM L339-346). Leg-update route: no row change on failure; next pass reaches CGM L515-516 -> `_qty_mismatch` deletes the GTT and latches (CGM L659-661). `int(gtt_id)` at ZA L791 is inside the adapter's try (L789-796). The record keeps the adoption (insert) case apart from the leg-update (quantity) case, and the stale-row case is GT-05 (section G point 4). KNOWN DEFECT (b) fails and (c) not established for the stated reasons; latent basis right. Depends-on: supported only for the insert-failure route met by adoption (a P7-S130 fact); the leg-update route and the verdict write stand without P7-S130 (section G point 2). |
| GT-05 | CONFIRMED | SS `update_gtt_state_legs` L2345-2368 (`WHERE gtt_id = ?` at L2364, no status predicate; returns rowcount L2368); CG L202-215 fall back to INSERT only when rowcount is 0. CGM L555 cleans the row on the dup branch without `forget`; `_recreate` sets the old status (CGM L631) before `forget` (CGM L632). The sweep deletes a broker-active GTT whose id is not in the pass's ACTIVE ids and whose row exists in any status (CGM L323, L336-357). KNOWN DEFECT (b) holds by SQL semantics, (c) not established; latent basis (an interleaving or a placement for a closed trade) right. |
| GT-06 | CORRECTED | Code facts confirmed: CG `_lock` L85 held only at L88-89, L95-96, L123-124, L140-141, L179-185 (not over the read-place-write-persist sequence L123-149); CGM `_lock` L105 held only at L669-673, L678-680; ORC `reconcile_once` takes a non-blocking lock (L640-656) and the poll loop runs `reconcile_once` then `_maybe_run_cnc_monitor` on one thread (L660-667, L669-689); start-up runs the monitor's reconcile and `reconcile_once` on the main thread (ORC L435-442; main.py L3880, L3961) after `order_monitor.start()` (main.py L3960). Gather before row read (CGM L122, L128); the sweep re-reads the row by id (L339) but skips only ids in the earlier row set (L337), so interleaving (2) is right. Result (ISSUE, runtime UNKNOWN) and the "not minor" basis stand. Change: the KNOWN DEFECT consideration names only (b); per BRIEF_AUDIT_COMMON section 5 it must state which conditions hold and fail; add: "(a) holds (the cache check-then-act of CG L123-141, the one-GTT-per-trade mechanism, and the sweep's leak test CGM L336-357); (b) fails (each outcome depends on timing); (c) not established (no evidence that the interleavings arise under the documented set-up beyond the existence of the threads); (d) not reached". Depends-on: supported for part (4) only, as the record says (section G point 2). |
| GT-07 | CONFIRMED | OP L2530-2552 (INFO log L2538-2545; `record_exits_verification(trade_id, 1, ...)` L2546-2550 in `try`; `except Exception: pass` L2551-2552); OM L282-287 writes `exits_verified`, `exits_verify_detail`; reports/daily_trade_review.py L489-490 and L550 read `exits_verified == 0` as a mismatch (A15's, pointer). No orders row, fill-map entry or tracking (MATCH parts); the "lands in Phase 2 ... carry-state columns" sentence is stale against the gtt_state writes (CG L80-83, L145-149). KNOWN DEFECT conditions and the audit-trail basis for "not minor" are right. |
| GT-08 | CORRECTED | Code facts confirmed: FEE `place_deferred_tgt_only` L213-236 has no intent test; OP `retry_tgt_for_trade` L2660-2760 (Guard 1 L2687-2695; intent from product L2709; call L2736-2740); exit-retry diversion OP L3532-3542; callers OP L3541 and orders/tgt_retry_manager.py L313. KNOWN DEFECT "not considered: (a) fails" is right (the FEE DELIVERY test sits only on `place_deferred_exits`, FEE L151). Changes: (1) the record names one reach only; a second reach exists that does not pass through the exit-retry queue: A12's in-flight entry recovery adopts a filled entry, flags `needs_tgt_retry` and relies on G5b for the SL in the same cycle (ORC L4434-4463, comment L4458-4459), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach `retry_tgt_for_trade` through orders/tgt_retry_manager.py L313 with an SL order row and intent DELIVERY (INTERPRETATION; A12's recovery code is a pointer, STUDY P7-S119 allocation note; scope note H-2). (2) Depends-on: P7-S130 is supported for the exit-retry reach only; the finding (no DELIVERY test on the TGT-only route; FEE L146-150 wider than the code) and the recovery reach stand without P7-S130 (section G point 2). (3) Severity: "latent" is supported for the exit-retry reach (it rests on an LTP-classified broker answer to a GTT placement, a server answer whose form is not established, P5-S117 (d)); for the recovery reach no latent basis is shown (an entry recovered in flight is a runtime event the committed wiring does not exclude; whether it occurred is UNKNOWN / NOT ESTABLISHED), so "latent" applies to the exit-retry reach only. Result stays ISSUE. |
| GT-09 | CORRECTED | Static facts confirmed (section G point 3): CGM L437-445 defer only on an exception; `or []` at L438-440 and ZA L945 (`list(res or [])`) and ZA L993 (`for row in (raw or [])`) turn a None answer into an empty list; routes (1) to (3) are right (rung 4 delete and finalise L519-526; finalise L527-528 and CLEANED L605; rung 5 recreate L531-533). Changes: (1) intent: the Y4 texts are scoped to "a broker gather failure" (CGM L24-25, L435-436); they apply squarely to a None answer (no data, converted to "no positions"), while for a genuine empty list they apply only under the reading that an empty answer while positions exist is "no data"; the record should keep the two apart. (2) Missed intent source AU5C-IS-001 (CGM L366-374, L383-391; section D): the paper blind-spot docstring states that `_gather()` returning "empty/empty/empty against a live ACTIVE row" makes `_handle_row` fall to rung 4 and `_finalize_gtt_exit` book a P&L, release capital and mark the row CLEANED, that "In live the premise is false anyway", and that "It does NOT change what the reconcile then does"; so for the all-empty case the designers state the outcome knowingly and leave it unchanged (paper premise; the live premise is a HISTORICAL claim); KNOWN DEFECT (d) "not reached" should note that this source does not contradict the outcome for the all-empty case. (3) Completeness: in route (3) the next pass's sweep deletes the first (still live) GTT as a "leak", since its row is now EXPIRED (CGM L336-357), so the two-GTT state lasts until that pass; and a holdings-only empty answer gives the same rung-4 outcome for a carried position (held 0, CGM L453-458). Broker semantics are rightly UNKNOWN / NOT ESTABLISHED (P5-S117 (b)). Result stays ISSUE (latent), with a MATCH part. |
| GT-10 | CORRECTED | Code facts confirmed: holdings summed per symbol with no product or sign filter (CGM L453-458); positions only when product is "CNC", each `max(0, qty)` (L459-482); `held` passed as the recreated quantity (L634) and the queued quantity (L668-673). Interpretations (1) to (3) follow from the ladder (L504-507, L510, L515-516, L519, L531-539). Changes: (1) "`_handle_row` L492" -> L491 (`held = int(held_qty.get(symbol, 0))`; L492 is blank). (2) Completeness: with a negative `held` and no trigger, rungs 3 to 5 all fail and the row returns "noop" every pass (L515, L519, L531, L541), so it is neither stamped healthy nor flagged. (3) Latent basis: the code's texts do contemplate shares and GTTs of a person in the account (CGM L95-99 "benign human GTTs that match the 0-trades case", L318-319, L341-342), but only for symbols with no open system trade; no source contemplates them in the trade's own symbol, so "an input other than the established ones" stands with that qualification. Result stays ISSUE (latent). |
| GT-11 | CONFIRMED | CGM L498-501 test only "triggered" and "active" (a non-dict entry, kept by `_gather` L449-451 through `getattr(g, "id")`, gives status ""); every other status takes rungs 3 to 5 like an absent GTT (L515-539). Writers at 970aabf (git grep of every gtt_state write, tests excluded): INSERT ACTIVE (CG L210, L217; CGM L234), TRIGGERED/EXPIRED through `_recreate` L631 (callers L533, L621, L687), CLEANED (CGM L555, L605); CANCELLED only at scripts/t2_cnc_gtt_realtest.py L345 (A19's); REJECTED by none. core/schema.sql L1229-1231 CHECK admits six values. KNOWN DEFECT and latent basis right. Added source (section D, AU5C-IS-003): ZA L813 lists the broker statuses the code mirrors, "active\|triggered\|cancelled\|expired\|rejected\|deleted", which supports the record. |
| GT-12 | CONFIRMED | CGM L488-516: lookup by id only (L497-498), status (L499-501), healthy on `present_active and held == row_qty` (L510-512, touch L511); no read of `trigger_values`, leg prices, leg quantities or the trades row in `_handle_row`; M2 (L135-147) and M1 (L510, L515) present. SS L2414-2421 `touch_gtt_state_verified` and its docstring (L2415) quoted right. KNOWN DEFECT "not considered: (a) fails" right (no mechanism compares legs or the trade's status); latent basis right. |
| GT-13 | CONFIRMED | CGM L519-526 (forensic log L523-524, `_safe_delete_gtt` L525 whose failure is logged only, L714-718; finalise with "GTT_EXIT" L526); `mark_trade_closed_gtt` SS L2423-2437; PositionClosed L597-603; WARNING alert L610-612; no CRITICAL on this route; a failed delete leaves the GTT for the next pass's sweep (L347-357). KNOWN DEFECT: (a) to (c) as stated; (d) "contested" is supported (section G point 6): the label half of the second reading rests on SS L2424-2428 alone ("Distinct from CLOSED_MANUAL: a GTT exit is SYSTEM-OWNED, not an external/human close"), while its CRITICAL half rests on docs/closure_source_contract.md, whose writers table (L43-49) names no GTT-monitor writer, although it names `GTT` as the delivery exit mechanism (L32-37, L61) and contemplates the Slice 2.5 CNC carry (L116-123); the record states this ("the contract does not list the GTT monitor among its writers"). Severity and labels right. |
| GT-14 | CONFIRMED | CGM `_resolve_exit_price` L692-712 (trades loop L696-701 with symbol, side, positive quantity and price only; silent swallows L702-703, L710-711; entry proxy L712); `_finalize_gtt_exit` passes no exit time (L591-593); SS L2456 and L2462 (`COALESCE(exit_time, ?)`). Monitor interval: ORC L335 `self._cnc_monitor_every = 60` and SYS L469 `poll_interval_sec: 15` (FACT about the file). KNOWN DEFECT ((b) fails), latent basis and UNKNOWN labels (L1-039, P5-S117 (f), (k)) right. |
| GT-15 | CONFIRMED | CGM L558-564 (`qty = int(trade["qty_filled"] or 0) if trade else int(r["qty"])` L561), L567-593; `_reprotect` L615-621 books nothing and does not close (MATCH part); a failed re-protect latches the retired row (L646; GT-18). KNOWN DEFECT names (a) to (c); (d) is not stated but is not reached once (b) fails, so no change. Latent basis (a GTT exit filled in parts, a broker event not established) right. |
| GT-16 | CONFIRMED | CGM L552-556 (gate; dup branch cleans only), L558-559 (trade read, unguarded), L567, L572-580 (costs; `round_trip_costs_or_zero` is fail-open and returns 0.0 on any error, broker/cost_calculator.py L331-353), L581-596 (one try: release L582-588, financials L591-593, ERROR log L594-596), L597-603 (publish, own try), L605 (CLEANED, unguarded), L606, L610-612 (alert always ends "Capital released."); SS L2423-2437 and L2439-2468 each in its own transaction. "No path completes a trade left after the gate" follows: a re-entry meets the gate (L552) and only cleans. KNOWN DEFECT (for the alert) and the "not minor" basis (capital, financials, operator awareness, audit trail) right. Two missed sources support the record (section D): AU5C-IS-002, broker/cost_calculator.py L320-323, names the cnc_gtt_monitor among the backstop close paths and states that "a cost-calculation failure must NEVER block a capital release", a locked margin being "strictly worse"; AU5C-IS-005, docs/audit/wave7_triage_21jul2026.md L82, lists "M-O7 _finalize_gtt_exit skips release on missing entry ... the `if entry_price>0 and qty>0` guard remains — confirm whether the skip now ALERTS" as NEEDS INVESTIGATION (HISTORICAL). No change to the result. |
| GT-17 | CONFIRMED | SS `mark_trade_closed_gtt` L2423-2437 and `record_gtt_close_financials` L2439-2468 write no closure axis; `set_trade_closure_axes` L1772-1792 (docstring L1776-1777 quoted right) is called only at ORC L1340 and scripts/backfill_closure_source_w8.py L246; `MECH_GTT` (core/closure_source.py L70) is written by no code. Open point 6 (section G): the contract's writers table (docs/closure_source_contract.md L43-49) names no GTT-monitor writer, so its binding on the monitor is not stated, as the record and section 12 say; the ISSUE also stands on the consistency basis the record names: the other close paths write the axes (OM `close_trade` L518-519, L625-671; ORC L1340), and a NULL axis is defined as "we do not know" (SS L1780-1781; OM L626-627), while the GTT close labels itself a system exit. KNOWN DEFECT "not considered: (a) fails" and the audit-trail basis right. |
| GT-18 | CORRECTED | Code facts confirmed: CGM `_recreate` L623-650 (status L631 and `forget` L632 inside the try; place L633-636 with the row's triggers; latch on `r["gtt_id"]` L646, itself unguarded inside the except; CRITICAL L647-649); SS `get_active_gtt_states` L2379-2382; ORC L866-870; CG L253-262. Change (KNOWN DEFECT (d)): a later legacy source was missed: AU5C-IS-004, docs/audit/wave7_triage_21jul2026.md L55 and L60 (21-Jul-2026, after the 04-Jul H-6 finding AU5-IS-058) classifies "M-O6 _recreate flips ACTIVE before place" under "NOT A DEFECT — latent / mitigated / clamped": "Fail-loud now — on failure sets `needs_review` + CRITICAL alert (no longer silent permanent-retire); residual flip-before-place window is alerted". That text accepts the failure outcome (a loud permanent retire), so the outcome does not contradict every intent source: (d) fails and the KNOWN DEFECT is "considered, not given" rather than "contested" (the count of section 6 changes accordingly; section F). The result stays ISSUE: the code resolves a conflict between the Y2 stand-down and ORC's exclusion intent (AU5-IS-031, AU5-IS-045) on one side and the triage's acceptance on the other, and the H-6 recommendation "keep the row ACTIVE so the ladder retries" was not taken. The latch write at L646, if it raises, also ends the pass (GT-25). Severity basis right. |
| GT-19 | CONFIRMED | CGM `_queue_preopen` L668-673 (queued `qty = held`); `_drain_preopen` L675-689 (copy and clear under the lock L678-680; row re-read L683; skip L684-686; `_recreate(..., old_status="EXPIRED")` L687-688); drain before the gather (L119-122); queue in memory (L94). Interpretation (1) is right: the drain's new row is the only ACTIVE one, so the same pass's sweep deletes the first, still-listed GTT (L336-357). KNOWN DEFECT ((b) fails) and latent basis right. |
| GT-20 | CONFIRMED | Section G point 5: every write of `needs_review` at 970aabf (git grep of all tracked files, tests excluded): the INSERT default 0 (SS L2338, schema L1232) and `set_gtt_state_needs_review(..., 1, ...)` at CGM L646 and L661 only; the setter (SS L2404-2412) has no caller with 0, and no SQL, shell or document in the clone holds a clearing statement. `_handle_row` returns at L495-496 before any comparison. ops_dashboard/backend/readers/db_reader.py L966-979 only reads the column (L972) for display: rightly a pointer. KNOWN DEFECT "not considered: (a) fails" and the recovery/detection basis right. |
| GT-21 | CONFIRMED | CGM L515-516 into `_qty_mismatch` L652-666 (forensic log L657-658; delete only `if gtt_present` L659-660 through `_safe_delete_gtt` L714-718, failure logged only; latch L661; CRITICAL L662-665 whose text says "Wrong-qty GTT cancelled; flagged for manual review." in every case). The row stays ACTIVE (no status write). MATCH parts and the alert-text ISSUE are right; KNOWN DEFECT (d) fails for the stated reason; awareness basis for "not minor" right. |
| GT-22 | CORRECTED | Code facts confirmed: SS L2345-2368, L2394-2402, L2404-2412, L2414-2421 each `WHERE gtt_id = ?` only; the A11 callers are exactly CG L203 and CGM L511, L555, L605, L631, L646, L661 (git grep of every gtt_state write); the trades gate has its predicate (SS L2433). Result (ISSUE, runtime UNKNOWN) and basis stand. Change: the KNOWN DEFECT consideration names only (b); add "(a) holds (the setters are the transition mechanism the texts name, SS L2395-2396); (b) fails (each outcome needs an interleaving); (c) not established; (d) not reached", as BRIEF_AUDIT_COMMON section 5 requires. |
| GT-23 | CORRECTED | Code facts confirmed: CGM L159-253 (status L185-186, row by id L190-191, reconstruct L193, candidates L203-205, refusals L207-231, insert L233-245, warn-once L304-311); no cache write on adoption; `hydrate_from_store` runs only at boot (main.py L3039); SS L2338-2342 stamps `last_verified_at = created_at`. Changes: (1) "L215-221" -> CGM L214-220 (the more-than-one-candidate branch). (2) The reach is narrower than stated: in the in-process persist-failure case of GT-04 the placer writes its cache before persisting (CG L140-141 precede L145-149), so after adoption the next `place_for_fill` for the trade finds the id and MODIFIES the adopted GTT (its leg update then matches the adopted row, which carries the same broker id): no second GTT. The cache misses only when the adopted GTT was never in this process's cache: a restart between the placement and the adoption (boot hydration main.py L3039 runs before the first `reconcile_once` at main.py L3880 and before ORC `start`, so the adopted row is not hydrated), or a GTT placed outside this process's placer (a GTT predating the table, AU5-IS-050). With a non-numeric id (GT-04) the cache holds the unusable id and the later modify fails at ZA L791. (3) KNOWN DEFECT (b) "holds for the cache miss ... for certain" changes to: holds only where the cache lacks the entry (restart or foreign GTT); (c) not established stays. The result stays ISSUE (latent), with MATCH parts; the latent basis becomes "a failed persist followed by a restart before adoption, or a foreign GTT, and a further placement for the same trade". Depends-on (adoption prepass, AU5's share of P7-S130 per BRIEF_AU5 section 4): supported as an audit-of-facts mark; the result does not turn on the open question (section G point 2). |
| GT-24 | CONFIRMED | CGM L134-147 (M2 every pass; rows skipped L144-146); `_soft_kill` L720-728 (A13 call and CRITICAL each time); no latch on the M2 rows; cap alert every pass while `n >= 45`, CRITICAL at 50 (L328-334; constants L49-51). Schema sentence (core/schema.sql L1212-1213) quoted right. KNOWN DEFECT "not considered: (a) fails" (no de-duplication on the M2 path) and the latent and "not minor" bases right. |
| GT-25 | CORRECTED | Code facts confirmed: `reconcile` L108-156 has no try around L128, the M2 loop, the row loop L144-147 or the sweep L150; callers catch and log at ERROR: ORC L435-439, L684-689, L704-707; payload shapes raise at CGM L262 (`cond.get` on a non-dict `condition`) or L265 (`len` of a value with no length), before the try at L267-275, and the same `condition` read raises at L738 in the sweep. Result (ISSUE with MATCH parts) and basis stand. Change: the KNOWN DEFECT consideration names only (b); add "(a) holds (the callers' except clauses ORC L438-439, L688-689, L706-707 are the mechanism for an exception in a pass); (b) fails (the loss needs an exception); (c) not established; (d) not reached". |
| GT-26 | CONFIRMED | `forget` (CG L91-96) has two callers at 970aabf, CGM L606 and L632 (git grep `\.forget(`, all tracked .py); the dup branch (CGM L552-556), OP's emergency exit and A12's closes do not call it. A stale entry is read only by a later `place_for_fill` for the same trade; the exit retry returns for a closed trade (OP L3522-3530) and `_recreate` forgets first (L632). UNKNOWN / NOT ESTABLISHED (intent for cleaning on other closes not established; no defect demonstrated) is the right result under BRIEF_AUDIT_COMMON section 5. |
| GT-27 | CONFIRMED | core/schema.sql L1220, L1240-1244 (no unique or partial index); inserts CG L210-221, CGM L234-240; the fresh-placement path inserts whenever the cache lacks the trade (CG L123-124, L136-138, L216-221) without a store check; adoption refuses a trade with an ACTIVE row (CGM L224-231); `_recreate` retires first (L631). OIR A03-03 (OPEN_ISSUES_REGISTER_2026-11-05.md L766-779) read: L777 says "the question whether the fresh-placement path can create a second ACTIVE row stays with A11", quoted right; H-05 stays UNKNOWN / NOT ESTABLISHED. Route (2) "after adoption" is correctly worded as a trade "whose ACTIVE row is not cached" (see the GT-23 correction: in-process persist failure keeps the cache entry). Kept UNKNOWN with separate static ISSUE records: right. |
| GT-28 | CORRECTED | Map confirmed at the script (A19's; read only, never run): `hydrate_from_store` L592; `place_for_fill` L377, L492; CANCELLED write L345; `get_active_gtt_for_trade` L394, L499; `get_active_gtt_states` L500, L522; no `CncGttMonitor(` outside main.py and tests. Line changes: "L567 (`_build_live_adapter`)" -> L568; "L569-570 (offsets ...)" -> L570-571; "L583-590 (`CncGttPlacer(...)` ...)" -> import L583, store L584, constructor L586-591. Result (UNKNOWN / NOT ESTABLISHED, kept; mapped only) and labels right. |
| GT-29 | CONFIRMED | CGM L696 (`reversed(self._adapter.get_trades() or [])`, first match returned); CGM L259-260 (docstring) and L267-269 (pairing by index, then sorted by trigger); no order-history read in P5 code. Kept UNKNOWN (server list order, P5-S117 (f)); static weakness separate in GT-14: right. |
| GT-30 | CONFIRMED | CGM L453-458 (every holdings row summed per symbol, no product or sign test; ZA L993-996 skips only a zero total), L459-482 (positions CNC only, `max(0, qty)`), L504-507 and L633-636. A negative total reaches "noop" when not triggered (L541) and the re-protect with that value when triggered: right. Kept UNKNOWN; GT-10 separate: right. |
| GT-31 | CONFIRMED | CGM L564, L568-571 and L589-590 (comments quoted right), L572-580 (`round_trip_costs_or_zero(..., product="CNC", ...)` with the calculator of main.py L3120), L591-593. The wrapper (broker/cost_calculator.py L303-353, A04's) returns 0.0 with an ERROR log when the calculator is missing or raises, as the record's "yields zero" says. Kept UNKNOWN (P5-S117 (k)); GT-14 and GT-42 separate: right. AU5C-IS-002 (section D) is a further source on this wrapper's intent for the monitor. |
| GT-32 | CORRECTED | Confirmed: main.py L3027-3039, L3880, L3952, L3960, L3961, L1762; ORC L428, L435-439, L442, L446-451, L756; CG L166-187 (failure L173-177); CGM L94, L531-539; OP `_add_to_exit_retry` L3361-3429, TTL `_EXIT_RETRY_TTL_SEC: float = 180.0` L450 with its comment L444-449, drop L3510-3520. Change: "OP `_pending_exit_retry` L649 (memory)" -> OP L650 (L649 is the comment line; STUDY P7-S130 also cites L650). KNOWN DEFECT split ((a) holds for hydration, (b) fails; (a) fails for the exit-retry case), latent basis and Depends-on (the exit-retry half only; the hydration half stands without P7-S130) right. |
| GT-33 | CORRECTED | Code facts confirmed: `delivery_enabled` appears in CG only at L64, L76 and the comment L112 (git grep), never read; ZA L593 refuses only a CNC `place_order` when false (ZA L420 stores it); ZA place_gtt/modify_gtt are ungated (docstrings L722-725, L773); FEE L151 selects the route by intent alone; SYS L142 false, L149 BOTH, L155 true (FACT about the file). Open point 7 (section G): "MATCH with a recorded conflict" is supported on the "names the earlier" limb, not on the date limb: the P1 texts (SYS L151-154; CL L2031-2036) and the P2 texts (ZA L722-725 "SLICE2.5-P2 (R2 guard split)"; PATHS.md L351 "**P2 guard split:**"; docs/SYSTEM_MAP.md L1388 "STEP 1.5 (R2 guard split)") carry no different calendar dates (CG L2 and CGM L2 both say 25-Jun-2026), but the P2 texts name the `delivery_enabled` lock they split, so they replace the P1 texts. Line changes: "CG L71-73" -> CG L71-72 (L73 is code), and "CG L8-12" -> CG L9-12 (L8 is blank), as section 9 itself cites (AU5-IS-001, AU5-IS-002). Result unchanged. |
| GT-34 | CONFIRMED | main.py L3029-3030; CG L74-75, L117-118; SYS L204 `sl_limit_offset_pct: 0.005` (comment names the intraday SL legs) and L205 `gtt_sl_limit_offset_pct: 0.03`; CL L357-363 (>= 0 and < 0.10) and L365-372 (> 0 and < 0.20). AU5-IS-014 (PATHS.md L352), AU5-IS-015 (main.py L3023-3026) and AU5-IS-016 (PM L229-241) quoted right. |
| GT-35 | CORRECTED | Code facts confirmed: CG L253 requires `sl_trigger < ltp < tgt_trigger` whatever the side; FEE L152 derives a BUY exit for a SELL entry; the three DELIVERY strategy files are `direction: "LONG"` (L9; git grep finds no other `intent: "DELIVERY"` strategy); core/schema.sql L1223 "SELL (both OCO legs exit a long)". Change: "every source found describes a long-only delivery route" is too wide: the A09 helper's docstring, which the writer cites as AU5-IS-016 with an ellipsis over this line, states "BUY  leg (exits a SHORT): limit = trigger * (1 + offset_pct), round UP" (PM L236) and computes it (PM L250-251), and FEE L152 can hand the placer a BUY exit side; no source states that a SHORT DELIVERY trade is expected, and the route texts (PM L238, ZA L694 "The two SELL LIMIT legs", ZA L718 "ascending: SL below, TGT above", schema L1223) describe a long one. The result stays MATCH, worded: "every source that describes the route describes it as long; the helper's generic BUY leg is not a route source". |
| GT-36 | CONFIRMED | main.py L3027-3036 builds the placer at function level with no enclosing condition; L3039 hydrates; FEE built with it L3040-3045; `tick_fn=broker_adapter._resolve_tick` L3034 (CL-10 coupling, A01's and A04's); CG `_safe_tick` L229-234 keeps a positive tick, else `DEFAULT_TICK` 0.05 (PM L27); monitor built L3109-3121 and passed only to ORC (L3136); callers ORC L437 (start-up), L687 (first in-hours poll, then every 60th in-hours poll, L682-684), L705 (prepass). Quotes AU5-IS-015, AU5-IS-051, AU5-IS-065 right. |
| GT-37 | CONFIRMED | FEE L151 (test), L152 (exit side), L153-156 (`place_for_fill` with symbol, side, qty, SL, target, trade_id, tag; no `entry_fill`), L157-164 (INFO log), L165-177 (`ExitLegsResult` with "gtt:<id>" ids, `sl_order_type="GTT"`, `tgt_placed=True`, `is_gtt=True`, `gtt_id`); no try; callers test `is_gtt` at OP L2951 and L3652. AU5-IS-019, -020, -051, -063 quoted right. |
| GT-38 | CONFIRMED | CG L123-124, L131-138 (`modify_gtt(gtt_id=existing, ...)` else `place_gtt(tag=tag, ...)`), L140-141; no product passed, so ZA's default "CNC" applies (ZA L713, L768), agreeing with SYS L157-160; ZA place_gtt never uses `tag` (L702-754; A04 OA-24); `gtt_for` (CG L87-89) has no non-test caller (git grep `gtt_for(`). |
| GT-39 | CONFIRMED | CG L166-187 as described; main.py L3039 runs on the main thread before FEE (L3040) and before `order_monitor.start()` (L3960); no other path calls `place_for_fill` before then (callers: FEE L153, CGM L633, A19's script only). Two ACTIVE rows leave the last row read in the cache (CG L180-185; no ORDER BY in SS L2382). |
| GT-40 | CONFIRMED | CGM L108-156 order as described: drain L119-120; gather L122; exception branch L441-445 (ERROR log, WARNING "GTT reconcile deferred") and return L123-125; rows once L128; paper announcement returns [] outside PAPER (L393-394); M2 L135-142; rows skipped L144-146; ladder L147; sweep L150; `_alert` L742-750. Test `test_broker_unavailable_defers_no_crash` (tests/unit/test_cnc_gtt_monitor.py L291-305) states exactly the deferral and "nothing acted on" as quoted. Severities match the SYSTEM_MAP P2 entry (docs/SYSTEM_MAP.md L1388, STEP 6). |
| GT-41 | CONFIRMED | Healthy CGM L510-512 (touch SS L2414-2421); fired and flat L504-506; gate SS L2430-2434 (predicate L2433); 0-row result cleans and returns "gtt_exit_dup" with no release or publication (CGM L552-556). `mark_trade_closed_gtt` has one caller (CGM L552; git grep), so the "duplicate observer" is a repeated monitor pass. Tests at tests/unit/test_cnc_gtt_monitor.py L113 and L145 exist with the names given. |
| GT-42 | CONFIRMED | CGM L567, L572-580 (literal "CNC" L577), L582-588 (`PRODUCT_TO_INTENT.get("CNC", "DELIVERY")` L584), L591-593; SS L2459-2465 (predicate L2464) admits the row the gate just labelled "GTT_EXIT" (CGM L552); main.py L3120 passes the shared calculator. Quotes CGM L568-571, L589-590, main.py L3120 right. |
| GT-43 | CONFIRMED | CGM L314-358: active filter L324-327; cap alert L329-334 (constants L50-51); skip of pass-ACTIVE ids L337-338; row-less GTT logged "unknown_gtt_left_alone", never deleted (L339-346); a GTT with a row: forensic log, WARNING "Orphan GTT cleaned", `_safe_delete_gtt` (L347-357). Tests at tests/unit/test_cnc_gtt_monitor.py L237, L250, L264 exist with the names given. Depends on P7-S130 for the unknown-GTT branch: supported (STUDY 19.1 P7-S130 names "logged by the orphan sweep (CGM L339-346)"); the MATCH result does not turn on the open question (section G point 2). |
| GT-44 | CONFIRMED | Inserts CG L210-215, L217-221, CGM L234-240, all through SS L2314-2343 (needs_review 0; `last_verified_at = created_at`, L2338-2342); reads `get_active_gtt_states` at CG L174, CGM L128, ORC L866; `get_gtt_state_by_id` (SS L2384-2392, int key with fallback) at CGM L190, L339; `get_active_gtt_for_trade` (newest ACTIVE, SS L2370-2377) at CGM L224, L683; CHECK core/schema.sql L1229-1231. SS L2380-2381 quoted right. |
| GT-45 | CONFIRMED | `get_trades` in CG and CGM: one call, CGM L696; L372 is in a docstring; fields `tradingsymbol`, `transaction_type`, `quantity`, `average_price` read at L697-701; swallow L702-703. |
| GT-46 | CONFIRMED | CG L114 (tick), L115-116 (`round_to_tick(..., mode="nearest")`), L117-118 (`calc_gtt_limit_price(exit_side, <rounded trigger>, <offset>, tick)`); limits computed from the rounded triggers. FH-36's `calc_tgt_price` at OP L2872-2879 and L3565-3572 cited only (D-49, D-52 D1), not re-audited: right. |
| GT-47 | CONFIRMED | CGM L173-177 (defer label on exception), L182-191 (dict, "active", id, no row of any status), L194-199 and L207-230 (four refusals through `_warn_adopt_once`), L304-311 (WARNING once per id; set L100), L246 (discard on adoption); no delete call in L159-253; `get_gtts() or []` (L174) adopts nothing on None. Quotes AU5-IS-028, AU5-IS-050, CGM L305-307 right. Depends on P7-S130: supported (STUDY 19.1 P7-S130 names the adoption prepass CGM L159-253); the MATCH result does not turn on the open question (section G point 2). |
| GT-48 | CONFIRMED | Every key, default, validator, read site and literal re-proved: CL L346, L350, L357-363, L365-372, L2030, L2037, L2044; SYS L142, L149, L155, L204, L205, L469; main.py L3021, L3029-3031, L3107-3108, L3119; CG L33, L74-76, L117-118; CGM L50-51, L91, L577, L584; ZA L420, L593, L713, L768; PM L27; ORC L335, L663; script L570-571 (A19's). CG and CGM read no configuration object of their own (constructor values only). Production values UNKNOWN / NOT ESTABLISHED: right. |
| GT-49 | CONFIRMED | CG L237 (docstring), L243-244 (truthy and `> 0`), L245-246 (WARNING on a quote exception), L247-248 (BrokerError); CGM L705-709 (quote step, truthy and `> 0`), L712 (entry proxy). L1-040 marked "disposition in AU3": right. |
| GT-50 | CONFIRMED | CG lock L85 held only at L88-89, L95-96, L123-124, L140-141, L179-185; CGM lock L105 only at L669-673, L678-680; no P5 lock across a broker call, store write or alert; `_adopt_warned` and `_paper_carry_warned` used unlocked (CGM L246, L308-309, L405-407) but only from monitor calls that run one at a time (main thread: main.py L3880 and ORC L435-442; then the single poll thread ORC L446-451, L660-667); Live GTT calls wait on the rate limiter (ZA L739, L787, L939, L957, L986). |

## Section B — Disposition verdicts (slice lines), E-ID and FH outcome check
STATUS: DONE (111 slice lines: CONFIRMED 102, CORRECTED 9 (A-138, A-141, A-142, A-148, A-149, A-163, A-167, B-016, B-023); count line at the end of this section)

Method: every line of inputs/allocation/AU5_ALLOCATION.txt (111 slice lines: A 30, B 30, C 0, D 0, E 32, F 2, G 15,
H 2) was matched to its row in draft section 2 (2.1 to 2.6). The disposition words were compared with the records
(Section A verdicts) and the cited code at 970aabf; the inherited items' quotes (section B of the slice) were compared
with the ledger copy (evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md, the 31 blocks) by this checker's own script
(AU5_CHECK/tools/compare_inherited.py, `python3 -I -B`, read-only, terminal output), and the owner text of each L1 item
with the original AUDIT record's Owner line that the ledger names (A03_AUDIT_2026-11-10.md L794, L1979, L1993, L2007,
L2021, L3133; A04_AUDIT_2026-11-13.md L2307, L2405, L2419, L2722, L2834, L3171, L4357, L4525, L4808, L4934, L2778;
A09_AUDIT_2026-12-06.md L971, L2423); the classification, treatment and status of each AFR item with the Audit Findings
Register row (AUDIT_FINDINGS_REGISTER_2026-11-06.md L387, L441-444, L501, L781, L788-789, L796, L799, L803, L807, L819,
L863, L875, L883, L892, L1663, L1716); the M1 subjects with the AUDIT table lines (A02 AUDIT L2309; A03 AUDIT L1075,
L2260-2262; A04 AUDIT L2875, L2881, L4963; A09 AUDIT L1156, L1166, L3807). Every ID, owner text, classification,
status and treatment in draft 2.3 matches the original exactly (the "…" truncations are the ledger's own). Draft rows
written "CONFIRMED (...). EXTENDED / NARROWED: ..." are read as the second word, with the point's facts confirmed.

### B.1 Slice section A (points for the AUDIT; 30 lines)
| Manifest ID | STUDY ID | Verdict | Note (file:line at 970aabf) |
|---|---|---|---|
| A-138 | P5 AP-01 | CORRECTED | Facts confirmed: CG L76 stores `delivery_enabled`; git grep finds it in CG only at L64, L76, L112 (no read); CG L9-12 is the "Phase 1 scope" text; MATCH with a recorded conflict supported on the "names the earlier" limb (Section A GT-33; Section G point 7). Line change: "CG L71-73" -> CG L71-72 (the flip-rider comment; L73 is the `_effect_handle` call). |
| A-139 | P5 AP-02 | CONFIRMED | main.py L3030 `gtt_tgt_limit_offset_pct=` the intraday `sl_limit_offset_pct`; GT-34 MATCH with three sources. |
| A-140 | P5 AP-03 | CONFIRMED | CG L115-121; PM L243-252 (ValueError L244-245, SELL floor L248-249). EXTENDED words right (ValueError raised before any broker call; GT-02). |
| A-141 | P5 AP-04 | CORRECTED | CG L253 confirmed (sl < LTP < tgt whatever the side). The words "every intent source found describes a long-only delivery route" change as in Section A GT-35: PM L236 and L250-251 state and compute a BUY leg "(exits a SHORT)", and FEE L152 can pass a BUY exit side; every source that describes the route (PM L238; ZA L694, L718; core/schema.sql L1223) describes it as long. Result MATCH unchanged. |
| A-142 | P5 AP-05 | CORRECTED | Facts confirmed: OP L3330-3359 (`_is_ltp_validation_error`: code 16418 or the two keywords, only for BrokerError / OrderRejectedError, L3345); CG L247-248, L254-257, L260-262; MATCH part right (CG L257 "handle via emergency exit"). The example in the EXTENDED words is wrong: the call before the adapter's try, ZA L739 `self._rl.acquire(...)`, raises `BrokerRateLimitError` (broker/rate_limiter.py L191, L215), a subclass of BrokerError (core/exceptions.py L243), so it is inside OP L3345's isinstance test; it reaches the same non-LTP route because its context carries no `kite_status_code` or `rejection_reason` (rate_limiter.py L194-196) and its message holds neither keyword. Change to: "any exception other than BrokerError or OrderRejectedError (for example A09's ValueError, PM L244-247, L252), and any BrokerError without code 16418 or the two keywords (for example the limiter's BrokerRateLimitError raised before the adapter's try, ZA L739; A04's), takes the same route". Result unchanged. |
| A-143 | P5 AP-06 | CONFIRMED | OP L3128-3326 has no `is_gtt` test (FEE call L3190-3201); the NARROWED words ("no trade entered by this process"; a rehydrated stored protocol, OP L830, FH-37 cited only) are a correct precision of "not reached at the committed wiring" (OP L572, L617, L961; main.py L3061-3087); Depends on P7-S129 supported (Section G point 2). |
| A-144 | P5 AP-07 | CONFIRMED | CG L131-149, L222-227; ZA L750; OP L2546-2552; EXTENDED leg-update route right (CGM L515-516, L659-661 against CG L196-197). Depends-on scope: Section G point 2. |
| A-145 | P5 AP-08 | CONFIRMED | CG L194-215; SS L2345-2368 (`WHERE gtt_id = ?` L2364). |
| A-146 | P5 AP-09 | CONFIRMED | CG L123-124, L140-141; CGM L190, L224-245; ORC L640. (GT-06's KNOWN DEFECT wording is corrected in Section A; the disposition stands.) |
| A-147 | P5 AP-10 | CONFIRMED | OP L2532-2552 (docstring L2536-2537 "lands in Phase 2"; `except Exception: pass` L2551-2552). |
| A-148 | P5 AP-11 | CORRECTED | FEE L146-150, L213-236 and Guard 1 (OP L2687-2695), the diversion (OP L3532-3542) confirmed. Changes as in Section A GT-08: (1) EXTENDED must add the second reach that does not pass through the exit-retry queue: A12's in-flight entry recovery flags `needs_tgt_retry` and relies on G5b for the SL (ORC L4434-4463), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach `retry_tgt_for_trade` (orders/tgt_retry_manager.py L313) with an SL row (INTERPRETATION; A12's code a pointer). (2) "Depends on P7-S130" holds for the exit-retry reach only (Section G point 2). |
| A-149 | P5 AP-12 | CORRECTED | CGM L437-440 confirmed. The EXTENDED words change to the three routes of GT-09: with holdings empty and the GTT listed, rung 4 deletes the live GTT and finalises the open trade (CGM L519-526); with both empty, rung 4 finalises it and the live GTT is deleted by the next pass's sweep as a leak (L527-528, L336-357); with the GTT list empty and the holding intact, rung 5 recreates a second GTT (L531-533). The Y4 texts (CGM L24-25, L435-436) govern squarely a None answer; a genuine empty list only under a reading, and AU5C-IS-001 (CGM L366-374, L383-391) states the all-empty outcome knowingly for paper (Section A GT-09; Section G point 3). |
| A-150 | P5 AP-13 | CONFIRMED | CGM L453-482; EXTENDED re-protect after a full exit right (L504-507). |
| A-151 | P5 AP-14 | CONFIRMED | CGM L498-541, L631. |
| A-152 | P5 AP-15 | CONFIRMED | CGM L486-541 (lookup by id L497-498; healthy test L510). |
| A-153 | P5 AP-16 | CONFIRMED | CGM L519-526, L714-718; alert L610-612; next-pass sweep L347-357. |
| A-154 | P5 AP-17 | CONFIRMED | CGM L692-712 (no product or order-id filter L697-700); SS L2459-2465. |
| A-155 | P5 AP-18 | CONFIRMED | CGM L561, L615-621. |
| A-156 | P5 AP-19 | CONFIRMED | CGM L552-612. |
| A-157 | P5 AP-20 | CONFIRMED | SS L2430-2434, L2459-2465; `set_trade_closure_axes` (SS L1772-1792) callers ORC L1340 and scripts/backfill_closure_source_w8.py L246 only. |
| A-158 | P5 AP-21 | CONFIRMED | CGM L623-650; ORC L866-870; F6 re-placement with the row's triggers (CGM L633-635) refused by CG L253-257 while the LTP stays beyond the fired trigger. (The KNOWN DEFECT change of GT-18 is carried at B-023.) |
| A-159 | P5 AP-22 | CONFIRMED | CGM L675-689 (row re-read L683). |
| A-160 | P5 AP-23 | CONFIRMED | SS L2404-2412; CGM L493-496; callers CGM L646, L661 only (Section G point 5). |
| A-161 | P5 AP-24 | CONFIRMED | CGM L652-666 against the docstring CGM L18-19 ("CRITICAL ONCE ... + cancel the wrong-qty GTT + NO recreate + NO soft-kill"): NARROWED to the alert-text ISSUE is supported. |
| A-162 | P5 AP-25 | CONFIRMED | SS L2345-2421. |
| A-163 | P5 AP-26 | CORRECTED | CGM L159-253; SS L2338-2342; NARROWED (by-symbol binding with the 0 / >1 / already-ACTIVE refusals, CGM L203-231, is the design) confirmed. EXTENDED changes as in Section A GT-23: a second GTT follows only where this process's cache lacks the trade's entry (a restart between the placement and the adoption, main.py L3039 before L3880; or a GTT not placed by this process's placer); after an in-process persist failure the cache already holds the id (CG L140-141 before L145-149), so a later `place_for_fill` modifies the adopted GTT. |
| A-164 | P5 AP-27 | CONFIRMED | CGM L134-142, L329-334, L720-728. |
| A-165 | P5 AP-28 | CONFIRMED | CGM L108-156; ORC L435-439, L684-689; the range CGM L261-266 holds the raising reads (L262 `cond.get`, L265 `len`), and L738. |
| A-166 | P5 AP-29 | CONFIRMED | CG L91-96; `.forget(` only at CGM L606, L632 (git grep); UNKNOWN / NOT ESTABLISHED is the right result. |
| A-167 | P5 AP-30 | CORRECTED | All seven texts of AP-30 (P5-S118) are dispositioned with their records. Line change: "CG L71-73" -> CG L71-72 (as A-138). CG L194-197 for AP-30's "CG L194-195" is a correct widening (L196-197 hold "reconcile adopts/heals it", GT-04). |

### B.2 Slice section B (inherited items and records, primary; 30 lines)
| Manifest ID | Item | Verdict | Note |
|---|---|---|---|
| B-016 | L1-016 A03 H-05 | CORRECTED | Quote, owner (A03 AUDIT L794), classification, status, treatment (AFR L387) exact; kept UNKNOWN. A11-side words: "a cache miss ... after adoption" changes to "a cache miss after adoption of a GTT that this process's cache does not hold (a restart between placement and adoption, or a GTT not placed by this process's placer)" (Section A GT-23, GT-27). |
| B-022 | L1-022 A03 Q-06 | CONFIRMED | Exact (A03 AUDIT L1979; AFR L441); GT-16, GT-17. |
| B-023 | L1-023 A03 Q-07 | CORRECTED | Exact (A03 AUDIT L1993; AFR L442). A11-side words "ISSUE (KNOWN DEFECT contested)" change to "ISSUE (KNOWN DEFECT considered, not given: (d) fails on AU5C-IS-004)" (Section A GT-18). |
| B-024 | L1-024 A03 Q-08 | CONFIRMED | Exact (A03 AUDIT L2007; AFR L443); GT-20 (Section G point 5). |
| B-025 | L1-025 A03 Q-09 | CONFIRMED | Exact (A03 AUDIT L2021; AFR L444); GT-22, GT-05; innings and smart-target parts left to AU3 and AU6. |
| B-032 | L1-032 A03 U-28 | CONFIRMED | Exact (A03 AUDIT L3133; AFR L501); kept UNKNOWN; GT-28 (line corrections in Section A). |
| B-034 | L1-034 A04 OA-17 | CONFIRMED | Exact (A04 AUDIT L2307; AFR L781); GT-04, GT-09 (OA-17's subject is the None answer, which the Y4 texts govern squarely). |
| B-036 | L1-036 A04 OA-24 | CONFIRMED | Exact (A04 AUDIT L2405; AFR L788); CG L137 `place_gtt(tag=tag, ...)`, CGM L636 `tag="recreate"`; ZA place_gtt never uses `tag` (L702-754). |
| B-037 | L1-037 A04 OA-25 | CONFIRMED | Exact (A04 AUDIT L2419; AFR L789); GT-46, GT-35, GT-01. |
| B-039 | L1-039 A04 RD-08 | CONFIRMED | Exact (A04 AUDIT L2722; AFR L799); kept UNKNOWN; CGM L696. |
| B-041 | L1-041 A04 RD-16 | CONFIRMED | Exact (A04 AUDIT L2834; AFR L807); kept UNKNOWN; negative total to the F6 re-protect (CGM L504-507, L633-636). |
| B-042 | L1-042 A04 RD-22 | CONFIRMED | Exact (A04 AUDIT table L2875, MATCH); GT-10. |
| B-046 | L1-046 A04 CS-12 | CONFIRMED | Exact (A04 AUDIT L3171; AFR L819); GT-12, GT-25, GT-23. |
| B-050 | L1-050 A04 PR-01 | CONFIRMED | Exact (A04 AUDIT L4357; AFR L863); ZA L713, L768 defaults; CGM L577, L584. |
| B-051 | L1-051 A04 PR-13 | CONFIRMED | Exact (A04 AUDIT L4525; AFR L875); GT-10. |
| B-052 | L1-052 A04 CG-06 | CONFIRMED | Exact (A04 AUDIT L4808; AFR L883); GT-42, GT-14; exit-fill side AU4's. |
| B-055 | L1-055 A04 CG-15 | CONFIRMED | Exact (A04 AUDIT L4934; AFR L892); kept UNKNOWN; GT-31, GT-14. |
| B-084 | L1-084 A09 PD-05 | CONFIRMED | Exact (A09 AUDIT L971; AFR L1663); GT-01, GT-02; emergency-exit side AU2's. |
| B-088 | L1-088 A09 PD-29 | CONFIRMED | Exact (A09 AUDIT table L1166, MATCH); GT-36 (CG L229-234). |
| B-089 | L1-089 A09 FL-09 | CONFIRMED | Exact (A09 AUDIT L2423; AFR L1716); GT-15, GT-16, GT-41; exit-fill side AU4's. |
| B-128 | R-19 A02 K-42 | CONFIRMED | Subject and owner text as A02 AUDIT table L2309 and the ledger; GT-33 (observation on the table cell: Section I item 4). |
| B-136 | R-27 A03 H-47 | CONFIRMED | A03 AUDIT L1075; GT-44, GT-11. |
| B-140 | R-31 A03 Q-33 | CONFIRMED | A03 AUDIT L2260; GT-44. |
| B-141 | R-32 A03 Q-34 | CONFIRMED | A03 AUDIT L2261; GT-41, GT-16. |
| B-142 | R-33 A03 Q-35 | CONFIRMED | A03 AUDIT L2262; GT-42, GT-16. |
| B-146 | R-37 A04 RD-29 | CONFIRMED | A04 AUDIT L2881; GT-45, GT-14. |
| B-150 | R-41 A04 CG-23 | CONFIRMED | A04 AUDIT L4963; GT-42; exit-fill side AU4's. |
| B-158 | R-49 A09 PD-19 | CONFIRMED | A09 AUDIT L1156; GT-46, GT-01; `calc_tgt_price` at OP L2872-2879 and L3565-3572 cited only (D-49, D-52 D1). |
| B-159 | R-50 A09 XC-10 | CONFIRMED | A09 AUDIT L3807; GT-33. |
| B-164 | M2 A04 CL-10 | CONFIRMED | main.py L3034 `tick_fn=broker_adapter._resolve_tick`; D-42 (2) pointer form; GT-36. |

Added side (not slice lines of section B; checked here and in Section E): L1-040 A04 RD-12 "disposition in AU3", GT-49
(A04 AUDIT L2778; AFR L803; CG L240-248; CGM L705-712): CONFIRMED. R-10 A04 RD-05 "disposition in AU4", GT-09 (AFR
L796; CGM L438-440; ZA L945): CONFIRMED.

### B.3 Slice section E (functions; 32 lines)
| Manifest ID | Function | Verdict | Note |
|---|---|---|---|
| E-109 | CG `__init__` L58-85 | CONFIRMED | GT-33, GT-36, GT-50 (store optional L83; cache L84; lock L85). |
| E-110 | CG `gtt_for` L87-89 | CONFIRMED | git grep `gtt_for(`: only the definition and tests/unit/test_cnc_gtt_slice25_p2.py L116, L118; GT-38. |
| E-111 | CG `forget` L91-96 | CONFIRMED | callers CGM L606, L632; GT-26, GT-18. |
| E-112 | CG `place_for_fill` L98-164 | CONFIRMED | GT-01, GT-02, GT-04, GT-34, GT-35, GT-38, GT-46 (also GT-06, GT-49). |
| E-113 | CG `hydrate_from_store` L166-187 | CONFIRMED | GT-39, GT-32. |
| E-114 | CG `_persist_state` L190-227 | CONFIRMED | GT-04, GT-05. |
| E-115 | CG `_safe_tick` L229-234 | CONFIRMED | GT-36. |
| E-116 | CG `_fresh_ltp` L236-248 | CONFIRMED | GT-02, GT-49. |
| E-117 | CG `_validate_trigger_distance` L250-262 | CONFIRMED | GT-35, GT-02. |
| E-118 | CGM `__init__` L58-105 | CONFIRMED | GT-36, GT-50. |
| E-119 | CGM `reconcile` L108-156 | CONFIRMED | GT-40, GT-24, GT-25. |
| E-120 | CGM `adopt_orphan_gtts` L159-253 | CONFIRMED | GT-23, GT-47. |
| E-121 | CGM `_reconstruct_from_broker_gtt` L256-282 | CONFIRMED | GT-23, GT-25. The draft's range L255-282 includes the `@staticmethod` line (L255); the slice's L256 is the `def`; no change needed. |
| E-122 | CGM `_delivery_open_trades_by_symbol` L284-302 | CONFIRMED | GT-23. |
| E-123 | CGM `_warn_adopt_once` L304-311 | CONFIRMED | GT-47. |
| E-124 | CGM `_orphan_sweep_and_cap` L314-358 | CONFIRMED | GT-43, GT-24. |
| E-125 | CGM `_announce_paper_carry_blind_spot` L362-432 | CONFIRMED | Live branch: returns [] outside PAPER (L393-394); GT-40. Its docstring is a missed intent source for GT-09 (AU5C-IS-001). |
| E-126 | CGM `_gather` L434-483 | CONFIRMED | GT-09, GT-10, GT-40. |
| E-127 | CGM `_handle_row` L486-541 | CONFIRMED | GT-11, GT-12, GT-13, GT-21, GT-41, GT-10, GT-19. |
| E-128 | CGM `_finalize_gtt_exit` L544-613 | CONFIRMED | GT-14, GT-15, GT-16, GT-17, GT-41, GT-42. |
| E-129 | CGM `_reprotect` L615-621 | CONFIRMED | GT-15, GT-18. |
| E-130 | CGM `_recreate` L623-650 | CONFIRMED | GT-18. |
| E-131 | CGM `_qty_mismatch` L652-666 | CONFIRMED | GT-21. |
| E-132 | CGM `_queue_preopen` L668-673 | CONFIRMED | GT-19, GT-32. |
| E-133 | CGM `_drain_preopen` L675-689 | CONFIRMED | GT-19. |
| E-134 | CGM `_resolve_exit_price` L692-712 | CONFIRMED | GT-14, GT-49. |
| E-135 | CGM `_safe_delete_gtt` L714-718 | CONFIRMED | GT-13, GT-21 (failure logged only, L717-718). |
| E-136 | CGM `_soft_kill` L720-728 | CONFIRMED | GT-24, GT-40. |
| E-137 | CGM `_forensic_log` L730-734 | CONFIRMED | GT-43, GT-13. |
| E-138 | CGM `_forensic_log_gtt` L736-740 | CONFIRMED | GT-43, GT-25 (L738 `.get` on a truthy non-dict `condition`). |
| E-139 | CGM `_alert` L742-750 | CONFIRMED | GT-40: silent return with no notifier (L744-745); send failure logged (L749-750). |
| E-140 | CGM `_now` L752-753 | CONFIRMED | GT-14, GT-50. |

### B.4 Slice section F (FH rows; 2 lines) and the cited-only rows
| Manifest line | FH row, branch | Verdict | Note |
|---|---|---|---|
| F FH-08 | DELIVERY branch only (P5 side): test FEE L151; exit side and call FEE L152-156; log and `ExitLegsResult` FEE L157-177; comment FEE L146-150 | CONFIRMED | Four parts as the draft gives them: GT-37 (MATCH; FEE L68-69 "None → the CNC gate is inert"), GT-35, GT-02 (no try), GT-04 (id unchecked), GT-08 and GT-03 (the comment's "SINGLE centralized gate"). Non-DELIVERY branches FEE L179-211 left to AU1: right. GT-08 is CORRECTED in Section A, which does not change this outcome. |
| F FH-34 | `OP._finalize_cnc_gtt` OP L2530-2552, calls OP L2951-2953 and L3652-3654 | CONFIRMED | GT-07 (ISSUE with MATCH parts). The draft's "OP L3650-3654" for the second call includes the comment lines L3650-3651; the test is at L3652. |
| (not a slice line) | FH-36 `calc_tgt_price` OP L2872-2879, L3565-3572 | CONFIRMED | "cited only (D-49, D-52 D1)", citing record GT-46 (also B-158). |
| (not a slice line) | FH-37 `rehydrate_fill_map` (stored protocol read OP L830) | CONFIRMED | "cited only (D-49, D-52 D1)", citing record GT-03. |

### B.5 Slice sections G (15 lines) and H (2 lines)
| Manifest line | Item | Verdict | Note |
|---|---|---|---|
| G | STUDY 7.1 | CONFIRMED | GT-36, GT-33, GT-37, GT-03, GT-48 cover P5-S001 to P5-S015; P5-M02 (OP's guards before the FEE call, FH-36, P1's) needs no AU5 record. P5-M01's further readers of the three switches (main.py L2406, L2695-2698, L3190-3211, L3458-3464; signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149) are other topics' and are cited by no record: a pointer completeness item, Section C item C-M1 (no result changes). |
| G | STUDY 7.2 | CONFIRMED | GT-01, GT-02, GT-04, GT-05, GT-34, GT-35, GT-38, GT-46, GT-49 (and GT-06 for the lock, P5-S031). |
| G | STUDY 7.3 | CONFIRMED | GT-37, GT-07, GT-08, GT-02, GT-03. |
| G | STUDY 7.4 | CONFIRMED | GT-40, GT-09, GT-10, GT-11, GT-12, GT-13, GT-21, GT-41, GT-24, GT-25. |
| G | STUDY 7.5 | CONFIRMED | GT-14, GT-15, GT-16, GT-17, GT-41, GT-42. |
| G | STUDY 7.6 | CONFIRMED | GT-18, GT-19, GT-23, GT-47, GT-43, GT-24 (and GT-21 for the mismatch, GT-25 for P5-M03). |
| G | STUDY 7.7 | CONFIRMED | GT-22, GT-20, GT-05, GT-16, GT-41, GT-11 (and GT-17 for P5-S091). |
| G | STUDY 7.8 | CONFIRMED | GT-32, GT-39, GT-26, GT-23 (P5-M04 start-up reconcile on the main thread: GT-32, GT-50). |
| G | STUDY 7.9 | CONFIRMED | GT-48, GT-33, GT-34 (see 7.1 for P5-M01's other-topic readers). |
| G | STUDY 7.10 | CONFIRMED | GT-50, GT-06, GT-25, GT-01, GT-02. |
| G | STUDY 7.11 | CONFIRMED | GT-28 (line corrections in Section A). |
| G | STUDY 7.12 | CONFIRMED | draft 2.3 (every quote exact; B-016 and B-023 corrected above). |
| G | STUDY 7.13 | CONFIRMED | draft 2.1 and 2.2 (H34 list checked in Section G point 9). |
| G | STUDY 7.14 | CONFIRMED | draft sections 5, 10 and 12 (checked in Section F). |
| G | P5-S001..P5-S123 + P5-M01..P5-M05 (128) | CONFIRMED | The draft states the range was read in full; its section 11 holds three observations (checked in Section F and Section G point 13); further observations of this checker: Section I. |
| H | P7-S129, P7-S130, P7-S132 OPEN FOR RAMA | CONFIRMED | Preserved; nothing answered, relabelled or turned into an allocation note; P7-S132 not audited in AU5. The record list is checked in Section G point 2 (marks narrowed for GT-02, GT-04, GT-08, GT-23, GT-43, GT-47 to the parts that audit P7-S130's facts; no further record depends). |
| H | P4-S191, P4-S193, P5-S121 allocation notes (F-17) | CONFIRMED | P5-S121 carried unchanged as an allocation note (EV-P5 L2060-2085, label FACT since F-17); P4-S191 and P4-S193 AU4's. The recovery reach added to GT-08 (A12's in-flight recovery and G5b) is the SL-row writer that P5-S121 points to A12; it is an INTERPRETATION about A12's code kept as a pointer, not new evidence that reopens P5-S121 (Section H scope note H-2). |

Count: slice section A 30 (CONFIRMED 23, CORRECTED 7: A-138, A-141, A-142, A-148, A-149, A-163, A-167); section B 30
(CONFIRMED 28, CORRECTED 2: B-016, B-023); section E 32 (CONFIRMED 32); section F 2 (CONFIRMED 2); section G 15
(CONFIRMED 15); section H 2 (CONFIRMED 2). Total 111: CONFIRMED 102, CORRECTED 9. E-IDs with a correct outcome: 32 of
32. FH rows/branches: FH-08 DELIVERY branch (4 parts) and FH-34 correct; FH-36 and FH-37 "cited only (D-49, D-52 D1)"
with their citing records: correct.

## Section C — Proposed new records and missed items
STATUS: DONE (1 proposed record, proposed GT-51; 4 missed items without a new record; every code fact and source re-proved at 970aabf on the resume of 15-Dec-2026 13:16 IST)

### C.1 Proposed record (block form, all fields of BRIEF_AUDIT_COMMON section 6)

##### proposed GT-51 — The adoption prepass defers on a broker failure with an ERROR log and no alert, and the reconciler discards its result, while the module's Y4 text says a gather failure defers and alerts (ISSUE, with a MATCH part, latent)
- Area and flow: STUDY 7.6 (adoption of orphan GTTs, FIX-183 prepass) and 7.4 (Y4); `adopt_orphan_gtts` at its call
  site in A12's reconcile cycle.
- Issue category (and categories examined): failure handling; alerting (log and alert texts). Examined also: intended
  against actual; consistency across components (the monitor's own gather, CGM L441-445, does alert).
- Intended behaviour and source: "Y4: a broker gather failure DEFERS the cycle + alerts — it never crashes and never
  treats "no data" as "no positions"." (CGM L24-25; AU5-IS-027); SYSTEM_MAP's P2 entry: "**Y4** broker-gather
  failure → defer+alert (never crash / never treat no-data as flat)" (docs/SYSTEM_MAP.md L1388; AU5-IS-049) (the CGM
  quote spans CGM L24-26: "Y4: a broker" L24, "gather failure DEFERS ..." L25, "as "no positions"." L26); the
  prepass's own text: "Fail-safe: a broker gather failure defers (never crashes, never treats no-data as no-GTTs)"
  (CGM L170-171; AU5-IS-028), which names no alert; the reconciler's: "Never raises — a prepass failure must not stop
  the reconcile's own safety checks from running." (ORC L695-696; AU5-IS-047). A later legacy finding (HISTORICAL):
  "One blemish: `cnc_gtt_adoption: get_gtts failed: ReadTimeout` **1× (08-Jul), ERROR-swallowed, no alert**
  (IA-P4-05b)" (docs/audit/integrity_audit_2026.md L1302-1303; AU5C-IS-012; its runtime count is a HISTORICAL account).
- Actual code path: CGM `adopt_orphan_gtts` L173-177 (`get_gtts()` in a try; on any exception an ERROR log
  "cnc_gtt_adoption: get_gtts failed" and the label "adopt_deferred:broker_unavailable"; no `_alert` call); ORC
  `_run_gtt_adoption_prepass` L691-707 (calls `adopt_orphan_gtts()` at L705 and discards the returned labels; its own
  except L706-707 logs ERROR only); call site ORC L833, before the delivery-exclusion build (ORC L866-870) and CHECK1.
- Actual behaviour and effective value: FACT: a failed GTT read in the prepass leaves only an ERROR log; no alert is
  sent and the label is dropped; the reconcile cycle then builds its exclusion and runs CHECK1 without the prepass's
  adoption. FACT: the monitor's own pass alerts on the same kind of failure (CGM L441-445, WARNING "GTT reconcile
  deferred"), but runs only at start-up and on every 60th in-hours poll (ORC L335, L682-687), while the prepass runs on
  every reconcile cycle (ORC L833). Production behaviour of the broker read: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P5-S078, P5-S079 (adoption), P5-S045 (no try per step), AU5-IS-028. INTERPRETATION: the
  prepass exists to adopt a row-less carried GTT "before CHECK1 can mis-close it" (ORC L692-695; CGM L164-167); when
  its GTT read fails but the cycle's later broker reads succeed, CHECK1 runs on that cycle without the adoption and
  the only trace of the skipped prepass is an ERROR log line. The deferral itself (no crash, no action on missing
  data, the cycle continues) is what CGM L170-171 and ORC L695-696 state: a MATCH part. The missing alert differs from
  the module's Y4 text "+ alerts" (CGM L24-25), which governs "a broker gather failure" without excepting the prepass.
  Test tests/unit/test_cnc_gtt_adoption_fix183.py L223-232 (`test_broker_unavailable_defers`) asserts only the label
  (HISTORICAL; not run).
- Result and classification: ISSUE, with a MATCH part (the deferral). FACT; INTERPRETATION; HISTORICAL (the integrity
  audit's account). KNOWN DEFECT not considered: (a) fails (no alert mechanism on this path).
- Severity or impact: latent (needs a failed `get_gtts` read in the prepass, a server answer other than the established
  ones). Not minor: it affects operator awareness of a skipped protection step, namely the adoption that keeps a
  row-less carried trade out of CHECK1 (ORC L692-695).
- Owner: A11 (CGM L173-177); A12 (the prepass call site and the discarded result, ORC L691-707, L833; CHECK1's own
  consequence is A12's, pointer); A14 (alert delivery: none here).
- Cross-reference: GT-47 (MATCH for the prepass's warnings and fail-safe; this record adds the missing alert); GT-40
  (the monitor's own deferral alert); GT-09 (the Y4 texts); GT-23; L1-046 (A04 CS-12, the GTT payload); AU5C-IS-012.
- Depends on: P7-S130 (OPEN FOR RAMA), as an audit-of-facts mark in the same sense as GT-23 and GT-47 (the adoption
  prepass is AU5's share of P7-S130 under BRIEF_AU5 section 4); the result does not turn on the open question.
- Rama: no; the Y4 text states the intent.

### C.2 Missed items (no new record; each completes an existing record)
- C-M1 (affects GT-33, GT-48; STUDY 7.1, 7.9; lead P5-M01): the other topics' readers of the three delivery switches are
  cited by no record: `delivery_enabled` at main.py L2406 (adapter), L2695-2698 (bucket split, A09's), L3190-3211
  (boot summary and delivery-lock log, A01's), L3458-3464 (the config auditor's A5 BLOCK, exit 3; core/config_auditor.py
  L271-296, A01's and A02's); `force_intraday_only` and `trade_type` at main.py L2697-2701 and in the strategy and
  signal gates (signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149;
  A07's); further readers re-proved on the 15-Dec-2026 13:16 IST resume: main.py L3161-3179 (`force_intraday_only` and
  `trade_type` handed to the signal processor and the boot "will trade" summary), core/config_auditor.py L192-201
  (the A1 contradiction rule for `force_intraday_only` with `trade_type` DELIVERY) and L300-313 (the silenced-strategy
  rule). GT-48 rightly limits itself to P5 code's reads; a pointer line in GT-48 would complete the Q8 read-site
  list. No result changes (at the committed values none of these readers blocks a DELIVERY trade: P5-M01's check,
  INTERPRETATION).
- C-M2 (affects GT-08; scope note H-2): the A12 in-flight recovery reach to the TGT-only route (ORC L4434-4463,
  L975-981; orders/tgt_retry_manager.py L313), given as a correction in Section A.
- C-M3 (affects GT-09, GT-10): the two-GTT window in GT-09's route (3) and the negative-`held` "noop" of GT-10 (CGM
  L515, L519, L531, L541), given as corrections in Section A.
- C-M4 (affects A-142, GT-02): the limiter abort before the adapter's try (ZA L739) is a BrokerRateLimitError, a
  BrokerError (core/exceptions.py L243), not "an exception other than BrokerError"; Section B A-142. It is P7-S132
  SQ2's mechanism for a DELIVERY trade and is not audited in AU5.

## Section D — Intent-source re-search
STATUS: DONE (10 families re-searched; 14 sources added, AU5C-IS-001 to AU5C-IS-014; 4 corrections to cited sources; every added source re-read at its lines on the resume of 15-Dec-2026 13:16 IST)

Every `git grep` below ran at 970aabf with ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*'
':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'; no recursive grep was used. All legacy sources are
HISTORICAL; a test states an expectation and was not run.

### D.1 Re-search by Document 04 section 5.1 family
| Family | How searched (this checker) | What found | Sources added |
|---|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | git grep `delivery_enabled` (all .py), `gtt_sl_limit_offset_pct`, `sl_limit_offset_pct`, `force_intraday_only`, `trade_type`, `poll_interval_sec`, `_GTT_CAP`, `_MIN_TRIGGER_DISTANCE_PCT`; SYS L138-162, L204-205, L469, CL L346-372, L2030-2044, core/schema.sql L1205-1246 read | the draft's sources (AU5-IS-010, -011, -044, -060, -061) are complete for P5 code's reads; the other topics' readers of the three switches are cited nowhere (C-M1); `git blame` gives no line dates (snapshot boundary, Section G point 7) | none (pointer C-M1) |
| Environment variables (by name only) | git grep `environ\|getenv` in CG, CGM, FEE: 0 hits; main.py L3014-3140 (construction) read | none read by P5 code; agrees with the draft | none |
| Strategy files | git grep `intent:.*DELIVERY` in config/strategies/*.yaml: three files, L10 each; order_protocol lines read | agrees with AU5-IS-018 (three LONG DELIVERY strategies, LIMIT_TRIPLE) | none |
| Documents and legacy technical records | git grep -c -i `gtt` over docs/** and *.md (about 40 files with hits, the largest docs/MASTER_PENDING_01-Aug-2026.md 57, docs/SYSTEM_MAP.md 53, docs/audit/integrity_audit_2026.md 48, docs/audit/paper_overnight_carry_26jul2026.md 44, docs/design/f6_delivery_exit_predicate_design_06aug2026.md 42); opened the files whose subject meets an AU5 record: wave7 triage, F6 design, MASTER_PENDING §R.2, the Q4 hard-kill decision, the integrity audit (Phase 4), the paper-carry note, the rulings verification, the closure contract; the five technical records in doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/ searched for `gtt`, `cnc`, `delivery`, `cnc_gtt` (Section G point 12) | missed by the draft: AU5C-IS-004, -005 (wave7 triage), -009 (F6 design), -010 (Ruling 2 as recorded in the legacy file), -011 (Q4 decision as recorded), -012 (integrity audit IA-P4-05b), -006 to -008 (technical records). Corroborating only, not added: docs/audit/paper_overnight_carry_26jul2026.md L90-102 (the paper all-empty GTT_EXIT, "this is LATENT", paper only; AU5C-IS-001 covers it); docs/audit/rulings_1_2_verification_07aug2026.md L148, L156-168 (F6 facts of an earlier version). Operator cards, runbooks, hand-offs and contingency notes with GTT hits (for example docs/audit/EVENING_OPERATOR_CARD_05-Aug-2026.md, docs/T2_RUNBOOK_29-JUL.txt) were not opened beyond the hit count: operational accounts, HISTORICAL; none is cited by a record | AU5C-IS-004 to AU5C-IS-012 |
| Comments and docstrings | CG and CGM in full; ZA L686-1000; SS L2310-2470; broker/cost_calculator.py L303-353; ORC L424-452, L636-710, L824-870; OP L3328-3360, L3500-3531 | missed: the paper blind-spot docstring (AU5C-IS-001), the cost wrapper's fail-open text naming the monitor (AU5C-IS-002), the paper GTT record's status list (AU5C-IS-003) | AU5C-IS-001 to AU5C-IS-003 |
| Function and variable names | as the draft (1.3) | agrees; nothing added | none |
| Log and alert texts | every `_alert`, `_log.error`, `_log.warning`, `_log.critical` in CG and CGM | the adoption prepass's deferral is an ERROR log with no alert (CGM L176-177), against Y4's "+ alerts" (CGM L24-25): proposed GT-51 | none (record proposed) |
| Tests (stated expectations only; never run) | names of the 12 GTT-related unit test files (test_cnc_gtt_monitor, _slice25_p1, _slice25_p2, _adoption_fix183, _step4_wiring, test_f6_leg_held_qty_predicate, test_paper_carry_blind_spot, test_paper_gtt_triggers, test_e4_w10_pnl_contract, test_closure_source_contract, test_w8_closure_source_writer, test_backfill_closure_source_w8); bodies read: test_cnc_gtt_adoption_fix183.py L223-232, test_paper_carry_blind_spot.py L127-142, test_e4_w10_pnl_contract.py L552-567 | two stated expectations the draft did not use (AU5C-IS-013, -014); the adoption test asserts only the deferral label | AU5C-IS-013, AU5C-IS-014 |
| Earlier approved records | AFR rows and the A02, A03, A04, A09 AUDIT lines of every inherited item (Section B); A10 AUDIT and RTR grep `gtt` (pointer rows at A10 AUDIT L491, L496, L509, L1983, L1988, L2001; RTR L112) | no intent beyond the inherited items; A10 AUDIT L491 and L1983 repeat EV-P5's "FEE L150-L175" (Section I item 2) | none |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | DR grep `gtt`: only D-52 at L730 (scope); OIR grep `gtt`: A03-03 (L686, L766-779, Rama's OPEN answer) and the T2 entry (L1628-1635, A19's) | as the draft: no project record states Rama's intent for the GTT route's behaviour. Legacy texts that quote Rama are documents (HISTORICAL), not project decisions: AU5C-IS-010, AU5C-IS-011 | none in this family |

### D.2 Added sources (AU5C-IS-nnn; all HISTORICAL)
| ID | Source (file:lines at 970aabf) | Quoted words | Records affected |
|---|---|---|---|
| AU5C-IS-001 | CGM L366-374, L383-391 (`_announce_paper_carry_blind_spot` docstring) | "on the morning after a paper CNC carry ``_gather()`` returns empty/empty/empty against a live ACTIVE row, ``_handle_row`` falls past rungs 1-3 to rung 4's "GTT gone + flat -> the GTT did its job" branch, and ``_finalize_gtt_exit`` books a P&L at today's LTP ..., releases the delivery reservation, publishes PositionClosed and marks the row CLEANED." ... "In live the premise is false anyway — the broker's holdings and GTTs are real and survive the restart" ... "⛔ It does NOT change what the reconcile then does." | GT-09 (the all-empty outcome stated knowingly; KNOWN DEFECT (d) note); E-125. The live premise is a HISTORICAL claim |
| AU5C-IS-002 | broker/cost_calculator.py L313-327 (`round_trip_costs_or_zero` docstring; A04's file) | "The backstop close paths (order_reconciler CHECK1/CHECK4, cnc_gtt_monitor) hardcoded ``costs=0.0`` ..." (L315-316); "FAIL-OPEN BY DESIGN: a cost-calculation failure must NEVER block a capital release. On the backstop paths a raised exception would leave the closed position's margin locked in ``used`` for the rest of the session (starving sizing) — strictly worse than booking a slightly-wrong cost." (L320-323) | GT-16 (a locked margin stated as the worse outcome), GT-31, GT-42 |
| AU5C-IS-003 | ZA L808-813 (`_paper_gtt_record`) | "Build a paper GTT entry mirroring Kite's get_gtts() dict shape so the Phase-2 reconcile parses live + paper identically."; status comment "active\|triggered\|cancelled\|expired\|rejected\|deleted" | GT-11 (the statuses the code itself names; the ladder tests two) |
| AU5C-IS-004 | docs/audit/wave7_triage_21jul2026.md L1, L55, L59, L60 | "Wave-7 audit backlog — full triage (21-Jul-2026)"; "NOT A DEFECT — latent / mitigated / clamped"; "**M-O3** exit-retry no time escalation \| **Addressed** — `_EXIT_RETRY_TTL_SEC=180` + `_fire_hard_kill_for_unprotected_position` + explicit reconciler/G5b ownership"; "**M-O6** _recreate flips ACTIVE before place \| **Fail-loud now** — on failure sets `needs_review` + CRITICAL alert (no longer silent permanent-retire); residual flip-before-place window is alerted" | GT-18 (later than AU5-IS-058; KNOWN DEFECT (d) fails); GT-32 (the TTL premise rests on reconciler/G5b ownership, which for a DELIVERY trade is A12's; the drop itself logs only, OP L3510-3520) |
| AU5C-IS-005 | docs/audit/wave7_triage_21jul2026.md L78, L82 | "NEEDS INVESTIGATION"; "**M-O7** _finalize_gtt_exit skips release on missing entry \| reworked (E4/M-C7); the `if entry_price>0 and qty>0` guard remains — confirm whether the skip now ALERTS" | GT-16 (the guard and the unconditional alert) |
| AU5C-IS-006 | 00_EXISTING_LEGACY_TECHNICAL_RECORDS/01_SYSTEM_OVERVIEW.md L12, L128 | "**delivery** (CNC, carried overnight with a broker-side OCO GTT)"; "delivery is excluded by design and carries on a broker-side GTT (chapter 12)" | GT-36, GT-37 (the route as described); evidence basis 18-Sep-2026, not 970aabf |
| AU5C-IS-007 | 00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md L1758-1795 | "whether delivery_enabled is read at all — the value is stored at line 76 and never referenced again in this file" | GT-33 (agrees); GT-44 (its open question on `get_gtt_state_by_id` is answered by SS L2384-2392) |
| AU5C-IS-008 | 00_EXISTING_LEGACY_TECHNICAL_RECORDS/03_STARTUP_RUNTIME_AND_SCHEDULER.md L109, L278 | "order monitor, GTT placer (+ hydration from `gtt_state`), order placer, GTT monitor, reconciler, TGT retry"; "Delivery positions are carried, with their stop and target as a broker-side OCO GTT. **UNKNOWN:** how delivery is closed at end of day is not established by this chapter's sources." | GT-39, GT-36 (order of construction as at 970aabf, main.py L3027-3136; the record's main.py line numbers differ) |
| AU5C-IS-009 | docs/design/f6_delivery_exit_predicate_design_06aug2026.md L3, L9-10, L108-111, L185-190 | "06-Aug-2026 ... ⛔ DESIGN ONLY — NO CODE WRITTEN"; "Gate (2) — Rama's approval to BUILD — HAS NOT ARRIVED"; "RC-2 · A single release path, gated on a live quantity, with no memory. `held == 0` is the sole door to release. Any predicate error — of any cause, transient or permanent — strands capital **permanently**"; "**A · One release path is not enough.** Every reservation must have **exactly one matching release path**, and a predicate error must not be able to strand capital permanently."; "**B · Exit identity, not exit quantity.** A GTT whose exit has been processed must never be re-evaluated from live quantities." | GT-16 (supports the ISSUE: no completing path), GT-10 and GT-15 (re-protect from live `held` after a processed exit: Invariant B states the contrary), GT-19. Design intent, not built beyond the F6-leg clamp (CGM L466-482, dated 27-Aug-2026); its code quotation `abs(int(qty))` (L51) is stale at 970aabf. No result changes |
| AU5C-IS-010 | docs/MASTER_PENDING_01-Aug-2026.md L371-380 (§R.2) | "RAMA'S DECISION, VERBATIM ... "One symbol may have only ONE SIMULTANEOUS OPEN position across the entire account." ... "If any open position already exists for a symbol, every new entry for that symbol is rejected."" (taken 07-Aug-2026) | GT-23 (the premise of the by-symbol binding, CGM L286-287; draft section 12 item 8), GT-10 (the "latent" basis: a second system position in the symbol is excluded by design; shares outside the system remain). A legacy file's account of a legacy ruling, HISTORICAL; not a project Decision Register entry |
| AU5C-IS-011 | docs/audit/q4_hard_kill_delivery_decision_30jul2026.md L1-3, L25-31 | "Q4 — HARD_KILL vs DELIVERY. Rama's revised decision, registered and sized." ... "⛔ **NOTHING BUILT.** Register + size only."; ""HARD_KILL flattens ONLY MIS/intraday. Delivery (CNC) positions SURVIVE HARD_KILL — intentionally protected by their GTT and designed to be held across sessions. Force-closing delivery must be a SEPARATE explicit action (DELIVERY_HARD_KILL / FORCE_EXIT_ALL), not part of normal HARD_KILL. MIS must close same-day; CNC is held to SL, target or manual exit."" | GT-02 (the hard kill on the fill path: the text addresses HARD_KILL's flatten of GTT-protected positions, not a DELIVERY entry whose GTT could not be placed; it neither confirms nor contradicts GT-02's route; the kill switch is A13's, pointer) |
| AU5C-IS-012 | docs/audit/integrity_audit_2026.md L1302-1303 | "One blemish: `cnc_gtt_adoption: get_gtts failed: ReadTimeout` **1× (08-Jul), ERROR-swallowed, no alert** (IA-P4-05b)." | proposed GT-51; GT-47. A legacy finding; its runtime count is a HISTORICAL account |
| AU5C-IS-013 | tests/unit/test_paper_carry_blind_spot.py L127-142 (`test_it_does_NOT_change_what_the_reconcile_then_does`) | "⛔ Announce, do not diverge. Making paper behave differently from live here would be its own parity lie — the fix for the gap is a live pair, not a settlement model. So the fabricated GTT_EXIT still happens, loudly labelled." | GT-09 (with AU5C-IS-001) |
| AU5C-IS-014 | tests/unit/test_e4_w10_pnl_contract.py L552-567 (`test_cost_calc_failure_fails_open_and_does_not_block_the_release`) | "A cost-calculation failure must never block a capital release — that would strand the closed position's margin in `used` for the session, which is strictly worse than booking a wrong cost." | GT-31, GT-42, GT-16 |

### D.3 Corrections to cited sources
- AU5-IS-016 (PM L229-241): the quote is exact, but its ellipsis passes over L236 ("BUY  leg (exits a SHORT): limit =
  trigger * (1 + offset_pct), round UP"), and GT-35 uses the source for "every intent source found describes a
  long-only delivery route": mischaracterised in GT-35 (Section A GT-35; B A-141).
- AU5-IS-001 and AU5-IS-002: section 9 cites them correctly (CG L9-12; CG L71-72), but the GT-33 row cites "CG L8-12"
  and "CG L71-73", and sections 1.3, 2.1 (A-138, A-167) "CG L71-73": inconsistent line citations (L8 is blank, L73
  is code).
- AU5-IS-058 (docs/audit/full_system_audit_04july2026.md L60-64, 04-Jul-2026): the note "the recreate part is not
  [fixed] (GT-18)" should name the later AU5C-IS-004 (21-Jul-2026), which classifies the recreate-first behaviour as
  "Fail-loud now" under "NOT A DEFECT"; this changes GT-18's KNOWN DEFECT consideration (Section A GT-18).
- AU5-IS-027 (CGM L24-26; L435-436): quoted right; its scope is "a broker gather failure", which governs a None answer
  squarely and a genuine empty list only under a reading (Section A GT-09); it also governs the adoption prepass's
  own GTT read, which does not alert (proposed GT-51).
- All other cited sources re-read at the lines given (AU5-IS-017, -018, -022, -025 to -033, -041, -044, -047, -049,
  -052, -053, -054, -058, -066 opened in full; the rest at the records' lines in Section A): quoted right. Stale or
  contradictory sources the draft names (AU5-IS-001, -002, -003, -006, -007, -010, -011, -015, -019, -023, -030, -031,
  -040, -053) are rightly named; AU5C-IS-009 is stale in its code quotation and is design intent only.

## Section E — Inherited and added-side items check
STATUS: DONE (32 rows: 30 primary items and 2 added sides; CONFIRMED 30, CORRECTED 2 (B-016, B-023); written 15-Dec-2026 13:18 IST)

Method: the quoted original entries (ID, owner text, classification, status, treatment) were compared in Section B
(method paragraph) with the ledger copy and with each original AUDIT record and Audit Findings Register row in
/home/user/algocore_system at 5537631: every one is exact. This section checks, row by row, the draft's "A11's side"
column (draft 2.3) against the code at 970aabf, the records it names, the marking ("disposition in AU<k>" for the
added sides; "also:" parts recording their own sides) and that nothing in another topic's record is changed,
reclassified, answered or closed. No original record was changed by the draft: CONFIRMED for all 32 rows.

| Item (slice line) | Original quote (Section B) | A11-side facts and records (file:line at 970aabf) | Verdict |
|---|---|---|---|
| B-016 L1-016 A03 H-05 | exact | Kept UNKNOWN / NOT ESTABLISHED (right: no new admissible evidence; plan REV1 5.1). No uniqueness on trade_id (core/schema.sql L1220, L1240-1244); routes: failed boot hydration (CG L173-177) leaves the cache empty; two placements (CG L123-124 to L140-141 not under one lock); adoption against a placement (CGM L224-245); M2 detects afterwards (CGM L134-142). Change: "a cache miss ... after adoption" -> "after adoption of a GTT that this process's cache does not hold (a restart between placement and adoption, main.py L3039 before L3880; or a GTT not placed by this process's placer)": after an in-process persist failure the cache already holds the id (CG L140-141 before L145-149) (Section A GT-23, GT-27). Records GT-27; GT-06, GT-23, GT-24 | CORRECTED |
| B-022 L1-022 A03 Q-06 | exact | Separate commits CGM L552 (gate, SS L2423-2437), L581-596 (release and financials in one try), L597-603, L605; alert text always "Capital released." (CGM L610-612); no completing path (a re-entry meets the gate and only cleans, CGM L552-556). Closure axes: GT-17 (SS L1772-1792 never called on the route). Records GT-16, GT-17 | CONFIRMED |
| B-023 L1-023 A03 Q-07 | exact | Recreate commits the old status first (CGM L631) and places after (L633-636); latch on the retired row (L646); F6 re-placement with the row's (fired) triggers (L633-635). Change: "ISSUE (KNOWN DEFECT contested)" -> "ISSUE (KNOWN DEFECT considered, not given: (d) fails on AU5C-IS-004, docs/audit/wave7_triage_21jul2026.md L55, L60)" (Section A GT-18; Section G point 1). Record GT-18 | CORRECTED |
| B-024 L1-024 A03 Q-08 | exact | No clearing call anywhere (setter SS L2404-2412; writers CGM L646, L661 with 1 only); CGM L494 "or the state changes" not implemented (L495-496 return first) (Section G point 5). Record GT-20 | CONFIRMED |
| B-025 L1-025 A03 Q-09 (also AU3, AU6) | exact | Every gtt_state UPDATE `WHERE gtt_id = ?` only (SS L2364, L2399, L2409, L2418); legs update after the caller's ACTIVE lookup in the cache (CG L194-215) (GT-05); innings and smart-target parts left to AU3 and AU6 (their sides). Records GT-22, GT-05 | CONFIRMED |
| B-032 L1-032 A03 U-28 | exact | Kept UNKNOWN. Script (A19's, read only, never run): `_open_throwaway_store` (def L207; call L584), placer constructor L586-591 with `store=store` L590, `hydrate_from_store` L592, `place_for_fill` L377, L492; the placer opens no database itself (CG L58-85 takes `store` as an argument). Record GT-28 (line corrections in Section A) | CONFIRMED |
| B-034 L1-034 A04 OA-17 | exact | Placer: id unchecked (ZA L750 "None" for a dict without "trigger_id"; CG L134-149, L161-164). Monitor: `or []` (CGM L438-440) over ZA's `list(res or [])` (ZA L945): a None answer becomes data, against Y4 (CGM L24-26, L435-436), which governs a None answer squarely (Section A GT-09). Records GT-04, GT-09 | CONFIRMED |
| B-036 L1-036 A04 OA-24 | exact | CG L137 `place_gtt(tag=tag, ...)`; CGM L636 `tag="recreate"`; ZA place_gtt (L702-754) never uses `tag`; no A11 path reads a tag; a GTT accepted under a raise has no cache entry or row (CG L131-149 not reached), and is adopted by symbol if an open delivery trade remains (CGM L182-245) or logged and left standing by the sweep (CGM L339-346). Records GT-38; GT-04, GT-23, GT-43 | CONFIRMED |
| B-037 L1-037 A04 OA-25 | exact | Triggers snapped nearest (CG L115-116), limits from A09's helper (CG L117-118; SELL floor PM L248-249), fresh LTP and straddle-distance check (CG L119-121, L236-262); no positivity check of a limit or check against its trigger (GT-01). Records GT-46, GT-35, GT-01 | CONFIRMED |
| B-039 L1-039 A04 RD-08 | exact | Kept UNKNOWN; one reliance: `reversed(self._adapter.get_trades() or [])` first match (CGM L696-701). Records GT-29; GT-14 | CONFIRMED |
| B-041 L1-041 A04 RD-16 | exact | Kept UNKNOWN; holdings summed whatever product or sign (CGM L453-458); a negative total reaches "noop" untriggered (L541) or the F6 re-protect with that value when triggered (L504-507, L633-636). Records GT-30; GT-10 | CONFIRMED |
| B-042 L1-042 A04 RD-22 | exact | `held` = holdings rows summed + same-day CNC positions `max(0, qty)` (CGM L453-482); A04's MATCH kept; the A11 use of the account-level figure is GT-10. Record GT-10 | CONFIRMED |
| B-046 L1-046 A04 CS-12 | exact | Ladder reads id and status only (CGM L497-501); legs parsed only by adoption (CGM L256-282); two shapes raise outside any try (CGM L262, L265; sweep L738) (GT-25). Records GT-12, GT-25, GT-23 | CONFIRMED |
| B-050 L1-050 A04 PR-01 | exact | CG passes no product (CG L131-138), so ZA's default "CNC" (ZA L713, L768); CGM literal "CNC" for costs (L577) and `PRODUCT_TO_INTENT.get("CNC", "DELIVERY")` for the release (L584); agrees with SYS L157-160 at the committed values. Records GT-38, GT-42 | CONFIRMED |
| B-051 L1-051 A04 PR-13 | exact | A fifth rule (holdings as given plus CNC positions clamped at 0, account-level): CGM L453-482. Record GT-10 | CONFIRMED |
| B-052 L1-052 A04 CG-06 (also AU4) | exact | Literal "CNC" (CGM L577) right for the only trades this path closes (MATCH part, GT-42); the costed exit price unlabelled (CGM L564, L607-609; GT-14); exit-fill side AU4's. Records GT-42, GT-14 | CONFIRMED |
| B-055 L1-055 A04 CG-15 | exact | Kept UNKNOWN; exit price source neither stored nor logged (CGM L564, L591-593, L607-609); charges the estimate with product "CNC" (L572-580; wrapper broker/cost_calculator.py L303-353). Records GT-31; GT-14 | CONFIRMED |
| B-084 L1-084 A09 PD-05 (also AU2) | exact | The placer does not check A09's result (CG L117-121: a 0.0 SELL limit can be sent for a 0.05 trigger at the committed 0.03 offset, PM L248-249); A09's ValueError (PM L244-245) is not a BrokerError, so OP's classifier (OP L3345) routes it as non-LTP (GT-02); the emergency-exit side AU2's. Records GT-01, GT-02 | CONFIRMED |
| B-088 L1-088 A09 PD-29 | exact | `_safe_tick` keeps a positive tick, else `DEFAULT_TICK` 0.05 on a non-positive result or an exception (CG L229-234; PM L27). Record GT-36 | CONFIRMED |
| B-089 L1-089 A09 FL-09 (also AU4) | exact | Entry price and `qty_filled` from the trades row (CGM L558-564); release only when both positive (guard CGM L567; release L582-588); once per trade only by the close gate (CGM L552; SS L2433); exit-fill side AU4's. Records GT-15, GT-16, GT-41 | CONFIRMED |
| B-128 R-19 A02 K-42 | exact | The placer receives `delivery_enabled` (CG L64, L76) and never reads it (comment L112 only); GTT ops deliberately not gated (ZA L722-725, L773); MATCH with a recorded conflict on the "names the earlier" limb (Section G point 7). Record GT-33 | CONFIRMED |
| B-136 R-27 A03 H-47 | exact | CHECK admits six statuses (core/schema.sql L1229-1231); A11 writes ACTIVE (CG L210, L217; CGM L234), TRIGGERED and EXPIRED (CGM L631 via L533, L621, L687), CLEANED (CGM L555, L605); CANCELLED only in A19's script (L345); REJECTED by none. Records GT-44, GT-11 | CONFIRMED |
| B-140 R-31 A03 Q-33 | exact | Inserts CG L210-221, CGM L234-240 (SS L2314-2343); reads CG L174, CGM L128, L190, L224, L339, L683. Record GT-44 | CONFIRMED |
| B-141 R-32 A03 Q-34 | exact | Gate SS L2430-2434 (predicate L2433); dup branch CGM L552-556. Records GT-41 (commit order GT-16) | CONFIRMED |
| B-142 R-33 A03 Q-35 | exact | `record_gtt_close_financials` (SS L2439-2468, predicate L2464) called at CGM L591-593 inside the release's try, only when entry price and quantity are positive (guard CGM L567). Records GT-42, GT-16 | CONFIRMED |
| B-146 R-37 A04 RD-29 | exact | One caller, `_resolve_exit_price` (CGM L696); fields read L697-701; match-rule weaknesses A11's (GT-14). Records GT-45, GT-14 | CONFIRMED |
| B-150 R-41 A04 CG-23 (also AU4) | exact | CGM L572-580 with the shared calculator (main.py L3120); exit-fill side AU4's. Record GT-42 | CONFIRMED |
| B-158 R-49 A09 PD-19 (also AU1, AU2) | exact | Calls with rounded triggers and configured offsets (CG L115-118); unchecked result GT-01; `calc_tgt_price` at OP L2872-2879 and L3565-3572 cited only (D-49, D-52 D1). Records GT-46, GT-01 | CONFIRMED |
| B-159 R-50 A09 XC-10 | exact | No P5 code reads `force_intraday_only`, `trade_type` or `delivery_enabled` as a gate (git grep in CG, CGM: `delivery_enabled` at CG L64, L76, L112 only; the other two none); the other topics' readers are pointers (Section C item C-M1). Record GT-33 | CONFIRMED |
| B-164 M2 A04 CL-10 | D-42 (2) form | Pointer: main.py L3034 `tick_fn=broker_adapter._resolve_tick`, used through `_safe_tick` (CG L229-234); no extra fieldwork (right for the D-42 (2) form). Record GT-36 | CONFIRMED |
| L1-040 A04 RD-12 (added side; disposition in AU3) | exact (A04 AUDIT L2778; AFR L803) | Placer: a 0.0, missing or failing LTP raises (CG L240-248: truthy and `> 0` L243-244; WARNING on a quote exception L245-246; BrokerError L247-248); monitor: the quote taken only when truthy and positive, else the entry proxy (CGM L704-712; the draft's "L703-712" starts one line early at the trades loop's `pass`). Marked "disposition in AU3": right. Record GT-49 | CONFIRMED |
| R-10 A04 RD-05 (added side; disposition in AU4) | exact (A04 AUDIT L2670; AFR L796) | `or []` at CGM L438-440 on top of ZA's conversions (ZA L945, L993); through the ladder an empty holdings or GTT list can delete a live GTT and finalise an open trade, or recreate a second GTT (CGM L519-533) (GT-09, corrected in Section A). Marked "disposition in AU4": right. Record GT-09 | CONFIRMED |

## Section F — Writer's sections 5 to 12, item by item; recomputed totals
STATUS: DONE (draft sections 5 to 12 item by item, F.1 to F.8; totals recomputed in F.2; 15-Dec-2026 13:25 IST)

### F.1 Draft section 5 (handoffs; 18 rows)
| Row (topic or part) | Verdict | Note (file:line at 970aabf) |
|---|---|---|
| A01 | CONFIRMED | main.py L3027-3045 (placer, hydration L3039, FEE), L3109-3136 (monitor, passed to ORC); L3947 `live_feed.connect()`, L3960 `order_monitor.start()`, L3961 `order_reconciler.start()`; L3061 OrderPlacer with no `default_order_protocol` (L3061-3087). The other A01 readers of the delivery switches (main.py L2406, L3190-3211, L3458-3464; core/config_auditor.py L192-201, L271-296) are pointers no record cites (Section C item C-M1). |
| A02 | CONFIRMED | Keys and stale P1 texts as cited (CL L2031-2036; SYS L151-154) against ZA L722-725. |
| A03 | CONFIRMED | Every A03 ID and its AU5 record as Section E; the Q-07 KNOWN DEFECT wording follows GT-18's correction (Section A), which this row does not state. |
| A04 | CONFIRMED | IDs and records as Section E; ZA L739, L787 limiter waits (GT-50). The limiter abort before the adapter's try is a BrokerRateLimitError, a BrokerError (core/exceptions.py L243; broker/rate_limiter.py L191, L215), relevant to GT-02's classification (Section C item C-M4). |
| A06 or A10 (DUPLICATE_SYMBOL) | CONFIRMED | CGM L286-287 cited, not verified. A legacy file records the ruling behind it as Rama's (AU5C-IS-010, docs/MASTER_PENDING_01-Aug-2026.md L371-380; HISTORICAL, not a project decision). |
| A09 | CONFIRMED | PD-05, PD-19, PD-29, FL-09, XC-10 as Section E. |
| A10 | CONFIRMED | OM L284 `UPDATE trades SET exits_verified = ?` (OM L282-287); FH-37 cited only (OP L830). |
| A12 | CORRECTED | Cited lines confirmed (ORC L437, L687, L705; L335, L663, L682-684; L860-870, "spurious" L863; L428). Add two hand-offs: (1) A12's in-flight entry recovery flags `needs_tgt_retry` and relies on G5b for the SL (ORC L4453-4463), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach the TGT-only route (orders/tgt_retry_manager.py L313) (Section A GT-08; Section H scope note H-2); (2) the adoption prepass's result is discarded and its deferral is an ERROR log only (ORC L691-707, L833; CGM L173-177) (proposed GT-51). |
| A13 | CONFIRMED | Hard kill through the fill path's emergency exit (OP L2940, L2944; GT-02); soft kill CGM L720-728 (call L723). |
| A14 | CONFIRMED | CGM L742-750 (silent return with no notifier L744-745; send failure logged L749-750). The notifier main.py passes (main.py L3115, built L2628-2636) is itself a silent no-op when disabled (alerts/telegram_notifier.py L245, L375; A14's). Proposed GT-51 adds an A14 pointer (no alert on the prepass deferral). |
| A15 | CONFIRMED | reports/daily_trade_review.py L489-490, L550 read `exits_verified == 0`. |
| A19 | CONFIRMED | Script map and CANCELLED write L345 (Section A GT-28). |
| AU1 | CONFIRMED | FH-08 non-DELIVERY branches (FEE L179-211) and R-49. |
| AU2 | CONFIRMED | P2-M02, L1-084, R-49. |
| AU3 | CONFIRMED | L1-025, L1-040 (disposition in AU3). |
| AU4 | CONFIRMED | L1-052, L1-089, R-41, R-10 (disposition in AU4). |
| AU6 | CONFIRMED | L1-025. |
| AU7 | CORRECTED | Races and interleavings handed: GT-06, GT-32, GT-23. Incomplete against the draft's own section 7 item 3, which names the interleavings of GT-06, GT-22, GT-05 and GT-27: add GT-05 (a stale leg update against a recreate), GT-22 (status setters without a from-state predicate, runtime UNKNOWN) and GT-27 (L1-016, more than one ACTIVE row). |
| (rows not present) | — | No handoff is missing for A05, A07, A08, A16 to A18: no AU5 record cites their code, except the C-M1 pointers to A07's strategy and signal gates (signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149), which no record cites. |

Count F.1: the draft table has 18 rows (A01, A02, A03, A04, A06 or A10, A09, A10, A12, A13, A14, A15, A19, AU1, AU2, AU3,
AU4, AU6, AU7): CONFIRMED 16, CORRECTED 2 (A12, AU7); one further line notes the topics with no row.

### F.2 Draft section 6 (totals) and recomputed totals
Verdict on the draft's totals: CORRECTED (the KNOWN DEFECT counts change with GT-18; everything else confirmed).
- Records by result: ISSUE 26 (GT-01 to GT-25, GT-32), UNKNOWN / NOT ESTABLISHED 6 (GT-26 to GT-31), MATCH 18 (GT-33
  to GT-50), "MATCH with a recorded conflict" 1 (GT-33): CONFIRMED (no result changes in Section A). "With MATCH
  parts" 15: CONFIRMED against each record's Result line; the heading notes of GT-04, GT-09, GT-10 and GT-20 omit
  "with a MATCH part" that their Result lines state (form only; no count change). Runtime part UNKNOWN 2 (GT-06,
  GT-22): CONFIRMED.
- KNOWN DEFECT: given 0: CONFIRMED. Contested 2 -> 1 (GT-13 only). Considered and not given 19 -> 20 (adds GT-18).
  Not considered, "(a) fails": 5 (GT-08, GT-12, GT-17, GT-20, GT-24): CONFIRMED in outcome; for GT-17, GT-20 and GT-24
  the "unwired mechanism" reading ((a) holds, (b) fails) is also tenable (Section G point 1). UNKNOWN records not
  considered 6: CONFIRMED. Prior topics' KNOWN DEFECTs in the slice: none: CONFIRMED.
- Severity: "latent" in 16 records (GT-01, GT-03, GT-04, GT-05, GT-08, GT-09, GT-10, GT-11, GT-12, GT-13, GT-14,
  GT-15, GT-19, GT-23, GT-24, GT-32): CONFIRMED by count; GT-08's "latent" holds for the exit-retry reach only, and
  GT-23's latent basis narrows (Section A). "Not minor" with a basis in all 26 ISSUE records: CONFIRMED (each
  record's Severity line re-read). "Minor": never used: CONFIRMED.
- Slice lines dispositioned: A 30, B 30, C 0, D 0, E 32, F 2, G 15, H 2 = 111: CONFIRMED (Section B).
- Added sides 2 (L1-040 disposition in AU3, GT-49; R-10 disposition in AU4, GT-09): CONFIRMED.
- E-IDs 32 of 32; FH-08 DELIVERY branch (four parts), FH-34; FH-36 and FH-37 cited only: CONFIRMED.
- Records depending on OPEN FOR RAMA items: 9 (P7-S129 1; P7-S130 8; P7-S132 0): CONFIRMED as marks; only the
  exit-retry parts of GT-02, GT-08 and GT-32 depend on the open question itself (Section G point 2).

Recomputed totals with this check's verdicts (draft records unchanged in number):
| Measure | Draft | After this check |
|---|---|---|
| ISSUE / UNKNOWN / MATCH | 26 / 6 / 18 | 26 / 6 / 18 (proposed GT-51 would add 1 ISSUE with a MATCH part, giving 27 / 6 / 18 if accepted) |
| KNOWN DEFECT given / contested / considered not given / not considered (a) fails / not considered (UNKNOWN) | 0 / 2 / 19 / 5 / 6 | 0 / 1 / 20 / 5 / 6 (proposed GT-51: not considered, (a) fails, would make 6) |
| "latent" / "not minor" / "minor" | 16 / 26 / 0 | 16 / 26 / 0 (GT-08 latent for one reach only; proposed GT-51 would add 1 latent and 1 not minor) |
| Records depending on OPEN FOR RAMA | 9 | 9 marks (proposed GT-51 would add a P7-S130 audit-of-facts mark, 10) |
| Slice lines | 111 | 111 (CONFIRMED 102, CORRECTED 9) |


### F.3 Draft section 7 (could not establish; 11 items)
| Item | Verdict | Note |
|---|---|---|
| 1 production values and whether a DELIVERY trade reached the route | CONFIRMED | Committed values FACT about the files (SYS L142, L149, L155, L204-205, L469); production UNKNOWN / NOT ESTABLISHED (P5-S117 (a)). |
| 2 broker answers ((b) to (h)) | CONFIRMED | Each letter matches the H34 list (Section G point 9) and the records named; server semantics UNKNOWN / NOT ESTABLISHED. |
| 3 interleavings | CONFIRMED | GT-06, GT-22, GT-05, GT-27 (P5-S117 (i)); this list is the basis of the F.1 AU7 correction. |
| 4 a stop inside a finalisation or recreate | CONFIRMED | GT-16, GT-18 (P5-S117 (j)). |
| 5 exit-price source | CONFIRMED | Neither stored nor logged: the log at CGM L607-609 carries `exit_price`, `pnl`, `reason`, not the source; CGM L564. |
| 6 durations on the threads | CONFIRMED | GT-50 (P5-S117 (l)). |
| 7 the T2 script's runs and store | CONFIRMED | GT-28 (P5-S117 (m)); the script's own text says it uses a throwaway store (script L579-582; HISTORICAL). |
| 8 a manual clear of `needs_review` | CONFIRMED | No code path clears (Section G point 5). |
| 9 a DELIVERY trade in the exit-retry queue at a stop or dropped by its TTL | CONFIRMED | GT-32; P7-S130's first case (OPEN FOR RAMA; not answered here). |
| 10 alert delivery | CONFIRMED | CGM L744-745 return when no notifier is wired; the TelegramNotifier main.py passes (main.py L3115; built L2628-2636) is a silent no-op when `enabled` is false (alerts/telegram_notifier.py L245, L375; A14's). |
| 11 intent for the cache after other closes | CONFIRMED | GT-26. |
| (checker addition 12) | added | Whether the adoption prepass's GTT read failed, and how often (proposed GT-51); the legacy count "1× (08-Jul)" (AU5C-IS-012) is a HISTORICAL account. |
| (checker addition 13) | added | Whether a DELIVERY entry was ever recovered in flight by A12 and then reached the TGT-only route (GT-08's recovery reach, Section A); runtime, and A12's recovery code is a pointer. |

### F.4 Draft section 8 (draft questions for Rama, NOT asked; 7 questions and 2 pointers)
| Item | Verdict | Note |
|---|---|---|
| Q-1 (GT-01) | CONFIRMED | Ties to GT-01's Rama field; plain wording; not asked. |
| Q-2 (GT-02) | CONFIRMED | Ties to GT-02's Rama field. AU5C-IS-011 (the legacy Q4 text) addresses HARD_KILL and GTT-protected delivery positions, not a DELIVERY fill whose GTT could not be placed, so it does not answer Q-2. |
| Q-3 (GT-04) | CONFIRMED | Ties to GT-04's Rama field. |
| Q-4 (GT-10) | CONFIRMED | Ties to GT-10's Rama field. AU5C-IS-010 (the legacy record of a Rama ruling: one open position per symbol across the account) bears on the system's own entries only, not on shares bought outside the system, so Q-4 stands. |
| Q-5 (GT-13) | CONFIRMED | Ties to GT-13's Rama field and its contested condition (d). |
| Q-6 (GT-18) | CONFIRMED | Ties to GT-18's Rama field. The later legacy triage (AU5C-IS-004) is not a Rama decision, so Q-6 stands although GT-18's KNOWN DEFECT changes to "considered, not given". |
| Q-7 (GT-20) | CONFIRMED | Ties to GT-20's Rama field. |
| pointer P7-S129 (GT-03) | CONFIRMED | Not restated as a new question. |
| pointer P7-S130 (GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47) | CONFIRMED | Not restated; the list equals section 10's P7-S130 rows. |
Every other record's Rama field is "no" (or, GT-27, Rama's recorded OPEN answer on OIR A03-03; GT-28, the OIR T2 entry
A19's): no question is missing. Proposed GT-51: Rama "no" (the Y4 text states the intent).

### F.5 Draft section 9 (67 intent sources AU5-IS-001 to AU5-IS-067)
Method: every source was re-read at its file:lines at 970aabf on this resume (15-Dec-2026 IST): the code and
configuration sources line by line, the document and test sources by an exact-phrase search of each quoted fragment
within the cited lines. Every quoted fragment is present at the cited lines; differences are formatting only
(AU5-IS-054 omits the blockquote and bold markers of docs/closure_source_contract.md L16-17; AU5-IS-060 collapses the
spaces before the `#` of CL L346; AU5-IS-066 stops mid-quotation as the source runs on at L116-117). Dates and labels
(all HISTORICAL; AU5-IS-018's keys FACT about the files) are right.
| Sources | Verdict | Note |
|---|---|---|
| AU5-IS-001 to AU5-IS-015 | CONFIRMED | CG L9-12, L71-72, L109-112, L80-82, L132-133, L143-144, L194-197, L208-209, L251-252, L257, L262, L50-55; SYS L151-154; CL L2031-2036; ZA L722-725; PATHS.md L351, L352; main.py L3023-3026. The stale notes (IS-001, -002, -006, -007, -010, -011, -015) are borne out by the code (Section A GT-33, GT-04, GT-05). The inconsistent citations "CG L8-12" and "CG L71-73" are in GT-33 and draft 1.3 / 2.1, not here (Section D.3). |
| AU5-IS-016 | CORRECTED | PM L229-241 quoted exactly, but the ellipsis passes over L236 ("BUY  leg (exits a SHORT): limit = trigger * (1 + offset_pct), round UP"); the note should say that the helper is generic and that GT-35's "every intent source found describes a long-only delivery route" does not follow from this source (Section A GT-35; Section D.3). |
| AU5-IS-017 to AU5-IS-026 | CONFIRMED | docs/locked_decisions.yaml L2676-2681; the three strategy files L3, L9-12; FEE L146-150, L142-144; OP L2850-2856, L3330-3342, L2532-2537, L2551; CGM L8-21, L5-6. |
| AU5-IS-027 | CONFIRMED | CGM L24-26, L435-436 exact; its scope ("a broker gather failure") is treated in Section A GT-09 and governs also the adoption prepass's read (proposed GT-51). |
| AU5-IS-028 to AU5-IS-057 | CONFIRMED | CGM L160-172, L286-287, L316-321, L493-494, L521-522, L527, L545-549, L553-554, L616-617, L625-627, L653-655, L660, L676-677, L693-694; SS L2395-2396, L2405-2406, L2424-2428, L2329-2330, L2356-2357; core/schema.sql L1205-1213; ORC L860-864, L430-434, L438, L688, L692-701; main.py L3037-3038; docs/SYSTEM_MAP.md L1388, L1386; PATHS.md L354-358; config/expected_managers.yaml L321-324; docs/audit/effect_verification_contract_01aug2026.md L177; docs/closure_source_contract.md L3, L14-20, L30-37, L61; tests/unit/test_cnc_gtt_monitor.py L206-221, L291-305; tests/unit/test_cnc_gtt_slice25_p2.py L125-140; tests/unit/test_cnc_gtt_slice25_p1.py L197-207. |
| AU5-IS-058 | CORRECTED | docs/audit/full_system_audit_04july2026.md L60-64 quoted exactly; the note "the recreate part is not [fixed] (GT-18)" should name the later docs/audit/wave7_triage_21jul2026.md L55, L60 (AU5C-IS-004, 21-Jul-2026), which classifies the recreate-first behaviour as "Fail-loud now" under "NOT A DEFECT"; the H-6 recommendation (keep the row ACTIVE) was not taken at 970aabf (CGM L631, L646). |
| AU5-IS-059 to AU5-IS-067 | CONFIRMED | CGM L26-28; CL L346-350, L357-372; SYS L204-205; OP L2687-2689; FEE L68-69; OP L3532-3535; main.py L3103-3106; docs/audit/reconciliation_redesign_design_30jul2026.txt L112-116; SS L2371-2377 (IS-067's note on the newest-row query, L2373-2377, right). |
| "Also cited without a local ID" (CG L30-32, L92-94, L167-170; CGM L49, L116-118, L259-260, L305-307, L568-571, L589-590; main.py L3120; SS L1776-1777, L2380-2381, L2415; OP L444-449; script L579-582) | CONFIRMED | Re-read; each is the comment or docstring the records describe. |
Count F.5: 67 sources: CONFIRMED 65, CORRECTED 2 (AU5-IS-016, AU5-IS-058). Missed sources: Section D.2 (AU5C-IS-001
to AU5C-IS-014).

### F.6 Draft section 10 (records depending on P7-S129, P7-S130 or P7-S132; 10 rows)
| Row | Verdict | Note |
|---|---|---|
| P7-S129: GT-03 | CONFIRMED | The whole record audits P7-S129's facts (OP L2951, L3652; no test in OP L3128-3326). |
| P7-S130: GT-02 | CONFIRMED | Exit-retry half only; the fill-path half (OP L2909-2945) stands without it. |
| P7-S130: GT-04 | CONFIRMED | The insert-failure case met by the prepass (CGM L182-252) or the sweep (CGM L339-346); the leg-update route and the verdict write (OP L2546-2552) stand without it. |
| P7-S130: GT-06 | CONFIRMED | Part (4) only. |
| P7-S130: GT-08 | CONFIRMED | The exit-retry reach only; the A12 recovery reach added in Section A (ORC L4453-4463, L975-981) and the finding itself (FEE L146-150 against FEE L213-236) stand without it. The record's own Depends-on field reads as though the exit-retry reach were the only one: it should be narrowed in the same words. |
| P7-S130: GT-23 | CONFIRMED | Audit-of-facts mark (the adoption prepass, BRIEF_AU5 section 4); the result does not turn on the open question. |
| P7-S130: GT-32 | CONFIRMED | The exit-retry half; the hydration half (CG L166-187) stands without it. |
| P7-S130: GT-43 (MATCH) | CONFIRMED | The sweep's unknown-GTT branch (CGM L339-346), named in STUDY 19.1's P7-S130 facts. |
| P7-S130: GT-47 (MATCH) | CONFIRMED | The adoption prepass (CGM L159-253), named in the same facts. |
| P7-S132: none | CONFIRMED | No AU5 record depends on P7-S132 (Section G point 2). |
Totals 9 (P7-S129 1, P7-S130 8, P7-S132 0): CONFIRMED. Proposed GT-51 would add one P7-S130 audit-of-facts mark (the
adoption prepass), giving 10 if accepted. Nothing answers, relabels, narrows or assigns an owner to the open items.

### F.7 Draft section 11 (records observations; 7 items)
| Item | Verdict | Note |
|---|---|---|
| 1 EV-P5 header "FEE L150-175" | CONFIRMED | Comment FEE L146-150, test L151, `ExitLegsResult` closes L177. The A10 AUDIT repeats the same range (Section I item 2). |
| 2 STUDY L448 `orders/cnc_gtt_placer.py` | CONFIRMED | The file is orders/cnc_gtt.py (CG L2); the telemetry handle "cnc_gtt_placer" is at CG L73. |
| 3 CGM L472 ":489" | CONFIRMED | `held == 0` tests at CGM L505 and L519. |
| 4 P5 CHECK A's correction of AP-01 and AP-30 | CONFIRMED | CG L9-12 is the scope text (Section A GT-33). |
| 5 P7-S129's KNOWN DEFECT statement | CONFIRMED | Agrees with GT-03 ((a) and (c) fail). |
| 6 legacy texts with older line references | CONFIRMED | config/expected_managers.yaml L321 and docs/audit/effect_verification_contract_01aug2026.md L177 cite "orders/cnc_gtt.py:94" (`place_for_fill` starts at CG L98); AU5-IS-058, AU5-IS-066 as stated. Further such texts found by this checker: Section I item 3. |
| 7 no further EV-P5 statement wrong | CONFIRMED | No further statement relied on is wrong at the baseline (Section G point 13). |

### F.8 Draft section 12 (scope notes and open points; 14 items)
| Item | Verdict | Note |
|---|---|---|
| 1 writer's recorded deviation | NOT CHECKED (outside access) | The writer's logs (AU5/START_LOG.md, AU5/PROGRESS_LOG.md) are outside this checker's access. The "three-record limit" the item names is not in BRIEF_AUDIT_COMMON section 8, which asks for a save after every record block; it must come from the writer's prompt, which the checker does not receive. Taken as the writer's statement. |
| 2 why records depend on the open items | CONFIRMED | With the parts narrowed as F.6 and Section G point 2 state. |
| 3 A12 scope: G5b and CHECK9 for a DELIVERY trade without an ACTIVE row | CONFIRMED | ORC L860-870 (exclusion from ACTIVE rows), L863 ("spurious SL"), L975-981 (working set). Add the in-flight recovery reach (ORC L4453-4463; orders/tgt_retry_manager.py L313) to this pointer (Section H scope note H-2). |
| 4 "Mirrors the reconciler's CHECK1 resolution" not compared | CONFIRMED | CGM L694; A12's side. |
| 5 ops dashboard reader | CONFIRMED | ops_dashboard/backend/readers/db_reader.py L966-979 selects the column at L972 for display only (Section G point 5). |
| 6 the exit-retry TTL premise | CONFIRMED | OP L444-449; the drop logs a WARNING and returns (OP L3510-3520), no hard kill on that branch. AU5C-IS-004 (docs/audit/wave7_triage_21jul2026.md L59) states the legacy premise ("explicit reconciler/G5b ownership"), which for a DELIVERY trade holds only without an ACTIVE gtt_state row (ORC L975-981); A10's and A12's to examine. |
| 7 closure contract applicability | CONFIRMED | Section G point 6. |
| 8 DUPLICATE_SYMBOL not verified | CONFIRMED | CGM L286-287. A legacy file records the ruling behind it as Rama's (AU5C-IS-010; HISTORICAL; not a project decision). |
| 9 P7-S132 SQ2 and the GTT leg | CONFIRMED | main.py L1629 (`_shutdown_event.set()`), L1773-1776 (order monitor stop) are P7-S132's lines; the limiter abort at ZA L739 raises BrokerRateLimitError, a BrokerError (core/exceptions.py L243), which OP's classifier routes as non-LTP (no code 16418, no keyword; broker/rate_limiter.py L191-198, L215-217), so GT-02's fill-path route follows; GT-02 does not depend on P7-S132 (Section C item C-M4). |
| 10 `round_trip_costs_or_zero` not re-audited | CONFIRMED | broker/cost_calculator.py L303-353 (A04's). |
| 11 P5-S121 carried unchanged | CONFIRMED | No new evidence or clear contradiction; the A12 recovery reach (GT-08) is an INTERPRETATION about A12's code kept as a pointer, not new evidence that reopens P5-S121 (Section B.5). |
| 12 OP default protocol relied on | CONFIRMED | OP L572, L617, L961; main.py L3061-3087. |
| 13 no legacy test run | CONFIRMED | This checker ran none either. |
| 14 tool and clone checks | CONFIRMED | Draft 1.1 (b) holds the end checks (draft L30 onward); the tool pins and resume time are the writer's statements (logs outside access). |

Count Section F: F.1 18 rows (CONFIRMED 16, CORRECTED 2); F.2 totals CORRECTED (KNOWN DEFECT counts); F.3 11 items
CONFIRMED (2 checker additions); F.4 9 items CONFIRMED; F.5 67 sources (CONFIRMED 65, CORRECTED 2); F.6 10 rows
CONFIRMED; F.7 7 items CONFIRMED; F.8 14 items (CONFIRMED 13, NOT CHECKED 1: item 1, outside access).

## Section G — Open points of the checker brief
STATUS: DONE (13 points; verdicts below)

1. KNOWN DEFECT (A01 AUDIT section 1.6 rule, as BRIEF_AUDIT_COMMON section 5 restates it). Verdict: "none given" is
   CONFIRMED: no record meets all four conditions. GT-13 "contested" on (d) is CONFIRMED: (a) the finalisation with
   a fixed reason (CGM L526, L552), (b) the fixed label "GTT_EXIT" and the fixed alert text (CGM L610-612) are wrong
   for certain when the case occurs, (c) CGM L521-522 names the external close as a handled case; (d) has two tenable
   readings: CGM L20 and L521-522 route the external close through `_finalize_gtt_exit`, whose only reason is
   "GTT_EXIT", against SS L2424-2428 ("Distinct from CLOSED_MANUAL: a GTT exit is SYSTEM-OWNED, not an external/human
   close") and the closure contract's first principle (docs/closure_source_contract.md L16-20), whose binding on the
   monitor is not stated (point 6). GT-18 "contested" is CORRECTED to "considered, not given": (d) fails, because a
   later legacy source, docs/audit/wave7_triage_21jul2026.md L55 and L60 (AU5C-IS-004, 21-Jul-2026), accepts the
   failure outcome ("Fail-loud now — on failure sets `needs_review` + CRITICAL alert ... residual flip-before-place
   window is alerted") under "NOT A DEFECT"; the outcome therefore does not contradict every intent source (Section A
   GT-18). The 19 "considered and not given" are CONFIRMED in outcome; GT-06, GT-22 and GT-25 named only (b) and are
   CORRECTED in Section A to state all four conditions; GT-09's "(d) not reached" should note AU5C-IS-001 (Section A
   GT-09); GT-23's (b) is narrowed (Section A GT-23). With GT-18, the count becomes 20 considered and not given, 1
   contested. "Not considered: (a) fails" for GT-08 and GT-12 is CONFIRMED (no DELIVERY test on the TGT-only route,
   FEE L213-236; no comparison of legs or trade status, CGM L488-516). For GT-17, GT-20 and GT-24 a second reading is
   tenable: a mechanism exists but is unwired for the case (GT-17: `set_trade_closure_axes`, SS L1772-1792, never
   called on the GTT route; GT-20: the setter's clear value, SS L2404-2412, never passed; GT-24: the Y2 latch,
   applied on the ladder, CGM L495-496, L646, L661, but not on the M2 path, CGM L134-142), so (a) holds and (b) fails
   ("(b) fails for unwired mechanisms"). Both readings give "not given"; no outcome changes. No record outside the
   considered set shows a mechanism that should have been considered and was not: the MATCH rows show no defect, and
   GT-26 to GT-31 demonstrate none (BRIEF_AUDIT_COMMON section 5).

2. OPEN FOR RAMA. Wording used: STUDY section 19.1 (A11_STUDY_2026-12-12.md L967-976): P7-S129 "Facts: OP tests
   `is_gtt` on the first placement and the exit retry (OP L2951, L3652) but not in `_place_co_tgt_exit` (OP L3128
   onward) ... OPEN FOR RAMA: whether the plan places a check of whether any documented option can set CO_PLUS_TGT for
   a DELIVERY strategy"; P7-S130 "Facts: the exit-retry queue is memory only (OP L650), so a DELIVERY trade queued at a
   stop is found by no A11 code ...; a GTT placed without its gtt_state row is met by CGM's adoption prepass (CGM
   L159-253) and logged by the orphan sweep (CGM L339-346); A12's `_check_cnc_overnight_positions` reads broker
   positions only (ORC L755-756). OPEN FOR RAMA: whether A12 examines the first case at the handoff or P7's record is
   enough"; P7-S132 (three SQs: A12-placed exits closed through CHECK1, the shutdown rate-limit abort, the exit-fill
   handler's lost redelivery). BRIEF_AU5 section 4 assigns AU5 "the facts of the `is_gtt` tests" (P7-S129) and, for
   P7-S130, "CGM's adoption prepass and orphan sweep, and the memory-only exit-retry queue as it affects a DELIVERY
   trade"; P7-S132 is not audited in AU5. Result per record:
   - GT-03 (P7-S129): supported; the whole record audits P7-S129's facts (OP L2951, L3652; no test in OP L3128-3326).
   - GT-02 (P7-S130, exit-retry half): supported as marked; the fill-path half (OP L2909-2945) stands without it.
   - GT-04 (P7-S130): supported for the insert-failure route met by adoption only (CGM L182-252, L339-346); the
     leg-update route (CGM L515-516, L659-661) and the `exits_verified` write (OP L2546-2552) stand without it. The
     record's field names the case, so no change beyond this reading.
   - GT-06 (P7-S130, part (4) only): supported; parts (1) to (3) stand without it.
   - GT-08 (P7-S130): supported for the exit-retry reach only; the finding (FEE L146-150 against FEE L213-236) and the
     A12 recovery reach (Section A GT-08) stand without it.
   - GT-23, GT-43, GT-47 (P7-S130): supported as audit-of-facts marks: each audits the adoption prepass or the sweep's
     unknown-GTT branch, which P7-S130's facts name; none of their results (ISSUE; MATCH; MATCH) turns on the open
     question, which concerns only "the first case" (the exit-retry queue).
   - GT-32 (P7-S130): supported for the exit-retry half; the hydration half (CG L166-187) stands without it.
   Only the exit-retry parts of GT-02, GT-08 and GT-32 depend on the open question itself; the other P7-S130 marks
   follow BRIEF_AU5 section 4's share. No other AU5 record depends on P7-S129, P7-S130 or P7-S132: GT-13 and GT-17 (the
   monitor's own close) do not meet P7-S132 SQ1 (A12-placed exits closed through CHECK1; ORC L866-870 excludes ACTIVE-row
   trades); GT-02 does not rest on SQ2 (the limiter abort at ZA L739 is a BrokerError, core/exceptions.py L243, that
   takes GT-02's non-LTP route; draft section 12 item 9 notes it without depending on it); GT-25 concerns the GTT
   monitor's pass, not A04's exit-fill handler (SQ3). Nothing here answers an open question, assigns an owner or
   resolves a boundary.

3. GT-09. Static facts at CGM L434-445 CONFIRMED: the three reads are inside one try (L437-440), each with `or []`; only
   an exception defers (L441-445: ERROR log, WARNING "GTT reconcile deferred", return None); ZA L945 `list(res or [])`
   and ZA L993 `for row in (raw or [])` already turn a None answer into an empty list. Routes reached: (1) holdings
   empty, GTT listed active: rung 4 forensic log, delete, finalise (CGM L519-526); (2) both empty: rung 4 "GTT gone +
   flat" finalise (L527-528), the trade CLOSED, capital released, row CLEANED (L552-606), and the next pass's sweep
   deletes the still-live GTT as a leak (L336-357); (3) GTT list empty, holding intact: rung 5 recreate in hours
   (L531-533) or queue pre-open (L535-539), a second live GTT until the next sweep; a holdings-only empty answer gives
   route (1) or (2) for a carried position. Intent: the Y4 texts (CGM L24-26, L435-436; AU5-IS-027; ORC L430-434,
   AU5-IS-046) are stated intent for a gather failure and for "no data"; they govern a None answer squarely and a
   genuine empty list only under the reading that an empty answer while positions exist is "no data"; AU5C-IS-001
   (CGM L366-374, L383-391) states the all-empty outcome knowingly for paper and leaves it unchanged. The broker's
   own answer semantics are rightly UNKNOWN / NOT ESTABLISHED (P5-S117 (b); draft 2.2 (b); GT-09's labels). Verdict:
   ISSUE (latent) with a MATCH part stands, CORRECTED as Section A GT-09 states.

4. GT-04. Each route CONFIRMED: (a) the id: ZA L750 gives "None" for a dict without "trigger_id"; CG L134-141 cache it
   and CG L161-164 return it unchecked; (b) persist failure: core/schema.sql L1220 `gtt_id INTEGER PRIMARY KEY`
   refuses a non-integer value; CG L222-227 log only; the trade then has no ACTIVE row, so ORC's exclusion (ORC
   L866-870) does not cover it until the prepass (ORC L833, before L866) adopts the GTT by symbol (CGM L182-252), or
   the sweep logs a row-less GTT (CGM L339-346); (c) leg-update failure after a modify: the row keeps its old
   quantity; the next pass meets `held != row_qty` (CGM L515-516), `_qty_mismatch` deletes the GTT and latches (CGM
   L659-661), against "the reconcile adopts/heals it" (CG L196-197); (d) the verdict: OP L2546-2552 call OM
   `record_exits_verification(trade_id, 1, ...)` (OM L282-287) whatever the persist outcome. The record keeps the
   adoption (insert) case apart from the quantity (leg-update) case; the stale-row case (a modify that updates a
   non-ACTIVE row) is GT-05, not GT-04. Verdict: CONFIRMED (Section A GT-04).

5. GT-20. Every write of `needs_review` at 970aabf (git grep `needs_review` over all tracked files with the D-07
   exclusions; tests excluded for writers): the INSERT default 0 (SS L2338; core/schema.sql L1232 default 0) and
   `set_gtt_state_needs_review(..., 1, ...)` at CGM L646 and L661 only; the setter (SS L2404-2412) has no caller that
   passes 0; no SQL file, script or document in the clone holds a clearing statement; `_handle_row` returns at
   L495-496 before any comparison, so no route clears the latch, and "or the state changes" (CGM L494) is not
   implemented. ops_dashboard/backend/readers/db_reader.py L966-979 only selects the column (L972) for display: a
   reader, rightly left as a pointer (draft section 12 item 5). Verdict: CONFIRMED.

6. GT-13 and GT-17 and the closure contract. What the sources state: docs/closure_source_contract.md L3 "Created:
   2026-07-26"; L29-37 name `GTT` as an `exit_mechanism` and say that in Slice 2.5 "every CNC exit runs through a
   GTT"; L43-49 list the writers of `closure_source` (`order_placer` exit path, `eod_squareoff`, `kill_switch`,
   `order_reconciler` CHECK1) and name no GTT-monitor writer; L61 lists `GTT` (broker-managed OCO, delivery); L116-118
   say the vocabulary depends on FIX-183's adoption prepass for a carried CNC. No source states that the contract binds
   the GTT monitor, and none excludes it. GT-13: the ISSUE stands on SS L2424-2428 alone for the label; the KNOWN
   DEFECT "contested" follows (point 1). GT-17: the ISSUE stands on the consistency basis (the other close paths
   write the axes: OM L518-519, L625-671; ORC L1340; a NULL axis means "we do not know", SS L1780-1781) even if the
   contract does not bind the monitor; "(a) fails" (or the unwired reading, point 1) gives "not given". Labels: the
   contract is HISTORICAL; its applicability is an open point for Claude (draft section 12 item 7), not decided here.
   Verdict: both records CONFIRMED.

7. GT-33. Dates and words: the P1 texts (SYS L151-154 "SLICE2.5-P1: master CNC/delivery capability lock ... A REAL CNC
   order or its OCO-GTT is placed ONLY when ..."; CL L2031-2036) and the P2 texts (ZA L722-725 "SLICE2.5-P2 (R2 guard
   split): GTT ops are NOT gated on delivery_enabled ... the entry lock lives on place_order"; PATHS.md L351 "**P2
   guard split:** gates ONLY the CNC **entry**"; docs/SYSTEM_MAP.md L1388 "STEP 1.5 (R2 guard split)") carry no
   separate calendar dates (CG L2 and CGM L2 both say 25-Jun-2026); `git blame` at 970aabf attributes every line of
   ZA L722-725, SYS L151-155 and CL L2031-2037 to the snapshot boundary commit (^970aabf), so the clone holds no
   line-level history. The "later-dated" limb of BRIEF_AUDIT_COMMON section 5 is therefore not shown; the "names the
   earlier" limb holds: the P2 texts name the `delivery_enabled` lock and state what they split from it. Verdict:
   "MATCH with a recorded conflict" supported on that limb (Section A GT-33, with two line corrections).

8. Severity. "minor" is not used: CONFIRMED. "Not minor" in all 26 ISSUE records: each basis names a protective order,
   exit, close, stored status or capital figure, or operator awareness, detection, recovery or the audit trail
   (draft severity lines of GT-01 to GT-25 and GT-32): CONFIRMED. "Latent" in 16 records: each basis needs an input or
   a server answer other than the established ones: GT-01 (a trigger of 0.05 or one not positive; PM L244-249), GT-03
   (a CO_PLUS_TGT entry for a DELIVERY trade: a wiring other than main.py L3061-3087 gives), GT-09, GT-11, GT-14,
   GT-15, GT-19 (broker answers or events), GT-10, GT-12, GT-13 (holdings or GTTs touched outside the system), GT-24
   (45 or more active GTTs, CGM L324-334; or a second ACTIVE row, GT-27): CONFIRMED. With a qualification: GT-04, GT-23
   and GT-32 count a store write or read failure as an input other than the established one (a tenable reading; the
   server-answer routes, ZA L750, and for GT-32 the LTP-classified answer that alone puts a DELIVERY trade in the exit
   retry, OP L2911-2919, support "latent" without it); GT-05's interleaving with a recreate needs a recreate, which
   needs a broker state not established (a missing GTT with the holding intact, or a fired GTT with a holding left,
   CGM L504-507, L531-533), so "latent" holds and the interleaving's own occurrence stays UNKNOWN / NOT ESTABLISHED;
   GT-08: "latent" holds for the exit-retry reach only (Section A GT-08 correction; the A12 recovery reach is a runtime
   event the committed wiring does not exclude). No other severity correction.

9. UNKNOWN items. GT-26 (UNKNOWN: intent for cleaning the cache on other closes not established, no defect shown;
   CG L91-96; `.forget(` only at CGM L606, L632), GT-27 (L1-016), GT-28 (L1-032; line corrections), GT-29 (L1-039),
   GT-30 (L1-041), GT-31 (L1-055): each result is the one the slice and the evidence support (Section A). The runtime
   parts of GT-06 and GT-22 stay UNKNOWN / NOT ESTABLISHED (timing); their static ISSUEs stand (Section A, with the
   KNOWN DEFECT wording completed). H34 list (draft 2.2), item by item, static side re-proved: (a) SYS L142, L149,
   L155, L204-205 and the three DELIVERY strategy files (FACT about the files); (b) ZA L945, L993; CGM L438-440; (c) CG
   L115-138; ZA L750; (d) OP L3344-3357; (e) ZA L739, L741-748; CG L131-138; (f) CGM L696, L267-269; (g) CGM
   L453-458, L459-482; (h) CGM L498-501; (i) GT-06, GT-22, GT-27; (j) CGM L552, L582-593, L605, L631-636; (k) CGM
   L564, L607-609 (the log carries the price, not its source); (l) GT-50; (m) script L583-592 (import L583, store
   L584, constructor L586-591, hydrate L592). Each kept UNKNOWN / NOT ESTABLISHED: CONFIRMED.

10. Inherited items and added sides. All 30 primary items (20 L1, 9 M1, M2 A04 CL-10) quoted exactly against the
    ledger and the originals (Section B method; Section E rows): ID, owner text, classification, status and treatment
    unchanged; the M2 item in the D-42 (2) pointer form; L1-040 marked "disposition in AU3" (GT-49) and R-10
    "disposition in AU4" (GT-09). A11-side facts CONFIRMED, except B-016 (the "after adoption" cache miss narrowed) and
    B-023 (the KNOWN DEFECT wording follows GT-18's correction).

11. FH and E-IDs. FH-08's DELIVERY branch in four parts (GT-37, GT-35, GT-02, GT-04, GT-08, GT-03) and FH-34 (GT-07)
    CONFIRMED; FH-36 (GT-46) and FH-37 (GT-03) "cited only (D-49, D-52 D1)": CONFIRMED; the 32 functions E-109 to E-140
    (CG 9, CGM 23) each have a correct outcome (Section B.3; E-121's range starts one line early at the decorator).

12. Intent sources in the five existing legacy technical records (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/
    00_EXISTING_LEGACY_TECHNICAL_RECORDS/, read only). Searched: `gtt`, `cnc`, `delivery`, `cnc_gtt` (case-insensitive)
    in all five files (01_SYSTEM_OVERVIEW.md 4/1/4/0 hits; 02_REPOSITORY_AND_FILE_MAP.md 67/43/64/28;
    03A_CRON_REGISTRY_TABLE.md 0; 03_STARTUP_RUNTIME_AND_SCHEDULER.md 2/2/3/0; LEGACY_SYSTEM_MANUAL_INDEX.md 0/0/1/0);
    hits read. Found: descriptions, not statements of intent beyond the code's own docstrings: 01 L12 (two books;
    delivery carried overnight with a broker-side OCO GTT) and L128 (the square-off excludes delivery, which "carries
    on a broker-side GTT"); 02 L1758-1795 (role, inputs, outputs, side effects and "Unknowns" of CG and CGM, drawn from
    their docstrings; it notes `delivery_enabled` "is stored at line 76 and never referenced again", agreeing with
    GT-33, and asks whether `get_gtt_state_by_id` tolerates the raw id, which SS L2384-2392 answers, GT-44); 03 L109
    (start-up order: order monitor, GTT placer with hydration, order placer, GTT monitor, reconciler) and L278
    (delivery excluded from the EOD square-off; its end-of-day close "not established"). The records' evidence basis
    is a different commit dated 18-Sep-2026, not 970aabf (01 L3; 02 L3; 03 L3-5), and their main.py line numbers differ
    from 970aabf's (03 L109 against main.py L3027-3039 here): HISTORICAL descriptions, usable as leads only. The draft
    did not use the folder; nothing in it changes a record (sources AU5C-IS-006 to AU5C-IS-008, Section D).

13. Records observations (draft section 11). Item 1 CONFIRMED: EV-P5 L6 gives "FH-08 the DELIVERY branch FEE L150-175";
    at 970aabf the comment is FEE L146-150, the test L151 and the `ExitLegsResult` closes at L177. Item 2 CONFIRMED:
    STUDY L448 names `orders/cnc_gtt_placer.py`; the file is orders/cnc_gtt.py (CG L2; the telemetry handle
    "cnc_gtt_placer", CG L73). Item 3 CONFIRMED: CGM L472 cites ":489" for `held == 0`, which is at CGM L505 and L519
    at 970aabf. Items 4 to 7 CONFIRMED (item 6's line references re-read). Further observations of this checker: Section
    I (no further STUDY statement relied on is wrong at the baseline).

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: DONE (15-Dec-2026 13:27 IST)

### H.1 Summary counts
| Measure | Count |
|---|---|
| Records checked (GT-01 to GT-50) | 50: CONFIRMED 37, CORRECTED 13 (GT-01, GT-06, GT-08, GT-09, GT-10, GT-18, GT-22, GT-23, GT-25, GT-28, GT-32, GT-33, GT-35), NOT SUPPORTED 0, OUT OF SCOPE 0 |
| Results that change | 0 (no RESULT CHANGES TO ...); every record keeps ISSUE, UNKNOWN / NOT ESTABLISHED or MATCH as the draft gives it |
| KNOWN DEFECT verdicts | "None given": CONFIRMED. GT-13 contested on (d): CONFIRMED. GT-18 contested: CORRECTED to considered, not given ((d) fails on AU5C-IS-004). Considered and not given: 19 CONFIRMED in outcome, now 20 with GT-18; the consideration completed to all four conditions in GT-06, GT-22, GT-25; GT-23's (b) narrowed; GT-09's (d) note added. Not considered, (a) fails: GT-08, GT-12 CONFIRMED; GT-17, GT-20, GT-24 CONFIRMED in outcome with a tenable "unwired mechanism" reading ((a) holds, (b) fails). No other record should have been considered. Recomputed: given 0, contested 1, considered not given 20, not considered (a) fails 5, UNKNOWN not considered 6 |
| Severity corrections | 2: GT-08 ("latent" holds for the exit-retry reach only; the A12 recovery reach has no latent basis shown), GT-23 (the latent basis narrows to a failed persist followed by a restart before adoption, or a foreign GTT). Qualifications without change: GT-04, GT-23, GT-32 count a store failure as an input other than the established one (tenable; a server-answer route supports "latent" anyway); GT-05. "Minor": never used (CONFIRMED). "Not minor" with a basis in all 26 ISSUE records (CONFIRMED) |
| Slice lines (inputs/allocation/AU5_ALLOCATION.txt, 111) | CONFIRMED 102, CORRECTED 9 (A-138, A-141, A-142, A-148, A-149, A-163, A-167, B-016, B-023); per kind A 30 (23 / 7), B 30 (28 / 2), E 32 (32 / 0), F 2 (2 / 0), G 15 (15 / 0), H 2 (2 / 0); C and D none |
| E-IDs and FH rows | E-109 to E-140: 32 of 32 correct outcomes; FH-08 DELIVERY branch (four parts) and FH-34 correct; FH-36 (GT-46) and FH-37 (GT-03) "cited only (D-49, D-52 D1)" correct |
| Inherited and added-side rows (Section E) | 32: CONFIRMED 30, CORRECTED 2 (B-016, B-023); quotes exact against the originals; added sides marked "disposition in AU3" (L1-040, GT-49) and "disposition in AU4" (R-10, GT-09) |
| Proposed new records | 1: proposed GT-51 (ISSUE with a MATCH part, latent; the adoption prepass's deferral has no alert and its result is discarded). Missed items completing existing records: 4 (C-M1 to C-M4) |
| Intent sources | Added 14 (AU5C-IS-001 to AU5C-IS-014, all HISTORICAL); corrections to the use of cited sources 4 (Section D.3: AU5-IS-016, AU5-IS-001/-002 citations elsewhere, AU5-IS-058, AU5-IS-027 scope); section 9 entries 67: CONFIRMED 65, CORRECTED 2 (AU5-IS-016, AU5-IS-058) |
| Writer's sections 5 to 12 (Section F) | Handoffs 18: CONFIRMED 16, CORRECTED 2 (A12, AU7); totals CORRECTED (KNOWN DEFECT counts); section 7: 11 CONFIRMED and 2 additions; section 8: 9 CONFIRMED; section 10: 10 CONFIRMED; section 11: 7 CONFIRMED; section 12: 13 CONFIRMED, 1 not checked (item 1, the writer's logs are outside access) |
| OPEN FOR RAMA marks | 9 supported (P7-S129: GT-03; P7-S130: GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47); only the exit-retry parts of GT-02, GT-08, GT-32 depend on the open question itself; no other record depends on P7-S129, P7-S130 or P7-S132; proposed GT-51 would carry a P7-S130 audit-of-facts mark |
| Open points of the checker brief (Section G) | 13 verdicts |
| Records observations (Section I) | 6 (not counted) |

### H.2 Clone and pin checks at the end (15-Dec-2026 13:27 IST; full lines in AU5_CHECK/START_LOG.md)
- (i) `git -C /home/user/algocore_system rev-parse HEAD` = 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH.
- (ii) `git --no-optional-locks -C /home/user/algocore_system status --short`: nothing: MATCH.
- (iii) `git -C /home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot rev-parse HEAD` =
  970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH.
- (iv) `git --no-optional-locks -C /home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot status --short`:
  nothing: MATCH.
- (v) `find <legacy clone> ! -type l -perm /222 -print -quit`: no output (no write bit): MATCH.
- AU5 draft SHA-256 at the end 84fe85d81667d45966e626dc4a718bd3e0a322f3dd3602d2b096bc8b62d21059 (unchanged; MATCH);
  tools/backup_wip_audit.sh and tools/scan_identifiers.py: MATCH with their pins.

### H.3 Scope notes and open points for Claude (this checker decides nothing)
- H-1 (OPEN FOR RAMA marks; Section G point 2): the nine marks are supported, but six of them (GT-04, GT-06, GT-23,
  GT-43, GT-47, and the non-exit-retry parts of GT-02, GT-08, GT-32) mark records that audit facts P7-S130 names
  without their results turning on the open question. Whether the assembly keeps every mark as written or states the
  dependent part in each record's field (as GT-02 and GT-06 already do) is for Claude. Nothing is answered.
- H-2 (A12 in-flight recovery reach; Section A GT-08, Section C item C-M2): ORC L4453-4463 flags `needs_tgt_retry`
  for an entry recovered in flight and relies on G5b for the SL; the G5b/CHECK9 working set excludes only trades with
  an ACTIVE gtt_state row (ORC L975-981); so a DELIVERY entry recovered in flight can reach the TGT-only route
  (orders/tgt_retry_manager.py L313; OP L2660-2760) with no DELIVERY test. This is an INTERPRETATION about A12's
  recovery code (a pointer, STUDY P7-S119 and P5-S121 allocation notes stay unchanged); whether A12 or AU2 should
  examine the A12 side is for Claude.
- H-3 (closure contract and GT-18): GT-13's contested (d) rests on whether docs/closure_source_contract.md binds the
  GTT monitor (no source states it; Section G point 6). GT-18's change to "considered, not given" rests on treating the
  legacy wave-7 triage (AU5C-IS-004) as an intent source under BRIEF_AUDIT_COMMON section 4 step 2 (documents family);
  if Claude does not admit a legacy triage as intent for (d), GT-18 reverts to contested.
- H-4 (R-19 label; Section I item 4): the A02 AUDIT table cell for K-42 (A02_AUDIT_2026-11-08.md L2309) says "NO
  MATCH PART: K-05", while the ledger copy and the manifest's M1 line call R-19 "MATCH (AUDIT table; not in AFR)"; the
  draft quotes the ledger exactly (B-128 CONFIRMED on that basis). Whether R-19's line should name K-05 is for Claude.
- H-5 (proposed GT-51): whether to adopt it; its A12 side (the discarded prepass result, ORC L691-707, L833) and A14
  side (no alert) are pointers only.
- H-6 (C-M1): the other topics' readers of the three delivery switches (main.py L2406, L2695-2701, L3161-3179,
  L3190-3211, L3458-3464; core/config_auditor.py L192-201, L271-296, L300-313; signals/signal_processor.py L959-963;
  strategies/control.py L76-116; strategies/loader.py L134-149) are cited by no AU5 record; a pointer line in GT-48
  would complete Q8's read-site list for these keys. No result changes.
- H-7 (writer's section 12 item 1): not verifiable by the checker (writer's logs outside access); the "three-record
  limit" it names is not BRIEF_AUDIT_COMMON section 8's rule (a save after every record block).
- H-8 (this checker's process; also in AU5_CHECK/PROGRESS_LOG.md): recorded deviations of the checker runs: (a) at
  15-Dec-2026 12:29 IST a time-check command line also contained a trivial `python3 -c "print(1)"` (no file read or
  written), contrary to the prompt's rule; (b) at 12:31 IST a command line ended with `python3 -I -B /dev/null` (nothing
  executed); (c) records GT-26 to GT-50 were verified in one reading block (12:34 to 12:37 IST) before their verdicts
  were saved in five batches; (d) three context compactions (11:26, 12:41, 13:09 IST), each stopped and resumed under
  the resume prompt with every pin and check (i) to (v) MATCH; Sections C and D, written before the 13:09 stop and not
  then backed up, were re-proved at 970aabf on the 13:14 resume before being relied on; (e) on this resume, at 13:18
  IST, the checker's own read-only helper (AU5_CHECK/tools/compare_inherited.py) was run once needlessly in the
  permitted form (it writes nothing); two log or check-file time stamps were first written without a clock check and
  were corrected (PROGRESS_LOG.md 13:16 and 13:18 IST lines). No legacy file was executed or written; nothing was
  written outside AU5_CHECK/.

## Section I — Records observations (not counted; nothing changed)
STATUS: DONE (6 observations; no STUDY statement, other topic's record or existing technical record is changed)

The draft's own observations (its section 11, items 1 to 7) are checked in Section F.7 and Section G point 13. The
items below are this checker's further observations. Each is an observation only.

1. The five existing legacy technical records (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/)
   state their evidence basis as a different commit with an uncommitted change set, evidence date 18-Sep-2026
   (01_SYSTEM_OVERVIEW.md L3-4; 02_REPOSITORY_AND_FILE_MAP.md L3-4; 03_STARTUP_RUNTIME_AND_SCHEDULER.md L3-6), not
   970aabf. Their line numbers therefore differ from the baseline: 03 L109 cites main.py `:3008` to `:3154` for the
   construction sequence (at 970aabf: placer main.py L3027-3036, hydration L3039, order placer L3061, GTT monitor L3109-3121); 02 L1775
   places the placer's three constructor kwargs at "lines 61-63" (at 970aabf: CG L62-64; L61 is `*,`). Their facts
   agree with 970aabf where checked (`delivery_enabled` "stored at line 76 and never referenced again", CG L76; the
   construction order). 02 L1794 leaves open whether `get_gtt_state_by_id` tolerates the raw id; SS L2384-2392 (int key
   with a fallback) answers it at 970aabf. Not errors against their own basis; usable as HISTORICAL leads only.
2. The approved A10 AUDIT (A10_AUDIT_2026-12-09.md L491 and L1983, pointer rows for A03 Q-06) repeats EV-P5's header
   range "FEE L150-L175 DELIVERY branch"; at 970aabf the comment is FEE L146-150, the test L151 and the
   `ExitLegsResult` closes at L177 (as the draft's section 11 item 1 states for EV-P5). A10's record is not changed.
3. Legacy texts (HISTORICAL; not technical records of this project) with internal line references or code quotations
   that predate 970aabf, beyond those the draft names: docs/audit/integrity_audit_2026.md L1304 places the monitor's
   deletes at ":344 heal / :497 / :632 wrong-qty" (at 970aabf: CGM L356, L525, L660);
   docs/design/f6_delivery_exit_predicate_design_06aug2026.md L51 quotes `held[sym] = held.get(sym, 0) + abs(int(qty))`
   at ":464" (at 970aabf the positions sum is `max(0, ...)`, CGM L466-482, comment dated 27-Aug-2026); CGM L27
   ("It is TRUE (:102)"), main.py L3106 ("it is TRUE (:102)") and main.py L2916 ("force_intraday_only is FALSE (:89)") cite configuration
   lines; at 970aabf `delivery_enabled` is SYS L155 and `force_intraday_only` SYS L142. Used only for their words.
4. The A02 AUDIT table row for K-42 (A02_AUDIT_2026-11-08.md L2309) reads, in its result column, "NO MATCH PART:
   K-05"; the ledger copy (evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md, R-19) and the manifest's M1 line carry R-19
   as "MATCH (AUDIT table; not in AFR)", and the draft's 2.3 quotes the ledger exactly (its stated method). The rows
   K-40 and K-41 (L2307-2308) read the same. The A11-side result (GT-33) is unaffected; whether R-19's line should
   name K-05 is for Claude (Section H scope note H-4). No record is changed.
5. STUDY section 19.1's P7-S129 and P7-S130 facts are right at 970aabf: OP L2951, L3652 (the `is_gtt` tests), OP
   L3128 onward (`_place_co_tgt_exit`), OP L650 (`_pending_exit_retry`), CGM L159-253 (prepass), CGM L339-346 (sweep's
   unknown-GTT branch), ORC L755-756 (`_check_cnc_overnight_positions` reads broker positions). No STUDY statement
   that this check relied on is wrong at the baseline beyond the draft's section 11 items.
6. The legacy wave-7 triage (docs/audit/wave7_triage_21jul2026.md L82, AU5C-IS-005) lists "M-O7 _finalize_gtt_exit
   skips release on missing entry" as NEEDS INVESTIGATION with the question "confirm whether the skip now ALERTS"; at
   970aabf the skip (CGM L567 false) is followed by the same WARNING alert that ends "Capital released." (CGM
   L610-612), as GT-16 records. Noted because the legacy question is answered by the baseline code (HISTORICAL source;
   no record changed).
