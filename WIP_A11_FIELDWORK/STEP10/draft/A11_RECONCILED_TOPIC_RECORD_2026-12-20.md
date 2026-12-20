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

STATUS: IN PROGRESS

## 5. Cross-topic boundaries

STATUS: IN PROGRESS

## 6. Refinements the AUDIT made to the STUDY

STATUS: IN PROGRESS

## 7. The existing technical records, as the AUDIT used them

STATUS: IN PROGRESS

## 8. What the study could not establish

STATUS: IN PROGRESS

---

# PART B — AUDIT CONCLUSIONS

## 9. Method and totals

STATUS: IN PROGRESS

## 10. KNOWN DEFECTs and severity words

STATUS: IN PROGRESS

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
