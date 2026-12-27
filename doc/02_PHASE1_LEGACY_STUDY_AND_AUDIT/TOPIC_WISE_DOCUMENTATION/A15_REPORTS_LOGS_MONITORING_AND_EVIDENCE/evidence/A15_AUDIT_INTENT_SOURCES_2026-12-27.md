# A15 — AUDIT evidence: the sources of the intent

**Status:** APPROVED — evidence for the A15 AUDIT, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78). Checked by Claude against its sources with a script and by reading; passed, with the AUDIT, by ChatGPT's step-7 reviews (27-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 27-Dec-2026, written with the AUDIT. Revision 1, 27-Dec-2026, after ChatGPT's review: row IS-092 added. Revision 2, 27-Dec-2026: row IS-093 added. Revision 3, 27-Dec-2026: a quotation added to row IS-057. Approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78): status marked APPROVED; content unchanged.
**Purpose and scope:** The texts of the legacy system that say what the audited part of A15 was meant to do (D-77, A1 and A2), with the records of the AUDIT that use them. Sources about set-aside files are not listed.
**Source:** trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, files and commit messages up to that commit, read as text only. The excluded files (D-07) were not opened.
**Related documents:** `A15_AUDIT_2026-12-27.md`; the A15 STUDY and its evidence, above all FI, section 7 (pointers to intent); Documents 04 (section 5), 06 (section 4.2) and 08 (section 6).

## 1. How to read the table

- Every row is HISTORICAL: it says what was wanted or claimed at its time. It proves neither the behaviour of the code nor a run on the machine, and it does not govern the new system.
- Words in quotation marks are the source's own. A script compared all 178 quotations with the named lines at the baseline or with the named commit message; none differs. The script joins lines and leaves out line breaks and comment signs.
- "whole" means a commit message without line numbers. Code comments and docstrings are sources of intent only; what the code does stands in the AUDIT.
- Where two rows differ, the AUDIT takes no side (AUDIT, section 17.3).

## 2. The sources (92 rows)

| ID | Source | Lines | What it says (quoted words are the source's own) | Used in |
|---|---|---|---|---|
| IS-001 | `docs/locked_decisions.yaml` | L796-808 | L1: "Four append-only daily log files in logs/"; which records each file takes; "system/trades/reconciler are machine-processable and LLM-ready (Q3)"; "debug log is read by a human during incidents" | LG-01, LG-02, LG-30 |
| IS-002 | `docs/locked_decisions.yaml` | L812-821 | L2: "bind_trade(log, *, signal_id=, trade_id=, order_id=)"; "Callers prefer the wrapper over inline extra={} on every call." | LG-01, LG-32 |
| IS-003 | `docs/locked_decisions.yaml` | L823-834 | L3: "trades log: record has signal_id OR trade_id OR order_id"; "A single record lands in multiple files." | LG-01, LG-30 |
| IS-004 | `docs/locked_decisions.yaml` | L833-837 | L4: "DEBUG and INFO go to files only. No configuration flag needed" | LG-30 |
| IS-005 | `docs/locked_decisions.yaml` | L839-852 | L5 and L6: "Handlers are NOT attached by get_logger()"; "Append mode — safe for same-day restarts. No TimedRotatingFileHandler." | LG-31, LG-32, LG-38 |
| IS-006 | `docs/locked_decisions.yaml` | L854-862 | L7: the level follows SEVERITY; "Always logs str(exc) with exc_info=(type(exc), exc, exc.__traceback__) and extra=exc.context." | LG-33 |
| IS-007 | `docs/locked_decisions.yaml` | L864-900 | L8 to L10: folder made at the start; fixed order of the JSON fields, "remaining extra fields in alphabetical order"; "Handlers are attached ONLY by setup_logging()" | LG-02, LG-32, LG-34 |
| IS-008 | `docs/locked_decisions.yaml` | L444-447 | foundation rule: "Every log line and report row that involves a trade activity must carry signal_id, trade_id, and order_id (when applicable)."; "Existing system has zero traceability" | LG-01 |
| IS-009 | `docs/v2_design_spec.md` | L77 | the same rule in the design text: "Every log line, database row, and Telegram alert involving trade activity carries" | LG-01 |
| IS-010 | `docs/locked_decisions.yaml` | L434-437 | foundation rule: "Every exception must either be logged with full traceback AND raised, OR explicitly handled with documented recovery." | LG-33 |
| IS-011 | `core/logger.py` | L117-126 | "FIX-058: never drop a log record"; "JSON encoder that never raises on unserializable objects." | LG-03, LG-35 |
| IS-012 | `core/logger.py` | L159-168 | "FIX-104: numpy type support for market data serialization"; "# numpy array" | LG-03 |
| IS-013 | `core/logger.py` | L28-30 | L11: "Third-party HTTP client loggers are capped at INFO by setup_logging()." | LG-37 |
| IS-014 | `core/logger.py` | L423-430 | "Async file logging via QueueHandler to prevent disk-full freeze"; "Thread-based QueueListener doesn't need" | LG-36 |
| IS-015 | `core/logger.py` | L461-467 | "Called during shutdown to ensure all queued log records are written to disk" | LG-10 |
| IS-016 | commit message `6971fdf` | whole | FIX-099: "Queue maxsize=10000, drops records silently if full (threads survive)"; "shutdown_logging() stops listener and flushes queue" | LG-10, LG-36 |
| IS-017 | commit message `188a4f2` | whole | FIX-058: "This prevents log record drops when" | LG-03, LG-35 |
| IS-018 | `core/evidence_contract.py` | L3-5 | "Nothing here may change a single trading decision"; "wrapped so it can never raise into the pipeline" | EV-10, EV-30, EV-36 |
| IS-019 | `core/evidence_contract.py` | L16-25 | "NO LOOKAHEAD, NO BACKFILL"; "NO GIT REF IN THE PROVENANCE"; "NO INVENTED IDENTITY" | EV-01, EV-31, EV-33 |
| IS-020 | `core/evidence_contract.py` | L27-44 | "PARTIAL is for missing optional context ONLY"; "A missing identity or" | EV-31 |
| IS-021 | `core/evidence_contract.py` | L65-72 | "bumped by a DELIBERATE HUMAN DECISION when the thing being measured" | EV-31 |
| IS-022 | `core/evidence_contract.py` | L110-139 | "EVERY record has EVERY one of these keys"; "it moves" | EV-31 |
| IS-023 | `core/evidence_contract.py` | L232-249 | "the MEASURED first-party import closure of the decision path"; "because none of them can change a signal's outcome" | EV-01, EV-33 |
| IS-024 | `core/evidence_contract.py` | L302-326 | "the same never-prune rule"; "THE ARM IS IN THE FILENAME" | EV-10, EV-35 |
| IS-025 | `core/evidence_contract.py` | L364-374 | "First failure of the day is LOUD; the rest are COUNTED" | EV-03 |
| IS-026 | `core/evidence_contract.py` | L495-501 | "It is NOT free"; "is an OPEN item for review" | EV-30 |
| IS-027 | `core/evidence_contract.py` | L672-683 | "makes"; "every one of them derivable, exactly" | EV-03 |
| IS-028 | commit message `d2aa35d` | whole | "THE ARTEFACT SET IS FROZEN IN A COMMITTED MANIFEST"; "A FAILED record is still WRITTEN" | EV-02, EV-31, EV-34 |
| IS-029 | commit messages `853a3a1` and `305ed3c` | whole | 305ed3c: "REJECTED_RETEST_DUP needs a capture before wait_for_retest_enabled flips"; "absent on the" | EV-02, EV-10, EV-32 |
| IS-030 | commit message `970aabf` | whole | "NOT deployed to"; "and is now authorised for supervised production exercise" | EV-10 |
| IS-031 | `tests/unit/test_evidence_contract.py` | L905-912 | "A P2 capture is OWED before that flag is enabled" | EV-02 |
| IS-032 | `core/effect_telemetry.py` | L4-41 | "a new manager ctor in main.py REQUIRES a registry"; "OBSERVATIONAL ONLY"; "CRITICAL alert + continue (NEVER crash a live boot)"; "A crash day produces no census" | TL-01, TL-10, TL-30, TL-32, TL-33 |
| IS-033 | `docs/audit/effect_verification_contract_01aug2026.md` | L85-260 | "one registry entry = one effect-point = one counter"; "labeled by its"; "A crash day produces no census" | TL-10, TL-30, TL-31, TL-33 |
| IS-034 | `config/expected_managers.yaml` | L1-26 | "A new manager ctor in main.py REQUIRES an entry here IN THE SAME DIFF." | TL-01 |
| IS-035 | `docs/audit/effect_telemetry_phaseB_build_01aug2026.md` | L36-85 | "a raise is not a verdict and is not counted"; "deferred:broker_unavailable" | TL-31 |
| IS-036 | `core/daily_stats.py` | L1-57 | "such a candle sorts before any real date"; "ONLY candles that CLOSED BEFORE the"; "never fabricated" | TL-02, TL-34 |
| IS-037 | `docs/audit/STOP_PROCEDURE_05-Aug-2026.md` | L255-280 | "BEGIN day=2026-08-05 mode=live entries=70" | TL-10 |
| IS-038 | `docs/audit/HANDOFF_05-Aug-EVENING.md` | L988-1040 | "NO SHUTDOWN"; "NO CENSUS" | TL-10 |
| IS-039 | `scripts/gemini_data_integrity_check.py` | L1-21 | "compares against our candles DB table"; "0 -- CLEAN (or dry-run)"; "2 -- DIVERGENCE_DETECTED"; "3 -- no traded symbols today" | CC-01, CC-10, CC-30, CC-31, CC-32 |
| IS-040 | `tests/unit/test_gemini_data_integrity_check.py` | L320-350 | "test_zerodha_fetch_failed"; "test_no_instrument_token"; "assert result == 0" | CC-01 |
| IS-041 | `docs/audit/db_schema_review_15jun2026.md` | L168-180 | "that integrity check script fails silently or errors"; "against the live DB" | CC-10 |
| IS-042 | `scripts/gemini_data_integrity_check.py` | L374-386 | "so a manual/ad-hoc run on a non-trading day is never blocked" | CC-33 |
| IS-043 | `scripts/liveness_probe.py` | L1-49 | "is UNEXPECTEDLY DOWN during the hours it must be up"; "raise ONE CRITICAL"; "This probe must not depend on the health of the thing it monitors" | HP-01, HP-05, HP-33, HP-34 |
| IS-044 | `docs/audit/liveness_alarm_17jul2026.md` | L95-122 | "down all session (~84 probes)"; "never one every 5 minutes"; "a corrupt DB cannot mute a real death" | HP-01, HP-33 |
| IS-045 | `docs/audit/integrity_audit_2026.md` | L3118-3127 | "alerted on hammer"; "NO external detector" | HP-01 |
| IS-046 | `docs/audit/service_window_configurable_25jul2026.md` | L262-316 | "IF the extended window is retained beyond the first week, automated liveness monitoring"; "MUST be extended" | HP-03 |
| IS-047 | `scripts/healthcheck_server.py` | L1-15, L105-111 | "Lightweight HTTP health endpoint for external uptime monitoring"; "CLOSED+OPEN trade count"; "crash-recovery-SL / CHECK9 / orphan cleanup / capital-drift unnoticed" | HP-02, HP-04, HP-10, HP-30 |
| IS-048 | commit message `dd4f3f4` | whole | "loopback-only"; "had no liveness signal"; "The three poll threads gate health (dead -> 503)" | HP-02, HP-31 |
| IS-049 | `broker/order_monitor.py` | L523-528 | "to external uptime monitors instead of only indirectly via the kill switch"; in the same words `orders/eod_squareoff.py` L314-319 and, without the reader, `orders/order_reconciler.py` L465-469 | HP-02 |
| IS-050 | `scripts/monitoring_canary.py` | L1-37 | "QUIET when healthy (heartbeat + functional_status only), LOUD when broken" | HP-35 |
| IS-051 | `docs/monitoring_prevention_checklist.md` | L31-37 | "daily self-test of the four alert paths" | HP-35 |
| IS-052 | commit message `7a12cf2` | whole | "/health checks token + kill switch, returns 200/503" | HP-30 |
| IS-053 | `scripts/healthcheck_server.py` | L143-147, L192-206 | "None means "; "margin_used / TOTAL capital, not margin_used / cash_floor" | HP-32 |
| IS-055 | `docs/expected_alarms.md` | L189-203 | "has **no external detector at all**"; "unwatched every trading day" | HP-01 |
| IS-056 | `scripts/monitoring_canary.py` | L139-152, L198-206 | "can never read green"; "NRestarts jumped by >= min_delta at a rate above max_restarts_per_hour" | HP-36 |
| IS-057 | `scripts/capture_metrics_baseline.py` | L1-30 | "Capture system health metrics every 5 minutes during market hours."; "Stores CPU, memory, DB size, log size, threads, disk usage in"; "exceeds 80% of historical max (drift detection)" | MD-01, MD-02, MD-03, MD-04, MD-30 |
| IS-058 | commit message `65ef57d` | whole | "5-min health snapshots (CPU, mem, DB, logs, threads, disk)"; "Drift detection triggers Telegram if any metric >80% historical max" | MD-01, MD-02, MD-30 |
| IS-059 | `core/analytics_schema.sql` | L1-24 | "Thousands of rows/day." | MD-03 |
| IS-060 | commit message `1e74bf6` | whole | "disk alerting is owned by disk_monitor.py" | MD-31 |
| IS-061 | `scripts/capture_metrics_baseline.py` | L336-348 | "The skip must be attributed to the job that actually ran" | MD-32 |
| IS-062 | `scripts/disk_monitor.py` | L1-13 | "At critical level, auto-deletes oldest logs (never DB, never last 2 days)." | MD-33, MD-34 |
| IS-063 | `scripts/reconstruct_excursions.py` | L1-41 | "fetch-if-missing via kite.historical_data"; "transient/unexpected, ALARMING + retryable"; "One audit row per real run"; "HARD GUARD:  written + would_fetch + skipped + failed == examined" | XR-01, XR-02, XR-30, XR-31, XR-32, XR-33 |
| IS-064 | `core/schema.sql` | L812-836, L1343-1357 | "most favorable price during trade"; "or 0-candle window despite candles" | XR-01, XR-02, XR-31 |
| IS-065 | commit message `4d60ab4` | whole | "taxonomy WRITTEN/WOULD_FETCH/SKIPPED_UNRECONSTRUCTABLE/FAILED + hard guard" | XR-30 |
| IS-066 | `scripts/reconstruct_excursions.py` | L78-81, L240-243, L386-388 | "A sub-minute-skip count above this raises a CRITICAL sentinel"; "Daily mode keys on the exit DATE"; "FAILED, the hard guard broke, or 0-candle windows exceed the threshold" | XR-32, XR-34 |
| IS-067 | `config/system_config.yaml` | L245-250 | "the delivery (CNC) path IS live and HAS traded" | XR-01, SM-01 |
| IS-068 | `scripts/system_manager.py` | L1-31 | "performs deep cross-checks across the whole trading system"; "SOFT_KILL (tomorrow) is tripped ONLY on: a config violation (position/trade/loss"; "Exit codes: 0 = clean; 2 = warnings only; 3 = violation(s)/soft-kill; 1 = error." | SM-02, SM-03, SM-04, SM-05, SM-30, SM-31, SM-32, SM-35 |
| IS-069 | `scripts/system_manager.py` | L224-227, L255-256 | "thresholds the same way the"; "Realized = net_pnl of trades closed today." | SM-01 |
| IS-070 | commit message `8d37f4f` | whole | "(>2x deviation flags)"; "missing = warning" | SM-05, SM-36 |
| IS-071 | `docs/MASTER_PENDING_01-Aug-2026.md` | L202 | "A CHECK FOR AN ARTIFACT NOBODY PRODUCES" | SM-03, XU-10 |
| IS-072 | `tests/unit/test_scheduled_report_severity.py` | L69-102 | "def test_clean_eod_declares_info_and_emails_as_info"; "def test_the_severity_is_chosen_by_content_not_by_schedule"; the rule itself: "if (violations or reasons)" | SM-03, SM-31 |
| IS-073 | `docs/expected_alarms.md` | L36-60 | "The discriminator is the DATE, not the reason." | SM-33 |
| IS-074 | commit message `1621d6c` | whole | "EOD email always" | SM-31 |
| IS-075 | `config/system_config.yaml` | L267-284 | "max_open_positions is the PORTFOLIO-wide cap"; "own caps, NOT copies of the global ones" | SM-02 |
| IS-076 | `scripts/system_manager.py` | L1072-1073, L1123-1138, L1225-1228 | "MONITORING ONLY: this never sets"; "This check NEVER sets soft_kill_reason"; "The full list always survives in" | SM-06, SM-32, SM-34, SM-38 |
| IS-077 | `docs/SYSTEM_MAP.md` | L1179-1222 | "MISSING (after cutoff)"; "(suppress from the health score + the push)"; "≤50 HEALTHY, ≤150 WARNING, ≤300 ATTENTION"; "run is SILENT"; "or a NEW/reopened HIGH" | TW-02, TW-03, TW-04, TW-05, TW-06, TW-10, TW-30, TW-34, TW-35, TW-38 |
| IS-078 | commit message `274d4a1` | whole | "tolerates ABSENT"; "NA = not-yet-due, never a finding"; "0 rows"; "(critical job HIGH / else MEDIUM)" | TW-01, TW-03, TW-08, TW-31, TW-35, TW-36 |
| IS-079 | commit message `3413f27` | whole | "(a check that errored cannot falsely resolve its"; "a RESOLVED finding seen again -> back to OPEN" | TW-01, TW-04, TW-32, TW-38 |
| IS-080 | `ops/control_tower/runner.py` | L95-100, L120 | "are LEGITIMATELY absent"; "never crash silently" | TW-03, TW-07, TW-10, TW-30, TW-37 |
| IS-081 | `docs/audit/alert_stream_fixes_26jul2026.md` | L178-191 | "is dropped silently on delivery failure"; "sentinels at 17:05 on consecutive days" | TW-05, TW-10, XU-10 |
| IS-082 | `docs/audit/daily_report_redesign_phase0_data_audit_30jun2026.md` | L152 | "(3 open)" | TW-10, XU-10 |
| IS-083 | `ops/control_tower/aggregator.py` | L202-204 | "must not falsely resolve its category" | TW-01, TW-07, TW-32 |
| IS-084 | `ops/control_tower/severity.py` | L1-7, L36-46 | "THE single reviewable place"; "panel status follows SEVERITY, never mere existence" | TW-33 |
| IS-085 | `ops/control_tower/reporter.py` | L3-6 | "Nothing qualifies -> NO push (clean days are silent;" | TW-34 |
| IS-086 | `config/cron_registry.yaml` | L365-438, L603-730 | "schedule: 17:05 Mon-Fri"; "schedule: 18:45 Mon-Fri"; "schedule: 18:50 Mon-Fri" | XU-10, XU-30, XU-31 |
| IS-087 | `scripts/system_manager.py` | L966-973 | "VISIBILITY ONLY (never a violation, never a SOFT_KILL)" | SM-37 |
| IS-088 | `scripts/system_manager.py` | L809-818 | "daily copy-audit summary"; "it does NOT trip the" | SM-39 |
| IS-089 | `ops/control_tower/reporter.py` | L7-7 | "PULL REPORT (HTML + CSV -> report_<date>.*): full picture; never pushed." | TW-39 |
| IS-090 | `scripts/check_vm_state.py` | L1-6 | "read-only diagnostics only"; "the `--reset` flag was REMOVED" | HP-38 |
| IS-091 | `scripts/reconstruct_excursions.py` | L347-350, L431-431 | "Single-instance file lock"; "Report only; write nothing (no candles, no excursions, no audit row)." | XR-36, XR-37 |
| IS-092 | `docs/GEMINI.md` | L242-242 | "VM health snapshots" | MD-01 |
| IS-093 | `docs/audit/audit_05jul2026.md` | L269-269 | "the resource-trend table cannot answer"; "is the process leaking memory" | MD-01 |

## 3. What was looked for and not found

- A decision on what a check has to say when its input is missing (AUDIT, section 14, family 1). Single programs have a rule of their own, for example the shared rule of the evening check's thresholds (IS-069) and the codes of the candle check (IS-039).
- A document outside the program that describes the evidence records (FI-S043), and a decision on who reads them.
- A rule on how long the metrics, the tables of the tower and its pages are kept (A03 E-12, H-17).
- A source for the choice of the evening check to take trades by the day of their opening (SM-01).
