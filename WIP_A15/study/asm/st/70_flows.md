## 7. Who writes, who reads, what is lost and what stays (group B, questions 7 to 9)

### 7.1 Writers and readers of the same record

| Record | Written by | Read by A15 | Do they agree? |
|---|---|---|---|
| system log | trading program | watchman, log review, System Manager, dashboard | field names agree (DB-S034). The watchman and the log review look for the words WARNING, ERROR, CRITICAL anywhere in the line, not at the field `level`, so an INFO line that quotes such a word is taken (SP-S014, SP-S041) |
| alert log record (A14 TE-05) | the notifier (A14) | the same two programs | both take every line in which one of the three words stands, so an INFO line about a delivered alert is read as a bad line (SP-S014, SP-S041; the record itself is A14's) |
| states of a signal | A06, A07 | the reports by one table of rules, the dashboard by another | the two differ: a state that begins with `GATE_` is "other" for the reports, accepted for the dashboard's counts and a rejection in its trade logs (RP-S021, DB-S051, DB-S169) |
| states of a trade | A10, A11, A12 | reports, journal, health endpoint, dashboard | some count CLOSED only, others also CLOSED_MANUAL (SP-S092, SP-S151, SP-S161, DB-S038) |
| cause of a closure | A10, A12 | dashboard shows it; the trade review works out a kind of its own | the review does not read the stored cause (RP-S052, RP-S087; DB-S103) |
| heartbeats and end marks | the jobs, by A16's helper | tower, System Manager, dashboard | three sets of rules: the tower takes any trace of the day except FAILED as seen; the System Manager looks for FAILED only; the dashboard calls a missing one PENDING (CT-S017, CT-S046; SP-S175; DB-S111) |
| order numbers | A10 (broker's number), A11 (internal number) | orders page | the page joins the two by different numbers and finds nothing (DP-S039) |
| severity | the severity of the project's error classes, the five words of the tower, other words in A14, the security monitor (A17) and the settings checker (A02) | tower, dashboard | the tower translates; the dashboard knows six other words, so HIGH, MEDIUM and LOW stay without a colour (CT-S003, DB-S065, DB-S158) |
| time | mostly India time with `+05:30`; some without a zone | all | filters with SQLite's `DATE()` take the UTC date, others the stored text; four programs take the machine's own date (CL-S096, SP-S195, RP-S086, DB-S046, SP-S093, SP-S142, SP-S152) |
| score and threshold | A07 | reports, journal, dashboard | with several rows for one signal the review and the dashboard take the highest, the journal the last one read (RP-S053, SP-S152, DB-S074) |

### 7.2 Records that are missing, doubled, misleading, cut or unread (question 8)

This is a list of what the text shows, not of findings; the AUDIT decides what each point means.

- **Dropped:** log records at a full queue or a failed write (CL-S012); INFO lines of scripts without a set-up of the log (CL-S094); evidence records of the class FAILED are written, a failed write leaves a line in a second file (CL-S027).
- **Doubled:** a failed evidence write can be counted twice (CL-S032); a trade with two entry orders can stand twice on some screens (DB-S084); two alert files for one incident of the liveness probe (SP-S192).
- **Overwritten:** every file of a day has a fixed name, so a second run replaces the workbook, the list, the tower's page and the System Manager's report (RP-S076, SP-S142, CT-S030, SP-S183).
- **Cut without a sign:** the first or last 500 lines for the model programs (SP-S016, SP-S042); 2,000 lines of a log file on screen 15 (DB-S036, DP-S094); lists of 400, 500 or 2,000 rows on several screens (DB-S201, DP-S096).
- **Misleading by a word:** a list of alerts with the fixed word SENT that no alert record supports (RP-S075); "Clean day" without a log file (SP-S200); CLEAN without a comparison (SP-S201); failed and cancelled trades with the word "Closed" on screen 06 (DB-S230); an added or removed setting described as "not a configuration value change" (DP-S089).
- **Not readable for the reader:** not-a-number values in the evidence records, for strict JSON readers (CL-S033); queries that name a column which does not exist, so the value is always empty (SP-S055, SP-S154, DB-S219).
- **Never read:** the counts of the effect telemetry (CL-S045), the evidence records (CL-S031), the trade journal (SP-S153), the list of screened symbols (SP-S145), four of the tower's five tables (CT-S042), `/metrics/prometheus` (SP-S094).
- UNKNOWN / NOT ESTABLISHED: how often any of this happened (CL-U001 and the other U statements).

### 7.3 What stays, and what cannot be established from the repository (question 9)

| Output | Declared removal | Stays by the text |
|---|---|---|
| four daily log files, trade review workbook | newest seven dates of each family (A03); earlier at 86 % disk use (A15) | seven dates |
| other `*.log` files of the jobs | 30 days without a change (A16) | as long as a job writes into them |
| metrics, webhook receipts, screening rows, candles | 90 days (A03) | 90 days |
| corrections; ledger | 180; 365 days (A03) | the same |
| evidence records | none; copied each night to the same disk (A03) | without limit |
| tower's pages and rows, journal, lists, notes, reviews, System Manager's reports | none named | without limit |

- FACT: the table rests on CL-S080 to CL-S083 and CT-S041. No job copies the log files (CL-S083).
- FACT: the dashboard shows the number and age of the rows of six tables, but no rule of removal (DB-S093); its note that the report folder has no limit is out of date in the text (DB-S117).
- UNKNOWN / NOT ESTABLISHED: whether the removing jobs ran, and what any file or table held.
