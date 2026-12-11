# A11 PART P7 — CROSS-PART SYNTHESIS (writer brief; read briefs/BRIEF_COMMON.md first)

Plan Revision 1, section D, part P7: written after P1 to P6 are checked. Every statement is re-established from the
code; the six checked parts are used as a map. P7 adds the cross-part view; it does not repeat the parts' studies.
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM
orders/order_protocol_limit.py; CO orders/order_protocol_co.py; STM orders/smart_tgt_manager.py; BEM
orders/breakeven_manager.py; SBM orders/sl_breach_monitor.py; SEM orders/structure_exit_manager.py; TRM
orders/tgt_retry_manager.py; SR orders/slippage_recorder.py; ST orders/shadow_tracker.py; CG orders/cnc_gtt.py; CGM
orders/cnc_gtt_monitor.py; ORC orders/order_reconciler.py; ZA broker/zerodha_adapter.py; MON broker/order_monitor.py;
EV core/events.py; SS core/state_store.py; SYS config/system_config.yaml; CL core/config_loader.py.
Line references are at the baseline; confirm each one before relying on it.

## Ledger (overrides BRIEF_COMMON section 2)
Read inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt wherever BRIEF_COMMON names the Revision 1 file.
Revisions 1 and 2 are superseded (kept in inputs/superseded/; do not use them). Copy each item's fields from Revision 3
and cite ledger items by their IDs (L1-nnn, L2-nn, FH-nn, R-nn), never by ledger line numbers.

## The map: the six checked parts (leads only; prove every fact again from the code)
Drafts and checks (read-only; where a check corrects a statement or adds a MISSED item, the check applies):
- P1 P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md and P1/A11_P1_CHECK.md
- P2 P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md and P2/A11_P2_CHECK.md
- P3 P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md and P3/A11_P3_CHECK.md
- P4 P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md and P4/A11_P4_CHECK.md
- P5 P5/A11_P5_CNC_GTT_PROTECTION_DRAFT.md and P5/A11_P5_CHECK.md
- P6 P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md and P6/A11_P6_CHECK.md
Two statements carry reviewer corrections that are applied at assembly, P3-S033 and P4-S145: do not rely on their
wording. Read the drafts by section, not in full, unless a subject needs more. Where each subject sits:
- Reachability at the committed configuration (which components are constructed, enabled or dormant): P1 sections 1
  and 2; P2 section 1; P3 section 1; P4 section 1; P5 section 1; P6 section 1.
- Status writes and predicates (A4 input): P1 sections 3, 4 and 6; P2 sections 1, 4, 5 and 7; P3 sections 2 to 5;
  P4 sections 2, 5 and 8; P5 sections 5 to 7; P6 section 6.
- Guards and sequencing (D16, E18, E20 input): P1 section 3; P2 section 7; P3 section 5; P4 section 9; P5 section
  7; P6 sections 4 and 6.
- Tracking and restart (A3, H31 input): P1 section 6; P2 sections 3 and 9; P3 section 6; P4 section 11; P5 section 8;
  P6 section 7. FH-37 (OP rehydrate_fill_map OP L773-839, called at main.py L3955) is CITED ONLY (A10's).
- Configuration keys (H29 input): P1 section 7; P2 section 8; P3 section 7; P4 section 10; P5 section 9; P6 section 8.
- Locks, threads, callbacks, errors, precision (H30, H32, C11 input): P1 section 8; P2 section 9; P3 section 8; P4
  section 11; P5 section 10; P6 section 9.
- UNKNOWNs (H34 input): the "UNKNOWNs" section of each draft (P1 11, P2 12, P3 11, P4 13, P5 13, P6 12).
- Boundary pointers and scope questions: the last section of each draft (P1 12, P2 13, P3 12, P4 14, P5 14, P6 13),
  and every mention of "P7" in the six drafts and checks (search them).
- Start-up and shutdown order (main.py, A01's code: call sites only): main.py L3039 (CG hydration), L3880 (the
  synchronous reconcile_once), L3955 (FH-37), L3958 (signal handlers), L3960 to L3961 (order monitor and reconciler
  start), L3976 to L3977 (smart target and TGT retry start), L4249 (wait), L1599 (_shutdown); leads: P5 check P5-M04
  and P5-M05, P6-S104 as corrected, P1 check P1-M01.

## Scope (what P7 writes)
1. A3 and A4: the code-defined states and transitions, from the recorded status writes of all A11 paths: trades rows
   (status, closure and exit columns), orders rows (exit legs), gtt_state rows (status, needs_review), the A11 flags
   (for example the TGT-retry flags and exits_verified) and the in-memory maps (OP's fill map and exit-retry queue, the
   managers' tracked sets, CGM's pre-open queue, ST's active innings). For each transition: the writer (file:line),
   the from-state predicate or its absence, the thread, and what the terminal-state trigger does (A03's schema: as
   consumed). No state model is invented: list only states and transitions the code writes.
2. D16 and E18: races, duplicate actions and sequencing between breakeven, smart target, breach monitor, structure
   exit, the TGT retry, the exit retry, the emergency exit, the exit-fill handler, the GTT monitor and A12's
   reconciler where it acts on an A11 trade (pointers to A12). For each pair: the shared state, the guards present and
   absent, the threads, and whether both paths are reachable at the committed configuration; what the code would do on
   an unreached path is labelled as such.
3. E20: idempotency across paths: repeated events (a fill or close published again), retries, restarts and concurrent
   callbacks; which writes and broker calls are deduplicated (by what) and which are not. Establish from the code; do
   not infer runtime guarantees.
4. G27: the consolidated handoff to A12 (session close, square-off, closure classification, reconciliation): every
   point where A11 code hands a trade, an order or a GTT to A12 code or A12 code acts on A11 state (pointers only; A12's
   logic stays A12's).
5. G28: sources of truth across position, order, trade and GTT state: for each A11 decision, which store or broker
   answer it reads; where two paths update the same state from different sources; divergent updates.
6. C11 and H29 to H34 consolidated: one configuration table (H29: key, every A11 reader file:line, code default or
   fallback, consumer-side floor or cast, committed value where quoted, production value UNKNOWN / NOT ESTABLISHED; A02
   keeps the definitions); one table of locks, threads, callbacks and schedulers (H30), with event ordering and
   dispatch mode; restart and recovery across parts (H31: an open position, a pending protective order, a GTT, a
   queued retry, an exit in progress; start-up and shutdown order); errors (H32: each escaping exception path to its
   final handler and what is lost); the boundary map (H33: calls, data, state and decisions crossing to A01 to A10,
   A12, A13, A14, A15, A19 and any other topic met); what static evidence cannot establish (H34); precision, tick
   sources, quote keys and invalid or non-finite values at A11 call sites (C11).
7. Cross-part scope questions and open points: the writers' scope questions P2 SQ-1 and SQ-2, P3-SQ1 to P3-SQ5, P4
   SQ-1 to SQ-3 (P4-S191 to S193), P5 SQ-1 to SQ-3 (P5-S121 to S123) and P6 SQ-1 (P6-S142), as their checks leave them:
   record the cross-part facts each one needs, with file:line, and leave every decision open (no answer that changes
   scope; OPEN FOR RAMA where Rama must decide).
8. Questions for P7: A3 (P7 side), A4, D16, E18, E20 (P7 side), G27 (P7 side), G28, C11 and H29 to H34 (consolidated).

## Inherited items (ledger Revision 3; answer each item's "A11 receiving-side question")
- Primary (11): L1-002 A01 C14; L1-003 A01 C15; L1-012 A02 K-12; L1-013 A02 K-21; L1-054 A04 CG-12; L1-063 A05 FB-01;
  L1-064 A05 FB-02; L1-065 A05 FB-07; L1-066 A05 FB-14; L1-067 A05 XC-04; L1-085 A09 PD-14.
- P7's added side only (P4 answers first): L1-028 A03 R-02 [P4, P7].
- M1 records (ledger section 7), P7 first (16): R-01 A02 T-07; R-03 A03 H-09; R-05 A03 R-01; R-06 A03 R-09; R-08 A04
  CL-17; R-11 A04 RD-07 (no A11 caller of get_open_orders was found at the opening in the nine files or the L3 rows:
  confirm or correct with a search of every form); R-12 A04 MO-25; R-14 A05 IN-09 (UNKNOWN: it stays UNKNOWN unless A11
  evidence establishes something inside A11's scope); R-17 A01 S-28; R-18 A01 S-29; R-20 A02 K-47; R-26 A03 H-28;
  R-35 A03 R-25; R-36 A03 R-42; R-39 A04 CS-18; R-54 A10 AX-10.
  P7's added side only: R-16 A10 AL-10 (UNKNOWN; P4 first).
- M2 pointers (plan annex 3): A05 CA-10 (A11 managers stopped early; main.py L1739, L1753) and A09 PD-03
  (round_to_tick callers in three A11 files): list each with a pointer to your statements; no extra fieldwork unless
  no part covers it.

## Rules confirmed in Rounds 1 to 6 (apply them to every statement)
1. Absence claims ("no code reads, calls or writes X"): search every form before writing one: attribute access;
   getattr, hasattr or setattr with the name as a string; dictionary reads of configuration (.get("key"), ["key"]) in
   all non-test files, ops_dashboard/, scripts/ and reports/ included; keyword arguments at constructions; SQL text.
   State the scope of the search in the statement.
2. Exclusive claims ("only", "the one", "every", "never"): list every writer, caller or path that the claim covers,
   including event-driven ones (an OrderStatusChanged or PositionClosed subscriber writes too) and other topics'
   writers of the same rows (for example A12's reconciler), before writing it.
3. Conditional actions: when a value is computed and then sent, written or published, name every guard between the
   computation and the call (comparisons with stored state, rounding re-checks, locks, rate limiters, early returns);
   do not write "it is sent" when a guard can stop it.
4. Labels: what the code text shows (a call, a signature, a raise statement, the except clauses on a path, a literal,
   a wiring argument) is FACT; a consequence that rests only on Python, standard-library or SQLite semantics (a call
   that cannot bind its arguments raising TypeError, float(None), a comparison with None or NaN, naive against aware
   datetimes, binary-float arithmetic and int() truncation, Decimal behaviour, executor and thread behaviour) is
   INTERPRETATION (A01_AUDIT_2026-11-05.md section 1.6, L44).
5. KNOWN DEFECT (provisional) only when all four conditions (a) to (d) of the A01 rule (section 1.6, L45-L50) hold;
   state each condition. A case reachable only through an option, protocol or configuration that the committed wiring
   does not select and no documented option sets fails (c) (precedent: A01 C7c); a requirement that the code simply
   does not implement fails (a) (precedent: A01 C10e). If a condition fails, use FACT and INTERPRETATION and say which
   condition failed.
6. Threads: name the thread on which each path runs, from its caller chain (the main thread at start-up and shutdown;
   the order monitor's poll thread for the fill path; the reconciler's poll thread; the live-feed consumer thread for
   tick callbacks; each manager's own thread; executors). The event bus calls synchronous subscribers on the
   publisher's thread (EV L321-L336).
7. Exceptions: follow every escaping exception to the handler that finally catches it and record what is lost on the
   way. Check which classes each handler catches (for example the rate limiter's BrokerRateLimitError, a BrokerError,
   and RateLimitAbortedError, a TradingSystemError and not a BrokerError: broker/rate_limiter.py L177-L246;
   core/exceptions.py L243, L284).
8. Line references and names: cite the line of the test, call or statement itself, not the comment above it; a range
   starts at the decorator, if any, and ends at the last line of the body. Give a file's full path, or one of the
   abbreviations above, at every mention, and keep a path on one line. Check every cross-reference before saving it.
9. Paper mode: a paper-only behaviour is out of scope (Document 08, section 2): name it where met in one line and do
   not trace it. A part statement or check line about paper mode is not carried into P7.
10. Re-establishment: prove every fact you write from the code with your own file:line. Cite the part statement that
   led you there as "map: P4-S120" (or "map: P5-S007 as corrected by the P5 check", or "map: P5-M04"). Do not copy a
   part's statement: a P7 statement states the cross-part fact and cites the part statements it rests on.
11. Owners: the owner of any file outside A11's scope comes from the approved Master System Investigation Index (its
   topic "Paths" lines and Appendix A; you may read the whole index for this), cited with the index line. Where the
   index names no owner, say so with evidence.
12. Reachability: every cross-path interaction states whether each path is reached at the committed configuration
   (proved again from the code and the committed configuration, the parts' section 1 findings as the map). Production
   values and runtime occurrence stay UNKNOWN / NOT ESTABLISHED.
13. Tables: the A4 transitions, H29, H30 and H33 may be tables. A table is one numbered statement; every row carries
   its own label and file:line.

## Output
/home/user/a11_fieldwork/P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md, with numbered statements P7-S001, P7-S002 ..., each
labelled and with file:line evidence. Sections:
1 the inputs used (the six checks' verdicts applied; what was proved again) and reachability of every A11 component at
  the committed configuration, in one table;
2 states and transitions (A3, A4): trades, orders, gtt_state, flags and in-memory maps;
3 races, duplicate actions and sequencing between the paths (D16, E18);
4 idempotency across paths (E20);
5 the consolidated handoff to A12 (G27);
6 sources of truth and divergent updates (G28);
7 the configuration table (H29), with L1-012's floors and fallbacks and L1-013's fraction or percentage use;
8 locks, threads, callbacks, schedulers and event ordering (H30);
9 restart, recovery, start-up and shutdown order across parts (H31; FH-37 cited only), with L1-002 and L1-003;
10 errors: escaping exceptions and their final handlers (H32);
11 precision, tick sources, quote keys and invalid or non-finite values (C11), with L1-054, L1-067 and L1-085;
12 the boundary map (H33), owners from the index;
13 inherited items, M1 records and M2 pointers (ID -> statements);
14 what static evidence cannot establish (H34) and points for the AUDIT (no ISSUE or MATCH classification);
15 the cross-part scope questions and open points (facts only; no decision), and any new scope question.
Save, log and back up after every section and sub-section, after at most 25 new statements, and at least every 15
minutes.
