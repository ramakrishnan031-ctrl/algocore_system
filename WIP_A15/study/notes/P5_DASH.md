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
