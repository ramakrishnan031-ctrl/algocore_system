@@ PLAIN AU5/START_LOG.md => the part's start log
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU5 => the writer's brief

@@ OP
target: GT-01
ref: AU5 check A, GT-01; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
(PM L247-248); when that product is below one tick the floor gives 0.0 (PM L53-58, ROUND_FLOOR)
@@ NEW
(PM L248-249); when that product is below one tick the floor gives 0.0 (PM L52-57: ROUND_FLOOR at L53, quantize at L56)
@@ END

@@ OP
target: GT-01
ref: AU5 check A, GT-01; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
(PM L243-244)
@@ NEW
(PM L244-245)
@@ END

@@ OP
target: GT-06
ref: AU5 check A, GT-06; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
KNOWN DEFECT considered: (b) fails (each outcome depends on timing, not certain). Not given.
@@ NEW
KNOWN DEFECT considered: (a) holds (the cache check-then-act of CG L123-141, the one-GTT-per-trade mechanism, and the sweep's leak test CGM L336-357); (b) fails (each outcome depends on timing, not certain); (c) not established (no evidence that the interleavings arise under the documented set-up beyond the existence of the threads); (d) not reached. Not given.
@@ END

@@ OP
target: GT-06
ref: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1
kind: CORRECT
mark: resolution
@@ FIND
- Depends on: P7-S130 (OPEN FOR RAMA), for the adoption-prepass part (4) only.
@@ NEW
- Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (the adoption prepass, part (4) only; parts (1) to (3) stand without it); the result does not turn on it.
@@ END

@@ OP
target: GT-08
ref: AU5 check A, GT-08; AU5 check C, C-M2; AU5 check H, scope note H-2; RESOLUTION 6 (AU5)
kind: ADD
pos: after
@@ FIND
FEE's comment is
  therefore wider than the code.
@@ NEW
 A second reach does not pass through the exit-retry queue: A12's in-flight entry recovery adopts a filled entry, flags `needs_tgt_retry` and relies on G5b for the SL in the same cycle (ORC L4434-4463, comment L4458-4459), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach `retry_tgt_for_trade` through orders/tgt_retry_manager.py L313 with an SL order row and intent DELIVERY (INTERPRETATION; A12's recovery code is a pointer, STUDY P7-S119 allocation note; no owner assigned) (added at check: AU5 check A, GT-08; AU5 check C, C-M2; RESOLUTION 6 (AU5)).
@@ END

@@ OP
target: GT-08
ref: AU5 check A, GT-08; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
latent (needs an SL order row for a DELIVERY trade and a TGT retry, a state the GTT route does
  not produce).
@@ NEW
latent for the exit-retry reach only (needs an SL order row for a DELIVERY trade and a TGT retry, a state the GTT route does not produce; it rests on an LTP-classified broker answer to a GTT placement, a server answer whose form is not established, P5-S117 (d)); for the A12 in-flight recovery reach no latent basis is shown (an entry recovered in flight is a runtime event the committed wiring does not exclude; whether it occurred is UNKNOWN / NOT ESTABLISHED).
@@ END

@@ OP
target: GT-08
ref: AU5 check A, GT-08; AU5 check G point 2; AU5 check F.6; RESOLUTION 6 (AU5), 8.1, 9.1
kind: CORRECT
@@ FIND
- Depends on: P7-S130 (OPEN FOR RAMA): the reach goes through the memory-only exit-retry queue for a DELIVERY trade.
@@ NEW
- Depends on: P7-S130 (OPEN FOR RAMA): the exit-retry reach part (the reach that goes through the memory-only exit-retry queue for a DELIVERY trade); the finding (no DELIVERY test on the TGT-only route; FEE L146-150 wider than the code) and the A12 recovery reach stand without it.
@@ END

@@ OP
target: GT-09
ref: AU5 check A, GT-09; AU5 check D.2, D.3; AU5 check G point 3; RESOLUTION 6 (AU5)
kind: ADD
pos: after
@@ FIND
"deferred:broker_unavailable", a WARNING and nothing acted on (AU5-IS-055).
@@ NEW
 The Y4 texts are scoped to "a broker gather failure" (CGM L24-25, L435-436): they apply squarely to a None answer (no data, converted to "no positions"); for a genuine empty list they apply only under the reading that an empty answer while positions exist is "no data"; the record keeps the two apart. Missed source (HISTORICAL): the paper blind-spot docstring (AU5C-IS-001, CGM L366-374, L383-391) states that `_gather()` returning "empty/empty/empty against a live ACTIVE row" makes `_handle_row` fall to rung 4 and `_finalize_gtt_exit` book a P&L, release the reservation and mark the row CLEANED, that "In live the premise is false anyway" and that "It does NOT change what the reconcile then does"; with its test (AU5C-IS-013, tests/unit/test_paper_carry_blind_spot.py L127-142), the designers state the all-empty outcome knowingly and leave it unchanged (paper premise; the live premise is a HISTORICAL claim) (added at check: AU5 check A, GT-09; AU5 check D.2; RESOLUTION 6 (AU5)).
@@ END

@@ OP
target: GT-09
ref: AU5 check A, GT-09; AU5 check C, C-M3; RESOLUTION 6 (AU5)
kind: ADD
pos: after
@@ FIND
placing a
  second GTT while the first is still live.
@@ NEW
 In route (3) the next pass's sweep deletes the first (still live) GTT as a "leak", since its row is now EXPIRED (CGM L336-357), so the two-GTT state lasts until that pass; and a holdings-only empty answer gives the same rung-4 outcome for a carried position (held 0, CGM L453-458) (added at check: AU5 check A, GT-09; AU5 check C, C-M3; RESOLUTION 6 (AU5)).
@@ END

@@ OP
target: GT-09
ref: AU5 check A, GT-09; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
(c) not established (a server answer whose form is not established); (d) not reached. Not
  given.
@@ NEW
(c) not established (a server answer whose form is not established); (d) not reached (for the all-empty case AU5C-IS-001 does not contradict the outcome). Not given.
@@ END

@@ OP
target: GT-10
ref: AU5 check A, GT-10; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
`_handle_row` L492,
@@ NEW
`_handle_row` L491 (`held = int(held_qty.get(symbol, 0))`),
@@ END

@@ OP
target: GT-10
ref: AU5 check A, GT-10; AU5 check C, C-M3; RESOLUTION 6 (AU5)
kind: ADD
pos: after
@@ FIND
are UNKNOWN / NOT ESTABLISHED (P5-S117 (g)).
@@ NEW
 (4) With a negative `held` and no trigger, rungs 3 to 5 all fail and the row returns "noop" every pass (CGM L515, L519, L531, L541), so it is neither stamped healthy nor flagged (added at check: AU5 check A, GT-10; AU5 check C, C-M3; RESOLUTION 6 (AU5)).
@@ END

@@ OP
target: GT-10
ref: AU5 check A, GT-10; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
latent (needs shares of the symbol outside the trade, an input other than the established ones).
@@ NEW
latent (needs shares of the symbol outside the trade, an input other than the established ones: the code's texts do contemplate shares and GTTs of a person in the account, CGM L95-99 "benign human GTTs that match the 0-trades case", L318-319, L341-342, but only for symbols with no open system trade; no source contemplates them in the trade's own symbol, so "an input other than the established ones" stands with that qualification).
@@ END

@@ OP
target: GT-18
ref: AU5 check A, GT-18; RESOLUTION 3.3, 6 (AU5)
kind: ADD
pos: after
@@ FIND
If the status write at L631 itself raises, the latch lands on
  the still-ACTIVE row, which then stands down (GT-20).
@@ NEW
 The latch write at L646 is itself unguarded inside the except: if it raises, it also ends the pass (GT-25) (added at check: AU5 check A, GT-18; RESOLUTION 3.3, 6 (AU5)).
@@ END

@@ OP
target: GT-18
ref: RESOLUTION 3.3, 8.4; AU5 check A, GT-18 (its KNOWN DEFECT change not upheld)
kind: ADD
pos: after
@@ FIND
the latch is written, as an audit mark on the retired row). Contested; none given.
@@ NEW
 A later legacy source, AU5C-IS-004 (docs/audit/wave7_triage_21jul2026.md L55, L60, 21-Jul-2026, after the 04-Jul finding AU5-IS-058: "NOT A DEFECT — latent / mitigated / clamped"; "Fail-loud now — on failure sets `needs_review` + CRITICAL alert (no longer silent permanent-retire); residual flip-before-place window is alerted"), is a HISTORICAL assessment of an audit item, not a statement of intended behaviour: it weighs for the second reading and is not decisive. Its ground assumes that the latch acts, but the code writes the latch on the row it has just retired (CGM L631 status first; L646 latch), which `get_active_gtt_states` (SS L2379-2382, ACTIVE only) never returns; and it says nothing on the reconciler consequence: ORC builds `delivery_trade_ids` from the ACTIVE rows (ORC L866-869) and skips CHECKs 1, 3, 4 and 5 only for those trades (ORC L882-884); the trade, now outside that set, enters the loop and, where the broker positions snapshot holds no position for its symbol (`bp is None`, ORC L886-888), is passed to CHECK1, `_check1_manual_close` (ORC L1194 onward), which ORC's own comment says would wrongly mark a carried CNC holding CLOSED_MANUAL (ORC L860-863; INTERPRETATION; whether a carried holding is absent from positions() at run time is UNKNOWN / NOT ESTABLISHED; what CHECK1 then does is A12's, pointer). The FIX-183 adoption prepass that runs first (ORC L827-833 calling CGM `adopt_orphan_gtts`, CGM L159 onward) adopts only a LIVE broker GTT that has no gtt_state row (CGM L185-191), so where the replacement placement failed it does not restore the exclusion (whether a placement that raised after the broker accepted it leaves an adoptable GTT is NOT ESTABLISHED). The KNOWN DEFECT stays contested, none given; the AU5 check's change to "considered, not given" is not upheld (corrected at resolution: RESOLUTION 3.3, 8.4).
@@ END

@@ OP
target: GT-22
ref: AU5 check A, GT-22; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
KNOWN DEFECT considered: (b) fails (each outcome needs an interleaving, not certain). Not given.
@@ NEW
KNOWN DEFECT considered: (a) holds (the setters are the transition mechanism the texts name, SS L2395-2396); (b) fails (each outcome needs an interleaving, not certain); (c) not established; (d) not reached. Not given.
@@ END

@@ OP
target: GT-22
ref: RESOLUTION 4 (LC-25), 8.5, 12 item 2
kind: POINTER
pos: after
@@ FIND
AU3 and AU6 record their parts); GT-05; GT-06; GT-11.
@@ NEW
 Pointer: LC-25 (AU7; the trades gate SS L2428-2436 admits only OPEN and PARTIAL, so a delivery trade in EXITING with an ACTIVE GTT is not closed by the GTT exit; reach at the committed configuration NOT ESTABLISHED); the two records share facts, not a finding, and each keeps its own subject (corrected at resolution: RESOLUTION 4, 8.5, 12 item 2; LC-25 is AU7 check C's proposed record, adopted).
@@ END

@@ OP
target: GT-23
ref: AU5 check A, GT-23; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
(L215-221)
@@ NEW
(CGM L214-220)
@@ END

@@ OP
target: GT-23
ref: AU5 check A, GT-23; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
after adoption, the next place_for_fill for
  that trade (a further partial fill, or the exit retry) misses the cache and places a second GTT, whose INSERT gives
  the trade a second ACTIVE row; M2 then soft kills on every pass (GT-24).
@@ NEW
in the in-process persist-failure case of GT-04 the placer writes its cache before persisting (CG L140-141 precede L145-149), so after adoption the next `place_for_fill` for the trade finds the id and MODIFIES the adopted GTT (its leg update then matches the adopted row, which carries the same broker id): no second GTT. The cache misses only when the adopted GTT was never in this process's cache: a restart between the placement and the adoption (boot hydration main.py L3039 runs before the first `reconcile_once` at main.py L3880 and before ORC `start`, so the adopted row is not hydrated), or a GTT placed outside this process's placer (a GTT predating the table, AU5-IS-050); then the next place_for_fill for that trade (a further partial fill, or the exit retry) misses the cache and places a second GTT, whose INSERT gives the trade a second ACTIVE row; M2 then soft kills on every pass (GT-24). With a non-numeric id (GT-04) the cache holds the unusable id and the later modify fails at ZA L791.
@@ END

@@ OP
target: GT-23
ref: AU5 check A, GT-23; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
(b) holds for the
  cache miss (after adoption, a place_for_fill for the trade misses the cache for certain);
@@ NEW
(b) holds only where the cache lacks the entry (a restart between placement and adoption, or a foreign GTT): there, after adoption, a place_for_fill for the trade misses the cache for certain;
@@ END

@@ OP
target: GT-23
ref: AU5 check A, GT-23; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
latent (needs a failed persist and a further placement for the same trade).
@@ NEW
latent (a failed persist followed by a restart before adoption, or a foreign GTT, and a further placement for the same trade).
@@ END

@@ OP
target: GT-23
ref: AU5 check A, GT-23; AU5 check G point 2; AU5 check F.6; RESOLUTION 6 (AU5), 8.1, 9.1
kind: CORRECT
@@ FIND
- Depends on: P7-S130 (OPEN FOR RAMA): CGM's adoption prepass is part of AU5's share of P7-S130.
@@ NEW
- Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (CGM's adoption prepass, part of AU5's share of P7-S130); the result does not turn on it.
@@ END

@@ OP
target: GT-25
ref: AU5 check A, GT-25; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
KNOWN DEFECT considered: (b) fails (the loss needs an exception, not certain). Not given.
@@ NEW
KNOWN DEFECT considered: (a) holds (the callers' except clauses ORC L438-439, L688-689, L706-707 are the mechanism for an exception in a pass); (b) fails (the loss needs an exception, not certain); (c) not established; (d) not reached. Not given.
@@ END

@@ OP
target: GT-02
ref: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1
kind: CORRECT
mark: resolution
@@ FIND
- Depends on: P7-S130 (OPEN FOR RAMA), for the exit-retry half only (the memory-only exit-retry queue as it affects a
  DELIVERY trade).
@@ NEW
- Depends on: P7-S130 (OPEN FOR RAMA): the exit-retry half part (the memory-only exit-retry queue as it affects a DELIVERY trade); the fill-path half (OP L2909-2945) stands without it.
@@ END

@@ OP
target: GT-03
ref: RESOLUTION 8.1, 9.1; AU5 check G point 2; AU5 check F.6
kind: NOTE
pos: after
@@ FIND
- Depends on: P7-S129 (OPEN FOR RAMA).
@@ NEW
 (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2: rule 8.1 asks the field to name whether the result turns on the open question or the record audits facts the item names; RESOLUTION 9.1 lists GT-03 under P7-S129 without saying which, and the AU5 check, section G point 2 and F.6, reads the whole record as auditing P7-S129's facts (OP L2951, L3652; no test in OP L3128-3326); the field is carried as the writer wrote it)
@@ END

@@ OP
target: GT-04
ref: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1
kind: CORRECT
mark: resolution
@@ FIND
- Depends on: P7-S130 (OPEN FOR RAMA): a GTT placed without its gtt_state row is the case P7-S130's facts name (met by
  CGM's adoption prepass).
@@ NEW
- Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (a GTT placed without its gtt_state row, met by CGM's adoption prepass: the insert-failure route only; the leg-update route and the `exits_verified` write stand without it); the result does not turn on it.
@@ END

@@ OP
target: GT-28
ref: AU5 check A, GT-28; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
L567 (`_build_live_adapter`), L569-570
@@ NEW
L568 (`_build_live_adapter`), L570-571
@@ END

@@ OP
target: GT-28
ref: AU5 check A, GT-28; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
L583-590 (`CncGttPlacer(
@@ NEW
import L583, store L584, constructor L586-591 (`CncGttPlacer(
@@ END

@@ OP
target: GT-32
ref: AU5 check A, GT-32; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
OP `_pending_exit_retry` L649 (memory)
@@ NEW
OP `_pending_exit_retry` L650 (memory)
@@ END

@@ OP
target: GT-32
ref: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1
kind: CORRECT
mark: resolution
@@ FIND
- Depends on: P7-S130 (OPEN FOR RAMA): the memory-only exit-retry queue as it affects a DELIVERY trade.
@@ NEW
- Depends on: P7-S130 (OPEN FOR RAMA): the exit-retry part (the memory-only exit-retry queue as it affects a DELIVERY trade); the hydration half (CG L166-187) stands without it.
@@ END

@@ OP
target: GT-51
ref: AU5 check C, proposed GT-51; RESOLUTION 4, 5.2, 8.1, 9.1
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 4 MATCH records
@@ NEWFILE AU5_CHECK/A11_AU5_AUDIT_CHECK.md 240-282
@@ SUB ##### proposed GT-51 — => ##### GT-51 —
@@ SUB (ISSUE, with a MATCH part, latent) => (ISSUE, with a MATCH part, latent) (added at check: AU5 check C, proposed GT-51; RESOLUTION 4)
@@ SUB which governs "a broker gather failure" without excepting the prepass. => which governs "a broker gather failure" without excepting the prepass. INTERPRETATION (the scope reading): Y4 is a module-level statement of how "a broker gather failure" is handled (CGM L24-26: "DEFERS the cycle + alerts"); the prepass is in the same module; its own docstring (CGM L170-171) restates the deferral and is silent on the alert; silence in the narrower text does not replace the general one, and no source excepts the prepass; so on its words Y4 governs the prepass. The other reading is named: Y4 was written for the monitor's reconcile only, and then no source states that the prepass alerts. The conflict is therefore not presented as a confirmed intent (corrected at resolution: RESOLUTION 5.2).
@@ SUB - Depends on: P7-S130 (OPEN FOR RAMA), as an audit-of-facts mark in the same sense as GT-23 and GT-47 (the adoption => - Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (a mark in the same sense as GT-23 and GT-47: the adoption
@@ SUB the result does not turn on the open question. => the result does not turn on it (corrected at resolution: RESOLUTION 5.2, 8.1, 9.1). Draft wording: «P7-S130 (OPEN FOR RAMA), as an audit-of-facts mark ...; the result does not turn on the open question.»
@@ SUB - Rama: no; the Y4 text states the intent. => - Rama: no; the Y4 text states the intent on the scope reading above (INTERPRETATION, the other reading named) (corrected at resolution: RESOLUTION 5.2). Draft wording: «no; the Y4 text states the intent.»
@@ END

@@ OP
target: GT-33
ref: AU5 check A, GT-33; AU5 check D.3; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
Stale: CG L71-73 "dormant tripwire
@@ NEW
Stale: CG L71-72 "dormant tripwire
@@ END

@@ OP
target: GT-33
ref: AU5 check A, GT-33; AU5 check D.3; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
CG L8-12 is the "Phase 1 scope" text
@@ NEW
CG L9-12 is the "Phase 1 scope" text
@@ END

@@ OP
target: GT-33
ref: AU5 check A, GT-33; AU5 check G point 7; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
MATCH with a recorded conflict: the later P2 sources, which name the guard split, replace the P1 texts; stale texts named: CG L71-73,
@@ NEW
MATCH with a recorded conflict, on the "names the earlier" limb, not the date limb (the P1 texts, SYS L151-154 and CL L2031-2036, and the P2 texts, ZA L722-725, PATHS.md L351 and docs/SYSTEM_MAP.md L1388, carry no different calendar dates, CG L2 and CGM L2 both saying 25-Jun-2026; the P2 texts name the `delivery_enabled` lock they split, so they replace the P1 texts): the later P2 sources, which name the guard split, replace the P1 texts; stale texts named: CG L71-72,
@@ END

@@ OP
target: GT-35
ref: AU5 check A, GT-35; AU5 check D.3; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
MATCH: every source found describes a long-only delivery route.
@@ NEW
MATCH: every source that describes the route describes it as long; the helper's generic BUY leg is not a route source (A09's helper docstring, AU5-IS-016, whose ellipsis passes over PM L236, states "BUY  leg (exits a SHORT): limit = trigger * (1 + offset_pct), round UP" and the helper computes it, PM L250-251; FEE L152 can hand the placer a BUY exit side; no source states that a SHORT DELIVERY trade is expected; the route texts, PM L238, ZA L694 "The two SELL LIMIT legs", ZA L718 "ascending: SL below, TGT above" and core/schema.sql L1223, describe a long one).
@@ END

@@ OP
target: GT-43
ref: AU5 check A, GT-43; AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1
kind: CORRECT
mark: resolution
@@ FIND
Depends on: P7-S130 (OPEN FOR RAMA): the sweep's unknown-GTT branch (CGM L339-346) is one of the facts P7-S130 names (a GTT placed without its gtt_state row is logged by the orphan sweep).
@@ NEW
Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (the sweep's unknown-GTT branch, CGM L339-346, is one of the facts P7-S130 names: a GTT placed without its gtt_state row is logged by the orphan sweep); the result does not turn on it.
@@ END

@@ OP
target: GT-47
ref: AU5 check A, GT-47; AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1
kind: CORRECT
mark: resolution
@@ FIND
Depends on: P7-S130 (OPEN FOR RAMA): the adoption prepass (CGM L159-253) is the mechanism P7-S130's facts name for a GTT placed without its gtt_state row.
@@ NEW
Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (the adoption prepass, CGM L159-253, is the mechanism P7-S130's facts name for a GTT placed without its gtt_state row); the result does not turn on it.
@@ END

@@ OP
target: GT-48
ref: AU5 check C, C-M1; AU5 check H, scope note H-6; RESOLUTION 6 (AU5), 12 item 2
kind: POINTER
pos: after
@@ FIND
`force_intraday_only` and `trade_type` is recorded in GT-33.
@@ NEW
 Pointer (other topics' readers of the three delivery switches, cited, not audited here): `delivery_enabled` at main.py L2406 (adapter), L2695-2698 (bucket split, A09's), L3190-3211 (boot summary and delivery-lock log, A01's) and L3458-3464 (the config auditor's A5 BLOCK, exit 3; core/config_auditor.py L271-296, A01's and A02's); `force_intraday_only` and `trade_type` at main.py L2697-2701 and L3161-3179 (handed to the signal processor and the boot "will trade" summary) and in the strategy and signal gates (signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149; A07's); core/config_auditor.py L192-201 (the A1 contradiction rule for `force_intraday_only` with `trade_type` DELIVERY) and L300-313 (the silenced-strategy rule). No result changes: at the committed values none of these readers blocks a DELIVERY trade (P5-M01's check, INTERPRETATION) (added at check: AU5 check C, C-M1; RESOLUTION 6 (AU5), 12 item 2).
@@ END

@@ OP
target: section 1.3 (comments and docstrings row)
ref: AU5 check D.3; RESOLUTION 6 (AU5)
kind: CORRECT
scope: sec:1.3
@@ FIND
Stale or contradictory, named: CG L71-73 and L111-112
@@ NEW
Stale or contradictory, named: CG L71-72 and L111-112
@@ END

@@ OP
target: A-138
ref: AU5 check B, A-138; AU5 check D.3; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
CG L71-73 and L111-112 are stale texts
@@ NEW
CG L71-72 and L111-112 are stale texts
@@ END

@@ OP
target: A-141
ref: AU5 check B, A-141; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
Result MATCH: every intent source found describes a long-only delivery route
@@ NEW
Result MATCH: every source that describes the route (PM L238; ZA L694, L718; core/schema.sql L1223) describes it as long; PM L236 and L250-251 state and compute a generic BUY leg "(exits a SHORT)", and FEE L152 can pass a BUY exit side, but the helper's generic BUY leg is not a route source
@@ END

@@ OP
target: A-142
ref: AU5 check B, A-142; AU5 check C, C-M4; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
any exception other than BrokerError or OrderRejectedError (for example one raised before the adapter's try, ZA L739; A04's) takes the same route.
@@ NEW
any exception other than BrokerError or OrderRejectedError (for example A09's ValueError, PM L244-247, L252), and any BrokerError without code 16418 or the two keywords (for example the limiter's BrokerRateLimitError raised before the adapter's try, ZA L739, broker/rate_limiter.py L191, L215, a BrokerError by core/exceptions.py L243; A04's), takes the same route.
@@ END

@@ OP
target: A-148
ref: AU5 check B, A-148; AU5 check G point 2; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
reaches it; Depends on P7-S130
@@ NEW
reaches it; a second reach does not pass through the exit-retry queue: A12's in-flight entry recovery flags `needs_tgt_retry` and relies on G5b for the SL (ORC L4434-4463), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach `retry_tgt_for_trade` (orders/tgt_retry_manager.py L313) with an SL row (INTERPRETATION; A12's code a pointer); Depends on P7-S130 for the exit-retry reach only
@@ END

@@ OP
target: A-149
ref: AU5 check B, A-149; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
EXTENDED: the ladder then deletes a live GTT (rung 4) or finalises the trade and leaves its live GTT to the next pass's sweep (CGM L519-528, L347-357)
@@ NEW
EXTENDED: three routes, as GT-09: with holdings empty and the GTT listed, rung 4 deletes the live GTT and finalises the open trade (CGM L519-526); with both empty, rung 4 finalises it and the live GTT is deleted by the next pass's sweep as a leak (L527-528, L336-357); with the GTT list empty and the holding intact, rung 5 recreates a second GTT (L531-533). The Y4 texts (CGM L24-25, L435-436) govern squarely a None answer, a genuine empty list only under a reading, and AU5C-IS-001 (CGM L366-374, L383-391) states the all-empty outcome knowingly for paper
@@ END

@@ OP
target: A-163
ref: AU5 check B, A-163; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
EXTENDED: with no cache entry, a later place_for_fill for the adopted trade places a second GTT and inserts a second ACTIVE row;
@@ NEW
EXTENDED: a second GTT follows only where this process's cache lacks the trade's entry (a restart between the placement and the adoption, main.py L3039 before L3880; or a GTT not placed by this process's placer); there a later place_for_fill for the adopted trade places a second GTT and inserts a second ACTIVE row; after an in-process persist failure the cache already holds the id (CG L140-141 before L145-149), so a later `place_for_fill` modifies the adopted GTT;
@@ END

@@ OP
target: A-167
ref: AU5 check B, A-167; AU5 check D.3; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
CG L71-73 and L111-112 (GT-33)
@@ NEW
CG L71-72 and L111-112 (GT-33)
@@ END

@@ OP
target: B-016
ref: AU5 check B, B-016; AU5 check E, B-016; RESOLUTION 6 (AU5)
kind: CORRECT
@@ FIND
a cache miss after a failed boot hydration or after adoption;
@@ NEW
a cache miss after a failed boot hydration or after adoption of a GTT that this process's cache does not hold, namely a restart between placement and adoption, main.py L3039 before L3880, or a GTT not placed by this process's placer (after an in-process persist failure the cache already holds the id, CG L140-141 before L145-149);
@@ END
