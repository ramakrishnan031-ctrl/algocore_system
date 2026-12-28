# A19 STUDY evidence: the test functions by file

**Status:** APPROVED — evidence for the A19 STUDY, approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81). Checked by Claude against its sources in a separate pass (the STUDY, section 1.5, with its limits); no independent helper checked it (D-80, D4); passed, with the STUDY, by ChatGPT's step-5 review (28-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A19 opening commit was verified (D-80). Revision 1, 2026-12-28: made again after ChatGPT's review: set-aside tests by name only. Approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81): status marked APPROVED; content unchanged.
**Purpose:** Every test function that pytest finds by name in the files of A19, with its line, and the production files that the test file names. Of the 34 set-aside files (A18, D-77) the names of the tests only.
**Source:** the committed files at `970aabf3`, listed by the inventory program (`A19_INVENTORY_PROGRAM_2026-12-27.txt`). A name is no proof of what a test checks: whatever is taken from this list alone is "inferred from the name".
**Related documents:** `A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md`.

`test_` at the start of each name is left out. The number is the line. "x3" = three cases by a literal parameter list. "Names" = production files that the test file imports, patches or names by path; "set aside" = nothing but the test names was taken (FI-S005). A class name of 32 or more letters and digits is written with a hyphen after its first number, because the project's validator takes such a word for a key.

## `tests/core/test_config_validator.py`

Names: core/config_validator.py, core/exceptions.py

TestConfigValidatorBasics.register_and_get_tracks_access 22; unaccessed_key_in_report 34; get_without_register_still_tracks 44; access_count_increments 54; disable_skips_tracking 68; reset_clears_state 78; TestConfigValidatorDrift.drift_detected_when_values_differ 93; no_drift_when_values_match 105; TestValidateAll.validate_all_passes_when_all_accessed 119; validate_all_strict_raises_on_unaccessed 129; validate_all_non_strict_warns_only 141; validate_all_raises_on_drift 148; validate_all_idempotent 159; validate_all_disabled_is_noop 168; TestRegisterFromAppConfig.register_from_simple_model 180; TestGlobalSingleton.singleton_available 221; singleton_reset_works 225.

## `tests/crash_test/test_ct_guard_invariant.py`

Names: none

no_raw_sqlite_connect_outside_the_guard 99; no_live_db_path_literal_outside_the_guard 118; statestore_is_never_handed_a_live_path 138; invariant_detects_a_planted_bypass 162; scan_actually_covers_the_harness 192.

## `tests/crash_test/test_ct_harness_safety.py`

Names: tests/crash_test/ct_utils.py

old_ambiguous_db_path_constant_is_gone 40; import_acquires_no_writable_live_handle 53; guard_refuses_live_db_absolute 89; guard_refuses_live_analytics_db 94; guard_refuses_live_db_via_relative_path 99; guard_refuses_live_db_via_dotdot_path 106; guard_refuses_live_wal_and_shm_siblings 112; guard_refuses_live_db_via_symlink 119; guard_refuses_live_db_via_hardlink 132; guard_refuses_env_override_pointing_at_live 157; env_override_is_actually_read 170; get_db_connection_writable_refuses_live 186; guard_allows_a_scratch_path 192; harness_can_do_destructive_work_on_scratch 199; readonly_live_access_still_allowed 236; live_db_untouched_by_harness_suite 258.

## `tests/crash_test/test_ramcoind_oversell_prevented.py`

Names: core/time_authority.py, tests/unit/test_order_reconciler.py, tests/unit/test_ramcoind_dup_exit_fix.py

layer2_dedupe_prevents_oversell 80 x2; layer1_g5b_places_no_duplicate_in_race 114 x2; layer2_dedupe_prevents_overbuy_on_short 146 x2.

## `tests/integration/test_alerts_pipeline.py`

Names: alerts/critical.py, alerts/telegram_notifier.py, capital/fund_manager.py, scripts/alert_watcher.py

TestAlertsPipeline.critical_send_then_watcher_delivers 74; telegram_failure_watcher_still_delivers 102; no_double_send_on_second_watcher_run 129; sentinel_json_content_matches_alert 151.

## `tests/integration/test_emergency_exit_chain.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, broker/product_resolver.py, broker/zerodha_adapter.py, config/broker_costs.yaml, core/config_loader.py, core/events.py, core/state_store.py, core/time_authority.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py, orders/order_protocol_co.py, orders/order_protocol_limit.py, orders/price_math.py

emergency_exit_chain_composes 136.

## `tests/integration/test_end_to_end_smoke.py`

Names: core/config_loader.py, core/events.py, core/time_authority.py, orders/eod_squareoff.py, orders/order_reconciler.py, tests/integration/conftest.py

TestScenario1HappyPath.happy_path_signal_reaches_placed_status 126; happy_path_creates_trade_row 162; TestScenario2ScreenerRejection.screener_rejection_status 192; TestScenario3RiskRejection.risk_rejection_max_open_positions 266; TestScenario4Dedup.dedup_second_signal_rejected 326; TestScenario5KillSwitch.kill_switch_rejects_webhook 363; TestScenario6EodSquareoff.eod_fire_now_succeeds_in_paper_mode 390; TestScenario7-ReconcilerManualClose.reconciler_marks_trade_closed_manual 489; reconciler_writes_reconciliation_log 509; TestPhaseAExitGate.long_happy_path_full_lifecycle_capital_accounting 700; short_happy_path_locks_ef3_direction_aware_release 752.

## `tests/integration/test_fix190_incident_replay.py`

Names: broker/position_helpers.py, core/exceptions.py, orders/order_protocol_limit.py

replay_bugD_tgt_above_circuit_is_clamped_and_placed 68; replay_bugC_tgt_reject_stays_sl_protected_no_cascade 82; replay_bugA_already_flat_fires_no_second_exit 98.

## `tests/integration/test_full_signal_flow.py`

Names: core/events.py, core/exceptions.py, reports/daily_report.py, tests/integration/conftest.py

TestHappyPathFullLifecycle.happy_path_signal_to_close 260; happy_path_no_orphaned_orders 296; happy_path_no_naked_positions 313; happy_path_daily_report_generates 322; TestSadPathRiskRejection.risk_rejection_max_open_positions 385; TestSadPathBrokerRejection.broker_rejection_releases_capital 457; TestSadPathSlHit.sl_hit_negative_pnl 531.

## `tests/integration/test_hard_kill_flatten_chain.py`

Names: broker/zerodha_adapter.py, capital/kill_switch.py, core/events.py, core/exceptions.py, core/state_store.py

hard_kill_flatten_chain_composes 114.

## `tests/integration/test_hardening_scenarios.py`

Names: capital/position_sizer.py, core/market_windows.py, orders/shadow_tracker.py, screening/entry_gate.py, signals/webhook_receiver.py, tests/integration/conftest.py, tests/integration/test_full_signal_flow.py, utils/startup_checks.py

TestGate8SectorToctouWired.effective_sector_margin_folds_live_reservation 86; approve_rejects_only_because_of_the_reserved_not_placed_fold_in 111; TestMs5ShadowInningWired.gate_resume_blocked_by_active_shadow_inning 183; TestMs2QueueFullRecoveryWired.queue_full_then_drain_then_retry_recovers 238; TestS4-AuthenticatedHealthStillBootsWired.boot_self_check_passes_against_authenticated_health 301.

## `tests/integration/test_q9_capital_invariant_wired.py`

Names: core/events.py, core/exceptions.py, core/time_authority.py, tests/integration/conftest.py, tests/integration/test_full_signal_flow.py

TestCapitalInvariantWired.invariant_holds_at_every_stage_of_a_losing_round_trip 230; invariant_holds_through_a_winning_round_trip 246; rejected_signal_moves_no_capital 264; invariant_holds_with_concurrent_positions_across_strategies 291; TestContractInvariant.reader_equals_independent_ground_truth 372; the_double_counted_costs_discrepancy_is_gone_and_stays_gone 384.

## `tests/integration/test_q9_consecutive_losses_wired.py`

Names: capital/risk_engine.py, core/config_loader.py, core/time_authority.py, tests/integration/conftest.py, tests/integration/test_q9_daily_loss_limit_wired.py, tests/integration/test_q9_post_restart_capital_wired.py

TestTheStreakMechanics.each_losing_close_advances_the_streak_by_exactly_one 150; the_loss_sizing_actually_stays_inside_both_daily_limits 163; a_winning_close_resets_the_streak_to_zero 188; a_loss_after_a_win_starts_a_fresh_streak_not_a_resumed_one 204; the_streak_is_scoped_to_today 217; TestTheGateItself.at_the_threshold_the_next_signal_is_rejected_consecutive_losses 249; at_threshold_minus_one_the_gate_does_not_fire 269; after_a_win_breaks_the_streak_trading_resumes 284; TestSurvivesRestart.the_streak_is_identical_after_a_restart 312; the_gate_still_fires_on_the_restored_streak 326; TestParityAndReachability.the_gate_has_no_paper_or_live_branch 351; the_streak_has_exactly_one_data_source 374; production_config_leaves_the_gate_reachable 389.

## `tests/integration/test_q9_daily_loss_limit_wired.py`

Names: core/events.py, core/time_authority.py, tests/integration/conftest.py, tests/integration/test_full_signal_flow.py

TestDailyLossLimitWired.daily_loss_limit_both_halves_positive_and_negative 267.

## `tests/integration/test_q9_killswitch_lastmile_wired.py`

Names: core/exceptions.py, tests/integration/conftest.py, tests/integration/test_full_signal_flow.py

TestKillSwitchLastMileWired.kill_armed_inside_toctou_window_blocks_before_broker 129; same_signal_dispatches_when_kill_is_clear 192; kill_armed_before_place_is_caught_by_the_earlier_check 209.

## `tests/integration/test_q9_live_seed_mc1_wired.py`

Names: capital/fund_manager.py, core/time_authority.py, main.py, tests/integration/conftest.py, tests/integration/test_q9_daily_loss_limit_wired.py

TestNoBrokerReachable.the_stub_broker_is_not_an_adapter_and_holds_no_credentials 174; the_wired_fixture_never_builds_a_real_client 183; no_test_constructs_a_real_client_or_reads_live_credentials 201; the_guard_would_catch_the_real_doors_but_not_exception_imports 223; TestLiveSeedCancellation.live_seed_lands_total_exactly_on_broker_net 244; without_the_subtraction_todays_pnl_is_counted_twice 282; with_no_realized_pnl_the_subtraction_is_a_noop 301; the_capital_picture_quantity_by_quantity 316; TestParityBothDirections.paper_and_live_seeds_each_land_correctly 352; TestParityStructural.both_modes_use_the_same_restore_function 383; TestSharedHelper.the_carryover_equals_exactly_what_phase_2_re_applies 446; the_reset_pnl_row_cannot_reach_the_cancellation 463; the_rehydrate_reader_call_is_observational_only 526; both_sides_still_call_the_shared_helper 592.

## `tests/integration/test_q9_post_restart_capital_wired.py`

Names: capital/fund_manager.py, capital/kill_switch.py, core/events.py, core/exceptions.py, core/time_authority.py, main.py, tests/integration/conftest.py, tests/integration/test_full_signal_flow.py, tests/integration/test_q9_daily_loss_limit_wired.py

TestRestorationCoreScenario.open_position_and_realized_pnl_are_restored_quantity_by_quantity 239; the_reader_still_agrees_with_the_snapshot_after_restart 288; TestDailyLossSurvivesRestart.realized_pnl_is_identical_after_a_restart 314; the_limit_still_enforces_on_the_restored_value 338; TestKillStateSurvivesRestart.a_same_day_kill_is_still_armed_after_a_restart 397; a_prior_day_kill_is_auto_cleared_by_the_restart 432; the_restored_kill_still_blocks_an_entry_at_the_last_mile 463; TestPendingReservationIsNotCarried.a_pending_reservation_is_released_not_restored_and_not_lost 536; TestIdempotency.two_boot_cycles_produce_identical_state 582; rehydrate_is_not_idempotent_within_one_instance 601; TestParity.rehydrate_has_no_mode_branch 635; the_live_seed_still_subtracts_the_carryover 650; there_is_exactly_one_restore_call_site 687.

## `tests/integration/test_q9_sizing_floors_caps_wired.py`

Names: broker/zerodha_adapter.py, capital/performance_allocator.py, capital/position_sizer.py, main.py, signals/signal_processor.py, tests/integration/conftest.py, tests/integration/test_full_signal_flow.py

TestSizingIsWired.a_real_signal_reaches_the_sizer_and_concentration_binds 264; position_value_stays_within_the_concentration_cap 329; TestClampArms.risk_arm_binds_only_when_the_stop_is_wide 357; capital_arm_binds_only_when_the_bucket_is_nearly_exhausted 391; the_tier_multiplier_actually_scales_the_quantity 434; concentration_arm_rejects_a_price_above_the_cap 477; TestZeroMultiplierSkip.zero_multiplier_places_nothing_and_leaks_no_capital 519; a_positive_multiplier_does_not_skip 562; a_negative_tier_multiplier_is_treated_as_zero 579; TestFloorVersusCaps.the_floor_engages_but_never_exceeds_the_binding_arm 607; the_floor_never_exceeds_a_cap_across_the_price_range 645 x3; below_min_rejects_rather_than_placing_a_zero_quantity 670; TestRejectGuards.invalid_sl_distance_rejects_before_any_division 694; qty_explosion_guard_rejects_an_absurd_risk_arm 709; lot_skew_rejects_when_rounding_wastes_too_much 730; position_value_cap_rejects_when_it_can_be_reached 748; TestTwoTimesMultiplierCeiling.a_multiplier_above_one_exceeds_every_clamp_arm 804; the_ceiling_itself_is_exactly_two_times_raw 846; perf_weight_is_never_wired_in_production 874; TestParity.the_sizer_has_no_mode_branch 924; there_is_exactly_one_sizing_call_site_on_the_entry_path 937.

## `tests/unit/test_a1e1_orphan_recovery.py`

Names: core/ids.py, core/state_store.py, orders/order_manager.py, orders/order_reconciler.py

correlate_match_single_entry_side 33; correlate_absent_when_no_tag_match 39; correlate_side_filter_excludes_exit_leg 44; correlate_short_entry_is_sell 51; correlate_collision_narrowed_to_match 57; correlate_ambiguous_when_unnarrowable 67; correlate_bad_direction_is_absent 76; adopt_recovery_to_open_wins_once 104; adopt_from_pending_crash_state 112; adopt_refuses_non_recovery_state 117; fail_recovery_wins_once_and_guards 122; fail_refuses_open_trade 129.

## `tests/unit/test_a1e1_recovery_matrix.py`

Names: broker/zerodha_adapter.py, capital/fund_manager.py, core/events.py, core/exceptions.py, core/ids.py, core/schema.sql, core/state_store.py, orders/order_manager.py, orders/order_reconciler.py

TestCapitalCorrectness.timeout_complete_reuses_existing_reservation 134; timeout_complete_commit_is_exactly_once 151; timeout_open_retains_reservation 163; timeout_absent_releases_live_reservation 177; crash_complete_restores_reserve_then_commits 189; crash_open_restores_reserve_only 208; crash_absent_closes_ledger_without_double_release 226; TestRecoveryMatrix.row01_timeout_open_defers 336; row02_timeout_filled_adopted 351; row03_crash_filled_adopted 373; row04_absent_failed_only_after_budget 389; row05_human_order_not_adopted 409; row06_hard_kill_flattens 420; row07_idempotent_adoption 439; row08_broker_unreachable_defers 454; row09_partial_then_cancel_adopted_at_filled_qty 474; row09b_resting_partial_defers 491; row10_ambiguous_no_blind_adopt 505; row11_paper_parity_via_real_adapter 526; row12b_adopt_then_g5b_places_sl_same_cycle 557; row12_rejected_entry_failed 584.

## `tests/unit/test_a3_entry_kill_recheck.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, capital/kill_switch.py, core/events.py, core/exceptions.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py, orders/order_protocol_co.py, orders/order_protocol_limit.py, tests/unit/test_order_placer.py

t1_midplace_softkill_rejects_before_submit 124; t2_kill_during_429_backoff_rejects_on_retry 155; t3_happy_path_places_normally_when_kill_inactive 181; t4_parity_both_modes_reject 207 x2.

## `tests/unit/test_account_registry.py`

Names: core/account_registry.py, core/exceptions.py

load_valid_csv 60; load_missing_file_raises 68; load_missing_column_raises 76; load_empty_account_id_raises 86; load_no_primary_raises 96; load_two_primaries_raises 105; row_types_correct 118; row_is_frozen 133; is_primary_true_parsed 145; is_primary_false_parsed 153; primary_returns_correct_row 166; primary_field_values 178; get_known_account_id 193; get_unknown_account_id_raises 203; all_accounts_load_order 217; all_accounts_returns_copy 228; count_single_account 242; count_two_accounts 250; is_primary_variants 262; is_primary_case_insensitive 274; new_columns_parsed_correctly 290; paper_capital_is_float 304; enabled_bool_variants 312; paper_capital_zero_for_enabled_raises 326; paper_capital_zero_for_disabled_ok 339; get_enabled_accounts_returns_only_enabled 352; get_enabled_accounts_empty_if_all_disabled 362; f1_accounts_csv_paper_capital_50k 378.

## `tests/unit/test_agy_runner.py`

Set aside (D-77): test names only.

TestGetAgyBin.from_env_var 24; fails_loudly_when_not_found 31; TestIsQuotaError.detects_each_pattern 41; normal_output_returns_false 44; empty_returns_false 47; none_returns_false 50; TestRunAgy.returns_none_on_quota_error 57; returns_output_on_success 68; passes_input_data_as_stdin 79; skip_permissions_flag_present_by_default 90; skip_permissions_flag_absent_when_disabled 101; TestRunWithCascade.cascade_falls_through_on_quota 112; cascade_returns_none_when_all_exhausted 119; forbidden_models_never_called 125; tier2_never_calls_claude 134; TestConvenienceFunctions.watchman_uses_tier2 144; trade_coach_uses_tier1 152.

## `tests/unit/test_alert_delivery_contract.py`

Names: alerts/delivery.py, capital/kill_switch.py, orders/order_placer.py

helper_returns_true_and_records_delivered_on_success 87; helper_records_failed_when_the_notifier_reports_failure 98; helper_NEVER_raises_when_the_notifier_raises__and_records_failed 108; helper_reuses_the_audit_send_vocabulary__no_second_vocabulary 121; a_missing_notifier_records_suppressed_and_never_raises 128; the_recorder_itself_cannot_raise 136; no_alert_is_emitted_about_the_failed_alert 152; kill_switch_exit_failure_alert_records_delivered 191 x2; kill_switch_alert_failure_does_NOT_break_the_kill_path 199 x2; kill_switch_exit_and_kill_logic_stay_OUTSIDE_the_swallow 209; order_placer_emergency_exit_alert_is_recorded_and_cannot_break_the_exit 226; both_phase0_sites_use_the_recorded_helper 242.

## `tests/unit/test_alert_delivery_phase1.py`

Names: alerts/delivery.py, data/live_feed.py, main.py

feed_death_records_delivered_when_the_alert_lands 101 x2; feed_death_SOFT_KILL_still_fires_when_the_notifier_RAISES 110 x2; feed_death_soft_kill_is_ordered_BEFORE_the_alert 122; eod_defer_alert_uses_the_contract_and_ignores_its_result 138; eod_defer_decision_is_taken_BEFORE_the_alert 150; eod_clean_shutdown_alert_is_NOT_converted_in_phase_1 160; no_second_mechanism_was_invented 175; suppressed_means_no_delivery_was_attempted_and_nothing_else 181; phase_1_did_not_touch_the_out_of_scope_sites 196.

## `tests/unit/test_alert_delivery_phase2.py`

Names: alerts/delivery.py, scripts/alert_watcher.py, tests/unit/test_alert_watcher.py

TestPhase2FallbackBatch.a_raising_notifier_does_NOT_escape_the_batch 97; one_raising_sentinel_does_not_abort_the_REST_of_the_batch 107; a_working_notifier_still_delivers_and_records 119; no_notifier_is_still_all_stuck_and_never_raises 129; TestPhase2ExitCodeContract.exit_code_stays_ZERO_when_the_telegram_fallback_fails 160; the_degraded_marker_is_written_even_when_telegram_raises 167; the_attempt_counters_are_still_saved 176; the_sentinel_survives_so_the_next_pass_retries 181; TestPhase2ContractAndPractice.no_second_mechanism_was_invented 188; the_batch_RUNS_on_a_bare_stub__the_carried_countermeasure 196; alert_watcher_is_a_CRON_path_and_mode_independent 209.

## `tests/unit/test_alert_direction_eod_29jun.py`

Names: orders/eod_squareoff.py, orders/order_placer.py, signals/signal_processor.py

eod_long_short_split_totals_match_overall_wl 55; eod_best_worst_carry_direction_and_reason 63; eod_strategy_emoji_and_per_trade_detail 70; eod_preserves_existing_fields 83; eod_human_untracked_note 91; eod_exit_tag_mapping 97; signal_alert_direction_line_first_long 134; signal_alert_direction_normalises_buy_sell 141; order_placed_body_direction_line_first 148.

## `tests/unit/test_alert_send_audit_trail.py`

Names: alerts/telegram_notifier.py

delivered_is_recorded_as_delivered 62; a_failed_delivery_is_recorded_as_failed_not_as_sent 73; a_suppressed_send_is_distinguished_from_a_delivered_one 84; the_disabled_branch_is_audited_too 93; every_severity_tier_is_audited 111; an_audit_failure_cannot_break_the_send 121; the_audit_is_a_LOG_and_never_raises_an_alert 140.

## `tests/unit/test_alert_watcher.py`

Names: alerts/critical.py, capital/fund_manager.py, core/time_authority.py, scripts/alert_watcher.py

TestF1SmtpRobustness.digest_auth_fail_falls_back_to_telegram_no_crash 111; backoff_skips_dead_smtp_and_still_delivers 135; healthy_send_resets_backoff_and_clears_marker 154; TestRunLoop.loop_runs_max_iters 189; loop_writes_heartbeat 197; loop_stops_on_auth_error_no_spin 207; loop_stops_when_event_preset 215; write_heartbeat_none_is_noop 223; write_heartbeat_unwritable_is_non_fatal 226; TestRunLoopFunctional.loop_stays_up_across_real_clean_passes 252; loop_survives_smtp_auth_via_telegram_fallback 266; TestRunOnceBasic.no_sentinels_exits_0 297; smtp_success_sentinel_renamed_delivered 305; multiple_sentinels_all_delivered 316; multiple_sentinels_processed_in_mtime_order 326; TestDryRun.dry_run_does_not_send 361; dry_run_does_not_rename 369; TestSmtpFailureHandling.smtp_failure_increments_counter 392; counter_reaches_max_marks_failed 406; counter_persisted_across_invocations 419; counter_cleared_after_delivery 431; smtp_auth_error_no_longer_crashes 444; a2_smtp_send_timeout_increments_counter 461; TestCorruptSentinel.corrupt_json_marked_failed 500; TestLockFile.lock_created_and_released 526; live_pid_blocks_second_acquire 533; dead_pid_stale_lock_proceeds 542; TestEmailBuilding.subject_format 565; body_contains_all_fields 576; multiple_recipients_in_to_field 591; TestAttemptCounter.load_nonexistent_returns_empty 615; save_and_load_roundtrip 619; prune_removes_entries_not_in_pending 625; prune_keeps_pending_entries 635; TestWatcherLog.log_file_created 659; TestDigestEmail.two_flags_sends_individual_emails 695; five_flags_sends_one_digest 711; digest_marks_all_flags_delivered 740; build_digest_email_contains_all_alerts 760; threshold_configurable 795.

## `tests/unit/test_auth_recovery.py`

Names: broker/auth_recovery.py, core/exceptions.py

classify 20 x8; classify_accepts_exception_object 24; build_body_has_ip_steps_and_self_recovery 29.

## `tests/unit/test_b1_consumer_health_unblocked.py`

Names: core/time_authority.py, data/live_feed.py

consumer_health_check_runs_when_no_tick_has_ever_arrived 80; healthy_consumer_thread_is_not_restarted 100; no_consumer_thread_yet_is_a_no_op 114; tick_age_watchdog_stays_silent_when_no_tick_ever_arrives 129; tick_age_watchdog_still_fires_once_ticks_have_been_seen 151; parity_paper_mode_starts_no_watchdog_and_has_no_consumer_thread 173.

## `tests/unit/test_b1_reconciler_mtm.py`

Names: orders/order_reconciler.py, tests/unit/test_fund_manager.py

b1_refresh_populates_unrealized_from_ltp 68; b1_refresh_prunes_closed_trade_any_path 83; b1_refresh_quote_outage_marks_unavailable 96; b1_refresh_no_usable_quote_marks_unavailable 112; b1_refresh_empty_open_set_is_fresh_zero 125; b1_parity_same_compute_paper_and_live 136.

## `tests/unit/test_backfill_closure_source_w8.py`

Names: core/state_store.py, scripts/backfill_closure_source_w8.py, tests/unit/test_order_reconciler.py

it_refuses_on_schema_44_where_the_column_does_not_exist 74; a_trade_with_two_completed_legs_refuses_rather_than_picking_one 87; dry_run_is_the_default_and_writes_nothing 105; it_writes_the_leg_the_orders_table_records 117; a_row_with_no_own_leg_is_left_NULL_not_EXTERNAL 127; an_ENTRY_leg_never_counts_as_the_thing_that_closed_it 146; it_only_touches_CLOSED_MANUAL 155; exit_mechanism_is_left_NULL 164; the_backup_is_taken_before_the_write_and_is_real 180; rerunning_writes_nothing_more 197; it_cannot_clobber_a_value_the_live_path_already_wrote 205; revert_restores_exactly_the_rows_the_run_wrote 218; the_receipt_records_what_was_written 240.

## `tests/unit/test_backup_retention.py`

Names: scripts/backup_retention.py

pre_keep20_delete5_newest_preserved 31; daily_keep14 54; analytics_keep14 63; categories_are_disjoint 71; sanity_cap_aborts_and_override_permits 86; unmatched_file_refused 106; symlink_refused 121; missing_file_race_skipped_gracefully 140; locked_file_skipped_not_force_deleted 151; empty_category_noop 170; format_report_smoke 177; nonzero_wal_refused_red_first 186; keep_n_counts_logical_db_not_sidecar_slots 208; sidecar_of_surviving_base_never_deleted 220; orphan_sidecar_reaped_but_nonzero_wal_refused 234.

## `tests/unit/test_c2_webhook_lockdown.py`

Names: core/config_loader.py, main.py, signals/webhook_receiver.py

ip_limiter_allows_up_to_burst_then_denies 23; ip_limiter_refills_over_time 31; ip_limiter_is_per_ip_independent 41; ip_limiter_tolerates_chartink_openbell_burst 48; ip_limiter_evicts_idle_buckets 54; webhookconfig_per_ip_defaults 70; webhookconfig_rejects_bad_per_ip_values 77; required_startup_secrets_always_includes_webhook_secret 85.

## `tests/unit/test_c6_auth_collapse.py`

Names: core/state_store.py, signals/webhook_receiver.py, utils/cron_heartbeat.py

TestC6BranchMatrix.valid_hmac_authenticates_both_routes 166; bad_hmac_refuses_both_routes 175; bad_hmac_is_not_rescued_by_a_valid_token_on_either_route 184; require_hmac_refuses_token_only_on_both_routes 197; require_hmac_still_accepts_a_valid_signature_on_both_routes 208; valid_token_authenticates_both_routes_when_require_hmac_false 218; wrong_token_refuses_both_routes 226; no_credential_refuses_both_routes 235; no_secret_configured_leaves_both_routes_open 243; TestC6DivergencesPreserved.d1_health_shaped_signature_does_not_authenticate_webhook 262; d1_body_shaped_signature_does_not_authenticate_health 275; d2_webhook_keeps_a_DISTINCT_message_per_failure_branch 283; d2_health_message_is_UNIFORM_across_every_failure_branch 307; d2_health_401_still_leaks_no_system_state 329; d3_eod_route_is_reachable_AFTER_hours_and_under_a_kill 337; d3_eod_route_still_runs_AFTER_auth 361; d3_unknown_scanner_404_stays_behind_auth 373; d4_webhook_audits_a_401_but_health_does_not 382; TestC6Structure.c6_auth_is_decided_in_exactly_one_place 403; c6_both_routes_call_the_shared_helper 417; c6_parity_no_mode_branch 425; TestC3CaptureHeartbeat.success_records_counts_and_no_functional_status 503; message_says_QUEUED_not_captured 519; zero_queued_is_flagged_EMPTY_NO_DATA 532; no_capture_worker_records_FAILED_and_DISABLED 548; a_heartbeat_failure_cannot_change_the_response 564; a_heartbeat_failure_cannot_break_the_disabled_branch_either 579; the_eod_early_return_still_precedes_the_kill_and_window_gates 587; an_unauthenticated_alert_records_no_heartbeat 602.

## `tests/unit/test_candle_math.py`

Names: core/candle_math.py, core/market_windows.py, core/time_authority.py, sr_detector/models.py

rsi_insufficient_data_returns_none 50; rsi_invalid_period_raises 55; rsi_all_gains_is_100 62; rsi_all_losses_is_0 66; rsi_flat_series_is_neutral_50 70; rsi_known_value_wilder 74; true_range_series_exact 109; true_range_first_candle_is_high_minus_low 114; true_range_series_empty 119; atr_wilder_exact 127; atr_sma_exact 135; atr_default_method_is_wilder 141; atr_insufficient_data_returns_none 145; atr_boundary_period_plus_one_ok 154; atr_determinism 161; atr_invalid_period_raises 167; atr_invalid_method_raises 173; session_vwap_exact 182; session_vwap_single_candle_is_its_typical 192; session_vwap_empty_or_zero_volume_returns_none 197; session_vwap_skips_zero_volume_candles 203; session_vwap_determinism 209; ema_series_seed_is_sma_then_smooths 218; ema_insufficient_returns_empty_or_none 227; ema_constant_series_is_constant 232; ema_invalid_period_raises 236; ema_determinism 242; adx_strong_trend_is_high 271; adx_trend_exceeds_chop 276; adx_insufficient_returns_none 283; adx_determinism_and_invalid_period 287; resample_1m_to_5m_ohlcv_and_alignment 315; resample_5m_to_30m_single_bucket 341; resample_partial_final_bucket_flagged 359; resample_nse_375min_30m_grid_tail 376; resample_empty_bucket_flagged_not_fabricated 389; resample_no_cross_day_merge 401; resample_excludes_preopen_and_afterhours 412; resample_daily_one_bar_per_session 427; resample_daily_alias 446; resample_session_bounds_callable_from_market_windows 456; resample_timezone_aware_preserved 468; resample_empty_input 477; resample_determinism 485; resample_invalid_target_tf_raises 493; resample_returns_shared_candle_type 501.

## `tests/unit/test_candle_store.py`

Names: core/time_authority.py, data/candle_store.py

import_and_instantiate 46; single_ltp_candle_o_eq_h_eq_l_eq_c 53; multiple_ltps_same_minute 68; close_has_correct_open_high_low_close 83; timer_fires_candle_closed_callback_invoked 102; illiquid_one_tick_then_timer_valid_candle 121; no_ticks_no_candle 141; history_get_candles_returns_last_n 158; history_capped_at_max_history 173; history_accepts_400_candles_without_eviction_panic 186; ltp_only_exchange_ohlc_ignored 199; clock_based_close_fires_without_new_tick_after_first 214; mark_reconnect_discards_partial 234; mark_reconnect_preserves_history 246; mark_reconnect_logs_warning_with_count 262; token_map_populates_symbol 278; missing_token_symbol_is_str_token 289; thread_safety_concurrent_on_tick 300; callback_invoked_once_per_candle_per_symbol 333; candle_data_fields_present 349; candle_data_is_frozen 372; candle_data_interval_sec_set 389; multiple_symbols_independent_candles 399; close_candles_multiple_symbols_each_fires_callback 423; mark_reconnect_zero_partial_candles 437; candle_ts_is_ist 449; fix020_one_tick_then_three_minutes_silence 465; fix020_first_minute_no_prior_no_synthetic 506; fix020_synthetic_candle_callback_invoked 521; fix049_no_exchange_timestamp_no_crash 552.

## `tests/unit/test_capture_metrics_baseline.py`

Names: core/db_connect.py, core/state_store.py, scripts/capture_metrics_baseline.py

TestCaptureSnapshot.stores_all_metrics 67; dry_run_no_db_write 83; db_size_includes_wal 92; log_size_empty_dir 99; log_size_nonexistent_dir 104; multiple_snapshots 107; TestDailySummary.summary_returns_none_no_snapshots 138; summary_computes_stats 143; summary_writes_to_daily_table 156; summary_dry_run_no_write 173; summary_replaces_existing_row 186; TestDriftDetection.no_alert_when_no_history 225; alert_on_cpu_drift 236; no_alert_below_threshold 251; disk_drift_branch_inert_even_with_valid_spike 265; TestMain.main_snapshot 290; main_summarize 296; main_error_returns_1 302; TestArgParsing.default_args 312; summarize_flag 317; dry_run_flag 321; custom_db 325; TestHelpers.get_thread_count_positive 335; get_cpu_pct_returns_number 338; get_memory_mb_returns_number 342; get_disk_used_pct_is_valid_percent 346; db_and_log_size_unchanged_regression 357.

## `tests/unit/test_check1_acceptance_rows.py`

Names: core/closure_source.py, tests/unit/test_check1_classified_close.py

orphan_lookup_read_failure_forces_CRITICAL_over_a_complete_own_leg 54; exit_leg_read_failure_says_UNREADABLE_not_no_own_leg 80; a_read_failure_outranks_even_broker_corroboration 104; a_broker_exit_price_that_is_not_ours_stays_CRITICAL 128 x2; rcf_entry_proxy_fallback_stays_CRITICAL 155; a_cancelled_leg_does_not_exonerate_the_close 171; a_trade_predating_exit_leg_recording_still_fires_CRITICAL 193 x2; a_filled_ENTRY_leg_is_never_read_as_the_thing_that_closed_it 215; all_five_rows_still_fire_CRITICAL_in_paper 242 x5; gicre_shape_a_never_filled_entry_releases_nothing_and_alerts_nothing 266.

## `tests/unit/test_check1_classified_close.py`

Names: core/closure_source.py, tests/unit/test_order_reconciler.py

own_leg_close_emits_exactly_one_INFO_not_a_false_critical 121; own_sl_close_is_attributed_to_the_sl_leg 136; mid_fill_refusal_is_treated_as_our_own_close 146; broker_order_id_identifies_our_leg 159; genuine_external_close_still_fires_exactly_one_CRITICAL 173; cancelled_legs_do_not_account_for_the_close 185; unrecognised_cancel_reason_forces_CRITICAL_despite_a_complete_leg 195; sources_disagreeing_forces_CRITICAL_not_the_higher_rung 209; broker_read_failure_still_classifies_from_the_local_leg 224; capital_is_released_exactly_once_regardless_of_verdict 239.

## `tests/unit/test_check1_deferral.py`

Names: core/closure_source.py, tests/unit/test_order_reconciler.py

bound_zero_takes_the_pre_fix_path_and_touches_nothing 124; mid_fill_defers_and_finalizes_absolutely_nothing 146; deferral_does_not_fire_without_mid_fill_evidence 164; expiry_finalizes_alerts_and_says_the_design_was_wrong 181; a_deferral_below_the_bound_keeps_deferring 205; exactly_one_release_at_bound_zero 224; at_bound_gt_zero_our_own_exit_path_is_the_one_that_releases 236; expiry_releases_exactly_once_and_a_rerun_does_not_double_release 263; a_process_death_mid_deferral_cannot_strand_capital 283.

## `tests/unit/test_check_cron_drift_content.py`

Names: config/cron_registry.yaml, scripts/check_cron_drift.py, scripts/generate_crontab.py

no_drift_when_live_equals_generate 35; enabled_absent_is_critical 41; personal_tooling_absent_is_warn 52; live_not_in_registry_is_unregistered 98; unparseable_live_line_is_critical 109; reordered_wrapper_reads_as_drift 115.

## `tests/unit/test_check_vm_state_reset_removed.py`

Names: deploy/resume.sh, scripts/check_vm_state.py, scripts/clear_kill_switch.py

t1_reset_is_refused_and_names_the_sanctioned_path 90; t2_reset_is_refused_in_any_argv_position 100; t3_reset_mutates_nothing 107; t4_readonly_diagnostics_survive 116; t5_destructive_sql_is_absent_from_source 128.

## `tests/unit/test_clear_kill_switch.py`

Names: capital/kill_switch.py, core/events.py, core/logger.py, core/state_store.py, core/time_authority.py, scripts/clear_kill_switch.py

clears_soft_kill 32; already_inactive_is_noop 39; hard_kill_refused_without_force 46; hard_kill_cleared_with_force 53; dry_run_does_not_clear 60; missing_db_returns_1 67.

## `tests/unit/test_clock_skew_probe.py`

Names: broker/clock_skew_probe.py, core/config_loader.py, core/exceptions.py

probe_calls_adapter_and_time_authority 72; probe_passes_midpoint_as_local_ref 90; probe_auth_error_logs_error_skips_record 118; probe_429_logs_debug_skips_record 135; probe_timeout_logs_debug_skips_record 153; probe_unexpected_error_logs_error_continues 168; probe_daemon_thread_lifecycle 187; probe_disabled_config_skips_start 205; probe_start_idempotent 218; probe_first_cycle_runs_immediately 234; probe_config_validation_interval_must_be_positive 260.

## `tests/unit/test_closure_classifier.py`

Names: core/closure_source.py, orders/closure_classifier.py

rung1_broker_order_id_is_the_strongest_identity 35; rung2_local_complete_and_broker_corroborates 43; rung3_local_complete_alone 49; rung4_mid_fill_cancel_refusal_is_positive_evidence 58; precedence_is_ordered_not_scored 65; two_sources_naming_different_legs_is_CRITICAL_not_the_higher_rung 75; one_source_naming_two_legs_is_also_a_disagreement 87; midfill_disagreeing_with_broker_is_CRITICAL 93; no_own_leg_accounts_for_it_is_CRITICAL 102; legs_present_but_none_filled_is_CRITICAL 109; absence_of_evidence_never_suppresses_the_critical 119 x2; broker_unreachable_does_not_by_itself_force_critical_when_local_spoke 128; broker_naming_an_order_that_is_not_ours_is_not_evidence 136; entry_leg_is_never_a_closure_source 143; deferral_expiry_makes_a_stale_mid_fill_silent 152; deferral_expiry_retires_a_stale_claim_it_does_not_destroy_evidence 165; a_stale_mid_fill_cannot_manufacture_a_contradiction 175; classifier_is_pure 187.

## `tests/unit/test_closure_source_contract.py`

Names: core/closure_source.py

closure_source_values_are_exactly_the_five 39; own_sources_exclude_the_external_bucket 45; rms_and_operator_manual_are_deliberately_absent 54; mechanism_is_a_separate_axis_from_source 61; unknown_mechanism_exists_so_it_is_never_guessed 70; precedence_is_ordered_strongest_identity_first 76; contradiction_rule_is_recorded_in_both_places 93; mid_fill_expiry_is_recorded_in_both_places 106; first_principle_is_recorded_in_both_places 119; every_closure_source_appears_in_the_doc 132; doc_declares_no_source_the_module_lacks 137; no_module_restates_the_vocabulary_literals 152.

## `tests/unit/test_cnc_gtt_adoption_fix183.py`

Names: core/config_loader.py, core/events.py, orders/cnc_gtt.py, orders/cnc_gtt_monitor.py, orders/order_reconciler.py, tests/unit/test_cnc_gtt_monitor.py, tests/unit/test_order_reconciler.py

happy_adopt_reconstructs_and_correlates 105; c21_rowless_carried_gtt_adopted_before_check1 130; c21_without_adoption_demonstrates_the_gap 149; zero_trades_warns_once_and_leaves_gtt 163; more_than_one_trade_not_adopted 177; trade_already_active_row_not_adopted 192; non_active_gtt_not_adopted 211; broker_unavailable_defers 223; mis_trade_reconcile_unaffected_by_prepass 236; reconstruct_splits_sl_tgt_by_magnitude_not_index 253; reconstruct_unreadable_returns_none 272; unreadable_active_gtt_warns_once_no_insert 278.

## `tests/unit/test_cnc_gtt_monitor.py`

Names: orders/cnc_gtt.py, orders/cnc_gtt_monitor.py, tests/unit/test_order_reconciler.py, tests/unit/test_zerodha_adapter.py

healthy_touches_verified_no_action 113; gtt_exit_finalises_trade_releases_capital_system_owned 127; gtt_exit_idempotent_under_double_observe 145; f6_triggered_but_holding_remains_reprotects_not_closed 161; missing_gtt_in_hours_auto_recreates 176; missing_gtt_preopen_queued_then_drained_in_hours 190; qty_mismatch_critical_once_no_recreate_no_softkill 206; more_than_one_active_gtt_soft_kills 224; orphan_leaked_system_gtt_forensic_then_deleted 237; unknown_human_gtt_left_alone 250; 50_cap_warning 264; alerts_carry_cnc_gtt_monitor_source_and_soft_kill_is_critical 277; broker_unavailable_defers_no_crash 291.

## `tests/unit/test_cnc_gtt_slice25_p1.py`

Names: core/exceptions.py, orders/cnc_gtt.py, orders/full_entry_engine.py, orders/order_placer.py, orders/order_protocol_limit.py, tests/unit/test_zerodha_adapter.py

oco_gtt_params_correct 55; one_gtt_per_trade_modifies_on_second_fill 75; c8_triggers_must_straddle_ltp 88; missing_ltp_raises 97; gate_delivery_routes_to_gtt_suppresses_day_legs 129; gate_intraday_unchanged_places_day_legs 139; paper_place_gtt_returns_mock_id_and_records_legs 159; guard_split_entry_refused_but_gtt_ops_allowed_when_disabled 170; finalize_cnc_gtt_records_verification 197.

## `tests/unit/test_cnc_gtt_slice25_p2.py`

Names: orders/cnc_gtt.py, tests/unit/test_order_reconciler.py

placement_writes_active_gtt_state_row 80; second_fill_modifies_same_row_one_active 96; hydrate_rebuilds_cache_so_restart_modifies 109; persist_is_best_effort_on_store_error 125; get_active_gtt_for_trade_returns_only_active 142.

## `tests/unit/test_cnc_gtt_step4_wiring.py`

Names: tests/unit/test_order_reconciler.py

reconciler_excludes_delivery_trade_from_manual_close 26; maybe_run_cnc_monitor_cadence 46; sweep_stale_orders_never_touches_gtt_state 77; start_runs_startup_gtt_reconcile 100.

## `tests/unit/test_config_auditor.py`

Names: capital/position_sizer.py, core/config_auditor.py, core/config_loader.py, main.py, scripts/preflight/base.py, scripts/preflight/checks/__init__.py, scripts/preflight/checks/config_sanity.py, strategies/loader.py

TestGroupAContradictions.force_intraday_plus_delivery_blocks 54; valid_combos_pass 60; trade_type_out_of_domain_blocks 67; zero_strategies_trade_warns 72; real_config_no_contradiction 84; structure_exit_plus_trailing_sl_blocks 95; structure_exit_off_trailing_sl_ok 107; structure_exit_on_no_trailing_ok 114; structure_exit_disabled_strategy_trailing_not_blocked 121; structure_exit_no_strategies_context_skips_a4 128; a5_delivery_only_book_with_fixed_split_blocks 153; a5_does_not_fire_when_both_intents_are_live 164; a5_silent_when_conditional_allocation_is_on 179; a5_cannot_fire_on_an_ordinary_morning 185; a5_silent_when_no_strategy_can_trade 193; a5_skipped_without_strategies_context 199; a5_is_wired_as_a_boot_gate_not_only_a_preflight_report 204; TestGroupBSingleSource.resurrected_daily_loss_limit_warns 249; resurrected_max_position_value_rs_warns 255; resurrected_live_test_mode_warns 260; tier_multipliers_in_scoring_warns 266; clean_raw_yaml_passes 271; no_raw_yaml_skips 277; TestGroupCCapitalRelative.real_config_passes 285; position_cap_not_looser_than_concentration_warns 288; c2_ni2_fires_once_the_multiplier_is_evaluated 300; c2_ceiling_is_derived_from_config_not_hardcoded 323; c2_is_silent_on_the_shipped_config 337; daily_loss_pct_out_of_range_warns 349; risk_per_trade_out_of_range_warns 354; risk_exceeds_concentration_warns 359; TestGroupDActiveOverrides.empty_overrides_says_none 370; set_override_is_listed 375; symbol_typo_warns 382; TestGroupELaunchPhase.entry_start_surfaced 392; TestGroupFStaleDefault.aligned_defaults_pass 402; required_param_is_reported_explicitly_not_skipped 406; summary_names_only_what_it_actually_compared 424; unintrospectable_row_is_reported_not_swallowed 448; diverging_daily_loss_default_warns 470; TestGroupGCrossField.entry_end_near_squareoff_warns 479; comfortable_window_passes 489; high_leverage_warns 494; micro_tick_warns 499; TestGroupG5StrategyWindow.g5_fires_on_no_overlap_window 515; g5_quiet_on_gated_wider_window 524; g5_quiet_on_real_shipped_strategies 533; TestReportAndStartup.one_line_pass 546; raise_if_blocked 552; startup_subset_runs_acg_only 558; startup_blocks_contradiction_via_model_validate 563; real_config_full_audit_no_blocks 576; TestPreflightIntegration.config_sanity_group_in_phase_a 593; seven_group_rows 598; rows_render_on_real_config 605; parity_paper_equals_live 617; audit_computed_once_per_context 624.

## `tests/unit/test_config_loader.py`

Names: config/broker_costs.yaml, config/broker_limits.yaml, config/chartink_scanners.yaml, config/nse_holidays_2026.yaml, config/scan_webhook_map.yaml, config/scoring_weights.yaml, config/slippage_model.yaml, config/system_config.yaml, core/config_loader.py, core/exceptions.py

load_all_valid_stubs_returns_app_config 314; all_8_sub_configs_present 324; system_config_values_match_stubs 341; eod_squareoff_config_values_match_stubs 372; alerts_config_values_match_stubs 386; risk_config_sector_cap_defaults_observe 428; g3_smtp_resolved_password_prefers_env_var 444; g3_smtp_resolved_password_falls_back_to_plaintext 463; g3_smtp_password_env_set_but_var_missing_raises 476; g3_smtp_neither_password_nor_env_raises_at_construct 501; order_reconciler_config_values_match_stubs 520; broker_costs_values_match_stubs 533; broker_limits_values_match_stubs 551; slippage_tiers_present 566; scoring_weights_and_thresholds 579; empty_scanners_dict_is_valid 594; nse_holidays_loaded_as_list 605; load_all_with_custom_config_dir 618; missing_file_raises_config_missing_error 633; missing_file_context_has_filename 648; config_missing_error_is_trading_system_error 666; malformed_yaml_raises_config_schema_error 684; extra_unknown_key_raises_config_schema_error 700; missing_required_field_raises_config_schema_error 717; wrong_type_raises_config_schema_error 752; config_schema_error_context_has_filename 771; config_schema_error_is_trading_system_error 792; extra_nested_key_raises_config_schema_error 807; trading_hours_inverted_window_rejected 826; trading_hours_yaml_pins_operator_chosen_window 848; invalid_date_in_nse_holidays_raises_config_schema_error 880; file_hashes_populated_for_all_8_files 900; file_hashes_are_64_char_hex_strings 922; hash_changes_when_file_content_changes 938; hash_is_stable_across_two_loads 962; shadow_tracker_config_valid 978; shadow_tracker_disabled 992; shadow_tracker_max_innings_out_of_range 1008; shadow_tracker_max_innings_min_boundary 1023; real_scan_webhook_map_yaml_loads 1036; real_nse_holidays_yaml_loads 1071; every_registered_config_file_exists_for_the_CURRENT_year 1095; next_years_holiday_file_lands_before_the_current_one_runs_out 1149; the_lead_time_tripwire_is_not_vacuous 1193; system_config_has_no_limits_block 1212; no_duplicate_config_keys 1231; no_test_reads_repo_config_with_the_platform_encoding 1298.

## `tests/unit/test_config_snapshotter.py`

Names: core/config_loader.py, core/config_snapshotter.py, core/state_store.py

schema_is_v41_with_config_snapshots_table 41; canonical_json_is_key_order_stable 63; hash_is_deterministic_and_changes_with_content 71; config_json_round_trips 79; same_config_twice_writes_one_row 96; changed_config_same_day_writes_second_row 109; same_hash_different_day_writes_row_per_day 124; stored_row_columns_are_populated 134; bad_app_config_type_raises 152; real_load_all_snapshots_one_row 164; mk5_populated_password_is_redacted_before_persistence 207; mk5_is_a_no_op_on_the_real_resolved_config 219; mk5_env_var_names_are_not_redacted 235; mk5_empty_secret_stays_empty_and_nesting_is_walked 247.

## `tests/unit/test_control_tower_phase1a.py`

Names: core/db_connect.py, core/state_store.py, ops/control_tower/size_logger.py, scripts/security_monitor.py

schema_is_v40_with_five_control_tower_tables 32; findings_dedup_is_unique_index 45; existing_tables_untouched_by_addition 54; size_logger_run_writes_fresh_sizes 77; size_logger_upsert_idempotent_and_field_scoped 99; last_run_status_clean 124; last_run_status_records_native_max_severity 140; last_run_writer_is_additive_and_never_raises 154; every_check_that_exists_is_actually_RUN 182.

## `tests/unit/test_control_tower_phase1b.py`

Names: config/cron_registry.yaml, core/cron_registry.py, core/db_connect.py, core/state_store.py, ops/control_tower/aggregator.py, ops/control_tower/db.py, ops/control_tower/disk.py, ops/control_tower/freshness.py, ops/control_tower/model.py, ops/control_tower/severity.py

severity_maps 33; upsert_finding_dedup 45; freshness_na_before_due_and_ok 72; freshness_missing_after_due 86; disk_growth_skipped_without_history 100; disk_growth_fires_with_history 113; read_security_absent_clean_dirty_stale 134; read_excursion_norun_and_failed 164; read_cron_flags_only_unseen 181; run_aggregation_writes_rows 203.

## `tests/unit/test_control_tower_phase1c.py`

Names: core/db_connect.py, core/state_store.py, ops/control_tower/aggregator.py, ops/control_tower/db.py, ops/control_tower/health.py, ops/control_tower/model.py, ops/control_tower/reporter.py

health_bands 38; auto_resolve_with_guard 48; reoccurrence_reopens 68; ack_suppresses_health 83; select_push_delta 99; format_telegram_overall_first_line 110; run_aggregation_1c_writes_health_status_report 127.

## `tests/unit/test_control_tower_phase1d.py`

Set aside (D-77): test names only.

runner_run_writes_size_then_aggregation 45; read_cron_self_exclusion 74; runner_does_not_flag_itself 88; cron_registry_control_tower_runner_entry 101; runner_skips_non_trading_day 114; runner_force_bypasses_skip_and_heartbeats 131; daily_report_helper_records_heartbeat 151; daily_report_main_writes_heartbeat 162.

## `tests/unit/test_copy_gate.py`

Names: alerts/telegram_notifier.py, scripts/copy_gate.py

in_time_lock_wraps_midnight 38 x10; in_time_lock_non_wrapping_window 42; in_time_lock_equal_start_end_never_locks 48; token_expiry 55; timelock_overrides_even_a_valid_token 69; timelock_overrides_even_protection_off 79; protection_off_allows_outside_lock 85; session_limit_blocks 91; no_token_blocks 97; expired_token_blocks 103; valid_token_allows 113; token_roundtrip_and_clear 126; audit_appends_json_lines 139; send_alert_emails_when_telegram_unavailable 160; send_alert_emails_when_telegram_send_fails 173; send_alert_no_email_spam_when_telegram_delivers 189; send_alert_critical_single_sentinel_no_double 202.

## `tests/unit/test_cost_calculator.py`

Names: broker/cost_calculator.py

mis_buy_breakdown 92; mis_sell_breakdown 119; cnc_buy_breakdown 144; cnc_sell_breakdown 169; co_buy_brokerage_same_as_mis 186; brokerage_capped_at_flat_rate 203; brokerage_proportional_below_flat_cap 218; gst_computed_on_correct_base 231; total_equals_sum_of_rounded_components 250; total_round_trip_cost_known_value 274; total_round_trip_equals_buy_plus_sell 281; unknown_exchange_raises_value_error 294; unknown_side_raises_value_error 306; unknown_product_raises_value_error 317; rates_from_injected_config_not_hardcoded 336; fix027_futures_buy_stt 362; fix027_futures_sell_stt 373; fix027_options_buy_stt_zero 384; fix027_options_sell_stt 395; fix027_equity_rates_unchanged 406; fix027_futures_stamp_duty 418; fix027_options_buy_stamp_duty 428; fix027_options_sell_no_stamp_duty 438.

## `tests/unit/test_critical.py`

Names: alerts/critical.py

TestWriteCriticalSentinel.creates_flag_file 60; all_8_fields_present 65; id_format_timestamp_uuid 72; no_tmp_file_after_success 78; sentinel_dir_created_if_absent 83; title_over_120_chars_truncated 90; title_under_120_chars_preserved 96; hostname_populated 102; pid_populated 108; context_none_becomes_empty_dict 113; context_dict_preserved 118; filename_contains_id 124; returns_path_object 129; TestListPendingSentinels.returns_only_flag_files 149; excludes_delivered 155; excludes_failed 161; excludes_tmp 167; sorted_by_mtime_ascending 173; empty_dir_returns_empty_list 183; nonexistent_dir_returns_empty_list 187; TestReadSentinel.parses_valid_json 207; raises_value_error_on_malformed_json 213; raises_os_error_on_missing_file 219; TestMarkDelivered.renames_flag_to_delivered 239; returns_delivered_path 246; second_call_raises 251; TestMarkFailed.renames_flag_to_failed 274; writes_reason_sibling_file 281; reason_file_contains_reason_string 287; returns_failed_path 294; TestConcurrentWrites.100_concurrent_writes_no_corruption 315.

## `tests/unit/test_cron_alerts.py`

Names: alerts/cron_alerts.py, alerts/telegram_notifier.py, utils/cron_heartbeat.py, utils/holiday_guard.py

TestAlertPolicy.failed_critical_is_CRITICAL 29; failed_noncritical_is_ERROR 35; success_critical_is_INFO 41; success_noncritical_is_silent 47; skipped_is_silent 53; unconfigured_or_disabled_no_crash 59; resolves_criticality_from_real_registry 64; TestHeartbeatTimerAlert.success_critical_alerts 76; failure_sets_failed_and_propagates 82; no_alert_when_alert_false 89; TestSkipHoliday.skips_on_non_trading_day 100; runs_on_trading_day 104; failed_with_unreadable_registry_escalates_as_critical 124; success_with_unreadable_registry_stays_silent 132; known_criticality_is_unchanged 139; resolve_critical_returns_none_and_warns_when_the_registry_is_unreadable 147; resolve_critical_reads_the_real_registry 155.

## `tests/unit/test_cron_heartbeat_contract.py`

Names: utils/cron_heartbeat.py

record_heartbeat_signature_is_locked 51; every_record_heartbeat_stub_is_signature_safe 79.

## `tests/unit/test_cron_officer.py`

Set aside (D-77): test names only.

TestBriefing.trading_day_lists_jobs 68; weekend_shows_no_market_jobs 76; TestEodSummary.counts_and_critical_miss 90; no_miss_no_critical_flag 111; TestMissGraceDebounce.just_due_no_heartbeat_within_grace_is_pending 138; just_due_without_grace_is_missed 144; genuine_miss_past_grace_still_missed 150; committed_heartbeat_is_completed_regardless_of_grace 156; within_grace_does_not_escalate_but_real_miss_does 162; registry_default_grace_is_two_minutes 169; TestParsing.cron_hhmm 178; job_token 184; parse_crontab 189; TestChangeReport.detects_added_missing 202; detects_time_change 214; no_diff 225.

## `tests/unit/test_cron_officer_phase3.py`

Names: config/cron_registry.yaml, core/cron_registry.py, core/state_store.py, scripts/cron_officer.py, scripts/cron_report_render.py, scripts/generate_crontab.py

auto_discover_synthetic_and_no_yaml_writeback 49; auto_discover_empty_when_all_registered 61; status_counts_sum_to_total 67; ran_unverified_does_not_escalate_severity 77; ran_unverified_renders_in_report 82; roster_integrity_clean 92; roster_integrity_drift_degraded 101; roster_integrity_dead_alert_path_is_loud 110; alert_path_health_healthy_silent 119; alert_path_health_dead_telegram 133; build_report_survives_roster_failure 145; build_report_survives_auto_discover_failure 159.

## `tests/unit/test_cron_officer_preflight_banner.py`

Names: scripts/cron_officer.py, scripts/cron_report_render.py

banner_ready_green 23; banner_not_run_red 29; no_banner_when_none 34; telegram_banner 38; plaintext_banner 44; summary_missing 51; summary_today 55; summary_stale_is_not_run 66.

## `tests/unit/test_cron_officer_revision.py`

Names: config/cron_registry.yaml, core/cron_registry.py, core/state_store.py, scripts/alert_watcher.py, scripts/cron_officer.py, scripts/cron_report_render.py

resolve_category_from_cadence 23; every_real_job_resolves_to_valid_category 33; detection_methods_derived 39; bug_a_registry_key_renamed 51; officer_config_eod_time_and_ban 59; officer_config_defaults_when_absent 70; progress_bar_math 77; escape_md_v2_every_reserved_char 85; bug_b_cron_officer_eod_not_missed_with_started 99; bug_a_heartbeat_now_detected 110; monitored_job_with_a_heartbeat_completes 155; monitored_job_missing_heartbeat_escalates 173; pending_redesign_set_is_empty_and_suppresses_nothing 186; marker_detection_states 193; severity_logic 204; email_plain_default 219; email_html_multipart_with_custom_subject 226; email_html_without_fallback_fails_fast 238; deliver_eod_writes_html_sentinel 254; deliver_briefing_during_ban_emails 264; deliver_dry_run_writes_nothing 271; deliver_briefing_postban_critical_clean_html_email 279; deliver_briefing_postban_infowarn_telegram_only 297; deliver_briefing_email_lists_all_jobs_no_truncation 307; eod_html_has_key_sections 332.

## `tests/unit/test_cron_officer_security.py`

Names: scripts/cron_officer.py

watcher_alive_when_state_fresh 21; watcher_stale_when_state_old 27; watcher_missing_state_file 33.

## `tests/unit/test_cron_registry.py`

Names: config/cron_registry.yaml, config/nse_holidays_2026.yaml, core/cron_registry.py, core/exceptions.py

eod_report_time_excludes_personal_tooling 29; TestRealRegistry.loads_and_validates 79; every_job_has_name_injected 92; critical_jobs_subset 96; TestFix189CronShell.shell_is_bash 118; no_bare_dot_env_sourcing 122; env_sourced_with_slash 128; TestCronEnvExport.every_sourcing_line_uses_allexport 150; no_unwrapped_plain_source 160; TestDueTime.parses_leading_hhmm 173; none_for_intraday_and_hourly 177; TestIsDueOn.daily_always_due 191; market_day_skips_weekend 196; market_day_skips_nse_holiday 203; weekly_only_on_weekday 212; monthly_only_on_first 218; TestExpectedHeartbeats.excludes_shell_and_unmonitored 229; before_time_excludes_later_jobs 238; eod_officer_excluded_at_1800_drift_check 244; phase_c_cutover_expectations 250; TestValidation.missing_file 272; extra_field_forbidden 276; bad_type_rejected 282; weekly_requires_weekday 288; monthly_requires_day_of_month 294.

## `tests/unit/test_daily_report.py`

Set aside (D-77): test names only.

TestCriticalEventClassification.routine_auto_clear_is_not_critical 164; genuine_critical_and_kill_still_count 169; non_incident_events_ignored 176; TestFormatHelpers.fmt_time_valid_iso 184; fmt_time_empty 188; fmt_time_invalid 192; fmt_datetime_valid_iso 196; fmt_datetime_empty 200; calc_slip_pct_positive 204; calc_slip_pct_zero_base 208; TestOrderLookup.get_order_for_trade_leg_found 215; get_order_for_trade_leg_not_found 221; get_order_for_trade_leg_wrong_trade 226; TestHolidayCheck.weekend_saturday 239; weekend_sunday 243; weekday_no_holiday_file 247; weekday_with_holiday 251; weekday_with_holiday_dict_format 258; weekday_not_in_holiday_list 268; TestTuneSuggestions.tgt_hit_generates_positive_suggestion 283; sl_hit_adverse_move_suggests_widen 287; high_entry_slippage_generates_critical 320; general_summary_always_generated 354; TestSheetBuilders.build_sheet_0_dashboard_creates_sheet 366; dashboard_net_pnl_includes_closed_manual 374; build_sheet_0_includes_all_sections 396; build_sheet_1_signals_creates_sheet 410; build_sheet_1_signals_includes_recon_columns 418; build_sheet_2_orders_creates_sheet 427; build_sheet_3_capital_has_opening_row 434; build_sheet_3_capital_shows_honest_capital_summary 442; build_sheet_3_capital_strategy_fallback 465; build_sheet_2_orders_strategy_fallback_to_signal 519; build_sheet_4_candles_strategy_fallback_to_signal 571; build_sheet_4_candles_creates_sheet 623; build_sheet_4_candles_excludes_cancelled_trades 630; build_sheet_5_telegram_creates_sheet 683; build_sheet_6_strategy_has_two_tables 690; build_sheet_6_strategy_fallback_to_signal 705; build_sheet_4_candles_ohlc_populated_from_db 759; build_sheet_4_candles_ohlc_dash_without_candle_data 779; build_sheet_6_drawdown_pct_positive_trade 791; build_sheet_6_drawdown_pct_loss_trade 803; build_sheet_6_drawdown_pct_zero_capital_guard 836; TestGenerateReport.generate_daily_report_creates_file 895; generate_daily_report_has_all_sheets 914; TestEdgeCases.empty_data_generates_report 952; missing_optional_fields_handled 988; TestPerStrategyEligibleScore.sheet_1_signals_eligible_score_from_db 1074; sheet_2_orders_eligible_score_from_db 1084; sheet_1_signals_dash_when_no_eligible_score 1094; TestCostColumnsFromDB.build_sheet_2_orders_expense_cols_from_db 1111; build_sheet_2_orders_zero_when_charges_zero 1169; build_sheet_2_orders_dash_when_charges_null 1216; TestFix125EligibleScoreFallback.sheet_1_eligible_score_from_strategy_min_scores 1270; sheet_2_eligible_score_from_strategy_min_scores 1307; TestFix125CostFallback.cost_fallback_computation 1358; TestFix125TimeOfDayRejected.rejected_column_computed 1419; TestFix125NumericZeroFill.sheet_2_numeric_cols_zero_not_dash 1464; TestFix126DisplayRules.bug2_open_trade_cost_cols_show_dash 1558; bug3_open_trade_exit_price_dash 1568; bug4_open_trade_time_in_trade_dash 1577; bug6_sl_risk_tgt_profit_always_shown 1586; bug6_no_sl_shows_dash 1604; bug7_telegram_sent_at_uses_created_at_fallback 1622; bug8_processed_includes_traded_signals 1634.

## `tests/unit/test_daily_stats.py`

Names: core/daily_stats.py, sr_detector/models.py

no_lookahead_excludes_trading_date_and_after 25; avg_volume_20d_uses_last_20_prior 35; atr_rsi_computed_when_enough_history 42; insufficient_history_returns_none_fields 49; no_prior_candle_all_none 58.

## `tests/unit/test_daily_symbol_stats.py`

Names: core/state_store.py

upsert_and_read 22; miss_returns_none 37; upsert_is_idempotent_on_pk 45; nulls_allowed 55.

## `tests/unit/test_daily_trade_review.py`

Set aside (D-77): test names only.

manual_close_alone_is_system_close_not_recon 37; daily_eod_signature_is_system_close 46; stuck_exiting_is_recon_close 55; orphan_recovery 62; positive_eod_marker_beats_manual_close_bookkeeping 68; recon_eod_close_only_when_both 75; closure_branches 97; helpers 104; colspecs_are_well_formed_and_each_group_is_one_contiguous_run 116; build_and_render 188; signal_bucket 222; signal_stage 244; latency_ms 248; signals_build_and_totals 282; trade_bucket 323; reconciliation_pass_then_fail_injection 345; mr3_capital_block_keys_trades_by_close_date_not_created 380; reconciliation_capital_pending_when_no_init 414; config_no_snapshot_renders_pending_w0 472; config_sections_and_spot_values 489; capital_block_wording_references_w10_not_pollution 515; strategy_t1_t2_t3_from_records 549; strategy_t4_rr_planned_vs_actual 580; strategy_t5_confidence_downweights_low_sample 611; strategy_helpers_pure 639; slippage_decomposition_sums_to_total 664; slippage_empty_is_graceful 688; dashboard_summary_agrees_with_detail 717; dashboard_max_concurrent_sweep 745; dashboard_highlights_high_slippage_and_skew 755; dashboard_prior_day_delta 780; win_loss_pct_helper_decided_denominator 804; fix1_win_pct_uses_decided_denominator_not_attempts 814; fix1_skew_skips_direction_with_no_decided_trade 836; fix2_coverage_webhook_drop_pct_is_per_date 859; fix3_filled_label_disambiguated_entered_vs_qty 880; main_defaults_date_to_today_and_records_heartbeat 919; main_on_a_weekend_skips_the_report_but_still_heartbeats 964; day_summary_win_pct_matches_the_per_strategy_denominator 1008; day_summary_win_pct_is_none_when_nothing_is_decided 1028; day_summary_win_pct_unaffected_when_there_are_no_breakevens 1035; weekends_are_non_trading_days 1046; a_listed_nse_holiday_is_a_non_trading_day 1055; a_normal_trading_day_is_not_blocked 1064; missing_holiday_file_does_not_fail_open_on_weekends 1070; capital_running_balance_walks_from_the_ledger_opening 1103; capital_carries_the_columns_daily_report_uniquely_had 1120; capital_survives_a_day_with_no_ledger_init 1137; candles_has_no_csv_fallback_and_renders_empty_levels 1155; candles_reports_our_levels_and_tune_hint 1172; telegram_states_on_the_sheet_that_it_is_not_a_delivery_log 1185; all_three_sheets_render_into_the_workbook 1206; module_reads_only_the_db 1224.

## `tests/unit/test_db_retention.py`

Names: core/state_store.py, scripts/db_retention.py

prunes_rows_older_than_window 67; cutoff_is_strict_less_than 81; fm_ledger_uses_long_window 93; substr_ts_column_table 104; dry_run_deletes_nothing 115; override_changes_window 125; failure_isolated_and_counted 135; vacuum_runs_without_error 149.

## `tests/unit/test_delivery_config_independence.py`

Names: capital/position_sizer.py, capital/risk_engine.py, config/system_config.yaml, core/config_loader.py, core/exceptions.py, core/state_store.py, main.py, orders/order_reconciler.py

t1_recorded_cnc_risk_legs_are_unchanged 167; t1_every_leg_equals_the_pre_change_arithmetic 181; t1_shipped_delivery_values_equal_todays_effective_values 194; t2_changing_an_mis_key_does_not_move_any_delivery_limit 210; t2_changing_a_delivery_key_does_not_move_any_intraday_limit 221; t2_delivery_keys_actually_bind_on_a_delivery_entry 232; t2_gate_daily_loss_is_per_book_both_directions 284; t2_gate_sector_cap_is_per_book 300; t3_t4_missing_or_null_delivery_key_rejects_naming_the_key 338 x2; t3_t4_rejection_is_not_a_fallback 357; t3_sizer_refuses_rather_than_inheriting 373; t3_gate_refuses_rather_than_inheriting 382; t5_the_shipped_config_loads 394; t5_valid_variants_are_not_rejected 408; t5_the_rejection_path_is_reachable_only_by_removing_or_nulling 447; t6_intraday_result_is_identical_however_delivery_is_configured 463 x9; t6_intraday_legs_equal_the_pre_change_arithmetic 476; t7_drift_comparator_reads_no_sizing_or_risk_percentage 490; t7_drift_operands_are_snapshot_fields_only 514; b5_no_surviving_claim_that_delivery_is_never_live 536 x4; b5_position_value_cap_reports_what_it_enforced 548.

## `tests/unit/test_delivery_config_inventory.py`

Names: capital/__init__.py, config/broker_costs.yaml, config/system_config.yaml, core/config_loader.py

the_sweep_is_not_vacuous 137; extra_forbid_closes_the_key_universe 149; every_delivery_scoped_setting_is_explicitly_set 177; the_shipped_config_loads 190; the_property_check_can_go_red 205 x3; delivery_scoped_inventory_matches_the_record 233.

## `tests/unit/test_deploy_assert.py`

Names: core/state_store.py, scripts/deploy_assert.py

clean_db_has_no_blocker 10; monitoring_degraded_warns_but_does_not_block 18; missing_db_is_a_blocker 28.

## `tests/unit/test_diary4_tier_multiplier.py`

Names: capital/fund_manager.py, capital/position_sizer.py, config/system_config.yaml, core/config_loader.py, core/schema.sql, core/state_store.py, orders/order_manager.py, scripts/cron_officer.py, scripts/preflight/base.py, scripts/preflight/checks/config_integrity.py

on_mode_score_based_sizing_unchanged 54; schema_default_enabled_is_true 63; shipped_config_default_enabled_is_true 70; on_mode_breakdown_fields 76; off_mode_three_scores_yield_same_qty 90; off_mode_flat_value_caps_qty 98; off_mode_safety_ceiling_caps_below_flat 110; off_mode_skip_when_below_one_lot 119; off_mode_lot_size_rounding_floor 128; off_mode_breakdown_fields 135; off_path_is_mode_agnostic_parity 148; pydantic_rejects_off_without_positive_flat 176 x3; pydantic_accepts_on_with_null_flat_value 181; pydantic_accepts_off_with_positive_flat 186; sizer_init_rejects_off_without_flat 191; create_trade_persists_sizing_breakdown 198; preflight_tier_mode_check_on 237; preflight_tier_mode_check_off 245; cron_officer_eod_tier_mode_line 253.

## `tests/unit/test_drift_handler.py`

Names: capital/drift_handler.py, core/config_loader.py, core/events.py

noise_tier_no_log_no_kill 111; log_only_tier_critical_log_no_kill 126; soft_kill_tier_invokes_soft_kill 142; hard_kill_tier_invokes_hard_kill 157; consecutive_log_only_escalates_to_soft 176; consecutive_counter_resets_on_noise 194; consecutive_counter_resets_on_soft_tier 212; reconciler_sourced_event_logs_info_only 234; non_escalating_source_does_not_escalate_or_reset_counter 253; subscriber_exception_does_not_propagate 282; kill_switch_none_logs_escalation_impossible 310; drift_handler_config_validation 325; fund_manager_self_check_source_escalates 364; escalating_sources_frozenset_contents 390.

## `tests/unit/test_e1_report_config_dir.py`

Set aside (D-77): test names only.

TestSheet6HonoursConfigDir.config_dir_is_passed_through_to_build_taxonomy_map 39; omitting_config_dir_keeps_the_historic_default 55; a_real_alternate_config_dir_changes_the_map 70; TestProductionInvocationUnchanged.cron_passes_no_config_dir_flag 84; argparse_default_matches_taxonomy_default 100.

## `tests/unit/test_e2_breakeven_sl_column.py`

Names: orders/breakeven_manager.py

TestSlOrderIdLookupAgainstTheRealSchema.the_column_the_query_selects_actually_exists 67; active_sl_order_id_is_returned 75; no_sl_order_still_returns_none 83; terminal_sl_orders_are_excluded 88 x3; the_rejected_clause_is_dead_because_the_status_is_illegal 95; expired_is_deliberately_still_treated_as_live 106; a_db_error_is_still_swallowed_into_none 113.

## `tests/unit/test_e2_capital_tightening.py`

Names: capital/drift_handler.py, capital/fund_manager.py, core/events.py, core/exceptions.py, core/schema.sql, core/state_store.py, orders/order_placer.py

h1_sync_bucket_overflow_raises 129; h1_sync_bucket_overflow_publishes_drift_with_correct_source_module 145; h1_sync_bucket_overflow_fires_hard_kill 175; h3_fund_manager_required_margin_matches_free_function 199; h3_order_placer_writes_trade_margin_from_required_margin_not_hardcode 224; h4_second_initialize_logs_warning_and_noop 248; h4_second_initialize_preserves_ledger_row_count 279; h5_transaction_uses_begin_immediate 306; h5_eight_concurrent_writers_no_locked_errors 320; escalating_sources_includes_fund_manager_bucket_overflow 383.

## `tests/unit/test_e3_hygiene.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, broker/order_state_machine.py, broker/zerodha_adapter.py, capital/kill_switch.py, core/config_loader.py, core/events.py, core/exceptions.py, core/state_store.py, core/time_authority.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py, orders/order_protocol_co.py, orders/order_protocol_limit.py, orders/order_reconciler.py, orders/smart_tgt_manager.py

h6_trail_db_failure_logs_error_preserves_memory 174; h6_trail_db_failure_next_tick_idempotent 209; h21_link_failure_releases_reservation_marks_failed 325; h21_link_success_no_cleanup 369; h15_orphan_confirmed_by_broker_absent_fires_callback 478; h15_orphan_false_positive_resets_counter_no_callback 502; h15_get_open_orders_failure_fail_safe_fires_callback 536; m2_check8_no_drift_returns_empty 656; m2_check8_drift_returns_action_no_broker_modify 683.

## `tests/unit/test_e4_event_loop_safety.py`

Names: broker/order_state_machine.py, capital/kill_switch.py, core/events.py, core/market_windows.py, core/state_store.py, main.py, orders/eod_squareoff.py, orders/order_manager.py, orders/shadow_tracker.py, signals/signal_processor.py, signals/webhook_receiver.py

h7_check_restart_recovery_not_called_in_init 115; h7_check_restart_recovery_called_by_post_wire_init 129; h13_inning_close_db_failure_leaves_inning_active 211; h13_inning_close_db_failure_does_not_cascade_inning_2 244; h16_webhook_receiver_returns_503_after_stop 319; h16_shutdown_order_webhook_before_signal_proc 339; m1_claim_in_flight_atomic_under_concurrent_same_symbol 380; m3_eod_writes_in_progress_then_complete 415; m3_restart_with_in_progress_fires_recovery 437; m3_restart_with_complete_skips_eod 464; m3_recovery_failure_leaves_in_progress_alerts 489; m4_invalid_derived_price_raises_pipeline_reject 526; ef5_trades_row_persists_reservation_id 551; ef5_rehydrate_reads_reservation_id_from_trades 600; schema_v11_has_status_column 646; schema_v11_has_reservation_id_column 665.

## `tests/unit/test_e4_w10_pnl_contract.py`

Names: broker/cost_calculator.py, capital/fund_manager.py, config/broker_costs.yaml, core/config_loader.py, core/events.py, core/schema.sql, core/state_store.py, core/time_authority.py, orders/cnc_gtt_monitor.py, orders/order_manager.py, orders/order_reconciler.py

red_on_old_reader_does_not_resubtract_costs 215; red_on_old_reader_multi_row_sums_net_only 227; reader_ignores_non_pnl_entry_types_and_empty_days 238; historical_zero_cost_rows_still_readable 246; red_on_old_check1_writes_net_pnl_with_real_costs 261; red_on_old_check1_costs_match_the_shared_calculator 285; red_on_old_check1_trade_row_stays_internally_consistent 300; red_on_old_check4_partial_writes_net_for_the_closed_slice 321; red_on_old_gtt_close_writes_net_with_cnc_costs 348; red_on_old_release_used_persists_trade_id 399; post_close_loss_check_sees_true_net_not_double_counted 417; post_close_loss_check_still_fires_on_a_real_breach 441; re7_pre_trade_gate_reads_the_same_net 453; daily_reset_zeroes_the_day_under_the_net_contract 468; restart_capital_matches_continuous_run_exactly 487; live_seed_carryover_cancels_rehydrate_replay 518; paper_and_live_book_identical_costs 539; cost_calc_failure_fails_open_and_does_not_block_the_release 552; unsupported_product_fails_open_rather_than_mis_costing 570; unwired_calculator_degrades_loudly 588.

## `tests/unit/test_e5_cleanup.py`

Names: capital/kill_switch.py, core/state_store.py, orders/order_reconciler.py

h25_bind_trade_attaches_trade_id_to_log_records 51; h25_reconciler_entry_points_use_bound_logger 85; h10_is_active_for_dispatch_removed_from_class 124; h14_count_signals_today_counts_signals 171; h14_count_trades_today_unchanged 199.

## `tests/unit/test_effect_telemetry.py`

Names: config/expected_managers.yaml, core/effect_telemetry.py

handle_is_idempotent_same_object_and_counts 82; assert_ok_when_everything_expected_registers 94; assert_paper_fails_fast_on_missing_registration 101; assert_live_alerts_and_continues_never_raises 109; assert_live_survives_notifier_failure 124; assert_flags_ghost_and_unknown 132; census_lines_states_and_clean_mismatch 145; census_mismatch_classes_i_ii_iii_iv 160; census_deterministic_across_two_emits 179; census_covered_existing_derive_and_failure 189; census_never_raises_even_on_broken_logger 201; frozen_registry_parses_with_expected_states 216.

## `tests/unit/test_emergency_exit_tag_fix.py`

Names: orders/order_reconciler.py, tests/unit/test_zerodha_adapter.py

over_length_tag_truncated_and_accepted_at_boundary 55; short_tag_passes_through_unchanged_idempotent 66; none_tag_is_safe 73; hard_kill_length_tag_is_truncated 81; paper_mode_unaffected_by_long_tag 92; check9_emergency_exit_uses_broker_safe_tag 114.

## `tests/unit/test_entry_gate.py`

Names: core/state_store.py, core/time_authority.py, screening/entry_gate.py

constructor_invalid_poll_interval 174; start_stop_is_running 205; double_start_is_noop 216; stop_before_start_is_noop 229; stop_joins_within_5s 237; add_inserts_entry 254; add_duplicate_raises 266; remove_returns_true 280; remove_unknown_returns_false 291; remove_clears_failure_count 299; watchlist_returns_copy 312; size_multiple 322; add_while_gate_stopped 333; price_hit_long_in_zone 346; price_no_hit_long_outside_zone 363; price_hit_short_in_zone 379; price_hit_boundary_lower 395; price_hit_boundary_upper 411; price_no_hit_just_outside_lower 427; price_no_hit_just_outside_upper 443; tolerance_zone_calculation 459; tolerance_pct_zero_exact_price_only 471; timeout_releases_entry 496; price_hit_before_timeout 512; multiple_entries_independent_timeout 527; not_yet_timed_out_no_release 554; quote_failure_once_no_release 577; quote_failure_two_no_release 596; quote_failure_3_consecutive_releases_unavailable 612; quote_failure_resets_on_success 635; quote_failure_symbol_a_no_affect_b 662; on_release_called_with_entry_and_reason_price_hit 698; on_release_called_on_timeout 715; on_release_raises_logged_poll_continues 729; entry_removed_before_on_release 749; release_idempotent_concurrent 768; state_store_price_hit_status 786; state_store_timeout_status 798; state_store_quote_unavailable_status 810; state_store_failure_callback_still_called 823; concurrent_add_remove_no_races 849; poll_snapshot_does_not_block_add 875; empty_watchlist_poll_is_noop 904; 100_entries_all_polled 914; poll_loop_releases_price_hit 952; poll_loop_releases_timeout 978; b2_add_persists_gate_state_row 1035; b2_release_deletes_gate_state_row 1054; b2_rehydrate_restores_watchlist 1067; b2_rehydrate_idempotent 1097; b2_rehydrate_called_by_start 1112; b2_rehydrate_skips_malformed_row 1127; fix010_release_atomically_deletes_gate_and_updates_signal 1156; fix010_release_gate_state_state_store_method_is_atomic 1188; clear_all_clears_quote_failures 1215.

## `tests/unit/test_entry_throttle.py`

Names: signals/entry_throttle.py

first_entry_passes 40; second_within_min_gap_throttled 45; third_after_gap_within_window_passes 53; fourth_within_burst_window_throttled 60; burst_resets_after_window 69; per_symbol_cooldown_blocks_same_symbol 80; per_symbol_cooldown_allows_different_symbol 88; per_symbol_cooldown_expires 95; global_takes_precedence_over_per_symbol 102; disabled_admits_all 113; metrics_per_reason 120; replay_19jun_burst_cannot_recur 134; concurrent_admit_never_exceeds_burst_max 151.

## `tests/unit/test_eod_broker_reconcile.py`

Names: core/state_store.py, scripts/eod_broker_reconcile.py

clean_verified 31; orphan_at_broker_issues 37; missing_at_broker_issues 44; pnl_mismatch_issues 50; broker_unreachable_unverified 56; processdown_is_unverified_via_unreachable 62; A_required_pnl_down_is_unverified 70; B_margin_unavailable_does_not_block_verified 77; contradiction_with_15_45_reconcile_positions 86; ledger_invariant_broken_issues 93; margin_reliable_drift_issues 99; margin_reliable_within_tolerance_verified 107; paper_self_consistency_labeled 115; margin_reliable_now_false_at_1558 123; persist_writes_verdict_and_pnl_reconciliation_correct_columns 129; TestLocalCapitalSnapshot.returns_latest_ledger_balance 156; empty_ledger_returns_zero 175.

## `tests/unit/test_eod_lifecycle_pipeline_aware.py`

Set aside (A18): test names only.

t1_delivery_only_carry_lets_the_service_exit 91; t1b_the_product_blind_count_still_sees_those_same_two_positions 106; t2_intraday_survivor_keeps_the_service_up 115; t3_identity_conflict_stays_up_and_reports 124; t3b_unresolved_identity_also_stays_up_and_reports 148; t4_mixed_book_stays_up_and_counts_only_the_stuck_mis 163; t5_empty_book_exits_exactly_as_before 170; t5b_before_window_end_is_unchanged 174; t5c_flatten_gate_still_wins_and_is_checked_first 183; a_non_sequence_read_falls_back_instead_of_reading_as_flat 195; without_a_strategy_resolver_the_old_product_blind_path_is_used 215; resolver_truth_table 238; only_cnc_is_treated_as_broker_protected 243; delivery_strategy_with_no_product_row_still_keeps_the_service_up 259; cnc_delivery_is_the_only_case_that_releases_the_service 267; t6_count_active_positions_is_still_product_blind 277; t6b_the_other_two_consumers_still_call_the_shared_count 294; t6c_the_new_read_is_consumed_only_by_the_eod_gate 313; p3a_production_passes_a_resolver_that_is_not_none 431; p3b_the_production_resolver_actually_resolves_every_shipped_strategy 451; p3c_the_thread_forwards_the_resolver_to_the_decision_function 493; p3d_a_missing_resolver_is_announced_and_names_the_consequence 545; p3e_a_wired_resolver_announces_nothing 564.

## `tests/unit/test_eod_squareoff.py`

Names: broker/order_state_machine.py, broker/zerodha_adapter.py, capital/kill_switch.py, core/events.py, core/exceptions.py, core/market_windows.py, core/state_store.py, core/time_authority.py, orders/eod_squareoff.py, orders/order_manager.py

check_and_fire_before_eod_time_returns_false 108; check_and_fire_at_eod_time_returns_true 115; check_and_fire_on_holiday_returns_false 122; check_and_fire_idempotent_same_day 130; check_and_fire_next_day_fires_again 140; kill_switch_soft_killed_during_fire 159; kill_switch_resumed_after_fire_auto_resume_true 167; kill_switch_not_resumed_if_already_active 178; pending_intraday_orders_cancelled 210; pending_delivery_orders_not_cancelled 230; cancel_failure_logs_critical_and_continues 247; cancel_broker_exception_logs_critical_continues 272; open_intraday_positions_exited_with_market_sell 344; short_position_exited_with_buy 364; open_delivery_positions_not_touched 386; exit_orders_placed_in_symbol_sorted_order 398; inter_order_delay_applied 423; co_position_exited_via_cancel_order_variety_co 450; co_cancel_rejected_marks_exit_failed 478; limit_triple_position_still_uses_reverse_market 509; exit_broker_exception_marks_exit_failed_continues 534; order_monitor_track_called_for_exit_order 562; fund_manager_not_called_for_position_exits 583; eod_squareoff_log_row_written 605; eod_squareoff_log_counts_correct 623; eod_squareoff_complete_event_published 660; fire_now_bypasses_time_check 681; fire_now_marks_fired_flag 695; fire_now_still_sets_soft_kill 711; fire_now_raise_resets_flag_allows_scheduled_retry 733; fire_now_partial_failure_resets_flag_allows_scheduled_retry 759; fire_now_retry_resets_daily_pnl_twice_nonzero 787; check_and_fire_raise_resets_flag_allows_retry 834; restart_with_log_row_no_fire 856; restart_with_failed_log_row_logs_warning 885; restart_after_1530_no_fire_critical_logged 907; state_machine_registered_for_exit_order 928; real_store_eod_log_insert_and_query 954; real_store_eod_log_missing_returns_none 985; reset_daily_pnl_called_after_fire 998; fired_for_date_reset_on_fire_exception 1009; cancel_pending_entries_updates_order_row_status 1045; eod9_skipped_late_writes_event_and_alerts 1126; b1_limit_protocol_sell_uses_ltp_minus_pct 1272; b1_limit_protocol_buy_uses_ltp_plus_pct 1303; b1_phase2_promotes_unfilled_limit_to_market 1330; b1_phase2_skips_when_position_filled_during_grace 1367; b1_audit_5_2_broker_qty_overrides_db_qty 1394; b1_audit_5_2_broker_qty_zero_skips_exit 1433; fix015_delivery_positions_excluded_from_broker_qty 1467; b1_get_quote_failure_falls_back_to_market 1517; b1_get_quote_returns_zero_ltp_falls_back_to_market 1541; b1_get_positions_failure_falls_back_to_db_qty 1563; b1_phase2_market_failure_marks_failed 1600; b1_legacy_market_protocol_unchanged 1632; e5_regular_fire_logs_naked_short_warning_for_stale_db_row 1685; e5_filter_log_carries_recovery_flag 1745; fix046_gate_state_cleared_at_eod 1811; fix046_gate_clear_failure_does_not_abort_eod 1833; fix046_no_gate_wired_skips_clear 1855; fix047_wal_checkpoint_called_at_eod 1878; fix047_checkpoint_failure_does_not_abort_eod 1896; fix047_checkpoint_logs_stats 1914; fix182_daily_summary_includes_closed_manual 1936; fix182_daily_summary_no_closed_adds_human_note 1968; fix182_residual_sweep_flattens_system_orphan_skips_human 1994; fix182_residual_sweep_skips_handled_symbols 2032; fix182_residual_sweep_ignores_cnc_and_zero_qty 2053.

## `tests/unit/test_eod_verify_honest.py`

Names: core/state_store.py, scripts/eod_verify.py

no_false_verified_live_no_feeder 67; real_columns_divergence_detected 79; paper_pnl_na 93; exit_code_nonzero_on_issues 104; exit_code_zero_on_pending 115; genuine_verified_preserved 125.

## `tests/unit/test_events.py`

Names: capital/kill_switch.py, core/events.py, core/exceptions.py

subscribe_publish_roundtrip 51; multiple_subscribers_all_invoked 69; envelope_event_id_auto_generated 87; envelope_ts_auto_generated_ist_aware 94; envelope_source_module_stored 107; two_events_get_different_event_ids 113; failing_subscriber_does_not_skip_siblings 124; dispatch_error_is_trading_system_error 147; dispatch_error_carries_context 161; publish_with_no_subscribers_is_noop 181; subscribers_for_other_types_not_invoked 189; order_filled_typed_fields 205; position_closed_typed_fields 225; kill_switch_activated_typed_fields 242; kill_switch_activated_ks8_fields 254; capital_drift_detected_typed_fields 284; all_four_event_types_are_event_subclasses 298; subscribe_rejects_non_event_type 308; subscribe_rejects_instance_not_type 320; subscribe_accepts_valid_event_subclass 332; order_filled_om6_fields 346; eod_squareoff_complete_typed_fields 371; eod_squareoff_complete_defaults 397; async_dispatch_handler_is_called 415; async_dispatch_does_not_block_publisher 430; async_dispatch_exception_does_not_raise_to_publisher 451; async_and_sync_subscribers_coexist 468; order_placer_subscribes_order_filled_synchronously 489.

## `tests/unit/test_evidence_contract.py`

Set aside (A18): test names only.

each_capture_point_emits_a_record 84; records_are_append_only 93; full_payload_is_COMPLETE 109; missing_optional_context_is_PARTIAL_not_FAILED 121; missing_identity_is_FAILED_and_never_hidden_behind_PARTIAL 133; unresolvable_arm_is_FAILED_and_no_default_is_invented 146; missing_config_hashes_is_FAILED 158; a_FAILED_record_is_still_written 166; contract_version_and_evidence_epoch_are_present 177; evidence_epoch_is_not_a_timestamp_alias 185; config_hashes_are_the_ones_supplied 196; fingerprint_is_computed_from_deployed_bytes_not_a_git_ref 207; fingerprint_changes_when_a_deployed_file_changes 215; fingerprint_is_stable_for_unchanged_bytes 224; fingerprint_ignores_pyc_and_non_python 230; fingerprint_distinguishes_a_rename_from_an_edit 241; absent_fingerprint_makes_the_record_FAILED 252; filename_carries_the_arm_and_the_date 266; two_arms_never_share_a_file 272; capture_failure_never_raises 297; first_failure_alerts_once_then_counted 304; failure_state_resets_at_the_day_boundary 320; a_broken_critical_sink_still_does_not_raise 335; recorder_off_is_byte_identical 347; missing_evidence_attribute_is_inert 360; a_payload_that_raises_cannot_escape 373; capture_sites_pass_lazy_payloads 393; capture_failure_does_not_change_the_outcome 405; no_reject_path_bypasses_capture 428; all_four_terminal_pipeline_reject_handlers_are_covered 447; p1_and_p3_capture_sites_exist 462; step_statuses_is_captured_at_p3 471; evidence_is_excluded_from_output_retention 486; evidence_enters_the_backup_set 494; backup_never_deletes_or_truncates_the_source 512; only_what_the_caller_supplied_is_recorded 526; ts_defaults_to_capture_time_but_never_overwrites_the_decision_time 536; artefact_manifest_matches_the_enumeration 567; manifest_count_and_hash_are_pinned 591; manifest_itself_is_not_in_the_artefact_set 601; p3_identity_fields_are_required_not_optional 611; p3_missing_identity_is_FAILED_and_fires_the_sentinel 618; p3_with_identity_present_is_not_FAILED 636; p3_call_sites_supply_identity_from_the_enclosing_scope 642; p2_identity_is_required_and_the_measurement_stays_written_down 660; the_critical_sink_writes_a_real_sentinel_through_the_real_notifier 674; main_builds_the_recorder_guarded_and_with_the_real_sink 705; a_payload_that_cannot_be_built_is_counted_alerted_and_leaves_a_hole 741; the_failure_ledger_is_persisted_one_line_per_event 775; a_failure_ledger_that_cannot_be_written_still_does_not_raise 794; p3_is_captured_even_when_the_db_write_fails 811; reanchored_comes_from_the_reanchor_itself 880; no_rejected_status_write_anywhere_bypasses_capture 948; every_allowed_bypass_is_still_dormant 969; queue_full_reject_is_captured 978; every_placement_dispatch_emits_p1 1013; the_gate_resume_emits_p1 1030; backup_extends_an_older_backup_when_the_source_has_grown 1071; backup_refuses_to_overwrite_when_the_source_is_not_an_extension 1085; the_failure_ledger_is_backed_up_too 1110; evidence_survives_output_retention_by_the_planner_itself 1127; evidence_backups_survive_backup_retention_by_the_planner_itself 1151; p2_unresolvable_identity_is_FAILED_and_fires_the_sentinel 1202; a_placeholder_identity_is_not_an_identity 1221; p2_pre_lookup_reject_resolves_strategy_from_the_scanner 1231; p2_post_lookup_reject_carries_the_strategy_step2_bound 1245; p2_unmapped_scanner_is_FAILED_never_guessed 1257; evidence_strategy_mirrors_step2_extraction 1282; step2_extraction_is_still_the_one_the_mirror_copies 1290; queue_full_capture_never_inherits_the_unknown_fallback 1299; reject_prepared_supplies_identity_from_the_candidate 1340; admit_prepared_reject_supplies_identity_from_the_candidate 1354; the_dormant_resumes_supply_p2_identity_and_are_honestly_PARTIAL 1367; every_context_field_has_exactly_one_class_everywhere 1403; p3_shape_is_read_from_the_verdicts_own_status 1430; every_status_the_screener_can_emit_has_a_p3_shape 1434; the_p3_shape_table_assumes_the_hard_gate_is_not_enforcing 1469; an_absent_NA_field_is_COMPLETE_but_an_absent_OPTIONAL_one_is_PARTIAL 1491; a_placeholder_score_on_an_unscored_verdict_is_moved_aside_not_recorded 1505; an_unclassified_status_is_the_strictest_shape 1519; a_normal_p1_through_the_real_pipeline_reads_COMPLETE 1534; a_normal_p3_through_the_real_screener_reads_COMPLETE 1570; the_unscored_p3_shapes_read_COMPLETE_without_a_fake_score 1588; the_backup_is_labelled_same_disk_everywhere_it_is_described 1620.

## `tests/unit/test_exceptions.py`

Names: core/exceptions.py, core/time_authority.py

root_catches_all_sub_exceptions 66; sub_root_catches_its_own_leaves 96; every_class_has_severity_attribute 117; severity_values_match_decisions 127; severity_accessible_on_instance 141; message_stored_in_args 151; context_dict_stores_kwargs 158; empty_context_is_valid 171; context_keys_preserved_exactly 177; no_positional_args_beyond_message 190; clockskew_importable_from_core_exceptions 205; clockskew_importable_via_time_authority_reexport 213; clockskew_from_both_locations_is_same_class 221; full_isa_chain 233; product_not_supported_error_instantiation 260; product_not_supported_error_severity 274; product_not_supported_error_isa_broker_error 281; invalid_transition_error_instantiation 293.

## `tests/unit/test_exit_alert_sign.py`

Names: orders/order_placer.py

tgt_hit_loss_shows_minus 15; tgt_hit_profit_shows_plus 24; sl_hit_loss_shows_minus 31; sl_hit_profit_shows_plus 38; sign_always_follows_net_pnl 46; zero_pnl_shows_plus 57; mode_and_direction_rendered 63.

## `tests/unit/test_f1_disk_config_floor.py`

Names: core/config_loader.py

f1_min_free_disk_gb_reads_from_logging_not_system 19.

## `tests/unit/test_f2_functional_status.py`

Names: core/state_store.py, scripts/cron_officer.py, utils/cron_heartbeat.py

encode_parse_roundtrip 33; record_heartbeat_execution_and_functional_are_independent 42; heartbeat_timer_carries_functional_status 54; officer_surfaces_email_delivery_degraded 64.

## `tests/unit/test_f3_cron_drift_markers.py`

Names: config/cron_registry.yaml, core/cron_registry.py, core/state_store.py, scripts/check_cron_drift.py

marker_job_with_fresh_marker_not_flagged 29; marker_job_without_marker_is_still_flagged 50.

## `tests/unit/test_f4_hygiene.py`

Names: config/cron_registry.yaml, core/cron_registry.py

stale_telegram_ban_purged 15.

## `tests/unit/test_f6_leg_held_qty_predicate.py`

Names: orders/cnc_gtt_monitor.py

t1_exit_leaves_held_zero_so_finalize_is_reachable 68; trap_neither_abs_nor_signed_sum_is_accepted 78; t1_exit_of_a_settled_holding_that_is_already_gone 88; same_day_buy_still_counts_toward_held 97; settled_holding_still_counts_toward_held 104; partial_remainder_still_reaches_reprotect 111; non_cnc_positions_are_ignored 118; reachability_held_zero_is_the_door_to_finalize 127.

## `tests/unit/test_fetch_daily_candles_indices.py`

Names: core/db_connect.py, scripts/fetch_daily_candles.py

load_index_universe_reads_real_config 75; load_index_universe_missing_file_is_failsafe 80; fetch_indices_stores_rows_with_zero_volume 86; fetch_indices_failsafe_one_index_fails 103; fetch_indices_unknown_symbol_skipped 115; fetch_indices_empty_universe_is_noop 123; fetch_single_day_runs_indices_then_stock_path 131.

## `tests/unit/test_fix062_token_invalidation.py`

Names: main.py

invalidate_token_renames_file 18; invalidate_token_missing_file_logs_warning 46; mark_auth_failed_sets_flag 70; critical_callback_marks_auth_failure 88; critical_callback_non_auth_error_does_not_mark 115; shutdown_invalidates_token_if_flag_set 142; shutdown_does_not_invalidate_if_flag_not_set 190.

## `tests/unit/test_fix063_two_pass_eod.py`

Names: broker/order_state_machine.py, broker/zerodha_adapter.py, capital/fund_manager.py, capital/kill_switch.py, core/events.py, core/market_windows.py, core/schema.sql, core/state_store.py, orders/eod_squareoff.py

two_pass_with_2s_sleep 35; phantom_fill_caught_in_pass2 82; no_fills_during_gap_normal_flow 185.

## `tests/unit/test_fix064_flag_based_reconnect.py`

Names: core/time_authority.py, data/live_feed.py

watchdog_sets_flag_not_close 53; consumer_detects_flag_and_closes 113; close_called_from_consumer_thread 147; multiple_flag_sets_single_close 190; reconnection_after_flag_close 223; flag_cleared_even_on_exception 268; paper_mode_no_watchdog_no_flag 304; consumer_no_close_if_ticker_none 331; full_watchdog_flag_close_flow 368.

## `tests/unit/test_fix065_market_hours_guard.py`

Names: deploy/hooks/market_hours_guard.sh

the_guard_actually_exists 57; push_during_market_hours_rejected 65 x4; push_outside_market_hours_allowed 74 x6; weekend_always_allowed 79; force_deploy_bypasses_during_market_hours 87; force_deploy_is_case_sensitive 93; multiple_force_deploy_tags_still_bypass 99; unparseable_clock_fails_open 107 x4; leading_zero_hours_are_not_parsed_as_octal 114; guard_is_wired_into_pre_receive_not_post_receive 124.

## `tests/unit/test_fix066_entry_offset_margin.py`

Names: capital/fund_manager.py, capital/position_sizer.py, core/events.py, core/state_store.py

entry_offset_pct_applied_to_margin 88; entry_offset_pct_zero_unchanged_margin 137; entry_offset_pct_default_zero 167; entry_offset_pct_one_percent 194; qty_by_capital_reduced_with_offset 226.

## `tests/unit/test_fix067_ms1_fresh_anchor.py`

Names: broker/zerodha_adapter.py, signals/signal_processor.py, tests/unit/test_signal_processor.py

t1_d1_convention_calls_get_quote_with_a_list 154; t2_fresh_sl_and_tgt_reanchored_from_live_ltp 167; t3_sizing_and_reservation_use_fresh_anchor 184; t4_h7_portfolio_lock_section_unchanged_by_reanchor 201; t5_retest_entry_estimate_uses_live_ltp_via_list_convention 217; t6_parity_paper_style_provider_same_reanchor 228; pullback_strategy_skips_fresh_reanchor 244.

## `tests/unit/test_fix068_timeout_recovery.py`

Names: broker/order_state_machine.py, core/exceptions.py, core/time_authority.py, orders/order_placer.py, orders/order_reconciler.py

unknown_in_flight_state_exists 35; unknown_in_flight_transitions 40; state_machine_pending_to_unknown_in_flight 58; state_machine_unknown_in_flight_to_complete 68; state_machine_unknown_in_flight_to_failed 77; order_placer_timeout_error_handling 90; order_placer_timeout_recovery_queue_methods 159.

## `tests/unit/test_fix073_eod_entry_cutoff.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, broker/product_resolver.py, broker/zerodha_adapter.py, capital/fund_manager.py, core/events.py, core/exceptions.py, core/ids.py, core/market_windows.py, core/state_store.py, core/time_authority.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py

TestFix073EodEntryCutoff.order_rejected_past_eod_cutoff_15_16 201; order_proceeds_before_eod_cutoff_15_14 230; order_rejected_exactly_at_cutoff_15_15_00 262; configurable_cutoff_time 289; no_market_windows_skips_check 318.

## `tests/unit/test_fix074_numeric_cast.py`

Names: core/state_store.py, core/time_authority.py, signals/webhook_receiver.py

TestFix074NumericCast.string_price_cast_to_float 80; float_price_unchanged 111; invalid_critical_price_rejected 142; invalid_entry_price_rejected 173; noncritical_sl_pct_string_cast 201; noncritical_field_invalid_set_to_none 231; missing_price_field_handled 262; multiple_fields_cast_correctly 288; none_value_skipped 317.

## `tests/unit/test_fix075_price_drift.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, broker/product_resolver.py, broker/zerodha_adapter.py, capital/fund_manager.py, core/events.py, core/exceptions.py, core/ids.py, core/state_store.py, core/time_authority.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py

TestFix075PriceDrift.drift_above_threshold_top_up_succeeds 210; drift_below_threshold_no_top_up 271; drift_requires_top_up_insufficient_capital 321; quote_fn_fails_proceeds_with_original 372; configurable_threshold 418; no_live_feed_skips_drift_check 465.

## `tests/unit/test_fix128_circuit_breaker.py`

Names: broker/order_monitor.py, broker/order_state_machine.py, broker/zerodha_adapter.py, core/events.py, core/exceptions.py, core/time_authority.py

TestApiFailureCircuitBreaker.general_error_counts_toward_limit 137; three_consecutive_errors_fire_critical 153; success_resets_api_fail_counter 177; timeout_error_does_not_count_as_api_failure 201; TestPartialFillCircuitBreaker.partial_fill_entry_cancelled_immediately 221; partial_fill_past_timeout_cancelled 236; exit_leg_partial_not_cancelled 254; TestForceCloseCircuitBreaker.force_close_not_triggered_before_time 277; force_close_fires_at_configured_time 294; force_close_fires_only_once_per_day 312; force_close_skips_exit_legs 330; force_close_no_callback_no_error 349.

## `tests/unit/test_fix128_daily_loss_sequence.py`

Names: none

TestDailyLossSequence.sequence_order_alert_then_eod_then_kill 82; telegram_alert_severity_critical 105; soft_kill_always_fires_even_if_eod_raises 118; soft_kill_fires_without_eod 133; soft_kill_fires_without_eod_ref_eod_none 144; no_hard_kill_only_soft_kill 155; eod_fire_now_called_with_correct_args 166; notifier_failure_does_not_abort_sequence 180.

## `tests/unit/test_fix128_pnl_reconciliation.py`

Names: core/ids.py, core/state_store.py, core/time_authority.py, scripts/reconcile_pnl.py

TestStateStorePnlHelpers.get_today_closed_pnl_no_trades_returns_zero 69; get_today_closed_pnl_sums_closed_trades 77; get_today_closed_pnl_excludes_other_dates 87; upsert_pnl_reconciliation_insert_and_fetch 96; upsert_pnl_reconciliation_idempotent 117; get_pnl_reconciliation_missing_returns_none 138; TestRunReconciliation.paper_mode_skips_broker_fetch 153; paper_mode_persists_to_db 166; variance_within_limit_no_alert 181; variance_minor_sends_alert 209; variance_major_triggers_soft_kill 236; broker_fetch_error_stores_error_status 267; dry_run_does_not_write_db 297.

## `tests/unit/test_fix128_token_monitor.py`

Names: broker/token_monitor.py, core/time_authority.py

TestTokenMonitorPaperMode.paper_mode_check_now_always_valid 53; paper_mode_start_noop 65; TestTokenMonitorValidToken.valid_token_check_returns_true 76; valid_token_no_telegram_alert 88; TestTokenMonitorExpiry.expired_token_check_returns_false 102; expired_token_fires_on_expiry 112; expiry_callback_fires_only_once 127; expiry_sends_telegram_critical 144; expiry_uses_soft_kill_not_hard_kill 162; TestTokenMonitorMarketHours.is_market_hours_true_inside_window 181; is_market_hours_false_before_open 190; no_window_configured_always_returns_true 201.

## `tests/unit/test_fix129_cold_start_safety.py`

Names: broker/order_monitor.py, capital/fund_manager.py, core/ids.py, core/state_store.py, core/time_authority.py, orders/order_reconciler.py

TestColdStartSafetyAlreadyImplemented.mark_trade_manually_closed_helper_exists 71; mark_trade_manually_closed_idempotent 85; reconciler_has_check1_manual_close 99; reconciler_has_check2_orphan_adoption 106; reconciler_has_check9_missing_exits 113; reconciler_has_reconcile_once 120; fund_manager_has_rehydrate 127; order_monitor_has_rehydrate 134.

## `tests/unit/test_fix129_graceful_shutdown.py`

Names: broker/order_monitor.py, broker/order_state_machine.py, broker/zerodha_adapter.py, core/events.py, core/time_authority.py

TestCancelAllEntryOrders.entry_orders_cancelled_on_shutdown 82; exit_legs_preserved 96; empty_watch_list_no_error 114; cancel_failure_non_fatal 125; unset_leg_treated_as_entry 138; returns_correct_count 150.

## `tests/unit/test_fix129_ntp_check.py`

Names: utils/startup_checks.py

TestNtpCheck.no_drift_passes 81; drift_within_warn_passes 94; drift_between_warn_and_block 108; drift_exceeds_block_fails 122; fetch_failure_is_skipped_not_blocking 135; the_tolerance_cannot_mask_a_threshold_misclassification 151; a_drift_just_over_block_is_still_caught 167; result_contains_ntp_host 186; thresholds_stored_in_result 198.

## `tests/unit/test_fix129_order_state_validation.py`

Names: core/ids.py, core/state_store.py, core/time_authority.py

TestReconciliationStatusColumn.schema_v16_has_reconciliation_status_column 68; update_sets_ok_status 86; update_sets_sl_missing_status 103; update_missing_order_id_is_noop 120; status_can_be_overwritten 129.

## `tests/unit/test_fix129_rejection_handling.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, broker/product_resolver.py, broker/zerodha_adapter.py, core/events.py, core/exceptions.py, core/ids.py, core/state_store.py, core/time_authority.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py, orders/order_protocol_co.py, orders/order_protocol_limit.py

TestRejectionAlert.broker_rejection_sends_telegram_warning 137; notifier_none_does_not_raise 162; slippage_guard_no_duplicate_alert 181; broker_zero_fill_cancellation_sends_alert 210; cancellation_no_alert 255.

## `tests/unit/test_fix130_eod_pre_alert.py`

Names: core/ids.py, core/state_store.py, core/time_authority.py, main.py

TestEodPreAlert.alert_sent_when_open_positions 59; no_alert_when_no_open_positions 81; no_alert_when_notifier_is_none 96; alert_body_includes_count 109; eod_pre_alert_thread_uses_is_trading_holiday 128.

## `tests/unit/test_fix130_latency_tracking.py`

Names: core/ids.py, core/state_store.py, core/time_authority.py, orders/order_manager.py

TestLatencyTracking.schema_has_latency_columns 85; latency_computed_on_fill 115; latency_non_negative 147; missing_signal_does_not_raise 172.

## `tests/unit/test_fix130_partial_fill.py`

Names: broker/order_monitor.py, broker/order_state_machine.py, broker/zerodha_adapter.py, core/events.py, core/time_authority.py

TestPartialFillImmediate.entry_leg_cancelled_immediately_on_first_partial 108; sl_leg_not_immediately_cancelled 121; tgt_leg_not_immediately_cancelled 134; partial_event_fires_with_correct_qty 146; second_partial_poll_does_not_cancel_again 164.

## `tests/unit/test_fix130_sl_gap_buffer.py`

Names: strategies/schema.py

TestSLGapBuffer.long_buffer_applied_in_window 113; short_buffer_applied_in_window 127; no_buffer_after_gap_window 139; no_buffer_when_zero 148; at_window_boundaries 157; strategy_schema_has_field 168.

## `tests/unit/test_fix130_strategy_governor.py`

Names: capital/strategy_governor.py, core/ids.py, core/state_store.py, core/time_authority.py

TestStrategyGovernor.disabled_never_pauses 90; no_history_allows_trading 100; pause_fired_when_loss_exceeds_threshold 110; no_pause_when_loss_below_threshold 128; no_pause_after_cutoff_time 145; already_paused_returns_true 161; telegram_alert_sent_on_pause 180; pause_alert_dispatches_with_required_severity 201; pause_alert_states_both_restart_branches 222.

## `tests/unit/test_fix131_broker_costs.py`

Names: broker/cost_calculator.py, config/broker_costs.yaml, core/config_loader.py

TestBrokerCostYamlExplicit.yaml_loads_without_error 51; missing_required_field_raises_validation_error 65; extra_unknown_field_raises_validation_error 85; negative_rate_raises_validation_error 91; zero_gst_raises_validation_error 97; no_hardcoded_fallbacks_in_cost_calculator 103; correct_intraday_cost_calculated 122.

## `tests/unit/test_fix131_config_drift.py`

Names: config/broker_costs.yaml, config/system_config.yaml, core/state_store.py, core/time_authority.py, utils/startup_checks.py

TestConfigDrift.no_change_returns_unchanged 47; changed_file_detected 63; new_file_detected_as_change 81; cold_start_no_change_reported 98.

## `tests/unit/test_fix131_telegram_rate_limit.py`

Names: alerts/telegram_notifier.py, core/state_store.py

TestSlidingWindowRateLimiter.acquires_within_limit 46; blocks_when_over_limit 54; count_recent_returns_zero_when_empty 80; TestTelegramRateLimit.rate_limiter_wired_in_notifier 88; configurable_max_retries 95; configurable_retry_backoff 102; retry_on_timeout 109; critical_fallback_log_written_on_failure 127; rate_limiter_acquire_before_post 153; TestTelegramAlertsSchema.schema_v18_has_telegram_alerts_table 183.

## `tests/unit/test_fix131_wal_checkpoint.py`

Names: core/state_store.py, scripts/wal_checkpoint.py

TestWalCheckpoint.checkpoint_wal_method_exists 26; checkpoint_wal_returns_stats_dict 34; checkpoint_wal_on_empty_db 46; checkpoint_wal_uses_passive_mode 60; wal_checkpoint_script_exists 73.

## `tests/unit/test_fix132_breakeven_manager.py`

Names: orders/breakeven_manager.py, strategies/schema.py

TestBreakevenManagerLong.breakeven_triggered_at_60_pct 97; partial_lock_triggered_at_80_pct 115; breakeven_fires_only_once 135; below_threshold_no_modification 148; partial_lock_skips_breakeven_step 159; TestBreakevenManagerShort.short_breakeven_triggered 179; short_partial_lock_triggered 197; TestBreakevenManagerBrokerFailure.no_state_update_on_broker_failure 218; TestStrategyConfigTrailingSL.trailing_sl_fields_have_defaults 238; trailing_sl_enabled_configurable 264.

## `tests/unit/test_fix132_email_fallback.py`

Names: alerts/telegram_notifier.py

TestEmailFallbackCritical.critical_telegram_fail_sends_email 66; warning_telegram_fail_no_email 105; email_smtp_error_logged_not_raised 129; email_disabled_no_attempt 157; no_email_config_no_crash 173; missing_env_vars_no_crash 189; telegram_success_no_email 212.

## `tests/unit/test_fix132_healthcheck.py`

Names: scripts/healthcheck_server.py

TestHealthEndpoint.health_returns_200_with_correct_fields 47; metrics_merges_runtime_provider 72; health_zero_trades 89; health_db_error_does_not_crash 99; health_content_type_json 114; health_404_on_other_routes 123; TestMetricsCapitalRedirect.deployed_pct_is_real_and_nonzero_against_open_positions 194; no_init_row_states_a_reason_instead_of_a_silent_zero 204; a_failing_opening_capital_read_does_not_cost_the_other_metrics 212.

## `tests/unit/test_fix133_angelone_stub.py`

Names: broker/angelone_adapter.py, core/config_loader.py

TestAngelOneStub.place_order_raises 22; cancel_order_raises 28; modify_order_raises 34; get_positions_raises 40; get_order_status_raises 46; has_all_interface_methods 52; TestBrokerConfig.broker_config_in_system_config 64.

## `tests/unit/test_fix133_dynamic_sizing.py`

Names: capital/fund_manager.py, capital/position_sizer.py

TestDynamicSizingCap.high_perf_weight_larger_qty 45; low_perf_weight_smaller_qty 56; perf_weight_zero_skips_the_trade 67; perf_weight_large_capped_at_2x 92; perf_weight_breakdown_recorded 105.

## `tests/unit/test_fix133_entry_windows.py`

Names: strategies/loader.py, strategies/schema.py

TestEntryWindows.all_strategies_uniform_window 21; schema_has_entry_time_fields 40.

## `tests/unit/test_fix133_metrics.py`

Names: scripts/healthcheck_server.py

TestMetricsEndpoint.metrics_returns_all_fields 74; metrics_db_error_still_200 103; prometheus_text_format 115; metrics_content_type_json 132.

## `tests/unit/test_fix133_multi_account.py`

Names: core/account_registry.py

TestMultiAccountDetection.multi_account_logs_warning 36; single_account_no_warning 58; example_csv_exists 76.

## `tests/unit/test_fix133_replay_signals.py`

Names: core/state_store.py, scripts/replay_signals.py, strategies/loader.py

TestFetchSignals.fetch_signals_in_date_range 85; TestReplayOneSignal.traded_signal_replays_as_would_trade 102; unknown_strategy_skipped 126; no_trigger_price_skipped 143; TestWriteCsv.csv_written_with_correct_columns 167.

## `tests/unit/test_fix133_trade_journal.py`

Set aside (D-77): test names only.

TestTradeJournal.journal_entry_created 72; slippage_assessment 94; idempotent_rerun 105; no_trades_zero_entries 117; date_column_populated 124.

## `tests/unit/test_fix134_backpressure.py`

Names: core/state_store.py, signals/webhook_receiver.py, utils/startup_checks.py

TestHealthQueueDepth.health_includes_queue_depth 81; TestGraduatedBackpressure.below_warning_no_header 91; at_warning_threshold_gets_header 100; at_reject_threshold_returns_503 112; queue_depth_header_format 123; parity_same_thresholds 135; TestHealthAuth.unauthenticated_health_is_denied_when_a_secret_is_configured 177; unauthenticated_health_leaks_no_system_state 183; health_with_correct_token_returns_full_detail 191; health_with_wrong_token_is_denied 199; health_without_a_secret_configured_stays_open 205; health_is_now_behind_the_per_ip_rate_limiter 213; TestHealthRequireHmac.require_hmac_resolves_true 280; token_only_is_refused_when_require_hmac 286; valid_hmac_still_authenticates_when_require_hmac 301; wrong_hmac_is_refused_when_require_hmac 309; require_hmac_true_does_not_fall_through_to_token 315; token_still_works_when_require_hmac_false 326; hmac_still_works_when_require_hmac_false 333; no_secret_stays_open_regardless_of_require_hmac 339; TestS4SeamUnchangedByP1.unauthenticated_health_is_401_under_both_require_hmac_settings 367; boot_self_check_still_maps_that_401_to_reachable 383.

## `tests/unit/test_fix134_instrument_validation.py`

Names: scripts/refresh_instruments.py

TestRowCountValidation.sufficient_rows_pass 42; too_few_rows_fail 48; exactly_min_rows_pass 54; one_below_min_fails 59; empty_rows_fail 64; TestRequiredSymbolValidation.all_required_present 73; missing_required_fails 78; custom_required_set 84; TestZeroTokenValidation.low_zero_pct_passes 96; high_zero_pct_fails 101; TestRefreshAlert.alert_sent_on_failure 112; no_notifier_no_crash 121; notifier_failure_silenced 124; TestFallbackBehavior.main_exits_on_missing_security_master 134; validation_does_not_modify_existing_csv 140; TestMultipleErrors.accumulates_all_errors 153.

## `tests/unit/test_fix134_liquidity_check.py`

Names: core/config_loader.py, orders/order_placer.py

TestDisabledCheck.disabled_returns_ok 60; disabled_skips_quote_call 66; TestSpreadCheck.narrow_spread_passes 76; wide_spread_rejected 82; exact_threshold_passes 89; just_above_threshold_rejected 95; TestDepthCheck.sufficient_depth_passes 106; buy_side_checks_sell_depth 112; sell_side_checks_buy_depth 119; exact_min_depth_passes 126; one_below_min_depth_rejected 132; TestBestEffort.empty_quote_returns_ok 143; missing_symbol_returns_ok 148; zero_ltp_returns_ok 153; zero_bid_returns_ok 159; exception_returns_ok 165; no_depth_key_returns_ok 171; empty_buy_depth_returns_ok 178; TestTelegramAlerts.spread_rejection_sends_alert 193; depth_rejection_sends_alert 203; notifier_failure_silenced 212; no_alert_on_pass 220; TestConfigModel.entry_gate_config_has_liquidity_fields 232; parity_paper_skips 239.

## `tests/unit/test_fix134_reconcile_positions.py`

Names: core/state_store.py, core/time_authority.py, scripts/reconcile_positions.py, scripts/zerodha_login.py

TestSystemPositions.no_open_trades 58; long_trade 62; short_trade 67; closed_trade_excluded 72; zero_qty_excluded 77; TestPaperMode.paper_returns_ok_for_all 87; paper_writes_db 99; paper_dry_run_no_db 113; TestLiveMode.all_match 133; orphan_at_broker 146; missing_at_broker 159; qty_mismatch 173; mismatch_sends_telegram 185; broker_fetch_error 201; results_stored_in_db 212; mixed_positions 230; credentials_threaded_to_fetch 246; TestResolveCredentials.account_path_resolves 275; account_missing_env_raises 284; account_not_found_raises 289; token_file_missing_raises 293; empty_access_token_raises 299; stale_token_warns_but_proceeds 306; generic_fallback_when_no_account 316; generic_fallback_missing_raises 322.

## `tests/unit/test_fix134_sl_breach.py`

Names: core/state_store.py, core/time_authority.py, orders/sl_breach_monitor.py

TestExposedTradeDetection.no_trades_returns_empty 76; trade_with_active_sl_not_exposed 81; trade_without_sl_is_exposed 88; trade_with_cancelled_sl_is_exposed 95; closed_trade_not_exposed 102; zero_qty_not_exposed 110; TestBreachDetection.long_ltp_below_sl_triggers 121; long_ltp_above_sl_no_trigger 128; short_ltp_above_sl_triggers 135; short_ltp_below_sl_no_trigger 142; breach_with_active_sl_no_trigger 149; no_duplicate_fire 157; TestEmergencyExit.paper_mode_no_order_placed 170; live_mode_places_marketable_limit_order 178; live_short_exit_side_is_buy 200; telegram_alert_sent 211; notifier_failure_silenced 222; db_updated_with_emergency_reason 231; adapter_failure_logged_not_raised 242; reset_fired_allows_refire 251; TestEdgeCases.unknown_token_ignored 265; zero_ltp_ignored 272; missing_token_field_ignored 279; ltp_equals_sl_triggers_long 284; ltp_equals_sl_triggers_short 291.

## `tests/unit/test_fix134_strategy_metrics.py`

Names: core/state_store.py, core/time_authority.py, scripts/compute_strategy_metrics.py

TestComputeSharpe.insufficient_data_returns_none 65; one_day_returns_none 69; positive_sharpe 74; mixed_returns_nonzero_sharpe 83; negative_sharpe 92; sharpe_annualized 101; TestComputeWinRate.no_trades 118; all_winners 124; mixed_win_rate 133; TestRunStrategyMetrics.computes_and_stores 147; dry_run_no_db_write 163; multiple_strategies 178; TestDemotion.no_demotion_with_good_sharpe 197; demotion_triggers_on_bad_sharpe 213; demotion_sends_telegram 229; no_demotion_insufficient_data 248; parity_same_computation 264.

## `tests/unit/test_fix134_ws_reconnect.py`

Names: core/config_loader.py, data/live_feed.py

TestReconnectHardening.reconnect_count_increments 26; noreconnect_triggers_soft_kill 34; noreconnect_sends_telegram 40; reconnect_sends_warning 50; on_connect_resubscribes 60; on_close_sets_disconnected 68; paper_mode_skips_connect 75; config_model_defaults 80; backoff_sequence 87; noreconnect_without_killswitch 96; reconnect_notifier_failure_silenced 101; fix189_noreconnect_offhours_no_softkill_no_critical 111; fix189_noreconnect_in_session_still_escalates 132; fix189_noreconnect_no_market_windows_failsafe_escalates 150.

## `tests/unit/test_fix135_auto_token.py`

Names: scripts/auto_refresh_token.py, scripts/zerodha_login.py

TestTotpGeneration.generates_6_digit_code 100; delegates_to_pyotp 104; TestRequestTokenExtraction.parse_from_url 114; parse_missing 117; fetch_single_hop 121; fetch_multi_hop 125; fetch_not_found_raises 133; TestLoginFlow.happy_path 143; wrong_password_is_auth_error 159; totp_retry_then_success 166; totp_fails_twice_is_auth_error 180; TestResolveEnv.prefers_account_specific 197; falls_back_to_generic 202; none_when_unset 209; TestTokenParity.saved_token_passes_is_token_valid 218; saved_token_has_paper_provider_fields 225; TestMainEntrypoint.missing_env_vars_returns_1 248; dry_run_with_env_returns_0 254; success_path_alerts_and_heartbeats 258; failure_path_alerts_critical_and_heartbeats_failed 269.

## `tests/unit/test_fix135_eod_cleanup.py`

Names: core/state_store.py, core/time_authority.py, scripts/eod_cleanup.py

TestStaleSignals.in_process_from_yesterday_expired 86; today_in_process_not_expired 96; traded_signal_not_touched 104; TestFingerprintPrune.rejected_prefix_pruned_trade_trail_kept 134; dry_run_count_equals_actual_delete 147; TestFingerprintPruneFkSafe.rejected_with_screener_child_pruned_fk_clean 185; trade_linked_signal_never_pruned 203; batched_prune_clears_backlog_over_one_batch 238; TestStaleOrders.pending_from_yesterday_cancelled 263; today_pending_not_cancelled 271; complete_order_not_touched 279; TestOrphanedSmartTgt.orphaned_deleted 292; active_trade_tgt_kept 301; TestDryRun.dry_run_does_not_modify 335.

## `tests/unit/test_fix135_fno_ban.py`

Names: core/config_loader.py, core/state_store.py, core/time_authority.py, scripts/fetch_fno_ban.py, utils/cron_heartbeat.py

TestStoreFnoBan.store_and_query 40; not_banned_returns_false 47; different_date_not_banned 50; duplicate_insert_replaces 56; empty_list_stores_nothing 66; multiple_symbols_stored 71; TestEquityVsFno.equity_strategy_ignores_ban 84; banned_symbol_detected 90; TestParity.same_check_paper_and_live 101; TestFailClosed.sentinel_blocks_all_symbols 112; sentinel_date_scoped 119; normal_ban_still_works_without_sentinel 125; TestParseSecbanCsv.parse_csv_with_bans 136; parse_csv_single_ban 142; parse_csv_no_bans 149; parse_strips_and_uppercases 155; html_error_page_treated_as_failure 161; parse_empty_raises 166; parse_unexpected_header_raises 170; parse_date_all_months 174; TestFetchSymbols.fetch_parses_csv 195; fetch_http_error_propagates 205; fetch_html_block_page_raises 212; TestMainBehaviour.success_stores_and_silent 243; fetch_failure_is_warn_not_critical 256; eq_signals_not_blocked_on_fetch_failure 271; stale_date_is_warn 287; fail_closed_writes_sentinel_when_enabled 304; dry_run_does_not_store 324; TestCronMainHeartbeat.success_records_heartbeat_exit_0 355; warn_failure_records_heartbeat_exit_0 369; TestFnoBanConfig.config_defaults_are_csv_and_fail_open 388.

## `tests/unit/test_fix135_shadow_engine.py`

Names: capital/shadow_engine.py, core/state_store.py, core/time_authority.py

TestRecordShadowTrade.records_and_returns_id 55; persists_to_db 66; disabled_returns_none 82; rejected_signal_recorded 92; TestTickSimulation.long_sl_hit 111; long_tgt_hit 127; short_sl_hit 141; short_tgt_hit 156; no_hit_stays_open 170; unknown_token_ignored 184; disabled_ignores_ticks 198; TestEodClose.close_all_eod 207; eod_with_price_map 227; already_closed_not_double_closed 240; disabled_returns_zero 252; TestDailySummary.returns_all_trades_for_date 261; empty_date_returns_empty 276.

## `tests/unit/test_fix135_strategy_config_validation.py`

Names: utils/startup_checks.py

TestCheckStrategyConfigs.valid_configs_pass 55; invalid_config_returns_error 60; missing_strategies_dir_returns_error 65; production_strategies_valid 70; empty_dir_returns_error 74; mixed_valid_invalid_returns_error 78.

## `tests/unit/test_fix135_strategy_position_cap.py`

Names: core/state_store.py, core/time_authority.py, strategies/loader.py, strategies/schema.py

TestSchemaField.default_value_is_2 57; custom_value 69; gap_strategies_have_3 82; default_strategies_have_2 89; TestDBCountCheck.no_trades_returns_zero 101; open_trades_counted 104; closed_trades_excluded 109; different_strategy_not_counted 115; at_limit_blocks 120; below_limit_allows 127; TestParity.same_cap_paper_and_live 138.

## `tests/unit/test_fix135_tick_volume.py`

Names: data/candle_store.py

TestAccumulatorVolume.initial_volume 16; default_volume_zero 24; update_accumulates_volume 31; multiple_updates_accumulate 40; zero_volume_ticks_dont_change 51; TestCandleStoreVolume.on_tick_with_volume 71; multiple_ticks_accumulate_volume 78; on_tick_without_volume_defaults_zero 86; candle_close_carries_volume 92; synthetic_candle_has_zero_volume 109.

## `tests/unit/test_fix136_batch9.py`

Set aside (D-77): test names only.

TestHolidayCalendarValidation.valid_calendar_passes 32; missing_file_warns 44; too_few_holidays_warns 50; wrong_year_warns 58; duplicate_dates_warn 69; invalid_date_format_warns 81; malformed_yaml_warns 93; parity_same_check_paper_and_live 100; TestSignalExpiry.expires_at_computation 120; signal_processor_rejects_expired 128; fresh_signal_not_expired 138; expired_alert_rate_limited 147; parity_same_expiry_paper_and_live 154; TestDashboardCompletion.dashboard_has_avg_rr 202; dashboard_has_drawdown 212; dashboard_has_kill_switch_count 221; dashboard_has_rejection_breakdown 231; dashboard_parity 240; TestScoreTransparency.signals_sheet_has_score_breakdown_header 258; score_breakdown_shows_step_scores 267; strategy_sheet_has_score_breakdown_section 287; parity_score_transparency 306; TestRRGate.rr_above_threshold_passes 334; rr_below_threshold_rejected 343; short_direction_rr_correct 354; rr_gate_disabled_when_zero 362; config_has_min_effective_rr 367; parity_same_gate_paper_and_live 372; TestCandleBackfill.trading_days_in_range 385; trading_days_excludes_weekends 393; single_day_range 398; parse_args_backfill 404; parse_args_single_date 411; parity_same_fetch_logic 417; TestSdkVersionPin.version_match_passes 429; version_mismatch_fails 438; missing_requirements_graceful 447; package_not_pinned_passes 453; parity 460.

## `tests/unit/test_fix137_batch10.py`

Set aside (D-77): test names only.

TestScreenedStocksCsv.csv_round_trip 23; csv_commas_in_rejection_reason 41; csv_empty_data 53; rejection_reason_expansion 63; parity 69; TestEodVerification.clean_day_verified 104; open_trades_flagged 114; pending_orders_flagged 122; verification_record_written 131; parity_paper_and_live 141; TestDailyReportEmptyGuard.empty_db_warning_in_dashboard 155; non_empty_db_no_warning 180.

## `tests/unit/test_fix140_price_movement_cancel.py`

Names: broker/order_monitor.py, core/config_loader.py

disabled_when_min_rr_zero 94; skipped_for_non_entry_leg 102; skipped_when_tgt_missing 112; skipped_when_sl_missing 120; long_no_cancel_when_rr_above_threshold 131; long_cancel_when_rr_below_threshold 145; long_cancel_when_ltp_at_tgt 159; long_cancel_when_ltp_past_tgt 170; long_no_cancel_when_price_moves_against 181; short_no_cancel_when_rr_above_threshold 193; short_cancel_when_rr_below_threshold 207; short_no_cancel_when_price_moves_against 221; zero_risk_distance_skipped 233; negative_risk_distance_skipped 242; ltp_fetch_failure_skips_check 254; low_threshold_only_cancels_in_extreme_cases 266; low_threshold_no_cancel_when_still_ok 281; strategy_adaptive_wider_rr_absorbs_more_drift 296; cancel_failure_logged_no_crash 327; config_loader_min_pending_rr_in_entry_gate 341; config_loader_min_pending_rr_default_zero 351; order_monitor_config_no_price_movement_cancel_pct 358.

## `tests/unit/test_fix142_final_cleanup.py`

Set aside (D-77): test names only.

TestSmartTgtMaxFailures.default_is_3 43; custom_value 47; floor_at_1 51; fires_critical_at_threshold 55; no_fire_below_threshold 62; config_field_exists 69; config_field_default 80; candle_store_docstring_mentions_order 94; check_hit_bid_ask_zero_uses_ltp 118; check_hit_short_bid_ask_zero_uses_ltp 127; exit_legs_exempt_from_fill_timeout 138; kill_switch_resume_requires_args 168; alert_watcher_config_error_path_exists 181; TestGeminiLogReview.extract_warning_plus 195; extract_empty_file 216; extract_missing_file 228; extract_max_lines 233; run_review_no_logs 247; run_review_dry_run 266; run_review_no_api_key 287; run_review_with_mock_gemini 309.

## `tests/unit/test_fix148_broker_gaps.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, broker/order_state_machine.py, broker/product_resolver.py, broker/zerodha_adapter.py, core/config_loader.py, core/events.py, core/state_store.py, core/time_authority.py, orders/breakeven_manager.py, orders/order_placer.py, orders/order_reconciler.py

TestGap5RmsSquareoff.check1_fetches_real_exit_price_from_broker_trades 216; check1_falls_back_to_ltp_when_no_broker_trades 242; check1_cancels_orphaned_sl_tgt_orders 265; check1_sends_critical_telegram 289; check1_short_trade_resolves_buy_exit 315; TestGap4NakedPosition.check9_emergency_market_close_on_missing_sl 344; check9_short_trade_buys_on_emergency 381; check9_sends_critical_telegram 408; TestGap1EmergencyExit.emergency_market_exit_places_order 442; emergency_market_exit_returns_false_on_failure 480; TestA2NetworkRecovery.monitor_logs_recovery_from_auth_failures 517; TestA3PartialRms.check4_updates_qty_and_cancels_stale_orders 581; check4_sends_telegram_alert 608; TestGap2BreakevenRetry.modify_retries_on_exception 630; modify_alerts_after_exhausted_retries 660; modify_success_resets_failure_counter 693; modify_no_sl_order_returns_silently 722; TestAdapterGetTrades.get_trades_paper_mode_returns_empty 751.

## `tests/unit/test_fix164_market_open_margin_sync.py`

Names: core/time_authority.py, main.py

sync_fires_when_started_before_market_open 96; sync_skipped_when_started_after_market_open 114; notification_sent_when_capital_changes 133; no_notification_when_capital_unchanged 155; shutdown_event_aborts_before_sync 175; holiday_skips_sync 206; paper_mode_parity 225; broker_exception_does_not_crash_thread 244.

## `tests/unit/test_fix180.py`

Names: capital/kill_switch.py, core/events.py, core/market_windows.py, core/state_store.py, tests/unit/test_order_reconciler.py, tests/unit/test_state_store.py

TestBrokerApiAvailability.weekdays_are_market_days 44; weekend_is_not_market_day 48; api_available_weekday_daytime 52; api_unavailable_weekend 56; friday_before_cutoff_available 60; friday_at_and_after_cutoff_unavailable 63; monday_morning_available 70; TestManualCloseFinancials.records_exit_price_and_pnl_on_closed_manual 79; does_not_touch_non_closed_manual_rows 101; TestKillSwitchFlatCheck.flat_when_symbol_absent 129; flat_when_qty_zero 135; not_flat_when_position_open 141; broker_error_returns_not_flat 147; TestKillSwitchExitAlertDedup.duplicate_alert_suppressed_within_window 156; distinct_trades_each_alert 171; no_notifier_is_noop 180; TestReconcilerFreshRequery.reconcile_requeries_open_trades_before_sl_logic 191.

## `tests/unit/test_fix181.py`

Names: capital/kill_switch.py, core/events.py, core/ids.py, core/market_windows.py, core/state_store.py, core/time_authority.py, orders/price_math.py, tests/unit/test_order_reconciler.py, tests/unit/test_risk_engine.py, tests/unit/test_zerodha_adapter.py, utils/holiday_guard.py

TestStep1_RoundToTick.round_up 42; round_down 46; round_nearest 50; non_default_tick 54; result_is_always_tick_multiple 60; nonpositive_tick_falls_back_to_2dp 67; TestStep1_CalcSlLimitPriceTickAligned.sell_stop_rounds_down_to_tick 74; buy_stop_rounds_up_to_tick 81; buy_stop_already_aligned 88; custom_tick_size 92; default_tick_constant 101; TestStep1_AdapterSnap.snap_sl_sell_rounds_limit_down_trigger_nearest 119; snap_sl_buy_rounds_limit_up 127; snap_limit_entry_nearest 134; snap_failsafe_without_cache 141; snap_failsafe_unknown_symbol 152; place_order_live_snaps_price_sent_to_kite 169; TestStep2_MarketableLimitPrice.sell_below_ltp 193; buy_above_ltp 197; result_tick_aligned 201; custom_tick 205; default_buffer_constant 209; invalid_ltp_raises 212; invalid_side_raises 216; TestStep2_KillSwitchExit.exit_uses_marketable_limit_when_ltp_available 238; exit_buy_side_above_ltp 248; exit_falls_back_to_market_without_ltp 258; TestStep2_OrderPlacerEmergencyExit.tag_never_exceeds_20_chars 271; TestStep3_OpenPositionsCap.max_3_allows_third 306; max_3_rejects_fourth 319; TestStep4_GetTradesByStatusAndSymbol.returns_inflight_trade_for_symbol 341; TestStep4_KillSwitchBrokerSweep.sweep_flattens_orphan_broker_position 379; sweep_skips_symbol_already_handled 412; TestStep4_ReconcilerInflightOrphan.inflight_orphan_flattened_when_kill_active 466; inflight_orphan_no_action_when_kill_inactive 486; TestStep5_CountTradesToday.failed_and_cancelled_not_counted 514; executed_statuses_counted 523; mixed_only_executed_counted 533; TestStep6_BrokerApiHolidayGuard.friday_holiday_preponment_thursday_cutoff 557; thursday_normal_when_friday_not_holiday 566; normal_friday_cutoff 573; friday_holiday_itself_unavailable 578; weekend_always_false 585; current_holiday_set_missing_file_returns_empty 590.

## `tests/unit/test_fix190_exit_safety.py`

Names: broker/position_helpers.py, signals/signal_processor.py

long_position_closes_with_sell 33; short_position_closes_with_buy 38; flat_position_skips_no_order 44; symbol_absent_is_flat 50; broker_error_falls_back_to_intended_exit 55; net_qty_sums_multiple_legs 62; none_adapter_returns_none 67; runtime_metrics_counters_and_snapshot 77; bugb_broker_quota_gauges 109; bugb_broker_quota_gauges_never_raise 147.

## `tests/unit/test_fix1_carried_position_rehydrate.py`

Names: capital/fund_manager.py, core/events.py, core/exceptions.py, core/schema.sql, core/state_store.py, core/time_authority.py, orders/order_manager.py

a_carried_delivery_with_swept_cash_does_not_kill_the_boot 195; b_carried_delivery_with_high_cash_initialises_correctly 219; c_the_carry_stays_visible_as_exposure 237; d_rehydration_creates_no_artificial_capacity 258; e_boot_and_0915_sync_agree_exactly 283; f_no_carry_is_byte_identical_to_today 325; f2_no_carry_reports_zero_on_both_carry_fields 353; g_genuine_negative_capital_still_raises 381; h_case8_settlement_sweep_lands_on_the_0915_sync 435; h2_case8_survives_any_depth_of_sweep_on_both_paths 505 x5.

## `tests/unit/test_forward_shadow.py`

Set aside (A18): test names only.

ms4_step_values_volume_surge 17; ms4_step_values_atr_and_rsi_and_sector 27; ms4_score_replaces_only_the_four_dead_steps 45; score_band 58; simulate_true_path 69.

## `tests/unit/test_forward_shadow_empty_day.py`

Set aside (A18): test names only.

empty_day_records_a_heartbeat 91; execution_status_stays_success_not_skipped 108; a_heartbeat_failure_cannot_turn_a_clean_empty_day_into_a_failure 121; the_recorder_was_never_actually_run 131.

## `tests/unit/test_fund_manager.py`

Names: capital/fund_manager.py, core/events.py, core/exceptions.py, core/schema.sql, core/state_store.py, core/time_authority.py

initialize_splits_buckets_correctly 112; initialize_writes_ledger_row 128; margin_intraday_5x_leverage 144; margin_delivery_1x_leverage 151; margin_not_notional 158; reserve_intraday_draws_from_intraday_bucket 171; reserve_delivery_draws_from_positional_bucket 187; reserve_insufficient_returns_failure_no_state_change 202; reserve_writes_ledger_row 218; reservation_id_is_16_hex_chars 231; release_restores_available 248; release_twice_second_returns_false 263; release_unknown_id_returns_false 277; commit_full_fill_moves_reserved_to_used 291; commit_partial_fill_excess_returns_to_available 305; commit_higher_fill_price_deducts_deficit_from_available 323; commit_higher_fill_price_invariant_holds_across_many_fills 342; release_used_profit_increases_available_and_pnl 361; release_used_loss_decreases_daily_pnl 379; release_used_short_profit 394; release_used_short_loss 410; release_used_rejects_invalid_direction 426; daily_loss_limit_breach_fires_callback 440; sync_from_broker_updates_total_recomputes_available 461; sync_from_broker_does_not_touch_reserved_or_used 474; sync_never_subtracts_used_from_broker_balance 492; get_snapshot_returns_frozen_consistent_view 518; drain_intraday_can_still_reserve_delivery 541; cross_bucket_borrowing_forbidden 559; constructor_bucket_pct_not_summing_to_1_raises 579; constructor_missing_leverage_entry_raises 592; invariant_violation_raises_capital_invariant_violation 609; reset_daily_pnl_zeroes_pnl_leaves_reserved_used 644; fix035_update_unrealized_mtm_stores_value 675; fix035_get_total_unrealized_mtm_sums_all_trades 700; b1_mtm_freshness_status 720; b1_prune_set_based 745; b1_mtm_does_not_touch_capital_invariant 761; fix035_remove_unrealized_mtm_cleans_up 782; fix035_thread_safe_unrealized_mtm_operations 809; ledger_write_failure_rolls_back_mutation 841; thread_safety_100_concurrent_reserve_release 874; bl5_write_ahead_ledger_row_precedes_state_mutation 921; bl5_session_id_in_every_ledger_row 962; bl5_entry_type_check_constraint_rejects_bogus_value 987; bl5_margin_delta_positive_on_reserve 1012; bl5_margin_delta_negative_on_release_used 1029; bl5_pnl_delta_positive_on_long_profit 1051; bl5_pnl_delta_positive_on_short_profit 1075; bl5_direction_null_on_non_release_used_entries 1098; bl5_dead_capital_ledger_table_is_removed 1119; rehydrate_with_no_open_trades_is_noop 1216; rehydrate_replays_reserve_only 1233; rehydrate_replays_reserve_commit 1267; rehydrate_replays_full_cycle_short 1295; rehydrate_direction_lookup_from_trade_row 1336; rehydrate_missing_ledger_rows_is_anomaly 1363; rehydrate_raises_on_invariant_violation 1383; rehydrate_does_not_write_ledger_entries 1414; rehydrate_preserves_post_snapshot_equality 1442; rehydrate_multiple_reservations 1519; rehydrate_replays_todays_realized_pnl 1553; rehydrate_ignores_prior_days_pnl 1581; rehydrate_uses_entry_actual_price_over_target 1606; rehydrate_uses_qty_filled_over_planned 1637; bl9_invariant_violation_on_reserve_fires_hard_kill 1691; bl9_invariant_violation_on_release_fires_hard_kill 1716; bl9_invariant_violation_on_commit_fires_hard_kill 1740; bl9_invariant_violation_on_release_used_fires_hard_kill 1772; bl9_hard_kill_exception_does_not_swallow_invariant_violation 1804; bl9_invariant_violation_still_fires_on_critical_callback 1829; bl9_invariant_violation_with_kill_switch_none_degrades_gracefully 1854; c1_hard_kill_runs_with_lock_released 1900; c1_handle_invariant_violation_called_only_after_lock_release 1960; bl3_get_live_reservations_returns_locked_snapshot_copy 1999; bl4_commit_to_used_normal_path_no_hard_kill 2066; bl4_commit_to_used_ledger_write_failure_triggers_hard_kill 2084; bl4_commit_to_used_apply_failure_triggers_hard_kill 2116; bl4_commit_to_used_invariant_failure_still_triggers_bl4_hard_kill 2143; bl4_commit_to_used_hard_kill_called_before_reraise 2176; bl4_commit_to_used_with_kill_switch_none_logs_no_crash 2206; bl4_commit_to_used_kill_switch_failure_still_reraises_original 2238; bl4_commit_to_used_bl4_handler_does_not_fire_on_critical_callback 2272; fix051_500_mutations_exact_sum_no_drift 2319; fix051_correct_after_restart 2359.

## `tests/unit/test_gate8_sector_toctou.py`

Names: capital/fund_manager.py, capital/position_sizer.py, capital/risk_engine.py, core/events.py, core/state_store.py, core/time_authority.py

reserved_not_placed_folds_into_effective_via_real_reservation 85; full_approve_rejects_when_reservation_pushes_over_cap 107; no_reservation_effective_equals_db_truth 131.

## `tests/unit/test_gemini_data_integrity_check.py`

Set aside (D-77): test names only.

TestGetTradedSymbols.returns_symbols 140; returns_empty_no_trades 145; wrong_date_returns_empty 149; TestGetSystemCandles.returns_candles 160; returns_empty_no_data 170; TestGetInstrumentToken.found 180; not_found 184; table_missing_returns_none_and_warns 187; table_missing_no_log_does_not_raise 195; TestCompareCandles.clean_match 205; ohlc_mismatch 214; volume_mismatch 222; missing_in_system 229; missing_in_zerodha 235; within_threshold_no_mismatch 241; TestGeminiCLI.success 254; failure 260; TestRunCheck.no_traded_symbols_returns_3 271; dry_run 275; clean_check 288; divergence_returns_2 308; zerodha_fetch_failed 325; no_instrument_token 337; TestMain.success 355; error_returns_1 361; TestArgParsing.defaults 371; custom_date 377; custom_sample_size 381.

## `tests/unit/test_gemini_log_review_hardening.py`

Set aside (D-77): test names only.

extract_skips_pre_restart_lines 24; extract_no_marker_reviews_whole_file 37; process_start_ts_latest_marker_wins 47; extract_includes_unparseable_ts_lines 56; full_failure_writes_sentinel_and_stub 77; degraded_but_completed_no_sentinel 94.

## `tests/unit/test_gemini_premarket_brief.py`

Set aside (D-77): test names only.

TestYesterday.monday_returns_friday 70; tuesday_returns_monday 73; wednesday_returns_tuesday 76; thursday_returns_wednesday 79; friday_returns_thursday 82; TestLoadEodReview.file_exists 91; file_missing 101; file_truncated_at_3000 108; TestDBQueries.open_positions_found 165; open_positions_empty 171; yesterday_summary 175; yesterday_summary_no_trades 183; kill_switch_inactive 188; TestGeminiCLI.success 199; failure_returns_none 205; binary_not_found 211; timeout 216; TestRunBriefing.happy_path 231; fallback_when_gemini_unavailable 247; dry_run 258; TestMain.success 270; error_returns_1 276; TestArgParsing.default_args 286; custom_date 291; dry_run 295.

## `tests/unit/test_gemini_trade_coach.py`

Set aside (D-77): test names only.

TestGetClosedTrades.found 89; empty 96; TestGetRejectedSignals.found 102; empty 108; TestBuildData.with_trades 114; with_rejected 121; empty 128; TestExtractLessons.extracts_lessons 134; no_lessons_section 140; TestGeminiCLI.success 148; failure 158; TestRunCoaching.no_trades 164; dry_run 168; happy_path 175; gemini_unavailable 184; TestMain.success 196; error 202; TestArgParsing.defaults 208.

## `tests/unit/test_gemini_weekly_patterns.py`

Set aside (D-77): test names only.

TestTradingDays.5_trading_days 33; skips_weekends 39; single_day 44; TestLoadFile.existing_file 51; missing_file 56; truncation 59; TestGatherData.empty_dirs 68; with_watchman_data 75; TestGeminiCLI.success 89; failure 95; TestRunAnalysis.happy_path 103; no_data_still_produces_headers 116; dry_run 126; TestMain.success 141; error 147; TestArgParsing.defaults 153; custom 159.

## `tests/unit/test_generate_crontab.py`

Names: scripts/generate_crontab.py

round_trip_byte_exact 80; env_wrapper_classification 88; compose_deterministic 96; marker_and_log_extracted 104; drift_guard_reordered_wrapper_not_accepted 117.

## `tests/unit/test_generate_screened_csv_readonly.py`

Set aside (D-77): test names only.

connect_readonly_rejects_writes 67; screened_reads_work_via_readonly 80; full_read_to_csv_is_populated 97.

## `tests/unit/test_gui_secret_key.py`

Set aside (D-77): test names only.

configured_secret_key_wins 37; unconfigured_key_is_stable_across_restarts 45; persisted_key_is_owner_only 58; an_existing_key_file_is_reused_not_regenerated 69; an_empty_key_file_is_regenerated 77; unwritable_path_falls_back_to_ephemeral_and_does_not_raise 90.

## `tests/unit/test_h11_invalidate_token_path.py`

Names: core/time_authority.py, main.py, scripts/zerodha_login.py

h11_invalidate_acts_on_real_token 85; h11_shutdown_breaks_restart_loop 113; h11_valid_token_survives_when_flag_not_set 142.

## `tests/unit/test_h12_paper_positions_signed.py`

Names: broker/cost_calculator.py, broker/order_state_machine.py, broker/position_helpers.py, broker/product_resolver.py, broker/rate_limiter.py, broker/zerodha_adapter.py

h12_paper_long_qty_positive 135; h12_paper_short_qty_negative 147; h12_paper_flat_no_row 161; h12_paper_partial_exit_residual_signed 172; h12_determine_close_direction_matches_live 185.

## `tests/unit/test_h13_token_monitor_relatch.py`

Names: broker/auth_recovery.py, broker/token_monitor.py

h13_is_token_expiry_classification 77; h13_real_expiry_alerts_once 96; h13_relatch_after_recovery 117; h13_transient_does_not_disarm 139.

## `tests/unit/test_h1_cancel_resting_exits.py`

Names: orders/order_placer.py

real_schema_has_order_id_not_broker_order_id 71; cancel_trade_resting_exits_cancels_live_sl_tgt 90.

## `tests/unit/test_h2_exiting_close_release.py`

Names: broker/cost_calculator.py, core/events.py, orders/order_manager.py, orders/order_placer.py

exiting_fill_runs_full_close_and_release 116; terminal_closed_fill_early_returns_no_double_release 152.

## `tests/unit/test_h3_exit_retry_guard.py`

Names: core/schema.sql, core/state_store.py, core/time_authority.py, orders/order_placer.py

closed_trade_bails_no_exits_placed 141; open_with_existing_sl_skips_sl 155; open_without_sl_places_sl 169; stale_entry_expires_without_placing 183.

## `tests/unit/test_h4_killswitch_retry_rederive.py`

Names: broker/zerodha_adapter.py, capital/kill_switch.py, core/events.py, core/exceptions.py, core/state_store.py

retry_refires_residual_qty_long 114; retry_rederives_direction_short 126; retry_no_fire_when_flat 136.

## `tests/unit/test_h5_killswitch_sweep_product.py`

Names: broker/zerodha_adapter.py, capital/kill_switch.py, core/events.py, core/state_store.py

sweep_cnc_orphan_is_spared_q4 73; sweep_nrml_orphan_uses_delivery_intent 94; sweep_mis_orphan_uses_intraday_intent 101; sweep_absent_product_falls_back_to_intraday 108.

## `tests/unit/test_h7_strategy_cap_toctou.py`

Names: capital/fund_manager.py, core/events.py, core/state_store.py, core/time_authority.py, signals/signal_processor.py

toctou_burst_old_pattern_blows_cap_new_pattern_enforces 103; dedup_single_cap_check_and_all_paths_route_through_it 179; under_cap_allows 194; at_cap_rejects 202; live_reservation_counts_toward_cap 213; other_strategy_not_counted 226; count_live_reservations_for_strategy_is_scoped 237.

## `tests/unit/test_h8_shadow_tracker_strategy_column.py`

Names: core/events.py, core/state_store.py, tests/unit/test_shadow_tracker.py

h8_risk_reward_tgt_recalc_uses_real_strategy_column 88; h8_fixed_pct_strategy_keeps_theoretical_tgt 103.

## `tests/unit/test_h9_candle_offbyone_landmine.py`

Names: data/candle_store.py

h9_last_closed_window_off_by_one 58; h9_ticks_build_real_candles_not_synthetic 77; h9_no_discard_all_ticks_accepted_including_out_of_order 96; h9_synthetic_only_guard_warns 111; h9_guard_resets_on_real_tick 129; h9_consumer_get_candles_returns_real_ohlc 144.

## `tests/unit/test_hard_gate.py`

Names: config/scoring_weights.yaml, core/config_loader.py, core/time_authority.py, screening/hard_gate.py, screening/quality_scorer.py, screening/secondary_screener.py, screening/step_executor.py

gate_at_circuit_rejects 45; gate_circuit_proximity_rejects 51; gate_stale_rejects_beyond_60s 57; gate_fresh_and_feasible_passes 65; gate_missing_triggered_at_admits 71; gate_liquidity_is_noop 77; gate_proximity_matches_relocated_function 84; rescaled_total_drops_gate_steps 98; rescaled_total_proportional_on_kept 104; rescaled_total_missing_excluded_from_denominator 110; tier_for 116; rescale_min_score 122; off_mode_byte_identical_to_no_v3 180; enforce_pass_uses_8step_and_v3_tier 192; enforce_gate_rejects_at_circuit_before_scoring 198; enforce_gate_rejects_stale 204; enforce_score_reject_below_v3_min_pass 209; shadow_mode_live_follows_old 217.

## `tests/unit/test_healthcheck_server.py`

Names: scripts/healthcheck_server.py, scripts/zerodha_login.py

TestCheckKillSwitch.inactive_ok 22; soft_kill_not_ok 26; no_row_defaults_inactive 30; query_error_not_ok 33; TestCheckToken.valid 44; missing_token 52; invalid_token 57; TestHealthRoute.healthy_200 72; degraded_on_kill_switch_503 81; degraded_on_token_503 88; TestHealthTgtRetry.no_provider_omits_check 113; running_healthy_200 122; crash_loop_degraded_503 131; provider_raises_is_not_ok_503 142; TestC3BindAndScrub.default_bind_is_loopback 156; token_check_omits_account_id_and_raw_error 163; kill_switch_error_is_generic 172; health_db_error_is_generic_in_payload 179; TestHealthDaemonLiveness.all_alive_healthy_200 213; dead_reconciler_degraded_503 221; live_feed_disconnect_is_non_gating_200 230; no_provider_backward_compatible 240; provider_raises_reports_failure_503 248.

## `tests/unit/test_holiday_calendar_reminder.py`

Names: alerts/critical.py, alerts/telegram_notifier.py, config/nse_holidays_2026.yaml, config/security.yaml, scripts/security_monitor.py

the_current_year_is_always_due_and_next_year_only_in_the_window 76; the_window_opens_on_15_dec_in_every_december_not_just_2026 89; the_phase_vocabulary_is_CLOSED_and_carries_no_date 99; the_lead_days_config_moves_the_window_and_is_not_a_hidden_constant 127; a_misconfigured_final_days_degrades_to_one_escalation_not_to_silence 135; the_committed_security_yaml_actually_reaches_the_behaviour 143; it_is_silent_today_against_the_real_config_directory 172; it_fires_on_15_dec_naming_the_file_that_does_not_exist 181; it_is_still_silent_on_14_dec 193; it_goes_silent_the_moment_the_file_lands 199; a_missing_CURRENT_year_file_fires_immediately_with_no_window 209; both_horizons_can_be_missing_at_once 223; the_final_escalation_says_it_is_the_last_one 231; the_master_switch_turns_it_off 243; the_body_refuses_to_let_anyone_invent_the_dates 248; the_check_is_actually_WIRED_into_run_pass 261; run_pass_does_not_raise_it_when_the_file_is_there 276; the_whole_december_window_is_TWO_criticals_not_seventeen 318; the_gaps_within_a_phase_widen_and_the_escalation_restarts_the_ladder 351; the_stream_stops_dead_when_the_file_is_committed 365; it_also_goes_silent_if_the_file_lands_DURING_the_final_phase 374; the_alert_becomes_a_real_sentinel_the_watcher_can_read 387.

## `tests/unit/test_holiday_guard.py`

Names: utils/holiday_guard.py

trading_weekday_returns_true 48; saturday_returns_false 54; sunday_returns_false 60; configured_nse_holiday_returns_false 66; missing_yaml_raises_file_not_found 72; next_trading_day_skips_weekend 82; next_trading_day_skips_holiday 89; get_holiday_name_returns_name 101; get_holiday_name_returns_none_for_non_holiday 108; get_holiday_name_returns_none_for_missing_yaml 115.

## `tests/unit/test_ids.py`

Names: core/ids.py

new_signal_id_format 54; new_trade_id_format 60; new_order_id_format 66; 1000_generated_ids_are_unique 72; is_valid_signal_id_accepts_valid 86; is_valid_signal_id_rejects_wrong_prefix 92; is_valid_signal_id_rejects_short_hex 98; is_valid_signal_id_rejects_long_hex 104; is_valid_signal_id_rejects_uppercase_hex 110; is_valid_signal_id_rejects_non_hex_chars 116; is_valid_signal_id_rejects_empty_string 122; is_valid_signal_id_returns_false_for_none 127; is_valid_signal_id_returns_false_for_non_string 132; is_valid_trade_id_accepts_valid 142; is_valid_trade_id_rejects_wrong_prefix 148; is_valid_trade_id_rejects_short_hex 154; is_valid_trade_id_rejects_long_hex 159; is_valid_trade_id_rejects_uppercase_hex 164; is_valid_trade_id_rejects_non_hex_chars 169; is_valid_trade_id_rejects_empty_string 174; is_valid_trade_id_returns_false_for_none 179; is_valid_order_id_accepts_valid 188; is_valid_order_id_rejects_wrong_prefix 194; is_valid_order_id_rejects_short_hex 200; is_valid_order_id_rejects_long_hex 205; is_valid_order_id_rejects_uppercase_hex 210; is_valid_order_id_rejects_non_hex_chars 215; is_valid_order_id_rejects_empty_string 220; is_valid_order_id_returns_false_for_none 225; signal_id_round_trip 234; trade_id_round_trip 241; order_id_round_trip 248; cross_validator_rejects_wrong_type_id 255; truncate_tag_for_broker_1000_ids_max_16_chars 273; truncate_tag_for_broker_alphanumeric 282; truncate_tag_for_broker_preserves_full_trade_id 291; truncate_tag_for_broker_handles_collisions 304; truncate_tag_for_broker_empty_string 318; truncate_tag_for_broker_short_string 324.

## `tests/unit/test_instance_lock.py`

Names: utils/instance_lock.py

TestSingleInstanceAcrossProcesses.p1_second_concurrent_instance_is_refused 139; p2_restart_after_crash_is_not_blocked 150; holder_child_exits_when_its_parent_goes_away 167; p2_restart_after_clean_exit_works 191; p2_live_but_unrelated_pid_in_file_does_not_block 198; lock_is_not_advisory_only_between_the_two_layers 207; TestLockSocket.lock_socket_does_not_set_so_reuseaddr 227; port_conflict_releases_the_file_lock 241; TestAcquireInstanceLock.acquires_when_no_lock_exists 275; succeeds_when_stale_lock_dead_pid 282; succeeds_when_lock_has_garbage 289; release_leaves_the_file_in_place 295; release_does_not_disturb_a_file_it_does_not_hold 307; release_silent_when_no_lock 313; release_is_idempotent 316; TestCheckPortAvailable.available_port_returns_true 325; occupied_port_returns_false 330; checks_correct_host 343; TestIntegrationMainGuards.lock_then_port_check_sequence 364; lock_prevents_second_acquire 371.

## `tests/unit/test_instrument_cache.py`

Names: core/exceptions.py, core/instrument_cache.py

load_valid_csv 50; load_missing_file_raises 58; load_missing_column_raises 66; load_bad_int_raises 76; load_lot_size_zero_raises 87; load_tick_size_zero_raises 98; load_empty_symbol_raises 109; row_types_correct 124; is_fno_parsed_bool 139; has_known_symbol 152; has_unknown_symbol 161; get_by_symbol_known 173; get_by_symbol_unknown_raises 183; get_by_token_known 197; get_by_token_unknown_raises 206; all_rows_load_order 220; all_rows_returns_copy 229; sector_known_symbol 243; sector_unknown_returns_unknown 252; sector_blank_returns_unknown 261; lot_size_known 277; lot_size_fno 285; lot_size_unknown_raises 297; tick_size_known 311; tick_size_unknown_raises 319; token_map_correct 333; count_matches_csv 348; concurrent_reads_safe 360.

## `tests/unit/test_instrument_cache_integration.py`

Names: capital/fund_manager.py, capital/position_sizer.py, core/instrument_cache.py, core/time_authority.py

ic7_equity_lot_size_resolved_from_cache 117; ic7_fno_lot_size_resolved_from_cache 141; ic7_explicit_lot_size_overrides_cache 162; ic7_unknown_symbol_falls_back_to_default_lot_size 185; ic7_no_cache_uses_caller_lot_size 201; ic8_round_to_tick_exact_multiple 244; ic8_round_to_tick_rounds_down 256; ic8_round_to_tick_rounds_down_upper 269; ic8_round_to_tick_next_boundary 282; ic8_no_cache_passthrough 295; ic8_unknown_symbol_passthrough 303; ic8_set_instrument_cache_wires_correctly 315; ic8_sl_price_rounded 332; ic8_large_price_precision 344.

## `tests/unit/test_integration_screened_csv_15jul.py`

Set aside (D-77): test names only.

merged_readonly_read_and_f2_functional_status_coexist 57.

## `tests/unit/test_interactive_startup.py`

Names: core/account_registry.py, core/time_authority.py, main.py

holiday_exit_returns_0 70; weekend_exit_returns_0 80; holiday_guard_missing_yaml_proceeds 108; service_window_guard_refuses_to_start_after_the_cutoff 122; holiday_and_weekend_guards_run_before_the_window_guard 140; account_selection_valid_input 163; account_selection_default_picks_first 170; account_selection_quit_exits_8 177; account_selection_invalid_then_valid 185; mode_selection_paper_default 199; mode_selection_live 206; confirm_paper_y_proceeds 217; confirm_live_y_proceeds 223; confirm_n_exits_7 229; confirm_live_n_exits_7 237; confirm_empty_exits_7 245; token_mismatch_warning_printed 257; paper_capital_from_account_row 292; non_interactive_uses_primary_no_input 303.

## `tests/unit/test_invariant.py`

Names: capital/invariant.py, core/exceptions.py

valid_balances_no_pnl 64; valid_balances_with_realized_loss 76; valid_balances_realized_profit_ignored 89; valid_zero_balances 106; off_by_paise_passes 122; off_by_rupee_raises 135; negative_available_raises 153; negative_reserved_raises 169; negative_used_raises 185; negative_cash_floor_raises 201; negative_realized_pnl_allowed 217; negative_guard_within_tolerance_allowed 230; custom_tolerance_passes 259; custom_tolerance_raises 272; context_dict_has_all_12_fields 290; context_lhs_rhs_delta_correct 314; context_caller_fields_preserved 330; compute_lhs_sums_correctly 353; compute_rhs_profit_case 361; compute_rhs_loss_case 368; compute_rhs_zero_pnl 375; compute_tradable_balance_matches_compute_rhs 382; severity_is_critical 397; isa_state_error 405; isa_trading_system_error 413; pure_same_inputs_same_result 425; thread_safe_50_concurrent_calls 457; importable_from_capital_invariant 507; inv7_sub_paise_drift_does_not_raise 518; inv7_half_paise_drift_passes 539; inv7_rupee_breach_still_raises 557; inv7_negative_guard_ignores_sub_paise_negative 583; fix005_minus_0_014_raises_with_tolerance_0_01 604; fix005_minus_0_009_passes_with_tolerance_0_01 634.

## `tests/unit/test_kill_alerts_delivery_carveout.py`

Names: capital/kill_switch.py, core/events.py, core/state_store.py, main.py

force_close_alert_does_not_claim_all_positions_are_closed 126; soft_kill_alert_scopes_managed_positions_to_intraday 132 x2; the_two_1515_alerts_do_not_disagree_about_delivery 140; soft_kill_body_still_carries_the_reason 156; soft_kill_alert_still_says_entries_are_blocked 165; force_close_alert_still_says_pending_entries_were_cancelled 172; missing_exits_body_does_not_claim_the_position_is_managed 182; missing_exits_body_tells_the_operator_manual_action_may_be_needed 205; missing_exits_body_keeps_the_delivery_carveout 222; missing_exits_body_still_carries_reason_and_blocked 231; the_shared_body_is_unchanged_for_every_other_reason 238.

## `tests/unit/test_kill_persist_timing.py`

Names: capital/kill_switch.py, core/events.py

slow_persist_emits_a_warning 130; fast_persist_is_silent 147; kill_survives_a_logging_failure 167; slow_failing_persist_is_timed_and_still_aborts 189; parity_timing_is_identical_in_both_modes 215 x2.

## `tests/unit/test_kill_switch.py`

Names: alerts/telegram_notifier.py, broker/auth_recovery.py, capital/kill_switch.py, core/events.py, core/exceptions.py, core/state_store.py

initial_state_inactive_no_row 159; startup_recovery_soft_kill 169; startup_recovery_hard_kill 189; is_active_entry 203; is_active_exit 219; is_active_any 235; soft_kill_persists_publishes_logs_critical 247; soft_kill_idempotent_noop 280; soft_kill_ignored_when_hard_kill 301; hard_kill_invokes_cancel_fn 322; hard_kill_no_callback_empty_report 343; hard_kill_reruns_cancel_when_already_hard_kill 357; resume_from_soft_kill 378; resume_from_hard_kill 407; resume_from_inactive_raises 420; resume_empty_triggered_by_raises 436; record_api_failure_auto_trips 453; mc4_autotrip_does_not_hold_the_lock_across_publish_and_send 475; fix185_broker_auth_error_not_counted 542; fix191_order_rejected_not_counted 574; fix191b_soft_kill_halt_alert_critical_emails 620; record_success_resets_counter 682; enable_auto_trip_false_no_auto_trip 702; get_kill_info_has_all_fields 716; status_dict_has_all_fields 729; no_deadlock_record_api_failure_reentrant 744; concurrent_soft_kill_idempotent 765; persistence_atomicity_state_store_failure 795; hard_kill_event_payload_ks8 823; clear_stale_state_clears_previous_day 847; auto_clear_scheduled_force_close 891; auto_clear_scheduled_eod_squareoff 911; auto_clear_does_not_clear_emergency 929; auto_clear_blocked_by_open_positions 949; auto_clear_no_op_when_inactive 988; auto_clear_does_not_clear_hard_kill 1001; clear_stale_state_keeps_same_day 1018; clear_stale_state_noop_when_inactive 1033; clear_stale_state_hard_kill_also_cleared 1047; clear_stale_state_multi_day_gap 1062; clear_stale_state_weekend_gap 1080; clear_stale_state_audits_prior_day_hard_kill 1110; clear_stale_state_audits_prior_day_emergency_softkill 1131; clear_stale_state_same_day_not_cleared_no_audit 1148; auto_clear_scheduled_audits_as_scheduled 1163; ip403_actionable_alert_once_then_throttled 1197; ip403_alert_not_fired_for_token_expiry 1215; ip403_never_trips_kill_switch 1226.

## `tests/unit/test_kill_switch_product_filter.py`

Names: capital/kill_switch.py, core/constants.py, orders/eod_squareoff.py

site1_mis_flattens_quietly 65; site1_co_is_never_given_a_reverse_order 91; site1_cnc_spared_and_attempt_count_honest 113; site1_null_product_flattens_with_critical 128; site1_nrml_flattens_loud_under_its_own_intent 141; site2_cnc_excluded_unknown_included_loud 155; site2_spared_cnc_does_not_suppress_same_symbol_mis_row 168; site1_spared_cnc_does_not_suppress_broker_mis_sweep 179; vocabulary_single_source_and_membership 196.

## `tests/unit/test_ledger2d_co_bracket.py`

Names: broker/position_helpers.py, capital/kill_switch.py, core/events.py, core/state_store.py

TestCancelCoBracketSeam.uses_co_variety 63; success_returns_ok 71; rejection_carries_the_broker_reason 75; rejection_without_reason_falls_back 79; does_not_swallow_adapter_exceptions 83; TestSiteALocalPass.co_is_cancelled_as_a_bracket_and_never_reversed 205; resting_tgt_is_cancelled_before_the_bracket 221; variety_divergence_refuses_and_does_not_reverse 242; missing_broker_id_refuses 266; co_does_not_join_handled_symbols 285; branch_sits_above_determine_close_direction 303; TestSiteBBrokerSweep.orphan_co_is_refused_not_reversed 329; TestSiteCRetryLoop.retry_is_a_cancel_never_a_reverse 363; TestRefusalAccounting.refused_co_is_not_counted_as_succeeded 387.

## `tests/unit/test_live_feed.py`

Names: core/time_authority.py, data/live_feed.py

import_and_instantiate 155; constructor_stores_api_key_and_token 162; subscribe_adds_to_subscribed_set 170; unsubscribe_removes_from_subscribed_set 180; subscribe_idempotent 191; register_callback 201; unregister_callback 211; register_callback_idempotent 222; is_connected_false_before_connect 234; is_connected_true_after_connect 241; is_connected_false_after_disconnect 250; tick_invokes_callback 257; tick_batch_invokes_callback_with_all_ticks 278; queue_full_triggers_soft_kill 300; reconnect_notifies_candle_store 347; reconnect_notifies_candle_store_only_once_per_gap 362; reconnect_resubscribes_all_tokens 378; reconnect_gap_over_10min_fires_critical_failure 401; reconnect_gap_under_10min_no_critical_failure 416; noreconnect_fires_critical_failure 429; noreconnect_logs_critical 444; on_close_sets_connected_false 456; set_on_reconnect_callback 465; subscribe_calls_ticker_when_connected 474; subscribe_does_not_call_ticker_when_disconnected 487; thread_safety_concurrent_subscribe_unsubscribe 498; on_connect_first_call_with_empty_set_is_noop 542; on_connect_re_subscribe_failure_logs_critical_no_raise 555; multiple_reconnects_still_re_subscribe_correctly 591; subscribe_during_disconnected_state_adds_to_set_for_later 623; on_connect_logs_re_subscribe_token_count 652; b6_tick_age_returns_none_before_first_tick 717; b6_tick_age_updates_on_tick 724; b6_watchdog_skips_in_paper_mode 733; b6_watchdog_fires_critical_when_ticks_stale 746; b6_watchdog_skips_outside_market_hours 779; b6_watchdog_alert_clears_on_tick_resume 814; fix059_subscribe_chunks_large_token_list 835; fix059_subscribe_respects_batch_size_parameter 861; fix059_subscribe_single_batch_when_under_limit 883.

## `tests/unit/test_liveness_probe.py`

Names: core/config_loader.py, deploy/systemd/alert-watcher.service, deploy/systemd/trading-system.service, main.py, scripts/liveness_probe.py, scripts/monitoring_canary.py, utils/holiday_guard.py

fires_on_the_17jul_outage 68; old_canary_would_not_have_caught_it 86; silent_on_nse_holiday 103; silent_when_operator_parked_it 111 x2; silent_outside_the_window 124 x4; silent_when_alive 131; dedup_one_alarm_across_many_probes 139; a_second_distinct_death_alarms_again 152; missing_timestamp_degrades_to_one_alarm_per_day 167; default_runner_shells_out_to_systemctl 179; unreadable_systemctl_still_alarms 208; unreadable_kill_switch_does_not_buy_silence 221; window_end_not_after_a_legitimate_exit 231; window_start_is_after_the_boot_chain 266; within_liveness_window_boundaries 276; calendar_fails_open_to_weekday 283; classifier_precedence_holiday_beats_everything 295.

## `tests/unit/test_load_test_signals.py`

Names: none

TestPayload.make_payload_has_required_fields 35; make_payload_different_symbols 42; TestScenarioConfig.burst_config 49; sustained_config 54; overflow_config 59; unknown_scenario_raises 64; TestAssertions.burst_pass 70; burst_fail_low_success 74; burst_fail_high_latency 80; sustained_pass 85; sustained_fail 89; overflow_pass 94; overflow_fail_no_503 98; TestReport.write_report 106; write_report_with_failures 128; TestMain.dry_run 150; error_returns_1 156; TestArgParsing.burst 162; sustained_with_target 166; dry_run 170.

## `tests/unit/test_logger.py`

Names: core/__init__.py, core/exceptions.py, core/logger.py, core/time_authority.py

get_logger_returns_same_instance_on_repeated_calls 128; get_logger_different_names_return_different_instances 135; setup_logging_creates_logs_dir_if_absent 146; 4_log_files_created_with_today_ist_date 158; system_file_is_json_lines 176; reconciler_file_is_json_lines 191; trades_file_is_json_lines 205; debug_file_is_plain_text_not_json 219; bind_trade_returns_trade_context 241; bind_trade_attaches_ids_to_records 248; bind_trade_skips_none_ids 270; record_with_trade_id_lands_in_trades_log 295; record_with_trade_id_also_lands_in_system_log 310; record_without_trade_ids_not_in_trades_log 327; reconciler_logger_lands_in_reconciler_log 341; order_monitor_logger_lands_in_reconciler_log 356; non_reconciler_logger_not_in_reconciler_log 371; debug_record_lands_in_debug_log 385; warning_mirrored_to_stdout 406; info_not_mirrored_to_stdout 425; debug_not_mirrored_to_stdout 444; log_exception_warn_severity_logs_at_warning 467; log_exception_error_severity_uses_error_level 486; log_exception_non_trading_system_error_uses_error_level 505; log_exception_context_fields_in_json 523; log_exception_non_tse_has_empty_context_in_json 549; json_line_has_required_fixed_fields 576; json_line_field_order_matches_l9_schema 594; json_priority_extra_keys_omitted_when_absent 636; json_ts_is_ist_iso8601_with_offset 651; duplicate_setup_logging_does_not_double_attach_handlers 673; active_handlers_list_matches_root_handlers 700; fix058_safe_json_encoder_handles_datetime 712; fix058_safe_json_encoder_handles_exception 725; fix058_safe_json_encoder_handles_unserializable 737; fix058_safe_json_encoder_complex_nested 752; l11_http_client_debug_does_not_leak_url_credentials 815; l11_cap_does_not_suppress_application_debug 850; l11_cap_is_idempotent_and_survives_relogging 871.

## `tests/unit/test_ma2_alert_send_deadline.py`

Names: alerts/telegram_notifier.py, config/system_config.yaml, core/config_loader.py

TestRateLimiterTimeout.acquire_accepts_a_timeout_and_reports_failure 114; acquire_without_timeout_still_blocks_until_a_slot_frees 125; acquire_does_not_overshoot_the_deadline_by_a_poll_interval 135; TestSendDeadline.hung_endpoint_returns_within_the_deadline 159; the_last_http_timeout_is_clamped_to_the_remaining_budget 179; deadline_is_shared_across_channels_not_per_channel 190; rate_limit_storm_does_not_hold_the_caller 203; deadline_none_preserves_the_unbounded_ladder 224; a_healthy_endpoint_is_untouched_by_the_deadline 235; parity_paper_mode_send_is_bounded_the_same_way 256; critical_still_writes_its_sentinel_before_the_deadline_bites 270; TestDeadlineConfigWiring.telegram_config_exposes_send_deadline_seconds 285; system_config_yaml_sets_the_key 294; TestDeadlineIsEightSeconds.shipped_default_is_eight_seconds_everywhere 326; still_configurable_not_hardcoded 352; hung_endpoint_returns_at_eight_seconds_not_twenty_six 360; eight_second_deadline_still_writes_the_critical_sentinel_first 384; healthy_send_is_unaffected_by_the_tighter_budget 401.

## `tests/unit/test_main.py`

Names: alerts/critical.py, config/system_config.yaml, core/config_loader.py, core/effect_telemetry.py, main.py, signals/signal_processor.py, utils/startup_checks.py

TestParseArgs.defaults 384; mode_paper 393; mode_live 396; mode_invalid_raises_system_exit 399; resume_flag 404; config_path 407; status_flag 410; dry_run_flag 413; version_flag 416; TestHelpers.load_holidays_returns_date_set 426; load_holidays_empty 437; version_constant_is_string 442; print_status_returns_zero 445; print_status_does_not_start_threads 451; send_holiday_notification_missing_env_does_not_raise 459; send_holiday_notification_sends_telegram 463; alert_invalid_strategy_configs_one_telegram_one_email 484; alert_invalid_strategy_configs_failsafe_both_channels_raise 506; alert_invalid_strategy_configs_failsafe_send_raises 517; alert_invalid_strategy_configs_none_notifier_still_emails 528; alert_invalid_strategy_configs_empty_is_silent 538; TestCallbacks.critical_failure_triggers_soft_kill 552; critical_failure_sends_alert 559; critical_failure_no_notifier_safe 567; orphan_cb_triggers_soft_kill_and_alert 573; gate_release_price_hit_calls_continue_from_gate 582; gate_release_timeout_no_action 590; gate_release_quote_unavailable_no_action 596; log_kill_switch_event_no_exception 602; TestMainPhaseSequencing.version_flag_exits_0 621; invalid_mode_returns_5 629; logger_setup_before_config_load 634; halt_without_resume_returns_4 650; halt_with_resume_calls_resume 659; startup_checks_failure_returns_3 671; dry_run_ok_exits_0 681; dry_run_fail_exits_3 685; config_hash_change_sends_warn_alert 695; crash_scenario_writes_crash_detected_event 712; TestI4BrokerValidation.unsupported_broker_returns_9 755; capital_z_zerodha_normalized_and_accepted 763; empty_broker_returns_9 772; TestBl15WebhookSecretRequired.live_mode_adds_webhook_secret_to_required_secrets 799; paper_mode_does_not_require_webhook_secret 807; live_mode_keeps_original_secrets 815; TestSubsystemWiring.event_bus_subscriptions_registered 839; fund_manager_initialized_with_paper_capital 845; live_feed_reconnect_chain_wired 853; paper_mode_skips_kite_client_build 858; shadow_tracker_constructed_and_wired 870; startup_reconciliation_called_before_threads 875; reconciler_kill_switch_active_after_recon_exits_1 881; TestStartSequence.live_feed_connect_called 901; order_monitor_start_called 906; signal_processor_start_called 911; startup_system_event_written 916; startup_info_notification_sent 924; webhook_health_check_performed 935; TestShutdown.shutdown_event_written 947; signal_processor_stop_called 956; store_closed_on_shutdown 961; clean_shutdown_returns_0 966; TestStatusMode.status_mode_exits_0 976; status_mode_does_not_start_subsystems 980; TestContinueFromGate.price_hit_calls_placer_with_correct_prices 1060; kill_switch_active_rejects_with_status_update 1072; unknown_strategy_rejects 1080; no_placer_releases_reservation_and_updates_status 1088; sizing_failure_rejects 1096; risk_rejection_does_not_release_reservation 1106; stats_placed_incremented_on_success 1116; TestFix189ServiceWindow.within_window_midday 1172; outside_window_overnight 1177; window_boundaries 1184; TestFix189EodSelfExit.due_false_before_window_end_no_query 1212; due_true_past_window_and_flat 1220; due_false_past_window_but_not_flat 1227; due_false_on_count_error_failsafe 1234; thread_sets_shutdown_when_flat 1241; thread_stays_up_when_not_flat 1255; zz_main_log_is_not_left_as_a_mock 1275.

## `tests/unit/test_market_regime.py`

Set aside (A18): test names only.

T1_bull_high_confidence 133; T2_choppy_sideways_low_multiplier 144; T3_early_session_daytype_undetermined 154; T4_confirmed_halt_sets_extreme 168; T5_missing_status_feed_no_extreme_but_critical 177; T6_missing_index_data_unknown_neutral 189; T7_determinism 200; T8_bull_and_high_vol_both_emitted 207; axis_error_degrades_to_neutral 217; compute_never_raises_on_garbage_fetcher 230; confidence_multiplier_mapping 244; runner_run_once_and_persist 250; runner_disabled_does_not_start 263.

## `tests/unit/test_market_windows.py`

Names: core/market_windows.py

defaults_match_spec 41; is_market_open_within_hours 51; is_market_open_boundary_close_excluded 58; is_market_open_before_open 64; is_market_open_weekend 70; is_market_open_holiday 76; is_entry_allowed_window 81; is_entry_allowed_boundaries 88; is_entry_allowed_weekend_and_holiday 98; is_eod_squareoff_due_before_and_after 104; is_entry_allowed_for_strategy_narrower_window 111; is_entry_allowed_for_strategy_default_matches_global 129; t5_global_entry_end_1500_caps_entries 141; t5_strategy_1515_capped_by_global_1500 150; t5_strategy_missing_entry_end_inherits_global_1500 163; t5_existing_1500_strategy_unchanged 174; is_eod_squareoff_due_holiday_or_weekend 187; eod_squareoff_time_preserves_tz_and_date 196; seconds_to_eod_squareoff_positive_and_negative 205; seconds_to_market_open_same_day_before_open 215; fix053_seconds_to_market_open_during_market_hours_returns_zero 221; fix053_seconds_to_market_open_after_close_rolls_to_next_day 234; seconds_to_market_open_from_weekend 245; is_trading_holiday_weekend_and_configured 252; next_trading_day_simple_weekday 262; next_trading_day_skips_weekend 268; next_trading_day_skips_holiday 274; next_trading_day_lookahead_cap 280; next_trading_day_11_consecutive_holidays_succeeds 292; custom_window_overrides 310; fix094_no_special_sessions_uses_defaults 325; fix094_special_session_overrides_market_hours 334; fix094_special_session_eod_squareoff_override 353; fix094_special_session_eod_squareoff_time_returns_correct_datetime 370; fix094_special_session_not_carried_forward_to_next_day 384; fix094_seconds_to_market_open_uses_special_session 401.

## `tests/unit/test_mc1_live_seed_rehydrate.py`

Names: capital/fund_manager.py, core/events.py, core/schema.sql, core/state_store.py, core/time_authority.py, main.py

T1_core_double_count_red_green 140; T1a_loss_day_sign 166; T1b_multi_trade 188; T1c_multi_bucket_parity_to_paper 210; T2_paper_untouched 248; T3_cold_boot_noop 275; T4_sync_drift_red_green 296; T5a_divergent_midnight_floors_break_the_cancellation 353; T5b_single_shared_floor_survives_midnight 385; T5c_no_arg_carryover_still_matches_today_floor 410; boot_derives_the_day_floor_once_and_passes_it_to_both 423.

## `tests/unit/test_mc3_per_bucket_invariant.py`

Names: capital/fund_manager.py, capital/invariant.py, core/events.py, core/exceptions.py, core/schema.sql, core/state_store.py, core/time_authority.py, orders/order_manager.py

t1_per_bucket_negative_used_raises 112; t2_per_bucket_negative_reserved_raises 138; t3_both_buckets_guarded 157; t4_no_false_positive_on_legitimate_states 186; t5_tolerance_boundary 232.

## `tests/unit/test_mc5_commit_adopted_cas.py`

Names: capital/fund_manager.py, core/events.py, core/schema.sql, core/state_store.py, orders/order_manager.py

two_concurrent_nongating_callers_cannot_double_commit 101; the_claim_is_released_so_a_later_legitimate_call_is_still_guarded 175; the_claim_is_released_when_the_commit_fails 194; a_gating_caller_still_commits_normally 223; the_caller_gate_still_admits_exactly_one_winner 245.

## `tests/unit/test_mc6_zero_multiplier_skip.py`

Names: capital/fund_manager.py, capital/position_sizer.py

zero_multiplier_skips_instead_of_flooring_to_one_lot 64; negative_multiplier_skips_too 76; negative_tier_times_zero_perf_is_negative_zero_and_still_skips 93; tiny_positive_multiplier_still_gets_one_lot 110; normal_positive_multiplier_is_unchanged 123; the_2x_cap_and_scaling_are_unchanged 132; production_is_unaffected_because_the_allocator_clamps_min_weight 145.

## `tests/unit/test_mc7_release_committed_margin.py`

Names: capital/fund_manager.py, core/events.py, core/schema.sql, core/state_store.py, core/time_authority.py, orders/order_manager.py

t1_green_release_reverses_committed_margin_across_leverage_change 122; t1_red_recompute_fallback_reproduces_drift 142; t2_warm_restart_same_leverage_used_to_zero 166; t3_partial_release_proportional_committed_margin 183; t4_multi_bucket_each_reverses_committed 210; t5_mc1_carryover_preserved_after_fix 239.

## `tests/unit/test_mc8_async_hardkill.py`

Names: broker/zerodha_adapter.py, capital/kill_switch.py, core/events.py, core/state_store.py, main.py

a_hard_kill_returns_immediately_while_the_flatten_runs 169; a2_the_fill_thread_keeps_working_after_it_trips_a_hard_kill 197; b_repeat_and_crossthread_hard_kill_never_spawns_a_second_worker 238; b2_a_new_hard_kill_after_completion_may_dispatch_again 279; c_mark_trade_exiting_does_not_clobber_an_unknown_in_flight_trade 305; c1b_mark_trade_exiting_is_a_clean_noop_on_a_terminal_trade 326; c2_mark_trade_exiting_still_marks_a_live_trade 350; c3_cancel_resting_exits_does_not_clobber_a_sl_that_filled_in_the_race_window 361; c4_cancel_resting_exits_still_cancels_a_live_sl 392; d_drain_is_a_noop_when_no_flatten_is_running 408; d2_drain_returns_false_when_the_flatten_overruns_the_grace 414; d3_shutdown_drains_the_worker_and_criticals_when_it_overruns 433; d4_shutdown_without_a_kill_switch_still_works 485; e_eod_self_exit_does_not_fire_while_a_flatten_is_in_progress 516; e2_eod_self_exit_fires_normally_when_no_flatten_is_running 534; e3_eod_self_exit_is_failsafe_when_the_flatten_gate_raises 546; e4_eod_self_exit_unchanged_when_no_gate_is_supplied 563; e5_real_killswitch_gate_blocks_the_real_eod_decision 573; f_fix180_retry_bound_and_alert_dedup_are_unchanged 609; f2_the_flatten_select_and_write_condition_share_one_status_set 615; f3_legacy_cancel_fn_path_stays_synchronous_and_keeps_ks6_rerun 624; f4_adapter_path_runs_the_same_real_flatten_end_to_end 647; g_state_machine_idle_running_draining_complete 666; g2_a_crashing_worker_still_reaches_complete 698; g4_if_the_worker_cannot_start_the_flatten_runs_inline_and_still_completes 715; g5_drain_is_honest_while_the_flatten_runs_inline 745; g3_the_worker_is_not_a_daemon 782.

## `tests/unit/test_migration_guard.py`

Names: core/state_store.py

current_db_opens_for_a_non_boot_opener 51; fresh_db_builds_without_migrate_permission 60; non_boot_opener_refuses_pending_migration 70; boot_path_migrates_off_market 80; boot_path_refuses_during_market 91; blocked_migration_fires_critical_sentinel 103.

## `tests/unit/test_migrations.py`

Names: core/db_connect.py, core/migrations.py, core/state_store.py

fresh_build_is_latest_version 81; fresh_build_kill_switch_check_active 87; migration_preserves_data_and_adds_check 105; migration_idempotent 121; migration_failsafe_on_violating_legacy_data 132; o1_fk_added_to_existing_table 152; o4_date_column_added_and_indexed 199; o6_analytics_tables_relocated 249; o6_fresh_build_has_analytics_in_separate_file 316; fresh_and_migrated_table_ddl_converge 337; signals_status_accepts_real_values 377 x18; signals_status_rejects_fiction 382 x5; orders_leg_accepts_co_and_rejects_fiction 387; v31_to_v32_tolerance_columns_added 422; v33_to_v34_sizing_audit_columns_added 493.

## `tests/unit/test_mis_autosquareoff.py`

Names: broker/zerodha_adapter.py, core/config_loader.py, core/state_store.py, core/time_authority.py, orders/mis_autosquareoff.py

offsets_are_subtracted_from_the_cutoff 179; invalid_timing_fails_closed 200 x10; 28_margin_below_poll_interval_fails_closed 205; shipped_config_satisfies_the_ordering_invariant 212; product_boundary_mis_only_cnc_and_co_never_selected 227; cnc_only_book_produces_zero_exits 236; co_position_produces_zero_orders_from_this_unit 245; only_exact_mis_is_eligible 254 x6; 12_missing_product_excluded_in_both_modes 264; short_position_closes_with_a_buy 280; long_position_closes_with_a_sell 291; zero_qty_is_not_selected 299; fresh_broker_quantity_is_the_remaining_quantity 305; cancel_precedes_exit_and_only_that_symbols_orders 318; cancel_failure_blocks_the_exit_no_blind_submission 328; unverified_cancellation_blocks_the_exit 361; resting_order_lookup_failure_blocks_the_exit 389; query_failure_is_never_flat 399; verification_query_failure_is_reconciliation_unknown 411; mis_remains_after_pass_is_critical 424; 27_per_pass_flags_pass_2_still_fires_after_pass_1 435; pass_2_is_idempotent 445; 26_pass_1_failing_every_attempt_does_not_starve_pass_2 452; pass_1_retries_are_bounded 472; pass_2_started_late_is_recorded 483; holiday_fires_nothing 492; 21_grace_capped_when_pass_1_is_late 501; grace_uncapped_when_on_time 511; 29_extreme_lateness_degrades_pass_1_to_market 516; a1_grace_floor_never_negative 525; 23_pass_2_protocol_is_market_and_ignores_the_general_grace 533; pass_2_order_type_is_market_not_limit 548; deadline_breach_when_cutoff_crossed_with_mis_open 557; flat_but_past_cutoff_is_not_ordinary_success 565; insufficient_budget_proceeds_anyway_and_records_anticipation 572; no_mis_is_flat_and_silent 583; one_symbol_failing_does_not_stop_the_others 593; 25_serial_poller_never_overlaps_two_passes 611; mutation_map_documents_what_must_break_this_file 637; wiring_matches_main_py_construction 680; eod_squareoff_general_settings_are_untouched 711; 25b_the_overlap_detector_is_not_vacuous 723; 9_the_15_17_pass_1_cannot_reach_a_cnc_gtt 755; 19_paper_and_live_agree_on_an_absent_product 792; 19b_an_absent_product_is_ineligible_in_the_unit 808; critical_invokes_the_f_sink 819; a_failing_f_sink_never_hides_the_critical 827; orchestrator_works_with_no_f_sink_at_all 844.

## `tests/unit/test_mis_blocklist.py`

Names: core/config_loader.py, core/exceptions.py, core/mis_blocklist.py, core/time_authority.py, orders/order_placer.py, screening/secondary_screener.py

TestIsMisBlockRejection.detects_in_message 27; detects_in_context_reason 30; case_insensitive 34; non_mis_reasons_are_false 37; handles_weird_input 42; TestMisLearnedBlocklist.record_then_blocked 54; persist_survives_restart 62; ttl_expiry_allows_retest 71; fresh_400_refreshes_date 82; corrupt_date_fails_open 92; corrupt_file_starts_empty 98; empty_symbol_is_noop 107; TestHandlerRecords.records_on_mis_block 122; does_not_record_non_mis 130; existing_behaviour_unchanged 138; none_blocklist_is_safe 149; TestScreenerHook.active_rejects_blocked 186 x2; active_passes_not_blocked 195; non_mis_product_never_dropped 202; shadow_logs_but_does_not_reject 209; dormant_does_not_consult_blocklist 217; TestMisFilterShadowIsByteIdentical.shipped_config_is_enabled_AND_shadow_never_enforcing 238; the_reject_is_gated_on_shadow_being_FALSE 247; ttl_still_re_tests_the_next_day_under_shadow 257.

## `tests/unit/test_mis_market_protection.py`

Names: orders/mis_autosquareoff.py, tests/unit/test_mis_autosquareoff.py, tests/unit/test_zerodha_adapter.py

adapter_passes_market_protection_through_to_kite 147; adapter_none_omits_market_protection_entirely 153; wire_value_is_1_point_5_not_0_015 179; wire_value_for_pass_2_is_2_point_5 191; adapter_rejects_out_of_range_market_protection 199 x9; adapter_accepts_in_range_market_protection 216 x4; out_of_range_is_rejected_in_paper_mode_too 221; existing_callers_are_byte_identical 239 x3; pass_1_submits_1_point_5_and_pass_2_submits_2_point_5 257; bands_come_from_config_not_hardcoded 270; submitted_band_is_recorded_in_the_audit_record 279; pass_1_broker_order_id_is_retained_and_read 291; pass_2_not_placed_when_position_is_flat 302; residual_cancel_targets_the_exact_pass_1_order_id 312; pass_2_proceeds_when_residual_cancellation_confirmed 322; residual_absent_from_broker_is_resolved_without_a_cancel 335; pass_2_blocked_when_cancellation_not_confirmed_others_unaffected 347; pass_2_blocked_when_open_order_read_fails 373; blocked_symbol_does_not_cancel_its_protective_legs 388; fresh_broker_quantity_determines_pass_2_quantity 402; flat_on_post_residual_reread_places_nothing 422; position_reread_failure_is_not_flat 442; no_third_pass_exists 466; pass_1_never_pays_for_the_residual_gate 494; pass_2_without_a_pass_1_order_makes_no_extra_broker_call 511; query_failure_and_id_absent_are_distinct_outcomes 535; pass_1_observed_complete_cannot_oversell_the_filled_amount 592.

## `tests/unit/test_mis_squareoff_notifier.py`

Names: alerts/mis_squareoff_notifier.py, core/config_loader.py, core/mis_squareoff_timing.py, orders/mis_autosquareoff.py

A_fires_with_the_orchestrator_module_absent_from_sys_modules 170; A2_boot_self_test_also_fires_with_no_orchestrator 196; A3_contract_module_alone_does_not_pull_the_orchestrator 204; B_f_and_orchestrator_never_share_a_timing_instance 222; B2_f_builds_its_own_timing_from_config 265; B3_contract_module_owns_no_singleton 275; E_each_critical_branch_delivers_on_both_channels 290 x4; E2_correlation_id_ties_the_whole_chain_together 302; partial_is_not_success_and_neither_channel_erases_the_other 317; both_failed_is_recorded_and_never_reads_as_sent 329; provider_acceptance_is_never_called_human_delivery 339; F_a_blocking_channel_cannot_hold_the_caller 347; F2_timeout_is_recorded_not_silently_dropped 361; self_test_is_a_timestamped_event_not_a_health_latch 370; boot_self_test_fires_once_per_boot 379; pre_pass_does_not_fire_before_its_time_and_only_once 387; self_test_is_info_and_distinct_from_the_four_critical_conditions 396; pre_pass_trigger_moves_with_the_config_not_a_hardcoded_1505 407; f_never_gates_alerting_on_recipient_confirmation 427; mutation_map_documents_what_must_break_this_file 437; pre_pass_is_a_window_not_a_threshold 469; pre_pass_does_not_fire_at_or_after_check_1 488; boot_self_test_does_not_block_the_boot_path 493.

## `tests/unit/test_mis_squareoff_restore_and_settle.py`

Names: orders/mis_autosquareoff.py

f2_a_late_but_terminal_cancel_is_success 76; f2_never_terminal_within_the_deadline_is_a_settled_negative 98; f2_a_failed_read_does_not_end_the_poll 108; f2_all_three_terminal_states_accepted 127 x3; f1_restores_the_sl_with_its_ORIGINAL_parameters 137; f1_tag_identifies_the_trade_and_fits_the_broker_limit 161; f1_is_idempotent_when_protection_already_rests 182; f1_an_unrelated_symbol_does_not_count_as_protection 200; f1_unknown_broker_state_still_restores 217; f1_never_raises_even_if_the_restore_itself_fails 234; f1_says_so_when_the_original_parameters_are_gone 247; f1_does_not_restore_the_tgt_leg 260; f1_never_raises_on_a_malformed_resting_row 275; f1_survives_a_row_object_without_the_field 292; div2_long_with_a_resting_SELL_stop_is_protected 343; div2_long_with_only_a_BUY_trigger_order_MUST_still_restore 351; div2_short_with_a_resting_BUY_stop_is_protected 362; div2_short_with_only_a_SELL_trigger_order_MUST_still_restore 370; div1_failed_read_logs_PROTECTION_UNKNOWN_and_still_restores 379; f1b_a_broker_rejected_restore_is_NOT_reported_as_restored 438 x2; f1b_a_resting_restore_is_confirmed 454; f1b_an_OPEN_restore_is_also_confirmed 465; f1b_transient_states_are_polled_not_judged 474; f1b_an_unverifiable_restore_is_PROTECTION_UNKNOWN_not_success 492; f1b_a_never_settling_restore_is_PROTECTION_UNKNOWN 508; f1b_a_stop_that_already_executed_is_not_a_failure 519; f1b_an_empty_broker_order_id_is_a_failure 531; f1b_short_side_behaves_identically 551 x2; f1b_verification_never_raises 569.

## `tests/unit/test_mo1_flatten_quote_key.py`

Names: orders/order_reconciler.py, orders/price_math.py

flatten_uses_capped_limit_not_raw_market 61; flatten_short_position_buys_capped_limit 84.

## `tests/unit/test_mo2_check4_partial_capital.py`

Names: capital/fund_manager.py, core/config_loader.py, core/events.py, core/schema.sql, core/state_store.py, core/time_authority.py, orders/order_manager.py, orders/order_reconciler.py

t1_partial_close_releases_capital_and_books_pnl 182; t2_long_partial_loss_sign 212; t2_short_partial_profit_sign 226; t3_partial_loss_counts_toward_daily_loss_gate 243; t4_idempotent_no_double_release 261; t5_broker_qty_zero_routes_to_full_close 285; t6_sequential_partials_each_release_once 305.

## `tests/unit/test_monitoring_canary.py`

Names: config/cron_registry.yaml, core/cron_registry.py, deploy/systemd/alert-watcher.service, scripts/monitoring_canary.py

email_path_login_ok 28; email_path_auth_fail_names_credential 36; telegram_path 44; sentinel_ingestion 52; dashboard 58; format_report_lists_all_four_paths 65; canary_is_registered_and_monitored 77; classify_respawn_flags_fast_restart 90; classify_respawn_auto_restart_substate_flags 96; classify_respawn_stable_daemon_ok 102; classify_respawn_single_restart_not_flagged 107; classify_respawn_baseline_and_reset_are_benign 112; check_service_respawn_detects_loop 117; check_service_respawn_stable_daemon_ok 127; check_service_respawn_first_run_records_baseline 135; check_service_respawn_unavailable_degrades_not_alarms 143; classify_respawn_threshold_override_changes_verdict 150; check_service_respawn_config_override_changes_verdict 159.

## `tests/unit/test_ms3_step_timeout_bounds_caller.py`

Names: screening/step_executor.py

TestStepTimeoutBoundsTheCaller.one_hung_step_does_not_time_out_every_other_step 101; a_hung_step_does_not_poison_the_next_signal 117; the_poisoned_executor_is_replaced_not_reused 130; pin_timeout_still_scores_neutral_and_records_latency 142; pin_clean_run_is_unaffected 154; pin_exclude_steps_still_honoured 160; shutdown_after_a_rotation_is_clean_and_idempotent 167; run_all_after_shutdown_does_not_resurrect_the_pool 175.

## `tests/unit/test_n907_forward_shadow_encoding.py`

Set aside (A18): test names only.

every_read_in_the_recorder_declares_an_encoding 47; the_two_specific_sites_are_fixed 63; read_bytes_is_left_alone 75; the_weights_read_WORKS_and_returns_the_real_weights 84; the_weights_file_really_does_contain_non_ascii 94; an_ascii_read_of_that_file_REALLY_DOES_raise__and_the_module_still_loads_it 102; the_output_path_and_method_version_are_untouched 118; the_recorder_is_never_invoked_by_this_suite 128.

## `tests/unit/test_ni11_c2_has_a_delivery_arm.py`

Names: core/config_auditor.py, core/config_loader.py

the_shipped_delivery_pair_is_silent 53; an_INVERTED_delivery_pair_now_WARNS 60; the_delivery_arm_uses_the_multiplier_term_like_NI2_did 74; the_intraday_arm_is_untouched 87.

## `tests/unit/test_ni14_status_follows_severity.py`

Names: core/db_connect.py, core/state_store.py, ops/control_tower/aggregator.py, ops/control_tower/disk.py, ops/control_tower/freshness.py, ops/control_tower/model.py, ops/control_tower/severity.py

no_findings_is_green 42; info_only_is_green 46; warning_present_is_amber 51; critical_present_is_red 56; info_plus_warning_is_amber 60; info_plus_critical_is_red 64; warning_plus_critical_is_red 68; info_warning_critical_is_red 72; precedence_is_critical_over_warning_over_info 77; low_is_amber_not_green_and_this_is_deliberate 82; every_tower_severity_is_classified 88; info_only_security_run_does_not_pin_the_panel 107; info_only_run_still_reports_the_finding 119; warning_run_still_amber_and_critical_still_red 131; run_label_is_OK_when_the_only_finding_is_INFO 182; run_label_is_OK_WITH_FINDINGS_above_info 192; run_label_is_OK_when_there_are_no_findings_at_all 198.

## `tests/unit/test_ni15_baseline_survives_none.py`

Names: scripts/security_monitor.py

delete_then_recreate_with_different_content_alerts 51; delete_then_recreate_with_identical_content_does_not_alert 76; baseline_survives_an_unreadable_window 98; unreadable_is_distinguished_from_missing 116; no_none_is_ever_written_into_file_hashes 130; a_permanently_unreadable_path_never_alerts_and_never_crashes 141.

## `tests/unit/test_ni17_qty_cap_guards_the_output.py`

Names: capital/fund_manager.py, capital/position_sizer.py, core/time_authority.py

the_premise_the_input_guard_cannot_see_this 69; the_multiplier_carries_the_ORDER_past_a_cap_the_input_never_trips 77; production_settings_are_unaffected 88; the_input_guard_still_works_and_was_not_moved 95.

## `tests/unit/test_ni18_constraint_reports_multiplier.py`

Names: capital/fund_manager.py, capital/position_sizer.py, core/time_authority.py

the_rung_is_named_when_it_actually_binds 61; the_rung_is_NOT_named_when_the_multiplier_lifts_above_it 71 x2; a_shrinking_multiplier_still_names_the_rung 83 x2; ni18_changed_the_label_and_NOT_the_quantity 91.

## `tests/unit/test_ni19_segment_split_is_partial_by_design.py`

Names: capital/position_sizer.py

the_three_percentage_rungs_are_split_per_book 48; the_five_mechanics_are_global_and_that_is_recorded 56; a_delivery_order_is_sized_on_delivery_percentages 70; the_boundary_is_exactly_these_eight 78.

## `tests/unit/test_ni3_delivery_count_caps_are_live.py`

Names: capital/risk_engine.py, config/system_config.yaml, core/config_loader.py, core/state_store.py

no_surviving_claim_that_the_delivery_count_caps_are_inert 56; the_stale_claim_sweep_can_go_red 62; the_antecedent_is_false_in_the_shipped_config 75; the_branch_ni3_redescribes_is_the_branch_that_is_wired 92.

## `tests/unit/test_ni4_delivery_count_caps_required.py`

Names: config/system_config.yaml, core/config_loader.py, core/exceptions.py, main.py

control_an_untouched_copy_still_loads 58; the_schema_fields_are_required_with_no_default 64; missing_key_rejects_at_startup_naming_the_key 71; null_key_rejects_at_startup_naming_the_key_and_the_reason 78; a_zero_or_negative_cap_still_rejects 85; no_silent_3_or_5_anywhere_in_the_config_path 92; the_shipped_values_are_unchanged_and_are_not_the_intraday_ones 116.

## `tests/unit/test_ni5_position_sizer_policy_required.py`

Names: capital/fund_manager.py, capital/position_sizer.py, capital/risk_engine.py, core/time_authority.py

policy_limits_have_no_default 77; programming_defaults_are_kept_and_unchanged 86; omitting_a_policy_limit_raises 94; the_classification_matches_riskengines_stated_contract 105; behaviour_is_unchanged_when_the_values_are_passed 119; every_construction_site_in_the_tree_passes_all_three 132.

## `tests/unit/test_ni6_config_hash_change_is_expected.py`

Names: config/system_config.yaml, core/config_loader.py, core/config_snapshotter.py

file_hashes_is_inside_the_hashed_payload 41; a_comment_only_edit_moves_the_hash_but_no_value 51; the_five_item_1_keys_are_in_the_snapshot 84.

## `tests/unit/test_ni9_delivery_count_caps_required.py`

Names: capital/risk_engine.py, core/state_store.py, tests/unit/test_risk_engine.py

the_signature_no_longer_carries_the_silent_defaults 52; gating_a_DELIVERY_entry_without_the_caps_REFUSES 61; an_INTRADAY_entry_is_unaffected_by_the_missing_caps 74; supplying_the_caps_restores_normal_gating 85.

## `tests/unit/test_no_outbound_network_from_tests.py`

Names: main.py

outbound_connection_is_blocked 30; raw_socket_connect_is_blocked 35; loopback_is_still_allowed 44; the_holiday_sender_still_TRIES_to_send_but_cannot_leave_the_machine 59; the_guard_lives_only_in_the_test_harness 95; the_two_tests_that_caused_the_leak_are_still_the_shape_that_needs_the_guard 113.

## `tests/unit/test_no_real_data_store_from_tests.py`

Names: core/state_store.py

opening_the_real_live_db_is_blocked 27; the_relative_path_form_is_blocked_too 32; the_read_only_URI_form_is_blocked 39; the_analytics_sibling_is_blocked 46; a_subdirectory_of_data_store_is_blocked 51; tmp_path_still_works 60; in_memory_still_works 66; a_real_StateStore_on_tmp_path_still_builds 70; the_opt_in_fixture_actually_opens_it 81.

## `tests/unit/test_nocil_clamp_fix.py`

Names: broker/zerodha_adapter.py, core/exceptions.py, core/time_authority.py, orders/order_protocol_co.py, orders/order_protocol_limit.py, orders/order_reconciler.py, orders/tgt_retry_manager.py

e2_place_exits_tgt_unplaceable_nocil_replay 85; e2_place_exits_tgt_unplaceable_short 108; e3_place_exits_sl_unplaceable_raises_nothing_placed 127; e3_benign_sl_clamp_still_places_both_legs 142; e4_place_tgt_only_unplaceable_not_placed 164; e4_place_tgt_only_placeable_after_band_relaxes 176; e6_tgt_retry_cycle_no_typeerror 196; e7_clamp_gate_is_sole_chokepoint 214; e8_gate_verdict_uses_settled_average_not_an_earlier_fill 232; e9_normal_long_targets_stay_placeable 272 x4; e7_co_and_reconciler_assert_never_clamp 287.

## `tests/unit/test_nocil_prefill.py`

Names: core/time_authority.py, screening/secondary_screener.py

e5_reason_long_rejects_upper_ceiling 34; e5_reason_long_rejects_lower_floor 41; e5_reason_short_rejects_lower_floor 48; e5_reason_short_rejects_upper_ceiling 54; e5_reason_admits_feasible_entry 61; e5_reason_flag_off_never_rejects 68; e5_reason_fail_open_missing_band 74; e5_screen_returns_rejected_status_for_nocil_geometry 80.

## `tests/unit/test_one_trade_per_symbol_direction.py`

Names: core/config_loader.py, core/state_store.py, signals/signal_processor.py

off_is_a_true_no_op_and_never_even_reads_the_store 84; the_SHIPPED_config_has_the_rule_ON 98; the_CODE_default_stays_off_so_an_absent_key_cannot_silently_enable_it 110; todays_senco_reentry_is_blocked_when_ON 122; todays_senco_reentry_is_ALLOWED_when_OFF 130; a_short_entry_after_a_long_exit_is_allowed 137; a_second_short_after_a_short_IS_blocked 144; a_broker_rejected_entry_does_not_consume_the_days_slot 152 x3; the_gate_reuses_fix181s_status_set_rather_than_restating_it 161; first_trade_of_the_day_is_never_blocked 172; a_different_symbol_is_not_blocked 176; yesterdays_trade_does_not_block_today 181; an_open_position_still_blocks_a_same_direction_entry 188; TestOnPathIsNowTheShippedDefault.the_block_fires 204; the_opposite_direction_still_passes 209; a_rejected_order_does_not_consume_the_slot 214 x3; the_first_trade_of_the_day_is_never_blocked 218; the_day_boundary_releases_the_symbol_tomorrow 221; it_blocks_only_the_traded_direction_across_a_full_day 233.

## `tests/unit/test_order_manager.py`

Names: core/schema.sql, core/state_store.py, orders/order_manager.py

close_trade_happy_path 81; close_trade_computes_net_pnl 106; close_trade_rejects_invalid_exit_reason 125; close_trade_rejects_unknown_trade_id 144; close_trade_rejects_double_close 162; e2_gross_pnl_within_10x_entry_value_accepted 211; e2_gross_pnl_exceeds_10x_entry_value_rejected 230; e2_negative_implausible_gross_pnl_also_rejected 254; close_trade_rejects_pending_fill 270; close_trade_rejects_closed_manual 290.

## `tests/unit/test_order_monitor.py`

Names: broker/order_monitor.py, broker/order_state_machine.py, broker/zerodha_adapter.py, core/events.py, core/exceptions.py, core/ids.py, core/schema.sql, core/state_store.py, core/time_authority.py

track_adds_to_watched 241; track_duplicate_raises_value_error 251; untrack_removes 263; untrack_unknown_is_noop 272; watched_count_correct 278; status_complete_transitions_and_emits_order_filled 294; status_open_transitions_no_event 319; status_partial_tracks_filled_qty_no_event 336; partial_then_complete_emits_order_filled_once 359; status_cancelled_transitions_and_removes 382; status_rejected_transitions_to_failed_and_removes 395; unknown_status_logs_warning_no_transition 408; slippage_buy_fill_above_expected_positive 443; slippage_buy_fill_below_expected_negative 450; slippage_sell_fill_below_expected_positive 457; slippage_sell_fill_above_expected_negative 464; slippage_in_order_filled_event 471; fill_timeout_cancel_success_transitions_to_cancelled 492; fill_timeout_cancel_fails_transitions_to_failed_fires_callback 510; fill_timeout_not_triggered_before_deadline 535; fill_timeout_skipped_for_sl_leg 550; fill_timeout_skipped_for_tgt_leg 573; fill_timeout_skipped_for_eod_leg 596; fill_timeout_still_applies_to_entry_leg 618; broker_timeout_skips_order_retries_next_cycle 644; broker_auth_error_3_consecutive_fires_critical_callback_stops_monitor 660; broker_auth_error_resets_on_success 683; complete_order_polled_again_no_crash 709; start_stop_lifecycle 755; thread_safety_concurrent_track_untrack 774; empty_history_three_consecutive_fires_orphan_fresh 807; empty_history_resets_on_non_empty_response 843; fix024_rehydrate_two_pending_orders 887; fix024_rehydrate_filled_order_fires_event 919; fix024_rehydrate_empty_db_no_error 977; fix071_partb_orphaned_pending_trade_cleanup 995; fix071_partb_pending_trade_with_null_broker_id 1067; fix028_partial_cancelled_emits_partially_terminated 1136; fix028_zero_fill_cancelled_no_partially_terminated 1183; fix028_complete_fill_no_partially_terminated 1215; fix028_partial_failed_emits_partially_terminated 1246; fix052_terminal_to_terminal_debug_only_loop_continues 1289; fix052_non_terminal_transition_still_raises 1311; fix052_one_error_does_not_stop_other_orders 1332; pending_to_open_auto_steps_through_submitted 1443; poll_cycle_continues_after_order_exception 1467; fix158_open_to_open_no_exception_no_log_bloat 1523; fix158_submitted_to_submitted_also_suppressed 1547; fix158_different_invalid_still_raises 1560.

## `tests/unit/test_order_placer.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, broker/order_state_machine.py, broker/product_resolver.py, broker/zerodha_adapter.py, core/config_loader.py, core/events.py, core/exceptions.py, core/ids.py, core/schema.sql, core/state_store.py, core/time_authority.py, orders/entry_engine.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py, orders/order_protocol_co.py, orders/order_protocol_limit.py, orders/smart_tgt_manager.py

TestOrderManager.create_trade_returns_trd_id 230; create_trade_inserts_pending_fill_row 247; insert_order_creates_order_row 270; record_entry_fill_sets_open 297; update_trade_status 325; link_signal_trade 344; get_trade_returns_none_for_missing 366; get_orders_for_trade_multiple 376; TestLimitTripleProtocol.execute_places_entry_only 432; execute_entry_failure_raises 455; place_exits_intraday_uses_sl_m 470; place_exits_delivery_uses_sl_not_sl_m 503; place_exits_short_uses_correct_exit_sides 523; place_exits_sizes_to_filled_qty 535; place_exits_sl_failure_raises_no_tgt 550; place_exits_tgt_failure_returns_partial_sl_standing 565; TestCoPlusTgtProtocol.happy_path_places_co_and_tgt 597; co_failure_raises 629; tgt_failure_returns_failure 642; short_co_trade_correct_sides 665; TestFullEntryEngine.routes_limit_triple 703; routes_co_plus_tgt 721; unknown_protocol_raises 735; default_protocol_used_when_not_provided 747; place_deferred_exits_routes_limit_triple 763; place_deferred_exits_accepts_co_plus_tgt 784; TestOrderPlacer.happy_path_creates_trade_and_places_orders 842; tgt_computed_from_rr_ratio 876; short_tgt_computed_correctly 894; caller_supplied_tgt_price_overrides_internal 912; none_tgt_price_uses_internal_computation 933; broker_failure_sets_trade_failed_releases_capital 953; fill_event_commits_capital_and_updates_trade 977; fill_for_unknown_internal_id_is_ignored 1020; fill_map_entry_removed_after_fill 1039; place_co_protocol_places_two_orders 1075; TestKillSwitchLastMile.kill_switch_active_aborts_no_adapter_call 1103; kill_switch_inactive_does_not_block 1154; TestReservationRelease.reservation_released_on_broker_error 1199; TestEmptyBrokerOrderId.limit_triple_empty_entry_id_raises 1275; limit_triple_empty_sl_id_raises 1287; co_empty_co_id_raises 1305; co_empty_tgt_id_is_failure 1317; TestProductResolverWiring.intraday_uses_mis_from_resolver 1370; TestBl7aFillEntryLegTaxonomy.fill_entry_rejects_invalid_leg 1407; fill_entry_accepts_all_valid_legs 1422; fill_entry_stores_order_protocol_and_direction 1434; TestBl12-OrderStatusEventPipeline.order_monitor_complete_updates_orders_table_status 1534; order_monitor_cancelled_updates_orders_table_status 1559; order_monitor_rejected_updates_orders_table_status 1580; partial_fill_updates_qty_filled_in_orders_table 1601; order_manager_subscribes_to_order_status_changed 1623; order_manager_bus_none_does_not_subscribe 1647; TestBl7b-OrderPlacerDependencyInjection.order_placer_stores_injected_order_monitor 1697; order_placer_accepts_none_smart_tgt_manager 1704; order_placer_raises_when_smart_tgt_manager_without_config 1714; order_placer_accepts_smart_tgt_manager_with_config 1726; order_placer_requires_cost_calculator 1745; TestBl7c-OrderPlacerTrackingWiring.place_entry_calls_order_monitor_track_for_entry_leg 1803; place_entry_tracks_all_three_legs_for_limit_triple 1849; co_protocol_skips_sl_track 1886; on_order_filled_still_handles_entry_leg 1917; TestBl7dEntryFillSmartTgt.co_entry_fill_registers_with_smart_tgt 2009; limit_triple_entry_fill_skips_smart_tgt 2047; entry_fill_with_null_manager_is_noop 2077; TestBl7dExitFillHandling.sl_fill_closes_trade_with_sl_hit 2244; tgt_fill_closes_trade_with_tgt_hit 2264; eod_fill_closes_trade_with_eod_squareoff 2283; long_tgt_fill_gross_pnl_direction_correct 2301; short_tgt_fill_gross_pnl_direction_correct 2321; cost_calc_called_with_round_trip_args 2343; release_used_called_with_direction_and_intent 2367; position_closed_published_with_net_pnl 2395; smart_tgt_unregister_called_for_co_plus_tgt 2421; smart_tgt_unregister_skipped_for_limit_triple 2444; exit_fill_pops_fill_map_entry 2465; double_close_is_warning_and_skip 2485; TestBl8AtomicPersist.happy_path_no_cancellation_no_hard_kill 2614; persist_atomic_all_or_nothing 2647; db_persist_failure_after_broker_success_cancels_all 2691; db_persist_failure_after_broker_success_fires_hard_kill 2729; cancel_failure_during_cleanup_critical_logged_grep_tag 2761; co_plus_tgt_soft_fail_cancels_co 2808; limit_triple_sl_fail_post_fill_escalates_hard_kill 2876; cancel_order_returning_false_does_not_abort_cleanup 2965; protocol_reject_only_does_not_fire_hard_kill 2999; TestEf2TrackFailureCleanup.ef2_track_raises_on_entry_leg_full_cleanup 3109; ef2_co_plus_tgt_track_raises_mid_loop_partial_cleanup 3186; ef2_track_success_unchanged_behavior 3264; TestAtomicRegistration.fill_map_populated_before_track_invoked 3377; track_failure_pops_inserted_fill_map_entry 3414; TestBl19PlacerRateLimitRetry.e3_sl_unplaceable_is_not_ltp_validation_error 3507; e8_entry_fill_forwards_settled_avg_as_entry_fill_once 3520; placer_retries_on_429_up_to_max 3566; placer_gives_up_after_max_retries_and_propagates 3623; placer_does_not_retry_other_broker_errors 3675; h10_final_attempt_16388_none_result_backstop 3739; h10_nonfinal_16388_retry_still_succeeds 3806; h10_429_backoff_unaffected 3855; placer_retry_does_not_sleep_directly 3903; TestRehydrateFillMap.rehydrates_sl_and_tgt_skips_terminal_entry 4061; skips_entry_leg_even_if_non_terminal 4080; rehydrated_entries_have_correct_fields 4102; does_not_overwrite_existing_fill_map_entries 4132; state_store_fetch_failure_returns_zero_no_raise 4157; TestFix016-Fix017OrderStatusChanged.fix017_zero_fill_cancelled_releases_reservation 4219; fix017_zero_fill_rejected_releases_reservation 4258; fix017_zero_fill_expired_releases_reservation 4289; fix016_partial_cancel_co_places_tgt 4320; fix017_exit_leg_terminal_status_skipped 4361; TestFix025GateReleaseSlippage.long_slippage_protection_release_ltp_lower 4428; long_slippage_protection_release_ltp_higher 4451; short_slippage_protection_release_ltp_higher 4473; short_slippage_protection_release_ltp_lower 4495; no_slippage_protection_when_release_ltp_none 4517; TestFix07216388MarginRetry.fix072_16388_invalidates_cache_and_retries 4578; fix072_16388_twice_marks_rejected 4609; fix072_other_rejection_no_retry 4644; TestFix128EntrySlippageGuard.slippage_within_limit_order_placed 4816; slippage_exceeded_order_aborted 4837; slippage_at_exact_limit_allows_order 4860; no_signal_trigger_price_skips_check 4882; gate_path_uses_release_ltp_not_feed_for_guard 4902; ltp_fetch_failure_allows_order 4926; slippage_abort_sends_telegram_alert 4945; short_side_slippage_exceeded_aborts 4971.

## `tests/unit/test_order_placer_fix061.py`

Names: core/exceptions.py, orders/order_placer.py

ltp_error_16418_added_to_retry_queue 116; first_valid_ltp_triggers_retry 159; successful_retry_removes_from_queue 206; exhausted_retries_triggers_emergency_exit_and_hard_kill 247; non_ltp_error_uses_existing_path 297; ltp_error_trigger_price_message 334; ltp_error_cannot_validate_message 359; zero_ltp_tick_ignored 383; non_ltp_error_on_retry_triggers_hard_kill 409.

## `tests/unit/test_order_placer_sector.py`

Names: orders/order_placer.py

resolve_trade_sector_from_instrument_cache 35; resolve_trade_sector_no_cache_is_unknown_never_raises 43; resolve_trade_sector_lookup_error_degrades_to_unknown 48; sector_data_quality_alert_fires_once_past_threshold 56; sector_data_quality_no_alert_below_threshold 66; sector_data_quality_min_sample_guard 76.

## `tests/unit/test_order_reconciler.py`

Names: capital/drift_handler.py, capital/fund_manager.py, core/config_loader.py, core/events.py, core/exceptions.py, core/state_store.py, orders/order_reconciler.py

import_and_instantiate 268; logger_name 277; check3_healthy 291; check1_manual_close 321; check1_manual_close_releases_capital 359; fix186_cancel_success_marks_local_cancelled 406; fix186_cancel_not_found_marks_local_cancelled 424; fix186_cancel_being_processed_leaves_local 444; fix186_cancel_other_error_leaves_local 468; fix186_mark_local_does_not_clobber_completed 490; fix186_paper_parity_marks_local_cancelled 505; fix186_sweep_marks_stale_order_and_alerts 533; fix186_sweep_skips_active_parent 553; fix186_sweep_ignores_already_terminal_order 571; fix186_g5b_skips_when_no_broker_position 593; fix186_g5b_skips_when_broker_qty_zero 612; fix190_g5b_skips_when_sl_order_already_exists 633; fix186_g5b_places_when_broker_position_present 658; fix186_g5b_places_when_snapshot_unavailable 682; manual_close_publishes_position_closed 718; manual_close_position_closed_has_breakeven_exit_price 751; manual_close_publish_failure_does_not_raise 786; manual_close_position_closed_source_module_is_reconciler 823; manual_close_for_short_publishes_position_closed 855; manual_close_skips_publish_when_entry_price_missing 889; check2_orphan_adoption 935; check4_partial_close 983; check5_position_grew 1032; check6_orphan_order_detected 1069; check6_skipped_when_no_broker_orders_fn 1100; g5b_long_ltp_above_sl_places_slm 1130; g5b_long_ltp_below_sl_places_market 1179; g5b_short_ltp_below_sl_places_slm 1215; g5b_short_ltp_above_sl_places_market 1255; g5b_place_order_timeout_returns_failure_action 1290; g5b_skipped_when_sl_order_exists 1321; g3_capital_drift_exceeds_tolerance 1353; g3_capital_drift_within_tolerance 1396; fix182_human_order_suppresses_g3_drift_within_allowance 1431; fix182_g3_still_fires_beyond_human_allowance 1466; g3_get_margins_timeout_skips_check 1499; rc11_get_positions_timeout_skips_checks_1_to_5 1525; rc12_three_consecutive_auth_errors_trigger_soft_kill 1550; rc12_counter_resets_on_success 1581; rc10_non_cosmetic_actions_persisted 1621; rc10_cosmetic_actions_not_persisted 1651; rc13_concurrent_cycle_returns_empty 1681; rc14_startup_reconciliation 1713; manual_close_idempotent 1743; check1_skips_release_when_trade_already_closed 1777; check1_releases_when_trade_genuinely_open 1821; reconcile_empty_db_returns_empty 1857; bl3_check7_no_drift_when_fm_matches_ledger 1922; bl3_check7_single_rid_drift_publishes_and_emits_action 1951; bl3_check7_multiple_drifts_per_reservation_reporting 1998; bl3_check7_sub_tolerance_drift_ignored 2045; bl3_integration_check7_to_drift_handler_counter_increments 2079; check9_missing_exits_fires_soft_kill 2164; check9_skipped_when_sl_present_on_broker 2202; check9_skipped_when_no_broker_orders_fn 2232; check9_skips_when_exit_order_already_complete 2260; check9_still_fires_for_genuine_naked_position 2307; check9_no_cascade_when_emergency_exit_already_pending 2339; check9_places_emergency_exit_when_none_pending 2395; check9_race_sl_filled_at_broker_not_naked 2438; check9_genuine_naked_broker_confirmed_still_fires 2474; check9_facet2_oversell_guard_skips_when_broker_flat 2507; check9_facet2_oversell_guard_clamps_to_held_qty 2530; check9_skips_closed_manual_trade 2555; fix008_cnc_overnight_logs_warning_when_no_local_trade 2600; fix008_cnc_overnight_no_alert_when_local_trade_exists 2634; fix008_cnc_check_skips_mis_positions 2655; fix038_repeated_discrepancy_uses_exponential_backoff 2696; fix038_discrepancy_resolved_removes_tracking 2735; fix038_missing_exits_bypasses_backoff 2776; task11_capital_drift_fixed_30min_interval 2819; task11_capital_drift_resets_after_resolved 2869; itemb_drift_logs_once_per_episode_not_per_cycle 2923; itemb_two_episodes_two_rows 2953; fixb_orphan_auto_close_after_3_cycles 3000; fixb_orphan_counter_reset_when_order_found 3067; task4_stuck_exiting_flat_finalizes_closed_manual 3136; task4_fresh_exiting_not_resolved 3168; task4_stuck_exiting_with_position_reverts_to_open 3195; fix189_g3_drift_skipped_when_broker_net_zero_offhours 3354; fix189_g3_drift_still_alerts_in_session_when_net_zero 3391; g3_case1_flat_book_no_drift 3471; g3_case2_one_open_position_no_false_alert 3481; g3_case3_sequential_positions_expected_follows_held 3497; g3_case4_realised_pnl_not_double_counted 3518; g3_case5_genuine_unexplained_difference_still_alerts 3540; g3_case6_margin_residual_reported_not_absorbed 3561; g3_carry_cancels_for_a_carried_position 3583; g3_skip_taken_when_adapter_margins_not_broker_equivalent 3606; g3_skip_not_taken_in_live 3628; g3_missing_capability_attribute_runs_the_check 3642; g3_replays_the_four_measured_alarms_of_20aug2026 3668.

## `tests/unit/test_order_state_machine.py`

Names: broker/order_state_machine.py, core/exceptions.py

register_puts_order_in_pending 72; register_twice_raises_value_error 79; current_state_unknown_raises_value_error 95; pending_to_submitted_ok 110; submitted_to_open_ok 118; open_to_partial_ok 127; partial_self_loop_ok 137; partial_to_complete_ok 149; pending_to_open_raises_invalid_transition 163; complete_rejects_all_transitions 212; cancelled_rejects_all_transitions 219; failed_rejects_all_transitions 225; expired_rejects_all_transitions 231; all_four_terminal_states_reject_same_state 237; successful_transition_updates_state 250; failed_transition_leaves_state_unchanged 258; multiple_transitions_walk_through_states 269; is_terminal_correct_for_all_states 287; allowed_transitions_returns_correct_lists 297; all_states_returns_all_nine 312; invalid_transition_error_context_fields 323; thread_safety_concurrent_register_and_transition 349.

## `tests/unit/test_output_retention.py`

Names: config/cron_registry.yaml, scripts/output_retention.py

keeps_exactly_n_newest_by_filename_date 70; ranking_ignores_mtime_and_uses_filename_date 81; families_are_counted_independently_not_pooled 99; family_smaller_than_keep_is_untouched 111; undated_member_is_refused_and_takes_no_keep_slot 118; excluded_names_are_neither_deleted_nor_refused 131; unknown_file_is_refused_and_never_deleted 138; retired_daily_report_artefacts_are_refused_not_swept 144; apply_deletes_exactly_the_plan_and_leaves_keep_n 156; apply_is_idempotent 170; symlink_is_refused_not_followed 175; retention_rule_states_the_live_constants 188; registry_entry_matches_the_scripts_own_contract 195.

## `tests/unit/test_p0_live_day1_fixes.py`

Names: capital/fund_manager.py, capital/kill_switch.py, capital/position_sizer.py, capital/risk_engine.py, core/events.py, core/migrations.py, core/state_store.py, orders/order_protocol_limit.py, orders/price_math.py, strategies/control.py, strategies/loader.py, tests/crash_test/state_machine_validator.py

TestBugA_SlLimitPrice.sell_stop_limit_below_trigger 77; buy_stop_limit_above_trigger 83; default_offset_is_half_pct 89; zero_offset_equals_trigger 93; result_is_rounded_to_tick 96; invalid_side_raises 105; nonpositive_trigger_raises 109; TestBugA_LimitTripleProtocol.intraday_places_sl_not_slm 118; custom_offset_is_used 134; short_sl_limit_above_trigger 147; TestBugC_KillSwitchExit.exit_passes_intent_derived_from_product 232; mis_position_exits_with_intraday 257; success_uses_broker_order_id_not_dot_success 272; TestExitingStatus.schema_version_bumped_to_29 299; fresh_db_accepts_exiting_status 306; migration_registered_for_trades_at_v29 319; state_machine_allows_exiting_transitions 323; TestBugD_ForceIntradayOnly.force_preserves_declared_intent_and_dormants_delivery 346; without_force_delivery_preserved 368; default_is_no_override 377; TestBugE_PositionCap.count_active_positions_single_atomic_query 457; pending_fill_counts_toward_cap 466; mixed_open_and_pending_fill_rejected_at_cap 485; processor_in_flight_still_counted 498; below_cap_approved 516.

## `tests/unit/test_p1_killswitch_cancel_resting.py`

Names: capital/kill_switch.py

harness_real_schema_old_query_is_dead 60; hard_kill_cancels_resting_sl_tgt_by_order_id 69.

## `tests/unit/test_paper_carry_blind_spot.py`

Names: core/time_authority.py, orders/cnc_gtt_monitor.py, tests/unit/test_cnc_gtt_monitor.py

it_announces_the_blind_spot_on_a_carried_row 63; the_announcement_says_what_to_expect_and_where_the_real_proof_lives 81; it_fires_BEFORE_the_misleading_exit_not_after 111; it_does_NOT_change_what_the_reconcile_then_does 127; it_is_SILENT_on_a_same_day_row 147; it_is_SILENT_in_LIVE_with_the_IDENTICAL_carried_row 163; it_is_SILENT_when_there_are_no_rows_at_all 180; a_blank_created_at_is_NOT_read_as_carried 188; it_announces_ONCE_a_day_even_if_the_row_survives_the_pass 201.

## `tests/unit/test_paper_gtt_triggers.py`

Names: broker/zerodha_adapter.py

price_between_the_bounds_does_not_fire 36; crossing_the_sl_bound_fires_leg_0 42; crossing_the_tgt_bound_fires_leg_1 47; the_bounds_are_INCLUSIVE_like_zerodha 52; outside_BOTH_bounds_the_protective_leg_wins 59; a_malformed_trigger_list_never_fires 66; an_untouched_gtt_stays_active 97; get_gtts_fires_the_gtt_when_price_crossed_the_stop 104; get_gtt_fires_it_too_and_records_the_price_that_did_it 112; a_triggered_gtt_is_not_re_evaluated 120; no_quote_provider_means_no_trigger_not_a_zero_price_trigger 130; a_broken_quote_provider_does_not_break_the_read_path 139; one_quote_per_symbol_even_with_several_gtts 146; live_mode_is_untouched 162; LIMIT_a_paper_gtt_cannot_fire_while_nothing_reads_it 173; LIMIT_trigger_does_not_fill_and_does_not_touch_the_holding 186; the_triggered_state_no_longer_needs_the_private_dict 200.

## `tests/unit/test_paper_product_fidelity.py`

Names: broker/cost_calculator.py, broker/order_state_machine.py, broker/product_resolver.py, broker/rate_limiter.py, broker/zerodha_adapter.py, capital/kill_switch.py, core/events.py, core/market_windows.py, core/state_store.py, orders/eod_squareoff.py

paper_mis_position_still_reports_mis 169; eod_filter_still_includes_paper_mis 177; mis_and_cnc_coexist_without_the_mis_one_changing 184; paper_cnc_position_reports_cnc 196; paper_co_position_reports_co 208; eod_filter_excludes_paper_cnc 219; paper_cnc_survives_the_1517_squareoff 229; h5_sweep_intent_for_a_paper_cnc_position_is_delivery 273; paper_position_product_is_always_a_usable_value 295 x3.

## `tests/unit/test_pb01_registration.py`

Names: config/scan_webhook_map.yaml, core/config_loader.py, strategies/control.py, strategies/loader.py

pb01_in_scan_webhook_map_resolves_to_strategy 41; pb01_in_chartink_scanners 47; pb01_strategy_yaml_loads_and_is_shadow_playbook 52; pb01_wont_trade_under_live_settings 62; pb01_wont_trade_even_under_most_permissive_settings 70; live_15_strategies_are_not_playbook 86.

## `tests/unit/test_phase17_batch2.py`

Names: core/state_store.py, signals/webhook_receiver.py

fix076_state_store_synchronous_full 12; fix077_flask_max_content_length 45.

## `tests/unit/test_phase17_batch3.py`

Names: data/candle_store.py, utils/instance_lock.py

fix079_hollow_tick_discarded 15; fix080_candle_store_max_guard 26; fix081_persistent_socket_lock 42; fix082_reset_pnl_defensive_guard 103.

## `tests/unit/test_phase18_batch1.py`

Names: broker/order_monitor.py, core/logger.py, core/time_authority.py

fix083_bash_timeout_documentation 22; fix084_safe_json_encoder_nan 40; fix084_safe_json_encoder_inf 49; fix084_safe_json_encoder_neg_inf 58; fix084_safe_json_encoder_normal_float 67; fix084_datetime_encoder_nan 76; fix084_datetime_encoder_inf 85; fix084_datetime_encoder_normal_float 94; fix084_numpy_nan_handling 103; fix085_negative_duration_clamped_order_monitor 121; fix085_positive_duration_unchanged_order_monitor 154; fix085_negative_duration_clamped_daily_review 181; fix085_positive_duration_unchanged_daily_review 197.

## `tests/unit/test_phase18_batch2.py`

Names: broker/order_monitor.py, capital/kill_switch.py, core/state_store.py, core/time_authority.py

fix086_composite_key_same_broker_id_different_dates 21; fix086_composite_key_same_broker_id_different_symbols 71; fix086_composite_key_normal_operation 112; fix087_per_trade_exception_isolation 151; fix087_infinite_retry_logic 200; fix087_db_write_failure_non_fatal 241; fix088_checkpoint_skipped_on_ticker_thread 277; fix088_checkpoint_executes_on_main_thread 305; fix088_checkpoint_no_live_feed_executes 334.

## `tests/unit/test_phase19_batch1.py`

Names: broker/order_monitor.py, broker/order_state_machine.py, core/events.py, core/time_authority.py

fix089_complete_to_open_ignored 23; fix089_complete_to_partial_ignored 62; fix089_cancelled_to_submitted_ignored 95; fix089_open_to_partial_allowed 127; fix089_complete_to_cancelled_terminal_to_terminal 160; fix089_earlier_states_constant 196.

## `tests/unit/test_phase19_batch2.py`

Names: capital/fund_manager.py, core/events.py, core/state_store.py, core/time_authority.py

fix090_buffer_applied_on_reserve 24; fix090_buffer_released_after_slm_accepted 61; fix090_buffer_held_on_slm_rejection 97; fix090_configurable_buffer_pct 129; fix090_buffer_idempotent_release 158.

## `tests/unit/test_phase19_batch3.py`

Names: core/events.py, core/instrument_cache.py, data/candle_store.py, screening/step_executor.py

fix091_step_timeout_neutral_score 21; fix091_configurable_timeout 54; fix091_timeout_does_not_affect_other_steps 86; fix091_default_timeout 121; fix092_candle_store_gc_sweep 136; fix092_gc_sweep_empty_state 169; fix092_instrument_cache_reload 184.

## `tests/unit/test_phase21_batch1.py`

Names: core/events.py, orders/order_placer.py

TestFix098SafeDictIteration.fix098_pending_exit_retry_safe_under_modification 39; fix098_no_runtime_error_on_empty_after_first_tick 83; fix098_concurrent_modification_simulation 119.

## `tests/unit/test_phase3_delivery_caps_conditional_capital.py`

Names: capital/fund_manager.py, capital/risk_engine.py, core/state_store.py, core/time_authority.py, tests/unit/test_fund_manager.py, tests/unit/test_order_reconciler.py, tests/unit/test_risk_engine.py

allocation_cases 93 x7; allocation_dormancy_flag_off_ignores_active_types 100; count_open_delivery_only_cnc_and_open_statuses 112; count_daily_delivery_only_today_cnc 123; open_delivery_cap_rejects_4th 136; daily_delivery_cap_rejects_6th 149; delivery_under_cap_approves 163; inertness_intraday_bucket_ignores_delivery_cap 177; inertness_count_open_delivery_zero_when_no_cnc 192; mis_regression_global_cap_unchanged 203; reject_path_zero_positional_no_borrow 223.

## `tests/unit/test_phase4_trade_type_gate.py`

Names: core/config_auditor.py, strategies/control.py, tests/unit/test_signal_processor.py

cause_codes_per_layer 47; reason_strings_unchanged 60; scenario_intraday_force_false 72; scenario_delivery_force_false 78; scenario_both_force_false 84; current_config_intraday_trades_delivery_dormant 89; signal_processor_trade_type_mismatch_gets_distinct_label 104; signal_processor_label_bleed_disabled_stays_strategy_control 117; contradictory_delivery_plus_force_blocks_via_auditor 137.

## `tests/unit/test_portfolio_allocator.py`

Set aside (A18): test names only.

ranker_score_then_tier_then_epoch_then_id 55; ranker_tiebreak_is_signal_id_deterministic 63; arrival_ordered_by_epoch_then_id 70; tier_rank_ordering 76; window_buffer_append_drain_resets 81; simulate_slot_and_capital_limited 100; simulate_concentration_cap_inert_by_default_then_binds 111; simulate_one_per_symbol 122; simulate_skew_inert_then_binds 130; regret_ranked_beats_fcfs_when_lowscore_arrives_first 143; regret_zero_when_capacity_ample 156; config_defaults_are_off_and_inert 165; config_rejects_bad_values 180; off_allocator_none_admits_and_places 195; shadow_admits_identically_and_only_observes 204; shadow_observe_is_guarded_and_never_raises 222; shadow_window_computes_regret_without_reserve_or_place 235; enforce_in_scope_hands_off_and_admit_prepared_reuses_admit 261; enforce_out_of_scope_falls_through_to_fcfs 280.

## `tests/unit/test_position_sizer.py`

Names: capital/fund_manager.py, capital/position_sizer.py, core/time_authority.py

risk_bound_qty 144; capital_bound_qty 165; concentration_bound_qty 184; tier_high_full_size 207; tier_medium_reduces_qty 216; tier_low_reduces_qty_audit_regression 226; lot_size_rounding_snaps_down 245; lot_size_larger_than_computed_qty_fails 255; fix021_high_skew_rejected 272; fix021_acceptable_skew_proceeds 296; fix021_lot_size_one_never_rejected 317; fix021_threshold_configurable 337; intraday_uses_intraday_bucket 379; delivery_uses_positional_bucket 391; intraday_exhausted_positional_has_cash_fails 404; margin_calc_intraday_5x_leverage 422; margin_calc_delivery_1x_leverage 434; sl_wrong_side_buy_logs_warning 454; sl_wrong_side_sell_logs_warning 467; sl_direction_warning_buy_with_a_real_logger 509; sl_direction_warning_sell_with_a_real_logger 535; the_real_logger_check_could_have_gone_red 551; no_extra_dict_uses_a_reserved_logrecord_key 565; entry_price_zero_raises_valueerror 618; sl_equals_entry_returns_failure 629; invalid_intent_raises_valueerror 640; invalid_tier_raises_valueerror 651; invalid_lot_size_raises_valueerror 662; invalid_side_raises_valueerror 673; determinism_same_inputs_same_result 688; breakdown_shows_all_three_candidates 706; reason_nonempty_on_success_and_failure 722; success_implies_qty_meets_minimums 737; risk_amount_equals_qty_times_sl_distance 759; sizing_result_is_frozen 774; sl_distance_uses_abs_regardless_of_side 791; fix041_sl_distance_zero 810; fix041_sl_distance_micro_fraction 825; fix041_qty_explosion_guard 840; fix041_penny_stock_guard 858; fix041_normal_sl_distance_proceeds 871; fix144_position_value_exceeds_cap_rejected 888; fix144_position_value_within_cap_proceeds 918; fix144_cap_logs_critical 937; fix072_live_margin_used_over_static 976; fix072_fallback_to_static_on_api_failure 1017; fix072_no_adapter_uses_static 1062.

## `tests/unit/test_position_sizer_delivery_contract.py`

Names: capital/position_sizer.py

unconfigured_delivery_refuses_it_does_not_inherit 65; each_missing_delivery_key_is_named_individually 77; delivery_knob_set_but_intraday_uses_global 90; delivery_bucket_applies_the_delivery_risk 100; delivery_max_position_value_is_inert_on_intraday 110.

## `tests/unit/test_preflight.py`

Names: config/system_config.yaml, scripts/preflight/autofix.py, scripts/preflight/base.py, scripts/preflight/checks/broker.py, scripts/preflight/checks/config_integrity.py, scripts/preflight/checks/database.py, scripts/preflight/checks/security.py, scripts/preflight/checks/services.py, scripts/preflight/checks/vm_health.py, scripts/preflight/orchestrator.py, scripts/preflight/report.py, scripts/preflight/sentinel.py, utils/holiday_guard.py

checkresult_ok_property 100; check_helpers 108; vm_ram_pass_fail_warn 117; vm_disk_root 130; vm_disk_data 140; vm_ntp 148; config_files_present 161; config_files_missing 167; required_secrets 175; db_file_exists 187; db_schema_version_equal_passes 194; db_schema_version_db_behind_code_not_critical 200; db_schema_version_db_ahead_of_code_is_critical 209; db_schema_version_missing_row 219; db_schema_check_does_not_migrate 225; db_journal_mode_and_fix 233; db_writable 243; autofix_success_clears_critical 251; autofix_refuses_non_whitelisted 258; autofix_skips_non_fixable 265; autofix_dry_run_never_mutates 271; autofix_fail_keeps_critical 277; autofix_timeout 285; autofix_idempotent 299; autofix_audit_writes_jsonl 309; sentinel_roundtrip 318; sentinel_missing_returns_default 327; sentinel_atomic_no_tmp_left 332; run_phase_all_pass 340; run_phase_critical_fail 347; run_phase_warn_only 355; run_phase_autofix_marks_autofixed 362; run_phase_check_that_raises_becomes_fail 372; render_terminal_smoke 380; main_holiday_short_circuit 387; main_happy_path_writes_sentinel 395.

## `tests/unit/test_preflight_broker.py`

Names: config/preflight.yaml, scripts/preflight/base.py, scripts/preflight/checks/broker.py, utils/holiday_guard.py

token_file_exists 57; token_fresh_and_fix 64; instruments_fresh_grading 80; instruments_fix 93; vm_ip_record_then_unchanged 107; vm_ip_changed_is_critical 116; vm_ip_unknown_warns 125; vm_ip_dry_run_does_not_record 130; holiday_today 138; profile_call 148; margins_call 156; funds_available 162; funds_below_the_startup_floor_is_not_green 174; funds_floor_is_config_driven_and_degrades_to_the_default 185; funds_zero_still_says_no_funds_not_below_floor 204; funds_floor_cannot_be_reached_in_paper 214; orders_endpoint 222; build_probe_paper_is_none 229; build_probe_no_token_is_none 233.

## `tests/unit/test_preflight_config_rest.py`

Names: scripts/preflight/base.py, scripts/preflight/checks/config_integrity.py

app_config_valid_on_real_config 23; app_config_valid_fails_on_empty 27; strategy_configs_valid_on_real 31; strategy_configs_valid_fails_on_empty 35; long_strategies_warn_on_real 39; cron_registry_valid_on_real 45; cron_registry_valid_fails_on_empty 50.

## `tests/unit/test_preflight_deliver.py`

Names: scripts/preflight/base.py, scripts/preflight/deliver.py, scripts/preflight/report.py

dry_run_sends_nothing 27; phase_c_emails 32; critical_emails_any_phase 44; clean_phase_a_is_sentinel_only 53; telegram_outside_ban 59; no_telegram_during_ban 67.

## `tests/unit/test_preflight_engine.py`

Names: scripts/preflight/base.py, scripts/preflight/checks/__init__.py, scripts/preflight/checks/engine.py, scripts/preflight/checks/services.py, scripts/preflight/checks/vm_health.py

app_health 58; app_metrics 68; fund_manager_balance 80; fund_manager_no_init_row_warns_rather_than_failing 100; fund_manager_degrades_to_warn_when_the_db_is_unreadable 110; the_old_permanent_capital_snapshot_warn_is_gone 123; capital_deployment_is_alert_only_never_critical 146; capital_deployment_emits_a_real_nonzero_pct 155; capital_deployment_div0_states_a_reason_never_a_silent_zero 168; capital_deployment_degrades_and_never_raises 183; capital_deployment_the_live_10aug_shape_is_not_green 195; capital_deployment_warns_the_moment_used_passes_opening 225; capital_deployment_an_ordinary_carried_book_still_passes 240; capital_deployment_pass_text_names_its_base 258; capital_deployment_flat_book_passes 267; ntp_strict 277; phase_b_composition 290.

## `tests/unit/test_preflight_groups.py`

Names: config/system_config.yaml, deploy/systemd/alert-watcher.service, deploy/systemd/trading-system.service, scripts/preflight/base.py, scripts/preflight/checks/config_integrity.py, scripts/preflight/checks/recovery.py, scripts/preflight/checks/services.py

service_name_derivation 23; service_active_inactive_and_periodic 28; service_fix 37; support_services_list_excludes_app 49; today_log_writable_fail_then_fix 56; cron_marks_dir_fix 65; alert_backlog_warn_and_pass 73; log_rotation_pass_and_skip 86; config_yaml_valid_and_invalid 97; caps_config_drift_pass 113; caps_config_drift_fails 119.

## `tests/unit/test_preflight_parity.py`

Names: core/state_store.py, scripts/preflight/base.py, scripts/preflight/checks/config_integrity.py, scripts/preflight/checks/database.py, scripts/preflight/checks/vm_health.py, scripts/premarket_healthcheck.py

config_file_list_parity 34; required_secrets_parity 38; secrets_detection_parity 42; disk_threshold_parity 57; disk_decision_parity 62; ntp_fail_threshold_parity 78; ntp_decision_parity 82; schema_expected_constant_parity 92; schema_decision_boundary 97.

## `tests/unit/test_preflight_render.py`

Names: scripts/preflight/base.py, scripts/preflight/report.py, scripts/preflight/sentinel.py

subject_ready 31; subject_ban_prefix_on_critical_during_ban 36; subject_no_ban_prefix_after_ban_date 42; subject_ban_prefix_for_ready 47; subject_warnings 52; render_html_smoke 58; render_html_severity_color_critical 75; render_html_ready_color 80; render_telegram_escapes_specials 86; render_telegram_counts 92; telegram_includes_skipped_line 97; stat_cards_include_skipped 104; total_equals_sum_of_all_status_buckets 110; render_plaintext_sections 124.

## `tests/unit/test_preflight_scanner.py`

Names: core/config_loader.py, scripts/preflight_scanner_check.py, utils/startup_checks.py

TestParseArgs.defaults 86; custom_config 92; custom_timeout 96; verbose_flag 100; TestAllReachable.exit_0_when_all_reachable 110; ok_message_printed 126; TestOneUnreachable.exit_1_when_any_unreachable 144; failed_scanner_name_in_output 159; TestVerboseFlag.verbose_prints_snippet_section 181; verbose_shows_error_when_unreachable 205; TestTimeoutRespected.custom_timeout_passed_to_check 227; default_timeout_is_10 243; TestMissingConfig.nonexistent_config_dir_exits_1 265; load_all_raises_exits_1 271; TestHttpFetcher.fetcher_returns_status_and_snippet 285; fetcher_returns_none_on_network_error 301; timeout_override_applied 312; TestA4RetryOnTransientFailure.a4_retries_on_network_error_then_succeeds 339; a4_retries_on_5xx_then_succeeds 362; a4_does_not_retry_on_4xx 377; a4_gives_up_after_max_retries_returns_none 394.

## `tests/unit/test_preflight_signals.py`

Names: scripts/preflight/base.py, scripts/preflight/checks/__init__.py, scripts/preflight/checks/engine.py, scripts/preflight/checks/signals.py, scripts/preflight/orchestrator.py

webhook_responsive 22; signals_arrived 43; webhook_backpressure 54; phase_c_composition 65; watch_phase_c_single_sample 70.

## `tests/unit/test_preflight_startup_hook.py`

Names: scripts/preflight/sentinel.py, scripts/preflight/startup_hook.py

outside_window_no_launch 23; phase_a_missed_launches_a_only 30; both_missed_launches_a_and_b 38; already_run_no_launch 45; stale_sentinel_launches 52; holiday_no_launch 59.

## `tests/unit/test_preflight_state_security.py`

Names: config/security.yaml, scripts/preflight/base.py, scripts/preflight/checks/security.py, scripts/preflight/checks/state.py

kill_inactive_pass 46; kill_same_day_critical 51; kill_prior_day_warns 58; open_positions 66; open_orders 73; stuck_exiting 80; needs_tgt_retry 87; security_watcher_fresh_stale_missing 101; copy_protection_state 117; auth_recovery_primed 128; time_lock_window 133.

## `tests/unit/test_price_math.py`

Names: orders/price_math.py

calc_sl_price_long 24; calc_sl_price_short 30; calc_sl_price_accepts_buy_sell_side 36; calc_tgt_price_long_rr2 51; calc_tgt_price_short_rr2 58; calc_tgt_price_matches_order_placer_formula 65; calc_tgt_price_matches_shadow_tracker_formula 77; calc_tgt_price_sl_equals_entry_gives_entry 89; gate_tgt_long_clamped_below_fill_unplaceable 148; gate_tgt_long_clamped_above_fill_placeable 161; gate_tgt_short_clamped_above_fill_unplaceable 173; gate_tgt_short_clamped_below_fill_placeable 185; gate_sl_long_clamped_below_fill_is_benign_placeable 196; gate_sl_long_clamped_at_or_above_fill_unplaceable 209; gate_sl_short_clamped_above_fill_is_benign_placeable 220; gate_sl_short_clamped_at_or_below_fill_unplaceable 231; gate_inside_band_unchanged_placeable 241; gate_no_band_data_passthrough_placeable 252; gate_nonpositive_price_unplaceable 261; gate_zero_entry_fill_fails_open_placeable 270; gate_invalid_leg_raises 280.

## `tests/unit/test_product_resolver.py`

Names: broker/product_resolver.py, core/exceptions.py

resolve_intraday_returns_mis 50; resolve_delivery_returns_cnc 57; resolve_cover_order_returns_co 64; resolve_bracket_order_raises_product_not_supported 75; resolve_unknown_intent_raises_value_error 91; resolve_unknown_broker_raises_product_not_supported 103; intent_for_mis_returns_intraday 121; intent_for_unknown_code_raises_value_error 128; intent_for_unknown_broker_raises_value_error 140; constructor_empty_dict_raises_value_error 155; constructor_non_dict_broker_entry_raises_value_error 166; known_intents_contains_all_four 182; mutating_injected_dict_does_not_affect_resolver 198.

## `tests/unit/test_quality_scorer.py`

Names: screening/quality_scorer.py

import_and_instantiate 63; score_result_is_score_result_instance 68; all_steps_at_one_total_matches_weight_sum 74; score_capped_at_100 82; high_tier_when_score_at_threshold 90; medium_tier_at_threshold 105; medium_tier_between_thresholds 120; low_tier_below_medium_threshold 133; passed_true_when_score_at_min_pass 143; passed_false_when_score_below_min_pass 158; missing_step_contributes_zero_and_appears_in_missing_list 167; all_steps_missing_score_zero_low_not_passed 179; step_scores_populated_for_all_10_steps 189; determinism_same_inputs_same_result 201; score_result_fields_all_populated 211; partial_raw_scores_weighted_correctly 226; min_pass_score_and_tier_thresholds_from_config 236; fix042_proportional_scoring_prevents_false_rejection 249; fix042_multiple_missing_steps_recalculate_denominator 279; fix042_partial_scores_with_missing_steps 296; fix042_all_steps_missing_returns_zero 316.

## `tests/unit/test_ramcoind_dup_exit_fix.py`

Names: core/time_authority.py, tests/unit/test_order_reconciler.py, tests/unit/test_slice1_rr_aftercheck.py

duplicate_sl_cancels_later_keeps_canonical 82; duplicate_tgt_cancels_later 107; co_trade_sl_not_deduped 127; single_sl_single_tgt_no_action 148; terminal_duplicate_not_counted 166; trailed_canonical_sl_kept 184; parity_paper_and_live 200; cancel_safety_never_naked_replaces_sl 216; g5b_skips_when_broker_has_live_sl 275; g5b_settling_window_skips_fresh_fill 290; g5b_recovers_genuinely_unprotected_old_fill 305; g5b_fallback_fill_map_skips 320; g5b_race_parity_paper_and_live 339; system_oversell_detected_and_flattened 358; oversell_not_double_flattened 376; ambiguous_orphan_is_human_with_warning 392; protected_human_position_stays_silent 408; oversell_wrong_side_not_flattened 423; aftercheck_flags_duplicate_sl 445; aftercheck_flags_duplicate_tgt 460; aftercheck_single_legs_ok 477; short_duplicate_sl_deduped 493; short_g5b_skips_when_broker_has_live_sl 510; system_overbuy_on_short_flattened 528.

## `tests/unit/test_rate_limiter.py`

Names: broker/rate_limiter.py, core/exceptions.py

acquire_succeeds_when_bucket_full 63; acquire_n_exceeds_capacity_raises_immediately 73; acquire_blocks_until_refill 90; acquire_raises_when_max_wait_exceeded 104; try_acquire_returns_false_when_insufficient 128; try_acquire_returns_true_and_consumes 139; independent_buckets_drain_order_not_quote 154; refill_rate_one_token_after_expected_duration 171; bucket_caps_at_capacity 186; penalize_freezes_bucket_during_duration 204; penalize_acquire_blocks_for_freeze_duration 218; thread_safety_concurrent_acquires 234; unknown_category_acquire_raises_value_error 268; unknown_category_try_acquire_raises_value_error 280; unknown_category_penalize_raises_value_error 291; broker_rate_limit_error_context_fields 306; thaw_logged_once_after_freeze_expires 330; no_thaw_log_without_prior_freeze 357; fix060_shutdown_event_aborts_acquire 375; fix060_shutdown_event_none_uses_normal_sleep 401; fix060_acquire_aborted_error_has_correct_context 410.

## `tests/unit/test_real_artifact_dir_guard.py`

Names: none

builtins_open_write_into_real_logs_is_blocked 31; the_exception_type_is_ours 37; production_best_effort_writes_stay_best_effort 45; builtins_open_append_into_real_logs_is_blocked 65; path_write_text_into_real_logs_is_blocked 71; the_actual_production_call_site_is_blocked 83; write_into_real_reports_is_blocked 93; nested_write_under_real_reports_is_blocked 98; reads_are_not_blocked 104; writing_elsewhere_is_unaffected 110; opt_in_fixture_restores_the_real_open 119.

## `tests/unit/test_reconciler_co_refusal.py`

Set aside (D-77): test names only.

co_position_is_refused_and_nothing_is_sold 67; co_refusal_escalates_with_a_critical_naming_the_reason 84; a_broken_notifier_does_not_break_the_refusal 104; short_co_row_is_refused_too 116; case_and_whitespace_variants_are_still_refused 129; co_under_no_kill_makes_no_product_decision_at_all 141; mis_still_flattens_and_cnc_still_spares 153; a_co_refusal_on_one_symbol_does_not_silence_another 169; refused_co_stays_visible_to_the_next_cycle 180; a_refusal_is_not_an_orphan_recovery_for_the_closure_classifier 197; the_shared_flatten_vocabulary_was_not_narrowed 213; co_refusal_precedes_the_membership_test 223.

## `tests/unit/test_reconciler_product_filter.py`

Names: core/constants.py, orders/order_reconciler.py, reports/daily_trade_review.py, tests/unit/test_order_reconciler.py

the_refusal_exclusion_is_exactly_co_and_the_set_is_unnarrowed 75; intraday_products_flatten_quietly 85; cnc_is_spared_and_nothing_is_sold 98; short_cnc_row_is_spared_too 111; unknown_product_flattens_with_the_shared_critical_emitter 124 x4; lowercase_cnc_is_still_spared 143; a_broken_emitter_still_leaves_the_flatten_loud 155; no_kill_no_action_for_any_product 171; spared_cnc_stays_visible_to_the_next_cycle 186; sparing_one_symbol_does_not_silence_another 202; a_spare_is_not_an_orphan_recovery_for_the_closure_classifier 217; reconciler_reads_the_one_shared_vocabulary 233; flatten_broker_position_has_exactly_one_caller 242.

## `tests/unit/test_reconstruct_excursions.py`

Names: core/time_authority.py, scripts/reconstruct_excursions.py, tests/unit/test_order_reconciler.py

compute_datetime_safe_long 88; compute_datetime_safe_short_signs 107; compute_old_lexical_would_have_failed 125; outcome_written_and_persists 154; outcome_dry_run_writes_nothing 162; outcome_skipped_null_exit 170; outcome_failed_when_no_candles_and_no_fetcher 181; outcome_skipped_sub_minute_when_candles_present 192; outcome_would_fetch_in_dry_run 207; fetch_if_missing_then_written 219; run_hard_guard_identity 244; run_dry_run_accounting 265; run_is_idempotent 285; select_trades_daily_keys_on_exit_date 295; audit_run_dao_roundtrip 311.

## `tests/unit/test_refresh_instruments.py`

Names: scripts/refresh_instruments.py

load_security_master_loads_eq_symbols 34; load_security_master_count 44; load_security_master_file_not_found 50; load_sector_map_assigns_it 61; load_sector_map_priority_private_bank_over_bank 68; load_sector_map_bank_without_override 74; load_sector_map_missing_files_skipped 80; load_fno_set_basic 90; load_fno_set_missing_file_returns_empty 98; build_kite_lookup_filters_to_nse 108; build_rows_token_from_kite 133; build_rows_missing_from_kite_gets_defaults 141; build_rows_is_fno_flag 150; build_rows_sector_assigned 159; write_csv_creates_file_with_correct_columns 172; main_sanity_check_fails_on_too_few_rows 192; main_dry_run_does_not_write 218.

## `tests/unit/test_refresh_instruments_assert.py`

Names: scripts/refresh_instruments.py

fresh_write_ok 20; fresh_write_missing 25; fresh_write_stale_mtime 30; fresh_write_too_small 38; fresh_write_bad_header 45.

## `tests/unit/test_registry_seed_state_split.py`

Names: config/strategies/gap_fade_long.yaml, config/strategy_direction_registry.yaml, core/__init__.py, core/db_connect.py, core/strategy_direction.py, scripts/strategy_registry_officer.py, scripts/system_manager.py

officer_default_run_does_not_write_into_the_tracked_config_dir 90; state_is_written_to_data_store 108; a_normal_officer_run_leaves_the_deployed_tree_equal_to_head 126; CONTROL_a_genuine_tracked_drift_still_goes_critical 142; CONTROL_an_unrelated_tracked_file_still_violates 165; state_survives_the_deploy_hooks_checkout_f 181; first_run_with_no_state_falls_back_to_the_seed_silently 202; state_takes_precedence_over_the_seed_once_it_exists 226; seed_fallback_is_opt_in_and_absence_is_still_empty 236; officer_still_converges_second_run_is_a_no_change 245; the_tracked_seed_stays_reproducible 260.

## `tests/unit/test_revert_temp_config.py`

Names: config/strategies/gap_fade_long.yaml, config/system_config.yaml, scripts/revert_temp_config.py, utils/startup_checks.py

TestScanTempMarkers.finds_temp_values 81; clean_config 86; missing_file 91; TestApplyReverts.applies_reverts 98; TestMain.dry_run_with_temp 108; dry_run_clean 114; apply_without_confirm 120; TestArgParsing.defaults 126; apply_confirm 131; TestCheckTempConfigValues.detects_temp 142; clean_config 149; empty_dir 155.

## `tests/unit/test_risk_engine.py`

Names: capital/fund_manager.py, capital/position_sizer.py, capital/risk_engine.py, core/state_store.py, core/time_authority.py

all_checks_pass 256; kill_switch_active_rejects 279; kill_switch_none_skips_check 296; sizing_valid_failure 321; capital_insufficient_intraday 339; capital_insufficient_positional 357; open_positions_at_limit 378; open_positions_counts_in_flight 409; fix185_hard_cap_burst_via_reservations 438; fix185_reservations_allow_final_slot 471; daily_trades_at_limit 496; bugb_daily_cap_burst_via_reservations 535; bugb_daily_cap_allows_final_slot 562; bugb_rejected_does_not_burn_daily_quota 587; bugb_restart_floor_via_pending_fill 615; bugb_replay_18jun_overshoot 643; consecutive_losses_at_limit 680; breakeven_not_counted_as_loss 702; zero_pnl_not_counted_as_loss 734; daily_loss_at_limit 754; daily_loss_positive_pnl_not_rejected 771; fix035_daily_loss_includes_unrealized_mtm 786; fix035_daily_loss_unrealized_keeps_under_limit 812; fix035_daily_loss_unrealized_offsets_realized_loss 833; sector_exposure_at_limit 854; sector_exposure_counts_in_flight_and_open 879; sector_cap_observe_mode_logs_would_reject_not_rejects 913; sector_exposure_sums_multi_position_resting_book_by_sector 941; risk_engine_docstring_references_the_real_sector_method 957; sector_exposure_statuses_default_is_byte_identical 969; effective_sector_margin_folds_reserved_not_placed 985; effective_sector_margin_no_double_count_pending_and_reservation 1009; effective_sector_margin_degrades_loudly 1030; duplicate_symbol_open 1057; duplicate_symbol_in_flight 1075; fix019_contrary_position_open_long_send_short 1097; fix019_contrary_position_concurrent_long_short 1122; fix019_same_direction_not_blocked_by_contrary_check 1145; fix019_no_existing_position_approve_normally 1176; check_order_first_failing_wins 1193; short_circuit_checks_run_length 1215; sector_lookup_raises_uses_unknown 1237; snapshot_has_all_nine_fields 1263; no_schism_same_margin_as_sizer 1294; determinism_same_inputs_same_result 1330; b1_shadow_off_enforces_realized_only_but_logs_would_reject 1363; b1_enforce_on_rejects_on_realized_plus_unrealized 1385; b1_enforce_on_but_stale_falls_back_to_realized_only_with_warn 1403; b1_enforce_realized_only_still_rejects_regression 1424.

## `tests/unit/test_s1_market_day_guard.py`

Names: config/cron_registry.yaml, core/time_authority.py, scripts/auto_refresh_token.py, utils/cron_heartbeat.py, utils/holiday_guard.py

auto_refresh_token_RUNS_on_a_normal_trading_day 56; auto_refresh_token_runs_on_a_real_trading_day_via_the_REAL_calendar 64; auto_refresh_token_RUNS_when_the_calendar_is_UNREADABLE 72; auto_refresh_token_is_skipped_ONLY_on_a_real_holiday 87; the_real_calendar_marks_a_listed_holiday_as_non_trading 93; cron_entry_skips_on_holiday_without_calling_main 102; cron_entry_calls_main_on_a_trading_day 113; main_itself_is_NOT_holiday_guarded 124; every_market_day_only_job_is_actually_guarded 139; auto_refresh_token_declares_market_day_intent 183.

## `tests/unit/test_s4_webhook_degrade.py`

Names: alerts/critical.py, main.py

d1_unreachable_webhook_does_not_shut_the_system_down 55; d2_the_degrade_alarms_out_of_band 63; d2_the_alarm_mechanism_actually_produces_a_watcher_readable_sentinel 76; the_two_answers_are_deliberately_opposite 100.

## `tests/unit/test_s5_benign_functional.py`

Names: scripts/cron_officer.py

success_shapes_are_benign 43 x3; empty_no_data_is_benign 47; skipped_is_benign 54; benign_check_is_case_insensitive_via_upper 59; real_gaps_are_still_flagged 69 x4; the_benign_set_is_exactly_what_was_settled 78; every_emitted_functional_status_is_classified 89.

## `tests/unit/test_scheduled_kill_severity.py`

Names: capital/kill_switch.py, core/events.py, core/state_store.py

scheduled_kill_routes_at_warning_not_critical 96; parity_paper_mode_scheduled_kill_routes_the_same 109; emergency_kill_still_routes_at_critical 123; no_real_emergency_reason_can_equal_a_scheduled_literal 139; the_scheduled_set_is_exactly_the_two_timer_driven_reasons 148; scheduled_kill_is_still_alerted_not_suppressed 161; kill_mechanics_are_untouched_by_the_severity_branch 178; notifier_failure_still_never_crashes_the_kill 193.

## `tests/unit/test_scheduled_report_severity.py`

Names: alerts/critical.py, alerts/telegram_notifier.py, config/cron_registry.yaml, scripts/alert_watcher.py, scripts/system_manager.py

clean_eod_declares_info_and_emails_as_info 69; a_violation_eod_still_emails_as_critical 83; the_severity_is_chosen_by_content_not_by_schedule 94; build_email_infers_critical_when_severity_is_absent 104; dropping_the_context_turns_the_clean_eod_into_a_critical_email 115; the_eod_run_is_provable_without_reading_the_email 129.

## `tests/unit/test_schema_version_failfast.py`

Names: core/state_store.py

newer_db_fails_fast_without_downgrade 68; older_db_still_migrates_up 85; equal_version_boots_and_creates_trigger 101.

## `tests/unit/test_secondary_screener.py`

Names: core/state_store.py, core/time_authority.py, screening/quality_scorer.py, screening/secondary_screener.py, screening/step_executor.py, strategies/loader.py

import_and_instantiate 129; screen_returns_screening_result 134; screening_result_fields_populated 145; all_steps_pass_returns_passed 165; volume_surge_fail_gives_rejected_status 186; long_ltp_below_vwap_rejects_vwap_step 202; short_ltp_above_vwap_rejects_vwap_step 215; circuit_hit_gives_zero_circuit_check 226; score_below_global_min_pass_rejected 240; score_below_strategy_min_score_override_rejected 268; strategy_min_score_zero_uses_global_min_pass 291; signal_age_over_90s_rejected_signal_age 313; quote_fn_raises_returns_skipped_quote_unavailable 331; no_quote_available_is_info_skip_not_error 346; market_data_provided_quote_fn_not_called 359; step_executor_exception_returns_rejected_step_error 373; p18_state_store_update_signal_status_called 399; p18_screener_results_row_written 415; p18_state_store_write_failure_still_returns_result 434; market_data_snapshot_captured_in_result 453; direction_propagated_to_steps 467; strategy_thresholds_override_defaults 497; same_inputs_twice_same_result 519; all_15_strategies_screen_without_error 548.

## `tests/unit/test_secret_scan.py`

Names: deploy/hooks/secret_scan.py, main.py

telegram_bot_token_blocked 37; webhook_hex64_secret_blocked 42; totp_base32_seed_blocked 47; api_secret_assignment_blocked 52; real_dotenv_file_blocked 57; env_example_nonplaceholder_credential_blocked 62; placeholder_env_example_passes 69; env_example_nonsecret_default_allowed 81; env_var_reference_not_flagged 86; normal_code_not_flagged 92; placeholder_values_allowed 101; xlsx_credentials_secret_cells_blocked 120; xlsx_bot_token_cell_blocked 130; xlsx_clean_workbook_passes 136; xlsx_unparseable_fails_closed 146.

## `tests/unit/test_security_monitor.py`

Names: alerts/telegram_notifier.py, config/security.yaml, config/system_config.yaml, scripts/security_monitor.py

sha256_file_and_missing 39; parse_line_ts 49; scan_authlog_window_and_counts 56; authkeys_no_change_no_finding 85; authkeys_change_is_critical 95; authkeys_missing_is_critical 107; authkeys_unexpected_flagged_vs_single_baseline 115; authkeys_ok_when_fp_matches_single_baseline 123; authkeys_list_baseline_accepts_multiple_and_flags_new 131; apply_operator_ssh_baseline_overlays_and_replaces 140; apply_operator_ssh_baseline_absent_is_noop 152; new_ip_baseline_then_alert 162; failed_spike_threshold 177; sudo_whitelist 185; sudo_alert_disabled 193; watched_file_change 198; watched_file_skips_authorized_keys 210; dedup_cooldown 223; config_defaults_when_missing 237; config_loads_real_file 244; config_loads_copy_protection_block 251; copy_switch_seeds_silently_then_alerts_on_disable 259; copy_switch_reenable_is_info 273; parse_ausearch_execve 298; parse_ausearch_execve_four_digit_year 310; is_outbound_copy 326 x7; recent_allowed_copy_times 330; copy_bypass_flags_unauthorized_outbound 344; copy_bypass_silent_when_authorized 355; copy_bypass_ignores_inbound_sink 369; active_token_windows 378; copy_bypass_silent_within_token_window 394; send_no_double_sentinel_when_telegram_wrote_it 417; send_writes_sentinel_when_telegram_unavailable 430; send_writes_sentinel_when_telegram_disabled 438; maybe_copy_audit_persists_only_copy_events 453.

## `tests/unit/test_security_monitor_realert.py`

Names: config/security.yaml, scripts/security_monitor.py

first_report_is_verbatim_and_full_severity 62; within_the_first_cooldown_nothing_is_emitted 74; repeat_of_an_unchanged_condition_is_never_critical 82; repeat_says_it_is_a_repeat_and_where_the_live_status_lives 97; repeat_interval_widens_along_the_ladder 110; nine_days_of_the_ssh_condition_costs_one_critical_not_thirty_seven 134; a_condition_that_cleared_and_returned_alerts_immediately_at_full_severity 154; a_one_pass_flicker_is_persistence_not_recurrence 171; a_monitoring_gap_is_treated_as_a_clear 185; a_changed_condition_gets_a_new_identity_and_full_severity 201; every_live_finding_key_carries_its_identity 214; persistent_conditions_are_published_in_state 227; last_run_status_names_the_persistent_conditions 237; last_run_status_still_works_without_the_new_argument 252; a_legacy_flat_ledger_is_read_without_losing_an_alert 262; a_legacy_entry_that_never_fires_again_is_converted_not_dropped 274; the_ledger_is_bounded 283; a_long_cleared_condition_is_pruned 294; the_ladder_and_gap_are_config_tunable_without_a_code_change 303; a_config_supplied_ladder_actually_reaches_the_behaviour 310; a_config_supplied_presence_gap_actually_reaches_the_behaviour 322; parity_the_security_watcher_has_no_paper_live_mode 333.

## `tests/unit/test_sentinel_isolation.py`

Names: alerts/critical.py

default_dir_write_does_not_touch_real_data_store 23; explicit_real_dir_write_is_redirected 34; explicit_tmp_dir_passes_through 43.

## `tests/unit/test_sentinel_retention_scope.py`

Names: config/cron_registry.yaml

sentinel_retention_deletes_only_delivered_sentinels 48; sentinel_retention_never_deletes_flag_sentinels 57; registry_prose_still_records_the_constraint 71.

## `tests/unit/test_service_window_config.py`

Names: config/cron_registry.yaml, config/system_config.yaml, core/config_loader.py, core/cron_registry.py, main.py

default_is_1600_so_each_deploy_half_is_independently_safe 51; configured_value_is_read_not_the_old_constant 59; self_exit_honours_the_configured_value 66; deployed_value_is_1735 82; below_market_close_is_rejected 91; at_or_past_the_max_is_rejected 97; the_rejection_reason_reaches_the_boot_log 106; config_error_detail_never_raises 134; rejection_happens_in_the_schema_before_any_io 140; values_inside_the_range_are_accepted 151 x4; max_is_before_the_forward_shadow_job 157; start_cutoff_dominates_every_legal_stop_time 182; a_start_inside_the_widened_guard_is_permitted 193; fix189_incidents_are_still_refused 199; boot_banner_states_the_configured_window 209; shutdown_decision_is_mode_agnostic 219 x2; window_end_is_required_not_defaulted 232.

## `tests/unit/test_shadow_tracker.py`

Names: core/events.py, core/state_store.py, core/time_authority.py, orders/shadow_tracker.py

position_closed_creates_inning_1 215; position_closed_trade_not_found_logs_error 247; position_closed_disabled_no_op 269; cascade_tgt_starts_inning_2 297; cascade_sl_starts_inning_2 326; cascade_inning_3_started_after_inning_2_sl 352; cascade_stops_at_max_innings 390; cascade_eod_exit_no_inning_2 429; cascade_market_closed_no_inning_2 454; hit_long_sl 494; hit_long_tgt 502; hit_long_between_no_hit 510; hit_short_sl 519; hit_short_tgt 527; hit_short_between_no_hit 535; inning2_fixed_pct_long 548; inning2_fixed_pct_short 581; inning2_risk_reward_tgt 613; insert_inning_stores_all_fields 651; update_inning_close_populates_fields 687; get_innings_for_trade_order 723; get_innings_for_date_filters 744; pnl_long_profit 779; pnl_long_loss 787; pnl_short_profit 795; pnl_short_loss 803; eod_closes_active_innings 815; eod_no_new_innings_after_fire 851; eod_disabled_no_op 885; fix023_eod_closes_three_active_innings 897; alerts_on_inning_close 956; no_alerts_when_disabled 985; alert_contains_symbol_and_pnl 1009; on_tick_resolves_symbol_and_checks_innings 1045; on_tick_unknown_token_no_crash 1079; on_tick_no_cache_no_crash 1092; is_real_flags 1107; concurrent_position_closed_and_tick 1140; concurrent_ticks_two_threads 1186; bl13_eod_fires_once_on_first_event 1227; bl13_second_event_same_day_is_noop 1243; bl13_new_day_event_processes_normally 1271; bl13_mark_persists_across_restart 1297; bl13_post_eod_restart_blocks_cascade 1317; bl13_no_log_row_startup_leaves_eod_fired_false 1342; bl13_guard_uses_ist_date 1353; bl13_log_row_query_failure_degrades_gracefully 1366; b5_is_tracking_true_when_simulated_inning_active 1403; b5_is_tracking_false_when_disabled 1430; bl13_idempotency_guard_works_without_startup_restore 1444; parse_ts_empty_string_returns_naive 1477; parse_ts_aware_input_returns_naive 1485; position_closed_null_exit_time_no_crash 1493.

## `tests/unit/test_signal_alert_capital_vocabulary.py`

Names: signals/signal_processor.py

percentage_is_the_sl_distance_not_a_fraction_of_capital 74; percentage_is_invariant_to_quantity 81; the_percentage_is_never_a_bare_number_beside_the_word_risk 95; risk_rupees_is_the_account_money_at_risk 109; exposure_is_rendered_and_is_the_position_notional 115; exposure_and_risk_are_different_numbers_and_both_appear 121; short_trade_percentage_is_positive_and_wording_is_direction_neutral 130; the_misleading_identifier_is_gone_from_the_source 140.

## `tests/unit/test_signal_processor.py`

Names: capital/risk_engine.py, core/exceptions.py, core/logger.py, core/state_store.py, core/time_authority.py, screening/entry_gate.py, screening/retest_monitor.py, signals/signal_processor.py, strategies/schema.py

start_launches_dispatcher_and_workers 458; stop_drains_within_5s 469; is_running_before_start 482; full_pipeline_queued_to_processed 493; full_pipeline_no_placer_processed_no_placer 512; kill_switch_active_rejects 544; outside_entry_window_rejects 558; expired_signal_rejects 572; unknown_strategy_rejects 585; unknown_strategy_name_rejects 599; sizer_failure_rejects 614; risk_engine_rejection 632; reserve_failure_rejects 651; order_placer_raises_placement_failed 668; unexpected_exception_placement_failed 687; screener_rejects_signal 714; screener_skipped_logs_warning 744; screener_passed_uses_tier_for_sizing 774; screener_passes_direction_from_strategy 793; no_double_write_screener_rejected 811; in_flight_released_on_screener_skipped 832; in_flight_released_on_screener_rejected 853; in_flight_released_on_rejection 878; in_flight_released_on_success 897; in_flight_released_on_placer_exception 917; derive_prices_market_entry_long 941; derive_prices_limit_entry_long 951; derive_prices_limit_entry_short 961; derive_prices_sl_long 971; derive_prices_sl_short 980; derive_prices_atr_fallback_warns 989; e1_atr_fallback_with_zero_sl_pct_rejects 1000; e1_fixed_pct_with_zero_sl_pct_rejects 1027; e1_negative_sl_pct_also_rejected 1048; derive_prices_sl_min_pct_enforced 1067; derive_prices_sl_max_pct_enforced 1082; derive_target_fixed_pct_long 1101; derive_target_fixed_pct_short 1110; derive_target_risk_reward_long 1119; derive_target_risk_reward_short 1129; derive_target_atr_fallback 1139; atr_fallback_mode_halt_sl_raises_pipeline_reject 1151; atr_fallback_mode_halt_tgt_raises_pipeline_reject 1167; atr_fallback_mode_warn_still_falls_back 1183; derive_target_rejects_zero_distance 1195; derive_target_rejects_target_below_min_pct 1212; derive_target_unknown_method_raises_pipeline_reject 1228; avg_pipeline_ms_includes_rejections 1242; positional_tgt_not_equal_entry_price 1256; tgt_price_passed_to_order_placer 1294; 5_workers_process_5_signals_concurrently 1325; portfolio_lock_serialises_approve_and_reserve 1359; 100_signals_complete_in_reasonable_time 1408; fix018_toctou_only_one_approved_with_concurrent_signals 1427; fix018_in_flight_counter_decrements_on_exception 1557; stats_returns_valid_dict 1652; stats_correct_after_run 1670; stats_screener_rejected_counted 1713; signal_status_updated_at_each_step 1736; broker_error_in_sizer_calls_record_failure 1771; broker_error_in_risk_calls_record_failure 1788; concurrent_shutdown_cleans_up 1809; derive_prices_negative_entry_raises 1839; continue_from_gate_uses_side_not_direction 1856; continue_from_gate_short_converts_to_sell 1918; b5_shadow_inning_active_rejects_signal 1997; b5_no_shadow_inning_proceeds 2010; b5_no_shadow_tracker_wired_proceeds 2030; b5_is_tracking_raises_fails_closed 2047; ms5_continue_from_gate_rejects_shadow_inning 2080; ms5_continue_from_retest_rejects_shadow_inning 2106; fix007_rate_limiter_exhausted_requeues_signal 2144; fix007_rate_limiter_permitted_proceeds_normally 2177; fix007_no_rate_limiter_proceeds_normally 2197; fix048_queue_full_abandons_signal 2213; a2_timeout_no_requeue_keeps_reservation_marks_unknown 2301; a2_ratelimit_still_requeued_regression 2324; a2_timeout_no_duplicate_even_with_throttle_disabled 2347; a2_timeout_parity_paper_and_live 2369.

## `tests/unit/test_signal_status_classification.py`

Set aside (D-77): test names only.

TestTheOriginalDefect.the_real_concentration_reason_contains_the_word_that_caused_the_bug 39; a_concentration_rejection_is_not_counted_as_capital 47; a_genuine_capital_rejection_is_counted_as_capital 52; the_old_substring_logic_would_have_failed_this_test 57; TestRiskEngineSizingValidNotASizerConstraint.the_prefix_genuinely_collides 75; risk_engine_sizing_valid_is_not_a_sizer_rejection 83; real_sizer_rejections_are_still_classified 88; it_is_still_a_rejection_just_not_a_sizer_one 96; TestFamilyGrouping.per_score_statuses_collapse_to_one_family 107; unrelated_statuses_are_not_collapsed 111; grouping_the_real_reason_strings_fragments_but_status_does_not 117; TestSilentDeadAndDedup.terminal_non_rejected_statuses_are_not_silently_dead 140; a_genuinely_unmapped_status_is_silent 147; dedup_duplicate_is_distinguished_from_duplicate_symbol_rejection 153; TestOneImplementation.daily_trade_review_delegates_to_the_shared_module 165; TestNoReintroduction.no_substring_classification_on_rejection_reason_in_reports 182; the_guard_would_catch_the_original_line 204.

## `tests/unit/test_slice1_rr_aftercheck.py`

Names: broker/cost_calculator.py, broker/order_monitor.py, core/events.py, core/state_store.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py, orders/order_protocol_co.py, orders/order_protocol_limit.py, tests/unit/test_order_placer.py

TestFillTimeRR.fill_time_uses_strategy_rr_not_hardcoded_2 132; fill_time_rr_15_gap_fade 142; fill_time_rr_with_slippage_uses_real_risk 150; missing_stored_rr_falls_back_to_default 160; resolve_fill_rr_warns_on_fallback 169; stored_rr_matches_placement_rr 183; co_tgt_honors_strategy_rr 199; paper_and_live_same_rr_path 209; TestExitsAfterCheck.exits_verified_ok_when_prices_match 245; missing_sl_raises_critical 258; wrong_sl_price_raises_critical 277; missing_tgt_warn_not_critical 297; exit_qty_mismatch_flagged 318; after_check_runs_in_paper_mode 338; co_after_check_skips_sl 349; clamp_explained_tgt_verified_ok 372; clamp_explained_sl_verified_ok 395; clamp_flag_set_but_placed_not_band_still_flags 415; real_tgt_mismatch_without_clamp_still_warns 438; missing_sl_still_critical_even_when_tgt_clamped 456; pacedigitk_shaped_flips_0_to_1 475; clamp_aware_logic_parity_paper_and_live 497; clamped_tgt_end_to_end_verifies_ok 558; v34_to_v35_columns_added 598.

## `tests/unit/test_slice2_strategy_control.py`

Names: broker/product_resolver.py, config/strategies/gap_go_long.yaml, core/config_loader.py, core/exceptions.py, scripts/strategy_status.py, strategies/control.py, strategies/loader.py, strategies/schema.py, tests/unit/test_signal_processor.py

TestResolverTruthTable.intraday_master_intraday_intent_enabled_will_trade 36; intraday_master_delivery_intent_wont_trade 40; delivery_master_delivery_intent_will_trade 44; both_master_either_intent_will_trade 48; disabled_wont_trade_any_master 52; force_intraday_only_plus_raw_delivery_wont_trade 57; force_intraday_only_plus_intraday_enabled_will_trade 63; enabled_switch_actually_blocks 67; TestSchemaConfig.enabled_defaults_true_when_absent 77; all_15_yamls_load_with_enabled 86; trade_type_default_intraday 97; trade_type_validator_rejects_invalid 135; build1_force_intraday_delivery_blocks_startup 149; TestProductWiring.delivery_intent_resolves_to_cnc 174; invariant_default_state_never_places_cnc 180; TestDefaultStateRegression.default_intraday_12_will_3_wont 212; delivery_mode_3_will_12_wont 219; both_mode_15_will_0_wont 224; TestStatusTable.table_verdicts_equal_gate 239; type_column_shows_true_intent 250; will_trade_sorted_first 260; footnote_flags_delivery_dormant 267; malformed_yaml_becomes_config_error_row 275; compact_lists_split_correctly 283; disabled_strategy_shows_wont_trade 289; TestGate.disabled_strategy_rejected_at_process_one 324; master_intraday_blocks_delivery_at_process_one 333; enabled_intraday_not_rejected_by_control_gate 347; continue_from_gate_rejects_disabled 358; continue_from_gate_timeout_keeps_reservation 372; parity_gate_identical_paper_and_live 405; TestCncPaperPlacement.delivery_resolver_to_cnc_paper_place 420.

## `tests/unit/test_slippage_control.py`

Names: core/config_loader.py, orders/order_placer.py, orders/price_math.py

tier_lookup_boundary_exclusive 33; sl_fraction_basic 41; sl_fraction_absolute_cap_bites 47; sl_fraction_hard_ceiling_always 53; sl_fraction_no_sl_falls_back_to_cap 59; flat_tiers_mode 64; pct_mode 70; ex1_vwap_200_tight 77; ex2_theleela_aborts 84; ex3_gap_fade_500 91; ex4_backstop_catches_wide_sl_high_price 98; ex5_chemplasts_aborts 104; lloydsengg_aborts_under_sl_fraction 110; flat_tiers_also_pct_belt 121; config_loads_slippage_control 127; config_rejects_bad_mode 136; resolve_ex1_symbol_wins_over_everything 168; resolve_ex2_strategy_beats_band_and_global 175; resolve_ex3_band_wins_when_no_symbol_or_strategy 181; resolve_ex4_global_when_nothing_more_specific 187; resolve_ex5_symbol_beats_strategy 193; resolve_no_overrides_is_global 199; resolve_disabled_overrides_ignored 204; resolve_band_none_falls_through 209; fraction_override_changes_tolerance 219; fraction_override_tightens_abort_decision 227; fraction_override_ignored_for_flat_tiers 234; validate_extreme_fraction_warned 244; validate_unknown_symbol_warned 251; validate_unknown_strategy_warned 258; validate_clean_config_no_warnings 264; validate_disabled_overrides_no_warnings 270; config_loads_overrides_block 277; config_overrides_reject_out_of_range_fraction 285.

## `tests/unit/test_slippage_engine.py`

Names: broker/slippage_engine.py, core/config_loader.py, core/instrument_cache.py

tier_for_fno_returns_liquid 59; tier_for_non_fno_returns_mid 67; tier_for_unknown_falls_back_to_default 74; apply_buy_adds_slippage 85; apply_sell_subtracts_slippage 94; apply_mid_tier_uses_15bps 102; apply_unknown_symbol_uses_default_tier 110; apply_buy_rounds_up_to_tick 123; apply_sell_rounds_down_to_tick 135; apply_zero_price_is_passthrough 148; apply_negative_price_is_passthrough 156; apply_invalid_side_raises 163; apply_side_case_insensitive 171; ctor_rejects_default_tier_not_in_tiers 179; pure_idempotent 190; fix014_round_up_tick_001 202; fix014_round_up_tick_005 211; fix014_round_up_tick_025 220; fix014_round_down_tick_001 229; fix014_round_down_tick_005 238; fix014_round_down_tick_025 247; fix014_round_up_negative_price 256; fix014_round_down_negative_price 265; fix050_sub_tick_guard_skips_rounding 276; fix050_normal_delta_applies_rounding 304.

## `tests/unit/test_slippage_recorder.py`

Names: core/events.py, core/state_store.py, orders/slippage_recorder.py

adverse_entry_slip 23; adverse_sl_and_favorable_tgt 30; rr_damage_ramas_example 39; rr_damage_tgt_reduces 43; rr_damage_none_or_missing_legs 47; price_band 58 x8; price_band_empty_or_unmatched 62; build_row_theleela_like 68; recorder_subscribes_and_records_order_fill 163; oel_parent_trade_id_resolves_so_exec_log_joins_to_trades 173; oel_exit_leg_is_not_relabelled_entry 191; oel_unresolvable_order_is_unknown_not_entry 203; oel_event_trade_id_wins_over_orders_row 214; oel_is_partial_reflects_real_requested_qty 224; recorder_copies_tolerance_source_to_oel 235; recorder_position_closed_rollup 250; recorder_never_raises_on_store_failure 265; schema_v31_tables_and_version 281.

## `tests/unit/test_smart_tgt_manager.py`

Names: data/candle_store.py, orders/smart_tgt_manager.py

register_trade_adds_to_tracked_and_db 281; register_trade_duplicate_raises 293; unregister_trade_removes_from_tracked_and_db 309; unregister_unknown_returns_false 322; register_when_disabled_is_noop 331; long_price_below_trigger_no_modify 345; long_price_crosses_trigger_one_step 357; long_price_multiple_steps 376; long_price_retraces_sl_not_lowered 394; long_current_sl_same_as_target_no_modify 412; long_best_price_initialized_on_first_candle 428; short_price_falls_trigger_pct_trail_fires 449; short_sl_never_raised 479; success_updates_tracked_and_db 513; failure_does_not_update_tracked_or_db 530; three_consecutive_failures_fires_critical 547; success_resets_failure_counter 571; failure_trade_a_does_not_affect_trade_b 589; candle_callback_filters_by_token 632; candle_no_tracked_trade_for_symbol_is_noop 644; multiple_trades_same_symbol_all_processed 655; candle_unrelated_symbol_no_modify 677; reconnect_discards_best_price_and_recomputes 692; reconnect_fires_trail_once_if_price_advanced 713; reconnect_no_price_advance_no_modify 726; reconnect_multiple_trades_correct_recompute 739; reconnect_logs_warning 766; start_reads_smart_tgt_state_rows 799; start_repopulates_tracked_with_correct_values 814; startup_ltp_check_favorable_side_resumes 832; startup_ltp_check_wrong_side_fires_critical 853; startup_no_quote_fn_skips_ltp_check 884; co_lookup_returns_co_row 903; co_lookup_non_co_entry_not_returned 914; co_lookup_absent_trade_returns_none 922; concurrent_register_and_candle_no_races 934; concurrent_candle_and_reconnect_serialized 968; enabled_false_register_is_noop 1006; enabled_false_candle_callback_is_noop 1016; runtime_disable_stops_processing 1026; no_co_order_id_logs_error_no_crash 1049; trail_at_exact_boundary_no_redundant_modify 1061; multiple_candles_in_succession_counter_updates 1080; fix020_synthetic_candles_processed_normally 1102; start_registers_callback_exactly_once 1133; stop_unregisters_and_clears_tracked 1146; restart_after_stop_repopulates_tracked 1162; b4_async_modify_eventually_calls_broker 1205; b4_coalesce_newest_target_wins 1220; b4_executor_failure_is_swallowed_after_shutdown 1252; b4_drain_with_empty_pending_is_noop 1274; b4_stop_drains_inflight_before_shutdown 1288; d1_rate_limiter_acquired_before_modify 1356; d1_rate_limiter_acquire_raises_skips_modify 1374; d1_no_rate_limiter_keeps_legacy_behavior 1397; d1_acquire_called_per_modify_across_multiple_steps 1410; fix026_volume_zero_no_division_error 1436; fix026_volume_dependent_trails_false_skips_volume_logic 1482; fix026_volume_nonzero_with_flag_true_enters_placeholder 1522; fix044_long_rounds_down_to_tick 1584; fix044_short_rounds_up_to_tick 1622; fix044_tick_025_rounding 1659; fix044_tick_unavailable_fallback_with_warning 1692; fix045_terminal_error_unregisters_trade 1733; fix045_transient_error_retries_normally 1774; fix045_unregistered_trade_no_further_modifies 1819.

## `tests/unit/test_sr_anchors.py`

Names: core/config_loader.py, sr_detector/__init__.py, sr_detector/models.py, sr_detector/zone_builder.py

intraday_anchors_orb_window_and_vwap 52; intraday_anchors_orb_window_is_config_param 65; intraday_anchors_excludes_other_dates_and_preopen 79; intraday_anchors_insufficient_data_none 89; intraday_anchors_determinism 96; round_number_levels_straddle_price 105; build_anchor_payload_merges_prior_day_and_intraday 111; build_swings_payload_labels_primary_and_major 133; detector_default_off_is_byte_identical_evidence 212; detector_on_enriches_evidence_with_anchors_swings_confidence 221; detector_analysis_object_carries_confidence_class_default_anchor_only 235; detector_on_without_session_bounds_skips_vwap_orb 244.

## `tests/unit/test_sr_detector_backfill.py`

Names: scripts/sr_detector_backfill.py, tests/unit/test_order_reconciler.py

backfill_fills_closed_winner 65; backfill_marks_loser 81; backfill_skips_open_trade_for_later 90; backfill_no_trade_is_terminal 100; backfill_failed_trade_is_no_fill 109; backfill_is_idempotent 118.

## `tests/unit/test_sr_detector_fetch.py`

Names: main.py, sr_detector/fetch.py, sr_detector/models.py

closure_paces_via_rate_limiter_then_calls_kite 54; closure_failsafe_when_no_kite 64; fetcher_returns_candles_and_caches 72; fetcher_failsafe_on_fetch_error 90; fetcher_failsafe_on_token_lookup_error 99; fetcher_empty_result_omits_interval 105.

## `tests/unit/test_sr_detector_observer.py`

Names: core/config_loader.py, signals/signal_processor.py, sr_detector/__init__.py, sr_detector/models.py, tests/unit/test_order_reconciler.py

observe_returns_immediately_while_worker_blocks 88; failing_fetch_writes_fetch_failed_row_and_never_raises 114; observe_never_raises_even_if_store_write_fails 125; dormant_when_disabled 136; parity_mode_only_tags_the_row 147; real_store_has_sr_table_and_write_roundtrips 173; seam_noop_when_detector_none 208; seam_builds_candidate_with_mode_and_score 216; seam_gate_path_score_none 235.

## `tests/unit/test_sr_detector_units.py`

Names: core/config_loader.py, sr_detector/confluence.py, sr_detector/flags.py, sr_detector/models.py, sr_detector/pivots.py, sr_detector/zones.py

swing_high_and_low_pivots 32; flat_plateau_does_not_mark_every_bar 43; too_few_bars_no_pivots 48; nearby_pivots_cluster_into_one_band_with_touch_count 55; volume_profile_finds_high_volume_node 70; two_methods_two_timeframes_is_high_with_evidence 83; lone_weak_pivot_is_low 98; single_tf_multi_touch_is_medium_not_high 104; prior_day_level_adds_a_vote 111; long_entry_into_high_resistance_flags_and_proposes_retest 131; clean_breakout_with_room_no_flag 138; low_confidence_structure_flag 149; no_clear_structure_when_no_zones 156; no_volume_confirmation_on_low_volume_breakout 161; weak_breakout_targets_broken_zone_even_with_higher_zone 169; short_selling_into_support_mirror 182; config_default_off_and_validates_timeframes 191.

## `tests/unit/test_sr_level_export.py`

Names: scripts/sr_level_export.py, sr_detector/models.py

flatten_analysis_emits_anchor_and_swing_rows 40; flatten_analysis_omits_absent_intraday_anchors 55; rows_to_csv_header_and_rowcount 67; export_levels_injected_analyze_fn 75.

## `tests/unit/test_sr_v2_continue.py`

Names: core/exceptions.py, screening/retest_monitor.py, signals/signal_processor.py

confirm_reserves_and_places_market_with_structure_sl 150; short_confirm_reserves_and_places_market_with_structure_sl_above 164; short_bad_structure_when_entry_above_sl_releases_nothing 182; retest_timeout_keeps_reservation_and_marks_unknown 203; reject_after_reserve_releases_capital 217; reject_before_reserve_holds_no_capital 226; dormant_seam_helpers_are_noops 236.

## `tests/unit/test_sr_v2_divert.py`

Names: core/config_loader.py, screening/retest_monitor.py, sr_detector/models.py, sr_detector/zone_cache.py

in_zone_high_long_diverts 69; out_of_zone_falls_through 81; cache_miss_falls_through 87; flag_off_never_diverts 92; long_with_only_support_zone_falls_through 99; medium_confidence_does_not_divert 106; unknown_side_falls_through 112; duplicate_symbol_is_dropped_not_double_parked 118; in_zone_high_short_diverts 129; short_out_of_zone_falls_through 148; short_cache_miss_falls_through 154; short_flag_off_never_diverts 159; short_with_only_resistance_zone_falls_through 165; short_medium_confidence_does_not_divert 172; short_duplicate_symbol_is_dropped_not_double_parked 178; ms6_post_register_exception_does_not_fall_through 199; ms6_dedup_status_failure_does_not_fall_through 212; ms6_concurrent_diverts_never_fall_through 226.

## `tests/unit/test_sr_v2_market_path.py`

Names: broker/zerodha_adapter.py, core/events.py, core/time_authority.py, orders/order_protocol_limit.py, tests/unit/test_zerodha_adapter.py

default_is_limit_unchanged 40; market_route_threads_through_with_zero_price 49; market_route_short_threads_through_with_zero_price 58; paper_market_fills_at_ltp 87; paper_market_short_fills_at_ltp 106.

## `tests/unit/test_sr_v2_monitor.py`

Names: screening/retest_monitor.py, sr_detector/retest_confirm.py, tests/unit/test_order_reconciler.py

schema_v38_table_exists 98; dao_insert_get_release 106; poll_confirms_and_resumes 123; poll_rejects_on_break_down 136; short_poll_confirms_and_resumes 149; short_poll_rejects_on_reclaim_up 162; in_progress_persists_state 175; rehydrate_from_retest_state 188; clear_all_for_eod 197.

## `tests/unit/test_sr_v2_retest_confirm.py`

Names: sr_detector/retest_confirm.py

empty_candles_stays_wait_breakout 39; breakout_advances_to_wait_retest 43; breakout_then_touch_advances_to_wait_confirm 47; full_path_reclaim_strong_close_confirms 53; weak_reclaim_does_not_confirm 64; timeout_rejects_regardless_of_candles 74; break_down_rejects 79; break_down_after_breakout_still_rejects 85; breakout_margin_requires_clearing_above 91; idempotent_replay_same_result 100; short_empty_candles_stays_wait_breakout 107; short_breakdown_advances_to_wait_retest 111; short_breakdown_then_touch_advances_to_wait_confirm 116; short_full_path_rejection_strong_close_confirms 122; short_weak_rejection_does_not_confirm 133; short_timeout_rejects_regardless_of_candles 143; short_reclaim_up_rejects 148; short_reclaim_up_after_breakdown_still_rejects 154; short_breakdown_margin_requires_clearing_below 160; short_idempotent_replay_same_result 169.

## `tests/unit/test_sr_v2_zone_cache.py`

Names: core/config_loader.py, sr_detector/models.py, sr_detector/zone_builder.py, sr_detector/zone_cache.py, sr_detector/zone_warmer.py

put_then_get_returns_zoneset 31; miss_returns_none 38; expiry_is_a_miss 43; symbols_due_for_rewarm 51; warm_caches_resistance_and_support 98; warm_fetch_miss_leaves_cache_untouched 107; enqueue_dedups 113.

## `tests/unit/test_startup_checks.py`

Names: config/broker_costs.yaml, config/broker_limits.yaml, config/chartink_scanners.yaml, config/scan_webhook_map.yaml, config/scoring_weights.yaml, config/slippage_model.yaml, config/system_config.yaml, core/exceptions.py, core/state_store.py, utils/startup_checks.py

detect_cold_no_session_row 238; detect_cold_previous_day 254; detect_halt_hard_kill 270; detect_halt_soft_kill_same_day 291; detect_warm_soft_kill_previous_day_with_shutdown 311; detect_warm_shutdown_found 332; detect_crash_no_shutdown 350; startup_check_failed_inherits_from_trading_system_error 366; scenario_result_fields_populated 379; clock_skew_within_tolerance_passes 402; clock_skew_too_large_fails 416; clock_skew_broker_error_fails 431; clock_skew_naive_broker_timestamp 445; clock_skew_tolerance_sec_reflected_in_result 461; config_hash_first_run_no_previous 480; config_hash_matches_no_change 496; config_hash_differs_changed_files 517; scanner_all_reachable 544; scanner_one_404_unreachable 559; scanner_timeout_error 585; scanner_empty_map 598; scanner_returns_results_for_each 611; fixd_first_none_logs_warning 629; fixd_second_none_logs_debug 651; fixd_delay_applied_before_check_loop 683; fixd_non_none_status_always_logs_warning 706; webhook_reachable_200 735; webhook_connection_refused 746; webhook_returns_body 757; webhook_401_is_reachable 768; webhook_still_unreachable_on_server_error 789; config_files_all_present 840; config_files_missing_one 851; config_files_multiple_missing 863; market_holiday_saturday 883; market_holiday_configured_date 896; market_holiday_regular_weekday 908; secrets_all_present 924; secrets_missing_one 939; secrets_multiple_missing 952; run_all_ok_all_pass 1009; run_all_missing_config_file_blocks 1025; run_all_missing_secret_blocks 1043; run_all_clock_skew_blocks 1061; run_all_config_hash_changed_warns_not_blocks 1078; run_all_scanner_unreachable_warns_not_blocks 1104; run_all_halt_scenario_blocks 1142; run_all_report_contains_all_sub_results 1165; run_all_market_holiday_warns 1185; run_all_cold_skips_scanner_check 1205; check_instrument_cache_size_passes_at_threshold 1233; check_instrument_cache_size_fails_below_threshold 1243; check_instrument_cache_size_none_returns_false 1253; check_instrument_cache_size_custom_min_rows 1263; run_all_blocks_if_instrument_cache_too_small 1274; run_all_passes_with_healthy_instrument_cache 1292; run_all_skips_instrument_cache_when_none 1310; f1_ef7_startup_check_fires_on_divergence 1330; f1_ef7_startup_check_passes_on_match 1355; f1_ef7_startup_check_noop_in_live_mode 1373; q4b_kill_switch_missing_live_raises 1396; q4b_kill_switch_present_live_ok 1411; q4b_kill_switch_missing_paper_warns_not_raises 1420; q4b_kill_switch_present_paper_ok 1429; fix096_correct_permissions_passes 1447; fix096_wal_without_db_corrupted 1465; fix096_db_path_populated 1482.

## `tests/unit/test_state_store.py`

Names: core/exceptions.py, core/state_store.py, core/time_authority.py, orders/shadow_tracker.py

schema_creates_all_tables 82; schema_version_matches_expected 106; state_store_exceptions_inherit_from_trading_system_error 116; schema_initialization_is_idempotent 130; transaction_commit_persists_data 144; transaction_rollback_on_exception 157; dedup_unique_index_rejects_duplicates 195; foreign_keys_enforced 228; capital_snapshot_single_row_constraint 258; thread_safety_concurrent_writes 298; close_then_reopen_preserves_data 332; count_open_positions 419; count_in_flight_orders 435; count_trades_today 450; count_settled_trades_today 465; sector_exposure 503; has_active_position 527; kill_switch_state_table_exists 545; kill_switch_state_single_row_constraint 553; kill_switch_state_insert_and_read 584; update_signal_status 623; webhook_audit_insert_and_query 648; recent_trade_pnls 703; fix183_recent_trade_pnls_day_scoped 732; fix156_recent_trade_pnls_includes_closed_manual 765; fix156_get_today_closed_pnl_includes_closed_manual 785; mk1_get_today_closed_pnl_keys_on_ist_exit_date 821; eod_squareoff_log_table_exists 864; get_pending_intraday_orders_empty 872; get_pending_intraday_orders_mis_co_only 881; get_open_intraday_positions_empty 911; get_open_intraday_positions_open_partial_only 920; b3_get_open_intraday_positions_excludes_qty_filled_zero 952; get_reservation_id_for_signal 978; get_eod_squareoff_log_returns_none_when_absent 1021; insert_and_get_eod_squareoff_log 1030; insert_eod_squareoff_log_or_replace 1065; reconciliation_log_table_exists 1111; get_all_open_trades_empty 1119; get_all_open_trades_returns_open_partial 1128; get_stuck_exiting_trades 1148; revert_exiting_to_open 1179; mark_trade_manually_closed_accepts_exiting 1198; get_orders_for_trade 1214; get_sl_order_for_trade_active 1244; get_sl_order_for_trade_none_when_absent 1260; mark_trade_manually_closed 1279; mark_trade_manually_closed_returns_bool 1295; get_pending_all_products 1315; insert_reconciliation_log 1343; screener_results_table_exists 1385; insert_screener_result 1393; insert_screener_result_multiple_rows 1428; smart_tgt_state_table_exists 1454; get_co_entry_order_returns_co_row 1462; get_co_entry_order_excludes_non_co_entry 1478; get_co_entry_order_returns_none_when_absent 1491; insert_smart_tgt_state_and_get_all 1500; update_smart_tgt_state 1536; delete_smart_tgt_state 1574; get_all_smart_tgt_states_multiple_rows 1605; get_session_row_returns_none_when_no_session 1637; get_session_row_returns_row 1646; find_shutdown_event_missing 1667; find_shutdown_event_found 1676; insert_system_event 1693; innings_table_exists 1735; insert_inning 1746; update_inning_close 1769; get_innings_for_trade 1799; get_innings_for_date 1814; get_inning_summary_by_date_empty 1876; get_inning_summary_by_date_one_inning 1885; get_inning_summary_by_date_three_innings 1900; get_inning_summary_by_date_filters_date 1911; bl3_sum_fm_ledger_margin_delta_unknown_rid_returns_zero 1927; bl3_sum_fm_ledger_margin_delta_sums_signed 1944; cancel_stale_paper_orders 2008; fix006_connection_timeout_and_busy_timeout 2080; cron_heartbeat_insert_and_query 2098; get_last_heartbeat_for_job 2118; get_fm_ledger_for_date_returns_rows_chronologically 2323; first_init_row_is_the_opening_seed_not_the_restart_reseed 2334; fm_ledger_order_is_total_not_merely_by_timestamp 2355.

## `tests/unit/test_step_executor.py`

Names: core/time_authority.py, screening/step_executor.py

import_and_instantiate 65; run_all_returns_step_executor_result 70; all_10_steps_in_result 76; latencies_populated_for_all_steps 89; result_fields_all_populated 97; step1_volume_above_threshold_returns_one 110; step1_volume_below_threshold_returns_zero 119; step1_avg_volume_zero_returns_zero 128; step1_avg_volume_missing_returns_zero 137; step2_long_ltp_above_vwap_returns_one 150; step2_long_ltp_below_vwap_returns_zero 159; step2_short_ltp_below_vwap_returns_one 168; step2_short_ltp_above_vwap_returns_zero 178; step3_adr_above_threshold_returns_one 191; step3_atr_missing_returns_zero 200; step3_atr_zero_returns_zero 208; step4_long_rsi_in_range_returns_one 220; step4_long_rsi_out_of_range_returns_zero 228; step4_short_rsi_in_range_returns_one 236; step4_rsi_missing_returns_neutral 244; i3_step4_rsi_negative_treated_as_missing 252; i3_step4_rsi_above_100_treated_as_missing 263; i3_step4_rsi_non_numeric_treated_as_missing 272; step5_strong_body_returns_high_score 285; step5_small_body_returns_lower_score 296; step6_sector_present_returns_one 311; step6_sector_missing_returns_neutral 319; step7_prime_time_returns_one 331; step7_too_early_returns_half 342; step8_spread_within_threshold_returns_one 357; step8_wide_spread_returns_zero 366; step8_bid_ask_missing_returns_neutral 375; fix043_stale_ltp_uses_mid_price_not_ltp 388; fix043_zero_spread_when_bid_equals_ask 403; fix043_zero_mid_price_returns_neutral_no_crash 414; step9_no_circuit_returns_one 430; step9_upper_circuit_returns_zero 438; step9_lower_circuit_returns_zero 446; step10_age_within_30s_returns_one 458; step10_age_between_30_and_60_returns_half 466; step10_age_over_90s_returns_zero 474; exception_in_step_gives_zero_status_error_logged 486; all_10_steps_run_even_if_one_errors 501; run_all_does_not_raise_on_step_exception 517; missing_market_data_keys_no_raise 534; rejected_at_set_to_first_failing_step 541; rejected_at_none_when_all_pass 552; long_vs_short_vwap_position_differ 573; long_vs_short_rsi_range_differ 585; fix037_signal_before_market_open_age_clamped_to_zero 596; fix037_signal_after_market_open_age_positive 620.

## `tests/unit/test_strategies.py`

Names: config/scan_webhook_map.yaml, config/strategies/open_low_breakout_long.yaml, config/strategies/positional_momentum_long.yaml, core/exceptions.py, strategies/loader.py, strategies/schema.py

import_schema_and_loader 105; valid_intraday_long_all_fields_populated 114; missing_required_field_raises_error 132; unknown_field_raises_config_schema_error 139; invalid_direction_raises_error 147; invalid_intent_raises_error 154; invalid_order_protocol_raises_error 161; sl_pct_zero_when_fixed_pct_raises_error 168; sl_min_greater_than_sl_pct_raises_error 177; tgt_pct_zero_when_fixed_pct_raises_error 187; entry_start_geq_entry_end_raises_error 196; invalid_active_days_raises_error 210; negative_float_raises_error 222; lot_size_less_than_one_raises_error 230; validate_strategy_valid_file_returns_config 238; validate_strategy_invalid_file_raises_config_schema_error 246; validate_strategy_missing_file_raises_config_schema_error 258; load_all_strategies_loads_15 268; load_all_strategies_corrupt_file_raises_error 283; get_strategy_existing_name_returns_config 334; get_strategy_missing_name_raises_config_missing_error 345; scan_webhook_map_all_15_strategies_exist 357; scan_webhook_map_missing_strategy_raises_error 371; long_strategy_direction_and_defaults 399; short_strategy_direction 413; positional_strategy_fields 424; all_15_yaml_files_validate 452; defaults_populated_correctly 472; gap_go_pullback_disabled 492; atr_sl_strategy_accepts_zero_sl_pct 506; loader_empty_dir_raises_error 518; scan_strategy_errors_all_valid_is_silent 545; scan_strategy_errors_missing_direction_named 555; scan_strategy_errors_invalid_direction_named 571; scan_strategy_errors_multiple_bad_all_listed 584; scan_strategy_errors_non_direction_failure_covered 602; scan_strategy_errors_never_raises_on_garbage 613.

## `tests/unit/test_strategy_direction_routing.py`

Names: orders/eod_squareoff.py

none_map_falls_back_to_vote_behaviour_neutral 19; canonical_map_overrides_the_vote 25; unknown_strategy_in_map_uses_vote 32.

## `tests/unit/test_strategy_registry_officer.py`

Names: config/strategy_direction_registry.yaml, core/db_connect.py, core/strategy_direction.py, scripts/strategy_registry_officer.py

build_direction_map_reads_declared_field_not_name 22; canonical_direction_unknown_is_none 31; detect_registers_new_pending 38; no_new_when_all_registered 49; confirm_on_first_filled_trade 55; direction_conflict_flags_and_keeps_declared 65; conflict_not_reflagged_when_already_conflicted 76; conflict_self_heals_to_ok_when_realized_matches 83; signal_only_strategy_with_single_realized_side_registers 88; run_writes_registry_and_notifies 107; run_dry_run_writes_nothing 123; committed_seed_matches_config_directions 132.

## `tests/unit/test_structure_exit_manager.py`

Names: core/config_loader.py, orders/price_math.py, orders/structure_exit_manager.py, tests/unit/test_zerodha_adapter.py

action_a_long_trail_tightens_snaps_and_moves_limit 200; action_a_only_tighten_skips_when_not_higher 219; action_a_static_support_no_redundant_modify 229; action_a_wrong_side_skip_long 238; action_a_debounce_one_move_per_candle 248; action_a_modify_failure_leaves_sl_and_no_debounce 264; action_a_short_trail_tightens_down 275; action_b_long_break_exits_in_strict_order 290; action_b_short_break_exits 321; action_b_weak_close_no_exit 336; action_b_wick_no_exit 349; action_b_no_strong_close_required_exits_on_weak_when_disabled 361; gap_backstop_no_open_trade_no_action 376; gap_backstop_broker_flat_skips_flatten 388; zone_selection_high_only 403; zone_selection_nearest_below_chosen_long 412; zone_selection_already_broken_not_selected 422; no_zone_does_nothing 432; co_trade_excluded 442; parity_modify_cancel_flatten_paper_equals_live 473; parity_manager_is_mode_agnostic 497; dormant_when_disabled_no_subscribe_no_action 542; enabled_subscribes_and_unsubscribes 553.

## `tests/unit/test_system_manager.py`

Names: core/state_store.py, deploy/resume.sh, scripts/system_manager.py

effective_caps_returns_base_caps 80; max_concurrent_positions_sweep 86; config_clean_no_violation 98; config_daily_trade_cap_violation_triggers_softkill 107; config_position_value_violation 119; config_daily_loss_violation 129; report_integrity_missing_and_present 140; generate_full_report_summary_and_softkill_line 158; generate_full_report_all_clear 169; trigger_soft_kill_sets_state 179; stray_pyc_sourceless_is_CRITICAL 204; stray_pyc_beside_its_source_is_WARNING_not_critical 216; stray_pyc_inside_excluded_dir_is_SILENT 227; stray_pyc_type_a_inside_pycache_is_SILENT 236; stray_pyc_clean_tree_is_SILENT 245; stray_pyc_the_real_repo_is_currently_clean 253; 8c_prior_day_scheduled_kill_does_not_prescribe_resume 295; 8c_prior_day_HARD_KILL_also_auto_clears 309; 8c_future_dated_kill_still_warns_and_points_at_resume 321; 8c_unreadable_triggered_at_warns_rather_than_claiming_safe 333; 8c_inactive_is_unchanged 345; 8c_readiness_check_is_not_kill_adjacent 354.

## `tests/unit/test_system_manager_deployed_tree.py`

Names: scripts/system_manager.py

clean_tree_is_ok_and_names_the_head_sha 40; modified_tracked_file_is_a_violation 47; untracked_py_is_a_violation 56; untracked_non_py_is_ignored 65; a_dirty_tree_NEVER_trips_the_soft_kill 75; the_real_index_is_never_written 90; an_empty_index_would_have_lied_so_we_copy_it 99; missing_git_dir_degrades_to_a_warning 130; bare_repo_with_no_index_degrades_to_a_warning 136; resolver_prefers_the_bare_deploy_repo_then_falls_back 145; check_12_is_wired_into_run_and_titled 157.

## `tests/unit/test_system_manager_security.py`

Names: config/security.yaml, scripts/system_manager.py

read_copy_audit_counts_and_day_filter 11; read_copy_audit_missing_file 27; security_check_flags_bypass_and_disable_no_softkill 47; security_check_clean_day 61; security_check_disabled_is_violation 71; security_check_stale_watcher_warns 81; security_check_degraded_auditd_warns 91.

## `tests/unit/test_t2_broker_error_classification.py`

Names: core/exceptions.py, orders/order_reconciler.py, tests/unit/test_order_reconciler.py

the_measured_market_protection_rejection_is_terminal 55; auth_failure_is_terminal 64; an_unrecognised_error_stays_retryable 73; a_rejection_not_on_the_allowlist_stays_retryable 83; a_plain_exception_stays_retryable 94; a_placement_timeout_is_state_unknown_not_retryable 103; the_terminal_allowlist_holds_only_what_was_measured 118; a_blocked_trade_is_not_retried 134; the_block_is_per_process_not_persisted 146.

## `tests/unit/test_t2_ensure_flat.py`

Names: orders/cnc_gtt.py, scripts/t2_cnc_gtt_realtest.py

ensure_flat_squares_held 128; ensure_flat_already_flat_no_sell 135; ensure_flat_sell_reject_flags_manual 142; buy_then_gtt_fail_ensures_flat 150; square_reject_keeps_gtt 161; success_confirms_then_deletes_gtt 171; arm_overnight_holds_and_keeps_gtt 182; close_overnight_complete_deletes_gtt 193; close_overnight_reject_keeps_gtt 199; dry_run_places_nothing 207; main_refuses_without_confirm 217; main_refuses_outside_market_hours 220; main_dry_run_bypasses_guards_and_places_nothing 224.

## `tests/unit/test_t2_limit_paths.py`

Names: orders/price_math.py, scripts/t2_cnc_gtt_realtest.py

buy_and_square_place_marketable_limit 129; ensure_flat_places_marketable_limit 137; close_overnight_places_marketable_limit 144; no_raw_market_on_any_path 151; market_regression_is_rejected 164; missing_ltp_aborts_no_market_fallback 174; marketable_limit_prices_are_through_the_touch 187.

## `tests/unit/test_t4_deploy_preflight.py`

Names: scripts/check_tz.sh, scripts/deploy_preflight.py, scripts/ist_now.sh

evaluate_pass_when_clocks_agree_and_market_closed 31; evaluate_fail_when_market_open_and_gated 39; evaluate_market_open_ok_when_not_gated 48; evaluate_fail_when_clocks_out_of_sync 56; evaluate_clock_skew_boundary_inclusive 63; evaluate_tz_check_failure_never_blocks 70; ist_now_emits_valid_ist 96; check_tz_fails_on_broken_utc_form 106; check_tz_passes_on_agreement 115.

## `tests/unit/test_telegram_notifier.py`

Names: alerts/critical.py, alerts/telegram_notifier.py, config/system_config.yaml

TestConstructorValidation.empty_token_raises_value_error 79; whitespace_token_raises_value_error 83; empty_chat_ids_raises_value_error 87; valid_construction_succeeds 91; TestInfoWarnTier.info_send_success_calls_post_per_chat 111; info_send_failure_drops_silently 120; warn_send_failure_drops_silently 132; ma1_4xx_response_body_is_logged 140; TestErrorTier.error_send_success_no_failed_log 176; error_send_failure_writes_failed_log 185; failed_log_has_all_8_fields 194; failed_log_appends_multiple_failures 206; TestCriticalTier.critical_success_sentinel_written_first 230; critical_telegram_failure_sentinel_still_written 238; critical_sentinel_write_failure_logs_error 247; critical_send_result_has_sentinel_path 261; critical_write_sentinel_false_skips_sentinel 270; critical_write_sentinel_false_skips_email_fallback 282; TestMultiChat.all_chats_receive_message 309; partial_failure_tracked_per_chat 317; TestRetryLogic.http_429_sleeps_and_retries_once 343; fix097_retry_after_integer 352; fix097_retry_after_http_date_fallback 363; fix097_retry_after_missing_uses_default 378; http_500_retries_with_backoff 390; http_401_no_retry_permanent_fail 398; http_400_no_retry 406; timeout_exception_retried 415; TestMessageFormatting.subject_format 430; html_escaping 434; message_over_4096_chars_truncated 439; message_within_limit_not_truncated 445; context_included_in_message 450; ma1_safe_html_truncate_backs_off_partial_entity_and_tag 457; ma1_format_message_truncation_does_not_split_entity 469; TestPaperMode.paper_mode_no_http_call 500; paper_mode_critical_still_writes_sentinel 506; paper_mode_returns_success_true 514; TestMasterSwitch.disabled_no_http_call 536; disabled_critical_writes_no_sentinel 543; disabled_no_failed_alerts_log 553; disabled_returns_success_true 560; enabled_explicit_sends_normally 568; default_enabled_sends_normally 576; TestConcurrentSends.concurrent_sends_no_race 600; TestChannelWhitelist.only_enabled_channel_receives_message 648; disabled_channel_no_http_call 661; missing_env_var_for_enabled_channel_warns_and_skips 671; all_channels_disabled_paper_mode_no_sends 690; TestBl14SendSignatureLocked.send_signature_parameter_names_locked 709; send_write_sentinel_defaults_true 724; send_context_has_default_none 731; TestFactoryMethods.from_env_returns_notifier_when_vars_set 745; from_env_returns_none_when_token_missing 752; from_env_returns_none_when_chat_id_missing 758; from_config_delegates_to_from_env 764; send_alert_convenience 771; send_critical_convenience 780; send_info_convenience 789; TestMasterSwitchFromEnv.from_env_config_disabled_is_noop 825; from_env_config_enabled_sends 835; from_env_config_missing_key_defaults_enabled 845; from_env_config_file_absent_fails_open 855; from_config_passes_dir_and_disables 865; read_telegram_enabled_helper_fail_open_on_garbage 873.

## `tests/unit/test_terminal_state_write_guard.py`

Names: core/schema.sql, core/state_store.py, orders/order_manager.py

A_red_green_generic_setter_reopen 128; A_reopen_rejected_all_terminals 153; A_raw_module_sql_writer_rejected 168; A_record_entry_fill_on_terminal_rejected 187; A_close_trade_on_terminal_is_valueerror_not_trigger 201; B_entry_lifecycle_allowed 222; B_recovery_adopt_and_fail_allowed 238; B_open_to_exiting_allowed 257; B_H2_exiting_to_closed_allowed 268; B_exiting_to_open_revert_allowed 282; B_exiting_to_closed_manual_allowed 293; B_open_to_closed_gtt_allowed 304; B_financial_backfill_on_terminal_allowed 315; B_idempotent_same_status_write_allowed 341; C_sequential_double_finalize_single_release 357; C_threaded_race_exactly_one_winner 383.

## `tests/unit/test_tgt_retry.py`

Names: broker/product_resolver.py, broker/zerodha_adapter.py, core/events.py, core/exceptions.py, core/ids.py, core/market_windows.py, core/schema.sql, core/state_store.py, core/time_authority.py, orders/full_entry_engine.py, orders/order_manager.py, orders/order_placer.py, orders/order_protocol_co.py, orders/order_protocol_limit.py, orders/tgt_retry_manager.py

state_store_flag_helpers 189; place_tgt_only_success_and_clamp 212; place_tgt_only_never_raises_on_reject 225; retry_places_and_registers_for_oco 238; retry_skips_when_sl_gone 255; retry_skips_when_closed 266; retry_skips_when_tgt_already_present 275; retry_failed_on_broker_reject 286; retry_unplaceable_when_clamp_makes_tgt_below_entry 297; manager_backoff_schedule 328; manager_is_due 334; manager_placed_clears_flag_and_notifies 349; manager_gives_up_after_max_attempts 378; manager_skip_no_sl_clears_flag 397; manager_skips_when_kill_switch_active 411; manager_skips_outside_market_hours 424; manager_not_due_does_not_retry 438; theleela_replay_bugc_flag_then_retry_succeeds 455; is_within_market_hours_call_signature_locked 505; manager_real_market_hours_guard_in_hours_no_typeerror 530; manager_real_market_hours_guard_off_hours_skips 549; crash_loop_fires_one_throttled_critical_then_recovers 564; crash_loop_realerts_after_throttle_interval 597; health_snapshot_states 615; health_snapshot_stamps_clean_cycle 636.

## `tests/unit/test_tick2_pipeline_scoped_daily_gate.py`

Names: capital/risk_engine.py, core/state_store.py, signals/signal_processor.py

intraday_completed_blocks_intraday_and_ALLOWS_delivery 102; delivery_completed_blocks_delivery_and_ALLOWS_intraday 110; cover_orders_count_as_INTRADAY 117; delivery_is_a_CLOSED_set_and_intraday_is_its_COMPLEMENT 125; an_unresolvable_product_blocks_BOTH_pipelines 139; pipeline_None_reproduces_the_OLD_gate_exactly 148; multiple_ENTRY_legs_do_not_double_count 158; the_SENCO_shape_is_still_blocked 173; FAILED_and_REJECTED_attempts_still_do_not_consume_the_day 181; direction_still_scopes_the_gate 191; yesterdays_trade_does_not_block_today 198; paper_and_live_resolve_IDENTICALLY 205 x2; gate_passes_the_pipeline_and_names_it_in_the_reject 227; gate_2_and_gate_3_are_untouched 238; the_gate_does_not_depend_on_the_processor_INSTANCE 249; the_gate_RUNS_on_a_bare_stub__the_carried_countermeasure 266.

## `tests/unit/test_tick_failsafe_snap.py`

Names: broker/zerodha_adapter.py, core/exceptions.py, orders/price_math.py, tests/unit/test_zerodha_adapter.py

resolve_tick_present_is_symbol_specific 53; resolve_tick_missing_falls_back_and_warns 60 x2; resolve_tick_cache_none_falls_back 67; resolve_tick_nonpositive_falls_back 72; missing_tick_warning_throttled_once_per_symbol 78; snap_missing_symbol_never_unrounded 88; snap_iris_005 95; snap_tinytick_001_symbol_specific 101; snap_sl_rounds_away_from_trigger_direction_preserved 107; modify_order_live_snaps_price_and_trigger 118; modify_order_parity_snaps_in_both_modes 127; no_bypass_place_order_submits_snapped_price 145.

## `tests/unit/test_time_authority.py`

Names: core/time_authority.py

now_ist_returns_ist_aware_datetime 82; today_ist_returns_date_string 92; now_ist_iso_returns_iso_string 100; startup_check_passes_within_tolerance 112; startup_check_raises_on_large_skew 120; startup_check_raises_on_negative_skew 135; startup_check_seeds_skew_window 148; record_skew_normal_tier 162; record_skew_warn_tier 170; record_skew_alert_tier 183; halt_tier_requires_min_samples 196; halt_tier_fires_with_enough_samples 209; halt_not_fired_when_average_below_threshold 223; record_skew_local_ref_ts_kwarg_backward_compat 246; naive_broker_timestamp_treated_as_ist 276; concurrent_skew_recordings 292; reset_clears_all_state 322; configure_updates_thresholds 336; mk4_thresholds_only_configure_preserves_callbacks 346; configure_with_custom_window_size 362; get_skew_status_empty_window 380; get_skew_status_after_recordings 389.

## `tests/unit/test_time_authority_sweep.py`

Names: alerts/critical.py, capital/risk_engine.py, core/time_authority.py, orders/order_reconciler.py, orders/shadow_tracker.py

shadow_tracker_parse_ts_empty_uses_now_ist 47; shadow_tracker_parse_ts_invalid_uses_now_ist 57; order_reconciler_now_ist_uses_time_authority 72; risk_engine_approve_sources_date_from_now_ist 88; alerts_critical_sentinel_uses_time_authority 111.

## `tests/unit/test_unit3a_leverage_validation.py`

Names: capital/fund_manager.py, core/config_loader.py

01_the_shipped_config_loads 91; 02_absolute_ceiling_is_an_internal_constant 98; 03_neutrality_oracle_reproduces_real_production_margins 128; 04_cover_and_bracket_orders_still_resolve 144; 05_each_missing_intent_is_rejected 153 x4; 09_intraday_dropped_decimal_low_is_rejected 159; 10_delivery_is_pinned_to_exactly_one 165; 11_zero_is_rejected 173; 12_negative_is_rejected 178; 13_above_the_ceiling_is_rejected 183; 13b_bracket_and_delivery_are_now_covered_too 193; 14_non_finite_is_rejected_explicitly 200 x3; 14b_nan_would_have_survived_a_bounds_only_check 206; 15_governance_block_validates_itself 223 x7; 16_absolute_ceiling_cannot_be_raised_from_yaml 229; 17_a_deliberate_governance_widening_is_permitted_without_code 237; 18_parity_one_validator_serves_both_modes 244; mutation_map_documents_what_must_break_this_file 264; unit3b_cases_15_and_16_are_named_and_unasserted 278.

## `tests/unit/test_v3_chain.py`

Set aside (A18): test names only.

TestTruncate.intraday_drops_forming_bar 85; boundary_inclusive_at_exact_close 92; daily_keeps_prior_dates_only 98; close_ts_and_last_close 104; TestGates.rr_long_pass_and_fail 116; rr_short 124; rr_missing_zone_fails 129; rr_invalid_geometry_fails 134; htf_fail_open_on_missing 140; htf_only_strong_contradiction_fails 143; extreme_gate 148; TestScore.confluence_group_cannot_double_count 160; combine_mean_vs_max 170; execution_layer_sums_to_budget 175; playbook_is_null_not_renormalized 182; TestAntiLookahead.future_candle_does_not_alter_verdict 207; record_has_real_rr_from_zones 239; TestObserve.off_mode_is_noop 256; observe_never_raises_on_full_queue 263; TestNoInterference.shadow_chain_does_not_change_live_outcome 295.

## `tests/unit/test_v3_eod_route.py`

Names: core/state_store.py, signals/webhook_receiver.py

eod_route_captures_and_bypasses_entry_window 59; intraday_scanner_still_entry_window_gated 72; eod_route_failsafe_when_watchlist_disabled 82; set_eod_capture_late_binds_the_worker 93; eod_route_rejects_malformed_payload 113.

## `tests/unit/test_v3_hardgate_parity.py`

Set aside (A18): test names only.

unchanged_fresh_full_pass 41; flip_pass_explained_by_age_half 48; now_gated_at_circuit_explained 58; analyze_clean_corpus_parity_ok 66; analyze_detects_unexplained_flip 78; old_recomputed_at_current_config_not_stored_status 88; rounding_boundary_flip_fail_is_explained 98; data_fit_finds_zero_unexplained_thresholds 109.

## `tests/unit/test_v3_pb01_e2e.py`

Set aside (A18): test names only.

full_pipeline_capture_to_would_be_record 75.

## `tests/unit/test_v3_pb01_entry.py`

Set aside (A18): test names only.

confirmation_consumes_and_hands_off 107; first_retest_only_no_second_fire 126; gap_guard_skips 139; invalidation_on_close_below_hold_floor 152; expiry_after_window_close 168; forming_candle_not_acted_on 178; before_window_noop 196; stale_row_never_fires 206; reevaluation_is_deterministic 221.

## `tests/unit/test_v3_pb01_gates_score.py`

Set aside (A18): test names only.

config_has_10b_seed_knobs 24; gconfirm_passes_strong_close_above_level 44; gconfirm_fails_close_not_above_level 50; gconfirm_fails_doji_body 56; gconfirm_fails_low_volume 63; gconfirm_fails_missing_data 69; gconfirm_fails_degenerate_candle 74; gpullback_passes_touched_and_held 90; gpullback_fails_no_touch 96; gpullback_fails_not_held 103; gpullback_fails_missing_atr 110; retest_quality_peaks_at_precise_retest 116; confirmation_measure_rewards_excess_over_gate 127; level_significance_caps 139; 10a_path_byte_identical_when_no_playbook 158; playbook_layer_present_and_total_is_full 166; confirmation_strength_is_confluence_not_double_count 180; confirmation_strength_absent_price_action_not_diluted 189.

## `tests/unit/test_v3_pb01_runner.py`

Set aside (A18): test names only.

would_be_record_passes_and_scores 81; no_resistance_is_kalyan_reject_rr 102; future_bar_does_not_alter_verdict 116; g_no_order_structural 131; g_no_order_behavioural_only_a_record_is_written 143.

## `tests/unit/test_v3_strategy_taxonomy.py`

Names: core/exceptions.py, scripts/strategy_status.py, strategies/schema.py, strategies/taxonomy.py

taxonomy_label 26; pipeline_horizon_required 44; invalid_enum_values_rejected 52; all_16_strategies_tagged_correctly 63; positional_are_swing_not_btst 74; status_table_carries_category 85.

## `tests/unit/test_v3_watchlist_capture.py`

Set aside (A18): test names only.

level_is_max_high_of_20_before_breakout 39; level_ignores_breakout_day_and_later 46; level_none_when_insufficient_history 53; store_dedupe_unique_symbol_trading_date 72; g_no_rehydration_stale_date_not_loaded 81; store_update_status 91; capture_settled_eod_persists_row 124; capture_skips_forming_intraday_candle 135; capture_dedupes_repeat_firing 146.

## `tests/unit/test_w8_closure_source_writer.py`

Names: core/closure_source.py, core/schema.sql, core/state_store.py, orders/order_manager.py

closure_source_derived_from_exit_reason 85 x3; manual_close_writes_null_rather_than_guessing 99; explicit_closure_source_overrides_the_derivation 111; exit_mechanism_is_persisted_independently 127 x3; exit_mechanism_defaults_to_null_when_not_supplied 141; invalid_closure_source_is_refused 153; invalid_exit_mechanism_is_refused 166; every_derived_value_is_in_the_canonical_vocabulary 177; backfill_is_null_for_a_row_closed_by_another_path 183.

## `tests/unit/test_webhook_receiver.py`

Names: core/state_store.py, core/time_authority.py, signals/webhook_receiver.py

health_endpoint_returns_200 134; valid_single_stock_accepted 148; valid_multi_stock_all_accepted 179; mixed_valid_invalid_payload 198; unknown_scanner_returns_404 220; scan_name_body_mismatch_returns_400 232; malformed_json_returns_400 245; missing_required_field_returns_400 258; bad_triggered_at_format_returns_400 276; hmac_absent_when_required_returns_401 288; hmac_mismatch_returns_401 300; hmac_valid_returns_200 319; hmac_none_mode_no_header_check 341; soft_kill_active_returns_403 352; hard_kill_active_returns_403 363; outside_entry_window_returns_403 374; queue_at_backpressure_threshold_returns_503 386; queue_full_on_individual_signal_returns_503 402; ms2_queue_full_then_retry_is_accepted_not_duplicate 434; p3s14_store_failure_releases_both_claims 524; p3s14_store_failure_retry_is_accepted_not_duplicate 556; p3s14_store_failure_does_not_abandon_rest_of_batch 598; duplicate_same_fingerprint_same_minute 625; fix036_signals_within_ttl_rejected 649; fix036_signals_after_ttl_accepted 677; fix131_dedup_window_seconds_used_in_ttl 712; fix131_epoch_bucket_same_for_signals_within_5min_epoch 726; fix131_duplicate_across_minute_boundary_rejected_via_db 755; fix131_signal_after_full_window_accepted 804; different_scanner_same_symbol_same_minute_accepted 841; symbol_in_flight_returns_in_process 878; in_flight_sweeper_evicts_old_entries 914; expired_signal_returns_expired 940; invalid_price_zero_returns_invalid_price 953; invalid_price_negative_returns_invalid_price 966; invalid_price_non_numeric_returns_invalid_price 979; empty_symbol_returns_invalid_symbol 992; webhook_audit_row_written_for_every_post 1007; concurrent_posts_queue_consistent 1041; performance_100_posts_under_5_seconds 1074; bl18_require_hmac_true_no_secret_raises 1144; bl18_require_hmac_true_empty_secret_raises 1153; bl18_require_hmac_true_with_secret_ok 1162; bl18_require_hmac_false_no_secret_ok 1170; bl18_nested_appconfig_shape_resolved 1178; bl18_no_webhook_attr_permissive 1192; g1_require_hmac_true_rejects_token_only_request 1208; g1_require_hmac_true_accepts_valid_hmac 1228; g1_require_hmac_false_keeps_legacy_token_path 1250; g1_require_hmac_true_rejects_invalid_hmac_does_not_fall_through 1269; fix011_long_running_with_heartbeats_not_evicted 1294; fix011_no_heartbeat_90s_evicted 1338; fix011_evicted_symbol_can_be_readmitted 1373; fix011_update_heartbeat_updates_timestamp 1448; fix011_update_heartbeat_unknown_symbol_noop 1478; fix022_naive_triggered_at_not_rejected_as_stale 1495; fix022_already_aware_triggered_at_no_double_offset 1515; fix022_simulated_offset_bug_age_correct 1536; fixc_excluded_symbol_rejected_after_alias_resolution 1566; fixc_excluded_symbols_case_insensitive 1625; fixc_no_excluded_symbols_passthrough 1672; s1b1_secret_never_persists_to_webhook_payload 1745; s1b1_parsing_unchanged_plain_payload 1779; s1b1_auth_unchanged 1803; s1b1_secret_redacted_even_outside_webhook_url 1823; wr4b_testing_vm_prefixed_scan_name_accepted 1864; wr4b_underscore_separator_also_stripped 1875; wr4b_production_unprefixed_scan_name_unchanged 1887; wr4b_genuine_mismatch_still_400 1899; wr4b_absent_scan_name_still_skips_check 1913; wr4b_unknown_tag_does_not_strip 1925.

## `tests/unit/test_zerodha_adapter.py`

Names: broker/cost_calculator.py, broker/order_state_machine.py, broker/product_resolver.py, broker/rate_limiter.py, broker/slippage_engine.py, broker/zerodha_adapter.py, core/config_loader.py, core/events.py, core/exceptions.py, core/ids.py, core/instrument_cache.py, core/time_authority.py, main.py, orders/shadow_tracker.py

place_order_success_returns_placed_order 231; place_order_success_osm_transitions_to_submitted 248; place_order_internal_id_matches_ord_pattern 259; place_order_kite_order_exception_raises_order_rejected 275; place_order_kite_exception_transitions_osm_to_failed 295; place_order_token_exception_raises_broker_auth_error 332; place_order_network_exception_raises_broker_timeout 351; place_order_qty_zero_raises_value_error_no_side_effects 387; place_order_negative_qty_raises_value_error 397; place_order_limit_price_zero_raises_value_error 407; place_order_invalid_side_raises_value_error 417; place_order_bracket_order_intent_raises_product_not_supported 427; cancel_order_success 448; cancel_order_kite_exception_returns_failure_no_raise 458; modify_order_success 475; get_positions_returns_list_of_positions 487; get_margins_returns_margin_info 506; get_margins_flat_dict_not_zero 516; get_quote_returns_dict_of_quotes 535; paper_mode_place_order_returns_paper_broker_id 554; paper_mode_cancel_always_success 569; paper_mode_get_margins_returns_paper_capital 577; paper_get_positions_returns_position_after_fill 591; paper_get_positions_flat_after_exit 610; paper_capital_updates_on_profitable_long_exit 631; paper_capital_updates_on_losing_long_exit 657; paper_capital_updates_on_short_exit 682; paper_capital_unchanged_on_entry 707; paper_capital_cumulative_across_trades 726; paper_get_positions_multiple_symbols 755; paper_cancelled_order_no_position 775; ef4_set_paper_capital_updates_value 798; ef4_set_paper_capital_rejects_nonpositive 813; ef4_set_paper_capital_noop_in_live 829; ef4_no_paper_capital_getattr_in_main 840; paper_mode_get_quote_raises_not_implemented_without_provider 854; cfg6_paper_synth_applies_buy_slippage 897; cfg6_paper_synth_applies_sell_slippage 922; cfg6_no_engine_means_no_slippage_backcompat 945; cfg6_set_slippage_engine_noop_in_live 967; paper_mode_get_quote_delegates_to_provider 978; rate_limiter_acquire_called_with_correct_category 997; rate_limiter_not_called_on_validation_error 1030; place_order_logs_entry_and_exit 1058; exception_logged_before_reraise 1087; za16a_paper_place_order_returns_submitted_synchronously 1146; za16a_paper_publishes_order_filled_after_delay 1166; za16a_paper_order_filled_payload_fields_populated 1187; za16a_paper_delay_is_actually_observed 1215; za16a_paper_zero_delay_fires_quickly 1243; za16a_paper_multiple_orders_each_get_filled 1260; za16a_paper_bus_none_degrades_gracefully_no_publish 1289; za16a_paper_synth_thread_is_daemon 1303; live_mode_place_order_does_NOT_publish_order_filled 1325; audit62_limit_buy_fills_when_ltp_at_or_below_limit 1369; audit62_limit_buy_does_not_fill_when_ltp_above_limit 1396; audit62_limit_sell_fills_when_ltp_at_or_above_limit 1425; audit62_market_fills_at_ltp 1450; audit62_sl_m_buy_fills_when_ltp_crosses_trigger_upward 1472; audit62_gating_disabled_preserves_legacy_behaviour 1497; audit62_satisfies_condition_pure_helper 1520; paper_synth_rejects_fill_deviating_from_reference 1546; paper_synth_allows_fill_within_deviation_threshold 1587; fix001_ltp_failure_does_not_trigger_sell_fill 1616; fix001_fetch_ltp_returns_none_not_zero 1655; paper_synth_pnl_sign_correct_for_long_sl_hit 1666; bl6_429_raises_broker_rate_limit_429_error 1707; bl6_429_calls_penalize_on_rate_limiter 1728; bl6_429_attempt_counter_exponential_delays 1759; bl6_429_successful_call_resets_counter 1808; bl6_non_429_error_does_not_penalize 1876; fix009_get_server_time_uses_date_header 1917; fix009_get_server_time_falls_back_to_now_ist_on_miss 1956; fix009_paper_mode_returns_now_ist 1977; fix072_get_live_margin_pct_success 2008; fix072_margin_cache_ttl 2026; fix072_invalidate_margin_cache 2047; fix072_paper_mode_raises_error 2067; fix072_broker_api_failure_propagates 2079; fix156_paper_capital_resync_after_pnl 2101; fix156_main_resync_regression_guard 2118; fix157_paper_capital_updates_on_external_position_closed 2131; fix157_paper_capital_loss_on_external_close 2177; optA_force_coerces_delivery_intent_to_mis 2219; optA_delivery_lock_blocks_cnc_independently_of_force 2238; optA_intraday_intent_unaffected_by_coercion 2256.

## `tests/unit/test_zerodha_login.py`

Names: scripts/zerodha_login.py

is_token_valid_valid_token 59; is_token_valid_wrong_account 66; is_token_valid_old_date 73; is_token_valid_missing_file 81; is_token_valid_corrupt_json 86; load_token_returns_dict 97; load_token_missing_file_returns_none 106; exchange_request_token_success 115; exchange_request_token_api_error_raises 127; save_token_creates_correct_json 142; save_token_file_is_owner_only 163; save_token_invokes_chmod_0600_file_0700_dir 174; save_token_tightens_preexisting_world_readable_file 199; login_url_contains_api_key 217.
