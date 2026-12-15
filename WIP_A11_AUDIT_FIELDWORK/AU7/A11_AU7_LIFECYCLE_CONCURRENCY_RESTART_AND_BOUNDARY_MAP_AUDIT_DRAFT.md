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
  WHERE trade_id = ?`, L3823; `except Exception` logs WARNING "mark EXITING failed", L3826-3829), called at OP L3960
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

##### LC-02 — No per-trade lock or in-flight exit marker is shared by the A11 exit paths; the code permits duplicate broker actions within timing windows (ISSUE, with MATCH parts; runtime part UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.3 (D16, E18) and 9.4 (E20), consolidated: the exit-fill handler (AU4), the emergency
  exit, the TGT retry and the exit retry (AU2), the GTT placer and monitor (AU5), the smart target (AU3), against
  A13's flatten and A12's reconciler (pointers). Reached pairs: P7-S024 rows 1 to 9; unreached: rows 10 to 12 (SEM,
  STM for new trades, BEM, SBM).
- **Issue category (and categories examined):** weakness (primary); flow and state (sequencing); consistency across
  components; failure handling; intended against actual.
- **Intended behaviour and source:** AU7-IS-006 (OP L1771-1772): "Called from order_monitor's poll thread; must be
  thread-safe (OP8)." AU7-IS-007 (OP L3045-3046): "OP-AR1 (atomic registration): _fill_map insert FIRST, track()
  SECOND". AU7-IS-008 (OP L444-449, H-3): a stale exit-retry entry is dropped because "G5b (~15-30s recovery SL) + the
  reconciler duplicate-exit/CHECK defense have already protected the position". AU7-IS-001 (KS, A13's): "No lock is
  needed: broker truth stays authoritative". No source found states that two A11 exit paths must not act on one trade
  at once, or names a shared per-trade guard; intent for a cross-path guard is not established.
- **Actual code path (970aabf):** the locks are each module's own: OP `_fill_map_lock` L647 and
  `_pending_exit_retry_lock` L651; TRM `_cycle_lock` L98; CG `_lock` L85; CGM `_lock` L105 (STM L123, L142 per SB-08).
  The cross-path guards are the close compare-and-swap (OM `close_trade` predicate L661, ValueError mapped to
  "already closed" and `return` at OP L2379-2385), the GTT close compare-and-swap (lead: GT-16; SS L2433) and SQLite's
  write serialisation. The only cross-path marker is EXITING, which OP writes at L3823 and reads nowhere (git grep
  (D-07) of "EXITING" in OP: L3818, L3824, L3828, L3958, docstring, write, log and comment only). The OCO cancel
  skips every leg other than SL and TGT (OP L4524-4526) and terminal rows (L4527-4528).
- **Actual behaviour and effective value:** FACT: each path re-reads state at a point in time (P7-S023) and holds no
  lock from the read to its broker call; INTERPRETATION: the code permits a second TGT (TRM against the exit retry's
  TGT-only call; lead RQ-24), a second SL (exit retry against A12's G5b recovery SL), a second GTT (CG placement
  against the adoption prepass; lead GT-06), a closing order beside a filled leg (the emergency exit or a retry
  against an exit fill) and an EOD leg left live after an SL or TGT close (OP L4524-4526; lead XF-29, XF-30). Each
  rests on a timing window; whether any occurred is UNKNOWN / NOT ESTABLISHED (A11-U-03, A11-U-04). MATCH parts: the
  close and the capital release are single per trade across paths by the compare-and-swap (P7-S040), and the
  fill-map registration precedes tracking as AU7-IS-007 states (OP L3049-3050 before L3059).
- **Evidence and reasoning:** leads P7-S022 to P7-S032 (P7-S024 as corrected at P7 CHECK); part records covering
  each pair on its own side: SB-08 and SB-30 (AU3), RQ-24 (AU2), GT-06 as corrected and GT-05, GT-22, GT-27 (AU5; the
  AU5 check's F.1 correction adds the last three to the list handed to AU7), SH-03 and SH-04 (AU6), XF-29, XF-30,
  XF-56 (AU4). Cross-part view added here: no guard spans two modules, so every pair across parts rests only on the
  database compare-and-swaps, which protect the close and the GTT close but not a broker placement.
- **Result and classification:** ISSUE (weakness demonstrated by the code: duplicate broker actions are permitted;
  FACT for the absent guards, INTERPRETATION for the windows), with MATCH parts (close and release single by
  compare-and-swap; OP-AR1 order). Runtime part UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT considered, not given: (a)
  holds only for the compare-and-swaps (no mechanism exists for a duplicate placement, so for that case (a) fails);
  (b) fails (each outcome needs a timing window; not certain); (c) holds for rows 1 to 9 of P7-S024, fails for rows 10
  to 12 (unreached); (d) not assessed further given (a) and (b).
- **Severity or impact:** not minor: a second protective or closing order changes the broker position or the
  protective orders; no severity word beyond that is given, since the frequency is UNKNOWN / NOT ESTABLISHED.
- **Owner:** A11 (its paths); A12 (G5b and the reconciler, pointer), A13 (the flatten, pointer), A04 (the broker's
  handling of two closing orders, contract only).
- **Cross-reference:** STUDY 9.3, 9.4; P7-S118 points (none by number: this is the D16/E18 consolidation); SB-08,
  SB-30, RQ-24, GT-05, GT-06, GT-22, GT-27, SH-03, SH-04, XF-29, XF-30, XF-56; proposed SB-45 (AU3 check; unresolved);
  D-U-03, D-U-04 (section 2.2); section 2.6.2.
- **Depends on:** none.
- **Rama:** Rama's intent would be needed on whether the exit paths were meant to share a per-trade guard (question
  Q-02, section 8).

##### LC-03 — On every A11 placement the broker call precedes the local record, so a stop or a raise between them leaves a broker order that no A11 structure holds (ISSUE, with a MATCH part on the GTT route; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.3 (sequencing), 12 (restart); P7-S118 point 18. First placement (AU1), TGT retry and
  exit retry and emergency exit (AU2), GTT placement (AU5); all reached at the committed configuration except where
  the trigger is absent.
- **Issue category (and categories examined):** failure handling (primary); flow and state; consistency across
  components; intended against actual; weakness.
- **Intended behaviour and source:** AU7-IS-009 (CG L143-144, GTT route): "persist to the durable gtt_state
  (best-effort — the broker GTT is the authority; a lagging local mirror is healed by the reconcile)". For the OP
  routes no source states how a broker order without its orders row is to be recovered; AU7-IS-007 orders only the
  fill-map put before the tracking call. Intent for the OP routes: not established.
- **Actual code path (970aabf):** first placement: FEE `place_deferred_exits` called at OP L2896-2898, rows inserted
  at OP L3025, fill map at L3049-3050, tracking L3059; TGT retry: `place_deferred_tgt_only` OP L2736, insert L2769,
  fill map L2786; exit retry: `place_deferred_exits` OP L3574-3575, insert L3691; emergency exit: `place_order` OP
  L3929, insert OP L3965; GTT: `place_gtt` CG L137 (or `modify_gtt` L134), cache L140-141, persist from L145.
- **Actual behaviour and effective value:** FACT: in each sequence the broker call returns before any orders row,
  fill-map entry or gtt_state row exists. INTERPRETATION: a process stop (or an exception on a statement between the
  two, for example the resolver and product steps that AU1 and AU2 record outside their tries) leaves a live broker
  order that the order monitor does not track and that `rehydrate_fill_map` (FH-37, A10's, cited only) cannot rebuild,
  since it reads stored rows only (P7-S088). On the GTT route the adoption prepass binds a broker GTT with no row to
  the trade (lead: GT-47, MATCH in AU5), as AU7-IS-009 states: MATCH part. Whether A12's reconciler finds an untracked
  OP order is A12's (pointer). Occurrence UNKNOWN / NOT ESTABLISHED (A11-U-08, A11-U-14).
- **Evidence and reasoning:** leads P7-S031 (CONFIRMED at P7 CHECK), P7-S087 row 2; part records on the routes:
  FP-05 and FP-06 (AU1: resolver None and tracking failures after the broker accepted), RQ-28 (AU2: `resolve()`
  outside a try after the broker placement), XF-08 (AU4: SEM's flatten tracked before its row; unreached), GT-04 and
  GT-47 (AU5). Cross-part view added here: the order "broker first, record second" is uniform on all five placement
  routes, and only the GTT route has a stated and coded recovery.
- **Result and classification:** ISSUE (failure handling; FACT for the order of calls, INTERPRETATION for the stop
  case), with a MATCH part (GTT route: AU7-IS-009 and the adoption prepass). KNOWN DEFECT considered, not given: (a)
  fails for the stop case on the OP routes (no mechanism handles it); (b) not reached; (c) holds (a stop or an
  exception can arise under the documented set-up); (d) not established (no OP-route intent found).
- **Severity or impact:** not minor (an untracked broker order affects the detection of an unprotected or
  over-protected position and recovery); no further severity word, the frequency being UNKNOWN / NOT ESTABLISHED.
- **Owner:** A11 (the placement sequences); A10 (FH-37, cited only); A12 (the reconciler's orphan handling, pointer);
  A04 (the adapter and the monitor's tracking contract).
- **Cross-reference:** P7-S118 point 18; FP-05, FP-06, RQ-28, XF-08, GT-04, GT-47; FH-37 (section 2.5); LC-05 and
  LC-06 (restart and shutdown); D-U-08, D-U-14 (section 2.2); section 2.6.3.
- **Depends on:** P7-S130 (OPEN FOR RAMA), for the GTT-route MATCH part only (the adoption prepass, CGM L159-253, is
  a mechanism that P7-S130's facts name); the OP-route ISSUE depends on none.
- **Rama:** Rama's intent would be needed on how a broker order placed just before a stop was meant to be recovered
  on the OP routes (question Q-03, section 8).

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
| AU7-IS-006 | orders/order_placer.py L1771-1772 (docstring of `_on_order_filled`) | "Called from order_monitor's poll thread; must be thread-safe (OP8)." | LC-02 |
| AU7-IS-007 | orders/order_placer.py L3045-3046 | "OP-AR1 (atomic registration): _fill_map insert FIRST, track() SECOND for each leg." | LC-02, LC-03 |
| AU7-IS-008 | orders/order_placer.py L444-449 (H-3 comment above `_EXIT_RETRY_TTL_SEC`) | "a fire delayed past it means the feed was silent for minutes, by when G5b (~15-30s recovery SL) + the reconciler duplicate-exit/CHECK defense have already protected the position — so a stale entry is dropped, not placed." | LC-02 |
| AU7-IS-009 | orders/cnc_gtt.py L143-144 | "SLICE2.5-P2: persist to the durable gtt_state (best-effort — the broker GTT is the authority; a lagging local mirror is healed by the reconcile)." | LC-03 |

## 10. Records depending on P7-S129, P7-S130 or P7-S132

STATUS: IN PROGRESS

## 11. Records observations (not counted)

STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude

STATUS: IN PROGRESS
