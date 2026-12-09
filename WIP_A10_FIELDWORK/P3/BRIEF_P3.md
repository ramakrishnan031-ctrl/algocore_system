# A10 PART P3 — ACKNOWLEDGEMENT, FILL AND THE ENTRY LIFECYCLE (writer brief; read tools/BRIEF_COMMON.md first)

## Scope (plan Revision 2, P3; direction Revision 1 questions 9, 10, 12, 13, 14, 16, 17, 18, 20, 23; 24 for sources met)
Read first, as context only: P1 and P2 drafts and their CHECK files (P1/, P2/), so you do not repeat their facts.
1. orders/order_placer.py: _FillEntry L479-536 (every field; how `leg` routes events); OrderPlacer event subscriptions
   L690-700 (which events, which bus, which thread delivers them, as far as the code shows; A01/A03 own the bus: interface
   only); rehydrate_fill_map L773-839 and its main.py call L3955 (call site only); get_timeout_recovery_trades /
   remove_from_timeout_recovery L757-771 (entry side; the reconciler's read at orders/order_reconciler.py L4179 is A12's:
   pointer only).
2. Entry-side handling of broker events: _on_order_filled L1767-1786 (routing; _handle_exit_fill is A11: pointer);
   _on_order_partially_terminated L1788-1912 (entry side: partial fill, commit_to_used L1849 call and result handling,
   record_entry_fill, trade state); _on_order_status_changed L1914-2087 (entry side: REJECTED, CANCELLED, other statuses,
   release L1991, commit_to_used L2040, state changes, alerts); _handle_entry_fill L2089-2239 (commit_to_used L2118, its
   failure and hard-kill path as a call and consequence, record_entry_fill, the instrument lookup, register_trade calls to
   the breakeven and smart-target managers L2184, L2222 as handoff points).
   For every status: what A10 represents and persists (orders row, trades row, fill map, monitor), the source of truth at
   that stage, duplicate or repeated events, concurrent events, and what is lost on restart.
3. The protective-placement handoff ONLY (Q1 (b)): the calls into _place_limit_triple_exits / _place_co_tgt_exit at
   L1882/L1890, L2072/L2080, L2157/L2165: the condition that triggers each call, the arguments and state passed, and what
   the A10 handler does before and after (including on an exception). Do NOT study inside those methods.
4. EXCLUDED FROM THIS ROUND — DO NOT STUDY, WRITE UP OR INFER (Rama's decision (B), 09-Dec-2026; the carve-out of plan
   section 3a is added later as a separate addendum):
   the clamp_exit_into_band calls (order_protocol_limit.py L324, L346, L560) and the fill-time calc_tgt_price calls
   (order_placer.py L2872, L3166, L3565, L2715). List them as call sites only in section 8 with "EXCLUDED (carve-out addendum later)". _compute_tgt L4387-4389 is P1's.
5. B1 (D-48): broker/order_monitor.py cancels unfilled ENTRY orders (around L535-560 and further cancel calls L831, L922,
   L960, L1107, L1192). For each cancel route, identify only: whether it concerns an entry order, the trigger as relevant to
   the entry flow (for example a timeout or shutdown), the event or status that reaches A10 afterwards, the resulting
   order and trade-record states, and the capital release or reservation consequence through A10's handlers. A04 keeps the
   monitor's broker mechanics: do not study them.
6. orders/order_manager.py: _on_order_status_changed L148-171, record_entry_fill L393-432, _compute_and_store_latency
   L434-506, update_trade_status L709-716, link_signal_trade L718-724, update_order_status L726-752, get_trade,
   get_orders_for_trade: SQL, columns, statuses, transactions, exceptions (A03 owns the schema: names only).
   record_exits_verification and close_trade: pointers only (A11).
7. Correlation: how order events are matched to the trade/signal/reservation (order id, tag, trade_id, fill-map key);
   stability across retries and partial fills; what happens to an event with no matching entry.
8. Output sections: 1 fill map and subscriptions; 2 partial fills; 3 status changes; 4 full fill; 5 protective-placement
   handoff points; 6 B1 entry cancels; 7 OrderManager entry-lifecycle writes; 8 correlation and EXCLUDED call sites; 9 restart
   and recovery (entry side); 10 configuration keys read; 11 inherited items in scope (from direction Revision 1 section 5;
   see P1 draft section 7.3 for the 83 items outside P1); 12 UNKNOWNs and points for the AUDIT; 13 boundary pointers
   (A04, A09, A11, A12, A13).
File: /home/claude/a10_fieldwork/P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md, statements P3-S001, ...
