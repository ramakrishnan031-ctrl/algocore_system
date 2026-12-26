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
