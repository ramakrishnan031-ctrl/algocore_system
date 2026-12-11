## 1. Purpose, scope, exclusions, baseline and method

### 1.1 Purpose and scope

The study records, as facts with file and line references, how the legacy system manages an open position from the entry fill to the closed trade, at the fixed baseline: the first protective stop-loss and target after an entry fill, what happens when protection fails, the retries and the emergency exit, the smart target, breakeven and stop-loss breach managers, structure exits, exit-leg events and exit fills, the close of the trade, CNC GTT protection, and the slippage and shadow records. Scope (Master System Investigation Index, entry A11): the open-position lifecycle, stop-loss and target management, breakeven, stop-loss breach handling, structure exits, retries, CNC GTT protection and post-entry trade state, in the nine index paths `orders/smart_tgt_manager.py`, `orders/breakeven_manager.py`, `orders/sl_breach_monitor.py`, `orders/structure_exit_manager.py`, `orders/tgt_retry_manager.py`, `orders/slippage_recorder.py`, `orders/shadow_tracker.py`, `orders/cnc_gtt.py` and `orders/cnc_gtt_monitor.py` (4,886 lines at the baseline; INV-S01, INV-S02), and, under D-52 D1, the protective and exit work inside A10's files (ledger table L3, rows FH-01 to FH-35; INV-S03). The study also records the A11 side of the 109 inherited items and of the 54 records whose Owner text names A11 (D-52 D2, D3; section 15).

### 1.2 Exclusions and boundaries

- D-52 D1: inside A10's files (OP, LIM, OM, FEE, CO) A11 studies rows FH-01 to FH-35 of ledger table L3 (FH-03 and FH-04 for their exit-leg branches only); the files stay A10's. FH-36 (the seven D-49 carve-out calls), FH-37 (the fill-map rehydration) and FH-38 (the entry-path branches that touch the SL and TGT legs) are cited only; where an A11 answer relies on one of their facts, that fact is proved from the cited lines (INV-S03; evidence file 8, section 2).
- D-49 Q1 (b): all protective stop-loss and target placement, including the first protective orders placed right after an entry fills, is A11's; A10 recorded the handoff point and the caller-side facts at the carve-out calls, which A11 cites (FH-36) without studying them again.
- A04 (the adapter, the order monitor, the position helpers and the broker-state mapping): the call made, the arguments and the return or exception contract A11 relies on. A09 (prices, stop, target and R:R formulas, sizing, risk and capital): the call site, the inputs passed, the value returned and what A11 does with it; no A09 formula is re-audited. A12 (session close, square-off orchestration, closure classification, reconciliation): a pointer at the point where A11 hands off (section 9.5). A13 (the kill switch, the hard kill and the soft kill): the call and its consequence for the position only. A15 (`scripts/reconstruct_excursions.py`, reports, the dashboard and effect telemetry) and A19 (`scripts/t2_cnc_gtt_realtest.py`): boundary only (sections 7.11, 8.10 and 14). A01 (`main.py`): wiring and call sites only; A02: the keys read, where, and the code default or fallback; A03: A11's own reads and writes, their order and their predicates; A05 and A08: their outputs as A11 consumes them.
- Live-only (project rule): where the code branches on paper or live mode, the Live branch is studied; a paper branch is read only as far as needed to establish the Live behaviour.
- No earlier topic's ID, owner, classification, status or treatment is changed; earlier topics' Open Issues Register entries stay with their topics. No V2 design, no recommendation, no fix.

### 1.3 Fixed baseline

trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21), DEAD / REFERENCE ONLY, read from a local read-only clone; project records at algocore_system `main`, `1c164c9`. The line counts and bytes of every legacy file cited, and the owner of each from the Master System Investigation Index, are in evidence file 8 (INV-S01 to INV-S06).

### 1.4 Method

- D-52 D4: the STUDY was done in seven parts, each written by one read-only helper and checked statement by statement by a second, in eight rounds of at most two helpers (runs 1 to 14). After each round Claude checked the returns and resolved every checker verdict by the code (E4 records), ChatGPT reviewed each round, and Rama gave the go for the next.
- Runs (11-Dec-2026 unless stated; IST): Round 1, runs 1 and 2, the P1 and P2 writers, 12:06 to 12:50; Round 2, runs 3 and 4, the P1 and P2 checkers, 13:39 to 14:32; Round 3, runs 5 and 6, the P3 and P4 writers, 15:28 to 16:15; Round 4, runs 7 and 8, the P3 and P4 checkers, 17:40 to 18:00; Round 5, runs 9 and 10, the P5 and P6 writers, 19:00 to 19:33; Round 6, runs 11 and 12, the P5 and P6 checkers, 21:00 to 21:25; Round 7, run 13, the P7 writer, 22:19 to 23:13; Round 8, run 14, the P7 checker, 23:38 (11-Dec) to 00:25 (12-Dec); Round 9, run 15, this assembly; Round 10, run 16, the assembly check; then Claude's independent check.
- Model and effort: Claude Opus 5.5 throughout. D-52 D5 set max effort for helpers on 11 and 12 December 2026; Rounds 1 to 3 ran at max. Rounds 4 to 8 ran at xhigh effort, each authorised by Rama before the round as a separate variation from D-52 D5 (11-Dec-2026: Round 4 at 17:19 and 17:39 IST; Round 5 at 18:29; Round 6 at 20:59; Round 7 at 22:19; Round 8 at 23:37). D-52 is unchanged, and the variations are recorded in a new Decision Register entry with this STUDY's commit. [Round 9 and 10 effort: completed by Claude at the independent check]
- Recorded deviations: in Round 2, the P1 checker had an 18-minute gap between saves, and the P2 checker wrote a file under /tmp (deleted); in Round 4, both checkers saved in batches larger than 25 statements (with no 15-minute gap); in Round 5, the P5 writer made two access slips (it read the line counts of other parts' progress logs, and one unfiltered search printed lines of two legacy documents); in Round 8, from 23:52 IST the P7 checker's progress-log lines omit the date and "IST". No loss of work and no change to main followed from any of them.
- Binding corrections: on ChatGPT's Round 3 review and Rama's decision (Option A, 11-Dec-2026 17:25 IST), the drafts stayed unchanged and two corrections (BC-01 to P3-S033, BC-02 to P4-S145, with the variants N-1 and N-2 that Rama adopted at 17:40 IST) are applied at assembly text for text (sections 5.2 and 6.8).
- Assembly (Round 9): every draft statement is carried with its ID and label in part order; a corrected statement is carried in its corrected form with its draft wording kept; the items the checks found missing and the E4 records adopted are carried under their own IDs; nothing is dropped, merged or renumbered. Precedence: the binding record, then the E4 records (the Round 8 addendum included), then the check's verdict and note, then the draft. Every correction is listed in the assembly's correction ledger (a working file, not kept, D-17) and marked where it was applied (section 20).

### 1.5 Assembly notes (each reported to Claude)

No correction-ledger row ended in CONFLICT, and no function of plan annex 1 is NOT COVERED (INV-S08); no ledger table L3 row is uncited (INV-S10). The notes below record what the assembler found and did; each is reported to Claude, and none decides anything.

- Placement of the adopted MISSED items: the checks name the statements each item affects but, except P3-M02 ("Section 8.5"), not the section; each is placed at the end of the section of the statements it affects (P1-M01 to P1-M04, P2-M01, P2-M02, P2-M04, P2-M05, P3-M01 to P3-M05, P5-M01 to P5-M05, P6-M01 to P6-M03, P7-M01, P7-M02) (reported to Claude).
- P3-M02 and P3-S032: the Round 4 record says S032 was "merged at assembly" with P3-M02; nothing is merged, so both are carried, each pointing to the other (EV-P3 sections 2.4 and 8.5) (reported to Claude).
- Line ranges where an E4 record and a check differ slightly (P1-M01, P2-S044, P3-S034, P4-M01, P5-S039, P5-S121, P6-S102, and the Round 8 record's summary ranges for P7-S055 and P7-S094): the record's lines are used where it states them for the statement, otherwise the check's; both ranges contain the cited lines; none differs in substance (reported to Claude).
- P2-S139: Claude's correction applied literally gives two "for example" in one parenthesis; left as applied (reported to Claude).
- P1-S024, P1-S143, P6-S048, P6-S087: the record's added notes or detail are carried in the Check and Resolution lines; the statement texts follow the check (reported to Claude).
- P4-S192 (SQ-2) asks about FH-04's "P4 (cited)" marking in ledger Revision 2; Revision 3 marks FH-04 "P4 (studied: exit legs, D-52 D1)"; no E4 record resolves P4-S192 itself, so it is carried unchanged (reported to Claude).
- P5-S119 (l) still lists `scripts/backfill_closure_source_w8.py` under "A19 (scripts)", while the Round 6 record (H5-4) corrects P5-S091 to "A12's"; no record changes P5-S119, so it is carried as drafted (reported to Claude).
- P6-S142: after H5-1 ("answered by the approved index, not a scope question") the one replacement is applied; the label OPEN QUESTION and the sentence "Which topic holds them?" stay as drafted, since no record changes them (reported to Claude).
- P7, precision P-4: no text in the P7 draft carries the label "P7-S054 row 9"; EV-P7 is unchanged on this point (reported to Claude).
- P7, precision P-8: the addendum puts P-8 to ChatGPT for acceptance in the Round 9 readiness report; the assembler applied P-8 as the addendum and BRIEF_ASSEMBLY direct, and the acceptance is not among the assembler's inputs (section 19.3) (reported to Claude).
- In P7-S119 to P7-S128 and P7-S131 the final text holds no "OPEN FOR RAMA"; the words remain only inside their quoted draft wording and in the Resolution lines that name the replaced sentence (reported to Claude).
- The writers' open points for the lead, carried as written: P1-S164 (six notes: FH-08's range, FH-03's range, FH-38's range, L1-093's fields, P1-S055's label, `emergency_exit_buffer_pct` in FH-35), all as corrected at check and at E4; P7-S133 (four points: P7-S095 row 7's condition (d), now resolved as "(d) fails" by the Round 8 record, P-2, in its Resolution line; the bucket state during shutdown; the adapter's NaN handling, A04's; whether any DELIVERY trade reached the TGT-only route) (reported to Claude).
- The word "approved" outside "not approved": the Related documents line names the approved A01 to A10 records, as BRIEF_ASSEMBLY section 8 requires; the other occurrences are in carried texts (for example P6-S142 and P7-S131, "answered by the approved index", and the D-52 quotation in evidence file 9); none says that this STUDY or its evidence is approved (reported to Claude).
- Sections 2, 15 to 18 and 1.8 are the assembler's summaries of the cited statements: the A11-U numbering of section 17 groups the parts' H34 items by subject, with a full map; section 18 copies the 197 AUDIT points under their own IDs, without a new A11-AP numbering; section 1.8 takes its statements from P1-S156, EV-P2 section 11.5 and the parts' sections that name each question (reported to Claude).

### 1.6 Runtime evidence limit

Runtime behaviour without surviving evidence is UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2). No production database, log, broker, VM or runtime evidence was read; production-effective configuration values are UNKNOWN throughout; committed, code-effective and production-effective values are kept apart (P7-S064 to P7-S071; section 17).

### 1.7 Labels

FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional) and OPEN QUESTION, as defined in Document 08. Comments, docstrings and names are intent sources, not proof of behaviour (section 16). No finding is classified in this STUDY (no ISSUE or MATCH); points for the AUDIT are listed in section 18. No statement is labelled KNOWN DEFECT (provisional). The KNOWN DEFECT tests (A01 AUDIT, section 1.6, conditions (a) to (d)) that the parts and their checks made, each ending without the label:

| Statements | Subject | Result as carried |
|---|---|---|
| P1-S055, P1-S144, P1-S164 (5) | the one-argument cancel call at OP L3267 on the CO path | (a), (b) and (d) hold; (c) fails (unreachable on the committed wiring); label not supported (P1 CHECK A; Round 2 record) |
| P2-S085 to P2-S087 (check notes) | the dead else branch and the cache check of the exit-retry queue | S085: (c) not established, (d) fails; S086 and S087: (a), (b) and (d) hold, (c) not established; not supported |
| P2-S114, P2-S115 | the SL-only result in the exit retry | (a) fails; not supported; a point for the AUDIT |
| P2-S147 (check note) | a SELL emergency price of 0.0 | (a) fails; not supported |
| P2-M01, P2-M02, P2-M04 | the added failure routes (P2 check section B) | M01 and M02: (a) fails; M04: (c) not established, (d) fails; not supported |
| P3-S010, P3-S059 | every BEM and SBM path | (c) fails (neither is constructed) |
| P3-S033 (BC-01) | the trail arming above or below entry | (a) and (b) hold; (c) fails (needs a tracked trade) |
| P4-S051, P4-S186 AP-10 | the flatten's fill and the trade close | (c) fails (structure_exit_enabled false as committed) |
| P4-S087 (check note, Round 4 record section 3 and section 6) | exit legs written COMPLETE with qty_filled 0 | (a) to (c) hold; (d) not shown; the one case where (a) to (c) hold |
| P4-S145 (BC-02), P4-M02 | the refused-cancel CANCELLED write | (a), (b) and (d) hold; (c) fails |
| P5-S038, P5-S122 | the CO path's handling of a GTT result | (a) and (c) fail |
| P6-S093 (L1-025) | the innings close without a from-state predicate | (a) and (c) fail, (b) holds; no KNOWN DEFECT |
| P7-S007 | the paths the committed configuration does not reach | (c) fails |
| P7-S032 | the pairs of paths of P7 section 3 | rows 1 to 9: (b) not established (the check: (b) fails); rows 10 to 12: (c) fails; no pair labelled |
| P7-S043, P7-S053, P7-S063 | idempotency, the A12 handoff, sources of truth | no KNOWN DEFECT; the reasons as corrected at check |
| P7-S095 | the escaping exceptions of P7-S091 | no KNOWN DEFECT; row 7: (d) fails (Round 8 record, section 5, P-2) |
| P7-S103 | non-finite values (P7-S101 rows 3 and 4) | row 3: (c) fails; row 4: (d) fails (with P-1) |
| P7-M01, P7-M02 | the shutdown rate-limit route and the exit-retry batch | M01: (d) fails; M02: (a) fails; no KNOWN DEFECT (Round 8 record) |

### 1.8 Where the direction's 34 questions are answered

Parts as the plan's question map gives them (primary first); the STUDY sections and the statements that answer each.

| Question (direction, section 6) | Parts | STUDY sections | Statements |
|---|---|---|---|
| A1 The event, caller, function and data that hand a filled entry from A10 to A11 | P1 (P4 for the dispatcher's exit side) | 3.1; 6.4 | P1-S001 to P1-S013 (P1-S156); P4-S075 to P4-S084 |
| A2 The identity and status received; validations, guards, deduplication and ownership checks before management | P1 | 3.1, 3.2 | P1-S014 to P1-S019, P1-S026 to P1-S029 (P1-S156) |
| A3 How open positions are discovered, loaded, tracked and associated with their protective orders | P1, P2, P3, P5, P6, P7 | 3.6, 3.9; 4.3, 4.7, 4.9; 5.6; 7.8; 8.7; 9.2 | P1-S111 to P1-S117, P1-S139 to P1-S142 (P1-S156); P2-S076 to P2-S079, P2-S177, P2-S192 (EV-P2 section 11.5); P3-S089 to P3-S093; P5-S096 to P5-S101, P5-M04; P6-S097 to P6-S104; P7-S019, P7-S020 |
| A4 The code-defined states and transitions | P7 (inputs from every part) | 9.2; inputs 6.8, 7.7, 8.6 | P7-S009 to P7-S021; P4-S143 to P4-S146; P5-S090 to P5-S095; P6-S089 to P6-S096 |
| B5 The trigger of the first protective placement | P1 | 3.1, 3.3 | P1-S004 to P1-S013, P1-S031 to P1-S035 (P1-S156) |
| B6 Construction and submission of the protective legs | P1, P5 | 3.3, 3.4; 7.1 to 7.3 | P1-S031 to P1-S083, P1-S087 (P1-S156); P5-S001 to P5-S042, P5-M01, P5-M02 |
| B7 Partial fills, delayed acknowledgements, missing, duplicate, rejected or cancelled orders, inconsistent states | P1, P2, P4 | 3.1, 3.3 to 3.6; 4.3 to 4.6, 4.9; 6.7 | P1-S007, P1-S011, P1-S018, P1-S037, P1-S044, P1-S077, P1-S079, P1-S094 to P1-S096, P1-S100, P1-S107 to P1-S109, P1-S116 (P1-S156); P2-S099 to P2-S116, P2-S119 to P2-S133, P2-S150 to P2-S152, P2-S159 to P2-S169, P2-S193, P2-S194 (EV-P2 section 11.5); P4-S127 to P4-S135 |
| B8 What proves protection and where it is recorded | P1, P5 | 3.4; 7.1 to 7.3, 7.14 | P1-S084 to P1-S102 (P1-S156); P5-S001 to P5-S042, P5-S123 |
| C9 How live SL and TGT values are obtained and tracked | P3 (P1, P5) | 5.2; 3.6; 7.2, 7.4 | P3-S016 to P3-S052, P3-S112; P1-S111 to P1-S117; P5-S016 to P5-S031, P5-S043 to P5-S061 |
| C10 What recalculates, moves, modifies, cancels or replaces a TGT or SL | P3, P2, P4, P5 | 5.2, 5.3; 4.2; 6.3; 7.6 | P3-S030 to P3-S049, P3-S053 to P3-S069; P2-S075 (EV-P2 section 11.5); P4-S054 to P4-S074; P5-S072 to P5-S089 |
| C11 Precision, tick sizes, constraints and invalid values at A11 call sites | every part | 3.8, 4.9, 5.8, 6.11, 7.10, 8.9, 9.7 | P1-S132 to P1-S136, with P1-S074, P1-S075, P1-S081 (P1-S156); P2-S195 to P2-S201; P3-S107, P3-S108, P3-M02; P4-S180 to P4-S182; P5-S111 to P5-S113; P6-S125 to P6-S129; P7-S097 to P7-S105 |
| C12 Smart-target and trailing logic and their interaction with the SL and position state | P3 | 5.1, 5.2 | P3-S001 to P3-S052 (trailing: P3-S030 to P3-S035) |
| D13 Breakeven: trigger, values changed, persistence and submission | P3 | 5.3 | P3-S053 to P3-S069 (trigger: P3-S058 to P3-S062) |
| D14 SL breach: detection, price source, timing and action | P3 | 5.4 | P3-S070 to P3-S083 |
| D15 A breach while protection is pending, rejected, cancelled, partial or executing | P3, P2 | 5.5; 4.5 | P3-S084 to P3-S088; P2-S135, P2-S137 to P2-S141 (EV-P2 section 11.5) |
| D16 Race, duplicate-action and stale-state guards between the paths | P7 (P3) | 9.3; 5.5 | P7-S022 to P7-S033; P3-S084 to P3-S088 |
| E17 Structure-exit conditions, values consumed and decision | P4 | 6.1, 6.2 | P4-S001 to P4-S053 (the decision: P4-S028 to P4-S032) |
| E18 Sequencing of structure exits against the other exit triggers | P7 (P4) | 9.3; 6.9 | P7-S022 to P7-S033; P4-S147 to P4-S154 |
| E19 What the TGT-retry manager retries, conditions, limits, backoff, exhaustion | P2 | 4.1, 4.3 | P2-S025 to P2-S033, P2-S099, P2-S104 to P2-S106, P2-S188 (EV-P2 section 11.5) |
| E20 Idempotency; duplicates from concurrent callbacks, restarts or repeated events | P2, P7 | 4.7; 9.4 | P2-S170 to P2-S178; P7-S034 to P7-S043 |
| F21 The CNC GTT lifecycle | P5 | 7.1 to 7.6 | P5-S001 to P5-S089 (the monitor: P5-S043 to P5-S061) |
| F22 What selects CNC GTT against other protective mechanisms | P5 | 7.1 | P5-S009 to P5-S015, P5-M01, P5-M02 |
| F23 Reconciliation of GTT ids, statuses, local records, quantities and prices inside A11 | P5 | 7.4 | P5-S043 to P5-S061 (matching: P5-S050, P5-S051) |
| F24 Missing, stale, rejected, triggered, partial or unknown GTT states; A04's and A12's parts | P5 | 7.4 to 7.6 | P5-S052 to P5-S089 |
| F25 The A19 test-script boundary | P5 | 7.11 | P5-S114 to P5-S116 |
| G26 The role of the slippage recorder and the shadow tracker | P6 | 8.1 to 8.5 | P6-S001 to P6-S088 (events: P6-S073 to P6-S080; decisions: P6-S081 to P6-S088) |
| G27 Partial against full exit; what closes the trade; the handoff to A12 | P4, P7 | 6.8; 9.5 | P4-S136 to P4-S142; P7-S044 to P7-S053 |
| G28 Sources of truth and divergent updates | P7 (P6) | 9.6; 8.6 | P7-S054 to P7-S063; P6-S089 to P6-S096, P6-M02 |
| H29 Configuration keys, code defaults and effective values | every part, consolidated in P7 | 10; 3.7, 4.8, 5.7, 6.10, 7.9, 8.8 | P7-S064 to P7-S071; P1-S118 to P1-S125, P1-M03, P1-M04; P2-S179 to P2-S186; P3-S094 to P3-S097; P4-S155 to P4-S168; P5-S102 to P5-S104; P6-S105 to P6-S115 |
| H30 Locks, threads, callbacks, schedulers and event ordering | every part, consolidated in P7 | 11; 3.8, 4.9, 5.8, 6.11, 7.10, 8.9 | P7-S072 to P7-S079; P1-S023, P1-S047, P1-S126 to P1-S128, P1-S157; P2-S187 to P2-S191; P3-S098 to P3-S103, P3-M04; P4-S169 to P4-S171; P5-S105 to P5-S107, P5-M05; P6-S116 to P6-S120, P6-M03 |
| H31 Restart and recovery | every part, consolidated in P7 | 12; 3.8, 4.7, 4.9, 5.8, 6.11, 7.8, 8.7 | P7-S080 to P7-S089; P1-S117, P1-S129, P1-S130; P2-S177, P2-S178, P2-S192; P3-S104, P3-M01; P4-S172 to P4-S176; P5-S096 to P5-S101, P5-M04; P6-S097 to P6-S104 |
| H32 Errors caught, logged, alerted, retried, swallowed or propagated | every part, consolidated in P7 | 13; 3.8, 4.9, 5.8, 6.11, 7.10, 8.9 | P7-S090 to P7-S096, P7-M01, P7-M02; P1-S022, P1-S036, P1-S131, P1-S137, P1-M02; P2-S193, P2-S194, P2-M05; P3-S105, P3-S106; P4-S177 to P4-S179; P5-S108 to P5-S110; P6-S121 to P6-S124 |
| H33 Calls, data, state and decisions crossing boundaries | every part, consolidated in P7 | 14; 3.12, 4.13, 5.12, 6.14, 7.14, 8.13 | P7-S106 to P7-S108; P1-S160 to P1-S162; P2-S209, P2-S210; P3-M03 (EV-P3 section 12.1); P4-S189, P4-S190; P5-S119, P5-S120; P6-S140, P6-S141 |
| H34 What static repository evidence cannot establish | every part, consolidated in P7 | 17; 3.11, 4.12, 5.11, 6.13, 7.13, 8.12 | P7-S116, P7-S117; P1-S158; P2-S206, P2-S207; P3-S112, P3-S115 to P3-S118; P4-S135, P4-S185; P5-S117; P6-S137 |

### 1.9 Security restriction

D-07: no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key fingerprint or absolute legacy machine path is written; credential variables are named only, and per-account names are written as `<ACCOUNT_ID>`; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and never opened. No credential-validity, credential-history or exposure question is examined. Legacy files that address instructions to their readers (for example `AGENTS.md`) were read as legacy documents only.

