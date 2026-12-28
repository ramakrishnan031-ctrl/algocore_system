import sys; sys.path.insert(0,'/home/user/a19/WIP_A19/audit/edits_rev1')
from lib import F
f=F('asm/intent.txt')
f.r('"No zombie threads (all named threads alive and responsive)"','"No stuck IN_PROCESS symbols (in_flight dict entries older than 60s)"; "No zombie threads (all named threads alive and responsive)"')
f.save()
f=F('asm/rec_xt.txt')
f.r("a full chain with target order and release, no signals left in a middle state, no dead threads,","a full chain with target order and release, no symbol stuck in IN_PROCESS, no dead threads,")
f.r("- **G (nothing left over).** Asks for signals that stand in IN_PROCESS. The program never writes this state into the table: the receiver only answers with it, the processor writes PROCESSING, and a comment in the clean-up program calls it a status that the pipeline never stores. So a stuck signal is never found. Threads are not looked at.",
 "- **G (nothing left over).** Asks for signals that stand in IN_PROCESS in the table. The program never writes this state there: the receiver only answers with it, the processor writes PROCESSING, and a comment in the clean-up program calls it a status that the pipeline never stores. The framework means a list in the program's memory, which this tool cannot see. So a stuck signal is never found. Threads are not looked at.")
f.r("(c) a signal left in a middle state is what the framework names; (d) no source wants the query to find nothing.","(c) a stuck symbol is a case that the framework names; (d) the framework wants it reported.")
f.save()
f=F('tools/build.py')
f.r("        k,_,v=l.partition(': '); assert k in FL","        if l.startswith('- ') and r and not m: r[k]+='\\n  '+l; continue   # a lettered part of the field before it\n        k,_,v=l.partition(': '); assert k in FL")
f.save()
# UN
f=F('asm/rec_un.txt')
f.r("@@ UN-01 | ISSUE | Some tests","@@ UN-01 | ISSUE | Some tests")
f.r("`test_eod_squareoff.py` L885; `tests/core/test_config_validator.py` L141;","`tests/core/test_config_validator.py` L141;")
f.r("Check only under a condition: `test_instrument_cache_integration.py` L141, L162, L201; `test_fix134_ws_reconnect.py` L111;","Check only under a condition: `test_instrument_cache_integration.py` L162, L201; `test_fix134_ws_reconnect.py` L111 (one of its three checks);")
f.r("The named code is not called: `test_risk_engine.py` L496; `test_interactive_startup.py` L257; `test_eod_squareoff.py` L907.",
 "Accepts either result: `test_instrument_cache_integration.py` L141; `test_fix130_strategy_governor.py` L124 (`or True`, beside a real check). The named code is not called: `test_risk_engine.py` L496; `test_interactive_startup.py` L257; `test_eod_squareoff.py` L885, L907 beside `orders/eod_squareoff.py` L174-189.")
f.r("and accepts any text when a step refuses.","and accepts any text when a step refuses. The two tests of the square-off build the object only; the check that they name was moved by the repair H-7 into a later step, which they do not call. The case after 15:30 has a second test (L1130-1186); for the warning none was found.")
f.r("two repairs (FIX-079, FIX-082) count as tested and are not.","two repairs (FIX-079, FIX-083) have only a named test that checks nothing. A third printed line stands for a repair that was postponed (FIX-082).")
f.r("evid: UT-S013, FI-S013; own count of this AUDIT (section 2.4); note M-04.","evid: UT-S013, FI-S013; own count of this AUDIT (section 2.4) and own reading (second reading, section 1.4); note M-04.")
f.r("one of them a copy of a rule that production no longer has","nine of them with a rule that production no longer has")
f.r("(d) fails for (c) and (d), whose texts state the copy; (a) fails for the others.","(a) fails, no step compares the copy with the program. All four texts say that a copy is run.")
f.r("@@ UN-03 | ISSUE | Six tests that are named","@@ UN-03 | ISSUE | Seven tests in six files that are named")
f.r("actual: FACT: the mode is only a label on an object, a loop variable that is not used, or the same call made twice. The last one asks for at least two calls and would accept both from one mode.",
 "actual: FACT: in four of the seven the mode is a label on the object; they would notice a later branch on this label, not a difference of the parts that paper and live use. In one it is a loop variable that is not used, and one makes the same call twice. The last asks for at least two calls and would accept both from one mode.")
f.r("KNOWN DEFECT considered: (a) fails, no step compares two modes.","KNOWN DEFECT considered: (a) fails, no step compares the parts of the two modes.")
f.r("the row of the square-off test carries three fields (side, order type, variety) that the real query does not return;",
 "the row of the square-off test carries five fields (trade number, side, order type, product, variety) that the real query does not return, and the restoring step reads four of them;")
f.r("path: `test_mis_squareoff_restore_and_settle.py` L53-60 with `core/state_store.py` L1739-1745;","path: `test_mis_squareoff_restore_and_settle.py` L53-60 with `core/state_store.py` L1739-1745 and `orders/mis_autosquareoff.py` L995, L1037-1044;")
f.r("@@ UN-05 | ISSUE | At least 15 findings of the closed topics are asserted as right by a test, so a repair would first make a test fail",
 "@@ UN-05 | ISSUE | At least 15 findings of the closed topics have a test that asserts the reported behaviour, or a part of it, as right")
f.r("actual: INTERPRETATION, all 18 read again at the test: for 15 a change of the reported behaviour itself makes the test fail. For three this is not sure: TF-035 (the test fixes the text of the alert, not the pause), TF-048 (rows without a product, so a repair that looks at the product may leave it green) and TF-055 (a list of trade states, which a repair may leave as it is).",
 "actual: INTERPRETATION, all 18 read again at the test: in 15 the test asserts the reported behaviour, or a part of it, as right. Three stand only beside it: TF-035 (the test fixes the text of the alert, not the pause), TF-048 (rows without a product) and TF-055 (a list of trade states). Whether a repair would make one of the 15 fail depends on the place of the repair. It does when the asserted value itself changes; a repair at another place would leave the test green in several rows, for example a new log line (TF-008), a repair in the placer (TF-009), a new read of the position after the cancel (TF-066) or callers that hand over a band of prices (TF-077).")
f.r("impact: whoever takes these tests as the wanted behaviour copies the fault. It does not change","impact: whoever takes these tests as the wanted behaviour copies the fault; and a green run after a repair does not show that the repair is seen by a test. It does not change")
f.r("`test_q9_sizing_floors_caps_wired.py` L908.\n","`test_q9_sizing_floors_caps_wired.py` L908; tests that run single functions of `main.py`, for example `test_e4_event_loop_safety.py` L339-372, `test_kill_alerts_delivery_carveout.py` L93-101, `test_mc8_async_hardkill.py` L573-602.\n")
f.r("What exists of the wanted kind is a small group of tests that look for words in the text of `main.py`. They fail when a line is removed and do not run it.",
 "What exists of the wanted kind is a small group of tests that look for words in the text of `main.py`; they fail when a line is removed and do not run it. Besides, 17 test files run single functions of `main.py` (the order of the stop, callbacks, the starting capital, threads) with parts that the test hands over, so they do not show what `main()` itself hands over. For the reaction to the daily loss no test runs the real function.")
f.r("evid: UT-S016, UT-S018, IT-S004; RN-S016.","evid: UT-S016, UT-S018, IT-S004; RN-S016; own count (section 2.4).")
f.r("@@ UN-07 | ISSUE, minor | Four tests depend","@@ UN-07 | ISSUE | Seven tests depend")
f.r("path: `test_fix128_circuit_breaker.py` L277-292, L294-310; `test_fix128_token_monitor.py` L190-199; `test_webhook_receiver.py` L755-800.",
 "path: `test_fix128_circuit_breaker.py` L277-292, L294-310, L312-328, L330-347; `test_fix128_token_monitor.py` L181-188, L190-199; `core/market_windows.py` L263-266; `test_webhook_receiver.py` L755-800.")
f.r("actual: FACT: the first two use the limits 23:59 and 00:01 against the real clock, so they fail in the last and in the first minute of a day; the third checks nothing after 23:58; the fourth uses two real times 90 seconds apart and accepts either result when they fall into two slots of five minutes, which by calculation happens in 30 % of the runs.",
 "actual: FACT: the four tests of the first file use the limits 23:59 or 00:01 against the real clock, so one fails in the last minute of a day and three in the first. Of the two tests of the token monitor one fails after 23:59:00, and the other checks nothing from 23:58 on. The seventh, on a signal that is sent twice, uses two real times 90 seconds apart and accepts either result when they fall into two slots of five minutes, which by calculation happens in 30 % of the runs.")
f.r("result: ISSUE, minor. FACT; INTERPRETATION. KNOWN DEFECT considered: (d) fails, comments in the tests and IS-002 accept the dependence.\nimpact: minor: two minutes a day, and one test that is silent in about a third of the runs.",
 "result: ISSUE. FACT; INTERPRETATION. KNOWN DEFECT considered: (d) fails, comments in the tests and IS-002 accept the dependence.\nimpact: the result of the run is read by the person who decides on a deploy (IS-002, IS-015). In two minutes of a day new names stand beside the list of accepted failures. In about a third of the runs the test of the repeated signal is green and has shown nothing about it, so a repeated signal that is let through could pass. Not minor: both can change what that person decides.")
f.r("The numbers in this unit are therefore lower limits,","The numbers in this unit are therefore lower limits,")
f.save()
