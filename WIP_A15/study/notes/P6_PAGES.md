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
