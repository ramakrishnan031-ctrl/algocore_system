
## 7. Every metric and statistic, from its source to the place where it is seen

"How often" is a declaration (CRON, REG) or the refresh of an open page; it does not prove that a value was made. "Seen by" names every reader that the text search found.

### 7.1 Metrics about the running program and the machine

| ID and metric | Source | Calculation | How often | Kept in | Seen by | Statements |
|---|---|---|---|---|---|---|
| CH-S101 Health of the engine | trades of today, session token, kill row, retries, threads | all in order = healthy, else degraded | at each request | nowhere | the check before the market of 09:14 (A20); the header bar of the dashboard and screen 12 | SP-S091, S094; DB-S020 |
| CH-S102 Counts of the day at `/metrics` | signals, orders, trades, ledger, kill row | counts; three values always 0 | at each request | nowhere | two checks before and after the opening (A20); no page | SP-S092, S094, S196; DB-S224 |
| CH-S103 Five numbers at `/metrics/prometheus` | the same | plain text; unreadable = 0 | at each request | nowhere | no reader in the snapshot | SP-S092, S094 |
| CH-S104 Counters of acts of the parts | calls inside the trading program | a number for each part since the start | each act; printed once at the orderly end | memory; then lines `effect_census` of the system log | no program; a person who reads the log | CL-S040 to S045 |
| CH-S105 Counters of evidence written, failed | the recorder of evidence | a number for the India day | each capture | memory; a ledger of failures; log lines | A14's alert at a failure; no reader of the files except the copy job (A03) | CL-S026 to S031 |
| CH-S106 Load, memory, threads, open files | the machine and the script's own process | −1 when the library is missing | every 5 minutes (declared) | `system_metrics` | the summary of 16:16; `/api/vm` and screen 12 for the disk curve | SP-S130, S131; DB-S068, S112, S154 |
| CH-S107 Daily lowest, highest, mean, 95 % value; drift | `system_metrics` of today; highest of earlier days | values from 0 up; none = 0; 80 % of the earlier highest | 16:16 (declared) | `system_metrics_daily` | Telegram on a drift (A14); no page | SP-S132, S133 |
| CH-S108 Share of the disk in use | the file system | five rules in five programs | hourly to daily (declared); page requests | `system_metrics`, `control_tower_trends` | A14's alerts; the tower's page; screen 12, `/vm`; SYM's report | CT-S007, S013; SP-S001, S131, S175; DB-S031, S032 |
| CH-S109 Size of copies, logs, database | the folders; the main file | difference to the earlier row: 500 and 300 MB | 17:05 (declared) | `control_tower_trends` | the tower's finding and page | CT-S006, S013, S030 |
| CH-S110 Answer time and size of the database | a timed question | milliseconds; above 500 a warning, above 2,000 a failure | each load of screen 12 | nowhere | screen 12 | DB-S062, S153 |
| CH-S111 State, start and restarts of the units | `systemctl` | words mapped to four states | page refresh; liveness probe every 5 minutes, alert probe 08:20 (declared) | `liveness_alarm_state.json` for an incident | screens 02 and 12; A14's alerts | DB-S029, S153; SP-S101 to S104, S111 |
| CH-S112 Heartbeats of the jobs | rows written by the jobs through A16's helper | the newest of the day for each job | each run | `cron_heartbeat` | the tower; SYM; `/api/services` (no page); screen 15; A16's programs | CT-S017, S047; SP-S175; DB-S061, S097, S111 |

### 7.2 The Control Tower

| ID and metric | Source | Calculation | How often | Kept in | Seen by | Statements |
|---|---|---|---|---|---|---|
| CH-S113 Findings | seven checks | identity, severity, open or closed | 17:05 on trading days (declared) | `control_tower_findings` | Telegram for CRITICAL and new HIGH; the page; screens 12, 13 | CT-S009, S027, S030, S042; DB-S063, S147, S158 |
| CH-S114 Score and band | the open findings | weights 100, 50, 20, 5, 1; limits 50, 150, 300 | the same | `control_tower_trends`, `control_tower_status` | the message and the tower's page only | CT-S004, S005, S042, S048 |
| CH-S115 Age of the six stages of the day | newest rows of six tables, one end mark | present, late by 15 minutes, missing | the same | `control_tower_freshness` | the findings and the tower's page | CT-S024, S025, S042 |

### 7.3 Results, risk and quality of trading

| ID and metric | Source | Calculation | How often | Kept in | Seen by | Statements |
|---|---|---|---|---|---|---|
| CH-S116 Net result of the day | (a) ledger rows, (b) closed trades by exit, (c) closed trades by creation | sums; three bases | page refresh; 16:07 for the review (declared) | only in the workbook | header bar, `/pnl` (a and b); screen 06 (b); the review (a, b and c); `/metrics` and SYM (c) | DB-S045, S059, S060, S086, S139; RP-S067, S080; SP-S092, S172 |
| CH-S117 Win rate | closed trades | wins ÷ decided trades; in one block of the review ÷ all trades | the same | the workbook | review, screens 02, 03, 07, 09, 19, 21, `/statistics` | RP-S061, S065; DB-S091, S115, S179, S184 |
| CH-S118 Drawdown | results in the order of exits | screen 09: fall of the running result from its highest value; screens 06 and 07 give the name "Highest Drawdown %" to the worst price move of one trade (`mae_pct`; `positions.html` L435, `trade_explorer.html` L526); the retired report also uses it for the largest single loss | page refresh | the retired workbook | screens 06, 07, 09 | DB-S185; DP-S152; RP-S004, S010 |
| CH-S119 Daily loss against its limit | losing closes of today in the ledger | without gains; share of the opening or of the newest total | page refresh; 18:45 for SYM | SYM's report file | screens 02, 08, `/risk`, `/capacity`; SYM by its own rule | DB-S044, S119, S215; DP-S076; SP-S172 |
| CH-S120 Losses in a row | the last 200 closes of any date | counted back to the first result of zero or more | page refresh | nowhere | screens 02, 08, `/risk`, `/capacity` | DB-S048, S176, S216 |
| CH-S121 Capital: opening, used, free | first INIT row; newest INIT or SYNC row; margins | two bases for the shares | page refresh; 16:07 | the workbook | screens 02, 06, 08, `/capital`; review | DB-S045, S046, S086, S120; RP-S067, S073 |
| CH-S122 Exposure | stored position value, else quantity × price | total, per strategy, symbol, sector | page refresh | nowhere | screen 08, `/exposure` | DB-S057, S122 |
| CH-S123 Limits in use ("capacity") | settings copy; counts from rows | used ÷ limit | page refresh | nowhere | screens 02, 08, `/capacity` | DB-S176, S177, S217, S218, S228 |
| CH-S124 Signals received, accepted, rejected | `webhook_audit` sums; stored signals | families of states | page refresh; 16:07 | the workbook | header bar, screens 02, 04, 18, 21; review; `/metrics` | DB-S040, S051, S076, S098; RP-S057, S089; SP-S092 |
| CH-S125 The stages of a signal | counts and last times | 13 stages on screen 02; six on screen 18 | page refresh | nowhere | screens 02, 18 | DB-S100, S101, S172; DP-S097 |
| CH-S126 Slippage | `trade_slippage_log`, trades | actual against allowed; three rules | page refresh; 16:07; 18:45 | the workbook, SYM's report | screens 05, 07, 10; review; SYM; the journal's "HIGH" | DB-S070, S090, S113, S114, S196; RP-S062; SP-S152, S173 |
| CH-S127 Time from signal to order to fill | three stored times | classes 2 and 5 seconds | page refresh | nowhere | screen 11 | DB-S071, S192 |
| CH-S128 Best and worst price of a trade | candles between entry and exit | by the store (A03) | 15:50 (declared) | `trade_excursions`, a record of the run | review; screens 06, 07, `/statistics`; the coach program; the tower for a failed run | SP-S160 to S164, S204, S061; RP-S074; DB-S067, S085; CT-S019 |
| CH-S129 Share of the best price reached | excursions and trades | (exit − fill) ÷ (best − fill) | 16:07; 16:10 | the workbook; the journal's column stays empty | review | RP section 2.9; SP-S154 |
| CH-S130 Strategy badge, score, health, rank | counts, results, silence | four different scores | page refresh | nowhere | screens 02, 03, 19, 20, 21 | DB-S175, S182, S186, S208, S210 |
| CH-S131 Statistics of a symbol (previous close, volume, ATR, RSI) | daily candles before the date | one function, 20 and 14 days | when its caller runs (A18) | with the caller (A18) | `scripts/forward_shadow_record.py`; no display of A15 | CL-S050, S051 |
| CH-S132 Differences of candles | five drawn symbols, broker's candles | by the text of the time | 17:00 (declared) | `reports/integrity/` | Telegram on a difference | SP-S070 to S075, S201 |
| CH-S133 Counts of the system review | twelve checks | in order, warning, violation | 18:45 (declared) | `reports/system_manager/` | Telegram, alert file (A14) | SP-S170 to S183 |

- CH-S134 INTERPRETATION over the three tables: (a) four groups of values are made and kept, but no page or program reads them: the rows `effect_census`, the daily metrics (read only by the program's own drift test), the score and band in the tower's tables, and the plain-text numbers; (b) several names stand for more than one calculation (net result, win rate, drawdown, slippage limit, share of the capital, strategy score); (c) times and ages are shown for events (the last signal on screens 03, 20 and 21, the age of a signal on screen 04 and of a position on screen 06, the last run on screen 22), but no page shows how old the figures themselves are after a failed refresh. (Statements in the tables; DP-S004, S049)
