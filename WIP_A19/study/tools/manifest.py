"""manifest.py: writes the A19 manifest (D-80, A2) for the twelve areas from the inventory and the registers.
Input: inventory.json (inventory.py's output) and the Audit Findings Register (afr.py). It reads no test text."""
import json, re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import afr, qual
INV = {r["path"].split("/")[-1]: r for r in json.load(open(sys.argv[1])) if "/unit/" in r["path"]}
R = {(r["topic"], r["id"]): r for r in afr.rows()}
W = None   # whole file
A = [
("Order placement and order states",
 "A03 R-04, A03 E-09, A04 MO-03, A04 MO-09, A10 AS-08", "A10 AE-16",
 [("A10 AE-07",1),("A10 AL-01",2),("A10 AL-02",2),("A10 AL-03",2),("A04 MO-02",4)],
 "A04 MO-04 (4), A04 MO-05 (4), A04 MO-13 (4), A10 AS-02 (4), A10 AL-07 (4), A10 AX-01 (4)",
 [("test_order_placer.py", r"db_persist_failure|cancel_failure_during|cancel_order_returning|fill_for_unknown|place_entry_calls|place_entry_tracks|order_monitor_(complete|cancelled|rejected)_updates|partial_fill_updates|TestRehydrateFillMap|fix01[67]|placer_(retries|gives_up|does_not)|protocol_reject_only|broker_failure_sets|reservation_released_on|fill_event_commits"),
  ("test_order_monitor.py", r"status_(complete|partial|cancelled|rejected)|partial_then_complete|fill_timeout_cancel|fix024|fix071|fix028|unknown_status"),
  ("test_order_manager.py", W),("test_a1e1_orphan_recovery.py", W),("test_fix068_timeout_recovery.py", W),("test_fix073_eod_entry_cutoff.py", W),
  ("test_fix129_rejection_handling.py", W),("test_fix130_partial_fill.py", W),("test_mis_blocklist.py", W)]),
("Reconciliation and broker state",
 "", "A12 AR-28, A12 AR-29, A12 AR-44, A12 AR-46",
 [("A12 AR-11",1),("A12 AR-16",1),("A12 AR-18",1),("A12 AR-25",1),("A12 AR-26",1)],
 "A12 AR-27 (1), A12 AR-10 (2), A12 AR-12 (2), A12 AR-17 (2), A12 AR-02 (4), A12 AR-04 (4), A12 AR-06 (4), A12 AR-13 (4), A12 AR-20 (4), A12 AR-22 (4), A12 AR-07 (5), A12 AR-51 (5), A12 EJ-02 (5), A12 EJ-03 (5)",
 [("test_order_reconciler.py", r"check1_manual_close(?!.*short)|check2|check4|check9|g5b|fix008|rc11|fix186_sweep|fixb_"),
  ("test_reconciler_product_filter.py", W),("test_ramcoind_dup_exit_fix.py", W),("test_a1e1_recovery_matrix.py", r"TestRecoveryMatrix|timeout_absent|timeout_complete_commit"),
  ("test_emergency_exit_tag_fix.py", W),("test_mo1_flatten_quote_key.py", W),("test_fix129_cold_start_safety.py", W)]),
("Capital, sizing and risk limits",
 "", "A09 PD-06, A09 PD-11, A09 PD-14, A09 RE-02, A09 RE-03, A09 RE-04, A09 RE-15, A09 RE-28, A09 FL-01, A09 FL-03, A09 FL-13, A09 FL-15, A09 LR-06, A09 LR-17, A09 GA-01",
 [("A09 RE-11",3),("A09 FL-16",3),("A09 LR-08",3),("A09 LR-10",3),("A04 CG-07",4)],
 "A04 CG-08 (4), A09 LR-01 (4), A09 LR-04 (4), A09 LR-05 (4), A09 FL-12 (4)",
 [("test_fund_manager.py", r"rehydrate|commit_(full|partial|higher)|release_used_(profit|loss)|fix035|b1_"),
  ("test_risk_engine.py", r"open_positions|fix185|daily_trades|bugb|duplicate|fix019|b1_|fix035"),
  ("test_fix1_carried_position_rehydrate.py", W),("test_h7_strategy_cap_toctou.py", W),("test_tick2_pipeline_scoped_daily_gate.py", W),
  ("test_phase3_delivery_caps_conditional_capital.py", W),("test_one_trade_per_symbol_direction.py", W),("test_fix130_strategy_governor.py", W),
  ("test_b1_reconciler_mtm.py", W),("test_fix067_ms1_fresh_anchor.py", W),("test_nocil_clamp_fix.py", W),
  ("test_price_math.py", r"(?i)clamp"),("test_e4_w10_pnl_contract.py", r"cost|fails_open|unwired|check4")]),
("Protection and exits",
 "", "A11 RQ-06, A11 RQ-26, A11 XF-22, A11 GT-13, A11 GT-18",
 [("A11 FP-36",1),("A11 RQ-13",1),("A11 RQ-16",1),("A11 RQ-20",1),("A11 XF-30",1)],
 "A11 LC-02 (1), A11 LC-03 (1), A11 FP-06 (2), A11 FP-08 (2), A11 RQ-01 (2), A11 RQ-14 (2), A11 RQ-17 (2), A11 RQ-23 (2), A11 XF-19 (2), A11 GT-20 (2), A11 GT-21 (2), A11 GT-25 (2), A04 CS-01 (4), A11 FP-04 (4), A11 RQ-50 (4), A11 XF-18 (4), A11 XF-26 (4), A11 XF-27 (4), A11 GT-16 (4), A11 LC-25 (4), A11 RQ-22 (5), A11 XF-32 (5), A11 LC-08 (5)",
 [("test_tgt_retry.py", r"place_tgt|retry_|manager_(skip|placed|gives)|crash_loop"),("test_h3_exit_retry_guard.py", W),("test_h1_cancel_resting_exits.py", W),("test_h2_exiting_close_release.py", W),
  ("test_fix190_exit_safety.py", W),("test_tick_failsafe_snap.py", W),("test_cnc_gtt_monitor.py", W),("test_cnc_gtt_adoption_fix183.py", W),
  ("test_f6_leg_held_qty_predicate.py", W),("test_order_placer.py", r"TestBl7dExitFillHandling|limit_triple_sl_fail|place_exits")]),
("Kill switch, circuit breakers and recovery",
 "A04 RL-03", "A13 KE-04, A13 KE-09, A13 RV-10",
 [("A13 KE-07",1),("A13 KE-11",1),("A13 KE-16",1),("A13 KE-08",2),("A13 KE-10",2)],
 "A13 KE-12 (2), A13 KE-21 (2), A13 BK-06 (2), A13 RV-06 (2), A13 RV-07 (2), A04 AU-09 (3; taken in area 7), A04 MO-07 (3), A04 CS-03 (3), A13 KE-01 (3), A13 KE-02 (3), A13 KE-03 (3), A13 KE-05 (3), A13 KE-06 (3), A13 BK-03 (3), A13 BK-08 (3), A13 RV-01 (3), A13 RV-02 (3), A13 RV-03 (3), A13 RV-04 (3), A13 RV-13 (3), A13 KE-17 (5), A13 KE-18 (5), A13 BK-07 (5), A13 RV-15 (5)",
 [("test_kill_switch.py", r"record_|hard_kill|startup_recovery|clear_stale|auto_clear|mc4|auto_trip|persistence|soft_kill"),
  ("test_mc8_async_hardkill.py", r"test_(a_|a2|b_|b2|c_|c3|c4|d2|d3|f_|f2|f4|g2|g4|g5)"),("test_h4_killswitch_retry_rederive.py", W),("test_h5_killswitch_sweep_product.py", W),
  ("test_p1_killswitch_cancel_resting.py", W),("test_kill_switch_product_filter.py", W),("test_liveness_probe.py", W),
  ("test_fix129_graceful_shutdown.py", W),("test_fix128_circuit_breaker.py", W)]),
("End of day and square-off",
 "A03 P-01, A12 AM-02, A12 AM-06, A12 EQ-13, A12 EQ-21, A14 DV-01", "A12 AM-08, A12 EQ-02, A12 EQ-09, A12 EQ-19, A12 EQ-28",
 [("A12 AM-03",1),("A12 AM-04",1),("A12 AM-05",1),("A12 AM-07",1),("A12 AM-15",1)],
 "A12 EQ-03 (1), A12 EQ-05 (1), A12 EQ-06 (1), A12 EQ-08 (1), A12 EQ-18 (1), A12 EQ-20 (1), A12 EQ-26 (1), A12 EQ-27 (1), A14 OW-04 (1), A12 EQ-07 (3), A04 MO-17 (3), A12 EQ-17 (4), A12 AM-14 (5), A12 EQ-25 (5), A14 JN-06 (5), A12 EJ-05 (5), A12 EJ-09 (5), A12 EJ-15 (5)",
 [("test_eod_squareoff.py", r"kill_switch|pending_|cancel_|fire_now|restart|raise_resets|b1_|fix015|residual|exit_broker|log_row|log_counts|order_monitor_track"),
  ("test_fix063_two_pass_eod.py", W),("test_mis_autosquareoff.py", r"product_boundary|cancel|unverified|resting_order|failure|verification|late|retries|deadline|budget|mutation|wiring|f_sink|25|cutoff|remaining"),("test_mis_squareoff_restore_and_settle.py", W),("test_mis_squareoff_notifier.py", r"_E_|_E2|partial|both_failed|provider|_F_|_F2|recipient|mutation"),
  ("test_state_store.py", r"eod_squareoff_log|pending_intraday|open_intraday")]),
("Broker adapter and login",
 "A04 RD-01", "",
 [("A04 OA-16",1),("A04 AU-09",3),("A04 OA-08",4),("A04 RD-05",4),("A04 RD-06",4)],
 "A04 OA-17 (4)",
 [("test_zerodha_adapter.py", r"place_order_(success|kite|token|network|qty)|cancel_order|modify_order|get_positions_returns_list|get_margins_(returns|flat)|get_quote_returns|rate_limiter|bl6"),
  ("test_mis_market_protection.py", r"adapter|existing_callers|pass_1_submits|query_failure|observed_complete|position_reread|flat_on|blocked"),("test_fix128_token_monitor.py", W),("test_h13_token_monitor_relatch.py", W),("test_auth_recovery.py", W)]),
("Startup, restart and market time",
 "A01 C1, A01 C2, A01 C3, A01 C9, A01 C10g, A01 M-33, A01 S-11, A01 S-39", "",
 [("A01 C17",1),("A01 C18",1),("A01 C41",3),("A02 V-06",3),("A12 AR-23",4)],
 "A04 CS-08 (4; the same wiring as A12 AR-23), A01 M-08 (4)",
 [("test_startup_checks.py", r"detect_|market_holiday|config_hash|instrument_cache|run_all_halt|missing_config"),
  ("test_main.py", r"mode_invalid|invalid_mode|halt_|startup_checks_failure|config_hash|crash_scenario|reconciler_kill|startup_reconciliation|TestShutdown|TestFix189"),
  ("test_fix062_token_invalidation.py", W),("test_h11_invalidate_token_path.py", W),("test_interactive_startup.py", W),("test_account_registry.py", r"missing|empty|raises|valid_csv"),
  ("test_config_snapshotter.py", W),("test_fix131_config_drift.py", W),("test_fix135_strategy_config_validation.py", W),
  ("test_config_auditor.py", r"(?i)a5|a3|probe|leverage|group_b|raise|error|swallow|skip")]),
("Signal intake",
 "A06 PQ-07, A14 NC-01", "",
 [("A06 WI-03",1),("A06 WD-04",1),("A06 WD-07",1),("A06 PQ-04",1),("A06 EV-04",4)],
 "A06 EV-01 (4), A06 EV-03 (4), A06 EV-05 (4), A06 EV-08 (4)",
 [("test_webhook_receiver.py", r"ms2|p3s14|in_flight|sweeper|fix036|queue_full|duplicate|different_scanner|fix011"),
  ("test_signal_processor.py", r"stop_drains|order_placer_raises|unexpected_exception|a2_|fix007|fix048|expired|concurrent_shutdown|in_flight"),
  ("test_gate8_sector_toctou.py", W),("test_alert_delivery_contract.py", W)]),
("Strategy screening and hard gate",
 "A02 T-01, A07 SX-10, A08 FC-06, A08 FC-07", "A08 RT-01",
 [("A02 T-02",1),("A07 EG-01",1),("A07 RP-03",1),("A02 K-29",3),("A07 RP-09",3)],
 "A02 T-04 (1), A07 SX-03 (1), A07 SR-06 (4)",
 [("test_strategies.py", r"validate_strategy|scan_|corrupt|load_all|loader_empty"),("test_step_executor.py", r"step1_|step8|fix043|exception|does_not_raise"),("test_ms3_step_timeout_bounds_caller.py", W),
  ("test_entry_gate.py", r"add_|b2_|price_hit_long|poll_loop"),("test_secondary_screener.py", r"circuit|exception|quote_fn"),
  ("test_hard_gate.py", r"gate_"),("test_sr_v2_zone_cache.py", W),("test_sr_v2_monitor.py", W),("test_sr_detector_units.py", W),("test_fix134_liquidity_check.py", W)]),
("Database and migrations",
 "A03 J-06, A03 J-12, A03 U-03, A03 U-07, A03 U-12, A03 U-13, A03 U-14, A03 Z-02", "",
 [("A03 Q-08",2),("A03 R-02",4),("A03 R-05",4),("A03 R-07",4),("A03 Z-01",4)],
 "A03 P-05 (4), A03 P-11 (4), A03 Q-06 (4), A03 U-06 (4), A03 H-13 (4)",
 [("test_migrations.py", r"fresh_build_is|preserves|idempotent|failsafe|converge"),("test_migration_guard.py", W),("test_terminal_state_write_guard.py", W),("test_backup_retention.py", W),("test_db_retention.py", W),
  ("test_check_vm_state_reset_removed.py", W),("test_fix133_trade_journal.py", W),("test_fix135_eod_cleanup.py", W),("test_gemini_premarket_brief.py", W),
  ("test_state_store.py", r"schema|transaction|fm_ledger|foreign_keys|stuck_exiting|revert_exiting|manually_closed")]),
("The tests that keep a test run away from the network and from real data",
 "", "", [], "",
 [("test_no_outbound_network_from_tests.py", W),("test_no_real_data_store_from_tests.py", W),("test_real_artifact_dir_guard.py", W),
  ("test_sentinel_isolation.py", W),("test_instance_lock.py", r"TestSingle|TestLockSocket|TestIntegration")]),
]
LAW = {1:"[1] a real order can be sent, repeated, missed or wrongly cancelled",2:"[2] a position can stand without its protection",3:"[3] a capital or risk limit or the kill switch can be passed by",4:"[4] the record of money or positions can differ from the broker's",5:"[5] one of these can happen without an alert"}
def ids(s): return [tuple(x.strip().split()) for x in s.split(",") if x.strip()]
def short(t, n=210):
    t = re.sub(r"\*\*|KNOWN DEFECT( \(provisional\)| \(latent\))?: |\(AUDIT line \d+\)", "", t).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " ..."
def key(x): return x if isinstance(x, tuple) else tuple(x.split())
def S(o): return {(t, i) for t in o for i in o[t]} if isinstance(o, dict) else {key(x) for x in o}
def main():
    out, seen, tot, files = [], set(), 0, {}
    for n, (nm, g, c, iss, left, fl) in enumerate(A, 1):
        out.append(f"\n## Area {n}. {nm}\n\n**KNOWN DEFECT, given (provisional):**" + ("" if g else " none in the approved records."))
        for k in ids(g):
            assert k in S(qual.GIVEN), k; seen.add(k); out.append(f"- {k[0]} {k[1]}: {short(R[k]['finding'])}")
        out.append("\n**KNOWN DEFECT, contested (not given):**" + ("" if c else " none."))
        for k in ids(c):
            assert k in S(qual.CONT), k; seen.add(k); out.append(f"- {k[0]} {k[1]}: {short(R[k]['finding'])}")
        out.append("\n**Most serious ISSUE findings (at most five; the number is the ground, in the order of the list and then of the register):**" + ("" if iss else " no qualifying finding in the approved records."))
        last = (0, 0)
        for k, cl in iss:
            k = tuple(k.split()); r = R[k]; assert (cl, r["line"]) > last, (k, last, r["line"]); last = (cl, r["line"])
            assert "ISSUE" in r["cls"] and k not in S(qual.GIVEN) | S(qual.CONT), (k, r["cls"])
            out.append(f"- {k[0]} {k[1]} [{cl}]: {short(r['finding'])}")
        for k, cl in re.findall(r"(A\d\d [A-Z]+-?\d+\w*) \((\d)", left): assert tuple(k.split()) in R, k
        out.append("\n**Qualifying, left out by the cap of five:** " + (left or "none") + ".")
        out.append("\n**Tests to be read:**\n")
        for f, p in fl:
            r = INV[f]; ts = r["tests"] if p is None else [t for t in r["tests"] if re.search(p, t["name"])]
            assert ts, f; files.setdefault(f, set()).update(t["name"] for t in ts); 
            if p is None: out.append(f"- `tests/unit/{f}`: whole file ({r['lines']} lines, {len(ts)} test functions)")
            else: out.append(f"- `tests/unit/{f}`: its helpers and {len(ts)} of {len(r['tests'])} test functions: " + ", ".join(f"{t['name'].replace('test_','',1) if t['name'].startswith('test_') else t['name'].replace('.test_','.')} L{t['line']}" for t in ts))
    miss = (S(qual.GIVEN) | S(qual.CONT)) - seen
    out.append("\n## KNOWN DEFECT findings outside the twelve areas (not compared)\n")
    for k in sorted(miss): out.append(f"- {k[0]} {k[1]} ({'given' if k in S(qual.GIVEN) else 'contested'}): {short(R[k]['finding'], 130)}")
    n_t = sum(len(v) for v in files.values()); lines = sum(INV[f]["lines"] for f in files)
    whole = {f for a in A for f, p in a[5] if p is None}
    return "\n".join(out), dict(files=len(files), whole=len(whole), tests=n_t, lines_of_files=lines, lines_whole=sum(INV[f]["lines"] for f in whole), kd_in=len(seen), kd_out=len(miss), issue=sum(len(a[3]) for a in A)), files
if __name__ == "__main__":
    b, c, f = main(); print(json.dumps(c))
    open(sys.argv[2], "w").write(b + "\n"); json.dump({k: sorted(v) for k, v in f.items()}, open(sys.argv[2] + ".json", "w"), indent=0)
