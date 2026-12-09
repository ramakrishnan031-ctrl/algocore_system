# A10 PART P2 — ENTRY PROTOCOLS, ENGINES AND BROKER SUBMISSION (writer brief; read tools/BRIEF_COMMON.md first)

## Scope (plan Revision 2, P2; direction Revision 1 questions 6, 7, 11, 15, 19, 21, 22, and 24 for intent sources met)
1. orders/entry_engine.py (119 lines): EntryResult (all fields, __post_init__) and EntryEngine (the abstract contract).
2. orders/full_entry_engine.py: __init__ L56-70 and execute L72-119 (protocol selection: how CO or LIMIT is chosen, which
   input decides it, what happens when the strategy omits order_protocol or gives an unsupported value; is the strategy
   field order_protocol read anywhere outside tests? use git grep with the exclusions). place_deferred_exits and
   place_deferred_tgt_only: pointer only (A11, Q1 (b)).
3. orders/order_protocol_co.py: _exit_side, CoPlusTgtProtocol.__init__ and execute L91-165 (the ENTRY CO order: every
   field passed to adapter.place_order at L123, prices, trigger, variety, product, order type, tag, quantity; the return
   value and every exception path; what EntryResult it returns). place_exits L169-255: pointer only (A11).
4. orders/order_protocol_limit.py: ExitLegsResult / TgtOnlyResult (pointer only), LimitTripleProtocol.__init__, execute
   L171-248 (the ENTRY LIMIT order: every field passed at L211; return and exceptions), _circuit_limits L252-268 as far as
   execute uses it. place_exits L270-525 and place_tgt_only L527-622: pointers only (A11).
5. OrderPlacer.place() L1345-1763 (from self._engine.execute on): the call and its arguments; the handling of every
   result (success, declined, partial, error statuses) and every exception class caught or let through (L1345-1525);
   _persist_entry_orders (call L1525; body L4637-4706) and its failure route including kill_switch.hard_kill
   (L1526-1560; A13 call and consequence only); the order_monitor.track calls L1578-1700 (A04 owns order_monitor: call,
   arguments, failure handling only); the order-placed alert and logs; the final return value of place() on each route.
6. OrderPlacer._handle_placement_failure L4391-4466 in full (what it changes: trade status, reservation release call,
   alerts, cancels; its callers' reason codes are listed by P1 and by you for L1345-1763) and _cancel_broker_orders /
   _resolve_adapter (L4568-4635) as far as the entry-failure route uses them; _cancel_oco_siblings (L4468-4566): say
   whether the entry route reaches it; if it is exit-only, pointer only (A11).
7. orders/order_manager.py: OrderInsertSpec, OrderManager.__init__, create_trade L175-270, insert_order L289-337,
   insert_orders_atomic L339-391: SQL statements, columns written, statuses set, transaction boundaries, exceptions
   (A03 owns the schema: name tables/columns only), and the order of local writes against the broker call (can a broker
   order exist without a local row, or a local row claim submission without a broker call? record the code paths; runtime
   occurrence UNKNOWN / NOT ESTABLISHED).
8. The adapter calls: for each entry place_order call (order_protocol_co.py L123, order_protocol_limit.py L211, and
   order_placer.py L3929 if it is an entry path; check its enclosing method first: if exit-only, pointer to A11), record
   the arguments and the return/exception contract A10 relies on, citing broker/zerodha_adapter.py place_order L494 by
   signature, docstring and raised exceptions only (A04 owns the implementation). Retries: can any A10 path submit the same
   entry twice? Record the code facts; runtime UNKNOWN.
9. Configuration keys read in scope (key, reader file:line, code default). Inherited items in scope from direction
   Revision 1 section 5 (ID -> statement numbers; no reclassification; P5 makes the complete map).

## Output
/home/claude/a10_fieldwork/P2/A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md, numbered statements P2-S001, ..., each
labelled with file:line evidence. Sections: 1 EntryResult/EntryEngine; 2 protocol selection; 3 CO entry; 4 LIMIT entry;
5 place() from submission on; 6 placement failure and cancels; 7 OrderManager writes; 8 adapter contract and duplicate
submission; 9 configuration keys; 10 inherited items; 11 UNKNOWNs and points for the AUDIT (no ISSUE/MATCH); 12 boundary
pointers met (A04, A09, A11, A12, A13). Save and back up after each section.
