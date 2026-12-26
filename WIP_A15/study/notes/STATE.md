# A15 STUDY: state

- Started 26-Dec-2026 13:40 IST after ChatGPT's PUSH VERIFIED of the opening commit 5b4adb07 (D-76). Claude alone, max effort for fieldwork.
- Workspace /home/user/a15/study (ev = evidence drafts, root = STUDY draft, notes = per-file notes, tools). Plain copy without the D-07
  excluded files: /home/user/a15/plain (1,435 of 1,438 files; .env.example, config/accounts.csv and step2_cleanup_env_files.txt left out).
- Read legacy files only with tools/mread.py (masks e-mails, IPs, chat ids, tokens, user names). Save with tools/ckpt.sh "msg"
  (wip/a15-topic, WIP_A15/study + project folder a15/study).
- Parts: 1 core+watchman unit; 2 reports; 3 17 scripts; 4 ops/; 5 dashboard backend + gui-dashboard.service; 6 pages, docs, tests.

## Progress
- 13:43 IST: Part 1 read in full (LOG 472, EVC 700, ETL 320, DST 74, MAN 110, WMU 34 = 1,710 lines): notes/P1_CORE.md (CL-S001..S080).
  Open: cite stdlib rules (CL-P001); confirm owners of forward_shadow_record.py, output_retention.py, backup_retention.py, db_retention.py.
  Masking: account ids look like 2-4 capitals + 3-6 digits (now masked); names of people appear in account_registry comments: never copy.
- Part 2 complete: daily_report.py (1,946), daily_trade_review.py (2,924), signal_status.py (156), style_constants.py (118), __init__.py (0),
  output/.gitkeep (1) read in full: notes/P2_REPORTS.md (RP-S001..S082). Cross-checks cited: core/state_store.py get_today_closed_pnl
  (exit-date basis), cron line L114-115, cron_registry L530-574. Checkpoint e2298097 (DTR notes).
- Next: part 3, the 17 scripts (list from tools/a15_paths_from_index.txt + cat.tsv).
- Part 3 complete: the 17 scripts (6,388 lines) read in full: notes/P3_SCRIPTS.md (SP-S001..S185, corrections SP-S095, SP-S165).
  Checkpoint c05f91e4. Cross-checks cited outside A15: core/market_windows.py L263-266, capital/kill_switch.py L315-328, main.py L2180,
  L2260, L3930, L4074; core/schema.sql strategy_metrics; core/analytics_schema.sql candles.
- Next: part 4, ops/ (14 files).
- 14:05 IST: part 4 complete (ops/ 14 of 14, CT-S001..S043, CT-P001), checkpoint f3d1f8e7.
- Next: part 5, dashboard backend (46 files, 20,692 lines) + ops_dashboard/deployment/gui-dashboard.service (26). Notes in
  notes/P5_DASH.md, prefix DB. Order: small files, app.py, auth.py (mechanism names/locations only), config, readers, api, services.
