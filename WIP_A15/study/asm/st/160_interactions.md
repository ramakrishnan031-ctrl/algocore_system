## 16. Boundaries and interactions with other topics

| Topic | What stays with it | A15's side |
|---|---|---|
| A01 | start, stop, the state of the threads | the log set-up; the health server and its answers; the check of the composition |
| A02 | settings, loader, checker, the list of expected parts | readers of settings; the dashboard's own settings file with copied values |
| A03 | databases, schema, retention, copies | how A15's programs open and ask them; the tables that A15 writes |
| A04, A05 | broker, token, feed, candles | the token part of `/health`; two scripts with a broker client; readers of candles |
| A06, A07, A08 | receipt, states, scores, zones | counts, classes of states and columns that show them; the evidence recorder |
| A09, A10, A11, A12 | capital, limits, orders, exits, day end, reconciliation | figures that repeat or recalculate them in reports and pages; the excursion run |
| A13 | the kill switch | readers of its row; the evening script that can set a soft kill |
| A14 | making and sending of alerts, the alert log record | the callers in A15; the two programs that read the record (TE-05) |
| A16 | times, registry, heartbeats, markers | what A15's jobs do and leave; the tower's reading of these signs |
| A17 | installation, units, security controls | the watchman's and the dashboard's unit; the evening comparison with the commit |
| A18, A19 (not opened) | V3 and shadow parts; tests | one function for a recorder of A18; 49 test files read for their intent |
| A20 | the checks before the market | the answers of `/health` and `/metrics`; the dashboard's reading of the pre-flight's tables |

- FACT: the table is the short form of PI-S009. No line of the closed records gives A15 the calculation, the decision or the stored record behind a value that A15 shows (PI-S010).
- FACT, two pieces of information for later topics: the 49 test files of the dashboard are in no declared run and use tables of their own making (DP-S127, DP-S128; for A19); the only production caller of `core/daily_stats.py` is a recorder of A18 (CL-S051).
