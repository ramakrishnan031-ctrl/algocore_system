# A19 — AUDIT evidence: coverage ledger

**Status:** APPROVED — evidence for the A19 AUDIT, approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81). Made by scripts from the ledger of the A19 STUDY and the records of the AUDIT, and checked by Claude; no independent helper checked it (D-80, D4); passed, with the AUDIT, by ChatGPT's step-7 review (28-Dec-2026).
**Date:** 2026-12-28
**Revision history:** First version, 28-Dec-2026, written with the AUDIT. Revision 1, 28-Dec-2026: section 2.2 gives for seven files the reason for which they were read, marks one of them for Rama and names one more file; the lists of records follow Revision 1. Approved by Rama on 2026-12-28 with the A19 topic package (Decision Register, D-81): status marked APPROVED; content unchanged.
**Purpose and scope:** What became of every file, point, UNKNOWN / NOT ESTABLISHED item and inherited item of the STUDY in the AUDIT.
**Source:** The file list of the baseline trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`; the A19 STUDY and its evidence files at `f472021b`; the Decision Register, D-77, D-79 and D-80.
**Related documents:** `A19_AUDIT_2026-12-28.md`; `A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` (FI) and `A19_INHERITED_ITEMS_2026-12-27.md` (PI) of the STUDY.

## 1. Rules and totals

- "Read for the STUDY" is the STUDY's own word: "full", "n of m" tests, "places", "listed" (by a program only) or "names only" (set aside).
- "Records that name it": the records of the AUDIT in whose path, behaviour or evidence the file stands. A dash means that no record names the file; it is no statement that the file has no weakness. For the unit tests of the rows with code P (UN-05) and W (UN-06) the comparison of the STUDY gives the places.
- **Set aside** (34 files, D-80, D3) means not opened: no finding, no MATCH and no statement that no defect exists.

| Group | Files | Named in a record | No record of its own | Set aside |
|---|---|---|---|---|
| 1 Runner, requirements, shared set-up | 5 | 5 | 0 | 0 |
| 2 The four scripts | 4 | 4 | 0 | 0 |
| 3 Crash-test tools | 33 | 28 | 5 | 0 |
| 4 Crash-test scenarios | 31 | 27 | 4 | 0 |
| 5 Integration tests | 15 | 10 | 5 | 0 |
| 6 Unit tests | 354 | 50 | 270 | 34 |
| 7 `tests/core/` | 1 | 1 | 0 | 0 |
| 8 Data files | 5 | 0 | 5 | 0 |
| **All** | 448 | 125 | 289 | 34 |

## 2. Files

### 2.1 The 448 files

#### Group 1: Runner, requirements, shared set-up (5 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `requirements-dev.txt` | 27 | full | CV-01, RU-31, RU-32, CV-30 |
| `run_tests.py` | 21 | full | RU-01, RU-02, RU-20, RU-30 |
| `tests/conftest.py` | 487 | full | GU-01, GU-02, GU-30, GU-31, GU-32, GU-33, GU-38 |
| `tests/integration/conftest.py` | 414 | full | EE-01, EE-05, GU-36, EE-30 |
| `tests/integration/sim_kite.py` | 188 | full | EE-01, EE-02 |

#### Group 2: The four scripts (4 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `scripts/load_test_signals.py` | 332 | full | TS-05 |
| `scripts/replay_signals.py` | 243 | full | TS-03, TS-04, TS-34 |
| `scripts/t2_cnc_gtt_realtest.py` | 606 | full | TS-01, TS-02, TS-30, TS-31, TS-32, TS-33 |
| `scripts/test_webhook.py` | 13 | full | TS-06 |

#### Group 3: Crash-test tools (33 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `__init__.py` | 1 | full | – |
| `cleanup.py` | 287 | full | XT-11, XT-35 |
| `crash_test_reporter.py` | 251 | full | XT-02, XT-12, XS-08 |
| `ct140_eod_failure.py` | 120 | full | XT-15 |
| `ct143_afternoon_inject.py` | 59 | full | – |
| `ct143_verify.py` | 127 | full | XT-14 |
| `ct145_rapid_crash.py` | 110 | full | XT-17 |
| `ct156_158_forensics.sh` | 35 | full | XT-17 |
| `ct_day2_isolated.py` | 274 | full | XT-17 |
| `ct_day3_isolated.py` | 412 | full | XT-17 |
| `ct_day3_isolated_batch2.py` | 343 | full | XT-17 |
| `ct_utils.py` | 386 | full | GU-01, XT-16, GU-34 |
| `exactly_once_verifier.py` | 206 | full | XT-06 |
| `forensic_reconstructor.py` | 298 | full | XT-09 |
| `idempotency_tester.py` | 194 | full | XT-03, XT-08 |
| `invariant_checker.py` | 429 | full | XT-05, XT-16 |
| `network_controller.py` | 257 | full | XT-10, XT-15, XT-32 |
| `resource_monitor.py` | 399 | full | XT-13 |
| `revert_temp_configs.sh` | 32 | full | – |
| `scenario_runner.py` | 409 | full | XT-01, XT-02, XT-03, XT-04, XT-10, XT-12, XS-01, XS-02, XS-04, XS-05, XS-06, XT-33, XS-31 |
| `signal_injector.py` | 247 | full | XT-04 |
| `state_inspector.py` | 245 | full | XT-34 |
| `state_machine_validator.py` | 276 | full | XT-07 |
| `test_capital_invariant_violation.py` | 98 | full | XT-16 |
| `test_ct_guard_invariant.py` | 197 | full | XS-03, GU-35 |
| `test_ct_harness_safety.py` | 273 | full | RU-03, GU-01, GU-34 |
| `test_double_release.py` | 100 | full | XT-30 |
| `test_fund_manager_edges.py` | 134 | full | XT-17 |
| `test_kill_switch_edges.py` | 113 | full | XT-17 |
| `test_position_sizer_edges.py` | 113 | full | XT-17 |
| `test_ramcoind_oversell_prevented.py` | 175 | full | XT-31 |
| `vm_investigate.py` | 144 | full | – |
| `vm_investigate2.py` | 66 | full | – |

#### Group 4: Crash-test scenarios (31 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `ct001.yaml` | 46 | full | XS-30 |
| `ct002.yaml` | 76 | full | – |
| `ct003.yaml` | 46 | full | XS-07 |
| `ct004.yaml` | 48 | full | – |
| `ct005.yaml` | 44 | full | XS-07 |
| `ct006.yaml` | 72 | full | XS-31, XT-04 |
| `ct007.yaml` | 50 | full | – |
| `ct019.yaml` | 57 | full | XT-04 |
| `ct020.yaml` | 48 | full | XT-04, XS-07 |
| `ct021.yaml` | 53 | full | XS-31, XT-04, XS-07 |
| `ct022.yaml` | 48 | full | XT-04, XS-07 |
| `ct035.yaml` | 65 | full | XS-31, XT-04 |
| `ct036.yaml` | 53 | full | XS-31 |
| `ct047.yaml` | 52 | full | XS-07 |
| `ct048.yaml` | 48 | full | XS-30 |
| `ct093.yaml` | 56 | full | XS-01, XS-07 |
| `ct096.yaml` | 60 | full | – |
| `ct100.yaml` | 56 | full | XS-03, XS-07 |
| `ct103.yaml` | 54 | full | XS-01, XS-07 |
| `ct105.yaml` | 53 | full | XS-04, XS-01, XS-07 |
| `ct114.yaml` | 58 | full | XS-01 |
| `ct116.yaml` | 57 | full | XS-03, XS-05, XS-07 |
| `ct117.yaml` | 58 | full | XS-01, XS-03, XS-07 |
| `ct118.yaml` | 59 | full | XS-01, XS-03, XS-07 |
| `ct120.yaml` | 50 | full | XS-01 |
| `ct126.yaml` | 51 | full | XS-07, XS-01 |
| `ct127.yaml` | 49 | full | XS-07, XS-01 |
| `ct130.yaml` | 48 | full | XS-06, XS-07 |
| `ct132.yaml` | 53 | full | XS-07, XS-01 |
| `ct133.yaml` | 58 | full | XS-07, XS-01, XS-20 |
| `ct135.yaml` | 40 | full | XS-07 |

#### Group 5: Integration tests (15 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `__init__.py` | 1 | full | – |
| `test_alerts_pipeline.py` | 211 | full | EE-35 |
| `test_emergency_exit_chain.py` | 224 | full | – |
| `test_end_to_end_smoke.py` | 799 | full | EE-03, EE-30, EE-31, EE-32, EE-33 |
| `test_fix190_incident_replay.py` | 104 | full | – |
| `test_full_signal_flow.py` | 633 | full | EE-01, EE-04 |
| `test_hard_kill_flatten_chain.py` | 166 | full | EE-01, EE-06, EE-34 |
| `test_hardening_scenarios.py` | 328 | full | – |
| `test_q9_capital_invariant_wired.py` | 419 | full | EE-06 |
| `test_q9_consecutive_losses_wired.py` | 411 | full | EE-05 |
| `test_q9_daily_loss_limit_wired.py` | 375 | full | – |
| `test_q9_killswitch_lastmile_wired.py` | 226 | full | EE-34 |
| `test_q9_live_seed_mc1_wired.py` | 615 | full | UN-06 |
| `test_q9_post_restart_capital_wired.py` | 700 | full | UN-06, EE-34 |
| `test_q9_sizing_floors_caps_wired.py` | 951 | full | UN-06 |

#### Group 6: Unit tests (354 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `test_a1e1_orphan_recovery.py` | 131 | full | – |
| `test_a1e1_recovery_matrix.py` | 596 | 16 of 21 | UN-30 |
| `test_a3_entry_kill_recheck.py` | 228 | listed | – |
| `test_account_registry.py` | 449 | 9 of 28 | – |
| `test_agy_runner.py` | 157 | names only | set aside |
| `test_alert_delivery_contract.py` | 249 | full | – |
| `test_alert_delivery_phase1.py` | 205 | listed | UN-06 |
| `test_alert_delivery_phase2.py` | 221 | listed | – |
| `test_alert_direction_eod_29jun.py` | 161 | places | – |
| `test_alert_send_audit_trail.py` | 150 | listed | – |
| `test_alert_watcher.py` | 883 | listed | – |
| `test_auth_recovery.py` | 34 | full | – |
| `test_b1_consumer_health_unblocked.py` | 183 | listed | – |
| `test_b1_reconciler_mtm.py` | 148 | full | UN-03 |
| `test_backfill_closure_source_w8.py` | 247 | listed | – |
| `test_backup_retention.py` | 245 | full | – |
| `test_c2_webhook_lockdown.py` | 91 | listed | – |
| `test_c6_auth_collapse.py` | 612 | listed | – |
| `test_candle_math.py` | 506 | listed | – |
| `test_candle_store.py` | 627 | listed | – |
| `test_capture_metrics_baseline.py` | 365 | listed | – |
| `test_check1_acceptance_rows.py` | 280 | listed | – |
| `test_check1_classified_close.py` | 259 | listed | – |
| `test_check1_deferral.py` | 309 | listed | – |
| `test_check_cron_drift_content.py` | 151 | listed | – |
| `test_check_vm_state_reset_removed.py` | 134 | full | – |
| `test_clear_kill_switch.py` | 68 | listed | – |
| `test_clock_skew_probe.py` | 310 | listed | – |
| `test_closure_classifier.py` | 192 | listed | – |
| `test_closure_source_contract.py` | 173 | places | RU-03 |
| `test_cnc_gtt_adoption_fix183.py` | 290 | full | – |
| `test_cnc_gtt_monitor.py` | 305 | full | – |
| `test_cnc_gtt_slice25_p1.py` | 207 | listed | – |
| `test_cnc_gtt_slice25_p2.py` | 157 | listed | – |
| `test_cnc_gtt_step4_wiring.py` | 112 | listed | – |
| `test_config_auditor.py` | 629 | 13 of 57 | UN-06 |
| `test_config_loader.py` | 1,419 | listed | – |
| `test_config_snapshotter.py` | 258 | full | – |
| `test_control_tower_phase1a.py` | 207 | listed | – |
| `test_control_tower_phase1b.py` | 216 | listed | – |
| `test_control_tower_phase1c.py` | 147 | listed | – |
| `test_control_tower_phase1d.py` | 174 | names only | set aside |
| `test_copy_gate.py` | 212 | listed | – |
| `test_cost_calculator.py` | 503 | places | – |
| `test_critical.py` | 424 | listed | – |
| `test_cron_alerts.py` | 158 | listed | – |
| `test_cron_heartbeat_contract.py` | 99 | listed | – |
| `test_cron_officer.py` | 234 | names only | set aside |
| `test_cron_officer_phase3.py` | 174 | listed | – |
| `test_cron_officer_preflight_banner.py` | 71 | listed | – |
| `test_cron_officer_revision.py` | 347 | listed | – |
| `test_cron_officer_security.py` | 35 | listed | – |
| `test_cron_registry.py` | 298 | places | – |
| `test_daily_report.py` | 1,650 | names only | set aside |
| `test_daily_stats.py` | 62 | listed | – |
| `test_daily_symbol_stats.py` | 63 | listed | – |
| `test_daily_trade_review.py` | 1,249 | names only | set aside |
| `test_db_retention.py` | 155 | full | – |
| `test_delivery_config_independence.py` | 570 | listed | – |
| `test_delivery_config_inventory.py` | 247 | listed | – |
| `test_deploy_assert.py` | 31 | listed | – |
| `test_diary4_tier_multiplier.py` | 259 | listed | – |
| `test_drift_handler.py` | 477 | listed | – |
| `test_e1_report_config_dir.py` | 111 | names only | set aside |
| `test_e2_breakeven_sl_column.py` | 119 | listed | – |
| `test_e2_capital_tightening.py` | 434 | listed | – |
| `test_e3_hygiene.py` | 801 | listed | – |
| `test_e4_event_loop_safety.py` | 736 | listed | UN-06 |
| `test_e4_w10_pnl_contract.py` | 598 | 10 of 20 | UN-03 |
| `test_e5_cleanup.py` | 253 | listed | – |
| `test_effect_telemetry.py` | 224 | listed | – |
| `test_emergency_exit_tag_fix.py` | 124 | full | – |
| `test_entry_gate.py` | 1,331 | 13 of 55 | – |
| `test_entry_throttle.py` | 167 | places | – |
| `test_eod_broker_reconcile.py` | 181 | listed | – |
| `test_eod_lifecycle_pipeline_aware.py` | 571 | names only | set aside |
| `test_eod_squareoff.py` | 2,157 | 39 of 68 | UN-01, UN-04, RU-33 |
| `test_eod_verify_honest.py` | 142 | listed | – |
| `test_events.py` | 574 | listed | – |
| `test_evidence_contract.py` | 1,632 | names only | set aside |
| `test_exceptions.py` | 366 | listed | – |
| `test_exit_alert_sign.py` | 67 | listed | – |
| `test_f1_disk_config_floor.py` | 25 | listed | – |
| `test_f2_functional_status.py` | 74 | listed | – |
| `test_f3_cron_drift_markers.py` | 64 | listed | – |
| `test_f4_hygiene.py` | 17 | listed | – |
| `test_f6_leg_held_qty_predicate.py` | 146 | full | – |
| `test_fetch_daily_candles_indices.py` | 149 | listed | – |
| `test_fix062_token_invalidation.py` | 242 | full | – |
| `test_fix063_two_pass_eod.py` | 254 | full | – |
| `test_fix064_flag_based_reconnect.py` | 416 | listed | – |
| `test_fix065_market_hours_guard.py` | 135 | full (added) | – |
| `test_fix066_entry_offset_margin.py` | 284 | listed | – |
| `test_fix067_ms1_fresh_anchor.py` | 249 | full | – |
| `test_fix068_timeout_recovery.py` | 214 | full | – |
| `test_fix073_eod_entry_cutoff.py` | 371 | full | – |
| `test_fix074_numeric_cast.py` | 345 | listed | – |
| `test_fix075_price_drift.py` | 511 | listed | – |
| `test_fix128_circuit_breaker.py` | 385 | full | UN-07 |
| `test_fix128_daily_loss_sequence.py` | 223 | listed | UN-02 |
| `test_fix128_pnl_reconciliation.py` | 340 | listed | – |
| `test_fix128_token_monitor.py` | 236 | full | UN-07 |
| `test_fix129_cold_start_safety.py` | 160 | full | – |
| `test_fix129_graceful_shutdown.py` | 178 | full | – |
| `test_fix129_ntp_check.py` | 228 | listed | – |
| `test_fix129_order_state_validation.py` | 164 | listed | – |
| `test_fix129_rejection_handling.py` | 309 | full | UN-01 |
| `test_fix130_eod_pre_alert.py` | 170 | listed | – |
| `test_fix130_latency_tracking.py` | 222 | listed | UN-01 |
| `test_fix130_partial_fill.py` | 196 | full | – |
| `test_fix130_sl_gap_buffer.py` | 194 | listed | – |
| `test_fix130_strategy_governor.py` | 274 | full | UN-01 |
| `test_fix131_broker_costs.py` | 155 | listed | – |
| `test_fix131_config_drift.py` | 129 | full | – |
| `test_fix131_telegram_rate_limit.py` | 215 | listed | – |
| `test_fix131_wal_checkpoint.py` | 95 | listed | – |
| `test_fix132_breakeven_manager.py` | 311 | listed | – |
| `test_fix132_email_fallback.py` | 247 | listed | – |
| `test_fix132_healthcheck.py` | 217 | listed | – |
| `test_fix133_angelone_stub.py` | 90 | listed | – |
| `test_fix133_dynamic_sizing.py` | 129 | places | – |
| `test_fix133_entry_windows.py` | 69 | listed | – |
| `test_fix133_metrics.py` | 156 | listed | – |
| `test_fix133_multi_account.py` | 100 | listed | – |
| `test_fix133_replay_signals.py` | 207 | listed | – |
| `test_fix133_trade_journal.py` | 153 | names only | set aside |
| `test_fix134_backpressure.py` | 402 | listed | GU-37 |
| `test_fix134_instrument_validation.py` | 157 | listed | – |
| `test_fix134_liquidity_check.py` | 244 | full | – |
| `test_fix134_reconcile_positions.py` | 326 | listed | – |
| `test_fix134_sl_breach.py` | 296 | listed | – |
| `test_fix134_strategy_metrics.py` | 270 | places | – |
| `test_fix134_ws_reconnect.py` | 156 | listed | UN-01, UN-08 |
| `test_fix135_auto_token.py` | 277 | places | – |
| `test_fix135_eod_cleanup.py` | 346 | full | – |
| `test_fix135_fno_ban.py` | 394 | places | – |
| `test_fix135_shadow_engine.py` | 279 | listed | UN-01 |
| `test_fix135_strategy_config_validation.py` | 82 | full | – |
| `test_fix135_strategy_position_cap.py` | 150 | listed | – |
| `test_fix135_tick_volume.py` | 125 | listed | – |
| `test_fix136_batch9.py` | 468 | names only | set aside |
| `test_fix137_batch10.py` | 205 | names only | set aside |
| `test_fix140_price_movement_cancel.py` | 366 | listed | – |
| `test_fix142_final_cleanup.py` | 336 | names only | set aside |
| `test_fix148_broker_gaps.py` | 771 | listed | – |
| `test_fix164_market_open_margin_sync.py` | 285 | listed | – |
| `test_fix180.py` | 209 | listed | – |
| `test_fix181.py` | 593 | places | RU-03 |
| `test_fix190_exit_safety.py` | 157 | full | – |
| `test_fix1_carried_position_rehydrate.py` | 530 | full | – |
| `test_forward_shadow.py` | 80 | names only | set aside |
| `test_forward_shadow_empty_day.py` | 153 | names only | set aside |
| `test_fund_manager.py` | 2,512 | 27 of 85 | – |
| `test_gate8_sector_toctou.py` | 139 | full | – |
| `test_gemini_data_integrity_check.py` | 383 | names only | set aside |
| `test_gemini_log_review_hardening.py` | 109 | names only | set aside |
| `test_gemini_premarket_brief.py` | 297 | names only | set aside |
| `test_gemini_trade_coach.py` | 211 | names only | set aside |
| `test_gemini_weekly_patterns.py` | 162 | names only | set aside |
| `test_generate_crontab.py` | 158 | listed | – |
| `test_generate_screened_csv_readonly.py` | 116 | names only | set aside |
| `test_gui_secret_key.py` | 100 | names only | set aside |
| `test_h11_invalidate_token_path.py` | 169 | full | – |
| `test_h12_paper_positions_signed.py` | 224 | listed | – |
| `test_h13_token_monitor_relatch.py` | 166 | full | – |
| `test_h1_cancel_resting_exits.py` | 120 | full | – |
| `test_h2_exiting_close_release.py` | 168 | full | – |
| `test_h3_exit_retry_guard.py` | 195 | full | – |
| `test_h4_killswitch_retry_rederive.py` | 141 | full | – |
| `test_h5_killswitch_sweep_product.py` | 112 | full | – |
| `test_h7_strategy_cap_toctou.py` | 247 | full | – |
| `test_h8_shadow_tracker_strategy_column.py` | 122 | listed | – |
| `test_h9_candle_offbyone_landmine.py` | 164 | listed | – |
| `test_hard_gate.py` | 221 | 10 of 18 | – |
| `test_healthcheck_server.py` | 255 | listed | UN-08 |
| `test_holiday_calendar_reminder.py` | 408 | listed | – |
| `test_holiday_guard.py` | 155 | listed | – |
| `test_ids.py` | 407 | listed | – |
| `test_instance_lock.py` | 378 | 10 of 20 | RU-20 |
| `test_instrument_cache.py` | 436 | listed | – |
| `test_instrument_cache_integration.py` | 393 | listed | UN-01, UN-02 |
| `test_integration_screened_csv_15jul.py` | 108 | names only | set aside |
| `test_interactive_startup.py` | 317 | full | UN-01, UN-06 |
| `test_invariant.py` | 729 | listed | – |
| `test_kill_alerts_delivery_carveout.py` | 252 | listed | UN-06 |
| `test_kill_persist_timing.py` | 226 | listed | – |
| `test_kill_switch.py` | 1,311 | 35 of 48 | UN-30 |
| `test_kill_switch_product_filter.py` | 209 | full | – |
| `test_ledger2d_co_bracket.py` | 402 | listed | – |
| `test_live_feed.py` | 969 | listed | – |
| `test_liveness_probe.py` | 299 | full | – |
| `test_load_test_signals.py` | 172 | listed | – |
| `test_logger.py` | 968 | listed | – |
| `test_ma2_alert_send_deadline.py` | 426 | listed | – |
| `test_main.py` | 1,293 | 22 of 81 | RU-03, UN-06, RU-34 |
| `test_market_regime.py` | 268 | names only | set aside |
| `test_market_windows.py` | 475 | listed | – |
| `test_mc1_live_seed_rehydrate.py` | 452 | listed | UN-06 |
| `test_mc3_per_bucket_invariant.py` | 250 | listed | – |
| `test_mc5_commit_adopted_cas.py` | 261 | listed | – |
| `test_mc6_zero_multiplier_skip.py` | 152 | places | – |
| `test_mc7_release_committed_margin.py` | 266 | listed | – |
| `test_mc8_async_hardkill.py` | 801 | 15 of 27 | UN-06 |
| `test_migration_guard.py` | 115 | full | UN-30 |
| `test_migrations.py` | 534 | 5 of 15 | – |
| `test_mis_autosquareoff.py` | 849 | 23 of 48 | – |
| `test_mis_blocklist.py` | 270 | full | – |
| `test_mis_market_protection.py` | 617 | 13 of 27 | – |
| `test_mis_squareoff_notifier.py` | 501 | 9 of 23 | – |
| `test_mis_squareoff_restore_and_settle.py` | 585 | full | UN-04 |
| `test_mo1_flatten_quote_key.py` | 94 | full | – |
| `test_mo2_check4_partial_capital.py` | 322 | listed | – |
| `test_monitoring_canary.py` | 171 | listed | – |
| `test_ms3_step_timeout_bounds_caller.py` | 185 | full | – |
| `test_n907_forward_shadow_encoding.py` | 145 | names only | set aside |
| `test_ni11_c2_has_a_delivery_arm.py` | 94 | listed | – |
| `test_ni14_status_follows_severity.py` | 201 | listed | – |
| `test_ni15_baseline_survives_none.py` | 151 | listed | – |
| `test_ni17_qty_cap_guards_the_output.py` | 100 | listed | – |
| `test_ni18_constraint_reports_multiplier.py` | 105 | places | – |
| `test_ni19_segment_split_is_partial_by_design.py` | 84 | listed | – |
| `test_ni3_delivery_count_caps_are_live.py` | 119 | listed | – |
| `test_ni4_delivery_count_caps_required.py` | 129 | listed | – |
| `test_ni5_position_sizer_policy_required.py` | 172 | listed | – |
| `test_ni6_config_hash_change_is_expected.py` | 93 | listed | – |
| `test_ni9_delivery_count_caps_required.py` | 90 | listed | – |
| `test_no_outbound_network_from_tests.py` | 122 | full | – |
| `test_no_real_data_store_from_tests.py` | 92 | full | – |
| `test_nocil_clamp_fix.py` | 296 | full | – |
| `test_nocil_prefill.py` | 89 | listed | – |
| `test_one_trade_per_symbol_direction.py` | 241 | full | UN-08 |
| `test_order_manager.py` | 359 | full | – |
| `test_order_monitor.py` | 1,578 | 17 of 49 | – |
| `test_order_placer.py` | 5,139 | 47 of 126 | – |
| `test_order_placer_fix061.py` | 436 | listed | – |
| `test_order_placer_sector.py` | 82 | listed | – |
| `test_order_reconciler.py` | 3,702 | 36 of 97 | – |
| `test_order_state_machine.py` | 443 | listed | – |
| `test_output_retention.py` | 219 | listed | – |
| `test_p0_live_day1_fixes.py` | 527 | listed | – |
| `test_p1_killswitch_cancel_resting.py` | 91 | full | – |
| `test_paper_carry_blind_spot.py` | 220 | listed | – |
| `test_paper_gtt_triggers.py` | 222 | listed | – |
| `test_paper_product_fidelity.py` | 311 | listed | UN-02 |
| `test_pb01_registration.py` | 100 | listed | – |
| `test_phase17_batch2.py` | 80 | places | RU-03 |
| `test_phase17_batch3.py` | 125 | listed | UN-01 |
| `test_phase18_batch1.py` | 237 | places | UN-01 |
| `test_phase18_batch2.py` | 380 | listed | – |
| `test_phase19_batch1.py` | 223 | listed | – |
| `test_phase19_batch2.py` | 201 | listed | – |
| `test_phase19_batch3.py` | 247 | places | – |
| `test_phase21_batch1.py` | 155 | listed | – |
| `test_phase3_delivery_caps_conditional_capital.py` | 241 | full | – |
| `test_phase4_trade_type_gate.py` | 145 | listed | – |
| `test_portfolio_allocator.py` | 292 | names only | set aside |
| `test_position_sizer.py` | 1,170 | places | UN-01 |
| `test_position_sizer_delivery_contract.py` | 114 | listed | – |
| `test_preflight.py` | 441 | listed | – |
| `test_preflight_broker.py` | 234 | listed | – |
| `test_preflight_config_rest.py` | 51 | listed | – |
| `test_preflight_deliver.py` | 72 | listed | – |
| `test_preflight_engine.py` | 298 | listed | – |
| `test_preflight_groups.py` | 122 | listed | – |
| `test_preflight_parity.py` | 116 | listed | – |
| `test_preflight_render.py` | 126 | listed | – |
| `test_preflight_scanner.py` | 408 | places | – |
| `test_preflight_signals.py` | 78 | listed | – |
| `test_preflight_startup_hook.py` | 63 | listed | – |
| `test_preflight_state_security.py` | 143 | listed | – |
| `test_price_math.py` | 287 | 8 of 21 | – |
| `test_product_resolver.py` | 270 | listed | – |
| `test_quality_scorer.py` | 332 | places | UN-08 |
| `test_ramcoind_dup_exit_fix.py` | 542 | full | UN-03 |
| `test_rate_limiter.py` | 498 | listed | UN-01 |
| `test_real_artifact_dir_guard.py` | 129 | full | – |
| `test_reconciler_co_refusal.py` | 233 | names only | set aside |
| `test_reconciler_product_filter.py` | 257 | full | – |
| `test_reconstruct_excursions.py` | 321 | listed | – |
| `test_refresh_instruments.py` | 255 | listed | – |
| `test_refresh_instruments_assert.py` | 49 | listed | – |
| `test_registry_seed_state_split.py` | 274 | listed | – |
| `test_revert_temp_config.py` | 159 | listed | – |
| `test_risk_engine.py` | 1,516 | 23 of 49 | UN-01 |
| `test_s1_market_day_guard.py` | 192 | places | – |
| `test_s4_webhook_degrade.py` | 115 | listed | UN-06 |
| `test_s5_benign_functional.py` | 97 | listed | – |
| `test_scheduled_kill_severity.py` | 202 | listed | – |
| `test_scheduled_report_severity.py` | 144 | listed | – |
| `test_schema_version_failfast.py` | 111 | listed | – |
| `test_secondary_screener.py` | 600 | 4 of 24 | – |
| `test_secret_scan.py` | 150 | listed | – |
| `test_security_monitor.py` | 463 | listed | – |
| `test_security_monitor_realert.py` | 340 | listed | – |
| `test_sentinel_isolation.py` | 49 | full | – |
| `test_sentinel_retention_scope.py` | 79 | listed | – |
| `test_service_window_config.py` | 239 | listed | – |
| `test_shadow_tracker.py` | 1,612 | listed | – |
| `test_signal_alert_capital_vocabulary.py` | 155 | listed | – |
| `test_signal_processor.py` | 2,500 | 19 of 79 | UN-03 |
| `test_signal_status_classification.py` | 212 | names only | set aside |
| `test_slice1_rr_aftercheck.py` | 642 | listed | – |
| `test_slice2_strategy_control.py` | 428 | listed | UN-03 |
| `test_slippage_control.py` | 294 | listed | – |
| `test_slippage_engine.py` | 398 | listed | – |
| `test_slippage_recorder.py` | 295 | listed | – |
| `test_smart_tgt_manager.py` | 1,981 | listed | – |
| `test_sr_anchors.py` | 253 | places | – |
| `test_sr_detector_backfill.py` | 126 | places | – |
| `test_sr_detector_fetch.py` | 108 | places | – |
| `test_sr_detector_observer.py` | 246 | listed | – |
| `test_sr_detector_units.py` | 199 | full | – |
| `test_sr_level_export.py` | 86 | places | – |
| `test_sr_v2_continue.py` | 246 | listed | – |
| `test_sr_v2_divert.py` | 256 | listed | – |
| `test_sr_v2_market_path.py` | 123 | listed | – |
| `test_sr_v2_monitor.py` | 206 | full | UN-04 |
| `test_sr_v2_retest_confirm.py` | 171 | listed | – |
| `test_sr_v2_zone_cache.py` | 118 | full | – |
| `test_startup_checks.py` | 1,606 | 24 of 67 | UN-04 |
| `test_state_store.py` | 2,366 | 24 of 84 | – |
| `test_step_executor.py` | 647 | 12 of 51 | UN-01 |
| `test_strategies.py` | 685 | 14 of 37 | – |
| `test_strategy_direction_routing.py` | 35 | listed | – |
| `test_strategy_registry_officer.py` | 137 | places | – |
| `test_structure_exit_manager.py` | 565 | listed | – |
| `test_system_manager.py` | 364 | listed | – |
| `test_system_manager_deployed_tree.py` | 161 | listed | – |
| `test_system_manager_security.py` | 98 | listed | – |
| `test_t2_broker_error_classification.py` | 157 | listed | – |
| `test_t2_ensure_flat.py` | 238 | listed | TS-01 |
| `test_t2_limit_paths.py` | 196 | listed | – |
| `test_t4_deploy_preflight.py` | 121 | listed | – |
| `test_telegram_notifier.py` | 990 | listed | – |
| `test_terminal_state_write_guard.py` | 418 | full | UN-30 |
| `test_tgt_retry.py` | 641 | 16 of 25 | – |
| `test_tick2_pipeline_scoped_daily_gate.py` | 300 | full | – |
| `test_tick_failsafe_snap.py` | 158 | full | UN-03 |
| `test_time_authority.py` | 458 | listed | – |
| `test_time_authority_sweep.py` | 164 | listed | – |
| `test_unit3a_leverage_validation.py` | 304 | listed | – |
| `test_v3_chain.py` | 301 | names only | set aside |
| `test_v3_eod_route.py` | 129 | listed | – |
| `test_v3_hardgate_parity.py` | 119 | names only | set aside |
| `test_v3_pb01_e2e.py` | 117 | names only | set aside |
| `test_v3_pb01_entry.py` | 242 | names only | set aside |
| `test_v3_pb01_gates_score.py` | 211 | names only | set aside |
| `test_v3_pb01_runner.py` | 159 | names only | set aside |
| `test_v3_strategy_taxonomy.py` | 101 | listed | – |
| `test_v3_watchlist_capture.py` | 164 | names only | set aside |
| `test_w8_closure_source_writer.py` | 194 | listed | – |
| `test_webhook_receiver.py` | 2,042 | 17 of 71 | UN-02, UN-07 |
| `test_zerodha_adapter.py` | 2,371 | 22 of 86 | UN-06 |
| `test_zerodha_login.py` | 265 | listed | – |

#### Group 7: `tests/core/` (1 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `tests/core/test_config_validator.py` | 238 | listed | UN-01 |

#### Group 8: Data files (5 files)

| File | Lines | Read for the STUDY | Records of the AUDIT that name it |
|---|---|---|---|
| `tests/fixtures/reference_data/index_members/fno_symbols.csv` | 3 | full | – |
| `tests/fixtures/reference_data/index_members/nifty_bank.csv` | 3 | full | – |
| `tests/fixtures/reference_data/index_members/nifty_it.csv` | 3 | full | – |
| `tests/fixtures/reference_data/index_members/nifty_private_bank.csv` | 2 | full | – |
| `tests/fixtures/reference_data/security_master_small.csv` | 6 | full | – |

### 2.2 Unit test files in which the AUDIT read single places beyond the STUDY

D-80 (D2) lets a file go deeper for a documented contradiction, a critical path or a material risk. In each of these only the named place was read, not the file.

| File | Read for the STUDY | Reason and record |
|---|---|---|
| test_phase17_batch3.py | listed | tests without a check (UN-01) |
| test_rate_limiter.py | listed | tests without a check (UN-01) |
| test_fix135_shadow_engine.py | listed | tests without a check (UN-01) |
| tests/core/test_config_validator.py | listed | tests without a check (UN-01) |
| test_instrument_cache_integration.py | listed | check under a condition, copy of a rule (UN-01, UN-02) |
| test_fix130_latency_tracking.py | listed | check under a condition (UN-01) |
| test_fix134_ws_reconnect.py | listed | check under a condition (UN-01) |
| test_fix128_daily_loss_sequence.py | listed | critical path: reaction to the daily loss (UN-02) |
| test_paper_product_fidelity.py | listed | copy of a filter (UN-02) |
| test_slice2_strategy_control.py | listed | paper and live by label (UN-03) |
| test_fix134_backpressure.py | listed | a repair that a source asks for (GU-37) |
| test_e4_event_loop_safety.py | listed | doubt about row TF-097 (note M-12) |
| test_mc1_live_seed_rehydrate.py | listed | tests that read the text of `main.py` (UN-06) |
| test_t2_ensure_flat.py | listed | critical path: the real-order script (TS-01) |
| test_t2_limit_paths.py | listed | critical path: the real-order script; names of the tests only (TS-01) |
| test_fix133_replay_signals.py | listed | the replay (TS-03) |
| test_load_test_signals.py | listed | the load test (TS-05) |
| test_phase4_trade_type_gate.py | listed | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); the test at L104 is one of the 31 on which the two counts differ, and had to be read to say which count is right (UN-01): it does check |
| test_instrument_cache.py | listed | possible material risk only: Claude's own program marked the test at L360-383 for a check that swallows its error (the pattern of EE-04); nothing found. No contradiction and no point of the STUDY led here: **OPEN FOR RAMA** (AUDIT, section 15.5) |
| test_invariant.py | listed | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); 12 of the 72 stand here and had to be read to say which count is right: 11 do check, one does not (L634, one of the 41 of UN-01) |
| test_paper_gtt_triggers.py | listed | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); the test at L162 is one of the 72 and had to be read to say which count is right: it holds no check and stays among the 41 of UN-01 |
| test_ni4_delivery_count_caps_required.py | listed | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); the test at L92 is one of the 31 on which the two counts differ, and had to be read to say which count is right (UN-01): it does check |
| test_delivery_config_independence.py | listed | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); the test at L408 is one of the 31 on which the two counts differ, and had to be read to say which count is right (UN-01): it does check |
| test_clock_skew_probe.py | listed | documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); the test at L260 is one of the 31 on which the two counts differ, and had to be read to say which count is right (UN-01): it does check |
| test_kill_alerts_delivery_carveout.py | listed | contradiction with the first version of UN-06, which knew only tests that read the text of `main.py`; L45-140, read in the second reading (UN-06) |

For UN-06 a program listed the lines in which 18 test files use `main.py`; these files were not read, but for the places named in the records and above.

In files that the STUDY had read in part or by places, further single tests were read for UN-01 to UN-07: `test_position_sizer.py`, `test_step_executor.py`, `test_strategies.py`, `test_secondary_screener.py`, `test_mis_autosquareoff.py`, `test_fund_manager.py`, `test_closure_source_contract.py`, `test_fix181.py`, `test_phase17_batch2.py`, `test_instance_lock.py`, `test_main.py` and `test_migrations.py`.

## 3. Points and UNKNOWN / NOT ESTABLISHED items of the STUDY

### 3.1 The 22 points

| Point | Answered in | Result |
|---|---|---|
| A19-P001 | RU-01, RU-02, RU-30; note M-01 | The runner differs from the rule in use, and nothing stops a push. It does not hide the reasons of failures. |
| A19-P002 | RU-03, RU-20 | At least nine tests bound to fail; seven causes named, two open. Three, not four, of the stale unit tests are named for the way to the order; the fourth is the receiver's setting. |
| A19-P003 | RU-01, GU-01 | 41 test functions; two of them would have failed. |
| A19-P004 | GU-02, GU-01, GU-30 to GU-33 | Confirmed, with two more ways (renaming or deleting a file, a name bound before). For `config/` no source asks for a guard. |
| A19-P005 | EE-01, EE-02 | Confirmed: only prices were built. |
| A19-P006 | EE-03, EE-04, EE-31 to EE-33 | Confirmed for scenarios 2, 4, 6 and 7 and for two tests of the full flow; scenarios 1, 3 and 5 are exact. |
| A19-P007 | UN-01, UN-03 | Confirmed, with more places; the count is corrected (note M-04). |
| A19-P008 | UN-04 | Confirmed for the four cases read again. |
| A19-P009 | UN-05 | 15 assert the reported behaviour or a part of it, three do not (note M-02). |
| A19-P010 | UN-06, UN-02 | Confirmed; a small group of tests reads the text of `main.py`, and 15 files besides `test_main.py` run single functions of it. |
| A19-P011 | UN-07, EE-05 | Confirmed, with three more tests; the case in the integration tests is a KNOWN DEFECT (provisional). |
| A19-P012 | XT-01, XT-02 | Confirmed. |
| A19-P013 | XS-01, XS-02 | Confirmed; CT-117 added; one residue in a commit message (HISTORICAL). |
| A19-P014 | XS-03, GU-34, GU-35 | Confirmed for four scenarios. |
| A19-P015 | XT-03 to XT-09, XT-11, XT-14, XT-16, XT-17, XT-30 | Confirmed; three new causes (time window, log files, missing table). |
| A19-P016 | XT-15 | Confirmed. |
| A19-P017 | XS-09 | Confirmed as HISTORICAL; more steps of the plan are missing in the report. |
| A19-P018 | TS-01, TS-02, TS-30 to TS-33 | Confirmed; the second day and the verdict of the first evening added. |
| A19-P019 | TS-03, TS-04, TS-34 | Confirmed; the global limit is never applied. |
| A19-P020 | TS-05 | Confirmed; A06 had recorded two of the parts. |
| A19-P021 | TS-06 | Confirmed; stays beside A06 WI-08. |
| A19-P022 | CV-01, CV-20 | Confirmed. |

### 3.2 The 7 UNKNOWN / NOT ESTABLISHED items

| Item | Carried in | Result |
|---|---|---|
| RN-U001 | RU-20 | stays UNKNOWN |
| SC-U001 | TS-20 | stays UNKNOWN; three legacy texts added (HISTORICAL) |
| CR-U001 | XS-20 | stays UNKNOWN; one legacy text added (HISTORICAL) |
| UT-U001 | UN-20 | stays UNKNOWN |
| UT-U002 | RU-20 | stays UNKNOWN |
| FI-U001 | CV-20, RU-20 | stays UNKNOWN |
| PI-U001 | UN-20 | stays UNKNOWN |

## 4. The 98 items of other topics

Every item keeps its ID, owner, classification and status in its own record; nothing is raised again. "Looked at again": the place in the test or script was read again for this AUDIT, and the STUDY's statement is right where nothing else is said. "As in the STUDY": not read again.

| Ref | Item | Owner's class; status | In this AUDIT |
|---|---|---|---|
| PI-001 | A02 F-16 | ISSUE; AGREED | looked at again: right |
| PI-002 | A02 K-02 | ISSUE; AGREED | looked at again: right |
| PI-003 | A02 K-07 | ISSUE; AGREED in part; OPEN QUESTION in part | looked at again: right |
| PI-004 | A03 D-05 | ISSUE; AGREED | looked at again: right |
| PI-005 | A03 D-13 | ISSUE; AGREED | looked at again: right |
| PI-006 | A03 U-24 | ISSUE; AGREED | as in the STUDY |
| PI-007 | A03 U-25 | ISSUE; AGREED | looked at again: right |
| PI-008 | A03 U-28 | UNKNOWN; no treatment | looked at again: right |
| PI-009 | A03 Y-36 | MATCH; no register row | looked at again: right |
| PI-010 | A03 G-29 | UNKNOWN; no treatment | as in the STUDY |
| PI-011 | A04 CL-10 | ISSUE; AGREED | looked at again: right |
| PI-012 | A04 CL-12 | ISSUE; AGREED | looked at again: right |
| PI-013 | A04 CL-14 | ISSUE; AGREED | looked at again: right |
| PI-014 | A04 CL-15 | ISSUE; AGREED | looked at again: right |
| PI-015 | A04 TT-03 | ISSUE; AGREED | as in the STUDY |
| PI-016 | A04 TT-38 | MATCH; no register row | looked at again: right |
| PI-017 | A04 OA-27 | UNKNOWN; no treatment | as in the STUDY |
| PI-018 | A04 CS-26 | MATCH; no register row | looked at again: right |
| PI-019 | A04 RL-05 | ISSUE; AGREED | as in the STUDY |
| PI-020 | A04 RL-06 | ISSUE; AGREED | looked at again: right |
| PI-021 | A04 MO-03 | ISSUE, KNOWN DEFECT (provisional); AGREED | as in the STUDY |
| PI-022 | A04 MO-09 | ISSUE, KNOWN DEFECT (provisional); AGREED | as in the STUDY |
| PI-023 | A04 PR-17 | MATCH; no register row | looked at again: right |
| PI-024 | A04 CG-04 | ISSUE; AGREED | as in the STUDY |
| PI-025 | A04 CG-21 | MATCH; no register row | looked at again: right |
| PI-026 | A05 XC-04 | ISSUE; AGREED | as in the STUDY |
| PI-027 | A05 XC-06 | ISSUE; AGREED | as in the STUDY |
| PI-028 | A06 WI-08 | ISSUE; AGREED | looked at again: right |
| PI-029 | A06 ET-08 | ISSUE; AGREED | looked at again: right |
| PI-030 | A06 CK-07 | ISSUE; AGREED | as in the STUDY |
| PI-031 | A06 CK-08 | ISSUE; AGREED | as in the STUDY |
| PI-032 | A07 SL-04 | UNKNOWN; no treatment | as in the STUDY |
| PI-033 | A07 SL-08 | ISSUE; AGREED | as in the STUDY |
| PI-034 | A07 SL-22 | ISSUE; AGREED | as in the STUDY |
| PI-035 | A07 SL-24 | ISSUE; Covered by A03 E-08's agreed treatment | as in the STUDY |
| PI-036 | A07 SR-03 | ISSUE; AGREED | as in the STUDY |
| PI-037 | A07 SR-04 | ISSUE; AGREED | as in the STUDY |
| PI-038 | A07 SR-17 | UNKNOWN; no treatment | as in the STUDY |
| PI-039 | A07 SR-30 | MATCH; no register row | as in the STUDY |
| PI-040 | A07 SX-04 | ISSUE; AGREED | looked at again: right |
| PI-041 | A07 SX-11 | ISSUE; AGREED | looked at again: right, but for one detail (AUDIT, note M-14) |
| PI-042 | A07 SX-29 | MATCH; no register row | as in the STUDY |
| PI-043 | A07 QS-02 | ISSUE; AGREED | as in the STUDY |
| PI-044 | A07 QS-06 | ISSUE; AGREED | as in the STUDY |
| PI-045 | A07 HG-04 | ISSUE; AGREED | as in the STUDY |
| PI-046 | A07 HG-06 | ISSUE; AGREED | as in the STUDY |
| PI-047 | A07 HG-12 | ISSUE; Covered by A02 T-20's and A06 PQ-08's agreed treatments | as in the STUDY |
| PI-048 | A07 EG-02 | ISSUE; AGREED | as in the STUDY |
| PI-049 | A07 EG-06 | ISSUE; Covered by A03 Q-11's and A06 EV-11's agreed treatments | as in the STUDY |
| PI-050 | A07 EG-15 | UNKNOWN; no treatment | as in the STUDY |
| PI-051 | A07 EG-27 | MATCH; no register row | as in the STUDY |
| PI-052 | A07 XS-04 | UNKNOWN; no treatment | as in the STUDY |
| PI-053 | A07 XS-24 | MATCH; no register row | as in the STUDY |
| PI-054 | A08 CZ-01 | ISSUE; AGREED | looked at again: right |
| PI-055 | A08 CZ-02 | ISSUE; AGREED | looked at again: right |
| PI-056 | A08 CZ-05 | UNKNOWN; no treatment | as in the STUDY |
| PI-057 | A08 CZ-10 | ISSUE; AGREED | looked at again: right |
| PI-058 | A08 CZ-14 | ISSUE; AGREED | as in the STUDY |
| PI-059 | A08 FC-01 | ISSUE; AGREED | as in the STUDY |
| PI-060 | A08 FC-02 | ISSUE; AGREED | as in the STUDY |
| PI-061 | A08 FC-03 | ISSUE; AGREED | looked at again: right |
| PI-062 | A08 FC-04 | ISSUE; AGREED | looked at again: right |
| PI-063 | A08 FC-05 | UNKNOWN; no treatment | as in the STUDY |
| PI-064 | A08 FC-06 | ISSUE, KNOWN DEFECT (provisional); AGREED | as in the STUDY |
| PI-065 | A08 FC-07 | ISSUE, KNOWN DEFECT (provisional); AGREED | as in the STUDY |
| PI-066 | A08 FC-14 | UNKNOWN; no treatment | as in the STUDY |
| PI-067 | A08 VO-02 | UNKNOWN; no treatment | as in the STUDY |
| PI-068 | A08 VO-04 | ISSUE; AGREED | as in the STUDY |
| PI-069 | A08 VO-07 | ISSUE; AGREED | looked at again: right |
| PI-070 | A08 VO-08 | ISSUE; AGREED | as in the STUDY |
| PI-071 | A08 RT-01 | ISSUE; AGREED | looked at again: right |
| PI-072 | A08 RT-03 | ISSUE; AGREED | as in the STUDY |
| PI-073 | A08 RT-05 | ISSUE; AGREED | as in the STUDY |
| PI-074 | A08 SC-01 | ISSUE, KNOWN DEFECT (provisional); AGREED | as in the STUDY |
| PI-075 | A08 SC-04 | ISSUE; AGREED | as in the STUDY |
| PI-076 | A08 SC-17 | MATCH; no register row | as in the STUDY |
| PI-077 | A08 XW-24 | MATCH; no register row | as in the STUDY |
| PI-078 | A09 PD-05 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-079 | A09 PD-06 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-080 | A09 PD-15 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-081 | A09 PS-01 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-082 | A09 PS-03 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-083 | A09 PS-04 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-084 | A09 PS-18 | MATCH; no register row | as in the STUDY |
| PI-085 | A09 RE-03 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-086 | A09 RE-04 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-087 | A09 RE-15 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-088 | A09 GA-01 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-089 | A09 GA-05 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-090 | A10 AS-04 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-091 | A10 AS-11 | ISSUE; OPEN QUESTION | as in the STUDY |
| PI-092 | A11 GT-27 | UNKNOWN; no treatment | looked at again: right |
| PI-093 | A11 GT-28 | UNKNOWN; no treatment | looked at again: right |
| PI-094 | A16 JR-01 | ISSUE; AGREED | as in the STUDY |
| PI-095 | A16 SD-30 | MATCH; no register row | as in the STUDY |
| PI-096 | A16 CW-13 | ISSUE; AGREED | as in the STUDY |
| PI-097 | A17 SG-P11 | hand-off; no register row | as in the STUDY |
| PI-098 | A17 HD-P01 | pointer; no register row | as in the STUDY |

The four entries of the Open Issues Register that name A19 (A03-11, A03-46, A04-06, A04-28) stay OPEN (AUDIT, section 15.4).
