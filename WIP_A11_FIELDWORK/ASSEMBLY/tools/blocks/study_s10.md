## 10. Configuration consumed (H29)

- FACT: one row per configuration key that reaches A11 code, with its reader, the unit the consumer applies, the code default or fallback and the committed value, is P7-S064; the parts' own key lists are P1-S123, P2-S183 and P2-S184, P3-S094 to P3-S096, P4-S160 to P4-S168, P5-S102 to P5-S104 and P6-S105 to P6-S110.
- FACT and INTERPRETATION (L1-012): the consumer-side floors, casts and fallbacks in A11 code; every committed value passes its loader validator, so each floor and cast leaves it unchanged (P7-S065, P7-S066).
- FACT (L1-013): whether each A11 consumer of a `*_pct` key applies it as a fraction or a percentage (P7-S067).
- FACT: `smart_tgt.enabled`'s comments say it makes OrderPlacer skip registration; OP's registration gate does not read it; its readers are the ORDER PLACED alert line and a dashboard display (P7-S068; P1-S124, P1-M03).
- FACT: the values with no configuration key, consolidated (P7-S069); INTERPRETATION: whether a trade is trailed, structure-exited or shadowed is decided by construction and the protocol, not by configuration, on the committed wiring (P7-S070).
- UNKNOWN / NOT ESTABLISHED: the production value of every key and whether any production file differed from the committed one (P7-S071).

## 11. Locks, threads, callbacks, schedulers and event ordering (H30)

- FACT: the threads that run A11 code in a Live process, the A11 work each runs and the locks each takes (P7-S072).
- FACT: EventBus runs synchronous subscribers on the publisher's thread in registration order and submits asynchronous ones first to their own executors (P7-S073); for OrderStatusChanged OM's handler runs before OP's (P7-S074); the callbacks outside the bus (the live feed's tick callbacks, the candle store's close callbacks) and the schedulers that drive A11 work (TRM's loop, A12's reconciler loop running CGM) are at P7-S075 and P7-S076.
- FACT and INTERPRETATION: no A11 lock is held across a broker call (P7-S077); a first placement, an exit-fill close and a PositionClosed publication run on the order monitor's poll thread, so their broker calls and rate-limiter waits delay the poll (P7-S078); shared state with no lock (P7-S079). The parts' sides: P1-S126 to P1-S128, P1-S157; P2-S187 to P2-S191; P3-S098 to P3-S103, P3-M04; P4-S169 to P4-S171; P5-S105 to P5-S107, P5-M05; P6-S116 to P6-S120, P6-M03.

## 12. Restart, recovery, start-up and shutdown order (H31; L1-002, L1-003)

- FACT: the main.py start-up steps in order, all on the main thread, with the try around each call site (P7-S080).
- FACT and INTERPRETATION (L1-002, L1-003): which A11 start-up calls run after worker threads have started, which of them can raise, and what happens after a raise in a late step: nothing in `_main_locked` catches it; if `smart_tgt.start()` raises, TRM's thread, the webhook and the EOD scheduler are never started (P7-S081 to P7-S084).
- FACT and INTERPRETATION (M2 A05 CA-10): `_shutdown` steps, each in its own try; the A11 managers stop before the order monitor's entry cancels, so route (c) can then run on the main thread (P7-S085, P7-S086; P1-M01).
- FACT: what a new process finds, per A11 item (P7-S087); FH-37, the only fact relied on: the rehydration selects orders rows by status only and puts SL, TGT and EOD legs into the fill map with the trade's protocol (P7-S088). UNKNOWN / NOT ESTABLISHED: P7-S089. The parts' sides: P1-S129, P1-S130; P2-S177, P2-S178, P2-S192; P3-S104, P3-M01; P4-S172 to P4-S176; P5-S096 to P5-S101, P5-M04; P6-S097 to P6-S104.

## 13. Errors: escaping exceptions and their final handlers (H32)

- FACT: every final handler is an `except Exception` clause, with the exceptions named at P7-S090; each place where an exception leaves an A11 step, its final handler, thread and what is lost is tabulated at P7-S091.
- INTERPRETATION: rate-limit errors on the first placement and the exit retry (P7-S092). FACT: no in-process alert is raised from a log line; the root logger's handlers are a queue to file handlers and stdout (P7-S093).
- FACT, INTERPRETATION and UNKNOWN (added at check): on the first placement, the closing order of P7-M01 "is then attempted" (Round 8 record, section 5, P-3); on the exit retry, the cross-part failure route of P7-M02.
- INTERPRETATION: what repairs each loss as the code stands (P7-S094, as corrected). FACT: the KNOWN DEFECT test for section 10, in which row 7's condition (d) fails (P7-S095; Round 8 record, section 5, P-2). UNKNOWN / NOT ESTABLISHED: P7-S096. The parts' sides: P1-S131, P1-S137, P1-M02; P2-S193, P2-S194, P2-M05; P3-S105, P3-S106; P4-S177 to P4-S179; P5-S108 to P5-S110; P6-S121 to P6-S124.

## 14. The boundary map (H33)

- FACT: every call, datum, state or decision that crosses between A11 code and another topic's code on the paths of the synthesis is tabulated at P7-S106 ("in": the other topic acts on A11; "out": A11 acts on the other topic); the inbound importers of A11 modules are at P7-S107; every file met has an owner in the index's Paths lines or Appendix A (P7-S108; the inventory, INV-S04).
- FACT (the parts' boundary pointers, H33): P1-S160 to P1-S162; P2-S209, P2-S210; EV-P3 section 12.1; P4-S189, P4-S190; P5-S119, P5-S120; P6-S140, P6-S141. The pointers keep each other topic's IDs, owners and classifications unchanged. The main boundaries met: A01 (`main.py`, call sites only), A02 (configuration definitions), A03 (the store and the schema's trigger, as consumed), A04 (the adapter, the order monitor and the position helpers, contracts only), A05 (the live feed, the candle store and the instrument cache), A08 (the zone cache and `_strong_close`), A09 (the price helpers, FH-36 cited only; the fund manager), A10 (the entry side, FH-37 and FH-38 cited), A12 (the reconciler, the EOD square-off, the MIS auto-square-off and the EOD cleanup script), A13 (the kill switch), A14 (`alerts/critical.py`, `scripts/alert_watcher.py`; INV-S04), A15 (reports, the dashboard and effect telemetry) and A19 (`scripts/t2_cnc_gtt_realtest.py`, mapped only) (P7-S106; the parts' pointers above).
- Lead outside A11 (pointer only; Round 4 record, section 6): `orders/order_reconciler.py` L4088-4089 says alert_watcher relays CRITICAL log lines to Telegram; `scripts/alert_watcher.py` relays sentinel files written by `alerts/critical.py` (L60-67), not log lines. For the topic that owns alerting. Related A11 statements: P1-S085 (the SL-only CRITICAL log without an alert), P3-S020 (the start-up LTP check's outcomes) and P7-S093 (no in-process alert from a log line).
