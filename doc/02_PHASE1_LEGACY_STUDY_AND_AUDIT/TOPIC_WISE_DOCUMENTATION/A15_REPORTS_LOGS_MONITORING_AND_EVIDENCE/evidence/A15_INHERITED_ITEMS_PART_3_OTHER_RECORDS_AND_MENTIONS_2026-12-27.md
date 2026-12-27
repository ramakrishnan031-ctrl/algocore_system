# A15 evidence: inherited items, part 3 — records that name A15 in their Owner text, register rows, other mentions, points

**Status:** APPROVED — evidence for the A15 STUDY, approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4); passed, with the STUDY, by ChatGPT's step-5 review (27-Dec-2026).
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from the approved project records and the other A15 evidence files. The columns for item, finding, owner, classification, status and source, the lists of lines and all counts were made by read-only scripts; the columns on A15's side and the tables of sections 6 to 8 are Claude's text. Approved by Rama on 2026-12-27 with the A15 topic package (Decision Register, D-78): status marked APPROVED; content unchanged.
**Purpose and scope:** The third of three files of the ledger of inherited items of D-76, A2: the AUDIT records that name A15 in their Owner text and stand in no owner row (section 4), the remaining rows of the Audit Findings Register that touch A15 (section 5), every other line of the approved records, registers and AUDITs that names A15 (section 6), what the handoff rows add beyond the names of the records (section 7), places where an approved record and the snapshot differ (section 8) and the points for the AUDIT (section 9). Each item keeps its topic, owner, ID, classification, status and treatment. No item is closed, reopened, transferred or decided again, no other topic's record is changed, and a mention is not made into a handoff.
**Source:** algocore_system `main` at `5b4adb0786bc7de0d2babd0859d24e00bbe0837c`: the approved records, AUDITs, STUDIES and evidence files of A01 to A14, A16, A17 and A20, the Audit Findings Register, the Open Issues Register, the Decision Register, the Topic Completion Register and the Master System Investigation Index, read only on 26 and 27-Dec-2026; the other A15 evidence files for A15's side.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); `A15_INHERITED_ITEMS_PART_1_COUNTS_MAP_AND_A01_TO_A07_2026-12-27.md` (conventions, counts and map); `A15_INHERITED_ITEMS_PART_2_A08_TO_A20_AND_OPEN_ISSUES_2026-12-27.md`; the other A15 evidence files; the Decision Register, D-13 and D-76.

The conventions of part 1, section 0, apply; the numbering runs on.

## 4. The 114 AUDIT records whose Owner text names A15 without an owner row

| # | Item | Recorded finding (shortened) | Owner | Classification; status | Source | A15's side at the baseline | Statements | D |
|---|---|---|---|---|---|---|---|---|
| 1 | A01 B-26 | Which step comes first (logging, holiday check or lock). | A01, A15 | ISSUE; AGREED (group B, A01-21) | AFR L113 | `setup_logging` is A15's; its one caller stands before the lock | CL-S009 | C |
| 2 | A01 W-18 | Phase 0h against MAIN12 | A01, A03, A14, A15 | MATCH; no register row | AUDIT L494 | The check of the composition (`core/effect_telemetry.py`) runs at the end of this phase | CL-S042, CL-S044 | C |
| 3 | A01 S-30 | Strategies, screening and the evidence recorder | A01, A02, A07, A15 | MATCH; no register row | AUDIT L523 | Re-read: one recorder, made at the start; a failure gives an ERROR line and a CRITICAL message, and the trading goes on without evidence | CL-S029 | R |
| 4 | A01 W-20 | Logging inside the signal handler | A01, A15 | MERGED into C34; no register row | AUDIT L547 | Re-read: a record goes into the queue without waiting; when the queue is full, it is dropped and the error handling of the library reports it | CL-S003, CL-S091 | R |
| 5 | A02 L-32 | `alerts`, `smtp`, `telegram`, `email_fallback`; `resolved_password` | A02, A14, A15 | MATCH; no register row | AUDIT L514 | Re-read: the canary signs in at the mail server with the settings of this section and sends nothing | SP-S111 | R |
| 6 | A02 V-10 | The W0 snapshot omits the strategy configuration (pending W0.1) and every file outside the registry | A02, A15 | ISSUE; AGREED (T2 G3) | AFR L248 | Re-read: the settings sheet of the trade review leaves the part "strategy" as pending; screen 18 shows no strategy settings from the copy | RP-S060, DB-S190 | A |
| 7 | A02 V-12 | The redaction is a key-substring rule and, on the baseline configuration, a no-op, as intended | A02, A03, A15 | MATCH; no register row | AUDIT L779 | The readers show the stored copy as it stands; A15 has no masking rule of its own for it | DB-S188, RP-S060 | R |
| 8 | A02 T-44 | `description` and `display_name` | A02, A15 | MATCH; no register row | AUDIT L1291 | Re-read: the dashboard reads `display_name`, not `description` (config_reader L69) | DB-S023 | R |
| 9 | A02 F-45 | Credential-related keys by type and location | A02, A15 | MATCH; no register row | AUDIT L1744 | A15's side is names and places only (D-07) | DB-S010, DB-S017, SP-S070 | R |
| 10 | A02 K-01 | The `broker` section governs nothing at runtime | A02, A04, A01, A15 | ISSUE; AGREED (T5 G1) | AFR L297 | Re-read: the settings screen shows the values of the block as they stand in the stored copy, with nothing that says that they govern nothing | DB-S188 | R |
| 11 | A02 K-15 | 33 notifier call sites ignore the YAML alert settings | A02, A14, A01, A12, A15, A16, A17, A05, A18, A20 | ISSUE; AGREED (T5 G2) | AFR L311 | Re-read: eleven scripts of A15 and the tower make their sender with `from_env` | CT-S032, SP-S003 | R |
| 12 | A02 K-32 | `broker_limits.yaml`: the 429 sequence and the connect timeout are never read; the read timeout reaches one … | A02, A04, A01, A12, A05, A18, A20, A19, A15 | ISSUE; AGREED (T5 G1) | AFR L328 | Re-read: two programs of A15 make a broker client of their own, with the library's own times (GDI L152; RXC L291) | SP-S070, SP-S163 | R |
| 13 | A02 K-34 | `slippage_model.yaml` has no Live consumer, and its sources disagree on its role | A02, A04, A15 | ISSUE; AGREED in part; OPEN QUESTION in part (A02-12) | AFR L330 | Re-read: the settings screen shows the file through the stored copy; screen 10 does not use it | DB-S188, DB-S196 | R |
| 14 | A02 K-36 | `trading_hours` (L27; 11 leaves) | A01, A12, A14, A04, A15 | MATCH; no register row | AUDIT L2303 | The dashboard holds a copy of the market hours by value | DB-S016 | C |
| 15 | A02 K-39 | `excluded_symbols` (L131; 1) | A06, A15 | NO MATCH PART: K-04; no register row | AUDIT L2306 | The retired daily report reads the key from the file, not through the loader | RP-S003 | C |
| 16 | A02 K-54 | `alerts` (L379; 36) | A14, A15 | MATCH; no register row | AUDIT L2321 | Re-read: the dashboard looks for the message switch under a name that the settings do not have; the canary reads the mail settings | DB-S141, SP-S111 | A |
| 17 | A02 K-69 | `slippage_bands` (L712; 1) | A10, A11, A15 | MATCH; no register row | AUDIT L2336 | Re-read: screen 10 makes five price groups of its own from the price of the system, and says so in its answer | DB-S196, DP-S066 | R |
| 18 | A02 K-78 | `broker_costs.yaml` (15) | A04 | MATCH; no register row | AUDIT L2345 | Re-read: the dashboard shows the rates as they stand in the file | DB-S028 | R |
| 19 | A03 D-07 | The single-writer assumption against the many processes that write the live database, during market hours … | A03, A16, A15 | ISSUE; AGREED (TG1) | AFR L371 | Re-read: one of the many writers is A15's sample of measurements, every five minutes, into both databases | SP-S130, SP-S194 | A |
| 20 | A03 D-09 | A script run with `--db` records its heartbeat to the default relative path, not to that database | A16, A07, A12, A05, A08, A15, A18, A20 | ISSUE; AGREED (TG1) | AFR L373 | Re-read: five programs of A15 write the heartbeat of a run on another database into the usual one; the others hand the given path on or have no such option | SP-S197, SP-S134 | A |
| 21 | A03 D-25 | `connect_readonly` | A03, A15 | MATCH; no register row | AUDIT L612 | Re-read: the list of screened symbols is the one script of A15 that opens the database for reading only | SP-S194, SP-S141 | R |
| 22 | A03 D-26 | Dashboard reader | A15 | MATCH; no register row | AUDIT L613 | Re-read, as recorded | DB-S037, DB-S227 | R |
| 23 | A03 D-30 | `check_vm_state.py` path | A15 | MATCH; no register row | AUDIT L617 | Re-read, as recorded | SP-S120 | R |
| 24 | A03 H-10 | Comments, banners and defaults that differ from the DDL or from what the writers do | A03, A15, A11, A09, A18, A20, A01, A10, A12 | ISSUE; AGREED (TG13) | AFR L392 | Re-read: six comments of the tables of the tower differ from what the tower writes | CT-S040 | A |
| 25 | A03 H-13 | `position_reconciliation` has no uniqueness per date and symbol; re-runs append, and two readers treat the rows … | A12, A15, A03 | ISSUE; AGREED (TG4) | AFR L395 | Re-read: the dashboard takes the newest run and shows its date, whatever its age | DB-S204, DB-S206 | A |
| 26 | A03 H-41 | `trade_journal` one set per date | A15, A03 | MATCH; no register row | AUDIT L1069 | Re-read; the rows of a date stay when a later run finds no closed trade | SP-S151 | A |
| 27 | A03 H-42 | `excursion_reconstruction_runs` identity | A15, A03 | MATCH; no register row | AUDIT L1070 | Re-read: one record for each real run; a run in which the classes do not add up writes an alert file | SP-S164 | R |
| 28 | A03 Q-31 | Excursions | A15, A03 | MATCH; no register row | AUDIT L2258 | Re-read, as recorded | SP-S162 | R |
| 29 | A03 Q-41 | Ledger rows for a date | A15, A03 | MATCH; no register row | AUDIT L2268 | Re-read: both reports ask the store for these rows; the opening balance of the trade review comes from a query of its own, ordered by the time only (DTR L2169-2170) | RP-S067, RP-S086 | R |
| 30 | A03 R-11 | On the interactive route the first session write stores the mode and broker chosen before the operator's mode … | A01, A03, A15 | ISSUE; AGREED (TG5) | AFR L471 | Re-read: the daily report and the dashboard show the mode that stands in the row | RP-S004, DB-S039 | R |
| 31 | A03 R-26 | Control Tower connection | A15, A03 | MATCH; no register row | AUDIT L2632 | Re-read, as recorded | CT-S021, SP-S194 | R |
| 32 | A03 R-27 | Control Tower index DDL | A15, A03 | MATCH; no register row | AUDIT L2633 | Re-read: the index is asked for at every run, before the test whether the run may write | CT-S021 | C |
| 33 | A03 R-28 | Aggregator write phase | A15 | MATCH; no register row | AUDIT L2634 | Re-read: all rows of a run in one commit; the message and the page follow after it | CT-S021 | R |
| 34 | A03 R-29 | Findings DAO | A15 | MATCH; no register row | AUDIT L2635 | Re-read, as recorded | CT-S009, CT-S012 | R |
| 35 | A03 R-30 | Trends, status and freshness rows | A15 | MATCH; no register row | AUDIT L2636 | Re-read: the last run of a day overwrites the status row | CT-S005 | R |
| 36 | A03 R-31 | Control Tower reads | A15, A16 | MATCH; no register row | AUDIT L2637 | Re-read, as recorded | CT-S017, CT-S025 | R |
| 37 | A03 U-01 | `check_vm_state.py`: "read-only diagnostics only", but two modes mass-update `trades` and `orders` with raw SQL | A15, A12, A09, A03 | ISSUE; AGREED (TG14) | AFR L476 | Re-read, as recorded | SP-S121 | A |
| 38 | A03 U-17 | Dry runs documented as writing nothing to the database record a heartbeat row | A16, A07, A12, A15, A03 | ISSUE; AGREED (TG9) | AFR L491 | Re-read for A15's programs: dry runs that leave a heartbeat, a report or an alert file | SP-S054, SP-S191, SP-S193 | A |
| 39 | A03 U-18 | Other dry runs also record heartbeats | A16, A12, A05, A15, A07, A18, A03 | ISSUE; AGREED (TG9) | AFR L492 | As U-17 | SP-S054, SP-S191 | A |
| 40 | A03 U-29 | Dashboard read-only opener | A15 | MATCH; no register row | AUDIT L3141 | Re-read, as recorded | DB-S037 | R |
| 41 | A03 U-30 | Dashboard schema | A15 | MATCH; no register row | AUDIT L3142 | Re-read, as recorded; the size, the answer time and the schema number are read for the health page | DB-S062 | R |
| 42 | A03 U-33 | `generate_screened_stocks_csv.py` reads | A15 | MATCH; no register row | AUDIT L3145 | Re-read, as recorded | SP-S141, SP-S194 | R |
| 43 | A03 U-37 | `daily_trade_review.py` open and heartbeats | A15 | MATCH; no register row | AUDIT L3149 | Re-read, as recorded | RP-S078 | R |
| 44 | A03 U-39 | `healthcheck_server.py` access | A15 | MATCH; no register row | AUDIT L3151 | Re-read, as recorded | SP-S091, SP-S194 | R |
| 45 | A03 U-40 | `liveness_probe.py` heartbeat avoidance | A15 | MATCH; no register row | AUDIT L3152 | Re-read, as recorded | SP-S100 | R |
| 46 | A03 U-41 | `system_manager.py` SOFT_KILL write | A15, A13 | MATCH; no register row | AUDIT L3153 | Re-read; the start of the trading program clears the soft kill of the evening before | SP-S183, SP-S184 | A |
| 47 | A03 U-42 | `reconstruct_excursions.py` writes | A15 | MATCH; no register row | AUDIT L3154 | Re-read, as recorded | SP-S162, SP-S164 | R |
| 48 | A03 U-56 | `check_vm_state.py` `--reset` removal and path | A15, A13 | MATCH; no register row | AUDIT L3168 | Re-read, as recorded | SP-S120, SP-S122 | R |
| 49 | A03 U-57 | `check_vm_state.py` diagnostic modes | A15 | MATCH; no register row | AUDIT L3169 | Re-read; the window of ten minutes compares two forms of a time | SP-S122, SP-S123 | R |
| 50 | A03 U-58 | Read-only scripts on raw or `db_connect` connections | A15, A05 | MATCH; no register row | AUDIT L3170 | Re-read, as recorded | SP-S050, SP-S070, SP-S120 | R |
| 51 | A03 Y-08 | `system_metrics_daily` stores no minimum, although the writer's docstring promises one | A03, A15 | ISSUE; AGREED (TG13) | AFR L509 | Re-read: the lowest value is worked out and not stored | SP-S132 | A |
| 52 | A03 Y-25 | `system_metrics` and daily writes | A15, A03 | MATCH; no register row | AUDIT L3496 | Re-read, as recorded | SP-S131, SP-S132 | R |
| 53 | A03 Y-27 | Date-filtered reads use the stored `date` | A03, A15, A18 | MATCH; no register row | AUDIT L3498 | Re-read for the readers of A15 | SP-S132, SP-S195 | R |
| 54 | A03 Y-37 | Candle freshness monitoring | A15 | MATCH; no register row | AUDIT L3508 | Re-read: the newest date in `candles`, with the time of the end mark | CT-S024, CT-S025 | R |
| 55 | A03 E-05 | The logrotate file describes a `RotatingFileHandler` that the code no longer uses, and its `daily` with … | A17, A03, A15 | ISSUE; AGREED (TG11) | AFR L521 | Re-read: the logger has no rotation and removes nothing; three declared jobs remove its files at different ages | CL-S004, CL-S080, CL-S081 | A |
| 56 | A03 E-09 | The MIS blocklist counts a learned block as persisted even when the persist failed | A12, A15, A03 | ISSUE; KNOWN DEFECT (provisional); AGREED (TG2) | AFR L525 | Re-read: the count takes the number that the part gives; it does not test it | CL-S041, CL-S043 | A |
| 57 | A03 E-12 | the intended retention of `.failed` and `.reason` sentinels, the allocator regret log, Control Tower reports … | A14, A18, A15, A01, A03 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L528 | The pages of the tower are left out of the cleaning on purpose; no text gives a time for them | CT-S041, CL-S083 | C |
| 58 | A03 E-17 | Logger files and routing | A15, A03 | MATCH; no register row | AUDIT L3857 | Re-read, as recorded | CL-S002 | R |
| 59 | A03 E-18 | Logger file names and mode | A15 | MATCH; no register row | AUDIT L3858 | Re-read, as recorded | CL-S002, CL-S004 | R |
| 60 | A03 E-19 | Log folder creation and handler replacement | A15 | MATCH; no register row | AUDIT L3859 | Re-read, as recorded | CL-S002 | R |
| 61 | A03 E-20 | Asynchronous file logging | A15, A01 | MATCH; no register row | AUDIT L3860 | Re-read, as recorded | CL-S003, CL-S091 | R |
| 62 | A03 E-21 | Credential URLs kept out of the debug file | A15 | MATCH; no register row | AUDIT L3861 | Re-read, as recorded (names of settings only) | CL-S003 | R |
| 63 | A03 E-22 | Logging in other entry points | A15, A16 | MATCH; no register row | AUDIT L3862 | Re-read; a script without a set-up leaves no INFO line | CL-S009, CL-S094 | R |
| 64 | A03 E-28 | Evidence naming, arm and retention | A15, A03 | MATCH; no register row | AUDIT L3868 | Re-read, as recorded | CL-S023, CL-S025, CL-S082 | R |
| 65 | A03 E-29 | Evidence write discipline | A15, A03 | MATCH; no register row | AUDIT L3869 | Re-read, as recorded | CL-S026, CL-S027 | R |
| 66 | A03 E-36 | Cron markers | A16, A15 | MATCH; no register row | AUDIT L3876 | Re-read: the tower reads the time of the end mark, not the code that stands in it | CT-S046 | A |
| 67 | A03 E-38 | Dashboard secret key | A15 | MATCH; no register row | AUDIT L3878 | Names and places only (D-07) | DB-S006 | R |
| 68 | A03 E-40 | Dashboard committed paths | A15 | MATCH; no register row | AUDIT L3880 | Re-read, as recorded | DB-S013 | R |
| 69 | A03 E-46 | Candle CSV read by the daily report | A15, A05 | MATCH; no register row | AUDIT L3886 | Re-read; the report is retired | RP-S003, RP-S001 | C |
| 70 | A03 G-19 | identifier content reaches cron logs and sentinel files (types only) | A03, A04, A05, A17, A15 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L551 | Types only, not followed further (D-07) | CL-S023, SP-S175 | C |
| 71 | A03 G-23 | Host-clock dates in file names and marker checks, against the single IST time source | A03, A16, A15, A12 | ISSUE; AGREED (TG6) | AFR L555 | Re-read: `/health`, the list of screened symbols and the journal take the date of the machine's own clock | SP-S093, SP-S142, SP-S152 | A |
| 72 | A03 G-37 | System Manager e-mail | A15 | MATCH; no register row | AUDIT L4429 | Re-read, as recorded | SP-S183 | R |
| 73 | A03 G-51 | Liveness alarm state | A15 | MATCH; no register row | AUDIT L4443 | Re-read: the state is written before the alarm goes out | SP-S103 | R |
| 74 | A03 G-52 | Watchman tail position | A15 | MATCH; no register row | AUDIT L4444 | Re-read, as recorded | SP-S013 | R |
| 75 | A03 G-53 | Disk-monitor deletion scope | A15 | MATCH; no register row | AUDIT L4445 | Re-read, as recorded | SP-S002 | R |
| 76 | A04 CL-16 | The AngelOne stub against its own docstring, the legacy audit's "fully built" sentence and the unread `broker` … | A04, A02, A15 | ISSUE; AGREED (TG1) | AFR L711 | As A02 K-01: the settings screen shows the block | DB-S188 | C |
| 77 | A04 AU-01 | `load_token` and `is_token_valid` against their contract: a non-UTF-8 file raises, non-object JSON is returned … | A04, A01, A12, A15 | ISSUE; AGREED (TG3) | AFR L715 | Re-read: `/health` catches every error of the two helpers and answers with "not in order" | SP-S091 | R |
| 78 | A04 AU-05 | Eight scripts read the token file themselves, outside `load_token` and `is_token_valid`, and use its token with … | A04, A05, A08, A12, A15, A19, A20 | ISSUE; AGREED (TG3) | AFR L719 | Re-read: two of the eight scripts are A15's | SP-S070, SP-S163 | R |
| 79 | A04 CG-14 | whether the 15 configured rates and the brokerage rules (a CNC sell charged, a CNC buy free) matched the … | A04, A15 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L891 | The daily report takes the same rates for its own calculation; no text of A15 names a contract note | RP-S006 | C |
| 80 | A05 CA-06 | The synthetic-only guard meant to make "a starved/misconfigured feed" loud stays silent for a feed that never … | A05, A15 | ISSUE; AGREED (TG6) | AFR L984 | The count sees the feed only through its number of subscriptions; no program of A15 watches the ticks | CL-S043, SP-S090 | R |
| 81 | A05 CM-11 | whether any calculation call site ran in production, and whether any computed value was stored | A05, A18, A08, A15, A16 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L1005 | A15's module of daily values has one production caller, in A18 | CL-S051 | C |
| 82 | A05 XC-09 | which producers and readers of the A05 artefacts ran, what data existed, and whether the records' tree held the … | A05, A15, A16, A03, A17 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L1070 | No sign of a run is in the snapshot | CL-U001 | C |
| 83 | A05 XC-12 | Observability hand-offs: A05 code produces raw signals; the scheduled scripts report through the shared … | A05, A15, A16, A14 | MATCH; no register row | AUDIT L3263 | Re-read: the tower reads heartbeats, end marks and the newest candle date | CT-S017, CT-S025 | R |
| 84 | A06 WI-19 | The expected-manager registry's receiver entry and the `main.py` census comment carry line references from an … | A01, A02, A15, A06 | ISSUE (minor); AGREED (TG16) | AFR L1149 | As A07 SR-08: ETL does not read the line numbers | CL-S042 | R |
| 85 | A06 WI-25 | The receiver has exactly the two routes WR2 names; the operator procedures of 18-Apr-2026 send kill requests to … | A06, A13, A15 | ISSUE (minor); AGREED (TG16) | AFR L1155 | The dashboard sends its controls to an address of its own, which no program of the snapshot serves | DB-S109, DP-S081 | R |
| 86 | A06 WD-22 | The census read of `webhook_audit` (18.1 point 72) | A01, A15, A02, A06 | MATCH; no register row | AUDIT L3220 | Re-read, as recorded: the number of the receiver comes from the rows of the day | CL-S043, CL-S044 | R |
| 87 | A06 EV-23 | Optional observers and notices at A06's call sites cannot reject or alter a signal | A06, A18, A08, A14, A15 | MATCH; no register row | AUDIT L4922 | Re-read for the recorder: a capture raises no error | CL-S020, CL-S027 | R |
| 88 | A06 XA-04 | no stored link between a `signals` row and the HTTP request (`webhook_audit` row) that produced it; no admitted … | A06, A03, A15 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L1227 | Re-read: the trade review compares sums of both tables for the day, not single signals | RP-S057 | R |
| 89 | A06 XA-07 | The two `signals_processed` counters (STUDY 18.1 point 76) | A06, A15 | MATCH; no register row | AUDIT L6537 | Re-read: `/metrics` hands on the counter that the processor gives | SP-S092 | R |
| 90 | A07 SR-08 | Line pointers into the screener in the configuration comment and the effect-telemetry manifest are stale; the … | A07, A02, A15 | ISSUE (minor), with a MATCH part; AGREED (batch 3) | AFR L1342 | Re-read: ETL does not read the line numbers | CL-S042 | R |
| 91 | A07 SR-14 | `screen()` has no overall time limit, and the evidence capture appends synchronously on the caller's thread; no … | A07, A06, A15 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L1347 | The recorder writes in the thread of the signal; the one figure in its text was measured on another computer | CL-S026 | C |
| 92 | A07 SR-27 | What the result, the row and the P3 record carry: fixed values for unscored outcomes, the stored reason of a … | A07, A15 | MATCH; no register row | AUDIT L1615 | Re-read: the trade review takes the highest score of a signal and the reasons of its steps | RP-S053, RP-S057 | R |
| 93 | A07 SR-34 | The P3 evidence capture in `_persist` | A07, A15 | MATCH; no register row | AUDIT L1622 | Re-read, as recorded | CL-S030, CL-S022 | R |
| 94 | A07 SR-35 | The screener's side of the unused `daily_symbol_stats` table (INH A03 Q-22; Open Issues Register A03-36) | A07, A03, A15 | MATCH; no register row | AUDIT L1623 | Re-read, as recorded | CL-S050, CL-S051 | R |
| 95 | A07 SX-01 | Four step inputs are always `None` on the live route: steps 1 and 3 always score 0.0 and steps 4 and 6 always … | A07, A05, A03, A15 | ISSUE; AGREED (batch 3) | AFR L1351 | A15's module works out two values of this kind for A18's records only | CL-S050, CL-S051 | C |
| 96 | A07 EG-16 | Documentation points: the integrator EG14 names, EG2's two release reasons, EG7's step numbers, EG8's … | A07, A02, A15 | ISSUE (minor); AGREED (batch 5) | AFR L1417 | As SR-08 | CL-S042 | R |
| 97 | A07 RP-04 | the order in which concurrent approved signals reach A06's entry throttle depends on A07's screening duration … | A06, A07, A09, A04, A03, A15 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L1423 | As SR-14 | CL-S026 | C |
| 98 | A07 XS-05 | The unused, unreachable, partially wired, test-only and planned components across A07 (Q25): presence and code … | A07, A06, A03, A05, A15, A19, A18 | UNKNOWN / NOT ESTABLISHED, with FACT parts; no treatment | AFR L1436 | One of the parts named there is the dashboard's control client: it stands ready, and nothing answers it | DP-S081 | R |
| 99 | A08 VO-31 | The terminal set and the outcome writes (A03 U-05's and U-59's A08 side) | A08, A03, A12, A15, A20 | MATCH; no register row | AUDIT L2002 | A15's own groups of trade states: one in the dashboard, one in the script for a person | DB-S038, SP-S121 | C |
| 100 | A08 VO-34 | The table's readers: the prune (A03 U-10's A08 side), no A07 reader (A07 XS-12), and what the rows hold for the … | A08, A07, A12, A15, A03 | MATCH; no register row | AUDIT L2005 | The trade review reads the table as recorded (VO-10) | RP-S053 | R |
| 101 | A08 XW-16 | A01 C37's remaining A08 side: the V1 block's failure route, and the V2 infrastructure block's fetcher … | A08, A01, A15 | MATCH; no register row | AUDIT L3276 | The check knows only the parts that report themselves | CL-S041, CL-S042 | C |
| 102 | A09 RE-01 | Code-carried descriptions of the engine and the two rules that their code does not match: RE2's `risk_amount` … | A09, A02, A01, A06, A15, A07 | ISSUE (minor), with MATCH parts; OPEN QUESTION (RE-A, A09-46) | AFR L1692 | As A07 SR-08 for the entry of the engine | CL-S042 | C |
| 103 | A09 FL-12 | Reservations can stay held with no holder: after a violation in `reserve`, a failing status write, an exception … | A09, A06, A12, A03, A15, A01, A04 | ISSUE, with a MATCH part; OPEN QUESTION (FL-E, A09-55) | AFR L1719 | Re-read: the clean-up of waiting trades changes the rows only | SP-S121 | A |
| 104 | A09 GA-07 | the capital-metrics populations of the governor, the allocator and A07's metrics script differ in status set … | A09, A07, A15, A03 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L1753 | Re-read: the morning brief asks for three columns that the table does not have; the evening script asks for existing ones | SP-S055, SP-S176 | A |
| 105 | A10 AE-14 | A10's slippage-override validator and resolver: the validator warns on `by_symbol` and `by_strategy` keys and … | A10, A02, A20, A15 | ISSUE (minor, latent), with MATCH parts; OPEN QUESTION (A10-11) | AFR L1860 | Re-read: the tower calls the checker without a list of known symbols (as A02 V-07) | CT-S018, CT-S052 | R |
| 106 | A10 AS-30 | The signal-to-trade link (A06 EV-07's A10 side) | A10, A06, A15 | MATCH; no register row | AUDIT L1421 | Re-read: reports and dashboard join signal and trade by this column | RP-S053, DB-S055 | R |
| 107 | A11 SH-39 | STUDY 8.5, 8.8 (Q8); `slippage_bands` (R-25, A11 side) | A11, A10, A15, A02 | MATCH; no register row | AUDIT L10300 | As A02 K-69 | DB-S196, DP-S066 | R |
| 108 | A14 DV-32 | no alert about a failed alert | A14, A15 | MATCH; no register row | AUDIT L746 | Re-read: the watchman reads the line like any other line with such a word and can send an alert about it | SP-S014, SP-S017 | A |
| 109 | A16 SD-42 | the deleted and the retired report | A16, A15 | MATCH; no register row | AUDIT L545 | Re-read, as recorded; the evening script still looks for the workbook | RP-S001, SP-S174 | R |
| 110 | A16 JR-37 | the jobs that run every five minutes | A16, A15 | MATCH; no register row | AUDIT L812 | Re-read, as recorded | SP-S100, SP-S130, SP-S134 | R |
| 111 | A16 JR-40 | the one job that looks at another job's marker | A15, A05, A16 | MATCH; no register row | AUDIT L815 | Re-read, as recorded | SP-S164 | R |
| 112 | A17 SE-36 | the switch of the copy protection | A17, A20, A15 | MATCH; no register row | AUDIT L907 | The evening check reads the same settings file through A17's program; not assessed (D-07) | SP-S180 | C |
| 113 | A20 CH-38 | the health question | A20, A15 | MATCH; no register row | AUDIT L629 | Re-read: the answer is 503 as soon as one part is not in order | SP-S091, SP-S094 | R |
| 114 | A20 CH-46 | the log of the day before | A20, A15, A17 | MATCH; no register row | AUDIT L637 | Re-read: one file for each start day, also on a day without trading when the program is started | CL-S002, CL-S011 | R |

## 5. Rows of the Audit Findings Register

### 5.1 The 9 rows that name A15 and stand in no other group

Each names A15 as a reader of the record or as a neighbouring check, not as its owner or as the receiver of a handoff.

| Item | Recorded finding (shortened) | Owner | Classification; status | Source | A15's side at the baseline | Statements | D |
|---|---|---|---|---|---|---|---|
| A04 AU-04 | `expires_at` is written and reported but used for no decision, while validity is judged by the calendar date | A04 | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L718 | `/health` gives `expires_at` out and does not test it (HCS L44) | SP-S091 | C |
| A08 VO-07 | "A still-open trade is left NULL so a later run picks it up": every run selects only its own date's rows and … | A08, A03, A16 | ISSUE; AGREED (VO-C) | AFR L1540 | The trade review marks such a row "DETECT", otherwise "BACKFILL" (DTR L466-467) | RP-S053 | C |
| A08 VO-12 | The outcome values written by the backfill: `NO_FILL` beside the fill price and P&L that a cancelled, failed or … | A08, A10, A03 | ISSUE (minor), with an UNKNOWN part; AGREED (VO-B) | AFR L1545 | The review looks only whether `actual_result` is filled, not at its value (DTR L467) | RP-S053 | C |
| A08 VO-16 | The row's contract points and the residue: the JSON columns can hold the non-standard tokens `NaN` and … | A08 | ISSUE (minor), with MATCH parts; AGREED (VO-B) | AFR L1549 | The review is the one reader of the JSON columns | RP-S053 | C |
| A17 UN-03 | The one service that runs as `root` executes a script and the Python code of a folder that an ordinary user and … | A17, A04 | ISSUE (without an established intent); T1 AGREED, Phase 2 (G1) | AFR L2711 | The evening check compares the script with the deployed commit | SP-S181 | C |
| A17 SE-04 | The watched list leaves out most of what decides how the machine runs, among it the controls' own files, and … | A17, A02 | ISSUE; T1 AGREED, Phase 2 (G9) | AFR L2734 | The evening check compares every file that git tracks with the deployed commit | SP-S181 | C |
| A17 SE-11 | When the monitor cannot read its settings, the keys or the log-in log, it goes on with built-in values or an … | A17, A02 | ISSUE (latent); T1 AGREED, Phase 2 (G9) | AFR L2741 | Two readers of A15: the tower takes the status file, the evening check the settings file | CT-S016, CT-S045, SP-S180 | C |
| A17 DD-03 | The lists fix the ten packages that the project names and none of those that come with them, so two … | A17 | ISSUE; T1 AGREED, Phase 2 (G6) | AFR L2747 | The dashboard has a list of its own with fixed versions | DB-S002 | C |
| A14 WT-01 | Without the mail password the watcher neither refuses to start nor counts a mail error: it breaks off at the … | A14, A02 | ISSUE; KNOWN DEFECT (provisional); T1 AGREED, Phase 2 (G5) | AFR L2872 | The canary signs in with the same settings each day and names a failure in its report | SP-S111 | C |

### 5.2 The 30 rows that name a file of A15 without naming the topic

- PI-S011 FACT: a script looked for the paths and names of A15's 230 files in the 1,768 rows of the AFR. 139 rows name one; 109 of them stand in this ledger. The other 30 belong to their topics and are context for the AUDIT:

| Item | Recorded finding (shortened) | Classification; status | Source | Why the row names a file of A15, and A15's side | Statements |
|---|---|---|---|---|---|
| A02 K-28 | `smart_tgt.enabled`: the required master switch reaches no acting consumer | ISSUE; AGREED (T5 G1) | AFR L324 | The capacity page shows this switch, "off" when the key is missing | DB-S176 |
| A03 H-12 | Redundant indexes | ISSUE; AGREED (TG4) | AFR L394 | Named for the tower's index, which the schema declares too (A03 R-27) | CT-S021 |
| A03 Q-22 | Eight methods without a non-test caller, two of them with docstrings that describe a wiring that does not exist | ISSUE; AGREED (TG7) | AFR L456 | The header of the daily statistics names a program that does not exist | CL-S051 |
| A03 Q-26 | runtime behaviour of the range | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L460 | Runtime only; a screen of the dashboard is named as one reader | DB-S106 |
| A03 Y-06 | `candles.ts` is written in different text forms under a text UNIQUE key | ISSUE; AGREED (TG6) | AFR L507 | The excursion run stores candles in the same text form as the daily script | SP-S163 |
| A03 E-14 | the working directory of each process, on which most runtime file paths depend | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L530 | The logger's folder is `logs` below the working folder of the program | CL-S002 |
| A03 G-12 | Other final files written in place: candle CSV, W8 receipt, cron job list, the watcher lock | ISSUE; AGREED (TG10) | AFR L546 | The retired daily report reads the CSV file when the database has no candles | RP-S003 |
| A03 G-17 | The pre-flight auto-fix JSONL has no reader and no retention; the database table it was to precede is never … | ISSUE; AGREED (TG7) | AFR L550 | The dashboard reads the table that no program writes | DB-S155 |
| A04 CL-13 | the environment in which the script clients ran, five of which do not load `.env` themselves | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L708 | One of the script clients is A15's excursion run | SP-S163 |
| A04 TT-06 | The refresh never configures logging: its INFO records (the success, the dry run, an unconfigured notifier) are … | ISSUE; AGREED (TG6) | AFR L739 | The rule for a logger without a set-up, which many scripts of A15 meet too | CL-S094, SP-S019 |
| A05 CM-01 | The module header and two legacy documents describe an earlier, unwired two-helper module; the header's … | ISSUE; AGREED (TG18) | AFR L995 | The daily statistics use three functions of that module | CL-S050 |
| A06 WA-04 | Raw request body text is written to the log on every 400 path without the storage sanitiser; for a UTF-16 or … | ISSUE; AGREED (TG2) | AFR L1158 | The logger writes what it is given and shortens or masks nothing | CL-S002, CL-S007 |
| A07 HG-17 | The Python build and version and the Pydantic version on the production machine | UNKNOWN / NOT ESTABLISHED; no treatment | AFR L1398 | Only a comment of the counters is named | CL-S041 |
| A09 PS-01 | Code-carried descriptions in the sizer that its code does not match: the five-value constraint list … | ISSUE (minor), with MATCH parts; OPEN QUESTION (PS-A, A09-42) | AFR L1676 | The same comment: one step on a number in memory | CL-S041 |
| A11 SB-16 | STM's CRITICAL threshold has no wired callback and STM has no notifier: the "alert" is a log line; the … | ISSUE; AGREED (B07-TG3) | AFR L2206 | Named for the logger's own text that it sends no alert | CL-S001, CL-S002 |
| A11 XF-32 | None of the routes that leave a trade open after its exit leg filled alerts the operator | ISSUE, with MATCH parts; AGREED (B12-TG2) | AFR L2256 | As SB-16 | CL-S001, CL-S002 |
| A11 GT-20 | No code clears `needs_review`, while the store's and CGM's texts describe a clear … | ISSUE, with a MATCH part; AGREED (B15-TG4) | AFR L2284 | The older address for delivery positions hands the flag on; no page asks for it | DB-S125 |
| A11 SH-02 | The exit reason "OPEN" is listed by the spec and the schema and never written | ISSUE; AGREED (B16-TG1) | AFR L2299 | Readers of the innings: the retired daily report and two readers of the dashboard | DB-S056, DB-S067 |
| A11 SH-05 | A failed close keeps the inning "for reconciler recovery", which no code performs, and the EOD clear then drops … | ISSUE; AGREED (B16-TG3) | AFR L2302 | The same reader of the retired report | RP-S001 |
| A12 EQ-23 | After a crash with an intraday trade open, the kill of the same day stops the restart before EOD's recovery can … | ISSUE; AGREED (TG9) | AFR L2426 | Any stored kill silences the liveness check | SP-S101 |
| A12 EQ-25 | EOD's failed cancels, exits, promotions and position reads raise no alert of their own, and the daily summary … | ISSUE, with a MATCH part; AGREED (TG12) | AFR L2428 | Named for the logger, which has files and the standard output only | CL-S002 |
| A12 AR-21 | CHECK8 only logs CO_SL_DRIFT_DETECTED and relies on "alert_watcher relays to Telegram", but the alert watcher … | ISSUE (latent); AGREED (TG12) | AFR L2453 | As EQ-25 | CL-S002 |
| A12 EJ-08 | On a normal day the 15:15 force close's soft kill is active when EOD fires, so EOD neither sets nor resumes a … | ISSUE (minor), with a MATCH part; AGREED (TG10) | AFR L2477 | Named for a corrected text of the evening script about the kill switch | SP-S179 |
| A16 JR-06 | "Every job carries an EXECUTION status AND a FUNCTIONAL status" is the rule; four of the 46 scheduled jobs … | ISSUE; AGREED (G5) | AFR L2635 | Three of the four jobs with a state of their result are A15's: the canary, the list of screened symbols, the trade review | SP-S113, SP-S144, RP-S078 |
| A16 JR-14 | A run by hand, a dry run, a repair, a run for another day and a run on a copy of the database leave the same … | ISSUE; AGREED (G5) | AFR L2643 | One of the examples is A15's list of screened symbols | SP-S142, SP-S144 |
| A14 SV-02 | A severity word that the notifier does not know is sent on the weakest step, without a sign | ISSUE (latent); T1 AGREED, Phase 2 (G1) | AFR L2860 | The log review sends its warning with a word that the notifier knows as an alias | SP-S044 |
| A14 SV-03 | The strategy registry's report is called CRITICAL in its e-mail although the program itself calls it INFO or … | ISSUE; T1 AGREED, Phase 2 (G1) | AFR L2861 | Two of its programs without a severity in the alert file are A15's | SP-S104, SP-S164 |
| A14 DV-04 | When the alert file of a CRITICAL cannot be written, the answer is success if Telegram took the message; the … | ISSUE (latent); T1 AGREED, Phase 2 (G3) | AFR L2866 | The liveness check writes no alert file when Telegram took the message | SP-S104 |
| A14 NC-04 | Five texts of the trading program say that an alert was sent without a look at the result; three of them are … | ISSUE; T1 AGREED, Phase 2 (G3) | AFR L2891 | The system logs show the stored action as it stands | DB-S147 |
| A14 JN-01 | When a Telegram variable is missing, the message about a failed job is dropped, and nine of the ten jobs write … | ISSUE (latent); T1 AGREED, Phase 2 (G4) | AFR L2892 | The journal job is one of the ten that use the job alert (SP, table of section 1) | SP-S153 |

### 5.3 Rows that speak of A15's subjects by word

- PI-S012 FACT: 141 further rows speak of a dashboard, a report, the tower, the watchman, the canary, a liveness or health check, telemetry, evidence files or log lines in their component, area, finding or actual behaviour, without standing above (word search). They belong to their topics; the list serves the AUDIT, so that no point is counted twice: A01 C29, C30, B-01, S-17, S-44, W-24; A02 V-04, V-09, V-13, V-15, T-04, F-10, F-23, F-26; A03 D-03, H-19, H-49, H-50, N-03, P-06, Q-07, Q-25, Y-02, G-01, G-06, G-13, G-24, J-02, J-03, J-11, J-16, J-17, Z-06, Z-08, Z-13, Z-18, Z-21; A04 CL-06, CL-18, AU-11, AU-16, TT-19, TT-20, TT-49, MO-05, MO-06, MO-13; A05 CM-08, IN-02, IN-09, IR-01; A06 WI-08, WI-11, WI-15, WA-01, WA-03, WA-05, WD-09, PQ-05, EV-10, CK-19; A07 SL-10, SL-19, SL-21, SL-24, SR-07, QS-03, HG-13, HG-16, EG-07, XS-02; A08 FC-09, FC-12; A09 PD-11, PD-12, PD-13, FL-18, GA-03, XC-01; A10 AL-05; A11 RQ-03, RQ-22, RQ-23, SB-12, XF-10, XF-17, XF-21, XF-37, GT-13, LC-05; A12 AM-07, AM-12, EQ-22, EQ-28, AR-06, AR-16, AR-27, AR-28, AR-49, AR-51, EJ-09, EJ-13, EJ-14; A13 KE-03, KE-06, KE-08, KE-15, KE-21, BK-09, RV-08; A16 SD-01, SD-04, SD-05, SD-14, JR-02, JR-04, JR-07, CW-01, CW-02, CW-03, CW-04, CW-05, CW-06, CW-10, CW-12, CW-18, CW-19; A17 UN-05; A20 TR-01, TR-02, NT-01, NT-02, LG-03; A14 SV-01, SV-04, DV-05, DV-10, WT-06, JN-04, JN-06, TE-01.

## 6. Other mentions of A15, listed and counted

- PI-S013 FACT: every line of the approved records, of the registers and of the AUDITs that names A15 was found by a search for the word, read and put into one of the kinds below. A script proves that the lists hold exactly the lines found. Line numbers are those of the files at `5b4adb07`.

### 6.1 The approved records: 167 lines

| Kind | Lines | Places |
|---|---|---|
| Owner rows (sections 2.1 and 2.2; for A11 the row of its index) | 17 | A01 L311; A02 L348; A03 L412; A04 L421; A05 L473; A06 L538; A07 L549; A08 L513; A09 L642; A10 L495; A11 L1276; A12 L621; A13 L499; A14 L571; A16 L490; A17 L504; A20 L442 |
| Rows of items that stand in this ledger | 47 | A13 L359, L372, L373, L376, L395, L396, L400; A14 L406, L411, L418, L420, L425, L433, L443, L444, L463, L464, L466, L467, L485; A16 L340, L347, L350, L351, L358, L360, L362, L365, L366, L368, L369, L370, L372, L374, L392, L395, L399; A17 L365, L368, L369, L396, L397, L412, L419; A20 L337, L338, L353 |
| Lists of boundaries, scope and names | 31 | A01 L154; A02 L136; A03 L147; A04 L39, L144; A05 L39, L43, L205; A06 L45, L229, L763; A07 L47, L164, L168; A08 L41, L181; A09 L39, L138; A10 L159; A11 L50, L187; A12 L137; A13 L147; A14 L36, L139; A16 L36, L136; A17 L36, L140; A20 L36, L123 |
| Other lines | 72 | next table |

| Record, lines | What they say about A15 | Where it stands here |
|---|---|---|
| A02 L77 | the dashboard has a configuration tree of its own, with its own copy of the trading hours | 2.1, A02 F-40 |
| A02 L355, L472 | the dashboard's reads of K-17 and the claim of the status table of K-05 go to A15 and A16 | 2.1, A02 K-05, K-17 |
| A03 L40, L41, L177 | the intended relation of the dashboard's `paths.analytics_db` to the main database is A15's question; the machine's own settings stay UNKNOWN | 2.1, A03 Y-12 |
| A03 L120 | `capture_metrics_baseline.py` writes into the analytics database; its readers are scripts of A15 and A18, the tower and the dashboard | SP-S130, SP-S194, CT-S025, DB-S037 |
| A03 L178 | what the dashboard shows of the tower's results, and to whom, is A15's | 2.1, A03 E-35, E-39 |
| A03 L419, L611 | the dashboard and report readers behind U-13 and H-15 are A15's | 2.1, A03 U-13, H-15 |
| A04 L428 | the dashboard, the health endpoint and the second cost calculation of the daily report are A15's | 2.1, A04 CL-28, AU-33, CG-13 |
| A05 L59, L119 | `core/daily_stats.py` is a caller of `core/candle_math.py`; its own caller is A18's recorder | CL-S050, CL-S051 |
| A05 L165, L213, L702 | a correction of A05's STUDY: the notifier and the delivery of the ban list's alerts are A14's, not A15's | no side of A15 |
| A05 L173, L198 | the excursion run writes candles in the same text form as the daily script | SP-S162, SP-S163; 5.2, A03 Y-06 |
| A05 L174 | two A15 reports find candles by the characters for hour and minute; two readers take the presence of rows as completeness | 2.1, A05 CA-04, DC-03, XC-05 |
| A05 L188 | the candles go to A15's reports, tower and scripts, the CSV file to the daily report | 2.1, A05 DC-06, DC-07 |
| A05 L189 | A15's comparison of candles looks for the number of a symbol in a table that no schema creates | 2.1, A03 U-15, A05 XC-03 |
| A05 L192 | observability is left to A15 and A16; the tower makes findings of heartbeats, end mark and table contents | CT-S017, CT-S025, CT-S046 |
| A05 L480 | summary: presence of rows as completeness, the tower's freshness stage, the fallback and the keys of the daily report | 2.1, A05 |
| A05 L493, L707 | in the agreed treatments, logging stays with A15 | Phase 2 inputs as recorded |
| A05 L760 | an entry in the list of evidence files: the health signals handed to A15 and A16 | 2.1, A05 |
| A06 L78, L218 | the trade review states an identity between the stored signals and the audit sums, which does not hold on several ways | 2.1, A06 WI-18; RP-S057 |
| A06 L150, L205, L213 | the evidence recorder and the counters on a signal's way are A15's | 2.1, A06 EV-09; CL-S026, CL-S030 |
| A06 L215, L243, L345, L396 | A15's readers hold status words that no code writes; two test the word DUPLICATE as a part of the text; `/metrics` counts TRADED | 2.1, A06 XA-01, EV-07; RP-S022, SP-S196 |
| A06 L290 | UNKNOWN: how A15's readers treat the job `pb01_capture`, how the reports show the count differences, how long the recorder's write takes | 2.1, A06 WD-15, WI-18, EV-09 |
| A06 L341 | the queue fields of `/metrics` stay 0 and the dashboard's row shows UNAVAILABLE | 2.1, A06 WD-13; DB-S228 |
| A06 L548 | summary: readers of statuses that no code writes, the identity of counts, the queue fields, the recorder's write to disk, `expires_at` on the dashboard | 2.1, A06 |
| A06 L659, L661, L669, L735 | monitoring, reporting and evidence as parts of agreed treatments | Phase 2 inputs as recorded |
| A07 L88 | the daily report takes the group of a strategy from `strategies/taxonomy.py` | 2.1, A07 SL-42 |
| A07 L126, L183 | the readers outside A07 and their handling of several rows for one signal | 2.1, A07 SR-28, SR-30 |
| A07 L373 | an open boundary (IC-009): which topic applies A02 K-05's KNOWN DEFECT test to the words "never lies" of the status table; the A02 record names A15 for the dashboard | 2.1, A02 K-05; PI-P003 |
| A07 L416 | the readers of `strategy_metrics` are A15's (IC-540) | 2.1, A07 SL-45 |
| A07 L560 | summary: logger without a handler, status families, several rows for one signal, the recomputed minimum, the counters, rounding, gate states shown as "Signal Rejected" | 2.1, A07 |
| A08 L165 | the results of A08 go to the daily review, the status report, the telemetry and the fingerprint | 2.2, A08 XW-22 |
| A08 L214, L246 | the owner of `ops_dashboard/` is A15; whether its name tables were used is UNKNOWN | 2.2, A08 XW-04, XW-22 |
| A08 L520, L765; A09 L921; A10 L743 | summaries of the handoffs: A15 receives at least one | 2.2 |
| A10 L498 | AS-M01, the dashboard's display of the declared `order_protocol`: a fact at the interface, not counted | section 8 |
| A11 L165 | the boundary: the excursion script, the other readers of the four tables and the telemetry; none feeds a trading decision | 2.3 |
| A11 L359 | `reports/` is A15's by the index | – |
| A14 L71 | the tower has a mark with which a person stops the repetition of a finding | CT-S008, CT-S027 |
| A14 L110 | 22 of the 118 calls that send an alert stand in A15's files | SP, table of section 1; CT-S029, CL-S028, CL-S042, RP-S002 |
| A14 L131 | canary, evening script and dashboard count waiting files; the dashboard shows an empty table; two programs hand log lines to a model | 2.2, A14 WT-03, TE-05; DB-S033, DB-S160 |
| A14 L199 | before the AUDIT opens a finding of its own it searches the A15 parts already recorded, A02 K-17 among them | 2.1, A02 K-17; PI-P002 |
| A14 L592; A16 L506 | the order of the topics at the opening of A14 and A16 | – |
| A16 L498 | the reports, the tower, the dashboard and the canary's own audit stay with A15 | PI-S010 |
| A17 L57, L70, L116, L207 | the evening comparison of the running folder with the commit, Monday to Friday | 2.2, A17 UN-08, DH-03, DH-10; SP-S181 |
| A17 L127 | the dashboard has a package list and an environment of its own | 2.2, A17 DD-09; 5.1, A17 DD-03 |
| A17 L264 | the evening report names the commit; each evidence record carries a value over the program files | SP-S181, CL-S024 |
| A17 L511 | the evening check, the tower, the dashboard and the page `/health` stay with A15 | PI-S010 |

### 6.2 The registers and the index

- PI-S014 FACT, OIR: 39 lines. 31 are the Owner fields of section 3; the other 8 are other fields:

| OIR lines | Entry | What they say about A15 | Where it stands here |
|---|---|---|---|
| L1223 | A03-33 | two copies of the list of counted trades, one of them without PENDING_FILL, are A15's; handed over, not asked there | SP-S199, DB-S038 |
| L3935 | A07-12 | the impact of a check that scored zero depends on A15's readers | 2.1, A07 SR-03 |
| L5539 | A09-42 | the text on the counter of the sizer is A02's file and A15's mechanism | 2.2, A09 PS-02 |
| L6309 | A10-24 | the readers of the stored entry order are A12's and A15's | 2.2, A10 AS-06 |
| L7800 | A11-76 | a note: two A05 records give the list of parts to A15; by the index the file is A02's and its reader A15's | 1.2, A02 |
| L8509, L8510 | A16-11 | the dashboard's side of the word "will trade" stays with A15 | 2.2, A16 CW-20 |
| L8570 | A16-15 | the canary's own audit belongs to A15 | 2.2, A16 JR-18 |

- PI-S015 FACT, AFR: 78 lines: the 60 rows of PI-S004 and 18 paragraphs. One of the rows, A03 D-07 (L371), also holds "A15" as the number of an assumption in `docs/SYSTEM_ASSUMPTIONS.md`; the topic stands in the Owner text of its record, so it stands in section 4. The paragraphs are agreed or open inputs for Phase 2, or say what stays with other topics, and remain as recorded:

| AFR lines | Topic, group | What they say about A15 |
|---|---|---|
| L202 | A02, T3 G3 | the ownership of the limits for a signal's age is to be settled with A07, A15 and A18 |
| L913 | A05, the round | logging stays with A15 |
| L1097, L1101 | A06, TG3, TG5 | monitoring parts stay with A15 and A20 |
| L1107, L1109, L1115, L1119 | A06, TG8, TG9, TG12, TG14 | reports as a part that crosses to A15 |
| L1117 | A06, TG13 | "A15 owns reporting/evidence presentation" |
| L1619 | A09, PS-A | the text of PS-02 is A02's file and A15's mechanism |
| L2037, L2085, L2103, L2106, L2107 | A11, GT-07, SH-12, SH-19, SH-24, SH-25 | pointers: the daily review, the reader of the list of parts, a text of the dashboard, the joins of the readers and the reports are A15's |
| L2598 | A16, what stays elsewhere | the dashboard's side of CW-20 and the canary's own audit |
| L2692, L2780 | A17, A20, what stays elsewhere | the evening check, the tower, the dashboard, `/health` and the watchman |

- PI-S016 FACT: the Decision Register names A15 in 23 lines, the Topic Completion Register in 12 and the index in 30: the order of the topics, the opening (D-76), boundaries, and A15's own entries. The index adds one boundary that no item carries: "A15 owns the monitoring and reporting of data-quality telemetry" (entry A05, L96). A15's side of it: the tower's stages for fresh data (CT-S024, CT-S025), the comparison of candles (SP-S070 to SP-S075), the state of the feed in `/health` and in the count of parts (SP-S090, CL-S043).

### 6.3 AUDITs, STUDIES and evidence files

- PI-S017 FACT, AUDITs: 1,092 lines (503 table rows, 589 lines of prose). 618 belong to records of the ledger. The other 474:

| Kind | Lines | Places |
|---|---|---|
| Handoff rows and lines (what they add: section 7) | 123 | A02 L538, L547, L548, L555, L2444; A03 L635, L1084, L1085, L1491, L1813, L2306, L2666, L3181, L3519, L3895, L4455, L4868, L5335, L5384; A04 L799, L1287, L2484, L2901, L3607, L4206, L4989, L5031, L5048; A05 L735, L1101, L1390, L1680, L2011, L2722, L2971, L3274, L3279, L3288, L3334; A06 L1522, L2273, L3233, L4957, L5219, L5979, L6181, L6551, L6554, L6635; A07 L1212, L1637, L2132, L2524, L3011, L3440, L3798, L4327, L4438; A08 L1064, L1535, L2022, L2558, L2960, L2963, L3293, L3300, L3414, L3419, L3431; A09 L1189, L1620, L1629, L2090, L2099, L2648, L3182, L3516, L3523, L3816, L3911, L3923, L3927, L3930; A10 L1443, L1845, L2218, L2221; A11 L2444, L4072, L5841, L7659, L7675, L9332, L10353, L10915, L11682; A12 L705, L1746, L2068; A13 L708, L901, L1147, L1172; A14 L592, L757, L950, L1084, L1187, L1474, L1516; A16 L557, L826, L1135, L1168; A17 L521, L705, L920, L1075, L1110; A20 L424, L647, L809, L847 |
| Lists of boundaries, scope and coverage | 72 | A02 L602; A03 L23, L3219; A04 L22, L854; A05 L24, L776, L1138, L2439, L3009, L3553; A06 L24, L500, L2345, L2346, L4099, L4111, L5302, L6056, L6866; A07 L24, L29, L673, L1294, L1737, L2261, L2266, L2595, L3087, L3515, L3516, L3903, L3911, L3914, L4689; A08 L23, L65, L734, L740, L1610, L1616, L1617, L1621, L2105, L2636, L2644, L3041, L3047, L3048, L3053, L3726, L3730; A09 L23, L793, L1702, L1709, L1710, L2182, L2727, L3266, L3273, L3274, L3279; A11 L25, L9569; A13 L25; A14 L26, L617, L1350; A16 L25; A17 L25; A20 L25 |
| Other lines: an item of the ledger quoted at another place, sources, open points | 279 | A01 L703, L2561, L2581; A02 L880, L884, L1375, L2392; A03 L167, L832, L1547, L2361, L2366, L3201, L3240, L3241, L3577, L3581, L3582, L4515, L5713, L5714; A04 L447, L871, L935, L964, L972, L1136, L2591, L2973, L2976, L3696, L3734, L3905, L4675, L4676, L4679, L4702, L4708, L4788, L4966, L5012, L5325, L5343; A05 L407, L817, L848, L851, L1179, L1513, L2143, L2149, L2519, L2524, L2526, L2778, L2813, L2830, L2942, L2959, L2999, L3032, L3072, L3080, L3100, L3108, L3111, L3562; A06 L255, L335, L373, L383, L408, L535, L2442, L2445, L2462, L6118, L6137, L6150, L6152, L6251, L6252, L6594, L6597, L6700, L6701, L6767, L6806, L6881; A07 L96, L148, L153, L171, L185, L190, L242, L263, L272, L282, L708, L713, L737, L860, L886, L1274, L1315, L1326, L1329, L1462, L1669, L1692, L1697, L1698, L1700, L2231, L2244, L2513, L3066, L3067, L3116, L3531, L3733, L3784, L3785, L3862, L3865, L3868, L3957, L4254, L4262, L4353, L4386, L4583, L4633, L4709; A08 L176, L191, L212, L262, L343, L584, L592, L719, L1234, L1626, L1644, L1682, L1696, L1773, L1777, L2046, L2079, L2134, L2169, L2216, L2676, L2708, L3078, L3123, L3215, L3237, L3356, L3367, L3368, L3375, L3540, L3543, L3545, L3547, L3549, L3765; A09 L93, L237, L364, L597, L607, L613, L628, L642, L665, L667, L699, L1241, L1636, L1762, L2122, L2132, L2254, L2272, L2798, L3214, L3248, L3249, L3250, L3298, L3323, L3326, L3330, L3336, L3352, L3388, L3558, L3580, L3581, L3592, L3594, L4368, L4472; A10 L358, L635, L1465, L2430; A11 L446, L448, L462, L463, L464, L513, L524, L554, L567, L579, L920, L1086, L1101, L1130, L1137, L1173, L1237, L1238, L1239, L1253, L1260, L1296, L1316, L2802, L2812, L4406, L4411, L6276, L7618, L9671, L9672, L9673, L9686, L9745, L10017, L10460, L10642, L10685, L10705, L11735, L11920, L12148, L12152, L12153, L12154, L12155, L12156, L12157, L12158, L12412, L12413, L12623, L13012, L13044, L13050; A13 L1287; A14 L174, L1273, L1462, L1468; A16 L215, L1301; A17 L374, L1088; A20 L655, L662, L765 |

- PI-S018 FACT, counted and not listed: STUDIES 265 lines (A01 13, A02 22, A03 43, A04 3, A05 37, A06 39, A07 43, A08 24, A09 5, A11 7, A12 2, A13 1, A14 11, A16 5, A17 8, A20 2); evidence files 1,307 lines (A01 32, A02 149, A03 232, A04 100, A05 112, A06 135, A07 126, A08 92, A09 53, A10 4, A11 91, A12 5, A13 16, A14 61, A16 59, A17 33, A20 7).

## 7. What the handoff rows add beyond the names of the records

- PI-S019 FACT: the 123 handoff rows and lines of the AUDITs and the owner rows of the records were read one by one. Beyond the items above, and beyond the parts of A15 that the map names (section 1.2), they add these points:

| Place in the AUDIT | Point | A15's side at the baseline |
|---|---|---|
| A02 L538 | an error of the settings becomes a CRITICAL finding of the tower | re-read: CT-S018 |
| A02 L547, L548, L555 | what liveness check, canary and evening script do when the settings cannot be loaded | re-read: SP-S198 |
| A03 L1085 | live figures inside the text that identifies a finding; a query of the journal that misses a column; tables that only A15 writes | CT-S011, CT-S022; SP-S154; SP-S153, CT-S042 |
| A03 L1813 | the list of executed states in the evening script lacks PENDING_FILL; the dashboard's comments name `capital/state_store.py` | re-read: SP-S199; DB-S038 |
| A03 L2666 | the docstring of the aggregator says that report, message and score come later, while the same file makes them | re-read: CT-S001. The note on the allocator in the same row concerns A09 and A18; no file of A15 carries it |
| A03 L3519 | sizes without the helper files of the database; values of the script's own process; zeros for a measurement without a sample; one failure takes all six stages; the newest copy can be that of the other database; a file that is no database stops every read of the dashboard; a run on a copy writes the live analytics file | SP-S130, SP-S131, SP-S132; CT-S013, CT-S049; DB-S062, DB-S030, DB-S227; SP-S194. For a sample taken by hand the row leaves the KNOWN DEFECT conditions of Y-07 to A15 (PI-P004) |
| A03 L4455 | a dry run of the watchman still writes the flow trace and a line in the notes; canary and liveness check share their way of delivery | re-read: SP-S019; SP-S104, SP-S112, SP-S114 |
| A04 L4989 | a comment says that broker costs are not in the stored settings copy, against the writer of the copy | re-read: DB-S028, DB-S190 |
| A05 L1390 | a candle without a time passes the filter of the daily statistics, against the helper's text | re-read: CL-S050; CL-S051 |
| A05 L3279; A08 L2963 | the text "OhlcFetcher x5" in the list of parts leaves out one part; its line numbers are old | text only: check and count read name, state, mode and reason (CL-S042, CL-S043) |
| A06 L5219 | the row "Entry Burst" counts stored orders, not the admissions of the throttle | re-read: DB-S176 |
| A06 L6554 | status words that no code writes; a docstring that speaks of a race after storing; three ways to the date; the machine's date in the health server; how zero figures are shown | RP-S021, RP-S022, DB-S051; RP-S086, SP-S195, SP-S093; DB-S040 |
| A07 L1637 | the evidence recorder would class a refusal by age wrongly once the V3 gate enforces; a minimum worked out again for rows without one; counts of calls whose writing failed; the figure 68.99 % | CL-S101; RP-S005; CL-S041; CL-S020 (no source named) |
| A07 L3440 | the daily report reads `gate_state` | re-read: RP-S003 (no sheet uses it) |
| A07 L4327 | the dashboard reads `force_intraday_only` itself, with the default True | re-read: DB-S229 |
| A09 L3182 | three ways of taking a balance as the capital; thresholds of the evening script from the first INIT row; a docstring "fixed width" | RP-S067, RP-S071, DB-S045, DB-S046; SP-S171, SP-S172 |
| A10 L1443 | readers of the stored entry order; two readings that the snapshot does not bear out | section 8 |
| A11 L11682 | A15's side of OIR A03-36 and A03-37, as pointers | CL-S051: the header of the daily statistics names the program that A03-36 speaks of; no A15 file calls the methods of A03-37 |
| A14 L1474, with its sections 11.1 and 11.4 | a program whose text gives Telegram as a way of its alert file; pages on alerts without a source | SP-S164; DP-S019, DB-S160 |
| A20 L424 | the dashboard's rule for a missing verdict is the opposite of what SKIPPED does in the pre-flight (TR-02) | DB-S155, DP-S139 |

## 8. Places where an approved record and the snapshot differ

- PI-S020 FACT, noted at the reading; no other topic's record is changed, and none of the points changes a finding of its topic:

| Place | What it says | What the snapshot shows |
|---|---|---|
| A10 AUDIT L1443 (AS-11, not counted there) | the title "ORDER PLACED — <symbol>" is parsed by `scripts/generate_screened_stocks_csv.py` L9 and L183 | both lines are docstrings that describe an earlier way of working; the program reads the tables `trades` and `signals` (L124-148; SP-S140, SP-S141) |
| A10 AUDIT L1443; A10 record L498 (AS-M01, not counted) | the dashboard "reads and shows" the declared `order_protocol` | it is read (`config_reader.py` L79) and given out by `/api/config` only, which no page asks for (DB-S023, DB-S118, DB-S221) |
| Index, Appendix A, L319 | `check_vm_state.py`: "read-only VM state diagnostics" | two of its flags write into the database (SP-S121; A03 U-01, OIR A03-12, both kept) |

## 9. Points for the AUDIT

- PI-P001: every item with the disposition A in sections 2.1, 2.2, 2.3 and 4 is examined on A15's side; the result names the item and does not count its mechanism a second time.
- PI-P002: before the AUDIT opens a finding of its own it searches sections 2 to 5, the lists of PI-S012 and the points of section 7 for the same mechanism.
- PI-P003: A02 K-05, the dashboard's part: the A02 record leaves the KNOWN DEFECT test to A15 for the dashboard; A16 has examined its own side (CW-20, A16-11), and A07 keeps the boundary open (IC-009). The AUDIT looks at the dashboard's side only (DB-S229) and leaves the boundary open.
- PI-P004: A03 Y-07: whether the conditions for a KNOWN DEFECT are met for a sample of the metrics that a person takes before 05:30 India time.
- PI-P005: the handoffs that ask for a presentation question only (what a page or a report says about a value of another topic) are compared with the intent texts of A15, not with the calculation of the other topic.
- PI-P006: the UNKNOWN items of the ledger stay UNKNOWN; nothing in the A15 files settles one of them.
