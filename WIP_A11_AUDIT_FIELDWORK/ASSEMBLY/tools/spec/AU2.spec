@@ PLAIN AU2/START_LOG.md => the part's start log
@@ PLAIN BRIEF_AUDIT_COMMON.md => the common brief
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU2.md => the writer's brief
@@ PLAIN BRIEF_AU2 => the writer's brief
@@ PLAIN START_LOG.md => the part's start log

@@ OP
target: RQ-01
ref: AU2 check A, RQ-01 (lines); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(TRM L134-136, L142-162). The kill switch is wired (main.py L3147).
@@ NEW
(TRM L136-137, `else: self._record_cycle_success()`; L134-135 is the failure branch; L142-162). The kill switch is wired (main.py L3148; L3147 is the notifier line).
@@ END

@@ OP
target: RQ-01
ref: AU2 check A, RQ-01 (2); RESOLUTION 6 (AU2)
kind: ADD
pos: after
@@ FIND
AU2-IS-043). All HISTORICAL.
@@ NEW
 Added at check: the soft_kill docstring, KS L565, "Activate SOFT_KILL: block new entry orders; allow exits and monitoring." (AU2C-IS-001, HISTORICAL; A13's file, contract), which states the contract directly. (added at check: AU2 check A, RQ-01 (2); RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-01
ref: AU2 check A, RQ-01 (2), (3); RESOLUTION 6 (AU2)
kind: ADD
pos: after
@@ FIND
SYSTEM_MAP's unqualified "active" can be read either way (INTERPRETATION).
@@ NEW
 Added at check: the reading that the guard's reason excludes SOFT_KILL (that SOFT_KILL "does not start" what TRM L272 names) is INTERPRETATION, not FACT: TRM L272 "never place TGTs while a kill/flatten is in progress" can be read as covering SOFT_KILL (a kill), and TRM L29 "Skips while the kill switch is active" matches `is_active()` literally; SYSTEM_MAP L1872-1873 reads "skip while the kill switch is active or outside market hours". Consistency evidence (FACT): the reconciler's exit-side decisions call `is_active("exit")` (ORC L2030, L4220) where TRM's exit-order guard uses the entry default. (added at check: AU2 check A, RQ-01 (2), (3); RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-01
ref: AU2 check A, RQ-01 (3); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
ISSUE. FACT; HISTORICAL; INTERPRETATION (the reading of "active").
@@ NEW
ISSUE, as a conflict between sources that the code resolves one way (KS L514-515 and L565 against the literal TRM L29, L272 and SYSTEM_MAP L1872-1873). FACT; HISTORICAL; INTERPRETATION (the reading of "active"; the reading of TRM L272).
@@ END

@@ OP
target: RQ-01
ref: AU2 check A, RQ-01 (3); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(SYSTEM_MAP L1860-1880's unqualified wording does not contradict the outcome). Not given.
@@ NEW
(SYSTEM_MAP L1860-1880's unqualified wording does not contradict the outcome; (d) fails also because the sources conflict, TRM L29 and L272 read literally matching the outcome). Not given.
@@ END

@@ OP
target: RQ-03
ref: AU2 check A, RQ-03; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(TRM L134-136)
@@ NEW
(TRM L136-137, the `else:` of the try at L132-135)
@@ END

@@ OP
target: RQ-04
ref: AU2 check A, RQ-04; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
L345-348 (skipped_closed, skipped_no_sl, skipped_has_tgt), L355 (bump) and L356-357 (give-up)
@@ NEW
L346-348 (skipped_closed, skipped_no_sl, skipped_has_tgt), L356 (bump) and L357-358 (give-up; L355 is a comment)
@@ END

@@ OP
target: RQ-05
ref: AU2 check A, RQ-05 (1); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
and falls back to tgt_initial when the result is 0 or less (OP L2723-2724, for a missing entry or SL);
@@ NEW
and falls back to tgt_initial when the result is 0 or less (OP L2723-2724: for a missing entry or SL, and also, with positive inputs, for a SHORT whose risk × ratio reaches the entry, PM L113-116 `entry - abs(entry - sl) * rr`);
@@ END

@@ OP
target: RQ-05
ref: AU2 check A, RQ-05 (1); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
For positive inputs the formula target lies on the profit side of the stored entry by construction (entry ± |entry − SL| × ratio, ratio above 0; PM L100-116, call and value only), so the missing test matters for the tgt_initial fallback, which runs only when the stored entry or SL is missing and is then tested against nothing
@@ NEW
For positive inputs and a non-zero risk the formula target lies on the profit side of the stored entry by construction (entry ± |entry − SL| × ratio, ratio above 0; PM L100-116, call and value only); an entry equal to the stored SL gives risk 0 and a formula target equal to the entry (PM L113-115), which is not on the profit side and is then tested against nothing without a band; so the missing test matters for that case and for the tgt_initial fallback, which runs when the stored entry or SL is missing or a SHORT's computed target is 0 or less, and is then tested against nothing
@@ END

@@ OP
target: RQ-05
ref: AU2 check A, RQ-05 (2); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
latent: the case needs a failed band read together with a stored entry or SL of 0 or less, which the committed values do not produce by themselves.
@@ NEW
latent: the case needs a failed or absent band read together with a stored entry or SL of 0 or less, a SHORT whose computed target is 0 or less, or a stored SL equal to the entry (all inputs other than the committed ones). Note: LIM L317-318 ("gate fails open") is a comment in place_exits (the first placement); for place_tgt_only the governing text is `_circuit_limits`' docstring LIM L253-254.
@@ END

@@ OP
target: RQ-06
ref: AU2 check A, RQ-06 (1); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(core/exceptions.py L158, L166, L228, L243)
@@ NEW
(core/exceptions.py L158, L166, L228, L243; and L261, BrokerRateLimit429Error, the 429 the MATCH part relies on)
@@ END

@@ OP
target: RQ-06
ref: AU2 check A, RQ-06 (2), section G point 2; RESOLUTION 3.5
kind: ADD
pos: after
@@ FIND
names in the same sentence; contested, not given.
@@ NEW
 Added at check (both readings checked): TRM itself provides for a raise from `retry_tgt_for_trade` ("counted at dispatch, success or raise", TRM L310-311, with the handler L314-320), and TgtOnlyResult's docstring ties "NEVER raises" to "the broker rejected the TGT or returned no id" in the same sentence (LIM L116-118); neither settles (d): the first shows the caller does not rely on the promise, the second scopes it as the second reading does; "contested" stands. (added at check: AU2 check A, RQ-06 (2); RESOLUTION 3.5)
@@ END

@@ OP
target: RQ-06
ref: AU2 check A, RQ-06 (3), section G point 7; RESOLUTION 6 (AU2), 9.1
kind: CORRECT
@@ FIND
- Depends on: P7-S132 (OPEN FOR RAMA), for the shutdown-abort part only.
@@ NEW
- Depends on: none (the shutdown-abort part is a TGT-only placement, by TRM or the exit retry's SL-exists branch, and reaches neither the emergency exit nor the hard kill, TRM L314-320, which P7-S132 SQ2 names; P7-S132 SQ2 is kept as a cross-reference to a related route, RQ-29).
@@ END

@@ OP
target: RQ-06
ref: AU2 check A, RQ-06 (3); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
- Rama: not needed for the classification; the shutdown route's examining topic is P7-S132's open question.
@@ NEW
- Rama: not needed for the classification.
@@ END

@@ OP
target: RQ-07
ref: AU2 check A, RQ-07; RESOLUTION 3.1
kind: CORRECT
@@ FIND
blocks every queued exit retry (ISSUE; KNOWN DEFECT (provisional))
@@ NEW
blocks every queued exit retry (ISSUE (latent))
@@ END

@@ OP
target: RQ-07
ref: AU2 check A, RQ-07; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
is the placer's default (OP L555, L961).
@@ NEW
is the placer's default (the constructor argument OP L572, `default_order_protocol: str = "LIMIT_TRIPLE"`, stored at L617 and used at L961; main.py passes no `default_order_protocol`, so L572 governs; L555 is the class docstring's usage example).
@@ END

@@ OP
target: RQ-07
ref: AU2 check A, RQ-07; RESOLUTION 3.1
kind: CORRECT
@@ FIND
KNOWN DEFECT (provisional): (a) holds (the `is not None` test is the code's mechanism for a symbol with no row, L3402, L3452); (b) holds (get_by_symbol raises for a missing symbol, so the test can never skip the entry, and nothing on the path catches); (c) holds (the code says it handles the case, L3419-3423, and the case can arise under the documented set-up: the adapter keeps unknown symbols placeable, ZA L1383-1390, with SYSTEM_MAP L1415; the trigger is an LTP-validation reject, a broker answer whose form FIX-061 handles, OP L3330-3359); (d) holds (the outcome contradicts FIX-061, H-3 and the else branch; no source supports it). Given, provisional. EV-P2's check found (c) not established; this record differs on the evidence named (section 12, point 3).
@@ NEW
KNOWN DEFECT considered: (a) holds (the `is not None` test is the code's mechanism for a symbol with no row, L3402, L3452); (b) holds (get_by_symbol raises InstrumentNotFoundError for a missing symbol and never returns None, IC L223-236, so the test can never skip the entry, and nothing on the path catches); (c) not established: the case is reached only through the exit-retry queue, written only by `_add_to_exit_retry` (called only at OP L2912, the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595), so it needs a broker LTP-validation reject, a server answer whose form is not established: the approved A04 OA-04 (A04 AUDIT L2115-2127; AFR L768; AU2C-IS-002) records that `kite_status_code` holds what the adapter calls the HTTP status, so the 16418 half of OP L3344-3348 is not shown to be reachable and the route rests on the broker's message text (OP L3350-3357), which no admitted evidence fixes; docs/design/2026-09-03_exit_path_design.md L164 (AU2C-IS-004, HISTORICAL) records the broker documentation as "NOT STATED" on the SELL-SL trigger-vs-LTP validation rule; the legacy texts that call LTP validation "the most common failure" (docs/broker_integration_audit_2026-06-02.md L35, AU2C-IS-003) are HISTORICAL runtime accounts and cannot establish the answer; and, for any effect on other entries, ticks must arrive: in the documented set-up no boot path subscribes any token (docs/audit/tick_candle_dormancy_25jul2026.md L11-14, L49-52, L65-68, AU2C-IS-005), so ticks arrive only for tokens an earlier exit retry on a cached symbol subscribed in the same process (a missing-symbol entry subscribes nothing, OP L3401 raising before L3404), i.e. a second LTP-validation reject; the missing-symbol half is supported (SYSTEM_MAP L1415; ZA L1383-1390; capital/position_sizer.py L309-313 keeps the default lot size on InstrumentNotFoundError, AU2C-IS-006); (d) holds (the outcome contradicts FIX-061, H-3 and the else branch; no source supports it). Not given ("(c) not established" for a server answer whose form is not established, the A09 reading).
@@ END

@@ OP
target: RQ-07
ref: AU2 check A, RQ-07; RESOLUTION 3.1, 8.2
kind: ADD
pos: after
grow: right
@@ FIND
- Severity or impact:
@@ NEW
 latent: the case needs a broker LTP-validation reject, a server answer not established (A04 OA-04) (added at check: AU2 check A, RQ-07; RESOLUTION 3.1, 8.2);
@@ END

@@ OP
target: RQ-08
ref: AU2 check A, RQ-08; RESOLUTION 6 (AU2), 8.2
kind: CORRECT
@@ FIND
the feed cannot de-duplicate (ISSUE)
@@ NEW
the feed cannot de-duplicate (ISSUE (latent))
@@ END

@@ OP
target: RQ-08
ref: AU2 check A, RQ-08; RESOLUTION 6 (AU2), 8.2
kind: ADD
pos: after
@@ FIND
The case needs two concurrent first-placement failures.
@@ NEW
 Latent: the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, AU2C-IS-002; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198), here two at once on different threads; "not minor" stays (an entry's retries exhausted sooner, reaching the emergency exit and the hard kill). (added at check: AU2 check A, RQ-08; RESOLUTION 6 (AU2), 8.2)
@@ END

@@ OP
target: RQ-09
ref: AU2 check A, RQ-09 (3); RESOLUTION 6 (AU2), 8.2
kind: CORRECT
@@ FIND
loses the other collected entries (ISSUE)
@@ NEW
loses the other collected entries (ISSUE (latent))
@@ END

@@ OP
target: RQ-09
ref: AU2 check A, RQ-09 (1); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
run before the only try (L3574) and catch nothing
@@ NEW
run outside any try (the method has three tries, L3574, L3690, L3706; the reads come before the first, L3574) and catch nothing
@@ END

@@ OP
target: RQ-09
ref: AU2 check A, RQ-09 (2); RESOLUTION 6 (AU2)
kind: ADD
pos: after
@@ FIND
and _emergency_market_exit can raise from its price helper (RQ-18).
@@ NEW
 Further raise sources outside a try: OP L3565-3572 (`calc_tgt_price` and `_resolve_fill_rr`, lead P2-M04) and the GTT finalization call OP L3652-3653 (`_finalize_cnc_gtt`, P5's body, pointer). (added at check: AU2 check A, RQ-09 (2); RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-09
ref: AU2 check A, RQ-09 (3); RESOLUTION 6 (AU2), 8.2
kind: ADD
pos: after
@@ FIND
The case needs an exception from one entry's retry.
@@ NEW
 Latent: the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, AU2C-IS-002; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198); "not minor" stays (recovery of positions whose SL placement failed). (added at check: AU2 check A, RQ-09 (3); RESOLUTION 6 (AU2), 8.2)
@@ END

@@ OP
target: RQ-10
ref: AU2 check A, RQ-10; RESOLUTION 6 (AU2), 8.2
kind: CORRECT
@@ FIND
discards retry_tgt_for_trade's result (ISSUE)
@@ NEW
discards retry_tgt_for_trade's result (ISSUE (latent))
@@ END

@@ OP
target: RQ-10
ref: AU2 check A, RQ-10; RESOLUTION 6 (AU2), 8.2
kind: ADD
pos: after
@@ FIND
The case needs a TGT-only failure on this branch.
@@ NEW
 Latent: this branch runs only inside the exit retry, so the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, AU2C-IS-002; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198), then a TGT-only failure on this branch; "not minor" stays (a protective TGT not placed for the session). Precision: the only `mark_needs_tgt_retry` callers are OP L2620 and ORC L4461 (ORC L4458-4463 is the recovery adopt of an in-flight entry, not G5b's recovery SL), so a G5b-protected trade on this branch is not flagged. (added at check: AU2 check A, RQ-10; RESOLUTION 6 (AU2), 8.2)
@@ END

@@ OP
target: RQ-11
ref: AU2 check A, RQ-11 (1); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(exit_rejection_hard_kill_forensics_22jul2026.md L134-137, AU2-IS-046)
@@ NEW
(exit_rejection_hard_kill_forensics_22jul2026.md L129-132, AU2-IS-046; L134-137 is step 5)
@@ END

@@ OP
target: RQ-11
ref: AU2 check A, RQ-11 (1); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
the only test in OP is P1's at L2962
@@ NEW
the only test in OP is P1's at L2961; L2962 is the call to `_persist_sl_only_protected`
@@ END

@@ OP
target: RQ-11
ref: AU2 check A, RQ-11 (2); RESOLUTION 6 (AU2), 8.2
kind: CORRECT
@@ FIND
Not latent: an SL-only result follows from ordinary broker answers (a TGT reject or a band-unplaceable TGT), which the forensics document calls "the single most common single-position failure" (L134-137) for the first placement; on this path it also needs the SL retry to succeed after an LTP reject.
@@ NEW
Latent: this path is entered only after an LTP-validation reject of the SL (the exit retry's sole entry, OP L2911-2912), so the case needs a broker LTP-validation reject (form not established, A04 OA-04; see RQ-07) and then an SL-only result (a TGT reject or unplaceable TGT, which the adapter's translation of any broker exception produces). "Not minor" stays.
@@ END

@@ OP
target: RQ-13
ref: AU2 check A, RQ-13; RESOLUTION 6 (AU2)
kind: ADD
pos: before
@@ FIND
- Evidence and reasoning: lead P2-S125, P2-S126, P2-S208 point 14.
@@ NEW
  Added at check (completeness): the exit retry and `retry_tgt_for_trade` re-read the trade and skip any status other than OPEN or PARTIAL (OP L3523-3530; OP L2679-2681), and A13's flatten writes EXITING right after its own exit order (KS L1882-1898 calling the conditional write KS L1521-1545), so for a queued exit retry the window lasts until A13's write for that trade; the emergency exit has no re-read (OP L3860-3901). A13's broker-position sweep (KS L1911-2010) acts on broker positions whatever the local status (CNC spared, KS L1927-1933). The double-exit possibility (INTERPRETATION) and the result stand. (added at check: AU2 check A, RQ-13; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-14
ref: AU2 check A, RQ-14; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
and the flatten skips it;
@@ NEW
and A13's trade pass skips it (KS L93), although the hard kill that the callers fire after the emergency exit (OP L2944, L3626, L3647) dispatches the flatten whose broker-position sweep (KS L1911-1921, L1975-2002: "Flatten any non-zero broker position not already handled above") places an exit for any non-zero broker position of a symbol not handled in the trade pass, CNC rows spared (KS L1927-1933), so such a position is met by the sweep if the kill's own positions read shows it (A13's, pointer);
@@ END

@@ OP
target: RQ-14
ref: AU2 check A, RQ-14; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
outside the flatten set, until A12's stuck-EXITING handling
@@ NEW
outside A13's trade-pass set (KS L93), until A12's stuck-EXITING handling, and can be joined by a second closing order from the kill's broker-position sweep (KS L1911-2010; INTERPRETATION: double exit; A13's, pointer)
@@ END

@@ OP
target: RQ-14
ref: AU2 check A, RQ-14; RESOLUTION 6 (AU2)
kind: ADD
pos: after
@@ FIND
a position can be left without any exit order while marked EXITING.
@@ NEW
 (By A11's code; "outside the flatten set" holds for A13's trade pass only: the hard kill's broker-position sweep, KS L1911-2010, may act on such a position, A13's, pointer.) (added at check: AU2 check A, RQ-14; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-15
ref: AU2 check A, RQ-15; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
No writer of a REJECTED SL or TGT row was found in the lines read:
@@ NEW
No writer of a REJECTED SL or TGT row exists (the search is exhaustive: order rows are inserted 'PENDING', OM L324, L377; their status is then written only by OM `update_order_status`, OM L726-752, from the monitor's OrderStatusChanged, OM L144, L148-163, states CANCELLED, OPEN, PARTIAL, COMPLETE, FAILED: broker/order_monitor.py L780-783, L930, L968, L1113, L1123, L1334-1342; by ORC L4593, COMPLETE; and by direct CANCELLED writes, KS L1651, orders/eod_squareoff.py L902, L997, ORC L507, L1775, SEM L399, SS L1125 paper only):
@@ END

@@ OP
target: RQ-15
ref: AU2 check A, RQ-15; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(c) not established (no writer of a REJECTED SL or TGT row found);
@@ NEW
(c) fails (no Live writer of a REJECTED SL or TGT row exists, so the case cannot arise under the documented set-up);
@@ END

@@ OP
target: RQ-17
ref: AU2 check A, RQ-17 (1); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(ZA L1276)
@@ NEW
(ZA L1277, `net = raw.get("net", []) if isinstance(raw, dict) else []`; L1276 is its comment)
@@ END

@@ OP
target: RQ-17
ref: AU2 check A, RQ-17 (2); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
whose flatten skips EXITING trades (KS L93; RQ-14)
@@ NEW
whose trade pass skips EXITING trades (KS L93; RQ-14), while the kill's broker-position sweep (KS L1911-2010) flattens a non-zero MIS position of a symbol not handled in the trade pass, if its own positions read shows the position (A13's, pointer)
@@ END

@@ OP
target: RQ-17
ref: AU2 check A, RQ-17 (2); RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
outside the flatten set;
@@ NEW
outside A13's trade-pass set (KS L93; the kill's broker-position sweep, KS L1911-2010, acts on it if its own positions read shows the position, A13's, pointer);
@@ END
