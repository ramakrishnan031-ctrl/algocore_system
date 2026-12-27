
## 5. The log files of the trading program (group B, questions 5 and 7 to 9)

### 5.1 From the call to the file

- FACT: `core/logger.py` sets up the log once, by `setup_logging`, called by the trading program at its start; no setting changes it (CL-S002, CL-S009). Four files are opened for the day:

| File in `logs/` | Form | What it takes | Who opens it (text search) |
|---|---|---|---|
| `system_<date>.log` | JSON lines | INFO and above from every logger | watchman, log review, System Manager, dashboard, pre-flight |
| `trades_<date>.log` | JSON lines | every record that carries a signal, trade or order number | dashboard (screen 15) |
| `reconciler_<date>.log` | JSON lines | the loggers of the reconciler and the order monitor | dashboard (screen 15) |
| `debug_<date>.log` | plain text | everything from DEBUG up | no page; the dashboard's address `/api/logs`, which no page asks for, can open any file of the folder |

- FACT, the way of a record: a queue in memory for 10,000 records and one listener thread stand before the four files. WARNING and above also go to the standard output at once (CL-S003). A JSON line holds the India time, level, logger, message, the identifiers when the caller gives them, and every other field; a plain line holds no identifier (CL-S005, CL-S007). An encoder turns values that JSON does not know into text, so that a strange value does not cost the line (CL-S006).
- FACT: the file has no size limit, no rotation and no deletion of its own. The date in the name is the date of the start (CL-S004).
- FACT: programs that run beside the trading program (the scheduled jobs) do not call this set-up. Many of them ask for a logger only; by the rules of the library their INFO lines then go nowhere and their warnings appear without a time or a level (CL-S009, CL-S094; the single scripts: section 12 and the SP file).

### 5.2 Where a record can be lost

- INTERPRETATION from the library's rules: when the queue is full, the record is written to none of the four files; a text on the error output is the only trace. The same holds for a record whose writing fails. Nothing counts such losses (CL-S012, CL-S091, CL-S092).
- FACT: `shutdown_logging`, which empties the queue, has no caller in the production code (CL-S009). Whether records that still stood in the queue at the end of the program were written is UNKNOWN / NOT ESTABLISHED (CL-U001).

### 5.3 How long the files stay

- FACT: `core/logger.py` removes nothing. Three declarations of other topics and one job of A15 act on the folder: a job of A16 (30 days), a job of A03 (the newest seven dates of each family), the machine's log rotation (A17, if installed) and the disk monitor (from 86 % disk use, files older than two days) (CL-S080).
- INTERPRETATION: with the job of A03 running each day, the four files exist for the last seven dates on which they were written, not for the 30 days that several texts name (CL-S081).

## 6. Evidence contract, effect telemetry, daily statistics (group B, question 6; group C)

### 6.1 The forward evidence contract

- FACT: `core/evidence_contract.py`, dated 10-Sep-2026 and so one day older than the baseline, writes one record for each decision on a signal: accepted (P1), refused (P2), screened (P3). It observes only: no error may reach the signal's way (CL-S020, CL-S021, CL-S027).
- FACT, form: nine required fields, for P1 to P3 also symbol and strategy, and 20 fields of context. Which of them apply is decided by the place and, for P3, by the class of the result. A record is COMPLETE, PARTIAL (optional context is missing) or FAILED (a required field is missing or holds a placeholder) (CL-S021, CL-S022, CL-S101).
- FACT, provenance: each record carries a contract version, an "epoch" that only a human decision may raise, the hashes of the settings files, and one hash over the program files of ten folders and `main.py`. The folders `data`, `utils`, `v3_chain`, `regime` and `scripts` are left out by a comment's reason, while the trading program imports from some of them (CL-S021, CL-S024).
- FACT, writing: one JSON line for each capture is added to `data_store/evidence/signal_evidence_<ARM>_<date>.jsonl` and forced to disk, under one lock, in the thread that handles the signal. A failure is counted for the day, written to a ledger of failures beside it, logged, and reported by one CRITICAL message for the day (CL-S025 to CL-S028).
- FACT, life and readers: a job of A03 is declared to copy the files each night to a folder on the same disk; no declared job deletes them. No production program reads the rows for a report, a page or a decision (CL-S031, CL-S082).
- FACT: `core/evidence_artefact_manifest.txt`, called "the frozen list" by the contract, holds 110 paths, the same 110 files as the hash covers at the baseline. No program opens it (CL-S060, CL-S061).
- UNKNOWN / NOT ESTABLISHED: whether a single evidence file was ever written (CL-U010).

### 6.2 The effect telemetry

- FACT: `core/effect_telemetry.py` counts in memory how often the parts of the trading program acted. At the end of a start it compares the parts that were built with `config/expected_managers.yaml`; on a contradiction a live start logs CRITICAL, sends a CRITICAL message and goes on. At an orderly end of the program it writes the counts and the contradictions as lines of the system log (CL-S041 to CL-S044).
- FACT: no program reads these lines, and a day without an orderly end has none (CL-S045).

### 6.3 The daily statistics

- FACT: `core/daily_stats.py` is one function (previous close, mean volume, ATR, RSI of a symbol). Its only production caller is a job of A18; no report or page of A15 shows its values (CL-S050, CL-S051).
