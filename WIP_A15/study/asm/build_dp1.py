import sys, re; sys.path.insert(0, "/home/user/a15/study/tools")
import asm, heads
a = asm.Asm("/home/user/a15/study/notes/P6_PAGES.md")
N = a.new; A = a.add
a.other("DOCS", "DP-S100..159")
a.raw(heads.head("the dashboard, part 3: the pages",
 "The 33 page texts (templates) and the shared script of the dashboard in `ops_dashboard/frontend/` (question group D of the A15 opening direction): what each page shows, how it is refreshed, what a logged-in person can choose, send or download, and where a page says something else than the value behind it. The program frame and the readers are in part 1 (`A15_DASHBOARD_FRAME_AND_READERS_2026-12-27.md`), the addresses and services in part 2 (`A15_DASHBOARD_ROUTES_AND_SERVICES_2026-12-27.md`)."))
a.h("## 0. Conventions")
a.raw(heads.CONV + """
- Page names are the file names in `ops_dashboard/frontend/templates/`; `components.js` stands in `ops_dashboard/frontend/static/`. The short names of programs are those of part 1 and part 2, section 0.
- Method (D-76, D2 and D3): every line of text, expression, comment and script of the 33 page files and of `components.js` was read; style attributes, class lists, drawing coordinates and embedded pictures were passed over. The dashboard was never opened in a browser, so nothing is said about how a page looks. No line of a style sheet or of the two bought-in script libraries was studied.
- "No writer" means: a text search of the whole snapshot found no program that writes the table. What a table holds at runtime is UNKNOWN / NOT ESTABLISHED.
- `UNPUSHED_LEDGER.md` and `docs/audit/VISUAL_APPROVAL_LEDGER_19-Aug-2026.md` are quoted as HISTORICAL texts; they are not files of A15.""")
# ---------------- 1
a.h("## 1. The pages")
N("DP-S098", "FACT: 33 files = `dashboard.html` for `/`, 29 pages from the table in DAP L272-295, the login page, the shared frame `base.html` and the shared parts `components.html`. The menu holds 21 links; with the login these are the 22 screens the texts speak of. Nine older pages have no menu entry.")
a.st("DP-S098")
P = [
 ("/", "dashboard.html", 427, "02", "menu", "dashboard, pipeline, capacity, strategies, pnl, alerts", "—"),
 ("/strategies", "strategies.html", 580, "03", "menu", "strategies", "download"),
 ("/signals", "signals.html", 616, "04", "menu", "signals", "closed button"),
 ("/orders", "orders.html", 650, "05", "menu", "orders/screen", "download link without an address (DP-S038)"),
 ("/positions", "positions.html", 1011, "06", "menu", "positions/screen", "download; dialog for closing a position, its button closed"),
 ("/trades", "trade_explorer.html", 1146, "07", "menu", "trades/screen", "download"),
 ("/capital-risk", "capital_risk.html", 1004, "08", "menu", "risk, capital, capital/segments, exposure, capacity, alerts, pnl", "closed button"),
 ("/pnl-analytics", "pnl_analytics.html", 765, "09", "menu", "analytics/pnl, alerts", "five closed buttons"),
 ("/slippage", "slippage.html", 729, "10", "menu", "analytics/slippage", "download"),
 ("/execution", "execution.html", 903, "11", "menu", "analytics/execution", "download"),
 ("/services", "services.html", 796, "12", "menu (\"System Health\")", "system-health", "download"),
 ("/audit", "audit.html", 771, "13", "menu", "audit-screen", "download"),
 ("/trade-logs", "trade_logs.html", 839, "14", "menu", "trade-logs/screen, trade-logs/detail", "download"),
 ("/logs", "logs.html", 773, "15", "menu", "system-logs/screen, system-logs/detail", "download"),
 ("/config", "config.html", 678, "16", "menu", "config/screen", "download"),
 ("/controls", "controls.html", 676, "17", "menu", "controls/screen", "five actions to the control address; download"),
 ("/live-activity", "live_activity.html", 898, "18", "menu", "live-activity/screen", "download; pause of its own refresh"),
 ("/strategy-ranking", "strategy_ranking.html", 522, "19", "menu", "strategy-ranking/screen", "download"),
 ("/strategy-health", "strategy_health.html", 780, "20", "menu", "strategy-health/screen", "download"),
 ("/scanner-attribution", "scanner_attribution.html", 814, "21", "menu", "scanner-attribution/screen", "download; links to the outside pages of the scanners"),
 ("/holdings", "holdings.html", 829, "22", "menu", "holdings/screen", "download; \"Sync Now\" closed"),
 ("/capacity", "capacity.html", 72, "older", "linked from `/`", "capacity", "—"),
 ("/pnl", "pnl.html", 102, "older", "linked from `/` and `/strategies`", "pnl", "—"),
 ("/statistics", "statistics.html", 45, "older", "linked from `/`", "statistics", "—"),
 ("/alerts", "alerts.html", 40, "older", "linked from `/live-activity`", "alerts", "—"),
 ("/capital", "capital.html", 40, "older", "typed address only", "capital", "—"),
 ("/exposure", "exposure.html", 36, "older", "typed address only", "exposure", "—"),
 ("/reports", "reports.html", 35, "older", "typed address only", "reports", "download of a report, closed while the switch is off"),
 ("/risk", "risk.html", 51, "older", "typed address only", "risk", "—"),
 ("/vm", "vm.html", 45, "older", "typed address only", "vm", "—"),
 ("/login", "login.html", 145, "01", "—", "—", "login form"),
]
assert len(P) == 31
import os
for ad, f, n, *_ in P:
    t = open("/home/user/a15/plain/ops_dashboard/frontend/templates/" + f, encoding="utf-8").read()
    assert t.count("\n") == n, (f, t.count("\n"))
a.raw("\n| Page address | File (lines) | Screen | Reached by | Asks for (all under `/api/`) | What a person can send or download |\n|---|---|---|---|---|---|")
for ad, f, n, sc, how, api, act in P: a.raw(f"| `{ad}` | `{f}` ({n:,}) | {sc} | {how} | {api} | {act} |")
a.raw("\nEvery page with the frame also asks for `/api/dashboard` (DP-S003) and holds the form for the logout.")
# ---------------- 2
a.h("## 2. The shared frame and the shared parts")
N("DP-S001", "FACT, `base.html` (235 lines): menu in five groups (dashboard, trading, analytics, operations, investigation); the foot names version 2.0.0.")
N("DP-S002", "FACT, the bar on every page (L81-140): trader up or down, mode, kill switch, phase, broker number and client name (type only), trading date, time, refresh interval, logout, last error. A banner appears when the kill switch halts. The time is the server's time of the last successful answer, not a running clock.")
N("DP-S003", "FACT, refresh (L154-183): the frame asks `/api/dashboard`, takes the next interval from the answer (else 60 seconds) and then tells the open page to load its own address again. Code 401 leads to the login. Any other failure keeps the old values and writes \"refresh failed: ...\" into the bar. The shared page helper (L212-230) keeps the old data after a failed load and stores the reason in `loadError`.")
N("DP-S004", "INTERPRETATION: (a) after a failed refresh all numbers, the state of the trader and the time stay as they were; the short error text is the only sign, and no value carries its age; (b) the pages are told to load only after `/api/dashboard` has succeeded (L179), so a failure of this one address stops the refresh of every page; (c) the shared money function turns a missing value into ₹0.00 and a missing counter into 0 (L184-185, L227), against the rule written in the services that a missing value is never shown as zero.")
N("DP-S005", "FACT, `components.html` (223): thirteen shared building parts. Pages use three of them (two for counters on five screens, the closed download button on three); the other ten are used by tests only.")
N("DP-S006", "FACT, the shared download button (L165-173) is closed unless `table_export_enabled` is on, with the title \"Export disabled — Q3 (copy-protection acceptance) pending with Rama\"; switched on, it would only carry a mark, because it has no click program of its own. Screens 04, 08 and 09 use it. 17 other screens have download links of their own that do not look at the switch (DB-S108).")
N("DP-S007", "FACT, `components.js` (211): sorting (missing values last), pages of 50 to 500 rows, cell formats, and moving a column, with the order kept in the browser. Two of its four parts are used by no page. Its own money format shows a missing value as a dash, unlike the one in `base.html`.")
N("DP-S008", "FACT: the library `htmx.min.js` is loaded on every page (`base.html` L149), but no page uses it (text search for its attributes). The pages work with the second library and the browser's own requests; two comments that name htmx for the refresh (DGC L47; VFR L5) are out of date.")
N("DP-S009", "FACT, `login.html`: a page of its own with one form (name, password, code of the second factor). Names of the mechanism only (D-07 and the limits of the direction).")
a.st("DP-S001..009")
# ---------------- 3
a.h("## 3. Findings that concern many pages")
N("DP-S056", "FACT (text search): only `execution.html` (L462), `services.html` (L481) and `slippage.html` (L453) show the reason of a failed load. INTERPRETATION: on every other page a failed or refused request leaves empty tables or the old numbers without a word; the bar reports failures of `/api/dashboard` only.")
N("DP-S057", "FACT: \"Live data connected\" with a green dot is fixed text on four pages (`holdings.html` L515, `scanner_attribution.html` L478, `strategy_health.html` L480, `strategy_ranking.html` L306), and \"Live\" on `capital_risk.html` L212; on `live_activity.html` it follows the page's own pause button (L516-518). INTERPRETATION: it is shown whether or not data arrived.")
N("DP-S095", "FACT: execution, services, audit and log pages pass stored text through a replacement of special characters before it goes into a cell; orders (L478-496), positions (L913-956), trade explorer (L1052-1089) and slippage (L484-497) do not. Recorded as a fact about the program only; its effect is not assessed (D-07 and the limits of the direction).")
N("DP-S096", "FACT: more pages cut their rows than say so. A notice exists on signals (500 rows), slippage, execution and P&L analytics; none on positions, trade explorer, audit, trade logs, system logs, capital and risk, and live activity.")
A("DP-S151", "FACT: four pages take their default dates from the browser's date in universal time (`audit.html` L507-517; `trade_logs.html` L579-586; `logs.html` L556-559; the \"Yesterday\" button of screens 09, 10 and 11: `pnl_analytics.html` L527-529, `slippage.html` L533, `execution.html` L608). INTERPRETATION: from midnight to 05:30 India time the window of screens 13 to 15 ends yesterday, and \"Yesterday\" is the day before yesterday. The servers' own defaults use the India date, but the pages always send dates.")
a.st("DP-S056", "DP-S057", "DP-S095", "DP-S096", "DP-S151")
# ---------------- 4
a.h("## 4. Overview and trading")
a.h("### 4.1 dashboard.html (screen 02)")
N("DP-S010", "FACT (L211-228): six addresses are asked together at every refresh. Shown: alert banner, 12 counters (signals received, accepted, rejected; orders created, filled; open and closed trades; wins, losses, win rate, profit factor, result), the 13 stages, capacity with bars, services, recent events, strategies with best and worst.")
N("DP-S011", "FACT: `/api/dashboard` is asked twice in each round, once by the frame and once by this page; each time the engine's health and the unit commands run (DB-S106).")
N("DP-S012", "FACT: the page does not look at the code of an answer (L214-219); an answer with an error text is taken as data. INTERPRETATION: the counters then show 0 and ₹0.00 as if they had been measured (L231-233). When one of the six requests fails altogether, all six updates are left out; the remark \"bar shows the error state\" (L227) holds only when the frame's own request failed as well.")
N("DP-S013", "INTERPRETATION: accepted and rejected are printed as shares of received, but the rejected number leaves out the stored duplicates (VPS L96) and no counter names them; the two shares need not give 100 %.")
N("DP-S014", "FACT: every strategy that is neither red nor yellow counts as \"Active / Running\" (L368-378). INTERPRETATION: switched-off strategies count as active, and outside the market hours so does every other strategy (DB-S180). \"Best\" and \"Worst\" are the ends of the list by result over all strategies, also those without a trade (L363-367): on a day with winners only, \"Worst\" names a strategy that did not trade.")
N("DP-S015", "FACT: a limit that does not apply because only intraday is allowed is marked \"NEW\" here (L78) and \"INERT\" on `capacity.html` (L22). At the snapshot the setting is off, so neither mark appears.")
N("DP-S016", "FACT: the colours of the bars change at 60 and 80 %, apart from the state word of the service (L103-105, L323). The alert banner reads `/api/alerts`, a source without a writer (DB-S160). INTERPRETATION: by the program text it stays empty, and no text on the page says why.")
N("DP-S017", "FACT: the counters lead to three older pages without a menu entry (`/pnl`, `/statistics`, `/capacity`).")
a.st("DP-S010..017")
a.h("### 4.2 strategies.html (screen 03)")
N("DP-S026", "FACT: eight counters, filters, cards per family (every family since Rama's ruling of 19-Aug, L116-123), a table of 18 columns, seven link cards, a legend.")
N("DP-S027", "FACT, checked twice: a negative return is printed as \"—\" (column \"ROI %\" L308, L476; `pctFmt` L546 returns the dash for every value below 0). INTERPRETATION: a losing strategy looks like one without data, against the page's own comment that the two are different states (L354-356).")
N("DP-S028", "FACT: (a) the date box with the button \"Reload for this date\" changes nothing: the date is sent nowhere and the address takes none (L44-53, L271-275); (b) the alert banner is tied to a list that nothing fills (L8-9, L274); (c) the cards promise an analysis \"for selected strategy\", but the page has no selection and the links carry none (L319-326).")
N("DP-S029", "FACT: the legend says quiet = 30 minutes to 1.5 hours and silent = \"No signal entire day\" (L260-265; the same on `signals.html` L289-293); the rule in use is yellow up to 120 minutes and red above it (DGC L28-30).")
N("DP-S030", "FACT: the download applies the four filters and does not ask for the switch; the comment gives the reason: \"RULED 19-Aug-2026 ... EXPORT: Download XLSX\", and switching the shared button on \"would also un-disable S04/S08/S09, which have no export route\" (L138-143).")
N("DP-S031", "FACT: every colour other than red and yellow is printed as active (L330-335), as on screen 02. \"Allocated\" is used plus remaining of the shared intraday capital, as the comment says (L338-344).")
a.st("DP-S026..031")
a.h("### 4.3 signals.html (screen 04)")
N("DP-S032", "FACT: nine counters over the whole day, filters, a table of 14 columns, details with a list of stages, three legends.")
N("DP-S033", "FACT: (a) \"Date Range\" has two boxes, but only the first is sent (L50-56, L355); (b) a counter says \"Today\" for any chosen date (L492); (c) the notice about the row limit says \"Narrow the filters to see the rest\" (L198-201), but the filters work in the browser on the rows already loaded (L353-354). INTERPRETATION: the older rows of a day with more than 500 signals cannot be reached on this page.")
N("DP-S034", "FACT: for a refused, duplicate or expired signal the last stage prints the time of receipt (L545-548), while the page says that times are \"never invented\". The stages for validation, risk and capital always read \"not captured\"; compare DB-S187 and DB-S194, which name stored times for two of them. The legend active / quiet / silent belongs to screen 03; the column here shows other words.")
N("DP-S035", "FACT: \"View Full Details\" leads to `/trades?trade=...` (L269); no page reads its own address line (text search), so the trade is not selected there.")
N("DP-S036", "FACT: the download button is the closed one (L123); an address for it does not exist.")
a.st("DP-S032..036")
a.h("### 4.4 orders.html (screen 05)")
N("DP-S037", "FACT: eight counters from the server for the day; filters; a table of 18 columns, one row per entry order; lower panels calculated in the browser from the loaded rows; details with three tabs.")
N("DP-S038", "FACT, checked twice: \"Export XLSX\" opens `/api/export/orders` (L614-617); the backend has no such address. HISTORICAL: two ledgers say the same (\"returns 404 live ... Rama's ruling still owed\", `UNPUSHED_LEDGER.md` L1592-1596; `VISUAL_APPROVAL_LEDGER_19-Aug-2026.md` L520-524).")
N("DP-S039", "FACT, checked twice: the page joins its orders with the execution data by the number of the order, but the two tables hold different numbers: `orders.order_id` is the broker's (`core/schema.sql` L316), `order_execution_log.order_id` the internal one (`core/events.py` L94; `broker/order_monitor.py` L999-1002; `orders/slippage_recorder.py` L119, L128; join in DBR L2426-2445). INTERPRETATION: times, slippage, its ring, the average and three delays read \"not captured\" for every order, although the data stand under the number of the trade. HISTORICAL: `UNPUSHED_LEDGER.md` L1580-1586 has the same finding, \"NOT fixed here\".")
N("DP-S040", "INTERPRETATION, hidden while DP-S039 stands: the ring compares slippage in per cent of the price with a tolerance in per cent of the stop distance (L561-577); almost every order would read \"within\".")
N("DP-S041", "FACT: at every refresh the page applies its filters again, goes back to page 1 and takes over filters that are half entered (L401-409, L438). INTERPRETATION: during market hours this happens every 5 seconds, so later pages cannot be kept open. HISTORICAL: `UNPUSHED_LEDGER.md` L1587-1591 suspects it for screens 04 to 06, \"not inspected\"; screen 04 does not do it (`signals.html` L401-416).")
N("DP-S042", "FACT: (a) a new date takes effect only with the next refresh, and the second date box is unused (L399, L438); (b) the row limit is delivered but not shown; (c) \"Order Created\" and \"Order Submitted\" print the same stored time (L286-287); (d) the filter offers the raw states while the column shows the derived result (L436, L490-493).")
N("DP-S043", "FACT: \"Total Orders\" with the note \"Filled only\" equals \"Filled Orders\", by Rama's rule of 12-Aug (DBR L2396-2402). HISTORICAL: on the running machine the filled quantity was 0 for all orders, so the share filled reads 0 and \"Partial Fills\" cannot appear; \"Rama's ruling still owed\" (`VISUAL_APPROVAL_LEDGER_19-Aug-2026.md` L510-518).")
a.st("DP-S037..043")
a.h("### 4.5 positions.html, trade_explorer.html, holdings.html (screens 06, 07, 22)")
N("DP-S044", "FACT, screen 06: six counters, filters, a table of 20 columns with pairs system / filled / broker, four panels, details, and a dialog for closing a position. Live price, current value, unrealised result and current R are shown as unavailable, with the reason.")
N("DP-S045", "FACT: the dialog only estimates a result from a typed price; its button is closed (\"No broker order path exists in this dashboard\", L596-608). The comment \"its only POST route is /login\" (L547-549) is out of date: the control address and the logout are POST as well.")
N("DP-S046", "FACT: the filters work in the browser only (L861-868); the counters, the capital and the split long / short come from the server for the whole day or for all open positions. No text says that a filter leaves them unchanged. The counter \"Open Positions\" says \"Live · all dates\", while the table holds trades of the chosen date only (DBR L2578-2604). INTERPRETATION: a delivery position opened earlier is counted and has no row; and a failed or refused trade of the date has a row with the word \"Closed\" (DB-S230).")
N("DP-S047", "FACT: like screen 05 the page goes back to page 1 at every refresh (L688-698, L849).")
A("DP-S152", "FACT: screens 06 and 07 give the names \"Highest Profit %\" and \"Highest Drawdown %\" to the best and the worst price move of one trade (`mfe_pct`, `mae_pct` of `trade_excursions`; `positions.html` L435, L501; `trade_explorer.html` L526, L607; DBR L2687-2705), while on screen 09 a drawdown is a fall of the running result (DB-S185).")
a.st("DP-S152")
N("DP-S052", "FACT, `trade_explorer.html` (screen 07): counters with their base, a line \"Every card, chart and count below describes this filtered set\", filters on the server, a table of 23 columns, details, download with the same filters.")
N("DP-S053", "FACT: its refresh keeps page and filters; the comment says that the other way \"would throw the operator back to page 1 with an empty filter set every five seconds\" (`trade_explorer.html` L48-53). Screens 05 and 06 still have that way.")
N("DP-S054", "INTERPRETATION: (a) \"all N trades in range\" is counted after the limit of 2,000 rows (DB-S128); (b) the life of a trade gives a time for \"Trade created — capital reserved\" and says in the next lines that the time of the capital step is \"not captured\" (`trade_explorer.html` L422-440); (c) one comment still calls the filters \"client-side\" (L765-768) against the program (L727-731).")
N("DP-S055", "HISTORICAL, a measurement of 14-Aug-2026 quoted on the page (`trade_explorer.html` L672-679): the scanner of a signal equalled the strategy of the trade in all 603 trades and 127,246 signals; the reason for leaving the scanner out of screens 03 to 07.")
N("DP-S048", "FACT, `holdings.html` (screen 22): six counters, filters on the server, a table of 15 columns (three for prices, always \"—\" with the reason), split by product, health, differences, broker panel, time line. \"Sync Now\" is a closed button with its reason (`holdings.html` L470-476).")
N("DP-S049", "FACT: the time of the last run is printed with its date when it is not today (`holdings.html` L655-672); no warning and no limit for its age exists. HISTORICAL: on 01-Sep-2026 the run on the page was 14 days old (comment). INTERPRETATION: the counters and \"Matched\" keep the result of that run (DB-S206).")
N("DP-S050", "INTERPRETATION: the message \"The last run could not reach the broker\" (`holdings.html` L481-483, L616-618) can never appear (DB-S205), and \"Last Correction\" can only say \"none recorded\" (DB-S207).")
N("DP-S051", "FACT: the page says three times that the broker side holds positions only and does not see delivery that has settled (`holdings.html` L15-20, L734-739).")
a.st("DP-S044..047", "DP-S052..055", "DP-S048..051")
# ---------------- 5
a.h("## 5. Analysis")
N("DP-S058", "FACT, `strategy_ranking.html` (screen 19): six counters, five ways of ranking, filters, a table of 16 columns, score weights, trends, winners and losers, insights, download.")
N("DP-S059", "FACT: the lists are headed \"TOP WINNERS TODAY\" and \"TOP LOSERS TODAY\" (L267, L278) whatever period is chosen; their data follow the period (VSR L346-357).")
N("DP-S060", "FACT, `strategy_health.html` (screen 20): six counters that filter, a table of 12 columns, score weights, trend, warnings, two panels declared without a source, a choice of the silence limit that changes the view only and says so (L332-365).")
N("DP-S061", "FACT: this page states the rule in use (\"no signal for more than\" 2 hours), while the legends of screens 03 and 04 say \"No signal entire day\" (DP-S029).")
N("DP-S062", "FACT, `scanner_attribution.html` (screen 21): six counters, a table of 15 columns with the scanner column back since Rama's ruling of 01-Sep-2026 (L11-25), funnel, refusals, ranking, a mapping list whose links open each scanner's page on the provider's site (L437-440). No filters, on purpose.")
N("DP-S063", "FACT: two comments still describe the page without that column (L511, L645-646); \"Signals Last 7d\" (L199) counts eight dates (DB-S209).")
N("DP-S064", "FACT, `pnl_analytics.html` (screen 09): choice of period, comparison, filters, summary, result curve marked as realised only, drawdown \"Reported as unavailable rather than as ₹0.00\", two heat maps, shares, rankings, recent risk events, notice of the row limit (L376).")
N("DP-S065", "FACT: (a) \"Yesterday\" is calculated from the browser's date in universal time (L527-529), although a comment says that it goes \"through the SAME IST resolver\" (L42-44, L477-478); (b) the panel \"Recent Risk Events\" reads `/api/alerts` (L442-454, L497-506), a source without a writer, so by the program text it can only say \"No risk events recorded\", and its link leads to another source; (c) five download buttons are closed, while the line beside them says \"exports the N filtered trade(s) in view\" (L464, L519-522); (d) gross, charges and net print ₹0.00 when a value is missing (L62-64).")
N("DP-S066", "FACT, `slippage.html` (screen 10): the limits with their source, counters that name the unmeasured part, filters, a table of 14 columns, rankings, five price ranges, a curve with gaps, two measures of the ratio under their own names, the effect on the result marked as an estimate, five working download buttons.")
N("DP-S067", "FACT: a comment says \"A missing value is a DASH, never 0.00\" (L569), but the possible and actual result and the result lost use the shared money function (L386-390) and the effect on the result a zero (L371); \"Total Orders\" counts completed trades and no text says so (DB-S198).")
N("DP-S068", "FACT, `execution.html` (screen 11): the classes of delay printed as fixed text and fixed limits equal to the service's (L57, L632-633); counters with their base; filters that keep class and state apart; a table of 17 columns; summary with \"not instrumented\" rows; warnings; curves; the refresh keeps page, order and filters (L537-541).")
N("DP-S069", "INTERPRETATION: the page prints four texts of the service unchanged that DB-S194 and DB-S195 discuss: base of the signals (L98), note on what is measured (L348), note on the curve per minute (L425), \"Total Orders\" (L76).")
a.h("### 5.1 Strategies and scanners (screens 19 to 21)")
a.st("DP-S058..063")
a.h("### 5.2 Results, slippage, execution (screens 09 to 11)")
a.st("DP-S064..069")
# ---------------- 6
a.h("## 6. Operations")
a.h("### 6.1 live_activity.html (screen 18)")
N("DP-S070", "FACT: a feed with nine filters, a pause of its own refresh (L41, L486-501), six stages, strategies with a note about orders that belong to none (L645-654), winners and losers, system events \"showing 4 of N\" with the two kinds that nothing writes named (L299-301), open positions without price, capital, alert banner, rate of the last hour, download.")
N("DP-S071", "FACT: (a) the banner says \"No critical alerts or warnings today.\" (L450-452) although its source has no writer (DB-S202); every other gap of this page is declared, this one is not; (b) the line \"Showing 1 to N of N events (T today, all categories)\" (L831-837) gives the cut numbers as the total of the day (DB-S201); (c) \"Currently connected to live data stream\" follows the page's own button (L813-819). INTERPRETATION: the sentence of (a) reads as a finding about the day.")
N("DP-S097", "FACT, the stages of this page (DBR L3865-3943): validation = stored signals without duplicates and expired ones; risk = that without refusals by the risk tests; capital = that without refusals by the capital step. INTERPRETATION: signals refused for another reason and signals that still wait stay in both numbers; the page prints the names only.")
a.st("DP-S070", "DP-S071", "DP-S097")
a.h("### 6.2 services.html (screen 12, \"System Health\")")
N("DP-S072", "FACT: overall state with counts, running time, resources with every gap marked as not measured or as without data (L639-655), database and broker, a table of the services, five dependencies, events, alerts, automatic recovery, readiness with the checks before the market below it, trends, a guide to the states, two downloads, the error of a failed load.")
N("DP-S073", "FACT: \"Alerts\" (\"No alerts.\", L297-311) and \"Auto-Recovery\" (\"0 triggered ... No recovery attempts today.\", L316-337) read two tables without a writer (DB-S155, S160). INTERPRETATION: the page reports a quiet day for things that are not recorded, although it keeps \"not measured\" and \"no data\" apart elsewhere. FACT: last heartbeat and the three times of the last check print the clock time only (L627, L676-677), so a time of an earlier day reads as one of today.")
N("DP-S087", "FACT, checked twice: \"Started At\" receives the text of `systemctl` as it is (DHR L166-169, with the example \"Fri 2026-08-15 08:15:19 IST\"), and the page prints characters 12 to 19 of it (L627, L676-677). INTERPRETATION: that gives \"-15 08:1\" and not a time. The page's function fits only stored times; the tests of this screen use stored times.")
a.st("DP-S072", "DP-S073", "DP-S087")
a.h("### 6.3 capital_risk.html (screen 08)")
N("DP-S074", "FACT: ten numbered panels from seven addresses; its own formats, which print a dash for a missing value, with the reason in writing (\"OVERRIDES pageBase.money(), WHICH IS WRONG FOR THIS SCREEN\", L734-745); an example marked as hypothetical; the time of the engine's last view of the capital, when a row for it exists; a closed download button (L354).")
N("DP-S075", "FACT: its loader does not look at the code of an answer and has no treatment of a failure (L702-712); one failed request leaves all panels at their old values without a word. `/api/pnl` is asked at every refresh and not used.")
N("DP-S076", "FACT: the daily loss stands twice on the page: panel 2 as a percentage of the day's opening capital (ARC L31-33), panel 4 as a percentage of the newest known total (L809-813). INTERPRETATION: limit, remaining and use differ once a SYNC row has changed the total. The printed formula \"Real Cash = Opening + cash adjustments - Consumed\" (L242) differs from the one of the address (ARC L244-252).")
N("DP-S077", "FACT, panel 9 \"Capital usage through day\" (L924-937): the changes of the reserved margin are added up from zero over the rows of `/api/capital`. INTERPRETATION: the curve can be wrong for three reasons: the address gives the newest 500 rows of the day at most (DBR L1105-1114), so on a longer day the sum starts in the middle; margin of positions from earlier days is not in the start, and its release pulls the curve below zero, where it is cut off; and a COMMIT row carries the change 0 although the real margin differs from the reserved one (`capital/fund_manager.py` L941-968). The figure beside the curve comes from another source.")
N("DP-S078", "FACT: total rows print \"100%\" also for a total of zero (L541-543); panel 8 lists six strategies under a total of all (L595-597, L901-903); \"No risk events recorded today.\" reads the source without a writer (L565).")
a.st("DP-S074..078")
a.h("### 6.4 config.html (screen 16)")
N("DP-S079", "FACT: for reading only: a mark for the source, counters with values intraday / delivery, ten tabs, scoring weights, slippage, limits per mode and shared limits with reasons, costs, comparison, history, one search word for tables and download. It says that the author of a change \"is not captured anywhere in the system\" (L505).")
N("DP-S080", "FACT: (a) the mark reads \"TODAY'S SNAPSHOT\" for every stored copy (L61-64), also for an older one (DB-S191); (b) checked twice: the slippage table shows four price ranges with \"Allowed Slippage (₹)\" 1.00 to 3.00 (VCV L496-510) from the block of the settings that belongs to another mode (\"flat_tiers mode (today's build, kept for A/B)\", `config/system_config.yaml` L675-681), and says below \"Enforced by entry_gate.slippage_control (mode: sl_fraction)\" (L290-292). In the mode in use the order path never reads these values (`orders/order_placer.py` L345-361). INTERPRETATION: limits that do not apply are shown as enforced.")
a.st("DP-S079", "DP-S080")
a.h("### 6.5 controls.html (screen 17)")
N("DP-S081", "FACT (text search of the whole snapshot): the other side of the control address does not exist: no program outside `ops_dashboard/` names a control address, a path `/control/`, port 8600 or its token. The trading program answers `/health` and `/webhook/<scanner>` (`signals/webhook_receiver.py` L364, L406); the health program `/health`, `/metrics` and `/metrics/prometheus`. The design document that `controls.html` L11 and DCC L5 name is not in the snapshot. INTERPRETATION: with the programs of the snapshot the page reads \"CONTROL PLANE UNAVAILABLE\" and every control stays closed (L38-44, L141, L247, L265, L459); it says so. HISTORICAL: `UNPUSHED_LEDGER.md` L2909-2929 (01-Sep-2026): \"designed on 17-Aug and never built on the trading side\".")
N("DP-S082", "FACT, checked twice: panel 11 \"Configuration comparison\" looks for the list of changes under two names (L618-622); the service gives it under a third (`changed`, VCV L144-147). INTERPRETATION: it always reads \"No configuration change detected.\", also after a change.")
N("DP-S083", "FACT, checked twice: panel 10 \"Broker costs\" looks for a group whose name holds \"broker\" (L611-617); none of the eight groups does (VCV L52-53). INTERPRETATION: it always reads \"No broker-cost snapshot available.\"")
N("DP-S084", "FACT, checked twice: \"Trading Status\" prints the state of the kill switch (VCO L326), whose normal value is INACTIVE. INTERPRETATION: in normal trading the page reads \"Trading Status: INACTIVE\".")
N("DP-S085", "FACT: (a) a table says \"one value governs BOTH modes\" over two limits for which separate delivery limits exist in the settings; HISTORICAL: this and the source of the score (DB-S145) are recorded as known, \"reported and not touched\" (`UNPUSHED_LEDGER.md` L3087-3099, L3451); (b) \"Paused Strategies\" counts every strategy that is not switched on, the shadow one included (VCO L287, L317), against the page's own rule (L125); (c) that a pause ends with a restart is in the record (VCO L310) but not on the page; (d) limits are shown in per cent and typed as a fraction without a hint (L197-200, L577-598); (e) three texts send the reader to \"Configuration\" to change a value (L100-103, L200, L452), which is a page for reading; (f) both history panels show records of any kind (DB-S149), and the message switch shows a dash (DB-S141).")
a.st("DP-S081..085")
# ---------------- 7
a.h("## 7. Investigation")
a.h("### 7.1 audit.html (screen 13)")
N("DP-S088", "FACT: six counters, six filters that take effect with a button and survive a refresh (L469-501), a table of nine columns, details with old and new value, a time line with one measured stage, a ring, events over time with four ranges, users (programs only), the keeping time as not measured, critical changes, download.")
N("DP-S089", "FACT: (a) a setting that was added or removed has one empty side, and the page then prints \"NO OLD/NEW VALUE RECORDED - This record is not a configuration value change\" (L237-245): not true for such a record; (b) \"CONFIGURATION CHANGES\" counts only the category \"Configuration\", while a change under risk, capital, scoring, entry gate or alerts has another category (VAU L69-108, L453-454); so a changed risk limit does not count; (c) each source is read up to 2,000 rows (settings 200, oldest first) without a notice, beside \"(N matching)\" (L117); (d) the title of the download counts all records although it exports the filtered ones (L424); (e) the service's note that a time is when the system observed a setting says that it stands on the screen (VAU L24-27, L497-500); the page prints it only in the details of a chosen record.")
a.st("DP-S088", "DP-S089")
a.h("### 7.2 trade_logs.html (screen 14) and logs.html (screen 15)")
N("DP-S090", "FACT, screen 14: six counters with a base for each share, nine filters, a table of ten columns, time line and replay of the measured stages only, details, kinds of events with \"not instrumented\" for the two passed tests, critical changes, repairs, errors, download.")
N("DP-S091", "FACT, checked twice: the filters \"Event Type\" and \"Status\" offer only \"All ...\": the page takes the choices from `filters.options` (L534-541, L605), and the service fills these for strategy, symbol, direction and trade type only (VTL L417-420), although it understands both filters (VTL L290-292) and sends the two lists under other names (VTL L411, L414). INTERPRETATION: two of the nine filters cannot be used from the page.")
N("DP-S092", "FACT, screens 14 and 15: (a) a value that is typed but not applied takes effect with the next automatic refresh, and is in the download at once (`trade_logs.html` L588-592; `logs.html` L563-567); screen 13 keeps an applied copy; (b) a failed request for details leaves \"Select an event ...\" without a message (`trade_logs.html` L663-665; `logs.html` L669-672); (c) up to 8,000 rows per source are read without a notice (DB-S095); (d) a curve over time is calculated and not drawn; (e) no text says what \"SUCCESSFUL TRADES\" means (DB-S167).")
N("DP-S093", "FACT, screen 15: six counters, five choices and five searches (one closed, with the reason), a table of eight columns, details, errors, repairs, ten services with their number of events, severities, dependencies from screen 12, replay of neighbouring records, keeping times, download.")
N("DP-S094", "FACT: (a) the line \"N log file(s) read, N lines parsed\" (`logs.html` L609-616) does not say that only the last 2,000 lines of each file are read (DB-S036, S165), so counts and shares look like whole days; (b) after a severity or an event type is chosen, its list offers only this value, because it is made from the filtered rows (VSL L322-324, L356-357); (c) two services stay without a state even when screen 12 has one (DB-S164).")
a.st("DP-S090..094")
# ---------------- 8
a.h("## 8. The nine older pages")
N("DP-S018", "FACT (text search): no page leads to `/capital`, `/exposure`, `/reports`, `/risk` or `/vm`; they open only when the address is typed. INTERPRETATION: `/reports` is the only page that lists the daily report workbooks.")
N("DP-S019", "FACT, `alerts.html`: number of flag files, the table of messages, the end of the file of failed alerts. INTERPRETATION: the table has no writer, so the page can only say \"No Telegram alerts today\", which reads as a finding about the day.")
N("DP-S020", "FACT, `reports.html`: name, size, time, download button, the notes on keeping and on the pending decision. The time is printed in universal time without a mark (L19), five and a half hours behind the other pages.")
N("DP-S021", "FACT, `risk.html`: daily loss, losses in a row, kill switch, open positions, open risk; orange from 80 %, red from 100 % of a limit (L42-47).")
N("DP-S022", "FACT, `capital.html` and `exposure.html`: the figures of DB-S120 (first address) and DB-S122, with the fund ledger of the day.")
N("DP-S023", "FACT, `pnl.html`: result of the day, curve, closed trades, per strategy and direction. Charges and net result of a trade print ₹0.00 when they are missing (L47-48; both columns may be empty, `core/schema.sql` L148-149); `statistics.html` prints a dash for the same column (L31).")
N("DP-S024", "FACT, `statistics.html`: figures for long and short and the list of excursions. `capacity.html`: all limits in groups with setting, used, remaining, state and note.")
N("DP-S025", "FACT, `vm.html`: memory, load, two disks, the note on the missing history, the stored history of the disk.")
a.st("DP-S018..025")
# ---------------- 9
a.h("## 9. Were these pages ever served?")
N("DP-S086", "HISTORICAL (`UNPUSHED_LEDGER.md` L3354-3560, 02-Sep-2026): all 22 screens were approved on pictures made on a local computer, \"NO screen is VERIFIED LIVE\"; the new pages were pushed on 02-Sep at 23:39 IST; the running unit keeps the old pages until it is started again.")
N("DP-S099", "FACT: no later text about that start was found in `PATHS.md`, `docs/SYSTEM_MAP.md`, `UNPUSHED_LEDGER.md` or the files of `docs/audit/` that name the unit; the newest line says that it is still owed (`PATHS.md` L14, 02-Sep-2026). Whether the pages of the snapshot were ever served is UNKNOWN / NOT ESTABLISHED.")
a.st("DP-S086", "DP-S099")
# ---------------- 10
a.h("## 10. Unknown")
A("DP-U001", "How the pages look and behave in a browser: no page was opened or drawn. Statements about what a page \"reads\" or \"prints\" are taken from its program text and the text of the service.")
A("DP-U002", "Whether the pages of the snapshot were served, and what any table without a writer held at runtime (DP-S086, S099; DB-S155, S160).")
a.st("DP-U001", "DP-U002")
# ---------------- 11
a.h("## 11. Points for the AUDIT")
PT = [
 ("DP-P002", "After a failed refresh old values stay without an age; one address stops all pages; a missing value becomes ₹0.00", "DP-S004, S012, S023, S065, S067"),
 ("DP-P003", "Failed page requests are shown on three pages only; \"Live data connected\" is fixed text", "DP-S056, S057, S075"),
 ("DP-P004", "Row limits without a notice on seven pages", "DP-S033, S042, S054, S071, S077, S089, S092, S094, S096"),
 ("DP-P005", "Default dates and \"Yesterday\" from universal time", "DP-S020, S065, S151"),
 ("DP-P006", "Alerts, recovery and risk events: \"none today\" from sources without a writer", "DP-S016, S019, S065, S071, S073, S078"),
 ("DP-P007", "Switched-off and silent strategies counted as active; \"Worst\" without a trade; negative return shown as missing", "DP-S014, S027, S031"),
 ("DP-P008", "Controls without effect: date boxes, second date, two filters without choices, a selection that does not exist, a link that does not select", "DP-S028, S033, S035, S042, S091"),
 ("DP-P009", "Legends that give another rule than the one in use", "DP-S029, S034, S061"),
 ("DP-P010", "Orders: download without an address; execution data joined by different numbers; a comparison of two bases", "DP-S038, S039, S040"),
 ("DP-P011", "Refresh that goes back to page 1 and takes half-entered filters", "DP-S041, S047, S092"),
 ("DP-P012", "Screen 06: filters that leave the counters unchanged; counter and table with different dates", "DP-S046"),
 ("DP-P013", "Holdings: a message that can never appear; no judgement of the run's age", "DP-S049, S050"),
 ("DP-P014", "\"TODAY\" in headings for any period; eight dates as \"7d\"", "DP-S033, S059, S063"),
 ("DP-P015", "\"Started At\" cut out of a text of another shape; times without their date", "DP-S073, S087"),
 ("DP-P016", "Capital and risk: two amounts for one limit; the curve of the day; formulas", "DP-S076, S077, S078"),
 ("DP-P017", "Settings: \"TODAY'S SNAPSHOT\" for older copies; slippage limits of another mode shown as enforced", "DP-S080"),
 ("DP-P018", "Controls page: no other side; two panels that can never fill; \"Trading Status: INACTIVE\" in normal trading; texts about limits, pauses and places", "DP-S081, S082, S083, S084, S085"),
 ("DP-P019", "Audit page: added and removed settings described as no change; changed risk limits not counted as changes", "DP-S089"),
 ("DP-P020", "Parts that nothing uses: a script library, two script parts, ten shared building parts; a page that asks one address twice", "DP-S005, S007, S008, S011, S075"),
 ("DP-P021", "The report list is reachable only by typing its address", "DP-S018"),
 ("DP-P022", "Texts of the pages that no longer describe the program", "DP-S045, S054, S063"),
 ("DP-P031", "One word for two figures: drawdown of a trade and of a result", "DP-S152; DB-S185"),
]
N("DP-P001", "")
a.d["DP-P001"] = "DP-P001"
a.drop("DP-P001")
a.raw("| ID | Point | Statements |\n|---|---|---|")
a.raw("| DP-P001 | Intent sources for the AUDIT: `UNPUSHED_LEDGER.md` and `docs/audit/VISUAL_APPROVAL_LEDGER_19-Aug-2026.md` record known defects of the pages and rulings of Rama; read them for intent before a finding is classified | DP-S038, S039, S043, S081, S085, S086 |")
for i, t, s in PT: a.raw(f"| {i} | {t} | {s} |")
a.write("/home/user/a15/study/ev/A15_DASHBOARD_PAGES_2026-12-27.md")
