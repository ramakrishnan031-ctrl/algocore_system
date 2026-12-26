# Part 1 notes: core logging, evidence, telemetry, daily stats, watchman unit (draft statements CL-Snnn)

## core/logger.py (LOG, 472 lines, read in full 26-Dec 13:45 IST)
- CL-S001 FACT: LOG is the logging facade; docstring "Locked Design Decisions" L1-L11 (L9-30) state the intended design; the same
  decisions appear in docs/locked_decisions.yaml L801-803 (intent source for the AUDIT, HISTORICAL text in the repository).
- CL-S002 FACT, setup_logging(log_dir=Path("logs")) (L354-458): stops an earlier queue listener (L370-372), removes and closes earlier
  handlers (L375-382), mkdir parents/exist_ok (L385), date_str = today_ist() taken ONCE at setup (L386); four FileHandlers mode "a",
  utf-8, level DEBUG, path log_dir/<stem>_<date>.log (L391-397): system (JSON, _SystemFilter INFO+), trades (JSON, _TradesFilter: any of
  signal_id/trade_id/order_id not None), reconciler (JSON, _ReconcilerFilter: logger name starts with "order_reconciler" or
  "order_monitor"), debug (plain text, no filter = DEBUG+) (L399-416); stdout StreamHandler WARNING+ plain, synchronous (L419-421).
- CL-S003 FACT: file handlers sit behind a QueueHandler (queue.Queue maxsize=10000, L435) and a QueueListener thread with
  respect_handler_level=True (L441-445); _PassthroughQueueHandler.prepare returns a shallow copy so exc_info survives for the JSON
  formatter (L431-433); root level DEBUG; root handlers = queue handler + stdout (L448-452); cap_third_party_http_loggers() sets
  urllib3, requests, requests.packages.urllib3, httpx, httpcore to INFO (L98-104, L341-351, L456).
- CL-S004 FACT: no rotation, no size limit and no deletion in LOG: "One file per day, no mid-day rotation" (L392); the file name's date
  is the date of the setup call, so a process that runs past midnight keeps writing into the file of its start day (INTERPRETATION of
  L386 + L394: the date is not recomputed).
- CL-S005 FACT, JSON line (_JsonFormatter L179-219): ts = record time in IST, ISO with milliseconds (L192-193), level, logger, msg;
  then signal_id, trade_id, order_id, symbol when present (L69, L205-207); other extra attributes alphabetically (L199-211, extras =
  every record attribute not in _STDLIB_ATTRS L59-66); exc_type and exc_traceback last when exc_info set (L214-216); compact
  separators, ensure_ascii False, SafeJSONEncoder (L219).
- CL-S006 FACT, SafeJSONEncoder (L120-172): NaN/Inf -> null (L127-145, FIX-084); datetime/date -> ISO, Decimal -> float, Exception -> str,
  numpy scalar -> item(), array -> tolist(), anything else -> "<unserializable:TYPE>" (L147-172, FIX-058 "never drop a log record").
- CL-S007 FACT, plain format (debug file, stdout): "%(asctime)s %(levelname)-8s %(name)s — %(message)s" with IST time to seconds
  (L79, L222-233).
- CL-S008 FACT: get_logger caches stdlib loggers by name, attaches nothing (L266-274); bind_trade wraps with a LoggerAdapter that adds
  the non-None ids as extra (L277-313); log_exception logs at the level of exc.SEVERITY (INFO, WARN, ERROR, CRITICAL; unknown -> ERROR)
  for TradingSystemError with exc.context as extra, ERROR otherwise, always with exc_info (L72-77, L316-338).
- CL-S009 FACT: shutdown_logging() stops the listener, "Blocks until queue is empty" (L461-472). Production callers: none; setup_logging
  has one production caller, main.py L2178 (setup_logging(Path("logs"))) before the instance lock; no production code calls
  shutdown_logging or logging.shutdown in main.py (search 26-Dec). Tests: tests/unit/test_logger.py (A19).
- CL-U001 UNKNOWN / NOT ESTABLISHED: whether records still in the queue at process exit were written; depends on the standard
  library's listener thread and exit handling (stdlib rule to cite; see CL-P001). No log of the old system survives.
- CL-S010 FACT, reconciler file producers: get_logger("order_reconciler") at main.py L3131 and orders/order_reconciler.py L277,
  get_logger("order_monitor") at main.py L3002 (logger objects passed to other code); module-named loggers (e.g. "orders.*") do not match.
- CL-S011 FACT, readers of the four daily files named in production code: ops_dashboard/backend/readers/log_reader.py (comment L132),
  scripts/gemini_watchman.py L126-128 and scripts/gemini_log_review.py L145-147 (system_<date>.log and trading-system_<date>.log),
  scripts/preflight/checks/recovery.py L123 (A20; yesterday's system log). To be traced in parts 3 and 5.
- CL-S012 FACT: queue full -> the QueueHandler's put fails; by the standard library this goes to handleError (stderr) and the record is
  not written (stdlib rule to cite, CL-P001). A write failure of a file handler inside the listener likewise goes to handleError.
- CL-P001 POINT: cite the Python documentation for QueueHandler.emit/enqueue (put_nowait; handleError on a full queue), QueueListener
  (daemon thread; stop() drains), logging.shutdown at exit.

## core/evidence_contract.py (EVC, 700 lines, read in full 26-Dec 13:55 IST)
- CL-S020 FACT: EVC is the "forward evidence contract" (Batch 1, 10-Sep-2026), an observer that must never change a decision or raise into
  the pipeline (L1-5); docstring rules: no lookahead/backfill, no git ref in provenance, no invented identity (L13-25); record_status
  COMPLETE / PARTIAL / FAILED with PARTIAL only for missing optional context (L27-44). These docstrings are the intent source (HISTORICAL
  text in the code) for the AUDIT.
- CL-S021 FACT, identity: CONTRACT_VERSION "1" (L63); EVIDENCE_EPOCH "E1", a generation marker bumped by a human decision (L65-72);
  capture points P1_ACCEPT, P2_REJECT, P3_SCREEN (L75-78); REQUIRED_FIELDS contract_version, evidence_epoch, capture_point, arm,
  signal_id, ts, captured_at, code_fingerprint, config_hashes (L86-89); per point also symbol and strategy (L104-108); 20 CONTEXT_FIELDS
  (L113-119); N/A per point (L139-158) and per P3 verdict shape (L162-172, p3_shape L182-204: PASSED, REJECTED_SCORE_*, REJECTED_SIGNAL_AGE,
  REJECTED_STEP_ERROR, three pre-screen statuses L177-179, SKIPPED_*, else UNKNOWN = strictest).
- CL-S022 FACT, record build (_build_record L520-573): capture_point kept only if one of the three (L529); ts = payload ts or capture time
  (L535); every context field present as a key; an N/A value that a caller supplies is moved to "na_supplied" (L544-553); FAILED when a
  required field is absent or a placeholder ("unknown", empty, None, {}; L210-216) or config_hashes missing (L555-565), with
  "missing_required"; otherwise PARTIAL with "missing_optional", or COMPLETE (L566-572).
- CL-S023 FACT, arm: arm_fn default = core.account_registry.primary_account_tag() (L459-465), which returns the account id of the
  is_primary row of config/accounts.csv, cached, or "UNKNOWN" on any failure (core/account_registry.py L277-318, A01's file; the value is
  an account identifier and is not reproduced). "UNKNOWN" counts as absent identity, so such records are FAILED (INTERPRETATION of L210-216
  with account_registry L290).
- CL-S024 FACT, code fingerprint (L229-295): SHA-256 over every .py under alerts, allocation, broker, capital, core, orders, screening,
  signals, sr_detector, strategies (no __pycache__) plus main.py, sorted by relative path, each as path \0 length \0 bytes; (None, 0) on any
  failure; computed once per recorder (L471). It does not read core/evidence_artefact_manifest.txt; the docstring calls that file "the
  frozen list" of 110 files at the checkpoint (L264-265).
- CL-S025 FACT, storage: data_store/evidence/signal_evidence_<ARM>_<YYYY-MM-DD>.jsonl (L302-321) and the failure ledger
  data_store/evidence/evidence_failures_<ARM>_<YYYY-MM-DD>.jsonl (L324-332); the comment speaks of "the same never-prune rule" (L325-326).
  Date = IST date of now_ist() (L450-454, L590); file arm = rec arm or "UNKNOWN_ARM" (L589).
- CL-S026 FACT, write: one JSON line, default=str, sort_keys, ensure_ascii False (L593); under a process-wide lock: mkdir, open "a",
  write, flush, os.fsync, count (L594-600), on the calling (trading) thread; the docstring gives a dev-PC measurement (mean 2.18 ms) and
  calls the cost "an OPEN item for review" (L495-501). The failure ledger line is written without fsync (L695-698).
- CL-S027 FACT, failures: capture() never raises (L503-508); _on_failure counts per IST day in _FailureLedger (reset at the day change,
  L385-402), appends one ledger line per event (L672-700), logs ERROR for the first of the day and WARNING after (L641-655), and for the
  first of the day calls the critical sink with state "EVIDENCE_CAPTURE_FAILED" (L657-668). A FAILED record is counted and still written
  (L579-590). note_failure (L602-627) counts a failure outside capture() and writes a FAILED row with "observer_error" (500 chars).
- CL-S028 FACT, critical sink: notifier_critical_sink binds TelegramNotifier.send(severity="CRITICAL", title "[EVIDENCE] <state>", body,
  source_module="evidence_contract") (L339-360); the docstring says the first build's lambda omitted source_module so the sentinel could
  never fire (L342-348) (HISTORICAL claim in a comment).
- CL-S029 FACT, wiring (main.py, A01): built once at boot with root = main.py's folder, config_hashes = app_config.file_hashes, logger
  "evidence_contract", sink notifier_critical_sink(notifier) (main.py L3257-3264); if construction fails: evidence_recorder None, ERROR log
  and a CRITICAL "[EVIDENCE] RECORDER_NOT_BUILT" send, trading continues (L3265-3279). Given to SecondaryScreener (P3, main.py L3297) and
  to the signal processor (P1+P2, main.py L3622). No setting switches it off (enabled defaults True, EVC L439).
- CL-S030 FACT, capture sites (other topics, handoff only): signals/signal_processor.py _evidence_capture L582-612 with 9 calls (P2 at
  L443, L1202, L1663, L1716, L2319, L2599; P1 at L1427, L2241, L2543); screening/secondary_screener.py _evidence_capture L676-692, one P3
  call L650. Payload builders are lambdas evaluated inside the guard; a builder failure calls note_failure.
- CL-S031 FACT, readers: only scripts/backup_evidence.py (A03, Appendix A: "back up the forward-evidence files", cron 01:10 daily) names
  the two file patterns (L12-13, L59). No production code reads the evidence rows for a report, display or decision (search 26-Dec).
- CL-S032 INTERPRETATION: if the append itself fails inside _capture_inner after a FAILED record was counted, capture() counts the same
  capture a second time (L582-590 with L505-508).
- CL-S033 FACT: json.dumps without allow_nan=False writes NaN/Infinity as bare tokens (stdlib rule to cite, CL-P001); EVC does not scrub
  them, unlike LOG's encoder.
- CL-U010 UNKNOWN / NOT ESTABLISHED: whether evidence files were written on the machine, how many rows, statuses, and whether the
  CRITICAL sentinel was ever sent (no runtime data survives).

## core/effect_telemetry.py (ETL, 320 lines, read in full 26-Dec 14:05 IST)
- CL-S040 FACT: ETL is "effect-verification telemetry" (ledger item #1, IA-XARCH-01), observational only (L1-8); authority named:
  docs/audit/effect_verification_contract_01aug2026.md and config/expected_managers.yaml (L10-15) (intent sources for the AUDIT).
- CL-S041 FACT: handle(name) creates or returns one EffectCounter per name and marks it constructed (L102-114); inc() and add(k) only
  add to an int (L84-92); register_constructed for units without a counter (L117-120); set_mode(is_paper) (L123-126). Counters live
  only in the process; "reset per trading day" by process life (boot 08:15, self-exit 17:35, FIX-189) (L24-26). Nothing is persisted.
- CL-S042 FACT, assert_composition (L152-216): compares the constructed set with config/expected_managers.yaml (read relative to the
  current folder, cached; L63, L129-142): missing (states expected-active/-dormant/-event-driven/infra/covered-existing not registered,
  except "live-only" entries in paper), ghosts (expected-absent but constructed), unknown (constructed, not in the registry). OK -> INFO
  log; not OK -> paper raises EffectCompositionError, live logs CRITICAL and calls notifier.send_critical("EFFECT-TELEMETRY: ...")
  (L204-216; TelegramNotifier.send_critical exists, alerts/telegram_notifier.py L326). If set_mode was never called the mode counts as
  paper (L164).
- CL-S043 FACT, emit_census (L219-310): INFO lines "effect_census | ..." in registry order: BEGIN, one line per unit (infra skipped;
  expected-absent: CONSTRUCTED or NEVER-CONSTRUCTED; covered-existing: "acted <derived>", for webhook_receiver from a callback; counter
  states: "acted N | <state>" and NOT-CONSTRUCTED), the MISMATCH lines (i) expected-active acted 0, (ii) expected-dormant acted >0,
  (iii) expected-absent constructed, (iv) constructed not in registry, or "MISMATCH: NONE", END; never raises (returns None, ERROR log).
- CL-S044 FACT, wiring (main.py, A01): set_mode(args.mode == "paper") (L2582-2585); register_constructed for infra units and
  instrument_cache, then assert_composition(notifier, _log) at the end of boot, EffectCompositionError re-raised (L4232-4246);
  emit_census(logger "effect_census", day = IST date, webhook_day_count = SELECT COUNT(*) FROM webhook_audit WHERE date = ?) in _shutdown
  after the flatten drain (L1658-1675). handle() is imported in 29 production files of other topics (count of files, search 26-Dec).
- CL-S045 FACT: the census and the composition result are log lines only (logger "effect_census" / main); the census goes to the system
  log (INFO+). No production code reads "effect_census" lines (search 26-Dec). A crash day leaves no census (L41, main.py L1661).

## core/daily_stats.py (DST, 74 lines, read in full)
- CL-S050 FACT: one pure function compute_daily_stats(candles, trading_date, atr 14, rsi 14, volume window 20) -> prev_close,
  avg_volume_20d, atr14, rsi14 from daily candles dated strictly before trading_date (L34-74); None where history is short (L58-60,
  L64-67; atr/rsi from core.candle_math). No I/O, clock or config (L10-13). Header: "NONE consumes this on the live path yet" (L14-15).
- CL-S051 FACT: the header names scripts/build_daily_symbol_stats.py as a user (L7); that file does not exist at the baseline. The only
  production caller is scripts/forward_shadow_record.py L132 and L213 (owner: Appendix A, A18 to confirm), mentioned in
  v3_chain/forward_shadow.py L16. DST writes nothing and logs nothing; it is a calculation, not a report.

## core/evidence_artefact_manifest.txt (MAN, 110 lines, read in full)
- CL-S060 FACT: 110 relative paths, one per line, ending in a newline. Compared by script with the set that EVC's fingerprint hashes at
  the baseline (every .py under the ten packages plus main.py, from git ls-files): equal, 110 = 110, no difference either way.
- CL-S061 FACT: no production code opens MAN; EVC computes its set from the folders each time (CL-S024). MAN is a frozen record of the set.

## deploy/systemd/trading-watchman.service (WMU, 34 lines, read in full)
- CL-S070 FACT: unit "Gemini Log Watchman (live AI log monitor during market hours)" (L2); After= and BindsTo=trading-system.service
  (L3-4); Type=simple, a named service user and group (not reproduced), working folder = the program folder in that user's home (L7-10);
  PATH with folders of two tools ("antigravity", the gemini CLI) and the venv (L11); EnvironmentFile = the program folder's .env (L13;
  type and place only, D-07); ExecStart = the venv Python running scripts/gemini_watchman.py (L15-16); Restart=on-failure, RestartSec=30
  (L19-22); output to the journal, identifier trading-watchman (L24-26); NoNewPrivileges, ProtectSystem=full, ProtectHome=false,
  PrivateTmp (L28-31); WantedBy=multi-user.target (L34).
- CL-S071 FACT: the unit declares; it is not proof that it was installed, enabled or ran (D-76, A3). Other mentions: gui_config.yaml L57
  (dashboard service list), scripts/preflight/checks/services.py L5, L84 (A20; left out of pre-flight on purpose), dated documents.

## Retention seen from part 1 (detail in part 3)
- CL-S080 FACT: no retention in LOG or EVC. Declared elsewhere: cron 00:00 find logs -name '*.log' -mtime +30 -delete
  (deploy/cron/trading-system.cron L16; config/cron_registry.yaml L9-19), scripts/output_retention.py (reports/output and logs, keep 7
  per family, cron 02:10, L34), scripts/disk_monitor.py (A15) deletes oldest log/report files. EVC's evidence files: comment "never-prune";
  backup copy by scripts/backup_evidence.py (01:10). Owners and exact scope in part 3 and the handoff map.
