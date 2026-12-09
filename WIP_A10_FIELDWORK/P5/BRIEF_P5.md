# A10 PART P5 — BOUNDARY MAP, CONFIGURATION, CONCURRENCY, RECOVERY AND INHERITED ITEMS (writer brief; read
# tools/BRIEF_COMMON.md first)

## Scope (plan Revision 2, P5; direction Revision 1 questions 20, 23, 24 and the leads of section 5)
Read first: P1 and P2 drafts and CHECK files (P1/, P2/). P3 is written at the same time as you; do not wait for it.
1. A11 handoff map (pointers and boundary facts only; no A11 investigation): the call chain entry-fill handler ->
   _place_limit_triple_exits / _place_co_tgt_exit -> FullEntryEngine.place_deferred_exits -> protocol place_exits;
   CoPlusTgtProtocol.place_exits; LimitTripleProtocol.place_exits and place_tgt_only; place_deferred_tgt_only;
   OrderPlacer._persist_sl_only_protected, _verify_exits_placed, _exit_price_mismatch, _explained_by_clamp,
   retry_tgt_for_trade, _handle_exit_fill, _format_exit_alert, _finalize_cnc_gtt, the exit-retry machinery
   (_ExitRetryParams, _add_to_exit_retry, _on_ltp_tick_for_retry, _retry_limit_triple_exits, _is_ltp_validation_error),
   _fire_hard_kill_for_unprotected_position, _mark_trade_exiting, _cancel_trade_resting_exits, _emergency_market_exit,
   _cancel_oco_siblings; OrderManager.record_exits_verification and close_trade. For each: file, lines, caller(s), the
   A11 index item it serves, one line on what it does (from its name/docstring, labelled as such). The one-argument call
   at order_placer.py L3267 (P2-S079) is a pointer. The clamp_exit_into_band and fill-time calc_tgt_price calls are
   EXCLUDED from this round (plan section 3a): list them with "EXCLUDED (P3 carve-out addendum)" and nothing more.
2. A12 handoff map: any square-off or reconciliation work in the A10 files (for example the timeout-recovery list read by
   orders/order_reconciler.py L4179; anything on the EOD/MIS path), pointers only.
3. Configuration consumed by the A10 files: one consolidated table (key, file:line of each reader, code default or
   fallback, committed value with its file:line, whether main.py wiring passes it). Use P1 section 6 and P2 section 9 and
   their checks; add order_manager.py and the protocol/engine files. Production values UNKNOWN / NOT ESTABLISHED.
4. Concurrency across the A10 files: every lock (name, file:line, what it guards), every thread or callback context that
   enters A10 code (signal workers into place(), event-bus delivery into the handlers, monitor threads, LTP-tick retry
   callbacks as A11 pointers), and the ordering assumptions the code states. Where two contexts can touch the same trade,
   fill-map entry or reservation, record the code facts; runtime interleaving UNKNOWN / NOT ESTABLISHED.
5. Restart recovery (entry side): what is rebuilt at start (rehydrate_fill_map, main.py L3955; timeout-recovery list),
   from which rows, and what entry-stage state cannot be recovered; evidence absent.
6. The complete inherited-item map: all 140 items of direction Revision 1 section 5, one row each: ID | owner topic |
   A10 part that holds its A10 side (P1, P2, P3, P5, or "P3 carve-out addendum") | statements already written (P1/P2 drafts and checks,
   including the checkers' mapping corrections) | for items in P5's own scope, the A10-side facts. Do not reclassify any
   item. Verify the total is 140 with no duplicates.
7. The A10 leads of direction section 5: say where each is answered (part and statements) or that it remains open.
8. Intent sources for the AUDIT (question 24): an inventory of documents, configuration files, legacy technical records,
   module docstrings and comments, alert/log texts and earlier approved records that state intended A10 behaviour, with
   file:line; no comparison yet.
9. UNKNOWNs and points for the AUDIT (no ISSUE/MATCH).
File: /home/claude/a10_fieldwork/P5/A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md, statements P5-S001, ...
