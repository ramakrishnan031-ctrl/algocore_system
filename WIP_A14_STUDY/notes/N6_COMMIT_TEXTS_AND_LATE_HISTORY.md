# N6: commit texts on A14's files and legacy texts after 25-Jul-2026 (HISTORICAL; read 24-Dec-2026, masked; no value copied)

## A. Commit texts (author date IST; `git log`, no checkout)
- 0823b75 29-Aug 13:16 config(alerts): alerts.smtp moved to another mail account (three values). Text: the three ALERT_EMAIL_* were ABSENT until then, which is why the e-mail route of the notifier "had been inert"; the
  machine's environment file went from 24 to 27 names "in the same act"; watcher and notifier route were each driven ON THE VM and "both delivered to the new inbox, confirmed received, not in spam"; the canary signs in only.
  STILL OPEN, by its own words: "F grades a channel on exception-vs-none (mis_squareoff_notifier.py _send_bounded), but _send_email_fallback returns False and never raises. F therefore records ACCEPTED_BY_PROVIDER even when
  nothing was sent. ... If the token is ever revoked, F reports green and sends nothing again." -> documented defect of the old system.
  "alert_watcher calls load_all once in main() and takes its password from the systemd EnvironmentFile".
- 22a143f 28-Aug 21:59 F/D-1b: purpose (same-day response), execution independence, two self-tests, "TWO CHANNELS, INDEPENDENTLY ... PARTIAL is not success", "NON-BLOCKING BY CONSTRUCTION", "F has never run in production".
- 58035bf 09-Aug PHASE 0: the contract (1) an action never depends on a notification (2) a failure stays observable; "Fourteen production alert sites do try: notifier.send(...) except Exception: pass"; N9-14 (send_warning) = Phase 4;
  NOT in it: the watcher, twelve swallows, N9-14, "the five stamp-before-send limiters", policy questions. 37336bc PHASE 1: live_feed dead feed, EOD deferred. f62db55 PHASE 2: watcher fallback; an escaping send had killed the loop.
- 2846988 09-Sep: account tag from the accounts file instead of a literal at 15 places; the testing machine announced the production account.
- cc2aeae 03-Sep T1: the text of the SOFT_KILL alert was false on 03-Sep (said positions were managed); new text for MISSING_EXITS.
- ea0e506 10-Sep: main's critical_sink for the evidence recorder called send() without source_module: every call raised a type error, swallowed; repaired by notifier_critical_sink.
- 264dd5b 27-Jul: audit line; before it "send() logged nothing on the success path". afefccb 25-Jul: M-A2 deadline; "~55 more synchronous send sites"; worst case ~26 s. 488e7e3 25-Jul: 30 s -> 8 s; "The deadline discards a delivery ATTEMPT,
  never a warning"; ordering left as it is ("QUEUED OPTION").
- 8a7de23 24-Jun: write_sentinel=False. 1af6124/40a37b2 18-Jun TASK-10: switch "silences ALL alerts (main app AND cron) with no exceptions"; fail-open. c0cf3ee 14-Jul: truncation, 4xx text.
- 34c2993 14-Jul: --loop, heartbeat default off ("for a watchdog"). 2794541 16-Jul: --loop + on-failure; "a real crash-loop trips -> failed/LOUD, not silent hammering"; stop limit 35 s "drains an in-flight SMTP batch".
- 5311fe6 15-Jul: dated log "one file per day, cleaned by log_cleanup after 30 days". c405c30 15-Jul F1: never non-zero for a delivery fault; "a dead SMTP can never blind the operator"; marker cleared on recovery.
- eaa99b6 17-May: digest because a crash loop made 100 e-mails. ffdeffe 16-Jul: unknown criticality -> CRITICAL. 6ee105b 18-Jun: subjects. 75d5e99 18-Jun: cron_alerts, 8 jobs. 3dd72b0 20-Jun: HTML files. 8e884db 30-May: rate limit and the table
  telegram_alerts "for delivery audit" (no writer). 72b4ab0 10-Jun: factories, because 9 scripts built the notifier wrongly.
- 5455ced 03-Sep: MIS times 15:03/15:06/15:09 (before: 15:07/15:10/15:12); the notifier's pre-pass follows the settings.

## B. Legacy texts after 25-Jul
- UNPUSHED_LEDGER.md L1628-1635 (F built), L1637-1650 (mail account moved; both e-mail ways "proven with real sends received in the new inbox"; machine patched by hand before the push).
- docs/audit/HANDOFF_30-Aug-2026_night.md L16-41: Monday 31-Aug = first live day of F; gate F_RECIPIENT_CONFIRMED; "the logs do not record recipient addresses at all, and ... ZERO alerts have reached either address => delivery is unverified in
  BOTH directions"; "A send being accepted proves nothing". CONFLICT with the ledger and with 0823b75 (received). (TN L843 does log the recipient of the notifier's own e-mail route; the watcher's log does not.)
- docs/audit/ROLLBACK_AND_ATTENDANCE_23-Aug-2026.md L591-600 (watcher of the token clears its once-a-day flags while the service is `activating`), L621-640 ("THE CONFIG-HASH ALERT: IT DOES NOT EXIST"): the baseline code sends it (MAIN L2656-2675; A02 V-50).
- docs/audit/HANDOFF_05-Aug-EVENING.md L334-337, L1079-1102: capital drift CRITICAL: 3 in the session and 5 more every 30 minutes after it, all delivered; cause outside A14 (A12/A09).
- docs/audit/eod_email_findings_06aug2026.md L130-160: reconcile_positions ends with 2 for "mismatches found"; HeartbeatTimer makes FAILED of every code that is not 0 -> CRITICAL mail; "the SEVERITY MAPPING is wrong ... Recorded, not fixed";
  same as AD-2 in docs/expected_alarms.md L459.
- docs/audit/gemini_watchman_alerts_21jul2026.md: alerts of the AI watchman held invented numbers; 223 earlier sends failed.
- docs/expected_alarms.md L13-15 (49 alerts on a healthy day), L24-27 (three severity vocabularies, IA-P9-01), L257-260 (WARNING not durable), L340-341 (WARN), L389-414 (who reads alert words), L418-463 (daily CRITICAL; alert debt AD-1, AD-2).
- docs/MASTER_PENDING_30-Jul-2026.md L581 and 01-Aug L1956: second channel: Rama, 30-Jul: "Keep as a placeholder / provision for future use. No implementation now." 01-Aug L1662: alert fatigue, code half not built.
- docs/audit/deploy_done_15jul2026.md L24-41, L63-68; deploy_done_16jul2026.md L88-131, L184-191; morning_verify_16jul2026.md L39-45, L92: watcher and mail account after the repair of 15/16-Jul.
- docs/web_claude/05_deployment/step3_systemd_and_firewall.txt L133-167, L234-248: first unit by hand, started and not enabled.
