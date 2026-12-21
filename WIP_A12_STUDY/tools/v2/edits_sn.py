EDITS = [
("""**Status:** DRAFT — Claude's A12 STUDY fieldwork (D-61, M2); not checked; not reviewed by ChatGPT; not approved.""",
 """**Status:** DRAFT — Claude's A12 STUDY fieldwork (D-61, M2); checked by an independent helper (helper B); not yet formally reviewed by ChatGPT; not approved."""),
("""**Revision history:** First version, 2026-12-21: written by Claude from static reading of the baseline and of current broker web pages (D-61 D1, method M2).""",
 """**Revision history:** First version, 2026-12-21: written by Claude from static reading of the baseline and of current broker web pages (D-61 D1, method M2). Revision 1, 2026-12-21: corrected after the independent check (helper B, findings B-001 to B-022 and B-040 as they concern this file; helper A, findings A-016 and A-050 where they touch it) and ChatGPT's preliminary flags 6 and 7 (SN-S060, SN-S061); each finding was re-verified against the code before it was applied; new statement SN-S085, new items SN-U06 and SN-P15 to SN-P17; the commit IDs are written with 8 characters."""),
# SN-S001 (B-001)
("""- SN-S001 FACT: CRG L439-497 declares four of the six scripts:""", """- SN-S001 FACT: CRG L439-498 declares four of the six scripts:"""),
# SN-S004 (B-002, B-003)
("""The comments of EVF and EBR say `skip_if_non_trading_day` "FAILS OPEN (weekday fallback on any calendar error)" (EVF L249, EBR L466). RPL has only an `if __name__ == "__main__"` entry (RPL L396): no holiday skip and no heartbeat.""",
 """The comments of EVF and EBR say `skip_if_non_trading_day` "FAILS OPEN (weekday fallback on any calendar error)" (EVF L249-250, EBR L466). RPL has only an `if __name__ == "__main__"` entry (RPL L396-397): no `skip_if_non_trading_day` and no heartbeat. Like RP (SN-S011), its `main` returns 0 without a comparison on a live current-day run when `is_broker_api_available` with the holiday set is false: on weekends, on a Friday holiday, on Thursday from 17:30 before a Friday holiday and on Friday from 17:30 (RPL L315-324; MW `core/market_windows.py` L288-333); so a Monday-to-Thursday holiday is not skipped."""),
# SN-S005 (B-004)
("""- SN-S005 FACT: post-close jobs declared after 15:58 include `wal_checkpoint` 16:00, `daily_report` 16:05 and `system_manager_eod` 18:45 (CRG L502-504, L542-544, L713-715); they belong to A03, A15 and A16 and are not studied here.""",
 """- SN-S005 FACT: post-close jobs declared after 15:58 include `wal_checkpoint` 16:00 (A03), `daily_trade_review` 16:07 (A15) and `system_manager_eod` 18:45 (`scripts/system_manager.py`, A15) (CRG L502-513, L556-572, L713-715; CRT L108-109, L114-115, L144-145); `daily_report` 16:05 is declared but retired since 29-Aug-2026 (`enabled: false`, `monitored: false`; CRG L530-553) and has no CRT line. The declarations are A16's; the jobs are not studied here."""),
# SN-S015 (B-005)
("""- SN-S015 FACT: a broker fetch failure returns one result (symbol "ALL", broker quantity None, system quantity = the number of system symbols, status "ERROR") without inserting a row and without a notifier call (RP L244-254); SCH's comment lists ERROR among the stored statuses (SCH L909, L917).""",
 """- SN-S015 FACT: a broker fetch failure returns one result (symbol "ALL", broker quantity None, system quantity = the number of system symbols, status "ERROR") without inserting a row and without a notifier call inside `run_reconciliation` (RP L244-254); SCH's comment lists ERROR among the stored statuses (SCH L909, L917). `main` then returns 1 (RP L432-433), and under cron `HeartbeatTimer` records FAILED and sends a CRITICAL per-job alert, RP being `critical: true` in CRG (RP L443-449; `utils/cron_heartbeat.py` L140-171; `alerts/cron_alerts.py` L74-75, L86-87; A16's code at the interface)."""),
# SN-S017 (B-006)
("""exit codes: 2 when any status is neither OK nor ERROR, 1 when any status is ERROR or on a configuration, store, credential or unexpected error, else 0 (RP L366-434); the HeartbeatTimer wrapper receives that code (RP L437-451).""",
 """exit codes: 2 when any status is neither OK nor ERROR, 1 when any status is ERROR or on a configuration, store, credential or unexpected error, else 0 (RP L366-434); the HeartbeatTimer wrapper receives that code (RP L437-451). Under cron a non-zero exit gives a FAILED heartbeat and a per-job alert, CRITICAL for a critical job and ERROR for a non-critical one, and a successful run of a critical job an INFO alert (`alerts/cron_alerts.py` L86-91); so RP's mismatch (exit 2) is notified ERROR by RP itself and CRITICAL by the wrapper, which is how the docstring's "CRITICAL alert" (SN-S014) is met, and a failed EC run (`critical: false`, CRG L457) gives an ERROR job alert (EC L307-320). EVF and EBR use no HeartbeatTimer and get no job alert (EVF L244-257, EBR L461-474)."""),
# SN-S032 (B-007)
("""SCH's comment lists only VERIFIED and ISSUES_FOUND for that column (SCH L1011).""", """SCH's comment lists only VERIFIED and ISSUES_FOUND for that column (SCH L1010)."""),
# SN-S033 (B-008)
("""the exit code is 2 for ISSUES_FOUND, else 0 (EVF L241).""",
 """the exit code is 1 when the state store cannot be opened (EVF L198-202), 2 for ISSUES_FOUND, else 0 (EVF L241); `run_eod_verification` is called with no `try` (EVF L206), so an exception there ends the run before the summary and the heartbeat."""),
# SN-S034 (B-009)
("""- SN-S034 FACT: EVF's docstring says the P&L source is filled only by a broker feeder ("reconcile_pnl un-cronned / P1 not yet authoritative → 0 rows today"), so "today the honest live verdict is P&L NOT CHECKED → overall PENDING" (EVF L16-18).""",
 """- SN-S034 HISTORICAL: EVF's docstring (HONEST-VERIFY, 07-Jul) says the P&L source is filled only by a broker feeder ("reconcile_pnl un-cronned / P1 not yet authoritative → 0 rows today"), so "today the honest live verdict is P&L NOT CHECKED → overall PENDING" (EVF L10-18); a claim about runtime when it was written."""),
# SN-S043 (B-010)
("""so the docstring's SOFT_KILL (RPL L16, L25) does not happen.""",
 """so the docstring's SOFT_KILL (RPL L16, L25) does not happen; the VARIANCE_MAJOR row still stores the note "LARGE VARIANCE ... SOFT_KILL triggered." (RPL L230-235, L287-296)."""),
# SN-S052 (B-011)
("""a failure leaves every broker field None (EBR L381-383).""",
 """a failure leaves every broker field None (EBR L381-383). EBR also loads the deployment `.env` file itself at import (EBR L52-53; name only), besides the crontab line's export (SN-S002)."""),
# SN-S054 (B-012)
("""- SN-S054 FACT: local gather (EBR L249-282): open positions from `SS.get_all_open_trades()` (OPEN or PARTIAL, all products; SS L1432) signed by direction and summed per symbol; the "pending order count" is the number of rows of `SS.get_pending_intraday_orders()`, which returns trades in PENDING_FILL with an MIS or CO ENTRY order (SS L1015-1039);""",
 """- SN-S054 FACT: local gather (EBR L249-282): open positions from `SS.get_all_open_trades()` (OPEN or PARTIAL, all products; SS L1432-1466) signed by direction and summed per symbol; that query LEFT JOINs the ENTRY orders (SS L1460-1463), so it returns one row per trade and ENTRY order, and a trade with two ENTRY rows is counted twice; the "pending order count" is the number of rows of `SS.get_pending_intraday_orders()`, one per MIS or CO ENTRY order row of a PENDING_FILL trade (SS L1015-1039, L1032-1036);"""),
# SN-S057 (B-013)
("""(EBR L18; SCH L1515).""", """(EBR L18; SCH L1514-1515)."""),
# SN-S059 (flag 6)
("""- SN-S059 FACT: `mismatch` (EBR L291-295, L392-402): `eod_verify_status` is read from `eod_verification`; `ev_clean` is true only for "VERIFIED"; `mismatch = int(p1_clean != ev_clean)`, None when EVF wrote no row.""",
 """- SN-S059 FACT: `mismatch` (EBR L291-295, L392-402): `p1_clean = (v.overall_status == VERIFIED)`, EBR's overall verdict (L292, L400; the constant at L64); `eod_verify_status` comes from `SS.get_eod_verification_status(date)`, the `status` of the date's `eod_verification` row or None when there is none (SS L3293-3299); EBR sets it to None first and a read exception leaves it None (EBR L391-395); `ev_clean = (eod_verify_status == "VERIFIED") if eod_verify_status else None`; `mismatch = None if ev_clean is None else int(p1_clean != ev_clean)` (L293-294, L401-402)."""),
# SN-S060 (flag 6)
("""- SN-S060 INTERPRETATION (from SN-S035 and SN-S059): a scheduled EVF row is PENDING or ISSUES_FOUND, so `ev_clean` is false and `mismatch` is 1 on every day EBR is VERIFIED and 0 on every day it is not; the shadow comparison reflects EVF's construction, not agreement on positions.""",
 """- SN-S060 INTERPRETATION (from SN-S035 and SN-S059): in the scheduled sequence, with no manual RPL run before EVF, the EVF row is PENDING or ISSUES_FOUND, so `ev_clean` is false and `mismatch` is 1 when EBR's overall verdict is VERIFIED and 0 when it is ISSUES or UNVERIFIED. When no truthy EVF status value is available (for example, no row or a failed status read), `ev_clean` and `mismatch` are None. If a manual RPL run has written a usable row first, EVF can reach VERIFIED and `mismatch` is then 1 exactly when the two verdicts differ (SN-S035). So in the scheduled sequence the shadow comparison reflects EVF's construction, not agreement on positions."""),
# SN-S061 (flag 7, B-012)
("""- SN-S061 INTERPRETATION (from SN-S053 and SN-S054): the orders dimension compares two different things: every open order of the account returned by `orders()` (human orders included) and the number of intraday trades still waiting for an entry fill, which is normally 0 after the 15:17 square-off; so any open order at the broker at 15:58 makes the dimension ISSUES.""",
 """- SN-S061 INTERPRETATION (from SN-S053 and SN-S054): the orders dimension compares two different things: every open order of the account returned by `orders()` (human orders included) and the local count of pending intraday entry orders, which is normally 0 after the 15:17 square-off. A difference between the two counts makes the dimension ISSUES, so open orders at the broker at 15:58 make it ISSUES only when their number differs from the local count."""),
# SN-S085 new (B-025, B-044)
("""The CFG comment "close all positions" (SN-S080) does not match the code, which closes none.""",
 """The CFG comment "close all positions" (SN-S080) does not match the code, which closes none.
- SN-S085 HISTORICAL: the baseline tracks crash-test reports in `reports/crash_test/` (`day5_master_report.md`, `handoff_day5.md`, `day6_ct159_final.md`) that record paper-mode runs of the close with earlier code, for example on 2026-06-11: "15:15:01 | Force close (circuit_breaker) | PASS — 7 entries cancelled, SOFT_KILL activated", EOD passes at 15:17 and 15:19, and the expected results "No OPEN positions after EOD squareoff (intraday)", "Kill switch inactive at EOD (auto_resume)" and "Force close at 15:15 → entries cancelled" (`reports/crash_test/day6_ct159_final.md` L1-4, L21-25, L109-110, L116). They are paper mode and earlier code, outside the live-only scope, and prove no live run; their "Kill switch inactive at EOD (auto_resume)" differs from the code reading at the baseline (SN-S083), a difference for the AUDIT."""),
# SN-S090 (B-014)
("""omits the field from the request when it is None (ZA L519-535);""", """omits the field from the request when it is None (ZA L639-654; docstring L523-534);"""),
("""the emergency close, the G5b breach exit and the oversell and flatten covers (RC-S033, RC-S050, RC-S055) pass none.""",
 """the oversell cover (RC-S033), the emergency close (RC-S050), G5b's MARKET branch (RC-S055) and the flatten's MARKET branch without an LTP (RC-S036) pass none."""),
# SN-S092 (B-015)
("""OP's docstring cites a 15-Jun rejection with the same text for SL-M orders (OP L134-139);""",
 """OP's docstring cites a 15-Jun rejection "Market orders without market protection are not allowed" for SL-M orders (OP L134-139);"""),
# SN-S100 table (B-016, B-017)
("""| 15:17 | EOD square-off (in process) | local intraday trades, broker positions | `orders` rows (leg EOD), `eod_squareoff_log`, `trades.exit_reason` on failure | EM-S041, EM-S056, EM-S062 |""",
 """| 15:17 | EOD square-off (in process) | local intraday trades, broker positions | `trades` and ENTRY `orders` CANCELLED for pending entries, reservations released (EM-S044); SL and TGT `orders` CANCELLED (EM-S046); `orders` rows (leg EOD) (EM-S056); kill state (EM-S047); the sweep's CANCELLED rows (RC-S067); `eod_squareoff_log`; `trades.exit_reason` on failure (EM-S062); the daily P&L reset (EM-S041) | EM-S041, EM-S044, EM-S046, EM-S047, EM-S056, EM-S062; RC-S067 |"""),
("""| 15:50 | EC | `signals`, `orders`, `trades`, `smart_tgt_state` | the same, and fingerprint tables | SN-S020 to SN-S023 |""",
 """| 15:50 | EC | `signals`, `orders`, `trades`, `smart_tgt_state` | `signals` (EXPIRED; old fingerprints deleted), `orders` (CANCELLED), `smart_tgt_state` (deleted), and the child rows of `screener_results`, `gate_state`, `shadow_trades`, `sr_detector_results` and `retest_state` (deleted) | SN-S020 to SN-S023 |"""),
# SN-S103 (B-006)
("""- SN-S103 INTERPRETATION (from SN-S004, SN-S014, SN-S033 and SN-S051): in the shipped configuration a position difference after the close is notified above INFO only by RP (ERROR); EVF sends INFO even for ISSUES_FOUND and records a heartbeat; EBR sends INFO in shadow and returns 0; a failing RP or EC run is reported through HeartbeatTimer, a failing EVF or EBR run only by a missing heartbeat (the drift check is A16's).""",
 """- SN-S103 INTERPRETATION (from SN-S004, SN-S014, SN-S017, SN-S033 and SN-S051): in the shipped configuration a position difference after the close is notified above INFO only by RP: ERROR from its notifier and CRITICAL from the cron wrapper (exit 2); a failed RP run gives a CRITICAL and a failed EC run an ERROR job alert; EVF sends INFO even for ISSUES_FOUND and records a heartbeat; EBR sends INFO in shadow and returns 0; a failing EVF or EBR run shows only as a missing heartbeat (the drift check is A16's)."""),
# SN-S113 (B-018)
("""The docstring notes that EXITING trades are not in that count (MAIN L1258-1262).""",
 """The docstring notes that EXITING trades are not in that count (MAIN L1258-1262). Neither the pipeline-aware read (SS L658-707, L706) nor the fallback count (SS L639-656, L654) includes EXITING trades: both cover only OPEN, PARTIAL and PENDING_FILL; a HARD_KILL flatten in progress also holds the service (MAIN L1272-1277)."""),
# SN-S115 (B-019, A-050)
("""- SN-S115 FACT: state lost at a restart: the order monitor's force-close date (SN-S081), the MIS pass flags and results (EM-S016) and the CHECK9 block list (RC-S048);""",
 """- SN-S115 FACT: state lost at a restart: the order monitor's force-close date (SN-S081), the MIS pass flags and results (EM-S016), the CHECK9 block list (RC-S048) and the reconciler's other in-memory counters and sets (ORC L340-413): CHECK6's orphan cycle count (L362; RC-S044), the UNKNOWN_IN_FLIGHT poll counts (L358), the authentication-error count (L340; RC-S010), the alert backoff (L350; RC-S042), the day's human set and the oversell set (L389-394), each restarting empty or from zero;"""),
# SN-S117 (B-020, A-016)
("""earlier-day local orders still active are set CANCELLED by EC at 15:50 (SN-S021) and by the boot sweep (RC-S067), in both cases without a broker check.""",
 """earlier-day `orders` in OPEN, SUBMITTED, PENDING or TRIGGER_PENDING whose trade is CLOSED, CLOSED_MANUAL, CANCELLED or FAILED, or absent, are set CANCELLED by EC at 15:50 (SN-S021), and non-terminal `orders` of such trades, of any date, by the stale-order sweep at boot and in each EOD fire after PASS 2 (RC-S067), in both cases without a broker check; active orders of OPEN or PARTIAL trades stay as they are."""),
# Section 12 rows (B-021, B-022, B-004)
("""| Token watcher restart contract | A04 (file), A13 (contract) | exit 0 and exit 4 handling | SN-S112 |""",
 """| Token watcher restart contract | A04 (whole file); A13 cites the restart contract (boundary) | exit 0 and exit 4 handling | SN-S112 |"""),
("""| Store queries and schema, migrations, host time zone for `localtime` | A03 | the tables and queries the close uses | SN-S016, SN-S024, SN-S042; EM-S044 |""",
 """| Store queries and schema, migrations | A03 | the tables and queries the close uses | SN-S016, SN-S042; EM-S044 |
| Host time zone for `localtime` | A01, A17 | the `localtime` stamp of EC | SN-S024; SN-U05 |"""),
("""| Daily report and later EOD jobs | A15, A16 | none (downstream) | SN-S005 |""",
 """| Daily report and later EOD jobs | A03, A15 (jobs); A16 (declarations) | none (downstream) | SN-S005 |"""),
# UNKNOWN
("""- SN-U05: the database host's time zone for `localtime` (SN-S024).""",
 """- SN-U05: the database host's time zone for `localtime` (SN-S024).
- SN-U06: whether EBR's local position sum ever counted a trade twice through two ENTRY rows (SN-S054)."""),
# Points
("""- SN-P02: RP's generic-credential fallback, the literal default account and the docstring "CRITICAL alert" against severity ERROR (SN-S010, SN-S014).""",
 """- SN-P02: RP's generic-credential fallback, the literal default account and the docstring "CRITICAL alert" against the notifier's ERROR (the CRITICAL comes from the cron wrapper) (SN-S010, SN-S014, SN-S017)."""),
("""- SN-P03: RP's broker failure writes no row and sends no notice; duplicate rows on a re-run; symbol-keyed broker map (SN-S012, SN-S015, SN-S016).""",
 """- SN-P03: RP's broker failure writes no row and is reported only by the cron wrapper's CRITICAL job alert; duplicate rows on a re-run; symbol-keyed broker map (SN-S012, SN-S015, SN-S016)."""),
("""- SN-P06: EVF is local only against its docstring, PENDING by construction, INFO for ISSUES_FOUND, only status 'PENDING' counted, no product filter (SN-S030 to SN-S036).""",
 """- SN-P06: EVF is local only against its docstring, never VERIFIED when scheduled, INFO for ISSUES_FOUND, only status 'PENDING' counted, no product filter, an uncaught exception ends the run without the heartbeat (SN-S030 to SN-S036)."""),
("""- SN-P14: a same-day restart with an open delivery trade ends in HALT (SN-S111).""",
 """- SN-P14: a same-day restart with an open delivery trade ends in HALT (SN-S111).
- SN-P15: RPL skips on broker-API availability, not on holidays, and stores a VARIANCE_MAJOR note claiming a SOFT_KILL that does not happen (SN-S004, SN-S043).
- SN-P16: EBR's local sum can count a trade twice through two ENTRY rows (SN-S054); EBR loads the `.env` file itself (SN-S052).
- SN-P17: the reconciler's counters and sets restart empty after a restart; the paper-mode crash-test reports' "Kill switch inactive at EOD (auto_resume)" against the code reading (SN-S083, SN-S085, SN-S115)."""),
]
