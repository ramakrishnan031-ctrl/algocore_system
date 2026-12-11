## 5. Smart target, breakeven and SL breach (P3)

Part P3 studies `orders/smart_tgt_manager.py` (STM), `orders/breakeven_manager.py` (BEM) and `orders/sl_breach_monitor.py` (SBM), with row FH-38 (the CO entry's bracket) cited only (evidence file `evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md`, EV-P3).

### 5.1 Construction, wiring and reachability

- FACT: `main()` constructs SmartTgtManager unconditionally, with `enabled=True` whatever `smart_tgt.enabled` says; main.py wires its reconnect chain, passes it to OrderPlacer, starts it at L3976 and stops it in `_shutdown` (P3-S001 to P3-S006).
- FACT and INTERPRETATION: BreakevenManager and SlBreachMonitor are not constructed by non-test code and have no dynamic route; they are dormant on the committed wiring (P3-S007 to P3-S010).
- FACT and INTERPRETATION: a trade enters STM only through `register_trade` or `start()`'s recovery; every entry is LIMIT_TRIPLE on the committed wiring, so no trade is registered (P3-S011, P3-S012). Candles come from the candle store's timer thread; even a registered trade would get candles only for a subscribed token (P3-S013, P3-S014). Intent texts on BEM's and SBM's wiring are at P3-S015 (ledger L1-068).

### 5.2 SmartTgtManager: state, recovery, registration, trailing, the CO stop modification, reconnect, asynchronous modify, database accesses

- FACT: state held in `_tracked`; `start()` re-registers every `smart_tgt_state` row without checking the trade's status, the CO order or the direction (P3-S016 to P3-S018). The start-up LTP check writes nothing and keeps the trade in every outcome; a 0.0 price from `get_quote` is at P3-S021 (P3-S019 to P3-S021; ledger L1-040).
- FACT and INTERPRETATION: `register_trade` puts the trade in memory before an unwrapped INSERT, `unregister_trade` removes it before an unwrapped DELETE (ledger L1-026); `stop()` waits 5 s for in-flight modifies; `disable()` has no non-test caller; the EOD cleanup's delete of `smart_tgt_state` rows of non-terminal trades leaves a running STM trailing in memory and a restart without recovery (P3-S022 to P3-S029; ledger L1-031).
- FACT: the candle callback updates the best price and `_compute_target_sl` computes the stepped stop from the distance (P3-S030, P3-S031); INTERPRETATION: where a trailed stop lands (P3-S032, as corrected; P3-M02 for float precision). The adverse-move case, binding correction BC-01, applied text (P3-S033):

@@BC-01@@

- INTERPRETATION: no decision reads candle volume, and synthetic gap candles carry the previous close (P3-S034, as corrected; ledger L1-058, L1-059); the trail tests only None, zero and non-positive values (P3-S035).
- FACT: `_modify_co_sl` reads the trade's CO ENTRY row, sends a modify with the ENTRY row's `order_id`, `trigger_price` and `symbol`, which the adapter sends with variety "regular"; broker acceptance is UNKNOWN / NOT ESTABLISHED (P3-S036, P3-S037; ledger L1-035). The rate limiter, the terminal-error test, the success write (memory, then database), the tick rounding and the critical alert are at P3-S038 to P3-S043 (ledger L1-047, L1-044, L1-053, L1-083, R-42, L1-062).
- FACT and INTERPRETATION: `on_reconnect` recomputes each tracked trade from up to 390 closed candles, not filtered by registration time, possibly sending a modify on the KiteTicker thread; a failure part-way leaves the trades partly recomputed (P3-S044 to P3-S047; ledger L1-060, L1-005); the reconnect runs before the feed's gap check (P3-M05).
- FACT and INTERPRETATION: the asynchronous modify coalesces by trade; nothing marks a modify in flight, so two workers can modify one trade concurrently (P3-S048, P3-S049). Every STM database access, the setters' trade-id-only predicates and the alerts are at P3-S050 to P3-S052 (ledger L1-025).

### 5.3 BreakevenManager (dormant)

- FACT: constructor and state (P3-S053); registration and its only caller, OP's entry-fill side, whose gate cannot be met (P3-S054, P3-S055, P3-S057); INTERPRETATION on a missing target (P3-S056).
- FACT and INTERPRETATION: the trigger is the candle's high or low against 60, 80 and 40 percent defaults, with no instrument filter (P3-S058 to P3-S062). `_advance_sl` looks up the SL order, modifies it with retries that sleep on the calling thread (P3-S063 to P3-S065). The SL-order lookup takes `LIMIT 1` with no ORDER BY; BEM persists nothing (P3-S066 to P3-S069; R-07).

### 5.4 SlBreachMonitor (dormant)

- FACT and INTERPRETATION: its tick price source would stay empty on the committed code (P3-S070 to P3-S072); exposed trades and the breach test (P3-S073 to P3-S076); the emergency LIMIT order, its unreachable MARKET branch and wording (P3-S077 to P3-S079); the writes leave the trade OPEN or PARTIAL with exit fields (P3-S080, P3-S081); de-duplication by an in-memory set that a restart empties (P3-S082, P3-S083).

### 5.5 Guards against pending, rejected, cancelled, partial or executing protection (D15, D16)

- FACT: STM's guards before a modify and the other exit paths that end its tracking (P3-S084, P3-S085); BEM's and SBM's guards (P3-S086, P3-S087); INTERPRETATION: the five protection conditions by manager (P3-S088).

### 5.6 Tracking and restore (A3, P3 side)

- FACT and INTERPRETATION: what ties a trade to STM, its restore, and BEM's and SBM's in-memory state (P3-S089 to P3-S093).

### 5.7 Configuration keys read (H29)

- FACT: the `system.smart_tgt.*` keys, the strategy fields and the literals with no key (P3-S094 to P3-S096); INTERPRETATION: `smart_tgt.enabled` does not gate STM (P3-S097).

### 5.8 Threads, locks, callbacks, restart, errors and precision (H30 to H32; C11)

- FACT and INTERPRETATION: which thread runs what, the locks, the races for P7 and the dormant classes' threads (P3-S098 to P3-S102); `_enabled` is read without the lock that ST9 says guards it (P3-M04). Callback order: P3-S103. Restart: P3-S104; `stop()` leaves `_enabled` True and the shutdown and start-up windows leave rows (P3-M01). Errors: P3-S105, P3-S106. Precision: P3-S107, P3-S108, P3-M02.

### 5.9 Cited-only row FH-38

- FACT: the CO entry's single placement with `trigger_price=sl_price` and the facts relied on (P3-S109 to P3-S111); the broker side is UNKNOWN / NOT ESTABLISHED (P3-S112).

### 5.10 Inherited items, M1 records and the M2 pointer (P3 side)

- FACT: P3-S113 (L1-009) and P3-S114 (R-15) record facts for the items; P3 answers 21 primary L1 items and adds its side of two, eleven M1 records first and R-09's added side, and the M2 pointer A05 HA-03 (section 15; handoffs file).

### 5.11 UNKNOWNs and points for the AUDIT

- P3-S115 to P3-S118 (UNKNOWN / NOT ESTABLISHED) and the points for the AUDIT of EV-P3 section 11.2 are carried in sections 17 and 18.

### 5.12 Boundary pointers and scope questions

- EV-P3 section 12 (pointers) and P3-M03 (added at check) are carried in sections 14 and 19.
