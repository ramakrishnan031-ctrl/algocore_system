## 3. Handoff receipt and first protection (P1)

Part P1 studies the receipt of the entry fill in A10's three handlers (call side, cited at the six protective calls), the manager registrations, the first protective placement in `orders/order_placer.py`, `orders/full_entry_engine.py`, `orders/order_protocol_co.py` and `orders/order_protocol_limit.py` (rows FH-05 to FH-17 of ledger table L3), the persistence and after-check of protection, and the cancels and tracking at that point (evidence file `evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md`, EV-P1).

### 3.1 The handoff receipt (A1, A2)

- FACT: OrderPlacer subscribes three handlers at construction (OrderFilled, OrderPartiallyTerminated, OrderStatusChanged); in Live the three events are published by A04's order monitor on its polling thread, OrderStatusChanged also on the main thread at shutdown through `cancel_all_entry_orders` (P1-S001, P1-S002, P1-M01). The values the A11 side receives (filled quantity and average price, with the monitor's fallbacks to the tracked values) are at P1-S003.
- FACT: three routes reach six protective calls: route (a), the complete fill through `_on_order_filled` and `_handle_entry_fill`; route (b), a partial fill then a terminal status through `_on_order_partially_terminated`; route (c), the status-change fallback through `_on_order_status_changed`; each calls `_place_limit_triple_exits` or `_place_co_tgt_exit` by protocol (P1-S004 to P1-S008). The reason strings, the fill price (0.0 can reach the protective call) and the quantity received are at P1-S009 to P1-S011; the content of `fill_entry` is at P1-S012. No `else` follows the protocol test: any other `order_protocol` makes no protective call and writes no log at that point (P1-S013).
- FACT: the trade's identity at the call is `fill_entry.trade_id`; no handler reads the trades row before the protective call; the trade's status before the fill is PENDING_FILL or PENDING; `commit_to_used` and `record_entry_fill` run first and their exceptions are logged and swallowed (P1-S014 to P1-S016).
- FACT: the guards present are fill-map membership, the leg test and the pop of the row on routes (b) and (c); route (a) reads the row with `get()` and pops it in a second lock acquisition without testing the pop (P1-S017, P1-S018). Absent before the protective call: a read of the trade's current status, a test for existing protective orders, a kill-switch read and a per-trade lock (P1-S019).
- FACT: both protective methods return None and the six calls ignore the value; route (b) then sends the "PARTIAL FILL" alert saying "SL placed" whenever the protective call returns (P1-S020, P1-S021 as corrected). No handler wraps the protective call; an exception reaches `EventBus.publish` (P1-S022). All of it runs synchronously on the publishing thread (P1-S023). The "ORDER PLACED" alert is sent at the end of `place()`, before any fill, with tick marks from planned values (P1-S024).

### 3.2 The manager registrations (call side; FH-05)

- FACT: both registrations are made only on route (a), after the protective call: BreakevenManager first, then SmartTgtManager (P1-S025). The BreakevenManager gate needs LIMIT_TRIPLE, a manager, and a `strategy_obj` that `_FillEntry`'s slots cannot hold, so it cannot be met; main.py passes no manager (P1-S026, P1-S027, P1-S121). The SmartTgtManager gate needs CO_PLUS_TGT, a manager and a config; main.py passes both, but every entry is LIMIT_TRIPLE on the committed wiring, so the call is not reached (P1-S028, P1-S012). The call as written and its failure handling (logged CRITICAL, not re-raised) are at P1-S029; the order commit -> record -> protection -> registrations is at P1-S030.

### 3.3 The first protective placement (FH-06 to FH-12)

- FACT (`_place_limit_triple_exits`, FH-06): a zero quantity is logged and returns; the target is recalculated from the fill (FH-36, cited) before the `try`; `place_deferred_exits` is called inside `try`, and `except Exception` sends every failure, wherever it arose, to the generic route (LTP-validation test, then the exit retry, or CRITICAL, emergency exit and hard kill) (P1-S031 to P1-S037). A DELIVERY result goes to `_finalize_cnc_gtt`; an SL-only result to `_persist_sl_only_protected`; a missing product resolver to a CRITICAL log and the hard kill (P1-S038 to P1-S040). On success the SL and TGT orders rows are inserted in one transaction, the fill-map rows written and the legs tracked, each failure logged CRITICAL with a hard kill; then the after-check runs (P1-S041 to P1-S046). The fill-map lock is taken twice, each time around one assignment (P1-S047).
- FACT (`_place_co_tgt_exit`, FH-07): the same pattern for the CO TGT leg, with no test of `is_gtt` or `tgt_placed` (P1-S048 to P1-S054, P1-S056 to P1-S058). FACT and INTERPRETATION (latent): on a persist failure the one-argument `_cancel_broker_orders` call at OP L3267 cannot bind the required `reason`; if executed it raises TypeError before any cancel; the KNOWN DEFECT (provisional) label is not supported, condition (c) fails, as the CO route is not reached while every entry is LIMIT_TRIPLE (P1-S055 as corrected; P1-S012).
- FACT (`FEE.place_deferred_exits`, FH-08): the DELIVERY branch is taken when intent is DELIVERY and a CNC GTT placer is wired (P5 studies it); otherwise the protocol selects LIM or CO and any other value raises ValueError; FEE has no try, validation, lock or database access (P1-S059 to P1-S062).
- FACT (`CO.place_exits`, FH-09): places one LIMIT TGT order and re-raises a BrokerError after a CRITICAL log; it does not touch the cover order's bracket stop (P1-S063 to P1-S068).
- FACT (`LIM.place_exits`, FH-10): the band from `_circuit_limits` (one quote read); the stop and target clamps run only when band data exists (FH-36, cited); an unplaceable stop raises SLUnplaceableError before any order; an unplaceable target yields the SL-only result; the SL is placed before the TGT, and a TGT BrokerError after an accepted SL returns the SL-only result (P1-S069 to P1-S078). Absent: own checks of quantity, the side of stop and target against the fill, and price sanity (P1-S079). Intent texts beside the code are at P1-S080. FACT and INTERPRETATION: a 0.0 `entry_fill` disables the clamp's side check, and the target recomputed from 0.0 is the stop times the ratio for LONG and its negative for SHORT (P1-S081, as corrected at check).
- FACT (ExitLegsResult, FH-11, and `_circuit_limits`, FH-12, P1 side): the result's fields and the band read with its fallbacks (P1-S082, P1-S083).

### 3.4 Proof of protection: persistence and verification (B8)

- FACT (`_persist_sl_only_protected`, FH-13): logs CRITICAL without an alert, inserts the SL row, sets `needs_tgt_retry` through OrderManager's private store, tracks the SL leg; the caller then records verdict 0, "TGT unplaced (SL stands)" (P1-S084 to P1-S091).
- FACT (`_verify_exits_placed`, FH-14 and FH-15): reads the trade's orders rows, counts live SL and TGT rows by leg and status, and compares prices with a 0.05 or relative tolerance, excusing a clamp-explained difference (P1-S092 to P1-S097).
- FACT (verdict, FH-16): `record_exits_verification` writes `exits_verified` and the detail; an "EXIT CHECK" alert is sent only on a mismatch (P1-S098, P1-S099). INTERPRETATION: the rows it reads were inserted moments earlier from the same result, so the after-check does not establish broker-side protection (P1-S100). HISTORICAL: documentary claims about the after-check (P1-S101). FACT and INTERPRETATION (B8): a non-empty broker order id returned by the adapter is what the code treats as placed protection, recorded in the orders rows and the verdict (P1-S102).

### 3.5 Cancels at the first protection (FH-17, P1 side)

- FACT: `_cancel_broker_orders` takes the adapter from the engine's private attributes, calls `cancel_order(bid)` with the default variety "regular", reports no outcome and writes nothing (P1-S103 to P1-S107). P1's three calls and the routes with no cancel are at P1-S108 and P1-S109; the other calls are P2's and A10's (P1-S110).

### 3.6 Tracking after the first protection (A3, receipt side)

- FACT: the in-memory association is `_fill_map` (internal order id to `_FillEntry`) and the monitor's `track` registration of each leg; the durable association is the orders rows; the recalculated target is not written to the trades row (P1-S111 to P1-S114). No manager registration is reached and no exit-retry entry is made on success (P1-S115). The partial associations left on the failure routes are at P1-S116. FACT (FH-37, cited): after a restart `rehydrate_fill_map` rebuilds only SL, TGT and EOD rows (P1-S117).

### 3.7 FH-35 as used, and the configuration keys read (H29)

- FACT: `_TERMINAL_ORDER_STATUSES` is read only by the after-check; the leg and product maps are not read by P1's code; the manager references and `emergency_exit_buffer_pct` are at P1-S118 to P1-S122. The keys read on P1's routes, with committed values only, are at P1-S123; production values are UNKNOWN / NOT ESTABLISHED. The comment on `smart_tgt.enabled` says OrderPlacer skips registration when it is False, which the code does not apply (P1-S124); the key's reader is the ORDER PLACED alert line (P1-M03). The strategy ratio at the first placement and the code default `rr_ratio` 2.0 are at P1-M04 and P1-S125.

### 3.8 Locks, threads, restart, errors and precision (H30 to H32; C11)

- FACT and INTERPRETATION: P1's code runs on the publisher's thread, takes only `_fill_map_lock`, and makes one quote read and up to two order placements on the monitor's thread (P1-S126 to P1-S128); other subscribers of the same events are at P1-S157.
- FACT and INTERPRETATION: the durable writes that survive a restart and the absence of recovery logic in P1's code are at P1-S129 and P1-S130.
- FACT: the error catalogue of the first protection and the escalation order (10 of the 13 hard-kill calls are in P1's methods) are at P1-S131 and P1-S137; route (c)'s exception path through `_safe_transition` is at P1-M02.
- FACT: P1's code rounds no price to the tick; the adapter's quantity and price checks are A04's; side derivation and the R-15 limit at P1's call site are at P1-S132 to P1-S136.

### 3.9 Cited-only rows FH-36 and FH-38

- FACT: P1's FH-36 calls are listed as pointers (P1-S138); the FH-38 facts relied on (the entry protocols return empty SL and TGT ids, the CO bracket, the ENTRY row) are proved at P1-S139 to P1-S142.

### 3.10 Inherited items and M1 records (P1 side)

- FACT: P1 answers seven L1 items (L1-091 to L1-093, L1-095, L1-097 to L1-099) and adds its side of four M1 records (R-15, R-49, R-52, R-53) at P1-S143 to P1-S155; the direction questions are indexed at P1-S156. The full map is in the handoffs file (section 15).

### 3.11 UNKNOWNs and points for the AUDIT

- P1-S158 (UNKNOWN / NOT ESTABLISHED) and P1-S159 (points for the AUDIT) are carried in sections 17 and 18.

### 3.12 Boundary pointers and scope questions

- P1-S160 to P1-S162 (boundary pointers), P1-S163 (scope questions) and P1-S164 (open points for Claude) are carried in sections 14 and 19.
