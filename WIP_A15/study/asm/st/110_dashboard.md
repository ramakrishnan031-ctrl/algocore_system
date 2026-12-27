## 11. The dashboard (group D, questions 14 to 17)

### 11.1 Inventory (question 14)

- FACT: a web program of its own beside the trading program, with its own environment, unit file and settings. By its texts it only reads: the databases opened for reading only, no import from the trading program, no broker library, and only the machine's own address (DB-S001 to S005, S012, S104).
- FACT: 75 addresses (70 under `/api/`, 2 for pages, 3 for the login), 22 services, six readers and 33 page files (DB-S221; DP-S098). The complete list of addresses, with file, line, building function and the pages that ask, is section 1 of the routes file; the list of pages with what each asks for and offers is section 1 of the pages file.

| Screen | Page | Subject | | Screen | Page | Subject |
|---|---|---|---|---|---|---|
| 01 | `login.html` | login | | 12 | `services.html` | system health |
| 02 | `dashboard.html` | overview | | 13 | `audit.html` | audit |
| 03 | `strategies.html` | strategies | | 14 | `trade_logs.html` | trade logs |
| 04 | `signals.html` | signals | | 15 | `logs.html` | system logs |
| 05 | `orders.html` | orders | | 16 | `config.html` | settings |
| 06 | `positions.html` | positions | | 17 | `controls.html` | controls |
| 07 | `trade_explorer.html` | trades of a range | | 18 | `live_activity.html` | live activity |
| 08 | `capital_risk.html` | capital and risk | | 19 | `strategy_ranking.html` | ranking |
| 09 | `pnl_analytics.html` | results | | 20 | `strategy_health.html` | health of strategies |
| 10 | `slippage.html` | slippage | | 21 | `scanner_attribution.html` | scanners |
| 11 | `execution.html` | execution | | 22 | `holdings.html` | holdings |

- FACT: nine older pages have no menu entry; five of them open only when the address is typed, among them the only list of the report workbooks (DP-S018, S098). 19 of the 70 `/api/` addresses are asked for by no page; one page asks for an address that does not exist (DB-S222, S223).

### 11.2 From the source to the displayed value (question 15)

- FACT, sources: the two databases, the log files, the settings files and the stored settings copy, the machine's own commands and files, the engine's `/health`, and the control address (DB-S018, S020, S022, S029, S034, S037).
- FACT, refresh: each page asks again every 5 seconds from 09:15 to 15:30, Monday to Friday, otherwise every 60 seconds. Nothing is stored between two requests, and every answer tells the browser not to keep it (DB-S007, S136; DP-S003).
- FACT, fallbacks: settings come from the newest stored copy, whatever its date, then from the file; the control page shows the setting where no running value exists; a gap is mostly named with its reason (DB-S050, S143, S191, S213). The table of clock, base and fallback of every service is section 10 of the routes file.
- FACT, transformations that change what a number says: groups of states and families of signals (DB-S038, S051); shares with different divisors (DB-S054, S120, S180); lists cut at a number of rows (DB-S079, S201; DP-S096); periods whose label and length differ, such as eight dates called seven days (DB-S137, S183, S209; DP-S063).

| Displayed value that the text shows as different from its label | Evidence |
|---|---|
| "No order has ever filled in this database" (screen 12): the question names a column that does not exist | DB-S219, S220 |
| "Signal Queue ... trader down" (capacity): the field is not in the answer | DB-S228 |
| "Minimum Eligible Score" (screen 17): taken from a chain that does not decide | DB-S145 |
| "Delivery Trading ON" (screen 17): without a look at the switch that decides at the broker adapter | DB-S229 |
| "Control History", "Last Control Change" (screen 17): the newest records of any kind | DB-S146, S149 |
| "No configuration change detected", "No broker-cost snapshot available" (screen 17): the page looks for names that the answer does not have | DP-S082, S083 |
| "TODAY'S SNAPSHOT" (screen 16): also for an older copy; slippage limits shown as in force that belong to another mode | DP-S080, DB-S191 |
| "Closed" (screen 06): also for failed, rejected and cancelled trades | DB-S230 |
| "Highest Drawdown %" (screens 06, 07): the worst price move of a trade | DP-S152 |
| a negative return printed as "—" (screen 03) | DP-S027 |
| execution details of an order (screen 05): joined by two different numbers, so empty | DP-S039 |
| "Started At" (screen 12): cut from a text of another shape | DP-S087 |

- FACT: this table is a selection; every point stands in the evidence files with its lines, and the AUDIT compares each with the intent.

### 11.3 What a person can do (question 16)

| Kind | What exists | Evidence |
|---|---|---|
| view | all pages, for a logged-in person | DP file, section 1 |
| ask for | a date, a period, filters, a detail; some controls have no effect | DP-S028, S033, S035, S042, S091 |
| export | 16 addresses make a workbook, one for each of 16 screens; one more sends a stored report while a switch is on (off in the settings). Three screens have a closed button without an address, screen 05 a button to an address that does not exist | DB-S108, S116, S221; DP-S038 |
| trigger | five control actions on screen 17: pause entries, resume entries, stop trading, switch a strategy, change limits. No program of the snapshot receives them, and without an answer the page says that nothing was applied | DB-S109; DP-S081 |
| close a position, "Sync Now" | buttons that are closed; the first only estimates a result | DP-S045, S048 |
| acknowledge | nothing; findings of the tower are acknowledged by its command line only | CT-S008; DB-S063 |
| change a setting | nothing in the files or the database: the dashboard writes its session key and login settings only | DB-S012 |

- FACT: one part of the package's texts still says that no way to write exists, another says that the read-only reading was replaced by Rama's words of 17-Aug-2026 (DB-S109, S140; DP-S045).

### 11.4 Access protection: names and places only (question 17)

- FACT, entry points: DAP `_enforce_login` before every request, with two named exceptions; the decorator `login_required` at the addresses; `/login` and `/logout` in DAU (DB-S006, S010, S221).
- FACT, mechanisms by name: password against a stored hash, second factor, treatment of failed logins, session settings and session key, bind to the machine's own address, a login for local development behind named conditions (DB-S006, S010, S017; DP-S009).
- FACT: the unit file's description names Tailscale. This is a statement of the repository, not proof of an installation or of a restriction (DB-S003).
- Nothing is said here about the strength of any of these mechanisms (section 1.9).
