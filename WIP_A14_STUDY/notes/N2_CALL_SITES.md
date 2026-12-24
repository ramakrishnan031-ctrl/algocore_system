# N2: alert call sites in the other topics (read in full at 970aabf; 24-Dec-2026)

Row format: file | line | owner topic | entry point | severity | cause | data passed | on failure | repeat limit

## main.py (A01; callbacks also A13)
main.py|264-285|A01|own urllib POST (no alerts/ code)|none|holiday or weekend start|fixed text with reason, date, next day|silent (every exception passed)|marker file logs/.holiday_notified_<date>, written also when the send failed or was skipped (L2133-2149); ignores telegram.enabled and paper setting; reads TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_PRIMARY
main.py|331-357|A01 (startup check of A02/A07)|TelegramNotifier.from_env + send(write_sentinel=False) + write_critical_sentinel|CRITICAL|boot abort: invalid strategy YAML|names of files and reasons|each wrapped, ERROR log|once per start; sentinel_dir is the literal data_store
main.py|674|A13/A01|notifier.send|CRITICAL|critical-failure callback (after soft_kill)|source, reason|ERROR log|none here; soft_kill itself sends too (second alert for one cause)
main.py|704|A12/A13|notifier.send|WARNING|15:15 circuit breaker|fixed text|ERROR log|once a day by its caller
main.py|744|A13|notifier.send|CRITICAL|3 API failures, HARD_KILL|reason|ERROR log|none here
main.py|782|A09/A13|notifier.send|CRITICAL|daily loss limit; sent BEFORE fire_now and soft_kill|fixed text (says ALL positions)|ERROR log; the close goes on after send returns (up to the 8 s deadline + sentinel fsync + e-mail fallback)|none here
main.py|832|A12/A13|notifier.send|CRITICAL|orphan order (after soft_kill)|order id, reason|ERROR log|none here
main.py|920|A12|notifier.send|WARNING|14:45 pre-alert of open positions|symbol, direction, qty, price per position|ERROR log|once a day (thread ends); literal 14:45 in the code; skipped with INFO log when no open trade
main.py|1024|A09|notifier.send|INFO|09:15 margin re-sync differs by > 1 rupee|old, new, delta|WARNING log|once a day
main.py|1434,1459|A12|send_alert_recorded|CRITICAL|EOD identity conflict / unprotected delivery keeps the service up|symbol, trade id, status, strategy, product|recorded in alert_delivery log line|once per (trade, pipeline) and process
main.py|1513|A01|notifier.send|INFO|clean end-of-day shutdown|time|passed silently|once
main.py|1545|A12|send_alert_recorded|WARNING|EOD shutdown deferred|count|recorded|once per process
main.py|1797|A01|notifier.send|INFO|System Stopping|version, time|ERROR log|once
main.py|2668|A02|notifier.send|WARN|config hash changed since last session|file names|ERROR log|once per start
main.py|3270|A15|notifier.send|CRITICAL|evidence recorder not built|error|passed silently|once per start
main.py|3343-3380|A12/A14|MisSquareoffNotifier + two lambdas + critical_sink|INFO if SELF_TEST in the subject else CRITICAL|self-test, pre-pass, MIS CRITICALs|state, detail|see N1 (MSN)|see N1
main.py|4039|A06/A01|write_critical_sentinel (default folder)|(CRITICAL e-mail)|webhook not reachable at boot, degraded|url, detail|ERROR log|once per start; no Telegram
main.py|4191|A01|notifier.send|INFO|System Active|account id, capital, market state, time|ERROR log|once per start
main.py|1586|A13|none (log only)|-|KillSwitchActivated event|-|-|no alert is attached to the event; BK-07 of A13
## capital/
capital/kill_switch.py|637|A13|notifier.send|WARNING if the reason is one of 2 scheduled literals else CRITICAL|SOFT_KILL activated|reason, text|ERROR log|only on a state change (idempotent)
capital/kill_switch.py|917|A04/A13|notifier.send|CRITICAL|broker refuses the VM address (IP allow-list)|public IP (HTTP probe to 2 services, 5 s each), raw broker error 160 chars|ERROR log|1 per hour (monotonic), stamped BEFORE the send; with no notifier: stamp + CRITICAL log
capital/kill_switch.py|1412|A13|notifier.send|CRITICAL|unknown product in the flatten|product, symbol, qty, trade, site|ERROR log|none (each flatten attempt)
capital/kill_switch.py|1460|A13|notifier.send|CRITICAL|cover order not closed by HARD_KILL|sentinel word, detail|ERROR log|none
capital/kill_switch.py|1508|A13|send_alert_recorded|CRITICAL|exit still failed after the retry limit|symbol, side, qty, trade|recorded|1 per trade per _EXIT_ALERT_DEDUP_SEC, stamped before the send ("Phase 5's")
capital/kill_switch.py|690-754|A13|none|-|HARD_KILL activated|-|-|no alert of its own (A13 KW-S034, BK-07)
capital/strategy_governor.py|175|A09|notifier.send|WARNING|strategy paused after a daily loss|loss, multiple, average, cutoff text|ERROR log|once per pause; HISTORICAL comment: a missing severity lost this alert until 24-Jun
capital/drift_handler.py|195-260|A09|none (via kill switch)|-|capital drift tiers|-|-|SOFT_KILL sends, HARD_KILL does not
## broker/, data/, core/
broker/token_monitor.py|203|A04|notifier.send|CRITICAL|token expired or invalid|raw error text|ERROR log|once per episode (latch); then on_expiry -> soft_kill sends a second CRITICAL
data/live_feed.py|398|A05|notifier.send|WARNING|each websocket reconnect attempt|attempt, total, gap|passed silently|none: one message per attempt
data/live_feed.py|458|A05|notifier.send|WARNING|max reconnects outside market hours|fixed text|passed silently|per event
data/live_feed.py|494|A05|send_alert_recorded|ERROR (comment and docstring say CRITICAL)|max reconnects in market hours|counts|recorded|per event; before it _on_critical_failure (CRITICAL + soft_kill) and soft_kill again
core/effect_telemetry.py|212|A15|notifier.send_critical|CRITICAL (title "CRITICAL Alert")|composition check failed in live|one line|ERROR log|once per start
core/evidence_contract.py|354|A15|notifier.send via critical_sink|CRITICAL|first evidence failure of the day|state, detail|swallowed by the recorder|first of the day, rest counted (_FailureLedger)
core/state_store.py|345|A03|write_critical_sentinel(sentinel_dir = DB folder)|(CRITICAL e-mail)|schema migration refused|versions, flags|ERROR log, raise stands|per refusal
## orders/ and signals/
orders/breakeven_manager.py|365|A11|notifier.send|WARNING|breakeven modify failed after retries|symbol, trade, milestone, SL, error|ERROR log|per milestone failure; no [mode] tag in the title
orders/cnc_gtt_monitor.py|747 (_alert; 13 places: 310, 332, 353, 428, 443, 536, 610, 618, 641, 647, 662, 727)|A11|notifier.send|WARNING or CRITICAL|GTT ladder outcomes|symbol, trade, gtt id, qty|ERROR log|310 once per gtt_id and process; 428 once a day; 332, 443, 536 each cycle
orders/eod_squareoff.py|682,703|A12/A15|notifier.send|INFO|daily summary|trades, P&L, symbols|not caught here (caller?)|once a day
orders/eod_squareoff.py|1802,1866|A12|notifier.send|CRITICAL|EOD recovery failed / EOD missed with open positions|date, error / symbols|ERROR log|once per start
orders/mis_autosquareoff.py|1309-1324|A12|critical_sink (MSN) + notifier.send(message=...)|CRITICAL|critical MIS states|state, detail|ERROR log each|second call always raises TypeError (message=, no body, no source_module): A12 AM-02
orders/order_placer.py|750|A10|notifier.send|WARNING|unknown-sector share too high|counts|passed silently|once per session
orders/order_placer.py|1174|A10|notifier.send|WARNING|slippage guard|side, reason, prices|ERROR log|per order
orders/order_placer.py|1756|A10|notifier.send|INFO|order placed|direction, prices, qty|ERROR log|per order
orders/order_placer.py|1906|A10|notifier.send without severity|(TypeError)|partial fill then terminated|symbol, qty, price|ERROR log every time|A10 AL-04
orders/order_placer.py|1978|A10|notifier.send|WARNING|broker refused the entry after placement|status, trade, reason 200 chars|ERROR log|per order
orders/order_placer.py|2416|A11|notifier.send|INFO|TGT_HIT or SL_HIT exit (EOD exits left to the summary)|symbol, price, P&L|ERROR log|per exit
orders/order_placer.py|4010|A10/A11|send_alert_recorded|CRITICAL|emergency exit after a failed stop|trade, side, qty, price, reason|recorded|per event
orders/order_placer.py|4110,4136|A10|notifier.send|WARNING|low liquidity (spread, depth)|numbers|passed silently|per order
orders/order_placer.py|4372|A10|notifier.send|CRITICAL if the stop is wrong else WARNING|SL/TGT after-check mismatch|trade, detail|ERROR log|per fill
orders/order_placer.py|4427|A10|notifier.send|WARNING|placement failed (unless suppress_alert)|status, reason 200 chars|ERROR log|per order; sent before the cancellation of live orders
orders/order_reconciler.py|525|A12|notifier.send|WARNING|stale orders swept|count|ERROR log|per sweep
orders/order_reconciler.py|801|A12|notifier.send|WARNING|CNC position without local trade at start|symbol, qty|ERROR log|per position and start
orders/order_reconciler.py|1441,1454|A12|notifier.send|INFO own leg / CRITICAL outside close|close found by CHECK1|leg, trade, prices, P&L, evidence|ERROR log|per close
orders/order_reconciler.py|1581|A12|notifier.send|WARNING|stuck EXITING set back to OPEN|symbol, trade, qty|ERROR log|per event
orders/order_reconciler.py|1855|A12|notifier.send|WARNING|naked untracked position|symbol, qty, price|ERROR log|once per symbol and day
orders/order_reconciler.py|1968|A12|notifier.send|CRITICAL|system over-sell flattened|text|ERROR log|once per symbol and process
orders/order_reconciler.py|2161|A12|notifier.send|CRITICAL|cover position not flattened|text|ERROR log|comment: re-fires unbounded for a PENDING trade
orders/order_reconciler.py|2513|A12|notifier.send|WARNING|partial close|trade, qty|ERROR log|per event
orders/order_reconciler.py|2931|A12|notifier.send|CRITICAL|naked position (stop missing at the broker)|SL order, trade, exit result|ERROR log|none: bypass_backoff=True, every cycle
orders/order_reconciler.py|3131|A12|notifier.send|CRITICAL|emergency exit refused, no retry|symbol, trade, verdict, broker text|ERROR log|once per trade and process
orders/order_reconciler.py|3597|A12|notifier.send|WARNING or CRITICAL|duplicate exit leg cancelled|text|ERROR log|per event
orders/order_reconciler.py|3924|A12/A09|notifier.send(context=...)|CRITICAL|capital drift|broker net, expected, delta...|ERROR log|1 per capital_drift_alert_interval_sec (default 1800 s), counted in polls; stamped before the send
orders/order_reconciler.py|4545,4609|A12|notifier.send|CRITICAL / WARNING|recovery ambiguous / adopted|trade, symbol, qty, price|ERROR log|4545 no limit seen (check the caller); 4609 one transition
orders/order_reconciler.py|538-589|A12|(limiter)|-|backoff 1st now, 2nd after 8 polls, 3rd after 32, then every 120|-|-|used by CHECK5 POSITION_GREW (no notifier.send there?) and CHECK9 (bypassed)
orders/shadow_tracker.py|737|A11|notifier.send|INFO|shadow inning ended|price, P&L|ERROR log|per inning
orders/sl_breach_monitor.py|185|A11|notifier.send|ERROR|stop missing and price beyond it: emergency exit|LTP, SL, qty, side; sent BEFORE place_order|ERROR log|once per trade and process
orders/structure_exit_manager.py|333|A11|notifier.send|WARNING|structure break exit|trade, prices|passed silently|per exit
orders/tgt_retry_manager.py|389 (_notify; 151 INFO, 204 CRITICAL, 336 INFO, 366 WARNING)|A11|notifier.send|INFO/WARNING/CRITICAL|crash loop, recovery, placed, gave up|text|ERROR log|crash alert at most once per crash_realert_interval_sec
signals/signal_processor.py|545|A06/A10|notifier.send|INFO|intraday signal accepted|strategy, score, prices, qty; "SIP: NO", "Priority rank: #1 of 1", "Smart TGT: enabled | Timeout: 10 min" are fixed text|ERROR log|per signal
signals/signal_processor.py|1227|A06|notifier.send_warning (method does not exist)|-|signal expired|symbol, age|passed silently: never sent|limiter 60 s

## Corrections and additions to the rows above (read again 24-Dec, after the first save)
- eod_squareoff 682/703: exceptions ARE caught by the caller (_fire L560-565, ERROR log).
- order_reconciler _check5_position_grew (L2545-2593): no message at all; ERROR log + CapitalDriftDetected; drift_handler logs order_reconciler events at INFO only (L149-162).
- order_reconciler _recovery_ambiguous (L4528) called from _adopt_or_fail (L4284-4285) every recovery cycle, no limiter: CRITICAL each cycle. CHECK9 the same (bypass_backoff=True, L2873-2875).
- cnc_gtt_monitor _soft_kill (L720-728): kill-switch alert plus its own CRITICAL, each cycle while more than one ACTIVE GTT.
- Send BEFORE the act: main daily-loss callback (send L782, fire_now L797); sl_breach_monitor (send L185, place_order L221); order_placer _handle_placement_failure (send L4427, cancel L4440-4445); token_monitor (send L203, on_expiry/soft_kill L218).
- Limiters stamped BEFORE the send: kill_switch L1495 and L909; capital drift L612; signal_processor L1225; token_monitor latch L199; sector latch L742; liveness_probe L243; tgt_retry L195.
- Two or more messages for one cause: critical-failure callback (soft_kill alert + own CRITICAL); token expiry (TOKEN EXPIRED + soft_kill); live feed exhausted (callback CRITICAL + soft_kill + ERROR).
- hard_kill sends no alert of its own: A13 (KW-S034, TB-S070, BK-07). Refer only. Callers: main L736; order_placer L1545/L3803; drift_handler L243; fund_manager L1025/L2495 (the last followed by on_critical).
- main.py wires notifier= at L859, 2731, 2952, 3078, 3115, 3129, 3147, 3313, 3376, 3398, 3600, 3827, 4105, 4116, 4137, 4244, 4260.

## scripts/ (scheduled jobs and tools)
scripts/auto_refresh_token.py|280-290 (343,362,379 CRITICAL; 385 INFO)|A04|from_env()+send_alert|CRITICAL/INFO|account not resolved, credentials missing (names of keys), refresh failed (raw error), success|account id in the text|None: INFO log telegram_unconfigured; error: WARNING log|once per run (08:15 Mon-Fri)
scripts/backup_retention.py|234-243 (285 abort, 302 result)|A03|from_env+send|WARNING|something deleted/skipped, or aborted|counts|DEBUG log only|once per run; never in dry-run
scripts/capture_metrics_baseline.py|298-311 (295)|A15|from_env+send|WARNING|metrics drift|summary|DEBUG log|once per run (16:16); disk branch off by "if False" L287
scripts/check_cron_drift.py|203-210|A16|from_config(config_dir)+send_alert|CRITICAL/WARNING|crontab drift, missing heartbeats|names|ERROR log|once per run (18:00 Mon-Fri)
scripts/compute_strategy_metrics.py|215-229|A07|notifier.send|ERROR|strategy demoted|name, reasons|main passes notifier=None (L322): never sent in the scheduled run; CRITICAL log L206-214|-
scripts/copy_gate.py|270-300 (319)|A17|from_env+send, then own sentinel if neither sentinel_path nor success|WARNING/INFO|copy token events|reason, login name|ERROR logs|switched off = success True: neither message nor sentinel, although the docstring says "disabled"
scripts/request_copy.py|58,75 WARNING; 91,110 INFO|A17|copy_gate.send_alert|as said|denied, issued, revoked|reason text, issuer login name|as copy_gate|per event
scripts/approve_ssh_keys.py|57-67|A17|from_env+send|WARNING|SSH keys approved|counts|returns "sent" without reading the result|per run
scripts/cron_watchdog.py|58-73|A16|write_critical_sentinel(ROOT/data_store)|context CRITICAL|cron_officer_eod or check_cron_drift without heartbeat|names|ERROR log; prints "written" even if it failed|once per timer run
scripts/cron_officer.py|154-170 marker; 586-617 _alert_path_health; 656-663 roster line; 752-766 _send WARNING; 777-783 sentinel dir; 786-807 _send_telegram_md; 810-856 deliver_report|A16|send + sentinel|by report|briefings|jobs, health|ERROR logs|09:20 and 18:50; first call with parse_mode always TypeError (CW-07)
scripts/disk_monitor.py|157-181 (203-204)|A15|from_env+send|WARNING/CRITICAL|disk thresholds|numbers|WARNING log|none: every hourly run; CRITICAL writes a sentinel each time
scripts/eod_broker_reconcile.py|411-420|A12|from_env()+send_alert CRITICAL / send_info|-|EOD certificate|result|WARNING log|once per run (15:58)
scripts/eod_verify.py|221-227|A12|from_env()+send_info|INFO for all results, "EOD ISSUES FOUND" too|EOD verify|issues|WARNING log|15:55
scripts/fetch_fno_ban.py|256-270 (295)|A05|from_env()+send_alert|WARNING|ban list fetch failed or stale|reason|WARNING log|08:35; also HeartbeatTimer(alert=True)
scripts/forward_shadow_record.py|270-282|A18|write_critical_sentinel (default folder)|context|crash|error|swallowed|18:15; comment calls it "Telegram sentinel"
scripts/gemini_data_integrity_check.py|241-254 (337)|A15|from_env+send|WARNING|AI answer|body[:500]|DEBUG log|17:00
scripts/gemini_log_review.py|241-258 INFO; 261-291 failure: sentinel(ROOT/data_store, CRITICAL)+send WARN|A15|send + sentinel|as said|AI answer / failure|body[:500]|logs|16:20
scripts/gemini_premarket_brief.py|168-181 (261)|A15|send|INFO|AI brief|body[:1000]|DEBUG|08:55
scripts/gemini_trade_coach.py|199-212 (259)|A15|send|INFO|AI text|400 characters|DEBUG|16:40
scripts/gemini_watchman.py|236-259 (334)|A15|send|ERROR|one of 7 words in the AI text and not "all clear"|400 characters|DEBUG log|none: each batch (300 s or 20 lines); the last batch after the close (L343-352) is written to the log only
scripts/gemini_weekly_patterns.py|125-138 (178)|A15|send|INFO|AI text|400 characters|DEBUG|Sunday 18:00
scripts/liveness_probe.py|269-288|A15|send CRITICAL; own sentinel unless success|CRITICAL|service not live|reasons|WARNING log|one per incident; state file written BEFORE delivery (L242-243); after a failed Telegram the notifier's sentinel already exists = two e-mails; switched off = success True: nothing goes out
scripts/monitoring_canary.py|288-308 (deliver); 75-122 path checks; 139-254 respawn|A15|send WARNING; own sentinel unless success|WARNING|observability probe failed|names|logs|08:20; probes run twice per cron run (L319, L340)
scripts/premarket_healthcheck.py|235-246|A20|send_alert|CRITICAL|health check failed (deprecated script)|names|RuntimeError caught; prints "sent" without reading the result|-
scripts/reconcile_pnl.py|256-271 (347)|A12|from_env(log)+send|ERROR/WARNING|P&L difference|numbers|WARNING log|no schedule; failed broker fetch: no alert
scripts/reconcile_positions.py|300-315 (386)|A12|from_env(log)+send|ERROR|position difference|symbols|WARNING log|15:45; failed broker fetch: no alert, but HeartbeatTimer(alert=True)
scripts/reconstruct_excursions.py|386-409, 502-511|A15|write_critical_sentinel (default folder)|context|failure|text|ERROR log / swallowed|15:50; docstring "email + Telegram"
scripts/refresh_instruments.py|274-287 (410)|A05|notifier.send|ERROR|validation failed|errors|only caller L410 passes no notifier: returns at once, never sent; docstring CRITICAL|09:00; HeartbeatTimer(alert=True) sends the FAILED alert instead
scripts/security_monitor.py|1199-1221 (1388)|A17|from_env(logger)+send; own sentinel(cfg.sentinel_dir) for CRITICAL without sentinel_path|by finding|10 checks each pass|finding text|ERROR log|_dedup ledger: first, then x1, x4, x28 of 6 h, repeats downgraded; reads sentinel_path, so also right when Telegram is switched off; state saved AFTER the sends
scripts/strategy_registry_officer.py|172-217|A07|from_env(logger, config_dir)+send WARNING/INFO and always a sentinel(ROOT/data_store, subject=title, text/plain, no severity)|-|new or conflicting strategies|names|ERROR logs|16:22
scripts/system_manager.py|910-935 (1341)|A15|from_env(logger, config_dir)+send(write_sentinel=False), then always write_critical_sentinel(context severity, folder from config)|CRITICAL/INFO|EOD report (12 checks)|whole report|ERROR logs|once per run; comment L1225-1228: the last check is what Telegram's 4096 characters cut first, the full text survives in the e-mail and reports/system_manager
scripts/preflight/deliver.py|49-99 (called at orchestrator L230)|A20|write_critical_sentinel(text/html, subject, plain_fallback, html_body); Telegram through cron_officer._send_telegram_md outside the ban|by report|phase C or CRITICAL|report|ERROR logs|Telegram part inherits CW-07: first call TypeError, second plain with write_sentinel=False
## reports/, ops/, utils/
reports/daily_report.py|1913-1920|A15|from_env()+send_info|INFO|report ready|file name|WARNING log|only with --notify; on failure (L1924-1930) no alert, heartbeat FAILED
ops/control_tower/reporter.py|51-57 (aggregator L278)|A15|notifier.send|CRITICAL, or WARNING for HIGH|open findings|categories, reasons|not caught in maybe_push or run_aggregation (the push is after the commit, L274; the pull report comes after it): the runner catches, heartbeat FAILED, exit 1|CRITICAL finding every day until acknowledged; HIGH only new or reopened
ops/control_tower/runner.py|47-55; aggregator.py|309-314|A15|from_env(logger=_log) = notifier factory|-|-|-|ERROR log, None|-
utils/cron_heartbeat.py|156-171 (HeartbeatTimer alert=True)|A16|alerts/cron_alerts.alert_job_result|FAILED: ERROR or CRITICAL; SUCCESS: INFO if critical|job end|job, times, message|passed silently|10 jobs: strategy_registry_officer L295, reconcile_positions L443, eod_cleanup L313, trade_journal L169, monitoring_canary L332, compute_strategy_metrics L341, fetch_fno_ban L367, refresh_instruments L435, generate_screened_stocks_csv L341, fetch_daily_candles L335
Notes: system_manager L483 counts critical_alert_*.flag in ROOT/data_store only (literal folder), .failed files not counted. L592 and L618 count kill-switch lines in the log file.

## Corrections (24-Dec-2026, after the check of the constructors and handlers; the evidence file CS holds the corrected text)

- The live feed is never given a notifier (no production call of its set_notifier): its three alerts are never sent; the lost feed reaches the operator by MAIN's critical-failure callback and the soft kill's own alert.
- BreakevenManager and SlBreachMonitor are built nowhere; shadow tracker and structure exit are off at the committed settings.
- reconcile_pnl, reconcile_positions and liveness_probe write ERROR log lines after an error of the send, not WARNING.
- cnc_gtt_monitor L428 belongs to paper only.
- N2b_HANDLER_ROWS.txt: the 124 calls with their handlers (handlers.py); cs_tablecheck.py compared them with the CS tables: none missing.
