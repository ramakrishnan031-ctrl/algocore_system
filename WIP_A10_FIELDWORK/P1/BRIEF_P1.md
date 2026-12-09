# A10 PART P1 — ENTRY HANDOFF AND ORDER CONSTRUCTION (writer brief; read tools/BRIEF_COMMON.md first)

## Scope (plan Revision 2, P1; direction Revision 1 questions 1-5 and 8, and 24 for the intent sources you meet)
1. The three entry routes into OrderPlacer.place(): signals/signal_processor.py L1446, L2251, L2553 (A06's file: call
   sites only). For each route: which A06/A07/A08/A09 path reaches it (FCFS, gate resume, retest resume, or what the code
   shows), the exact arguments passed (names, types, source of each value: signal, A09 prices/quantity, strategy config,
   IDs), what the caller does on return, on a False/None/declined result and on each exception. Map each route on its own;
   do not assume they are the same.
2. orders/order_placer.py module level L1-542: imports, constants, resolve_slippage_fraction L251-276,
   validate_slippage_overrides L279-322, _compute_slippage_tolerance L325-361, _slippage_decision L364-390, _ExitRetryParams
   L454-472 (pointer only: exit retry is A11), _FillEntry L479-536 (pointer only: P3 studies it).
3. OrderPlacer.__init__ L562-700 and set_instrument_cache L702-704: every collaborator and setting received, defaults,
   which are optional (None) and what each None disables later in place(). The main.py wiring L3014-3040 and the
   OrderPlacer construction site in main.py (call sites only; A01 owns main.py).
4. OrderPlacer.place() L871-1344 (everything before self._engine.execute at L1345), statement by statement: the signature
   and defaults; every validation and every check that is absent (invalid, incomplete, stale or already-processed input);
   the margin call (_fm.required_margin L971) and the reservation contract as consumed (A09 owns the semantics);
   _om.create_trade L996 and link_signal_trade (call sites, arguments, ordering; P2 studies OrderManager internals); the
   kill-switch checks L1049-1060 and L1320-1344 (A13 owns the kill switch: call and consequence only); the EOD entry
   cut-off L1077-1095; the slippage decision L1100-1195; the price-drift check and top_up_reservation L1200-1260 (call
   site, inputs, outputs and A10's reaction; A09 owns the method); the liquidity check _check_liquidity (body L4066-4151)
   and _fetch_ltp (L4036-4064), _tick_for (L4026-4034), _resolve_trade_sector / _track_sector_dq (L710-755); every call to
   _handle_placement_failure in this range with its reason code (P2 studies the method body). For each: inputs, logic,
   effective value, outputs, state changes, alerts and logs.
5. What values are passed into self._engine.execute at L1345 (the construction result handed to P2): every field, its
   source and transformation (rounding/tick handling done on the A10 side before the call; the adapter's own snap is A04's).
6. Configuration keys read in this range (system_config / strategy YAML / slippage files): key, reader file:line, code
   default or fallback; committed values may be quoted as committed values; production values UNKNOWN / NOT ESTABLISHED.
7. Inherited items: for each of the 140 items in direction Revision 1 section 5 whose subject lies in this scope, record
   the A10-side facts (ID -> statement numbers). Do not reclassify. P5 makes the complete map.

## Output
/home/claude/a10_fieldwork/P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md, numbered statements P1-S001, P1-S002, ...,
each labelled with file:line evidence. Sections: 1 the three routes; 2 module level; 3 construction and wiring; 4 place()
before submission (sub-sections in code order); 5 values handed to the engine; 6 configuration keys; 7 inherited items;
8 UNKNOWNs and points for the AUDIT (no ISSUE/MATCH classification); 9 boundary pointers met (A04, A09, A11, A12, A13).
Save and back up after each section.
