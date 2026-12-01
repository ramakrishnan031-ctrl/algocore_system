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
