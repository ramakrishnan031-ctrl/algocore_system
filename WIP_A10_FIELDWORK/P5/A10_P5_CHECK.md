# A10 P5 CHECK (checker report)

Draft checked: /home/claude/a10_fieldwork/P5/A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md
Draft SHA-256 at start: 0e7e609ddb63d324966a3d3d7d0923418062e51154eb0c8ae69233830fb700db
Check started: 09-Dec-2026 13:53 IST
Baselines: legacy trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main @ ac941714a5b32bc8b991731e3c9097c69e6ce814 (both read-only, static reading only).

## A. Verdict table
STATUS: IN PROGRESS, continues at P5-S054

Verdict key: CONFIRMED / CORRECTED / NOT SUPPORTED / OUT OF SCOPE. All line references re-opened at baseline 970aabf (OP = orders/order_placer.py, OM = orders/order_manager.py, FEE = orders/full_entry_engine.py, CO = orders/order_protocol_co.py, LIM = orders/order_protocol_limit.py, OR = orders/order_reconciler.py, SS = core/state_store.py, CL = core/config_loader.py, yaml = config/system_config.yaml).

| Statement | Verdict | Note |
|---|---|---|
| P5-S001 | CONFIRMED | Six call sites OP:1882/1890, 2072/2080, 2157/2165 and their keyword arguments and reason strings match; _FillEntry slots OP:498-503. The status-changed site sits inside that handler's qty_filled > 0 fallback branch (return at OP:2087). |
| P5-S002 | CONFIRMED | record_entry_fill OP:1867-1872 / 2057-2062 / 2139-2144, except blocks OP:1873-1878 / 2063-2068 / 2145-2150 log and continue. |
| P5-S003 | CONFIRMED | No else after the elif at any site; leg validated OP:520-524, order_protocol not validated. |
| P5-S004 | CONFIRMED | Breakeven block OP:2172-2199, smart-tgt block OP:2201-2240, alert OP:1898-1912 with "SL placed for {qty_filled} shares". Pointer level only (no A11 study). |
| P5-S005 | CONFIRMED | All six calls are bare statements. |
| P5-S006 | CONFIRMED | OP:1767-1786; ENTRY -> OP:1783-1784, else OP:1785-1786. |
| P5-S007 | CONFIRMED | OP:2897, 3191, 3575; FEE:150-175 DELIVERY branch (place_for_fill FEE:153); ValueError FEE:179-187 (raise at FEE:184; "177-185" is a near-enough range); FEE:200 CO, FEE:206 LIM. CO/LIM mentions of OrderPlacer are docstrings/comments only (CO:33, 41, 184, 220; LIM:8, 18, 45, 48, 106, 188, 287, 312, 450, 546); no import. |
| P5-S008 | CONFIRMED | tgt_retry_manager.py:313, OP:3541, OP:2736, FEE:213-236, FEE:232, LIM:527-622, main.py:3143-3146. |
| P5-S009 | CORRECTED (minor) | Every def range and every non-test caller line re-checked by grep and confirmed (hard-kill: 13 callers exact; close_trade: OP:2370 is the only non-test call, other hits are comments/docstrings at broker/zerodha_adapter.py:45, ops_dashboard/backend/readers/db_reader.py:1881, OR:2381). One correction: the CNC GTT ExitLegsResult return in FEE is FEE:165-177, not "FEE:162-174". The _cancel_trade_resting_exits docstring says "before an emergency flatten" (the draft paraphrases "emergency exit" outside the quote; acceptable). All "does" texts are docstring first lines, labelled INTERPRETATION; no entry goes beyond a pointer. |
| P5-S010 | CONFIRMED | kill_switch.py:1521, 1598; structure_exit_manager.py:365; callers as listed (kill_switch.py:2123 is a comment). |
| P5-S011 | CONFIRMED | Signature OP:4576-4580, entry caller OP:4442, seven exit callers; OP:3267 one-argument call. Pointer only. |
| P5-S012 | CONFIRMED | OP:415-419, 425-428, 435-437, 450, 650-653. |
| P5-S013 | CONFIRMED | List only, marked "EXCLUDED (P3 carve-out addendum)", nothing more (plan section 3a). |
| P5-S014 | CONFIRMED | OP:1449, 1457-1463; accessors OP:757-763, 765-771; OR:4179 (in _recover_in_flight_entries, def OR:4169), remover OR:4259-4261; OP:758-760; OR:840-841. Note: the UNKNOWN_IN_FLIGHT status write failure is itself logged and swallowed (OP:1450-1454) and the queue entry is still written. |
| P5-S015 | CONFIRMED | OR:844-845 gate; OR:301/321; the only OrderReconciler construction in non-test code is main.py:3124-3139 (OR:274 is a docstring usage example) and passes no order_placer; no setter exists (grep). Crash feed OR:4185-4186 inside the gated prepass. Label split (FACT + INTERPRETATION + production UNKNOWN) correct. |
| P5-S016 | CORRECTED (minor) | The _fill_map fallback runs when broker_orders_fn is None AND also when the broker_orders_fn call raises ("degrade to the fallback", OR:3443-3446). Conclusion unchanged: order_placer is not passed, so `op is None` and the fallback is never reached on the committed wiring (OR:3449-3450). |
| P5-S017 | CONFIRMED | OP:403-404, 410-411, 415-419, 819; eod_squareoff.py:1314-1323 (leg="EOD" at 1322), 1570, 1681; no OrderPlacer/_fill_map reference in eod_squareoff.py. |
| P5-S018 | CONFIRMED | mis_autosquareoff.py:1022-1028 comment only. |
| P5-S019 | CONFIRMED | OM:89-91 comment; OP:2370; closure_classifier.py:33. |
| P5-S020 | CONFIRMED | OM:131-138 docstring (draft "136-139": the bus text spans OM:134-138); OR:3095, 3339, 4584. |
| P5-S021 | CONFIRMED | OP:2240 comment; other references are to P1/P2 statements. |
| P5-S022 | CONFIRMED | OP:1073-1097; MarketWindows call OP:1077 with now_ist(). |
| P5-S023 | CORRECTED (minor) | Every committed value (yaml/BL lines), schema default (CL lines) and main.py wiring line re-checked and confirmed (main.py:3072-3077, 3083-3086; 3021, 3030; 3040-3045; 3055-3059). Corrections: (a) risk.price_drift_threshold is stored at OP:668 and read at OP:1207 (`drift_threshold = self._price_drift_threshold`), compared at OP:1209; OP:1204 computes drift_pct and does not read the key. (b) liquidity spread/depth are stored at OP:683-684 and read at OP:4073-4074 (used OP:4097-4098 and in the depth test). (c) slippage_bands schema default is CL:2027-2029 (confirmed). No production value stated as known. |
| P5-S024 | CONFIRMED | OP:2174-2179; __slots__ OP:498-503 (no strategy_obj, so the attribute cannot even be assigned); strategy_obj on a fill entry appears only at OP:2177-2183 in non-test code; breakeven_manager.py:395-397 quoted correctly; no committed strategy file sets trailing_sl_* (grep). FACT/INTERPRETATION split correct. |
| P5-S025 | CONFIRMED | Only hit is the CO:112 comment. |
| P5-S026 | CONFIRMED | Seven unpassed parameters (constructor OP:562-596 vs main.py:3061-3087). |
| P5-S027 | CONFIRMED | Correct UNKNOWN label. |
| P5-S028 | CONFIRMED | Lock lines OP:647, 651, 659; every acquisition site listed matches grep (OP:762, 770, 813, 1457, 1589, 1629, 1654, 1693, 1775, 1810, 1943, 2099, 2295, 2633, 2785, 3049, 3070, 3277, 3386, 3444, 3594, 3707, 3728, 3976). Held only around dict operations at the A10-side sites. |
| P5-S029 | CORRECTED | No lock/thread in the five files (only "Locked Design Decisions"): confirmed. But OM:38-40 and OM:355-356 say the opposite of the draft: "nested transactions are NOT supported -- callers must not wrap this method in their own transaction block" (insert_orders_atomic; StateStore.transaction docstring SS:517-519 "Nested transactions are NOT supported"). Correct text: OrderManager's multi-row atomicity relies on StateStore.transaction (A03), and its docstrings forbid callers from wrapping insert_orders_atomic in an outer transaction block. |
| P5-S030 | CONFIRMED | place() body takes only the two dict locks; _track_sector_dq OP:730-755 unlocked; flag OP:3407-3409 unlocked; caller lock SP:1307, 2138, 2474. |
| P5-S031 | CONFIRMED | OP:30, OP:1771-1772, OP:1806-1807 quoted correctly (intent text). |
| P5-S032 | CORRECTED (minor) | signal_processor.py:310-313 and main.py:3590, main.py:865-867, main.py:3644 confirmed. The RetestMonitor file is screening/retest_monitor.py (the on_confirm call into SignalProcessor.continue_from_retest is at L187; L189 is the error log). |
| P5-S033 | CONFIRMED | OP:693, 697, 700; OM:143-144; main.py:3049; events.py subscribe L268, publish L300 to the EventDispatchError raise (~L339-340); publishers order_monitor.py:999-1000, 1037-1038, 1334 (in _handle_complete, _handle_terminal, _safe_transition); thread L508, loop L594; paper publisher zerodha_adapter.py:2393-2394. A non-test grep finds no other publisher of the three events. Thread question correctly left UNKNOWN (A04). |
| P5-S034 | CONFIRMED | Follows from synchronous subscription; INTERPRETATION and UNKNOWN labels correct. |
| P5-S035 | CORRECTED (minor) | Order of construction confirmed. OM's handler swallows at OM:164-171 (except at OM:164), not "OM:169-173" (OM:173 is the next section comment). |
| P5-S036 | CONFIRMED | OP:3408; live_feed.py:211; tgt_retry_manager.py:313; main.py:3977; OP:2785. Pointer only. |
| P5-S037 | CONFIRMED | main.py:3961; OR:4179, 4261, 3449-3462. |
| P5-S038 | CORRECTED | Order main.py:2815 -> 3880 -> 3952 -> 3955 -> 3960/3961/3974/3977 and live_feed.connect() at 3947 confirmed. But the INTERPRETATION "none of the A10-entering threads of P5-S032 to P5-S037 has been started" is true only at the committed configuration: in code, main.py starts portfolio_allocator (main.py:3651, whenever allocator_mode != "off"; committed "shadow", yaml:565, which per P1 CHECK D4 never places) and retest_monitor (main.py:3797, inside the V2 retest block; not constructed at the committed configuration per P1 CHECK D4) before main.py:3955. Correct wording: at the committed configuration no thread that can call place() is started before rehydrate_fill_map; with enforce mode or the V2 retest path on, the allocator worker and the RetestMonitor thread are started earlier (main.py:3651, 3797). Runtime UNKNOWN. |
| P5-S039 | CONFIRMED | OP:163-168 (OP-AR1), OP:200-206 (OP-EF2d), OP:1583-1609 insert-then-track. |
| P5-S040 | CONFIRMED | OP-EF2a OP:176-188, cleanup OP:1689-1700, OP-EF2c OP:195-199; OP:2099-2100. |
| P5-S041 | CONFIRMED | OP:1775-1776, 2099-2100, 1810-1815, 1943-1946; order_monitor.py:1027-1032. Label split correct. |
| P5-S042 | CONFIRMED | Release OP:4452; queue OP:1457-1463. |
| P5-S043 | CONFIRMED | Trigger core/schema.sql:291-300 (blocks change away from CLOSED, CLOSED_MANUAL, FAILED, CANCELLED, REJECTED*). Outcome left not established. |
| P5-S044 | CONFIRMED | UNKNOWN label correct. |
| P5-S045 | CONFIRMED | main.py:3955 (return unused); SS:1041-1078 status set and join confirmed; OP:812-833 insert loop, OP:784-788, OP:803-810, OP:505-541. |
| P5-S046 | CONFIRMED | OP:818-820 skip; docstring OP:790-795 quoted correctly. |
| P5-S047 | CONFIRMED | main.py:2815, 3880, 3952, 3955, 3960, 3974; main.py:2789 comment; SS:1432-1465 OPEN/PARTIAL. |
| P5-S048 | CONFIRMED | OP:658 (no persistence), OP:639-643 counters, comment "reset on restart" at OP:639. |
| P5-S049 | CONFIRMED | order_monitor.py:410-482 re-watches every non-terminal row with a broker id (no leg filter; leg=row["leg"] at L471); OP:1778-1780; OP:1943-1946; OM:148-171. Completeness note: an OrderPartiallyTerminated for such an entry also finds no row and returns (OP:1810-1815), so a post-restart partial fill-then-cancel likewise gets no A10 handling. |
| P5-S050 | CONFIRMED | create_trade OP:996, PENDING OP:1065, execute OP:1345, timeout route OP:1433-1464, _persist_entry_orders OP:1525 (orders rows inserted with status 'PENDING', OM:324/377), fill-map/track from OP:1588. |
| P5-S051 | CONFIRMED | SS:1080-1110 predicate; order_monitor.py:340-389 detect-only (docstring L342-357); OR:4185-4186 gated. |
| P5-S052 | CONFIRMED | OP:2093-2096, 2240. |
| P5-S053 | CONFIRMED | UNKNOWN label correct; log OP:835-838. |


## B. MISSED items
STATUS: IN PROGRESS

## C. Inherited-item check
STATUS: IN PROGRESS

## D. Writer's open points and specific checks (BRIEF_P5_CHECK points 1-8)
STATUS: IN PROGRESS

## E. Summary counts
STATUS: IN PROGRESS
