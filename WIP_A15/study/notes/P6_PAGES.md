# Part 6: dashboard pages, components.js, documents, tests, inventory items. Prefix DP.
Method: 33 HTML files and components.js read functionally (every line of text, expression, comment and script; styling attributes, class
lists and drawing coordinates skipped, base64 pictures not decoded). Documents read as HISTORICAL / intent; tests for intent only (A19 owns
test quality); the rest is inventory. Line numbers are those of the snapshot files. The dashboard was never opened in a browser.
## Shared shell: base.html (235), components.html (223), static/components.js (211), login.html (145)
- DP-S001 FACT, base.html: sidebar with 21 links: Dashboard; Trading (strategies, signals, orders, positions, holdings); Analytics
  (strategy-ranking, strategy-health, scanner-attribution, trades, pnl-analytics, slippage, execution); Operations (live-activity, services
  shown as "System Health", capital-risk, config, controls); Investigation (audit, trade-logs, logs). With the login page = 22 screens. The
  footer text says version 2.0.0. A macro nav_soon draws "soon" items; no page item uses it at the snapshot (L40-42).
- DP-S002 FACT, base.html: pinned bar on every page: Trader UP / DOWN, mode, kill-switch chip, phase, broker id, client name, trading date,
  current time, poll interval, logout form, last error (L81-140). Halt banner when kill_switch.halted: amber for SOFT_KILL, red for
  HARD_KILL. "Current time" is the server's IST time of the last successful poll, not a running clock.
- DP-S003 FACT, base.html script: opsDashboard() polls GET /api/dashboard, takes the next interval from freshness.poll_ms (else 60 s), then
  sends the browser event 'ops-refresh'; every page component listens and reloads its own endpoint. 401 sends the browser to /login. Any
  other failure keeps the old values and shows "refresh failed: ..." in the bar (L154-183). pageBase(endpoint) is the shared page helper:
  load(), qs(), money(), dash() (L212-230); a failed page load sets loadError.
- DP-S004 INTERPRETATION (points for AUDIT): (a) after a failed refresh the numbers, the trader state and the clock stay as they were, with
  only the short error text as a sign; no age or "stale" mark is drawn from freshness; (b) 'ops-refresh' is sent only after a successful
  /api/dashboard answer (L179), so a failure of that one endpoint stops the refresh of every page; (c) money(v) turns a missing value into
  ₹0.00 (L185, L227) and c(k) a missing counter into 0 (L184), against the backend's written rule that a missing value is never shown as a
  zero (DB notes, "gap" records); which pages use them on values that can be missing is noted page by page below.
- DP-S005 FACT, components.html: twelve shared macros: data_table, filter_bar, kpi_card, kpi_row, period_selector, events_alerts_panel,
  two_state_panel, export_button, score_chip, medal, status_chip, funnel_pipeline_card, lifecycle_timeline (13 names; kpi_card and kpi_row
  share number 3). FACT (masked search): pages import only kpi_row and kpi_card (controls, execution, pnl_analytics, services, slippage) and
  export_button (signals, pnl_analytics, capital_risk); the other ten macros are used by tests only.
- DP-S006 FACT, export_button: disabled unless table_export_enabled is true, with the title "Export disabled — Q3 (copy-protection
  acceptance) pending with Rama" (L165-173); when the flag is on it sets only data-export-target and has no click handler in the macro.
  Three screens use it (signals 1 button, pnl_analytics 5, capital_risk 1). FACT: 17 other screens carry their own live export links or
  handlers that do not look at the flag: strategies, orders, positions, holdings, strategy-ranking, strategy-health, scanner-attribution,
  trades, slippage, execution, live-activity, services, config, controls, audit, trade-logs, logs. INTERPRETATION (point for AUDIT, with
  DB-S108 and DB-S214 b): the same flag keeps 3 screens closed while 17 export freely.
- DP-S007 FACT, components.js: tableMixin (client-side sort with missing values last, pages of 50 / 100 / 200 / 500, cell formats),
  colDragMixin (drag a heading to reorder; order kept in the browser's localStorage; a stale saved order is merged with the current
  columns), filterMixin and periodMixin. FACT: no page uses filterMixin or periodMixin; the header comment "NOTHING here mutates a page's
  own fields" does not hold for colDragMixin, which owns cols. tCell "money" formats a missing value as "—", unlike money() in base.html.
- DP-S008 FACT: htmx.min.js is loaded on every page (base.html L149), but no template carries an hx- attribute; the poll cadence comments
  that say "htmx" (gui_config.yaml L47, freshness.py L5) describe the Alpine loop. Point for AUDIT (unused library).
- DP-S009 FACT, login.html: a stand-alone page (styles and picture inlined because static files need a session); one form POST /login
  with user name, password and authenticator code; shows the server's error text. Names of the mechanism only; no assessment (D-07 and the
  opening direction).
## dashboard.html (427), screen 02
- DP-S010 FACT: loads six endpoints together on every refresh: /api/pipeline, /api/capacity, /api/strategies, /api/pnl, /api/dashboard,
  /api/alerts (L211-228). Shows: alert banner; 12 KPI cards (signals received / accepted / rejected, orders created / filled, open and
  closed trades, wins, losses, win rate, profit factor, P&L); the 13 pipeline stages; capacity table with bars; service list; recent
  events (from the shared shell); strategy summary with best and worst.
- DP-S011 FACT: /api/dashboard is asked twice per cycle, once by the shell (base.html L172) and once by this page (L218); each request runs
  the trader-health probe and the systemctl calls (DB-S106). Point for AUDIT (cost only).
- DP-S012 FACT + INTERPRETATION (points for AUDIT): this page's load() does not look at the HTTP status (r.json() at once), so an HTTP 500
  with {"error": ...} is stored as data: st() and cnt() then return 0 (L231-233), money() gives ₹0.00, and the cards show zeros as if
  measured. When one of the six requests fails at network level, all six updates are skipped and the code comment "bar shows the error
  state" (L227) is true only when the shell's own request failed too.
- DP-S013 FACT + INTERPRETATION (point for AUDIT): accepted and rejected are given as "% of received", but the rejected card uses the
  residual without duplicates (pipeline_state L96), and the deck has no duplicate card, so the two shares need not add up to 100.
- DP-S014 FACT + INTERPRETATION (point for AUDIT): stratCounts counts every row that is neither RED nor YELLOW as "Active / Running"
  (L368-378), so disabled strategies and all strategies outside the activity window count as active (compare DB-S180). "Best" and "Worst"
  are the first and last rows of the net P&L order over ALL strategies, with zero for those without trades (L363-367; strategy_tower
  L302-320), so on a day with only winners or before the first trade "Worst" names a strategy that did not trade.
- DP-S015 FACT + INTERPRETATION (point for AUDIT): a limit row flagged inert (not applied because of force_intraday_only, capacity.py
  L185-190) gets the tag "NEW" here (L78) and "INERT" on the capacity page (capacity.html L22): two words for one flag. At the snapshot
  force_intraday_only is false, so the tag does not appear.
- DP-S016 FACT: capacity bar colours are 60 % and 80 % steps kept apart from the backend's STATUS word (L103-105, L323). The service list
  prints the unit's own last state change and "UNAVAILABLE" when systemd gives none; the comment records that an earlier version printed
  the dashboard's own clock (HISTORICAL, L334-339). The alert banner reads /api/alerts, whose table has no tracked writer (DB-S160), so by
  code it stays empty; no text says so (point for AUDIT).
- DP-S017 FACT: cards link to /pnl and /statistics and "All limits" to /capacity, three older pages without a sidebar entry.
## The nine older pages without a sidebar entry (alerts 40, capacity 72, capital 40, exposure 36, pnl 102, reports 35, risk 51, statistics 45, vm 45)
- DP-S018 FACT: links inside the GUI: /capacity, /pnl, /statistics from the dashboard; /pnl from strategies.html L324; /alerts from
  live_activity.html L446, L455. FACT (masked search): no template links to /capital, /exposure, /reports, /risk or /vm; they open only by
  typing the address. INTERPRETATION (point for AUDIT): /reports is the only page that lists the daily report workbooks.
- DP-S019 FACT, alerts.html: sentinel count, the Telegram table (sent, severity, title, status, attempts, module) and the tail of
  failed_alerts.log. INTERPRETATION (point for AUDIT): with no tracked writer for telegram_alerts the page can only say "No Telegram alerts
  today", which reads as a finding about the day.
- DP-S020 FACT, reports.html: file, size, modified time, download button disabled unless download_enabled, the retention and Q3 notes from
  the API. FACT + INTERPRETATION (point for AUDIT): the modified time is printed with toISOString (L19), so it is UTC without a label, 5:30
  behind the IST used on every other page.
- DP-S021 FACT, risk.html: daily loss used and limit, consecutive losses, kill switch, open positions, open risk; orange from 80 % and red
  from 100 % of a limit (L42-47); its footnote says the earlier cost double-subtraction was "fixed 2026-07-17" (HISTORICAL).
- DP-S022 FACT, capital.html, exposure.html: opening, intraday allocation, used, pending, remaining, deployed, realized P&L, today's ledger
  (all money columns NOT NULL in the schema, core/schema.sql L518-540); gross exposure, margin, per strategy and per symbol.
- DP-S023 FACT, pnl.html: net, gross, charges, closed count, realized equity curve, closed trades, per strategy and direction.
  INTERPRETATION (point for AUDIT): charges and net P&L of a closed trade go through money(), so a missing value reads ₹0.00 (L47-48; both
  columns may be NULL, core/schema.sql L148-149), while statistics.html prints "—" for the same column (L31).
- DP-S024 FACT, statistics.html: per direction net, closed, wins / losses, win rate, average R, expectancy; excursion list with "blank =
  excursion not reconstructed". capacity.html: all limit groups with configured, used, remaining, status, note.
- DP-S025 FACT, vm.html: RAM available, load average, two disks, the note on missing CPU / RAM history, disk history table.
## strategies.html (580), screen 03
- DP-S026 FACT: 8 KPI cards (total, active, quiet, silent, signals, trades, P&L, win rate; two sparklines), filters, family cards (every
  family since Rama's ruling of 19-Aug, L116-123), an 18-column table with drag order, paging, seven link cards, a status legend.
- DP-S027 FACT + INTERPRETATION (point for AUDIT, important): a negative ROI is printed as "—": column roi has kind "pct" and pctFmt returns
  "—" for any value below 0 (L308, L476, L546). The page's own comment says "no margin reserved" and "0% return" are different states
  (L354-356), but a losing strategy looks the same as one without data.
- DP-S028 FACT + INTERPRETATION (points for AUDIT): (a) the date box and its "Reload for this date" button do nothing: qs() is not
  overridden, the value of f.date is sent nowhere, and /api/strategies takes no date (L44-53, L271-275; DB-S107); (b) the alert banner
  is bound to this page's alerts list, which nothing fills (L8-9, L274); (c) the link cards promise "for selected strategy", but the page
  has no selection and the links carry none (L319-326); "Performance / Deep performance analytics" opens the older /pnl page.
- DP-S029 FACT + INTERPRETATION (point for AUDIT): the legend says QUIET = 30 min to 1.5 h and SILENT = "No signal entire day" (L260-265;
  the same text on signals.html L289-293), while the rule in use is yellow up to 120 min and red above 120 min or none (gui_config.yaml
  L28-30; DB notes). A strategy with a signal 3 hours old is SILENT against the legend.
- DP-S030 FACT: the export link applies the four filters and ignores the export flag; the comment gives the reason (L138-143): "RULED
  19-Aug-2026 ... EXPORT: Download XLSX", and turning the flag on "would also un-disable S04/S08/S09, which have no export route".
- DP-S031 FACT: statusOf turns every colour that is not RED or YELLOW into ACTIVE (L330-335; with DP-S014, DB-S180). "Allocated" = used +
  remaining of the shared intraday bucket, as its comment says (L338-344).
## signals.html (616), screen 04
- DP-S032 FACT: nine KPI cards from day-wide counts, filters, 14-column table (trading date to trade duration; no scanner by decision,
  L325-329), pages of 50 to 500, right-hand details with a stage list, three legends. System Score = achieved score, Score Threshold =
  required score (canonical names, 13-Aug, L11-16).
- DP-S033 FACT + INTERPRETATION (points for AUDIT): (a) "Date Range" has two boxes but only the first is sent (?date=from; L50-56, L355);
  the second changes nothing; (b) the KPI card says "Today" for any chosen date (L492); (c) the row-cap warning says "Narrow the filters to
  see the rest" (L198-201), but every other filter works in the browser on the loaded rows (L353-354), so the older rows of a day with
  more than 500 stored signals cannot be reached on this page.
- DP-S034 FACT + INTERPRETATION (points for AUDIT): (a) for a rejected, duplicate or expired signal the final stage prints received_at as its
  time (L545-548), so the receipt time stands for the rejection or expiry time while the page says times are "never invented"; (b) the
  stages Validated, Risk Passed, Capital Passed always read "not captured" (G-2), also for a signal that was rejected before them; an
  fm_ledger RESERVE row does carry time and signal id (DB-S194); (c) the legend ACTIVE / QUIET / SILENT belongs to screen 03; the status
  column here shows ACCEPTED, REJECTED, DUPLICATE, EXPIRED.
- DP-S035 FACT + INTERPRETATION (point for AUDIT): "View Full Details" links to /trades?trade=<id> (L269); no template reads the address (masked
  search for location.search / searchParams: none), so the trades page opens without that trade selected.
- DP-S036 FACT: the export button is the flag-closed macro (L123); no /api/export/signals route exists.
## orders.html (650), screen 05
- DP-S037 FACT: 8 KPI cards, filters, 18-column table (grain = ENTRY order), slippage and result donuts, delays, order values, details with
  three tabs. KPI cards come from the server for the day; the bottom panels are computed in the browser from the loaded rows.
- DP-S038 FACT (important, point for AUDIT): "Export XLSX" opens /api/export/orders (L614-617); no such route exists among the backend's 16
  export routes. HISTORICAL confirmation: UNPUSHED_LEDGER.md L1592-1596 and docs/audit/VISUAL_APPROVAL_LEDGER_19-Aug-2026.md L520-524 say it
  "returns 404 live ... Rama's ruling still owed".
- DP-S039 FACT (important, point for AUDIT): the execution details never match by construction: the page's rows use orders.order_id = the
  broker's id (core/schema.sql L316), while order_execution_log.order_id is the internal id carried by OrderFilled (core/events.py L94;
  broker/order_monitor.py L1000-1003; orders/slippage_recorder.py L119, L128); db_reader.order_exec_context joins the two (L2426-2445;
  api/trading.py L116-125). So timing, slippage, the slippage donut, "Avg Slippage" and three delays show "not captured" for every order,
  though the data exists under parent_trade_id. HISTORICAL: UNPUSHED_LEDGER.md L1580-1586 states the same finding and "NOT fixed here".
- DP-S040 FACT + INTERPRETATION (point for AUDIT, hidden while DP-S039 stands): the slippage donut compares |slippage_pct| (percent of the
  price, broker/order_monitor.py L138-140) with tolerance_fraction_used x 100 (a fraction of the stop-loss distance, e.g. 0.22 -> 22)
  (L561-577): two different bases, so almost every order would read "within".
- DP-S041 FACT + INTERPRETATION (point for AUDIT): boot() runs on every refresh and ends with applyFilters(), which sets page 1 and copies
  half-entered filters (L401-409, L438); in market hours that is every 5 seconds, so later pages cannot be kept open. HISTORICAL:
  UNPUSHED_LEDGER.md L1587-1591 names the suspicion for screens 04 to 06, "not inspected". Screen 04 does not reset the page (signals.html
  L401-416).
- DP-S042 FACT + INTERPRETATION (points for AUDIT): (a) "Apply Filters" and the date reload button do not load data (L438); a new date takes
  effect at the next poll, up to 60 s later outside market hours; the second date box is unused (L399); (b) row_cap is delivered but not
  shown, so a cut list has no notice; (c) "Order Created" and "Order Submitted" print the same stored time (L286-287); (d) the status
  filter lists raw order states while the Status column shows the derived result (L436, L490-493).
- DP-S043 FACT: "Total Orders" with the note "Filled only" equals "Filled Orders" by Rama's rule of 12-Aug (db_reader L2396-2402). HISTORICAL
  (VISUAL_APPROVAL_LEDGER L510-518): on production orders.qty_filled was 0 on all orders, so Fill % reads 0 and "Partial Fills" cannot be
  non-zero; "Rama's ruling still owed". FACT in code: order_result Partial Fill needs 0 < qty_filled < requested (db_reader L2378).
- DP-P001 SOURCES TO USE IN THE AUDIT: UNPUSHED_LEDGER.md and docs/audit/VISUAL_APPROVAL_LEDGER_19-Aug-2026.md record known dashboard defects and
  rulings of Rama for each screen (not A15 files by the index; owner to be looked up). Read them for intent.
## positions.html (1011), screen 06
- DP-S044 FACT: six KPI cards (open, long, short, capital used, MTM "n/a", today's realized P&L), filters, status strip, 20-column table with
  System / Filled / Broker pairs, four summary panels, a details drawer with four tabs, a full-details window, and a Close Position dialog.
  LTP, current value, unrealised, MTM and current R:R are shown as unavailable with the reason (no live price in the dashboard).
- DP-S045 FACT: the Close button opens a dialog that estimates value and P&L from a typed price only; its action button is disabled ("No broker
  order path exists in this dashboard", L596-608). The comment "its only POST route is /login" (L547-549) is out of date: POST
  /api/controls/action and POST /logout exist (DB-S109, DP-S002).
- DP-S046 FACT + INTERPRETATION (points for AUDIT), answer to DB-S126: the filters work only in the browser (L861-868), while the KPI cards,
  capital, long / short split come from the server for the day or all open positions, and the status breakdown counts the loaded rows; no text
  says that filtering leaves the cards unchanged. The card "Open Positions" says "Live · all dates", but the table holds only trades dated on the
  chosen day (db_reader L2578-2604), so an older open delivery position is counted in the card and has no row in the table.
- DP-S047 FACT + INTERPRETATION (point for AUDIT): like screen 05, boot() runs on every refresh and calls applyFilters(), which sets page 1 and
  applies half-entered filters (L688-698, L849); the second date box is unused (L686). A comment still says R:R "is deliberately NOT a table
  column" (L669-672) while the column is back (L664).
## holdings.html (829), screen 22
- DP-S048 FACT: six KPI cards, server-side filters that reset the page, 15-column table (three price columns always "—" with the reason),
  product split, health tiles with stated bases, delivery value at cost, orphan detector, side-by-side, categories, signal rejections, delta
  sum, broker snapshot, timeline, export. "Sync Now" is a disabled button with its reason (L470-476).
- DP-S049 FACT, answer to the check on the run's age: times of the last run are printed with the date when it is not today (L655-672). The
  comment records a HISTORICAL measurement: on 01-Sep-2026 the last run shown was 14 days old. No warning or age limit is drawn, and the
  KPI cards and "Matched" keep that run's result (with DB-S206).
- DP-S050 INTERPRETATION (point for AUDIT): the message "The last run could not reach the broker" depends on broker_reachable = false
  (L481-483, L616-618), which the script's early return keeps from ever being stored (DB-S205). "Last Correction" can only say "none recorded"
  (DB-S207).
- DP-S051 FACT: the page itself states its limit three times: the broker side is positions() only and is blind to delivery that settled into
  the holdings book on T+1 (L15-20, L734-739).
## trade_explorer.html (1146), screen 07
- DP-S052 FACT: six KPI cards with a stated base, a scope line ("... Every card, chart and count below describes this filtered set"),
  server-side filters, result chips, 23-column table, coverage line, four panels, details drawer and window, export with the same filters.
- DP-S053 FACT: the refresh calls refresh() and not boot(), and the comment gives the reason: boot() "would throw the operator back to page 1 with
  an empty filter set every five seconds" (L48-53). Screens 05 and 06 still have that shape (DP-S041, DP-S047).
- DP-S054 INTERPRETATION (points for AUDIT): (a) the scope line says "all N trades in range", but N is counted after the 2,000-row cap (DB-S128);
  (b) the lifecycle tab gives a time for "Trade created — capital reserved" and, in the next lines, says capital timing is "not captured (G-2)"
  (L422-440); (c) one comment still says the other filters are "client-side" (L765-768) against L727-731.
- DP-S055 FACT, HISTORICAL measurement quoted in the page (14-Aug-2026): signals.scanner equals trades.strategy on all 603 trades and 127,246
  signals (L672-679), the reason why the scanner column and filter were removed from screens 03 to 07.
## Findings over several pages
- DP-S056 FACT + INTERPRETATION (important, point for AUDIT): only execution, services and slippage print loadError (execution.html L462,
  services.html L481, slippage.html L453). On every other page a failed or refused page request leaves empty tables or the previous numbers
  without a word; the bar reports only failures of /api/dashboard.
- DP-S057 FACT + INTERPRETATION (point for AUDIT): "Live data connected" with a green dot is fixed text on holdings (L515), scanner_attribution
  (L478), strategy_health (L480) and strategy_ranking (L306); on live_activity it follows only the page's own live / paused switch (L517).
  It is shown whether or not data arrived.
## strategy_ranking.html (522), screen 19
- DP-S058 FACT: six KPI cards, five ranking modes, filters (range today / week / month / custom, trade type = the strategy YAML's intent,
  direction), 16-column table, score weights, trend counts, winners / losers, insights, export with the same parameters.
- DP-S059 FACT + INTERPRETATION (point for AUDIT): the lists are headed "TOP WINNERS TODAY" and "TOP LOSERS TODAY" (L267, L278), but their data
  is "net P&L over the filtered window" (strategy_ranking.py L346-357), so for week, month or custom the heading is wrong.
## strategy_health.html (780), screen 20
- DP-S060 FACT: six clickable KPI cards, 12-column table with a serial number (01-Sep-2026 ruling), status guide, score weights, trend, two
  panels declared without a source (health timeline, recent health events), silence setting, rejection donut, signal and trade activity,
  warnings, export. The silence choice changes only the view, and the page says so when it differs from the configured rule (L332-365).
- DP-S061 INTERPRETATION (point for AUDIT, with DP-S029): this page states the real rule ("no signal for more than" 2 hours, from
  gui_config.silence), while the legends of screens 03 and 04 say "No signal entire day".
## scanner_attribution.html (814), screen 21
- DP-S062 FACT: six KPI cards, 15-column table with the Scanner column back since Rama's ruling of 01-Sep-2026 (it replaced his 16-Aug
  ruling, L11-25), activity, ranking tabs, trend, quality gauge, funnel with a carry-over note, rejection donut, profit cards, mapping
  panel with links that open each scanner's outside web page in a new tab (L437-440), export. No filters by design.
- DP-S063 FACT (minor points for AUDIT): two comments still describe the earlier arrangement ("Scanner REMOVED", L511; "the whole reason the
  duplicate Scanner column was removed", L645-646); "Signals Last 7d" (L199) counts eight calendar days (DB-S209 a).
## pnl_analytics.html (765), screen 09
- DP-S064 FACT: period buttons, compare with the previous period, filters (strategy, symbol, trade type, direction), KPI row, summary table with
  totals (page kept at refresh), equity curve gross / net labelled realized only, drawdown with "Reported as unavailable rather than as
  ₹0.00", best / worst, two heat maps, attribution pie of absolute shares, three rankings, recent risk events, row-cap warning (L376).
- DP-S065 FACT + INTERPRETATION (points for AUDIT): (a) the "Yesterday" button takes the browser's UTC date minus 24 hours
  (Date.now() - 86400000, toISOString, L527-529), so between 00:00 and 05:30 IST it selects the day before yesterday, although the comment says it goes
  "through the SAME IST resolver" (L42-44, L477-478); the same code stands in screens 10 (L533) and 11 (L608); on a Monday it selects Sunday;
  (b) the panel "Recent Risk Events" reads /api/alerts (L442-454, L497-506), a source without a tracked writer (DB-S160, DP-S016), so it can only
  read "No risk events recorded", and its "View all" link opens /audit, another source (L443);
  (c) five export buttons are closed (DP-S006) while the line beside them reads "exports the N filtered trade(s) in view" (L464, L519-522);
  (d) missing values shown with the shared money() print ₹0.00 (Gross, Charges, Net before the first load or after a failed one, L62-64; DP-S004).
## slippage.html (729), screen 10
- DP-S066 FACT: budget line (mode, fraction, cap, ceiling, source), KPI counts whose unmeasured part is named, filters, 14-column drag table,
  rankings, five price buckets always listed, trend line that breaks at gaps, R:R panel with two measures under their own names, impact
  panel labelled as a counterfactual with its number of rows, donut, status guide, five live export buttons, row-cap warning, loadError shown.
- DP-S067 FACT + INTERPRETATION (points for AUDIT): (a) the comment says "A missing value is a DASH, never 0.00" (L569), but Potential / Actual P&L and
  P&L lost use the shared money() (L386-390) and "Impact on P&L" uses "|| 0" (L371), so a missing value prints ₹0.00;
  (b) table cells go in as HTML without escaping (cell() returns r[k] as text for x-html, L184, L484-497), while screens 11, 12 and 15 escape (esc());
  strategy and symbol names come from the database; (c) "Total Orders" counts completed trades (DB-S198 b) and no text on the page says so.
## execution.html (903), screen 11
- DP-S068 FACT: bands printed ("fast up to 2 s, moderate up to 5 s, slow above" of the TOTAL delay, fixed text L57 and fixed limits L632-633, equal to the
  service's constants), KPI row with the measured count and basis, filters with delay band and trade state kept apart, 17-column table in six groups,
  three rankings (UNKNOWN trade type shown as its own row), donut over measured rows, delay summary with "not instrumented" rows, seven newest
  warnings, throughput and delay charts, live exports, row-cap warning, loadError shown; the poll keeps page, sort and filters (L537-541).
- DP-S069 INTERPRETATION (points for AUDIT): the page prints the texts judged in part 5 without change: signals basis (L98), instrumentation note (L348,
  DB-S194), throughput note (L425, DB-S195 c), "Total Orders" (L76, DB-S195 d); "Yesterday" as in DP-S065 (a).
## live_activity.html (898), screen 18
- DP-S070 FACT: feed with nine chips and the same filter as tiles, pause = the page's own polling (L41, L486-501), six-stage pipeline, strategy table with a
  note for orders that cannot be attributed (L645-654), winners / losers, system events "showing 4 of N" with the two types nothing writes named
  (L299-301), open positions with n/a for LTP and MTM, capital ring, alerts banner, market pulse, export.
- DP-S071 FACT + INTERPRETATION (points for AUDIT): (a) important: the alerts banner states "No critical alerts or warnings today." (L450-451) and "0 critical ·
  0 warning" although its source has no tracked writer (DB-S202 a); every other gap on this page is declared, this one is not;
  (b) the feed line "Showing 1 to N of N events (T today, all categories)" (L831-837) gives the capped numbers as the day's total (DB-S201) and carries
  no cap warning; (c) "Live data connected" and "Currently connected to live data stream" (L516-518, L813-819) follow the page's own LIVE button, not
  the result of the last request; (d) the tiles have no Risk or Capital entry while the chips have both (L545-571), as the design asks.
## services.html (796), screen 12
- DP-S072 FACT: overall status with counts and percentages of the whole fleet, uptime card with resource strip (each gap shown as NOT INSTRUMENTED, grey, or
  NO DATA, amber, L639-655), database and broker health, service table with drag columns and filters (page kept at refresh, L519-522), five
  dependencies, events, alerts, auto-recovery, readiness (computed now) with preflight as history under it, trends, throughput, status guide,
  two live exports, loadError shown.
- DP-S073 FACT + INTERPRETATION (points for AUDIT): (a) the panels "Alerts" ("No alerts.", L297-311) and "Auto-Recovery" ("0 triggered ... No recovery attempts
  today.", L316-337) read telegram_alerts and preflight_autofix_log, which no tracked program writes (DB-S155, DB-S160), so the page states a
  quiet day for things that are not recorded, although it separates NOT INSTRUMENTED from NO DATA elsewhere; (b) Started At, Last Heartbeat
  and the three "Last health check" times print only the clock time (hhmmss, L627, L676-677), so a stamp of an earlier day reads as today's.
## capital_risk.html (1,004), screen 08
- DP-S074 FACT: ten numbered panels from seven requests; own money() and pct() that print a dash for a missing value, with the reason written down
  ("OVERRIDES pageBase.money(), WHICH IS WRONG FOR THIS SCREEN", L734-745); a pinned simulation marked as hypothetical; limits table in a fixed
  order with "NO CAP" and "PRE-TRADE" rows explained; engine belief time printed when a sync row exists; export closed (L354).
- DP-S075 FACT + INTERPRETATION (point for AUDIT): own load() ignores the HTTP status, uses Promise.all, so one failed request leaves every panel at its old
  values (L702-712), no error is shown, and "● Live" is fixed text (L212); /api/pnl is requested at each refresh and not used (L706, L711).
- DP-S076 FACT + INTERPRETATION (point for AUDIT): one limit, two amounts on one page: panel 2 takes the daily-loss limit from /api/risk (percent of the
  day's first INIT row, risk_capital.py L31-33) and panel 4 computes percent x total_live (latest INIT / SYNC row, page L809-813), so limit, remaining
  and usage differ once a SYNC row has moved the total. The page also prints "Real Cash = Opening + cash adjustments - Consumed" (L242), while the
  API's formula is "opening + pay-in - pay-out" and consumed is taken off only for "available" (risk_capital.py L244-252).
- DP-S077 FACT + INTERPRETATION (point for AUDIT, important): panel 9 "Capital usage through day" adds up margin_delta from zero over the rows of
  /api/capital (L924-937). (a) That reader returns at most the 500 newest rows of the day (db_reader L1105-1114), without a notice, so on a longer day
  the sum starts in the middle; (b) margin reserved on earlier days (open delivery positions) is not in the start value, and its release today
  pulls the line below zero, where it is cut to 0; (c) a COMMIT row carries margin_delta 0 although the actual margin differs from the reserved
  margin (capital/fund_manager.py L941-968), so the difference of every fill stays in the sum. The figure beside the curve comes from
  trades.margin_reserved, so the two can disagree; the note says "real capital committed vs available" (L955). Points are spaced by row, not by time.
- DP-S078 FACT (minor points for AUDIT): the TOTAL rows print "100%" for a segment even when its total is zero and the rows show a dash (L541-543); panel 8 lists
  six strategies under a TOTAL of all, without saying so (L901-903, L595-597); "No risk events recorded today." reads the alerts source without a
  writer (L565; DB-S160).
## config.html (678), screen 16
- DP-S079 FACT: information only; source badge (TODAY'S SNAPSHOT / YAML ON DISK - no snapshot for today / UNAVAILABLE), KPI strip with "intraday /
  delivery" values, ten category tabs, scoring weights, slippage panel, Mode-Specific and Global Limits panels with reasons, broker costs,
  comparison and history (six rows, "View all"), one search applied to every table and to the export. It says "Change author is not captured
  anywhere in the system (G-5, single operator)" (L505).
- DP-S080 FACT + INTERPRETATION (points for AUDIT): (a) the badge reads "TODAY'S SNAPSHOT" whenever the source is config_snapshot (L61-64), also when the reader
  returned an older one (DB-S191 a); only the printed snapshot time shows it; (b) important: the slippage table lists the four price bands of the
  flat_tiers mode with "Allowed Slippage (₹)" 1.00 / 1.25 / 2.00 / 3.00 (config_view.py L496-510; system_config.yaml L675-681 "flat_tiers mode ... kept
  for A/B"), while the deployed mode is sl_fraction, which never reads them (orders/order_placer.py L345-361); the page says "Enforced by
  entry_gate.slippage_control (mode: sl_fraction)" (L290-292), so limits that are not applied are shown as enforced.
## controls.html (676), screen 17
- DP-S081 FACT (cross-check of the whole snapshot): the server side of the control plane does not exist: no program outside ops_dashboard names a control
  plane, /control/ path, port 8600 or its token; the trading process's own HTTP routes are /health and /webhook/<scanner>
  (signals/webhook_receiver.py L364, L406) and /health, /metrics, /metrics/prometheus (scripts/healthcheck_server.py L69, L133, L263). The
  "design authority" CONTROL_PLANE_DESIGN_17-Aug-2026.md, named by controls.html L11 and control_client.py L5, is not in the snapshot.
  HISTORICAL: UNPUSHED_LEDGER.md L2909-2929 (Entry 32, 01-Sep-2026): "designed on 17-Aug and never built on the trading side"; "S17 is truthfully
  100% VIEW"; building it is a separate decision. CORRECTION to DB-S019: there is no server side in the trading process at the snapshot; the
  dashboard can send control actions only if such a server exists. So the page always reads "CONTROL PLANE UNAVAILABLE" and every
  control stays disabled (L38-44, L141, L247, L265, L459); it does say so.
- DP-S082 FACT + INTERPRETATION (point for AUDIT, important): panel 11 "Configuration comparison" reads drift.changed_keys or drift.keys (L618-622), but the
  payload's key is drift.changed (config_view.py L144-155), so it always reads "No configuration change detected.", also after a change.
- DP-S083 FACT + INTERPRETATION (point for AUDIT): panel 10 "Broker costs" looks for a group whose name contains "broker" (L611-617); the eight groups are
  System, Risk, Capital, Strategies, Scanners, Execution, Smart Target, Slippage (config_view.py L52-53), so it always reads "No broker-cost
  snapshot available."
- DP-S084 FACT + INTERPRETATION (point for AUDIT, important): the card and the rail line "Trading Status" print the kill-switch state (controls.py L326), whose normal
  value is INACTIVE, so in normal trading the page reads "Trading Status: INACTIVE".
- DP-S085 FACT + INTERPRETATION (points for AUDIT): (a) the GLOBAL table says "one value governs BOTH modes - the config has no delivery variant" over Max Trades
  and Max Positions, although max_daily_delivery_trades and max_open_delivery_positions exist; HISTORICAL: this and the score source
  (DB-S145) are recorded as two known truth defects, "reported and not touched" (UNPUSHED_LEDGER.md L3087-3099, L3451); (b) "Paused Strategies" counts
  every strategy that is not enabled, the shadow one included (controls.py L287, L317), against the page's own rule "A SHADOW IS NOT A PAUSED STRATEGY"
  (L125); (c) that a pause of new entries clears at a restart is in the payload note (controls.py L310) but not on the page; (d) the percent
  limits are shown as percent and typed as a fraction (placeholder "3.00%", input 0.03, step 0.01, L197-200, L577-598) without a hint; (e) three texts
  send the operator to "Configuration" to change a value (L100-103, L200, L452), which is an information screen (DP-S079); (f) both history
  panels show audit records of any kind (DB-S149) under "No control actions recorded." / "No audit rows for today." when empty; the alert switch
  shows a dash (DB-S141).
- DP-S086 HISTORICAL (UNPUSHED_LEDGER.md L3354-3560, 02-Sep-2026): all 22 screens approved on local renders, "NO screen is VERIFIED LIVE"; the redesign was merged and
  pushed 02-Sep 23:39 IST and lies in the deployed work tree; the running gui-dashboard service keeps the old pages until Rama restarts it
  ("OWED"). Whether that restart took place is looked up below; otherwise UNKNOWN / NOT ESTABLISHED.
- DP-S087 FACT + INTERPRETATION (point for AUDIT, completes DP-S073 b): "Started At" on screen 12 receives the raw systemd text (host_reader.py L166-169, example in its own
  comment "Fri 2026-08-15 08:15:19 IST") and the page prints characters 11 to 19 of it (services.html L627, L676-677), which gives "-15 08:1" instead of a
  time. The page's function fits only ISO stamps; the screen-12 tests feed ISO stamps (test_screen12_system_health.py L345, L518, L602, L668, L681).
## audit.html (771), screen 13
- DP-S088 FACT: six cards, six filters with Apply (an "applied" copy, so a refresh keeps the applied filters, L469-501), nine-column table with drag and paging,
  details with OLD / NEW value, four-stage timeline (only "Applied" measured), category donut, events over time with four range buttons that also set the date
  filter (L507-517), top users ("process" badge), retention overview ("NOT INSTRUMENTED" retention period), critical changes, live export with the applied
  filters. Cells are escaped (esc, L567-571). User, source and status gaps are printed as NOT INSTRUMENTED with a reason (L574-592).
- DP-S089 FACT + INTERPRETATION (points for AUDIT): (a) a configuration key that was added or removed has one empty side in the diff (services/audit.py L175-191), and the
  page then prints "NO OLD/NEW VALUE RECORDED - This record is not a configuration value change, so the system stores no before/after pair for it"
  (L237-243), which is wrong for such a record and hides the side that is known; (b) the card CONFIGURATION CHANGES counts only the category
  "Configuration", while a changed setting under system.risk, system.capital, scoring, entry_gate, alerts and others is filed as Risk, Capital, Strategy or
  Service (services/audit.py L69-108, L453-454), so a changed risk limit does not count as a configuration change; (c) each source is read up to
  2,000 rows (config 200, oldest first) without a notice, while the header prints "(N matching)" (L117; DB-S092, DB-S170); (d) the range starts and ends on the
  browser's UTC date (toISOString, L510-513), so from 00:00 to 05:30 IST the default window ends yesterday and today's records are missing; the server's own default
  (IST date) is overridden; (e) the export link's tooltip counts all records of the window (total_records) although it exports the filtered view (L424);
  (f) the service's note that a snapshot stamp is "when the system OBSERVED the configuration" says it is stated on the screen (audit.py L24-27, L497-500), but the page
  prints neither data.note nor kpi_note; it is visible only in the Detail line of a chosen record; loadError is not shown.
## trade_logs.html (839), screen 14
- DP-S090 FACT: six cards with a base for every percentage, nine filters, ten-column event table, trade timeline and replay of the measured stages only, details with three
  tabs (raw = the derived event record itself, L281-285), event-type counts with NOT INSTRUMENTED for Risk / Capital Passed, severity, search, retention,
  critical changes, auto-recovery, recent errors, live export. Text goes through x-text (no HTML injection of stored text).
- DP-S091 FACT + INTERPRETATION (point for AUDIT, important): the filters "Event Type" and "Status" offer only "All Event Types" / "All Statuses": the page fills
  each list from filters.options[key] (L534-541, L605), and the service returns options for strategy, symbol, direction and trade_type only
  (services/trade_logs.py L417-420), although it accepts both filters (L290-292) and sends the two lists under other names (event_types, statuses, L411, L414). Two of the
  nine approved filters cannot be used from the page. The screen's test checks that the nine filters exist, not their options
  (test_screen14_trade_logs.py L387-390).
- DP-S092 FACT + INTERPRETATION (points for AUDIT), screens 14 and 15: (a) the request is built from the live input fields (this.f, trade_logs L588-592, logs L563-567), so a value
  typed or chosen but not applied takes effect at the next automatic refresh, without the page number going back to 1, and is in the export link at once;
  screen 13 keeps an applied copy; (b) default window on the UTC date as in DP-S089 d (trade_logs L581-584, logs L556-559); jobs declared between 00:00 and
  05:30 IST fall outside the default window until 05:30; (c) no loadError; a failed detail request leaves "Select an event with a Trade ID ..." without a message
  (trade_logs L663-665, logs L669-672); (d) trade logs: up to 8,000 rows per source are read without a notice (DB-S095), and the over_time series is computed and
  not drawn; (e) "SUCCESSFUL TRADES" means closed without an error event (DB-S167) and the page gives no definition.
## logs.html (773), screen 15
- DP-S093 FACT: six cards with bases, five drop-down filters and five "contains" searches (Error Code disabled with the reason), event-type chips with NOT INSTRUMENTED for the
  types without a source, eight-column table, details, four-stage timeline ("Duration NOT INSTRUMENTED"), error and recovery panels, services list of ten names
  with event counts, severity donut, Trading Impact declared NOT INSTRUMENTED, dependencies from screen 12, replay of recorded neighbours, retention, live export.
- DP-S094 FACT + INTERPRETATION (points for AUDIT): (a) the scan line prints "N log file(s) read, N lines parsed" with the skipped counts (L609-616) but not that only the last 2,000 lines
  of each file are read (DB-S036, DB-S165), so counts, percentages and "Total events" look like whole-day figures; (b) after a severity or event type is chosen
  its list offers only that value, because these two option lists come from the filtered rows (services/system_logs.py L322-324, L356-357), while the others come from
  all rows; (c) "Broker Connector" and "VM" stay without a status even when screen 12 has values (DB-S164).
## Checks across the pages
- DP-S095 FACT: escaping of stored text in HTML-built cells: execution, services, audit and logs use an esc() function; orders (L478-496), positions (L913-956), trade
  explorer (L1052-1089) and slippage (DP-S067) put symbols, strategy names, ids and statuses into the cell HTML unchanged. Recorded as a program fact
  only; its effect is not assessed (D-07 and the direction's limits).
- DP-S096 FACT: rows are capped on more screens than say so: a notice exists on signals (500), slippage, execution and P&L analytics; positions (trading.py L294), trade
  explorer (L521), audit, trade logs, system logs, capital and live activity cap rows without one (DP-S016, DP-S071 b, DP-S077 a, DP-S089 c, DP-S092 d, DP-S094 a).
  Point for AUDIT.
- DP-S097 FACT: live pipeline on screen 18: Validation = signals received today less duplicated and expired; Risk = validated less risk rejections; Capital = that less capital
  rejections (db_reader L3865-3943). So "Risk" and "Capital" count signals not rejected there; signals rejected for other reasons (score,
  gate, queue) and signals still waiting stay in both numbers. The page shows the names only.
- DP-S098 FACT, template inventory (answers DB-S008): 33 files = 29 mapped screens + dashboard, login, base and components (macros). FACT: htmx.min.js is loaded by
  base.html L149, but no template contains an hx- attribute; the pages work with Alpine and fetch. The library facts for the inventory: htmx version string 1.9.12, 48,101
  bytes; Alpine version string 3.14.1, 44,659 bytes. Third-party status is stated by the repository itself (test_isolation.py L80 "minified libs"; G5 documents
  "self-hosted Alpine+htmx, no CDN"); where they were downloaded from is UNKNOWN / NOT ESTABLISHED. Their implementation was not studied.
- DP-S099 FACT, answer to DP-S086: no later record of a gui-dashboard restart was found in PATHS.md, docs/SYSTEM_MAP.md, UNPUSHED_LEDGER.md or the files of docs/audit that name the
  unit; the newest status line still says "RAMA OWES sudo systemctl restart gui-dashboard" (PATHS.md L14, 02-Sep-2026). Whether the redesigned pages were ever served
  is UNKNOWN / NOT ESTABLISHED. HISTORICAL: the ledger's own statement "Every approval to date was a LOCAL render".

# Part 6, documents (19 dashboard documents and 4 dated reports): read in full as HISTORICAL / stated intent, 27-Dec-2026
Everything below states what a document says (HISTORICAL, or intent). FACT is used only for a comparison with the snapshot's programs.
## ops_dashboard/deployment/INSTALL.md (181)
- DP-S100 HISTORICAL (runbook for the VM): own Python environment without the broker library (L14-20); production values and sign-in values in a git-ignored local overlay file
  made on the PC (L22-79); rotation steps (L81-95); smoke test (L97-102); how the page is reached (L104-154: location only, nothing copied); unit installed by hand, reboot
  drill, rollback (L156-172); tests on two database fixtures (L181). L9-11: the push hook checks files out and starts nothing, so after an update
  the dashboard serves the old code until someone restarts the unit (same point as DB-S001 group and DP-S099). L3-6: reports download stays off (Q3 locked 03-Jul-2026).
## ops_dashboard/docs/COMPONENTS.md (82)
- DP-S101 HISTORICAL intent: "every later screen composes these" shared components, no hand-made table, filter, KPI or panel (L3-7); one score (L8 rule), export flag default OFF
  (L7 rule), two-state panels never show a made-up value (L15-19); table standard: sort, rows per page, text at least 13 px (L80-82). FACT: at the snapshot most
  macros are used by tests only (DP-S005) and the pages carry their own tables and panels. Point for AUDIT (deviation from the stated rule).
## ops_dashboard/docs/F_BACKLOG.md (46)
- DP-S102 HISTORICAL: roadmap F1-F9 moved here on 04-Aug-2026 from a retired file; "appending is not scheduling"; F5 = reports download, F7 = CSV exports, F9 =
  live price and unrealized P&L; findings of the soak go in as F10 onward. FACT: no entry after F9 in the snapshot.
## G2_READINESS_VERDICT.md (96), G5_SIGNOFF_EVIDENCE.md (124), G5e_DEPLOYMENT_PLAN.md (391), SOAK_EVIDENCE_TEMPLATE.md (80)
- DP-S103 HISTORICAL: 03-Jul-2026 verdict "GUI ready, display-only confirmed", 240 tests passed, 29 routes, the only POST routes were sign-in and sign-out, no control module (G2
  verdict). FACT: at the snapshot POST /api/controls/action exists as well (DB-S130 group, DP-S081), so the verdict no longer describes the committed program.
- DP-S104 HISTORICAL: 04-Jul-2026 local validation of the redesign: 354 tests passed in a clean environment, 61 routes swept (no 404, no 500), the browser check by Rama
  "PENDING", recommendation "CONDITIONAL GO" (G5_SIGNOFF L30-43, L49-64, L74, L105-121). No later version of this evidence is in the A15 files.
- DP-S105 HISTORICAL (acceptance rules, useful as intent for the AUDIT): soak contract S1-S8 (SOAK template L8-19; G5e plan L209-223): shown values equal the database (S1), read errors
  0 (S3), last signal / order / trade match and keep advancing (S5), one drift in the capacity figures = FAIL (S7), silent and active badges match the signals table (S8);
  3 clean market days; "Never fabricate an entry". FACT: the template is empty; no filled copy is in the snapshot files owned by A15: whether the soak was ever
  completed is UNKNOWN / NOT ESTABLISHED here.
- DP-S106 HISTORICAL (G5e plan): the trading units and the dashboard are separate (L186-189, only the dashboard unit is restarted); roll back on any database busy error
  tied to the dashboard (L191-197); 21 menu screens and 9 pages kept off the menu (L260-273); validation matrix naming the source of truth for each screen (L340-360),
  to be compared with the fields read at the snapshot in the AUDIT. Its Trade Logs row names reconciliation_log and /api/logs?id= as the raw drill (L357);
  Live Activity "7-source merged feed" (L350).
## G2b1_strategy_attribution.md (42), G2a_capacity_inventory.md (295)
- DP-S107 HISTORICAL intent (G2b1): scanner to strategy is 1:1 (15 pairs, 03-Jul-2026); status families: "accepted" includes GATE_* and RETEST_* states, "rejected" is
  REJECTED_*; rules R1-R6 (received = webhook receipts over the strategy's scanners, unmapped scanners listed as "shared"; ROI = net P&L / margin of today's trades; last
  failure = later of a failed order and a losing close). Supports the point that Trade Logs counts GATE_ states as rejected (DB-S169).
- DP-S108 HISTORICAL + DECISION recorded there: Ruling 1 of Rama (07-Aug-2026) makes G2a the single source of truth for the control inventory (L3-20): row unit, inclusion rule and
  value provenance (L22-33), 44 rows of which 8 are shown in the capacity widget (L47-58, L286-291); decisions D1-D8 (L277-284). Its location inside the dashboard folder is
  called "known and accepted" (L35-38).
- DP-S109 FACT + INTERPRETATION (points for AUDIT), G2a against the programs at the snapshot: row 1 / D1 still count every non-REJECTED trade, the program was changed on 14-Aug-2026 to
  the executed statuses (DB-S042); row 4 and D4 name capital_snapshot, which the program no longer reads (DB-S045); row 5's formula still says 5 although the value is
  4; rows 7-8 were marked INERT in July, amended on 07-Aug, and the program shows INERT only while force_intraday_only is true (capacity.py L183-190), which matches the
  committed value false; D5 (streak over all days) differs from the engine (DB-S216). The document that is declared the authority is therefore not current on
  rows 1, 4 and 5. Owner of the limits: other topics; owner of the displayed figures: A15.
- DP-S110 HISTORICAL figures in G2a §F (rejections by reason, July-August 2026) are kept as statements of that document, not as facts of this STUDY; it also names two real
  positions by symbol (not copied).
## G3_0_CONTROL_PLANE_INVESTIGATION.md (146)
- DP-S111 HISTORICAL (03-Jul-2026), relevant to what the page can show: the kill switch in the trader's memory is the authority while it runs and the database row is read once at start,
  so after clearing the row the page can say INACTIVE while the trader is still halted (L12-47); strategy "enabled" flags are read at start and an automatic pause lives in memory
  only (L49-66): neither state can be seen in the database the dashboard reads. The control itself is A13's; the display is A15's. Point for AUDIT: which pages show the
  stored kill-switch row as the current state (DB-S119, DP-S021).
- DP-S112 HISTORICAL: L98-101 "watchman ... exits 0 at the 08:15 start and nothing re-starts it during market hours - pre-existing": an independent statement of the restart behaviour
  studied in part 1 (unit) and part 3 (program); compare in the STUDY with the unit's Restart setting and the program's exits.
## G5_REDESIGN_PHASE_A.md (271), G5_REDESIGN_PHASE_B.md (447)
- DP-S113 HISTORICAL (04-Jul-2026): the reason for the redesign and its ten locked decisions (Phase B L9-17): preserve existing endpoints, additive fields only; broker / system / difference
  shown side by side; unavailable data shown as unavailable, never made up; Controls read-only with no writes (L4); Capital & Risk one page; reports endpoint untouched (L6);
  export behind a flag that is OFF (L7); one System Score (L8); events and alerts merged into other pages (L10).
- DP-S114 HISTORICAL: named data gaps G-1 to G-6 (Phase A L164-170; Phase B L298-309, L430-432): live price and unrealized P&L, broker holdings, times per processing stage, raw
  broker answer, author of a change, uptime / processor / memory. Four proposals P-1 to P-4 to store the missing data "NOT scheduled ... need Rama's explicit trigger".
  FACT: at the snapshot the pages still print these as not captured / not instrumented (P6 notes), except those the later notes name.
- DP-S115 FACT + INTERPRETATION (points for AUDIT), decisions of July against the snapshot: L7 (export OFF, "endpoint 403" test asked for, Phase B L373) against live XLSX routes on most
  screens with no server-side flag test (DB-S214 b; a later ruling "EXPORT: Download XLSX" of 19-Aug-2026 is quoted in strategies.html L138-143); L4 (no writes) against
  POST /api/controls/action (DP-S081); "EXTEND only, no field changed" against the later rebuilt screens. Each needs the later decision looked up before it is
  called a deviation.
- DP-S116 HISTORICAL: Phase B's plan lists broker_reconcile_reader and pnl_analytics services (L338-342). FACT: neither file exists at the snapshot; the period figures are
  built in services/analytics_period.py (P5 notes) and the holdings page takes broker-side values from system tables (DB notes on holdings).
## SEEDING.md (75)
- DP-S117 HISTORICAL (19-Aug-2026), important for the value of test evidence: the claim "page overflow 0 on all 21 screens" was made with a harness that is not in the repository; its data
  seeding was not recorded and "cannot now be recovered"; for 20 screens the document calls the result "unverified" (L17-30). It adds no check to an automatic run (L4-5).
- DP-S118 HISTORICAL (measured read-only on the VM on 19-Aug-2026, L43-50): system_metrics had 3,651 rows, 3,069 with a real disk_used_pct and none with a real cpu_pct or memory_mb. It agrees
  with the FACT that the only writer passes sentinels for these two (CT and SP notes on capture_metrics_baseline / size_logger) and that screen 12 can draw only the Disk
  chart.
## redesign/01_login_asset_spec.md (169), 01_login_gap.md (85), 02_dashboard_asset_spec.md (33), 03_strategies_asset_spec.md (59), 04_signals_asset_spec.md (170), assets/README.md (11)
- DP-S119 HISTORICAL: picture and icon needs per screen, all solved with inline drawings and two committed .webp files (login art, brand mark); the asset folders hold 28 empty
  marker files (.gitkeep; reports/output/.gitkeep is a 29th marker with one line of text). Two documents of the same screen disagree about what existed before (01_login_asset_spec L36-42 "already ships" the art; 01_login_gap L8-18 "never
  existed in any branch"); the snapshot's login.html has it (DP notes on login). No effect on reporting or monitoring.
- DP-S120 HISTORICAL + DECISION recorded there (04_signals_asset_spec L33-68): Rama, 13-Aug-2026, system-wide: System Score = the achieved score (screener_results.score), Score Threshold =
  the required one (eligible_score, else the configured min_pass_score); the label "Signal Score" is retired. FACT: the pages follow it (signals L340-341, orders L383-384,
  positions L648-649, trade_explorer L694-695, slippage L505-506, execution L500-501, trade_logs L770-771).
- DP-S121 FACT + INTERPRETATION (point for AUDIT): where eligible_score is missing the threshold shown is today's configured value (api/trading.py L59-60, L128-129, L263-264, L473-474), so an
  old signal can be shown with a threshold that was not the one applied to it; the page gives no sign of the fallback. trade_logs prints a dash instead
  (services/trade_logs.py L674, L696; page L761, L771), so two screens answer differently for the same signal.
- DP-S122 HISTORICAL: honest gaps stated for screen 04 (L102-109): stage times "not captured", trade type "-" when the entry order row is missing, 500-row limit announced on the page.
## reports/crash_test/day5_master_report.md (98), handoff_day5.md (62), day6_ct159_final.md (125)
- DP-S123 HISTORICAL: written reports of a crash-test exercise on 10 and 11-Jun-2026 in the retired paper mode, on the VM; they name a machine address and stock symbols (not copied). They are
  records, not outputs of a program found in the snapshot: a masked search finds no program that writes these file names, and the validators they cite are in
  tests/crash_test only. Results they claim
  that touch A15: alert failures recorded in failed_alerts.log and flag files when the messaging service was blocked (day 6 L14, L112; owner A14); end-of-day messages at the
  stated times (L21-26); "Telegram / log / database: 0 discrepancies" of a test-only reconstructor (L60).
- DP-S124 HISTORICAL: day 5 was closed with pending items ("To be completed after EOD window", L98); day 6 L58-59 lists two failing checks as known (capital_snapshot unused; failed trades have no
  COMMIT row). Temporary limits used in the test are said to be put back (day 6 L90-100). None of this establishes behaviour at the snapshot.
## reports/weekly_patterns/patterns_2026-06-03.md (8)
- DP-S125 FACT: a title, a period line, a time line, a separator and one 84-character sentence. That sentence is a fixed string of the program itself (scripts/gemini_weekly_patterns.py, the
  text written when the model gives no answer): compared by program, not copied. So the only surviving weekly pattern report holds no analysis: on 03-Jun-2026 (a Wednesday)
  the job wrote its report file and its heartbeat path was open although no analysis was produced (SP-S084, SP-S085). INTERPRETATION (point for AUDIT): a file and a
  heartbeat are not proof that an analysis exists.
- DP-S126 HISTORICAL (docs/SYSTEM_MAP.md L316, L338; owner of that file outside A15): the system map says the first dashboard was put on the VM on 03-Jul-2026 and the July redesign (G5) on 04-Jul-2026, with
  "ONLY gui-dashboard restarted", a 61-route sweep and a comparison of several pages with the real database "ALL MATCH"; the soak S1-S8 was to resume on 06-Jul. No
  filled soak record or final soak verdict was found (masked search of docs/, PATHS.md and the ledger). So the July version was served according to that
  document; for the August-September versions of the 22 screens see DP-S099 (restart still owed on 02-Sep-2026).
# TESTS of the dashboard (49 files, 20,153 lines: 47 test modules, conftest.py, _js_syntax.py; 1,391 test functions). READ FOR INTENT ONLY, 27-Dec-2026 IST; not run
Reader: tools/tread.py (module text, test names, docstrings, assert messages, decision comments; code bodies not judged). Owner of tests in general: A19.
## Shared facts
- DP-S127 FACT: no declared automatic run includes these tests. run_tests.py names "tests/" only (L18); no unit, cron line, hook or shell script in the snapshot names ops_dashboard/tests (masked
  search); only documents and the ledger do (sweep_done_17jul2026.md L244: "pytest tests/ does not cover ops_dashboard/tests; both were run"). No file is skipped or marked as
  expected to fail (masked search for skip / xfail: none).
- DP-S128 FACT: every test works on invented data. conftest.py builds SQLite files in a temporary folder by its own CREATE TABLE texts, stamped as schema 41 and 42 (L808-810); the snapshot's schema is 45
  (core/schema.sql L1610; core/state_store.py L102). Text comparison of the 29 fixture tables with the real ones: 21 have the same columns; extra in the fixture only: screener_results.created_at
  (declared a "fixture-ism", L170-172) and eod_broker_reconciliation.recon_id; fewer columns: trades (34 of 59), innings (6 of 17), eod_broker_reconciliation, gtt_state, orders,
  signals, system_metrics (generated date column). The file's own rule: "The fixture's contract is to match schema.sql for every column a reader touches" (L168-169).
  INTERPRETATION: a green result shows that the code agrees with the fixture, not with the real database (see DB-S220 for a case at the snapshot).
- DP-S129 HISTORICAL, recorded inside the test files: defects that earlier fixtures hid: system_metrics with invented id and ts columns, so the disk trend was empty in production and shown as
  "NOT INSTRUMENTED" (conftest L683-692; screen12 L277); two INIT rows split by bucket that hid a doubled opening capital (conftest L463-476; "all 58 production INIT rows" have
  bucket both); capital_snapshot numbers called "fiction" because the table has 0 rows in production (L487-492); a missing eligible_score and a missing intent that made older tests
  empty (screen04 L72, L720).
- DP-S130 FACT: the tests check texts and payloads; "this stack has no JS runner" (test_g5a_components L1), so what a browser does with the pages (clicks, sorting, dragging, refresh) is not tested. Many
  assertions look for words in templates, scripts and style.css.
- DP-S131 HISTORICAL: suite results written in documents: 240 (03-Jul), 354 (04-Jul), 357 (17-Jul), then 485 to 583 passed with one failure, 2,081 to 2,159 passed with one failure, and 1 failed / 2,171 passed on
  02-Sep-2026 (UNPUSHED_LEDGER L502-3489). The one failure is named each time: test_c_venv_has_no_kiteconnect, because the run used an environment that is not the dashboard's own.
## One line per file (lines / tests): what it covers and the behaviour it wants
- DP-S132 frame and safety: test_isolation (103/4) no production import, a database write raises, no broker library in the dashboard's environment, no external address in pages; test_nav (79/7) all
  screens reachable from the menu; test_api_contract (169/14) the routes, their keys and that an anonymous caller is refused outside a named exempt set (test_api_contract L139; names only);
  test_auth (155/11) and test_s3_login_throttle (196/10) login behaviour (names and locations only, D-07; adequacy not assessed); test_screen01_login (164/14) the login page's texts.
- DP-S133 shared pieces: test_db_reader (132/13), test_trading_modules (102/13), test_freshness (57/5), test_summary_bar (29/2), test_pipeline_state (89/5: 13 stages; a stage's state comes from
  counts and time, HARD_KILL wins), test_capacity (128/14), test_strategy_tower (159/12), test_family_of_direction (30/3), test_strategy_score (107/9), test_g5a_components (144/14),
  test_g5b_reuse (133/14), test_g5c_analytics (164/15), test_g5d_operations (177/13), test_g2b2_screens (345/23), test_global_table_rule (280/12: Rama 02-Sep-2026, one freeze
  rule; "76 tables measured, 13 bounded"), test_b1_typography_floor (171/6), test_s1011_chart_labels (232/16), _js_syntax.py (106, helper: brace and string balance).
- DP-S134 OPEN QUESTION recorded there: test_b3_b4_spec_decisions (175/8) L1: the "RR Damage %" of screen 07 is blocked: the label of the specification matches rr_damage_pct, its arithmetic matches
  rr_degradation_pct; it waits for Rama's ruling and a data join (also test_closure_screens04_08 (346/22) L314). To be listed with the open questions of the topic.
- DP-S135 test_screen02_dashboard (722/59): recent events must come from the structured trading feed, not from system_events, which on production held only four kinds (HISTORICAL,
  18-Aug-2026: STARTUP 74, SHUTDOWN 72, KILL_AUTO_CLEARED 40, CONFIG_DIFF 28); at most a few routine rows, so that a burst of signals (HISTORICAL: 3,568 of 3,747 rows that
  day) cannot fill the panel; the panel says it is a selection; service "last update" is the unit's own state-change time, never the page's clock; unknown stays unavailable; a card reading 0 is
  neutral, a recorded deviation from the picture (L512).
- DP-S136 test_screen03_strategies (651/44): 16 configured strategies in 12 families, checked against config/strategies in the repository (FACT: 16 files at the snapshot); all families shown; export
  "Download XLSX" (Rama 19-Aug-2026) against the shared export button that stays switched off for screens 04, 08 and 09 (L441); capital "remaining" per row uses the shared intraday bucket and is NOT
  additive across rows (recorded there as known, L521-545); an unset bucket is never shown as zero.
- DP-S137 test_screen04_signals (265/11), test_screen05_orders (217/13: "Total Orders" = filled orders, ruling of 12-Aug-2026, while the percentages use all orders), test_screen06_positions
  (839/61: no live price source, so last price, unrealised result, MTM and current ratio must be "unavailable", never zero; second SL/TGT column is the broker's standing order, because
  avg_fill_price is NULL on every order (HISTORICAL claim, L142); capital used = filled quantity x filled entry; unpriced positions counted, not hidden; the close dialog cannot execute; login, logout and
  one control forwarder are the only POST routes, L466-506).
- DP-S138 test_screen07_trades (633/46: ROI on margin, planned and achieved ratio kept apart), test_screen08_capital_risk (376/18: pay-in and pay-out "unavailable", not 0), test_screen09_pnl_analytics
  (530/47: realised only, unknown trade type visible, no silent row limit), test_screen10_slippage (623/49: each trade against its own tolerance; an unmeasured trade is never a pass),
  test_screen11_execution (977/83: seven stages, four measured and three declared gaps; an unmeasured stage is never "fast"; a warning only above 5 s total or 3 s fill; the
  not-instrumented rows travel in the export).
- DP-S139 test_screen12_system_health (1,151/82), the screen whose rules matter most here: UNKNOWN ranks above HEALTHY in every roll-up and an empty set is UNKNOWN (L57-65); a host without systemctl
  gives UNKNOWN, not failed (L69); overall status is never fixed as healthy; NOT INSTRUMENTED and NO DATA are two different states and neither shows a number or green (L95-107, L298-320); a
  failed required service forces NOT READY even when the morning preflight said READY (ruling 15-Aug-2026, L504-548), an unknown required service gives NOT CONFIRMED (L585), a failed optional service does
  not block (L560); a READY with no check rows is degraded (L664); an attempted recovery is not a success (L692); uptime is the engine's own clock from its health address (L759).
  HISTORICAL measured claims: system_metrics 3,651 rows, 3,069 with a real disk value, cpu and memory always -1.0, response time never stored (L926).
- DP-S140 test_screen13_audit (682/48: user, source and stages are declared gaps; "No audit retention policy exists"; the kill-switch row is the present state, not a history; a change needs two
  snapshots), test_screen14_trade_logs (719/59: events derived from stored times; the nine filters must exist, their content is not tested; see DP-S091), test_screen15_system_logs (687/51: only dated
  JSON logs; foreign-shaped records skipped and counted; trading impact never inferred; a job's run time is never shown as a recovery time).
- DP-S141 test_screen16_config (1,078/67): the page shows, never changes; values come from the stored snapshot, scoring and costs from their files, and stay unavailable when the file is missing; each
  limit that has a delivery twin shows both columns and never borrows the intraday value; exactly seven delivery-scoped limits (FACT: seven at the snapshot, system_config.yaml L253, L254, L259, L283, L284,
  L314, L317; delivery_enabled L155 is a switch); every key of the snapshot reachable from some tab; "Changed by" is not recorded anywhere (L437).
- DP-S142 test_screen17_controls (366/26) and test_screen17_export (82/5): "a control may never look applied unless the running system said it was"; an unreachable control address answers 503 with applied
  False; a named list of actions; limits split only where the configuration splits them; a shadow strategy is marked and cannot be switched. Compare DP-S081: no such server exists in the snapshot.
- DP-S143 test_screen18_live_activity (1,065/70): every tile is a stored fact or NOT INSTRUMENTED; no "all systems operational" claim; the feed's order events need a fill time; webhook receipts and stored
  signals are two different bases and are never mixed (L308); orders that cannot be tied to a strategy are counted and named (L484); the list of system events says how many exist (L203).
- DP-S144 test_screen19_strategy_ranking (559/46), test_screen20_strategy_health (805/62: weights 30/25/20/15/10; "Scanner Offline" derived from webhook receipts; timeline has no source),
  test_screen21_scanner_attribution (1,133/85: one scanner to one strategy, measured on the real map (FACT at the snapshot: 16 scanners, 16 different strategies); signals = accepted +
  rejected + duplicate + expired; reasons by stored status, never by free text (HISTORICAL: free text once gave 1,189 capital rejections when the true count was 0, L281);
  score weights 25 each; no health history is stored), test_screen22_holdings (1,088/80: broker side = latest run of position_reconciliation, compared by run time because the 15:45 job only
  adds rows; quantities per symbol, not per row; "no record" is never "matched"; no market value, because no price source; a stale broker time must show its date (HISTORICAL,
  01-Sep-2026: a stamp of 18-Aug was drawn as a bare clock time); holdings of the broker are not read, only positions (L410-420)).
- DP-S145 INTERPRETATION: the tests are the clearest written statement of what the August-September screens should do (honest gaps, no invented number). As intent sources for the AUDIT they are secondary to Rama's
  rulings and the screen texts they quote; as proof of behaviour they are limited by DP-S127, S128 and S130.
# INVENTORY-ONLY FILES (27-Dec-2026 IST)
- DP-S146 INVENTORY, style.css: 438,424 bytes, 6,813 lines, 3,235 rules, 91 @media blocks, no @import, no @font-face, no url(), no "content:" text (so the style sheet itself prints no words). Only three
  rules hide content (x-cloak, the collapsed menu labels, one browser picker icon); 50 rules cut long text with an ellipsis. Not read line by line. Limits: how a page looks is not established by
  this study.
- DP-S147 INVENTORY, images: assets/branding/logos/algocore-mark.web.webp (8,062 bytes, 128 x 128) and assets/illustrations/login/login-chip-eagle.web.webp (108,860 bytes, 800 x 800). FACT: neither file is
  loaded at run time: the pages carry the pictures inside the HTML as data (login.html L120, base.html L45; login.html L9 names the file as the source). Pictures not opened.
- DP-S148 INVENTORY, ops_dashboard/.gitignore (16 lines, read): keeps the environment folder, caches, the local overlay backend/config/gui_config.local.yaml and raw pictures out of the
  repository. The other listed marker files: 28 empty .gitkeep files under ops_dashboard/assets and reports/output/.gitkeep (one line "Placeholder for reports output"). reports/output is the
  folder of the generated reports; the snapshot holds no generated report there.
- DP-S149 INVENTORY, package markers: ops/__init__.py (7 lines), ops/control_tower/__init__.py (8), ops_dashboard/backend/__init__.py (5), api (1), readers (5), services (5), reports/__init__.py (0 lines). Text
  only, no code beyond a docstring or version text (read with parts 2, 4 and 5).
- DP-S150 THIRD-PARTY INVENTORY: frontend/static/htmx.min.js (48,101 bytes, SHA-256 starts 449317ad) and alpine.min.js (44,659 bytes, starts 358d9afb): facts in DP-S098; implementation not studied. The third
  .js file, components.js, is first-party and was read (DP-S001 onward).
PART 6 COMPLETE: 33 pages + components.js, 23 documents, 49 tests, inventory items.
