# A15 — RECONCILED TOPIC RECORD: Reports, logs, monitoring and evidence

**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A15 (Document 04, section 4, steps 9 and 10; D-76, M5), the topic's authoritative document, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78), after ChatGPT's review of the package.
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude (Claude Opus 5.6) from the STUDY, the AUDIT, their evidence files and the registers as committed at `f01d603e` and, for section 7, from the five existing legacy technical records and the baseline lines that they describe. The tables of sections 8, 9.2, 10 to 13, 15.2, 18, 19 and 24 are made by program from the committed files. At the approval, 27-Dec-2026, after ChatGPT's package review of the same day (step 12) had passed it with no required and no minor point: Rama's approval and decisions on the points P1 and P2 (D-78) recorded in section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 6, 16, 22.1 and 23); section 24 gives the hashes of the topic files as marked APPROVED beside those at `f01d603e`; status marked APPROVED; no finding, result, classification, severity word, label, count, ID, owner, treatment or issue status changed.
**Purpose and scope:** The authoritative topic document of A15 (Document 07, section 5; D-25). It joins the STUDY and the AUDIT and keeps apart the study findings (Part A), the audit conclusions (Part B), Rama's decisions (Part C) and the unresolved items (Part D). It applies the AUDIT's corrections to the STUDY, records the check of the existing technical records (Document 08, section 9) and carries every open item with the fields of Document 05, section 11.2. It adds no finding and changes no result, classification, severity word, label, count, ID, owner, treatment or status. **The AUDIT covers 28 of A15's 230 files; the other 202 were set aside by Rama's decision D-77 and are not audited (section 2).** The record describes the legacy system; it repairs nothing and is no V2 design.
**Sources:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (the baseline; D-21), through `A15_STUDY_2026-12-27.md` (committed at `17654586`; passed by ChatGPT's step-5 review), `A15_AUDIT_2026-12-27.md` (Revision 4, committed at `54021b64`; passed by ChatGPT's step-7 reviews) and the fifteen evidence files of this topic (section 24), all committed as DRAFT and marked APPROVED with this record; the Audit Findings Register, the Open Issues Register, the Decision Register and the Topic Completion Register as committed at `f01d603e`.
**Related documents:** Documents 04, 05, 06 (section 4.2), 07, 08 and 10; the Master System Investigation Index, entry A15 and Appendix A; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-23 to D-25, D-61, D-76, D-77 and D-78 (the approval of this package); the RECONCILED TOPIC RECORDS and AUDITs of A01 to A14, A16, A17 and A20 (section 15); the five existing legacy technical records (section 7).

## 1. How to read this record

### 1.1 Parts and labels

- **Part A, study findings (reconciled):** what the programs, settings and texts at the baseline say and do, from the STUDY, with the AUDIT's corrections and additions applied and marked "[refined: ...]". The STUDY stays as committed; where it and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-78).
- **Part B, audit conclusions:** what the AUDIT found when it compared the 28 examined files with their intent. The AUDIT holds each record in full; findings, results, severity texts and owners are given here in its own words.
- **Part C, Rama's decisions:** Rama's answers of 27-Dec-2026. The registers govern. ChatGPT's recommendations are inputs for Phase 2 consideration only: not approved, no V2 requirement or design, and no permission to begin Phase 2 work.
- **Part D, unresolved items:** everything that is not settled, with where it is tracked.
- **Labels** (Document 04, section 6): FACT, INTERPRETATION, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION, UNKNOWN / NOT ESTABLISHED; what only Rama can decide is OPEN FOR RAMA. Every legacy text about intent or about runs is HISTORICAL.
- **References:** "STUDY 5.2" and "AUDIT 8.1" are sections of those documents. CL-, RP-, SP-, CT-, DB-, DP-, CH-, FI- and PI- numbers with S, P or U are statements, points and UNKNOWN items of the STUDY's evidence files. LG (log files), EV (evidence records), TL (counts of acts, daily values), CC (check of the candles), HP (health page and probes), MD (metrics and disk), XR (excursion run), SM (evening check), TW (Control Tower) and XU (across the units) numbers are the AUDIT's records. IS-nnn are rows of its intent-sources file, IC-01 to IC-06 its conflicts between sources, KD-1 its contested reading, L-1 to L-4 the four provisional labels as put to Rama, G1 to G7 the treatment groups, R-1 the point on entries for the conflicts, and A15-nn the Open Issues Register entries. An ID of another topic carries its topic (A03 E-45).
- **Short names,** as in the AUDIT (its section 1.6): LOG `core/logger.py`; EVC `core/evidence_contract.py`; MAN `core/evidence_artefact_manifest.txt`; ETL `core/effect_telemetry.py`; DST `core/daily_stats.py`; GDI `scripts/gemini_data_integrity_check.py`; HCS `scripts/healthcheck_server.py`; LVP `scripts/liveness_probe.py`; CAN `scripts/monitoring_canary.py`; CVS `scripts/check_vm_state.py`; CMB `scripts/capture_metrics_baseline.py`; DSK `scripts/disk_monitor.py`; RXC `scripts/reconstruct_excursions.py`; SYM `scripts/system_manager.py`; in `ops/control_tower/`: TWN `runner.py`, TWA `aggregator.py`, TWF `freshness.py`, TWR `reporter.py`, TWD `db.py`, TWZ `size_logger.py`, TWK `disk.py`, TWV `severity.py`, TWH `health.py`, TWT `status.py`, TWC `cli.py`. MAIN `main.py`; REG `config/cron_registry.yaml`; CRON `deploy/cron/trading-system.cron`. "The machine" is the production server; "the trading program" is what MAIN starts; "the tower" is the Control Tower; "the evening check" is the System Manager; "the officer" is the Cron Officer (A16); "end mark" is the file that a job's line writes when it ends.

### 1.2 Baseline and runtime limit

Every statement about a file is about commit `970aabf3` (D-21), read as text; nothing was run, imported or contacted. The baseline holds no log, database, evidence file, report, message or service journal of the old system (FI-S032), and its machines no longer exist (reported by Rama on 05-Oct-2026; Document 06, section 4.2). A schedule, a unit file, a call or a heartbeat in the code proves no run, no message and no reader. What ran is UNKNOWN / NOT ESTABLISHED.

### 1.3 Security

D-07 is in force. No credential file was opened, no credential value was looked for or written down, and no log line, instruction text or model answer is reproduced. No account label, address, chat identifier or machine path stands here. Whether logs or texts of the old system hold credential values was not examined, and nothing is said about a possible leak.

## 2. Scope and coverage

| | Files | Lines | STUDY | AUDIT |
|---|---:|---:|---|---|
| Core logging and evidence, health page, probes, metrics, disk job, evening check, Control Tower | 26 | 6,132 | read in full | examined in full |
| `scripts/reconstruct_excursions.py`, `scripts/gemini_data_integrity_check.py` | 2 | 931 | read in full | examined in part (D-77, A2; coverage ledger, section 2.2) |
| Existing dashboard, `ops_dashboard/` | 183 | 67,996 | read to the depth of D-76 (D3) | set aside (D-77, D1) |
| Existing reports, `reports/` | 10 | 5,438 | read to the depth of D-76 (D3) | set aside (D-77, D2) |
| Five scripts that make lists or texts for reading | 5 | 1,362 | read in full | set aside (D-77, D3) |
| Old AI programs: runner, watchman with its unit file, log review | 4 | 1,008 | read in full | set aside (D-77, D6) |
| **Total** | **230** | **82,867** | | |

- **What "set aside" means (D-77, A3).** The 202 files were studied and not audited. That is no finding, no MATCH and no statement that they have no defect. Every earlier finding and register entry that touches them keeps its ID, owner, classification and status. Rama's stated reason is that the new system gets a new GUI, takes its reports from there, and uses ChatGPT as its only AI (D-77).
- **STUDY (M2):** 852 numbered statements, 144 points for the AUDIT and 13 UNKNOWN items, in thirteen evidence files; it answers the 28 questions of ChatGPT's direction (STUDY 1.8) and classifies nothing. ChatGPT's step-5 review passed it with four minor points (section 6).
- **AUDIT (M3):** 111 records: ISSUE 35, UNKNOWN / NOT ESTABLISHED 7, MATCH 69, against 92 rows of intent sources, with six conflicts between sources. ChatGPT's reviews passed its Revision 3; Revision 4 corrected TW-08.
- **No independent helper** checked the STUDY or the AUDIT (D-76, D4). Claude checked its own work in separate passes (STUDY 1.5; AUDIT 20.1); a check by the writer finds fewer errors than one by a second reader.
- **Excluded in both:** the values, decisions and stored records behind what A15 shows, which stay with their topics (section 5); paper mode; the tests as tests (A19); credentials (D-07).

---

## Part A — Study findings (reconciled)

## 3. A15 in brief

- FACT: A15 is the part of the old system that tells people what happened; it decides no trade (STUDY 2). It holds the log set-up, a record of each signal decision, two report workbooks (one retired), 17 scripts that watch, count or summarise, the Control Tower and a web dashboard with 22 screens.
- FACT, exceptions to "only tells": the evening check can set a soft kill, the disk monitor removes files, the state tool can cancel waiting trades and orders, the excursion run stores candles and prices, and the dashboard can send five control actions to an address that no program of the snapshot answers (SP-S183, SP-S002, SP-S121, SP-S162, DB-S109).
- FACT: almost every figure is the system's own record, counted or added up again. The one comparison with the broker's candles needs a table that no program makes (SP-S072; CC-01).
- INTERPRETATION: several checks end in the same good word when they found nothing and when they could not look (AUDIT 14, family 1). In the same direction, some right signs have no reader (family 2).
- UNKNOWN / NOT ESTABLISHED: which of these programs ran, what they showed or sent, and whether anybody read it (sections 8 and 12).

## 4. Key study facts by area

Sections 4.1 to 4.9 cover the examined files, section 4.10 the set-aside ones. Every line says what the committed text declares or does when it is reached.

### 4.1 Log files (STUDY 5; AUDIT 4)

- FACT: `setup_logging` runs once, when the trading program starts, and opens four files for the day: the system file (INFO and above), the trades file (records with a signal, trade or order number), the reconciler file and the debug file (everything). WARNING and above also go to the standard output (CL-S002, CL-S003, CL-S009, CL-S010; LG-30). [refined: of 473 log calls of the trading program that name a trade, a signal or an order, 207 do not carry the number as a field, so their lines miss the trades file; LG-01]
- FACT: the first three files hold JSON lines, the debug file plain text without added fields (CL-S005, CL-S007; LG-34). [refined: at 12 debug calls the values stand only in added fields, so they are written nowhere; LG-02] The encoder turns odd values into text so that no line is lost (CL-S006; LG-35). [refined: it fails for an array with more than one number and for a key that is not a plain value; no case at the baseline; LG-03]
- FACT: a queue for 10,000 records and a thread of its own stand before the files, so that a full disk does not stop trading (CL-S003; LG-36). INTERPRETATION: a record is lost when the queue is full or a write fails; only the error output shows it (CL-S012). FACT: no program calls the function that empties the queue at the end (CL-S009; A01 C34; LG-10).
- FACT: the logger removes nothing. INTERPRETATION: with A03's daily job the four files live for the last seven dates, not for the 30 days that several texts name (CL-S080, CL-S081; LG-38; the conflict is A03 E-45). FACT: scripts that run beside the trading program and only ask for a logger leave no INFO line (CL-S094; A03 G-25).

### 4.2 Evidence records (STUDY 6.1; AUDIT 5)

- FACT: `core/evidence_contract.py`, one day older than the baseline, writes one JSON line for each signal decision: accepted, refused or screened. It only observes and cannot stop a signal or the start (CL-S020, CL-S021, CL-S027; EV-30, EV-32). [refined: two kinds of ended signals get no record of their end: a duplicate at the parked retest, switched off at the baseline, and an unexpected error before the order is sent; EV-02]
- FACT: a record is COMPLETE, PARTIAL or FAILED and carries the hashes of the settings files and one hash over 110 program files (CL-S022, CL-S024, CL-S060; EV-31, EV-33, EV-34). [refined: the hash leaves out the live feed, which can change what happens to a signal; EV-01]
- FACT: each line is forced to disk in the thread that handles the signal; failures are counted for the day, written to a second file and reported by one CRITICAL message (CL-S025 to CL-S028; EV-36). The count lives in memory and begins again after a restart (EV-03).
- FACT: a job of A03 is declared to copy the files; nothing deletes them and no program reads the rows (CL-S031, CL-S082; EV-35).

### 4.3 Counts of acts and daily values (STUDY 6.2, 6.3; AUDIT 6)

- FACT: `core/effect_telemetry.py` counts in memory how often each part of the trading program acted. At the end of a start it compares the parts that were built with a list of 70 entries; on a contradiction a live start reports CRITICAL and goes on. At an orderly end the counts go into the system log (CL-S041 to CL-S044; TL-30 to TL-33). [refined: three parts that MAIN builds are neither in the list nor counted, among them the daily square-off of the intraday positions; TL-01]
- FACT: no program reads these lines, and a day without an orderly end has none (CL-S045; TL-10).
- FACT: `core/daily_stats.py` works out four values of a symbol. Its only production caller belongs to A18 (CL-S050, CL-S051; TL-34, TL-02).

### 4.4 The check of the candles (STUDY 12.3; AUDIT 7)

- FACT: at 17:00 the program draws up to five symbols of the day at random and compares the stored one-minute candles with the broker's; a difference gives a report, a Telegram WARNING and code 2 (SP-S070, SP-S071, SP-S073, SP-S074; CC-30 to CC-32).
- FACT: three states say that nothing was compared, and none counts as a difference, so the report then says CLEAN with code 0 (SP-S201; CC-01). INTERPRETATION: with the committed schema this is always so, because the table with the broker's numbers does not exist (SP-S072; A03 U-15).
- The part of the program that asks the old AI is set aside (D-77, D6).

### 4.5 The health page and the probes (STUDY 13; AUDIT 8)

- FACT: the health page runs inside the trading program and answers on the machine itself only. `/health` tests the database, the token, the kill switch, the target retries and three core threads and gives 200 or 503; `/metrics` always gives 200, also when values cannot be read (SP-S090 to SP-S092; HP-30 to HP-32). [refined: the only program that asks the page by itself is the pre-flight at 09:14, once more after a restart before 09:20; HP-02]
- FACT: every five minutes the liveness probe asks the service manager whether the trading unit is active. "Active" says that the main process exists, not that it works (SP-S100 to SP-S105; HP-33, HP-34). [refined: a program that hangs, and mostly also a loop of restarts, counts as alive; HP-01] The probe's window ends at 16:00, the service day at 17:35 (SP-S102; HP-03).
- FACT: at 08:20 the canary tests five ways of the alerting and is quiet when all are good. A good result says that the mail server accepts a sign-in and that Telegram answers, not that a message arrives (SP-S110, SP-S111; HP-35, HP-36; A14 TE-03, A14 WT-08).
- FACT: `scripts/check_vm_state.py` is a tool for a person. It is called read-only, but two of its flags change trades and orders (SP-S120, SP-S121; A03 U-01).

### 4.6 Metrics and disk (STUDY 8, 13; AUDIT 9)

- FACT: every five minutes seven values are stored, and once a day a summary (SP-S130 to SP-S132; MD-30). Processor load, disk share and the two sizes describe the machine or its files; memory, threads and open files describe the measuring script itself (MD-01). The stored database size leaves out the second database (MD-03).
- FACT: a day without a usable value is stored as 0 (SP-S132; MD-04). INTERPRETATION: the drift alarm compares with 80 % of the highest earlier value, so a growing database gives a warning almost every day (SP-S133; MD-02).
- FACT: the disk monitor warns from 75 % and is critical from 86 %; then it removes the oldest tenth of the files in two folders that are older than two days, no database file. The only trace is the number in its message (SP-S001 to SP-S006; MD-33, MD-34).

### 4.7 The excursion run (STUDY 4.3; AUDIT 10)

- FACT: at 15:50 the run works out the best and worst price of each closed trade from one-minute candles, fetches a day's candles from the broker when none is stored, puts each trade into one of four classes and leaves a record, a heartbeat and, on a failure, an alert file (SP-S160 to SP-S164; XR-30 to XR-37).
- FACT: only the days of the entry and of the exit are looked at, and one stored candle is enough for a day (SP-S204). INTERPRETATION: a day in between is neither fetched nor missed (XR-01), and a gap can look like a very short trade (XR-02). The meaning of the values is A11's.

### 4.8 The evening check (STUDY 13; AUDIT 11)

- FACT: at 18:45 the System Manager runs twelve checks and sends one report each evening, by Telegram and as a file that becomes an e-mail. A violation makes it CRITICAL; warnings alone go out as INFO with the title "clean" (SP-S170, SP-S182, SP-S183; SM-30, SM-31, SM-03).
- FACT: loss, result and trades are taken by the day on which a trade was opened (SP-S172; SM-01). [refined: the check knows one cap for all trades, the trading program separate caps for delivery trades; SM-02]
- FACT: several lines stay green when their input is missing (SP-S171, SP-S172, SP-S175, SP-S181). [refined: nine cases, three of them only in the AUDIT: crashes found give no warning, two kinds of stuck trades are not named, and an unreadable log of check 9 reads as "no such events"; SM-05]
- FACT: a soft kill "for tomorrow" is cleared by the next day's start (SP-S184; A13 BK-03; SM-32, SM-33, SM-04).

### 4.9 The Control Tower (STUDY 9; AUDIT 12)

- FACT: at 17:05 on trading days the tower measures sizes and the disk, reads the security monitor's file, the jobs' heartbeats and end marks, the settings, the newest excursion record and the day's six stages, and turns what it finds into findings with a severity, a score and a band (CT-S001 to CT-S006, CT-S016 to CT-S019, CT-S024, CT-S025, CT-S032, CT-S036; TW-30 to TW-37).
- FACT: a finding is known by category, name and reason. It closes by itself only when its check ran; a person can acknowledge it by command (CT-S008, CT-S009, CT-S012; TW-32, TW-38). INTERPRETATION: when the reason holds a figure that changes, the finding becomes a new one and the acknowledgement is lost (CT-S011, CT-S022, CT-S028; TW-04).
- FACT: CRITICAL is sent on every run unless acknowledged, HIGH when new, the rest never (CT-S027; TW-34). A failed HIGH message is not repeated (TW-05).
- FACT: a check that fails leaves an ERROR line and no finding; for the six stages the stored word is then OK (CT-S020, CT-S049; TW-01, TW-02). INTERPRETATION: when every check fails and nothing is open, the day reads OK and HEALTHY (CT-S050).
- FACT: the tower expects a job from its minute on, without a margin [refined: the candle check, due at 17:00, has five minutes; TW-08]. One table is read by the dashboard; the other results have no reader but the tower's own page and message, and nothing removes them (CT-S041, CT-S042; A03 H-17, E-12).

### 4.10 The set-aside parts: study facts only, not audited (D-77)

What the STUDY says about these 202 files stays as its factual record (D-77, D4). It was not compared with any intent, and no result follows from it.

| Part | What the STUDY establishes, in one line | Where |
|---|---|---|
| Reports | the daily trade review (16:07, ten sheets) is made from the trading database; its check against the broker is always pending; the older daily report is retired | STUDY 4.2; RP file |
| List of screened symbols, trade journal | two daily outputs that no production program reads | STUDY 4.3; SP file |
| Dashboard | a separate web program that by its texts only reads: 75 addresses, 22 services, 33 pages, 22 screens; five control actions have no receiver in the snapshot | STUDY 11; DB and DP files |
| Old AI programs | the watchman, the log review and the three texts for a person store a model's answers; only the watchman's alert depends on an answer, and no answer changes a trade or a setting | STUDY 12; SP file |

## 5. Cross-topic boundaries

A15 owns how something is recorded, watched, reported and shown. The value, the decision and the stored record behind it stay with the topic that makes them: start, stop and threads A01; settings A02; database A03; broker and token A04; candles A05; signals A06 and A07; zones A08; capital and limits A09; orders A10; exits and the meaning of the excursions A11; day end and reconciliation A12; kill switch A13; alerts and their delivery A14; declared times, heartbeats and the officer A16; installation and security programs A17; daily values as used A18; tests A19; pre-flight A20 (STUDY 16; AUDIT 1.2; D-76, A1). No file changes its owner (FI-S010).

## 6. Refinements that the AUDIT made to the STUDY

The content of the STUDY's files is unchanged (Rama's decision on point P1, section 22.1; D-78). AUDIT 15 found no other statement of the STUDY on the examined files to be wrong.

**Points.** Of the STUDY's 144 points, 47 are answered in the AUDIT (15 of them in part) and 97 are set aside. Section 3 of the coverage ledger names for each point the record that answers it or the ground.

| No. | STUDY | Correction or addition | AUDIT | Applied in |
|---|---|---|---|---|
| 1 | DP-S118 | its reference to CT-S013 does not support what it says on processor and memory; the right support is the comment at CMB L120-127 with IS-060; the measurement stays HISTORICAL | 15, M-01 | here |
| 2 | DB-S154 | "a stored history of processor and memory does not exist" is not shown by CT-S013: the place for it exists (MD-30); whether a real value was ever stored is UNKNOWN / NOT ESTABLISHED | 15, M-02 | here |
| 3 | 17.1 | two of the 13 UNKNOWN items are missing in the list: CL-U011 and SP-U003 | 15, M-03 | section 8 |
| 4 | 3, last row of the table | 35 files and 6,836 lines, not 34 and 6,835; the totals are right | 15, M-04 | here |
| 5 | 5.1 | 207 of 473 log calls miss the trades file | LG-01 | 4.1 |
| 6 | 5.1 | 12 debug calls whose values are written nowhere | LG-02 | 4.1 |
| 7 | 5.1 | the cases in which the encoder fails | LG-03 | 4.1 |
| 8 | 6.1 | decisions without a record of their end | EV-02 | 4.2 |
| 9 | 6.1 | one of the folders that the hash leaves out holds the live feed, which can change what happens to a signal | EV-01 | 4.2 |
| 10 | 6.2 | three parts missing in the list and in the count | TL-01 | 4.3 |
| 11 | 13.3 | when the health page is asked during a day | HP-02 | 4.5 |
| 12 | 13.1 | restart loops, which the probe mostly takes for "active" | HP-01 | 4.5 |
| 13 | 13.1 | separate caps for delivery trades | SM-02 | 4.8 |
| 14 | 10.2 | three more green lines without good input | SM-05 (4), (7), (9) | 4.8 |
| 15 | 9.1 | the missing margin for a job at work | TW-08 | 4.9 |

## 7. The existing technical records (Document 08, section 9)

The five existing legacy technical records (`00_EXISTING_LEGACY_TECHNICAL_RECORDS/`) stay unchanged. Document 08, section 9 asks each topic to record, with evidence, statements of theirs that Phase 1 finds wrong. The check was made on 27-Dec-2026 for this record and for the 28 examined files only. It adds no finding, and no finding rests on these records. They describe another copy of the system (commit `e7bf477` with an uncommitted change set) and a testing machine. "01", "02", "03" and "03A" are the numbers of the files.

**Agreement.** The passages that name one of the 28 files were listed by program and read. Apart from the rows below, and from passages that earlier topics corrected already (A13 on 02 L3192 and L3438; A14 on 02 L3211 and L3216; A16 on heartbeats, 02 L2480; A17 on the dashboard's unit file), no wrong statement about them was found. The manual index marks its chapter on reports, audit, evidence and logging as not started (L52).

| Record and line | What it says | What the baseline shows | Evidence |
|---|---|---|---|
| 02 L415 (`core.logger`) | "every module calls get_logger(__name__)" | wrong: outside the tests, the dashboard and the module itself 37 program files make a logger with the library's own call, 31 of them only so, among them the three programs of the tower that log | text search of 27-Dec-2026 |
| 02 L420 (`SafeJSONEncoder`) | an "encoder that never raises" | wrong for an array with more than one number and for a key that is not a plain value | LG-03 |
| 02 L316; 01 L141 (effect telemetry) | it proves that each unit of the list was built and acted; "a composition-root census of which side-effecting units exist"; imported "by nine managers" | incomplete: three parts that MAIN builds are in neither the list nor the count. Wrong number: 29 program files besides MAIN use it (02 L318 itself lists 33 importers, tests included) | TL-01, TL-31 |
| 02 L352 (`core.evidence_contract`) | a record "for every signal decision" | incomplete: two kinds of ended signals leave none | EV-02 |
| 02 L284 (`core.daily_stats`) | used by the A18 recorder "and sr_shadow.pipeline" | wrong for the baseline: it holds no `sr_shadow`; the recorder is the only production caller | CL-S051 |
| 02 L2809 (`capture_metrics_baseline`) | it samples "host/process health" and compares with the historical maximum "for drift alerting" | incomplete: memory, threads and open files are those of the measuring script; the database size leaves out the second database; of the four drift tests the disk's is switched off, and those for load and memory give nothing without the library that the package list does not name | MD-01, MD-02, MD-03 |
| 02 L3057 (`gemini_data_integrity_check`) | exit code "0 CLEAN" | incomplete: code 0 and CLEAN also when nothing was compared, which the committed schema always gives | CC-01; SP-S072 |
| 02 L3330 (`reconstruct_excursions`) | missing candles are fetched "when needed", and a vanished trade makes the run fail | incomplete: only the days of the entry and the exit are looked at, and one candle is enough for a day | XR-01, XR-02 |
| 02 L2352 (`control_tower.health`) | an accepted known issue "cannot pin the score" | incomplete: when the figure in its text changes, the finding is new, open and counted again | TW-04 |
| 02 L2431 (`control_tower.size_logger`) | "Control Tower Phase 1a cron job" | wrong for the baseline: it has no line in the schedule; the tower's runner calls it as its first step | CT-S032, CT-S036 |
| 02 L3524, L3532 | `scripts.check_vm_state` and `ops.control_tower.cli` are listed as not mapped | incomplete: both are tools that a person starts; one can change trades and orders, the other acknowledges findings | SP-S120, SP-S121; CT-S008 |

**Unknowns of those records that A15 now answers, for the committed files.** Which process the metrics describe (02 L2821): for memory, threads and open files the script's own (MD-01). Whether anything asks `/metrics/prometheus` (02 L3186): no program of the snapshot (SP-S094). Whether the time from 16:00 to 17:35 is watched by anything else (02 L3205): no (HP-03). Whether the list of covered files still agrees (02 L364): yes, 110 names (EV-34). Whether the mode is set before the check of the parts, and what a crash day leaves (02 L329): yes (MAIN L2585, L4244); no count (TL-33). Whether the thresholds of the disk monitor are changed in the schedule (02 L2928): no, its line gives no arguments (CRON L49). Whether the queue of the logger was ever full (02 L425) stays UNKNOWN / NOT ESTABLISHED (LG-10).

## 8. What the STUDY and the AUDIT could not establish

The STUDY's 13 UNKNOWN items. Eight are held by the AUDIT's seven UNKNOWN records (section 12), four of them for the examined files only; five belong to set-aside files and stay as the STUDY states them.

| Item | What is not established | Held by |
|---|---|---|
| CL-U001 | whether records still in the queue at the end of the program were written | LG-10 |
| CL-U010 | whether evidence files were written, with how many rows and in which states, and whether the CRITICAL message was ever sent | EV-10 |
| CL-U011 | whether a count of acts was ever written, what it said, and whether anybody read it | TL-10 |
| SP-U001 | whether any of the six programs that ask the old AI ran, what a model answered, whether it was right, and whether an alert followed | CC-10, in part; set aside: the five other programs that ask the AI (D3, D6) |
| SP-U002 | whether any of the declared jobs ran, when, with which result, and whether its message or file was seen | XU-10, in part; set aside: the declared jobs of the set-aside programs (D2, D3, D6) |
| SP-U003 | whether the outside monitor of the health page existed; who or what started the watchman | HP-10, in part; set aside: who started the watchman (D6) |
| CT-U001 | whether the tower ever ran, what it found, and whether a person read its pages | TW-10 |
| FI-U001 | everything that only the machine, the accounts, the browser or the model service could show | XU-10, in part; set aside: pages, workbooks and answers of the AI (D1, D2, D6) |
| DB-U001 | whether the dashboard was installed and running, in which version and with which local settings, and what a page showed | the STUDY; set aside (D-77, D1) |
| DP-U001 | how the pages look and behave in a browser | the STUDY; set aside (D-77, D1) |
| DP-U002 | whether the pages were served, and what a table without a writer held | the STUDY; set aside (D-77, D1) |
| RP-U001 | whether the retired daily report ran by hand after 29-Aug-2026, and which workbooks existed | the STUDY; set aside (D-77, D2) |
| RP-U002 | whether the trade review ran on the declared days, what its files said, and whether anybody opened them | the STUDY; set aside (D-77, D2) |

The AUDIT's own limits (AUDIT 19.2): no occurrence of any finding is established; nothing was run; the behaviour of Python's library, SQLite, git and the service manager is taken from their published texts; a legacy text that names none of the examined files, functions, settings or tables could have been missed.

---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison** of the 28 examined files, function by function, with the intended behaviour in the legacy sources: locked decisions, comments, commit messages, operator documents, notes and tests. Every source is HISTORICAL; where sources differ, no side is chosen (AUDIT 1.4, 1.5, 3).
- **Results:** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED. "Minor": the case changes no order, exit, close, stored status, capital figure or alert, and the program still does what it is there for. "Latent": the case needs an input, setting, wiring or event other than the committed or documented ones (AUDIT 1.5).
- **Effort and check:** AUDIT 1.4 and 20.1 state which parts were first read at high effort and then again at xhigh, and what each check and each of the four revisions changed.

### 9.2 Totals

Counted again by program for this record; equal to AUDIT 19.1.

| Unit | ISSUE | of these KNOWN DEFECT (provisional) | contested | minor | latent | UNKNOWN | MATCH |
|---|---:|---:|---:|---:|---:|---:|---:|
| LG | 3 | 0 | 0 | 2 | 1 | 1 | 9 |
| EV | 3 | 0 | 0 | 2 | 2 | 1 | 7 |
| TL | 2 | 0 | 0 | 1 | 1 | 1 | 5 |
| CC | 1 | 0 | 0 | 0 | 0 | 1 | 4 |
| HP | 6 | 0 | 0 | 3 | 1 | 1 | 9 |
| MD | 4 | 1 | 0 | 1 | 0 | 0 | 5 |
| XR | 2 | 1 | 0 | 0 | 1 | 0 | 8 |
| SM | 6 | 1 | 0 | 1 | 2 | 0 | 10 |
| TW | 8 | 1 | 1 | 0 | 3 | 1 | 10 |
| XU | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| **Total** | **35** | **4** | **1** | **10** | **11** | **7** | **69** |

The four provisional KNOWN DEFECTs and the contested one are among the 35 ISSUE records; a record can be minor and latent at once.

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On 27-Dec-2026 Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only what is committed at `f01d603e`. All checks passed; six deliberate errors were each detected. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 42 record blocks and 69 MATCH rows against AUDIT 2.1 and 19.1, by unit | agree |
| C2 | the 42 rows of the Audit Findings Register against the record blocks, cell by cell, with their 252 "AUDIT line" references | agree |
| C3 | the seven groups: each ISSUE once; T3 for all 35 in the register's text, rows and entries | agree |
| C4 | the 13 entries A15-01 to A15-13: all fields of Document 05, section 11.2, each OPEN; the list and figures in the Topic Completion Register | agree |
| C5 | the 144 points and 13 UNKNOWN items: each once in the coverage ledger; the records named there exist | agree |
| C6 | the 437 earlier items: one treatment each; the 31 earlier register entries whose Owner names A15, in both registers | agree |
| C7 | every statement, point, UNKNOWN item and intent source that is cited | exists; all 92 sources are used |
| C8 | the six conflicts against the entries of their findings | agree |
| C9 | the 230 files and 82,867 lines of the coverage ledger, 28 examined and 202 set aside | agree |
| C10 | the 17 topic files against the commits that ChatGPT verified | unchanged |
| C11 | AUDIT 16 against the Owner fields of the records, in both directions | agree |
| C12 | 308 line references of the records | lie inside the baseline files |

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6; AUDIT 1.5). A record is a KNOWN DEFECT only when all four hold: (a) the code has a mechanism for the case; (b) it fails for certain whenever the case occurs; (c) the code or a source says that it handles the case, and the case can arise under the documented set-up; (d) the outcome contradicts every source found.

### 10.1 Given: 4, provisional; the label is OPEN

"Provisional" says nothing about whether the case ever occurred. Rama left all four labels OPEN, so none is final. Each record is an ISSUE in any case.

| Record | Finding | For the label, as put to Rama | Against it | Entry |
|---|---|---|---|---|
| MD-01 (L-1), memory value only | Three of the seven sampled metrics (memory, threads and open files) describe the measuring script itself, neither the machine nor the trading program | The old texts name memory as a health figure of the system, and one of them names the question "is the process leaking memory", which the stored figures cannot answer. The stored value is no memory figure of the system and cannot show such a leak for any process. | The text does not say which process it means. The AUDIT holds that the result does not depend on it. | A15-08 |
| XR-01 (L-2) | For a trade held over three or more trading days the days in between are neither fetched nor missed, and the result is stored as complete | Every source found speaks of the best and worst price "during trade", so of the whole trade. | The fetch mechanism exists, but it does not enumerate or check the intermediate trading days. The issue may therefore be viewed as an omitted coverage step rather than a failed step. | A15-09 |
| SM-01 (L-3) | The evening check takes a trade only by the day it was opened, so a position held overnight never has its result in any evening report, and its loss does not count against the day's limit | The old text wants the result of the "trades closed today", worked out in the same way as the running program does it. | The day of the opening could have been chosen on purpose. No source for such a choice was found. | A15-10 |
| TW-01 (L-4) | When the check of the day's six stages fails, the control tower stores and shows the stages as OK | The old text wants that a check "that errored" never makes a finding look settled, and that a source without data is shown as "unavailable". | The case needs a damaged or incomplete database. An earlier record (A03 Y-03) shows a documented way to it. | A15-11 |

### 10.2 Contested: 1, not given, OPEN

TW-04 (KD-1, group G4; A15-12): "A finding whose text holds a figure becomes a new one when the figure changes: the message is sent again and a person's acknowledgement is lost". AUDIT 17.2: a person's `ack` is meant to stop the message of a known condition; when the text of the finding holds a figure that changes, the message comes again. If the promise of `ack` counts: KNOWN DEFECT (provisional). If the identity of a finding counts, which the same documents build from type, name and reason: no label. Rama chose neither reading.

### 10.3 Considered and not given: 30

Each of the other ISSUE records names the condition that fails.

## 11. The 35 ISSUEs by unit

Finding, result, severity text and owner are the AUDIT's words. None establishes that the case occurred on the machine. The treatment of every row is OPEN (T3; section 18); "Open" names the register entries that bear on it.

**LG, Log files (AUDIT 4.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| LG-01 | 207 of the 473 log lines of the trading program that name a trade, a signal or an order do not reach the trades file, because they carry the identifier only in their text or under another name | ISSUE | whoever follows a trade in the trades file does not see its square-off at the end of the day, its forced exit, its missed fills or why its signal was refused. No order or state changes. | A15 (the file and its rule); the callers' topics A06, A07, A09 to A13 (their lines) | G7: A15-07 |
| LG-02 | The debug file does not print added fields, and at 12 debug lines the values stand only there, so they are written nowhere | ISSUE, minor | minor: diagnosis only. | A15 (the form); A04, A09, A10 (the calls) | G7: A15-07 |
| LG-03 | The encoder that is never to lose a line fails for an array with more than one number, which it names, and for a key that is not a plain value | ISSUE, latent, minor | none shown. | A15 | G7: A15-07 |

**EV, Evidence records (AUDIT 5.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| EV-01 | The fingerprint of the code leaves out folders "because none of them can change a signal's outcome", but the live feed in one of them can | ISSUE, minor | minor: two rows with one fingerprint need not come from the same code. No decision reads it. | A15 | G7: A15-07 |
| EV-02 | Two kinds of ended signals leave no evidence of their end: a duplicate at the parked retest, and a signal that fails by an unexpected error before it is sent | ISSUE, latent in part, minor | minor: the evidence shows fewer ends than the database. The database row and an ERROR line remain. | A15 (contract); A06, A08 (places) | G7: A15-07 |
| EV-03 | The count of failures "of the day" lives in memory, so after a restart on the same day it starts again | ISSUE, latent | one more message on a day with a restart and a failure, which errs on the safe side. | A15 | G4: A15-04 |

**TL, Counts of acts and daily values (AUDIT 6.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| TL-01 | Three parts built by MAIN after the list was frozen are not in it and do not report themselves, among them the daily square-off of the intraday positions | ISSUE | a day on which the intraday square-off of 15:07 and 15:10 never acted would not show in the count. Other traces of that part (its alerts, its log lines) are A12's and A14's. | A15 (mechanism); A02 (list); A01 (MAIN); A12 (the square-off) | G3: A15-03 |
| TL-02 | Daily values (DST): a candle without a time is let through, although the text says it is left out; the header names a program that does not exist | ISSUE, latent, minor | minor: none today; the values go into A18's records only. | A15 (the file); A18 (the records) | G6: A15-06 |

**CC, The check of the candles (AUDIT 7.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| CC-01 | The check says CLEAN when it compared nothing | ISSUE | the only declared check of the candles against the broker gives a clean result without having looked. No trading decision reads it. | A15; A05 (candles) | G1: A15-01 |

**HP, Health page and probes (AUDIT 8.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| HP-01 | The liveness probe takes a program that hangs, and mostly also a restart loop, for a living service | ISSUE | the program can be without effect for a whole trading day while the probe says ALIVE. A loop at 09:14 is met by the pre-flight, which asks `/health` once. HISTORICAL: a loop of more than 240 restarts on 18-Jun-2026, for a code that no longer restarts. | A15; A17 (the unit), A04 (the watcher) | G3: A15-03 |
| HP-02 | The health page turns bad when a core thread dies, but after the pre-flight (09:14, and once more after a restart before 09:20) no program asks it | ISSUE | a thread that dies during trading (exits, reconciliation, square-off) stands on a page that nobody opens. The order monitor's own stop is also shown by the kill switch. | A15; A01 (the threads on the page) | G3: A15-03 |
| HP-03 | From 16:00 to 17:35 nobody watches the trading service, although the note asked for the longer watch after the first week | ISSUE | if the program dies after the last look, the evening work inside it (watchlist capture, reconciliation) is missing without a word. Whether the look at 17:10 was made is UNKNOWN. | A15; A16 (the job's times) | G3: A15-03 |
| HP-04 | The figures of the health service follow different groups of trade states | ISSUE, minor | display only; the pre-flight prints one of the figures and decides nothing by it. | A15 | G2: A15-02 |
| HP-05 | The alarm says that no kill is stored also when the kill switch could not be read | ISSUE, latent, minor | a wrong hint to the person who looks for the cause. | A15 | G5: A15-05 |
| HP-06 | The tool's "Total open" can never say more than 15 | ISSUE, minor | a person who asks for the open positions gets a wrong number; `--health` beside it counts all rows. | A15 | G6: A15-06 |

**MD, Metrics and disk (AUDIT 9.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| MD-01 | Three of the seven sampled metrics (memory, threads and open files) describe the measuring script itself, neither the machine nor the trading program | ISSUE; KNOWN DEFECT (provisional), memory value only | a memory leak, a growing number of threads or of open files, of the machine or of the trading program, is never seen in these figures. | A15; A17 (the package list) | G6: A15-06, A15-08 |
| MD-02 | The drift alarm warns about the size of the database on almost every day and about nothing else | ISSUE | a daily warning without a message teaches the reader to pass it over. The list of expected alarms does not name it. Whether it came each day is UNKNOWN. | A15 | G4: A15-04 |
| MD-03 | The stored size of the database leaves out the second database | ISSUE, minor | the growth of the larger data is not in the metrics; the disk monitor still sees the whole disk. | A15 | G6: A15-06 |
| MD-04 | A day without a usable value is stored as 0, and a day without any sample ends as a success | ISSUE | the stored heartbeat says SUCCESS for a day without a daily row, and 0 % load reads like a measured value; five-minute samples that failed for a whole day are not reported by their summary. | A15 | G1: A15-01 |

**XR, The excursion run (AUDIT 10.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| XR-01 | For a trade held over three or more trading days the days in between are neither fetched nor missed, and the result is stored as complete | ISSUE; KNOWN DEFECT (provisional) | the stored best and worst price of delivery trades can be wrong without a sign, and they are meant for judging exits and targets. Whether such a trade was stored: UNKNOWN. | A15 (the run); A11 (the meaning and use of the values) | G2: A15-02, A15-09 |
| XR-02 | One stored candle makes a day complete, and a gap in the candles is called a trade shorter than a minute | ISSUE, latent | a failed input can look like a property of the trade; nobody tries again. | A15 | G1: A15-01 |

**SM, The evening check (AUDIT 11.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| SM-01 | The evening check takes a trade only by the day it was opened, so a position held overnight never has its result in any evening report, and its loss does not count against the day's limit | ISSUE; KNOWN DEFECT (provisional) | the second look at the daily loss limit, the P&L line, the hit rates and the comparison with yesterday are wrong on every day on which such a position closes. The running program's own limit is not touched. | A15 | G2: A15-02, A15-10 |
| SM-02 | The evening check knows one cap for all trades; the running program has separate caps for delivery trades, so the check can report a violation that was allowed and miss one that was not | ISSUE | a false alarm of the highest level, or a broken delivery cap without a word. | A15 (the check); A09 (the rule of the caps) | G2: A15-02 |
| SM-03 | An evening report with warnings goes out as "System Manager EOD — clean", and three of its warnings concern files that nothing declared is sure to make | ISSUE | with a warning every evening, the operator has no sign in the title for the evening on which a real one is added. | A15 | G5: A15-05 |
| SM-04 | The report says "SOFT_KILL triggered for tomorrow" before anything is set, and says it too when nothing is set | ISSUE, latent | small beside A13 BK-03, by which the kill never lasts to the next day's trading anyway. | A15 | G5: A15-05 |
| SM-05 | Several lines of the evening report stay green when their input is missing, or when what was found is not good | ISSUE | the evening on which the system did not work at all can look like a quiet day. The officer's report five minutes later names missing jobs. | A15 | G1: A15-01 |
| SM-06 | "See the saved report for the full list" points to a list that is not there | ISSUE, latent, minor | the operator has to list the files by hand. | A15 | G5: A15-05 |

**TW, The Control Tower (AUDIT 12.1)**

| ID | Finding | Result | Severity or impact | Owner | Open |
|---|---|---|---|---|---|
| TW-01 | When the check of the day's six stages fails, the control tower stores and shows the stages as OK | ISSUE; KNOWN DEFECT (provisional) | on the day on which candles or the store are damaged, the page says that all stages are fresh. | A15 | G1: A15-01, A15-11 |
| TW-02 | A check that fails, or gets no usable input, leaves no finding, so the day can end as OK and HEALTHY | ISSUE | silence means "nothing found" or "nothing checked", and the operator cannot tell which. | A15 | G1: A15-01 |
| TW-03 | A trading day without a signal, an order or a fill gives HIGH findings and a message, while a single one in the morning makes the stage OK for the whole day | ISSUE | an alarm on quiet days; a feed that dies in the morning is not found here. | A15 | G4: A15-04 |
| TW-04 | A finding whose text holds a figure becomes a new one when the figure changes: the message is sent again and a person's acknowledgement is lost | ISSUE; KNOWN DEFECT contested | repeated messages, a history that cannot say since when a condition lasts. | A15 | G4: A15-04, A15-12 |
| TW-05 | A HIGH finding is marked as known before its only message is sent; when the message fails, it is never sent again | ISSUE, latent | a missed critical job, a failed excursion run or a disk above 85 % stays on the page only. | A15 (what is handed over); A14 (the level) | G4: A15-04 |
| TW-06 | The first line of the message is milder than the findings below it | ISSUE | the reader who stops at the first line takes a serious finding for none. | A15 | G5: A15-05 |
| TW-07 | A file that disappears while folders are measured can end the run before any check, or after all of them as FAILED | ISSUE, latent | one day without a check. The FAILED heartbeat remains, and the officer reports it at 18:50. | A15 | G1: A15-01 |
| TW-08 | A job that is still at work when the tower looks is listed as missed, and the candle check has only five minutes | ISSUE, latent | a false "missed" on the page and in the stored state of the day. | A15 (the tower); A16 (the declared times) | G4: A15-04 |

**Findings that belong together** (AUDIT 14; INTERPRETATION, no further finding): a check says "in order" without having looked (CC-01, XR-01, XR-02, HP-01, MD-04, SM-05, TW-01, TW-02); a right sign that nobody sees (HP-02, HP-03, LG-01, TW-05, MD-01); an alarm that comes on quiet days or again and again (MD-02, SM-02, SM-03, TW-03, TW-04, TW-06, TW-08); two places with two rules for one thing (SM-01, HP-04, SM-02, MD-03, TL-01); a text that says more than is done (SM-04, SM-06, HP-05, HP-06, TL-02, EV-01).

**The 69 MATCH records** stand in the AUDIT (sections 4.2 to 13.2) and are not entered in the Audit Findings Register: LG-30 to LG-38, EV-30 to EV-36, TL-30 to TL-34, CC-30 to CC-33, HP-30 to HP-38, MD-30 to MD-34, XR-30 to XR-37, SM-30 to SM-39, TW-30 to TW-39, XU-30 to XU-31.

## 12. The UNKNOWN / NOT ESTABLISHED records

Seven, without treatment. They are in the Audit Findings Register.

| ID | What is not established | Why, and what would settle it | Owner |
|---|---|---|---|
| LG-10 | Whether log records were lost at the end of the program or by a full queue | CL-U001, CL-S009, CL-S012, CL-S091 to CL-S093. | A15; A01 (the end of the program) |
| EV-10 | Whether evidence was ever written on a machine, and who was to read it | CL-U010, CL-S031. Missing: the machine's folder, and any deployment after 11-Sep-2026 (A17). | A15; A17 (deployment) |
| TL-10 | On which days a count was written, what it said, and whether a person read it | CL-U011, CL-S045. Missing: the system log files of the trading days. | A15 |
| CC-10 | Whether the check ever compared a candle, and what it reported | SP-U001 (its part on this program), SP-S072. Missing: the reports of `reports/integrity/`, the machine's database. | A15 |
| HP-10 | Whether a monitor outside the machine ever asked the health page | SP-U003 (its part on the watchman is set aside, D-77). Missing: the account of the outside service; the machine's logs. | A15 |
| TW-10 | Whether the tower ran on the days of 2026, what it found and whether a person used its pages and acknowledgements | CT-U001. Missing: the tables, the pages, the log of the job. | A15 |
| XU-10 | Whether the declared jobs of the audited programs ran, with which result, and whether a person saw what they gave out | SP-U002, FI-U001 (their parts on the audited programs). Missing: end marks, heartbeats, logs, reports and messages of the machine; none is in the snapshot. | A15 |

## 13. Conflicts between the intent sources

Six places where the legacy sources differ (AUDIT 17.3). No side is chosen and none is treated as resolved. Whether they get entries of their own is OPEN (R-1, A15-13); each stands with its two sides in the entry of its finding's group. The conflict about how long log files live stays with A03 E-45.

| ID | The two sides | Finding | Its group and entry |
|---|---|---|---|
| IC-01 | the cap of positions is "PORTFOLIO-wide", against delivery caps that are the delivery book's own (IS-075) | SM-02; A09-Q-07 (open) | G2, A15-02 |
| IC-02 | `ack` suppresses the message (IS-077), against an identity that includes the changing text (IS-079) | TW-04 (KD-1) | G4, A15-04 |
| IC-03 | every stage without a row after its time is MISSING (IS-077, IS-078), against stages that can be "LEGITIMATELY absent" (IS-080, said for days without trading only) | TW-03 | G4, A15-04 |
| IC-04 | "external uptime monitors" read the health page (IS-047, IS-049), against a page that answers on the machine itself only (IS-048) | HP-02, HP-10 | G3, A15-03 |
| IC-05 | code 0 means CLEAN (IS-039), against tests that want 0 when nothing could be compared (IS-040) | CC-01 | G1, A15-01 |
| IC-06 | code 0 is "clean" and code 2 "warnings only" (IS-068), against the rule that only a violation raises the level, so that a report with warnings goes out as INFO like a clean one (IS-072) | SM-03 | G5, A15-05 |

## 14. Questions about the intent

The AUDIT needed none to classify a record (AUDIT 17.1).

## 15. Cross-topic handoffs

### 15.1 The inherited items

The STUDY's three PI files list what the closed topics leave with A15: 269 owner-row items of 16 topic records, 14 items of A11's hand-off rows, 60 rows of the Audit Findings Register, 114 records by Owner text and 31 register entries. The groups overlap and are never added up (PI-S001 to PI-S006).

- The coverage ledger (section 4) treats their 437 rows one by one: 220 examined, 63 in part, 151 set aside, 3 without a side in A15's programs. The AUDIT looked again at 52 of the 79 rows that the STUDY had marked for a new look; the other 27 lie in set-aside files.
- Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13). None was raised again, contradicted or closed.
- **The 31 register entries** whose Owner names A15 were not asked again: A01-17, A01-21, A03-08, A03-10, A03-11, A03-12, A03-17, A03-19, A03-20, A03-22, A03-40, A03-41, A03-42, A03-48, A03-51, A04-01, A04-28, A04-35, A05-11, A05-15, A05-17, A05-18, A05-19, A05-50, A05-51, A05-53, A05-54, A05-55, A06-04, A07-30, A08-03. A09-Q-07 (caps for delivery trades) stays open under A09.

### 15.2 What A15's records touch in other topics

From AUDIT 16: topics to which a record's Owner field gives a part. It changes no record of that topic.

| Topic | Records with a part for it |
|---|---|
| A01 | LG-10, TL-01, HP-02 |
| A02 | TL-01 |
| A04 | LG-02, HP-01 |
| A05 | CC-01 |
| A06 | LG-01, EV-02 |
| A07 | LG-01 |
| A08 | EV-02 |
| A09 | LG-01, LG-02, SM-02 |
| A10 | LG-01, LG-02 |
| A11 | LG-01, XR-01 |
| A12 | LG-01, TL-01 |
| A13 | LG-01 |
| A14 | TW-05 |
| A16 | HP-03, TW-08 |
| A17 | EV-10, HP-01, MD-01 |
| A18 | TL-02 |

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (26-Dec-2026, D-76):** A14's working method, the reading depth of ChatGPT's direction, no helpers.
- **Scope of the AUDIT (27-Dec-2026, D-77):** the existing dashboard, reports, five report scripts and old AI programs are set aside.
- **STUDY and AUDIT (27-Dec-2026):** committed as DRAFT after ChatGPT's reviews, each commit on Rama's approval (Topic Completion Register, entry A15).
- **Issue discussion (27-Dec-2026; step 8):** one combined issue sheet, passed by ChatGPT, no answer preselected. Rama answered: "I prefer to answer all questions in phase-2 only, So now mark all questions as "OPEN"". Claude read the answers back and pointed out that T3 differs from A14's T1; Rama confirmed ("YES, ALL CORRECT."; "T3 is intentional. Do not change the group treatment to T1."). The registers hold the result (`f01d603e`). Sheet, reviews and answers are not kept (D-17).
- **Approval of the package (27-Dec-2026, D-78):** after ChatGPT's review of the package (PASS, no required and no minor point) Rama approved it, with option (a) on P1 and P2 (section 22.1). The approval accepts no underlying finding or interpretation and decides no treatment, label or reading: everything in section 19 stays OPEN.

## 17. Rama's statements about the legacy system

None was given on what the old system was meant to do, and none is inferred. Rama's wishes for the new system (a new GUI, reports from it, ChatGPT as the only AI) are Phase 2 inputs and are recorded in D-77.

## 18. The treatments: all OPEN

**T3 for all seven groups, with no exception.** All 35 findings stay visible as OPEN, and their treatment is decided in Phase 2. T3 is no agreement to a treatment and no agreement to carry the findings forward. "OPEN answers do not erase, close or downgrade findings."

The last column is ChatGPT's recommendation for the new system, word for word from the Open Issues Register. Rama accepts it as an **input for Phase 2 consideration only, NOT APPROVED**; it answers nothing about the old system.

| Group | Findings | Rama's answer | Entry | Input for Phase 2 consideration only, NOT APPROVED (ChatGPT) |
|---|---|---|---|---|
| G1. Checks that say "in order" without having looked | CC-01, MD-04, XR-02, SM-05, TW-01, TW-02, TW-07 | T3, OPEN, no exception | A15-01 | "For the new system, distinguish a successful check, a failed check and a check that could not be completed or had insufficient input. Record expected and actual coverage. Partial coverage, stale data and missing input must not be reported as clean. A failure in the checking process must not become an empty result treated as success. Define the detailed rules in Phase 2." |
| G2. Trades that are held over days, and groups of trades that are counted in different ways | XR-01, SM-01, SM-02, HP-04 | T3, OPEN, no exception | A15-02 | "In Phase 2, establish consistent definitions for trade lifecycle, open positions, trades closed today, realised results, daily limits and the populations used by reports and monitoring. Attribute a closed trade's result consistently to its close date. Multi-day analysis should cover the full relevant trade interval or explicitly report missing data. Distinguish pending, open, closing, closed, rejected and cancelled states where they affect a metric. Keep the unresolved A09-Q-07 delivery-cap question open; A15 must not decide it." |
| G3. Who watches the trading program | HP-01, HP-02, HP-03, TL-01 | T3, OPEN, no exception | A15-03 | "Provide independent, effective monitoring of actual progress and critical component health, not merely confirmation that a process exists. Cover the full period in which the system has work to perform, including post-market work where applicable. Detect hangs, restart loops, failed critical threads and missing scheduled work. Make monitoring coverage explicit and verifiable when components are added or changed. Phase 2 should decide the architecture; do not prescribe a particular watcher or deployment design now." |
| G4. Alarms that come too often, or only once | MD-02, TW-03, TW-04, TW-05, TW-08, EV-03 | T3, OPEN, no exception | A15-04 | "Distinguish normal quiet periods from missing or failed input. Give findings stable identities independent of changing measurements, with a clear lifecycle for active, acknowledged, escalated, resolved and closed conditions. Acknowledgement must not erase history or suppress material worsening. Record notification attempts, delivery outcomes and retries reliably and idempotently. Allow an appropriate execution/grace period before declaring a job missed. Preserve daily escalation counters across restarts, or otherwise preserve the correct daily state." |
| G5. Titles and texts that say something else than what is so | SM-03, SM-04, SM-06, TW-06, HP-05 | T3, OPEN, no exception | A15-05 | "Messages, reports and status pages should state only what is known and what has actually happened. The headline should reflect the most serious active condition, and detailed findings must not contradict it. Do not report a requested action, such as a kill or pause, as completed until its outcome is confirmed. Show unknown or unreadable state as unknown, not as a reassuring negative. References to supporting reports should lead to the complete record." |
| G6. Figures that do not measure what their name says | MD-01, MD-03, HP-06, TL-02 | T3, OPEN, no exception | A15-06 | "Give every metric a clear definition: what it measures, which entity or process it describes, its unit, source and observation time. Keep missing or unavailable measurements distinct from zero and record an appropriate status or reason. Aggregates must include the complete underlying population; a screen's row limit must not be reported as the true total. Phase 2 should establish which metrics are operationally meaningful for the new system." |
| G7. Log files and evidence records with gaps | LG-01, LG-02, LG-03, EV-01, EV-02 | T3, OPEN, no exception | A15-07 | "Use structured, consistently named identifiers and fields so a signal, order and trade can be traced across their lifecycle without relying on free text. Validate supported values during log serialization and storage, and handle failures without silent loss. Record each signal's terminal outcome durably and idempotently, with sufficient provenance to identify the decision-affecting code and configuration. Leave the exact evidence schema, retention and storage design to Phase 2." |

---

## Part D — Unresolved items

## 19. The open items: A15-01 to A15-13

The Open Issues Register holds the full text and governs. The same for all thirteen:

- **Raised with Rama:** 27-Dec-2026, on the combined issue sheet; answered OPEN; read-back confirmed the same day.
- **Owner:** Rama decides; Claude records.
- **Next action:** none before Phase 2, in which Rama prefers to decide; each changes only by a later decision of Rama's in the Decision Register (D-13).

| Entry | Subject | Question | Impact | Evidence | Status |
|---|---|---|---|---|---|
| A15-01 | G1 | What treatment do the 7 findings of G1 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records CC-01, MD-04, XR-02, SM-05, TW-01, TW-02, TW-07 | T3: treatment OPEN |
| A15-02 | G2 | What treatment do the 4 findings of G2 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records XR-01, SM-01, SM-02, HP-04 | T3: treatment OPEN |
| A15-03 | G3 | What treatment do the 4 findings of G3 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records HP-01, HP-02, HP-03, TL-01 | T3: treatment OPEN |
| A15-04 | G4 | What treatment do the 6 findings of G4 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records MD-02, TW-03, TW-04, TW-05, TW-08, EV-03 | T3: treatment OPEN |
| A15-05 | G5 | What treatment do the 5 findings of G5 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records SM-03, SM-04, SM-06, TW-06, HP-05 | T3: treatment OPEN |
| A15-06 | G6 | What treatment do the 4 findings of G6 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records MD-01, MD-03, HP-06, TL-02 | T3: treatment OPEN |
| A15-07 | G7 | What treatment do the 5 findings of G7 receive: T1 (agree, carry forward as an input for Phase 2), T2 (agree, do not carry forward) or T3 (leave OPEN)? | The findings stay visible as OPEN; no result, label or owner of the AUDIT changes | AUDIT records LG-01, LG-02, LG-03, EV-01, EV-02 | T3: treatment OPEN |
| A15-08 | L-1 | Is the provisional KNOWN DEFECT label of MD-01 (memory value only) accepted, rejected or left OPEN? | The label only; MD-01 stays an ISSUE in any case | AUDIT record MD-01; section 10.1 | OPEN; the label stays provisional |
| A15-09 | L-2 | Is the provisional KNOWN DEFECT label of XR-01 accepted, rejected or left OPEN? | The label only; XR-01 stays an ISSUE in any case | AUDIT record XR-01; section 10.1 | OPEN; the label stays provisional |
| A15-10 | L-3 | Is the provisional KNOWN DEFECT label of SM-01 accepted, rejected or left OPEN? | The label only; SM-01 stays an ISSUE in any case | AUDIT record SM-01; section 10.1 | OPEN; the label stays provisional |
| A15-11 | L-4 | Is the provisional KNOWN DEFECT label of TW-01 accepted, rejected or left OPEN? | The label only; TW-01 stays an ISSUE in any case | AUDIT record TW-01; section 10.1 | OPEN; the label stays provisional |
| A15-12 | KD-1 | Which reading of TW-04 counts: the identity of a finding (no label) or the promise of `ack` (KNOWN DEFECT, provisional)? | The label only; TW-04 stays an ISSUE in any case | AUDIT record TW-04 and section 17.2; section 10.2 | OPEN; neither reading chosen |
| A15-13 | R-1 | Do the six conflicts IC-01 to IC-06 get entries of their own? | Their visibility only; each stands in the entry of its finding's group | AUDIT 17.3; section 13 | OPEN; no separate entry made or refused |

**Recommendations for A15-08 to A15-13** (ChatGPT's, word for word from the register; inputs for Phase 2 consideration only, NOT APPROVED; those for A15-01 to A15-07 stand in section 18):

| Entry | Subject | Recommendation |
|---|---|---|
| A15-08 | L-1 | "For the new system, define each health metric's measured subject precisely (host, service, process or component), and collect it from a source capable of measuring that subject. Keep unavailable measurements distinct from valid readings. Do not infer a final legacy KNOWN DEFECT label now." |
| A15-09 | L-2 | "For the new system, define the required coverage interval for trade excursion analysis and verify that all relevant trading days and required price data are present. Mark incomplete coverage explicitly and do not present a partial high/low as complete. Do not infer a final legacy KNOWN DEFECT label now." |
| A15-10 | L-3 | "For the new system, define daily realised-result attribution consistently, preferably by the trade's close date for closed-trade reporting, and ensure reports and risk calculations use clearly specified populations and dates. This recommendation does not decide the legacy intent or the provisional label." |
| A15-11 | L-4 | "For the new system, a check that errors or cannot obtain its source data must produce an explicit failed/unavailable result, never a successful or settled result. Record the check's scope and failure reason. This does not decide the legacy provisional label." |
| A15-12 | KD-1 | "For the new system, keep a stable finding identity separate from changing measurements or message text. Maintain condition state and acknowledgement separately; preserve history; suppress routine duplicate notifications after acknowledgement while still allowing material worsening to be escalated. Record delivery and retry outcomes idempotently. The legacy reading remains OPEN." |
| A15-13 | R-1 | "For the new system, record conflicting requirements or source statements transparently, with links to the affected finding, source evidence and eventual resolution authority. Do not silently reconcile contradictions. ChatGPT's earlier advice was to avoid duplicate standalone Open Issues Register entries where the conflict is already traceable under its finding and adds no separate owner or evidence. However, Rama's R-1 answer is OPEN: this advice is accepted only as a Phase 2 consideration, not as a present decision to create or omit entries." |

**Not A15's entries:** the 31 entries of section 15.1 and A09-Q-07.

## 20. Treatments OPEN

All 35 (section 18; A15-01 to A15-07).

## 21. UNKNOWN items carried forward

The seven records of section 12 and the five STUDY items on set-aside files (section 8). Only evidence from outside the repository could settle them: logs, databases, reports and unit states of the machine, the alert channels, an outside monitor's account. None is known to survive. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package, decided on 27-Dec-2026 (D-78)

- **P1. The 15 corrections and additions to the STUDY (section 6).** *Options:* (a) the STUDY stays as committed, this record applies them and governs where the two differ, as Rama decided for A12 to A14, A16, A17 and A20; (b) also issue a revised STUDY, which needs another review and changes no finding. *Claude's suggestion:* (a); ChatGPT recommended the same. *Rama's decision:* (a).
- **P2. Closing A15 with everything open.** *Evidence:* the 13 entries A15-01 to A15-13 (all 35 treatments, four labels, one reading, R-1), seven UNKNOWN records, six unresolved conflicts, and 202 files that were not audited (D-77). Document 05, section 11.2 allows this when its four conditions hold (section 23.2). *Options:* (a) A15 closes with these items open and visible; (b) A15 stays open until some are settled, which contradicts the answer that they are decided in Phase 2. *Claude's suggestion:* (a); ChatGPT recommended the same. *Rama's decision:* (a). Closing resolves none of them.

### 22.2 Other points

- **The set-aside files.** If Phase 2 wants to reuse a figure, rule or page of the old dashboard, reports, five scripts or AI programs, it must know that they were studied and never audited.
- **D-07** stays in force until Phase 1 is complete.
- The five technical records (section 7) are not changed; whether an annotation is wanted is a matter for the end of Phase 1.

## 23. Closure position

A15 is approved and not closed. ChatGPT verifies the approval commit; then a separate closure commit follows, and A15 is CLOSED when that commit too has been verified (D-61; D-76, D2).

### 23.1 The conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: 230 files to the depth of D-76 (D3); the 28 questions answered |
| The audit is complete for every area and flow | met for the scope that Rama approved in D-77 (28 files); the other 202 files are visibly set aside (section 2) |
| Every issue raised with Rama, treatment or OPEN status recorded | met: 35 findings, all OPEN (T3) |
| Study and audit are reconciled | met: sections 6 and 9.3 |
| Unknown and open questions are recorded | met: sections 8, 12, 13, 19 and 21 |
| ChatGPT has reviewed every file of the package | met on 27-Dec-2026: this record read in full in the package review; the STUDY, the AUDIT and the fifteen evidence files, unchanged since, in the reviews of steps 5 and 7 |
| Rama has approved the document and the package | met on 27-Dec-2026 (D-78) |
| Committed and verified; topic status updated | pending: the approval commit and its verification, then the closure commit and its verification |

### 23.2 The conditions of Document 05, section 11.2 (closing with unresolved issues)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, who explicitly agreed that each unresolved one stays open | A15-01 to A15-13: Rama's answer of 27-Dec-2026 is OPEN for every one of them, listed point by point in the read-back that Rama confirmed. The closure as a whole: point P2, decided (a) on 27-Dec-2026 (D-78) |
| Each is OPEN in the Open Issues Register with question, impact, evidence, owner and next action, and is shown in this record | met: section 19. The six conflicts stand in the entries of their findings; whether they get their own is itself the open entry A15-13 |
| The Topic Completion Register lists them | met at `f01d603e` |
| Evidence and required coverage are otherwise complete, and no material gap is bypassed | met for the scope of D-77, in Claude's assessment and ChatGPT's package review; the set-aside files are an exclusion that Rama approved, not a hidden gap; what is missing is evidence from the machine, which the baseline does not hold |

## 24. Evidence index

The files this record was written from, as committed at `f01d603e`, with the hashes of the topic files as marked APPROVED (status line and revision history only; content unchanged); hashes by program. Topic files are in this topic's folder, registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

| File | Lines | SHA-256 at `f01d603e` | SHA-256 as marked APPROVED |
|---|---:|---|---|
| `A15_STUDY_2026-12-27.md` | 668 | `0ac175c4560b3c7b624e67f22d0bbe44b0db6a5fad337dffdad340e6c98673e1` | `e61a6cbf1e6fcd4fee75eccd2ee0273060518ed2f5952451029965cc2682f675` |
| `A15_AUDIT_2026-12-27.md` | 1,173 | `9dbfea821746d352a982835f2641c37325b72ae8b24dc3fe99735b829de4a5c7` | `a5f6628aed8e1db1822f76f75dac50f9a16625c0dceab28c8cc87967fea42a9a` |
| `evidence/A15_AUDIT_COVERAGE_LEDGER_2026-12-27.md` | 853 | `f057e2de181ddda43c24e2abef022969472565a9bc86203781f8ccf1d7baa8b7` | `9e5884d65d56e65e3aa397453134c893c2231f1fbd8ad5be1b9f33c509533130` |
| `evidence/A15_AUDIT_INTENT_SOURCES_2026-12-27.md` | 119 | `d1153895179f33ceb0f1ff4742c8a427d5bb2ec4394a48964c42c3fa8668a928` | `6e0268f0ab41bfadc69b32ac36d96849017d1331c3b68e9f6f00b57ae8ce40b8` |
| `evidence/A15_COMPONENT_CHAINS_AND_METRIC_TRACING_2026-12-27.md` | 204 | `01149c66d4c257458a9c533b447e268c577749b5ea3a32a980854308c59b5273` | `dd3638db805f41265cc8d34ed53f60ad5941a70ca0f845f02b329b7e3258c66c` |
| `evidence/A15_CONTROL_TOWER_2026-12-27.md` | 121 | `c863d5bdbff89fa4a6702a5e835ff55b8a1df6e74665f2b32b306d79c47c6299` | `538401155ee7255b62a8dbe65bffdc4a66de6e13703f4bea7c5049eee1180ca8` |
| `evidence/A15_DASHBOARD_FRAME_AND_READERS_2026-12-27.md` | 203 | `bdef217bf7e23a288fc40c9d4b28ed440f581f9f71bc33f7a014b8f37661ee50` | `f5ac69a2b538712851a6041b39bba5eeb1f7ed476a8a0a0a33ba04c2d17c9c3d` |
| `evidence/A15_DASHBOARD_PAGES_2026-12-27.md` | 251 | `5ef5087a494a177fa36ef4e50a74342a67b64cc205f37ad00fa5daad137b7255` | `8cb3e059df2ca0742a02963e290ca5f306cf2a4dab2837494fc80a2daf97c48d` |
| `evidence/A15_DASHBOARD_ROUTES_AND_SERVICES_2026-12-27.md` | 339 | `8c95c01d23340309f5ca8b57186cb3721129b5fbfc53c3d61d39e73c530b720c` | `f221b04d2c67b82a680b96ce2e02a7b2f97d62d7c606dd02e4dec7b3e660fa58` |
| `evidence/A15_DOCUMENTS_TESTS_AND_OTHER_FILES_2026-12-27.md` | 184 | `b3385dd7637b42e7e1042d07fc89e0f2362d2e09f036b140c02769d7690a70e3` | `d241ce5d33ca2e442559da139eb34affa30c7836970625f694b3caa21bad7879` |
| `evidence/A15_INHERITED_ITEMS_PART_1_COUNTS_MAP_AND_A01_TO_A07_2026-12-27.md` | 248 | `df1bcf383e0cfa6de72a2dcbb8edafb304ee5414388917294a392d848d62976c` | `ae7181c59c626438084568dcc8541e14860209001fd49a37fd1032a22b748cc8` |
| `evidence/A15_INHERITED_ITEMS_PART_2_A08_TO_A20_AND_OPEN_ISSUES_2026-12-27.md` | 171 | `5eb74135e39c4bb3b4ef32e5e4c32ac107808ffbb334a76e2b0802bf123fc162` | `1512620d22e46a43ff1f1e9784a768e1e4ec421a9910953c25b8ba2bf4bb8fb5` |
| `evidence/A15_INHERITED_ITEMS_PART_3_OTHER_RECORDS_AND_MENTIONS_2026-12-27.md` | 337 | `98338f86409d01cddecfb12aa52fb81430adbd0e7fed225da6892395aaa7bfcd` | `cdb9b887915fc9ca1d7919c5c65d9e3e6adada9bb1f9f01da5ec09e948fdd204` |
| `evidence/A15_LOGGING_EVIDENCE_TELEMETRY_AND_WATCHMAN_UNIT_2026-12-27.md` | 127 | `8fdc523c52ab0e504c190ae36fb0ac1f71ae18de4a0e7b630a2faaf871f9d29f` | `5c4005e6e709f1082f20e92c48f4aecaa2598fb67b2e59f214d0a7d1091afe11` |
| `evidence/A15_MONITORING_AND_REPORT_SCRIPTS_2026-12-27.md` | 275 | `813b8792afbd534e6786093515f4658c390361df127b62db70dcd8deadcaf635` | `66f2c0fe50960ec837338431c3af8b5082110916a13adb3c36105b68bc784428` |
| `evidence/A15_REPORTS_2026-12-27.md` | 152 | `485d385485e1b7b2daf7c519815ae60048d72f93920ee05c0aa89d3969c60092` | `05593da426b7852aa5e3a0746f6dde53ca7f2f4badccd1b5fe42a8676a48f941` |
| `evidence/A15_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` | 502 | `fa166a90e1765a72b5f68077c4752770263d2f67f927aa4e3e9a038317b7b8a1` | `889bf561473497d361ce24eb98571975fbdc9721d6cdb2ca3190174fc016ecb7` |
| `AUDIT_FINDINGS_REGISTER_2026-11-06.md` | 2,994 | `3c32d5166bc7c7909a911741843fffe987334fb4fb756948f8f4dc240164f19b` | – |
| `DECISION_REGISTER_2026-11-04.md` | 1,087 | `97b5bf5ad880568d3baae532afcf7e20eb598a22e9a5bbb758a1b078ef88883b` | – |
| `OPEN_ISSUES_REGISTER_2026-11-05.md` | 9,126 | `14ab3590c8447e2e8517f0a594da97b57b550c992eb7e5703a953dec47e83f22` | – |
| `TOPIC_COMPLETION_REGISTER_2026-11-04.md` | 352 | `833054e90ecc1de69e460f82f7d142dd2bb34792b5883c65e51b6294fdf31f9b` | – |

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `f01d603e4cd774c61085c956132c12b2139bb3ed` |
