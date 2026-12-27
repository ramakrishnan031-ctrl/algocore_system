
## 6. The pages of the dashboard

SOURCE of every page is the table of pages in DAP; INPUT are the addresses under `/api/` that its script asks for, again at every refresh (5 or 60 seconds; DP-S003). STORAGE is none: a page keeps its values in the browser until they are replaced. NEXT is a person. The table gives the other links. GUARD tells how a page treats a failed request and a cut list; without an entry the general rule holds: the old values stay without a word (DP-S004, S056).

- CH-S073 **base.html**, frame of every page, with **components.html** and **components.js**. INPUT: `/api/dashboard`. LOGIC: refresh time from the answer; tells the page to load again. GUARD: code 401 leads to the login; another failure writes a short text into the bar and keeps the old values. VALUE: mode, engine up or down, kill switch, phase, date, time. OUTPUT: the bar, the menu, a banner for a halt; a missing amount becomes ₹0.00. (DP-S001 to S008)
- CH-S074 **login.html**. INPUT: a form with three fields (names only). LOGIC and GUARD: DAU. OUTPUT: a session, or the form again. (DP-S009; DB-S010)

| ID and page | INPUT | LOGIC in the page | GUARD | VALUE and OUTPUT | Statements |
|---|---|---|---|---|---|
| CH-S075 `dashboard.html`, screen 02 | dashboard, pipeline, capacity, strategies, pnl, alerts | shares, best and worst, colours of the bars | the code of an answer is not looked at; one failure stops all six updates | today: 12 counters, stages, limits, services, ten events | DP-S010 to S017 |
| CH-S076 `strategies.html`, 03 | strategies | filters, families, counts of active | a date box without effect | today: 18 columns; download | DP-S026 to S031 |
| CH-S077 `signals.html`, 04 | signals | filters in the loaded rows, stages | notice at 500 rows | one date: nine counters, 14 columns; closed download | DP-S032 to S036 |
| CH-S078 `orders.html`, 05 | orders/screen | joins the execution data, panels from the loaded rows | goes back to page 1 at each refresh; no notice of the limit | one date: 18 columns; a download link without an address | DP-S037 to S043 |
| CH-S079 `positions.html`, 06 | positions/screen | filters in the browser | the counters stay those of the whole day | today and all open: 20 columns; download; a closed dialog | DP-S044 to S047 |
| CH-S080 `trade_explorer.html`, 07 | trades/screen | filters on the server | keeps page and filters; no notice at 2,000 rows | 31 dates: 23 columns; download | DP-S052 to S055 |
| CH-S081 `capital_risk.html`, 08 | risk, capital, capital/segments, exposure, capacity, alerts, pnl | shares, a curve made from ledger rows | no treatment of a failure; dash for a missing value | today: ten panels; closed download | DP-S074 to S078 |
| CH-S082 `pnl_analytics.html`, 09 | analytics/pnl, alerts | period, comparison | notice of the limit | a period: summary, curve, drawdown, heat maps; closed downloads | DP-S064, S065 |
| CH-S083 `slippage.html`, 10 | analytics/slippage | filters, ranges | shows the reason of a failed load; notice of the limit | a period: 14 columns; downloads | DP-S066, S067 |
| CH-S084 `execution.html`, 11 | analytics/execution | classes, filters | shows the reason of a failed load; notice of the limit | a period: 17 columns; download | DP-S068, S069 |
| CH-S085 `services.html`, 12 | system-health | cuts the start time out of a text | shows the reason of a failed load; gaps named | the moment: services, database, readiness; downloads | DP-S072, S073, S087 |
| CH-S086 `audit.html`, 13 | audit-screen | filters that take effect with a button | an applied copy survives the refresh | a window: nine columns; download | DP-S088, S089 |
| CH-S087 `trade_logs.html`, 14 | trade-logs/screen, trade-logs/detail | nine filters | a typed filter takes effect with the next refresh | a window: ten columns; download | DP-S090 to S092 |
| CH-S088 `logs.html`, 15 | system-logs/screen, system-logs/detail | five choices, five searches | the same; number of lines read is shown, not the lines left out | a window: eight columns; download | DP-S092 to S094 |
| CH-S089 `config.html`, 16 | config/screen | a search word | a mark for the source | the newest copy: ten tabs; download | DP-S079, S080 |
| CH-S090 `controls.html`, 17 | controls/screen; sends controls/action | setting beside running value | "applied" only with an answer of code 200 | the moment: settings and tiles; five actions; download | DP-S081 to S085 |
| CH-S091 `live_activity.html`, 18 | live-activity/screen | nine filters, pause | gaps named, not the one of the alerts | today: feed, stages, rates; download | DP-S070, S071, S097 |
| CH-S092 `strategy_ranking.html`, 19 | strategy-ranking/screen | five ways of ranking | fixed text "Live data connected" | a period: 16 columns; download | DP-S057 to S059 |
| CH-S093 `strategy_health.html`, 20 | strategy-health/screen | counters that filter; silence limit for the view | the same fixed text | the moment: 12 columns; download | DP-S057, S060, S061 |
| CH-S094 `scanner_attribution.html`, 21 | scanner-attribution/screen | none beyond the display | the same fixed text | today: 15 columns; download; outside links | DP-S057, S062, S063 |
| CH-S095 `holdings.html`, 22 | holdings/screen | filters on the server | the same fixed text; the date of the run is printed | the newest run: 15 columns; download | DP-S048 to S051, S057 |
| CH-S096 `capacity.html`, `pnl.html`, `statistics.html` | capacity; pnl; statistics | display only | missing charges print ₹0.00 in the second | today | DP-S017, S023, S024 |
| CH-S097 `alerts.html`, `reports.html` | alerts; reports | display only | a closed button while the switch is off | today; the files that exist | DP-S019, S020 |
| CH-S098 `capital.html`, `exposure.html`, `risk.html`, `vm.html` | capital; exposure; risk; vm | colours from 80 and 100 % in the third | none | today; the moment | DP-S018, S021, S022, S025 |

- CH-S099 Files of A15 without a chain of their own: the documents, dated reports, tests, pictures, marker files, the style sheet and the two bought-in libraries have no input, calculation or output in the running system. They are described in DP-S100 to S151 and listed in the coverage ledger (FI). The tests check programs of this section on invented data (DP-S128).
