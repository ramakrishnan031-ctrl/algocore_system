# A09 P05 — Fund manager: ledger, rehydration, invariant, drift and broker sync — CHECK

Helper working file under the D-44 working method; not a project record. Checker for part P05 of Phase 1 topic A09.

| Field | Entry |
|---|---|
| Part and role | P05; CHECK helper (second helper). The draft `A09_P05_LEDGER_REHYDRATION_INVARIANT_DRIFT_DRAFT.md` (P05-S001 to P05-S092 and its 22 points for the AUDIT) is checked statement by statement and is not edited. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; `git rev-parse HEAD` re-read, working tree clean); local read-only clone, read with Read, grep, sed and awk only; nothing run, imported, tested or installed; no endpoint contacted. |
| Records read | Decision Register D-44 (through the briefs); A01 AUDIT C22 (block), C27 (block), C29, B-22, S-27, M-11, M-28, IC-49, IC-51, IC-52 and section 8 rows; A01 STUDY C22; A03 AUDIT D-14, Q-19, Z-01, P-28 row, H-04; A04 AUDIT RD-06, RD-25; A08 AUDIT RT-11 and its A09 handoff row; Open Issues Register A01-12, A03-16, A03-44, A03-47, A04-20; the checked parts P02 (P02-S114) and P04 (`A09_P04_CHECK.md`, which governs every P04 statement it corrects). |
| Started | 01-Dec-2026 14:46 IST (block 1 written 15:08 IST) |

## 0. Verdicts and method

- **CONFIRMED**: the statement holds at the cited lines (or at lines that differ only trivially, noted). A "Note" adds
  precision without making the statement wrong.
- **CORRECTED**: something in the statement is wrong or materially incomplete; the correct fact and the baseline lines
  are given. "(lines only)" would mark a correction of line references with the fact unchanged (none was needed).
- **NOT SUPPORTED**: the evidence does not support the statement.
- Lines without a path are in `capital/fund_manager.py`. Arithmetic is plain numbers worked by hand (INTERPRETATION,
  never runtime evidence). Every arithmetic example in the draft was re-traced against the code lines it rests on.
- Execution: no statement of the draft relies on executing legacy code. Every behavioural claim is read from the code;
  the few that rest on language or library semantics (P05-S030: Python's `isoformat()` drops a zero fraction and ASCII
  '+' sorts before '.'; P05-S063: `str()` of an exception built with `super().__init__(message)` is the message) are
  general facts, not executions; P05-S002 explicitly leaves SQLite's storage of a non-finite value unexamined.
- Boundaries checked: A01-12 is recorded as facts only (P05-S017, P05-S019, P05-S083 and the conventions say its
  history stays OPEN; no statement asks or answers it); A04-20 is unchanged (P05-S006, P05-S083: history OPEN, code
  only). No earlier topic's ID, owner, classification, treatment or status is altered.

<!-- END OF SECTION 0 -->

## 1. Statements P05-S001 to P05-S025

**P05-S001** — CONFIRMED. L445-495: guard L457-465; INIT row L468-476 (`amount=broker_balance`, `bucket="both"`,
`balance_before=0.0`, `balance_after=broker_balance`, the f-string reason at L475); the IDs, `margin_delta` and
`pnl_delta` take the `_write_ledger` defaults (L2529-2536); in-memory change L477-488. `self._write_ledger(` occurs only
at L468, L584, L658, L727, L838, L954, L1300, L1438 and L1702 (text search), none in L1767-1893 or L1967-2146. The
INTERPRETATION is sound: in live mode the INIT row holds net − Σ while `_total` after the boot is net + C
(P05-S008), so the two differ by C + Σ.

**P05-S002** — CORRECTED (interpretation: the failure threshold and the assumptions behind it). The FACT part holds:
L456-488 test nothing about the value; `main.py` L2815 calls the replay, whose single check is L1878-1883.
Corrections:
(i) With no open trade and no Phase 2 row, the boot fails for any seed below −1.0, not only below about −1.43. The
global call sums the partitions (L2455-2465), so a seed between −1.43 and −1.0 (for example −1.20: intraday −0.84,
positional −0.36, both above the per-bucket trigger of L2427-2443) fails the global guard on `margin_available` (sum
−1.20 < −1.0; `capital/invariant.py` L155-160, L232-233), with the same result: hard kill after the lock (L1886-1887),
`CapitalStateInconsistent`, exit 3 (`main.py` L2822-2825). The per-bucket guard is only the first to raise once the
seed is below about −1.43 (1.0 / 0.70 = 1.4286).
(ii) The arithmetic assumes no RELEASE_USED row of the day: Phase 2 adds each row's P&L to its own bucket
(L1864-1872), so the end-of-replay figures are then not 0.70 and 0.30 of the seed; "a seed of 0.0 ... passes (every
partition 0.0)" holds only when no bucket's P&L for the day is below −1.0 (live-mode case: see the correction to
P05-S006).
(iii) Precision: "always follows" holds in live mode; in paper mode `check_paper_capital_consistency` runs between the
two calls and returns 3 on a divergence before the replay (`main.py` L2768-2778; `utils/startup_checks.py` L966-1014,
a no-op in live mode at L989-990).

**P05-S003** — CONFIRMED. `main.py` L2749-2752, L2755-2756, L2757-2760, L2761, L2815-2817; L2074-2078. No `try`
encloses L2761: the only `try` blocks of `_main_locked` between L2700 and L2830 are L2768-2778 and L2814-2825. A01
AUDIT B-22 (MATCH as wiring; "the arithmetic and its agreement with the re-sync are A09's") and S-27 ("the live seed
is a broker call outside any try") as cited. Note: an uncaught exception leaves `_main_locked` through `main()`'s
`finally` (L2187-2190) to the module handlers: a `TradingSystemError` exits 1 (L4288-4290), any other exception 2
(L4291-4293).

**P05-S004** — CONFIRMED. L1938-1965 (floor L1958-1961, sum L1962-1965); L1918-1936 (`entry_type = 'RELEASE_USED'`,
`ts >= ?`, `pnl_delta != 0`, `ORDER BY ledger_id ASC`); no lock and no `_assert_initialized` (P04-S022; the P04 CHECK's
note to P04-S034); `main.py` L2758-2761 (the right operand of L2076-2077 is evaluated after the broker read and before
`initialize`). The docstring L1944-1956 is quoted faithfully (ellipses mark omitted words only); `main.py` L2055-2073
repeats it.

**P05-S005** — CONFIRMED. `broker/zerodha_adapter.py` L1485-1531; `MarginInfo` L199-204 (frozen dataclass; L205 is
blank); paper branch L1493-1506; rate limiter L1508; the only `try` is L1510-1513, around `kite.margins` alone; L1518,
L1520; INFO `get_margins call_end` L1526-1530. A04 AUDIT RD-06 states the same facts. Note (omission O-01 below): data
that is present but malformed is not defaulted: a `net` of `None` or a non-numeric string makes `float(...)` raise at
L1520, and an `available` or `utilised` value that is not a dictionary raises at L1521-1522 (A04 RD-06 records the
`None` case under RD-04), all outside the translating `try`, so the exception is not a broker error.

**P05-S006** — CORRECTED (interpretation: one case missing). The first and last sentences hold (`main.py` L2074-2078,
L2761; A01 S-27; A04-20 stays OPEN and nothing is said about its history). The case analysis holds only when Σ = 0 (no
RELEASE_USED P&L earlier that day: the normal pre-market or first boot of a day). At a mid-day restart with a zero read,
the seed is −Σ and Phase 2 adds each row's P&L to its own bucket (L1864-1872). With no open trade and no carry,
intraday availability ends at 0.30 Σ_intraday − 0.70 Σ_positional and positional availability at the same figure with
the opposite sign (`_total` = 0.0), so the boot stops at Phase 3 (per-bucket guard; hard kill, `CapitalStateInconsistent`,
exit 3) whenever that figure exceeds 1.0 rupee in size. Arithmetic: Σ = +300, all intraday: seed −300; intraday
−210 + 300 = +90; positional −90 → violation. Σ = −300, all intraday: seed +300; intraday 210 − 300 = −90 → violation.
So a zero read gives a zero-capital session only when Σ is zero (or split about 70/30 between the buckets) and no
intraday trade is open; otherwise the boot fails. Whether any such boot occurred: UNKNOWN / NOT ESTABLISHED (P05-S089).

**P05-S007** — CONFIRMED. `main.py` L4191-4200 (body `Capital: ₹{float(_startup_capital):,.0f}`, rounded to the rupee,
inside the `try` L4181-4203), L4209. Note: the banner is printed only in interactive mode (L4208).

**P05-S008** — CORRECTED (one clause: a sign). The formulas were re-traced and hold: live seed net_boot − Σ (`main.py`
L2074-2078); `_total` = seed (L477); Phase 1 does not touch `_total`; the carry block adds C (L1837); Phase 2 adds each
selected row's P&L (L1871), the same rows as the seed's Σ (P05-S046); so `_total` = net_boot + C. The sync sets
`new_total` = net_0915 + 0.0 + C (L1430-1431; the intraday carry is 0.0 by L1831). Wrong clause: the FM9 delta is
(net_0915 + C) − (net_boot + C + ΔT) = net_0915 − net_boot − ΔT, where ΔT is the change made to `_total` between the
two reads (in practice the net P&L that `release_used` adds, L1326): "minus", not "plus", any such change; a P&L booked
by the fund manager between the reads lowers the delta by that amount. The rest holds: the per-bucket difference
(Phase 2 credits each row's bucket, L1869; the seed's subtraction is split by L478 and L481; the sync re-splits by
`_bucket_base`, L1454-1467, L2331-2335) and the 09:15-only caller (P05-S020). A01 STUDY C22 ("Whether the two
adjustments agree is A09's") as cited.

**P05-S009** — CONFIRMED (the UNKNOWN is kept, rightly). Texts: L1944-1949 (M-C1, 07-Jul) and
`orders/order_reconciler.py` L3702-3721 ("WHY CHECK 1 CHANGED (20-Aug-2026, measured live)"; the CASH sentence
L3709-3711; the identity L3720). Neither names the other (text search: no "M-C1", "carryover" or `compute_live_seed`
in the reconciler; no G3 reference in the M-C1 texts of the fund manager or `main.py`). Arithmetic re-traced: before
the restart `_total` = 10,000 − 300 = 9,700 (`release_used` adds the net P&L, L1326); G3 reading: seed 10,000 − (−300)
= 10,300, Phase 2 −300 → 10,000, that is +300 against the process's 9,700; on a profit day of +300 the process had
10,300 and the restart gives 9,700 + 300 = 10,000, −300; M-C1 reading: net 9,700, seed 10,000, Phase 2 → 9,700. P02-S114
is CONFIRMED in `A09_P02_CHECK.md` (the sizer reads `total`); P04-S094 is CONFIRMED (`loss_limit =
self._daily_loss_limit_pct * self._total`, L1347). A04 AUDIT RD-06: "the broker's own definitions of the three fields
are UNKNOWN / NOT ESTABLISHED (P03-S280)". No reading is preferred.

**P05-S010** — CONFIRMED. L1411-1419, L23-24, L1424-1429.

**P05-S011** — CONFIRMED. L1420, L1421, L1422, L1430-1431, L1437-1446, L1449, L1454-1467, L1468-1472, L1487-1494,
L1499-1517, L1522-1527, L1530-1537, L1539-1541; no assignment to the reserved or used fields, `_reservations` or the
carries in L1411-1541.

**P05-S012** — CONFIRMED. L1438-1446 with the defaults L2529-2536; `core/schema.sql` L527-528 ("available before
mutation (bucket-scoped)", "available after mutation (bucket-scoped)").

**P05-S013** — CONFIRMED. L2311-2335 (L2331-2335), L1454-1467; FM12's check (P04-S017). Arithmetic: the bases sum to
(`_total` − carry) × (0.70 + 0.30) + carry = `_total`. Note: the parenthetical list of failure routes omits the global
guards on the summed partitions (the draft's own P05-S060): two availabilities each between −1.0 and 0 whose sum is
below −1.0 fail the global `margin_available` guard; in that case no overflow event is published (the overflow test is
per bucket, L1499-1502) although the violation is raised (see the correction to P05-S015).

**P05-S014** — CONFIRMED. L1487-1494 (the literal `1.0` at L1488; `_INVARIANT_TOLERANCE` is used at L1500-1501, not
here); comment L1482-1486.

**P05-S015** — CORRECTED (one clause: what the event adds depends on its tier). The FACT parts hold: L1499-1502; L1506
(handle `fm.bucket_overflow`, L351); L1511-1517; the same condition triggers the per-bucket call, whose guard on that
availability raises (L2427-2454; `capital/invariant.py` L155-160, L232-233); comment L1504-1505. Wrong clause: "the
event adds a CRITICAL log line". The handler's CRITICAL "capital drift detected" is written only for the tiers from
LOG_ONLY up (`capital/drift_handler.py` L201-219). An overflow gap above 1.0 and under 250 is NOISE: a DEBUG line only
(L201-206), and it resets the shared counter to 0 (L190-191). From 250 to under 1,000 it is LOG_ONLY: CRITICAL and the
counter +1 (L178-179), and if the count reaches 3 (for example after two earlier LOG_ONLY check-7 events) the tier
becomes SOFT_ESCALATED, a soft kill before the fund manager's hard kill (L180-187, L247-254). From 1,000 to under 2,500
a soft kill and from 2,500 a hard kill from the handler, as the statement says. The zero-expected WARNING is written at
every tier (L166-175 come before the counter). Precision: the converse of "every overflow event comes with a captured
violation" does not hold: a violation raised by the global guards (two availabilities each above −1.0 summing below
−1.0) or by a negative reserved or used comes with no overflow event.

**P05-S016** — CONFIRMED. L1530-1537, L1539-1541; L2473-2516 (telemetry L2492; `hard_kill` in the `try` L2494-2503;
the callback in the `try` L2510-2516); comment L1474-1478; `main.py` L3858 (the only subscription to the event type,
text search); `core/events.py` L300-345 (synchronous handlers run in the caller's thread, L322-337);
`capital/drift_handler.py` L117-128. Note: the telemetry increment (L2492) is not inside a `try` ("each in its own
try" fits the kill and the callback); it cannot raise (`core/effect_telemetry.py` L84-87).

**P05-S017** — CONFIRMED. L1431, L1487; the SYNC row L1438-1446 (reason "broker sync: <old> -> <new>", no cause
field); `capital/drift_handler.py` L145; thresholds `config/system_config.yaml` L727-729. A01 AUDIT C22 (block,
section 6.3) as cited; A01-12's history stays OPEN and is not answered. Note: "counted once" assumes the shared counter
is not already at 2 from check-7 LOG_ONLY events, which would make a LOG_ONLY 09:15 event SOFT_ESCALATED (P05-S071).

**P05-S018** — CONFIRMED. No test of `broker_balance` in L1411-1541; `orders/order_reconciler.py` L117-118 (09:00,
15:45), L3849-3863 (G3 skips only when `actual == 0.0`, `expected` exceeds the tolerance and the time is outside the
window or the day is not a market day). Arithmetic re-traced (ΔT = 0): `new_total` = 0.0 + C, `old_total` = net_boot
+ C, delta = −10,000 → |delta| ≥ 2,500 → HARD; the intraday base becomes 0.70 × 0.0 = 0.0, so any intraday reserved
plus used above 1.0 puts intraday availability below −1.0 (overflow event and violation).

**P05-S019** — CONFIRMED. `main.py` L982-990 (the quotation at L984-985); `orders/order_reconciler.py` L3841-3848 (also
L112-116). Arithmetic: seed 0.0 (Σ = 0 pre-market), `old_total` 0.0, `new_total` 10,000 → delta +10,000 → HARD
(`capital/drift_handler.py` L133-134, L239-246); the sync then returns normally (buckets 7,000 and 3,000) and `main.py`
sends the INFO message (L1017-1032); `expected` 0.0 → the WARNING (L166-175). Decision record 11 L101-117 as cited
(HISTORICAL; ZERO escalating-source events in about 22 trading days).

**P05-S020** — CONFIRMED. `main.py` L1016 (the only non-test call; text search for `sync_from_broker(`), L973-1039,
L998-999, L1004-1007, L1008-1010, L1011-1012, L1013-1016, L1035-1036; L4113-4121 (unconditional), L3858, L3974. Note:
the 09:15 test runs when the thread starts (L997, L1004-1007), late in the boot (L4113), so a process that began before
09:15 but reaches L4113 after it skips the sync ("started after 09:15, skipping re-sync").

**P05-S021** — CONFIRMED. `main.py` L1014-1017, L1018-1021, L1022-1032. Arithmetic re-traced: carry 907.02 and an
unchanged net: `main.py` delta = net − (net + 907.02) = −907.02 (|−907.02| > 1.0, message sent), fund-manager delta 0.0
(no event); a rise of 2,600: fund-manager delta +2,600 (≥ 2,500, HARD), `main.py` 2,600 − 907.02 = +1,692.98. Note: the
message body formats with `:,.0f` and `:+,.0f` (L1028-1029), so it shows "Δ ₹-907" and "Δ ₹+1,693"; the INFO log line
carries the exact delta.

**P05-S022** — CONFIRMED. L1438-1449 with L2572-2574; L1539-1541; `main.py` L1013-1016, L1035-1036; no loop encloses
L1013-1036 (one-shot).

**P05-S023** — CONFIRMED. (a) L1433-1436; the replay never selects SYNC rows: Phase 2 filters `entry_type =
'RELEASE_USED'` (L1930) and the chain filters `reservation_id = ?` (L2018), which a SYNC row lacks (L1438-1446);
(b) L1457-1461, L1522-1527; (c) L23, L1430-1431, L1449.

**P05-S024** — CONFIRMED. P04-S027 (CORRECTED for schema lines only in the P04 CHECK); the only non-test `INSERT INTO
fm_ledger` is L2555 (text search over every non-test file; the other hits are legacy documents); no non-test UPDATE of
`fm_ledger` exists and the only DELETE is the retention script (A03 H-04, Z-01); `core/state_store.py` L505-543
(`BEGIN IMMEDIATE` L531, `COMMIT` L533, `ROLLBACK` L536, re-raise L541).

**P05-S025** — CONFIRMED. `core/schema.sql` L519; P04-S022; L466, L1437 (all nine writers stamp `now_ist().isoformat()`:
L466, L582, L657, L724, L837, L953, L1299, L1437, and L1699 with `ts_now = now_ist()` at L1695);
`core/time_authority.py` L58-59, L94-99; L356-358, L2566; `core/schema.sql` L541.

<!-- END OF BLOCK 1 (P05-S001 to P05-S025) -->

## 2. Statements P05-S026 to P05-S050

**P05-S026** — CONFIRMED. Each writer re-read: INIT L468-476 (no ID); RESERVE `signal_id` L591, `reservation_id` L592;
RELEASE L665, L666; buffer RELEASE L734 (no `signal_id`); TOP_UP L845, L846; COMMIT L961, L962; RELEASE_USED
`direction` L1311, `trade_id` L1316 (no `signal_id` or `reservation_id`); SYNC L1438-1446 and RESET_PNL L1702-1711 (no
ID). The chain conclusion follows; the store's route is `core/state_store.py` L2699-2711 (`trades.reservation_id`, then
the COMMIT rows of that ID).

**P05-S027** — CONFIRMED. L25-30, L2541-2546, `core/schema.sql` L509-512 (quotations faithful); the replay re-applies
only the first RESERVE and the COMMIT rows of each OPEN or PARTIAL trade's chain (L1789-1791, L2096-2146) and the
`pnl_delta` of the day's RELEASE_USED rows (L1864-1872, L1918-1936); the INTERPRETATION is sound.

**P05-S028** — CONFIRMED. No `_write_ledger` call in L1767-1893 or L1967-2146 (text search); the restore L2237-2307
writes none (P04-S028). Arithmetic: 10,000 + 907.02 = 10,907.02; the next SYNC row's `balance_before` is `old_total`
(L1443), which includes the carry.

**P05-S029** — CORRECTED (the reader list is incomplete; the rows given and the INTERPRETATION hold). Every listed row
was re-read: `core/state_store.py` L1252-1278, L1281-1298, L2612-2645 (`ORDER BY ts ASC, ledger_id ASC`, L2642; callers
`reports/daily_report.py` L125, `reports/daily_trade_review.py` L2417), L2647-2680, L2682-2722, L2724-2746 (callers
`scripts/healthcheck_server.py` L215, `scripts/system_manager.py` L156); `ops_dashboard/backend/readers/db_reader.py`
L372-375 (in `opening_capital`), L452-457 (in `current_total_capital`), L471-481 (in `last_capital_sync`);
`reports/daily_trade_review.py` L1042-1043, L1045-1046, L2169-2173, L2179; `scripts/preflight/checks/engine.py`
L119-122; `scripts/eod_broker_reconcile.py` L450. Missing non-test readers (text search for `fm_ledger` in non-test
Python files): `ops_dashboard/backend/readers/db_reader.py` L331-340 (`realized_loss_today`: the day's negative
RELEASE_USED `pnl_delta`), L416-419 (in `capital_usage`: the day's RELEASE_USED `pnl_delta` sum), L1105-1113
(`ledger_entries`: the day's rows newest first, with `balance_before` and `balance_after`) and L1117-1129
(`equity_curve_points`: cumulative RELEASE_USED `pnl_delta`); `reports/daily_trade_review.py` L1007 (`MAX(ts)` of the
day). None of these takes `balance_after` as a capital figure; `ledger_entries` displays the balance columns as written
(totals on INIT and SYNC rows, bucket availabilities on the others, the P&L figure on RESET_PNL; P04-S030), which the
INTERPRETATION's point about mixed meanings covers. Owner precision (from the P04 CHECK's note to P04-S030): the index
assigns `scripts/eod_broker_reconcile.py` to A12, so its "script owner" is A12.

**P05-S030** — CONFIRMED. L1931; L1772-1774, L1958-1961; `main.py` L2750-2752; `ops_dashboard/backend/readers/db_reader.py`
L355-358 (quoted faithfully). The INTERPRETATION is sound: a zero-microsecond stamp omits the fraction (a Python
language fact), its "+" (0x2B) sorts before "." (0x2E), and that stamp is also the earlier instant, so text order and
time order agree for one fixed offset.

**P05-S031** — CONFIRMED. L2572-2574; `core/logger.py` L316-338 (a non-`TradingSystemError` is logged at ERROR with an
empty context and the traceback); P04-S028; `main.py` L2761. Note: being outside any `try`, an INIT-row exception
leaves by the module handler (exit 2 for an `sqlite3` error, `main.py` L4291-4293).

**P05-S032** — CONFIRMED. `scripts/db_retention.py` L59, L69; A03 AUDIT H-04 ("no trigger or constraint enforces
either statement") and Z-01 (Owner: "A03 (retention); A09 (capital ledger meaning and replay)"); L2002, L2011-2022,
L2259-2266, L2230-2234; `core/state_store.py` L2705-2709, L1287-1297.

**P05-S033** — CONFIRMED. L1724-1766 (quotations faithful), L39-50 (the helper names at L41-42); (a) L1993-2002 with
`core/state_store.py` L1287-1297 (`ORDER BY ledger_id DESC LIMIT 1`); (b) L1866-1869 and the inline comment L1852-1858
("bucket avail += pnl, _total += pnl", L1855); (c) the replay calls `_apply_reserve` (L2105) and `_apply_commit`
(L2128) only; `_apply_release`'s only caller is L673.

**P05-S034** — CONFIRMED. L1767, L1768, L1770-1774, L1785-1787, L1788, L1789-1791, L1831-1850, L1864-1872, L1878-1883,
L1886-1893, L1896-1897, L1899-1908, L1909-1910, L1912-1916; `main.py` L2815 is the only non-test caller (P04-S113,
CONFIRMED).

**P05-S035** — CONFIRMED. `core/state_store.py` L1432-1466 (columns L1446-1458, `reservation_id` at L1456; `LEFT JOIN
orders o ON o.trade_id = t.trade_id AND o.leg = 'ENTRY'` L1460-1462; `ORDER BY t.symbol` L1464); the docstring's
column list L1436-1438 omits `reservation_id`; `core/schema.sql` L119, L128, L130; the orders table L315-367 (`order_id`
the primary key, L316) and its indexes L370-383; no UNIQUE constraint or index on (`trade_id`, `leg`) in `core/schema.sql`
or in any non-test Python file (text search).

**P05-S036** — CORRECTED (one fact; the UNKNOWN stands, with a second owner). The arithmetic was re-traced and holds:
two replays of RESERVE 5,250 and COMMIT 5,000 with excess 250 give availability −10,000 and used +10,000; a RESERVE-only
chain replayed twice adds 2R to reserved while `_apply_reserve` overwrites the one record without a test (L2175-2189).
`orders/order_placer.py` L4637-4706 builds one ENTRY spec (L4666-4677). Missing fact: a second non-test writer of ENTRY
rows exists, the reconciler's recovery `_backfill_entry_order_row` (`orders/order_reconciler.py` L4566-4598, called at
L4454 and L4504; A12's). It returns when an ENTRY row already exists, but its existence read sits in `except Exception:
pass` (L4575-4580), so a failed read is followed by the insert (L4583-4596; it can only succeed with an `order_id`
different from any existing row's, the column being the primary key). So whether one trade can hold two ENTRY rows is
A10's and A12's question: UNKNOWN / NOT ESTABLISHED.

**P05-S037** — CONFIRMED. L1986-1991; L1993-2002 (`if not rid`, so an empty string also falls back); L2003-2009;
L2011-2022; L2023-2030; L2033; L2035-2048; L2050-2063; L2065-2094; A01 AUDIT M-28 names L2066; `core/schema.sql` L119.

**P05-S038** — CONFIRMED. L2096-2146 at each line named (L2103-2104, L2105-2115, L2119-2125, L2126-2132, L2134-2144,
L2146); `_apply_commit` books into the record's bucket (L2206-2210), which is the RESERVE row's (L2107); the live
commit writes `projected_after = avail_before + excess` as `balance_after` (L951-952, L959-960). The INTERPRETATION is
sound.

**P05-S039** — CONFIRMED. Chain membership as at P05-S026; docstring L1976-1981; P04-S057, P04-S058 (the top-up comes
before the fill). Arithmetic re-traced for the two P04-S084 chains: (1) RESERVE (availability −5,250, reserved
+5,250), RELEASE (back to 0), restore (reserved +5,250), COMMIT (reserved −5,250, used +5,000, availability +250):
−5,000 and +5,000; replay of RESERVE and COMMIT with the RELEASE skipped: the same. (2) RESERVE and COMMIT (−5,000,
+5,000), restore and RELEASE (net 0): −5,000 and +5,000; replay: the same.

**P05-S040** — CONFIRMED. P04-S062 and the P04 CHECK's precisions (i), (iii) and (iv) as cited; L2134-2144;
L1888-1893 with `core/exceptions.py` L47-49; L1909-1910 run only on the success path. Note: `main.py` L2823 logs
`exc_info=True` without the exception's context, so on this route the anomaly list is not logged at all.

**P05-S041** — CONFIRMED (arithmetic re-traced). L2206; `orders/order_reconciler.py` L4016, L4024-4039, L4047-4053
(`expected=fm_margin`, `actual=ledger_sum`, `delta=fm_margin − ledger_sum`); `core/state_store.py` L1252-1278 (no
entry-type filter); `margin_delta` is `+additional_margin` on TOP_UP rows (L848), 0.0 on COMMIT rows (L967) and
`−res.margin` on RELEASE rows (L668); committed tolerance 50.0 (`config/system_config.yaml` L470). (i) Record 5,250
against 5,250 + 40 = 5,290: delta −40, |−40| ≤ 50, no event (L4038-4039). (ii) Top-up 300: delta −300, LOG_ONLY
(250 ≤ 300 < 1,000); with no NOISE, SOFT or HARD event from an escalating source in between, the third such event is
SOFT_ESCALATED and soft-kills. (iii) RESERVE +5,250 and RELEASE −5,250: sum 0.0, delta +5,250 ≥ 2,500, HARD at the
first check-7 run, which is already the synchronous startup reconcile (`main.py` L3880; check 7 at
`orders/order_reconciler.py` L1023-1030). Only replayed records (and restored ones, P04 CHECK O-04) can show these
deltas: a live topped-up record carries the topped-up margin (L857-869) and matches its chain. The UNKNOWN is right.

**P05-S042** — CONFIRMED. P05-S026; L2126-2132; `orders/order_reconciler.py` L2350-2387 (CHECK4's docstring:
`release_used(exit_qty=closed_qty)`; "The trade STAYS OPEN/PARTIAL"); L1396-1401 (committed margin × exit_qty /
committed_qty). Arithmetic: 10 × 100 / 5 = 200.00; 4/10 × 200.00 = 80.00; the replay puts 200.00 back; 6/10 × 200.00 =
120.00; 80.00 remains in intraday `used`.

**P05-S043** — CONFIRMED. L1831-1850; L397-398, L485-486; the readers L1430, L1611-1612, L2331-2335 (text search for
`_intraday_carry` and `_positional_carry`); no write in `release_used` (L1204-1374); comments L1793-1830 (L1797-1798,
L1811-1812, L1815-1817, L1822-1824) and L377-396 (L389). Arithmetic: 0.30 × 209.80 − 907.02 = 62.94 − 907.02 = −844.08.
Note: for a committed positional trade the carry is the committed margin A (reserved −R, used +A), for a RESERVE-only
chain the RESERVE amount R.

**P05-S044** — CONFIRMED (arithmetic re-traced). The replay of an intraday chain changes intraday availability by −A
(RESERVE −R, COMMIT +(R − A); L2105-2132); per-bucket trigger L2427-2429. Example: 0.70 × 4,000 = 2,800; 2,800 − 6,300
+ 300 = −3,200 < −1.0 → violation → hard kill (L1886-1887) → `CapitalStateInconsistent` → exit 3 (`main.py`
L2822-2825). Threshold: 0.70 (M − A) − A < −1.0 ⟺ A > (0.70 M + 1.0) / 1.70 = 7,001 / 1.70 = 4,118.24, 41.2 % of
M = 10,000. Other case: 7,000 − 6,000 = 1,000. HISTORICAL texts: L1815-1820; `orders/order_reconciler.py` L3709-3710,
L3744-3747. The UNKNOWN is right. Note: the example assumes that the broker blocks exactly the fund manager's margin A;
the G3 docstring itself records broker MIS margin as per instrument and marked to market (L3739-3741, residual (a)), so
the exact threshold is UNKNOWN as well.

**P05-S045** — CONFIRMED. L1864-1872 (L1867, L1869, L1871); `_bucket_add_avail` L2359-2363; the rows as at P05-S004.
Arithmetic: 0.70 × 9,700 + 300 = 7,090; 0.30 × 9,700 = 2,910; sum 10,000. Under M-C1's reading the pre-restart process
had seeded 9,700 (6,790 and 2,910) and the close added its margin and +300 to the intraday availability and +300 to
`_total` (L1324-1326): the same state. Docstring L1740-1744.

**P05-S046** — CONFIRMED. `main.py` L2750-2752, L2758-2761, L2768-2778 (no ledger write; a no-op in live mode), L2815;
P05-S024.

**P05-S047** — CONFIRMED. L1878-1893; L2473-2516; P04-S020 (no `on_critical_failure` argument); `main.py` L2822-2825,
L3847, L3858; A01 AUDIT C29 (a) ("a rehydrate invariant failure at L2815 calls `_handle_invariant_violation` ... and so
`hard_kill` ... before L3847, then exit 3"); L1909-1910; `main.py` L2818-2821.

**P05-S048** — CONFIRMED. P04-S089, P04-S090, P04-S092, P04-S121, P04-S123 as cited (all CONFIRMED in the P04 CHECK);
L1997-2030; `core/state_store.py` L2699-2711 (no `reservation_id` or no COMMIT row → `None` → the recompute with a
WARNING, L1402-1409).

**P05-S049** — CONFIRMED. No `try` in L1767-1877 (the only one is L1878); `main.py` L2814-2825 catches only
`CapitalStateInconsistent`; comment L2784-2786; L2206; L935-939; P04-S078. Note: the comment's exit code 2 is the
module handler for exceptions other than `TradingSystemError` (`main.py` L4291-4293), which covers `sqlite3` errors and
`KeyError`; a `TradingSystemError` raised in Phase 1 or 2 would exit 1 (L4288-4290).

**P05-S050** — CONFIRMED. L2214-2224 (docstring L2215-2217), L1995; L2259-2266; L2103-2104; the margin from the row's
`amount` (L2271; L2108); L2275; L2066-2085; `_commit_exists` L2226-2235, used only at L1105 (text search).

<!-- END OF BLOCK 2 (P05-S026 to P05-S050) -->

## 3. Statements P05-S051 to P05-S075

**P05-S051** — CONFIRMED. L2149-2151 (the quotation holds: L2153-2210 write no ledger row and call no invariant
check); L2177; L2193, L2206; L673 (the only caller of `_apply_release`); the replay's calls L2105-2115 and L2128-2132;
the P04 CHECK's correction of P04-S104 (b) as cited; no `_commit_claims` or MTM reference in L1767-2146 (text search).

**P05-S052** — CONFIRMED. `main.py` L2761, L2815, L3504, L3796-3797, L3816, L3858, L3880, L3974, L4113; L3795
(`retest_monitor.rehydrate()`); the BUILD 1 comment L3869-3879. A08 AUDIT RT-11 ("At the baseline wiring the evaluation
raises before any callback (RT-01), so no resumption runs on this route") and its A09 handoff row as cited.

**P05-S053** — CONFIRMED. `wc -l` gives 251; L45-47, L49; the only non-test importer is `capital/fund_manager.py` L85
(text search); L12-15, L17-20, L23-24, L25-33, L34, L35-36 (INV8 and INV9 hold).

**P05-S054** — CONFIRMED. L56-72, L75-89, L92-106; `compute_tradable_balance` has no non-test reference outside its
module (text search); none of the three rounds.

**P05-S055** — CONFIRMED. L113-123, L154-178, L185-189, L190-205 (twelve context fields, INV4).

**P05-S056** — CONFIRMED. L212-251 (the unused parameter at L216; L232-233; L234-251, `mutation_type=violation` at
L240).

**P05-S057** — CONFIRMED. L32-33, L227-230, L232; L2439, L2453, L2464 pass `_INVARIANT_TOLERANCE` (L157).

**P05-S058** — CONFIRMED. L2391-2471 (L2427-2440, L2441-2454, L2455-2465, L2466-2471); `core/exceptions.py` L92-98
(`StateError`, CRITICAL) and L101-116; `core/logger.py` L316-338.

**P05-S059** — CONFIRMED. The per-bucket trigger (L2427-2429, L2441-2443) and the INV6 guard (`value >= -tolerance`,
`capital/invariant.py` L232) test the same bound with the same tolerance (1.0), so one of that call's three partition
guards always raises before the equality (L185-189); comment L2421-2426; the global call L2455-2465. INTERPRETATION
(a) to (c) is sound; the P7a text is L79; P04-S087 as cited.

**P05-S060** — CONFIRMED. Arithmetic: −0.80 + (−0.80) = −1.60 < −1.0. Note: a `_total` below −1.0 always fails, but the
guard named is `NEGATIVE_CASH_FLOOR` only when the summed available, reserved and used each pass their guards, which
run first in that order (`capital/invariant.py` L155-178); otherwise an earlier guard's name appears.

**P05-S061** — CONFIRMED. Text search for `self._check_invariant(`: L616, L677, L760, L873, L978, L1162, L1331, L1523 and
L1879, with the mutation types and context IDs named; none in `initialize` (L445-495) or `reset_daily_pnl`
(L1687-1716).

**P05-S062** — CONFIRMED. P04-S026 and P04-S073 (both CONFIRMED in the P04 CHECK); L2473-2516 (L2492, the handle
`fm.invariant_violation` resolved at L350; L2493-2503; L2504-2508; L2509-2516); comment L2490-2491.

**P05-S063** — CONFIRMED. L2496; `str(exc)` is the message alone (`core/exceptions.py` L47-49: `super().__init__(message)`,
the context kept in `self.context`); `capital/invariant.py` L190-192, L237-238.

**P05-S064** — CONFIRMED. (a) L51-59, L2401-2408, L2466-2471; (b) `core/exceptions.py` L101-116 (L108; L110-114),
P04-S026, P05-S055; (c) L119-136 (docstring L120-135), L1888-1893; (d) L12-13, P04-S026.

**P05-S065** — CONFIRMED. `core/events.py` L64-74, L164-169 (docstring L166); A01 AUDIT M-11 (Owner: "A01 (the event
type)").

**P05-S066** — CONFIRMED. Text search for `CapitalDriftDetected(` in non-test files gives exactly the five constructions
(`capital/fund_manager.py` L1489, L1512; `orders/order_reconciler.py` L2568, L3914, L4048), besides the class at
`core/events.py` L165 and legacy documents. CHECK5 L2559-2573 (backoff `_should_alert_for_discrepancy`, L2560); G3
`expected = real_capital − held − daily_realized_pnl`, `actual = margins.net`, `delta = abs(actual − expected)`
(L3817-3819), throttle L3898-3900, publish L3914-3919; check 7 L4026-4053. Note (A12's sequencing, interface): G3 is
called without a `try` at L1019, before check 7 (L1023-1030), and its funds read catches only `BrokerTimeoutError` and
`BrokerAuthError` (L3790-3799); any other exception there ends the cycle at `reconcile_once`'s `except` (L652-654), so
that cycle runs no check 7: "every cycle" means every cycle that reaches L1023.

**P05-S067** — CONFIRMED. P05-S066; A01 AUDIT M-11 (four meanings, docstring covering two) as cited. Note: CHECK5 and G3
both publish `source_module="order_reconciler"` (L2569, L3915), so the handler cannot tell those two apart even by
source; among the three escalating sources it applies one rule.

**P05-S068** — CONFIRMED. `capital/drift_handler.py` L79-99 (L93-95, L99), L66-70, L72-76, L103-109 (no non-test caller;
text search); `main.py` L3853-3858.

**P05-S069** — CONFIRMED. L111-128, L132-139, L141-193 at each line named (L144, L145, L146, L147-162, L166-175,
L178-187, L188-189, L190-191, L193).

**P05-S070** — CONFIRMED. L195-260 at each line named; `capital/kill_switch.py` L563 (`soft_kill`), L690 (`hard_kill`).

**P05-S071** — CONFIRMED (arithmetic re-traced). L99; non-escalating sources return at L162, before the counter
(L177-191); decision record 11 L92-97; `core/config_loader.py` L1878-1881; L34-40. Three reservations each 300 off: three
LOG_ONLY events in one cycle, the third reaches 3 (≥ `consecutive_cycles_before_escalate`) → SOFT_ESCALATED →
`soft_kill`; one reservation: counts 1, 2, 3 at three successive cycles; 300 off and 100 off (100 > 50 is published,
NOISE) → the count alternates between 0 and 1 whatever the order; FM9 contributes at most 1. Notes: (i) the third LOG_ONLY
event of one reservation comes two poll intervals after the first (about 30 s after the first detection, plus cycle
time); "about 45 s" counts three 15-second cycles, as decision record 11 L93 does; (ii) the startup `reconcile_once()`
runs check 7 on the main thread (`main.py` L3880), so the unlocked counter is reached from three threads over a
process's life, the main thread only during the boot.

**P05-S072** — CONFIRMED. `capital/fund_manager.py` L1514; `capital/drift_handler.py` L166-175 (before the tier logic);
A01 AUDIT M-11 (the handed-off part). FM9's `expected` is `old_total` (L1491); check 7's is the record margin
(`orders/order_reconciler.py` L4050).

**P05-S073** — CONFIRMED. L15-24 (L17; CHECK2 ORPHAN_ADOPTION at L18-19), L66-70, L37-40, L25-28;
`core/config_loader.py` L1870-1872; `main.py` L3849-3852; decision record 11 L181-182; the five publishers
(P05-S066) include no CHECK2 publisher. A01 AUDIT IC-52 as cited.

**P05-S074** — CONFIRMED. Per source as stated (P05-S066, P05-S069 to P05-S071, P05-S015 as corrected here); decision
record 11 L87-90 and L119-130 quoted faithfully (HISTORICAL).

**P05-S075** — CONFIRMED. `core/config_loader.py` L1865-1918 (L1883, L1884-1887, L1889-1895, L1897-1904, L1906-1918),
L2021; `config/system_config.yaml` L726-730; `main.py` L3853-3857; decision record 11 L3, L21-25.

<!-- END OF BLOCK 3 (P05-S051 to P05-S075) -->

## 4. Statements P05-S076 to P05-S092

**P05-S076** — CONFIRMED. `main.py` L3853-3858; L2815; L3880; L3961 (`order_reconciler.start()`); L4113; the five
publishers run only inside `sync_from_broker` (the 09:15 thread) and the reconciler's cycle (P05-S066); A01 AUDIT C29
(a), (d) and (e) as cited ("no other event type can be published before its subscriptions").

**P05-S077** — CONFIRMED. `core/events.py` L64-74, L164-169; none of the five constructions passes `payload` (re-read);
`orders/order_reconciler.py` L4041-4045, L4060-4075; `capital/drift_handler.py` L233-237.

**P05-S078** — CONFIRMED. P05-S024; `core/state_store.py` L564-586; L1927-1936, L2012-2022, L2230-2234, L2259-2266;
L1281-1298; L1896-1897; L1252-1278; `orders/order_reconciler.py` L4027-4034. Notes: (i) `fetch_one` and `fetch_all`
have a `try`/`finally` that closes the cursor and no `except` ("no try" reads as "no exception handling"); (ii) the
INSERT's `transaction()` sits inside `_write_ledger`'s `try`, which logs and re-raises (L2551-2574), so the conclusion
(a database error reaches the caller) holds; (iii) "for rehydrate's log line only" holds for this part's code, the
lifecycle also calling `get_daily_realized_net_pnl` (L1346, L1598-1599; P04's); a failure at L1897 would fail the boot
by the generic route after a successful replay.

**P05-S079** — CONFIRMED. `core/schema.sql` L518-542, L521-524, L541, L544-554; the chain filter L2018; Phase 2's filters
L1930-1932; A03 AUDIT Q-19 as cited.

**P05-S080** — CONFIRMED. Every cell re-read: `config/system_config.yaml` L727-730, L469-470, L197-198;
`core/config_loader.py` L1884-1887, L1889-1895, L1897-1904, L1906-1918, L1008, L1009, L1068-1073; `main.py`
L3853-3857, L3123, L3132; `orders/order_reconciler.py` L4024; L478, L481, L2334-2335; P04-S116 (its correction in the P04
CHECK concerns another key's line only). Note: check 7 uses `capital_drift_tolerance` alone; `capital_drift_tolerance_pct`
(0.10, `config/system_config.yaml` L471) and `human_order_margin_tolerance` widen only G3's tolerance
(`orders/order_reconciler.py` L3871-3880), A12's.

**P05-S081** — CONFIRMED. L157, L1500-1501, L1488; `capital/invariant.py` L185-186, L49; `capital/drift_handler.py`
L166, L66-70; `main.py` L994, L1010, L1022; `orders/order_reconciler.py` L117-118; `docs/pending_skipped_items.txt` L35,
L42 (P04-S118).

**P05-S082** — CONFIRMED. The INTERPRETATION follows from P05-S080 and P05-S081; A01 AUDIT IC-49 as cited and not
reopened.

**P05-S083** — CONFIRMED. Each row was checked against the record: A01 AUDIT C22 (block Owner field: "A09 (the ladder
and the sync semantics; the seed-against-re-sync adjustment difference in STUDY C22 is A09's)"); C27 (block Owner: "A13
(the callbacks) and A09 (the lock), handed off"; section 8 row: "the fund manager's lock scope against the C.1 rule
(A09)"); C29 (Owner: "A09 (drift handler)"); B-22 (section 8 row: "the seed arithmetic and the re-sync (C22)"); M-11
(block and section 8 row); A03 AUDIT D-14 (Owner: "A09 (the lock scope of the breach callback)"); Q-19 (Owner: "A03;
A09, A15 (meaning)", the draft quoting its A09 part); Z-01 (Owner); the P-28 row ("the question is A09's"); H-04
(Owner: "A09 (`fm_ledger` replay)"); A04 AUDIT RD-06 (Owner: "A01, A09 and A12 for the consumers' decisions"); A08 AUDIT
RT-11 and the A09 handoff row (quoted word for word). All twelve items of the brief are present. Open Issues Register:
A01-12 (C22), A03-16 (H-04), A03-44 (D-14), A03-47 (Z-01) and A04-20 (RD-05, RD-06) as named; no status, owner,
classification or treatment is changed and no question is asked or answered.

**P05-S084** — CONFIRMED. `orders/eod_squareoff.py` L499-510; A03 AUDIT D-14 (FACT: the guard never runs; INTERPRETATION:
up to the 30-second busy timeout; "on the daily-loss route, keeps the fund manager's lock for that time"); P04 CHECK
O-02; P04-S134.

**P05-S085** — CONFIRMED. P05-S016, P05-S047, P05-S058; P04-S026, P04-S074; P04-S096 as corrected, P04-S126, P04 CHECK
O-01 and O-02; A01 AUDIT C27 ("the daily-loss callback runs inside the fund manager's lock and performs `eod.fire_now`
(broker calls) and `soft_kill` there").

**P05-S086** — CONFIRMED. `main.py` L2761; P04-S031; P05-S025; A03 AUDIT Q-19 ("improbable").

**P05-S087**, **P05-S088**, **P05-S089**, **P05-S090**, **P05-S091**, **P05-S092** — CONFIRMED (six statements;
UNKNOWN / NOT ESTABLISHED correctly labelled; no runtime record was examined). The keys and texts they name exist:
`capital_state_inconsistent` (`main.py` L2823); `BL-3 CAPITAL_ACCOUNTING_DRIFT` (`orders/order_reconciler.py` L4042);
`triggered_by="drift_handler"` (`capital/drift_handler.py` L245, L253); the telemetry comments L1504-1505 and
L2490-2491. P05-S088 keeps both legacy readings open and prefers neither. Note to P05-S089: the zero-read cases now
include the mid-day restart with realized P&L (P05-S006 as corrected).

Points for the AUDIT (draft section 9.2; pointers, not statements): every statement reference resolves. Six points
should carry this check's results when assembled: point 1 (P05-S008: the FM9 delta is net_0915 − net_boot minus any
change to `_total` between the reads); point 2 (P05-S006: a zero read at a mid-day restart with realized P&L fails the
boot; P05-S002: any seed below −1.0 fails; omission O-01: malformed funds data raises instead of defaulting); point 9
(P05-S036: a second ENTRY-row writer, A12's); point 10 (omission O-02: trades in EXITING at a restart are not replayed
and their later close deducts margin that `used` does not hold); point 11 (P05-S029: the reader list completed); point
14 (P05-S015: the handler's CRITICAL line only from LOG_ONLY; a NOISE overflow event resets the shared counter; global
violations come without an overflow event).

<!-- END OF BLOCK 4 (P05-S076 to P05-S092) -->

## 5. The caller's focus items

| Item | Result |
|---|---|
| P05-S008 (seed and 09:15 sync leave the same total) | Re-traced: `_total` = net_boot + C after every completed live boot (Σ cancels) and net_0915 + C after the sync; agreement in `_total`, difference per bucket: CONFIRMED. One clause CORRECTED: the delta is net_0915 − net_boot **minus** the intervening change to `_total`. |
| P05-S009 and P05-S088 (broker net and today's realized P&L) | Both legacy texts verified at L1944-1949 and `orders/order_reconciler.py` L3709-3711, L3720; neither names the other; the arithmetic (restart moves `_total` by Σ under G3's reading, not under M-C1's) holds; UNKNOWN kept, no preference: CONFIRMED. |
| P05-S021 (`main.py`'s 09:15 message delta) | Re-traced: differs from the fund manager's delta by the carry (−907.02 against 0.0; +1,692.98 against +2,600): CONFIRMED; note on the message's rounding to the rupee. |
| P05-S041 (replayed record against the chain sum, check 7) | Re-traced with the `margin_delta` of each entry type (TOP_UP +, COMMIT 0.0, RELEASE −): −40 inside the 50.0 tolerance; −300 LOG_ONLY, the third event soft-kills; +5,250 HARD at the first run, which is the startup reconcile: CONFIRMED. |
| P05-S044 (intraday carry forced to zero at a mid-day restart) | Re-traced: −3,200 → violation → exit 3; threshold A > 4,118.24 (41.2 % of 10,000); 1,000 when net does not exclude the margin: CONFIRMED; the exact threshold also depends on the broker's own MIS margin (G3 residual (a)). |
| P05-S059 to P05-S063 (tolerances; per-bucket equality) | Fund manager 1.0 against the module's 0.01 default; the per-bucket call is reached only through a partition below −1.0 and its guards (same bound, same tolerance) always raise before the equality, so that equality is unreachable; the global guards sum the buckets; the kill reason carries the message only: all CONFIRMED (one note on the cash-floor label). |
| P05-S071, P05-S072 (drift escalation counter) | Counts LOG_ONLY events, shared by three sources, reset by any escalating NOISE, SOFT or HARD event, not reset after an escalation, no lock; the arithmetic holds; the zero-expected WARNING fires on every overflow event: CONFIRMED (notes: timing of "about 45 s"; the main thread at boot). |
| A01-12 | Recorded as facts only; history OPEN; not asked or answered (P05-S017, P05-S019, P05-S083, conventions). |
| A04-20 | Unchanged: code only, history OPEN (P05-S005, P05-S006, P05-S083). |
| Execution of legacy code | None relied on (section 0). |

## 6. Omissions within BRIEF_P05's scope

**O-01** — FACT, INTERPRETATION (brief item 4: malformed funds data; adds to P05-S005, P05-S006, P05-S018). The adapter
defaults only absent data: data that is present but malformed raises. `float(equity.get("net", 0.0))` raises
`TypeError` for `None` and `ValueError` for a non-numeric string (`broker/zerodha_adapter.py` L1520), and `.get("cash",
...)` or `.get("debits", ...)` on an `available` or `utilised` value that is not a dictionary raises `AttributeError`
(L1521-1522; A04 RD-06 records the `None` case as RD-04). These lines are outside the translating `try` (L1510-1513), so
the exception is a plain Python error. As the code treats it: at the seed, `compute_live_seed` (`main.py` L2074-2078) and
its call (L2758-2760) have no `try`, so the boot ends before `initialize`, with no INIT row, by the module handler
(CRITICAL `unexpected_error`, exit 2; `main.py` L4291-4293); at 09:15 the thread logs ERROR and ends with no sync and
no retry (L1013-1016, L1035-1036); in the reconciler, G3's read catches only `BrokerTimeoutError` and `BrokerAuthError`
(`orders/order_reconciler.py` L3790-3799) and G3 is called without a `try` (L1019), so the cycle ends before check 7
(L652-654; A12's). So the code yields three outcomes: a valid zero (0.0), an absent field or a non-dictionary response
(0.0, indistinguishable from the valid zero), and a present but malformed value (an exception). Whether any occurred:
UNKNOWN / NOT ESTABLISHED (A04 RD-06; A04-20's history stays OPEN and is not asked).

**O-02** — FACT, INTERPRETATION (rehydration: trades in EXITING; adds to P05-S027 and P05-S048). `get_all_open_trades`
selects OPEN and PARTIAL only (`core/state_store.py` L1463), so a trade in EXITING at the restart is not replayed:
after the restart its committed margin is in neither `used` nor, for a positional trade, the carry and `_total`.
EXITING is written by the kill switch's flatten while a MARKET exit is in flight (`core/schema.sql` L152-157;
`capital/kill_switch.py` L1521-1543, from OPEN, PARTIAL or PENDING_FILL, L93), by the recovery path
(`core/state_store.py` L1583 onwards, `mark_recovery_trade_exiting`) and by the placer (`orders/order_placer.py` L3824);
A13's, A12's and A10's. The reconciler resolves a trade EXITING longer than `stuck_exiting_timeout_minutes` (committed 30,
`config/system_config.yaml` L474; `orders/order_reconciler.py` L1500-1550): flat at the broker → CHECK1
(`_check1_manual_close`, `release_used` at L1366), which deducts the committed margin from a `used` that does not hold
it after a restart (P05-S048's mechanism: below −1.0 the per-bucket guard and a hard kill, or a silent take from other
trades' margin in the bucket); still held → EXITING → OPEN with "Capital is left as-is: a live position legitimately
holds its margin" (L1553-1559), which after a restart holds none, so its later close takes the same route.
HISTORICAL: the docstrings name a 19-Jun incident of a process death mid-exit (`orders/order_reconciler.py` L1506-1508;
`core/state_store.py` L1476-1479; runtime claims, not examined). Whether a restart with an EXITING trade occurred:
UNKNOWN / NOT ESTABLISHED. The routes are A12's (resolution) and A13's (the status write); the capital effect is A09's.

**O-03** — FACT (pointer, A13's; adds to P05-S047 and P05-S090). The hard kill that a failed replay calls is persisted
(`capital/kill_switch.py` L727, `_persist_state(KillState.HARD_KILL, ...)`), and the boot clears only kills of a
previous calendar day (`clear_stale_state`, L315-323; called at `main.py` L2260). So a boot that ends with
`CapitalStateInconsistent` leaves a HARD_KILL in place for the rest of that day; what a later same-day boot does with
it is A13's. HISTORICAL: decision record 11 L80-83 ("Same-day kills deliberately persist within the day").

<!-- END OF SECTION 6 -->

## 7. Totals

| Verdict | Count | Statements |
|---|---|---|
| CONFIRMED | 86 | all others (several with notes) |
| CORRECTED | 6 | interpretation: P05-S002 (any seed below −1.0 fails; assumptions), P05-S006 (a zero read at a mid-day restart with realized P&L fails the boot); one clause: P05-S008 (sign of the intervening change), P05-S015 (the handler's CRITICAL line only from LOG_ONLY; NOISE resets the counter); completeness: P05-S029 (five readers missing), P05-S036 (a second ENTRY-row writer, A12's) |
| NOT SUPPORTED | 0 | — |
| Total | 92 | P05-S001 to P05-S092, no gaps or duplicates |

Omissions: 3 (O-01 to O-03). Statements relying on executing legacy code: none. A01-12: facts only, history OPEN.
A04-20: unchanged. Points for the AUDIT: references resolve; six points to carry this check's results (section 4).

Finished: see the progress log.

<!-- CHECK-END -->
