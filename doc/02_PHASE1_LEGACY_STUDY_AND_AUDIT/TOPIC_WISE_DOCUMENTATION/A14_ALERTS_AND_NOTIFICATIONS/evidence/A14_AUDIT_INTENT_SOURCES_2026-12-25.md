# A14 evidence: intended-behaviour sources for the A14 AUDIT

**Status:** APPROVED — the intent-sources evidence file of the A14 AUDIT (Document 04, section 4, step 6; D-74, M3), approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against the sources, with the AUDIT, in three separate passes; no independent helper checked it (D-74, D3; AUDIT, section 17.1); passed, with the AUDIT, by ChatGPT's step-7 review (25-Dec-2026).
**Date:** 2026-12-25
**Revision history:** First version, 25-Dec-2026: written by Claude with the AUDIT. Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of the legacy alerts: the severity steps and the ways of sending, the alert files, the record of a send, the alerts about scheduled jobs, the notices of the MIS square-off, the watcher that mails alert files and its service, the settings of all of them, and the words at the places that call them, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A14 subjects.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone and from a plain copy of it without the excluded files, with text searches, scripts that read the files as text, and read-only `git` commands; `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no machine, broker, webhook, mail or messaging service was contacted and no web page was read for this file. Project records: algocore_system `main` at `8c7fcaa09e99034b4bfea082ab860d86d216f700` (written `8c7fcaa0`), read only.
**Related documents:** the A14 STUDY (`A14_STUDY_2026-12-24.md`) and its seven evidence files, cited for what they record, never as intent; `A14_AUDIT_2026-12-25.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the groups. Line numbers are at `970aabf3`. A path that begins with `MSG:` is the message of the commit with that short hash, its lines counted from the title; a path that begins with `NEW:` is a file of algocore_system at `8c7fcaa0`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4). The groups 2.11 to 2.13 also hold passages that tell what was done or seen; they are taken where the question is what was wanted, or what arrived (IC-11), and they prove nothing about the baseline.
- Quoted words stand in the named file at the named lines. A script compared every row with those lines (332 rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out. Three dots in a quotation stand for left-out words.
- The word "alert" also names other things in the legacy texts: the signals that the scanner sends to the trading program, and the price alerts of the broker. Passages about those were not taken. Texts on A14's subject were looked for by the names of A14's files, functions, settings and variables, by "Telegram", "sentinel", "e-mail", "SMTP", "notify", "severity" and the names of the severity steps, and by the numbers of the locked decisions.
- "Cited by" lists the AUDIT records that name the row, the conflicts (IC), the sections of the AUDIT that name it beside its records, and "section 4" where the table of section 4 of this file does; a script filled it. A row without a record says why it has none.
- Short names are those of the AUDIT, section 1.7. Those that only this file uses: LDC `docs/locked_decisions.yaml`; M24 `docs/web_claude/01_module_instructions/module_24_alerts_trio.txt` (the build instruction of the alert files); TWL `docs/web_claude/04_post_build_ops/task2b_telegram_whitelist.txt` (the instruction on the channels); CGU `docs/CONFIG_GUIDE.md`; EXA `docs/expected_alarms.md`; MPC `docs/monitoring_prevention_checklist.md`; V2S `docs/v2_design_spec.md`; SMAP `docs/SYSTEM_MAP.md`; PTH `PATHS.md`; DPL `DEPLOYMENT.md`; SCH `core/schema.sql`; REG `config/cron_registry.yaml`; LVP `scripts/liveness_probe.py`.
- No account label, address, chat identifier or machine path is reproduced: where a cited text contains one, the row leaves it out or says only what the passage is about. Texts that hold or describe credential values were not looked for and are not cited (D-07).

## 2. Sources by group

### 2.1 The locked decisions on alerts in general

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-001 | LDC L147-148 | G8, title and tiers: "Alert fallback (no single point of failure)"; "Four alert tiers (INFO/WARN/ERROR/CRITICAL). INFO/WARN drop on Telegram failure. ERROR writes to failed_alerts.log on Telegram failure. CRITICAL ALWAYS writes a sentinel file" | SV-01, SV-04, DV-06, SV-30, IC-01, IC-03, AUDIT 2.6, AUDIT 3 |
| IS-002 | LDC L148 | G8, the second way: "A separate systemd timer runs scripts/alert_watcher.py every 60s — finds sentinel files and sends email via SMTP independently. Renames flag to .delivered on success" | WT-30, IC-09 |
| IS-003 | LDC L149, L152 | G8, the reason and an alternative that was not taken: "Telegram is single point of failure for alerts. The watcher pattern survives the trading process crashing because it's a separate process"; "Inline email + Telegram in trading process" | DV-10, WT-09, IC-10, AUDIT 3 |
| IS-004 | LDC L82 | G4, clock: "Four-tier skew thresholds: <2s normal; 2-5s warn; 5-30s alert + continue trading; >30s halt" | AUDIT 9.1 |
| IS-005 | LDC L126 | G6, live feed: "Alert if gap > 10 minutes" | no record: the event belongs to A05 |
| IS-006 | LDC L257 | P2: "Every numeric/boolean limit in config MUST have: (a) runtime check that enforces it, (b) Telegram alert when reached or breached, (c) daily report row showing whether it was hit. NO 'namesake' config values" | TE-06, IC-19 |
| IS-007 | LDC L425 | foundation rule: "Every limit in config must be enforced AND alerted AND reported" | TE-06, IC-19 |
| IS-008 | LDC L435 | foundation rule: "Every exception must either be logged with full traceback AND raised, OR explicitly handled with documented recovery. NO bare except, NO try/except/log/continue patterns that swallow errors" | NC-02 |
| IS-009 | LDC L445-446 | foundation rule: "Every log line and report row that involves a trade activity must carry signal_id, trade_id, and order_id (when applicable)"; scope: "all Telegram alerts referencing trades" | TE-01 |
| IS-010 | LDC L466-467 | E2: "SEVERITY: str in {'INFO','WARN','ERROR','CRITICAL'}, aligned with G8 alert tiers"; "alert routing need severity without inspecting the exception type" | SV-01, SV-02, SV-03, IC-01 |
| IS-011 | LDC L2284 | RC8, capital drift: "Send CRITICAL alert via TelegramNotifier (sentinel + Telegram)" | NC-04 |

### 2.2 The locked decisions CR1 to CR10, TG1 to TG12 and AW1 to AW11

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-015 | LDC L1724-1727 | CR1: "alerts/critical.py has a single responsibility: write sentinel files to disk"; "The caller (telegram_notifier) logs separately after catching OSError" | WT-33 |
| IS-016 | LDC L1740-1744 | CR2: "Atomic write (Foundation Rule 3.2): write to .tmp, fsync, rename to .flag"; "JSON content (8 fields): id, ts (ISO IST), title (max 120 chars), body, source_module, context (dict), hostname, pid"; "hostname+pid allow root-cause attribution" | WT-07, WT-33 |
| IS-017 | LDC L1755-1758 | CR3: "Raises OSError on any filesystem failure. Does NOT swallow exceptions"; "The caller must know the write failed so it can log and attempt Telegram as last resort" | WT-33 |
| IS-018 | LDC L1768-1770 | CR4: "If sentinel_dir does not exist at write time, it is created automatically"; "The trading process must not crash on a missing directory during a CRITICAL alert" | WT-33 |
| IS-019 | LDC L1780-1783 | CR5: ".tmp -- transient atomic-write artifact only (never left on disk)"; ".delivered -- renamed by alert_watcher after successful email send"; ".failed -- renamed by alert_watcher after N retries exhausted"; "critical.py is a pure writer. It NEVER reads or modifies existing files" | WT-03, WT-04, DV-35, IC-07 |
| IS-020 | LDC L1796-1799 | CR6: "Returns only *.flag files, sorted by mtime ascending (oldest first)"; "Oldest-first ordering ensures oldest critical alerts are emailed first during a backlog (e.g. after SMTP outage)" | WT-33 |
| IS-021 | LDC L1810-1811 | CR7: "Watcher catches both and marks the sentinel .failed with a reason string" | WT-02, WT-32, IC-18 |
| IS-022 | LDC L1823-1825 | CR8: "Renames .flag to .delivered atomically"; "second call on same path raises — documented expected behavior" | DV-35, WT-33 |
| IS-023 | LDC L1839-1842 | CR9: "Both writes are needed: .failed for file-system state, .reason for operator inspection"; "Operators need to know WHY delivery was abandoned"; "visible without any tooling — just ls and cat" | WT-03, WT-32 |
| IS-024 | LDC L1853-1855 | CR10: "alerts/critical.py imports only Python stdlib"; "sentinel_dir is a parameter, not from config" | WT-33 |
| IS-025 | LDC L1870-1871 | TG1: "One class handles all four alert tiers (INFO/WARN/ERROR/CRITICAL) with tier-specific failure handling per G8" | SV-30, NC-30 |
| IS-026 | LDC L1882-1883 | TG2: "timeout_sec=5.0, max_retries=2, paper_mode=False"; "All values sourced from system_config.yaml (TG12)" | OW-02, IC-05 |
| IS-027 | LDC L1894-1898 | TG3: "SendResult: success (bool), tier (str), delivered_to (list[str]), failed_to (list[str]), sentinel_path (Path/None), failed_log_written (bool)"; "send() never raises (all exceptions caught internally)"; "Caller needs structured result to log/audit. Raising on partial failure would make INFO/WARN callers write complex try/except" | DV-03, DV-08, NC-30 |
| IS-028 | LDC L1907-1910 | TG4: "INFO -> attempt send; drop silently on failure"; "WARN -> attempt send; drop silently on failure"; "ERROR -> attempt send; on failure append JSON-line to failed_alerts.log"; "CRITICAL -> write sentinel FIRST (unconditional), then attempt send" | SV-01, SV-04, DV-06, NC-03, SV-30, SV-31, SV-33, IC-01, IC-03, IC-13, IC-15, AUDIT 3 |
| IS-029 | LDC L1911-1914 | TG4, the reasons: "INFO/WARN failures are expected operational conditions. ERROR failures need an audit trail. CRITICAL failures require guaranteed delivery via watcher"; "Write sentinel for ERROR too (rejected: over-engineering; email for CRITICAL only per G8)" | DV-05, DV-06, AUDIT 2.6 |
| IS-030 | LDC L1923-1927 | TG5: "return SendResult with sentinel_path populated regardless of Telegram outcome"; "If sentinel write raises OSError: log.error(), attempt Telegram anyway, return SendResult success=False. The last-ditch defense is Telegram when sentinel fails"; "Sentinel write first ensures the fallback path (watcher) is armed before attempting the primary path (Telegram)" | SV-04, DV-04, IC-03, AUDIT 3 |
| IS-031 | LDC L1940-1943 | TG6: "HTTP 429: sleep min(Retry-After, 5s), retry once"; "HTTP 5xx or requests.Timeout: retry up to max_retries with backoff 0.5s/1s"; "HTTP 4xx (other than 429): permanent fail, no retry"; "Per-chat tracking: delivered_to and failed_to lists" | OW-03, SV-37, OW-32, OW-33, IC-05 |
| IS-032 | LDC L1954-1957 | TG7: "Subject line: <b>[SEVERITY] title</b>"; "Telegram 4096-char limit: body truncated with '...[truncated]' marker"; "All user-supplied strings HTML-escaped via html.escape()" | TE-02, SV-35 |
| IS-033 | LDC L1969-1973 | TG8: "Fields: ts, severity, title, body, source_module, context, telegram_error, chat_ids_attempted"; "Append-only. No rotation by notifier (operator uses logrotate)"; "JSON-lines format is grep/jq-friendly for operator post-mortems. 8 fields match the SendResult context for full audit trail" | DV-05, SV-33 |
| IS-034 | LDC L1995, L1998 | TG10: "bot_token must be non-empty (after strip()). chat_ids must be non-empty list"; "Fail fast at construction time rather than at first send() call" | NC-35 |
| IS-035 | LDC L2008-2012 | TG11: "alerts.critical (write_critical_sentinel), core.time_authority (now_ist for timestamps). Must NOT import state_store, fund_manager, or broker modules"; "telegram_notifier is called from deep in the order execution path" | TE-31 |
| IS-036 | LDC L2028-2029 | TG12: "Pydantic validation at startup catches misconfigured alert delivery before trading begins. extra=forbid catches typos" | TE-03 |
| IS-037 | LDC L2043-2045, L2051 | AW1: "alert_watcher.py is a separate process, not a thread inside the trading process"; "NOT a daemon. Exits 0 after one processing pass"; "Long-running daemon (rejected: harder to manage, less reliable than timer-based)" | WT-09, WT-30, WT-35, IC-09 |
| IS-038 | LDC L2061-2063 | AW2: "--dry-run: log actions without sending email or renaming files"; "--dry-run enables operator testing of the watcher without triggering real email sends" | no record: the option `--dry-run`: A03 G-02 holds it |
| IS-039 | LDC L2074-2077 | AW3: "On startup: if lock exists and pid is alive -> exit 0 silently (contention)"; "If lock exists and pid is dead -> delete stale lock, proceed"; "Lock released via try/finally on exit (always, even on exception)"; "Prevents two simultaneous watcher invocations from double-sending emails" | WT-10, WT-36, WT-40 |
| IS-040 | LDC L2088-2093 | AW4: "data = read_sentinel(sentinel) # ValueError/OSError -> mark_failed("; "send_email(smtp_cfg, data, log) # SmtpError -> increment counter"; "SmtpAuthError -> exit 2 immediately (no more sends possible)"; "corrupt files waste no retry budget" | WT-02, WT-03, WT-31, WT-32, IC-06, IC-07, IC-18 |
| IS-041 | LDC L2104-2106 | AW5: "Loaded at start, saved at end. Atomic write (tmp+rename)"; "Counter must survive watcher process restart" | WT-34, IC-07 |
| IS-042 | LDC L2117-2120, L2123-2125 | AW6: "<title> [<hostname>:<pid>]"; "Body: plain text with all 8 sentinel fields (id, ts, severity, title, module, hostname, pid, body, context key/value pairs)"; "hostname:pid in subject identifies the source machine during multi-host deployments"; "HTML email body (rejected: adds complexity; plain text is universally readable)" | WT-07, SV-34, IC-04 |
| IS-043 | LDC L2132-2133 | AW7: "smtp.use_tls=True -> SMTP + STARTTLS (port 587 default)"; "smtp.use_tls=False -> SMTP_SSL (port 465 typically)" | WT-37 |
| IS-044 | LDC L2148-2150 | AW8: "INFO for normal operations, ERROR for SMTP failures, CRITICAL for lock issues"; "Log path: alerts.watcher_log_path (default: logs/alert_watcher.log)" | WT-10 |
| IS-045 | LDC L2162-2167 | AW9: "0: success, no sentinels found, or lock contention (normal)"; "1: config error or missing config file"; "2: SmtpAuthError (operator must fix credentials before watcher can deliver)"; "exit 2 means immediate operator action required; exit 1 means deployment issue" | WT-01, WT-09, WT-31, WT-36, IC-06, IC-08 |
| IS-046 | LDC L2179 | AW10: "Must NOT import core.state_store (database may be locked when watcher runs)" | WT-09, WT-35 |
| IS-047 | LDC L2190, L2196 | AW11: "max SMTP retries before .failed"; "Operator can tune max_attempts without code changes" | WT-03, WT-34, IC-07 |

### 2.3 The build instruction and the instruction on the channels

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-050 | M24 L28-30 | CR1: "Write sentinel files for CRITICAL alerts so a separate watcher process can deliver them via email even if the trading process crashes immediately after" | DV-10 |
| IS-051 | M24 L47 | CR2, the fields of the file: "context: dict (severity, exception_type, etc.)"; so the severity was meant to stand inside the context | SV-03, IC-02 |
| IS-052 | M24 L158 | TG3, the words that a call may give: "severity: str, # INFO / WARN / ERROR / CRITICAL" | SV-01, SV-02, IC-01 |
| IS-053 | M24 L174-177 | TG4: "CRITICAL -> ALWAYS write sentinel via critical.py FIRST, THEN attempt send. If send fails, sentinel still ensures email delivery via watcher. Sentinel write is unconditional and independent" | SV-04, SV-30, IC-03 |
| IS-054 | M24 L184-186 | TG5: "If sentinel write itself fails: log .error via logger, attempt telegram anyway, return SendResult success=False. Last-ditch defense" | DV-04 |
| IS-055 | M24 L194-197 | TG6: "On HTTP 429 (rate limit): respect Retry-After header, sleep up to max(5s), retry once"; "Other transient errors (timeout, 5xx): retry up to max_retries with exponential backoff (0.5s, 1s)" | OW-03, OW-32, IC-05 |
| IS-056 | M24 L305-306 | AW2: "Designed for periodic invocation by systemd timer / Task Scheduler — NOT a long-running daemon" | WT-30, IC-09 |
| IS-057 | M24 L310-313 | AW3: "If lock exists and pid alive: exit 0 silently (previous invocation still running, normal)"; "Release lock on exit (always, even on exception)" | WT-40 |
| IS-058 | M24 L321-322, L325-327 | AW4: "except SmtpError: counter[sentinel] += 1"; "else: leave .flag in place for next invocation"; "except (OSError, ValueError): critical.mark_failed(sentinel, corrupt sentinel)" | WT-02, WT-03, WT-32, IC-07, IC-18 |
| IS-059 | M24 L358, L364 | AW8 and AW9: "CRITICAL for stale lock conflicts"; "Used by systemd to alert operator on persistent issues" | WT-10 |
| IS-060 | M24 L421-423 | the test that was to prove the whole chain: "telegram failure + watcher email success: CRITICAL delivered via fallback path (G8 design verified)"; "Re-run watcher: no .flag files left, no double-send" | WT-04, AUDIT 3 |
| IS-061 | M24 L17 | P2 as the instruction names it: "Config Honor Principle (limits get telegram alert at threshold)" | TE-06, IC-19 |
| IS-062 | TWL L5, L9, L12-14 | "Rama wants STRICT control over where Telegram sends messages"; "receives ALL alerts (signals, trades, kills, EOD, etc.)"; the second channel: "System must NOT send here unless explicitly enabled"; the personal chat: "system sends ZERO messages to this ID" | SV-36, section 4 |
| IS-063 | TWL L45, L70 | a channel without its variable: "Skipping {channel.label}: env var not set"; "Missing env var for enabled channel: WARNING logged, skipped" | DV-06, SV-36 |
| IS-064 | TWL L83-85 | "whitelist_only=true means: system ONLY sends to channels listed in config with enabled=true. Any other chat_id in code (typo, debug leftover, etc.) would have no send path" | SV-36 |
| IS-065 | `docs/web_claude/01_module_instructions/module_34_main.txt` L340-342, L345 | MAIN18, the callbacks of the main program, first the halt and then the message: "kill_switch.soft_kill(reason="; "notifier.send(CRITICAL, ...)"; for a left-over order: "Same path — CRITICAL alert + kill_switch.soft_kill" | OW-34 |
| IS-066 | `docs/web_claude/01_module_instructions/module_18_kill_switch.txt` L137 | KS13, not in the kill switch's scope: "Telegram alerts (logger CRITICAL fires alerter elsewhere)" | TE-30, IC-20 |
| IS-067 | `docs/web_claude/01_module_instructions/module_25_order_reconciler.txt` L115-117 | RC6, the policy of the reconciler: "COSMETIC -> log only, no state change, no alert"; "RECOVERABLE -> auto-fix + log WARNING + telegram WARN"; "UNRECOVERABLE -> soft_kill + log CRITICAL + sentinel + telegram CRITICAL" | no record: the reconciler's own policy, A12 |

### 2.4 The notifier's own words (TN)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-070 | TN L5-8 | "Tier-aware failure handling per G8: INFO/WARN drop on failure; ERROR writes to failed_alerts.log; CRITICAL always writes a sentinel file via alerts.critical FIRST, then attempts Telegram send" | SV-30 |
| IS-071 | TN L12-13, L19-20 | the header still names TG2 and TG6: "429: sleep Retry-After (max 5s), retry once. 5xx/timeout: exponential backoff 0.5s/1s, up to max_retries"; "Constructor args: bot_token, chat_ids, failed_alerts_log_path, sentinel_dir, logger, timeout_sec, max_retries, paper_mode" | OW-03, IC-05 |
| IS-072 | TN L60-62 | M-A1: "a naive slice left an entity or tag half-open"; "a long CRITICAL alert (kill-switch / naked position / SYSTEM_OVERSELL) would be silently lost. Back off the cut to the last safe boundary" | SV-35 |
| IS-073 | TN L85-87 | "cron scripts honor the master switch. FAIL-OPEN: any error (missing file, parse error, missing key) returns True — better to alert than to silently skip alerts" | no record: A02 K-16 holds it |
| IS-074 | TN L123-126 | the limiter: "an alert storm must not pin the CALLER's thread, and these callers are live paths (signal_processor emits its INTRADAY SIGNAL alert before placing the order, with capital already reserved)" | OW-31 |
| IS-075 | TN L217-218, L222 | "Accepts either chat_ids (direct IDs, legacy) or channels (env-var-based whitelist)"; "The personal_chat_id is never a send target" | SV-36 |
| IS-076 | TN L249-251 | M-A2: "ONE wall-clock budget for a whole send() — shared across every enabled channel, and covering the rate-limit wait, the HTTP timeouts and the backoff sleeps" | OW-02, IC-12 |
| IS-077 | TN L279-280, L284-286 | the factory: "Reads TELEGRAM_BOT_TOKEN and TELEGRAM_CHANNEL_PRIMARY. Returns None if either is missing (cron scripts use this pattern)"; "the master switch therefore silences ALL alerts (main app AND cron) with no exceptions"; "Fail-open: if the config is missing/unreadable, default to enabled=True" | SV-04, IC-03 |
| IS-078 | TN L318 | the shortcuts: "Convenience: send a simple text alert at the given severity" | TE-02 |
| IS-079 | TN L361-363 | "INFO/WARN -> attempt send; drop silently on failure"; "ERROR -> attempt send; write failed_alerts.log on failure"; "CRITICAL -> write sentinel FIRST, then attempt send (TG5)" | SV-30 |
| IS-080 | TN L365-370 | write_sentinel: "Default True keeps the TG5 behaviour every alerting caller relies on (sentinel -> alert_watcher email). Pass False when the CALLER owns the email backup itself"; "so no raw text can leak into the inbox as a malformed email" | SV-32 |
| IS-081 | TN L373-374 | the switch: "when disabled the notifier is a silent no-op — no sentinel, no HTTP, no failed-alerts log. Applies equally to paper and live (shared config)" | SV-04, DV-02, IC-03 |
| IS-082 | TN L392 | the third way: "INFO or WARN: attempt, drop on failure (TG4)" | SV-30, IC-02 |
| IS-083 | TN L402, L407-408 | the audit line: "Before this, the alert stream could not be audited at all below CRITICAL"; "there was no way to tell locally whether each produced a message" | DV-07, TE-02, TE-10 |
| IS-084 | TN L410-411, L415, L418 | the audit line: "THE OUTCOME FIELD IS THE POINT, NOT THE SEND. we tried and it arrived are different facts, and only the first was ever knowable"; "THIS IS A LOG, NOT AN ALERT"; "AND IT MUST NEVER BREAK A SEND" | DV-02, DV-07, TE-05, DV-30 |
| IS-085 | TN L460-464 | "write_sentinel=False suppresses BOTH the unconditional sentinel AND the Telegram-failure email fallback — used when the caller owns its own email backup"; "Telegram delivery and the failed-alerts log are unchanged" | SV-32 |
| IS-086 | TN L501, L507 | "Last-ditch: log error, still try Telegram (TG5)"; "write fallback log for CRITICAL Telegram failures too" | DV-08, SV-33, IC-15 |
| IS-087 | TN L519-521 | "if Telegram failed for ALL channels, try email fallback"; "so a second email here would dupe" | SV-37, AUDIT 10.1 |
| IS-088 | TN L575, L583 | "INFO/WARN: attempt send; drop silently on failure (TG4)"; "Drop silently on any unexpected error for INFO/WARN" | DV-03, SV-31, IC-13 |
| IS-089 | TN L610-611 | "the budget is per SEND, not per chat — three enabled channels against a hung endpoint must still return in one deadline, not three" | OW-31 |
| IS-090 | TN L660-661 | FIX-131: "rate limiter applied before each attempt; configurable backoff (retry_backoff_seconds) replaces hardcoded 0.5/1.0s ladder" | OW-32, IC-05 |
| IS-091 | TN L664-668 | M-A2: "It bounds ALL THREE blocking parts — the rate-limit wait, the HTTP timeout and the backoff sleeps — because the caller is a live thread. Giving up costs no alert: CRITICAL has already written its sentinel (TG5, _handle_critical step 1) and ERROR falls through to failed_alerts.log" | OW-31, IC-13 |
| IS-092 | TN L721 | "Rate limited: respect Retry-After, retry (TG6 / FIX-097)" | OW-03, OW-33, IC-05 |
| IS-093 | TN L745-748 | "4xx (other than 429): permanent failure (TG6). M-A1: LOG the response body"; "that would otherwise drop a CRITICAL alert with no trace" | DV-05 |
| IS-094 | TN L774, L787 | "Append a JSON-line to failed_alerts.log (TG8). Returns True on success"; "SafeJSONEncoder prevents serialization failures" | SV-33 |
| IS-095 | TN L800, L817 | "Send email via SMTP when Telegram fails for CRITICAL alerts"; the text of that mail: "CRITICAL ALERT -- Telegram delivery failed" | IC-10 |
| IS-096 | TN L866-868, L893 | "Build an HTML-formatted Telegram message (TG7). Truncates to 4096 chars if needed"; "Truncate body to fit within limit (TG7)" | SV-35 |
| IS-097 | TN L162 | "One Telegram channel entry. chat_id resolved from env at send time" | SV-36 |

### 2.5 The alert file and the record of a call (CRT, DEL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-100 | CRT L5-7 | "Write sentinel files for CRITICAL alerts so a separate watcher process can deliver them via email even if the trading process crashes immediately after" | WT-33, AUDIT 3 |
| IS-101 | CRT L20-22, L30 | "Lifecycle: .flag -> .delivered (watcher success) .failed (watcher gives up)"; "critical.py is pure writer; never reads/modifies existing files"; "Imports: stdlib and core.time_authority" | WT-33 |
| IS-102 | CRT L67-68 | "The file is written to a .tmp path, fsynced, then renamed to .flag so a crash mid-write leaves no corrupt sentinel (Foundation Rule 3.2)" | WT-33 |
| IS-103 | CRT L76, L79-82 | "Optional verbatim email subject"; "When text/html the watcher sends multipart/alternative"; "REQUIRED when content_type=text/html — the plain-text mirror for clients that block HTML (fail-fast in watcher)" | WT-02, SV-34, IC-18 |
| IS-104 | CRT L89 | "OSError: on any filesystem failure. Caller must handle (CR3)" | WT-33 |
| IS-105 | CRT L137-139 | "Return all *.flag files in sentinel_dir, sorted by mtime ascending (CR6)"; ".delivered, .failed, and .tmp files are excluded" | WT-33 |
| IS-106 | CRT L185-186 | "The .reason file receives the plain-text reason string so operators can inspect why delivery was abandoned" | WT-32 |
| IS-107 | DEL L5-6 | "A trading safety action must NEVER depend on a notification succeeding"; "A notification failure must ALWAYS remain observable" | DV-07, NC-02, NC-04, JN-01, OW-30, IC-14, AUDIT 3 |
| IS-108 | DEL L15-16 | "THIS MODULE DOES NOT REMOVE THE SWALLOW. The swallow is what protects the action"; "It makes the swallow RECORD before it passes" | DV-31 |
| IS-109 | DEL L20, L23 | "it can only witness a send that was ATTEMPTED"; "the record has to sit one level up, in the caller" | DV-31 |
| IS-110 | DEL L25-27 | "THE RECORD IS A LOG, NEVER AN ALERT. Raising an alert about a failed alert, on the channel that just failed, is circular"; "logs/system_<date>.log is where it lands" | DV-07, TE-05, TE-06, DV-32, IC-19 |
| IS-111 | DEL L32-35 | "PHASE 0 CONVERTS TWO SITES ONLY"; "The other twelve swallows, the four unguarded sites, N9-14 and all five stamp-before-send limiters are DELIBERATELY untouched" | NC-01, NC-02, NC-03 |
| IS-112 | DEL L43-44 | "The SAME three words TelegramNotifier._audit_send already writes. A second vocabulary would split one trail into two and make the whole thing unqueryable" | DV-02 |
| IS-113 | DEL L48-49 | "a grep alert_send finds BOTH, and the suffix says which side of the boundary wrote it" | DV-31 |
| IS-114 | DEL L84-87 | "Send an alert, NEVER raise, and ALWAYS leave a machine-readable record"; "Callers on a safety path are expected to IGNORE the return value" | DV-07, TE-10, DV-31, NC-31 |
| IS-115 | DEL L92-94 | the words: "delivered — send() returned and reported success"; "failed — send() returned failure, OR did not return at all"; "suppressed — there was no notifier to call" | DV-31 |
| IS-116 | DEL L11-13, L35-36 | on the calls that an earlier look had found: "has been calling a method that DOES NOT EXIST since it was written"; "nothing anywhere records that an alert was meant to be sent"; why the rest was left: "turning several never-fired alerts on at once produces a wall of first-ever alerts on a trading day" | NC-01 |
| IS-117 | CRT L71-73 | the two arguments that name the event and its source: "Short alert title. Truncated to 120 chars (CR2)"; "Module that raised the alert" | TE-02 |

### 2.6 The job alerts and the MIS square-off notices (CRA, MSN)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-120 | CRA L4-8 | "Maps a job's heartbeat outcome to a TelegramNotifier severity and sends it; the existing tiered delivery then does the rest"; "writes a sentinel FIRST (alert_watcher emails it) + Telegram + direct SMTP fallback (FIX-132). This IS the Telegram->Email fallback" | IC-10 |
| IS-121 | CRA L13-17 | the policy: "FAILED + critical job -> CRITICAL (escalates to email)"; "FAILED + non-critical -> ERROR"; "SUCCESS + critical job -> INFO (confirmation)"; "SUCCESS + non-critical -> silent (noise reduction)"; "SKIPPED / PARTIAL -> silent" | JN-30 |
| IS-122 | CRA L20-21 | "OFF means fully silent (no Telegram, no sentinel, no email), by design (TASK-10)" | SV-04, DV-02, IC-03 |
| IS-123 | CRA L40-43 | "I don't know is not no"; "only CRITICAL carries the email fallback — so the one alert that most needed to escalate lost its escalation, silently, precisely when the config was broken" | JN-01, JN-31 |
| IS-124 | CRA L79-83 | "A failed job we cannot classify must keep the email fallback; under-alerting on a real failure is the expensive mistake, an extra CRITICAL is merely noise"; "Escalating the unknown here would ping on EVERY successful job while the registry is broken" | JN-31 |
| IS-125 | CRA L71 | "Send a per-job alert per the Cron Officer policy. Never raises" | JN-30 |
| IS-126 | MSN L7-9 | "The orchestrator emits CRITICAL on DEADLINE_BREACH, MIS_REMAINS, CANCEL_FAILED and BROKER_STATE_UNAVAILABLE. If those are log-only when the unit first executes live, nobody learns until someone next looks" | JN-06 |
| IS-127 | MSN L12-16 | "F buys a SAME-DAY response instead of an unbounded one. That is the whole claim"; "F CANNOT guarantee human attention, cannot infer receipt from provider acceptance, covers nothing BETWEEN self-tests, does nothing if the host is dead" | JN-10, JN-36, AUDIT 3 |
| IS-128 | MSN L20-22 | "F derives its pre-pass trigger from the SAME config as the orchestrator, on its OWN timer. It never rides the orchestrator's scheduler, never reads orchestrator-owned state, and never imports orders.mis_autosquareoff" | JN-32 |
| IS-129 | MSN L30-31 | "BOOT (~08:15) proves the transport was wired and working at startup"; "PRE_PASS (CHECK_1 - 2min, ~15:05) proves it near the moment it matters" | DV-01 |
| IS-130 | MSN L38-42 | "The self-tests are POSITIVE SIGNALS ONLY. Their absence is NOT evidence of health and NOT evidence of failure -- it is uninformative. Silence must never be interpreted as an all-clear"; "There is deliberately no watchdog, no dead-man's switch, no heartbeat and no third channel" | JN-04, JN-36, AUDIT 10.1 |
| IS-131 | MSN L63 | the list of conditions: "The orchestrator states F exists to carry" | AUDIT 11.1 |
| IS-132 | MSN L74-76 | "ACCEPTED_BY_PROVIDER is the strongest thing a transport can tell us -- it is NOT delivery to a human, and must never be renamed as if it were" | DV-01, DV-10, DV-33, AUDIT 3 |
| IS-133 | MSN L111, L114 | "One notification attempt, start to finish, under ONE correlation id"; "Log adjacency is not identity" | JN-03 |
| IS-134 | MSN L141-145 | "The shipped TelegramNotifier sends email only as a FALLBACK when telegram fails for every chat"; "That is not two independent channels, so F drives both itself and records two independent results" | JN-02, AUDIT 10.1 |
| IS-135 | MSN L182 | "Timestamped EVENTS, never a notification_healthy = True latch" | JN-36 |
| IS-136 | MSN L216, L219-221 | "A WINDOW, not a threshold"; "a line Rama learns to ignore is worse than no line at all. Fire only inside the lead window, before CHECK_1 itself" | JN-02, JN-07, JN-33 |
| IS-137 | MSN L233, L237-241 | "Once per ACTUAL boot"; "two bounded sends are up to 2 x send_timeout_sec, and the BOOT PATH MUST NOT WAIT FOR A TRANSPORT"; "notification must never block the trading path"; "The result is still recorded and readable via self_tests()" | OW-01, OW-04, JN-04, OW-36, JN-34, IC-14 |
| IS-138 | MSN L295-297 | "A delivery failure is recorded as a delivery failure; the underlying CRITICAL stands untouched"; "F is an observability mechanism, not the source of truth" | DV-01, JN-35 |
| IS-139 | MSN L347-348, L360 | "One channel's failure must not erase the other's evidence, and must not stop it being attempted"; "Attempt AND result, never collapsed into sent = yes" | DV-01, JN-04, DV-34 |
| IS-140 | MSN L376-380 | "The orchestrator's PASS 2 has a ~2s measured-bound execution against a 120s budget. A blocking SMTP retry or telegram timeout here could BY ITSELF push the pass past the 15:12 cutoff"; "the caller is never held beyond it" | OW-04 |
| IS-141 | MSN L425-426 | "A timestamped event, never a health latch. Callers read WHEN it happened and decide for themselves whether that is recent enough to mean anything" | JN-04 |
| IS-142 | MSN L318, L327-328 | the text of the self-test before the pass: "alerting live"; the reason for INFO: "INFO and unmistakably distinct from the four CRITICAL conditions: a line Rama learns to ignore would be worse than nothing" | JN-02 |

### 2.7 The watcher and its service (AW, AWU)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-145 | AW L6-9 | "Standalone CLI script invoked by systemd timer (or Windows Task Scheduler) every N seconds"; "Survives trading process crash (runs as a separate process)" | WT-09, WT-35, IC-09 |
| IS-146 | AW L12, L19, L22, L26 | the header repeats AW1 to AW11: "Periodic invocation (not daemon)"; "SmtpError -> increment counter; mark_failed at max_attempts"; "Subject [<SEV>] <title> [<host>:<pid>]"; "2=SMTP auth failure" | SV-34, WT-34, IC-04, IC-06, IC-09 |
| IS-147 | AW L45-49 | "hard wall-time bound on a single SMTP batch. Stuck tasks past this deadline are cancelled best-effort and treated as recoverable timeouts (counter increment, retry next pass)"; "production value caps a watcher pass so a Gmail rate-limit window cannot stall the next pass" | WT-05 |
| IS-148 | AW L73-74 | "Surfaced in every alert subject so the recipient can identify the account at a glance" | SV-34, IC-04 |
| IS-149 | AW L186-187, L198-199 | "Plain text by default. When content_type == text/html the sentinel carries an HTML body + a required plain_fallback"; "HTML without a plain mirror is rejected loudly so a render bug can't ship an unreadable email" | WT-02, SV-34, IC-04, IC-18 |
| IS-150 | AW L234 | FIX-095: "Build a digest email for multiple alerts" | WT-42 |
| IS-151 | AW L292-294 | "Resolution can raise ValueError if the env var is unset; the outer except clauses categorize that as SmtpError so the watcher exits with the expected code path rather than crashing" | WT-01, IC-08 |
| IS-152 | AW L315-318 | F1: "Now a DELIVERY failure keeps the watcher alive (it never exits non-zero for a delivery fault), routes each stuck sentinel to the proven direct- Telegram channel (CLASS 2 closed), backs off the dead SMTP (no per-pass spam), and publishes a machine-visible delivery degraded marker the canary/Officer can see" | SV-01, WT-04, WT-07, DV-35, WT-31, IC-06 |
| IS-153 | AW L321-323 | "Skip re-hitting a dead SMTP for a growing window (base × 2^(n-1), capped) after consecutive auth failures"; "new sentinels route straight to Telegram during the window" | WT-31 |
| IS-154 | AW L378-379 | "None if telegram is unconfigured/disabled → the caller leaves the sentinel .flag for the next pass (never silently drops it)" | DV-02, WT-39, IC-03 |
| IS-155 | AW L413-414, L417-418 | what an error on the way by Telegram used to cost: "a Telegram fault killed the long-lived --loop watcher and exited non-zero, RE-CREATING the 10s systemd crash-loop"; "one raising sentinel used to abort every remaining sentinel in the pass. Each is now attempted independently" | WT-02, WT-39, IC-18 |
| IS-156 | AW L441-442 | the marker: "Publish a machine-visible 'email delivery degraded' marker (read by the monitoring canary + the Cron Officer). Presence = email delivery is down; content = reason + counts" | AUDIT 11.4 |
| IS-157 | AW L465-466, L471 | the log: "one file per day, cleaned by the log_cleanup cron"; "a long-lived --loop would roll on restart" | AUDIT 11.4 |
| IS-158 | AW L495 | "Returns 0 on success, 2 on SmtpAuthError" | IC-06 |
| IS-159 | AW L528-530 | "File renames and counter updates run on the caller thread after each future completes to keep the attempt counter JSON single-writer" | WT-34 |
| IS-160 | AW L625-632 | A.2: "bound the wall time spent waiting on futures"; "a stuck SMTP connection (Gmail rate-limit, network blackhole) would hang the worker thread until the smtplib timeout fires (often default 60s+) and block the watcher's next pass"; "treated as recoverable SmtpError-equivalent (counter increments; sentinel stays .flag for next pass)" | WT-05 |
| IS-161 | AW L675-676 | "but we stop waiting on it and the watcher pass proceeds. Treat as recoverable so the retry ladder applies" | WT-05 |
| IS-162 | AW L698-700 | "a dead SMTP must never blind the operator (CLASS 2). Deliver anything email could not send this pass via the proven direct-Telegram channel" | WT-03, WT-07, IC-07, IC-17 |
| IS-163 | AW L712 | "Email healthy this pass (or nothing to send) — clear any degraded state" | no record: A03 G-03 holds it |
| IS-164 | AW L721-722 | "a DELIVERY failure is NOT a crash — never return non-zero for a delivery/auth fault (the cause of the 10s systemd crash-loop). main() still returns 1 on config error" | WT-01, WT-09, WT-36, IC-06, IC-08 |
| IS-165 | AW L732-734 | P5: "stamp a liveness heartbeat (IST ISO timestamp) after each --loop pass so a watchdog can detect a hung/dead loop"; "the alert path must not die because the heartbeat file is unwritable" | WT-41 |
| IS-166 | AW L758-760 | "A SmtpAuthError (run_once -> 2) is a persistent config fault: stop the loop and return 2 so systemd/the operator sees it (never spin silently on a broken alert path)" | IC-06 |
| IS-167 | AW L788 | "Log actions without sending email or renaming files" | no record: the option `--dry-run`: A03 G-02 holds it |
| IS-168 | AWU L5-8 | "long-lived --loop daemon (was --once + Restart=always"; ">5 failed starts in 300s trips the limiter and the unit enters failed (LOUD, surfaced by the monitoring canary) instead of looping silently" | WT-08, WT-14, WT-30, WT-38, IC-09 |
| IS-169 | AWU L20-23 | "a single-instance pidfile lock held for the whole lifetime. Delivery/auth faults never exit non-zero"; "so Restart=on-failure fires only on a real crash (e.g. config error at startup), NOT on a dead SMTP credential" | WT-01, WT-14, WT-38, WT-40, IC-06, IC-08 |
| IS-170 | AWU L28-29 | "let a worst-case in-flight SMTP batch drain on stop before systemd SIGKILLs, so systemctl stop/restart is clean even mid-send" | WT-05 |

### 2.8 Settings, their texts and the settings models

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-175 | SYC L387; CFL L980 | the switch: "TASK-10: master ON/OFF switch. Set false to suppress ALL Telegram alerts (silent)"; "False = suppress ALL Telegram alerts (silent)" | SV-04, IC-03 |
| IS-176 | SYC L390-392 | "retry attempts per channel"; "seconds between retries"; "max Telegram messages/minute" | OW-03, IC-05 |
| IS-177 | SYC L393-396 | the limit of one send: "hard wall-clock cap on ONE send(), shared across channels. Alert sends are synchronous on live threads (signal_processor emits before order placement), so a hung endpoint must not hold them" | OW-02, OW-10, IC-12 |
| IS-178 | SYC L400-402 | why the limit is 8 seconds: "a stall the ORDER PATH cannot afford (the alert fires BEFORE placement, capital already reserved, the FIX-067/M-S1 re-anchored price going stale)" | OW-10 |
| IS-179 | SYC L404-412 | "TWO delivery attempts on a hung endpoint"; "the deadline discards a delivery ATTEMPT, never a warning"; "this budget is SHARED across channels, so channel 2 would get little or none - decide the two together" | IC-13 |
| IS-180 | SYC L424; CFL L953 | the notifier's e-mail route: "email when Telegram fails for CRITICAL"; "email fallback when Telegram fails for CRITICAL alerts" | JN-02, IC-10 |
| IS-181 | SYC L425-427 | "THIS PATH IS INERT IN PRODUCTION"; "The three env vars named below are ABSENT from the VM .env (absent, not empty)" | DV-01, IC-10 |
| IS-182 | SYC L430-433 | "THE OUT-OF-BAND PATH THAT ACTUALLY DELIVERS IS alert_watcher"; "It is a live systemd service and has delivered 82 CRITICALs; verified end-to-end 25-Jul" | DV-10 |
| IS-183 | SYC L435-438 | "the honest statement of INTENT (this fallback is wanted)"; "removing the only runtime evidence that the path is dead. Silently-disabled is worse than loudly-inert" | IC-10 |
| IS-184 | SYC L453-454; CFL L894-896, L925, L936-938 | the watcher's mail sign-in: "password is read from the env var named here at alert_watcher boot"; "name of env var holding the SMTP password. Resolved at boot via SmtpConfig.resolved_password()"; "Raises ValueError when password_env is set but the env var is unset/empty (fail-fast at alert_watcher boot rather than at first send)"; "at least one password source must be set" | WT-01, TE-03, IC-08 |
| IS-185 | SYC L383 | "send digest email when pending flags > this count" | WT-42 |
| IS-186 | CFL L975, L984-985 | the list of chats: "only channels with enabled=True receive messages"; "reserved for v2.1 bot commands; zero sends"; "if True, only listed+enabled channels receive msgs" | SV-36 |
| IS-187 | CFL L990-992 | "Sends are synchronous on live threads, so this is what stops a hung Telegram endpoint from holding an order/kill/signal path" | OW-02, IC-12 |
| IS-188 | CFL L1102-1104, L1109 | "path for ERROR-tier fallback log"; "max SMTP retry attempts before .failed"; "liveness heartbeat file written each --loop pass" | SV-33, WT-34, IC-07, IC-15 |
| IS-189 | CFL L1110, L1113 | "monitoring-canary respawn-guard thresholds"; "restarts/hr above which that jump is a respawn loop" | WT-08 |
| IS-190 | CFL L216-217 | the two warning steps of the clock check: "G4 tier: log warning only"; "G4 tier: Telegram alert, continue trading" | AUDIT 9.1 |
| IS-191 | SYC L3-4 | the head of the settings file: "Every numeric and boolean limit here has a corresponding runtime check, Telegram alert, and daily report row (P2)" | TE-06, IC-19 |

### 2.9 Words at the calls

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-194 | `scripts/reconcile_positions.py` L384-385; `ops/control_tower/runner.py` L48-49 | no notifier because a variable is missing, two readings: "from_env() returns None if the token/chat env vars are missing — log a WARNING but do not crash (run-without-alerts)"; "Returns None when tokens are absent (e.g. a PC run) -> the reporter silently skips the push" | JN-01 |
| IS-195 | MAIN L220 | "Env-var names that MUST be set before startup, in BOTH paper and live" | TE-03 |
| IS-196 | MAIN L265-267 | "Best-effort Telegram notification for holiday/weekend shutdown. Uses direct HTTP POST before logger setup. Silent on failure" | AUDIT 5.1 |
| IS-197 | MAIN L328-329, L344 | the startup alert: "write_sentinel=False because we write the one email sentinel ourselves below (avoids a duplicate email)"; "Guarantees an inbox record even if Telegram is unset" | SV-32, AUDIT 10.1 |
| IS-198 | MAIN L765-768 | the daily loss limit: "Correct sequence: 1. Telegram alert: DAILY LOSS LIMIT HIT 2. Fire EodSquareoff.fire_now() — cancels pending entries + market-closes all positions 3. Trigger SOFT_KILL (not HARD_KILL — positions are being closed)" | OW-01, IC-14 |
| IS-199 | `signals/signal_processor.py` L1370 | "Telegram alert: INTRADAY SIGNAL (fires before order placement)" | OW-01, IC-14 |
| IS-200 | OPL L4406-4408, L4418-4420 | the steps after a failed placement: "Each step is best-effort with its own try/except. Cancellation is first because once we've decided to roll back, leaving live orders at the broker is the worst outcome"; "sends Telegram WARNING when an order is rejected (suppress_alert=True from paths that already send a more specific alert, e.g. slippage guard which carries trigger/LTP context)" | OW-01, IC-14 |
| IS-201 | OPL L1898, L1974 | "Telegram alert for partial fill"; "Telegram alert for broker-side rejection of placed order" | no record: it names two events; the owner's records are A10 AL-04 and A10 AL-14 |
| IS-202 | OPL L4003-4005 | "The emergency market exit is ALREADY PLACED by the time this runs, so a notification failure cannot cost the exit -- but it CAN cost Rama's only notice that an SL died and a market order replaced it" | OW-35, IC-14 |
| IS-203 | KSW L604-607, L629 | the trading halt: "severity CRITICAL (was WARN) so a trading halt reaches the operator via the notifier's CRITICAL email-fallback path even when Telegram is down"; "WARN drops silently on a send failure with no fallback"; "It does NOT go quiet: the alert still SENDS and still names the reason" | SV-31 |
| IS-204 | KSW L1396-1399 | positions left overnight: "Policy is FLATTEN + CRITICAL — never soften, never silently spare"; "Best-effort: alerting must never break the flatten itself" | OW-30 |
| IS-205 | KSW L1442-1445 | "so it must reach the operator, not just the log"; "only a CRITICAL leaves a durable trace, so a bare _log.critical would not be enough" | JN-06, TE-30, IC-20 |
| IS-206 | KSW L1481-1482, L1501-1502, L1505-1507 | an exit that failed: "with a per-trade 5-min dedup so we do not spam the channel every retry cycle"; "the dedup stamp above still fires BEFORE delivery is known -- one of the five stamp-before-send limiters, and that is PHASE 5's, not this card's"; "the failure now leaves a machine-readable record instead of vanishing (INVARIANT 2)" | NC-03 |
| IS-207 | `broker/token_monitor.py` L196 | "Fire expiry sequence once per episode (re-armed on a later valid check)" | NC-03 |
| IS-208 | `orders/cnc_gtt_monitor.py` L305, L348, L617 | "WARN about an unadoptable orphan GTT ONCE per gtt_id per process"; "forensic-log FIRST, then delete (Step 5 ordering)"; "Re-protect the REMAINING qty + CRITICAL. Do NOT close the trade" | NC-03 |
| IS-209 | ORR L839-840, L1847, L2139-2143 | the reconciler. An entry that was taken over gets its stop "in this SAME cycle rather than sitting naked for a full poll interval"; a position without a stop that has no local trade "must never be silent"; a cover position that cannot be closed: "the operator gets ~3 CRITICALs, not an unbounded stream"; "does re-fire unbounded" | NC-03, AUDIT 8.1, AUDIT 9.1 |
| IS-210 | `scripts/copy_gate.py` L271, L275-277, L280 | "Best-effort Telegram + EMAIL FALLBACK for every copy audit alert. Never raises"; "for ANY tier we write our own sentinel (-> alert-watcher email) when Telegram did NOT deliver (notifier missing/ unconfigured, disabled, or the send failed)"; "keeps the email subject correctly labelled (INFO/WARNING), not CRITICAL" | SV-03, SV-04, IC-03 |
| IS-211 | `scripts/security_monitor.py` L1210-1212 | "Only write our OWN when that did not happen — notifier missing, Telegram disabled via the master switch, or send() raised — so every CRITICAL produces EXACTLY ONE sentinel -> one email" | SV-04, AUDIT 10.1, IC-03 |
| IS-212 | `scripts/cron_watchdog.py` L5-9 | "NOT cron — so it cannot fail the same way as the cron jobs it watches"; "it writes a CRITICAL sentinel which the alert-watcher emails (a path independent of cron)" | NC-32 |
| IS-213 | `scripts/approve_ssh_keys.py` L58 | "Best-effort Telegram (WARNING — not a CRITICAL sentinel/email)" | no record: A17 SE-05 and A17 SE-06 hold it |
| IS-214 | `scripts/eod_broker_reconcile.py` L410 | "Alert: CRITICAL when authoritative + not clean; else INFO (shadow / clean)" | no record: the owner's rule for its report, A12 |
| IS-215 | `scripts/forward_shadow_record.py` L270-271 | "A research crash MUST alert (Telegram sentinel) so a silently-dead recorder is caught, and NEVER affect trading" | NC-32 |
| IS-216 | HBT L73-74 | "the FUNCTIONAL outcome (did the artifact/delivery actually succeed), recorded independently of status" | AUDIT 10.1 |
| IS-217 | HBT L110-111, L171 | "pass alert=True to also send a per-job alert on exit (FAILED always; SUCCESS only for jobs marked critical in the registry)"; "alerting must never affect the job's exit" | JN-01, JN-10, OW-30, JN-30 |
| IS-218 | `core/evidence_contract.py` L342-345, L350-351 | "source_module is a REQUIRED positional parameter"; "every call raised TypeError -- which the recorder swallows by design"; "CRITICAL writes the sentinel FIRST (TG5), so alert_watcher still emails it when Telegram is down" | NC-02, NC-33 |
| IS-219 | `capital/strategy_governor.py` L176-181 | "a single-strategy daily-loss pause is a protective action working as designed"; "matching the convention (kill_switch HALT = CRITICAL; degraded-but-operating = WARNING)"; "Without this REQUIRED arg the call raised TypeError every trip and the circuit-breaker alert was silently lost" | NC-02, NC-34, IC-01 |
| IS-220 | `data/live_feed.py` L484, L489-490, L493 | "FIX-134: CRITICAL Telegram alert"; "A notification failure therefore cannot skip, delay or alter the SOFT_KILL (INVARIANT 1)"; "Return value ignored on purpose: nothing here may branch on delivery" | OW-01, OW-35, NC-31, IC-14 |
| IS-221 | MAIN L1541-1544 | "an escaping exception would kill the eod-self-exit THREAD and the service would then never self-exit at all"; "the failure is now recorded rather than lost (INVARIANT 2)" | OW-30 |
| IS-222 | `signals/signal_processor.py` L295 | "rate-limit expired alerts" | NC-01 |
| IS-223 | MAIN L4030-4033 | the web service not reachable at the start: the alarm goes "on the path that is verified to reach a human: sentinel -> alert_watcher -> email"; "A bare _log.critical() would NOT have reached anyone" | JN-06, NC-32, TE-30, IC-20 |
| IS-224 | `scripts/reconstruct_excursions.py` L387; `core/state_store.py` L342 | "Raise a CRITICAL sentinel (alert-watcher → email + Telegram)"; "matching where alert_watcher looks" | NC-32 |

### 2.10 Readers of the traces, schema, list of jobs

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-225 | CAN L5-6, L22-24 | "it proves the alerting/observability plumbing actually works and FAILS LOUDLY — via the surviving channel — when it does not"; "QUIET when healthy"; "a CRITICAL sentinel is written so the failure escalates through the F1 fallback" | TE-03, SV-38 |
| IS-226 | CAN L15-19 | "alert_watcher ingestion is healthy (no F1 'degraded' marker; no large backlog of undelivered .flag sentinels)"; "alert-watcher is a stable --loop daemon, NOT a systemd respawn loop (NRestarts rate + SubState)" | WT-08 |
| IS-227 | LVP L20-21, L42-43, L270-271 | "raise ONE CRITICAL (Telegram; CRITICAL sentinel fallback, exactly as the canary does)"; "a missed real death costs a trading session, a false alarm costs a Telegram message"; "ONE CRITICAL via Telegram; if Telegram is down too, a CRITICAL sentinel rides the F1 fallback" | DV-02 |
| IS-228 | OFF L7-8 | "Does NOT poll — per-job alerts are emitted by the jobs themselves (HeartbeatTimer + alerts/cron_alerts.py)" | JN-30 |
| IS-229 | OFF L155-158 | "read the alert_watcher 'delivery degraded' marker so a dead email channel (SMTP 535) is VISIBLE in the Officer even when every job's execution heartbeat is green"; "This closes the CLASS-1 gap where the 15-Jul EOD emails were undelivered while the monitor reported clean" | AUDIT 11.4 |
| IS-230 | OFF L591-592 | "a DEAD path escalates severity and rides the EOD email (the FIX-191 fallback)" | no record: the officer's own check of the ways: A16 CW-01 and A16 CW-04 hold it |
| IS-231 | OFF L789-791 | "write_sentinel=False: even a CRITICAL report must NOT make the notifier write a bare sentinel here"; "The clean HTML email backup is written separately by deliver_report" | SV-32 |
| IS-232 | OFF L813-815, L840 | "EOD report ... clean HTML email (always) + Telegram (post-ban)"; "a critical briefing is never missed even if Telegram is down"; "Telegram + clean HTML email backup (Rama 24-Jun)" | section 4 |
| IS-233 | SCH L864-865 | "Tracks every Telegram alert attempt for audit + startup retry of CRITICAL"; "status: SENT / FAILED / PENDING" | AUDIT 11.4, IC-16 |
| IS-234 | REG L83, L213-214 | "critical_alert_*.delivered -mtime +7 -delete (never *.flag)"; "DAILY self-test of the alert plumbing (email / telegram / sentinel ingestion / dashboard)" | AUDIT 11.4 |
| IS-235 | `ops_dashboard/backend/services/system_health.py` L732 | the dashboard on an alert file that waits: "Critical sentinel flag present" | AUDIT 11.4 |
| IS-236 | SCH L657 | the stored action of the reconciler: "what reconciler did" | NC-04 |
| IS-237 | `scripts/gemini_watchman.py` L6, L237; `scripts/gemini_log_review.py` L117 | the two programs that read the log for a language model: "batches WARNING+ entries every 5 minutes"; "Extract WARNING/ERROR/CRITICAL lines"; "If agy flags something critical, send Telegram alert" | TE-05 |
| IS-238 | LOG L33 | what the log set-up does not do: "Does not send alerts (handled by alerts/telegram_notifier.py)" | TE-30, IC-20 |

### 2.11 Commit messages of the old project (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-240 | `MSG:8e884db1` L9, L12-13 | FIX-131: "blocks when at limit"; "CRITICAL alerts now also write failed_alerts.log on Telegram failure"; "Schema v18: telegram_alerts table for delivery audit" | DV-08, SV-33, IC-15, IC-16 |
| IS-241 | `MSG:40a37b27` L4-6 | "so the master switch silences ALL alerts (main app AND cron) with no exceptions"; "FAIL-OPEN: missing/unreadable config -> enabled" | SV-04, IC-03 |
| IS-242 | `MSG:1af61249` L3-6 | "Single gate at the top of TelegramNotifier.send(): when telegram.enabled=false the notifier is a full silent no-op (no sentinel, no HTTP, no failed-alerts log)" | SV-04, IC-03 |
| IS-243 | `MSG:8a7de237` L10-14 | "Default keeps the TG5 sentinel->email for EVERY existing CRITICAL caller"; "False suppresses BOTH the sentinel and the telegram-failure email fallback (caller owns its email)" | SV-32 |
| IS-244 | `MSG:c0cf3ee6` L6-8, L12 | "a long CRITICAL alert (kill-switch, naked position, SYSTEM_OVERSELL) is silently lost. And the 4xx path logged nothing, so there was no trace of why"; "the 4xx branch now logs Telegram's response body" | DV-05, SV-35 |
| IS-245 | `MSG:afefccb6` L6, L9-10, L20-22, L25 | "IT IS ON THE ORDER PATH, not hygiene"; "Capital is already RESERVED when it runs, so a slow endpoint delays every entry with the reservation held"; "The CRITICAL email fallback is not in that budget"; the reason: the mail function "returns at the missing-credentials branch before any socket op"; "One wall-clock budget per send()" | OW-02, IC-12 |
| IS-246 | `MSG:afefccb6` L31-32 | "Giving up costs no alert. CRITICAL writes its sentinel FIRST (TG5) before any HTTP, and ERROR still falls through to failed_alerts.log -- pinned by a test" | IC-13 |
| IS-247 | `MSG:488e7e3f` L27, L32-35 | "The deadline discards a delivery ATTEMPT, never a warning"; "ORDERING DELIBERATELY UNTOUCHED. The alert is NOT moved relative to order placement; the deadline bounds the stall in place"; "recorded as a QUEUED OPTION, not a todo" | OW-01, IC-13, IC-14 |
| IS-248 | `MSG:264dd5bf` L3, L10-14, L26 | "The alert stream could not be audited below CRITICAL"; "'we tried' and 'it arrived' are different facts and only the first was ever knowable"; "AND IT CAN NEVER BREAK A SEND"; of three failed placements of 27-Jul-2026: "Rama saw one. Whether the other two alerted is still unknown, and cannot be recovered" | DV-07, DV-10, DV-30, section 4 |
| IS-249 | `MSG:eaa99b64` L3, L11-13 | FIX-095: "Crash loop generates 100 flag files"; "Digest body: lists all alerts (newest first) with timestamps"; "All flags marked .delivered after successful digest send"; "Failed digest: increment counter for all flags" | WT-06, IC-17 |
| IS-250 | `MSG:34c2993f` L6-7, L12 | "writes an IST-timestamp liveness heartbeat (alerts.watcher_heartbeat_path) after each pass for a watchdog"; "DEFAULT-OFF / staged" | WT-41 |
| IS-251 | `MSG:c405c308` L5-10, L14 | F1: "a DELIVERY fault is no longer a crash"; "the pending sentinels had no fallback channel, so a dead Gmail credential (535 BadCredentials) left every critical alert undelivered (CLASS 2: one dead channel blinds the operator)"; "so a dead SMTP can never blind the operator" | WT-04, IC-06 |
| IS-252 | `MSG:c405c308` L18-19, L32-33 | "the OLD 'exit 2 on auth' contract is INTENTIONALLY reversed by F1"; "is published on failure and cleared on recovery, so the monitoring canary + Cron Officer can SEE that email is down" | WT-31, IC-06 |
| IS-253 | `MSG:5311fe66` L13-14 | "one file per day, cleaned by log_cleanup after 30 days" | AUDIT 11.4 |
| IS-254 | `MSG:f62db55d` L21-22, L27-28 | "one raising sentinel used to abort every remaining sentinel in the pass. Each is now attempted independently"; "a Telegram fault killed the long-lived --loop watcher and exited non-zero" | WT-02, WT-39, IC-18 |
| IS-255 | `MSG:27945413` L11-16 | "F1 makes run_once never exit non-zero on a delivery/auth fault so the loop survives a dead SMTP via the Telegram fallback"; "drains an in-flight SMTP batch on stop"; "a real crash-loop trips -> failed/LOUD, not silent hammering" | WT-08, WT-30, WT-31, WT-38, IC-06, IC-09 |
| IS-256 | `MSG:58035bfb` L4-5, L8 | the contract of Phase 0: "(1) a trading safety action must NEVER depend on a notification succeeding (2) a notification failure must ALWAYS remain observable"; "Fourteen production alert sites do" | DV-07, NC-02, JN-01, OW-30, IC-14, AUDIT 3 |
| IS-257 | `MSG:58035bfb` L69-70 | what Phase 0 left out: "NOT in this commit: alert_watcher:399, the other twelve swallows, N9-14, the five stamp-before-send limiters, and every policy question" | NC-01, NC-02, NC-03 |
| IS-258 | `MSG:37336bc5` L27 | "stays strictly 'no delivery was attempted' -- a raise is" | DV-31 |
| IS-259 | `MSG:75d5e997` L3-4, L7 | "HeartbeatTimer(alert=True) sends a per-job alert on exit (FAILED always; SUCCESS only for critical jobs)"; "Honors telegram.enabled master switch (OFF = silent)" | SV-04, JN-01, IC-03 |
| IS-260 | `MSG:ffdeffea` L6-7, L11-14 | "make criticality TRI-STATE"; "Under-alerting on a real failure is the expensive mistake; one extra CRITICAL is merely noise"; "Only CRITICAL carries the email fallback" | JN-31 |
| IS-261 | `MSG:22a143f6` L4, L7, L22-24, L31-32 | F: "Log-only, those are invisible until someone next looks"; "It buys a same-day response instead of an unbounded one"; "TWO CHANNELS, INDEPENDENTLY"; "PARTIAL is not success"; "NON-BLOCKING BY CONSTRUCTION. Each send runs on a worker thread abandoned at the deadline" | DV-01, OW-04, JN-06, DV-34, AUDIT 10.1 |
| IS-262 | `MSG:22a143f6` L16-17, L20 | the self-tests: "BOOT (~08:15) proves the transport was wired at startup"; "it does NOT prove health AT 15:07" | JN-34 |
| IS-263 | `MSG:0823b759` L10, L24 | "both delivered to the new inbox, confirmed received, not in spam"; "which is why the email_fallback path had been inert" | DV-10, OW-02, TE-04, AUDIT 11.1, IC-10, IC-11 |
| IS-264 | `MSG:0823b759` L33-37 | "STILL OPEN, deliberately not fixed here: F grades a channel on exception-vs-none"; "F therefore records ACCEPTED_BY_PROVIDER even when nothing was sent. Supplying the credential removes today's trigger; it does NOT fix the grading" | DV-01 |
| IS-265 | `MSG:28469888` L4-5 | "The comment above the hardcode in alert_watcher.py already stated the intent exactly" | SV-34, IC-04 |
| IS-266 | `MSG:3dd72b07` L25-26 | "Sentinel + alert_watcher extended for content_type=text/html (multipart; fail-fast without plain_fallback) + verbatim subject" | WT-02, SV-34, IC-04, IC-18 |
| IS-267 | `MSG:72b4ab01` L7-8 | FIX-158: "Fix 9 scripts with broken TelegramNotifier constructors (no chat_ids) to use from_env() factory" | NC-35 |
| IS-268 | `MSG:6ee105b6` L10-12 | 18-Jun-2026, the new form of the mails: "one metadata line + compact context (no hostname/PID walls)"; the digest: "CRITICAL — DIGEST: <N> alerts"; "numbered one-line-per-alert list (title + first body line)" | WT-06, SV-34, IC-04 |
| IS-269 | `MSG:e55cb59d` L12-13 | 31-May-2026: "Telegram WARNING on expired signals in signal_processor (rate-limited to 1/min)" | NC-01 |

### 2.12 Documents of the old project (HISTORICAL)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-270 | CGU L447-448 | "Master ON/OFF for ALL Telegram alerts. Set false for total silence (TASK-10). Honored by every send path" | SV-04, DV-02, IC-03 |
| IS-271 | CGU L470 | "Emails CRITICAL alerts when Telegram delivery fails" | IC-10 |
| IS-272 | CGU L750 | "CRITICAL email sentinels are a separate path; disable those via the alert-watcher if needed" | SV-04, IC-03 |
| IS-273 | EXA L5, L14-15 | "it lowers the ALARM, never the CHECK"; "A daily CRITICAL nobody can explain is how alert fatigue becomes policy" | no record: a policy for the list of alarms, without a part of A14's code |
| IS-274 | EXA L13-14, L26-27 | "zero real incidents, the system emitted 49 alerts (18 at WARNING)"; "one routine event speaks in three different severity vocabularies. That mismatch is the documented defect (IA-P9-01), not a second incident" | SV-03 |
| IS-275 | EXA L136-137 | "Repeat alerts are throttled to one per 30 minutes"; "one episode, not several problems" | NC-03 |
| IS-276 | EXA L190-192 | "exit-3/4 alerts are WARNING-tier (TG4 — no sentinel, no email, drop-on-failure)"; "a failed start is quiet by design" | SV-31 |
| IS-277 | EXA L257-260 | "WARNING TIER IS NOT DURABLE"; "Everything at WARNING is Telegram-only, no email, dropped silently on send failure (TG4)"; "the absence of a WARNING proves nothing"; "Only CRITICAL leaves a durable trace" | TE-04, SV-31, IC-13, AUDIT 3 |
| IS-278 | EXA L340-341 | "Note its severity is spelled WARN, not WARNING — the only alert in the system that does. Both route identically today; the spelling is a known inconsistency, not a different tier" | SV-01, IC-01 |
| IS-279 | EXA L440, L459, L469 | "A report that is CRITICAL every day trains the reader to skip its severity line"; "exit codes for process health, findings in structured status fields"; "An unlisted alarm is an incident until proven otherwise" | AUDIT 10.1 |
| IS-280 | MPC L7-9 | "a job records SUCCESS (the script ran) though its real function/delivery failed"; "Every job carries an EXECUTION status AND a FUNCTIONAL status (F2). Never overload one signal for both" | AUDIT 10.1 |
| IS-281 | MPC L10-14 | CLASS 2: "a single delivery channel dies and all alerts vanish with no fallback"; "Alert delivery has a fallback; a dead channel is a visible, machine-readable DEGRADED state, not silence (F1)"; "NO new cron/service ships to production without ALL of them" | WT-03, IC-07 |
| IS-282 | MPC L20-21, L28-31 | "A failure reaches the operator on a live channel"; "If the primary channel is down, delivery still reaches the operator (or a visible DEGRADED marker is published)"; "never crash-loops on a delivery fault; Telegram fallback for sentinels"; "surfaced by the Cron Officer (build_eod_summary) — including the F1 email-degraded state" | WT-03, IC-07 |
| IS-283 | V2S L73, L77 | "Every limit in config has a runtime check, an alert when reached, and a daily report row"; "Every log line, database row, and Telegram alert involving trade activity carries signal_id, trade_id, and order_id when applicable" | TE-01, TE-06, IC-19 |
| IS-284 | V2S L220, L264, L513-515 | "Send only, with 4-tier severity (G8)"; "ERROR-tier alert failures"; "independent of trading system — reads sentinel files, sends email, does NOT import trading modules" | SV-33, IC-15 |
| IS-285 | V2S L647, L651, L659, L670, L739 | the start: "if no: log + Telegram alert + exit(0)"; "if any invalid: Telegram alert + exit(1)"; "if any failure: Telegram CRITICAL + exit(1)"; "if skew > 30s: print error, send critical alert, exit(1)"; "Send Telegram SYSTEM ACTIVE message with mode + capital" | no record: messages at the start: A01 C12, A01 C13 and A01 C36d hold them |
| IS-286 | SMAP L510-511, L514, L522 | "CRITICAL sentinels written by alerts/critical.py, consumed by alert-watcher.service"; "email is the authoritative record, so there is no archive"; "failed_alerts.log = Telegram delivery-failure JSON-lines" | WT-06, IC-17 |
| IS-287 | SMAP L1444-1447 | "drops silently on a Telegram send failure with no email fallback"; "hard_kill has no notifier send" | SV-31 |
| IS-288 | SMAP L1451-1452 | the table telegram_alerts: "is vestigial — the notifier never writes it"; "an empty telegram_alerts is NOT evidence of a Telegram problem" | AUDIT 11.4, IC-16 |
| IS-289 | PTH L243 | "no archive (email is the record)" | WT-06, IC-17 |
| IS-290 | `docs/05_incident_response.md` L82-83 | "raises ONE CRITICAL via Telegram, with the CRITICAL-sentinel email fallback" | DV-02 |
| IS-291 | `docs/SYSTEM_ASSUMPTIONS.md` L12 | "Telegram API is available (eventually)"; "No alerts (email fallback exists)" | no record: a general assumption; the steps themselves stand in SV-30 and SV-31 |
| IS-292 | `docs/01_system_architecture.md` L111 | "Background daemon that monitors sentinel files" | WT-30, IC-09 |
| IS-293 | `docs/foundation_engineering_rules.md` L53, L134-139, L250 | "No silent failures"; "If any file fails: Stop immediately. Log error. Notify clearly. Exit with failure code"; "Never fail silently" | NC-02 |
| IS-294 | DPL L112, L115-117 | "the systemd units assume a .env file"; "Without it the service will start but every broker/notify call fails with a cryptic KeyError at first contact" | WT-01 |
| IS-295 | `docs/design/sizing/config_surface_review_06aug2026.md` L172, L176, L180-181; `docs/design/sizing/delivery_config_surface_06aug2026.md` L10 | a plan for delivery positions, among "RAMA'S DECIDED ITEMS": "separate Telegram vocabulary for delivery"; "max carry-days + countdown alert"; "capital-starvation alert"; its own state: "Nothing here is authorised" | section 4 |
| IS-296 | SMAP L470; PTH L236 | a second place for the token: "Telegram bot token / chat IDs are also injected via the systemd drop-in"; ".env (root) + systemd drop-in (NOT in git)" | TE-03 |

### 2.13 Audit notes and lists of the old project (narratives; never the only source of a classification)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-300 | `docs/audit/monitoring_hardening_15jul2026.md` L4-5, L146-147 | "make two failure CLASSES impossible to survive unseen"; "Accepted limitation (fast-follow, not blocking): non-auth persistent SMTP errors still use the existing retry ladder without the Telegram fallback" | WT-03, IC-07 |
| IS-301 | `docs/audit/alertwatcher_loop_fix_16jul2026.md` L27, L30; `docs/audit/q5_wave7_backlog_triage_14jul2026.md` L35 | "the email sentinel is the BACKUP channel (criticals also emit direct-to-Telegram at creation)"; "F1 makes run_once return 0 on ALL delivery/auth faults"; "the loop never dies on SMTP/network/Telegram errors"; "is now vestigial (F1 means"; "alert-watcher --loop + liveness heartbeat (Rama promoted from the V2 false-alarm)" | WT-30, IC-17, section 4 |
| IS-302 | `docs/audit/alertwatcher_loop_fix_16jul2026.md` L28, L31 | ">5 failed starts in 300s trips the limiter → unit enters failed (LOUD, caught by the canary)"; "so a worst-case in-flight SMTP batch drains before SIGKILL" | WT-05, WT-08 |
| IS-303 | `docs/audit/out_of_band_alert_path_verified_25jul2026.md` L11, L14, L34-36, L88-90 | "It works. PROVEN, in production, tonight"; "Rama received a CRITICAL email at ~21:15 tonight"; "INERT — and it looks enabled"; "the inert one is the one that reads as enabled"; "Arrival in Rama's inbox is the one hop I cannot observe from here"; "what is proven is that SMTP accepted the message" | DV-10, IC-10, IC-11 |
| IS-304 | `docs/audit/ma2_ms3_md1_25jul2026.md` L47-48, L62, L94-95 | "What is not bounded is _SlidingWindowRateLimiter.acquire()"; "Giving up early costs no alert — this is what makes the timeout safe rather than a trade-off"; "sends one CRITICAL PER FAILED TRADE in a for loop" | IC-13 |
| IS-305 | `docs/audit/alert_stream_fixes_26jul2026.md` L180-182 | "a WARNING Telegram is dropped silently on delivery failure (TG routing), so this is a courtesy, not a guarantee" | TE-04, SV-31, IC-13 |
| IS-306 | `docs/audit/alert_stream_fixes_26jul2026.md` L257-261 | "the transport infers CRITICAL when it is not told"; "it is exactly how a future scheduled report would silently join the CRITICAL stream"; "documented and pinned with tests" | SV-01, SV-03, IC-02 |
| IS-307 | `docs/audit/integrity_audit_2026.md` L2950, L2960, L2972-2973, L2986, L2990 | IA-P9-01: "The system has three uncoordinated severity vocabularies for the same events"; "log-level and alert-severity were never contracted to each other". IA-P9-02: "Alert fatigue is a measured, present defect, not a risk"; "≥10 of 18 WARNING-tier alerts were false-or-artefact"; "nothing owns the sum"; "set a standing budget" | AUDIT 9.1, IC-01 |
| IS-308 | `docs/audit/integrity_audit_2026.md` L2997, L3000-3001 | IA-P9-03: "The notifier's OWN email fallback (:519-523) remains INERT"; "An ERROR-tier alert during a Telegram outage reaches no channel (failed-log only) — by-design TG4/TG8" | IC-10 |
| IS-309 | `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L369, L380, L383, L391 | "THE SEVERITY DISPATCHER FAILS QUIET"; "Anything not spelled exactly CRITICAL or ERROR lands in the quietest tier"; "Two production sites already ship a non-canonical string"; "the two ends of the same path default in OPPOSITE directions" | SV-01, SV-02, IC-01, IC-02 |
| IS-310 | `docs/audit/audit_05jul2026.md` L188 | "Dead safety net: email_fallback enabled but unfed" | TE-03, IC-10 |
| IS-311 | `docs/audit/backup_retention_and_telegram_delivery_22jul2026.md` L71-72, L86-87 | "CRITICAL writes a sentinel FIRST (TG5), unconditionally, before the Telegram attempt"; "One channel, SECONDARY unset"; "only CRITICAL survives (via email, itself dependent on alert_watcher)" | SV-31 |
| IS-312 | `docs/audit/system_health_audit_15jul2026.md` L21, L72 | "The monitor reports green while alerts are silently undelivered"; "Heartbeat ≠ delivery. This is the root monitoring gap" | AUDIT 6.1 |
| IS-313 | `docs/audit/HANDOFF_30-Aug-2026_night.md` L30-36 | "the logs do not record recipient addresses at all"; "ZERO alerts have reached either address"; "delivery is unverified in BOTH directions"; "A send being accepted proves nothing"; "NO alert received/confirmed by ~15:00"; "RAMA STOPS THE SERVICE BEFORE 15:05" | DV-10, IC-11, section 4 |
| IS-314 | `UNPUSHED_LEDGER.md` L1647 | "proven with real sends received in the new inbox (confirmed by Rama, no spam)" | DV-10, IC-11, section 4 |
| IS-315 | `docs/MASTER_PENDING_30-Jul-2026.md` L581 | R8, a second chat: "Keep as a placeholder / provision for future use. No implementation now"; "The budget is SHARED across channels" | SV-36, OW-31, section 4 |
| IS-316 | `docs/audit/missing_direction_alert_done_18jul2026.md` L4-5, L11, L76-77 | "must raise a loud Telegram + email alert naming the file, not fail quietly"; "Guarantees an inbox record even if the Telegram token is unset"; "must be told loudly, for the current 16 YAMLs and all future ones" | SV-32, section 4 |
| IS-317 | `docs/audit/forward_shadow_deployment_evidence_13jul2026.md` L78; `docs/audit/backup_retention_and_telegram_delivery_22jul2026.md` L52-53; `docs/audit/ADDENDUM_capital_drift_05-Aug-2026.md` L12 | notes that speak of receipt: "proven end-to-end by the recipient, not merely by a log line"; "Rama receives the 21-Jul watchman alerts on it"; "emails arrived today" | DV-10, IC-11 |
| IS-318 | `docs/audit/telegram_token_shadow_investigation_03jul2026.md` L52, L60 | "main process = dead token (drop-in); cron = valid token (.env)"; "any INFO/WARN Telegram alert emitted by the main process with the dead token fails invisibly (no log trail)"; "CRITICAL alerts still reach Rama by email regardless of the dead token" | TE-03, TE-10 |
| IS-319 | `docs/audit/integrity_audit_2026.md` L2916-2918 | "attempt + HTTP-accept = audited per send, every tier"; "delivery to the operator's inbox = provable only for CRITICAL"; "measured drained: 0 pending / 39 delivered" | DV-10, AUDIT 6.1, IC-11 |

### 2.14 Tests of the old project (read as expectations; none was run)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-320 | `tests/unit/test_telegram_notifier.py` L120, L132, L185, L194 | "test_info_send_failure_drops_silently"; "test_warn_send_failure_drops_silently"; "test_error_send_failure_writes_failed_log"; "test_failed_log_has_all_8_fields" | SV-30, IC-13 |
| IS-321 | `tests/unit/test_telegram_notifier.py` L230, L247, L282 | "test_critical_success_sentinel_written_first"; "test_critical_sentinel_write_failure_logs_error"; "test_critical_write_sentinel_false_skips_email_fallback" | DV-04, SV-30, SV-32 |
| IS-322 | `tests/unit/test_telegram_notifier.py` L140, L343, L352 | "test_http_429_sleeps_and_retries_once"; "test_fix097_retry_after_integer"; "test_ma1_4xx_response_body_is_logged" | OW-03, OW-33 |
| IS-323 | `tests/unit/test_telegram_notifier.py` L543, L553, L560 | the switch: "test_disabled_critical_writes_no_sentinel"; "test_disabled_no_failed_alerts_log"; "test_disabled_returns_success_true" | SV-04, DV-02, IC-03 |
| IS-324 | `tests/unit/test_telegram_notifier.py` L671, L709, L758, L855 | "test_missing_env_var_for_enabled_channel_warns_and_skips"; "test_from_env_returns_none_when_chat_id_missing"; "test_from_env_config_file_absent_fails_open"; "test_send_signature_parameter_names_locked" | DV-06, SV-36 |
| IS-325 | `tests/unit/test_critical.py` L213, L251, L281 | "test_second_call_raises"; "test_writes_reason_sibling_file"; "test_raises_value_error_on_malformed_json" | WT-32, WT-33 |
| IS-326 | `tests/unit/test_alert_watcher.py` L111, L135, L154, L444 | "test_digest_auth_fail_falls_back_to_telegram_no_crash"; "test_backoff_skips_dead_smtp_and_still_delivers"; "test_healthy_send_resets_backoff_and_clears_marker"; "test_smtp_auth_error_no_longer_crashes" | WT-31, IC-06 |
| IS-327 | `tests/unit/test_alert_watcher.py` L207, L226, L361, L369 | "test_loop_stops_on_auth_error_no_spin"; "test_dry_run_does_not_send"; "test_dry_run_does_not_rename"; "test_write_heartbeat_unwritable_is_non_fatal" | WT-41, IC-06 |
| IS-328 | `tests/unit/test_alert_watcher.py` L406, L461, L500, L533 | "test_counter_reaches_max_marks_failed"; "test_a2_smtp_send_timeout_increments_counter"; "test_corrupt_json_marked_failed"; "test_live_pid_blocks_second_acquire" | WT-32, WT-34, WT-40, IC-07 |
| IS-329 | `tests/unit/test_alert_watcher.py` L565, L576, L740 | "test_subject_format"; "test_body_contains_all_fields"; "test_digest_marks_all_flags_delivered" | SV-34 |
| IS-330 | `tests/unit/test_fix132_email_fallback.py` L66, L105, L129, L189 | "test_critical_telegram_fail_sends_email"; "test_warning_telegram_fail_no_email"; "test_email_smtp_error_logged_not_raised"; "test_missing_env_vars_no_crash" | IC-10 |
| IS-331 | `tests/unit/test_fix131_telegram_rate_limit.py` L127, L153, L183 | "test_critical_fallback_log_written_on_failure"; "test_rate_limiter_acquire_before_post"; "test_schema_v18_has_telegram_alerts_table" | SV-33, IC-15, IC-16 |
| IS-332 | `tests/unit/test_ma2_alert_send_deadline.py` L190, L203, L270, L360 | "test_deadline_is_shared_across_channels_not_per_channel"; "test_rate_limit_storm_does_not_hold_the_caller"; "test_critical_still_writes_its_sentinel_before_the_deadline_bites"; "test_hung_endpoint_returns_at_eight_seconds_not_twenty_six" | OW-02, OW-31 |
| IS-333 | `tests/unit/test_mis_squareoff_notifier.py` L290, L302, L317, L329 | "test_E_each_critical_branch_delivers_on_both_channels"; "test_E2_correlation_id_ties_the_whole_chain_together"; "test_partial_is_not_success_and_neither_channel_erases_the_other"; "test_both_failed_is_recorded_and_never_reads_as_sent" | DV-01, JN-03, DV-34 |
| IS-334 | `tests/unit/test_mis_squareoff_notifier.py` L339, L347, L361, L427, L493 | "test_provider_acceptance_is_never_called_human_delivery"; "test_F_a_blocking_channel_cannot_hold_the_caller"; "test_F2_timeout_is_recorded_not_silently_dropped"; "test_f_never_gates_alerting_on_recipient_confirmation"; "test_boot_self_test_does_not_block_the_boot_path" | DV-01, DV-33, DV-34, OW-36 |
| IS-335 | `tests/unit/test_scheduled_report_severity.py` L83, L104, L115 | "test_a_violation_eod_still_emails_as_critical"; "test_build_email_infers_critical_when_severity_is_absent"; "test_dropping_the_context_turns_the_clean_eod_into_a_critical_email" | SV-01, SV-03, IC-02 |
| IS-336 | `tests/unit/test_cron_alerts.py` L29, L35, L47, L59, L124 | "test_failed_critical_is_CRITICAL"; "test_failed_noncritical_is_ERROR"; "test_success_noncritical_is_silent"; "test_unconfigured_or_disabled_no_crash"; "test_failed_with_unreadable_registry_escalates_as_critical" | JN-01, JN-30, JN-31 |
| IS-337 | `tests/unit/test_sentinel_retention_scope.py` L48, L57 | "test_sentinel_retention_deletes_only_delivered_sentinels"; "test_sentinel_retention_never_deletes_flag_sentinels" | AUDIT 11.4 |
| IS-338 | `tests/unit/test_alert_delivery_contract.py` L108, L121, L152 | "test_helper_NEVER_raises_when_the_notifier_raises__and_records_failed"; "test_helper_reuses_the_audit_send_vocabulary__no_second_vocabulary"; "test_no_alert_is_emitted_about_the_failed_alert" | DV-31, DV-32 |
| IS-339 | `tests/unit/test_alert_delivery_phase1.py` L122 | "test_feed_death_soft_kill_is_ordered_BEFORE_the_alert" | OW-35 |
| IS-340 | `tests/integration/test_alerts_pipeline.py` L129 | "test_no_double_send_on_second_watcher_run" | WT-04 |
| IS-341 | `tests/unit/test_alert_watcher.py` L463-464 | the words of the test for the limit of 30 seconds: "is treated like an SmtpError and increments"; "the retry counter rather than hanging the watcher pass" | WT-05 |

### 2.15 Rama's answers recorded in this project (Open Issues Register); none is asked again

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-345 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L127 | A01-05, the diagnostic options: history OPEN; a Phase 2 input: "must not place/cancel orders or mutate live state, database/session records, kill-switch state or crash records" | AUDIT 4.3 |
| IS-346 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L202 | A01-10, workers before the last checks, the self-test of the square-off notices among them: history OPEN; a Phase 2 input: "do not leave orphaned workers or send a misleading active/ready notice" | AUDIT 4.3 |
| IS-347 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L629 | A02-14, whether the alert settings were meant to reach the notifiers of the scripts: history OPEN; no new input: "OPEN (his answer of 09-Nov-2026"; "the agreed treatment of K-15 (batch T5, group G2) stands" | AUDIT 4.3 |
| IS-348 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L794 | A03-04, restarts after a refused change of the database: history OPEN; a Phase 2 input: "A refused migration does not create an uncontrolled rapid retry and alert loop" | AUDIT 4.3 |
| IS-349 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L854 | A03-08, how long the given-up alert files were meant to stay: history OPEN; a Phase 2 input: "Each file family has a documented retention and preservation rule" | AUDIT 4.3 |
| IS-350 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L899 | A03-11, processes called read-only: history OPEN; a Phase 2 input: "Genuinely read-only access for reporting, checking and research paths with no declared write responsibility" | AUDIT 4.3 |
| IS-351 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1409 | A03-45, skipped runs and an evening report: history OPEN; a Phase 2 input: "Manual operator runs must not be silently skipped; any skip must state and record its reason" | AUDIT 4.3 |
| IS-352 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1469 | A03-49, the restore drill: history OPEN; a Phase 2 input: "that outcome must reach monitoring and alerting, and a failed drill must never be recorded as SUCCESS" | AUDIT 4.3 |
| IS-353 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1890 | A04-23, the force close after a late restart: history OPEN; a Phase 2 input: "avoid duplicate cancel rounds and duplicate kill actions" | AUDIT 4.3 |
| IS-354 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2207 | A05-03, an alert for a missing symbol: history OPEN; a Phase 2 input: "decide separately which missing-data events need an alert and which only need a log"; "An alert should be actionable" | AUDIT 4.3 |
| IS-355 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2297 | A05-09, how the feed raises a serious failure: history OPEN; a Phase 2 input: "Prefer one clearly governed failure-reporting route"; "do not implement the same notification responsibility independently in multiple modules when one governed notification route should own it" | AUDIT 4.3 |
| IS-356 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2822 | A05-46, the message of a failed instrument refresh: history OPEN; a Phase 2 input: "Use one alert route, not two independent alert mechanisms that can send duplicate notifications" | AUDIT 4.3 |
| IS-357 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2882, L2897 | A05-50 and A05-51, a fetch of which a part or all failed: history OPEN; Phase 2 inputs: "Report a distinct PARTIAL status, not plain SUCCESS"; "Zero successful fetches should be FAILED, with a clear alert and no success heartbeat" | AUDIT 4.3, AUDIT 4.3 |
| IS-358 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2927 | A05-53, the signal of a finished fetch: history OPEN; a Phase 2 input: "Use one authoritative completion record written by the after-close job itself" | AUDIT 4.3 |

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

| IC | Sources in conflict | Subject | Recorded in |
|---|---|---|---|
| IC-01 | IS-001, IS-010, IS-028, IS-052 against IS-219, IS-278, IS-307, IS-309 | the word of the second step: `WARN` by the decisions and the build instruction, WARNING at the calls and in the lists | SV-01, SV-02, SV-30 |
| IC-02 | IS-306, IS-335 against IS-051, IS-082, IS-309 | an alert file without a severity: CRITICAL, or a word that the writer has to give; an unknown word at the notifier: the quietest step | SV-03, SV-02 |
| IC-03 | IS-077, IS-081, IS-122, IS-175, IS-241, IS-242, IS-259, IS-270, IS-323 against IS-001, IS-028, IS-030, IS-053, IS-154, IS-210, IS-211, IS-272 | the switch turned off: complete silence, or alert files and mails still go out | SV-04, DV-02 |
| IC-04 | IS-042, IS-146 against IS-148, IS-149, IS-265, IS-266, IS-268 | the form of the mail: plain text with all fields under a fixed subject, or a subject with the account label, a short text, and an HTML text of the caller | SV-34 |
| IC-05 | IS-026, IS-031, IS-055, IS-071 against IS-090, IS-092, IS-176 | a refused or failed request: one further try after "too many requests" and waits of 0.5 and 1 second, or the settings' three further tries and two seconds | OW-03, OW-32 |
| IC-06 | IS-040, IS-045, IS-146, IS-158, IS-166, IS-327 against IS-152, IS-164, IS-169, IS-251, IS-252, IS-255, IS-326 | a refused sign-in at the mail server: the watcher ends with code 2, or it goes on and uses Telegram | WT-31 |
| IC-07 | IS-019, IS-040, IS-041, IS-047, IS-058, IS-188, IS-300, IS-328 against IS-162, IS-281, IS-282 | any other mail error that lasts: set aside after five passes, or handed to Telegram | WT-03 |
| IC-08 | IS-184 against IS-151 against IS-045, IS-164, IS-169 | the mail password is missing: refused when the watcher starts, or a mail error like others, or a fault of the configuration with code 1 | WT-01 |
| IC-09 | IS-002, IS-037, IS-056, IS-145, IS-146 against IS-168, IS-255, IS-292 | the watcher: started by a timer for one pass, or a lasting process with a loop | WT-30 |
| IC-10 | IS-003 against IS-095, IS-120, IS-180, IS-183, IS-271, IS-330 against IS-181, IS-303, IS-308, IS-310 against IS-263 | the notifier's own way by mail: not wanted, or wanted and working, or without effect at the committed settings, or put right | TE-04, TE-03 |
| IC-11 | IS-263, IS-314, IS-317, IS-319 against IS-303, IS-313 | whether alerts reached a person, by mail or by Telegram: received and confirmed, or only accepted by the provider and not to be seen from the machine, or none at all | DV-10 |
| IC-12 | IS-076, IS-177, IS-187 against IS-245 | the limit of one `send()`: over the whole call, or without the way by mail | OW-02 |
| IC-13 | IS-091, IS-179, IS-246, IS-247, IS-304 against IS-028, IS-088, IS-277, IS-305, IS-320 | a send that is given up: costs no alert, or an INFO or WARNING is lost | TE-04 |
| IC-14 | IS-198, IS-199, IS-247 against IS-107, IS-137, IS-200, IS-202, IS-220, IS-256 | the message before the trading action, or never in its way | OW-01 |
| IC-15 | IS-028, IS-188, IS-284 against IS-086, IS-240, IS-331 | the failed-alerts log: for ERROR only, or for CRITICAL too | SV-33 |
| IC-16 | IS-233, IS-240, IS-331 against IS-288 | the table `telegram_alerts`: the record of every attempt, or a remnant that nothing writes | section 11.4 |
| IC-17 | IS-286, IS-289 against IS-162, IS-249, IS-301 | what the mail is: the lasting record, or a reserve way | WT-06 |
| IC-18 | IS-103, IS-149, IS-266 against IS-021, IS-040, IS-058, IS-155, IS-254 | an alert file that can be read but not sent: stop loudly, or set it aside and go on with the others | WT-02 |
| IC-19 | IS-006, IS-007, IS-061, IS-191, IS-283 against IS-110 | a limit of the alert settings that is reached: an alert and a row in the daily report, or a log line only | TE-06 |
| IC-20 | IS-066 against IS-205, IS-223, IS-238 | a CRITICAL line in the log: a part elsewhere turns it into an alert, or it reaches nobody | TE-30 |

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them. They are HISTORICAL and are not decisions of this project.

| Date in the legacy file | What it says | Row | AUDIT record |
|---|---|---|---|
| 17-Apr-2026 (first commit of the instruction on the channels) | "Rama wants STRICT control over where Telegram sends messages": one channel gets all alerts, the second is a placeholder, the personal chat gets nothing | IS-062 | SV-36 |
| 24-Jun-2026 (named in the officer's program) | a critical briefing goes by Telegram and by a clean e-mail as well; briefings of a lower step by Telegram only | IS-232 | SV-32 |
| 14-Jul-2026 (a list of open items) | the watcher as a lasting process with a sign of life, "promoted" by Rama | IS-301 | WT-30 |
| 18-Jul-2026 (a note on finished work) | a strategy file that names no direction, or a wrong one: Rama "must be told loudly" | IS-316 | SV-32 |
| 30-Jul-2026 (a list of open items) | the second channel: "Keep as a placeholder / provision for future use. No implementation now" | IS-315 | SV-36 |
| 06-Aug-2026 (two design notes) | for delivery positions: alert words of their own, an alert that counts the carried days down, an alert when the capital does not suffice. The notes hold no code: "Nothing here is authorised" | IS-295 | none: a plan, not built at the baseline |
| 27-Jul-2026 and 29-Aug-2026 (a commit message; the ledger) | what Rama saw or confirmed: one of three expected messages; the mails that tried both ways after the change of the mail account | IS-248, IS-314 | DV-10 |
| 30-Aug-2026 (a hand-over note) | without a confirmed alert by about 15:00 of the next day Rama stops the service before the first pass of the square-off | IS-313 | DV-10 |

What the Open Issues Register records of Rama's answers on A14's subject in this project stands in the rows IS-345 to IS-358 and in the AUDIT, section 4.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | the alert part of `config/system_config.yaml` with its comments and the settings classes behind it; the times of the square-off; the list of jobs with its comments; excluded: the files of D-07 | sections 2.8, 2.10 |
| Documents: manuals, legacy technical records, README files | the locked decisions; the build instructions; the map of the system, the list of places, the guide to the configuration, the deployment guide, the incident guide, the foundation rules, the assumptions, the list of expected alarms, the checklist against silent failures and the first design of a second version; the operator's own documents belong to no topic (index rule 11) and are cited only through these texts | sections 2.1, 2.2, 2.3, 2.12 |
| Comments and docstrings | A14's eight files; the places of other files that call them, start them or read what they leave | sections 2.4, 2.5, 2.6, 2.7, 2.9, 2.10 |
| Function and variable names | `write_sentinel`, `email_fallback`, `from_env`, `delivered`: used where a text explains them | sections 2.4, 2.5, 2.6, 2.7, 2.9, 2.10 |
| Log and alert texts | the texts of the calls, of the alert files and of the mails; the lines that record a send | sections 2.4, 2.6, 2.7, 2.9 |
| Earlier recorded decisions | the locked decisions G8, CR1 to CR10, TG1 to TG8, TG10 to TG12 and AW1 to AW11 (TG9 is on the paper mode, which this project does not study); the messages of 25 commits; the audit notes, designs, hand-overs and lists of July and August 2026 | sections 2.1, 2.2, 2.11, 2.13 |
| Tests, read and not run | the test files on A14's files, by name and at the lines cited, as stated expectations | section 2.14 |
| Rama's answers in this project | the Open Issues Register | section 2.15 |
