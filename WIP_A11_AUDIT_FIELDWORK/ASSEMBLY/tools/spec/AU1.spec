@@ PLAIN briefs/BRIEF_AUDIT_COMMON.md => the common brief
@@ PLAIN briefs/BRIEF_AU1.md => the writer's brief
@@ PLAIN BRIEF_AUDIT_COMMON.md => the common brief
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU1.md => the writer's brief
@@ PLAIN START_LOG.md => the part's start log
@@ PLAIN PROGRESS_LOG.md => the part's progress log
@@ PLAIN PROGRESS_LOG => the part's progress log

@@ OP
target: FP-01
ref: AU1 check A, FP-01 (1); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
OP L2850-2857
@@ NEW
OP L2850-2859 (L2852-2853: "place_deferred_exits raises BrokerError → position is live with NO SL"; L2857-2859: "TGT succeeded after SL failure is not possible ... If the protocol raises, either nothing or only SL is placed")
@@ END

@@ OP
target: FP-01
ref: AU1 check A, FP-01 (2); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
(OP L2856-2857)
@@ NEW
(OP L2857-2859; L2856 is "we are inside an event handler; the reconciler is the backstop.")
@@ END

@@ OP
target: FP-01
ref: AU1 check A, FP-01 (3); RESOLUTION 6 (AU1)
kind: ADD
pos: after
@@ FIND
the SL's ids are lost with its frame
@@ NEW
 (precision: the SL broker id survives only in LIM's INFO log `limit_triple.sl_placed`, LIM L416-426; the CRITICAL that names `sl_still_standing`, LIM L476-488, is not reached on this route) (added at check: AU1 check A, FP-01 (3); RESOLUTION 6 (AU1))
@@ END

@@ OP
target: FP-01
ref: AU1 check A, FP-01; RESOLUTION 4
kind: ADD
pos: after
@@ FIND
**Cross-reference:**
@@ NEW
 FP-40 (a BrokerTimeoutError at the TGT is a BrokerError and is caught at LIM L475; it is outside FP-01) (added at check: AU1 check A, FP-01; RESOLUTION 4);
@@ END

@@ OP
target: FP-03
ref: AU1 check A, FP-03; RESOLUTION 6 (AU1)
kind: ADD
pos: after
@@ FIND
The level part affects operator awareness. Not minor.
@@ NEW
 Added part (missed configuration read site, AU1C-IS-009): the verdict text "TGT retry queued" (OP L2970-2972) and the INFO "tgt_retry_flagged" are also false for every SL-only trade when `tgt_retry.enabled` is false: the key (config/system_config.yaml L486-487, committed `true`; comment "standalone TGT retry — re-place a TGT left unplaced by FIX-190 Bug C (SL still protects)") is passed only to TGTRetryManager (main.py L3143-3155, `enabled=tgt_cfg.enabled` L3153; orders/tgt_retry_manager.py L81, L103) and is not read by P1, which flags and writes "retry queued" regardless; latent (needs the switch set to `false`). (added at check: AU1 check A, FP-03; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: FP-04
ref: AU1 check A, FP-04 (1); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
L4244-4247
@@ NEW
L4243-4246
@@ END

@@ OP
target: FP-04
ref: AU1 check A, FP-04 (2); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
orders/price_math.py L209-214
@@ NEW
orders/price_math.py L208-213 (L214 is `else:`)
@@ END

@@ OP
target: FP-04
ref: AU1 check A, FP-04 (3), (4); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
on the first placement it can detect only another non-terminal row of the same leg read first, or a quantity difference
@@ NEW
on the first placement it can detect only another non-terminal row of the same leg read first, more than one live row of a leg (flagged `DUPLICATE_SL` / `DUPLICATE_TGT`, OP L4278-4284, L4307-4310; comment "LAYER 4 (RAMCOIND fix, 25-Jun): >1 live SL = a same-path double place ... this is the cheap placement-time guard", AU1C-IS-008: a further MATCH part), or a quantity difference; a failed read logs ERROR and returns with no verdict written (OP L4250-4255), a further route with no after-check
@@ END

@@ OP
target: FP-05
ref: AU1 check A, FP-05 (1); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
L2858-2860
@@ NEW
L2860-2861 (L2858-2859 is the "only SL" sentence)
@@ END

@@ OP
target: FP-05
ref: AU1 check A, FP-05 (2); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
OP L2980-2983
@@ NEW
OP L2980-2982 (L2983 opens the log call)
@@ END

@@ OP
target: FP-05
ref: AU1 check A, FP-05 (3); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
(`resolve` raises ValueError for an intent outside the four)
@@ NEW
(`resolve`, L95, raises ValueError for an intent outside the four and ProductNotSupportedError when the broker is not mapped or the code is empty, docstring L106-109; the INTERPRETATION that the same resolver resolved the same intent in `_persist_entry_orders`, OP L4661, covers both classes, so (c) still fails and the latent basis holds)
@@ END

@@ OP
target: FP-06
ref: AU1 check A, FP-06 (1); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
L2858-2860
@@ NEW
L2860-2861
@@ END

@@ OP
target: FP-06
ref: AU1 check A, FP-06 (2) to (4); RESOLUTION 6 (AU1)
kind: ADD
pos: after
@@ FIND
**Intended behaviour and source:**
@@ NEW
 Added at check (AU1 check A, FP-06 (2) to (4); RESOLUTION 6 (AU1)): AU1C-IS-003 (OP L176-199, OP-EF2a to OP-EF2c, "EF-2 (locked 2026-04-19, Phase E.6)"), the entry-side rule for the same failure: cleanup "1. Pop any _fill_map entries this trade added pre-raise. 2. untrack() every successfully-tracked leg ... 4. Delegate to _handle_placement_failure (BL-8 helper): cancel broker orders + mark trade FAILED + release reservation" and OP-EF2b "Does NOT fire kill_switch.hard_kill ... This is "protocol-only failure" class per OP-BL8e; hard_kill is reserved for DB/broker drift scenarios"; OP L3045-3046 ("Symmetric to the place() flow above") points to that flow; these are entry-side and older than the exit-side texts, a further (stale, entry-side) conflicting source, not a replacement. OP-EF2c (OP L195-199: "Trigger today is near-impossible (new_order_id uses UUID4, collision probability ~0)") is a HISTORICAL source on the occurrence that the record calls "not established", which stands (a source's expectation is not a runtime fact). AU1C-IS-011 (forensics L141-143: "HARD_KILL is now the terminal for the genuinely-unprotectable case (SL cannot be placed) and for DB/broker-drift") is a source for the kill on these routes. (added at check: AU1 check A, FP-06; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: FP-07
ref: AU1 check A, FP-07; RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
the kill's record names a method and a protocol that did not fire it on six of the ten calls
@@ NEW
the kill's record names a method and a protocol that did not fire it on the four CO calls (L3219, L3229, L3268, L3305), which are reached only on a wiring that selects CO_PLUS_TGT (FP-18), so the label part is latent; the SL-only helper's two calls (L2579, L2611) are on the LIMIT_TRIPLE route and `_persist_sl_only_protected`'s only caller is `_place_limit_triple_exits` (OP L2962), so their protocol and `triggered_by` are right
@@ END

@@ OP
target: FP-07
ref: AU1 check A, FP-07; RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
the kill's recorded reason and source (audit trail) are wrong for six calls, and the stated rationale (position already flat) is false for nine
@@ NEW
the kill's recorded reason and source (audit trail) are wrong for the four CO calls (that label part latent: reached only on a CO_PLUS_TGT wiring), and the docstring's rationale ("callers now run _emergency_market_exit BEFORE this", position already flat) is false for nine of ten calls, with no latent word for the persist and tracking routes (L2611, L3042, L3101)
@@ END

@@ OP
target: FP-09
ref: AU1 check A, FP-09; RESOLUTION 3.2
kind: ADD
pos: after
@@ FIND
**Actual behaviour and effective value:**
@@ NEW
 FACT (added at check: AU1 check A, FP-09; RESOLUTION 3.2, 6 (AU1)): the TypeError leaves `_place_co_tgt_exit` into whichever of the three handlers called it — `_handle_entry_fill` (L2165) / `_on_order_filled`, `_on_order_partially_terminated` (L1890; the PARTIAL FILL alert block L1898-1912 is then skipped) or `_on_order_status_changed` (L2080) — then the bus (core/events.py L300-345, EventDispatchError L338-345); the draft named route (a) only.
@@ END

@@ OP
target: FP-11
ref: AU1 check A, FP-11; RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
L94-97
@@ NEW
L93-96 (`tgt_broker_order_id` L93, `tgt_internal_id` L94, `tgt_price` L95, `tgt_placed: bool = True` L96)
@@ END

@@ OP
target: FP-16
ref: AU1 check A, FP-16; RESOLUTION 4, 5.6, 6 (AU1): the check's "static part separated as proposed FP-41" read as "static part counted in LC-05"
kind: CORRECT
@@ FIND
and no defect is demonstrated by P1's code alone, since the backstop lies outside AU1
@@ NEW
and the UNKNOWN concerns what then protects the position (the backstop lies outside AU1); the static weakness that P1's code does demonstrate — the post-restart fill of OP's own ENTRY row discarded at OP L1778-1780 with no log at any level, under a comment that describes the branch as "Not our trade (could be from another component or already handled)" (L1779; route (b) L1814 "Not our trade or already handled"), while the trade and its ENTRY row are OP's and unhandled and OP's own texts call a live position without SL "a capital-protection breach" (OP L2852-2853) — is counted once, in LC-05 (FP-41's finding, not a separate record); the only other production subscriber of OrderFilled is orders/slippage_recorder.py L113 (records slippage; no protection)
@@ END

@@ OP
target: FP-16
ref: AU1 check A, FP-16; RESOLUTION 4, 12 item 2
kind: POINTER
pos: after
@@ FIND
P1-S159 (p); Q1 (a), (d); Q7;
@@ NEW
 pointer to LC-05 (FP-41's evidence and finding, counted once there; the ID FP-41 retired) (added at check: AU1 check A, FP-16; RESOLUTION 4, 12 item 2);
@@ END

@@ OP
target: FP-19
ref: AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1)
kind: ADD
pos: after
@@ FIND
**Intended behaviour and source:**
@@ NEW
 Added at check (AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1)): (1) OPC4, CO L30-35 (AU1C-IS-001): "If TGT fails after CO: log ERROR (position at risk, no TGT); return success=False surfacing the CO broker_order_id via entry_broker_order_id so the caller (OrderPlacer, BL-8) can cancel the live CO" — an entry-time rule (no kill), which OP-LM3's CO line calls "identical"; (2) OP-BL8e/OP-BL8f, OP L77-87 (AU1C-IS-002; AU1-IS-043 was cited only for FP-05): "CoPlusTgt soft failures (CO live, TGT dead) do NOT fire hard_kill" (L79-80) and "CoPlusTgt soft-failure path (success=False with CO live) now passes the live broker_order_ids to _handle_placement_failure so the CO is cancelled" (L82-86) — entry-time texts that treat a dead CO target without a kill; (3) the 2026-07-22 texts already in the draft but not used here: forensics document L140-143 (AU1C-IS-011: "HARD_KILL is now the terminal for the genuinely-unprotectable case (SL cannot be placed) and for DB/broker-drift — not the immediate response to any rejection"), which conflicts with the CO kill on a target rejection, and the OP-NS5 update OP L152-157 (AU1-IS-007: the kill "RETAINED ... as an ANOMALY CIRCUIT-BREAKER" on "an exit-placement rejection"), which supports it; neither names the CO route; (4) the field-name evidence for reading (2): `success` is a field of EntryResult (orders/entry_engine.py L57) and not of ExitLegsResult (LIM L88-109), and CO.execute today returns exactly `EntryResult(success=True, ..., tgt_broker_order_id="")` with the target deferred (CO L155-165). Both readings stay tenable; the result, the latent basis and Q-05 stand.
@@ END

@@ OP
target: FP-36
ref: AU1 check A, FP-36; RESOLUTION 2.1
kind: ADD
pos: after
scope: FP-19
@@ FIND
(section 8, Q-05).
@@ NEW


##### FP-36 — Placement under the hard kill: after a commit or record failure each handler continues to the protective call and P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) the SL and TGT are placed, although the adjacent comment says "nothing new can be placed" and the kill's texts say it blocks all orders (ISSUE, with a MATCH part) (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1)

- **Area and flow:** A10 AL-15, A11 side: after a commit or record failure each handler continues to the protective call; P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) the first protection is still placed for the open position; the same holds for any entry that fills while a hard kill is already active.
- **Issue category:** Intended against actual (the adjacent comment and the kill's texts against P1's placement); Flow and state; consistency across components (the TGT retry path and OP's entry path consult the kill). Examined also: failure handling (the continuation), weakness.
- **Intended behaviour and source:** MATCH part: AU1-IS-038 (OP L2094-2096: "Exceptions in commit_to_used / record_entry_fill are logged but not re-raised: the trade is open at the broker; the reconciler is the backstop for capital/DB drift"; OP L1863: "commit_to_used has already fired hard_kill (BL-4)"); AU1-IS-026 (OP-NS2, OP L123-124: "commit-first so capital accounting matches broker truth even if exits placement raises"); A10 AL-15 (the continuation). ISSUE part: the cited comment OP L2129-2135 read in full: "commit_to_used has already fired kill_switch.hard_kill before re-raising, so the system is halting new orders and cancelling in-flight ones. ... the "continue" below is effectively a wind-down -- nothing new can be placed. DB recording of the fill still proceeds" (the draft quoted only the last sentence); the kill switch's own texts (A13's file; AU1C-IS-006): `is_active` docstring capital/kill_switch.py L512-516 ("intent="exit" -> True only for HARD_KILL (soft_kill allows exits)"), `hard_kill` docstring L694-698 ("Activate HARD_KILL: block ALL orders ... is_active() blocks new orders the instant the caller regains control") and the module docstring L6 ("HARD_KILL (block ALL orders"); A10 AL-15 hands this point to A11 and A13 ("Whether the hard kill blocks the protective placement that follows is A13's and A11's (the comment's "nothing new can be placed")", A10_AUDIT_2026-12-09.md L1824, L1843). No source found says the first protection is to be placed under a hard kill; the M-C8 texts (capital/kill_switch.py L700-704 and L1223-1226, "hard_kill returns immediately; the fill/commit path is not blocked"; docs/audit/mc8_async_hardkill_16jul2026.md L26-37) concern the caller's thread not waiting for the flatten, not order permission, and neither support nor exclude the placement. All HISTORICAL.
- **Actual code path:** commit failures logged and swallowed on all three routes: route (a) OP L2116-2171 (L2117-2135); route (b) OP L1847-1896 (commit at L1849; comment L1863); route (c) OP L2038-2086 (commit at L2040); the handler continues to record and to the protective call; no kill-state read in P1's methods (OP L2825-3328: only the docstring mentions at L2853, L3150), nor in FEE, LIM or the adapter's `place_order`; the TGT retry consults the kill (orders/tgt_retry_manager.py L272-276, P2's), as does OP's own entry path (`is_active("entry")` at OP L1050 and L1335; "Last-Mile Gaps (locked 2026-04-16)" text OP L37-39; A10's, cited).
- **Actual behaviour and effective value:** FACT: after a HARD_KILL fired by `commit_to_used`, the SL and TGT (exit orders) are placed without consulting `is_active("exit")`. INTERPRETATION: the kill's flatten runs on its own thread (capital/kill_switch.py L1193-1201) and cancels each trade's resting exits once, from the orders table, before flattening (L1855-1858); legs that P1 inserts after that step would not be cancelled by it and could survive the flatten (FIX-190 Bug E's stated invariant); timing UNKNOWN / NOT ESTABLISHED.
- **Evidence and reasoning:** P1-S015, P1-S016, P1-S147 (lead: A10 AL-15); the facts re-proved by the check (AU1 check A, FP-36) and by Claude's resolution (RESOLUTION 2.1: KS L509-522, KS L694-698, OP L2129-2135, TRM L272-276).
- **Result and classification:** ISSUE, with a MATCH part (the continuation itself, as OP L2094-2096, OP-NS2 L121-124 and A10 AL-15 state). FACT (the routes, the absent kill-state read); HISTORICAL (the sources); INTERPRETATION (the flatten ordering). Basis: intended against actual: the adjacent comment and the kill's texts state that nothing new / no exit order can be placed under HARD_KILL, while P1 places both legs; inconsistency with the retry path. KNOWN DEFECT: not considered: (a) fails (no kill-state check at P1's placement). (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1)
- **Severity or impact:** no latent word (needs a hard kill active at the fill, an operating condition, not an input, configuration value, switch setting, wiring or server answer); not minor (protective orders placed during a kill; possible orphan exits after the flatten; recovery).
- **Owner:** A11 (P1's placement under a kill); A13 (KS6 semantics, the flatten and its resting-exit cancel: contract and consequence cited, not decided; whether a hard kill is meant to block protective orders, and the flatten's cancel order, stay A13's subject: pointer only); A10 (the continuation, AL-15 unchanged); A09 (BL-4, cited).
- **Cross-reference:** B-097 (L1-097, A10 AL-15; A10 AUDIT L1824, L1843); FP-12 (the record-failure consequence for the retry flag); FP-21; FP-22.
- **Depends on:** none.
- **Rama:** intent on whether the first protection is to be placed while a hard kill is active would be needed (section 8, Q-06; not asked).
- **Draft wording (the writer's MATCH row in draft section 4):** «FP-36 | A10 AL-15, A11 side: after a commit or record failure each handler continues to the protective call; P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) the first protection is still placed for the open position | AU1-IS-038 (OP L2094-2096: "Exceptions in commit_to_used / record_entry_fill are logged but not re-raised: the trade is open at the broker; the reconciler is the backstop"; OP L2129-2135: "DB recording of the fill still proceeds so the trade row matches broker truth"; OP L1863); AU1-IS-026 (OP-NS2, OP L123-124: "commit-first so capital accounting matches broker truth even if exits placement raises") | route (a) OP L2116-2171; route (b) OP L1847-1896 (commit at L1849); route (c) OP L2038-2086 (commit at L2040); no kill-switch read in OP L2825-3126, L3128-3328 | P1-S015, P1-S016, P1-S147 | MATCH (the record-failure consequence for the retry flag: FP-12; what the kill then does: A13's); failure handling, flow and state; owner A11 (the receiving side), A10 (the continuation); B-097 L1-097»
@@ END

@@ OP
target: FP-40
ref: AU1 check C, proposed FP-40; RESOLUTION 4
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 4. MATCH records
@@ NEWFILE AU1_CHECK/A11_AU1_AUDIT_CHECK.md 152-225
@@ SUB ##### proposed FP-40 — => ##### FP-40 —
@@ SUB although the SL may be working with no row (ISSUE) => although the SL may be working with no row (ISSUE) (added at check: AU1 check C, proposed FP-40; RESOLUTION 4)
@@ END

@@ OP
target: FP-36
ref: AU1 check A, FP-36; RESOLUTION 2.1, 8.6
kind: MOVE
find: scope
mark: none
@@ NEW
@@ END

@@ OP
target: FP-20
ref: AU1 check A, FP-20 (1), (2); RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
Earlier, replaced: AU1-IS-001 (OPL3, LIM L32-35: "If TGT fails after SL: SL still stands; raise"); AU1-IS-002 (LIM L294-298); AU1-IS-005 (OP L2849-2857, "NO SL")
@@ NEW
Earlier, replaced (by LIM L80-86, FIX-190 Bug C, which describes the raise as former behaviour of the same subject, and by the subject identity with the 2026-07-22 notes; AU1-IS-004 and AU1-IS-042 name OP-LM3, not OPL3 or the place_exits docstring, which are undated): AU1-IS-001 (OPL3, LIM L32-35: "If TGT fails after SL: SL still stands; raise"); AU1-IS-002 (LIM L294-298). Not replaced: AU1-IS-005 (OP L2849-2857: "NO SL" at OP L2852-2853 still describes the SL-leg raise, FP-24, and L2857-2859 still describes any raise, FP-01)
@@ END

@@ OP
target: FP-20
ref: AU1 check A, FP-20 (1), (3); RESOLUTION 4, 6 (AU1)
kind: CORRECT
@@ FIND
MATCH with a recorded conflict (later-dated sources name and replace the raise texts)
@@ NEW
MATCH with a recorded conflict (the raise texts are replaced by LIM L80-86 and the subject identity; narrowed: a BrokerTimeoutError at the target call is a BrokerError and takes this SL-only route, "TGT rejected", retry flagged, although the target's broker state is unknown: FP-40)
@@ END

@@ OP
target: FP-22
ref: AU1 check A, FP-22; RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
a second delivery for the same id finds no row and returns
@@ NEW
a second delivery for the same id finds no row and returns; route (a) reads with `get` at its guard (OP L1775-1780) and `_handle_entry_fill` pops later without testing the result (OP L2098-2100, P1-S018), using the entry from the earlier `get`, so the docstring's "pops from _fill_map atomically, so OrderPartiallyTerminated and OrderFilled cannot double-process" (L1806-1807) holds for deliveries that do not interleave; an OrderFilled whose `get` precedes route (b)'s or (c)'s pop would also proceed (the occurrence stays UNKNOWN, P1-S158 (1), (2))
@@ END

@@ OP
target: FP-24
ref: AU1 check A, FP-24; RESOLUTION 4, 6 (AU1)
kind: CORRECT
@@ FIND
MATCH; failure handling, flow and state; owner A11 (files A10's), A13 (kill: call)
@@ NEW
MATCH (narrowed: a BrokerTimeoutError at the SL call, broker/zerodha_adapter.py L307-311, L325-327, a BrokerError, core/exceptions.py L215, takes the same route although the SL may have reached the broker; the emergency exit's Bug E cancel reads only orders rows, OP L3831-3858, so a live SL with no row would not be cancelled: FP-40); failure handling, flow and state; owner A11 (files A10's), A13 (kill: call)
@@ END

@@ OP
target: FP-28
ref: AU1 check A, FP-28; RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
AU1-IS-005 (OP L2858-2860:
@@ NEW
AU1-IS-005 (OP L2860-2861:
@@ END

@@ OP
target: A-019
ref: AU1 check B, A-019; RESOLUTION 4, 6 (AU1)
kind: CORRECT
@@ FIND
two later-dated sources not cited by the STUDY replace the raise texts and name the earlier one (docs/locked_decisions.yaml L669-675, "[SUPERSEDED 2026-07-22, doc-only]", naming OP-LM3; OP L48-52 "[REFINED 2026-07-22, doc-only]")
@@ NEW
the raise texts (LIM's OPL3, L32-35, and the `place_exits` docstring, L295-298, both undated) are replaced by LIM L80-86 (FIX-190 Bug C: "the protocol no longer raises ... raising used to ...") and by the subject identity with two later-dated sources not cited by the STUDY, which name OP-LM3, not OPL3 or the docstring (docs/locked_decisions.yaml L669-675, "[SUPERSEDED 2026-07-22, doc-only]"; OP L48-52 "[REFINED 2026-07-22, doc-only]"); NARROWED: the BrokerTimeoutError sub-case of a target failure is FP-40
@@ END

@@ OP
target: A-019
ref: AU1 check B, A-019; RESOLUTION 6 (AU1)
kind: CORRECT
@@ FIND
OP's "NO SL" text is carried in FP-01, where a raise can follow an accepted SL
@@ NEW
OP's "NO SL" text (OP L2852-2853) still describes the SL-leg raise and is not replaced; it is carried in FP-01, where a raise can follow an accepted SL
@@ END

@@ OP
target: A-020
ref: AU1 check B, A-020; RESOLUTION 4, 6 (AU1)
kind: ADD
pos: after
@@ FIND
which holds no row for that SL, so neither reaches it
@@ NEW
; EXTENDED by FP-40: a BrokerTimeoutError at the SL call takes the same generic route (CRITICAL "position has no protection", emergency exit, kill) while the SL's broker state is unknown and it has no row; FP-01's intent cite is OP L2852-2859 (added at check: AU1 check B, A-020; RESOLUTION 4, 6 (AU1))
@@ END

@@ OP
target: A-034
ref: AU1 check B, A-034; RESOLUTION 4, 6 (AU1)
kind: CORRECT
@@ FIND
so such a fill reaches OP and is dropped at the pop (OP L1778-1780)
@@ NEW
so such a fill reaches OP and is dropped: route (a) reads with `get` (OP L1775-1776) and returns at L1778-1780 (routes (b) and (c) return after their pops at L1813-1815, L1945-1946); the silent drop under a comment that does not describe this case is a static ISSUE counted once in LC-05 (FP-41's finding; FP-16's UNKNOWN stands for what then protects the position)
@@ END

@@ OP
target: P1-S158 (2)
ref: AU1 check B, draft 2.2 row (2); RESOLUTION 6 (AU1)
kind: CORRECT
scope: lines:170-170
@@ FIND
the pop under the lock makes a second delivery return (OP L2098-2100; L1810-1815; L1942-1946)
@@ NEW
route (a)'s guard is the `get` at OP L1775-1780 and its pop at L2098-2100 is untested (P1-S018), so a second delivery returns only if it arrives after the first `_handle_entry_fill` popped the row (routes (b), (c): pops at L1810-1815, L1942-1946)
@@ END

@@ OP
target: B-097
ref: AU1 check B and E, B-097; RESOLUTION 2.1
kind: CORRECT
@@ FIND
FP-36 (MATCH)
@@ NEW
FP-36 (ISSUE, with a MATCH part: placement under HARD_KILL against the adjacent comment OP L2129-2135 and the kill switch's texts capital/kill_switch.py L6, L512-516, L694-698, AU1C-IS-006; A10's AL-15 classification, MATCH, owner and treatment unchanged)
@@ END

@@ OP
target: FH-01
ref: AU1 check B, FH-01; RESOLUTION 4
kind: ADD
pos: after
scope: lines:218-218
@@ FIND
FP-21; FP-05, FP-09, FP-14
@@ NEW
; the lookup-miss branches (OP L1778-1780, L1813-1815, L1945-1946: return with no log): LC-05 (FP-41's finding, counted once there; route (a)'s guard is the `get`, OP L1775-1780) (added at check: AU1 check B, FH-01; RESOLUTION 4)
@@ END

@@ OP
target: FH-06
ref: AU1 check B, FH-06; RESOLUTION 4
kind: ADD
pos: after
scope: lines:223-223
@@ FIND
FP-01, FP-02 (ISSUE)
@@ NEW
; FP-40 (ISSUE: the BrokerTimeoutError sub-cases of the placement call, the generic route for an SL timeout and the SL-only route for a target timeout) (added at check: AU1 check B, FH-06; RESOLUTION 4)
@@ END

@@ OP
target: FH-06
ref: AU1 check B, FH-06; RESOLUTION 4
kind: ADD
pos: after
scope: lines:225-225
@@ FIND
FP-20 (MATCH with a recorded conflict); FP-03
@@ NEW
 (FP-20 narrowed by FP-40) (added at check: AU1 check B, FH-06; RESOLUTION 4)
@@ END

@@ OP
target: FH-10
ref: AU1 check B, FH-10; RESOLUTION 4
kind: ADD
pos: after
scope: lines:240-240
@@ FIND
FP-24 (MATCH), FP-25 (MATCH)
@@ NEW
; FP-40 (a BrokerTimeoutError at the SL leg, treated as a rejection by `except BrokerError` at LIM L392) (added at check: AU1 check B, FH-10; RESOLUTION 4)
@@ END

@@ OP
target: FH-10
ref: AU1 check B, FH-10; RESOLUTION 4
kind: ADD
pos: after
scope: lines:241-241
@@ FIND
FP-20; FP-01, FP-02
@@ NEW
; FP-40 (a BrokerTimeoutError at the TGT leg, treated as a rejection by `except BrokerError` at LIM L475) (added at check: AU1 check B, FH-10; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 3.1
ref: AU1 check B, STUDY 3.1; RESOLUTION 2.1, 4
kind: ADD
pos: after
scope: sec:2.6
@@ FIND
| 3.1 The handoff receipt | FP-21, FP-22, FP-23, FP-14, FP-16, FP-18
@@ NEW
; LC-05 (FP-41's finding: the receiving side's silent lookup miss after a restart); FP-36 (the receipt after a commit failure under a hard kill; result changed to ISSUE) (added at check: AU1 check B, STUDY 3.1; RESOLUTION 2.1, 4)
@@ END

@@ OP
target: STUDY 3.3
ref: AU1 check B, STUDY 3.3; RESOLUTION 4
kind: ADD
pos: after
scope: sec:2.6
@@ FIND
FP-05, FP-08, FP-09, FP-19
@@ NEW
; FP-40 (BrokerTimeoutError at a protective leg) (added at check: AU1 check B, STUDY 3.3; RESOLUTION 4)
@@ END

@@ OP
target: STUDY 3.8
ref: AU1 check B, STUDY 3.8; RESOLUTION 2.1, 4
kind: ADD
pos: after
scope: sec:2.6
@@ FIND
| 3.8 Locks, threads, restart, errors, precision | FP-21, FP-29, FP-16, FP-01, FP-14, FP-04
@@ NEW
; FP-40 (errors: the timeout class); LC-05 (FP-41's finding: restart); FP-36 (threads: P1's placement concurrent with the kill's flatten thread; ISSUE after correction) (added at check: AU1 check B, STUDY 3.8; RESOLUTION 2.1, 4)
@@ END

@@ OP
target: STUDY 3.10
ref: AU1 check B, STUDY 3.10; RESOLUTION 2.1
kind: ADD
pos: after
scope: sec:2.6
@@ FIND
3.10 Inherited items and M1 records | 2.3
@@ NEW
 (B-097's record FP-36 now ISSUE, with a MATCH part) (added at check: AU1 check B, STUDY 3.10; RESOLUTION 2.1)
@@ END

@@ OP
target: section 5, A10 AL-15
ref: AU1 check F.5, A10 AL-15 (B-097); RESOLUTION 2.1
kind: CORRECT
scope: lines:1022-1022
@@ FIND
A11 adds that the protective call still runs and reads no kill-switch state
@@ NEW
A11 adds that the protective call still runs and reads no kill-switch state, and this is now an A11-side ISSUE (FP-36, result changed at check): placement under HARD_KILL against the adjacent comment (OP L2129-2135) and the kill's texts (AU1C-IS-006); the point A10 AL-15 hands to A11 and A13 (A10 AUDIT L1824, L1843) gets an A11-side answer; the kill's own consequence stays A13's
@@ END

@@ OP
target: section 5, A04
ref: AU1 check F.5, A04; RESOLUTION 4
kind: ADD
pos: before
scope: lines:1029-1029
@@ FIND
| FP-01, FP-02, FP-04, FP-06, FP-08, FP-09, FP-16, FP-29, FP-34 |
@@ NEW
; added: (1) FP-40: the adapter's FAILED marking of the internal order on every SDK exception and its translation of network errors and timeouts to BrokerTimeoutError (broker/zerodha_adapter.py L307-311, L325-327, L655-661); A04 OA-08 and OA-20 (A04 RTR L60) cited unchanged; OIR A04-16 (Rama answered OPEN) cited, not answered; (2) LC-05 (FP-41's finding): the monitor's restart re-tracking of ENTRY rows (fact relied on) (added at check: AU1 check F.5, A04; RESOLUTION 4)
@@ END

@@ OP
target: section 5, A13
ref: AU1 check F.5, A13; RESOLUTION 2.1, 4
kind: ADD
pos: before
scope: lines:1030-1030
@@ FIND
| FP-01, FP-07, FP-19, FP-24, FP-36 |
@@ NEW
; added: (1) FP-36's handed point: the KS6 / HARD_KILL texts (L6, L512-516, L694-698) against P1's placement under a kill; the flatten thread (L1193-1201) and its single resting-exit cancel per trade (L1855-1858) against legs inserted later; A11 cites the contract and the consequence and decides nothing for A13; (2) FP-40: the same cancel cannot see an SL that timed out and has no row; (3) the TGT retry consults the kill (orders/tgt_retry_manager.py L272-276, P2's), cited for the inconsistency (added at check: AU1 check F.5, A13; RESOLUTION 2.1, 4)
@@ END

@@ OP
target: section 5, A12
ref: AU1 check F.5, A12; RESOLUTION 4
kind: ADD
pos: before
scope: lines:1031-1031
@@ FIND
| FP-06, FP-10, FP-16 |
@@ NEW
; added: (1) FP-40: the reconciler's STATE_UNKNOWN classifier for a timed-out placement (orders/order_reconciler.py L2745-2755, L2768-2770; A12's; cited as a later-dated HISTORICAL source, AU1C-IS-007); (2) LC-05 (FP-41's finding): the reconciler's adoption, as for FP-16 (added at check: AU1 check F.5, A12; RESOLUTION 4)
@@ END

@@ OP
target: section 5, A02
ref: AU1 check F.5, A02; RESOLUTION 6 (AU1)
kind: ADD
pos: before
scope: lines:1033-1033
@@ FIND
| FP-10, FP-25 |
@@ NEW
; added: `tgt_retry.enabled` (config/system_config.yaml L486-487, A02's definition): FP-03's latent part cites its only read site (main.py L3153, TGTRetryManager), which P1's "TGT retry queued" verdict does not consult (added at check: AU1 check F.5, A02; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: section 5, AU2
ref: AU1 check F.5, AU2 (P2); RESOLUTION 2.1, 4
kind: ADD
pos: before
scope: lines:1037-1037
@@ FIND
| FP-02, FP-07, FP-08, FP-12, FP-37, FP-39 |
@@ NEW
; added: (1) FP-40: the TGT retry's guard reads orders rows (OP L432-434), so a timed-out but working target could be placed twice (a consequence only; P2's); the emergency exit's Bug E cancel reads orders rows (OP L3831-3858); (2) FP-36: the TGT retry checks `is_active("exit")` (orders/tgt_retry_manager.py L272-276); first protection does not; (3) FP-03: TGTRetryManager's own `enabled` flag (main.py L3153) (added at check: AU1 check F.5, AU2; RESOLUTION 2.1, 4)
@@ END

@@ OP
target: section 5, AU7
ref: AU1 check F.5, AU7 (P7); RESOLUTION 4
kind: ADD
pos: before
scope: lines:1041-1041
@@ FIND
| FP-16, FP-29 |
@@ NEW
; added: LC-05 (FP-41's finding: a post-restart ENTRY fill is dropped with no record); FP-16's UNKNOWN stays for AU7 to consolidate (Q7) (added at check: AU1 check F.5, AU7; RESOLUTION 4)
@@ END

@@ OP
target: CE-13
ref: AU1 check F.7, CE-13; RESOLUTION 6 (AU1)
kind: ADD
pos: after
scope: CE-13
@@ FIND
a missing CO target (OP-LM3's CO reading is contested, two readings)
@@ NEW
; placement under a hard kill (FP-36); an exit-leg timeout (FP-40) (added at check: AU1 check F.7, CE-13; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: CE-14, CE-15
ref: AU1 check F.7, proposed CE-14 and CE-15; RESOLUTION 6 (AU1)
kind: ADD
pos: after
scope: CE-13
@@ FIND
| FP-01, FP-04, FP-06, FP-07, FP-16, FP-19 |
@@ NEW

| CE-14 | Whether a timed-out exit order (SL or TGT) reached the broker (FP-40) (added at check: AU1 check F.7, proposed CE-14; RESOLUTION 6 (AU1)) | A runtime and broker fact; A04's contract (OA-08, OA-20) is cited unchanged | FP-40 |
| CE-15 | The order of the hard kill's flatten against P1's later insert of the exit rows (FP-36) (added at check: AU1 check F.7, proposed CE-15; RESOLUTION 6 (AU1)) | The flatten runs on its own thread (capital/kill_switch.py L1193-1201) and cancels each trade's resting exits once, from the orders table (L1855-1858); whether P1's legs are inserted before or after that step is a runtime ordering | FP-36 |
@@ END

@@ OP
target: Q-06, Q-07
ref: AU1 check F.8, proposed Q-06 and Q-07; RESOLUTION 9.2
kind: ADD
pos: after
scope: Q-05
@@ FIND
as a missed target with the stop still protecting? | FP-19 |
@@ NEW

| Q-06 | If the system has already stopped trading with a hard kill when an entry fill arrives (for example because recording the capital commitment failed), was the stop-loss and target for that position still meant to be placed, or was the kill meant to block them and leave the position to the kill's own flatten? (added at check: AU1 check F.8, proposed Q-06; RESOLUTION 9.2; not asked) | FP-36 |
| Q-07 | When placing a stop-loss or a target order times out, so that the system does not know whether the broker received it, was that meant to be handled like a rejection (today: flatten and stop trading for the stop-loss; mark the target for retry), or as an unknown outcome to be checked with the broker first? This is distinct from OIR A04-16, which asks about the order's own record; A04-16 stays OPEN (Rama answered OPEN) and is not repeated, answered or changed. (added at check: AU1 check F.8, proposed Q-07; RESOLUTION 9.2; not asked) | FP-40 |
@@ END

@@ OP
target: AU1-IS-004
ref: AU1 check D and F.9, AU1-IS-004; RESOLUTION 6 (AU1)
kind: ADD
pos: after
scope: AU1-IS-004
@@ FIND
(CO_PLUS_TGT TGT L687-688)
@@ NEW
 — L669 names "the decision below", which is OP-LM3 (L676), not OPL3 or the place_exits docstring (added at check: AU1 check D and F.9, AU1-IS-004; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: AU1-IS-005
ref: AU1 check D and F.9, AU1-IS-005; RESOLUTION 6 (AU1)
kind: CORRECT
scope: AU1-IS-005
@@ FIND
L2852-2857:
@@ NEW
L2852-2856:
@@ END

@@ OP
target: AU1-IS-005
ref: AU1 check D and F.9, AU1-IS-005; RESOLUTION 6 (AU1)
kind: CORRECT
scope: AU1-IS-005
@@ FIND
L2858-2860: "TGT succeeded after SL failure is not possible
@@ NEW
L2857-2859: "TGT succeeded after SL failure is not possible
@@ END

@@ OP
target: AU1-IS-007
ref: AU1 check D and F.9, AU1-IS-007; RESOLUTION 6 (AU1)
kind: ADD
pos: after
scope: AU1-IS-007
@@ FIND
FP-07, FP-16, FP-24, FP-27
@@ NEW
, FP-19 (the OP-NS5 update L152-157 supports the CO kill on a target rejection) (added at check: AU1 check D and F.9, AU1-IS-007; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: AU1-IS-009
ref: AU1 check F.9, AU1-IS-009; RESOLUTION 6 (AU1)
kind: ADD
pos: before
scope: AU1-IS-009
@@ FIND
| FP-01, FP-07 |
@@ NEW
(L141-143, AU1C-IS-011, bear on FP-06, FP-07 and FP-19 and are not quoted here) (added at check: AU1 check F.9, AU1-IS-009; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: AU1-IS-015
ref: AU1 check F.9, AU1-IS-015; RESOLUTION 6 (AU1)
kind: ADD
pos: after
scope: AU1-IS-015
@@ FIND
| FP-03, FP-33
@@ NEW
, FP-04 (the verdict's own text "verified = 1 (SL+TGT landed ok)"; AU1C-IS-010 withdrawn as a new source) (added at check: AU1 check F.9, AU1-IS-015; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: AU1-IS-037
ref: AU1 check D and F.9, AU1-IS-037; RESOLUTION 6 (AU1)
kind: CORRECT
scope: AU1-IS-037
@@ FIND
L83-84: "TGT rejected -> PARTIAL (SL stands), no raise -> caller never HARD_KILLs the book."
@@ NEW
L83-84: "No circuit data to clamp -> TGT rejected -> PARTIAL (SL stands), no raise -> caller never HARD_KILLs the book." (the omitted leading words state the test's condition, no band data)
@@ END

@@ OP
target: AU1-IS-038
ref: AU1 check D and F.9, AU1-IS-038; RESOLUTION 2.1, 6 (AU1)
kind: ADD
pos: before
scope: AU1-IS-038
@@ FIND
| FP-12, FP-36 |
@@ NEW
; omitted by the selection, L2129-2134: "commit_to_used has already fired kill_switch.hard_kill before re-raising, so the system is halting new orders and cancelling in-flight ones. ... the "continue" below is effectively a wind-down -- nothing new can be placed." (these words contradict FP-36's draft MATCH: FP-36's result changes) (added at check: AU1 check D and F.9, AU1-IS-038; RESOLUTION 2.1)
@@ END

@@ OP
target: AU1-IS-042
ref: AU1 check D and F.9, AU1-IS-042; RESOLUTION 6 (AU1)
kind: ADD
pos: before
scope: AU1-IS-042
@@ FIND
| FP-20 |
@@ NEW
(the text names OP-LM3, OP L51, and covers the empty-id case only; it is not a text naming OPL3) (added at check: AU1 check D and F.9, AU1-IS-042; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: AU1-IS-043
ref: AU1 check D and F.9, AU1-IS-043; RESOLUTION 6 (AU1)
kind: ADD
pos: after
scope: AU1-IS-043
@@ FIND
| FP-05
@@ NEW
, FP-19, FP-07 (the CO sentence at L79-80, AU1C-IS-002) (added at check: AU1 check D and F.9, AU1-IS-043; RESOLUTION 6 (AU1))
@@ END

@@ OP
target: section 6 totals (records)
ref: RESOLUTION 13; recomputed at assembly
kind: CORRECT
mark: resolution
scope: sec:6
@@ FIND
**Records by result (39 records, FP-01 to FP-39; no ID reused or renumbered)**
@@ NEW
**Records by result (40 records: FP-01 to FP-40; FP-41 retired, never a record, its finding counted in LC-05; no ID reused or renumbered; counted by tools/counts.py over the assembled section 5)**
@@ END

@@ OP
target: section 6 totals (ISSUE row)
ref: RESOLUTION 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| ISSUE | 18 | FP-01 to FP-15, FP-17, FP-18, FP-19 (of which "ISSUE with MATCH part(s)", counted as ISSUE: FP-04, FP-08, FP-11, FP-17) |
@@ NEW
| ISSUE | 20 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «18») | FP-01 to FP-15, FP-17, FP-18, FP-19, FP-36 (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1), FP-40 (added at check: AU1 check C, proposed FP-40; RESOLUTION 4) (of which "ISSUE with MATCH part(s)", counted as ISSUE: FP-04, FP-08, FP-11, FP-17, FP-36) |
@@ END

@@ OP
target: section 6 totals (MATCH row)
ref: RESOLUTION 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| MATCH | 20 | FP-20 to FP-39 (of which "MATCH with a recorded conflict": FP-20) |
| Total | 39 | |
@@ NEW
| MATCH | 19 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «20») | FP-20 to FP-35, FP-37 to FP-39 (of which "MATCH with a recorded conflict": FP-20, its basis corrected at check: AU1 check A, FP-20) |
| Total | 40 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «39») | |
@@ END

@@ OP
target: section 6 totals (KNOWN DEFECT considered)
ref: RESOLUTION 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
FP-17, derivation part ((c) fails);
  FP-19 ((b) fails).
@@ NEW
 Added: FP-40 ((a) holds for the SL sub-case and fails for the TGT sub-case; (b) fails): 13 with FP-17 counted in both lists, 12 records by tools/counts.py (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(12)»).
@@ END

@@ OP
target: section 6 totals (KNOWN DEFECT not considered)
ref: RESOLUTION 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
FP-17, docstring part; FP-18.
@@ NEW
 Added: FP-36 (no kill-state check at P1's placement): 8 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(7)»; AU1 check F.6).
@@ END

@@ OP
target: section 6 totals (latent)
ref: RESOLUTION 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
FP-14, FP-15,
  FP-17, FP-19.
@@ NEW
 Added: FP-07 (the label part at the four CO calls, reached only on a CO_PLUS_TGT wiring) and FP-40 (sub-case (iii), CO): 12 records (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(10 records)»; AU1 check F.6).
@@ END

@@ OP
target: section 6 totals (not minor)
ref: RESOLUTION 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
FP-04, FP-06, FP-07, FP-08,
  FP-12, FP-13, FP-18.
@@ NEW
 FP-07's entry is now its docstring part; added: FP-36; FP-40 (sub-cases (i), (ii)) (corrected at resolution: RESOLUTION 13; recomputed at assembly; AU1 check F.6).
@@ END

@@ OP
target: section 9 (sources added at the check)
ref: AU1 check D and F.9; RESOLUTION 6 (AU1)
kind: ADD
pos: after
scope: AU1-IS-055
@@ FIND
(release capital, close position)" | FP-38 |
@@ NEW


Sources added at the check (AU1 check, section D; all HISTORICAL legacy texts; their words and citing records are in the intent-sources file): AU1C-IS-001 (FP-19), AU1C-IS-002 (FP-19, FP-07), AU1C-IS-003 (FP-06), AU1C-IS-004 (FP-40; FP-20, FP-24 narrowed), AU1C-IS-005 (FP-40), AU1C-IS-006 (FP-36), AU1C-IS-007 (FP-40), AU1C-IS-008 (FP-04), AU1C-IS-009 (FP-03, FP-12), AU1C-IS-011 (FP-19, FP-06, FP-07), AU1C-IS-012 (FP-41's finding, now in LC-05); AU1C-IS-010 withdrawn by the check (retired; RESOLUTION 8.6). (added at check: AU1 check D; RESOLUTION 6 (AU1))
@@ END
