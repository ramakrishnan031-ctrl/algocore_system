# A11 AUDIT PART AU1 — HANDOFF RECEIPT AND FIRST PROTECTION (writer brief; read briefs/BRIEF_AUDIT_COMMON.md first)

Part AU1 audits what STUDY part P1 studied: STUDY section 3 and evidence file
evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md (168 statements: P1-S001 to P1-S164 and P1-M01 to
P1-M04), all in A10-owned files (the files stay A10's). Abbreviations: OP orders/order_placer.py; OM
orders/order_manager.py; FEE orders/full_entry_engine.py; CO orders/order_protocol_co.py; LIM
orders/order_protocol_limit.py. Line ranges below are leads at the baseline; confirm each before relying on it.
Record prefix: FP. Your allocation: inputs/allocation/AU1_ALLOCATION.txt.

## 1. Allocation (every line of your slice gets a disposition or an outcome)
- Points for the AUDIT: 17 (P1-S159 (a) to (q)).
- Inherited items, primary: 7 (L1-091 A10 AS-01; L1-092 A10 AS-09; L1-093 A10 AS-11; L1-095 A10 AL-08; L1-097 A10
  AL-15; L1-098 A10 AL-18; L1-099 A10 AL-20). Added side only (manifest "also: AU1"; primary elsewhere): R-15 A09 PD-04
  (AU3), R-49 A09 PD-19 (AU5), R-52 A10 AX-04 (AU3), R-53 A10 AX-07 (AU3): record your A11-side facts and records,
  marked "disposition in AU<k>".
- UNKNOWN items: none allocated; your part-level H34 list is P1-S158 (1) to (14) (section 2.2 of your draft).
- Functions of the nine A11 paths: none (your code is in A10's files).
- FH rows: FH-01, FH-05 (call side; the managers' side is AU3's), FH-06, FH-07, FH-08 (all but its DELIVERY branch,
  which is AU5's), FH-09, FH-10, FH-11 (P1 side), FH-12 (P1 side), FH-13, FH-14 (callers L3120 and L3322; the caller
  L3763 is AU2's), FH-15, FH-16, FH-17 (calls L2608, L3038, L3267), FH-35 (where P1's code uses it); FH-36 (LIM L324,
  L346; OP L2872, L3166) and FH-38: cited only.
- STUDY coverage: subsections 3.1 to 3.12; every statement of the evidence file read.

## 2. Code to audit (leads from the STUDY's P1 scope; confirm at 970aabf)
1. The handoff receipt (FH-01): the three handlers and the six protective calls OP L1882, L1890 (partial-terminated),
   L2072, L2080 (status-change fallback), L2157, L2165 (_handle_entry_fill, L2089): routes, arguments and their sources,
   the trade's identity and status at the call, guards present and absent, return values, exceptions.
2. The manager registrations (FH-05, call side): OP L2172-L2199 (BreakevenManager), L2201-L2240 (SmartTgtManager).
3. The first protective placement: OP._place_limit_triple_exits L2825-L3126 (FH-06); OP._place_co_tgt_exit L3128-L3328
   (FH-07); FEE.place_deferred_exits L121-L211, except the DELIVERY branch L150-L175 (FH-08); CO.place_exits L169-L255
   with CO._exit_side L61-L62 (FH-09); LIM.place_exits L270-L525 with _partial_sl_only (L433) and LIM._exit_side
   L135-L137 (FH-10); LIM.ExitLegsResult L74-L109 (FH-11); LIM._circuit_limits L252-L268 at its caller L319 (FH-12).
4. Proof of protection: OP._persist_sl_only_protected L2554-L2658 (FH-13); OP._verify_exits_placed L4213-L4385 at
   L3120 and L3322 (FH-14); OP._exit_price_mismatch L4182-L4193, OP._explained_by_clamp L4195-L4211 (FH-15);
   OM.record_exits_verification L272-L287 (FH-16).
5. Cancels: OP._cancel_broker_orders L4576-L4635 at L2608, L3038, L3267 (FH-17, P1 side).
6. Tracking after the first protection (fill map, monitor tracking, orders rows); FH-35 constants OP L415-L419,
   L425-L428, L435-L437 where used; the keys read on P1's routes (Q8 for your keys).
7. Cited only: FH-36 and FH-38 (OP.place L1563-L1731, OP._persist_entry_orders L4677-L4701, LIM.execute L239-L248,
   CO.execute L123-L133 and L156-L165): prove only a fact you rely on.

## 3. Focused questions for AU1 (direction, FOCUSED AUDIT QUESTIONS; section 1.4 of your draft)
- Q1, all sub-questions: is every entry-fill route delivered to the correct A11 handler as intended; are the first SL and
  target legs placed, verified and recorded consistently across every order, product and strategy route reached; can an
  accepted broker-side leg exist without a local record, or can local verification report success without
  independently verifying broker state; partial fills, duplicate fills, zero or invalid values, exceptions and process
  interruption at each step; protocol, product and intent inference at the A10/A11 boundary (A11's side; A10's entry
  side cited).
- Q2, for the first placement: whether the recorded prices and quantities are those before or after the adapter's
  snapping, and whether the recorded value is the effective broker order value (A04's adapter: call and contract only).
- Q7, your part's share: the state progression from entry fill to first protection, the sources of truth you meet
  (fill map, orders rows, trades row, broker) and the points where broker and local state can diverge; AU7 consolidates.
- Q8, for the keys your code reads (definition, schema, loader, default, validation, read sites, overrides, hardcoded
  fallbacks, effective or not).

## 4. OPEN FOR RAMA in AU1
None is allocated to AU1. If a record of yours concerns the shutdown-window rate-limit route to the emergency exit and
the hard kill (P7-S132, SQ2; for example a RateLimitAbortedError from the TGT call in LIM leaving a live SL with no row),
audit the A11-side facts and mark the record "Depends on: P7-S132 (OPEN FOR RAMA)"; do not decide which topic follows it.

## 5. Output
/home/user/a11_audit_fieldwork/AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md, structured exactly as BRIEF_AUDIT_COMMON
section 9 (sections 1 to 12), records FP-01 onward; with AU1/START_LOG.md and AU1/PROGRESS_LOG.md.
