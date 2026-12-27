## 8. The metrics and their way to a display (group C, question 10)

FACT: the CH file, section 7, follows 33 metrics and statistics from the source to every reader: source, calculation, how often, where kept, who sees it. In brief:

| Group | Source | Made | Kept | Seen by a person in | Entries |
|---|---|---|---|---|---|
| health and numbers of the running program | database, token, kill row, threads | at each request | nowhere | header bar, screen 12; two checks of A20 | CH-S101 to S103 |
| acts of the parts; evidence written | the running program | as they happen | memory, then log lines or files | nowhere | CH-S104, S105 |
| machine, disk, sizes, units, heartbeats | the machine, the folders, the jobs | every 5 minutes to daily (declared), page requests | three tables, state files | screens 02, 12, 15, `/vm`; the tower's page; alerts | CH-S106 to S112 |
| Control Tower | seven checks | 17:05 (declared) | five tables, a page | Telegram, the page; findings on screens 12 and 13 | CH-S113 to S115 |
| results, risk, quality of trading | trades, orders, signals, ledger | page requests; 16:07 (declared) | the workbook only | review, screens 02 to 11 and 18 to 22 | CH-S116 to S130 |
| statistics of a symbol | daily candles | when a job of A18 runs | with that job | nowhere in A15 | CH-S131 |
| candles, day's checks | broker's candles, twelve checks | 17:00, 18:45 (declared) | report files | Telegram, files | CH-S132, S133 |

### 8.1 One name, several calculations

| Name | Calculations found | Evidence |
|---|---|---|
| net result of the day | ledger rows; closed trades by the date of the exit; closed trades by the date of creation | CH-S116 |
| win rate | wins ÷ decided trades; wins ÷ all trades with a result | RP-S065 |
| drawdown | fall of the running result; largest single loss; worst price move of one trade | CH-S118 |
| daily loss against the limit | losing closes only (dashboard); gains and losses together (engine, A09); trades by date of creation (System Manager) | DB-S215, SP-S172 |
| losses in a row | over the last 200 closes of any date (dashboard); today only (engine, A09) | DB-S216 |
| free capital | opening less margin; opening less full value of the positions; shares of the newest known total | DB-S045, S086, S120 |
| allowed slippage | the order path's own calculation (screen 10); without exceptions and hard maximum (older address); a flat 0.5 % (journal) | DB-S113, S114, S197; SP-S152 |
| score of a strategy | badge; ranking; quality of the older address; quality of screen 21; health | CH-S130 |
| used disk | five programs, five rules | CT-S007, DB-S032 |

- FACT: the texts themselves claim one definition in some of these places ("cannot disagree", "the ONE definition"; DB-S139, RP-S065). Whether a difference was intended is for the AUDIT.
- FACT: three metrics are stored but shown nowhere: load and memory of the machine (their stored values were −1, HISTORICAL), the daily summary of the metrics, and the tower's score outside its own page and message (DB-S068, SP-S131, SP-S132, CT-S042, CH-S134).
