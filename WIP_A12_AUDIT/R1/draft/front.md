# A12 — AUDIT: End-of-day, square-off, closure and reconciliation

**Status:** DRAFT — Claude's A12 AUDIT (Document 04, section 4, step 6; D-61, M3), Revision 2; checked independently on 22-Dec-2026, every finding resolved in Revision 1 (section 15.2); ChatGPT's step-7 review of 22-Dec-2026 of Revision 1 found no further required technical correction and required two corrections to the record of the check, made in this Revision 2 (section 15.4); its confirmation of Revision 2 is pending; not approved.
**Date:** [DATE]
**Revision history:** First version, 21-Dec-2026: written by Claude alone from its own static reading of the baseline, in four parts (AM, EQ, AR and EJ, sections 5 to 8) with the A12 side of the inherited items (section 4) and the intent-sources evidence file (section 3), under D-61's lean method (M3: Claude's fieldwork; one independent checker on Rama's GO; ChatGPT's step-7 review). Its results: ISSUE 66, UNKNOWN / NOT ESTABLISHED 5, MATCH 54; KNOWN DEFECT (provisional) given 3. Revision 1, 22-Dec-2026: the 149 findings of the independent check and the 12 further points of its verification resolved by Claude, each re-verified at the baseline (section 15.2): 24 ISSUE records and three MATCH rows added, two MATCH rows changed to ISSUE, one MATCH row withdrawn; the labels, sources, inherited items, questions and tables corrected. Results now: ISSUE 92, UNKNOWN / NOT ESTABLISHED 5, MATCH 54; KNOWN DEFECT (provisional) given 4 and contested 9, so 4 to 13 (section 14). Revision 2, 22-Dec-2026, after ChatGPT's step-7 review of Revision 1 (section 15.4): section 15.2 and the D-61 line of section 1.5 state the sequence of the check exactly and what the first helper's report lacks; the draft question Q-03 names its two cases (sections 6.8 and 11.1); section 15.4 added; no record, result, label or count changed; the intent-sources file is unchanged (Revision 1).
**Purpose and scope:** The comparison of what the legacy code actually does with what was intended, for the whole A12 scope of the Master System Investigation Index (entry A12): the MIS auto-square-off and its timing; the end-of-day square-off; closure classification and the closure-source vocabulary; the order reconciler and its checks; the six end-of-day and reconciliation scripts (functional logic only); residual positions and the handoff into the next session; the 15:15 force close as it touches the close; and A12's side of every item handed to A12 by A01 to A11 and by the Open Issues Register. It audits every STUDY point for the AUDIT, every STUDY UNKNOWN item and every inherited item marked for the AUDIT, and the A12 scope beyond them; it records each result (MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED) with the fields of Document 04, section 5.4. It decides nothing: every issue goes to Rama in the combined issue sheet of step 8 (D-61, M4).
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 21-Dec-2026 and 22-Dec-2026 from the local read-only clone with Read, grep, sed and read-only `git` commands; nothing in it was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and not opened (D-07). Project records: algocore_system `main` at `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a` (written `b3bea6fd`), read only. Broker pages read on 21-Dec-2026 are named in the intent-sources file (its section 2.8).
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A12; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25, D-61 (the A12 opening and its lean sequence M1 to M5) and D-62 (the STUDY's check and the count of 19); Rama's instructions of 22-Dec-2026 on the check (section 15.2); the investigation direction for A12 (ChatGPT, 21-Dec-2026, its section 5 and the M3 clarification); the A12 STUDY (`A12_STUDY_2026-12-21.md`, DRAFT at `b3bea6fd`) and its five evidence files; `evidence/A12_AUDIT_INTENT_SOURCES_[DATE].md`; the A01 AUDIT (section 1.6, the KNOWN DEFECT rule) and the A09 AUDIT (section 1.6, its readings); the A01, A02, A03, A04, A08, A09, A10 and A11 AUDITs, opened at the records cited, and the other prior-topic records through the handoff ledger; the Open Issues Register and the Audit Findings Register (read only; none changed).

Record IDs: AM-nn (part AM, section 5), EQ-nn (part EQ, section 6), AR-nn (part AR, section 7) and EJ-nn (part EJ, section 8). Statement IDs EM-, RC-, SN-, INV- and HO-Snnn, and the STUDY's points (-Pnn) and UNKNOWN items (-Unn), are those of the STUDY's evidence files, unchanged (direction, section 7, tip 4). IS-nnn and IC-nn are rows of the intent-sources file. Another topic's ID carries its topic (for example A04 RD-05, OIR A11-03).

## 1. Purpose, scope, exclusions and boundaries; baseline; method; results and the KNOWN DEFECT rule; record fields and IDs

### 1.1 Purpose

This is the AUDIT of topic A12 (Document 04, section 4, step 6; Document 07, section 5). For every A12 area and flow it compares the actual behaviour, established by the STUDY and re-read at the cited lines of the baseline, with the intended behaviour found in the admitted sources, and records matches, issues and UNKNOWN items (Document 04, sections 5.1 to 5.4; Document 08, section 6). It classifies; it does not decide. No treatment, no repair of the legacy system and no design for the new system is proposed. Section 12 is the proposal for the Audit Findings Register that the direction asks for (its M3 deliverables); the register itself is not changed here.

### 1.2 Scope

- The 13 files of the index's A12 entry (STUDY section 1.1): the seven module files `orders/eod_squareoff.py`, `orders/mis_autosquareoff.py`, `orders/order_reconciler.py`, `orders/closure_classifier.py`, `core/mis_squareoff_timing.py`, `core/mis_blocklist.py` and `core/closure_source.py`, and the six scripts `scripts/backfill_closure_source_w8.py`, `scripts/eod_broker_reconcile.py`, `scripts/eod_cleanup.py`, `scripts/eod_verify.py`, `scripts/reconcile_pnl.py` and `scripts/reconcile_positions.py`, with their callers and callees at the interface, the configuration keys they read and the broker rules they depend on.
- The allocated items: the STUDY's 72 points for the AUDIT (EM-P01 to EM-P26, RC-P01 to RC-P25, SN-P01 to SN-P17, HO-P01 to HO-P04), its 25 UNKNOWN items (EM-U01 to EM-U09, RC-U01 to RC-U08, SN-U01 to SN-U06, HO-U01, HO-U02), the 148 inherited items that the handoff ledger marks A (6 A11 rows, 80 owner-row entries, 33 Owner-text records, 29 Open Issues Register entries; HO-P03), the seven A11 leads and the fourteen handoff points (section 4). Each has a disposition row (section 2). For the six A11 rows, the A11 item IDs that they name are also answered one by one (section 4.2).
- Beyond the allocated items, every statement of the STUDY's EM, RC and SN files was compared with its sources in the part that owns the file (each part's section n.1); records that arose there and answer no allocated item are listed in section 2.7.

### 1.3 Exclusions and boundaries

- D-61 D3: the files of other topics are read at the interface only, and their owners are the topics whose index entries list them (INV-S010): A04 the adapter, the order monitor and the token watcher; A03 the store and schema; A10 the entry and its in-flight recovery semantics; A11 per-position protection and exits; A09 the fund manager and the capital side of G3, CHECK5 and CHECK7; A13 the kill switch; A16 the schedule declarations; A01 the process lifecycle; A14 the notifiers. A finding inside another topic's code is a handoff (section 10), not an A12 ISSUE; an A12 record names the other topic as owner where the A12 side depends on it.
- The 15:15 force close: its mechanics are A04's (A04 MO-17) and its callback, kill reason and kill state A13's; A12's side is the effect on the close (STUDY section 1.2; part EJ, EJ-08).
- The schedule of the six scripts is A16's declaration, cited only (SN-S001 to SN-S003); cron declarations are not taken as proof that a job ran.
- Inherited items keep their original owners, IDs, classifications, statuses and treatments: this AUDIT records the A12 side only, and nothing is transferred or reclassified (section 4).
- Paper-mode branches are not audited (live only; project rule 9); the paper-mode crash-test reports are HISTORICAL intent sources only (IS-140). Tests belong to A19 and are read as stated expectations only, never run (IS-170).
- Credentials (D-07; section 1.10): environment variables by name only; no credential-validity or exposure investigation.

### 1.4 Baseline

Every line reference is to commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21) unless another commit is named. At the first assembly (21-Dec-2026, 23:33 IST) and at Revision 1 (22-Dec-2026, 13:10 IST), `git rev-parse HEAD` in the legacy clone (read-only since the STUDY) returned that commit and `git status --short` was empty; the project clone stood at `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a`, branch `main`, with no tracked change. Which commit production ran is UNKNOWN / NOT ESTABLISHED (STUDY section 1.5).

### 1.5 Method

- **D-61, M3.** Claude did the fieldwork and wrote this AUDIT and its intent-sources file itself; no helper drafted any part of the first version or of Revision 1 (direction, section 7, tip 7). The independent check by one helper ran on Rama's GO, from a brief and a SHA-256 list (direction, R3); two further helpers then verified its findings on sections 5 to 8, on Rama's instruction (section 15.2); none of the three drafted. ChatGPT's step-7 review is the gate before the AUDIT is committed as DRAFT (D-61, M3).
- **Four parts**, one for each body of STUDY evidence: AM (section 5; the EM file's sections 1 to 3 and 7), EQ (section 6; the EM file's sections 4 to 6), AR (section 7; the RC file) and EJ (section 8; the SN file), with the inherited items in section 4 (the HO file). Each STUDY point and UNKNOWN item was allocated to the part that owns its statements; EM-P04, EM-P07 and EM-U05 have an MIS part and an EOD part and are disposed of in both parts, each for its own side.
- **The seven steps of Document 08, section 6**, in every part: (1) start from the STUDY's statements; (2) seek intended behaviour in every Document 04, section 5.1 family, keeping a source that states intent apart from evidence of actual behaviour; (3) search every place a value is read, set, overridden or defaulted (repository searches with the four exclusions); (4) trace each flow on every route (normal, rejection, exception, retry, timeout, restart, shutdown, flag branches); (5) check defaults, fallbacks, constants, units, rounding, time and precedence; (6) consider every Document 04, section 5.3 category and the direction's fifteen issue kinds (section 2.5); (7) record MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED with every section 5.4 field.
- **Intent sources.** Each part's section n.1 records the families it searched and the search terms; every source a part cites has one IS number in `evidence/A12_AUDIT_INTENT_SOURCES_[DATE].md`, with the conflicts between sources (IC-01 to IC-28), Rama's recorded intent (its section 4) and the coverage of the families (its section 5); its "Cited by" column was written by script from the records (step A3 below).
- **Counts** are the output of read-only scripts run on the drafts, last on 22-Dec-2026 (working files, not committed; D-17), labelled by step: A1, the inherited A items (148: section 4.2, 6; section 4.4, 80; section 4.5, 33; section 4.6, 29); A2, the coverage of the allocated items (72 points and 25 UNKNOWN items disposed of, none missing; every record ID named in a disposition table exists); A3, the intent-sources file's "Cited by" column (183 IS rows; 11 cited by no record or MATCH row); A4, the record fields (97 ISSUE and UNKNOWN records, each with all eleven fields of section 1.7); A5, the files cited by each record (section 2.6); A6, the STUDY statements cited by the records of sections 4 to 8 (section 2.8).
- **Work in progress** was saved after each part to the temporary branch `wip/a12-fieldwork` of algocore_system (folder `WIP_A12_AUDIT/`), checked on the remote after each push and never merged into `main`.

### 1.6 Results, classifications, labels and the KNOWN DEFECT rule

- **Results**, as in the A01 to A11 AUDITs: **MATCH** (the code does what the sources intend); **ISSUE** (a difference from intended behaviour; a conflict between sources that the code resolves one way; or, where intent is not established, a defect or weakness of a kind that Document 04, section 5.3 lists, which the code itself demonstrates, the basis being named); **UNKNOWN / NOT ESTABLISHED** (the answer needs runtime evidence that does not survive, or intent is not established and the code demonstrates no such defect). A lack of intent evidence alone does not make an ISSUE. An item with a MATCH part and an ISSUE part is counted as ISSUE, and the record says so ("with a MATCH part"). Where the sources conflict, the conflict is recorded (IC) and no source is chosen; where the conflict leaves the intent for Rama, the record and the draft question say OPEN FOR RAMA (section 11 says why the other conflicts leave nothing to ask).
- **Classifications** (Document 04, section 6): FACT, INTERPRETATION, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION and UNKNOWN / NOT ESTABLISHED; anything Rama must decide is OPEN FOR RAMA. Every legacy intent source is HISTORICAL; committed configuration values are FACT about the file only; production-effective values are UNKNOWN / NOT ESTABLISHED; a broker page is "FACT (web, 21-Dec-2026)" for what it says on that date.
- **Severity words** are used only where the record gives their basis. **"Minor"**: the case changes no order, exit, close, stored status or capital figure and no alert. **"Latent"**: the case needs an input, a configuration value, a switch setting or a wiring other than the committed ones, or a server answer whose form is not established.
- **The KNOWN DEFECT rule** is the A01 AUDIT's, section 1.6, applied unchanged: an item is a KNOWN DEFECT only when all four conditions hold: (a) the code implements a mechanism for the case; (b) by the language semantics that mechanism fails for certain whenever the case occurs; (c) the case is one that the code itself or an intent source says it handles, and it can arise under the documented set-up; (d) the outcome contradicts every intent source found. The readings of the approved A09 AUDIT, section 1.6, apply: (b) fails only for unwired mechanisms, mechanisms that work as their sources intend, or outcomes that are not certain; "(c) not established" for a server or broker answer whose form is not established; "(c) fails" for a wiring that the documented set-up does not produce. Each ISSUE record states the test: given, with the four conditions; contested (next bullet); considered and not given, with the condition that fails; or not considered, where no mechanism exists to test (a missing guard is not a failing mechanism). A conflict between the sources is one ground everywhere: condition (d) fails, so the label is considered and not given.
- **Two readings, and the label "KNOWN DEFECT contested".** The approved rule leaves two points open for some A12 records. Condition (b): where the outcome needs a second event in a short time window (a fill during a cancel, a kill raised during the fire), this AUDIT reads (b) as failing, because the mechanism does not fail each time it runs; if the case is taken as "the event has fallen in the window", (b) holds. Condition (c): where the case is named by the code itself but the broker's answer is known from HISTORICAL records only, the A09 reading says "(c) not established"; if the code's own naming is enough, (c) holds. Three contested records turn on the first point (AM-08, EQ-02, EQ-19) and four on the second (EQ-09, AR-28, AR-29, AR-44); for two more the sources themselves can be read in two ways as to what the case is (EQ-28, condition (b); AR-46, condition (c)). A record that meets all four conditions on the other reading is labelled contested: both outcomes are stated, the label is not given, and it is counted in its own column, so that the total is a range (sections 14 and 15.3). The choice of reading is put to ChatGPT's review and to Rama's issue discussion; the A11 AUDIT used the same label for its contested items. Every KNOWN DEFECT is provisional until ChatGPT's review and Rama's issue discussion; a prior topic's KNOWN DEFECT keeps that topic's record.
- **KNOWN DEFECT given: 4 (provisional):** AM-02 (the MIS unit's Telegram CRITICAL calls the notifier with a wrong keyword, so every call raises), AM-06 (the MIS stop-loss restore cannot place the stop on any failure path), EQ-13 (EOD's PASS 1 looks for working entries under a status that they no longer have) and EQ-21 (a start after 15:30 with no log row leaves the day's flag unset, so the scheduler runs the full fire). **Contested: 9:** AM-08, EQ-02, EQ-09 (its promotion part), EQ-19, EQ-28, AR-28, AR-29, AR-44 and AR-46. The total is 4 to 13. Considered and not given: 59; not considered: 20 (section 14). Five inherited items carry a KNOWN DEFECT label of their owner topic and are counted there (section 4.7). Whether any of them occurred in production is UNKNOWN / NOT ESTABLISHED.
- **Records observations** are true discrepancies in a project record or in the STUDY; they are not counted and change no record (section 9). Facts that the AUDIT found and the STUDY does not state are listed for a later STUDY revision in section 13; no STUDY file is changed.

### 1.7 Record fields, identifiers and conventions

- **Record fields** (Document 04, section 5.4), in every ISSUE and UNKNOWN record (each part's section n.3): area and flow; issue category (the Document 04, section 5.3 kinds, with those also examined); intended behaviour and its source (the legacy text with its file and lines and its IS number, or an approved record, or "not established"); the actual code path (file, function, lines at the baseline); the actual behaviour and the effective value (the committed value; the deployed value UNKNOWN / NOT ESTABLISHED); the evidence (STUDY statement IDs and code lines); the result and its classification, with the KNOWN DEFECT test; the severity or impact, only with its basis; the owner topic; the cross-reference to the allocated items and any inherited item; and whether Rama's intent or decision is needed. MATCH records are table rows with the same information in short form (each part's section n.4).
- **IDs.** Within each part the ISSUE and UNKNOWN records come first, then the MATCH rows: AM-01 to AM-16 and AM-20 to AM-30; EQ-01 to EQ-29 and EQ-30 to EQ-46; AR-01 to AR-29 and AR-30 to AR-52; EJ-01 to EJ-15 and EJ-30 to EJ-41. The IDs between the two groups are not used. Revision 1 kept every ID of the first version: EQ-32 is withdrawn and not used again, AR-42 and AR-44 are ISSUE records under their old numbers, and, no ID below 30 being free in part AR, its records AR-46 to AR-51 are ISSUE records with higher numbers. A bare ID is always this AUDIT's. The prefixes differ from the part letters of the A10 AUDIT (AE, AS, AL, AX) so that no A12 ID can be read as an A10 one (section 9).
- **References.** A section reference that names no document is to this AUDIT (inside part AR, for example, "section 7.5" is that part's handoffs and "section 4.3" this AUDIT's leads); every reference to another document names it ("STUDY section 9.5", "Document 04, section 5.3", "the intent-sources file, section 4"). "Lead n" is a row of section 4.3.
- **Short names** (as in the STUDY's evidence files, sections 0): MIS `orders/mis_autosquareoff.py`; MST `core/mis_squareoff_timing.py`; MBL `core/mis_blocklist.py`; EOD `orders/eod_squareoff.py`; ORC `orders/order_reconciler.py`; CC `orders/closure_classifier.py`; CS `core/closure_source.py`; RP `scripts/reconcile_positions.py`; EC `scripts/eod_cleanup.py`; EVF `scripts/eod_verify.py`; RPL `scripts/reconcile_pnl.py`; EBR `scripts/eod_broker_reconcile.py`; BF `scripts/backfill_closure_source_w8.py`; MAIN `main.py`; SS `core/state_store.py`; SCH `core/schema.sql`; CFG `config/system_config.yaml`; CRG `config/cron_registry.yaml`; CRT `deploy/cron/trading-system.cron`; MW `core/market_windows.py`; CON `core/constants.py`; EV `core/events.py`; DH `capital/drift_handler.py`; FM `capital/fund_manager.py`; KS `capital/kill_switch.py`; OM `broker/order_monitor.py`; ZA `broker/zerodha_adapter.py`; TN `alerts/telegram_notifier.py`; SCR `screening/secondary_screener.py`; OP `orders/order_placer.py`; GM `orders/cnc_gtt_monitor.py`; M22 `docs/web_claude/01_module_instructions/module_22_eod_squareoff.txt`; M25 `docs/web_claude/01_module_instructions/module_25_order_reconciler.txt`; LD `docs/locked_decisions.yaml`; IA `docs/audit/integrity_audit_2026.md`. `orders/order_manager.py` is always written in full. "L" is a line of the file named.
- **Security:** no credential value, token, account identifier, personal name other than Rama's, e-mail address, IP address, key fingerprint or absolute machine path is written (section 1.10).

### 1.8 Points for ChatGPT's review

Set out in section 15.3.

### 1.9 Runtime evidence limit

No production database, log, configuration snapshot or broker record of the legacy period survives in the baseline (STUDY section 1.5; INV-S015). Every committed configuration value is FACT about the file only and every production-effective value is UNKNOWN / NOT ESTABLISHED. Whether any path audited here ran on a given day, with what result, is UNKNOWN / NOT ESTABLISHED (AM-12, EQ-22, AR-24, EJ-13). Legacy comments, documents and reports that state runtime facts (for example the integrity audit's counts or the backfill's figures) are HISTORICAL accounts, not surviving evidence.

### 1.10 Security restriction

The project's security rule, applied verbatim: "Never write passwords, API secrets, tokens, TOTP secrets or other credential values into any file; name the type and location only." `config/accounts.csv`, `.env*` files, `*.local.yaml` files and `*token*.json` files were never opened, and every repository-wide search excluded them. Credential variables are named only (`ZERODHA_API_KEY`, `ZERODHA_ACCESS_TOKEN` and the per-account variable that the account registry names; EJ-01, EJ-02). No legacy account identifier and no machine path from the crontab is reproduced. No credential or security issue, alert or register entry is made (D-07).

## 2. Audit coverage matrix

Every allocated item has a disposition row in the part that owns it (each part's section n.2, and section 4); the lists below were built by script from those rows (step A2). Listing an item here classifies nothing beyond its record.

### 2.1 By part

| Group | AM (section 5) | EQ (section 6) | AR (section 7) | EJ (section 8) | Sections 4 and 9 | Distinct items |
|---|---:|---:|---:|---:|---:|---:|
| Points for the AUDIT | 10 | 18 | 25 | 17 + HO-P02 (section 8.2.3) | HO-P03, HO-P04 (section 4); HO-P01 (section 9) | 72 (EM-P04 and EM-P07 are in both AM and EQ) |
| UNKNOWN items | 4 | 6 | 8 | 6 | HO-U01, HO-U02 (section 4.3) | 25 (EM-U05 is in both AM and EQ) |
| Inherited items marked A | — | — | — | — | 148 (sections 4.2, 4.4 to 4.6) | 148 |
| A11 leads and handoff points | — | — | — | — | 7 + 14 (section 4.3) | 21 |
| Records: ISSUE / UNKNOWN / MATCH | 14 / 2 / 11 | 28 / 1 / 16 | 36 / 1 / 15 | 14 / 1 / 12 | — | 92 / 5 / 54 |

### 2.2 The 72 points for the AUDIT

- EM-P01 to EM-P26: part AM (section 5.2.1) EM-P01 to EM-P07, EM-P19 to EM-P21 (EM-P04 and EM-P07 for the MIS side); part EQ (section 6.2.1) EM-P04 and EM-P07 (the EOD side), EM-P08 to EM-P18, EM-P22 to EM-P26.
- RC-P01 to RC-P25: part AR (section 7.2.1).
- SN-P01 to SN-P17: part EJ (section 8.2.1).
- HO-P01: section 9 (a records observation, resolved by D-62); HO-P02: section 8.2.3 and EJ-11; HO-P03: section 4 (every A item disposed of); HO-P04: section 4.3 (leads 6 and 7 carried unresolved).

### 2.3 The 25 UNKNOWN items

- EM-U01 to EM-U09: part AM (section 5.2.2) EM-U01, EM-U02, EM-U05 (the MIS side), EM-U06; part EQ (section 6.2.2) EM-U03, EM-U04, EM-U05 (the EOD side), EM-U07 to EM-U09.
- RC-U01 to RC-U08: part AR (section 7.2.2). SN-U01 to SN-U06: part EJ (section 8.2.2). HO-U01, HO-U02: section 4.3.
- 24 of the 25 stay UNKNOWN / NOT ESTABLISHED in full: the AUDIT found no surviving runtime evidence for them; where the AUDIT re-read the code behind an item, the record states the static fact and leaves the occurrence UNKNOWN. SN-U02 stays UNKNOWN for `reconcile_pnl.py` only: for the backfill the baseline holds a HISTORICAL record of one run (EJ-12).

### 2.4 The inherited items

Section 4: the six A rows of the A11 AUDIT's section 13.1 (section 4.2), the seven A11 leads and the fourteen handoff points (section 4.3), the 80 owner-row entries (section 4.4), the 33 Owner-text records (section 4.5) and the 29 Open Issues Register entries with Owner A12 (section 4.6); items marked R or C and the 19 mention-only entries are carried as recorded (section 4.7).

### 2.5 The direction's fifteen issue kinds (its section 5, item 4)

Each kind was looked for in every part. The records in which a kind was found, or checked and found to match, are listed; a record may serve more than one kind. UNKNOWN records AM-12, EQ-22, AR-24 and EJ-13 hold the runtime occurrence of every kind.

| # | Issue kind | ISSUE and UNKNOWN records | MATCH records |
|---|---|---|---|
| 1 | Configured against effective timing and cutoff values | AM-04, AM-09, AM-10, AM-14, EQ-01, EQ-03, EQ-21, EQ-24, AR-42, EJ-05, EJ-06, EJ-10 | AM-20, AM-21, AM-29, EQ-30, EQ-42, AR-33, EJ-30 |
| 2 | Quantity, side, product and order-type errors | AM-01, AM-08, EQ-08, EQ-09, EQ-10, EQ-19, AR-01, AR-11, AR-15, AR-16, AR-17, AR-19, AR-29 | AM-23, AM-24, AM-26, EQ-34, EQ-35, EQ-36, EQ-37, AR-31, AR-37 |
| 3 | Local and broker status disagreement; competing sources of truth | AM-03, AM-05, AM-15, AM-16, EQ-29, AR-01, AR-09, AR-10, AR-13, AR-14, AR-20, AR-25, AR-28, AR-44, AR-46, EJ-02, EJ-03, EJ-04, EJ-05, EJ-06, EJ-14 | AR-36, AR-40, EJ-31, EJ-32, EJ-33 |
| 4 | Premature closure or closure without a confirmed fill | EQ-14, EQ-15, EQ-17, AR-04, AR-09, AR-14, AR-20, AR-22, AR-48 | AR-30, AR-36 |
| 5 | Missing, duplicate or inconsistent state transitions | AM-05, EQ-04, EQ-11, EQ-12, EQ-14, EQ-17, EQ-28, AR-05, AR-06, AR-12, AR-15, AR-28, AR-47, AR-50 | EQ-33, EQ-38, EQ-39, AR-30, AR-45 |
| 6 | Partial-fill and residual-position handling | AM-08, EQ-09, EQ-13, EQ-18, EQ-19, AR-11, AR-12, AR-47 | EQ-45, EJ-40 |
| 7 | Repeated execution, idempotency and concurrency | AM-04, EQ-04, EQ-05, EQ-06, EQ-20, EQ-21, AR-26, EJ-02 | AM-22, EQ-30, EQ-31, AR-32, AR-36 |
| 8 | Retries that can duplicate orders or leave positions exposed | AM-07, AM-15, EQ-04, EQ-11, EQ-18, EQ-19, EQ-26, EQ-27, AR-15, AR-17, AR-25, AR-26, AR-27 | AM-25, AM-28, EQ-44, AR-52 |
| 9 | Swallowed exceptions and silent fallbacks | AM-02, AM-06, AM-16, EQ-10, EQ-25, EQ-28, EQ-29, AR-02, AR-06, AR-09, AR-17, AR-22, AR-49, AR-51, EJ-15 | AM-27, AM-30, EQ-38 |
| 10 | Mismatch between the MIS and EOD paths | AM-03, AM-05, EQ-20, EQ-24, EQ-26, EQ-27, AR-07 | EQ-45 |
| 11 | Incorrect closure-source attribution | AM-05, EQ-17, AR-05, AR-07, AR-08, AR-28, EJ-11, EJ-12 | AR-38, AR-39 |
| 12 | Reconciliation that misses or overwrites differences | AR-01, AR-02, AR-13, AR-21, AR-42, AR-44, AR-46, AR-50, EJ-03, EJ-05, EJ-06, EJ-07, EJ-09, EJ-14 | AR-41, AR-43, EJ-32, EJ-34, EJ-35, EJ-37 |
| 13 | Cleanup that removes or resets state prematurely | EQ-07, AR-20, EJ-04 | EQ-40, EQ-46, EJ-36, EJ-41 |
| 14 | Next-session handoff gaps | EQ-05, EQ-23, AR-44, EJ-08, EJ-10, EJ-11 | EQ-41, EQ-43, AR-34, EJ-38, EJ-40 |
| 15 | Missing guards, validation or failure handling | AM-13, AM-14, EQ-02, EQ-03, EQ-06, EQ-23, EQ-25, EQ-26, AR-15, AR-18, AR-21, AR-23, AR-27, AR-48, AR-51, EJ-01, EJ-12, EJ-15 | AR-35, AR-40, EJ-39 |
| — | Texts the code does not follow (Document 04, section 5.3: "documented or stated behaviour that the code does not implement") | AM-01, AM-09, AM-11, AM-14, EQ-12, EQ-16, AR-03, AR-08, AR-47, EJ-01, EJ-04, EJ-05, EJ-08, EJ-10, EJ-12 | — |

### 2.6 The 13 files

The records that cite each file's lines (step A5: a record cites the file's short name followed by a line number, or its path); every file has at least one record.

| File | Records |
|---|---|
| MIS | AM-01 to AM-10, AM-13 to AM-16, AM-22 to AM-29, EQ-12, EQ-20, EQ-24, EQ-26, EQ-27 |
| MST | AM-09, AM-10, AM-20, AM-21 |
| MBL | AM-11, AM-30 |
| EOD | AM-03, EQ-01 to EQ-19, EQ-21, EQ-23 to EQ-31, EQ-33 to EQ-46, AR-05, AR-18, EJ-08 |
| ORC | AM-03, AM-15, EQ-04, EQ-06, EQ-08, EQ-17, EQ-26, EQ-27, EQ-38, AR-01 to AR-07, AR-09 to AR-23, AR-25 to AR-33, AR-35, AR-37, AR-40 to AR-52, EJ-11, EJ-14 |
| CC | AR-07, AR-08, AR-38, AR-47 |
| CS | AR-08, AR-39 |
| BF | AR-08, EJ-12, EJ-39 |
| EBR | EJ-02, EJ-03, EJ-06, EJ-07, EJ-09, EJ-14, EJ-31 to EJ-35 |
| EC | EQ-12, EJ-04, EJ-36, EJ-41 |
| EVF | EJ-05, EJ-07, EJ-09, EJ-14, EJ-15, EJ-37 |
| RPL | EJ-01, EJ-07 |
| RP | EJ-02, EJ-03, EJ-14 |

### 2.7 Records from the scope beyond the allocated items

Named in no disposition row of sections 4 to 8 (step A2): ISSUE AM-13, EQ-24, EQ-28, AR-46, AR-48, AR-50; MATCH AM-20 to AM-25, AM-27, AM-28, AM-30, EQ-31, EQ-35 to EQ-37, EQ-41, EQ-42, EQ-44, EQ-45, AR-32, AR-33, AR-35, AR-39, AR-45, EJ-30 to EJ-35, EJ-37 to EJ-41. The MATCH rows come from the parts' comparison of every statement with its sources (section 1.2); the ISSUE records were added in Revision 1 from the check's reading of the 13 files (section 15.2).

### 2.8 The STUDY statements

Every statement of the EM (77), RC (74) and SN (76) files is cited by at least one record or disposition row of sections 4 to 8, ranges "X to Y" counted in full and the parts' method lines left out (step A6). The HO (17) and INV (11) statements are ledger and inventory facts that describe no behaviour to compare with intent; they give the counts and allocations of sections 1.2, 2 and 4.

## 3. Intended-behaviour sources and conflicts (summary)

The intent-sources file (`evidence/A12_AUDIT_INTENT_SOURCES_[DATE].md`) lists 183 sources (step A3), each with the records that cite it:

| Family (the file's section) | IS rows | Count |
|---|---|---:|
| A12 code texts: docstrings and comments (2.1) | IS-001 to IS-048 | 48 |
| Configuration and the cron registry (2.2) | IS-050 to IS-062 | 13 |
| Module instructions M22 and M25 (2.3) | IS-070 to IS-080 | 11 |
| Locked decisions (2.4) | IS-090 to IS-100 | 11 |
| Design, audit and incident records (2.5) | IS-110 to IS-126 | 17 |
| Operator documents (2.6) | IS-130 to IS-133 | 4 |
| The paper-mode crash-test record (2.7; HISTORICAL; paper) | IS-140 | 1 |
| Broker pages (2.8; FACT (web, 21-Dec-2026)) | IS-150 to IS-152 | 3 |
| Approved project records (2.9) | IS-160 to IS-165 | 6 |
| Tests (2.10; expectations only) | IS-170 | 1 |
| Code texts outside A12 at the interface (2.11) | IS-049, IS-180 | 2 |
| Rows added in Revision 1, all families (2.12) | IS-181 to IS-247 (IS-239 not used) | 66 |

- 11 rows support no record: 4 were searched only (IS-041, IS-062, IS-100, IS-160), and 7 are named only in a part's search list or in section 4 (IS-031, IS-032, IS-038, IS-090, IS-161, IS-163, IS-165); they are kept so that the search is visible.
- Twenty-eight conflicts between sources (IC-01 to IC-28, the file's section 3; IC-14 to IC-28 added in Revision 1) are set side by side and none is chosen; each is recorded in the record named there. Those that leave the intent with Rama are in section 11 (IC-02 and IC-07 in Q-01, IC-03 in Q-02, IC-16 in Q-03, IC-08 and IC-22 in Q-04, IC-11 and IC-21 in Q-05); section 11.3 says why the others leave no question.
- Rama's recorded intent (the file's section 4): no project record states Rama's intent on the A12 behaviours audited here; project rule 9 (live only), D-61 and D-62 (method) and OIR A11-03 (OPEN FOR RAMA, carried) are the project records that bear on A12. Legacy attributions to Rama are HISTORICAL legacy texts, not project decision records.
- Every family of Document 04, section 5.1 was searched, environment variables by name only (the file's section 5).
