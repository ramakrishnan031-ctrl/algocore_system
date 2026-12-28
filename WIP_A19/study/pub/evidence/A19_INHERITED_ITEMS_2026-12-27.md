# A19 STUDY evidence: the items that other topics left to A19

**Status:** DRAFT — evidence for the A19 STUDY. Checked by Claude against its sources in a separate pass (the STUDY, section 1.5, with its limits); no independent helper checked it (D-80, D4). ChatGPT's review is recorded in the Topic Completion Register, entry A19.
**Date:** 2026-12-27
**Revision history:** First version, 2026-12-27: written by Claude from static reading of the fixed baseline after the A19 opening commit was verified (D-80). Revision 1, 2026-12-28: after ChatGPT's review, in the rows of A16 CW-13 and A17 SG-P11 the words on the set-aside tests; nothing else.
**Purpose:** Every finding, statement and open item of the approved topics that names A19 as owner or as a side, with what the reading of tests and scripts adds to it. IDs: PI.
**Source:** the approved AUDIT records of A02 to A17 and A20, the Audit Findings Register and the Open Issues Register at `55ceb355`; the tests and scripts at `970aabf3`, read as text on 27-Dec-2026. Nothing was run.
**Related documents:** `A19_STUDY_2026-12-27.md`; `A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS_2026-12-27.md` (SC, IT); `A19_CRASH_TEST_TOOLS_AND_SCENARIOS_2026-12-27.md` (CR); `A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS_2026-12-27.md` (UT, TF); `A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md` (FI).

## 1. How the list was made

- PI-S001 FACT: 98 items stand here: those which the owner tables of the approved AUDITs hand to A19, and those whose row in the Audit Findings Register names A19. An item found on both ways stands once.
- PI-S002: the owner, the ID, the classification, the status and the treatment stay as they are recorded. The column "What A19 can add" is FACT where it says what a test or script holds, and INTERPRETATION where it says what a test would or would not show. It is no new finding and no new classification.
- PI-S003: "names only" and "inferred from the names" mean that the test was not opened. "None" means that no test or script was read for the item.
- PI-S004: this list overlaps with the 121 findings compared in the UT file (TF numbers). The two must not be added.
- PI-S005 FACT: A14 (AUDIT section 16.2) and A20 (AUDIT section 14.2) hand over "the tests, which were read as text only", without an ID. A19 read none of the tests of these two parts; they are listed by name. A11 (AUDIT section 13.1) has three rows for A19: `scripts/eod_cleanup.py`, corrected there to be A12's; the T2 script (PI rows of A11 below and SC-S010); and one row that relies on nothing. A01, A12, A13 and A15 hand over nothing with an ID.

Words of the class column: "UNKNOWN" stands for UNKNOWN / NOT ESTABLISHED; "no register row" means a MATCH or a pointer, which the Audit Findings Register does not hold.

## 2. The items

### A02 (3)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-001 | A02 F-16 | Credential names come from two sources, and the configured source has no column for the broker user identifier and password | ISSUE; AGREED | The real-order script takes its API credential by a name built from the account and falls back to a general name; the access token comes from the token file. | `t2_cnc_gtt_realtest.py` 160-163 |
| PI-002 | A02 K-02 | Trading-hour values held as literals and in the dashboard's own copy | ISSUE; AGREED | The same script holds the market hours as literals (09:15 to 15:30) and looks at no trading day. | the same, 122-125 |
| PI-003 | A02 K-07 | `emergency_exit_buffer_pct` and `sl_limit_offset_pct` bypassed by constants | ISSUE; AGREED in part; OPEN QUESTION in part | The same script takes its exit buffer from the constant, the offsets of its GTT legs from the settings. | the same, 265-275, 570-571 |

### A03 (7)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-004 | A03 D-05 | Processes documented or commented as read-only open the live database write-capable, and every gate-passing `StateStore` open writes it | ISSUE; AGREED | `replay_signals.py` calls itself read-only and opens the store in writing mode (SC-S005). | `replay_signals.py` 16, 185 |
| PI-005 | A03 D-13 | Stores left unclosed: the two early returns (A01 S-25), the exception exits (A01 C14) and several scripts | ISSUE; AGREED | The same script never closes the store. | the same, from 185 |
| PI-006 | A03 U-24 | `fetch_fno_ban.py`: per-symbol transactions store a partial ban list without a marker | ISSUE; AGREED | 32 tests. The parts read deal with success and a failed download; no name speaks of a list that is stored in part only (inferred from the names). | `test_fix135_fno_ban.py` 242-275; the other names |
| PI-007 | A03 U-25 | `sr_detector_backfill.py`: "a later run picks it up" against date-limited reads | ISSUE; AGREED | One test asserts that an open trade is skipped and stays empty, with the remark "left for a later run". No test makes that later run. | `test_sr_detector_backfill.py` 90-97 |
| PI-008 | A03 U-28 | UNKNOWN: whether modules imported by `t2_cnc_gtt_realtest.py` open the live database | UNKNOWN; no treatment | The script opens a throwaway store of its own and refuses the live paths before use. Which files its other imports open cannot be settled by reading the tests. | `t2_cnc_gtt_realtest.py` 176-204 |
| PI-009 | A03 Y-36 | the T2 script's isolation from the live analytics file | MATCH; no register row | Confirmed as the owner recorded it: own subfolder, and the check refuses the live main and the live analytics file. | the same, 178-204 |
| PI-010 | A03 G-29 | UNKNOWN: retention of `data_store/` script families with no clean-up | UNKNOWN; no treatment | No test name speaks of cleaning up the folders that the crash-test tools and the T2 script leave under `data_store/` (inferred from the names). | names only |

### A04 (15)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-011 | A04 CL-10 | Private members of the adapter used by other owners (the A04 side of A01 C36d) | ISSUE; AGREED | The script calls the adapter's private tick function, directly and as the placer's tick function. | `t2_cnc_gtt_realtest.py` 274, 589 |
| PI-012 | A04 CL-12 | The eleven script clients choose the account and its credentials by at least eight different rules | ISSUE; AGREED | It is one of the script clients with an account rule of its own (as A02 F-16). | the same, 160-163 |
| PI-013 | A04 CL-14 | The T2 script's second adapter: options as documented, but no instrument cache, so its tick snapping rests on the 0.05 fallback | ISSUE; AGREED | Its adapter is built without an instrument cache, so the tick is the fallback; its own remark says so. No test read builds this adapter; two unread tests import the script (SC-S011). | the same, 165-179, 274 |
| PI-014 | A04 CL-15 | Four script construction paths that handle other token-file problems let a malformed token file escape as an uncaught exception | ISSUE; AGREED | The token file is read without handling a missing or malformed one. | the same, 159 |
| PI-015 | A04 TT-03 | An HTTP error status is classed four different ways at the four HTTP steps, against the file's docstrings: retried as a network error at the password step, a rejection (…) | ISSUE; AGREED | One test covers an error in a 200 answer of the first login step. No read test gives an HTTP error status. | `test_fix135_auto_token.py` 145-166 |
| PI-016 | A04 TT-38 | the token watcher's freshness read and its time limit | MATCH; no register row | The only test of the watcher's time limit is `assert True`; its docstring describes the script in words. | `test_phase18_batch1.py` 18-36 |
| PI-017 | A04 OA-27 | UNKNOWN: the SDK behaviour on which the order actions rely (exception classes and `code`, `DataException`, `None` keywords, internal retries, return types, the GTT (…) | UNKNOWN; no treatment | Every client in the read tests is a stand-in, so the tests hold only what their author expected of the broker's program (UT-S019). | tests of areas 1 and 7 |
| PI-018 | A04 CS-26 | broker reads made again outside the adapter | MATCH; no register row | The script reads positions, the history of orders and the GTT directly from the broker's client, beside the adapter. | `t2_cnc_gtt_realtest.py` 288, 304, 385 |
| PI-019 | A04 RL-05 | The historical closure: the `historical` bucket is the only one with no 429 freeze path, and the closure's broker failures reach no translation and are swallowed by the (…) | ISSUE; AGREED | The rate limit tests read drive orders only; none sends an error 429 on historical data. | TF-076; `test_zerodha_adapter.py` 1707-1876 |
| PI-020 | A04 RL-06 | No request limit is shared across processes: nine script clients use no limiter, three scripts build limiters of their own, and the shadow recorder's "SAME broker (…) | ISSUE; AGREED | The script builds a limiter of its own, and its direct reads (CS-26) use none. | `t2_cnc_gtt_realtest.py` 169 |
| PI-021 | A04 MO-03 | The monitor reads `status_message` from the history entry, which carries the broker's text as `rejection_reason`, so no broker rejection text ever leaves the monitor | ISSUE, KNOWN DEFECT (provisional); AGREED | In TF-003. A second file gives its stand-in entry a `status_message` that the real entry does not have. | `test_fix128_circuit_breaker.py` 50-55 |
| PI-022 | A04 MO-09 | Rehydration's one-step bring-forward cannot reach OPEN, PARTIAL or TRIGGER_PENDING from PENDING, so a reloaded order whose first polled status is COMPLETE, CANCELLED or (…) | ISSUE, KNOWN DEFECT (provisional); AGREED | In TF-004: one test reloads PENDING orders and never polls them. | `test_order_monitor.py` 887, 919 |
| PI-023 | A04 PR-17 | building and handing over of the one product resolver | MATCH; no register row | The script builds its own resolver from the same setting as the program. | `t2_cnc_gtt_realtest.py` 170 |
| PI-024 | A04 CG-04 | The F&O costing (Audit #13, FIX-027) has no non-test caller; as written it would reject NRML for F&O legs, use the equity brokerage and exchange-charge fields for them (…) | ISSUE; AGREED | The F&O cost tests use the product MIS only; none tries NRML with F&O. For shares a test asserts that NRML is refused. | `test_cost_calculator.py` 362-441; 317-325 |
| PI-025 | A04 CG-21 | building and sharing of the one cost calculator | MATCH; no register row | The script builds its own calculator from the same settings. | `t2_cnc_gtt_realtest.py` 171 |

### A05 (2)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-026 | A05 XC-04 | Symbol text, `NSE:<symbol>` quote keys and the 0.05 tick fallback are each handled separately at several sites; no shared helper normalises a symbol or builds a key | ISSUE; AGREED | The script builds the quote key and the exchange as literals of its own. | SC-S007 to SC-S010 |
| PI-027 | A05 XC-06 | Three consumers are documented as fed by the live feed or its candles, but nothing constructs them: the shadow engine's and the breach monitor's docstrings say "on_tick (…) | ISSUE; AGREED | The tests of the shadow engine and of the breach monitor build the objects themselves. That nothing in the program builds them cannot show there (code W; from names and the inventory). | `test_fix135_shadow_engine.py`, `test_fix134_sl_breach.py` (names) |

### A06 (4)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-028 | A06 WI-08 | Detecting a failed webhook server: the boot self-check works as stated, but a bind failure can be masked and nothing watches the server after boot; the runbook's first (…) | ISSUE; AGREED | `scripts/test_webhook.py` answers the same address with "ok" and could be taken for the receiver (SC-S001). | `scripts/test_webhook.py`, whole |
| PI-029 | A06 ET-08 | A unit test comment names the burst gate for a refusal that the code makes at the gap gate; the assertion does not check which gate refused | ISSUE; AGREED | As recorded: the test asserts one admitted signal of five, not which rule refused the others. | `test_entry_throttle.py` 134-150 |
| PI-030 | A06 CK-07 | A network failure loses its cause: both wired fetchers return the exception text as the "body", so the library records no error; the script's table says `has-content` (…) | ISSUE; AGREED | The test's fetcher raises an error, and the library's record of it is asserted. The wired fetchers do not raise but give the text back as the body (A06); no read test gives that. | `test_startup_checks.py` 211-212, 585-594 |
| PI-031 | A06 CK-08 | Run as documented, the script depends on the repository root being importable, which no procedure arranges and the script, unlike most scripts in its folder, does not (…) | ISSUE; AGREED | The test loads the script by its file path with the repository on the path, so the import problem of a run by hand cannot show. | `test_preflight_scanner.py` 28-42 |

### A07 (22)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-032 | A07 SL-04 | Whether strategy control or its import ever raised is not established; a raise would be written as a placement failure and would lose the whole boot summary or status (…) | UNKNOWN; no treatment | No read test and no test name expects strategy control to raise (names; A07's own record says the same). | names only |
| PI-033 | A07 SL-08 | The metrics script's "demotion" to PAPER_ONLY: the docstring, the alert text and the commit describe an automatic demotion with a CRITICAL alert; the code logs the (…) | ISSUE; AGREED | The tests assert the returned true or false, and that a notifier handed in by the test is called. No test asks for a changed state of the strategy or goes through the script's own run. | `test_fix134_strategy_metrics.py` 196-245 |
| PI-034 | A07 SL-22 | The registry's direction is never refreshed from the strategy file it is said to mirror, conflicts are computed against the stored copy over the whole trade history, and (…) | ISSUE; AGREED | One test gives closed trades of both directions and asserts that the declared direction is kept and marked. A changed strategy file is not tested. | `test_strategy_registry_officer.py` 65-86 |
| PI-035 | A07 SL-24 | An unreadable registry state file is treated as absent: the officer silently works from the seed, re-announces, drops rows and may overwrite the state (A07's side of A03 (…) | ISSUE; Covered by A03 E-08's agreed treatment | A name exists for a missing state ("falls back to the seed silently"), none for an unreadable one (inferred from the names). | `test_registry_seed_state_split.py` 202 (name) |
| PI-036 | A07 SR-03 | The statuses are not the "REJECTED_<step>" family that P18, the result's comment, module 29 and module 30 describe, nor P16's REJECTED_SCREEN: only REJECTED_SIGNAL_AGE (…) | ISSUE; AGREED | The end-to-end test accepts a step error, the age, a missing quote or any score below 60 as the refusal, so it cannot tell the statuses apart. | `test_end_to_end_smoke.py` 192-217 |
| PI-037 | A07 SR-04 | A stock at its circuit limit: a score input on `off` and `shadow` (where R3's proximity test on the trigger price lets it through), a hard reject on `enforce`; the (…) | ISSUE; AGREED | Three tests fix today's split: a hit limit scores zero, and the strict gate rejects. | `test_secondary_screener.py` 226; `test_hard_gate.py` 45, 198 |
| PI-038 | A07 SR-17 | Runtime facts of the screener's records that do not survive: exceptions out of `screen()` in production, the "68.99 % of the corpus" figure, and what the readers showed | UNKNOWN; no treatment | No test can show which errors left the screener in production. | none |
| PI-039 | A07 SR-30 | several result rows for one signal, the writer's side | MATCH; no register row | No read test asks for the number of result rows of one signal. | tests of area 10 |
| PI-040 | A07 SX-04 | The units of `min_adr_pct` and `max_spread_pct`: the steps compare the field with a percentage, so the committed 0.005 demands a spread of at most 0.005 % of the mid (…) | ISSUE; AGREED | The step tests use 0.1 as the limit of the spread; the committed 0.005 is not tried. | `test_step_executor.py` 56-57, 399 |
| PI-041 | A07 SX-11 | A timed-out step is recorded `TIMEOUT` with the neutral 0.5 and is not an error step, for every step, the circuit and age steps included; the April sources make a step (…) | ISSUE; AGREED | Two tests assert the neutral 0.5 for a step that ran out of time and that it is not an error. | `test_phase19_batch3.py` 21-49; `test_ms3_step_timeout_bounds_caller.py` 142-152 |
| PI-042 | A07 SX-29 | `shutdown` and the stop sequence | MATCH; no register row | Two tests cover the shutdown after a rotation of the pool and a run after the shutdown. | `test_ms3_step_timeout_bounds_caller.py` 167-181 |
| PI-043 | A07 QS-02 | A timed-out step is scored at half its weight (FIX-091), not left out of the denominator as the FIX-042 docstring, its commit and A19's test describe, nor scored 0.0 as (…) | ISSUE; AGREED | A test asserts that a step missing "due to broker API delay" leaves the denominator (55 of 90 = 61); the real executor hands over 0.5 (SX-11). The two tests describe different things as a time-out. | `test_quality_scorer.py` 247-278 |
| PI-044 | A07 QS-06 | Four fields of `ScoreResult` (`passed`, `step_scores`, `missing_steps`, `tier_thresholds`) are computed on every screening and read only by A19's tests; `passed` is (…) | ISSUE; AGREED | The scorer's tests read these four fields; whether anything else reads them is A07's finding. | `test_quality_scorer.py` |
| PI-045 | A07 HG-04 | The must-have gates treat a NaN three ways: `gate_confirm` passes it (any of its seven data values or two thresholds), `gate_pullback` fails it except a NaN (…) | ISSUE; AGREED | Tests of A18's chain: names only, not opened. | none |
| PI-046 | A07 HG-06 | `gate_rr`: no test of the side value or of the signs of the ATR and the multiplier (a negative value raises the ratio and can turn a FAIL into a PASS), and eight of the (…) | ISSUE; AGREED | As HG-04. The inputs quoted by A07 are A07's reading. | none |
| PI-047 | A07 HG-12 | The signal-age limit is 60 s on every A07 route (step 10, R8, the HardGate), against LOCKED P9a's 90 s; the weights file still names "≤ 90s, P9a" beside a key comment (…) | ISSUE; Covered by A02 T-20's and A06 PQ-08's agreed treatments | The gate test uses 60 seconds. | `test_hard_gate.py` 57 |
| PI-048 | A07 EG-02 | The end-of-day clear (FIX-046) is not wired: `main.py` builds the end-of-day object without the gate, so `clear_all()` is never reached, against the FIX-046 commit (…) | ISSUE; AGREED | No test builds the end-of-day object as `main.py` does; the tests of the clearing set the gate by hand. | `test_eod_squareoff.py` 1808-1860 |
| PI-049 | A07 EG-06 | After a failed release the gate still calls back, so a `PRICE_HIT` resumption proceeds while the row and the old status remain; at a later start the row can be restored (…) | ISSUE; Covered by A03 Q-11's and A06 EV-11's agreed treatments | No read test makes the release fail and then restarts. | `test_entry_gate.py` 254-1149 |
| PI-050 | A07 EG-15 | Legacy statements conflict on whether the gate path was active; the conflict is kept, and none of the statements is evidence of what production did | UNKNOWN; no treatment | Tests are no evidence of what production did. | none |
| PI-051 | A07 EG-27 | the gate's status writes and their readers | MATCH; no register row | The three release statuses are asserted in the gate's tests; readers of the status are not tested there. | `test_entry_gate.py` 254-1149 |
| PI-052 | A07 XS-04 | Rama states (24-Nov-2026) that the configuration files were changed locally and pushed and, later, directly on the VM; which values were in force when, and whether an (…) | UNKNOWN; no treatment | Two crash-test tools write settings or accounts, and one shell script puts settings back; the three legacy reports name changed files (HISTORICAL). | CR-S005 ff., CR-S034, CR-S035 |
| PI-053 | A07 XS-24 | further test files that name A07 data | MATCH; no register row | The statements quoted by A07 were read again where they are in tests that were read (SR-03, SR-04, IT-S014, IT-S023). | as named |

### A08 (24)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-054 | A08 CZ-01 | HIGH confidence: the "≥2 distinct method-types" condition is always met by two votes that both come from the swing pivots, so a zone is HIGH on swing agreement across (…) | ISSUE; AGREED | A test gives a zone two swing votes of different timeframes and asserts HIGH: the behaviour is fixed as right. | `test_sr_detector_units.py` 83-95 |
| PI-055 | A08 CZ-02 | Pivots: an outside bar yields both a HIGH and a LOW pivot, which the docstring says happens "only in degenerate single-bar windows"; every bar of a flat top shorter than (…) | ISSUE; AGREED | The tests cover a clear peak, a clear trough and a flat row of nine bars; no outside bar and no flat top shorter than the window. | `test_sr_detector_units.py` 30-45 |
| PI-056 | A08 CZ-05 | Candle order: the pivots treat list position as time and rely on their documented "chronological" input, which nothing in the core checks; whether the rows were ever out (…) | UNKNOWN; no treatment | No test gives candles out of order. | the same; `test_sr_detector_fetch.py` 14-24 |
| PI-057 | A08 CZ-10 | The buffer default: `ScoringParams.band_buffer_pct` is 0.0 while the builder, the loader and the committed file give 0.1, so the unit tests score without the buffer the (…) | ISSUE; AGREED | As recorded: the parameters of the unit tests are the class's defaults, without the buffer of the settings. | `test_sr_detector_units.py` 79-80 |
| PI-058 | A08 CZ-14 | Documentation and residue in the core: "Pure data — no behaviour", an untracked "spec E", the `score` comment's one path of two, three members and one import with no (…) | ISSUE; AGREED | The comment on the votes stands as recorded. | the same, 104-108 |
| PI-059 | A08 FC-01 | The fetcher cache's key leaves out the window: since `536172cfadfdd28ec9e5f8c00f9d549f0cd57dc2` one object can be asked two windows for one interval under one key, and a (…) | ISSUE; AGREED | The cache test asks the same window twice; never two windows for one interval. | `test_sr_detector_fetch.py` |
| PI-060 | A08 FC-02 | Both caches age their entries by the wall clock (`now_ist`) while the fetcher's comment names a monotonic time: a backward clock step serves entries beyond their TTL (…) | ISSUE; AGREED | The clock of the cache tests is fixed or moves forward; no step back. | `test_sr_v2_zone_cache.py` 31-57 |
| PI-061 | A08 FC-03 | Nothing is ever removed from either cache: the fetcher's `_mem` and the zone cache's `_store` keep their entries for the life of the object, `evict_expired`, `size` and (…) | ISSUE; AGREED | An entry that is too old counts as a miss; that it stays in memory is not looked at. | the same, 43 |
| PI-062 | A08 FC-04 | The re-warm scan returns every stored symbol whose age has reached `ttl − margin`, expired ones included, with no market-hours test, so each symbol warmed once is (…) | ISSUE; AGREED | Ages of 1,600 and 1,000 seconds are tried; repeated misses are not. | the same, 51-57 |
| PI-063 | A08 FC-05 | A `ZoneSet`'s age counts from its `put`, not from its candles' fetch: at the committed values a set reported at most about 1500 s old can rest on candles about 3000 s (…) | UNKNOWN; no treatment | No test compares the age of the candles with the age of the entry. | the same |
| PI-064 | A08 FC-06 | Partial and empty results are stored like complete ones: `warm` stores whatever non-empty subset of the intervals came back, and an empty zone set, returning `True` (…) | ISSUE, KNOWN DEFECT (provisional); AGREED | In TF-104. In the fetch test a failed or empty interval is left out and the rest accepted. | the same, 98, 107; `test_sr_detector_fetch.py` 101-125 |
| PI-065 | A08 FC-07 | The prior day is taken by list position: `prior_day_levels` returns the second-to-last daily candle whatever the dates, which is the previous trading day only when the (…) | ISSUE, KNOWN DEFECT (provisional); AGREED | In TF-105: one test hands over the ready prior-day level; another runs the function on three days in a row, where place in the list and date agree. A list without yesterday's candle is not tried. | `test_sr_detector_units.py` 111; `test_sr_anchors.py` 111-123 |
| PI-066 | A08 FC-14 | Order and duplicates at the fetch layer: no step of the four files sorts, de-duplicates or checks the order of the fetched rows, which are passed and cached in the (…) | UNKNOWN; no treatment | As CZ-05: rows are passed on in the order given; no order is asserted. | `test_sr_detector_fetch.py` 14-24 |
| PI-067 | A08 VO-02 | As of when the V1 evidence is computed: the windows end when the worker reaches the candidate, cached lists can be up to 1800 s old, nothing cuts the candles at the (…) | UNKNOWN; no treatment | The observer's tests were looked at by name only; none speaks of the time of the evidence (inferred from the names). | `test_sr_detector_observer.py` 88-235 (names) |
| PI-068 | A08 VO-04 | Placed trades that leave no row: an ambiguous placement time-out never reaches the seam, and a candidate handed to the observer leaves no row on a full queue, at `stop` (…) | ISSUE; AGREED | Names speak of a full queue and of errors that do not reach the caller, none of a record of the gap (inferred from the names). | the same |
| PI-069 | A08 VO-07 | "A still-open trade is left NULL so a later run picks it up": every run selects only its own date's rows and the declared 15:58 run passes no date, so a row skipped as (…) | ISSUE; AGREED | As A03 U-25. | `test_sr_detector_backfill.py` 90-97 |
| PI-070 | A08 VO-08 | The guard and manual runs: `_cron_main`'s docstring and its commit say the guard is outside `main()` so that a manual run on a non-trading day is never blocked, but the (…) | ISSUE; AGREED | The guard test looks for the guard's word in the file; that the command line can only enter through the guard is not looked at. | `test_s1_market_day_guard.py` 95-182 |
| PI-071 | A08 RT-01 | The monitor's elapsed time at the baseline wiring: `_evaluate` subtracts the naive divert time from the aware `time_authority.now_ist`, which by Python's semantics (…) | ISSUE; AGREED | In TF-106: the monitor's tests give a clock without time zone. | `test_sr_v2_monitor.py` 17, 89-90 |
| PI-072 | A08 RT-03 | The candles the fold receives and how it treats them: no as-of cut, so a still-forming minute can decide at once; the divert's own minute counted or not by the (…) | ISSUE; AGREED | No candle that is still forming, out of order or not a number. | the same, 123-190 |
| PI-073 | A08 RT-05 | The duplicate guard drops only a later signal that would itself divert: a parked symbol's signal outside a zone goes to normal placement, and the symbol is free again (…) | ISSUE; AGREED | After a reload only the presence of the symbol is asserted; no second signal of a parked symbol. | the same, 188-194 |
| PI-074 | A08 SC-01 | The export cannot produce its CSV: by reading, its real wiring stops at an import (if one raises where it runs) or else at L139 with a `TypeError` inside `load_all`, at (…) | ISSUE, KNOWN DEFECT (provisional); AGREED | The four tests call pure functions only; none enters the wiring that cannot run. | `test_sr_level_export.py`, whole |
| PI-075 | A08 SC-04 | The export's failure handling of its output: a whole-pair fetch failure gives no rows, as the docstring states, but through a fetch-failed analysis and not the `None` (…) | ISSUE; AGREED | As SC-01: an analysis without result is given by the test, a failed fetch is not made. | the same |
| PI-076 | A08 SC-17 | the export's pure core | MATCH; no register row | As recorded: rows, header and one line per row. | the same |
| PI-077 | A08 XW-24 | the tests' stated expectations at the interface | MATCH; no register row | The statement on rule A4 was read again; the others are A08's reading. | `test_config_auditor.py` 87-132 |

### A09 (12)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-078 | A09 PD-05 | `marketable_limit_price`'s "Raises" omits the negative-buffer error, and its result is not checked: a SELL at an LTP of about one tick, like a GTT SELL leg at a trigger (…) | ISSUE; OPEN QUESTION | Tests ask for errors at a zero price and a wrong side; none for a negative buffer or a sale at one tick. | `test_fix181.py` 193-218 |
| PI-079 | A09 PD-06 | `clamp_exit_into_band`: in a band of ratio at most 1.0408 the safe edges cross and the result lies outside the stated band; an unclamped price is returned unsnapped (…) | ISSUE; OPEN QUESTION | In TF-021: all tested bands are wide. | `test_price_math.py` 148-238 |
| PI-080 | A09 PD-15 | The ATR HALT reject is raised with the check name "REJECTED_NO_ATR_DATA", which already carries the prefix that A06's handlers add, so the stored status is (…) | ISSUE; OPEN QUESTION | Two tests assert the check name `REJECTED_NO_ATR_DATA` as right; the status that is stored later, with the prefix twice, is not looked at. The migration test takes the single form. | `test_signal_processor.py` 1155-1182; `test_migrations.py` 370-378 |
| PI-081 | A09 PS-01 | Code-carried descriptions in the sizer that its code does not match: the five-value constraint list, "eight return sites", the docstring formula and its "Raises" text (…) | ISSUE; OPEN QUESTION | One of its points, the "Raises" text: a test fixes that a stop equal to the entry gives a refused result and no error. No test reads the descriptions. | `test_position_sizer.py` 629-636 |
| PI-082 | A09 PS-03 | The tick guard is a strict float comparison with no tolerance: a stop exactly one tick from the entry can be computed as a distance below 0.05 and rejected as (…) | ISSUE; OPEN QUESTION | Distances of half a tick and of two ticks, and 0.004, 0.04 and 0.06, are tried; exactly one tick is not. | `test_q9_sizing_floors_caps_wired.py` 694-707; `test_position_sizer.py` 828-870 |
| PI-083 | A09 PS-04 | The input quantity guard tests the risk quantity alone, before the minimum, so from a total capital of about Rs 50,000 it rejects signals whose ordered quantity, bounded (…) | ISSUE; OPEN QUESTION | One integration test shows the input guard and its name. | `test_q9_sizing_floors_caps_wired.py` 694, 709 |
| PI-084 | A09 PS-18 | the sizing modes | MATCH; no register row | The change of the reported limit (NI-18) is stated in the head of its test; two integration tests fix the behaviour. | `test_ni18_constraint_reports_multiplier.py` 8-20; `test_q9_sizing_floors_caps_wired.py` 804, 846 |
| PI-085 | A09 RE-03 | The delivery branches of checks 4 and 5 read database rows only: they add no live-reservation term and their inner join needs the CNC ENTRY order row, which the placer (…) | ISSUE; OPEN QUESTION | In TF-025: the stand-in money object reports no live reservation. | `test_phase3_delivery_caps_conditional_capital.py` 136, 149 |
| PI-086 | A09 RE-04 | The per-symbol checks inside the lock (check 9, check 10 and the symbol-direction rule) read trade rows only, so a same-symbol entry that has reserved but not yet (…) | ISSUE; OPEN QUESTION | In TF-026: no entry that has reserved and not yet written its row. | `test_risk_engine.py` 1057, 1075, 1122 |
| PI-087 | A09 RE-15 | Check 4's legacy total counts an entry twice while that entry is being placed (its PENDING_FILL row is in the database count and it is still in the processor's in-flight (…) | ISSUE; OPEN QUESTION | In TF-027: the number of signals in work is always 1. | `test_risk_engine.py` 378, 409, 471 |
| PI-088 | A09 GA-01 | The pause lives only in an in-memory set that is never dated or cleared: a restart at or after the cutoff drops a pause that can no longer be re-created, against the (…) | ISSUE; OPEN QUESTION | In TF-035: the text "re-pause" is asserted. | `test_fix130_strategy_governor.py` 222 |
| PI-089 | A09 GA-05 | The performance allocator is never constructed, while the configuration ("PerformanceAllocator weights applied to sizing"), the boot print ("x perf_weights"), two (…) | ISSUE; OPEN QUESTION | Two heads of tests describe the allocator as running; another test asserts from the source text that nothing supplies its weight. The tests contradict each other in words; the last agrees with the finding. | `test_mc6_zero_multiplier_skip.py` 18-19; `test_fix133_dynamic_sizing.py` 72-82; `test_q9_sizing_floors_caps_wired.py` 874 |

### A10 (2)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-090 | A10 AS-04 | The EntryEngine soft-failure contract (EE2, EE3, OPC4, OP-BL8f, `rejection_reason`) against code in which no `execute` returns `success=False`; the soft-failure branch (…) | ISSUE; OPEN QUESTION | The test still named for the soft failure says in its head that the case no longer exists, and checks a success. No test lets an engine return "no success". | `test_order_placer.py` 2807-2820 |
| PI-091 | A10 AS-11 | The "ORDER PLACED" alert: sent on acceptance, as OP2's synchronous placement intends, but its body states a "Fill" price and marks the stop and the target as done when (…) | ISSUE; OPEN QUESTION | The alert's words "Fill:" and "Smart TGT monitoring: ACTIVE" are asserted. | `test_alert_direction_eod_29jun.py` 149-164 |

### A11 (2)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-092 | A11 GT-27 | L1-016 (A03 H-05): whether more than one ACTIVE gtt_state row can exist for an open trade (UNKNOWN / NOT ESTABLISHED, kept) | UNKNOWN; no treatment | The script writes CANCELLED on cleaning up, in its own store only. | `t2_cnc_gtt_realtest.py` 341-347 |
| PI-093 | A11 GT-28 | L1-032 (A03 U-28) and the A19 boundary: what scripts/t2_cnc_gtt_realtest.py constructs and calls in A11 code (UNKNOWN / NOT ESTABLISHED, kept; mapped only) | UNKNOWN; no treatment | Mapped in SC-S010: it builds the GTT placer with its own store; the rest of the question stays open. | the same, 583-592 |

### A16 (3)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-094 | A16 JR-01 | Two jobs marked `market_day_only` have no holiday guard, and the test that is to prove "30/30" passes them because their files contain the searched word for another (…) | ISSUE; AGREED | Read again: the test searches the file for one of three words and passes over a missing file silently. | `test_s1_market_day_guard.py` 139-182 |
| PI-095 | A16 SD-30 | the committed crontab against the registry | MATCH; no register row | The tests of the crontab file look at the shell line and at how the settings are loaded; none compares it with the registry in the files read. | `test_cron_registry.py` 107-165 |
| PI-096 | A16 CW-13 | The watchdog's own failures raise nothing: without a database it ends with 1 and no alert, after a failed write it still prints "CRITICAL sentinel written", and no (…) | ISSUE; AGREED | No test runs or imports `scripts/cron_watchdog.py` (the set-aside tests not counted); it stands only in a list of `tests/conftest.py` whose modules get another folder for alert files. | inventory (FI-S018); `tests/conftest.py` 25-29 |

### A17 (2)

| Ref | Item | What it is (owner's record) | Owner's class; status | What A19 can add from the tests and scripts | Place |
|---|---|---|---|---|---|
| PI-097 | A17 SG-P11 | no test for the security scripts | hand-off; no register row | By A17 no test covers these scripts. The inventory (the set-aside tests not counted) agrees for `approve_ssh_keys.py`; `request_copy.py` is named in the head of one test file, which does not import it. Shell files are not in the inventory's list. | inventory; `test_copy_gate.py` 1; A17 SG-S075 |
| PI-098 | A17 HD-P01 | the tests of the market-hours guard | pointer; no register row | The ten tests run the shipped guard as a shell file for times and days. That the hook calls it is seen only as a name in the hook's text; what the hook does when the guard is missing (the push passes, `pre-receive` 39-46) is not tested. | `test_fix065_market_hours_guard.py`, whole |

## 3. Open items of the Open Issues Register that name A19 as an owner

All four are OPEN on Rama's word; A19 changes nothing in them.

| Item | Subject | What A19 can add |
|---|---|---|
| A03-11 | the read-only wish for programs that only read; `replay_signals.py` is one of them | PI rows of A03 D-05 and D-13: the script calls itself read-only and opens the store in writing mode |
| A03-46 | how long the files under `data_store/` are kept (G-29) | the crash-test tools and the T2 script leave folders there (CR file; `t2_cnc_gtt_realtest.py` 178 to 188); no test name speaks of their clean-up |
| A04-06 | the proof with real money of 29 to 31-Jul-2026 (CL-14) | the script is described in SC-S007 to SC-S011; whether and how it was run, no file of A19 shows |
| A04-28 | one request limit for all programs (RL-06) | the script builds a limiter of its own and reads three things without one |

## 4. Points that concern the tests as a whole

- PI-S010 INTERPRETATION: for most items the tests confirm the owner's reading from the other side: the case is not built, or the behaviour is asserted as it is. Tests that speak against an owner's finding were not met. Two add a detail: the text of the test on the allocator's weight agrees with A09 GA-05 while two other test heads contradict it, and the test on the plateau narrows A08 CZ-02 to flat tops shorter than the window, which is how A08 worded it.
- PI-S011 FACT: three items cannot be answered from A19's files at all: what production did (A07 SR-17, EG-15; A07 XS-04 but for the crash-test tools).
- PI-U001 UNKNOWN / NOT ESTABLISHED: the items marked "names only" beyond what the names say.
