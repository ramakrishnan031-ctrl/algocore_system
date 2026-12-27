# A15 evidence: the dashboard, part 1: program frame, settings and readers

**Status:** APPROVED — evidence for the A15 STUDY, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4); passed, with the STUDY, by ChatGPT's step-5 review (27-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A15 opening commit was verified (D-76). Approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78): status marked APPROVED; content unchanged.
**Purpose and scope:** The frame of the dashboard program in `ops_dashboard/` and its readers (question group D of the A15 opening direction, first half): how it is installed and started, which settings it holds, the names and places of its access protection, and from which tables, files and system commands every value is read. The routes and services are in part 2 (`A15_DASHBOARD_ROUTES_AND_SERVICES_2026-12-27.md`), the pages in `A15_DASHBOARD_PAGES_2026-12-27.md`. Nothing is judged here; the AUDIT compares it with the intended behaviour. The dashboard was not opened, called or run.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15.

## 0. Conventions

- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`.
- Short names: DAP `ops_dashboard/backend/app.py` (332 lines); DAU `auth.py` (371); DGC `config/gui_config.yaml` (109); DCC `readers/control_client.py` (93); DMC `readers/metrics_client.py` (79); DCR `readers/config_reader.py` (336); DHR `readers/host_reader.py` (369); DLR `readers/log_reader.py` (232); DBR `readers/db_reader.py` (4,205), all in `ops_dashboard/backend/`; DGS `ops_dashboard/deployment/gui-dashboard.service` (26). All were read in full. A line number without a file name belongs to the file named in the heading of its section.
- "Screen nn" is the number that the program's own texts give to a page. "The engine" is the trading program. "Today" is the India date of the dashboard's clock.
- Access protection: names and places only, as the direction demands. Nothing is said about how strong or sufficient a mechanism is.
- Comments of the program that report a measurement on the running machine are HISTORICAL, with their date; the snapshot holds no database.

## 1. Installation, start and frame

- DB-S001 FACT, the package's own rules (docstrings of the four package markers and of DAP): an "isolated, read-only" web program with six rules I1 to I6: no import from the production packages, the database opened for reading only, no broker, only the machine's own address (port 8500), a login for every address. DBR is called "the ONLY SQLite touchpoint", `services/freshness.py` "the market-clock authority".
- DB-S002 FACT, `requirements.txt` (14 lines): an environment of its own with fixed versions: Flask 3.1.3, Waitress 3.0.2, pyotp 2.9.0, PyYAML 6.0.3, pytest 8.3.4, openpyxl 3.1.5 (for the workbooks that a person downloads). No broker package.
- DB-S003 FACT, the unit file DGS: installed by hand, because the hooks never manage services; no tie to the trading program's unit, on purpose ("the trader-down banner is a feature"); starts `python -m backend.app` from the dashboard's own environment; starts again after any end, 10 seconds later. Its description names the machine's own address, port 8500, "behind Tailscale": a statement of the file, not proof of an installation.
- DB-S004 FACT: the unit sets neither a stop time nor a place for its output, so the rules of the tool apply (CL-S098; output to the journal). UNKNOWN / NOT ESTABLISHED: whether it was installed or running.
- DB-S005 FACT, settings (DAP L153-168): `gui_config.yaml` is read first; a local file `gui_config.local.yaml`, when it exists, is laid over it. The local file carries the values of the machine and of the login; it is excluded from the repository and was not looked for.
- DB-S006 FACT, names and places of the access protection in DAP: a check before every request with two named exceptions (`_enforce_login`, L239-256); session settings (L185-194); a counter of failed logins from DAU (L195-198); the key of the session, from the settings or a key file (L98-139); the bind to the machine's own address (L313-321); a login for local development behind four named conditions (L45-96, L222-253).
- DB-S007 FACT, what is put together (L200-220, L258-265): eleven groups of addresses; two switches for the pages, table export and report download, both off unless set (a comment: "enabling table export is Rama's Q3 decision"); every answer tells the browser not to keep it.
- DB-S008 FACT, pages (L267-308): `/` shows `dashboard.html`; `/<page>` one of 29 templates from a fixed table; any other name "Not found". An error inside an address under `/api/` gives a JSON text with the code 500. The table of pages stands in the pages file, section 1.
- DB-S009 FACT, start (L312-332): Waitress serves with the address, port and number of threads of the settings (defaults: own address, 8500, 4). DAP sets up no log of its own; what the web tools do then is in CL-S100.
- DB-S010 FACT, names and places in DAU: test of a password against a stored hash (L42-63); second factor (`verify_totp`, L66-84; key names `auth.totp_secret`, `auth.totp_disabled`); treatment of failed logins (`LoginAttemptTracker`, L90-188; `authenticate`, L208-253, with a log event); the decorator `login_required` (L260-268); addresses `/login` and `/logout` (L277-304). The file's docstring calls the treatment of failures a lockout (L4-6), the class a throttle (L91).
- DB-S011 FACT, the set-up command (L310-367): asks for the login values and writes them into the settings file named on the command line (default DGC; a comment says that on the machine it is the local file), and prints the configured values on the screen. Types and places only.
- DB-S012 FACT, what the backend writes at all (text search over its 46 files): the key file of the session (DAP L123-131) and the login settings (DAU L316-330). No reader, service or address writes a file or a row; workbooks for a download are made in memory.

### 1.1 The settings file (DGC)

- DB-S013 FACT: rule I1 says that production values are "DUPLICATED here BY VALUE". The six folder and database settings in the tracked file name places on a developer's computer; a comment says that the machine's values come from the local file.
- DB-S014 FACT, limits of the strategy badge (L17-30): red at a loss of 500 or more, 3 failed orders or 3 losses in a row; yellow after 90 silent minutes, below 40 % wins with at least 3 closed trades, at 1 failed order or 90 % of the positions; silence: green up to 30 minutes, yellow up to 120, red above or without a signal.
- DB-S015 FACT: report download off; table export not mentioned (so off); port 8500, 4 threads; addresses of the engine's health program on the same machine with 2 seconds waiting time; a refresh every 5 seconds in the market window, else 60; six units to ask for (trading system, token watcher, alert watcher, watchman, security watcher, cron watchdog timer).
- DB-S016 FACT: the market clock is copied by value: opening 09:15, entries 10:00 to 15:00, square-off 15:17, close 15:30, Monday to Friday. At the snapshot the values equal `config/system_config.yaml` (L28, L47, L49). The file has no key for holidays or special sessions. INTERPRETATION: a later change on one side does not reach the other.
- DB-S017 FACT, key names only: `local_dev` (automatic login off) and `auth` (user name, password hash, second-factor secret; the three values are empty in the tracked file). A comment (L106) and the docstring in DAU (L67-78) describe the case of an empty second factor in different words; not assessed.

## 2. The links to the trading program

- DB-S018 FACT, DCC: "the dashboard's ONLY link" to a control address of the trading program on the same machine (default port 8600), with a token that is named by key only (L44-47, L58-66). It can ask for a status and send an action. Without a token, without an answer or with a refusal it returns a record that says so; it never raises.
- DB-S019 FACT: the design document that DCC names (L5) is not in the snapshot; the tracked settings have no block for this address; and no program of the snapshot serves it (DP-S081). INTERPRETATION: the "read-only" of the package texts means imports, the database and the bind; a way to send control actions exists on the dashboard's side.
- DB-S020 FACT, DMC: the engine's `/health` is asked with a time limit of 2 seconds (L24-65). A JSON answer means "trader alive", with its body and the measured time; so does an error answer that carries a JSON body (the docstring means 503, "degraded but running"); no answer means not alive. The file calls itself the only authority for "is the trader up right now".
- DB-S021 INTERPRETATION: the branch for error answers does not look at the number, so any error code with a JSON body counts as alive.

## 3. Settings and host

### 3.1 readers/config_reader.py (DCR)

- DB-S022 FACT, the settings that pages show (L28-53): the stored settings copy of the day from `config_snapshots`; without a usable copy the file `config/system_config.yaml`, marked "yaml_fallback"; without both "unavailable". For which day's copy is taken see DB-S050.
- DB-S023 FACT, strategies (L56-89): name, label, switch, direction, intent, order protocol, number of positions, entry times and target ratio are read from `config/strategies/*.yaml`, with defaults written here (switch on, 2 positions, no default for the ratio). POINT: compare these defaults with the ones of the engine's loader. A strategy file that cannot be read is left out without a word (L64-65).
- DB-S024 FACT, scanners (L92-115, L245-287): `config/scan_webhook_map.yaml` gives each scanner's strategy and the web address of its screen, which is passed on unchanged.
- DB-S025 FACT, the pass score (L118-147): `min_pass_score` of `config/scoring_weights.yaml`, else the same name in the system settings, else nothing. The system settings are asked for with an empty date, which always gives the newest copy (DB-S050).
- DB-S026 FACT, jobs (L150-177): switch, monitored, schedule, end mark and critical of each job from `config/cron_registry.yaml`. Used by one address only, which no page asks for (DB-S221).
- DB-S027 FACT, type and place only (L180-216): the account list file is read as a whole and the row of the running session, else the primary, else an enabled, else the first row is used for the header of the pages. The file was not opened in this study.
- DB-S028 FACT (L290-336): scoring weights and broker costs are handed on as they stand in their files; for the costs the block of the session's broker, or the only block. A comment says that neither stands in the stored settings copy (L292-294); the copy holds both (DB-S190).

### 3.2 readers/host_reader.py (DHR)

- DB-S029 FACT, units (L19-201): `systemctl is-active` with 2 seconds waiting time gives the state; on a machine without the command "unavailable". For screen 02 the time of the last change of state, for screen 12 the sub-state, start time, last exit code and number of restarts are read; the running time is counted with the machine's own clock.
- DB-S030 FACT, last copy of the database (L204-230): the newest file with the ending `.db` in the folder of copies, by change time. INTERPRETATION: a copy made before a change of the program, or of the analytics database, also has this ending and can be shown as the newest copy of the database (kinds of copies: CL file, section 7).
- DB-S031 FACT, the machine (L237-353): memory, load, processor share and network from the system's own files, the last two from two readings 0.2 seconds apart inside the request; used share of two disks from used ÷ total.
- DB-S032 INTERPRETATION: with this, five programs of A15 measure the disk by different rules (CT-S007 and DB-S031). Used ÷ total differs from the figure of `df` where blocks are reserved (CL-S099).
- DB-S033 FACT (L356-369): files `critical_alert_*.flag` in the data folder are listed for the banner. Their writers belong to A14.

### 3.3 readers/log_reader.py (DLR)

- DB-S034 FACT, the log viewer (L1-125): only files directly in the log folder; the tail of a file, at most 2,000 lines and 8 MB, first cut line dropped; JSON lines are taken apart with the field names that the logger writes (CL-S005); filters by level, text and identifier. "Download is not implemented anywhere."
- DB-S035 FACT, screen 15 (L128-232): of each day in the range the last 2,000 lines of `system_`, `reconciler_` and `trades_<date>.log`; lines that are not JSON or have another shape are counted and left out; every row gets a reference made of file name and position in the tail.
- DB-S036 INTERPRETATION: (a) of a day with more than 2,000 lines only the end is read, and the unread part is not in the counts of skipped lines; (b) the position moves when today's file grows, so the same reference points to another line later, against the comment that a repeated reading "addresses the same record"; (c) the date in the file name is the day on which the program started (CL-S004), so lines after midnight stand under the earlier date.

## 4. readers/db_reader.py (DBR): from which rows each figure comes

### 4.1 Access and groups of states

- DB-S037 FACT (L1-107): one short connection for each question, opened for reading only, 30 seconds waiting time, the analytics database added for reading when it can be reached.
- DB-S227 FACT (L60-82): the path of a database is put into the address text without coding its special characters (A03 D-06); the analytics database has a settings key of its own, nothing tests that it belongs to the main one (A03 Y-12), and a failure to add it is passed over without a word.
- DB-S104 FACT: the file holds no statement that writes (text search for the writing words of SQL).
- DB-S038 FACT, groups of trade states (L20-57): open = OPEN, PARTIAL, PENDING_FILL, EXITING; open positions = the same without PENDING_FILL; closed = CLOSED, CLOSED_MANUAL; executed = all of these. Rejected by risk = ten named REJECTED states of a signal, by capital = REJECTED_CAPITAL, REJECTED_RESERVE_FAILED, REJECTED_SIZING_VALID. Three comments name `capital/state_store.py` as the source of these words (L33, L279, L431); the file is `core/state_store.py`.
- DB-S051 FACT, families of a signal (L659-681): expired; duplicate; rejected = every REJECTED, DROPPED and SKIPPED state, QUEUE_FULL, PLACEMENT_FAILED and TIMEOUT; accepted = everything else, so also waiting and gate states.

### 4.2 Header and day counts

- DB-S039 FACT (L113-141): session row (date, account, broker, mode, trade type, times) and kill switch, both from their row number 1; without a kill-switch row the state is given as INACTIVE.
- DB-S040 FACT, the day's counts (L147-259): received, accepted and rejected from the sums in `webhook_audit`; duplicates, risk and capital rejections from `signals` by the time of receipt; entry orders by the time of placing; filled stop and target orders by the time of filling; closed trades by the time of the exit. A comment says that duplicates are normally dropped before they are stored and sit in the rejected sum.
- DB-S041 FACT: the query for entry orders takes only rows with a placing time of today (L205-222), so "created" always equals "placed". INTERPRETATION: an entry order that was created and never placed is counted nowhere.
- DB-S042 FACT, trades of the day (L262-296): trades created today in one of the six executed states, since 14-Aug-2026 the same list as the engine's (`core/state_store.py` L734-756; A03). The comment names a file that does not exist in the snapshot.
- DB-S043 FACT (L299-328): open positions = all open states, pending ones included; delivery positions = those with a CNC entry order; delivery trades of the day = every CNC entry order placed today.

### 4.3 Capital, losses and profit

- DB-S044 FACT, realised loss of today (L331-340): the sum of today's losing closes in `fm_ledger` (RELEASE_USED rows below zero); gains are not set against them. Compare with the engine: DB-S215.
- DB-S045 FACT (L343-426): opening capital = the day's first INIT row; margin in use = `margin_reserved` of the open positions; pending = the same for PENDING_FILL; realised result = sum of today's RELEASE_USED rows, already after costs; free = opening capital less margin in use, without the pending part, and 0.0 when no opening row exists.
- DB-S046 FACT (L443-486): present total and last synchronisation = the latest INIT or SYNC row, found with SQLite's `date(ts)`, while the opening row is found by the stored date. INTERPRETATION: for a time with +05:30 this function gives the UTC date (CL-S096), so a row written before 05:30 India time counts for the day before.
- DB-S047 FACT (L429-549): margin per segment and strategy: intraday = no CNC entry order, delivery = a CNC entry order; the additional buffer for stop orders is not in the figure.
- DB-S048 FACT, losses in a row (L552-571): counted back from the newest of the last 200 closed trades of any day until the first result of zero or more. Compare with the engine: DB-S216.
- DB-S058 FACT (L1051-1102): risk and capital rejections per strategy; losses in a row per strategy inside the newest 500 closed trades of all; sum of the risk amounts of open trades.
- DB-S059 FACT (L1105-1166): the day's ledger rows, newest first, at most 500; the curve of the realised result; the day's closed trades with net, gross, charges (gross less net), per strategy and direction. An empty result counts as 0.
- DB-S060 INTERPRETATION: the realised result of today is counted on two bases, ledger rows and trades by exit time; a third is in DB-S087.

### 4.4 Strategies

- DB-S049 FACT (L577-620): "trades" of a strategy = trades created today whose state does not begin with REJECTED. INTERPRETATION: failed and cancelled trades are counted here, unlike in the day's count since 14-Aug-2026 (DB-S042).
- DB-S052 FACT (L707-750): received signals per scanner from `webhook_audit`; orders of all kinds per strategy: created = all rows, sent = not PENDING, filled = COMPLETE, rejected = FAILED, cancelled = CANCELLED.
- DB-S053 INTERPRETATION: an order with the state REJECTED, which the engine's own queries name (`core/state_store.py` L1165), is in no bucket of its own; only FAILED counts as rejected.
- DB-S054 FACT (L753-801): per strategy trades, open, closed, wins, losses, results, best, worst and the margin of all trades of the day, which is the divisor of the return. INTERPRETATION: failed and cancelled trades are inside both numbers.

### 4.5 Signals and orders

- DB-S055 FACT (L808-940): lists hold at most 500 rows. The signal list gives each signal of a date with its trade, product (MIS and CO = intraday, CNC = delivery, else unknown), order times and a derived result; the order list gives the orders placed on the date.
- DB-S074 FACT, two scores (L2104-2177): "System Score" = the highest stored score of the signal; "Score Threshold" = the highest stored `eligible_score`. HISTORICAL: the names were fixed by Rama on 13-Aug-2026; before that the threshold was shown as the score.
- DB-S075 FACT: the docstring of DCR still calls the configured pass score the "System Score" (L118-147), against this naming.
- DB-S076 FACT, the cards of screen 04 (L2180-2220): counted over all stored signals of the date, not over the 500 rows of the list, with created, filled, stop, target and closed trades of these signals.
- DB-S078 FACT, screen 05 (L2304-2382): one row per entry order of the date, at most 500, with the system's prices; order value = planned entry price × ordered quantity; result Rejected, Cancelled, Expired, Partial Fill or Filled. HISTORICAL (comment, 12-Aug-2026): the order price was empty on all entry rows.
- DB-S079 FACT: (a) screen 05 calls MIS, CO and BO intraday and every other product delivery (an empty one stays empty), while the signal list knows an "unknown" (DB-S055); (b) the cards of screen 05 are counted from the list of at most 500 rows (L2385-2423), unlike those of screen 04; (c) "Total Orders" counts only filled orders, by a rule of Rama of 12-Aug-2026 (L2396-2402), while the percentages use all orders.
- DB-S080 FACT (L2426-2551): the execution details of an order are looked up in `order_execution_log` by the order's identifier (effect: DP-S039). Screen 06 shows the state of a trade in words of its own: PARTIAL = "Partial Exit", the exit reasons EOD, TIMEOUT and CIRCUIT_BREAKER = "Expired".
- DB-S081 UNKNOWN / NOT ESTABLISHED: whether PARTIAL means a part-filled entry or a part-closed position. `core/schema.sql` L152 lists the state without a meaning; the dashboard calls it "Partial Exit". Compare A11's records.

### 4.6 Positions, holdings, exposure

- DB-S056 FACT (L944-979): open trades with quantities, prices, levels, risk, margin and the highest innings number; the older holdings list gives the rows of `gtt_state`, the broker's side marked as unavailable.
- DB-S057 FACT, exposure (L986-1044, L1169-1197): value of an open trade = the stored position value, else filled quantity × entry price; totals per strategy, symbol and sector; largest single value; further figures for the capacity page (largest order, entries since a time, refused calls, stored signals).
- DB-S082 FACT: the dashboard has no live price. The function for the unrealised result exists (L2553-2575), but its price is always empty; last price, unrealised result and running value are given as unavailable with the reason (L2630-2637, L2773-2858).
- DB-S083 FACT, screen 06 (L2578-2644): trades dated by entry time, else by creation, at most 500, with their entry order; quantity planned and filled, distances to stop and target, expected ratio, capital in use = filled quantity × filled price.
- DB-S084 INTERPRETATION: the trades are joined with their entry orders. A trade with two entry rows would appear twice; other places of the same file avoid this on purpose (L1777-1779, L2002-2007). The same shape is in DB-S088 and DB-S103.
- DB-S085 FACT (L2647-2726): stop and target standing at the broker = trigger price and price of the newest exit orders that were not replaced; best and worst move of a trade from `trade_excursions`; the open set holds the open trades of all dates.
- DB-S086 FACT, cards of screen 06 (L2729-2858): open, long and short over the open set; capital in use over positions with a price, the others counted; realised result = net results with an exit today, without a test of the state; available = opening capital less capital in use.
- DB-S087 INTERPRETATION: (a) this is a third basis of the realised result of today; (b) "available" has two meanings, opening capital less margin (DB-S045) and less the full value of the positions (DB-S086); (c) exposure takes the stored position value first, which the capital figure refuses (comment L2738-2740).
- DB-S230 FACT, screen 06 and trades that never became a position: the reader takes every trade of the date without a test of its state (L2597-2600), and the function that names the state knows neither FAILED nor REJECTED nor CANCELLED (L2487-2509); without one of the known exit reasons such a trade gets the word "Closed". INTERPRETATION: a failed, rejected or cancelled trade of the day stands on screen 06 as "Closed" and in the count of that word (L2834-2837). The function of screen 07 has words of its own for them and gives the reason that they must not be folded into "Closed"; its comment says that screen 06 never shows these states (L2915-2926). No test of screen 06 uses such a trade (text search).
- DB-S103 FACT (L4157-4205): the holdings screen reads all open trades of all dates with their entry order, at most 500; the settings page reads the newest 40 settings copies. Screens 06 and 07 also read the stored source of a closure and the way of the exit (`closure_source`, `exit_mechanism`; L2591, L3091) and show them in the details and in the download of screen 07 as they stand (`positions.html` L378-379, `trade_explorer.html` L447-448, L637-638, `api/trading.py` L571).

### 4.7 Ranges, trade explorer, slippage and execution

- DB-S070 FACT, slippage (L1740-1812): rows of `trade_slippage_log` by trade date with the trade's own stored tolerance; no limit of rows.
- DB-S071 FACT, execution (L1815-1870): four stored times are named (receipt, screening, placing, filling); times of the risk step, the capital step and the exchange are said to be missing. The column `exchange_timestamp` is only read here; no program fills it with a value (DB-S193).
- DB-S072 FACT (L1874-1979): times of the screening steps from the stored JSON of the newest pass; signals per minute over a range.
- DB-S073 FACT (L1989-2101): closed trades of a range without a limit of rows, charges as stored or gross less net with a mark; trades created in a range at most 500; signal families per scanner and strategy.
- DB-S077 FACT (L2229-2301): one trade with its signal, orders and execution rows, the stored receipt text included (its content was not looked at); corrections per trade from `reconciliation_log`.
- DB-S088 FACT, screen 07 (L2861-3180): trades of a range dated by entry or creation, at most 2,000; return = net ÷ margin; R = net ÷ risk amount; "SL/TGT (Filled)" = exit price only when that reason closed the trade; planned ratio as stored; charges stored, else gross less net when a result exists.
- DB-S089 FACT: the comment at the limit says that the other range readers use the same limit (L2895-2897); the reader it names has none any more (DB-S073).
- DB-S090 FACT, slippage of an entry (L3002-3172): positive = worse than planned; from the execution log by the trade's identifier, else calculated and marked "derived".
- DB-S091 FACT (L3184-3289): cards and summary of screen 07 from the same rows: result counts, win rate over decided trades, average return and R with their number of rows, profit factor empty without a loss. A PARTIAL trade is a result of its own ("Partial Exit") and is not in the number of open trades (L3211).

### 4.8 Records of the system

- DB-S050 FACT, the settings copy (L627-641): the newest copy of today, else the newest of any date. INTERPRETATION: "the settings of today" can be an earlier day's copy; the date is handed on with it. The older event list (L644-652) gives the newest system events of any date.
- DB-S061 FACT (L1204-1256): newest heartbeat of each job of the day, with the state from the same row (CL-S097); newest pre-flight run of the date, whatever its phase, with its checks.
- DB-S062 FACT (L1259-1366): automatic repairs of the pre-flight; size, answer time and schema number of the database; the newest filled order (but see DB-S219); the newest 40 system events.
- DB-S219 FACT: the question for the newest filled order asks `orders` for a column `symbol` (L1332-1348); the table has none (`core/schema.sql` L315-368; the symbol stands on the trade). The error is caught and nothing is returned, every time. Screen 12 then prints that "no order has ever filled in this database" (`services/system_health.py` L387-402, L1097; `services.html` L182), whatever the table holds.
- DB-S220 FACT, the test of this field: the test database has filled orders and, like the real one, no column `symbol`; the test expects the empty answer (`test_screen12_system_health.py` L312-320). It accepts the state of DB-S219 as the right one.
- DB-S063 FACT (L1369-1379): from the Control Tower only the OPEN findings, newest 100; acknowledged ones are not shown.
- DB-S064 FACT, the older audit list (L1382-1454): six sources of the day, newest first, at most 500: system events (all INFO), corrections, received calls (WARN from code 400), day-end check, pre-flight, Control Tower findings with their own five words; a filter by the exact word.
- DB-S225 FACT: in this list only the word VERIFIED of the day-end check is INFO; every other word is CRITICAL (L1424-1425), also PENDING, which the writer uses as a third word (A03 H-06).
- DB-S065 INTERPRETATION: two vocabularies of severity stand in one list, so a filter for WARN leaves out the tower's HIGH and MEDIUM findings. The tower's rows of today exist only after its run at 17:05.
- DB-S066 FACT (L1457-1513): alerts from `telegram_alerts` (which no tracked program writes, DB-S160), slippage, execution and delay rows of the day.
- DB-S067 FACT (L1516-1567): figures per direction over the trades closed today, the newest 200 closed trades with their best and worst moves, innings totals over all dates; the newest 30 settings copies.
- DB-S068 FACT (L1570-1625): processor, memory and disk history from the metrics table, newest 60 points; the docstring says that processor and memory are the placeholder −1.0 and only the disk value is real. `ops/control_tower/size_logger.py` says that the disk value is the broken one (CT-S013). UNKNOWN / NOT ESTABLISHED which was right at run time; a dated measurement supports this docstring (DP-S118).
- DB-S069 FACT (L1628-1737): the day's closed trades (at most 200), stop and target hits, exposure by direction, profit factor, slippage by hour.
- DB-S092 FACT, screen 13 (L3292-3426): seven readers for a range, each with a limit (2,000 rows; settings copies 200, oldest first, plus the one before the range); an absent table gives an empty list. The kill switch is one present row, "NOT a history". INTERPRETATION: when a range holds more copies than the limit, the newest ones are left out first.
- DB-S093 FACT (L3429-3466): number, oldest and newest time of six tables for the retention panel. It says what the tables hold; no rule of removal is applied or shown.
- DB-S094 FACT: the rule "keep strategy, remove scanner", called project-wide in L3300-3302, is kept by the readers of screens 13 and 14; other readers still select the scanner (L817-868, L2229-2264, L3820-3824).
- DB-S095 FACT, screen 14 (L3469-3500): a row is taken when any of its times lies in the window; the service then sorts the events by their own times; at most 8,000 rows per table.
- DB-S096 FACT (L3493-3704, L3772-3783): signals, screening results, trades, orders, execution rows and corrections for these events; number and bounds of the five tables.
- DB-S097 FACT, screen 15 (L3706-3769): system events (at most 4,000) and heartbeats (at most 6,000). The docstring names three states of a heartbeat; SKIPPED is also written (CT-S039).

### 4.9 Live activity

- DB-S098 FACT, screen 18 (L3786-3828): one basis, the stored signals of today; at most 400 rows per reader. The comment says that "the screen states the cap"; the page does not (DP-S071).
- DB-S099 FACT (L3831-3862, L3946-4079): exits and opened positions of today (at most 400), counts for two days, per strategy and per minute.
- DB-S100 FACT, the six stages (L3865-3943): signals of today; less duplicates and expired = Validation; less risk rejections = Risk; less capital rejections = Capital; trades of these signals = Order; those with an entry time = Fill.
- DB-S101 INTERPRETATION: signals rejected for another reason (screening, gate, queue, placement) and signals that still wait are not subtracted, so they count as having passed Validation, Risk and Capital.
- DB-S102 FACT (L4087-4154): rejected signals by strategy and stored state, never by the free reason text; the newest run of `position_reconciliation` and its times.

## 5. Unknown and side findings

- DB-S214 FACT: `services/strategy_panel.py`, named by three comments (`services/__init__.py` L4, DBR L575, `api/strategies.py` L6), is not in the snapshot.
- DB-U001 UNKNOWN / NOT ESTABLISHED: whether the dashboard was installed and running, which version of its pages was served, which values its local settings file held, and what any page showed. See DP-S099 for the last written statement about a restart.

## 6. Points for the AUDIT

| ID | Point | Statements |
|---|---|---|
| DB-P003 | "No order has ever filled in this database" is printed because the question itself is wrong; the test expects it. | DB-S219, DB-S220 |
| DB-P004 | Values copied from the engine's settings by hand: market clock, defaults of the strategies. | DB-S016, DB-S023 |
| DB-P005 | An error answer of any kind with a JSON body counts as "trader alive". | DB-S021 |
| DB-P006 | The newest `.db` file of the folder is shown as the last database copy. | DB-S030 |
| DB-P007 | Log lines: only the last 2,000 of a day, unread part not counted, moving references, lines after midnight under the earlier date. | DB-S035, DB-S036 |
| DB-P008 | "Created" and "placed" entry orders are the same number; an order never placed is not counted. | DB-S041 |
| DB-P009 | Day selection by `date(ts)` in one place, by the stored date in the other. | DB-S046 |
| DB-P010 | Three bases of the realised result, two meanings of available capital, two of a position's value. | DB-S045, DB-S059, DB-S060, DB-S086, DB-S087 |
| DB-P011 | Failed and cancelled trades inside "trades" and inside the divisor of the return; REJECTED orders in no bucket. | DB-S049, DB-S053, DB-S054 |
| DB-P012 | Two ways from product to trade type; cards counted from a list of at most 500 rows. | DB-S055, DB-S079 |
| DB-P013 | Joins that can repeat a trade. | DB-S084, DB-S088, DB-S103 |
| DB-P014 | The settings of an earlier day under the name of today's copy. | DB-S050 |
| DB-P015 | Two severity vocabularies in one list. | DB-S064, DB-S065 |
| DB-P016 | The six live stages count signals that were rejected for other reasons as passed. | DB-S100, DB-S101 |
| DB-P017 | Comments that no longer hold: limit of the explorer, name of the score, missing file names, stated limit of the live list. | DB-S042, DB-S075, DB-S089, DB-S094, DB-S098, DB-S214 |
| DB-P018 | Two programs contradict each other about which value of the metrics table is broken. | DB-S068, CT-S013 |
| DB-P051 | A day-end check that still waits (PENDING) is shown as CRITICAL. | DB-S225 |
| DB-P053 | Screen 06 names failed, rejected and cancelled trades "Closed", screen 07 does not. | DB-S230 |
| DB-P052 | The address text of the databases: no coding of special characters, no test that the analytics file belongs to the main one, a silent failure to add it. | DB-S227 |
