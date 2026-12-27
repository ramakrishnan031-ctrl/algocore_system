# A15 — AUDIT evidence: coverage ledger

**Status:** APPROVED — evidence for the A15 AUDIT, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78). Made by scripts from the lists of the A15 STUDY and the records of the AUDIT, and checked by Claude; passed, with the AUDIT, by ChatGPT's step-7 reviews (27-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 27-Dec-2026, written with the AUDIT. Revision 1, 27-Dec-2026, after ChatGPT's review: section 5 added (the breakdown of the count in LG-01 by file). Revision 3, 27-Dec-2026: TW-08 named in one row (PI-2 2.2, 238). Revision 4, 27-Dec-2026: the sentence under the table of section 2.1 on the functions outside the records corrected (`_call_gemini_cli` is not examined); in section 2.2 the wrong lines L302-305 for the use of the AI's answer replaced by L317-319 and L328. Approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78): status marked APPROVED; content unchanged.
**Purpose and scope:** The ledger that D-77 (A3) asks for: every file of A15, the parts of the two files that are not examined, and every point, UNKNOWN / NOT ESTABLISHED item and earlier item, with its treatment in the AUDIT and, where it is set aside in whole or in part, the ground.
**Source:** The file list of the baseline trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`; the A15 STUDY and its thirteen evidence files at `17654586`; the Decision Register, D-76 and D-77.
**Related documents:** `A15_AUDIT_2026-12-27.md`; `A15_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` (FI) and the three files on inherited items (PI) of the STUDY.

## 1. Rules and totals

- **Set aside** means not examined in the A15 AUDIT, on the ground of D-77. It is no finding, no MATCH and no statement that no defect exists. It closes, deletes, transfers or changes nothing: every item keeps its ID, owner, classification, status and treatment in its own record (D-77, A3).
- **Grounds:** D1 the existing GUI (`ops_dashboard/`); D2 the existing reports (`reports/`); D3 five scripts that make lists or texts for reading; D6 the existing AI programs; A2 the limits inside the two files that are examined in part.

| Treatment | Files | Lines | Points of the STUDY | UNKNOWN items | Earlier items |
|---|---|---|---|---|---|
| Examined in full | 26 | 6,132 | 32 | 4 | 220 |
| Examined in part | 2 | 931 | 15 | 4 | 63 |
| Set aside | 202 | 75,804 | 97 | 5 | 151 |
| No side in A15's programs | – | – | – | – | 3 |
| **Total** | **230** | **82,867** | **144** | **13** | **437** |

- Lines are counted as in the STUDY: line ends, plus a last line without one; the two pictures count 0. The groups of the STUDY give the same totals; its group "listed only" has 35 files and 6,836 lines (point M-04 of ChatGPT's review of the STUDY).

## 2. Files

### 2.1 Examined (28 files, 7,063 lines)

"Functions" counts functions and methods; "in a record" those that stand inside the lines of at least one record of the AUDIT.

| No. | File | Lines | Treatment | Unit | Functions | In a record |
|---|---|---|---|---|---|---|
| 1 | `core/logger.py` | 472 | in full | 1 (AUDIT, section 4) | 18 | 18 |
| 2 | `core/evidence_contract.py` | 700 | in full | 2 (AUDIT, section 5) | 24 | 24 |
| 3 | `core/evidence_artefact_manifest.txt` | 110 | in full | 2 (AUDIT, section 5) | – | – |
| 4 | `core/effect_telemetry.py` | 320 | in full | 3 (AUDIT, section 6) | 11 | 10 |
| 5 | `core/daily_stats.py` | 74 | in full | 3 (AUDIT, section 6) | 2 | 2 |
| 6 | `scripts/gemini_data_integrity_check.py` | 393 | in part | 4 (AUDIT, section 7) | 11 | 10 |
| 7 | `scripts/healthcheck_server.py` | 326 | in full | 5 (AUDIT, section 8) | 8 | 8 |
| 8 | `scripts/liveness_probe.py` | 313 | in full | 5 (AUDIT, section 8) | 8 | 8 |
| 9 | `scripts/monitoring_canary.py` | 354 | in full | 5 (AUDIT, section 8) | 15 | 15 |
| 10 | `scripts/check_vm_state.py` | 202 | in full | 5 (AUDIT, section 8) | – | – |
| 11 | `scripts/capture_metrics_baseline.py` | 359 | in full | 6 (AUDIT, section 9) | 15 | 15 |
| 12 | `scripts/disk_monitor.py` | 212 | in full | 6 (AUDIT, section 9) | 5 | 5 |
| 13 | `scripts/reconstruct_excursions.py` | 538 | in part | 7 (AUDIT, section 10) | 16 | 16 |
| 14 | `scripts/system_manager.py` | 1,355 | in full | 8 (AUDIT, section 11) | 43 | 39 |
| 15 | `ops/__init__.py` | 7 | in full | 9 (AUDIT, section 12) | – | – |
| 16 | `ops/control_tower/__init__.py` | 8 | in full | 9 (AUDIT, section 12) | – | – |
| 17 | `ops/control_tower/aggregator.py` | 323 | in full | 9 (AUDIT, section 12) | 8 | 8 |
| 18 | `ops/control_tower/cli.py` | 64 | in full | 9 (AUDIT, section 12) | 2 | 2 |
| 19 | `ops/control_tower/db.py` | 146 | in full | 9 (AUDIT, section 12) | 10 | 10 |
| 20 | `ops/control_tower/disk.py` | 57 | in full | 9 (AUDIT, section 12) | 2 | 2 |
| 21 | `ops/control_tower/freshness.py` | 119 | in full | 9 (AUDIT, section 12) | 5 | 5 |
| 22 | `ops/control_tower/health.py` | 41 | in full | 9 (AUDIT, section 12) | 2 | 2 |
| 23 | `ops/control_tower/model.py` | 28 | in full | 9 (AUDIT, section 12) | – | – |
| 24 | `ops/control_tower/reporter.py` | 165 | in full | 9 (AUDIT, section 12) | 10 | 10 |
| 25 | `ops/control_tower/runner.py` | 137 | in full | 9 (AUDIT, section 12) | 3 | 3 |
| 26 | `ops/control_tower/severity.py` | 59 | in full | 9 (AUDIT, section 12) | 3 | 3 |
| 27 | `ops/control_tower/size_logger.py` | 130 | in full | 9 (AUDIT, section 12) | 5 | 5 |
| 28 | `ops/control_tower/status.py` | 51 | in full | 9 (AUDIT, section 12) | 2 | 2 |

Not in a record: `_call_gemini_cli` of the candle check (set aside, section 2.2); `reset_for_tests` of `core/effect_telemetry.py` (used by tests only); `_avg`, `_check`, `_wr` and `_rl_count` of `scripts/system_manager.py`, small helpers inside checks that are in a record. The other five were read; `_call_gemini_cli` is not examined, and no record rests on it.

### 2.2 Parts of the two files that are not examined

| File | Part | Ground |
|---|---|---|
| `scripts/gemini_data_integrity_check.py` | the text of the instruction (L57-70), the call of the AI (L234-238, L317), the use of its answer (L318-319) and the answer's place in the report file (L328) | D6, A2 |
| `scripts/reconstruct_excursions.py` | the logic of the choice of trades (L240-254) and of the candles (L94-135) beyond the question whether the data handed over are complete and traceable; the calculation and meaning of the best and worst price, which stay with A11 | D3, A2 |

### 2.3 Set aside: the existing reports (10 files, 5,438 lines; D2)

| No. | File | Lines |
|---|---|---|
| 29 | `reports/__init__.py` | 0 |
| 30 | `reports/crash_test/day5_master_report.md` | 98 |
| 31 | `reports/crash_test/day6_ct159_final.md` | 125 |
| 32 | `reports/crash_test/handoff_day5.md` | 62 |
| 33 | `reports/daily_report.py` | 1,946 |
| 34 | `reports/daily_trade_review.py` | 2,924 |
| 35 | `reports/output/.gitkeep` | 1 |
| 36 | `reports/signal_status.py` | 156 |
| 37 | `reports/style_constants.py` | 118 |
| 38 | `reports/weekly_patterns/patterns_2026-06-03.md` | 8 |

### 2.4 Set aside: five scripts for reading (5 files, 1,362 lines; D3)

| No. | File | Lines |
|---|---|---|
| 39 | `scripts/gemini_premarket_brief.py` | 309 |
| 40 | `scripts/gemini_trade_coach.py` | 307 |
| 41 | `scripts/gemini_weekly_patterns.py` | 209 |
| 42 | `scripts/generate_screened_stocks_csv.py` | 357 |
| 43 | `scripts/trade_journal.py` | 180 |

### 2.5 Set aside: the existing AI programs (4 files, 1,008 lines; D6)

| No. | File | Lines |
|---|---|---|
| 44 | `deploy/systemd/trading-watchman.service` | 34 |
| 45 | `scripts/agy_runner.py` | 245 |
| 46 | `scripts/gemini_log_review.py` | 341 |
| 47 | `scripts/gemini_watchman.py` | 388 |

### 2.6 Set aside: the existing GUI (183 files, 67,996 lines; D1)

| No. | File | Lines |
|---|---|---|
| 48 | `ops_dashboard/.gitignore` | 16 |
| 49 | `ops_dashboard/assets/README.md` | 11 |
| 50 | `ops_dashboard/assets/animations/.gitkeep` | 0 |
| 51 | `ops_dashboard/assets/avatars/.gitkeep` | 0 |
| 52 | `ops_dashboard/assets/backgrounds/dashboard/.gitkeep` | 0 |
| 53 | `ops_dashboard/assets/backgrounds/login/.gitkeep` | 0 |
| 54 | `ops_dashboard/assets/backgrounds/patterns/.gitkeep` | 0 |
| 55 | `ops_dashboard/assets/backgrounds/textures/.gitkeep` | 0 |
| 56 | `ops_dashboard/assets/badges/broker/.gitkeep` | 0 |
| 57 | `ops_dashboard/assets/badges/health/.gitkeep` | 0 |
| 58 | `ops_dashboard/assets/badges/medals/.gitkeep` | 0 |
| 59 | `ops_dashboard/assets/badges/rankings/.gitkeep` | 0 |
| 60 | `ops_dashboard/assets/badges/risk/.gitkeep` | 0 |
| 61 | `ops_dashboard/assets/branding/identity/.gitkeep` | 0 |
| 62 | `ops_dashboard/assets/branding/logos/.gitkeep` | 0 |
| 63 | `ops_dashboard/assets/branding/logos/algocore-mark.web.webp` | 0 |
| 64 | `ops_dashboard/assets/branding/shields/.gitkeep` | 0 |
| 65 | `ops_dashboard/assets/branding/wordmarks/.gitkeep` | 0 |
| 66 | `ops_dashboard/assets/icons/actions/.gitkeep` | 0 |
| 67 | `ops_dashboard/assets/icons/analytics/.gitkeep` | 0 |
| 68 | `ops_dashboard/assets/icons/navigation/.gitkeep` | 0 |
| 69 | `ops_dashboard/assets/icons/operations/.gitkeep` | 0 |
| 70 | `ops_dashboard/assets/icons/status/.gitkeep` | 0 |
| 71 | `ops_dashboard/assets/icons/system/.gitkeep` | 0 |
| 72 | `ops_dashboard/assets/icons/trading/.gitkeep` | 0 |
| 73 | `ops_dashboard/assets/illustrations/analytics/.gitkeep` | 0 |
| 74 | `ops_dashboard/assets/illustrations/dashboard/.gitkeep` | 0 |
| 75 | `ops_dashboard/assets/illustrations/empty_states/.gitkeep` | 0 |
| 76 | `ops_dashboard/assets/illustrations/login/.gitkeep` | 0 |
| 77 | `ops_dashboard/assets/illustrations/login/login-chip-eagle.web.webp` | 0 |
| 78 | `ops_dashboard/assets/illustrations/operations/.gitkeep` | 0 |
| 79 | `ops_dashboard/assets/placeholders/.gitkeep` | 0 |
| 80 | `ops_dashboard/backend/__init__.py` | 5 |
| 81 | `ops_dashboard/backend/api/__init__.py` | 1 |
| 82 | `ops_dashboard/backend/api/analytics.py` | 240 |
| 83 | `ops_dashboard/backend/api/analytics2.py` | 690 |
| 84 | `ops_dashboard/backend/api/capacity.py` | 16 |
| 85 | `ops_dashboard/backend/api/dashboard.py` | 53 |
| 86 | `ops_dashboard/backend/api/operations.py` | 136 |
| 87 | `ops_dashboard/backend/api/pipeline.py` | 16 |
| 88 | `ops_dashboard/backend/api/risk_capital.py` | 341 |
| 89 | `ops_dashboard/backend/api/strategies.py` | 57 |
| 90 | `ops_dashboard/backend/api/system.py` | 141 |
| 91 | `ops_dashboard/backend/api/trading.py` | 613 |
| 92 | `ops_dashboard/backend/app.py` | 332 |
| 93 | `ops_dashboard/backend/auth.py` | 371 |
| 94 | `ops_dashboard/backend/config/gui_config.yaml` | 109 |
| 95 | `ops_dashboard/backend/readers/__init__.py` | 5 |
| 96 | `ops_dashboard/backend/readers/config_reader.py` | 336 |
| 97 | `ops_dashboard/backend/readers/control_client.py` | 93 |
| 98 | `ops_dashboard/backend/readers/db_reader.py` | 4,205 |
| 99 | `ops_dashboard/backend/readers/host_reader.py` | 369 |
| 100 | `ops_dashboard/backend/readers/log_reader.py` | 232 |
| 101 | `ops_dashboard/backend/readers/metrics_client.py` | 79 |
| 102 | `ops_dashboard/backend/requirements.txt` | 14 |
| 103 | `ops_dashboard/backend/services/__init__.py` | 5 |
| 104 | `ops_dashboard/backend/services/analytics_period.py` | 665 |
| 105 | `ops_dashboard/backend/services/audit.py` | 732 |
| 106 | `ops_dashboard/backend/services/capacity.py` | 327 |
| 107 | `ops_dashboard/backend/services/config_view.py` | 973 |
| 108 | `ops_dashboard/backend/services/controls.py` | 403 |
| 109 | `ops_dashboard/backend/services/execution_analytics.py` | 929 |
| 110 | `ops_dashboard/backend/services/freshness.py` | 187 |
| 111 | `ops_dashboard/backend/services/holdings.py` | 770 |
| 112 | `ops_dashboard/backend/services/live_activity.py` | 1,228 |
| 113 | `ops_dashboard/backend/services/operations.py` | 145 |
| 114 | `ops_dashboard/backend/services/pipeline_state.py` | 154 |
| 115 | `ops_dashboard/backend/services/scanner_attribution.py` | 748 |
| 116 | `ops_dashboard/backend/services/slippage_analytics.py` | 638 |
| 117 | `ops_dashboard/backend/services/strategy_health.py` | 610 |
| 118 | `ops_dashboard/backend/services/strategy_meta.py` | 89 |
| 119 | `ops_dashboard/backend/services/strategy_ranking.py` | 435 |
| 120 | `ops_dashboard/backend/services/strategy_score.py` | 108 |
| 121 | `ops_dashboard/backend/services/strategy_tower.py` | 482 |
| 122 | `ops_dashboard/backend/services/summary_bar.py` | 62 |
| 123 | `ops_dashboard/backend/services/system_health.py` | 1,124 |
| 124 | `ops_dashboard/backend/services/system_logs.py` | 632 |
| 125 | `ops_dashboard/backend/services/trade_logs.py` | 792 |
| 126 | `ops_dashboard/deployment/INSTALL.md` | 181 |
| 127 | `ops_dashboard/deployment/gui-dashboard.service` | 26 |
| 128 | `ops_dashboard/docs/COMPONENTS.md` | 82 |
| 129 | `ops_dashboard/docs/F_BACKLOG.md` | 46 |
| 130 | `ops_dashboard/docs/G2_READINESS_VERDICT.md` | 96 |
| 131 | `ops_dashboard/docs/G2a_capacity_inventory.md` | 295 |
| 132 | `ops_dashboard/docs/G2b1_strategy_attribution.md` | 42 |
| 133 | `ops_dashboard/docs/G3_0_CONTROL_PLANE_INVESTIGATION.md` | 146 |
| 134 | `ops_dashboard/docs/G5_REDESIGN_PHASE_A.md` | 271 |
| 135 | `ops_dashboard/docs/G5_REDESIGN_PHASE_B.md` | 447 |
| 136 | `ops_dashboard/docs/G5_SIGNOFF_EVIDENCE.md` | 124 |
| 137 | `ops_dashboard/docs/G5e_DEPLOYMENT_PLAN.md` | 391 |
| 138 | `ops_dashboard/docs/SEEDING.md` | 75 |
| 139 | `ops_dashboard/docs/SOAK_EVIDENCE_TEMPLATE.md` | 80 |
| 140 | `ops_dashboard/docs/redesign/01_login_asset_spec.md` | 169 |
| 141 | `ops_dashboard/docs/redesign/01_login_gap.md` | 85 |
| 142 | `ops_dashboard/docs/redesign/02_dashboard_asset_spec.md` | 33 |
| 143 | `ops_dashboard/docs/redesign/03_strategies_asset_spec.md` | 59 |
| 144 | `ops_dashboard/docs/redesign/04_signals_asset_spec.md` | 170 |
| 145 | `ops_dashboard/frontend/static/alpine.min.js` | 5 |
| 146 | `ops_dashboard/frontend/static/components.js` | 211 |
| 147 | `ops_dashboard/frontend/static/htmx.min.js` | 1 |
| 148 | `ops_dashboard/frontend/static/style.css` | 6,813 |
| 149 | `ops_dashboard/frontend/templates/alerts.html` | 40 |
| 150 | `ops_dashboard/frontend/templates/audit.html` | 771 |
| 151 | `ops_dashboard/frontend/templates/base.html` | 235 |
| 152 | `ops_dashboard/frontend/templates/capacity.html` | 72 |
| 153 | `ops_dashboard/frontend/templates/capital.html` | 40 |
| 154 | `ops_dashboard/frontend/templates/capital_risk.html` | 1,004 |
| 155 | `ops_dashboard/frontend/templates/components.html` | 223 |
| 156 | `ops_dashboard/frontend/templates/config.html` | 678 |
| 157 | `ops_dashboard/frontend/templates/controls.html` | 676 |
| 158 | `ops_dashboard/frontend/templates/dashboard.html` | 427 |
| 159 | `ops_dashboard/frontend/templates/execution.html` | 903 |
| 160 | `ops_dashboard/frontend/templates/exposure.html` | 36 |
| 161 | `ops_dashboard/frontend/templates/holdings.html` | 829 |
| 162 | `ops_dashboard/frontend/templates/live_activity.html` | 898 |
| 163 | `ops_dashboard/frontend/templates/login.html` | 145 |
| 164 | `ops_dashboard/frontend/templates/logs.html` | 773 |
| 165 | `ops_dashboard/frontend/templates/orders.html` | 650 |
| 166 | `ops_dashboard/frontend/templates/pnl.html` | 102 |
| 167 | `ops_dashboard/frontend/templates/pnl_analytics.html` | 765 |
| 168 | `ops_dashboard/frontend/templates/positions.html` | 1,011 |
| 169 | `ops_dashboard/frontend/templates/reports.html` | 35 |
| 170 | `ops_dashboard/frontend/templates/risk.html` | 51 |
| 171 | `ops_dashboard/frontend/templates/scanner_attribution.html` | 814 |
| 172 | `ops_dashboard/frontend/templates/services.html` | 796 |
| 173 | `ops_dashboard/frontend/templates/signals.html` | 616 |
| 174 | `ops_dashboard/frontend/templates/slippage.html` | 729 |
| 175 | `ops_dashboard/frontend/templates/statistics.html` | 45 |
| 176 | `ops_dashboard/frontend/templates/strategies.html` | 580 |
| 177 | `ops_dashboard/frontend/templates/strategy_health.html` | 780 |
| 178 | `ops_dashboard/frontend/templates/strategy_ranking.html` | 522 |
| 179 | `ops_dashboard/frontend/templates/trade_explorer.html` | 1,146 |
| 180 | `ops_dashboard/frontend/templates/trade_logs.html` | 839 |
| 181 | `ops_dashboard/frontend/templates/vm.html` | 45 |
| 182 | `ops_dashboard/tests/_js_syntax.py` | 106 |
| 183 | `ops_dashboard/tests/conftest.py` | 933 |
| 184 | `ops_dashboard/tests/test_api_contract.py` | 169 |
| 185 | `ops_dashboard/tests/test_auth.py` | 155 |
| 186 | `ops_dashboard/tests/test_b1_typography_floor.py` | 171 |
| 187 | `ops_dashboard/tests/test_b3_b4_spec_decisions.py` | 175 |
| 188 | `ops_dashboard/tests/test_capacity.py` | 128 |
| 189 | `ops_dashboard/tests/test_closure_screens04_08.py` | 346 |
| 190 | `ops_dashboard/tests/test_db_reader.py` | 132 |
| 191 | `ops_dashboard/tests/test_family_of_direction.py` | 30 |
| 192 | `ops_dashboard/tests/test_freshness.py` | 57 |
| 193 | `ops_dashboard/tests/test_g2b2_screens.py` | 345 |
| 194 | `ops_dashboard/tests/test_g5a_components.py` | 144 |
| 195 | `ops_dashboard/tests/test_g5b_reuse.py` | 133 |
| 196 | `ops_dashboard/tests/test_g5c_analytics.py` | 164 |
| 197 | `ops_dashboard/tests/test_g5d_operations.py` | 177 |
| 198 | `ops_dashboard/tests/test_global_table_rule.py` | 280 |
| 199 | `ops_dashboard/tests/test_isolation.py` | 103 |
| 200 | `ops_dashboard/tests/test_nav.py` | 79 |
| 201 | `ops_dashboard/tests/test_pipeline_state.py` | 89 |
| 202 | `ops_dashboard/tests/test_s1011_chart_labels.py` | 232 |
| 203 | `ops_dashboard/tests/test_s3_login_throttle.py` | 196 |
| 204 | `ops_dashboard/tests/test_screen01_login.py` | 164 |
| 205 | `ops_dashboard/tests/test_screen02_dashboard.py` | 722 |
| 206 | `ops_dashboard/tests/test_screen03_strategies.py` | 651 |
| 207 | `ops_dashboard/tests/test_screen04_signals.py` | 265 |
| 208 | `ops_dashboard/tests/test_screen05_orders.py` | 217 |
| 209 | `ops_dashboard/tests/test_screen06_positions.py` | 839 |
| 210 | `ops_dashboard/tests/test_screen07_trades.py` | 633 |
| 211 | `ops_dashboard/tests/test_screen08_capital_risk.py` | 376 |
| 212 | `ops_dashboard/tests/test_screen09_pnl_analytics.py` | 530 |
| 213 | `ops_dashboard/tests/test_screen10_slippage.py` | 623 |
| 214 | `ops_dashboard/tests/test_screen11_execution.py` | 977 |
| 215 | `ops_dashboard/tests/test_screen12_system_health.py` | 1,151 |
| 216 | `ops_dashboard/tests/test_screen13_audit.py` | 682 |
| 217 | `ops_dashboard/tests/test_screen14_trade_logs.py` | 719 |
| 218 | `ops_dashboard/tests/test_screen15_system_logs.py` | 687 |
| 219 | `ops_dashboard/tests/test_screen16_config.py` | 1,078 |
| 220 | `ops_dashboard/tests/test_screen17_controls.py` | 366 |
| 221 | `ops_dashboard/tests/test_screen17_export.py` | 82 |
| 222 | `ops_dashboard/tests/test_screen18_live_activity.py` | 1,065 |
| 223 | `ops_dashboard/tests/test_screen19_strategy_ranking.py` | 559 |
| 224 | `ops_dashboard/tests/test_screen20_strategy_health.py` | 805 |
| 225 | `ops_dashboard/tests/test_screen21_scanner_attribution.py` | 1,133 |
| 226 | `ops_dashboard/tests/test_screen22_holdings.py` | 1,088 |
| 227 | `ops_dashboard/tests/test_strategy_score.py` | 107 |
| 228 | `ops_dashboard/tests/test_strategy_tower.py` | 159 |
| 229 | `ops_dashboard/tests/test_summary_bar.py` | 29 |
| 230 | `ops_dashboard/tests/test_trading_modules.py` | 102 |

## 3. Points and UNKNOWN / NOT ESTABLISHED items of the STUDY

### 3.1 Examined: 47 of the 144 points and 8 of the 13 UNKNOWN items

An asterisk marks those that are examined in part (15 points, 4 items); the last column names the rest.

| Point or item | Unit | Where it is answered in the AUDIT | Set aside (ground) |
|---|---|---|---|
| CL-P002 | 1 | LG-10; A01 C14, C34 (section 4.3) | – |
| CL-P003 | 1 | LG-36, LG-10 | – |
| CL-P004 | 1 | A03 G-25 (section 4.3) | – |
| CL-P005 | 2 | EV-03, EV-10, EV-30; A06 EV-09 (section 5.3) | – |
| CL-P006 | 2 | EV-01, EV-34 | – |
| CL-P007 | 3 | TL-10, TL-33 | – |
| CL-P008 | 3 | TL-02 | – |
| CL-P009 | 1 | LG-38; A17 UN-06, A03 E-05 (section 4.3) | – |
| CL-U001 | 1 | LG-10 | – |
| CL-U010 | 2 | EV-10 | – |
| CL-U011 | 3 | TL-10 | – |
| SP-P003\* | 4 | CC-01; A03 U-15 (section 7.3) | SP-S055, S082, S083 and S154: the brief, the weekly review and the journal (D3) |
| SP-P004 | 4 | CC-01 | – |
| SP-P005\* | 4 | CC-01, CC-33; A16 JR-05 (section 7.3) | SP-S054, S063 and S084: the brief, the coach and the weekly review (D3); SP-S045: the log review (D6) |
| SP-P006 | 5 | HP-32; A01 C11, A03 G-23, A05 LF-05 (section 8.3) | – |
| SP-P007 | 5 | HP-01, HP-02, HP-03, HP-36; A03 G-10, A14 WT-08, A16 JR-18 (section 8.3) | – |
| SP-P008 | 6 | MD-01, MD-02, MD-32 | – |
| SP-P009 | 6 | MD-33, MD-34; A03 G-20 (section 9.3); the three rules on one folder: LG-38 | – |
| SP-P010 | 5 | HP-06, HP-38 (A03 U-03); A03 U-01 (section 8.3) | – |
| SP-P011\* | 5 | HP-04; A07 SL-12 (section 8.3) | the journal, the brief and the coach (D3); the daily review (D2) |
| SP-P012 | 8 | SM-03, SM-04; A13 BK-03, A16 SD-12 (section 11.3); the order against the officer: XU-31 | – |
| SP-P013\* | 4 | CC-32 | the lists, the journal (D3), the files of the watchman and of the log review (D6) |
| SP-P014 | 5 | HP-04; A06 WD-13, A20 CH-06 (section 8.3) | – |
| SP-P015 | 5 | A01 W-13 (section 8.3) | – |
| SP-P016\* | 10 | XR-37; A03 G-15, G-59, U-17, U-18, D-09 (section 13.3) | SP-S054: the brief (D3) |
| SP-P017 | 5 | A03 G-10 (section 8.3); the lock: XR-36; the file size: A03 G-20 (section 9.3) | – |
| SP-P018\* | 10 | A03 D-05, D-07, Y-07 (section 13.3); PI-P004 | the set-aside programs among the readers (D2, D3) |
| SP-P019\* | 10 | no record of its own: CC-01, HP-01, HP-05, MD-04, XR-01, XR-02, SM-03, SM-05, TW-01, TW-02 (section 14) | SP-S200: the log review (D6) |
| SP-P020\* | 7 | XR-01, XR-02, XR-31, XR-34 | the logic of the choice, and the meaning of the values, which stays with A11 (A2) |
| SP-U001\* | 4 | CC-10 | the five other programs that ask the AI (D3, D6) |
| SP-U002\* | 10 | XU-10 | the declared jobs of the set-aside programs (D2, D3, D6) |
| SP-U003\* | 5 | HP-10 | who started the watchman (D6) |
| CT-P002 | 9 | TW-01, TW-02 | – |
| CT-P003 | 9 | TW-06 | – |
| CT-P004 | 9 | TW-04 | – |
| CT-P005 | 9 | examined, no finding: at the baseline no finding changes its severity under the same text | – |
| CT-P006 | 9 | A03 E-48, A16 CW-16 (section 12.3) | – |
| CT-P007 | 9 | TW-03 | – |
| CT-P008 | 9 | TW-02 | – |
| CT-P009 | 9 | TW-36 | – |
| CT-P010 | 9 | A03 E-10 (section 12.3) | – |
| CT-P011 | 9 | TW-07 | – |
| CT-P012 | 9 | TW-39; A03 H-17, E-12 (section 12.3) | – |
| CT-P013 | 9 | A03 H-10, R-10 (section 12.3) | – |
| CT-P014\* | 9 | examined, no finding: different times and purposes, no source wants one rule | the dashboard's own rule for the disk (D1) |
| CT-P015 | 9 | TW-02; A02 V-07, V-41 | – |
| CT-U001 | 9 | TW-10 | – |
| DB-P018\* | 6 | MD-01, MD-04 | the page that shows the values (D1) |
| FI-P001\* | 2 | the contract: the program's own text and the commit messages are the source (IS-018 to IS-030) | the 22 screens and the control actions (D1) |
| FI-U001\* | 10 | XU-10 | pages, workbooks and answers of the AI (D1, D2, D6) |
| PI-P001\* | 10 | the tables "Earlier records looked at again" of all units | the 27 rows whose side in A15 lies in set-aside files (section 4) |
| PI-P002\* | 10 | done before each record was opened; the cross-references name what was found | the same search for set-aside files |
| PI-P004 | 6 | A03 Y-07: KNOWN DEFECT not given: (c) fails, the samples are declared for market hours and no source names one before 05:30 | – |
| PI-P005\* | 10 | no presentation question is left in the audited files | questions about pages and workbooks (D1, D2) |
| PI-P006\* | 10 | they stay UNKNOWN in their own records; nothing in the examined files settles one | the items of set-aside files |

### 3.2 Set aside in whole: 97 points and 5 UNKNOWN items

| Points and items | Number | Subject | Ground |
|---|---|---|---|
| DB-P003 to DB-P017, DB-P019 to DB-P053 | 50 | the dashboard's programs | D1 |
| DP-P001 to DP-P031 | 31 | the dashboard's pages, documents and tests | D1 (DP-P027: D3) |
| RP-P001 to RP-P013 | 13 | the reports | D2 |
| SP-P001, SP-P002 | 2 | the watchman and the runner of the AI | D6 |
| PI-P003 | 1 | the dashboard's part of A02 K-05 | D1 |
| DB-U001 | 1 | the dashboard as installed | D1 |
| DP-U001, DP-U002 | 2 | the pages in a browser | D1 |
| RP-U001, RP-U002 | 2 | the workbooks that existed | D2 |

RP-P008 is about readers that still expect the retired report. The dashboard's part is set aside; the evening check's part is examined as a check in SM-03.

## 4. Earlier findings and entries (437 rows of the STUDY's three files on inherited items)

- "Place" is part, section and row of these files. Group (a) is in PI-1 2.1, PI-2 2.2 and 2.3; the 31 entries of the Open Issues Register whose Owner names A15 are PI-2, section 3; group (d) is PI-3, sections 4 and 5.1.
- **Examined:** A15's side lies in the examined files. "New look" marks the rows that the STUDY had marked for the AUDIT (52); all others had been read again in the STUDY, which found nothing more to examine; they were searched again before a finding on their subject was opened. A dash in the last column therefore means: A15's side stands in the STUDY's row, and the AUDIT adds nothing to it.
- **In part:** the row also touches a set-aside file; that side is not examined.
- **No side:** no program of A15 carries the item (3 rows).
- Nothing here changes an item. The result on A15's side stands in the named record or section of the AUDIT.

| Place | Item | Treatment | Unit | Ground of what is set aside | Where in the AUDIT |
|---|---|---|---|---|---|
| PI-1 2.1, 1 | A01 C10a | examined | 1 | – | LG-31 |
| PI-1 2.1, 2 | A01 C11 | in part, new look | 5 | D1, D2, D6 | section 8.3 |
| PI-1 2.1, 3 | A01 C14 | examined, new look | 1 | – | section 4.3, LG-10 |
| PI-1 2.1, 4 | A01 C15 | examined | 5 | – | – |
| PI-1 2.1, 5 | A01 C25 | examined | 5 | – | HP-01, HP-02 |
| PI-1 2.1, 6 | A01 W-13 | examined, new look | 5 | – | section 8.3 |
| PI-1 2.1, 7 | A01 C33 | set aside | – | D1, D2 | – |
| PI-1 2.1, 8 | A01 C34 | examined, new look | 1 | – | section 4.3, LG-10 |
| PI-1 2.1, 9 | A01 B-33 | in part | 9 | D1, D2 | – |
| PI-1 2.1, 10 | A01 M-19 | examined | 3 | – | – |
| PI-1 2.1, 11 | A01 M-20 | examined | 1 | – | – |
| PI-1 2.1, 12 | A01 M-21 | examined | 1 | – | LG-33 |
| PI-1 2.1, 13 | A01 M-29 | set aside | – | D1 | – |
| PI-1 2.1, 14 | A01 M-37 | examined | 2 | – | – |
| PI-1 2.1, 15 | A01 M-39 | in part | 8 | D1 | – |
| PI-1 2.1, 16 | A01 IS-9.14 | set aside | – | D1 | – |
| PI-1 2.1, 17 | A02 V-05 | examined | 9 | – | – |
| PI-1 2.1, 18 | A02 V-07 | examined | 9 | – | TW-02 |
| PI-1 2.1, 19 | A02 V-11 | set aside | – | D1, D2 | – |
| PI-1 2.1, 20 | A02 V-41 | examined | 9 | – | TW-02 |
| PI-1 2.1, 21 | A02 V-54 | examined | 9 | – | – |
| PI-1 2.1, 22 | A02 T-15 | in part, new look | 8 | D1, D2 | section 11.3 |
| PI-1 2.1, 23 | A02 T-20 | set aside | – | D1, D2 | – |
| PI-1 2.1, 24 | A02 F-04 | examined | 3 | – | section 6.3, TL-32 |
| PI-1 2.1, 25 | A02 F-07 | examined | 8 | – | – |
| PI-1 2.1, 26 | A02 F-11 | examined | 2 | – | – |
| PI-1 2.1, 27 | A02 F-34 | in part | 8 | D1 | – |
| PI-1 2.1, 28 | A02 F-40 | set aside | – | D1 | – |
| PI-1 2.1, 29 | A02 K-02 | in part, new look | 9 | D1, D2, D6 | section 12.3 |
| PI-1 2.1, 30 | A02 K-04 | set aside | – | D2 | – |
| PI-1 2.1, 31 | A02 K-05 | set aside | – | D1 | – |
| PI-1 2.1, 32 | A02 K-08 | set aside | – | D1 | – |
| PI-1 2.1, 33 | A02 K-09 | set aside | – | D1 | – |
| PI-1 2.1, 34 | A02 K-17 | set aside | – | D1 | – |
| PI-1 2.1, 35 | A02 K-19 | examined | 5 | – | – |
| PI-1 2.1, 36 | A02 K-20 | in part, new look | 8 | D1 | section 11.3 |
| PI-1 2.1, 37 | A02 K-27 | set aside | – | D1 | – |
| PI-1 2.1, 38 | A02 K-33 | set aside | – | D2 | – |
| PI-1 2.1, 39 | A02 K-72 | set aside | – | D1 | – |
| PI-1 2.1, 40 | A03 D-05 | examined | 5 | – | section 13.3 |
| PI-1 2.1, 41 | A03 D-06 | set aside | – | D1 | – |
| PI-1 2.1, 42 | A03 D-08 | examined | 6 | – | – |
| PI-1 2.1, 43 | A03 D-13 | set aside | – | D2 | – |
| PI-1 2.1, 44 | A03 H-06 | set aside | – | D1 | – |
| PI-1 2.1, 45 | A03 H-11 | in part | 5 | D1, D2 | – |
| PI-1 2.1, 46 | A03 H-14 | set aside | – | D1 | – |
| PI-1 2.1, 47 | A03 H-15 | set aside | – | D1 | – |
| PI-1 2.1, 48 | A03 H-17 | in part, new look | 9 | D3 | section 12.3, TW-39 |
| PI-1 2.1, 49 | A03 H-39 | examined, new look | 9 | – | section 12.3, TW-04, TW-32 |
| PI-1 2.1, 50 | A03 N-16 | examined | 9 | – | – |
| PI-1 2.1, 51 | A03 N-36 | set aside | – | D1 | – |
| PI-1 2.1, 52 | A03 P-01 | examined | 9 | – | – |
| PI-1 2.1, 53 | A03 Q-01 | set aside | – | D1, D2 | – |
| PI-1 2.1, 54 | A03 Q-03 | set aside | – | D1 | – |
| PI-1 2.1, 55 | A03 Q-14 | in part | 10 | D1, D2 | – |
| PI-1 2.1, 56 | A03 Q-19 | in part | 8 | D1, D2 | – |
| PI-1 2.1, 57 | A03 Q-40 | set aside | – | D2 | – |
| PI-1 2.1, 58 | A03 R-04 | set aside | – | D1 | – |
| PI-1 2.1, 59 | A03 R-08 | set aside | – | D1, D2 | – |
| PI-1 2.1, 60 | A03 R-10 | examined | 9 | – | section 12.3 |
| PI-1 2.1, 61 | A03 U-02 | examined | 5 | – | – |
| PI-1 2.1, 62 | A03 U-03 | examined | 5 | – | HP-38 |
| PI-1 2.1, 63 | A03 U-05 | in part | 5 | D1 | HP-06, HP-38 |
| PI-1 2.1, 64 | A03 U-11 | set aside | – | D3 | – |
| PI-1 2.1, 65 | A03 U-12 | set aside | – | D3 | – |
| PI-1 2.1, 66 | A03 U-13 | set aside | – | D1 | – |
| PI-1 2.1, 67 | A03 U-14 | set aside | – | D3 | – |
| PI-1 2.1, 68 | A03 U-15 | examined, new look | 4 | – | section 7.3, CC-01, CC-10 |
| PI-1 2.1, 69 | A03 U-26 | in part | 5 | D3 | – |
| PI-1 2.1, 70 | A03 Y-03 | examined | 10 | – | section 12.3, TW-01 |
| PI-1 2.1, 71 | A03 Y-04 | in part | 8 | D1 | – |
| PI-1 2.1, 72 | A03 Y-07 | in part | 6 | D1 | section 13.3 |
| PI-1 2.1, 73 | A03 Y-12 | set aside | – | D1 | – |
| PI-1 2.1, 74 | A03 Y-29 | set aside | – | D1 | – |
| PI-1 2.1, 75 | A03 Y-40 | examined | 6 | – | – |
| PI-1 2.1, 76 | A03 E-07 | in part | 9 | D1, D2, D3 | – |
| PI-1 2.1, 77 | A03 E-10 | examined | 9 | – | section 12.3, TW-35 |
| PI-1 2.1, 78 | A03 E-15 | set aside | – | D1 | – |
| PI-1 2.1, 79 | A03 E-16 | examined | 2 | – | EV-10 |
| PI-1 2.1, 80 | A03 E-35 | examined | 9 | – | – |
| PI-1 2.1, 81 | A03 E-39 | set aside | – | D1 | – |
| PI-1 2.1, 82 | A03 E-48 | examined, new look | 9 | – | section 12.3 |
| PI-1 2.1, 83 | A03 E-50 | examined, new look | 9 | – | section 12.3, TW-02 |
| PI-1 2.1, 84 | A03 G-10 | examined, new look | 5 | – | section 8.3 |
| PI-1 2.1, 85 | A03 G-15 | examined | 8 | – | section 11.3, 13.3 |
| PI-1 2.1, 86 | A03 G-20 | examined, new look | 6 | – | section 9.3, TW-07, MD-34 |
| PI-1 2.1, 87 | A03 G-21 | in part | 1 | D1, D6 | – |
| PI-1 2.1, 88 | A03 G-25 | in part, new look | 1 | D6 | section 4.3 |
| PI-1 2.1, 89 | A03 G-26 | examined | 7 | – | XR-36 |
| PI-1 2.1, 90 | A03 G-59 | examined | 7 | – | section 13.3, XR-37 |
| PI-1 2.1, 91 | A03 J-06 | examined | 1 | – | – |
| PI-1 2.1, 92 | A03 J-22 | examined | 8 | – | – |
| PI-1 2.1, 93 | A03 J-24 | examined | 2 | – | EV-35 |
| PI-1 2.1, 94 | A03 J-28 | examined | 2 | – | – |
| PI-1 2.1, 95 | A03 J-45 | examined | 1 | – | – |
| PI-1 2.1, 96 | A03 Z-02 | examined | 1 | – | – |
| PI-1 2.1, 97 | A03 Z-26 | in part | 1 | D1 | – |
| PI-1 2.1, 98 | A04 CL-12 | examined | 4 | – | – |
| PI-1 2.1, 99 | A04 CL-28 | set aside | – | D1 | – |
| PI-1 2.1, 100 | A04 AU-33 | examined | 5 | – | – |
| PI-1 2.1, 101 | A04 OA-26 | examined | 1 | – | LG-01 |
| PI-1 2.1, 102 | A04 RD-15 | examined | 1 | – | LG-01 |
| PI-1 2.1, 103 | A04 RL-05 | examined | 7 | – | – |
| PI-1 2.1, 104 | A04 RL-06 | examined | 4 | – | – |
| PI-1 2.1, 105 | A04 MO-34 | examined | 5 | – | – |
| PI-1 2.1, 106 | A04 MO-41 | examined | 3 | – | – |
| PI-1 2.1, 107 | A04 CG-10 | set aside | – | D1, D2 | – |
| PI-1 2.1, 108 | A04 CG-13 | set aside | – | D2 | – |
| PI-1 2.1, 109 | A05 LF-05 | examined, new look | 5 | – | section 8.3, HP-30 |
| PI-1 2.1, 110 | A05 LF-16 | set aside | – | D1 | – |
| PI-1 2.1, 111 | A05 LF-17 | examined | 3 | – | – |
| PI-1 2.1, 112 | A05 LF-18 | examined | 3 | – | – |
| PI-1 2.1, 113 | A05 CA-04 | set aside | – | D2 | – |
| PI-1 2.1, 114 | A05 CA-07 | examined | 5 | – | – |
| PI-1 2.1, 115 | A05 CA-08 | in part | 1 | D6 | – |
| PI-1 2.1, 116 | A05 CA-09 | examined | 3 | – | – |
| PI-1 2.1, 117 | A05 CA-14 | examined | 3 | – | – |
| PI-1 2.1, 118 | A05 CM-04 | examined | 3 | – | – |
| PI-1 2.1, 119 | A05 CM-22 | examined | 3 | – | – |
| PI-1 2.1, 120 | A05 IN-11 | examined | 3 | – | – |
| PI-1 2.1, 121 | A05 DC-02 | examined, new look | 9 | – | section 12.3, TW-03, XR-01 |
| PI-1 2.1, 122 | A05 DC-03 | in part | 4 | D2 | CC-31 |
| PI-1 2.1, 123 | A05 DC-05 | examined | 9 | – | – |
| PI-1 2.1, 124 | A05 DC-06 | set aside | – | D2 | – |
| PI-1 2.1, 125 | A05 DC-07 | set aside | – | D2 | – |
| PI-1 2.1, 126 | A05 FB-03 | examined | 9 | – | – |
| PI-1 2.1, 127 | A05 FB-04 | examined | 1 | – | – |
| PI-1 2.1, 128 | A05 XC-03 | examined | 4 | – | – |
| PI-1 2.1, 129 | A05 XC-05 | examined | 9 | – | XR-02 |
| PI-1 2.1, 130 | A05 XC-06 | examined | 3 | – | – |
| PI-1 2.1, 131 | A06 WI-17 | set aside | – | D1 | – |
| PI-1 2.1, 132 | A06 WI-18 | set aside | – | D1, D2 | – |
| PI-1 2.1, 133 | A06 WA-10 | set aside | – | D1, D2 | – |
| PI-1 2.1, 134 | A06 WD-12 | set aside | – | D1, D2 | – |
| PI-1 2.1, 135 | A06 WD-13 | in part, new look | 5 | D1 | section 8.3, HP-04 |
| PI-1 2.1, 136 | A06 WD-15 | examined | 9 | – | – |
| PI-1 2.1, 137 | A06 EV-07 | in part | 5 | D2 | HP-04 |
| PI-1 2.1, 138 | A06 EV-09 | examined, new look | 2 | – | section 5.3, EV-30 |
| PI-1 2.1, 139 | A06 ET-04 | in part | 5 | D1, D2 | – |
| PI-1 2.1, 140 | A06 ET-14 | examined | 5 | – | – |
| PI-1 2.1, 141 | A06 CK-06 | set aside | – | D1 | – |
| PI-1 2.1, 142 | A06 XA-01 | set aside | – | D1, D2 | – |
| PI-1 2.1, 143 | A06 XA-05 | set aside | – | D1, D2 | – |
| PI-1 2.1, 144 | A06 XA-06 | set aside | – | D1, D2 | – |
| PI-1 2.1, 145 | A07 SL-12 | in part, new look | 5 | D1, D3 | section 8.3, CC-30, HP-04 |
| PI-1 2.1, 146 | A07 SL-15 | examined | 1 | – | – |
| PI-1 2.1, 147 | A07 SL-35 | set aside | – | D1, D2 | – |
| PI-1 2.1, 148 | A07 SL-39 | set aside | – | D1 | – |
| PI-1 2.1, 149 | A07 SL-42 | set aside | – | D2 | – |
| PI-1 2.1, 150 | A07 SL-45 | in part | 8 | D3 | – |
| PI-1 2.1, 151 | A07 SR-03 | set aside | – | D2 | – |
| PI-1 2.1, 152 | A07 SR-06 | set aside | – | D1 | – |
| PI-1 2.1, 153 | A07 SR-17 | set aside | – | D2 | – |
| PI-1 2.1, 154 | A07 SR-25 | set aside | – | D2 | – |
| PI-1 2.1, 155 | A07 SR-28 | set aside | – | D1, D2 | – |
| PI-1 2.1, 156 | A07 SR-30 | set aside | – | D1, D2, D3 | – |
| PI-1 2.1, 157 | A07 SX-02 | examined | 3 | – | – |
| PI-1 2.1, 158 | A07 SX-11 | set aside | – | D1 | – |
| PI-1 2.1, 159 | A07 SX-13 | no side | – | – | – |
| PI-1 2.1, 160 | A07 QS-01 | examined | 3 | – | – |
| PI-1 2.1, 161 | A07 QS-04 | set aside | – | D2 | – |
| PI-1 2.1, 162 | A07 QS-10 | examined | 3 | – | – |
| PI-1 2.1, 163 | A07 QS-19 | examined | 3 | – | – |
| PI-1 2.1, 164 | A07 HG-01 | no side | – | – | – |
| PI-1 2.1, 165 | A07 HG-14 | examined, new look | 3 | – | section 6.3, TL-30 |
| PI-1 2.1, 166 | A07 EG-12 | examined | 3 | – | – |
| PI-1 2.1, 167 | A07 EG-27 | set aside | – | D1, D2 | – |
| PI-1 2.1, 168 | A07 RP-01 | set aside | – | D2, D3 | – |
| PI-1 2.1, 169 | A07 RP-03 | set aside | – | D1 | – |
| PI-1 2.1, 170 | A07 RP-07 | examined, new look | 3 | – | section 6.3, TL-30 |
| PI-1 2.1, 171 | A07 RP-10 | set aside | – | D2 | – |
| PI-1 2.1, 172 | A07 XS-24 | set aside | – | D1 | – |
| PI-2 2.2, 173 | A08 CZ-13 | set aside | – | D2 | – |
| PI-2 2.2, 174 | A08 CZ-22 | set aside | – | D2 | – |
| PI-2 2.2, 175 | A08 FC-16 | examined | 3 | – | – |
| PI-2 2.2, 176 | A08 VO-01 | examined | 1 | – | – |
| PI-2 2.2, 177 | A08 VO-10 | set aside | – | D2 | – |
| PI-2 2.2, 178 | A08 VO-14 | set aside | – | D2 | – |
| PI-2 2.2, 179 | A08 VO-29 | examined | 3 | – | – |
| PI-2 2.2, 180 | A08 RT-08 | set aside | – | D1, D2 | – |
| PI-2 2.2, 181 | A08 RT-14 | set aside | – | D1, D2 | – |
| PI-2 2.2, 182 | A08 RT-15 | set aside | – | D1, D2 | – |
| PI-2 2.2, 183 | A08 SC-21 | examined | 3 | – | – |
| PI-2 2.2, 184 | A08 XW-02 | examined, new look | 3 | – | section 6.3, TL-01, TL-10 |
| PI-2 2.2, 185 | A08 XW-04 | set aside | – | D1 | – |
| PI-2 2.2, 186 | A08 XW-22 | in part | 2 | D2 | EV-01 |
| PI-2 2.2, 187 | A09 PD-15 | set aside | – | D1, D2 | – |
| PI-2 2.2, 188 | A09 PS-02 | examined | 3 | – | – |
| PI-2 2.2, 189 | A09 PS-06 | in part | 2 | D1 | EV-10 |
| PI-2 2.2, 190 | A09 PS-13 | examined | 3 | – | – |
| PI-2 2.2, 191 | A09 PS-15 | examined | 3 | – | – |
| PI-2 2.2, 192 | A09 PS-27 | examined | 1 | – | LG-34 |
| PI-2 2.2, 193 | A09 RE-07 | in part | 3 | D1 | – |
| PI-2 2.2, 194 | A09 RE-16 | set aside | – | D1 | – |
| PI-2 2.2, 195 | A09 RE-21 | set aside | – | D1 | – |
| PI-2 2.2, 196 | A09 RE-22 | set aside | – | D1 | – |
| PI-2 2.2, 197 | A09 RE-31 | set aside | – | D1, D2 | – |
| PI-2 2.2, 198 | A09 FL-02 | set aside | – | D1 | – |
| PI-2 2.2, 199 | A09 LR-09 | in part | 8 | D1, D2 | – |
| PI-2 2.2, 200 | A09 LR-38 | set aside | – | D1 | – |
| PI-2 2.2, 201 | A09 GA-01 | set aside | – | D1, D2 | – |
| PI-2 2.2, 202 | A09 GA-05 | set aside | – | D1 | – |
| PI-2 2.2, 203 | A09 GA-11 | set aside | – | D1 | – |
| PI-2 2.2, 204 | A09 GA-15 | examined | 3 | – | – |
| PI-2 2.2, 205 | A10 AS-01 | set aside | – | D1 | – |
| PI-2 2.2, 206 | A10 AS-06 | set aside | – | D1 | – |
| PI-2 2.2, 207 | A10 AS-11 | set aside | – | D3 | – |
| PI-2 2.2, 208 | A10 AL-07 | set aside | – | D1, D2 | – |
| PI-2 2.2, 209 | A10 AL-08 | set aside | – | D2 | – |
| PI-2 2.2, 210 | A10 AL-20 | set aside | – | D1 | – |
| PI-2 2.2, 211 | A12 AR-05 | set aside | – | D2 | – |
| PI-2 2.2, 212 | A12 AR-50 | set aside | – | D1 | – |
| PI-2 2.2, 213 | A12 AM-13 | examined | 5 | – | HP-02 |
| PI-2 2.2, 214 | A13 KE-17 | in part | 8 | D1, D2 | – |
| PI-2 2.2, 215 | A13 KE-48 | in part | 5 | D1 | – |
| PI-2 2.2, 216 | A13 BK-03 | examined, new look | 8 | – | section 11.3, SM-04, SM-32, SM-33 |
| PI-2 2.2, 217 | A13 BK-04 | set aside | – | D1 | – |
| PI-2 2.2, 218 | A13 BK-07 | in part | 8 | D6 | – |
| PI-2 2.2, 219 | A13 RV-10 | examined, new look | 5 | – | section 8.3, HP-01 |
| PI-2 2.2, 220 | A13 RV-11 | in part, new look | 5 | D1 | section 8.3, HP-05, HP-32 |
| PI-2 2.2, 221 | A13 RV-15 | in part, new look | 8 | D1, D2 | section 11.3 |
| PI-2 2.2, 222 | A14 OW-01 | examined | 2 | – | EV-36 |
| PI-2 2.2, 223 | A14 DV-02 | examined, new look | 5 | – | section 8.3 |
| PI-2 2.2, 224 | A14 DV-07 | examined | 1 | – | LG-02 |
| PI-2 2.2, 225 | A14 NC-02 | in part | 2 | D6 | EV-36, CC-32 |
| PI-2 2.2, 226 | A14 NC-03 | examined | 2 | – | EV-03 |
| PI-2 2.2, 227 | A14 WT-03 | examined | 5 | – | – |
| PI-2 2.2, 228 | A14 WT-08 | examined, new look | 5 | – | section 8.3, HP-36 |
| PI-2 2.2, 229 | A14 TE-02 | in part | 3 | D2 | – |
| PI-2 2.2, 230 | A14 TE-03 | examined | 5 | – | HP-35 |
| PI-2 2.2, 231 | A14 TE-05 | set aside | – | D6 | – |
| PI-2 2.2, 232 | A14 TE-06 | set aside | – | D2 | – |
| PI-2 2.2, 233 | A14 TE-10 | examined | 4 | – | CC-10 |
| PI-2 2.2, 234 | A14 SV-38 | examined | 5 | – | HP-35 |
| PI-2 2.2, 235 | A14 NC-33 | examined | 2 | – | EV-36 |
| PI-2 2.2, 236 | A14 TE-30 | examined | 1 | – | – |
| PI-2 2.2, 237 | A16 CW-13 | set aside | – | D1 | – |
| PI-2 2.2, 238 | A16 CW-16 | in part, new look | 9 | D1 | section 12.3, TW-08, TW-31, SM-05 |
| PI-2 2.2, 239 | A16 CW-20 | set aside | – | D1 | – |
| PI-2 2.2, 240 | A16 SD-02 | in part | 9 | D1 | – |
| PI-2 2.2, 241 | A16 SD-09 | examined | 8 | – | – |
| PI-2 2.2, 242 | A16 SD-12 | in part, new look | 8 | D2 | section 11.3, SM-03 |
| PI-2 2.2, 243 | A16 SD-13 | in part | 6 | D2, D6 | MD-30, XU-31 |
| PI-2 2.2, 244 | A16 JR-01 | examined | 8 | – | SM-31 |
| PI-2 2.2, 245 | A16 JR-03 | in part | 8 | D2 | SM-35 |
| PI-2 2.2, 246 | A16 JR-05 | in part, new look | 4 | D3 | section 7.3, CC-01, MD-04, SM-31 |
| PI-2 2.2, 247 | A16 JR-08 | set aside | – | D2, D6 | – |
| PI-2 2.2, 248 | A16 JR-09 | in part | 9 | D2 | – |
| PI-2 2.2, 249 | A16 JR-11 | examined | 5 | – | XU-30 |
| PI-2 2.2, 250 | A16 JR-12 | examined | 6 | – | MD-04, MD-32, XU-30 |
| PI-2 2.2, 251 | A16 JR-13 | examined | 8 | – | – |
| PI-2 2.2, 252 | A16 JR-15 | examined | 7 | – | XR-36 |
| PI-2 2.2, 253 | A16 JR-18 | examined, new look | 5 | – | section 8.3, HP-36 |
| PI-2 2.2, 254 | A17 UN-02 | set aside | – | D6 | – |
| PI-2 2.2, 255 | A17 UN-04 | set aside | – | D1, D6 | – |
| PI-2 2.2, 256 | A17 UN-06 | examined, new look | 1 | – | section 4.3, LG-38 |
| PI-2 2.2, 257 | A17 UN-07 | examined | 5 | – | HP-02, HP-10, HP-31 |
| PI-2 2.2, 258 | A17 UN-08 | examined | 8 | – | SM-34 |
| PI-2 2.2, 259 | A17 DH-03 | examined | 8 | – | SM-06, SM-34, SM-38 |
| PI-2 2.2, 260 | A17 DH-10 | examined | 8 | – | SM-34 |
| PI-2 2.2, 261 | A17 SE-01 | examined | 8 | – | – |
| PI-2 2.2, 262 | A17 SE-05 | examined, new look | 9 | – | section 12.3, TW-05, SM-39 |
| PI-2 2.2, 263 | A17 DD-02 | examined | 6 | – | MD-01, MD-04 |
| PI-2 2.2, 264 | A17 DD-09 | set aside | – | D1 | – |
| PI-2 2.2, 265 | A20 LG-01 | examined | 1 | – | LG-02 |
| PI-2 2.2, 266 | A20 CH-06 | examined, new look | 5 | – | section 8.3, HP-32 |
| PI-2 2.2, 267 | A20 CH-07 | set aside | – | D1, D6 | – |
| PI-2 2.2, 268 | A20 CH-08 | in part | 5 | D1 | – |
| PI-2 2.2, 269 | A20 LG-31 | set aside | – | D1 | – |
| PI-2 2.3, 1 | A11 FP-10 | set aside | – | D1 | – |
| PI-2 2.3, 2 | A11 RQ-21 | set aside | – | D2 | – |
| PI-2 2.3, 3 | A11 RQ-26 | set aside | – | D1 | – |
| PI-2 2.3, 4 | A11 RQ-36 | examined | 5 | – | – |
| PI-2 2.3, 5 | A11 SB-03 | examined | 3 | – | – |
| PI-2 2.3, 6 | A11 SB-04 | examined | 3 | – | – |
| PI-2 2.3, 7 | A11 XF-02 | examined, new look | 3 | – | section 6.3, TL-01 |
| PI-2 2.3, 8 | A11 GT-07 | set aside | – | D2 | – |
| PI-2 2.3, 9 | A11 SH-54 | in part | 9 | D1, D2 | – |
| PI-2 2.3, 10 | A11 SH-25 | no side | – | – | – |
| PI-2 2.3, 11 | A11 SH-28 | set aside | – | D1 | – |
| PI-2 2.3, 12 | A11 SH-12 | examined | 3 | – | – |
| PI-2 2.3, 13 | A11 SH-24 | set aside | – | D1 | – |
| PI-2 2.3, 14 | A11 LC-08 | set aside | – | D6 | – |
| PI-2 3 | A01-17 | set aside | – | D1, D2 | – |
| PI-2 3 | A01-21 | examined | 1 | – | – |
| PI-2 3 | A03-08 | examined | 9 | – | – |
| PI-2 3 | A03-10 | examined | 6 | – | – |
| PI-2 3 | A03-11 | in part | 5 | D2 | – |
| PI-2 3 | A03-12 | examined | 5 | – | – |
| PI-2 3 | A03-17 | in part | 9 | D1 | – |
| PI-2 3 | A03-19 | set aside | – | D3 | – |
| PI-2 3 | A03-20 | set aside | – | D1 | – |
| PI-2 3 | A03-22 | examined | 9 | – | – |
| PI-2 3 | A03-40 | set aside | – | D1 | – |
| PI-2 3 | A03-41 | in part | 4 | D1, D3 | – |
| PI-2 3 | A03-42 | set aside | – | D3 | – |
| PI-2 3 | A03-48 | examined | 1 | – | – |
| PI-2 3 | A03-51 | examined | 1 | – | – |
| PI-2 3 | A04-01 | examined | 5 | – | – |
| PI-2 3 | A04-28 | examined | 4 | – | – |
| PI-2 3 | A04-35 | set aside | – | D2 | – |
| PI-2 3 | A05-11 | examined | 3 | – | – |
| PI-2 3 | A05-15 | examined | 5 | – | – |
| PI-2 3 | A05-17 | in part | 4 | D2 | CC-31 |
| PI-2 3 | A05-18 | in part | 4 | D2 | – |
| PI-2 3 | A05-19 | in part | 4 | D2 | CC-31 |
| PI-2 3 | A05-50 | examined | 9 | – | – |
| PI-2 3 | A05-51 | examined | 9 | – | – |
| PI-2 3 | A05-53 | examined | 9 | – | – |
| PI-2 3 | A05-54 | examined | 4 | – | CC-01 |
| PI-2 3 | A05-55 | examined | 3 | – | – |
| PI-2 3 | A06-04 | set aside | – | D2 | – |
| PI-2 3 | A07-30 | set aside | – | D1 | – |
| PI-2 3 | A08-03 | examined | 3 | – | – |
| PI-3 4, 1 | A01 B-26 | examined | 1 | – | – |
| PI-3 4, 2 | A01 W-18 | examined | 3 | – | – |
| PI-3 4, 3 | A01 S-30 | examined | 2 | – | EV-30 |
| PI-3 4, 4 | A01 W-20 | examined | 1 | – | LG-36 |
| PI-3 4, 5 | A02 L-32 | examined | 5 | – | – |
| PI-3 4, 6 | A02 V-10 | set aside | – | D1, D2 | – |
| PI-3 4, 7 | A02 V-12 | set aside | – | D1, D2 | – |
| PI-3 4, 8 | A02 T-44 | set aside | – | D1 | – |
| PI-3 4, 9 | A02 F-45 | in part | 4 | D1 | – |
| PI-3 4, 10 | A02 K-01 | set aside | – | D1 | – |
| PI-3 4, 11 | A02 K-15 | examined | 9 | – | – |
| PI-3 4, 12 | A02 K-32 | examined | 4 | – | – |
| PI-3 4, 13 | A02 K-34 | set aside | – | D1 | – |
| PI-3 4, 14 | A02 K-36 | set aside | – | D1 | – |
| PI-3 4, 15 | A02 K-39 | set aside | – | D2 | – |
| PI-3 4, 16 | A02 K-54 | in part, new look | 5 | D1 | section 8.3 |
| PI-3 4, 17 | A02 K-69 | set aside | – | D1 | – |
| PI-3 4, 18 | A02 K-78 | set aside | – | D1 | – |
| PI-3 4, 19 | A03 D-07 | examined, new look | 6 | – | section 9.3, 13.3 |
| PI-3 4, 20 | A03 D-09 | examined, new look | 6 | – | section 9.3, 13.3 |
| PI-3 4, 21 | A03 D-25 | in part | 10 | D3 | section 13.3 |
| PI-3 4, 22 | A03 D-26 | set aside | – | D1 | – |
| PI-3 4, 23 | A03 D-30 | examined | 5 | – | – |
| PI-3 4, 24 | A03 H-10 | examined, new look | 9 | – | section 12.3 |
| PI-3 4, 25 | A03 H-13 | set aside | – | D1 | – |
| PI-3 4, 26 | A03 H-41 | set aside | – | D3 | – |
| PI-3 4, 27 | A03 H-42 | examined | 7 | – | XR-30 |
| PI-3 4, 28 | A03 Q-31 | examined | 7 | – | – |
| PI-3 4, 29 | A03 Q-41 | set aside | – | D2 | – |
| PI-3 4, 30 | A03 R-11 | set aside | – | D1, D2 | – |
| PI-3 4, 31 | A03 R-26 | examined | 9 | – | – |
| PI-3 4, 32 | A03 R-27 | examined | 9 | – | – |
| PI-3 4, 33 | A03 R-28 | examined | 9 | – | – |
| PI-3 4, 34 | A03 R-29 | examined | 9 | – | – |
| PI-3 4, 35 | A03 R-30 | examined | 9 | – | – |
| PI-3 4, 36 | A03 R-31 | examined | 9 | – | – |
| PI-3 4, 37 | A03 U-01 | examined, new look | 5 | – | section 8.3 |
| PI-3 4, 38 | A03 U-17 | in part, new look | 8 | D3 | section 11.3, 13.3, XR-37 |
| PI-3 4, 39 | A03 U-18 | in part, new look | 8 | D3 | section 11.3, 13.3 |
| PI-3 4, 40 | A03 U-29 | set aside | – | D1 | – |
| PI-3 4, 41 | A03 U-30 | set aside | – | D1 | – |
| PI-3 4, 42 | A03 U-33 | in part | 10 | D3 | – |
| PI-3 4, 43 | A03 U-37 | set aside | – | D2 | – |
| PI-3 4, 44 | A03 U-39 | examined | 5 | – | – |
| PI-3 4, 45 | A03 U-40 | examined | 5 | – | HP-33 |
| PI-3 4, 46 | A03 U-41 | examined, new look | 8 | – | section 11.3, SM-32 |
| PI-3 4, 47 | A03 U-42 | examined | 7 | – | XR-31 |
| PI-3 4, 48 | A03 U-56 | examined | 5 | – | HP-37 |
| PI-3 4, 49 | A03 U-57 | examined | 5 | – | HP-38 |
| PI-3 4, 50 | A03 U-58 | in part | 4 | D3 | – |
| PI-3 4, 51 | A03 Y-08 | examined, new look | 6 | – | section 9.3 |
| PI-3 4, 52 | A03 Y-25 | examined | 6 | – | MD-30 |
| PI-3 4, 53 | A03 Y-27 | examined | 6 | – | – |
| PI-3 4, 54 | A03 Y-37 | examined | 9 | – | – |
| PI-3 4, 55 | A03 E-05 | examined, new look | 1 | – | section 4.3, LG-38 |
| PI-3 4, 56 | A03 E-09 | examined, new look | 3 | – | section 6.3, TL-31 |
| PI-3 4, 57 | A03 E-12 | examined | 9 | – | section 12.3, TW-39 |
| PI-3 4, 58 | A03 E-17 | examined | 1 | – | LG-30 |
| PI-3 4, 59 | A03 E-18 | examined | 1 | – | LG-31 |
| PI-3 4, 60 | A03 E-19 | examined | 1 | – | LG-32 |
| PI-3 4, 61 | A03 E-20 | examined | 1 | – | LG-10, LG-36 |
| PI-3 4, 62 | A03 E-21 | examined | 1 | – | LG-37 |
| PI-3 4, 63 | A03 E-22 | examined | 1 | – | – |
| PI-3 4, 64 | A03 E-28 | examined | 2 | – | EV-35 |
| PI-3 4, 65 | A03 E-29 | examined | 2 | – | EV-35 |
| PI-3 4, 66 | A03 E-36 | examined, new look | 9 | – | section 12.3 |
| PI-3 4, 67 | A03 E-38 | set aside | – | D1 | – |
| PI-3 4, 68 | A03 E-40 | set aside | – | D1 | – |
| PI-3 4, 69 | A03 E-46 | set aside | – | D2 | – |
| PI-3 4, 70 | A03 G-19 | examined | 2 | – | – |
| PI-3 4, 71 | A03 G-23 | in part, new look | 5 | D3 | section 8.3 |
| PI-3 4, 72 | A03 G-37 | examined | 8 | – | SM-31 |
| PI-3 4, 73 | A03 G-51 | examined | 5 | – | – |
| PI-3 4, 74 | A03 G-52 | set aside | – | D6 | – |
| PI-3 4, 75 | A03 G-53 | examined | 6 | – | MD-34 |
| PI-3 4, 76 | A04 CL-16 | set aside | – | D1 | – |
| PI-3 4, 77 | A04 AU-01 | examined | 5 | – | – |
| PI-3 4, 78 | A04 AU-05 | examined | 4 | – | – |
| PI-3 4, 79 | A04 CG-14 | set aside | – | D2 | – |
| PI-3 4, 80 | A05 CA-06 | examined | 3 | – | – |
| PI-3 4, 81 | A05 CM-11 | examined | 3 | – | – |
| PI-3 4, 82 | A05 XC-09 | examined | 1 | – | – |
| PI-3 4, 83 | A05 XC-12 | examined | 9 | – | – |
| PI-3 4, 84 | A06 WI-19 | examined | 3 | – | – |
| PI-3 4, 85 | A06 WI-25 | set aside | – | D1 | – |
| PI-3 4, 86 | A06 WD-22 | examined | 3 | – | – |
| PI-3 4, 87 | A06 EV-23 | examined | 2 | – | EV-30 |
| PI-3 4, 88 | A06 XA-04 | set aside | – | D2 | – |
| PI-3 4, 89 | A06 XA-07 | examined | 5 | – | – |
| PI-3 4, 90 | A07 SR-08 | examined | 3 | – | – |
| PI-3 4, 91 | A07 SR-14 | examined | 2 | – | – |
| PI-3 4, 92 | A07 SR-27 | set aside | – | D2 | – |
| PI-3 4, 93 | A07 SR-34 | examined | 2 | – | EV-31, EV-32 |
| PI-3 4, 94 | A07 SR-35 | examined | 3 | – | – |
| PI-3 4, 95 | A07 SX-01 | examined | 3 | – | – |
| PI-3 4, 96 | A07 EG-16 | examined | 3 | – | – |
| PI-3 4, 97 | A07 RP-04 | examined | 2 | – | – |
| PI-3 4, 98 | A07 XS-05 | set aside | – | D1 | – |
| PI-3 4, 99 | A08 VO-31 | in part | 5 | D1 | – |
| PI-3 4, 100 | A08 VO-34 | set aside | – | D2 | – |
| PI-3 4, 101 | A08 XW-16 | examined | 3 | – | – |
| PI-3 4, 102 | A09 RE-01 | examined | 3 | – | – |
| PI-3 4, 103 | A09 FL-12 | examined, new look | 5 | – | section 8.3 |
| PI-3 4, 104 | A09 GA-07 | in part, new look | 8 | D3 | section 11.3 |
| PI-3 4, 105 | A10 AE-14 | examined | 9 | – | – |
| PI-3 4, 106 | A10 AS-30 | set aside | – | D1, D2 | – |
| PI-3 4, 107 | A11 SH-39 | set aside | – | D1 | – |
| PI-3 4, 108 | A14 DV-32 | set aside | – | D6 | – |
| PI-3 4, 109 | A16 SD-42 | in part | 8 | D2 | – |
| PI-3 4, 110 | A16 JR-37 | examined | 5 | – | – |
| PI-3 4, 111 | A16 JR-40 | examined | 7 | – | XR-35 |
| PI-3 4, 112 | A17 SE-36 | examined | 8 | – | – |
| PI-3 4, 113 | A20 CH-38 | examined | 5 | – | HP-30 |
| PI-3 4, 114 | A20 CH-46 | examined | 1 | – | LG-31 |
| PI-3 5.1 | A04 AU-04 | examined | 5 | – | – |
| PI-3 5.1 | A08 VO-07 | set aside | – | D2 | – |
| PI-3 5.1 | A08 VO-12 | set aside | – | D2 | – |
| PI-3 5.1 | A08 VO-16 | set aside | – | D2 | – |
| PI-3 5.1 | A17 UN-03 | examined | 8 | – | – |
| PI-3 5.1 | A17 SE-04 | examined | 8 | – | – |
| PI-3 5.1 | A17 SE-11 | examined | 9 | – | – |
| PI-3 5.1 | A17 DD-03 | set aside | – | D1 | – |
| PI-3 5.1 | A14 WT-01 | examined | 5 | – | – |

## 5. Breakdown of the count in LG-01 by file

Log calls of the trading program that carry one of the three fields `signal_id`, `trade_id` or `order_id`, or name a trade, a signal or an order without them (AUDIT, section 2.4 and LG-01; counted over the text with Python's syntax reader, nothing was run). Files without such a call are left out.

| File | Log calls | With one of the three fields | Without |
|---|---|---|---|
| `broker/order_monitor.py` | 40 | 1 | 39 |
| `orders/eod_squareoff.py` | 25 | 1 | 24 |
| `signals/signal_processor.py` | 23 | 0 | 23 |
| `capital/kill_switch.py` | 20 | 0 | 20 |
| `orders/smart_tgt_manager.py` | 16 | 0 | 16 |
| `orders/order_reconciler.py` | 109 | 94 | 15 |
| `screening/secondary_screener.py` | 14 | 0 | 14 |
| `broker/zerodha_adapter.py` | 10 | 0 | 10 |
| `orders/shadow_tracker.py` | 9 | 0 | 9 |
| `screening/entry_gate.py` | 9 | 0 | 9 |
| `main.py` | 7 | 0 | 7 |
| `orders/order_placer.py` | 112 | 106 | 6 |
| `orders/mis_autosquareoff.py` | 3 | 0 | 3 |
| `orders/sl_breach_monitor.py` | 3 | 0 | 3 |
| `orders/structure_exit_manager.py` | 13 | 10 | 3 |
| `signals/webhook_receiver.py` | 2 | 0 | 2 |
| `allocation/portfolio_allocator.py` | 1 | 0 | 1 |
| `capital/risk_engine.py` | 1 | 0 | 1 |
| `orders/cnc_gtt_monitor.py` | 5 | 4 | 1 |
| `orders/order_manager.py` | 7 | 6 | 1 |
| `capital/fund_manager.py` | 5 | 5 | 0 |
| `orders/breakeven_manager.py` | 10 | 10 | 0 |
| `orders/cnc_gtt.py` | 2 | 2 | 0 |
| `orders/full_entry_engine.py` | 3 | 3 | 0 |
| `orders/order_protocol_co.py` | 5 | 5 | 0 |
| `orders/order_protocol_limit.py` | 14 | 14 | 0 |
| `orders/tgt_retry_manager.py` | 5 | 5 | 0 |
| **Total (27 files)** | **473** | **266** | **207** |
