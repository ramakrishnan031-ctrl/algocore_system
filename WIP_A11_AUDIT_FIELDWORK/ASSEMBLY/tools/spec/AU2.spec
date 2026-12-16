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

@@ OP
target: RQ-20
ref: AU2 check A, RQ-20; RESOLUTION 6 (AU2)
kind: ADD
pos: before
@@ FIND
- Actual code path: OP L3908-3910 (no positive LTP:
@@ NEW
  Added at check (two later-dated sources on the same question; the forensics tail item, 22-Jul-2026, "LATENT, narrow", is the earlier text): (1) docs/design/2026-09-03_exit_path_design.md L80-90 (AU2C-IS-004; DRAFT FOR RED-TEAM, 03-Sep-2026): "The no-LTP fallback must NOT be raw MARKET. That fallback is guaranteed to be rejected, so it is not a fallback — it is a silent failure", with "(a) abort + escalate loudly" preferred and "If a MARKET variant is ever used it must first be proven against the live account"; its scope is the reconciler's CHECK9 and the MIS auto-square-off and it leaves order_placer out (L10-19), so it bears on this fallback as a statement of the rule, not as a design for OP; (2) the change record that the approved A04 OA-16 quotes (A04 AUDIT L2286, AU2C-IS-017): commit 8f9afe0 (2026-09-10) "Zerodha refuses a MARKET order without a protection band ... so every MARKET exit was unplaceable". Both are HISTORICAL; the broker rule they state is a claim (UNKNOWN / NOT ESTABLISHED as a fact, OIR A04-17 history OPEN), so KNOWN DEFECT (c) stays "not established" and nothing else changes. (added at check: AU2 check A, RQ-20; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-20
ref: AU2 check A, RQ-20; RESOLUTION 6 (AU2)
kind: ADD
pos: after
@@ FIND
The legacy record itself names this tail as a latent gap.
@@ NEW
 ("LATENT, narrow", forensics L261, is the legacy record's word, not this project's severity term; "not minor" without "latent" is right, because the MARKET branch needs only a failed quote read.) (added at check: AU2 check A, RQ-20; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-21
ref: AU2 check A, RQ-21; RESOLUTION 6 (AU2)
kind: ADD
pos: after
@@ FIND
The sources conflict (OP L403-404 against the FIX-165h choice); the taxonomy offers no emergency value.
@@ NEW
 Added at check: AU2C-IS-007, docs/audit/system_audit_14jun2026.md L36 ("FIX-165h | F09 | P1 | order_placer.py | Emergency exit uses _LEG_SL instead of _LEG_EOD in fill_map") and L111-113 ("F09 — FIX-165h: Emergency exit wrong leg label (P1 BUG — FIXED) ... Used `_LEG_SL` in fill_map but `"EOD"` in DB/monitor → exit_reason would be `SL_HIT` instead of `EOD_SQUAREOFF`."), HISTORICAL, dated 14-Jun-2026: this dated record names the stored exit reason EOD_SQUAREOFF as the intended outcome of the fix, not only the leg label. The conflict with OP L403-404 ("reserved for eod_squareoff-originated tracks") stays unresolved: neither source is shown to be later-dated than the other (the BL-7d comment is undated in the file) and neither names the other, so "MATCH with a recorded conflict" is not available and ISSUE (consistency; the conflict) stands. The "no emergency value in the taxonomy" point is a FACT about OM L95-97 but, against AU2C-IS-007, it is not itself intent evidence for a different value. (added at check: AU2 check A, RQ-21; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-21
ref: AU2 check A, RQ-21; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(d) fails (the FIX-165h comment supports the label);
@@ NEW
(d) fails (a dated record that states the outcome, AU2C-IS-007, names EOD_SQUAREOFF as the intended exit reason, and the FIX-165h comment supports the label);
@@ END

@@ OP
target: RQ-22
ref: AU2 check A, RQ-22; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
No logging handler that forwards log records to an alert channel was found (git grep for logging.Handler subclasses in non-test code: none).
@@ NEW
No logging handler that forwards log records to an alert channel was found: one logging.Handler subclass exists in non-test code, core/logger.py L431-433 `_PassthroughQueueHandler(logging.handlers.QueueHandler)`, which feeds only the file handlers through the QueueListener (core/logger.py L439-452); the module docstring states "Does not send alerts (handled by alerts/telegram_notifier.py)" (core/logger.py L33, AU2C-IS-013); the only other non-test addHandler is scripts/alert_watcher.py L479 (its own log file), and that watcher delivers sentinel files written by alerts/critical.py (scripts/alert_watcher.py L5-9), not log records.
@@ END

@@ OP
target: RQ-23
ref: AU2 check A, RQ-23; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(ZA L1056-1071)
@@ NEW
(ZA L1058-1074: limiter acquire L1058 outside the try; SDK call L1060-1067; any exception turned into success=False L1068-1074; L1056 is the paper branch's return)
@@ END

@@ OP
target: RQ-24
ref: AU2 check A, RQ-24; RESOLUTION 6 (AU2), 8.2
kind: CORRECT
@@ FIND
share no guard beyond the orders-table read (ISSUE)
@@ NEW
share no guard beyond the orders-table read (ISSUE (latent))
@@ END

@@ OP
target: RQ-24
ref: AU2 check A, RQ-24; RESOLUTION 6 (AU2), 8.2
kind: ADD
pos: after
@@ FIND
The case needs overlapping calls for one trade from the two threads.
@@ NEW
 Latent: the OP L3541 caller runs only inside `_retry_limit_triple_exits` (OP L3491), which runs only for an entry queued by `_add_to_exit_retry` (OP L2912) or re-queued after a repeated LTP-validation reject (OP L3590-3595), i.e. only after a broker LTP-validation reject; that answer's form is not established (A04 OA-04, A04 AUDIT L2115-2127; AU2C-IS-004 exit_path_design L164), so the race needs a server answer other than the established ones; "not minor" stays (a second live TGT). (added at check: AU2 check A, RQ-24; RESOLUTION 6 (AU2), 8.2)
@@ END

@@ OP
target: RQ-27
ref: AU2 check A, RQ-27; RESOLUTION 6 (AU2)
kind: ADD
pos: before
@@ FIND
- Actual code path:
@@ NEW
  Added at check (a cited source not weighed here): the H-3 TTL rationale (OP L444-449, AU2-IS-015): "a fire delayed past it means the feed was silent for minutes, by when G5b (~15-30s recovery SL) + the reconciler duplicate-exit/CHECK defense have already protected the position — so a stale entry is dropped, not placed." By that design an unserviced queue entry is backed by G5b's recovery SL (A12, pointer): the designed backstop for a dropped entry is outside A11, and the remaining basis of the weakness is the absence of any database trace of the pending step (for recovery code or an operator). The source does not say the queue should survive a restart, so the weakness basis still stands; "Rama's intent would be needed" stays apt. (added at check: AU2 check A, RQ-27; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: RQ-29
ref: AU2 check A, RQ-29 (1); RESOLUTION 3.5
kind: CORRECT
@@ FIND
(d) fails (its docstring calls the cancel "Best-effort", OP L3833); not given.
@@ NEW
(d) at most contested: "Best-effort" (OP L3833) can be read as covering failed cancel calls (the method's own comment, "must never crash"), not the selection of legs, while OP L3877-3878 states the purpose that resting legs must not "survive as orphans that later re-fire into a naked position"; since (c) is not established, not given.
@@ END

@@ OP
target: RQ-29
ref: AU2 check A, RQ-29 (2); RESOLUTION 6 (AU2), 8.2
kind: ADD
pos: after
@@ FIND
or a shutdown while the TGT leg waits for a token.
@@ NEW
 In addition, the exit retry itself is entered only after a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, AU2C-IS-002; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595). (added at check: AU2 check A, RQ-29 (2); RESOLUTION 6 (AU2), 8.2)
@@ END

@@ OP
target: RQ-31
ref: AU2 check A, RQ-31; RESOLUTION 6 (AU2), 8.2
kind: CORRECT
@@ FIND
"order_placer._place_limit_triple_exits" (ISSUE)
@@ NEW
"order_placer._place_limit_triple_exits" (ISSUE (latent))
@@ END

@@ OP
target: RQ-31
ref: AU2 check A, RQ-31; RESOLUTION 6 (AU2), 8.2
kind: ADD
pos: after
@@ FIND
the stored kill record misattributes the trigger; no protective order, exit or close changes.
@@ NEW
 Latent: P2's three calls (OP L3626, L3647, L3702) are reached only through the exit retry (`_on_ltp_tick_for_retry`, OP L3488-3489), so the case needs a broker LTP-validation reject, a server answer whose form is not established (A04 OA-04, AU2C-IS-002; see RQ-07); the exit-retry queue is written only by `_add_to_exit_retry` (called only at OP L2912, in the first placement's LTP-validation branch) and by the re-queue of a repeated LTP-validation reject (OP L3590-3595); the writer's own RQ-27 basis states the same condition ("an entry exists only after a broker LTP-validation answer", RQ-27's severity field, draft L1198); "not minor (audit trail)" stays. (added at check: AU2 check A, RQ-31; RESOLUTION 6 (AU2), 8.2)
@@ END

@@ OP
target: RQ-48
ref: AU2 check A, RQ-48; RESOLUTION 6 (AU2)
kind: CORRECT
scope: sec:4
@@ FIND
(OP L3871-3872, AU2-IS-054)
@@ NEW
(OP L3870-3871, AU2-IS-054, which cites the comment's lines L3870-3872)
@@ END

@@ OP
target: RQ-50, RQ-51
ref: AU2 check C, proposed RQ-50 and proposed RQ-51; RESOLUTION 4
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 4. MATCH records
@@ NEWFILE AU2_CHECK/A11_AU2_AUDIT_CHECK.md 208-288
@@ SUB ##### proposed RQ-50 — => ##### RQ-50 —
@@ SUB while the trade is EXITING (ISSUE) => while the trade is EXITING (ISSUE) (added at check: AU2 check C, proposed RQ-50; RESOLUTION 4)
@@ SUB ##### proposed RQ-51 — => ##### RQ-51 —
@@ SUB is shown to work (UNKNOWN / NOT ESTABLISHED, with a MATCH part) => is shown to work (UNKNOWN / NOT ESTABLISHED, with a MATCH part) (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4)
@@ END

@@ OP
target: A-036
ref: AU2 check B, A-036; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
which SOFT_KILL does not start
@@ NEW
which SOFT_KILL does not start (INTERPRETATION, not FACT: TRM L29 "Skips while the kill switch is active" matches `is_active()` literally and L272 "kill/flatten" can be read to include a SOFT_KILL; the contract for SOFT_KILL is KS L565, AU2C-IS-001; see RQ-01)
@@ END

@@ OP
target: A-040
ref: AU2 check B, A-040; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
without a band the formula target is on the profit side of the stored entry by construction (PM L100-116 with positive inputs), so the missing test matters for the tgt_initial fallback (OP L2723-2724)
@@ NEW
without a band the formula target is on the profit side of the stored entry by construction (PM L100-116 with positive inputs and a non-zero risk; an entry equal to the SL gives a target equal to the entry, PM L113-115), so the missing test matters for that case and for the tgt_initial fallback (OP L2723-2724), which also runs for a SHORT whose computed target is 0 or less with positive inputs (PM L116)
@@ END

@@ OP
target: A-045
ref: AU2 check B, A-045; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(two store reads before the only try, OP L3523, L3536)
@@ NEW
(two store reads outside any try, OP L3523, L3536; the method has three tries, OP L3574, L3690, L3706, and the reads come before the first)
@@ END

@@ OP
target: A-048
ref: AU2 check B, A-048; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
(OP L1802-1804, L3496; OP L141-160)
@@ NEW
(OP L1802-1804, L3497, "After MAX_RETRIES: triggers soft_kill and logs CRITICAL."; L3496 is "On failure: increments retry_count."; OP L141-160)
@@ END

@@ OP
target: A-050
ref: AU2 check B, A-050; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
leaves the trade outside the kill-switch flatten set (KS L93)
@@ NEW
leaves the trade outside the kill switch's trade-pass set (KS L93); its broker-position sweep (KS L1911-2010, MIS; CNC spared L1927-1933) acts on a non-zero position whatever the local status (see RQ-14)
@@ END

@@ OP
target: FH-25
ref: AU2 check B, FH-25; RESOLUTION 4
kind: CORRECT
@@ FIND
RQ-38
@@ NEW
RQ-38 (the classifier's order, SLUnplaceableError first, OP L3341-3342); RQ-51 (the numeric branch, `exc.context.get("kite_status_code") == 16418`, OP L3343-3346, which A04 OA-04 records as comparing a field the adapter fills with the HTTP status)
@@ END

@@ OP
target: FH-29
ref: AU2 check B, FH-29; RESOLUTION 4
kind: ADD
pos: after
scope: all
@@ FIND
EXITING, persist (leg EOD), fill map, track | RQ-14, RQ-21, RQ-26
@@ NEW
; RQ-50 (the failure path: OP L3996-3999 logs ERROR "order_placer.emergency_market_exit_track_failed" and the method returns True with the closing order partly or wholly unrecorded, P2-S154) (added at check: AU2 check B, FH-29; RESOLUTION 4)
@@ END

@@ OP
target: FH-36
ref: AU2 check B, FH-36; RESOLUTION 6 (AU2)
kind: CORRECT
@@ FIND
citing records RQ-05 (LIM L560, OP L2715), RQ-29 and RQ-11 (OP L3565)
@@ NEW
citing records RQ-05 (LIM L560, OP L2715), RQ-26 (LIM L557-577, "FH-36 cited only") and RQ-29 (OP L3565); RQ-11 does not cite FH-36 or OP L3565
@@ END

@@ OP
target: STUDY 4.3
ref: AU2 check B, STUDY 4.3; RESOLUTION 4
kind: ADD
pos: after
scope: G STUDY 4.3
@@ FIND
MATCH RQ-38, RQ-40, RQ-42, RQ-44, RQ-45, RQ-47
@@ NEW
; RQ-51 (FH-25's numeric branch) (added at check: AU2 check B, STUDY 4.3; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 4.5
ref: AU2 check B, STUDY 4.5; RESOLUTION 4
kind: ADD
pos: after
scope: G STUDY 4.5
@@ FIND
MATCH RQ-41, RQ-48, RQ-49
@@ NEW
; RQ-50 (the failure path of the persist, registration and track step, OP L3962-3999) (added at check: AU2 check B, STUDY 4.5; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 4.10
ref: AU2 check B, STUDY 4.10; RESOLUTION 6 (AU2)
kind: CORRECT
scope: G STUDY 4.10
@@ FIND
RQ-05, RQ-11, RQ-29 cite it
@@ NEW
RQ-05, RQ-26, RQ-29 cite it (not RQ-11)
@@ END

@@ OP
target: statements line
ref: AU2 check B, statements line (214); RESOLUTION 4
kind: ADD
pos: after
scope: G statements line
@@ FIND
statements found wrong or stale at the baseline: section 11
@@ NEW
; all 210 P2-S statements and the four adopted P2-M statements are cited somewhere in the draft; 45 are not cited in a record (sections 3 and 4) and their subjects are covered by records except P2-S154 (RQ-50) and P2-S082 with P2-S081 (RQ-51) (added at check: AU2 check B, statements line; RESOLUTION 4)
@@ END

@@ OP
target: H (P7-S129, P7-S130, P7-S132)
ref: AU2 check B, H line; RESOLUTION 9.1
kind: CORRECT
scope: lines:308-308
@@ FIND
P7-S132 SQ2: RQ-29 and RQ-06 (shutdown part)
@@ NEW
P7-S132 SQ2: RQ-29 (not RQ-06: its TGT-only abort reaches neither the emergency exit nor the hard kill; P7-S132 SQ2 kept as its cross-reference)
@@ END

@@ OP
target: section 5, A01
ref: AU2 check F.1, A01; RESOLUTION 6 (AU2), 9.1
kind: CORRECT
scope: sec:5
@@ FIND
call sites; P7-S132 SQ2 open
@@ NEW
call sites; P7-S132 SQ2 open for RQ-29's shutdown part only (RQ-06's shutdown part, a TGT-only abort that reaches neither the emergency exit nor the hard kill, stays a pointer without the open-question form)
@@ END

@@ OP
target: section 5, A04
ref: AU2 check F.1, A04; RESOLUTION 6 (AU2)
kind: ADD
pos: after
scope: sec:5
@@ FIND
get_quote_raw keys (R-38); M2 A04 OA-07
@@ NEW
; A04 OA-04 (AU2C-IS-002): what `kite_status_code` holds decides whether the LTP-validation classifier's numeric half can match (OP L3345-3348) and so the reachability basis of the exit-retry records (RQ-07 to RQ-11, RQ-24, RQ-29, RQ-31) and RQ-51; contract only (added at check: AU2 check F.1, A04; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: section 5, A13
ref: AU2 check F.1, A13; RESOLUTION 6 (AU2)
kind: CORRECT
mark: none
scope: sec:5
@@ FIND
the persisted triggered_by label | RQ-01, RQ-13, RQ-14, RQ-29, RQ-31, RQ-37, RQ-38, RQ-39 |
@@ NEW
the persisted triggered_by label; the hard kill's broker-position sweep (KS L1911-2010; AU2C-IS-014), which acts on a non-zero broker position of a symbol not handled in the trade pass, whatever the local status, i.e. on an EXITING trade's position (RQ-14, RQ-17) (added at check: AU2 check F.1, A13; RESOLUTION 6 (AU2)) | RQ-01, RQ-13, RQ-14, RQ-17 (added at check: AU2 check F.1, A13; RESOLUTION 6 (AU2)), RQ-29, RQ-31, RQ-37, RQ-38, RQ-39 |
@@ END

@@ OP
target: section 6 totals (6.1 heading)
ref: RESOLUTION 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
### 6.1 Records by result (49 records, RQ-01 to RQ-49)
@@ NEW
### 6.1 Records by result (51 records: RQ-01 to RQ-51; no ID reused or renumbered; counted by tools/counts.py over the assembled section 6) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(49 records, RQ-01 to RQ-49)»)
@@ END

@@ OP
target: section 6 totals (ISSUE and UNKNOWN rows)
ref: RESOLUTION 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| ISSUE (including "ISSUE with MATCH parts") | 31 | RQ-01 to RQ-31; with MATCH parts: RQ-05, RQ-06, RQ-12, RQ-26, RQ-30 |
| UNKNOWN / NOT ESTABLISHED | 0 | none (runtime gaps are recorded inside the records and in section 7) |
@@ NEW
| ISSUE (including "ISSUE with MATCH parts") | 32 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «31») | RQ-01 to RQ-31, RQ-50 (added at check: AU2 check C, proposed RQ-50; RESOLUTION 4); with MATCH parts: RQ-05, RQ-06, RQ-12, RQ-26, RQ-30 |
| UNKNOWN / NOT ESTABLISHED | 1 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «0») | RQ-51, with a MATCH part (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4); runtime gaps are recorded inside the records and in section 7 (draft wording: «none (runtime gaps are recorded inside the records and in section 7)») |
@@ END

@@ OP
target: section 6 totals (6.2 given)
ref: AU2 check F.2, 6.2; RESOLUTION 3.1, 13; recomputed at assembly
kind: CORRECT
mark: resolution
scope: sec:6
@@ FIND
RQ-07 (all four conditions hold; this differs from EV-P2's check, which left (c) not established: section 12, point 3).
@@ NEW
none (RQ-07's KNOWN DEFECT (provisional) not supported at check: (c) not established).
@@ END

@@ OP
target: section 6 totals (6.2 considered)
ref: AU2 check F.2, 6.2; RESOLUTION 3.1, 13; recomputed at assembly
kind: CORRECT
mark: resolution
scope: sec:6
@@ FIND
RQ-01 ((d) fails); RQ-02 ((a) fails for the calendar case); RQ-03 ((c) not established); RQ-05 ((b) fails); RQ-08 ((b) fails); RQ-11 ((a) fails); RQ-14 ((b) fails); RQ-15 ((c) not established, (d) fails); RQ-16 ((c) not established, (d) fails); RQ-17 ((b) fails in part, (c) not established); RQ-19 ((a) fails); RQ-20 ((b) fails, (c) not established); RQ-21 ((d) fails); RQ-23 ((b) fails); RQ-24 ((b) fails); RQ-28 ((c) fails); RQ-29 ((c) not established, (d) fails); RQ-31 ((a) not established).
@@ NEW
(20 records) RQ-01 ((d) fails, also because the sources conflict); RQ-02 ((a) fails for the calendar case); RQ-03 ((c) not established); RQ-05 ((b) fails); RQ-07 ((c) not established: a broker LTP-validation reject of unestablished form is needed, A04 OA-04); RQ-08 ((b) fails); RQ-11 ((a) fails); RQ-14 ((b) fails); RQ-15 ((c) fails, (d) fails); RQ-16 ((c) not established, (d) fails); RQ-17 ((b) fails in part, (c) not established); RQ-19 ((a) fails); RQ-20 ((b) fails, (c) not established); RQ-21 ((d) fails, on a dated record that names the exit reason, AU2C-IS-007); RQ-23 ((b) fails); RQ-24 ((b) fails); RQ-28 ((c) fails); RQ-29 ((c) not established; (d) at most contested); RQ-31 ((a) not established); RQ-50 ((a) holds, (b) fails).
@@ END

@@ OP
target: section 6 totals (6.2 not considered)
ref: AU2 check C, proposed RQ-51; RESOLUTION 4, 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
RQ-04, RQ-09, RQ-10, RQ-12, RQ-13, RQ-18, RQ-22, RQ-25, RQ-27, RQ-30.
@@ NEW

- Not considered, the field's content not established ((b) and (c) fail, as in A04 OA-04): RQ-51 (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4, 13; recomputed at assembly).
@@ END

@@ OP
target: section 6 totals (6.3 latent)
ref: AU2 check F.2, 6.3; RESOLUTION 6 (AU2), 8.2, 13; recomputed at assembly
kind: CORRECT
mark: resolution
scope: sec:6
@@ FIND
- latent: RQ-02, RQ-05, RQ-18, RQ-19, RQ-25, RQ-27, RQ-28, RQ-29
@@ NEW
- latent (15 records): RQ-02, RQ-05, RQ-07, RQ-08, RQ-09, RQ-10, RQ-11, RQ-18, RQ-19, RQ-24, RQ-25, RQ-27, RQ-28, RQ-29, RQ-31 (RQ-07 to RQ-11, RQ-24 and RQ-31 added at check: each needs a broker LTP-validation reject, a server answer whose form is not established, A04 OA-04)
@@ END

@@ OP
target: section 6 totals (6.3 no severity word)
ref: AU2 check C, proposed RQ-51; RESOLUTION 4, 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
- no severity word: RQ-15 (no effect shown at the committed code)
@@ NEW
; RQ-51 ("not established") (added at check: AU2 check C, proposed RQ-51; RESOLUTION 4, 13; recomputed at assembly)
@@ END

@@ OP
target: section 6 totals (6.3 not minor)
ref: AU2 check F.2, 6.3; RESOLUTION 6 (AU2), 13; recomputed at assembly
kind: CORRECT
mark: resolution
scope: sec:6
@@ FIND
- not minor: every other ISSUE record (RQ-01, RQ-03, RQ-04, RQ-06 to RQ-11, RQ-13, RQ-14, RQ-16, RQ-17, RQ-20 to RQ-24, RQ-26, RQ-31); RQ-01 and RQ-11 are stated "not latent".
@@ NEW
- not minor, with no other word (14 records): RQ-01, RQ-03, RQ-04, RQ-06, RQ-13, RQ-14, RQ-16, RQ-17, RQ-20, RQ-21, RQ-22, RQ-23, RQ-26, RQ-50; the latent records RQ-07 to RQ-11, RQ-24 and RQ-31 keep "not minor" beside "latent"; RQ-01 is stated "not latent" (RQ-11's "not latent" withdrawn at check).
@@ END

@@ OP
target: section 1.3 (stale sources)
ref: AU2 check D.3, SYS L151-155; RESOLUTION 6 (AU2)
kind: ADD
pos: after
scope: sec:1.3
@@ FIND
L193 ("ctor: main.py:2722") against main.py L3144 (section 11).
@@ NEW
 Added at check: the comment over `delivery_enabled` (config/system_config.yaml L151-155, AU2C-IS-012: "master CNC/delivery capability lock (default false)") against the committed value `true` (RQ-25, RQ-16). (added at check: AU2 check D.3; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: section 7, item 6
ref: AU2 check F.3, item 6; RESOLUTION 6 (AU2)
kind: CORRECT
scope: sec:7
@@ FIND
OP L3871-3872
@@ NEW
OP L3870-3871 (the comment runs L3870-3872)
@@ END

@@ OP
target: section 7, item 16
ref: AU2 check F.3, missing 16; RESOLUTION 6 (AU2)
kind: ADD
pos: after
scope: sec:7
@@ FIND
| A13's code and runtime | RQ-29 (pointer to A13) |
@@ NEW

| 16 | Whether a broker LTP-validation reject reaches the classifier, and in which form (`kite_status_code` holding the HTTP status or Kite's code; the message text) (added at check: AU2 check F.3, missing 16; RESOLUTION 6 (AU2)) | A04 OA-04 (AU2C-IS-002), A04 OA-27; static reading cannot settle it | RQ-07 to RQ-11, RQ-24, RQ-29, RQ-31, RQ-51 |
@@ END

@@ OP
target: section 8, D-01
ref: AU2 check F.4, D-01; AU2 check H-2; RESOLUTION 6 (AU2)
kind: ADD
pos: after
scope: sec:8
@@ FIND
KS L514-515 says SOFT_KILL "allows exits";
@@ NEW
 KS L565 says "Activate SOFT_KILL: block new entry orders; allow exits and monitoring." (AU2C-IS-001); TRM L272 says "never place TGTs while a kill/flatten is in progress" (AU2-IS-062) (added at check: AU2 check F.4, D-01; RESOLUTION 6 (AU2));
@@ END

@@ OP
target: section 8, D-05 and D-06
ref: AU2 check F.4, D-05 and missing D-06; AU2 check H-3; RESOLUTION 6 (AU2), 9.2
kind: ADD
pos: after
scope: sec:8
@@ FIND
P7-S130 asks only which topic examines the DELIVERY case
@@ NEW
; the H-3 TTL comment (OP L444-449, AU2-IS-015, already cited in RQ-40) names G5b's recovery SL and the reconciler as the protection for an unserviced exit-retry entry ("so a stale entry is dropped, not placed"), which bears on the question's second half; it says nothing of a restart, so the question stays open (added at check: AU2 check F.4, D-05; RESOLUTION 6 (AU2)) |
| D-06 | Should the fill of an emergency exit be stored with the exit reason EOD_SQUAREOFF, as FIX-165h records, or with a value of its own, given that the EOD leg is described as reserved for EOD square-off? (added at check: AU2 check F.4, missing D-06; RESOLUTION 9.2) | RQ-21 | OP L403-404 ("reserved for eod_squareoff-originated tracks") against FIX-165h (AU2C-IS-007); neither source is shown to be later-dated than the other and neither names the other, so RQ-21 rests on a conflict the code resolves one way
@@ END

@@ OP
target: section 9, AU2-IS-012
ref: AU2 check F.5 and D.3, AU2-IS-012; RESOLUTION 6 (AU2)
kind: ADD
pos: after
scope: AU2-IS-012
@@ FIND
"ANOMALY CIRCUIT-BREAKER that halts the trading day"
@@ NEW
; L156-158: "NOT as protection for a naked position (which FIX-148 + the reverse-aware kill-flatten sweep already handle)", which names "the reverse-aware kill-flatten sweep" as part of the designed protection and bears on RQ-14 and RQ-17 (added at check: AU2 check F.5, AU2-IS-012; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: section 9, AU2-IS-046
ref: AU2 check F.5 and D.3, AU2-IS-046; RESOLUTION 6 (AU2)
kind: ADD
pos: after
scope: AU2-IS-046
@@ FIND
"SLUnplaceableError → emergency flatten + HARD_KILL is by design" (L262)
@@ NEW
; characterisation: on the MARKET-without-protection point (L257-261, "LATENT, narrow") it is the earlier text, superseded in date by AU2C-IS-004 (03-Sep-2026) and AU2C-IS-017 (10-Sep-2026); "LATENT" is the legacy record's word, not this project's severity term (RQ-20) (added at check: AU2 check F.5, AU2-IS-046; RESOLUTION 6 (AU2))
@@ END

@@ OP
target: section 9, AU2-IS-068
ref: AU2 check F.5 and D.3, AU2-IS-068; RESOLUTION 4, 6 (AU2)
kind: CORRECT
mark: none
scope: AU2-IS-068
@@ FIND
"Treat as placed so the flag clears (avoids a duplicate TGT on the next cycle)." | RQ-46 |
@@ NEW
"Treat as placed so the flag clears (avoids a duplicate TGT on the next cycle)."; "a track failure means a fill may not auto-update the DB, but the reconciler is the backstop" (L2811-2812) (added at check: AU2 check F.5, AU2-IS-068; RESOLUTION 6 (AU2)) | RQ-46, RQ-50 (added at check: AU2 check F.5; RESOLUTION 4) |
@@ END

@@ OP
target: section 9 (sources added at the check)
ref: AU2 check D.2, D.3 and F.5; RESOLUTION 6 (AU2)
kind: ADD
pos: after
scope: AU2-IS-071
@@ FIND
"FIX-061: LTP retry for exit validation errors" | RQ-44 |
@@ NEW


Sources added at the check (AU2 check, section D.2; HISTORICAL legacy texts unless marked; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): AU2C-IS-001 (RQ-01, A-036; RQ-13; section 8 D-01), AU2C-IS-002 (A04 OA-04, an approved record: RQ-07 to RQ-11, RQ-24, RQ-29, RQ-31; RQ-51; section 5 A04; section 7 item 16), AU2C-IS-003 (RQ-12; RQ-07), AU2C-IS-004 (RQ-20; RQ-07, RQ-24), AU2C-IS-005 (RQ-07), AU2C-IS-006 (RQ-07), AU2C-IS-007 (RQ-21, A-057; section 8 D-06), AU2C-IS-008 (RQ-26), AU2C-IS-009 (RQ-50), AU2C-IS-010 (RQ-50), AU2C-IS-012 (RQ-25, RQ-16; RQ-07, RQ-27; section 1.3), AU2C-IS-013 (RQ-22), AU2C-IS-014 (RQ-14, RQ-17, A-050; section 5 A13), AU2C-IS-016 (RQ-48; RQ-50), AU2C-IS-017 (A04 OA-16's quotation of a dated change record: RQ-20), AU2C-IS-018 (RQ-51; a test's stated expectation, never run), AU2C-IS-019 (RQ-50; a legacy audit and a test's stated expectation, never run); AU2C-IS-011 and AU2C-IS-015 withdrawn by the check (retired; RESOLUTION 8.6). Corrections to cited sources (AU2 check D.3): AU2-IS-012, AU2-IS-046 and AU2-IS-068 as marked in their rows; AU2-IS-015 weighed in RQ-27; AU2-IS-026 against OP L3982 in RQ-21 (AU2C-IS-007); AU2-IS-054 cited as L3870-3871 in RQ-48 and section 7 item 6; AU2-IS-049's file has stale line references in its emergency row too (records observation, AUDIT section 13.2). (added at check: AU2 check D; RESOLUTION 6 (AU2))
@@ END
