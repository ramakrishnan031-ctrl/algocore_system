# N5: git history, tests, third full reading of A14's own files (static reading at 970aabf3; nothing run)

## A. Git history (author dates, IST)
Repo: 1,537 commits; baseline commit dated 11-Sep-2026 02:05 IST.
alerts/__init__.py 1 line, 1 commit bcf03b5 17-Apr-2026. telegram_notifier.py 914 lines, 14 commits: 8e884db 30-May (rate limit), a9ccaef 31-May (e-mail fallback), 72b4ab0 10-Jun (factories),
40a37b2/1af6124 18-Jun (master switch), 8a7de23 24-Jun (write_sentinel=False), c0cf3ee 14-Jul (truncation, 4xx log), 488e7e3/afefccb 25-Jul (deadline), 264dd5b 27-Jul-2026 (audit trail; last).
critical.py 199, 6 commits, last 3dd72b0 20-Jun. delivery.py 125, 1 commit 58035bf 09-Aug. cron_alerts.py 117, 3 commits, last 2846988 09-Sep. mis_squareoff_notifier.py 431, 1 commit 22a143f 28-Aug.
alert-watcher.service 45, 3 commits, last 2794541 16-Jul. alert_watcher.py 839, 14 commits: 34c2993 14-Jul (--loop), 5311fe6/c405c30 15-Jul, f62db55 09-Aug (Phase 2), last 2846988 09-Sep.
2846988 is NOT in the last recorded deployment 686df1c (02-Sep-2026, PATHS.md L14). 22a143f, 58035bf, f62db55 are in 686df1c and 39292d3, not in 645728d/297b587. 264dd5b, 2794541, 488e7e3 are in all four.
2846988 = 15 files; the account tag is read from the accounts file by primary_account_tag() instead of a literal; its message speaks of a testing machine.

## B. Tests as pointers (lines/tests)
unit: test_telegram_notifier 990/65, test_critical 424/31, test_alert_watcher 883/40, test_alert_delivery_contract 249/12, _phase1 205/9, _phase2 221/11, test_alert_send_audit_trail 150/7, test_cron_alerts 158/17,
test_fix131_telegram_rate_limit 215/10, test_fix132_email_fallback 247/7, test_ma2_alert_send_deadline 426/18, test_mis_squareoff_notifier 501/23, test_sentinel_isolation 49/3, test_scheduled_report_severity 144/6,
test_sentinel_retention_scope 79/3, test_scheduled_kill_severity 202/8, test_kill_alerts_delivery_carveout 252/11, test_s4_webhook_degrade 115/4, test_time_authority_sweep 164/5; integration/test_alerts_pipeline 211/4;
crash_test/exactly_once_verifier.py L130-143 (telegram_alerts); tests/conftest.py L360-402 (isolates the real sentinel folder).
Others that name A14 code: test_config_loader, test_copy_gate, test_cron_officer_revision, test_deploy_assert, test_evidence_contract, test_f2_functional_status, test_f4_hygiene, test_fix135_fno_ban, test_fix142_final_cleanup,
test_gemini_log_review_hardening, test_kill_switch, test_main, test_migration_guard, test_monitoring_canary, test_output_retention, test_preflight_groups, test_security_monitor; ops_dashboard/tests: conftest, test_g2b2_screens,
test_g5d_operations, test_screen17_controls, test_screen18_live_activity.

## C. Third reading: points with exact lines
TN: _audit_send outcomes delivered/failed/suppressed/suppressed_disabled L422-444; no enabled channel or unset variable: nothing attempted, delivered and failed both empty -> success False, audit "failed" with empty lists; an ERROR leaves no
 line in failed_alerts.log, a CRITICAL only its sentinel (L617-643, L508, L522, L548); CRITICAL result never carries failed_log_written (L509-517, L525-531); exact-word routing L386-393; RequestException other than Timeout: False, no log, no retry
 L714-715; retries exhausted: no log line L710-711, L734-735, L740-741; any status other than 200/429/5xx -> "telegram.4xx_permanent_failure" L745-758; up to 4 attempts, each takes a rate slot L687; limiter per notifier object L247;
 from_env passes only `enabled` from the YAML, constructor defaults and relative paths L292-297; _failed_log.parent.mkdir at construction L264; chat identifiers in log extras L437-438, L682, L690, L701, L755 and in the failed log L782;
 e-mail fallback logs the recipient L843, no quit on error L834-839; severity not escaped in header, send_alert puts "[LEVEL] Alert" inside "[LEVEL] ..." L319-324, L881; truncation guards cut tags/entities, not an element left open L55-78, L909-912;
 INFO/WARN catch everything L580-584, CRITICAL/ERROR do not.
CRT: L95-96 id second precision + 8 hex; L99-107 eight fields; L109-114 optional subject/content_type/plain_fallback/html_body; L116-128 write.
CRA: tri-state criticality L34-57, policy L86-94, title with account tag L103, from_env None -> INFO line and return, no sentinel for a FAILED critical job L111-114; header L7-8 promises "direct SMTP fallback" which from_env does not supply.
DEL: L45 three words; L96-101 suppressed; L103-114 failed with reached_send False; L119-125; docstring L32-37 "Phase 0 converts two sites only".
MSN: ChannelResult.detail never logged (as_dict L124-135; ERROR line L363-368 only states); pre-pass flag set before the send L227-228, boot flag L246: failed self-test not repeated; abandoned worker goes on L402-408; REJECTED and ATTEMPTED never set;
 header L37-42 deliberately no watchdog, silence uninformative; e-mail first, then Telegram, each up to 5 s L349-350, L159.
AW: state file alert_watcher_smtp_state.json L326, marker L327; backoff 60 s x 2^(n-1) capped 1800 s L362, only authentication failures; data.get("context", {}).get (L192, L253, L400) -> AttributeError for non-object JSON or null context, not caught in run_once
 (L535-544 only read errors; L596/L602; L646/L654); missing SMTP password variable -> ValueError leaves run_once (L582, L295), counters not saved L717-719, exit code 1, systemd restarts up to 5 starts in 300 s then failed; after an authentication failure
 not-yet-finished sends cancelled and counted as timeouts L651-652, L677-696; no pending file -> return before clearing marker/state/counters L511-513; dry run clears marker and state without backoff L711-715, in backoff sends by Telegram and renames L552-553, L701-706;
 digest failure counts for every file L604-614; digest success then OSError in renaming logged as SMTP error L590-603; .failed after 5 attempts L661-666; fallback L698-710; always 0 L720-724; dead branch L764-766; lock L109-137 not atomic, PermissionError of os.kill not caught L102-106;
 logs "No pending sentinels found." each pass; docstring L6-30 still describes a timer, exit 2 and the old subject.
AWU: Type=simple L13, EnvironmentFile L18, ExecStart --loop L24-25, KillSignal=SIGINT L27, TimeoutStopSec=35 L30, Restart=on-failure L32, RestartSec=10 L33, StartLimit L9-10, hardening L39-42, comments L5-8, L19-23, L28-29.

## D. main.py wiring (re-read 24-Dec, 21:44 IST)
L2616-2642 the one direct construction (token by os.environ[...] -> KeyError if unset; all config values passed, email_fallback_config passed L2641). L2648 kill_switch.set_notifier. L2656-2675 config-diff WARN. L264-285 _send_holiday_notification: own POST with
urllib, 5 s, silent on every failure, names the two variables directly (does not read bot_token_env, channels, enabled switch). L288-357 _alert_invalid_strategy_configs: from_env notifier with write_sentinel=False + own sentinel (relative data_store).
L3343-3353 MisSquareoffNotifier: send_email = notifier._send_email_fallback (returns False, does not raise), send_telegram = notifier.send severity INFO if "SELF_TEST" in subject else CRITICAL; L3355 boot self-test in the background; L3357 start_polling; L3376-3378 orchestrator gets
notifier and critical_sink. mis_autosquareoff._emit L1295-1324: log first, F sink L1308-1314, then notifier.send(severity, title, message=...) L1316-1324: `message` is not a parameter of send -> TypeError caught, ERROR line.
Config: MIS cutoff 15:09, offsets 6m/3m (config L59, L90-91) -> check_1 15:03, check_2 15:06; poll 5 s (L361).
_CONFIG_FILES in config_loader L2441-2450; load_all L2457-2516; AlertsConfig L1100-1123; TelegramConfig L978-1003 (whitelist_only, personal_chat_id_env fields); EmailFallbackConfig L952-968; SmtpConfig L884-949; TelegramChannelConfig L971-975.

## E. Extra HISTORICAL places (re-open for exact lines when writing)
ledger_3a_9_5_step1_03aug2026 2.2-2.6; expected_alarms 1, 4 L183-201, 6 L247-260, 7, 8 L389-414, 9-10; alert_stream_fixes_26jul C (L220-229; L240-250) and D; integrity_audit_2026 L2855-3078; CONFIG_GUIDE L441-475, L718-722, L748-750;
monitoring_prevention_checklist L1-40; DEPLOYMENT L70-95, L110-117; audit_05jul2026 L188, L265, L294, L310; MASTER_PENDING_01-Aug-2026 L1662, L1665, L1859. Not read in full: UNPUSHED_LEDGER L2475, v2_design_spec passages, first_day_live_runbook, 03/05 runbooks (grep only).
