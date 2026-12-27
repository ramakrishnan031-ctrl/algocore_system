# N4 area 8: startup, restart and market time (10 files, 121 selected tests; read in full with helpers)
## Findings
F|A01 C1|NO|test_interactive_startup.py:163-317|Only the small helper functions are called; no test in the suite starts `main` with `--interactive` (name search of tests/).
F|A01 C2|NO|test_main.py:671; test_account_registry.py:68-110|Exit 3 is tested with a stand-in check result; a bad live token file and a bad accounts file are not run through `main`.
F|A01 C3|NO|test_fix062_token_invalidation.py:88, 142; test_h11_invalidate_token_path.py:113|L88 builds the critical-failure callback itself and hands it the order monitor's own text; in the wired code the monitor is given another callback (hard kill), so that text never reaches this one (A01 AUDIT, C3). The other tests set the flag by hand. The wiring is not tested.
F|A01 C9|PINS|test_startup_checks.py:1310|A missing cache object is asserted to mean "check skipped, no blocking"; an unreadable instruments file is not run through `main`.
F|A01 C10g|NO|test_startup_checks.py:896, 908|The holiday list is given as texts; the real list holds date objects, for which the comparison fails. The stand-in hides the defect.
F|A01 M-33|NO|test_account_registry.py:60-110, 326|Missing column, empty cell and wrong values are tested; a short row is not.
F|A01 S-11|NO|test_startup_checks.py:480-517, 1078; test_main.py:695; test_fix131_config_drift.py:47-98|Detection and the alert of a completed start are tested; a start that fails or a dry run after the change is not.
F|A01 S-39|NO|test_fix135_strategy_config_validation.py:60, 78|The bad file is valid UTF-8 text with a wrong value.
F|A01 C17|NO|test_mc8_async_hardkill.py:433 (area 5)|The order of the stop signal and the drain is not checked.
F|A01 C18|NO|test_main.py:945-967|No shutdown test adds up or limits the time.
F|A01 C41|NO|test_main.py:875, 881|The kill switch stand-in is active from the start, so the first check stops the boot; a kill set by the second pass is not built.
F|A02 V-06|PINS|test_config_auditor.py:277, 128, 199|A skipped group B is asserted to be PASS. L448 shows that group F was repaired for the same weakness.
F|A12 AR-23|NO|test_main.py:875|The reconciler class is replaced; no test looks at the arguments that `main` gives it.
## Files
T|test_startup_checks.py|24|real checks and store, stand-ins for clock, broker and kill switch|Scenario detection is well covered.
T|test_main.py|22|`main` with nearly every class replaced (`patch.multiple`)|Shows sequence and exit codes only; an autouse fixture replaces the composition check. L712 and L947 check that an event is written.
T|test_fix062_token_invalidation.py|7|real functions in a temporary folder|
T|test_h11_invalidate_token_path.py|3|real functions and token file format|
T|test_interactive_startup.py|19|real helpers|L257 ("mismatch warning printed") calls none of the code: it compares the two ids it wrote itself, although it takes the output capture. L292 checks a value of its own object. L217 and L223 have no check beyond "no exit".
T|test_account_registry.py|9|real loader with synthetic files|
T|test_config_snapshotter.py|14|real store; two tests read the committed config|L164 is skipped without config/.
T|test_fix131_config_drift.py|4|real check and store|Same ground as test_startup_checks 480-517.
T|test_fix135_strategy_config_validation.py|6|real check; one test reads the committed strategies|
T|test_config_auditor.py|13|real auditor on the committed config, changed in memory|L204 checks source text of main.py.
