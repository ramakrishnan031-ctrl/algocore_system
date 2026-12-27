# A19 STUDY evidence: the inventory of the 448 files and the coverage ledger

**Status:** @@STATUS@@
**Date:** 2026-12-27
**Purpose:** What the 448 files of A19 are, what a program can say about them without running them, and which of them were read. IDs: FI; S a statement, U an UNKNOWN.
**Source:** the committed files at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read as text through `git show`. The program is kept beside this file: `A19_INVENTORY_PROGRAM_2026-12-27.txt`. All counts are Claude's own results; nobody has reproduced them.
**Related documents:** `A19_STUDY_2026-12-27.md`; `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md` (all test names); the other evidence files of A19.

## 1. Method and limits

- FI-S001: the program lists the files with `git ls-tree`, reads each with `git show` and, for Python files, builds the syntax tree with Python's own `ast` module. It imports, installs and runs nothing of the old system. Lines are counted as line ends in the committed file.
- FI-S002: a "test function" is a function `test*` at the top of a file named `test_*.py`, or a method `test*` of a class `Test*` in such a file, as pytest's own defaults collect them (RN-S003). A "case" is one set of values of a parameter list that stands as a literal in the file.
- FI-S003, what the program cannot see: tests made while running, parameter lists that are calculated (29 lists), modules reached through another module, what a patch does at run time, and what a helper in another file checks. A test counts as "without a check" when neither its body nor a helper of the same file holds an `assert`, a `pytest.raises` or a similar call; it can still fail when the code raises an error.
- FI-S004: that a file names a production module proves nothing about what it checks. Conclusions on assertions stand only in the files on tests that were read.

## 2. Totals

@@GROUPS@@

- FI-S010 FACT: pytest finds 5,896 test functions by name: 5,752 in `tests/unit/`, 103 in `tests/integration/`, 24 in `tests/crash_test/` and 17 in `tests/core/`. `ops_dashboard/tests/` (49 files, 20,153 lines) is excluded from A19 and is not in any figure.
- FI-S011 FACT: no test function has the same name twice in one file, none is empty, none is asynchronous, and none is marked as expected to fail. No import and no patch names a production module or a member that does not exist, as far as names stand in the text (the files of A18, of the old dashboard and of D-07 were not opened for this; there only the existence of the file was checked).
- FI-S012 FACT, skipped tests: one file as a whole when no `bash` is there (`test_fix065_market_hours_guard.py`, 10 tests); three tests by a mark (`test_config_snapshotter.py` 164 without the folder `config/`; `test_zerodha_login.py` 163 and 199 on Windows); eight calls of `pytest.skip` in four files, for the operating system or a missing live database (`test_ct_harness_safety.py` 122, 127, 142, 149, 239; `test_backup_retention.py` 128; `test_gui_secret_key.py` 65; `test_output_retention.py` 182).
- FI-S013 FACT, tests without a check: 114 have none in their own body; for 39 of them a helper of the same file checks; 75 have none at all. Most of the 75 are named as "does not raise" or "is a no-op", so they fail only on an error. One test holds nothing but `assert True` (`test_phase18_batch1.py` 22). 17 tests use `assert False` as a forced failure after a call that should raise.
- FI-S014 FACT, means used (tests in how many files, whole suite without the crash scenarios): @@USES@@
- FI-S015 FACT: four pairs of tests have the same body: `test_fix134_ws_reconnect.py` 34 and 150; `test_healthcheck_server.py` 113 and 240; `test_quality_scorer.py` 179 and 316; `test_v3_watchlist_capture.py` 39 and 46.
- FI-S016 FACT, not collected by pytest: `test_double_release` inside a function (`tests/crash_test/test_fund_manager_edges.py` 103), and the five `test_*.py` files of the crash-test folder that hold only a `main()` (CR-S020).
- FI-S017 FACT, hand-run lists: some unit test files end with a list of tests for a run by hand. In seven files the lists name 13 tests that do not exist (`test_events.py`, `test_fix128_circuit_breaker.py`, `test_fix132_healthcheck.py`, `test_fix133_dynamic_sizing.py`, `test_order_placer.py`, `test_order_reconciler.py`, `test_webhook_receiver.py`). pytest does not use these lists.
- FI-S018 FACT: @@UNN@@ of 232 production Python files are named by no test file of A19 in an import, a patch or a path in the code; apart from package markers: @@UNL@@. This is no list of untested files: a file can be reached through its package or through another file (two tests get `sr_detector/detector.py` through `sr_detector`), two of the names occur in other words (`cron_watchdog` in a list of `tests/conftest.py`, `request_copy.py` in the head of `test_copy_gate.py`), and being named is no proof of being tested.
- FI-S019 FACT: 14 unit test files name code of A18, 21 test files code set aside by D-77 (section 5).
- FI-U001 UNKNOWN / NOT ESTABLISHED: how much of the production code the tests run (no measurement of coverage is in the baseline), and how many of the tests passed at the baseline.

## 3. Which files were read

@@READ@@

- FI-S020: "full" = the whole file; "n of m" = that many test functions with their helpers; "places" = single places read for an inherited item (`A19_INHERITED_ITEMS_2026-12-27.md`), or for the tests that were known to fail (RN-S009), added after the manifest for these reasons; "listed" = by program only.
- FI-S021: nothing said about read tests holds for the listed ones. In six files read in part single places were read besides, for the same reasons: `test_main.py`, `test_startup_checks.py`, `test_eod_squareoff.py`, `test_migrations.py`, `test_signal_processor.py`, `test_order_placer.py`.
- FI-S022: `test_fix133_trade_journal.py` and `test_gemini_premarket_brief.py` count as listed; they had been read by mistake (UT-S020).

## 4. The ledger

"Checks 0" = tests without a check of their own or of a helper in the file. The production modules that a file names stand in `A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md`.

