# A11 AUDIT PART AU3 — SMART TARGET, BREAKEVEN AND SL BREACH (writer brief; read briefs/BRIEF_AUDIT_COMMON.md first)

Part AU3 audits what STUDY part P3 studied: STUDY section 5 and evidence file
evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md (123 statements: P3-S001 to P3-S118 and P3-M01 to
P3-M05), in orders/smart_tgt_manager.py, orders/breakeven_manager.py and orders/sl_breach_monitor.py, with their call
sites in A10-owned and A01-owned files (those files stay their owners'). Abbreviations: STM orders/smart_tgt_manager.py;
BEM orders/breakeven_manager.py; SBM orders/sl_breach_monitor.py; OP orders/order_placer.py; CO
orders/order_protocol_co.py. Line ranges below are leads at the baseline; confirm each before relying on it. Record
prefix: SB. Your allocation: inputs/allocation/AU3_ALLOCATION.txt.

## 1. Allocation (every line of your slice gets a disposition or an outcome)
- Points for the AUDIT: 29 (P3-AP01 to P3-AP29).
- Inherited items, primary: 33: L1-004 A01 C36a; L1-005 A01 C37; L1-009 A01 M-44; L1-010 A02 T-14; L1-015 A02 K-28;
  L1-026 A03 Q-12; L1-030 A03 R-34; L1-031 A03 U-06; L1-035 A04 OA-22; L1-040 A04 RD-12; L1-044 A04 CS-04; L1-047 A04
  RL-04; L1-053 A04 CG-11; L1-058 A05 CA-01; L1-059 A05 CA-05; L1-060 A05 CA-11; L1-062 A05 IN-03; L1-068 A05 XC-06;
  L1-083 A09 PD-02; L1-087 A09 PD-28; L1-094 A10 AL-06; M1 R-07 A03 R-14, R-13 A05 CA-14, R-15 A09 PD-04, R-24 A02 K-67,
  R-30 A03 Q-32, R-40 A04 CS-28, R-42 A04 CG-27, R-43 A05 CA-25, R-44 A07 XS-19, R-52 A10 AX-04, R-53 A10 AX-07; M2 A05
  HA-03 (list with a pointer to your records if your code touches its subject; no extra fieldwork, the D-42 (2) form).
  Where the manifest names other parts beside AU3 ("also:"), AU3 is the primary part: give the disposition; the
  other parts record their own sides.
- Added side only (manifest "also: AU3"; primary elsewhere): L1-025 A03 Q-09 (AU5), L1-091 A10 AS-01 (AU1), R-09 A04
  OA-16 (AU2): record your A11-side facts and records, marked "disposition in AU<k>".
- UNKNOWN items: A11-U-12 (the broker's behaviour on the smart-target trail) and A11-U-13 (BEM and SBM at run time):
  each stays UNKNOWN / NOT ESTABLISHED unless new admissible evidence exists (plan REV1 section 5.1); where the static
  code itself shows a defect, record it as a separate ISSUE with the runtime part kept UNKNOWN. Your part-level H34
  list is P3-S112 and P3-S115 to P3-S118 (section 2.2 of your draft).
- Functions of the nine A11 paths: 43 (E-001 to E-043): STM 22 (E-001 to E-022), BEM 11 (E-023 to E-033), SBM 10
  (E-034 to E-043).
- FH rows: FH-05 (P3 side: the SmartTgtManager registration in OP's entry-fill handler, OP L2201-2240, and the
  BreakevenManager registration, OP L2172-2199, as reachable or not); FH-38 (P3 side, cited only: CO L123-133, the SL
  that STM._modify_co_sl modifies; D-49, D-52 D1; its A10 facts are not re-audited).
- STUDY coverage: subsections 5.1 to 5.12; every statement of the evidence file read.
- STUDY section 19: no line in your slice. P7-S121 to P7-S125 (P3's scope questions) stay allocation notes (STUDY
  19.3), carried unchanged; P7-S129, P7-S130 and P7-S132 are not audited in AU3 (if a record of yours depends on one,
  mark it as section 4 says).

## 2. Code to audit (leads from the STUDY's P3 scope; confirm at 970aabf)
1. Construction, wiring and reachability: main.py's construction of STM with enabled=True whatever smart_tgt.enabled
   says, the reconnect chain, the hand-over to OrderPlacer, start (about L3976) and stop in _shutdown (call sites
   only; A01 owns main.py); that no non-test code constructs BEM or SBM and no dynamic route reaches them (state the
   search and its scope); how a trade enters STM (register_trade, start()'s recovery) and whether any committed entry
   path can register one (LIMIT_TRIPLE only on the committed wiring); the candle source and subscription.
2. STM, all 22 functions (L86-L896): state (_tracked), start()'s recovery from smart_tgt_state (status, CO order and
   direction not checked), _startup_ltp_check, register/unregister and their database writes (memory first, unwrapped
   INSERT/DELETE), stop's wait, disable, the EOD cleanup's delete of smart_tgt_state rows (pointer to its owner), the
   candle callback and _process_candle, _compute_target_sl (the stepped stop; the adverse-move case of binding
   correction BC-01 as applied in STUDY 5.2, P3-S033), the ratchet and tick rounding (_round_sl_to_tick), _modify_co_sl
   (the CO ENTRY row's order_id, trigger and symbol; variety; rate limiter; _is_terminal_order_error; success write,
   memory then database; _maybe_fire_critical), on_reconnect and _recompute_on_reconnect (up to 390 candles, the
   KiteTicker thread, a failure part-way), the asynchronous modify (_submit_modify, _drain_modify, _flush_inflight;
   coalescing; two workers on one trade), every database access and predicate, every alert, every exception path.
3. BEM, all 11 functions (L72-L419): registration and its only caller (OP's entry-fill side, FH-05) and whether its
   gate can be met; the trigger on the candle's high or low against the 60/80/40 percent defaults; no instrument
   filter; _advance_sl's lookup (LIMIT 1, no ORDER BY), modify with retries that sleep on the calling thread; nothing
   persisted (R-07).
4. SBM, all 10 functions (L42-L295): its tick price source and whether anything fills it; exposed trades and the breach
   test; the emergency LIMIT order, the MARKET branch and its reachability; _update_trade_exit's writes (trade left OPEN
   or PARTIAL with exit fields); de-duplication by an in-memory set that a restart empties.
5. Guards against pending, rejected, cancelled, partial or executing protection (STUDY 5.5, D15, D16) on every route
   above; tracking and restore (STUDY 5.6, P3 side).
6. Configuration (Q8 for your keys): the system.smart_tgt.* keys, the strategy fields and the literals with no key;
   definition, schema, loader, default, validation, read sites, overrides, hardcoded fallbacks, effective or not
   (smart_tgt.enabled does not gate STM; config/system_config.yaml comment about L643 as an intent source).
7. Threads, locks, callbacks, restart, errors and precision (STUDY 5.8, H30 to H32, C11), your part's share; AU7
   consolidates the races across parts.

## 3. Focused questions for AU3 (direction, FOCUSED AUDIT QUESTIONS; section 1.4 of your draft)
- Q3, all sub-questions: whether configuration keys and strategy-specific values are read and enforced at the call
  sites; whether the managers are constructed, subscribed, invoked and supplied with the expected trade data on every
  intended path; long/short arithmetic, sign, units, tick handling, price bounds and adverse/favourable movement;
  state, de-duplication, locks and coordination with other exit paths across restart; whether two managers or exit
  paths can act on the same position concurrently or issue conflicting exits (your side; AU7 consolidates).
- Q7, your part's share: the managers' states and the sources of truth (memory, smart_tgt_state, orders rows, the
  broker's order) and where they can diverge; AU7 consolidates.
- Q8, for the keys your code reads.
For dormant code (BEM, SBM, and STM with no registrable trade on the committed wiring), audit what the code would do
and record its reachability on the committed wiring as FACT; the KNOWN DEFECT test applies as BRIEF_AUDIT_COMMON
section 5 says (condition (c) needs the defect to be reachable on the committed code and values).

## 4. OPEN FOR RAMA in AU3
None is allocated to AU3. If a record's disposition depends on P7-S129, P7-S130 or P7-S132, mark it "Depends on:
P7-S1xx (OPEN FOR RAMA)" and say why in section 12; decide nothing.

## 5. Output
/home/user/a11_audit_fieldwork/AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md, structured exactly as
BRIEF_AUDIT_COMMON section 9 (sections 1 to 12), records SB-01 onward; with AU3/START_LOG.md and AU3/PROGRESS_LOG.md.
