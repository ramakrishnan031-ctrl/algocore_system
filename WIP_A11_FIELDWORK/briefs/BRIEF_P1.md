# A11 PART P1 — HANDOFF RECEIPT AND FIRST PROTECTION (writer brief; read briefs/BRIEF_COMMON.md first)

Plan Revision 1, section D, part P1: about 1,420 lines, all in A10-owned files (the files stay A10's). Abbreviations:
OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; CO orders/order_protocol_co.py;
LIM orders/order_protocol_limit.py. Line ranges are at the baseline; confirm each one before relying on it.

## Scope
1. The handoff receipt (row FH-01; questions A1 and A2). The six protective calls on the receiving side: OP L1882 and
   L1890 (the partial-terminated handler), L2072 and L2080 (the status-change fallback), L2157 and L2165
   (_handle_entry_fill, L2089). For each call: the triggering event and the caller chain that brings the filled entry
   there; the arguments (trade_id, fill_entry, qty_filled, avg_fill_price, reason) and the source of each value; which
   method is called for which protocol (CO_PLUS_TGT, LIMIT_TRIPLE and any other the code shows; the DELIVERY route only
   as far as its handoff into FEE's DELIVERY branch, which is P5's); the identity and status of the trade at that
   moment; the guards, deduplication and ownership checks made before protection starts, and the ones absent; what is
   done with the return value (prove A10's "return values unread" again). Leads: A10 P5-S001 to P5-S005.
2. The manager registrations after the handoff (row FH-05, the call side; questions A2 and A3): BreakevenManager
   OP L2172-L2199 and SmartTgtManager OP L2201-L2240: the conditions (for example the CO_PLUS_TGT gate), the arguments,
   the order relative to the protective placement, and what happens when a registration fails. The managers' own side
   is P3's.
3. The first protective placement (questions B5, B6 and B7 for the first placement), one sub-section per function, in
   call order:
   - OP._place_limit_triple_exits L2825-L3126 (FH-06) and OP._place_co_tgt_exit L3128-L3328 (FH-07);
   - FEE.place_deferred_exits L121-L211, except its DELIVERY branch L150-L175 (FH-08; P5 studies that branch: record
     here only when it is taken and what it hands on);
   - CO.place_exits L169-L255 with CO._exit_side L61-L62 (FH-09);
   - LIM.place_exits L270-L525 with its nested _partial_sl_only (L433) and LIM._exit_side L135-L137 (FH-10);
   - LIM.ExitLegsResult L74-L109 (FH-11, P1 side); LIM._circuit_limits L252-L268 at its caller L319 (FH-12, P1 side).
   For each: inputs and their sources; the values consumed (A09's values at the carve-out calls are CITED ONLY, row
   FH-36: LIM L324 and L346, OP L2872 and L3166, with OP._resolve_fill_rr L4153-L4178 at OP L2877 and L3171: the call
   site, the inputs, the returned value and its use); the protocol and adapter calls (A04 owns the adapter: the call,
   the arguments and the return or exception contract relied on); order types, products, quantities, prices, trigger
   prices, tags and IDs; validation present and absent; returned results; state updates in memory and in the database,
   in order, with predicates; alerts and logs; every exception path; partial fills, delayed acknowledgements, missing
   or duplicate orders and rejected or cancelled legs as far as this code handles them at the first placement (the
   later failure handling and retries are P2's; later exit-leg events are P4's).
4. What proves protection and where it is recorded (question B8): OP._persist_sl_only_protected L2554-L2658 (FH-13);
   OP._verify_exits_placed L4213-L4385 at its callers L3120 and L3322 (FH-14, P1 side; the caller L3763 is P2's);
   OP._exit_price_mismatch L4182-L4193 and OP._explained_by_clamp L4195-L4211 (FH-15); OM.record_exits_verification
   L272-L287 (FH-16). Say what the code treats as "protected", what it writes where, and what it cannot establish
   (UNKNOWN / NOT ESTABLISHED where a runtime fact would be needed).
5. Cancels at the first protection: OP._cancel_broker_orders L4576-L4635 at its calls L2608, L3038 and L3267 (FH-17,
   P1 side; the calls L2753, L2776, L3698 and L3856 are P2's; the call L4442 stays A10's).
6. Tracking after the first protection (question A3, the receipt side): the maps, rows and registrations that associate
   the position with its protective orders once they are placed. The restart side (FH-37) is P7's.
7. Row FH-35 where this code uses it: _LEG_TO_EXIT_REASON OP L415-L419, _PROTOCOL_TO_PRODUCT OP L425-L428,
   _TERMINAL_ORDER_STATUSES OP L435-L437, the smart_tgt_manager and its config, the breakeven_manager,
   emergency_exit_buffer_pct.
8. CITED ONLY (point to them; do not study them again): FH-36 (item 3 above) and FH-38: OP.place L1563-L1731
   (including its SL and TGT blocks L1623-L1650 and L1652-L1675, which run only when the protocol returns their ids),
   OP._persist_entry_orders L4677-L4701, LIM.execute L239-L248, CO.execute L123-L133 and L156-L165 (leads: A10
   P2-S060, P2-S063, P2-S064, P2-S086, P2-S008, P2-S030, P2-S042, P2-S027, P2-S032; inputs/A10_FILES_SWEEP_NOTE). Where
   your answer to A3 or B5 relies on one of their facts (for example, that the entry protocols return empty SL and TGT
   ids), prove that one fact from the cited lines.
9. Questions for this code: A1, A2, A3 (the receipt side), B5, B6, B7 (the first placement), B8; C11 and H29 to H34 for
   this code.

## Inherited items (ledger; answer each item's "A11 receiving-side question")
- Primary (7): L1-091 A10 AS-01 [P1, P3]; L1-092 A10 AS-09 [P1, P4]; L1-093 A10 AS-11 [P1]; L1-095 A10 AL-08 [P1];
  L1-097 A10 AL-15 [P1, P2]; L1-098 A10 AL-18 [P1]; L1-099 A10 AL-20 [P1, P2].
- M1 records, P1's added side only (ledger section 7; another part answers first): R-15 A09 PD-04 (P3 first);
  R-49 A09 PD-19 (P5 first; P1 cites the carve-out calls); R-52 A10 AX-04 (P3 first); R-53 A10 AX-07 (P3 first).

## Output
/home/user/a11_fieldwork/P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md, with numbered statements P1-S001,
P1-S002 ..., each labelled and with file:line evidence. Sections:
1 the handoff receipt (the six calls; A1, A2);
2 the manager registrations (the call side);
3 the first protective placement (sub-sections per function, in call order);
4 proof of protection: persistence and verification (B8);
5 cancels at the first protection (FH-17, P1 side);
6 tracking after the first protection (A3, the receipt side);
7 FH-35 as used, and the configuration keys read (H29: key, reader file:line, code default or fallback, committed
  value where quoted, production value UNKNOWN / NOT ESTABLISHED);
8 locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11);
9 the cited-only rows FH-36 and FH-38 (pointers; any fact relied on, proved);
10 inherited items and M1 records (ID -> statements);
11 UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification);
12 boundary pointers met (A03, A04, A09, A10, A12, A13; and P2 to P7 inside A11) and scope questions.
Save, log and back up after every section and sub-section, and at least every 15 minutes.
