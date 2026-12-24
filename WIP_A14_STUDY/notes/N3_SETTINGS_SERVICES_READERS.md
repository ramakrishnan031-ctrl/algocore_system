# A14 STUDY notes, part 3: settings, services, stored data, readers, legacy texts (970aabf3)
Read 24-Dec-2026 from 21:35 IST. Prefix rules as N1. Addresses, chat identifiers and account labels are not copied.

## Settings (config/system_config.yaml L379-463; models core/config_loader.py L884-1123)
- alerts: failed_alerts_log_path "logs/failed_alerts.log" L380; sentinel_dir "data_store" L381; watcher_max_attempts 5 L382; alert_digest_threshold 3 L383; watcher_lock_path L384; watcher_log_path "logs/alert_watcher.log" L385.
- NOT in the file (model defaults used): watcher_interval_sec 60 (CL L1108), watcher_heartbeat_path None (L1109: no heartbeat file), respawn_restart_delta_threshold 3 (L1112), respawn_rate_per_hour_threshold 6.0 (L1113).
- telegram: enabled true L387; bot_token_env TELEGRAM_BOT_TOKEN L388; telegram_alerts_in_paper_mode true L389; max_retries 3 L390; retry_backoff_seconds 2.0 L391; rate_limit_per_minute 20 L392; send_deadline_seconds 8 L393 (comment L393-414: 30 -> 8 on 25-Jul-2026; two attempts on a hung endpoint; "alert fires BEFORE placement"); channels primary enabled L416-418, secondary disabled L419-421; personal_chat_id_env L422 (CL L984 "reserved for v2.1 bot commands; zero sends"); whitelist_only true L423.
- email_fallback L424-447: enabled true L441, smtp.gmail.com 587, env names ALERT_EMAIL_USER/_PASSWORD/_TO L444-446, use_tls. Comment L425-440 (HISTORICAL, 25-Jul-2026): "THIS PATH IS INERT IN PRODUCTION": the three variables are absent from the VM .env, the warning fired 7 times, alert_watcher "has delivered 82 CRITICALs"; left true on purpose.
- smtp L448-463: host, port 587, use_tls, username/from/to addresses (values not copied), password_env ALERT_SMTP_PASSWORD L459, timeout_sec 30 L463. Model: extra=forbid; password or password_env required L923-933; resolved_password raises ValueError when the variable is empty L935-949.
- Models: extra="forbid" everywhere; channels not empty L998-1003; watcher_max_attempts >= 1 L1118-1123. No validator for sentinel_dir, log paths, rate limit, retries, backoff, deadline (zero or negative accepted by the model).
- whitelist_only: grep shows no reader outside the model (check again); personal_chat_id_env: no reader (check again).

## Service, schedule, deployment files
- deploy/systemd/alert-watcher.service (45 lines): --loop L24-25, KillSignal=SIGINT L27, TimeoutStopSec=35 L30, Restart=on-failure L32, RestartSec=10 L33, StartLimitIntervalSec=300/Burst=5 L9-10, EnvironmentFile .env L18, User ubuntu L14, NoNewPrivileges/ProtectSystem=full/PrivateTmp L39-42, WantedBy multi-user L45. Comment L5-8 HISTORICAL: earlier --once + Restart=always, 101,570+ restarts.
- deploy/install_vm_services.sh L20, L31: copies and enables alert-watcher; does NOT start it (L49-50 starts token-watcher only; L65 echo "start manually when ready"). cron-watchdog, security-watcher, trading-watchman not in this script.
- deploy/token_watcher.sh L73-90 send_telegram: from_env + send_alert(level="WARNING"), "no sentinel/email; just a ping"; L93-100 once per IST day per key, flag file written BEFORE the send in /tmp/ts_watcher_state (L25, L95-98); L103 flags cleared when the service runs; keys halt (exit 4) L149, startup (exit 3) L160, crash (backoff) L175. A04/A01.
- cron sentinel_retention 02:05 daily (deploy/cron/trading-system.cron L30-31; config/cron_registry.yaml L82-96): deletes critical_alert_*.delivered older than 7 days; never .flag. .failed and .reason files: no job deletes them.
- cron log_cleanup 00:00 (cron L15-16): logs/*.log not changed for 30 days, so failed_alerts.log and alert_watcher.log too. deploy/logrotate/trading-system: logs/*.log daily, maxage 30, rotate 0 (declared; installation not established). scripts/output_retention.py L111-114: alert_watcher_*.log newest 7 dated files; failed_alerts.log matches no family (refused, kept).
- deploy/setup_uptimerobot.md: outside monitor on /health with e-mail (A15 health server; HISTORICAL how-to).
- deploy/systemd/cron-watchdog.service L5-6: alerts through a sentinel.

## Stored data
- core/schema.sql L861-878 telegram_alerts (table 21): "Tracks every Telegram alert attempt for audit + startup retry of CRITICAL. status: SENT | FAILED | PENDING". grep over all .py/.sql/.sh: NO INSERT or UPDATE outside tests; readers: ops_dashboard db_reader L1457-1467, services live_activity L536/L1149, system_health L718, api/system L137; scripts/backup_restore_drill.py L62 expects the table; tests/crash_test/exactly_once_verifier.py L130-143 reads it. HISTORICAL texts say "vestigial" (docs/SYSTEM_MAP.md L1450-1452; docs/audit/daily_report_redesign_phase0_data_audit_30jun2026.md L122, L160; audit_05jul2026.md L265, L294).
- Files: data_store/critical_alert_<id>.flag/.delivered/.failed + .reason; alert_watcher_attempts.json; alert_watcher_degraded.json; alert_watcher.lock; logs/failed_alerts.log; logs/alert_watcher.log (+ dated copies). Not in any backup job (check A03 records).
- core/state_store.py L325-355: refusal sentinel in the DB folder ("matching where alert_watcher looks" L342).
- core/logger.py L81-104 (L11): third-party HTTP loggers capped at INFO, because urllib3 DEBUG lines carry the bot token in the URL path. A15. processes that use logging.basicConfig instead (runner.py L92, security_monitor L1347, aggregator L307) are at INFO.
- core/evidence_artefact_manifest.txt L1-6: the alerts package files are in the hash manifest (A15 evidence contract).

## Readers and monitors of A14's outputs
- .flag count: preflight recovery AlertBacklogCheck L91-108 (WARN above 50); monitoring_canary L113-122 (more than 20 pending); system_manager L480-486 (any); ops dashboard host_reader L356-369. All count .flag only: .failed is counted by nobody.
- degraded marker alert_watcher_degraded.json: cron_officer L154-170, monitoring_canary L113-122, deploy_assert L70-75 (WARNING, never blocks).
- preflight required_secrets L27-31: TELEGRAM_BOT_TOKEN and TELEGRAM_CHANNEL_PRIMARY; ALERT_SMTP_PASSWORD and ALERT_EMAIL_* not in the list. services.py L85-94: alert-watcher.service must be active.
- Dashboard: api/system.py L125-141 /api/alerts = telegram_alerts rows (never written) + failed_alerts.log tail 50 + .flag list; alerts.html L14-29 "No Telegram alerts today." with an empty table; alerts.html L21 colours 'WARN' only; live_activity L444-474, L812-843 (banner); system_health L680-734 (alerts + control tower findings + sentinels); capital_risk.html L706.
- controls.py L293, L327-329 and operations.py L53 read alerts.telegram_enabled, a key that does not exist (the setting is alerts.telegram.enabled): shown as UNKNOWN / None. Test test_g5d_operations L26 expects None "honest -- not in snapshot".
- reports/daily_trade_review.py L2695-2800: sheet "Telegram" rebuilt from trades; Delivery "SENT" and Retries 0 are literals; the sheet's first row says so.
- scripts/system_manager.py L592, L618: kill-switch lines counted in the log file.
- config/expected_managers.yaml L378: telegram_notifier, ctor "main.py:2243" (line no longer right), "alert-truth is ledger #9's scope".

## Declared but not wired
- Clock skew ALERT tier: core/time_authority.py L68 "Telegram alert, continue trading", broker/clock_skew_probe.py L135-137 "Telegram for ALERT"; main.py L361-378 passes only on_critical_skew; on_alert_skew is passed nowhere (grep) -> no message at the ALERT tier. Critical tier: soft_kill (alert from kill_switch).
