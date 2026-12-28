from lib import F
f=F('../asm/rec_xt.txt')
# XT-01
f.r("Of the seven classes of the framework the runner can give three.",
 "The exit codes of the snapshot, network and clean-up programs that the runner calls are not looked at. Of the seven classes of the framework the runner can give three after a run, and a fourth, CANNOT_TEST, when the scenario file is missing; that one is not saved as a result.")
f.r("path: `scenario_runner.py` L163-170, L193-207, L247-250, L276-306.",
 "path: `scenario_runner.py` L102-110, L163-170, L172-181, L193-207, L226-228, L247-250, L276-306.")
# XT-05
f.r("@@ XT-05 | ISSUE; KNOWN DEFECT (provisional), for check A only | The checker of the eight invariants cannot find a fault for A, C and D, and looks at a part only of B, E, F, G and H",
 "@@ XT-05 | ISSUE; KNOWN DEFECT (provisional), for check A and for the look for stuck signals in check G only | The checker of the eight invariants cannot find a fault for A, C and D, and looks at a part only of B, E, F, G and H")
f.r("""the eight invariants: capital rebuilt from the database must agree, orders and positions must agree with the broker (IS-052); legal states, a full chain with target order and release, no dead threads, recovery on every start (IS-053). HISTORICAL.
path: `invariant_checker.py` L21-89 (A), L92-134 (B), L137-165 (C, D), L168-198 (E), L201-263 (F), L266-308 (G), L311-340 (H).""",
"""the eight invariants: capital rebuilt from the database must agree, orders and positions must agree with the broker (IS-052); legal states, a full chain with target order and release, no signals left in a middle state, no dead threads, recovery on every start (IS-053). HISTORICAL.
path: `invariant_checker.py` L21-89 (A), L92-134 (B), L137-165 (C, D), L168-198 (E), L201-263 (F), L266-308 (G), L311-340 (H), L410-411 (`--quick`); `signals/webhook_receiver.py` L935; `signals/signal_processor.py` L897, L2034, L2393; `scripts/eod_cleanup.py` L110-112.""")
a=f.t.index("actual: FACT: (A) the available money"); b=f.t.index("impact: \"Capital balanced\" says nothing")
f.t=f.t[:a]+"""actual: FACT, one letter for each check, so that each can be treated by itself:
- **A (capital).** The available money is calculated as total less used less reserved, and then the four are asked to add up; that holds for any numbers. What the ledger gives is printed beside it and not compared. Without a row in the capital table A always fails.
- **B (every signal accounted for).** A list of end states stands in the code and is not used, so an unknown state counts as accounted for. The list of open states holds IN_PROCESS and not PROCESSING.
- **C (orders against the broker) and D (positions against the broker).** Always PASS; the text of the answer says that the comparison "requires running system".
- **E (legal states).** Looks for two patterns; the result of a third query is not used.
- **F (full chain).** Does not ask for the target order nor for the release after a close.
- **G (nothing left over).** Asks for signals that stand in IN_PROCESS. The program never writes this state into the table: the receiver only answers with it, the processor writes PROCESSING, and a comment in the clean-up program calls it a status that the pipeline never stores. So a stuck signal is never found. Threads are not looked at.
- **H (recovery).** Asks for a recovery event only after a start that is marked as a crash, and passes when there is no start at all.
- **The switch `--quick`** runs A, C and D only, the three that cannot find a fault. It is the runner's check before a scenario (XS-02).
evid: CR-T03, CR-S015; own reading of the written states (second reading, section 1.4).
result: ISSUE; KNOWN DEFECT (provisional), for check A and for the look for stuck signals in check G only. FACT. For A: (a) the comparison exists; (b) it can never find a difference; (c) a difference in capital is what it is for; (d) IS-052 wants the comparison with the rebuilt value. For the stuck signals in G: (a) the query exists; (b) it asks for a state that no row ever has; (c) a signal left in a middle state is what the framework names; (d) no source wants the query to find nothing. The label stands for no other check: for C and D (a) fails, no step compares with the broker, and the answer states this limit; for B, E, F, H, the threads in G and the switch (a) fails, no step looks at what is missing.
"""+f.t[b:]
f.r('impact: "Capital balanced" says nothing about the money. Three of eight checks give the same answer whatever happened.',
 'impact: "Capital balanced" says nothing about the money. Three of eight checks give the same answer whatever happened, but for a missing capital row. A signal that hangs in the processor is reported by no check.')
# XT-06
f.r("@@ XT-06 | ISSUE; KNOWN DEFECT (provisional), for the time window only |","@@ XT-06 | ISSUE; KNOWN DEFECT (provisional), for the time window and the alerts only |")
f.r("path: `exactly_once_verifier.py` L16-30, L33-43, L130-144.","path: `exactly_once_verifier.py` L16-30, L33-43, L130-144; `core/schema.sql` L862-865.")
f.r("(c) The query for alerts reads a table that no program fills, and every error of it counts as clean.",
 "(c) The query for alerts reads the table `telegram_alerts`, in which the table definitions want a row for every attempt to send; no program writes one (A03 H-14), so the answer is always clean, and every error of the query counts as clean too.")
f.r("result: ISSUE; KNOWN DEFECT (provisional), for the time window only. FACT; INTERPRETATION (rules of SQLite). For the window: (a) it is a switch of the tool; (b) it is shifted every time; (c) the framework gives it as the command; (d) nothing wants other hours. For the signals (b) fails, a second processing that reserves or orders again is found by the other checks; for the alerts (c) fails, the table is empty by design of the program.",
 "result: ISSUE; KNOWN DEFECT (provisional), for the time window and the alerts only. FACT; INTERPRETATION (rules of SQLite). For the window: (a) it is a switch of the tool; (b) it is shifted every time; (c) the framework gives it as the command; (d) nothing wants other hours. For the alerts: (a) the query exists; (b) it finds no row in any run; (c) alerts sent once are one of the four things that the framework names; (d) the framework and the table definitions both want the attempts to be there. For the signals (b) fails, a second processing that reserves or orders again is found by the other checks.")
f.r("impact: a check with a window can end CLEAN beside a double order inside the window.","impact: a check with a window can end CLEAN beside a double order inside the window; a doubled alert is never found.")
# XT-07
f.r("@@ XT-07 | ISSUE | The validator of states","@@ XT-07 | ISSUE; KNOWN DEFECT (provisional), for the given date only | The validator of states")
f.r('The help offers "\'today\' or YYYY-MM-DD"; a date has no effect and all rows are taken, which is wider, not narrower. Names that the program writes and the list lacks (for example QUEUE_FULL, PLACEMENT_FAILED) are reported as violations.',
 'The help offers "\'today\' or YYYY-MM-DD"; only the word "today" has an effect, and with a date all rows of all days are taken. Names that the program writes and the list lacks (for example QUEUE_FULL, PLACEMENT_FAILED and the bare REJECTED) are reported as violations.')
f.r("path: `state_machine_validator.py` L15-113, L116-160, L244.","path: `state_machine_validator.py` L15-113, L116-160, L244; `signals/signal_processor.py` L435-437.")
f.r('result: ISSUE. FACT. KNOWN DEFECT considered: for the changes (a) fails, no step reads one; for the date all four hold in the letter, but the outcome is a wider check than asked and no wrong "clean", so no label is given.',
 'result: ISSUE; KNOWN DEFECT (provisional), for the given date only. FACT. For the date: (a) the switch is read and offered; (b) a date never narrows the rows; (c) the help names the case; (d) nothing says that a date should do nothing. The same kind as the switch `--force` in XT-03. For the changes of state (a) fails, no step reads one; for the missing names (a) fails, no step compares the list with the program.')
f.r('False alarms are possible with newer states.','False alarms are possible with newer states, and with a date also from other days.')
# XT-08
f.r("so the second run does not start from the state of the first.",
 "so the second run does not start from the state of the first. A run that failed is only printed and does not change the answer IDEMPOTENT; with one run nothing is compared.")
f.r("path: `idempotency_tester.py` L35-50, L81-113, L150-153.","path: `idempotency_tester.py` L35-50, L81-113, L129-130, L150-153.")
# XT-09
f.r("For the comparison and the broker (a) fails.","For the comparison (a) fails, no step compares a value; for the broker (a) fails, no step rebuilds from it, and the tool says so itself.")
# XT-10
f.r("the loop that deletes them does not end. INTERPRETATION:","the loop that deletes them does not end. The runner has a step `network_block`; it waits until the block has ended, so nothing could be tried during it, and no scenario uses it. INTERPRETATION:")
f.r("(d) fails, the two options are meant as they are by the tool's own help.","for `--manual` and `--latency` (d) fails, the two options are meant as they are by the tool's own help; for the second call and `--status` (a) fails, no step asks whose block it lifts.")
f.r("path: `network_controller.py` L106-125, L208-209, L229-230, L243-251.","path: `network_controller.py` L106-125, L208-209, L229-230, L243-251; `scenario_runner.py` L172-181.")
# XT-11
f.r("@@ XT-11 | ISSUE | The clean-up","@@ XT-11 | ISSUE; KNOWN DEFECT (provisional), for the exit code of the refusal only | The clean-up")
f.r('intent: refuse the live system "LOUDLY" (IS-075);','intent: refuse the live system "LOUDLY" (IS-075), and in the head of the file: "a cleanup that reports success while the live system is untouched is worse than one that stops" (L13-17);')
f.r("path: `cleanup.py` L65-76, L127-135, L203-244, L259-287.","path: `cleanup.py` L13-17, L65-76, L80-85, L127-135, L203-244, L259-287.")
f.r("The check after the clean-up reads the live database, which the clean-up did not touch.","The check after the clean-up reads the live database, which the clean-up did not touch. The mode `--soft` deletes signals in the states ACCEPTED and IN_PROCESS, not those in PROCESSING, the state that is really written (XT-05, G).")
f.r("result: ISSUE. FACT. KNOWN DEFECT considered: (d) fails for the refusal, which is printed as wanted; for the rest (a) fails, no step looks at the live positions.",
 "result: ISSUE; KNOWN DEFECT (provisional), for the exit code of the refusal only. FACT. For it: (a) the program sets the code 2 for a refusal; (b) the last line of the file drops it every time; (c) refusing the live system is the case it was made for; (d) the head and IS-075 want a loud stop, and no source wants success. For the word \"BLOCKED\", the live positions, the check afterwards and the state (a) fails, no step handles them.")
# XT-12
f.r("The day is stored as completed with any number of results, also none.",
 "From one result on the day is stored as completed; without any result the program ends before the report. An invariant that could not be read has the word ERROR, which is not FAIL, so it is not listed and \"All clear\" can follow.")
f.r("path: `crash_test_reporter.py` L43-61, L162-167, L173-192.","path: `crash_test_reporter.py` L43-61, L104-105, L162-167, L173-192, L211-215.")
# XT-13
f.r("the values stay at -1 and the run goes on.","the values for processor load, disk, swap and connections stay at -1 and the run goes on; on Linux memory, threads and open files are then read from the system's own files.")
f.r("path: `resource_monitor.py` L91-105, L167-190.","path: `resource_monitor.py` L91-134, L167-190.")
# XT-16
f.r("With a row, it would spoil the scratch file and then ask the checker, which reads the live database; and check A cannot find a wrong amount anyway (XT-05).",
 "With a row, it would spoil the scratch file and then ask the checker, which reads the live database; and check A cannot find a wrong amount anyway (XT-05). When the live capital table is empty, check A fails for the missing row, and the test then prints that the spoiled record was detected: a pass for a wrong reason.")
# XT-17
f.r("path: `ct_day2_isolated.py` L114, L146, L184-185; `ct_day3_isolated.py` L108-118, L138-145; `ct_day3_isolated_batch2.py` L109-128, L156-168; `test_fund_manager_edges.py` L24-47, L103-110; `test_kill_switch_edges.py` L66-73; `test_position_sizer_edges.py` L26-42, L100-109; `ct145_rapid_crash.py` L92-110; `ct156_158_forensics.sh` L18-31.",
 "path: `ct_day2_isolated.py` L114, L146, L184-185; `ct_day3_isolated.py` L108-118, L138-145, L169-170, L202, L323, L380; `ct_day3_isolated_batch2.py` L109-128, L156-168, L216, L261; `test_fund_manager_edges.py` L24-47, L103-110; `test_kill_switch_edges.py` L66-73; `test_position_sizer_edges.py` L26-42, L100-109; `ct145_rapid_crash.py` L92-110; `ct156_158_forensics.sh` L18-31.")
a=f.t.index("actual: FACT: four checks are the word True."); b=f.t.index("evid: CR-T17 to CR-T21, CR-T26 to CR-T28.")
f.t=f.t[:a]+"""actual: FACT, one letter for each file, so that each can be treated by itself:
- **a. `ct_day2_isolated.py`.** Four checks are the word True.
- **b. `ct_day3_isolated.py`.** For two loss limits the test works out the breach and sets the kill switch itself, then asks whether it is set. Five more checks are constants that repeat what the test has set up.
- **c. `ct_day3_isolated_batch2.py`.** For the clock the stand-in is told to raise the error that is then found; for the capital rule the test calls the hard kill itself. Two more checks are constants of the same kind.
- **d. `test_fund_manager_edges.py`.** Gives PASS for every result but an unexpected error, an accepted reservation of a negative quantity included. Its double release returns a fixed False, and a failed reservation before it counts as PASS too.
- **e. `test_kill_switch_edges.py`.** None of the five cases compares a state; they print it. It would give PASS for the text "BUG: no error on resume when INACTIVE".
- **f. `test_position_sizer_edges.py`.** Gives PASS for every error but a division by zero.
- **g. `ct145_rapid_crash.py`.** The test of three crashes in a row gives no verdict. Its look for doubled signals counts the key of the table, which is never doubled, and its count of the starts of the last ten minutes takes all starts of the day, because the two times are written in different forms.
- **h. `ct156_158_forensics.sh`.** Sends each check to `tail`, which hides its exit code although the script is set to stop on errors. The part named "Report integrity cross-check" runs two other checkers and looks at no report.
"""+f.t[b:]
f.r("evid: CR-T17 to CR-T21, CR-T26 to CR-T28.\nresult: ISSUE. FACT. KNOWN DEFECT considered: (a) fails, these checks have no step that could find the wrong case.",
 "evid: CR-T17 to CR-T21, CR-T26 to CR-T28; own reading (second reading, section 1.4).\nresult: ISSUE. FACT. KNOWN DEFECT considered, for each letter: (a) fails, these checks have no step that could find the wrong case.")
f.save()
