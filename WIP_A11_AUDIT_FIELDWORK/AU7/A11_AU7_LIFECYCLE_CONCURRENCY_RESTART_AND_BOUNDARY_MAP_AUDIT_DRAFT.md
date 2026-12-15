# A11 AUDIT — PART AU7 — LIFECYCLE, CONCURRENCY, RESTART AND BOUNDARY MAP — WRITER'S DRAFT

- Topic: A11 (position management, protection and trade exits), Phase 1 AUDIT, Round 7 (run 13 of 16)
- Part: AU7 (record prefix LC)
- Legacy baseline: trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf), static reading only
- Project records: algocore_system main at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631), read only
- Draft started: 15-Dec-2026 15:19 IST
- Status of the draft: IN PROGRESS

## 1. Scope, method and intent-source search record

STATUS: IN PROGRESS

## 2. Disposition of every allocated item

STATUS: IN PROGRESS

## 3. ISSUE and UNKNOWN records

STATUS: IN PROGRESS (records are added in order; continues after the last record below)

Form: BRIEF_AUDIT_COMMON section 6. Every code fact below was re-proved by this writer at 970aabf (file:line given);
STUDY statements and part records are leads ("lead: <ID>"). A part record cited as covering a subject keeps its own
result and wording; an LC record adds only the cross-part view (two or more parts, or a part and another topic).
Reachability (STUDY 9.1, P7-S006, re-proved in section 2.6 row "STUDY 9.1"): "reached" means the code path can run in a
Live process at the committed values, never that it ran.

##### LC-01 — The two raw EXITING writes on A11 paths carry no from-state predicate, against the conditional write that the same fix family states as required in A13's flatten (ISSUE, with a MATCH part; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.2 (A4 trades.status transitions), 9.3 (races); P7-S118 point 13. The EXITING mark of the
  emergency exit (OP, AU2's path, reached) and of the structure exit (SEM, AU4's path, unreached: SYS L634
  `structure_exit_enabled: false`), against A13's kill-switch flatten write of the same state and A03's
  terminal-state trigger (as consumed).
- **Issue category (and categories examined):** consistency across components (primary); flow and state; intended
  against actual; failure handling; logic; weakness.
- **Intended behaviour and source:** AU7-IS-001 (KS L1526-1532, M-C8, HISTORICAL): "the write is CONDITIONAL on the
  trade still being live ... An unconditional write would clobber whatever the fill thread had already advanced the
  trade to (e.g. CLOSED) and resurrect a finished trade as EXITING. Conditioning on the live set makes the losing side
  of the race a clean no-op instead." AU7-IS-002 (OP L3818-3819): "mark a trade EXITING (best-effort) so a concurrent
  flatten path does not re-select and double-sell it." AU7-IS-003 (SEM L350): "Mark the trade EXITING (mirror
  kill_switch.py:956-963)." AU7-IS-004 (core/schema.sql L155-157): "EXITING — transitional state set by kill_switch
  hard_kill while a MARKET exit is in flight". All three EXITING writers cite one fix (FIX-190); the conditional form
  is the later text (M-C8) and names the unconditional form as the fault it removes.
- **Actual code path (970aabf):** OP `_mark_trade_exiting` L3817-3829 (`UPDATE trades SET status = ?, updated_at = ?
  WHERE trade_id = ?`, L3823; `except Exception` logs WARNING "mark EXITING failed", L3826-3829), called at OP L3961
  after the emergency order is accepted (comment L3958-3959) and on the already-flat branch (lead: RQ-14 as corrected,
  OP L3894); SEM `_mark_exiting` L349-363 (same UPDATE, L354; ERROR and `return False`, L358-363). A13: KS
  `_mark_trade_exiting` L1521-1545 adds `AND status IN (...)` over `_FLATTEN_LIVE_TRADE_STATUSES = ("OPEN", "PARTIAL",
  "PENDING_FILL")` (KS L93, L1540-1541). A03: `trg_trades_terminal_status_guard` (core/schema.sql L291-299) raises
  ABORT on a status change from CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or REJECTED*.
- **Actual behaviour and effective value:** FACT: on a row already terminal the trigger aborts OP's and SEM's UPDATE
  and the row keeps its status; OP logs WARNING and goes on to persist and track the emergency order, SEM returns
  False. INTERPRETATION (SQLite trigger semantics): the trigger, not the A11 SQL, gives the A11 writes the protection
  that KS's predicate gives A13's write, so the "resurrect a finished trade" case of AU7-IS-001 cannot occur through
  OP L3823 or SEM L354; a non-terminal row that is not OPEN or PARTIAL (PENDING, PENDING_FILL, UNKNOWN_IN_FLIGHT) can
  still be moved to EXITING, which KS's predicate would allow only for PENDING_FILL. Committed values: SEM unreached;
  OP reached after a first-placement or exit-retry failure (P7-S006 row 9). Production values UNKNOWN / NOT
  ESTABLISHED.
- **Evidence and reasoning:** leads P7-S009, P7-S011, P7-S021 (CONFIRMED at P7 CHECK), RQ-14 (AU2, as corrected:
  the OP write and its two call sites), XF-03 (AU4: SEM's write, no re-read, no kill-switch read), XF-35 (AU4, as
  corrected: the schema comment names only the kill switch). Cross-part view added here: the three writers of one
  state in three modules apply two different rules, and the one that states the rule (AU7-IS-001) is A13's; the
  trigger (A03's) bounds the effect to non-terminal rows. MATCH part: the trigger's abort is caught on both A11 paths
  and logged (OP L3826-3829 WARNING; SEM L358-362 ERROR), so no exception leaves either mark.
- **Result and classification:** ISSUE (consistency across components; FACT for the SQL texts, INTERPRETATION for
  the trigger's effect), with a MATCH part (the caught abort). KNOWN DEFECT considered, not given: (a) holds (the
  mark is a mechanism for the concurrent-flatten case of AU7-IS-002); (b) fails (on a terminal row the trigger
  blocks the change for certain, and a non-terminal non-live row at the moment of the mark is not a certain outcome
  of any route); (c) holds for OP (the emergency exit is reached), fails for SEM (unreached); (d) fails for the
  terminal case (the trigger's outcome agrees with AU7-IS-001's aim).
- **Severity or impact:** latent for the non-terminal case (it needs a trade whose status is PENDING, PENDING_FILL or
  UNKNOWN_IN_FLIGHT when the emergency exit runs, which no route at the committed wiring is shown to produce); not
  minor (the write decides whether A12's stuck-EXITING check and A13's flatten select the trade).
- **Owner:** A11 (OP's and SEM's writes); A13 (KS's write, cited); A03 (the trigger, as consumed); A12 (the readers of
  EXITING, cited: ORC L1500-1551, per XF-09 as corrected).
- **Cross-reference:** P7-S118 point 13; RQ-14; XF-03; XF-35; L1-028 (A03 R-02; B-028, AU4 primary, AU7 added side:
  section 2.3); C-04 (A03-30); section 2.6.5 (A13 and A03 rows).
- **Depends on:** none.
- **Rama:** Rama's intent would be needed on whether the A11 EXITING marks were meant to carry the live-set condition
  that M-C8 states for the kill switch (question Q-01, section 8).

## 4. MATCH records

STATUS: IN PROGRESS

## 5. Handoffs to other topics

STATUS: IN PROGRESS

## 6. Totals

STATUS: IN PROGRESS

## 7. Could not establish

STATUS: IN PROGRESS

## 8. Draft questions about intent for Rama (NOT asked)

STATUS: IN PROGRESS

## 9. Intent sources cited

STATUS: IN PROGRESS (rows are added with the records that cite them)

All legacy intent sources are HISTORICAL; code is never an intent source for itself.

| Local ID | Source (file:lines at 970aabf, or record) | Quoted words | Cited by |
|---|---|---|---|
| AU7-IS-001 | capital/kill_switch.py L1526-1532 (A13's file; M-C8 docstring of `_mark_trade_exiting`) | "M-C8: the write is CONDITIONAL on the trade still being live. ... An unconditional write would clobber whatever the fill thread had already advanced the trade to (e.g. CLOSED) and resurrect a finished trade as EXITING. Conditioning on the live set makes the losing side of the race a clean no-op instead." | LC-01 |
| AU7-IS-002 | orders/order_placer.py L3818-3819 (docstring of `_mark_trade_exiting`) | "FIX-190 (Bug A): mark a trade EXITING (best-effort) so a concurrent flatten path does not re-select and double-sell it." | LC-01 |
| AU7-IS-003 | orders/structure_exit_manager.py L350 | "Mark the trade EXITING (mirror kill_switch.py:956-963). Returns success." | LC-01 |
| AU7-IS-004 | core/schema.sql L155-157 | "FIX-179 (v29): EXITING — transitional state set by kill_switch hard_kill while a MARKET exit is in flight (before the fill handler / reconciler closes the row)." | LC-01 |
| AU7-IS-005 | capital/kill_switch.py L89-93 | "M-C8: trade statuses the flatten treats as live. SINGLE source for both the flatten's SELECT and its EXITING write-condition — they MUST agree." | LC-01 |

## 10. Records depending on P7-S129, P7-S130 or P7-S132

STATUS: IN PROGRESS

## 11. Records observations (not counted)

STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude

STATUS: IN PROGRESS
