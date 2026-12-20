# A11 RECONCILED TOPIC RECORD — Position Management, Protection and Trade Exits

STATUS: IN PROGRESS

**Status:** DRAFT (A11 step 10; Decision Register D-58): prepared by the read-only drafting helper from the files committed at algocore_system main 10a51ac only; not yet checked; not approved; A11 is not closed.

**Date:** STATUS: IN PROGRESS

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
- 8.11 to 8.13: P6-S134 to P6-S136; P6 answers 12 primary L1 items, adds two, and six M1 records first; P6-S137 (UNKNOWN / NOT ESTABLISHED) and P6-S138, P6-S139 (points for the AUDIT) are carried in STUDY sections 17 and 18; P6-S140, P6-S141 and P6-S143 in section 14 [refined: records observation on P6-S140, AUDIT lines 12633 and 12659]; P6-S142 is answered by the approved index, as P7-S131 (STUDY 19.2).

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

- What was read: the AUDIT read, at algocore_system 5537631, "the five existing legacy technical records" (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/) with the STUDY, the registers, Documents 04, 06 and 08, the approved A01 to A10 AUDITs and RECONCILED TOPIC RECORDS and the Index (AUDIT 1.4, line 33). They are not among this record's pinned inputs and were not opened for this record.
- How they were used: as one of the Document 04 section 5.1 intent-source families, "Documents and legacy technical records", which every part searched and every check searched again (AUDIT section 3, lines 1047 and 1054: 7 parts with a search entry; 41 IS numbers named in the checks' additions, as corrected at Claude's independent check, CC-027, line 1062). All legacy intent sources are HISTORICAL, and legacy texts that state runtime facts, including runtime counts, are HISTORICAL accounts (AUDIT 1.6, line 53; 1.9, line 75); for example IS-353, docs/audit/tick_candle_dormancy_25jul2026.md, "its production counts are not used as evidence, SH-29" (AUDIT line 10445). From the technical records themselves the intent-sources file carries IS-172, 02_REPOSITORY_AND_FILE_MAP.md L3515 and L2028 at 5537631 (intent-sources file line 253; AUDIT line 5981).
- Records observations on them (AUDIT 13.2; observations only, no record changed): RO-04, 02_REPOSITORY_AND_FILE_MAP.md L1896 "Incomplete: it lists OP line 1906 among "Telegram sends via notifier.send" without noting that this call omits the required `severity` argument and so never sends (RO-01)"; "Descriptive record; no intent source taken from" it (AUDIT line 12265); CI-06, the same record's L1659, "Descriptive and incomplete for P1" on the kill switch's "last-mile gate" (AUDIT line 12297); the AU3 draft's notes 3 and 4 on L2028 (the construction of SmartTgtManager is unconditional at 970aabf; only the production half stays UNKNOWN, SB-33) and on L3515 (which agrees with the two dormant files' sizes, SB-41) (AUDIT lines 12361 to 12366); the AU4 check: "Errors in existing technical records or other topics' records: none found" (AUDIT line 12465).
- Earlier topics' approved records and registers were a family of their own ("Earlier approved records and registers", AUDIT line 1059); A11's side of earlier topics' items is in section 15.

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

STATUS: IN PROGRESS

## 12. The UNKNOWN / NOT ESTABLISHED items

STATUS: IN PROGRESS

## 13. Intent-source conflicts

STATUS: IN PROGRESS

## 14. The STUDY's and the AUDIT's questions and their Open Issues Register entries

STATUS: IN PROGRESS

## 15. Cross-topic handoffs

STATUS: IN PROGRESS

---

# PART C — RAMA'S DECISIONS

## 16. How the decisions were made

STATUS: IN PROGRESS

## 17. Rama's statements about the legacy system

STATUS: IN PROGRESS

## 18. The treatments

STATUS: IN PROGRESS

---

# PART D — UNRESOLVED OPEN ITEMS

## 19. Questions and readings OPEN

STATUS: IN PROGRESS

## 20. The B22 entries and the records observations

STATUS: IN PROGRESS

## 21. UNKNOWN items carried forward

STATUS: IN PROGRESS

## 22. Process deviations

STATUS: IN PROGRESS

## 23. Points carried forward

STATUS: IN PROGRESS

### 23.1 Points put to Rama with the package

STATUS: IN PROGRESS

### 23.2 Other points

STATUS: IN PROGRESS

## 24. Closure position

STATUS: IN PROGRESS

## 25. Evidence index

STATUS: IN PROGRESS
