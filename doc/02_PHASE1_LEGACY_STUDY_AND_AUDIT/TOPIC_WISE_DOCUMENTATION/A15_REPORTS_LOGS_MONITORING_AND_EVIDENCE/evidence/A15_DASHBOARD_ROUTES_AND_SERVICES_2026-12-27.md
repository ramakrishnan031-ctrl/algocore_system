# A15 evidence: the dashboard, part 2: addresses and services

**Status:** APPROVED — evidence for the A15 STUDY, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4); passed, with the STUDY, by ChatGPT's step-5 review (27-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A15 opening commit was verified (D-76). Approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78): status marked APPROVED; content unchanged.
**Purpose and scope:** The addresses and the 22 services of the dashboard in `ops_dashboard/` (question group D of the A15 opening direction, second half): which address gives which values, how each value is calculated, which clock and which fallback it uses, what a logged-in person can send or download, and where a calculation, a label and a comment differ. The program frame and the readers are in part 1 (`A15_DASHBOARD_FRAME_AND_READERS_2026-12-27.md`), the pages in `A15_DASHBOARD_PAGES_2026-12-27.md`.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15.

## 0. Conventions

- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`.
- Short names, addresses (`ops_dashboard/backend/api/`): ACA `capacity.py` (16 lines); APL `pipeline.py` (16); ADB `dashboard.py` (53); AST `strategies.py` (57); AOP `operations.py` (136); ASY `system.py` (141); AAN `analytics.py` (240); ARC `risk_capital.py` (341); ATR `trading.py` (613); AA2 `analytics2.py` (690).
- Short names, services (`ops_dashboard/backend/services/`): VFR `freshness.py` (187); VSB `summary_bar.py` (62); VOP `operations.py` (145); VCO `controls.py` (403); VAU `audit.py` (732); VSH `system_health.py` (1,124); VSL `system_logs.py` (632); VTL `trade_logs.py` (792); VPS `pipeline_state.py` (154); VSM `strategy_meta.py` (89); VSC `strategy_score.py` (108); VCA `capacity.py` (327); VST `strategy_tower.py` (482); VSR `strategy_ranking.py` (435); VAP `analytics_period.py` (665); VCV `config_view.py` (973); VEA `execution_analytics.py` (929); VSA `slippage_analytics.py` (638); VLA `live_activity.py` (1,228); VHO `holdings.py` (770); VSN `scanner_attribution.py` (748); VHE `strategy_health.py` (610).
- The names DAP, DAU, DGC, DCC, DMC, DCR, DHR, DLR and DBR and the words "screen nn", "the engine" and "today" are those of part 1, section 0. Statements DB-S001 to S104, S214, S219 and S220 stand in part 1.
- Files of the engine named here belong to other topics. They were opened only to compare a figure of a page with the rule it stands for.

## 1. All addresses

- DB-S221 FACT (a list made from the program text and compared with every address named in the page texts): the backend has 75 addresses: 70 under `/api/`, 2 for pages and 3 for the login. All 70 demand a login; 16 of them make a workbook for download and one more sends a file of the report folder; one (`POST /api/controls/action`) passes an action to the trading program's control address.
- DB-S222 FACT: 19 of the 70 addresses are asked for by no page ("none" in the table; `/api/orders` and `/api/positions` are named in page comments only). They still answer a logged-in person who types the address. Among them are the only list of the scheduled jobs beside their heartbeats (`/api/services`), the only view of the raw log files (`/api/logs`); most of the others are earlier versions of addresses that the newer screens use. Statements about them below describe what the address gives, not what a page shows.
- DB-S223 FACT: the page of screen 05 names an address `/api/export/orders` for its download; the backend has no such address (DP-S038).
- DB-S224 FACT: five backend functions are used nowhere: `get_trader_metrics` (DMC L68; so the dashboard never reads the engine's `/metrics`, and a document of July calls it "UNWIRED"), `config_meta` (DCR L229), `get_schema_version` (DBR L113), `strategy_signal_counts` (DBR L613) and `_signal_event` (VLA L186).

The column "Built by" names the functions that the address calls itself (without the shared clock and the workbook writer); functions of DBR and DCR stand without a file name. Calls inside helper functions of the same file are described in section 2.
| Address | File and lines | Built by | Asked for by the page(s) |
|---|---|---|---|
| `/api/strategy-ranking` | AA2 L82-85 | VAP `build_strategy_ranking` | none |
| `/api/strategy-health` | AA2 L90-93 | VAP `build_strategy_health` | none |
| `/api/scanner-attribution` | AA2 L98-101 | VAP `build_scanner_attribution` | none |
| `/api/trades` | AA2 L106-114 | VAP `build_trade_explorer` | none |
| `/api/trade-story/<trade_id>` | AA2 L119-124 | VAP `build_trade_story` | none |
| `/api/analytics/pnl` | AA2 L129-148 | VAP `build_pnl_analytics` | pnl_analytics |
| `/api/analytics/slippage` | AA2 L177-183 | VSA `build_slippage_analytics` | slippage |
| `/api/export/slippage` | AA2 L188-203 | VSA `build_slippage_analytics`, VSA `export_sheets` | slippage |
| `/api/analytics/execution` | AA2 L234-240 | VEA `build_execution_analytics` | execution |
| `/api/export/execution` | AA2 L245-260 | VEA `build_execution_analytics`, VEA `export_sheets` | execution |
| `/api/system-health` | AA2 L282-285 | VSH `build_system_health` | services |
| `/api/export/system-health` | AA2 L290-302 | VSH `build_system_health`, VSH `export_sheets` | services |
| `/api/audit-screen` | AA2 L324-328 | VAU `build_audit` | audit |
| `/api/audit-detail` | AA2 L333-345 | VAU `build_audit`, VAU `record_detail` | none |
| `/api/export/audit-screen` | AA2 L350-360 | VAU `build_audit`, VAU `export_sheets` | audit |
| `/api/trade-logs/screen` | AA2 L381-387 | VTL `build_trade_logs_screen` | trade_logs |
| `/api/trade-logs/detail` | AA2 L392-405 | VTL `trade_detail` | trade_logs |
| `/api/export/trade-logs` | AA2 L410-420 | VTL `build_trade_logs_screen`, VTL `export_rows` | trade_logs |
| `/api/system-logs/screen` | AA2 L443-447 | VSL `build_system_logs` | logs |
| `/api/system-logs/detail` | AA2 L452-465 | VSL `build_system_logs`, VSL `event_detail`, VSL `replay` | logs |
| `/api/export/system-logs` | AA2 L470-479 | VSL `build_system_logs`, VSL `export_rows` | logs |
| `/api/live-activity/screen` | AA2 L498-504 | VLA `build_live_activity` | live_activity |
| `/api/export/live-activity` | AA2 L509-519 | VLA `build_live_activity`, VLA `export_rows` | live_activity |
| `/api/strategy-ranking/screen` | AA2 L541-547 | VSR `build_strategy_ranking_screen` | strategy_ranking |
| `/api/export/strategy-ranking` | AA2 L552-563 | VSR `build_strategy_ranking_screen`, VSR `export_rows` | strategy_ranking |
| `/api/strategy-health/screen` | AA2 L586-591 | VHE `build_strategy_health_screen` | strategy_health |
| `/api/export/strategy-health` | AA2 L596-606 | VHE `build_strategy_health_screen`, VHE `export_rows` | strategy_health |
| `/api/scanner-attribution/screen` | AA2 L628-634 | VSN `build_scanner_attribution_screen` | scanner_attribution |
| `/api/export/scanner-attribution` | AA2 L639-651 | VSN `build_scanner_attribution_screen`, VSN `export_sheets` | scanner_attribution |
| `/api/holdings/screen` | AA2 L671-676 | VHO `build_holdings_screen` | holdings |
| `/api/export/holdings` | AA2 L681-690 | VHO `build_holdings_screen`, VHO `export_sheets` | holdings |
| `/api/slippage` | AAN L33-100 | `get_system_config`, `slippage_rows_today`, `scanner_for_trades`, `slippage_trend_today` | none |
| `/api/execution` | AAN L105-127 | `latency_rows_today`, `execution_log_today`, `audit_feed` | none |
| `/api/statistics` | AAN L132-161 | `statistics_bundle` | statistics |
| `/api/reports` | AAN L166-185 | files of the report folder | reports |
| `/api/reports/download` | AAN L190-197 | files of the report folder | reports |
| `/api/config` | AAN L202-204 | VCV `build_config_view` | none |
| `/api/config/screen` | AAN L218-220 | VCV `build_config_center` | config |
| `/api/export/config-screen` | AAN L225-240 | VCV `build_config_center`, VCV `export_sheets` | config |
| `/api/capacity` | ACA L14-16 | VCA `build_capacity` | capacity, capital_risk, dashboard |
| `/api/dashboard` | ADB L20-53 | `metrics_client.get_trader_health`, VSB `build_summary`, VLA `build_recent_events`, VLA `build_signals_spark`, `host_reader.all_units_with_change`, VFR `freshness_state` | base, dashboard |
| `/api/controls-summary` | AOP L23-25 | VOP `build_controls_summary` | none |
| `/api/controls/screen` | AOP L42-44 | VCO `build_controls_screen` | controls |
| POST `/api/controls/action` | AOP L60-87 | `control_client.post_action` | controls |
| `/api/export/controls-screen` | AOP L92-108 | VCO `build_controls_screen`, VCO `export_sheets` | controls |
| `/api/trade-logs` | AOP L113-125 | VOP `build_trade_logs` | none |
| `/api/activity` | AOP L130-136 | VOP `build_activity` | none |
| `/api/pipeline` | APL L14-16 | VPS `build_pipeline` | dashboard |
| `/api/risk` | ARC L27-65 | `get_system_config`, `opening_capital`, `get_kill_switch`, `open_risk_amount_sum`, `realized_loss_today`, `consecutive_loss_streak`, `open_positions_count` | capital_risk, risk |
| `/api/capital` | ARC L70-93 | `get_system_config`, `opening_capital`, `capital_usage`, `ledger_entries` | capital, capital_risk |
| `/api/capital/segments` | ARC L176-302 | `get_system_config`, `opening_capital`, `current_total_capital`, `capital_by_segment`, `strategy_capital_by_segment`, `last_capital_sync` | capital_risk |
| `/api/exposure` | ARC L307-321 | `opening_capital`, `capital_usage`, `exposure_breakdown`, `exposure_by_direction` | capital_risk, exposure |
| `/api/pnl` | ARC L326-341 | `get_session_info`, `pnl_summary_today`, `equity_curve_points`, `closed_trades_today` | capital_risk, dashboard, pnl |
| `/api/strategies` | AST L21-23 | VST `build_strategy_tower` | dashboard, strategies |
| `/api/strategies/<name>` | AST L28-33 | VST `strategy_detail` | none |
| `/api/export/strategies` | AST L38-57 | VST `build_strategy_tower`, VST `export_rows` | strategies |
| `/api/services` | ASY L30-52 | `get_cron_jobs`, `latest_heartbeats`, `host_reader.all_units`, `metrics_client.get_trader_health`, `control_tower_open_findings` | none |
| `/api/vm` | ASY L57-67 | `host_reader.vm_stats`, `system_metrics_disk_history` | vm |
| `/api/logs` | ASY L72-99 | `log_reader.tail_lines`, `log_reader.parse_structured`, `log_reader.resolve_log_path`, `log_reader.list_log_files` | none |
| `/api/audit` | ASY L104-122 | `audit_feed` | none |
| `/api/alerts` | ASY L127-141 | `log_reader.resolve_log_path`, `log_reader.tail_lines`, `telegram_alerts_today`, `host_reader.list_sentinels` | alerts, capital_risk, dashboard, pnl_analytics |
| `/api/signals` | ATR L34-85 | `list_signals`, `signal_scores`, `get_min_pass_score`, `webhook_funnel`, `signal_kpi_counts`, `list_signals_cap`, `signals_duplicate_count`, `signals_stored_count` | signals |
| `/api/orders` | ATR L90-102 | `list_orders` | none |
| `/api/orders/screen` | ATR L107-136 | `order_screen_rows`, `order_exec_context`, `signal_scores`, `get_min_pass_score`, `order_kpis`, `list_signals_cap` | orders |
| `/api/positions` | ATR L141-169 | `get_session_info`, `open_positions_list`, `scanner_for_trades`, `get_system_config` | none |
| `/api/holdings` | ATR L174-181 | `holdings_list` | none |
| `/api/positions/screen` | ATR L276-302 | `position_kpis`, `position_summary`, `list_signals_cap` | positions |
| `/api/export/positions` | ATR L332-368 | own workbook from the rows of the screen's address (DB-S127) | positions |
| `/api/trades/screen` | ATR L480-542 | `trade_explorer_kpis`, `trade_explorer_summary`, `trade_explorer_cap` | trade_explorer |
| `/api/export/trades` | ATR L579-613 | own workbook from the rows of the screen's address (DB-S127) | trade_explorer |

## 2. The address files

### 2.1 Overview, capacity, pipeline, strategies (ADB, ACA, APL, AST)

- DB-S105 FACT: `/api/capacity` and `/api/pipeline` hand on what VCA and VPS build ("13 stage cards + halt rail").
- DB-S106 FACT, `/api/dashboard`: one question to the engine's health address, used by the header bar as well; the ten "recent events" of VLA; the small line of signals per minute; the states of the six units; the market phase. A comment says that `system_events` was found to hold four kinds of events only on the running machine (HISTORICAL).
- DB-S107 FACT: `/api/strategies` gives the rows of VST, `/api/strategies/<name>` one of them (404 for an unknown name), `/api/export/strategies` a workbook of the same rows after four filters. The older service `strategy_panel` that comments name is not in the snapshot.
- DB-S108 FACT: the switch for table export (`table_export_enabled`, off unless set) is read for the pages only: DAP L218 hands it to the templates, and a shared button in `components.html` L166-168 stays closed without it. Three screens use that button (04, 08, 09), and none of the three has a download address. 17 other pages carry download links of their own that do not ask for the switch (one of them leads nowhere, DB-S223), and none of the 16 addresses tests it. The switch for reports (`reports_download_enabled`) is tested by the server (AAN L192). HISTORICAL: a planning document asked for a server test of both ("endpoint 403", `docs/G5_REDESIGN_PHASE_B.md` L373); a later ruling of 19-Aug that a page quotes says "EXPORT: Download XLSX" (DP-S030). INTERPRETATION: the switch decides nothing about the downloads that exist.

### 2.2 Controls, activity, system (AOP, ASY)

- DB-S109 FACT, `POST /api/controls/action` (AOP L28-87): five named actions, and no other, are passed to the control address of the trading program through DCC: pause entries, resume entries, stop trading, switch a strategy, change limits; with the name of the logged-in person as the sender. Without an answer: code 503 with "applied false"; else "applied" is true only when the other side answered 200. A comment: "Rama, 17-Aug: Screen 17 is the operational control surface. L4's read-only interpretation is superseded", and "THE DASHBOARD STILL WRITES NOTHING ITSELF". No program of the snapshot serves the control address (DP-S081).
- DB-S110 FACT: the workbook of the controls screen is made from the same record and sends nothing. `/api/controls-summary`, `/api/trade-logs` and `/api/activity` belong to older pages; no page asks for them.
- DB-S111 FACT, `/api/services` (ASY L28-52; no page asks for it): every switched-on job of the registry with the newest heartbeat of today; without one "PENDING" when the job is monitored, else "UNMONITORED"; beside it the units, the engine's health and the open Control Tower findings. INTERPRETATION: there is no due time, weekday or holiday in it, so a missed job, a job that is not yet due, a weekly job and a market-day job on a holiday all read "PENDING".
- DB-S112 FACT (ASY L55-141): `/api/vm` gives the live figures of the machine and the stored history of the disk, with the note that no history of processor and memory exists (compare CT-S013); `/api/logs` lists the log files or shows the last lines of one, with filters and without a download; `/api/audit` gives one day of the audit rows; `/api/alerts` gives today's rows of `telegram_alerts`, the last 50 lines of `logs/failed_alerts.log`, the critical flag files and the note that messages only go out.

### 2.3 Slippage, execution, statistics, reports, settings (AAN)

- DB-S113 FACT, `/api/slippage` (L31-100; no page asks for it): the allowed slippage of a trade = the smaller of stop distance × fraction and a cap in rupees, both from the settings (else 0.22 and 5.0 written here); a "breach" is an entry slippage above it. Totals per strategy, scanner, symbol and price band; the ten worst; the course through the day.
- DB-S114 FACT: the settings (`config/system_config.yaml` L648-700) also hold a mode, exceptions per symbol, strategy and price band (switched on, empty at the snapshot) and a hard maximum of 10 rupees that "ALWAYS" applies; the engine stores the fraction it used with the trade. This address uses none of them; screen 10 uses the stored fraction and the hard maximum (DB-S196). INTERPRETATION: two calculations of the same quantity in one dashboard.
- DB-S115 FACT: `/api/execution` (L103-127; no page asks for it) counts today's order times in six ranges and lists today's execution and correction rows. `/api/statistics` (L130-161): win rate, average win and loss, expectancy and average R for long and short; a missing side gives zero rows.
- DB-S116 FACT, `/api/reports` (L164-185): lists the `*.xlsx` files of the report folder with size and time, says whether the download is allowed, and gives the note "reports/output has NO retention — grows unbounded (G0 §4.4)". The download (L188-197) answers 403 while the switch is off, else sends one plain `*.xlsx` name from that folder.
- DB-S117 FACT: `scripts/output_retention.py` keeps a number of files per kind in that folder and is declared daily at 02:10 with `--apply` (`trading-system.cron` L33-34); its own text says that it exists because "the ops_dashboard says so in as many words" (L5-7). INTERPRETATION: the note of the dashboard is out of date in the text. Whether the program ran is UNKNOWN / NOT ESTABLISHED.
- DB-S118 FACT: `/api/config/screen` gives screen 16 from VCV, `/api/export/config-screen` its workbook with an optional search word; the older `/api/config` is asked for by no page.

### 2.4 Risk, capital, exposure, result of the day (ARC)

- DB-S119 FACT, `/api/risk` (L25-65): limit of the daily loss = `risk.daily_loss_limit_pct` × the day's opening capital; used = the losing closes of today from the fund ledger ("D2, approved permanent"); losses in a row, open positions and open risk beside their limits; the kill switch with reason, time and sender. Settings at the snapshot: 3 %, 4 losses in a row, 5 positions. The engine's own rule is compared in DB-S215.
- DB-S120 FACT: `/api/capital` (L68-93) shares out the day's opening capital (the first INIT row of the day); `/api/capital/segments` (L174-302, screen 08) shares out the newest known total (the latest INIT or SYNC row), multiplies by the leverage of the settings and gives committed, order value and remaining for intraday and delivery. Money paid in and out is given as "not observed", because the dashboard may not ask the broker; a note says that the engine reads the broker's cash once a day (a claim of the text). INTERPRETATION: two bases for the same shares; they differ from the moment a SYNC row changes the total.
- DB-S121 FACT: a fixed example (named amounts of 14-Aug-2026) is kept apart from the live figures under "simulation" (L108-171). Its percentages and leverages equal the settings at the snapshot.
- DB-S122 FACT: `/api/exposure` (L305-321) gives the value of the open positions in all, per strategy and for the ten largest symbols, the margin as a share of the opening capital, and long, short and net; `/api/pnl` (L324-341) the result of the day, the curve of realised results and the closed trades, with the note that trades carry no mark of the mode.

### 2.5 Signals, orders, positions, trades (ATR)

- DB-S123 FACT, `/api/signals` (L32-85): one day (today, or a text that has the shape of a date; whether it is a real date is not tested), at most 500 rows; each row with the score that was reached and the score that was needed (the stored one, else the pass score of the settings). The counts are taken over all stored signals, not over the 500 rows. The strip above comes from `webhook_audit`: received, accepted, rejected.
- DB-S124 FACT: `/api/orders/screen` (L105-136): one row per entry order with its execution data and the same two scores; the row limit it reports is the one of the signals.
- DB-S125 FACT: the older `/api/positions` and `/api/holdings` are asked for by no page. The first names live price, unrealised result and current R as "unavailable", "Pending Broker Source (G4)"; the second shows the stored GTT rows of delivery trades with the note "Broker is authority".
- DB-S126 FACT, `/api/positions/screen` (L223-302): rows with the stop and target orders that stand at the broker, best and worst excursion, the two scores and the target ratio of the strategy file. The address applies no filter: rows, counts and summary describe the whole day. The filter function (L203-220) is used by the download only, although its text says that table and download agree by construction. For screen 07 the author moved the filters to the server on 14-Aug, because counts and table had been "silently describing different populations" (L488-494). What the page does with its filters is in the pages file (DP-S046).
- DB-S127 FACT: the text of the positions download says that live price and unrealised result "are NOT columns here. An empty column would imply the value exists" (L338-340), but the column list holds "LTP" and "Unrealised" (L320), and the rows carry no value for them. FACT: the downloads of screens 06 and 07 build their own workbook (L352, L597), while AAN calls the function of AA2 "the one shared workbook writer" (L226-234).
- DB-S128 FACT, `/api/trades/screen` (L378-542): from 30 days before the end date to the end date, both included, so 31 dates; at most the 2,000 newest trades; counts, summary and rows come from one filtered list. The filled price of a stop or target is named as unavailable because "orders.avg_fill_price is NULL on every order ever placed" (a measurement of August, HISTORICAL); a function that sets this column exists (`orders/order_manager.py` L726-755). Whether it is empty today is UNKNOWN / NOT ESTABLISHED.

### 2.6 The screens of August and September (AA2)

- DB-S129 FACT: 26 addresses. One function writes every workbook except the two of ATR: a sheet per table with a fixed first line (L44-64). A period is today, week, month or two dates; an unknown word becomes today (L68-77).
- DB-S130 FACT: the five older addresses (L80-124: ranking, strategy health, scanner attribution, trades, trade story) are asked for by no page. Screens 09, 10 and 11 have no scanner filter: "strategy IS the scanner identity in this system (Rama, 14-Aug)"; screen 21 is nevertheless a screen per scanner.
- DB-S131 FACT: screens 10 and 11 give table and download from the same function with the same filters; screen 11 keeps the state of a trade (closed, open, pending, rejected, unknown) apart from the class of its delay.
- DB-S132 FACT: screen 12 describes the moment and has no period. Screen 13 has a window of dates and seven filters. A comment calls `/api/audit` of ASY "a today-only 4-field feed", but that address takes a date (ASY L106-107).
- DB-S133 FACT: screens 14 and 15 have a list, a detail and a download each; the detail is found again by building the same list a second time.
- DB-S134 FACT: screen 18 filters its feed by category only; the other panels describe the day. Screen 19 has a period, a trade type (the intent of the strategy file, "NOT the order product"), a direction and a mode of ranking. Screens 20, 21 and 22 describe today or the last reconciliation and have no period. The reconciliation job behind screen 22 is declared at 15:45, Monday to Friday (`trading-system.cron` L96-97).
- DB-S135 INTERPRETATION: older and newer addresses stand side by side and give the same name to differently calculated values: trade type (DB-S079), strategy score, scanner quality, allowed slippage (DB-S114). The older ones are the 19 addresses that no page asks for, except where a page is named in the table.

## 3. Shared rules: clock, period, header

- DB-S136 FACT, VFR: India time as a fixed five and a half hours after UTC; the market is open from 09:15 to 15:30, Monday to Friday; seven names for the phase of the day; the pages ask again every 5 seconds while the market is open, else every 60 seconds (L100-102, values of DGC); a stored time without a zone is read as India time; an age is never below zero.
- DB-S137 FACT, periods (L148-174): "week" is today and the six dates before, "month" today and the 29 dates before, two dates are put in order, anything else is today. Compare 31 dates in DB-S128.
- DB-S138 INTERPRETATION: (a) no holiday is known: on a holiday from Monday to Friday the dashboard treats the market as open; this changes the refresh rate, the phase text, the ring of the pipeline and every rule that asks whether activity is expected (DB-S175, S180), while the colour of a pipeline card has used no clock since 18-Aug (VPS L11-16; the first lines of VFR still say it does). The engine and the Control Tower do know the holidays. (b) "entry window" ends at 15:17 in one function and at 15:00 in another of the same file (L63-68, L71-92).
- DB-S139 FACT, header bar (VSB L17-62): mode and account of the running session (the name from the account list file, type and place only), whether the engine answers, kill switch, phase and eight counters. Its text says that the bar "cannot disagree" with the detail pages. INTERPRETATION: its net result is the sum of the fund ledger's changes of today, while the result page uses the closed trades (DB-S060, S087); equality does not follow from the construction.
- DB-S173 FACT: the text at the head of VFR (L5) still says that it decides between grey and red on the pipeline cards; VPS dropped the clock on 18-Aug.

## 4. Controls (VOP, VCO)

- DB-S140 FACT, the older summary (VOP L45-70; no page asks for it): says "read only" and "no write path exists (L4)", while the control address of DB-S109 exists since 17-Aug.
- DB-S141 FACT: the message switch is read from the key `alerts.telegram_enabled` (VOP L53; VCO L293, L327-329). The tracked settings and the engine use `alerts.telegram.enabled` (`config/system_config.yaml` L386-387; `alerts/telegram_notifier.py` L81-100). INTERPRETATION: the key that the dashboard reads does not exist, so screen 17 gives "UNKNOWN" for the alerts whatever the switch says.
- DB-S142 FACT, two older feeds that no page asks for (VOP L77-145): trades of a period with score and corrections; and an "activity" list for today that joins 30 signals, 30 orders, closed trades, ledger rows, the kill switch and the 15 newest system events of any date, sorted by the text of their times. INTERPRETATION: older events can stand in the list of today.
- DB-S143 FACT, screen 17 (VCO): the settings are always shown; the running values come from the control address and count as live only with an answer of code 200. The text says: never use the setting "as though it were runtime truth" (L8-20). Strategies are listed with their switch in the file and in the running program (16 files: 13 intraday, one of them the shadow strategy, switched off; 3 delivery).
- DB-S144 INTERPRETATION: (a) when the program answers but does not name a strategy, the value of the file is shown as live (VCO L71), against the rule of L17-20; (b) the number of active strategies mixes both sources, and is the number of the files when nothing answers (VCO L243-244). No program of the snapshot answers this address (DB-S109).
- DB-S145 FACT, limits (VCO L144-209): three that differ for intraday and delivery, two shared ones, and "Minimum Eligible Score", taken from `v3_chain.min_pass_score`. INTERPRETATION: the settings say that the thresholds of the V3 chain "do NOT gate" (`config/system_config.yaml` L573-574, L608-609); the score that does is `min_pass_score` in `config/scoring_weights.yaml` L22, which screens 04 to 07 use. Both are 60 at the snapshot.
- DB-S146 FACT, tiles of readiness (VCO L99-141): broker always "UNKNOWN"; database ready when a read works; services ready when the control address answered; capital ready when live limits carry a daily loss; risk ready only without a kill switch. "Control history" is the first 12 records of VAU without a filter (VCO L246-252), and "last control change" the newest of them. A second tile rule: the tile of the services asks only whether an answer came (VCO L117), while the screen's own mark for "live" also asks for code 200 (VCO L225).
- DB-S229 FACT, when delivery counts as switched on: three services test `force_intraday_only`, two of them also `trade_type` (VCO L229-232; VOP L37-43; VCA L128, L183-190); none tests `delivery_enabled` (text search). The page says so: "Trading mode comes from trade_type + force_intraday_only" (`controls.html` L100-101). The broker adapter refuses every delivery order while `delivery_enabled` is off (`broker/zerodha_adapter.py` L593-602; A04). INTERPRETATION: at the settings of the snapshot (`config/system_config.yaml` L142, L149, L155) screen and engine agree; with `delivery_enabled` alone off, screen 17 would still say "Delivery Trading ON". The approved A02 record (K-05) leaves the test of the dashboard's part to A15.
- DB-S178 FACT: the tile for the mode uses the running value, else a key `mode` at the top of the settings, which the tracked file does not have (VCO L332-336); it reads "UNKNOWN" without an answer.
- DB-S149 INTERPRETATION: "Control History" and "Last Control Change" therefore show the newest audit records of any kind (webhook receipts, checks before the market, findings), although the records carry a category "Control"; and an action sent through the control address stands in none of the seven sources of VAU, unless the trading program were to write it.

## 5. Audit, system health, system logs, trade logs

### 5.1 Audit (VAU, screen 13)

- DB-S147 FACT: seven sources over a window (default: the last seven dates): system events; the differences between stored settings copies, value by value; corrections; webhook receipts; Control Tower findings (with the time of the last scan, not of the first detection); runs of the checks before the market; the kill switch. The category follows the name of the setting; an unknown name is plain "Configuration". No record names a person: the texts say that nothing in the system stores one. Seven gaps are declared with reasons (L479-496).
- DB-S148 FACT: the reference of a record is built from keys of the database, so a detail request finds the same record as long as the row exists.
- DB-S150 FACT: "Today's Changes" counts every record of today (L436-463); "Critical Changes" takes risk, capital, control or failed, the newest 8 (L603-619). INTERPRETATION: webhook receipts count as changes.
- DB-S151 FACT: the curve over time covers at most the first 400 days of the window and counts the rows outside; the small lines cover the first 120 days without such a count (L510, L559). An argument `bucket` is accepted and not used (L374).
- DB-S152 FACT, the writer of the copies (`core/config_snapshotter.py` L189-200; not a file of A15): no copy is written when any earlier copy of the same date has the same hash. INTERPRETATION: a change that is taken back on the same day is shown as made, and its return appears only with the first start of the next day.

### 5.2 System health (VSH, screen 12)

- DB-S153 FACT: a picture of the moment: six units by the state that `systemctl` gives; the engine with its health components; the database by a timed question; the dashboard itself (always healthy). Active = healthy; activating or reloading = warning; inactive or failed = failed; no answer = unknown. An answer above 500 ms is a warning, above 2,000 ms a failure; disk 80 % and 90 %. "NO DATA" (measured, nothing there) is kept apart from "NOT INSTRUMENTED".
- DB-S154 FACT: the text at the head (L32-44) and the export text in AA2 still list processor, memory and network as not measured; the code reads them live (L333-361), and a later note says that the old text "stopped being true" (L989-1006). A stored history of processor and memory does not exist (CT-S013).
- DB-S155 FACT, "Trading readiness" (L451-627): needs a verdict of today from the table `preflight_runs` and the running services that are required. Broker, login, token, funds, Chartink and broker address are read from the rows of the same checks (L368-445, L630-653), the automatic repairs from `preflight_autofix_log`. FACT (text search of the whole snapshot): no program writes any of these three tables; the checks before the market write a marker file and send a report (`scripts/preflight/orchestrator.py` L211-231). HISTORICAL: a document of 05-Jul recorded "never wired ... 0 rows ever" (`docs/audit/audit_05jul2026.md` L265, L310). INTERPRETATION: without rows the readiness can read "NOT CONFIRMED" or "NOT READY", never "READY", and the tiles for broker, login, token and funds stay unknown. What the tables hold at runtime is UNKNOWN / NOT ESTABLISHED.
- DB-S156 INTERPRETATION, only if such rows existed: the newest run of the day is taken whatever its part. The third part (declared 09:15, checks of the signals) belongs to no pillar, so from then on every pillar would read unknown with the reason that "NO check results" were recorded (L509-522).
- DB-S157 FACT: the note at the pillar for services says that the group "declares ZERO checks in the current build" (L90-92); the first part of the checks tests six support services and the second the trading unit (`scripts/preflight/checks/__init__.py` L28-55; `services.py` L84-94).
- DB-S158 FACT, colours of the alerts (L682-713): six words are known (critical, error, warning, warn, info, success). The Control Tower uses critical, high, medium, low, info; so high, medium and low are grey. A title that holds "success" or "healthy" becomes green unless it also holds a word of a list of negative words. INTERPRETATION: "unsuccessful" or "unhealthy" would read green; no program text with such a title was found.
- DB-S159 INTERPRETATION: the overall state is the worst of all six units (L912), while the text itself says that the security watcher is "activating" by design between two rounds (L69-71, L115-117); in these intervals the page reads "warning". The readiness knows no market phase: with the trading unit stopped outside the market it reads "NOT READY".
- DB-S160 FACT: messages in the alert list come from `telegram_alerts`, a table without a writer in the snapshot (the A14 STUDY, L343). Of the event names that VSH and VAU know, six are written by tracked programs: STARTUP, SHUTDOWN, CRASH_DETECTED, CONFIG_DIFF (`main.py`), EOD_SKIPPED_LATE (`orders/eod_squareoff.py` L1848), KILL_AUTO_CLEARED (`capital/kill_switch.py` L470); RECOVERY and KILL_SWITCH are written by none. The two services rate the same event differently: SHUTDOWN is unknown in one and "Success" in the other, CONFIG_DIFF a warning in one and "Success" in the other.
- DB-S161 FACT: signals, entry orders and fills per hour (L818-873); a workbook of 8 sheets that writes the gaps in words (L1032-1124). The disk limits differ from the Control Tower's 85 and 95 %.

### 5.3 System logs (VSL, screen 15)

- DB-S162 FACT: four sources over a window (default: the last seven dates): the dated structured logs, system events, heartbeats of the jobs, corrections. The service name follows the name of the logger by a written table, else a dash. The debug log is not read. Error code, solution and trading impact are declared as gaps.
- DB-S163 FACT: the program's list calls five of eleven event types instrumented, so six are not (L46-59), while the text for the page says that eight have no source (L366-370) and the head of the file speaks of three (L14-17). One of the five, RECOVERY, is written by no program (DB-S160).
- DB-S164 FACT: the panel asks the record of VSH for a field `status` of the broker and of the machine (L403, L435-438, L453-460); VSH gives no such field in either block. INTERPRETATION: both always read as not measured or unknown, even when VSH holds values.
- DB-S165 INTERPRETATION: DLR gives the last 2,000 lines of a day's file (DB-S036), so counts, percentages and the ring of the severities describe these last lines, not the days; the page record counts files, lines and unreadable lines, but not the lines left out (L345-347). The reference of a log line is its place in that list; when the file of today grows, a detail or replay request can open another line, against the comment "always addresses the row the operator actually clicked" (L529-535, L594-610).
- DB-S166 FACT: each request of screen 15 also builds the whole of screen 12, with its question to the engine and its unit commands (L329, L443-463).

### 5.4 Trade logs (VTL, screen 14)

- DB-S167 FACT: no table of trade events exists; the service derives thirteen kinds of events from stored times of signals, checks, trades and orders, and declares "Risk Passed" and "Capital Passed" as not measurable. "Successful" = closed trades without an error event; "failed" = trades with one (L358-388). INTERPRETATION: a losing trade counts as successful, because a stop hit is a warning only.
- DB-S168 FACT (text search of the log calls): 14 programs, 12 of them in `orders/`, add a trade, signal or order number to their log lines; none under `signals/`, `screening/` or `v3_chain/` does. Lines of the signal path therefore do not reach the trade log file.
- DB-S169 FACT: every signal state that begins with `GATE_` becomes "Signal Rejected" with severity error (L178-182). In the engine these states mean waiting for a price and three ways of release (`screening/entry_gate.py` L295-312, L501-506), and DBR counts them as accepted (L666-680). INTERPRETATION: signals that went on to an order can stand here as rejections. The reverse also occurs: a full queue, a failed placement, a timeout, duplicates and expired signals are not shown as rejections here, but are on other screens. FACT: a refused retest (`RETEST_REJECTED_…`) gives no rejection here, and the detail of the signal calls it "Accepted" when a row of the screening exists (L178-193, L680-681).
- DB-S170 FACT: "Critical Changes" takes the first 8 changes of the window, oldest first (L553-582); screen 13 sorts newest first before it cuts. INTERPRETATION: with more than 8 changes the newest are missing. The same reader stops at the 200 oldest settings copies of a window.
- DB-S171 FACT, the detail of a trade: eight stages, with risk and capital always shown as gaps because "a passing capital check writes no row and no timestamp" (L661-664; compare DB-S194); all orders; times and scores. The keeping times it names equal those of `scripts/db_retention.py` L59-69.
- DB-S187 FACT, the older trade story (VAP L605-640; no page asks for it): seven stages, with validation, risk and capital always "not captured (G-2)", and the stored webhook text as it came. Screen 14 shows the time of the validation from `screener_results` (VTL L659-660): the two texts disagree about whether it is stored.

## 6. Pipeline, capacity and strategies

- DB-S172 FACT, pipeline (VPS): 13 stages with a fixed colour each; a zero is grey; the newest stage within 90 seconds gets a ring; the halt rail follows the kill switch. The rule "FAILURES STILL WIN" makes a stage red when it has failures (L77-81), but `build_pipeline` hands over 0 failures for every stage (L102-116). INTERPRETATION: the red of this rule never appears. FACT: the four stages of the webhook share one last time, and the three stages of an entry order share another (VPS L102-111); the two stages of refusals by risk and capital have none and so never get the ring. INTERPRETATION: the "last event" of these stages is the newest of the group, not of the stage, and of stages with the same time the first in the row gets the ring.
- DB-S174 FACT (VSM): the text names three different meanings of "trade type" in the program and uses the intent of the strategy file for screens 19 and 20 (L22-34).
- DB-S175 FACT, badge of a strategy (VSC L38-108): grey when switched off; red when silent although activity is expected, at 3 failed orders, 3 losses in a row or a net result of -500; yellow at the lower limits; else green; the reasons are listed. The limits equal DGC.
- DB-S176 FACT, capacity (VCA): eight rows on top and six groups; OK, warning from 80 %, "BREACH" from used = limit, "AWAITING" without an opening capital. A limit whose counter lives only inside the engine says so and shows no live value; the length of the queue is looked for in the health answer of port 8080 (DB-S228); the delivery rows are "INERT" when only intraday is allowed. The row "Entry Burst" counts the entry orders stored in the last seconds (L196-202; DBR L1024-1029), not the count that the engine itself keeps.
- DB-S177 INTERPRETATION: (a) a count that reaches its limit exactly reads "BREACH", although this is the normal full state; (b) the row "Entry Window" prints 10:00 to 15:00, but its state follows the function that ends at 15:17 (L209-213): between these times it reads inside a window whose end has passed.
- DB-S226 FACT, two settings that the pages describe as in use: the multipliers by performance ("applied per-trade at sizing", VCA L270-275; "performance weights applied after the tier multiplier", VCV L825-832) and the extra margin for stop orders (VCV L804-805; ARC L268). The approved records say that the weight is always 1.0 and that the engine takes the margin value from its own default (A02 K-08, K-09; A09 GA-05, FL-02). INTERPRETATION: the pages show what is set, not what acts.
- DB-S228 FACT, the row "Signal Queue" (L169-181): it needs a field `queue_size` in the health answer of port 8080. That answer has no such field (`scripts/healthcheck_server.py` L122-128); the field stands in the answer of the webhook receiver on another port, which asks for a sign-in (`signals/webhook_receiver.py` L387-404; A06). So the row reads "UNAVAILABLE" with the note "trader down" also when the trading program answers. The approved A06 record has this as part of WD-13. The tests of this row look only at the case of a trading program that does not answer (`tests/test_capacity.py` L51-56, L120).
- DB-S179 FACT, strategies (VST, screen 03): receipts of the webhook through the scanner map, signals, orders, result, return on the margin of today's trades, expectancy, profit factor, stop and target hits, last times, badge and open positions per strategy; four rankings; receipts of scanners that are not in the map are listed apart.
- DB-S180 INTERPRETATION: (a) silence is judged whenever the market is open (09:15 to 15:30), although the settings call the rule "entry-window gated" (DGC L27); a strategy without a signal reads red from 09:15 on, before the entries begin at 10:00, and the three delivery strategies are judged by the same minutes; (b) the capital that remains is counted from the intraday share for every strategy (L160-169), also for the three delivery strategies; (c) the small line of the win rate divides by all closes, the table by wins and losses only (L58-60, L373-383).
- DB-S181 FACT: the download of screen 03 has 18 columns and the same four filters; "Allocated" is used plus remaining of the intraday share (L394-472).
- DB-S182 FACT, ranking (VSR, screen 19): every configured strategy, closed trades of the period, a score of four parts (35 % share of the profit, 25 % win rate, 20 % average win, 20 % number of trades), a trend against the period before with a band of 5 points; without trades no score.
- DB-S183 INTERPRETATION: (a) "This Week" and "This Month" (L70-71) are the last 7 and 30 dates (DB-S137); (b) for "today" the period before is the calendar day before, so on a Monday no trend can be calculated; (c) a line "N strategies need immediate review" appears for any falling trend, although a comment says that no advice is given (L366-384); (d) the average win rate and profit factor are plain averages over strategies, whatever their number of trades (L391-398).

## 7. Analysis over a period

### 7.1 Results (VAP, screen 09)

- DB-S184 FACT: closed trades by the time of their exit; a trade with a net result of exactly zero is neither win nor loss; profit factor only with a losing trade; the comparison is the period of the same length before; charges that were estimated are counted and named. Four older builders in the same file serve the addresses that no page asks for.
- DB-S185 FACT: (a) the text says that exits outside 09:15 to 15:30 are "counted separately" (L177-187), but the panel leaves them out without a count (L291-304). INTERPRETATION: (b) the drawdown starts from the result after the first trade, not from zero (L243-271), so a first loss belongs to no drawdown; (c) the length of a drawdown is calculated from the day of the month (L274-288), so over the end of a month it is missing or too short.
- DB-S186 FACT, two older builders: a scanner quality of accepted share × trades × win rate, and five fixed values for the state of a strategy (L500-599). Screens 20 and 21 calculate differently.

### 7.2 Settings (VCV, screen 16)

- DB-S188 FACT: ten tabs with every value of the stored settings copy, cards for the shared limits, a panel with nine pairs intraday and delivery, scoring weights, slippage, costs, the comparison with the last different copy and the history over 40 copies; "Changed By" always unavailable. All 38 names of settings that the file reads exist in the tracked files.
- DB-S189 FACT, two statements of the screen compared with the engine: delivery entries are tested against their own four limits, and the breaker for losses in a row is shared (`capital/risk_engine.py` L327-336, L545-585, L652-682; `capital/position_sizer.py` L374-384). They agree.
- DB-S190 FACT: the stored copy holds the whole set of settings, scoring, costs, limits of the broker, scanner map, holidays and slippage included (`core/config_loader.py` L2420-2450), and its hash covers all of them, but both comparisons look at the part `system` only (L56-62, L147, L747, L758). INTERPRETATION: (a) a change of the pass score, a cost, the scanner map or the holiday list changes the hash without a line that says what changed; (b) the hash also moves when only a comment is edited (`core/config_snapshotter.py` L115-133); (c) the text that the scanners are not in the copy (L13-14, L136-139) is wrong for the scanner map; (d) pass score, weights and costs are read from the files of the moment, while the header names the stored copy as the source.
- DB-S191 FACT: without a copy of today the newest older copy is used and marked "config_snapshot" with its own date; the mark "yaml_fallback" appears only when no usable copy exists at all, although the comment says "without today's snapshot the screen reads the YAML" (L712-718; DBR L627-641). INTERPRETATION: (a) the banner of the older view compares with the calendar day before, so on Mondays it cannot be evaluated; (b) of the costs only the intraday values of two taxes stand on the card, although the file holds separate delivery values; they are reachable in the tab for the broker; (c) five groups of settings without an entry in the table are called "System" in the history (L25-51, L357-361).

### 7.3 Execution (VEA, screen 11)

- DB-S192 FACT: the trades created in the period with three stored times in milliseconds (signal to order, order to fill, total; written at the fill by `orders/order_manager.py` L454-502), the times of the screening steps, a class of delay (up to 2 s fast, up to 5 s moderate, above slow, without a total unmeasured), the state of the trade apart from it, and a test that the parts give the total. Delays of risk, capital and exchange are named as not measured, with a reason, never as zero.
- DB-S193 FACT (checked in the text): the column `order_execution_log.exchange_timestamp` exists (`core/schema.sql` L1071) and the one program that writes the table hands over no value for it (`orders/slippage_recorder.py` L127-149); no program stores the time of a risk test.
- DB-S194 FACT: the text "no capital-evaluation timestamp is recorded anywhere in the system" (L27, L99-100; the same thought in VTL L663-664) is too wide: every reservation writes a ledger row of the type RESERVE with its time and the signal's number (`core/schema.sql` L518-531; `capital/fund_manager.py` L560-606). The end of the capital step is stored for every signal that got a reservation.
- DB-S195 INTERPRETATION: (a) an entry that was cancelled before a fill is shown as "PENDING" with the remark "entry order still open", because only rejected and failed are tested (L172-192, L352-361; for example `orders/eod_squareoff.py` L894-898); (b) the screening time lies inside the time from signal to order, but the text does not say so; the listed stages cannot be added; (c) the picture per minute covers every calendar day of the period, weekends included, calls them session days and says "a quiet minute is a real zero"; for today it also draws zero for minutes that are still to come (L591-636, L775-784); (d) "Total Orders" is the number of trades (L732).

### 7.4 Slippage (VSA, screen 10)

- DB-S196 FACT: the rows of `trade_slippage_log` (one per completed trade): allowed = the smaller of stop distance × fraction and the cap, then the hard maximum, with the fraction stored at the trade when there is one; below 60 % of it "within", up to 100 % "near", above "exceeded"; without a measured slippage "unmeasured", never a pass. The panel by price has five groups of its own, made from the price of the system; the settings and the stored column have six bands, and the file and the answer say so (VSA L78-91).
- DB-S197 FACT (compared): for the mode in the settings (`sl_fraction`) this is the order path's own calculation (`orders/order_placer.py` L325-361), exceptions and hard maximum included.
- DB-S198 INTERPRETATION: (a) the order path stops an entry also on a flat percentage (`also_apply_pct_check`, on; `orders/order_placer.py` L387-389); the screen neither uses nor names this second limit (L134-173), so a fill above it can read "within"; (b) "Total Orders" and the "share of the filtered order population" count completed trades (L468-482); open positions and refused entries are missing without a word. FACT: orders outside the market hours are counted and named here (L493-497), unlike in DB-S185.

## 8. Live activity, holdings, scanners, strategy health

### 8.1 Live activity (VLA, screens 18 and 02)

- DB-S199 FACT, screen 18: one feed of today's stored events from nine readers in eight categories, newest first; beside it counters, pipeline, strategies, winners and losers, four system events, alert banner, the rate of the last hour, open positions and capital. Live result, change of the open positions, passed risk tests and two kinds of system events are declared as gaps (L599-627).
- DB-S200 FACT, screen 02: the same builders, only rows of today, and a choice of ten: at most one signal and four of each other category; the number left out is given.
- DB-S201 FACT: the reader gives the newest 400 signals of the day (DBR L3803-3828), and the risk events are taken from the same rows (L313-337, L547, L1145). The address returns the limit (`cap`, L571), but the page does not show it (text search), although a comment says that "the screen states the cap rather than silently truncating" (DBR L3801-3802) and `total_today` "is every row the sources produced" (L1180-1183). INTERPRETATION: on a day with more than 400 signals older refusals by the risk tests are missing and the totals stop at the limit. HISTORICAL: comments of 18-Aug measured 3,568 signals by early afternoon and 24 to 50 per minute (L1053-1056); at that rate 400 rows are 8 to 17 minutes.
- DB-S202 FACT: (a) the category "Alert" and the banner "Critical Alerts" read `telegram_alerts`, which no program writes (DB-S160); no gap is declared for them; (b) "Recovery Triggered" is called evidenced (L618-622), but no program writes RECOVERY; (c) an "Order Filled" event prints the planned price, not the price of the fill (L233, L250-256); (d) "Order Created" keeps the state "Processing" after the fill (L236).
- DB-S203 INTERPRETATION: (a) "Trading Status" reads "ACTIVE" from the clock and the kill switch alone (L653-664); neither the trading unit nor the engine's answer is looked at, so it can read active while the program is down; (b) the kill row on screen 18 has no test of its date, which the author added to screen 02 after an old kill had been shown as one of today (L338-346, L1151-1159); (c) "yesterday" is the calendar day before, and the card prints its date (L521-525).

### 8.2 Holdings (VHO, screen 22)

- DB-S204 FACT: every open position of any date beside the newest run stored in `position_reconciliation`: equal = "Matched", other quantity = "Minor Difference", only on one side = "Mismatch", no record = "Not Reconciled". Prices are always unavailable; the value is at cost. The text says itself that the check at 15:45 reads the broker's positions only, never the holdings, so a delivery position that has settled appears as missing at the broker (L22-33, L141-147; `scripts/reconcile_positions.py` L158).
- DB-S205 FACT: the screen expects a row with the symbol `ALL` after a failed read of the broker and concludes from it whether the broker was reachable (L214-227, L261-265). The job returns that row before it writes to the table (`scripts/reconcile_positions.py` L244-254; the inserts stand at L296-298). INTERPRETATION: after a failed read the page shows the run before and "broker reachable" stays true.
- DB-S206 FACT: a run writes one row for each symbol held on either side, and none when both sides are empty (`scripts/reconcile_positions.py` L256-298). INTERPRETATION: after a day without positions the newest stored run is an older one; its differences stay on the page under "the most recent 15:45 reconciliation run". Its date is printed; its age is not judged.
- DB-S207 FACT: no program sets `position_reconciliation.resolved_at`, so "last correction" can be filled by hand only (L600-611). A bracket product is shown as "Other" here (L97-102, L150-155) and as intraday elsewhere (DB-S055). The panel of the broker shows account and broker name of the session row (L576-597; type and place only).

### 8.3 Scanners and strategy health (VSN, VHE; screens 21 and 20)

- DB-S208 FACT, screen 21: built from one VST build, today's refusals by state and the scanner map (16 scanners for 16 different strategies, each with the same name). Quality = four parts of 25 %; the refusals in four named groups, with every state listed; a history of the health is declared as having no source.
- DB-S209 FACT: "Signals This Week" adds eight dates here, today and the seven before (L270-272, L301-303, L361), and seven dates on screen 20 (VHE L481-482, L529-531), although a comment says that one shared number keeps both equal (L125-128). "Active Scanners" counts the scanners whose strategy is not switched off, not those that sent something (L482-495; the comment says so).
- DB-S210 FACT, screen 20: five states (disabled, silent, warning, quiet, healthy), a score of five parts (activity 30, signal quality 25, acceptance 20, trades 15, errors 10), a trend, the two limits of silence (for reading only), five counts of warnings; two panels are declared without a source.
- DB-S211 INTERPRETATION: (a) the trend divides the seven calendar days before by seven, weekends and holidays included (VHE L152-172, L208-210), and compares them with a day that is still running; so a normal strategy reads falling in the morning and rising later, and the panel then says that "strategy performance" is improving or declining, although only signals are counted (L562-574); (b) a part without a base counts as zero: a strategy without orders loses the ten points for errors, and before the first signals of the day every strategy has 0 (L122-149).
- DB-S212 FACT: "No Trades" counts every switched-on strategy without a trade today, at any hour and on weekends (VHE L548-549); "Scanner Offline" is limited to the market hours (L550-552). INTERPRETATION: outside the market hours silence is not judged, so a strategy without order problems reads "Healthy" and counts as active (L345-362).
- DB-S213 FACT (text search): no service writes a file or a row. INTERPRETATION: the services name many missing values openly, with a reason; the points of this file are places where a label or comment says something else than the calculation.

## 9. Figures of limits against the engine's own rule

The engine's files were opened for this comparison only; they belong to other topics (A03, A09).

- DB-S215 FACT, daily loss. Engine: the sum of all changes of today in the fund ledger, gains and losses together, set to zero by the reset row of the evening (`core/state_store.py` L2647-2680; `capital/fund_manager.py` L1597-1609), against the percentage of the current total (`capital/risk_engine.py` L692-722); the unrealised part is only logged at the settings of the snapshot. Dashboard: the losing closes alone, against the percentage of the day's opening capital (DBR L331-340; VCA L140-145; ARC L25-65); recorded as decision D2 (`docs/G2a_capacity_inventory.md` L278). INTERPRETATION: the "used" figure can stand near or above the limit on a day whose net result is far from it, and after the reset the engine's figure is zero while the page keeps the losses of the day.
- DB-S216 FACT, losses in a row. Engine: closes of today only (`capital/risk_engine.py` L345-350, "FIX-183: scope the streak to TODAY"; `core/state_store.py` L972-998). Dashboard: the last 200 closes of any date (DBR L552-571), on the capacity page (VCA L166-167) and on the risk page (ARC L51). INTERPRETATION: on the day after a losing run the page can show the limit as reached ("BREACH") while the engine starts at zero and refuses nothing.
- DB-S217 FACT, delivery trades of the day. Engine: only trades in an executed state (`core/state_store.py` L879-893). Dashboard: every delivery entry order placed today, whatever became of it (DBR L321-328). For all trades the same difference was corrected on 14-Aug (DB-S042), for this row not.
- DB-S218 FACT, open positions. Engine: open, partly filled and waiting for the fill, plus running reservations and the new trade itself (`core/state_store.py` L639-656; `capital/risk_engine.py` L585-618); a delivery entry counts delivery positions only. Dashboard: the same states plus "exiting", without reservations (DBR L299-306). Small differences while an exit or a reservation is under way.

## 10. Which clock, base and fallback each service uses

| Service | Describes | Base | Without a source |
|---|---|---|---|
| VFR | the moment | the dashboard's clock and DGC; no holidays | defaults written in the file |
| VSB | today | session, account list, ledger, webhook receipts | dash; "INACTIVE" for a missing kill row |
| VPS, VST, VCA | today | stored rows of today; VCA also the engine's health answer | grey at zero; "AWAITING", "UNAVAILABLE", "INERT" |
| VCO | the moment | settings plus the control address | "UNKNOWN", "NOT INSTRUMENTED"; the setting instead of a live value in one case (DB-S144) |
| VAU, VSL, VTL | a window of dates, default 7 | stored rows and log files | named gaps |
| VSH | the moment | unit commands, engine answer, timed question to the database, preflight rows | "UNKNOWN", "NO DATA", "NOT INSTRUMENTED" |
| VSR, VAP, VEA, VSA | a period | closed trades, or trades created in the period | no value instead of zero |
| VCV | the newest settings copy | `config_snapshots`, files for scoring and costs | the file, marked "yaml_fallback" |
| VLA | today | nine readers, 400 rows each | named gaps; none for the alerts (DB-S202) |
| VHO | the newest stored reconciliation | `position_reconciliation` and open trades | "Not Reconciled" |
| VSN, VHE | today, trend against 7 days | one VST build | no score for a switched-off strategy |

## 11. Points for the AUDIT

| ID | Point | Statements |
|---|---|---|
| DB-P019 | The switch for table export closes a button on three screens without a download; the 16 workbook addresses neither ask for it nor test it | DB-S108 |
| DB-P020 | Addresses that no page asks for (19 of 70), among them the only view of jobs against heartbeats and the raw log viewer; the job list has no due time or holiday | DB-S111, S135, S222 |
| DB-P021 | The control screen, its texts and the summary: a way to send actions exists, nothing in the snapshot answers it, the older text says no write path exists | DB-S109, S140, S144 |
| DB-P022 | The message switch is read from a key that does not exist | DB-S141 |
| DB-P023 | "Minimum Eligible Score" is taken from the chain that does not decide | DB-S145 |
| DB-P024 | "Control History" and "Last Control Change" show records of any kind; control actions are not among the sources | DB-S146, S149 |
| DB-P025 | Trading readiness and the broker tiles rest on tables that no program fills | DB-S155, S156, S157 |
| DB-P026 | Alert colours do not know the Control Tower's severities; overall state includes a unit that is "activating" by design | DB-S158, S159 |
| DB-P027 | Alerts and "Recovery" shown from sources without a writer, and not named as gaps | DB-S160, S163, S202 |
| DB-P028 | System logs: fields of the health record that do not exist; counts over the last 2,000 lines without a notice; references that move | DB-S164, S165 |
| DB-P029 | Trade logs: states of the entry gate shown as rejections; losing trades counted as successful; the newest critical changes left out | DB-S167, S169, S170 |
| DB-P030 | The red of failures in the pipeline can never appear | DB-S172 |
| DB-P031 | No holiday knowledge: a weekday holiday counts as a market day; every enabled strategy can read red | DB-S138, S175, S180 |
| DB-P032 | "Entry window" with two ends; a full count reads "BREACH" | DB-S138, S177 |
| DB-P033 | Remaining capital of delivery strategies counted from the intraday share | DB-S180 |
| DB-P034 | "This Week", "This Month", 31 dates and eight dates: periods whose label and length differ | DB-S128, S137, S183, S209 |
| DB-P035 | Drawdown, time-of-day panel and length of a drawdown | DB-S185 |
| DB-P036 | Settings screen: changes outside `system` give a new hash and no line; the source named in the header is not the source of the scores and costs; the fallback text | DB-S190, S191 |
| DB-P037 | Execution: cancelled entries shown as pending; zero for minutes still to come; the statement about the capital time | DB-S194, S195 |
| DB-P038 | Slippage: a second limit of the order path is not named; "orders" are completed trades; the older address calculates differently | DB-S113, S114, S198 |
| DB-P039 | Live activity: 400 newest signals, risk refusals from the same rows, a limit that is not shown | DB-S201 |
| DB-P040 | "Trading Status: ACTIVE" without looking at the program; an old kill row without its date test | DB-S203 |
| DB-P041 | Holdings: a failed read of the broker leaves the old run and "broker reachable"; a day without positions leaves old differences | DB-S205, S206, S207 |
| DB-P042 | Strategy health: trend against calendar days and a running day; a missing base counts as zero; "healthy" outside the market hours | DB-S211, S212 |
| DB-P043 | Limits: losses in a row over 200 closes of any date; daily loss without gains and with another base; delivery trades counted differently | DB-S215, S216, S217 |
| DB-P044 | Two bases for the capital shares; the header's "cannot disagree" | DB-S120, S139 |
| DB-P045 | Screen 06: counts and summary of the whole day; a download with two columns that its own text excludes; three workbook writers | DB-S126, S127 |
| DB-P046 | Texts that no longer describe the program: retention of the report folder, processor and memory, the pipeline clock, the audit address | DB-S117, S132, S154, S173 |
| DB-P047 | Settings copies: a change taken back on the same day is not recorded (writer of another topic) | DB-S152 |
| DB-P048 | "Delivery Trading ON" without a look at `delivery_enabled`, which decides at the broker adapter (A02 K-05, A16 CW-20) | DB-S229 |
| DB-P049 | Two settings described as in use that no calculation uses: the multipliers by performance and the extra margin for stop orders | DB-S226 |
| DB-P050 | The row "Signal Queue" asks for a field that the answer does not have, and names a stopped trader as the reason | DB-S228 |
