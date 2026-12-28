import sys; sys.path.insert(0,'/home/user/a19/WIP_A19/audit/edits_rev1')
from lib import F
f=F('asm/rec_un.txt')
f.r("nine of them with a rule that production no longer has","nine of them a copy of a function that production no longer has")
f.save()
f=F('asm/rec_xs.txt')
f.r("after CT-093 and CT-105 the service is not started again (after CT-105 also when the crash loop works as planned); after CT-103 the main configuration stays under another name and the service cannot start; after CT-114 the disk stays full; after CT-117 the marker row stays in the live database;",
 "after CT-093 the service is not started again (after CT-105 the service manager starts it again by itself, `Restart=on-failure` with ten seconds, because only one kill happens, XS-04); after CT-103 the main configuration stays under another name and the service cannot start; after CT-114 the disk stays nearly full, with about 2 GB left; after CT-117 the marker row stays in the live database; after CT-118 a full copy of the database file stays beside it;")
f.r("`ct118.yaml` L53-57.\nactual: FACT, counted","`ct118.yaml` L53-57; `deploy/systemd/trading-system.service` L33-35.\nactual: FACT, counted")
f.r("the only check before a run is the quick look at the invariants; when it fails, a warning is printed and the run goes on.",
 "the only check before a run is the quick look at the invariants, which can find nothing but a missing capital row (XT-05); when it fails, a warning is printed and the run goes on.")
f.r("@@ XS-07 | ISSUE | Most of the 31 scenarios show at most that commands ran, and five of them cannot show their purpose at all",
 "@@ XS-07 | ISSUE | Most of the 31 scenarios show at most that commands ran, and for several of them the verdict cannot depend on what they are for")
f.r("The five, beside CT-105, CT-116 and CT-130 (XS-04 to XS-06): CT-003 prints missing files or bare handlers and ends with success in both cases; CT-117 prints FOUND or MISSING and ends with success in both; CT-118 drops a table that no longer exists, so nothing is missing; CT-135 cleans the scratch file, which has no open position, so the refusal can never be seen; CT-047 is XT-16. In CT-103, CT-118 and CT-133 the word DEAD, the wanted result, is printed and not compared.",
 "Beside CT-105, CT-116 and CT-130 (XS-04 to XS-06) and CT-047 (XT-16), these cannot show their purpose by their verdict:\n- **The output tells it, the verdict does not:** CT-003 prints missing files or bare handlers and ends with success in both cases; two of the paths in its list do not exist at the baseline, so it always prints a missing file. CT-117 prints FOUND or MISSING and ends with success in both. In CT-103, CT-118 and CT-133 the word DEAD, the wanted result, is printed and not compared.\n- **Not even the output can tell it:** CT-118 drops a table that no longer exists, so nothing is missing. CT-126 and CT-127 search a log file by a name that the logger never writes (XT-09); CT-118 and CT-135 name the same file. CT-135 cleans the scratch file, which has no open position, so the refusal can never be seen. CT-020, CT-021 and CT-022 send another kind of message than they are named for (XT-04).\n- **What CT-005 compares** is a quantity that does not add up, and also a negative one.")
f.r("evid: CR-S032, CR-C02 to CR-C31; notes M-06, M-07.","evid: CR-S032, CR-C02 to CR-C31; own reading (second reading, section 1.4); notes M-06, M-07.")
f.r('Three lines rest on checks that cannot fail or do not exist in the committed tools: signals once, alerts once (XT-06), "0 DB/log discrepancies" over 218 trades (XT-09).',
 'Three lines rest on checks that cannot fail or do not exist in the committed tools: signals once, alerts once (XT-06), "0 DB/log discrepancies" over 218 trades (XT-09). The report calls 14 double orders that its own tool had found a false alarm (L54).')
f.save()
f=F('asm/rec_ts.txt')
f.r("the protection is deleted, and the buy can still fill later. INTERPRETATION: both need","the protection is deleted, and the buy can still fill later. A third: a sale that has not ended after its looks is not cancelled either; the way out asks for the quantity and sells again, so two sales can stand at the same time. INTERPRETATION: all three need")
f.r("path: `t2_cnc_gtt_realtest.py` L284-297, L300-310, L313-329, L359-368, L422-436.","path: `t2_cnc_gtt_realtest.py` L284-297, L300-310, L313-329, L359-368, L411-436.")
f.r("For the open buy (a) fails, no step cancels it.","For the open buy and the open sale (a) fails, no step cancels them.")
f.r("impact: real money: one share or the quantity given, unprotected and without a critical line in the log.","impact: real money: one share or the quantity given, unprotected and without a critical line in the log, or sold twice.")
f.r("The check of that order compares type, product, side and quantity, not the trigger prices, which are only printed.",
 "The check of that order compares type, product, side and quantity, not the trigger prices, which are only printed; a comment in the script says that this is on purpose (L101-104), while its list of criteria names them (L65-66), so here two texts of the same file differ.")
f.r("path: `t2_cnc_gtt_realtest.py` L300-310, L364-370,","path: `t2_cnc_gtt_realtest.py` L65-66, L101-104, L300-310, L364-370,")
f.r("KNOWN DEFECT considered: (a) fails for the buy, the triggers and the holding, none has a step.","KNOWN DEFECT considered: (a) fails for the buy and the holding, none has a step; for the triggers (d) fails, a comment accepts it.")
f.r("What remains is whether the old screener had passed the signal on its day.","What remains is whether the old screener had passed the signal on its day; a signal without a stored result of the screener goes on to \"would trade\".")
f.r("a comment in the code states the fixed figures;","comments in the code call the quantity \"basic\" and the margin \"approx\";")
f.r("the 200 signals hold at most 60 different pairs of scanner and share, and repeated ones are not queued, so from an empty queue it cannot be met.",
 "the 200 signals are fewer than that in any case, and they hold at most 60 different pairs of scanner and share, of which repeated ones are not queued; so from an empty queue it cannot be met.")
f.save()
f=F('asm/rec_ee.txt')
f.r("are in no integration test but by a stand-in made in one test.","are in the integration tests only through stand-ins that single tests make for themselves (`test_full_signal_flow.py`, and `test_hard_kill_flatten_chain.py` with a partial fill).")
f.r('KNOWN DEFECT considered: (d) fails, a comment in the test accepts it ("Report generation may fail in test env").',
 'KNOWN DEFECT considered: for the report (d) fails, a comment in the test accepts it ("Report generation may fail in test env"); for the refused order (b) fails, the status is compared whenever a trade row was written.')
f.save()
f=F('asm/rec_ru_gu.txt')
f.r("That a program should enforce it is asked for nowhere.","No source was found that asks for a program to enforce it.")
f.save()
f=F('tools/build.py')
f.r("n.partition","n.partition",0)
f.save()
