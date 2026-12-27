## 10. Old, missing, conflicting and failed values (group C, questions 12 and 13)

### 10.1 What each part does with them

| Part | Old | Missing | Failed | Evidence |
|---|---|---|---|---|
| Trade review | no test | placeholder, empty cell, or a substitute without a mark | the run ends; heartbeat FAILED | RP-S051, S072, S074, S085, S078 |
| Control Tower | security file after 15 minutes; stages after a deadline; the excursion record never | "unavailable", MISSING; a security file without a time gives no word about age | the check's column stays empty; the run stays OK | CT-S016, S020, S024, S045, S049 |
| Health endpoint | not applicable | a missing kill row reads INACTIVE | `/health` says degraded; `/metrics` gives 0 and code 200 | SP-S091, S092 |
| System Manager | no test for most inputs | often "in order": no capital, no heartbeat, no log | a check that breaks gives a warning | SP-S171, S172, S175, S182 |
| Check of the candles | – | counts as no difference | the same | SP-S201 |
| Metrics job | – | a day without a value is stored as 0 | −1 in the sample | SP-S131, S132 |
| Dashboard, services | mark of the source, date of the copy or of the run, seldom a judgement of the age | mostly named as a gap with a reason | an empty list or an error answer | DB-S050, S147, S153, S191, S206, S213 |
| Dashboard, pages | old numbers stay after a failed refresh | an empty amount becomes ₹0.00 on many pages | the reason is shown on three pages only | DP-S004, S012, S056 |

### 10.2 Green beside a failed or unknown check (question 12)

- INTERPRETATION, Control Tower: when every check fails and nothing is open from before, the run says OK, the band HEALTHY and the heartbeat SUCCESS (CT-S050).
- INTERPRETATION, check of the candles: with the committed schema it compares nothing and says CLEAN (SP-S072, SP-S201).
- FACT, System Manager: a day with warnings is sent under the title "clean" with the severity INFO; heartbeats that are missing are not named (SP-S175, SP-S183, SP-S185).
- FACT, health endpoint: the live feed is always reported as in order (SP-S090); `/metrics` says INACTIVE for a kill switch that it could not read (SP-S092).
- FACT, trade review: the word PASS stands beside a check that is always pending; its banner is amber then (RP-S059, RP-S069).
- FACT and INTERPRETATION, dashboard: "Live data connected" is fixed text on four pages (DP-S057); "Trading Status: ACTIVE" on screen 18 follows the clock and the kill switch only (DB-S203); any error answer with a JSON body counts as "trader alive" (DB-S021); "no critical alerts today" comes from a table that nothing fills (DP-S071, DB-S160). The red of a failed pipeline stage can never appear (DB-S172).
- The other way round, alarming without a failure: the overall state of screen 12 reads "warning" between two rounds of the security watcher (DB-S159); every strategy without a signal reads red from 09:15 and on a weekday holiday (DB-S138, DB-S180); a trading day without a signal or an order gives a HIGH finding (CT-S026); a limit that is just full reads "BREACH" (DB-S177).
- FACT, conflict between two sources: two programs of A15 contradict each other about which value of the metrics table is broken (DB-S068, CT-S013); a dated measurement supports the dashboard's text (HISTORICAL, DP-S118).

### 10.3 What a sign rests on (question 13)

| Sign | Rests on | Evidence |
|---|---|---|
| jobs, tower | an event record of today, or the time of an end mark whatever exit code stands in it | CT-S017, S046, S051 |
| stages of the day, tower | rows of today; for the candles the time of an end mark | CT-S025 |
| security, tower | a last known state with a time | CT-S016, S045 |
| settings, tower and screen 16 | the files, or the newest stored copy; not what the running program holds | CT-S018, DB-S050, S191 |
| trading program alive, liveness probe | the service manager's word | SP-S105 |
| trading program alive, dashboard | an answer in the moment of the request | DB-S020 |
| ways of the alerts, canary | an accepted sign-in, an answered question | SP-S115 |
| units, dashboard | the service manager's word | DB-S153 |
| kill switch, all readers | the stored row, not the memory of the program | SP-S091, DB-S039, DP-S111 |
| controls, screen 17 | the running program if it answered; in the snapshot nothing does, so the settings | DB-S143, S144, DP-S081 |
| holdings, screen 22 | the newest stored comparison, whatever its date | DB-S204, S206, DP-S049 |
| alert list of the trade review | the trades; no alert record | RP-S075 |
