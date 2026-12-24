# A20 evidence: intended-behaviour sources for the A20 AUDIT

**Status:** APPROVED — the intent-sources evidence file of the A20 AUDIT (Document 04, section 4, step 6; D-72, M3), Revision 1, approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73). Checked by Claude against the sources, with the AUDIT, in three separate passes; no independent helper checked it (D-72, D3; AUDIT, section 15.1); passed, with the AUDIT's Revision 1, by ChatGPT's step-7 review (24-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 24-Dec-2026: written by Claude with the AUDIT. Revision 1, 24-Dec-2026, with Revision 1 of the AUDIT: the rows IS-041, IS-239, IS-290 and IS-291 are new; the column "Cited by" and section 5 follow the AUDIT. No other row and no conflict changed. Approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73): status marked APPROVED; content unchanged.
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of the legacy pre-flight: its three phases, its 64 checks, its repairs, its result file, its reports and their delivery, the hook that starts a missed phase, its declared times and the script that it replaced, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A20 subjects.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone and from a plain copy of it without the excluded files, with text searches, scripts that read the files as text, and read-only `git` commands; `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no machine, broker, scanner, webhook, mail or messaging service was contacted and no web page was read for this file. Project records: algocore_system `main` at `10ee3054d00cd3d2ab1895ae59ee04c49599a4d8` (written `10ee3054`), read only.
**Related documents:** the A20 STUDY (`A20_STUDY_2026-12-24.md`) and its five evidence files, cited for what they record, never as intent; `A20_AUDIT_2026-12-24.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the groups. Line numbers are at `970aabf3`. A path that begins with `CM:` is the message of the commit with that short hash, its lines counted from the title; a path that begins with `NEW:` is a file of algocore_system at `10ee3054`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines (200 rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out.
- The word "pre-flight" also names other things in the legacy texts: A06's scanner script (`scripts/preflight_scanner_check.py`), the first steps that the trading program takes for each signal, its checks at the start, A17's `scripts/deploy_preflight.py`, and the steps before a stop or a deployment. Passages about those were not taken. Texts on A20's subject that do not use the word were looked for by the hours (08:30, 09:14, 09:15, 09:20), by "readiness", "healthcheck", "sentinel" and the name of the result file.
- "Cited by" lists the AUDIT records that name the row, the conflicts (IC), "AUDIT 4.3" where the AUDIT's table of register entries names it, "AUDIT 7.6" where its observations do, and "section 4" where the table of section 4 of this file does; a script filled it. A row without a record says so.
- Short names are those of the AUDIT, section 1.7; those that only this file uses: SMAP `docs/SYSTEM_MAP.md`, PTH `PATHS.md`, CGU `docs/CONFIG_GUIDE.md`. No account label, address or machine path is reproduced: where a cited text contains one, the row leaves it out or says only what the passage is about.

## 2. Sources by group

### 2.1 The package, the check contract and the phase lists

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-001 | PKG L4 | "A daily, multi-phase readiness check that runs BEFORE the market opens" | NT-03, LG-30 |
| IS-002 | PKG L6-8 | the three phases: "Phase A (08:30 IST) -- deep infra checks (VM, DB, broker token, config, security)"; "Phase B (09:14 IST) -- fast final gate + engine readiness (app is up by now)"; "Phase C (09:15-09:20) -- passive signal-warmup watch" | NT-03, LG-30 |
| IS-003 | PKG L10-12 | "Design (locked with Rama, 21-Jun-2026)"; "ALERT-ONLY on CRITICAL -- pre-flight is the eyes, Rama is the gate; trading is NEVER auto-blocked by a failed check" | TR-30, section 4 |
| IS-004 | PKG L13-16 | "AUTO-FIX only on a DB/OS-level safe whitelist"; "in-memory app state (entry throttle / reservations / stuck-signal nudge) is ALERT-ONLY because a separate process cannot mutate the running app's memory"; "the app self-heals those at startup / intraday" | CH-07, IC-06, section 4 |
| IS-005 | PKG L17-18 | "Phase A runs what is testable while the app is DOWN"; "engine-readiness + signal checks live in Phase B/C (the app auto-starts on token ~08:15-09:00)" | LG-02, IC-07 |
| IS-006 | PKG L19-20 | "Broker calls go through broker/zerodha_adapter only"; "in paper mode the broker-reality checks return SKIPPED (no real kite), the check SET is identical" | LG-03, IC-09 |
| IS-007 | PKG L22-23 | "The 5 checks of the legacy scripts/premarket_healthcheck.py are subsumed here (parity-tested) and that script is retired after a 2-day live-proof safety net" | LG-04 |
| IS-008 | BAS L6-8 | "so a buggy check can NEVER crash the whole pre-flight -- a raised exception is converted to a FAIL CheckResult"; "The orchestrator wraps run()/fix() in try/except" | NT-02 |
| IS-009 | BAS L21 | the weight of a check: "How loud a failing check is. ALERT-ONLY -- never blocks trading" | TR-30 |
| IS-010 | BAS L34-35 | the outcomes: "failed, then a safe auto-fix made it pass"; "not applicable (e.g. broker check in paper mode)" | TR-02, FX-31, IC-02 |
| IS-011 | BAS L78-79, L92-93 | "Keep run() side-effect-free unless it is explicitly a fix; the orchestrator decides when (and whether) to call fix()"; "True -> never send alerts / never mutate"; "True -> trading-system.service is running (Phase B/C)" | TR-35, CH-45 |
| IS-012 | CKI L29 | "Phase A (08:30) -- everything testable while the trading app is DOWN" | LG-02, IC-07 |
| IS-013 | CKI L44-45, L51 | "the app is UP (token-watcher started it). Engine readiness via the app's HTTP surface + a fast re-gate of the time-sensitive Phase-A checks"; "fast re-gate: token still fresh, public IP unchanged, no new resting orders" | CH-08 |
| IS-014 | CKI L47 | "app process up -- ALERT-ONLY (token-watcher owns lifecycle; never auto-start)" | FX-33 |
| IS-015 | CKI L59-60 | "passive signal-warmup watch (the orchestrator re-samples these until ~09:20). Read-only; no synthetic signal injected" | CH-43 |

### 2.2 The entry point, the repair engine, the result file and the report

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-020 | ORC L8-11 | "ALERT-ONLY: a CRITICAL finding never changes the process exit code -- exit is non-zero only if the orchestrator itself crashed, so the Cron Officer's exit-code marker reflects"; it says that the pre-flight ran, "not" that the system passed | TR-31 |
| IS-021 | ORC L13-14 | "Phase B (engine readiness) + Phase C (signal warmup) check-sets are populated in the next build step (they need the app running)" | LG-03 |
| IS-022 | ORC L68-69 | "the verdict is the FINAL sample (signals_received is cumulative, so the last read has the most). A transient blip mid-window doesn't decide the verdict" | TR-33 |
| IS-023 | ORC L83, L183 | the calendar: "Fail-open: if the calendar can't be read, run rather than silently skip"; "Holiday guard: no deep checks on a non-trading day" | CH-09, TR-34, CH-47 |
| IS-024 | ORC L96-97 | "A check that raises is converted to a FAIL (run() must never crash the whole pre-flight)" | NT-02 |
| IS-025 | ORC L159, L211-212 | "skipped in dry-run so a rehearsal can't overwrite the real day's state"; "never mutate (no auto-fix) and never send alerts" | TR-35 |
| IS-026 | ORC L226-227, L235-236 | "email on CRITICAL or the 09:20 final phase; Telegram outside the ban. Best-effort -- a delivery failure must never crash the run (alert-only)"; "success exit even with CRITICAL findings (they go to the report/sentinel/alert, not the exit code)" | LG-01, TR-31, NT-32 |
| IS-027 | ORC L189-190 | "One standalone broker probe (on-disk token session) injected for the live broker checks; None in paper / when no valid token" | CH-01, IC-09 |
| IS-028 | AFX L4-7 | "Contract (locked with Rama)"; "ONLY a fixed whitelist of DB/OS-level fix actions may run"; "is ALERT-ONLY -- its fix() is never called" | FX-01, FX-30, IC-08, section 4 |
| IS-029 | AFX L8-9 | "Never mutate in --dry-run"; "Every fix is idempotent + has a timeout (default 30s)" | TR-35, FX-30 |
| IS-030 | AFX L10-11, L132 | "After a fix, the SAME check is re-run; the CRITICAL only clears if the re-check returns PASS or WARN"; "AUTOFIXED -- fix ran AND the re-check passed/warned" | FX-02, FX-31 |
| IS-031 | AFX L12-13 | "Every attempt is audited (JSON-lines file now; the v33 preflight_autofix_log DB table is written by the orchestrator once schema v33 lands)" | FX-34 |
| IS-032 | AFX L92-94 | "We do NOT kill the worker (you can't safely kill a Python thread)"; "a stray slow fix finishing late is harmless -- we just stop waiting and report FAILED(timeout) so the CRITICAL is not falsely cleared" | FX-32, FX-35 |
| IS-033 | AFX L37, L40-42 | the list of permitted actions: "cancel_stale_orphan_order"; "kill_switch_prior_day_clear"; "wal_checkpoint_passive" | FX-01, IC-08 |
| IS-034 | SNT L4-6 | "Single small JSON file the orchestrator rewrites after EACH phase + after each auto-fix, so anything can read"; the question is whether the system is "ready today"; "without re-running the checks" | TR-01, LG-03, IC-01 |
| IS-035 | SNT L6-7 | "Read by the Cron Officer morning briefing (embeds a banner) and any future dashboard" | LG-31 |
| IS-036 | SNT L10-11, L62 | "Written atomically (temp file + os.replace) so a reader never sees a half-written file"; "Load the sentinel, or a fresh default if missing/corrupt" | TR-32 |
| IS-037 | RPT L398, L414 | "Update the cross-phase sentinel from THIS phase's report"; "overall = worst across the phases run so far (this phase's view)" | TR-01, IC-01 |
| IS-038 | RPT L126 | "Grouped, human-readable terminal output (also the per-day .log content)" | LG-03, LG-33 |
| IS-039 | RPT L4, L10-11 | "This first cut provides"; "The HTML email + Telegram MarkdownV2 renderers reuse the Cron Officer cosmetic language and land with the dry-run step (they are snapshot-tested there)" | LG-03, LG-33 |
| IS-040 | RPT L194-195 | "The ban-window tag is applied to EVERY pre-flight subject INCLUDING CRITICAL" | NT-31 |
| IS-041 | RPT L42 | the mark of a repair in a row of the report: SUCCESS, FAILED or empty, "(not attempted)" | FX-35 |

### 2.3 The delivery, the start hook and the trading program's own words

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-050 | DLV L10-11 | "send when severity==CRITICAL (loud, immediate, any phase)", or for phase C: "the 09:20 final consolidated report" | NT-01, NT-30, IC-04 |
| IS-051 | DLV L11-12 | "Phase A/B clean runs are sentinel-only (their status surfaces in the Cron Officer briefing banner) -> no inbox spam" | TR-01, NT-01, IC-01, IC-04 |
| IS-052 | DLV L13-14 | "Telegram only OUTSIDE the ban window (telegram_ban_until in cron_registry's officer block, the single source of truth); during the ban it is email-only" | NT-31 |
| IS-053 | DLV L57 | "Render + route"; "Never raises" | NT-32 |
| IS-054 | HOOK L5-8 | "If trading-system restarts in the morning window [06:00, 09:20) IST AFTER a phase's scheduled time but that phase's sentinel shows it did not run (the cron missed it because the box / service was down), launch the phase on-demand as a best-effort detached subprocess" | NT-03, NT-33 |
| IS-055 | HOOK L8-9 | "No-op on a normal morning (cron runs the phase regardless of the app). Never raises; never blocks startup" | NT-33 |
| IS-056 | HOOK L31, L53-55 | "Only the gated phases are force-run on a missed restart (C is a passive watch)"; "RUNNING = crashed mid-run"; "stale / absent sentinel -> today's run did not happen" | NT-34 |
| IS-057 | MAIN L4084-4086, L4090 | "if this restart landed after the 08:30/09:14 cron slot but that phase's sentinel shows it didn't run, launch it best-effort (detached; never blocks startup). No-op on a normal morning (cron already ran the phase)"; "never let the hook break startup" | NT-33 |
| IS-058 | MAIN L4077-4079 | "surface the TGT-retry safety daemon's liveness on /health (→ pre-flight Phase B) so a dead/crash-looping worker can't sit unnoticed for days again" | CH-38 |

### 2.4 The checks of Phase A

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-070 | VMH L121-123 | the clock: "FAIL > 30s (premarket parity -- the only case it blocked); WARN > 0.5s; SKIPPED when ntplib/network is unavailable (premarket treated that as non-fatal)" | TR-02, CH-10, CH-30, IC-02 |
| IS-071 | VMH L8, L19-22 | "vm_disk_data + vm_ntp_sync are ported from scripts/premarket_healthcheck.py"; "2 GB free on the data partition (premarket parity)"; the other limits: "1 GB free RAM"; "5 GB free on /"; "/ usage must stay < 90%" | CH-30 |
| IS-072 | SVC L4-7 | "ONLY the always-on support + OS daemons are checked in Phase A"; "per Fork 1 the app auto-starts on token arrival (~08:15-09:00), so being down at 08:30 is EXPECTED" | LG-02, IC-07 |
| IS-073 | SVC L4-8, L61-62 | "The app-lifecycle services (trading-system, trading-watchman) are intentionally NOT here"; "those are checked in Phase B and are never auto-started by pre-flight (token-watcher owns that)"; "a down app is alert-only (token-watcher owns the lifecycle; pre-flight must not start trading)" | CH-07, FX-33 |
| IS-074 | SVC L13-14 | "Auto-fix = `sudo -n systemctl start <svc>` (idempotent; ubuntu has NOPASSWD sudo on the VM)" | CH-10, FX-04 |
| IS-075 | SVC L23-27 | the security watcher: "spends most of its time in "; "between cycles -- treat that as healthy, else it false-FAILs every few seconds"; the alert watcher: "the monitoring canary's respawn probe, not this pre-market gate, is what now catches an alert-watcher respawn regression" | CH-08 |
| IS-076 | DBC L5-7, L141-142 | "it reads the schema_meta row with a raw connection and does NOT construct a StateStore -- so it can never trigger a migration as a side-effect"; "pre-flight must NOT auto-migrate"; row 14: "acquiring the reserved write-lock and rolling back proves the DB is writable WITHOUT touching any row" | CH-31 |
| IS-077 | DBC L60-64, L69 | the direction: "(NORMAL pre-migration state at Phase A; app migrates at startup -- NOT a CRITICAL, else every migration Monday false-alarms)"; "code older than DB -> likely a code rollback without a DB rollback; dangerous"; "only the DB>code branch is a blocking FAIL" | CH-31 |
| IS-078 | BRK L10-11 | the broker rows: "PAPER mode or a missing/invalid token => probe is None => those checks SKIP (never crash; the token checks already flag a missing/stale token)" | TR-02, CH-01, CH-10, IC-02, IC-09 |
| IS-079 | BRK L5-6, L13 | "token file exists/fresh (+auto-refresh fix), instruments fresh (+refresh fix), public-IP unchanged, holiday"; "All alert-only. Live calls are reads (safe even in --dry-run)" | CH-01, FX-02, CH-45, CH-47 |
| IS-080 | BRK L251-253 | the public address: "Public IP vs the last value pre-flight recorded. A change => Kite's order IP-allowlist will 403 until Rama updates the dev console"; "pre-flight just records the baseline + alerts on change" | CH-02, CH-03 |
| IS-081 | BRK L276 | "no baseline yet -> record it (unless dry-run) and pass" | CH-03, CH-10 |
| IS-082 | BRK L220-223 | the instrument file: "td 0 = refreshed today PASS; td 1 = last trading day, today's 09:00 refresh pending -> WARN (no false-CRITICAL at Phase A 08:30 / on Mondays); td >= 2 = a refresh was actually missed -> CRITICAL" | TR-03, CH-32, IC-03 |
| IS-083 | BRK L36-37, L344 | the cash floor: "Broker cash: is the field alive, AND is there enough to begin a day"; "this is a startup-safety floor, NOT a sizing limit, NOT an allocation, and NOT a replacement for the capital invariant" | CH-33 |
| IS-084 | BRK L47-50 | "DEGRADE, NEVER BLOCK"; "fall back to the default rather than failing the funds check for a reason that has nothing to do with the funds" | CH-33 |
| IS-085 | BRK L356-358 | "nothing in the boot chain reads the pre-flight sentinel (main.py's only touchpoint launches a missed phase detached and never reads a result). So a ₹209.80 morning is reported loudly and still starts" | CH-33 |
| IS-086 | CIN L4-6 | "ported VERBATIM (same file list, same secret list) from scripts/premarket_healthcheck.py so the retirement of that script loses no coverage" | CH-30 |
| IS-087 | CIN L66-67, L113-114 | "Rama's hard risk caps. Drift here is a CRITICAL alert — changing them needs Rama, so this is alert-only (no auto-fix)"; "guard the BASE caps (now the sole authority) for accidental drift from Rama's intended values" | CH-34, section 4 |
| IS-088 | CIN L162-163 | the LONG row: "LONG underperforms (memory: restrict pending review) -> WARN while any LONG strategy config is present. Visibility-only" | TR-03, IC-03 |
| IS-089 | CIN L186-187 | "Registry integrity (parses + has jobs). The full registry<->crontab drift diff is the Cron Officer's job (check_cron_drift, 18:00) -- not duplicated here" | CH-36 |
| IS-090 | CIN L128 | "Full Pydantic validation of the app config (reuses config_loader.load_all)" | CH-36 |
| IS-091 | CSN L4-5 | "Surfaces the Config Sanity Auditor (core/config_auditor) into the 08:30 Phase-A check-set -> the consolidated 09:20 email + Telegram" | NT-01, IC-04 |
| IS-092 | CSN L5-7 | "ONE auditor run (memoised on the shared CheckContext) feeds 7 per-group rows (A-G), each PASS / WARN / FAIL with a clear message" | CH-35 |
| IS-093 | CSN L10-11, L86 | "The BLOCK-level contradiction gate already fails the app at STARTUP"; "Here group A is the belt-and-suspenders CRITICAL row"; "the only group that can BLOCK" | CH-35 |
| IS-094 | STA L5-6 | the kill switch: "INACTIVE? prior-day (app auto-clears at startup) vs same-day (halted = CRITICAL)" | CH-37 |
| IS-095 | STA L7-10 | the positions and orders: "MIS should be flat overnight"; "resting/orphan broker orders pre-market"; "trades wedged in EXITING"; "TGT placements still owed" | CH-04, CH-37, IC-05 |
| IS-096 | STA L12-15 | "The IN-MEMORY state checks (entry throttle / reservation counter / stuck-signal nudge) live in Phase B and are alert-only"; "The orphan-order CANCEL fix belongs with the broker group (Group 4, needs the adapter)" | CH-07, FX-01, IC-06, IC-08 |
| IS-097 | SEC L7, L17 | "watcher runs every ~60s; 10 min => clearly down"; "All alert-only (security != trading-safety; never blocks trading)" | CH-08, CH-44 |
| IS-098 | SEC L105-106 | "pre-flight at 08:30 should be OUTSIDE the 18:00-08:00 copy time-lock. WARN (informational) if inside -- VM->PC copies would be hard-blocked then" | CH-48 |
| IS-099 | REC L92-93 | the alert files: "A pile of undelivered critical_alert_*.flag sentinels => alert-watcher is likely not consuming. WARN (visibility) -- never blocks" | CH-44 |
| IS-100 | REC L112-113 | the log of the day before: "Visibility-only: did yesterday's system log get written? SKIP (not WARN) when absent, since a non-trading day legitimately has no prior log" | CH-46 |
| IS-101 | BRK L85-86 | the age of the instrument file: "Falls back to calendar days if"; "the holiday calendar is unavailable" | CH-09 |

### 2.5 The checks of Phase B and Phase C

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-110 | ENG L4-6 | "Phase B runs at 09:14, by which time token-watcher has started the app"; "it attests readiness via the app's own surfaces" | CH-08 |
| IS-111 | ENG L8-9 | the surfaces: "200/healthy (db + token + kill_switch, FIX-188)"; "200 (signal pipeline queryable; surfaces signals/positions)" | CH-06, CH-38 |
| IS-112 | ENG L14-16 | what is not covered: "Per-engine introspection (signal_processor / risk_engine / live_feed / shadow_tracker threads individually) would need an app-side /readyz; not built -- /health + /metrics are the externally-observable proxy" | CH-07, IC-06 |
| IS-113 | ENG L16-17 | "App DOWN at Phase B is CRITICAL (token-watcher's job, not pre-flight's -- alert-only, never auto-started here)" | FX-33 |
| IS-114 | ENG L129-130, L142 | the cash of the program: "NaN / None / <= 0 => CRITICAL"; "Only the absence of the row is a WARN" | CH-04, CH-39, IC-05 |
| IS-115 | ENG L170-172 | "preflight B runs at 09:14 and the INIT row is written ~08:15, so this means the app has not seeded today at all" | CH-08, IC-07 |
| IS-116 | ENG L114-115 | "preflight must degrade to a WARN and never let an exception escape (a crash here costs a trading day)" | CH-39 |
| IS-117 | ENG L202-203, L234 | the deployed share: "Hence ALERT-ONLY: criticality WARN, so an unusual deployment level is reported and can never escalate the run to CRITICAL"; "the bound is 100%, and 100% is the sum of the split" | TR-36, CH-40 |
| IS-118 | ENG L222-223, L232-233 | a carried delivery position: "is money the broker has ALREADY converted into a holding and removed from that cash"; "a position whose money is not in" | CH-04, CH-40, IC-05 |
| IS-119 | ENG L216-217 | a principle: "A missing check leaves you uncertain; a tautological one leaves you WRONGLY certain" | CH-06 |
| IS-120 | ENG L310-311 | the strict clock: "by 09:14 the app is placing broker calls, so drift is no longer cosmetic. Escalates the Phase-A WARN band to CRITICAL" | CH-41 |
| IS-121 | SIG L4-5 | "Phase C is a PASSIVE watch 09:15-09:20 (the orchestrator re-samples these checks until ~09:20). No synthetic signal is injected" | CH-43 |
| IS-122 | SIG L7, L30-31 | "Chartink signals can physically arrive"; "So a 401 is the endpoint ANSWERING and proves the one thing this check exists to prove" | CH-42 |
| IS-123 | SIG L9, L46 | "a genuinely quiet open OR a broken webhook -> verify externally, never CRITICAL"; "Zero signals = WARN, never CRITICAL: a quiet open is legitimate" | TR-36, CH-43 |
| IS-124 | SIG L10 | "no 503 backpressure building" | CH-06 |

### 2.6 The predecessor, the schedule and the pre-flight settings file

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-130 | PMH L5-9 | the predecessor's header: "DEPRECATED: subsumed by scripts/preflight (Phase A). Its 5 checks were ported"; "Kept (NOT cron'd) as a 2-day rollback safety net; delete after the Monday 22-Jun + Tuesday 23-Jun live proof" | LG-04 |
| IS-131 | PMH L11-12, L21 | its purpose: "runs at 08:30 IST (45 min before market open). Catches problems early — before token arrives and main system starts"; "Sends Telegram alert on any failure. Exit 0 = all OK, exit 1 = problems found" | LG-02, LG-04, IC-07 |
| IS-132 | REG L12, L232, L238, L244, L248, L264 | the three registry entries: "schedule: 08:30 Mon-Fri"; "schedule: 09:14 Mon-Fri"; "schedule: 09:15 Mon-Fri"; "critical: false"; "detection_method: exit_code_file"; "log_target: '>> logs/preflight.log 2>&1'" | NT-03, LG-30 |
| IS-133 | PFY L36-37 | "It is ALERT-ONLY, like every pre-flight check: nothing in the boot chain reads the pre-flight sentinel, so this cannot refuse to start the system" | TR-30 |
| IS-134 | PFY L31-34 | a refuted predicate: "a carried delivery position makes broker cash legitimately LOWER than"; "(the money is in stock), so it would false-alarm every morning a position is held" | CH-04, IC-05 |
| IS-135 | PFY L10-12 | "A missing or unreadable file DEGRADES to the in-code default rather than failing a check, because its absence is an environment condition" | CH-33 |
| IS-136 | PFY L19-20 | the floor: "DECIDED BY RAMA, 10-Aug-2026, quoted"; "minimum broker cash: Rs 2k or your opinion, but avoid spending time on it" | CH-33, section 4 |

### 2.7 The readers of the result: the cron officer, the tables, the dashboard, the health answer

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-150 | OFF L69-71 | "hook STUB: the morning briefing fires once pre-flight is done. For now this is a pure time gate (True at/after the configured briefing time); the pre-flight work (Diary #1) will later wire the real completion signal" | LG-32 |
| IS-151 | OFF L490, L726-727 | "Missing or stale (run_date != today) => NOT_RUN"; "a missing/stale sentinel (pre-flight never ran / crashed) escalates the briefing to CRITICAL (spec)" | NT-35 |
| IS-152 | CRR L559, L573 | the banner: "NOT RUN — investigate"; "pre-flight sentinel missing or stale — did pre-flight run?" | NT-35 |
| IS-153 | SCH L1148, L1166, L1182 | the tables: "one row per pre-flight phase run (A/B/C/FINAL)"; "one row per check per run"; "one row per auto-fix attempt (audit trail)" | LG-31 |
| IS-154 | DBR L1224-1226, L1233 | the dashboard: "THIS IS THE AUTHORITATIVE READINESS SOURCE"; "is written by the orchestrator as READY / READY_WITH_WARNINGS / CRITICAL_FAILURE"; "a Phase-A pass says nothing about Phase B" | LG-31 |
| IS-155 | SYH L467-468, L564-565 | the dashboard's rule: "UNKNOWN NEVER READS AS READY. If a required service cannot be evaluated"; "the verdict is NOT CONFIRMED"; "absence of a verdict is not a READY verdict" | TR-02, LG-31, IC-02 |
| IS-156 | SYH L559, L562 | "Worst-wins, the same rollup as everywhere else"; "a missing holiday calendar stays missing" | LG-31 |
| IS-157 | HCS L96-98, L105-107 | the health answer: "a silently-dead/crash-looping worker turns /health 503 (and shows up as a pre-flight Phase-B failing check), not just a CRITICAL email"; "a silently-dead order_monitor / order_reconciler / eod_scheduler turns /health 503 (and a pre-flight Phase-B failure)" | CH-38 |
| IS-158 | CAU L809-810 | "is a periodic nudge that belongs in the 09:20 pre-flight email, not every process boot" | NT-01, IC-04 |
| IS-159 | LOG L270 | "Handlers are NOT attached here; call setup_logging() at startup first" | LG-01 |

### 2.8 The messages of the commits that built and changed the pre-flight

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-170 | `CM:3cb17fe2` L5, L8-9 | the first version (44 checks): "ALERT-ONLY (never blocks trading)"; "auto-fix (DB/OS only)"; "gated on binding sign-off after the authentic VM dry-run" | TR-30, FX-30, section 4 |
| IS-171 | `CM:3b722530` L3-4 | a dry run of the first version on the machine, on a Sunday for the Monday after it: "44 checks / 33 pass / 3 crit / 2 warn / 6 skip"; "2 criticals are Sunday-accurate (no weekend token -> PASS Mon)" | TR-02 |
| IS-172 | `CM:4fd3d3e3` L3-6 | "are periodic"; "false-failed them every few seconds. Now healthy = {active, activating, reloading}; detail shows the real state" | CH-08 |
| IS-173 | `CM:c3c1242a` L8-10 | "Fix option c) -- td0 PASS / td1 WARN (today's 09:00 refresh pending; no Monday false-CRITICAL) / td>=2 CRITICAL (refresh actually missed)" | TR-03, CH-32, IC-03 |
| IS-174 | `CM:6e2e0cb8` L3-4, L7-8 | Phase B: "Separate-process attestation of engine readiness via the app's own surfaces (no in-memory introspection)"; "fast re-gate (token_fresh / vm_ip / open_orders reused)"; "drift breaks broker calls by 09:14" | CH-07, CH-41, IC-06 |
| IS-175 | `CM:e825a509` L3-6 | Phase C: "Passive, read-only (no synthetic signal injected -- Rama's correction)"; "zero = WARN: quiet open OR webhook issue, never CRITICAL"; "verdict = final sample" | TR-33, CH-43, section 4 |
| IS-176 | `CM:c05bb1df` L5-7 | the delivery: "send on severity==CRITICAL (loud, any phase) OR phase==C (09:20 final); Phase A/B clean = sentinel-only (no spam)" | NT-01, NT-30, IC-04 |
| IS-177 | `CM:45806bb8` L8-10 | the banner: "missing/stale (run_date != today) => NOT_RUN"; "a NOT_RUN sentinel escalates the briefing to CRITICAL (pre-flight didn't run -> investigate)" | NT-35 |
| IS-178 | `CM:165c845d` L3-4 | "3 NEW append-only tables (preflight_runs / preflight_check_results / preflight_autofix_log)" | LG-31 |
| IS-179 | `CM:d1355e8d` L7-11 | the start of use: "Phase A subsumes its 5 parity-tested checks"; "2-day rollback net, delete after Mon+Tue proof"; "if a restart in [06:00,09:20) IST missed a phase's cron slot, launch it on-demand (detached, best-effort, never blocks startup)" | LG-04, NT-33 |
| IS-180 | `CM:99196529` L9-10 | "this silences the false CRITICAL"; "Preflight is alert-only"; "so it never gated trading" | TR-36, CH-34 |
| IS-181 | `CM:eb373c4c` L11-12 | the seven configuration rows: "in Phase A 08:30 -> 09:20 email + Telegram; one memoised audit run feeds all 7 rows" | NT-01, CH-35, IC-04 |
| IS-182 | `CM:a70793be` L9-10, L47-48, L61-62 | "a permanent WARN wearing a transient's wording"; "can never escalate a preflight run to CRITICAL"; "a crash in a Phase-B check costs a trading day" | TR-03, TR-36, CH-39, IC-03 |
| IS-183 | `CM:b04c3765` L11, L15-17 | "it could not have gone non-green for any input"; "including a carried delivery position whose money the broker already converted into a holding and removed from that cash" | CH-04, CH-06, CH-40, IC-05 |
| IS-184 | `CM:e45f6b2e` L19, L27-28 | "SEVERITY, MEASURED BEFORE SETTING IT -- this does NOT block the system"; "So a post-sweep morning is reported loudly and still starts" | TR-30, CH-33 |
| IS-185 | `CM:e45f6b2e` L30-33 | the order of the morning: "phase A is the 08:30 cron, fifteen minutes AFTER the 08:15 boot had already hard-killed"; the day named there: "a run that was already CRITICAL_FAILURE (kill_switch_state, open_positions_at_start)" | NT-03, CH-04, LG-02, IC-07 |
| IS-186 | `CM:aff52569` L5-8 | "producing a false CRITICAL every trading day"; "Treat 200 OR 401 as 'the endpoint answered / Flask up / signals can arrive'"; "Unreachable (0), 5xx, 404 still FAIL" | CH-42 |
| IS-187 | `CM:8a7de237` L26-28 | a report of 24-Jun-2026 on the briefing: "transient false-positive"; "today's 19 heartbeats all SUCCESS, watcher fresh, preflight READY" | NT-03 |
| IS-188 | `CM:f1dc5560` L13-14 | the predecessor: "checks config files, secrets, DB schema, disk space, clock skew; Telegram CRITICAL alert on any failure (45 min before market open)" | LG-04 |
| IS-189 | `CM:aae15436` L4-5 | the names of the secrets: "are stored separately — not in .env. Updated to check only the three vars that ARE in .env" | CH-30 |
| IS-190 | `CM:57d4ead9` L3-5 | the sizing row: "TierMultiplierModeCheck (INFO/visibility)"; "app_config_valid still enforces the OFF-needs-flat rule" | CH-36 |

### 2.9 The map of the system, the paths file and the configuration guide

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-200 | SMAP L1562-1565 | "a 3-phase daily pre-market readiness check"; "(infra, app down)"; "(passive signal-warmup watch"; "55 checks / 10 groups" | LG-02, IC-07 |
| IS-201 | SMAP L1565-1566 | "ALERT-ONLY** (exit 0 always — Rama is the gate, never auto-blocks)"; "auto-fix only on a DB/OS SAFE whitelist** (in-memory app state = alert-only)" | TR-30, section 4 |
| IS-202 | SMAP L1569-1570 | "Cron Officer morning briefing now embeds a pre-flight banner** (reads the sentinel; NOT_RUN/stale → briefing CRITICAL)" | NT-35 |
| IS-203 | SMAP L1570-1572 | "premarket_healthcheck SUBSUMED by Phase A"; "script kept w/ deprecation header, delete after Mon+Tue proof" | LG-04, CH-30 |
| IS-204 | SMAP L1575-1576 | "main.py` startup hook runs Phase A/B on-demand if a 06:00-09:20 restart missed the cron slot" | NT-33 |
| IS-205 | PTH L547-549 | "daily pre-market readiness, ALERT-ONLY"; "3 phases via cron Mon-Fri: **A 08:30** (infra) · **B 09:14** (engine readiness) · **C 09:15→09:20** (signal warmup)" | NT-03, LG-30 |
| IS-206 | PTH L560 | the configuration rows: "PRE-FLIGHT caller (Phase A → 09:20)" | NT-01, IC-04 |
| IS-207 | CGU L553-554 | "**Where you see it:** the **09:20 pre-flight email + Telegram**, in a section titled **Config Sanity** with 7 rows (A–G)" | NT-01, IC-04 |
| IS-208 | CGU L554-555, L563, L572 | the meaning of a block: "Only group A can BLOCK"; "a BLOCK-level contradiction stops the app from booting (fail fast, rather than trade nothing silently)"; "**D — Active overrides** / lists every non-empty slippage override so you SEE what's active each morning" | NT-01, CH-35 |
| IS-209 | CGU L167-168 | the caps row: "check alerts (CRITICAL) if these drift from 5 / 10" | CH-34 |

### 2.10 The approval folder of 21-Jun-2026

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-210 | `docs/approvals/preflight/21-Jun-2026/README.md` L3, L15 | "ALERT-ONLY: a CRITICAL never blocks trading"; "Early visual-sign-off samples of the pre-flight report" | TR-30, LG-33 |
| IS-211 | `docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md` L10, L17 | the dry run on the machine, simulating Monday 22-Jun-2026: "44 checks · 33 pass · 3 critical · 2 warn · 6 skip"; "This is the pre-flight's first real catch" | TR-02 |
| IS-212 | `docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md` L19-20, L41-43 | its two warnings: "The 2 warnings — both accurate"; "9 LONG strategy configs present (LONG underperforms; review pending). Visibility-only"; "On a real Monday (token present"; "the 2 warnings remain" | TR-03, IC-03 |
| IS-213 | `docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md` L23-25 | its six skipped rows: "The 6 skipped — all correct"; "no broker session on Sunday (no token) → SKIP (run Monday)"; "not installed on the VM (optional install to enable)" | TR-02, CH-10 |
| IS-214 | `docs/approvals/preflight/21-Jun-2026/AUTHENTIC/README.md` L30-31 | "is **ALERT-ONLY** (exit 0, never blocks), made **no mutations** (dry-run)" | TR-35 |

### 2.11 The audit notes and lists of July and August 2026

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-220 | `docs/audit/audit_05jul2026.md` L178 | the configuration rows: "memoised, 7 rows in the 09:20 email" | NT-01, IC-04 |
| IS-221 | `docs/audit/audit_05jul2026.md` L468 | the LONG row: "manual-feedback vestige that will nag forever until code-edited" | TR-03, IC-03 |
| IS-222 | `docs/audit/audit_05jul2026.md` L265 | the three tables: "were never wired to the preflight system that runs daily (markers exist, 0 rows ever)" | LG-31 |
| IS-223 | `docs/audit/audit_05jul2026.md` L444, L455 | the signals row: "which WARNs only if the *entire* day is silent"; "preflight is aggregate-only" | CH-43 |
| IS-224 | `docs/audit/monday_post_session_results_20jul2026.md` L296, L303-304 | reported results of the web address row: "(13 consecutive days)"; "Preflight is a cron; its CRITICAL does **not** gate the boot or block trading (the system traded normally today)" | NT-03, TR-30 |
| IS-225 | `docs/audit/monday_post_session_results_20jul2026.md` L304-306 | the harm of a false critical result: "The harm is **alert fatigue and a corrupted oracle**"; "nobody can read a real webhook outage out of" | TR-03, CH-04, IC-03 |
| IS-226 | `docs/audit/boot_path_pair_design_20jul2026.md` L353, L356 | "Do **not** downgrade `criticality` to WARN — that would hide a real future outage. Fix the predicate, keep the severity"; "Preflight is a cron and gates nothing" | CH-42 |
| IS-227 | `docs/audit/fix_sprint_21jul2026.md` L106, L112 | "The daily false CRITICAL ends at the next `preflight_phase_c` run"; "and Phase C is not even force-launched" | NT-03, NT-34 |
| IS-228 | `docs/audit/capital_snapshot_and_backup_retention_24jul2026.md` L30 | a false signal of the past: "Permanent daily false WARN"; "**can never clear**" | IC-03 |
| IS-229 | `docs/audit/capital_snapshot_verify_2026-07-25.md` L3 | the order of the morning: "Preflight Phase B runs at **09:14** by cron; the INIT row is written at **08:15:2x–08:15:36**"; "measured on the last five trading days" | LG-02, IC-07 |
| IS-230 | `docs/audit/capital_snapshot_redirect_25jul2026.md` L82 | "**preflight degrades, never crashes.**"; "A crash in a Phase-B check costs a trading day, so this is tested rather than reasoned about" | CH-39 |
| IS-231 | `docs/audit/critical_alert_stream_audit_25jul2026.md` L124 | messages reported as delivered: "Scheduled status reports sent as CRITICAL"; "Pre-flight Phase B/C <date>` ×7" | NT-03 |
| IS-232 | `docs/audit/alert_stream_fixes_26jul2026.md` L225-226, L249 | when a phase sends: "**always** (phase C)"; "only if CRITICAL"; a subject reported there: "Pre-flight READY (1 warnings) — 24-Jul" | NT-01, IC-04 |
| IS-233 | `docs/audit/fix2_preflight_capital_checks_10aug2026.md` L139-141 | "Today the check saw `209.80 > 0.0` and **passed**"; "adding a third FAIL to a Phase A run already `CRITICAL_FAILURE`"; "fifteen minutes **after** the 08:15 boot had already hard-killed" | NT-03, CH-04, CH-10, LG-02, IC-07 |
| IS-234 | `docs/audit/fix2_preflight_capital_checks_10aug2026.md` L124, L187-188 | "sets how **loud** a failure is, not whether anything stops"; "it is a LIVENESS check on the field, not an ADEQUACY check on the amount" | CH-33 |
| IS-235 | `docs/audit/THURSDAY_CONTINGENCY_06-Aug-2026.md` L43-46 | the service row of Phase B: "**which cannot tell a fresh Thursday boot from Wednesday's process still running.**"; "**A green pre-flight at 09:14 is NOT evidence a boot happened.**" | CH-08 |
| IS-236 | `docs/audit/THURSDAY_CONTINGENCY_06-Aug-2026.md` L31, L36 | the trading service: "IT WILL MAKE *ZERO* ATTEMPTS TO START `trading-system.service`"; "is deliberately absent" | FX-33 |
| IS-237 | `docs/MASTER_PENDING_01-Aug-2026.md` L850-854 | the permitted repairs: "whitelists **8** fix actions but only **5** are declared by any check"; "have ZERO implementers"; "pre-authorises a kill-switch mutation that nothing performs"; "Inert today" | FX-01, IC-08 |
| IS-238 | `docs/audit/system_health_audit_15jul2026.md` L42 | "preflight_phase_a/b/c markers present today (ran)" | NT-03, AUDIT 7.6 |
| IS-239 | `docs/audit/audit_05jul2026.md` L487 | a recommendation of the note of 05-Jul-2026 on the scanner map: "Pass scan_webhook_map_path in main.py:2330 (and preflight) so S10 runs" | AUDIT 7.6 |

### 2.12 The tests, read and not run, as stated expectations

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-240 | `tests/unit/test_preflight.py` L372 | "test_run_phase_check_that_raises_becomes_fail": the test's check raises on its first call and is not repairable | NT-02 |
| IS-241 | `tests/unit/test_preflight.py` L251, L258, L271, L277, L285 | the repair engine: "test_autofix_success_clears_critical"; "test_autofix_refuses_non_whitelisted"; "test_autofix_dry_run_never_mutates"; "test_autofix_fail_keeps_critical"; "test_autofix_timeout" | FX-30, FX-31, FX-32 |
| IS-242 | `tests/unit/test_preflight_deliver.py` L44-45, L53 | "test_clean_phase_a_is_sentinel_only"; "test_critical_emails_any_phase"; "Phase A + CRITICAL -> loud immediate email even though it's not the final phase" | NT-01, NT-30 |
| IS-243 | `tests/unit/test_preflight_broker.py` L17, L116, L125 | "test_vm_ip_changed_is_critical"; "test_vm_ip_unknown_warns": here the reader of the address is replaced by one that returns "None" | CH-02 |
| IS-244 | `tests/unit/test_preflight_config_rest.py` L40 | "the repo ships LONG strategy configs -> WARN (visibility, non-blocking)" | TR-03, IC-03 |
| IS-245 | `tests/unit/test_preflight_state_security.py` L58, L66, L73 | "test_open_positions"; "test_open_orders": one trade with the status "OPEN" is a failure; "test_kill_prior_day_warns" | CH-04, CH-37, IC-05 |
| IS-246 | `tests/unit/test_preflight_startup_hook.py` L38, L45, L56 | "test_both_missed_launches_a_and_b"; "test_already_run_no_launch"; "stale -> today's run didn't happen" | NT-33 |
| IS-247 | `tests/unit/test_preflight_groups.py` L86, L92 | "test_log_rotation_pass_and_skip"; "yesterday of 22nd" | CH-46 |
| IS-248 | `tests/unit/test_preflight_engine.py` L277, L286 | the strict clock: a reading that is not available is "SKIPPED" in "test_ntp_strict" | TR-02, CH-41, IC-02 |
| IS-249 | `tests/unit/test_preflight_engine.py` L100, L146, L296 | "test_capital_deployment_is_alert_only_never_critical"; "test_fund_manager_no_init_row_warns_rather_than_failing"; "trading-system service check must NOT auto-start the app (token-watcher owns it)" | CH-39, CH-40, FX-33 |
| IS-250 | `tests/unit/test_preflight_signals.py` L70-71 | "test_watch_phase_c_single_sample"; "watch_sec=0 -> exactly one sample, no sleep" | TR-33 |
| IS-251 | `tests/unit/test_preflight_parity.py` L34, L38, L62, L82, L97 | the five taken-over checks: "test_config_file_list_parity"; "test_required_secrets_parity"; "test_disk_decision_parity"; "test_ntp_decision_parity"; "test_schema_decision_boundary" | CH-30 |

### 2.13 Rama's answers recorded in this project (Open Issues Register)

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-260 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L277 | A01-15, the clock check: history OPEN; "The treatment must distinguish an unreachable time source from a measured clock offset; an unreachable source does not itself establish that the system clock is wrong"; kept OPEN for Phase 2 | AUDIT 4.3 |
| IS-261 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L382 | A01-22, the scanner check: history OPEN; a Phase 2 input: "Treat a required signal-source outage as a clearly classified dependency failure" | AUDIT 4.3 |
| IS-262 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L899 | A03-11, processes called read-only: history OPEN; a Phase 2 input: "Genuinely read-only access for reporting, checking and research paths with no declared write responsibility" | AUDIT 4.3 |
| IS-263 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L989 | A03-17, status values: history OPEN; a Phase 2 input: "Each status field has one explicit, authoritative list of allowed values, with clear ownership and controlled changes" | AUDIT 4.3 |
| IS-264 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1710 | A04-11, the token producers: history OPEN; a Phase 2 input: "Use one controlled token-production path" | AUDIT 4.3 |
| IS-265 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1740 | A04-13, the freshness rule: history OPEN; a Phase 2 input: "Define one shared token-validation contract used by the trading gate, watcher, morning tools and pre-flight checks" | AUDIT 4.3 |
| IS-266 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L1965 | A04-28, the broker's request budget: history OPEN; a Phase 2 input: "Account for all broker calls made by the trading process and auxiliary scripts using the active account/API key" | AUDIT 4.3 |
| IS-267 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L2507 | A05-23, the refreshed instrument file: history OPEN; a Phase 2 input: "Use a controlled, validated and atomic refresh process. Avoid half-loaded instrument data" | AUDIT 4.3 |
| IS-268 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L3163 | A06-10, the owner of the scanner script: decision OPEN; a Phase 2 input: "identify one accountable owner for each component and define the interfaces between them" | AUDIT 4.3 |
| IS-269 | `NEW:doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` L884 | A03-10, heartbeats of a run on a copy: history OPEN; a Phase 2 input: "A run explicitly directed to a copy writes no heartbeat or other record to the live database" | AUDIT 4.3 |

### 2.14 Two days of July 2026 on which the alert e-mail or the program was down, and the monitors that followed

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-270 | `docs/audit/monitoring_hardening_15jul2026.md` L6, L19-22 | the e-mail of the alert files: "nothing between 19-Jun and 14-Jul"; "broke overnight (first 535 today at 03:20:17)"; the kind of failure: "one dead channel blinds the operator" | NT-03, AUDIT 7.6 |
| IS-271 | `docs/audit/system_health_audit_15jul2026.md` L21, L38, L47 | the same day: "8/8 sentinels undelivered; Telegram (direct) works"; "alert-watcher exit-2 loop (SMTP)"; "The monitor reports green while alerts are silently undelivered" | NT-03, CH-08, AUDIT 7.6 |
| IS-272 | `docs/audit/alertwatcher_loop_fix_16jul2026.md` L37-38 | the state `activating`: "that tolerance now serves security-watcher; respawn detection moved to the canary" | CH-08 |
| IS-273 | `scripts/monitoring_canary.py` L8, L11; CRON L54 | a monitor of its own: "monitoring_canary  [08:20 daily]"; "SMTP login (no send)"; "A monitor that can lie needs a monitor" | AUDIT 7.6 |
| IS-274 | `docs/audit/s4_boot_outage_17jul2026.md` L20, L23-24, L160-161, L167-168, L171 | 17-Jul-2026, the trading program: "first boot after S4. Service starts" at 08:15:51, the kill of the day before cleared at 08:15:52, "Deactivated successfully" at 08:16:09, "market open and closed with the system down"; the alerts: "none of them mentions the boot or the webhook"; "no monitor has ever watched trading-system's liveness"; "monitor read green for the rest of the day" | NT-03, LG-02, IC-07 |
| IS-275 | `docs/audit/monday_post_session_results_20jul2026.md` L297 | the pre-flight's own log for the same day, as this later note quotes it: "webhook unreachable — Connection refused"; "the app was dead" | NT-03, CH-42 |
| IS-276 | `main.py` L1976; REG L342; `scripts/liveness_probe.py` L104 | another hour for the start of the program: "08:15 token-refresh cron -> 08:30 premarket start"; "~08:30 premarket boot chain"; "08:00-08:30 is a legitimate not-yet-up gap" | LG-02, IC-07 |

### 2.15 The operator's own documents

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-280 | `docs/03_daily_operations_runbook.md` L20, L25 | the operator's morning in the daily runbook (last change 03-Aug-2026): 08:30, "Premarket healthcheck", "Validates secrets, DB, disk, config"; by hand: "Check Telegram for healthcheck result (08:30)" | NT-01, LG-04, IC-04 |
| IS-281 | `docs/first_day_live_runbook.md` L20, L33 | the morning of the first live day (03-Jun-2026): "Run premarket healthcheck dry-run, all OK"; "Healthcheck cron fires, check Telegram for all-OK message" | NT-01, LG-04, IC-04 |
| IS-282 | `docs/expected_alarms.md` L469; `docs/03_daily_operations_runbook.md` L5 | the list of the alarms of a healthy day (last change 06-Aug-2026): "An unlisted alarm is an incident until proven otherwise."; the daily runbook sends the reader to it: "ALERT ARRIVED? CHECK" | CH-04 |

### 2.16 Two notes of the project on the watchman service

| IS | File and lines | Subject (short) | Cited by |
|---|---|---|---|
| IS-290 | `ops_dashboard/docs/G3_0_CONTROL_PLANE_INVESTIGATION.md` L100-101 | a note of 03-Jul-2026 on the watchman service: "Operational note from the 03-Jul boot check: watchman exits 0 at the 08:15 start and nothing re-starts it during market hours" | CH-07 |
| IS-291 | `docs/incident/2026-09-03_naked_position_ANANTRAJ.md` L211, L214-215 | a note of 03-Sep-2026 on the same service: "It did not crash"; "it exited cleanly"; "that exits at 08:15:29 is not monitoring" | CH-07 |

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

| IC | Sources in conflict | Subject | Recorded in |
|---|---|---|---|
| IC-01 | IS-034, IS-037 against the second half of IS-037 and IS-051 | the overall status of the result file: the worst of the phases so far, or the view of the present phase | TR-01 |
| IC-02 | IS-010, IS-155 against IS-070, IS-078, IS-248 | SKIPPED: "not applicable" only, or also "could not look" | TR-02 |
| IC-03 | IS-082, IS-088, IS-173, IS-212, IS-244 against IS-182, IS-221, IS-225, IS-228 | warnings that come on every run: wanted, or the harm that a warning must not do | TR-03 |
| IC-04 | IS-050, IS-091, IS-158, IS-181, IS-206, IS-207, IS-220, IS-280, IS-281 against IS-051, IS-176, IS-232 | where the result of Phase A, its warnings and the seven configuration rows are seen | NT-01 |
| IC-05 | IS-095, IS-114, IS-245 against IS-118, IS-134, IS-183 | a position or margin in the morning: a fault, or the normal state of a carried delivery position | CH-04 |
| IC-06 | IS-004, IS-096 against IS-112, IS-174 | the checks of the program's memory: in Phase B, or not built | CH-07 |
| IC-07 | IS-005, IS-012, IS-072, IS-131, IS-200, IS-276 against IS-115, IS-185, IS-229, IS-233, IS-274 | Phase A: before the start of the program, or after it; the start itself: between 08:15 and 09:00, near 08:30, or within a minute of 08:15 | LG-02 |
| IC-08 | IS-028 against IS-033, IS-096, IS-237 | the permitted repairs: database and system only, or also an order cancel and the clearing of a kill | FX-01 |
| IC-09 | IS-006 against IS-027, IS-078 | the broker calls of the pre-flight: through the adapter only, or with a session of its own | LG-03 |

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them. They are HISTORICAL and are not decisions of this project.

| Date in the legacy file | What it says | Row | AUDIT record |
|---|---|---|---|
| 21-Jun-2026 (the package; the first commit; the README of the samples) | the pre-flight reports and never blocks: "pre-flight is the eyes, Rama is the gate" | IS-003, IS-170, IS-201 | TR-30 |
| 21-Jun-2026 (the repair engine) | repairs of the database and the operating system only, by a fixed list | IS-004, IS-028 | FX-30, FX-01 |
| 21-Jun-2026 (the commit of Phase C) | no signal of its own is put in, "Rama's correction" | IS-175 | CH-43 |
| undated (the text of the row on the caps) | the two hard limits of risk; a change needs Rama | IS-087 | CH-34 |
| 10-Aug-2026 (the pre-flight settings file, "quoted") | the floor for the broker's cash, 2,000 rupees | IS-136 | CH-33 |

What the Open Issues Register records of Rama's answers on A20's subject in this project stands in the rows IS-260 to IS-269 and in the AUDIT, section 4.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/preflight.yaml` and the three entries of `config/cron_registry.yaml` with their comments; the settings that rows of checks read, at the lines cited in the AUDIT; excluded: the files of D-07 | section 2.6 |
| Documents: manuals, legacy technical records, README files | `docs/SYSTEM_MAP.md`, `PATHS.md`, `docs/CONFIG_GUIDE.md`, the two README files of the samples of 21-Jun-2026; the runbooks, the guides for deployment, incidents and recovery and the list of expected alarms, none of which uses the word | sections 2.9, 2.10, 2.15 |
| Comments and docstrings | A20's 21 files; the readers of the result, the schema, the health answer, the auditor and the logger at the interface; the monitor of 08:20; the messages of the commits that built and changed the package | sections 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.14 |
| Function and variable names | `open_positions_at_start`, `long_strategies_enabled`, `log_rotation`, `overall_status`, `SAFE_FIX_ACTIONS`: used where a text explains them | sections 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.14 |
| Log and alert texts | the texts of the results of the checks, the subjects and the banner | sections 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.14 |
| Earlier recorded decisions | the audit notes, designs and lists of July and August 2026; two notes on the watchman service, of 03-Jul and 03-Sep-2026; the samples of 21-Jun-2026 | sections 2.10, 2.11, 2.14, 2.16 |
| Tests, read and not run | the test files that name the package: names, and the text at the lines cited, as stated expectations | section 2.12 |
| Rama's answers in this project | the Open Issues Register | section 2.13 |
