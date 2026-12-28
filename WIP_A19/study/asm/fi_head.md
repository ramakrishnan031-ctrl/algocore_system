# A19 STUDY evidence: the inventory of the 448 files and the coverage ledger

**Status:** @@STATUS@@
**Date:** 2026-12-27
**Purpose:** What the 448 files of A19 are, what a program can say about them without running them, and which of them were read. IDs: FI; S a statement, U an UNKNOWN.
**Source:** the committed files at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read as text through `git show`. The program is kept beside this file: `A19_INVENTORY_PROGRAM_2026-12-27.txt`. All counts are Claude's own results; nobody has reproduced them.
**Related documents:** `A19_STUDY_2026-12-27.md`; `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md` (all test names); the other evidence files of A19.

## 1. Method and limits

- FI-S001: the program lists the files with `git ls-tree`. Of 414 files it reads the text with `git show` and, for Python files, builds the syntax tree with Python's own `ast` module. Of the other 34, the set-aside files (FI-S005), it takes names only. It imports, installs and runs nothing of the old system. Lines are counted as line ends in the committed file.
- FI-S002: a "test function" is a function `test*` at the top of a file named `test_*.py`, or a method `test*` of a class `Test*` in such a file, as pytest's own defaults collect them (RN-S003). Those defaults also take files named `*_test.py`, and so does the program's rule; no file of that name is among the 448. A "case" is one set of values of a parameter list that stands as a literal in the file.
- FI-S003, what the program cannot see: tests made while running, parameter lists that are calculated (28 lists), modules reached through another module, what a patch does at run time, and what a helper in another file checks. A test counts as "without a check" when neither its body nor a helper of the same file holds an `assert`, a `pytest.raises` or a similar call; it can still fail when the code raises an error.
- FI-S004: that a file names a production module proves nothing about what it checks. Conclusions on assertions stand only in the files on tests that were read.
- FI-S005, tests set aside (D-80, D3): 34 unit test files, 14 of A18 and 20 of the parts of D-77 (section 5). Taken from them: the file name, the number of lines and the names of the tests with their lines, by a search of git for the lines that begin a test. Their text is not loaded and not parsed; imports, patches, mocks, assertions, helpers, parameter lists, skips and marks are neither recorded nor used. Every figure of this file beyond files, lines and test names is therefore a figure of the other 414 files, and says so.
- FI-S006, files that D-07 prohibits: the program takes them out of the list of paths before it loads any file: `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` in every folder, and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt`. Of the 1,438 paths of the baseline three are taken out, by name: `.env.example`, `config/accounts.csv` and that text file. None of them is among the 448 files. The program has one place that loads a text; it refuses the files of D-07, of A18, of D-77 and the 34 set-aside tests.
- FI-S007, what changed on 28-Dec-2026 (Revision 1, after ChatGPT's review): the first version of the program had parsed the 34 set-aside files like the others and had applied the rule of D-07 to production files only, after the test files were loaded. No path of D-07 was among those it loaded (compared by path). It had also looked up names in production files of D-77 (`reports/` and scripts), but in none of A18 and none of `ops_dashboard/`; the present one opens none of them. Its output is discarded and the figures were made again. One thing remains of it: the list of the set-aside files, which was made from the production files that the test files named. It is now a fixed list of file names in the program. Added to it: `test_gemini_data_integrity_check.py`, because D-77 sets a part of the tested program aside. The searches for a name behind TF-029, TF-082, TF-113 and TF-117 were repeated without the set-aside files; the results are the same.

## 2. Totals

@@GROUPS@@

- FI-S010 FACT: pytest finds 5,896 test functions by name: 5,752 in `tests/unit/`, 103 in `tests/integration/`, 24 in `tests/crash_test/` and 17 in `tests/core/`. `ops_dashboard/tests/` (49 files, 20,153 lines) is excluded from A19 and is not in any figure.
- FI-S011 FACT, without the set-aside files: no test function has the same name twice in one file, none is empty, none is asynchronous, and none is marked as expected to fail. No import and no patch names a production module or a member that does not exist, as far as names stand in the text (the files of A18, of D-77 and of D-07 were not opened for this; there only the existence of the file was checked).
- FI-S012 FACT, skipped tests, without the set-aside files: one file as a whole when no `bash` is there (`test_fix065_market_hours_guard.py`, 10 tests); three tests by a mark (`test_config_snapshotter.py` 164 without the folder `config/`; `test_zerodha_login.py` 163 and 199 on Windows); seven calls of `pytest.skip` in three files, for the operating system or a missing live database (`test_ct_harness_safety.py` 122, 127, 142, 149, 239; `test_backup_retention.py` 128; `test_output_retention.py` 182).
- FI-S013 FACT, tests without a check, without the set-aside files: 111 have none in their own body; for 39 of them a helper of the same file checks; 72 have none at all. Most of the 72 are named as "does not raise" or "is a no-op", so they fail only on an error. One test holds nothing but `assert True` (`test_phase18_batch1.py` 22). 17 tests use `assert False` as a forced failure after a call that should raise.
- FI-S014 FACT, means used (how often, in how many files; the suite without the crash scenarios and the set-aside files): @@USES@@
- FI-S015 FACT, without the set-aside files: three pairs of tests have the same body: `test_fix134_ws_reconnect.py` 34 and 150; `test_healthcheck_server.py` 113 and 240; `test_quality_scorer.py` 179 and 316.
- FI-S016 FACT, not collected by pytest: `test_double_release` inside a function (`tests/crash_test/test_fund_manager_edges.py` 103), and the five `test_*.py` files of the crash-test folder that hold only a `main()` (CR-S020).
- FI-S017 FACT, hand-run lists, without the set-aside files: some unit test files end with a list of tests for a run by hand. In seven files the lists name 13 tests that do not exist (`test_events.py`, `test_fix128_circuit_breaker.py`, `test_fix132_healthcheck.py`, `test_fix133_dynamic_sizing.py`, `test_order_placer.py`, `test_order_reconciler.py`, `test_webhook_receiver.py`). pytest does not use these lists.
- FI-S018 FACT: of the 197 production Python files outside A18, D-77 and `ops_dashboard/`, @@UNN@@ are named in an import, a patch or a path in the code by no test file of A19, the set-aside files not counted; apart from package markers: @@UNL@@. Whether a set-aside test names one of them was not looked at. This is no list of untested files: a file can be reached through its package or through another file (two tests get `sr_detector/detector.py` through `sr_detector`), two of the names occur in other words (`cron_watchdog` in a list of `tests/conftest.py`, `request_copy.py` in the head of `test_copy_gate.py`), and being named is no proof of being tested.
- FI-S019 FACT: 34 unit test files with 601 test functions and 11,122 lines are set aside: 14 of A18 (226 test functions) and 20 of D-77 (375) (section 5).
- FI-U001 UNKNOWN / NOT ESTABLISHED: how much of the production code the tests run (no measurement of coverage is in the baseline), and how many of the tests passed at the baseline.

## 3. Which files were read

@@READ@@

- FI-S020: "full" = the whole file; "n of m" = that many test functions with their helpers; "places" = single places read for an inherited item (`A19_INHERITED_ITEMS_2026-12-27.md`), or for the tests that were known to fail (RN-S009), added after the manifest for these reasons; "listed" = by program only; "names only" = set aside, FI-S005.
- FI-S021: nothing said about read tests holds for the listed ones. In six files read in part single places were read besides, for the same reasons: `test_main.py`, `test_startup_checks.py`, `test_eod_squareoff.py`, `test_migrations.py`, `test_signal_processor.py`, `test_order_placer.py`.
- FI-S022: `test_fix133_trade_journal.py` and `test_gemini_premarket_brief.py` are set aside and count as names only; they had been read by mistake (UT-S020). Nothing of their contents is used, here or in another file.

## 4. The ledger

"Checks 0" = tests without a check of their own or of a helper in the file. A dash: not taken, because the file is set aside. The production modules that a file names stand in `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md`.

