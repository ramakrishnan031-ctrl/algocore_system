# A19 manifest: findings and tests chosen for the twelve areas (Decision D-80, A2)

**Status:** fixed on 27-Dec-2026, 19:01 IST, before the text of any selected unit test was read. Baseline `970aabf3`; registers and approved records at `55ceb355`.
**Read before this date:** `run_tests.py`, `requirements-dev.txt`, both `conftest.py`, `sim_kite.py`. Of the unit tests only the inventory's facts were known: file, test name, line, marks, counts, and which files hold a given name (text search that prints file names only).

**How it was made.** `manifest.py` prints it from the inventory and the Audit Findings Register; the choices stand in that program.
1. KNOWN DEFECT: every finding of an area to which section 10 of its approved record gives the label, or holds it as contested. 43 are given and 56 contested; 69 of the 99 lie in the twelve areas and 30 outside.
2. ISSUE: rows that are ISSUE, not labelled KNOWN DEFECT and not marked minor or latent (886 of the register's 1,569 ISSUE rows). A word filter brought up 255 of them; the titles of the other 631 were read as well. The ground [1] to [5] was then set from the finding, its "actual" text and its recorded impact. Many records of A01 to A10 say "not established" for the impact because no runtime evidence survives; there the ground is Claude's reading of what the finding itself says can happen (INTERPRETATION).
3. Order inside an area: ground first, then the register's order; the first five are taken. Where the same behaviour stands in two records, one is taken and the other named.
4. Tests: files that name the production part or the behaviour of a finding. Of a large file only the named test functions and the helpers they use are read; the other tests of that file count as listed, not read.
5. A test added later is marked as added, with the reason, in the reading ledger.
**Grounds:** [1] a real order can be sent, repeated, missed or wrongly cancelled; [2] a position can stand without its protection; [3] a capital or risk limit or the kill switch can be passed by; [4] the system's record of money or positions can differ from the broker's; [5] one of these can happen without an alert.
**Totals:** 96 unit-test files (66 whole, 30 in part), 1,192 test functions; 55 ISSUE findings.

## Area 1. Order placement and order states

**KNOWN DEFECT, given (provisional):**
- A03 R-04: The EventBus order-status writer overwrites every completed order's fill quantity and price with the watch entry's stale values
- A03 E-09: The MIS blocklist counts a learned block as persisted even when the persist failed
- A04 MO-03: The monitor reads `status_message` from the history entry, which carries the broker's text as `rejection_reason`, so no broker rejection text ever leaves the monitor
- A04 MO-09: Rehydration's one-step bring-forward cannot reach OPEN, PARTIAL or TRIGGER_PENDING from PENDING, so a reloaded order whose first polled status is COMPLETE, CANCELLED or PARTIAL is refused every cycle: no ...
- A10 AS-08: `_handle_placement_failure`: the "ORDER REJECTED" alert runs before the broker cancel, against the docstring's "Cancellation is first"; the alert is titled "ORDER REJECTED" for every final status and reads ...

**KNOWN DEFECT, contested (not given):**
- A10 AE-16: The FIX-073 EOD cut-off: checked with an IST `now` as the A01 contract requires and refusing a late entry as REJECTED, but checked once, before the two rate-limited quote reads and the submission loop whose ...

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A10 AE-07 [1]: Route asymmetries and the FIX-069 re-queue: the differences between the three routes follow their own design texts, but the route-1 re-queue retries the whole signal, not only the order: the placer has already ...
- A10 AL-01 [2]: Events that find no fill-map entry are dropped by all three handlers with no log, alert or handoff; the code's comment calls such an event "not our trade", but after a restart every event of a still-working ...
- A10 AL-02 [2]: A failed fill-timeout cancel (route R5) reaches A10 as a zero-fill FAILED: A10 releases the reservation, marks the trade FAILED and sends "Broker rejected entry order after placement" for an order whose cancel ...
- A10 AL-03 [2]: A failed first-PARTIAL or stuck-partial cancel (routes R3 and R4) publishes nothing: A10 keeps a stale fill-map entry until process exit, the reservation stays held, the trade stays PENDING and the partly ...
- A04 MO-02 [4]: The mapping uses the polled fill only on PARTIAL and COMPLETE rows: OM5's quantity rule is not implemented, and a fill reported on an OPEN-set row or on a CANCELLED or REJECTED row is not recorded

**Qualifying, left out by the cap of five:** A04 MO-04 (4), A04 MO-05 (4), A04 MO-13 (4), A10 AS-02 (4), A10 AL-07 (4), A10 AX-01 (4).

**Tests to be read:**

- `tests/unit/test_order_placer.py`: its helpers and 28 of 126 test functions: TestOrderPlacer.broker_failure_sets_trade_failed_releases_capital L953, TestOrderPlacer.fill_event_commits_capital_and_updates_trade L977, TestOrderPlacer.fill_for_unknown_internal_id_is_ignored L1020, TestReservationRelease.reservation_released_on_broker_error L1199, TestBl12-OrderStatusEventPipeline.order_monitor_complete_updates_orders_table_status L1534, TestBl12-OrderStatusEventPipeline.order_monitor_cancelled_updates_orders_table_status L1559, TestBl12-OrderStatusEventPipeline.order_monitor_rejected_updates_orders_table_status L1580, TestBl12-OrderStatusEventPipeline.partial_fill_updates_qty_filled_in_orders_table L1601, TestBl7c-OrderPlacerTrackingWiring.place_entry_calls_order_monitor_track_for_entry_leg L1803, TestBl7c-OrderPlacerTrackingWiring.place_entry_tracks_all_three_legs_for_limit_triple L1849, TestBl8AtomicPersist.db_persist_failure_after_broker_success_cancels_all L2691, TestBl8AtomicPersist.db_persist_failure_after_broker_success_fires_hard_kill L2729, TestBl8AtomicPersist.cancel_failure_during_cleanup_critical_logged_grep_tag L2761, TestBl8AtomicPersist.cancel_order_returning_false_does_not_abort_cleanup L2965, TestBl8AtomicPersist.protocol_reject_only_does_not_fire_hard_kill L2999, TestBl19PlacerRateLimitRetry.placer_retries_on_429_up_to_max L3566, TestBl19PlacerRateLimitRetry.placer_gives_up_after_max_retries_and_propagates L3623, TestBl19PlacerRateLimitRetry.placer_does_not_retry_other_broker_errors L3675, TestRehydrateFillMap.rehydrates_sl_and_tgt_skips_terminal_entry L4061, TestRehydrateFillMap.skips_entry_leg_even_if_non_terminal L4080, TestRehydrateFillMap.rehydrated_entries_have_correct_fields L4102, TestRehydrateFillMap.does_not_overwrite_existing_fill_map_entries L4132, TestRehydrateFillMap.state_store_fetch_failure_returns_zero_no_raise L4157, TestFix016-Fix017OrderStatusChanged.fix017_zero_fill_cancelled_releases_reservation L4219, TestFix016-Fix017OrderStatusChanged.fix017_zero_fill_rejected_releases_reservation L4258, TestFix016-Fix017OrderStatusChanged.fix017_zero_fill_expired_releases_reservation L4289, TestFix016-Fix017OrderStatusChanged.fix016_partial_cancel_co_places_tgt L4320, TestFix016-Fix017OrderStatusChanged.fix017_exit_leg_terminal_status_skipped L4361
- `tests/unit/test_order_monitor.py`: its helpers and 17 of 49 test functions: status_complete_transitions_and_emits_order_filled L294, status_partial_tracks_filled_qty_no_event L336, partial_then_complete_emits_order_filled_once L359, status_cancelled_transitions_and_removes L382, status_rejected_transitions_to_failed_and_removes L395, unknown_status_logs_warning_no_transition L408, fill_timeout_cancel_success_transitions_to_cancelled L492, fill_timeout_cancel_fails_transitions_to_failed_fires_callback L510, fix024_rehydrate_two_pending_orders L887, fix024_rehydrate_filled_order_fires_event L919, fix024_rehydrate_empty_db_no_error L977, fix071_partb_orphaned_pending_trade_cleanup L995, fix071_partb_pending_trade_with_null_broker_id L1067, fix028_partial_cancelled_emits_partially_terminated L1136, fix028_zero_fill_cancelled_no_partially_terminated L1183, fix028_complete_fill_no_partially_terminated L1215, fix028_partial_failed_emits_partially_terminated L1246
- `tests/unit/test_order_manager.py`: whole file (359 lines, 10 test functions)
- `tests/unit/test_a1e1_orphan_recovery.py`: whole file (131 lines, 12 test functions)
- `tests/unit/test_fix068_timeout_recovery.py`: whole file (214 lines, 7 test functions)
- `tests/unit/test_fix073_eod_entry_cutoff.py`: whole file (371 lines, 5 test functions)
- `tests/unit/test_fix129_rejection_handling.py`: whole file (309 lines, 5 test functions)
- `tests/unit/test_fix130_partial_fill.py`: whole file (196 lines, 5 test functions)
- `tests/unit/test_mis_blocklist.py`: whole file (270 lines, 24 test functions)

## Area 2. Reconciliation and broker state

**KNOWN DEFECT, given (provisional):** none in the approved records.

**KNOWN DEFECT, contested (not given):**
- A12 AR-28: CHECK2 recognises the system's own filled entry only while its trade is PENDING or PENDING_FILL: a timed-out or force-cancelled entry that filled is filed as an operator's order, also under a HARD_KILL, and a ...
- A12 AR-29: CHECK2 takes the normal GTT sale of a carried delivery position for an over-sell by the system and sends a MARKET BUY (MIS) for the quantity sold
- A12 AR-44: The start-up check for delivery positions carried overnight reads `positions()` only, where a carried holding does not appear, so it cannot warn of what it is for; after a sale it can warn falsely
- A12 AR-46: CHECK2's WARNING "NO protective stop at the broker" rests on regular open orders only: a delivery position protected by a GTT, and the negative CNC row of a delivery sale, are both reported as naked

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A12 AR-11 [1]: The oversell flatten places a MARKET cover for the whole broker quantity with intent INTRADAY, without checking the position's product and without an `orders` row; it is tried once a day, and after a refused ...
- A12 AR-16 [1]: The reconciler's MARKET orders (CHECK9's emergency close, G5b's breached-stop exit, the oversell flatten and the kill flatten without an LTP) carry no `market_protection`, which the broker's rule from ...
- A12 AR-18 [1]: G5b and CHECK9 act during the square-off windows: once EOD marks the legs CANCELLED, G5b can place a recovery SL, or a MARKET exit, on a position the square-off is closing, and gates on neither the kill, the ...
- A12 AR-25 [1]: CHECK9 takes a live stop for a missing one when the stop was not in the list it read before, and sends an emergency MARKET exit beside it
- A12 AR-26 [1]: Under a HARD_KILL the reconciler sends a new full-size flatten in every 15 s cycle for an entry that filled unrecorded, without a row, a memory or a cancel of the earlier order

**Qualifying, left out by the cap of five:** A12 AR-27 (1), A12 AR-10 (2), A12 AR-12 (2), A12 AR-17 (2), A12 AR-02 (4), A12 AR-04 (4), A12 AR-06 (4), A12 AR-13 (4), A12 AR-20 (4), A12 AR-22 (4), A12 AR-07 (5), A12 AR-51 (5), A12 EJ-02 (5), A12 EJ-03 (5).

**Tests to be read:**

- `tests/unit/test_order_reconciler.py`: its helpers and 36 of 97 test functions: check1_manual_close L321, check1_manual_close_releases_capital L359, fix186_sweep_marks_stale_order_and_alerts L533, fix186_sweep_skips_active_parent L553, fix186_sweep_ignores_already_terminal_order L571, fix186_g5b_skips_when_no_broker_position L593, fix186_g5b_skips_when_broker_qty_zero L612, fix190_g5b_skips_when_sl_order_already_exists L633, fix186_g5b_places_when_broker_position_present L658, fix186_g5b_places_when_snapshot_unavailable L682, check2_orphan_adoption L935, check4_partial_close L983, g5b_long_ltp_above_sl_places_slm L1130, g5b_long_ltp_below_sl_places_market L1179, g5b_short_ltp_below_sl_places_slm L1215, g5b_short_ltp_above_sl_places_market L1255, g5b_place_order_timeout_returns_failure_action L1290, g5b_skipped_when_sl_order_exists L1321, rc11_get_positions_timeout_skips_checks_1_to_5 L1525, check9_missing_exits_fires_soft_kill L2164, check9_skipped_when_sl_present_on_broker L2202, check9_skipped_when_no_broker_orders_fn L2232, check9_skips_when_exit_order_already_complete L2260, check9_still_fires_for_genuine_naked_position L2307, check9_no_cascade_when_emergency_exit_already_pending L2339, check9_places_emergency_exit_when_none_pending L2395, check9_race_sl_filled_at_broker_not_naked L2438, check9_genuine_naked_broker_confirmed_still_fires L2474, check9_facet2_oversell_guard_skips_when_broker_flat L2507, check9_facet2_oversell_guard_clamps_to_held_qty L2530, check9_skips_closed_manual_trade L2555, fix008_cnc_overnight_logs_warning_when_no_local_trade L2600, fix008_cnc_overnight_no_alert_when_local_trade_exists L2634, fix008_cnc_check_skips_mis_positions L2655, fixb_orphan_auto_close_after_3_cycles L3000, fixb_orphan_counter_reset_when_order_found L3067
- `tests/unit/test_reconciler_product_filter.py`: whole file (257 lines, 13 test functions)
- `tests/unit/test_ramcoind_dup_exit_fix.py`: whole file (542 lines, 24 test functions)
- `tests/unit/test_a1e1_recovery_matrix.py`: its helpers and 16 of 21 test functions: TestCapitalCorrectness.timeout_complete_commit_is_exactly_once L151, TestCapitalCorrectness.timeout_absent_releases_live_reservation L177, TestRecoveryMatrix.row01_timeout_open_defers L336, TestRecoveryMatrix.row02_timeout_filled_adopted L351, TestRecoveryMatrix.row03_crash_filled_adopted L373, TestRecoveryMatrix.row04_absent_failed_only_after_budget L389, TestRecoveryMatrix.row05_human_order_not_adopted L409, TestRecoveryMatrix.row06_hard_kill_flattens L420, TestRecoveryMatrix.row07_idempotent_adoption L439, TestRecoveryMatrix.row08_broker_unreachable_defers L454, TestRecoveryMatrix.row09_partial_then_cancel_adopted_at_filled_qty L474, TestRecoveryMatrix.row09b_resting_partial_defers L491, TestRecoveryMatrix.row10_ambiguous_no_blind_adopt L505, TestRecoveryMatrix.row11_paper_parity_via_real_adapter L526, TestRecoveryMatrix.row12b_adopt_then_g5b_places_sl_same_cycle L557, TestRecoveryMatrix.row12_rejected_entry_failed L584
- `tests/unit/test_emergency_exit_tag_fix.py`: whole file (124 lines, 6 test functions)
- `tests/unit/test_mo1_flatten_quote_key.py`: whole file (94 lines, 2 test functions)
- `tests/unit/test_fix129_cold_start_safety.py`: whole file (160 lines, 8 test functions)

## Area 3. Capital, sizing and risk limits

**KNOWN DEFECT, given (provisional):** none in the approved records.

**KNOWN DEFECT, contested (not given):**
- A09 PD-06: `clamp_exit_into_band`: in a band of ratio at most 1.0408 the safe edges cross and the result lies outside the stated band; an unclamped price is returned unsnapped; `was_clamped` ignores moves of half a tick ...
- A09 PD-11: The live-quote re-anchor: the pullback strategies skip it on the premise that the entry gate waits for the current price, a premise the code does not meet, so they are placed on the trigger basis; it repeats ...
- A09 PD-14: Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` returns NaN or infinity past its `<= 0` reject, against the M-4 comment's "invalid derived input is a rejection", and ...
- A09 RE-02: Book scope of the caps: an intraday entry counts every position, reservation and entry of both books against the global caps, while a delivery entry sees only its own delivery caps, so 5 to 8 positions can be ...
- A09 RE-03: The delivery branches of checks 4 and 5 read database rows only: they add no live-reservation term and their inner join needs the CNC ENTRY order row, which the placer writes only after the broker answers, so ...
- A09 RE-04: The per-symbol checks inside the lock (check 9, check 10 and the symbol-direction rule) read trade rows only, so a same-symbol entry that has reserved but not yet written its trade row is invisible to them, ...
- A09 RE-15: Check 4's legacy total counts an entry twice while that entry is being placed (its PENDING_FILL row is in the database count and it is still in the processor's in-flight count), so the candidate for the final ...
- A09 RE-28: The composite figures of checks 4, 5 and 8 and of the H-7 cap take the maximum of the database floor and the composite, so a reservation-less PENDING_FILL row and an unplaced reservation present at once are ...
- A09 FL-01: A topped-up reservation's chain (RESERVE, TOP_UP, COMMIT) is replayed without its TOP_UP row while the COMMIT row's excess includes it, so the replayed partitions exceed `_total` by the top-up and the ...
- A09 FL-03: The strategy tag is dropped when a record is topped up, restored or (were it wired) buffer-released, and replayed records carry none; against H-7's "no overlap and no gap", the per-strategy cap undercounts ...
- A09 FL-13: The unrealized MTM carries one freshness stamp for the whole map: a refresh that updates one open trade and skips another (no usable quote, "leave last-known") stamps the map fresh with the skipped entry's old ...
- A09 FL-15: `resolve_bucket_allocation` ignores the configured `intraday_pct` on its enabled two-book branch and derives the intraday share as `1.0 − positional_pct`, so a malformed pair that the constructor's sum check ...
- A09 LR-06: Partial closes are invisible to the replay: an OPEN or PARTIAL trade's chain never shows its earlier partial closes, so a restart puts the COMMIT row's full margin back into `used` and the final close frees ...
- A09 LR-17: The carry fields are set only by the rehydrate and never reduced when a carried position closes, so after the close they no longer mean what FIX 1 defines (the margin of open positions the broker has removed ...
- A09 GA-01: The pause lives only in an in-memory set that is never dated or cleared: a restart at or after the cutoff drops a pause that can no longer be re-created, against the module's "for the rest of the trading day" ...

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A09 RE-11 [3]: The "active" set's exclusions at the A09 checks (A03 P-07's and A03-32's A09 side): an EXITING trade is in no reservation term and outside the active set, so check 4, check 8, checks 9 and 10 and the ...
- A09 FL-16 [3]: A03 P-11's A09 side: (1) after a stop or failure between CHECK1's claim and `release_used`, the trade's committed margin stays in `used` for the session and its realized P&L never enters the day's sum that ...
- A09 LR-08 [3]: A trade that the replay skips (no signal ID, no RESERVE row, no chain rows, or no product and no RESERVE row) or excludes (a trade in EXITING at the restart) holds no margin in `used` after the restart, and ...
- A09 LR-10 [3]: The capital identity and the timing of profits: the fund manager checks the total identity with the day's P&L passed as 0.0, which LOCKED INV7 names as the replacement of the anchored form for this check ...
- A04 CG-07 [4]: The fail-open zero: a costing failure books `charges = 0.0` and a gross `pnl_delta`, as E4's wrapper intends, but against the fund manager's NET-contract text, and the stored row carries no mark of the failure

**Qualifying, left out by the cap of five:** A04 CG-08 (4), A09 LR-01 (4), A09 LR-04 (4), A09 LR-05 (4), A09 FL-12 (4).

**Tests to be read:**

- `tests/unit/test_fund_manager.py`: its helpers and 27 of 85 test functions: commit_full_fill_moves_reserved_to_used L291, commit_partial_fill_excess_returns_to_available L305, commit_higher_fill_price_deducts_deficit_from_available L323, commit_higher_fill_price_invariant_holds_across_many_fills L342, release_used_profit_increases_available_and_pnl L361, release_used_loss_decreases_daily_pnl L379, fix035_update_unrealized_mtm_stores_value L675, fix035_get_total_unrealized_mtm_sums_all_trades L700, b1_mtm_freshness_status L720, b1_prune_set_based L745, b1_mtm_does_not_touch_capital_invariant L761, fix035_remove_unrealized_mtm_cleans_up L782, fix035_thread_safe_unrealized_mtm_operations L809, rehydrate_with_no_open_trades_is_noop L1216, rehydrate_replays_reserve_only L1233, rehydrate_replays_reserve_commit L1267, rehydrate_replays_full_cycle_short L1295, rehydrate_direction_lookup_from_trade_row L1336, rehydrate_missing_ledger_rows_is_anomaly L1363, rehydrate_raises_on_invariant_violation L1383, rehydrate_does_not_write_ledger_entries L1414, rehydrate_preserves_post_snapshot_equality L1442, rehydrate_multiple_reservations L1519, rehydrate_replays_todays_realized_pnl L1553, rehydrate_ignores_prior_days_pnl L1581, rehydrate_uses_entry_actual_price_over_target L1606, rehydrate_uses_qty_filled_over_planned L1637
- `tests/unit/test_risk_engine.py`: its helpers and 23 of 49 test functions: open_positions_at_limit L378, open_positions_counts_in_flight L409, fix185_hard_cap_burst_via_reservations L438, fix185_reservations_allow_final_slot L471, daily_trades_at_limit L496, bugb_daily_cap_burst_via_reservations L535, bugb_daily_cap_allows_final_slot L562, bugb_rejected_does_not_burn_daily_quota L587, bugb_restart_floor_via_pending_fill L615, bugb_replay_18jun_overshoot L643, fix035_daily_loss_includes_unrealized_mtm L786, fix035_daily_loss_unrealized_keeps_under_limit L812, fix035_daily_loss_unrealized_offsets_realized_loss L833, duplicate_symbol_open L1057, duplicate_symbol_in_flight L1075, fix019_contrary_position_open_long_send_short L1097, fix019_contrary_position_concurrent_long_short L1122, fix019_same_direction_not_blocked_by_contrary_check L1145, fix019_no_existing_position_approve_normally L1176, b1_shadow_off_enforces_realized_only_but_logs_would_reject L1363, b1_enforce_on_rejects_on_realized_plus_unrealized L1385, b1_enforce_on_but_stale_falls_back_to_realized_only_with_warn L1403, b1_enforce_realized_only_still_rejects_regression L1424
- `tests/unit/test_fix1_carried_position_rehydrate.py`: whole file (530 lines, 10 test functions)
- `tests/unit/test_h7_strategy_cap_toctou.py`: whole file (247 lines, 7 test functions)
- `tests/unit/test_tick2_pipeline_scoped_daily_gate.py`: whole file (300 lines, 16 test functions)
- `tests/unit/test_phase3_delivery_caps_conditional_capital.py`: whole file (241 lines, 11 test functions)
- `tests/unit/test_one_trade_per_symbol_direction.py`: whole file (241 lines, 19 test functions)
- `tests/unit/test_fix130_strategy_governor.py`: whole file (274 lines, 9 test functions)
- `tests/unit/test_b1_reconciler_mtm.py`: whole file (148 lines, 6 test functions)
- `tests/unit/test_fix067_ms1_fresh_anchor.py`: whole file (249 lines, 7 test functions)
- `tests/unit/test_nocil_clamp_fix.py`: whole file (296 lines, 11 test functions)
- `tests/unit/test_price_math.py`: its helpers and 8 of 21 test functions: gate_tgt_long_clamped_below_fill_unplaceable L148, gate_tgt_long_clamped_above_fill_placeable L161, gate_tgt_short_clamped_above_fill_unplaceable L173, gate_tgt_short_clamped_below_fill_placeable L185, gate_sl_long_clamped_below_fill_is_benign_placeable L196, gate_sl_long_clamped_at_or_above_fill_unplaceable L209, gate_sl_short_clamped_above_fill_is_benign_placeable L220, gate_sl_short_clamped_at_or_below_fill_unplaceable L231
- `tests/unit/test_e4_w10_pnl_contract.py`: its helpers and 10 of 20 test functions: red_on_old_reader_does_not_resubtract_costs L215, historical_zero_cost_rows_still_readable L246, red_on_old_check1_writes_net_pnl_with_real_costs L261, red_on_old_check1_costs_match_the_shared_calculator L285, red_on_old_check4_partial_writes_net_for_the_closed_slice L321, red_on_old_gtt_close_writes_net_with_cnc_costs L348, paper_and_live_book_identical_costs L539, cost_calc_failure_fails_open_and_does_not_block_the_release L552, unsupported_product_fails_open_rather_than_mis_costing L570, unwired_calculator_degrades_loudly L588

## Area 4. Protection and exits

**KNOWN DEFECT, given (provisional):** none in the approved records.

**KNOWN DEFECT, contested (not given):**
- A11 RQ-06: place_tgt_only "NEVER raises" but catches only BrokerError (ISSUE)
- A11 RQ-26: The stored TGT price is the value before the adapter's tick snap, against "the price actually placed at the broker" (ISSUE)
- A11 XF-22: OM writes an exit leg's orders row with no status predicate, and a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL was seen; nothing writes the fill afterwards (ISSUE; KNOWN DEFECT ...
- A11 GT-13: An external close with a resting GTT is finalised as "GTT_EXIT", announced as "closed via GTT", after a delete whose outcome is not checked (ISSUE; KNOWN DEFECT contested)
- A11 GT-18: `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row and the trade leaves the monitor and the reconciler's exclusion; the F6 re-placement reuses the ...

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A11 FP-36 [1]: Placement under the hard kill: after a commit or record failure each handler continues to the protective call and P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) ...
- A11 RQ-13 [1]: The exit retry and the emergency exit make no kill-switch check (ISSUE)
- A11 RQ-16 [1]: The emergency quantity is the symbol's net across products, sent under the trade's intent (ISSUE)
- A11 RQ-20 [1]: The emergency exit's MARKET fallback is sent without the protection band (ISSUE)
- A11 XF-30 [1]: A fill after the close is logged "already_closed" and recorded nowhere, and an EOD leg in flight is not cancelled when an SL or TGT fill wins (ISSUE)

**Qualifying, left out by the cap of five:** A11 LC-02 (1), A11 LC-03 (1), A11 FP-06 (2), A11 FP-08 (2), A11 RQ-01 (2), A11 RQ-14 (2), A11 RQ-17 (2), A11 RQ-23 (2), A11 XF-19 (2), A11 GT-20 (2), A11 GT-21 (2), A11 GT-25 (2), A04 CS-01 (4), A11 FP-04 (4), A11 RQ-50 (4), A11 XF-18 (4), A11 XF-26 (4), A11 XF-27 (4), A11 GT-16 (4), A11 LC-25 (4), A11 RQ-22 (5), A11 XF-32 (5), A11 LC-08 (5).

**Tests to be read:**

- `tests/unit/test_tgt_retry.py`: its helpers and 16 of 25 test functions: place_tgt_only_success_and_clamp L212, place_tgt_only_never_raises_on_reject L225, retry_places_and_registers_for_oco L238, retry_skips_when_sl_gone L255, retry_skips_when_closed L266, retry_skips_when_tgt_already_present L275, retry_failed_on_broker_reject L286, retry_unplaceable_when_clamp_makes_tgt_below_entry L297, manager_placed_clears_flag_and_notifies L349, manager_gives_up_after_max_attempts L378, manager_skip_no_sl_clears_flag L397, manager_skips_when_kill_switch_active L411, manager_skips_outside_market_hours L424, theleela_replay_bugc_flag_then_retry_succeeds L455, crash_loop_fires_one_throttled_critical_then_recovers L564, crash_loop_realerts_after_throttle_interval L597
- `tests/unit/test_h3_exit_retry_guard.py`: whole file (195 lines, 4 test functions)
- `tests/unit/test_h1_cancel_resting_exits.py`: whole file (120 lines, 2 test functions)
- `tests/unit/test_h2_exiting_close_release.py`: whole file (168 lines, 2 test functions)
- `tests/unit/test_fix190_exit_safety.py`: whole file (157 lines, 10 test functions)
- `tests/unit/test_tick_failsafe_snap.py`: whole file (158 lines, 12 test functions)
- `tests/unit/test_cnc_gtt_monitor.py`: whole file (305 lines, 13 test functions)
- `tests/unit/test_cnc_gtt_adoption_fix183.py`: whole file (290 lines, 12 test functions)
- `tests/unit/test_f6_leg_held_qty_predicate.py`: whole file (146 lines, 8 test functions)
- `tests/unit/test_order_placer.py`: its helpers and 19 of 126 test functions: TestLimitTripleProtocol.place_exits_intraday_uses_sl_m L470, TestLimitTripleProtocol.place_exits_delivery_uses_sl_not_sl_m L503, TestLimitTripleProtocol.place_exits_short_uses_correct_exit_sides L523, TestLimitTripleProtocol.place_exits_sizes_to_filled_qty L535, TestLimitTripleProtocol.place_exits_sl_failure_raises_no_tgt L550, TestLimitTripleProtocol.place_exits_tgt_failure_returns_partial_sl_standing L565, TestBl7dExitFillHandling.sl_fill_closes_trade_with_sl_hit L2244, TestBl7dExitFillHandling.tgt_fill_closes_trade_with_tgt_hit L2264, TestBl7dExitFillHandling.eod_fill_closes_trade_with_eod_squareoff L2283, TestBl7dExitFillHandling.long_tgt_fill_gross_pnl_direction_correct L2301, TestBl7dExitFillHandling.short_tgt_fill_gross_pnl_direction_correct L2321, TestBl7dExitFillHandling.cost_calc_called_with_round_trip_args L2343, TestBl7dExitFillHandling.release_used_called_with_direction_and_intent L2367, TestBl7dExitFillHandling.position_closed_published_with_net_pnl L2395, TestBl7dExitFillHandling.smart_tgt_unregister_called_for_co_plus_tgt L2421, TestBl7dExitFillHandling.smart_tgt_unregister_skipped_for_limit_triple L2444, TestBl7dExitFillHandling.exit_fill_pops_fill_map_entry L2465, TestBl7dExitFillHandling.double_close_is_warning_and_skip L2485, TestBl8AtomicPersist.limit_triple_sl_fail_post_fill_escalates_hard_kill L2876

## Area 5. Kill switch, circuit breakers and recovery

**KNOWN DEFECT, given (provisional):**
- A04 RL-03: During a stop, the order monitor counts shutdown aborts as broker API failures, so three aborted history polls fire a hard kill

**KNOWN DEFECT, contested (not given):**
- A13 KE-04: The counter of "consecutive" API failures is never set back, so three counted failures over the whole life of the process raise the kill
- A13 KE-09: Three texts say that a running flatten also covers positions that appear later; the code never looks for them again
- A13 RV-10: The liveness check reads any stored kill as "parked by operator" and stays silent, so it gives no alarm after an emergency HALT, and none when the service does not start in the morning while the kill of the ...

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A13 KE-07 [1]: A HARD_KILL neither cancels nor marks an entry order that is still working at the broker, although the sources say that it cancels the open orders; a stop or a target that cannot be cancelled gives no alert
- A13 KE-11 [1]: The flatten sends its exit without looking for a closing order that is still open, so two can work for one position
- A13 KE-16 [1]: Without a last price the flatten sends a MARKET order without market protection, which the broker's published rule says is refused
- A13 KE-08 [2]: A failed read of the local trades ends the whole flatten, and a failed read of the broker positions ends the sweep; neither is repeated, and after a failed sweep the closing line can still say that all ...
- A13 KE-10 [2]: The flatten takes the broker's acceptance of an exit for the exit itself: it removes the stop and the target first, does not follow the order to its fill and reports the position as flat

**Qualifying, left out by the cap of five:** A13 KE-12 (2), A13 KE-21 (2), A13 BK-06 (2), A13 RV-06 (2), A13 RV-07 (2), A04 AU-09 (3; taken in area 7), A04 MO-07 (3), A04 CS-03 (3), A13 KE-01 (3), A13 KE-02 (3), A13 KE-03 (3), A13 KE-05 (3), A13 KE-06 (3), A13 BK-03 (3), A13 BK-08 (3), A13 RV-01 (3), A13 RV-02 (3), A13 RV-03 (3), A13 RV-04 (3), A13 RV-13 (3), A13 KE-17 (5), A13 KE-18 (5), A13 BK-07 (5), A13 RV-15 (5).

**Tests to be read:**

- `tests/unit/test_kill_switch.py`: its helpers and 35 of 48 test functions: startup_recovery_soft_kill L169, startup_recovery_hard_kill L189, soft_kill_persists_publishes_logs_critical L247, soft_kill_idempotent_noop L280, soft_kill_ignored_when_hard_kill L301, hard_kill_invokes_cancel_fn L322, hard_kill_no_callback_empty_report L343, hard_kill_reruns_cancel_when_already_hard_kill L357, resume_from_soft_kill L378, resume_from_hard_kill L407, record_api_failure_auto_trips L453, mc4_autotrip_does_not_hold_the_lock_across_publish_and_send L475, fix191b_soft_kill_halt_alert_critical_emails L620, record_success_resets_counter L682, enable_auto_trip_false_no_auto_trip L702, no_deadlock_record_api_failure_reentrant L744, concurrent_soft_kill_idempotent L765, persistence_atomicity_state_store_failure L795, hard_kill_event_payload_ks8 L823, clear_stale_state_clears_previous_day L847, auto_clear_scheduled_force_close L891, auto_clear_scheduled_eod_squareoff L911, auto_clear_does_not_clear_emergency L929, auto_clear_blocked_by_open_positions L949, auto_clear_no_op_when_inactive L988, auto_clear_does_not_clear_hard_kill L1001, clear_stale_state_keeps_same_day L1018, clear_stale_state_noop_when_inactive L1033, clear_stale_state_hard_kill_also_cleared L1047, clear_stale_state_multi_day_gap L1062, clear_stale_state_weekend_gap L1080, clear_stale_state_audits_prior_day_hard_kill L1110, clear_stale_state_audits_prior_day_emergency_softkill L1131, clear_stale_state_same_day_not_cleared_no_audit L1148, auto_clear_scheduled_audits_as_scheduled L1163
- `tests/unit/test_mc8_async_hardkill.py`: its helpers and 15 of 27 test functions: a_hard_kill_returns_immediately_while_the_flatten_runs L169, a2_the_fill_thread_keeps_working_after_it_trips_a_hard_kill L197, b_repeat_and_crossthread_hard_kill_never_spawns_a_second_worker L238, b2_a_new_hard_kill_after_completion_may_dispatch_again L279, c_mark_trade_exiting_does_not_clobber_an_unknown_in_flight_trade L305, c3_cancel_resting_exits_does_not_clobber_a_sl_that_filled_in_the_race_window L361, c4_cancel_resting_exits_still_cancels_a_live_sl L392, d2_drain_returns_false_when_the_flatten_overruns_the_grace L414, d3_shutdown_drains_the_worker_and_criticals_when_it_overruns L433, f_fix180_retry_bound_and_alert_dedup_are_unchanged L609, f2_the_flatten_select_and_write_condition_share_one_status_set L615, f4_adapter_path_runs_the_same_real_flatten_end_to_end L647, g2_a_crashing_worker_still_reaches_complete L698, g4_if_the_worker_cannot_start_the_flatten_runs_inline_and_still_completes L715, g5_drain_is_honest_while_the_flatten_runs_inline L745
- `tests/unit/test_h4_killswitch_retry_rederive.py`: whole file (141 lines, 3 test functions)
- `tests/unit/test_h5_killswitch_sweep_product.py`: whole file (112 lines, 4 test functions)
- `tests/unit/test_p1_killswitch_cancel_resting.py`: whole file (91 lines, 2 test functions)
- `tests/unit/test_kill_switch_product_filter.py`: whole file (209 lines, 9 test functions)
- `tests/unit/test_liveness_probe.py`: whole file (299 lines, 17 test functions)
- `tests/unit/test_fix129_graceful_shutdown.py`: whole file (178 lines, 6 test functions)
- `tests/unit/test_fix128_circuit_breaker.py`: whole file (385 lines, 12 test functions)

## Area 6. End of day and square-off

**KNOWN DEFECT, given (provisional):**
- A03 P-01: `update_eod_squareoff_log_complete` does not signal a missing row, so the documented fallback cannot run on the route it exists for
- A12 AM-02: The unit's Telegram CRITICAL through `notifier.send` uses a keyword the notifier does not accept and omits two required ones, so every call raises and is logged as "notifier failed"; the critical sink is the ...
- A12 AM-06: The F1 restore cannot re-place the stop-loss on any failure path: it reads the SL row through a query that does not return the side, so its order call has an empty side and raises before any broker call, and ...
- A12 EQ-13: EOD's PASS 1 cancels no working entry order, whole or part-filled, because it reads trades in PENDING_FILL, while the trade of a working entry is PENDING (FIX-071)
- A12 EQ-21: A start after 15:30 on a trading day with no log row: the restart recovery declines to fire (and alerts "EOD Squareoff Missed" when the count of open intraday trades is not 0), but it leaves the day's flag ...
- A14 DV-01: The square-off notices are recorded as accepted by the provider although nothing was sent, and the line for a failed notice cannot come from a failed sending

**KNOWN DEFECT, contested (not given):**
- A12 AM-08: The cancel verification counts COMPLETE as cancelled, so a protective leg that fills during the cancel lets the exit go ahead, sized from the read taken before the cancel; PASS_1 never re-reads the quantity
- A12 EQ-02: EOD's resume clears whatever kill state is active at the end of the fire, a HARD_KILL raised by another component during the fire included, although the sources want no other kill overridden
- A12 EQ-09: EOD keys broker quantities by symbol and drops the sign; the promotion re-reads positions with no product filter; two OPEN intraday trades in one symbol would each take the whole broker quantity; a direction ...
- A12 EQ-19: The promotion's MARKET quantity is the one read before the LIMIT's cancel, so a LIMIT that fills between that read and its cancel is followed by a MARKET for the full quantity; a failed cancel is followed by ...
- A12 EQ-28: Failed reads, and exits that fail after they were placed, are not counted as failures, so EOD stores a COMPLETE row without failures and a `fire_now` does not re-arm the 15:17 run

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A12 AM-03 [1]: MIS squares off every broker MIS position, the operator's included, while the reconciler's CHECK2 declares the same positions outside the system's management and EOD's residual sweep leaves them alone; the ...
- A12 AM-04 [1]: PASS_2 has no upper time bound and the pass flags are in memory: a process started on a trading day between 15:06 and 18:15 that passes the start gates runs PASS_2 at its first poll, after the 15:09 cutoff and ...
- A12 AM-05 [1]: MIS exits and cancels write no `orders` row and no trade change and carry no trade identity, although the 03-Sep design allows its new exit payload only together with persistence; the local trade is later ...
- A12 AM-07 [1]: Exit retries and acceptances: a PASS_1 retry re-places exits without checking the earlier attempt's working orders; an exit the broker accepts and later rejects leaves the legs cancelled with no restore ...
- A12 AM-15 [1]: A broker's refusal to cancel a protective leg blocks the MIS exit in both passes whatever its reason, also when the leg has already ended at the broker but is still open in the local table

**Qualifying, left out by the cap of five:** A12 EQ-03 (1), A12 EQ-05 (1), A12 EQ-06 (1), A12 EQ-08 (1), A12 EQ-18 (1), A12 EQ-20 (1), A12 EQ-26 (1), A12 EQ-27 (1), A14 OW-04 (1), A12 EQ-07 (3), A04 MO-17 (3), A12 EQ-17 (4), A12 AM-14 (5), A12 EQ-25 (5), A14 JN-06 (5), A12 EJ-05 (5), A12 EJ-09 (5), A12 EJ-15 (5).

**Tests to be read:**

- `tests/unit/test_eod_squareoff.py`: its helpers and 39 of 68 test functions: kill_switch_soft_killed_during_fire L159, kill_switch_resumed_after_fire_auto_resume_true L167, kill_switch_not_resumed_if_already_active L178, pending_intraday_orders_cancelled L210, pending_delivery_orders_not_cancelled L230, cancel_failure_logs_critical_and_continues L247, cancel_broker_exception_logs_critical_continues L272, co_position_exited_via_cancel_order_variety_co L450, co_cancel_rejected_marks_exit_failed L478, exit_broker_exception_marks_exit_failed_continues L534, order_monitor_track_called_for_exit_order L562, eod_squareoff_log_row_written L605, eod_squareoff_log_counts_correct L623, fire_now_bypasses_time_check L681, fire_now_marks_fired_flag L695, fire_now_still_sets_soft_kill L711, fire_now_raise_resets_flag_allows_scheduled_retry L733, fire_now_partial_failure_resets_flag_allows_scheduled_retry L759, fire_now_retry_resets_daily_pnl_twice_nonzero L787, check_and_fire_raise_resets_flag_allows_retry L834, restart_with_log_row_no_fire L856, restart_with_failed_log_row_logs_warning L885, restart_after_1530_no_fire_critical_logged L907, cancel_pending_entries_updates_order_row_status L1045, b1_limit_protocol_sell_uses_ltp_minus_pct L1272, b1_limit_protocol_buy_uses_ltp_plus_pct L1303, b1_phase2_promotes_unfilled_limit_to_market L1330, b1_phase2_skips_when_position_filled_during_grace L1367, b1_audit_5_2_broker_qty_overrides_db_qty L1394, b1_audit_5_2_broker_qty_zero_skips_exit L1433, fix015_delivery_positions_excluded_from_broker_qty L1467, b1_get_quote_failure_falls_back_to_market L1517, b1_get_quote_returns_zero_ltp_falls_back_to_market L1541, b1_get_positions_failure_falls_back_to_db_qty L1563, b1_phase2_market_failure_marks_failed L1600, b1_legacy_market_protocol_unchanged L1632, fix182_residual_sweep_flattens_system_orphan_skips_human L1994, fix182_residual_sweep_skips_handled_symbols L2032, fix182_residual_sweep_ignores_cnc_and_zero_qty L2053
- `tests/unit/test_fix063_two_pass_eod.py`: whole file (254 lines, 3 test functions)
- `tests/unit/test_mis_autosquareoff.py`: its helpers and 23 of 48 test functions: offsets_are_subtracted_from_the_cutoff L179, product_boundary_mis_only_cnc_and_co_never_selected L227, fresh_broker_quantity_is_the_remaining_quantity L305, cancel_precedes_exit_and_only_that_symbols_orders L318, cancel_failure_blocks_the_exit_no_blind_submission L328, unverified_cancellation_blocks_the_exit L361, resting_order_lookup_failure_blocks_the_exit L389, query_failure_is_never_flat L399, verification_query_failure_is_reconciliation_unknown L411, pass_1_retries_are_bounded L472, pass_2_started_late_is_recorded L483, 21_grace_capped_when_pass_1_is_late L501, 29_extreme_lateness_degrades_pass_1_to_market L516, deadline_breach_when_cutoff_crossed_with_mis_open L557, flat_but_past_cutoff_is_not_ordinary_success L565, insufficient_budget_proceeds_anyway_and_records_anticipation L572, 25_serial_poller_never_overlaps_two_passes L611, mutation_map_documents_what_must_break_this_file L637, wiring_matches_main_py_construction L680, 25b_the_overlap_detector_is_not_vacuous L723, critical_invokes_the_f_sink L819, a_failing_f_sink_never_hides_the_critical L827, orchestrator_works_with_no_f_sink_at_all L844
- `tests/unit/test_mis_squareoff_restore_and_settle.py`: whole file (585 lines, 29 test functions)
- `tests/unit/test_mis_squareoff_notifier.py`: its helpers and 9 of 23 test functions: E_each_critical_branch_delivers_on_both_channels L290, E2_correlation_id_ties_the_whole_chain_together L302, partial_is_not_success_and_neither_channel_erases_the_other L317, both_failed_is_recorded_and_never_reads_as_sent L329, provider_acceptance_is_never_called_human_delivery L339, F_a_blocking_channel_cannot_hold_the_caller L347, F2_timeout_is_recorded_not_silently_dropped L361, f_never_gates_alerting_on_recipient_confirmation L427, mutation_map_documents_what_must_break_this_file L437
- `tests/unit/test_state_store.py`: its helpers and 9 of 84 test functions: eod_squareoff_log_table_exists L864, get_pending_intraday_orders_empty L872, get_pending_intraday_orders_mis_co_only L881, get_open_intraday_positions_empty L911, get_open_intraday_positions_open_partial_only L920, b3_get_open_intraday_positions_excludes_qty_filled_zero L952, get_eod_squareoff_log_returns_none_when_absent L1021, insert_and_get_eod_squareoff_log L1030, insert_eod_squareoff_log_or_replace L1065

## Area 7. Broker adapter and login

**KNOWN DEFECT, given (provisional):**
- A04 RD-01: `get_quote_raw`: a broker 429 freezes and counts the `order` bucket, not the `quote` bucket the call took

**KNOWN DEFECT, contested (not given):** none.

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A04 OA-16 [1]: The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the adapter without it, although the same change states that the broker refuses ...
- A04 AU-09 [3]: The expiry latch is set before the soft-kill callback runs, so a soft kill that fails is not attempted again while the token stays rejected
- A04 OA-08 [4]: `place_order` marks the internal order FAILED on every SDK exception, timeouts included, while the state machine's UNKNOWN_IN_FLIGHT, added for exactly that case, is never entered
- A04 RD-05 [4]: `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no orders"
- A04 RD-06 [4]: `get_margins` turns an unexpected response, or an absent field, into 0.0 with no marker

**Qualifying, left out by the cap of five:** A04 OA-17 (4).

**Tests to be read:**

- `tests/unit/test_zerodha_adapter.py`: its helpers and 22 of 86 test functions: place_order_success_returns_placed_order L231, place_order_success_osm_transitions_to_submitted L248, place_order_kite_order_exception_raises_order_rejected L275, place_order_kite_exception_transitions_osm_to_failed L295, place_order_token_exception_raises_broker_auth_error L332, place_order_network_exception_raises_broker_timeout L351, place_order_qty_zero_raises_value_error_no_side_effects L387, cancel_order_success L448, cancel_order_kite_exception_returns_failure_no_raise L458, modify_order_success L475, get_positions_returns_list_of_positions L487, get_margins_returns_margin_info L506, get_margins_flat_dict_not_zero L516, get_quote_returns_dict_of_quotes L535, paper_mode_get_margins_returns_paper_capital L577, rate_limiter_acquire_called_with_correct_category L997, rate_limiter_not_called_on_validation_error L1030, bl6_429_raises_broker_rate_limit_429_error L1707, bl6_429_calls_penalize_on_rate_limiter L1728, bl6_429_attempt_counter_exponential_delays L1759, bl6_429_successful_call_resets_counter L1808, bl6_non_429_error_does_not_penalize L1876
- `tests/unit/test_mis_market_protection.py`: its helpers and 13 of 27 test functions: adapter_passes_market_protection_through_to_kite L147, adapter_none_omits_market_protection_entirely L153, adapter_rejects_out_of_range_market_protection L199, adapter_accepts_in_range_market_protection L216, existing_callers_are_byte_identical L239, pass_1_submits_1_point_5_and_pass_2_submits_2_point_5 L257, pass_2_blocked_when_cancellation_not_confirmed_others_unaffected L347, pass_2_blocked_when_open_order_read_fails L373, blocked_symbol_does_not_cancel_its_protective_legs L388, flat_on_post_residual_reread_places_nothing L422, position_reread_failure_is_not_flat L442, query_failure_and_id_absent_are_distinct_outcomes L535, pass_1_observed_complete_cannot_oversell_the_filled_amount L592
- `tests/unit/test_fix128_token_monitor.py`: whole file (236 lines, 12 test functions)
- `tests/unit/test_h13_token_monitor_relatch.py`: whole file (166 lines, 4 test functions)
- `tests/unit/test_auth_recovery.py`: whole file (34 lines, 3 test functions)

## Area 8. Startup, restart and market time

**KNOWN DEFECT, given (provisional):**
- A01 C1: `main.py --interactive` stops with `NameError` and exit 2 (since 05-May-2026); Rama's statement (05-Nov-2026): the system was operated headless.
- A01 C2: a bad live token file ends with exit 2, not the named 6; an accounts.csv problem with exit 1.
- A01 C3: the token-invalidation guard (FIX-062) can never fire.
- A01 C9: a present but unreadable instruments.csv ends with exit 2, not the blocking exit 3.
- A01 C10g: the start-up holiday check can never report a configured holiday in some starts (a start that crosses midnight through a bypass, or a VM not on IST).
- A01 M-33: a short accounts.csv row crashes with exit 2.
- A01 S-11: a configuration change seen by a failed start or a dry-run is never recorded or alerted.
- A01 S-39: a strategy file that is not valid UTF-8 ends with exit 2, not 3; the checks have no error isolation; the description counts 9 of its 16 steps.

**KNOWN DEFECT, contested (not given):** none.

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A01 C17 [1]: The stop signal is set before the close-out finishes.
- A01 C18 [1]: The longest shutdown (84 s, or 99 s with a close-out) exceeds the service's 30 s stop timeout, which the April procedures also expected.
- A01 C41 [3]: No kill check after the second reconciliation.
- A02 V-06 [3]: The auditor swallows errors in its probes, so the A5 boot gate can pass silently, and a skipped group B is shown as PASS
- A12 AR-23 [4]: The in-flight entry recovery in ORC never runs at the committed wiring, because `order_placer` is not passed; the path it replaced is gone and CHECK6 reads PENDING_FILL only, so nothing resolves a timed-out ...

**Qualifying, left out by the cap of five:** A04 CS-08 (4; the same wiring as A12 AR-23), A01 M-08 (4).

**Tests to be read:**

- `tests/unit/test_startup_checks.py`: its helpers and 24 of 67 test functions: detect_cold_no_session_row L238, detect_cold_previous_day L254, detect_halt_hard_kill L270, detect_halt_soft_kill_same_day L291, detect_warm_soft_kill_previous_day_with_shutdown L311, detect_warm_shutdown_found L332, detect_crash_no_shutdown L350, config_hash_first_run_no_previous L480, config_hash_matches_no_change L496, config_hash_differs_changed_files L517, market_holiday_saturday L883, market_holiday_configured_date L896, market_holiday_regular_weekday L908, run_all_missing_config_file_blocks L1025, run_all_config_hash_changed_warns_not_blocks L1078, run_all_halt_scenario_blocks L1142, run_all_market_holiday_warns L1185, check_instrument_cache_size_passes_at_threshold L1233, check_instrument_cache_size_fails_below_threshold L1243, check_instrument_cache_size_none_returns_false L1253, check_instrument_cache_size_custom_min_rows L1263, run_all_blocks_if_instrument_cache_too_small L1274, run_all_passes_with_healthy_instrument_cache L1292, run_all_skips_instrument_cache_when_none L1310
- `tests/unit/test_main.py`: its helpers and 22 of 81 test functions: TestParseArgs.mode_invalid_raises_system_exit L399, TestMainPhaseSequencing.invalid_mode_returns_5 L629, TestMainPhaseSequencing.halt_without_resume_returns_4 L650, TestMainPhaseSequencing.halt_with_resume_calls_resume L659, TestMainPhaseSequencing.startup_checks_failure_returns_3 L671, TestMainPhaseSequencing.config_hash_change_sends_warn_alert L695, TestMainPhaseSequencing.crash_scenario_writes_crash_detected_event L712, TestSubsystemWiring.startup_reconciliation_called_before_threads L875, TestSubsystemWiring.reconciler_kill_switch_active_after_recon_exits_1 L881, TestShutdown.shutdown_event_written L947, TestShutdown.signal_processor_stop_called L956, TestShutdown.store_closed_on_shutdown L961, TestShutdown.clean_shutdown_returns_0 L966, TestFix189ServiceWindow.within_window_midday L1172, TestFix189ServiceWindow.outside_window_overnight L1177, TestFix189ServiceWindow.window_boundaries L1184, TestFix189EodSelfExit.due_false_before_window_end_no_query L1212, TestFix189EodSelfExit.due_true_past_window_and_flat L1220, TestFix189EodSelfExit.due_false_past_window_but_not_flat L1227, TestFix189EodSelfExit.due_false_on_count_error_failsafe L1234, TestFix189EodSelfExit.thread_sets_shutdown_when_flat L1241, TestFix189EodSelfExit.thread_stays_up_when_not_flat L1255
- `tests/unit/test_fix062_token_invalidation.py`: whole file (242 lines, 7 test functions)
- `tests/unit/test_h11_invalidate_token_path.py`: whole file (169 lines, 3 test functions)
- `tests/unit/test_interactive_startup.py`: whole file (317 lines, 19 test functions)
- `tests/unit/test_account_registry.py`: its helpers and 9 of 28 test functions: load_valid_csv L60, load_missing_file_raises L68, load_missing_column_raises L76, load_empty_account_id_raises L86, load_no_primary_raises L96, load_two_primaries_raises L105, get_unknown_account_id_raises L203, paper_capital_zero_for_enabled_raises L326, get_enabled_accounts_empty_if_all_disabled L362
- `tests/unit/test_config_snapshotter.py`: whole file (258 lines, 14 test functions)
- `tests/unit/test_fix131_config_drift.py`: whole file (129 lines, 4 test functions)
- `tests/unit/test_fix135_strategy_config_validation.py`: whole file (82 lines, 6 test functions)
- `tests/unit/test_config_auditor.py`: its helpers and 13 of 57 test functions: TestGroupAContradictions.structure_exit_no_strategies_context_skips_a4 L128, TestGroupAContradictions.a5_delivery_only_book_with_fixed_split_blocks L153, TestGroupAContradictions.a5_does_not_fire_when_both_intents_are_live L164, TestGroupAContradictions.a5_silent_when_conditional_allocation_is_on L179, TestGroupAContradictions.a5_cannot_fire_on_an_ordinary_morning L185, TestGroupAContradictions.a5_silent_when_no_strategy_can_trade L193, TestGroupAContradictions.a5_skipped_without_strategies_context L199, TestGroupAContradictions.a5_is_wired_as_a_boot_gate_not_only_a_preflight_report L204, TestGroupBSingleSource.no_raw_yaml_skips L277, TestGroupFStaleDefault.required_param_is_reported_explicitly_not_skipped L406, TestGroupFStaleDefault.unintrospectable_row_is_reported_not_swallowed L448, TestGroupGCrossField.high_leverage_warns L494, TestReportAndStartup.raise_if_blocked L552

## Area 9. Signal intake

**KNOWN DEFECT, given (provisional):**
- A06 PQ-07: A05 IN-08's A06 side: `_sector_for` asks the instrument cache for `sector_for` and `get_sector`, which do not exist, so it returns "UNKNOWN" for every symbol; all four KNOWN DEFECT conditions hold on A06's own ...
- A14 NC-01: The warning that a signal was too old calls a function that the notifier does not have; it cannot be sent, and the error leaves no trace

**KNOWN DEFECT, contested (not given):** none.

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A06 WI-03 [1]: Shutdown: the receiver's `stop()` neither flushes nor closes the server, nothing waits for requests in progress, and the documented orders conflict
- A06 WD-04 [1]: The re-queue route treats every request that meets a `QUEUE_FULL` row as a retry: a new alert in the same slot revives the earlier signal with the new price and trigger time (A03 R-08's A06 side extended)
- A06 WD-07 [1]: Layer 1, keyed on the symbol alone, refuses another scanner's signal with `IN_PROCESS`, no stored row and a 200 answer; the sources of 17-Apr-2026 conflict on this case
- A06 PQ-04 [1]: FIX-069 retries re-queue at once, although the comment says "15s each" and "reconciler will retry"; each retry re-runs the whole intake and A07 path against the original age; the timeout retry was removed as ...
- A06 EV-04 [4]: Placement timeout: a failing kill-switch call or `TIMEOUT` write sends the reservation to the `PLACEMENT_FAILED` handler, which releases it, against A-2's "do NOT release"

**Qualifying, left out by the cap of five:** A06 EV-01 (4), A06 EV-03 (4), A06 EV-05 (4), A06 EV-08 (4).

**Tests to be read:**

- `tests/unit/test_webhook_receiver.py`: its helpers and 17 of 71 test functions: queue_full_on_individual_signal_returns_503 L402, ms2_queue_full_then_retry_is_accepted_not_duplicate L434, p3s14_store_failure_releases_both_claims L524, p3s14_store_failure_retry_is_accepted_not_duplicate L556, p3s14_store_failure_does_not_abandon_rest_of_batch L598, duplicate_same_fingerprint_same_minute L625, fix036_signals_within_ttl_rejected L649, fix036_signals_after_ttl_accepted L677, fix131_duplicate_across_minute_boundary_rejected_via_db L755, different_scanner_same_symbol_same_minute_accepted L841, symbol_in_flight_returns_in_process L878, in_flight_sweeper_evicts_old_entries L914, fix011_long_running_with_heartbeats_not_evicted L1294, fix011_no_heartbeat_90s_evicted L1338, fix011_evicted_symbol_can_be_readmitted L1373, fix011_update_heartbeat_updates_timestamp L1448, fix011_update_heartbeat_unknown_symbol_noop L1478
- `tests/unit/test_signal_processor.py`: its helpers and 19 of 79 test functions: stop_drains_within_5s L469, expired_signal_rejects L572, order_placer_raises_placement_failed L668, unexpected_exception_placement_failed L687, in_flight_released_on_screener_skipped L832, in_flight_released_on_screener_rejected L853, in_flight_released_on_rejection L878, in_flight_released_on_success L897, in_flight_released_on_placer_exception L917, fix018_in_flight_counter_decrements_on_exception L1557, concurrent_shutdown_cleans_up L1809, fix007_rate_limiter_exhausted_requeues_signal L2144, fix007_rate_limiter_permitted_proceeds_normally L2177, fix007_no_rate_limiter_proceeds_normally L2197, fix048_queue_full_abandons_signal L2213, a2_timeout_no_requeue_keeps_reservation_marks_unknown L2301, a2_ratelimit_still_requeued_regression L2324, a2_timeout_no_duplicate_even_with_throttle_disabled L2347, a2_timeout_parity_paper_and_live L2369
- `tests/unit/test_gate8_sector_toctou.py`: whole file (139 lines, 3 test functions)
- `tests/unit/test_alert_delivery_contract.py`: whole file (249 lines, 12 test functions)

## Area 10. Strategy screening and hard gate

**KNOWN DEFECT, given (provisional):**
- A02 T-01: `validate_strategy` does not raise `ConfigSchemaError` on every failure (S8)
- A07 SX-10: The spread step's "Missing bid/ask -> 0.5" is never applied on the live route, because the adapter sends an empty depth side as 0.0: an empty bid scores 0.0, an empty ask and a crossed quote score 1.0; the ...
- A08 FC-06: Partial and empty results are stored like complete ones: `warm` stores whatever non-empty subset of the intervals came back, and an empty zone set, returning `True`; when the daily series is missing, ...
- A08 FC-07: The prior day is taken by list position: `prior_day_levels` returns the second-to-last daily candle whatever the dates, which is the previous trading day only when the series ends with a candle for the current ...

**KNOWN DEFECT, contested (not given):**
- A08 RT-01: The monitor's elapsed time at the baseline wiring: `_evaluate` subtracts the naive divert time from the aware `time_authority.now_ist`, which by Python's semantics raises `TypeError` at every evaluation, so ...

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A02 T-02 [1]: The S10 cross-check is never requested, while the map's header and the decisions say it runs at startup
- A07 EG-01 [1]: The gate is never fed: no route sends a screened signal to `add()`, so the strategies that the design and their files mark for a pullback wait enter directly, without the wait and without the price re-anchor
- A07 RP-03 [1]: The step pool shared by every screening: at a timeout's rotation, steps that other signals have already queued are cancelled and recorded `ERROR`, so those signals are written `REJECTED_STEP_ERROR` although ...
- A02 K-29 [3]: The entry-gate liquidity check is configured on and never runs
- A07 RP-09 [3]: The circuit-proximity rule is documented as a test of the entry but is given the trigger price, which the processor's own comment says differs from the entry on every signal; for the ten momentum strategies ...

**Qualifying, left out by the cap of five:** A02 T-04 (1), A07 SX-03 (1), A07 SR-06 (4).

**Tests to be read:**

- `tests/unit/test_strategies.py`: its helpers and 14 of 37 test functions: validate_strategy_valid_file_returns_config L238, validate_strategy_invalid_file_raises_config_schema_error L246, validate_strategy_missing_file_raises_config_schema_error L258, load_all_strategies_loads_15 L268, load_all_strategies_corrupt_file_raises_error L283, scan_webhook_map_all_15_strategies_exist L357, scan_webhook_map_missing_strategy_raises_error L371, loader_empty_dir_raises_error L518, scan_strategy_errors_all_valid_is_silent L545, scan_strategy_errors_missing_direction_named L555, scan_strategy_errors_invalid_direction_named L571, scan_strategy_errors_multiple_bad_all_listed L584, scan_strategy_errors_non_direction_failure_covered L602, scan_strategy_errors_never_raises_on_garbage L613
- `tests/unit/test_step_executor.py`: its helpers and 12 of 51 test functions: step1_volume_above_threshold_returns_one L110, step1_volume_below_threshold_returns_zero L119, step1_avg_volume_zero_returns_zero L128, step1_avg_volume_missing_returns_zero L137, step8_spread_within_threshold_returns_one L357, step8_wide_spread_returns_zero L366, step8_bid_ask_missing_returns_neutral L375, fix043_stale_ltp_uses_mid_price_not_ltp L388, fix043_zero_spread_when_bid_equals_ask L403, fix043_zero_mid_price_returns_neutral_no_crash L414, exception_in_step_gives_zero_status_error_logged L486, run_all_does_not_raise_on_step_exception L517
- `tests/unit/test_ms3_step_timeout_bounds_caller.py`: whole file (185 lines, 8 test functions)
- `tests/unit/test_entry_gate.py`: its helpers and 13 of 55 test functions: add_inserts_entry L254, add_duplicate_raises L266, add_while_gate_stopped L333, price_hit_long_in_zone L346, concurrent_add_remove_no_races L849, poll_loop_releases_price_hit L952, poll_loop_releases_timeout L978, b2_add_persists_gate_state_row L1035, b2_release_deletes_gate_state_row L1054, b2_rehydrate_restores_watchlist L1067, b2_rehydrate_idempotent L1097, b2_rehydrate_called_by_start L1112, b2_rehydrate_skips_malformed_row L1127
- `tests/unit/test_secondary_screener.py`: its helpers and 4 of 24 test functions: circuit_hit_gives_zero_circuit_check L226, quote_fn_raises_returns_skipped_quote_unavailable L331, market_data_provided_quote_fn_not_called L359, step_executor_exception_returns_rejected_step_error L373
- `tests/unit/test_hard_gate.py`: its helpers and 10 of 18 test functions: gate_at_circuit_rejects L45, gate_circuit_proximity_rejects L51, gate_stale_rejects_beyond_60s L57, gate_fresh_and_feasible_passes L65, gate_missing_triggered_at_admits L71, gate_liquidity_is_noop L77, gate_proximity_matches_relocated_function L84, rescaled_total_drops_gate_steps L98, enforce_gate_rejects_at_circuit_before_scoring L198, enforce_gate_rejects_stale L204
- `tests/unit/test_sr_v2_zone_cache.py`: whole file (118 lines, 7 test functions)
- `tests/unit/test_sr_v2_monitor.py`: whole file (206 lines, 9 test functions)
- `tests/unit/test_sr_detector_units.py`: whole file (199 lines, 17 test functions)
- `tests/unit/test_fix134_liquidity_check.py`: whole file (244 lines, 24 test functions)

## Area 11. Database and migrations

**KNOWN DEFECT, given (provisional):**
- A03 J-06: `backup_retention.py`: the report log lines and every audit line are emitted at INFO with no handler configured, against "Audit is LOG-ONLY"
- A03 J-12: The drill's documented exit code 2 ("no backups found") is never produced
- A03 U-03: `check_vm_state.py --health`: "Signals (last 10 min)" compares IST offset text with UTC SQLite text
- A03 U-07: `eod_cleanup.py` step 2 stamps `orders.updated_at` with host-local SQLite text, not ISO-8601 IST
- A03 U-12: `trade_journal.py`: the MFE query names `trade_excursions.created_at`, a column no committed schema has
- A03 U-13: Dashboard `last_successful_order` selects `orders.symbol`, a column no committed schema has
- A03 U-14: `gemini_premarket_brief.py`: the strategy-state query names three columns `strategy_metrics` does not have
- A03 Z-02: `db_retention.py` logs through an unconfigured logger: the dry run reports nothing, and the cron log carries only undated error lines

**KNOWN DEFECT, contested (not given):** none.

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**
- A03 Q-08 [2]: The `needs_review` latch has a clear operation in the API but no code path clears it
- A03 R-02 [4]: Raw `trades` status writes without a from-state predicate: the trigger stops only terminal origins, by design, so edges outside the documented transition map remain possible under races
- A03 R-05 [4]: EOD broker-first sequences record a database failure after a successful broker action in three different ways, one of them contrary to its own docstring
- A03 R-07 [4]: Reconciler check 6 marks a trade FAILED without a from-state predicate and releases its capital whether or not the mark was written
- A03 Z-01 [4]: `fm_ledger` rows are deleted after 365 days, while the schema says they are never deleted

**Qualifying, left out by the cap of five:** A03 P-05 (4), A03 P-11 (4), A03 Q-06 (4), A03 U-06 (4), A03 H-13 (4).

**Tests to be read:**

- `tests/unit/test_migrations.py`: its helpers and 5 of 15 test functions: fresh_build_is_latest_version L81, migration_preserves_data_and_adds_check L105, migration_idempotent L121, migration_failsafe_on_violating_legacy_data L132, fresh_and_migrated_table_ddl_converge L337
- `tests/unit/test_migration_guard.py`: whole file (115 lines, 6 test functions)
- `tests/unit/test_terminal_state_write_guard.py`: whole file (418 lines, 16 test functions)
- `tests/unit/test_backup_retention.py`: whole file (245 lines, 15 test functions)
- `tests/unit/test_db_retention.py`: whole file (155 lines, 8 test functions)
- `tests/unit/test_check_vm_state_reset_removed.py`: whole file (134 lines, 5 test functions)
- `tests/unit/test_fix133_trade_journal.py`: whole file (153 lines, 5 test functions)
- `tests/unit/test_fix135_eod_cleanup.py`: whole file (346 lines, 14 test functions)
- `tests/unit/test_gemini_premarket_brief.py`: whole file (297 lines, 25 test functions)
- `tests/unit/test_state_store.py`: its helpers and 15 of 84 test functions: schema_creates_all_tables L82, schema_version_matches_expected L106, schema_initialization_is_idempotent L130, transaction_commit_persists_data L144, transaction_rollback_on_exception L157, foreign_keys_enforced L228, get_stuck_exiting_trades L1148, revert_exiting_to_open L1179, mark_trade_manually_closed_accepts_exiting L1198, mark_trade_manually_closed L1279, mark_trade_manually_closed_returns_bool L1295, bl3_sum_fm_ledger_margin_delta_unknown_rid_returns_zero L1927, bl3_sum_fm_ledger_margin_delta_sums_signed L1944, get_fm_ledger_for_date_returns_rows_chronologically L2323, fm_ledger_order_is_total_not_merely_by_timestamp L2355

## Area 12. The tests that keep a test run away from the network and from real data

**KNOWN DEFECT, given (provisional):** none in the approved records.

**KNOWN DEFECT, contested (not given):** none.

**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):** no qualifying finding in the approved records.

**Qualifying, left out by the cap of five:** none.

**Tests to be read:**

- `tests/unit/test_no_outbound_network_from_tests.py`: whole file (122 lines, 6 test functions)
- `tests/unit/test_no_real_data_store_from_tests.py`: whole file (92 lines, 9 test functions)
- `tests/unit/test_real_artifact_dir_guard.py`: whole file (129 lines, 11 test functions)
- `tests/unit/test_sentinel_isolation.py`: whole file (49 lines, 3 test functions)
- `tests/unit/test_instance_lock.py`: its helpers and 10 of 20 test functions: TestSingleInstanceAcrossProcesses.p1_second_concurrent_instance_is_refused L139, TestSingleInstanceAcrossProcesses.p2_restart_after_crash_is_not_blocked L150, TestSingleInstanceAcrossProcesses.holder_child_exits_when_its_parent_goes_away L167, TestSingleInstanceAcrossProcesses.p2_restart_after_clean_exit_works L191, TestSingleInstanceAcrossProcesses.p2_live_but_unrelated_pid_in_file_does_not_block L198, TestSingleInstanceAcrossProcesses.lock_is_not_advisory_only_between_the_two_layers L207, TestLockSocket.lock_socket_does_not_set_so_reuseaddr L227, TestLockSocket.port_conflict_releases_the_file_lock L241, TestIntegrationMainGuards.lock_then_port_check_sequence L364, TestIntegrationMainGuards.lock_prevents_second_acquire L371

## KNOWN DEFECT findings outside the twelve areas (not compared)

- A02 F-20 (given): The revert script's "TEMP" test is a substring test: it matches the word "ATTEMPT" and the comment the script itself writes
- A08 SC-01 (given): The export cannot produce its CSV: by reading, its real wiring stops at an import (if one raises where it runs) or else at L139 ...
- A08 VO-08 (contested): The guard and manual runs: `_cron_main`'s docstring and its commit say the guard is outside `main()` so that a manual run on a ...
- A08 XW-02 (contested): The four A08 V2 objects never register with the effect telemetry, so the census would print "NEVER-CONSTRUCTED [expected]" for ...
- A14 DV-02 (contested): With the switch off a message that nobody sent counts as delivered: the watcher marks waiting files as delivered, and two ...
- A14 SV-01 (given): A report that carries the word `WARN` goes out as CRITICAL when the watcher sends it by Telegram
- A14 WT-01 (given): Without the mail password the watcher neither refuses to start nor counts a mail error: it breaks off at the first alert, again ...
- A14 WT-05 (contested): The limit of 30 seconds does not end the pass: the watcher goes on waiting until its last mail thread is finished, and a mail ...
- A15 MD-01 (given): Three of the seven sampled metrics (memory, threads and open files) describe the measuring script itself, neither the machine nor ...
- A15 SM-01 (given): The evening check takes a trade only by the day it was opened, so a position held overnight never has its result in any evening ...
- A15 TW-01 (given): When the check of the day's six stages fails, the control tower stores and shows the stages as OK
- A15 TW-04 (contested): A finding whose text holds a figure becomes a new one when the figure changes: the message is sent again and a person's ...
- A15 XR-01 (given): For a trade held over three or more trading days the days in between are neither fetched nor missed, and the result is stored as ...
- A16 CW-01 (contested): The texts say that the officer shows a bad functional status and a dead e-mail path; both checks stand in a function that only ...
- A16 CW-14 (contested): "Persistent=true catches a missed run after downtime": a run that is made up on a later day judges that day, not the missed one
- A16 CW-17 (contested): `--check-change` reports a difference when there is none and misses real ones: a disabled job counts as missing, shell jobs are ...
- A16 CW-20 (contested): When the strategy table of the briefing cannot be built, no line says so, and the evening's line on the sizing mode names the ...
- A16 CW-21 (contested): A report that is made for a past day takes the newest sign since that day, so later runs count as that day's
- A16 JR-02 (contested): The guard's texts promise that a run by hand works on any day, but the entry that a run from the shell uses is the guarded one, ...
- A16 JR-07 (contested): `evidence_backup` is declared `monitored: true` and writes no heartbeat, so every report of the officer is CRITICAL and every ...
- A16 JR-08 (contested): Monitored jobs end without a heartbeat in cases that are no failure or that are a named failure, so the watchers report "missed" ...
- A16 JR-15 (contested): The lock of `reconstruct_excursions` trusts a process number: after a killed run another program with that number counts as a ...
- A16 JR-18 (contested): The canary looks at its five paths twice in one run and stores only the second look: a restart loop that its own message reports ...
- A16 SD-07 (contested): The crontab's own header says that a guard rejects a crontab edited by hand; that guard is not installed by default, and as it ...
- A17 DH-05 (contested): The scanner before a commit does not look at everything that its text names: renamed files, comment lines and unreadable files ...
- A17 SE-01 (contested): The unit of the security watcher forbids new privileges, and three of the watcher's questions are asked through `sudo`; under the ...
- A17 SE-03 (contested): The approval of a log-in key also accepts, without naming them, every other change that the monitor has not yet reported
- A17 SE-12 (contested): Several of the monitor's rules for reading text cut or widen what they compare: the names of conditions, IPv6 addresses, `sudo` ...
- A17 UN-06 (contested): Read in the tool's source, the log rotation file removes each log, as A03 E-05 supposed, but only at the second daily run that ...
- A20 TR-01 (contested): The result file holds no result of the day: each phase that writes replaces the overall status, the counts and both lists with ...
