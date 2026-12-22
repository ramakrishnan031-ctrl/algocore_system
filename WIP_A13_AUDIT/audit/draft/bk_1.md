##### BK-01 — A rejected broker session gives a HARD_KILL when the order monitor meets it first and a SOFT_KILL otherwise; the HARD_KILL then starts a flatten that must use the same rejected session (ISSUE)
- **Area and flow:** the authentication failures of the order monitor, the reconciler and the token check, and the kill that each raises (MAIN L727-752, L3390; ORC L717-736); the flatten that follows the hard one.
- **Issue category:** intended against actual (conflicting sources: A01 IC-43, A04 IC-19); consistency across components; logic (an action that its own cause prevents).
- **Intended behaviour and source:** SOFT_KILL for an authentication failure: the crash-test table (IS-170), the token monitor ("Does NOT trigger hard_kill", reserved "for capital/DB drift", IS-216), the reconciler (IS-097, IS-222) and module 34 for both failure callbacks (IS-089). HARD_KILL after three broker errors in a row: IS-040, IS-057, IS-217. HISTORICAL. No source says what a flatten can do without a valid session.
- **Actual code path:** OM L640-654 (own counter, fixed value 3) to MAIN L736 (`hard_kill`); ORC L730-736 and TM L215-224 with MAIN L3390 (`soft_kill`); KS L1855-1909, L2015-2140.
- **Actual behaviour and effective value:** FACT: with an order on the watch list the order monitor asks first and the kill is hard; without one it is soft (TB-S028). FACT: the flatten works with the same client, and the process never reads a new token (A04 AU-11). INTERPRETATION: a rejected session refuses the cancels, the position reads and the exits of this flatten alike, so it changes nothing at the broker, retries for two hours and then reports each trade as failed. The stops and targets at the broker stay, and nobody watches them, because the monitor has stopped (BK-06).
- **Evidence:** TB-S014, TB-S022 to TB-S028, TB-S042; KW-S050, KW-S056; A04 AU-10, AU-11, CS-03, MO-07; A01 C3.
- **Result and classification:** ISSUE (A13's side: which kill, and what the kill can do). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (the sources differ). Not given.
- **Severity or impact:** not minor: the kind of kill decides whether the same day needs an operator with `--force`, and the flatten cannot do its work. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13; A04 (AU-10, AU-11, CS-03, MO-07, unchanged); A01 (C3, the unused token mark, unchanged).
- **Cross-reference:** TB-P01; A04-09 (Rama's answer on the history: OPEN; one coordinated policy is a Phase 2 input; the entry names this question of A13); A01 IC-43.
- **Rama:** not needed to classify. The question of the kind of kill is A04-09's open part and is not asked again.

##### BK-02 — The stored reason, the actor and the message of six causes do not say what happened (ISSUE)
- **Area and flow:** the `reason` and `triggered_by` of the raise calls (TB-S001, TB-S003) and the messages of the MAIN callbacks; they are all that `--status`, the event, the row of a clear and the operator have.
- **Issue category:** consistency across components; weakness (an unclear trace); intended against actual (examined: failure handling).
- **Intended behaviour and source:** the reason exists so that an operator can act on it: "Check reason" (IS-150), "Fix the root cause FIRST" (IS-153), the analysis of what was cleared (IS-013); the event carries kind and reason (IS-094). For the texts: "FIX-128 Fix C: ... 3 consecutive API failures" (IS-040); the daily-loss text "market-closes all positions" (IS-041) against the delivery rule (IS-117). HISTORICAL.
- **Actual code path:** MAIN L666-671, L699, L744-749, L785-788, L820-843; OM L871-875, L1125-1126; OP L3795-3815, L4422-4437.
- **Actual behaviour and effective value:** FACT, six cases: (1) an orphan's reason holds two order IDs and no cause; its message shows the broker ID as "Reason" (A04 MO-19). (2) All protection failures share the text "LIMIT_TRIPLE exits failed after ENTRY filled", also a failed write of rows and a leg that could not be watched (13 sites, TB-S053). (3) The API message says "3 consecutive broker API failures" for an authentication failure and for any configured number, and it is sent also when the kill failed (BK-08). (4) The 15:15 reason and message hold the literal time, whatever time is configured. (5) The actor "auto" stands for two causes, "order_monitor" for a soft and a hard one. (6) The daily-loss message says "Closing all positions", while delivery stays.
- **Evidence:** TB-S003, TB-S012, TB-S013, TB-S030, TB-S035, TB-S036, TB-S053, TB-S055; A01 C23 (e) and (g), handed to A13.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: for the orphan's arguments A04 MO-19 holds the finding; for the others (a) fails or, for (6), (d) fails (the callback's own docstring says "all positions"). Not given.
- **Severity or impact:** not minor: after an orphan or a protection kill the operator has to search the logs for the cause before a clear; (4) is minor at the committed time.
- **Owner:** A13; A04 (MO-19, unchanged); A14 (the message texts).
- **Cross-reference:** TB-P04, TB-P05 (the text); A01 C23 (e), (g) and A01 IC-50; KE-03, KE-17.
- **Rama:** not needed to classify.

##### BK-03 — The evening script's SOFT_KILL "for tomorrow" is cleared by the next start, so a violation found in the evening stops nothing on the next day, while its report says that a kill was triggered and must be cleared by hand (ISSUE)
- **Area and flow:** `trigger_soft_kill` and the report of the evening script (SM L893-903, L716-733, L950-966); `clear_stale_state` at the next start.
- **Issue category:** intended against actual (sources that differ, IC-19); consistency across components; flow and state.
- **Intended behaviour and source:** "trips SOFT_KILL for tomorrow on a genuine safety violation" (SM L10-22, IS-214) and four later texts (IS-199, IS-236 to IS-238), against Rama's decision of 20-Jun-2026: every kill of an earlier day clears at the next start, "System Manager EOD" named; the kill "is dated its RUN time ... so it clears as prior-day" (IS-149, IS-013). HISTORICAL.
- **Actual code path:** SM L957-962 (nothing stored under an active kill; the date of the evening otherwise); KS L331-363.
- **Actual behaviour and effective value:** FACT: on an ordinary day the 15:15 kill is active at 18:45, so nothing is stored; otherwise the row carries the evening's date and the next day's start clears it. In both cases the next day trades. FACT: the report says "SOFT_KILL triggered for tomorrow — manual deploy/resume.sh required"; the same script's check of a stored kill says "No action needed; ... do NOT run deploy/resume.sh for this". FACT: the reader that was to take over from the block ("Task B, later") does not exist in the baseline (RR-S102).
- **Evidence:** TB-S063; KW-S064; RR-S102.
- **Result and classification:** ISSUE (the code follows the decision; the script and its texts do not). FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (c) hold; (d) fails: the decision of 20-Jun-2026 wants this outcome. Not given.
- **Severity or impact:** not minor: six checks (position, trade and loss limits, the integrity of the database, a HARD_KILL of the day) have a message as their only effect, and the message says something else.
- **Owner:** A13 (the kill); A14, A18 (the script and its schedule).
- **Cross-reference:** TB-P09; IC-19; KE-17; RV-01.
- **Rama:** not needed to classify; his decision of 20-Jun-2026 is on record.

##### BK-04 — The running system has no control with which an operator can raise a kill, although a locked decision, an operator document and a control screen speak of one (ISSUE)
- **Area and flow:** the ways by which a person can stop entries or flatten during a session (TB-S002).
- **Issue category:** intended against actual (sources that differ, IC-09); weakness (a missing control).
- **Intended behaviour and source:** locked, 02-Jul-2026: the dashboard gets "emergency halt" and "manual square-off" (IS-142); `fire_now` for an "operator emergency shutdown" (IS-084, IS-230); "Manual trigger" among the causes of a HARD_KILL (IS-155); the screen of 17-Aug-2026 with a "Full Trading Stop" (IS-232). On the other side: the operator's soft kill "DROPPED" (Rama, 25-Jul-2026; IS-123, IS-148), the control plane "NEVER BUILT ON THE TRADING SIDE" (01-Sep-2026, IS-147). HISTORICAL.
- **Actual code path:** WHR L364, L406 (two routes); `ops_dashboard/backend/api/operations.py` L46-87 (requests without a server).
- **Actual behaviour and effective value:** FACT: no route, script or signal of the baseline raises a kill in the running process, and a written row does not reach it (KW-S007). What an operator has is the stop of the service, which ends all management of positions (RR-S080 to RR-S085; RV-14).
- **Evidence:** TB-S002; KW-S007; RR-P14 and its statements; IV-S037 (d), IV-S042.
- **Result and classification:** ISSUE (sources that differ; the latest decision on the soft kill is the drop). FACT; HISTORICAL. KNOWN DEFECT: not considered (no mechanism).
- **Severity or impact:** not minor: an emergency stop by a person is not possible without giving up the management of open positions.
- **Owner:** A13; A15 (the control screen); A12 (`fire_now`).
- **Cross-reference:** TB-P10; IC-09; A01 IS-9.14 and A06 WI-25 (addresses that never existed); RV-14.
- **Rama:** not needed to classify; what he wanted at the end is question Q-03 (section 10.1).

##### BK-05 — Limits of the kill that A13 owns stand in the code only: the flatten's retry times and its two-hour end, and the 30 minutes of the token check (ISSUE (minor))
- **Area and flow:** KS L85, L1075-1108, L2017; MAIN L3394; beside them the configured limits of the same family (TB section 10).
- **Issue category:** weakness (fixed values); consistency across components.
- **Intended behaviour and source:** "Zero Hardcoding ... settings" and "System behavior must be fully controlled via configuration" (IS-061) against the module texts that give the values as constants (IS-009, IS-020). HISTORICAL.
- **Actual code path:** the lines above.
- **Actual behaviour and effective value:** FACT: 5, 15 and 45 seconds, 2.0 hours and 1,800 seconds are in force and have no key. FACT: the number 3 for a broker failure stands in four places, two with a key (CFG L356, L741) and two without (OM L648, ORC L730); the operator's guide names the first key only (IS-163), so a change of it changes one breaker of four.
- **Evidence:** TB-S028, TB-S042, TB section 10; KW-S056.
- **Result and classification:** ISSUE (minor), treated as A01 C23 and A04 MO-46 treated fixed values of the same family. FACT; HISTORICAL. KNOWN DEFECT: not considered (no mechanism fails).
- **Severity or impact:** minor: basis, no effect at the present values.
- **Owner:** A13 (the flatten, the wiring value); A04 (MO-46, unchanged); A12 (the reconciler's 3); A09, A05, A11 (the other fixed values of the table: LR-11, LF-16, unchanged).
- **Cross-reference:** TB-P12; A02 K-30; A01 C23.
- **Rama:** not needed.

##### BK-06 — The breaker that raises the HARD_KILL ends the order monitor for good, and with it the only parts that would record a late entry fill, protect it or cancel the entry (ISSUE)
- **Area and flow:** the order monitor's two breakers (OM L640-689), its stop, and the state in which the flatten starts.
- **Issue category:** flow and state; failure handling; consistency across components.
- **Intended behaviour and source:** "auth is dead, no point polling" and the stop of the monitor (IS-078, IS-217); "3 consecutive -> fire hard_kill" (IS-217); a HARD_KILL cancels the open orders (KE-07's sources). The token message says that the monitor "continues managing existing SL/TGT orders" (IS-216; A04 AU-10). No source describes the state after both, the stop of the monitor and an entry that still works. HISTORICAL.
- **Actual code path:** OM L650-653, L677-688 (callback, then the stop event); no code starts the monitor again.
- **Actual behaviour and effective value:** FACT: three failed polls in a row, across all orders and within one cycle if three orders are watched (A04 MO-07), are enough. FACT: from then on no entry fill is recorded, no stop or target is placed for it, no entry is cancelled at its time-out, no resting stop is polled and the 15:15 step does not run in that process (TB-S025). INTERPRETATION: together with KE-07, an entry that works at that moment can fill unprotected; check 2 of the reconciler is the only part left (IS-224), and it spares delivery (TB-S064), so a delivery entry that fills then has no broker trigger until a restart.
- **Evidence:** TB-S022 to TB-S025, TB-S064; KW-S044, KW-S045.
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails: no code of the breaker or the flatten handles an entry in flight. Not given.
- **Severity or impact:** not minor: an unprotected position after a short run of failed polls. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13 (what the kill leaves); A04 (MO-07, the count and the stop, unchanged); A12 (check 2).
- **Cross-reference:** TB-P11; KE-07, KE-09; A04 AU-10, MO-07; A12-10.
- **Rama:** not needed to classify.

##### BK-07 — For five of the six HARD_KILL causes the operator gets no message that a HARD_KILL is active (ISSUE)
- **Area and flow:** the messages around the six `hard_kill` calls (TB-S001, rows 18 to 23).
- **Issue category:** failure handling (alerts); consistency across components; intended against actual.
- **Intended behaviour and source:** module 18 leaves the message to the log: "logger CRITICAL fires alerter elsewhere" (IS-076; KS L62, "logger CRITICAL is the signal", IS-008); the design asks for HARD_KILL "+ critical alert" at a drift and "alert" at a failed capital check (IS-100); BL-2: "calls hard_kill + sends CRITICAL alert" (IS-198). HISTORICAL; every source found expects a message.
- **Actual code path:** KS L693-754 (no notifier call); MAIN L744-749 (row 18); OP L1539-1561, L3795-3815; FM L986-1040, L2473-2511; DH L238-260; `core/logger.py` L33 ("Does not send alerts").
- **Actual behaviour and effective value:** FACT: the logger sends nothing, so the CRITICAL lines stay in the files. FACT: a SOFT_KILL has its own alert (KE-45), the heavier state has none. For a failed write of the entry rows the operator gets a WARNING "ORDER REJECTED" for the symbol "unknown", while the entry is at the broker and the book is being flattened. The messages about a failed exit (A11), a capital difference (A09) or a trade that the flatten gives up after two hours (KE-10, KE-18) do not name the kill.
- **Evidence:** TB-S070; KW-S034, KW-S035.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails: no code sends this message (a missing message, not a failing one); the "alerter elsewhere" does not exist. Not given.
- **Severity or impact:** not minor: entries stop and positions are closed without the operator being told; the liveness check is silent under an active kill (RV-10). Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13; A14 (delivery).
- **Cross-reference:** TB-P07; A11-58 (whether failures written only to logs were meant to reach Rama: answered OPEN, not asked again); A10 AX-06; KE-14.
- **Rama:** not needed to classify.

##### BK-08 — When a kill cannot be stored, most callers neither try again nor tell the operator, and one tells him that the kill was made (ISSUE)
- **Area and flow:** a failing database write inside `soft_kill` or `hard_kill` at the 19 wired raise calls (TB-S071).
- **Issue category:** failure handling; consistency across components.
- **Intended behaviour and source:** "If persist fails, abort: no state change, no event" (IS-006, IS-019): the kill switch leaves the consequence to its caller, and no source says what a caller should do; "No silent failures" is the project's general rule (IS-062). HISTORICAL.
- **Actual code path:** MAIN L669-682, L698-721, L735-751, L811-815, L827-840; TM L199-224; OM L812-818, L860-867; OP L1541-1560, L3804-3820; FM L1019-1040, L2489-2511; DH L238-260.
- **Actual behaviour and effective value:** FACT, by what follows: (a) tried again by the trigger's own repetition: the clock, the reconciler's authentication count and its missing-stop check, the double trigger, the entry-side counter, the capital sums, the end-of-day run; (b) only if the event comes again: the daily loss (a next release over the limit), the capital difference, the live feed, the orphan (on the empty-history route the next pass, otherwise not); (c) not tried again: the 15:15 kill (its mark for the day is set before), the token kill (its mark is set before, A04 AU-09), the kill after a failed commit, after a failed write of the entry rows and after a failed protection. FACT: in the critical-failure, 15:15 and orphan callbacks the exception also skips the callback's own message; in the API callback the message "API Failure Hard Kill" is sent although no kill exists, and the token message "No new orders will be placed" goes out before its kill is tried. In no case does a message say that the kill failed; the log does.
- **Evidence:** TB-S011 to TB-S013, TB-S071; KW-S010, KW-S011.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (c) not established: no source names a failed write at a kill as a case that a caller handles, and none shows one. Not given.
- **Severity or impact:** not minor: entries go on, or an unprotected position stays, and the operator is not told, or is told that the system has stopped. Occurrence: UNKNOWN / NOT ESTABLISHED (TB-S072).
- **Owner:** A13; A04 (AU-09, unchanged); A09 (FL-10 (a)), A10, A12 (their callers).
- **Cross-reference:** TB-P08; KE-05.
- **Rama:** not needed to classify.

##### BK-09 — The operator documents describe triggers and effects of the kills that the code does not have (ISSUE)
- **Area and flow:** the incident guide, the daily runbook, the runbook, the crash-test table and the comments of the configuration, for triggers and effects; the texts on a restart are RV-09.
- **Issue category:** intended against actual (documented behaviour that the code does not implement); consistency across components.
- **Intended behaviour and source:** (1) HARD_KILL: "All positions being closed" (IS-150), "All open positions are being force-closed" and "System halts completely after closure" (IS-155), against Rama's rule that delivery survives (IC-10) and a process that stays up (IC-17; A01 IC-48). (2) "Daily loss limit exceeded (5% of capital)" (IS-153) against 3 percent (IC-18). (3) "Manual trigger" (IS-155; BK-04). (4) A wrong clock: "Automatic when skew drops" (IS-170) against an emergency kill that needs an operator on the same day (IC-08). (5) A 429 "then soft_kill" (IS-059, IS-093, IS-163; A04 RL-01). (6) "after this many consecutive failures, trigger SOFT_KILL" at a key that nothing reads (IS-058; A02 K-30). (7) The end-of-day resume as a setting (IS-054, IS-135; A02 K-14). (8) A stuck order monitor or reconciler: "SOFT_KILL" (IS-176). HISTORICAL.
- **Actual code path:** KS L1748-1760; CFG L316, L362, L744; TB-S027, TB-S040, TB-S046.
- **Actual behaviour and effective value:** FACT: the code follows the decision or the committed value in each case; the document differs. FACT for (8): none of the 23 raise calls looks at whether a component still works (TB-S001); that nothing outside the process does either is A01 C25.
- **Evidence:** the statements above; KW-S046, KW-S062; TB-S001, TB-S002, TB-S032.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (texts).
- **Severity or impact:** (1) is not minor: an operator who relies on the incident guide would take open delivery positions for closed; (8) is not minor either: a component that stands still raises no kill; the others are minor.
- **Owner:** A13 ((1) to (4), (8)); A04 ((5)), A02 and A05 ((6)), A02 and A12 ((7)), all unchanged; A20 (the documents).
- **Cross-reference:** IC-08, IC-09, IC-10, IC-18; A12 EJ-08 (the comment "close all positions"), EJ-10.
- **Rama:** not needed.

##### BK-10 — Which triggers ever fired, and whether the entry-side count ever reached three without an outage (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the runtime occurrence of the triggers of this part.
- **Issue category:** none (examined: logic, for KE-04).
- **Intended behaviour and source:** not applicable. The legacy texts name single events (a rejected session at a start, IS-149; drift events of Rs 10,000 that the ladder did not act on, IS-116) and expect the 15:15 kill each day and no hard kill by drift or a failed commit (IS-060). HISTORICAL.
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no log or database of the legacy period is in the baseline.
- **Evidence:** TB-U01, TB-U02; IV-S036.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** none claimed.
- **Owner:** A13.
- **Cross-reference:** KE-19, RV-16.
- **Rama:** not needed; no recollection is asked for.
