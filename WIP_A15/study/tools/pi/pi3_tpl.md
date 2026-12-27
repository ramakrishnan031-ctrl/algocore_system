# A15 evidence: inherited items, part 3 — records that name A15 in their Owner text, register rows, other mentions, points

**Status:** DRAFT — evidence for the A15 STUDY. Checked by Claude against its sources in a separate pass; no independent helper checked it (D-76, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A15.
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from the approved project records and the other A15 evidence files. The columns for item, finding, owner, classification, status and source, the lists of lines and all counts were made by read-only scripts; the columns on A15's side and the tables of sections 6 to 8 are Claude's text.
**Purpose and scope:** The third of three files of the ledger of inherited items of D-76, A2: the AUDIT records that name A15 in their Owner text and stand in no owner row (section 4), the remaining rows of the Audit Findings Register that touch A15 (section 5), every other line of the approved records, registers and AUDITs that names A15 (section 6), what the handoff rows add beyond the names of the records (section 7), places where an approved record and the snapshot differ (section 8) and the points for the AUDIT (section 9). Each item keeps its topic, owner, ID, classification, status and treatment. No item is closed, reopened, transferred or decided again, no other topic's record is changed, and a mention is not made into a handoff.
**Source:** algocore_system `main` at `5b4adb0786bc7de0d2babd0859d24e00bbe0837c`: the approved records, AUDITs, STUDIES and evidence files of A01 to A14, A16, A17 and A20, the Audit Findings Register, the Open Issues Register, the Decision Register, the Topic Completion Register and the Master System Investigation Index, read only on 26 and 27-Dec-2026; the other A15 evidence files for A15's side.
**Related documents:** the A15 STUDY (`A15_STUDY_2026-12-27.md`); `A15_INHERITED_ITEMS_PART_1_COUNTS_MAP_AND_A01_TO_A07_2026-12-27.md` (conventions, counts and map); `A15_INHERITED_ITEMS_PART_2_A08_TO_A20_AND_OPEN_ISSUES_2026-12-27.md`; the other A15 evidence files; the Decision Register, D-13 and D-76.

The conventions of part 1, section 0, apply; the numbering runs on.

## 4. The @@NTXT@@ AUDIT records whose Owner text names A15 without an owner row

| # | Item | Recorded finding (shortened) | Owner | Classification; status | Source | A15's side at the baseline | Statements | D |
|---|---|---|---|---|---|---|---|---|
@@TXT@@

## 5. Rows of the Audit Findings Register

### 5.1 The @@CR@@ rows that name A15 and stand in no other group

The first seven name A15 as a reader of the record or of its subject, the last two as the topic of a neighbouring mechanism.

| Item | Recorded finding (shortened) | Owner | Classification; status | Source | A15's side at the baseline | Statements | D |
|---|---|---|---|---|---|---|---|
@@AFR9@@

### 5.2 The @@NFR@@ rows that name a file of A15 without naming the topic

- PI-S011 FACT: a script looked for the paths and names of A15's 230 files in the @@NAFRALL@@ rows of the AFR. @@NFIL@@ rows name one; @@NFIN@@ of them stand in this ledger. The other @@NFR@@ belong to their topics and are context for the AUDIT:

| Item | Recorded finding (shortened) | Classification; status | Source | Why the row names a file of A15, and A15's side | Statements |
|---|---|---|---|---|---|
@@FIL@@

### 5.3 Rows that speak of A15's subjects by word

- PI-S012 FACT: @@NWOR@@ further rows speak of a dashboard, a report, the tower, the watchman, the canary, a liveness or health check, telemetry, evidence files or log lines in their component, area, finding or actual behaviour, without standing above (word search). They belong to their topics; the list serves the AUDIT, so that no point is counted twice: @@WORL@@.

## 6. Other mentions of A15, listed and counted

- PI-S013 FACT: every line of the approved records, of the registers and of the AUDITs that names A15 was found by a search for the word, read and put into one of the kinds below. A script proves that the lists hold exactly the lines found. Line numbers are those of the files at `5b4adb07`.

### 6.1 The approved records: @@NREC@@ lines

| Kind | Lines | Places |
|---|---|---|
| Owner rows (sections 2.1 and 2.2; for A11 the row of its index) | @@R1@@ | @@RP1@@ |
| Rows of items that stand in this ledger | @@R2@@ | @@RP2@@ |
| Lists of boundaries, scope and names | @@R3@@ | @@RP3@@ |
| Other lines | @@R4@@ | next table |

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

- PI-S014 FACT, OIR: @@NOL@@ lines. @@NOIR@@ are the Owner fields of section 3; the other @@NOLR@@ are other fields:

| OIR lines | Entry | What they say about A15 | Where it stands here |
|---|---|---|---|
| L1223 | A03-33 | two copies of the list of counted trades, one of them without PENDING_FILL, are A15's; handed over, not asked there | SP-S199, DB-S038 |
| L3935 | A07-12 | the impact of a check that scored zero depends on A15's readers | 2.1, A07 SR-03 |
| L5539 | A09-42 | the text on the counter of the sizer is A02's file and A15's mechanism | 2.2, A09 PS-02 |
| L6309 | A10-24 | the readers of the stored entry order are A12's and A15's | 2.2, A10 AS-06 |
| L7800 | A11-76 | a note: two A05 records give the list of parts to A15; by the index the file is A02's and its reader A15's | 1.2, A02 |
| L8509, L8510 | A16-11 | the dashboard's side of the word "will trade" stays with A15 | 2.2, A16 CW-20 |
| L8570 | A16-15 | the canary's own audit belongs to A15 | 2.2, A16 JR-18 |

- PI-S015 FACT, AFR: @@NAL@@ lines: the @@NAFR@@ rows of PI-S004 and @@NPAR@@ paragraphs. One of the rows, A03 D-07 (L371), also holds "A15" as the number of an assumption in `docs/SYSTEM_ASSUMPTIONS.md`; the topic stands in the Owner text of its record, so it stands in section 4. The paragraphs are agreed or open inputs for Phase 2, or say what stays with other topics, and remain as recorded:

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

- PI-S016 FACT: the Decision Register names A15 in @@NDR@@ lines, the Topic Completion Register in @@NTCR@@ and the index in @@NIX@@: the order of the topics, the opening (D-76), boundaries, and A15's own entries. The index adds one boundary that no item carries: "A15 owns the monitoring and reporting of data-quality telemetry" (entry A05, L96). A15's side of it: the tower's stages for fresh data (CT-S024, CT-S025), the comparison of candles (SP-S070 to SP-S075), the state of the feed in `/health` and in the count of parts (SP-S090, CL-S043).

### 6.3 AUDITs, STUDIES and evidence files

- PI-S017 FACT, AUDITs: @@NAUD@@ lines (@@AROW@@ table rows, @@APRO@@ lines of prose). @@AIN@@ belong to records of the ledger. The other @@AOUT@@:

| Kind | Lines | Places |
|---|---|---|
| Handoff rows and lines (what they add: section 7) | @@U1@@ | @@UP1@@ |
| Lists of boundaries, scope and coverage | @@U2@@ | @@UP2@@ |
| Other lines: an item of the ledger quoted at another place, sources, open points | @@U3@@ | @@UP3@@ |

- PI-S018 FACT, counted and not listed: STUDIES @@NSTU@@ lines (@@PSTU@@); evidence files @@NEV@@ lines (@@PEV@@).

## 7. What the handoff rows add beyond the names of the records

- PI-S019 FACT: the @@U1@@ handoff rows and lines of the AUDITs and the owner rows of the records were read one by one. Beyond the items above, and beyond the parts of A15 that the map names (section 1.2), they add these points:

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
