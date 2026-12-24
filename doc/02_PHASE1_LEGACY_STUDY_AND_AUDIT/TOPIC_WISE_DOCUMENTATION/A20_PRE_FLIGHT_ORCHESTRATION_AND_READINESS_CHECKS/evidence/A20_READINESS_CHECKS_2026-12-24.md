# A20 evidence: the readiness checks

**Status:** APPROVED — evidence for the A20 STUDY, approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-72, D3); passed, with the STUDY's Revision 1, by ChatGPT's step-5 review (24-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A20 opening commit was verified (D-72). Approved by Rama on 2026-12-24 with the A20 topic package (Decision Register, D-73): status marked APPROVED; content unchanged.
**Purpose and scope:** What each of the pre-flight checks reads, compares and answers (question 3 of the A20 opening direction), with its limits, its automatic repair and the situations in which it answers SKIPPED or WARN because it could not look. Nothing is judged here.
**Source:** trading-system-prod-snapshot, `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21), read on 24-Dec-2026 as text only; no check was run, imported or tested, and nothing outside was contacted.
**Related documents:** the A20 STUDY (`A20_STUDY_2026-12-24.md`); `A20_FRAMEWORK_PHASES_AND_RESULTS_2026-12-24.md` (conventions and short names, section 0); the other A20 evidence files; the Decision Register, D-07, D-21 and D-72.

## 0. How to read the tables

- Short names and labels as in the framework file, section 0. The column "W" is the weight: C for CRITICAL, W for WARN, I for INFO. "Repair" names the automatic repair, if any. A check that raises an error is FAIL (PF-S014); this is said in the tables only where it matters.
- "Could not look" is Claude's heading for the answers that a check gives when its input is missing or unreadable.
- Phase A runs 52 checks, Phase B nine, Phase C three; counted by the lists. The rows are numbered in the order of the lists. Rows 59 to 61 of Phase B use the classes of rows 16, 18 and 42 again, so the lists hold 61 different checks in all.

## 1. Phase A: machine and services

| # | Check | W | Reads | Answers | Could not look | Repair | Lines |
|---|---|---|---|---|---|---|---|
| 1 | `vm_ram` | C | available memory from `/proc/meminfo` | PASS above 1 GB, else FAIL | WARN | — | VMH L28-34, L67-81 |
| 2 | `vm_disk_root` | C | disk of `/` | FAIL below 5 GB free or at 90 % used and more | FAIL (error) | — | VMH L84-98 |
| 3 | `vm_disk_data` | C | disk that holds the project folder, found from the database path | FAIL below 2 GB free | FAIL (error) | — | VMH L61-63, L101-115 |
| 4 | `vm_ntp_sync` | C | difference to the time server `pool.ntp.org`, one request, 5 s | FAIL above 30 s, WARN above 0.5 s | SKIPPED: package or network missing | — | VMH L44-54, L118-139 |
| 5-10 | `svc_…` for `alert-watcher.service`, `token-watcher.service`, `security-watcher.service`, `cron`, `fail2ban`, `auditd` | C | `systemctl is-active`, 10 s | PASS for `active`, `activating` and `reloading`, else FAIL | FAIL: state "unknown" | start the service | SVC L28-94 |

- RC-S001 FACT: `activating` is healthy because the security watcher spends most of its time in that state (SVC L23-28). The same rule applies to all services, so a service that is started again and again and never stays up can be seen as healthy at the moment of the query. HISTORICAL: legacy texts of August 2026 say this of the trading service in Phase B (PD-S032). The state is in the detail text (L68).
- RC-S002 FACT: the check says that a service process exists; it reads no output, no log and no time of the last start. For the security watcher row 45 looks at its file as well; for the alert watcher row 51 counts waiting files; for the token watcher rows 15 and 16 look at the token file.
- RC-S003 FACT: `cron` is checked by a program that, in the declared arrangement, `cron` itself starts (CRON L57-58). When `cron` does not run, that program does not run either (recorded in A16 CW-15). HOOK can start Phase A in that case, inside its window.
- RC-S004 FACT: `ntplib` is in no package list of the repository (A17 DD-02). Without it row 4 is SKIPPED, in Phase B too (row 58). The dated dry run of 21-Jun-2026 shows this SKIPPED (HISTORICAL, PD-S030).
- RC-S005 FACT: the trading service, the watchman service and the public tunnel are not in Phase A; the module text names the first two as left out on purpose (SVC L4-8). The tunnel is named in no A20 file.

## 2. Phase A: database

| # | Check | W | Reads | Answers | Could not look | Repair | Lines |
|---|---|---|---|---|---|---|---|
| 11 | `db_file_exists` | C | the path | FAIL when absent | — | — | DBC L43-52 |
| 12 | `db_schema_version` | C | `schema_meta`, compared with the number in the code | equal: PASS; database older: WARN ("app will migrate"); database newer or no row: FAIL | FAIL | — | DBC L18-32, L55-93 |
| 13 | `db_journal_mode` | C | the journal mode | PASS for `wal`, else FAIL | FAIL (error), see PF-S018 | set `wal` | DBC L35-40, L96-126 |
| 14 | `db_writable` | C | takes the write lock, 5 s, and gives it back | FAIL when not possible | FAIL | — | DBC L129-149 |

- RC-S006 FACT: row 11 looks at the path only. Rows 12 to 14 open the file with the plain library call, not read-only, after an existence test; they build no `StateStore` and do not migrate (A03 D-28 records this for the `run` methods). STA and ENG open the file in the same way and only read (STA L34-58; ENG L105-137; A03 D-05); STA has no existence test: with a missing database its first query leaves an empty file behind, in a dry run too (the behaviour of the library is recorded in A03 D-03). Only the main file is looked at; the second database file `analytics.db`, which every start attaches (A03 Y-04), is named in no A20 file.
- RC-S007 FACT: no check tests the content or the soundness of the database (no integrity statement of the library, no backup, no size).
- RC-S008 FACT: the repair of row 13 opens the file without an existence test of its own (DBC L112-126). With a missing database row 11 is FAIL, the repair of row 13 creates an empty database file and row 13 becomes AUTOFIXED (recorded in A03 D-03). Row 14 comes after it and finds a file; the same statements of the database library, tried on a file of Claude's own, took the lock. At the next run of Phase A row 11 finds a file as well.

## 3. Phase A: broker

| # | Check | W | Reads | Answers | Could not look | Repair | Lines |
|---|---|---|---|---|---|---|---|
| 15 | `kite_token_file_exists` | C | the path of the token file | FAIL when absent | — | — | BRK L65-66, L166-176 |
| 16 | `kite_token_fresh_today` | C | date of the last change of that file | PASS when it is the run's date, else FAIL | FAIL | start the token program | BRK L76-80, L101-104, L179-205 |
| 17 | `kite_instruments_fresh` | C | date of the last change of `config/instruments.csv`, counted in trading days | 0 days: PASS; 1: WARN; 2 and more or absent: FAIL | WARN without a date; FAIL (error) without a calendar | start the instrument program | BRK L83-98, L107-110, L208-247 |
| 18 | `vm_ip_unchanged` | C | public address from two outside services, compared with `data_store/preflight/last_known_ip.txt` | same: PASS; different: FAIL; no stored value: store and PASS | see RC-S012 | — | BRK L113-123, L250-283 |
| 19 | `holiday_today_check` | C | the calendar | trading day: PASS; else FAIL | WARN | — | BRK L286-300 |
| 20 | `kite_profile_call_ok` | C | the broker's profile call | FAIL on an error | SKIPPED without a session | — | BRK L304-321 |
| 21 | `kite_margin_call_ok` | C | the broker's margin call | FAIL on an error | SKIPPED without a session | — | BRK L324-340 |
| 22 | `kite_funds_available` | C | available cash, else net, from the same call | FAIL at 0 or less, and below the floor of PFY L38 (2000; the same number in the code, BRK L41) | SKIPPED without a session; WARN without the field | — | BRK L41-61, L343-395 |
| 23 | `kite_orders_endpoint` | W | the broker's order list | PASS with the number of orders; WARN on an error | SKIPPED without a session | — | BRK L398-414 |

- RC-S009 FACT: the token check looks at the file's date only. Whether the broker accepts the token is asked by row 20, which needs the session. The file's date is taken in the time zone of the machine (BRK L78), the run's date in India's time. The date test of the token tooling is recorded in A04 TT-11.
- RC-S010 FACT: the broker session is built once, before the first check (ORC L191; BRK L141-158), from the token file, the account label and an environment value whose name is built from the label. In paper mode, without a token text, without that value, without the package or on any error it is "none", and rows 20 to 23 answer "no broker session (token missing/invalid)". When row 16 then refreshes the token, the session is not built again: rows 20 to 23 stay SKIPPED, or use the older token that was read before.
- RC-S011 FACT: rows 20 to 23 therefore answer SKIPPED, not FAIL, when the account label or the credential value is missing while the token file is fresh. In that case no other check of Phase A fails for it: row 25 asks for three other names (RC-S017).
- RC-S012 FACT: ARV `get_public_ip` never gives an empty answer. When both services fail it returns the sentence "unknown — check the VM's public IP manually" (ARV L67-79). BRK takes this sentence as an address (L113-119, L261-263). With a stored address the answer is FAIL, "public IP changed … → unknown …"; without one the sentence is stored as the known address (L277-283), and the next real address is then a change. The WARN "could not determine public IP" (L262-263) is reached only when the import or the call itself raises.
- RC-S013 FACT: after a real change the stored address is not replaced (L270-273; the writing at L277-283 is reached only without a stored value). The check answers FAIL on every later run until the file is changed or removed by hand. The text of L250-253 says "just records the baseline + alerts on change". No file of the repository tells the operator to change that file (search over the repository without the excluded files: the name stands in BRK, in one test file and, as an entry of a list of written files, in one audit note).
- RC-S014 FACT: row 19 can answer PASS or WARN only when ORC runs it: ORC ends before the checks on a day that is not a trading day (ORC L184-187).
- RC-S015 FACT: row 17 expects the declared refresh at 09:00 (REG L306-319, CRON L72-73), after Phase A. On a normal morning at 08:30 the file is one trading day old, and the answer is WARN "today's 09:00 refresh pending". By reading, Phase A is then `READY_WITH_WARNINGS` on every normal morning (so also through row 30). The row looks at the date only, not at the content or length of the file.
- RC-S016 FACT: PKG L19-20 says that broker calls "go through broker/zerodha_adapter only". BRK builds the broker library's client itself (L141-158). The A04 side of this is recorded in A04 CL-01 and CL-12.

## 4. Phase A: configuration

| # | Check | W | Reads | Answers | Could not look | Repair | Lines |
|---|---|---|---|---|---|---|---|
| 24 | `config_files_present` | C | seven fixed names and the holiday file of the year | FAIL when one is absent | — | — | CIN L16-24, L34-50 |
| 25 | `required_secrets` | C | whether three environment names have a value (Telegram token and channel, webhook secret) | FAIL when one is empty | — | — | CIN L27-31, L53-63 |
| 26 | `config_yaml_valid` | C | every `*.yaml` directly in the configuration folder | FAIL when one cannot be parsed | — | — | CIN L75-93 |
| 27 | `caps_config_drift` | C | two limits of SYC `risk` | PASS for 5 open positions and 10 trades a day, the numbers fixed in the code | FAIL | — | CIN L71-72, L96-124 |
| 28 | `app_config_valid` | C | the program's own loader for the whole configuration | FAIL on an error | — | — | CIN L127-143 |
| 29 | `strategy_configs_valid` | C | the strategy loader | FAIL on an error | — | — | CIN L146-158 |
| 30 | `long_strategies_enabled` | W | the same loader | WARN while a strategy with direction LONG is in the folder | WARN | — | CIN L161-182 |
| 31 | `cron_registry_valid` | C | the loader of REG | FAIL on an error or without jobs | — | — | CIN L185-204 |
| 32 | `tier_multiplier_mode` | I | position size setting of SYC | always PASS with the setting as text | WARN | — | CIN L207-234 |
| 33-39 | `A_contradictions` (C), `B_single_source` (W), `C_capital_relative` (W), `D_active_overrides` (I), `E_launch_phase` (I), `F_stale_defaults` (W), `G_cross_field` (W) | | one run of the configuration auditor CAU, one row for each of its groups | the worst finding of the group: block FAIL, warn WARN, else PASS | FAIL for all seven when the configuration does not load | — | CSN L22-80, L83-133 |

- RC-S017 FACT: row 25 asks for three names. The broker's key, secret, user and password, and the other names that the start requires (A01 C12, A02 F-13), are not in the list. The list and row 24's names are copies of the predecessor's (CIN L4-6, L14-31; PMH L46-63); further lists of the same kind are recorded in A02 F-12.
- RC-S018 FACT: the numbers of row 27 are written in the code, 5 and 10. SYC L271-272 has the same two values at the baseline. A wanted change of the limits needs a change of this file too; HISTORICAL: on 24-Jun-2026 the earlier numbers 4 and 6 led to this correction (PD-S031).
- RC-S019 FACT: row 30 looks at the direction only, not at whether the strategy is switched on. Ten of the 16 strategy files at the baseline have the direction LONG (search for the key), so the answer is WARN on every run at the committed files. The name of the check says "enabled". Rows 29 and 30 load the strategies without the setting `force_intraday_only`, which the auditor's run of rows 33 to 39 passes on (CIN L155, L173; CSN L37-40).
- RC-S020 FACT: rows 33 to 39 share one auditor run, kept in the context (CSN L19-49). When the strategies cannot be loaded, the auditor runs without them and the group rows say nothing about it (L34-42). The call passes the folder and the strategies and no list of symbols (CSN L43-44; A02 V-07). When the configuration does not load, row 28 and all seven rows show the loader's message (CSN L46-47, L62-64; CIN L137-142). The A02 records hold the auditor itself (V-05 to V-07, V-41, V-42, V-54). The comment at CSN L86 says that group A is "the only group that can BLOCK"; CAU can also block in group B (CAU L379; A02 V-05). Such a finding is then FAIL in a row with weight WARN: a warning.
- RC-S021 FACT: a finding of level INFO is shown as PASS with its text (CSN L76-80). Texts longer than 220 characters are cut (L69-70).
- RC-S022 FACT: row 26 reads each file with the ordinary call of the YAML library; that a repeated key passes it is recorded in A02 L-09. No check compares the committed configuration with an approved state, and none looks at PFY itself. A wrong or missing floor in PFY falls back to the number in the code without a word in the result (BRK L44-61; the text says so).

## 5. Phase A: state, security, logs

| # | Check | W | Reads | Answers | Could not look | Repair | Lines |
|---|---|---|---|---|---|---|---|
| 40 | `kill_switch_state` | C | the kill switch row | INACTIVE or no row: PASS; active since an earlier day: WARN; active since today or without a date: FAIL | WARN | — | STA L45-81 |
| 41 | `open_positions_at_start` | C | number of trades OPEN or PARTIAL | 0: PASS; else FAIL | WARN | — | STA L25, L84-100 |
| 42 | `open_orders_at_start` | C | number of orders in six active states | 0: PASS; else FAIL | WARN | — | STA L26-27, L103-119 |
| 43 | `stuck_exiting_positions` | W | number of trades EXITING | 0: PASS; else WARN | WARN | — | STA L122-136 |
| 44 | `needs_tgt_retry_residue` | W | number of trades marked for a target retry | 0: PASS; else WARN | WARN | — | STA L139-152 |
| 45 | `security_watcher_alive` | C | age of `data_store/security_state.json` | FAIL when absent or older than 600 s | FAIL | — | SEC L17-24, L44-62 |
| 46 | `copy_protection_state` | C | the switch in SCY | PASS only for "true" | FAIL | — | SEC L65-83 |
| 47 | `auth_recovery_primed` | C | whether ARV can be imported and has three functions | FAIL when not | FAIL | — | SEC L86-101 |
| 48 | `time_lock_window` | W | the hour now against the copy lock's hours in SCY | WARN inside the lock | defaults 18 and 8 | — | SEC L104-127 |
| 49 | `today_log_writable` | C | the folder `logs` | FAIL when absent or not writable | — | make it, set the rights | REC L20-34, L37-62 |
| 50 | `cron_marks_dir_writable` | W | the folder `data_store/cron_marks` | FAIL when absent or not writable | — | the same | REC L65-88 |
| 51 | `alert_backlog` | W | number of waiting alert files | WARN above 50 | PASS "0" when the folder is absent | — | REC L91-108 |
| 52 | `log_rotation` | I | yesterday's `system_<date>.log` | PASS when present | SKIPPED | — | REC L111-126 |

- RC-S023 FACT: row 41 carries the text "investigate (MIS flat overnight)" and has no exception for delivery positions, which stay open overnight by design; ENG L219-248 describes such carried positions as a normal case. With one carried position Phase A is `CRITICAL_FAILURE` on every morning, and an e-mail is due each time. How often this happened is UNKNOWN.
- RC-S024 FACT: row 42 runs again in Phase B (09:14), after the start of the trading program at about 08:15 to 09:00. By then the program itself can have resting orders for carried positions; the check has no exception for them. Orders that the evening clean-up leaves are counted on every later morning (recorded in A03 U-05). The text of the check names a cancel repair that "lands with the broker group"; no such repair exists in BRK, and the permitted action has no check (PF-S016).
- RC-S025 FACT: the state sets of rows 41 to 43 differ from those of ENG (rows 56 and 57 count EXITING as open, row 41 does not, row 43 counts it alone). The differences between the sets of the whole system are recorded in A03 U-05 and A04 MO-25.
- RC-S026 FACT: an active kill switch of an earlier day is WARN with the text "app auto-clears at startup" (STA L75-78). That repair belongs to the trading program (A13). Row 40 does not show how the clearing ended; Phase B does not run row 40 again, but the health query of row 54 counts the switch (RC-S031). When the row cannot be read the answer is WARN (A13 RV-01 and RV-11 hold the A13 side).
- RC-S027 FACT: the module text of STA L12-14 says that checks of the program's memory (entry throttle, reservations, stuck signals) "live in Phase B and are alert-only". No such check exists in ENG or CKI; ENG L5-17 says that a separate process cannot see them.
- RC-S028 FACT: the limit of row 45 is 600 seconds. The briefing uses 300 seconds for the same file (OFF L75-97), and so does the system manager of A15. The file is written at each pass of the monitor, declared every 60 seconds (A17 UL and SG files).
- RC-S029 FACT: row 48 is at 08:30 always outside the committed lock (18 to 8, SCY L150-151); only a run before 08:00 or from 18:00 on can answer WARN. Row 47 tests that a file can be imported, not that a recovery works. Rows 46 and 48 read SCY by themselves: a missing switch is FAIL, missing hours fall back to 18 and 8 without a word (SEC L36-41, L79-83, L114-120).
- RC-S030 FACT: row 52 takes the calendar day before, not the trading day before. On a Monday it asks for Sunday's log and answers SKIPPED when there is none, which its text accepts for a day without trading (REC L111-113, L126); Friday's log is not asked for. Despite its name it does not look at rotation, size or age of logs. Row 49 tests the right to write into the folder, not that today's log exists. Its repair sets the folder's rights to the owner only (REC L31).

## 6. Phase B

| # | Check | W | Reads | Answers | Could not look | Repair | Lines |
|---|---|---|---|---|---|---|---|
| 53 | `svc_trading_system` | C | the state of the trading service, as rows 5-10 | as rows 5-10 | FAIL | none, on purpose | CKI L47-48; SVC L55-69 |
| 54 | `app_health` | C | `/health` of the trading program on the machine's own address, port 8080, 5 s | PASS for code 200 and "healthy"; else FAIL with the names that are not in order | FAIL | — | ENG L29-60 |
| 55 | `app_metrics` | C | `/metrics` of the same server | PASS for code 200 | FAIL | — | ENG L63-77 |
| 56 | `fund_manager_balance` | C | first INIT line of the day in the capital ledger, less the margin of open trades | FAIL when the balance is empty or not a number, or when the difference is 0 or less | WARN without a line or on an error | — | ENG L92-190 |
| 57 | `capital_deployment` | W | the same two numbers as a percentage | WARN above 100 %, else PASS | WARN | — | ENG L193-306 |
| 58 | `vm_ntp_strict` | C | as row 4 | FAIL above 2 s, WARN above 0.5 s | SKIPPED | — | ENG L309-330 |
| 59, 60, 61 | token date, public address, open orders again | | as in Phase A | | | token: as in Phase A | CKI L51-54 |

- RC-S031 FACT: `/health` answers 200 only when the database query, the token, the kill switch (state INACTIVE), the target retry worker and three background workers are in order, otherwise 503 (HCS L69-130; MAIN L4066-4082). The state of the price feed is in the answer but does not count (MAIN L4070). So row 54 covers more than its own text says, and a kill switch that is still active at 09:14 is a critical failure there.
- RC-S032 FACT: `/metrics` answers 200 always. Its numbers start at zero, and a failed query leaves the zeros and writes one line into the program's log (HCS L133-261). Row 55 therefore tests that the server answers, not that the numbers were read; its text on failure is "signal pipeline not queryable".
- RC-S033 FACT: rows 56 and 57 use the same two numbers. For a carried delivery position ENG L219-233 explains that the opening amount is the broker's cash, while the margin counts money that has already left that cash, so the two are on different bases; row 57 is therefore only WARN above 100 %. Row 56 subtracts the same two numbers and answers FAIL with weight CRITICAL when the result is 0 or less (L180-186). With the amounts that the legacy note gives for 10-Aug-2026 (opening 209.80; margins 446.106 and 460.91632; HISTORICAL, PD-S033) the subtraction is negative. The class text at L141-153 says that the meaning of the check is unchanged.
- RC-S034 FACT: a missing INIT line at 09:14 is WARN, "app may still be initialising" (L169-175), although the comment beside it says that it means "the app has not seeded today at all".
- RC-S035 FACT: Phase B asks nothing about strategies, signal reception, the price feed or the broker connection of the running program beyond `/health`; ENG L14-17 says so. The live broker calls (rows 20 to 23) are not repeated in Phase B: when they were SKIPPED at 08:30 for a missing token, no later phase makes them.
- RC-S036 FACT: Phase B starts 60 seconds before the market opens at 09:15. The repair of the token, for which the engine waits up to 30 seconds, can run in it.

## 7. Phase C

| # | Check | W | Reads | Answers | Could not look | Repair | Lines |
|---|---|---|---|---|---|---|---|
| 62 | `webhook_responsive` | C | `/health` of the signal receiver on the machine's own address, port 5000, without the secret | PASS for 200 and 401; else FAIL | FAIL | — | SIG L17-42 |
| 63 | `signals_arrived` | W | `signals_received` from `/metrics` | 1 and more: PASS; 0: WARN | WARN | — | SIG L45-63 |
| 64 | `webhook_backpressure` | W | `queue_depth` and `queue_capacity` from `/metrics` | WARN at 90 % and more, else PASS | SKIPPED | — | SIG L66-82 |

- RC-S037 FACT: row 62 shows that the receiver answers on the machine itself. The way from outside (public address, tunnel, firewall) and the scanners are not tested; the text says "signals can arrive" (SIG L38). The A06 side is recorded in A06 CK-10 and WI-08.
- RC-S038 FACT: row 64 can never warn. HCS sets both queue fields to 0 and takes further numbers from SPR `get_runtime_metrics` (HCS L137-155, L251-257; MAIN L4074-4077); that function returns neither field (SPR L683-738). With capacity 0 the comparison at SIG L78 is false, and the answer is "webhook queue 0/? (no backpressure)". The receiver itself knows its queue: its answer to a request with the secret holds size and capacity (`signals/webhook_receiver.py` L394-404). Recorded in A06 WD-13.
- RC-S039 FACT: row 63 counts signals of the day in the database through `/metrics`. Because of RC-S032 a failed query looks like "no signals received yet".
- RC-S040 FACT: ports 5000 and 8080 are fixed in the code (ENG L29-30; SIG L17). The receiver's port is a setting (SYC L335, 5000 at the baseline); the health server's port is fixed in MAIN (L4075). A02 K-11 holds the settings side.
- RC-S041 FACT: a healthy receiver without signals gives `READY_WITH_WARNINGS` for Phase C. The last sample decides (PF-S009), so a receiver that failed during the watch and answers at the end is PASS, with no trace of the failure in the report.

## 8. What the checks do with failure and absence

- RC-S042 FACT, by the tables: 26 of the 64 rows do not answer FAIL when they could not look. In Phase A rows 1, 4, 17 (no date), 18 (error of the call), 19 to 23, 30, 32, 40 to 44, 48, 51 and 52 answer WARN, SKIPPED or PASS (19 rows); in Phase B rows 56 to 58, 60 and 61 (five); in Phase C rows 63 and 64. A phase whose inputs are missing is therefore not always critical.
- RC-S043 FACT: of these 26, the weight is CRITICAL for 15: rows 1, 4, 17 to 22 and 40 to 42 in Phase A and rows 56, 58, 60 and 61 in Phase B.
- RC-S044 FACT: the checks change nothing outside their repairs, with two exceptions: row 18 stores the first address, and row 14 takes and releases the write lock. Rows 4, 18 and 20 to 23 contact outside services: a time server, two address services and the broker.
- RC-S045 FACT: with a session, one Phase A makes four calls to the broker: profile, margins twice (rows 21 and 22), orders. No limiter is used and none is shared with the trading program (A04 RL-06). No row asks for historical data.

- RC-S046 FACT: some texts carry data of the account or the machine: row 18 the public address, row 20 the broker's user identifier, row 22 the cash, rows 56 and 57 the opening amount and the margin (BRK L271-283, L319, L383-393; ENG L180-189, L292-306). They stand in the screen text and so in the log, and in the messages of a phase that is sent. No value is written here.
- RC-S047 FACT, order and repair: only the check that was repaired is run again (AFX L150). Row 15 stands before row 16, and row 11 before row 13. When the token file is missing, row 15 is FAIL with weight CRITICAL, row 16 may create the file and be AUTOFIXED, and Phase A is `CRITICAL_FAILURE` all the same. The declared clean-up removes the token file every day at 05:00 (CRON L43; A04 TT-27), so after a failed refresh of 08:15 the file is missing, not old. For row 11 see RC-S008.

## 9. Unknown

- RC-U01 UNKNOWN / NOT ESTABLISHED: the values that the checks met on the machine: memory, disk, services installed, stored address, token and instrument dates, cash.
- RC-U02 UNKNOWN / NOT ESTABLISHED: whether delivery positions or resting orders were carried in the period, and how many critical results rows 41, 42 and 56 gave for them.
- RC-U03 UNKNOWN / NOT ESTABLISHED: whether `ntplib` and the broker package were installed for the interpreter of the declared line.

## 10. Points for the AUDIT

- RC-P01: the failure sentence of the address service is taken as an address (RC-S012), and a changed address is never stored (RC-S013).
- RC-P02: the broker session is older than the token repair; live broker checks can be SKIPPED all day (RC-S010, RC-S011, RC-S035).
- RC-P03: carried delivery positions give critical results in rows 41 and 56, and resting orders in row 42 of Phase B (RC-S023, RC-S024, RC-S033).
- RC-P04: a phase that is "ready with warnings" every normal day (RC-S015, RC-S019), so a warning carries little news.
- RC-P05: texts and names that promise more than the check does (RC-S005, RC-S016, RC-S019, RC-S020, RC-S027, RC-S029, RC-S030, RC-S032, RC-S037).
- RC-P06: limits written in the code and again elsewhere (rows 22, 27, 45; ports), and SKIPPED for a missing package (RC-S004).
- RC-P07: what no check covers: the soundness of the database, `analytics.db`, the tunnel, the price feed, the broker's own list of permitted addresses, the credential names of the broker (RC-S005, RC-S006, RC-S007, RC-S017, RC-S035).
- RC-P08: "could not look" as WARN or SKIPPED in checks of weight CRITICAL (RC-S043).
- RC-P09: a repair that succeeds and a phase that stays critical, because the check before it is not run again (RC-S047).
