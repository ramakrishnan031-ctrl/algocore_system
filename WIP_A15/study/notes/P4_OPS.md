# Part 4: Control Tower, ops/ (14 files, 1,335 lines). Prefix CT.
## Small files (FULL READ): ops/__init__.py (7), control_tower/__init__.py (8), model.py (28), health.py (41), status.py (51),
## severity.py (59), disk.py (57), cli.py (64)
- CT-S001 FACT: ops/__init__.py is a docstring-only package marker ("No runtime behaviour depends on this file"). control_tower/
  __init__.py docstring: an AGGREGATOR that reads existing monitors (security_monitor, Cron Officer, Config Auditor, excursion
  reconstruction) and adds data-freshness and disk/backup checks; "Phase 1a ships the FOUNDATION only" (5 control_tower_* tables, schema
  v40, security last_run.json status write, size-logger); aggregator, freshness and report "are Phase 1b/1c" (HISTORICAL: they exist in
  the snapshot).
- CT-S002 FACT, model.py: Finding(category security|cron|config|freshness|disk|backup, severity on the tower scale, resource_type,
  resource_name, reason, location, recommended_action), dedup identity (category, resource_name, reason); SourceResult(source, status
  ok|warn|critical|unavailable|not_run|failed, findings, detail).
- CT-S003 FACT, severity.py: tower scale CRITICAL > HIGH > MEDIUM > LOW > INFO; SECURITY_MAP CRITICAL->CRITICAL, WARNING->MEDIUM (comment:
  login-type warnings and the operator's dynamic source addresses would otherwise page constantly; no address given), INFO->INFO;
  CONFIG_MAP BLOCK->CRITICAL, WARN->HIGH, INFO and PASS->INFO; unknown native -> INFO default; status_for (NI-14, 23-Aug-2026): any
  CRITICAL -> "critical", anything above INFO -> "warn" (LOW counts as warn), INFO-only or none -> "ok".
- CT-S004 FACT, health.py: score = sum of weights over OPEN findings (CRITICAL 100, HIGH 50, MEDIUM 20, LOW 5, INFO 1); band <= 50
  HEALTHY, <= 150 WARNING, <= 300 ATTENTION, else CRITICAL; ACKNOWLEDGED findings excluded (docstring); write_trend_health UPSERTs
  health_score and OPEN critical/high/medium counts into the date's control_tower_trends row without touching the size columns.
- CT-S005 FACT, status.py: freshness roll-up MISSING > OVERDUE > OK; write_status UPSERTs one control_tower_status row per run_date (last
  run of the day wins) with per-domain statuses, disk %, backup MB, OPEN critical/high counts, overall band, last_successful_run.
- CT-S006 FACT, disk.py: findings from size_logger.compute_sizes: disk used >= 95 % CRITICAL, >= 85 % HIGH (resource "/"); growth
  findings (MEDIUM) only when an earlier trend row exists: backups +500 MB and logs +300 MB against the latest earlier row; the logs
  finding is filed under category "disk" with resource name "data_store/logs" (path to check against size_logger).
- CT-S007 INTERPRETATION: A15 holds four disk rules: disk_monitor 75 % / 86 % used with deletion (SP-S001), system_manager warns below
  20 % free (SP-S175), the Control Tower 85 % / 95 % (CT-S006), capture_metrics' disk drift switched off (SP-S133).
- CT-S008 FACT, cli.py: "ct list|ack|unack <id>" on data_store/trading_system.db (core.db_connect.connect(attach=False)); ack sets
  ACKNOWLEDGED with acked_at = now IST (suppressed from the score), unack returns it to OPEN; docstring: single-operator, no
  Telegram-reply ACK; no cron line (manual tool).
## db.py (146, FULL READ), size_logger.py (130, FULL READ)
- CT-S009 FACT, db.py upsert_finding: new finding -> status OPEN, first_seen = last_seen = scan_time; on the identity (category,
  resource_name, reason) it refreshes scan_time, last_seen, severity, resource_type, location, recommended_action; RESOLVED -> OPEN
  (resolved_at cleared); OPEN and ACKNOWLEDGED keep their status; first_seen never changes on update.
- CT-S010 INTERPRETATION (point for AUDIT): severity is not part of the identity, so an ACKNOWLEDGED finding whose severity later rises
  (for example HIGH -> CRITICAL) stays ACKNOWLEDGED and out of the score (health.py) until it is unacked.
- CT-S011 FACT: disk.py puts live figures into `reason` ("disk usage {pct:.1f}% >= ..", "grew {n}MB since {date} ({a}->{b}MB)"), while
  model.py says the reason is a dedup key part to keep stable. INTERPRETATION (point for AUDIT; confirm against aggregator's
  auto-resolve call): each new figure makes a new finding row and the earlier row is auto-resolved, so first_seen restarts and an ACK
  does not carry over.
- CT-S012 FACT, db.py: replace_freshness deletes the run_date's rows and inserts the new set; prior_status_map reads all statuses before
  the run's upserts (for new / re-opened / unchanged); auto_resolve_stale sets RESOLVED + resolved_at for OPEN/ACKNOWLEDGED findings
  in categories that ran this run and were not re-detected (last_seen < scan_time), never in categories that did not run;
  ack_finding (status != RESOLVED) and unack_finding commit at once; open_severities = OPEN only; write_run inserts one
  control_tower_runs row with raw counts; ensure_indexes creates idx_ct_findings_last_seen on every aggregator run.
- CT-S013 FACT, size_logger.py: docstring "Run (cron 17:05 Mon-Fri)"; disk_used_pct from shutil.disk_usage(root) (comment: the
  system_metrics.disk_used_pct value is broken, "live value -1.0 / daily 0.0"; HISTORICAL claim about another component);
  backup_size_mb = recursive size of data_store/backups; log_size_mb = recursive size of logs/ under the root; db_size_mb = size of
  the main DB file only (no -wal / -shm); UPSERT of the four size columns of today's control_tower_trends row (IST date), commit.
- CT-S014 FACT: disk.py names the log-growth finding "data_store/logs" (resource and location) while the measured directory is logs/
  under the root (size_logger L53). INTERPRETATION (point for AUDIT): the finding points to a different folder from the one measured.
- CT-S015 FACT, size_logger main(): logging.basicConfig(INFO) to stderr; any exception -> log error, heartbeat FAILED, exit 1; heartbeat
  "control_tower_size_logger" (SUCCESS/FAILED, duration) unless --no-heartbeat ("used by the render harness"); heartbeat errors
  swallowed. INTERPRETATION: a file removed during the recursive walk (rglob then stat) would raise and fail the whole run.
## aggregator.py (323, FULL READ)
- CT-S016 FACT, security adapter: reads data_store/security/last_run.json; absent -> status "unavailable" + LOW finding (names
  "security-watcher.service" and "F1"); unreadable -> "unavailable" + LOW finding whose reason carries the exception text; timestamp older
  than 15 min -> MEDIUM "security monitor stale — last run {age} min ago (watcher runs ~60s)"; clean == false -> finding at the mapped
  severity (WARNING -> MEDIUM) with count and native max in the reason; status via status_for. Producer of last_run.json is outside A15
  (security monitor; owner to confirm in the handoff map).
- CT-S017 FACT, cron adapter: expected jobs from core.cron_registry.load_cron_registry(config/cron_registry.yaml)
  .expected_heartbeat_jobs(today, config_dir, before_time=now); the running job named by self_job is excluded (comment: its own heartbeat
  and .done marker are written after run_aggregation returns; check_cron_drift at 18:00 is named as its external monitor); today's
  heartbeats = cron_heartbeat rows with substr(executed_at,1,10) = IST date, "SELECT job_name, status, MAX(executed_at) ... GROUP BY
  job_name"; a job is seen if it has a heartbeat today or data_store/cron_marks/<marker>.done has today's mtime (IST); FAILED heartbeat
  -> HIGH; not seen -> HIGH if critical else MEDIUM (reason names the due time).
- CT-P001 POINT (system rule to cite): the status taken with MAX(executed_at) relies on SQLite's bare-column rule for a query with a
  single max() aggregate (value from the row holding the max). Cite from SQLite's own documentation or source; whether executed_at is
  written in IST or UTC (date boundary) is checked in utils/cron_heartbeat.py (not A15).
- CT-S018 FACT, config adapter: core.config_loader.load_all(config) raising -> CRITICAL "config failed to load (contradiction?): <type>:
  <exc>", status "critical"; strategies loaded through strategies.loader.StrategyLoader (failure -> None, "by-strategy checks simply
  degrade"); core.config_auditor.audit_app_config(...).actionable -> findings (resource group_<g>:<code>, reason = message[:240],
  severity via CONFIG_MAP); status "critical" if blocks, "warn" if warns, else "ok" (not status_for).
- CT-S019 FACT, excursion adapter: latest excursion_reconstruction_runs row by started_at; none -> "not_run", no finding; status
  "FAILED" -> HIGH with the failed count and start time in the reason, status "failed"; any other status -> "ok". model.py's category
  comment does not list "excursion" (FACT; minor).
- CT-S020 FACT, run_aggregation: one connection with attach=True; each check adds its categories to `ran` only on success (security,
  cron, config, excursion, freshness, disk + backup); errors are logged at ERROR and the run continues; detected = all findings;
  counts exclude INFO; checks_run = sources + freshness rows + 1; --no-write returns before any write.
- CT-S021 FACT, write sequence: prior statuses read; every detected finding upserted with scan time; auto_resolve_stale(ran, scan, scan);
  freshness rows replaced; one control_tower_runs row (status OK_WITH_FINDINGS if any non-INFO finding, else OK); health score over
  OPEN findings -> control_tower_trends; status row -> control_tower_status (last_successful_run = scan time); one commit; then
  reporter.select_push(detected, prior) and reporter.maybe_push(notifier, overall, qualifying) after the commit; pull report only when
  report_dir is given (last 7 trend rows; findings OPEN, ACKNOWLEDGED, RESOLVED).
- CT-S022 FACT + INTERPRETATION (confirms CT-S011): findings whose reason carries a live figure (disk %, growth MB, security stale
  minutes, unreadable-file exception text, config exception text, excursion failed count/time) get a new identity whenever the figure
  changes; the previous row is RESOLVED by the same run because its category ran. So "first_seen" and "ACKNOWLEDGED" do not persist for
  those findings, and reporter's new/re-opened classification (to read) may treat them as new each time.
- CT-S023 FACT, main(): flags --db, --root, --config-dir, --report-dir (HTML/CSV pull report), --telegram (TelegramNotifier.from_env;
  failure logged, run continues without push), --no-write; no self_job passed; returns 0 whatever the adapters did (an exception
  outside the guarded blocks would end the program with a traceback).
## freshness.py (119, FULL READ)
- CT-S024 FACT: six stages; deadline stages candles 15:40, reconstruction 15:50, eod 16:00 IST; signals, orders, executions use the window
  close 15:30 as cut-off and have no deadline; present + more than 15 min after the deadline -> OVERDUE (MEDIUM); absent at or after the
  cut-off -> MISSING (HIGH); absent before it -> NA (never a finding); reason "<stage> <status> (expected by HH:MM)" (stable identity).
- CT-S025 FACT, signals per stage: candles present if MAX(date) FROM candles = today (unqualified name; the connection ATTACHes analytics),
  actual_at = mtime of data_store/cron_marks/fetch_daily_candles.done if dated today; signals = signals.received_at today; orders =
  orders.placed_at today; executions = order_execution_log COALESCE(fill_timestamp, created_at) today; reconstruction =
  excursion_reconstruction_runs started today; eod = eod_squareoff_log fired_date = today AND status = 'COMPLETE' (fired_at).
- CT-S026 INTERPRETATION (point for AUDIT; check the cron and holiday handling of the runner): on a trading day with no signals, no orders
  or no fills, and on any day the runner runs without a session, the stages signals / orders / executions become MISSING (HIGH) after
  15:30; candles, reconstruction and eod likewise if their producers did not run.
## reporter.py (165, FULL READ)
- CT-S027 FACT, select_push: a finding whose identity was ACKNOWLEDGED before the run never pushes; CRITICAL pushes on every run; HIGH
  pushes only when its identity is new or was RESOLVED before the run; MEDIUM, LOW, INFO never push; nothing qualifying -> no message
  (docstring: clean days silent; heartbeat and last_successful_run prove the run).
- CT-S028 INTERPRETATION (point for AUDIT, with CT-S022): a HIGH finding whose reason carries a live figure (disk >= 85 % "disk usage
  87.3% ..", excursion FAILED with count/time) has a new identity whenever the figure changes, so it counts as "new" and pushes again,
  also after the operator acknowledged the earlier row.
- CT-S029 FACT, maybe_push: no notifier (no --telegram) or nothing qualifying -> no push; otherwise one notifier.send(severity
  "CRITICAL" if any CRITICAL else "WARNING", title "[<account tag>] Control Tower — N issue(s)" (tag from
  core.account_registry.primary_account_tag), body "OVERALL STATUS: .." + one block per finding, source_module "control_tower");
  _NOTIFY_TIER is defined but not used in the file (FACT, to confirm by search).
- CT-S030 FACT, pull report: report_<date>.html and report_<date>.csv in report_dir (mkdir parents); HTML = overall band + score,
  section statuses, findings by OPEN / ACKNOWLEDGED / RESOLVED (all RESOLVED rows ever, no limit), freshness rows, last 7 trend rows,
  backup growth (needs 7 trend rows, compares newest with the 7th newest, labelled "over N days" where N counts rows, not calendar
  days), largest 20 folders (top level + data_store/*) and largest 20 files under the whole root by absolute path; CSV = findings
  rows. "disk: ..% used" reads the newest trend row's disk_used_pct.
- CT-S031 INTERPRETATION (check against the runner's time and size_logger's 17:05): run_aggregation writes only the health columns of
  today's trend row; if the report is built before the size-logger has run that day, the newest row has no size figures, so the
  disk line is blank and backup growth reads "Trend unavailable".
## runner.py (137, FULL READ)
- CT-S032 FACT: docstring "The ONE entry point the 17:05 Mon-Fri cron invokes"; it "supersedes the standalone Phase-1a size-logger cron";
  order: size_logger.run (today's size columns first) then aggregator.run_aggregation with the same `now`, write=True, report_dir
  (default data_store/control_tower/), self_job "control_tower", Telegram on by default (TelegramNotifier.from_env; failure -> None,
  push skipped; --no-telegram to skip).
- CT-S033 FACT: unless --force, utils.cron_heartbeat.skip_if_non_trading_day("control_tower", config_dir, db_path) true -> log "non-trading
  day -> skipped", exit 0 (comment: weekday NSE holiday would otherwise give false MISSING findings and HIGH pushes); an exception in
  that check -> WARNING "trading-day check failed; running anyway" (fail-open). Heartbeat "control_tower" SUCCESS / FAILED with duration
  unless --no-heartbeat; any exception in run() -> FAILED, exit 1.
- CT-S034 FACT -> corrects CT-S031: in the runner path the sizes are written before the report, so today's row has its size figures;
  CT-S031 applies only to a manual aggregator run with --report-dir (no size step). INTERPRETATION: because size_logger.run is not
  guarded inside run(), a failure there (for example a file vanishing during the walk, CT-S015) stops that day's aggregation, findings
  and report as well (FAILED heartbeat, exit 1).
- CT-S035 HISTORICAL: docstring "PARITY: the runner + Telegram are mode-neutral (no broker session, read-only DB aggregation)"; the
  aggregation in fact writes control_tower_* rows (FACT, CT-S021), so "read-only" refers to trading data only (INTERPRETATION).
## Schedule, schema, retention, readers (cross-checks outside A15; not owned)
- CT-S036 FACT, schedule: deploy/cron/trading-system.cron L93-94 "5 17 * * 1-5" runs ops/control_tower/runner.py with .env loaded,
  output appended to logs/cron-control-tower.log, then writes data_store/cron_marks/control_tower.done with "<rc> <date -Iseconds>"
  whatever the exit code; registry config/cron_registry.yaml L424-438: control_tower critical false, market_day_only true, monitored
  true, marker control_tower. No cron line and no registry entry for size_logger.py or aggregator.py alone (masked grep), so
  size_logger's "Run (cron 17:05 Mon-Fri)" is HISTORICAL (superseded, runner docstring CT-S032); cli.py is manual.
- CT-S037 FACT: check_cron_drift (cron L138-139, 18:00 Mon-Fri), named by the runner as its external monitor, is itself "monitored:
  false", detection_method none ("the cron drift-monitor itself — no self-signal by design", registry L683-698). Its own logic
  (scripts/check_cron_drift.py) is outside A15 and was not read.
- CT-S038 FACT: candles deadline 15:40 = the fetch_daily_candles cron minute (cron L81-82, marker written when the job ends);
  reconstruction deadline 15:50 = the reconstruct_excursions cron minute (L84-85); its run statuses are FAILED / OK_WITH_NOTES / OK
  (SP-S160), and only FAILED raises a finding. The EOD writer literal 'COMPLETE' matches (core/state_store.py L1338, L1397;
  orders/eod_squareoff.py, A11 area). Runtime timing of these producers: UNKNOWN / NOT ESTABLISHED.
- CT-S039 FACT: utils/cron_heartbeat.py record_heartbeat writes executed_at = now_ist().isoformat() (L87; IST, so the adapter's
  date match is on the IST date: CT-P001 date part settled), returns False when the DB file is absent, never raises;
  skip_if_non_trading_day (L176-209) uses utils.holiday_guard.is_trading_day(IST date) with a plain weekday fallback, records a SKIPPED
  heartbeat and returns True on a non-trading day. In the cron adapter SKIPPED and PARTIAL heartbeats count as "seen"; only FAILED
  raises a finding (FACT from aggregator L122-135).
- CT-S040 FACT, schema core/schema.sql L1378-1471 (v40, tables 41-45): unique index idx_ct_findings_dedup on (category, resource_name,
  reason); trends PK date; status PK run_date; runs PK run_id, status default 'RUNNING'. Comment/code differences (FACT):
  (a) runs comment "the 17:00 + Sun-18:00 jobs" vs the single 17:05 Mon-Fri line; (b) runs status RUNNING | OK | OK_WITH_FINDINGS |
  FAILED, but write_run is called once at the end with OK or OK_WITH_FINDINGS only, so RUNNING, FAILED and a NULL completed_at are
  never written by ops/; (c) trends health_score "0-100" vs an unbounded weighted sum (one CRITICAL = 100); (d) status columns
  "OK | WARN | CRITICAL | UNKNOWN" vs lowercase ok | warn | critical | unavailable | not_run | failed written; last_successful_run
  "ISO IST of the last OK run" vs the scan time of every run; (e) freshness status "OK | LATE | MISSING | NA" vs OVERDUE written;
  (f) findings category comment omits "excursion".
- CT-S041 FACT, retention: scripts/output_retention.py lists data_store/control_tower/ (and cron_marks/) as "OUT OF SCOPE ON PURPOSE"
  (L51-67) and never touches logs/cron-*.log (L44-45, "append-mode, undated"); scripts/db_retention.py names neither control_tower
  nor cron_heartbeat (masked grep). INTERPRETATION: report_<date>.html/.csv files and control_tower_* rows (RESOLVED findings
  included, all listed in every pull report) are kept without a deleter in the snapshot; logs/cron-control-tower.log is appended daily
  (the 00:00 "-mtime +30" rule, retention summary, would not remove a file written every trading day).
- CT-S042 FACT, readers: non-test files naming control_tower outside ops/: ops_dashboard/backend/api/system.py,
  readers/db_reader.py, services/audit.py, services/system_health.py (part 5), scripts/security_monitor.py (writer of
  data_store/security/last_run.json, L79; not an A15 path), scripts/output_retention.py, core/schema.sql, core/migrations.py (v40),
  cron and registry. No reader of data_store/control_tower/report_* found in non-test code by name (to recheck in part 5).
- CT-S043 FACT: _NOTIFY_TIER appears only at reporter.py L18 (masked grep of ops/), so it is unused.
- Part 4 complete: 14 of 14 files FULL READ.
