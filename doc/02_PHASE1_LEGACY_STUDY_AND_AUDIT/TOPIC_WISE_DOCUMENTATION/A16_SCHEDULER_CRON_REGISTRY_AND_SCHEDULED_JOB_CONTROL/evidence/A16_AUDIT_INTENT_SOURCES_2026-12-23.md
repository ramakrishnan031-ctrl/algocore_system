# A16 evidence: intended-behaviour sources for the A16 AUDIT

**Status:** APPROVED — the intent-sources evidence file of the A16 AUDIT (Document 04, section 4, step 6; D-67, M3), approved by Rama on 2026-12-23 with the A16 topic package (Decision Register, D-69). Checked by the independent helpers and corrected (AUDIT, section 13.2); passed by ChatGPT's step-7 review (23-Dec-2026).
**Date:** 2026-12-23
**Revision history:** First version, 23-Dec-2026: written by Claude with the AUDIT. Approved by Rama on 2026-12-23 with the A16 topic package (Decision Register, D-69): status marked APPROVED; content unchanged.
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A16's scheduler, registry, heartbeats, markers and watchers, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A16 behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone with grep, sed and read-only `git` commands; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no broker, scanner, webhook or other endpoint was contacted and no web page was read for this file. Project records: algocore_system `main` at `7696aa926c598c6e69f93499576c0dd7fbd2ddc8` (written `7696aa92`), read only.
**Related documents:** the A16 STUDY (`A16_STUDY_2026-12-23.md`) and its five evidence files, cited for what they record, never as intent; `A16_AUDIT_2026-12-23.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the families; rows from IS-323 on were added after the independent check and stand at the end of their family. Line numbers are at `970aabf3`; a path that begins with `NEW:` is a file of algocore_system at `7696aa92`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines (279 rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out.
- "Cited by" lists the AUDIT records that name the row, and "section 4" where the table of section 4 of this file names it; a script filled it. A row without a record says so.
- Short names are those of the AUDIT, section 1.7. No account identifier, server address or machine path is reproduced: where a cited document contains one, the row says only what the passage is about.

## 2. Sources by family

### 2.1 The registry's own texts

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-001 | REG L1-3 | "SINGLE EXECUTABLE SOURCE OF TRUTH"; the crontab is generated from it; "Edit jobs HERE, regenerate" | SD-01, SD-02, SD-11, SD-30 |
| IS-002 | REG L4-5 | the generation fields "are authoritative; `schedule` is documentation. enabled:false = not generated" | SD-03, CW-17, SD-32 |
| IS-003 | REG L67-68, L74 | `evidence_backup`: "a SAME-DISK copy, NOT off-box"; `monitored: true` | SD-41 |
| IS-004 | REG L98-111 | `output_retention`: "retain the newest 7 per family", by the date in the file name; "7 TRADING days by construction"; "Refuses anything matching no family" | SD-41 |
| IS-005 | REG L125-154 | the two database clean-up jobs carry one text, "scripts/db_retention.py (Sun: --vacuum)", one `schedule`, "02:30 daily", and one marker name | SD-05 |
| IS-006 | REG L212-222 | `monitoring_canary`: "DAILY self-test of the alert plumbing"; "QUIET when healthy" | SD-45 |
| IS-007 | REG L335-347 | `liveness_probe`: "One CRITICAL per incident"; silent on holidays and outside the window; "monitored:false matches capture_metrics — a 5-minute job cannot be heartbeat-expected" | JR-11, JR-37 |
| IS-008 | REG L389-393 | `forward_shadow_record`: "fail-safe & fail-LOUD"; "Idempotent"; "<=3 req/sec" | SD-45 |
| IS-009 | REG L481-484 | `eod_broker_reconcile` runs beside `eod_verify` in shadow; "at cutover this becomes authoritative and eod_verify is retired" | SD-45 |
| IS-010 | REG L499-501 | `daily_review` deleted on 01-Jul-2026, "Entry removed entirely (not disabled) per Rama's directive" | SD-42, IC-06, section 4 |
| IS-011 | REG L530-538 | `daily_report` retired on 29-Aug-2026: "generate_crontab omits it"; "the Cron Officer stops expecting a heartbeat, so a job that no longer runs cannot be reported MISSED" | SD-04, SD-12, SD-32, IC-03, IC-06 |
| IS-012 | REG L539-543 | `daily_report.py` "is intentionally LEFT IN PLACE and still runnable by hand" | SD-42 |
| IS-013 | REG L556-560 | `daily_trade_review` runs after the excursions (15:50), `eod_verify` and the checkpoint and before the journal; "monitored → writes a cron_heartbeat("daily_trade_review") on success" | JR-39 |
| IS-014 | REG L618-625 | `strategy_registry_officer`: "writes config/strategy_direction_registry.yaml"; "DATA/REGISTRY only; no trading-decision change" | SD-13 |
| IS-015 | REG L684-692 | `check_cron_drift`: `schedule` "18:00 Mon-Fri", `detection_method: none`; "no self-signal by design" | CW-03, CW-18, CW-19, CW-39, IC-21, IC-23 |
| IS-016 | REG L757-762 | the officer's block: day window 00:00 to 23:59, briefing 09:20, evening floor 18:45, gap 5 minutes | SD-10, SD-43, IC-05 |
| IS-017 | REG L763-766 | the grace of 2 minutes "stops the 09:20 cron-cluster false-CRITICAL"; "Real misses (> N min) still flag" | CW-02, SD-43, CW-30 |
| IS-018 | REG L767 | the stale Telegram ban was removed: "null = no ban" | SD-43 |

### 2.2 The loader and the generator

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-020 | CRG L4-9 | "the single source of truth for every cron job"; it answers "which jobs run today", "which jobs should have emitted a heartbeat by now", "which jobs are critical?" | SD-01, SD-02, SD-09, JR-14, CW-16, SD-38 |
| IS-021 | CRG L11-12 | "No DB, no network, no logging side-effects at import" | SD-39 |
| IS-022 | CRG L38-49 | the category is derived from `cadence`, "single source of truth — no duplicate field on all 33 jobs"; an own `category` wins only where the job "differs from its cadence" | SD-10, SD-46 |
| IS-023 | CRG L50-53 | four ways to see that a job ran: heartbeat row, marker file, "log_marker = a success token grepped from a log", "none = not verifiable" | SD-05, SD-10, JR-07, JR-36, IC-15 |
| IS-024 | CRG L78-84 | field comments: `weekday` 0 to 6; `day_of_month` "1..28 (monthly cadence)"; `heartbeat_required` "default = monitored"; `excluded_reason` "why a job is intentionally not monitored" | SD-10 |
| IS-025 | CRG L85-92 | `enabled`: "generated into canonical + drift-checked only if true"; `personal_tooling`: "absence severity WARN"; `cron_expression`: "AUTHORITATIVE for generation" | SD-03, CW-09, SD-32, IC-19 |
| IS-026 | CRG L116-117 | `due_time`: "Leading HH:MM of the schedule, or None for intraday/hourly/no-time" | SD-03, SD-40 |
| IS-027 | CRG L132-142 | the expected signal follows `monitored`; "A missing marker is reported as 'no signal' (informational), never a false CRITICAL" | JR-13, JR-36, CW-30, IC-15 |
| IS-028 | CRG L151-153, L157-161 | the officer's settings: "counter window start (reset)", "earliest the EOD report fires", "fire +N min after the last expected job" | SD-10, SD-43 |
| IS-029 | CRG L162-166 | the grace: "A genuinely missed job (due > grace ago) still flags" | CW-30 |
| IS-030 | CRG L179-181 | a missing holiday file: weekday check, "never crash the registry on a missing calendar" | JR-03, SD-40 |
| IS-031 | CRG L254, L268-273 | "True if `job` is scheduled to run on date `d`"; the last due time leaves out the officer's evening run and private tools | SD-04, SD-40 |
| IS-032 | CRG L279-282 | when the evening report should fire: "Used to derive the crontab line and as the report's cut-off `before_time`" | SD-10 |
| IS-033 | CRG L296-301 | "Monitored jobs that are due on `d`" are "the set check_cron_drift should find a heartbeat for" | SD-04, JR-12, IC-03 |
| IS-034 | CRG L209-211, L221-225 | the loader refuses a file without `jobs`, a weekly job without `weekday` and a monthly one without `day_of_month` | SD-01, SD-35 |
| IS-035 | GEN L5-10 | the registry is "the SINGLE EXECUTABLE SOURCE OF TRUTH"; `--selftest` "is the migration gate that must be GREEN before auto-install is ever armed" | SD-01, SD-30, SD-37 |
| IS-036 | GEN L12-14 | the output depends only on the registry and fixed constants, "so the equality guard never rejects a valid push" | SD-07, SD-36, IC-02 |
| IS-037 | GEN L16-22 | "enabled : only enabled jobs are generated + drift-checked" | CW-09, CW-17, SD-32, IC-19 |
| IS-038 | GEN L24-28 | the modes, among them "--check --crontab FILE diff generate(registry) vs live (bidirectional)" | SD-10 |
| IS-039 | GEN L177-182 | the crontab's header: "GENERATED ARTIFACT. DO NOT HAND-EDIT"; "A pre-receive guard rejects a hand-edited canonical; the daily drift-check compares the live `crontab -l` against this (bidirectional)" | SD-07, CW-08, CW-09, IC-02, IC-19 |
| IS-040 | GEN L184-188 | FIX-189: bash and exported settings; markers "let the Cron Officer read shell/ unmonitored jobs at EOD"; "All times IST" | SD-05, SD-08, SD-31, JR-35, JR-43 |
| IS-041 | GEN L336, L350, L354-355 | the gate: "zero drops; the only addition is sentinel_retention" | SD-37 |
| IS-042 | GEN L387-392 | ASCII and LF "so the pre-receive byte-equality guard holds cross-platform" | SD-07, SD-36, IC-02 |
| IS-339 | GEN L250-251 | `--bootstrap`: "STOP on any registry job that has no live line" | SD-10 |

### 2.3 The officer and the renderer

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-050 | OFF L5-8 | the officer reports from the registry, "the single source of truth", and the heartbeat table, "the execution record"; "Does NOT poll — per-job alerts are emitted by the jobs themselves" | JR-14, CW-42 |
| IS-051 | OFF L10-14 | "Morning schedule for today (04:55 daily)"; "completed / failed / missed (18:30 Mon-Fri)"; `--check-change` compares the registry with the live crontab | CW-03, CW-17, CW-19, IC-05 |
| IS-052 | OFF L52-65 | the list of deferred jobs is empty since 29-Aug-2026: "A NAME HERE IS A MONITORING BLIND SPOT, NOT A COSMETIC BADGE" | CW-43 |
| IS-053 | OFF L68-71, L924 | the pre-flight gate is a "hook STUB"; "will later wire the real completion signal" | CW-05, CW-19 |
| IS-054 | OFF L75-86 | the security watcher writes "every ~60s pass"; a file older than 5 minutes or missing means "likely DOWN" | CW-32 |
| IS-055 | OFF L154-158 | the e-mail line: "so a dead email channel (SMTP 535) is VISIBLE in the Officer even when every job's execution heartbeat is green" | CW-01 |
| IS-056 | OFF L176-178, L201-202 | "The Officer flags any functional_status outside this set"; "Anything that might be a real gap stays loud" | CW-01 |
| IS-057 | OFF L190-199 | SKIPPED as a status is counted by `build_eod_summary`; not benign are FAILED, MISSING, DEGRADED, UNKNOWN: "each means a real gap" | CW-01 |
| IS-058 | OFF L210-213 | `critical_miss` "is True if a CRITICAL job that was due (by now) has no heartbeat" | SD-09, CW-02, IC-04 |
| IS-059 | OFF L359-362 | a marker: "Fresh-today + rc 0 -> COMPLETED; rc!=0 -> FAILED"; "absent/stale -> NO_SIGNAL (informational, NEVER a false CRITICAL)" | JR-13, CW-30 |
| IS-060 | OFF L376-380, L402, L406-410 | the grace; "SUCCESS / PARTIAL / STARTED (Bug B self-row) -> completed"; "a genuinely missed job (due > grace ago) still returns MISSED" | JR-07, JR-08, CW-16, CW-30, IC-22 |
| IS-061 | OFF L424 | "detection_method none / log_marker (unimplemented) -> visibility only" | CW-30 |
| IS-062 | OFF L429-431 | "CRITICAL on any FAILED/MISSED or a stale security watcher"; "NO_SIGNAL and NOT_TRACKED never escalate" | SD-09, JR-08, CW-02, CW-32, IC-04 |
| IS-063 | OFF L437-439, L456 | the job list of the day is saved "for tomorrow's diff"; "never block the report on the change-log" | CW-19, CW-35 |
| IS-064 | OFF L461-465, L483 | the strategy table reads "the same values the running app loads"; "the briefing must never break on the table" | CW-20 |
| IS-065 | OFF L488-490, L726-727 | the pre-flight result: "Missing or stale (run_date != today) => NOT_RUN", which "escalates the briefing to CRITICAL (spec)" | CW-05, CW-34 |
| IS-066 | OFF L516-522 | the retention line is imported from the job, "so the report can never disagree with the code" | CW-36 |
| IS-067 | OFF L531-536 | the report's checks fail to "an UNKNOWN line"; "it must not become its own single point of failure" | CW-11, CW-35 |
| IS-068 | OFF L545-547 | the registry's hash "ties the live roster to its content" | CW-36 |
| IS-069 | OFF L563-565, L576 | live jobs outside the registry are listed, "never mutates the registry YAML"; "unparseable -> the drift-check owns it" | CW-41 |
| IS-070 | OFF L588-592 | the alert path: "Healthy = silent"; "a DEAD path escalates severity and rides the EOD email" | CW-04 |
| IS-071 | OFF L620-623, L647, L665 | the roster check (a) to (d); "a failing sub-check shows UNKNOWN, not a crash"; "none silently unmonitored"; "watch-the-watcher tier-1" | CW-08, CW-18, CW-35 |
| IS-072 | OFF L682-688 | "the full per-job report covering EVERY job due today (not just the monitored subset), each classified by its detection method" | CW-01, CW-03, CW-30 |
| IS-073 | OFF L786-791, L799 | Telegram "with MarkdownV2"; "parse_mode best-effort; plain still delivers if unsupported"; no bare sentinel | CW-07, CW-38 |
| IS-074 | OFF L812-820 | the routing: evening "clean HTML email (always) + Telegram"; briefing "post-ban CRITICAL -> Telegram + clean HTML email backup"; "Never raises" | CW-06, CW-38, IC-20, section 4 |
| IS-075 | OFF L838-842 | "a belt-and-suspenders backup so a critical briefing is never missed even if Telegram is down" | CW-38, section 4 |
| IS-076 | OFF L918-919 | on a non-trading day the briefing writes its heartbeat "so the EOD report doesn't flag it missed" | JR-01, JR-09, CW-31, IC-10, IC-16 |
| IS-077 | OFF L935-936 | Bug B: STARTED before the report "so the officer stops counting ITSELF as missed; a SUCCESS row lands at the end" | CW-06, CW-12, CW-31, IC-13 |
| IS-078 | RND L4-5, L14-16 | "PURE rendering for the Cron Officer's morning briefing + EOD report. No I/O, no DB, no network" | CW-19 |
| IS-079 | RND L30-38 | "due later today (briefing only)"; "Statuses that drive the headline CRITICAL severity"; RAN_UNVERIFIED is "needs attention", not "broken" | CW-18 |
| IS-080 | RND L60, L74-76, L111-112 | severity "INFO / WARN / CRITICAL"; the counts sum to the total, "no job falls into an uncounted bucket" | CW-04, CW-44 |
| IS-081 | RND L236-240 | the evening Telegram ends with the severity and "Full details → email" | CW-04 |
| IS-082 | RND L287, L379 | fixed text: "EOD report ≈", "18:50 IST" | CW-19 |
| IS-083 | RND L556-559 | the pre-flight banner names CRITICAL_FAILURE and "NOT RUN — investigate" | CW-04, CW-05, CW-34 |
| IS-350 | OFF L145, L870-871 | the reading function: "Latest heartbeat per job for `today` (IST)"; the option `--as-of-date`: "Simulate the report for YYYY-MM-DD (dry-run a market day on a non-market day)." | CW-21 |

### 2.4 The heartbeat helper, the alert policy, the drift check, the watchdog

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-090 | HBT L4, L66 | "record successful execution heartbeats"; "Call this at the END of a cron script after successful completion" | JR-05, JR-16, IC-13, IC-20 |
| IS-091 | HBT L24-31 | two statuses: "a delivery/artifact failure can no longer read as SUCCESS. The Cron Officer surfaces the two states separately via parse_functional_status()" | JR-05, CW-01, JR-38, IC-13 |
| IS-092 | HBT L45-46 | the parser is "used by the Cron Officer to show functional vs execution" | CW-01 |
| IS-093 | HBT L70, L77-78 | "SUCCESS (default) / PARTIAL / FAILED / SKIPPED"; "True if heartbeat was recorded, False on error (never raises)" | JR-04, JR-34, IC-13 |
| IS-094 | HBT L105-107 | the timer's example sets "PARTIAL" and "some warning" | JR-32 |
| IS-095 | HBT L110-113 | with `alert=True`: "FAILED always; SUCCESS only for jobs marked critical in the registry" | SD-09, JR-16, JR-33, IC-04 |
| IS-096 | HBT L171, L173 | "alerting must never affect the job's exit"; "don't suppress exceptions" | JR-16, JR-32, JR-33 |
| IS-097 | HBT L182-190 | "holiday guard for market_day_only jobs"; a SKIPPED row and an early end; "Falls back to a plain weekday check if the holiday calendar is unreadable" | JR-09, JR-30, JR-31, IC-12, IC-16 |
| IS-098 | `alerts/cron_alerts.py` L4-17 | the policy: FAILED of a critical job CRITICAL, of another ERROR; SUCCESS of a critical job INFO, of another silent; "SKIPPED / PARTIAL -> silent" | SD-09, CW-02, JR-33, IC-04 |
| IS-099 | `alerts/cron_alerts.py` L37-43 | an unreadable registry is not the answer no: "'I don't know' is not 'no'" | JR-33 |
| IS-100 | `utils/holiday_guard.py` L9-12 | "Returns False for Saturday/Sunday regardless of holiday list"; "Raises FileNotFoundError if the holiday YAML is absent" | JR-03, IC-12 |
| IS-101 | DRF L5-9 | "run daily at 18:00 IST"; every monitored job due today must have a heartbeat; "cron_officer_eod is monitored, so this pass already watches the Officer: drift-check -> Officer tier-1" | JR-14, CW-03, CW-10, IC-17, IC-23 |
| IS-102 | DRF L11-19 | the live crontab against the registry, "BIDIRECTIONAL"; "a live line that no longer parses -> CRITICAL (cannot verify)"; "normalization cannot hide it" | CW-08, CW-09, CW-33, IC-19 |
| IS-103 | DRF L21-22, L214-215 | "RECORDS ITS OWN heartbeat at the end so the Cron Officer / systemd watchdog can assert the drift-check itself ran" | CW-39, IC-21 |
| IS-104 | DRF L48-49, L61-66 | F3: the check follows the officer's way of detection, "MIRRORING the Cron Officer" | JR-12, CW-16, CW-37 |
| IS-105 | DRF L104-105 | "Set-based, so line ORDER is ignored" | CW-09, CW-33 |
| IS-106 | DRF L168-169 | the good message: "Cron integrity OK: live == registry; all due heartbeats present." | CW-08 |
| IS-107 | DRF L229-234 | S1: "FAILS OPEN (weekday fallback on any calendar error) so a trading day is never skipped"; "drift is still checked every trading day"; "Guard here, not in main(), so a manual drift check on any day still works" | JR-02, JR-03, JR-30, IC-11, IC-12, IC-23 |
| IS-108 | WDG L5-9 | under systemd, not cron, "so it cannot fail the same way as the cron jobs it watches"; "if either is missing on a market day, it writes a CRITICAL sentinel" | SD-08, CW-10, CW-11, CW-12, CW-13, CW-14, CW-15, CW-40, IC-17, IC-18 |
| IS-109 | WDG L11, L72 | "1 = a watcher is down (sentinel written)"; the printed line "CRITICAL sentinel written" | CW-13 |
| IS-110 | WDG L38, L58, L62-65 | "market-day jobs; not expected Sat/Sun"; "Cron-independent alert"; the text tells the operator to look at "crond, /bin/bash, and .env on the VM" | CW-13, CW-15, CW-40, IC-18 |
| IS-325 | DRF L24-26; `tests/crash_test/scenarios/ct130.yaml` L26-28 | the drift check by hand is the command line: "python scripts/check_cron_drift.py"; a manual step: "Run: python3 scripts/check_cron_drift.py" | JR-02, IC-11 |

### 2.5 The hooks and the units

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-120 | PCM L2-4, L24 | "friction-remover so a normal commit never trips the pre-receive equality guard"; acts "when the registry or the generator changed in this commit" | SD-07, SD-34, IC-02 |
| IS-121 | PRE L2-8 | "NOT INSTALLED by default"; first a dry run, "then switch to enforcing once real pushes confirm zero false-rejects" | SD-07, SD-15, IC-02 |
| IS-122 | PRE L10-13 | "Rejects a push whose committed canonical != generate(committed registry), so a hand-edited deploy/cron/trading-system.cron (drift) is UN-PUSHABLE"; a limit on mass changes | SD-07, IC-02 |
| IS-123 | PRE L28-31, L45-46 | the market-hours guard: "Rejects a push during 09:15-15:30 IST so a deploy cannot swap code under a live session"; a missing guard file "FAILS OPEN" | SD-07 |
| IS-124 | POST L2-11 | "THIS IS THE LIVE HOOK"; it "runs on every push to main: checkout, then crontab auto-install" | SD-15, SD-33, IC-01 |
| IS-125 | POST L13-20 | "this file and the armed hook must stay byte-identical"; "Nothing auto-installs this file" | SD-33 |
| IS-126 | POST L22, L33-37 | "A crontab swap does NOT disrupt in-flight jobs"; on a difference "crontab NOT installed" | SD-06, SD-33 |
| IS-127 | `deploy/systemd/cron-watchdog.service` L1-8 | "NOT installed by default"; "assert cron_officer_eod + check_cron_drift ran today" | SD-15, CW-12, CW-15, CW-39, IC-21 |
| IS-128 | `deploy/systemd/cron-watchdog.timer` L1-4 | 19:30, "after cron_officer_eod 18:50 + check_cron_drift 18:00"; "Persistent=true catches a missed run after downtime" | CW-14, CW-40 |
| IS-338 | PRE L51 | the hook before a push lets a commit pass that lacks the registry: the "push doesn't touch cron" | SD-07 |

### 2.6 Job programs: stated times, guards, exit codes, results

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-140 | `scripts/auto_refresh_token.py` L5-7, L32-34 | "Runs daily at 08:00 IST Mon-Fri via cron (after the 05:00 token cleanup)"; exit 0 with a SUCCESS heartbeat, exit 1 with a FAILED one | SD-13, SD-44, IC-05, IC-09 |
| IS-141 | `scripts/wal_checkpoint.py` L4-12 | meant for 16:00; the crontab line it gives is "0 10 UTC = 15:30 IST + 30 min = 16:00 IST; adjusted for UTC+5:30" | SD-13, IC-05 |
| IS-142 | `scripts/capture_metrics_baseline.py` L23-29 | "*/5 9-15 * * 1-5 capture snapshot"; "0 16 * * 1-5 --summarize (after market close)" | SD-13, IC-05 |
| IS-143 | `scripts/system_manager.py` L5-7 | "runs at 18:45 IST (after the Cron Officer EOD at 18:30)" | SD-13, SD-45, IC-05 |
| IS-144 | `scripts/reconcile_pnl.py` L9-11 | "Run by cron at 16:15 IST" | SD-13, IC-05 |
| IS-145 | `scripts/gemini_log_review.py` L12-18 | a crontab line for 16:35; exit "2 -- no logs to review (empty day)" | SD-13, JR-08, IC-05, IC-14 |
| IS-146 | `scripts/fetch_fno_ban.py` L10 | "Runs daily at 08:35 IST (before market open)" | SD-45 |
| IS-147 | `scripts/eod_verify.py` L4-8, L32-35, L238 | "Runs at 15:55 IST after cleanup"; exit "2 -- ISSUES_FOUND (a real problem — so cron/monitoring catches it; M-SC1 fix)" | JR-05, JR-11, SD-45, JR-39, IC-14 |
| IS-148 | `scripts/liveness_probe.py` L18-21, L32-38 | "Every 5 minutes across the window, on trading days only"; "raise ONE CRITICAL"; "ALARM anything else -- an unexpected death" | SD-45 |
| IS-149 | `scripts/liveness_probe.py` L48 | "0 = probed (alarmed or not); 1 = the probe itself could not run." | JR-11 |
| IS-150 | `scripts/backup_evidence.py` L30-31, L37-41 | a source that shrank: "the run fails loudly (rc 1)"; "Never raises into cron: rc 0 = ok, rc 1 = at least one file failed" | JR-07, IC-15 |
| IS-151 | `scripts/reconstruct_excursions.py` L4-5, L28-35 | runs "AFTER the 15:40 candle backfill"; "OK_WITH_NOTES iff skipped>0"; exit "0 for OK / OK_WITH_NOTES; 1 for FAILED" | JR-15, JR-39 |
| IS-152 | `deploy/tools/claude/README.md` L12-13, L20 | the lines of the private tool stand in "deploy/cron/trading-system.cron"; "heartbeat lines are in the PERSONAL TOOLING section" | SD-14, IC-08 |
| IS-153 | `strategies/control.py` L6-7; `scripts/strategy_status.py` L4-6; `signals/signal_processor.py` L957-958 | the strategy table and the entry gate use one resolver: "so the gate and the displayed table can NEVER disagree", "NEVER disagree with live behaviour", "so the table can never disagree" | CW-20 |
| IS-154 | `docs/CONFIG_GUIDE.md` L637-640 | the 09:20 briefing shows the verdict "computed by the exact same logic the live entry gate uses, so the table never lies" | CW-20 |
| IS-155 | `scripts/reconstruct_excursions.py` L346-350 | the lock: "Single-instance file lock (PID-based, stale-aware). Returns False if a live instance already holds it." | JR-15 |
| IS-156 | `scripts/preflight/autofix.py` L4-14, L92-95 | the repairs of the pre-flight: "Every fix is idempotent + has a timeout (default 30s)"; "a stray slow fix finishing late is harmless" | SD-11, section 4 |
| IS-326 | `scripts/monitoring_canary.py` L203-205, L336-337 | a restart loop is a jump of the counter "since the previous canary run"; a path that is down is recorded "as functional-degraded so it never reads as clean" | JR-18 |
| IS-327 | `scripts/forward_shadow_record.py` L48-51; `docs/MASTER_PENDING_01-Aug-2026.md` L1995; `docs/audit/EVENING_OPERATOR_CARD_05-Aug-2026.md` L561-564; `tests/unit/test_n907_forward_shadow_encoding.py` L12-15, L22-23 | the shadow recorder: its output "CANNOT BE REGENERATED, so a missed day is a permanent hole"; "NEVER RUN MANUALLY"; "A gap is a loss; a manufactured day is a CORRUPTION" | JR-02, JR-10, IC-11 |
| IS-328 | `signals/webhook_receiver.py` L819-823; `scripts/forward_shadow_record.py` L172-182; `docs/audit/silent_failure_gaps_2026-07-25.md` L208, L216-218 | a heartbeat that fails is swallowed on purpose: "Observability must never be able to break the thing it observes", "so a heartbeat failure can never turn a clean empty day into a failure"; since 25-Jul-2026 "A MISSING forward_shadow_record HEARTBEAT MEANS DEAD" | JR-04, JR-08 |
| IS-331 | `scripts/capture_metrics_baseline.py` L344-347 | "this ONE script backs TWO registry jobs"; the skip "must be attributed to the job that actually ran, or the heartbeat would land under the wrong name" | JR-12 |
| IS-332 | `docs/SYSTEM_MAP.md` L1380; `tests/unit/test_control_tower_phase1d.py` L99-109; `scripts/premarket_healthcheck.py` L3-9; `signals/webhook_receiver.py` L809-817 | the other heartbeat names: `control_tower_size_logger` "is REPLACED by `control_tower`"; the health check is "DEPRECATED: subsumed by scripts/preflight (Phase A)"; `pb01_capture` is "one cron_heartbeat row per EOD alert" | JR-12 |
| IS-340 | `scripts/preflight/orchestrator.py` L8-11, L235-237; `scripts/preflight/deliver.py` L9-12 | "ALERT-ONLY": the marker says "did pre-flight run", not "did the system pass"; critical findings "go to the report/sentinel/alert, not the exit code"; the status of a clean run of phase A or B "surfaces in the Cron Officer briefing banner" | CW-05 |
| IS-349 | `scripts/preflight/report.py` L414 | the result file of the pre-flight: "overall = worst across the phases run so far (this phase's view)" | CW-05 |
| IS-351 | `scripts/fetch_daily_candles.py` L229-232; `scripts/reconcile_positions.py` L356-358 | FIX-180, the programs' own weekend check leaves out a run with an explicit date: "Explicit historical fetches (--backfill or a date arg) are allowed any day"; "explicit --date backfills are unaffected" | JR-02, IC-11 |

### 2.7 The schema and the store

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-160 | `core/schema.sql` L1015-1017 | `cron_heartbeat`: "Records successful cron job executions. Each cron job writes a row on success"; "Used by scripts/check_cron_drift.py to detect missing heartbeats" | JR-05, IC-07, IC-13 |
| IS-161 | `core/schema.sql` L1023 | the statuses "SUCCESS / PARTIAL / FAILED" | IC-13 |

### 2.8 The configuration guide, the maps and the project descriptions

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-170 | `docs/CONFIG_GUIDE.md` L481-486 | the registry is "the authoritative list of all cron jobs"; the crontab "is generated from this file"; "never hand-edit the crontab" | SD-02, SD-11, SD-30, SD-38 |
| IS-171 | `docs/CONFIG_GUIDE.md` L488-489 | to change a job: edit, regenerate, then install by hand with "crontab deploy/cron/trading-system.cron" | SD-14, IC-01 |
| IS-172 | `docs/CONFIG_GUIDE.md` L491-492 | "critical: true" means "a SUCCESS run also alerts (and FAILED always alerts)" | SD-09, JR-13, CW-02, IC-04 |
| IS-173 | `docs/CONFIG_GUIDE.md` L493 | "market_day_only: true" means "the script self-skips on NSE holidays (emits a SKIPPED heartbeat)" | SD-10, JR-01, JR-09, JR-31, IC-16 |
| IS-174 | `docs/CONFIG_GUIDE.md` L494-495 | `cadence` "drives 'is it due today'"; "the Cron Officer / drift checker expect a heartbeat when due" | SD-03, SD-04, SD-05, JR-07, IC-15 |
| IS-175 | `docs/CONFIG_GUIDE.md` L497-500 | FIX-189: without bash and `. ./.env` "every job dies silently. Enforced by a unit test" | SD-08, SD-11, SD-31 |
| IS-176 | `docs/CONFIG_GUIDE.md` L502-504 | the holiday calendar: "Update it at year-end / when NSE revises the calendar" | JR-03, IC-12 |
| IS-177 | `docs/CONFIG_GUIDE.md` L516-517 | "7-day retention (cron 01:00 / 01:05 / 02:00)"; "DB row pruning + Sunday VACUUM" | SD-05, SD-41 |
| IS-178 | `docs/CONFIG_GUIDE.md` L535-536 | "every monitored cron emits a heartbeat"; the drift check and the officer "alert if an expected job goes silent" | JR-04, JR-07, JR-08, JR-13, CW-03, IC-15 |
| IS-179 | `docs/CONFIG_GUIDE.md` L537-539 | the system manager at 18:45 "can trip tomorrow's SOFT_KILL on a real violation" | SD-45 |
| IS-180 | `docs/chatgpt_project_clarification.md` L300-303 | the registry is "the executable source of truth for cron" | SD-30 |
| IS-181 | `docs/chatgpt_project_clarification.md` L310-312 | the live crontab "must NEVER be manually edited"; "post-receive auto-installs"; "Manual edits drift and get overwritten" | SD-14, IC-01 |
| IS-182 | `docs/SYSTEM_MAP.md` L427 | the hook installs the crontab only when it equals the generated text, "else WARNs + skips — self-protecting"; the comparison before a push is "DEFERRED — NOT installed" | SD-01, SD-06, SD-07, SD-33, IC-01, IC-02 |
| IS-183 | `docs/SYSTEM_MAP.md` L432-434 | any process that opens the database with newer code migrates it; the officer opens it "at 09:20 + hourly" | CW-19, IC-05 |
| IS-184 | `docs/SYSTEM_MAP.md` L612-647 | the list of scheduled jobs of that time, with `reports/daily_review.py` at 16:00 and the daily Excel report at 16:05 | SD-14, IC-06 |
| IS-185 | `docs/SYSTEM_MAP.md` L649-652 | "Self-maintaining": live equals canonical equals generated; "43 command-lines as of 29-Jun"; `check_cron_drift.py` "is the bidirectional content-pass drift check" | SD-14, SD-15, CW-09, SD-30, IC-06, IC-19 |
| IS-186 | `docs/SYSTEM_MAP.md` L660 | the alert watcher is one process that polls every 60 seconds by default | CW-38 |
| IS-187 | `docs/SYSTEM_MAP.md` L663 | the watchdog: "asserts cron_officer_eod + check_cron_drift both heartbeated today, else a CRITICAL sentinel"; it "can't fail the way a dead crond / broken shared-env cron would" | CW-12, CW-15, CW-40, IC-18 |
| IS-188 | `docs/SYSTEM_MAP.md` L411-421 | the four lines of the private tool are "in the live crontab only"; a new installation of the canonical file "would drop them" | SD-14, IC-08 |
| IS-189 | `docs/SYSTEM_MAP.md` L1417 | 23-Jun-2026: "single executable source of truth"; equality in four places; the comparison before a push: "arm later via dry-run"; "Until armed, post-receive still keeps a bad canonical off the live crontab — it just won't reject the push" | SD-01, SD-07, SD-30, SD-33, IC-01, IC-02 |
| IS-190 | `docs/SYSTEM_MAP.md` L1581-1586 | 21-Jun-2026: "Rama signed off the HTML samples"; "a broken/unwritable data_store/cron_marks dir does NOT alter the job's captured exit" | JR-35, CW-44, section 4 |
| IS-191 | `docs/SYSTEM_MAP.md` L1603-1613 | 20-Jun-2026: `build_report` "classifies EVERY job due today by detection method"; "missing → NO_SIGNAL, never a false CRITICAL" | JR-13, CW-01, CW-30 |
| IS-192 | `docs/SYSTEM_MAP.md` L1617-1619 | "EOD always emails; morning briefing emails during the ban, else Telegrams" | CW-38 |
| IS-193 | `docs/SYSTEM_MAP.md` L1973-1978 | 18-Jun-2026: "single source of truth, 30 jobs"; "Universal heartbeats via HeartbeatTimer(alert=True)"; a guard for holidays | JR-16, IC-15 |
| IS-194 | `docs/SYSTEM_MAP.md` L1983-1986 | FIX-189: under dash "the bare . .env in every market job failed"; the earlier proof "had only ever been exercised via a manual bash run" | SD-08, SD-11, SD-31 |
| IS-195 | `docs/SYSTEM_MAP.md` L1411 | 24-Jun-2026: the officer's CRITICAL briefing no longer leaves a raw sentinel; `_send_telegram_md` "now passes write_sentinel=False" | CW-38 |
| IS-196 | `PATHS.md` L605 | "`expected_heartbeat_jobs` now skips disabled jobs (no false MISSED for the retired daily_review)" | SD-04, IC-03 |
| IS-197 | `PATHS.md` L612-616 | generator, canonical file, live crontab equal; the generator's options "--gate", "--selftest", "--bootstrap", "--check"; the comparison before a push "would hard-reject a push whose canonical != generate"; its plan: "Arm: install + inject `CRON_GUARD_DRYRUN=1` (dry-run) → clear to enforce" | SD-07, SD-10, IC-02 |
| IS-198 | `PATHS.md` L247 | "44 command-lines" on 30-Jun-2026 | SD-14, IC-06 |
| IS-199 | `PATHS.md` L618 | the watchdog "asserts cron_officer_eod+check_cron_drift heartbeated → CRITICAL sentinel (cron-independent) if not" | CW-12, CW-39, IC-21 |
| IS-323 | `docs/chatgpt_project_clarification.md` L369; `ops/control_tower/runner.py` L95-100; `reports/daily_trade_review.py` L2884-2888; `docs/audit/batch_classification_16jul2026.md` L107, L191 | "no false alerts on non-trading days."; "FOUNDATION RULE — no real alerts on non-trading days"; the note of 16-Jul-2026 on the guard's weekday fallback: it "collides with the" rule "no real alerts on non-trading days" | JR-01, JR-03, JR-30, IC-10, IC-12 |
| IS-341 | `docs/SYSTEM_MAP.md` L1565, L1569-1570 | the pre-flight run is "ALERT-ONLY"; the officer's briefing "embeds a pre-flight banner"; "NOT_RUN/stale → briefing CRITICAL" | CW-05 |
| IS-342 | `docs/SYSTEM_MAP.md` L1405 | 24-Jun-2026: the time of the briefing "is a FIXED 09:20 (not wall-clock)"; the grace of two minutes; "A genuine miss (due > grace ago) still → MISSED → CRITICAL" | CW-02, CW-16, CW-19, IC-04, IC-22 |
| IS-343 | `docs/SYSTEM_MAP.md` L1410-1411; RND L289-291 | 24-Jun-2026: "full job list in email"; the briefing's Telegram text ends with "Full list → email" | CW-04, IC-24 |
| IS-344 | `docs/CONFIG_GUIDE.md` L16-21 | "Changes apply on the next service restart — NOT immediately."; the running process "keeps its old values until it restarts"; the service ends "at EOD (16:00 IST once flat)", "so an edit made in the evening is normally live by next morning" | CW-20 |
| IS-346 | `docs/SYSTEM_MAP.md` L1621 | 20-Jun-2026: "legacy `build_eod_summary`/`build_briefing` kept" | CW-01 |

### 2.9 Installation, operation and recovery documents

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-200 | `docs/phase_c_cutover_runbook.md` L30-35 | a retired job gets `enabled: false`; `expected_heartbeat_jobs` "now skips disabled jobs", so it is "never 'expected' → no false MISSED from the Cron Officer" | SD-04, IC-03 |
| IS-201 | `docs/phase_c_cutover_runbook.md` L40-42 | "the cron change deploys on push — Rama does not hand-edit the VM crontab" | SD-14, SD-33, IC-01, section 4 |
| IS-202 | `docs/phase_c_cutover_runbook.md` L65-67 | the operator is to watch the push output; on the warning "STOP and investigate line endings / registry drift — do not proceed" | SD-06 |
| IS-203 | `docs/phase_c_cutover_runbook.md` L136-140 | when `daily_report` is retired: set `enabled: false`, take it out of `_PENDING_REDESIGN_JOBS` and "remove the daily_report.xlsx _check(...) line in scripts/system_manager.py" | SD-12 |
| IS-204 | `docs/disaster_recovery.md` L199-206 | a new machine: regenerate, install, then the gate, "expect GATE PASS (zero drops)" | SD-37, IC-01 |
| IS-205 | `docs/disaster_recovery.md` L207-213 | the hook after a push; the comparison before a push "is intentionally NOT installed — arm later"; the watchdog's units are installed by hand | SD-07, SD-15, IC-02 |
| IS-206 | `docs/disaster_recovery.md` L216-218 | the four lines of the private tool "live in the live crontab only (not the canonical)" | SD-14, IC-08 |
| IS-207 | `docs/06_deployment_guide.md` L130-134 | "Install from the canonical cron file" by hand | SD-14, IC-01 |
| IS-208 | `docs/06_deployment_guide.md` L136-151 | a table of key jobs: token refresh 08:00, "Premarket healthcheck" 08:30, "EOD squareoff (via main.py)" 15:17, instrument refresh on Sunday 18:00 | SD-14, IC-05 |
| IS-209 | `DEPLOYMENT.md` L143-160 | installation by hand: "replaces the entire ubuntu crontab with the committed file" | SD-14, IC-01 |
| IS-210 | `docs/03_daily_operations_runbook.md` L15-22 | the morning's jobs, with the token refresh at 08:00 and the health check at 08:30 | SD-14, IC-05 |
| IS-211 | `docs/03_daily_operations_runbook.md` L77-93 | the evening's jobs, with "Daily review report" at 16:00 and "Daily report (excel)" at 16:05 | SD-14, IC-06 |
| IS-212 | `docs/first_day_live_runbook.md` L23, L104-107, L130 | "Verify crontab matches"; the report of 16:05 to be reviewed at once; "All cron jobs fired on schedule (check cron_heartbeat)" | SD-14, IC-06, IC-07 |
| IS-213 | `docs/RUNBOOK.md` L13 | "crontab -l / wc -l" with "expect 20+ lines" | SD-14, IC-06 |
| IS-214 | `docs/RUNBOOK.md` L127-131 | the check of scheduled jobs: "system_events table for cron heartbeats"; "If missing: Check cron logs" | SD-14, IC-07 |
| IS-215 | `docs/expected_alarms.md` L92-100 | after a schema push every opener but the off-market start, "the ~33 heartbeat-writing crons" included, "refuses and aborts by construction"; "It self-heals at the next off-market 08:15 boot" | JR-04, CW-11, JR-42 |
| IS-216 | `docs/expected_alarms.md` L219-245 | a private-tool job absent from the live crontab is a WARNING, any other CRITICAL, "a real scheduling gap"; four jobs were removed from the live crontab before the registry | SD-14, CW-33, IC-08 |
| IS-217 | `docs/expected_alarms.md` L459 | AD-2: "exit 2 is a business finding"; the timer maps it to FAILED, so "a correct job reports as broken"; retired by a project-wide rule for exit codes | JR-05, IC-14 |
| IS-218 | `docs/expected_alarms.md` L5-9 | the document "lowers the ALARM, never the CHECK" | context; no record |
| IS-219 | `docs/audit/MONDAY_POST_SESSION_CHECKLIST.md` L154-164 | the check of a day's jobs by the heartbeat table: "all expected jobs present and SUCCESS"; bad is "any expected job missing or FAILED" | JR-17, IC-07 |
| IS-348 | `docs/03_daily_operations_runbook.md` L30-38; `docs/05_incident_response.md` L206-209 | after a failed token refresh the operator has two ways by hand: on the PC the programs `zerodha_morning.bat` and `copy_token_to_vm.bat`, or "on VM directly" the job's own program: "PYTHONPATH=. python3 scripts/auto_refresh_token.py" | JR-10 |

### 2.10 Audit, hardening and decision notes of July and August 2026

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-220 | `docs/audit/audit_b_phase9_ops_phase10_security_16jul2026.md` L242-260 | "market_day_only is decorative on 20 of 25 scripts"; "30 jobs declare market_day_only: true"; "Each script must self-guard"; the officer and the system manager stand in the list of guarded scripts | SD-10, JR-01, IC-10 |
| IS-221 | `docs/audit/audit_b_phase9_ops_phase10_security_16jul2026.md` L262-266 | the fix: "enforce centrally, once"; the right skip is "status=SUCCESS + functional_status=SKIPPED" | JR-09, IC-16 |
| IS-222 | `docs/audit/s1s3s5_done_17jul2026.md` L9 | S1: "market_day_only enforced at the cron entry — 30/30 (was 16/30)" | JR-01, JR-02, IC-10, IC-11 |
| IS-223 | `docs/audit/s1s3s5_done_17jul2026.md` L35-43 | the guard in the generator was rejected: "Blast radius wildly disproportionate to the bug" | JR-30 |
| IS-224 | `docs/audit/s1s3s5_done_17jul2026.md` L53-67 | S1 is "waste-elimination, NOT a safety fix"; "The Officer never false-alarmed on holidays", because market-day jobs drop out of its list; wrongly skipping a trading day means "THE SYSTEM CANNOT TRADE" | JR-01, JR-30, IC-10 |
| IS-225 | `docs/audit/s1s3s5_done_17jul2026.md` L82-87 | `main()` "deliberately left unguarded so manual/ad-hoc runs on a non-trading day still work", for 14 jobs that it names (13 scripts) | JR-02, IC-11 |
| IS-226 | `docs/audit/s1s3s5_done_17jul2026.md` L93-103 | a missing calendar: "the job RUNS. A missing calendar can never starve the token"; the test is "an anti-decay pin: every market_day_only job must resolve to a guarded script" | JR-01, JR-03, IC-10, IC-12 |
| IS-227 | `docs/monitoring_prevention_checklist.md` L7-12 | class 1, "green heartbeat, dead work": "Every job carries an EXECUTION status AND a FUNCTIONAL status"; class 2: "a dead channel is a visible, machine-readable DEGRADED state, not silence" | JR-06, CW-06, CW-11, IC-20 |
| IS-228 | `docs/monitoring_prevention_checklist.md` L14-24 | seven items, "NO new cron/service ships to production without ALL of them": functional criterion, own heartbeat, alert path, second path, test, owner, monitoring class | JR-06, JR-11, CW-18, IC-15 |
| IS-229 | `docs/monitoring_prevention_checklist.md` L30-32 | the functional status is "surfaced by the Cron Officer (build_eod_summary) — including the F1 email-degraded state"; the drift check is "detection-method-aware" | CW-01, CW-37 |
| IS-230 | `docs/audit/monitoring_hardening_15jul2026.md` L58-67 | F2: "The Cron Officer surfaces (a) per-job functional issues and (b) the F1 email-degraded marker — so a dead SMTP is VISIBLE even when every execution heartbeat is green" | CW-01 |
| IS-231 | `docs/audit/monitoring_hardening_15jul2026.md` L71-90 | a functional criterion recommended for each monitored job, for example `eod_verify` "result == VERIFIED (not PENDING)" and the four AI jobs "`.md` has real content (not an API-failure placeholder)"; for the officer and the system manager "report generated **AND delivered** — surfaced now via the sentinel `.delivered` state + the F1 email-degraded marker (Officer)", with a further status "ENQUEUED" to be added; "Converting the tail is incremental" | JR-06, CW-01, CW-06 |
| IS-232 | `docs/audit/monitoring_hardening_15jul2026.md` L92-102 | F3: marker jobs were falsely reported as missing; "a marker job that genuinely didn't run is still flagged" | JR-36, CW-37, IC-15 |
| IS-233 | `docs/audit/alert_stream_fixes_26jul2026.md` L220-225 | the officer's evening report is sent "always"; the briefing's e-mail "only if ban-active or CRITICAL" | CW-38 |
| IS-234 | `docs/audit/alert_stream_fixes_26jul2026.md` L269-273 | for `system_manager_eod`, `monitored: true` means that the officer's evening report "flags it MISSED if it does not run — an active alarm on absence" | JR-07, JR-08, CW-03, CW-16, IC-22 |
| IS-235 | `docs/audit/migration_on_open_rule_14jul2026.md` L46, L59 | the officer "runs 09:20 (5 min after open) and hourly" | CW-19, IC-05 |
| IS-236 | `docs/audit/migration_on_open_rule_14jul2026.md` L65-73 | only the start of the trading process may migrate; every other process must "FAIL LOUDLY"; "one loudly-missed research day beats a silent mid-session migration on the live DB" | JR-04, CW-11, JR-42 |
| IS-237 | `docs/audit/silent_failure_gaps_2026-07-25.md` L48-54 | a missing database in `daily_report` "looks identical to 'cron never fired'"; a monitored job without a heartbeat "shows as PENDING to the Cron Officer" | JR-04, CW-16, CW-19, IC-22 |
| IS-238 | `docs/audit/silent_failure_gaps_2026-07-25.md` L62-73 | the shadow recorder's early end without rows writes "NOTHING": "the zero-signal day is genuinely uninstrumented" | JR-08 |
| IS-239 | `docs/audit/system_health_audit_15jul2026.md` L56-72 | "the EOD report jobs write a heartbeat SUCCESS independently of whether the email/sentinel actually delivered. Heartbeat ≠ delivery. This is the root monitoring gap" | CW-01, CW-06, IC-20 |
| IS-240 | `docs/audit/pre_receive_hook_investigation_20jul2026.md` L9-18 | the comparison before a push "WOULD FALSELY REJECT EVERY PUSH"; "a trailing-newline bug in the hook's own shell comparison" | SD-07, IC-02 |
| IS-241 | `docs/audit/pre_receive_hook_investigation_20jul2026.md` L115-119 | "One-line fix direction (NOT applied — out of scope)" | SD-07 |
| IS-242 | `docs/decisions/ACTIONS_not_decisions.md` L19 | "DO NOT arm as-is"; "Needs a one-line fix + a CRON_GUARD_DRYRUN=1 soak first" | SD-07, IC-02 |
| IS-243 | `docs/decisions/ACTIONS_not_decisions.md` L239-262 | the evening push with a schema change stops the jobs that open the database; "Not decided, not built"; the evening report that was lost on 27-Jul-2026 is "regenerable (derived from the DB)" | CW-11, CW-21 |
| IS-244 | `docs/audit/liveness_alarm_17jul2026.md` L40-45 | the canary and the liveness probe are two jobs, "Different cadence, different job" | JR-37 |
| IS-245 | `docs/audit/liveness_alarm_17jul2026.md` L265-274 | an operator's stop without a kill "will alarm", "Deliberate"; a process that hangs is "the canary's / Cron Officer's territory" | JR-11 |
| IS-246 | `docs/design/classification_leakage_06aug2026.md` L54-62 | "Reserve EXIT CODES for PROCESS HEALTH. Publish BUSINESS FINDINGS through STRUCTURED STATUS FIELDS."; "a job that did its job correctly reports as broken" | JR-05, IC-14 |
| IS-247 | `docs/design/classification_leakage_06aug2026.md` L68-70, L80 | how many other jobs do so "is NOT measured here"; "a design entry awaiting Rama's ruling" | JR-05, section 4 |
| IS-248 | `docs/campaign_practices.md` L876-892 | the exit code's defect is "that NOBODY OWNS IT"; "The rule asks for a DECLARATION, not a split" | JR-05, IC-14 |
| IS-249 | `docs/campaign_practices.md` L1684-1687 | the live crontab equalled the canonical file on 06-Aug-2026; it cannot be proved that live "had not drifted BEFORE the push and been silently repaired by the auto-install" | SD-15 |
| IS-250 | `docs/approvals/cron_officer/20-Jun-2026/README.md` L3-10, L17-19; `docs/approvals/cron_officer/20-Jun-2026/sample_morning_briefing.html` L1 | "Rama signed off on these exact designs"; the briefing of 09:20 and the report of 18:50 "on a clean day (all jobs OK)"; the sample of the briefing has lists of completed and pending jobs only; the third file is "A real dry-run rendered on the VM database, as-of Fri 19-Jun (17 done / 3 missed / 1" | JR-17, CW-04, CW-07, CW-44, IC-05, IC-24, section 4 |
| IS-251 | `docs/decisions/09_prune_retention.md` L43 | 25-Jul-2026, the decision on the pruning of rows of `signals` by the 15:50 job: "NO cron change" | SD-41 |
| IS-324 | `docs/audit/sweep_done_17jul2026.md` L183-190 | 17-Jul-2026: whether "nothing to do" is a good result is "a judgment about alert semantics"; `daily_trade_review` escapes a false issue "only because the Officer self-guards and doesn't run on holidays" | JR-01, IC-10 |
| IS-329 | `docs/audit/monday_post_session_results_20jul2026.md` L322-330 | 15-Jul-2026: `eod_cleanup` "crashed and wrote no heartbeat at all — so it appears as *MISSED*, never as *FAILED*"; "A failure that leaves no failure record"; earlier on that day a SUCCESS row of "a separate invocation" | JR-08, JR-14 |
| IS-330 | `utils/instance_lock.py` L17-24; `docs/audit/batch3_done_17jul2026.md` L189-197 | 17-Jul-2026, the lock of the trading process: "a stale lock file naming a **recycled PID** refuses a legitimate start"; "PIDs are recycled"; since then the number is "informational only" there | JR-15 |
| IS-333 | `docs/audit/full_system_audit_04july2026.md` L162; `docs/audit/integrity_audit_2026.md` L2799 | M-SC1: on ISSUES_FOUND `eod_verify` "exits 0, writes a SUCCESS heartbeat, and only alerts at INFO; the Cron Officer sees a healthy job while a real EOD breach is downgraded"; later "STANDS + WORSE", "heartbeats stay SUCCESS" | JR-05, IC-14 |
| IS-334 | `docs/audit/integrity_audit_2026.md` L3088-3092, L3270-3271, L3289 | 01-Aug-2026: the hook before a push "remains UNARMED and must stay so as-is"; "DO-NOT-ARM"; the hook after a push equal to its file | SD-07, SD-15, IC-02 |
| IS-335 | `docs/audit/pre_receive_hook_investigation_20jul2026.md` L169-172 | 20-Jul-2026: the drift check "alerts daily at 18:00 on live-vs-registry drift"; the hook after a push "already refuses to install a drifted crontab" | SD-06 |
| IS-336 | `docs/audit/integrity_audit_2026.md` L3272-3276 | 01-Aug-2026: the hook "prints a WARNING to the PUSH OUTPUT only"; a crontab that differs "would deploy code but keep the OLD crontab with no persistent alert" | SD-06 |
| IS-337 | `docs/audit/audit_05jul2026.md` L196-197 | 05-Jul-2026, under "Gaps": "No schema validation for" `cron_registry.yaml`, "generator round-trip is the only structural check" | SD-01 |
| IS-347 | `docs/audit/deploy_done_15jul2026.md` L101; `docs/audit/integration_deploy_15jul2026.md` L133-135 | what the operator is to see after the deployment of 15-Jul-2026: "Cron Officer shows FUNCTIONAL status (F2)"; "functional status visible in the Cron Officer" | CW-01 |

### 2.11 The original design, the assumptions, the crash-test documents

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-260 | `docs/v2_design_spec.md` L242 | a daily review "Triggered by cron at 16:05 IST" | SD-14, IC-06 |
| IS-261 | `docs/web_claude/05_deployment/step3_systemd_and_firewall.txt` L185-196 | the token file is deleted at 05:00 so that the system "forces fresh login"; "1-5 = Monday-Friday" | IC-09 |
| IS-262 | `docs/web_claude/01_module_instructions/consolidated_module_41_with_context.txt` L317-319 | "SU18 — Token cleanup (documentation only, not code)", Monday to Friday | IC-09 |
| IS-263 | `docs/SYSTEM_ASSUMPTIONS.md` L16 | assumption A10: "Cron runs on schedule (crontab reliable)"; if false "EOD jobs missed"; "PENDING_VM" | JR-10, JR-17 |
| IS-264 | `docs/web_claude/07_crash_test/01_framework_bible.md` L508-512 | a dead part that is not critical "(telegram, cron): continue with degraded mode" | CW-15 |
| IS-265 | `docs/web_claude/07_crash_test/01_framework_bible.md` L554 | cron dead: "Jobs missed, detected at 18:00" | CW-15, IC-18 |
| IS-266 | `docs/web_claude/07_crash_test/02_scenario_catalog.md` L780-782 | scenario 130, a job that fails silently: "Missing heartbeat detected. Telegram alert." | CW-15 |
| IS-267 | `docs/web_claude/07_crash_test/03_detailed_scenarios.md` L1346-1356 | scenario 102: "check_cron_drift detects missing heartbeat → Telegram alert"; "Cron drift detection catches missing jobs" | CW-15, IC-18 |
| IS-268 | `docs/web_claude/07_crash_test/03_detailed_scenarios.md` L1358-1366 | scenario 103: a metrics run beside heavy signal processing: "No DB lock contention" | JR-17 |
| IS-269 | `docs/web_claude/07_crash_test/00_index_and_addendum.md` L301-305 | the check of scheduled jobs through the table `system_events`: "table for cron heartbeats" | SD-14, IC-07 |
| IS-270 | `docs/archive/CRON_FIX_2026_05_18.md` L3-26 | the daily report's line failed until a change of folder was put in front: "Working directory wasn't set to project root" | SD-31 |
| IS-271 | `docs/foundation_engineering_rules.md` L203-214 | rule 3.6, the lock file: "Before script execution"; "If lock exists": "Stop execution."; "Already running"; "Prevents double execution and race conditions." | JR-10, JR-15 |
| IS-345 | `docs/web_claude/07_crash_test/03_detailed_scenarios.md` L1601; `docs/crash_test_info_04jun2026.md` L41, L674 | the crash test, scenario 117: "weekend: only check_cron_drift (daily)"; the list of jobs: "18:00 IST daily", "30 12 * * *" | CW-03, IC-23 |

### 2.12 Test names and test texts (none was run)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-280 | `tests/unit/test_s1_market_day_guard.py` L139-150, L176-180 | "EVERY job declaring market_day_only resolves to a script that actually calls a holiday guard"; "test_every_market_day_only_job_is_actually_guarded" | JR-01, IC-10 |
| IS-281 | `tests/unit/test_s1_market_day_guard.py` L124-125 | "The guard belongs at the CRON entry, not in main(): a manual recovery run" | JR-02, IC-11 |
| IS-282 | `tests/unit/test_s1_market_day_guard.py` L15-26 | "A NORMAL TRADING DAY MUST NEVER SUPPRESS auto_refresh_token"; "the guard FAILS OPEN" | JR-03, JR-30, IC-12 |
| IS-283 | `tests/unit/test_cron_registry.py` L109, L118, L122, L128, L150 | FIX-189: "test_shell_is_bash", "test_no_bare_dot_env_sourcing", "test_every_sourcing_line_uses_allexport" | SD-31 |
| IS-284 | `tests/unit/test_cron_registry.py` L191, L196, L203, L212, L218 | when a job is due: "test_market_day_skips_nse_holiday", "test_weekly_only_on_weekday" | SD-40 |
| IS-285 | `tests/unit/test_cron_registry.py` L244 | "test_eod_officer_excluded_at_1800_drift_check" | CW-10, IC-17 |
| IS-286 | `tests/unit/test_cron_registry.py` L250-262 | "test_phase_c_cutover_expectations" (29-Aug-2026): "a retired job left marked monitored would be reported MISSED every single day" | SD-04, SD-42, IC-03 |
| IS-287 | `tests/unit/test_generate_crontab.py` L80-81, L96-97, L117-118 | "compose(parse(line)) == line, byte-for-byte, for every variant"; a reordered line "must NOT parse as a valid python job" | SD-37 |
| IS-288 | `tests/unit/test_check_cron_drift_content.py` L35, L41, L52, L98, L109 | "test_no_drift_when_live_equals_generate", "test_enabled_absent_is_critical", "test_live_not_in_registry_is_unregistered", "test_unparseable_live_line_is_critical" | CW-33 |
| IS-289 | `tests/unit/test_f3_cron_drift_markers.py` L29, L50 | "test_marker_job_with_fresh_marker_not_flagged", "test_marker_job_without_marker_is_still_flagged" | CW-37 |
| IS-290 | `tests/unit/test_f2_functional_status.py` L42, L54, L64 | "test_record_heartbeat_execution_and_functional_are_independent", "test_officer_surfaces_email_delivery_degraded" | CW-01, JR-38 |
| IS-291 | `tests/unit/test_cron_officer.py` L128, L138, L144, L150, L162 | the grace: "test_just_due_no_heartbeat_within_grace_is_pending", "test_genuine_miss_past_grace_still_missed" | CW-30 |
| IS-292 | `tests/unit/test_cron_officer_revision.py` L173, L186, L193, L204, L279 | "test_monitored_job_missing_heartbeat_escalates", "test_pending_redesign_set_is_empty_and_suppresses_nothing", "test_severity_logic" | CW-02, CW-43 |
| IS-293 | `tests/unit/test_cron_officer_phase3.py` L49, L67, L77, L110, L145 | "test_auto_discover_synthetic_and_no_yaml_writeback", "test_status_counts_sum_to_total", "test_roster_integrity_dead_alert_path_is_loud", "test_build_report_survives_roster_failure" | CW-35, CW-41, CW-44 |
| IS-294 | `tests/unit/test_cron_officer_preflight_banner.py` L23, L29, L66 | "test_banner_not_run_red", "test_summary_stale_is_not_run" | CW-05, CW-34 |
| IS-295 | `tests/unit/test_cron_alerts.py` L28-53, L76, L124, L132 | "test_failed_critical_is_CRITICAL", "test_success_critical_is_INFO", "test_success_noncritical_is_silent" | JR-33 |
| IS-296 | `tests/unit/test_cron_heartbeat_contract.py` L51, L79 | "test_record_heartbeat_signature_is_locked" | JR-41 |
| IS-297 | `tests/unit/test_migration_guard.py` L70, L80, L91, L103 | "test_non_boot_opener_refuses_pending_migration", "test_blocked_migration_fires_critical_sentinel" | JR-42 |
| IS-298 | `tests/unit/test_liveness_probe.py` L68, L103, L139 | "test_fires_on_the_17jul_outage", "test_silent_on_nse_holiday", "test_dedup_one_alarm_across_many_probes" | JR-37 |

### 2.13 Approved project records and Rama's recorded answers

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-310 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1409 | Rama, 11-Nov-2026 (A03-45): the legacy intent OPEN; input for the new system: "Manual operator runs must not be silently skipped" | JR-02, JR-14 |
| IS-311 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1409 | Rama's additional input of the same day: an end-of-day operational execution report; "never SUCCESS without a valid completion signal"; "Carried to A16 and A14 as an agreed Phase 2 input, not raised again" | JR-05, CW-06 |
| IS-312 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1484 | Rama, 11-Nov-2026 (A03-50): the legacy intent OPEN; input for the new system: "one declared completion signal for each scheduled job, actually produced by the job, distinguishing success, failure and missed execution" | JR-07 |
| IS-313 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1469 | Rama, 11-Nov-2026 (A03-49): the legacy intent OPEN; accepted input: "a failed drill must never be recorded as SUCCESS" | JR-06 |
| IS-314 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L989 | Rama, 10-Nov-2026 (A03-17): the legacy intent OPEN; accepted input: "Each status field has one explicit, authoritative list of allowed values" | JR-09 |
| IS-315 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L884 | Rama, 10-Nov-2026 (A03-10): the legacy intent OPEN; accepted input: a run directed to a copy "writes no heartbeat or other record to the live database" | JR-14 |
| IS-316 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2882, L2897 | Rama, 17-Nov-2026 (A05-50, A05-51): the legacy intent OPEN; accepted inputs: "Report a distinct PARTIAL status, not plain SUCCESS", "Zero successful fetches should be FAILED, with a clear alert and no success heartbeat" | JR-05, JR-06 |
| IS-317 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2927 | Rama, 17-Nov-2026 (A05-53): the legacy intent OPEN; accepted input: "Use one authoritative completion record written by the after-close job itself" | CW-16 |
| IS-318 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L3553 | Rama, 19-Nov-2026 (A06-36, the `pb01_capture` heartbeat and the retention of the table): "OPEN for all"; no input for the new system | JR-12 |
| IS-319 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L4330 | Rama, 29-Nov-2026 (A08-02, runs by hand of the backfill): "C; no reading or intent is inferred"; accepted input: "two explicit, unambiguous modes" | JR-02 |
| IS-320 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1560 | Rama, 13-Nov-2026 (A04-01), background on how the system was run, not an answer: "the system created the token headlessly at about 08:15 IST on each trading day"; "a cron job deleted the token file at 05:00 IST the next morning" | SD-44, IC-09 |
| IS-321 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L187, L659 | Rama (A01-09, 05-Nov-2026; A02-16, 09-Nov-2026) on a missing or broken holiday file and on a file for the current year only: "I do not remember which reader was meant to win"; "Keep all five OPEN" | JR-03 |
| IS-322 | `NEW:doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A07_STRATEGIES_SCREENING_FILTERING_AND_TRADE_DECISION/A07_RECONCILED_TOPIC_RECORD_2026-11-25.md` L793 | Rama, 25-Nov-2026: which topic applies the KNOWN DEFECT test to the claim of the strategy table (A07 IC-009) is carried forward "as an OPEN QUESTION to the topics named, to be settled when they are opened" | CW-20 |

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

| IC | Sources in conflict | Subject | Recorded in |
|---|---|---|---|
| IC-01 | the configuration guide L488-489 (install by hand after an edit), the deployment guide and `DEPLOYMENT.md` (install by hand in the course of a deployment) against the project description, the cut-over runbook, the hook's own text and the system map (a push installs; "must NEVER be manually edited"); the rebuild steps install by hand once on a new machine and then arm the hook (IS-171, IS-207, IS-209; IS-181, IS-201, IS-124, IS-182, IS-189; IS-204) | how the crontab gets onto the machine | SD-14 |
| IC-02 | the crontab's header, the generator and the hook's promise (a guard before the push rejects a crontab edited by hand) (it never refuses a valid push) against the hook's first lines, the maps and the rebuild steps (not installed; "arm later") and the notes of July and August 2026 ("WOULD FALSELY REJECT EVERY PUSH"; "DO NOT arm as-is"; "UNARMED") (IS-036, IS-039, IS-042, IS-120, IS-122; IS-121, IS-182, IS-189, IS-197, IS-205; IS-240, IS-242, IS-334) | whether a crontab edited by hand can be pushed | SD-07 |
| IC-03 | the runbook and PATHS (`expected_heartbeat_jobs` "now skips disabled jobs") against the function's own text, the registry's comment and the test of 29-Aug-2026, which rest on `monitored: false` (IS-196, IS-200; IS-033, IS-011, IS-286) | whether a disabled job can still be expected | SD-04 |
| IC-04 | the configuration guide, the timer's text and the alert policy (`critical` decides which messages a run sends) against the officer's `critical_miss` (a missing critical job) and the officer's severity (any FAILED or MISSED job is CRITICAL, whatever its flag) (IS-172, IS-095, IS-098; IS-058; IS-062, IS-342) | what `critical: true` changes | SD-09, CW-02 |
| IC-05 | the heads of programs, the deployment guide and the operator runbooks against the registry: token refresh 08:00 or 08:15; the officer's reports 04:55 and 18:30 or 09:20 and 18:50, or "hourly"; the checkpoint's line for a machine on UTC; the log review 16:35, the metrics summary 16:00, the refresh of the instruments on Sunday (IS-140 to IS-145, IS-051, IS-183, IS-208, IS-210, IS-235; IS-016, IS-250) | when a job runs | SD-13, SD-14, CW-19 |
| IC-06 | the lists of jobs in the design, the maps and the runbooks (a daily review at 16:00 or 16:05, an Excel report at 16:05, "20+ lines", 43 or 44 lines) against the registry's comments on the deleted and the retired report (IS-184, IS-185, IS-198, IS-211 to IS-213, IS-260; IS-010, IS-011) | which jobs exist | SD-14 |
| IC-07 | the runbook and the crash-test index (heartbeats stand in `system_events`) against the schema, the first-day runbook and the checklist of July 2026 (`cron_heartbeat`) (IS-214, IS-269; IS-160, IS-212, IS-219) | where an operator looks for a run | SD-14 |
| IC-08 | the tool's README (the four lines of the private tool stand in the committed crontab) against the maps and the rebuild steps (in the live crontab only) and the later record (removed from the live crontab before the registry); by the history of the file the committed crontab held the four lines from 23-Jun to 04-Aug-2026 (IS-152; IS-188, IS-206; IS-216) | where the private tool's lines are kept | SD-14 |
| IC-09 | the early design (the token file is deleted Monday to Friday) against the registry (every day), the refresh's text and Rama's account of the daily cycle (IS-261, IS-262; IS-140, IS-320) | on which days the token file is deleted; recorded as A04 IC-18 | SD-44 |
| IC-10 | the notes and the test of S1 ("30/30", "every market_day_only job must resolve to a guarded script"; the officer and the system manager in the list of guarded scripts), the rule "no real alerts on non-trading days" and the note of 17-Jul-2026, by which the officer "doesn't run on holidays", against the officer's own text, by which an evening report follows on a day without a briefing, and the S1 note, by which the officer "never false-alarmed on holidays" (IS-220, IS-222, IS-226, IS-280, IS-323, IS-324; IS-076, IS-224) | whether the two evening jobs were meant to run on a holiday | JR-01 |
| IC-11 | the guard's texts (a run by hand "on any day still works", `main()` "deliberately left unguarded"), two programs' own weekend check, which leaves out a run with an explicit date, and the documents that give the command line as the way by hand against the same change's place for the guard, the one entry that a run from the shell uses (IS-107, IS-225, IS-281, IS-325, IS-351; IS-222); for the shadow recorder a later rule forbids every run by hand (IS-327) | what a run by hand on a holiday does; recorded as A03 Z-17, A04 TT-02 and A08 VO-08 | JR-02 |
| IC-12 | the notes, the guard and the test (a missing calendar never stops a job: "the job RUNS") against the loader of the configuration and the calendar's own text, which refuse to work without it, and the note of 16-Jul-2026 on the same weekday fallback, which "collides with the" rule on alerts (A02 L-01; IS-226, IS-097, IS-107, IS-282; IS-100, IS-176, IS-323) | what a job does without a calendar | JR-03, JR-30 |
| IC-13 | the schema's first lines and the helper's (a row "on success") against the schema's list (three words, FAILED among them), the helper's list (four words), the officer's STARTED row and the two statuses of F2 (IS-160, IS-090; IS-161, IS-093, IS-077, IS-091) | what a heartbeat row says; the list itself is A03 H-08 and Q-21 | JR-05 |
| IC-14 | `eod_verify` (2 for a finding, "so cron/monitoring catches it") and the log review (2 for an empty day) against the notes of August 2026 (exit codes are for the health of the process; a finding goes into a status field) (IS-147, IS-145, IS-333; IS-217, IS-246, IS-248) | what an exit code means | JR-05 |
| IC-15 | the configuration guide, the maps and the checklist (every monitored job writes a heartbeat; no new job without one) against the texts on marker jobs and the program of `evidence_backup`, which names no sign but its exit code (IS-178, IS-174, IS-193, IS-228; IS-023, IS-027, IS-232, IS-150) | which sign a job leaves | JR-07 |
| IC-16 | the guard and the guide (a holiday leaves a SKIPPED heartbeat) against the audit of 16-Jul-2026 ("status=SUCCESS + functional_status=SKIPPED") and the officer's briefing (an ordinary heartbeat) (IS-097, IS-173; IS-221; IS-076) | how a holiday is recorded | JR-09 |
| IC-17 | the drift check's head ("this pass already watches the Officer") against the test that expects the evening run to be left out at 18:00, and the watchdog, which exists for it (IS-101; IS-285, IS-108) | who notices a missing evening report | CW-10 |
| IC-18 | the crash-test framework (cron dead: "detected at 18:00", by the drift check) against the watchdog's texts (only a program outside cron can notice it) (IS-265, IS-267; IS-108, IS-110, IS-187) | who notices that cron is dead | CW-15 |
| IC-19 | the drift check's texts and the maps ("BIDIRECTIONAL"; live equals generated) against the field comments, by which only enabled jobs are compared (IS-102, IS-039, IS-185; IS-025, IS-037) | what the comparison of the live crontab covers | CW-09 |
| IC-20 | the audits of July 2026 (a heartbeat says nothing about delivery: "the root monitoring gap") against the officer's delivery text ("Never raises") and the helper's (a row "after successful completion") (IS-239, IS-227; IS-074, IS-090) | what the officer's own SUCCESS says | CW-06 |
| IC-21 | the registry (the drift check has "no self-signal by design") against the drift check's own text and the watchdog's, which rest on its heartbeat (IS-015; IS-103, IS-127, IS-199) | whether the drift check leaves a sign | CW-19, CW-39 |
| IC-22 | the notes of 25-Jul-2026 (a monitored job without a heartbeat "shows as PENDING to the Cron Officer") against the officer's own text, the notes of 26-Jul-2026 and the map's entry of 24-Jun-2026 (MISSED after the grace) (IS-237; IS-060, IS-234, IS-342) | how the officer shows a job without a sign | CW-16, CW-19 |
| IC-23 | the drift check's head ("run daily at 18:00 IST") and the crash-test documents ("weekend: only check_cron_drift (daily)") against the registry (Monday to Friday) and the comment at its guard ("drift is still checked every trading day") (IS-101, IS-345; IS-015, IS-107) | on which days the live crontab is compared | CW-03 |
| IC-24 | the map's entry of 24-Jun-2026 and the briefing's own Telegram text (the e-mail holds the full list of jobs) against the approved sample of the briefing (lists of completed and pending jobs only) (IS-343; IS-250) | what the e-mail of the briefing lists | CW-04 |

Conflicts of earlier topics that A16 uses keep their numbers: A04 IC-18 (the days on which the token file is deleted; IC-09 here) and A07 IC-009 (the claims about the strategy table; CW-20).

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them. They are HISTORICAL and are not decisions of this project.

| Date in the legacy file | What it says | Row | AUDIT record |
|---|---|---|---|
| 20 and 21-Jun-2026 | the layouts of the briefing and of the evening report are approved from the samples | IS-190, IS-250 | CW-44 |
| 24-Jun-2026 | a CRITICAL briefing after the Telegram ban also goes out as an e-mail (the text adds that INFO and WARN go by Telegram only) | IS-074, IS-075 | CW-38 |
| 01-Jul-2026 | `daily_review` is removed entirely, not disabled | IS-010 | SD-42 |
| 01-Jul-2026 | the change of the schedule goes out with the push; the runbook says that Rama does not edit the machine's crontab by hand | IS-201 | SD-33, SD-14 |
| 06-Aug-2026 | exit codes for the health of a process, findings into status fields: a design entry that waits for Rama's ruling | IS-247 | JR-05 |
| no date in the file | the contract of the pre-flight's repairs: a fixed list of permitted repairs, each safe to repeat and with a time limit | IS-156 | SD-11 |

What the Open Issues Register records of Rama's answers on A16's subject in this project stands in the rows IS-310 to IS-322 and in the entries of the AUDIT's section 10.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/cron_registry.yaml` with its comments; the settings that the officer reads; excluded: the files of D-07 | section 2.1 |
| Documents: manuals, legacy technical records, README files | the configuration guide, `docs/SYSTEM_MAP.md`, `PATHS.md`, the project description, the runbooks for operation, deployment and recovery, the crash-test documents, the engineering rules | sections 2.8, 2.9, 2.11 |
| Comments and docstrings | A16's nine files, the hooks and units, the entries of the scheduled programs, the schema and the store | sections 2.2, 2.3, 2.4, 2.5, 2.6, 2.7 |
| Function and variable names | `critical_miss`, `expected_heartbeat_jobs`, `eod_report_time`, `effective_detection_method`, `skip_if_non_trading_day`: used where a text explains them | sections 2.2, 2.3, 2.4, 2.5, 2.6, 2.7 |
| Log and alert texts | the drift check's good message, the watchdog's line, the officer's fixed lines, the hook's output | sections 2.2, 2.3, 2.4, 2.5, 2.6, 2.7 |
| Earlier recorded decisions | the notes of July and August 2026, `docs/decisions/`, the approval of the layouts; no locked decision speaks about the scheduler (SI-S041) | sections 2.9, 2.10 |
| Tests, read by name | `tests/unit/`: names and texts as stated expectations; none was run | section 2.12 |
| Rama's answers in this project | the Open Issues Register; the A07 record | section 2.13 |
