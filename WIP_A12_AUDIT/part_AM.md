## 5. Part AM — MIS auto-square-off, the closing timeline and the MIS blocklist (STUDY sections 2 and 3, 9.3; evidence file `A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md`, sections 1 to 3 and 7)

### 5.1 Scope, method and the intent-source search record

- Scope: `orders/mis_autosquareoff.py` (MIS), `core/mis_squareoff_timing.py` (MST), `core/mis_blocklist.py` (MBL), their wiring in `main.py` (MAIN L3323-3380, L3055-3059), the closing-timeline keys of `config/system_config.yaml` (CFG L47-122, L359-377, L170-181) and the broker's MIS square-off rule (web).
- Method: Document 04, sections 5.1 to 5.4, and Document 08, section 6, steps 1 to 7, applied to every branch named in EM-S001 to EM-S035, EM-S068 to EM-S076; the code was re-read at the lines each record cites (static reading of the baseline only).
- Intent-source search record (families of Document 04, section 5.1): comments and docstrings of MIS, MST and MBL (IS-001 to IS-012); configuration comments and keys (IS-050 to IS-055, IS-060); the locked decisions P1 and P1_market_windows_api (IS-092); the incident and design records of 03-Sep and 10-Sep-2026 (IS-116 to IS-118, IS-126); the operator documents (IS-130, IS-133); the broker pages read on 21-Dec-2026 (IS-150, IS-151); the approved A02 records (IS-162). No module instruction exists for the MIS unit (the module instructions cover EOD and the reconciler, M22 and M25); no test was read as an expectation for this part. Search terms: "MIS", "auto-square", "squareoff", "PASS_1", "PASS_2", "LIMIT_THEN_MARKET", "market_protection", "restore", "blocklist", "15:03", "15:06", "15:09", "15:12", "15:20", "15:25" over `docs/`, `config/` and the three files.

### 5.2 Disposition of every allocated item

#### 5.2.1 STUDY points allocated to AM

| Point | Subject (short) | Record(s) | Result |
|---|---|---|---|
| EM-P01 | PASS_1 MARKET against the LIMIT_THEN_MARKET docstring | AM-01 | ISSUE (with a MATCH part) |
| EM-P02 | `notifier.send(message=...)` against the notifier's signature | AM-02 | ISSUE |
| EM-P03 | MIS selects every broker MIS position; EOD's sweep only the day's system symbols | AM-03 | ISSUE (OPEN FOR RAMA) |
| EM-P04 (MIS part) | no upper bound for PASS_2; in-memory flags | AM-04 | ISSUE |
| EM-P05 | no rows for MIS exits and cancels; the SL restore cannot succeed | AM-05, AM-06 | ISSUE; AM-06 KNOWN DEFECT (provisional) |
| EM-P06 | a leg filling during the cancel counts as cancelled; no re-read in PASS_1 | AM-08 | ISSUE |
| EM-P07 (MIS and MST parts) | unused grace and retry code; MST stale example | AM-01, AM-09 | ISSUE |
| EM-P19 | blocklist docstring, count after a failed persist, no removal | AM-11 | ISSUE (minor) |
| EM-P20 | broker square-off times in comments against current broker pages | AM-10 | UNKNOWN / NOT ESTABLISHED (with a recorded conflict) |
| EM-P21 | PASS_1 retry duplicates; accepted-then-rejected exit; PASS_2 not retried | AM-07 | ISSUE |

#### 5.2.2 STUDY UNKNOWN items allocated to AM

| Item | Record | Result |
|---|---|---|
| EM-U01 | AM-10 | UNKNOWN / NOT ESTABLISHED (stays) |
| EM-U02 | AM-12 | UNKNOWN / NOT ESTABLISHED (stays) |
| EM-U05 (the MIS part: a restart after 15:06) | AM-04, AM-12 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| EM-U06 | AM-07, AM-12 | UNKNOWN / NOT ESTABLISHED (occurrence) |

### 5.3 ISSUE and UNKNOWN records

##### AM-01 — PASS_1's order type: the docstring and the configuration's `exit_protocol` describe a price-seeking LIMIT_THEN_MARKET pass with a capped grace, while both passes place a protected MARKET; the grace and retry methods have no production caller (ISSUE (minor), with a MATCH part)
- **Area and flow:** the MIS square-off, PASS_1 at 15:03, order construction (MIS L860-868).
- **Issue category:** intended against actual (documented behaviour not implemented; a configured value not read by this unit; code that appears unused); consistency across components (examined: logic, flow and state, failure handling, weakness).
- **Intended behaviour and source:** "PASS 1 @ cutoff - first_offset (15:03) — PRICE. LIMIT_THEN_MARKET, grace capped." (MIS L33, IS-002); the `effective_grace_sec` docstring: "at extreme lateness it returns 0, so PASS 1 promotes to MARKET immediately" (MIS L1265-1276, IS-002); CFG `eod_squareoff.exit_protocol: "LIMIT_THEN_MARKET"` and `limit_grace_sec: 120` (CFG L363, L365, IS-054); the 03-Sep design: "PASS_1 hardcodes "MARKET" — a Zero-Hardcoding violation" and "Both passes must route through the one shared constructor" (marketable LIMIT; IS-118). Later-dated: the 10-Sep configuration comment calls the PASS_1 value a "protected-MARKET band" (CFG L366-377, "Chosen by Rama 10-Sep-2026", IS-055) and the 10-Sep record calls Block A "protected MARKET ... PASS_1 submits 1.5 %" (IS-126). All HISTORICAL; the attribution to Rama is a legacy attribution, not a project record (section 3; the intent-sources file, section 4).
- **Actual code path:** MIS L860 (`order_type = "MARKET"` for PASS_1), L93 (`PASS_2_EXIT_PROTOCOL = "MARKET"`), L861-868 (protection percent passed for MARKET or SL-M); MIS L292 (`limit_grace_sec` stored), L1265-1283 (`effective_grace_sec`), L1258-1261 (`_retry_remaining_mis_positions`); MAIN L3359-3379 (the grace passed from CFG).
- **Actual behaviour and effective value:** FACT: both passes place a MARKET exit with `market_protection` 1.5 (PASS_1) or 2.5 (PASS_2) percent (EM-S027). FACT: `limit_grace_sec` (120) is stored and read only by `effective_grace_sec`, which, like `_retry_remaining_mis_positions`, has no non-test caller (EM-S035). FACT: MIS does not read `eod_squareoff.exit_protocol`; that key is EOD's (EM-S051).
- **Evidence:** EM-S027, EM-S028, EM-S035; MIS L33, L860, L1258-1283.
- **Result and classification:** ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION (the reading of the 10-Sep texts as replacing the price-seeking PASS_1 for the order type). MATCH part (with a recorded conflict, IC-01): the protected MARKET with the configured percents is what the later-dated 10-Sep texts describe. ISSUE parts: (i) the docstring's "LIMIT_THEN_MARKET, grace capped" and the `effective_grace_sec` docstring describe a PASS_1 that the code does not have; (ii) the grace value and two methods are dead code on the production path; (iii) PASS_1's order type is a literal in the code, which the 03-Sep design names as a violation of the project's no-hardcoding rule. KNOWN DEFECT not considered: (a) fails (no mechanism for a LIMIT PASS_1 exists).
- **Severity or impact:** minor: basis — at the committed values the order sent is the protected MARKET the 10-Sep texts describe; the stale texts and dead code change no exit, close, stored status or capital figure.
- **Owner:** A12.
- **Cross-reference:** EM-P01, EM-P07; A02 K-21 (the `_pct` and `_percent` units; inherited, section 4); EQ-08 (EOD's MARKET without protection).
- **Rama:** not needed to classify.

##### AM-02 — The unit's Telegram CRITICAL through `notifier.send` uses a keyword the notifier does not accept and omits two required ones, so every call raises and is logged as "notifier failed"; the critical sink is the only working alert channel (ISSUE; KNOWN DEFECT considered, not given)
- **Area and flow:** the MIS square-off's alerting of critical states (CANCEL_FAILED, EXIT_REJECTED, MIS_REMAINS, DEADLINE_BREACH, BROKER_STATE_UNAVAILABLE, RECONCILIATION_UNKNOWN).
- **Issue category:** failure handling (an alert that cannot fire; an error swallowed and only logged); consistency across components (the caller against the notifier's signature) (examined: intended against actual, weakness).
- **Intended behaviour and source:** `_emit`'s comment: the log first, then "F (D-1b) ... in its own guard, so a broken or absent notifier changes nothing about the CRITICAL that just happened", then the notifier call with severity CRITICAL (MIS L1295-1324, IS-010); MAIN passes the wired `TelegramNotifier` as `notifier` (MAIN L3359-3379). HISTORICAL.
- **Actual code path:** MIS L1318-1322 `self._notifier.send(severity="CRITICAL", title=..., message=detail)`; TN L348-356 `send(severity, title, body, source_module, context=None, write_sentinel=True)`; MIS L1323-1324 (`except Exception: log.error("notifier failed for %s")`).
- **Actual behaviour and effective value:** FACT: by Python's call semantics the call raises `TypeError` (unexpected keyword `message`; missing `body` and `source_module`) every time it runs; the guard logs "mis_autosquareoff: notifier failed for <state>". FACT: the critical sink (`mis_notifier.notify_critical`, whose own `send_telegram` uses the correct keywords, MAIN L3343-3352) runs first in its own guard (EM-S032, EM-S034). INTERPRETATION: one of the two alert channels for every MIS critical state is dead; whether the sink's message reached the operator is UNKNOWN / NOT ESTABLISHED (EM-U02).
- **Evidence:** EM-S032, EM-S033, EM-S034; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the notifier call); (b) holds (the call fails for certain against the wired notifier); (c) holds (critical states arise under the committed set-up; the 10-Sep record shows EXIT_REJECTED and MIS_REMAINS lines, IS-116); (d) fails: the code's own comment states that a broken notifier "changes nothing about the CRITICAL" and names the sink as the alert channel (D-1b), so the outcome does not contradict every source. Not given.
- **Severity or impact:** not minor: an operator alert channel for an unprotected or unclosed MIS position does not work (Document 08 severity rule, section 1.6).
- **Owner:** A12 (the call); A14 (the notifier's signature, unchanged).
- **Cross-reference:** EM-P02; EM-U02 (AM-12); A10 AL-04 (the same failure form on another alert; that record's consideration stands).
- **Rama:** not needed to classify.

##### AM-03 — MIS squares off every broker MIS position, the operator's included, while the reconciler's CHECK2 declares the same positions outside the system's management and EOD's residual sweep leaves them alone; the sources disagree on whether the broker account holds the operator's own positions (ISSUE; OPEN FOR RAMA)
- **Area and flow:** the candidate selection of both MIS passes (MIS L549-569) and their verification (MIS L1216-1256), against CHECK2 (ORC L926-946, L1796-1885) and EOD's residual sweep (EOD L1427-1514).
- **Issue category:** consistency across components (two components decide opposite policies for one position); intended against actual; competing sources of truth (examined: flow and state, failure handling, weakness).
- **Intended behaviour and source:** (1) CHECK2's docstring: "Per Rama's decision the system manages only system trades: we do NOT adopt, protect, or flatten it" (ORC L1800-1809, IS-022; an undated legacy attribution, RC-S032); (2) EOD's residual sweep: "Human / untracked positions (no local trade) are left alone per the system-trades-only policy" (EOD L1409-1417, L1430-1443, IS-019); (3) the 10-Sep record: "the system declared a position out of scope and then acted on it anyway ... Any repair has to choose a policy deliberately — flatten operator positions or leave them" ("REGISTERED AS ITS OWN ITEM. NOT FIXED", IS-116); (4) the 22-Jul record: the broker account is "system-only ... any position in the Zerodha book the system did not open is an anomaly, not a manual trade" (IS-121; the account identifier in that record is not reproduced); (5) the 10-Sep record itself shows an operator position in the account closed "by hand" (IS-116). All HISTORICAL; (1) and (4) are legacy attributions to Rama and conflict (IC-02).
- **Actual code path:** MIS L549-569 (candidates: product "MIS", quantity not 0, symbol present; no local-trade, ownership or blocklist filter); MIS L1216-1256 (verification counts every broker MIS position); ORC L1796-1885; EOD L1456-1480.
- **Actual behaviour and effective value:** FACT: an operator's MIS position is a candidate: its protective legs (none in the local store) are not cancelled, an exit is placed for its broker quantity, and a failure is reported CRITICAL as for a system trade (EM-S018, EM-S023, EM-S031, EM-S068). FACT: CHECK2 records the same symbol as a human order and does not act (RC-S031); EOD's residual sweep skips it at INFO (EM-S060). INTERPRETATION: within one closing session two A12 components treat one position as out of scope and one as in scope.
- **Evidence:** EM-S018, EM-S031, EM-S060, EM-S068; RC-S031, RC-S032; IS-116, IS-121.
- **Result and classification:** ISSUE (consistency across components), with the intent OPEN FOR RAMA: no project record states whether the broker account carries his own positions, or whether the close should flatten positions the system did not open. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: (d) cannot be assessed while the sources conflict (IC-02).
- **Severity or impact:** not minor: an exit order on a position the reconciler treats as the operator's; the alerts on it read as system-trade failures (IS-116).
- **Owner:** A12 (MIS selection, CHECK2's A12 side, the sweep).
- **Cross-reference:** EM-P03; RC-P09 (AR-10); EQ-18 (the sweep).
- **Rama:** question Q-01 (section 11).

##### AM-04 — PASS_2 has no upper time bound and the pass flags are in memory: a process started on a trading day at any time after 15:06 runs PASS_2 at its first poll, after the 15:09 cutoff and after market close included (ISSUE)
- **Area and flow:** `check_and_fire` (MIS L320-387) and the poll thread (MIS L389-420) after a start or restart after 15:06.
- **Issue category:** intended against actual; flow and state (a guard that one route has and another lacks: EOD's restart path bounds its recovery by 15:30, EQ-03, EQ-21); failure handling (no safe recovery on restart) (examined: logic, weakness).
- **Intended behaviour and source:** "both passes AND the post-pass verification finish before the EARLIEST possible broker action" (MIS L37-42, IS-003); CFG L90-95: both passes and the post-pass verify "complete before 15:09" (IS-052); CFG L104 `market_close` "cutoff for EOD-window checks" (IS-053). HISTORICAL.
- **Actual code path:** MIS L320-357 (`now >= check_2` claims the PASS_2 flag; no comparison with the cutoff, `market_close` or the service window); MIS L258-313 (flags, attempt counts and results in dictionaries).
- **Actual behaviour and effective value:** FACT: after a restart the dictionaries are empty, so at the first 5 s poll after 15:06 PASS_2 runs: it reads positions and places protected MARKET exits for any MIS position the broker still shows (EM-S015, EM-S016). INTERPRETATION: after 15:25 (the broker's square-off time on the current page, IS-150) or after 15:30 the broker is expected to show no MIS position, but a pass started then also cancels any local resting legs first (EM-S024); what the broker answers to an exit after the close is not established.
- **Evidence:** EM-S014 to EM-S016; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails: no mechanism bounds the pass (the absence of a guard is not a failing mechanism). Not given. Occurrence of a restart after 15:06: UNKNOWN / NOT ESTABLISHED (EM-U05).
- **Severity or impact:** not established (depends on the broker state at the time); not minor: it concerns restart recovery and exit orders.
- **Owner:** A12 (MIS); A01 (restart, unchanged).
- **Cross-reference:** EM-P04; EM-U05; EQ-21 (the same gap on EOD's scheduled path).
- **Rama:** not needed to classify.

##### AM-05 — MIS exits and cancels write no `orders` row and no trade change and carry no trade identity: the 03-Sep design made persistence a hard dependency of the protected MARKET that shipped on 10-Sep; the local trade is later closed by CHECK1 as an external close, and the reconciler's naked-position checks cannot see the working exit (ISSUE)
- **Area and flow:** MIS exits (MIS L860-899) and leg cancels (MIS L824-839) and their local record; the later close of the local trade (RC-S011 to RC-S023) and the reconciler's checks during the window (RC-S047, RC-S052).
- **Issue category:** flow and state (a state not updated; an order not recorded); intended against actual; consistency across components (closure attribution) (examined: failure handling, weakness).
- **Intended behaviour and source:** the 03-Sep design 4F.1: "mis_autosquareoff PERSISTS NOTHING ... A submitted exit rests at the broker INVISIBLE to the local store. CHECK9/G5b decide from local state ⇒ they see "no active SL" ⇒ a second sell ... HARD DEPENDENCY: C6 ships only alongside persistence"; "the tag must land in the same commit ... A fill would be unmappable, and would surface as EXTERNAL_UNATTRIBUTED" (IS-118); the closure vocabulary: own exits are attributed to their own leg (IS-112, IS-114). The comment MIS L581-583 records the fact ("this unit writes no orders row at all", IS-007). HISTORICAL.
- **Actual code path:** MIS L860-899 (exit, tag "mis_autosq_pass_1"/"_2"); L815, L963 (the only store calls, reads); no `insert_order`, no `track`.
- **Actual behaviour and effective value:** FACT: no `orders` row, no trade change, no tracking for any MIS exit or cancel (EM-S029). FACT (A12 reconciler): the local trade stays OPEN until CHECK1 finds the symbol absent and marks it CLOSED_MANUAL; with no own leg named, the verdict is EXTERNAL_UNATTRIBUTED and the alert CRITICAL "RMS/MANUAL CLOSE" (RC-S023, RC-S071). FACT: the protected MARKET (C6 / Block A) is in the code (EM-S027) and persistence is not. INTERPRETATION: the dependency the design set is not met; a MIS exit still working at the broker is invisible to CHECK9 and G5b (AR-15, AR-17) and to EOD (EQ-20).
- **Evidence:** EM-S027, EM-S029, EM-S067; RC-S023, RC-S070, RC-S071; IS-118.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (no persistence mechanism exists).
- **Severity or impact:** not minor: closure attribution and alerts of the system's own exits; a duplicate exit can follow (cross-reference). Occurrence: UNKNOWN / NOT ESTABLISHED (RC-U01, RC-U04).
- **Owner:** A12.
- **Cross-reference:** EM-P05 (parts i and iii); RC-P07 (AR-07); EQ-20; lead 2 (section 4.3).
- **Rama:** not needed to classify; the broader question of who follows A12's exits stays OPEN FOR RAMA under OIR A11-03 (carried, section 4.3).

##### AM-06 — The F1 restore cannot re-place the stop-loss on any failure path: it reads the SL row through a query that does not return the side, so it calls the adapter with an empty side, which raises before any broker call; its docstring says it re-places the SL "on EVERY failure path" (ISSUE; KNOWN DEFECT (provisional))
- **Area and flow:** `_restore_protection` (MIS L917-1131), called after a failed or unconfirmed cancel (L841-857) and after a raising exit (L900-908).
- **Issue category:** failure handling (no safe recovery; an undo that cannot work); intended against actual; consistency across components (the restore's field reads against the store query) (examined: logic, flow and state).
- **Intended behaviour and source:** MIS L50-57: "F1 _restore_protection() re-places the SL leg on EVERY failure path" (IS-004); MIS L917-935: "This is the undo. It re-places the SL leg with the SAME parameters it had, read from the local orders row" (IS-009); the 03-Sep design RC-2 (no path may leave the position unprotected, IS-118). Recorded as a defect in the legacy itself: "state_store.py:1741's SELECT omits transaction_type, so side='' always — the known dead-code defect", "REGISTERED, NOT FIXED" (10-Sep, IS-116). HISTORICAL.
- **Actual code path:** MIS L963 (`SS.get_orders_for_trade`); SS L1739-1745 (SELECT order_id, leg, status, trigger_price, price, qty_requested, qty_filled); MIS L134-149 (`_row_get` returns the default for a missing field); MIS L995, L1037-1044 (side "", order type "SL", variety "regular"); ZA L560-562, L2093-2096 (`ValueError` for a side outside `_VALID_SIDES`, L229); MIS L1047-1052 ("RESTORE FAILED (...) -- POSITION UNPROTECTED").
- **Actual behaviour and effective value:** FACT: every restore reaches `place_order(side="")`, which raises in validation before any broker call; the restore logs CRITICAL and returns the failure text; the history poll is never reached (EM-S030). FACT: when the symbol has no local trade (an operator position, AM-03) the restore returns "original SL parameters not found" (IS-116 records this second mode). INTERPRETATION: on every MIS failure path after a successful cancel, the position is left without its SL until a later pass, EOD or the reconciler acts (EM-S076, RC-S052).
- **Evidence:** EM-S026, EM-S030, EM-S074; the lines above; IS-116.
- **Result and classification:** ISSUE; KNOWN DEFECT (provisional). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT test (A01 AUDIT section 1.6): (a) holds: the code implements the restore for the case; (b) holds: by the store query and `_row_get`'s default the side is "" for every row, and the adapter's validation raises for certain, so the mechanism fails whenever the case occurs; (c) holds: the case (a failed cancel or a raising exit after the legs were cancelled) is one the code says it handles ("EVERY failure path") and it can arise under the documented set-up (the wired `StateStore`, MAIN L2233, L3361; broker rejections and unconfirmed cancels are recorded as occurring, IS-116, IS-117); (d) holds: the outcome contradicts every intent source found (IS-004, IS-009, IS-118; no source states that the restore may fail by design). Given (provisional), for ChatGPT's review (section 15).
- **Severity or impact:** not minor: an open MIS position is left without its protective stop-loss. Occurrence at runtime: UNKNOWN / NOT ESTABLISHED (no runtime evidence; the 10-Sep record is HISTORICAL).
- **Owner:** A12 (MIS); A03 (the query, unchanged); A04 (the adapter's validation, unchanged).
- **Cross-reference:** EM-P05 (part ii); AM-07 (the paths that skip the restore); AR-17 (G5b as the later re-protection).
- **Rama:** not needed to classify.

##### AM-07 — Exit retries and acceptances: a PASS_1 retry re-places exits without checking the earlier attempt's working orders; an exit the broker accepts and later rejects leaves the legs cancelled with no restore attempt; an inconclusive PASS_2 is not retried (ISSUE)
- **Area and flow:** `check_and_fire`'s PASS_1 retry (MIS L337-357), the EXIT_SUBMITTED outcome (MIS L879-899) and the verification (MIS L1216-1256).
- **Issue category:** failure handling (a retry that can repeat an order; no recovery on a late rejection); flow and state (examined: intended against actual, consistency, weakness).
- **Intended behaviour and source:** F1 "on EVERY failure path" (IS-004); the PASS_2 gate's comment: "Without this gate PASS_2 would place ON TOP of a live remainder and both could fill" (MIS L700-712, IS-008); the 03-Sep design RC-3 (classify broker errors; "Today's 8 blind retries are the anti-pattern", IS-118). HISTORICAL.
- **Actual code path:** MIS L337-357 (attempt count, up to 3; inconclusive leaves the flag unset); MIS L445-456, L723-733 (the open-order gate in PASS_2 only); MIS L592-606, L1287-1289 (only the last attempt's order IDs kept); MIS L879-899, L1235-1247.
- **Actual behaviour and effective value:** FACT: a PASS_1 retry is a full new pass that places exits for every MIS position still shown, without reading the earlier attempt's open orders (EM-S075). FACT: an accepted-then-rejected exit is EXIT_SUBMITTED; the immediate verification reports MIS_REMAINS (or DEADLINE_BREACH) and no restore is attempted (EM-S076). FACT: a PASS_2 that returns inconclusive keeps its flag and is not retried (EM-S014). INTERPRETATION: a working PASS_1 exit and its retry can both fill (an over-close or reversed position); a late rejection leaves the position without its legs.
- **Evidence:** EM-S014, EM-S075, EM-S076; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the retry); (b) fails: a duplicate fills only if the earlier exit is still working when the retry reads positions, which is not certain. Not given. Occurrence: UNKNOWN / NOT ESTABLISHED (EM-U06).
- **Severity or impact:** not minor: duplicate exit orders and an unprotected position are possible.
- **Owner:** A12.
- **Cross-reference:** EM-P21; EM-U06; AM-06; AM-08.
- **Rama:** not needed to classify.

##### AM-08 — The cancel verification counts COMPLETE as cancelled, so a protective leg that fills during the cancel lets the exit go ahead, sized from the read taken before the cancel; PASS_1 never re-reads the quantity (ISSUE)
- **Area and flow:** `_verify_cancelled` (MIS L1177-1214) and the exit sizing (MIS L744-752, L810-812).
- **Issue category:** logic (a terminal state read as the wanted state); flow and state; intended against actual (examined: failure handling, consistency).
- **Intended behaviour and source:** the per-symbol docstring: "cancel that symbol's resting MIS protective orders -> VERIFY the cancellation -> only then submit the exit. ... If an exit is submitted while a protective order for the same symbol is still live, BOTH can fill and a long 1 becomes a short 1" (MIS L703-712, IS-008); the serialisation note "two exits in flight, reversing the position" (MIS L64-72, IS-005); the PASS_2 gate's comment "Quantity and residual are separate problems" (IS-008). HISTORICAL.
- **Actual code path:** MIS L1177-1214 (CANCELLED, REJECTED and COMPLETE terminal); MIS L752 (quantity from the top-of-pass read); MIS L733-734, L810-812 (no re-read when PASS_1 left no order).
- **Actual behaviour and effective value:** FACT: a leg that filled during the cancel is treated as cancelled (EM-S024, EM-S025); the exit is sized from the earlier read (EM-S020, EM-S022). INTERPRETATION: if the SL filled during the cancel, the position is already closed and the MIS exit opens a reverse position of the same size.
- **Evidence:** EM-S020, EM-S022, EM-S024, EM-S025.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds; (b) fails: the reverse position follows only if a leg fills inside the cancel window, which is not certain. Not given.
- **Severity or impact:** not minor: a reversed position at the close is possible. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12.
- **Cross-reference:** EM-P06; AM-07; EQ-19 (the same shape in EOD's promotion).
- **Rama:** not needed to classify.

##### AM-09 — Stale timing texts: the MST docstring example and the MAIN comment still give the pre-03-Sep schedule (15:07, 15:10, 15:12) (ISSUE (minor))
- **Area and flow:** the timing build (MST L80-155) and its wiring comment (MAIN L3323-3337).
- **Issue category:** intended against actual (documentation that differs from the code and configuration) (examined: consistency).
- **Intended behaviour and source:** the 03-Sep schedule move (MIS L37-46, IS-003; CFG L58-95, IS-051, IS-052).
- **Actual code path:** MST L87 ("15:00 < 15:07 < 15:10 < 15:12 < 15:17"); MAIN L3323-3327 ("at 15:07/15:10, ahead of Zerodha's earliest equity cutoff (CAS 15:12)").
- **Actual behaviour and effective value:** FACT: the built schedule is 15:03, 15:06, 15:09 with EOD at 15:17 (EM-S008, EM-S010); the two texts describe the replaced schedule (EM-S009, EM-S010).
- **Evidence:** EM-S008 to EM-S010.
- **Result and classification:** ISSUE (minor). FACT. KNOWN DEFECT not considered: (a) fails (no mechanism).
- **Severity or impact:** minor: basis — the texts change no time, order or state.
- **Owner:** A12 (MST, the MAIN comment's subject).
- **Cross-reference:** EM-P07 (MST part); A02 L-06 (the loader's defaults; inherited, section 4).
- **Rama:** not needed.

##### AM-10 — The broker's MIS square-off time: the legacy texts give 15:10 or 15:12 for closing-auction stocks and the locked decision 15:20, while the broker's current pages give 3:25 PM with no separate closing-auction time; which rule applied in 2026 is not established (UNKNOWN / NOT ESTABLISHED, with a recorded conflict)
- **Area and flow:** the closing timeline: the MIS cutoff 15:09 and the EOD time 15:17 against the broker's square-off.
- **Issue category:** intended against actual (a configured value against its stated external basis); consistency across sources (examined: logic).
- **Intended behaviour and source:** LD P1: "15:17 gives 3min buffer before Zerodha RMS auto-square-off at 15:20" (IS-092); CFG L47-57: that claim "untraceable", corrected 28-Aug-2026 (IS-050); CFG L58-89 and MIS L16-46: CAS 15:12 (support page) or 15:10 (03-Aug post), non-CAS 15:25; "Rama's stated objective: two complete checks finishing 1 min before Zerodha's auto-squareoff" (legacy attribution, IS-051, IS-001, IS-003). FACT (web, 21-Dec-2026): the broker's support page gives 3:25 PM for equity, and its post of 26-Dec-2025 announced the move from 3:20 PM to 3:25 PM (IS-150). Conflict IC-03 (LD P1 against CFG L47-57; the legacy texts against the current pages).
- **Actual code path:** MST L146-155 (15:03, 15:06, 15:09); MW L194-205 (15:17).
- **Actual behaviour and effective value:** FACT: the code applies the configured 15:09 cutoff, earlier than every broker time named in any source, as the configuration's rule ("never design to the LATER of two conflicting broker deadlines") states (EM-S001, EM-S005, EM-S006).
- **Evidence:** EM-S001, EM-S004 to EM-S006; IS-050, IS-051, IS-092, IS-150.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED (with a recorded conflict): the broker rule for closing-auction stocks in the period the legacy system ran is not established from current sources (EM-U01); the code's schedule matches its configuration's stated rule (MATCH part). FACT (web); HISTORICAL. KNOWN DEFECT not considered.
- **Severity or impact:** not established.
- **Owner:** A12 (the schedule's use); A02 (the keys, unchanged).
- **Cross-reference:** EM-P20; EM-U01; A02 V-09 (inherited, section 4).
- **Rama:** question Q-02 (whether the 15:03 and 15:06 passes remain Rama's intent against the broker's current time).

##### AM-11 — The MIS blocklist: its docstring says a successful trade self-corrects the entry, which no code does; its count rises when the persist failed; entries leave only by TTL (ISSUE (minor))
- **Area and flow:** `MisLearnedBlocklist` (MBL L58-160), written on a MIS-block rejection (A10's call site) and read in shadow by the screener (A07's call site).
- **Issue category:** intended against actual (documented behaviour not implemented); failure handling (a write error logged only) (examined: flow and state, weakness).
- **Intended behaviour and source:** MBL L15: "a successful trade self-corrects (stays unblocked)" (IS-012); CFG `mis_filter` (enabled, shadow, `ttl_days` 1; IS-060). HISTORICAL.
- **Actual code path:** MBL L85-100 (`record_block`; count after persist), L147-160 (`_persist_locked` swallows a write error); no removal method; SCR L148, L565-581 (shadow reader).
- **Actual behaviour and effective value:** FACT: no code records a successful trade in the blocklist; an entry stops blocking only by its TTL (1 day); the telemetry count rises also when the persist failed (EM-S070 to EM-S073).
- **Evidence:** EM-S069 to EM-S073.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails for the self-correction (no mechanism); for the count, (b) fails (a persist failure is not certain).
- **Severity or impact:** minor: basis — the reader runs in shadow (CFG L170-181), so no signal is dropped at the committed values; the TTL of 1 day bounds an entry's life.
- **Owner:** A12 (MBL); A07 and A10 (the call sites, unchanged).
- **Cross-reference:** EM-P19.
- **Rama:** not needed.

##### AM-12 — Runtime of the MIS unit: whether its passes placed or filled any exit, whether any of its CRITICAL alerts reached the operator, and whether a retry duplicated an exit, are not established (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the MIS passes at runtime.
- **Issue category:** UNKNOWN (runtime evidence needed).
- **Intended behaviour and source:** as AM-01 to AM-08.
- **Actual code path:** as AM-01 to AM-08.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no runtime database, log or report of the live system survives in the baseline (INV-S015). The legacy records state that the MIS exit "has NEVER executed" up to 03-Sep (IS-117) and that PASS_1's exit was rejected on 10-Sep (IS-116); these are HISTORICAL runtime claims (Document 06, section 4.2).
- **Evidence:** EM-U02, EM-U05, EM-U06; INV-S015; IS-116, IS-117.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. HISTORICAL.
- **Severity or impact:** not established.
- **Owner:** A12.
- **Cross-reference:** AM-02, AM-04, AM-07; HO-U01.
- **Rama:** not needed.

### 5.4 MATCH records

Each row was examined under the six Document 04, section 5.3 categories; intent sources are HISTORICAL; actual behaviour is FACT unless marked.

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; owner; cross-reference |
|---|---|---|---|---|---|
| AM-20 | The timing build and its fail-closed checks | MST L36-37 "boot must FAIL CLOSED" (IS-011); CFG L96-102: a margin below the poll interval fails closed (IS-052) | MST L121-155 raises `MisSquareoffConfigError` unless the margin, poll interval, offsets and the order `entry_end < check_1 < check_2 < cutoff < eod_squareoff_time` hold; MAIN L3328-3337 builds once at boot, an error raising at boot | EM-S008, EM-S010 | MATCH. Owner A12; A02 L-02 (inherited, the load-time check) |
| AM-21 | The two check times from the cutoff and offsets | CFG L90-95: CHECK 1 = cutoff − 6m = 15:03, CHECK 2 = cutoff − 3m = 15:06 (IS-052) | MST L146-148 derives 15:03 and 15:06 from 15:09 | EM-S001, EM-S008 | MATCH. Owner A12 |
| AM-22 | One poll thread, per-date per-pass flags under one lock | MIS L64-72: "ONE poll thread, both passes, evaluated sequentially, with a per-date PER-PASS fired flag under one lock" (IS-005) | MIS L389-420 one daemon thread; L320-387 flags under `self._lock` | EM-S013, EM-S014 | MATCH (the in-memory flags after a restart are AM-04). Owner A12 |
| AM-23 | The product boundary: MIS only, CO excluded | MIS L80-89: "equity-MIS only and must NOT inherit CO eligibility" (IS-006) | MIS L514-530, L563: product "MIS" after trim and upper-case; CO and an absent product excluded | EM-S018; EM-S019 (HISTORICAL: CO "has never been placed in production") | MATCH (the ownership question is AM-03). Owner A12 |
| AM-24 | Exit side and quantity | MIS L745-751: the broker quantity, not `trades.qty_filled`, is the basis (IS-007 family, the code's own comment) | side by the sign of the broker quantity; quantity `abs(broker qty)` (MIS L744, L752) | EM-S020 | MATCH (the sizing after a leg fill is AM-08). Owner A12 |
| AM-25 | PASS_2's gate on a still-working PASS_1 order | MIS L700-712: PASS_2 must not place on top of a live remainder (IS-008) | MIS L723-733, L756-812: one open-order read; a still-open PASS_1 order is cancelled first; a failed read or cancel gives CANCEL_FAILED with no exit; a fresh quantity re-read follows | EM-S021 | MATCH (in-process only; after a restart the PASS_1 IDs are lost, AM-04). Owner A12 |
| AM-26 | Market protection on the MIS exits | CFG L366-377: PASS_1 1.5 %, PASS_2 2.5 % (IS-055); the broker rule from 1-Apr-2026 (IS-151) | MIS L861-868 passes the configured percent for MARKET (and SL-M); the adapter accepts 0.1 to 10.0 (ZA L231-246, A04's) | EM-S027; SN-S090 | MATCH. Owner A12; A04 (the adapter field) |
| AM-27 | Per-item failure isolation and pacing | LD EOD7 (stagger, none after the last, IS-095); CFG L360 `inter_order_delay_ms` (IS-054) | MIS L900-915: an exception per symbol is recorded and the loop continues; 500 ms between items, not after the last | EM-S074 | MATCH. Owner A12 |
| AM-28 | The bounded cancel verification | MIS L50-57 F2 and L95-108: poll to a bounded deadline (5 s budget, 0.25 s polls) (IS-004) | MIS L1177-1214, L106-107 | EM-S024 | MATCH (what counts as cancelled is AM-08). Owner A12 |
| AM-29 | IST clock and the holiday skip | A01's time contract (IS-162 family; A01 C11 as recorded); MIS L320-325 holiday return | `now_fn=time_authority.now_ist` (MAIN L3364); a trading holiday returns False (MIS L320-387) | EM-S011, EM-S014 | MATCH (the schedule is absolute IST, not session-relative, as CFG L87-89 itself states). Owner A12 |
| AM-30 | The blocklist's TTL, fail-open read and shadow use | CFG L170-181 (`mis_filter` enabled, shadow, `ttl_days` 1, IS-060) | MAIN L3055-3059 TTL from CFG; MBL `is_blocked` fail-open; the screener logs the would-drop in shadow | EM-S070, EM-S073 | MATCH (the docstring's self-correction is AM-11). Owner A12; A07 (reader) |

### 5.5 Handoffs to other topics

- A14 (notifier): none new; AM-02 records the A12 call only.
- A01 (restart): none new; AM-04 records the A12 side.
- A07 and A10 (blocklist call sites): none new.

### 5.6 Totals

AM records: ISSUE 10 (AM-01 to AM-09 and AM-11), UNKNOWN / NOT ESTABLISHED 2 (AM-10, AM-12), MATCH 11 (AM-20 to AM-30). KNOWN DEFECT (provisional) given 1 (AM-06). OPEN FOR RAMA 1 (AM-03). IDs AM-13 to AM-19 are not used.

### 5.7 Could not establish

- The broker's answer to a protected MARKET exit placed after 15:25 or after 15:30 (AM-04): not established from static evidence.
- Which broker rule applied to closing-auction stocks in 2026 (AM-10; EM-U01).

### 5.8 Draft questions about intent for Rama (plain wording; not asked here)

- Q-01: Does the broker account the system uses also hold your own (manual) positions? For a position the system did not open, what should happen: at the close, square it off or leave it alone; during the day, only note it, alert you, or stop new trades (the reconciler's choice, AR-10)?
- Q-02: The broker's current page gives 3:25 PM for the MIS auto-square-off. Is the 15:03 / 15:06 / 15:09 schedule still what you intend, or should the passes be placed relative to the broker's time?
