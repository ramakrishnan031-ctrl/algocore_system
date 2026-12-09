OPEN = "(OPEN POINT — for Claude"
CONF = "(CONFLICT — reported to Claude"
D49 = "the code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance; the owner row and record are unchanged (added at check: AX check A.2, D-49 note)"

OPS = [
# ---------------- D-17 clean-up of AX.1 ----------------
("sub", "- **Scope (audit part plan Revision 3, section 2; BRIEF_AUDIT_AX):**", "- **Scope (the AUDIT part plan, Revision 3, section 2):**"),
("sub", "the 32 manifest rows with part = AX (`AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv`):", "the 32 rows of the allocation manifest allocated to part AX (a working input, not kept: D-17):"),
("sub", "The other three AX pointer items are A03 Q-06, A05 LF-13 and A05 LF-17. Open point for Claude (AX.7).",
 "The other three AX pointer items are A03 Q-06, A05 LF-13 and A05 LF-17. The allocation stands as the manifest gives it (ten D-49 items in part AX, A04 CG-02 in part AL), as Claude corrected the plan's inexact parenthesis during the work (section 1.5)."),
("sub", "- **Read (read only):** BRIEF_COMMON, BRIEF_AUDIT_COMMON, BRIEF_AUDIT_AX; the audit part plan Revision 3;",
 "- **Read (read only):** the AUDIT part plan, Revision 3 (a working input, not kept: D-17);"),
("sub", "the STUDY (`ASSEMBLY/A10_STUDY_2026-12-09.md`, sections 1, 2 and 6 to 12);", "the STUDY (`A10_STUDY_2026-12-09.md`, sections 1, 2 and 6 to 12);"),
("sub", "Round 1 drafts AE and AS and their checks were read only to avoid double counting; nothing in them is re-audited here.",
 "Parts AE and AS and their checks were read only to avoid double counting; nothing in them is re-audited here."),
("sub", "Document 04, sections 5.1 to 5.4 and Document 08, section 6, as BRIEF_AUDIT_COMMON sets out:",
 "Document 04, sections 5.1 to 5.4 and Document 08, section 6, as the AUDIT part plan, Revision 3, sets out:"),
("sub", "Wording-only differences that change no meaning are not findings (Rama's instruction, carried by the lead);",
 "Wording-only differences that change no meaning are not findings (an instruction attributed to Rama " + OPEN + ": its source is not found in the project records read at `2a43913`));"),
("sub", "(AE check's AE-M01; not used here)", "(AE-36, added at check: AE-M01; not used here)"),

# ---------------- AX.2.1 ----------------
("sub", "counted by AE-12 (Round 1), not counted here.", "counted by AE-12 (part AE), not counted here."),
("sub", "the registration that ignores the switch by part AL under A10-AP-34 (BRIEF_AUDIT_AL: \"count only the registration under A10-AP-34 here\"; A02 K-28 is allocated to AL) and the alert text by AS-11 (iii);",
 "the registration that ignores the switch by part AL under A10-AP-34 (A10-AP-34 and A02 K-28 are allocated to part AL: AL-06 (ii), kept at the AL check) and the alert text by AS-11 (iii);"),
("corr", "the pipeline's content is superseded and recorded by AE-05 (the pre-check) and AS-06, AS-07 (the orders row before the adapter call)",
 "OP5's step 1 (pre-check) is AE-05's intent source (ISSUE there); steps 3 to 7 (the orders row before the call) are AS-06's and AS-07's earlier-design source",
 "AX check A.1, AX-06: one cross-reference"),

# ---------------- AX.2.3 D-49 rows ----------------
("sub", "below P5-S001; Owner text (A04 AUDIT L3143) unchanged; D-49 explanation applies |",
 "below P5-S001; Owner text (A04 AUDIT L3143) unchanged; D-49 explanation applies. Owner text verbatim (`A04_AUDIT_2026-11-13.md` L3143): \"A13 (the kill switch's builder) and A10, A11, A12 for their builders' tick sources (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36).\"; handoff point P5-S001; " + D49 + " |"),
("corr", "counted with the absent validation by AE-05;",
 "a context fact (\"duplicate-symbol refusal is A09's risk engine\", evidence file 5 row 59), not an A10 result: P1-S049 lists no position or product check and AE-05 counts none;",
 "AX check A.2, A04 PR-10"),
("sub", "MIS and CNC rows is AX-03 point 4 (U-22) |",
 "MIS and CNC rows is AX-03 point 4 (U-22). Owner text verbatim (`A04_AUDIT_2026-11-13.md` L4483): \"A04 (the helper's symbol-net contract); A13 (the kill switch's flatten and retry decisions; boundary); A10 (the emergency exit; boundary).\"; handoff point P5-S001; " + D49 + " |"),
("sub", "no call on the entry route (OP L871-L1763) |",
 "no call on the entry route (OP L871-L1763); the A10-file position helper is `determine_close_direction` (import OP L224, call OP L3886), inside `_emergency_market_exit`. Owner text verbatim (`A04_AUDIT_2026-11-13.md` L4497): \"A04 (the helpers; the adapter's unlogged failure classes are parts RD and RL); A13 and A10 (the callers' logs; boundary).\"; handoff point P5-S001; " + D49 + " |"),
("sub", "the cost call without a direction is in `_handle_exit_fill` (OP L2347-L2352), reached from P5-S006; no cost call on the entry route |",
 "the cost call without a direction is in `_handle_exit_fill` (OP L2347-L2352), reached from P5-S006; no cost call on the entry route. Owner text verbatim (`A04_AUDIT_2026-11-13.md` L4794): \"A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades without a direction).\"; handoff point P5-S006; " + D49 + " |"),
("sub", "the protocol selection itself is AS-01 (A10-AP-03) |",
 "the protocol selection itself is AS-01 (A10-AP-03). Owner text verbatim (`A04_AUDIT_2026-11-13.md` L4808): \"A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts.\"; handoff point P5-S006; " + D49 + " |"),
("sub", "the costing branch is in the exit path (P5-S006); none on the entry route |",
 "the costing branch is in the exit path (P5-S006); none on the entry route. Owner text verbatim (`A04_AUDIT_2026-11-13.md` L4822): \"A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers).\"; handoff point P5-S006; " + D49 + " |"),
("sub", "exit-retry machinery below P5-S001; Owner text (A05 AUDIT L1910) unchanged |",
 "exit-retry machinery below P5-S001; Owner text (A05 AUDIT L1910) unchanged; callback registered at OP L3408. Owner text verbatim (`A05_AUDIT_2026-11-15.md` L1910): \"A10 (the consumer's code and its classification); A05 (the cache's contract, which the record finds kept).\"; handoff point P5-S001; " + D49 + " |"),
("sub", "is `_emergency_market_exit` (OP L3905), below P5-S001; no entry-route caller |",
 "is `_emergency_market_exit` (OP L3905), below P5-S001; no entry-route caller. Owner text verbatim (`A09_AUDIT_2026-12-06.md` L971): \"A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface).\"; handoff point P5-S001; " + D49 + " |"),
("sub", "the 0.0 default and the exit quantity are in `_handle_exit_fill` (OP L2323), reached from P5-S006 |",
 "the 0.0 default and the exit quantity are in `_handle_exit_fill` (OP L2323; the exit quantity OP L2341), reached from P5-S006. Owner text verbatim (`A09_AUDIT_2026-12-06.md` L2423): \"A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (the invariant's treatment of non-finite values).\"; handoff point P5-S006; " + D49 + " |"),
("sub", "`release_used` is called from the exit path (`_handle_exit_fill`), reached from P5-S006; no entry-route call |",
 "`release_used` is called from the exit path (`_handle_exit_fill`, OP L2449), reached from P5-S006; no entry-route call. Owner text: A09 FL-27 (`A09_AUDIT_2026-12-06.md` L2625) is a MATCH row, \"owner A09\"; its A10 link is the A09 RECONCILED TOPIC RECORD's A10 handoff list (and A04 CG-07's \"A10 (the normal path's branch)\"), as evidence file 5 row 135 records; handoff point P5-S006; " + D49 + " |"),

# ---------------- AX.2.4 ----------------
("sub", "and OPEN QUESTION in part (its design details), except where noted. The last column",
 "and OPEN QUESTION in part (its design details), except where noted; A09-39, A09-44 and A09-65 are also exceptions, their summary rows reading \"Treatment: OPEN QUESTION (T3); new-system input: AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details)\" (register L4888, L4893, L4914) (added at check: AX check A.3). The last column"),
("sub", "| A09-39 (L4888) | Evidence L5494 |", "| A09-39 (L4888) | Evidence L5494; status: Treatment OPEN QUESTION (T3), new-system input AGREED in part and OPEN QUESTION in part (added at check: AX check A.3) |"),
("sub", "| A09-44 (L4893) | Resolution L5575 |", "| A09-44 (L4893) | Resolution L5575; status: Treatment OPEN QUESTION (T3), new-system input AGREED in part and OPEN QUESTION in part (added at check: AX check A.3) |"),
("sub", "| A09-65 (L4914) | Evidence L5884 |", "| A09-65 (L4914) | Evidence L5884; status: Treatment OPEN QUESTION (T3), new-system input AGREED in part and OPEN QUESTION in part (added at check: AX check A.3) |"),

# ---------------- AX-01 ----------------
("corr", "(no date in the file; it applies G7,",
 "(2026-04-17, as the approved A04 AUDIT's OA records date it, A04 AUDIT L3059, L3861; it applies G7,",
 "AX check A.1, AX-01 correction 3"),
("corr", "(5) Restart: A09's capital comments `capital/fund_manager.py` L1044-L1050 and L2238-L2241: \"rehydrate_from_open_trades replays only OPEN/PARTIAL trades, so a crashed PENDING/UNKNOWN_IN_FLIGHT entry's reservation is NOT in memory at startup — it must be reconstructed from the durable fm_ledger RESERVE row\", for \"the reconciler's tag-correlation pass\"; no source states that the queue itself survives a restart.",
 "(5) Restart: A09's capital comments `capital/fund_manager.py` L1042-L1050 and L2238-L2241: \"rehydrate_from_open_trades replays only OPEN/PARTIAL trades, so a crashed PENDING/UNKNOWN_IN_FLIGHT entry's reservation is NOT in memory at startup — it must be reconstructed from the durable fm_ledger RESERVE row\", for \"the reconciler's tag-correlation pass\", and the A2 design L66 (\"`main.py:2712` runs a synchronous `reconcile_once()` at startup ... Each cycle runs `_reconcile` → `_recover_in_flight_entries` ... — startup AND mid-session\") and L107 (\"stays `UNKNOWN_IN_FLIGHT` unprotected until restart\") (02-Jul-2026), which expect the start-up reconcile's prepass to resolve a timed-out entry; no source states that the queue itself survives a restart. (6) Added at check (AX check C, items 1 and 2): `docs/design/a1_e1_orphan_fix_design_02jul2026.md` (02-Jul-2026) L82 (\"The reconciler's recovery processes both sources ...: (a) `order_placer.get_timeout_recovery_trades()` (UNKNOWN_IN_FLIGHT) and (b) `state_store.get_orphaned_pending_trades()` (crash PENDING-no-rows)\") and L99 (\"Wire the recovery prepass into the startup + 15-min reconcile\"): intent for part (iv), the queue being the timeout feed; for part (v) it gives a timed-out trade after a restart no feed (silent), while the capital comments and the A2 design L66, L107 expect a restart to recover it; and `docs/audit/integrity_audit_2026.md` IA-P5-04 (L1738-L1756; summary L1588-L1590; 2026-08-01 as A04 dates it; a legacy description, not intent): \"UNKNOWN_IN_FLIGHT (place-timeout) recovery is not restart-durable: the recovery queue is in-memory only ..., the crash feed selects `status='PENDING'` only ..., and CHECK2's in-flight dispatch lists `(\"PENDING_FILL\",\"PENDING\")` only ... so a restart between the timeout and its resolution strands the trade in a state no feed re-produces\", with the root cause \"FIX-068 pre-dates the A-1/E-1 unification; the crash feed was never widened\"; its counts (\"0 ever\") are runtime claims, UNKNOWN / NOT ESTABLISHED; it treats the mid-session recovery as running, which the committed wiring contradicts; it does not accept the loss, so (d) still holds.",
 "AX check A.1, AX-01 correction 1"),
("sub", "replaces the exception docstring's G7 instruction for this case: MATCH with a recorded conflict;",
 "replaces the exception docstring's G7 instruction for this case: MATCH with a recorded conflict, on a dated comparison (2026-07-02 against 2026-04-17; added at check: AX check A.1, AX-01 correction 3);"),
("sub", "a stale text recorded with the conflict and not counted separately;",
 "a stale text recorded with the conflict and not counted separately " + CONF + ": AE-02 part (iv) records the same MATCH with a recorded conflict, OP-LM2 against the timeout route; no count changes) " + OPEN + ": the AX check, its section E open point 1, proposes keeping it here and having AE-02 (iv) cite this record);"),
("corr", "(d) holds for the queue's stated purpose: no intent source found accepts that the queue is never read or is lost at a restart (the A2 design's \"until restart\" concerns a dead thread and names no restart path).",
 "(d) holds for the queue's stated purpose: no intent source found accepts that the queue is never read or is lost at a restart; the A2 design (L66, L107) expects the reverse.",
 "AX check A.1, AX-01 correction 1: the draft's parenthesis NOT SUPPORTED as written"),
("sub", "The four conditions as A10 sees them are handed to A01 and A12 (AX.5); the KNOWN DEFECT reading, if any, belongs to the owner of the failing read.",
 "The four conditions as A10 sees them are handed to A01 and A12 (AX.5); the KNOWN DEFECT reading, if any, belongs to the owner of the failing read. " + OPEN + ": AX-01's KNOWN DEFECT basis under the A09 reading of (b). The check confirms the outcome (not given; (b) fails on A10's side) and corrects its ground: the A10 AUDIT applies the rule as the approved A09 AUDIT section 1.6 does, with the single reading of (b), \"(b) fails only for unwired mechanisms, mechanisms that work as their sources intend, or outcomes that are not certain\", and the VO-04 test; under it (b) fails here on two valid grounds: A10's route works as FIX-068 and the A2 design state (mark UNKNOWN_IN_FLIGHT, keep the reservation, queue, re-raise; those sources do not conflict on what A10 does), and the queue's reader is an unwired mechanism on the committed wiring (`main.py` L3124-L3139; OR L844-L845); \"A10's write succeeds by language semantics\" alone does not by itself fail (b), and \"what fails for certain is the read\" is not accurate: the read is never made (unwired); part (v): \"(c) fails (latent: needs a placer-passing wiring)\", on the A09 AUDIT's clarified condition (c) (RE-08 parts (2) and (3)); the closing words to read \"the conditions are handed to A01 and A12 as facts (AX.5); A04 CS-08 unchanged\"; this is the re-examination A04 CS-08 asks of A10 (AX check A.1, AX-01 correction 2; section E open point 2))."),
("sub", "A04 CS-08 (allocated to part AL: the same wiring fact; to be counted once at assembly, AX.7);",
 "A04 CS-08 (allocated to part AL and disposed there by a pointer to this record's part (iv): the same wiring fact, counted once, here); CS-08's second half: A12's fallback read of A10's private `_fill_map` and `_fill_map_lock` (OR L3447-L3465; P5-S016, P3-M04), unreached on the same wiring; no separate A10 result (added at check: AX-M01);"),
("sub", "A10-AP-27 (part AL: post-restart entry events, distinct).", "A10-AP-27 (part AL, AL-01: post-restart entry events, distinct)."),

# ---------------- AX-02 ----------------
("sub", "- **Evidence:** P3-S007, P3-S043, P3-S045, P3-S115; P5-S028, P5-S031, P5-S033, P5-S039 to P5-S041, P5-S083; the lines above.",
 "- **Evidence:** P3-S007, P3-S043, P3-S045, P3-S115; P5-S028, P5-S031, P5-S033, P5-S039 to P5-S041, P5-S083; the lines above; P3-S068 and P3-S112 (added at check: AX check A.1, AX-02: the shutdown cancel route R1, `cancel_all_entry_orders` MON L530-L566, called from `main.py` `_shutdown()` L1768 before `order_monitor.stop()` L1775, publishes `OrderStatusChanged` through `_safe_transition`, MON L564 → L1334, on the shutdown thread while the poll thread may still publish; that publication follows a successful terminal transition and the state machine's transitions are lock-guarded, `broker/order_state_machine.py` L29 OSM5, L192, so R1's event and an `OrderFilled` for the same id exclude each other and R1 does not open the get-then-pop window; (c) stays not established for any other route, A04's)."),
("sub", "part AL for the handlers' other lifecycle questions (A10-AP-29, AP-33, AP-35, AP-36; A04 MO-26 is allocated to AL); A01 M-08 (AL; synchronous delivery and `EventDispatchError`).",
 "part AL for the handlers' other lifecycle questions (A10-AP-29, AL-15; AP-33, AL-05; AP-35, AL-07; AP-36, AL-19; A04 MO-26 is allocated to AL, AL-18); A01 M-08 (AL-18; synchronous delivery and `EventDispatchError`)."),

# ---------------- AX-03 ----------------
("corr", "(6) A10-U-24: the live publishers of the three events are in the monitor (`broker/order_monitor.py` L1000, L1038, L1334; poll thread L503-L508); whether every live publication ran on the poll thread: UNKNOWN, A04's subject (P5-S033, P5-S077).",
 "(6) A10-U-24: the live publishers are in the monitor (`broker/order_monitor.py` L1000, L1038, L1334; poll thread L503-L508); one publication route is off the poll thread: R1's `OrderStatusChanged` at graceful shutdown (P3-S068); on which thread each live publication actually ran, and any interleaving: UNKNOWN / NOT ESTABLISHED, A04's subject (P5-S033, P5-S077, P3-S112).",
 "AX check A.1, AX-03: point (6)"),

# ---------------- MATCH rows ----------------
("sub", "The `smart_tgt.enabled` half of A10-AP-04 is held by part AL (A10-AP-34; A02 K-28) and AS-11 (iii);",
 "The `smart_tgt.enabled` half of A10-AP-04 is held by part AL (A10-AP-34; A02 K-28: AL-06 (ii)) and AS-11 (iii);"),
("sub", "`rr_ratio` (the internal target fallback for a `None` target, OP L934-L935, cited at AE-23; the fill-time fallback is part AL's carve-out subject)",
 "`rr_ratio` (the internal target fallback for a `None` target, OP L934-L935, cited at AE-23; the fill-time fallback is part AL's carve-out subject, AL-20)"),
("corr", "Recorded observation (not counted; no effect on the one construction site):",
 "Note (not counted; a fact about the legacy code, not a records observation; no effect on the one construction site):",
 "AX check A.1, AX-05: classification of the note"),
("sub", "`trading_hours.eod_entry_cutoff` (AE-16; the AE check's AE-M01 on its value),", "`trading_hours.eod_entry_cutoff` (AE-16; AE-36 on its value, added at check: AE-M01),"),
("corr", "OP5's pipeline content (pre-check; orders row before the adapter call) is superseded and recorded by AE-05 and AS-06, AS-07",
 "OP5's step 1 (pre-check) is AE-05's intent source (ISSUE there); steps 3 to 7 (the orders row before the call) are AS-06's and AS-07's earlier-design source",
 "AX check A.1, AX-06: one cross-reference"),
("sub", "the trade-status vocabulary (A10-AP-28, part AL) are not counted here;", "the trade-status vocabulary (A10-AP-28, part AL: AL-14) are not counted here;"),
("sub", "and the schema's `trailing_sl_*` fields are A10-AP-34's (part AL), not counted here.", "and the schema's `trailing_sl_*` fields are A10-AP-34's (part AL: AL-06 (i)), not counted here."),
("sub", "the synchronous protective work inside `publish()` (A10-AP-39, part AL); the `_ltp_callback_registered` flag (A11 pointer). Categories examined: flow and state (concurrency), consistency, weakness. Owner A10 |",
 "the synchronous protective work inside `publish()` (A10-AP-39, part AL: AL-18); the `_ltp_callback_registered` flag (A11 pointer). Categories examined: flow and state (concurrency), consistency, weakness. Owner A10 " + CONF + ": AL-11 (part AL) counts as a MATCH the same lock-guarded fill-map accesses, OP8, and the three synchronous subscriptions with OrderManager's handler first) |"),
("sub", "the PENDING_FILL / UNKNOWN_IN_FLIGHT trades no start-up query reads (A10-AP-27, part AL; the timeout part in AX-01);",
 "the PENDING_FILL / UNKNOWN_IN_FLIGHT trades no start-up query reads (A10-AP-27, part AL: AL-01; the timeout part in AX-01);"),

# ---------------- AX.5 ----------------
("sub", "the four KNOWN DEFECT conditions as A10 found them: (a) holds, (b) holds for the read on this wiring, (c) holds, (d) holds for the queue's stated purpose (A04 CS-08 unchanged) | AX-01 (iv) |",
 "the four KNOWN DEFECT conditions as A10 found them: (a) holds, (b) holds for the read on this wiring, (c) holds, (d) holds for the queue's stated purpose (A04 CS-08 unchanged) " + OPEN + ": the check's corrected text: \"the only `OrderReconciler` construction passes no `order_placer` (`main.py` L3124-L3139), so the placer's timeout queue (OP L1457-L1463) has no running reader; A10's test of the four conditions: (a) holds; (b) fails (A10's route works as its sources state; the reader is unwired on this wiring); (c) holds; (d) holds for the queue's stated purpose. A04 CS-08's own reading ('(b) holds', '(d) is not shown on the A04 side', A04 AUDIT L3123) stays as recorded\"; AX check A.1, AX-01 correction 2) | AX-01 (iv) |"),
("sub", "whether CHECK9 or another check acts on a filled timed-out entry on the committed wiring (the A2 design's §5 backstop) | AX-01 (iv), (v) |",
 "whether CHECK9 or another check acts on a filled timed-out entry on the committed wiring (the A2 design's §5 backstop); IA-P5-04 (`docs/audit/integrity_audit_2026.md` L1738-L1756) and the reader-side facts: CHECK2's in-flight tuple (OR L938-L940) omits UNKNOWN_IN_FLIGHT, while the reconciler's own `_RECOVERY_STATES` includes it (OR L214) (added at check: AX check A.4; C, item 2); CS-08's second half: A12's fallback read of A10's private `_fill_map` and `_fill_map_lock` (OR L3447-L3465; P5-S016, P3-M04), unreached on the same wiring; no separate A10 result (added at check: AX-M01) | AX-01 (iv), (v) |"),
("sub", "| Part AL (within A10) | A04 CS-08 (allocated to AL) and AX-01 (iv) hold the same wiring fact: count once; AX-01 holds A10's re-examination of the four conditions that CS-08 asks for; A10-AP-34 and A02 K-28 hold the `smart_tgt.enabled` registration (AX-04 counts nothing of it); A10-AP-27 holds the post-restart entry events; A10-AP-28 the OPEN status after a partial (P11b side in AX-06); A10-AP-39 the synchronous protective work |",
 "| Part AL (within A10) | A04 CS-08 (allocated to AL) and AX-01 (iv) hold the same wiring fact, counted once: AL disposes of CS-08 by a pointer to AX-01 (iv); AX-01 holds A10's re-examination of the four conditions that CS-08 asks for; A10-AP-34 and A02 K-28 hold the `smart_tgt.enabled` registration (AL-06 (ii); AX-04 counts nothing of it); A10-AP-27 holds the post-restart entry events (AL-01); A10-AP-28 the OPEN status after a partial (AL-14; P11b side in AX-06); A10-AP-39 the synchronous protective work (AL-18) |"),
("sub", "AE-02's and the A09 LR-22 inline note's \"part AS (A10-AP-24)\" should read part AX (as the AE check found) |",
 "AE-02's and the A09 LR-22 inline note's pointers to A10-AP-24 name part AX (AX-01), as corrected at the AE check (section 5) |"),

# ---------------- AX.6 ----------------
("sub", "- **KNOWN DEFECT (provisional) given: 0.** Considered and not given: AX-01 ((a), (c), (d) hold; (b) fails for A10's code: the failing read lies in A01's wiring and A12's gate and feeds; the conditions are handed to A01 and A12), AX-02 ((b) fails; (c) not established).",
 "- **KNOWN DEFECT (provisional) given: 0.** Considered and not given: AX-01 ((a), (c), (d) hold; (b) fails for A10's code: the failing read lies in A01's wiring and A12's gate and feeds; the conditions are handed to A01 and A12) " + OPEN + ": AX-01's (b) basis, which the check restates on the A09 AUDIT's single reading, with (c) failing for part (v)), AX-02 ((b) fails; (c) not established)."),
("sub", "part AL's A10-AP-34 and A02 K-28 (`smart_tgt.enabled` registration); AS-31 (the timeout trade status); A04 CS-08 (AL).",
 "part AL's A10-AP-34 and A02 K-28 (`smart_tgt.enabled` registration: AL-06 (ii)); AS-31 (the timeout trade status); A04 CS-08 (part AL, a pointer to AX-01 (iv))."),
("corr", "- **Records observations (not counted):** 1 (AX-05: constructor defaults differing from schema defaults without effect on the one construction site).",
 "- **Records observations (not counted):** 0 (AX-05's note on constructor defaults differing from schema defaults is a fact about the legacy code, not a records observation).",
 "AX check A.1, AX-05; A.4"),
("sub", "- **Draft questions for Rama:** 2 (AX.8; not asked).",
 "- **Draft questions for Rama:** 2 (AX.8; not asked).\n"
 "- **The check (summary):** 10 records checked, 6 CONFIRMED and 4 CORRECTED (AX-01: the A2 design's restart path, the KNOWN DEFECT basis and the docstring's date; AX-03: point (6); AX-05: the note's classification; AX-06: one cross-reference); none NOT SUPPORTED or OUT OF SCOPE as a record (one parenthesis inside AX-01 NOT SUPPORTED as written); 17 inline and pointer dispositions, 7 CONFIRMED and 10 CORRECTED (the ten D-49 rows: the owner text verbatim with its AUDIT line; PR-10's cross-reference); section 8.2.4 corrected (the status wording of A09-39, A09-44, A09-65); 32 of 32 items disposed once (script); one missed item, AX-M01 (CS-08's second half), carried in AX-01 and section 8.5 with no count. Results unchanged: ISSUE 2, UNKNOWN / NOT ESTABLISHED 1, MATCH 7; records observations 1 to 0."),

# ---------------- AX.7 ----------------
("corr", "The date of the `BrokerTimeoutError` docstring and of the FIX-068 and FIX-028 texts: the clone holds one commit, so `git log` cannot date lines; FIX-068 (2026-05-16) and FIX-028 (2026-05-14) are dated as the approved A04 AUDIT dates them (CS-08, MO-12); the A2 design and OP-LM2 carry their own dates.",
 "The dates of the FIX-068 and FIX-028 texts: the clone holds one commit, so `git log` cannot date lines; FIX-068 (2026-05-16) and FIX-028 (2026-05-14) are dated as the approved A04 AUDIT dates them (CS-08, MO-12), and the `BrokerTimeoutError` docstring (2026-04-17) likewise (A04 AUDIT L3059, L3861); the A2 design and OP-LM2 carry their own dates.",
 "AX check A.1, AX-01 correction 3"),
("span", "- **Open points for Claude:** (1) the lead's message counts the eleven D-49 items", "(with AE-12, AL's A10-AP-34 and AS-11 (iii) for the other halves).",
 "- **Cross-part arrangements and their outcomes:** (1) of the eleven D-49 items, ten are allocated to and disposed in part AX and A04 CG-02 in part AL; AX's 13 pointer items are those ten plus A03 Q-06, A05 LF-13 and A05 LF-17 (AX check B); (2) A04 CS-08 (part AL) and AX-01 (iv) hold the same wiring fact, counted once: AL disposes of CS-08 by a pointer to AX-01 (iv), and AX-01 holds A10's re-examination of the four conditions that CS-08 asks for; (3) `smart_tgt.enabled`: the registration is AL-06 (ii), kept at the AL check, and the alert text AS-11 (iii), so the chain AS-11 (iii) → AX-04 → AL-06 (ii) holds and AX-04 counts only `trigger_pct` and `step_pct`; (4) AX-06 (6)'s rejection of the STUDY's reading of module 21's \"(lock; ordered)\" as a lock statement (P5-S088) was confirmed at the check; (5) the A01 AUDIT section 1.6 rule for MATCH with a recorded conflict, applied by AX-06 (1) and AE-21, is stated once in section 1.6; (6) part AS's pointers resolve to A10-AP-24 → AX-01 and A10-AP-04 → AX-04 (with AE-12, AL-06 (ii) and AS-11 (iii) for the other halves)."),

# ---------------- AX.9 ----------------
("sub", "| 4 | `docs/design/a2_timeout_retry_design_02jul2026.md` §3, §5, test table rows 1, 3, 5 (02-Jul-2026) |",
 "| 4 | `docs/design/a2_timeout_retry_design_02jul2026.md` §3, §5, test table rows 1, 3, 5 (02-Jul-2026); L3, L34, L58, L66, L77, L98, L107, L130 (added at check: AX check A.1, AX-01 correction 1) |"),
("sub", "| 6 | `core/exceptions.py` L215-L218 |", "| 6 | `core/exceptions.py` L215-L218 (2026-04-17, as the A04 AUDIT dates it; added at check: AX check A.1, AX-01 correction 3) |"),
]
