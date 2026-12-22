##### RV-01 — Every kill of an earlier day ends at the next start without an operator, a HARD_KILL included; the premises on which this rests hold only in part (ISSUE)
- **Area and flow:** `clear_stale_state` at a start (KS L315-364; MAIN L2255-2260).
- **Issue category:** intended against actual (sources that differ: IC-01, A01 IC-27); weakness (a safety net that was not built).
- **Intended behaviour and source:** LD G5c: "hard_kill ALWAYS requires manual --resume flag"; a soft kill ends "IF the original triggering condition has cleared" (IS-092; IS-088, IS-098, IS-099, IS-049). Against it Rama's decision of 20-Jun-2026: every kill of an earlier day clears at the next start, whatever its type (IS-149, IS-013, IS-112, IS-151; its tests, IS-202, IS-275), with the premise that "the safety net shifts from "block startup" to the EOD report's analysis of what was cleared". The comment of the older change FIX-127 beside the call adds a second one: "if the trigger was legitimate, startup reconciliation will re-trigger it within seconds" (IS-044). Later legacy notes keep the decision and name its limits: it "is the guarantee, chosen deliberately", with a compensating control (IS-132); a cause that the reconciliation does not find again "is silently lifted" (IS-138); the backstops hold only for conditions that can be found again, and an exception for HARD_KILL was proposed and not built (IS-137). HISTORICAL; the later decision is the one the code follows.
- **Actual code path:** KS L331-363; MAIN L2257-2260; the test is the date only.
- **Actual behaviour and effective value:** FACT: neither the cause, the positions nor the broker is looked at. First premise: FACT: no code evaluates a cleared kill (RR-S102; RV-15). Second premise: FACT: a broken capital sum, a wrong clock, a missing stop, a rejected token come back by their own trigger; a failed commit, a failed write of an entry and a failed protection are past events and do not come back; three failed polls come back only while the broker still fails and an order is watched (RR-S081; TB-S022). FACT: "earlier" is judged by the machine's own date before the clock is checked (RR-S072); a machine date that is ahead ends a kill of the same day. FACT: the morning check's list of permitted repairs names a clear of earlier kills ("kill_switch_prior_day_clear") that no code carries out (RR-S100); only the start clears.
- **Evidence:** KW-S064, KW-S066; RR-S011 to RR-S014, RR-S064, RR-S072, RR-S080, RR-S081, RR-S100, RR-S102.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION (the premises). KNOWN DEFECT considered: (d) fails: the decision of 20-Jun-2026 wants the clear. Not given.
- **Severity or impact:** not minor: after a HARD_KILL the next day trades although nobody has looked at its cause. HISTORICAL: on 10-Sep-2026 the start cleared an emergency kill of the day before (missing exits) in this way, at 08:15:21 (`docs/audit/MIS_SQUAREOFF_REJECTION_IDEA_10-Sep-2026.md` L47-64); the start of 17-Jul-2026 cleared the operator's pause of the day before (`docs/audit/q9_batch5_post_restart_capital_18jul2026.md` L262).
- **Owner:** A13 (A01 IC-27, handed over: "A13's to raise"); A20 (the morning check's list).
- **Cross-reference:** RR-P01; A01 S-05, C7b, A01 IC-27; A12 EJ-10 (the operator documents; group TG10, unchanged); BK-03, KE-17.
- **Rama:** the decision is on record and is not asked again; whether the analysis was a condition of it is question Q-02 (section 10.1).

##### RV-02 — The same-day clear of a scheduled kill looks at the first stored cause and at three trade statuses only (ISSUE)
- **Area and flow:** `auto_clear_scheduled_kill` (KS L366-429; MAIN L2262-2265).
- **Issue category:** logic and calculation; flow and state (examined: intended against actual).
- **Intended behaviour and source:** the two scheduled kills may clear at a start of the same day "as long as no open positions"; "Emergency kills still require manual --resume" (IS-044, IS-010, IS-164); the audit of 04-Jul-2026: the clear "ignores EXITING trades" (IS-139). HISTORICAL.
- **Actual code path:** KS L377-407 (state, exact reason, count of OPEN, PARTIAL and PENDING_FILL).
- **Actual behaviour and effective value:** FACT: an emergency SOFT_KILL that comes after 15:15 is not stored (KE-03); the row keeps the scheduled reason, and a restart without open trades clears it although an emergency kill was raised. FACT: a trade marked EXITING with an exit order that is not filled does not count as open, and neither does one in PENDING or UNKNOWN_IN_FLIGHT, whose entry may have reached the broker; the clear then goes through while a position may be held (KW-S065, RR-S034).
- **Evidence:** KW-S036, KW-S065; RR-S014, RR-S034, RR-S086.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION (the held position). KNOWN DEFECT considered: for the second cause after 15:15 (c) fails: neither the code nor a source names it; for the unfilled exit (c) is not established: the comment says "as long as no open positions", but which trades were to count as open is A03-32, OPEN, and the audit's sentence is a finding, not an intent. Not given.
- **Severity or impact:** not minor: a start that should halt does not halt, and the emergency cause is not stored. After the 15:15 and the 15:17 kill no entry follows, because the entry window (to 15:00, CFG L47) is over; the same scheduled reason raised by the square-off inside the daily-loss sequence can stand at any hour, and entries are then taken again (RV-13).
- **Owner:** A13.
- **Cross-reference:** KE-03, KE-10; KW-P03; RV-13; A09 LR-08 (EXITING trades in the replay, unchanged); A03 P-07 and A03-32 (the same three statuses in the store's methods; unchanged, not asked again).
- **Rama:** not needed to classify.

##### RV-03 — Neither operator route asks about cause, positions or an unfinished flatten, and one of the two clears a HARD_KILL without a second step (ISSUE)
- **Area and flow:** `main.py --resume` (MAIN L2283-2292) and `resume.sh` with the clear script (RSH L24-38; CKS L48-86).
- **Issue category:** consistency across components; weakness (a missing guard); intended against actual.
- **Intended behaviour and source:** "confirm root cause first" (IS-036), "fix the root cause FIRST ... otherwise it re-trips" (IS-035), "verify capital + positions, confirm the root cause is handled" (IS-157), "DO NOT restart immediately" (IS-155); the refusal without `--force` is there "precisely because an emergency kill" re-trips when its cause is not fixed (IS-151). For `--resume`: "Clear HARD_KILL/SOFT_KILL and allow startup from HALT scenario" (IS-037, IS-089, IS-092). HISTORICAL.
- **Actual code path:** the lines above; KS L756-789.
- **Actual behaviour and effective value:** FACT: the advice stands in texts only; no route prints the open positions, the token's state or an unfinished flatten, and on a clear the script's own line names the state but not the reason (RR-S053). INTERPRETATION: the class's CRITICAL line with state, reason and actor appears on the same terminal before it (KS L1043-1047), because the script sets up no logging of its own. FACT: `--resume` clears either kill with one flag, when a session row exists; without one it clears nothing and the start ends with exit 3 (RR-S016); the script asks for `--force` (RR-S052). FACT: with `--status` or `--dry-run` the flag `--resume` also clears and then ends; without the flag `--status` ends in a HALT with exit 4 before it prints anything, so it shows nothing in the one case in which an operator asks for the kill (RR-S017; A01 C5, B-05, kept).
- **Evidence:** RR-S015 to RR-S018, RR-S050 to RR-S057, RR-S080, RR-S090.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (no mechanism for the checks; the two flags do what their own texts say).
- **Severity or impact:** not minor: a HARD_KILL can be lifted while positions are open and its cause exists.
- **Owner:** A13; A01 (the flag and its other effects, C5, B-05, unchanged).
- **Cross-reference:** RR-P02 to RR-P05; KE-02; A01 R19 (the operator's route, answered by evidence: `resume.sh`); A01-05 (OPEN, not asked again).
- **Rama:** not needed to classify.

##### RV-04 — A kill that the start itself raises has three different ends, and one of them can repeat again and again, ten seconds after each end, although the recovery is meant not to loop (ISSUE)
- **Area and flow:** kills raised between the clears and "System Active" (MAIN L2814-2825, L3866-3899, L3960-3961), the exit codes and the service manager (UNIT L33-35).
- **Issue category:** consistency across components; failure handling; flow and state.
- **Intended behaviour and source:** an active kill after the first reconciliation: "aborting", exit 1 (IS-047, IS-089); the unit restarts 1 and 2 "so system can recover mid-day" and not 4, "manual --resume required" (IS-212); a failed recovery run of the end of day "alerts the operator (no auto-retry loop)" (IS-240); the pending list of 01-Aug-2026: two steps of a start can raise a kill (IS-146); a contingency note of 06-Aug-2026 gives the operator a branch per exit code: at 3 "Do NOT run `resume.sh`" (IS-264). HISTORICAL.
- **Actual code path:** FM L1887-1888 with MAIN L2814-2825 (exit 3); MAIN L3894-3899 (exit 1); ORC L423-455 (after the question); EOD L380-387, L1777-1816.
- **Actual behaviour and effective value:** FACT: (a) in the capital replay: exit 3; (b) at the question: exit 1; (c) after the question: the process stays up with entries blocked (A01 C41). INTERPRETATION (RR-S020), by the unit file as declared (RV-38): nothing restarts the process after (a) on that day; after (b) the service manager restarts it 10 seconds after the process has ended (with a HARD_KILL only when its flatten is done), and that start ends with 4; (d) when the recovery run fails before its own clear and no trade is open, its scheduled kill stays, the start ends with 1 (or 2), the next start clears the kill, repeats the run and fails again, as long as the cause lasts; each repeated run sends a CRITICAL message, the first run of a day without a row sends none (RR-S103).
- **Evidence:** RR-S014, RR-S019 to RR-S023, RR-S060, RR-S062, RR-S103.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION (what the service manager does after (a) and (b); (d)). KNOWN DEFECT considered for (d): (b) fails: with an open trade the next start is a HALT, and a cause that passes ends the row of starts. Not given.
- **Severity or impact:** not minor for (d); (a) to (c): the operator gets three pictures of one state. Occurrence: UNKNOWN / NOT ESTABLISHED (RR-U02); HISTORICAL: (a) is recorded for 10-Aug-2026 (KE-19).
- **Owner:** A13 (the kill's effect); A01 (C4, C41, the steps and codes, unchanged); A12 (EQ-03, the recovery at a start, unchanged); A17 (the unit).
- **Cross-reference:** RR-P12; A01-19 (each later reconciliation is followed by a kill question: AGREED; not reopened); A12 EQ-04; A04 TT-15 (the watcher's text for such an end), A09 FL-01, LR-04 (a failed replay that raises the kill), LR-05 (a rebuilt record that the reconciler's check 7 turns into a kill), kept; A09-57 (OPEN, not asked again).
- **Rama:** not needed to classify.

##### RV-05 — A stop makes no trace of an unfinished flatten, and four routes end the process or its connection without waiting for one (ISSUE)
- **Area and flow:** the wait for the flatten at a stop (MAIN L1628-1656) and the ends of the process that do not wait (MAIN L2814-2825, L3894-3899, L4285-4293; a HARD_KILL raised during the stop).
- **Issue category:** failure handling; flow and state.
- **Intended behaviour and source:** `drain_flatten` is called "before tearing anything down" (IS-024); an outside stop waits 15 seconds and then writes "POSITIONS MAY REMAIN OPEN AT THE BROKER"; "Draining last would pull the DB out from under a live flatten" (IS-042, IS-121); M-C8: "an unflattened book is far worse than a blocked caller" (IS-021). HISTORICAL.
- **Actual code path:** the lines above; MAIN L1773-1776, L1827-1830.
- **Actual behaviour and effective value:** FACT: the orderly stop waits 15 seconds (MATCH part), then writes the line and nothing else: no message, no row. FACT: not awaited are (a) the flatten of a kill at the start's question, whose process closes its connection and returns 1; (b) the flatten of a kill in the capital replay of the start, which does the same and returns 3 (RR-S023; HISTORICAL: 10-Aug-2026, KE-19); (c) the flatten of a kill raised by the stop itself (A04 RL-03, A11 LC-07), which starts after the wait; (d) any flatten when the stop comes before the signal handlers are installed. In all four the worker, which is no daemon thread, runs on with the process: in (a) and (b) until it has finished, in (c) and (d) until it has finished or the service manager's 30 seconds are over. FACT, answer to A01-11's dependency: when the limiter refuses a call during a stop, an exit or the cancel of a bracket counts as failed and goes to the retry list; the cancel of a resting stop or target is only logged and the exit follows all the same; a refused position read gives the local side and quantity, in the sweep it ends the sweep; a refused price read gives a MARKET order (KW-S058).
- **Evidence:** KW-S041, KW-S058, KW-S087; RR-S021, RR-S023, RR-S040 to RR-S044.
- **Result and classification:** ISSUE, with a MATCH part. FACT; HISTORICAL. KNOWN DEFECT: not considered for the missing trace (no mechanism); RL-03's provisional label stays with A04.
- **Severity or impact:** not minor: positions can stay open after a HARD_KILL with a log line as the only sign. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13; A01 (C14, C17, B-28, unchanged).
- **Cross-reference:** RR-P06; A01-11, A04-30 (OPEN, not asked again); A11-04 (which topic examines the stop route: OPEN FOR RAMA, not settled here).
- **Rama:** not needed to classify.

##### RV-06 — A flatten that was cut off is never taken up again (ISSUE)
- **Area and flow:** the next start after a HARD_KILL whose flatten did not finish; `resume.sh --force`; the trades left over.
- **Issue category:** flow and state; weakness (recovery without memory).
- **Intended behaviour and source:** "during HARD_KILL the system MUST NOT give up on flattening" (IS-020); "leaves no live INTRADAY position" (IS-117); the kill is stored "for restart recovery" (IS-003). No source says who ends the flatten after a restart; the incident guide tells the operator to check at the broker (IS-155). HISTORICAL.
- **Actual code path:** KS L1004-1047 (the loader restores the state, not the work); MAIN L2283-2292.
- **Actual behaviour and effective value:** FACT: the retry list is in memory; a start of the same day ends in HALT before the broker is connected; after a clear the trades without an accepted exit are ordinary open trades again; those already marked EXITING are left to the reconciler (KW-S089; A12 AR-30). FACT: the loader's CRITICAL line names the state and the reason, not that a flatten was unfinished, and nothing stored says so. INTERPRETATION: trades whose stop and target the flatten had cancelled stay without protection until a start passes the HALT and the reconciler places a stop at the first stop level, or sells or buys at market when the price is already beyond it (KW-S089; ORC L3159-3404).
- **Evidence:** RR-S031, RR-S040, RR-S050; KW-S089.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails (no code takes a flatten up again). Not given.
- **Severity or impact:** not minor: open and unprotected positions after a HARD_KILL. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13.
- **Cross-reference:** RR-P06; KE-10, RV-05, RV-07; A12 EQ-26.
- **Rama:** not needed to classify.

##### RV-07 — A HALT stops all management of open positions, and an entry that still works at the broker can fill during it without a stop (ISSUE)
- **Area and flow:** a start of the same day under an emergency kill (MAIN L2283-2290), with positions or entries at the broker.
- **Issue category:** intended against actual (sources that differ, IC-15); weakness; flow and state.
- **Intended behaviour and source:** HALT for an emergency kill of the same day (IS-037, IS-088, IS-098, IS-112). Against it the rule of 27-Jul-2026 for other start failures: "Halting does not prevent the bad outcome; it ENLARGES it" (IS-048), and ACTIONS K1, which names the class, "no exit management and no 15:15 / EOD squareoff", and leaves it open "after 4-Aug" (IS-112, IS-115). On 21-Jul-2026 a kill stored by hand ended the start in HALT; asked to choose between a halted service and one that takes entries, Rama chose to keep the evening's checks, so the kill was cleared and the service ran on (IS-244). HISTORICAL.
- **Actual code path:** MAIN L2283-2290; OM L530-588 (entries are cancelled by an orderly stop only).
- **Actual behaviour and effective value:** FACT: in HALT nothing of the trading process runs. INTERPRETATION: open positions then depend on the orders that rest at the broker, for intraday positions on the broker's own square-off, and on the operator (RR-S022). FACT: neither a crash, nor the kill, nor its flatten cancels a working entry; the running process places stop and target only after the fill. INTERPRETATION: such an entry can fill during the HALT and stays without protection until an operator acts.
- **Evidence:** RR-S010, RR-S022, RR-S034; KW-S044.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (the HALT is intended). Not given.
- **Severity or impact:** not minor. Occurrence: UNKNOWN / NOT ESTABLISHED (RR-U02).
- **Owner:** A13; A12 (EQ-23, the recovery that cannot run, unchanged); A10 (AX-01) and A12 (AR-23), entries in flight, unchanged.
- **Cross-reference:** RR-P07; IC-15; KE-07, RV-06; A12 EQ-23.
- **Rama:** the choice between HALT and a start that manages positions was left open in the legacy records: question Q-01 (section 10.1).

##### RV-08 — `resume.sh` stops the service before it looks at the kill and reports success whatever the start does (ISSUE)
- **Area and flow:** RSH L24-41 with CKS L48-79, also when the clear script is run alone.
- **Issue category:** logic (order of steps); failure handling (examined: intended against actual).
- **Intended behaviour and source:** "Stops the service, clears the kill switch in the DB ..., then restarts it UNDER systemd"; a refused clear: "NOT starting the service" (IS-035, IS-151): MATCH part, the order itself. The runbook's first step is a look at the state with the clear script (IS-157); two investigations of July 2026 state what a clear beside a running process leaves: "DB = INACTIVE, trader memory = still killed" (IS-252); the contingency note of 06-Aug-2026 first asks which kill it is and allows `resume.sh` for a scheduled reason only (IS-264). HISTORICAL.
- **Actual code path:** the lines above.
- **Actual behaviour and effective value:** FACT: (a) the stop comes first: a flatten that still runs is awaited for 15 seconds, runs on beside the rest of the stop and is ended by force after 30 seconds at the latest (RV-05), also when the clear is refused afterwards because `--force` is missing; the script then does not start the service. (b) With `--dry-run` and a SOFT_KILL nothing is cleared, but the service is stopped and started again; under an emergency kill of the same day that start ends in HALT (exit 4), so a mere look takes the service and its exit management down; with a HARD_KILL the script does not start it again. (c) A failed stop is ignored; the clear then changes the row and not the running process. The same holds when the clear script is run alone beside a running service, which it does not check: it reports "cleared", the process keeps its kill, `/health` and the metrics show none, and the next start finds none (RR-S055). (d) The script ends with 0 after 3 seconds and does not show whether the start got past its checks or the hours of its guards; outside the window the kill is cleared and nothing runs. (e) UNKNOWN: whether the watcher starts the service after the script's `reset-failed`, in the seconds before the clear or after a refused clear, when the last exit was not 0 (RR-S066; RV-16; A04 TT-14, kept). If it does, that start ends in HALT again; before the clear it can leave a cleared row and no running service.
- **Evidence:** RR-S050, RR-S052, RR-S054, RR-S055, RR-S061, RR-S066.
- **Result and classification:** ISSUE, with a MATCH part. FACT; UNKNOWN / NOT ESTABLISHED for (e); HISTORICAL. KNOWN DEFECT considered: (d) fails for (a) (the header states this order); (c) fails for (b) (no text offers the option through this script). Not given.
- **Severity or impact:** not minor: (a) one forgotten word ends the exit of all positions; (b) a look can take the service down; in (c) and (d) the stored kill is gone while the old process still refuses entries or nothing runs.
- **Owner:** A13.
- **Cross-reference:** RR-P08; RV-05; A04 TT-13, TT-14.
- **Rama:** not needed to classify.

##### RV-09 — The operator texts give four different ways out of a kill; one of them does not work, one leaves no trace and one ends in a paper process (ISSUE)
- **Area and flow:** the incident guide, the runbooks, the recovery guide, the crash-test documents and the watcher's message, for the step after a kill.
- **Issue category:** intended against actual (documents that differ: IC-11, IC-13, IC-14); consistency across components.
- **Intended behaviour and source:** `resume.sh`, with `--force` for a HARD_KILL (IS-035, IS-144, IS-151, IS-157, IS-158). Against it: "Restart with: `sudo systemctl start trading-system`" after a HARD_KILL (IS-155); "manual: clear DB + restart" for the 15:15 kill (IS-158); `main.py --resume` (IS-171, IS-173, IS-175, IS-211; the watcher's message, A04 TT-19). HISTORICAL.
- **Actual code path:** MAIN L184-191, L2283-2292; UNIT L33-35; KS L313.
- **Actual behaviour and effective value:** FACT: a plain start on the day of an emergency kill, or of a scheduled kill with an open trade, ends with exit 4 and stays down; after a scheduled kill without an open trade the plain start clears the kill by itself (RV-32). FACT: a change of the row works only for the next start and leaves no trace. FACT: `main.py --resume` without `--mode live` starts a paper process in the terminal, which does not end itself in the evening (RR-S052). The incident guide names the right way in one section (L51-59) and the wrong one in another (L114). Only the contingency note of 06-Aug-2026 gives a branch per exit code (IS-264).
- **Evidence:** RR-S050 to RR-S056, RR-S065; IV-S033, IV-S038.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT: not considered (texts).
- **Severity or impact:** not minor: after a HARD_KILL the operator's document leads to a service that does not come up, or to a process that does not trade live.
- **Owner:** A13; A04 (TT-19, unchanged); the documents belong to no topic (index rule 11).
- **Cross-reference:** RR-P09; IC-11, IC-13, IC-14; A12 EJ-10 (the daily runbook on exit 4; group TG10); A01 R19 and A01 IC-65 (answered by evidence, not asked again); BK-09.
- **Rama:** not needed.

##### RV-10 — The liveness check reads any stored kill as "parked by operator" and stays silent, so it gives no alarm after an emergency HALT, and none when the service does not start in the morning while the kill of the day before is still stored (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `classify_liveness` and `read_kill_state` (LP L138-190) with the row that the 15:15 kill leaves each day.
- **Issue category:** logic and calculation; failure handling (alarms); consistency across components.
- **Intended behaviour and source:** the check exists so that the service "can no longer die silently"; from 09:00 it must be up; "ALARM anything else"; silent only when "operator SOFT_KILL / HARD_KILL parked it -- a deliberate, recorded halt"; "a missed real death costs a trading session" (IS-213, IS-131). The incident guide and ACTIONS K1 promise "ONE CRITICAL" within about 5 minutes after an emergency HALT (IS-154, IS-115); the integrity audit notes that after 16:00 such a HALT has no CRITICAL until 09:00 (IS-136); expected_alarms expects a strong message at 09:00 (IS-161) (IC-12). A note of 21-Jul-2026 already says that the check "treats a persisted `SOFT_KILL` as `OPERATOR_HALT` and stays silent" (IS-244). HISTORICAL.
- **Actual code path:** LP L149 (the state only; no date, no actor), L184-187.
- **Actual behaviour and effective value:** FACT: every wired kill is automatic (TB-S001, TB-S002), and the check names each of them an operator's halt. FACT: on an ordinary day the 15:15 kill stays in the row until the next start clears it, so a service that never starts on the next trading day is silent for this check on the whole day. FACT: other messages remain: the watcher's WARNING for exit 3 and 4 and the second pre-flight at 09:14, whose failing check on the health server is always sent (RR-S096, RR-S097).
- **Evidence:** RR-S063, RR-S096, RR-S097, RR-S099; TB-S031.
- **Result and classification:** ISSUE; KNOWN DEFECT contested. FACT; HISTORICAL. (a) holds (the alarm for a service that is down); (b) holds (with a kill in the row it is silent every time); (c) holds (a service that is not up at 09:00 is the case the check names, and the 15:15 kill is stored each day). (d): by its purpose, its words "operator ... parked it" and the operator documents the outcome contradicts every source; by its table (`state IN ('SOFT_KILL','HARD_KILL')`: SILENT), its comment ("an active kill makes main() halt by design", IS-213) and its design note ("parked ⇒ inactive is expected", IS-131) the silence under any active kill is intended. Not given; both readings stated.
- **Severity or impact:** not minor: the alarm built for a silent day is off in the most ordinary form of it. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13 (what the stored state means: an old kill, an automatic kill); A15 (the check); A14 (the messages).
- **Cross-reference:** RR-P10; IC-12; BK-07; A01 C25; A04 TT-42, TT-43.
- **Rama:** the contested reading (KD-3, section 10.2).

##### RV-11 — The readers of the stored kill do not agree on what an unreadable row means (ISSUE)
- **Area and flow:** the start, the clear script, the health server, the metrics, the morning checks, the liveness check (RR-S070, RR-S098).
- **Issue category:** consistency across components; failure handling.
- **Intended behaviour and source:** "an unreadable kill switch must never be able to silence a real death" (IS-131, IS-213); KS3 "DO NOT overwrite with INACTIVE on startup" (IS-071). HISTORICAL. No source gives one rule for all readers.
- **Actual code path:** KS L1010-1032; CKS L55-63; HS L49-62, L150, L229-234; LP L138-157; PFS L69-70; `scripts/gemini_premarket_brief.py` L124-137.
- **Actual behaviour and effective value:** FACT: the start and the clear script take it for no kill (the script then says "already INACTIVE", returns 0, and `resume.sh` starts the service); the metrics show INACTIVE; `/health` answers "not ok"; the morning brief and the liveness check say UNKNOWN; the morning check gives a warning. INTERPRETATION: the one reader whose answer decides about trading is the one that reads it as "no kill".
- **Evidence:** KW-S014 to KW-S016; RR-S070, RR-S076, RR-S097, RR-S098.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered with KE-06: (c) not established for the read error; (d) fails, because no source gives one rule for all readers. Not given.
- **Severity or impact:** not minor. Occurrence: UNKNOWN / NOT ESTABLISHED (KW-U02).
- **Owner:** A13; A15 (the health server, the metrics, the liveness check, the morning brief); A20 (the morning check).
- **Cross-reference:** RR-P11; KW-P06; KE-06 (the loader itself; this record concerns the readers side by side).
- **Rama:** not needed to classify.

##### RV-12 — The documented restore steps (four operator texts) and the new empty database of the recovery guide replace or remove a stored kill, and no text says so (ISSUE)
- **Area and flow:** the restore of the database in four operator texts and the new empty database in the recovery guide.
- **Issue category:** flow and state; weakness (examined: intended against actual).
- **Intended behaviour and source:** assumption A18 of the legacy list: the kill survives a restart (IS-164); a HARD_KILL is cleared by an operator with `--force` on the same day (IS-151). The guide's own section on a kill does not mention its restore steps (IS-159); the incident guide, the deployment guide and the runbook hold the same restore without a word on the kill (IS-261). HISTORICAL.
- **Actual code path:** the sections of the four texts (IS-159, IS-261); KS L1010-1032 (no row: INACTIVE).
- **Actual behaviour and effective value:** FACT: the 01:00 copy holds as a rule the 15:15 SOFT_KILL of the day before, which the next start clears; an empty database holds no kill. INTERPRETATION: a kill raised since the copy, a HARD_KILL included, is gone after either step, without a clear, a record or `--force`, and a start then trades.
- **Evidence:** RR-S073, RR-S078.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT: not considered (no mechanism).
- **Severity or impact:** not minor: a restore on the day of a HARD_KILL reopens trading; it is an operator's step, so it needs an operator who does not know of it.
- **Owner:** A13 (the effect on the kill); A03 (the restore; its guide is a document without a topic, index rule 11).
- **Cross-reference:** RR-P15; A03 J-19 (the four procedures, unchanged).
- **Rama:** not needed to classify.

##### RV-13 — A process that ends inside the daily-loss sequence can lose the halt, and once the square-off has reset the day's sum, the loss counts from zero after a clear on that day (ISSUE)
- **Area and flow:** the sequence message, square-off, kill (MAIN L774-815); the next start of the same day; the two loss checks (FM L1330-1361; RE L684-731).
- **Issue category:** flow and state; failure handling; logic (examined: intended against actual).
- **Intended behaviour and source:** the order of the sequence is documented (IS-041; its tests, IS-274); a daily-loss kill ends with a new day (IS-099: "Daily loss limit → check date is new day"; IS-170: "Auto-clears next day"); the kill survives a restart (IS-164); the audit of 05-Jul-2026: a clear and a restart "grants a fresh 3% budget the same day" (IS-137). HISTORICAL.
- **Actual code path:** MAIN L780-815; EOD L363-387, L466-475, L529-544, L559-565; KS L377-407.
- **Actual behaviour and effective value:** FACT: the kill with the reason `daily_loss_limit_breached` is stored last, after a square-off that can take minutes. A crash, a forced end or a stop in between leaves, depending on the moment, no kill and no run (before EOD L369, for example while the alert goes out), for a moment a run IN_PROGRESS without a kill (EOD L364-383), the square-off's own scheduled kill with a run IN_PROGRESS (from EOD L383 until the run is marked COMPLETE, EOD L465-475), the same kill with a run COMPLETE (from there up to its `resume`, EOD L539), or no kill and a run COMPLETE (after EOD L539, while the daily summary is sent, and before MAIN L811). In the case of the scheduled kill with a run IN_PROGRESS, with no open trade, the next start of the same day clears the kill, repeats the run, sets the day's realised sum to 0 and takes entries again, although the message "halting new trades" was sent; with an open trade the HALT names the wrong cause. A run IN_PROGRESS without a kill is repeated in the same way, with an open trade too. With the scheduled kill and a run COMPLETE, and no open trade, the next start clears the kill and repeats nothing; the sum is 0 only when the reset (EOD L531) had run. In the last case the next start takes entries at once, whether a trade is open or not. FACT: the square-off sets the sum to 0 also on the undisturbed way, so after an operator's clear the kill and the gate before a trade both count from 0; when that reset did not happen, both still see the loss (RR-S082).
- **Evidence:** TB-S032 to TB-S034, TB-S081; RR-S082, RR-S087.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails: neither the code nor a source names an end of the process inside the sequence; the reset to 0 is the recorded finding of A12 EQ-07 and A09 FL-10. Not given.
- **Severity or impact:** not minor: trading can go on after the daily loss limit was reached. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13 (the kill that is stored last); A12 (EQ-07), A09 (FL-10), unchanged.
- **Cross-reference:** RR-P13, TB-P05; BK-32; RV-02.
- **Rama:** not needed to classify.

##### RV-14 — The only halt that the baseline offers an operator is the stop of the service: it ends the management of open positions, stores no halt, and the next start trades without a question (ISSUE)
- **Area and flow:** `systemctl stop` as an emergency measure; MAIN L4249-4278; UNIT L33; TW L181-187.
- **Issue category:** weakness (a missing control); consistency across components (examined: intended against actual).
- **Intended behaviour and source:** stopping the service is "THE ONLY HALT THAT WORKS TODAY", and what is lost with it (IS-123); the runbook's emergency steps: "SOFT" = stop the service, "HARD" = kill the process, "NUCLEAR" = the same and cancel all orders by hand (IS-156): words that mean something else than SOFT_KILL and HARD_KILL; the incident guide's "Emergency Stop": stop the service and "manually close ALL positions" at the broker (IS-262); an investigation of July 2026 calls the stop the "Emergency Halt" that exists (IS-252); a stop during the day through the kill switch needs four steps, stop, set the kill, start, HALT (IS-143; the liveness check honours it, IS-213), and does not outlast the morning start (IS-138). HISTORICAL.
- **Actual code path:** the lines above.
- **Actual behaviour and effective value:** FACT: entries, exit management, the 15:15 and the 15:17 steps end; nothing is stored about a halt; no part starts the service again that day after an orderly stop, and the next start asks nothing. FACT: "HARD" and "NUCLEAR" of the runbook close no position. INTERPRETATION: after a forced end the watcher can start the service again (A04 TT-14). FACT: a stop, a SOFT_KILL set by hand while the service is down, and a start give a stored halt (exit code 4 until a clear or the next day's start); the liveness check honours it as "parked" (LP L42-46). No script of the baseline sets that kill (TB-S002); a legacy record claims one use, on 16-Jul-2026 (IS-141, IS-245). Between 09:00 and 16:00, and only while no kill is stored, the liveness check reports a plain stop like a death; under a stored kill, the 15:15 one included, it is silent (RV-10).
- **Evidence:** RR-S058; TB-S002; IV-S036.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT: not considered (no mechanism).
- **Severity or impact:** not minor: see BK-04; the runbook's words can be taken for the states of the kill switch.
- **Owner:** A13; A01 (the stop); A04 (TT-14, TT-26, unchanged); the runbook belongs to no topic (index rule 11).
- **Cross-reference:** RR-P14; BK-04; IC-09; A01-14 (stopping trade is not ending the process: principle AGREED).
- **Rama:** not needed to classify.

##### RV-15 — The daily report's "Kill Switch Events" counts the automatic clears only and never a raised kill (ISSUE)
- **Area and flow:** the daily report's section on the kill switch, the evening script, the dashboard (RR-S097, RR-S102).
- **Issue category:** consistency across components; weakness (an incomplete trace); intended against actual.
- **Intended behaviour and source:** the analysis of cleared kills in the end-of-day report as the safety net of the automatic clear (IS-013, IS-149); the report's own comment wants the clears shown there, "reclassified, not hidden", and says that "A genuine future KILL/CRITICAL" event would count (IS-239); a note of 24-Jul-2026 already states that raised kills are not written to `system_events` (IS-246). HISTORICAL.
- **Actual code path:** DR L254-272, L574-582; SM L195-211, L465-478, L592-618; `ops_dashboard/backend/services/system_health.py` L658-678; `ops_dashboard/backend/services/audit.py` L204-275.
- **Actual behaviour and effective value:** FACT: `KILL_AUTO_CLEARED` is the only event type with the word KILL that any code writes, so "Kill Switch Events" counts clears, normally one a day, and a raised SOFT_KILL or HARD_KILL never appears there. FACT: the stored classification "emergency" is evaluated by nothing. FACT: the dashboard shows each clear as a success (audit screen, with the former state and reason) or as healthy (health screen); it shows a raised kill only while the row holds it. FACT: the evening script counts raised kills of both kinds from the day's log file (SM L592-601, L618-619) and does not read the clears.
- **Evidence:** KW-S066; RR-S095, RR-S097, RR-S102.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails: no code writes an event for a raised kill (A03 Q-03). Not given.
- **Severity or impact:** not minor: the operator's daily report gives no sign of a HARD_KILL of the day under its own heading for it.
- **Owner:** A13 (the events); A15 (the reports, the evening script, the dashboard).
- **Cross-reference:** RR-P10, KW-P09; KE-17; RV-01; A03 Q-03.
- **Rama:** not needed to classify.

##### RV-16 — Whether a start ever ended in HALT, whether a HARD_KILL was ever cleared and by which route, what was installed and which configuration values were in force, and whether the watcher can start the service inside `resume.sh` (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the runtime occurrence and the installed files of this part.
- **Issue category:** none (examined: failure handling).
- **Intended behaviour and source:** not applicable. The legacy texts claim single cases that do not all agree: a HARD_KILL cleared with `deploy/resume.sh --force` on 19-Jun-2026 (`docs/SYSTEM_MAP.md` L341), a SOFT_KILL cleared by `--resume` on 18-Jun-2026 (L895-902), a HALT on 16-Jul-2026 at 10:55:22 (IS-141, IS-245) and on 21-Jul-2026 at 11:37:53, the second cleared by `deploy/resume.sh` (IS-154, IS-244); the integrity audit finds no HALT, no HARD_KILL and no resume in July 2026 (IV-S036). The entry of 20-Jun-2026 tells of a HALT with exit 4 in the morning after a rejected session, resumed by hand (IS-149). HISTORICAL.
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no database, log or machine state is in the baseline. The local configuration files are not opened (D-07), so every threshold and time in sections 5 to 7 is the committed value, a FACT about the file only (IV-U01; A07 RP-11).
- **Evidence:** RR-U01 to RR-U04; IV-U01; IV-S036; RR-S066, RR-S101; A01 B-40; A04 TT-14; A07 RP-11.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** none claimed.
- **Owner:** A13; A17 (the installation).
- **Cross-reference:** KE-19, BK-10.
- **Rama:** not needed; no recollection is asked for.
