# N4: intent sources and past evidence for A14 (facts with places; the comparison belongs to the AUDIT)

## A. Intent sources (pointers)
- docs/locked_decisions.yaml: G8 L146-156 (four tiers; INFO/WARN drop; ERROR to failed_alerts.log; CRITICAL always a sentinel; a separate systemd timer runs alert_watcher every 60 s; rename to
  .delivered). CR1-CR10 L1721-1861. TG1-TG12 L1867-2034. AW1-AW11 L2040-2202.
- docs/web_claude/01_module_instructions/module_24_alerts_trio.txt (483 lines): build instruction of the three first files; the same CR, TG and AW locks (CR5: ".failed renamed by alert_watcher
  after N retries"; TG5: sentinel fails -> SendResult success=False; TG6: 429 once, 0.5 s / 1 s; AW2 "NOT a long-running daemon").
- docs/web_claude/04_post_build_ops/task2b_telegram_whitelist.txt (102): primary channel enabled, secondary placeholder, personal chat stored and "ZERO messages"; whitelist_only = only listed
  channels with enabled = true; a missing variable of an enabled channel = WARNING and skipped.
- docs/v2_design_spec.md: G8 references L220-221, L243, L262-264; Config Honor P2 L73; G2a L77 (every alert on trade activity carries signal_id, trade_id, order_id when applicable);
  start alerts L647-670, L717-739; L513-514 watcher independent of the trading system.
- docs/CONFIG_GUIDE.md: section 7 L441-475 (master switch "total silence", "Honored by every send path"; email_fallback "Emails CRITICAL alerts when Telegram delivery fails"; smtp subject
  "[account] <SEVERITY> - ..."); L718-722 (three levels of authority); L748-750 (silence all: set enabled false and restart; "CRITICAL email sentinels are a separate path").
- docs/monitoring_prevention_checklist.md L7-24: two failure classes; item 3 alert path, item 4 fallback path; L28-35.
- docs/expected_alarms.md: the list of alarms expected on a healthy day; section 6 L247-260 (warning tier not durable), section 8 L389-414 (consumers of alert wording), section 10 L449-463 (alert debt).
- DEPLOYMENT.md L24, L75-95 (unit copied by hand; "Units remain disabled"), L112-117 (.env needed; names ALERT_SMTP_PASSWORD, TELEGRAM_BOT_TOKEN).
- PATHS.md L243 (sentinels and retention; "email is the record"; tests must not use the real folder).

## B. Points where the text of an intent source and the baseline code differ (for the AUDIT; no judgement here)
G8 timer <-> --loop service; CR5 ".tmp never left" <-> a .tmp stays after a failed write; CR10 stdlib only <-> also core.time_authority; TG2 max_retries 2, all values from the config <-> default 3,
from_env uses two environment variables and `enabled`; TG3 never raises <-> only OSError and send errors are caught on the CRITICAL/ERROR path; TG5 success=False after a sentinel failure <-> success =
something delivered; TG6 <-> up to max_retries, fixed 2.0 s; TG8 logrotate; TG11/TG12 imports and fields; AW1/AW2 not a daemon <-> loop; dry run <-> backoff branch sends by Telegram and renames;
AW4 exit 2 on auth error <-> returns 0; AW6 subject and body <-> account tag, compact body without host and pid, HTML part; AW8 fixed log name <-> dated; AW9 code 2; AW10 imports.
Master switch: "ALL alerts ... no exceptions", "no Telegram, no sentinel, no email" (telegram_notifier L245, L282-285, L372-374; cron_alerts L19-21) <-> direct sentinel writers do not pass the switch.

## C. HISTORICAL statements of legacy texts (not runtime proof; the text says so)
- telegram_token_shadow_investigation_03jul2026: main process took the bot token from a systemd drop-in, cron jobs from .env; after a rotation on 02-Jul the drop-in value was refused (401); INFO/WARN
  failures leave no trace. audit_05jul2026 L169: the drop-in was gone on 05-Jul.
- backup_retention_and_telegram_delivery_22jul2026 section B: failed_alerts.log held 278 records, 16-Jun to 22-Jun and one on 02-Jul, 224 ERROR + 54 CRITICAL, all to one channel; 223 of gemini_watchman.
  One channel configured; the secondary a placeholder.
- system_health_audit_15jul2026: mail refused (535), 8 of 8 sentinels of the day undelivered, watcher in an exit-2 restart loop, heartbeats SUCCESS.
- monitoring_hardening_15jul2026 F1: rc 0, Telegram fallback, backoff 60 s x 2^n up to 1800 s, degraded marker; accepted limit: other lasting SMTP errors still use the counter without the
  Telegram fallback (L146-147).
- alertwatcher_loop_fix_16jul2026: --once + Restart=always -> --loop + on-failure; start limit 5 in 300 s; TimeoutStopSec 35; "rc==2 branch vestigial" (L30, L146); watcher_interval 60 s unset in YAML.
- out_of_band_alert_path_verified_25jul2026: ALERT_EMAIL_* absent on the VM, notifier's own e-mail path inert; ALERT_SMTP_PASSWORD set; watcher active since 16-Jul 18:47 with NRestarts=0; two CRITICALs of
  25-Jul delivered to the SMTP server in 30 s and 17 s; 82 .delivered, 0 .flag; poll about 10 s (L49, L61), against the 60 s of the code default; inbox arrival not observed (L88-92).
- critical_alert_stream_audit_25jul2026: 82 delivered CRITICALs classed: 37 one SSH alert, 24 scheduled reports, 5 routine kills, 6 security, 6 control tower, 4 RMS/MANUAL CLOSE.
- alert_stream_fixes_26jul2026: 85 sentinels re-rendered through _build_email: 69 subjects with CRITICAL, 16 without; "transport infers CRITICAL when it is not told" (L257-262); all four RMS/MANUAL CLOSE
  alerts false (own exits) L306-352.
- ma2_ms3_md1_25jul2026: 55 blocking send sites in the live packages; signal alert before order placement; worst case before the fix 26 s; the 8 s budget built; e-mail fallback unreachable.
- queue_items_decidable_25jul2026 L77-130: second channel = same host and same bot token, no cover for a Telegram outage.
- integrity_audit_2026 P9 L2853-3078: 31-Jul 49 alert_send lines, all delivered (INFO 31, WARNING 18); 0 pending / 39 .delivered; last failed_alerts entry 02-Jul; IA-P9-01 (three severity vocabularies),
  IA-P9-02 (alert fatigue), IA-P9-03 (own e-mail fallback inert, ERROR reaches nobody in an outage, CRITICAL inferred when severity is absent); OQ-P9-1..3 open.
- ledger_3a_9_5_step1_03aug2026 section 2: telegram_alerts 0 rows; 31-Jul 49 and 03-Aug 84 alert_send lines, all delivered, 0 sentinels; "the severity dispatcher fails quiet" L369-397 (any other spelling
  lands in the quietest tier; two sites use WARN; the watcher infers CRITICAL); alerts that name a wrong action L313-367.
- expected_alarms: 14:45 warning only with open positions; exit 3/4 alerts are WARNING tier (L183-201).
- PATHS.md L103, L117, L139, L143-147: deployments of 15-, 16- and 18-Jul (F0 to F4, loop unit, missing direction alert).
- missing_direction_alert_done_18jul2026: main's own sender _alert_invalid_strategy_configs, one Telegram (write_sentinel=False) + one sentinel.
- liveness_alarm_17jul2026: canary (5 checks) and liveness probe use the Telegram first, sentinel second pattern.
- Limit: legacy texts also speak about credential values in logs; not examined here (D-07; direction D, points 1 to 8).

## D. Extra detail of the own files, seen on the second reading (line references for the STUDY)
- telegram_notifier.py: L50 request address holds the token; L55-78 truncation; L81-102 fail-open switch reading; L109-153 limiter; L172-180 SendResult; L196-264 constructor (5.0 s, 3, 2.0 s, 20/min,
  8.0 s); L270-311 from_env / from_config; L317-342 send_alert, send_critical, send_info (source_module "script"); L348-396 send; L398-444 audit line; L450-531 CRITICAL; L533-565 ERROR; L567-591 INFO/WARN;
  L597-643 chats, one deadline; L654-758 POST and retry (RequestException without log L714-715; HTTP 200 without reading "ok" L717; 429 L720-736; 5xx L738-743; 4xx log L749-758); L764-791 failed log;
  L797-851 e-mail fallback (15 s; logs the recipient); L858-914 format.
- critical.py: L52-128 write (json.dumps without default L119); L135-147 list; L150-163 read; L166-178 delivered; L181-199 failed (reason written after the rename).
- delivery.py: L39-125 (three words L45; two sites converted in Phase 0, watcher in Phase 2).
- mis_squareoff_notifier.py: L65-70 conditions; L148-187; L209-228 pre-pass window; L230-254 start test; L256-281 polling; L290-310 notify_critical; L339-369 _deliver; L371-412 _send_bounded;
  L416-431 records in memory.
- alert_watcher.py: L109-137 lock; L144-164 counters; L179-225 _build_email (ValueError L200-204); L228-267 digest (host local time L248); L270-306 _send_email (password after connecting L295; ValueError not
  caught; quit() in finally: an error there after a sent mail counts as an SMTP error); L324-363 backoff; L388-436 Telegram fallback; L439-455 degraded marker; L462-480 log; L487-724 run_once (digest: OSError
  while renaming is logged as "SMTP error (digest)" L589-614; single path: OSError of mark_delivered L642 not caught); L701-715 F1; L731-743 heartbeat; L746-773 loop (dead rc==2 branch L764-766);
  L776-835 main; `Optional` used in annotations without an import (annotations not evaluated).
- ops_dashboard/backend/readers/config_reader.py L28-53: returns the snapshot's `system` tree or the YAML, so alerts.telegram_enabled is None in both cases and the page shows "UNKNOWN".
- `on_alert_skew` is passed nowhere in non-test code: the clock's ALERT tier has no alert attached; owners A01 (time_authority) and A04 (probe).
- Settings without a reader: alerts.telegram.whitelist_only, personal_chat_id_env; watcher_heartbeat_path unset (heartbeat off); watcher_interval_sec default 60, not in the YAML.
