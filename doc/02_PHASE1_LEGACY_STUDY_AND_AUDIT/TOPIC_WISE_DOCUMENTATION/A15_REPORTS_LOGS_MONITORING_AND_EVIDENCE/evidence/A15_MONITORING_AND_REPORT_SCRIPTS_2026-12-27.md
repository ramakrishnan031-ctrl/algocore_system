# A15 evidence: the 17 scripts for monitoring, model reviews and day-end records

**Status:** APPROVED — evidence for the A15 STUDY, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4); passed, with the STUDY, by ChatGPT's step-5 review (27-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A15 opening commit was verified (D-76). Approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78): status marked APPROVED; content unchanged.
**Purpose and scope:** The 17 files of `scripts/` that Appendix A of the index gives to A15 (question groups E and F of the A15 opening direction, and the parts of A, B and C that they answer): the programs that hand data to a language model, the health endpoint and the probes, the metrics and disk jobs, the day-end records, and the System Manager. For each: what starts it, what it reads, what it calculates, what it writes, whom it tells and which trace a run leaves. Texts for the model, model answers and log lines are not reproduced; they are named by place only. Nothing is judged here; the AUDIT compares it with the intended behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf3`), read on 26 and 27-Dec-2026 as text only. No file of the legacy system was run, imported, tested or installed, and no broker, machine, database service, dashboard, messaging, mail, model or other service was contacted.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); the other A15 evidence files; the Decision Register, D-07, D-12, D-21 and D-76; the Master System Investigation Index, entry A15.

## 0. Conventions

- Labels, statement prefixes, placeholders and the rules of the tools underneath are those of `A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` (CL), sections 0 and 8. All lines are at `970aabf3`.
- Short names: AGY `scripts/agy_runner.py`; WMN `scripts/gemini_watchman.py`; GLR `scripts/gemini_log_review.py`; GPB `scripts/gemini_premarket_brief.py`; GTC `scripts/gemini_trade_coach.py`; GDI `scripts/gemini_data_integrity_check.py`; GWP `scripts/gemini_weekly_patterns.py`; HCS `scripts/healthcheck_server.py`; LVP `scripts/liveness_probe.py`; CAN `scripts/monitoring_canary.py`; CVS `scripts/check_vm_state.py`; CMB `scripts/capture_metrics_baseline.py`; DSK `scripts/disk_monitor.py`; SCV `scripts/generate_screened_stocks_csv.py`; TRJ `scripts/trade_journal.py`; RXC `scripts/reconstruct_excursions.py`; SYM `scripts/system_manager.py`. All 17 were read in full (6,388 lines).
- "The model tool" is the command-line program that AGY starts; "the model" is what answers behind it. "Heartbeat" is a row of `cron_heartbeat`, written through `utils/cron_heartbeat.py` (A16). "Monitored" is the mark in REG that lets the Cron Officer (A16) expect such a row. "The primary account's label" is an account identifier and is not reproduced.

## 1. The 17 scripts at a glance

| Script | Declared start (CRON, REG) | Reads | Writes | Tells a person | Trace of a run |
|---|---|---|---|---|---|
| AGY | none; used by the six programs below | the data handed over | nothing | nobody | none |
| WMN | unit `trading-watchman` (CL-S070) | the running system log | `reports/watchman/`, `reports/flow_trace/` | Telegram ERROR for certain words in an answer | journal of the unit |
| GLR | 16:20 Mon-Fri, monitored | system log, watchman notes | `reports/log_review/` | Telegram INFO; on failure WARN and an alert file | heartbeat only after a model answer |
| GPB | 08:55 Mon-Fri, monitored | trading database, yesterday's review | `reports/briefing/` | Telegram INFO | heartbeat |
| GTC | 16:40 Mon-Fri, monitored | both databases | `reports/coach/` | Telegram INFO | heartbeat |
| GDI | 17:00 Mon-Fri, monitored | both databases, the broker's candles | `reports/integrity/` | Telegram WARNING on a difference | heartbeat |
| GWP | 18:00 Sunday, monitored | the notes of WMN and GLR | `reports/weekly_patterns/` | Telegram INFO | heartbeat |
| HCS | inside the trading program (MAIN L4074-4082) | trading database, token file, counters of MAIN | nothing | nobody; answers requests | log lines |
| LVP | every 5 min 09:00-15:55 Mon-Fri, not monitored | state of the unit, kill switch | a state file | Telegram CRITICAL, else an alert file | output in the cron log |
| CAN | 08:20 daily, monitored | settings, mail server, Telegram, units, alert files | a state file | Telegram WARNING, else an alert file | heartbeat with a state |
| CVS | none; by hand | trading database | only with two flags | the screen | none |
| CMB | every 5 min 09:00-15:55 and 16:16 Mon-Fri, not monitored | itself, file sizes, disk | `system_metrics`, `system_metrics_daily` | Telegram WARNING on a drift | end mark, heartbeat under another name |
| DSK | hourly, not monitored | disk use | removes files from 86 % | Telegram WARNING or CRITICAL | end mark |
| SCV | 16:01 Mon-Fri, monitored | trading database | `reports/daily_review/screened_stocks_<date>.csv` | through A14's job alert | heartbeat with a state |
| TRJ | 16:10 Mon-Fri, monitored | trading database | table `trade_journal` | through A14's job alert | heartbeat |
| RXC | 15:50 Mon-Fri, monitored | trades, candles, the broker's candles | `trade_excursions`, candles, a run record | an alert file on failure | heartbeat, run record, end mark |
| SYM | 18:45 Mon-Fri, monitored, critical | databases, log, settings, files, git, units | `reports/system_manager/<date>.txt`, perhaps a soft kill | Telegram and an e-mail file, always | heartbeat |
- SP-S186 FACT: "by a declared job" means a line in CRON that is generated from REG (A16). Each line of the table was read in both files. All of these jobs write their output to a `logs/cron-….log` or `logs/….log` file of their own by the CRON line.
- SP-S194 FACT, how the programs of A15 open the trading database (text search over all of them). Through the store, which applies the schema text at each opening (A03 D-05): DRP, DTR, TRJ, RXC, SYM. Through `core/db_connect.py` `connect`, which can write and adds or creates the analytics file beside it (A03 Y-03): the Control Tower, CMB, GTC, GDI, LVP. Through the plain library call, which can write: CVS, GPB. For reading only: SCV (`connect_readonly`) and the dashboard (DB-S037). HCS uses the store of the trading program.
- SP-S195 FACT, choosing the rows of a day: HCS (L81, L158-186, L237, L277-286), GPB (L148), GTC (L83, L102), GDI (L90, L105), TRJ (L51, L72, L83) and CMB (L183) filter with SQLite's `DATE(...)` on the stored time. INTERPRETATION by CL-S096: a row stamped before 05:30 India time counts for the day before; rows of market hours are not affected.
- SP-S197 FACT, a run on another database: CMB, GPB, GTC, GDI and TRJ accept `--db`, but their heartbeat goes to the usual database all the same (CMB L326; GPB L281; GTC L279; GDI L365; TRJ L169); SYM (L1343-1347), both programs of the tower and both reports hand the given path on. The approved A03 record has this as D-09, with the open question A03-10.
- SP-S198 FACT, settings that cannot be loaded: LVP goes on with the folder `data_store/` (L291-296); CAN writes an error line and ends with 1, its heartbeat is then FAILED with the functional state UNKNOWN (L312-317, L338-349); SYM writes and prints the error and ends with 1, without a heartbeat (L1316-1322). The approved A02 record names these three places and the tower's (CT-S018) in its AUDIT, section 5.5.

## 2. The programs that hand data to a language model (question group E)

### 2.1 The common runner (AGY)

- SP-S030 FACT: one module starts the model tool for all six programs (L1-11). It loads the project's environment file when it is imported (L22-23; type and place only).
- SP-S031 FACT, choice of the model (L27-43): two lists that are tried from the first to the last name, one with three models of two makers, one with four; a list of two forbidden names, none of which stands in either list, so the test at L161-163 never applies. The morning brief has a list of its own with three names and does not use the common way or the forbidden list (L225-239).
- SP-S032 FACT, finding the tool (L59-80): the path in the environment variable `GEMINI_BIN`, otherwise the name on the search path, otherwise three fixed places; otherwise an error. The search stands before the guarded part of the call (L98, L109). INTERPRETATION: when the tool is missing, this error leaves the runner and ends the calling program.
- SP-S033 FACT, the call (L90-147): the instruction goes as an argument, the data through the standard input, with a time limit for each model. The flag that skips the tool's permission questions is on by default, and no caller switches it off. The tool gets the whole environment of the calling program (L116), with what the environment file holds. A bad end of the tool (a warning with the first 200 characters of its error text), an empty answer, a time limit or another error gives no answer and one line in the log (L122-147). Then the next model is tried after a pause of one second; after the last one an error line names all that were tried (L160-180).
- SP-S034 FACT, the test for a used-up quota (L45-56, L83-87, L128-130): when the answer contains one of ten phrases, among them `429` and `rate limit`, it is thrown away and the next model is tried. INTERPRETATION: a proper answer that quotes such a phrase or number, for example from a log line, is thrown away too.
- SP-S035 FACT, time limits for each model (L183-245): watchman 60 seconds and log review 120 with the list of four; coach 180, data check 240 and weekly review 300 with the list of three; morning brief 120. Three further functions (`run_ceo_summary`, `run_auditor`, `run_metrics`) have no caller in the snapshot (text search).

### 2.2 The watchman (WMN)

- SP-S010 FACT: the program of the unit `trading-watchman` (L1-23; CL-S070). It reads the running log and hands lines to the model during market hours.
- SP-S011 FACT: two fixed instruction texts stand in the file, one for a group of lines (L55-74), one for the end of the day (L76-90). Not reproduced.
- SP-S012 FACT, the window: 09:15 to 16:30 India time (L45-46, L119-121; `core/market_windows.py` L263-266: both ends included, no test for a holiday). Started outside it, the program ends at once with 0 (L273-275); the loop ends when the window ends (L291-294).
- SP-S013 FACT, the source (L124-134): `system_<date>.log`, otherwise two other names, otherwise the first file in `logs/` whose name holds the date. It begins at the present end of the file, so lines written before the start are not read (L284-286); a file that appears later is read from its beginning. It looks every 10 seconds (L341) and begins again at the start when the file has become smaller (L145-146).
- SP-S014 FACT, the choice of lines: into the group goes every line that contains WARNING, ERROR or CRITICAL anywhere (L48, L151), so also an INFO line whose text holds such a word; into the flow trace every line with one of eight words such as SIGNAL, ORDER or CAPITAL (L51-53).
- SP-S015 FACT, the flow trace: these lines are written as they are into `reports/flow_trace/trace_<date>.md`, without the model (L186-198, L304-305). At the end the whole file goes to the model in one call, with no limit of its size, and the answer or a fixed sentence is added (L201-233, L355).
- SP-S016 FACT, the groups: sent when 300 seconds have passed with at least one line, or when 20 lines wait (L307-311); at most the last 500 lines are sent, while the number written down is that of all (L314-315). The answer is added to `reports/watchman/watchman_<date>.md`, whose head says "Retention: 30 days" (L169-183). Without an answer a warning is logged and the group is dropped (L335-339).
- SP-S017 FACT, the alert (L236-259): when the answer holds one of seven words or phrases (such as `CRITICAL`, `kill switch`, `data loss`) and nowhere the phrase `all clear`, a Telegram message of the severity ERROR goes out with the first 400 characters of the answer. A failed send leaves a DEBUG line only (L258-259); without settings for Telegram nothing is logged here (L249-250). INTERPRETATION: an answer that names a problem and also holds the phrase `all clear` sends nothing; and what goes out is text of the model, which can repeat content of the log.
- SP-S023 FACT: the last group after the loop is written into the notes, but its answer is not tested for the alert (L343-352, against L330-334).
- SP-S018 INTERPRETATION, the stop: a stop signal ends the loop, and then the last group and the summary of the day still go to the model (L94-99, L343-355). Each of the two calls can take up to four times 60 seconds (SP-S035), while the unit has no limit of its own and the service manager's default is 90 seconds (CL-S098). So after a stop of the trading service, which stops this unit too (CL-S070), the two calls can be cut off.
- SP-S019 FACT, traces: only `get_logger`, no set-up of the log; by CL-S094 its INFO lines go nowhere and its warnings to the journal of the unit. Arguments allow other folders, limits and a dry run (L102-116, L367-373). A dry run leaves out the calls to the model and so the alert; it still writes the flow trace and a line that begins with `[DRY RUN]` into the notes (L304-305, L321-327).
- SP-S020 INTERPRETATION, the start: a start before 09:15 ends at once with 0, and the unit is restarted only after a failure (CL-S070). So the watchman works on a day only when the unit is started within the window. Which event starts it at that time is not in the snapshot.
- SP-S022 HISTORICAL, texts outside A15 that were read for this point only: an addition to the trading unit on the machine, which is not in the snapshot, is said to start the watchman together with the trading service (`docs/audit/telegram_token_shadow_investigation_03jul2026.md` L18; `docs/audit/audit_05jul2026.md` L169, L235). A comment of REG puts the start of the trading service at about 08:30 (L336-345). INTERPRETATION: a watchman started then would end at once by SP-S012. Other texts speak of alerts of the watchman on days in June and July 2026. Whether it worked on any day is UNKNOWN.

### 2.3 The review of the log after the close (GLR)

- SP-S040 FACT: declared for 16:20 (CRON L129-130; REG L641-654); the docstring says 16:35 and names another tool (L1-19). One fixed instruction text (L40-70).
- SP-S041 FACT, which lines (L87-140): the last line that marks a start of the trading program is looked for; WARNING and above from before that start are left out; a line without a time is kept; without a mark the whole file is used. The text that it looks for is written by MAIN at L2180; the comment names another line (L93).
- SP-S042 FACT: at most the first 500 such lines are taken (L136-137), while the watchman takes the last 500 (SP-S016). The notes of the watchman are read whole (L156-163).
- SP-S043 FACT, results (L174-258): no line and no notes: a file "Clean day" and the code 2; a model answer: `reports/log_review/eod_review_<date>.md` (its head says "Retention: 90 days"), Telegram INFO with the first 500 characters, a heartbeat, the code 0.
- SP-S200 FACT: a log file that is missing or cannot be read counts like a log without such lines (L122-123, L138-139; `_find_log_file` hands on a name even when no file exists, L152-153). INTERPRETATION: without notes of the watchman the review of such a day also says "Clean day" (L189-199); the two cases cannot be told apart in the file.
- SP-S044 FACT, failure (L215-217, L261-301): when no model answers, an alert file, a Telegram message WARN and a file that says the review failed; the code 1; no heartbeat.
- SP-S045 INTERPRETATION: the heartbeat follows only a model answer. A clean day and a failed review leave none, although REG marks the job as monitored (what the Cron Officer makes of it is A16's).
- SP-S046 FACT: the declared way first tests the day through `utils/cron_heartbeat.py` and skips a holiday (L323-341).
- SP-S047 INTERPRETATION: at 16:20 the watchman still works until 16:30 (SP-S012), so the review does not see its last notes and its summary of the day.
- SP-S048 FACT: what leaves the machine through this program is up to 500 unchanged log lines and the whole notes of the watchman. Its own INFO lines have no place to go (CL-S094).

### 2.4 The brief before the market (GPB)

- SP-S050 FACT: declared for 08:55 (CRON L69-70; REG L292-305). One fixed instruction text (L45-55); a model list of its own (SP-S031).
- SP-S051 FACT: the docstring names a code 2 for "no data to brief on" (L19); no path returns it (L184-263).
- SP-S052 FACT, inputs (L70-158): "yesterday" is the weekday before, holidays are not left out; yesterday's review, the first 3,000 characters, or a sentence that there is none (L81-89); open trades with the status OPEN, not PARTIAL (L99); the strategy figures (SP-S055); the last row of the kill switch, where no row gives INACTIVE and an unreadable table UNKNOWN (L130-134); yesterday's trades by the date of creation with the status CLOSED only, a net result of 0 counted as a loss.
- SP-S055 FACT: it asks the table `strategy_metrics` for three columns that the schema does not have (`sharpe_ratio`, `trade_count`, `status`; L111-112; `core/schema.sql` L933-943). The error is caught and the list stays empty (L118-119). INTERPRETATION: with the committed schema the brief never holds a strategy figure. The approved A03 record has this as U-14.
- SP-S053 FACT, results (L168-181, L234-263): the model's answer, or a fixed text with counts and the state of the kill switch, in `reports/briefing/brief_<date>.md`; Telegram INFO with the first 1,000 characters.
- SP-S054 FACT: the heartbeat follows every run that ends without an error, also a dry run and the fixed text (L266-288); it does not say which of them it was.

### 2.5 The trade coach (GTC)

- SP-S060 FACT: declared for 16:40 (CRON L132-133; REG L655-668). It reads both databases (L32). One fixed instruction text (L45-57).
- SP-S061 FACT, inputs (L71-175): trades of the day by the date of creation with the status CLOSED only, with their excursions; the rejected signals; the day's range of each symbol from the candles. A database error gives an empty result without a log line.
- SP-S062 FACT, results (L185-261): nothing found: the code 2; otherwise `reports/coach/coach_<date>.md` with the answer or a fixed text, and Telegram INFO with at most 400 characters of it.
- SP-S063 FACT: the heartbeat follows every run without an error, also with the code 2 or the fixed text (L264-286). INTERPRETATION: because an unreadable table gives an empty list without a log line (SP-S061), such a run ends like a day without trades, with the code 2 and a heartbeat (L224-226).

### 2.6 The check of the candles (GDI)

- SP-S070 FACT: declared for 17:00 (CRON L135-136; REG L669-682). It uses the broker's API key and session token (L42-49, L137-138; type and place only) and asks the broker's service for one-minute candles from 09:15 to 15:30 (L150-177). One fixed instruction text (L57-68).
- SP-S071 FACT, the sample (L84-111, L266-272): five symbols, drawn at random without a fixed start value, from the trades of the day with the status OPEN or CLOSED; the system's candles come from the table `candles`.
- SP-S072 FACT: the broker's number of a symbol is looked up in a table `instruments` (L114-131), which no schema or program of the snapshot creates (text search; only a test makes one). The error is caught and gives the state NO_INSTRUMENT_TOKEN. INTERPRETATION: with the committed schema no candle is ever compared, and the report says CLEAN with the code 0. Whether the machine's database had such a table is UNKNOWN. The approved A03 record has this as U-15.
- SP-S201 FACT: three states of a symbol say that nothing was compared: NO_SYSTEM_DATA (no stored candle), NO_INSTRUMENT_TOKEN and ZERODHA_FETCH_FAILED (L279-304). None of them counts as a difference (L275, L308-309). So the file says CLEAN and the code is 0 also when no symbol of the sample was compared; only the raw comparison at the end of the file shows the states.
- SP-S073 FACT, the comparison (L180-231): by the exact text of the time. The broker's times are written without a zone (L167), the same form in which RXC and `scripts/fetch_daily_candles.py` L193, L313 (A05) store the candles; so the texts can agree. A candle of the trading program's own feed would be stored with another form of the time (`isoformat`, MAIN L3927-3944) and could not agree; A05 found that no symbol is subscribed at the start. Limits: 0.05 % for prices, 5 % for the volume (L53-54). A minute that is missing in the system counts as a difference, a minute missing at the broker does not (L221).
- SP-S074 FACT, results (L311-345): `reports/integrity/integrity_<date>.md` with the state from the program's own comparison, the model's text and the raw comparison; on a difference Telegram WARNING and the code 2.
- SP-S075 FACT: the heartbeat follows every run without an error, whatever the result (L348-372).

### 2.7 The weekly review (GWP)

- SP-S080 FACT: declared for Sunday 18:00 (CRON L147-148; REG L727-740). One fixed instruction text (L44-57).
- SP-S081 FACT: it takes the last five weekdays; holidays are not left out (L73-80).
- SP-S082 FACT, inputs (L83-115): for each day the notes of WMN, the review of GLR and `daily_report_<date>.md` or `.txt`, the first 2,000 characters of each (L88-89), so of long notes only the beginning of the day. No program writes the third file in these forms (RP-S084).
- SP-S083 FACT: a head line is added for each day before a file is looked for (L99), so the test for too little data (fewer than 50 characters, L153-155) never applies; the model is also called when no file exists.
- SP-S084 FACT, results (L161-205): `reports/weekly_patterns/patterns_<date>.md` with the answer or a fixed sentence, Telegram INFO with the first 400 characters, a heartbeat after every run without an error. The one file of this kind in the snapshot is dated 03-Jun-2026, a Wednesday (DP-S125).

### 2.8 What a model's text can cause

- SP-S187 FACT, for all six programs: an answer of the model is stored in a file and its first part sent as a message. Only WMN reads the words of an answer and decides by them whether an alert goes out (SP-S017). No program of the snapshot changes a trade, a setting or a state because of an answer; the soft kill of SYM rests on its own checks (SP-S172 to SP-S177).
- SP-U001 UNKNOWN / NOT ESTABLISHED: whether any of the six ran, what a model answered, whether an answer was right, and whether an alert followed. The one dated output in the snapshot is described in DP-S125 as a historical text.

## 3. The health endpoint and the probes (question group F)

### 3.1 The health endpoint (HCS)

- SP-S090 FACT: a small web service in a thread of the trading program (L1-15), started by MAIN L4074-4082 (A01) with the port 8080 and the address of the machine itself as the default (L301). It has one worker thread (L315-323). MAIN gives it three functions: counters of the signal processor, the state of the target retries, and the liveness of three threads (MAIN L4066-4071; the live feed is reported there with the result always true, by a comment on purpose, because it connects again by itself). The file names no access protection, and a comment calls the answer unauthenticated (L86; name and place only).
- SP-S091 FACT, `/health` (L69-130): counts today's trades in the database; tests the stored session token (exists, valid, for an account; no identifier in the answer); reads the kill switch, which is in order only when INACTIVE, and a missing row counts as INACTIVE (L58); adds the retries and the threads when given. All in order: "healthy" with the code 200, otherwise "degraded" with 503.
- SP-S092 FACT, `/metrics` (L133-261): counts of the day, open positions, the day's net result (CLOSED trades created today), margin in use, its share of the opening capital (empty with a reason when no opening row exists), state of the kill switch, time of the last signal, counters of the program. Always the code 200: when a question to the database fails, an error line is written and the values not yet read keep their start values, 0, an empty time and INACTIVE for the kill switch (L137-155, L244-245). `/metrics/prometheus` (L263-292) gives five numbers as plain text; a value that cannot be read is given as 0.
- SP-S196 FACT, three values of `/metrics` that stay at 0: `signals_traded` counts the state TRADED (L172), which no program of the snapshot writes (text search; A06 EV-07); `queue_depth` and `queue_capacity` are set to 0 (L153-154) and then neither by the questions to the database nor by the counters of the signal processor (`signals/signal_processor.py` L683-738; A06 WD-13). `open_positions` counts OPEN and PARTIAL (L179), the margin also EXITING (L209).
- SP-S093 FACT: "today" is the date of the machine's own clock and zone (L79, L136, L267), not the project's India clock. The docstring says "CLOSED+OPEN trade count"; the query counts every trade created today (L80-83).
- SP-S094 FACT, readers (text search): the pre-flight of 09:14 reads `/health` and `/metrics` (`scripts/preflight/checks/engine.py` L29-77; for it, anything but 200 with "healthy" is a failed critical check) and the counters of `/metrics` once more after the opening (`scripts/preflight/checks/signals.py` L45-82); both belong to A20. The dashboard reads `/health`; its function for `/metrics` has no caller (DB-S224). `/metrics/prometheus` has no reader in the snapshot. None of the other probes of this section asks the endpoint. A guide for an outside monitor stands in `deploy/setup_uptimerobot.md` (A17); whether such a monitor existed is UNKNOWN.
- SP-S095 FACT: HCS, LVP and SYM read the kill switch by the row number 1, GPB reads the last row. LVP calls the table a "single-row table" (L138-141); with one row both ways give the same state.
- SP-S188 FACT, the start of the server: the line `healthcheck_server.started` is written directly after the thread was started (L315-326). The thread is a daemon, MAIN keeps no hold of it (MAIN L4074-4082), and nothing tests whether the port could be opened. INTERPRETATION: when the port is taken, the log says started and no endpoint answers. The approved A01 record has the unchecked start as W-13.

### 3.2 The liveness probe (LVP)

- SP-S100 FACT: made after an outage of 17-Jul-2026 (HISTORICAL, L1-49). It does not import the trading program on purpose (L23-30). Declared every 5 minutes from 09:00 to 15:55, not monitored (REG L335-358).
- SP-S101 FACT, when it is silent (L162-190): no trading day; outside 09:00 to 16:00; the unit is active; the kill switch is on SOFT_KILL or HARD_KILL; or the same incident was already alarmed. Otherwise it alarms. An unreadable kill switch does not silence it (L138-157). The result is called "parked by operator" (L187), but the probe reads the state only, not the column that names who set it (L149; `core/schema.sql` L571); so a stop that a program set silences it too.
- SP-S102 FACT, a comment (L86-109): the trading service now ends at 17:35, the probe at 16:00: "The 16:00-17:35 tail is genuinely UNWATCHED".
- SP-S103 FACT, the test (L195-244): the state of `trading-system.service` from the service manager; an answer that cannot be read counts as not active. The incident is written into `liveness_alarm_state.json` before the alarm is sent (L242-243). INTERPRETATION: when both ways of the alarm fail, the same incident is not alarmed again.
- SP-S104 FACT, the alarm (L247-309): a line for the log, Telegram CRITICAL, and when that is not accepted an alert file. The code is always 0; the docstring names a code 1, which would come only from an error that nothing catches. The text of the alarm says "No operator kill marker is set" (L262) also when the marker could not be read (L155-157, L186). The line that says all is well has no place to go (CL-S094).
- SP-S192 FACT, from the approved A03 record (G-10): a message of the level CRITICAL writes an alert file before Telegram is tried. So when Telegram does not accept the alarm, the probe's own alert file (L283-286) is the second one for the same incident.
- SP-S105 FACT, what it proves: "active" is the service manager's word that the main process exists. The probe does not ask the health endpoint, the database or the feed, so a program that hangs, or whose threads have ended, is "active" for it.

### 3.3 The daily self-test of the alert ways (CAN)

- SP-S110 FACT: made on 15-Jul-2026 after alerts had not arrived (HISTORICAL, L1-38). Declared for 08:20 daily, monitored (REG L212-229; its comment expects the mail test to fail until a password is restored). The docstring speaks of four ways and lists five.
- SP-S111 FACT, five tests (L75-254): the mail server accepts connection and sign-in (nothing is sent); the Telegram service answers a question about the bot (nothing is sent to a chat); no mark of a troubled watcher and at most 20 waiting alert files; the dashboard's unit is active; the watcher's unit does not restart too often, against a sample stored in `canary_service_state.json`. An error inside the last test counts as in order, with a note (L241-242).
- SP-S202 FACT, what the last two tests do not see: a stopped watcher has neither the state `auto-restart` nor a growing number of restarts, so the test of the restarts is in order (L198-218); an empty answer of the service manager counts as 0 restarts (L239-240). The test of the waiting files fails only with the mark of a troubled watcher or from 21 files (L113-122). INTERPRETATION: a watcher that does not run at all stays green until 21 files wait.
- SP-S112 FACT, the report (L279-308): always printed; sent only when a way is down: Telegram WARNING, otherwise an alert file.
- SP-S113 FACT, the declared way (L311-350): the five tests run once for the report and a second time for the state in the heartbeat (L338-345). INTERPRETATION: the two results can differ. The second sample of the restarts, taken seconds after the first, is compared with the first; so a loop that the report shows is missing in the heartbeat's state unless three restarts fall between the two samples or the unit is just starting again (L207-218, L245-253). The second sample is also the one the next day is compared with.
- SP-S114 FACT: LVP uses three helper functions of this file (LVP L73-77).
- SP-S115 FACT, what it proves: that two services accept a sign-in or a question, that files and units are in a certain state. It does not prove that a message or an e-mail reaches a person, and it does not test the target of the messages (A14 owns the sending).

### 3.4 The state check by hand (CVS)

- SP-S120 FACT: a tool for a person; no declared job starts it. Its docstring says "read-only diagnostics only" (L2); a former flag that reset the kill switch is refused (L27-41).
- SP-S121 FACT: two flags write into the database all the same: `--cleanup-pending` sets every trade that waits for its fill to CANCELLED (L127-144), and `--cleanup-orders` cancels waiting orders of closed trades; the number it prints also counts orders without a trade, which it does not change (L147-173). Neither writes an event.
- SP-S122 FACT: most flags count only as the first argument (L73-192). All results go to the screen.
- SP-S123 FACT: "Signals (last 10 min)" compares the stored time with world time in another form (L185). The stored form holds a `T` and the India zone (`signals/webhook_receiver.py` L677, L959; A06). INTERPRETATION: as a comparison of texts it counts every signal since the start of the day, not of ten minutes.
- SP-S203 FACT, two counts of the tool: "Open positions" counts every trade whose state is neither CLOSED nor CANCELLED (L113-117, L182), so also CLOSED_MANUAL, FAILED and the rejected ones, which the schema allows (`core/schema.sql` L158-161); and "Total open" counts only the rows shown, at most 15 (L116, L124).

## 4. Metrics and disk (question groups B and C)

### 4.1 The metrics (CMB)

- SP-S130 FACT: every 5 minutes a sample, at 16:16 the summary of the day (CRON L75-76, L123-124; REG L320-334, L603-617); its docstring names 16:00 for the summary (L25; A16 SD-13). It uses both databases (L44).
- SP-S131 FACT, a sample (L67-170): load of the whole machine; memory, threads and open files of the script's own process (L78, L105, L114); sizes of the trading database and of the log files; share of the disk in use. HISTORICAL, a comment: the needed library was missing on the machine, so that load, memory and files stayed at -1; `requirements.txt` does not name it (text search). INTERPRETATION: no value describes the trading program.
- SP-S132 FACT, the summary (L173-254): lowest, highest, mean and 95 % value of each column over the values from 0 up; when there are none, zeros (L194-206). One row for the day goes into `system_metrics_daily`, without the lowest values and the open files (L228-246); INTERPRETATION: a day without a usable value is stored as 0, like a measured 0. Without a sample of the day no row is written, and the run ends with 0 and a heartbeat all the same (L190-192, L318-330).
- SP-S133 FACT, the drift (L257-311): today's highest value against 80 % of the highest value of all earlier days, for load, memory and the size of the database; the test of the disk is switched off in the code (L281-288). Any drift gives a warning in the log and Telegram WARNING. INTERPRETATION: a database that grows is above 80 % of its earlier highest size on almost every day.
- SP-S134 FACT: its heartbeat is written under the name `capture_metrics_baseline`, while REG knows the jobs `capture_metrics` and `metrics_summary`; only the mark for a holiday uses these two names (L314-355). Both are not monitored.

### 4.2 The disk monitor (DSK)

- SP-S001 FACT: hourly; warning from 75 %, critical from 86 % (L32-34); the share comes from the library's total and used space, cut to a whole number (L63-66). `df` calculates its share otherwise (CL-S099), and so does the Control Tower (CT-S006).
- SP-S002 FACT, the clean-up, only when critical (L77-154): files directly in `logs/` and `reports/output/` that are older than two days, the oldest first, a tenth of them in each run, at least one; database files are left out. No name is protected.
- SP-S190 FACT: the size of a file is read outside the guarded part of the clean-up (L141-142). INTERPRETATION: a file that another job removes in the same moment ends the run before its alert; the approved A03 record has this as G-20.
- SP-S003 FACT, the alert (L157-181): a Telegram message of the level found, with the use measured before the clean-up and the number of files removed; a missing notifier or an error leaves a log line only.
- SP-S004 FACT, codes (L184-208): 0 in order or warning, 1 the check failed, 2 critical.
- SP-S005 FACT: only `get_logger`; so the line of a normal reading and the names of removed files go nowhere (CL-S094).
- SP-S006 FACT, declared: CRON L48-49, REG L183-197: not critical, not monitored; the CRON line writes an end mark with the code. INTERPRETATION: the only trace of a removal is the count in the message.
- SP-S007 FACT: two other declared jobs remove files from the same folder by other rules (CL, section 7).

## 5. The day-end records (question groups A and B)

### 5.1 The list of screened symbols (SCV)

- SP-S140 FACT: declared for 16:01 (CRON L111-112; REG L516-529). The docstring still describes an earlier way of working (L1-27).
- SP-S141 FACT, contents (L47-165, L264-275): traded = symbols of trades created on the date that were not cancelled or failed; not traded = signals with a rejected, dropped or skipped status, one row for each symbol, with the stored reason or a text from a fixed table. INTERPRETATION: a symbol can stand in both columns, and a trade that still waits for its fill counts as traded. A signal with the end state PLACEMENT_FAILED (`signals/signal_processor.py` L1238, L1683, L2345) stands in neither, while the dashboard counts it as rejected (`ops_dashboard/backend/readers/db_reader.py` L668-679).
- SP-S142 FACT, output: `reports/daily_review/screened_stocks_<date>.csv`, overwritten (L172-215, L286-309). A day without any symbol gives one line of empty cells, which the program's own test counts as a data row (L195, L289-296). Without an argument the date is that of the machine's own clock.
- SP-S143 FACT, errors (L252-284): a missing database or a failed query gives a file with the head line only and the code 1. HISTORICAL, a comment: an earlier path had never existed, and the job wrote empty files with the code 0 on every day.
- SP-S144 FACT, the declared way (L312-353): skips holidays; a heartbeat with the state OK, EMPTY_NO_DATA, MISSING, UNKNOWN or FAILED. The state is read from the file of the present day, also when the run was started for another date (L319-321, L356-357).
- SP-S145 FACT: no program reads these files (text search). The docstring names a further program for a person's own work with them, `candle_fetcher.py` (L14-19); it is not in the snapshot.

### 5.2 The trade journal (TRJ)

- SP-S150 FACT: declared for 16:10 (CRON L117-118; REG L575-589). It has a log set-up of its own, so its INFO lines reach the cron log (L153).
- SP-S151 FACT, rows (L41-144): the trades of the date (by creation) with the status CLOSED only. When there is at least one, the rows of the date are removed and written anew. The removal and each new row are statements of their own (L61-64, L128-140; `core/state_store.py` L549-562). INTERPRETATION: a later run that finds none leaves the old rows, and an error in the middle leaves a part of the day.
- SP-S152 FACT, fields: scanner with a score (when a signal has several screening rows, the last one read, L67-76); slippage "HIGH" above 0.5 % distance from the trigger, whatever its direction (L110-116); notes always empty. Missing values are stored like measured ones: the score 0 without a screening row (L107), prices and result 0 (L97-98, L138), slippage "LOW" without a trigger price (L111-116). The date is that of the machine's own clock (L156).
- SP-S154 FACT: the share of the best price that was reached (`mfe_captured_pct`) is never filled. The query asks `trade_excursions` for a column `created_at` that the table does not have (L81-83; `core/schema.sql` L824-836), and the error is swallowed without a log line (L88-89). The approved A03 record has this as U-12.
- SP-S155 FACT: the unit test of this program does not name `trade_excursions` (`tests/unit/test_fix133_trade_journal.py`, A19; text search).
- SP-S153 FACT: the declared way skips holidays and writes a heartbeat (L163-176). No production program reads the table `trade_journal` (text search).

### 5.3 The best and worst prices of a trade (RXC)

- SP-S160 FACT: works out the best and the worst price that a closed trade saw (MFE, MAE) and stores them (L1-41). Declared for 15:50 (CRON L84-85; REG L374-388). Every trade ends in one of four classes: written, would fetch (dry run), cannot be worked out, failed; the four must add up to the trades examined.
- SP-S161 FACT, scope (L240-254): trades with the status CLOSED and CLOSED_MANUAL, by the date of the exit; or all closed trades. A closed trade without a time of exit is therefore in no daily run (L242-243, L252).
- SP-S162 FACT, for each trade (L94-205): the candles of its days from the database; when a day has none, one-minute candles from the broker, which are also stored; the store calculates the prices (`compute_trade_excursions`, A03), and one row for the trade is written or replaced. A trade that lasted less than a minute can have no value and is counted as such.
- SP-S204 FACT, how complete the candles are: only the days of the entry and of the exit are looked at (L160-162, L318-321), and one stored candle is enough for a day to count as present (L104-107). The store then takes every candle whose time lies between entry and exit (`core/state_store.py` L2132-2144; A03). INTERPRETATION: for a trade over three or more days a middle day without candles is neither fetched nor noted, a day with only some candles is not completed, and prices of the same minute before the entry or after the exit can count; the stored value does not show any of this.
- SP-S163 FACT, the broker (L276-327): only in a real run and only when candles are missing; it needs the session token and the API key (type and place only); any failure switches the fetching off with a warning.
- SP-S164 FACT, guards and traces (L330-419, L448-449, L515): a note when the candle job of 15:40 has left no end mark; a lock file, and a second run ends with 0 and without a heartbeat; an alert file when the run failed, when the classes do not add up, or for more than five trades shorter than a minute (L81, L390-391); one record for each real run that did not break off (L483-495); a heartbeat with the summary. Its text calls the way of the alert file "email + Telegram" (L387); by the A14 AUDIT (NC-32, section 11.1) such a file leads to an e-mail only.
- SP-S189 FACT, the lock (L348-383): a file is made that must not exist yet and gets the number of the process. When it exists, a living process of that number ends the new run; otherwise, also when the file is still empty, it is removed and made anew. The release removes the file without a look at whose it is. The approved records have this as A03 G-26 and A16 JR-15.
- SP-S193 FACT: a dry run stores no candle, no price and no run record, but its heartbeat and, on a failure, its alert file are written all the same (L483-496, L386-409; A03 G-59, U-17).

## 6. The System Manager (SYM)

- SP-S170 FACT: a cross-check of the day at 18:45, marked critical and monitored (CRON L144-145; REG L713-726). Its docstring puts it after the Cron Officer's report of 18:30 (L1-32); in REG that report is at 18:50, after it (L699-712).
- SP-S182 FACT: the docstring names nine checks, the program runs twelve, each by itself; an error in one gives a warning (L1259-1292).

| Check | What it tests | Soft kill for tomorrow possible | Lines |
|---|---|---|---|
| 1 settings against the day | most positions at once, number of trades, day's loss, largest position | yes, on a violation | L218-297 |
| 2 quality of the orders | each closed trade; partial fills; left-over stop or target orders | no | L304-378 |
| 3 files of the day | six files: size and date of change | no | L385-414 |
| 4 health | heartbeats, integrity of the database, disk, token, starts and crashes, waiting alert files, kill switch | only for the database | L421-495 |
| 5 strategies | win rate of each; stored strategy figures | no | L502-573 |
| 6 risk events | hard kill, capital drift, manual closes, orphans | for a hard kill | L580-620 |
| 7 against the day before | trades, result, signals | no | L627-655 |
| 8 ready for tomorrow | old signals, waiting trades, left-over orders, kill switch | no | L662-749 |
| 9 security | names only: the copy audit log, rules of the audit system, age of a state file; not assessed | no | L756-876 |
| 10 to 12 | slippage settings; left-over compiled files; the deployed files against git | no | L967-1253 |
- SP-S171 FACT, helpers (L101-211): the day's capital is the opening row, otherwise the paper capital in the accounts file (not opened), otherwise 0. The number of kills of the day is counted from lines of the system log, because, by a comment, no table holds them; a missing or unreadable log gives 0 (L200-210).
- SP-S172 FACT, check 1: the day's loss is the sum of the closed trades by the date of creation; the limit is a share of the day's capital. When the capital is 0, the tests of the loss and of the largest position are in order (L264-270, L280-286).
- SP-S199 FACT: SYM counts as executed the states OPEN, PARTIAL, EXITING, CLOSED and CLOSED_MANUAL (L101-103; used in checks 1 and 10). Its comment says that this mirrors the intent of the store's list; that list also holds PENDING_FILL (`core/state_store.py` L734-736). INTERPRETATION: a trade that still waits for its fill in the evening is not counted here.
- SP-S173 FACT, check 2: the slippage of the exit is given only for the exit reasons `SL_HIT` and `TGT_HIT`. On a day without a closed trade the check ends at once, so partial fills and left-over orders are not looked at (L313-315).
- SP-S174 FACT, check 3: among the six files is the workbook of the retired daily report (RP-S084). INTERPRETATION: since 29-Aug-2026 every run has at least this warning. The outputs of GLR, GPB, GTC, GDI, GWP and SCV are not tested.
- SP-S175 FACT, check 4: the line on the heartbeats is in order when none says FAILED, also when there is no heartbeat at all; missing jobs are not named (L425-434). When the disk or the token cannot be tested, the line is a note that does not count as a warning (L454-455, L462-463). The waiting alert files are looked for in `data_store/`, not in the folder of the settings. The line on the token names the primary account's label.
- SP-S176 FACT, check 5: a strategy without a win from two trades up gives a warning; the columns of `strategy_metrics` that it asks for exist (unlike SP-S055).
- SP-S177 FACT, check 6: a hard kill found in the log or in force now is a violation; three kinds of rows of `reconciliation_log` give warnings.
- SP-S178 FACT, check 7: a value above twice that of the day before gets the words ">2x deviation" on its line and counts as a warning (L648-654); a fall, or a value after a day with 0, does not.
- SP-S179 FACT, check 8: a kill dated before the next trading day, so also one of the same day, is reported as cleared at the next start (L725-731), with the words that the resume script is not to be run (L662-749).
- SP-S180 FACT, check 9: reads `config/security.yaml` through `scripts/security_monitor.py` (A17) and tests the names of events, a number of rules, a folder and the age of a file. Not assessed (D-07).
- SP-S181 FACT, checks 10 to 12: the last compares the deployed files with the latest commit through a copy of git's index; a changed file of any kind that git tracks and an unknown Python file are each a violation without a soft kill (L1196-1234). When git cannot list the unknown files, they count as none (L1206-1216); other failures of git give a warning.
- SP-S183 FACT, the results (L883-1351): a report on the screen and in `reports/system_manager/<date>.txt`; a soft kill when a check asks for it, unless a flag forbids it; a Telegram message and, always, an alert file, which A14's watcher turns into an e-mail. The severity is CRITICAL with a violation, otherwise INFO with the title "System Manager EOD — clean", also when there were warnings (L1337-1339). The heartbeat says PARTIAL with a violation and SUCCESS with warnings only (L1343-1348). Codes: 0, 2 with warnings, 3 with violations, 1 without a database or settings, then also without a heartbeat. There is no test for a holiday.
- SP-S191 FACT: a dry run leaves out the message, the alert file and the soft kill, but saves the report under the name of the day and writes the heartbeat (L1329-1348, L917-919; A03 G-15).
- SP-S184 FACT, files of other topics: the start of the trading program clears every kill of an earlier day, whatever its cause (`capital/kill_switch.py` L315-328, called at MAIN L2260). INTERPRETATION: the soft kill "for tomorrow" (L901) is gone at the next start; and the sentence in the report that the resume script is required contradicts check 8 of the same report. That sentence is written before the soft kill is set (L899-903, L1326-1335), so it also stands there when a flag forbids it, in a dry run, or when setting it fails, which leaves only a line in the log (L962-964).
- SP-S185 INTERPRETATION of SP-S174 with SP-S183: on a day without a violation the title says "clean" while the code is 2.

## 7. Unknown

- SP-U002 UNKNOWN / NOT ESTABLISHED: whether any of the declared jobs ran, when, with which result, and whether its message or file was seen. The end marks, heartbeats and logs of the machine are not in the snapshot.
- SP-U003 UNKNOWN / NOT ESTABLISHED: whether the outside monitor of the health endpoint existed (SP-S094), and which unit or person started the watchman (SP-S020, SP-S022).

## 8. Points for the AUDIT

- SP-P001 POINT: the watchman: its start before the window (SP-S020), lines before the start and the last ten minutes that no review sees (SP-S013, SP-S047), the last group without an alert test (SP-S023), the calls after a stop (SP-S018), the phrase that silences an alert (SP-S017); with A14 TE-05.
- SP-P002 POINT: answers thrown away because of a number or phrase in them (SP-S034), a missing tool that ends the calling program (SP-S032), unused functions and a rule that never applies (SP-S031, SP-S035).
- SP-P003 POINT: inputs that are always empty with the committed schema or programs: SP-S055 (A03 U-14), SP-S072 (A03 U-15), SP-S154 (A03 U-12), SP-S082; and the test that never applies (SP-S083).
- SP-P004 POINT: a check that says CLEAN without having compared anything (SP-S072, SP-S201).
- SP-P005 POINT: heartbeats that do not tell a real result from a fixed text (SP-S054, SP-S063, SP-S075, SP-S084), and a missing one after a clean day (SP-S045).
- SP-P006 POINT: the health answers: "today" by the machine's clock (SP-S093), a feed that is always reported as in order (SP-S090), 0 for a value that cannot be read (SP-S092).
- SP-P007 POINT: what the probes do not see: SP-S102, SP-S105, SP-S115, SP-S202; the alarm that is marked as given before it is sent (SP-S103); the self-test that runs twice and counts its own error as in order (SP-S111, SP-S113).
- SP-P008 POINT: metrics that do not describe the trading program and a drift alarm on a growing database (SP-S131, SP-S133), the heartbeat under a name that REG does not know (SP-S134).
- SP-P009 POINT: removals without a trace (SP-S005, SP-S006), and three jobs with three rules on one folder (CL-S081).
- SP-P010 POINT: a tool called read-only that writes (SP-S121), a count of ten minutes that counts the day (SP-S123), and two counts of one thing in the same tool (SP-S203).
- SP-P011 POINT: CLOSED without CLOSED_MANUAL in TRJ, GPB, GTC and HCS, against DTR, RXC and SYM (SP-S052, SP-S061, SP-S092, SP-S151); a break-even as a loss (SP-S052).
- SP-P012 POINT: the soft kill that is cleared before it can act, the contradiction inside the report, the title "clean" with warnings, the sentence about the soft kill that is written before it is set, the warning for a retired file, the order against the Cron Officer (SP-S170, SP-S174, SP-S183 to SP-S185).
- SP-P013 POINT: outputs that nobody reads (SP-S145, SP-S153) and heads that promise a retention that no job carries out (SP-S016, SP-S043; CL, section 7).
- SP-P014 POINT: three values of `/metrics` that stay at 0 (SP-S196), next to the 0 for a value that cannot be read (SP-S092); the pre-flight reads them (SP-S094; A20 CH-06).
- SP-P015 POINT: the start of the health server is logged as done without a test (SP-S188; A01 W-13).
- SP-P016 POINT: dry runs that leave a heartbeat, a report or an alert file (SP-S054, SP-S191, SP-S193; A03 G-15, G-59, U-17), and heartbeats of a run on another database in the usual one (SP-S197; A03 D-09).
- SP-P017 POINT: one incident with two alert files (SP-S192; A03 G-10); a lock that trusts a process number (SP-S189; A03 G-26, A16 JR-15); a file size read outside the guard (SP-S190; A03 G-20).
- SP-P018 POINT: readers that open the trading database for writing (SP-S194; A03 D-05, Y-03), and the choice of a day by SQLite's date of a time with a zone (SP-S195; A03 Y-07).
- SP-P019 POINT: green, clean or in order beside an input that is missing or cannot be read (SP-S092, SP-S171, SP-S172, SP-S175, SP-S181, SP-S200, SP-S201, SP-S202).
- SP-P020 POINT: excursions: what a run record says and does not say about the trades it could not work out, and whether the candles were complete (SP-S161, SP-S204).
