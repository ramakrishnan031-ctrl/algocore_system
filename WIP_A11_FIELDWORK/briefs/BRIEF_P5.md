# A11 PART P5 — CNC GTT PROTECTION (writer brief; read briefs/BRIEF_COMMON.md first)

Plan Revision 1, section D, part P5: about 1,060 lines (two A11 index files; FH-08's DELIVERY branch and FH-34 in
A10-owned files, which stay A10's). Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE
orders/full_entry_engine.py; LIM orders/order_protocol_limit.py; CG orders/cnc_gtt.py; CGM orders/cnc_gtt_monitor.py;
ORC orders/order_reconciler.py; ZA broker/zerodha_adapter.py; SS core/state_store.py; SYS config/system_config.yaml.
Line ranges are at the baseline; confirm each one before relying on it.

## Ledger (overrides BRIEF_COMMON section 2)
Read inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt wherever BRIEF_COMMON names the Revision 1 file.
Revisions 1 and 2 are superseded (kept in inputs/superseded/; do not use them). Copy each item's fields from Revision 3
and cite ledger items by their IDs (L1-nnn, L2-nn, FH-nn, R-nn), never by ledger line numbers. Revision 2 corrected row
FH-08's DELIVERY range to FEE:151-177 (comment FEE:146-150); the plan's older "L150 to L175" is superseded.

## Scope
1. CG (262 lines; plan annex 1): the dataclass CncGttResult L36-L44 (decorator L36; the annex gives L37) and the
   class CncGttPlacer L47-L262 with its 9 methods: __init__ L58-L85, gtt_for L87-L89, forget L91-L96, place_for_fill
   L98-L164, hydrate_from_store L166-L187, _persist_state L190-L227, _safe_tick L229-L234, _fresh_ltp L236-L248,
   _validate_trigger_distance L250-L262. Record: the construction (main.py L3027-L3036, every argument as main.py
   passes it, `delivery_enabled` included) and the boot hydration (main.py L3039); what place_for_fill computes (the
   trigger and limit prices and their rounding: A09's formulas at their call sites only: call, inputs, returned value,
   use), the decision between placing and modifying a GTT, the distance validation, the broker calls (A04's place_gtt
   and modify_gtt: the call, the arguments, and the return or exception contract relied on), the result handed back,
   the hot cache and the durable gtt_state writes (A03's store methods: the call, its order and predicate), the lock,
   and every exception path, including what reaches FEE's caller.
2. CGM (753 lines): the class CncGttMonitor L54-L753 with its 23 methods: __init__ L58-L105, reconcile L108-L156,
   adopt_orphan_gtts L159-L253, _reconstruct_from_broker_gtt L255-L282 (decorator L255; the annex gives L256),
   _delivery_open_trades_by_symbol L284-L302, _warn_adopt_once L304-L311, _orphan_sweep_and_cap L314-L358,
   _announce_paper_carry_blind_spot L362-L432, _gather L434-L483, _handle_row L486-L541, _finalize_gtt_exit
   L544-L613, _reprotect L615-L621, _recreate L623-L650, _qty_mismatch L652-L666, _queue_preopen L668-L673,
   _drain_preopen L675-L689, _resolve_exit_price L692-L712, _safe_delete_gtt L714-L718, _soft_kill L720-L728,
   _forensic_log L730-L734, _forensic_log_gtt L736-L740, _alert L742-L750, _now L752-L753.
   Record: the construction (main.py L3109-L3121) and its callers, which are A12's reconciler (ORC L435-L439 in
   start, L669-L689 _maybe_run_cnc_monitor, L691-L707 _run_gtt_adoption_prepass; cite the calls and their exception
   handling; the reconciler's own logic stays A12's); each reconcile pass: what it gathers from the broker and the store
   (A04's get_gtts, get_holdings, get_positions, get_trades, get_quote and A03's store methods, at their call sites
   only), how a gtt_state row is matched with the broker's GTT and the held quantity, and every outcome (what each
   broker GTT status leads to, the statuses the code names and any other value it may receive, a GTT absent at the
   broker, rows already flagged for review, a quantity mismatch, the pre-open queue, recreate, adoption of an orphan
   GTT, the orphan sweep and cap); the GTT exit finalization (the trade close, its exit
   price, the financials and charges as consumed (A04's cost calculator: call site only), the capital release (A09's
   release_used: call site only), the PositionClosed publication, the store writes and their order); the soft kill
   (A13's kill switch: the call and its consequence only), the alerts (A14's notifier: the call only) and forensic
   logs; and every exception path.
   _announce_paper_carry_blind_spot is read only as far as needed to establish Live behaviour (Document 08, section 2).
3. FH-08's DELIVERY branch (FEE L146-L177; P1 recorded the branch's test and hand-back, P1-S060, as checked): what
   place_for_fill receives and returns there, and what an exception from it does at FEE's callers. place_deferred_exits
   is called at OP L2897 (the fill path), OP L3191 (the CO_PLUS_TGT path) and OP L3575 (the exit retry); confirm by
   git grep that there is no other caller. For each caller, record what it does with a result whose `is_gtt` is
   true.
4. FH-34, OP _finalize_cnc_gtt L2530-L2552, at its calls OP L2952 and OP L3653: what it logs and writes (OM
   record_exits_verification, FH-16, as consumed), what it does not do (no day-leg rows, no fill-map entries, per its
   docstring), and what this means for the later exit-leg, retry and close paths of P1, P2 and P4 (pointers only).
5. Selection and reachability (F22, B6, B8 for the DELIVERY route): the exact decision source that sends a trade to
   the GTT route rather than the day legs: where `intent` comes from, the effective configuration (`delivery_enabled`,
   `force_intraday_only`, the strategies' trade type or product settings, and any adapter-side delivery lock, at their
   readers), and whether any committed strategy or signal path produces a DELIVERY entry. Say plainly, with evidence,
   whether the GTT route is reachable at the committed configuration, and keep the study of its logic in that light
   (what the code would do, labelled as such). Production values are UNKNOWN / NOT ESTABLISHED.
6. Reconciliation within A11's boundary (F23, F24): how GTT identifiers, broker status, local rows, quantity, trigger
   and limit prices and the position state are compared; what A11 code decides and what it leaves to A04 (the broker
   calls and payload parsing) or A12 (the reconciler's scheduling and its own checks, including its exclusion of
   delivery trades, ORC L861-L883 and L975: pointers only).
7. The A19 boundary (F25): scripts/t2_cnc_gtt_realtest.py is a test script, not production behaviour. Record only
   which A11 functions it constructs or calls (git grep), and nothing of its own logic. Ledger item L1-032 (A03 U-28)
   asks a question about it: answer only what A11's side can establish, and leave the rest UNKNOWN with its owner.
8. Tracking and restart (A3, H31, P5 side): the hot cache, the gtt_state table and the pre-open queue that associate a
   trade with its GTT; how they are rebuilt after a restart (hydrate_from_store, the reconcile at reconciler start);
   P7 consolidates H31 across parts.
9. Guards (F24, H30): what stops two paths acting on the same trade's GTT (the placer's lock, the monitor's own state,
   status predicates in its writes); the guards present and absent, from the code only. P7 consolidates the races.
10. Questions for this code: F21 to F25, B6 and B8 for the DELIVERY route, A3 (GTT tracking); C11 and H29 to H34.

## Leads from the checked parts P1 to P4 (prove every fact again from the code)
- P1: the DELIVERY branch's test and hand-back, P1-S060 (as checked); OP's routing of `is_gtt` to _finalize_cnc_gtt,
  P1-S038; the verification row it writes, P1-S102; the `delivery_enabled` row of P1's configuration table, P1-S115
  and the table beside it (P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md; the checker's verdicts in
  P1/A11_P1_CHECK.md apply).
- P2: the exit retry's call of _finalize_cnc_gtt (P2-S109, OP L3650-L3654); the P2 checker's MISSED item P2-M02 (the
  TGT-only route, FEE L213-L236, has no DELIVERY test; P2/A11_P2_CHECK.md); scope question SQ-1 (the TGT retry of a CO
  or CNC trade); P2's added side of L1-084 and R-49, which P5 answers first.
- P3: L1-040's CNC GTT monitor side and L1-025's GTT setters are P5's (P3's pointers, draft section 12).
- P4: delivery exits and the CNC GTT path (CGM L296-L300, L584), the first answers of L1-052, L1-089 and R-41, and
  the added side of R-10 (P4-S095, P4-S184; P4/A11_P4_CHECK.md applies).
- Two statements of the checked drafts carry reviewer corrections that are applied at assembly, P3-S033 and P4-S145:
  do not rely on their wording.

## Inherited items (ledger Revision 3; answer each item's "A11 receiving-side question")
- Primary (20): L1-016 A03 H-05; L1-022 A03 Q-06; L1-023 A03 Q-07; L1-024 A03 Q-08; L1-025 A03 Q-09 [P5, P6, P3];
  L1-032 A03 U-28; L1-034 A04 OA-17; L1-036 A04 OA-24; L1-037 A04 OA-25; L1-039 A04 RD-08; L1-041 A04 RD-16; L1-042
  A04 RD-22; L1-046 A04 CS-12; L1-050 A04 PR-01; L1-051 A04 PR-13; L1-052 A04 CG-06 [P5, P4]; L1-055 A04 CG-15;
  L1-084 A09 PD-05 [P5, P2]; L1-088 A09 PD-29; L1-089 A09 FL-09 [P5, P4].
- P5's added side only (another part answers first): L1-040 A04 RD-12 [P3, P5].
- M1 records (ledger section 7), P5 first: R-19 A02 K-42; R-27 A03 H-47; R-31 A03 Q-33; R-32 A03 Q-34; R-33 A03
  Q-35; R-37 A04 RD-29; R-41 A04 CG-23 (P4 adds); R-49 A09 PD-19 (P1 and P2 cite the carve-out calls); R-50 A09 XC-10.
  P5's added side only: R-10 A04 RD-05 (P4 first).
- M2 pointer (plan annex 3): A04 CL-10 (main.py L3034 passes the adapter's private _resolve_tick to the placer): list
  it with a pointer to your statements; no extra fieldwork.

## Rules confirmed in Rounds 1 to 4 (apply them to every statement)
1. Absence claims ("no code reads, calls or writes X"): search every form before writing one: attribute access;
   getattr, hasattr or setattr with the name as a string; dictionary reads of configuration (.get("key"), ["key"]) in
   all non-test files, ops_dashboard/, scripts/ and reports/ included; keyword arguments at constructions; SQL text.
   State the scope of the search in the statement.
2. Exclusive claims ("only", "the one", "every", "never"): list every writer, caller or path that the claim covers,
   including event-driven ones (an OrderStatusChanged or PositionClosed subscriber writes too), before writing it.
3. Conditional actions: when a value is computed and then sent, written or published, name every guard between the
   computation and the call (comparisons with stored state, rounding re-checks, locks, rate limiters, early returns);
   do not write "it is sent" when a guard can stop it.
4. Labels: what the code text shows (a call, a signature, a raise statement, the except clauses on a path, a literal,
   a wiring argument) is FACT; a consequence that rests only on Python, standard-library or SQLite semantics (a call
   that cannot bind its arguments raising TypeError, float(None), a comparison with None or NaN, naive against aware
   datetimes, binary-float arithmetic and int() truncation, Decimal behaviour) is INTERPRETATION
   (A01_AUDIT_2026-11-05.md section 1.6, L44).
5. KNOWN DEFECT (provisional) only when all four conditions (a) to (d) of the A01 rule (section 1.6, L45-L50) hold;
   state each condition. A case reachable only through an option, protocol or configuration that the committed wiring
   does not select and no documented option sets fails (c) (precedent: A01 C7c); a requirement that the code simply
   does not implement fails (a). If a condition fails, use FACT and INTERPRETATION and say which condition failed.
6. Threads: name the thread on which each path runs, from its caller chain (the main thread at start-up; the
   reconciler's poll thread; the order monitor's poll thread for the fill path; executors).
7. Exceptions: follow every escaping exception to the handler that finally catches it (for example the reconciler's
   catches at ORC L438 and L688, OP's except around FEE's call, or EventBus.publish's collect-and-raise,
   core/events.py L325-L345) and record what is lost on the way. Check which classes each handler catches: the rate
   limiter's acquire, outside the adapter's try, raises BrokerRateLimitError (a BrokerError) on capacity or timeout
   and, once the shutdown event is set, RateLimitAbortedError (a TradingSystemError, not a BrokerError)
   (broker/rate_limiter.py L177-L246; core/exceptions.py L243, L284).
8. Line references and names: cite the line of the test, call or statement itself, not the comment above it; a range
   starts at the decorator, if any, and ends at the last line of the body. Give a file's full path, or one of the
   abbreviations above, at every mention, and keep a path on one line. Check every cross-reference to another
   statement before saving it.
9. Paper mode: a paper-only behaviour is out of scope (Document 08, section 2): name it where met in one line and do
   not trace it.

## Output
/home/user/a11_fieldwork/P5/A11_P5_CNC_GTT_PROTECTION_DRAFT.md, with numbered statements P5-S001, P5-S002 ..., each
labelled and with file:line evidence. Sections:
1 construction, wiring and reachability of the placer and the monitor at the committed configuration; the selection
  of the GTT route (F22, B6, B8);
2 the placer: prices, place or modify, validation, broker calls, result, cache and durable state;
3 the hand-back to A10's code: FH-08's DELIVERY branch and FH-34 at their callers;
4 the monitor: each reconcile pass, gathering, matching and every outcome (F21, F23, F24);
5 the GTT exit finalization: close, price, financials, capital release, publication, writes;
6 recreate, re-protect, pre-open queue, adoption of orphan GTTs, the orphan sweep and cap, soft kill and alerts;
7 guards and status writes in this code (from-state predicates; A4 input);
8 tracking and restart (A3, H31, P5 side);
9 the configuration keys read (H29: key, reader file:line, code default or fallback, committed value where quoted,
  production value UNKNOWN / NOT ESTABLISHED);
10 locks, threads, callbacks and errors for this code (H30, H32), and precision and invalid values (C11);
11 the A19 boundary (F25);
12 inherited items, M1 records and the M2 pointer (ID -> statements);
13 UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification);
14 boundary pointers met (A01 to A10, A12 to A14, A19; and P1 to P4, P6, P7 inside A11) and scope questions.
Save, log and back up after every section and sub-section, and at least every 15 minutes.
