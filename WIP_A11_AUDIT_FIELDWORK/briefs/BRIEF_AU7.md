# A11 AUDIT PART AU7 — LIFECYCLE, CONCURRENCY, RESTART AND BOUNDARY MAP (writer brief; read briefs/BRIEF_AUDIT_COMMON.md first)

Part AU7 audits what STUDY part P7 studied: STUDY sections 9 to 14 and evidence file
evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md (135 statements: P7-S001 to P7-S133 and
P7-M01, P7-M02). It is the cross-part part: it is written after AU1 to AU6 have been written and checked (plan REV1
section 7.1, Round 7), it reads all of EV-HO (evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md), and it consolidates
STUDY sections 10 to 14 (configuration H29, threads H30, restart H31, errors H32, boundary map H33), each part having
audited its own share. AU7 adds the cross-part view; it does not repeat the parts' audits.
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM
orders/order_protocol_limit.py; CO orders/order_protocol_co.py; STM orders/smart_tgt_manager.py; BEM
orders/breakeven_manager.py; SBM orders/sl_breach_monitor.py; SEM orders/structure_exit_manager.py; TRM
orders/tgt_retry_manager.py; SR orders/slippage_recorder.py; ST orders/shadow_tracker.py; CG orders/cnc_gtt.py; CGM
orders/cnc_gtt_monitor.py; ORC orders/order_reconciler.py (A12); ZA broker/zerodha_adapter.py (A04); MON
broker/order_monitor.py (A04); EV core/events.py; SS core/state_store.py (A03); SYS config/system_config.yaml (A02); CL
core/config_loader.py (A02); main.py (A01). Line ranges below are leads at the baseline; confirm each before relying on
it. Record prefix: LC. Your allocation: inputs/allocation/AU7_ALLOCATION.txt (108 lines).

## 1. The map: the six checked parts (leads only; prove every fact again from the code)
Each part has a writer's draft and a checker's check (both read-only, pinned in your prompt):
- AU1 AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md and AU1_CHECK/A11_AU1_AUDIT_CHECK.md (records FP-)
- AU2 AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md and AU2_CHECK/A11_AU2_AUDIT_CHECK.md (RQ-)
- AU3 AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md and AU3_CHECK/A11_AU3_AUDIT_CHECK.md (SB-)
- AU4 AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md and AU4_CHECK/A11_AU4_AUDIT_CHECK.md (XF-)
- AU5 AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md and AU5_CHECK/A11_AU5_AUDIT_CHECK.md (GT-)
- AU6 AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md and AU6_CHECK/A11_AU6_AUDIT_CHECK.md (SH-)
How to use them:
- Where a check gives a record or disposition the verdict CORRECTED, the check's corrected text applies; where it gives
  CONFIRMED, the draft applies. Cite a part record as "FP-12" or "SB-07 as corrected by the AU3 check".
- A checker's proposed records ("proposed FP-40" and the like), its contested KNOWN DEFECT readings, its owner notes
  and its scope notes are NOT resolved: Claude resolves them for all seven parts after Round 8. Do not rely on a
  proposal as a disposition, do not decide between a writer and a checker, and do not restate a proposal as your own
  finding. Where your subject overlaps a proposal, establish the facts from the code yourself, write your own record
  if one is needed, and cross-reference the proposal as "proposed SH-57 (AU6 check; unresolved)".
- A part record that already covers a subject in full is a disposition by pointer ("pointer to XF-41, counted
  there"; plan REV1 section 4.3); state in the pointer what the part record covers. Write an LC record only for what
  is cross-part (two or more parts, or a part and another topic) or for an allocated item no part record covers.
  Never re-classify, renumber or re-word a part's record. If your evidence at 970aabf contradicts a checked part
  record, record the code fact in your own record or in section 12 as an open point for Claude, and leave the part
  record as it stands.
- Read selectively, to keep your working context small: never read a draft or a check in full in one step. Use
  `grep -n` for IDs and subjects within the twelve named files, then read only the line ranges you need with `sed -n`
  or the Read tool with an offset and limit. Where each subject sits: records in drafts sections 3 and 4; focused
  questions 1.4; dispositions 2; handoffs 5; could-not-establish 7; OPEN FOR RAMA dependencies 10; observations 11;
  scope notes 12. In the checks: record verdicts in section A; disposition verdicts B; proposed records and missed
  items C; inherited-item checks E; scope notes H.3; observations I. Search every mention of "AU7" and "P7-S" in the
  twelve files: points that the parts left to AU7 are there.

## 2. Allocation (every line of your slice gets a disposition or an outcome)
- Points for the AUDIT: 18 (P7-S118 points 1 to 18; slice section A).
- Inherited items, primary: 29 (slice section B): L1-002 A01 C14; L1-003 A01 C15; L1-012 A02 K-12; L1-013 A02 K-21;
  L1-054 A04 CG-12; L1-063 A05 FB-01; L1-064 A05 FB-02; L1-065 A05 FB-07; L1-066 A05 FB-14; L1-067 A05 XC-04; L1-085
  A09 PD-14; M1 R-01 A02 T-07, R-03 A03 H-09, R-05 A03 R-01, R-06 A03 R-09, R-08 A04 CL-17, R-11 A04 RD-07 (whether
  any A11 code calls get_open_orders: search every form before answering), R-12 A04 MO-25, R-14 A05 IN-09 (UNKNOWN; it
  stays UNKNOWN unless A11 evidence establishes something inside A11's scope), R-17 A01 S-28, R-18 A01 S-29, R-20 A02
  K-47, R-26 A03 H-28, R-35 A03 R-25, R-36 A03 R-42, R-39 A04 CS-18, R-54 A10 AX-10; M2 A05 CA-10 (A11 managers stopped
  early; main.py L1739, L1753) and A09 PD-03 (round_to_tick callers in three A11 files): list each M2 pointer with a
  pointer to your records or the parts' records if the code touches its subject (the D-42 (2) form; no extra
  fieldwork). Original topic, ID, owner, classification, status and treatment are quoted unchanged from EV-HO.
- Open Issues Register entries: 29 (slice section C). C-01 to C-25 are the 25 entries of EV-HO section 6, L4 (a),
  whose Owner field names A11: give each a disposition on A11's side only (the entry's topic, ID, owner, status and
  wording quoted unchanged from the Open Issues Register; A11's side; record or pointer). C-b1 to C-b4 (A09-10, a false
  match; A10-34, A10-37, A10-40) get "reference only" and nothing more. No entry is answered, re-asked, closed or
  re-owned. For C-09 (A03-37), AU6's SH-28 is a lead (the AU6 check gives it MATCH on the A11 side); A03 Q-22 and
  A03-37 stay as their topic records them.
- UNKNOWN items: 14 (slice section D): A11-U-01 to A11-U-11, A11-U-14, A11-U-17 and A11-U-18. Each stays UNKNOWN / NOT
  ESTABLISHED unless new admissible evidence exists (plan REV1 section 5.1; both legacy machines are terminated);
  record the static side you checked; where the static code itself shows a defect, record it as a separate ISSUE with
  the runtime part kept UNKNOWN. Your part-level H34 list is P7-S116 and P7-S117 (section 2.2 of your draft).
- Functions of the nine A11 paths: none allocated to AU7 (slice section E is empty; write "none allocated" in 2.4).
- FH rows: FH-37 (A10's fill-map rehydration, OP rehydrate_fill_map about OP L773-839, called at main.py about L3955):
  cited only (D-49, D-52 D1), with the record that cites it; A10's side is not re-audited.
- STUDY coverage (slice section G): STUDY 9.1 to 9.7; sections 10 to 14 consolidated; all 135 statements of the P7
  evidence file read; all of EV-HO read; EV-INV for the paths and rows you cite.
- STUDY section 19 (slice section H): P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA (section 5 below); P7-S131 stays
  answered (STUDY 19.2); P7-S119 to P7-S128 stay allocation notes (STUDY 19.3): carry them unchanged and record the
  dependencies.

## 3. What AU7 audits (leads from STUDY sections 9 to 14 and the P7 evidence; confirm at 970aabf)
1. Reachability (STUDY 9.1): which A11 components are constructed, enabled or dormant at the committed configuration,
   proved again from main.py's wiring and SYS; the parts' section 1 findings are the map. Every cross-path finding
   states whether each path is reached at the committed configuration; an unreached path is labelled as such.
2. States and transitions (STUDY 9.2; A3, A4): the trades rows (status, closure and exit columns), the orders rows of
   the exit legs, gtt_state rows, the A11 flags and the in-memory maps (OP's fill map and exit-retry queue, the
   managers' tracked sets, CGM's pre-open queue, ST's active innings), across all paths: for each transition the writer
   (file:line), the from-state predicate or its absence, the thread, and the terminal-state trigger as consumed (A03's
   schema). Whether the transitions the code writes agree with every intent source found (Q7, sub-question 1).
3. Races, duplicate actions and sequencing (STUDY 9.3; D16, E18): for each pair of paths that can act on one trade
   (breakeven, smart target, breach monitor, structure exit, the TGT retry, the exit retry, the emergency exit, the
   exit-fill handler, the GTT monitor, and A12's reconciler where it acts on an A11 trade: pointer only), the shared
   state, the guards present and absent, the threads, and whether both paths are reached at the committed
   configuration.
4. Idempotency (STUDY 9.4; E20): repeated events (a fill or close published again), retries, restarts and concurrent
   callbacks; which writes and broker calls are deduplicated, by what, and which are not. Runtime guarantees are not
   inferred.
5. The A12 handoff (STUDY 9.5; G27) and the other boundaries (STUDY section 14; H33; Q1's A10/A11 boundary side; Q7,
   sub-question 4): every point where A11 code hands a trade, order or GTT to A12 code or A12 code acts on A11 state,
   and the A10/A11 handoff contract (the filled entry; whether order protocol, product and intent are inferred
   consistently at the boundary), with the calls, data, state and decisions crossing to A01 to A10, A12, A13, A14,
   A15 and A19; owners from the Master System Investigation Index (cite the index line). Another topic's logic stays
   its own: record the call, arguments, the contract relied on and the cross-reference. This includes what ORC does
   with the value that CGM's reconcile pass returns (call site in ORC only; A12's file), recorded whichever way the
   code reads.
6. Sources of truth (STUDY 9.6; G28; Q7, sub-question 2): for each A11 decision, which store or broker answer it
   reads; where two paths update the same state from different sources; every point where broker state and local
   state can diverge.
7. Precision and non-finite values (STUDY 9.7; C11): tick sources, quote keys, rounding implementations, and NaN,
   infinite, zero and unknown-symbol values at A11 call sites (with L1-054, L1-067, L1-085).
8. Configuration consolidated per key (STUDY section 10; H29; Q8): one row per key that any A11 path reads: definition,
   schema, loader, default, validation, every A11 read site (file:line), overrides, consumer-side floors and casts,
   hardcoded fallbacks and literals with no key, effective or not, the committed value (FACT about the file) and the
   production value (UNKNOWN / NOT ESTABLISHED), with the part records that cover each key; stale or contradictory
   intent sources named (with L1-012 and L1-013). A02 keeps the definitions.
9. Threads, locks, callbacks and schedulers (STUDY section 11; H30): one row per thread or dispatch route, the A11
   work it runs, the locks taken and what they do and do not cover, and event ordering (the event bus calls
   synchronous subscribers on the publisher's thread: EV about L321-L336, to confirm). This includes, recorded from
   the registration and dispatch code whichever way it reads, whether OP's exit-retry tick callback and ST.on_tick are
   called on the same LiveFeed consumer thread (proposed SH-57 of the AU6 check stays unresolved; record the facts
   only).
10. Restart, recovery, start-up and shutdown order (STUDY section 12; H31; with L1-002 and L1-003): for an open
   position, a pending protective order, a GTT, a queued retry and an exit in progress, what a restart keeps, loses and
   re-verifies; the start-up and shutdown order as it touches A11 (main.py call sites only, A01's code; leads: CG
   hydration about L3039, the synchronous reconcile about L3880, FH-37 about L3955, signal handlers about L3958, order
   monitor and reconciler start about L3960-3961, smart target and TGT retry start about L3976-3977, wait about L4249,
   _shutdown about L1599, the shutdown event about L1629).
11. Errors (STUDY section 13; H32): each escaping exception path to the handler that finally catches it and what is
   lost on the way (check which classes each handler catches: for example BrokerRateLimitError, BrokerError and
   RateLimitAbortedError, the last a TradingSystemError and not a BrokerError; broker/rate_limiter.py and
   core/exceptions.py, to confirm), and the backstops.

## 4. Focused questions for AU7 (direction, FOCUSED AUDIT QUESTIONS; section 1.4 of your draft)
- Q7, all sub-questions: the full state progression from entry fill through first protection, management, exit
  intent, broker order, exit fill, local close and handoff; every competing source of truth and every point where
  broker and local state can diverge; idempotency, concurrency, restart, duplicate or lost events and shutdown races
  across all A11-owned routes; for A10/A11, A11/A12 and A11's other named boundaries, the exact ownership boundary and
  handoff contract, cross-referenced, not changed.
- Q8, consolidated per key (item 8 of section 3), with every stale or contradictory intent source named.
- Q1, the A10/A11 boundary side (consolidated here; AU1 audited first protection): whether every entry-fill route is
  delivered to the A11 handler the sources intend, and whether order protocol, product and intent are inferred
  consistently at the boundary.
Map every sub-question to the records (yours and the parts') that answer it.

## 5. OPEN FOR RAMA in AU7 (plan REV1 section 5.2; audit the facts, decide nothing)
- P7-S132 SQ1: the A11-side facts of CHECK1's CLOSED_MANUAL closure of A11 trades by exits that A12 places (AU4 records
  its side; see AU4's section 10). Which topic follows the classification, costs and capital release is not decided.
- P7-S132 SQ2: the A11-side facts of the route between the shutdown event and the order monitor's stop where a
  rate-limit abort sends a first placement to the emergency exit and the hard kill (AU2 records its side; see AU2's
  RQ-29 and section 10). Which topic examines the route is not decided.
- P7-S132 SQ3 is AU4's; P7-S129 is AU5's; P7-S130 is AU2's and AU5's: list the parts' dependent records in your
  section 10 as pointers, without re-auditing them.
- Every record of yours whose disposition depends on one of them carries "Depends on: P7-S1xx (OPEN FOR RAMA)" and is
  listed in section 10 with why; decide nothing, and neither broaden nor narrow A11 because of them.

## 6. Output
/home/user/a11_audit_fieldwork/AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md, structured
exactly as BRIEF_AUDIT_COMMON section 9 (sections 1 to 12), records LC-01 onward; with AU7/START_LOG.md and
AU7/PROGRESS_LOG.md. In section 2:
- Each slice line has exactly one disposition row, whose first cell begins with the slice line's own key, as the
  slice writes it: A-001 to A-018, B-002 to B-169, C-01 to C-25 and C-b1 to C-b4, D-U-01 to D-U-18, "FH-37", "STUDY
  9.1" to "STUDY 9.7", "STUDY section 10" to "STUDY section 14", "P7-S001..P7-S133" (the statements line), "EV-HO"
  (the EV-HO and EV-INV line), "P7-S129" (the OPEN FOR RAMA line), "P7-S131" and "P7-S119" (the two other H lines);
  the item's own ID may follow in the same cell (for example "B-002 L1-002", "C-01 A03-03", "D-U-01 A11-U-01"). A line
  that needs branch rows keeps one row with the key and gives the branches inside it.
- 2.3 has two tables: the inherited items (B lines), then the Open Issues Register entries (C lines, C-b1 to C-b4 as
  "reference only").
- 2.6 gives, after the STUDY coverage table, the consolidated tables of section 3 items 8 to 11 and the boundary map
  (2.6.1 configuration per key; 2.6.2 threads, locks and dispatch; 2.6.3 restart and start-up/shutdown order; 2.6.4
  escaping exceptions and final handlers; 2.6.5 boundary map and handoff contracts). Each row cites code file:lines
  and the records (LC and part records) that cover it; a table row is not a record and carries no result.
Save after every record block or sub-section and at least every 15 minutes, as your prompt says.
