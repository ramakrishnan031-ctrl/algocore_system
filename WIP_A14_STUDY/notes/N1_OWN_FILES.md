# N1: A14's own files, read in full on 24-Dec-2026 (working notes, lines at 970aabf3)

TN = alerts/telegram_notifier.py; CRT = alerts/critical.py; DEL = alerts/delivery.py; CRA = alerts/cron_alerts.py; MSN = alerts/mis_squareoff_notifier.py;
AW = scripts/alert_watcher.py; AWU = deploy/systemd/alert-watcher.service; CFL = core/config_loader.py; SYC = config/system_config.yaml.

## TN
- Four tiers by exact word: CRITICAL, ERROR, everything else (INFO, WARN, WARNING, HIGH, "critical" in small letters) goes the INFO/WARN way (L386-393).
- send(): master switch first (L375-382): off = success True, no sentinel, no HTTP, no failed log; audit "suppressed_disabled".
- CRITICAL: paper + suppressed -> sentinel, success True. Else sentinel, then Telegram, failed log if any chat failed, e-mail fallback only if all failed (L522).
- ERROR: Telegram; failed log when a chat failed. INFO/WARN: any exception dropped. CRITICAL and ERROR: only OSError of the sentinel is caught; other errors
  (html.escape of a non-string title, JSON of an odd context in the sentinel: TypeError) leave send(). Then for CRITICAL: a TypeError in the sentinel write = no Telegram either.
- No enabled channel or chat variable unset: delivered [] and failed [] -> success False, no failed log, no e-mail fallback; only the sentinel (CRITICAL) and a warning.
- SendResult.failed_log_written is never set for CRITICAL (L509-531), so the audit line says False although the log was written.
- Retry (L654-758): timeout, 429 and 5xx are retried up to max_retries (3) = 4 attempts; other request errors (connection refused, DNS) end at once, without a log
  line; exhausted retries end without a log line; other 4xx: logged with 500 characters of the body, no retry. Fixed backoff 2.0 s (docstring says 0.5/1 exponential).
- Deadline 8 s for the whole send, shared by the channels: rate wait, HTTP timeout and backoff. Not covered: sentinel write with fsync (before), failed log,
  e-mail fallback (SMTP timeout 15 s per step, L834).
- Rate limiter: sliding window of 60 s, 20 per process AND per notifier object, counts attempts, not messages.
- Format: HTML escape of everything; limit 4096 before sending; cuts body first, then a hard cap. Hard cap can cut inside <b>..</b> only when the title is huge.
- from_env: token and TELEGRAM_CHANNEL_PRIMARY from the environment; only `enabled` from the settings file; defaults of the constructor for the rest (5 s, 3, 2.0, 20,
  8 s), no e-mail fallback, failed log and sentinel folder relative to the current folder. None when one variable is missing. Unknown/unreadable settings -> enabled.
- Audit line `alert_send` (INFO) with outcome delivered/failed/suppressed/suppressed_disabled and the chat identifiers.
- failed_alerts.log holds title, body, context, chat identifiers. E-mail fallback logs the recipient.

## CRT
- write: .tmp, fsync, os.replace. Name critical_alert_<YYYYMMDD_HHMMSS>_<8hex>.flag. No fsync of the folder. json.dumps without a default: a context value that
  JSON cannot hold raises TypeError, not OSError (TN passes context through unchanged; the failed log uses SafeJSONEncoder).
- list_pending: *.flag, by mtime; stat() of a file that vanishes raises.
- mark_delivered/mark_failed: rename; .reason beside .failed. Nothing sends or lists .failed again.

## DEL
- send_alert_recorded: never raises; returns bool(result.success). For a switched-off notifier success is True -> "delivered" in the caller's record, while the
  notifier's own line says suppressed_disabled. Vocabulary "the SAME three words" but _audit_send has a fourth.
- Docstring: Phase 0 converts two sites only; the baseline has more (count in N2).

## CRA
- FAILED + critical or unknown -> CRITICAL; FAILED + not critical -> ERROR; SUCCESS + critical -> INFO; all else silent.
- Header: CRITICAL = sentinel + Telegram + "direct SMTP fallback (FIX-132)": from_env gives no fallback settings, so that third step does not exist here.
- notifier None (variables missing) -> INFO line and return: no sentinel for a FAILED critical job.

## MSN (F)
- Two channels, each in a worker thread for at most 5 s, one after the other: up to 10 s for the caller.
- ACCEPTED_BY_PROVIDER = the function returned without raising. main.py L3346-3350 wires `notifier._send_email_fallback` (returns False on missing credentials or on any
  SMTP error, never raises) and `notifier.send` (returns a SendResult, raises almost never). So a refused or impossible delivery is recorded as ACCEPTED; aggregate
  BOTH_ACCEPTED; F_NOTIFY_DEGRADED can come only from a timeout or an exception. REJECTED and ATTEMPTED are never set. NEW for the AUDIT.
- Telegram send can last 8 s (deadline), F waits 5 s: a slow send is TIMEOUT and goes on in its thread. SMTP timeout 15 s per step.
- The e-mail text of `_send_email_fallback` says "[CRITICAL]" and "CRITICAL ALERT -- Telegram delivery failed" also for a self-test and for a first alert.
- notify_critical -> notifier.send(CRITICAL) -> writes a sentinel too, so a third e-mail route (AW).
- No calendar: boot and pre-pass self-tests run on any day the process runs. Pre-pass window: from CHECK_1 - 2 min to CHECK_1.
- self_tests/incidents are kept in memory only; readers? (N2).

## AW
- run_once never returns 2; the branch in run_loop (L764-766) and AW9's code 2 are dead.
- Lock: exists + pid alive -> exit 0. Not atomic. A stale lock whose pid is now another live process -> exit 0 -> with Restart=on-failure systemd does not restart.
  os.kill of a process of another user raises PermissionError, not caught (L102-106).
- ValueError leaves run_once: missing password variable (resolved_password, CFL L943) in both paths, HTML sentinel without plain text (L202). Comment L290-294 says it is
  categorized as SmtpError. -> process ends with a traceback, code 1.
- `with ThreadPoolExecutor` waits for all threads at its end: the 30 s limit (A.2) does not bound the pass; SMTP timeout 30 s per step (SYC smtp.timeout_sec).
  A send that finishes after the 30 s is counted as a timeout, its .flag stays -> sent again next pass.
- Telegram fallback only after an authentication failure. Network or other SMTP errors: 5 attempts (one per pass, 60 s) -> .failed + .reason, and nothing more.
- else-branch L711-715: "Email healthy": also after a network error; clears the degraded marker and the state.
- Marker is cleared only in a pass that has a pending file (return at L511-513 before it). `since` is rewritten each pass.
- Telegram switched off: from_env gives a notifier with enabled False, send returns success True -> mark_delivered: a file is renamed .delivered although nothing was sent
  (docstring L376-379 says it stays .flag). NEW for the AUDIT.
- dry-run: during a backoff it still sends by Telegram and renames; otherwise it clears the marker and the state.
- Digest when more than 3 are waiting: one line of 160 characters per alert, HTML reports included. All marked delivered together.
- Log: file name with the date of the START of the process; plain formatter: the `extra` fields of TN's and DEL's records are lost ("alert_send" as a bare word).
- Settings read once at the start.

## AWU
- Type=simple, user, EnvironmentFile .env, --loop, KillSignal=SIGINT, TimeoutStopSec=35, Restart=on-failure, RestartSec=10, StartLimit 5 in 300 s.
