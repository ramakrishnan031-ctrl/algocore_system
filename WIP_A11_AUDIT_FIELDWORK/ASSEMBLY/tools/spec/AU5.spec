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
