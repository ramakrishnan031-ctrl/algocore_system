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
  db_reader.py (masked grep to confirm in the self-check).
