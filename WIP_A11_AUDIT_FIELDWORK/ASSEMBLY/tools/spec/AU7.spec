@@ PLAIN START_LOG.md => the part's start log
@@ PLAIN PROGRESS_LOG.md => the part's progress log
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU7 => the writer's brief
@@ PLAIN in /home/user/a11_audit_fieldwork only => in the fieldwork root folder only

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

