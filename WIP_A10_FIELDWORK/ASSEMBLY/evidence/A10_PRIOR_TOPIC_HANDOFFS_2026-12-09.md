# A10 evidence: prior-topic handoffs (the 140 inherited items) and the Open Issues Register entries naming A10

**Status:** DRAFT — evidence for the A10 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 09-Dec-2026; reviewed with the STUDY by ChatGPT at step 5 (Document 04, section 4, step 5): the first version, Revision 1 and Revision 2 not passed (M-01 to M-07), Revision 3 submitted for re-review on 2026-12-09; not approved by Rama
**Date:** 2026-12-09
**Revision history:** First version, 2026-12-09: assembled from part P5, section 6 of the A10 fieldwork (D-48 helper-pair method; assembly under D-49). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs (D-49 assembly rule 1). 4 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 3 as written; 1 in corrected form, marked "(corrected at check: <check reference>)", with the draft wording kept below as "Draft wording:" (P5-S054). Total: 4 statements. Nothing dropped, merged or renumbered. In the map, 50 rows changed at check or assembly (the changed rows' draft wording is kept below the table); at assembly, rows 94 and 102 were carried unchanged with a "(CONFLICT — reported to Claude)" note, and rows 3, 61, 123, 130, 132 and 139 with a CONFLICT note for their P3 citation only; Claude's independent check resolved all eight (below), and the current table carries the resolutions. Section 3 (the register entries) was compiled at assembly from the Open Issues Register at algocore_system ac94171 (read only). Corrected at Claude's independent check, 09-Dec-2026 15:28 (IST): rows 3, 4, 61, 94, 102, 107, 123, 130, 131, 132 and 139 resolved or corrected per the assembly check (G-10 to G-12, G-15); an assembly note on the part counts (G-13); the count of Open Issues Register entries mentioning A10 in another field corrected from 8 to 6 (A03-51 and A08-36 listed in error). Revision 1, 09-Dec-2026 15:57 (IST), after ChatGPT's step-5 review of 09-Dec-2026: M-01 (Purpose and scope count 8 -> 6), M-02 (P5-S057 carried in corrected form) and M-03 (the conflict history clarified); nothing else changed. Revision 2, 09-Dec-2026 16:29 (IST), after ChatGPT's step-5 re-review of 09-Dec-2026 (not passed; M-05, M-06): Status line only (M-05); nothing else changed. Revision 3, 09-Dec-2026 16:36 (IST), after ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07): Status line only; nothing else changed.
**Purpose and scope:** The A10 side of the 140 items handed to A10 by the approved A01 to A09 RECONCILED TOPIC RECORDS (direction Revision 1, section 5; D-48), as part P5 section 6 mapped them, with every check correction applied: each row names the A10 statements (in the other A10 evidence files) that hold its A10 side; every item keeps its original owner topic, ID, classification, status and treatment, and nothing here reclassifies, reopens or transfers an item or changes an approved record. The eleven items of plan section 3b (D-49) carry the owner text verbatim with its AUDIT line, the A10 handoff point and the D-49 explanation. Section 3 lists the 26 Open Issues Register entries whose Owner field names A10 and the 6 whose other fields mention A10 (corrected from 8 at Claude's independent check; section 3.2); they stay under their originating topics, unchanged.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 09-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `ac941714a5b32bc8b991731e3c9097c69e6ce814` (written `ac94171`), read only.
**Related documents:** the A10 STUDY (`A10_STUDY_2026-12-09.md`); the Decision Register, D-21 (baseline), D-25 (topic document names), D-28 (topic folder names), D-44 P4 (A09/A10 boundary), D-48 (A10 opening decisions: the inherited handoff list, boundaries B1 and B2, the working method) and D-49 (Q1 (b), the post-fill carve-out, the eleven inherited exit-code items, the STUDY assembly method); the Master System Investigation Index, entries A10, A11 and A12; the Topic Completion Register, entry A10; Documents 04, 06 (section 4.2), 07 and 08; the approved A01 to A09 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A10 evidence files (listed in the STUDY, section 13).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed.
- **Governing:** Decision Register D-48 (handoff list, B1, B2, working method) and D-49 (Q1 (b), the post-fill
  carve-out of plan section 3a, the eleven items of plan section 3b, the assembly method); D-44 P4; Master System
  Investigation Index entries A10, A11 and A12; the A10 investigation direction, Revision 1; the A10 STUDY part plan,
  Revision 2 (sections 3, 3a and 3b); the approved A01 to A09 RECONCILED TOPIC RECORDS; Document 08 (method).
- **Scope of this file:** part P5 section 6 (statements P5-S054 to P5-S057) and the register list of section 3.
- **Boundaries:** A10 = the entry order up to the accepted, working or filled entry order and its handoff. All protective
  stop-loss and target placement, including the first protective orders after an entry fill, is A11's (Q1 (b)); A10
  records the handoff point only, plus the caller-side facts at the seven clamp_exit_into_band / fill-time calc_tgt_price
  calls (plan section 3a). B1: broker/order_monitor.py and its mechanics are A04's; A10 records the entry-side consequences
  of cancelling an unfilled entry. B2: exit work in orders/order_placer.py is A11's, square-off and reconciliation A12's
  (pointers only). A09 owns prices, sizing, risk and capital formulas; A04 the adapter; A03 the database; A01 main.py; A06
  signals/signal_processor.py; A02 configuration definitions (call sites, keys read and code defaults only).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  Line references are file:line at the baseline. Committed value, code-effective value and production-effective value are
  kept apart; production-effective values and runtime behaviour without surviving evidence are UNKNOWN / NOT ESTABLISHED
  (Document 06, section 4.2). Comments, docstrings and names are intent sources, not proof of behaviour.
- **Abbreviations:** OP = orders/order_placer.py, OM = orders/order_manager.py, FEE = orders/full_entry_engine.py, LIM = orders/order_protocol_limit.py; statement IDs P1-Snnn, P2-Snnn, P3-Snnn, P3A-Snnn, P5-Snnn and check additions Pn-Mnn refer to the other A10 evidence files.
- **No classification:** statements describe facts; points for the AUDIT are listed separately and carry no ISSUE / MATCH /
  KNOWN DEFECT classification.
- **How the check is shown:** every draft statement is followed by a line "Check (<part> CHECK <section>): <verdict> — <note>"
  copied from the checker's verdict table. A corrected statement shows the corrected text, the marker "(corrected at check:
  <reference>)", the verdict line and "Draft wording:" with the writer's text (for tables and lists, only the changed lines).
  An item the check found missing carries its check ID (Pn-Mnn) and "(added at check: ...)".
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md` (SHA-256 `0e7e609ddb63d324966a3d3d7d0923418062e51154eb0c8ae69233830fb700db`) section 6 and its check `A10_P5_CHECK.md` (SHA-256 `238938c7af3b374b6e05c87a630dae53d0b21e3e7c0e12b6f474263ce5d46dc1`)

## 1. Inherited-item map (140 items, direction Revision 1 section 5)

Rules (direction Revision 1 section 5): every item keeps its original owner topic, ID, classification, status and treatment; nothing
here reclassifies, reopens or transfers an item, and no approved record or register entry is changed. The map records only where
A10's side of each item is held. Sources: the item list and order of direction Revision 1 section 5 (lines 136-292), parsed together
with the working extraction file handoffs.json (not kept, D-17) (the extraction made at the A10 opening from the A10 owner rows of the approved
A01-A09 RECONCILED TOPIC RECORDS and the Audit Findings Register at algocore_system ac94171); the owners' AUDIT item blocks (Owner
fields and A10 mentions) for the 64 items that P1 and P2 did not map; P1 section 7.2 with P1 CHECK section C (three corrections:
PS-09, B-36, EV-05); P2 section 10 with P2 CHECK section C (two added mappings: C36a, ET-01; four suggestions: P-06, R-04, RL-16,
RD-01, taken up below).

Column "A10 part": P1, P2, P3, P5 or "P3 carve-out addendum" (plan section 3a); "(A11 pointer)" marks items whose A10-file code lies
below the Q1 (b) handoff, where A10 records the pointer only. Column "P5 A10-side facts" is filled only for items in P5's own scope
(boundary, configuration, concurrency, restart, A11/A12 pointers); "—" means the A10 side is held by the part named.

- P5-S054 FACT (table; columns: # | ID | owner topic | A10 part | statements already written | P5 A10-side facts):
  | 1 | C36a | A01 | P1; P2; P3 | P1-S044, P1-S095; P2-S065, P2-S108 (P2 CHECK C4 added this mapping; P2-S108 line corrected to CL:1687); P3-S051, P3-S052, P3-S100 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 2 | B-36 | A01 | P1 | P1-S066 as context; the handed-off point per P1 CHECK C2: the only MarketWindows call in OrderPlacer (OP:1077) passes now_ist() | — |
  | 3 | M-07 | A01 | P5; P3 | none in P1/P2; P5-S033, P5-S035; handlers P3 | A10 subscribers: OrderPlacer._on_order_filled, _on_order_partially_terminated, _on_order_status_changed (OP:693, 697, 700; sync), OrderManager._on_order_status_changed (OM:144; sync). A10 publisher: PositionClosed from the exit-fill handler (OP:2473, A11 pointer). No A10 file publishes or subscribes InstrumentsRefreshed. | (resolved at Claude's independent check, 09-Dec-2026: P3 statements holding the A10 side, per A10_ASSEMBLY_CHECK H3: P3-S008, P3-S009, P3-S012, P3-S022)
  | 4 | M-08 | A01 | P3 | none in P1/P2; context P5-S033 (synchronous delivery; EventDispatchError to the publisher); P3-S008, P3-S022, P3-S059, P3-S070 (as corrected at check), P3-S104 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5); also P3-M02 (P3 CHECK C suggestion 1) | — |
  | 5 | M-28 | A01 | P2; P5 | P2-S089 (entry orders row product from product_resolver.resolve(intent)); P5 pointer | Exit-side site: _PROTOCOL_TO_PRODUCT.get(fill_entry.order_protocol, "") in _handle_exit_fill (OP:2328; A11 pointer); the empty result is replaced by "MIS" with a WARNING (OP:2329-2337) and intent comes from _PRODUCT_TO_INTENT (OP:2338) (corrected at check: P5 CHECK A, P5-S054 row 5). |
  | 6 | M-31 | A01 | P5 | none in P1/P2 | OP:421-424 comment ("lockstep" at OP:424) "Keep in lockstep with order_reconciler._PRODUCT_TO_INTENT" above _PROTOCOL_TO_PRODUCT (OP:425-428); intent text only. (corrected at check: P5 CHECK A, P5-S054 row 6) |
  | 7 | M-44 | A01 | P5 | none in P1/P2; P1-S122 records OP4 | OP:232 imports new_trade_id (with truncate_tag_for_broker); OrderPlacer never calls new_trade_id (grep: only OP:21 docstring and OP:232); trade_id is assigned in OrderManager.create_trade (OM:208). OP4 (OP:21) says "inside place()". |
  | 8 | L-14 | A02 | P1 | P1-S029, P1-S030, P1-S090 (overrides part only; P1 CHECK C: the `tiers` of L-14 is a different model) | — |
  | 9 | L-44 | A02 | P1; P2 | P1-S038, P1-S092; P2-S047, P2-S107 | — |
  | 10 | V-07 | A02 | P1 | P1-S030 | — |
  | 11 | V-31 | A02 | P1 | P1-S030 | — |
  | 12 | T-14 | A02 | P1; P2; P3 | P1-S055, P1-S099; P2-S016 to P2-S021, P2-S110; P5-S023 (table row 'strategy order_protocol'); P3-S029, P3-S052, P3-S100(d) (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5); also P3-S050 (P3 CHECK C suggestion 2) | — |
  | 13 | K-08 | A02 | P1 | P1-S045, P1-S046, P1-S071, P1-S094; P5-S026 | — |
  | 14 | K-21 | A02 | P1 | P1-S102 | — |
  | 15 | K-28 | A02 | P1; P2; P3 | P1-S044, P1-S095; P2-S065, P2-S108 (as corrected); P5-S023; P3-S051, P3-S052, P3-S100 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 16 | K-29 | A02 | P1 | P1-S045, P1-S046, P1-S075, P1-S082, P1-S094; P5-S026 | — |
  | 17 | H-02 | A03 | P2 | P2-S086, P2-S094 | — |
  | 18 | H-10 | A03 | P2 | P2-S087, P2-S088 | — |
  | 19 | P-06 | A03 | P2; P3 | P2-S085, P2-S112, P2-M06 (P2 CHECK C4 suggestion); P3 for the handlers' terminal sets (for example OP:1939); P3-S017, P3-S033, P3-S034, P3-S073 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 20 | P-09 | A03 | P2; P3 | P2-S086; P3-S079 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 21 | Q-06 | A03 | P5 (A11 pointer) | none in P1/P2 | No A10-side entry fact: the GTT exit is cnc_gtt_monitor (A11). A10 files touch CNC GTT only through FEE.place_deferred_exits' DELIVERY branch (FEE:150-175) and OP._finalize_cnc_gtt (OP:2530-2552), both A11 pointers (P5-S007, P5-S009). |
  | 22 | Q-24 | A03 | P2 | P2-S086 (one ENTRY spec per place() call), P2-S104 (new trade_id per call) — multiplicity at the writer | — |
  | 23 | R-01 | A03 | P2; P3 | P2-S082 to P2-S085; P3-S071 to P3-S085 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 24 | R-04 | A03 | P3 | P2-S081 (P2 CHECK C4 suggestion); P3 for OrderManager.update_order_status; P3-S071, P3-S074, P3-S075, P3-S103 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 25 | R-06 | A03 | P2; P5; P3 | P2-S016 to P2-S021, P2-S110 (CO activation: code-effective LIMIT_TRIPLE); P5-S023; P3-S107 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | CO activation depends on the protocol choice: every entry uses OrderPlacer.default_order_protocol "LIMIT_TRIPLE" on the committed wiring; production protocol UNKNOWN / NOT ESTABLISHED (P2-S116). |
  | 26 | R-14 | A03 | P2; P3 | P2-S086, P2-S104 (same multiplicity facts as Q-24); P3-S079 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 27 | CL-17 | A04 | P2 | P2-S024, P2-S036 | — |
  | 28 | OA-01 | A04 | P1; P2 | P1-S011, P1-S013, P1-S020, P1-S024; P2-S052, P2-S053 | — |
  | 29 | OA-04 | A04 | P2 | P2-S050, P2-S099 | — |
  | 30 | OA-07 | A04 | P2 | P2-S047, P2-S051, P2-S101, P2-S102 | — |
  | 31 | OA-08 | A04 | P2 | P2-S052 | — |
  | 32 | OA-16 | A04 | P2 | P2-S039 | — |
  | 33 | OA-17 | A04 | P2 | P2-S029, P2-S041, P2-S098 | — |
  | 34 | OA-22 | A04 | P2 | P2-S076, P2-S077 | — |
  | 35 | OA-37 | A04 | P1; P2 | P1-S051, P1-S084; P2-S097 | — |
  | 36 | RD-01 | A04 | P1; P2 | P1-S070, P1-S100; P2 CHECK C4 (entry pacing pointer only) | — |
  | 37 | RD-28 | A04 | P2 | P2-S050 | — |
  | 38 | RD-34 | A04 | P1 | P1-S070, P1-S076 | — |
  | 39 | CS-03 | A04 | P1; P2 | P1-S011, P1-S012, P1-S013, P1-S020, P1-S024, P1-S025(d); P2-S050 to P2-S054 | — |
  | 40 | CS-05 | A04 | P1; P2 | P1-S003, P1-S013, P1-S014; P2-S054, P2-M04 | — |
  | 41 | CS-07 | A04 | P2 | P2-S050 | — |
  | 42 | CS-08 | A04 | P1; P2; P5; P3 | P1-S011, P1-S020, P1-S024; P2-S052, P2-S105; P5-S014, P5-S015, P5-S051; P3-S013, P3-S014, P3-S098 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | Reader of the timeout list gated on order_placer, which main.py:3124-3139 does not pass (order_reconciler.py:301, 321, 844-845, 4179); the same gate also blocks the orphaned-PENDING feed and the _fill_map fallback (P5-S015, P5-S016). |
  | 43 | CS-10 | A04 | P5 (A11 pointer) | none in P1/P2 | A10 file builder: _emergency_market_exit (OP:3860-4024) uses self._tick_for(symbol) (OP:3902; OP:4026-4034) and self._emergency_exit_buffer_pct (OP:3905; committed 0.01). Exit side under Q1 (b): A11. D-49 item (plan section 3b): Owner (verbatim, A04_AUDIT_2026-11-13.md L3143): "A13 (the kill switch's builder) and A10, A11, A12 for their builders' tick sources (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36)." A10 handoff point: P5-S001 (the protective-placement calls from the three entry-fill handlers to _place_limit_triple_exits / _place_co_tgt_exit, OP:1882/1890, 2072/2080, 2157/2165); _emergency_market_exit is reached only inside those A11 methods (OP:2940, 3622, 3643) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 44 | CS-11 | A04 | P1; P2 | P1-S044, P1-S070, P1-S100; P2-S075, P2-S076 | — |
  | 45 | RL-01 | A04 | P2 | P2-S051, P2-S100 | — |
  | 46 | RL-02 | A04 | P1; P2 | P1-S011, P1-S012, P1-S013, P1-S020, P1-S024, P1-S080; P2-S051, P2-S053 | — |
  | 47 | RL-04 | A04 | P2; P5 | P2-S110 | SmartTgtManager registration is gated on fill_entry.order_protocol == "CO_PLUS_TGT" (OP:2204-2208), not reached when every entry is LIMIT_TRIPLE (P2-S110); the manager's token use is A11's. |
  | 48 | RL-16 | A04 | P2 | P2-S051 (P2 CHECK C4 suggestion: the 429 retry pacing relies on the blocking acquire); concurrency note P5-S032 | — |
  | 49 | MO-02 | A04 | P3 | none in P1/P2 (placer's zero-fill branch OP:1961-2015, per the A04 AUDIT); P3-S106 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 50 | MO-03 | A04 | P3 | none in P1/P2 (OM.update_order_status COALESCE; zero-fill alert OP:1977, per the A04 AUDIT); P3-S035, P3-S105 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 51 | MO-04 | A04 | P3 | none in P1/P2 (the OrderManager writer); P3-S011, P3-S103 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 52 | MO-11 | A04 | P5; P2; P3 | P2-S110 (CO activation); P5-S045, P5-S049, P5-S051; P3-S017, P3-S019, P3-S107 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | A10 start-up step reads the same non-terminal orders set (state_store.py:1041-1078) but inserts only SL/TGT/EOD rows (OP:819); the orders INSERT on the entry route is a plain INSERT via insert_orders_atomic (P2-S086); a reused broker id at that insert is A03/A04's subject. |
  | 53 | MO-12 | A04 | P3 | none in P1/P2 (the fallback branch from OP:2017); P3-S062, P3-S064 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5); also P3-S070 (as corrected at check) and P3-M02 (P3 CHECK C suggestion 1) | — |
  | 54 | MO-13 | A04 | P3 | none in P1/P2 (partial-fill handling); P3-S065, P3-S066, P3-S067 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5); also P3-S070 (as corrected at check) and P3-M02 (P3 CHECK C suggestion 1) | — |
  | 55 | MO-14 | A04 | P2; P3 | P2-S077; P3-S062 (failed-cancel consequences P3-S065 to P3-S067) (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 56 | MO-26 | A04 | P3 | none in P1/P2; context P5-S033, P5-S041 (pop-first in the partial handler); P3-S104 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5); also P3-S070 (as corrected at check) and P3-M02 (P3 CHECK C suggestion 1) | — |
  | 57 | PR-08 | A04 | P2 | P2-S089 | — |
  | 58 | PR-09 | A04 | P2 | P2-S086, P2-S088 | — |
  | 59 | PR-10 | A04 | P5 (A11 pointer) | none in P1/P2 | Emergency exit: A11 pointer (OP:3860-4024). Entry side: place() has no check of an existing position or product for the symbol (P1-S049); duplicate-symbol refusal is A09's risk engine. Whether one symbol held MIS and CNC rows at once: UNKNOWN / NOT ESTABLISHED. D-49 item (plan section 3b): Owner (verbatim, A04_AUDIT_2026-11-13.md L4483): "A04 (the helper's symbol-net contract); A13 (the kill switch's flatten and retry decisions; boundary); A10 (the emergency exit; boundary)." A10 handoff point: P5-S001 (the protective-placement calls from the three entry-fill handlers to _place_limit_triple_exits / _place_co_tgt_exit, OP:1882/1890, 2072/2080, 2157/2165); _emergency_market_exit is reached only inside those A11 methods (OP:2940, 3622, 3643) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. | (part column corrected at check: P5 CHECK D point 8)
  | 60 | PR-11 | A04 | P5 (A11 pointer) | none in P1/P2 | Caller in an A10 file: _emergency_market_exit (A11 pointer); no entry-route call of the position helpers in place() (grep of OP:871-1763). D-49 item (plan section 3b): Owner (verbatim, A04_AUDIT_2026-11-13.md L4497): "A04 (the helpers; the adapter's unlogged failure classes are parts RD and RL); A13 and A10 (the callers' logs; boundary)." A10 handoff point: P5-S001 (the protective-placement calls from the three entry-fill handlers to _place_limit_triple_exits / _place_co_tgt_exit, OP:1882/1890, 2072/2080, 2157/2165); _emergency_market_exit is reached only inside those A11 methods (OP:2940, 3622, 3643) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 61 | CG-02 | A04 | P5 (A11 pointer); P3 | none in P1/P2 | Exit path _handle_exit_fill reads entry_actual_price with `or 0.0` (OP:2323; A11 pointer); close_trade skips the ceiling when entry_actual_price is NULL (OM:588-593; A11 pointer). Entry side: trades.entry_actual_price is set only by record_entry_fill (OM:414; P3). D-49 item (plan section 3b): Owner (verbatim, A04_AUDIT_2026-11-13.md L4752): "A04 (the calculator's contract); A10 (the normal exit path's 0.0 default and the gross P&L against it)." A10 handoff point: P5-S006 (the dispatcher _on_order_filled sends non-ENTRY legs to _handle_exit_fill, OP:1785-1786) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. | (resolved at Claude's independent check, 09-Dec-2026: entry side P3-S076, per A10_ASSEMBLY_CHECK H3; the exit side stays an A11 pointer under D-49)
  | 62 | CG-05 | A04 | P5 (A11 pointer) | none in P1/P2 | The cost call in _handle_exit_fill is `self._cost_calculator.round_trip_breakdown(qty, entry_price, exit_price, product)` (OP:2347-2352) and passes no direction (signature broker/cost_calculator.py:272-280 has no direction parameter); direction (OP:2324) is used only for the gross P&L (OP:2362-2366) (A11 pointer); no cost call on the entry route (corrected at check: P5 CHECK A, P5-S054 row 62). D-49 item (plan section 3b): Owner (verbatim, A04_AUDIT_2026-11-13.md L4794): "A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades without a direction)." A10 handoff point: P5-S006 (the dispatcher _on_order_filled sends non-ENTRY legs to _handle_exit_fill, OP:1785-1786) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 63 | CG-06 | A04 | P5 (A11 pointer) | none in P1/P2; P2-S061, P2-S110 | _handle_exit_fill derives product from _PROTOCOL_TO_PRODUCT.get(fill_entry.order_protocol, "") (OP:2328; A11 pointer); the empty result is replaced by "MIS" with a WARNING (OP:2329-2337) and intent comes from _PRODUCT_TO_INTENT (OP:2338) (corrected at check: P5 CHECK A, P5-S054 row 63). Entry side: fill_entry.order_protocol is place()'s local protocol, LIMIT_TRIPLE on the committed wiring, whatever the intent (P2-S061, P2-S110). D-49 item (plan section 3b): Owner (verbatim, A04_AUDIT_2026-11-13.md L4808): "A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts." A10 handoff point: P5-S006 (the dispatcher _on_order_filled sends non-ENTRY legs to _handle_exit_fill, OP:1785-1786) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 64 | CG-07 | A04 | P5 (A11 pointer) | none in P1/P2 | Costing branch in the exit path (A11 pointer); none on the entry route. D-49 item (plan section 3b): Owner (verbatim, A04_AUDIT_2026-11-13.md L4822): "A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers)." A10 handoff point: P5-S006 (the dispatcher _on_order_filled sends non-ENTRY legs to _handle_exit_fill, OP:1785-1786) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 65 | CG-12 | A04 | P5 | none in P1/P2 | A10-file tick functions: _tick_for (OP:4026-4034; used OP:3902, exit side) and the 0.05 floor in _exit_price_mismatch (OP:4192; A11). place() passes unsnapped prices (P1-S051). |
  | 66 | CG-26 | A04 | P1 | P1-S044, P1-S087 to P1-S091 | — |
  | 67 | LF-13 | A05 | P5 (A11 pointer) | none in P1/P2 | The bound-method registration is the exit-retry path, guarded by _ltp_callback_registered (OP:3407-3409; A11 pointer; P5-S030). |
  | 68 | LF-17 | A05 | P5 (A11 pointer) | none in P1/P2 | The subscribing caller is _add_to_exit_retry (OP:3361-3429, subscribe at OP:3404), an A11 path (P5-S009). |
  | 69 | IN-02 | A05 | P5 (A11 pointers); P3 | none in P1/P2; P3-S051 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | Token-0 consumers in an A10 file: SmartTgtManager registration token fallback 0 (OP:2214-2221, after the protective handoff) and the exit-retry lookup (OP:3401-3404): both A11 subjects. |
  | 70 | IN-06 | A05 | P5 | none in P1/P2 | place() makes no instrument-type or segment check (P1-S049); A10 code builds quote keys as NSE:<symbol> (P1-S100). Whether an F&O contract was traded: UNKNOWN / NOT ESTABLISHED. |
  | 71 | IN-07 | A05 | P5 (A11 pointer) | none in P1/P2 | The code is _add_to_exit_retry / _on_ltp_tick_for_retry (OP:3361-3489), exit-retry machinery: A11 under Q1 (b). Boundary point for Claude (section 9). D-49 item (plan section 3b): Owner (verbatim, A05_AUDIT_2026-11-15.md L1910): "A10 (the consumer's code and its classification); A05 (the cache's contract, which the record finds kept)." A10 handoff point: P5-S001 (_add_to_exit_retry is called inside _place_limit_triple_exits, OP:2911-2912, and _on_ltp_tick_for_retry is the LiveFeed callback it registers, OP:3407-3409) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 72 | IN-09 | A05 | P1 | P1-S061 | — |
  | 73 | IR-01 | A05 | P5 | none in P1/P2 | As IN-06 (A10 side: whether any F&O instrument was traded): no instrument-type check in place(); runtime UNKNOWN / NOT ESTABLISHED. |
  | 74 | DC-08 | A05 | P5 | none in P1/P2 | A10 files do not write signals.triggered_at; OrderManager.link_signal_trade writes only signals.trade_id (OM:718-724). |
  | 75 | DC-09 | A05 | P5 | none in P1/P2 | Which symbols were actually traded is runtime evidence: UNKNOWN / NOT ESTABLISHED. |
  | 76 | DC-17 | A05 | P1 | P1-S002, P1-S010, P1-S104 | — |
  | 77 | XC-04 | A05 | P1 | P1-S070, P1-S100 | — |
  | 78 | XC-06 | A05 | P5 | P1-S045, P1-S096; P5-S024 | OrderPlacer.breakeven_manager defaults to None (OP:577) and main.py does not pass it; the registration guard also needs strategy_obj, which _FillEntry cannot hold (P5-S024). |
  | 79 | WA-06 | A06 | P1 | P1-M06, P1-S049 (no signal-age check in place(); route ages bounded upstream) | — |
  | 80 | WA-07 | A06 | P1; P2 | P1-S049, P1-S101; P2-S044 | — |
  | 81 | PQ-02 | A06 | P2; P5 | P2-S054 (RateLimitAbortedError leaves place() without failure handling) | place() has no shutdown check of its own (P1-S049 list; P2-S054). |
  | 82 | PQ-04 | A06 | P1 | P1-S012, P1-S103 | — |
  | 83 | EV-02 | A06 | P1 | P1-S010, P1-S014, P1-S080 | — |
  | 84 | EV-05 | A06 | P1; P2 | P1-S012, P1-M01, P1-S079, P1-S080 (P1 CHECK C3: S054 and S059 are single-release contrast cases); P2-S069, P2-S072 | — |
  | 85 | EV-07 | A06 | P1; P2 | P1-S063 (link_signal_trade); P2-S143 | — |
  | 86 | EV-12 | A06 | P1; P2 | P1-S012, P1-S013; P2-S051, P2-S053 | — |
  | 87 | EV-18 | A06 | P1 | P1-S009, P1-S010, P1-S011, P1-S014 | — |
  | 88 | ET-01 | A06 | P1; P2 | P1-S009, P1-S018, P1-S022; P2-S054, P2-S067 (P2 CHECK C4 added) | — |
  | 89 | ET-07 | A06 | P1; P2 | P1-S001, P1-S002; P2-S067 (runtime part UNKNOWN / NOT ESTABLISHED) | — |
  | 90 | ET-12 | A06 | P1 | P1-S009, P1-S018, P1-S022 | — |
  | 91 | EG-24 | A07 | P1 | P1-S016 to P1-S020 | — |
  | 92 | RP-01 | A07 | P1 | P1-S012, P1-S103 | — |
  | 93 | RP-09 | A07 | P1; P3 carve-out addendum (post-fill side) | P1-S007, P1-S068; P3A-S013 to P3A-S016 (post-fill side; addendum section 7) (corrected at check: P5 CHECK A, P5-S054 row 93; C3) | — |
  | 94 | RP-16 | A07 | P3 carve-out addendum | P3A-S013, P3A-S014, P3A-S016, P3A-S018 (the post-fill clamp calls' precondition and argument lists: no margin argument is passed, so the function's default applies; A09 owns the constant) | — | (resolved at Claude's independent check, 09-Dec-2026: cited in the addendum's section 7, per A10_ASSEMBLY_CHECK H1)
  | 95 | XS-17 | A07 | P2 | P2-M05, P2-S070 (the placer's MIS-block recording) | — |
  | 96 | XS-19 | A07 | P1; P2; P3 | P1-S055, P1-S099; P2-S017, P2-S018; P3-S029, P3-S052, P3-S100(d) (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 97 | XS-21 | A07 | P1 | P1-S046, P1-S094 | — |
  | 98 | VO-04 | A08 | P1; P2 | P1-S104; P2-S052 | — |
  | 99 | VO-12 | A08 | P3; P2 | P2-S068 to P2-S073 (failure-route trade row); P3 for fill columns (record_entry_fill); P3-S036, P3-S063, P3-S077 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 100 | RT-19 | A08 | P1; P2 | P1-S049, P1-S101; P2-S044 | — |
  | 101 | RT-32 | A08 | P1; P2 | P1-S022, P1-S023; P2-S039, P2-S042, P2-S088 | — |
  | 102 | PD-02 | A09 | P3 carve-out addendum; P5 (A11 pointer) | P3A-S014, P3A-S016, P3A-S018 (the clamp calls LIM:324-327, 346-349, 560-563 pass no tick argument) | calc_sl_limit_price at LIM:375-379 (passes no tick; SL leg) and the DEFAULT_TICK fallback in OP._tick_for (OP:4026-4034, used OP:3902 in _emergency_market_exit) are A11 pointers. | (resolved at Claude's independent check, 09-Dec-2026: cited in the addendum's section 7; wording per the P5 check and A10_ASSEMBLY_CHECK H2)
  | 103 | PD-05 | A09 | P5 (A11 pointer) | none in P1/P2 | A10-file caller of marketable_limit_price: _emergency_market_exit (OP:3905; A11 pointer); no entry-route caller. D-49 item (plan section 3b): Owner (verbatim, A09_AUDIT_2026-12-06.md L971): "A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface)." A10 handoff point: P5-S001 (the protective-placement calls from the three entry-fill handlers to _place_limit_triple_exits / _place_co_tgt_exit, OP:1882/1890, 2072/2080, 2157/2165); _emergency_market_exit is reached only inside those A11 methods (OP:2940, 3622, 3643) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 104 | PD-06 | A09 | P3 carve-out addendum | EXCLUDED (P3 carve-out addendum); P3A-S013 to P3A-S019 (the addendum's section 7; added at assembly, P5 CHECK C3 and P5-S060 verdict) | — |
  | 105 | PD-07 | A09 | P3 carve-out addendum | EXCLUDED (P3 carve-out addendum); P3A-S013 to P3A-S019 (the addendum's section 7; added at assembly, P5 CHECK C3 and P5-S060 verdict) | — |
  | 106 | PD-09 | A09 | P1 | P1-S053 | — |
  | 107 | PD-10 | A09 | P1; P3; P3 carve-out addendum | P1-S007, P1-S019, P1-S023, P1-S052 (signal-time side); fill-time calc_tgt_price side: EXCLUDED (P3 carve-out addendum); P3-S053 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5); P3A-S004 to P3A-S012 (the addendum's section 7; added at assembly, P5 CHECK C3 and P5-S060 verdict) | — |
  | 108 | PD-11 | A09 | P1 | P1-S007, P1-S019 | — |
  | 109 | PD-12 | A09 | P1 | P1-S022 | — |
  | 110 | PD-13 | A09 | P1; P2 | P1-S051, P1-S084; P2-S097 | — |
  | 111 | PD-14 | A09 | P1; P2 | P1-S049, P1-S101; P2-S044 | — |
  | 112 | PD-18 | A09 | P1 | P1-S031 | — |
  | 113 | PD-25 | A09 | P1 | P1-S018, P1-S019 | — |
  | 114 | PD-27 | A09 | P1 | P1-S022 | — |
  | 115 | PD-31 | A09 | P1 | P1-S053 | — |
  | 116 | PS-01 | A09 | P5 | none in P1/P2 | FIX-066's premise "order_placer places at entry_price * (1 + entry_offset_pct)": no entry_offset_pct exists in any orders/ file (grep); place() passes entry_price to the engine unchanged except for FIX-025 and the drift replacement (P1-S050, P1-S072; P1 CHECK D6). |
  | 117 | PS-06 | A09 | P2 | P2-S082 (sizing columns written by create_trade; ten per P2 CHECK D1) | — |
  | 118 | PS-09 | A09 | P1 | P1-S050 (added by P1 CHECK C1), P1-S056, P1-S071, P1-S072, P1-S074 | — |
  | 119 | RE-03 | A09 | P2 | P2-S091 | — |
  | 120 | RE-07 | A09 | P1 | P1-S056 (margin_reserved = required_margin, unbuffered), P1 section 4.7 | — |
  | 121 | RE-10 | A09 | P1; P2 | P1-S079 (final status per decline); P2-S068 to P2-S073 | — |
  | 122 | RE-12 | A09 | P1 | P1-S061 | — |
  | 123 | RE-28 | A09 | P3 | none in P1/P2 (commit-then-record order at fill and partial fill) | — | (resolved at Claude's independent check, 09-Dec-2026: P3-S007, P3-S028, P3-S044, P3-S085, per A10_ASSEMBLY_CHECK H3)
  | 124 | RE-30 | A09 | P1 | P1-S061 | — |
  | 125 | FL-01 | A09 | P1 | P1-S072 | — |
  | 126 | FL-02 | A09 | P1; P3 | P1-S072 to P1-S074; P3-S041 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 127 | FL-06 | A09 | P3 | none in P1/P2; context P5-S041 (get-then-pop in the dispatcher); P3-S043, P3-S044, P3-S045 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 128 | FL-07 | A09 | P1; P3 | P1-S050, P1-S072; P3-S026, P3-S044 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 129 | FL-09 | A09 | P5 (A11 pointer) | none in P1/P2 | The placer's 0.0 default and exit quantity are in _handle_exit_fill (OP:2323; A11 pointer). D-49 item (plan section 3b): Owner (verbatim, A09_AUDIT_2026-12-06.md L2423): "A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (the invariant's treatment of non-finite values)." A10 handoff point: P5-S006 (the dispatcher _on_order_filled sends non-ENTRY legs to _handle_exit_fill, OP:1785-1786) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 130 | FL-10 | A09 | P3 | none in P1/P2; P5-S002 (record before handoff) | — | (resolved at Claude's independent check, 09-Dec-2026: P3-S085, P3-S119, per A10_ASSEMBLY_CHECK H3)
  | 131 | FL-11 | A09 | P1 | P1-S072 (corrected; the OP:1272 comment as intent source); P1 section 4.14 (the OP:1272 comment lies in the drift block, OP:1194-1289) | — |
  | 132 | FL-16 | A09 | P3 | none in P1/P2 (fill recorded after a failed commit) | — | (resolved at Claude's independent check, 09-Dec-2026: P3-S026, P3-S044, P3-S085, per A10_ASSEMBLY_CHECK H3)
  | 133 | FL-19 | A09 | P1 | P1-S072, P1-S101 | — |
  | 134 | FL-25 | A09 | P1 | P1-S072, P1-S073 | — |
  | 135 | FL-27 | A09 | P5 (A11 pointer) | none in P1/P2 | release_used is called from the exit path (_handle_exit_fill; A11 pointer); no entry-route call. D-49 item (plan section 3b): Owner: FL-27 is a MATCH row whose owner is A09 ("owner A09", A09_AUDIT_2026-12-06.md L2625); its A10 link is the A09 RECONCILED TOPIC RECORD's A10 handoff list (and A04 CG-07's "A10 (the normal path's branch)") (P5 CHECK A, P5-S056). A10 handoff point: P5-S006 (the dispatcher _on_order_filled sends non-ENTRY legs to _handle_exit_fill, OP:1785-1786) (P5 CHECK D point 8). The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance. |
  | 136 | LR-05 | A09 | P3 | none in P1/P2 (fill recorded after a failed commit); P3-S044, P3-S057, P3-S077 (added at assembly from P3-S108, P3 section 11.2, confirmed at P3 CHECK C; P5 CHECK C5) | — |
  | 137 | LR-07 | A09 | P2 | P2-S086 | — |
  | 138 | LR-22 | A09 | P1 | P1-S011 | — |
  | 139 | GA-02 | A09 | P2; P3 | P2-S143 (trades status UPDATE sets updated_at, OM:714); P3 for record_entry_fill's updated_at (OM:417) | — | (resolved at Claude's independent check, 09-Dec-2026: P3-S076, P3-S080, per A10_ASSEMBLY_CHECK H3)
  | 140 | XC-01 | A09 | P1 | P1-S098 | — |
  (corrected at check: P5 CHECK A, P5-S054 (rows 5, 6, 62, 63, 93; row 59 part column, D point 8); P5 CHECK C3, C5 and D point 8 (the eleven D-49 items); P3 CHECK C (P3-S108 mapping and suggestions); rows 94 and 102 left with CONFLICT notes at assembly and resolved at Claude's independent check, as the table now shows)
  Check (P5 CHECK A): CORRECTED (6 rows) — Table structure confirmed (section C: 140 rows, IDs/owners/order identical to direction Rev 1 section 5, no duplicates). Row corrections: (row 6, M-31) the comment is OP:421-424 ("lockstep" at OP:424) and _PROTOCOL_TO_PRODUCT is OP:425-428, not "OP:420-423 ... (OP:424-427)"; (row 62, CG-05) the cost call is `self._cost_calculator.round_trip_breakdown(qty, entry_price, exit_price, product)` at OP:2347-2352 and passes NO direction (signature broker/cost_calculator.py:272-280 has no direction parameter); direction (OP:2324) is used only for the gross P&L (OP:2362-2366). This is exactly CG-05's owner text "callers that pass SHORT trades without a direction" (A04 AUDIT L4794); the draft's "cost call with direction ... (OP:2324, 2363)" is wrong; (row 63, CG-06, and row 5, M-28) the empty result of `_PROTOCOL_TO_PRODUCT.get(..., "")` (OP:2328) is replaced by "MIS" with a WARNING (OP:2329-2337) and intent comes from _PRODUCT_TO_INTENT (OP:2338); add OP:2329-2338; (row 93, RP-09) the carve-out addendum maps A07 RP-09's post-fill side to P3A-S013 to S016 (A10_P3_CARVEOUT_ADDENDUM.md section 7, L112): the part column should read "P1; P3 carve-out addendum (post-fill side)"; (row 94, RP-16) mapping to the addendum is plausible (A10 side = "the post-fill gate", A09 AUDIT L653; A09 AUDIT L378: "A10's three call sites pass no margin"), but the addendum's section 7 does not list RP-16; (row 102, PD-02) the addendum does not list PD-02 either; PD-02's A10 side is "the calls that pass no tick or the constant" (A09 AUDIT L929): the clamp calls pass no tick (LIM:324-327, 346-349, 560-563), calc_sl_limit_price passes no tick (LIM:375-379, A11), and "the emergency-exit constant" should read DEFAULT_TICK fallback in OP._tick_for (OP:4026-4034, used OP:3902; A11). Other P5-scope facts re-checked and confirmed: M-07 (OP:693/697/700, OM:144, PositionClosed OP:2473, no InstrumentsRefreshed in A10 files), M-44 (OP:21, OP:232, OM:208), CS-10 (OP:3902, 3905, 4026-4034), PR-11 (determine_close_direction OP:224 import, OP:3886; none in OP:871-1763), CG-02 (OP:2323, OM:588-593, OM:414), CG-12 (OP:4192), IN-02 (OP:2214-2221, 3401-3404), DC-08 (OM:718-724), PS-01 (no entry_offset_pct in orders/), PQ-02 (no shutdown check in OP:871-1766), GA-02 (OM:714, OM:417).
  Draft wording (the lines changed at check; every other line as above):
  > | 1 | C36a | A01 | P1; P2 | P1-S044, P1-S095; P2-S065, P2-S108 (P2 CHECK C4 added this mapping; P2-S108 line corrected to CL:1687) | — |
  > | 3 | M-07 | A01 | P5; P3 | none in P1/P2; P5-S033, P5-S035; handlers P3 | A10 subscribers: OrderPlacer._on_order_filled, _on_order_partially_terminated, _on_order_status_changed (OP:693, 697, 700; sync), OrderManager._on_order_status_changed (OM:144; sync). A10 publisher: PositionClosed from the exit-fill handler (OP:2473, A11 pointer). No A10 file publishes or subscribes InstrumentsRefreshed. |
  > | 4 | M-08 | A01 | P3 | none in P1/P2; context P5-S033 (synchronous delivery; EventDispatchError to the publisher) | — |
  > | 5 | M-28 | A01 | P2; P5 | P2-S089 (entry orders row product from product_resolver.resolve(intent)); P5 pointer | Exit-side site: _PROTOCOL_TO_PRODUCT.get(fill_entry.order_protocol, "") in _handle_exit_fill (OP:2328; A11 pointer). |
  > | 6 | M-31 | A01 | P5 | none in P1/P2 | OP:420-423 comment "Keep in lockstep with order_reconciler._PRODUCT_TO_INTENT" above _PROTOCOL_TO_PRODUCT (OP:424-427); intent text only. |
  > | 12 | T-14 | A02 | P1; P2 | P1-S055, P1-S099; P2-S016 to P2-S021, P2-S110; P5-S023 (table row 'strategy order_protocol') | — |
  > | 15 | K-28 | A02 | P1; P2 | P1-S044, P1-S095; P2-S065, P2-S108 (as corrected); P5-S023 | — |
  > | 19 | P-06 | A03 | P2; P3 | P2-S085, P2-S112, P2-M06 (P2 CHECK C4 suggestion); P3 for the handlers' terminal sets (for example OP:1939) | — |
  > | 20 | P-09 | A03 | P2 | P2-S086 | — |
  > | 23 | R-01 | A03 | P2 | P2-S082 to P2-S085 | — |
  > | 24 | R-04 | A03 | P3 | P2-S081 (P2 CHECK C4 suggestion); P3 for OrderManager.update_order_status | — |
  > | 25 | R-06 | A03 | P2; P5 | P2-S016 to P2-S021, P2-S110 (CO activation: code-effective LIMIT_TRIPLE); P5-S023 | CO activation depends on the protocol choice: every entry uses OrderPlacer.default_order_protocol "LIMIT_TRIPLE" on the committed wiring; production protocol UNKNOWN / NOT ESTABLISHED (P2-S116). |
  > | 26 | R-14 | A03 | P2 | P2-S086, P2-S104 (same multiplicity facts as Q-24) | — |
  > | 42 | CS-08 | A04 | P1; P2; P5 | P1-S011, P1-S020, P1-S024; P2-S052, P2-S105; P5-S014, P5-S015, P5-S051 | Reader of the timeout list gated on order_placer, which main.py:3124-3139 does not pass (order_reconciler.py:301, 321, 844-845, 4179); the same gate also blocks the orphaned-PENDING feed and the _fill_map fallback (P5-S015, P5-S016). |
  > | 43 | CS-10 | A04 | P5 (A11 pointer) | none in P1/P2 | A10 file builder: _emergency_market_exit (OP:3860-4024) uses self._tick_for(symbol) (OP:3902; OP:4026-4034) and self._emergency_exit_buffer_pct (OP:3905; committed 0.01). Exit side under Q1 (b): A11. |
  > | 49 | MO-02 | A04 | P3 | none in P1/P2 (placer's zero-fill branch OP:1961-2015, per the A04 AUDIT) | — |
  > | 50 | MO-03 | A04 | P3 | none in P1/P2 (OM.update_order_status COALESCE; zero-fill alert OP:1977, per the A04 AUDIT) | — |
  > | 51 | MO-04 | A04 | P3 | none in P1/P2 (the OrderManager writer) | — |
  > | 52 | MO-11 | A04 | P5; P2 | P2-S110 (CO activation); P5-S045, P5-S049, P5-S051 | A10 start-up step reads the same non-terminal orders set (state_store.py:1041-1078) but inserts only SL/TGT/EOD rows (OP:819); the orders INSERT on the entry route is a plain INSERT via insert_orders_atomic (P2-S086); a reused broker id at that insert is A03/A04's subject. |
  > | 53 | MO-12 | A04 | P3 | none in P1/P2 (the fallback branch from OP:2017) | — |
  > | 54 | MO-13 | A04 | P3 | none in P1/P2 (partial-fill handling) | — |
  > | 55 | MO-14 | A04 | P2 | P2-S077 | — |
  > | 56 | MO-26 | A04 | P3 | none in P1/P2; context P5-S033, P5-S041 (pop-first in the partial handler) | — |
  > | 59 | PR-10 | A04 | P5 | none in P1/P2 | Emergency exit: A11 pointer (OP:3860-4024). Entry side: place() has no check of an existing position or product for the symbol (P1-S049); duplicate-symbol refusal is A09's risk engine. Whether one symbol held MIS and CNC rows at once: UNKNOWN / NOT ESTABLISHED. |
  > | 60 | PR-11 | A04 | P5 (A11 pointer) | none in P1/P2 | Caller in an A10 file: _emergency_market_exit (A11 pointer); no entry-route call of the position helpers in place() (grep of OP:871-1763). |
  > | 61 | CG-02 | A04 | P5 (A11 pointer); P3 | none in P1/P2 | Exit path _handle_exit_fill reads entry_actual_price with `or 0.0` (OP:2323; A11 pointer); close_trade skips the ceiling when entry_actual_price is NULL (OM:588-593; A11 pointer). Entry side: trades.entry_actual_price is set only by record_entry_fill (OM:414; P3). |
  > | 62 | CG-05 | A04 | P5 (A11 pointer) | none in P1/P2 | The cost call with direction is in _handle_exit_fill (OP:2324, 2363; A11 pointer); no cost call on the entry route. |
  > | 63 | CG-06 | A04 | P5 (A11 pointer) | none in P1/P2; P2-S061, P2-S110 | _handle_exit_fill derives product from _PROTOCOL_TO_PRODUCT.get(fill_entry.order_protocol, "") (OP:2328; A11 pointer). Entry side: fill_entry.order_protocol is place()'s local protocol, LIMIT_TRIPLE on the committed wiring, whatever the intent (P2-S061, P2-S110). |
  > | 64 | CG-07 | A04 | P5 (A11 pointer) | none in P1/P2 | Costing branch in the exit path (A11 pointer); none on the entry route. |
  > | 69 | IN-02 | A05 | P5 (A11 pointers) | none in P1/P2 | Token-0 consumers in an A10 file: SmartTgtManager registration token fallback 0 (OP:2214-2221, after the protective handoff) and the exit-retry lookup (OP:3401-3404): both A11 subjects. |
  > | 71 | IN-07 | A05 | P5 (A11 pointer) | none in P1/P2 | The code is _add_to_exit_retry / _on_ltp_tick_for_retry (OP:3361-3489), exit-retry machinery: A11 under Q1 (b). Boundary point for Claude (section 9). |
  > | 93 | RP-09 | A07 | P1 | P1-S007, P1-S068 | — |
  > | 94 | RP-16 | A07 | P3 carve-out addendum | EXCLUDED (P3 carve-out addendum): the post-fill circuit margin at the clamp_exit_into_band calls | — |
  > | 96 | XS-19 | A07 | P1; P2 | P1-S055, P1-S099; P2-S017, P2-S018 | — |
  > | 99 | VO-12 | A08 | P3; P2 | P2-S068 to P2-S073 (failure-route trade row); P3 for fill columns (record_entry_fill) | — |
  > | 102 | PD-02 | A09 | P3 carve-out addendum; P5 (A11 pointer) | EXCLUDED (P3 carve-out addendum) for LIM:324-327, 346-349, 560-563 | LIM:375-379 (SL limit with no tick) and the emergency-exit constant are A11 pointers. |
  > | 103 | PD-05 | A09 | P5 (A11 pointer) | none in P1/P2 | A10-file caller of marketable_limit_price: _emergency_market_exit (OP:3905; A11 pointer); no entry-route caller. |
  > | 104 | PD-06 | A09 | P3 carve-out addendum | EXCLUDED (P3 carve-out addendum) | — |
  > | 105 | PD-07 | A09 | P3 carve-out addendum | EXCLUDED (P3 carve-out addendum) | — |
  > | 107 | PD-10 | A09 | P1; P3 carve-out addendum | P1-S007, P1-S019, P1-S023, P1-S052 (signal-time side); fill-time calc_tgt_price side: EXCLUDED (P3 carve-out addendum) | — |
  > | 123 | RE-28 | A09 | P3 | none in P1/P2 (commit-then-record order at fill and partial fill) | — |
  > | 126 | FL-02 | A09 | P1 | P1-S072 to P1-S074 | — |
  > | 127 | FL-06 | A09 | P3 | none in P1/P2; context P5-S041 (get-then-pop in the dispatcher) | — |
  > | 128 | FL-07 | A09 | P1 | P1-S050, P1-S072 | — |
  > | 129 | FL-09 | A09 | P5 (A11 pointer) | none in P1/P2 | The placer's 0.0 default and exit quantity are in _handle_exit_fill (OP:2323; A11 pointer). |
  > | 130 | FL-10 | A09 | P3 | none in P1/P2; P5-S002 (record before handoff) | — |
  > | 132 | FL-16 | A09 | P3 | none in P1/P2 (fill recorded after a failed commit) | — |
  > | 135 | FL-27 | A09 | P5 (A11 pointer) | none in P1/P2 | release_used is called from the exit path (_handle_exit_fill; A11 pointer); no entry-route call. |
  > | 136 | LR-05 | A09 | P3 | none in P1/P2 (fill recorded after a failed commit) | — |
  > | 139 | GA-02 | A09 | P2; P3 | P2-S143 (trades status UPDATE sets updated_at, OM:714); P3 for record_entry_fill's updated_at (OM:417) | — |
- P5-S055 FACT (count check): the table has 140 rows, one per item, in the order of direction Revision 1 section 5; by owner A01 7,
  A02 9, A03 10, A04 40, A05 12, A06 12, A07 7, A08 4, A09 39 (total 140); no ID appears twice (the 140 (topic, ID) pairs and the 140
  bare IDs are both unique: A05 XC-04 / XC-06 and A09 XC-01 are different IDs). Rows naming each part (an item can name more than one):
  P1 66, P2 57, P3 18, P5 32, P3 carve-out addendum 5. Items that neither P1 nor P2 mapped: 64 (assigned above: P3, P5, the carve-out
  addendum, or P1/P2 where an existing statement already holds the A10 side, for example WA-06 via P1-M06).
  Check (P5 CHECK A): CONFIRMED — Re-parsed: 140 rows; owners A01 7, A02 9, A03 10, A04 40, A05 12, A06 12, A07 7, A08 4, A09 39; part counts P1 66, P2 57, P3 18, P5 32, addendum 5; no duplicate pair or bare ID. (Counts change if the RP-09 correction is applied: addendum 6.)
  Assembly note (Claude's independent check, 09-Dec-2026): after assembly and the resolutions above, the part column counts are P1 66, P2 57, P3 33, P5 32, addendum 6 (rows naming more than one part counted in each).
- P5-S056 FACT (items whose owner text names A10 for code that Q1 (b) places below the handoff): A05 IN-07 (Owner "A10 (the consumer's
  code and its classification)", A05 AUDIT L1910) concerns _add_to_exit_retry / _on_ltp_tick_for_retry; A04 CS-10, PR-10, PR-11 and
  A09 PD-05 name A10 for the emergency exit; A04 CG-02, CG-05, CG-06, CG-07 and A09 FL-09, FL-27 name A10 for the exit-fill path. Each
  keeps its owner and record; A10 holds only the pointer (section 1). Raised for Claude in section 9 (boundary, not decided here).
  Check (P5 CHECK A): CONFIRMED — IN-07 owner text matches A05 AUDIT L1910 verbatim. CS-10 (A04 AUDIT L3143), PR-10 (L4483), PR-11 (L4497), CG-02 (L4752), CG-05 (L4794), CG-06 (L4808), CG-07 (L4822), PD-05 (A09 AUDIT L971), FL-09 (A09 AUDIT L2423) owner fields name A10 as stated. FL-27 is a MATCH row whose own owner is A09 (A09 AUDIT L2625); its A10 link is the A09 RECONCILED record's A10 handoff list (and A04 CG-07's "A10 (the normal path's branch)"). Superseded in part by Rama's 3b decision (see section D, point 8).
- P5-S057 FACT (Open Issues Register entries naming A10) (corrected at Claude's independent check, 09-Dec-2026; ChatGPT's step-5 review of 09-Dec-2026, M-02):
  26 with A10 in the Owner field and 6 with A10 in another field (A04-37, A09-09, A09-23, A09-39, A09-44, A09-65). They stay under
  their originating topics, unchanged; this part neither reads them as A10 items nor maps them. A03-51 and A08-36, listed as the
  seventh and eighth in direction Revision 1 section 5 (lines 294-297), contain no "A10" text at ac94171: false positives of
  Claude's opening extraction, which split the register at the wrong block boundary (assembly check H4; section 3.2).
  Draft wording: (Open Issues Register entries naming A10, direction section 5 lines 294-297): 26 with A10 in the Owner field and 8
  with A10 in another field. They stay under their originating topics, unchanged; this part neither reads them as A10 items nor
  maps them.
  Check (P5 CHECK A): CONFIRMED — Direction L294-297: 26 Owner, 8 other.


## 2. The eleven D-49 items (plan section 3b): index

Rama's decision of 09-Dec-2026, 13:52 IST ("A11 pointers, explained"; D-49): the owner rows stay unchanged; the STUDY records the handoff point and explains that the exit code is A11's under D-48 B2 and Q1 (b); the section 3a carve-out is not extended to them. The full text of each is in its map row (section 1).

| Map row | ID | Owner topic | Owner text source | A10 handoff point |
|---|---|---|---|---|
| 71 | IN-07 | A05 | A05_AUDIT_2026-11-15.md L1910 | P5-S001 |
| 43 | CS-10 | A04 | A04_AUDIT_2026-11-13.md L3143 | P5-S001 |
| 59 | PR-10 | A04 | A04_AUDIT_2026-11-13.md L4483 | P5-S001 |
| 60 | PR-11 | A04 | A04_AUDIT_2026-11-13.md L4497 | P5-S001 |
| 61 | CG-02 | A04 | A04_AUDIT_2026-11-13.md L4752 | P5-S006 |
| 62 | CG-05 | A04 | A04_AUDIT_2026-11-13.md L4794 | P5-S006 |
| 63 | CG-06 | A04 | A04_AUDIT_2026-11-13.md L4808 | P5-S006 |
| 64 | CG-07 | A04 | A04_AUDIT_2026-11-13.md L4822 | P5-S006 |
| 103 | PD-05 | A09 | A09_AUDIT_2026-12-06.md L971 | P5-S001 |
| 129 | FL-09 | A09 | A09_AUDIT_2026-12-06.md L2423 | P5-S006 |
| 135 | FL-27 | A09 | A09_AUDIT_2026-12-06.md L2625 | P5-S006 |

## 3. Open Issues Register entries naming A10 (unchanged, under their topics)

Source: `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md` at algocore_system ac94171, read only; the list of IDs is direction Revision 1, section 5 (26 with A10 in the Owner field; 8 with A10 in another field). Each entry stays under its originating topic with its owner, status and treatment unchanged; naming A10 does not transfer it to A10. For each: the summary row as it stands in the register, and the line(s) of the entry that name A10 (the Owner field quoted; other fields by name and line).


### 3.1 Owner field names A10 (26)

- **A01-13** — summary row (L40): `| A01-13 | C23 (R17, remaining part) | 05-Nov-2026, batch 6 | History OPEN QUESTION (Rama does not remember); treatment AGREED |`
  - Owner field (L243), verbatim: | Owner | Rama; Claude records it (A01; A13 for the callback texts; A10 and A12 for entry-order handling and the square-off). |
  - Resolution field (L247) mentions A10 (not quoted here).
- **A03-17** — summary row (L700): `| A03-17 | H-06, H-07, H-08, H-10 (STUDY question 8) | 10-Nov-2026, batch 2; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L985), verbatim: | Owner | Rama answers; Claude records. AUDIT Owner fields: H-06: A12 (writer and meaning); A15 (dashboard mapping); A03 (comment and no CHECK); H-07: A12; A03 (comment, no CHECK); part Q (replacement); H-08: A16 (helper and readers); A03 (comment); H-10: A03 (comments); A15 (items 6 and 7), A11 (item 8), A09 or A18 (item 3), A20 (item 5), A01 (item 2, with W-18), A10 and A12 (item 9, the values). |
- **A03-30** — summary row (L713): `| A03-30 | R-02 (STUDY question 15, part 1(b)) | 11-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L1180), verbatim: | Owner | Rama answers; Claude records. AUDIT Owner fields: R-02: A10, A11, A12 (the writers); A03 (the trigger's storage scope; part H owns its DDL). |
- **A03-33** — summary row (L716): `| A03-33 | P-17, P-19, P-16, P-24, P-36 (STUDY question 16(b), (c) and (d)) | 11-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN for (b), (c) and (d)); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L1225), verbatim: | Owner | Rama answers; Claude records. AUDIT Owner fields: P-17: A03; A09; P-19: A03; A09; P-16: A03; A09; P-24: A03; A09; P-36: A03; A10, A11. |
- **A03-34** — summary row (L717): `| A03-34 | P-06, R-09, P-36 (STUDY question 16(e)) | 11-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L1240), verbatim: | Owner | Rama answers; Claude records. AUDIT Owner fields: P-06: A03 (the SQL sets); A12 (EOD and MIS cancel flows); A04 and A10 (order monitor and placer, the stored vocabulary); R-09: A12, A11, A13, A10 (the sets); A03 (the stored vocabulary); P-36: A03; A10, A11. |
- **A04-16** — summary row (L1524): `| A04-16 | OA-08 (STUDY question 11) | 13-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Impact field (L1780) mentions A10 (not quoted here).
  - Owner field (L1781), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the adapter's transition); A10 (the trade status); A12 (the recovery). |
- **A04-17** — summary row (L1525): `| A04-17 | OA-16; OA-15 related (STUDY question 12) | 13-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L1796), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the chokepoint's default; the call); A10, A11, A12, A13 (each caller's order type and fallback); A17 (the installed packages). |
- **A04-18** — summary row (L1526): `| A04-18 | OA-20 (STUDY question 13) | 13-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L1811), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the adapter's results); the callers' handling is part MO's and A10's to A13's. |
- **A04-25** — summary row (L1533): `| A04-25 | MO-13 (STUDY question 25) | 13-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L1916), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the order monitor); A10 (the placer's partial-fill handling); A12 (the backstop); A13 (the soft kill). |
- **A04-26** — summary row (L1534): `| A04-26 | OA-22 (STUDY question 34) | 13-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Evidence field (L1929) mentions A10 (not quoted here).
  - Owner field (L1931), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the methods); A10 (cover-order activation; question 28); A11 (the trail). |
  - Next action field (L1933) mentions A10 (not quoted here).
  - Resolution field (L1935) mentions A10 (not quoted here).
- **A04-27** — summary row (L1535): `| A04-27 | RL-01 (STUDY question 17) | 13-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L1946), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the 429 handling and the limiter's rationale); A02 (K-32); A13 (the kill switch's whitelist); A10 (the exit-leg failure handler). |
- **A04-32** — summary row (L1540): `| A04-32 | PR-11 (STUDY question 26, part 2) | 13-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2021), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the helpers); A13 and A10 (the callers' logs). |
- **A04-33** — summary row (L1541): `| A04-33 | PR-10 (STUDY question 27); with Rama's additional input on traded stocks | 13-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2036), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the helper's symbol-net contract); A13 (the kill switch's flatten); A10 (the emergency exit); A06 and A10 also for Rama's additional input (4). |
  - Resolution field (L2040) mentions A10 (not quoted here).
- **A04-34** — summary row (L1542): `| A04-34 | CG-05 (STUDY question 29) | 13-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2051), verbatim: | Owner | Rama answers; Claude records. Topic: A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades). |
- **A05-02** — summary row (L2111): `| A05-02 | IN-09, part a (STUDY question 26) | 15-Nov-2026, batch 1; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2188), verbatim: | Owner | Rama answers; Claude records. Topic: A05 (the cache contract); the consumers' owners (A04, A06, A08, A09, A10, A11). |
- **A05-07** — summary row (L2116): `| A05-07 | DC-09, part a (STUDY question 34) | 15-Nov-2026, batch 1; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2263), verbatim: | Owner | Rama answers; Claude records. Topic: A05 (the script); A10 and A12 (which symbols were actually traded). |
- **A05-11** — summary row (L2120): `| A05-11 | LF-17 (STUDY question 3) | 16-Nov-2026, batch 2; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2323), verbatim: | Owner | Rama answers; Claude records. Topic: LF-17: A05 (the feed); A10 (the subscribing caller); A15 (the census). |
- **A05-33** — summary row (L2141): `| A05-33 | IN-06, IR-01 (STUDY question 22) | 16-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2638), verbatim: | Owner | Rama answers; Claude records. Topic: IN-06: A05 (the field's meaning and the file's coverage); part IR (the writer's rule); A04 (CG-04, unchanged); A10; IR-01: A05 (the refresh and the file's design); A04 (CG-04, unchanged); A10 (whether any F&O instrument was traded, CG-04). |
- **A05-34** — summary row (L2142): `| A05-34 | IN-06 (STUDY question 23) | 16-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2653), verbatim: | Owner | Rama answers; Claude records. Topic: IN-06: A05 (the field's meaning and the file's coverage); part IR (the writer's rule); A04 (CG-04, unchanged); A10. |
- **A05-35** — summary row (L2143): `| A05-35 | IR-19, IN-02 (STUDY question 25, part a) | 16-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2668), verbatim: | Owner | Rama answers; Claude records. Topic: IR-19: A05; IN-02: A05 (the cache and the file's contents); part IR (the writer's RI12 rows and the 20-percent rule); A08, A10 (their consumers' handling). |
- **A05-37** — summary row (L2145): `| A05-37 | IN-02 (STUDY question 25, part c) | 16-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2698), verbatim: | Owner | Rama answers; Claude records. Topic: IN-02: A05 (the cache and the file's contents); part IR (the writer's RI12 rows and the 20-percent rule); A08, A10 (their consumers' handling). |
- **A05-38** — summary row (L2146): `| A05-38 | IN-02 (STUDY question 25, part d) | 16-Nov-2026, batch 3; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2713), verbatim: | Owner | Rama answers; Claude records. Topic: IN-02: A05 (the cache and the file's contents); part IR (the writer's RI12 rows and the 20-percent rule); A08, A10 (their consumers' handling). |
- **A05-43** — summary row (L2150): `| A05-43 | IR-01, IR-15 (STUDY question 28, part a) | 17-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2773), verbatim: | Owner | Rama answers; Claude records. Topic: IR-01: A05 (the refresh and the file's design); A04 (CG-04, unchanged); A10 (whether any F&O instrument was traded, CG-04); IR-15: A05. |
- **A05-44** — summary row (L2151): `| A05-44 | IR-01 (STUDY question 28, part b) | 17-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2788), verbatim: | Owner | Rama answers; Claude records. Topic: IR-01: A05 (the refresh and the file's design); A04 (CG-04, unchanged); A10 (whether any F&O instrument was traded, CG-04). |
- **A05-45** — summary row (L2152): `| A05-45 | IR-01, IR-18 (STUDY question 29) | 17-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Owner field (L2803), verbatim: | Owner | Rama answers; Claude records. Topic: IR-01: A05 (the refresh and the file's design); A04 (CG-04, unchanged); A10 (whether any F&O instrument was traded, CG-04); IR-18: A05. |
- **A08-19** — summary row (L4283): `| A08-19 | VO-04 (A08-Q-13) | 30-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN / not established); VO-04's treatment T1 (group VO-B) |`
  - Owner field (L4581), verbatim: | Owner | Rama answers; Claude records. Topic: A08 (`sr_detector/detector.py`); A06's and A10's before-hand-off cases at the interface only. |

### 3.2 Another field mentions A10 (6; corrected at Claude's independent check from the 8 of direction Revision 1)

- **A03-51** — summary row (L734): `| A03-51 | J-01, J-02, J-45 (STUDY question 28) | 11-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Correction (Claude's independent check, 09-Dec-2026): this entry contains no "A10" text at ac94171 (assembly check H4); it was listed in error by Claude's opening extraction, which split the register at the wrong block boundary and picked up the next topic's preamble; it is not an A10-mentioning entry. Kept here only to show the correction; the count is 6.
- **A04-37** — summary row (L1545): `| A04-37 | PR-05 (STUDY question 37, part 1) | 13-Nov-2026, batch 4; read-back confirmed | History: OPEN QUESTION (Rama answered OPEN); treatment: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Resolution field (L2100) mentions A10 (not quoted here).
- **A08-36** — summary row (L4300): `| A08-36 | none (ISA-Q2; RS-02, records) | 30-Nov-2026, batch 6; read-back confirmed | History-records: OPEN QUESTION (Rama answered OPEN / not established); records confirmation only; changes no code fact and no earlier record |`
  - Correction (Claude's independent check, 09-Dec-2026): this entry contains no "A10" text at ac94171 (assembly check H4); it was listed in error by Claude's opening extraction, which split the register at the wrong block boundary and picked up the next topic's preamble; it is not an A10-mentioning entry. Kept here only to show the correction; the count is 6.
- **A09-09** — summary row (L4858): `| A09-09 | LR-06 (KNOWN DEFECT reading (condition (d)); batch-1 item A10) | 07-Dec-2026, batch 1; read-back confirmed | KNOWN DEFECT reading: OPEN QUESTION (Rama answered OPEN on 07-Dec-2026); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Entry heading (L5037) contains "A10" as a batch item label: ### A09-09 — A10: A partly closed trade at the next startup (LR-06)
  - Resolution field (L5050) mentions A10 (not quoted here).
- **A09-23** — summary row (L4872): `| A09-23 | PD-10 (A09-Q-10; batch-1 item B11) | 07-Dec-2026, batch 1; read-back confirmed | History / intent: OPEN QUESTION (Rama answered OPEN on 07-Dec-2026); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Evidence field (L5254) mentions A10 (not quoted here).
- **A09-39** — summary row (L4888): `| A09-39 | PD-08, PD-09, PD-10, PD-12 (treatment, group PD-C; batch-2 question Q3) | 07-Dec-2026, batch 2; read-back confirmed | Treatment: OPEN QUESTION (T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Evidence field (L5494) mentions A10 (not quoted here).
- **A09-44** — summary row (L4893): `| A09-44 | PS-05, PS-09 (treatment, group PS-C; batch-3 question Q3) | 07-Dec-2026, batch 3; read-back confirmed | Treatment: OPEN QUESTION (T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Resolution field (L5575) mentions A10 (not quoted here).
- **A09-65** — summary row (L4914): `| A09-65 | XC-01 (treatment, group XC-A; batch-8 question 1) | 08-Dec-2026, batch 8; read-back confirmed | Treatment: OPEN QUESTION (T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details) |`
  - Evidence field (L5884) mentions A10 (not quoted here).
