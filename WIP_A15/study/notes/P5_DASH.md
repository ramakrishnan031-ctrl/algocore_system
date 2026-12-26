# Part 5: dashboard backend (46 files, 20,692 lines) + gui-dashboard.service (26). Prefix DB.
## Small files (FULL READ): backend/__init__.py (5), api/__init__.py (1), readers/__init__.py (5), services/__init__.py (5),
## requirements.txt (14), deployment/gui-dashboard.service (26)
- DB-S001 FACT, package docstrings: "isolated, read-only Flask app"; isolation rules I1-I6 named as Rama-mandated: no imports from
  production packages, SQLite opened read-only only, no broker, binds loopback port 8500 loopback only; "Every route is login_required"
  (api/__init__.py); db_reader is "the ONLY SQLite touchpoint" and opens every connection read-only; services/freshness is "the
  market-clock authority"; services docstring names a "strategy_panel" module that is not among the 46 files (FACT; to confirm).
- DB-S002 FACT, requirements.txt: separate GUI venv, pinned Flask 3.1.3, Waitress 3.0.2, pyotp 2.9.0, PyYAML 6.0.3, pytest 8.3.4,
  openpyxl 3.1.5 (for /api/export/positions and /api/export/trades; comment ties it to the main requirements.txt line 13); rule I4:
  no broker package.
- DB-S003 FACT, gui-dashboard.service: manual install into /etc/systemd/system (comment: hooks never manage services); After=network.target;
  no BindsTo/Wants on trading-system.service by design ("the trader-down banner is a feature"); Type=simple; User=ubuntu; working
  directory ops_dashboard/ of the deployed tree; ExecStart = the GUI venv's python -m backend.app; Restart=always, RestartSec=10;
  WantedBy=multi-user.target; Description "loopback:8500 behind Tailscale". Access-protection mechanisms NAMED here (names and places
  only, no assessment): loopback-only bind "enforced in code", Tailscale in the description, auth settings in
  backend/config/gui_config.local.yaml (comment: chmod 600, git-ignored; file not opened, D-07 pattern *.local.yaml).
- DB-S004 FACT: the unit sets no TimeoutStopSec and no log destination (systemd defaults; CL-P002 to cite); whether it was installed or
  ran is UNKNOWN / NOT ESTABLISHED.
## app.py (332, FULL READ). Protection mechanisms: names and places only (constraint), no assessment.
- DB-S005 FACT: create_app loads backend/config/gui_config.yaml and deep-merges gui_config.local.yaml when present (L153-168; overlay
  "carries deployment values + auth secrets"; not opened); templates and static from ops_dashboard/frontend/ (static at /static).
- DB-S006 FACT, mechanisms NAMED (names and places only, no behaviour assessed): (1) before_request login guard _enforce_login with
  the exempt endpoints auth.login_get / auth.login_post (L239-256); (2) session cookie settings and session lifetime (keys
  server.session_cookie_secure, auth.session_lifetime_minutes) (L185-194); (3) LoginAttemptTracker from auth.py, configured from
  auth.max_failures and auth.lockout_minutes (L195-198); (4) the Flask session key: auth.secret_key or the key file
  data_store/session/gui_secret_key (L98-139); (5) loopback-only bind, "isolation rule I6" (L313-321); (6) a local-development session
  bootstrap with four named gates (local_dev.auto_login, environment variable OPS_DASHBOARD_LOCAL_DEV, loopback bind, loopback client)
  (L45-96, L222-253).
- DB-S007 FACT: 11 blueprints registered: auth, dashboard, pipeline, capacity, strategies, trading, risk_capital, system, analytics,
  analytics2 ("G5c"), operations ("G5d"); context flags table_export_enabled and reports_download_enabled (default off; comment:
  "enabling table export is Rama's Q3 decision") (L212-220); every response gets Cache-Control no-store and Pragma no-cache (L258-265).
- DB-S008 FACT, page routes: "/" -> dashboard.html; "/<page>" -> one of 29 templates (strategies, signals, orders, positions, holdings,
  capacity, risk, capital, exposure, pnl, services, vm, logs, audit, alerts, slippage, execution, statistics, reports, config, controls,
  capital-risk, strategy-ranking, strategy-health, scanner-attribution, trades -> trade_explorer.html, pnl-analytics, live-activity,
  trade-logs), unknown -> 404 "Not found"; 500 -> JSON {"error": "internal error"} under /api/, text otherwise (L267-308). Template
  count against the 33 HTML files: part 6.
- DB-S009 FACT: main() serves with Waitress on bind_host / bind_port / threads (defaults loopback, 8500, 4) and prints the address;
  app.py configures no logging handler. DB-P001 POINT: where Flask's app.logger and Waitress messages go without configuration (Flask
  adds a default stream handler; under systemd stderr goes to the journal) to cite from Flask/Waitress sources if used.
## auth.py (371, FULL READ). Names and places only.
- DB-S010 FACT, mechanisms NAMED: password check against a stored hash (hash_password / verify_password, L42-63); TOTP second factor
  with pyotp (verify_totp, L66-84; keys auth.totp_secret, auth.totp_disabled); login-failure handling LoginAttemptTracker (L90-188)
  used by authenticate() (L208-253) with the audit log event "auth.login_throttled" on logger ops_dashboard.auth (L247-251); the
  login_required decorator (L260-268); auth blueprint routes GET /login, POST /login, GET|POST /logout (L277-304). The module docstring
  (L4-6) calls the failure handling a lockout; the class docstring (L91, "S3 (2026-07-17)") calls it a throttle (FACT, names only).
- DB-S011 FACT, setup CLI "python -m backend.auth --setup" (L310-367): writes an auth block (keys username, password_hash, totp_secret,
  max_failures, lockout_minutes, session_lifetime_minutes) into the --config path, default backend/config/gui_config.yaml (L33,
  L339; the comment at L312-314 says on the VM it targets the git-ignored gui_config.local.yaml), and prints the configured values to
  the console. Credential flow named by type and place only (project rule 7); no values copied.
- DB-S012 FACT: auth.py is the only backend file that writes a file other than the session-key file noted in DB-S006, and only in the
  manual setup CLI (to confirm when the remaining files are read).
## config/gui_config.yaml (109, FULL READ)
- DB-S013 FACT: header: isolation rule I1 "production constants are DUPLICATED here BY VALUE", I2 read-only DB, I6 loopback bind.
  paths: main_db, analytics_db, logs_dir, reports_dir (reports/output), config_dir, data_store (sentinel flags), all six as absolute
  PC development paths (not copied; comment: "G2c deployment overrides these with the VM paths").
- DB-S014 FACT: scorecard thresholds (strategy_score.py): red_pnl_floor -500.0, red_failed_orders 3, red_consec_losses 3,
  yellow_silence_min 90, yellow_win_rate_pct 40.0 with yellow_min_closed 3, yellow_failed_orders 1, yellow_capacity_pct 90.0;
  silence tiers green <= 30 min, yellow <= 120 min, red above or none.
- DB-S015 FACT: reports_download_enabled false ("Q3 pending with Rama"); table_export_enabled absent (app.py default off); server
  loopback, port 8500, 4 threads; trader_metrics health_url and metrics_url on the loopback port 8080 (healthcheck_server.py, SP part 3),
  timeout 2 s; poll 5,000 ms in market/active window, 60,000 ms off-hours; units probed with "systemctl is-active":
  trading-system.service, token-watcher.service, alert-watcher.service, trading-watchman.service, security-watcher.service,
  cron-watchdog.timer.
- DB-S016 FACT: market_clock duplicated from config/system_config.yaml: market_open 09:15, entry_start 10:00, entry_end 15:00,
  eod_squareoff 15:17, market_close 15:30, active weekdays Mon-Fri; at the snapshot entry_start, entry_end and eod_squareoff_time
  match system_config.yaml L28, L47, L49; system_config special_sessions (L114-122) holds only a commented example, and the GUI clock
  has no special-session or holiday key. INTERPRETATION: a later change on one side is not carried to the other (by-value copy).
- DB-S017 FACT: local_dev.auto_login false, username "local-dev" (L96-98); auth block keys username, password_hash, totp_secret
  (all three empty strings in the tracked file), max_failures, lockout_minutes, session_lifetime_minutes (L103-109). The comment at
  L106 and verify_totp's docstring (auth.py L67-78) word the empty-secret case differently (names only, no assessment).
## readers/control_client.py (93), readers/metrics_client.py (79), FULL READ
- DB-S018 FACT, control_client.py: "The dashboard's ONLY link to the G3 control plane" (design document named:
  docs/decisions/CONTROL_PLANE_DESIGN_17-Aug-2026.md, outside A15); HTTP over loopback, default port 8600, base from
  control_plane.base_url or the CONTROL_URL environment variable, timeout control_plane.timeout_sec (default 3 s); a control token
  (type and place only: config key control_plane.token or an environment variable, sent as a request header; L44-47, L58-66); no token
  -> {"available": False, "reason": "no control token configured for the dashboard"}; GET /control/status (get_status) and POST of a
  JSON payload to a given path (post_action); an HTTP error reply -> available True, refused True, status and body passed through; a
  network error -> available False "control plane unreachable: <type>"; never raises.
- DB-S019 FACT + INTERPRETATION: so the dashboard can send control actions to the trading process (screen 17, controls). The "read-only"
  statements of the package docstrings (DB-S001) and the unit comment (DB-S003) concern imports, the DB connection and the bind, not
  the control path. The tracked gui_config.yaml has no control_plane block and the unit sets no Environment= (FACT); where the token
  came from at run time is UNKNOWN / NOT ESTABLISHED. The control-plane server side lives in the trading process (outside A15;
  owner in the handoff map).
- DB-S020 FACT, metrics_client.py: get_trader_health GETs trader_metrics.health_url (default loopback port 8080 /health, timeout 2 s);
  success with a JSON object -> trader_alive True, health body, measured response_ms, http_status 200; an HTTP error reply whose body
  is a JSON object -> trader_alive True with that body and its status (docstring: 503 = degraded but running); other HTTP error ->
  alive False; network/parse failure -> alive False, response_ms None; get_trader_metrics GETs /metrics, any failure -> available
  False. Docstring: "the single authority for 'is the trader up right now'".
- DB-S021 INTERPRETATION (minor, point for AUDIT): the HTTP-error branch does not check for 503, so any error status that carries a JSON
  object body reads as "trader alive".
## readers/config_reader.py (336, FULL READ)
- DB-S022 FACT: get_system_config(today) = config_snapshots' latest row for today (db_reader.latest_config_snapshot) -> config_json
  ["system"] with _source "config_snapshot" + _snapshot_ts; else config/system_config.yaml read directly (_source "yaml_fallback");
  else {"_source": "unavailable"} (L28-53). config_meta returns the snapshot's date, ts, mode, trade_type, account id and the first
  12 characters of config_hash, or source "yaml_fallback" (L229-242).
- DB-S023 FACT: get_strategies parses config/strategies/*.yaml by value: name, display_name, enabled (default True), direction, intent
  (comment corrected 16-Aug-2026: INTRADAY | DELIVERY only), order_protocol, max_concurrent_positions (default 2), entry_start_time,
  entry_end_time, tgt_risk_reward (no default, "—" in the UI) (L56-89). Point: compare the GUI defaults with the production loader's
  defaults (strategies/, outside A15) in the AUDIT.
- DB-S024 FACT: get_scan_webhook_map and get_scanner_registry read config/scan_webhook_map.yaml (scanner -> strategy; the registry also
  passes each scanner's screener URL through unchanged; URLs not copied; comment "measured 16-Aug: 16 scanners -> 16 distinct
  strategies", HISTORICAL measurement) (L92-115, L245-287).
- DB-S025 FACT: get_min_pass_score: config/scoring_weights.yaml min_pass_score, else system config scoring.min_pass_score or
  min_pass_score, else None; labelled "System Score" on screen 4 and called a per-signal fallback (authoritative:
  screener_results.eligible_score) (L118-147). It calls get_system_config(cfg, "") with an empty date (effect depends on
  db_reader.latest_config_snapshot; see db_reader notes).
- DB-S026 FACT: get_cron_jobs reads config/cron_registry.yaml jobs: monitored, enabled (default True), cron_expression, marker_name,
  critical (L150-177).
- DB-S027 FACT, type and place only: load_accounts reads every row of config/accounts.csv as header-keyed dicts ([] on any error) and
  active_account picks the session's account, else is_primary TRUE, else enabled TRUE, else the first row; the docstring names the
  columns account_id, broker, label (client name), is_primary, enabled (L180-216). The roster file was not opened (D-07); the GUI
  shows roster fields on its header (to confirm in api/services).
- DB-S028 FACT: get_scoring_weights returns config/scoring_weights.yaml as-is; get_broker_costs returns config/broker_costs.yaml's block
  for the broker, else the sole block if exactly one, else {} (comment: measured 18-Aug, a single broker key) (L290-336). All
  reads; no writes in this file.
## readers/host_reader.py (369, FULL READ)
- DB-S029 FACT: unit_state runs "systemctl is-active <unit>" (fixed argv, no shell, no sudo, 2 s timeout); non-Linux or no systemctl ->
  "unavailable"; states active / inactive / failed / activating / deactivating / reloading, other text as printed or "unknown"
  (L19-54). unit_change runs "systemctl show <unit> -p ActiveState,StateChangeTimestamp" for screen 2's "last update" (comment: until
  18-Aug the GUI printed its own clock there; HISTORICAL measurements of 18-Aug-2026 quoted) (L57-114). unit_details reads SubState,
  ActiveEnterTimestamp, ExecMainStatus, NRestarts for screen 12; uptime = local wall clock minus the stamp's date and time (timezone
  abbreviation ignored; docstring: correct because VM and dashboard both run in IST) (L117-201).
- DB-S030 FACT: newest_backup = the newest *.db file (by mtime) in <data_store>/backups with name, mtime, size (L204-230); docstring
  ties it to the registry's db_backup job (trading_system-<date>.db). INTERPRETATION (point for AUDIT): any *.db in that folder counts,
  so a pre-deploy or analytics backup (backup_retention keeps "20 pre_* / 14 daily / 14 analytics", output_retention L52-53) can be
  shown as the newest DB backup.
- DB-S031 FACT: vm_stats (Linux only): MemAvailable/MemTotal from /proc/meminfo with used % = (total - available) / total; loadavg;
  cpu_count; CPU % and network bytes/s from two reads of /proc/stat and /proc/net/dev 0.2 s apart inside the request (loopback
  excluded); disk_root (filesystem root) and disk_data (data_store path) via shutil.disk_usage with used_pct = used / total (L237-353).
- DB-S032 INTERPRETATION (point for AUDIT): A15 now shows five disk measures: disk_monitor 75/86 % (SP-S001), system_manager free < 20 %
  (SP-S175), Control Tower 85/95 % used/total (CT-S006), capture_metrics drift off (SP-S133), and the GUI's used/total per path
  (DB-S031); used/total differs from df's Use% (used / (used + available)) when blocks are reserved (rule to cite if used).
- DB-S033 FACT: list_sentinels lists data_store/critical_alert_*.flag files with mtime for the M15 banner (read-only) (L356-369);
  writers of those flags to be named in the handoff map.
## readers/log_reader.py (232, FULL READ)
- DB-S034 FACT, M13 viewer: list_log_files lists files directly inside paths.logs_dir (name, size, mtime); resolve_log_path accepts a bare
  basename only and re-checks the realpath inside the logs folder (PermissionError otherwise); tail_lines reads backwards in 64 KiB
  blocks, at most 2,000 lines and 8 MiB scanned, first partial line dropped; parse_structured parses JSON lines best-effort (ts,
  level, logger, msg, signal_id, trade_id, order_id) with level / text / id filters (id also matched in raw text); "download is not
  implemented anywhere" (docstring) (L1-125). The fields match core/logger.py's JSON line (CL-S005).
- DB-S035 FACT, screen 15: only system_<date>.log, reconciler_<date>.log and trades_<date>.log in the date range are read (debug_*.log
  plain text and the alert-failure JSON shape excluded; the comment's counts "664/664 parsed", "405 rows" are HISTORICAL
  measurements); per file the last per_file (default 2,000) lines; non-JSON and foreign-shape lines are counted and returned; each row
  gets ref_id "LOG-<file>#<index>" (L128-232).
- DB-S036 INTERPRETATION (points for AUDIT): (a) a day file longer than 2,000 lines shows only its last 2,000 lines, and the unread head is
  not counted in the skip counts; (b) the index in ref_id is the position inside the tail window, so once today's file passes 2,000
  lines the same record gets a new ref_id as lines are appended, unlike the comment ("a re-read addresses the same record and a poll
  cannot renumber the feed"); (c) the file date is the trading process's start date (CL-S004), so after midnight records keep going
  into the start day's file and appear under that date.
## readers/db_reader.py (4,205) — FULL READ in chunks
### L1-300
- DB-S037 FACT: the only SQLite access of the GUI: every connection "file:<path>?mode=ro" (uri), timeout 30 s, PRAGMA busy_timeout
  30000, analytics DB ATTACHed read-only as "analytics" (missing/locked -> continue without it); one short-lived connection per call
  (_ro context manager); parameterised queries (L1-107).
- DB-S038 FACT, state sets by value: OPEN_STATES = OPEN, PARTIAL, PENDING_FILL, EXITING ("PUBLIC contract", /api/positions); closed =
  CLOSED, CLOSED_MANUAL; open-position = OPEN, PARTIAL, EXITING; pending = PENDING_FILL; executed = PENDING_FILL, OPEN, PARTIAL,
  EXITING, CLOSED, CLOSED_MANUAL; risk-reject family 10 REJECTED_* statuses; capital-reject family REJECTED_CAPITAL,
  REJECTED_RESERVE_FAILED, REJECTED_SIZING_VALID (L20-57).
- DB-S039 FACT: header readers: schema_meta schema_version; session row id=1 (session_date, account_id, broker, mode, trade_type,
  session_start, last_updated); kill_switch_state row id=1, default {"state": "INACTIVE"} when absent (L113-141).
- DB-S040 FACT, pipeline counts (today): webhook_audit by date: received = SUM(signals_accepted) + SUM(signals_rejected), validated =
  accepted, posts = rows, rate_limited = response_code 429, last ts; signals status 'DUPLICATE' with received_at LIKE today% (docstring:
  ~0 on live, TTL dedup drops duplicates before insert and they sit in signals_rejected); risk / capital reject families by
  received_at; ENTRY orders with placed_at LIKE today%: created = rows, placed = rows with non-empty placed_at, filled = status
  COMPLETE; SL / TGT legs COMPLETE by filled_at; trades CLOSED / CLOSED_MANUAL by exit_time with "other exit" = exit_reason not
  SL_HIT / TGT_HIT (L147-259).
- DB-S041 FACT + INTERPRETATION (point for AUDIT): orders_entry_counts filters on placed_at LIKE today%, so every counted row already has
  a non-empty placed_at: "created" always equals "placed", and an ENTRY order created but never placed is not counted at all.
- DB-S042 FACT: daily_trades_used counts trades created today in the executed set (14-Aug-2026 correction; HISTORICAL measurement
  "18 vs 3"); the comment names capital/state_store.py, which does not exist in the snapshot; the engine function is
  core/state_store.py count_trades_today L734-756 with the same six statuses and the created_at date (FACT, cross-check).
### L300-620
- DB-S043 FACT: open_positions_count = trades in OPEN_STATES (PENDING_FILL included); delivery_open_count / delivery_daily_used = trades
  whose ENTRY order has product CNC (open now / placed today) (L299-328).
- DB-S044 FACT: realized_loss_today = |SUM(fm_ledger.pnl_delta)| over today's RELEASE_USED rows with pnl_delta < 0 (losses only, gains
  not netted) (L331-340). Point for AUDIT: compare with the engine's daily-loss basis (capital/, outside A15).
- DB-S045 FACT: opening_capital = balance_after of the day's first INIT row by ts (fm_ledger.date = today), None if none or <= 0
  (comment 25-Jul-2026: the earlier SUM doubled on restart days; HISTORICAL measurements; capital_snapshot fallback removed as the table
  had 0 rows) (L343-379). capital_usage: margin_used = SUM(trades.margin_reserved) for OPEN/PARTIAL/EXITING, margin_reserved = the same
  for PENDING_FILL, realized_pnl_today = SUM(pnl_delta) of today's RELEASE_USED rows ("ALREADY NET"), cash_floor = opening total -
  margin_used (pending not subtracted; 0.0 when no opening total) (L382-426).
- DB-S046 FACT: current_total_capital and last_capital_sync take the latest INIT or SYNC row (bucket 'both') with date(ts) = today
  (L443-486), while opening_capital filters on the stored date column. DB-P002 POINT (rule to cite): SQLite's date() applied to an ISO
  string carrying "+05:30" returns the UTC date, so a row stamped between 00:00 and 05:30 IST falls on the previous day.
- DB-S047 FACT: capital_by_segment / strategy_capital_by_segment split margin_reserved into intraday (no CNC ENTRY order) and delivery
  (CNC ENTRY order) for open and pending trades (labels mis_real / gtt_real), comment: same operand as capital_usage, SL-M buffer not
  included (L429-549).
- DB-S048 FACT: consecutive_loss_streak = trailing count of net_pnl < 0 over the last 200 closed trades of all strategies by exit_time
  (stops at the first >= 0; NULL skipped) (L552-571). Point: compare with the engine's consecutive-loss rule (outside A15).
- DB-S049 FACT + INTERPRETATION (point for AUDIT): strategy_trade_stats counts today's trades with status NOT GLOB 'REJECTED*' (L577-610),
  so FAILED and CANCELLED rows count as trades here, unlike daily_trades_used's executed set corrected on 14-Aug (DB-S042); the
  section title names services/strategy_panel.py, absent from the snapshot (DB-S001). strategy_signal_counts = signals by
  received_at today per strategy (L613-620).
### L620-940
- DB-S050 FACT: latest_config_snapshot(today) = newest config_snapshots row for snapshot_date = today, else the newest row of any date
  (L627-641); so the "config as-of" can be an earlier day's snapshot (the date is returned for display), and get_min_pass_score's empty
  date (DB-S025) always takes the newest row. recent_events = last N system_events (timestamp, event_type, scenario, details) (L644-652).
- DB-S051 FACT, signal families (_bucket_case_sql, source docs/G2b1_strategy_attribution.md §0.3): expired = REJECTED_EXPIRED / EXPIRED;
  duplicated = DUPLICATE; rejected = REJECTED*, DROPPED_*, SKIPPED_*, QUEUE_FULL, PLACEMENT_FAILED, TIMEOUT; accepted = everything else
  (L659-681). Used by strategy_signal_funnel (per strategy, stored = all, last_signal) and list_signals (L684-704, L817-868).
- DB-S052 FACT: webhook_by_scanner = webhook_audit per scanner_name today (received = accepted + rejected, posts, last ts) (L707-725);
  strategy_order_stats = orders of all legs placed today joined to trades.strategy: created = rows, submitted = status <> 'PENDING',
  filled = COMPLETE, rejected = FAILED, cancelled = CANCELLED, last FAILED placed_at (L728-750).
- DB-S053 INTERPRETATION (point for AUDIT): an order with status 'REJECTED' (a status the engine's own queries list, core/state_store.py
  L1165) is not counted in the "rejected" bucket, only FAILED is.
- DB-S054 FACT: strategy_perf_stats = today's trades (created today, status NOT GLOB 'REJECTED*'): trades, open, closed, wins, losses,
  net and gross P&L, win/loss sums, best/worst, capital_used_today = SUM(margin_reserved) as ROI denominator ("attribution doc R4"),
  last trade / win / loss times (L753-787). INTERPRETATION (point): FAILED / CANCELLED rows are in "trades" and their margin_reserved,
  if stored, in the denominator. strategy_open_capital = margin and count of currently open trades per strategy (L790-801).
- DB-S055 FACT: list endpoints are capped at 500 rows (_LIST_CAP, surfaced by list_signals_cap) (L808-814); list_signals: the date's
  signals newest first, LEFT JOIN trades on signal_id, product from the first ENTRY order (MIS / CO -> Intraday, CNC -> Delivery,
  else None), entry-order placed/filled times, family, and a derived result (Expired, Duplicate, Rejected, Received for QUEUED,
  Accepted, SL Hit, TGT Hit, Trade Closed, Order Filled, Order Created) (L817-907); list_orders: orders placed on the date with
  trade symbol/strategy, entry fill latency from trades.order_to_fill_ms and place_to_fill_ms by julianday difference (L910-940).
### L940-1260
- DB-S056 FACT: open_positions_list = OPEN_STATES trades with planned/filled qty, prices, SL/TGT, risk, margin, times and the trade's
  highest innings.inning_number (L944-962); holdings_list = gtt_state rows (system side only; broker side "UNAVAILABLE (G-1/P1)") with
  trade symbol/strategy/created_at/entry price, newest 500 (L965-979).
- DB-S057 FACT: exposure value = COALESCE(actual_position_value_rs, qty_filled * COALESCE(entry_actual_price, entry_target_price)) over
  OPEN_STATES trades: worst symbol, worst sector (NULL -> 'UNKNOWN'), largest single value (L986-1014); exposure_breakdown = gross total,
  per strategy (value, margin, count), top-N symbols (L1169-1197). Other capacity actuals: max qty_requested today, ENTRY orders with
  placed_at >= a given ISO time (string comparison), webhook_audit 429 posts today, signals stored today (L1017-1044).
- DB-S058 FACT: strategy_reject_split = risk vs capital reject families per strategy today (L1051-1062); strategy_loss_streaks =
  per-strategy trailing losing closes within the newest 500 closed trades of all strategies (L1065-1089); open_risk_amount_sum =
  SUM(risk_amount) of open trades (L1096-1102).
- DB-S059 FACT: ledger_entries = today's fm_ledger rows newest first (max 500) (L1105-1114); equity_curve_points = cumulative
  RELEASE_USED pnl_delta over today by ts (L1117-1130); pnl_summary_today = trades CLOSED / CLOSED_MANUAL with exit_time today: net,
  gross, charges = gross - net, count, per strategy, per direction (L1133-1166).
- DB-S060 INTERPRETATION (point for AUDIT): the GUI carries two realized-P&L bases for "today": fm_ledger RELEASE_USED pnl_delta
  (capital_usage, equity curve, realized loss) and trades.net_pnl by exit_time (pnl_summary_today); compare RP-S067 / RP-S080 (the
  daily trade review also mixes bases).
- DB-S061 FACT: latest_heartbeats = cron_heartbeat rows with executed_at LIKE today%, "job_name, MAX(executed_at), status ... GROUP BY
  job_name" (same SQLite bare-column reliance as CT-P001) (L1204-1213); latest_preflight = the date's newest preflight_runs row by
  started_at whatever its phase (docstring: phases A 08:30 funds, B 09:14 deployment, C signals) with all its preflight_check_results;
  missing table -> None (L1221-1256).
### L1260-1580
- DB-S062 FACT: preflight_autofix_events = preflight_autofix_log rows of the date (result SUCCESS / FAILED, neither = unresolved)
  (L1259-1277); db_health = main DB size, the time of a real "SELECT COUNT(*) FROM trades", schema_version, journal_mode; connection
  count deliberately not reported (L1280-1329); last_successful_order = newest order with a filled_at, any leg (L1332-1348);
  system_events_recent = newest 40 system_events (docstring: main.py writes STARTUP, SHUTDOWN, CRASH_DETECTED, CONFIG_DIFF,
  KILL_AUTO_CLEARED, EOD_SKIPPED_LATE) (L1351-1366).
- DB-S063 FACT, Control Tower readers: control_tower_open_findings = status 'OPEN' only, newest 100 by scan_time (ACKNOWLEDGED not shown)
  (L1369-1379); the audit feed's control_tower source = findings with scan_time today (L1442-1449).
- DB-S064 FACT, audit_feed (M14): six sources for today merged newest first, limit <= 500: system_events (all INFO), reconciliation_log
  (COSMETIC INFO, RECOVERABLE WARN, UNRECOVERABLE CRITICAL, other WARN, "(FAILED)" when success is false), webhook_audit (code >= 400
  WARN else INFO), eod_verification (VERIFIED INFO else CRITICAL), preflight (READY INFO, READY_WITH_WARNINGS WARN, other CRITICAL),
  control_tower (its own CRITICAL / HIGH / MEDIUM / LOW / INFO); optional severity filter by exact text (L1382-1454).
- DB-S065 INTERPRETATION (points for AUDIT): (a) the feed mixes two severity vocabularies, so a filter on WARN never shows Control
  Tower HIGH / MEDIUM findings and a filter on HIGH shows no other source; (b) the Control Tower runs at 17:05 (CT-S036), so its
  rows for "today" appear only after that time.
- DB-S066 FACT: telegram_alerts_today = telegram_alerts rows of today (sent_at, severity, title, status, attempts, source_module)
  (L1457-1467; the table's writer is in A14's area); slippage_rows_today = trade_slippage_log by trade_date; execution_log_today =
  order_execution_log by order_timestamp; latency_rows_today = trades created today, status NOT GLOB 'REJECTED*' (L1474-1513).
- DB-S067 FACT: statistics_bundle = per direction over trades closed today (count, wins, losses, net, sums, avg_r = AVG(net_pnl /
  risk_amount) where risk_amount > 0, 0.0 when none), newest 200 closed-today trades with trade_excursions MFE/MAE, and innings
  totals over ALL dates (not today) (L1516-1547). config_snapshot_history = newest 30 (date, ts, hash); config_snapshot_for_date
  (L1550-1567).
### L1580-1900
- DB-S068 FACT: system_metrics_disk_history / system_metrics_history read analytics.system_metrics (timestamp, cpu_pct, memory_mb,
  disk_used_pct) as stored, newest 60 (L1570-1625); docstring "FIXED 15-Aug": the earlier query used ts / id, which the table does not
  have, and the swallowed error left the disk trend empty (HISTORICAL); it says cpu/mem are -1.0 sentinels on the VM and "only disk is
  real". FACT, conflicting comments: size_logger.py says system_metrics.disk_used_pct is the broken one ("live value -1.0 / daily
  0.0", CT-S013). Which is right at run time: UNKNOWN / NOT ESTABLISHED (writer outside A15).
- DB-S069 FACT: closed_trades_today (display columns, charges = stored charges else gross - net, newest 200) (L1628-1641);
  scanner_for_trades via trades.signal_id -> signals.scanner (L1651-1666); strategy_sltgt_hits (SL_HIT / TGT_HIT closed today per
  strategy) (L1669-1682); exposure_by_direction (long, short, net = long - short, counts) (L1685-1703); profit_factor_today = winning
  net / |losing net| over trades closed today, None without losses (L1706-1718); slippage_trend_today = average entry_slippage_rs by
  entry hour (L1721-1737).
- DB-S070 FACT: slippage_rows_range (screen 10): trade_slippage_log rows with trade_date in range (trade_date = the trade's created_at
  day per the docstring), enriched from trades (signal, times, gross/net, tolerance_fraction_used / tolerance_source, retried without
  them on an older DB) and the first ENTRY order's product; no default row cap (L1740-1812).
- DB-S071 FACT: execution_rows_range (screen 11) docstring: four instants are recorded (signals.received_at, screener_results.ts with
  latencies, ENTRY placed_at, ENTRY filled_at); risk and capital evaluation times, order create and exchange accept are not; the
  latency trio is written only on fill by orders/order_manager.py (provenance quoted, total clamped separately) (L1815-1870).
  Cross-check (masked grep, non-test code): exchange_timestamp is only selected by the GUI (db_reader L2255, L2440, L3598) and named in
  data/candle_store.py comments; no writer found (FACT).
### L1900-2220
- DB-S072 FACT: execution_rows_range sorts by the displayed instant (signal time when on the trade's own day, else created_at), no
  default cap (L1874-1914); screening_latencies = screener_results.latencies JSON per signal (ten named screening steps written by
  screening/step_executor.py L178 per the docstring), the latest pass by ts, total = sum of steps (L1917-1961);
  signal_throughput_range = signals per minute over the whole range in SQL (L1964-1979).
- DB-S073 FACT: closed_trades_range (screens 9 / ranking / P&L analytics): CLOSED / CLOSED_MANUAL with exit day in range, no default
  cap (comment: "Screen-09 §12, Rama", earlier limit 2000 removed), gross/net (NULL -> 0), charges (stored, else gross - net, with
  charges_derived flag), margin, risk, product from the first ENTRY order (NULL kept; the service maps it to UNKNOWN) (L1989-2042);
  trades_in_range = trades created in range (any status), capped at 500 (L2045-2069); signals_scanner_funnel_range and
  strategy_signal_counts_range by received day (L2072-2101).
- DB-S074 FACT: screener_scores = MAX(screener_results.score) per signal, named "System Score" (L2104-2119); signal_scores returns
  system_score = MAX(score) and score_threshold = MAX(eligible_score) (retry without eligible_score on an older DB), docstring:
  canonical naming ruled by Rama on 13-Aug-2026 ("Do not fabricate or relabel a threshold as a score"), reversing the mapping shipped
  until then (HISTORICAL) (L2122-2177).
- DB-S075 FACT + INTERPRETATION (point for AUDIT): config_reader.get_min_pass_score's docstring still says "Screen-04 labels this the
  **System Score**" for the configured threshold (DB-S025), which the 13-Aug naming reserves for the achieved score; the page labels
  are checked in part 6.
- DB-S076 FACT: signal_kpi_counts (screen 4 KPI deck) counts families over every stored signal of the date (total = stored signals,
  not the webhook "received" figure) and, through signals JOIN trades, created, filled (entry_time set), SL_HIT, TGT_HIT, closed
  (L2180-2220...).
### L2220-2540
- DB-S077 FACT: trade_story_parts = one trade + its signal (scanner, times, status, rejection_reason and the stored webhook_payload,
  served to the GUI; content not examined) + its orders + order_execution_log rows (L2229-2264); webhook_by_scanner_range;
  recon_actions_for_trades = reconciliation_log rows per trade (L2267-2301).
- DB-S078 FACT, screen 5 (orders, 12-Aug-2026): one row per ENTRY order placed on the date (max 500) with system prices only
  (entry_target_price, sl_initial, tgt_initial; comment: orders.price NULL on all ENTRY rows "456/456 measured 12-Aug", HISTORICAL);
  trade type Intraday for MIS / CO / BO, Delivery for any other non-empty product; fill % ; order value = entry_target_price x
  qty_requested; result Rejected (REJECTED / FAILED), Cancelled, Expired, Partial Fill, Filled, else the status (L2304-2382).
- DB-S079 FACT + INTERPRETATION (points for AUDIT): (a) two product -> trade-type mappings exist: list_signals maps MIS / CO -> Intraday,
  CNC -> Delivery, other -> None (DB-S055) while order_screen_rows maps MIS / CO / BO -> Intraday and any other product -> Delivery;
  (b) order_kpis (screen 5 cards) is computed from order_screen_rows' list, capped at 500 rows, unlike signal_kpi_counts, which avoids
  the cap on purpose (DB-S076); (c) "Total Orders" = filled orders only (comment: "RULE (Rama, 12-Aug)", accepted), percentages over
  all orders, charges from trades.charges of filled rows (L2385-2423).
- DB-S080 FACT: order_exec_context = order_execution_log rows by order_id in chunks of 400 (L2426-2445). Screen 6 (positions): grain =
  trade; system vs broker prices (SL broker = SL leg trigger_price, TGT broker = TGT leg price); comment: orders.avg_fill_price NULL on
  all 927 orders (measured 12-Aug, HISTORICAL); exit-reason counts measured 12-Aug (HISTORICAL); derived status: OPEN / EXITING /
  PENDING_FILL -> Open, PARTIAL -> "Partial Exit", CLOSED_MANUAL or MANUAL / MANUAL_CLOSE_EOD -> Manual Exit, SL_HIT, TGT_HIT, EOD /
  TIMEOUT / CIRCUIT_BREAKER -> Expired, else Closed (GTT_EXIT -> Closed); expected R:R and SL/TGT points per share from system prices
  (L2448-2540...).
- DB-S081 UNKNOWN / NOT ESTABLISHED: whether trades.status PARTIAL means a partial entry fill or a partial exit; core/schema.sql L152
  lists it without a meaning; the GUI labels it "Partial Exit" (point for AUDIT with A11's records). The "Expired" reasons EOD / TIMEOUT
  / CIRCUIT_BREAKER are absent from the comment's own measured list (FACT).
### L2540-2860
- DB-S082 FACT: position_unrealised (LONG (ltp - fill) x qty, SHORT reverse) exists but every caller passes ltp None: the docstring
  states the GUI has "ZERO live-price call sites", so LTP, unrealised, current MTM and the MTM curve are None / "Pending Broker
  Source (G4)" (L2553-2575, L2630-2637, L2773-2858).
- DB-S083 FACT: position_screen_rows (screen 6) = trades dated by COALESCE(entry_time, created_at) on the date (max 500) with a LEFT JOIN
  to ENTRY orders for product and stamps; per row: date/time, trade type (MIS / CO / BO -> Intraday), derived status, qty_system =
  qty_planned, qty_position = qty_filled, SL/TGT points, expected R:R, capital_used = qty_filled x entry_actual_price (L2578-2644).
- DB-S084 INTERPRETATION (point for AUDIT): this reader joins ENTRY orders with a LEFT JOIN, so a trade with more than one ENTRY row
  would appear more than once, which the file's own comments warn against elsewhere and avoid with correlated subqueries
  (L1777-1779, L2002-2007).
- DB-S085 FACT: position_broker_exits = SL trigger_price / TGT price from SL and TGT orders with superseded_by NULL, latest by placed_at
  (a row without a price does not blank an earlier one) (L2647-2684); position_excursions = trade_excursions mfe/mae per trade
  (comment "192 of 589 trades have a row", measured 12-Aug, HISTORICAL) (L2687-2706); position_open_set = all currently open trades
  of any date (L2709-2726).
- DB-S086 FACT: _position_value_of = qty_filled x entry_actual_price ("Rama, 12-Aug"), None when either is missing, not
  actual_position_value_rs (L2729-2753); position_capital_used totals priced rows and counts unpriced ones (L2756-2770);
  position_kpis: open / long / short counts over the open set, total capital used, realized_pnl_today = SUM(net_pnl) of trades with
  net_pnl set and exit_time today (no status filter), opening capital (L2773-2815); position_summary: used, available = opening
  capital - used, total = opening capital, used % , long/short distribution, status breakdown of the dated rows (L2818-2858).
- DB-S087 INTERPRETATION (points for AUDIT): (a) a third realized-P&L variant (no status filter) beside DB-S060's two; (b) two
  "available capital" figures with different operands: capital_usage.cash_floor = opening - margin_reserved (qty x price / leverage,
  DB-S045/S047) and position_summary.available = opening - filled notional (qty x fill price); (c) exposure (DB-S057) uses
  actual_position_value_rs first, while capital used rejects it.
### L2860-3180
- DB-S088 FACT, screen 7 (trade explorer, 14-Aug-2026): row = trade over a date range dated by COALESCE(entry_time, created_at), cap
  _EXPLORER_CAP 2000; results Failed, Rejected, Cancelled, Open, Partial Exit, Manual Exit, SL Hit, TGT Hit, Expired, Closed; ROI =
  100 x net_pnl / margin_reserved (None when margin missing or <= 0); R-multiple = net_pnl / risk_amount; SL (Filled) / TGT (Filled) =
  exit_price only when exit_reason is SL_HIT / TGT_HIT; planned R:R from trades.tgt_risk_reward_applied (no fallback); duration from
  entry/exit times; outcome win / loss / flat by net sign; charges stored, else gross - net only when a P&L exists, else NULL
  (L2861-3180). Comment measurements of 13/14-Aug (977 orders without avg_fill_price; 603 trades with FAILED 278, REJECTED 69,
  CANCELLED 9; scanner = strategy on all trades and 127,246 signals) are HISTORICAL.
- DB-S089 FACT (point for AUDIT): the _EXPLORER_CAP comment says it is "the range cap the other range readers use
  (closed_trades_range)", but closed_trades_range has no default cap since the earlier 2000 limit was removed (DB-S073); the explorer
  query also LEFT JOINs ENTRY orders (fan-out risk as DB-S084).
- DB-S090 FACT: entry slippage positive = adverse (LONG fill - system, SHORT system - fill), per share and %; recorded values from
  order_execution_log ENTRY rows joined on parent_trade_id (comment: its order_id is an internal id, a different id space from the
  broker order id in orders; parent_trade_id back-filled from July, coverage 91 of 246 filled trades, HISTORICAL), else derived with
  slippage_source "derived" (L3002-3172).
### L3180-3500
- DB-S091 FACT: trade_explorer_kpis over the same rows: totals, closed (net set), open, no-exposure (Failed / Rejected / Cancelled), wins,
  losses, win rate over decided, net, gross, charges, average ROI and R-multiple with their bases, profit factor (None without
  losses), best / worst (L3184-3231); trade_explorer_summary: outcome mix, win/loss/flat, by direction, by strategy, coverage of
  recorded vs derived slippage, ROI, recorded R:R (L3234-3289).
- DB-S092 FACT, screen 13 (audit) range readers, each limited (2,000; config 200) and empty on a missing table: system_events by
  timestamp day; config_snapshots in range plus the one before the start (for the first diff); kill_switch_state current single row
  (docstring: "NOT a history of control actions"); reconciliation_log; webhook_audit without scanner_name ("KEEP STRATEGY / REMOVE
  SCANNER"); control_tower_findings by scan_time day; preflight_runs by run_date (L3292-3426).
- DB-S093 FACT: audit_retention_meta = store-wide count, oldest and newest stamp for system_events, config_snapshots,
  reconciliation_log, webhook_audit, control_tower_findings, preflight_runs (not range-filtered; telegram_alerts and cron_heartbeat not
  included) (L3429-3466). It reports what the tables hold; no retention rule is applied by the GUI (FACT).
- DB-S094 FACT + INTERPRETATION (minor point): the "KEEP STRATEGY / REMOVE SCANNER" rule called project-wide is applied in the screen 13
  and 14 readers, while other readers still select the scanner (list_signals DB-S055, trade_story_parts with webhook_payload DB-S077,
  scanner_for_trades, webhook_by_scanner and the scanner-attribution screen DB-S069 / S052).
- DB-S095 FACT, screen 14 (trade logs) windowing rule: a row is admitted when any of its event stamps falls in the window and the
  service filters events by their own time, so each event lands in exactly one window; cap _TL_CAP 8000; scanner never selected,
  webhook_payload not selected (L3469-3500...).
### L3500-3830
- DB-S096 FACT, screen 14 readers: signals by received day (no scanner, no payload); screener verdict per signal (score,
  eligible_score, tier, status, step_results, latencies, ts; newest wins; "never from the fixture-only created_at column"); trades
  with created_at, entry_time or exit_time in the window; orders with placed_at or filled_at in the window; order_execution_log by
  COALESCE(fill, order, created) day (comment: its order_id is the internal id space, join by parent_trade_id); recovery panel from
  reconciliation_log with trade_id and description (limit 500); tradelog_retention = store-wide counts and bounds for signals, trades,
  orders, order_execution_log, reconciliation_log; lookups by id (L3493-3704, L3772-3783).
- DB-S097 FACT, screen 15 structured sources: system_events (comment: only STARTUP / SHUTDOWN / CRASH_DETECTED / CONFIG_DIFF measured, so
  3 of the 11 approved event types are evidenced) (limit 4,000); cron_heartbeat runs (docstring: status SUCCESS / PARTIAL / FAILED;
  "duration_sec is populated on only 4 of 2132 production rows", HISTORICAL) (limit 6,000); syslog_retention for system_events,
  cron_heartbeat, reconciliation_log (L3706-3769). FACT (cross-check): record_heartbeat also writes SKIPPED (CT-S039), a value the
  docstring does not list; the Control Tower runner and size-logger pass duration_sec (CT-S015, CT-S033).
- DB-S098 FACT, screen 18 (live activity, 16-Aug-2026; "gui/18. Live_Activity.png + .txt are BINDING for structure", files outside
  A15): one base = today's stored signals (webhook received deliberately not mixed); cap _ACT_CAP 400; activity_signals_today selects
  s.scanner with the family and trigger_price (L3786-3828), another reader outside the "remove scanner" rule (DB-S094).
### L3830-4205 (db_reader complete: 4,205 of 4,205)
- DB-S099 FACT, screen 18: activity_trade_exits = trades CLOSED / CLOSED_MANUAL with exit_time today (max 400);
  activity_positions_opened = trades with entry_time today (any status) (L3831-3862); activity_day_counts = signals (received_at),
  ENTRY orders (placed_at), trades (entry_time) for one date, used for today and a comparison date (open positions deliberately
  absent) (L3946-3962); activity_strategy_rows = the same three bases per strategy, in SQL over all rows (L3965-4011);
  activity_pulse = per-minute counts of the three (L4059-4079); health_daily_counts / health_strategy_daily_signals = per-day signals
  and entry_time trades, and per-strategy per-day signals, for screen 20 (L4014-4056).
- DB-S100 FACT: activity_pipeline (six stages over today's stored signals): Signal = all; Validation = all - duplicated - expired; Risk =
  Validation - risk-reject family; Capital = Risk - capital-reject family; Order = trades joined to today's signals; Fill = those with
  entry_time; last stamp per stage (L3865-3943).
- DB-S101 INTERPRETATION (point for AUDIT): only duplicated, expired and the two reject lists are subtracted, so signals in the
  "rejected" family for other reasons (REJECTED_* outside both lists, DROPPED_*, SKIPPED_*, QUEUE_FULL, PLACEMENT_FAILED, TIMEOUT;
  DB-S051) are counted as having passed Validation, Risk and Capital; the funnel narrows monotonically but its stages are not exhaustive.
- DB-S102 FACT: signals_rejected_by_status = rejected-family signals today by strategy and status, never the free-text
  rejection_reason (comment cites reports/signal_status.py, RP part 2) (L4087-4106); position_reconciliation_latest = rows sharing the
  newest created_at (comment: scripts/reconcile_positions.py inserts one full set per run with one stamp) (L4109-4126);
  position_reconciliation_timeline = last run, last mismatch (status <> 'OK'), last correction (MAX(resolved_at), None until a manual
  resolve), number of runs, rows in the last run (L4129-4154).
- DB-S103 FACT: holdings_system_rows = all currently open trades with a LEFT JOIN to ENTRY orders for product (NULL kept as unknown),
  max 500 (fan-out risk as DB-S084) (L4157-4186); config_snapshot_trail = newest 40 snapshots with config_json for leaf diffs
  (L4189-4205).
- DB-S104 FACT (whole file): every function opens its own read-only connection; no INSERT / UPDATE / DELETE statement appears in
  db_reader.py (masked grep at 14:5x IST found no executed write statement).
## api/ blueprints
### capacity.py (16), pipeline.py (16), dashboard.py (53), strategies.py (57), FULL READ
- DB-S105 FACT: GET /api/capacity -> services.capacity.build_capacity; GET /api/pipeline -> services.pipeline_state.build_pipeline ("13
  stage cards + halt rail"); both login_required.
- DB-S106 FACT: GET /api/dashboard: IST now/today from services.freshness; one trader-health probe (metrics_client) shared with
  summary_bar.build_summary; events = live_activity.build_recent_events (today's trading events, comment: system_events holds only
  STARTUP / SHUTDOWN / KILL_AUTO_CLEARED / CONFIG_DIFF "measured on production", HISTORICAL); signals sparkline; service_health =
  host_reader.all_units_with_change; freshness = freshness.freshness_state.
- DB-S107 FACT: GET /api/strategies (strategy_tower.build_strategy_tower), GET /api/strategies/<name> (404 for an unknown name), GET
  /api/export/strategies = XLSX of the same tower rows through four filters, via analytics2._xlsx ("Replaces G2a /api/strategy_panel").
- DB-S108 FACT + INTERPRETATION (point for AUDIT; templates in part 6): the export route checks login only; the table_export_enabled /
  reports_download_enabled flags (default off, DB-S007) are template flags, and no server-side check of them appears in these routes.
### operations.py (136), system.py (141), FULL READ
- DB-S109 FACT, operations.py: GET /api/controls-summary (operations.build_controls_summary; docstring "read-only Controls, L4 — ZERO write
  path"); GET /api/controls/screen (controls.build_controls_screen); POST /api/controls/action with an allowlist of five actions:
  entries.pause -> /control/entries/pause, entries.resume -> /control/entries/resume, trading.stop -> /control/full-stop,
  strategy.toggle -> /control/strategy, limits.update -> /control/limits; the request's payload is forwarded with actor = session
  user (default "dashboard") through control_client.post_action; unreachable -> 503 {applied False, reachable False}; reply ->
  applied = (upstream status 200), ok = upstream ok and 200, state / error passed through (L28-87). Section comment: "Rama, 17-Aug:
  Screen 17 is the operational control surface. L4's read-only interpretation is superseded" (design document
  docs/decisions/CONTROL_PLANE_DESIGN_17-Aug-2026.md); "THE DASHBOARD STILL WRITES NOTHING ITSELF" (no DB write, no production import).
- DB-S110 FACT: GET /api/export/controls-screen = XLSX of the same controls payload (does not contact the control plane); GET
  /api/trade-logs (period today / week / month / custom, default week, filters from, to, strategy, scanner, exit_reason); GET
  /api/activity (limit, default 100) (L90-136).
- DB-S111 FACT, system.py: GET /api/services = enabled registry jobs with today's latest heartbeat; status = heartbeat status, else
  "PENDING" when monitored, else "UNMONITORED" (comment: "expected-vs-actual is visual"); plus units (systemctl is-active), trader
  health, Control Tower OPEN findings (L28-52). INTERPRETATION (point for AUDIT): no due-time, weekday or holiday logic here, so a
  missed job, a job not yet due, a weekly job and a market-day job on a holiday all read "PENDING".
- DB-S112 FACT: GET /api/vm = vm_stats + system_metrics disk history + "cpu_ram_history": collected False with the note "psutil absent
  on the VM — system_metrics cpu/mem are -1.0 sentinels" (L55-67; compare DB-S068 / CT-S013); GET /api/logs = file list, or a tail
  (n default 200) with level / q / id filters, 403 on a forbidden name, 404 when absent, "download": "disabled (read-only viewer)"
  (L70-99); GET /api/audit = audit_feed for a given or today's date (limit 500), page / size (<= 200) (L102-122); GET /api/alerts =
  today's telegram_alerts, last 50 lines of logs/failed_alerts.log, critical_alert_*.flag sentinels, note "Telegram is OUTBOUND-ONLY —
  no inbound command channel exists (G0 §3)" (L125-141).
### analytics.py (240, FULL READ)
- DB-S113 FACT, GET /api/slippage (M16, today): tolerance per trade = min(max_slippage_fraction x planned_sl_distance, absolute_cap_rs)
  with values from the system config's entry_gate.slippage_control (GUI defaults 0.22 and 5.0 when absent); breach = entry_slippage_rs
  above the tolerance (entry leg only, "judgement call" comment); per-strategy totals, breaches, average rr_damage_pct; worst 10;
  rankings per scanner (unattributed when no signal link), symbol, price band; through-day trend (L31-100).
- DB-S114 FACT (cross-check config/system_config.yaml L648-700): slippage_control mode sl_fraction, max_slippage_fraction 0.22,
  absolute_cap_rs 5.00, hard_max_slippage_rs 10.0 "ALWAYS applied", override hierarchy by_symbol > by_strategy > by_price_band > global
  (enabled; maps empty at the snapshot), recorded per trade as tolerance_source. INTERPRETATION (point for AUDIT): /api/slippage
  ignores mode, overrides and the hard maximum, so it matches the engine's tolerance only in sl_fraction mode without overrides; screen
  10 uses the per-trade recorded fraction instead (DB-S070): two tolerance computations in one GUI.
- DB-S115 FACT: GET /api/execution = latency buckets 0-100 / 100-250 / 250-500 / 500-1000 / 1000-2000 / 2000+ ms for the three trade
  latencies of today's trades (status NOT GLOB 'REJECTED*'), today's order_execution_log, reconciliation rows via audit_feed (L103-127);
  GET /api/statistics = per direction win rate, average win / loss, expectancy = p(win) x avg win - p(loss) x avg loss, avg R, zero rows
  for a missing side, MFE/MAE list, innings totals (L130-161).
- DB-S116 FACT: GET /api/reports lists *.xlsx in paths.reports_dir with sizes and returns "retention_note": "reports/output has NO
  retention — grows unbounded (G0 §4.4)" and download_enabled from reports_download_enabled ("Q3 (copy-protection bypass acceptance)
  pending with Rama") (L164-185); GET /api/reports/download returns 403 while the flag is false, else sends a bare *.xlsx basename from
  reports_dir (L188-197; a server-side gate, unlike the table exports, DB-S108).
- DB-S117 FACT + INTERPRETATION (point for AUDIT): scripts/output_retention.py is a keep-N reaper for reports/output/ scheduled daily at
  02:10 with --apply (trading-system.cron L33-34) and says it exists because "the ops_dashboard says so in as many words" (L5-7); the
  GUI's "NO retention" note was not updated (HISTORICAL text; whether the reaper ran: UNKNOWN / NOT ESTABLISHED).
- DB-S118 FACT: GET /api/config (config_view.build_config_view, contract-tested), GET /api/config/screen (build_config_center, screen 16,
  GET only) and GET /api/export/config-screen (XLSX via _xlsx with an optional q filter) (L200-240).
### risk_capital.py (341, FULL READ)
- DB-S119 FACT, GET /api/risk: daily-loss limit = risk.daily_loss_limit_pct x opening capital (today's first INIT row); "used" =
  realized_loss_today from fm_ledger RELEASE_USED losses (comment "D2 approved permanent"; get_daily_realized_net_pnl avoided because it
  also sums the EOD RESET_PNL counter-entry, 25-Jul re-label); consecutive-loss streak vs risk.max_consecutive_losses; kill switch state,
  reason, since, by, halted = SOFT_KILL or HARD_KILL; open positions vs risk.max_open_positions; open risk sum (L25-65). Config at the
  snapshot (system_config.yaml L261-317): daily_loss_limit_pct 0.03 ("SOLE daily-loss authority (3% of capital)"), delivery twin 0.03
  ("PRE-TRADE gate only"), max_consecutive_losses 4, max_open_positions 5. UNKNOWN / NOT ESTABLISHED in A15: whether the engine's own
  3 % base is the day's first INIT (not compared here; risk code belongs to its own topic).
- DB-S120 FACT, GET /api/capital: allocated = intraday_bucket_pct x opening; used = margin_used; pending = margin_reserved; remaining =
  allocated - used; deployed_pct = used / opening; realized P&L today; fm_ledger entries newest first (L68-93). GET
  /api/capital/segments (screen 08): real allocation = bucket pct x total_live (latest INIT / SYNC row), capacity = allocation x leverage,
  committed = trades.margin_reserved, order notional derived as committed x leverage, remaining; pay-in / pay-out returned as
  "not observed" (_UNOBSERVED, isolation rule I4 forbids a broker call); basis note "the engine re-reads broker cash once per day"
  (comment claim, not checked in A15); scope note: delivery loss limit is pre-trade only, the post-close breaker is global (L174-302).
  INTERPRETATION (point for AUDIT): two allocation bases in one GUI: /api/capital uses the day's opening, /api/capital/segments the
  latest INIT / SYNC; they differ once a SYNC row moves the total.
- DB-S121 FACT: _PINNED simulation constants (Rama's scenario, 14-Aug-2026: cash 10,000, pay-in 5,000, MIS 6,000 / GTT 2,000 notional,
  0.70 / 0.30, 5x / 1x) are kept apart from live figures under "simulation" (L108-171); they match system_config capital L196-210 at the
  snapshot (intraday 0.70, positional 0.30, INTRADAY 5.0, DELIVERY 1.0, slm_margin_buffer_pct 0.05) as the comment says.
- DB-S122 FACT: GET /api/exposure = exposure_breakdown top 10 + margin vs opening % + long / short / net (L305-321); GET /api/pnl = session
  mode with "single-mode DB: trades are not mode-tagged", pnl_summary_today, equity curve = cumulative RELEASE_USED pnl_delta (realized
  only), closed trades today (L324-341).
### trading.py (613, FULL READ)
- DB-S123 FACT, GET /api/signals (M2): date param accepted when it has the YYYY-MM-DD shape (positions 4 and 7 are "-"), else today, with
  no calendar check (L24-29); family filter accepted / rejected / duplicated / expired; system_score = screener_results.score,
  score_threshold = eligible_score else configured min_pass_score ("CANONICAL, system-wide (Rama, 13-Aug-2026)", "Signal Score" retired);
  rejected rows also carry reject_score and required_score; denominator strip from webhook_audit (received, accepted = validated, rejected
  total, with pre-insert duplicates inside rejected) + stored duplicates and stored count; KPI counts over every stored signal, not the
  capped rows; row cap _LIST_CAP 500 (db_reader L808) (L32-85).
- DB-S124 FACT: GET /api/orders (M3) with a leg allowlist ENTRY / SL / TGT / EOD / CO / CANCEL and status / strategy / symbol filters
  (L88-102); GET /api/orders/screen (screen 05): row grain = ENTRY order, execution context, the same two score quantities, order_kpis,
  and "row_cap" taken from list_signals_cap (the signals cap reused for orders) (L105-136).
- DB-S125 FACT: GET /api/positions (M4): open set (OPEN_STATES), scanner attribution added (G5d), max_open_positions from config,
  "unavailable" ltp / mtm / unrealized / current_rr, "Pending Broker Source (G4)" (L139-169); GET /api/holdings (M5): gtt_state mirror with
  the banner "Broker is authority — local mirror; delivery parked (Slice 2.5)" (L172-181).
- DB-S126 FACT, GET /api/positions/screen (screen 06, 12-Aug): rows + broker-standing SL / TGT (position_broker_exits) + MFE / MAE + scores
  + "rr_configured" = tgt_risk_reward from config/strategies/*.yaml (no price-derived fallback, not reversed for SHORT) (L223-271); "NO
  SCANNER" on screen 06 although the older /api/positions in the same file adds a scanner column (L146-150, L191-192); the endpoint
  applies no filter: kpis and summary are day-wide (position_kpis, position_summary), and the filter twin _apply_position_filters is used
  only by the export (L203-220, L274-302, L349-350). INTERPRETATION (point for AUDIT, check the page in part 6): screen 07's comment of
  14-Aug says browser-only filtering left "the cards and the table silently describing different populations" and moved filtering to the
  server (L488-494); screen 06 still has that shape.
- DB-S127 FACT: the positions export docstring says LTP / Current Value / Unrealized / MTM / Current RR "are NOT columns here" (L338-340),
  but _POS_EXPORT_COLS contains ("LTP", "ltp") and ("Unrealised", "unrealised") (L320); comment and code disagree (point for AUDIT).
  Both trading.py exports build their own openpyxl Workbook (L352, L597), while analytics.py calls analytics2._xlsx "the one shared
  workbook writer" with "no second export architecture" (analytics.py L226-234): three Workbook() builds in the backend (analytics2 L49,
  trading L352, L597).
- DB-S128 FACT, GET /api/trades/screen (screen 07, 14-Aug): range from / to, default to = IST today and from = to minus 30 days, swapped if
  reversed (L378-402); the reader's BETWEEN is inclusive (db_reader L3104), so the default covers 31 calendar dates; rows capped at
  _EXPLORER_CAP 2000 newest (db_reader L2897, L3105-3110) and the KPIs, summary and chip counts are computed from that capped, filtered list
  (L500-526); filters applied server-side before KPIs (Rama, 14-Aug; the "46 rows ... all 271" example is HISTORICAL); chip counts ignore
  only the result filter; options from the unfiltered range. "unavailable" sl_filled / tgt_filled with the reason "orders.avg_fill_price is
  NULL on every order ever placed" (L536-541; db_reader comments "MEASURED 12-Aug ... ALL 927 orders", later "977", L2466, L2882).
  FACT: a writer exists in code (orders/order_manager.py L726-755 update_order_status sets avg_fill_price); whether it is NULL at runtime
  is UNKNOWN / NOT ESTABLISHED (the measurement is HISTORICAL; caller behaviour belongs to the order topic). Export columns add slippage
  source, closure source, exit mechanism, sector (L545-574).
### analytics2.py (690, FULL READ)
- DB-S129 FACT: 26 GET routes, each login_required (docstring list L1-25); _xlsx(sheets, name) writes [(title, header, rows)] with a frozen
  header row (L44-64) and serves every analytics2 export plus the controls and configuration exports; period = today / week / month /
  custom, default today, from / to passed on as given (L68-77).
- DB-S130 FACT: G5c routes /api/strategy-ranking, /api/strategy-health, /api/scanner-attribution, /api/trades (period + strategy / direction
  / symbol), /api/trade-story/<trade_id> (404 when unknown), /api/analytics/pnl (screen 09: strategy, symbol, trade_type, direction,
  attribution dimension default strategy, compare) (L80-148). Screens 09, 10, 11 carry "No scanner filter — strategy IS the scanner
  identity in this system (Rama, 14-Aug)" (L131-132, L159-160, L214-215); compare DB-S094, DB-S114 (today's /api/slippage still ranks per
  scanner) and screen 21 (scanner attribution).
- DB-S131 FACT: screen 10 /api/analytics/slippage (filters strategy, symbol, trade_type, direction, price_bucket, status) and screen 11
  /api/analytics/execution (same plus trade_state CLOSED / OPEN / PENDING / REJECTED / UNKNOWN, a lifecycle axis apart from status = delay
  band); each export calls the same builder with the same arguments; the execution export keeps the NOT-INSTRUMENTED delay rows (L157-260).
- DB-S132 FACT: screen 12 /api/system-health (live snapshot, no period; status / kind filters) + export with "NOT INSTRUMENTED" CPU / RAM /
  Network (L263-302); screen 13 /api/audit-screen (start, end, category, action, status, module, user, q, bucket default 7d),
  /api/audit-detail (ref_id resolved from a fresh build of the same filtered payload; 404) and export (L305-360). The comment calls
  system.py's /api/audit "a today-only 4-field feed" (L307-308), but that route accepts a date parameter (system.py L106-107): comment
  inaccurate (minor point). Point to check in services/audit.py: whether its ref_id is stable between the table build and the detail
  build (compare DB-S036).
- DB-S133 FACT: screen 14 /api/trade-logs/screen (start, end, trade_id, order_id, symbol, strategy, trade_type, direction, event_type,
  status, q), /api/trade-logs/detail (trade_id or signal_id; 404), export of one sheet with no Scanner column (L363-420); screen 15
  /api/system-logs/screen (exact filters service, module, severity, event_type, status, q; contains-search service_q, module_q, message_q,
  ref_q), /api/system-logs/detail (same build + replay; 404), export (L423-479).
- DB-S134 FACT: screen 18 /api/live-activity/screen (category only; KPI strip, pipeline, strategy table, pulse and capital ring describe
  the day, the feed is filtered) + export (L482-519); screen 19 /api/strategy-ranking/screen (period, from, to, trade_type = the strategy
  YAML's intent, "NOT the order product (MIS/CNC)", direction, mode default net_pnl) + export (L522-563); screen 20
  /api/strategy-health/screen (state, trade_type, silent_min read-time view limited to configured thresholds) + export, not using G5c's
  5-value state score (L566-606); screen 21 /api/scanner-attribution/screen (health, trade_type, "(TODAY)"), not using G5c's three-factor
  quality_score, export with the scanner identity only on a mapping sheet (L609-651); screen 22 /api/holdings/screen (symbol, product,
  status, source, trade_type) + export with Current Price, Market Value, Unrealized P&L as NOT INSTRUMENTED (L654-690). The broker side is
  said to be "whatever the most recent 15:45 reconciliation run measured" (L658-659); the cron declares reconcile_positions at 15:45
  Mon-Fri (trading-system.cron L96-97).
- DB-S135 INTERPRETATION (point for AUDIT): the backend keeps older and newer endpoints side by side that name the same quantity but
  compute it differently: trade type (strategy intent vs order product, DB-S079), strategy health score (G5c 5-value vs screen 20
  composite), scanner quality score (G5c three-factor vs screen 21 four-component), slippage tolerance (DB-S114), and today-scoped vs
  period-scoped P&L, slippage, execution and trades.
## services/ (22 files)
### freshness.py (187, FULL READ)
- DB-S136 FACT: IST = UTC + fixed 05:30 (no zoneinfo; reason given: the Windows dev box) (L8-17); weekday = gui_config market_clock
  active_weekdays, default 0-4 (L49-52); market open 09:15-15:30 inclusive, entry window for "activity expected" = entry_start 10:00 to
  eod_squareoff 15:17 inclusive (L55-68); phase() labels WEEKEND, PRE_OPEN, OPEN_PRE_ENTRY, ENTRY_WINDOW (10:00 to entry_end 15:00),
  POST_ENTRY (15:00-15:17), SQUAREOFF (15:17-15:30), POST_CLOSE (L71-92); poll interval 5 s while the market is open, else 60 s (L100-102,
  defaults); naive timestamps are read as IST (L117-136); age never below 0 (L139-145).
- DB-S137 FACT: resolve_period: today = one day, week = trailing 7 days (today-6 .. today), month = trailing 30 days (today-29 .. today),
  custom = the two dates when both have the YYYY-MM-DD shape (swapped if reversed), anything else = today (L148-174). Compare DB-S128:
  the trade-explorer default covers 31 calendar dates.
- DB-S138 INTERPRETATION (points for AUDIT): (a) no exchange-holiday awareness: on a weekday market holiday the GUI treats the market as
  open and entry stages as expected (the engine has utils/holiday_guard.py, the Control Tower skips non-trading days, CT notes); (b) "entry
  window" has two meanings in one file (10:00-15:17 for expected activity, 10:00-15:00 for the phase label); (c) at 15:30 exactly the
  market is open by market_is_open but the phase is POST_CLOSE, and at 15:17 the entry window is open while the phase is SQUAREOFF.
### summary_bar.py (62, FULL READ)
- DB-S139 FACT: header bar = session mode (PAPER / LIVE shown as data), broker / account identity from the account roster file (type and place
  only: config/accounts.csv) with fallback to the session row, trader liveness, kill switch (halted = SOFT_KILL or HARD_KILL), phase, counters
  (received, validated, trades today, open positions, net P&L = capital_usage realized_pnl_today, realized loss, opening capital, profit
  factor) (L17-62). Its docstring says the bar "cannot disagree" with the detail views because the sources are the same (L5-7).
  INTERPRETATION (point for AUDIT): the P&L screen uses pnl_summary_today, a different basis (DB-S060, DB-S087), so equality is not
  guaranteed by construction.
### operations.py (145, FULL READ)
- DB-S140 FACT, build_controls_summary: "read_only": True, and "future_controls": available False, "no write path exists (L4)" (L45-70),
  while api/operations.py accepts POST /api/controls/action since 17-Aug (DB-S109): the summary's statement is out of date (point for AUDIT).
  Trade-type label: force_intraday_only True -> "Intraday Only", else from trade_type (L37-43; system_config L142 force_intraday_only
  false, L149 trade_type BOTH, so "Both" at the snapshot).
- DB-S141 FACT + INTERPRETATION (point for AUDIT): the Telegram switch shown is alerts.telegram_enabled (operations.py L53; controls.py L293,
  L327-329), but the tracked system_config.yaml has alerts.telegram.enabled (L386-387, true) and the engine reads that key
  (alerts/telegram_notifier.py L81-100). The key the GUI reads is absent, so the summary shows None and the controls screen's alert_status
  is "UNKNOWN" whatever the switch says.
- DB-S142 FACT: build_trade_logs (period default week; trades_in_range filtered by strategy, then scanner and exit_reason in Python; system
  score, reconciliation actions; drill note to /api/logs?id=<trade_id>) (L77-101); build_activity merges up to 30 signals, 30 orders, all
  closed trades of today, the 15 newest system events of ANY day (recent_events has no date filter, db_reader L644-652), RELEASE_USED
  ledger rows among the 25 newest, and an active kill switch; rows without a time are dropped and the merge is sorted by the time text
  (L111-145). INTERPRETATION (point for AUDIT): "today" feed can carry older system events; text sorting needs one time format across
  five sources (not verified).
### controls.py (403, FULL READ)
- DB-S143 FACT: screen 17 payload = configuration (always) + live runtime from the control plane (control_client.get_status); live only when
  available and HTTP 200; "never fall back to the config value as though it were runtime truth" (L8-20). Strategy rows: configured_enabled
  = YAML value, live_enabled = live state, order intraday, delivery, shadow last (Rama, 01-Sep), label = display_name (L49-96). FACT
  (static check of config/strategies/*.yaml): 16 files, 13 intraday (one of them the shadow pb01_breakout_retest, enabled false) and 3
  delivery; 3 display names differ from the title-cased key, as the comment says.
- DB-S144 INTERPRETATION (points for AUDIT): (a) live_states.get(name, cfg_enabled) shows the configured value as live when the running
  process does not report that strategy (L71), against the rule in L17-20; (b) enabled_count mixes live and configured values when the
  plane is unreachable (L243-244), while the tile is labelled active strategies.
- DB-S145 FACT: limits (L144-209): three mode-specific (max_concentration_pct, max_position_value_pct, daily_loss_limit_pct with delivery_*
  siblings), two global (max_daily_trades, max_open_positions), "Minimum Eligible Score" from v3_chain.min_pass_score, "Max Qty (Lots)"
  NOT INSTRUMENTED. INTERPRETATION (point for AUDIT): v3_chain is the shadow chain whose thresholds "do NOT gate" (system_config.yaml
  L573-574, L608-609), while the live threshold is config/scoring_weights.yaml L22 min_pass_score, which screens 04 to 07 use first
  (config_reader L118-147); both are 60 at the snapshot, so the display is right today and could diverge without warning.
- DB-S146 FACT: readiness tiles: Broker always UNKNOWN (isolation), Database READY when a read works, Services READY when the control plane
  answered, Capital READY when live limits carry a daily-loss limit, Risk READY only with the kill switch INACTIVE (L99-141). Control
  history = the first 12 rows of audit.build_audit(cfg) with no category filter (L246-252), and "last control change" = the newest of
  them (L35-46, L325). POINT TO CHECK in audit.py: whether these are control actions or any audit events. Export: 5 sheets, None exported
  as "UNAVAILABLE" (L341-403).
### audit.py (732, FULL READ)
- DB-S147 FACT: screen 13 merges seven sources over a date window (default = the last 7 dates ending today): system_events, field-level diffs
  of consecutive config_snapshots (including the snapshot before the window, db_reader L3324-3349), reconciliation_log, webhook_audit,
  control_tower_findings (time = scan_time, which the Control Tower updates on every re-detection, ops/control_tower/db.py L39-40),
  preflight_runs, and the single kill-switch row when not INACTIVE; newest first with ref_id as tie-break; filters applied after the merge
  (L370-434). Every record names no human actor: "auth.py persists nothing"; the recorded actors are "system" and the kill switch's
  triggered_by (L29-43, L249-250, L273). Gaps for user, authentication, source, timeline (only "Applied" real), retention period and
  control history are returned as measured False with reasons (L479-496).
- DB-S148 FACT, answer to the point in DB-S132: the ref_ids are built from database keys (SYSEVT / RECON / WHK / CTF row ids, PREFLT run
  id, KILL triggered_at, CFG snapshot id + field ordinal), so a detail request resolves to the same record as long as the row exists.
- DB-S149 FACT + INTERPRETATION (point for AUDIT), answer to DB-S146: controls.py takes the first 12 of build_audit(cfg)["records"] with
  no category filter, so the controls screen's "Control History" and "Last Control Change" show the newest audit records of any kind
  (webhook receipts, preflight runs, findings), although audit records carry a "Control" category; and control actions sent through
  POST /api/controls/action are not in any of the seven sources unless the trading process records them (server side not in A15).
- DB-S150 FACT: KPIs over the filtered population: total, "Today's Changes" = every record of today, configuration changes, control actions,
  failed = status Failed (webhook response codes >= 400, failed reconciliations, crash, failed preflight), last event (L436-463);
  critical = Risk, Capital, Control or Failed, newest 8 (L603-619). INTERPRETATION (point for AUDIT): webhook receipts count as "changes".
- DB-S151 FACT: sparklines cover the first 120 days of a custom range and the over-time chart the first 400 (L510, L559); rows beyond the
  400-day chart are counted as outside_range; the sparkline has no such count. Distribution percentages and "reconciles" flag (L532-546).
  The bucket argument is accepted and not used (L374).
- DB-S152 FACT + INTERPRETATION (cross-topic, not A15's file): core/config_snapshotter.py L189-200 skips a snapshot when ANY earlier
  snapshot of the same date has the same hash; a change reverted on the same day (A -> B -> A) is not recorded, so the audit diff shows
  A -> B and the return to A only at the next day's first startup. Owner of the snapshotter: to be looked up in the handoff map.
### system_health.py (1124, FULL READ)
- DB-S153 FACT: screen 12 is a live snapshot: six configured units (gui_config units: trading-system, token-watcher, alert-watcher,
  trading-watchman, security-watcher, cron-watchdog.timer) by systemctl state, the trading engine and its /health component checks, the
  database (timed query), the dashboard itself (always HEALTHY); status map active HEALTHY, activating / reloading / deactivating
  WARNING, inactive / failed FAILED, unavailable UNKNOWN; response bands 500 ms WARNING, 2,000 ms FAILED for the engine and the database
  query (L69-81, L204-307, L876-912). VM figures live from /proc and getloadavg on Linux (cpu, ram %, network rate), disk 80 % WARNING /
  90 % FAILED; "NO DATA" (instrumented, nothing here) is kept apart from "NOT INSTRUMENTED" (L157-187, L313-365).
- DB-S154 FACT: the module docstring still lists CPU %, RAM % history and Network as "NOT INSTRUMENTED" (L32-44), while the code reads them
  live (L333-361); the later note at L989-1006 says the old fixed text "stopped being true". The analytics2 export docstring repeats the
  old claim (DB-S132). Persisted CPU / RAM history stays a -1.0 sentinel (L757-798).
- DB-S155 FACT (high importance for screen 12): "Trading readiness" needs preflight's verdict from preflight_runs of today (gate 1) AND the
  live required services (gate 2) (L451-627); auto-recovery reads preflight_autofix_log; broker, login, token, funds, Chartink and
  Broker-API states read preflight check rows (L368-445, L630-653). FACT: no tracked program inserts into preflight_runs,
  preflight_check_results or preflight_autofix_log (masked search of the whole snapshot: only core/schema.sql L1148-1194, core/migrations.py
  L62, dashboard readers, test fixtures and documents); the orchestrator writes a sentinel file and delivers a report
  (scripts/preflight/orchestrator.py L211-231). HISTORICAL: docs/audit/audit_05jul2026.md L265, L310 recorded the same gap ("never wired
  ... 0 rows ever"). INTERPRETATION (point for AUDIT): with no rows, the "authoritative" readiness can only be NOT CONFIRMED or NOT READY,
  never READY, and pillars, broker / token / login / funds, two dependencies and auto-recovery stay UNKNOWN or empty. Runtime table
  contents: UNKNOWN / NOT ESTABLISHED.
- DB-S156 INTERPRETATION (point for AUDIT, only if rows existed): latest_preflight takes the newest run of the day whatever its phase
  (db_reader L1221-1256); phase C (declared 09:15, checks group "Signals", scripts/preflight/checks/signals.py) belongs to no pillar, so
  after 09:15 every pillar would read UNKNOWN and the reason would say preflight "recorded NO check results" (L509-522), although the run
  records its three signal checks.
- DB-S157 FACT + INTERPRETATION (point for AUDIT): the Core Services pillar note says "the Services group declares ZERO checks in the current
  build" (L90-92), but preflight phase A runs six ServiceActiveCheck support checks and phase B one for trading-system.service
  (scripts/preflight/checks/__init__.py L28-55, services.py L84-94). The note is returned to the screen.
- DB-S158 FACT + INTERPRETATION (point for AUDIT): alert colouring maps CRITICAL, ERROR, WARNING, WARN, INFO, SUCCESS only (L682-683),
  while Control Tower findings use CRITICAL > HIGH > MEDIUM > LOW > INFO (ops/control_tower/severity.py L7-24), so HIGH, MEDIUM and LOW
  findings are coloured UNKNOWN (grey). classify_alert promotes a title to HEALTHY when it contains a positive word such as "success" or
  "healthy" and no negative word (L689-713), so words like "unsuccessful" or "unhealthy" would read green; both branches of the
  negative-word test return the same value (L709-710). No producer text with those words was found (one code comment only).
- DB-S159 FACT + INTERPRETATION (point for AUDIT): overall status = worst of ALL listed units, not only the required ones (L912), while
  the code itself says security-watcher is "activating" by design between beats (L69-71, L115-117); so overall reads WARNING through each
  such interval. Readiness knows no market phase: when trading-system.service is stopped outside market hours, the screen reads
  NOT READY (whether and when it is stopped: owner topic / runtime, not established here).
- DB-S160 FACT: Telegram alerts in the alert list and in /api/alerts come from the telegram_alerts table, which has no tracked writer
  (A14 STUDY L343; the same 05-Jul document says so, HISTORICAL). Service events use a six-type map that matches the six types tracked
  code writes: STARTUP, SHUTDOWN, CRASH_DETECTED, CONFIG_DIFF (main.py), EOD_SKIPPED_LATE (orders/eod_squareoff.py L1848),
  KILL_AUTO_CLEARED (capital/kill_switch.py L470); audit.py's map also names RECOVERY and KILL_SWITCH, which nothing writes (a kill-switch
  trigger is therefore visible only through the single current-state row). The two maps rate the same event differently (SHUTDOWN:
  UNKNOWN here, "Success" in audit; CONFIG_DIFF: WARNING here, "Success" there) (point for AUDIT).
- DB-S161 FACT: throughput = hourly sums of per-minute signals, entry orders and entry fills (L818-873); the export has 8 sheets with
  "NO DATA" / "NOT INSTRUMENTED" words for gaps (L1032-1124). Disk thresholds differ from the Control Tower's 85 / 95 % (CT notes)
  (point for AUDIT, with DB-S032).
### system_logs.py (632, FULL READ)
- DB-S162 FACT: screen 15 merges four sources over a date window (default last 7 dates): the dated JSON logs through log_reader (level,
  logger, message), system_events (event type), cron_heartbeat (status), reconciliation_log (recovery) (L281-302). Service = a documented
  prefix mapping of the logger name onto the ten approved service names, else "—" (L71-106); level map DEBUG and INFO -> Info. Error code,
  resolution and trading impact are declared not instrumented; the debug log (plain text) is not parsed (L360-389).
- DB-S163 FACT + INTERPRETATION (point for AUDIT): the type list calls five event types instrumented (three from system_events, two from
  reconciliation_log), so six are not (L46-59), while the gap text says "eight of the eleven approved types have no source" (L366-370) and
  the header says only three are evidenced (L14-17). "RECOVERY" is mapped but never written (DB-S160).
- DB-S164 FACT + INTERPRETATION (point for AUDIT): the panel reads health["broker"]["status"] for "Broker Connector" and vm["status"] for the
  VM dependency (L403, L435-438, L454-460), but system_health returns no "status" key in either block (its _broker_health keys are
  broker_status, login_status, token_status, ...; _vm_health has only per-metric dicts), so both are always shown as not instrumented /
  UNKNOWN even when the values exist.
- DB-S165 INTERPRETATION (point for AUDIT): because log_reader returns only the last 2,000 lines of each day file (DB-S036), the KPI counts,
  severity percentages and donut describe those tails, not the days, with no truncation notice in log_scan; and the detail and replay
  routes rebuild the list, so a log row's ref_id (its position in the tail) can point at another line once today's file grows, against
  the comment "always addresses the row the operator actually clicked" (L529-535, L594-610).
- DB-S166 FACT: every screen-15 build also runs the whole screen-12 build for its health panel (L329, L443-463), including the engine
  probe and the systemctl calls. Export: eight approved columns + reference id, gaps written as NOT INSTRUMENTED (L617-632).
### trade_logs.py (792, FULL READ)
- DB-S167 FACT: screen 14 derives events from stored timestamps on signals, screener_results, trades and orders, because no trade-event table
  exists; thirteen approved event types, of which "Risk Passed" and "Capital Passed" are declared unmeasurable (a passing gate writes no
  row) (L8-46, L422-448). Severity: rejection Error (kill switch Critical), SL hit Warning, TGT hit Info, order failed / rejected Error,
  partial fill Warning (L148-282). KPI: "successful" = closed trades without an error event, "failed" = trades with an error event;
  warnings / errors count events (L358-388). INTERPRETATION (point for AUDIT): "successful" includes losing trades (an SL hit is only a
  Warning), so the card can be read as a win rate.
- DB-S168 FACT (static check of literal extra={...} dicts in non-test code): 14 modules (12 in orders/, broker/order_monitor.py,
  capital/fund_manager.py) put a signal_id, trade_id or order_id into log calls, and none under signals/, screening/ or v3_chain/ does, as
  the module docstring says; so signal-path lines do not reach trades_<date>.log.
- DB-S169 FACT + INTERPRETATION (point for AUDIT): every signal status beginning with GATE_ is emitted as "Signal Rejected" / Error (L178-182),
  while the engine's GATE statuses are GATE_WAITING and GATE_RELEASED_PRICE_HIT / _TIMEOUT / _QUOTE_UNAVAILABLE
  (screening/entry_gate.py L295-312, L501-506) and the dashboard's own funnel counts GATE_* as accepted (db_reader L666-680); the detail
  panel's verdict (L678-681) does not list GATE_ as rejected either. Also: QUEUE_FULL, PLACEMENT_FAILED, TIMEOUT, DUPLICATE and EXPIRED
  are not shown as rejections here, but are "rejected" / "duplicated" / "expired" on the other screens.
- DB-S170 FACT + INTERPRETATION (point for AUDIT): the pinned "Critical Changes" takes audit._config_changes, which returns changes oldest
  first (snapshots ordered ascending, db_reader L3344), and stops at the first 8 risk / capital / control / strategy changes (L553-582),
  so with more than 8 changes in the window the newest are left out; screen 13 sorts newest first before cutting. Also the reader reads
  at most 200 snapshots in ascending order (db_reader L3325, L3344), so a very long window loses its newest ones.
- DB-S171 FACT: the detail view has eight stages; Risk and Capital are always gaps; request / decision / output, latencies and all orders of
  the trade (L627-737). The retention gap text (screener_results 90 d, reconciliation_log 180 d, webhook_audit 90 d, fm_ledger 365 d)
  matches scripts/db_retention.py L59-69. Export: ten approved columns, then severity and reference id (L776-792).
### pipeline_state.py (154), strategy_meta.py (89), FULL READ
- DB-S172 FACT: pipeline = 13 stages with fixed semantic colours (Received ORANGE, Validated GREEN, Duplicate PURPLE, Rejected RED, risk /
  capital rejected ORANGE, orders created BLUE, placed / filled GREEN, SL hit ORANGE, TGT hit GREEN, manual exit GRAY, closed GREEN), a
  zero count is GRAY, the freshest stage within 90 s gets an "active" ring (L39-84, L118-143); rejected = webhook rejects minus stored
  duplicates (L96); halt rail = kill-switch row (L145-152). FACT + INTERPRETATION (point for AUDIT): the rule "FAILURES STILL WIN ...
  RED" (L77-81) can never fire, because build_pipeline passes 0 failures for every stage (L102-116).
- DB-S173 CORRECTION to DB-S138 (a): since 18-Aug the card colour uses no clock (L11-16), so freshness.py's docstring "drives GRAY-vs-RED on
  pipeline cards" (freshness.py L5) is HISTORICAL; the missing holiday awareness affects the poll cadence, the phase badge, the
  expected_activity flag and the ring only.
- DB-S174 FACT: strategy_meta.py documents three different "trade type" functions in the code base (strategy intent; trade product in
  analytics_period; product label in db_reader) and uses the strategy intent for screens 19 and 20 (L22-34) (compare DB-S079, DB-S135);
  its measured counts (16 files, 13 INTRADAY, 3 DELIVERY) match the tracked YAML files.
### strategy_score.py (108), capacity.py (327), FULL READ
- DB-S175 FACT: scorecard badge per strategy: GRAY when disabled; RED when silent while activity is expected (last signal older than 120 min
  or none today), failed orders >= 3, trailing losses >= 3, net P&L <= -500; else YELLOW for silence over 90 min in the entry window, win
  rate below 40 % with at least 3 decided trades, 1 failed order, or position capacity >= 90 %; else GREEN; every non-green badge lists its
  reasons (L38-108). gui_config.yaml scorecard / silence L17-30 carries the same numbers as the defaults. INTERPRETATION (point for
  AUDIT): with no holiday awareness (DB-S138) every enabled strategy turns RED on a weekday market holiday; whether infrequent
  delivery strategies are judged by the same intraday silence limits is checked in strategy_tower.
- DB-S176 FACT: capacity screen = 8 widget rows + 6 groups (29 rows covering the "30 inventory keys", one row holds two keys): quotas with
  used / limit / remaining, status OK, WARNING at 80 %, BREACH at used >= limit, AWAITING without opening capital; config-only rows say
  "live counter in-process only" and never invent a live value; queue depth only from /health; delivery rows INERT when
  force_intraday_only (L30-86, L134-319). Static check: every system_config key the capacity rows read exists in the tracked file.
- DB-S177 INTERPRETATION (points for AUDIT): (a) used = limit reads BREACH, although a count equal to the cap is the normal full state (the
  engine's own comparison belongs to its topic); (b) the "Entry Window" row prints 10:00-15:00 but its INSIDE status runs to 15:17
  (L209-213 with freshness.in_entry_window), so between 15:00 and 15:17 the row reads INSIDE outside its printed window.
- DB-S178 FACT: controls.py's "Simulation Mode" uses the live mode, else a top-level "mode" key of system_config, which the tracked file does
  not have, so it reads UNKNOWN when the control plane does not answer (controls.py L332-336) (adds to DB-S141).
### strategy_tower.py (482, FULL READ)
- DB-S179 FACT: per strategy (every name found in the YAML, the signal funnel, order stats, performance or open capital): webhook receipts
  summed over its scanners from the scanner map, stored-signal buckets, order counts, P&L, ROI = net / Σ margin_reserved of today's
  trades, expectancy, profit factor, SL / TGT hits, health times, the scorecard badge, open margin and position count against
  max_concurrent_positions (GUI default 2 = strategies/schema.py L127; all 16 YAML files set it) (L91-300); four rankings, net P&L
  the default (L302-320); webhook rows whose scanner is not in the map are listed apart as "scanner-level (shared)" (L322-330).
- DB-S180 FACT + INTERPRETATION (points for AUDIT): (a) the silence tier uses expected_activity("received") = market open 09:15-15:30
  (freshness L105-114), not the entry window named in gui_config.yaml L27 ("entry-window gated"); with "none today" = RED, every
  enabled strategy without a signal yet reads RED "silent while activity expected (no signal today)" from 09:15, before the 10:00
  entry start, and the three delivery strategies are judged by the same intraday limits; (b) capital remaining for every strategy is
  taken from the intraday bucket (L160-169), although the three delivery strategies use the positional bucket; (c) the win-rate sparkline
  divides by all closes, the table by decided trades only (L58-60, L373-383).
- DB-S181 FACT: screen 03 export: 18 columns, status SILENT / QUIET / ACTIVE from the silence colour, the same four filters server-side;
  "Allocated" = used + remaining (intraday bucket) (L394-472).
### strategy_ranking.py (435, FULL READ)
- DB-S182 FACT: screen 19 ranks every configured strategy from closed trades in the window (dated by exit_time) with the analytics_period
  aggregator; score = 35 % profit share + 25 % win rate + 20 % average-win share + 20 % trades relative to the busiest strategy; trend =
  score change of more than 5 points against the preceding window of equal length; no trades -> score None, sorted last; trade type
  filters strategies (YAML intent), direction filters trades (L5-37, L93-168, L200-256).
- DB-S183 FACT + INTERPRETATION (points for AUDIT): (a) the range choices are labelled "This Week" / "This Month" (L70-71), but
  resolve_period gives trailing 7 and 30 days (DB-S137); (b) for period "today" the preceding window is the previous calendar date, so on
  Mondays (and after holidays) it is a day without trading and every trend reads unavailable; (c) the insight line "N strategies need
  immediate review" appears for any Declining trend although the comment says no advice is generated (L366-384); (d) average win rate and
  profit factor in the insights are unweighted means over strategies (L391-398).
### analytics_period.py (665, FULL READ)
- DB-S184 FACT: shared period engine over closed trades (dated by exit_time) or trades created in the window: win rate over decided trades
  (a net P&L of exactly zero counts as a trade, neither win nor loss), expectancy, profit factor (None without a losing trade), ROI on
  Σ margin_reserved, best / worst (L9-90); screen 09: one filtered list feeds KPIs, table, curves, drawdown, weekday and time-of-day panels,
  attribution in one dimension at a time, the previous equal-length window as the only comparison (L139-494); derived charges are counted
  and labelled (L431-462); older builders for ranking, scanner attribution, health and explorer are still served by analytics2.py
  L85-109 beside the newer screen builders (cf. DB-S135).
- DB-S185 FACT + INTERPRETATION (points for AUDIT, screen 09): (a) _tod_bucket says exits outside 09:15-15:30 are "counted separately" but
  _heatmap skips them and publishes no count, so they leave the panel unseen (L177-187, L291-304); (b) the drawdown peak starts at the first
  trade's cumulative value, not at zero, so an opening loss is not part of any drawdown and a period of losses only is understated by its
  first loss (L243-271); (c) the drawdown duration uses day-of-month x 1440, so a drawdown over a month end is shown as unavailable or too
  short (L274-288).
- DB-S186 FACT: scanner attribution (older builder): quality score = 100 x accept rate x trade conversion x win rate; open trades count for the
  conversion; "orders" repeats the trade count with a note (L500-549). Strategy health (older builder): state precedence Disabled, Silent,
  Warning, Quiet, Healthy, each with a fixed score 90/70/40/20/none; the chosen period only changes the signal count (L555-599).
- DB-S187 FACT: a trade story has seven stages; Validation, Risk and Capital are always "not captured (G-2)"; it returns the stored webhook
  payload as it is (L605-640). NOTE: DB-S133's stage times (api) must be compared with this in the STUDY.
### config_view.py (973, FULL READ)
- DB-S188 FACT: two read-only builders. (1) /api/config: the latest snapshot's `system` tree in eight groups, strategies and scanners from the files,
  a drift banner today vs the previous calendar date by hash, changed top-level keys (L111-156). (2) screen 16 "Configuration Center": six KPI
  cards, ten category tabs with every leaf ("Advanced" = remainder), four cards of shared parameters, a Mode-Specific panel (nine pairs
  intraday / delivery, both key names printed), Global Limits (four, each with the reason why it is shared), scoring weights, slippage
  tiers, broker costs, comparison with the last snapshot of another hash, parameter history over the last 40 snapshots, "Changed By"
  always unavailable (no source) (L225-894); no strategy or scanner rows since 02-Sep (L189-222); the export filters by the search word
  (L897-973). All 38 config keys read here exist in the tracked files (check cfgkeys2.py).
- DB-S189 FACT (claims checked in code): a delivery entry is gated on the four delivery limits and never borrows the global ones
  (capital/risk_engine.py L327-336); the delivery count and daily caps are separate and delivery positions still count toward the intraday
  cap (L545-585, L652-671); the consecutive-loss breaker is shared (L673-682); the three sizing limits are separate
  (capital/position_sizer.py L374-384). The screen's text agrees with the code.
- DB-S190 FACT + INTERPRETATION (points for AUDIT): (a) the stored JSON is the whole AppConfig: system, broker_costs, broker_limits, slippage,
  scoring, scan_webhook_map, chartink_scanners, nse_holidays and file_hashes (core/config_loader.py L2420-2450; config_snapshotter.py L107-141),
  but both diffs compare only `system` (L56-62, L147, L747, L758), so a changed pass score, broker cost, scanner map or holiday list gives a hash
  change with no parameter row and no note; (b) the hash moves on a comment-only edit (config_snapshotter.py L115-133), so "last change"
  and "previous" can name a day on which no value changed; (c) the note that scanners are not in the snapshot (L13-14, L130-139) is
  wrong for the scan map; (d) the pass score, weights and broker costs come from the files on disk while the header names the
  snapshot as the source (L720-722, L775-784).
- DB-S191 FACT + INTERPRETATION (points for AUDIT): (a) without a snapshot for today the reader returns the newest older one (db_reader
  L627-641), labelled "config_snapshot" with its own date; the "yaml_fallback" label is reached only when no usable snapshot exists at all,
  although the comment says "without today's snapshot the screen reads the YAML" (L712-718); (b) the drift banner compares with the
  previous calendar date, so on Mondays and after holidays it says "not evaluable" (L141-149); (c) the panel shows only the intraday STT and
  stamp duty although broker_costs.yaml holds separate delivery values (stt_cnc_pct, stamp_duty_cnc_buy_pct), against the screen's own
  rule to show both (L198-200, L865-875); they are reachable in the Broker tab; (d) keys without a group (regime, portfolio_allocator,
  v3_chain, watchlist, eod_cleanup) are called "System" in the history (L25-51, L357-361).
### execution_analytics.py (929, FULL READ)
- DB-S192 FACT: screen 11 rows are the trades created in the window, enriched with the persisted signal-to-order, order-to-fill and total times
  (milliseconds, written on fill by orders/order_manager.py L454-502), ten-step screening time, entry / exit times, a delay band
  (FAST up to 2 s, MODERATE up to 5 s, SLOW above, UNMEASURED without a total), a separate trade state, delay buckets, a per-minute
  throughput grid from three clocks, rankings, two warnings (total above 5 s, fill above 3 s), an identity check total = parts per row, and a
  seven-sheet export (L60-929). Risk, capital and exchange delays are shown as NOT INSTRUMENTED with a reason, never as zero (L91-109).
- DB-S193 FACT (checked): order_execution_log.exchange_timestamp exists (core/schema.sql L1071) and its only production writer path
  (orders/slippage_recorder.py L149) is the one the note names; no tracked program stores a risk-evaluation time.
- DB-S194 FACT + INTERPRETATION (point for AUDIT): the text "no capital-evaluation timestamp is recorded anywhere in the system" (L27, L99-100) is
  too broad: every reservation writes an fm_ledger row of type RESERVE with a time and the signal_id (core/schema.sql L518-531;
  capital/fund_manager.py L560-606), so the moment the capital step ended is stored for each reserved signal.
- DB-S195 FACT + INTERPRETATION (points for AUDIT): (a) an entry cancelled before a fill (trade and order CANCELLED, no exit_time, e.g.
  orders/eod_squareoff.py L894-898) is given the state PENDING and the remark "entry order still open", because only REJECT and FAIL are
  tested (L172-192, L352-361); (b) the screening time lies inside signal-to-order, but the composite notes do not name it (L95-96, L758-761),
  so the listed stages cannot be added up; (c) the throughput grid covers every calendar day of the range, weekends and holidays included,
  and calls them "session day(s)" with "a quiet minute is a real zero"; for today it also draws zero for minutes still to come
  (L591-636, L775-784); (d) "Total Orders" is the number of trades in the window, including those without an order row (L732).
### slippage_analytics.py (638, FULL READ)
- DB-S196 FACT: screen 10 aggregates trade_slippage_log rows (one row per completed trade, core/schema.sql L1082-1083) in the window: allowed
  slippage = min(planned stop distance x fraction, cap), then the hard ceiling, with the trade's own persisted fraction when present; status by
  ratio to the allowed value (below 60 % WITHIN, to 100 % NEAR, above EXCEEDED, no value UNMEASURED); five price buckets derived from the
  signal price; rankings; two separate R:R measures, each with its own n; the cost of entry slippage as a labelled counterfactual; trend by
  entry time with the number outside the session stated; a five-sheet export built from the payload (L17-65, L78-638).
- DB-S197 FACT (checked): for the deployed mode sl_fraction this equals the order path's own tolerance (orders/order_placer.py L325-361),
  overrides (through the persisted fraction) and hard ceiling included; it is more exact than /api/slippage (DB-S114).
- DB-S198 FACT + INTERPRETATION (points for AUDIT): (a) the order path also stops an entry on a flat percentage (also_apply_pct_check, true in the
  tracked file; order_placer.py L387-389); the screen neither applies nor mentions this second limit (L134-173), so a fill above the flat
  percentage but inside the tolerance reads WITHIN or NEAR; (b) "Total Orders" and "share of the filtered order population" count
  completed trades, so open positions and rejected entries are absent without a note (L468-482); (c) the module says the last trend bucket
  and outside rows are stated, which is done here (L494-497), unlike the time-of-day panel of screen 09 (DB-S185 a).
### live_activity.py (1,228, FULL READ)
- DB-S199 FACT: screen 18 builds one feed of today's stored events from nine readers in eight categories (signals, ENTRY orders created / filled,
  positions opened, trades closed, risk rejections and the kill row, fund ledger, system_events + cron_heartbeat, telegram_alerts), sorted by
  time with a stable tie-break; the only filter is the category and it narrows only the feed; around it KPI strip, six-stage pipeline,
  strategy table (orders without a trade row are counted as unattributed), winners / losers, four newest system events with the total, alert
  banner, market pulse (60-minute rate against the 60 minutes before), open positions of all dates, capital ring (L190-976). Live MTM, the
  open-positions change, a passed risk check and two system-event types are declared gaps (L599-627). Export = the filtered feed (L979-1002).
- DB-S200 FACT: screen 02's "Recent Events" uses the same builders, keeps only rows dated today, and picks a digest of ten: one signal row at
  most, four per other category, newest first, with the number suppressed (L1005-1197); the signals sparkline = 30 one-minute counts, not
  drawn when all are zero (L1206-1228).
- DB-S201 FACT + INTERPRETATION (point for AUDIT, important): the signal reader returns the newest 400 signals (db_reader L3803-3828) and the risk
  events are derived from that same list (L313-337, L547, L1145), so on a day with more signals older risk rejections are missing from
  the wall and the digest, and by_category / total counts stop at the caps, although the text says the payload "carries the whole filtered
  set" and total_today "is every row the sources produced" (L93-95, L1180-1183). HISTORICAL: the comments measured 24 to 50 signals per
  minute and 3,568 signals by 13:36 on 18-Aug (L1053-1056), at which 400 rows cover about 8 to 17 minutes.
- DB-S202 FACT + INTERPRETATION (points for AUDIT): (a) the alert category and the "Critical Alerts" banner read telegram_alerts, which no
  tracked program writes (DB-S160), so they stay empty and no gap is declared for them; (b) "Recovery Triggered" is listed as
  instrumented (L38-43, L80-85, L618-622), but no tracked program writes RECOVERY (DB-S160); (c) an "Order Filled" event prints the
  planned entry price, not the fill price (L233, L248-256; the reader does not select one); (d) "Order Created" stays yellow "in
  flight" after the order has filled (L236).
- DB-S203 FACT + INTERPRETATION (points for AUDIT): (a) Trading Status reads ACTIVE from the clock and the kill row alone (L653-664); neither the trading
  service nor the entry window is checked, so it can read ACTIVE while the service is down; the basis is printed; (b) the kill row on
  screen 18 has no date test, which the author added only to screen 02 after an old kill had been shown as today's (L338-346, L553,
  L1151-1159); (c) yesterday = the calendar day before, named on the card (L521-525).
### holdings.py (770, FULL READ)
- DB-S204 FACT: screen 22 joins every open system position (all dates, product from the ENTRY order) with the newest run in
  position_reconciliation; OK = Matched, QTY_MISMATCH = Minor Difference, ORPHAN_AT_BROKER / MISSING_AT_BROKER = Mismatch, no record = "Not
  Reconciled", never Matched; symbols seen only at the broker get their own row; broker figures per symbol, system figures per position, each
  with its base printed; value at cost instead of a market value; price fields always unavailable; export with sheets Holdings, Orphans and
  Not Instrumented (L179-770). It states itself that the 15:45 check reads kite.positions() only, never holdings(), so a delivery position settled into
  holdings appears as missing at the broker (L22-33, L141-147); checked: scripts/reconcile_positions.py L158 is the only read.
- DB-S205 FACT + INTERPRETATION (point for AUDIT, important): the screen expects a row with symbol ALL / status ERROR after a failed broker
  read and derives "broker reachable" from it (L214-227, L261-265), but the script returns that row before the insert
  (scripts/reconcile_positions.py L244-254; inserts at L296-298), so it never reaches the table: after a failed read the screen shows
  the previous run and "broker reachable" stays true.
- DB-S206 FACT + INTERPRETATION (point for AUDIT, important): a run writes one row per symbol held on either side and nothing when both sides are
  empty (reconcile_positions.py L256-298), so after a flat day the newest stored run is an older one; its mismatches and its stamp stay on
  the screen as "the most recent 15:45 reconciliation run" (L255-259, L284-288). The run date is shown, its age is not judged.
- DB-S207 FACT + INTERPRETATION (points for AUDIT): (a) position_reconciliation.resolved_at has no tracked writer, so "last correction" and "Resolved At"
  can only be filled by hand in the database (L600-611); (b) a CO product is shown as "Other" (L97-102, L150-155), though the other screens
  call it Intraday (DB-S055); (c) the broker panel shows the account id and broker name from the session row (L576-597).
### scanner_attribution.py (748, FULL READ)
- DB-S208 FACT: screen 21 is built from one strategy_tower build plus today's rejected signals by status and the scanner map: columns signals, accepted,
  rejected (one base: signals stored today), orders, trades, win rate, profit factor, net, quality score (four parts of 25 %: accepted / stored,
  trades / accepted, win rate, share of profit), trend, health; funnel with a note when a later stage is larger; rejection donut in four named
  buckets with every status family listed; ROI and profit factor of the fleet from sums, not from averages; mapping panel with five rows shown
  and all rows exported; health timeline declared as having no source (L275-748). CHECKED: scan_webhook_map.yaml holds 16 scanners for 16
  different strategies, each scanner name equal to its strategy name, each with a URL (scanmap.py).
- DB-S209 FACT + INTERPRETATION (points for AUDIT): (a) "Signals This Week" adds eight calendar days, today and the seven before it (L270-272,
  L301-303, L361), while screen 20's "This Week" adds seven (strategy_health L481-482, L529-531), although the comment says one shared
  constant keeps both equal (L125-128); (b) the "Active Scanners" card counts every scanner whose strategy is not Disabled, not those that
  sent something (L482-495; stated in the comment).
### strategy_health.py (610, FULL READ)
- DB-S210 FACT: screen 20 shows per strategy state (Disabled, Silent, Warning, Quiet, Healthy), counts, a weighted score (activity 30, signal
  quality 25, acceptance 20, trade activity 15, errors 10), trend against its own recent daily average, silence settings (view only, the two
  configured limits), rejection donut on one base, activity series, five warning counts, two panels declared without a source, export
  (L112-610). A disabled strategy has no score.
- DB-S211 FACT + INTERPRETATION (points for AUDIT): (a) the trend baseline divides the preceding seven calendar days by seven, weekends and holidays
  included (L152-172, L208-210), so the average is below a normal trading day; and today's count is a part of a day until the close, so a
  normal strategy reads Declining in the morning and Improving later; the panel then says "Strategy performance is improving / declining"
  although only signal counts are compared (L562-574); (b) a part of the score without evidence counts as zero, so an enabled strategy
  without orders loses the 10 points for errors, and before the first signals every enabled strategy scores 0 (L122-149).
- DB-S212 FACT + INTERPRETATION (points for AUDIT): "No Trades" counts every enabled strategy without a trade today at any hour, weekends included
  (L548-549), while "Scanner Offline" is limited to market hours (L550-552); outside market hours the silence tier is GREEN, so every enabled
  strategy without order problems reads Healthy and is counted in the "Active" card (L345-362; see DB-S180 c).
- DB-S213 INTERPRETATION (summary of the services): the 22 services are read-only builders (no write call found in them); they carry explicit
  "gap" records for values without a source; the points above are differences between what a label or comment says and what is computed.
### Part 5 closing checks
- DB-S214 FACT (answers to the open checks of part 5): (a) services/strategy_panel.py is not in the snapshot; only comments name it
  (services/__init__.py L4, db_reader.py L575, api/strategies.py L6); (b) table_export_enabled is read only for the page flag (app.py L218;
  templates/components.html L166-168): no export route tests it, while reports_download_enabled is tested by the server
  (api/analytics.py L192); a planning document asked for an "endpoint 403" test for both (docs/G5_REDESIGN_PHASE_B.md L373); (c) file writes in the backend:
  the session-key file (app.py L123-131) and the login configuration (auth.py L316-330); no write call in readers, services or API files
  except workbooks built in memory for download.
### Cross-check of the limit figures with the engine (27-Dec-2026; engine code read for comparison only, it belongs to other topics)
- DB-S215 FACT, answers DB-S044, DB-S048 and the UNKNOWN of DB-S119. Daily loss, engine: realized = SUM(fm_ledger.pnl_delta) of today over all entry types (net of gains, and
  zeroed by the end-of-day RESET_PNL row) (core/state_store.py get_daily_realized_net_pnl L2647-2680; capital/fund_manager.py L1597-1609), breach when it is
  negative and its size >= percent x the current in-memory total (capital/risk_engine.py L692-694, L722); the unrealized part is only logged while
  risk.daily_loss_include_unrealized is false (system_config.yaml L324; risk_engine L697-720). Dashboard: losing closes only, gains not netted, against
  percent x the day's opening capital (db_reader L331-340; capacity.py L140-145; risk_capital.py L25-65); the choice is recorded as decision D2 of
  G2a_capacity_inventory.md L278 and "approved permanent" in the code comment. INTERPRETATION (point for AUDIT): the "used" figure can read near or over
  the limit on a day whose net result is far from it, and after 15:17 the engine's figure is zero while the page keeps the day's losses.
- DB-S216 FACT: consecutive losses, engine: today's closes only (risk_engine L345-350 "FIX-183: scope the streak to TODAY"; state_store.recent_trade_pnls L972-998), loss =
  net_pnl < -0.000001. Dashboard: last 200 closes of any day (db_reader L552-571), used by the capacity row (capacity.py L166-167) and by /api/risk
  (risk_capital.py L51). INTERPRETATION (point for AUDIT, important): on the day after a losing run the page can show the limit as reached (BREACH) while the
  engine starts the day at zero and refuses nothing.
- DB-S217 FACT: delivery trades today, engine: executed statuses only, by trades.created_at (state_store.count_daily_delivery_trades L879-893). Dashboard: every CNC ENTRY
  order placed today whatever became of it (db_reader L321-328). The 14-Aug-2026 correction of the same difference for all trades (DB-S042) was not
  applied to this row. Point for AUDIT.
- DB-S218 FACT: open positions, engine: OPEN + PARTIAL + PENDING_FILL plus live reservations and the candidate itself (state_store L639-656; risk_engine L585-618).
  Dashboard: OPEN + PARTIAL + PENDING_FILL + EXITING, no reservations (db_reader L299-306). Small differences while an exit or a reservation is in flight.
  An intraday entry counts all positions, a delivery entry only delivery ones (risk_engine L545-570): the row "Open Positions" is the intraday rule.
## Addition from the text-only name check (tools/sqlnames.py), 27-Dec-2026 IST
- Method as in P3 (names compared as text). ops_dashboard/backend + ops: 58 files, 192 SQL texts, 7 with a name to look at: 5 are parser artefacts (ON CONFLICT ... DO, a docstring, a
  sub-query filter on an alias that exists, db_reader L859), one is a docstring of control_tower/db.py, one is real:
- DB-S219 FACT (CORRECTS the reading in the db_health/last_successful_order note, L1332-1348): the query asks orders for a column "symbol"; orders has no such column (core/schema.sql L315-368; the
  symbol lives on trades). The sqlite3.OperationalError is caught and None is returned (L1346-1347), always. system_health L387-402 then shows the "no data" state with the
  sentence "no order has ever filled in this database" (reason text) in Broker Health and in the export (L1097), whatever the orders table holds. The page prints it through
  gapCell (services.html L182). Important point for AUDIT: a wrong statement presented as a measured absence.
- DB-S220 FACT, test side: the shared fixture seeds filled orders (conftest.py L290, L305, L314) and its orders table has no symbol column either (as the real one), so the reader returns None there
  too; test_screen12_system_health.py L312-320 asserts instrumented True, value None and status UNKNOWN for this field. The test therefore accepts the broken state as the
  expected one.
