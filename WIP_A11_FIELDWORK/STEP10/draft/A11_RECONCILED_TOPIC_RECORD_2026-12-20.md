# A11 RECONCILED TOPIC RECORD — Position Management, Protection and Trade Exits

**Status:** DRAFT (A11 step 10; Decision Register D-58): prepared by the read-only drafting helper from the files committed at algocore_system main 10a51ac only; not yet checked; not approved; A11 is not closed.

**Date:** 21-Dec-2026 (IST; first complete version of this DRAFT; drafting started on 20-Dec-2026)

**Revision history:** First version: drafted in A11 step 10 (Document 04, section 4, step 10) by the read-only drafting helper of D-58 (2) (method M1; Claude Opus 5.5 at max effort, D-57 (2)), from the files committed at algocore_system main 10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1 only, pinned by SHA-256; every count and list made by a named script (section 25). Not yet checked: the checking helper's checks R1 to R10 and Claude's check of both (D-58 (2)) are to come; not reviewed by ChatGPT; not approved by Rama.

**Purpose and scope:** The RECONCILED TOPIC RECORD of topic A11, position management, protection and trade exits (Master System Investigation Index, entry A11): the authoritative topic document of Document 04, section 4, step 10, which combines the study and the audit in distinct sections and keeps distinct the study findings, the audit conclusions, Rama's decisions and the unresolved OPEN items (Document 07, section 5, line 120; D-25; D-58 (1)). It takes the structure of the A10 record: Part A, the study findings (reconciled); Part B, the audit conclusions; Part C, Rama's decisions; Part D, the unresolved OPEN items, with the points put to Rama with the package, the closure position and an evidence index. It summarises and cites the committed files: results, classifications, severity words, latent labels, KNOWN DEFECT positions, statuses, treatments, counts and IDs are copied exactly; it makes no new finding and decides nothing again (D-58 (1)). Where two committed sources disagree, where a figure is not reproduced by script, or where only the legacy code could settle a statement, it records a POINT (section 23).

**Sources:** All at algocore_system main 10a51ac, read only; SHA-256 (first 8 characters) and the last commit that changed each file, as pinned in this step's start log (draft/START_LOG.md; script l00_pins.py, section 25).
- Topic folder doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/: the STUDY, A11_STUDY_2026-12-12.md, fc61ea51, 5b97a5a (DRAFT); its nine evidence files in evidence/, all last changed at 5b97a5a: A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md 1da6457c; A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md 89b6dad6; A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md 88c976d2; A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md b5e40992; A11_CNC_GTT_PROTECTION_2026-12-12.md 443a50e5; A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md baa1a988; A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md e4ac2bd1; A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md 46e9fb80; A11_SOURCE_FILE_INVENTORY_2026-12-12.md 1a90301c; the AUDIT, A11_AUDIT_2026-12-16.md, f04343e8, e00a1e4 (DRAFT; Revision 1, with the status correction SC-1 of its section 15.5, AUDIT line 13383); its evidence file evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md, 18e8f4b5, 84749ee.
- Registers in doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/: AUDIT_FINDINGS_REGISTER_2026-11-06.md (AFR), 6a59a5a0, b931af7; OPEN_ISSUES_REGISTER_2026-11-05.md (OIR), 77eaca0f, 10a51ac; TOPIC_COMPLETION_REGISTER_2026-11-04.md (TCR), 18e3dde9, 10a51ac; DECISION_REGISTER_2026-11-04.md (DR), e3b2541b, 10a51ac; SOURCE_INVENTORY_2026-11-04.md, 9f76c4d6, dcdc0c5.
- Rules and references: Documents 04 (07276b8c, 08b3bcb), 05 (366ba445, 08b3bcb), 06 (4a5bc654, 6574d4c), 07 (4f6206a4, 08b3bcb) and 08 (08bf9b7c, 08b3bcb) in doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/; the Master System Investigation Index (a022fb38, dcdc0c5); the A10 RECONCILED TOPIC RECORD (d2709d26, 8da2d19; form only) and the A01 to A09 RECONCILED TOPIC RECORDS (A01 2bdf4c80, b25c7e1; A02 a06a3254, b41006e; A03 7a4d1fd6, 6bc2dd2; A04 dcd35f5f, 946468c; A05 eeecbfcf, 4049917; A06 ca099d8f, b243758; A07 fff92e8d, cdb0ee5; A08 d90b0616, 95abcca; A09 de1ec711, 3d46edb; cited by ID only).
- Legacy baseline: trading-system-prod-snapshot, branch main, commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (D-21; written 970aabf), through the STUDY and the AUDIT only; not opened for this record.
- Working material, not committed (D-17), used only where this record says so and never cited as committed evidence: Claude's A11 step-10 plan, Revision 1 (3e77717f); Claude's A11 step-9 resolution, Revision 1 (9edc5249); Claude's A11 step-10 notes on the AUDIT correction candidates (b3740945).

**Related documents:** Documents 04 (sections 4, 5.5, 6 and 11), 05 (section 11.2), 06 (section 4.2), 07 (section 5) and 08 (section 11); the Master System Investigation Index, entry A11; the Decision Register, D-07, D-12, D-17, D-21, D-24, D-25 and D-52 to D-58; the A11 STUDY and its nine evidence files; the A11 AUDIT and its intent-sources evidence file; the Audit Findings Register (section A11), the Open Issues Register (section A11, entries A11-01 to A11-85), the Topic Completion Register (entry A11) and the Source Inventory; the A10 RECONCILED TOPIC RECORD (the form this record follows, D-58 (1)) and the A01 to A09 RECONCILED TOPIC RECORDS (cited by ID).

---

## 1. How to read this record

### 1.1 Parts and labels

The four parts are kept apart, as Document 07, section 5 (line 120) and D-58 (1) require:
- Part A (sections 3 to 8), the study findings, reconciled: what the A11 STUDY established at the baseline, each fact cited to its STUDY section and statement ID, with the refinements the AUDIT made marked "[refined: ...]" and the AUDIT reference.
- Part B (sections 9 to 15), the audit conclusions: the AUDIT's method and totals, KNOWN DEFECT positions and severity words, ISSUEs, UNKNOWN / NOT ESTABLISHED items, intent-source conflicts, questions and cross-topic handoffs, as the AUDIT records them.
- Part C (sections 16 to 18), Rama's decisions: how the A11 issue discussion (batches B00 to B22) and the register commits recorded them, Rama's statements about the legacy system (the RS rows) and the treatment of every ISSUE, in the recorded wording.
- Part D (sections 19 to 25), the unresolved OPEN items: the Open Issues Register entries that stay OPEN, the B22 entries and the records observations, the UNKNOWN items carried forward, the process deviations as recorded, the points carried forward (section 23.1, the one decision point put to Rama with the package; section 23.2, the other points), the closure position and the evidence index.

Labels: the six classifications of Document 04, section 6 (FACT, UNKNOWN / NOT ESTABLISHED, INTERPRETATION, HISTORICAL, KNOWN DEFECT, OPEN QUESTION), as the STUDY (section 1.7, line 68) and the AUDIT (section 1.6, line 53) apply them, KNOWN DEFECT written "KNOWN DEFECT (provisional)". All legacy intent sources are HISTORICAL; committed configuration values are FACT about the file only; production-effective values are UNKNOWN / NOT ESTABLISHED (AUDIT line 53). The results MATCH, ISSUE and UNKNOWN / NOT ESTABLISHED, the KNOWN DEFECT rule (the A01 AUDIT's, section 1.6, conditions (a) to (d), conjunctive) and the severity words "latent" and "minor" are the AUDIT's (section 1.6, lines 52 to 56); this record copies them and decides none of them again. "OPEN FOR RAMA" is the STUDY's label for P7-S129, P7-S130 and P7-S132 (STUDY section 19.1). Phase 2 material is "carried forward, not approved"; B22 suggestions are "Phase 2 investigation inputs only" (section 18). A POINT (P-nn, section 23.2) marks a matter this record cannot settle from the committed files; it decides nothing.

Counts and citations: every count is of the AUDIT as committed at e00a1e4 (DRAFT; Revision 1 with SC-1), before any correction of the five cells of section 23.1; each count names its unit (records, record blocks, rows, entries or IDs) and its counting convention (S9-P01 and S9-P04, section 23.2), and is made by the script named with it (section 25). "AUDIT line n", "STUDY line n", "AFR line n", "OIR line n", "TCR line n" and "DR line n" are line numbers of those files at 10a51ac; "AUDIT 14.2" or "STUDY 3" names a section. Another topic's ID carries its topic (for example A10 AS-08); STUDY statement IDs, AUDIT record IDs, IS, IC and RS numbers and register IDs are written as they stand.

Working material: the three provenance copies named in the header (Claude's step-10 plan, Revision 1; Claude's step-9 resolution, Revision 1; Claude's step-10 notes) are not committed (D-17). They are used only where this record says so, each such use is marked "(working material)", and none is cited as committed evidence.

### 1.2 The baseline 970aabf and the runtime evidence limitation

The legacy system is trading-system-prod-snapshot, branch main, commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (D-21; written 970aabf), DEAD / REFERENCE ONLY. The STUDY read it statically on 11 and 12-Dec-2026 (STUDY header, Source; section 1.3); the AUDIT compared it with intent by static reading only (AUDIT 1.4, line 32). This record did not open it: every statement here about the legacy code is the STUDY's or the AUDIT's, cited to them, and a statement that only the legacy code could settle is listed as a POINT (section 23.2).

Both legacy machines are terminated. Static reading establishes what the code at 970aabf does on each route; it cannot establish what ran in production. Runtime claims stay UNKNOWN / NOT ESTABLISHED, and legacy texts that state runtime facts, including runtime counts, are HISTORICAL accounts (AUDIT 1.9, line 75; STUDY 1.6, line 64; Document 06, section 4.2). Committed, code-effective and production-effective configuration values are kept apart, and production-effective values are UNKNOWN throughout (STUDY 1.6; P7-S064 to P7-S071; STUDY section 17).

### 1.3 Security

D-07 and Document 08, section 11: this record writes no account identifier, personal name other than "Rama", IP address, e-mail address, key fingerprint, absolute legacy machine path or secret value; credential variables are named only. config/accounts.csv, .env*, *.local.yaml and *token*.json are not in algocore_system and were neither looked for nor opened. The STUDY's and the AUDIT's security statements are theirs (STUDY 1.9, line 134; AUDIT 1.10, line 79): the AUDIT records two breaches of the search rule, C-3 and K-1, for which no excluded-file content exposure was established, and the assembler's Round 9 searches as UNKNOWN / NOT ESTABLISHED (AUDIT 1.4 and 1.10); they appear as recorded in section 22. Every save of this record's working folder is scanned for identifiers by the step-10 backup script before it is pushed to the working branch wip/a11-fieldwork, which is never merged into main (D-58 (2)).

## 2. Scope and coverage

- The topic: Master System Investigation Index, entry A11 (lines 143 to 150): order P5; scope "the open-position lifecycle, stop-loss and target management, breakeven, stop-loss breach handling, structure exits, retries, CNC GTT protection and post-entry trade state"; the nine paths orders/smart_tgt_manager.py, orders/breakeven_manager.py, orders/sl_breach_monitor.py, orders/structure_exit_manager.py, orders/tgt_retry_manager.py, orders/slippage_recorder.py, orders/shadow_tracker.py, orders/cnc_gtt.py and orders/cnc_gtt_monitor.py; coverage 11 and 12 (position and exit side); prerequisites A08 to A10; boundary: A11 owns per-position protection and exit decisions, A12 the session close, square-off orchestration and reconciliation, and A11 may cite scripts/reconstruct_excursions.py (A15) and scripts/t2_cnc_gtt_realtest.py (A19).
- The decisions that shaped A11: D-52 (DR line 723; the protective and exit work inside A10's files, rows FH-01 to FH-35 studied and FH-36 to FH-38 cited (D1), the inherited items (D2), the records that name A11 (D3), the seven-part working method (D4) and the helpers' model and effort (D5)); D-53 (DR line 737; the STUDY helpers' effort in Rounds 4 to 10 and Rama's standing instruction on model and effort); D-54 (DR line 751; the AUDIT method: seven parts AU1 to AU7, the allocation, the checks, the timing of the three statements OPEN FOR RAMA); D-55 (DR line 765; the operative allocation manifest, Revision 2, the records observations carried for Rama and the process deviations of the AUDIT fieldwork); D-56 (DR line 779; step 9 as its own gate, its checks C1 to C15 and its helpers); D-57 (DR line 793; Rama's effort instruction of 20-Dec-2026); D-58 (DR line 807; this step's method, the five AUDIT correction candidates, the first commit and the gates).
- The STUDY (A11_STUDY_2026-12-12.md, DRAFT, committed at 5b97a5a; STUDY line 3), in seven parts P1 to P7 (STUDY sections 3 to 9, with sections 10 to 14 for P7's cross-part matters), with its nine evidence files: Part A.
- The AUDIT (A11_AUDIT_2026-12-16.md, DRAFT; Revision 1 with SC-1, e00a1e4; AUDIT line 3), in seven parts AU1 to AU7 (AUDIT sections 5 to 11), with its intent-sources evidence file (84749ee): Part B.
- The issue discussion (Document 04, section 4, step 8): batch B00 (the three STUDY items OPEN FOR RAMA), the themed batches B01 to B21 (the 194 ISSUE findings) and batch B22 (AFR lines 1909 to 2133, "A11 treatment decisions"; AFR line 1913), with the Open Issues Register's A11 section (OIR line 6572 onward) and the Topic Completion Register's entry A11 (TCR line 206): Part C, and Part D for what stays OPEN.
- Step 9 (D-56, D-57; TCR line 206): its results are working material (D-56 (2)); Claude's step-9 resolution, Revision 1 (working material), is used here only for the step-9 carry-over of section 23.2 (S9-P01, S9-P04, S9-X02 and S9-X03), and Claude's step-10 notes (working material) only for the candidate values of section 23.1.
- How this record was made: by the read-only drafting helper of D-58 (2), from the 33 files committed at 10a51ac, each pinned by SHA-256 and by its last commit (draft/START_LOG.md; l00_pins.py: 43 checks, 43 OK). Every count and list is made by a named Python script in draft/work/ from committed files only, its output in draft/raw/; each list script was run twice with equal SHA-256 output (check R10); every script, command, input and output is in the evidence index (section 25). The checking helper's checks R1 to R10 and Claude's check are to come (D-58 (2)); steps 11 to 13 follow, each on its own approval (D-58 (5)).
- What could not be covered: the legacy code itself, which this record did not open (a statement only the legacy code could settle is a POINT); runtime behaviour, which stays UNKNOWN / NOT ESTABLISHED (section 1.2); the AUDIT's assembly scripts (ASSEMBLY/tools/, AUDIT 1.5, line 48) and the step-8 and step-9 working files, which are not committed (D-17), so every count here is made by this record's own scripts and any figure they do not reproduce is a POINT; the working material, which is not committed evidence; and the earlier topics' records, which are cited by ID and not examined again.

---

# PART A — STUDY FINDINGS (RECONCILED)

## 3. A11 in brief

As the STUDY's section 2 (STUDY lines 138 to 146) states it, with its labels and statement IDs; the detail is in section 4 and the AUDIT's results in Part B.
- Reachability (FACT and INTERPRETATION): main.py builds the one OrderPlacer without `default_order_protocol` or `breakeven_manager`, so every new trade carries LIMIT_TRIPLE; on the committed wiring the live A11 paths are those of P7-S006 rows 1 and 3 to 11, 16 and 18, with SmartTgtManager running but holding only recovered rows (P7-S004 to P7-S007). BreakevenManager and SlBreachMonitor are not constructed in non-test code (P3-S007, P3-S008, P3-S010); the structure-exit manager is built only when `structure_exit_enabled` is true, false as committed (P4-S009, P4-S010); the shadow tracker is built and subscribed with `enabled` false as committed, and the slippage recorder is always constructed (P6-S004, P6-S013).
- The first protection (FACT): A10's handlers hand a filled entry to A11 at six protective calls (P1-S001 to P1-S013); the first placement runs synchronously on the order monitor's poll thread (P7-S078); on a target failure after the stop-loss was accepted, the code returns the SL-only result, while the method and module texts describe a raise (P1-S080); the verdict on protection is written by `record_exits_verification` and read only by a report (P1-S084 to P1-S102; P7-S058).
- Failure, retries and the emergency exit (FACT): the TGT-retry manager retries a missing target on its own thread and skips its cycle under SOFT_KILL as well as HARD_KILL (P2-S006 to P2-S013, P2-S025 to P2-S033); the exit retry has no timer, and its 180 s drop runs only when a tick fires (P2-S099, P2-S188); no soft kill is called anywhere in OP, and the exhausted branches call the emergency exit and the hard-kill helper (P2-S105, P2-S107); the emergency quantity is the symbol's net across products (P2-S138, P2-S139).
- The managers (FACT): SmartTgtManager is constructed with `enabled=True` as a literal and receives no trade on the committed wiring (P3-S001, P3-S011, P3-S012); the stated intent of `smart_tgt.enabled` is not applied by the registration gate (P1-S124, P3-S097, P7-S068).
- Exit fills and the close (FACT): an exit fill closes the trade through `close_trade`, whose predicate accepts OPEN, PARTIAL and EXITING (OM L661), and only the two raw EXITING writes (OP L3823, SEM L354) carry no from-state predicate (P7-S009, P7-S021); the partial and full exits, the handoff to A12 and the status writes are at P4-S136 to P4-S146 (STUDY 6.8), the consolidated A12 handoff at P7-S044 to P7-S053 (STUDY 9.5).
- CNC GTT (FACT): the placer's `delivery_enabled` is stored and never read (P5-S003); the selection of the GTT route and its reachability at the committed configuration are at P5-S009 to P5-S015; the monitor's reconcile pass and every outcome at P5-S043 to P5-S061; P5's code runs on the order-monitor, live-feed and reconciler threads (P5-S105 to P5-S107).
- Across the paths (FACT and INTERPRETATION): no per-trade lock or in-flight exit marker is shared across the A11 exit paths, and in every A11 placement the broker call precedes the local record (P7-S029 to P7-S031); the close and the capital release are idempotent across paths by compare-and-swap, the first protective placement is single per ENTRY event, and one GTT is kept per trade by the cache (P7-S040); no in-process alert is raised from a log line (P7-S093).
- Restart (FACT): a new process rehydrates SL, TGT and EOD legs into the fill map by status only (FH-37, cited) (P7-S088); the exit-retry queue is lost at a restart with no database trace (P2-S177, P2-S178).
- UNKNOWN / NOT ESTABLISHED: every runtime question, including the production configuration, whether any of the failure, retry, emergency or restart paths ran, the interleavings and durations, and the broker's answers (STUDY section 17; P7-S116).

The STUDY classifies nothing (no ISSUE or MATCH) and labels no statement KNOWN DEFECT (provisional) (STUDY 1.7, line 68); the AUDIT's results on these facts are in Part B, and the AUDIT's refinements of STUDY statements in section 6.

## 4. Key facts by area

One entry per STUDY subsection of sections 3 to 14 (parts P1 to P7 and P7's cross-part sections), in the STUDY's words, shortened, with its label and the statement IDs that subsection names (the subsection's line range and ID list are in raw/L06_study.txt, script l06_study.py, section 25). The STUDY's statements themselves, with their evidence, are in its nine evidence files (STUDY section 20). A mark "[refined: ...]" names an AUDIT entry that refines a statement cited: a point of AUDIT 2.2 disposed EXTENDED, NARROWED or CORRECTED, or a records observation of AUDIT 13.2 (observations only: "No record of any topic and no STUDY statement is changed by them", AUDIT line 12248); section 6 lists them all.

### 4.1 Part P1: handoff receipt and first protection (STUDY section 3)

- 3.1 The handoff receipt (FACT): OrderPlacer subscribes three handlers at construction (OrderFilled, OrderPartiallyTerminated, OrderStatusChanged); in Live the three events are published by A04's order monitor on its polling thread; three routes reach six protective calls; both protective methods return None and the six calls ignore the value; route (b) then sends the "PARTIAL FILL" alert saying "SL placed" whenever the protective call returns (P1-S001 to P1-S024) [refined: records observation RO-01 on P1-S021 and P1-S145, "Wrong at the baseline on one point", AUDIT line 12262, CONFIRMED by the AU1 check, AUDIT line 12277; CI-03 on P1-S004, AUDIT line 12294].
- 3.2 The manager registrations (FACT): both registrations are made only on route (a), after the protective call, BreakevenManager first, then SmartTgtManager; the BreakevenManager gate cannot be met, and main.py passes no manager (P1-S012, P1-S025 to P1-S030, P1-S121).
- 3.3 The first protective placement, FH-06 to FH-12 (FACT): in `_place_limit_triple_exits` a zero quantity is logged and returns; the target is recalculated from the fill (FH-36, cited) before the `try`; `place_deferred_exits` is called inside `try`, and `except Exception` sends every failure to the generic route (P1-S012, P1-S031 to P1-S083); on a target failure after the stop-loss was accepted the code returns the SL-only result while the method and module texts describe a raise (P1-S080) [refined: records observation RO-02 on P1-S080, a source omission, AUDIT line 12263].
- 3.4 Proof of protection, persistence and verification (FACT): `_persist_sl_only_protected` (FH-13) logs CRITICAL without an alert, inserts the SL row, sets `needs_tgt_retry`, tracks the SL leg, and the caller records verdict 0, "TGT unplaced (SL stands)"; the verdict is written by `record_exits_verification` and read only by a report (P1-S084 to P1-S102).
- 3.5 Cancels at the first protection, FH-17 (FACT): `_cancel_broker_orders` takes the adapter from the engine's private attributes, calls `cancel_order(bid)` with the default variety "regular", reports no outcome and writes nothing (P1-S103 to P1-S110).
- 3.6 Tracking after the first protection (FACT): the in-memory association is `_fill_map` and the monitor's `track` registration of each leg; the durable association is the orders rows; the recalculated target is not written to the trades row (P1-S111 to P1-S117) [refined: records observations RO-03 on P1-S117, "Incomplete INTERPRETATION", AUDIT line 12264, CONFIRMED at AUDIT line 12279; CI-03 on P1-S004 and P1-S117, AUDIT line 12294].
- 3.7 FH-35 as used, and the configuration keys read (FACT): the keys read on P1's routes, with committed values only, are at P1-S123; production values are UNKNOWN / NOT ESTABLISHED (P1-S118 to P1-S125).
- 3.8 Locks, threads, restart, errors and precision (FACT and INTERPRETATION): P1's code runs on the publisher's thread, takes only `_fill_map_lock`, and makes one quote read and up to two order placements on the monitor's thread (P1-S126 to P1-S137, P1-S157).
- 3.9 Cited-only rows FH-36 and FH-38 (FACT): P1's FH-36 calls are listed as pointers; the FH-38 facts relied on are proved at P1-S139 to P1-S142 (P1-S138 to P1-S142).
- 3.10 Inherited items and M1 records (FACT): P1 answers seven L1 items (L1-091 to L1-093, L1-095, L1-097 to L1-099) and adds its side of four M1 records (R-15, R-49, R-52, R-53) (P1-S143 to P1-S156) [refined: records observations RO-01 on P1-S145, AUDIT line 12262; CI-01 on P1-S147, a source omission, AUDIT line 12292].
- 3.11 and 3.12: P1-S158 (UNKNOWN / NOT ESTABLISHED) and P1-S159 (points for the AUDIT) are carried in STUDY sections 17 and 18; P1-S160 to P1-S164 (boundary pointers, scope questions, open points for Claude) in sections 14 and 19.

### 4.2 Part P2: protection failure, retries and the emergency exit (STUDY section 4)

- 4.1 The TGT-retry manager (FACT): one class, TGTRetryManager, built once in `main.py` from `system.tgt_retry`, started at main.py L3977; its daemon thread runs `run_once` every poll interval and skips its cycle under SOFT_KILL as well as HARD_KILL (P2-S001 to P2-S046) [refined: records observations AU2 row 5 and I-2 on the index P2-S208, which does not list P2-S031's subject, AUDIT lines 12315, 12326 and 12337].
- 4.2 The TGT-only re-placement chain, FH-18 to FH-20 (FACT): `retry_tgt_for_trade(trade_id) -> str` is called by the TGT-retry manager and by the exit-retry path; "SL standing" is read from the local orders table only; it makes no kill-switch, market-hours or protocol check (P2-S047 to P2-S075) [refined: A-040 NARROWED on P2-S061, AUDIT line 248; A-061 EXTENDED on P2-S074, AUDIT line 269].
- 4.3 The exit-retry mechanism, FH-21 to FH-25 (FACT): the exit-retry state is an in-memory dict per OrderPlacer with a 180 s TTL constant; only LTP-validation errors (by message text and one code) enter it; SLUnplaceableError does not (P2-S076 to P2-S118) [refined: A-045 EXTENDED on P2-S097, AUDIT line 253].
- 4.4 The hard kill, the EXITING mark and the resting-exit cancel, FH-26 to FH-28 (FACT): `_fire_hard_kill_for_unprotected_position` calls A13's `hard_kill`, or logs CRITICAL when no kill switch is wired; its 13 callers are all in OP; it is fired after the emergency exit returns, whatever it returned (P2-S119 to P2-S133) [refined: A-051 EXTENDED on P2-S132, AUDIT line 259; records observations on P2-S120's subject, AUDIT lines 12315 and 12337].
- 4.5 The emergency market exit (FACT): `_emergency_market_exit` cancels resting exits, reads the broker position, prices and places one order, marks EXITING, persists and tracks an "EOD" leg and alerts; it makes no kill-switch call, no trade re-read and keeps no in-flight marker; the emergency quantity is the symbol's net across products (P2-S134 to P2-S158).
- 4.6 Cancels in the failure and retry paths, FH-17 (FACT, INTERPRETATION at P2-S164, P2-S166, P2-S167): the helper reaches the engine's adapter, cancels with variety "regular" and reports nothing (P2-S159 to P2-S169).
- 4.7 Duplicate-action and ordering guards (FACT; INTERPRETATION at P2-S173 to P2-S175): the guards present and absent, with the duplicate-TGT, duplicate-SL and emergency-exit windows they leave; the broker action comes before the local record in each P2 path; the exit-retry queue is lost at a restart with no database trace (P2-S170 to P2-S178).
- 4.8 FH-35 as used, and the configuration keys read (FACT): the `tgt_retry` keys, their readers, code defaults and committed values are at P2-S183 and P2-S184; production values are UNKNOWN / NOT ESTABLISHED (P2-S179 to P2-S186) [refined: A-061 EXTENDED on P2-S181, AUDIT line 269].
- 4.9 Threads, locks, restart, errors and precision (FACT; INTERPRETATION: the exit retry has no timer and fires only on a tick, P2-S188): no lock spans a whole action on a trade (P2-S187 to P2-S201).
- 4.10 The cited-only row FH-36 (FACT): P2's carve-out calls and the facts relied on (P2-S202 to P2-S204).
- 4.11 to 4.13: P2 answers eleven primary L1 and L2 items, adds its side of five more, six M1 records and the M2 pointer A04 OA-07 (P2-S205); P2-S206 and P2-S207 (UNKNOWN / NOT ESTABLISHED) and P2-S208 (points for the AUDIT) are carried in STUDY sections 17 and 18 [refined: records observations on the index P2-S208, AUDIT lines 12315, 12326 and 12337]; P2-S209 and P2-S210 in section 14; the part's scope questions are allocation notes, as P7-S119 and P7-S120.

### 4.3 Part P3: smart target, breakeven and SL breach (STUDY section 5)

- 5.1 Construction, wiring and reachability (FACT): `main()` constructs SmartTgtManager unconditionally, with `enabled=True` whatever `smart_tgt.enabled` says; BreakevenManager and SlBreachMonitor are not constructed in non-test code (P3-S001 to P3-S015).
- 5.2 SmartTgtManager (FACT): state held in `_tracked`; `start()` re-registers every `smart_tgt_state` row without checking the trade's status, the CO order or the direction; the start-up LTP check writes nothing and keeps the trade in every outcome (P3-S012, P3-S016 to P3-S052).
- 5.3 BreakevenManager, dormant (FACT; INTERPRETATION on a missing target, P3-S056): its registration's only caller, OP's entry-fill side, has a gate that cannot be met (P3-S053 to P3-S069).
- 5.4 SlBreachMonitor, dormant (FACT and INTERPRETATION): its tick price source would stay empty on the committed code; the emergency LIMIT order, its unreachable MARKET branch and wording; the writes leave the trade OPEN or PARTIAL with exit fields (P3-S070 to P3-S083) [refined: A-086 NARROWED on P3-S075, AUDIT line 294].
- 5.5 Guards against pending, rejected, cancelled, partial or executing protection (FACT; INTERPRETATION at P3-S088): STM's guards before a modify; BEM's and SBM's guards (P3-S084 to P3-S088).
- 5.6 Tracking and restore (FACT and INTERPRETATION): what ties a trade to STM, its restore, and BEM's and SBM's in-memory state (P3-S089 to P3-S093).
- 5.7 Configuration keys read (FACT; INTERPRETATION at P3-S097): the `system.smart_tgt.*` keys, the strategy fields and the literals with no key; `smart_tgt.enabled` does not gate STM (P3-S094 to P3-S097).
- 5.8 Threads, locks, callbacks, restart, errors and precision (FACT and INTERPRETATION): which thread runs what and the locks; `stop()` leaves `_enabled` True (P3-S098 to P3-S108).
- 5.9 Cited-only row FH-38 (FACT; UNKNOWN / NOT ESTABLISHED for the broker side, P3-S112): the CO entry's single placement with `trigger_price=sl_price` (P3-S109 to P3-S112).
- 5.10 to 5.12: P3-S113 (L1-009) and P3-S114 (R-15); P3 answers 21 primary L1 items, adds its side of two, eleven M1 records first and R-09's added side, and the M2 pointer A05 HA-03; P3-S115 to P3-S118 (UNKNOWN / NOT ESTABLISHED) and the points for the AUDIT are carried in STUDY sections 17 and 18 [refined: records observation I-04, the list at P7-S117 omits P3-S112 and P4-S135, AUDIT line 12712]; the part's scope questions are allocation notes, as P7-S121 to P7-S125.

### 4.4 Part P4: structure exits, exit-leg events, exit fills and position close (STUDY section 6)

- 6.1 The structure-exit manager (FACT; INTERPRETATION): main.py builds and starts SEM only `if _struct_exit_on`; `structure_exit_enabled` is false as committed (P4-S001 to P4-S019).
- 6.2 The break decision and the structure exit (FACT and INTERPRETATION): `on_1m_close` acts on the open LIMIT_TRIPLE intraday trade of the symbol, in OPEN or PARTIAL with a filled quantity, and ignores the rest (P4-S020 to P4-S053).
- 6.3 The structure trail of the stop-loss (FACT): `_trail_sl` runs from `_process_close` with a debounce per candle; the new stop is the zone band plus the structure buffer, rounded to the tick; nothing ties the structure buffer to the S&R buffer (P4-S054 to P4-S074; ledger L1-014, L1-076).
- 6.4 The exit-fill dispatcher and the exit-leg branches, FH-02 to FH-04 (FACT): the order events are constructed only by the order monitor; an exit leg reaches OP's handlers only through `_fill_map` (P4-S075 to P4-S091) [refined: records observation, AU4 check row 11, P4-S077's last clause CORRECTED, AUDIT line 12470].
- 6.5 The exit-fill handler and the close, FH-30, FH-31, FH-33 (FACT): `_handle_exit_fill` removes the entry, maps the leg to the exit reason, reads the trade, and derives product and intent from `_PROTOCOL_TO_PRODUCT` (only "CO" or "MIS") (P4-S092 to P4-S117).
- 6.6 The OCO sibling cancel, FH-32 (FACT and INTERPRETATION): `_cancel_oco_siblings` runs after the close and the alert and cancels the non-terminal SL and TGT rows (EXPIRED is not terminal here) with each row's variety (P4-S118 to P4-S126).
- 6.7 Later exit-leg events (INTERPRETATION and FACT): what each later event does to the leg and the trade, and what stays unrecorded; how often any occurred is UNKNOWN / NOT ESTABLISHED (P4-S127 to P4-S135).
- 6.8 Partial versus full exit, the close and the handoff to A12 (FACT and INTERPRETATION): the only non-test caller of `close_trade` is OP L2370; a full exit leaves the trade CLOSED with its figures; a partial exit has no representation on the trade (P4-S039, P4-S123, P4-S136 to P4-S146).
- 6.9 Sequencing and guards against the other exit paths (FACT and INTERPRETATION): the structure exit's guards, and no kill-switch, session or EOD read in SEM (P4-S147 to P4-S154).
- 6.10 FH-35 as used, and the configuration keys read (FACT): `_LEG_TO_EXIT_REASON`, `_PROTOCOL_TO_PRODUCT` and FH-35's other settings where this code uses them (P4-S155 to P4-S168).
- 6.11 Threads, restart, errors and precision (FACT and INTERPRETATION): the debounce map is memory only, and after a restart `rehydrate_fill_map` (FH-37, cited) puts every SL, TGT and EOD row into the fill map (P4-S169 to P4-S182).
- 6.12 to 6.14: P4-S183 and P4-S184; P4 answers 27 primary items, adds its side of five, eight M1 records first and five added sides, and the M2 pointers A05 HA-03 and A08 FC-16; P4-S185 (UNKNOWN / NOT ESTABLISHED) and P4-S186 to P4-S188 (points for the AUDIT) are carried in STUDY sections 17 and 18; P4-S189 and P4-S190 in section 14; the scope questions P4-S191 to P4-S193 are allocation notes, as P7-S126 to P7-S128 [refined: records observation O-01, AUDIT lines 12684 and 12695].

### 4.5 Part P5: CNC GTT protection (STUDY section 7)

The part's opening line names the placer file `orders/cnc_gtt_placer.py` (STUDY line 448) [refined: records observation, AU5 check row 2: "The file is orders/cnc_gtt.py (CG L2); the telemetry handle "cnc_gtt_placer" is at CG L73", AUDIT line 12555; RESOLUTION section 10 item 1, AUDIT line 12720].
- 7.1 Construction, wiring, reachability and selection of the GTT route (FACT; INTERPRETATION): main.py builds the placer once with no enclosing condition and hydrates its cache from the store; the placer's own `delivery_enabled` is read nowhere; the monitor is called only by A12's reconciler, on its poll cycle (P5-S001 to P5-S015).
- 7.2 The placer (FACT): `place_for_fill` takes the tick from `_safe_tick`, rounds triggers to the nearest tick and computes limits with A09's `calc_gtt_limit_price`; it checks none of the computed prices (P5-S016 to P5-S031).
- 7.3 The hand-back to A10's code, FH-08's DELIVERY branch and FH-34 (FACT): FEE's DELIVERY branch calls `place_for_fill` and returns an `is_gtt` result; FEE has no try (P5-S032 to P5-S042).
- 7.4 The monitor's reconcile pass (FACT): one pass, in execution order, with no try around its steps or per row (P5-S043 to P5-S061).
- 7.5 The GTT exit finalization (FACT and INTERPRETATION): `_finalize_gtt_exit` closes the trade first with a status gate and resolves the exit price from the broker's trades by symbol, ignoring order id, quantity and time (P5-S062 to P5-S071).
- 7.6 Recreate, re-protect, pre-open queue, adoption, sweep and cap, soft kill (FACT and INTERPRETATION): `_recreate` writes the old row's status before the new GTT is placed (ledger L1-023); the quantity recreated is the account's; the pre-open queue is memory only (P5-S072 to P5-S089).
- 7.7 Guards and status writes (FACT and INTERPRETATION): every `gtt_state` write by A11 code with its predicate; a late or repeated call can overwrite (ledger L1-025); the `needs_review` latch has no clearing caller (P5-S090 to P5-S095).
- 7.8 Tracking and restart (FACT and INTERPRETATION): boot hydration and the start-up order; what a restart loses and what the restart path does not re-verify (P5-S096 to P5-S101).
- 7.9 Configuration keys read (FACT): the keys that reach P5 code at their readers, with production values UNKNOWN / NOT ESTABLISHED (P5-S102 to P5-S104).
- 7.10 Threads, locks, errors and precision (FACT): P5's code runs on the order-monitor, live-feed and reconciler threads; every except clause and unguarded call, and what is lost (P5-S105 to P5-S113).
- 7.11 The A19 boundary (FACT; HISTORICAL for the script's own framing, P5-S116): what `scripts/t2_cnc_gtt_realtest.py` constructs and calls in A11 code, mapped only and not run (P5-S114 to P5-S116).
- 7.12 to 7.14: P5 answers 20 primary L1 items and the added side of L1-040, ten M1 records and the M2 pointer A04 CL-10; P5-S117 (UNKNOWN / NOT ESTABLISHED) and P5-S118 (points for the AUDIT) are carried in STUDY sections 17 and 18; P5-S119 and P5-S120 in section 14; P5-S121 is an allocation note, as P7-S119; P5-S122 and P5-S123 are consolidated in P7-S129 and P7-S130 (STUDY 19.1) [refined: records observation, AU5 check row 5, P7-S129's KNOWN DEFECT statement "Agrees with GT-03", AUDIT line 12558].

### 4.6 Part P6: slippage and shadow records (STUDY section 8)

- 8.1 Construction, wiring and reachability (FACT; INTERPRETATION at P6-S007): main.py builds the tracker on the main thread with no try and calls it from the tick dispatcher, which has no try; the tracker is built and subscribed with `enabled` false as committed, and the slippage recorder is always constructed (P6-S001 to P6-S014).
- 8.2 The slippage recorder (FACT and INTERPRETATION): the recorder is the only asynchronous subscriber; its work runs on its own executor threads (P6-S015 to P6-S039).
- 8.3 The shadow tracker (FACT): both handlers are synchronous; `enabled` false makes every entry point return (P6-S040 to P6-S072).
- 8.4 Events (FACT and INTERPRETATION): OrderFilled has one Live publisher (the order monitor) and a paper-only one; PositionClosed has three publishers (OP's exit-fill handler, the reconciler's manual close and the CNC GTT monitor) (P6-S073 to P6-S080).
- 8.5 Decisions influenced (FACT and INTERPRETATION): `is_tracking` at the signal processor returns False at the committed `enabled: false`; `get_price_band` at the order placer influences no fraction at the committed values (P6-S081 to P6-S088).
- 8.6 Writes, status setters and sources of written figures (FACT; FACT and INTERPRETATION, ledger L1-025): six writes, all through A03's store, five plain INSERTs with no predicate and best-effort failures; the close setter has neither a from-state predicate nor a match check (P6-S089 to P6-S096).
- 8.7 Tracking and restart (FACT; INTERPRETATION): start-up restores only `_eod_fired`; innings left open by an earlier process stay open (P6-S097 to P6-S104).
- 8.8 Configuration keys read (FACT): neither file reads configuration itself; the `shadow_tracker.*` keys and `slippage_bands` reach them through main.py; production values are UNKNOWN / NOT ESTABLISHED (P6-S105 to P6-S115).
- 8.9 Threads, locks, errors and precision (FACT and INTERPRETATION): SR has no lock, ST one RLock; exceptions and their final handlers (P6-S116 to P6-S129) [refined: records observations on P6-S120 (the owner of capital/fund_manager.py's lock, A09 not A13) and on P6-S123 (3), AUDIT lines 12633, 12659 and 12660].
- 8.10 The A15 boundary (FACT and INTERPRETATION): the excursion script, the other readers of the four tables and the effect-telemetry handle, none feeding a trading decision (P6-S130 to P6-S133).
- 8.11 to 8.13: P6-S134 to P6-S136; P6 answers 12 primary L1 items, adds two, and six M1 records first; P6-S137 (UNKNOWN / NOT ESTABLISHED) and P6-S138, P6-S139 (points for the AUDIT) are carried in STUDY sections 17 and 18; P6-S140, P6-S141 and P6-S143 in section 14 [refined: records observation on P6-S140, AUDIT lines 12633 and 12659]; P6-S142 "is answered by the approved index" (the STUDY's words, STUDY line 582), as P7-S131 (STUDY 19.2).

### 4.7 Part P7: the cross-part synthesis (STUDY section 9) and sections 10 to 14

- 9.1 Inputs and reachability at the committed configuration (FACT): P7's inputs, the baselines proved again and the cross-part corrections it carries; the live A11 paths on the committed wiring (P7-S001 to P7-S008).
- 9.2 States and transitions (FACT; INTERPRETATION at P7-S011): every `trades.status` write on an A11 path is tabulated at P7-S009; the code-defined transitions after the entry fill (P7-S009 to P7-S021) [refined: A-013 NARROWED on P7-S009 and P7-S021, AUDIT line 221].
- 9.3 Races, duplicate actions and sequencing (FACT and INTERPRETATION): the only cross-path guards in the code and the path-local re-reads before a broker action; no per-trade lock or in-flight exit marker is shared across the A11 exit paths (P7-S022 to P7-S033).
- 9.4 Idempotency across paths (FACT; INTERPRETATION at P7-S036): what deduplicates each repeated event, retry or callback; no A11 broker call carries an idempotency key that the A11 code checks (P7-S034 to P7-S043).
- 9.5 The consolidated handoff to A12 (FACT): every point where A12 code acts on A11 state, or A11 code hands a trade, an order or a GTT to A12, is tabulated at P7-S044 (pointers; the decisions are A12's) (P7-S044 to P7-S053) [refined: records observation I-05 on P7-S046, which "holds before a restart only", AUDIT line 12713].
- 9.6 Sources of truth and divergent updates (FACT): what each A11 decision reads; state updated by more than one path, from different sources (P7-S054 to P7-S063).
- 9.7 Precision, tick sources, quote keys and non-finite values (FACT and INTERPRETATION; L1-054, L1-067, L1-085): every tick function on an A11 path, the rounding helpers and where the tick sources differ (P7-S097 to P7-S105).
- 10 Configuration consumed (FACT): one row per configuration key that reaches A11 code, with its reader, unit, code default or fallback and committed value, is P7-S064, with the parts' own key lists (P7-S064 to P7-S071 and the parts' lists).
- 11 Locks, threads, callbacks, schedulers and event ordering (FACT): the threads that run A11 code in a Live process, the A11 work each runs and the locks each takes (P7-S072 to P7-S079, with the parts' statements).
- 12 Restart, recovery, start-up and shutdown order (FACT): the main.py start-up steps in order, all on the main thread, with the try around each call site (P7-S080 to P7-S089, with the parts' statements) [refined: records observation O-03 on P7-S083, one-line differences, no fact changed, AUDIT line 12686].
- 13 Errors, escaping exceptions and their final handlers (FACT): every final handler is an `except Exception` clause; each place where an exception leaves an A11 step, its final handler, thread and what is lost is tabulated at P7-S091 (P7-S090 to P7-S096, with the parts' statements) [refined: records observation O-03 on P7-S091, AUDIT line 12686].
- 14 The boundary map (FACT): every call, datum, state or decision that crosses between A11 code and another topic's code is tabulated at P7-S106; the inbound importers of A11 modules are at P7-S107 (P7-S106 to P7-S108, with the parts' pointers); section 5 of this record.

## 5. Cross-topic boundaries

- The A10 line (D-52 D1; D-49 Q1 (b); STUDY 1.2, line 22; AUDIT 1.3, line 24): inside A10's files orders/order_placer.py (OP), orders/order_protocol_limit.py (LIM), orders/order_manager.py (OM), orders/full_entry_engine.py (FEE) and orders/order_protocol_co.py (CO), A11 studies and audits rows FH-01 to FH-35 of the opening ledger's table L3 (FH-03 and FH-04 for their exit-leg branches only); the files stay A10's. FH-36 (the seven D-49 carve-out calls, A09's formulas), FH-37 (A10's fill-map rehydration) and FH-38 (the entry-path branches that touch the stop-loss and target legs) are cited only; where an A11 answer relies on one of their facts, that fact is proved from the cited lines. All protective stop-loss and target placement, including the first protective orders placed right after an entry fills, is A11's (D-49 Q1 (b)); A10 ends at the accepted, working or filled order and its handoff.
- The A12 line (Index entry A11, line 150; STUDY 1.2; AUDIT 1.3, line 25): A11 owns per-position protection and exit decisions; A12 owns the session close, square-off orchestration, closure classification and reconciliation. A12 is reached by a pointer at the point where A11 hands off: every point where A12 code acts on A11 state, or A11 code hands a trade, an order or a GTT to A12, is tabulated at P7-S044 (STUDY 9.5; P7-S044 to P7-S053); the decisions are A12's. Which topic examines each of the three routes of P7-S129, P7-S130 and P7-S132 is OPEN FOR RAMA (STUDY 19.1) and was answered OPEN by Rama in batch B00 (TCR line 5; section 19).
- The other boundaries (STUDY 1.2 and 14; AUDIT 1.3, line 25): A01 (`main.py`, wiring and call sites only); A02 (configuration definitions; A11's reads, defaults and fallbacks); A03 (the store and the schema, A11's own reads, writes and predicates only); A04 (the adapter, the order monitor, the position helpers and broker-state mapping: the call, its arguments and the contract relied on); A05 (the live feed, the candle store and the instrument cache) and A08 (the zone cache and `_strong_close`), as A11 consumes their outputs; A09 (prices and capital formulas, FH-36 cited only; the fund manager), never re-audited; A13 (the kill switch, the hard kill and the soft kill: the call and its consequence for the position only); A14 (`alerts/critical.py`, `scripts/alert_watcher.py`); A15 (`scripts/reconstruct_excursions.py`, reports, the dashboard and effect telemetry) and A19 (`scripts/t2_cnc_gtt_realtest.py`, mapped only), boundary only (STUDY 7.11, 8.10 and 14).
- The boundary map (STUDY 14, FACT): every call, datum, state or decision that crosses between A11 code and another topic's code on the paths of the synthesis is tabulated at P7-S106 ("in": the other topic acts on A11; "out": A11 acts on the other topic); the inbound importers of A11 modules are at P7-S107; every file met has an owner in the index's Paths lines or Appendix A (P7-S108); the parts' boundary pointers are P1-S160 to P1-S162, P2-S209, P2-S210, EV-P3 section 12.1, P4-S189, P4-S190, P5-S119, P5-S120, P6-S140 and P6-S141, and they keep each other topic's IDs, owners and classifications unchanged.
- A lead outside A11 (STUDY 14, pointer only): `orders/order_reconciler.py` L4088-4089 says alert_watcher relays CRITICAL log lines to Telegram, while `scripts/alert_watcher.py` relays sentinel files written by `alerts/critical.py` (L60-67), not log lines; it is for the topic that owns alerting (related A11 statements P1-S085, P3-S020 and P7-S093).
- Live only (STUDY 1.2; AUDIT 1.3, line 26): where the code branches on paper or live mode, the Live branch is studied and audited.
- The AUDIT's cross-topic handoffs, by owner topic, are in section 15; a potentially material path outside the allocation is a scope note for Claude with file:line evidence, not an expansion of the audit (AUDIT 1.3, line 28). No earlier topic's ID, owner, classification, status or treatment is changed (STUDY 1.2).

## 6. Refinements the AUDIT made to the STUDY

The STUDY classifies nothing; its points for the AUDIT (STUDY section 18) are leads, not pre-decided outcomes (AUDIT 1.5, line 38). The AUDIT disposed of each of them (AUDIT 2.2), corrected one (A-137), and carried records observations on STUDY statements (AUDIT 13.2) without changing any STUDY statement. Counts in this section are made by l05_points.py (raw/L05_points.txt; section 25) over the AUDIT as committed.

### 6.1 The 197 points for the AUDIT (AUDIT 2.2) as disposed

- Rows: AUDIT 2.2 (lines 207 to 405) has 197 rows with a key A-nnn, 197 distinct, A-001 to A-197 all present (unit: rows of 2.2, one per point; "every key is in exactly one row", AUDIT line 188). By the part named in each row (unit: points): AU1 17, AU2 29, AU3 29, AU4 44, AU5 30, AU6 30, AU7 18, as AUDIT 2.1's column A gives them (AUDIT lines 196 to 203).
- By disposition, under two conventions, each named (S9-P01, section 23.2):
  - AUDIT 14.3's order (AUDIT line 12779: "the kind is the first of these words found in the entry, in this order: ... allocation note, OPEN FOR RAMA, CORRECTED, EXTENDED, NARROWED, CONFIRMED, pointer, read in full, answered ..."), with 14.3's own note that "FH-37 cited only" in A-011 and A-130 does not decide the kind (AUDIT line 12793), unit: points: CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA 1 (A-005); answered 1 (A-097); allocation note 1 (A-103); CORRECTED 1 (A-137). This equals AUDIT 14.3's row A as committed (AUDIT line 12783), one of the five cells of section 23.1 (N4).
  - Opening word (the first of CONFIRMED, EXTENDED, NARROWED and CORRECTED in the cell after its "AU<k>:" prefix, markers and kept draft wordings removed), unit: points: CONFIRMED 170; EXTENDED 16; NARROWED 9; CORRECTED 1; none of the four words 1 (A-097, whose 2.2 cell, AUDIT line 305, holds the subject text "Resting-exit cancel's result not read; CANCELLED written whatever the broker answered", one of the five cells of section 23.1 (N3); the part's own row gives "CONFIRMED (KNOWN DEFECT considered, not given)", AUDIT line 6176).
  - The conventions differ on 41 points: 38 cells that name two or more of the four words (all open with CONFIRMED; 32 count as EXTENDED and 6 as NARROWED by 14.3's order), A-005 and A-103 (open with CONFIRMED; counted "OPEN FOR RAMA" and "allocation note" by 14.3's order) and A-097.
- A-137, CORRECTED (AUDIT line 345; record XF-36): "AU4: CORRECTED: the docstring's "not consulted" concerns the four LIMIT_TRIPLE entry fields, which the handler indeed does not read; what the code contradicts is "populated for symmetry" (no exit-leg construction populates them)", corrected at the AU4 check (B, A-137; RESOLUTION 6 (AU4)); the draft's wording was «CONFIRMED».
- The 67 points whose kind by 14.3's order or whose opening word is other than CONFIRMED, with the STUDY point each answers (the manifest line to its first " / "), the records and the AUDIT line of the row (the 130 points CONFIRMED under both conventions are in AUDIT 2.2):

| Key | Part and place | STUDY point (manifest line, to its first " / ") | Kind, AUDIT 14.3 order | Opening word | Record(s) | AUDIT line |
|---|---|---|---|---|---|---|
| A-003 | AU7, 11.2.1 | P7-S118 point 3 | EXTENDED | CONFIRMED | RQ-18, LC-13 | 211 |
| A-005 | AU7, 11.2.1 | P7-S118 point 5 | OPEN FOR RAMA | CONFIRMED | FP-02, RQ-29, LC-07 | 213 |
| A-010 | AU7, 11.2.1 | P7-S118 point 10 | NARROWED | NARROWED | LC-10 | 218 |
| A-013 | AU7, 11.2.1 | P7-S118 point 13 | NARROWED | NARROWED | RQ-14, XF-03, LC-01 | 221 |
| A-018 | AU7, 11.2.1 | P7-S118 point 18 | NARROWED | NARROWED | LC-03 | 226 |
| A-019 | AU1, 5.2.1 | P1-S159 (a) | EXTENDED | CONFIRMED | FP-40, FP-01, FP-20 | 227 |
| A-020 | AU1, 5.2.1 | P1-S159 (b) | EXTENDED | CONFIRMED | FP-40, FP-01, FP-02 | 228 |
| A-023 | AU1, 5.2.1 | P1-S159 (e) | NARROWED | CONFIRMED | FP-05, FP-06 | 231 |
| A-031 | AU1, 5.2.1 | P1-S159 (m) | EXTENDED | CONFIRMED | FP-13 | 239 |
| A-034 | AU1, 5.2.1 | P1-S159 (p) | EXTENDED | CONFIRMED | LC-05, FP-16 (Claude's independent check, CC-013) | 242 |
| A-035 | AU1, 5.2.1 | P1-S159 (q) | NARROWED | CONFIRMED | FP-17 | 243 |
| A-036 | AU2, 6.2.1 | P2-S208 point 1 | EXTENDED | CONFIRMED | RQ-01 | 244 |
| A-037 | AU2, 6.2.1 | P2-S208 point 2 | EXTENDED | CONFIRMED | RQ-02 | 245 |
| A-040 | AU2, 6.2.1 | P2-S208 point 5 | NARROWED | NARROWED | RQ-05 | 248 |
| A-041 | AU2, 6.2.1 | P2-S208 point 6 | EXTENDED | CONFIRMED | RQ-09, RQ-06 | 249 |
| A-045 | AU2, 6.2.1 | P2-S208 point 10 | EXTENDED | CONFIRMED | RQ-09 | 253 |
| A-050 | AU2, 6.2.1 | P2-S208 point 15 | EXTENDED | CONFIRMED | RQ-14 | 258 |
| A-051 | AU2, 6.2.1 | P2-S208 point 16 | EXTENDED | CONFIRMED | RQ-15 | 259 |
| A-061 | AU2, 6.2.1 | P2-S208 point 26 | EXTENDED | CONFIRMED | RQ-25 | 269 |
| A-064 | AU2, 6.2.1 | P2-S208 point 29 | EXTENDED | CONFIRMED | RQ-28 | 272 |
| A-066 | AU3, 7.2.1 | P3-AP02 | EXTENDED | CONFIRMED | SB-02 | 274 |
| A-068 | AU3, 7.2.1 | P3-AP04 | EXTENDED | CONFIRMED | SB-06 | 276 |
| A-069 | AU3, 7.2.1 | P3-AP05 | EXTENDED | CONFIRMED | SB-07 | 277 |
| A-070 | AU3, 7.2.1 | P3-AP06 | EXTENDED | CONFIRMED | SB-08 | 278 |
| A-076 | AU3, 7.2.1 | P3-AP12 | EXTENDED | CONFIRMED | SB-14, SB-13 | 284 |
| A-078 | AU3, 7.2.1 | P3-AP14 | EXTENDED | CONFIRMED | SB-16 | 286 |
| A-082 | AU3, 7.2.1 | P3-AP18 | EXTENDED | CONFIRMED | SB-24 | 290 |
| A-086 | AU3, 7.2.1 | P3-AP22 | NARROWED | NARROWED | SB-30, SB-35 | 294 |
| A-088 | AU3, 7.2.1 | P3-AP24 | NARROWED | CONFIRMED | SB-27 | 296 |
| A-090 | AU3, 7.2.1 | P3-AP26 | EXTENDED | CONFIRMED | SB-29 | 298 |
| A-092 | AU3, 7.2.1 | P3-AP28 | NARROWED | CONFIRMED | SB-19 | 300 |
| A-097 | AU4, 8.2.1 | P4 AP-04 | answered | none of the four words | XF-04 | 305 |
| A-099 | AU4, 8.2.1 | P4 AP-06 | EXTENDED | EXTENDED | XF-06 | 307 |
| A-103 | AU4, 8.2.1 | P4 AP-10 | allocation note | CONFIRMED | XF-09 | 311 |
| A-105 | AU4, 8.2.1 | P4 AP-12 | EXTENDED | EXTENDED | XF-11 | 313 |
| A-110 | AU4, 8.2.1 | P4 AP-17 | EXTENDED | EXTENDED | XF-16 | 318 |
| A-114 | AU4, 8.2.1 | P4 AP-21 | EXTENDED | EXTENDED | XF-20 | 322 |
| A-115 | AU4, 8.2.1 | P4 AP-22 | EXTENDED | EXTENDED | XF-21 | 323 |
| A-134 | AU4, 8.2.1 | P4 AP-41 | EXTENDED | EXTENDED | XF-33 | 342 |
| A-137 | AU4, 8.2.1 | P4 AP-44 | CORRECTED | CORRECTED | XF-36 | 345 |
| A-140 | AU5, 9.2.1 | P5 AP-03 | EXTENDED | CONFIRMED | GT-02, GT-01 | 348 |
| A-142 | AU5, 9.2.1 | P5 AP-05 | EXTENDED | CONFIRMED | GT-02 | 350 |
| A-143 | AU5, 9.2.1 | P5 AP-06 | NARROWED | CONFIRMED | GT-03 | 351 |
| A-144 | AU5, 9.2.1 | P5 AP-07 | EXTENDED | CONFIRMED | GT-04 | 352 |
| A-148 | AU5, 9.2.1 | P5 AP-11 | EXTENDED | CONFIRMED | GT-08 | 356 |
| A-149 | AU5, 9.2.1 | P5 AP-12 | EXTENDED | CONFIRMED | GT-09 | 357 |
| A-150 | AU5, 9.2.1 | P5 AP-13 | EXTENDED | CONFIRMED | GT-10 | 358 |
| A-153 | AU5, 9.2.1 | P5 AP-16 | EXTENDED | CONFIRMED | GT-13 | 361 |
| A-154 | AU5, 9.2.1 | P5 AP-17 | EXTENDED | CONFIRMED | GT-14 | 362 |
| A-158 | AU5, 9.2.1 | P5 AP-21 | EXTENDED | CONFIRMED | GT-18 | 366 |
| A-161 | AU5, 9.2.1 | P5 AP-24 | NARROWED | CONFIRMED | GT-21 | 369 |
| A-163 | AU5, 9.2.1 | P5 AP-26 | EXTENDED | CONFIRMED | GT-23 | 371 |
| A-165 | AU5, 9.2.1 | P5 AP-28 | EXTENDED | CONFIRMED | GT-25 | 373 |
| A-168 | AU6, 10.2.1 | P6 AP-01 | NARROWED | NARROWED | SH-30 | 376 |
| A-171 | AU6, 10.2.1 | P6 AP-04 | EXTENDED | EXTENDED | SH-03 | 379 |
| A-172 | AU6, 10.2.1 | P6 AP-05 | EXTENDED | EXTENDED | SH-04 | 380 |
| A-174 | AU6, 10.2.1 | P6 AP-07 | EXTENDED | EXTENDED | SH-06 | 382 |
| A-176 | AU6, 10.2.1 | P6 AP-09 | NARROWED | NARROWED | SH-31 | 384 |
| A-180 | AU6, 10.2.1 | P6 AP-13 | NARROWED | NARROWED | SH-05, SH-32 | 388 |
| A-181 | AU6, 10.2.1 | P6 AP-14 | EXTENDED | EXTENDED | SH-11 | 389 |
| A-182 | AU6, 10.2.1 | P6 AP-15 | EXTENDED | EXTENDED | SH-12 | 390 |
| A-184 | AU6, 10.2.1 | P6 AP-17 | EXTENDED | EXTENDED | SH-16 | 392 |
| A-187 | AU6, 10.2.1 | P6 AP-20 | EXTENDED | EXTENDED | SH-19 | 395 |
| A-190 | AU6, 10.2.1 | P6 AP-23 | EXTENDED | EXTENDED | SH-22, SH-43 | 398 |
| A-191 | AU6, 10.2.1 | P6 AP-24 | EXTENDED | EXTENDED | SH-23 | 399 |
| A-192 | AU6, 10.2.1 | P6 AP-25 | EXTENDED | EXTENDED | SH-24 | 400 |
| A-197 | AU6, 10.2.1 | P6 AP-30 | NARROWED | NARROWED | SH-28 | 405 |

Source: raw/L05_points.txt, table L05_NOT_CONFIRMED; section 25, row l05_points.py.

### 6.2 Records observations that name a STUDY statement (AUDIT 13.2)

AUDIT 13.2 quotes each part's draft section 11, its check's rows on it and the check's section I, and RESOLUTION section 10; "No record of any topic and no STUDY statement is changed by them" (AUDIT line 12248; D-55 (2)). The table rows of AUDIT 13.2 that name a STUDY statement ID (unit: table rows of 13.2, a check's row on a draft row counted as a row of its own), 24:

| AUDIT line | Part (13.2 heading) | Row (first cell) | STUDY statement IDs as written (a range gives its two ends) |
|---|---|---|---|
| 12262 | Part AU1 | RO-01 | P1-S021, P1-S145, P1-S159 |
| 12263 | Part AU1 | RO-02 | P1-S080, P1-S159 |
| 12264 | Part AU1 | RO-03 | P1-S117, P1-S159 |
| 12277 | Part AU1 | RO-01 | P1-S021, P1-S145 |
| 12279 | Part AU1 | RO-03 | P1-S117 |
| 12281 | Part AU1 | "Statements without a source: none found" | P1-S147 |
| 12292 | Part AU1 | CI-01 | P1-S147 |
| 12294 | Part AU1 | CI-03 | P1-S004, P1-S117 |
| 12295 | Part AU1 | CI-04 | P1-S018 |
| 12315 | Part AU2 | 5 | P2-S031, P2-S120, P2-S208 |
| 12326 | Part AU2 | 5 | P2-S031, P2-S120, P2-S208 |
| 12336 | Part AU2 | I-1 | P2-S031, P2-S080, P2-S081, P2-S082, P2-S085, P2-S087, P2-S119, P2-S120, P2-S154, P2-S185, P2-S206, P2-S208 |
| 12337 | Part AU2 | I-2 | P2-S031, P2-S080, P2-S120, P2-S154, P2-S208 |
| 12341 | Part AU2 | I-6 | P7-S132 |
| 12470 | Part AU4 | 11 Records observations | P4-S077 |
| 12558 | Part AU5 | 5 P7-S129's KNOWN DEFECT statement | P7-S129 |
| 12633 | Part AU6 | "No P6 statement was found without a source or wrong at the  | P6-S120, P6-S123, P6-S140 |
| 12659 | Part AU6 | I-1 | P6-S120, P6-S140 |
| 12660 | Part AU6 | I-2 | P6-S123 |
| 12684 | Part AU7 | O-01 | P4-S191, P7-S126, P7-S132 |
| 12686 | Part AU7 | O-03 | P7-S083, P7-S091, P7-S133 |
| 12695 | Part AU7 | O-01 | P7-S132 |
| 12712 | Part AU7 | I-04 | P1-S158, P2-S206, P2-S207, P3-S112, P3-S115, P3-S118, P4-S135, P4-S185, P5-S117, P6-S137, P7-S117 |
| 12713 | Part AU7 | I-05 | P7-S046, P7-S132 |

Source: raw/L05_points.txt, table L05_13_2_STUDY; section 25, row l05_points.py.

Among them (in the rows' own words): RO-01, "Wrong at the baseline on one point" on P1-S021 and P1-S145 (AUDIT line 12262, CONFIRMED by the AU1 check, line 12277); RO-02, a source omission at P1-S080 (line 12263); RO-03, an "Incomplete INTERPRETATION" at P1-S117 (line 12264; line 12279); CI-01, a source omission at P1-S147 (line 12292); the AU4 check's "CORRECTED" on P4-S077's last clause (line 12470); the AU5 check's row 2, "STUDY L448 `orders/cnc_gtt_placer.py`", "The file is orders/cnc_gtt.py (CG L2)" (line 12555; the RESOLUTION's section 10 item 1, line 12720; this row names a STUDY line, not a statement ID, and so is not in the table above); the AU6 check's "CORRECTED" on P6-S120, P6-S140 (capital/fund_manager.py's lock is A09's file, not A13's) and P6-S123 (3) (lines 12633, 12659, 12660); O-03, one-line differences at P7-S083 and P7-S091 with "no fact changed" (line 12686); I-04, the list at P7-S117 omits P3-S112 and P4-S135 (line 12712); I-05, P7-S046 "holds before a restart only" (line 12713). The records observations are carried for Rama as observations only (D-55 (2); section 20).

### 6.3 Where the marks stand

The facts of section 4 that cite a statement named in 6.1 (with a refining disposition) or in 6.2 carry a "[refined: ...]" mark with the AUDIT reference. No STUDY statement, evidence file or earlier record is changed by this record.

## 7. The existing technical records, as the AUDIT used them

- What was read: the AUDIT read, at algocore_system 5537631, "the five existing legacy technical records" (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/) with the STUDY, the registers, Documents 04, 06 and 08, "the approved A01 to A10 AUDITs and RECONCILED TOPIC RECORDS" and the Index (AUDIT 1.4, line 33). They are not among this record's pinned inputs and were not opened for this record.
- How they were used: as one of the Document 04 section 5.1 intent-source families, "Documents and legacy technical records", which every part searched and every check searched again (AUDIT section 3, lines 1047 and 1054: 7 parts with a search entry; 41 IS numbers named in the checks' additions, as corrected at Claude's independent check, CC-027, line 1062). All legacy intent sources are HISTORICAL, and legacy texts that state runtime facts, including runtime counts, are HISTORICAL accounts (AUDIT 1.6, line 53; 1.9, line 75); for example IS-353, docs/audit/tick_candle_dormancy_25jul2026.md, "its production counts are not used as evidence, SH-29" (AUDIT line 10445). From the technical records themselves the intent-sources file carries IS-172, 02_REPOSITORY_AND_FILE_MAP.md L3515 and L2028 at 5537631 (intent-sources file line 253; AUDIT line 5981).
- Records observations on them (AUDIT 13.2; observations only, no record changed): RO-04, 02_REPOSITORY_AND_FILE_MAP.md L1896 "Incomplete: it lists OP line 1906 among "Telegram sends via notifier.send" without noting that this call omits the required `severity` argument and so never sends (RO-01)"; "Descriptive record; no intent source taken from" it (AUDIT line 12265); CI-06, the same record's L1659, "Descriptive and incomplete for P1" on the kill switch's "last-mile gate" (AUDIT line 12297); the AU3 draft's notes 3 and 4 on L2028 (the construction of SmartTgtManager is unconditional at 970aabf; only the production half stays UNKNOWN, SB-33) and on L3515 (which agrees with the two dormant files' sizes, SB-41) (AUDIT lines 12361 to 12366); the AU4 check: "Errors in existing technical records or other topics' records: none found" (AUDIT line 12465).
- The intent-source family "Earlier approved records and registers" was searched as a family of its own (AUDIT section 3, line 1059: 7 parts with a search entry; 3 IS numbers named in the checks' additions); A11's side of earlier topics' items is in section 15.

## 8. What the study could not establish

### 8.1 UNKNOWN / NOT ESTABLISHED items (STUDY section 17)

"No production database, log, broker, VM or runtime evidence was read in A11 (section 1.6). Each item below is UNKNOWN / NOT ESTABLISHED and stays so" (STUDY line 690). STUDY section 17 holds 18 items, A11-U-01 to A11-U-18 (unit: items; l08_unknowns.py), each with the parts' statements it consolidates (the map at STUDY lines 711 to 722):

| Item | Subject (the item's opening words, to its first ":" or " (") | STUDY line |
|---|---|---|
| A11-U-01 | the production configuration and whether it equalled the committed one, including the switches of P7-S005 | 692 |
| A11-U-02 | whether particular A11 paths occurred in production | 693 |
| A11-U-03 | interleavings | 694 |
| A11-U-04 | repeated events and crossing actions | 695 |
| A11-U-05 | which A12 handoffs of P7-S044 occurred | 696 |
| A11-U-06 | disagreement between the broker, the tables and the fill map | 697 |
| A11-U-07 | duration | 698 |
| A11-U-08 | start-up, shutdown and restart | 699 |
| A11-U-09 | escaping exceptions, payload shapes and log watching | 700 |
| A11-U-10 | non-finite, zero and missing values | 701 |
| A11-U-11 | whether the production database carries the trigger and CHECK constraints read from `core/schema.sql` | 702 |
| A11-U-12 | the broker's behaviour on the smart-target trail | 703 |
| A11-U-13 | BEM and SBM at run time | 704 |
| A11-U-14 | broker and SDK answers on the protection and exit paths | 705 |
| A11-U-15 | the shadow tracker and slippage recorder at run time | 706 |
| A11-U-16 | exit-leg events and fill reports | 707 |
| A11-U-17 | row multiplicity | 708 |
| A11-U-18 | legacy and test material at run time | 709 |

Source: raw/L08_unknowns.txt, table L08_STUDY_U; section 25, row l08_unknowns.py.

Each item was allocated to one AUDIT part (D-54 (1)) and disposed of there (AUDIT 2.3; section 12 of this record); the AUDIT turned none of them into a finding about runtime behaviour, and they are carried forward in section 21.

### 8.2 Scope questions (STUDY section 19)

The parts' scope questions are consolidated as P7-S119 to P7-S132 (STUDY line 965). By STUDY 19 (unit: statements opening a bullet; l08_unknowns.py):
- OPEN FOR RAMA (19.1), 3: P7-S129 (P5 SQ-2: whether any documented option can make a delivery trade use the cover-order route), P7-S130 (P5 SQ-3, as corrected by the P5 check: a delivery trade queued in the memory-only exit-retry queue at a stop) and P7-S132 (new; SQ1 exits that A12 places, SQ2 the rate-limit route in the shutdown window, SQ3 an exception in the exit-fill handler). "Exactly three statements ... (nothing else in this STUDY is OPEN FOR RAMA)" (STUDY line 969). Rama answered each sub-question OPEN in batch B00 on 17-Dec-2026 (OIR A11-01 to A11-05; section 19).
- Answered (19.2), 1: P7-S131 (P6 SQ-1), answered from the index (reports/ is A15's; scripts/backup_restore_drill.py is A03's).
- Allocation notes, not questions for Rama (19.3), 10: P7-S119 to P7-S128; with P4-S191, P4-S193 and P5-S121 they stay allocation notes, carried unchanged (AUDIT 1.3, line 27).

What static evidence cannot establish is consolidated as H34 (STUDY line 130: P7-S116, P7-S117; P1-S158; P2-S206, P2-S207; P3-S112, P3-S115 to P3-S118; P4-S135, P4-S185; P5-S117; P6-S137).

---

# PART B — AUDIT CONCLUSIONS

## 9. Method and totals

### 9.1 Method (AUDIT 1.5)

- The eight steps of D-54 (1), Document 04, sections 5.1 to 5.4, and Document 08, section 6, in every part: start from the STUDY statements; seek intended behaviour in every Document 04 section 5.1 family, keeping a source that states intent apart from evidence of actual behaviour ("code is never an intent source for itself"); find every place each value or key is read, set, overridden or defaulted; trace each flow end to end on every route (AUDIT line 38).
- Seven parts, AU1 to AU7 (AUDIT sections 5 to 11; record prefixes FP, RQ, SB, XF, GT, SH, LC), each written by one read-only helper and checked record by record and line by line by a second (AUDIT lines 19 and 40); Claude's consolidated resolution of the seven checks (the RESOLUTION, REV1 of 16-Dec-2026, accepted by ChatGPT on 16-Dec-2026) governed what was applied (AUDIT line 40).
- The assembly (AUDIT Round 9) was made by a read-only helper, by script only; results that changed keep their IDs and move to the place of their new result (FP-36 to the ISSUE and UNKNOWN records; SB-02, XF-20 and SH-28 to the MATCH records); the 13 adopted proposals are added under their proposed IDs; FP-41 is not a record (its evidence is in LC-05; the ID is retired); "Nothing is dropped, merged or renumbered; one finding, one count" (AUDIT line 47). Section 14's counts are the assembly scripts' (ASSEMBLY/tools/), which are not committed (AUDIT line 48).
- The AUDIT was checked at Round 10, corrected at Claude's independent check (AUDIT 15.2), revised after ChatGPT's step-7 review (Revision 1, AUDIT 15.5) and its section 15.5 status brought up to date by SC-1 (AUDIT line 3; line 13383); it is DRAFT, not approved by Rama.
- Results (AUDIT 1.6, line 52): MATCH (the code does what the sources intend); ISSUE (a difference from intended behaviour; a conflict between sources that the code resolves one way; or, where intent is not established, a defect or weakness of a Document 04 section 5.3 kind that the code itself demonstrates); UNKNOWN / NOT ESTABLISHED (runtime evidence needed and not surviving, or intent not established and no defect demonstrated by the code). "A lack of intent evidence alone is not an ISSUE." An item with a MATCH part and an ISSUE part counts as ISSUE.

### 9.2 Records by result (AUDIT 14.1)

Unit: records. Counting convention (AUDIT line 12735, applied by l02_records.py): each "##### <ID> — " block in n.3 and n.4 by the first word of its "Result and classification" field, and each row of an n.4 table whose first cell is a record ID of the part (MATCH); markers and kept draft wordings not read. The script's counts and ID lists equal AUDIT 14.1's table and lists (AUDIT lines 12741 to 12748 and 12754 to 12760); FP-41 is not counted ("retired; its finding is counted once, in LC-05", AUDIT line 12750).

| Part | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Records |
|---|---|---|---|---|
| AU1 (section 5) | 20 | 1 | 19 | 40 |
| AU2 (section 6) | 32 | 1 | 18 | 51 |
| AU3 (section 7) | 31 | 3 | 12 | 46 |
| AU4 (section 8) | 37 | 2 | 22 | 61 |
| AU5 (section 9) | 27 | 6 | 18 | 51 |
| AU6 (section 10) | 30 | 1 | 28 | 59 |
| AU7 (section 11) | 17 | 0 | 8 | 25 |
| Total | 194 | 14 | 125 | 333 |

Source: raw/L02_records.txt, table L02_TOTALS; section 25, row l02_records.py.

### 9.3 The MATCH records by part

Unit: records. 121 MATCH records are rows of the n.4 tables and 4 are blocks in n.4 whose result field begins with MATCH (SB-02, SB-46, XF-20, SH-28), 125 in all (l02_records.py):

| Part | MATCH records | IDs, rows of the n.4 tables | IDs, blocks in n.4 whose result field begins with MATCH |
|---|---|---|---|
| AU1 (section 5.4) | 19 | FP-20, FP-21, FP-22, FP-23, FP-24, FP-25, FP-26, FP-27, FP-28, FP-29, FP-30, FP-31, FP-32, FP-33, FP-34, FP-35, FP-37, FP-38, FP-39 | - |
| AU2 (section 6.4) | 18 | RQ-32, RQ-33, RQ-34, RQ-35, RQ-36, RQ-37, RQ-38, RQ-39, RQ-40, RQ-41, RQ-42, RQ-43, RQ-44, RQ-45, RQ-46, RQ-47, RQ-48, RQ-49 | - |
| AU3 (section 7.4) | 12 | SB-34, SB-35, SB-36, SB-37, SB-38, SB-39, SB-40, SB-41, SB-42, SB-43 | SB-02 (AUDIT line 5718), SB-46 (AUDIT line 5768) |
| AU4 (section 8.4) | 22 | XF-39, XF-40, XF-41, XF-42, XF-43, XF-44, XF-45, XF-46, XF-47, XF-48, XF-49, XF-50, XF-51, XF-52, XF-53, XF-54, XF-55, XF-56, XF-57, XF-58, XF-59 | XF-20 (AUDIT line 7628) |
| AU5 (section 9.4) | 18 | GT-33, GT-34, GT-35, GT-36, GT-37, GT-38, GT-39, GT-40, GT-41, GT-42, GT-43, GT-44, GT-45, GT-46, GT-47, GT-48, GT-49, GT-50 | - |
| AU6 (section 10.4) | 28 | SH-30, SH-31, SH-32, SH-33, SH-34, SH-35, SH-36, SH-37, SH-38, SH-39, SH-40, SH-41, SH-42, SH-43, SH-44, SH-45, SH-46, SH-47, SH-48, SH-49, SH-50, SH-51, SH-52, SH-53, SH-54, SH-55, SH-56 | SH-28 (AUDIT line 10319) |
| AU7 (section 11.4) | 8 | LC-17, LC-18, LC-19, LC-20, LC-21, LC-22, LC-23, LC-24 | - |

Source: raw/L02_records.txt, table L02_MATCH; section 25, row l02_records.py.

## 10. KNOWN DEFECTs and severity words

### 10.1 The rule and the position

- The KNOWN DEFECT rule is the A01 AUDIT's, section 1.6, as the A09 and A10 AUDITs applied it (conjunctive): (a) the code implements a mechanism for the case; (b) by language or library semantics that mechanism fails for certain whenever the case occurs; (c) the case is one that the code or an intent source says it handles, and it can arise under the documented set-up; (d) the outcome contradicts every intent source found (AUDIT 1.6, line 54).
- After the RESOLUTION: "KNOWN DEFECT given 0 in the whole AUDIT; contested (none given) RQ-06, RQ-26, XF-22, GT-13, GT-18 ... No KNOWN DEFECT given means none was established under the rule, not that no defect exists; every count is provisional until the step-8 discussion" (AUDIT 1.6, line 55). The five contested readings were put to Rama as R-1 to R-5 and answered OPEN (OIR A11-16, A11-17, A11-36, A11-44, A11-45; section 19).
- Severity words are used only with their basis stated in the record: "latent" (the case needs an input, a configuration value, a switch setting, a wiring or a server answer other than the committed or established ones) and "minor" (only where the evidence shows that the case changes no protective order, exit, close, stored status or capital figure at the committed values and has no other material operational or control impact) (AUDIT 1.6, line 56).

### 10.2 AUDIT 14.2 as printed

Units, as AUDIT 14.2 states them (AUDIT line 12764): the KNOWN DEFECT columns count record blocks, the KNOWN DEFECT class of each block's result field (212 blocks: the 208 ISSUE and UNKNOWN / NOT ESTABLISHED records and the 4 MATCH blocks SB-02, SB-46, XF-20 and SH-28); the "latent" and "minor" columns count records whose "Severity or impact" field uses the word for the record (negated uses not counted). The table, unchanged (AUDIT lines 12766 to 12775; l03_kd_severity.py):

| Part | KNOWN DEFECT given | contested (none given) | considered, not given | not considered ((a) fails) | not stated in the result field | "latent" (records) | "minor" (records) |
|---|---|---|---|---|---|---|---|
| AU1 | 0 | 0 | 12 | 8 | 1: FP-16 | 12: FP-01, FP-02, FP-03, FP-05, FP-07, FP-09, FP-10, FP-14, FP-15, FP-17, FP-19, FP-40 | 2: FP-10, FP-11 |
| AU2 | 0 | RQ-06, RQ-26 | 20 | 11 | 0 | 15: RQ-02, RQ-05, RQ-07, RQ-08, RQ-09, RQ-10, RQ-11, RQ-18, RQ-19, RQ-24, RQ-25, RQ-27, RQ-28, RQ-29, RQ-31 | 2: RQ-12, RQ-30 |
| AU3 | 0 | 0 | 27 | 9 | 0 | 29: SB-01, SB-03, SB-04, SB-05, SB-06, SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17, SB-18, SB-19, SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30, SB-44, SB-45 | 0: - |
| AU4 | 0 | XF-22 | 14 | 25 | 0 | 23: XF-01, XF-02, XF-03, XF-04, XF-05, XF-06, XF-07, XF-08, XF-09, XF-10, XF-11, XF-12, XF-13, XF-14, XF-15, XF-16, XF-17, XF-21, XF-23, XF-25, XF-31, XF-60, XF-61 | 6: XF-14, XF-29, XF-33, XF-34, XF-35, XF-36 |
| AU5 | 0 | GT-13, GT-18 | 19 | 12 | 0 | 17: GT-01, GT-03, GT-04, GT-05, GT-08, GT-09, GT-10, GT-11, GT-12, GT-13, GT-14, GT-15, GT-19, GT-23, GT-24, GT-32, GT-51 | 0: - |
| AU6 | 0 | 0 | 11 | 21 | 0 | 20: SH-01, SH-02, SH-03, SH-04, SH-05, SH-06, SH-07, SH-08, SH-09, SH-10, SH-11, SH-13, SH-14, SH-15, SH-17, SH-21, SH-22, SH-23, SH-57, SH-59 | 3: SH-02, SH-12, SH-20 |
| AU7 | 0 | 0 | 16 | 1 | 0 | 13: LC-01, LC-04, LC-05, LC-07, LC-09, LC-10, LC-11, LC-12, LC-13, LC-14, LC-15, LC-16, LC-25 | 0: - |
| Total | 0 | 5: RQ-06, RQ-26, XF-22, GT-13, GT-18 | 119 | 87 | 1 | 129 | 13 |

Source: raw/L03_kd_severity.txt, table L03_KD_PRINTED; section 25, row l03_kd_severity.py.

Totals, with their units: KNOWN DEFECT given 0; contested (none given) 5 record blocks, all ISSUE records (RQ-06, RQ-26, XF-22, GT-13, GT-18); considered, not given 119 record blocks; not considered ((a) fails) 87 record blocks; not stated in the result field 1 record block (FP-16); "latent" 129 records; "minor" 13 records (three records, FP-10, XF-14 and SH-02, are in both lists). The record IDs of the "latent" and "minor" columns are as printed above (FACT: 14.2's lists).

### 10.3 Which block stands in which KNOWN DEFECT class (derived)

AUDIT 14.2 prints the counts of the "considered, not given" and "not considered" classes, not their record IDs, and its script is not committed. Applying 14.2's stated rule (AUDIT line 12764) to each block's result field, l03_kd_severity.py places every block and reproduces every printed count, part by part; the placement is INTERPRETATION (derived, not printed; S9-P04, section 23.2). By unit: "considered, not given" is 119 record blocks, that is 117 ISSUE and UNKNOWN / NOT ESTABLISHED records and 2 MATCH blocks (SB-02, SB-46); "not considered" is 87 record blocks, that is 85 records and 2 MATCH blocks (XF-20, SH-28).

| KNOWN DEFECT class (AUDIT 14.2's column) | Record blocks, derived (INTERPRETATION) | of them ISSUE and UNKNOWN / NOT ESTABLISHED records | of them MATCH blocks | Record IDs (derived) |
|---|---|---|---|---|
| given | 0 | 0 | 0 | - |
| contested | 5 | 5 | 0 | RQ-06, RQ-26, XF-22, GT-13, GT-18 |
| considered, not given | 119 | 117 | 2 | FP-01, FP-02, FP-03, FP-04, FP-05, FP-06, FP-08, FP-09, FP-12, FP-15, FP-19, FP-40, RQ-01, RQ-02, RQ-03, RQ-05, RQ-07, RQ-08, RQ-11, RQ-14, RQ-15, RQ-16, RQ-17, RQ-19, RQ-20, RQ-21, RQ-23, RQ-24, RQ-28, RQ-29, RQ-31, RQ-50, SB-03, SB-05, SB-06, SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17, SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30, SB-44, SB-45, SB-02, SB-46, XF-01, XF-02, XF-04, XF-05, XF-07, XF-09, XF-11, XF-12, XF-21, XF-24, XF-25, XF-26, XF-60, XF-61, GT-01, GT-02, GT-03, GT-04, GT-05, GT-06, GT-07, GT-09, GT-10, GT-11, GT-14, GT-15, GT-16, GT-19, GT-21, GT-22, GT-23, GT-25, GT-32, SH-03, SH-04, SH-05, SH-07, SH-08, SH-09, SH-11, SH-17, SH-18, SH-26, SH-58, LC-01, LC-02, LC-03, LC-04, LC-05, LC-06, LC-07, LC-09, LC-10, LC-11, LC-12, LC-13, LC-14, LC-15, LC-16, LC-25 |
| not considered | 87 | 85 | 2 | FP-07, FP-10, FP-11, FP-13, FP-14, FP-17, FP-18, FP-36, RQ-04, RQ-09, RQ-10, RQ-12, RQ-13, RQ-18, RQ-22, RQ-25, RQ-27, RQ-30, RQ-51, SB-01, SB-04, SB-18, SB-19, SB-20, SB-21, SB-31, SB-32, SB-33, XF-03, XF-06, XF-08, XF-10, XF-13, XF-14, XF-15, XF-16, XF-17, XF-18, XF-19, XF-23, XF-27, XF-28, XF-29, XF-30, XF-31, XF-32, XF-33, XF-34, XF-35, XF-36, XF-37, XF-38, XF-20, GT-08, GT-12, GT-17, GT-20, GT-24, GT-26, GT-27, GT-28, GT-29, GT-30, GT-31, GT-51, SH-01, SH-02, SH-06, SH-10, SH-12, SH-13, SH-14, SH-15, SH-16, SH-19, SH-20, SH-21, SH-22, SH-23, SH-24, SH-25, SH-27, SH-29, SH-57, SH-59, SH-28, LC-08 |
| not stated | 1 | 1 | 0 | FP-16 |
| Total | 212 | 208 | 4 | |

Source: raw/L03_kd_severity.txt, table L03_KD_DERIVED; section 25, row l03_kd_severity.py.

### 10.4 XF-61 and LC-25 (OPEN)

14.2 lists XF-61 among AU4's "latent" records and LC-25 among AU7's (AUDIT lines 12771 and 12774), within the total of 129. XF-61's own field reads: 'no "latent" word (a store read failure is not one of the common brief 5's latent kinds; same basis as XF-18). Not minor: ...' (AUDIT line 7590); LC-25's reads: 'no severity word: the reach is not established, so "latent" is not supported on the evidence; ... (not minor)' (AUDIT line 11630). The matter was put to Rama in batch B22 as items B4 and B5 and stays OPEN: A11-72 and A11-73, "OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision" (OIR lines 7731 and 7746; S9-X03, section 23.2). This record changes neither the 129 nor either record.

## 11. The ISSUEs by part

One row per ISSUE record (unit: records; 194 in all: AU1 20, AU2 32, AU3 31, AU4 37, AU5 27, AU6 30, AU7 17; l09_issues.py, equal to AUDIT 14.1). Columns: the record ID; its result as the AUDIT heads it (the last parenthesised group of its "##### <ID> — " heading); the finding, the record's title as headed (the heading before that group; in 22 headings the assembly markers are left out first: FP-36, FP-40, RQ-07, RQ-08, RQ-09, RQ-10, RQ-24, RQ-31, RQ-50, SB-04, SB-19, SB-44, SB-45, XF-36, XF-60, XF-61, GT-51, SH-13, SH-57, SH-58, SH-59, LC-25); the treatment group and treatment from the record's AFR row (cell 14; section 18); and the OIR entries whose summary row names the record (OIR lines 6580 to 6664). The OIR summary table and the AFR rows' cells 13 to 15 name the same entries for 174 of the 194 records; for the other 20 (listed in raw/L09_issues.txt) the summary table also names a later entry (for example a batch-B22 entry) that the AFR row does not name, or the AFR cell names a related entry beside the record's own (LC-05's cell names A11-57, part AU1's recall question on FP-16, "beside it", AFR line 2333); neither register states a different fact.

### 11.1 Part AU1 (AUDIT section 5.3)

| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group (AFR) | OIR entries |
|---|---|---|---|---|
| FP-01 | ISSUE, latent; KNOWN DEFECT considered, not given | An exception other than BrokerError from the target call after the SL was accepted: OP treats it as "no protection", runs the emergency exit and the hard kill, and the accepted SL is left working with no orders row, no tracking and no cancel | B01-TG1, T1 | A11-06, A11-07 |
| FP-02 | ISSUE, latent; depends on P7-S132 | The shutdown-window rate-limit route: a RateLimitAbortedError at the target call after the SL was accepted leaves the SL working and unrecorded before the emergency exit and the hard kill | B01-TG1, T1 | A11-04, A11-06, A11-07, A11-79 |
| FP-03 | ISSUE | The SL-only route records "TGT unplaced (SL standing; TGT retry queued)" whatever the helper did, and opens with a CRITICAL log whose detail says "NOT escalating" | B02-TG1, T1 | A11-12 |
| FP-04 | ISSUE with MATCH parts | The first-placement after-check reads only the orders rows just written from the protocol's own values, before the adapter's tick snap, and no broker state; its docstring says the rows "mirror what was sent to the broker"; `tgt_ok` is set and never read; the tolerance is a literal | B02-TG1, T1 | A11-12 |
| FP-05 | ISSUE, latent; KNOWN DEFECT considered, not given | Resolver None, and product resolution outside the `try`: accepted legs left with no orders row and no cancel | B01-TG1, T1 | - |
| FP-06 | ISSUE | Tracking failures after the rows persisted: the full and CO routes hard-kill without the cancel the docstring states and leave fill-map rows without tracking; the SL-only route logs CRITICAL only | B01-TG3, T1 | A11-08, A11-09 |
| FP-07 | ISSUE | The hard-kill helper: a fixed "LIMIT_TRIPLE ... `_place_limit_triple_exits`" reason and source on every call, the four CO calls and the SL-only helper's two included; its docstring says "callers now run _emergency_market_exit BEFORE this", which holds for one of P1's ten calls | B01-TG4, T1 | A11-09 |
| FP-08 | ISSUE with a MATCH part | `_circuit_limits` fails open with a DEBUG record only (or none), so the placeability gate is off for that placement without an operator-visible record | B02-TG2, T1 | - |
| FP-09 | ISSUE, latent; KNOWN DEFECT (provisional) not supported: (c) fails | The one-argument cancel at OP L3267 cannot bind: a TypeError replaces the cancel and the hard kill on the CO persist-failure route and leaves the handler | B01-TG1, T1 | - |
| FP-10 | ISSUE: latent part (i), minor parts (ii) and (iii) | Configuration texts on P1's routes that the code does not apply: `smart_tgt.enabled` stated as a gate on the registration; the "Mirrors order_reconciler" comment on `_TERMINAL_ORDER_STATUSES`; the frozen R:R column "Read at fill by _place_*_exits" | B02-TG5, T1 | - |
| FP-11 | ISSUE, minor, with a MATCH part | Docstring and class texts against code: CO's "tgt_order_type"; ExitLegsResult's "both legs are present" (not enforced); `_persist_sl_only_protected`'s "Does NOT ... HARD_KILL" beside its two hard kills; `_cancel_broker_orders`' "Never raises" (accurate for the body) | B02-TG5, T1 | - |
| FP-12 | ISSUE | The TGT-retry flag: written through OrderManager's private store, its row count unread and "flagged" logged regardless; a trade whose status stayed outside OPEN/PARTIAL after a record failure is flagged but never selected by the retry query | B02-TG1, T1 | - |
| FP-13 | ISSUE | Alert texts against the protective state: the ORDER PLACED body marks the stop and target as done before any protective order exists, and the PARTIAL FILL body says "SL placed" whatever the placement did; the PARTIAL FILL call omits the required `severity`, so it is never sent | B02-TG5, T1 | A11-75 |
| FP-14 | ISSUE, latent | Absent input checks before the first placement: fill price, stop side and sign, target sign, quantity type, existing exits | B02-TG2, T1 | - |
| FP-15 | ISSUE, latent; KNOWN DEFECT considered, not given | A 0.0 fill price on a LONG entry gives a target of the stop times the ratio, and the after-check records `exits_verified = 1` ("ok", or a clamp note) | B02-TG1, T1 | A11-12 |
| FP-17 | ISSUE, latent, with MATCH parts | The exit fill-map rows carry a literal protocol and no intent, against the `_FillEntry` docstring's "populated for symmetry"; the exit side derives product MIS for every first-placement LIMIT_TRIPLE row | B02-TG4, T1 | - |
| FP-18 | ISSUE | A10 AS-01, A11 side: the strategies' declared CO_PLUS_TGT never reaches the receiving side; every first protection is LIMIT_TRIPLE, and the CO first protection and the CO-gated SmartTgt registration are unreachable on the committed wiring | B02-TG4, T1 | - |
| FP-19 | ISSUE, latent | The CO route's target failure: a rejection or an empty id raises and OP fires the hard kill (no emergency exit) while the bracket stop protects, against FIX-190's "a missing TGT is an opportunity cost" on the LIMIT_TRIPLE route and, on one reading, OP-LM3's CO scope line | B01-TG3, T1 | A11-10 |
| FP-36 | ISSUE, with a MATCH part | Placement under the hard kill: after a commit or record failure each handler continues to the protective call and P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) the SL and TGT are placed, although the adjacent comment says "nothing new can be placed" and the kill's texts say it blocks all orders | B02-TG3, T1 | A11-13 |
| FP-40 | ISSUE | A broker timeout at a protective leg is handled as a rejection: at the target call LIM returns the SL-only result ("TGT rejected"; "TGT retry queued") although the target may be working at the broker with no orders row; at the SL call OP runs the "no protection" route (emergency exit, hard kill) although the SL may be working with no row | B01-TG2, T1 | A11-11 |

Source: raw/L09_issues.txt, table L09_ISSUES_AU1; section 25, row l09_issues.py.

### 11.2 Part AU2 (AUDIT section 6.3)

| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group (AFR) | OIR entries |
|---|---|---|---|---|
| RQ-01 | ISSUE | The TGT retry skips under SOFT_KILL as well as HARD_KILL | B03-TG1, T1 | A11-14 |
| RQ-02 | ISSUE (latent) | The TGT retry's market window: module constants, no calendar test | B03-TG1, T1 | A11-15 |
| RQ-03 | ISSUE | A failed candidate read is a clean cycle and never reaches the crash-loop alert | B03-TG2, T1 | - |
| RQ-04 | ISSUE | The TGT-retry flag writes have no status predicate and move updated_at | B03-TG4, T1 | - |
| RQ-05 | ISSUE (latent), with MATCH parts | The TGT retry's wrong-side test runs only when the quote returns a band | B03-TG3, T1 | - |
| RQ-06 | ISSUE | place_tgt_only "NEVER raises" but catches only BrokerError | B03-TG2, T1 | A11-16 |
| RQ-07 | ISSUE (latent) | A queued exit retry whose symbol is missing from the instrument cache blocks every queued exit retry | B04-TG1, T1 | - |
| RQ-08 | ISSUE (latent) | The tick-callback registration is an unlocked check-then-set of a bound method the feed cannot de-duplicate | B04-TG1, T1 | - |
| RQ-09 | ISSUE (latent) | An exception in one fired exit retry loses the other collected entries | B04-TG1, T1 | - |
| RQ-10 | ISSUE (latent) | The exit retry's SL-exists branch discards retry_tgt_for_trade's result | B04-TG2, T1 | - |
| RQ-11 | ISSUE | An SL-only result on the exit retry fails the persist, cancels the live SL and fires the hard kill | B04-TG2, T1 | - |
| RQ-12 | ISSUE (minor), with a MATCH part | The soft_kill texts against the hard kill in the code | B04-TG5, T1 | - |
| RQ-13 | ISSUE | The exit retry and the emergency exit make no kill-switch check | B04-TG3, T1 | A11-18 |
| RQ-14 | ISSUE | The emergency exit's EXITING write: after the order, with no status predicate, and on the "already flat" branch with no order | B05-TG1, T1 | - |
| RQ-15 | ISSUE | The resting-exit cancel query omits REJECTED | B05-TG1, T1 | - |
| RQ-16 | ISSUE | The emergency quantity is the symbol's net across products, sent under the trade's intent | B05-TG2, T1 | A11-20 |
| RQ-17 | ISSUE | A failed positions read gives an unlogged fallback, and some malformed payloads read as flat | B05-TG2, T1 | - |
| RQ-18 | ISSUE (latent) | The emergency exit's price helper is called outside any try, so an exception skips the caller's hard kill | B05-TG3, T1 | - |
| RQ-19 | ISSUE (latent) | A SELL emergency exit at an LTP of about one tick prices at 0.0, which the adapter refuses, with no MARKET fallback | B05-TG3, T1 | - |
| RQ-20 | ISSUE | The emergency exit's MARKET fallback is sent without the protection band | B05-TG3, T1 | - |
| RQ-21 | ISSUE | The emergency order is recorded with leg "EOD", whose exit reason is "EOD_SQUAREOFF" | B05-TG4, T1 | A11-21 |
| RQ-22 | ISSUE | A failed emergency order, and an "already flat" skip, send no alert from P2's code | B05-TG4, T1 | - |
| RQ-23 | ISSUE | _cancel_broker_orders passes a None id through, and no caller learns whether a cancel failed | B05-TG1, T1 | - |
| RQ-24 | ISSUE (latent) | Two callers of retry_tgt_for_trade on different threads share no guard beyond the orders-table read | B03-TG3, T1 | - |
| RQ-25 | ISSUE, latent | The TGT-only chain makes no protocol or DELIVERY test, and every retried TGT is registered as "LIMIT_TRIPLE" | B03-TG3, T1 | - |
| RQ-26 | ISSUE | The stored TGT price is the value before the adapter's tick snap, against "the price actually placed at the broker" | B03-TG4, T1 | A11-17 |
| RQ-27 | ISSUE | A restart loses the exit-retry queue with no database trace | B04-TG4, T1 | A11-02, A11-19, A11-79 |
| RQ-28 | ISSUE, latent | resolve() runs outside a try after the broker placement on both retry paths, and the exit retry's no-resolver branch neither cancels nor kills | B04-TG2, T1 | - |
| RQ-29 | ISSUE, latent | On the exit retry, a non-BrokerError from the TGT leg escalates a position whose SL is live, and leaves that SL unrecorded and outside the resting-exit cancel | B04-TG2, T1 | A11-04, A11-79 |
| RQ-30 | ISSUE, minor, with a MATCH part | The comment "(DEBUG only)" above the flag clear stands over an INFO log | B03-TG4, T1 | - |
| RQ-31 | ISSUE (latent) | A hard kill fired by the exit retry is persisted as triggered by "order_placer._place_limit_triple_exits" | B04-TG5, T1 | - |
| RQ-50 | ISSUE | After an accepted emergency order, a failure in the persist, registration or track step logs ERROR only and leaves the closing order partly or wholly unrecorded while the trade is EXITING | B05-TG4, T1 | - |

Source: raw/L09_issues.txt, table L09_ISSUES_AU2; section 25, row l09_issues.py.

### 11.3 Part AU3 (AUDIT section 7.3)

| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group (AFR) | OIR entries |
|---|---|---|---|---|
| SB-01 | ISSUE | `smart_tgt.enabled` gates nothing: STM is built with a literal True and OP's gate does not read the key | B06-TG1, T1 | A11-22 |
| SB-03 | ISSUE with a MATCH part | BreakevenManager: never constructed (MATCH with a recorded conflict), and its registration gate cannot open even if wired | B08-TG1, T1 (its ISSUE part) | A11-29 |
| SB-04 | ISSUE | SlBreachMonitor: never constructed, its "wired into the tick dispatcher" docstring is stale, and without a token map it would cache no price even if registered | B08-TG1, T1 | A11-30, A11-71 |
| SB-05 | ISSUE | STM trail: the distance is an absolute value, so an adverse move produces an advancing stop beyond entry (BC-01) | B06-TG2, T1 | A11-25, A11-69 |
| SB-06 | ISSUE with a MATCH part | STM trail: the new stop lands within one step of the best high or low and can lie beyond the candle's close; the trail path has no test of the side of the current price | B06-TG2, T1 | A11-25, A11-69 |
| SB-07 | ISSUE with a MATCH part | Reconnect recompute: up to 390 candles of the token, including candles before the registration and synthetic ones, on the feed's thread at the first reconnect attempt, with no recovery from a failure part-way | B07-TG1, T1 | - |
| SB-08 | ISSUE | STM threads and locks: two modifies of one trade can run at once and the last success handled wins in memory and in `smart_tgt_state`; unlocked `_inflight_futures` and `_enabled`; in-flight modifies after `stop()` | B07-TG2, T1 | - |
| SB-09 | ISSUE | STM terminal classification: eight reason substrings, including "order rejected" and "invalid order", end the trail silently | B07-TG3, T1 | - |
| SB-10 | ISSUE | STM takes its own "order" token and the adapter takes a second one for the same modify; the two wait failures are handled differently | B07-TG3, T1 | - |
| SB-11 | static ISSUE; the broker's answer UNKNOWN / NOT ESTABLISHED | The trail is sent as a "regular" modify of the cover order's entry id | B06-TG4, T1 | - |
| SB-12 | ISSUE | STM start-up LTP check: it writes and changes nothing, and reads a 0.0 quote as a price (LONG CRITICAL, SHORT "OK") | B07-TG1, T1 | - |
| SB-13 | ISSUE | STM restore trusts every `smart_tgt_state` row, and the shutdown and start-up windows let an exit fill leave the row of a closed trade | B07-TG1, T1 | - |
| SB-14 | ISSUE with a MATCH part | STM changes memory before unwrapped store calls at registration and unregistration; a failed trail persist is logged and swallowed by design | B07-TG2, T1 | - |
| SB-15 | ISSUE | `smart_tgt_state` UPDATE and DELETE carry no from-state predicate or row-count check; eod_cleanup step 3 deletes rows of trades that are not OPEN or PARTIAL, including non-terminal ones | B07-TG2, T1 | - |
| SB-16 | ISSUE | STM's CRITICAL threshold has no wired callback and STM has no notifier: the "alert" is a log line; the no-CO-row failure never reaches the threshold test | B07-TG3, T1 | - |
| SB-17 | ISSUE | OP's comment "smart_tgt tolerates 0 (LTP lookup fallback)" against STM, which has no such fallback: a trade registered with token 0 is never trailed | B06-TG1, T1 | A11-70 |
| SB-18 | ISSUE with MATCH parts | STM rounding: the two docstrings disagree on direction (the code follows L731-L732); STM's own fallback tick is the literal 0.05; the three classes' tick guards differ | B06-TG3, T1 | - |
| SB-19 | ISSUE with a MATCH part | The per-strategy `smart_tgt_*` fields are read by no code, while the `smart_tgt_state` comments name them as the source and the loader's docstring says per-strategy values are not supported | B06-TG1, T1 | A11-26 |
| SB-20 | ISSUE with a MATCH part | STM's volume-dependent branch is an empty placeholder and its comments say candle volume is "always 0", while the store sums tick volume | B06-TG3, T1 | - |
| SB-21 | ISSUE | Unused names: STM's `import math` and `_MAX_CONSECUTIVE_FAILURES`, and OP's `new_trade_id` import | B07-TG4, T1 | - |
| SB-22 | ISSUE | BEM `on_candle_close` has no instrument filter: every candle moves every tracked trade's best price | B08-TG2, T1 | - |
| SB-23 | ISSUE | BEM's SL lookup accepts PARTIAL, EXPIRED, UNKNOWN_IN_FLIGHT, PENDING and SUBMITTED rows, excludes a 'REJECTED' the CHECK does not allow, and takes `LIMIT 1` with no ORDER BY | B08-TG2, T1 | - |
| SB-24 | ISSUE with a MATCH part | BEM's stops: breakeven is the entry price exactly (as stated); the thresholds are unordered and unvalidated; BEM never reads the stop's current trigger; nearest-tick rounding can put "breakeven" on the losing side | B08-TG2, T1 | - |
| SB-25 | ISSUE | BEM's modify: retries sleep on the calling thread, no refusal is classified as terminal, the failure count is never compared, the "no symbol" comments contradict BEM's own call, and pre-loop errors leave the milestone armed | B08-TG2, T1 | - |
| SB-26 | ISSUE | SBM's exposure query does not test `reconciliation_status`, omits PARTIAL and UNKNOWN_IN_FLIGHT from the live-stop statuses, and treats every CO trade and every LIMIT_TRIPLE trade awaiting its stop row as exposed | B08-TG3, T1 | - |
| SB-27 | ISSUE with a MATCH part | SBM's emergency exit: the alert says "fired" and "MISSING" at ERROR before anything is placed (docstring: CRITICAL); the marketable LIMIT matches the later FIX-181 text (MATCH with a recorded conflict); the MARKET fallback is unreachable | B08-TG4, T1 | - |
| SB-28 | ISSUE with a MATCH part | SBM's writes after an emergency exit: exit fields set on a trade that stays OPEN or PARTIAL before any fill, and an orders row that records 'MARKET', 'MIS' and no price although a marketable LIMIT with the position's own product was sent | B08-TG4, T1 | - |
| SB-29 | ISSUE with a MATCH part | SBM's de-duplication: the "cooldown" is a permanent in-process mark set before the alert and the order, kept after a failed placement and lost at a restart, after which a handled trade can be exposed again | B08-TG3, T1 | - |
| SB-30 | ISSUE with a MATCH part | The three managers read no other exit path and no other manager; only the BEM and structure-exit pair has a guard, a start-up refusal | B08-TG5, T1 | - |
| SB-44 | ISSUE; Latent | STM's trail has no guard for a NaN or infinite price | B06-TG2, T1 | - |
| SB-45 | ISSUE; Latent | SBM's throttled pass would hold the live-feed consumer thread and `_lock` through the query, the alert and the placement, with no handler of its own | B08-TG3, T1 | A11-71 |

Source: raw/L09_issues.txt, table L09_ISSUES_AU3; section 25, row l09_issues.py.

### 11.4 Part AU4 (AUDIT section 8.3)

| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group (AFR) | OIR entries |
|---|---|---|---|---|
| XF-01 | ISSUE, latent; KNOWN DEFECT considered, not given | A raise after start() inside main.py's wiring try leaves the callback registered and the stop skipped | B09-TG1, T1 | - |
| XF-02 | ISSUE, latent; KNOWN DEFECT considered, not given | The census line for the structure exit reads "NEVER-CONSTRUCTED [expected]" whether or not it is built | B09-TG1, T1 | - |
| XF-03 | ISSUE, with MATCH parts, latent | The EXITING mark has no from-state predicate and no re-read, and SEM reads no kill-switch, session or square-off state | B09-TG2, T1 | A11-33, A11-34, A11-35 |
| XF-04 | ISSUE, latent; KNOWN DEFECT considered, not given | The resting-exit cancel's result is not read, and CANCELLED is written for each row whatever the broker answered | B09-TG2, T1 | - |
| XF-05 | ISSUE, with a MATCH part, latent; KNOWN DEFECT considered, not given | A None or unexpected positions response is read as flat after the mark and the cancels, and the flatten is skipped | B09-TG3, T1 | - |
| XF-06 | ISSUE, with MATCH parts, latent | The flatten quantity is the symbol's net MIS quantity at the broker, preferred to the trade's | B09-TG3, T1 | - |
| XF-07 | ISSUE, with MATCH parts, latent; KNOWN DEFECT considered, not given | The flatten's buffer is the literal EMERGENCY_EXIT_BUFFER_PCT, not capital.emergency_exit_buffer_pct | B09-TG3, T1 | - |
| XF-08 | ISSUE, with MATCH parts, latent | The flatten order is tracked before its orders row is inserted | B09-TG4, T1 | - |
| XF-09 | ISSUE, latent; KNOWN DEFECT considered, not given | The flatten's fill closes no trade: the order is not in the placer's fill map, and the trade stays EXITING until A12's stuck-EXITING check | B09-TG4, T1 | A11-31 |
| XF-10 | ISSUE, latent | The break alert is sent whatever the flatten's outcome, and a failed send leaves no log line | B09-TG4, T1 | - |
| XF-11 | ISSUE, latent; KNOWN DEFECT considered, not given | The trail compares with the stored stop and writes nothing, so a later, lower zone can lower the broker stop | B10-TG1, T1 | - |
| XF-12 | ISSUE, latent; runtime part UNKNOWN; KNOWN DEFECT considered, not given | The trail reads the oldest qualifying SL row; EXPIRED is not excluded and superseded_by is not read | B10-TG1, T1 | - |
| XF-13 | ISSUE, latent; runtime part UNKNOWN | The trail's limit can come out 0.0 and is not checked before the modify | B10-TG1, T1 | - |
| XF-14 | ISSUE, with a MATCH part; minor for the map's growth, latent for the "" key | The trail's debounce map is never pruned, and candles without a ts share the key "" | B10-TG3, T1 | - |
| XF-15 | ISSUE, latent | structure_exit.sl_buffer_pct is not tied to sr_detector.sl_buffer_pct, and neither sl_buffer_pct nor break_buffer_pct is range- or sign-checked | B10-TG2, T1 | - |
| XF-16 | ISSUE, with an UNKNOWN part, latent | Candle inputs are not checked: synthetic candles drive the trail and, with a negative break_buffer_pct, could confirm a break; a NaN close passes the trail's wrong-side guard when the quote fails | B10-TG2, T1 | A11-32 |
| XF-17 | ISSUE, with MATCH parts, latent | An open trade whose symbol has no zone set is passed over without a log line, after a restart or once the set has outlived its TTL | B10-TG2, T1 | - |
| XF-18 | ISSUE | A get_trade exception escapes the exit-fill dispatch: no close, no redelivery, and the leg stays watched | B11-TG1, T1 | A11-05, A11-79 |
| XF-19 | ISSUE, with MATCH parts | The exit-leg branches of the partially-terminated and status handlers remove the entry and log only | B11-TG1, T1 | - |
| XF-21 | ISSUE, latent; runtime part UNKNOWN; KNOWN DEFECT considered, not given | A Kite REJECTED exit leg reaches OP as FAILED, and a Kite EXPIRED one not at all, although OP's handler lists EXPIRED | B11-TG1, T1 | - |
| XF-22 | ISSUE; KNOWN DEFECT contested; runtime part UNKNOWN | OM writes an exit leg's orders row with no status predicate, and a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL was seen; nothing writes the fill afterwards | B11-TG2, T1 | A11-36 |
| XF-23 | ISSUE, latent; runtime part UNKNOWN | OrderFilled does not mark a substituted quantity or price, and the exit-fill handler uses the figures as reported | B11-TG2, T1 | - |
| XF-24 | ISSUE; KNOWN DEFECT considered, not given | The costing call carries no direction, so a SHORT's charges follow the "BUY entry + SELL exit" formula | B11-TG3, T1 | - |
| XF-25 | ISSUE, latent; KNOWN DEFECT considered, not given; runtime part UNKNOWN | An entry price of NULL or 0 becomes 0.0 and skips close_trade's ceiling | B11-TG3, T1 | - |
| XF-26 | ISSUE, with a MATCH part; KNOWN DEFECT considered, not given | One WARNING "order_placer.exit_fill_already_closed" covers a lost compare-and-swap, a missing trade and the ceiling; the last two leave the trade open | B11-TG1, T1 | - |
| XF-27 | ISSUE; runtime part UNKNOWN | An exit fill smaller than the trade's quantity closes the whole trade, with one WARNING as the only trace | B11-TG3, T1 | - |
| XF-28 | ISSUE, with MATCH parts | The trail-count copy uses OM's private `_store`, outside a transaction, with no status predicate, and a failure is logged at DEBUG only | B12-TG1, T1 | - |
| XF-29 | ISSUE, with MATCH parts | The OCO helper's terminal set lacks EXPIRED, it never cancels EOD legs, and a refused or raised cancel is logged WARNING only | B12-TG1, T1 | - |
| XF-30 | ISSUE | A fill after the close is logged "already_closed" and recorded nowhere, and an EOD leg in flight is not cancelled when an SL or TGT fill wins | B12-TG1, T1 | - |
| XF-31 | ISSUE, latent | After a restart a structure-exit flatten row still OPEN is rehydrated and its fill closes the trade as EOD_SQUAREOFF, and a resting row marked CANCELLED while live is not rehydrated | B12-TG2, T1 | - |
| XF-32 | ISSUE, with MATCH parts | None of the routes that leave a trade open after its exit leg filled alerts the operator | B12-TG2, T1 | A11-05, A11-79 |
| XF-33 | ISSUE, minor | SEM's "mirror" comments cite stale lines and claim behaviour the code does not copy; two status-set constants are unused | B10-TG3, T1 | - |
| XF-34 | ISSUE, minor | close_trade's comment points to "order_placer.py:2249" for the ValueError mapping, which is OP L2379 at the baseline | B12-TG3, T1 | - |
| XF-35 | ISSUE, minor | The schema's comment on EXITING names only the kill switch | B12-TG3, T1 | - |
| XF-36 | ISSUE, minor | `_FillEntry`'s docstring says the four LIMIT_TRIPLE entry fields are "populated for symmetry" on exit legs, and no exit-leg construction populates them | B12-TG3, T1 | A11-63 |
| XF-60 | ISSUE, latent; KNOWN DEFECT considered, not given | A raise inside the flatten, after the EXITING mark and the cancels, ends the break exit with no flatten order and no alert; the trade stays EXITING with its resting exits cancelled | B09-TG4, T1 | A11-77 |
| XF-61 | ISSUE; runtime part UNKNOWN; KNOWN DEFECT considered, not given | A raise in close_trade's read-back after its commit is logged "close_trade_failed" and skips the OCO cancel, release_used and PositionClosed for a trade that is CLOSED | B12-TG1, T1 | A11-72 |

Source: raw/L09_issues.txt, table L09_ISSUES_AU4; section 25, row l09_issues.py.

### 11.5 Part AU5 (AUDIT section 9.3)

| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group (AFR) | OIR entries |
|---|---|---|---|---|
| GT-01 | ISSUE, latent | The GTT leg prices are sent unchecked, and the placer's docstring omits the helper's ValueError | B13-TG1, T1 | A11-37 |
| GT-02 | ISSUE, with MATCH parts | The placer's own refusals and the helper's ValueError go to the emergency exit and the hard kill, while broker LTP rejections go to the retry | B13-TG1, T1 | A11-02, A11-38 |
| GT-03 | ISSUE, latent | The CO_PLUS_TGT exit path does not test `is_gtt`; no trade entered by this process reaches it | B13-TG2, T1 | A11-01, A11-78 |
| GT-04 | ISSUE, latent | The broker's GTT id is used unchecked; a failed persist is only logged, while `exits_verified = 1` is written and the "reconcile heals" claim does not hold for a failed leg update | B13-TG3, T1 | A11-02, A11-39 |
| GT-05 | ISSUE, latent | The leg update matches on gtt_id only, while the placer's texts say it updates "the existing ACTIVE row" | B13-TG3, T1 | - |
| GT-06 | ISSUE; runtime UNKNOWN / NOT ESTABLISHED | No lock is shared by the fill path, the exit retry, the monitor and the adoption prepass; the sweep's "leak" test reads the pass's earlier row set | B14-TG2, T1 | A11-02 |
| GT-07 | ISSUE, with MATCH parts | FH-34: `_finalize_cnc_gtt` swallows a failed verification write with no log, writes "verified" without regard to the durable row, and keeps a stale "Phase 2" text | B13-TG3, T1 | - |
| GT-08 | ISSUE, latent | The TGT-only retry route has no DELIVERY gate although FEE's comment calls its gate the single one for all call sites | B13-TG2, T1 | A11-02 |
| GT-09 | ISSUE, latent | Empty broker answers are used as data, against the Y4 no-data rule; through the ladder they can delete a live GTT or close an open trade | B14-TG1, T1 | - |
| GT-10 | ISSUE, latent | `held` is the account's quantity of the symbol, not the trade's, and drives the mismatch rung, the re-protect and the recreated quantity | B14-TG1, T1 | A11-40 |
| GT-11 | ISSUE, latent | Every broker GTT status other than "active" and "triggered" is read as a missing GTT; the CANCELLED and REJECTED statuses the schema names are never written | B14-TG1, T1 | - |
| GT-12 | ISSUE, with MATCH parts, latent | The ladder compares neither the broker GTT's triggers, leg prices or leg quantities nor the trade's status with the row, yet stamps the row verified | B14-TG1, T1 | - |
| GT-13 | ISSUE; KNOWN DEFECT contested | An external close with a resting GTT is finalised as "GTT_EXIT", announced as "closed via GTT", after a delete whose outcome is not checked | B15-TG1, T1 | A11-41, A11-44 |
| GT-14 | ISSUE, with MATCH parts, latent | The GTT close's exit price is the last same-symbol, same-side fill of the day, else the LTP, else the entry price, with no product or order filter, no source label and silent errors | B15-TG2, T1 | - |
| GT-15 | ISSUE, with MATCH parts, latent | P&L and release use `trades.qty_filled` and one exit price; a re-protect books and releases nothing for the part a GTT sold | B15-TG2, T1 | - |
| GT-16 | ISSUE, with MATCH parts | The GTT close commits its CLOSED gate first and the release, financials, publication and CLEANED write separately; no path completes a trade left after the gate, and "Capital released." is sent whatever happened | B15-TG2, T1 | - |
| GT-17 | ISSUE | The GTT route writes neither closure axis although the closure vocabulary names "GTT" as the delivery exit mechanism | B15-TG1, T1 | - |
| GT-18 | ISSUE; KNOWN DEFECT contested | `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row and the trade leaves the monitor and the reconciler's exclusion; the F6 re-placement reuses the fired triggers | B15-TG3, T1 | A11-42, A11-45 |
| GT-19 | ISSUE, with MATCH parts, latent | The pre-open drain re-places with the queued quantity and re-reads neither the GTT list nor the holding | B15-TG3, T1 | - |
| GT-20 | ISSUE | No code clears `needs_review`, while the store's and CGM's texts describe a clear "until the operator clears it or the state changes" | B15-TG4, T1 | A11-43 |
| GT-21 | ISSUE, with MATCH parts | A quantity mismatch deletes the GTT, latches the row and keeps it ACTIVE, as designed; the alert says "Wrong-qty GTT cancelled" whether or not a GTT was present or deleted | B15-TG4, T1 | - |
| GT-22 | ISSUE; runtime UNKNOWN / NOT ESTABLISHED | No gtt_state UPDATE carries a from-state predicate | B14-TG2, T1 | - |
| GT-23 | ISSUE, with MATCH parts, latent | Adoption binds a broker GTT to a trade by symbol, as designed, but writes no cache entry, so a later placement for the adopted trade places a second GTT; its row is stamped verified without a holding comparison | B14-TG3, T1 | A11-02 |
| GT-24 | ISSUE, latent | The M2 soft kill with its CRITICAL alert, and the cap alerts at 45 and 50, repeat on every pass with no latch; the M2 trade's rows are never reconciled while the condition lasts | B14-TG4, T1 | - |
| GT-25 | ISSUE, with MATCH parts | An exception inside a monitor pass abandons the remaining rows and the sweep, with an ERROR log at the reconciler and no alert; two payload shapes raise outside any try | B14-TG4, T1 | - |
| GT-32 | ISSUE, with MATCH parts, latent | Restart and tracking: the cache is rebuilt at boot, but a failed hydration is only logged, and a DELIVERY trade waiting in the memory-only exit-retry queue at a stop, or dropped from it by its TTL, is found by no A11 code | B15-TG5, T1 | A11-02 |
| GT-51 | ISSUE, with a MATCH part, latent | The adoption prepass defers on a broker failure with an ERROR log and no alert, and the reconciler discards its result, while the module's Y4 text says a gather failure defers and alerts | B14-TG3, T1 | A11-02 |

Source: raw/L09_issues.txt, table L09_ISSUES_AU5; section 25, row l09_issues.py.

### 11.6 Part AU6 (AUDIT section 10.3)

| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group (AFR) | OIR entries |
|---|---|---|---|---|
| SH-01 | ISSUE, latent | The innings cap: the schema says "at most 3", the loader and the spec allow 1 to 5, and no constraint enforces either | B16-TG1, T1 | A11-46 |
| SH-02 | ISSUE, latent, minor | The exit reason "OPEN" is listed by the spec and the schema and never written | B16-TG1, T1 | - |
| SH-03 | ISSUE, latent; KNOWN DEFECT not given | The innings close has no from-state predicate and no row-count check: two closes of one inning, or a cascade that races the EOD copy, leave memory and table inconsistent | B16-TG2, T1 | - |
| SH-04 | ISSUE, latent | The tracker's lock is held across the innings UPDATE, against the comment at ST L261, and its synchronous handlers run on the publishers' threads, not on an "event bus thread" | B16-TG2, T1 | - |
| SH-05 | ISSUE, latent | A failed close keeps the inning "for reconciler recovery", which no code performs, and the EOD clear then drops it with its row still open | B16-TG3, T1 | A11-48 |
| SH-06 | ISSUE, latent | An inning with no tick closes at EOD at its entry price, with no WARNING, and nothing subscribes the innings' symbols; the `live_feed` argument the docstrings describe is never used | B16-TG3, T1 | A11-47 |
| SH-07 | ISSUE, latent | `_eod_fired` is never reset, so after midnight in the same process no inning cascades | B16-TG4, T1 | - |
| SH-08 | ISSUE, latent; static part of L1-027 | Innings left open by an earlier process are neither loaded, closed nor updated by a new process | B16-TG4, T1 | - |
| SH-09 | ISSUE with MATCH part, latent | The tick close uses the LTP even when the stop was found on the bid or ask, and in LTP mode bid and ask are 0.0 | B17-TG1, T1 | - |
| SH-10 | ISSUE, latent | An exception in the tracker's tick path ends the dispatcher's batch for the candle store too | B17-TG2, T1 | - |
| SH-11 | ISSUE, latent | The strategy-derived stop and target are unreachable on the committed wiring; the reachable fallback differs from the spec's rule, inning 1's FIX-013 recalculation never runs, and the docstrings name a `StrategySchema` type | B17-TG1, T1 | - |
| SH-12 | ISSUE, minor | The effect-telemetry registry entry carries line numbers and a key name that do not match the baseline | B17-TG3, T1 | - |
| SH-13 | ISSUE, latent | Simulated stops and targets are neither rounded nor snapped to the tick, while the real legs are | B17-TG1, T1 | - |
| SH-14 | ISSUE, latent | Innings timestamps mix naive and offset forms in one column, and an unparseable trade time becomes "now" without a log | B17-TG3, T1 | - |
| SH-15 | ISSUE, latent | The inning alert omits the entry price that the spec and the test's docstring require | B17-TG3, T1 | - |
| SH-16 | ISSUE with MATCH parts | Four silent failure routes in the recorder: enrichment reads, the quote read, the trade read and the three best-effort inserts leave no trace | B18-TG1, T1 | - |
| SH-17 | ISSUE, latent | A broker 429 on the recorder's post-fill quote read penalizes the "order" category used by protective and exit order calls, against "can NEVER block or fail trade execution" | B18-TG2, T1 | - |
| SH-18 | ISSUE | A `slippage_pct` of 0.0 is stored as NULL, and zero prices or quantities are read as absent | B19-TG1, T1 | - |
| SH-19 | ISSUE | Column meanings: `market_execution_context.ltp` holds the fill price, `captured_at` is the insert time, `recent_range_pct` and `exchange_timestamp` are never written, and `leg` takes values the schema comment does not list | B19-TG1, T1 | - |
| SH-20 | ISSUE, minor, with MATCH part | The enrichment docstring says "all None on any miss" while a failure of the second read keeps the first read's values | B18-TG1, T1 | - |
| SH-21 | ISSUE, latent | Fill figures substituted by the monitor reach the recorder unmarked and are stored as raw facts | B18-TG1, T1 | - |
| SH-22 | ISSUE | The roll-up measures target slippage against `tgt_initial`, not the target leg recomputed from the fill, and stop slippage against `sl_initial`, not a stop moved later | B19-TG1, T1 | A11-49 |
| SH-23 | ISSUE with MATCH parts | Sources of truth that can disagree between the records: exit price, exit reason, price band, ids and times | B19-TG2, T1 | - |
| SH-24 | ISSUE | The three slippage tables have no FOREIGN KEY and no UNIQUE, `order_id` holds the internal id while `orders` is keyed by the broker id, and a repeated event adds duplicate rows | B19-TG2, T1 | - |
| SH-25 | ISSUE with MATCH part | `market_execution_context` is written on every Live fill and read by no code | B19-TG2, T1 | - |
| SH-26 | ISSUE | `publish` submits to the recorder's executors with no try, so a `RuntimeError` from `submit` would come before the synchronous handlers | B18-TG3, T1 | - |
| SH-27 | ISSUE | Nothing calls `EventBus.shutdown`, whose docstring says "Call at process exit"; events queued in the recorder's executors may be lost at a stop | B18-TG3, T1 | - |
| SH-57 | ISSUE, latent | The tracker's synchronous close runs on the live feed's single consumer thread, which also runs OP's exit-retry tick callback, so a slow close delays the retry of a failed exit for every symbol | B17-TG2, T1 | - |
| SH-58 | ISSUE; runtime effect UNKNOWN / NOT ESTABLISHED | The recorder's post-fill quote read draws on the "quote" bucket that exit-path price reads share, with no priority, so the "NEVER blocks or affects trade execution" claim does not cover token competition | B18-TG2, T1 | - |
| SH-59 | ISSUE, latent | A partially filled order that ends CANCELLED, FAILED or EXPIRED is published as `OrderPartiallyTerminated`, which the recorder does not subscribe, so its fill gets no execution or context row | B18-TG3, T1 | - |

Source: raw/L09_issues.txt, table L09_ISSUES_AU6; section 25, row l09_issues.py.

### 11.7 Part AU7 (AUDIT section 11.3)

| Record | Result, as headed in the AUDIT | Finding (the record's title, as headed) | Treatment group (AFR) | OIR entries |
|---|---|---|---|---|
| LC-01 | ISSUE, with a MATCH part; KNOWN DEFECT considered, not given | The two raw EXITING writes on A11 paths carry no from-state predicate, against the conditional write that the same fix family states as required in A13's flatten | B20-TG1, T1 | A11-53 |
| LC-02 | ISSUE, with MATCH parts; runtime part UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given | No per-trade lock or in-flight exit marker is shared by the A11 exit paths; the code permits duplicate broker actions within timing windows | B20-TG1, T1 | A11-54 |
| LC-03 | ISSUE, with a MATCH part on the GTT route; KNOWN DEFECT considered, not given | On every A11 placement the broker call precedes the local record, so a stop or a raise between them leaves a broker order that no A11 structure holds | B20-TG2, T1 | A11-02, A11-55, A11-79 |
| LC-04 | ISSUE, latent; KNOWN DEFECT considered, not given | A raise in the unguarded smart-target start-up step stops the start-up after the order monitor and the reconciler run, so the TGT retry thread is never started and no shutdown routine runs | B20-TG3, T1 | - |
| LC-05 | ISSUE; what protects the position UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given | After a restart an ENTRY leg still working at the stop is watched again by the order monitor but not by OP, so its fill returns at OP's dispatcher with no first protection and no log line | B20-TG2, T1 | A11-56 |
| LC-06 | ISSUE, with a MATCH part; KNOWN DEFECT considered, not given | The shutdown routine stops the A11 managers and the reconciler before the order monitor and the feed, so first placements, exit fills and exit retries still run in the window while their follow-up workers are stopped; SR's queued tasks can run after `store.close()` | B20-TG3, T1 | A11-02 |
| LC-07 | ISSUE; occurrence UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given | The shutdown window's rate-limit route: between the shutdown event and the order monitor's stop, a protective placement that waits for a token is aborted with an exception OP treats as a protection failure, ending in the emergency exit and the hard kill | B20-TG3, T1 | A11-04, A11-79 |
| LC-08 | ISSUE, with a MATCH part; KNOWN DEFECT not considered: (a) fails (no mechanism) | The final handlers of the A11 escaping-exception routes write log records only; no log line raises an operator alert in-process, while one A12 comment says CRITICAL log lines are relayed | B20-TG4, T1 | A11-58 |
| LC-09 | ISSUE, latent; KNOWN DEFECT considered, not given | A12's CHECK9 cascade guard counts only MARKET 'EOD' rows, while A11's emergency exit stores its 'EOD' row as LIMIT whenever it has a positive LTP | B21-TG1, T1 | - |
| LC-10 | ISSUE, latent; KNOWN DEFECT considered, not given | The recovery adopt's TGT flag can be cleared by TRM's first attempt as "skipped_no_sl" before G5b places the SL, leaving the trade SL-only | B21-TG2, T1 | A11-59 |
| LC-11 | ISSUE, with a MATCH part; KNOWN DEFECT considered, not given | After A12's CHECK4 partial close the trade is left SL-only (no TGT flag), and exits that A12 places close no trade on the A11 side until CHECK1 marks it CLOSED_MANUAL | B21-TG2, T1 | A11-03, A11-64, A11-79 |
| LC-12 | ISSUE, latent, with a MATCH part; KNOWN DEFECT considered, not given | The A11 tick sources agree for a finite positive cache tick but differ for an unknown symbol, a NaN tick and an infinite one, and two Decimal rounding implementations coexist | B21-TG3, T1 | - |
| LC-13 | ISSUE, latent; runtime UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given | No A11 exit path tests for a non-finite price: the `> 0` tests drop a NaN but keep +inf, and +inf ends in an escaping InvalidOperation on the emergency exit or in a refused close on the exit-fill path | B21-TG3, T1 | - |
| LC-14 | ISSUE, with the unreached modules labelled; KNOWN DEFECT considered, not given | Order-status sets written as literals differ between A11 modules and from the stored vocabulary; on the reached path OP's resting-exit set differs from OP's own terminal set | B21-TG1, T1 | - |
| LC-15 | ISSUE, with a MATCH part; disagreement in production UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given | The A11 exit paths size and judge one position from five different quantity sources and two order-state sources, and no A11 path reconciles them | B21-TG4, T1 | A11-60 |
| LC-16 | ISSUE, latent; a conflict between sources that the code resolves one way; KNOWN DEFECT considered, not given | A DELIVERY trade closed through an OP exit leg is costed as MIS and released as INTRADAY, while the GTT close of the same kind of trade uses CNC and DELIVERY | B21-TG4, T1 | A11-61 |
| LC-25 | ISSUE; reach at the committed configuration NOT ESTABLISHED; KNOWN DEFECT considered, not given | The GTT close's compare-and-swap excludes EXITING, so a GTT fire on an EXITING delivery trade is treated as a duplicate: the gtt_state row is cleaned and nothing closes, costs or releases the trade on the A11 side | B21-TG1, T1 | A11-73 |

Source: raw/L09_issues.txt, table L09_ISSUES_AU7; section 25, row l09_issues.py.

## 12. The UNKNOWN / NOT ESTABLISHED items

### 12.1 The UNKNOWN / NOT ESTABLISHED records

14 records (unit: records; blocks whose result field opens UNKNOWN / NOT ESTABLISHED; l08_unknowns.py, equal to AUDIT 14.1 and to AFR line 1905): FP-16, RQ-51, SB-31, SB-32, SB-33, XF-37, XF-38, GT-26 to GT-31 and SH-29. None is an issue and none has a treatment (AFR cell 14: "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)"; section 18).

| Record | Part | Result, as headed in the AUDIT | Subject (the heading) | AFR status (cell 15) | OIR entries naming the record (summary table) | AUDIT line |
|---|---|---|---|---|---|---|
| FP-16 | AU1 | UNKNOWN / NOT ESTABLISHED | After a restart an entry that fills reaches OP and gets no first protection from P1's code: ENTRY rows are re-tracked by the monitor but not rebuilt in the fill map | UNKNOWN / NOT ESTABLISHED (no treatment) | A11-57, A11-74 | 2172 |
| RQ-51 | AU2 | UNKNOWN / NOT ESTABLISHED, with a MATCH part | The FIX-061 classifier's "error code 16418" test reads kite_status_code, which A04 records as the HTTP status; only the message-text test is shown to work | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 3992 |
| SB-31 | AU3 | UNKNOWN / NOT ESTABLISHED | The broker's answer to the smart-target trail: whether a "regular" trigger change to the cover order's entry id moves its stop, the stop's own id, the refusal texts, a trigger beyond the last price and two close modifies | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 5503 |
| SB-32 | AU3 | UNKNOWN / NOT ESTABLISHED | BEM and SBM at run time: no run-time behaviour of either class is established, including the broker's answer to BEM's non-positive limit and to SBM's emergency LIMIT | UNKNOWN / NOT ESTABLISHED (no treatment) | A11-30, A11-71 | 5534 |
| SB-33 | AU3 | UNKNOWN / NOT ESTABLISHED; R-07 stays UNKNOWN | Production state and data shapes: `smart_tgt_state` rows and configuration values in production, NaN or infinite ticks, 0.0 quotes, and more than one CO ENTRY or accepted SL row for a trade | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 5559 |
| XF-37 | AU4 | UNKNOWN / NOT ESTABLISHED | Exit-leg events and fill reports in production (A11-U-16) | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 7452 |
| XF-38 | AU4 | UNKNOWN / NOT ESTABLISHED | Runtime facts of the structure-exit and exit-fill paths that static reading cannot establish (P4-S185 items other than A11-U-16's) | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 7480 |
| GT-26 | AU5 | UNKNOWN / NOT ESTABLISHED | The placer's hot cache keeps the entry of a trade closed by any route other than the monitor's GTT exit | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 9051 |
| GT-27 | AU5 | UNKNOWN / NOT ESTABLISHED, kept | L1-016 (A03 H-05): whether more than one ACTIVE gtt_state row can exist for an open trade | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 9075 |
| GT-28 | AU5 | UNKNOWN / NOT ESTABLISHED, kept; mapped only | L1-032 (A03 U-28) and the A19 boundary: what scripts/t2_cnc_gtt_realtest.py constructs and calls in A11 code | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 9104 |
| GT-29 | AU5 | UNKNOWN / NOT ESTABLISHED, kept | L1-039 (A04 RD-08): the order of the broker's trades list, on which the GTT close's exit price rests | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 9131 |
| GT-30 | AU5 | UNKNOWN / NOT ESTABLISHED, kept | L1-041 (A04 RD-16): holdings rows with a negative total, a non-CNC product or a repeated symbol, as the GTT monitor uses them | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 9151 |
| GT-31 | AU5 | UNKNOWN / NOT ESTABLISHED, kept | L1-055 (A04 CG-15): the GTT close's exit-price source and estimated charges | UNKNOWN / NOT ESTABLISHED (no treatment) | - | 9173 |
| SH-29 | AU6 | UNKNOWN / NOT ESTABLISHED | The shadow tracker and slippage recorder at run time: production values, ticks, open innings, process span and stop, payloads and failures | UNKNOWN / NOT ESTABLISHED (no treatment) | A11-50, A11-51, A11-52 | 10138 |

Source: raw/L08_unknowns.txt, table L08_UNKNOWN_RECORDS; section 25, row l08_unknowns.py.

### 12.2 The 18 UNKNOWN items (AUDIT 2.3)

The STUDY's A11-U-01 to A11-U-18 (section 8.1) were allocated as D-U-01 to D-U-18, each to one part (unit: 2.3 rows, one per item; AUDIT lines 411 to 428; l08_unknowns.py). The disposition cells are the parts' words, shortened where marked "(…)":

| Key | Part and place | STUDY item | Disposition or outcome, as the part states it (shortened where marked "(…)") | Record(s) | AUDIT line |
|---|---|---|---|---|---|
| D-U-01 | AU7, 11.2.2 | A11-U-01 | AU7: UNKNOWN / NOT ESTABLISHED (production configuration) | LC-18, LC-20, LC-21, SB-01 | 411 |
| D-U-02 | AU7, 11.2.2 | A11-U-02 | AU7: UNKNOWN / NOT ESTABLISHED (occurrence of any DELIVERY entry, LTP-validation error, exit retry, emergency exit or hard kill; rows at any start) | LC-16, LC-04 | 412 |
| D-U-03 | AU7, 11.2.2 | A11-U-03 | AU7: UNKNOWN / NOT ESTABLISHED (interleavings) | LC-02, LC-10 | 413 |
| D-U-04 | AU7, 11.2.2 | A11-U-04 | AU7: UNKNOWN / NOT ESTABLISHED (republished events; the broker's handling of repeated or crossing actions) | LC-24, LC-02 | 414 |
| D-U-05 | AU7, 11.2.2 | A11-U-05 | AU7: UNKNOWN / NOT ESTABLISHED (which handoffs occurred) | LC-09, LC-10, LC-11 | 415 |
| D-U-06 | AU7, 11.2.2 | A11-U-06 | AU7: UNKNOWN / NOT ESTABLISHED (disagreement for any trade) | LC-15, LC-03, LC-05 | 416 |
| D-U-07 | AU7, 11.2.2 | A11-U-07 | AU7: The synchronous A11 work on the order monitor's poll thread (exit-fill close, first placement with its broker calls; section 11.2.6 — Table 2) and the limiter's wait and abort (broker/rate_limiter.py L236-244); R-16 (…) | LC-07 | 417 |
| D-U-08 | AU7, 11.2.2 | A11-U-08 | AU7: UNKNOWN / NOT ESTABLISHED (whether a start-up stopped part-way, what a stop left, an entry fill in the window) | LC-03, LC-05, LC-06, RQ-27, LC-07, LC-04 | 418 |
| D-U-09 | AU7, 11.2.2 | A11-U-09 | AU7: UNKNOWN / NOT ESTABLISHED (occurrence; other payload shapes; whether logs were watched) | GT-25, LC-08, LC-07 | 419 |
| D-U-10 | AU7, 11.2.2 | A11-U-10 | AU7: UNKNOWN / NOT ESTABLISHED (whether such a value reached an A11 path) | LC-12, LC-13 | 420 |
| D-U-11 | AU7, 11.2.2 | A11-U-11 | AU7: UNKNOWN / NOT ESTABLISHED (whether the production database carried them) | LC-19, LC-01 | 421 |
| D-U-12 | AU3, 7.2.2 | A11-U-12 | AU3: UNKNOWN / NOT ESTABLISHED (SB-31): no broker evidence is among the inputs or in the code read | SB-05, SB-06, SB-08, SB-31, SB-11, SB-09 | 422 |
| D-U-13 | AU3, 7.2.2 | A11-U-13 | AU3: UNKNOWN / NOT ESTABLISHED (SB-32) | SB-32, SB-03, SB-04, SB-22, SB-29 | 423 |
| D-U-14 | AU7, 11.2.2 | A11-U-14 | AU7: The adapter methods A11 calls exist on the passed adapter (LC-22); the A11 code does not read the broker's answer after `place_order` beyond the returned id (lead P1-S079; LC-03); part records for each answer: RQ-23 (…) | LC-22, LC-03, RQ-23, RQ-20, GT-09, XF-13, GT-29, GT-30 | 424 |
| D-U-15 | AU6, 10.2.2 | A11-U-15 | AU6: UNKNOWN / NOT ESTABLISHED (no new admissible evidence) | SH-29, SH-06, SH-09 | 425 |
| D-U-16 | AU4, 8.2.2 | A11-U-16 | AU4: UNKNOWN / NOT ESTABLISHED (no new admissible evidence; a HISTORICAL legacy count noted, IS-263) | XF-19, XF-20, XF-21, XF-22, XF-23, XF-37 | 426 |
| D-U-17 | AU7, 11.2.2 | A11-U-17 | AU7: The orders table's only key is `order_id` (core/schema.sql L315-316) with plain indexes on `trade_id`, `status` and `leg` (L370-377): no constraint limits a trade to one ENTRY or one accepted SL row; R-07 stays UNKN (…) | no A11 record ID in the part's row (outcome in the disposition cell) | 427 |
| D-U-18 | AU7, 11.2.2 | A11-U-18 | AU7: No test, script run or legacy runtime claim is used as evidence in this part; the legacy texts cited are HISTORICAL; L1-032 stays UNKNOWN (GT-28, AU5) | GT-28 | 428 |

Source: raw/L08_unknowns.txt, table L08_AUDIT_2_3; section 25, row l08_unknowns.py.

### 12.3 The part-level H34 lists (AUDIT 2.3)

AUDIT 2.3's table of where each part lists its UNKNOWN items and H34 statements, as committed (AUDIT lines 432 to 440, unchanged). Its AU1 and AU3 cells (AUDIT lines 434 and 436) are two of the five cells of section 23.1 (N1 and N2): this record copies them as committed and does not count those subsections again.

| Part | Place of the part's UNKNOWN items and H34 list | Table rows in that subsection |
|---|---|---|
| AU1 | 5.2.2 UNKNOWN items allocated to AU1 and the part-level H34 list | 15 |
| AU2 | 6.2.2 UNKNOWN items allocated (none) and the part-level H34 list (STUDY section 17 map) | 12 |
| AU3 | 7.2.2 UNKNOWN items allocated to AU3 and the part-level H34 list | 2 |
| AU4 | 8.2.2 UNKNOWN items allocated to AU4, and the part-level H34 list (STUDY section 17 map) | 15 |
| AU5 | 9.2.2 UNKNOWN items allocated to AU5, and the part-level H34 list | 13 |
| AU6 | 10.2.2 UNKNOWN items (1 of 1) and the part-level H34 list (P6-S137 (a) to (m)) | 15 |
| AU7 | 11.2.2 UNKNOWN items allocated to AU7 (slice section D) and the part-level H34 list | 16 |

Source: raw/L08_unknowns.txt, table L08_AUDIT_2_3_PARTS; section 25, row l08_unknowns.py.

The runtime limit behind all of these is the same (AUDIT 1.9, line 75; section 1.2); the items are carried forward in section 21.

## 13. Intent-source conflicts

The intent-sources file (evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md) holds every intent source in full (IS-001 to IS-587; IS-505 to IS-587 added at Revision 1, M-03), the conflicts between sources (IC numbers) and Rama's recorded intent (RS numbers; section 17); AUDIT section 3 summarises it (AUDIT lines 984 to 1043). Its section 3 has one row per record of the assembled AUDIT whose text states a conflict between sources, "Side by side; none chosen here" (intent-sources file line 704): 32 rows, IC-001 to IC-032 (unit: rows; l10_ic_rs.py; AUDIT line 1039 and 14.4, line 12797), IC-031 and IC-032 added at Claude's independent check (CC-025). By the result of the record named (unit: rows): ISSUE 26, MATCH 6. The record gives the AUDIT's treatment: "MATCH with a recorded conflict" only where a later-dated source, or a source that names the earlier one, replaces the conflicting source; otherwise the conflict is the basis of an ISSUE or stays recorded unresolved (AUDIT 1.6). The quoted cells are excerpts of the records (the file records a limit of the excerpts at CC-025, line 741), shortened here where marked "(…)":

| IC | Record (part) | Result of the record | What conflicts (quoted from the record; shortened where marked "(…)") | IS numbers | Line of the intent-sources file |
|---|---|---|---|---|---|
| IC-001 | FP-06 (AU1) | ISSUE | ill is reserved for DB/broker drift scenarios"; OP L3045-3046 ("Symmetric to the place() flow above") points to that flow; these are entry-side and older than the exit-side texts, a further (stale, entry-side) conflicting source, not a repl (…) | IS-025, IS-036, IS-051, IS-064, IS-417, IS-424 | 708 |
| IC-002 | FP-18 (AU1) | ISSUE | The sources conflict (A10 AS-01). | IS-046, IS-056 | 709 |
| IC-003 | FP-19 (AU1) | ISSUE | acement raised; position has no take-profit protection", hard kill, return. - **Issue category:** Consistency across components (two protocols, two treatments of a missing target); Intended against actual (conflicting sources). | IS-001, IS-024, IS-026, IS-030, IS-036, IS-059, IS-069, IS-415 | 710 |
| IC-004 | FP-40 (AU1) | ISSUE | Basis: a conflict between sources that the code resolves one way on the exit legs: the later-dated texts (FIX-068, 16-May-2026 as A04-16 records it; the reconciler classifier and the T2 test, 03-Sep-2026) treat a placement timeout as an un | IS-023, IS-029, IS-060, IS-418, IS-419, IS-421 | 711 |
| IC-005 | FP-20 (AU1) | MATCH | OP L2961-2975 → `_persist_sl_only_protected` (SL row OP L2585-2600, flag L2619-2620, fill map and track L2631-2652); no kill on this success route / P1-S039, P1-S080, P1-S082, P1-S084 to P1-S090 / MATCH with a recorded conflict (the raise t (…) | IS-021, IS-022, IS-023, IS-024, IS-025, IS-026, IS-053, IS-058 | 712 |
| IC-006 | RQ-01 (AU2) | ISSUE | (added at check: AU2 check A, RQ-01 (2), (3); RESOLUTION 6 (AU2)) - Result and classification: ISSUE, as a conflict between sources that the code resolves one way (KS L514-515 and L565 against the literal TRM L29, L272 and SYSTEM_MAP L1872- (…) | IS-073, IS-079, IS-110, IS-127, IS-426 | 713 |
| IC-007 | RQ-05 (AU2) | ISSUE | The sources conflict ("NEVER" and "single chokepoint" against "fails open"); the code resolves the conflict in favour of placing as-is. - Result and classification: ISSUE (latent), with MATCH parts (the gate with a band; the for | IS-002, IS-088, IS-102, IS-110 | 714 |
| IC-008 | RQ-12 (AU2) | ISSUE | The behaviour is what the later-dated OP-NS5 and Decision 7 state (MATCH with a recorded conflict); the two soft_kill texts are stale. | IS-001, IS-083, IS-084, IS-113 | 715 |
| IC-009 | RQ-15 (AU2) | ISSUE | nd flow: A11, emergency exit (STUDY 4.4, 4.6, 4.8): OP._cancel_trade_resting_exits (FH-28), its call at OP L3856 (FH-17) and FH-35's _TERMINAL_ORDER_STATUSES. - Issue category: consistency across components; conflicting sources (examined: i (…) | IS-082, IS-092, IS-096 | 716 |
| IC-010 | RQ-21 (AU2) | ISSUE | The sources conflict (OP L403-404 against the FIX-165h choice); the taxonomy offers no emergency value. | IS-095, IS-432 | 717 |
| IC-011 | SB-03 (AU3) | ISSUE | #### SB-03 — BreakevenManager: never constructed (MATCH with a recorded conflict), and its registration gate cannot open even if wired (ISSUE with a MATCH part) - Area and flow: BEM's reachability (STUDY 5.1, 5.3): OP FH-05 branch 1 (OP L21 (…) | IS-158, IS-159, IS-161, IS-168, IS-169, IS-446, IS-448, IS-449 | 718 |
| IC-012 | SB-19 (AU3) | ISSUE | d states that per-strategy overrides are "intentionally NOT supported": a source that names the earlier per-strategy design (module_32 ST3; S3) and replaces it, so for the two values the result is MATCH with a recorded conflict (MATCH part; (…) | IS-155, IS-174 | 719 |
| IC-013 | SB-27 (AU3) | ISSUE | #### SB-27 — SBM's emergency exit: the alert says "fired" and "MISSING" at ERROR before anything is placed (docstring: CRITICAL); the marketable LIMIT matches the later FIX-181 text (MATCH with a recorded conflict); the MARKET fallback is u (…) | IS-163, IS-165, IS-166, IS-167 | 720 |
| IC-014 | SB-02 (AU3) | MATCH | #### SB-02 — STM receives no trade on the committed wiring: OP's CO_PLUS_TGT gate is never met and no restart route adds one (MATCH with a recorded conflict) (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2; the block moved from (…) | IS-137, IS-141, IS-168, IS-170, IS-171, IS-173, IS-174, IS-182 | 721 |
| IC-015 | SB-46 (AU3) | MATCH | #### SB-46 — No committed path subscribes an open position's token, so STM and BEM would receive no candle for it (MATCH with a recorded conflict; the alternative reading is ISSUE) (added at check: AU3 check C, proposed SB-46; RESOLUTION 4) (…) | IS-446, IS-450, IS-458 | 722 |
| IC-016 | XF-09 (AU4) | ISSUE | 9, P4-S140, P4-S191 (SQ-1, allocation note carried unchanged). The comment at SEM L460-461 is not borne out within one process. - Result and classification: ISSUE (intended against actual against IS-203; the sources conflict, and the code f (…) | IS-203, IS-220 | 723 |
| IC-017 | GT-33 (AU5) | MATCH | Committed (FACT about the file): SYS L142 false, L149 BOTH, L155 true; production UNKNOWN / NOT ESTABLISHED / lead: P5-S003, P5-S010, P5-S102; P5 CHECK A's correction of AP-01 / MATCH with a recorded conflict, on the "names the earlier" lim (…) | IS-007, IS-016, IS-265, IS-272, IS-273, IS-274, IS-275, IS-310 | 724 |
| IC-018 | SH-01 (AU6) | ISSUE | enforces either (ISSUE, latent) - Area and flow: STUDY 8.3 and 8.8; shadow tracker, cascade cap; configuration `shadow_tracker.max_innings`. - Issue category (and categories examined): intended against actual (sources conflict and the code (…) | IS-326, IS-329, IS-330, IS-349, IS-363, IS-480, IS-495 | 725 |
| IC-019 | SH-02 (AU6) | ISSUE | e spec and the schema and never written (ISSUE, latent, minor) - Area and flow: STUDY 8.3 and 8.6; innings states; the `exit_reason` column. - Issue category (and categories examined): intended against actual (sources conflict; the code res (…) | IS-328, IS-350 | 726 |
| IC-020 | SH-04 (AU6) | ISSUE | Remove from _active_innings") and the code's own comment ST L555 "Update DB + remove from active under lock." The sources conflict on whether a DB write may run under the lock. | IS-331, IS-332, IS-354 | 727 |
| IC-021 | SH-09 (AU6) | ISSUE | The detection and the fill price use different sides of the book. - Result and classification: ISSUE with MATCH part: a conflict between sources that the code resolves one way (the common brief section 5), the LTP close of spec SH5 (spec L1 (…) | IS-481 | 728 |
| IC-022 | SH-11 (AU6) | ISSUE | Conflicting sources on the case of no strategy (amended at SH-45 to SH-47): IS-352 (spec L268-269, SH15 test list: "PositionClosed for closed trade with no strategy found -> logs ERROR, no inning created") against ST L18-22 (SH2 | IS-352 | 729 |
| IC-023 | SH-14 (AU6) | ISSUE | The sources conflict on the stored form only where the naive value is written. - Actual code path: orders/shadow_tracker.py L358-361 (inning 1's `entry_ts` and `exit_ts` naive, from `_parse_ts` or `self._now().replace(tzinfo=None) | IS-347, IS-357 | 730 |
| IC-024 | SH-15 (AU6) | ISSUE | s do not test it, so the test does not show a later intent that replaced it. - Result and classification: ISSUE (alert content differs from IS-352 and IS-359's stated content; severity level matches IS-326): a conflict between sources that (…) | IS-326, IS-352, IS-359, IS-482 | 731 |
| IC-025 | SH-16 (AU6) | ISSUE | The sources conflict: the recorder's best-effort design against the project-wide rule. - Actual code path: orders/slippage_recorder.py L283-284 (`except Exception: pass` around both enrichment reads); L173-174 (`except Exception: | IS-341, IS-342, IS-348, IS-368 | 732 |
| IC-026 | SH-46 (AU6) | MATCH | corrected), P6-S095 / MATCH for the parts named: inning 1's fields, persistence, alert and the four cascade conditions follow SH3, SH8's "no new innings after EOD" and BL-13; the cascade part is "MATCH with a recorded conflict": the earlier (…) | IS-488 | 733 |
| IC-027 | SH-47 (AU6) | MATCH | urs (L401-406, L604-609); one key per trade fits a chain in which each inning is popped (L580) before the next starts (L632-638) (INTERPRETATION) / lead: P6-S053 (as corrected), P6-S054, P6-S055 / MATCH with a recorded conflict: SH4 is wher (…) | IS-488 | 734 |
| IC-028 | LC-05 (AU7) | ISSUE | Result and classification:** ISSUE, on (i) a weakness the code itself demonstrates (OP's own ENTRY fill is discarded with no log at any level, under a comment, OP L1779, that describes another case) and (ii) a conflict between sources that (…) | IS-380, IS-381, IS-382, IS-500, IS-501 | 735 |
| IC-029 | LC-08 (AU7) | ISSUE | S091 rows 1, 3, 5, 6, 7 and 9 across AU2, AU4, AU5 and AU6, and the logging set-up (core/logger.py, outside A11; A14 owns alerting). - **Issue category (and categories examined):** intended against actual (a conflict between sources that th (…) | IS-385 | 736 |
| IC-030 | LC-16 (AU7) | ISSUE | #### LC-16 — A DELIVERY trade closed through an OP exit leg is costed as MIS and released as INTRADAY, while the GTT close of the same kind of trade uses CNC and DELIVERY (ISSUE, latent; a conflict between sources that the code resolves one (…) | IS-004, IS-399, IS-400 | 737 |
| IC-031 | SB-18 (AU3) | ISSUE | Two docstrings in one file conflict; the later-numbered FIX-044 text and its test match the code, but neither names and replaces the other. (added at Claude's independent check, CC-025) | IS-142, IS-143 | 738 |
| IC-032 | SH-59 (AU6) | ISSUE | The sources state both the grain and the trigger; for a partial fill that never reaches COMPLETE they conflict, because the trigger never fires (core/events.py L113-116: "Emitted when an entry order fills partially (qty_filled > 0) then get (…) | IS-042, IS-568 (the two passages the conflict quotes; added at Revision 1, M-03; before: «none: the record cites its sources by file:lines without IS numbers (1.4, CF-5)») | 739 |

Source: raw/L10_ic_rs.txt, table L10_IC; section 25, row l10_ic_rs.py.

No conflict is resolved, and no source is chosen, by this record.

## 14. The STUDY's and the AUDIT's questions and their Open Issues Register entries

- The STUDY's items OPEN FOR RAMA (STUDY 19.1; AUDIT 12.1, which quotes them unchanged) were asked as five sub-questions in batch B00, and the AUDIT's draft questions about intent (sections 5.8 to 11.8, each headed "Draft questions about intent for Rama (NOT asked)" in the AUDIT) and its five contested KNOWN DEFECT readings were asked in the themed batches B01 to B21 (OIR line 6576). Each became one Open Issues Register entry, A11-01 to A11-61.
- Draft questions (unit: questions; a question split into lettered parts counts once per part; l11_questions.py): 51, by part AU1 9, AU2 6, AU3 9, AU4 5, AU5 7, AU6 7, AU7 8. Mapping rule: an OIR summary row names the question when its "AUDIT IDs" cell gives the question's section and label (section 25). Every one of the 51 maps to exactly one entry, and every entry that names a section n.8 maps to one question. Two rows of AUDIT 9.8 are pointers to the STUDY items, not questions (AUDIT lines 9445 and 9446: GT-03; GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47), and are not counted.

| Part (section) | Question, as labelled in the AUDIT | Record(s) named in its row | OIR entry | AUDIT line |
|---|---|---|---|---|
| AU1 (5.8) | Q-01a | FP-01, FP-02 | A11-06 | 2542 |
| AU1 (5.8) | Q-01b | FP-01, FP-02 | A11-07 | 2543 |
| AU1 (5.8) | Q-02 | FP-03, FP-04, FP-15 | A11-12 | 2544 |
| AU1 (5.8) | Q-03a | FP-06 | A11-08 | 2545 |
| AU1 (5.8) | Q-03b | FP-06, FP-07 | A11-09 | 2546 |
| AU1 (5.8) | Q-04 | FP-16 | A11-57 | 2547 |
| AU1 (5.8) | Q-05 | FP-19 | A11-10 | 2548 |
| AU1 (5.8) | Q-06 | FP-36 | A11-13 | 2549 |
| AU1 (5.8) | Q-07 | FP-40 | A11-11 | 2550 |
| AU2 (6.8) | D-01 | RQ-01 | A11-14 | 4143 |
| AU2 (6.8) | D-02 | RQ-02 | A11-15 | 4144 |
| AU2 (6.8) | D-03 | RQ-13 | A11-18 | 4145 |
| AU2 (6.8) | D-04 | RQ-16 | A11-20 | 4146 |
| AU2 (6.8) | D-05 | RQ-27 | A11-19 | 4147 |
| AU2 (6.8) | D-06 | RQ-21 | A11-21 | 4148 |
| AU3 (7.8) | Q1 | SB-01 | A11-22 | 5926 |
| AU3 (7.8) | Q2a | SB-02 | A11-23 | 5929 |
| AU3 (7.8) | Q2b | SB-02 | A11-24 | 5929 |
| AU3 (7.8) | Q3a | SB-03, SB-04, SB-32 | A11-29 | 5930 |
| AU3 (7.8) | Q3b | SB-03, SB-04, SB-32 | A11-30 | 5930 |
| AU3 (7.8) | Q4 | SB-05, SB-06 | A11-25 | 5931 |
| AU3 (7.8) | Q5 | SB-19 | A11-26 | 5934 |
| AU3 (7.8) | Q6a | SB-46 | A11-27 | 5935 |
| AU3 (7.8) | Q6b | SB-46 | A11-28 | 5935 |
| AU4 (8.8) | 1 | XF-09 | A11-31 | 7756 |
| AU4 (8.8) | 2 | XF-16 | A11-32 | 7757 |
| AU4 (8.8) | 3a | XF-03 | A11-33 | 7758 |
| AU4 (8.8) | 3b | XF-03 | A11-34 | 7759 |
| AU4 (8.8) | 3c | XF-03 | A11-35 | 7760 |
| AU5 (9.8) | Q-1 | GT-01 | A11-37 | 9438 |
| AU5 (9.8) | Q-2 | GT-02 | A11-38 | 9439 |
| AU5 (9.8) | Q-3 | GT-04 | A11-39 | 9440 |
| AU5 (9.8) | Q-4 | GT-10 | A11-40 | 9441 |
| AU5 (9.8) | Q-5 | GT-13 | A11-41 | 9442 |
| AU5 (9.8) | Q-6 | GT-18 | A11-42 | 9443 |
| AU5 (9.8) | Q-7 | GT-20 | A11-43 | 9444 |
| AU6 (10.8) | 1 | SH-01 | A11-46 | 10399 |
| AU6 (10.8) | 2 | SH-06 | A11-47 | 10400 |
| AU6 (10.8) | 3 | SH-05 | A11-48 | 10401 |
| AU6 (10.8) | 4 | SH-22 | A11-49 | 10402 |
| AU6 (10.8) | 5a | SH-29 | A11-50 | 10404 |
| AU6 (10.8) | 5b | SH-29 | A11-51 | 10405 |
| AU6 (10.8) | 5c | SH-29 | A11-52 | 10406 |
| AU7 (11.8) | Q-01 | LC-01 | A11-53 | 11751 |
| AU7 (11.8) | Q-02 | LC-02 | A11-54 | 11752 |
| AU7 (11.8) | Q-03 | LC-03 | A11-55 | 11753 |
| AU7 (11.8) | Q-04 | LC-05 | A11-56 | 11754 |
| AU7 (11.8) | Q-05 | LC-08 | A11-58 | 11755 |
| AU7 (11.8) | Q-06 | LC-10 | A11-59 | 11756 |
| AU7 (11.8) | Q-07 | LC-15 | A11-60 | 11757 |
| AU7 (11.8) | Q-08 | LC-16 | A11-61 | 11758 |

Source: raw/L11_questions.txt, table L11_QUESTIONS; section 25, row l11_questions.py.

- The STUDY items and the contested readings (unit: OIR summary rows; l11_questions.py), 10:

| Item | As the OIR summary row names it | OIR entry |
|---|---|---|
| P7-S129 | STUDY item P7-S129 (routing question; batch-B00 item 1) | A11-01 |
| P7-S130 | STUDY item P7-S130 (routing question; batch-B00 item 2) | A11-02 |
| P7-S132 SQ1 | STUDY item P7-S132 SQ1 (routing question; batch-B00 item 3) | A11-03 |
| P7-S132 SQ2 | STUDY item P7-S132 SQ2 (routing question; batch-B00 item 4) | A11-04 |
| P7-S132 SQ3 | STUDY item P7-S132 SQ3 (routing question; batch-B00 item 5) | A11-05 |
| R-1 | AUDIT contested KNOWN DEFECT reading R-1 (section 6.6.2; batch B03) | A11-16 |
| R-2 | AUDIT contested KNOWN DEFECT reading R-2 (section 6.6.2; batch B03) | A11-17 |
| R-3 | AUDIT contested KNOWN DEFECT reading R-3 (section 8.6; batch B11) | A11-36 |
| R-4 | AUDIT contested KNOWN DEFECT reading R-4 (section 9.6; batch B15) | A11-44 |
| R-5 | AUDIT contested KNOWN DEFECT reading R-5 (section 9.6; batch B15) | A11-45 |

Source: raw/L11_questions.txt, table L11_OTHER; section 25, row l11_questions.py.

Every one of these entries was answered OPEN by Rama (sections 16 and 19); the status of each, as recorded, is in section 19.

## 15. Cross-topic handoffs

The rule, as the AUDIT states it (section 4, AUDIT line 1066; section 4.3, AUDIT line 1327): "Every inherited item and every register entry keeps its original topic, ID, owner, classification, status and treatment; the AUDIT records A11's side only (D-52; section 1.3: never change, reclassify, answer or close another topic's record or Open Issues Register entry)." This record keeps the same rule. Nothing below changes, reclassifies, answers or closes an item or entry of an earlier topic. Each row names the item by its existing ID, as the AUDIT writes it, and gives A11's side in short: the A11 records that the part's row names, each with its result as the record states it (lib.record_result, the method of section 9.1). The part's full disposition of each item is at the AUDIT line given in the row, and again by part in AUDIT 4.1 (AUDIT lines 1068 to 1290) and 4.2 (AUDIT lines 1291 to 1324).

### 15.1 The inherited items (AUDIT 2.4 and 4.1)

Counted by l12_handoffs.py from AUDIT 2.4 (AUDIT lines 442 to 615): 169 rows (unit: rows of AUDIT 2.4, one per inherited item or record, that is one per key of the manifest's section B), 169 distinct, B-001 to B-169 in order. By kind, as the manifest line gives it: L1 100; L2 9; M1 54; M2 6. The plan's figure (169 inherited items) is the same.

- "Ledger ID" and "Existing ID" are taken from the AUDIT's "Manifest line (shortened)" cell, as written: for kinds L1, L2 and M1 the existing ID is the topic and ID that the cell names after the part; for kind M2 it is the topic and ID of the M2 form. No ID was not parsed (0).
- The "A11's side" column gives each record's own result. It is not the outcome kind of the part's entry. AUDIT 14.3, row B (AUDIT line 12784), sorts the part entries for these keys by outcome kind, by its own order rule (AUDIT line 12779). This record does not recount row B.

| Key | Kind | Ledger ID | Existing ID (topic and ID, as written) | Part and place | Also | A11's side: record(s) named, with result | AUDIT line |
|---|---|---|---|---|---|---|---|
| B-001 | L1 | L1-001 | A01 C11 | AU2, 6.2.3 | - | RQ-02 ISSUE, RQ-01 ISSUE | 446 |
| B-002 | L1 | L1-002 | A01 C14 | AU7, 11.2.3 | - | LC-04 ISSUE | 447 |
| B-003 | L1 | L1-003 | A01 C15 | AU7, 11.2.3 | - | LC-04 ISSUE, SB-13 ISSUE | 448 |
| B-004 | L1 | L1-004 | A01 C36a | AU3, 7.2.3 | - | SB-01 ISSUE, SB-02 MATCH | 449 |
| B-005 | L1 | L1-005 | A01 C37 | AU3, 7.2.3 | - | SB-07 ISSUE | 450 |
| B-006 | L1 | L1-006 | A01 B-36 | AU2, 6.2.3 | - | RQ-43 MATCH | 451 |
| B-007 | L1 | L1-007 | A01 M-28 | AU4, 8.2.3 | - | XF-53 MATCH | 452 |
| B-008 | L1 | L1-008 | A01 M-31 | AU4, 8.2.3 | - | XF-33 ISSUE, XF-57 MATCH | 453 |
| B-009 | L1 | L1-009 | A01 M-44 | AU3, 7.2.3 | - | SB-42 MATCH, SB-04 ISSUE | 454 |
| B-010 | L1 | L1-010 | A02 T-14 | AU3, 7.2.3; AU6, 10.2.3 | AU6 | SB-19 ISSUE, SB-03 ISSUE, SB-24 ISSUE, SH-11 ISSUE | 455 |
| B-011 | L1 | L1-011 | A02 K-07 | AU4, 8.2.3; AU2, 6.2.3 | AU2 | XF-07 ISSUE, XF-47 MATCH, RQ-41 MATCH | 456 |
| B-012 | L1 | L1-012 | A02 K-12 | AU7, 11.2.3 | - | SB-40 MATCH, XF-15 ISSUE, LC-20 MATCH | 457 |
| B-013 | L1 | L1-013 | A02 K-21 | AU7, 11.2.3 | - | LC-21 MATCH | 458 |
| B-014 | L1 | L1-014 | A02 K-22 | AU4, 8.2.3 | - | XF-15 ISSUE | 459 |
| B-015 | L1 | L1-015 | A02 K-28 | AU3, 7.2.3 | - | SB-01 ISSUE | 460 |
| B-016 | L1 | L1-016 | A03 H-05 | AU5, 9.2.3 | - | GT-27 UNKNOWN / NOT ESTABLISHED, GT-06 ISSUE, GT-23 ISSUE, GT-24 ISSUE | 461 |
| B-017 | L1 | L1-017 | A03 H-10 | AU6, 10.2.3 | - | SH-01 ISSUE, SH-02 ISSUE, SH-06 ISSUE, SH-12 ISSUE, SH-30 MATCH | 462 |
| B-018 | L1 | L1-018 | A03 H-17 | AU6, 10.2.3 | - | SH-25 ISSUE | 463 |
| B-019 | L1 | L1-019 | A03 P-01 | AU6, 10.2.3 | - | SH-34 MATCH, SH-31 MATCH | 464 |
| B-020 | L1 | L1-020 | A03 P-05 | AU2, 6.2.3 | - | RQ-04 ISSUE | 465 |
| B-021 | L1 | L1-021 | A03 Q-04 | AU6, 10.2.3 | - | SH-16 ISSUE | 466 |
| B-022 | L1 | L1-022 | A03 Q-06 | AU5, 9.2.3 | - | GT-16 ISSUE, GT-17 ISSUE | 467 |
| B-023 | L1 | L1-023 | A03 Q-07 | AU5, 9.2.3 | - | GT-18 ISSUE | 468 |
| B-024 | L1 | L1-024 | A03 Q-08 | AU5, 9.2.3 | - | GT-20 ISSUE | 469 |
| B-025 | L1 | L1-025 | A03 Q-09 | AU5, 9.2.3; AU3, 7.2.3; AU6, 10.2.3 | AU3,AU6 | GT-22 ISSUE, GT-05 ISSUE, SB-15 ISSUE, SB-28 ISSUE, SH-03 ISSUE | 470 |
| B-026 | L1 | L1-026 | A03 Q-12 | AU3, 7.2.3 | - | SB-14 ISSUE, SB-13 ISSUE | 471 |
| B-027 | L1 | L1-027 | A03 Q-25 | AU6, 10.2.3 | - | SH-08 ISSUE, SH-29 UNKNOWN / NOT ESTABLISHED | 472 |
| B-028 | L1 | L1-028 | A03 R-02 | AU4, 8.2.3; AU7, 11.2.3 | AU7 | XF-03 ISSUE, XF-50 MATCH, LC-01 ISSUE, LC-19 MATCH | 473 |
| B-029 | L1 | L1-029 | A03 R-03 | AU4, 8.2.3 | - | XF-04 ISSUE, XF-22 ISSUE, XF-29 ISSUE | 474 |
| B-030 | L1 | L1-030 | A03 R-34 | AU3, 7.2.3 | - | SB-41 MATCH | 475 |
| B-031 | L1 | L1-031 | A03 U-06 | AU3, 7.2.3 | - | SB-15 ISSUE, SB-13 ISSUE | 476 |
| B-032 | L1 | L1-032 | A03 U-28 | AU5, 9.2.3 | - | GT-28 UNKNOWN / NOT ESTABLISHED | 477 |
| B-033 | L1 | L1-033 | A04 OA-12 | AU4, 8.2.3 | - | XF-45 MATCH, XF-13 ISSUE | 478 |
| B-034 | L1 | L1-034 | A04 OA-17 | AU5, 9.2.3 | - | GT-04 ISSUE, GT-09 ISSUE | 479 |
| B-035 | L1 | L1-035 | A04 OA-22 | AU3, 7.2.3 | - | SB-11 ISSUE, SB-31 UNKNOWN / NOT ESTABLISHED | 480 |
| B-036 | L1 | L1-036 | A04 OA-24 | AU5, 9.2.3 | - | GT-38 MATCH, GT-04 ISSUE, GT-23 ISSUE, GT-43 MATCH | 481 |
| B-037 | L1 | L1-037 | A04 OA-25 | AU5, 9.2.3 | - | GT-46 MATCH, GT-35 MATCH, GT-01 ISSUE | 482 |
| B-038 | L1 | L1-038 | A04 RD-01 | AU6, 10.2.3 | - | SH-17 ISSUE, SH-41 MATCH | 483 |
| B-039 | L1 | L1-039 | A04 RD-08 | AU5, 9.2.3 | - | GT-29 UNKNOWN / NOT ESTABLISHED, GT-14 ISSUE | 484 |
| B-040 | L1 | L1-040 | A04 RD-12 | AU3, 7.2.3; AU5, 9.2.3 | AU5 | SB-12 ISSUE, GT-49 MATCH | 485 |
| B-041 | L1 | L1-041 | A04 RD-16 | AU5, 9.2.3 | - | GT-30 UNKNOWN / NOT ESTABLISHED, GT-10 ISSUE | 486 |
| B-042 | L1 | L1-042 | A04 RD-22 | AU5, 9.2.3 | - | GT-10 ISSUE | 487 |
| B-043 | L1 | L1-043 | A04 CS-01 | AU4, 8.2.3 | - | XF-04 ISSUE | 488 |
| B-044 | L1 | L1-044 | A04 CS-04 | AU3, 7.2.3 | - | SB-09 ISSUE, SB-25 ISSUE | 489 |
| B-045 | L1 | L1-045 | A04 CS-10 | AU4, 8.2.3; AU2, 6.2.3 | AU2 | XF-07 ISSUE, XF-46 MATCH, XF-59 MATCH, RQ-41 MATCH, RQ-26 ISSUE | 490 |
| B-046 | L1 | L1-046 | A04 CS-12 | AU5, 9.2.3 | - | GT-12 ISSUE, GT-25 ISSUE, GT-23 ISSUE | 491 |
| B-047 | L1 | L1-047 | A04 RL-04 | AU3, 7.2.3 | - | SB-10 ISSUE | 492 |
| B-048 | L1 | L1-048 | A04 MO-05 | AU6, 10.2.3; AU4, 8.2.3 | AU4 | SH-21 ISSUE, XF-23 ISSUE | 493 |
| B-049 | L1 | L1-049 | A04 MO-16 | AU4, 8.2.3 | - | XF-20 MATCH | 494 |
| B-050 | L1 | L1-050 | A04 PR-01 | AU5, 9.2.3 | - | GT-38 MATCH, GT-42 MATCH | 495 |
| B-051 | L1 | L1-051 | A04 PR-13 | AU5, 9.2.3 | - | GT-10 ISSUE | 496 |
| B-052 | L1 | L1-052 | A04 CG-06 | AU5, 9.2.3; AU4, 8.2.3 | AU4 | GT-42 MATCH, GT-14 ISSUE, XF-53 MATCH | 497 |
| B-053 | L1 | L1-053 | A04 CG-11 | AU3, 7.2.3 | - | SB-18 ISSUE | 498 |
| B-054 | L1 | L1-054 | A04 CG-12 | AU7, 11.2.3 | - | LC-12 ISSUE | 499 |
| B-055 | L1 | L1-055 | A04 CG-15 | AU5, 9.2.3 | - | GT-31 UNKNOWN / NOT ESTABLISHED, GT-14 ISSUE | 500 |
| B-056 | L1 | L1-056 | A04 CG-26 | AU6, 10.2.3 | - | SH-35 MATCH | 501 |
| B-057 | L1 | L1-057 | A05 LF-12 | AU6, 10.2.3 | - | SH-09 ISSUE, SH-45 MATCH | 502 |
| B-058 | L1 | L1-058 | A05 CA-01 | AU3, 7.2.3 | - | SB-20 ISSUE | 503 |
| B-059 | L1 | L1-059 | A05 CA-05 | AU3, 7.2.3; AU4, 8.2.3 | AU4 | SB-07 ISSUE, XF-16 ISSUE | 504 |
| B-060 | L1 | L1-060 | A05 CA-11 | AU3, 7.2.3 | - | SB-07 ISSUE | 505 |
| B-061 | L1 | L1-061 | A05 HA-16 | AU4, 8.2.3 | - | XF-43 MATCH | 506 |
| B-062 | L1 | L1-062 | A05 IN-03 | AU3, 7.2.3 | - | SB-18 ISSUE | 507 |
| B-063 | L1 | L1-063 | A05 FB-01 | AU7, 11.2.3 | - | LC-23 MATCH | 508 |
| B-064 | L1 | L1-064 | A05 FB-02 | AU7, 11.2.3 | - | LC-23 MATCH | 509 |
| B-065 | L1 | L1-065 | A05 FB-07 | AU7, 11.2.3 | - | LC-23 MATCH | 510 |
| B-066 | L1 | L1-066 | A05 FB-14 | AU7, 11.2.3 | - | LC-23 MATCH | 511 |
| B-067 | L1 | L1-067 | A05 XC-04 | AU7, 11.2.3 | - | LC-12 ISSUE | 512 |
| B-068 | L1 | L1-068 | A05 XC-06 | AU3, 7.2.3 | - | SB-04 ISSUE, SB-03 ISSUE | 513 |
| B-069 | L1 | L1-069 | A06 PQ-12 | AU6, 10.2.3 | - | SH-36 MATCH | 514 |
| B-070 | L1 | L1-070 | A06 PQ-13 | AU6, 10.2.3 | - | SH-37 MATCH | 515 |
| B-071 | L1 | L1-071 | A08 CZ-01 | AU4, 8.2.3 | - | XF-43 MATCH | 516 |
| B-072 | L1 | L1-072 | A08 CZ-12 | AU4, 8.2.3 | - | XF-43 MATCH | 517 |
| B-073 | L1 | L1-073 | A08 FC-05 | AU4, 8.2.3 | - | XF-43 MATCH, XF-17 ISSUE | 518 |
| B-074 | L1 | L1-074 | A08 FC-06 | AU4, 8.2.3 | - | XF-43 MATCH | 519 |
| B-075 | L1 | L1-075 | A08 FC-11 | AU4, 8.2.3 | - | XF-17 ISSUE | 520 |
| B-076 | L1 | L1-076 | A08 VO-11 | AU4, 8.2.3 | - | XF-15 ISSUE, XF-45 MATCH | 521 |
| B-077 | L1 | L1-077 | A08 RT-02 | AU4, 8.2.3 | - | XF-44 MATCH | 522 |
| B-078 | L1 | L1-078 | A08 XW-01 | AU4, 8.2.3 | - | XF-15 ISSUE | 523 |
| B-079 | L1 | L1-079 | A08 XW-02 | AU4, 8.2.3 | - | XF-02 ISSUE | 524 |
| B-080 | L1 | L1-080 | A08 XW-18 | AU4, 8.2.3 | - | XF-39 MATCH | 525 |
| B-081 | L1 | L1-081 | A08 XW-20 | AU4, 8.2.3 | - | XF-44 MATCH, XF-43 MATCH | 526 |
| B-082 | L1 | L1-082 | A09 PD-01 | AU6, 10.2.3 | - | SH-11 ISSUE, SH-13 ISSUE | 527 |
| B-083 | L1 | L1-083 | A09 PD-02 | AU3, 7.2.3 | - | SB-18 ISSUE | 528 |
| B-084 | L1 | L1-084 | A09 PD-05 | AU5, 9.2.3; AU2, 6.2.3 | AU2 | GT-01 ISSUE, GT-02 ISSUE, RQ-19 ISSUE, RQ-18 ISSUE | 529 |
| B-085 | L1 | L1-085 | A09 PD-14 | AU7, 11.2.3 | - | LC-13 ISSUE | 530 |
| B-086 | L1 | L1-086 | A09 PD-20 | AU4, 8.2.3 | - | XF-07 ISSUE, XF-47 MATCH | 531 |
| B-087 | L1 | L1-087 | A09 PD-28 | AU3, 7.2.3 | - | SB-03 ISSUE, SB-04 ISSUE, SB-41 MATCH | 532 |
| B-088 | L1 | L1-088 | A09 PD-29 | AU5, 9.2.3 | - | GT-36 MATCH | 533 |
| B-089 | L1 | L1-089 | A09 FL-09 | AU5, 9.2.3; AU4, 8.2.3 | AU4 | GT-15 ISSUE, GT-16 ISSUE, GT-41 MATCH, XF-25 ISSUE, XF-49 MATCH | 534 |
| B-090 | L1 | L1-090 | A09 GA-02 | AU2, 6.2.3 | - | RQ-04 ISSUE, RQ-14 ISSUE | 535 |
| B-091 | L1 | L1-091 | A10 AS-01 | AU1, 5.2.3; AU3, 7.2.3 | AU3 | FP-18 ISSUE, FP-35 MATCH, FP-10 ISSUE, FP-09 ISSUE, FP-19 ISSUE, SB-02 MATCH, SB-05 ISSUE, SB-17 ISSUE | 536 |
| B-092 | L1 | L1-092 | A10 AS-09 | AU1, 5.2.3; AU4, 8.2.3 | AU4 | FP-34 MATCH, FP-09 ISSUE, XF-54 MATCH | 537 |
| B-093 | L1 | L1-093 | A10 AS-11 | AU1, 5.2.3 | - | FP-13 ISSUE, FP-18 ISSUE | 538 |
| B-094 | L1 | L1-094 | A10 AL-06 | AU3, 7.2.3 | - | SB-03 ISSUE, SB-02 MATCH, SB-17 ISSUE, SB-24 ISSUE | 539 |
| B-095 | L1 | L1-095 | A10 AL-08 | AU1, 5.2.3 | - | FP-15 ISSUE, FP-14 ISSUE, FP-01 ISSUE | 540 |
| B-096 | L1 | L1-096 | A10 AL-09 | AU2, 6.2.3 | - | RQ-12 ISSUE, RQ-38 MATCH | 541 |
| B-097 | L1 | L1-097 | A10 AL-15 | AU1, 5.2.3; AU2, 6.2.3 | AU2 | FP-36 ISSUE, FP-12 ISSUE, RQ-01 ISSUE, RQ-13 ISSUE | 542 |
| B-098 | L1 | L1-098 | A10 AL-18 | AU1, 5.2.3 | - | FP-21 MATCH, FP-05 ISSUE, FP-09 ISSUE, FP-14 ISSUE | 543 |
| B-099 | L1 | L1-099 | A10 AL-20 | AU1, 5.2.3; AU2, 6.2.3 | AU2 | FP-27 MATCH, RQ-05 ISSUE, RQ-26 ISSUE | 544 |
| B-100 | L1 | L1-100 | A10 AX-09 | AU2, 6.2.3 | - | RQ-45 MATCH, RQ-08 ISSUE | 545 |
| B-101 | L2 | L2-01 | A05 IN-07 | AU2, 6.2.3 | - | RQ-07 ISSUE | 546 |
| B-102 | L2 | L2-02 | A04 PR-10 | AU2, 6.2.3 | - | RQ-16 ISSUE | 547 |
| B-103 | L2 | L2-03 | A04 PR-11 | AU2, 6.2.3 | - | RQ-17 ISSUE | 548 |
| B-104 | L2 | L2-04 | A04 CG-02 | AU4, 8.2.3 | - | XF-25 ISSUE | 549 |
| B-105 | L2 | L2-05 | A04 CG-05 | AU4, 8.2.3 | - | XF-24 ISSUE | 550 |
| B-106 | L2 | L2-06 | A04 CG-07 | AU4, 8.2.3 | - | XF-52 MATCH | 551 |
| B-107 | L2 | L2-07 | A09 FL-27 | AU4, 8.2.3 | - | XF-49 MATCH | 552 |
| B-108 | L2 | L2-08 | A05 LF-13 | AU2, 6.2.3 | - | RQ-08 ISSUE | 553 |
| B-109 | L2 | L2-09 | A05 LF-17 | AU2, 6.2.3 | - | RQ-44 MATCH | 554 |
| B-110 | M1 | R-01 | A02 T-07 | AU7, 11.2.3 | - | LC-21 MATCH | 555 |
| B-111 | M1 | R-02 | A03 H-03 | AU6, 10.2.3 | - | SH-24 ISSUE | 556 |
| B-112 | M1 | R-03 | A03 H-09 | AU7, 11.2.3 | - | LC-19 MATCH, LC-01 ISSUE | 557 |
| B-113 | M1 | R-04 | A03 Q-22 | AU6, 10.2.3 | - | SH-28 MATCH | 558 |
| B-114 | M1 | R-05 | A03 R-01 | AU7, 11.2.3 | - | LC-01 ISSUE, LC-19 MATCH, LC-14 ISSUE | 559 |
| B-115 | M1 | R-06 | A03 R-09 | AU7, 11.2.3 | - | LC-14 ISSUE | 560 |
| B-116 | M1 | R-07 | A03 R-14 | AU3, 7.2.3; AU4, 8.2.3 | AU4 | SB-33 UNKNOWN / NOT ESTABLISHED, SB-23 ISSUE, SB-26 ISSUE, XF-12 ISSUE | 561 |
| B-117 | M1 | R-08 | A04 CL-17 | AU7, 11.2.3 | - | LC-22 MATCH | 562 |
| B-118 | M1 | R-09 | A04 OA-16 | AU2, 6.2.3; AU3, 7.2.3; AU4, 8.2.3 | AU3,AU4 | RQ-20 ISSUE, SB-27 ISSUE, XF-46 MATCH | 563 |
| B-119 | M1 | R-10 | A04 RD-05 | AU4, 8.2.3; AU5, 9.2.3 | AU5 | XF-05 ISSUE, GT-09 ISSUE | 564 |
| B-120 | M1 | R-11 | A04 RD-07 | AU7, 11.2.3 | - | LC-17 MATCH | 565 |
| B-121 | M1 | R-12 | A04 MO-25 | AU7, 11.2.3 | - | LC-14 ISSUE | 566 |
| B-122 | M1 | R-13 | A05 CA-14 | AU3, 7.2.3 | - | SB-20 ISSUE | 567 |
| B-123 | M1 | R-14 | A05 IN-09 | AU7, 11.2.3 | - | LC-12 ISSUE, RQ-07 ISSUE | 568 |
| B-124 | M1 | R-15 | A09 PD-04 | AU3, 7.2.3; AU1, 5.2.3; AU4, 8.2.3 | AU1,AU4 | SB-25 ISSUE, FP-14 ISSUE, XF-13 ISSUE | 569 |
| B-125 | M1 | R-16 | A10 AL-10 | AU4, 8.2.3; AU7, 11.2.3 | AU7 | XF-37 UNKNOWN / NOT ESTABLISHED | 570 |
| B-126 | M1 | R-17 | A01 S-28 | AU7, 11.2.3 | - | LC-18 MATCH | 571 |
| B-127 | M1 | R-18 | A01 S-29 | AU7, 11.2.3 | - | LC-18 MATCH | 572 |
| B-128 | M1 | R-19 | A02 K-42 | AU5, 9.2.3 | - | GT-33 MATCH | 573 |
| B-129 | M1 | R-20 | A02 K-47 | AU7, 11.2.3 | - | LC-20 MATCH, LC-21 MATCH, FP-25 MATCH, GT-34 MATCH, GT-48 MATCH, RQ-41 MATCH | 574 |
| B-130 | M1 | R-21 | A02 K-59 | AU2, 6.2.3 | - | RQ-32 MATCH | 575 |
| B-131 | M1 | R-22 | A02 K-60 | AU6, 10.2.3 | - | SH-01 ISSUE, SH-38 MATCH | 576 |
| B-132 | M1 | R-23 | A02 K-66 | AU4, 8.2.3 | - | XF-39 MATCH, XF-43 MATCH, XF-44 MATCH, XF-45 MATCH, XF-15 ISSUE | 577 |
| B-133 | M1 | R-24 | A02 K-67 | AU3, 7.2.3 | - | SB-40 MATCH, SB-01 ISSUE | 578 |
| B-134 | M1 | R-25 | A02 K-69 | AU6, 10.2.3 | - | SH-39 MATCH, SH-44 MATCH | 579 |
| B-135 | M1 | R-26 | A03 H-28 | AU7, 11.2.3 | - | LC-19 MATCH | 580 |
| B-136 | M1 | R-27 | A03 H-47 | AU5, 9.2.3 | - | GT-11 ISSUE, GT-44 MATCH | 581 |
| B-137 | M1 | R-28 | A03 P-36 | AU2, 6.2.3 | - | RQ-34 MATCH, RQ-09 ISSUE, RQ-15 ISSUE | 582 |
| B-138 | M1 | R-29 | A03 P-37 | AU2, 6.2.3 | - | RQ-35 MATCH, RQ-04 ISSUE | 583 |
| B-139 | M1 | R-30 | A03 Q-32 | AU3, 7.2.3 | - | SB-37 MATCH, SB-13 ISSUE, SB-14 ISSUE | 584 |
| B-140 | M1 | R-31 | A03 Q-33 | AU5, 9.2.3 | - | GT-44 MATCH | 585 |
| B-141 | M1 | R-32 | A03 Q-34 | AU5, 9.2.3 | - | GT-41 MATCH, GT-16 ISSUE | 586 |
| B-142 | M1 | R-33 | A03 Q-35 | AU5, 9.2.3 | - | GT-16 ISSUE, GT-42 MATCH | 587 |
| B-143 | M1 | R-34 | A03 Q-44 | AU6, 10.2.3 | - | SH-40 MATCH | 588 |
| B-144 | M1 | R-35 | A03 R-25 | AU7, 11.2.3 | - | LC-19 MATCH, LC-01 ISSUE | 589 |
| B-145 | M1 | R-36 | A03 R-42 | AU7, 11.2.3 | - | GT-16 ISSUE, SH-20 ISSUE, LC-15 ISSUE | 590 |
| B-146 | M1 | R-37 | A04 RD-29 | AU5, 9.2.3 | - | GT-14 ISSUE, GT-45 MATCH | 591 |
| B-147 | M1 | R-38 | A04 RD-34 | AU6, 10.2.3; AU2, 6.2.3 | AU2 | SH-41 MATCH, RQ-41 MATCH | 592 |
| B-148 | M1 | R-39 | A04 CS-18 | AU7, 11.2.3 | - | LC-22 MATCH | 593 |
| B-149 | M1 | R-40 | A04 CS-28 | AU3, 7.2.3 | - | SB-41 MATCH | 594 |
| B-150 | M1 | R-41 | A04 CG-23 | AU5, 9.2.3; AU4, 8.2.3 | AU4 | GT-42 MATCH, XF-52 MATCH, XF-24 ISSUE | 595 |
| B-151 | M1 | R-42 | A04 CG-27 | AU3, 7.2.3 | - | SB-18 ISSUE | 596 |
| B-152 | M1 | R-43 | A05 CA-25 | AU3, 7.2.3; AU4, 8.2.3 | AU4 | SB-38 MATCH, SB-07 ISSUE, XF-16 ISSUE, XF-41 MATCH | 597 |
| B-153 | M1 | R-44 | A07 XS-19 | AU3, 7.2.3 | - | SB-02 MATCH, SB-11 ISSUE | 598 |
| B-154 | M1 | R-45 | A08 FC-24 | AU4, 8.2.3 | - | XF-43 MATCH, XF-17 ISSUE | 599 |
| B-155 | M1 | R-46 | A08 XW-12 | AU4, 8.2.3 | - | XF-44 MATCH, XF-45 MATCH, XF-47 MATCH | 600 |
| B-156 | M1 | R-47 | A08 XW-15 | AU4, 8.2.3 | - | XF-39 MATCH, XF-40 MATCH | 601 |
| B-157 | M1 | R-48 | A08 XW-22 | AU4, 8.2.3 | - | XF-43 MATCH, XF-44 MATCH | 602 |
| B-158 | M1 | R-49 | A09 PD-19 | AU5, 9.2.3; AU1, 5.2.3; AU2, 6.2.3 | AU1,AU2 | GT-01 ISSUE, GT-46 MATCH, FP-15 ISSUE, FP-04 ISSUE, RQ-05 ISSUE, RQ-29 ISSUE | 603 |
| B-159 | M1 | R-50 | A09 XC-10 | AU5, 9.2.3 | - | GT-33 MATCH | 604 |
| B-160 | M1 | R-51 | A10 AS-28 | AU4, 8.2.3 | - | XF-53 MATCH | 605 |
| B-161 | M1 | R-52 | A10 AX-04 | AU3, 7.2.3; AU1, 5.2.3 | AU1 | SB-40 MATCH, SB-36 MATCH, FP-35 MATCH | 606 |
| B-162 | M1 | R-53 | A10 AX-07 | AU3, 7.2.3; AU1, 5.2.3 | AU1 | SB-03 ISSUE, FP-35 MATCH | 607 |
| B-163 | M1 | R-54 | A10 AX-10 | AU7, 11.2.3 | - | LC-05 ISSUE | 608 |
| B-164 | M2 | - | A04 CL-10 | AU5, 9.2.3 | - | GT-36 MATCH | 609 |
| B-165 | M2 | - | A04 OA-07 | AU2, 6.2.3 | - | RQ-06 ISSUE, RQ-11 ISSUE, RQ-22 ISSUE, RQ-29 ISSUE | 610 |
| B-166 | M2 | - | A05 CA-10 | AU7, 11.2.3 | - | LC-06 ISSUE | 611 |
| B-167 | M2 | - | A05 HA-03 | AU3, 7.2.3; AU4, 8.2.3 | AU4 | SB-38 MATCH, SB-07 ISSUE, SB-22 ISSUE, XF-16 ISSUE, XF-43 MATCH | 612 |
| B-168 | M2 | - | A08 FC-16 | AU4, 8.2.3 | - | XF-43 MATCH | 613 |
| B-169 | M2 | - | A09 PD-03 | AU7, 11.2.3 | - | LC-12 ISSUE | 614 |

Source: raw/L12_handoffs.txt, table L12_INHERITED; section 25, row l12_handoffs.py.

### 15.2 The earlier topics' Open Issues Register entries (AUDIT 2.5, 4.2 and 4.3)

Counted by l12_handoffs.py from AUDIT 2.5 (AUDIT lines 616 to 651): 29 rows (unit: Open Issues Register entries, one per key of the manifest's section C), 29 distinct. By treatment, as the part states it (the cell up to its first "(" or ";"): "stays as recorded" 25 (C-01 to C-25); "reference only" 4 (C-b1 to C-b4). The AUDIT states the same 25 and 4 (2.5, AUDIT line 618; 4.3, AUDIT line 1327). The plan's figure (29 earlier-topic entries) is the same. Every one of these entries stays as recorded in the Open Issues Register, under its own topic and ID. C-b1's entry cell reads, as written, "A09-10 (false match; not an A11 handoff)".

| Key | Register entry | Part and place | Treatment, as the part states it (to its first "(" or ";") | A11's side: record(s) named, with result | AUDIT line |
|---|---|---|---|---|---|
| C-01 | A03-03 | AU7, 11.2.3 | stays as recorded | GT-27 UNKNOWN / NOT ESTABLISHED, GT-06 ISSUE, GT-22 ISSUE | 622 |
| C-02 | A03-17 | AU7, 11.2.3 | stays as recorded | LC-14 ISSUE, XF-35 ISSUE | 623 |
| C-03 | A03-22 | AU7, 11.2.3 | stays as recorded | SH-34 MATCH, SH-31 MATCH | 624 |
| C-04 | A03-30 | AU7, 11.2.3 | stays as recorded | LC-01 ISSUE, RQ-14 ISSUE, XF-03 ISSUE | 625 |
| C-05 | A03-31 | AU7, 11.2.3 | stays as recorded | XF-04 ISSUE | 626 |
| C-06 | A03-33 | AU7, 11.2.3 | stays as recorded | RQ-34 MATCH, RQ-15 ISSUE | 627 |
| C-07 | A03-34 | AU7, 11.2.3 | stays as recorded | LC-14 ISSUE, RQ-15 ISSUE | 628 |
| C-08 | A03-36 | AU7, 11.2.3 | stays as recorded | SH-28 MATCH | 629 |
| C-09 | A03-37 | AU7, 11.2.3 | stays as recorded | SH-28 MATCH | 630 |
| C-10 | A03-38 | AU7, 11.2.3 | stays as recorded | SH-16 ISSUE, LC-08 ISSUE | 631 |
| C-11 | A04-17 | AU7, 11.2.3 | stays as recorded | RQ-20 ISSUE | 632 |
| C-12 | A04-19 | AU7, 11.2.3 | stays as recorded | LC-17 MATCH | 633 |
| C-13 | A04-20 | AU7, 11.2.3 | stays as recorded | GT-09 ISSUE, GT-25 ISSUE, LC-13 ISSUE | 634 |
| C-14 | A04-26 | AU7, 11.2.3 | stays as recorded | SB-11 ISSUE, SB-02 MATCH | 635 |
| C-15 | A05-02 | AU7, 11.2.3 | stays as recorded | LC-12 ISSUE, RQ-07 ISSUE | 636 |
| C-16 | A05-12 | AU7, 11.2.3 | stays as recorded | SH-09 ISSUE | 637 |
| C-17 | A05-13 | AU7, 11.2.3 | stays as recorded | SH-09 ISSUE | 638 |
| C-18 | A05-14 | AU7, 11.2.3 | stays as recorded | SB-20 ISSUE, SH-09 ISSUE | 639 |
| C-19 | A05-20 | AU7, 11.2.3 | stays as recorded | SB-20 ISSUE | 640 |
| C-20 | A05-21 | AU7, 11.2.3 | stays as recorded | SB-07 ISSUE, XF-16 ISSUE | 641 |
| C-21 | A05-22 | AU7, 11.2.3 | stays as recorded | SB-07 ISSUE | 642 |
| C-22 | A05-55 | AU7, 11.2.3 | stays as recorded | LC-18 MATCH, SB-03 ISSUE, SB-04 ISSUE | 643 |
| C-23 | A06-08 | AU7, 11.2.3 | stays as recorded | no A11 record ID in the part's row (outcome in the disposition cell) | 644 |
| C-24 | A08-22 | AU7, 11.2.3 | stays as recorded | XF-44 MATCH | 645 |
| C-25 | A08-31 | AU7, 11.2.3 | stays as recorded | XF-17 ISSUE | 646 |
| C-b1 | A09-10 (false match; not an A11 handoff) | AU7, 11.2.3 | reference only | no A11 record ID in the part's row (outcome in the disposition cell) | 647 |
| C-b2 | A10-34 (reference only) | AU7, 11.2.3 | reference only | no A11 record ID in the part's row (outcome in the disposition cell) | 648 |
| C-b3 | A10-37 (reference only) | AU7, 11.2.3 | reference only | no A11 record ID in the part's row (outcome in the disposition cell) | 649 |
| C-b4 | A10-40 (reference only) | AU7, 11.2.3 | reference only | no A11 record ID in the part's row (outcome in the disposition cell) | 650 |

Source: raw/L12_handoffs.txt, table L12_OIR_ENTRIES; section 25, row l12_handoffs.py.

### 15.3 A11's items by owner topic (AUDIT 13.1)

AUDIT 13.1 (AUDIT lines 11983 to 12245) carries the rows of each part's section n.5, grouped by the owner topic that the row's first cell names; "a row naming two topics is listed under each" (AUDIT line 11985). Counted by l12_handoffs.py: 27 headings. Twenty are "Owner topic A01" to "Owner topic A20", with 106 rows. Seven are "Other part of this AUDIT: AU1" to "AU7", with 18 rows; these are handoffs between the AUDIT's own parts. In all there are 124 rows (unit: 13.1 table rows; a row is counted under each heading that lists it). The "Owner topic A11" heading (AUDIT lines 12107 to 12110) holds four rows on A11's own reads and writes and on dispositions that another A11 part gives. The single "Owner topic A20" row (AUDIT line 12191) names A16, A17, A19 and A20 and reads, as written, "none ‖ No crossing relied on (section 11.2.6 — Table 5)". The rows' text is not restated here; each heading's rows are at the AUDIT lines given.

| 13.1 heading, as written | Rows | Parts and places of the rows (rows each) | AUDIT lines |
|---|---|---|---|
| Owner topic A01 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 11991 to 11997 |
| Owner topic A02 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12003 to 12009 |
| Owner topic A03 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12015 to 12021 |
| Owner topic A04 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12027 to 12033 |
| Owner topic A05 | 5 | AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12039 to 12043 |
| Owner topic A06 | 3 | AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12049 to 12051 |
| Owner topic A07 | 3 | AU3, 7.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12057 to 12059 |
| Owner topic A08 | 2 | AU4, 8.5 (1); AU7, 11.5 (1) | 12065 to 12066 |
| Owner topic A09 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12072 to 12078 |
| Owner topic A10 | 18 | AU1, 5.5 (10); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (2); AU5, 9.5 (2); AU6, 10.5 (1); AU7, 11.5 (1) | 12084 to 12101 |
| Owner topic A11 | 4 | AU3, 7.5 (1); AU4, 8.5 (1); AU6, 10.5 (2) | 12107 to 12110 |
| Owner topic A12 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12116 to 12122 |
| Owner topic A13 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12128 to 12134 |
| Owner topic A14 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12140 to 12146 |
| Owner topic A15 | 7 | AU1, 5.5 (1); AU2, 6.5 (1); AU3, 7.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1); AU7, 11.5 (1) | 12152 to 12158 |
| Owner topic A16 | 1 | AU7, 11.5 (1) | 12164 to 12164 |
| Owner topic A17 | 1 | AU7, 11.5 (1) | 12170 to 12170 |
| Owner topic A18 | 2 | AU6, 10.5 (1); AU7, 11.5 (1) | 12176 to 12177 |
| Owner topic A19 | 3 | AU3, 7.5 (1); AU5, 9.5 (1); AU7, 11.5 (1) | 12183 to 12185 |
| Owner topic A20 | 1 | AU7, 11.5 (1) | 12191 to 12191 |
| Other part of this AUDIT: AU1 | 1 | AU5, 9.5 (1) | 12197 to 12197 |
| Other part of this AUDIT: AU2 | 3 | AU1, 5.5 (1); AU5, 9.5 (1); AU6, 10.5 (1) | 12203 to 12205 |
| Other part of this AUDIT: AU3 | 3 | AU1, 5.5 (1); AU5, 9.5 (1); AU6, 10.5 (1) | 12211 to 12213 |
| Other part of this AUDIT: AU4 | 4 | AU1, 5.5 (1); AU4, 8.5 (1); AU5, 9.5 (1); AU6, 10.5 (1) | 12219 to 12222 |
| Other part of this AUDIT: AU5 | 2 | AU1, 5.5 (1); AU6, 10.5 (1) | 12228 to 12229 |
| Other part of this AUDIT: AU6 | 1 | AU5, 9.5 (1) | 12235 to 12235 |
| Other part of this AUDIT: AU7 | 4 | AU1, 5.5 (1); AU3, 7.5 (1); AU5, 9.5 (1); AU6, 10.5 (1) | 12241 to 12244 |

Source: raw/L12_handoffs.txt, table L12_13_1; section 25, row l12_handoffs.py.

---

# PART C — RAMA'S DECISIONS

## 16. How the decisions were made

This section reports the step-8 issue discussion (Document 04, section 4, step 8) as the registers record it. The plan itself is not kept (D-17). Rama accepted Claude's issue-discussion plan, Revision 1, on 17-Dec-2026, in his words "Option A" (Audit Findings Register line 1913). As recorded there, the plan set:

- the batches: "batch B00 first, the 194 ISSUE findings in the themed batches B01 to B21 and B22 last (point P-1)";
- treatment groups inside each batch (G2, point P-2). "each record is shown on its own and named in exactly one treatment answer; Rama answers per group and may split any record out; questions and contested KNOWN DEFECT readings are answered one by one";
- "one register commit per part (C2, point P-3: B00; AU1; AU2; AU3; AU4; AU5; AU6; AU7; B22), each batch still read back to Rama and confirmed by him".

The Open Issues Register's A11 discussion (OIR line 6576) records the procedure for each batch: "Each batch is proposed by Claude, reviewed by ChatGPT before Rama sees it, and answered by Rama with no answer preselected; the record is read back to him before it is recorded." It also records that "The 14 UNKNOWN / NOT ESTABLISHED records are kept apart and receive no treatment." Rama changed the plan on 18-Dec-2026; the Topic Completion Register records the change (TCR line 206): "By Rama's plan change of 18-Dec-2026, which ChatGPT agreed, each remaining part (AU4 to AU7) is put to Rama on one combined answer sheet, each batch keeping its own findings, treatment groups and order; one register commit per part (C2) and batch B22's separate sheet are unchanged."

### 16.1 The batches and their read-backs (Audit Findings Register, "A11 treatment decisions")

l13_decisions.py reads the paragraphs of the Audit Findings Register's "A11 treatment decisions" (AFR lines 1909 to 2133). Each row of the table below is one paragraph, with its date, the number of ISSUE findings the paragraph states, and its read-back clause as written. The treatment groups and the records named in treatment answers are counted from the list lines that follow each paragraph. For parts AU4 to AU7 the read-back stands in the part's own paragraph, because those parts used one combined answer sheet each. The batch paragraphs B09 to B21 have no read-back clause of their own.

| Paragraph | AFR line | Date, as written | ISSUE findings, as the paragraph states | Treatment groups (counted) | Records named in treatment answers (counted) | Read-back, as written |
|---|---|---|---|---|---|---|
| Batch B00 | 1915 | 17-Dec-2026 | - | 0 | 0 | the record was read back to Rama in the Claude chat on 17-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B01 | 1917 | 18-Dec-2026 | 8 | 4 | 8 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B02 | 1924 | 18-Dec-2026 | 12 | 5 | 12 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B03 | 1932 | 18-Dec-2026 | 10 | 4 | 10 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B04 | 1939 | 18-Dec-2026 | 11 | 5 | 11 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B05 | 1947 | 18-Dec-2026 | 11 | 4 | 11 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B06 | 1954 | 18-Dec-2026 | 9 | 4 | 9 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day (in his words, "Option B — Confirmed, four recommendations only.") |
| Batch B07 | 1961 | 18-Dec-2026 | 10 | 4 | 10 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day (in his words, "Confirmed as written.") |
| Batch B08 | 1968 | 18-Dec-2026 | 12 | 5 | 12 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day (in the confirmation that ChatGPT prepared on his instruction and he gave to Claude, "CONFIRMED AS WRITTEN.") |
| Part AU4 | 1976 | - | 37 | 0 | 0 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B09 | 1978 | 18-Dec-2026 | 11 | 4 | 11 | - (no read-back clause in this paragraph) |
| Batch B10 | 1992 | 18-Dec-2026 | 8 | 3 | 8 | - (no read-back clause in this paragraph) |
| Batch B11 | 2003 | 18-Dec-2026 | 9 | 3 | 9 | - (no read-back clause in this paragraph) |
| Batch B12 | 2015 | 18-Dec-2026 | 9 | 3 | 9 | - (no read-back clause in this paragraph) |
| Part AU5 | 2027 | - | 27 | 0 | 0 | the record was read back to Rama in the Claude chat on 18-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B13 | 2029 | 18-Dec-2026 | 7 | 3 | 7 | - (no read-back clause in this paragraph) |
| Batch B14 | 2039 | 18-Dec-2026 | 10 | 4 | 10 | - (no read-back clause in this paragraph) |
| Batch B15 | 2052 | 18-Dec-2026 | 10 | 5 | 10 | - (no read-back clause in this paragraph) |
| Part AU6 | 2065 | - | 30 | 0 | 0 | the record was read back to Rama in the Claude chat on 19-Dec-2026 and confirmed by him the same day ("Confirmed as Written") |
| Batch B16 | 2067 | 19-Dec-2026 | 8 | 4 | 8 | - (no read-back clause in this paragraph) |
| Batch B17 | 2078 | 19-Dec-2026 | 8 | 3 | 8 | - (no read-back clause in this paragraph) |
| Batch B18 | 2089 | 19-Dec-2026 | 8 | 3 | 8 | - (no read-back clause in this paragraph) |
| Batch B19 | 2100 | 19-Dec-2026 | 6 | 2 | 6 | - (no read-back clause in this paragraph) |
| Part AU7 | 2109 | - | 17 | 0 | 0 | the record was read back to Rama in the Claude chat on 19-Dec-2026 and confirmed by him the same day ("Confirmed as written") |
| Batch B20 | 2111 | 19-Dec-2026 | 8 | 4 | 8 | - (no read-back clause in this paragraph) |
| Batch B21 | 2122 | 19-Dec-2026 | 9 | 4 | 9 | - (no read-back clause in this paragraph) |

Source: raw/L13_decisions.txt, table L13_BATCHES; section 25, row l13_decisions.py.

Counted by l13_decisions.py:

- 26 paragraphs.
- 146 treatment answers (unit: list lines). Rama's choice is "T1" in every one.
- 194 records named in treatment answers (unit: records), all distinct. They are the same 194 records whose treatment cell (cell 14) in the A11 findings table names T1.
- 80 treatment groups (unit: distinct group IDs "Bnn-TGn").
- For all 194 records, the group named in the treatment answer is the group named in the findings table.
- The list lines parsed without exception (0 not parsed).

Batch B00 treated no finding (AFR line 1915).

### 16.2 The register commits (Topic Completion Register, entry A11)

l13_decisions.py splits the step-8 text of the Status row of the Topic Completion Register's A11 entry (TCR line 206) into its nine units: B00, AU1 to AU7 and B22. Each row gives, as written, the date the unit was answered, the read-back wording, the findings and groups, the Open Issues Register entries, the Decision Register position and the commit that ChatGPT verified. The script resolved each commit to its full ID in REPO (git rev-parse) and confirmed it as an ancestor of 10a51ac (git merge-base --is-ancestor). The TCR's own text does not state the read-back for B00; the AFR does (16.1, AFR line 1915).

| Unit | Answered, as written | Read-back, as written | ISSUE findings, treatment and groups, as written | Open Issues Register entries, as written | Decision Register | Commit verified by ChatGPT, as written | Full commit ID (git rev-parse) | Ancestor of 10a51ac |
|---|---|---|---|---|---|---|---|---|
| Batch B00 | 17-Dec-2026 | - (no read-back clause in the TCR text) | - (none stated) | A11-01 to A11-05 | "no Decision Register entry" | 1bbf18a (17-Dec-2026) | 1bbf18aacbdec2dd70e055b587b41844bb65412b | yes |
| Part AU1 | 18-Dec-2026 | recorded after the read-backs he confirmed the same day | 20 T1, nine groups | A11-06 to A11-13 | "no Decision Register entry" | c9065ff (18-Dec-2026) | c9065ff0b3318833bee0e56e4b7e5b8a7fe0867b | yes |
| Part AU2 | 18-Dec-2026 | recorded after the read-backs he confirmed the same day | 32 T1, thirteen groups | A11-14 to A11-21 | "no Decision Register entry" | 1863dad (18-Dec-2026) | 1863dadad9140c7429efdd23b7d24d540f8135b7 | yes |
| Part AU3 | 18-Dec-2026 | recorded after the read-backs he confirmed the same day | 31 T1, thirteen groups | A11-22 to A11-30 | "no Decision Register entry" | b1befd7 (18-Dec-2026) | b1befd79e4d89d565e8478e4cc09c5e0ae599764 | yes |
| Part AU4 | 18-Dec-2026 | recorded after the read-back he confirmed the same day | 37 T1, thirteen groups | A11-31 to A11-36 | "no Decision Register entry" | 7059055 (18-Dec-2026) | 705905533becffe88c2ad9e1e917101c82157fcf | yes |
| Part AU5 | 18-Dec-2026 | recorded after the read-back he confirmed the same day | 27 T1, twelve groups | A11-37 to A11-45 | "no Decision Register entry" | bd43e29 (19-Dec-2026) | bd43e29d4f33f469dcf776763ef69f5c0a230304 | yes |
| Part AU6 | 19-Dec-2026 | recorded after the read-back he confirmed the same day | 30 T1, twelve groups | A11-46 to A11-52 | "no Decision Register entry" | 32b5509 (19-Dec-2026) | 32b55091a03bc3ba5ece6aff71f692e00127574d | yes |
| Part AU7 | 19-Dec-2026 | recorded after the read-back he confirmed the same day | 17 T1, eight groups | A11-53 to A11-61 | "no Decision Register entry" | 8a9c161 (19-Dec-2026) | 8a9c1616d6e7a02de7c41e1312bd1094d0c36596 | yes |
| Batch B22 | 19-Dec-2026 | recorded after the read-back he confirmed the same day | - (none stated) | A11-62 to A11-83 | "no Decision Register entry" | 4ead07a (19-Dec-2026) | 4ead07af66b184407a0440039fd74cd6f04ade52 | yes |

Source: raw/L13_decisions.txt, table L13_COMMITS; section 25, row l13_decisions.py.

Summed by l13_decisions.py over the TCR units: 194 ISSUE findings given T1 (unit: findings) and 80 treatment groups (unit: groups; the TCR states them in words, read as numbers). These equal the Audit Findings Register counts in 16.1. The TCR records the close of step 8 in these words: "With B22, step 8 of A11 is complete: every A11 ISSUE finding has been raised and treated; every question, reading and B22 item requiring an answer was answered or left OPEN, in nine register commits." It also records that section E (AUDIT 15.4 rows 10 to 15 and 18) "required no new answer and remains under D-55 (3)".

### 16.3 After step 8, as recorded

The same TCR row (line 206) and the Decision Register record the later method decisions. Each is cited here and not restated:

- step 9 (D-56, Decision Register line 779);
- the effort split of the step-9 helpers (D-57, Decision Register line 793);
- Rama's acceptance of the step-9 results on 20-Dec-2026, in his words "Option A" (TCR line 206);
- the method of step 10 (D-58, Decision Register line 807).

Under D-58 this record stays a DRAFT until Rama's decision on the topic package. The five AUDIT correction candidates go to Rama as one decision point with the package (section 23.1).

## 17. Rama's statements about the legacy system

The AUDIT's intent-sources evidence file, section 4, "Rama's recorded intent" (intent-sources file lines 743 to 766), lists the project's records of Rama's decisions and answers, and the legacy texts that attribute a decision to Rama, as the parts cite them. Its own rule (intent-sources file line 745) is: "Legacy attributions are HISTORICAL accounts of a decision; project records are quoted as recorded and are unchanged. No part found a recorded statement of Rama's intent on the subjects of its records beyond these and the Open Issues Register answers ("Rama answered OPEN", which establish no intent) that each part's section 1.3 names. P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA; nothing here answers them."

Counted by l10_ic_rs.py: 15 RS rows (unit: rows of the intent-sources file's section 4, one per RS number), RS-01 to RS-15, each once. By label, as recorded: HISTORICAL 14; "project record (as recorded; unchanged)" 1 (RS-02). The plan's range (RS-01 to RS-15) is the same. In the table below, each row's quotation is the evidence file's own, cut where the file cuts it. A legacy attribution is a HISTORICAL account. It is not evidence of runtime behaviour (UNKNOWN / NOT ESTABLISHED unless runtime evidence exists; Document 06, section 4.2), and it is not a decision of this project.

| RS | IS | Kind | Source | Date | What it records (quoted; shortened where marked "(…)") | Label | Cited by (parts) | Line of the intent-sources file |
|---|---|---|---|---|---|---|---|---|
| RS-01 | IS-001 | docstring | OP-NS5, orders/order_placer.py (OP) L141-160 (module docstring) | 22-Jul | L141-145: "On exit placement failure AFTER ENTRY fill: position is live with no SL. … Do NOT re-raise inside the event handler; reconciler is the backstop."; L148-150: "_place_limit_triple_exits now r (…) | HISTORICAL | AU1, AU2 | 749 |
| RS-02 | IS-014 | earlier project record | Open Issues Register entries A03-31 (11-Nov-2026), A02-11, A08-23 (30-Nov-2026) and A08-31, as EV-HO and the STUDY name them | 11-Nov-2026 (A03-31); 30-Nov-2026 (A08-23) | Rama's legacy statements on these subjects are recorded OPEN; no legacy intent is inferred from them, and no dated Rama statement of intent for the structure exit or the exit-fill path was found | project record (as recorded; unchanged) | AU4, AU7 (corrected at Claude's independent check: CC-023) | 750 |
| RS-03 | IS-028 | document | docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L48-55, L133-138, L140 | 22-Jul | L49: "Resolution (22-Jul, later — Rama, Decision 7): the day-halt STAYS."; L133: "Emergency flatten, then kill. `_emergency_market_exit` (FIX-148) runs first: cancels this trade's resting exits (Bug E (…) | HISTORICAL | AU1 | 751 |
| RS-04 | IS-094 | log or alert text | orders/order_placer.py (OP) L4001-4009 (alert delivery contract, 09-Aug-2026) | 09-Aug-2026 | "The emergency market exit is ALREADY PLACED by the time this runs, so a notification failure cannot cost the exit -- but it CAN cost Rama's only notice that an SL died and a market order replaced it. (…) | HISTORICAL | AU2 | 752 |
| RS-05 | IS-113 | document | docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L34-56, L68, L125-142, L250-266 | 22-Jul | "Resolution (22-Jul, later — Rama, Decision 7): the day-halt STAYS." (L49); "Emergency/kill exits → marketable LIMIT not MARKET (FIX-181)" (L68); "the SL protects, so persist SL only, queue the TGT to (…) | HISTORICAL | AU2 | 753 |
| RS-06 | IS-446 | document | docs/audit/forward_shadow_scoping_2026-07-24.md L3 (dated 2026-07-24), L17-L19 (§1) | 2026-07-24 | "§1 — Exits thread CLOSED (recorded first, per instruction)"; "Agreed by Rama + ChatGPT, 24-Jul. No further exit test / mechanism / Cover-Order / order-modification work; the trailing stop, breakeven (…) | HISTORICAL | AU3 | 754 |
| RS-07 | IS-447 | document | docs/audit/trailing_stop_never_fired_2026-07-24.md L3, L10-L14, L123-L133 (same day) | 24-Jul | L13 "The only SL-trailing engine (`SmartTgtManager`) registers a trade only when its protocol is `CO_PLUS_TGT` ...; the router assigns the LIMIT_TRIPLE default unconditionally ..., discarding the 13/1 (…) | HISTORICAL | AU3 (corrected at Claude's independent check: CF-2) | 755 |
| RS-08 | IS-448 | document | docs/decisions/05_d4_exit_policy.md L3, L20-L23 (updated 19-Jul) | 19-Jul | "Status: OPEN — Rama's call."; "Option A — keep the current static exits"; "Option B — enable the as-built breakeven rule via config (`trailing_sl_enabled` → BreakevenMgr 60/80)."; "Option C — build a (…) | HISTORICAL | AU3 | 756 |
| RS-09 | IS-449 | document | docs/audit/limit_triple_modify_path_2026-07-24.md L3-L5, L11 | 24-Jul-2026 (file name) | "Feeds Rama's decision 5A (the order-protocol substitution)."; "the as-built LIMIT_TRIPLE stop-mover (`BreakevenManager`) is never constructed in main.py ..." (HISTORICAL) | HISTORICAL | AU3 (corrected at Claude's independent check: CC-023) | 757 |
| RS-10 | IS-451 | document | docs/audit/effect_verification_contract_01aug2026.md L6-L7, L103-L108, L153, L158, L204-L206 | 01-Aug-2026 (file name) | L6 "Status: <PENDING — Phase A contract FROZEN; GATE awaiting Rama's approval>"; L7 "NO CODE EXISTS YET."; C6 set: BEM "0 references in main.py ...; exits thread CLOSED", register ID "X6, IA-P4-01 fam (…) | HISTORICAL | AU3 (corrected at Claude's independent check: CC-023) | 758 |
| RS-11 | IS-452 | document | docs/audit/integrity_audit_2026.md L1194-L1196 (phase P4, "Sat 01-Aug-2026"), L1327-L1338 (IA-P4-01), L1452-L1453 (OQ-P4-2) | 01-Aug-2026 | "OQ-P4-2: FIX-134 wire-or-delete, per half (IA-P4-01) — Rama's; the SL-monitor half is tick-feed-gated (⛔ the dormant-feed reopen trigger governs, not this audit)." | HISTORICAL | AU3 | 759 |
| RS-12 | IS-463 | code text (comment, docstring or name) | ops_dashboard/backend/readers/db_reader.py L2465-2471 (a measured legacy account, under the heading at L2457 "(Rama, 12-Aug)") | 12-Aug | "MEASURED 12-Aug: orders.avg_fill_price is NULL on ALL 927 orders ever placed (ENTRY 457, SL 241, TGT 229 — zero populated in every leg), and a leg that executes still records nothing there ... The ex (…) | HISTORICAL | AU4 | 760 |
| RS-13 | IS-474 | document | docs/design/f6_delivery_exit_predicate_design_06aug2026.md L3, L9-10, L108-111, L185-190 | 06-Aug-2026 | "06-Aug-2026 ... ⛔ DESIGN ONLY — NO CODE WRITTEN"; "Gate (2) — Rama's approval to BUILD — HAS NOT ARRIVED"; "RC-2 · A single release path, gated on a live quantity, with no memory. `held == 0` is the (…) | HISTORICAL | AU5 | 761 |
| RS-14 | IS-476 | document | docs/audit/q4_hard_kill_delivery_decision_30jul2026.md L1-3, L25-31 | 30-Jul-2026 (file name) | "Q4 — HARD_KILL vs DELIVERY. Rama's revised decision, registered and sized." ... "⛔ **NOTHING BUILT.** Register + size only."; ""HARD_KILL flattens ONLY MIS/intraday. Delivery (CNC) positions SURVIVE (…) | HISTORICAL | AU5 (corrected at Claude's independent check: CC-023) | 762 |
| RS-15 | IS-491 | document | docs/SYSTEM_MAP.md L83 | 25-Jul-2026 | "It still constructs and still subscribes to the bus (`:190-191` unconditional) — both handlers no-op."; "THE 141 FABRICATED `innings` ROWS ARE VOID"; "`shadow_tracker.enabled` (never logged; the only (…) | HISTORICAL | AU6 | 763 |

Source: raw/L10_ic_rs.txt, table L10_RS; section 25, row l10_ic_rs.py.

Step 8 added no statement of Rama's about the legacy system. Rama answered OPEN the recall questions on the two UNKNOWN / NOT ESTABLISHED records: AU6's questions 5a, 5b and 5c on SH-29, and AU1's Q-04 on FP-16, asked beside AU7-Q4 (Open Issues Register A11-50, A11-51, A11-52 and A11-57; OIR line 6576). SH-29 and FP-16 stay UNKNOWN / NOT ESTABLISHED, with no treatment. On the recall questions, the register states, as written: "the recall answers are his statements, not runtime evidence" (OIR line 6576).

## 18. The treatments

The treatment options, as the Audit Findings Register records them (AFR line 1911): "T1, agree with the finding and carry it forward as a Phase 2 input; T2, agree with the finding but do not carry it forward; T3, leave the treatment OPEN. T1 records an input to the Phase 2 proposal only (Document 04, section 5.5): it is not a V2 design decision, it changes no legacy finding, and no legacy behaviour becomes a new-system requirement automatically. T3 is not an agreed treatment: the treatment stays OPEN and is kept traceable in the Open Issues Register (Document 05, sections 8, 11.2 and 11.3). A treatment applies only to a record's ISSUE component or components: it changes no MATCH or UNKNOWN component, no result, classification, severity word, latent label or count, no KNOWN DEFECT disposition, and no earlier topic's record."

### 18.1 Every ISSUE finding's treatment and group

Counted by l14_treatments.py from the treatment answers of the AFR's "A11 treatment decisions" and from the A11 findings table (cells 14 and 15):

- Treatment groups and records: 80 groups (unit: groups) name 194 records (unit: records), all distinct.
- Rama's choice clauses (unit: list lines), as written: "T1, carry forward as a Phase 2 input" 35; "T1, carry forward as a Phase 2 input; not split out" 111.
- Treatment cell (cell 14): 193 records have the standard form 'A11 batch <B>, group <G>, T1: carried forward as a Phase 2 input ("A11 treatment decisions", above)'. One has other wording, SB-03 (AFR line 2193), which reads as written: 'A11 batch B08, group B08-TG1, T1 (its ISSUE part): carried forward as a Phase 2 input ("A11 treatment decisions", above)'.
- Status (cell 15): AGREED 194 (unit: records).

The table gives each group with its records, in the order the treatment answer names them.

| Group | Group title, as written | Records, in the order named | Rama's choice, as written | Treatment cell (AFR cell 14) | Status (AFR cell 15) |
|---|---|---|---|---|---|
| B01-TG1 | After the broker accepts a protective order, a later processing or clean-up failure can leave it without a reliable record or a completed resolution | FP-01, FP-02, FP-05, FP-09 | T1, carry forward as a Phase 2 input | standard form, all 4 | AGREED |
| B01-TG2 | A timeout on a protective order is treated as a known failure, not as an unknown outcome | FP-40 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B01-TG3 | Protective-order failure states receive inconsistent handling across routes or entry methods | FP-19, FP-06 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B01-TG4 | What the hard kill records about itself, and its stated rationale | FP-07 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B02-TG1 | Stored verdicts and flags claim more than the system has established | FP-04, FP-15, FP-03, FP-12 | T1, carry forward as a Phase 2 input | standard form, all 4 | AGREED |
| B02-TG2 | Checks before the first placement are missing, or switch off without a visible record | FP-14, FP-08 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B02-TG3 | Protective orders are placed while a hard kill is active | FP-36 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B02-TG4 | The trade's own entry method and intent do not reach the protective step | FP-18, FP-17 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B02-TG5 | Configuration texts, code descriptions and alerts do not match what the code does | FP-10, FP-11, FP-13 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B03-TG1 | When the target retry runs: kill states and the market calendar | RQ-01, RQ-02 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B03-TG2 | The retry's own failures are hidden, or escape its stated contract | RQ-03, RQ-06 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B03-TG3 | Checks before re-placing a target are incomplete | RQ-05, RQ-24, RQ-25 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B03-TG4 | What the retry writes, stores and says about itself | RQ-04, RQ-26, RQ-30 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B04-TG1 | The queue's shared processing: one entry, or a race, disturbs the retries | RQ-07, RQ-09, RQ-08 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B04-TG2 | What the exit retry does with a result that is not a clean success | RQ-10, RQ-11, RQ-29, RQ-28 | T1, carry forward as a Phase 2 input | standard form, all 4 | AGREED |
| B04-TG3 | Orders placed while a hard kill and its flatten run | RQ-13 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B04-TG4 | A restart loses pending protection steps | RQ-27 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B04-TG5 | Texts and labels that misdescribe the exit retry | RQ-31, RQ-12 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B05-TG1 | Marking the trade and cancelling its resting orders around the closing order | RQ-14, RQ-15, RQ-23 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B05-TG2 | What the emergency exit closes, and from which position reading | RQ-16, RQ-17 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B05-TG3 | Pricing the last-resort closing order | RQ-18, RQ-19, RQ-20 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B05-TG4 | What the emergency exit records and tells the operator | RQ-21, RQ-22, RQ-50 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B06-TG1 | Whether a trade's stop is trailed at all: the switches, and a trade the trail cannot follow | SB-01, SB-19, SB-17 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B06-TG2 | Where a trailed stop may be placed, and from which prices | SB-05, SB-06, SB-44 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B06-TG3 | The trail's written rules against its code: tick rounding and the volume placeholder | SB-18, SB-20 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B06-TG4 | How a change to a cover order's stop is sent to the broker | SB-11 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B07-TG1 | Rebuilding the trail's state after a reconnect or a restart | SB-07, SB-12, SB-13 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B07-TG2 | Keeping the trail's memory, its saved row and the broker in step | SB-08, SB-14, SB-15 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B07-TG3 | How a failed stop change is classified, counted and reported | SB-09, SB-10, SB-16 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B07-TG4 | Unused names in the trail's code | SB-21 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B08-TG1 | Code that exists but is never started, and whether it could be started at all | SB-03, SB-04 | T1, carry forward as a Phase 2 input | standard form 1 of 2 (other wording listed below the table) | AGREED |
| B08-TG2 | How the breakeven manager would compute and send a stop change | SB-22, SB-23, SB-24, SB-25 | T1, carry forward as a Phase 2 input | standard form, all 4 | AGREED |
| B08-TG3 | How the breach monitor would decide to fire, and how it would run | SB-26, SB-29, SB-45 | T1, carry forward as a Phase 2 input | standard form, all 3 | AGREED |
| B08-TG4 | The breach monitor's emergency exit: its alert and its record | SB-27, SB-28 | T1, carry forward as a Phase 2 input | standard form, all 2 | AGREED |
| B08-TG5 | Coordination between the managers and the other exit paths | SB-30 | T1, carry forward as a Phase 2 input | standard form, all 1 | AGREED |
| B09-TG1 | Whether the structure exit is really running, and whether anyone can tell | XF-01, XF-02 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B09-TG2 | When the break exit may act, and what it writes about the orders it cancels | XF-03, XF-04 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B09-TG3 | The flatten order: what it reads, how much it sells, and at what price | XF-05, XF-06, XF-07 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B09-TG4 | The flatten after it is sent: its record, its close, its alert and its failure | XF-08, XF-09, XF-10, XF-60 | T1, carry forward as a Phase 2 input; not split out | standard form, all 4 | AGREED |
| B10-TG1 | The stop the trail compares with, the order it changes, and the price it sends | XF-11, XF-12, XF-13 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B10-TG2 | What the trail trusts: its settings, its candles and its zones | XF-15, XF-16, XF-17 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B10-TG3 | Housekeeping and texts in the structure exit | XF-14, XF-33 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B11-TG1 | Exit outcomes that leave a trade open or unprotected | XF-18, XF-19, XF-21, XF-26 | T1, carry forward as a Phase 2 input; not split out | standard form, all 4 | AGREED |
| B11-TG2 | The figures recorded for an exit fill | XF-22, XF-23 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B11-TG3 | Computing the close: charges, entry price and partial fills | XF-24, XF-25, XF-27 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B12-TG1 | The steps after the close: the other exit leg, late fills, the copy and the read-back | XF-28, XF-29, XF-30, XF-61 | T1, carry forward as a Phase 2 input; not split out | standard form, all 4 | AGREED |
| B12-TG2 | Restarts and operator alerts for trades left open | XF-31, XF-32 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B12-TG3 | Stale or incomplete texts about closing | XF-34, XF-35, XF-36 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B13-TG1 | The GTT's prices, and what happens when it cannot be placed | GT-01, GT-02 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B13-TG2 | Routes that a delivery trade could take without the delivery check | GT-03, GT-08 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B13-TG3 | Recording the placed protection | GT-04, GT-05, GT-07 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B14-TG1 | What the monitor reads from the broker and the holding, and how far it trusts it | GT-09, GT-10, GT-11, GT-12 | T1, carry forward as a Phase 2 input; not split out | standard form, all 4 | AGREED |
| B14-TG2 | Several parts acting on the same protection at once | GT-06, GT-22 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B14-TG3 | Adopting a broker GTT that has no local record | GT-23, GT-51 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B14-TG4 | Repeated alerts, and errors that stop a pass | GT-24, GT-25 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B15-TG1 | How a delivery close is labelled and attributed | GT-13, GT-17 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B15-TG2 | The close's price, quantities and steps | GT-14, GT-15, GT-16 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B15-TG3 | Putting protection back | GT-18, GT-19 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B15-TG4 | The quantity mismatch and the review flag nobody clears | GT-20, GT-21 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B15-TG5 | Restarts and the memory-only queues | GT-32 | T1, carry forward as a Phase 2 input; not split out | standard form, all 1 | AGREED |
| B16-TG1 | Innings rules where the sources disagree | SH-01, SH-02 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B16-TG2 | Two threads acting on one inning, and the lock held across the write | SH-03, SH-04 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B16-TG3 | A close that fails to save, or has no price | SH-05, SH-06 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B16-TG4 | Day and process boundaries | SH-07, SH-08 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B17-TG1 | The simulated stop, target and close price | SH-09, SH-11, SH-13 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B17-TG2 | The tracker on the shared live-feed thread | SH-10, SH-57 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B17-TG3 | The tracker's registry text, stored times and alert | SH-12, SH-14, SH-15 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B18-TG1 | Recorder failures and substituted figures that leave no mark | SH-16, SH-20, SH-21 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B18-TG2 | The recorder's broker reads on the shared rate limits | SH-17, SH-58 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B18-TG3 | The recorder's event wiring | SH-26, SH-27, SH-59 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B19-TG1 | What the stored slippage figures and columns mean | SH-18, SH-19, SH-22 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B19-TG2 | How the records agree, their keys, and a table nothing reads | SH-23, SH-24, SH-25 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B20-TG1 | One trade, several exit paths: the "exiting" mark and coordination | LC-01, LC-02 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B20-TG2 | Broker orders and fills that nothing holds after a stop or restart | LC-03, LC-05 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B20-TG3 | Start-up and shutdown order | LC-04, LC-06, LC-07 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B20-TG4 | Failures that are only logged | LC-08 | T1, carry forward as a Phase 2 input; not split out | standard form, all 1 | AGREED |
| B21-TG1 | Status and order-type rules written separately in each component | LC-09, LC-14, LC-25 | T1, carry forward as a Phase 2 input; not split out | standard form, all 3 | AGREED |
| B21-TG2 | The target after A12's recovery and partial close | LC-10, LC-11 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B21-TG3 | Ticks and non-finite prices | LC-12, LC-13 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |
| B21-TG4 | Which source governs one position: its quantity and its product | LC-15, LC-16 | T1, carry forward as a Phase 2 input; not split out | standard form, all 2 | AGREED |

Source: raw/L14_treatments.txt, table L14_GROUPS; section 25, row l14_treatments.py.

The 14 UNKNOWN / NOT ESTABLISHED entries are named in no treatment answer and keep the treatment and status cells below, as written (l14_treatments.py; 14 entries).

| Entry | AFR line | Treatment cell (cell 14), as written | Status (cell 15), as written |
|---|---|---|---|
| FP-16 | 2153 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| RQ-51 | 2191 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| SB-31 | 2221 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| SB-32 | 2222 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| SB-33 | 2223 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| XF-37 | 2261 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| XF-38 | 2262 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| GT-26 | 2290 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| GT-27 | 2291 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| GT-28 | 2292 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| GT-29 | 2293 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| GT-30 | 2294 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| GT-31 | 2295 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |
| SH-29 | 2325 | Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED) | UNKNOWN / NOT ESTABLISHED (no treatment) |

Source: raw/L14_treatments.txt, table L14_UNKNOWN; section 25, row l14_treatments.py.

### 18.2 ChatGPT's recommendations accepted for carry-forward (carried forward, not approved)

Each group's future-system consideration is quoted below word for word from the AFR's treatment answer, with the label the register gives it. For a group with one line per record, l14_treatments.py checked that every line of the group carries the same quotation: 80 of 80 groups do. Each consideration is "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision", in the wording recorded. None is a requirement, a design decision or an approval for V2. None establishes legacy intent or answers a question.

| Group | Label, as written (the group's first list line) | Recommendation, word for word | AFR line(s) |
|---|---|---|---|
| B01-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B01, Revision 1, from ChatGPT's review of 17-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider capturing and durably correlating each broker-accepted protective order immediately after acknowledgement, so later failures do not leave the system unaware of an order that may still be live. If persistence or a later step fails, recovery should be able to identify the broker order independently of the normal orders-table path, establish its actual broker status, and safely resolve it. A failure in the clean-up path itself should be visible and escalated; it must not silently bypass the remaining recovery actions." | 1919 |
| B01-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B01, Revision 1, from ChatGPT's review of 17-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider representing a protective-order timeout or lost connection as an unknown submission outcome until broker status is checked. It should not blindly retry, flatten or cancel on the assumption that the order was rejected. The system should reconcile using the available broker order information and a stable client/order correlation, then update its recorded state and alerts to say only what is established." | 1920 |
| B01-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B01, Revision 1, from ChatGPT's review of 17-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider one explicit failure-state policy covering the different protection states, including: stop working but target missing; broker accepted an order but the system did not persist it; and orders persisted but monitoring could not be started. The policy should apply consistently across entry methods. It should separately establish broker order status, local persistence status and monitoring status, and define the recovery and alerting response for each combination. A monitoring failure must not be mistaken for proof that the broker order is absent or cancelled." | 1921 |
| B01-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B01, Revision 1, from ChatGPT's review of 17-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider recording the actual trigger, caller, route, entry method, failure and position/protection state whenever an emergency stop is activated. The recorded reason and source should identify the real path that fired the stop, rather than using a fixed label that may describe another route." | 1922 |
| B02-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B02, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider maintaining an explicit protection-verification state that says exactly what has been established and by which evidence source, distinguishing local intent/records, broker acknowledgement and independently observed broker order status. A "verified" status must not be based only on reading back the system's own database rows. Each verdict must reflect the actual result of the operation and any required persistence or retry-queue update; a retry must not be reported as queued or effective until the system confirms that it was recorded and is eligible for processing. A missing, zero or invalid fill price must not be used to calculate a protective price or support a verified status. The required level of broker verification and the precise state model are for Phase 2 to decide." | 1926 |
| B02-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B02, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider validating all protective-order inputs before sending an order, including a valid positive fill price, stop and target on the correct side of the fill, valid tick-size/price values, whole-number filled quantity, and the absence of an already-working duplicate protective leg. Checks dependent on broker band/quote data should record whether the data was obtained, its freshness and whether the check actually ran. If required data is unavailable, the system should make the resulting degraded or unchecked state visible and apply an explicit policy chosen in Phase 2; it should not silently present the check as passed. This consideration does not prescribe fail-open or fail-closed behaviour." | 1927 |
| B02-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B02, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider one explicit emergency-stop policy governing whether protective orders may be submitted while a hard kill is active, and how that policy coordinates order permissions, the flatten operation and cancellation or reconciliation of resting orders. The sequence must account for in-flight protective submissions and prevent an order created during the stop from remaining live or becoming untracked after the flatten. The resulting position and broker-order state should be reconciled and visible before the emergency process is treated as complete. The policy itself remains undecided for Phase 2 and the relevant A13 investigation; this recommendation does not answer Q-06 about historical intent." | 1928 |
| B02-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B02, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider carrying the actual entry method, product type and trade intent as explicit trade-level data from entry through protection and exit. Protective placement and exit processing should use those recorded trade attributes, not an implicit default or a product inferred from a method-name literal. The system should validate that the selected method is supported and actually wired into the execution path before trading is allowed, and should make any mismatch or unsupported configuration visible. This is a consideration for Phase 2 and does not decide which legacy method was intended or change A10-17." | 1929 |
| B02-TG5 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B02, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider treating configuration descriptions, code comments, docstrings and operator alerts as controlled statements of actual system behaviour. A configuration key presented as an active switch should either be enforced by the relevant execution path or clearly identified as unsupported; documentation should not promise behaviour the code does not implement. Alerts should distinguish entry acceptance from fill and from protective-order placement, and report only the protection state established for the actual filled quantity (including partial, failed or unknown outcomes). Alert-generation and alert-delivery failures should themselves be observable and recorded, so the operator is not left with a false impression that protection exists or that an alert was delivered." | 1930 |
| B03-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B03, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider using one authoritative policy for deciding whether an order-related worker may act. That policy should distinguish entry permission from permission to manage or place exits and protective orders, and should use one authoritative market calendar covering holidays, weekends, special sessions and shortened sessions. A known market-closed condition should not consume a broker-placement retry attempt or be treated as a broker rejection. The policy must not assume in advance that target placement is permitted during SOFT_KILL; that operating rule remains a Phase 2 decision." | 1934 |
| B03-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B03, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider explicit worker-cycle outcomes that distinguish successful work, a genuinely idle cycle and a failed cycle. A failed database read or other failed prerequisite must never be represented as an empty successful result, reset the failure counter or refresh a healthy heartbeat. Worker health and alerting should reflect actual completed work and sustained failures. Each retry operation should have a clearly documented error contract, and each caller should handle every error that contract allows to escape. One failed retry must not silently discard unrelated queued retries." | 1935 |
| B03-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B03, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider enforcing a single, race-safe owner or atomic mechanism for target re-placement so that no position can acquire duplicate live targets through concurrent workers. Before any re-placement, the system should revalidate the position, side, quantity, method, product and current order state, and apply the same eligibility and safety gates used for the original order. The target price must be demonstrably on the permitted side of the position using reliable inputs; if the required validation cannot be established, the system should not send the order and should report the unresolved state. Re-placement must retain the actual method and product identity. The implementation approach remains for Phase 2." | 1936 |
| B03-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B03, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider making database updates conditional on the trade state expected by the operation and limiting each update to the fields that operation owns. A timestamp used to measure entry into a state such as EXITING should be stored separately and must not be reset by unrelated bookkeeping updates. For order-price records, preserve the exact tick-normalised price submitted to the broker and reconcile it with the broker's acknowledged order details where available; do not store a pre-normalised value as though it were the submitted price. Operational comments and log-level descriptions should accurately match the behaviour of the code." | 1937 |
| B04-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B04, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider isolating each trade's pending protection retry so that a missing symbol, database error or other failure for one trade cannot block or silently discard another trade's retry; making collection, registration and retry ownership safe under concurrency so duplicate handlers or races cannot consume attempts twice; and ensuring every pending retry remains visible with a defined recovery and escalation path if it cannot be processed. The exact queue, scheduling and recovery design is for Phase 2; this consideration does not select a legacy intent." | 1941 |
| B04-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B04, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider one consistent, order-aware outcome policy across initial placement and every retry route: distinguish a working SL with a missing target from a genuinely unprotected position; do not cancel a valid working SL merely because target placement failed; capture and correlate every broker-accepted order before the processing route exits; and, after an exception or ambiguous result, reconcile actual broker orders and positions before retrying, cancelling or flattening. Recovery must prevent duplicate targets and orphan orders, and must make unresolved broker/local-state differences visible. The exact escalation rules are for Phase 2; this consideration does not decide them." | 1942 |
| B04-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B04, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider one authoritative kill-state gate that every order-placement and exit route must consult, with an explicit Phase 2 policy defining which, if any, protective or closing actions remain permitted during a hard kill; it should also serialize or otherwise coordinate closing activity per position so that the emergency exit and kill-switch flatten cannot independently submit competing close orders. The policy must reconcile broker order and position state and must not assume that sending a close means the position is flat. This consideration does not answer D-03 or choose the legacy system's historical intent." | 1943 |
| B04-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B04, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider durably recording every outstanding protection task, including the trade and symbol, the missing protection leg, attempt count, timestamps, current broker order identifiers and recovery status, so a process restart cannot silently erase work that is still owed; startup recovery should reconcile this durable state against broker orders and positions and hand unresolved cases to a clearly defined, monitored backstop. Whether to retain a queue, use a database-backed work model or choose another mechanism is for Phase 2; this consideration does not answer D-05 or select the legacy system's historical intent." | 1944 |
| B04-TG5 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B04, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider keeping operational records and explanatory text factually aligned with what actually happened: persisted kill and incident records should identify the real triggering route, caller and reason rather than a fixed or misleading label; comments and documentation should match the approved behaviour, including retry count, timing and escalation type; and historical attributions must remain clearly distinguished from current project decisions. The audit-trail issue in RQ-31 and the minor stale-text issue in RQ-12 must retain their separate significance; grouping them does not make their severity equal." | 1945 |
| B05-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B05, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider a single, race-safe closing workflow with explicit ownership of the close operation. The trade's transition into a closing state should be conditional on its current state and coordinated with other flatten paths, so concurrent paths cannot independently submit duplicate closing orders. All order-status terminal definitions should come from one authoritative shared definition. Every cancel attempt should return a structured outcome; a failed, ambiguous or unconfirmed cancellation must remain visible and linked to its broker order ID until broker status is reconciled. The system should not assume that a cancel succeeded merely because it was requested." | 1949 |
| B05-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B05, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider an explicitly defined position scope for every forced exit, including the applicable symbol, exchange, product and account. The quantity and side used for the closing order must be derived from a reliable position snapshot for that same scope, and the order must use the matching product. A failed, malformed, incomplete or ambiguous broker position response must be represented as UNKNOWN, not silently converted to a flat position or replaced by an untraceable guess. If the broker reports flat while internal records indicate an open position, or the reverse, the discrepancy should be reconciled and escalated before protective orders are removed or the close is treated as complete. The historical answer to D-04 remains separate and unresolved unless Rama answers it." | 1950 |
| B05-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B05, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider validating every emergency-exit price before submission, including positivity, tick alignment, permitted price bands and instrument-specific constraints. An unusable quote or computed price must lead to a defined, tested fallback rather than an invalid order or an unhandled exception. Failure in price calculation or order placement must not bypass the emergency escalation path: the system should preserve position awareness, raise an actionable alert and invoke the defined kill/escalation process. Any MARKET-order protection requirement or fallback behaviour must be established from authoritative broker documentation or verified broker behaviour; legacy statements alone must not be treated as proof of the broker's rule." | 1951 |
| B05-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B05, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider recording an emergency exit with a distinct, accurate exit reason and its actual trigger, rather than reusing an end-of-day square-off label. The event record should preserve the order ID, symbol, product, quantity, trigger, timestamps, broker response, fill state and final position outcome. The operator should receive an actionable alert for every material outcome, including an exit skipped as flat, a rejected or failed order, an accepted order that cannot be persisted or monitored, and a successful close. Broker acceptance must not be treated as proof that local recording and fill monitoring succeeded; if recording or monitoring fails, the system should retain a durable recovery record and reconcile the accepted broker order until its final state and the position outcome are established. The historical answer to D-06 remains separate and unresolved unless Rama answers it." | 1952 |
| B06-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B06, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Define one explicit and testable source of truth for whether trailing is enabled, including the precedence between system-wide and per-strategy settings if both are supported. Apply that decision at the point each trade is registered, and report the actual trailing status for that trade rather than a configured or assumed status. Validate the instrument identifier before registration; if the trail cannot reliably follow the instrument, do not silently register it as tracked. Record the reason and raise an actionable alert." | 1956 |
| B06-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B06, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Validate every price and calculation input before using it: prices must be finite and positive, and the trail must establish that the move is favourable before advancing a stop. Check the proposed stop against a current, appropriately sourced market price and enforce the approved protective-side rule before sending it. Use precision-safe step calculations and tick arithmetic so exact step boundaries are not lost to floating-point rounding. Isolate a bad input or calculation failure to the affected trade, preserve the last broker-confirmed protective order, and raise a clear alert; do not silently stop processing or skip other trades." | 1957 |
| B06-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B06, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Use one authoritative, documented tick-size source and one shared validation and rounding policy for every component that changes a protective price. Define the fallback behaviour explicitly; reject non-finite or non-positive tick sizes rather than allowing inconsistent component-specific handling. For volume-dependent logic, either implement and verify the intended behaviour against the actual feed data or keep it explicitly inactive and describe the real data path accurately. Remove empty placeholders and stale comments that could mislead later investigation or maintenance." | 1958 |
| B06-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B06, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Use the broker-documented modification operation, order variety and correct order or protective-leg identifier for the specific order type. Establish those details from authoritative broker evidence rather than assuming that a regular-order modification applies to a cover order. Update local stop state only after the broker confirms the modification; if the result is ambiguous, reconcile the broker's actual order state before treating the stop as moved." | 1959 |
| B07-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B07, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider rebuilding or recovering position-management state only from data that belongs to the relevant trade and validating it against the trade's current status and independently established broker position and order state before management resumes. Missing or invalid market data must remain explicitly unavailable, not be converted into a valid-looking price such as 0.0. Recovery should record actionable reconciliation state rather than relying only on log messages. A failure while recovering one trade should be contained and reported without leaving other trades in an unknown partial state. Start-up, shutdown and exit processing should be coordinated so that a trade closure cannot be missed during a lifecycle transition." | 1963 |
| B07-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B07, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider enforcing one authoritative, concurrency-safe update sequence for each trade's protective state. Older asynchronous confirmations must never overwrite a newer protective state. Broker state, persisted state and in-memory state should be separately identifiable and reconciled when an update or database write fails. State changes should use expected-state or version checks and verify the affected record count. Cleanup should remove state only when the trade is established to be finished under a defined rule. Shutdown should either complete in-flight changes safely or leave enough durable information for reconciliation." | 1964 |
| B07-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B07, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider classifying broker responses using structured, documented response information wherever available, rather than loose text matching. A protective process should stop only when the relevant broker order is established to be terminal; an ambiguous or transient failure must not silently remove tracking. Each broker operation should have one clear rate-limiting owner, and the same failure should be handled consistently wherever it occurs. Repeated failures or inability to maintain protection should create a deduplicated, actionable operator alert and a durable reconciliation state, rather than only a log line or an unbounded retry." | 1965 |
| B07-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B07, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider keeping code and configuration unambiguous: remove unused imports and constants, and define each operational limit in one authoritative configuration location that the executing code actually reads. Comments, names and documentation should not imply a fixed rule when the effective rule is configurable." | 1966 |
| B08-TG1 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B08, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Before any protective component is included in a future system, make an explicit decision whether that capability is required. Every included component must have a defined owner, an explicit start-up path, verified access to its required data, and an observable health state. A component that is not approved for use must not be represented as active or wired. Test the complete registration and data path end to end. Whether breakeven advancement or a separate stop-loss breach backup is wanted remains a Phase 2 decision." | 1970 |
| B08-TG2 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B08, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Any future stop-advancement capability must use price data belonging to the specific position and identify the correct broker-side protective order using authoritative order identity and status. Validate all configuration values and their relationships before use. Read the current protective level and never move a stop backwards or to a level that creates a loss when described as breakeven. Handle broker refusals and ambiguous outcomes explicitly; retries must be bounded and must not block a shared market-data or execution thread. Alerts must state only broker and system states that have actually been verified." | 1971 |
| B08-TG3 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B08, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Any future protection-monitoring capability must determine whether a position is unprotected from reconciled, broker-confirmed protection state, including protection embedded in a cover order, rather than from an incomplete list of local statuses. Its emergency-action state must be durable and idempotent across restarts, and must distinguish an action detected, submitted, accepted, rejected or filled so that failures can be retried safely without duplicate exits. The monitor must run outside critical market-data consumer threads, with bounded work, isolated errors and an observable health state." | 1972 |
| B08-TG4 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B08, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Any future emergency-exit path must report each stage truthfully: breach detected, exit request submitted, broker accepted or rejected, and position exit confirmed. Do not report an exit as fired or completed before the broker outcome establishes that fact. Store the exact order parameters and broker identifiers actually sent and returned. Update trade exit fields only from confirmed execution/fill evidence, not merely from detecting a breach or submitting an order. Failed actions and failed persistence must produce clear, actionable alerts." | 1973 |
| B08-TG5 | ChatGPT's recommendation for the group on Claude's answer sheet, batch B08, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "Any future position-management system must have one explicit, authoritative coordination mechanism for protective orders and exits on each position. Every component that can modify protection or initiate an exit must check the current position state, outstanding orders and ownership/authority before acting. Transitions between normal protection, trailing, emergency handling, reconciliation, kill handling and end-of-day square-off must be coordinated, serialized where necessary, and recorded so that competing paths cannot create duplicate or conflicting exits." | 1974 |
| B09-TG1 | ChatGPT's recommendation for group B09-TG1 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "component lifecycle truth, registration and operational visibility." | 1980 to 1981 (2 lines, the same quotation) |
| B09-TG2 | ChatGPT's recommendation for group B09-TG2 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "safe exit coordination, current trade state, broker cancellation outcomes and session/kill-state checks." | 1982 to 1983 (2 lines, the same quotation) |
| B09-TG3 | ChatGPT's recommendation for group B09-TG3 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "flatten-order quantity, price, broker constraints and authoritative position state." | 1984 to 1986 (3 lines, the same quotation) |
| B09-TG4 | ChatGPT's recommendation for group B09-TG4 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "durable exit tracking, close outcome, alert accuracy and failure handling." | 1987 to 1990 (4 lines, the same quotation) |
| B10-TG1 | ChatGPT's recommendation for group B10-TG1 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "stop-order identity, trail comparison and safe price modification." | 1994 to 1996 (3 lines, the same quotation) |
| B10-TG2 | ChatGPT's recommendation for group B10-TG2 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "configuration, candle provenance and zone-data integrity for trailing decisions." | 1997 to 1999 (3 lines, the same quotation) |
| B10-TG3 | ChatGPT's recommendation for group B10-TG3 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "bounded housekeeping and truthful component messages." | 2000 to 2001 (2 lines, the same quotation) |
| B11-TG1 | ChatGPT's recommendation for group B11-TG1 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "terminal/partial exit outcomes, unprotected positions, failed close processing and recovery." | 2005 to 2008 (4 lines, the same quotation) |
| B11-TG2 | ChatGPT's recommendation for group B11-TG2 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "broker-reported fill facts, persisted order-fill records and explicit marking of estimates." | 2009 to 2010 (2 lines, the same quotation) |
| B11-TG3 | ChatGPT's recommendation for group B11-TG3 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "direction-correct costs, entry-price integrity and partial-fill accounting." | 2011 to 2013 (3 lines, the same quotation) |
| B12-TG1 | ChatGPT's recommendation for group B12-TG1 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "post-close OCO cleanup, late fills, state-copy consistency and read-back reliability." | 2017 to 2020 (4 lines, the same quotation) |
| B12-TG2 | ChatGPT's recommendation for group B12-TG2 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "restart recovery and operator visibility for trades left open." | 2021 to 2022 (2 lines, the same quotation) |
| B12-TG3 | ChatGPT's recommendation for group B12-TG3 on Claude's answer sheet, part AU4, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "accurate and complete close-related operational text." | 2023 to 2025 (3 lines, the same quotation) |
| B13-TG1 | ChatGPT's recommendation for group B13-TG1 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should validate every protective-order price after all calculations and tick rounding, including positivity, trigger/limit relationship, tick alignment and applicable broker constraints, before sending it. Placement outcomes should be classified by the actual failure condition, distinguishing local validation failure, broker rejection, and an ambiguous broker outcome. A single documented policy should govern retry, alternative protection, emergency exit and trading stop; the handling must not depend on which component happened to detect the same condition." | 2031 to 2032 (2 lines, the same quotation) |
| B13-TG2 | ChatGPT's recommendation for group B13-TG2 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should have one authoritative, product-aware protection policy that every entry, retry, recovery and alternative-order route must consult. No route should be able to place intraday-style protection for a delivery position. Each route should explicitly establish whether it is reachable under the approved configuration, and tests should cover both normal wiring and any supported restored or exceptional state." | 2033 to 2034 (2 lines, the same quotation) |
| B13-TG3 | ChatGPT's recommendation for group B13-TG3 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should keep broker acknowledgement, durable local persistence and protection verification as separate facts. A protection should not be marked verified merely because the broker call returned or because a local write was attempted. Broker identifiers and responses should be validated; record updates should be conditional on the expected current state; and any failed persistence or verification should be visible and recoverable through a defined reconciliation process." | 2035 to 2037 (3 lines, the same quotation) |
| B14-TG1 | ChatGPT's recommendation for group B14-TG1 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should distinguish a valid empty broker response from a failed, incomplete or ambiguous read, and should never treat unavailable data as proof that no order or holding exists. It should reconcile each protection against the actual broker-side legs, prices, quantities and status, and against the quantity attributable to that system trade. Shares held outside the trade should not silently change the trade's protection quantity. Broker statuses should be explicitly mapped and preserved, and a GTT should be called healthy only after the relevant checks have succeeded." | 2041 to 2044 (4 lines, the same quotation) |
| B14-TG2 | ChatGPT's recommendation for group B14-TG2 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should coordinate all lifecycle actions for one trade's protection so that placement, modification, adoption, monitoring, cancellation and closure cannot race as independent operations. State changes should be conditional on the expected prior state, with stale or repeated operations rejected or reconciled rather than allowed to overwrite newer state. The complete read-act-record sequence should have a defined concurrency boundary, supported by race and interleaving tests." | 2045 to 2046 (2 lines, the same quotation) |
| B14-TG3 | ChatGPT's recommendation for group B14-TG3 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should treat adoption as a controlled reconciliation operation that updates every relevant representation of protection state, including durable records and any in-memory working state. An adopted GTT should be checked against the current position before it is treated as verified. If the broker state cannot be read, the adoption step should be recorded as incomplete and visibly escalated; dependent checks should not proceed on the assumption that adoption succeeded." | 2047 to 2048 (2 lines, the same quotation) |
| B14-TG4 | ChatGPT's recommendation for group B14-TG4 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should isolate processing by trade or protection record so that one malformed broker response or one processing exception does not prevent other positions from being checked. An anomaly should create a tracked state with controlled alert de-duplication and escalation, rather than repeating the same alert indefinitely or silently ceasing checks. A position requiring attention should remain visible and monitored under an explicit safe policy until the condition is resolved." | 2049 to 2050 (2 lines, the same quotation) |
| B15-TG1 | ChatGPT's recommendation for group B15-TG1 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should record separately who or what caused a close and how the exit was executed. These fields should be based on evidence of the actual order or fill, not inferred merely from a flat holding or the presence of a resting GTT. A position closed outside the system should be classified and communicated as an external close unless evidence establishes that a system-owned exit leg caused it." | 2054 to 2055 (2 lines, the same quotation) |
| B15-TG2 | ChatGPT's recommendation for group B15-TG2 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should account for exits from the actual fills attributable to the trade, recording each filled quantity, price, time, order and source. Partial exits should be booked as they occur, not retrospectively priced as one whole-position exit. The close workflow should be recoverable and idempotent across every step, including status change, capital release, financial booking, publication and protection-record cleanup. Alerts should report only the steps confirmed as completed." | 2056 to 2058 (3 lines, the same quotation) |
| B15-TG3 | ChatGPT's recommendation for group B15-TG3 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should maintain continuous ownership and monitoring of a position while its protection is being replaced. A replacement should be based on a fresh, reconciled view of the broker's live GTTs and the current holding, not stale queued quantities or fired trigger values. The transition should avoid both an unprotected gap and unintended duplicate live protection; the old protection should be retired only when the replacement state is safely established. If replacement fails, the position should remain visibly flagged and subject to an explicit monitoring and escalation policy." | 2059 to 2060 (2 lines, the same quotation) |
| B15-TG4 | ChatGPT's recommendation for group B15-TG4 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should define a complete review-flag lifecycle: what sets the flag, who or what may clear it, which evidence permits clearing, and what checks resume afterwards. A flagged position should remain visible and should not silently disappear from protection monitoring or reconciliation. Alerts should state the actual broker outcome, distinguishing an order found, a cancellation attempted, a cancellation confirmed, a failed cancellation and no order found." | 2061 to 2062 (2 lines, the same quotation) |
| B15-TG5 | ChatGPT's recommendation for group B15-TG5 on Claude's answer sheet, part AU5, Revision 1, from ChatGPT's review of 18-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should make pending protective work durable across restarts, including retries and queued replacement actions. Start-up should reconcile durable trade state with broker orders and current holdings before normal monitoring resumes. In-memory caches should be rebuildable views rather than the only record of pending work. A failed rebuild, lost or expired retry, or unresolved protection state should be explicitly recorded and escalated. This does not answer or close P7-S130; that earlier question remains OPEN." | 2063 |
| B16-TG1 | ChatGPT's recommendation for group B16-TG1 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider having one authoritative definition for each stored-record rule, including the permitted number of records and the allowed values of each field. The definition should be reflected consistently in configuration, code, schema constraints and readers, with validation where it can be enforced. The treatment must not choose whether the legacy innings cap was meant to be 3 or 1 to 5, or whether an open inning was meant to use NULL or a literal value; AU6-Q1 and the legacy evidence remain separate from this future-system consideration." | 2069 to 2070 (2 lines, the same quotation) |
| B16-TG2 | ChatGPT's recommendation for group B16-TG2 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider making each record close a conditional, atomic operation that succeeds only while the record is still open. A second close should not overwrite the first result or generate a duplicate close notification. The concurrency model for tick, end-of-day and other event handlers should be explicit, and locks needed by trading paths should not be held across slow database writes or other blocking I/O. The exact transaction, locking and event-ordering approach is for Phase 2." | 2071 to 2072 (2 lines, the same quotation) |
| B16-TG3 | ChatGPT's recommendation for group B16-TG3 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider giving every failed record write a real, defined recovery path, with a durable pending state until the record is successfully resolved. End-of-day processing or shutdown should not discard an unresolved record from working state while its stored row remains open. Any component that needs live prices should have an explicit, verified price subscription or source. If a current price is unavailable, the system should mark the result as unavailable or as a clearly identified fallback, record the reason, and avoid presenting an entry-price fallback as a genuine market outcome. This consideration does not answer AU6-Q2 or AU6-Q3." | 2073 to 2074 (2 lines, the same quotation) |
| B16-TG4 | ChatGPT's recommendation for group B16-TG4 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider separating trading-day state from process-lifetime state. State that is meant to reset each trading day should be explicitly keyed to the trading date and reset by a defined day-boundary transition. At startup, the system should identify records left open by a previous process and apply a documented recovery or reconciliation rule. A restart must not silently abandon records or leave them permanently open. Whether a future simulation component is required remains undecided." | 2075 to 2076 (2 lines, the same quotation) |
| B17-TG1 | ChatGPT's recommendation for group B17-TG1 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "If a future system includes simulation or shadow measurement, it should consider using the same authoritative price derivation and instrument rules as the corresponding real trading path. This includes the strategy's actual stop and target calculation, recalculation from the actual entry fill where applicable, instrument tick-size rounding, and the correct executable side of the market for stop and exit evaluation. A simulation should not silently substitute a simplified formula, an unavailable bid/ask value or an off-tick threshold. If the required market data or calculation is unavailable, the result should be marked unavailable or explicitly qualified rather than reported as comparable to a real trade. This does not decide whether the future system will contain a shadow tracker." | 2080 to 2082 (3 lines, the same quotation) |
| B17-TG2 | ChatGPT's recommendation for group B17-TG2 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider isolating each live-data consumer so that one consumer's exception, database operation, notification or slow processing cannot drop or delay another consumer's data. In particular, candle processing and any protective, exit or retry operation must not wait behind simulation or other non-trading work. Critical trading work should have its own execution path and scheduling priority, with bounded queues and observable failure handling. A per-callback exception handler alone is not enough if callbacks still share one serial consumer thread." | 2083 to 2084 (2 lines, the same quotation) |
| B17-TG3 | ChatGPT's recommendation for group B17-TG3 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider validating component registries and descriptive references against the actual source, preferably without relying on fragile manually maintained line numbers. Stored timestamps should use one defined timezone-aware format, and parsing failures should remain explicitly unknown and be logged rather than replaced with the current time. Operator alerts should have a single documented content contract and tests that verify the actual message includes the required fields. Alert content must report established values and must not imply a value was observed when it was substituted." | 2085 to 2087 (3 lines, the same quotation) |
| B18-TG1 | ChatGPT's recommendation for group B18-TG1 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider making the record-keeping layer's data quality explicit without allowing it to interfere with trading. Every enrichment, quote read, trade read and write failure should be counted, logged and reflected in the affected record's completeness or quality status. Valid fields already obtained should not be discarded merely to force an all-or-nothing row; instead, partial enrichment should be identified as partial. Every stored value should retain its provenance, distinguishing a broker-reported value from a calculated, substituted, estimated or default value. A substituted value must never be represented as an unqualified raw broker fact. Recording failures must remain non-blocking for order execution." | 2091 to 2093 (3 lines, the same quotation) |
| B18-TG2 | ChatGPT's recommendation for group B18-TG2 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider protecting risk-critical broker operations from competition with analytics and record-keeping calls. Broker operations should be mapped to the correct rate-limit category, and the system should use an explicit priority policy that reserves capacity for protective, cancellation and exit work before non-critical quote collection or measurement. Non-critical recorder reads should be bounded, deferred or skipped safely when capacity is constrained, with the omission recorded. Do not assume that separate local token buckets create separate broker-side quotas: the design must respect the broker's actual rate-limit scope and must not allow recorder traffic to consume capacity reserved for critical trading operations." | 2094 to 2095 (2 lines, the same quotation) |
| B18-TG3 | ChatGPT's recommendation for group B18-TG3 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider an event-delivery design in which a failure in a non-trading subscriber cannot prevent a critical trading handler from processing an order or fill. Fill events should be complete and consistently delivered for full fills and partial fills that later terminate. Record delivery should be durable or recoverable across process restarts, with acknowledgement, retry and idempotency so that a repeated event cannot create duplicate records. Graceful shutdown should stop new work and drain or persist pending record events; an explicit shutdown call alone cannot protect events from an abnormal process or machine failure." | 2096 to 2098 (3 lines, the same quotation) |
| B19-TG1 | ChatGPT's recommendation for group B19-TG1 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider giving every stored slippage field one precise, documented meaning and calculation basis, and keeping that meaning consistent between the schema, writer, reader and analysis. Zero must remain a valid numeric value and must be distinguishable from NULL or unavailable; non-finite values should be rejected or explicitly marked. The data model should distinguish signal-time theoretical prices from the prices actually placed or active at the broker, and measure execution slippage against the relevant actual order price. It should preserve the original and recalculated prices separately where both are useful. Event time, broker time and record capture time should not be conflated. The intended basis for the legacy damage figure remains AU6-Q4 and is not answered by this consideration." | 2102 to 2104 (3 lines, the same quotation) |
| B19-TG2 | ChatGPT's recommendation for group B19-TG2 on Claude's answer sheet, part AU6, Revision 1, from ChatGPT's review of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "The future system should consider establishing one authoritative trade and order record, with other records linked to it through stable, explicitly defined identifiers. Database constraints and idempotent writes should prevent duplicate records and inconsistent relationships when an event is replayed. Related records should use consistent definitions for exit price, exit reason, price band and timestamps, while preserving the source and meaning of each value. Every table that is written should have a stated purpose, owner and reader; unused tables or columns should not be maintained without a justified purpose. Reconciliation should identify and expose differences between records rather than silently selecting one version." | 2105 to 2107 (3 lines, the same quotation) |
| B20-TG1 | ChatGPT's recommendation for group B20-TG1 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should have one consistent, conditional rule for changing a trade’s status, and all exit paths should use a shared per-trade coordination mechanism so that two paths cannot independently place or close orders for the same position. The coordination must be safe under concurrent fills, retries, emergency exits and broker callbacks. The detailed mechanism and ownership model should be decided during Phase 2, not assumed here." | 2113 to 2114 (2 lines, the same quotation) |
| B20-TG2 | ChatGPT's recommendation for group B20-TG2 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should be able to recover every broker order and fill across a process stop or restart. It should maintain a durable relationship between the system’s order intent, the broker’s order identity and the trade, and reconcile broker state at start-up. An entry that fills after restart must not be silently discarded: it must be recognised, protected through an authorised process, or raised as an urgent operator exception. Recovery and duplicate handling should be idempotent. The exact workflow remains for Phase 2." | 2115 to 2116 (2 lines, the same quotation) |
| B20-TG3 | ChatGPT's recommendation for group B20-TG3 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should treat start-up and shutdown as controlled lifecycle transitions. A failure during start-up should not leave a partially running set of workers without an orderly stop. During shutdown, sources of new work should be quiesced or their outstanding work durably handed off before the workers responsible for protection and exits are stopped. A shutdown-related cancellation or rate-limit abort must be distinguishable from a genuine failure to protect a position. The precise sequencing and ownership are Phase 2 design matters." | 2117 to 2119 (3 lines, the same quotation) |
| B20-TG4 | ChatGPT's recommendation for group B20-TG4 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should define an operator-alerting path for failures that can leave a position unprotected, an order untracked or a trade unclosed. A log entry alone should not be treated as sufficient operator notification for a critical failure. Alert delivery must not delay or block protective and exit handling, and the documented alert route must match the actual delivery mechanism." | 2120 |
| B21-TG1 | ChatGPT's recommendation for group B21-TG1 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should define shared, authoritative meanings for trade states, live/terminal/exit-in-progress sets and order types. Every component that creates, checks, reconciles or closes an order or trade should use the same definitions, constrained by the values the database actually permits. This should prevent one component from writing a state or order type that another component’s guard or close logic fails to recognise. The exact shared contract and transition rules belong to Phase 2." | 2124 to 2126 (3 lines, the same quotation) |
| B21-TG2 | ChatGPT's recommendation for group B21-TG2 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should have a clearly assigned owner for restoring the complete protective state after recovery or a partial close. A target retry should not clear its pending work merely because a required stop or other precondition is not ready yet. The recovery process should confirm that both required protective legs are in place, or raise a durable exception for operator action. Cancellation of one protective leg should have an explicit, verified path for restoring the required protection." | 2127 to 2128 (2 lines, the same quotation) |
| B21-TG3 | ChatGPT's recommendation for group B21-TG3 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should validate prices and instrument tick values at the point they enter the order and exit workflows. Values should be finite and valid for the instrument; missing or invalid market data should follow one explicit safety rule rather than being silently accepted or replaced by an unexplained generic tick. All relevant paths should use one approved tick-rounding implementation. The handling of invalid data and the fallback policy must be decided in Phase 2." | 2129 to 2130 (2 lines, the same quotation) |
| B21-TG4 | ChatGPT's recommendation for group B21-TG4 on Claude's answer sheet, part AU7, Revision 1, from ChatGPT's corrected recommendations of 19-Dec-2026, word for word, the same on each line of the group; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; a Phase 2 input, not a design decision | "A future system should define authoritative, trade-specific sources for open quantity, product and trading intent. Before placing or resizing protection or an exit, the system should reconcile its trade quantity with the appropriate broker position without accidentally mixing products or unrelated positions. Costs and capital release should follow the trade’s recorded product and intent, not whichever exit path happened to close it. The source-of-truth and reconciliation rules must be explicitly designed in Phase 2." | 2131 to 2132 (2 lines, the same quotation) |

Source: raw/L14_treatments.txt, table L14_RECOMMENDATIONS; section 25, row l14_treatments.py.

Some batch paragraphs record, for the batch as a whole, what was accepted beyond the group recommendations, or what by Rama's confirmation of the read-back is not recorded. The table gives each such passage as written (l14_treatments.py; 8 passages).

| Paragraph | AFR line | Recorded for the batch, beyond the group recommendations, as written |
|---|---|---|
| Batch B05 | 1947 | The twelve safeguards of the briefing's section 5, accepted by Rama, are recorded for the batch as a whole, by their titles in the briefing: "1. ONE OWNER FOR EACH CLOSE"; "2. POSITION SCOPE MUST BE EXPLICIT"; "3. UNKNOWN IS NOT FLAT"; "4. ORDER ACKNOWLEDGEMENT MUST BE TRACKED"; "5. CANCEL REQUEST IS NOT CANCEL CONFIRMATION"; "6. DO NOT REMOVE PROTECTION WITHOUT A SAFE PLAN"; "7. VALIDATE PRICE AND ORDER PARAMETERS"; "8. EMERGENCY ESCALATION MUST SURVIVE AN INTERNAL ERROR"; "9. ACCEPTED, RECORDED AND MONITORED ARE SEPARATE"; "10. ALERT EVERY MATERIAL OUTCOME"; "11. KEEP AN ACCURATE AUDIT TRAIL"; "12. TEST FAILURE SEQUENCES, NOT JUST HAPPY PATHS"; CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only; Claude assigns none to a finding or a group. |
| Batch B06 | 1954 | His four "accepted recommendation areas", recorded for the batch as his summary of the same four recommendations: "1. TG1 - Establish a clear and testable source of truth for global and per-strategy trailing settings; report the actual status applied to each trade; validate instrument identity before registration; and provide clear failure reporting."; "2. TG2 - Validate market prices and calculations; confirm favourable movement; check the proposed stop against current market price and the approved protective-side rule; use precision-safe calculations; isolate failures; and preserve the last broker-confirmed protection."; "3. TG3 - Use one authoritative tick-size source and shared validation/rounding policy; define fallback behaviour; reject invalid tick sizes; and either implement volume-dependent logic properly in a future approved design or keep it explicitly inactive with accurate documentation."; "4. TG4 - Use the broker-documented modification operation, order variety and correct order/protective-leg identifier; update local state only after broker confirmation; and reconcile ambiguous outcomes.". |
| Batch B06 | 1954 | ChatGPT's briefing, with its explanations, illustrative examples and its fifteen consolidated future-system safeguards, is kept unchanged as working material outside the repository (D-17); by Rama's confirmation of the read-back the fifteen safeguards are not recorded |
| Batch B08 | 1968 | ChatGPT's briefing, with its explanations, illustrative examples and its eleven combined future-system principles, is kept unchanged as working material outside the repository (D-17); by Rama's confirmation of the read-back the eleven principles are not recorded |
| Part AU4 | 1976 | ChatGPT's briefing, with its explanations, illustrative examples, its future-system considerations for the five questions and the reading, and its longer lists for each group, is kept unchanged as working material outside the repository (D-17); by Rama's confirmation of the read-back those are not recorded |
| Part AU5 | 2027 | ChatGPT's briefing, with its explanations, illustrative examples, its future-system suggestions for each finding and its notes on the questions and readings, is kept unchanged as working material outside the repository (D-17); by Rama's confirmation of the read-back those are not recorded |
| Part AU6 | 2065 | ChatGPT's answer guide, with its plain-English notes, illustrative examples, its future-system considerations for each question and group and its list of boundaries, is kept unchanged as working material outside the repository (D-17); by Rama's confirmation of the read-back those are not recorded |
| Part AU7 | 2109 | ChatGPT's answer guide, with its plain-English notes, illustrative market examples, its future-system suggestions for each question and group and its governance notes, is kept unchanged as working material outside the repository (D-17); by Rama's confirmation of the read-back those are not recorded |

Source: raw/L14_treatments.txt, table L14_BATCH_NOTES; section 25, row l14_treatments.py.

### 18.3 The B22 suggestions (Phase 2 investigation inputs only)

Batch B22 raised no ISSUE finding and has no treatment group (OIR line 6576). ChatGPT's future-system suggestions in its B22 answer guide were accepted by Rama "as Phase 2 investigation inputs only, not approved V2 requirements, architecture, design or implementation", and are quoted in A11-75, A11-76 and A11-83 (OIR line 6576). l14_treatments.py finds part (4), "Phase 2 investigation inputs", in the Resolution of exactly these three entries among A11-62 to A11-83 (3 entries). Each is given below as written.

| Entry | Resolution, part (4), as written | OIR line |
|---|---|---|
| A11-75 | (4) Phase 2 investigation inputs (ChatGPT's answer guide of 19-Dec-2026, accepted by Rama; in his words, "I accept ChatGPT's future-system suggestions in the answer guide as inputs to be carried forward for Phase 2 investigation." "My acceptance does not decide the eventual design or technical mechanism. Do not treat any legacy implementation as automatically suitable for V2. Those matters remain subject to the authorised Phase 2 process, design review and my explicit approval."; recorded under his label, "Accepted as Phase 2 investigation inputs only - not approved V2 requirements, architecture, design or implementation."): B7, "When Phase 2 begins, consider defining which operational events require an operator alert, how delivery is confirmed, what happens on notification failure, and how an undelivered critical alert is surfaced. Logging alone should not be assumed to equal operator notification. This is not an approved V2 requirement or design." It is not a requirement, a design decision or an approval for V2; it establishes no legacy intent, changes no finding, and authorises no legacy-system change or development. The guide, with its explanations and illustrative market examples, is kept unchanged as working material outside the repository (D-17). | 7789 |
| A11-76 | (4) Phase 2 investigation inputs (ChatGPT's answer guide of 19-Dec-2026, accepted by Rama; in his words, "I accept ChatGPT's future-system suggestions in the answer guide as inputs to be carried forward for Phase 2 investigation." "My acceptance does not decide the eventual design or technical mechanism. Do not treat any legacy implementation as automatically suitable for V2. Those matters remain subject to the authorised Phase 2 process, design review and my explicit approval."; recorded under his label, "Accepted as Phase 2 investigation inputs only - not approved V2 requirements, architecture, design or implementation."): the guide's section 8, "Potential Phase 2 investigation inputs from the substantive technical observations include: 1. Restart and broker reconciliation: Investigate what happens when a broker order fills while the application is restarting or disconnected. Establish how the new system will know which trade and order the fill belongs to, and how protection status is verified. Do not assume the legacy recovery mechanism is correct. 2. Protective-order timeouts: Investigate ambiguous broker responses. A timeout does not prove that an order was rejected. Research how to reconcile broker order state before retrying, so duplicate orders are not created. 3. Market-data and price validation: Investigate NaN, positive/negative infinity, stale prices, missing prices, invalid tick sizes and instrument-specific price increments. Decide through Phase 2 design what data is acceptable and what action follows invalid data. 4. Alerts and operator awareness: Investigate which events need operator notification, how successful delivery is known, and how failed notification is surfaced. A log entry is not the same as an alert received by the operator. 5. Kill switch and existing positions: Investigate separately the authority to block new entries and the responsibility to manage, protect or exit existing positions. Do not assume that a kill switch should disable all order activity. 6. Ownership and lifecycle: During Phase 2, define clear ownership for trade state, order state, position quantity, capital reservation, protection and recovery. The exact architecture and mechanisms remain undecided. 7. Evidence and test discipline: Require traceable source evidence, tests for failure branches and restart/timeout edge cases, and clear separation between verified facts, interpretation and unknowns. These are investigation topics only. They are not approved requirements, architecture, design or implementation instructions. The Phase 2 process must assess them against the complete Phase 1 findings and Rama's decisions. No legacy behaviour is automatically carried forward."; and its suggestions for B8 to B20, B8: "Suggestion: keep source lists traceable and distinguish "fact is correct" from "evidence list is complete"."; B9: "Suggestion: in Phase 2, investigate restart recovery and broker-order reconciliation as a separate system-level concern. Do not assume the legacy mechanism should be copied."; B10: "Suggestion: Phase 2 should explicitly examine the difference between blocking new risk and managing existing risk. No design is approved now."; B11: "Suggestion: Phase 2 should investigate timeout ambiguity, broker-side order lookup, idempotency and escalation. This is a research input only."; B12: "Suggestion: future evidence indexes should be navigation aids, not treated as complete proof. The underlying evidence remains authoritative."; B13: "Suggestion: Phase 2 should examine finite-number validation, instrument tick-size validation and explicit invalid-market-data handling. Do not reuse legacy code without fresh requirements and evidence."; B14: "Suggestion: use exact quotations for decision-critical handoffs, or clearly mark summaries as summaries and point to the complete source."; B15: "Suggestion: validate line references and source hashes when preparing technical records."; B16: "Suggestion: future architecture records should distinguish module ownership, dependency and responsibility."; B17: "Suggestion: distinguish theoretical language-level failure from a failure reachable through the actual validated input path."; B18: "Suggestion: evidence reviews should check the full control path, not only the most visible statement."; B19: "Suggestion: future records should use explicit terms for source owner, runtime consumer and dependency."; B20: "Suggestion: Treat existing technical records as historical descriptive material, not as proof that every described behaviour is true at the baseline. In Phase 2, build fresh evidence for any behaviour that matters to the new system. Do not copy legacy implementation choices just because a legacy document describes them." They are not requirements, design decisions or approvals for V2; they establish no legacy intent, change no finding, and authorise no legacy-system change or development. The guide, with its explanations and illustrative market examples, is kept unchanged as working material outside the repository (D-17). | 7804 |
| A11-83 | (4) Phase 2 investigation inputs (ChatGPT's answer guide of 19-Dec-2026, accepted by Rama; in his words, "I accept ChatGPT's future-system suggestions in the answer guide as inputs to be carried forward for Phase 2 investigation." "My acceptance does not decide the eventual design or technical mechanism. Do not treat any legacy implementation as automatically suitable for V2. Those matters remain subject to the authorised Phase 2 process, design review and my explicit approval."; recorded under his label, "Accepted as Phase 2 investigation inputs only - not approved V2 requirements, architecture, design or implementation."): F2, "A preventive control should have a defined scope, tested allow/deny cases, a clear owner and a safe exception process. It should be tested without silently changing the current environment. This is a governance/process consideration, not a V2 trading-system feature." It is not a requirement, a design decision or an approval for V2; it establishes no legacy intent, changes no finding, and authorises no legacy-system change or development. The guide, with its explanations and illustrative market examples, is kept unchanged as working material outside the repository (D-17). | 7909 |

Source: raw/L14_treatments.txt, table L14_B22; section 25, row l14_treatments.py.

---

# PART D — UNRESOLVED OPEN ITEMS

## 19. Questions and readings OPEN

Open Issues Register entries A11-01 to A11-61 hold every question and reading that Rama answered OPEN in batches B00 to B21. Counted by l07_oir.py from the register's A11 section (OIR lines 6572 to 7940): 61 entries (unit: entries), each once, in order.

By kind, as the summary row's "AUDIT IDs" cell opens (unit: entries):

| Kind | Entries |
|---|---|
| STUDY item | 5: A11-01 to A11-05 |
| AUDIT intent question | 42 |
| AUDIT confirmation question | 5: A11-23, A11-24, A11-27, A11-28, A11-29 |
| AUDIT contested KNOWN DEFECT reading | 5: A11-16, A11-17, A11-36, A11-44, A11-45 |
| AUDIT recall question | 4: A11-50, A11-51, A11-52, A11-57 |

The entries' heading labels give the same groups when the intent and confirmation questions are taken together (47).

The status as recorded:

- The summary Status cell of all 61 entries (61 of 61) says "Rama answered OPEN".
- The opening of each entry's own Status row (to the first ";" or ":") reads:
  - "OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026)": 5 (A11-01 to A11-05);
  - "History": 47;
  - "Reading": 5;
  - "Recollection": 4.

The three STUDY items behind A11-01 to A11-05 (P7-S129, P7-S130 and P7-S132 with SQ1 to SQ3) stay OPEN FOR RAMA. No topic is assigned and no Decision Register entry is made (OIR line 6576). Each contested reading answered OPEN "leaves the AUDIT's KNOWN DEFECT position as it is (contested, none given)" (OIR line 6576).

| Entry | Kind (as the summary row names it) | Batch, label (heading) | Subject (heading) | Records named in the summary row | Status (summary table) | OIR line of the entry |
|---|---|---|---|---|---|---|
| A11-01 | STUDY item | B00, item 1 | whether any documented option can make a delivery trade use the cover-order route (P7-S129) | GT-03 | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved | 6666 |
| A11-02 | STUDY item | B00, item 2 | a delivery trade lost from the memory-only exit-retry queue at a stop (P7-S130) | GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47, GT-51, LC-03, LC-06, RQ-27 | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved | 6681 |
| A11-03 | STUDY item | B00, item 3 | exits that A12 places, and who follows how such trades are closed (P7-S132 SQ1) | LC-11, XF-48 | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved | 6696 |
| A11-04 | STUDY item | B00, item 4 | the rate-limit route in the shutdown window (P7-S132 SQ2) | FP-02, LC-07, RQ-29 | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved | 6711 |
| A11-05 | STUDY item | B00, item 5 | an exception in the exit-fill handler, and the fill that is not delivered again (P7-S132 SQ3) | XF-18, XF-32 | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved | 6726 |
| A11-06 | AUDIT intent question | B01, Q-01a | a target that fails with an unexpected error after the stop-loss was accepted | FP-01, FP-02 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-01 and FP-02: T1, agreed (Audit Findings Register) | 6741 |
| A11-07 | AUDIT intent question | B01, Q-01b | whether the accepted stop-loss was meant to be cancelled before a flatten | FP-01, FP-02 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-01 and FP-02: T1, agreed (Audit Findings Register) | 6756 |
| A11-08 | AUDIT intent question | B01, Q-03a | protective orders placed but not watched (tracking fails) | FP-06 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-06: T1, agreed (Audit Findings Register) | 6771 |
| A11-09 | AUDIT intent question | B01, Q-03b | whether a stop for unrecorded or unwatched protective orders was meant to flatten first | FP-06, FP-07 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-06 and FP-07: T1, agreed (Audit Findings Register) | 6786 |
| A11-10 | AUDIT intent question | B01, Q-05 | a failed target on the cover-order route: a breach, or a missed target | FP-19 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-19: T1, agreed (Audit Findings Register) | 6801 |
| A11-11 | AUDIT intent question | B01, Q-07 | a timed-out protective order: a rejection, or an unknown outcome to check with the broker | FP-40 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-40: T1, agreed (Audit Findings Register) | 6816 |
| A11-12 | AUDIT intent question | B02, Q-02 | what the "exits verified" mark was meant to prove | FP-03, FP-04, FP-15 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-04, FP-15 and FP-03: T1, agreed (Audit Findings Register) | 6831 |
| A11-13 | AUDIT intent question | B02, Q-06 | whether a hard kill was meant to block the stop-loss and target of a fill | FP-36 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of FP-36: T1, agreed (Audit Findings Register) | 6846 |
| A11-14 | AUDIT intent question | B03, D-01 | whether the target retry was meant to place targets during a soft kill | RQ-01 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-01: T1, agreed (Audit Findings Register) | 6861 |
| A11-15 | AUDIT intent question | B03, D-02 | which market calendar the target retry was meant to follow | RQ-02 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-02: T1, agreed (Audit Findings Register) | 6876 |
| A11-16 | AUDIT contested KNOWN DEFECT reading | B03, R-1 | the contested reading of "NEVER raises" (record RQ-06) | RQ-06 | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-06: T1, agreed (Audit Findings Register) | 6891 |
| A11-17 | AUDIT contested KNOWN DEFECT reading | B03, R-2 | the contested reading of the stored-price comment (record RQ-26) | RQ-26 | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-26: T1, agreed (Audit Findings Register) | 6906 |
| A11-18 | AUDIT intent question | B04, D-03 | whether protective exit orders were meant to be placed during a hard kill | RQ-13 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-13: T1, agreed (Audit Findings Register) | 6921 |
| A11-19 | AUDIT intent question | B04, D-05 | whether the exit retry queue was meant to survive a restart | RQ-27 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-27: T1, agreed (Audit Findings Register) | 6936 |
| A11-20 | AUDIT intent question | B05, D-04 | what quantity an emergency exit was meant to close | RQ-16 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-16: T1, agreed (Audit Findings Register) | 6951 |
| A11-21 | AUDIT intent question | B05, D-06 | which exit reason an emergency exit's fill was meant to be stored with | RQ-21 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of RQ-21: T1, agreed (Audit Findings Register) | 6966 |
| A11-22 | AUDIT intent question | B06, Q1 | whether the system switch smart_tgt.enabled was meant to turn the trail off | SB-01 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of SB-01: T1, agreed (Audit Findings Register) | 6981 |
| A11-23 | AUDIT confirmation question | B06, Q2a | whether the 24-Jul-2026 closure of the exits work is still the intended state | SB-02 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); no treatment (SB-02: MATCH, not an issue) | 6996 |
| A11-24 | AUDIT confirmation question | B06, Q2b | whether the live price feed left off on purpose is still the intended state | SB-02 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); no treatment (SB-02: MATCH, not an issue) | 7011 |
| A11-25 | AUDIT intent question | B06, Q4 | whether a trailed stop was meant ever to be placed beyond the current price | SB-05, SB-06 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of SB-06 and SB-05: T1, agreed (Audit Findings Register) | 7026 |
| A11-26 | AUDIT intent question | B06, Q5 | whether the per-strategy smart-target switch was meant to apply | SB-19 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of SB-19: T1, agreed (Audit Findings Register) | 7041 |
| A11-27 | AUDIT confirmation question | B06, Q6a | whether the decision to leave the live feed dormant was Rama's | SB-46 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); no treatment (SB-46: MATCH, not an issue) | 7056 |
| A11-28 | AUDIT confirmation question | B06, Q6b | whether the dormant feed is still the intended state | SB-46 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); no treatment (SB-46: MATCH, not an issue) | 7071 |
| A11-29 | AUDIT confirmation question | B08, Q3a | whether the breakeven manager's absence is still the intended state | SB-03 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of SB-03's ISSUE part: T1, agreed (Audit Findings Register); its MATCH part unchanged, no treatment | 7086 |
| A11-30 | AUDIT intent question | B08, Q3b | whether the stop-loss breach monitor was meant to run, now or later | SB-04, SB-32 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of SB-04: T1, agreed (Audit Findings Register) | 7101 |
| A11-31 | AUDIT intent question | B09, AU4-Q1 | whether the structure exit's flatten was meant to close the trade when it fills | XF-09 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of XF-09: T1, agreed (Audit Findings Register) | 7116 |
| A11-32 | AUDIT intent question | B10, AU4-Q2 | whether synthetic 1-minute candles may move the stop or count as a break | XF-16 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of XF-16: T1, agreed (Audit Findings Register) | 7131 |
| A11-33 | AUDIT intent question | B09, AU4-Q3a | whether the structure exit should stand aside when the kill switch is on | XF-03 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of XF-03: T1, agreed (Audit Findings Register) | 7146 |
| A11-34 | AUDIT intent question | B09, AU4-Q3b | whether the structure exit should stand aside after the square-off time | XF-03 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of XF-03: T1, agreed (Audit Findings Register) | 7161 |
| A11-35 | AUDIT intent question | B09, AU4-Q3c | whether the structure exit should stand aside when another exit has already marked the trade exiting | XF-03 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of XF-03: T1, agreed (Audit Findings Register) | 7176 |
| A11-36 | AUDIT contested KNOWN DEFECT reading | B11, R-3 | the contested reading of whose step produces the 0 and NULL fill figures (record XF-22) | XF-22 | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of XF-22: T1, agreed (Audit Findings Register) | 7191 |
| A11-37 | AUDIT intent question | B13, AU5-Q1 | whether the GTT placer was meant to check the two exit prices it computed before sending them | GT-01 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-01: T1, agreed (Audit Findings Register) | 7206 |
| A11-38 | AUDIT intent question | B13, AU5-Q2 | whether a refused GTT placement was meant to be retried, or the position exited at once and all trading stopped | GT-02 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-02: T1, agreed (Audit Findings Register) | 7221 |
| A11-39 | AUDIT intent question | B13, AU5-Q3 | whether a trade was still meant to be marked exits verified when its own GTT record failed to save | GT-04 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-04: T1, agreed (Audit Findings Register) | 7236 |
| A11-40 | AUDIT intent question | B14, AU5-Q4 | whether the account could hold shares outside the system's delivery trade, and how the overnight check was meant to count them | GT-10 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-10: T1, agreed (Audit Findings Register) | 7251 |
| A11-41 | AUDIT intent question | B15, AU5-Q5 | how an outside close with the GTT still resting was meant to be labelled and alerted | GT-13 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-13: T1, agreed (Audit Findings Register) | 7266 |
| A11-42 | AUDIT intent question | B15, AU5-Q6 | whether a trade whose protection could not be put back was meant to stay under the overnight check | GT-18 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-18: T1, agreed (Audit Findings Register) | 7281 |
| A11-43 | AUDIT intent question | B15, AU5-Q7 | how a review flag was meant to be cleared | GT-20 | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-20: T1, agreed (Audit Findings Register) | 7296 |
| A11-44 | AUDIT contested KNOWN DEFECT reading | B15, R-4 | the contested reading of whether an outside close with the GTT still resting is meant to be a GTT exit (record GT-13) | GT-13 | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-13: T1, agreed (Audit Findings Register) | 7311 |
| A11-45 | AUDIT contested KNOWN DEFECT reading | B15, R-5 | the contested reading of whether a failed re-protection is handled as intended (record GT-18) | GT-18 | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026); treatment of GT-18: T1, agreed (Audit Findings Register) | 7326 |
| A11-46 | AUDIT intent question | B16, AU6-Q1 | whether the shadow tracker's innings cap was meant to be at most 3, or anything from 1 to 5 | SH-01 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of SH-01: T1, agreed (Audit Findings Register) | 7341 |
| A11-47 | AUDIT intent question | B16, AU6-Q2 | whether leaving out the shadow tracker's live-feed subscription step was meant | SH-06 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of SH-06: T1, agreed (Audit Findings Register) | 7356 |
| A11-48 | AUDIT intent question | B16, AU6-Q3 | what was meant to happen to an inning whose close failed to save | SH-05 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of SH-05: T1, agreed (Audit Findings Register) | 7371 |
| A11-49 | AUDIT intent question | B19, AU6-Q4 | which target the slippage damage figure was meant to measure the target fill against | SH-22 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of SH-22: T1, agreed (Audit Findings Register) | 7386 |
| A11-50 | AUDIT recall question | B16, AU6-Q5a | recall: whether the shadow tracker kept running in production after its switch-off | SH-29 | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); SH-29: UNKNOWN / NOT ESTABLISHED, no treatment | 7401 |
| A11-51 | AUDIT recall question | B16, AU6-Q5b | recall: whether the shadow tracker ever received live prices | SH-29 | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); SH-29: UNKNOWN / NOT ESTABLISHED, no treatment | 7416 |
| A11-52 | AUDIT recall question | B16, AU6-Q5c | recall: whether a trading process ever ran across two days | SH-29 | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); SH-29: UNKNOWN / NOT ESTABLISHED, no treatment | 7431 |
| A11-53 | AUDIT intent question | B20, AU7-Q1 | whether the "exiting" mark was meant to apply only while the trade is still open | LC-01 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-01: T1, agreed (Audit Findings Register) | 7446 |
| A11-54 | AUDIT intent question | B20, AU7-Q2 | whether the exit paths were meant to coordinate so that only one acts on a trade at a time | LC-02 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-02: T1, agreed (Audit Findings Register) | 7461 |
| A11-55 | AUDIT intent question | B20, AU7-Q3 | how a broker order accepted but not yet recorded was meant to be found after a restart | LC-03 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-03: T1, agreed (Audit Findings Register) | 7476 |
| A11-56 | AUDIT intent question | B20, AU7-Q4 | whether an entry that fills after a restart was meant to get its stop and target then | LC-05 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-05: T1, agreed (Audit Findings Register) | 7491 |
| A11-57 | AUDIT recall question | B20, AU1-Q4 | recall: what was meant to place the stop-loss and target of an entry that fills after a restart | FP-16 | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); FP-16: UNKNOWN / NOT ESTABLISHED, no treatment | 7506 |
| A11-58 | AUDIT intent question | B20, AU7-Q5 | whether failures written only to the log files were meant to reach the operator | LC-08 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-08: T1, agreed (Audit Findings Register) | 7521 |
| A11-59 | AUDIT intent question | B21, AU7-Q6 | whether a target retry that finds no stop yet was meant to keep its flag and try again | LC-10 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-10: T1, agreed (Audit Findings Register) | 7536 |
| A11-60 | AUDIT intent question | B21, AU7-Q7 | which quantity an exit or a new stop was meant to follow when the broker and the trade record differ | LC-15 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-15: T1, agreed (Audit Findings Register) | 7551 |
| A11-61 | AUDIT intent question | B21, AU7-Q8 | whether a delivery trade closed by a same-day order was meant to be costed and released as delivery or intraday | LC-16 | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026); treatment of LC-16: T1, agreed (Audit Findings Register) | 7566 |

Source: raw/L07_oir.txt, table L07_OIR_Q; section 25, row l07_oir.py.

## 20. The B22 entries and the records observations

The register records that batch B22 "asked about the project's own records and process, not about the legacy system's intent" (OIR line 6576). It raised no ISSUE finding and has no treatment group. It also states: "all B22 items requiring an answer were answered OPEN (no R1 or R2 decision; no resolution approved or rejected; C-19 to C-37 neither accepted nor rejected, their effects Claude's own reports, not verified by ChatGPT; nothing prepared for the control), so each item has one entry here (A11-62 to A11-83, B8 to B20 and rows 5 to 9, 16 and 17 each as one entry, as answered) and no Decision Register entry is made" (OIR line 6576).

### 20.1 The B22 entries (A11-62 to A11-83)

Counted by l07_oir.py: 22 entries (unit: entries), A11-62 to A11-83, each once. The summary Status cell of every one (22 of 22) says "Rama answered OPEN". Each row below gives the entry's own Status row as written.

| Entry | Heading | Records named in the summary row | Status (the entry's Status row) | OIR line |
|---|---|---|---|---|
| A11-62 | Batch B22, item A1: The STUDY names a file that does not exist (RESOLUTION 10, item 1) | Records observation 1 (RESOLUTION section 10, item 1; batch B22, item A1); records: STUDY L448 | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7581 |
| A11-63 | Batch B22, item A2: A STUDY statement misreads a code comment (RESOLUTION 10, item 2) | Records observation 2 (RESOLUTION section 10, item 2; batch B22, item A2); records: P4-S077, AP-44 (linked A11 record: XF-36, already treated in B12) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7596 |
| A11-64 | Batch B22, item A3: The wording of an item Rama answered OPEN holds before a restart only (RESOLUTION 10, item 3) | Records observation 3 (RESOLUTION section 10, item 3; batch B22, item A3); records: P7-S132 SQ1 (A11-03 unchanged; linked A11 records XF-48, LC-11) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7611 |
| A11-65 | Batch B22, item A4: An evidence file's list leaves out two statements (RESOLUTION 10, item 4) | Records observation 4 (RESOLUTION section 10, item 4; batch B22, item A4); records: P7-S117 | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7626 |
| A11-66 | Batch B22, item A5: A cell of the approved A02 AUDIT reads differently from the A11 ledger (RESOLUTION 10, item 5) | Records observation 5 (RESOLUTION section 10, item 5; batch B22, item A5); records: R-19 (A02 K-40, K-41, K-42; linked A11 record GT-33) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7641 |
| A11-67 | Batch B22, item A6: An earlier Open Issues Register entry says "no source" where three legacy documents speak (RESOLUTION 10, item 6) | Records observation 6 (RESOLUTION section 10, item 6; batch B22, item A6); records: A03-37 (linked A11 record SH-28) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7656 |
| A11-68 | Batch B22, item A7: Legacy texts with stale or wrong cross-references (RESOLUTION 10, item 7) | Records observation 7 (RESOLUTION section 10, item 7; batch B22, item A7); records: the legacy texts listed in AUDIT 13.2, checks' section I (AU1 to AU7) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7671 |
| A11-69 | Batch B22, item B1: Question Q4 of part AU3 names a record whose own field says no question is needed (batch B06, point P4) | Records observation, batch B22, item B1; records: SB-05, SB-06, AU3 Q4 | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7686 |
| A11-70 | Batch B22, item B2: A record cites an earlier open issue loosely (batch B06, point P5) | Records observation, batch B22, item B2; records: SB-17 (A05 IN-02, A05-02 cited only) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7701 |
| A11-71 | Batch B22, item B3: A record says a question covers it, but the question list does not tie it (batch B08, point P4) | Records observation, batch B22, item B3; records: SB-45 (AU3 Q3b: SB-04, SB-32) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7716 |
| A11-72 | Batch B22, item B4: XF-61 is "latent" in the scripted count but not in its own record (part AU4) | Records observation, batch B22, item B4; records: XF-61 (AUDIT 14.2 AU4 row; annex label) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7731 |
| A11-73 | Batch B22, item B5: LC-25 is "latent" in the scripted count but carries no severity word (part AU7) | Records observation, batch B22, item B5; records: LC-25 (AUDIT 14.2 AU7 row; annex label) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7746 |
| A11-74 | Batch B22, item B6: AU1-Q4 is filed as a recall question but worded like an intent question (parts AU1 and AU7) | Records observation, batch B22, item B6; records: FP-16 (AU1-Q4; A11-57 unchanged) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Not a V2 design decision. | 7761 |
| A11-75 | Batch B22, item B7: Two STUDY statements say an alert is sent that is never sent (part AU1, RO-01; shown singly) | Records observation, batch B22, item B7; records: RO-01 (P1-S021, P1-S145; linked A11 record FP-13; A10-38 unchanged) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Phase 2 investigation input, under Rama's label "Accepted as Phase 2 investigation inputs only - not approved V2 requirements, architecture, design or implementation." Not a V2 design decision. | 7776 |
| A11-76 | Batch B22, items B8 to B20: The other part-level observations (one answer for all, with the right to split any item out) | Records observations, batch B22, items B8 to B20 (one group answer); records: B8 to B20 (RO-02, RO-03, CI-03, CI-01, CI-02, AU2 item 5, AU2 I-2, AU3 check item 1, AU4 item 1, AU5 item 1, AU5 check item 2, AU6 I-1, AU6 I-2, AU7 O-03, AU7 I-06, AU3 check item 3, RO-04, CI-06, AU3 item 3, AU5 check item 1, AU6 I-3, AU7 O-04) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. Phase 2 investigation input, under Rama's label "Accepted as Phase 2 investigation inputs only - not approved V2 requirements, architecture, design or implementation." Not a V2 design decision. | 7791 |
| A11-77 | Batch B22, item C1: AUDIT 15.4 row 1: XF-60's "latent" basis | AUDIT 15.4 row 1 (Revision 1 resolution; batch B22, item C1); records: 15.4 row 1 (XF-60) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. Not a V2 design decision. | 7806 |
| A11-78 | Batch B22, item C2: AUDIT 15.4 row 2: GT-03's "Depends on" field | AUDIT 15.4 row 2 (Revision 1 resolution; batch B22, item C2); records: 15.4 row 2 (GT-03) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. Not a V2 design decision. | 7821 |
| A11-79 | Batch B22, item C3: AUDIT 15.4 row 3: nine further "Depends on" fields | AUDIT 15.4 row 3 (Revision 1 resolution; batch B22, item C3); records: 15.4 row 3 (FP-02, RQ-27, RQ-29, XF-18, XF-32, XF-48, LC-03, LC-07, LC-11) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. Not a V2 design decision. | 7836 |
| A11-80 | Batch B22, item C4: AUDIT 15.4 row 4: the labels of five AU7 tables | AUDIT 15.4 row 4 (Revision 1 resolution; batch B22, item C4); records: 15.4 row 4 (AUDIT 11.2.6, Tables 1 to 5) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. Not a V2 design decision. | 7851 |
| A11-81 | Batch B22, item D: AUDIT 15.4 rows 5 to 9, 16 and 17: method, coverage and count points | AUDIT 15.4 rows 5 to 9, 16 and 17 (batch B22, section D, one answer); records: 15.4 rows 5, 6, 7, 8, 9, 16, 17 | OPEN (Rama answered OPEN, 19-Dec-2026): the seven rows stay unresolved method, coverage and count points. Not a V2 design decision. | 7866 |
| A11-82 | Batch B22, item F1: Claude's process deviations C-19 to C-37 | Claude's process deviations C-19 to C-37 (batch B22, item F1); records: C-19, C-20, C-21, C-22, C-23, C-24, C-25, C-26, C-27, C-28, C-29, C-30, C-31, C-32, C-33, C-34, C-35, C-36, C-37 | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected; their effects stay Claude's own reports, not verified independently by ChatGPT; not described as compliance; no C-38 for the nonexistent-file attempt. Not a V2 design decision. | 7881 |
| A11-83 | Batch B22, item F2: the stronger control left for Rama's choice (AUDIT 1.11, RESOLUTION section 11) | Optional stronger control, AUDIT 1.11 (batch B22, item F2); records: AUDIT 1.11 (RESOLUTION 11, optional control) | OPEN (Rama answered OPEN, 19-Dec-2026): nothing is prepared, installed, activated or applied. Phase 2 investigation input, under Rama's label "Accepted as Phase 2 investigation inputs only - not approved V2 requirements, architecture, design or implementation." Not a V2 design decision. | 7896 |

Source: raw/L07_oir.txt, table L07_OIR_B22; section 25, row l07_oir.py.

### 20.2 The records observations of AUDIT 13.2 (not counted)

AUDIT 13.2 (AUDIT lines 12246 to 12732) quotes, for each part, the draft's section 11 and the check's rows on it. It ends with RESOLUTION section 10, "quoted unchanged". Its own words: "No record of any topic and no STUDY statement is changed by them" (AUDIT line 12248). l15_open.py lists 8 headings (unit: 13.2 headings) and the 8 items of RESOLUTION section 10 as 13.2 quotes them (unit: items). For each item it gives the Open Issues Register entry whose summary row names it. Items 1 to 7, the seven records observations of D-55 (2), are A11-62 to A11-68. No entry names item 8. The Topic Completion Register records the manifest's provenance under D-55: "the allocation manifest's provenance, the records observations carried for Rama and the process deviations of the AUDIT fieldwork are recorded as D-55" (TCR line 206). The further observations of the discussion and the parts are A11-69 to A11-75 (B1 to B7, each shown singly) and A11-76 (B8 to B20, one answer for all). Section 6.2 lists the 13.2 rows that name a STUDY statement.

| 13.2 heading, as written | AUDIT lines |
|---|---|
| Part AU1 | 12250 to 12301 |
| Part AU2 | 12302 to 12343 |
| Part AU3 | 12344 to 12435 |
| Part AU4 | 12436 to 12516 |
| Part AU5 | 12517 to 12603 |
| Part AU6 | 12604 to 12671 |
| Part AU7 | 12672 to 12715 |
| RESOLUTION section 10 (records observations for the AUDIT commit), quoted unchanged | 12716 to 12732 |

Source: raw/L15_open.txt, table L15_13_2_PARTS; section 25, row l15_open.py.

| Item | As 13.2 quotes it | AUDIT line | Open Issues Register entry |
|---|---|---|---|
| 1 | STUDY L448 names `orders/cnc_gtt_placer.py`; the file is orders/cnc_gtt.py (STUDY L12, L18 right). (Round 5 report 1.7.) | 12720 | A11-62 |
| 2 | P4-S077's last clause and STUDY P4 AP-44 misread OP L491-492 (AU4 check section I; AU4 note 10). | 12721 | A11-63 |
| 3 | STUDY 19.1 P7-S132 SQ1's "only through CHECK1" holds before a restart only (AU7 I-05; 5.7). SQ1 itself is not reworded. | 12722 | A11-64 |
| 4 | EV-P7 P7-S117 omits P3-S112 and P4-S135 from its H34 list, which STUDY L130 and manifest L436 name (AU7 I-04). | 12723 | A11-65 |
| 5 | A02 AUDIT L2309 cell "NO MATCH PART: K-05" against the ledger and manifest wording "MATCH" for R-19 (AU5 H-4); the AU5 quotation of the ledger stays exact. | 12724 | A11-66 |
| 6 | OIR A03-37's Evidence sentence is incomplete for one method (AU6 I-4); A03's record unchanged. | 12725 | A11-67 |
| 7 | Legacy texts with stale or wrong cross-references, as the checks' section I list them (AU1 to AU7), carried as observations only (for example SEM L350's "kill_switch.py:956-963", AU7 I-01; ORC L4088-4089's Telegram wording, AU7 I-02; OP L432-437's "Mirrors" comment, AU7 I-03; docs/closure_source_contract.md naming writers that do not write OWN_KILL or OWN_EOD, AU4 note 9, pointer A12 and A13). | 12726 | A11-68 |
| 8 | The AUDIT commit's register entry records the manifest provenance (REV1 adopted by D-54; REV2 operative by Rama's decision of 13-Dec-2026 20:53 IST). | 12727 | no entry |

Source: raw/L15_open.txt, table L15_13_2_RES10; section 25, row l15_open.py.

### 20.3 The assembler's conflicts and open points (AUDIT 15.4)

Counted by l15_open.py: 18 rows (unit: rows of AUDIT 15.4), numbered 1 to 18 in order.

- By kind, as written: POINT FOR CLAUDE 3; POINT FOR CLAUDE (method) 1; Open point (method) 4; Open point (coverage) 1; Open point (counts) 1; Open point 1; Deviation (process) 7.
- By status: "open" 14; a longer status text 4 (rows 1 to 4, each a resolution proposed at Revision 1, as written in the table).
- As committed, row 7 (AUDIT line 13357) has seven cells, because its readings cell holds an unescaped vertical bar inside quotation marks; the status is its last cell.
- Open Issues Register entries: rows 1 to 4 are A11-77 to A11-80; rows 5 to 9, 16 and 17 are A11-81.
- Rows 10 to 15 and 18 have no entry. As the register records it, "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576). These seven rows are also in section 22.

| # | Kind | Subject | Status, as written | AUDIT line | Open Issues Register entry |
|---|---|---|---|---|---|
| 1 | POINT FOR CLAUDE | XF-60's "latent" basis under RESOLUTION 7.2 | resolution proposed at Revision 1 (M-04; 15.5): the latent basis is the switch alone (RESOLUTION 7.2); the infinite-quote condition stays a separate, unestablished trigger condition; accepted by ChatGPT's step-7 follow-up review of 17-Dec-2026 (M-06), not approved by Rama; row kept visible | 13351 | A11-77 |
| 2 | POINT FOR CLAUDE | GT-03's "Depends on" kind (rule 8.1) | resolution proposed at Revision 1 (M-04; 15.5): GT-03's field is an audit-of-facts mark (the result does not turn on P7-S129); P7-S129 stays OPEN FOR RAMA, unanswered; accepted by ChatGPT's step-7 follow-up review of 17-Dec-2026 (M-06), not approved by Rama; row kept visible | 13352 | A11-78 |
| 3 | POINT FOR CLAUDE | Nine further "Depends on" fields not in rule 8.1's words | resolution proposed at Revision 1 (M-04; 15.5): the nine fields are audit-of-facts marks, each keeping its limited clause; the items stay OPEN FOR RAMA, unanswered; accepted by ChatGPT's step-7 follow-up review of 17-Dec-2026 (M-06), not approved by Rama; row kept visible | 13353 | A11-79 |
| 4 | POINT FOR CLAUDE (method) | AU7's draft headings 2.6.1 to 2.6.5 written "2.6 (1)" to "2.6 (5)" | resolution proposed at Revision 1 (M-04; 15.5): the five tables are labelled "11.2.6 — Table 1" to "11.2.6 — Table 5" and every text reference uses those labels except in the records observations of 13.2 and in draft-wording quotes, which keep the draft's numbers; accepted by ChatGPT's step-7 follow-up review of 17-Dec-2026 (M-06), not approved by Rama; row kept visible | 13354 | A11-80 |
| 5 | Open point (method) | MOVE operations whose "new" is empty | open | 13355 | A11-81 |
| 6 | Open point (coverage) | G-98 has no part | open | 13356 | A11-81 |
| 7 | Open point (method) | Section 2's disposition cells are shortened quotes | open | 13357 | A11-81 |
| 8 | Open point (method) | Quoted material outside the part sections | open | 13358 | A11-81 |
| 9 | Open point | The drafts' scope notes are not each matched to a RESOLUTION item | open | 13359 | A11-81 |
| 10 | Deviation (process) | A-1: one shell command began with an empty `python3 -` (python from standard input), about 10:38 IST | open | 13360 | no entry |
| 11 | Deviation (process) | A-2 and A-3: a read-only inspection command piped through rev hung and was stopped by its task id (10:42 and 11:21 IST) | open | 13361 | no entry |
| 12 | Deviation (process) | A-4: a shell command carrying an empty `python3 -` placeholder was refused, about 12:12 IST | open | 13362 | no entry |
| 13 | Deviation (process) | Six context compactions, each followed by a stop and a controlled resume with every pin and check (i) to (v) repeated; the log records a stop backup for the last three (11:52, 12:14, 12:42 IST) and none for the first three (10:45, 11:08, 11:29 IST), whose stop-backup commits are on the backup branch (row 18; Claude's independent check, CC-018) | open | 13363 | no entry |
| 14 | Deviation (process) | Two backups failed on the identifier scan, both in the assembler's own files, and were rerun after the fix | open | 13364 | no entry |
| 15 | Deviation (process) | A-5: a shell command began with a stray `python3 -I -B -c` (no code given), about 12:35 IST | open | 13365 | no entry |
| 16 | Open point (counts) | Section 14 against the RESOLUTION's expected counts | open | 13366 | A11-81 |
| 17 | Open point (method) | Two local intent-source IDs that no source carries, mapped "retired" | open | 13367 | A11-81 |
| 18 | Deviation (process) | Backups run but not logged, Round 9 (AC-032; CF-1) | open | 13368 | no entry |

Source: raw/L15_open.txt, table L15_15_4; section 25, row l15_open.py.

## 21. UNKNOWN items carried forward

Nothing in A11 turns an UNKNOWN / NOT ESTABLISHED item into a FACT. In the STUDY's words: "No production database, log, broker, VM or runtime evidence was read in A11 (section 1.6). Each item below is UNKNOWN / NOT ESTABLISHED and stays so" (STUDY line 690). Runtime behaviour without evidence stays UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2). Two sets are carried forward unchanged:

- The STUDY's 18 UNKNOWN items, A11-U-01 to A11-U-18 (section 8.1). Each is allocated in AUDIT 2.3 (D-U-01 to D-U-18; section 12.2) and stays UNKNOWN / NOT ESTABLISHED in the part's own list (AUDIT 2.3; the part-level lists in section 12.3).
- The AUDIT's 14 UNKNOWN / NOT ESTABLISHED records (section 12.1). Each is an Audit Findings Register entry with "Not applicable — no treatment (UNKNOWN / NOT ESTABLISHED)" and the status "UNKNOWN / NOT ESTABLISHED (no treatment)" (section 18.1, table L14_UNKNOWN). The register records that "The 14 UNKNOWN / NOT ESTABLISHED records are kept apart and receive no treatment" (OIR line 6576).

l16_carried.py joins the two sets. For each STUDY item it takes the AUDIT 2.3 row and the records that the part names there, each with its own result. For the UNKNOWN / NOT ESTABLISHED records among them, it adds the Audit Findings Register line and status and the Open Issues Register entries whose summary row names them. Counted: 18 rows (unit: 2.3 rows, one per STUDY item). Of the 14 UNKNOWN / NOT ESTABLISHED records (unit: records), 7 are named in some 2.3 row. The other 7, FP-16, GT-26, GT-27, GT-31, RQ-51, SB-33 and XF-38, are named in none; each is UNKNOWN / NOT ESTABLISHED by its own record. For A11-U-01 to A11-U-11 the records named carry other results (MATCH or ISSUE), and the item itself stays UNKNOWN / NOT ESTABLISHED as the part states it. A11-U-17's row names no record.

| STUDY item | AUDIT 2.3 key | Part and place | Records the part names, with result | UNKNOWN / NOT ESTABLISHED records among them: AFR line and status | Open Issues Register entries naming those records | AUDIT line |
|---|---|---|---|---|---|---|
| A11-U-01 | D-U-01 | AU7, 11.2.2 | LC-18 MATCH, LC-20 MATCH, LC-21 MATCH, SB-01 ISSUE | none | - | 411 |
| A11-U-02 | D-U-02 | AU7, 11.2.2 | LC-16 ISSUE, LC-04 ISSUE | none | - | 412 |
| A11-U-03 | D-U-03 | AU7, 11.2.2 | LC-02 ISSUE, LC-10 ISSUE | none | - | 413 |
| A11-U-04 | D-U-04 | AU7, 11.2.2 | LC-24 MATCH, LC-02 ISSUE | none | - | 414 |
| A11-U-05 | D-U-05 | AU7, 11.2.2 | LC-09 ISSUE, LC-10 ISSUE, LC-11 ISSUE | none | - | 415 |
| A11-U-06 | D-U-06 | AU7, 11.2.2 | LC-15 ISSUE, LC-03 ISSUE, LC-05 ISSUE | none | - | 416 |
| A11-U-07 | D-U-07 | AU7, 11.2.2 | LC-07 ISSUE | none | - | 417 |
| A11-U-08 | D-U-08 | AU7, 11.2.2 | LC-03 ISSUE, LC-05 ISSUE, LC-06 ISSUE, RQ-27 ISSUE, LC-07 ISSUE, LC-04 ISSUE | none | - | 418 |
| A11-U-09 | D-U-09 | AU7, 11.2.2 | GT-25 ISSUE, LC-08 ISSUE, LC-07 ISSUE | none | - | 419 |
| A11-U-10 | D-U-10 | AU7, 11.2.2 | LC-12 ISSUE, LC-13 ISSUE | none | - | 420 |
| A11-U-11 | D-U-11 | AU7, 11.2.2 | LC-19 MATCH, LC-01 ISSUE | none | - | 421 |
| A11-U-12 | D-U-12 | AU3, 7.2.2 | SB-05 ISSUE, SB-06 ISSUE, SB-08 ISSUE, SB-31 UNKNOWN / NOT ESTABLISHED, SB-11 ISSUE, SB-09 ISSUE | SB-31: AFR line 2221, UNKNOWN / NOT ESTABLISHED (no treatment) | SB-31: none | 422 |
| A11-U-13 | D-U-13 | AU3, 7.2.2 | SB-32 UNKNOWN / NOT ESTABLISHED, SB-03 ISSUE, SB-04 ISSUE, SB-22 ISSUE, SB-29 ISSUE | SB-32: AFR line 2222, UNKNOWN / NOT ESTABLISHED (no treatment) | SB-32: A11-30, A11-71 | 423 |
| A11-U-14 | D-U-14 | AU7, 11.2.2 | LC-22 MATCH, LC-03 ISSUE, RQ-23 ISSUE, RQ-20 ISSUE, GT-09 ISSUE, XF-13 ISSUE, GT-29 UNKNOWN / NOT ESTABLISHED, GT-30 UNKNOWN / NOT ESTABLISHED | GT-29: AFR line 2293, UNKNOWN / NOT ESTABLISHED (no treatment); GT-30: AFR line 2294, UNKNOWN / NOT ESTABLISHED (no treatment) | GT-29: none; GT-30: none | 424 |
| A11-U-15 | D-U-15 | AU6, 10.2.2 | SH-29 UNKNOWN / NOT ESTABLISHED, SH-06 ISSUE, SH-09 ISSUE | SH-29: AFR line 2325, UNKNOWN / NOT ESTABLISHED (no treatment) | SH-29: A11-50, A11-51, A11-52 | 425 |
| A11-U-16 | D-U-16 | AU4, 8.2.2 | XF-19 ISSUE, XF-20 MATCH, XF-21 ISSUE, XF-22 ISSUE, XF-23 ISSUE, XF-37 UNKNOWN / NOT ESTABLISHED | XF-37: AFR line 2261, UNKNOWN / NOT ESTABLISHED (no treatment) | XF-37: none | 426 |
| A11-U-17 | D-U-17 | AU7, 11.2.2 | - | none | - | 427 |
| A11-U-18 | D-U-18 | AU7, 11.2.2 | GT-28 UNKNOWN / NOT ESTABLISHED | GT-28: AFR line 2292, UNKNOWN / NOT ESTABLISHED (no treatment) | GT-28: none | 428 |

Source: raw/L16_carried.txt, table L16_U_ITEMS; section 25, row l16_carried.py.

Rama answered OPEN the recall questions on SH-29 (A11-50 to A11-52) and on FP-16 (A11-57); both records stay UNKNOWN / NOT ESTABLISHED (section 17). Where an Open Issues Register entry names an UNKNOWN / NOT ESTABLISHED record (the column above, and table L08_UNKNOWN_RECORDS in section 12.1), the entry stays as recorded and settles no runtime fact.

## 22. Process deviations

The table below lists each process deviation and event in its group, as the committed files record it: its exact ID (or "unnumbered"), the date and time as recorded, a short label in the source's own words, its status and grouping as recorded, and where the committed files keep the detail. This record numbers, merges, accepts or rejects nothing. The effects of C-19 to C-44 and of the unnumbered events stay Claude's own reports, not independently verified, as their entries say.

The groups, as recorded:

- C-1 to C-18: Claude's deviations of the AUDIT fieldwork, recorded in AUDIT 1.11. D-55 (3) records them; "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" (Decision Register line 772).
- C-19 to C-37: OPEN, A11-82.
- C-38 and C-39: A11-84.
- C-40 to C-44: A11-85.
- The three events that A11-82 records as "Noted, not numbered".
- Claude's four shell here-document writes of 19-Dec-2026, which the Topic Completion Register's A11 entry records "as unnumbered events, Claude-reported and not independently verified, with no C-number, no status of their own and no Open Issues Register entry" (TCR line 206). The TCR records the four together. Each has its own row below, with the description they share; none is split or merged.
- AUDIT 15.4 rows 10 to 15 and 18 (section E), "shown but required no answer", with "its existing treatment under D-55 (3)" preserved (OIR line 6576).

D-55 (3) also records the helpers' deviations of Rounds 1 to 8, the assembler's (Round 9) and the assembly checker's (D-1 to D-7, Round 10), among them K-1 of Round 8 (Decision Register line 772). The common brief's list does not name these as groups, so they are not listed one by one here. They stay in AUDIT 1.11 (AUDIT lines 81 to 185) under D-55 (3).

Counted by l17_deviations.py: 58 rows (unit: deviation and event rows). By group (unit: rows):

| Group | Rows |
|---|---|
| C-1 to C-18 (D-55 (3)) | 18 |
| C-19 to C-37 (A11-82) | 19 |
| C-38 and C-39 (A11-84) | 2 |
| C-40 to C-44 (A11-85) | 5 |
| noted, not numbered (A11-82) | 3 |
| Claude's four shell here-document writes of 19-Dec-2026 (TCR, entry A11) | 4 |
| AUDIT 15.4 rows 10 to 15 and 18 (section E) | 7 |

C-1 to C-44 are each found exactly once. A label longer than 200 characters is cut and marked "(…)"; the full text is at the place given.

| ID | Group, as recorded | Date and time, as recorded | Short label, as written | Status, as recorded | Where the committed files keep the detail |
|---|---|---|---|---|---|
| C-1 | C-1 to C-18 (D-55 (3)) | Round 6 (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded) | empty python heredoc | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, lines 85 to 125; Decision Register D-55 (3), line 772 |
| C-2 | C-1 to C-18 (D-55 (3)) | Round 6 (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded) | misplaced option, git refused | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, lines 85 to 125; Decision Register D-55 (3), line 772 |
| C-3 | C-1 to C-18 (D-55 (3)) | Round 6 (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded) | one git grep without the D-07 exclusions: a breach of the search rule; it printed only code hits and no line of an excluded file; no excluded-file content exposure established; rerun at once with the (…) | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, lines 85 to 125; Decision Register D-55 (3), line 772 |
| C-4 | C-1 to C-18 (D-55 (3)) | Round 7 (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded) | empty python heredoc | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, lines 85 to 125; Decision Register D-55 (3), line 772 |
| C-5 | C-1 to C-18 (D-55 (3)) | Round 7 (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded) | own log wording tripped the identifier scan; L2 stopped and retried | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, lines 85 to 125; Decision Register D-55 (3), line 772 |
| C-6 | C-1 to C-18 (D-55 (3)) | Round 7 (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded) | stray empty python | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, lines 85 to 125; Decision Register D-55 (3), line 772 |
| C-7 | C-1 to C-18 (D-55 (3)) | Round 8 (AUDIT 1.11, RESOLUTION section 11 as quoted; no clock time recorded) | empty python heredoc, no code ran; a rule breach all the same | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, lines 85 to 125; Decision Register D-55 (3), line 772 |
| C-8 | C-1 to C-18 (D-55 (3)) | about 09:15 IST 16-Dec-2026 (AUDIT 1.11, "Round 9 preparation (Claude, before the assembler run)") | Claude ran an empty `python3 -` (python from standard input). | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 129; Decision Register D-55 (3), line 772 |
| C-9 | C-1 to C-18 (D-55 (3)) | about 09:05 to 09:15 IST 16-Dec-2026 (AUDIT 1.11, "Round 9 preparation (Claude, before the assembler run)") | four of Claude's commands wrote a Python script by here-document and ran it with `python3 -I -B <file>.py` in the same command; three of those scripts were placed under /tmp, not in a tools/ folder. | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 130; Decision Register D-55 (3), line 772 |
| C-10 | C-1 to C-18 (D-55 (3)) | about 12:44 IST (AUDIT 1.11, "Round 9 assembler run (16-Dec-2026, 10:17 to 12:54 IST; completed at Claude's independent check, CC-032)") | Claude's own launch-log wording of the assembler's dotted heading numbers tripped the identifier scan in the pins stage; reworded; not a secret exposure. | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 139; Decision Register D-55 (3), line 772 |
| C-11 | C-1 to C-18 (D-55 (3)) | about 12:57 IST (AUDIT 1.11, "Round 9 assembler run (16-Dec-2026, 10:17 to 12:54 IST; completed at Claude's independent check, CC-032)") | one Claude command ran `python3 -I -B` on standard input fed by an empty here-document (no code ran); it breaches controls (a) and (b) of RESOLUTION section 11. | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 139; Decision Register D-55 (3), line 772 |
| C-12 | C-1 to C-18 (D-55 (3)) | about 14:56 IST (AUDIT 1.11, "Round 10 preparation (Claude, 16-Dec-2026, 14:05 to 16:48 IST)") | one inspection command began with `python3 -I -B -c 1` (python with -c and the constant 1), placed by mistake before awk, head and grep reads; it ran the constant, printed nothing and read or wrote no (…) | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 143; Decision Register D-55 (3), line 772 |
| C-13 | C-1 to C-18 (D-55 (3)) | 14:04:10 and 14:05:37 IST (AUDIT 1.11, "Round 10 preparation (Claude, 16-Dec-2026, 14:05 to 16:48 IST)") | two `git status` runs without --no-optional-locks rewrote the .git/index file (git's index and stat cache) of algocore_system (14:04:10) and of the legacy clone (14:05:37). | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 144; Decision Register D-55 (3), line 772 |
| C-14 | C-1 to C-18 (D-55 (3)) | about 15:43 IST (AUDIT 1.11, "Round 10 preparation (Claude, 16-Dec-2026, 14:05 to 16:48 IST)") | one command began with an empty `python3 - <<'EOF'` here-document (no code ran). | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 145; Decision Register D-55 (3), line 772 |
| C-15 | C-1 to C-18 (D-55 (3)) | about 15:45 IST (AUDIT 1.11, "Round 10 preparation (Claude, 16-Dec-2026, 14:05 to 16:48 IST)") | one command wrote a .py file by here-document and, in the same command, ran `python3 -I -B tools/make_prompts_r10.py` (a file by path). | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 146; Decision Register D-55 (3), line 772 |
| C-16 | C-1 to C-18 (D-55 (3)) | about 09:45 IST (AUDIT 1.11, "Claude's independent check, first part (correction package; 17-Dec-2026)") | one command piped grep output into `python3 -I -B -c '<one-line JSON print>'` (it printed the end of one operation's "old" text; nothing else read or written). | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 162; Decision Register D-55 (3), line 772 |
| C-17 | C-1 to C-18 (D-55 (3)) | about 09:47 IST (AUDIT 1.11, "Claude's independent check, first part (correction package; 17-Dec-2026)") | one command contained `python3 -I -B - <<'EOF'` with an empty here-document; no code ran. | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 163; Decision Register D-55 (3), line 772 |
| C-18 | C-1 to C-18 (D-55 (3)) | 09:58 IST (AUDIT 1.11, "Claude's independent check, first part (correction package; 17-Dec-2026)") | one command wrote a .py file under the lead tools folder by here-document and, in the same command, ran that file with `python3 -I -B <path>.py` (control (a) met). | D-55 (3): "Rama's approval of the commit that records it is his acceptance of the completed deviations, not compliance with the controls" | AUDIT 1.11, line 164; Decision Register D-55 (3), line 772 |
| C-19 | C-19 to C-37 (A11-82) | 17-Dec-2026, between 12:35 and 12:50 (first reported: AUDIT 1.11 (Revision 1)) | `python3 -I -B -c "pass"` before listing a folder. The no-op ran; nothing was read or written by it. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-20 | C-19 to C-37 (A11-82) | 17-Dec-2026, about 12:56 (first reported: AUDIT 1.11 (Revision 1)) | `python3 -I -B - <<'X'` with an empty here-document. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-21 | C-19 to C-37 (A11-82) | 17-Dec-2026, about 19:52 to 19:54 (first reported: B00 register review request, P10) | `python3 -` with no input; it waited 120 seconds and was stopped. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-22 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 09:27 (first reported: B02 preparation check report (first version), P7) | `python3 -I -B -` with its input from /dev/null. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-23 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 12:37 (first reported: B06 preparation check report (first version), P10) | `python3 -I -B -` with an empty here-document. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-24 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 13:25 (first reported: B06 preparation check report, Revision 1, section 5) | `python3 -I -B -` with its input from /dev/null. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-25 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 15:45 (first reported: B08 preparation check report, Revision 1, P12) | `python3 -I -B - </dev/null 2>/dev/null`. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-26 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 17:07 (first reported: AU3 register review request (first version), P12) | `python3 -I -B -` with empty input, output discarded. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-27 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 17:08 (first reported: AU3 register review request (first version), P12) | `python3 -I -B /dev/stdin </dev/null`. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-28 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 18:32 (first reported: AU4 preparation check report (first version), P12) | `python3 - 2>/dev/null`; it waited about two minutes and was stopped. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-29 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 19:11 (first reported: AU4 Revision 1 change report, R10) | `python3 -I -B - </dev/null 2>/dev/null`. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-30 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 19:39 (first reported: AU4 register review request (first version), P15) | `python3 -I -B - </dev/null 2>/dev/null`. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-31 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 20:04 (first reported: AU4 register review request, Revision 1, P15) | `python3 -I -B - </dev/null 2>/dev/null; true`. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-32 | C-19 to C-37 (A11-82) | 18-Dec-2026, about 22:40 (first reported: AU5 register review request, P12) | `python3 - <<'EOF' 2>/dev/null \|\| true` with an empty here-document. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-33 | C-19 to C-37 (A11-82) | 19-Dec-2026, about 09:08 (first reported: AU6 preparation report (first version), P13) | `python3 -I -B - <<'EOF'` with an empty here-document. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-34 | C-19 to C-37 (A11-82) | 19-Dec-2026, about 10:19 (first reported: AU6 register review request, P13) | `python3 - 2>/dev/null;` before a sed command. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-35 | C-19 to C-37 (A11-82) | 19-Dec-2026, about 10:22 (first reported: AU6 register review request, P13) | `python3 -I -B - </dev/null 2>/dev/null; true`. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-36 | C-19 to C-37 (A11-82) | 19-Dec-2026, about 10:27 (first reported: AU6 register review request, P13) | `python3 -I -B /dev/null;` before a sed command. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-37 | C-19 to C-37 (A11-82) | 19-Dec-2026, about 11:38 (first reported: AU7 preparation report (first version), P13) | `python3 -I -B - <<'X'` with an empty here-document. Nothing executed. | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected | Open Issues Register A11-82, Evidence (OIR line 7888); Status (OIR line 7893) |
| C-38 | C-38 and C-39 (A11-84) | 19-Dec-2026, about 17:18 IST | in the work folder of the batch B22 register change: Claude typed `python3 -I -B -` with empty standard input; it waited 120 seconds and Claude stopped it; nothing executed. | OPEN: numbered by Rama's decision of 19-Dec-2026; neither accepted nor rejected | Open Issues Register A11-84, Evidence (OIR line 7918); Status (OIR line 7923) |
| C-39 | C-38 and C-39 (A11-84) | 19-Dec-2026, about 18:23 IST | in the work folder of the Topic Completion Register's post-push record: Claude appended `&& python3 -I -B - </dev/null 2>/dev/null; echo ...` to a sed command; auto mode blocked the whole command, and (…) | OPEN: numbered by Rama's decision of 19-Dec-2026; neither accepted nor rejected | Open Issues Register A11-84, Evidence (OIR line 7918); Status (OIR line 7923) |
| C-40 | C-40 to C-44 (A11-85) | 19-Dec-2026, about 19:51 IST | after the first step-9 commit (`35a0516`): Claude ran `python3 -` with an empty here-document; nothing was executed and no file changed. | OPEN: numbered by Rama's decisions of 20-Dec-2026; neither accepted nor rejected | Open Issues Register A11-85, Evidence (OIR line 7933); Status (OIR line 7938) |
| C-41 | C-40 to C-44 (A11-85) | 19-Dec-2026, about 21:42 IST | Claude ran `python3 -I -B /dev/null`; nothing was executed and no file changed. | OPEN: numbered by Rama's decisions of 20-Dec-2026; neither accepted nor rejected | Open Issues Register A11-85, Evidence (OIR line 7933); Status (OIR line 7938) |
| C-42 | C-40 to C-44 (A11-85) | 19-Dec-2026, about 22:06 IST | Claude ran `python3 -I -B -` with an empty here-document; nothing was executed and no file changed. | OPEN: numbered by Rama's decisions of 20-Dec-2026; neither accepted nor rejected | Open Issues Register A11-85, Evidence (OIR line 7933); Status (OIR line 7938) |
| C-43 | C-40 to C-44 (A11-85) | 20-Dec-2026, about 20:07 IST | while reading the Decision Register for the second step-9 register package: Claude started a read-only shell command with `python3 -I -B -c "pass" 2>/dev/null;` before a grep; Python ran the one-word (…) | OPEN: numbered by Rama's decisions of 20-Dec-2026; neither accepted nor rejected | Open Issues Register A11-85, Evidence (OIR line 7933); Status (OIR line 7938) |
| C-44 | C-40 to C-44 (A11-85) | 20-Dec-2026, about 22:00 IST | after Rama's decisions of 21:53 IST, while the first commit of step 10 was being prepared: Claude issued by mistake, with no purpose for the work, a shell command that changed into its work folder and (…) | OPEN: numbered by Rama's decisions of 20-Dec-2026; neither accepted nor rejected | Open Issues Register A11-85, Evidence (OIR line 7933); Status (OIR line 7938) |
| unnumbered | noted, not numbered (A11-82) | as in the label | AU6, about 09:25 IST on 19-Dec, `tools/prewrap_lines.py --help` took "--help" as a file name and wrote nothing | "Noted, not numbered (each named a .py file in tools/, so not a breach of the rule, but a needless run)" | Open Issues Register A11-82, Evidence (OIR line 7888); A11-84, Evidence |
| unnumbered | noted, not numbered (A11-82) | as in the label | AU7 register REV1, tools/show_changes.py run with empty arguments (/dev/null), read and wrote nothing | "Noted, not numbered (each named a .py file in tools/, so not a breach of the rule, but a needless run)" | Open Issues Register A11-82, Evidence (OIR line 7888); A11-84, Evidence |
| unnumbered | noted, not numbered (A11-82) | as in the label | B22 Revision 1, about 16:37 IST on 19-Dec, `python3 -I -B tools/splice_c15.py 2>/dev/null` named a file that did not exist: Python could not open it, so nothing ran. | "Noted, not numbered (each named a .py file in tools/, so not a breach of the rule, but a needless run)" | Open Issues Register A11-82, Evidence (OIR line 7888); A11-84, Evidence |
| unnumbered | Claude's four shell here-document writes of 19-Dec-2026 (TCR, entry A11) | 19-Dec-2026, about 21:53 IST | one of the four writes recorded together: two plain lists of file names for zip files, an empty file deleted at once and a one-line note; no Python ran, and no file reached the repository or the helpe (…) | "unnumbered events, Claude-reported and not independently verified, with no C-number, no status of their own and no Open Issues Register entry" | Topic Completion Register, entry A11, Status row (TCR line 206) |
| unnumbered | Claude's four shell here-document writes of 19-Dec-2026 (TCR, entry A11) | 19-Dec-2026, about 22:10 IST | one of the four writes recorded together: two plain lists of file names for zip files, an empty file deleted at once and a one-line note; no Python ran, and no file reached the repository or the helpe (…) | "unnumbered events, Claude-reported and not independently verified, with no C-number, no status of their own and no Open Issues Register entry" | Topic Completion Register, entry A11, Status row (TCR line 206) |
| unnumbered | Claude's four shell here-document writes of 19-Dec-2026 (TCR, entry A11) | 19-Dec-2026, about 22:28 IST | one of the four writes recorded together: two plain lists of file names for zip files, an empty file deleted at once and a one-line note; no Python ran, and no file reached the repository or the helpe (…) | "unnumbered events, Claude-reported and not independently verified, with no C-number, no status of their own and no Open Issues Register entry" | Topic Completion Register, entry A11, Status row (TCR line 206) |
| unnumbered | Claude's four shell here-document writes of 19-Dec-2026 (TCR, entry A11) | 19-Dec-2026, about 22:40 IST | one of the four writes recorded together: two plain lists of file names for zip files, an empty file deleted at once and a one-line note; no Python ran, and no file reached the repository or the helpe (…) | "unnumbered events, Claude-reported and not independently verified, with no C-number, no status of their own and no Open Issues Register entry" | Topic Completion Register, entry A11, Status row (TCR line 206) |
| AUDIT 15.4 row 10 | AUDIT 15.4 rows 10 to 15 and 18 (section E) | as in the label (Deviation (process)) | A-1: one shell command began with an empty `python3 -` (python from standard input), about 10:38 IST | "open" (15.4); "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576) | AUDIT 15.4, line 13360 |
| AUDIT 15.4 row 11 | AUDIT 15.4 rows 10 to 15 and 18 (section E) | as in the label (Deviation (process)) | A-2 and A-3: a read-only inspection command piped through rev hung and was stopped by its task id (10:42 and 11:21 IST) | "open" (15.4); "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576) | AUDIT 15.4, line 13361 |
| AUDIT 15.4 row 12 | AUDIT 15.4 rows 10 to 15 and 18 (section E) | as in the label (Deviation (process)) | A-4: a shell command carrying an empty `python3 -` placeholder was refused, about 12:12 IST | "open" (15.4); "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576) | AUDIT 15.4, line 13362 |
| AUDIT 15.4 row 13 | AUDIT 15.4 rows 10 to 15 and 18 (section E) | as in the label (Deviation (process)) | Six context compactions, each followed by a stop and a controlled resume with every pin and check (i) to (v) repeated; the log records a stop backup for the last three (11:52, 12:14, 12:42 IST) and no (…) | "open" (15.4); "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576) | AUDIT 15.4, line 13363 |
| AUDIT 15.4 row 14 | AUDIT 15.4 rows 10 to 15 and 18 (section E) | as in the label (Deviation (process)) | Two backups failed on the identifier scan, both in the assembler's own files, and were rerun after the fix | "open" (15.4); "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576) | AUDIT 15.4, line 13364 |
| AUDIT 15.4 row 15 | AUDIT 15.4 rows 10 to 15 and 18 (section E) | as in the label (Deviation (process)) | A-5: a shell command began with a stray `python3 -I -B -c` (no code given), about 12:35 IST | "open" (15.4); "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576) | AUDIT 15.4, line 13365 |
| AUDIT 15.4 row 18 | AUDIT 15.4 rows 10 to 15 and 18 (section E) | as in the label (Deviation (process)) | Backups run but not logged, Round 9 (AC-032; CF-1) | "open" (15.4); "section E (AUDIT 15.4 rows 10 to 15 and 18) was shown but required no answer, and its existing treatment under D-55 (3) is preserved" (OIR line 6576) | AUDIT 15.4, line 13368 |

Source: raw/L17_deviations.txt, table L17_DEVIATIONS; section 25, row l17_deviations.py.

This drafting helper's own deviations in step 10 are not committed records. They are reported to Claude in the hand-back and in draft/START_LOG.md, and they are not entered here.

## 23. Points carried forward

### 23.1 Points put to Rama with the package

This subsection holds one decision point: the five AUDIT correction candidates N1 to N5 (D-58 (3)).

**The five cells as committed, and their candidate values.** l18_n_cells.py reads each cell from the AUDIT at 10a51ac and gives its line, the heading above it, its column and its committed value, as written. It takes the candidate value, as written, from Claude's step-10 notes, "A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES_2026-12-20.txt". These notes are working material (D-17), not committed evidence, and are used here only for the candidate values. The notes give AUDIT lines at 35a0516; the script confirms that the AUDIT at 35a0516 is byte-identical to the pinned AUDIT at 10a51ac, so the line numbers are the same. Every count in this record uses the committed values (section 1.1).

| Cell | AUDIT line | Under the heading | Column (header row), or the clause | Committed value, as written | Candidate value (Claude's step-10 notes, working material), as written |
|---|---|---|---|---|---|
| N1 | 434 | 2.3 The 18 UNKNOWN items and the part-level H34 lists | Table rows in that subsection (row "AU1") | 15 | Candidate: 15 -> 14 (section 5.2.2 has one table of 14 data rows, AUDIT lines 1493-1506). |
| N2 | 436 | 2.3 The 18 UNKNOWN items and the part-level H34 lists | Table rows in that subsection (row "AU3") | 2 | Candidate: 2 -> 7 (section 7.2.2 has one table of 7 data rows, AUDIT lines 4375-4381; the 2 counts AU3's UNKNOWN items D-U-12 and D-U-13, a different unit from the other parts' cells). |
| N3 | 305 | 2.2 The 197 points for the AUDIT | Disposition or outcome, as the part states it (row "A-097") | AU4: Resting-exit cancel's result not read; CANCELLED written whatever the broker answered | Candidate: "AU4: CONFIRMED (KNOWN DEFECT considered, not given)" (the Disposition at AUDIT line 6176, in the form of A-118's cell at AUDIT line 326). |
| N4 | 12783 | 14.3 Coverage keys | Part entries by outcome kind (row "A (points for the AUDIT)") | CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA, preserved 1; answered 1; allocation note 1; CORRECTED 1 (Claude's independent check, CC-029) | Candidate: CONFIRMED 131 and no "answered" (follows N3; 14.3's own rule then gives 131). The 197 total and the other kinds are unchanged. |
| N5 | 9560 | 10.1.1 Clone checks, inputs read, code read and searches run | the clause of the line that holds "L1-1735" | the P6 evidence file A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md in full (L1-1735, 146 statements) | Candidate: "L1-1735" -> "L1-1734" (the file has 1734 lines at 35a0516 and at its only commit 5b97a5a; STUDY line 1015 gives 1734). |

Source: raw/L18_n_cells.txt, table L18_CELLS; section 25, row l18_n_cells.py.

**What the five change and do not change, as D-58 (3) records it** (Decision Register line 814): "the five AUDIT correction candidates carried from step 9 (AUDIT lines 305, 434, 436, 9560 and 12783; those at lines 434, 436 and 12783 are reported count cells; none changes the number of AUDIT records, the total of 197 points for the AUDIT, the 208 Audit Findings Register entries or any result, classification, severity word, latent label, KNOWN DEFECT position, status, treatment or finding) are put to Rama as one decision point with the topic package; at package approval he chooses whether the AUDIT stays as committed or the five cells are corrected in the AUDIT's approval revision, under the same exact-diff review and approval; nothing in the AUDIT is corrected before or without his express choice, and if the cells are corrected, the record is reconciled with the final AUDIT revision before the approval commit."

**Rama's two options at package approval** (no recommendation is made here):

- (a) The AUDIT is left as committed, and the five are listed as unresolved points.
- (b) The five cells are corrected in the AUDIT's approval revision, under the same exact-diff review and approval. Under D-58 (3), this record would then be reconciled with the final AUDIT revision before the approval commit.

**Every place in this record that quotes or counts one of the five cells.** l20_places.py scans the record outside this subsection 23.1 for the cells' AUDIT lines, their committed wording, the counts of AUDIT 14.3 row A, A-097, "L1-1735" and the labels N1 to N5. It lists each matching line by its section, with the cells concerned and the words matched. Under option (b), each place listed would be reconciled.

| Section | Cell(s) | Words matched | Excerpt of the line |
|---|---|---|---|
| 6.1 The 197 points for the AUDIT (AUDIT 2.2) as disposed | N3, N4 | A-097; CONFIRMED 130; answered 1; AUDIT line 12783; N4 | …does not decide the kind (AUDIT line 12793), unit: points: CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA 1 (A-005); answered 1 (A-097); allocation note 1 (A-103… |
| 6.1 The 197 points for the AUDIT (AUDIT 2.2) as disposed | N3 | A-097; AUDIT line 305; N3 | …NDED 16; NARROWED 9; CORRECTED 1; none of the four words 1 (A-097, whose 2.2 cell, AUDIT line 305, holds the subject text "Resting-exit cancel's result not read; CANCELLE… |
| 6.1 The 197 points for the AUDIT (AUDIT 2.2) as disposed | N3 | A-097 | …"OPEN FOR RAMA" and "allocation note" by 14.3's order) and A-097. |
| 6.1 The 197 points for the AUDIT (AUDIT 2.2) as disposed | N3 | A-097 | \| A-097 \| AU4, 8.2.1 \| P4 AP-04 \| answered \| none of the four words \| XF-04 \| 305 \| |
| 12.3 The part-level H34 lists (AUDIT 2.3) | N1, N2 | AUDIT line 434; AUDIT line 436; N1; N2 | …(AUDIT lines 432 to 440, unchanged). Its AU1 and AU3 cells (AUDIT lines 434 and 436) are two of the five cells of section 23.1 (N1 and N2): this record copies them as com… |
| 12.3 The part-level H34 lists (AUDIT 2.3) | N1 | 5.2.2 UNKNOWN items allocated to AU1 | \| AU1 \| 5.2.2 UNKNOWN items allocated to AU1 and the part-level H34 list \| 15 \| |
| 12.3 The part-level H34 lists (AUDIT 2.3) | N2 | 7.2.2 UNKNOWN items allocated to AU3 | \| AU3 \| 7.2.2 UNKNOWN items allocated to AU3 and the part-level H34 list \| 2 \| |
| 23.2 Other points | N3, N4 | A-097; CONFIRMED 130; answered 1; AUDIT line 12783; N4 | …14.3's order rule (AUDIT line 12779), as printed in row A (AUDIT line 12783, cell N4): CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA 1 (A-005); answered 1 (A-09… |
| 23.2 Other points | N3 | A-097 | …16; NARROWED 9; CORRECTED 1; no opening disposition word 1 (A-097). |

Source: raw/L20_places.txt, table L20_PLACES; section 25, row l20_places.py.

### 23.2 Other points

**The step-9 carry-over.** The committed record of step 9 is the Topic Completion Register's A11 entry (TCR line 206). It records the five correction candidates (section 23.1) and "two readings that the committed text does not decide" (S9-X02 and S9-X03 below). The IDs S9-P01, S9-P04, S9-X02 and S9-X03 are those of Claude's step-9 resolution, Revision 1 (working material, D-17), and are used here only as labels. Every count below is this record's own, by the script named.

- **S9-P01: the 197 points, counted by two conventions** (unit: part entries, one per row of AUDIT 2.2; 197 rows; l05_points.py).
  - By AUDIT 14.3's order rule (AUDIT line 12779), as printed in row A (AUDIT line 12783, cell N4): CONFIRMED 130; EXTENDED 48; NARROWED 15; OPEN FOR RAMA 1 (A-005); answered 1 (A-097); allocation note 1 (A-103); CORRECTED 1 (A-137).
  - By the opening word of each cell: CONFIRMED 170; EXTENDED 16; NARROWED 9; CORRECTED 1; no opening disposition word 1 (A-097).
  - 38 cells combine two dispositions; 14.3's order counts 32 of them as EXTENDED and 6 as NARROWED. The two conventions differ on 41 keys (section 6.1).
- **S9-P04: KNOWN DEFECT classes, two units** (l03_kd_severity.py).
  - AUDIT 14.2 counts record blocks: 212 blocks, that is 208 ISSUE and UNKNOWN / NOT ESTABLISHED records and 4 MATCH blocks. "considered, not given" 119 blocks; "not considered" 87 blocks.
  - Over the 208 ISSUE and UNKNOWN / NOT ESTABLISHED records, the derived placement gives 117 records for "considered, not given" (the 119 blocks include SB-02 and SB-46) and 85 records for "not considered" (the 87 blocks include XF-20 and SH-28).
  - The per-block placement is derived by 14.2's stated rule. It is not printed (INTERPRETATION), and it equals 14.2's per-part counts in every part (section 10.3).
  - The TCR gives the unit of its 119: "a count of record blocks, as in the AUDIT's section 14.2, whose 212 blocks include four MATCH records" (TCR line 208).
- **S9-X02: where the actual-behaviour cell of SB-45 begins in the Audit Findings Register.** No action is proposed. Two committed texts are involved:
  - the AUDIT's field line (AUDIT line 5665), which begins "- Actual behaviour and effective value (FACT about the file; Latent: no non-test code constructs SBM, SB-04): (1) A";
  - the AFR's cell 9 of SB-45 (AFR line 2225), which begins "no non-test code constructs SBM, SB-04): (1) A pass runs on whichever thread calls `on_tick`".

  The TCR records the question as a reading that stays unresolved (TCR line 206).
- **S9-X03: whether XF-61 and LC-25 count as "latent" in AUDIT 14.2's scripted count.**
  - 14.2's printed lists count 129 "latent" records with both (unit: records; l03_kd_severity.py). XF-61 is in the AU4 row (AUDIT line 12771) and LC-25 in the AU7 row (AUDIT line 12774).
  - Their own severity fields are quoted in section 10.4 (AUDIT lines 7590 and 11630).
  - The question is OPEN: Open Issues Register A11-72 and A11-73, which Rama answered OPEN on 19-Dec-2026. This record settles neither.

**This record's points, P-01 onward: none raised.** The checks that could raise one, and their outcome:

- Two committed sources that disagree: none found beyond the five cells of section 23.1 and the two readings above. Two differences of wording were checked and do not disagree in fact:
  - For 20 records, the Open Issues Register summary and the Audit Findings Register name different entries (section 11; l09_issues.py). An entry of batch B22 is not named in the register entry of step 8, or a related entry is named "beside it".
  - For A11-84 and A11-85, the summary Status cell and the entry's Status row are worded differently and both say OPEN, neither accepted nor rejected (l07_oir.py).
- A figure in the plan or the drafter brief that the scripts do not reproduce: none. Each figure, with this record's count:

| Figure (plan and brief) | This record's count | Unit | Script |
|---|---|---|---|
| 333 records | 333 | records (FP-41 retired, not counted) | l02_records.py |
| 194 ISSUE | 194 | records | l02_records.py |
| 14 UNKNOWN | 14 | records | l02_records.py |
| 125 MATCH | 125 | records | l02_records.py |
| 197 points | 197 | rows of AUDIT 2.2 | l05_points.py |
| 169 inherited items | 169 | rows of AUDIT 2.4 | l12_handoffs.py |
| 29 earlier-topic entries | 29 | rows of AUDIT 2.5 | l12_handoffs.py |
| 208 Audit Findings Register entries | 208 | rows of the A11 findings table | l04_afr.py |
| 129 "latent" | 129 | records in 14.2's printed lists | l03_kd_severity.py |
| 13 "minor" | 13 | records in 14.2's printed lists | l03_kd_severity.py |
| IC-001 to IC-032 | 32, each once | rows of the intent-sources file, section 3 | l10_ic_rs.py |
| RS-01 to RS-15 | 15, each once | rows of the intent-sources file, section 4 | l10_ic_rs.py |
| A11-01 to A11-85 | 85, each once, in order | Open Issues Register entries | l07_oir.py |

- Something that only the legacy code or Rama could settle: nothing new beyond the OPEN entries A11-01 to A11-85 (sections 19, 20 and 22) and the decision point of section 23.1.
- Candidates for 23.1 (for Claude): none.

## 24. Closure position

A11 is IN PROGRESS (Topic Completion Register, entry A11, TCR line 206). This record is a DRAFT of step 10, and steps 11 to 13 follow, each on its own approval (D-58). The table states where each condition of Document 04, section 11 stands at 10a51ac. It approves nothing and closes nothing.

| Condition (Document 04, section 11) | Position at 10a51ac, as recorded |
|---|---|
| Required investigation is complete. | The STUDY (DRAFT, 5b97a5a) and the AUDIT (DRAFT, Revision 1 with SC-1, e00a1e4) are committed and passed by ChatGPT's steps 5 and 7, the AUDIT with qualifications (TCR line 206). Neither is approved by Rama. What cannot be established is UNKNOWN / NOT ESTABLISHED under the runtime-evidence limit (sections 1.2, 8, 12 and 21). |
| The audit of section 5 is complete for every area and flow of the topic. | 333 records in seven parts: ISSUE 194, UNKNOWN / NOT ESTABLISHED 14, MATCH 125; FP-41 retired and not counted (section 9; l02_records.py). |
| Every issue found has been raised with Rama, and its agreed treatment or OPEN status is recorded. | Step 8 is complete, as the TCR records it (line 206). The 194 ISSUE findings have treatment T1, AGREED, in 80 groups (section 18). The 61 questions and readings were answered OPEN (A11-01 to A11-61; section 19), and so were the B22 items (A11-62 to A11-83; section 20). The 14 UNKNOWN / NOT ESTABLISHED records receive no treatment (section 18.1). |
| Study and audit findings are reconciled. | This DRAFT record (Part A with the AUDIT's refinements, section 6; Part B). Step 9's results were accepted by Rama on 20-Dec-2026 (TCR line 206). The five AUDIT correction candidates await Rama's choice at package approval (section 23.1). |
| Unknowns and open questions are recorded. | Part D (sections 19 to 23). |
| ChatGPT has reviewed every file of the topic package and reported the result to Rama. | Not yet: step 12. |
| Rama has approved the topic document and package. | Not yet: step 13. |
| The approved document is committed, and ChatGPT has verified the commit. | Not yet. |
| Topic status is updated. | IN PROGRESS (TCR line 206). |

Document 05, section 11.2 (closing with unresolved issues; D-24), as the committed files stand:

- Each unresolved item has been raised with Rama and answered OPEN, as recorded (sections 19, 20 and 22). The process deviations C-38 to C-44 were numbered by Rama's decisions and are neither accepted nor rejected (A11-84, A11-85).
- Each such item is in the Open Issues Register. l07_oir.py checked all 85 A11 entries: the five fields of Document 05, section 11.2 (question or discrepancy, impact, evidence, owner, next action) and the Status are present and not empty in all 85 (unit: entries), so no field is missing. The table below gives, for each entry, the register line of each field and the opening of its Status.
- The Topic Completion Register's A11 entry lists the open issues. Counted by l21_closure.py, its "Open issues" row (TCR line 211) names A11-01 to A11-85 (85 entries, ranges expanded), equal to the register's A11 section. It also names the 25 earlier entries whose Owner field names A11, which equal AUDIT 2.5's keys C-01 to C-25, and three entries that mention A11 in other fields (A10-34, A10-37, A10-40). The fourth reference-only entry of AUDIT 2.5, A09-10, is a "false match; not an A11 handoff" (section 15.2) and is not named there.
- The evidence and required coverage, otherwise: within the runtime-evidence limit (Document 06, section 4.2) and the security restriction (D-07) (section 1).
- Two items are not Open Issues Register entries. The UNKNOWN / NOT ESTABLISHED items and records are kept in the AUDIT (2.3) and the Audit Findings Register (section 21). The decision point on the five AUDIT cells is held by D-58 (3) and section 23.1.

| Entry | Question or discrepancy (OIR line) | Impact | Evidence | Owner | Next action | Status (the entry's Status row, to its first sentence) |
|---|---|---|---|---|---|---|
| A11-01 | present (L6672) | present (L6674) | present (L6673) | present (L6675) | present (L6677) | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved. |
| A11-02 | present (L6687) | present (L6689) | present (L6688) | present (L6690) | present (L6692) | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved. |
| A11-03 | present (L6702) | present (L6704) | present (L6703) | present (L6705) | present (L6707) | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved. |
| A11-04 | present (L6717) | present (L6719) | present (L6718) | present (L6720) | present (L6722) | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved. |
| A11-05 | present (L6732) | present (L6734) | present (L6733) | present (L6735) | present (L6737) | OPEN FOR RAMA (Rama answered OPEN, 17-Dec-2026); Phase 2 consideration: carried forward, not approved. |
| A11-06 | present (L6747) | present (L6749) | present (L6748) | present (L6750) | present (L6752) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-07 | present (L6762) | present (L6764) | present (L6763) | present (L6765) | present (L6767) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-08 | present (L6777) | present (L6779) | present (L6778) | present (L6780) | present (L6782) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-09 | present (L6792) | present (L6794) | present (L6793) | present (L6795) | present (L6797) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-10 | present (L6807) | present (L6809) | present (L6808) | present (L6810) | present (L6812) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-11 | present (L6822) | present (L6824) | present (L6823) | present (L6825) | present (L6827) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-12 | present (L6837) | present (L6839) | present (L6838) | present (L6840) | present (L6842) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-13 | present (L6852) | present (L6854) | present (L6853) | present (L6855) | present (L6857) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-14 | present (L6867) | present (L6869) | present (L6868) | present (L6870) | present (L6872) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-15 | present (L6882) | present (L6884) | present (L6883) | present (L6885) | present (L6887) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-16 | present (L6897) | present (L6899) | present (L6898) | present (L6900) | present (L6902) | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT records). |
| A11-17 | present (L6912) | present (L6914) | present (L6913) | present (L6915) | present (L6917) | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT records). |
| A11-18 | present (L6927) | present (L6929) | present (L6928) | present (L6930) | present (L6932) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-19 | present (L6942) | present (L6944) | present (L6943) | present (L6945) | present (L6947) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-20 | present (L6957) | present (L6959) | present (L6958) | present (L6960) | present (L6962) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-21 | present (L6972) | present (L6974) | present (L6973) | present (L6975) | present (L6977) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-22 | present (L6987) | present (L6989) | present (L6988) | present (L6990) | present (L6992) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-23 | present (L7002) | present (L7004) | present (L7003) | present (L7005) | present (L7007) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-24 | present (L7017) | present (L7019) | present (L7018) | present (L7020) | present (L7022) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-25 | present (L7032) | present (L7034) | present (L7033) | present (L7035) | present (L7037) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-26 | present (L7047) | present (L7049) | present (L7048) | present (L7050) | present (L7052) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-27 | present (L7062) | present (L7064) | present (L7063) | present (L7065) | present (L7067) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-28 | present (L7077) | present (L7079) | present (L7078) | present (L7080) | present (L7082) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-29 | present (L7092) | present (L7094) | present (L7093) | present (L7095) | present (L7097) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-30 | present (L7107) | present (L7109) | present (L7108) | present (L7110) | present (L7112) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-31 | present (L7122) | present (L7124) | present (L7123) | present (L7125) | present (L7127) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-32 | present (L7137) | present (L7139) | present (L7138) | present (L7140) | present (L7142) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-33 | present (L7152) | present (L7154) | present (L7153) | present (L7155) | present (L7157) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-34 | present (L7167) | present (L7169) | present (L7168) | present (L7170) | present (L7172) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-35 | present (L7182) | present (L7184) | present (L7183) | present (L7185) | present (L7187) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-36 | present (L7197) | present (L7199) | present (L7198) | present (L7200) | present (L7202) | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT records). |
| A11-37 | present (L7212) | present (L7214) | present (L7213) | present (L7215) | present (L7217) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-38 | present (L7227) | present (L7229) | present (L7228) | present (L7230) | present (L7232) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-39 | present (L7242) | present (L7244) | present (L7243) | present (L7245) | present (L7247) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-40 | present (L7257) | present (L7259) | present (L7258) | present (L7260) | present (L7262) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-41 | present (L7272) | present (L7274) | present (L7273) | present (L7275) | present (L7277) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-42 | present (L7287) | present (L7289) | present (L7288) | present (L7290) | present (L7292) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-43 | present (L7302) | present (L7304) | present (L7303) | present (L7305) | present (L7307) | History: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-44 | present (L7317) | present (L7319) | present (L7318) | present (L7320) | present (L7322) | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT records). |
| A11-45 | present (L7332) | present (L7334) | present (L7333) | present (L7335) | present (L7337) | Reading: OPEN QUESTION (Rama answered OPEN, 18-Dec-2026; neither reading chosen; KNOWN DEFECT contested, none given, as the AUDIT records). |
| A11-46 | present (L7347) | present (L7349) | present (L7348) | present (L7350) | present (L7352) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-47 | present (L7362) | present (L7364) | present (L7363) | present (L7365) | present (L7367) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-48 | present (L7377) | present (L7379) | present (L7378) | present (L7380) | present (L7382) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-49 | present (L7392) | present (L7394) | present (L7393) | present (L7395) | present (L7397) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-50 | present (L7407) | present (L7409) | present (L7408) | present (L7410) | present (L7412) | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; no recollection given). |
| A11-51 | present (L7422) | present (L7424) | present (L7423) | present (L7425) | present (L7427) | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; no recollection given). |
| A11-52 | present (L7437) | present (L7439) | present (L7438) | present (L7440) | present (L7442) | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; no recollection given). |
| A11-53 | present (L7452) | present (L7454) | present (L7453) | present (L7455) | present (L7457) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-54 | present (L7467) | present (L7469) | present (L7468) | present (L7470) | present (L7472) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-55 | present (L7482) | present (L7484) | present (L7483) | present (L7485) | present (L7487) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-56 | present (L7497) | present (L7499) | present (L7498) | present (L7500) | present (L7502) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-57 | present (L7512) | present (L7514) | present (L7513) | present (L7515) | present (L7517) | Recollection: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; no recollection given). |
| A11-58 | present (L7527) | present (L7529) | present (L7528) | present (L7530) | present (L7532) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-59 | present (L7542) | present (L7544) | present (L7543) | present (L7545) | present (L7547) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-60 | present (L7557) | present (L7559) | present (L7558) | present (L7560) | present (L7562) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-61 | present (L7572) | present (L7574) | present (L7573) | present (L7575) | present (L7577) | History: OPEN QUESTION (Rama answered OPEN, 19-Dec-2026; the historical intent stays NOT ESTABLISHED). |
| A11-62 | present (L7587) | present (L7589) | present (L7588) | present (L7590) | present (L7592) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-63 | present (L7602) | present (L7604) | present (L7603) | present (L7605) | present (L7607) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-64 | present (L7617) | present (L7619) | present (L7618) | present (L7620) | present (L7622) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-65 | present (L7632) | present (L7634) | present (L7633) | present (L7635) | present (L7637) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-66 | present (L7647) | present (L7649) | present (L7648) | present (L7650) | present (L7652) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-67 | present (L7662) | present (L7664) | present (L7663) | present (L7665) | present (L7667) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-68 | present (L7677) | present (L7679) | present (L7678) | present (L7680) | present (L7682) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-69 | present (L7692) | present (L7694) | present (L7693) | present (L7695) | present (L7697) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-70 | present (L7707) | present (L7709) | present (L7708) | present (L7710) | present (L7712) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-71 | present (L7722) | present (L7724) | present (L7723) | present (L7725) | present (L7727) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-72 | present (L7737) | present (L7739) | present (L7738) | present (L7740) | present (L7742) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-73 | present (L7752) | present (L7754) | present (L7753) | present (L7755) | present (L7757) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-74 | present (L7767) | present (L7769) | present (L7768) | present (L7770) | present (L7772) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-75 | present (L7782) | present (L7784) | present (L7783) | present (L7785) | present (L7787) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-76 | present (L7797) | present (L7799) | present (L7798) | present (L7800) | present (L7802) | OPEN (Rama answered OPEN, 19-Dec-2026): no R1 or R2 decision. |
| A11-77 | present (L7812) | present (L7814) | present (L7813) | present (L7815) | present (L7817) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. |
| A11-78 | present (L7827) | present (L7829) | present (L7828) | present (L7830) | present (L7832) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. |
| A11-79 | present (L7842) | present (L7844) | present (L7843) | present (L7845) | present (L7847) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. |
| A11-80 | present (L7857) | present (L7859) | present (L7858) | present (L7860) | present (L7862) | OPEN (Rama answered OPEN, 19-Dec-2026): the resolution is neither approved nor rejected; the row stays visible (AUDIT 15.4 and 15.5), and the AUDIT (DRAFT) keeps its Revision 1 text. |
| A11-81 | present (L7872) | present (L7874) | present (L7873) | present (L7875) | present (L7877) | OPEN (Rama answered OPEN, 19-Dec-2026): the seven rows stay unresolved method, coverage and count points. |
| A11-82 | present (L7887) | present (L7889) | present (L7888) | present (L7890) | present (L7892) | OPEN (Rama answered OPEN, 19-Dec-2026): C-19 to C-37 are neither accepted nor rejected; their effects stay Claude's own reports, not verified independently by ChatGPT; not described as compliance; no C-38 for the nonexistent-file attempt. |
| A11-83 | present (L7902) | present (L7904) | present (L7903) | present (L7905) | present (L7907) | OPEN (Rama answered OPEN, 19-Dec-2026): nothing is prepared, installed, activated or applied. |
| A11-84 | present (L7917) | present (L7919) | present (L7918) | present (L7920) | present (L7922) | OPEN: numbered by Rama's decision of 19-Dec-2026; neither accepted nor rejected; their effects stay Claude's own reports, not independently verified; not described as compliance. |
| A11-85 | present (L7932) | present (L7934) | present (L7933) | present (L7935) | present (L7937) | OPEN: numbered by Rama's decisions of 20-Dec-2026; neither accepted nor rejected; their effects stay Claude's own reports, not independently verified; not described as compliance. |

Source: raw/L07_oir.txt, table L07_OIR_CLOSURE; section 25, row l07_oir.py. The TCR check: raw/L21_closure.txt; section 25, row l21_closure.py.

"Closure does not mean resolution: open issues stay visible and are carried forward (section 11.3)." (Document 05, section 11.2.)

## 25. Evidence index

The tables of this section are made by l19_evidence.py from the pins files and the drafting helper's own scripts and raw files. Every committed file was read at 10a51ac with "git show", and its SHA-256 was checked against the pin. Long passages were read from the drafting helper's cached copies, whose SHA-256 l01_cache.py verifies.

### 25.1 Committed files

The 33 committed files pinned for step 10 (unit: files). For each, the SHA-256 of "git show 10a51ac:path" (first 8 characters) and the last commit as the pins file writes it.

| Committed file (path under the repository) | SHA-256, first 8 | Last commit (as pinned) |
|---|---|---|
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/A11_AUDIT_2026-12-16.md | f04343e8 | e00a1e4 |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/A11_STUDY_2026-12-12.md | fc61ea51 | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md | 18e8f4b5 | 84749ee |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md | 443a50e5 | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md | 1da6457c | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md | e4ac2bd1 | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md | 46e9fb80 | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md | 89b6dad6 | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md | baa1a988 | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md | 88c976d2 | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md | 1a90301c | 5b97a5a |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md | b5e40992 | 5b97a5a |
| doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md | 6a59a5a0 | b931af7 |
| doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md | 77eaca0f | 10a51ac |
| doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md | 18e3dde9 | 10a51ac |
| doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/DECISION_REGISTER_2026-11-04.md | e3b2541b | 10a51ac |
| doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/SOURCE_INVENTORY_2026-11-04.md | 9f76c4d6 | dcdc0c5 |
| doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/04_TOPIC_INVESTIGATION_WORKFLOW_AND_AI_CONTINUITY_PROTOCOL_2026-11-03.md | 07276b8c | 08b3bcb |
| doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/05_PROJECT_GOVERNANCE_AND_DECISION_CONTROL_2026-11-03.md | 366ba445 | 08b3bcb |
| doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/06_TECHNICAL_ENVIRONMENT_TOOLS_AND_RESEARCH_SOURCES_2026-11-03.md | 4a5bc654 | 6574d4c |
| doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/07_REPOSITORY_DOCUMENTATION_AND_RECORD_MANAGEMENT_2026-11-03.md | 4f6206a4 | 08b3bcb |
| doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/08_LEGACY_STUDY_AND_AUDIT_METHODOLOGY_2026-11-03.md | 08bf9b7c | 08b3bcb |
| doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md | a022fb38 | dcdc0c5 |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/A01_RECONCILED_TOPIC_RECORD_2026-11-06.md | 2bdf4c80 | b25c7e1 |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A02_CONFIGURATION_AND_EFFECTIVE_SETTINGS/A02_RECONCILED_TOPIC_RECORD_2026-11-09.md | a06a3254 | b41006e |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A03_DATABASE_PERSISTENCE_MIGRATIONS_AND_BACKUPS/A03_RECONCILED_TOPIC_RECORD_2026-11-11.md | 7a4d1fd6 | 6bc2dd2 |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A04_BROKER_INTERFACE_AUTHENTICATION_AND_BROKER_STATE/A04_RECONCILED_TOPIC_RECORD_2026-11-14.md | dcd35f5f | 946468c |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A05_MARKET_DATA_INSTRUMENTS_AND_EXTERNAL_REFERENCE_DATA/A05_RECONCILED_TOPIC_RECORD_2026-11-17.md | eeecbfcf | 4049917 |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A06_SIGNAL_INTAKE_AND_WEBHOOK_LIFECYCLE/A06_RECONCILED_TOPIC_RECORD_2026-11-20.md | ca099d8f | b243758 |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A07_STRATEGIES_SCREENING_FILTERING_AND_TRADE_DECISION/A07_RECONCILED_TOPIC_RECORD_2026-11-25.md | fff92e8d | cdb0ee5 |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A08_TECHNICAL_ANALYSIS_SR_AND_RETEST_CONTEXT/A08_RECONCILED_TOPIC_RECORD_2026-11-30.md | d90b0616 | 95abcca |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md | de1ec711 | 3d46edb |
| doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md | d2709d26 | 8da2d19 |

Source: raw/L19_evidence.txt, table L19_FILES; this section, script l19_evidence.py.

### 25.2 Scripts

There is one row per script in draft/work/. The command is the exact one used: every script was run as "python3 -I -B" with its full path. The input commit is 10a51ac. Inputs are taken from the script's own source by l19_evidence.py: the pinned files it reads, each with its SHA-256 (first 8), and the fixed files it opens. Each script's docstring states its method, units and output. Two outputs carry no hash here: raw/L95_insert.txt changes when this index is inserted, and raw/L19_evidence.txt holds this table. Both, with raw/L99_selfcheck.txt, are hashed in the drafting helper's hand-back. l19_evidence.py itself is described here: it is run as "python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l19_evidence.py" on the same inputs, and it writes raw/L19_evidence.txt. l99_selfcheck.py makes the scripted parts of the drafting helper's self-check (raw/L99_selfcheck.txt); the self-check itself is DRAFTER_SELF_CHECK_2026-12-20.txt, beside this record.

| Script | SHA-256 | Exact command | Input commit | Inputs (pinned SHA-256, first 8) | Raw output file (SHA-256) | Output count |
|---|---|---|---|---|---|---|
| l00_pins.py | 8d8eebe9cb958809e7c3ab45b6aac14ec8facb6013731fbf3029dce513bfdb94 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l00_pins.py | 10a51ac | inputs/COMMITTED_PINS.tsv; inputs/PROVENANCE_PINS.tsv | raw/L00_pins.txt (260fb08f61df40f278515936f8927467a26581f0761c59788cfc762ecbdc5c65) | lines 56; tables 0 |
| l01_cache.py | 75e6737196c8eeac53a294d218387d4cc310fa19bd0d95a334cf15194a1978e0 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l01_cache.py | 10a51ac | inputs/COMMITTED_PINS.tsv; all 33 pinned files | raw/L01_cache.txt (df7d79aeb3a0524c0c867c5ffde18bcb03b6dd64f09e9dbae3801d0dd6293452) | lines 38; tables 0 |
| l02_records.py | 762698a7a79123729b23f697d0ca8564b2127b0a227996dfa20a95899c72449e | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l02_records.py | 10a51ac | AUDIT (f04343e8); inputs/COMMITTED_PINS.tsv | raw/L02_records.txt (4f478792d1a7e2bb843e9a44cce4cca9386cad800ba6f2629533d1ce5da42a3e) | lines 413; tables 2 (data rows: L02_TOTALS 8; L02_MATCH 7) |
| l03_kd_severity.py | 06a8b01a2ad13ed5de7948d23fab9ed2c5e479209f94c2f974270d109ff85c32 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l03_kd_severity.py | 10a51ac | AUDIT (f04343e8) | raw/L03_kd_severity.txt (bb868962d7c47a2e2c5f625efdd910880cce4c0566a319006309e8f3822c4068) | lines 110; tables 2 (data rows: L03_KD_PRINTED 8; L03_KD_DERIVED 6) |
| l04_afr.py | d23bdbf9d713d7ae2b88d8636079ace4af20a5a234886de1c36f51cd597cae4f | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l04_afr.py | 10a51ac | AFR (6a59a5a0); AUDIT (f04343e8) | raw/L04_afr.txt (711c5bf3eacc1aa0a271461ff0d0ce25b85ccc8271f81f9b7974ecc22f87c68f) | lines 389; tables 0 |
| l05_points.py | faf7740ae7d4bc5b00d105ba7799d955a29edd75e2ac3b809ff90e2a56059c58 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l05_points.py | 10a51ac | AUDIT (f04343e8) | raw/L05_points.txt (73168f1ff1820dfee41767487f895757e68fb30974ded0149054d04bf5201bf4) | lines 186; tables 2 (data rows: L05_NOT_CONFIRMED 67; L05_13_2_STUDY 24) |
| l06_study.py | 5e49a0ba79f1f10ba52bb7c704ac024ad08289bfe26b3cff970f762e9040e078 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l06_study.py | 10a51ac | AUDIT (f04343e8); STUDY (fc61ea51) | raw/L06_study.txt (ff5ca53bbe65a74b09a641483a1c5838f1a7d7960fede2e2815b2f6bd3f394f2) | lines 610; tables 0 |
| l07_oir.py | 4eac150045056d76df9d5adecae27b7d13849d982e2e77fb4f7a7b52769cdb3e | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l07_oir.py | 10a51ac | OIR (77eaca0f) | raw/L07_oir.txt (c6c4520e1c57a2dd90ceabee7e4e0bff4690d1b3e4a1fd6f1a98ec650ea50f71) | lines 298; tables 3 (data rows: L07_OIR_Q 61; L07_OIR_B22 22; L07_OIR_CLOSURE 85) |
| l08_unknowns.py | 278a9a1efc0e8d6bee48f042c24a76857b6021e9022514a1ecd06829a9f6912b | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l08_unknowns.py | 10a51ac | AFR (6a59a5a0); AUDIT (f04343e8); OIR (77eaca0f); STUDY (fc61ea51); imports l07_oir.py (functions only; the files are read here) | raw/L08_unknowns.txt (865078c1cf0ef30faf8691a700f920eba44a861716cacfa1b0ea7ac5fe519471) | lines 90; tables 4 (data rows: L08_STUDY_U 18; L08_AUDIT_2_3 18; L08_AUDIT_2_3_PARTS 7; L08_UNKNOWN_RECORDS 14) |
| l09_issues.py | c51ab8a829402da51b18c21d07f4ac68d45eb9d7eb669143422f4a59d234be83 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l09_issues.py | 10a51ac | AFR (6a59a5a0); AUDIT (f04343e8); OIR (77eaca0f); imports l07_oir.py (functions only; the files are read here) | raw/L09_issues.txt (ddb186f3fc4b567e9d0a4d2d335e6a6b15bd1b57feea37ddf9190c410ba01863) | lines 263; tables 7 (data rows: L09_ISSUES_AU1 20; L09_ISSUES_AU2 32; L09_ISSUES_AU3 31; L09_ISSUES_AU4 37; L09_ISSUES_AU5 27; L09_ISSUES_AU6 30; L09_ISSUES_AU7 17) |
| l10_ic_rs.py | b3218a40051c9bf23d50b815cf8cce7ded95f8234b258cf08db5505c8a7de7fa | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l10_ic_rs.py | 10a51ac | ISF (18e8f4b5) | raw/L10_ic_rs.txt (cc1d54b983cbba37b606173873e8e340e5e920baf23e7a1785b677e8b3cbb4c6) | lines 64; tables 2 (data rows: L10_IC 32; L10_RS 15) |
| l11_questions.py | 90ae787111478a619a4f1bec900575052f71ac56db092a3105374ce11ef996f5 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l11_questions.py | 10a51ac | AUDIT (f04343e8); OIR (77eaca0f); imports l07_oir.py (functions only; the files are read here) | raw/L11_questions.txt (9c2ab241c5c5d9a42d2059aece18df15ff9cac72fa27e4098ec8299246ce12f2) | lines 80; tables 2 (data rows: L11_QUESTIONS 51; L11_OTHER 10) |
| l12_handoffs.py | 47e7bd0ac7cab661feb64c3feaaf7fad55a4d9d995880d462094371b9a1fd805 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l12_handoffs.py | 10a51ac | AUDIT (f04343e8) | raw/L12_handoffs.txt (e8e4adb6223b01114cab3d6de52ee76c7f2d94cd6daec45e4731eec63f5690ee) | lines 251; tables 3 (data rows: L12_INHERITED 169; L12_OIR_ENTRIES 29; L12_13_1 27) |
| l13_decisions.py | 1e17c8469dd1e3f92d3207a520399a9547161ac49fabbc5229965c00b3470b6e | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l13_decisions.py | 10a51ac | AFR (6a59a5a0); TCR (18e3dde9); imports l04_afr.py (functions only; the files are read here) | raw/L13_decisions.txt (a5b54cb534a4099bc230dbe3c9987b5bf515f8008f1be384b00836361643a1b9) | lines 59; tables 2 (data rows: L13_BATCHES 26; L13_COMMITS 9) |
| l14_treatments.py | 8e5fad7fb3e43164a7ba7523bd58b9bc467b49792341a782260cf74e34d705d6 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l14_treatments.py | 10a51ac | AFR (6a59a5a0); OIR (77eaca0f); imports l04_afr.py, l07_oir.py (functions only; the files are read here) | raw/L14_treatments.txt (14b42f44ac516ce4043bea72cce64b4b01ca546de9e7f0242a97585645595153) | lines 222; tables 5 (data rows: L14_GROUPS 80; L14_RECOMMENDATIONS 80; L14_BATCH_NOTES 8; L14_UNKNOWN 14; L14_B22 3) |
| l15_open.py | 5b27d09f8c5f9aca9016becb98c4801d663a8efbc2a9eb280ab53dcceef3b372 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l15_open.py | 10a51ac | AUDIT (f04343e8); OIR (77eaca0f); imports l07_oir.py (functions only; the files are read here) | raw/L15_open.txt (8d947e239c8908f84d817759fa194a43ccbb0268e57fed1098287c670d9d0613) | lines 55; tables 3 (data rows: L15_13_2_PARTS 8; L15_13_2_RES10 8; L15_15_4 18) |
| l16_carried.py | 977be0357c9c8f97557bfd0da3fe1c6f1acdae23bb01b73669e9d52158ecd643 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l16_carried.py | 10a51ac | AFR (6a59a5a0); AUDIT (f04343e8); OIR (77eaca0f); imports l04_afr.py, l07_oir.py (functions only; the files are read here) | raw/L16_carried.txt (b357a7da18df41aeed753e8307d2eaf4d51188e6afc90b22326c0e14d92bb755) | lines 27; tables 1 (data rows: L16_U_ITEMS 18) |
| l17_deviations.py | e586739f87c90b24060ddc46d60e6d44b23c3fd90c4ce1b7c06c24fbca4c2dcc | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l17_deviations.py | 10a51ac | AUDIT (f04343e8); DR (e3b2541b); OIR (77eaca0f); TCR (18e3dde9); imports l07_oir.py (functions only; the files are read here) | raw/L17_deviations.txt (782eedd1f440403e86fd94f5a02ae0539da42b5d73f0b7abba94115440e4f1b4) | lines 68; tables 1 (data rows: L17_DEVIATIONS 58) |
| l18_n_cells.py | cc5bf670c28da418df232bb28089200f5830df7ce4110fa88ebecda2f7bfe919 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l18_n_cells.py | 10a51ac | AUDIT (f04343e8); inputs/PROVENANCE_PINS.tsv; Claude's step-10 notes (working material, b3740945); the AUDIT at 35a0516 (compared) | raw/L18_n_cells.txt (e81357c51daab7387ba1059747a2c0ad1fe655c44537fd6f0e3646c2a374c177) | lines 13; tables 1 (data rows: L18_CELLS 5) |
| l20_places.py | a5622f26a881a51608999bc80ee0fe3340fae275a3eb0a3b2d8c2cf4cbeb1a29 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l20_places.py | 10a51ac | the record (draft) | raw/L20_places.txt (7ee53d2125bc9dc394cfb8c07337316ef8d03d4a44c1e950b08145a14d27142e) | lines 17; tables 1 (data rows: L20_PLACES 9) |
| l21_closure.py | 41b5f6b85518a7a88cdb1c0280974a99255d0417250ff11745c0ac3aa635bc6d | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l21_closure.py | 10a51ac | AUDIT (f04343e8); OIR (77eaca0f); TCR (18e3dde9); imports l07_oir.py (functions only; the files are read here) | raw/L21_closure.txt (31d5b26e0b5fdbceac0df9b02ddc054c9fb4928e607a3998ab14bea6a301011b) | lines 8; tables 0 |
| l95_insert.py | 675cf76b6f5d1dbbc3427936c53ee13562a92c3a329a0dfd4417f322c8faaaff | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l95_insert.py | 10a51ac | the record (draft); draft/raw/*.txt | raw/L95_insert.txt (hashed in the hand-back) | see the hand-back |
| l99_selfcheck.py | 7900602af5dabebca976c0de4e0c6be709b61f9794b2e72dd99da2c6bd7ebb84 | python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l99_selfcheck.py | 10a51ac | AFR (6a59a5a0); AUDIT (f04343e8); DR (e3b2541b); ISF (18e8f4b5); OIR (77eaca0f); STUDY (fc61ea51); TCR (18e3dde9); inputs/COMMITTED_PINS.tsv; the record (draft); imports l04_afr.py, l07_oir.py (functions only; the files are read here) | raw/L99_selfcheck.txt (hashed in the hand-back) | see the hand-back |
| lib.py | 7555a26f684954f8a8d3adf8477c38d49cc676b704ec9e6ece0114bb86fcca74 | python3 -I -B (imported, not run) | 10a51ac | inputs/COMMITTED_PINS.tsv | none (a module) | - |

Source: raw/L19_evidence.txt, table L19_SCRIPTS; this section, script l19_evidence.py.

### 25.3 Working material (named as such)

These files are not committed (D-17) and are never cited as committed evidence. Each is used only where this record says so:

- the step-10 plan, Revision 1: its structure, through the drafter brief;
- the step-9 resolution, Revision 1: the labels S9-P01, S9-P04, S9-X02 and S9-X03 in section 23.2;
- Claude's step-10 notes: the candidate values in section 23.1.

| Working material (not committed; D-17) | SHA-256, first 8 |
|---|---|
| A11_STEP10_PLAN_REV1_FOR_CHATGPT_REVIEW_2026-12-20.txt | 3e77717f |
| A11_STEP9_RESOLUTION_REV1_2026-12-20.txt | 9edc5249 |
| A11_STEP10_NOTES_AUDIT_CORRECTION_CANDIDATES_2026-12-20.txt | b3740945 |

Source: raw/L19_evidence.txt, table L19_WORKING; this section, script l19_evidence.py.

### 25.4 Verification of the tables

Every table that this record carries from a raw file was inserted by l95_insert.py in place of a placeholder line, with its lines unchanged. raw/L95_insert.txt records, for each table block of the raw files, its data rows, its SHA-256 and whether it stands in the record verbatim and contiguous. Each table carries a "Source:" line under it that names its raw file and table.
