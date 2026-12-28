import sys; sys.path.insert(0,'/home/user/a19/WIP_A19/audit/edits_rev1')
from lib import F
f=F('asm/rec_xs.txt')
f.r("\n- **What CT-005 compares** is a quantity that does not add up, and also a negative one.","")
f.r("three can fail on an unexpected error;","three can fail on an unexpected error (CT-005 on a division by zero or a negative quantity only);")
f.r("evid: CR-S006; own count (section 2.4).","evid: CR-S006; own count (section 2.4); note M-09.")
f.save()
f=F('asm/audit_text.md')
f.r("Checked by Claude in separate passes; no independent helper checked it (D-80, D4; section 18.1).","Revision 1. Checked by Claude in separate passes; no independent helper checked it (D-80, D4; section 18.1).")
f.r("and checked by Claude in separate passes (section 18.1).\n","and checked by Claude in separate passes (section 18.1). Revision 1, 28-Dec-2026, after ChatGPT's review of the first version (NOT PASS; two required and two minor points): UN-07 is no longer minor; section 1.4 states openly which analysis ran at the wrong effort, and what a second reading at the right effort changed; the reasons for seven files stand in the coverage ledger; XT-05 and XT-17 show their parts by letters. The first version was never committed.\n")
f.r("Section 2.2 of the coverage ledger names each file with its reason.\n","Section 2.2 of the coverage ledger names each file with its reason. For one of them the reason is weak; it is marked OPEN FOR RAMA there and in section 15.5.\n")
a=f.t.index("Effort (Rama's rule:"); b=f.t.index("### 1.5 Results, labels")
f.t=f.t[:a]+"""**Effort: the first version did not keep to the rule.** Rama's rule, recorded in D-80 (D4), asks for xhigh effort while the old code is audited and for high effort for everything else. What was requested on 28-Dec-2026:

| Time (IST) | Work | Effort requested |
|---|---|---|
| 11:04 to 11:18 | reading of the code, units 1 to 8 | xhigh |
| 11:18 to 11:47 | writing and checking of the first version | high |
| 13:38 to 13:53 | second reading of the code | xhigh |
| 13:53 to @@W1@@ | writing of Revision 1 | high |
| @@W1@@ to @@W2@@ | each changed sentence compared with the code once more | xhigh |
| from @@W2@@ | last corrections, evidence files and package | high |

Two kinds of work stood in the second row, and only the first of them belonged there:

- **Checking a citation:** a line was opened to compare it with a sentence that was already written. This gave no new fact.
- **Further analysis of the code:** lines were read that gave a new fact, a new count or a new reading. This belonged at xhigh and ran after the request for high. Affected were EE-05 (the closing times), UN-02 (the number of copied rounding tests), XT-05 to XT-09, parts of XT-10 and XT-11, XT-16, XS-01 (the number of scenarios), XS-04, XS-07 (CT-135), XS-09, RU-30 with note M-01, and eleven inherited items (PI-007, PI-016, PI-029, PI-040, PI-041, PI-054, PI-055, PI-057, PI-061, PI-062, PI-069). The first version spoke of "single new facts" and named a part of these only; that was incomplete.

**The second reading.** At xhigh, every place in the code that a finding names was read again, not only the affected ones; so were the eleven items, the 18 rows with code P, and the two counts of tests. It added no record and dropped none. It changed these:

| Kind of change | Records |
|---|---|
| Label KNOWN DEFECT (provisional) given, for a named part only | XT-07 (the given date), XT-11 (the exit code of the refusal) |
| Label widened to a second part | XT-05 (stuck signals in check G), XT-06 (alerts) |
| A statement was wrong or too strong and is corrected | XT-12, XT-13, XS-01 (CT-105, CT-114), UN-01, UN-03 (seven tests, not six), UN-04, UN-05 (the sentence on a repair), UN-06, UN-07 (seven tests, not four), EE-01 |
| The reason why the label is not given is corrected | XT-05 (C, D), XT-10, TS-02, EE-04, UN-02 |
| Facts added | XT-01, XT-08, XT-09, XT-10, XT-16, XT-17, XS-07, XS-09, TS-01, TS-03, TS-05 |

All other records were found as written, but for small changes of wording (RU-02, TS-04, XS-02).

**Rama's direction on this deviation:** @@DIR@@ The level that a program applies is not something Claude can prove; the table states what was requested.

"""+f.t[b:]
f.r("(@@LKD@@); in four of them for a named part only (XT-05, XT-06, XT-09, TS-01).","(@@LKD@@); in six of them for a named part only (XT-05, XT-06, XT-07, XT-09, XT-11, TS-01), and the label then says nothing about the other parts.")
f.r("and the test or tool still does what it is there for. **Latent:**","and the test or tool still does what it is there for. It is given three times (EE-06, UN-08, XT-13). **Latent:**")
f.r("| Tests with the same body but for the text at their head |","| Unit test files besides `test_main.py` that import `main.py` | 18; 17 run single functions of it, one compares a constant | UN-06 |\n| Tests with the same body but for the text at their head |")
f.r("| Names of log files looked for, against the names that the logger writes | none in common | XT-09 |","| Names of log files looked for, against the names that the logger writes | none in common | XT-09, XS-07 |")
f.r("Three small models of Claude's own","Three small models of Claude's own")
f.r("XT-14 (its health line), XT-17, XS-07.","XT-14 (its health line), XT-17, XS-07, and the test of the repeated signal in UN-07.")
f.r("**M-07.** CR-C28 (CT-130) says that the queries ran; the second fails as soon as the table has a row (XS-06). CR-C03 (CT-003) left open whether the first command can fail; it cannot (XS-07).",
 "**M-07.** CR-C28 (CT-130) says that the queries ran; the second fails as soon as the table has a row (XS-06). CR-C03 (CT-003) left open whether the first command can fail; it cannot, and two paths of its list do not exist at the baseline (XS-07).")
f.r("**M-09.** CR-S006 leaves out CT-117, whose marker row stays in the live database (XS-01).","**M-09.** CR-S006 leaves out CT-117, whose marker row stays in the live database. It says that after CT-105 the service stays stopped; after the one kill that happens the service manager starts it again (XS-01).")
f.r("The answer of the comparison (no test would have failed) stays.\n","The answer of the comparison (no test would have failed) stays.\n- **M-13.** Three statements on the unit tests are incomplete. UT-S012: the row of the square-off test carries five fields that the query does not return, not three (UN-04). UT-S014: in four of the tests the mode is a label on an object, so they do not run exactly the same with it if the program ever asks for the label (UN-03). UT-S015 names four tests that depend on the time of day; there are at least seven (UN-07).\n- **M-14.** PI-041: of the two tests named, only the second checks that a step which ran out of time is no error step. The item itself is unchanged.\n")
f.r("Nothing is preselected.\n","Nothing is preselected. A record with lettered parts is listed there part by part, so that Rama can choose a different treatment for each: XT-05 (A to H and the switch `--quick`) and XT-17 (a to h). Where a label stands for a named part only, the sheet says so at that part.\n")
f.r("## 16. Proposal for the Audit Findings Register","""### 15.5 One file read on a weak reason: OPEN FOR RAMA

In `test_instrument_cache.py` one test (L360-383) was read although no point of the STUDY and no contradiction led there. Claude's own program had marked it for the pattern of EE-04 (a check inside a `try` that catches every error). The errors turned out to be collected and checked afterwards, so nothing was found, and no record, count or label rests on it. The reason is a possible material risk, the weakest of the three that D-80 (D2) allows. Whether that is enough is for Rama; the question goes to him with the issue sheet. The other six files of this kind have a documented contradiction as their reason (coverage ledger, section 2.2).

## 16. Proposal for the Audit Findings Register""")
f.r("The numbers of UN-02 to UN-05 and UN-07 are lower limits (UN-20).","The numbers of UN-02 to UN-05 and UN-07 are lower limits (UN-20).")
f.r("at XT-02, that the class","at XT-02, that the class")
f.r("at XS-04 to XS-06, that a scenario file is data and not code.","at XS-04 to XS-06, that a scenario file is data and not code; at XT-05 (G), that the framework means a list in the program's memory; at XT-07, that a check over all days is wider and not wrong; at XT-11, that the refusal is printed.")
f.r("7. XT-05 and XT-17 join several checks and files in one finding. Is that the right form for the discussion with Rama?","7. XT-05 and XT-17 now show their parts by letters, and section 15 says that the issue sheet lists them part by part. Is that enough?")
f.r("9. Is the word \"minor\" right at EE-06, UN-07, UN-08 and XT-13?","9. UN-07 is no longer minor. Is its impact now stated rightly?")
f.r("10. Notes M-01 to M-12: should the STUDY be corrected by a revision, or do the notes and the RECONCILED TOPIC RECORD suffice, as with A15?","10. Notes M-13 and M-14 are new. Do they, like M-01 to M-12, go to the RECONCILED TOPIC RECORD without a revision of the STUDY?\n11. Section 1.4 states the deviation in the effort, the affected records and the second reading. Does it answer the required point?")
f.r("2. The rule for \"KNOWN DEFECT\" was made for the trading program. Is its use for tests and tools, as section 1.5 puts it, right, or should a check that does not check be an ISSUE without the label?","2. The strict test of the four conditions: two labels are new and two are widened by the second reading (section 1.4). Does each part named meet all four?")
f.save()
f=F('asm/points.txt')
f.r("15 sure, three not sure (note M-02).","15 assert the reported behaviour or a part of it, three do not (note M-02).")
f.r("Confirmed; the case in the integration tests is a KNOWN DEFECT (provisional).","Confirmed, with three more tests; the case in the integration tests is a KNOWN DEFECT (provisional).")
f.r("a small group of tests reads the text of `main.py`.","a small group of tests reads the text of `main.py`, and 17 files run single functions of it.")
f.save()
f=F('asm/places.txt')
R={"test_phase4_trade_type_gate.py":"L104","test_paper_gtt_triggers.py":"L162","test_ni4_delivery_count_caps_required.py":"L92","test_delivery_config_independence.py":"L408","test_clock_skew_probe.py":"L260"}
base="documented contradiction: the STUDY counted 72 tests without a check (FI-S013, point A19-P007), this AUDIT 41 (note M-04); "
for k,v in R.items(): f.r(k+" | counting: does the test check (UN-01); no record names it",k+" | "+base+f"the test at {v} is one of the 31 on which the two counts differ, and had to be read to say which count is right (UN-01); no fault found")
f.r("test_invariant.py | counting: does the test check (UN-01); no record names it","test_invariant.py | "+base+"12 of the 31 tests on which the two counts differ stand here (UN-01); no fault found")
f.r("test_instrument_cache.py | counting: does the test check (UN-01); no record names it","test_instrument_cache.py | possible material risk only: Claude's own program marked the test at L360-383 for a check that swallows its error (the pattern of EE-04); nothing found. No contradiction and no point of the STUDY led here: **OPEN FOR RAMA** (AUDIT, section 15.5)")
f.t=f.t.rstrip('\n')+"\ntest_kill_alerts_delivery_carveout.py | contradiction with the first version of UN-06, which knew only tests that read the text of `main.py`; L45-140, read in the second reading (UN-06)\n"
f.save()
f=F('asm/rec_un.txt')
f.r("accept or","accept or",0)
f.save()
