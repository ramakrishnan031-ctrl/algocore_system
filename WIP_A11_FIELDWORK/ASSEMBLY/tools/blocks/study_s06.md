## 6. Structure exits, exit-leg events, exit fills and position close (P4)

Part P4 studies `orders/structure_exit_manager.py` (SEM), the exit-fill dispatch and the exit-leg branches of A10's handlers (FH-02 to FH-04), the exit-fill handler, the close and the OCO sibling cancel (FH-30 to FH-33), and the later exit-leg events, with the handoff to A12 at the point of handoff (evidence file `evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md`, EV-P4).

### 6.1 The structure-exit manager: construction, wiring, reachability

- FACT: main.py reads the S&R and structure-exit switches once at start-up, re-runs the config auditor's group A when the structure exit is on, builds the zone infrastructure only when V2 or the structure exit is on, and builds and starts SEM only `if _struct_exit_on` (P4-S001 to P4-S005, P4-S007); INTERPRETATION: the manager can run with the retest switch off, and a raise after `start()` would leave the callback registered (P4-S006, P4-S008; ledger L1-080).
- FACT and INTERPRETATION: at the committed values `structure_exit_enabled` is false, so neither the zone infrastructure nor SEM is built (P4-S009, P4-S010); the effect-telemetry registry lists the manager as expected absent (P4-S011).
- FACT: the constructor reads six configuration values and range-checks none (P4-S012 to P4-S014; ledger L1-078). `start()` registers the 1-minute close callback, which runs on the candle store's timer thread; the only zone input is the zone cache; the manager does not register with the effect telemetry (P4-S015 to P4-S019; ledger L1-075, L1-061, L1-079, R-45).

### 6.2 The break decision and the structure exit (E17)

- FACT and INTERPRETATION: `on_1m_close` acts on the open LIMIT_TRIPLE intraday trade of the symbol, in OPEN or PARTIAL with a filled quantity, and ignores the rest (P4-S020 to P4-S023).
- FACT: the zone set comes from A08's zone cache; `_select_zone` takes zones of the configured confidence class (committed HIGH) on the trade's side (P4-S024 to P4-S027; ledger L1-071 to L1-074, L1-081, R-45, R-48).
- FACT and INTERPRETATION: a confirmed break needs the close beyond the zone by the buffer and, at the committed settings, a strong close through A08's private `_strong_close`; the manager never reads `is_synthetic` (P4-S028 to P4-S032; ledger L1-077, R-46, L1-059).
- FACT: the exit marks the trade EXITING (with no from-state filter, under A03's terminal-status trigger), marks the resting SL and TGT rows CANCELLED and cancels them at the broker without reading the result, flattens with the broker's MIS quantity at a marketable LIMIT or MARKET price, tracks and inserts the flatten row with leg "EOD", and alerts (P4-S033 to P4-S049; ledger L1-028, L1-029, L1-043, L1-045, L1-011, L1-086, R-10, R-09). INTERPRETATION: after a refused cancel the row says CANCELLED while the leg may be live; the broker quantity is per symbol and product, not per trade (P4-S039, P4-S042, P4-S043). FACT: the manager never writes OrderPlacer's fill map, so INTERPRETATION the comment "so the fill flows through to close the trade" is not borne out within the same process, and `track` precedes the INSERT (P4-S050 to P4-S053). The kill switch's helper as an intent source: P4-M02.

### 6.3 The structure trail of the stop-loss (C10)

- FACT: `_trail_sl` runs from `_process_close` with a debounce per candle; the new stop is the zone band plus the structure buffer, rounded to the tick; nothing ties the structure buffer to the S&R buffer (P4-S054 to P4-S058; ledger L1-014, L1-076).
- FACT and INTERPRETATION: the stop compared with is the database SL row (the oldest by `placed_at`), only-tighten and wrong-side guards apply (P4-S059 to P4-S063; R-07).
- FACT: the limit comes from A09's `calc_sl_limit_price`; the modify sends trigger, limit and symbol; on success only the debounce is set; rounding before and inside the modify (P4-S064 to P4-S069; ledger L1-033; R-15). FACT and INTERPRETATION: the trail writes nothing, so each later candle compares with the stored stop, not the broker stop (P4-S070 to P4-S073). Other non-test callers of `modify_order` are at P4-S074.

### 6.4 The exit-fill dispatcher and the exit-leg branches (FH-02 to FH-04)

- FACT: the order events are constructed only by the order monitor; their subscribers; an exit leg reaches OP's handlers only through `_fill_map` (P4-S075 to P4-S077, P4-M03).
- FACT and INTERPRETATION (FH-02): `_on_order_filled` gets the entry under the lock and dispatches by leg; `get_trade` in `_handle_exit_fill` is the one store call outside a try (P4-S078 to P4-S080, P4-M01).
- FACT and INTERPRETATION (FH-03): the partial-terminated and status-changed branches remove the exit leg's entry and log; the monitor publishes only CANCELLED and FAILED for an exit leg (P4-S081 to P4-S084).
- FACT and INTERPRETATION (FH-04): OM's status handler writes the orders row with no status predicate; an exit leg that filled without a PARTIAL poll is written COMPLETE with the event's quantity; an exit leg that stays PARTIAL is never cancelled by the monitor; empty histories go to the orphan path (P4-S085 to P4-S091; ledger L1-049).

### 6.5 The exit-fill handler and the close (FH-30, FH-31, FH-33)

- FACT: `_handle_exit_fill` removes the entry, maps the leg to the exit reason, reads the trade, and derives product and intent from `_PROTOCOL_TO_PRODUCT` (only "CO" or "MIS") (P4-S092 to P4-S095; ledger L1-007, L1-052, R-51).
- FACT and INTERPRETATION: exit price and quantity are the monitor's (possibly substituted) figures; charges come from a round-trip breakdown that costs a SHORT as a buy at entry and a sell at exit; gross P&L by direction; a 0.0 entry price and a costing failure are at P4-S101, P4-S102 (P4-S096 to P4-S102; ledger L1-048, L2-04 to L2-06, L1-089, R-41).
- FACT and INTERPRETATION (FH-33): `close_trade` closes the trade in one transaction with a compare-and-swap on OPEN, PARTIAL or EXITING; the handler's ValueError branch takes three causes under one WARNING; an exit fill smaller than the trade's quantity closes the whole trade (P4-S103 to P4-S108; ledger L1-028).
- FACT and INTERPRETATION: after the close: the alert only for TGT_HIT and SL_HIT (FH-31), `release_used`, PositionClosed and the managers' unregistration (call side); the handler's writes in order (P4-S109 to P4-S117; ledger L2-07, L1-089).

### 6.6 The OCO sibling cancel (FH-32)

- FACT and INTERPRETATION: `_cancel_oco_siblings` runs after the close and the alert, reads the trade's orders rows, reaches the adapter through private attributes, cancels the non-terminal SL and TGT rows (EXPIRED is not terminal here) with each row's variety, and reads the CancelResult (P4-S118 to P4-S126; ledger L1-092, L1-029, L1-043).

### 6.7 Later exit-leg events: partial, cancelled, rejected, failed, expired (B7)

- INTERPRETATION and FACT: what each later event does to the leg and the trade, and what stays unrecorded (P4-S127 to P4-S134, P4-S127 as corrected); how often any occurred is UNKNOWN / NOT ESTABLISHED (P4-S135; R-16).

### 6.8 Partial versus full exit, the close and the handoff to A12 (G27); status writes (A4 input)

- FACT and INTERPRETATION: the only non-test caller of `close_trade` is OP L2370; a full exit leaves the trade CLOSED with its figures; a partial exit has no representation on the trade (P4-S136 to P4-S138).
- FACT and INTERPRETATION (A12 pointers): the reconciler's stuck-EXITING check is the route that finishes a structure exit; the EOD square-off; what this code hands to A12 at the boundary (P4-S139 to P4-S142).
- FACT: the status writes in execution order (P4-S143, P4-S144); the schema's comment on EXITING names only the kill switch (P4-S146). The refused-cancel write, binding correction BC-02, applied text (P4-S145):

@@BC-02@@

### 6.9 Sequencing and guards against the other exit paths (E18, its own side)

- FACT and INTERPRETATION: the structure exit's guards and what is absent from SEM (no kill-switch, session or EOD read), and what that leaves open (P4-S147 to P4-S150, P4-S150 as corrected); the exit-fill handler's guards, the first fill closing the trade with its leg's reason, the threads, and the trail's lack of a check on a leg being replaced (P4-S151 to P4-S154).

### 6.10 FH-35 as used, and the configuration keys read (H29)

- FACT: `_LEG_TO_EXIT_REASON`, `_PROTOCOL_TO_PRODUCT` and FH-35's other settings where this code uses them; `_TERMINAL_ORDER_STATUSES` is not used; no import in SEM is unused (P4-S155 to P4-S159, P4-S159 as corrected; ledger L1-007, L1-008).
- FACT: the `structure_exit.*` keys, `capital.sl_limit_offset_pct` and the keys read on the way, with code fallbacks and committed values; SEM range-checks none (P4-S160 to P4-S168, P4-S168 as corrected; ledger L1-011, L1-086, L1-078).

### 6.11 Threads, restart, errors and precision (H30 to H32; C11)

- FACT and INTERPRETATION: threads, locks and blocking (P4-S169 to P4-S171); restart: the debounce map is memory only, and after a restart `rehydrate_fill_map` (FH-37, cited) puts every SL, TGT and EOD row into the fill map (P4-S172 to P4-S176; ledger L1-075); errors and the ones that leave a trade open after its exit leg filled (P4-S177 to P4-S179); tick, rounding and invalid values (P4-S180 to P4-S182, P4-S181 as corrected).

### 6.12 Inherited items, M1 records and the M2 pointers (P4 side)

- FACT: P4-S183 and P4-S184 record facts for the items; P4 answers 27 primary items and adds its side of five, eight M1 records first and five added sides, and the M2 pointers A05 HA-03 and A08 FC-16 (section 15; handoffs file).

### 6.13 UNKNOWNs and points for the AUDIT

- P4-S185 (UNKNOWN / NOT ESTABLISHED) and P4-S186 to P4-S188 (points for the AUDIT, P4-S188 as corrected) are carried in sections 17 and 18.

### 6.14 Boundary pointers and scope questions

- P4-S189 to P4-S193 are carried in sections 14 and 19.
