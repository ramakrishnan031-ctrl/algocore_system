## 7. CNC GTT protection (P5)

Part P5 studies `orders/cnc_gtt_placer.py` (CG) and `orders/cnc_gtt_monitor.py` (CGM), FH-08's DELIVERY branch and FH-34 at their callers, and the A19 boundary (evidence file `evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md`, EV-P5).

### 7.1 Construction, wiring, reachability and selection of the GTT route (F22)

- FACT: main.py builds the placer once with no enclosing condition and hydrates its cache from the store right after; the placer's own `delivery_enabled` is read nowhere (P5-S001 to P5-S004). The monitor is built with a market-hours function and is called only by A12's reconciler, on its poll cycle (P5-S005 to P5-S007); INTERPRETATION: its cadence at the committed configuration (P5-S008).
- FACT: the one test that sends protection to the GTT route is FEE's `intent == "DELIVERY" and self._cnc_gtt is not None`; `delivery_enabled` is true as committed; three committed strategy files declare DELIVERY; a DELIVERY trade's protocol is the placer default (P5-S009 to P5-S012, P5-M01). INTERPRETATION: the GTT route is reachable at the committed configuration (P5-S013).
- FACT (B6, B8): the first GTT placement is triggered by the entry fill; the placer treats a returned GTT id as protection, recorded in `gtt_state` and the trades verdict (P5-S014, P5-S015; guards on the fill path before the FEE call, P5-M02).

### 7.2 The placer: prices, validation, broker calls, result, cache and durable state

- FACT: `place_for_fill` takes the tick from `_safe_tick`, rounds triggers to the nearest tick and computes limits with A09's `calc_gtt_limit_price`; it checks none of the computed prices (P5-S016 to P5-S020).
- FACT and INTERPRETATION: a fresh LTP is mandatory, and the distance validation ("C8") admits only the LONG layout, so a SHORT entry fails it (P5-S021 to P5-S023).
- FACT: under its lock the placer reads the cache to choose place or modify, calls A04's `place_gtt` or `modify_gtt` outside the lock, then caches the returned id and persists the state; it has no try of its own, and its exception paths are listed at P5-S027 (P5-S024 to P5-S027).
- FACT and INTERPRETATION: `_persist_state` writes `gtt_state` through A03's methods and drops a failure after an ERROR log; a non-integer id cannot be stored in the INTEGER key; the lock covers the cache only (P5-S028 to P5-S031).

### 7.3 The hand-back to A10's code: FH-08's DELIVERY branch and FH-34

- FACT: FEE's DELIVERY branch calls `place_for_fill` and returns an `is_gtt` result; FEE has no try; its callers are OP's fill path, the CO path and the exit retry (P5-S032 to P5-S035).
- FACT and INTERPRETATION: each caller's handling of an `is_gtt` result and of an exception, including how the placer's own exceptions are classified (P5-S036 to P5-S039, P5-S039 as corrected at E4, Round 6 record, section 2).
- FACT and INTERPRETATION (FH-34): `_finalize_cnc_gtt` logs and records the verdict, and inserts no orders row, adds no fill-map entry and tracks nothing, so the later paths see no exit legs (P5-S040 to P5-S042).

### 7.4 The monitor: each reconcile pass (F21, F23, F24)

- FACT: one pass, in execution order, with no try around its steps or per row (P5-S043 to P5-S045).
- FACT and INTERPRETATION: `_gather` reads GTTs, holdings and positions; the held figure is the account's whole quantity of the symbol (P5-S046 to P5-S049).
- FACT and INTERPRETATION (F23): a row is matched with the broker GTT by id only; a changed GTT at the broker is not seen (P5-S050, P5-S051).
- FACT (F21, F24): every outcome of `_handle_row`: needs-review, triggered (finalize), healthy, quantity mismatch, nothing held, recreate, and the fall-through (P5-S052 to P5-S058); the statuses the code names (P5-S059); INTERPRETATION: empty broker answers through the ladder (P5-S060, as corrected); more than one ACTIVE row soft-kills (P5-S061).

### 7.5 The GTT exit finalization

- FACT and INTERPRETATION: `_finalize_gtt_exit` closes the trade first with a status gate, reads back inputs, resolves the exit price from the broker's trades by symbol (ignoring order id, quantity and time), computes costs only with a positive entry and quantity, releases capital, writes the financials, publishes PositionClosed, writes the closing row states and alerts; the commit order and what a stop leaves are at P5-S071 (P5-S062 to P5-S071; ledger L1-022).

### 7.6 Recreate, re-protect, pre-open queue, adoption, sweep and cap, soft kill

- FACT and INTERPRETATION: re-protect alerts; `_recreate` writes the old row's status before the new GTT is placed (ledger L1-023); the quantity recreated is the account's (P5-S072 to P5-S075). The pre-open queue is memory only (P5-S076, P5-S077).
- FACT and INTERPRETATION: adoption of orphan GTTs binds by symbol only; the payload-shape reads are unguarded (P5-S078 to P5-S082, P5-M03). The orphan sweep and the 50-GTT cap work from the rows read before the ladder (P5-S083, P5-S084). Deletion, quantity mismatch, soft kill, alerts and forensic logs (P5-S085 to P5-S089).

### 7.7 Guards and status writes (A4 input)

- FACT and INTERPRETATION: every `gtt_state` write by A11 code with its predicate (P5-S090); the trades writes on the GTT route, with predicates (P5-S091, as corrected at E4: Round 6 record, section 4, H5-4); a late or repeated call can overwrite (P5-S092; ledger L1-025); the `needs_review` latch has no clearing caller (P5-S093; ledger L1-024); the code-defined states (P5-S094); the guards between paths acting on one trade's GTT (P5-S095).

### 7.8 Tracking and restart (A3, H31, P5 side)

- FACT and INTERPRETATION: what associates a trade with its GTT (P5-S096); boot hydration and the start-up order (P5-S097, P5-S098); what a restart loses and the restart cases (P5-S099, P5-S100); what the restart path does not re-verify (P5-S101); the start-up reconcile runs synchronously on the main thread (P5-M04).

### 7.9 Configuration keys read (H29)

- FACT: the keys that reach P5 code at their readers, with production values UNKNOWN / NOT ESTABLISHED; no other configuration reads; fixed values in code (P5-S102 to P5-S104).

### 7.10 Threads, locks, errors and precision (H30, H32, C11)

- FACT: the threads that run P5 code, the locks and the blocking calls (P5-S105 to P5-S107, P5-M05); every except clause and unguarded call, and what is lost (P5-S108 to P5-S110); rounding, invalid values and float comparisons (P5-S111 to P5-S113).

### 7.11 The A19 boundary (F25)

- FACT: what `scripts/t2_cnc_gtt_realtest.py` (an A19 file, index L371) constructs and calls in A11 code, mapped only and not run; the store use from A11's side (P5-S114, P5-S115; ledger L1-032). HISTORICAL: the script's own framing (P5-S116).

### 7.12 Inherited items, M1 records and the M2 pointer (P5 side)

- FACT: P5 answers 20 primary L1 items and the added side of L1-040, ten M1 records and the M2 pointer A04 CL-10; the L1-046 answer is completed at check (section 15; handoffs file).

### 7.13 UNKNOWNs and points for the AUDIT

- P5-S117 (UNKNOWN / NOT ESTABLISHED) and P5-S118 (points for the AUDIT) are carried in sections 17 and 18.

### 7.14 Boundary pointers and scope questions

- P5-S119 to P5-S123 are carried in sections 14 and 19 (P5-S121 as corrected at E4: Round 6 record, section 2).
