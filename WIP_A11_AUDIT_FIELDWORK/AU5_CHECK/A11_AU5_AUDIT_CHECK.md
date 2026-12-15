# A11 AUDIT — PART AU5 (CNC GTT PROTECTION) — CHECKER'S CHECK

- Part: AU5 (CNC GTT protection; STUDY section 7, evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md)
- Round: 6 (run 11 of 16)
- Draft checked: /home/user/a11_audit_fieldwork/AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md
- Draft SHA-256 at checker start: 84fe85d81667d45966e626dc4a718bd3e0a322f3dd3602d2b096bc8b62d21059 (MATCH with the pinned value)
- Legacy baseline: trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf)
- Project records: algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631)
- Checker start: 15-Dec-2026 11:18 IST
- Checker end: (pending)

## Section A — Record verdicts
STATUS: IN PROGRESS, continues at GT-06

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

## Section B — Disposition verdicts (slice lines), E-ID and FH outcome check
STATUS: IN PROGRESS

## Section C — Proposed new records and missed items
STATUS: IN PROGRESS

## Section D — Intent-source re-search
STATUS: IN PROGRESS

## Section E — Inherited and added-side items check
STATUS: IN PROGRESS

## Section F — Writer's sections 5 to 12, item by item; recomputed totals
STATUS: IN PROGRESS

## Section G — Open points of the checker brief
STATUS: IN PROGRESS

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: IN PROGRESS

## Section I — Records observations (not counted; nothing changed)
STATUS: IN PROGRESS
