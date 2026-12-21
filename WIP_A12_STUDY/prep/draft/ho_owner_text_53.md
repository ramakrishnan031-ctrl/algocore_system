| # | Topic | Record | Heading (short) | A12 named for | A12 side | Disp. |
|---|---|---|---|---|---|---|
| 1 | A01 | (no ID) | 12. Coverage gaps | section 12: the MIS and EOD pollers; what the second reconcile can change | EM-S013, EM-S038, RC-S003, RC-S006 | R |
| 2 | A02 | L-18 | UNKNOWN: whether `5f75c9b` and the 03-Sep MIS values were ever in … | the consumers of the MIS values | EM-S001, EM-S008, EM-S009 | R |
| 3 | A02 | K-15 | 33 notifier call sites ignore the YAML alert settings | a caller of the notifier | EM-S032, EM-S033, SN-S033, SN-S051 | A |
| 4 | A02 | K-32 | `broker_limits.yaml`: the 429 sequence and the connect timeout are … | a script owner | SN-S010, SN-S040, SN-S052 | A |
| 5 | A03 | H-04 | "Immutable" and "Append-only" tables are updated and deleted by their … | the end-of-day clean-up | SN-S022, SN-S023 | A |
| 6 | A03 | H-09 | The terminal-state trigger covers status UPDATEs only, while its … | the transitions | RC-S013, RC-S038 | A |
| 7 | A03 | H-11 | Time stamps are stored in five forms against the header's single … | a reader and writer of time stamps | SN-S013, SN-S024 | A |
| 8 | A03 | P-03 | `set_trade_closure_axes`: a row guard is described, a per-column … | CHECK1 and the backfill script | RC-S017, SN-S070 | R |
| 9 | A03 | P-04 | UNKNOWN: `record_manual_close_financials` stamps `updated_at` with a … | CHECK1 | RC-S018 | R |
| 10 | A03 | P-09 | ENTRY-leg multiplicity: the sources disagree and the methods resolve … | a consumer of the ENTRY join | RC-S015, RC-S019 | A |
| 11 | A03 | P-10 | Docstrings and comments of the range that differ from the code | the CHECK1 log text | RC-S013 | A |
| 12 | A03 | Q-03 | `system_events` vocabulary: two required types are never written, two … | recovery (event types) | EM-S064 | A |
| 13 | A03 | Q-09 | Status setters without a from-state predicate or a match check (GTT, … | the order reconciliation status (CHECK9) | RC-S047, RC-S048 | A |
| 14 | A03 | Q-22 | Eight methods without a non-test caller, two of them with docstrings … | the reconciliation readers | SN-S056, SN-S059 | A |
| 15 | A03 | R-01 | OrderManager is documented as the owner of all `trades` and `orders` … | its raw writers | RC-S013, RC-S038, EM-S062, SN-S021 | A |
| 16 | A03 | R-12 | `DATE()` on IST-offset text in the runtime raw SQL yields the UTC date | owner (EOD `_human_order_symbols_for_date`) | EM-S063 | A |
| 17 | A03 | U-04 | `eod_cleanup.py` step 2: the dry-run count uses a wider predicate … | owner of the script | SN-S021 | R |
| 18 | A03 | U-07 | `eod_cleanup.py` step 2 stamps `orders.updated_at` with host-local … | owner of the script | SN-S024 | R |
| 19 | A03 | U-08 | `eod_cleanup.py` step 4: the capital-safety guard covers `trades` only | the prune rule | SN-S023 | R |
| 20 | A03 | U-09 | `eod_cleanup.py`: retention and date inputs are not validated before … | owner | SN-S023 | A |
| 21 | A03 | U-10 | `eod_cleanup.py`: the docstring and a comment describe a 7-day prune … | owner | SN-S023 | R |
| 22 | A03 | U-17 | Dry runs documented as writing nothing to the database record a … | a script owner | SN-S004 | A |
| 23 | A03 | U-18 | Other dry runs also record heartbeats | a script owner | SN-S004 | A |
| 24 | A03 | G-12 | Other final files written in place: candle CSV, W8 receipt, cron job … | the W8 receipt | SN-S071 | R |
| 25 | A03 | G-23 | Host-clock dates in file names and marker checks, against the single … | a writer of dated file names | SN-S071 | A |
| 26 | A03 | G-29 | UNKNOWN: retention of `data_store/` script families with no clean-up | a script family with no clean-up | SN-S071 | A |
| 27 | A04 | AU-05 | Eight scripts read the token file themselves, outside `load_token` … | a script owner; none of the eight scripts is A12's | SN-S010 | C |
| 28 | A04 | RD-35 | The `get_open_orders` docstring states CHECK 6's purpose as the … | CHECK 6 | RC-S044 | R |
| 29 | A04 | CS-03 | The callers answer the same adapter exception classes in different … | its exception handlers | RC-S005, RC-S008, RC-S010, EM-S017 | A |
| 30 | A04 | MO-24 | EXPIRED: OM1 says the monitor handles it, and the state machine and … | its set of final statuses | RC-S014, RC-S067 | R |
| 31 | A04 | PR-05 | The resolver's reverse lookup (PR5, "used by order_reconciler") has … | the reconciler's use | RC-S015 | R |
| 32 | A04 | PR-08 | One order, two resolutions: the adapter resolves the coerced intent … | the reconciler's exit rows | RC-S036, RC-S050 | A |
| 33 | A04 | PR-14 | UNKNOWN: what a successful CO bracket cancel establishes about the … | a caller of the CO cancel | EM-S053, EM-S054 | A |
| 34 | A07 | EG-05 | Rehydration restores every `gate_state` row whatever its signal's … | the unwired clear (EG-02) | EM-S036, EM-S041 | R |
| 35 | A08 | RT-21 | Runtime facts of the V2 retest path that do not survive: whether the … | point (8): the EOD fire and parked candidates (runtime) | EM-S041 | A |
| 36 | A09 | PD-04 | `calc_sl_limit_price`'s "Always > 0 for a positive trigger" fails for … | a caller of the helpers | RC-S055 | A |
| 37 | A09 | RE-11 | The "active" set's exclusions at the A09 checks (A03 P-07's and … | routes that leave PENDING and UNKNOWN_IN_FLIGHT trades | RC-S044, RC-S064 | A |
| 38 | A09 | (no ID) | 8.1 Scope and method | section 8.1: A12 code read at the interface; the recovery wiring | RC-S064 | C |
| 39 | A09 | LR-02 | The seed and the 09:15 sync accept any broker figure: no guard for a … | G3's zero guard | RC-S059 | A |
| 40 | A09 | LR-15 | The event's payload and the handler's use of it: the three escalating … | the reconciler's publishers | RC-S043 | R |
| 41 | A11 | RQ-04 | The TGT-retry flag writes have no status predicate and move … | the stuck-EXITING reader | RC-S026 to RC-S028 | R |
| 42 | A11 | RQ-50 | After an accepted emergency order, a failure in the persist, … | stuck-EXITING recovery and CHECK1 | RC-S011, RC-S026 | A |
| 43 | A11 | XF-38 | Runtime facts of the structure-exit and exit-fill paths that static … | runtime facts on its side | — | A |
| 44 | A11 | GT-06 | No lock is shared by the fill path, the exit retry, the monitor and … | the reconciler's thread and lock | RC-S005, RC-S070 | A |
| 45 | A11 | GT-14 | The GTT close's exit price is the last same-symbol, same-side fill of … | CHECK1's exit-price resolution | RC-S016 | R |
| 46 | A11 | GT-17 | The GTT route writes neither closure axis although the closure … | closure classification, the contract's writer | RC-S017, RC-S024, INV-S022 | A |
| 47 | A11 | GT-23 | Adoption binds a broker GTT to a trade by symbol, as designed, but … | the prepass's call site | RC-S006 | R |
| 48 | A11 | GT-25 | An exception inside a monitor pass abandons the remaining rows and … | the callers' handling | RC-S006, RC-S008 | A |
| 49 | A11 | SH-05 | A failed close keeps the inning "for reconciler recovery", which no … | the reconciler named in a text; no innings code | — | C |
| 50 | A11 | LC-02 | No per-trade lock or in-flight exit marker is shared by the A11 exit … | G5b and the reconciler | RC-S052 to RC-S056, RC-S070 | A |
| 51 | A11 | LC-03 | On every A11 placement the broker call precedes the local record, so … | the reconciler's orphan handling | RC-S030 to RC-S034 | A |
| 52 | A11 | LC-06 | The shutdown routine stops the A11 managers and the reconciler before … | its workers at shutdown | — | A |
| 53 | A11 | LC-08 | The final handlers of the A11 escaping-exception routes write log … | ORC's comment on relayed CRITICAL lines | — | A |
