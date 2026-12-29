# S2 — Complete end-to-end system walkthrough

**Status:** APPROVED — synthesis deliverable S2 (Document 04, section 14), approved by Rama on 2026-12-29 (Decision Register, D-84), after ChatGPT's review.
**Date:** 2026-12-29
**Revision history:** First version, 2026-12-29: written by Claude on ChatGPT's S2 direction of 29-Dec-2026, which Rama gave the word to follow the same day. Revision 1, 2026-12-29, after ChatGPT's review of the first version: two readings of the legacy baseline and the statement that rested on one of them are taken out (sections 2 and 5.3); the missing holiday file rests on the records of A01 and A02 only (sections 4.2, 5.2 and 13); G-16 marks its interpretation; the sentence on Rama's decisions in section 13 is made exact; the evidence files say precisely what they check. No step, handoff, gap or note was added or removed. Final version, 2026-12-29: status, history, the reference to D-84 in section 15 and file names without a revision mark (Document 07, section 5). No other text changed.
**Purpose and scope:** How the legacy trading system works from end to end, in eight connected workflows, as the approved topic records show it. It joins what the records already say. It is no new study or audit, it changes no topic record, finding, owner, treatment or index entry, and it holds no design for the new system.
**Source:** trading-system-prod-snapshot, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21), through the 19 approved RECONCILED TOPIC RECORDS (A01 to A17, A19, A20); the Open Issues Register and the Audit Findings Register; the Pre-Phase documents for comparison.
**Related documents:** section 15.

## 1. Purpose, scope and evidence basis

S2 answers one question: what happens, in which order, from the start of a trading day to the next one, and where does one part hand over to the next? Each workflow gives the trigger, the conditions, the normal path, the other branches, retry, restart, the end of the day and the handoff.

- **Authority.** The approved record of a topic governs. Where this document and a record differ, the record is right.
- **Use of the records.** Each step names the record and the section that carry it and, where the record gives one, the finding or statement ID. Statement IDs (for example EM-S014) and finding IDs (for example EQ-13) are the records' own; nothing is renumbered here.
- **Not repeated here.** Severity, classification, owner and treatment of a finding stay in its record and in the Audit Findings Register. A finding that is not mentioned here is not dismissed; S3 collects the findings.
- **The Pre-Phase description.** `OPERATIONAL_WORKFLOWS_2026-11-04.md` named the eight workflows before the audit. Each workflow below ends with the points where the approved records show something else (RN-01 to RN-31). The Pre-Phase documents are not changed.

## 2. Baseline and limitations

- **One commit.** Every statement is about the committed files of the baseline and their committed values. Which commit, settings and environment values the production machine used on a given day is UNKNOWN / NOT ESTABLISHED (A06 §12: WI-22, WI-24).
- **No runtime evidence.** By Rama's report, which is not independently verified, both legacy machines are gone and no copy of their databases, logs or crontab is known (Document 06, section 4.2). So S2 describes what the code does when it runs, never that it ran.
- **Declarations.** A unit file, a crontab line, a setting or a comment is a declaration. What was installed and what ran is not established (A16 §12: SD-15, JR-17; A17 §12: UN-10).
- **Topic A18** (V3 chain, allocator, watchlist worker, forward shadow recorder) is SKIPPED / NOT EXAMINED (D-79). Its steps are marked, and nothing is inferred about them.
- **Set aside by D-77:** the dashboard, the AI programs and several reports. S2 names them where they stand in the day and follows no step through them.
- **Three package markers** (`alerts/__init__.py`, `broker/__init__.py`, `signals/__init__.py`) stay without an owner (D-82, D2). No step depends on them.
- **The five older technical records** describe the testing copy and are not used as evidence of production behaviour (D-21).
- **Evidence method.** S2 states only what the approved records, the registers and the Pre-Phase documents say. No statement rests on a new reading of the legacy code.

## 3. How to read this walkthrough

- **Order.** The steps are numbered in the order in which the code or the declared times put them. Two parts that run beside each other are named as such; where only a declared time gives the order, the text says so.
- **Citations.** "A12 §4.3: EM-S041" means: RECONCILED TOPIC RECORD of A12, section 4.3, statement or finding EM-S041. The record names the legacy file and line behind it. The file names of the records are in section 15.
- **Legacy places.** Paths and line numbers are those of the baseline, as the cited record gives them. "The same" means the component of the row above.

| Label | Meaning in this document |
|---|---|
| FACT | the committed code or file shows it; it does not say that it happened on any day |
| FACT as declared | a crontab line, a unit or an installer is written to do it; whether it was installed or ran is UNKNOWN / NOT ESTABLISHED |
| INTERPRETATION | the record's own conclusion from facts |
| HISTORICAL | an old text says so |
| KNOWN DEFECT | the record gives this label; "provisional" and "contested" are the record's words |
| UNKNOWN / NOT ESTABLISHED | the evidence does not decide it |
| SKIPPED / NOT EXAMINED | topic A18 (D-79) |
| OPEN FOR RAMA, OPEN QUESTION | open in the registers; S2 asks none of these again |

## 4. Workflow 1: Startup and readiness

**In short.** A trading morning is written to begin outside the trading process: a scheduled job fetches the broker token, and a watcher that sees a token of the day starts the service. `main.py --mode live` then passes two calendar and clock guards, a single-instance lock, the configuration load, the database, the kill-switch decision, sixteen checks, a token check, the construction of every component and two reconciliations before the main thread waits. The pre-flight run (three phases) is a separate program: it reports and repairs, and the start neither waits for it nor reads its result.

**Trigger.** Three routes are committed: the service manager at boot or after a failed end, the token watcher once it sees a fresh token between 08:00 and 16:00, and a person (`deploy/resume.sh`, or a command). Which of them started the process on any day is UNKNOWN / NOT ESTABLISHED.

**Preconditions.** A trading day; the time between 08:00 and 18:15 IST; the eight registry files, the account file, the instrument file and a readable token file of today; a database at the expected version (or a start in closed hours that may migrate it); no kill of the same day that still stands.

### 4.1 Normal path

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 1.1 | The token file is deleted at 05:00 every day; at 08:15, Monday to Friday, the headless login fetches a new token | cron lines `token_cleanup` and `auto_refresh_token`; `scripts/auto_refresh_token.py` | login names from the environment → token record of the day | shared token file under `data_store/session/`, written in place; heartbeat row; alert | broker login and session service | A04 §4.2, §4.3, §11: TT-27; A16 §4.2: DG-S051 | FACT as declared |
| 1.2 | The watcher polls the token file and starts the service when the unit is not running and the token is of today | `deploy/token_watcher.sh`, run by its unit | token file, last exit code and its date → start command | watcher state under the host's `/tmp` | service manager | A04 §4.3; A17 §4.2: UL-S014 | FACT as declared |
| 1.3 | `main()` checks weekend and holiday by the host's local date, then the start window [08:00, 18:15) by IST; outside either it ends with 0 | `main.py` L2100, L2161 | holiday file of the year, clock → go on or exit 0 | none (no log file exists yet) | none | A01 §3, §4.6, §11: C10a | FACT |
| 1.4 | Logging starts; the single-instance lock is taken: a file lock and a local port | `main.py` L2178, L2183 to L2186; `utils/instance_lock.py` L129 to L202 | none → lock held, or exit 1 | lock file; daily log file | operating system | A01 §3: B-28; A03 §4.7 | FACT |
| 1.5 | Phase 0b: the eight registry files are read, validated and hashed; the configuration auditor's groups A, C and G run inside the load | `core/config_loader.py::load_all`; `main.py` L2201 | YAML files → one `AppConfig`, or exit 5 | in memory only | none | A02 §3, §4.5: L-01; A01 §4.1 | FACT |
| 1.6 | Phase 0c: the database is opened; a pending schema change runs only here and only while the market is closed | `core/state_store.py::StateStore` | stored version → current schema, or exit 1 (refused) or 2 (failed) | `trading_system.db` and `analytics.db`; `schema.sql` applied again on every open | none | A03 §4.3, §11: N-13; A01 §4.3 | FACT |
| 1.7 | Event bus, kill switch and time authority are built; a kill dated before today is cleared, and so is a scheduled kill of today when no trade is OPEN, PARTIAL or PENDING_FILL | `main.py` L2260, L2265; `capital/kill_switch.py` | stored kill row → kill kept or cleared | `kill_switch_state` row; one `KILL_AUTO_CLEARED` event for each clear | none | A01 §4.4; A13 §4.1: KW-S064, KW-S065; A12 §4.8: SN-S110 | FACT |
| 1.8 | The start is classed COLD, WARM, CRASH or HALT; a HALT without `--resume` ends it with exit 4; then today's session row is written | `main.py` L2268, L2290, L2308 | session row, kill state → class of the start | `session` (one row, replaced whole); `CRASH_DETECTED` event on a CRASH | none | A01 §3, §4.3: C6; A03 §4.5, §11: Q-01; A13 §4.4: RR-S010 | FACT |
| 1.9 | Phase 0d: market windows; one broker client from the stored token and the primary account row; account registry; instrument cache | `main.py` L381 to L390, L2375, L2383 | token file, `config/accounts.csv`, `config/instruments.csv` → client, adapter, cache | in memory; the token is never replaced in this process | none yet (the client makes no call when built) | A04 §3, §4.1, §4.2: CL-05, CL-09; A05 §3: IN-01, IN-05 | FACT |
| 1.10 | The sixteen start checks run in order, all of them; the first broker call of the start is the clock check among them | `main.py` L2451; `utils/startup_checks.py` L1508 to L1692, L436 | all of the above → list of results; a blocking one ends with exit 3 | alerts for blocking results | broker quote; time server | A01 §3, §4.3: C8, C6 | FACT |
| 1.11 | The instrument cache must be present (exit 2); the token gate looks at account, date and content (exit 6); the broker name must be supported (exit 9) | `main.py` L2546 to L2552, L2572 | cache, token record, account row → go on or exit | none | none | A01 §4.1, §4.3, §10: C9, C2, C8 | FACT |
| 1.12 | The validated configuration is stored once per IST date and hash; a registry file that changed since the last session gives a `CONFIG_DIFF` event and a warning | `core/config_snapshotter.py`; `main.py` | `AppConfig`, stored hashes → snapshot row, event | `config_snapshots`, `system_events` | Telegram (warning) | A02 §4.5, §11: V-11; A03 §4.5 | FACT |
| 1.13 | Phase 0e: strategies are loaded, two auditor rules are run again (exit 3), capital is read from the broker and rebuilt from the ledger, and more than sixty objects are built and wired; the MIS square-off pollers and the webhook sweeper already start here | `main.py` L2616 to L3844, L3355 to L3407 | configuration, broker margins, `fm_ledger` → wired components | `fm_ledger`: one INIT row, whose balance is the start capital | broker margins | A01 §3, §4.2; A02 §4.4; A09 §4.5: P05-S001 | FACT |
| 1.14 | Two event subscriptions; then a first, synchronous reconciliation with the broker, after the end-of-day recovery check; an active kill afterwards ends the start with exit 1 | `main.py` L3846 to L3866, L3880, L3899 | stored trades and orders, broker positions → corrected local state | `trades`, `orders`, `reconciliation_log` | broker positions, orders | A01 §3; A12 §4.1: EM-S064, RC-S003; A13 §4.4, §4.5: RR-S019, RR-S032 | FACT |
| 1.15 | Phase 0g: candle timer, live feed and other workers start; signal handlers are installed; starting the reconciler runs a second reconciliation, with no kill check after it | `main.py` L3958, L3961; `live_feed.connect()` at L3947 | wired components → running threads | in memory | broker WebSocket | A01 §3, §4.4: C41; A05 §4.1: LF-29 | FACT |
| 1.16 | The webhook server and the health server start, with three helper threads (09:15 margin re-sync, 14:45 pre-alert, self-exit) | `main.py`; `signals/webhook_receiver.py` | none → open port 5000 and a loopback health page | none | network (port 5000) | A01 §3; A06 §4.9 | FACT |
| 1.17 | Phase 0h: the STARTUP event, the second write of the session row and the "System Active" message mark the end of the start; the main thread then waits | `main.py` L4249 | none → running engine | `system_events`, `session` | Telegram | A01 §4.3, §4.4 | FACT |

The pre-flight run beside the start, as declared:

| Step | What happens | Component | Input → output | State kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 1.18 | Phase A at 08:30: 52 checks of machine, services, database, broker, settings, stored state, security and folders; eleven of them may start a repair | `scripts/preflight/orchestrator.py --phase A` | machine and stored state → READY, READY_WITH_WARNINGS or CRITICAL_FAILURE | one result file for the day; marker; alert only when critical | broker, public address services | A20 §3, §4.2, §4.4: PF-S007, PF-S016, PF-S040 | FACT as declared |
| 1.19 | Phase B at 09:14: nine checks of the trading service and of the answers of the running program | the same, `--phase B` | health and number pages → status of the phase | the same file; the overall fields show the phase that wrote last | loopback pages | A20 §3, §4.2, §4.3: PF-S008, PF-S034, TR-01 | FACT as declared |
| 1.20 | Phase C at 09:15: three checks of the receiver, the first signals and its queue, repeated for 285 seconds; it always sends a message | the same, `--phase C --watch-sec 285` | receiver, `signals` → status of the phase | the same file | Telegram, alert file | A20 §3, §4.1: PF-S009, PF-S040, NT-01 | FACT as declared |

### 4.2 Alternate branches and retry

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| Holiday file of the year missing | the calendar guard lets the start go on; the configuration load, which needs the same file, then ends it with exit 5. Another problem with that file ends the start in the guard, with exit 2, before logging. Only the file for 2026 exists at the baseline | A01 §4.6: C10b, C10c; A02 §3, §11: L-01 | FACT |
| Token file missing or unreadable | exit 2, not the documented 6 | A01 §10: C2 | KNOWN DEFECT |
| Token refused by the broker | the clock check reports it as `clock_skew`, exit 3 | A01 §3: C8 | FACT |
| Instrument cache not loaded | exit 2 by an assertion | A01 §10: C9 | KNOWN DEFECT |
| `--interactive` | always ends with exit 2 (`NameError`, L2534); account selection by questions cannot run | A01 §10: C1 | KNOWN DEFECT |
| `--status`, `--dry-run` | end before trading, but write to the database on the way | A01 §4.1: C5 | FACT |
| Kill of the same day | HALT, exit 4, before the broker is connected; the watcher leaves it alone that day | A13 §4.4, §4.5: RR-S010, RR-S061 | FACT |
| Retry inside the start | none: no check is tried again; recovery is a new process | A01 §4.3, §4.5 | FACT |
| Retry outside | the declared unit starts the process again 10 seconds after exit 1, 2, 6 or 9, without a limit in the file; not after 3, 4 or 5. The watcher starts it after other codes up to three times an hour | A01 §4.1: B-40; A17 §4.2: UL-S014; A13 §4.5: RR-S060 | FACT as declared |
| Missed pre-flight phase | the start calls a hook that launches Phase A or B, without waiting, when the clock is between 08:30 (or 09:14) and before 09:20; never Phase C | A20 §4.1: PF-S048, PF-S049, PF-S050 | FACT |
| An error in a check's second look after a repair, or while the check files load | the phase ends without report, result file or message | A20 §4.1: NT-02, PF-S018 | FACT |

### 4.3 Restart, end of day and handoff

- **Restart.** Every start repeats all steps; there is no short path. A failed start writes no failure event and no SHUTDOWN event, so the next start of the same day is usually classed CRASH (A01 §4.3, §4.5). Workflow 8 follows the cases.
- **Next session.** Each trading day is meant to begin with a new process, because the process ends itself after the close (workflow 7) and because token, instrument cache and settings are read once per process (A01 §4.4; A02 §4.3; A04 §4.2; A05 §3: IN-05).
- **No ready flag.** No component reads an "engine is ready" state; the STARTUP event, the session row and a log line show it (A01 §4.3).
- **Handoff.** To workflow 2: a running process with its timers. To workflow 3: a connected feed without any subscribed instrument, and the instrument cache. To workflow 4: an open webhook port, a running signal processor and the day's capital. To workflow 5: rebuilt watch lists for open orders and positions.

### 4.4 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-01 | the pre-market jobs, with the three pre-flight phases, "prepare the day" before the engine starts | by the declared times the engine starts right after the 08:15 token fetch, before Phase A at 08:30; pre-flight stops nothing, and its three phases have no common result (A20 §4.1, §11: LG-02, NT-01; the intended order is a conflict of the sources, A20 §13: IC-07) |
| RN-02 | the watcher's contract covers the codes 0, 3 and 4 | the unit also excludes 5, and the watcher starts the service after any other code (A17 §4.2, §11: UL-S014, UN-09) |
| RN-03 | a stage "account selection and token handling" | it belongs to the interactive start, which cannot run at the baseline; the live start takes the primary account row (A01 §10: C1; A04 §3, §4.1: CL-05) |
| RN-04 | `--status` prints the status and exits | it also opens the store, may migrate it and clears old kills (A01 §4.1: C5) |
| RN-05 | start-up reconciliation is one phase | it runs twice, and only the first run is followed by a kill check (A01 §4.4: C41) |

## 5. Workflow 2: Market session and scheduled jobs

**In short.** Two independent clocks drive the day. Inside the trading process, threads compare the time with configured or fixed values. Outside it, 46 crontab lines and one systemd timer start separate programs. Neither side controls the other: the order of the jobs, and their order beside the engine, rests on their times only. All job times hold only on a machine set to India time.

**Trigger.** The clock. In the process: IST from a fixed +05:30 offset. In cron: the machine's local time; the crontab names no time zone (A16 §4.3: HB-S039).

**Preconditions.** For the process timers: workflow 1 has ended well. For the jobs: the crontab installed as committed, cron running, the project folder, `.env` and the project's Python present. Whether these held on the production machine is UNKNOWN / NOT ESTABLISHED (A16 §8: DG-U01, HB-U01).

**How a job line works.** One registry declares 47 jobs, 46 enabled; a generator makes the crontab from it; each line changes to the project folder, loads the environment file, runs one program, redirects its output and, for 22 lines, writes a marker with the exit code. Most programs write one heartbeat row at their end. No line has a lock, a time limit or a retry (A16 §3, §4.1, §4.4: DG-S001, DG-S020, HB-S030, HB-S040).

### 5.1 The declared day, in time order

"Engine" is a thread of the trading process; "cron" is a line of the committed crontab. The times of cron lines are those of the job table in the A16 STUDY's evidence (DG-S050), to which A16 §4.2 refers. The input of each row is the time; what a program reads besides is named with its work.

| Step | Time (IST) | Started by | What it is written to do | Component | Output and state kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|---|
| 2.1 | 00:00 to 03:00 | cron | nightly care: log deletion (00:00), database copies (01:00, 01:05), evidence copy (01:10), deletion of old copies (02:00), of delivered alert files (02:05) and of reports (02:10), old table rows (02:30; on Sunday with VACUUM), restore drill on the 1st of the month (03:00) | `sqlite3 .backup`, `scripts/backup_evidence.py`, `backup_retention.py`, `output_retention.py`, `db_retention.py`, `backup_restore_drill.py` | `data_store/backups/`; fewer files and rows | none | A03 §3, §4.8: J-11, Z-01; A16 §4.2: DG-S051 | FACT as declared |
| 2.2 | 05:00, 08:15 | cron, then token watcher | token file deleted; new token; start of the engine | workflow 1, steps 1.1 and 1.2 | token file; running service | broker login | A04 §4.3; A17 §4.2: UL-S014 | FACT as declared |
| 2.3 | 08:20 | cron, every day | canary: tests five ways of alerting; quiet when all are good | `scripts/monitoring_canary.py` | heartbeat; alert on a fault | mail server, Telegram | A15 §4.5: HP-35; A16 §11: JR-18 | FACT as declared |
| 2.4 | 08:30 | cron | pre-flight Phase A | workflow 1, step 1.18 | result file | broker | A20 §3 | FACT as declared |
| 2.5 | 08:35 | cron | list of F&O-banned symbols read from the exchange archive | `scripts/fetch_fno_ban.py` | `fno_ban` table, which no program reads | exchange archive | A05 §3: FB-03, FB-04 | FACT as declared |
| 2.6 | 08:55 | cron | an AI-written morning text | `scripts/gemini_premarket_brief.py` (set aside, D-77) | text for a person | AI tool | A15 §4.10; A03 §10: U-14 | FACT as declared |
| 2.7 | 09:00 | cron | the instrument file is written new; the running engine keeps the copy that it loaded at its start | `scripts/refresh_instruments.py` | `config/instruments.csv` | broker instrument dump | A05 §3: IR-03, IN-05 | FACT as declared |
| 2.8 | 09:00 to 15:55, every 5 minutes | cron | seven metrics stored; liveness probe asks the service manager whether the trading unit is active | `scripts/capture_metrics_baseline.py`, `scripts/liveness_probe.py` | `system_metrics`; alert when not active | service manager | A15 §4.5, §4.6: HP-01, HP-03, MD-30 | FACT as declared |
| 2.9 | 09:14, 09:15 | cron | pre-flight Phases B and C | workflow 1, steps 1.19 and 1.20 | result file; message of Phase C | loopback pages, Telegram | A20 §3 | FACT as declared |
| 2.10 | 09:15 | engine | capital read again from the broker, once | helper thread; a literal time | fund manager; ledger row | broker margins | A01 §4.4; A09 §4.5 | FACT |
| 2.11 | 09:20 | cron, every day | the officer's briefing: overnight jobs, pre-flight status, strategy table | `scripts/cron_officer.py --briefing` | heartbeat; Telegram, and e-mail when CRITICAL | Telegram, mail | A16 §4.5: OF-S014, OF-S026, CW-05 | FACT as declared |
| 2.12 | from 09:25 | engine | entry window: signals can become trades (workflow 4); the reconciler's cycle every 15 s, order polling, price polling and other loops run beside it | trading process | workflows 4, 5 and 7 | broker, scanner | A02 §4.4; A12 §3: RC-S004; A01 §4.6 | FACT |
| 2.13 | 14:45 | engine | end-of-day pre-alert, once | helper thread; a literal time | message | Telegram | A01 §4.4 | FACT |
| 2.14 | 15:03, 15:06, 15:15, 15:17 | engine | MIS square-off, passes 1 and 2; force close; end-of-day square-off | workflow 7 | orders, kill state, `eod_squareoff_log` | broker | A12 §3: EM-S014, SN-S080, EM-S038; A13 §4.3: TB-S030 | FACT |
| 2.15 | 15:40 | cron | one-minute candles of indices and of the day's traded symbols | `scripts/fetch_daily_candles.py` | `candles`; candle file; marker | broker | A05 §3: DC-01, DC-02 | FACT as declared |
| 2.16 | 15:45 to 15:58 | cron | position check, clean-up, local check, broker check (workflow 7); excursions (15:50); S&R backfill (15:58) | `reconcile_positions.py`, `eod_cleanup.py`, `eod_verify.py`, `eod_broker_reconcile.py`, `reconstruct_excursions.py`, `sr_detector_backfill.py` | their tables; heartbeats, markers | broker | A12 §4.6: SN-S001; A15 §4.7: XR-30; A16 §4.3: HB-S034 | FACT as declared |
| 2.17 | 16:00 to 16:22 | cron | database checkpoint; screened list; trade review; trade journal; strategy metrics; metrics summary; log review; strategy registry | `wal_checkpoint.py` and seven more | tables, workbooks, files | AI tool (log review) | A03 §4.8, §11: Z-17; A15 §4.6, §4.10; A07 §4.10 | FACT as declared |
| 2.18 | 16:40, 17:00, 17:05 | cron | trade coach (set aside); candle check; Control Tower | `gemini_data_integrity_check.py`, `ops/control_tower/runner.py` | findings in the `control_tower_*` tables | AI tool, broker, Telegram | A15 §4.4, §4.9: CC-01, TW-34 | FACT as declared |
| 2.19 | after 17:35 | engine | self-exit: polled every 60 s; the process ends when no active position needs the service | helper thread, `main.py` L1525 | SHUTDOWN event; exit 0 | none | A01 §4.4, §4.5; A12 §4.8: SN-S113 | FACT |
| 2.20 | 18:00 | cron | drift check: signs of the day's jobs; installed crontab against the registry | `scripts/check_cron_drift.py` | heartbeat; Telegram | Telegram | A16 §4.5, §11: OF-S030, OF-S031, CW-08 | FACT as declared |
| 2.21 | 18:15 | cron | forward shadow recorder: declared only; its program belongs to A18, which was SKIPPED / NOT EXAMINED (D-79) | `scripts/forward_shadow_record.py` | not stated | not stated | A16 §4.2: DG-S051 | UNKNOWN / NOT ESTABLISHED |
| 2.22 | 18:45, 18:50 | cron | evening check of the system manager; the officer's evening report | `scripts/system_manager.py`, `scripts/cron_officer.py --eod-summary` | a soft kill for the next day in some cases; reports | Telegram, mail | A15 §4.8: SM-30, SM-04; A16 §4.5: OF-S015 | FACT as declared |
| 2.23 | 19:30 | systemd timer | watchdog: asks whether the officer's evening run and the drift check left a row | `scripts/cron_watchdog.py` | alert file | none | A16 §4.5: OF-S040, OF-S044 | FACT as declared |
| 2.24 | hourly; Sunday 18:00 | cron | disk monitor; weekly AI text (set aside) | `scripts/disk_monitor.py` | deleted old files at critical use | Telegram | A15 §4.6: MD-33 | FACT as declared |

One declared job, `daily_report`, is disabled and has no line (A16 §4.1, §11: DG-S015, SD-04).

### 5.2 Alternate branches and retry

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| Weekend | the engine ends with 0 at its calendar guard; lines with days 1-5 do not start; daily lines run | A01 §4.6; A16 §4.3: HB-S002 | FACT |
| Holiday on a weekday | cron starts the lines; of the 31 enabled market-day jobs, 24 use the common guard and five one of their own; the system manager's evening run and the officer's evening report have none | A16 §4.3, §11: HB-S005, JR-01 | FACT |
| No calendar file for the year | the guards fall back to Monday to Friday; five jobs end before their work, because the configuration does not load. The engine start ends with exit 5 | A16 §4.3: HB-S003, HB-S044; A02 §3, §11: L-01 | FACT |
| Special session | the engine's end-of-day time moves; the MIS times and the entry functions do not; the crontab does not change | A12 §4.1: EM-S011; A01 §4.6; A16 §4.3 | FACT |
| A job fails or is missed | cron repeats and makes up nothing. Four jobs can be started by another program: token refresh, instrument refresh, pre-flight Phases A and B | A16 §4.3, §11: HB-S037, HB-S038, JR-10 | FACT |
| A job reports its own failure | ten jobs send an alert about their run; none comes this way for a job that never started or was killed | A14 §4.6: CM-S002, CM-S008 | FACT |
| Two jobs meet | possible from 15:40 to 16:22, where jobs start zero to six minutes apart; one job has a lock of its own | A16 §4.3: HB-S034, HB-S031 | INTERPRETATION |
| A schema change waits | the officer, the drift check and the watchdog all end with an error before they judge anything | A16 §4.5: OF-S052; A17 §4.1: HD-S026 | FACT |
| The engine is still up at midnight | the self-exit reads "not due" until the next day's window end | A01 §4.4: C24a | INTERPRETATION |

### 5.3 Restart, end of day and handoff

- **Restart in the session.** The process timers depend on state in memory: the MIS flags and the force-close date are lost, the end-of-day log row stays (A12 §4.8: SN-S115). A process that starts at or after 09:15 does not read the capital again (A09 §4.5: P05-S020).
- **End of day.** The engine's day ends with its self-exit; the scheduled day ends at 19:30 and goes on at midnight. Between 16:00 and 17:35 no scheduled probe watches the engine (A15 §4.5: HP-03).
- **Next session.** The nightly copies and deletions work on files that no trading process should hold open; no code checks that the process has ended (A01 §4.4; A16 §3). The next day starts with step 2.2.
- **Handoff.** To workflow 3 (2.5, 2.7, 2.15), workflow 6 (2.3, 2.8, 2.11, 2.17 to 2.24), workflow 7 (2.14, 2.16) and the next day's workflow 1 (2.1, 2.2).

### 5.4 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-06 | pre-market jobs, then the engine start | the start stands between them: after 08:15 and before the jobs of 08:20 to 09:20 (A20 §11: LG-02; A04 §4.3) |
| RN-07 | the 09:00 instrument refresh feeds the day's data | the engine that started at about 08:15 keeps the older file until its next start (A05 §3: IN-05; the start time by the declared order only) |
| RN-08 | the ordering of the 09:15 capital re-sync and Phase C is not established | it stays UNKNOWN / NOT ESTABLISHED; both are declared for 09:15 and no code connects them (A01 §4.4; A20 §4.1: PF-S009) |
| RN-09 | the close sequence is 15:15 to 15:25 | the first MIS pass is written for 15:03, the second for 15:06 (A12 §3: EM-S014) |

## 6. Workflow 3: Data collection and storage

**In short.** The engine takes its reference data from one file that it reads once at the start. Decisions use prices that are asked from the broker by request at the moment they are needed. The live feed is connected at the start, but the code subscribes no instrument then; ticks can arrive only after one exit-retry path has asked for them. Historical candles are fetched on demand and not stored. After the close, scheduled jobs store one-minute candles for review. Everything lands in two SQLite files and in files under `data_store/` and `logs/`, and is copied and thinned at night on the same machine.

**Trigger.** Engine start (instrument file, feed, stores); a decision or a hook that needs a price or candles; the cron times of the data jobs.

**Preconditions.** The instrument file is present and loads; a valid broker session; the data folder can be written; for historical candles, at least one of the features that use them is switched on; the switches are read once, at the start (A02 §4.3).

### 6.1 Normal path

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 3.1 | The instrument file is written new at 09:00 on weekdays: tracked reference files are joined with the exchange part of the broker's instrument dump | `scripts/refresh_instruments.py`; cron | reference files, dump → one row for each symbol | `config/instruments.csv` (temporary file, then rename) | broker instrument dump | A05 §3, §11: IR-03, IR-07, IR-11 | FACT as declared |
| 3.2 | The engine loads that file once at its start into one instrument cache; nothing loads it again in the same process | `core/instrument_cache.py`, built by `main.py` | file → token, lot size, tick size for each symbol | in memory | none | A05 §3: IN-01, IN-05 | FACT |
| 3.3 | The list of F&O-banned symbols is fetched at 08:35 | `scripts/fetch_fno_ban.py`; cron | exchange file → rows | `fno_ban`; no program reads it | exchange archive | A05 §3: FB-03, FB-04 | FACT as declared |
| 3.4 | The live feed is built and connected, in last-price mode; no instrument is subscribed at the start | `data/live_feed.py`; `main.py` L2927, L3947 | API key, day's token → open connection | in memory | broker feed (WebSocket) | A05 §4.1: LF-17, LF-21, LF-22 | FACT |
| 3.5 | The only caller of `subscribe` outside the tests is the exit-retry path of the order placer, after a stop-loss placement that the broker refused for its price | `orders/order_placer.py` L3404 | instrument token → subscription | tracked token set, in memory | broker feed | A05 §4.1: LF-17; whether it ever ran is UNKNOWN / NOT ESTABLISHED | FACT |
| 3.6 | A tick, when one arrives, becomes a small record, waits in a queue of 10,000 and is handed by one consumer thread to the candle store, the shadow tracker and the exit retry | `data/live_feed.py`; `_tick_dispatcher` in `main.py` | packet → six values | in memory | none | A05 §4.1: LF-12, LF-13, LF-15 | FACT |
| 3.7 | The candle store closes one-minute candles by the machine's clock and hands each to the target manager and to the writer; the structure-exit manager is a third receiver only when it is switched on (off as committed) | `data/candle_store.py` | ticks → candles, flat ones for silent instruments with history | last 500 for each instrument in memory; `candles` in `analytics.db` | none | A05 §4.3: CA-05, CA-08, CA-09, CA-20 | FACT |
| 3.8 | A price for a decision is a broker quote, asked by request: by the screener, for the re-anchor of the entry, before the order, by exit managers and by the reconciler | adapter `get_quote`, `get_quote_raw` | symbol → last price, bid, ask, circuit limits | none (a slippage recorder stores a quote after a fill, step 5.12) | broker REST | A07 §4.2; A09 §4.1; A10 §4.1: P1-S067; A12 §3, §4.5: RC-S003 | FACT |
| 3.9 | Historical candles are fetched on demand through one read-only function, at two requests a second; no answer means "nothing", with one warning | `main.py` L3479 to L3487; `sr_detector/fetch.py` | symbol, interval, range → candles | none is stored | broker REST | A05 §4.5: HA-01, HA-09, HA-12 | FACT |
| 3.10 | At the committed values three features use them: the support-and-resistance observer (V1), which writes one row after a placement and takes no part in a decision, and two features of topic A18 | `sr_detector/`; `v3_chain/`, watchlist | candles → levels | `sr_detector_results` (V1) | broker REST | A05 §4.5: HA-16; A08 §3, §4.3, §4.9: VO-01, VO-04. The A18 part: SKIPPED / NOT EXAMINED (D-79) | FACT for V1; UNKNOWN / NOT ESTABLISHED for A18 |
| 3.11 | Seven metrics are stored every five minutes from 09:00 to 15:55 | `scripts/capture_metrics_baseline.py`; cron | health page, tables, machine → rows | `system_metrics` in `analytics.db` | none | A15 §4.6: MD-30 | FACT as declared |
| 3.12 | 15:40: one-minute candles of ten indices and of the symbols of the day's PROCESSED signals are stored | `scripts/fetch_daily_candles.py`; cron | `signals`, broker → rows, file | `candles`; a candle CSV | broker REST | A05 §3, §4.6, §4.8: DC-01, DC-05 | FACT as declared |
| 3.13 | 15:50: the excursion run fetches the candles that it still misses; 15:58: the S&R backfill fills in outcomes for its own day | `scripts/reconstruct_excursions.py`, `scripts/sr_detector_backfill.py`; cron | trades, candles → figures | `candles`, journal tables, `sr_detector_results` | broker REST | A15 §4.7: XR-30; A08 §4.3: VO-07 | FACT as declared |

### 6.2 Where data is kept

| Store | What it holds | Written by | Care and limit | Evidence | Label |
|---|---|---|---|---|---|
| `data_store/trading_system.db` | 45 tables: signals, trades, orders, ledger, session, kill state, checks, reports | the engine and 25 other openers of the store | one write lock; a write waits up to 30 s, then raises; copied at 01:00, 14 copies kept | A03 §3, §4.8: D-10 | FACT |
| `analytics.db`, beside it | `candles`, `system_metrics`, `system_metrics_daily` | engine and data jobs | copied at 01:05, 14 copies kept; never tested by the restore drill | A03 §4.6, §4.8 | FACT |
| old rows | deleted at 02:30 by age: candles, metrics, webhook audit and screener results after 90 days, reconciliation log after 180, ledger after 365 | `scripts/db_retention.py` | the schema says that ledger rows are never deleted | A03 §3, §4.8: Z-01 | FACT as declared |
| `logs/` | four log files a day, cron output, failed alerts | engine and jobs | four different programs can delete here | A03 §4.7; A15 §4.1 | FACT |
| `data_store/` files | evidence records, alert files, token file, markers, state files, locks | engine and jobs | evidence is copied at 01:10; several families are never deleted | A03 §4.7, §4.8 | FACT |
| `config/instruments.csv` | instrument master | step 3.1 | not tracked in the repository | A05 §3: IN-01 | FACT |

### 6.3 Alternate branches and retry

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| A symbol without a row in the broker's dump | it is written with token 0, lot size 1 and tick size 0.05 | A05 §3: IR-07 | FACT |
| The 09:00 refresh finds its result not valid | the failure alert has no sender wired; a check that fails after the rename leaves the new file in place; the pre-flight run can start the refresh again as a repair | A05 §3, §4.7: IR-03, IR-08, IR-11; A20 §4.1 | FACT |
| A data job fails or is missed | cron does not repeat it; only the instrument refresh can be started again, by the pre-flight run | A16 §4.3: HB-S037, HB-S038 | FACT |
| The feed drops | the library tries again, 10 attempts, at most 5 s apart; after that nothing connects it again | A05 §4.1: LF-05, LF-07 | FACT; INTERPRETATION for the end |
| The feed stays away | three ways lead to a soft kill and an alert: a gap above 600 s at a new attempt, no attempts left in market hours, and no tick for 30 s inside the entry window, but the last only after a first tick | A05 §4.1: LF-02, LF-03 | FACT |
| The tick queue is full | the new tick is dropped, not the oldest as the text says | A05 §4.1: LF-01 | FACT |
| A gap in the live candles | flat candles stand in for it; nothing is filled in later | A05 §4.3: CA-05, CA-11 | FACT |
| A historical request fails | no second try; the feature works without the data | A05 §4.5: HA-01 | FACT |
| Several threads ask the broker at once | all requests of the engine share one limiter: three quotes and two historical requests a second; a call that waits 30 s fails. The scripts do not share it | A04 §4.7 | FACT |
| The 15:40 job gets no data | it reports SUCCESS even when every symbol failed | A05 §3: DC-02 | FACT |
| Two writers of one candle | their time stamps have different forms and the table has no source column, so a minute can stand twice | A05 §3, §11: CA-04, DC-03 | FACT |
| A database is missing | an opener with write access creates an empty one | A03 §3, §4.9: D-03 | FACT |

### 6.4 Restart, end of day and handoff

- **Restart.** The instrument file is read again. The live candles start empty; stored rows are not read back. The feed starts again without subscriptions; the exit-retry list that could ask for one is lost (A05 §4.3: CA-20; A11 §3: P2-S177).
- **End of day, next session.** Steps 3.11 to 3.13 are the day's stored data. The nightly copies land in the project's own folder; no code takes them to another machine (A03 §3).
- **Handoff.** To workflow 4: the instrument cache and quotes. To workflow 5: quotes, tick sizes, and candles for the target manager, which follows no new trade at the committed wiring (A11 §3: P3-S012). To workflow 6: `candles`, metrics and the tables that reports read. To workflow 7: nothing of its own; the reconciler asks the broker itself.

### 6.5 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-10 | "live ticks arrive through the KiteTicker WebSocket" and minute candles are built | the parts exist and are connected, but no instrument is subscribed at the start; one exit-retry path can ask for ticks (A05 §4.1: LF-17) |
| RN-11 | "historical candles feed the S&R detector" and so the decision | the detector runs after the placement and gives no input to a decision at the committed values (A08 §3, §4.3, §4.9: VO-01) |
| RN-12 | screening and price derivation take live prices and candles from this workflow | they take broker quotes by request; no step of the screener receives candles (A07 §4.9: P09-S070; A09 §4.1) |
| RN-13 | the F&O ban list is an input | no program reads the table (A05 §3: FB-03; A07 §4.9: P09-S072) |

## 7. Workflow 4: From signal to trade decision

**In short.** An outside scanner posts a list of symbols to the engine's web address. The receiver checks and stores each symbol as one `signals` row and puts it on a queue in memory. A pool of five workers takes each signal through one fixed chain: stop checks, age, strategy, screening, price, size, risk, capital reservation, a pacing check, and then the order placer (workflow 5). Each stage can end the signal, and the row then names the stage. An approved decision is a set of values in memory plus a capital reservation; it is not stored as a decision of its own before the order step.

**Trigger.** A POST to `/webhook/<scanner_name>`. The code expects Chartink as the sender; which alerts arrived is UNKNOWN / NOT ESTABLISHED.

**Preconditions.** Workflow 1 has started the processor and then the web server; no kill is active; the time lies in the entry window; the scanner name is a key of the scanner map; the request passes the shared-secret check.

### 7.1 Intake

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 4.1 | A request reaches the web server (eight worker threads); its body is read, then the shutdown state and a limit for each sender's address are checked | `signals/webhook_receiver.py`; `main.py` L4000 | HTTP request → accepted, 503 or 429 | none, or one `webhook_audit` row | scanner service | A06 §4.1, §4.3: WI-05, WI-26, WD-09 | FACT |
| 4.2 | Checks in fixed order, the first failure answers: secret (401), scanner name (404), end-of-day branch, kill switch (403), queue depth (503), entry window (403), body (400) | the same | request → list of symbols, prices, trigger time | `webhook_audit` | none | A06 §4.1: WI-26, WI-04 | FACT |
| 4.3 | For each symbol: alias, excluded list, price, age, claim on the symbol, repeat within the window | the same | symbol → refused with a reason, or taken | claims and repeat cache, in memory | none | A06 §4.1, §4.3: WI-31, WD-17 | FACT |
| 4.4 | One `signals` row is stored with a fingerprint of scanner, symbol and five-minute slot; only then is the signal put on the queue | the same; `core/state_store.py` | taken symbol → row and queue item | `signals`, status QUEUED | none | A06 §4.3, §4.6: EV-17, WD-20 | FACT |
| 4.5 | One dispatcher takes each item at once and gives it to a pool of five workers, whose own waiting list has no limit | `signals/signal_processor.py` | queue item → worker | in memory | none | A06 §4.4: PQ-11, WD-10 | FACT |

### 7.2 Decision

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 4.6 | The worker writes PROCESSING, then checks again: kill switch, entry window, age (600 s from the trigger time), shadow guard | `signals/signal_processor.py` | signal → go on or reject | `signals` status | none | A06 §4.4, §4.11: PQ-12, PQ-18, EV-19 | FACT |
| 4.7 | The scanner name gives the strategy; strategy control says whether it will trade; then the strategy's own entry window and the strategy governor. 15 of the 16 strategy files are enabled | scanner map; `strategies/control.py`; `capital/strategy_governor.py` | names, switches, today's results → go on or reject | a pause of a strategy, in memory | none | A07 §3, §4.1: P02-S029; A09 §3: P06-S017; A02 §4.4 | FACT |
| 4.8 | Screening, starting at L998: a quote, a test of the distance to the circuit limits, ten scored steps, a minimum score of 60 | `screening/secondary_screener.py` | quote, strategy limits → passed with score and tier, or an end status | `signals` status, then one `screener_results` row | broker quote | A07 §3, §4.2: P03-S030, P03-S064, P03-S076 | FACT |
| 4.9 | Entry, stop and target are derived: a limit price beside the trigger, a percentage stop, a target of 1.5 times the risk; for 10 of the 16 strategies the entry and stop are derived again from a live quote | `signals/signal_processor.py` L1748 to L1895 | trigger price, quote, strategy file → three prices, not rounded | in memory | broker quote | A09 §3, §4.1: P01-S083, P01-S110 | FACT; INTERPRETATION for the committed set |
| 4.10 | Size: the smallest of a risk, a capital and a concentration quantity, times a factor for the tier, rounded down to a lot | `capital/position_sizer.py` | prices, capital snapshot, tier → quantity | none | none | A09 §3, §4.2: P02-S048, P02-S136 | FACT |
| 4.11 | Under one capital lock: positions of the strategy, one trade a day for a symbol and direction, ten risk checks, then the reservation | `capital/risk_engine.py`, `capital/fund_manager.py` | quantity, prices, open trades, day's result → approved and reserved, or reject | `fm_ledger` RESERVE; `signals` RESERVED | none | A09 §3, §4.3, §4.4: P03-S033, P03-S102, P04-S036 | FACT |
| 4.12 | The target is derived and the message "INTRADAY SIGNAL" is sent, before the pacing check | `signals/signal_processor.py`; notifier | values → message | none | Telegram | A06 §4.7, §4.11: ET-03, EV-22 | FACT |
| 4.13 | Last checks: kill switch and shutdown again; the entry throttle (20 s between any two entries, 300 s for a symbol) | the same; `signals/entry_throttle.py` | symbol → allowed or reject | time of the last entry, in memory, counted before the order | none | A06 §4.7, §4.11: ET-09, ET-10 | FACT |
| 4.14 | The decision is handed to the order placer in the same thread | `signals/signal_processor.py` L1446 | symbol, side, quantity, entry, stop, target, intent, signal and reservation number → workflow 5 | after its return: `signals` PROCESSED | none | A06 §4.7: ET-12; A10 §4.1: P1-S005, P1-S007 | FACT |

What does not take part at the committed values: the support-and-resistance detector runs after step 4.14 and only records (A08 §4.3, §4.9: VO-01); the retest path is off (A06 §4.7: ET-12); the V3 chain and the allocator are set to "shadow" and belong to A18, which was SKIPPED / NOT EXAMINED (D-79), so only their interface is known (A06 §4.11: EV-14).

### 7.3 Ends and other branches

| Branch | What the committed code does | Evidence | Label |
|---|---|---|---|
| Refused at the door | an answer to the sender; no `signals` row for a refused symbol | A06 §4.1, §4.6: WI-02, EV-17 | FACT |
| Same symbol already in work | refused as IN_PROCESS without a row, also for another scanner's signal | A06 §4.3: WD-07 | FACT |
| Queue full | the row is marked QUEUE_FULL and the sender gets 503; it goes on only when the sender tries again, which its published pages do not describe | A06 §3, §4.3: WD-05, WA-09, WD-12 | FACT |
| Too old | refused at the door without a row, or ended by the worker as REJECTED_EXPIRED; the worker's message calls a function that the notifier does not have, so none is sent | A06 §4.1, §4.4: WI-31, PQ-03; A14 §4.5: NC-01 | FACT |
| Strategy switched off | REJECTED_STRATEGY_CONTROL or REJECTED_TRADE_TYPE, before any screening | A07 §4.1: P02-S033 | FACT |
| Screening ends the signal | nine fixed end statuses and REJECTED_SCORE_n; a missing quote ends as SKIPPED_QUOTE_UNAVAILABLE; none is tried again | A07 §4.2: P03-S038, P03-S070, P03-S101 | FACT |
| Price, size or risk reject | REJECTED_ and the name of the check; an error in the sizer or the risk engine is written PLACEMENT_FAILED although no order was tried | A06 §4.6: EV-20; A09 §4.8: P02-S088, P03-S079 | FACT |
| Throttled | the reservation is released and the signal ends REJECTED_ENTRY_THROTTLED, after its message was already sent | A06 §4.7: ET-01, ET-03 | FACT |
| Kill switch | tested at five places: at the door, by the worker, as the first risk check, after the reservation, and by the placer | A06 §4.1, §4.4, §4.11: WI-26, PQ-18, EV-22; A09 §4.3: P03-S033; A10 §4.1: P1-S078; A13 §4.2: KW-S021 | FACT |
| End-of-day alert | goes to a watchlist worker of A18 and passes no kill switch and no entry window; 200 is answered whatever the worker does | A06 §4.1: WI-04, WI-16. The worker: SKIPPED / NOT EXAMINED (D-79) | FACT for the receiver |
| Pullback wait | six strategy files ask for it, but nothing feeds the gate: they enter directly, and without the new derivation from a live quote | A07 §4.6, §11: P06-S043, P06-S046, EG-01; A09 §4.1: P01-S091 | FACT |

**Retry.** Only one case is tried again: the engine's own rate limiter refuses the order. The signal goes back on the queue at once, up to three times, runs the whole chain again and keeps its first age; each run adds a `screener_results` row, and the throttle usually meets its own first count (A06 §4.4, §4.7: PQ-04, ET-02; A07 §3; A10 §4.1: P1-S103; the limiter: A04 §4.7). A timeout at the broker is not tried again; workflow 5 follows it.

### 7.4 Restart, end of day and handoff

- **Restart.** The queue, the claims, the repeat cache and the marks of the throttle are in memory only. A row left QUEUED, PROCESSING, PASSED or RESERVED is read by no start-up code and never becomes a trade; the clean-up job turns only PROCESSING rows of earlier days into EXPIRED (A06 §3, §4.3, §4.6: WD-16, EV-08). Ledger rows of a reservation without an open trade are not replayed (A09 §3, §4.5: P05-S034). Stored rows of the entry gate are the one exception: they can be taken up again after a restart (A07 §4.6: P06-S006).
- **End of day.** Outside the entry window the door answers 403; a soft or hard kill does the same (A06 §4.1). At a stop the receiver is stopped first and the worker pool is waited for, without a limit (A06 §4.9: WI-03, PQ-02).
- **Handoff.** To workflow 5: the values of step 4.14 and one reservation. To workflow 6: `signals`, `webhook_audit`, `screener_results`, evidence records and the signal message. To workflow 8: a kill from the ledger's own checks (A09 §3, §4.4: P04-S026).

### 7.5 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-14 | screening draws on "hard gates, quality score, entry gate" | the hard gate only logs at the committed "shadow" mode, and the entry gate receives no new signal (A07 §3; A07 §11: EG-01) |
| RN-15 | the kill switch is the "last-mile gate" | it is tested at five places, the first at the door (A06 §4.1: WI-26; A10 §4.1: P1-S078) |
| RN-16 | the receiver "enforces back-pressure and expiry" | two notions of age stand side by side; the stored `expires_at` is not the one that the code applies (A06 §4.4, §11: WA-10) |
| RN-17 | the V3 engines and the retest monitor "appear beside this path" | the retest path is off at the committed value; the V3 parts are A18's and were not examined (A06 §4.11: EV-14) |

## 8. Workflow 5: Orders and positions

**In short.** One method, `OrderPlacer.place()`, turns an approved decision into a trade row and one limit order at the broker. A monitor asks the broker for the state of each watched order. When the entry fills, the reserved capital becomes used capital, the trade becomes OPEN, and a stop and a target are placed: for an intraday trade as two separate orders, for a delivery trade as one OCO order kept by the broker. When either exit fills, the trade is closed, the other order is cancelled and the capital is released. Every failure on the way ends in a retry, in an emergency exit with a hard kill, or in a state that only the reconciler or a person can resolve.

**Trigger.** The call from the signal processor (step 4.14). Two more callers exist: the gate route, reachable only through stored gate rows, and the retest route, which is not built at the committed values (A10 §4.1: P1-S016, P1-S021).

**Preconditions.** A reservation in the ledger; no kill; the time before 15:15; the broker session valid.

### 8.1 Entry

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 5.1 | The reward-to-risk ratio is tested, then the trade row is written and linked to the signal | `orders/order_placer.py`, `orders/order_manager.py` | decision → trade number | `trades` PENDING_FILL; `signals.trade_id` | none | A10 §4.1, §4.2: P1-S050, P2-S087 | FACT |
| 5.2 | Checks in order: kill switch, 15:15 cut-off, slippage against the trigger, price drift (with a top-up of the reservation) and the kill switch again. The liquidity check is written but not switched on by the wiring | the same | live quote → go on, or decline by an exception | `trades`: PENDING; `fm_ledger` TOP_UP in the drift case | broker quote | A10 §4.1: P1-S067, P1-S075, P1-S078, AE-12 | FACT |
| 5.3 | One entry order is sent, always by the LIMIT_TRIPLE protocol; the strategies' own `order_protocol` entry is read by no placement code | `orders/order_protocol_limit.py`; broker adapter | symbol, side, quantity, price → broker order number | limiter token; price rounded to the tick by the adapter | broker order | A10 §3, §4.2, §11: P2-S037, P2-S110, AS-01; A04 §4.4 | FACT |
| 5.4 | After the broker's answer: the entry order row, the fill map and the watch list; the message "ORDER PLACED" goes out on acceptance, not on fill | order placer; `broker/order_monitor.py` | order number → watched order | `orders`; fill map in memory | Telegram | A10 §4.2: P2-S058, P2-S086, AS-07, AS-11 | FACT |
| 5.5 | The monitor asks the state of each watched order in every cycle, on one thread, and publishes changes | `broker/order_monitor.py` | order history → events | `orders` status; state machine in memory | broker REST | A04 §4.8; A10 §4.3: P3-S020 | FACT |
| 5.6 | Full fill: the reservation becomes used capital, the fill is recorded, the trade is OPEN | order placer; `capital/fund_manager.py` | fill quantity and price → committed margin | `fm_ledger` COMMIT; `trades` OPEN | none | A10 §4.3: P3-S043; A09 §4.4: P04-S063 | FACT |

### 8.2 Protection and position

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 5.7 | Intraday (MIS): the target is worked out again from the fill price, then a stop order and a target order are placed, on the monitor's thread | order placer, `place_deferred_exits` | fill, stop, ratio → two exit orders | two `orders` rows; watch list; a verdict about the protection | broker orders | A11 §3, §4.1: P1-S031, P7-S078; A10 §4.3: P3A-S001 | FACT |
| 5.8 | Delivery (CNC): one OCO order with both legs is placed at the broker instead | `orders/cnc_gtt.py` | the same → one OCO number | `gtt_state` | broker OCO order | A11 §4.5: P5-S016, P5-S032 | FACT |
| 5.9 | The position waits. Three parts look after it: the target-retry thread (a missing target), the exit-retry list (exits refused for their price) and, for delivery, a monitor called in each reconciler cycle | `orders/tgt_retry_manager.py`; order placer; `orders/cnc_gtt_monitor.py` | rows, ticks, broker answers → repairs | `orders`, `gtt_state`; the exit-retry list in memory | broker | A11 §3, §4.2, §4.5: P2-S006, P2-S076, P5-S043 | FACT |
| 5.10 | An exit order fills: the trade is closed with its result and costs, the message is sent, the other order is cancelled, the used capital is released and the result is booked | order placer L2370, order manager, fund manager | exit fill → closed trade | `trades` CLOSED; `fm_ledger`; `orders` | broker cancel; Telegram | A11 §3, §4.4: P4-S092, P4-S118, P7-S009; A09 §4.4: P04-S086 | FACT |
| 5.11 | Delivery: the monitor sees that the OCO order has fired, closes the trade and releases the capital; the price is taken from the day's trades of the symbol | `orders/cnc_gtt_monitor.py` | OCO state → closed trade | `trades`, `gtt_state`, `fm_ledger` | broker | A11 §4.5: P5-S062 | FACT |
| 5.12 | For each fill a slippage record is written beside the order path | slippage recorder | fill, quote → rows | slippage tables | broker quote | A11 §3, §4.6: P6-S013, P6-S015 | FACT |

What exists in the code but follows no trade at the committed wiring: the smart target (built, receives no new trade), breakeven and stop-breach monitors (never built), the structure exit (off), the shadow tracker (off) and the cover-order protocol (A11 §3: P7-S004, P3-S007, P4-S009, P6-S004; A10 §4.2: P2-S025).

### 8.3 Entry: other branches

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| Declined before the broker | the trade ends REJECTED or FAILED, the reservation is released, the signal ends PLACEMENT_FAILED; the caller cannot tell it from a broker failure | A10 §4.1, §11: P1-S079, P1-S080, AE-01 | FACT |
| Rejected by the broker | FAILED; one kind (code 16388) is tried once more after the margin is read again | A10 §4.2, §10: P2-S047, AS-03 | FACT |
| Broker says "too many requests" | up to three more tries at once, with the same tag | A10 §4.2: P2-S047 | FACT |
| No answer in time | the trade is marked UNKNOWN_IN_FLIGHT, the reservation stays held, nothing is sent again; the list for its recovery is read by nothing, because the reconciler is built without the order placer | A10 §3, §4.2, §4.4, §11: P2-S053, P5-S014, AX-01 | FACT; INTERPRETATION for "never read" |
| Another kind of error | leaves `place()` with no clean-up | A10 §4.2, §11: P2-S054, AS-02 | FACT |
| The order row cannot be written | the broker order is cancelled, the trade FAILED, hard kill | A10 §4.2: P2-S058, P2-S066 | FACT |
| Partial fill | the first partial answer makes the monitor cancel the rest; what was filled is committed, opened and protected. The message about it is called without a required value and is not sent | A10 §4.3, §11: P3-S023, AL-04 | FACT; INTERPRETATION for the message |
| No fill in time | the monitor cancels; with success the reservation is released and the trade is FAILED | A10 §4.3: P3-S063 | FACT |
| That cancel fails | the trade is written FAILED although the order may still be live; for a partial fill nothing is written and the part stays unprotected | A10 §4.3, §11: AL-02, AL-03 | FACT |

### 8.4 Protection and exit: other branches

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| The target fails after the stop was accepted | the trade goes on with the stop only and is marked for the target-retry thread, which also stands still under a soft kill | A11 §3, §4.1, §4.2: P1-S080, P1-S084, P2-S025 | FACT |
| The stop is refused for its price | the exit waits in the retry list; only a tick starts the retry, and a rule of 180 s drops it, also only on a tick | A11 §3, §4.2: P2-S099, P2-S188 | FACT |
| Protection cannot be placed | emergency exit by a limit order through the price, then a hard kill | A11 §4.2: P2-S119, P2-S134 | FACT |
| The emergency quantity | is the symbol's net position over all products, not the trade's | A11 §3, §11: P2-S138, RQ-16 | FACT |
| An exit order ends without a fill (cancelled, rejected) | the entry in the fill map is removed and a log line written; the reconciler is the next to notice | A11 §11: XF-19 | FACT |
| An exit fills for less than the trade | the whole trade is closed, with one warning | A11 §11: XF-27 | FACT; occurrence UNKNOWN / NOT ESTABLISHED |
| Several exit paths at once | no lock or mark is shared between them; the close and the release happen once, the broker orders can be sent twice | A11 §3, §11: P7-S029, P7-S040, LC-02 | FACT; INTERPRETATION |
| The process stops between two database writes | each write is a transaction of its own, so a part of the change can be missing | A03 §4.4 | INTERPRETATION |
| A message is slow | it is sent in the thread that reports the event, with a limit of 8 s at the committed settings for the Telegram part; the thread that asks the broker for the state of all orders waits as well | A14 §4.4: NS-S024, NS-S028, OW-01 | FACT |
| Another workflow acts on the same trade | the reconciler can close it, make it smaller or place a stop again, in its own thread (workflow 7) | A12 §4.5: RC-S011, RC-S038, RC-S052 | FACT |
| Delivery: a part of the state does not match (quantity, missing OCO order) | the monitor's ladder: place again, or delete the order, mark the row for a person and alert; the mark has no code that clears it | A11 §4.5, §11: P5-S072, GT-20, GT-21 | FACT |
| Delivery: the position was closed by other means | it is recorded as "GTT_EXIT" | A11 §11: GT-13 | FACT; KNOWN DEFECT contested, none given |
| Loss limit reached by a close | the daily-loss callback starts the end-of-day run (workflow 7, section 10.5) | A09 §3, §4.4: P04-S096 | FACT |

### 8.5 Restart, end of day and handoff

- **Restart.** Stop, target and end-of-day orders are taken up again from `orders`. An entry order that still works at the broker is watched by the monitor, but its fill reaches no handler: no commit, no protection, no log line (A10 §4.6: P5-S049, AL-01; A11 §11: LC-05). Trades PENDING_FILL and UNKNOWN_IN_FLIGHT are read by no start-up path (A10 §4.6: P5-S050). The exit-retry list is lost without a trace (A11 §3, §4.2: P2-S177). The delivery OCO orders are read back from `gtt_state` (A11 §4.5: P5-S096).
- **End of day.** Intraday trades go to the close (workflow 7); delivery trades stay under their OCO order.
- **Handoff.** To workflow 6: events, messages, `trades`, `orders`, slippage rows. To workflow 7: open trades and orders, EXITING marks, OCO state. To workflow 8: hard kills from a failed protection, a failed commit or a failed order row.

### 8.6 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-18 | entry orders are placed by "order protocols for CO and limit orders" | every entry uses the limit protocol at the committed wiring; which protocol production used is UNKNOWN / NOT ESTABLISHED (A10 §3, §4.2: P2-S110, P2-S116) |
| RN-19 | the position is managed by "target, breakeven, structure-exit, stop-loss-breach and target-retry managers" | only the target-retry manager acts on new trades (A11 §3: P7-S004, P3-S012) |
| RN-20 | the reservation is "committed on a fill or released on failure" | true for the described path; after a time-out it stays held, and after some failed cancels too (A10 §4.2, §4.3: P2-S053, P3-S063) |

## 9. Workflow 6: Monitoring, alerts and reports

**In short.** The trading process tells a person about events by Telegram in the moment they happen, and by an alert file that a separate watcher turns into an e-mail. Beside the engine, scheduled programs look at the machine, the jobs, the settings and the day's results, and end in reports. The parts do not form one chain: each has its own rule for good and bad, and several say "in order" when they could not look. Whether any message was sent, arrived or was read is UNKNOWN / NOT ESTABLISHED.

**Trigger.** An event in the engine or in a job; the once-a-minute loops of the alert watcher and the security watcher; the declared times of workflow 2.

**Preconditions.** Telegram and mail values in the environment; the switch for alerts on; the alert watcher's unit installed and running, which is UNKNOWN / NOT ESTABLISHED (A14 §8: SW-U01); for the evening programs, a database that can be opened.

### 9.1 From an event to a person

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 6.1 | A part of the engine or a job hands over an alert; the records count 118 calls in 53 files. The call runs in the thread that reports the event, and that thread waits | callers in most topics; `alerts/telegram_notifier.py` | severity word, title, text → call | none | none | A14 §3, §4.5: CS-S002, NS-S028 | FACT |
| 6.2 | The severity word alone decides the way: CRITICAL gives an alert file and Telegram; ERROR gives Telegram and, when that fails, a line in the failed-alerts log; every other word gives Telegram only | the same | word → way | alert file `.flag`; failed-alerts log | Telegram | A14 §4.1: NS-S010, NS-S011 | FACT |
| 6.3 | The alert watcher looks once a minute for alert files: up to three go out as single e-mails, more as one digest | `scripts/alert_watcher.py`, run by its own unit | file → e-mail | the file is renamed `.delivered`, or `.failed` after five passes with an error | mail server | A14 §4.3: SW-S006, SW-S014, SW-S027 | FACT as declared |
| 6.4 | Ten jobs send an alert about their own run: a failed job gives CRITICAL or ERROR, a critical job also reports success | job alert helper | exit of the job → alert | as step 6.2 | Telegram | A14 §4.6: CM-S002 | FACT |
| 6.5 | The day's fixed messages of the engine: "System Active" at the start, orders and fills, the 14:45 pre-alert, an expired token, kills, the end-of-day summary | trading process | workflows 1, 4, 5, 7 and 8 | none | Telegram | A01 §4.4; A10 §4.2: AS-11; A12 §4.3: EM-S047; A13 §4.3: KW-S031; A04 §4.2 | FACT |

### 9.2 What the engine writes for later readers

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 6.6 | Log lines go to files of the day; 207 of 473 calls that name a trade, a signal or an order do not reach the trades file | logging setup | event → line | log files; a record is dropped when the logging queue is full | none | A15 §4.1: LG-01; A03 §4.7 | FACT |
| 6.7 | One evidence line is written for each signal decision, in the thread that handles the signal; no program reads the rows | `core/evidence_contract.py` | decision → JSON line | evidence file of the day | none | A15 §4.2: EV-30, EV-35 | FACT |
| 6.8 | The health server answers on the machine itself only: `/health` with 200 or 503, `/metrics` always with 200 | health server in the trading process | question → state of database, token, kill, target retries and three threads | none | loopback page | A15 §4.5: HP-30, HP-32 | FACT |

### 9.3 The watchers and reports, by the declared time

| Step | Time (IST) | What it looks at | Component | Output and state kept | Reader or handoff | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 6.9 | every minute | sessions, keys, a list of files, copies of data | security watcher, run by a unit | its own state file; Telegram, and an alert file only for CRITICAL | person; Control Tower | A17 §4.5: SG-S027, SG-S031 | FACT as declared |
| 6.10 | 08:20 | five ways of alerting; quiet when all are good | `scripts/monitoring_canary.py` | heartbeat; alert | person | A15 §4.5: HP-35 | FACT as declared |
| 6.11 | 08:30, 09:14, 09:15 | readiness (workflow 1, steps 1.18 to 1.20) | pre-flight | result file of the day | officer at 09:20 | A20 §3 | FACT as declared |
| 6.12 | 09:00 to 15:55, every 5 minutes | whether the trading unit is "active"; seven metrics | `scripts/liveness_probe.py`, `scripts/capture_metrics_baseline.py` | `system_metrics`; alert | person | A15 §4.5, §4.6: HP-01, MD-30 | FACT as declared |
| 6.13 | 09:20 | overnight jobs, pre-flight result, table of strategies | `scripts/cron_officer.py --briefing` | heartbeat; Telegram, and e-mail when CRITICAL | person | A16 §4.5: OF-S014, OF-S026 | FACT as declared |
| 6.14 | 15:50 | best and worst price of each closed trade | excursion run | one record for the run, figures for each trade; heartbeat | Control Tower | A15 §4.7: XR-30 | FACT as declared |
| 6.15 | 16:01 to 17:00 | the day's trades, strategies and logs, in reports and AI-written texts; the candle check | reports and AI programs (set aside, D-77); `gemini_data_integrity_check.py` | workbooks, tables, texts | person | A15 §4.4, §4.10: SP-S201 | FACT as declared |
| 6.16 | 17:05 | sizes, disk, the security watcher's file, job signs, settings, excursions, six stages of the day | `ops/control_tower/runner.py` | findings with a score in the `control_tower_*` tables; CRITICAL on each run, HIGH once | person; dashboard (one table) | A15 §4.9: CT-S041, TW-34 | FACT as declared |
| 6.17 | 18:00 | a sign of each monitored job due by then; the installed crontab against the registry | `scripts/check_cron_drift.py` | heartbeat; message | person; watchdog | A16 §4.5: OF-S030, OF-S031 | FACT as declared |
| 6.18 | 18:45 | twelve checks of the trading day | `scripts/system_manager.py` | report; on a violation CRITICAL, in some cases a soft kill | person; workflow 8 | A15 §4.8: SM-30 | FACT as declared |
| 6.19 | 18:50 | every job of the day, by its sign | `scripts/cron_officer.py --eod-summary` | report by e-mail and Telegram; heartbeat | person; watchdog | A16 §4.5: OF-S018, OF-S026 | FACT as declared |
| 6.20 | 19:30 | whether steps 6.17 and 6.19 left a row | `scripts/cron_watchdog.py`, by a systemd timer | alert file | alert watcher | A16 §4.5: OF-S040 | FACT as declared |

External boundary in this table: the service manager (6.12), the broker (6.11, 6.14, 6.15), an AI service (6.15), and Telegram or the mail server for each message.

The dashboard is a separate web program that, by its own texts, only reads. It was set aside from the audit (D-77), so S2 follows no step through it (A15 §4.10).

### 9.4 Alternate branches and retry

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| Alerts switched off | nothing is sent, no alert file is written, and the caller gets "success"; files already waiting are renamed `.delivered` | A14 §4.1, §4.3: NS-S012, SW-S037 | FACT |
| Telegram fails | CRITICAL still has its file, ERROR its log line; every other message is lost without its text | A14 §3, §4.1: NS-S010, NS-S036 | FACT |
| The mail server fails | five passes, about four minutes, then `.failed`; Telegram is not tried on this way, and no program looks at such files | A14 §4.3: SW-S027, WT-03 | FACT |
| An uncaught error in the watcher | the watcher ends, is started again after 10 seconds, at most five times in 300 seconds, and then stays down; one bad file is enough | A14 §4.3: SW-S040, WT-02 | FACT |
| Trading waits for a message | at 22 places a further step of trading stands behind a sending call | A14 §3, §4.4: OW-01 | FACT |
| Calls that cannot send | four calls do not fit the function that they name; two of these events leave no message: a partly filled order and a signal that was too old | A14 §4.5, §10: CS-S042, NC-01; A10 §11: AL-04 | FACT; KNOWN DEFECT (provisional) for the old signal |
| Notices of the square-off | written down as accepted even when nothing was sent | A14 §4.6, §10: CM-S032, DV-01 | KNOWN DEFECT (provisional) |
| Hard kill | only one of its six causes sends a message that names it | A13 §4.3, §11: TB-S070, BK-07 | FACT |
| A stored kill, of any date | the liveness probe takes it as "parked by operator" and stays silent | A13 §4.6, §11: RR-S099, RV-10 | FACT |
| A hanging process, or a loop of restarts | mostly counts as alive for the probe | A15 §4.5: HP-01 | FACT |
| A core thread dies after the morning | the health page turns bad, but only the pre-flight asks it: at 09:14, and once more after a restart before 09:20 | A15 §4.5, §11: HP-02 | FACT |
| Checks without input | several checks report a good word when they could not look: the candle check, the excursion run, nine lines of the evening check, the Control Tower's stages | A15 §4.4, §4.7, §4.8, §4.9: CC-01, XR-01, SM-05, TW-01, TW-02 | FACT; INTERPRETATION in part, as each record says; XR-01 and TW-01 are KNOWN DEFECT (provisional) |
| One job is always reported missing | `evidence_backup` is watched by a row that its program never writes, so every briefing and every evening report is CRITICAL | A16 §4.5, §11: OF-S015, JR-07, CW-02 | INTERPRETATION |
| The same job judged twice | five readers use five sets of rules, so one job can be done for one and failed for another | A16 §4.5, §11: CW-16 | FACT |
| The officer's report cannot be delivered | its run still counts as SUCCESS, and the watchdog asks only for the row | A16 §4.5, §11: OF-S027, CW-06, CW-12 | FACT |
| Retry | no scheduled watcher runs a second time; a job that failed is reported and not repeated, except for the four of workflow 2, section 5.2 | A16 §4.3: HB-S037, HB-S038 | FACT |

### 9.5 Restart, end of day and handoff

- **Restart.** Alert files wait on disk, so the alert watcher can go on after a restart. Counters of the evidence writer begin again (A15 §4.2: EV-03), and counts of the effect telemetry are written at an orderly end only (A15 §4.3: TL-10).
- **End of day.** The last scheduled look is at 19:30. A run that ends after 18:50, and the runs of Saturday and Sunday, stand in no officer's report (A16 §4.5: OF-S018, OF-S019). From 16:00 to 17:35 no program watches the trading service (A15 §4.5: HP-03).
- **Next session.** Delivered files are deleted after seven days; the others stay without a limit (A14 §4.7: SR-S001). A soft kill from step 6.18 is cleared by the next start (A15 §4.8: SM-04).
- **Handoff.** To the operator: every message and report. Only two outputs go back into a workflow by code: the soft kill of step 6.18 (workflow 8), and the pre-flight's repairs (workflow 1). No code asks whether a person has seen an alert (A14 §3: NS-S019).

### 9.6 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-21 | "a CRITICAL always has a fallback path" | it has an alert file beside Telegram; with the switch off it has neither, and a mail error ends in `.failed` without a reader (A14 §4.1, §4.3: NS-S012, WT-03) |
| RN-22 | UptimeRobot watches the `/health` route | the committed note asks for a page that the program offers on the machine itself only, so the described outside monitor cannot work (A17 §11: UN-07) |
| RN-23 | the outputs include records in the state store, "for example `telegram_alerts`" | that table has no writer (A14 §4.7: SR-S010) |

## 10. Workflow 7: Reconciliation and end of session, square-off

**In short.** The reconciler compares local records with the broker every 15 seconds through the session and corrects the local side, sometimes with an order. Near the close three separate mechanisms act at four times: two MIS passes (15:03, 15:06), a force close that only stops new trades and cancels waiting entries (15:15), and an end-of-day square-off (15:17). Neither square-off closes a local trade by itself; the reconciler does that when the broker no longer shows the position. Four scheduled jobs then check the result, and the process ends itself after 17:35.

**Trigger.** The reconciler's timer; four configured times; the daily-loss callback (which starts the end-of-day run at any hour); the cron times after the close.

**Preconditions.** A running engine; a broker session that is still valid; for each local close, a broker answer that no longer shows the symbol. A database that can be written.

### 10.1 The reconciler's cycle in the session

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 7.1 | One cycle at the start, one when the thread starts, then every 15 s; a second call returns at once while one runs | `orders/order_reconciler.py`; `main.py` L3880, L3961 | timer → snapshot of positions, open orders, trades of the day, quotes, margins | in memory | broker reads | A12 §3, §4.1, §4.5: RC-S003, RC-S004, RC-S006; A01 §4.4: C41 | FACT |
| 7.2 | A local trade without a broker position (CHECK1) is marked closed, its legs are cancelled, its result is booked and its capital released | the same | one position answer → closed trade | `trades` CLOSED_MANUAL, closure source, `fm_ledger`, `reconciliation_log` | broker cancels | A12 §4.5: RC-S011, RC-S020, AR-48 | FACT |
| 7.3 | A broker position without a local trade (CHECK2) is not adopted; an over-sell is covered once a day | the same | snapshot → log line, or a market order | none for the position | broker order | A12 §4.5, §11: RC-S030, AR-28, AR-10 | FACT |
| 7.4 | Different quantities (CHECK4, CHECK5): a smaller one reduces the trade and releases the slice; a larger one is logged and published | the same | quantities → smaller trade | `trades`, `fm_ledger` | broker cancels of both legs | A12 §4.5: RC-S038, RC-S041, AR-12 | FACT |
| 7.5 | A missing stop (CHECK9, G5b): an emergency market exit with a soft kill, or a stop placed again | the same | active stop row without a broker order → order | `orders`, kill state | broker orders | A12 §4.5, §11: RC-S047, RC-S052, AR-15, AR-17 | FACT |
| 7.6 | Capital: one check alerts on a difference, another feeds the kill ladder; market values are refreshed for the pre-trade loss gate | the same, with the fund manager | margins, ledger → alert or kill | kill state | broker margins | A12 §4.5: RC-S059, RC-S061; A13 §4.3: TB-S050 | FACT |

### 10.2 The close

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 7.7 | 15:03 and 15:06, MIS passes: for each broker position with product MIS, whoever opened it, the local stop and target orders are cancelled, then a market order with a protection band (1.5 %, then 2.5 %) is sent; the positions are read once afterwards | `orders/mis_autosquareoff.py`; `core/mis_squareoff_timing.py` | broker positions → exits | no order row, no trade change; pass flags in memory | broker cancels and orders | A12 §3, §4.2, §11: EM-S018, EM-S027, EM-S029, AM-03, AM-05 | FACT |
| 7.8 | 15:15, force close: the order monitor cancels the entry orders that it tracks and calls a callback that stops new trades and alerts; it closes no position | `broker/order_monitor.py`; `main.py` callback | clock → soft kill | `kill_switch_state`; the date in memory | broker cancels; Telegram | A12 §4.7: SN-S080, SN-S082; A13 §4.3: TB-S030; A04 §11: MO-17 | FACT |
| 7.9 | 15:17, end-of-day square-off, first part: a log row is written first; a soft kill is set unless one is active; pass 1 is written to cancel entries that still wait, but finds none, because it looks for another status than the one that such a trade has; then the stop and target orders of open intraday trades are cancelled | `orders/eod_squareoff.py` | `trades` → cancelled legs | `eod_squareoff_log` IN_PROGRESS; `trades`, `orders` | broker cancels | A12 §4.3: EM-S041, EM-S044, EQ-13 | FACT; KNOWN DEFECT (provisional) for the entries |
| 7.10 | Second part, after 2 s: a limit order 1 % through the last price for each open intraday trade; what is not filled after 120 s becomes a market order without a protection band | the same | broker quantity → exits | `orders` rows of kind EOD | broker orders | A12 §4.3, §11: EM-S051, EM-S055, EM-S058, EQ-08 | FACT |
| 7.11 | Third part: a last read of the positions; leftover MIS and CO positions of symbols traded that day are flattened, except those of the second part | the same | broker positions → exits | no order row | broker orders | A12 §4.3, §11: EM-S060, EQ-18 | FACT |
| 7.12 | End of the run: completion row, database checkpoint, completion event, reset of the day's result, resume of its own kill (if it set one), daily summary | the same | counts → summary | `eod_squareoff_log`; kill state; the day's P&L set to 0 | Telegram | A12 §4.3, §4.7: EM-S046, EM-S047, SN-S083; A03 §11: D-14 | FACT |
| 7.13 | The local trades close when the reconciler no longer sees the symbol (step 7.2), and are usually named as an external close when the exit wrote no order row | reconciler | broker positions → CLOSED_MANUAL | `trades`, `fm_ledger` | none | A12 §3, §4.4, §11: RC-S013, RC-S023, AR-07 | INTERPRETATION |

### 10.3 After the close

| Step | What happens | Component | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 7.14 | 15:45: broker net positions against local open trades, by symbol | `scripts/reconcile_positions.py` | both sides → rows, exit code | `position_reconciliation`; no row on a flat day or a broker failure | broker positions | A12 §4.6, §11: SN-S010, EJ-02, EJ-03 | FACT as declared |
| 7.15 | 15:50: old signals expire; earlier-day orders of finished trades are marked CANCELLED without a look at the broker; trailing state of trades that are not open is deleted | `scripts/eod_cleanup.py` | tables → cleaned tables | `signals`, `orders`, `smart_tgt_state` | none | A12 §4.6, §11: SN-S020, EJ-04 | FACT as declared |
| 7.16 | 15:55: check of local tables only; it cannot reach VERIFIED on a scheduled run, because the row that it needs is written at 15:58 | `scripts/eod_verify.py` | local tables → status, INFO message | `eod_verification` | Telegram | A12 §4.6, §11: SN-S030, SN-S035, EJ-05, EJ-15 | FACT as declared |
| 7.17 | 15:58: five comparisons with the broker, in shadow (nothing depends on the result) | `scripts/eod_broker_reconcile.py` | broker, rows of 7.14 and 7.16 → row, INFO message | `eod_broker_reconciliation`, `pnl_reconciliation` | broker | A12 §4.6: SN-S050, EJ-06 | FACT as declared |
| 7.18 | After 17:35 the engine ends itself; an intraday trade that is still open locally keeps it up, a delivery position and an EXITING trade do not | `main.py` L1525, `_shutdown` L1599 to L1831 | clock, open trades → orderly end | SHUTDOWN event; checkpoint; store closed | broker cancels of waiting entries; Telegram | A01 §3, §4.5: C20; A12 §4.8: SN-S113 | FACT |

The order of steps 7.14 to 7.17 rests on their times only; no job waits for the one before it (A16 §4.3: DG-S057).

### 10.4 Product paths kept apart

| Path | What acts on it at the close | Evidence | Label |
|---|---|---|---|
| MIS (intraday) | the two MIS passes, the end-of-day run, the residual sweep, then the broker's own square-off, which the broker's page gives as 3:25 PM (read on 21-Dec-2026) | A12 §4.2, §4.3: EM-S005 | FACT |
| CNC (delivery) | none of them: a delivery position stays open under an OCO order at the broker, watched by a monitor of its own (workflow 5) | A12 §4.8: SN-S113; A11 §4.5 | FACT |
| CO (cover order) | code exists in the end-of-day run; no CO trade is produced at the committed wiring | A12 §11: EQ-12 | FACT |
| A person's own position | the MIS passes include it; the reconciler and the residual sweep leave it alone | A12 §11: AM-03, AR-10 | FACT; OPEN FOR RAMA in A12-01 |

### 10.5 Alternate branches and retry

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| Daily loss limit reached | the whole end-of-day run is started at once, on the thread that released the capital; the soft kill comes after it; a successful run switches 15:17 off for that day | A12 §4.1: EM-S039; A13 §4.3: TB-S033 | FACT |
| A cancel of a protective order fails | the MIS pass sends no exit for that symbol; the end-of-day run sends its exit all the same | A12 §4.2, §4.3: AM-15, EQ-27 | FACT |
| MIS pass 1 breaks off | tried up to three times; the second pass is tried again every five seconds without a limit | A14 §4.6: JN-06 | FACT |
| The kill-switch call or a first read fails in the end-of-day run | the row stays IN_PROGRESS and the whole run is repeated every 5 s while the error lasts | A12 §4.3, §11: EM-S077, EQ-04 | FACT |
| The positions answer has no usable list | read as "no positions": exits can be dropped, and CHECK1 can close every open intraday trade in the records | A12 §4.2, §4.3, §4.5: AM-16, EQ-29, AR-09 | FACT for the code; no case is established |
| An error in one reconciler step | the cycle ends there; its log rows are not written; the next cycle begins in 15 s | A12 §4.5, §11: AR-02, AR-51 | FACT |
| An end-of-day exit becomes a market order | it carries no protection band; by the broker's published rule, as the record gives it, such an order is rejected | A12 §4.3, §11: EQ-08 | FACT for the order; OPEN FOR RAMA in the record |
| A trade stuck in EXITING for 30 minutes | closed when flat, set back to OPEN when still held | A12 §4.5: RC-S026 | FACT |
| An entry that timed out at the broker | the reconciler has a step for it, which never runs, because it is built without the order placer | A10 §4.4: P5-S014; A12 §11: AR-23 | FACT; INTERPRETATION for "never" |
| P&L reconciliation script | not scheduled; its kill is not wired | A12 §4.6, §11: SN-S040, EJ-01 | FACT |

### 10.6 Restart, next session and handoff

- **Restart around the close.** After 15:06, pass 2 runs at the first poll. A row IN_PROGRESS repeats the whole end-of-day run before the first reconciliation. Without a row, a start between 15:17 and 15:30 runs late; after 15:30 the recovery declines and alerts, but the scheduler's first poll then runs it all the same (A12 §4.1: EM-S015, EM-S064, EQ-21). A same-day kill with an open trade ends the start with exit 4 before any of this (A12 §11: EQ-23).
- **What passes to the next day.** Delivery trades and their OCO orders; the kill row, cleared by date at the next start; the end-of-day row; the one-day MIS blocklist file (A12 §4.8: SN-S110, EM-S069). No A12 file states what must be ready for the next session (A12 §4.8).
- **Handoff.** To workflow 6: messages, rows and exit codes, and the day's trades, which the evening check reads at 18:45 (A15 §4.8: SM-30). To workflow 8: kills, unfinished rows and unprotected positions. To the next day's workflow 1: the stored state.

### 10.7 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-24 | at 15:17 intraday positions are exited with MARKET orders | first limit orders, then market orders for what is left after 120 s (A12 §4.3: EM-S051) |
| RN-25 | the MIS orchestrator runs alongside the 15:17 run | it is written to run before it, at 15:03 and 15:06, and shares no state with it (A12 §3, §4.9: EM-S066) |
| RN-26 | the end-of-day run exits the positions and the day is flat | it closes no local trade itself; the reconciler does (A12 §3, §11: RC-S071, EQ-17) |
| RN-27 | the post-market jobs "verify" and "reconcile with the broker" | the first reads local tables only and cannot reach VERIFIED when scheduled; the second runs in shadow (A12 §4.6, §11: EJ-05, EJ-06) |

## 11. Workflow 8: Failure, restart and recovery

**In short.** The trading process has no recovery inside itself: a worker that dies is not started again, and a rejected token is never replaced. Protection comes from the kill switch, which stops entries (soft) or stops entries and flattens intraday positions (hard) while the process stays up. Recovery is a new process: the service manager or the token watcher starts it, and the start rebuilds what the database and the broker still show. Several states are lost on the way.

**Trigger.** One of 19 wired places that raise a kill (13 soft, 6 hard, all automatic); an exception that leaves the main function; a stop or a crash of the process; a person's command.

**Preconditions.** For a kill: a database that can be written, since the state is stored first. For an automatic restart: the declared units installed and running, which is UNKNOWN / NOT ESTABLISHED (A17 §8: UL-U01).

### 11.1 From a failure to a stored state

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 8.1 | A trigger is met: failed order polls or authentication errors, entry time-outs, clock, token, market data, daily loss, capital difference, unrecorded or unprotected entry, orphan order, missing stop | order monitor, order placer, reconciler, fund manager, live feed, token monitor, time authority | counters, amounts, answers → call of the kill switch | most counters in memory only | broker answers | A13 §3, §4.3: TB-S001, TB-S022, TB-S053 | FACT |
| 8.2 | The new state is written to the database first, then set in memory; when the write fails there is no kill and no flatten | `capital/kill_switch.py` | cause → SOFT_KILL or HARD_KILL | `kill_switch_state`, one row, one cause | none | A13 §3, §4.1, §11: KW-S010, KW-S011, KE-05 | FACT |
| 8.3 | Entries are refused at the webhook (intraday scanners), in the processor, in the risk engine and in the order placer; exits go on, except the retry of missing targets | the same | question at each place → refusal | rejected signals with a status | none | A13 §4.2: KW-S021, KW-S023 | FACT |
| 8.4 | Under a HARD_KILL one worker flattens: it cancels resting stop and target orders, sends a limit order 1 % through the last price (or a market order), sweeps other broker positions, and retries failures for up to two hours; delivery positions are spared; working entry orders are not cancelled | the same, L1193 to L1196 | local trades, broker positions → exits | trades EXITING | broker orders | A13 §4.2, §11: KW-S040, KW-S043, KW-S046, KW-S044, KE-10; A01 §4.4 | FACT |
| 8.5 | A soft kill sends its own message; a hard kill has none of its own, and only one of its six causes sends one that names it | the same, `alerts/` | state change → message | alert file for a CRITICAL | Telegram, mail | A13 §4.3: KW-S031, KW-S034, BK-07 | FACT |
| 8.6 | The process stays up; nothing restarts a dead worker; the health page shows three of them | `main.py` L4060 to L4082 | thread states → 200 or 503 | none | loopback page | A01 §3, §4.4: C25; A15 §4.5: HP-02 | FACT |

### 11.2 From the end of a process to a new one

| Step | What happens | Component and legacy place | Input → output | State change and where it is kept | External boundary | Evidence | Label |
|---|---|---|---|---|---|---|---|
| 8.7 | An orderly stop (signal or self-exit) runs 29 steps, with exit 0; a crash or a failed start runs none of them | `main.py` L1599 to L1831 | shutdown event → closed store | SHUTDOWN event only on this route | cancels of waiting entries | A01 §4.5: C18, C20 | FACT |
| 8.8 | The service manager starts the process again 10 seconds after exit 1, 2, 6 or 9, without a limit in the file | declared unit, L33 to L35 | exit code → new process | none | service manager | A01 §3, §4.1; A13 §4.5: RR-S060; A17 §4.2: UL-S011 | FACT as declared |
| 8.9 | The token watcher leaves exit 3 or 4 of the same day alone, starts once after one of an earlier day, and starts after other codes up to three times an hour, from 08:00 to 16:00 with a token of the day | `deploy/token_watcher.sh` | exit code and date, token → start | counters under `/tmp` | service manager | A17 §4.2: UL-S014; A13 §4.5: RR-S061 | FACT as declared |
| 8.10 | The new start passes the steps of workflow 1; the class CRASH is recorded when the last session has no orderly end | `main.py` L2268 | session row, events → class | `CRASH_DETECTED` | none | A01 §4.3, §4.5 | FACT |
| 8.11 | A kill of an earlier day is cleared; a scheduled soft kill of today is cleared when no trade is open; another kill of today gives HALT, exit 4 | `main.py` L2260, L2265, L2290 | kill row, open trades → clear or HALT | `kill_switch_state`, event | none | A01 §3, §4.4; A13 §3, §4.4, §4.6: RR-S010, RR-S012, RV-01 | FACT |
| 8.12 | Capital is rebuilt from the ledger and checked; a contradiction raises a hard kill and ends the start with exit 3 | fund manager; `main.py` | `fm_ledger` → capital in memory | kill state | broker margins | A01 §4.3, §4.4; A09 §4.5; A13 §4.4: RR-S023 | FACT |
| 8.13 | Stored open orders and positions return to the watch lists; the first reconciliation follows; then the last kill question | order monitor, order placer, stop and target managers, reconciler | `orders`, `trades`, broker → watch lists | local corrections | broker reads | A04 §4.8: MO-09; A10 §4.6; A12 §4.8: EJ-11; A13 §4.5: RR-S032 | FACT |

### 11.3 A person's way back from a HALT

| Step | What happens | Component | Evidence | Label |
|---|---|---|---|---|
| 8.14 | The person learns of the HALT from the watcher (at most once a day) or from pre-flight at 09:14; the start itself sends no message | token watcher, pre-flight | A13 §4.6: RR-S096 | FACT as declared |
| 8.15 | `deploy/resume.sh` stops the service, runs `scripts/clear_kill_switch.py` (which asks for `--force` for a hard kill) and starts the service only if that script returned 0; `main.py --resume` clears either kind without a further word | scripts, `main.py` L2290 | A13 §4.4: RR-S050, RR-S052, RV-08; A01 §4.1 | FACT |
| 8.16 | No route asks whether the cause is gone, positions are open or a flatten is unfinished | the same | A13 §4.4, §11: RR-S015, RV-03 | FACT |

External boundary: Telegram (8.14) and the service manager (8.15). Input: the person's command; output: a cleared `kill_switch_state` row and a new start.

### 11.4 What survives a restart

| State | After a restart | Evidence | Label |
|---|---|---|---|
| Kill row | stays; cleared by the rules of 8.11 | A13 §4.5: RR-S030 | FACT |
| Failure counts, strategy pause, 15:15 and token marks, list of the flatten | lost | A13 §4.5: RR-S031 | FACT |
| A flatten that was cut off | not taken up again | A13 §11: RV-06 | FACT |
| Trades, orders, OCO state, trailing state, ledger, session row | stay in the database and have a reader at the start | A03 §4.4 | FACT |
| Order state machine, watch lists | rebuilt from open order rows, but only one step from PENDING: an order that the broker already shows as COMPLETE, CANCELLED or PARTIAL is refused in every cycle | A04 §4.8, §10: MO-09 | KNOWN DEFECT (provisional) |
| Entries that were in flight | resolved by no wired code | A13 §4.5: RR-S034; A12 §11: AR-23 | FACT |
| Signals waiting in the receiver's queue | lost from memory; the stored rows are not taken up (workflow 4, section 7.4) | A06 §4.4 | FACT |
| One-minute live candles | lost; a new process never reads stored rows back | A05 §4.3: CA-20 | FACT |
| MIS pass flags, force-close date, reconciler's counters | lost | A12 §4.8: SN-S115 | FACT |

### 11.5 Failure cases and their ends

| Case | What the committed code does | Evidence | Label |
|---|---|---|---|
| Broker session rejected in the day | soft kill by the token monitor at its next check; hard kill when the order monitor watches an order (three failures); soft kill by the reconciler after three cycles. A new token needs a new start | A04 §3, §4.2, §11: AU-11; A13 §4.3, §11: BK-01 | FACT |
| Order monitor ends after its breaker | no fill is recorded and protected, no entry is cancelled at its time-out, the 15:15 step does not run | A13 §4.3: TB-S025, BK-06 | INTERPRETATION |
| Database missing | any opener with write access creates an empty one: no kill, no trades | A03 §3, §4.9: D-03; A13 §4.5: RR-S073 | FACT |
| Database locked or full | the write raises after 30 seconds; nothing is tried again | A03 §3, §4.9: D-10 | FACT |
| The kill row cannot be read at a start | the start takes the state as "no kill" and goes on | A13 §4.1: KW-S014, KW-S015 | FACT; INTERPRETATION for the trading that follows |
| Failed schema change | exit 2, and every new start repeats it | A03 §4.3, §11: N-13 | FACT |
| Settings file missing or broken | exit 5 before anything is compared or stored; each new start ends the same way until the file is corrected | A02 §4.5 | FACT |
| A restart on the morning of a trading day | before 09:20 the start launches a pre-flight Phase A or B that has no finished entry of today, and never Phase C | A20 §4.1: PF-S048, PF-S050 | FACT |
| Scheduled jobs missed in an outage | nothing makes them up, except the token refresh, the instrument refresh and pre-flight Phases A and B, which another program can start | A16 §4.3: HB-S037, HB-S038 | FACT |
| HALT with open positions | nothing of the trading process runs: positions depend on orders at the broker, the broker's own square-off and the person | A13 §4.4, §11: RR-S022, RV-07 | INTERPRETATION |
| Evening violation | the system manager stores a soft kill "for tomorrow", which the next day's start clears | A13 §4.1, §4.3: TB-S063, BK-03; A15 §4.8: SM-04 | FACT |
| Restore from a backup | no program does it; four written procedures differ. The restored kill row is that of the copy | A03 §4.8, §11: J-19; A13 §11: RV-12 | FACT |
| Failed deployment, way back | a push that fails at the checkout still ends as "Deployment complete."; a revert is a new push; older code refuses a newer database | A17 §3, §4.1, §4.3, §11: DH-03, DH-09 | FACT |
| Service manager gives no `.env` | the unit fails before the program starts and is tried again every 10 seconds | A17 §4.2: UN-02 | INTERPRETATION |

### 11.6 End of day, next session and handoff

- **End of day.** On an ordinary day the 15:15 kill is active until the process ends, and the next day's start clears it (A12 §4.7: SN-S083; A13 §3, §4.4: RR-S012).
- **Handoff.** Always to workflow 1; to workflow 6 for messages; to the operator for a HALT, an unclosed position or a restore.

### 11.7 Differences from the Pre-Phase description

| No. | The Pre-Phase documents say | The approved records show |
|---|---|---|
| RN-28 | HARD_KILL "blocks all orders and attempts broker cancellation" | it blocks new entries only, as SOFT_KILL does, and starts a flatten; working entry orders are not cancelled (A13 §11: KE-01, KE-07) |
| RN-29 | the state is persisted "for restart recovery" | it is, but every kill of an earlier day ends at the next start without a person (A13 §11: RV-01) |
| RN-30 | authentication recovery and token invalidation handle a refused session | detection stops trading; no in-process recovery exists, and the token invalidation cannot be armed (A04 §4.2, §11, §12: AU-11, AU-12; A01 §10: C3) |
| RN-31 | nightly backups and the restore drill protect the data | copies stay in the project's own folder, and the drill reports SUCCESS whatever it finds (A03 §4.8, §11: J-01, J-11) |

## 12. Cross-workflow handoffs

The normal day runs 1 → 2 → 3 and 4 → 5 → 7, then to the next day's 1. Workflow 6 takes from all of them; workflow 8 can start anywhere and leads back to 1.

| No. | From → to | What passes | How it passes | Evidence | How sure |
|---|---|---|---|---|---|
| H-01 | 1 → 2 | a running process with its timers | threads of the same process | A01 §3, §4.4 | FACT |
| H-02 | 1 → 3 | the instrument cache; a connected feed without a subscription | memory | A05 §3: IN-01; A05 §4.1: LF-17 | FACT |
| H-03 | 1 → 4 | an open webhook port, a running processor, the day's capital | network port; memory; `fm_ledger` | A06 §4.9; A09 §4.5: P05-S001 | FACT |
| H-04 | 1 → 5 and 7 | open orders and positions of an earlier process | `orders`, `trades` → watch lists | A04 §4.8: MO-09; A10 §4.6: P5-S049 | FACT; not complete: see G-08 and G-09 |
| H-05 | 2 → 3, 6 and 7 | the start of the scheduled jobs | the clock only; no job waits for another | A16 §3, §4.2: DG-S051 | FACT as declared |
| H-06 | 2 → 4 | the entry window, and capital read again at 09:15 | clock; memory | A02 §4.4; A09 §4.5: P05-S020 | FACT |
| H-07 | 2 → 7 | the four closing times | clock in the process | A12 §3: EM-S014, EM-S038 | FACT |
| H-08 | 3 → 4 and 5 | instrument data and quotes | memory; a broker request at each need | A07 §4.2; A09 §4.1; A10 §4.1: P1-S067 | FACT |
| H-09 | 3 → 5 | ticks for the exit retry | only after that retry asks for them | A05 §4.1: LF-17; A11 §3, §4.2: P2-S099 | FACT for the code; whether it ever ran: G-06 |
| H-10 | 3 → 6 | candles and metrics for the reports | `analytics.db` | A15 §4.6: MD-30; A15 §4.7: XR-30 | FACT as declared |
| H-11 | 4 → 5 | symbol, side, quantity, three prices, intent and one reservation | a call in the same thread; `fm_ledger` | A06 §4.7: ET-12; A10 §4.1: P1-S005 | FACT |
| H-12 | 4 → end | a rejected signal | end status in `signals`; at the door only an answer and an audit row | A06 §4.6: EV-17, EV-20; A07 §4.2: P03-S038 | FACT |
| H-13 | 4 and 5 → 6 | messages, rows, evidence lines | Telegram; tables; files | A06 §4.7: ET-03; A10 §4.2: AS-11; A15 §4.2: EV-30 | FACT |
| H-14 | 5 → 7 | open trades, orders and delivery OCO state | `trades`, `orders`, `gtt_state` | A12 §4.5: RC-S011; A11 §4.5: P5-S062 | FACT; timed-out entries do not pass: G-08 |
| H-15 | 5 → 7 | a daily loss limit reached by a close | a callback that starts the end-of-day run | A09 §3, §4.4: P04-S096; A13 §4.3: TB-S033 | FACT |
| H-16 | 5 → 8 | a failed protection or order row | hard kill | A11 §4.2: P2-S119; A10 §4.2: P2-S066 | FACT |
| H-17 | 7 → 6 | end-of-day summary, rows and messages of the four checks | Telegram; tables | A12 §4.3: EM-S047; A12 §4.6: SN-S030, SN-S050 | FACT; the checks as declared |
| H-18 | 7 → 8 | the 15:15 kill, a missing stop, an unfinished end-of-day row | `kill_switch_state`, `eod_squareoff_log` | A12 §4.1: EM-S064; A12 §4.5: RC-S047; A12 §4.7: SN-S083 | FACT |
| H-19 | 7 → next day's 1 | delivery positions, kill row, ledger, end-of-day row | database; OCO orders at the broker | A12 §4.8: SN-S110, SN-S113 | FACT; no text states what must be ready (A12 §4.8) |
| H-20 | 6 → operator | alerts, e-mails, reports | Telegram, mail, files | A14 §3: NS-S019; A14 §4.1: NS-S010 | FACT for the sending code; arrival: G-14 |
| H-21 | 6 → 1 | repairs by the pre-flight run | started commands | A20 §4.4: PF-S016 | FACT as declared |
| H-22 | 6 → 8 | a soft kill "for tomorrow" from the evening check | `kill_switch_state`; the next start clears it | A15 §4.8: SM-04 | FACT as declared |
| H-23 | 8 → 6 | messages about kills and halts | Telegram, alert file | A13 §4.3: KW-S031, BK-07 | FACT; most hard kills send none that names them |
| H-24 | 8 → 1 | a new process | service manager, token watcher or a person | A13 §4.5: RR-S060; A17 §4.2: UL-S014 | FACT as declared |

## 13. Gaps, conflicts and unestablished steps

These are the places where the chain cannot be closed from the approved records. The numbers G-01 to G-20 are local to S2; they are no findings and enter no register. No additional Rama decision is required to complete S2. Existing OPEN / OPEN FOR RAMA questions and their recorded statuses remain unchanged; S2 does not close or decide them. Where a question is already open, its register ID is given.

| Gap | Where | What is missing or in conflict | Records | Why it cannot be settled here | Label | Already tracked as |
|---|---|---|---|---|---|---|
| G-01 | WF1 1.1, 1.2, 1.18 to 1.20; WF2, all cron steps; WF6; WF8 8.8, 8.9 | what was installed on the machine, which jobs, units and phases ran, and which route started the process | A16 §12: SD-15, JR-17; A17 §12: UN-10; A20 §12: NT-03 | no crontab, unit state or log of the machine survives | UNKNOWN / NOT ESTABLISHED | A16-05 (JR-17); the others in the Audit Findings Register |
| G-02 | all workflows | which commit and which settings were in force on a given day | A06 §12: WI-22, WI-24 | only the repository's values are known | UNKNOWN / NOT ESTABLISHED | Audit Findings Register |
| G-03 | WF1 1.3; WF2, all times | whether the machine's clock was set to India time; the calendar guard, the holiday year and cron use the local time | A01 §4.6, §11: C10a; A02 §3: L-01; A16 §4.3: HB-S039 | the setting is not in the repository | UNKNOWN / NOT ESTABLISHED | A01-20 |
| G-04 | WF1 1.18 against 1.2 | Phase A as the look before the program starts (texts of June 2026), or beside a running program (declared times; later texts) | A20 §13: IC-07; A20 §11: LG-02 | both sides are in the sources; neither is chosen | conflict between sources; OPEN QUESTION | A20-01 |
| G-05 | WF2 2.9 and 2.10 | which of the two 09:15 actions comes first: Phase C or the capital re-read | A20 §4.1: PF-S009; A01 §4.4 | two programs, one clock time, no link in the code | UNKNOWN / NOT ESTABLISHED | not tracked; no effect on another step is recorded |
| G-06 | WF3 3.5 to 3.7 | whether any instrument was ever subscribed, so whether ticks and live candles ever flowed | A05 §4.1: LF-17; A05 §12: LF-20 | it depends on a failed exit placement; no log survives | UNKNOWN / NOT ESTABLISHED | A05-11 |
| G-07 | WF4 4.1 to 4.4 | which scanner alerts arrived, and whether the sender tries again after a 503 | A06 §12: WA-09, WD-16 | the sender's side is outside the repository | UNKNOWN / NOT ESTABLISHED | Audit Findings Register; near it A06-25, A06-35 |
| G-08 | WF5 8.3; WF8 11.4 | how an entry that timed out at the broker ends: the design texts give the reconciler this task, the committed wiring does not | A10 §11: AX-01; A12 §11: AR-23 | the texts and the wiring differ; occurrence is not known | conflict between text and code; OPEN QUESTION | A10-27 |
| G-09 | WF5 8.5; WF8 8.13 | what protects a position when an entry order fills after a restart | A10 §4.6: AL-01; A11 §11: LC-05; A11 §12: FP-16 | no wired part is shown to do it; no case is known | UNKNOWN / NOT ESTABLISHED | A10-32, A11-56, A11-57, A11-74 |
| G-10 | WF5 5.3 | which entry protocol production used: the strategy files name another than the code takes | A10 §3, §4.2: P2-S116; A10 §11: AS-01 | no order record survives | UNKNOWN / NOT ESTABLISHED | A10-17 |
| G-11 | WF7 7.13 | which topic follows trades closed by an exit that another part placed (closure name, costs, release) | A11 §11: LC-11; A11 §9.3: XF-48 | a question of routing; the steps themselves are described | OPEN QUESTION | A11-03, A11-64 |
| G-12 | WF7 10.4 | the broker's own MIS square-off time: 15:10, 15:12 or 15:20 in the legacy texts, 3:25 PM on the broker's present pages | A12 §12: AM-10 | the rule in force in 2026 is not established | UNKNOWN / NOT ESTABLISHED; conflict between sources | A12-02 |
| G-13 | WF7 7.7, 7.10, 7.11 | whether the passes were meant to close a person's own position, and whether the broker refused the market orders without a band; how often any closing case occurred | A12 §11: AM-03, EQ-08; A12 §12: AM-12, EQ-22, AR-24, EJ-13 | intent is open; no broker or log evidence survives | OPEN QUESTION; UNKNOWN / NOT ESTABLISHED | A12-01, A12-03; the rest in the Audit Findings Register |
| G-14 | WF6 6.1 to 6.5 | whether any alert reached a person; the legacy texts contradict each other | A14 §12: DV-10, WT-14; A14 §4.2: SR-S060, SR-S061 | nothing in the repository decides it | UNKNOWN / NOT ESTABLISHED; HISTORICAL conflict | Audit Findings Register; on the switch A14-01 |
| G-15 | WF4 7.3; WF6 9.4 | the warning for a signal that was too old: A06's text says that it is sent, A14 shows that it cannot be | A06 §4.4: PQ-03; A14 §4.5: NC-01 | already settled: A06's record carries a clarification (D-75); S2 follows A14 | conflict between records, clarified | D-75; Audit Findings Register |
| G-16 | WF6 6.8; WF8 8.6 | who could see the health page from outside: A01 speaks of "an external monitor", A15 and A17 show a page on the machine itself only | A01 §4.4: C25; A15 §4.5: HP-30; A17 §11: UN-07 | INTERPRETATION: the two would fit if "external" meant another program on the same machine; A01 does not say so, and S2 does not decide it. Whether an outside monitor ever asked is not known (A15 §12: HP-10) | conflict in wording between records; UNKNOWN / NOT ESTABLISHED | A17-01 |
| G-17 | WF8 11.5 | whether the system was meant to stay stopped with open positions after a kill, and whether a new day was meant to clear every kill | A13 §11: RV-07, RV-01 | intent is open | OPEN QUESTION | A13-01, A13-02 |
| G-18 | WF1 4.2; WF2 5.2 | what was meant to happen without a calendar file: the guard goes on, the configuration load stops the start | A01 §4.6: C10c; A02 §3, §11: L-01 | the records give the behaviour; the intent is open | OPEN QUESTION | A01-09, A02-16 |
| G-19 | WF2 2.1; WF8 11.5 | whether a copy of the databases outside the machine existed; old texts say both | A03 §11: J-01 | no program makes one; the texts contradict each other | conflict between sources; OPEN QUESTION | A03-51 |
| G-20 | WF2 2.21; WF3 3.10; WF4 7.2, 7.3; WF2 2.6, 2.17, 2.18; WF6 6.15 | what the parts of A18 do, and what the set-aside programs do inside | A06 §4.11: EV-14; A15 §4.10 | not examined, by Rama's decisions | SKIPPED / NOT EXAMINED (A18); set aside | D-79; D-77 |

## 14. Coverage and source crosswalk

The number of citations of each record in each workflow, counted by the check program. **Bold** = a main record of that workflow in ChatGPT's direction. The table shows use, not ownership; A19 (testing) carries no step of a trading day, and A18 has no record.

| Record | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A01 | **27** | **9** | – | – | – | 1 | 2 | **9** |
| A02 | **5** | **2** | **1** | **1** | – | – | – | **1** |
| A03 | **4** | **3** | **7** | – | **1** | **1** | **1** | **6** |
| A04 | **5** | **2** | **1** | **1** | **2** | **1** | **1** | **4** |
| A05 | 3 | **4** | **23** | – | – | – | – | 1 |
| A06 | 1 | – | – | **26** | – | – | – | 1 |
| A07 | – | 1 | 3 | **9** | – | – | – | – |
| A08 | – | – | **3** | **1** | – | – | – | – |
| A09 | 1 | 2 | 2 | **9** | **3** | – | – | 1 |
| A10 | – | – | 1 | **4** | **22** | 2 | **1** | 1 |
| A11 | – | – | 2 | – | **20** | – | **1** | – |
| A12 | 2 | **7** | 1 | – | **1** | 1 | **39** | **4** |
| A13 | **5** | **1** | – | **1** | – | **3** | **3** | **27** |
| A14 | – | **1** | – | 1 | **1** | **16** | **1** | – |
| A15 | – | **9** | **3** | – | – | **17** | **1** | 2 |
| A16 | **1** | **21** | **1** | – | – | **9** | **1** | **1** |
| A17 | **3** | **2** | – | – | – | **2** | – | **5** |
| A20 | **7** | **4** | 1 | – | – | 1 | – | **1** |

- `evidence/S2_SOURCE_CROSSWALK_2026-12-29.csv` has one row for each citation: workflow, place, shortened claim, record, sections, IDs and label. A citation in running text, which has no label of its own, says so in the label column.
- `evidence/S2_COVERAGE_MATRIX_2026-12-29.md` shows where each workflow answers each point that the direction asks for.
- `evidence/S2_CHECK_RESULTS_2026-12-29.txt` gives the checks and what each of them tests: among others that every cited section exists in the record, that every cited ID stands in a cited section, and that every register ID exists. They do not prove that a sentence says what the record says; that was compared by reading.

## 15. Related documents

- **Governing:** Documents 04 (section 14), 05, 06 (section 4.2), 07 (section 5), 08 and 10 (section 12); the Master System Investigation Index, section 4; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-77, D-79, D-82 and D-84 (the approval of S2).
- **Topic records** (`A01_RECONCILED_TOPIC_RECORD_<date>.md` and so on, in `TOPIC_WISE_DOCUMENTATION/`): A01 2026-11-06, A02 2026-11-09, A03 2026-11-11, A04 2026-11-14, A05 2026-11-17, A06 2026-11-20, A07 2026-11-25, A08 2026-11-30, A09 2026-12-08, A10 2026-12-10, A11 2026-12-21, A12 2026-12-22, A13 2026-12-23, A14 2026-12-26, A15 2026-12-27, A16 2026-12-23, A17 2026-12-24, A19 2026-12-28, A20 2026-12-24.
- **Registers:** `OPEN_ISSUES_REGISTER_2026-11-05.md`, `AUDIT_FINDINGS_REGISTER_2026-11-06.md`, `SYNTHESIS_COMPLETION_REGISTER_2026-12-28.md`.
- **Compared with:** `OPERATIONAL_WORKFLOWS_2026-11-04.md` and `WHOLE_SYSTEM_OVERVIEW_2026-11-04.md`.
- **Synthesis:** S1, `S1_REPOSITORY_AND_COMPLETE_FILE_MAP_2026-12-29.md`, the map of all files. S3 will hold the findings.
