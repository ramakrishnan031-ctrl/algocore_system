@@ PLAIN START_LOG.md => the part's start log
@@ PLAIN PROGRESS_LOG.md => the part's progress log
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU7 => the writer's brief
@@ PLAIN /home/user/a11_audit_fieldwork only the twelve named part files => the fieldwork root folder only the twelve named part files

@@ OP
target: section 1.1 (process chronology)
ref: RESOLUTION 12 item 6; RESOLUTION 11 (Round 7)
kind: CORRECT
mark: resolution
scope: sec:1.1
@@ FIND
Recorded deviations (PROGRESS_LOG.md): in the first and third runs one composed shell command each began with an empty
interpreter call, which the environment blocked before anything ran (no effect; the work was redone by a clean
command); the first and third runs stopped on a context compaction and were resumed from the last saved point with every
pin and check repeated; no work was repeated and nothing unsaved was lost.
@@ NEW
Recorded deviations (Round 7, as RESOLUTION section 11 states them): W-1, in the first run, and W-2, in the writer's first resume (15:43 IST), one composed shell command each began with an empty interpreter call, which the environment blocked before anything ran (no effect; the work was redone by a clean command); W-3: eight MATCH records were saved in one save (Claude's finding at the Round 7 return checks); the runs stopped three times (two on a context compaction, one at an own-choice saved point) and were resumed three times from the last saved point with every pin and check repeated; no work was repeated and nothing unsaved was lost. The writer's logs stay outside the AUDIT.
@@ END

@@ OP
target: section 1.1 (code read, __main__)
ref: AU7 check F.11, O-03; AU7 check B.2, STUDY section 13 (2); RESOLUTION 6 (AU7)
kind: CORRECT
scope: sec:1.1
@@ FIND
`__main__` L4286-4293);
@@ NEW
`__main__` L4285-4293);
@@ END

@@ OP
target: section 1.3 (documents row)
ref: AU7 check D, correction 7; RESOLUTION 6 (AU7)
kind: CORRECT
scope: sec:1.3
@@ FIND
docs/SYSTEM_MAP.md L1075-1076 (AU7-IS-054:
@@ NEW
docs/SYSTEM_MAP.md L1075-1077 (AU7-IS-054:
@@ END

@@ OP
target: LC-01
ref: AU7 check A, LC-01 (3); AU7 check D, correction 2; RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
AU7-IS-001 (KS L1526-1532, M-C8, HISTORICAL):
@@ NEW
AU7-IS-001 (KS L1526-1531, M-C8, HISTORICAL; L1532 continues "(every decision is re-derived ..."):
@@ END

@@ OP
target: LC-01
ref: AU7 check A, LC-01 (2); AU7 check D, correction 1; AU7 check I, I-01; RESOLUTION 6 (AU7)
kind: ADD
pos: after
@@ FIND
AU7-IS-003 (SEM L350): "Mark the trade EXITING (mirror kill_switch.py:956-963)."
@@ NEW
 AU7-IS-003 is a STALE intent source: KS L954-964 at 970aabf is the KS9 persist-first docstring and a store transaction, not an EXITING write; the write it mirrors is now KS L1521-1557, and the conditional form there postdates the unconditional text SEM copied (added at check: AU7 check A, LC-01 (2); RESOLUTION 6 (AU7)).
@@ END

@@ OP
target: LC-01
ref: AU7 check A, LC-01 (1); RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
All three EXITING writers cite one fix (FIX-190);
@@ NEW
OP cites FIX-190 Bug A (OP L3818, L3958) and KS cites FIX-190 (KS L1522), but SEM's docstring cites no fix (it says "mirror kill_switch.py:956-963", SEM L350), and the schema comment AU7-IS-004 cites "FIX-179 (v29)" (core/schema.sql L155);
@@ END

@@ OP
target: LC-02
ref: AU7 check A, LC-02; RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
The OCO cancel skips every leg other than SL and TGT (OP L4524-4526) and terminal rows (L4527-4528).
@@ NEW
On the reached LIMIT_TRIPLE path (and for every non-CO trade) the OCO cancel skips every leg other than SL and TGT (OP L4524-4526) and terminal rows (L4527-4528); for a CO_PLUS_TGT trade OP L4520-4523 cancel the ENTRY row with variety 'co' even when COMPLETE, and the terminal-row skip (L4527-4528) applies only in the SL/TGT branch.
@@ END

@@ OP
target: LC-02
ref: RESOLUTION 4 (SB-45), 8.5
kind: CORRECT
mark: resolution
@@ FIND
proposed SB-45 (AU3 check; unresolved);
@@ NEW
SB-45 (AU3; proposed at the AU3 check and adopted as a record);
@@ END

@@ OP
target: LC-04
ref: AU7 check A, LC-04; RESOLUTION 3.5, 6 (AU7)
kind: ADD
pos: after
@@ FIND
(a) fails (no mechanism handles a raise at L3976);
@@ NEW
 (b) not reached ((a) fails) (added at check: AU7 check A, LC-04; RESOLUTION 3.5, 6 (AU7));
@@ END

@@ OP
target: LC-05
ref: AU7 check A, LC-05 (1); RESOLUTION 5.6, 6 (AU7)
kind: CORRECT
@@ FIND
- **Issue category (and categories examined):** intended against actual (primary); flow and state; failure handling;
  consistency across components.
@@ NEW
- **Issue category (and categories examined):** failure handling / weakness (primary); flow and state; consistency across components; intended against actual (examined: AU7-IS-012 states the purpose of the exit-leg columns and is not an intent source for an ENTRY fill).
@@ END

@@ OP
target: LC-05
ref: AU7 check A, LC-05 (3); AU7 check H, H-1; RESOLUTION 4 (FP-41), 5.6, 8.5
kind: CORRECT
@@ FIND
proposed FP-41 (AU1 check; unresolved), whose subject this record
  overlaps: the facts above were established from the code by this writer.
@@ NEW
FP-41 (proposed at the AU1 check; not adopted as a separate record: its finding is the same static finding as this record's and is counted once, here; the ID FP-41 is retired and not reused, RESOLUTION 4, 5.6, 8.5, 8.6): the facts above were established from the code by this writer, and FP-41's own evidence is added: route (b), OP L1810-1815 ("Not our trade or already handled"), with no log at any level, and the only other production subscriber of OrderFilled, orders/slippage_recorder.py L113, which records slippage and gives no protection.
@@ END

@@ OP
target: LC-05
ref: AU7 check A, LC-05 (1); AU7 check D, AU7C-IS-008, AU7C-IS-009; RESOLUTION 5.6, 6 (AU7)
kind: CORRECT
@@ FIND
- **Result and classification:** ISSUE (intended against actual: the silent post-restart dispatch failure that
  AU7-IS-012 names for exit legs occurs for an ENTRY leg, under a comment that describes another case), with the
  protection of the position UNKNOWN / NOT ESTABLISHED.
@@ NEW
- **Result and classification:** ISSUE, on (i) a weakness the code itself demonstrates (OP's own ENTRY fill is discarded with no log at any level, under a comment, OP L1779, that describes another case) and (ii) a conflict between sources that the code resolves one way: OP's failure-policy text "position is live with NO SL. This is a capital-protection breach" (OP L2852-2853, AU7C-IS-008) against FH-37's deliberate ENTRY skip (OP L790-794, AU7C-IS-009); primary category failure handling / weakness (AU7-IS-012 states the purpose of the exit-leg columns and is not an intent source for an ENTRY fill, so "intended against actual" is not the primary category), with the protection of the position UNKNOWN / NOT ESTABLISHED.
@@ END

@@ OP
target: LC-05
ref: AU7 check A, LC-05 (2); AU7 check G point 7; RESOLUTION 5.6, 6 (AU7)
kind: CORRECT
@@ FIND
- **Severity or impact:** latent (needs a stop without the entry cancel, or a failed cancel, while an ENTRY is
  working, then a fill after the restart); not minor (the detection and protection of an open position).
@@ NEW
- **Severity or impact:** latent for the failed entry-cancel branch only (a broker answer other than the established one); a stop that skips `_shutdown` (for example LC-04's route, or a kill signal outside SIGINT/SIGTERM, main.py L1575-1579) needs no non-committed input, configuration, switch, wiring or server answer, so "latent" does not apply to that branch; not minor (the detection and protection of an open position).
@@ END

@@ OP
target: LC-05
ref: AU7 check A, LC-05 (3); RESOLUTION 4 (FP-41), 5.6, 8.6
kind: CORRECT
mark: resolution
@@ FIND
- **Cross-reference:** FP-16; proposed FP-41 (AU1 check; unresolved);
@@ NEW
- **Cross-reference:** FP-16 (its cross-reference names LC-05); FP-41's finding, counted once in this record (FP-41 not adopted; ID retired);
@@ END

@@ OP
target: LC-06
ref: AU7 check A, LC-06 (1); AU7 check D, AU7C-IS-004, AU7C-IS-013; AU7 check H, H-6; RESOLUTION 5.8, 6 (AU7)
kind: CORRECT
@@ FIND
FACT: the stop order is the reverse of the start order for these workers
  (start: feed L3947, monitor L3960, reconciler L3961, STM L3976, TRM L3977), as AU7-IS-010 states: MATCH part.
@@ NEW
FACT: the stop order is the reverse of the start order for the feed, the monitor and the reconciler against the two managers (start: feed L3947, monitor L3960, reconciler L3961, STM L3976, TRM L3977), as AU7-IS-010 states: MATCH part; STM is started before TRM (L3976, L3977) and also stopped before TRM (L1753, L1758), so that pair is stopped in start order and the MATCH part stands for the other pairs only. The order in which `_shutdown` stops STM, the reconciler, the monitor and the feed is the one the MAIN15 module specification states (docs/web_claude/01_module_instructions/module_34_main.txt L299-317, AU7C-IS-004: "Clean shutdown order (reverse of start):" ... "5. smart_tgt.stop()" "6. order_reconciler.stop()" "7. order_monitor.stop()" "8. live_feed.disconnect()" ... "11. store.close()"); A01 C20 (A01_AUDIT_2026-11-05.md L391; IC-55 at L298; AU7C-IS-013) already records the "reverse of start" texts as a documentation mismatch (pointer; A01's record unchanged).
@@ END

@@ OP
target: LC-06
ref: AU7 check A, LC-06 (2); AU7 check D, AU7C-IS-004; RESOLUTION 3.5, 5.8, 6 (AU7)
kind: CORRECT
@@ FIND
- **Result and classification:** ISSUE (flow and state: work produced in the window is left for a process that may
  not keep it), with a MATCH part (the reverse order of AU7-IS-010). KNOWN DEFECT considered, not given: (a) fails
  for the follow-up work (no mechanism hands it on); (d) not established (MAIN15 states the order only).
@@ NEW
- **Result and classification:** ISSUE (flow and state: work produced in the window is left for a process that may not keep it); the ordering ISSUE rests on the weakness the code demonstrates (follow-up work produced in the shutdown window is not handed on), not on a difference from an intended order, since the MAIN15 specification states the stop order `_shutdown` runs (AU7C-IS-004); with a MATCH part (the reverse order of AU7-IS-010, for the pairs other than STM and TRM). KNOWN DEFECT considered, not given: (a) fails for the follow-up work (no mechanism hands it on); (b) not reached ((a) fails); (c) holds (a fill or an LTP-validation error in the window can arise at the committed configuration); (d) not established (MAIN15 states the order only; for the order itself (d) fails, AU7C-IS-004).
@@ END

@@ OP
target: LC-06
ref: AU7 check A.2, LC-06 (3) (supersedes the A row's change list); AU7 check H, H-4; RESOLUTION 5.8, 8.1, 9.1
kind: CORRECT
@@ FIND
- **Depends on:** none (the rate-limit route of the same window is LC-07, which depends on P7-S132).
@@ NEW
- **Depends on:** P7-S130 (OPEN FOR RAMA), for the queued-exit-retry clause as it affects a DELIVERY trade only (the record's INTERPRETATION that an exit retry queued in the window is left to the next process, where the exit-retry queue is lost, RQ-27, is for a DELIVERY trade the first case of P7-S130, STUDY L973); the ordering ISSUE and the MATCH part depend on none; the result does not turn on the open question; nothing is answered (the rate-limit route of the same window is LC-07, which depends on P7-S132).
@@ END

@@ OP
target: LC-08
ref: AU7 check A, LC-08; AU7 check D, AU7C-IS-011, correction 3; AU7 check H, H-7; AU7 check I, I-02; RESOLUTION 6 (AU7)
kind: ADD
pos: after
@@ FIND
is not what the relay code does (AU7-IS-020; A14's)
@@ NEW
: the watcher reads `.flag` sentinel files written by alerts/critical.py and sends each by SMTP e-mail, not to Telegram (scripts/alert_watcher.py L5-8, quoted words L7-8: "Finds .flag sentinel files written by alerts/critical.py, sends each via SMTP email", AU7C-IS-011), so AU7-IS-019 is wrong on the channel as well as on the source (added at check: AU7 check A, LC-08; AU7 check H, H-7; RESOLUTION 6 (AU7))
@@ END

@@ OP
target: LC-10
ref: AU7 check A, LC-10; RESOLUTION 3.5, 6 (AU7)
kind: ADD
pos: after
@@ FIND
(c) holds (the adopt is reached at start-up and on ORC's cycle)
@@ NEW
; (d) not reached ((b) not established) (added at check: AU7 check A, LC-10; RESOLUTION 3.5, 6 (AU7))
@@ END

@@ OP
target: LC-11
ref: AU7 check A, LC-11; AU7 check D, correction 5, AU7C-IS-010; AU7 check H, H-3; RESOLUTION 5.7
kind: CORRECT
@@ FIND
FACT: an A12-placed exit
  (EOD square-off, G5b SL, MIS auto-square-off) has no fill-map entry, so its fill closes nothing in A11 and the trade
  stays OPEN or EXITING until A12's CHECK1 writes CLOSED_MANUAL (lead P7-S046). MATCH part: the CLOSED_MANUAL route
  agrees with AU7-IS-026 and AU7-IS-027 (the texts say the fill map is not populated for A12's exits and CHECK1
  finalises).
@@ NEW
FACT: an A12-placed exit (EOD square-off, G5b SL, MIS auto-square-off) has no fill-map entry, so its fill closes nothing in A11 and the trade stays OPEN or EXITING until A12's CHECK1 writes CLOSED_MANUAL (lead P7-S046) (before a restart; after a restart such rows, if still non-terminal, are rehydrated into OP's fill map by FH-37 (OP L818-832, cited only): the EOD square-off's rows (orders/eod_squareoff.py L1336-1343, leg 'EOD', status 'OPEN'), A12's emergency close row (ORC L3098, leg "EOD") and G5b's recovery SL (ORC L3339-3350, `insert_order(... leg="SL" ...)`), so a later fill of such an order closes the trade through OP's exit-fill handler `_handle_exit_fill`, not through CHECK1: XF-48 as corrected by the AU4 check). MATCH part: the CLOSED_MANUAL route agrees with AU7-IS-026 and AU7-IS-027 (the texts say the fill map is not populated for A12's exits and CHECK1 finalises), before a restart: AU7-IS-027 (OP L403-404) is right for the live map before a restart only, and A12's own text says the EOD fill flow closes the trade (orders/eod_squareoff.py L11-13 and L37, AU7C-IS-010: "Publishes PositionClosed via order_monitor fill flow (not directly)."; "Does NOT call fund_manager on exit fills (order_monitor's flow)"), which contradicts AU7-IS-027 before a restart and agrees with it after one.
@@ END

@@ OP
target: LC-11
ref: AU7 check A, LC-11; AU7 check G point 1; RESOLUTION 5.7
kind: CORRECT
@@ FIND
XF-09 (as corrected) and
  XF-48 (AU4);
@@ NEW
XF-09 (as corrected) and XF-48 (AU4, as corrected by the AU4 check: the post-restart rehydration of A12's rows);
@@ END

@@ OP
target: LC-11
ref: AU7 check A, LC-11; RESOLUTION 5.7
kind: ADD
pos: after
@@ FIND
MATCH part (the CLOSED_MANUAL route for A12-placed exits
@@ NEW
, before a restart (added at check: AU7 check A, LC-11; RESOLUTION 5.7)
@@ END

@@ OP
target: LC-12
ref: AU7 check A, LC-12 (1); RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
the Decimal division then raises InvalidOperation.
@@ NEW
by Decimal semantics a finite value divided by Infinity is 0 with no signal, the quantize gives 0, and the multiplication `0 * Infinity` then raises InvalidOperation (PM L56 `(d_price / d_tick).quantize(...) * d_tick`; broker/slippage_engine.py L157 and the same form in `_round_down_to_tick`; checked by the checker on literals only; the AU3 check's corrected text of SB-18 says the same); with an infinite price the InvalidOperation arises at `.quantize`.
@@ END

@@ OP
target: LC-12
ref: AU7 check A, LC-12 (2); RESOLUTION 3.5, 6 (AU7)
kind: ADD
pos: after
@@ FIND
(c) not established (a non-finite cache value is not established at the committed set-up)
@@ NEW
; (d) not reached (added at check: AU7 check A, LC-12 (2); RESOLUTION 3.5, 6 (AU7))
@@ END

@@ OP
target: LC-12
ref: RESOLUTION 4 (SB-44), 8.5
kind: CORRECT
mark: resolution
@@ FIND
proposed SB-44 (AU3 check; unresolved); LC-13.
@@ NEW
SB-44 (AU3; proposed at the AU3 check and adopted as a record); LC-13.
@@ END

@@ OP
target: LC-13
ref: RESOLUTION 4 (XF-60, SB-44), 8.5, 12 item 2
kind: POINTER
pos: replace
mark: resolution
@@ FIND
proposed XF-60 (AU4 check; unresolved)
  and proposed SB-44 (AU3 check; unresolved) overlap this subject:
@@ NEW
XF-60 (AU4: SEM's flatten with an infinite LTP, `ltp > 0` being true for +inf, raises InvalidOperation in the price helper outside the place try; proposed at the AU4 check and adopted in AU4) and SB-44 (AU3; proposed at the AU3 check and adopted) overlap this subject: pointer to XF-60; the records share facts, not a finding, and each keeps its own subject (RESOLUTION 8.5);
@@ END

@@ OP
target: LC-13
ref: RESOLUTION 4 (XF-60, SB-44), 8.5, 12 item 2
kind: POINTER
pos: replace
mark: resolution
@@ FIND
proposed XF-60 and SB-44 (unresolved); LC-12.
@@ NEW
XF-60 (AU4) and SB-44 (AU3), both adopted (pointer to XF-60); LC-12.
@@ END

@@ OP
target: LC-14
ref: AU7 check A, LC-14; RESOLUTION 3.5, 6 (AU7)
kind: ADD
pos: after
@@ FIND
(c) fails for BEM, SBM, SEM (unreached)
@@ NEW
; (d) not reached ((b) fails on the reached path, (c) fails on the unreached ones) (added at check: AU7 check A, LC-14; RESOLUTION 3.5, 6 (AU7))
@@ END

@@ OP
target: LC-15
ref: AU7 check A, LC-15; RESOLUTION 3.5, 6 (AU7)
kind: ADD
pos: after
@@ FIND
(a) fails for the OP routes (no mechanism compares the sources);
@@ NEW
 (b) not reached ((a) fails for the OP routes) (added at check: AU7 check A, LC-15; RESOLUTION 3.5, 6 (AU7));
@@ END

@@ OP
target: LC-25
ref: AU7 check C, proposed LC-25; AU7 check H, H-2; RESOLUTION 4, 8.3, 9.2, 14 (Q3)
kind: ADD
pos: after
scope: LC-16
nl_before: 2
@@ FIND
released as delivery (question Q-08, section 8).
@@ NEWFILE AU7_CHECK/A11_AU7_AUDIT_CHECK.md 195-243
@@ SUB ##### proposed LC-25 — => ##### LC-25 —
@@ SUB (ISSUE; reach at the committed configuration NOT ESTABLISHED; KNOWN DEFECT considered, not given) => (ISSUE; reach at the committed configuration NOT ESTABLISHED; KNOWN DEFECT considered, not given) (added at check: AU7 check C, proposed LC-25; RESOLUTION 4)
@@ SUB see Section F, => see the AU7 check, section F,
@@ SUB committed route produces the case); (d) not reached. => committed route produces the case); (d) not reached. The committed route that would put a delivery trade in EXITING while its GTT is ACTIVE is NOT ESTABLISHED and is not asserted, so the record is never a KNOWN DEFECT on this evidence ("(c) not established", RESOLUTION 8.3). Adopted as an AU7 cross-part record and flagged for ChatGPT's review (RESOLUTION 4; RESOLUTION 14, Q3: adopted with every qualification); placed in AU7, not AU5, because it joins AU5's close with the EXITING writers of AU2 and AU4 (AU7 check H, H-2); GT-22 (AU5) carries a pointer to it (corrected at resolution: RESOLUTION 4, 12 item 2).
@@ SUB as a GTT exit. => as a GTT exit. Rama's intent stays with Rama; no question is drafted or asked on this record (RESOLUTION 9.2) (corrected at resolution: RESOLUTION 9.2).
@@ END

@@ OP
target: LC-17
ref: AU7 check A, LC-17; RESOLUTION 7.1
kind: CORRECT
@@ FIND
the non-test callers of `get_open_orders` are A04's (MON L122) and A12's (orders/mis_autosquareoff.py L628, L999; ORC L4108).
@@ NEW
the non-test callers of `get_open_orders` are A12's reconciler through `broker_orders_fn` (main.py L3134 binds `broker_orders_fn=broker_adapter.get_open_orders` into A12's OrderReconciler, used by CHECK6, CHECK9 and CHECK8 through `self._broker_orders_fn`, ORC L958, L985, L1992-1999) and directly at ORC L4108; A12's MIS auto square-off (orders/mis_autosquareoff.py L628 and L999, A12's file, index L156); and A04's monitor (MON L122, whose second-source check reaches the adapter through its cache); no A11 caller (RESOLUTION 7.1 completes the check's list).
@@ END

@@ OP
target: A-011
ref: AU7 check B, A-011; AU7 check C, missed item 1; RESOLUTION 5.7
kind: CORRECT
@@ FIND
with the A12-placed-exit part (CHECK1 CLOSED_MANUAL) depending on P7-S132 SQ1
@@ NEW
with the A12-placed-exit part (CHECK1 CLOSED_MANUAL, before a restart only: after a restart non-terminal A12 'EOD' and G5b 'SL' rows are rehydrated, FH-37, cited only, and close the trade through OP's exit-fill handler, XF-48 as corrected by the AU4 check) depending on P7-S132 SQ1
@@ END

@@ OP
target: A-015
ref: RESOLUTION 4 (XF-60), 8.5, 12 item 2
kind: POINTER
pos: after
@@ FIND
finds nothing in OP, FEE, LIM, CO, PM or the nine A11 files; LC-13
@@ NEW
; pointer to XF-60 (AU4: SEM's flatten with an infinite LTP raises InvalidOperation outside the place try; adopted in AU4; shared facts, not a shared finding) (corrected at resolution: RESOLUTION 4, 8.5, 12 item 2)
@@ END

@@ OP
target: C-08
ref: AU7 check B, C-08 (form note); RESOLUTION 2.4
kind: ADD
pos: after
@@ FIND
| pointer to SH-28 (AU6)
@@ NEW
, MATCH on the A11 side (result changed at check: AU6 check A, SH-28; RESOLUTION 2.4; A03 Q-22 and A03-37 stay as A03 records them) (added at check: AU7 check B, C-08; RESOLUTION 2.4)
@@ END

@@ OP
target: C-18
ref: AU7 check B, C-18; AU7 check G point 2; RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
pointer to SB-20 (AU3)
@@ NEW
pointer to SB-20 (AU3) for the volume-dependent trail and to SH-09 (AU6) for the shadow tracker's use of `bid` and `ask` (the OIR owner field names two A11 sides: "A11 (the shadow tracker's use of `bid` and `ask`)" (LF-12) and "A11 (the volume-dependent trail, switched off)" (CA-01))
@@ END

@@ OP
target: C-b1
ref: AU7 check B, C-b1; RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
EV-HO: "(false match; not an A11 handoff)"
@@ NEW
the slice's words (manifest section C): "(false match; not an A11 handoff)"; EV-HO L2598-2600 reads "FALSE MATCH: "A11" is the item label of ChatGPT's guide ... Not an A11 handoff."
@@ END

@@ OP
target: C-b2
ref: AU7 check B, C-b2; RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
EV-HO: "(reference only)"
@@ NEW
the slice's words (manifest section C): "(reference only)"; EV-HO L2601-2603 ends "Reference only (AL-03 is not on A10's A11 row)"
@@ END

@@ OP
target: C-b3
ref: AU7 check B, C-b3; RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
EV-HO: "(reference only)"
@@ NEW
the slice's words (manifest section C): "(reference only)"; EV-HO L2604-2605 "Reference only."
@@ END

@@ OP
target: C-b4
ref: AU7 check B, C-b4; RESOLUTION 6 (AU7)
kind: CORRECT
@@ FIND
EV-HO: "(reference only)"
@@ NEW
the slice's words (manifest section C): "(reference only)"; EV-HO L2606-2607 "Reference only."
@@ END

@@ OP
target: STUDY section 11 (2.6 row)
ref: RESOLUTION 4 (SH-57), 5.3
kind: CORRECT
mark: resolution
scope: sec:2.6
@@ FIND
Proposed SH-57 (AU6 check; unresolved): the facts are recorded in 2.6.2 row 2 without a result
@@ NEW
SH-57 (AU6; proposed at the AU6 check and adopted as a record, ISSUE, latent): the facts are recorded in 2.6.2 row 2 without a result of AU7's own
@@ END

@@ OP
target: 2.6.1 row 4 (STUDY section 10)
ref: AU7 check B, STUDY section 10 (2); AU7 check C, missed item 3; AU7 check D, AU7C-IS-006; RESOLUTION 6 (AU7)
kind: ADD
pos: after
scope: sec:2.6.1
@@ FIND
note stale (NI-12)
@@ NEW
; CG's own texts are stale against SYS L155 `delivery_enabled: true`: CG L111-112 "any call before the flip is an alarm (delivery_enabled=false today)" and CG L71-72 "dormant tripwire until the 4-Aug flip" (AU7C-IS-006; AU5 cites them as AU5-IS-002 under GT-33) (added at check: AU7 check B, STUDY section 10 (2); RESOLUTION 6 (AU7))
@@ END

@@ OP
target: 2.6.1 row 13 (STUDY section 10)
ref: AU7 check B, STUDY section 10 (1); AU7 check C, missed item 2; AU7 check D, AU7C-IS-005, correction 6; RESOLUTION 6 (AU7)
kind: CORRECT
scope: sec:2.6.1
@@ FIND
core/config_auditor.py L217-237 warns on co-enablement (no other code enforces it; both managers unreached)
@@ NEW
core/config_auditor.py's co-enablement finding is `Severity.BLOCK` (L231-237, BLOCK at L232), and main.py L3436-3443 enforces it: when `structure_exit_enabled is True` and an enabled strategy has `trailing_sl_enabled` true, `_main_locked` logs CRITICAL "q4c_structure_exit_trailing_sl_contradiction", closes the store and returns 3 before SEM is built (comment main.py L3428-3435, AU7C-IS-005), as SB-30 records; not reached at the committed values (SYS L634 false); both managers unreached
@@ END

@@ OP
target: 2.6.1 row 24 (STUDY section 10)
ref: AU7 check B, STUDY section 10 (3); AU7 check C, missed item 4; RESOLUTION 6 (AU7)
kind: ADD
pos: after
scope: sec:2.6.1
@@ FIND
TRM `market_hours_guard`, crash thresholds (lead P7-S069: TRM L66-68)
@@ NEW
; TRM's market window is the module constants `DEFAULT_MARKET_OPEN` 09:15 and `DEFAULT_MARKET_CLOSE` 15:30 (core/market_windows.py L25-26, used at TRM L287-288), not the configured `trading_hours` (SYS L27 onward) (added at check: AU7 check B, STUDY section 10 (3); RESOLUTION 6 (AU7))
@@ END

@@ OP
target: 2.6.1 row 24 (records)
ref: AU7 check B, STUDY section 10 (3); RESOLUTION 6 (AU7)
kind: ADD
pos: after
scope: sec:2.6.1
@@ FIND
LC-12 (tick literal), XF-07, SB-40, RQ-32
@@ NEW
, RQ-02 (TRM's market window) (added at check: AU7 check B, STUDY section 10 (3); RESOLUTION 6 (AU7))
@@ END

@@ OP
target: 2.6.2 row 2
ref: RESOLUTION 4 (SH-57), 5.3
kind: CORRECT
mark: resolution
scope: sec:2.6.2
@@ FIND
proposed SH-57 (AU6 check; unresolved): the facts only are recorded here
@@ NEW
SH-57 (AU6; adopted as a record, ISSUE, latent; RESOLUTION 5.3 proves the same consumer thread): the facts only are recorded here
@@ END

@@ OP
target: 2.6.3 (restart table, ENTRY leg row)
ref: RESOLUTION 4 (FP-41), 5.6
kind: CORRECT
mark: resolution
scope: sec:2.6.3
@@ FIND
proposed FP-41 (AU1 check; unresolved)
@@ NEW
FP-41's finding, counted once in LC-05 (FP-41 not adopted; ID retired)
@@ END

@@ OP
target: 2.6.4 row 7 (STUDY section 13)
ref: AU7 check B.2, STUDY section 13 (1) (supersedes the main row's CONFIRMED); AU7 check H, H-5; RESOLUTION 6 (AU7)
kind: CORRECT
scope: sec:2.6.4
@@ FIND
a broker-gather deferral alerts WARNING inside CGM itself (CGM L441-445)
@@ NEW
a broker-gather deferral alerts WARNING inside CGM itself for `reconcile()` (CGM `_gather` L436-445; return at L122-125), but not for the adoption prepass, whose own broker read logs ERROR and returns `["adopt_deferred:broker_unavailable"]` with no alert (CGM L173-177); its result is also discarded at ORC L705
@@ END

@@ OP
target: 2.6.4 row 7 (records)
ref: RESOLUTION 4 (GT-51), 5.2
kind: CORRECT
mark: resolution
scope: sec:2.6.4
@@ FIND
proposed GT-51 (AU5 check; unresolved) for the prepass's discarded labels
@@ NEW
GT-51 (AU5; adopted as a record) for the prepass's ERROR-only deferral and its discarded labels
@@ END

@@ OP
target: 2.6.4 row 12 (STUDY section 13)
ref: AU7 check B.2, STUDY section 13 (2); AU7 check F.11, O-03; RESOLUTION 6 (AU7)
kind: CORRECT
scope: sec:2.6.4
@@ FIND
`__main__` (main.py L4286-4293)
@@ NEW
`__main__` (main.py L4285-4293)
@@ END

@@ OP
target: 2.6.5 A12 row
ref: RESOLUTION 4 (GT-51), 5.2
kind: CORRECT
mark: resolution
scope: sec:2.6.5
@@ FIND
proposed GT-51 (AU5 check; unresolved)
@@ NEW
GT-51 (AU5; adopted as a record)
@@ END

@@ OP
target: section 5 (A03 row)
ref: AU7 check F.5, A03 (note); RESOLUTION 4 (LC-25)
kind: ADD
pos: after
scope: sec:5
@@ FIND
(LC-01, LC-14, LC-15, LC-19, LC-24)
@@ NEW
; the GTT close's trades predicate as consumed (SS L2433, `AND status IN ('OPEN', 'PARTIAL')`; LC-25) (added at check: AU7 check F.5, A03; RESOLUTION 4)
@@ END

@@ OP
target: section 5 (A12 row)
ref: AU7 check F.5, A12; RESOLUTION 4 (LC-25), 5.7
kind: ADD
pos: after
scope: sec:5
@@ FIND
CHECK4 and CHECK1 on A11 trades (LC-11)
@@ NEW
 (CHECK1 ends a trade that A12's exit closed before a restart only: after a restart, A12 'EOD' and G5b 'SL' rows still non-terminal are rehydrated by FH-37 and close the trade through OP's exit-fill handler, LC-11 as corrected), CHECK1 and the stuck-EXITING check ending an EXITING delivery trade whose GTT close was refused (LC-25) (added at check: AU7 check F.5, A12; RESOLUTION 4, 5.7)
@@ END

@@ OP
target: section 5 (A13 row)
ref: AU7 check F.5, A13 (note); AU7 check F.12, item 3; RESOLUTION 4 (LC-25)
kind: ADD
pos: after
scope: sec:5
@@ FIND
A13's conditional EXITING write as the comparison source (LC-01)
@@ NEW
; the hard kill's flatten skips a trade whose ENTRY product is CNC (capital/kill_switch.py L1748-1760, AU7C-IS-007), so it is no route to an EXITING delivery trade (LC-25, reach) (added at check: AU7 check F.5, A13; RESOLUTION 4)
@@ END

@@ OP
target: section 5 (A14 row)
ref: AU7 check F.5, A14 (note); AU7 check I, I-02; RESOLUTION 6 (AU7)
kind: ADD
pos: after
scope: sec:5
@@ FIND
Whether A11's logged-only failures reach the operator (LC-08; O-02)
@@ NEW
; the alert watcher relays `.flag` sentinel files by SMTP e-mail, not log lines to Telegram (AU7C-IS-011) (added at check: AU7 check F.5, A14; RESOLUTION 6 (AU7))
@@ END

@@ OP
target: section 6 totals (records to severity)
ref: AU7 check F.6; AU7 check H.1; RESOLUTION 4, 6 (AU7), 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| Records | 24 | LC-01 to LC-24; no ID reused or renumbered |
| ISSUE | 16 | LC-01 to LC-16; with MATCH parts: LC-01, LC-02, LC-03, LC-06, LC-08, LC-11, LC-12, LC-15; LC-16 is a conflict between sources that the code resolves one way; runtime parts kept UNKNOWN / NOT ESTABLISHED inside LC-02, LC-05, LC-07, LC-13, LC-15 |
@@ NEW
| Records | 25 (corrected at resolution: RESOLUTION 4, 13; recomputed at assembly; draft wording: «24») | LC-01 to LC-25 (LC-25 added at check: AU7 check C, proposed LC-25; RESOLUTION 4); no ID reused or renumbered; counted by tools/counts.py over the assembled section 11 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «LC-01 to LC-24; no ID reused or renumbered») |
| ISSUE | 17 (corrected at resolution: RESOLUTION 4, 13; recomputed at assembly; draft wording: «16») | LC-01 to LC-16 and LC-25; with MATCH parts: LC-01, LC-02, LC-03, LC-06, LC-08, LC-11, LC-12, LC-15; LC-16 is a conflict between sources that the code resolves one way; LC-05's ISSUE rests on a code-demonstrated weakness and a conflict between sources (AU7 check A, LC-05; RESOLUTION 5.6); runtime parts kept UNKNOWN / NOT ESTABLISHED inside LC-02, LC-05, LC-07, LC-13, LC-15, and LC-25's reach at the committed configuration NOT ESTABLISHED (corrected at resolution: RESOLUTION 4, 5.6, 13; recomputed at assembly; draft wording: «LC-01 to LC-16; with MATCH parts: LC-01, LC-02, LC-03, LC-06, LC-08, LC-11, LC-12, LC-15; LC-16 is a conflict between sources that the code resolves one way; runtime parts kept UNKNOWN / NOT ESTABLISHED inside LC-02, LC-05, LC-07, LC-13, LC-15») |
@@ END

@@ OP
target: section 6 totals (KNOWN DEFECT considered)
ref: AU7 check F.6; AU7 check G point 6; RESOLUTION 3.5, 4, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| KNOWN DEFECT considered and not given | 15 | LC-01 to LC-07, LC-09 to LC-16 (each record states which conditions hold and which fail) |
@@ NEW
| KNOWN DEFECT considered and not given | 16 (corrected at resolution: RESOLUTION 4, 13; recomputed at assembly; draft wording: «15») | LC-01 to LC-07, LC-09 to LC-16, LC-25 (each record states which conditions hold and which fail; the condition lists of LC-04, LC-06, LC-10, LC-12, LC-14 and LC-15 completed at check, AU7 check A; RESOLUTION 3.5) (corrected at resolution: RESOLUTION 3.5, 4, 13; recomputed at assembly; draft wording: «LC-01 to LC-07, LC-09 to LC-16 (each record states which conditions hold and which fail)») |
@@ END

@@ OP
target: section 6 totals (severity)
ref: AU7 check F.6 (severity row); AU7 check G point 7; RESOLUTION 4, 5.6, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
with its basis in LC-01 (the non-terminal case), LC-04, LC-05, LC-07,
@@ NEW
with its basis in LC-01 (the non-terminal case), LC-04, LC-05 (the failed entry-cancel branch only; a stop that skips `_shutdown` is not latent: AU7 check A, LC-05 (2); RESOLUTION 5.6), LC-07, (corrected at resolution: RESOLUTION 5.6, 13; recomputed at assembly; draft wording: «with its basis in LC-01 (the non-terminal case), LC-04, LC-05, LC-07,»)
@@ END

@@ OP
target: section 6 totals (severity: LC-25)
ref: RESOLUTION 4 (LC-25), 13; recomputed at assembly
kind: ADD
pos: after
scope: sec:6
@@ FIND
LC-14 (the unreached modules), LC-15, LC-16;
@@ NEW
 LC-25 carries no severity word (its reach is not established, so "latent" is not supported; not minor where the case occurs) (added at check: AU7 check C, proposed LC-25; RESOLUTION 4);
@@ END

@@ OP
target: section 6 totals (OPEN FOR RAMA)
ref: AU7 check F.6, F.10; AU7 check A.2, LC-06; RESOLUTION 5.8, 9.1, 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| Records depending on OPEN FOR RAMA items | 3 | LC-03 (P7-S130, GTT-route MATCH part), LC-07 (P7-S132 SQ2), LC-11 (P7-S132 SQ1, A12-placed-exit part) |
@@ NEW
| Records depending on OPEN FOR RAMA items | 4 (corrected at resolution: RESOLUTION 5.8, 13; recomputed at assembly; draft wording: «3») | LC-03 (P7-S130, GTT-route MATCH part), LC-06 (P7-S130, the queued-exit-retry clause as it affects a DELIVERY trade only; added at check: AU7 check A.2, LC-06; RESOLUTION 5.8), LC-07 (P7-S132 SQ2), LC-11 (P7-S132 SQ1, A12-placed-exit part); LC-25: none (corrected at resolution: RESOLUTION 5.8, 9.1, 13; recomputed at assembly; draft wording: «LC-03 (P7-S130, GTT-route MATCH part), LC-07 (P7-S132 SQ2), LC-11 (P7-S132 SQ1, A12-placed-exit part)») |
@@ END

@@ OP
target: section 6 totals (intent sources)
ref: AU7 check F.6; AU7 check D; RESOLUTION 6 (AU7), 13; recomputed at assembly
kind: CORRECT
mark: none
scope: sec:6
@@ FIND
| Intent sources | 54 | AU7-IS-001 to AU7-IS-054 |
@@ NEW
| Intent sources | 54 cited by the writer; 13 added at the check (corrected at resolution: RESOLUTION 6 (AU7), 13; recomputed at assembly; draft wording: «54») | AU7-IS-001 to AU7-IS-054; AU7C-IS-001 to AU7C-IS-013 (AU7 check D; their IS numbers are in the intent-sources file, section 6) (corrected at resolution: RESOLUTION 6 (AU7), 13; recomputed at assembly; draft wording: «AU7-IS-001 to AU7-IS-054») |
@@ END

@@ OP
target: section 7 (LC-25 item)
ref: AU7 check F.7 (addition); RESOLUTION 4 (LC-25)
kind: ADD
pos: after
scope: sec:7
@@ FIND
| 13 | Which disagreement between broker and local quantity or order state arose for any trade | a runtime fact | D-U-06; LC-15 |
@@ NEW

| 14 | Whether any committed route marks a delivery trade EXITING while its GTT is ACTIVE | not established statically: A13's flatten skips CNC (capital/kill_switch.py L1748-1760); SEM is not built (SYS L634); OP's emergency exit on such a trade needs a prior failure on a trade already holding a GTT | LC-25 (added at check: AU7 check F.7; RESOLUTION 4) |
@@ END

@@ OP
target: section 9, AU7-IS-001
ref: AU7 check D, correction 2; AU7 check F.9; RESOLUTION 6 (AU7)
kind: CORRECT
scope: AU7-IS-001
@@ FIND
capital/kill_switch.py L1526-1532
@@ NEW
capital/kill_switch.py L1526-1531 (L1532 continues)
@@ END

@@ OP
target: section 9, AU7-IS-003
ref: AU7 check D, correction 1; AU7 check I, I-01; RESOLUTION 6 (AU7)
kind: ADD
pos: after
scope: AU7-IS-003
@@ FIND
(mirror kill_switch.py:956-963). Returns success."
@@ NEW
 STALE: KS L954-964 at 970aabf is KS9's persist-first docstring and a store transaction; the EXITING write is KS L1521-1557, now conditional (L1540) (added at check: AU7 check D, correction 1; RESOLUTION 6 (AU7))
@@ END

@@ OP
target: section 9, AU7-IS-019
ref: AU7 check D, correction 3; AU7 check I, I-02; RESOLUTION 6 (AU7)
kind: ADD
pos: after
scope: AU7-IS-019
@@ FIND
(alert_watcher relays to Telegram)."
@@ NEW
 Mischaracterised: the watcher reads `.flag` sentinel files written by alerts/critical.py and sends each by SMTP e-mail, so the text is wrong on the source and on the channel (scripts/alert_watcher.py L5-8; AU7C-IS-011) (added at check: AU7 check D, correction 3; RESOLUTION 6 (AU7))
@@ END

@@ OP
target: section 9, AU7-IS-027
ref: AU7 check D, correction 5; RESOLUTION 5.7, 6 (AU7)
kind: ADD
pos: after
scope: AU7-IS-027
@@ FIND
does not currently populate _fill_map."
@@ NEW
 True for the live map before a restart only: FH-37 rehydrates non-terminal EOD rows after a restart (OP L818-832, cited only), and AU7C-IS-010 states that the EOD fill flow closes the trade (added at check: AU7 check D, correction 5; RESOLUTION 5.7)
@@ END

@@ OP
target: section 9, AU7-IS-032
ref: AU7 check D, correction 4; AU7 check I, I-03; RESOLUTION 6 (AU7)
kind: ADD
pos: after
scope: AU7-IS-032
@@ FIND
Mirrors order_reconciler._TERMINAL_ORDER_STATUSES."
@@ NEW
 Itself inexact, a contradictory source: OP's set (OP L432-437) has five values including REJECTED, ORC L108-110 has four without it (added at check: AU7 check D, correction 4; RESOLUTION 6 (AU7))
@@ END

@@ OP
target: section 9 (sources added at the check)
ref: AU7 check D; AU7 check F.9; RESOLUTION 6 (AU7)
kind: ADD
pos: before
scope: sec:9
nl_after: 2
@@ FIND
STATUS: DONE (AU7-IS-001 to AU7-IS-054)
@@ NEW
Sources added at the check (AU7 check, section D; HISTORICAL legacy texts, AU7C-IS-012 a test's stated expectation only and AU7C-IS-013 an approved project record; their words are in the intent-sources file; each is listed with the records it bears on): AU7C-IS-001 and AU7C-IS-002 (LC-25; LC-24), AU7C-IS-003 (LC-25; LC-16, context: OP's exit-fill close of a DELIVERY trade is a second path, contrary to this text), AU7C-IS-004 (LC-06: its MATCH part and the basis of its ISSUE; LC-04, context), AU7C-IS-005 (table 2.6.1 row 13; SB-30, consistent), AU7C-IS-006 (table 2.6.1 row 4; STALE against SYS L155 `delivery_enabled: true`), AU7C-IS-007 (LC-25, reach; section 5, A13 row), AU7C-IS-008 and AU7C-IS-009 (LC-05: the two conflicting sources of its ISSUE), AU7C-IS-010 (LC-11: the restart limit), AU7C-IS-011 (LC-08; section 5, A14 row), AU7C-IS-012 (LC-25; LC-24), AU7C-IS-013 (LC-06; A01's record, not changed). The corrections to cited sources (AU7 check D, corrections 1 to 7) are applied in the rows of AU7-IS-001, AU7-IS-003, AU7-IS-019, AU7-IS-027 and AU7-IS-032 below, in section 1.3 (AU7-IS-054's line range) and in table 2.6.1 row 13 (added at check: AU7 check D, F.9; RESOLUTION 6 (AU7))
@@ END

@@ OP
target: heading 2.6.1 (number form)
ref: assembly: identifier scan of the backup (BRIEF_AUDIT_COMMON section 8); assembly brief section 9 (open point)
kind: NOTE
pos: replace
mark: none
scope: sec:2.6
@@ FIND
#### 2.6.1 Configuration per key (STUDY section 10; H29; Q8)
@@ NEW
#### 2.6 (1) Configuration per key (STUDY section 10; H29; Q8) (draft heading number 2.6.1, written "2.6 (1)" at assembly because the renumbered four-part number reads as an IPv4 address to the identifier scan of the backup; text references to "2.6.1" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)
@@ END

@@ OP
target: heading 2.6.2 (number form)
ref: assembly: identifier scan of the backup (BRIEF_AUDIT_COMMON section 8); assembly brief section 9 (open point)
kind: NOTE
pos: replace
mark: none
scope: sec:2.6
@@ FIND
#### 2.6.2 Threads, locks, callbacks and dispatch (STUDY section 11; H30)
@@ NEW
#### 2.6 (2) Threads, locks, callbacks and dispatch (STUDY section 11; H30) (draft heading number 2.6.2, written "2.6 (2)" at assembly for the same reason as 2.6 (1); text references to "2.6.2" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)
@@ END

@@ OP
target: heading 2.6.3 (number form)
ref: assembly: identifier scan of the backup (BRIEF_AUDIT_COMMON section 8); assembly brief section 9 (open point)
kind: NOTE
pos: replace
mark: none
scope: sec:2.6
@@ FIND
#### 2.6.3 Restart, recovery, start-up and shutdown order (STUDY section 12; H31; L1-002, L1-003)
@@ NEW
#### 2.6 (3) Restart, recovery, start-up and shutdown order (STUDY section 12; H31; L1-002, L1-003) (draft heading number 2.6.3, written "2.6 (3)" at assembly for the same reason as 2.6 (1); text references to "2.6.3" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)
@@ END

@@ OP
target: heading 2.6.4 (number form)
ref: assembly: identifier scan of the backup (BRIEF_AUDIT_COMMON section 8); assembly brief section 9 (open point)
kind: NOTE
pos: replace
mark: none
scope: sec:2.6
@@ FIND
#### 2.6.4 Escaping exceptions and their final handlers (STUDY section 13; H32)
@@ NEW
#### 2.6 (4) Escaping exceptions and their final handlers (STUDY section 13; H32) (draft heading number 2.6.4, written "2.6 (4)" at assembly for the same reason as 2.6 (1); text references to "2.6.4" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)
@@ END

@@ OP
target: heading 2.6.5 (number form)
ref: assembly: identifier scan of the backup (BRIEF_AUDIT_COMMON section 8); assembly brief section 9 (open point)
kind: NOTE
pos: replace
mark: none
scope: sec:2.6
@@ FIND
#### 2.6.5 Boundary map and handoff contracts (STUDY section 14; H33; Q1's A10/A11 side; Q7 sub-question 4)
@@ NEW
#### 2.6 (5) Boundary map and handoff contracts (STUDY section 14; H33; Q1's A10/A11 side; Q7 sub-question 4) (draft heading number 2.6.5, written "2.6 (5)" at assembly for the same reason as 2.6 (1); text references to "2.6.5" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)
@@ END

