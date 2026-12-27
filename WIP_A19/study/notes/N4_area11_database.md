# N4 area 11: database and migrations (9 files, 99 selected tests, 2 added; read in full with helpers)
(27-Dec-2026, later: lines that begin with X| are withdrawn. D-80 (D3) has the tests of the parts set aside by D-77 listed, not read; the two test files were read by mistake because the manifest had taken them for A03 U-12 and U-14. They count as listed, and the findings U-12 to U-14 as not compared.)
## Findings
F|A03 J-06|NO|test_backup_retention.py:31-245|The functions are called directly and the report is taken as a returned text (L177); the script's `main` and its log are not run.
F|A03 J-12|NO|none read|The drill script is not called by a read test; by name search only test_cron_registry.py (not selected) contains its name.
F|A03 U-03|NO|test_check_vm_state_reset_removed.py:116|`--health` is run on a database without signals; only the exit code and the kill switch line are asserted.
F|A03 U-07|NO|test_fix135_eod_cleanup.py:263|Only the number of cancelled orders is asserted, not the time that is written.
X|A03 U-12|NO|test_fix133_trade_journal.py:72|Ten fields of the journal row are asserted; the best price reached is not among them, so its silent absence is not seen.
X|A03 U-13|NO|none read|No unit test names the function (name search); the GUI tests are outside A19.
X|A03 U-14|NO|test_gemini_premarket_brief.py:231, 247, 258|The brief is made on the real schema, so the failing query runs, but nothing asserts the strategy part, and the function is not named by any test.
F|A03 Z-02|NO|test_db_retention.py:67-155|The tests hand the function their own logger; the script's `main` is not run.
F|A03 Q-08|NO|none read|No read test of this area looks at the flag; by name search five files name it (three of them read in area 4, no clearing asserted).
F|A03 R-02|NO|test_terminal_state_write_guard.py:221-311|Writes from a finished state are refused, and the allowed changes are asserted; a wrong change between two unfinished states is not tested.
F|A03 R-05|NO|none read|No read test makes the database fail after a broker action at the end of the day (see area 6).
F|A03 R-07|NO|test_order_reconciler.py:1069, 1100 (both added after the manifest: no selected test reaches the reconciler's check 6)|The orphan entry is asserted to be reported as UNRECOVERABLE; the FAILED mark on the trade row and the release of the money are not asserted, and the mark always succeeds.
F|A03 Z-01|PINS|test_db_retention.py:93|The deletion of a money ledger row older than 365 days is asserted as right.
## Files
T|test_migrations.py|5|real store and migration code on a synthetic version 24 database|Would catch lost rows, a missing check and a half-done migration. Only two tables are compared between fresh and migrated.
T|test_migration_guard.py|6|real store|Would catch a migration by a program other than the start, or in market hours.
T|test_terminal_state_write_guard.py|16|real store, schema trigger and OrderManager|Strong: L128 removes the trigger to show that the test fails without it; L383 is a real two-thread race.
T|test_backup_retention.py|15|real functions on small files|L121 is skipped where symbolic links are not allowed.
T|test_db_retention.py|8|real function and schema|
T|test_check_vm_state_reset_removed.py|5|the real script as its own process on a synthetic database|Its tables are written by hand, not taken from the schema. L128 checks source text.
X|test_fix133_trade_journal.py|5|real function and schema|L94 says "slippage > 0.5 % gives HIGH" and asserts LOW; the HIGH case is not tested.
T|test_fix135_eod_cleanup.py|14|real function and schema|
X|test_gemini_premarket_brief.py|25|real functions and schema; the model program and the messages replaced|"Yesterday" is tested for weekdays only, no holiday. L188 accepts two states.
