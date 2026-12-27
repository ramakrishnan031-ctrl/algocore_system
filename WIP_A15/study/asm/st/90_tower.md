## 9. The Control Tower (group C, question 11)

### 9.1 What it reads and how it judges

- FACT: `ops/control_tower/` is a program of 13 files that collects the results of other monitors once a day, at a declared 17:05 on trading days. It measures only disk and sizes itself (CT-S001, CT-S032, CT-S036).

| Indicator | Source | Threshold | Shown as |
|---|---|---|---|
| Security | the status file of the security monitor (A17) | older than 15 minutes; its field `clean` | ok, warn, critical, unavailable |
| Scheduled jobs | heartbeats and end marks of today against REG's list | FAILED; no trace | ok, warn |
| Settings | the settings files, loaded and checked in the run | BLOCK, WARN of the settings checker (A02) | ok, warn, critical |
| Excursions | the newest run record, whatever its date | FAILED | ok, failed, not_run |
| Candles, excursions, day end | rows of today | 15:40, 15:50, 16:00, each plus 15 minutes | OK, OVERDUE, MISSING |
| Signals, orders, executions | rows of today | 15:30; before it nothing is judged | OK, MISSING |
| Disk, copies, logs | the file system | 85 % and 95 %; growth 500 MB and 300 MB | findings |
| Score and band | the open findings | weights 100, 50, 20, 5, 1; limits 50, 150, 300 | HEALTHY, WARNING, ATTENTION, CRITICAL |

- FACT: the table rests on CT-S004, CT-S006, CT-S016 to CT-S019, CT-S024 and CT-S025.
- INTERPRETATION from the weights: one HIGH finding alone still gives HEALTHY, one CRITICAL finding alone gives WARNING (CT-S048).
- INTERPRETATION: a trading day without a signal, an order or a fill gives HIGH findings, although it can be a normal day (CT-S026).

### 9.2 The life of a finding

- FACT: a finding is known by category, name and reason. Found again, it is refreshed; not found again, it is closed by itself, but only when its check ran. A person can acknowledge it by the command line; it then leaves the score and is not sent (CT-S002, CT-S008, CT-S009, CT-S012, CT-S027).
- INTERPRETATION: several reasons hold a live figure, for example the used disk in per cent. Such a finding becomes a new one when its figure changes; the acknowledgement is lost and the message is sent again (CT-S011, CT-S022, CT-S028). The other way round, an acknowledged finding stays silent when its severity rises (CT-S010).

### 9.3 Where the results go

- FACT: five tables, one Telegram message for new HIGH and all CRITICAL findings, and one page as HTML and CSV (CT-S021, CT-S027 to CT-S030). The dashboard reads the open findings only. The band, the score, the stages and the run rows have no reader outside the tower's own page and message (CT-S042).
- FACT: no program removes the pages or the rows (CT-S041).
