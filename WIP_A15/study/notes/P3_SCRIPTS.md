# Part 3: the 17 scripts (6,388 lines). Prefix SP. Gemini programs: no prompt text, model instructions, payloads or log lines copied;
# location + neutral description only.
## scripts/disk_monitor.py (212, FULL READ)
- SP-S001 FACT: "FIX-140" hourly disk monitor (docstring L1-13); thresholds warning 75 %, critical 86 %, keep 2 days (L32-34), all
  overridable by CLI (--project-dir, --warning-pct, --critical-pct, --dry-run, --keep-days, L37-47). Usage = shutil.disk_usage of the
  project dir, percent truncated to an integer (L63-66).
- SP-S002 FACT, cleanup only at CRITICAL (L77-87, L104-154): candidates = regular files directly inside logs/ and reports/output/ (not
  recursive) whose mtime is older than now_ist() - keep_days, skipping suffixes .db, .db-wal, .db-shm; sorted oldest first; deletes
  max(1, len(candidates) // 10) files per run (about a tenth, at least one); --dry-run only logs. No exclusion by name (the
  reports/output/.gitkeep placeholder is a regular file and can become a candidate - INTERPRETATION). Docstring promise "never DB, never
  last 2 days" (L7) matches the suffix and age checks.
- SP-S003 FACT, alert (L157-181): at WARNING or CRITICAL, best-effort TelegramNotifier.from_env (alerts/, A14) with severity = level,
  title "Disk <level>", body usage/free/total and files cleaned; missing env -> debug log and skip; any exception -> warning log.
- SP-S004 FACT, exits (L184-208): 0 OK or WARNING, 1 check failed, 2 CRITICAL (after cleanup and alert).
- SP-S005 FACT, logging: get_logger("disk_monitor") only; the script never calls setup_logging (CL-S008: get_logger attaches no
  handler). So INFO lines (OK reading, each deleted file, dry-run lines) have no handler; WARNING and above fall to the standard
  library's last-resort stderr handler (stdlib rule to cite, CL-P001), which the cron line appends to logs/cron-disk-monitor.log.
- SP-S006 FACT, schedule (cited): trading-system.cron L48-49 "0 * * * *", .env sourced, output >> logs/cron-disk-monitor.log, then
  writes "<rc> <ISO time>" to data_store/cron_marks/disk_monitor.done; cron_registry L183-197: hourly, critical false, monitored false,
  enabled true, env_wrapper python_nopath, marker_name disk_monitor. Runtime UNKNOWN / NOT ESTABLISHED.
- SP-S007 INTERPRETATION: disk_monitor deletes from logs/ the same files that the 00:00 cron (logs *.log -mtime +30, CL retention note)
  and output_retention.py (02:10) also delete; three deleters on one folder with different rules (detail in the retention summary).
## scripts/gemini_watchman.py (388, FULL READ; Gemini rules: nothing of the model texts reproduced)
- SP-S010 FACT: "FIX-153" live log watchman run by trading-watchman.service (docstring L1-23); loads the .env file at import
  (load_dotenv, L38-39; type and place only); model calls go through scripts.agy_runner.run_watchman (L92, L161-166).
- SP-S011 FACT: two fixed model instruction texts are held in the file (L55-74 per-batch review; L76-90 end-of-day flow summary);
  content not reproduced (security constraint).
- SP-S012 FACT, window: 09:15-16:30 IST via core.market_windows.is_within_market_hours (L45-46, L119-121); started outside it -> logs
  and returns 0 (L273-275); inside the loop, leaving the window ends the loop (L291-294).
- SP-S013 FACT, source: today's log found as system_<date>.log, else trading_<date>.log, else trading-system_<date>.log, else the first
  file in logs/ whose name contains the date (sorted) (L124-134). Starts at the current end of the file (lines written before start are
  not read, L284-286); polls every 10 s (L341); a smaller file resets the position to 0 (L145-146); a file found later is read from 0.
- SP-S014 FACT, selection: a line goes to the batch if it contains the word WARNING, ERROR or CRITICAL anywhere (L48, L151); a line goes
  to the flow trace if it contains one of SIGNAL, SCREEN, ORDER, FILL, PROTECTION, CLOSE, CAPITAL, SL_TRAIL as a whole word (L51-53).
- SP-S015 FACT, flow trace: matching raw log lines are appended to reports/flow_trace/trace_<date>.md with no model call (L186-198,
  L304-305); at the end, the WHOLE trace file is sent to the model in one call and the answer (or a fixed "agy unavailable" text) is
  appended under "EOD Summary" (L201-233, L355). No size cap on the trace sent.
- SP-S016 FACT, batches: sent when 300 s passed with at least one pending line, or when 20 lines are pending (L307-311); only the last
  500 pending lines are sent, the count recorded is all of them (L314-315); the answer is appended to reports/watchman/watchman_<date>.md
  with time and count, file header states "Retention: 30 days. Source: live log tail." (L169-183) - a declaration; which program, if any,
  deletes reports/watchman/ is checked in the retention summary. No answer -> warning log, batch dropped (L335-338). A final batch is
  sent after the loop ends (L343-352).
- SP-S017 FACT, alert: if the answer contains any of CRITICAL, kill switch, HARD_KILL, breach, circuit breaker, data loss, corruption
  (case-insensitive) and does not contain "all clear" anywhere, a Telegram message severity ERROR, title "Watchman Alert <date>", body
  = first 400 characters of the model's answer (L236-259); failure -> debug log only. INTERPRETATION: model text (which can carry
  symbols and log content) is what goes to Telegram; an answer naming an issue and also containing "all clear" sends nothing.
- SP-S018 FACT, stop: SIGTERM/SIGINT set a flag (L94-99, L362-363); after the loop the final batch and the EOD summary model calls still
  run (L343-355). INTERPRETATION: a stop of trading-system.service stops this unit (BindsTo, CL-S0xx) and the two calls then race the
  stop timeout of the unit (unit read in part 1).
- SP-S019 FACT, logging: get_logger("gemini_watchman"), no setup_logging; INFO lines have no handler, WARNING+ go to the stdlib last-
  resort stderr handler (CL-P001) -> service journal (UNKNOWN whether kept). CLI: --date, --log-dir, --output-dir, --flow-trace-dir,
  --interval 300, --threshold 20, --dry-run (L102-116); defaults logs/, reports/watchman/, reports/flow_trace/ (L367-373).
- SP-S020 INTERPRETATION, start: the unit restarts only on failure (Restart=on-failure, part 1); a start before 09:15 returns 0 at once,
  so the watchman runs that day only if the unit is started inside 09:15-16:30; when trading-system.service starts is A01/A04 ground.
  Runtime UNKNOWN / NOT ESTABLISHED.
- SP-S021 FACT (unit re-read, deploy/systemd/trading-watchman.service): no TimeoutStopSec line, so the systemd default stop timeout
  applies (to cite: systemd default, CL-P002); StandardOutput/StandardError = journal, SyslogIdentifier trading-watchman (L24-26);
  Environment PATH puts two user tool folders for the model command-line tools first (L11; absolute paths not reproduced); comment
  L19-20 "Watchman exits cleanly (0) when market closes -- no restart needed."
## scripts/agy_runner.py (245, FULL READ)
- SP-S030 FACT: shared runner for the model command-line tool "agy" (docstring L1-11); loads .env at import (L22-23); stdlib logger
  "scripts.agy_runner" (L25), no handler of its own.
- SP-S031 FACT, model lists (L27-43): tier 1 = three named models (one Claude model, then two Gemini Pro variants); tier 2 = four (three
  Gemini Flash variants, then a Gemini Pro variant); a FORBIDDEN list of two names, none of which is in either cascade, so the skip at
  L161-163 never fires with the lists as committed. run_premarket_brief has its own three-model list and does not use the cascade
  function or the FORBIDDEN check (L225-239).
- SP-S032 FACT, binary (L59-80): GEMINI_BIN from the environment if it is an executable file, else "agy" on PATH, else three fixed
  paths (one under a user home folder, not reproduced), else RuntimeError. get_agy_bin() is called at L98, BEFORE the try block of
  run_agy (L109), so this RuntimeError is not caught by run_agy and nothing up the chain catches it (cascade, run_* wrappers, callers
  seen so far). INTERPRETATION: in the watchman, a missing binary ends the process with an uncaught exception (exit status 1), which
  the unit restarts after 30 s (Restart=on-failure); each restart begins at the end of the log (SP-S013).
- SP-S033 FACT, call (L90-147): command = binary, a flag that skips the tool's permission prompts ("--dangerously-skip-permissions",
  default on, no caller turns it off), --model <name>, --print <instruction text>, optional --add-dir folders; the data go on stdin;
  timeout per call; the child gets the full parent environment (env={**os.environ}, L116), which includes what load_dotenv read.
  Non-zero exit -> warning with the first 200 characters of stderr, None (both branches of L124-126 return None); timeout, missing
  binary at run time, any other exception -> None.
- SP-S034 FACT, quota test (L45-56, L83-87, L128-130): if stdout contains any of ten phrases (among them "429", "rate limit",
  "refreshes in", "usage limit"), case-insensitive, the answer is discarded as a quota error. INTERPRETATION: a real answer that
  quotes a log line or number containing "429" or such a phrase is discarded and the next model tried.
- SP-S035 FACT, wrappers (L183-245): watchman tier 2 60 s; log_review tier 2 120 s; trade_coach tier 1 180 s; ceo_summary tier 1 180
  s; auditor tier 1 240 s; weekly_patterns tier 1 300 s; data_integrity tier 1 240 s; premarket_brief own list 120 s; metrics tier 2
  60 s. Callers in the snapshot (masked grep, *.py): gemini_watchman, gemini_log_review, gemini_trade_coach, gemini_weekly_patterns,
  gemini_data_integrity_check, gemini_premarket_brief, and tests/unit/test_agy_runner.py. run_ceo_summary, run_auditor and run_metrics
  have no caller (FACT for *.py files).
## scripts/gemini_log_review.py (341, FULL READ; nothing of the model text reproduced)
- SP-S040 FACT: "FIX-143" post-EOD review; docstring says "Gemini CLI (Google auth, no API key)" and cron "35 16 * * 1-5" (L1-19), but
  the code calls scripts.agy_runner.run_log_review (tier 2, 120 s, L37, L166-171) and the cron file runs it at 16:20 Mon-Fri
  (trading-system.cron L129-130, >> logs/cron-gemini-review.log; cron_registry L641-654: market_day_only, monitored true, enabled).
  Loads .env at import (L31-32). One fixed model instruction text at L40-70 (not reproduced).
- SP-S041 FACT, restart-aware window (L87-140): finds the LAST line whose msg starts "Trading System v<digits.dots> starting (mode="
  and takes its "ts"; WARNING+ lines with a ts earlier than that are skipped; a line without a ts is kept; no marker -> whole file. The
  comment cites main.py:1388 for the marker (L93); in the snapshot the call is main.py L2180 (right after setup_logging at L2178), a
  stale line reference. The regexes expect compact JSON ("msg":"...", no space), which matches core/logger's separators (CL-S005).
- SP-S042 FACT: the cap of 500 lines keeps the FIRST 500 matching lines after the cut-off (break at L136-137), unlike the watchman,
  which sends the LAST 500 (SP-S016). Log file chosen as in the watchman, else the system_<date>.log path even if missing (L143-153);
  the watchman notes file is read whole (L156-163).
- SP-S043 FACT, outputs (L174-238): reports/log_review/eod_review_<date>.md (overwritten), header "Retention: 90 days" (a declaration);
  no log lines and no watchman notes -> "Clean day" file and exit 2 (L189-199); dry run -> exit 0 without a model call; model answer ->
  file, Telegram INFO "AI EOD Review <date>" with the first 500 characters of the model text (L241-258), then heartbeat
  record_heartbeat("gemini_log_review") inside try/except pass (L231-236), exit 0.
- SP-S044 FACT, failure (L215-217, L261-301): all models failed -> CRITICAL sentinel through alerts.critical.write_critical_sentinel
  into data_store/ whose title starts with the primary account tag (core.account_registry.primary_account_tag; value never
  reproduced) and says no AI EOD review; docstring: the systemd alert-watcher e-mails it; plus Telegram WARN and a "REVIEW FAILED" stub
  file; exit 1; no heartbeat.
- SP-S045 INTERPRETATION: the heartbeat is written only on the model-success path; a clean day (exit 2) or a failure (exit 1) leaves
  none although the registry marks the job monitored (what the Cron Officer does with a missing heartbeat is outside A15).
- SP-S046 FACT, entry (L323-341): _cron_main calls utils.cron_heartbeat.skip_if_non_trading_day("gemini_log_review") first (comment S1
  2026-07-17: the guard "FAILS OPEN"); main() itself has no holiday guard.
- SP-S047 INTERPRETATION, timing: the review runs at 16:20 while the watchman keeps batching until 16:30 and writes its final batch and
  the EOD trace summary after that (SP-S012, SP-S015, SP-S016), so the review never sees the watchman's last 10 minutes.
- SP-S048 FACT, logging: get_logger("gemini_log_review"), no setup_logging (INFO without handler; WARNING+ to stderr -> cron log).
  Data sent to the model: up to 500 raw log lines plus the whole watchman notes file (not reproduced).
- SP-S022 FACT (cited, outside A15): core/market_windows.py L263-266 is_within_market_hours = open <= now <= close (inclusive, no
  tolerance, no holiday check). HISTORICAL (docs outside A15, not verified): docs/audit/telegram_token_shadow_investigation_03jul2026.md
  L18 and audit_05jul2026.md L169/L235 describe an uncommitted VM drop-in trading-system.service.d/watchman.conf holding only
  "[Unit] Wants=trading-watchman.service"; BOOT_PROOF_75e637c_26-Aug-2026.md L363 says it exists and was not read. The registry comment
  for liveness_probe (cron_registry L336-345) puts the trading-system boot at about 08:30 after the 08:15 token job. INTERPRETATION
  (adds to SP-S020): if the watchman is started by that Wants= at about 08:30, it returns 0 before 09:15 and is not restarted; whether it
  ran on any day is UNKNOWN / NOT ESTABLISHED (some audit docs describe watchman alerts on 16-Jun and 21-Jul, HISTORICAL).
- Intent/history pointers for the AUDIT (outside A15, not read in full here): docs/audit/gemini_watchman_alerts_21jul2026.md,
  docs/audit/queue_items_decidable_25jul2026.md (section C1 "The watchman"), docs/audit/backup_retention_and_telegram_delivery_22jul2026.md
  L52-89 (describes most watchman ERROR/CRITICAL traffic of 16-22 Jun as noise), GEMINI.md L63, docs/crash_test_info_04jun2026.md.
## scripts/gemini_premarket_brief.py (309, FULL READ; nothing of the model text reproduced)
- SP-S050 FACT: "FIX-150" 08:55 IST briefing (L1-20); cron 55 8 * * 1-5 (trading-system.cron L69-70 >> logs/cron-premarket-brief.log;
  registry L292-305 market_day_only, monitored true); loads .env (L33-34); fixed model instruction text L45-55 (not reproduced);
  model via agy_runner.run_premarket_brief (own 3-model list, 120 s each).
- SP-S051 FACT: docstring lists exit 2 "no data to brief on" (L19) but no path returns 2; run_briefing always returns 0 (L184-263),
  main returns 1 only on an exception (L286-288).
- SP-S052 FACT, inputs: "yesterday" = previous weekday (weekends skipped, holidays not, L70-76); reports/log_review/eod_review_<yesterday>
  .md cut to 3,000 characters, or a fixed "No EOD review found" line (L79-89); direct sqlite3 connections to data_store/trading_system.db
  (default open mode, SELECT only, L92-158): trades with status OPEN (symbol, direction, qty, entry, SL, TGT, strategy); strategy_metrics
  rows of the latest date (missing table -> none); last kill_switch_state row by rowid ("INACTIVE" when no row, "UNKNOWN" when no table);
  yesterday = trades with status 'CLOSED' (CLOSED_MANUAL not counted) and DATE(created_at) = yesterday, wins net > 0, losses net <= 0
  (breakeven counted as a loss; DTR counts it neither way, RP-S061).
- SP-S053 FACT, outputs (L234-263): model answer, or on failure a fixed "Gemini unavailable. Manual brief" text with counts and kill
  switch state; written to reports/briefing/brief_<date>.md (overwritten); Telegram INFO "Pre-Market Briefing <date>" with the first
  1,000 characters (L168-181, failure -> debug log).
- SP-S054 FACT, heartbeat (L266-288): record_heartbeat("gemini_premarket_brief") after run_briefing returns, also after a dry run or the
  fallback text, inside try/except pass; an exception -> error log, exit 1, no heartbeat. _cron_main holiday skip as in log_review
  (L291-305). get_logger only (no setup_logging).
## scripts/gemini_trade_coach.py (307, FULL READ; nothing of the model text reproduced)
- SP-S060 FACT: "FIX-151" coaching after the EOD review (L1-19); cron 40 16 * * 1-5 (trading-system.cron L132-133 >> logs/cron-trade-coach.log;
  registry L655-668 market_day_only, monitored true); .env loaded (L34-35); connections through core.db_connect ("analytics tables live
  in analytics.db (ATTACHed)", L32); fixed model instruction text L45-57 (not reproduced); model via run_trade_coach (tier 1, 180 s).
- SP-S061 FACT, inputs (L71-175): trades with status 'CLOSED' only and DATE(created_at) = date, LEFT JOIN trade_excursions for MFE/MAE;
  signals with status LIKE 'REJECTED%%' (two wildcards, same match as 'REJECTED%') and DATE(received_at) = date; per traded symbol a
  day summary from candles (min low, max high, first open, last close, count). Any OperationalError -> empty result, no log.
- SP-S062 FACT, flow (L215-261): nothing found -> exit 2; dry run -> 0; model answer or a fixed "Gemini unavailable. Manual review" text
  -> reports/coach/coach_<date>.md (overwritten) with counts and time; Telegram INFO "Trade Coach <date>" with up to 10 lines starting at
  the first line containing "lesson" or "top 3", cut to 400 characters, else the last 400 characters (L185-212).
- SP-S063 FACT: heartbeat record_heartbeat("gemini_trade_coach") whenever run_coaching returns (exit 0 or 2, fallback included), not on
  an exception (L264-286); _cron_main holiday skip (L289-303); get_logger only.
## scripts/gemini_data_integrity_check.py (393, FULL READ; nothing of the model text reproduced)
- SP-S070 FACT: "FIX-150" daily candle check (docstring L1-20, exits 0 CLEAN/dry-run, 1 error, 2 DIVERGENCE_DETECTED, 3 no traded
  symbols); cron 0 17 * * 1-5 (trading-system.cron L135-136 >> logs/cron-data-integrity.log; registry L669-682 monitored true); .env
  loaded (L37-38); API key through core.account_registry.primary_api_key() at import (L42, L49; type and place only); broker session
  token read from data_store/session/zerodha_token.json at run time (L45, L137-138; file not opened in this study, D-07); fixed model
  instruction text L57-68 (not reproduced); model via run_data_integrity (tier 1, 240 s). The program contacts the broker's historical
  data API (kiteconnect historical_data, minute candles 09:15-15:30, L150-177) - studied only, nothing run.
- SP-S071 FACT, sample (L84-111, L266-272): distinct symbols of trades with status CLOSED or OPEN and DATE(created_at) = date; random
  sample of 5 (random.sample, no seed, so a rerun picks other symbols); system candles = candles rows with DATE(ts) = date.
- SP-S072 FACT, instrument token (L114-131): SELECT from a table "instruments"; OperationalError -> warning "instruments table not
  found ... (O8: instruments is CSV-based, not in schema.sql)" and status NO_INSTRUMENT_TOKEN. A case-insensitive search of every
  non-test file in the snapshot finds no CREATE TABLE for instruments (only tests/unit/test_gemini_data_integrity_check.py creates one).
  INTERPRETATION: with the committed schema every sampled symbol ends as NO_INSTRUMENT_TOKEN, no broker candles are fetched, no
  divergence can be found, and the report says CLEAN with exit 0. Whether the VM database had such a table is UNKNOWN / NOT ESTABLISHED.
- SP-S073 FACT, comparison (L180-231): keyed by the exact ts string; broker rows formatted "YYYY-MM-DD HH:MM:SS" with no offset
  (L167); the candles schema comment calls ts "ISO-8601 IST candle close" (core/analytics_schema.sql L28, outside A15) and the live
  writer in main.py L3930-3933 stores candle.ts.isoformat() (that writer is marked a dormant tripwire, L3924-3926). INTERPRETATION: if
  the stored form carries a "T" or an offset, or the close time instead of the broker's start time, no key matches and every minute
  counts as missing on both sides. Not established in A15 (writers outside A15) -> point for AUDIT. Thresholds: OHLC 0.05 %, volume
  5 % relative to the broker value (L53-54); divergence = missing in system or any OHLC/volume mismatch (missing on the broker side alone
  does not count, L221); first 10 mismatches kept.
- SP-S074 FACT, outputs (L311-345): JSON of all comparisons; dry run -> 0; model answer, or "Gemini CLI unavailable. Raw comparison"
  plus the JSON; reports/integrity/integrity_<date>.md (overwritten) with symbols, Status (from the code's own flag, not the model's),
  model text and raw JSON; on divergence Telegram WARNING "Data Integrity: DIVERGENCE_DETECTED" (first 500 characters) and exit 2.
- SP-S075 FACT: heartbeat record_heartbeat("gemini_data_integrity_check") whenever run_check returns (0, 2 or 3), not on exception
  (L348-372); _cron_main holiday skip (L375-389); get_logger only.
## scripts/gemini_weekly_patterns.py (209, FULL READ; nothing of the model text reproduced)
- SP-S080 FACT: "FIX-151" weekly job (L1-19); cron 0 18 * * 0 (trading-system.cron L147-148 >> logs/cron-weekly-patterns.log; registry
  L727-740 weekly, weekday 6, market_day_only false, monitored true); .env loaded; fixed model instruction text L44-57 (not reproduced);
  model via run_weekly_patterns (tier 1, 300 s). No _cron_main holiday guard (main is the entry, L208-209).
- SP-S081 FACT, days (L73-80): the last 5 weekdays up to the end date (default today); holidays are not skipped.
- SP-S082 FACT, data (L83-115): per day, reports/watchman/watchman_<d>.md, reports/log_review/eod_review_<d>.md and
  reports/output/daily_report_<d>.md or .txt, each cut to 2,000 characters. No program in the snapshot writes daily_report_<d>.md/.txt:
  reports/daily_report.py writes daily_report_<d>.xlsx (L1810) and is retired; DTR writes daily_trade_review_report_<d>.xlsx (masked
  grep, *.py). INTERPRETATION: the DAILY REPORT part is never found.
- SP-S083 FACT: a day header of about 140 characters is appended for every day before any file is read (L99), so the "insufficient
  data" test (empty or < 50 characters, L153-155) cannot be true for days >= 1; exit 2 is unreachable with the default 5 days and the
  model is called even when no file exists.
- SP-S084 FACT, outputs (L161-180): model answer or a fixed "Gemini CLI unavailable" sentence -> reports/weekly_patterns/patterns_<end>.md
  (overwritten) with period and time; Telegram INFO "Weekly Patterns Report" with the first 400 characters. Heartbeat
  record_heartbeat("gemini_weekly_patterns") whenever run_analysis returns, not on an exception (L183-205). get_logger only.
- HISTORICAL: reports/weekly_patterns/patterns_2026-06-03.md is committed (part 6); 03-Jun-2026 was a Wednesday, not the Sunday of
  the cron line (date check to repeat with a calendar source before the STUDY states it).
## scripts/healthcheck_server.py (326, FULL READ)
- SP-S090 FACT: "FIX-132 Item 15" HTTP health endpoint in a daemon thread (docstring HC1-HC6, L1-15); started by main.py L4074-4082 with
  port 8080, logger get_logger("healthcheck"), metrics_provider = signal_processor.get_runtime_metrics, tgt_retry_provider =
  tgt_retry_manager.health_snapshot, daemon_liveness_provider = _daemon_liveness (order_monitor, order_reconciler, eod_scheduler alive;
  live_feed connected reported with ok always True, main.py L4066-4071). Served by waitress, 1 thread (L315-323); default host loopback
  (L301, comment C-3: changed from all interfaces because the payload shows P&L, capital and kill-switch posture). The file declares no
  access-protection mechanism; comment L86 calls the payload unauthenticated (no assessment made, per the security constraint).
- SP-S091 FACT, GET /health (L69-130): checks db (COUNT of trades with DATE(created_at) = date.today()), token (scripts.zerodha_login
  load_token/is_token_valid on data_store/session/zerodha_token.json; reports ok, account_present boolean and expires_at, never the
  account id, comment C-3 L33-34), kill_switch (kill_switch_state WHERE id = 1; ok iff INACTIVE; reason text included), optional
  tgt_retry snapshot, optional daemon entries merged; status "healthy" + HTTP 200 only if every check has ok true, else "degraded" + 503
  (L120-130). Raw errors go to the server log, generic error strings to the payload.
- SP-S092 FACT, GET /metrics (L133-261): counts for today (trades by DATE(created_at), signals received, signals with status 'TRADED'),
  open positions (OPEN, PARTIAL), daily_pnl = SUM(net_pnl) of CLOSED trades created today, margin_used = SUM(margin_reserved) of OPEN,
  PARTIAL, EXITING trades, capital_deployed_pct = margin_used / store.get_day_opening_capital(today) (first INIT row) or None with a
  stated reason; comment L192-206 (25-Jul-2026): capital_snapshot "has 0 rows in production" so the old metric never emitted (HISTORICAL);
  kill switch state, last signal time; runtime counters merged from the provider; always HTTP 200. GET /metrics/prometheus (L263-292):
  five plain-text gauges, failures read as 0.
- SP-S093 FACT: "today" is date.today() (host local date, L79, L136, L267), not core.time_authority; the docstring HC4 says "CLOSED+OPEN
  trade count" but the query counts every trade created today whatever its status (L80-83). Kill-switch row: this file reads id = 1,
  gemini_premarket_brief reads the last row by rowid (SP-S052). INTERPRETATION: equal results only if the table holds one row with id 1.
- SP-S094 FACT, readers seen so far: scripts/preflight/checks/signals.py reads /metrics (L8-10, L57, L75; outside A15); further readers
  (liveness_probe, monitoring_canary, dashboard) noted where read.
- SP-S095 FACT (update to SP-S093): liveness_probe.py L138-141 calls kill_switch_state a "single-row table, KS3"; with one row the
  rowid and id = 1 readings give the same row (INTERPRETATION withdrawn to a note).
## scripts/liveness_probe.py (313, FULL READ)
- SP-S100 FACT: created after the 17-Jul-2026 outage (docstring L1-49, HISTORICAL: service stopped 08:16:09 with a clean exit 0 and
  took no trades; cites docs/audit/s4_boot_outage_17jul2026.md); cron */5 9-15 Mon-Fri (registry L335-358: market_day_only, cadence
  intraday, monitored false, comment L336-345); loads .env best-effort (L62-67); does not import main.py by design (L23-30).
- SP-S101 FACT, verdict (L162-190): silent on a non-trading day (utils.holiday_guard.is_trading_day, weekday fallback on any error,
  L117-135), outside [09:00, 16:00) IST (L108-114), when the unit is active, when kill_switch_state (id = 1) is SOFT_KILL or HARD_KILL,
  or when already alarmed for the same incident; otherwise ALARM. UNKNOWN kill state does not silence (L138-157).
- SP-S102 FACT, window comments (L86-109): the service stop time became configurable on 25-Jul-2026 and "is now 17:35"; the probe stays
  at 16:00 because its cron ends 15:55; "The 16:00-17:35 tail is genuinely UNWATCHED" (follow-up docs/audit/service_window_configurable
  _25jul2026.md section 6, HISTORICAL); lower bound 09:00 because the boot chain runs about 08:15 -> 08:30.
- SP-S103 FACT, probe (L195-244): "systemctl show trading-system.service" for ActiveState, SubState, Result, ExecMainStatus,
  InactiveEnterTimestamp (timeout 10 s), parsed with monitoring_canary._parse_systemctl_show; unreadable -> empty properties -> treated
  as not active (alarm path); incident id = InactiveEnterTimestamp or "date:<today>"; state file liveness_alarm_state.json in
  config system.alerts.sentinel_dir, else data_store/ (L291-300); the incident is saved as alarmed BEFORE delivery (L242-243).
  INTERPRETATION: if both Telegram and the sentinel fail, the incident is not alarmed again.
- SP-S104 FACT, delivery (L247-309): message starts with the primary account tag (value not reproduced) and lists the unit properties
  and a journalctl hint; printed to stdout (cron log), log.critical, Telegram CRITICAL "LIVENESS: trading-system.service is DOWN"; if
  the send result is not success or raises, alerts.critical.write_critical_sentinel (default folder of that function, A14). Always
  exit 0; the docstring's exit 1 has no explicit path (only an uncaught exception would give it). get_logger only: the INFO result line
  has no handler.
## scripts/monitoring_canary.py (354, FULL READ)
- SP-S110 FACT: daily self-test of the alert plumbing created 15-Jul-2026 (docstring L1-38, HISTORICAL: the 15-Jul audit found e-mail
  and sentinel alerts undelivered because of a dead SMTP credential); cron 20 8 * * * daily (trading-system.cron L54-55 >>
  logs/cron-monitoring-canary.log; registry L212-229: market_day_only false, monitored true, comment: the e-mail check "FAILS until
  ALERT_SMTP_PASSWORD is restored"); .env loaded best-effort (L54-60). The docstring names an owner (a person; not reproduced) and says
  "all four paths probed" in checklist item 1 while the text lists five.
- SP-S111 FACT, five probes (L75-254, L259-276): EMAIL = SMTP connection and login with the alert_watcher SMTP settings from config
  (system.alerts.smtp, password resolved by the config object; type and place only), never sends; TELEGRAM = HTTPS getMe call with the
  bot token from the environment variable TELEGRAM_BOT_TOKEN (variable named, value never read here), timeout 5 s; SENTINEL = no
  alert_watcher_degraded.json marker and at most 20 pending .flag sentinels (alerts.critical.list_pending_sentinels); DASHBOARD =
  "systemctl is-active gui-dashboard" is active; RESPAWN = alert-watcher.service SubState not auto-restart and NRestarts growth below
  6 per hour or fewer than 3 since the previous sample (config overrides alerts.respawn_rate_per_hour_threshold /
  respawn_restart_delta_threshold), previous sample kept in canary_service_state.json in the sentinel folder (atomic replace).
  A respawn-check failure counts as healthy with a note (L241-242). The probes contact SMTP and Telegram (studied, not run).
- SP-S112 FACT, report (L279-308): text with the primary account tag (not reproduced) and one line per path; printed to stdout always;
  delivered only when a path is down: Telegram WARNING "Monitoring canary: path(s) DOWN", else (no notifier, unsuccessful result or
  exception) a CRITICAL sentinel "Monitoring canary: alert channels DOWN".
- SP-S113 FACT, entry (L311-350): main loads config (failure -> exit 1), runs the probes, reports, returns 0; _cron_main wraps main in
  utils.cron_heartbeat.HeartbeatTimer("monitoring_canary", alert=True) and then runs ALL five probes a SECOND time to set
  functional_status OK/DEGRADED and a "paths down" message (L338-345); status FAILED only when main returned non-zero.
  INTERPRETATION: every run logs in to SMTP twice, calls getMe twice and takes two respawn samples seconds apart; the second sample
  becomes the stored baseline, so the next day's rate is measured from it, and the recorded functional status comes from the second
  run, which can differ from the report that was delivered.
- SP-S114 FACT: helper functions _parse_systemctl_show, _load_service_state, _save_service_state are reused by liveness_probe.py
  (L73-77 there). get_logger only: the INFO result line has no handler; the report reaches the cron log through print().
## scripts/check_vm_state.py (202, FULL READ; manual tool, no cron line found)
- SP-S120 FACT: docstring "Quick VM state CHECK script — read-only diagnostics only" (L2); the --reset flag was removed (ledger #8b,
  ruling R5(a), 03-Aug-2026, HISTORICAL) and is now refused in any position with exit 2 before the DB is opened (L27-41); DB =
  DB_PATH env or data_store/trading_system.db, opened with sqlite3 default mode (L47-56); missing DB -> exit 1.
- SP-S121 FACT: two flags WRITE to the live DB despite the docstring: --cleanup-pending sets every PENDING_FILL trade to CANCELLED with
  exit_reason 'cleanup_stale_pending' (L127-144); --cleanup-orders lists PENDING orders whose trade is CANCELLED/CLOSED/CLOSED_MANUAL or
  missing, but the UPDATE cancels only those whose trade exists with those statuses, while the printed count is the listed rows,
  orphans without a trade included (L147-173). No audit/event row is written by either.
- SP-S122 FACT: flags other than --symbol= and --reset are matched only as the first argument (sys.argv[1] == ..., L73-192); outputs
  go to stdout only (tables list, kill switch id = 1, recent signals/trades, open positions, health counts, order breakdown).
- SP-S123 FACT: --health counts "Signals (last 10 min)" with received_at > datetime('now', '-10 minutes') (L185): SQLite 'now' is UTC
  text "YYYY-MM-DD HH:MM:SS". INTERPRETATION: if received_at is stored as IST ISO text with a "T" (healthcheck_server L242 splits it on
  "T"), the string comparison counts every signal of the current date, not the last 10 minutes. Format of received_at not established
  in A15 -> point for AUDIT.
## scripts/capture_metrics_baseline.py (359, FULL READ)
- SP-S130 FACT: "FIX-150" metrics capture (docstring L1-30, says summary cron "0 16 * * 1-5"); actual schedule: capture */5 9-15 Mon-Fri
  (trading-system.cron L75-76, registry capture_metrics L320-334, monitored false, marker capture_metrics) and --summarize 16:16
  Mon-Fri (cron L124, registry metrics_summary L603-617, monitored false); no .env load; connections via core.db_connect (analytics
  ATTACH, L44).
- SP-S131 FACT, snapshot (L67-170): cpu_pct = psutil.cpu_percent(interval=1) (system-wide), memory_mb, thread_count and open_fds of the
  capture script's OWN process (os.getpid(), L78, L105, L114), db_size_mb = trading_system.db + its -wal file, log_size_mb = sum of
  logs/*.log, disk_used_pct via shutil (comment T1 29-Jun: "psutil is absent from the VM venv", so cpu/mem/fds stay -1.0, HISTORICAL);
  without psutil, thread_count = threading.active_count() of the script. INSERT into system_metrics (L153-168). INTERPRETATION: none
  of the process figures describe the trading-system process.
- SP-S132 FACT, summary (L173-254): today's rows by DATE(timestamp); avg/min/max/p95 per column over values >= 0 (all negative ->
  zeros); INSERT OR REPLACE into system_metrics_daily; then drift check.
- SP-S133 FACT, drift (L257-295): compares today's max with 80 % of the maximum of earlier days for CPU, memory and DB size; the disk
  branch is switched off with "if False and ..." (L281-288, comment: disk alerting belongs to disk_monitor.py); CPU and memory stay at 0
  (comment L286). Any alert -> warning log and Telegram WARNING "System Metrics Drift" (L292-311). INTERPRETATION: the DB-size test
  fires whenever today's DB is larger than 80 % of its largest earlier size, which is the normal state of a growing database, so this
  WARNING would be sent on most summary days (runtime UNKNOWN) -> point for AUDIT.
- SP-S134 FACT, heartbeat names (L314-355): main records record_heartbeat("capture_metrics_baseline") in both modes; _cron_main uses
  the job names "capture_metrics" / "metrics_summary" for the holiday skip, and its comment warns that a heartbeat under the wrong name
  makes the Cron Officer report a phantom miss; no registry job is named capture_metrics_baseline (both jobs monitored false).
## scripts/generate_screened_stocks_csv.py (357, FULL READ)
- SP-S140 FACT: "FIX-039" rewrite to DB queries (docstring L1-27, HISTORICAL text: candle_fetcher workflow, "Paper/Live parity:
  UNIFIED", a crontab line logging to logs/cron.log); actual cron 1 16 * * 1-5 >> logs/cron-screened-stocks.log (trading-system.cron
  L111-112; registry L516-529 market_day_only, monitored true, env_wrapper python_nopath).
- SP-S141 FACT, data (L112-165, L264-275): read-only connection (db_connect.connect_readonly: mode=ro + query_only, comment L264-268);
  TRADED = distinct symbols of trades created that date (substr of created_at) whose status is not CANCELLED or FAILED; NON_TRADED =
  signals of that date with status LIKE 'REJECTED_%', 'DROPPED_%' or 'SKIPPED_%', first occurrence per symbol, reason = stored
  rejection_reason or a text from a fixed map of 16 status codes and prefix rules (L47-105). INTERPRETATION: a symbol can appear in both
  columns.
- SP-S142 FACT, output (L172-215, L286-309): reports/daily_review/screened_stocks_<date>.csv (overwritten), three columns, padded
  vertical layout; re-read check of the header; date = argument or datetime.now() (host local date, not core.time_authority).
- SP-S143 FACT, failures (L252-284): DB missing or query error -> headers-only CSV and exit 1; comment M-SC2 (audit 04-Jul): the old
  path data/state.db never existed, so the job wrote empty CSVs and returned 0 every trading day (HISTORICAL).
- SP-S144 FACT, entry (L312-353): holiday skip "generate_screened_csv"; HeartbeatTimer("generate_screened_csv", alert=True); exit != 0
  -> status FAILED, functional FAILED; else functional OK (at least one non-empty data row), EMPTY_NO_DATA, MISSING or UNKNOWN, checked
  on today's file by datetime.now() even if another date was passed (main reads sys.argv; _cron_main passes none).
- SP-S145 FACT: no program in the snapshot reads reports/daily_review/screened_stocks_*.csv (masked grep, *.py; forward_shadow_record.py
  L180 only mentions the header-only convention).
## scripts/trade_journal.py (180, FULL READ)
- SP-S150 FACT: "FIX-133 Item 30" journal (docstring TJ1-TJ8, L1-21; TJ8 "PARITY: paper and live", HISTORICAL); cron 10 16 * * 1-5 >>
  logs/trade_journal.log (trading-system.cron L117-118; registry L575-589 market_day_only, monitored true); opens core.state_store.
  StateStore on data_store/trading_system.db (L157); stdlib logging.basicConfig INFO (so INFO lines reach the cron log, L153).
- SP-S151 FACT, rows (L41-144): CLOSED trades only (CLOSED_MANUAL not counted) with DATE(created_at) = date, LEFT JOIN signals for
  scanner and trigger price; when at least one trade exists, DELETE all trade_journal rows of the date, then INSERT one row per trade
  (TJ7). INTERPRETATION: a rerun that finds no CLOSED trade leaves the earlier rows in place.
- SP-S152 FACT, fields: entry_reason = "<scanner> (score=<n>)" with the screener_results score of the signal (several screener rows per
  signal: the last row returned wins, no ORDER BY, L67-76; DTR chooses PASSED else highest, RP-S057); a second query per trade fetches
  the same signal_id again (L103-106); slippage "HIGH" if |entry - trigger| / trigger > 0.5 % else "LOW" (direction ignored, L110-116);
  mfe_captured_pct from trade_excursions rows whose DATE(created_at) = date (L79-89, L118-126; INTERPRETATION: an excursion row created on
  a later day is not used); notes always ""; date default date.today() (host local, L156).
- SP-S153 FACT: entry _cron_main = holiday skip + HeartbeatTimer("trade_journal", alert=True) (L163-176); main returns None -> rc 0.
  Readers of trade_journal in the snapshot: none in production code; scripts/backup_restore_drill.py L63 lists the table name; the
  schema is core/schema.sql L880-903 (v19) (masked grep, *.py/*.sql/*.html/*.js).
## scripts/reconstruct_excursions.py (538, FULL READ)
- SP-S160 FACT: post-EOD MFE/MAE reconstruction into trade_excursions (docstring L1-41: outcome taxonomy WRITTEN / WOULD_FETCH (dry run
  only) / SKIPPED_UNRECONSTRUCTABLE / FAILED; hard guard written + would_fetch + skipped + failed == examined; status FAILED / OK_WITH_NOTES
  / OK; exit 0 or 1; one audit row per real run); cron 50 15 * * 1-5 --daily >> logs/cron-excursions.log (trading-system.cron L84-85;
  registry L374-388 market_day_only, monitored true, marker reconstruct_excursions); .env and API key loaded at import (C-1, L56-69).
- SP-S161 FACT, scope (L240-254): CLOSED and CLOSED_MANUAL trades; daily/--date mode keys on the EXIT date (first 10 characters of
  exit_time), --all-closed takes every closed trade.
- SP-S162 FACT, per trade (L94-205): missing entry/exit time or entry price <= 0 -> SKIPPED; for each date of the window, if the candles
  table has no row for the symbol and date and a fetcher exists, broker minute candles 09:00-15:31 are fetched and written with
  store.insert_candle using "space-format" ts "YYYY-MM-DD HH:MM:SS" (docstring L97-99: storage format intentionally unchanged);
  MFE/MAE from store.compute_trade_excursions; written with store.insert_trade_excursion (INSERT OR REPLACE); no excursion with candles
  present -> SKIPPED (sub-minute window); no candles in a dry run -> WOULD_FETCH; else FAILED.
- SP-S163 FACT, broker (L276-327): the fetcher is built only for a real run when some trade date has zero candles; needs the session
  token file data_store/session/zerodha_token.json (not opened in this study) and the API key; calls profile, instruments("NSE") and
  historical_data (studied, not run); any failure -> fetch disabled with a warning.
- SP-S164 FACT, guards (L330-419): log-only check of data_store/cron_marks/fetch_daily_candles.done ("rc date"); PID lock
  data_store/locks/reconstruct_excursions.lock with stale reclaim (utils.instance_lock._pid_is_alive); a live holder -> main returns 0
  before any heartbeat (L448-449); CRITICAL sentinel (alerts.critical) when status FAILED, guard broken, or more than 5 sub-minute skips
  (L386-409); a crash -> sentinel "MFE/MAE reconstruction CRASHED"; audit row store.insert_excursion_reconstruction_run (real runs);
  heartbeat record_heartbeat("reconstruct_excursions", SUCCESS/FAILED, message = summary incl. up to 5 failing trade ids and symbols,
  db_path) (L412-418, L515); summary printed. get_logger only (INFO lines without handler).
- SP-S165 CORRECTION to SP-S073: this writer stores broker candles in "YYYY-MM-DD HH:MM:SS" form from the same broker field the
  integrity check formats the same way, so keys CAN match for candles written by this program; the main.py live writer (isoformat) is
  marked dormant. The format written by scripts/fetch_daily_candles.py (row["datetime"], outside A15) is not established. SP-S073's
  "no key matches" stays only a conditional INTERPRETATION; SP-S072 (no instruments table) is unaffected.
- SP-S055 FACT (adds to premarket brief): core/schema.sql L933-943 defines strategy_metrics with columns id, strategy, date, sharpe,
  win_rate, avg_pnl, total_trades, computed_at; no sharpe_ratio, trade_count or status column exists in any non-test .py/.sql file
  (masked grep). gemini_premarket_brief L111-112 selects sharpe_ratio, trade_count and status; the OperationalError is caught and the
  list returned empty (L118-119). INTERPRETATION: the briefing never receives strategy state with the committed schema -> AUDIT point.
## scripts/system_manager.py (1,355; reading in parts)
- SP-S170 FACT: "TASK #5 / System Manager EOD" (docstring L1-32): nine checks (config_vs_actual, order_quality, report_integrity,
  system_health, strategy_health, risk_events, vs_yesterday, tomorrow_ready, security); SOFT_KILL for tomorrow only on a config violation,
  DB integrity failure or a HARD_KILL today; security violation escalates to CRITICAL without SOFT_KILL; exits 0 clean, 2 warnings, 3
  violations/soft-kill, 1 error. Docstring says it runs 18:45 "after the Cron Officer EOD at 18:30"; the registry has system_manager_eod
  at 18:45 (critical TRUE, monitored true, L713-726) and cron_officer_eod at 18:50 (L699-712), so it runs BEFORE the officer's EOD.
  Cron line trading-system.cron L144-145 >> logs/system-manager.log. Loads .env at import; primary account tag held in _ACCOUNT (L61).
- SP-S171 FACT, helpers (L101-211): executed statuses OPEN, PARTIAL, EXITING, CLOSED, CLOSED_MANUAL; previous trading day via
  utils.holiday_guard (weekday fallback, 15-day limit); caps from config system.risk max_open_positions / max_daily_trades (comment: the
  live_test_mode override deleted 24-Jun); day capital = store.get_day_opening_capital(day) else the first enabled account's
  paper_capital from config/accounts.csv via AccountRegistry (file not opened in this study) else 0.0 (L149-168); peak concurrency sweep
  with OPENS before closes at equal times (L187) - the opposite tie rule to DTR's _max_concurrent (RP-S066); kill activations counted
  from lines of logs/system_<day>.log containing "HARD_KILL ACTIVATED" / "SOFT_KILL ACTIVATED" (comment: not written to any queryable
  table, L195-211).
- SP-S172 FACT, check 1 (L218-297): violations with SOFT_KILL reason when peak concurrency > cap, executed trades created today > cap,
  realized loss (SUM net_pnl of CLOSED/CLOSED_MANUAL trades by created_at date) < -(daily_loss_limit_pct x day capital), max
  qty_filled x entry price > max_position_value_pct x capital (+0.01); max risk_amount informational.
- SP-S173 FACT, check 2 (L304-378): per closed trade a line (strategy, symbol, direction, exit reason, planned/actual entry, exit, net);
  entry slip vs entry_target_price; exit slip only for exit_reason exactly SL_HIT or TGT_HIT (DTR also accepts SL/TGT, RP-S074); gross,
  charges, net line (comment 03-Jul: broker page shows GROSS); partial fills (orders placed today with 0 < filled < requested) warn;
  orphan SL/TGT legs on closed trades not in CANCELLED/FAILED/EXPIRED/COMPLETE warn.
- SP-S174 FACT, check 3 (L385-414): expected files with minimum sizes and today's mtime (host-local date): reports/output/daily_report_
  <day>.xlsx (2,000 B) although daily_report is retired since 29-Aug-2026 (comment L405-407 says the check is removed "when daily_report
  is retired"), daily_trade_review_report_<day>.xlsx, reports/watchman/watchman_<day>.md (200 B), reports/flow_trace/trace_<day>.md
  (100 B), logs/system_<day>.log (500 B), data_store/backups/trading_system-<day>.db (10,000 B). Missing = warning. INTERPRETATION: from
  29-Aug-2026 the daily_report line is a warning on every run, so the exit code is at least 2. Not checked: eod_review, briefing, coach,
  integrity, screened CSV, weekly patterns.
- SP-S175 FACT, check 4 (L421-495): cron_heartbeat rows of today (any FAILED -> warn); PRAGMA integrity_check (not "ok" -> violation
  with SOFT_KILL reason); disk free < 20 % -> warn; token validity via scripts.zerodha_login.is_token_valid(primary account tag, token
  file) with the account tag printed in the line (value not reproduced); system_events STARTUP > 2 -> warn, CRASH_DETECTED counted;
  data_store/critical_alert_*.flag pending -> warn (fixed folder, not the configured sentinel_dir); kill switch id = 1 not INACTIVE -> warn.
- SP-S176 FACT, check 5 (L502-573): enabled strategy names from config/strategies/*.yaml (enabled defaults to true); per strategy
  closed trades by created_at date, warn at >= 2 trades and 0 % win; LONG/SHORT split; strategy_metrics rows of the day with
  total_trades >= 3 and win_rate < 0.35 -> warn (columns match the schema, unlike the premarket brief, SP-S055).
- SP-S177 FACT, check 6 (L580-620): HARD_KILL from the log count or kill_switch_state = HARD_KILL now -> violation with SOFT_KILL reason;
  reconciliation_log rows of the day with check_name CAPITAL_DRIFT and MANUAL_CLOSE, and orphan rows (description or check_name) -> warn;
  SOFT_KILL activations from the log, informational.
- SP-S178 FACT, check 7 (L627-655): today vs previous trading day: closed trades, P&L, signals received, signals rejected; a value more
  than twice the previous one adds a warning (no check line, only the counter).
- SP-S179 FACT, check 8 (L662-749): next trading day (utils.holiday_guard); "DB clean" = PROCESSING signals older than 15 min, trades in
  PENDING/PENDING_FILL/EXITING, orphan SL/TGT legs on closed trades (any date); kill switch row id = 1: a kill dated before the next
  trading day is reported as auto-cleared at the next boot ("HEADLESS GUARANTEE ... do NOT run deploy/resume.sh", ledger #8c
  03-Aug-2026, comment cites main.py:1902; in the snapshot the call is main.py L2260); caps line.
- SP-S180 FACT, check 9 security (L756-876, neutral description only, no assessment): reads config/security.yaml through
  scripts.security_monitor.SecConfig (copy_audit_log_path, copy_protection_enabled), tallies today's copy-audit events by name, marks
  two event names as violations (no SOFT_KILL), runs "sudo -n auditctl -l" and counts rules containing copy_attempt (expects >= 3), checks
  the audit-log folder is writable and the age of data_store/security_state.json (<= 300 s).
- SP-S181 FACT, checks 10-12 (L967-1253): 10 slippage tolerance overrides, visibility only (config system.entry_gate.slippage_control,
  trades.tolerance_source by status); 11 stray .pyc outside __pycache__ under the project root (venv and sats excluded): without a
  sibling .py -> violation, beside it -> warning (L1041-1110); 12 deployed tree vs HEAD: git --git-dir (~/trading-system.git, else
  root/.git) --work-tree=root with a COPY of the index, "diff --stat HEAD" and untracked *.py; drift or untracked .py -> violation, never
  SOFT_KILL (L1114-1253). Checks 10-12 never set a SOFT_KILL reason.
- SP-S182 FACT: the docstring names 9 checks (L13-16); run() executes 12, each isolated (an exception -> a warning entry, L1259-1292).
- SP-S183 FACT, output (L883-947, L1295-1351): report text with the primary account tag (not reproduced), per-check lines, SUMMARY; if
  any SOFT_KILL reason: "SOFT_KILL triggered for tomorrow — manual deploy/resume.sh required" (L901); printed and saved to
  reports/system_manager/<day>.txt (overwritten); unless --no-soft-kill/--dry-run, KillSwitch(store, EventBus(), ...).soft_kill(reason
  cut to 240, triggered_by "system_manager_eod") (L950-964; already active -> skipped, counted as set). Severity CRITICAL when any
  violation or reason, else INFO with title "System Manager EOD — clean" (also on warning-only days, L1337-1339); _send always tries
  Telegram with write_sentinel=False AND always writes a critical sentinel (so every EOD report is also e-mailed through the
  alert-watcher, docstring L912-916) into config system.alerts.sentinel_dir. Heartbeat "system_manager_eod" SUCCESS (0 violations) or
  PARTIAL; exit 3 / 2 / 0; DB missing or config failure -> exit 1 without heartbeat. No holiday guard in this program.
- SP-S184 FACT (cited, outside A15): capital/kill_switch.py L315-328 clear_stale_state clears EVERY kill triggered on an earlier
  calendar day "regardless of type (... System Manager EOD)", called at boot (main.py L2260); docstring calls it Rama's 2026-06-20
  decision (HISTORICAL claim, not verified). INTERPRETATION: the SOFT_KILL "for tomorrow" set at 18:45 is cleared at the next boot,
  so it does not stop the next day's trading, and the report's "manual deploy/resume.sh required" line contradicts check 8's own
  guidance in the same report -> AUDIT point.
- SP-S185 INTERPRETATION: because check 3 still expects daily_report_<day>.xlsx (SP-S174), every run from 29-Aug-2026 has at least one
  warning; combined with SP-S183 the e-mailed title says "clean" while the exit code is 2.
- PART 3 COMPLETE: 17 of 17 scripts read in full.
## Corrections and additions from the text-only name check (tools/sqlnames.py), 27-Dec-2026 IST
- Method: my own checker reads the .py files with ast and the two schema files as text and compares names; no legacy program or SQL was run by it. 26 A15 programs outside the
  dashboard and ops: 107 SQL texts, 10 with a name to look at; after reading each: 3 real mismatches (premarket brief SP-S055 note, integrity check SP-S072, trade journal below), 6 are
  short column aliases without AS (daily_trade_review L810, L1045, L2172, L2175, L2179; system_manager L525) and one is SQLite's own sqlite_master (check_vm_state L59).
- SP-S154 FACT (CORRECTS the mfe part of SP-S152): scripts/trade_journal.py L81-83 filters trade_excursions by DATE(created_at), but that table has no created_at column (core/schema.sql
  L824-836: ... updated_at; no migration adds one, core/migrations.py L15 "through schema.sql alone"). The error is swallowed by "except Exception: pass" (L88-89, comment "may not
  exist or be empty"), so mfe_map stays empty and trade_journal.mfe_captured_pct is NULL for every row at the snapshot. Nothing is logged. Point for AUDIT (lost evidence, silent).
- SP-S155 FACT: tests/unit/test_fix133_trade_journal.py (A19) covers this program; no test there names trade_excursions (masked search), so the loss is not caught by a test.
