# A12 evidence: end-of-day scripts, reconciliation reports and the next-session handoff

**Status:** DRAFT — Claude's A12 STUDY fieldwork (D-61, M2); not checked; not reviewed by ChatGPT; not approved.
**Date:** 2026-12-21
**Revision history:** First version, 2026-12-21: written by Claude from static reading of the baseline and of current broker web pages (D-61 D1, method M2).
**Purpose and scope:** The facts, with file and line references, of the six A12 scripts (functional logic only: `scripts/reconcile_positions.py`, `scripts/eod_cleanup.py`, `scripts/eod_verify.py`, `scripts/reconcile_pnl.py`, `scripts/eod_broker_reconcile.py`, `scripts/backfill_closure_source_w8.py`), their schedule as declared by A16, the chain of reconciliation reports, the 15:15 force close and its ownership (D-61 D3), the broker rules read for the close, the next-session handoff, and the cross-topic boundary table. Statement IDs SN-S001 onward. The in-process close is in `A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md` (EM-S) and the reconciler in `A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md` (RC-S).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 21-Dec-2026 from the local read-only clone with Read, grep, sed and read-only `git` commands; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Web pages read on 21-Dec-2026: the Kite Connect v3 documentation page "Portfolio", the Zerodha support article on the difference between holdings and positions, and the forum.kite.trade thread "Preparing to comply with SEBI's retail algo rules (Static IP, ratelimits, order types)". Project records: algocore_system `main` at `0d819dcec6f03fea1e6adb5a56dc632675e055bb` (written `0d819dc`), read only.
**Related documents:** the A12 STUDY (`A12_STUDY_2026-12-21.md`); the other A12 evidence files; the Decision Register, D-07, D-21, D-25, D-28 and D-61; the Master System Investigation Index, entries A01, A03, A04, A11, A12, A13, A15 and A16; the approved A01, A04, A10 and A11 records (cited by ID).

## 0. Conventions

- File abbreviations: RP `scripts/reconcile_positions.py`; EC `scripts/eod_cleanup.py`; EVF `scripts/eod_verify.py`; RPL `scripts/reconcile_pnl.py`; EBR `scripts/eod_broker_reconcile.py`; BF `scripts/backfill_closure_source_w8.py`; SS `core/state_store.py`; SCH `core/schema.sql` (the base schema; migrations are A03's); CFG `config/system_config.yaml`; CL `core/config_loader.py`; CRG `config/cron_registry.yaml`; CRT `deploy/cron/trading-system.cron`; MAIN `main.py`; OM `broker/order_monitor.py`; ZA `broker/zerodha_adapter.py`; KS `capital/kill_switch.py`; TW `deploy/token_watcher.sh`; ORC `orders/order_reconciler.py`; OP `orders/order_placer.py`; EOD and MIS as in the EM file. "L" is a line of the file named; all lines are at `970aabf`.
- Labels and boundaries as in the EM file, section 0. In addition: A01 owns the process lifecycle and the service self-exit, A13 the kill-switch state, its startup clears and the HALT start, A16 the schedule declarations and the heartbeat wrapper, A15 the downstream reports, A14 the notifier. Their code is cited at the interface only.
- Credentials: types and locations are named; no value is written. The literal account identifier used as a default in RP and passed in CRG, and the machine paths in CRT, are not reproduced.
- The paper-mode branches of RP, RPL, EVF and EBR are not studied (live-only, project rule 9).
- A statement marked "FACT (web, 21-Dec-2026)" reports what a broker page says today; it does not prove what applied on a past legacy date.

## 1. The schedule of the scripts (A16 declarations, cited)

- SN-S001 FACT: CRG L439-497 declares four of the six scripts: `reconcile_positions` at 15:45, `eod_cleanup` at 15:50, `eod_verify` at 15:55 and `eod_broker_reconcile` at 15:58, Monday to Friday (cron expressions "45 15 * * 1-5" to "58 15 * * 1-5"), each with `market_day_only: true`, `monitored: true` and `enabled: true`; `critical` is true for three of them and false for `eod_cleanup`. The `reconcile_positions` entry passes `--account` with a literal account identifier (not reproduced).
- SN-S002 FACT: CRT L96-106 holds the same four entries; each changes to the deployment directory and exports the deployment environment file (`.env`, name only) before it runs the script (paths not reproduced).
- SN-S003 FACT: RPL and BF appear in neither CRG nor CRT (0 matches in each file at `970aabf`). RPL's docstring still says "Run by cron at 16:15 IST" (RPL L9), SCH's comment says `pnl_reconciliation` is "Written by scripts/reconcile_pnl.py at 16:15 IST" (SCH L841), and EVF's docstring calls RPL "un-cronned" (EVF L16-18).
- SN-S004 FACT: cron entry points: RP `_cron_main` (L437-451) and EC `_cron_main` (L307-324) skip a non-trading day and wrap `main` in `HeartbeatTimer(name, alert=True)`; EVF (`_cron_main` L244-258) and EBR (`_cron_main` L461-475) skip a non-trading day and call `record_heartbeat` inside `main` (EVF L231-232, EBR L422-424) on every completed run, whatever the verdict. The comments of EVF and EBR say `skip_if_non_trading_day` "FAILS OPEN (weekday fallback on any calendar error)" (EVF L249, EBR L466). RPL has only an `if __name__ == "__main__"` entry (RPL L396): no holiday skip and no heartbeat.
- SN-S005 FACT: post-close jobs declared after 15:58 include `wal_checkpoint` 16:00, `daily_report` 16:05 and `system_manager_eod` 18:45 (CRG L502-504, L542-544, L713-715); they belong to A03, A15 and A16 and are not studied here. RP places itself "before EOD report" (RP L9), EC "after square-off, before EOD report" (EC L11) and EVF "after cleanup, before the report" (EVF L7).
- SN-S006 FACT: no A12 script reads `eod_squareoff_log` or any other marker of the in-process close (search of `scripts/*.py`: the only match is `scripts/backup_restore_drill.py`, an A03 script); EBR's docstring says it exists to verify the day "even if trading-system.service was DOWN at 15:17" (EBR L4-8).

## 2. reconcile_positions.py (15:45)

- SN-S010 FACT: credentials (RP L80-139): with an account identifier, the per-account API-key environment variable named in the account registry file (`config/accounts.csv`, not opened) and the access token from the token file under `data_store/session`; with an empty identifier, the generic environment variables `ZERODHA_API_KEY` and `ZERODHA_ACCESS_TOKEN`, which RP's own docstring says "are never set in this deployment" (RP L86-88). The `--account` default is a literal identifier (RP L67-72; not reproduced).
- SN-S011 FACT: a live current-day run without `--date` returns 0 without any comparison when `is_broker_api_available` (with the holiday set) says the broker API is unavailable (RP L356-365).
- SN-S012 FACT: broker side (RP L141-175): `kite.positions()["net"]`, rows with quantity not 0, as `{tradingsymbol: quantity}`; no product filter; when one symbol has rows in two products the last row read is kept.
- SN-S013 FACT: system side (RP L176-199): trades in OPEN or PARTIAL with `SUBSTR(created_at,1,10) <= date` and `qty_filled > 0`, signed plus for "LONG" and minus otherwise, summed per symbol, all products. Trades in EXITING, PENDING_FILL or CLOSED_MANUAL are not counted.
- SN-S014 FACT: per symbol (RP L256-298): broker only gives ORPHAN_AT_BROKER, system only MISSING_AT_BROKER, both with different quantities QTY_MISMATCH, else OK; each non-OK result gets a CRITICAL log line; every result is inserted into `position_reconciliation` with a plain INSERT (RP L327-345). The docstring lists three statuses and "CRITICAL alert" (RP L11-14); the notifier call uses severity "ERROR" and the title "POSITION RECONCILIATION MISMATCH" (RP L300-315).
- SN-S015 FACT: a broker fetch failure returns one result (symbol "ALL", broker quantity None, system quantity = the number of system symbols, status "ERROR") without inserting a row and without a notifier call (RP L244-254); SCH's comment lists ERROR among the stored statuses (SCH L909, L917).
- SN-S016 FACT: `position_reconciliation` has an autoincrement key and no unique constraint on date and symbol (SCH L911-921); a second run on the same date adds a second set of rows.
- SN-S017 FACT: exit codes: 2 when any status is neither OK nor ERROR, 1 when any status is ERROR or on a configuration, store, credential or unexpected error, else 0 (RP L366-434); the HeartbeatTimer wrapper receives that code (RP L437-451).

## 3. eod_cleanup.py (15:50)

- SN-S020 FACT: step 1 (EC L105-127): `signals` in PROCESSING dated before today are set EXPIRED.
- SN-S021 FACT: step 2 (EC L130-169): `orders` in OPEN, SUBMITTED, PENDING or TRIGGER_PENDING placed before today whose trade is CLOSED, CLOSED_MANUAL, CANCELLED or FAILED, or which have no trade, are set CANCELLED locally; no broker call is made; today's rows are untouched. The dry-run count (EC L138) omits the trade-status condition, so its preview can exceed what the run changes.
- SN-S022 FACT: step 3 (EC L172-189): `smart_tgt_state` rows whose trade is not OPEN or PARTIAL are deleted (an EXITING trade's row included).
- SN-S023 FACT: step 4 (EC L211-272): signal fingerprints in EXPIRED, DUPLICATE or matching GLOB 'REJECTED*', older than the retention cutoff and with no linked trade, are deleted children-first in batches of 2000; the retention is CFG `eod_cleanup.signal_retention_days` 90 (CFG L481-484; CL L1984). EC's docstring says ">7 days" (EC L9).
- SN-S024 FACT: step 2 writes `updated_at = datetime('now','localtime')` (EC L149, L161): the database host's local zone, not the application's IST clock (the host zone is A01's and A17's; A01 group D).

## 4. eod_verify.py (15:55)

- SN-S030 FACT: EVF reads only the local database: trades in OPEN or PARTIAL created today (EVF L118-121), `orders` with status exactly 'PENDING' placed today (EVF L125-128) and the latest `pnl_reconciliation` row of the date (EVF L80-98); no broker call is made. Its docstring says it "confirms all positions closed, orders settled" (EVF L5-6).
- SN-S031 FACT: P&L (EVF L65-98): no row, a NULL broker P&L or a NULL variance gives NOT_CHECKED; a query error gives NOT_CHECKED; a variance above 100.0 (EVF L55) gives DIVERGENCE; otherwise VERIFIED.
- SN-S032 FACT: verdict (EVF L144-153): open trades, pending orders or DIVERGENCE give ISSUES_FOUND; otherwise NOT_CHECKED gives PENDING; otherwise VERIFIED; the row is written with INSERT OR REPLACE into `eod_verification` (EVF L159). SCH's comment lists only VERIFIED and ISSUES_FOUND for that column (SCH L1011).
- SN-S033 FACT: the Telegram summary is sent with `send_info` for every verdict, ISSUES_FOUND included (EVF L209-226); the exit code is 2 for ISSUES_FOUND, else 0 (EVF L241).
- SN-S034 FACT: EVF's docstring says the P&L source is filled only by a broker feeder ("reconcile_pnl un-cronned / P1 not yet authoritative → 0 rows today"), so "today the honest live verdict is P&L NOT CHECKED → overall PENDING" (EVF L16-18).
- SN-S035 INTERPRETATION (from SN-S001, SN-S003 and SN-S056): the only scheduled writer of `pnl_reconciliation` is EBR, three minutes after EVF; so a scheduled live EVF run finds no row for the date and records PENDING or ISSUES_FOUND, never VERIFIED, unless a manual run had already written a row.
- SN-S036 FACT: the open-trade count has no product filter, so a delivery trade opened today and carried by design (EM-S048) counts as an issue; trades in EXITING, trades created on earlier days and orders in OPEN, SUBMITTED or TRIGGER_PENDING are not counted (EVF L118-128).

## 5. reconcile_pnl.py (not scheduled)

- SN-S040 FACT: credentials come from the generic environment variables `ZERODHA_API_KEY` and `ZERODHA_ACCESS_TOKEN` (RPL L99-100), the variables RP's docstring says are never set in this deployment (SN-S010).
- SN-S041 FACT: broker P&L = the sum of `realised` over `kite.positions()["day"]`, all symbols and products (RPL L87-127); system P&L = `SS.get_today_closed_pnl(date)`: the sum of `net_pnl` of CLOSED and CLOSED_MANUAL trades by the IST date of `COALESCE(exit_time, updated_at)` (RPL L151; SS L3194-3230).
- SN-S042 FACT: variance = abs(broker − system) (RPL L210); up to 10 is OK, up to 100 VARIANCE_MINOR, above VARIANCE_MAJOR (RPL L47-48, L221-240); a broker fetch failure writes an ERROR row (RPL L187-207); rows are written with `upsert_pnl_reconciliation`, an INSERT OR REPLACE on a table whose `date` is UNIQUE (SS L3232-3255; SCH L844-853).
- SN-S043 FACT: the soft kill for VARIANCE_MAJOR runs only when a kill switch is passed (RPL L273-285); `main` passes `kill_switch=None` with the comment "standalone: log CRITICAL, manual intervention" (RPL L366), so the docstring's SOFT_KILL (RPL L16, L25) does not happen.
- SN-S044 FACT: exit 2 on VARIANCE_MAJOR, 1 on an error, else 0 (RPL L373-393).

## 6. eod_broker_reconcile.py (15:58, shadow)

- SN-S050 FACT: EBR's docstring: a "Broker-authoritative EOD reconcile" run as a "STANDALONE cron job with its OWN creds" (EBR L4-8); "DETECT + VERIFY + ALERT ONLY", writing only its own outputs (EBR L23-25); exit "0 = ran (verdict recorded, incl. ISSUES/UNVERIFIED); 1 = script error" (EBR L35).
- SN-S051 FACT: CFG `eod_reconcile.authoritative` false ("SHADOW default ... gates nothing") and `pnl_tolerance` 100.0 (CFG L477-479). The summary goes out with `send_info` unless EBR is authoritative and the verdict is not VERIFIED, which uses `send_alert(level="CRITICAL")` (EBR L410-420).
- SN-S052 FACT: credentials: RP's `_resolve_credentials` with the primary account from the account registry file (EBR L376-384, L432-438); a failure leaves every broker field None (EBR L381-383).
- SN-S053 FACT: broker gather (EBR L216-246), three independent reads: `positions()` gives `net` as `{tradingsymbol: quantity}` for quantity not 0 and the day realised P&L as the sum of `realised` over `day`; `orders()` gives the count of the account's orders in OPEN, TRIGGER PENDING, AMO REQ RECEIVED, MODIFY PENDING or PUT ORDER REQ RECEIVED; `margins(segment="equity")["net"]`.
- SN-S054 FACT: local gather (EBR L249-282): open positions from `SS.get_all_open_trades()` (OPEN or PARTIAL, all products; SS L1432) signed by direction and summed per symbol; the "pending order count" is the number of rows of `SS.get_pending_intraday_orders()`, which returns trades in PENDING_FILL with an MIS or CO ENTRY order (SS L1015-1039); realised = `get_today_closed_pnl(date)`; `position_recon_issue` = any `position_reconciliation` row of the date whose status is neither OK nor empty. Each read failure is passed silently and leaves the default (empty, 0 or False).
- SN-S055 FACT: verdict (EBR L108-202): positions ISSUES when a symbol's broker and local quantities differ or `position_recon_issue` is set; orders ISSUES when the broker count differs from the local count; P&L ISSUES when the absolute difference exceeds the tolerance; a None broker field makes its dimension UNVERIFIED; LEDGER is VERIFIED when `invariant_ok`; MARGIN is NOT_CHECKED unless the margin is reliable and read; overall UNVERIFIED when a required dimension (positions, orders, P&L) is UNVERIFIED, else ISSUES when any counted dimension is ISSUES, else VERIFIED.
- SN-S056 FACT: `persist` (EBR L288-313): INSERT OR REPLACE into `eod_broker_reconciliation` (SS L3269) with the verdict, `eod_verify_status` and `mismatch`; when the day realised P&L was read, `upsert_pnl_reconciliation` with status "OK" (P&L VERIFIED) or "VARIANCE", under the comment "Subsume reconcile_pnl" (EBR L304-313). SCH's status list for `pnl_reconciliation` has no "VARIANCE" (SCH L842, L850).
- SN-S057 FACT: `_local_capital_snapshot` (EBR L441-458) returns `(True, total)` on success and `(True, 0.0)` on an exception, with the comment that a readable ledger is treated as OK and "a deeper reserved/used invariant audit" is left to CHECK7; so `invariant_ok` is always True and LEDGER is always VERIFIED, while the docstring and SCH call LEDGER the "fm_ledger 3-balance invariant" (EBR L18; SCH L1515).
- SN-S058 FACT: `margin_reliable_now` is true only from 09:00 to 15:45 (EBR L60-61, L205-209); at the scheduled 15:58 it is false, so MARGIN is NOT_CHECKED in every scheduled run, as the docstring says (EBR L19-21).
- SN-S059 FACT: `mismatch` (EBR L291-295, L392-402): `eod_verify_status` is read from `eod_verification`; `ev_clean` is true only for "VERIFIED"; `mismatch = int(p1_clean != ev_clean)`, None when EVF wrote no row.
- SN-S060 INTERPRETATION (from SN-S035 and SN-S059): a scheduled EVF row is PENDING or ISSUES_FOUND, so `ev_clean` is false and `mismatch` is 1 on every day EBR is VERIFIED and 0 on every day it is not; the shadow comparison reflects EVF's construction, not agreement on positions.
- SN-S061 INTERPRETATION (from SN-S053 and SN-S054): the orders dimension compares two different things: every open order of the account returned by `orders()` (human orders included) and the number of intraday trades still waiting for an entry fill, which is normally 0 after the 15:17 square-off; so any open order at the broker at 15:58 makes the dimension ISSUES.
- SN-S062 FACT: `main` returns 0 after every completed run, whatever the verdict (EBR L337-430); EBR has no HeartbeatTimer wrapper (SN-S004).

## 7. backfill_closure_source_w8.py (one-shot, not scheduled)

- SN-S070 FACT: BF is the third writer of `trades.closure_source`, with CHECK1 and `OrderManager.close_trade` (RC-S024): for trades in CLOSED_MANUAL with exactly one distinct own exit leg (SL, TGT or EOD) in COMPLETE, it writes OWN_SL, OWN_TGT or OWN_EOD through `SS.set_trade_closure_axes`, the COALESCE-guarded setter, and leaves `exit_mechanism` NULL (BF L72-92, L111-122, L240-247).
- SN-S071 FACT: safety structure (BF L95-316): arguments are parsed before any database is opened; the default is a dry run and `--commit` writes; it refuses when `trades.closure_source` is absent (schema v45), when a trade has two different COMPLETE exit legs, or when the backup fails its integrity check or holds no trades; the order is backup (SQLite backup API, to `backups/pre_w8_backfill_<stamp>.db` beside the database, BF L134), write, receipt, verify; `--revert-file` is handled before the `--commit` test, so it writes without `--commit`, and resets to NULL only rows whose recorded earlier value was NULL (BF L195-196, L299-316).
- SN-S072 FACT: the database is fixed to `data_store/trading_system.db` under the repository root, with no `--db` option (BF L66, L95-109).
- SN-S073 HISTORICAL: the docstring says "NOT RUN. WRITTEN FOR REVIEW ... it is Rama's decision, not mine" (BF L4-6) and reports measurements "against production" of 27-Jul: 41 CLOSED_MANUAL rows, 35 with exactly one own COMPLETE leg (EOD 22, SL 9, TGT 4), "every CRITICAL 'RMS/MANUAL CLOSE' alert ever sent was one of those", and 6 rows to stay NULL (BF L8-34). No surviving evidence in the baseline shows these figures or whether the script ran (SN-U02).
- SN-S074 FACT: the docstring says no canonical mapping from order type to `exit_mechanism` exists in the codebase (BF L36-41); CHECK1 does not write `exit_mechanism` either (RC-S017).
- SN-S075 INTERPRETATION: the docstring's account of CRITICAL "RMS/MANUAL CLOSE" alerts on the system's own exits agrees with the mechanism read in RC-S023; the figures themselves stay HISTORICAL (SN-S073).

## 8. The 15:15 force close: mechanics and ownership (D-61 D3)

- SN-S080 FACT: CFG `circuit_breaker.force_close_time` is "15:15", commented "force-cancel all pending entries + close all positions at this IST time" (CFG L738-740; CL default "15:15", CL L1854-1861). MAIN passes the time and `_make_force_close_cb(kill_switch, notifier, mode_label)` to the order monitor (MAIN L3009-3010).
- SN-S081 FACT: `OrderMonitor._check_force_close` (OM L794-867), called once per poll cycle (OM L614-615): once per calendar day (in-memory `_force_close_fired_date`), at or after the time, it cancels every tracked leg in the snapshot except SL, TGT and EOD legs, marks each cancelled leg CANCELLED and untracks it (a failed cancel gives a CRITICAL log line), then calls the callback. Untracked orders are not seen; the date is not persisted, so a restart after 15:15 fires it again (A04 MO-17; OIR A04-23).
- SN-S082 FACT: the callback (MAIN L688-724) logs CRITICAL "soft_kill, EOD squareoff handles positions", calls `kill_switch.soft_kill(reason="circuit_breaker_force_close_15:15", triggered_by="order_monitor")` and sends a WARNING alert saying pending entry orders were cancelled, "EOD squareoff closes INTRADAY (MIS/CO) positions at 15:17" and delivery is "carried by design"; a comment records why the earlier "will close all positions" wording was removed. No position is closed at 15:15 (A04 MO-17).
- SN-S083 FACT: on a day the force close fired before 15:17, the kill switch is active when EOD fires, so EOD skips its own soft kill and, not having set one, does not resume (EM-S047); KS lists "circuit_breaker_force_close_15:15" and "EOD_SQUAREOFF" as `SCHEDULED_KILL_REASONS` (KS L119-125). INTERPRETATION: after a normal close the kill stays SOFT_KILL with the force-close reason for the rest of the day; EOD's resume (EOD L536-544) acts only on a day the force close had not fired before 15:17 (for example the time unset or the monitor not yet polled).
- SN-S084 INTERPRETATION (ownership): the 15:15 mechanics (cancel of tracked entry legs once a day) are A04's (OM; A04 MO-17), and the callback, its kill reason and the kill state are A13's; A12 owns only the effect on the close: the soft kill held from 15:15, EOD's skip-and-no-resume rule (EM-S047) and the next-session clear (SN-S110, SN-S111). The CFG comment "close all positions" (SN-S080) does not match the code, which closes none.

## 9. Broker rules read for the close

- SN-S090 FACT: ZA `place_order(..., market_protection=None)` omits the field from the request when it is None (ZA L519-535); a value that is given must be a number from 0.1 to 10.0 percent (ZA L231-246, L2116-2137). Among the A12 paths only MIS passes it (EM-S027); EOD exits and promotions (EM-S056, EM-S059), the emergency close, the G5b breach exit and the oversell and flatten covers (RC-S033, RC-S050, RC-S055) pass none.
- SN-S091 FACT (web, 21-Dec-2026): the forum.kite.trade thread named in the header, opening post dated 25-Mar-2026: from 1 April "Market orders will require market protection. Orders placed with market protection set to "0" will be rejected. This includes SL-M orders", "mandated by the exchanges for all algo orders"; a reply dated 27-Mar-2026: market orders "must include a non-zero market protection value, otherwise they will be rejected starting April 1", across all APIs and SDKs. The page does not label the authors' roles.
- SN-S092 HISTORICAL: ORC's T2 comment records that on 03-Sep the emergency exit was rejected eight times in 111.4 s with "Market orders without market protection are not allowed via API." (ORC L2712-2719); OP's docstring cites a 15-Jun rejection with the same text for SL-M orders (OP L134-139); the T2 classifier treats the text as TERMINAL (RC-S050).
- SN-S093 INTERPRETATION (from SN-S090 to SN-S092): a MARKET order sent without the field on or after 1-Apr-2026 is rejected under the broker rule as published, and the legacy code itself records such rejections; whether each path in SN-S090 was rejected on a given day is UNKNOWN / NOT ESTABLISHED (SN-U03).
- SN-S094 FACT (web, 21-Dec-2026): the Kite Connect v3 "Portfolio" page: positions contain derivatives and intraday equity; "`net` is the actual, current net position portfolio" and "`day` is a snapshot of the buying and selling activity for that particular day"; "Equity positions carried overnight move to the holdings portfolio the next day". The Zerodha support article: delivery purchases appear in Positions during the trading day and shares "appear under Holdings starting from T+1 day".
- SN-S095 INTERPRETATION (from SN-S012, SN-S013, SN-S053, SN-S054 and SN-S094): RP and EBR compare local OPEN and PARTIAL trades of every product with `positions()["net"]` only, and neither reads holdings (0 matches for "holdings" in RP and EBR); a delivery trade opened on an earlier day is then in holdings, not in `net`, so on every later day it stays open RP records MISSING_AT_BROKER and EBR a positions difference; a human position records ORPHAN_AT_BROKER.
- SN-S096 OPEN QUESTION: whether the broker's `realised` (SN-S041, SN-S053) and the local `net_pnl` are on the same basis: the local value is gross P&L minus charges (`OrderManager.close_trade`, `orders/order_manager.py` L613, A10's file; CHECK1's write passes the fund manager's net P&L, ORC L1386-1397), while the pages read do not say whether `realised` is before or after charges.

## 10. The report chain and its dependencies

- SN-S100 FACT (from the statements cited): readers and writers of the close, in time order:

| Time (CRG) | Job | Reads | Writes | Statements |
|---|---|---|---|---|
| 15:03, 15:06 | MIS passes (in process) | broker MIS positions, local resting legs | broker orders only (no `orders` row) | EM-S018, EM-S027, EM-S029 |
| 15:15 | force close (in process) | tracked legs | `orders` status of cancelled entry legs; kill state | SN-S081, SN-S082 |
| 15:17 | EOD square-off (in process) | local intraday trades, broker positions | `orders` rows (leg EOD), `eod_squareoff_log`, `trades.exit_reason` on failure | EM-S041, EM-S056, EM-S062 |
| 15:45 | RP | broker `net`, `trades` | `position_reconciliation` | SN-S012 to SN-S016 |
| 15:50 | EC | `signals`, `orders`, `trades`, `smart_tgt_state` | the same, and fingerprint tables | SN-S020 to SN-S023 |
| 15:55 | EVF | `trades`, `orders`, `pnl_reconciliation` | `eod_verification` | SN-S030 to SN-S032 |
| 15:58 | EBR | broker positions, orders, margins; `trades`, `position_reconciliation`, `eod_verification`, `fm_ledger` | `eod_broker_reconciliation`, `pnl_reconciliation` | SN-S053 to SN-S056 |
| manual | RPL | broker `day`, `trades` | `pnl_reconciliation` | SN-S041, SN-S042 |
| manual | BF | `trades`, `orders` | `trades.closure_source`, a backup file, a receipt file | SN-S070, SN-S071 |

- SN-S101 INTERPRETATION: the chain depends on its order: EBR uses RP's rows and EVF's status, while EVF reads a P&L row that is written after it (SN-S035); a failed RP broker read leaves no row, so EBR then has no RP evidence and raises nothing from it (SN-S015, SN-S054).
- SN-S102 FACT: EC runs before EVF but cancels only orders placed before today (SN-S021), so today's leftover local orders are seen by EVF only when their status is exactly 'PENDING' (SN-S036).
- SN-S103 INTERPRETATION (from SN-S004, SN-S014, SN-S033 and SN-S051): in the shipped configuration a position difference after the close is notified above INFO only by RP (ERROR); EVF sends INFO even for ISSUES_FOUND and records a heartbeat; EBR sends INFO in shadow and returns 0; a failing RP or EC run is reported through HeartbeatTimer, a failing EVF or EBR run only by a missing heartbeat (the drift check is A16's).

## 11. The next-session handoff

- SN-S110 FACT (A13 code, interface): at boot MAIN calls `kill_switch.clear_stale_state(today)` (MAIN L2257-2260), which clears any kill, soft or hard and of any reason, triggered on an earlier calendar date and audits the clear (KS L315-365), then `auto_clear_scheduled_kill()` (MAIN L2262-2265), which clears a same-day kill only when its reason is scheduled, it is not a HARD_KILL and no trade is OPEN, PARTIAL or PENDING_FILL of any product (a count error counts as one) (KS L366-441). A kill still active then gives the HALT scenario, and without `--resume` `main` returns 4 (MAIN L2268-2290).
- SN-S111 INTERPRETATION (from SN-S083 and SN-S110): the force-close soft kill is cleared at the next day's boot; a same-day restart after 15:15 while a carried delivery trade is open keeps the kill and stops in HALT (exit 4) until a manual `--resume`.
- SN-S112 FACT: TW's exit-code contract (A04 owns TW; A13 cites its restart contract): exit 0 "clean EOD / holiday" is restarted only if the clean exit was on an earlier day; exit 4 "HALT (kill switch active)" is not restarted if it halted today and gets one start attempt if it halted on an earlier day (TW L6-14).
- SN-S113 FACT (A01 code, interface): the service ends its day through the A01 self-exit: at or after `trading_hours.service_window_end`, with no HARD_KILL flatten in progress, and when no position requires the service; a cleanly identified delivery carry does not hold it, an intraday survivor or an unresolved identity does, and on a read failure it falls back to the product-blind count of OPEN, PARTIAL and PENDING_FILL trades (MAIN L1040-1327; A01 STUDY 7.5 and 9.3). The docstring notes that EXITING trades are not in that count (MAIN L1258-1262).
- SN-S114 INTERPRETATION (from SN-S113, EM-S067 and RC-S071): a trade that MIS or EOD exited but that is still OPEN locally counts as an intraday survivor and holds the service up until the reconciler closes it.
- SN-S115 FACT: state lost at a restart: the order monitor's force-close date (SN-S081), the MIS pass flags and results (EM-S016) and the CHECK9 block list (RC-S048); state kept: the kill state in `kill_switch_state` (KS L32-34), `eod_squareoff_log` with EOD's restart recovery (EM-S064) and the MIS blocklist file with a one-day TTL (EM-S070).
- SN-S116 FACT: the boot order for a new session: `eod.post_wire_init()` with the restart recovery (EM-S064, EM-S065), the startup `reconcile_once()`, `sweep_stale_orders()` (RC-S003, RC-S067), then `order_reconciler.start()` with its one-time CNC overnight check (RC-S066).
- SN-S117 FACT: day-boundary resets by A12 code: EOD resets the fund manager's daily P&L at each fire (EM-S041); EC deletes SmartTgt state of trades not OPEN or PARTIAL (SN-S022); earlier-day local orders still active are set CANCELLED by EC at 15:50 (SN-S021) and by the boot sweep (RC-S067), in both cases without a broker check.
- SN-S118 FACT: carried positions: EOD selects only trades with an intraday ENTRY product (EM-S048), MIS only broker MIS positions (EM-S018), and the force-close alert calls delivery "carried by design" (SN-S082); the next session's protection of a carried delivery trade is A11's, and the startup check RC-S066 only warns about CNC positions with no open trade.

## 12. Cross-topic boundary table

| Area | Owner | What A12 records | Pointer |
|---|---|---|---|
| Adapter order fields (`market_protection`, variety), position and order reads | A04 | which A12 paths pass `market_protection`; product and symbol keys used | SN-S090; EM-S049; RC-S007 |
| Order monitor polling, terminal handling, 15:15 cancel | A04 | the 15:15 effect on the close | SN-S081 to SN-S084; EM-S043 |
| Token watcher restart contract | A04 (file), A13 (contract) | exit 0 and exit 4 handling | SN-S112 |
| Store queries and schema, migrations, host time zone for `localtime` | A03 | the tables and queries the close uses | SN-S016, SN-S024, SN-S042; EM-S044 |
| Per-position protection, SmartTgt, delivery GTT, A11 exits | A11 | interactions of square-off with protective legs | EM-S029; RC-S069 to RC-S071; SN-S118 |
| Entry placement and in-flight recovery | A10 | the recovery prepass not wired | RC-S064 |
| Fund manager, capital checks G3 and CHECK7, the drift ladder (`capital/drift_handler.py`) | A09 | the calls made at the close | EM-S041; RC-S059, RC-S061; SN-S057 |
| `net_pnl` at the close (`orders/order_manager.py`) | A10 (file), A11 (exits) | the basis of the P&L comparisons | SN-S096 |
| Kill switch, scheduled kill reasons, startup clears, HALT | A13 | the soft kills set at the close and their clear | EM-S047; SN-S083, SN-S110, SN-S111 |
| Process lifecycle and service self-exit | A01 | positions that hold the service up | SN-S113, SN-S114 |
| Cron declarations, heartbeat wrapper, drift check | A16 | the four declared jobs and two undeclared scripts | SN-S001 to SN-S004 |
| Daily report and later EOD jobs | A15, A16 | none (downstream) | SN-S005 |
| Notifier tiers | A14 | the levels used by A12 code | SN-S014, SN-S033, SN-S051; EM-S012 |

## 13. UNKNOWN / NOT ESTABLISHED items of this file

- SN-U01: on which days the four scheduled jobs ran, failed or were skipped, and what they recorded (no runtime database or log in the baseline) (SN-S001, SN-S004).
- SN-U02: whether RPL or BF was ever run (SN-S003, SN-S073).
- SN-U03: whether MARKET exits without `market_protection` were rejected on particular days on or after 1-Apr-2026 (SN-S093).
- SN-U04: whether a same-day restart after 15:15 with an open delivery trade, or a HALT start, happened (SN-S111).
- SN-U05: the database host's time zone for `localtime` (SN-S024).

## 14. Points for the AUDIT from this file (no classification)

- SN-P01: RPL and BF unscheduled while docstrings and the schema comment describe a 16:15 cron job (SN-S003).
- SN-P02: RP's generic-credential fallback, the literal default account and the docstring "CRITICAL alert" against severity ERROR (SN-S010, SN-S014).
- SN-P03: RP's broker failure writes no row and sends no notice; duplicate rows on a re-run; symbol-keyed broker map (SN-S012, SN-S015, SN-S016).
- SN-P04: RP and EBR compare against `net` only: earlier-day delivery trades and human positions (SN-S095).
- SN-P05: EC's local cancels without a broker check, its wider dry-run count, its deletion of EXITING trades' SmartTgt state, the stale ">7 days" docstring and `localtime` (SN-S021 to SN-S024).
- SN-P06: EVF is local only against its docstring, PENDING by construction, INFO for ISSUES_FOUND, only status 'PENDING' counted, no product filter (SN-S030 to SN-S036).
- SN-P07: RPL's soft kill never wired and its generic credentials (SN-S040, SN-S043).
- SN-P08: EBR's LEDGER always VERIFIED, MARGIN always NOT_CHECKED at 15:58, an orders dimension comparing unlike counts, a shadow mismatch fixed by EVF's construction, exit 0 and INFO in shadow, "VARIANCE" outside the schema list (SN-S055 to SN-S062).
- SN-P09: BF fixed to the live database; its HISTORICAL figures and the unmapped `exit_mechanism` (SN-S072 to SN-S074).
- SN-P10: the force-close soft kill held after EOD and EOD's resume reached only on days without a force close; the CFG comment "close all positions" (SN-S080, SN-S083, SN-S084).
- SN-P11: MARKET exits without `market_protection` against the published broker rule (SN-S090 to SN-S093).
- SN-P12: the basis of the P&L comparisons (SN-S096).
- SN-P13: the order dependency of the report chain and the alert levels after the close (SN-S101, SN-S103).
- SN-P14: a same-day restart with an open delivery trade ends in HALT (SN-S111).
