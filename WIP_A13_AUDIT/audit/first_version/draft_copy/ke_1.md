##### KE-01 — The texts say that a HARD_KILL blocks every order; at the baseline it blocks new entries only, as a SOFT_KILL does, and no exit asks the kill switch before it is sent (ISSUE)
- **Area and flow:** the meaning of the two kill states at the places that ask them (KS `is_active`; the entry checks of WHR, SP, RE and OP; the exit code of MIS, EOD, OP, ORC and TRM at the interface).
- **Issue category:** intended against actual (conflicting sources, IC-02); consistency across components (examined: flow and state, weakness).
- **Intended behaviour and source:** "block ALL orders" (KS L6-7, L694; M18 L13-21; IS-001, IS-070), exits included: "True only for HARD_KILL (soft_kill allows exits)" (KS L512-517, IS-002); decision 11: SOFT "ALLOWS EXITS", HARD "blocks ALL orders and dispatches an async FLATTEN" (IS-111); a hard kill stops "ALL orders + exits" (IS-170). On the other side: the last kill check is defined for the entry order only (LD OP-LM1, OP L38-41; IS-095, IS-218); the reconciler closes an entry filled under a HARD_KILL "immediately" (IS-224); the integrity audit asks whether the reconciler's protective orders should ask the kill and leaves it open (IA-P7-03, IS-134). HISTORICAL.
- **Actual code path:** KS L510-526; entries: WHR L566-568, SP L906-907, L1389, RE L516-519, OP L1050-1058, L1335-1343; the question "exit": ORC L2031-2032 and L4221-4222 only; TRM L272-276.
- **Actual behaviour and effective value:** FACT: `is_active("exit")` answers True only under a HARD_KILL, as its text says, but its only two callers use the answer to close a position, not to hold an exit back. INTERPRETATION: both states block the same entries; what a HARD_KILL adds is the flatten and the reconciler's closing of an entry in flight. The one exit-side order that a kill stops is the later placement of a missing target, and a SOFT_KILL stops it too (TRM). So the unread texts would lead a reader to expect that no other part sends an order during the flatten; at the baseline the square-offs, the emergency exits and the reconciler do (KE-10).
- **Evidence:** KW-S020 to KW-S027, KW-S089.
- **Result and classification:** ISSUE (sources that differ, which the code resolves one way). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails, because the sources differ. Not given.
- **Severity or impact:** not minor: which orders leave during a HARD_KILL depends on it. Whether it occurred: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13 (the meaning of the states); A10, A11, A12 (their own orders, unchanged).
- **Cross-reference:** KW-P01; IC-02; A01-14 (the exact effect of the two kills stays OPEN), A11-13, A11-14, A11-18, A11-33 (Rama answered OPEN; not asked again).
- **Rama:** not needed to classify; the subject is A01-14's open part.

##### KE-02 — `resume` is documented as "Manual operator action only" and accepts any caller, either kill state, any cause and a running flatten (ISSUE)
- **Area and flow:** the clear by `resume` (KS L756-789) and its three callers (MAIN L2291, CKS L74-77, EOD L536-544).
- **Issue category:** intended against actual; weakness (a missing guard); flow and state (examined: failure handling).
- **Intended behaviour and source:** "Manual operator action only" and a name "required for audit trail" (KS L756-767, IS-015); M18 "Manual operator action" (IS-074), "manual resume() only" (KS L61, IS-008; the test of `resume` from either kill, IS-077); LD EOD4 and M22: the end of day clears only its own soft kill, never an operator's (IS-096, IS-084). Against them the sources that name automatic clears (IC-04). HISTORICAL.
- **Actual code path:** KS L766-789: two checks, a name that is not empty and a state other than INACTIVE.
- **Actual behaviour and effective value:** FACT: the caller's name is stored but not compared; the stored cause, the open positions, the state of the flatten and the API-failure count are not looked at (KW-S061). FACT: while a flatten runs, a `resume` in the trading process sets INACTIVE and leaves the worker running (KW-S059); entries are then allowed beside a flatten that does not look for new positions (KE-09). At the baseline only the end-of-day routine can do this inside the trading process (KW-S062); the operator's two routes act before the process trades or while it is stopped.
- **Evidence:** KW-S059, KW-S061 to KW-S063, KW-S068; RR-S091.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT: not considered for A13's side (no mechanism in `resume` tests the caller, the state or the flatten); the end-of-day caller's own guard is A12 EQ-02, whose contested reading stays OPEN (A12-07).
- **Severity or impact:** not minor: a HARD_KILL can end without an operator (A12 EQ-02), and a kill can end while its flatten runs.
- **Owner:** A13 (`resume`); A12 (the end-of-day caller, EQ-01 and EQ-02, unchanged).
- **Cross-reference:** KW-P02, KW-P08; IC-04; A02 K-14 (the setting `auto_resume_kill_switch`, "dead config", IS-135); A12 EQ-01, EQ-02 (group TG10), A12-07; RV-03 (what the operator's routes check).
- **Rama:** not needed to classify; A12-07 is not asked again.

##### KE-03 — Only one cause of a kill is kept: a second cause leaves at most a log line, and one clear ends both (ISSUE)
- **Area and flow:** a second `soft_kill` or `hard_kill` while a kill is active; the clear that follows.
- **Issue category:** weakness (a state without memory of its causes); flow and state (examined: intended against actual).
- **Intended behaviour and source:** M18 KS6 and the docstrings: a second soft kill "is no-op", one under a HARD_KILL is "ignored" (IS-073, IS-006): MATCH part. No source says what should happen to the second cause at a clear; the texts on a clear speak of "the" cause: "Fix the root cause FIRST" (IS-153), "IF the original triggering condition has cleared" (IS-092). HISTORICAL.
- **Actual code path:** KS L573-584, L725-743 (raise); KS L773-789 (clear); one row (SCH L565-572).
- **Actual behaviour and effective value:** FACT: a second soft cause is written to the log at DEBUG, a second hard cause or a soft cause under a HARD_KILL at WARNING; the row, the event and `--status` show the first cause only. FACT: a rise from SOFT_KILL to HARD_KILL overwrites the soft cause. INTERPRETATION: after a clear, the cause that was not stored blocks again only if its own trigger fires again; an operator who reads the stored reason does not learn of it.
- **Evidence:** KW-S030, KW-S032, KW-S036, KW-S068; TB-S060.
- **Result and classification:** ISSUE, with a MATCH part (the no-op itself). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT: not considered (no mechanism for a second cause exists).
- **Severity or impact:** not minor: on an ordinary day the 15:15 kill is stored first, so an emergency cause after 15:15 stays unstored and the next start treats the kill as scheduled (RV-02).
- **Owner:** A13.
- **Cross-reference:** KW-P03; A12 EJ-08 (which reason stands after 15:17); TB-S063 (the evening script stores nothing under an active kill).
- **Rama:** not needed to classify.

##### KE-04 — The counter of "consecutive" API failures is never set back, so three counted failures over the whole life of the process raise the kill (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `record_api_failure` and `record_success` (KS L791-885), called by the signal processor.
- **Issue category:** logic and calculation; intended against actual (examined: flow and state).
- **Intended behaviour and source:** "api_failure_threshold consecutive failures" (KS L27-28, IS-004), "Reset the consecutive API failure counter on any successful API call" (KS L883), M18 L87-96 "Counter resets on any successful API call" (IS-074), CFG L355-357 "consecutive API failures before auto soft_kill" (IS-053), the test of the reset (IS-201; M18 asks for it, IS-077), "3+ consecutive broker API failures" (IS-153). HISTORICAL; every source agrees.
- **Actual code path:** KS L860-880 (count, compare); KS L882-885 (`record_success`); no production caller of `record_success` (search of the tracked `.py` files outside the tests).
- **Actual behaviour and effective value:** FACT: the count is 0 only at construction; it rises at each counted failure, also under an active kill, and no success lowers it. Committed threshold 3; deployed value UNKNOWN. INTERPRETATION: three entry-side time-outs or client-side waits spread over a day raise a SOFT_KILL that calls them consecutive; after a clear in the same process the next counted failure raises it at once (KW-S073).
- **Evidence:** KW-S070 to KW-S073, TB-S021; A04 RL-02 and its handoff to A13 (A04 AUDIT L3613: "A13's to classify").
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; HISTORICAL. (a) holds: the counter with its reset is the mechanism for "consecutive"; (c) holds: the texts name the case (a success between failures) and it is the ordinary course of a day; (d) holds: the outcome contradicts every source found. (b): the reset is written but never called; under the reading of the A09 AUDIT, section 1.6, (b) "fails only for unwired mechanisms", so the label is not given; if the mechanism is taken to be the wired counter itself, (b) holds, because every success between two failures is ignored for certain. Not given; both outcomes stated.
- **Severity or impact:** not minor: entries are blocked for the rest of the day. Occurrence: UNKNOWN / NOT ESTABLISHED (TB-U02).
- **Owner:** A13; A07 (the caller; RP-01, unchanged).
- **Cross-reference:** KW-P04; A04 RL-02 (A04-29); A07 RP-01 (one signal can add three counts).
- **Rama:** the contested reading (KD-1, section 10.2).

##### KE-05 — When the write of the state fails, a HARD_KILL neither changes the state nor starts the flatten (ISSUE)
- **Area and flow:** `hard_kill` (KS L721-753) and `_persist_state` (KS L934-1002).
- **Issue category:** failure handling (examined: intended against actual).
- **Intended behaviour and source:** KS9: persist first, "If persist fails, abort: no state change, no event" (IS-006); the write stays under the lock "ON PURPOSE (a failed write must not leave a believed-active kill unrecorded)" (IS-019); test: a failed write changes no state (IS-200): MATCH part. No source says what becomes of the open positions in that case; the flatten's own texts say that the kill switch "must always err toward flattening" (KS L1308-1332, written for the position read, IS-025) and that "an unflattened book is far worse than a blocked caller" (KS L1209-1210, written for the worker's start, IS-021). HISTORICAL.
- **Actual code path:** KS L727 (write) before L730-733 (memory) and L753 (`_run_cancel`); an exception leaves the method at L727.
- **Actual behaviour and effective value:** FACT: after a failed write no kill is in force, entries stay allowed, nothing is flattened and no alert or CRITICAL line comes from the kill switch; the exception goes to the caller, which logs it (BK-08). The same holds for `soft_kill`: entries stay allowed. The write waits up to 30 seconds for a locked database before it fails (KW-S012).
- **Evidence:** KW-S010 to KW-S012; TB-S071.
- **Result and classification:** ISSUE, with a MATCH part (KS9's order as written). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails, because KS9 states this outcome for the state and the event. Not given.
- **Severity or impact:** not minor: the case in which the database fails is also one in which a HARD_KILL is raised (rows that cannot be written, OP L1524-1561). Occurrence: UNKNOWN / NOT ESTABLISHED; a legacy note of 25-Jul-2026 reports no such failure up to then (IS-130, HISTORICAL).
- **Owner:** A13; A03 (the store, unchanged: R-33 is a MATCH for the order of the write).
- **Cross-reference:** KW-P05; TB-P08; A12 EQ-04.
- **Rama:** not needed to classify.

##### KE-06 — A stored kill that cannot be read, or whose state name is unknown, counts as no kill at the next start; one whose time cannot be read never clears by date (ISSUE)
- **Area and flow:** the loader (KS L1004-1047) in the trading process and in the clear script.
- **Issue category:** failure handling; weakness (a safety state that fails open) (examined: intended against actual).
- **Intended behaviour and source:** KS3: "DO NOT overwrite with INACTIVE on startup" (M18, IS-071); the state is persisted "for restart recovery" (IS-003); A18: a kill that does not survive a restart means "System runs without safety protection" (IS-164). The loader's own ERROR text says "starting INACTIVE" (KS L1017, L1029). The audit of 04-Jul-2026 names the unreadable time: a kill that stays for ever, "silent no-trade day" (IS-139). HISTORICAL.
- **Actual code path:** KS L1010-1032 (read error, unknown name); L1038-1041 (time); KS L333-334 (no time: no clear).
- **Actual behaviour and effective value:** FACT: a read error and an unknown name each give an ERROR line and a process that trades; the row is not changed and nothing compares it with the memory later (KW-S014, KW-S015). FACT: the clear script uses the same loader and then reports "already INACTIVE" (KW-S016). FACT: an unreadable time is not logged; the kill then blocks each start with exit code 4 until an operator clears it, a scheduled soft kill without an open trade apart.
- **Evidence:** KW-S013 to KW-S016; RR-S013, RR-S070, RR-S071.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) and (b) hold; (d) fails, because the loader's own text states the outcome; (c) not established (no source shows such a row or error). Not given.
- **Severity or impact:** not minor: entries would be taken under a stored kill. Occurrence: UNKNOWN / NOT ESTABLISHED (KW-U02).
- **Owner:** A13; A03 (handed the point over, A03 AUDIT L2665).
- **Cross-reference:** KW-P06, RR-P11; RV-11 (the start side and `resume.sh`).
- **Rama:** not needed to classify.
