# A09 evidence: the fund manager's ledger, rehydration, invariant, drift and broker sync (part P05)

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: assembled from part P05 of the A09 fieldwork (D-44, working method). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs. 86 statements are carried as written; 6 are carried with the check's correction applied, each marked "(corrected at check)" (P05-S002, S006, S008, S015, S029, S036); the check's 3 omissions are added as P05-S093 to P05-S095, each marked "(added at check)" with the check's omission number (section 10); no statement was dropped (the check found none NOT SUPPORTED). Cross-references to the P04 check's omissions are written as the statements added for them in the P04 evidence file (P04-S137 to P04-S143). Pointers to P05-S002, P05-S093 and P05-S094 are entered in the section 9.2 table (points 2 and 10), as the check asked. In P05-S041 the opening label "O-04, replay side" is reworded to name P04-S140 (wording only). The helpers' header table and draft status are not carried. Assembled by a read-only assembly helper on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:43 (IST): the references to the P04 check's notes and precisions in P05-S012, P05-S024, P05-S040, P05-S041, P05-S051 and P05-S056 are written as the statements and lines that hold their content; the section 0 note on the context parts and the section 10 preface name the parts' evidence files instead of the check files; six facts that the part's check noted on confirmed statements, found in no evidence statement, are added as P05-S096 to P05-S101, each marked "(added at check)". The file holds 101 statements.
**Purpose and scope:** Part P05 of the A09 STUDY fieldwork, in `capital/fund_manager.py`, `capital/invariant.py` and `capital/drift_handler.py` (D-44 P5): `initialize` and the start-up seed (the seed's computation in `main.py` at the interface only); `sync_from_broker` and its 09:15 caller (interface); the ledger writes (`_write_ledger`: entry types, fields, ordering, failure handling) and the ledger's readers (interface); rehydration and replay (`rehydrate_from_open_trades` and its helpers, the carry, the intraday bucket, the recovery helpers and the boot order); the capital invariant in full, `_check_invariant` and the violation route; the drift handler in full and the `CapitalDriftDetected` event; the A03 storage contract used (interface only); the configuration keys read; the A09 side of the inherited items (A01-12 recorded as facts only, its history OPEN; A04-20 unchanged); the UNKNOWNs; and the points the AUDIT may examine. It classifies nothing and contains no design for the new system.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), read on 01-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Worked numbers are arithmetic from the code's formulas: INTERPRETATION, never runtime evidence. Project records: the algocore_system repository, branch `main`, commit `a4a2c12`, read only (the Decision Register, D-44; the Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID).
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`); the Decision Register, D-21, D-25 and D-44; the Master System Investigation Index, entry A09 and Appendix A; the Topic Completion Register, entry A09; Documents 04, 06, 07 and 08; the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the Open Issues Register (A01-12, A03-16, A03-44, A03-47, A04-20); the other A09 evidence files (listed in the STUDY, section 17.2).

## 0. Conventions

- Labels: FACT; INTERPRETATION; UNKNOWN / NOT ESTABLISHED; HISTORICAL (what a legacy comment, docstring or record
  says; its truth is not assumed); OPEN QUESTION. No finding is classified in this part (no ISSUE, MATCH or KNOWN
  DEFECT); section 9 lists points for the AUDIT.
- Evidence: repository-relative path and line numbers at the baseline (Lx or Lx-Ly). Lines without a path are in
  `capital/fund_manager.py`. "grep" means `git grep -n` over non-test files with the mandatory exclusions of the
  common brief (tests excluded unless stated).
- "Arithmetic" means plain numbers worked by hand outside the legacy clone (no legacy code imported, no file kept).
  It is INTERPRETATION, never runtime evidence.
- Values: committed value (the text of a configuration file at the baseline); code default (a constructor, loader or
  schema default); code-effective value (what the code would use with the committed files and the `main.py` wiring);
  production-effective value: UNKNOWN / NOT ESTABLISHED throughout this part (no production configuration, log or
  database was examined).
- Units: money in rupees (float); quantities in shares; percentages as fractions. "Seed" = the value passed to
  `initialize`; "carry" = the fund manager's `_intraday_carry` and `_positional_carry` fields; "Σ" = the sum of the
  day's RELEASE_USED `pnl_delta` rows selected by `_today_release_used_pnl_rows`.
- Owners (index): A01 `main.py`, `core/events.py`, `core/exceptions.py`; A02 `config/`, `core/config_loader.py`; A03
  `core/schema.sql`, `core/state_store.py`, retention scripts; A04 `broker/`; A10 `orders/order_placer.py`; A12
  `orders/order_reconciler.py`, `orders/eod_squareoff.py`; A13 `capital/kill_switch.py`; A15 `ops_dashboard/`,
  `reports/`. Within A09: part P04 the lifecycle methods; this part the rest of `capital/fund_manager.py`,
  `capital/invariant.py` and `capital/drift_handler.py`.
- Boundaries kept (D-44): call sites are listed as interface only; earlier topics' IDs, owners, classifications,
  treatments and statuses are unchanged; A01-12's history stays OPEN and is neither asked nor answered here; A04-20's
  history stays OPEN. No V2 design, no recommendation.
- Parts used for context: P01 to P04 as checked (their evidence files `A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md`, `A09_POSITION_SIZER_2026-12-01.md`, `A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md` and `A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md`). Cross-references name their statement IDs; an omission recorded by the P04 checker is named by the statement added
  for it in the P04 evidence file (P04-S137 to P04-S143, "added at the P04 check").

## 1. `initialize` and the start-up seed (interface)

- **P05-S001** | FACT, INTERPRETATION | FACT: `initialize(broker_balance)` (L445-495) is recorded at P04-S031 (H-4
  guard, INIT row before the in-memory change, both carries zeroed, no validation, no invariant call). Its INIT row
  carries `amount = broker_balance`, `bucket = "both"`, `balance_before = 0.0`, `balance_after = broker_balance`,
  reason `initialize with broker_balance=<b>` (the float's default text), no signal or reservation ID, and
  `margin_delta` and `pnl_delta` 0.0 (L466-476). INTERPRETATION: the row records the seed. The in-memory `_total`
  equals the seed only until `rehydrate_from_open_trades` adds the positional carry and today's realized P&L, which
  it does without writing any row (P05-S028, P05-S043, P05-S045), so after every boot with a carry or a realized
  P&L the INIT row's `balance_after` is not the total the process trades on. Evidence: the lines named; L1767-1893 contain no
  `_write_ledger` call.
- **P05-S002** | FACT, INTERPRETATION | (corrected at check) FACT: `initialize` accepts any number: zero, negative or
  non-finite (no test of the value in L456-488). At boot in live mode `rehydrate_from_open_trades` always follows
  (`main.py` L2815) and always ends with one invariant check (L1878-1883); in paper mode (a paper-only branch, named
  here only) `check_paper_capital_consistency` runs between the two calls and returns 3 on a divergence before the
  replay (`main.py` L2768-2778; `utils/startup_checks.py` L966-1014, a no-op in live mode at L989-990).
  INTERPRETATION (arithmetic; no open trade and no RELEASE_USED row of the day): a seed of 0.0 passes that check
  (every partition 0.0) and every later `reserve` fails as insufficient capital (P04-S036 step 8) without any kill. A
  negative seed makes both availabilities negative (0.70 and 0.30 of it), and the boot fails for any seed below −1.0:
  a seed between about −1.43 and −1.0 (for example −1.20: intraday −0.84, positional −0.36, both above the per-bucket
  trigger of L2427-2443) fails the global guard on `margin_available`, because the global call sums the partitions
  (L2455-2465; sum −1.20 < −1.0; `capital/invariant.py` L155-160, L232-233); below about −1.43 (1.0 / 0.70 = 1.4286)
  the per-bucket guard is the first to raise. Either way the result is a hard kill after the lock (L1886-1887), then
  `CapitalStateInconsistent` and exit 3 (`main.py` L2822-2825; P05-S047, P05-S058). With RELEASE_USED rows of the day,
  Phase 2 adds each row's P&L to its own bucket (L1864-1872), so the end-of-replay figures are then not 0.70 and 0.30
  of the seed, and a seed of 0.0 passes only when no bucket's P&L for the day is below −1.0 (P05-S006). A non-finite
  seed reaches `_write_ledger` unchanged; how SQLite stores it in the `REAL NOT NULL` `balance_after` column is A03's
  and not examined here. Evidence: L456-488, L1864-1893, L2427-2465; `main.py` L2761, L2768-2778, L2815-2825.
- **P05-S003** | FACT | Call site (A01's wiring; A01 B-22 is a MATCH as wiring): `main.py` derives
  `_start_of_today_iso` once, as today's IST midnight (L2749-2752); paper mode seeds with
  `selected_account.paper_capital` (L2755-2756); live mode with `compute_live_seed(broker_adapter, fund_manager,
  _start_of_today_iso)` (L2757-2760); then `fund_manager.initialize(_startup_capital)` with no local `try` (L2761).
  The same floor is passed to `rehydrate_from_open_trades` (L2815-2817). `compute_live_seed` (L2074-2078) returns
  `broker_adapter.get_margins().net - fund_manager.today_realized_pnl_carryover(start_of_today_iso)`, with no
  exception handling. Evidence: the lines named; A01 AUDIT B-22 and S-27.
- **P05-S004** | FACT, HISTORICAL | FACT: `today_realized_pnl_carryover(start_of_today_iso=None)` (L1938-1965)
  returns the sum of `float(pnl_delta)` over `_today_release_used_pnl_rows(floor)` (L1962-1965): the RELEASE_USED rows
  with `ts >= floor` and `pnl_delta != 0`, in `ledger_id` order (L1918-1936); a `None` floor becomes today's IST
  midnight (L1958-1961). It takes no lock and does not test initialization (P04-S022); at boot it runs before
  `initialize` (`main.py` L2758-2761). HISTORICAL: its docstring (M-C1, 2026-07-07): "on a LIVE mid-day warm restart
  the broker's net margin ALREADY reflects today's realized PnL, but rehydrate Phase 2 re-adds that same PnL per
  bucket → the live capital seed double-counts it. main.py subtracts this carryover from the LIVE seed (seed =
  broker.net - Sigma) so seed + Phase 2 == broker.net by construction ... Cold boot (no closed trades) -> Sigma = 0
  ... safe to call BEFORE initialize() at startup. PAPER does NOT call this" (L1944-1956); `main.py` repeats it
  (L2055-2073). Evidence: the lines named.
- **P05-S005** | FACT | The broker read behind the live seed (A04's adapter; A04 RD-06 at the interface):
  `ZerodhaAdapter.get_margins()` (`broker/zerodha_adapter.py` L1485-1531) returns the frozen `MarginInfo(net,
  available, used, ts)` (L200-205). In paper mode it returns the paper capital (L1493-1506). In live mode it calls
  `kite.margins(segment="equity")` and raises a translated error if the call fails (L1510-1513); otherwise `equity =
  raw if isinstance(raw, dict) else {}` and `net = float(equity.get("net", 0.0))` (L1518-1520). A valid zero, a
  response that is not a dictionary and a dictionary without `net` all give `net == 0.0`, with no marker; only the
  INFO line `get_margins call_end` records the value (L1526-1530). Evidence: the lines named; A04 AUDIT RD-06.
- **P05-S006** | INTERPRETATION | (corrected at check) At the seed the fund manager cannot tell a zero the broker
  reported from a zero the adapter defaulted: `compute_live_seed` passes either on, minus Σ, and `initialize` accepts
  it (P05-S002). When Σ = 0 (no RELEASE_USED P&L earlier that day: the normal pre-market or first boot of a day), with
  no open trade the result is a zero-capital session in which every reservation fails, with no kill; with open trades
  the outcome depends on the bucket: positional trades are offset by the carry and pass the end-of-replay check,
  intraday trades put the intraday availability below zero and stop the boot (P05-S044). At a mid-day restart with a
  zero read, the seed is −Σ and Phase 2 adds each row's P&L to its own bucket (L1864-1872): with no open trade and no
  carry, the intraday availability ends at 0.30 Σ_intraday − 0.70 Σ_positional and the positional availability at the
  same figure with the opposite sign (`_total` = 0.0), so the boot stops at Phase 3 (per-bucket guard; hard kill,
  `CapitalStateInconsistent`, exit 3) whenever that figure exceeds 1.0 rupee in size. Arithmetic: Σ = +300, all
  intraday: seed −300; intraday −210 + 300 = +90; positional −90: violation. Σ = −300, all intraday: seed +300;
  intraday 210 − 300 = −90: violation. So a zero read gives a zero-capital session only when Σ is zero (or split about
  70/30 between the buckets) and no intraday trade is open; otherwise the boot fails. An exception from the broker
  call is not caught at the call site (A01 S-27: "the live seed is a broker call outside any try"), so it leaves
  `_main_locked` by A01's generic route. Whether any such boot occurred: UNKNOWN / NOT ESTABLISHED (P05-S089).
  A04-20's history stays OPEN; this statement records code only. Evidence: P05-S002 to P05-S005; `main.py`
  L2074-2078, L2761; L1864-1872.
- **P05-S007** | FACT, INTERPRETATION | FACT: the boot's "System Active" INFO message prints `Capital: ₹<seed>`
  (`main.py` L4191-4200) and the welcome banner receives the same value (L4209). INTERPRETATION: on a day with a
  positional carry, or after a mid-day restart with a realized P&L, that figure differs from the fund manager's total
  after rehydrate (P05-S008); the message is A01's. Evidence: the lines named.
- **P05-S008** | FACT, INTERPRETATION | (corrected at check) FACT (formulas): the boot gives `_total` = (net_boot − Σ)
  + C + Σ, where C is the positional carry that rehydrate adds (L1832-1837) and Σ the P&L that Phase 2 adds back row
  by row (L1864-1872), so `_total` = net_boot + C after every live boot, whatever Σ is; the 09:15
  `sync_from_broker(net_0915)` sets `_total` = net_0915 + C (L1430-1431; the intraday carry is always 0.0, L1831).
  INTERPRETATION: the seed's Σ adjustment cancels in `_total`, so both routes leave `_total` equal to broker net plus
  the positional carry. The FM9 delta at 09:15 is (net_0915 + C) − (net_boot + C + ΔT) = net_0915 − net_boot − ΔT,
  where ΔT is the change made to `_total` between the two reads (in practice the net P&L that `release_used` adds,
  L1326; none expected before the market opens): a P&L booked by the fund manager between the reads lowers the delta
  by that amount. The two adjustments that A01 C22 hands to A09 therefore agree in `_total`; they differ per bucket,
  because Phase 2 credits each row's P&L to that row's bucket (L1869) while the seed's subtraction is split 70/30
  (L478, L481), and because the sync re-splits availability from `_bucket_base` (L1454-1467, L2331-2335; P05-S013).
  The sync runs only after a start before 09:15 (P05-S020), when Σ is normally 0. Evidence: the lines named; A01
  STUDY C22.
- **P05-S009** | HISTORICAL, INTERPRETATION, UNKNOWN / NOT ESTABLISHED | HISTORICAL: two legacy texts say opposite
  things about the same broker field. M-C1 (P05-S004, 07-Jul-2026): broker net on a mid-day restart "ALREADY reflects
  today's realized PnL". The reconciler's G3 docstring ("WHY CHECK 1 CHANGED (20-Aug-2026, measured live)",
  `orders/order_reconciler.py` L3702-3721): "`margins.net` is broker CASH, which DOES fall by the margin the broker
  blocks, and does NOT include today's realised PnL (equity settles T+1)", with the identity "margins.net ==
  snapshot.total - held - daily_realized_pnl". Neither text names or replaces the other. INTERPRETATION (arithmetic;
  no open position and no carry at the restart; morning cash 10,000; realized net P&L Σ = −300 before the restart):
  the process had `_total` = 9,700. If G3's text holds (net stays 10,000), the restart seeds 10,000 − (−300) =
  10,300 and Phase 2 adds −300: `_total` = 10,000, so the restart raises the total by the day's loss (on a profit day
  it lowers it by the profit); if M-C1's text holds (net 9,700), the seed is 10,000 and `_total` returns to 9,700
  exactly. The sizer reads `total` (P02-S114) and the post-trade loss limit is taken on `_total` (P04-S094). Which
  text describes the broker: UNKNOWN / NOT ESTABLISHED (A04 RD-06 records the broker's field definitions as not
  established). Evidence: the lines named.

## 2. `sync_from_broker` (L1411-1541) and its 09:15 caller

### 2.1 Contract, steps and formulas

- **P05-S010** | FACT, HISTORICAL | FACT: `sync_from_broker(broker_balance)` returns `None` (L1411). HISTORICAL: its
  docstring: "Update total capital from broker truth (FM9). Available = total - reserved - used (per bucket). NEVER
  subtracts used from broker_balance (audit double-deduction fix). Args: broker_balance: net equity from broker
  (already the total; NOT net of positions)" (L1412-1419); FM9 in the module docstring: "sync_from_broker(balance):
  sets total, recomputes available. NEVER subtracts used from broker balance" (L23-24). The FIX 1 comment in the body
  says the opposite of "NOT net of positions": "`broker_balance` is CASH. Any position carried into this session had
  its margin taken out of that cash by the broker already, so the account is cash + carry" (L1424-1429). Evidence:
  the lines named.
- **P05-S011** | FACT | The steps, in order, under the lock (L1420) up to the invariant check: (1)
  `_assert_initialized` (L1421); (2) `old_total = self._total` (L1422); (3) `carry_total = intraday_carry +
  positional_carry`, `new_total = broker_balance + carry_total` (L1430-1431); (4) the SYNC row (L1437-1446;
  P05-S012); (5) `_total = new_total` (L1449); (6) each bucket's availability recomputed as `_bucket_base(bucket) −
  reserved − used` (L1454-1467); (7) INFO `fund_manager.sync_from_broker` with the old and new totals, the cash and
  the carry (L1468-1472); (8) the FM9 event collected when `abs(new_total − old_total) > 1.0` (L1487-1494;
  P05-S014); (9) the bucket-overflow event collected when either availability is below −1.0 (L1499-1517; P05-S015);
  (10) `_check_invariant("sync_from_broker", self._session_id)`, a violation captured (L1522-1527). After the lock
  every collected event is published, each in its own `try` (L1530-1537), then a captured violation is handled and
  re-raised (L1539-1541). Reserved, used, the reservation records and both carries are not changed. Evidence: the
  lines named.
- **P05-S012** | FACT | The SYNC row: `amount = new_total − old_total`, `bucket = "both"`, `balance_before =
  old_total`, `balance_after = new_total`, reason `broker sync: <old:.2f> -> <new:.2f>`, no signal, reservation or
  trade ID, and `margin_delta`, `pnl_delta` and `costs` 0.0 (L1438-1446). Both balances are totals that include the
  carry, not the bucket-scoped availabilities that the schema's column comments describe (`core/schema.sql` L527-528;
  P04-S030, corrected at check). Evidence: the lines named.
- **P05-S013** | FACT, INTERPRETATION | FACT (formulas): `_bucket_base(bucket)` (L2311-2335) returns `(_total −
  carry_total) × pct + that bucket's own carry`. With the intraday carry always 0.0 (L1831), after the sync the
  intraday base is 0.70 × `broker_balance` and the positional base 0.30 × `broker_balance` + positional carry, and
  each availability is that base minus the bucket's reserved and used (L1462-1467). INTERPRETATION (arithmetic): the
  two bases sum to `_total` when the percentages sum to 1.0 (FM12's 1e-9 check, P04-S017), so after a sync available +
  reserved + used over both buckets equals `_total` by construction (within float rounding, compared at paise with a
  1.0 tolerance): the sync cannot fail the global equality and fails only through the non-negativity guards (a
  bucket's availability, or a pre-existing negative reserved or used, below −1.0, or a total below −1.0; P05-S058,
  P05-S059). The re-split also discards any earlier per-bucket attribution of realized P&L (P05-S008). If the cash already
  excludes the margin the broker blocks for an intraday position (G3's 20-Aug text, P05-S009), an intraday position
  open at the sync is deducted twice, once from the cash and once as `intraday_used`; at the baseline the only call is
  the 09:15 one-shot after a pre-market start (P05-S020), when intraday positions are not normally open. Evidence:
  the lines named.

### 2.2 The two events and the order of effects

- **P05-S014** | FACT, HISTORICAL | FACT: the FM9 event: when `abs(delta) > 1.0` with `delta = new_total − old_total`
  (L1487-1488; a literal 1.0, not the `_INVARIANT_TOLERANCE` constant of the same value),
  `CapitalDriftDetected(source_module="fund_manager", expected=old_total, actual=new_total, delta=delta)`
  (L1489-1494): rupees, signed, positive when the broker figure rose. HISTORICAL: the FIX 1 comment: "compare like
  with like. `old_total` already includes the carry, so differencing it against raw broker CASH would report a
  phantom drift of exactly the carry on the first sync after a rehydrate" (L1482-1486). Evidence: the lines named.
- **P05-S015** | FACT, INTERPRETATION, HISTORICAL | (corrected at check) FACT: the overflow event: when
  `intraday_avail < −1.0` or `positional_avail < −1.0` after the re-split (L1499-1502), the telemetry counter of
  `fm.bucket_overflow` (handle at L351) is incremented (L1506) and
  `CapitalDriftDetected(source_module="fund_manager_bucket_overflow", expected=0.0, actual=gap, delta=abs(gap))` is
  collected, with `gap = min(intraday_avail, positional_avail)` (L1511-1517). FACT: the same condition makes
  `_check_invariant`'s per-bucket guard raise (L2427-2454; `capital/invariant.py` L155-160, L232-233), so every
  overflow event comes with a captured violation in the same call; the converse does not hold: a violation raised by
  the global guards (two availabilities each above −1.0 summing below −1.0) or by a negative reserved or used comes
  with no overflow event. INTERPRETATION: the violation route then calls `hard_kill` whatever tier the drift handler
  gives the overflow event (P05-S016, P05-S069). What the event adds depends on its tier (`capital/drift_handler.py`):
  the handler's zero-expected WARNING at every tier (L166-175, before the counter; P05-S072); for a gap above 1.0 and
  under 250 (NOISE) a DEBUG line only (L201-206), and the shared counter is reset to 0 (L190-191); from 250 to under
  1,000 (LOG_ONLY) a CRITICAL "capital drift detected" line and the counter +1 (L178-179, L201-219), and if the count
  reaches 3 (for example after two earlier LOG_ONLY check-7 events) the tier becomes SOFT_ESCALATED, a soft kill before
  the fund manager's hard kill (L180-187, L247-254); from 1,000 to under 2,500 a `soft_kill` before the hard kill, and
  from 2,500 a `hard_kill` from the handler first. HISTORICAL: the telemetry comment "a bucket overflow detected (H-1;
  IA-P6-06 — 0 ever, by design)" (L1504-1505), a runtime claim not examined here. Evidence: the lines named.
- **P05-S016** | FACT | After the lock: the events are published first, each `self._bus.publish(evt)` in its own
  `try` whose exception is logged at ERROR `fund_manager.publish_drift_failed` (L1530-1537); then
  `_handle_invariant_violation` runs (telemetry, `hard_kill`, then the critical callback, each in its own `try`;
  L2473-2516) and the violation is re-raised (L1539-1541). The C.1 comment gives the reason for acting outside the
  lock (L1474-1478). The drift handler is subscribed without `async_dispatch` (`main.py` L3858), so the bus runs
  `on_drift` on the publishing thread, the 09:15 thread, before `publish` returns (`core/events.py` L300-345);
  `on_drift` swallows its own exceptions (`capital/drift_handler.py` L117-128), so no `EventDispatchError` reaches the
  fund manager from it. Evidence: the lines named.

### 2.3 What the sync does with a change of broker money

- **P05-S017** | FACT, INTERPRETATION | FACT: the code makes no distinction between a deposit, a withdrawal, broker
  charges, a credited or debited P&L, an adapter default and any other difference: every change of broker net between
  the boot read and the 09:15 read enters `delta` alike (L1431, L1487); the SYNC row has no field for a cause
  (L1438-1446); the drift handler tiers `abs(delta)` (`capital/drift_handler.py` L145), so a rise and a fall of the
  same size get the same tier. INTERPRETATION (arithmetic; committed thresholds 250, 1,000 and 2,500, P05-S075): a
  change of 1,000 or more between the two reads, in either direction, soft-kills at 09:15; 2,500 or more hard-kills;
  250 to under 1,000 is logged CRITICAL and counted once. A01 C22 records this consequence as handed to A09 and A13;
  its history question (A01-12) stays OPEN and is not answered here. Evidence: the lines named; A01 AUDIT C22.
- **P05-S018** | FACT, INTERPRETATION | FACT: `sync_from_broker` has no guard for a zero or otherwise implausible
  `broker_balance`; the reconciler's G3 skips a broker net of exactly 0.0 only outside 09:00 to 15:45
  (`orders/order_reconciler.py` L117-118, L3849-3863; A12's), a window that contains 09:15. INTERPRETATION
  (arithmetic): a 09:15 read of 0.0, reported or defaulted (P05-S005), gives `new_total` = C, the positional carry,
  and `delta` = −net_boot: 10,000 at boot and 0.0 at 09:15 give −10,000, the HARD tier, so the drift handler
  hard-kills; if any intraday reservation or position is held, the intraday availability also goes negative and the
  overflow event and the violation follow (P05-S015). Evidence: the lines named.
- **P05-S019** | HISTORICAL, INTERPRETATION, UNKNOWN / NOT ESTABLISHED | HISTORICAL: the thread's docstring (FIX-164)
  names its case: "the system starts pre-market with stale Rs 0 margins and the user deposits funds after startup but
  before 09:15" (`main.py` L984-985); FIX-189's comment says the funds endpoint returns net 0.0 outside the session
  (`orders/order_reconciler.py` L3841-3848; cited by A04 RD-06). INTERPRETATION (arithmetic): if a pre-market boot read
  0.0 and 09:15 read a cash of 10,000, the seed is 0.0 (P05-S002, P05-S006) and the FM9 delta is +10,000, the HARD
  tier: the drift handler hard-kills at 09:15 while `main.py` announces the same change as the INFO message "Capital
  Updated at Market Open" (P05-S021); the event's `expected` is then about 0.0, so the handler's "~zero expected"
  warning fires too (P05-S072). Whether any boot read 0.0, or any 09:15 sync produced a drift event: UNKNOWN / NOT
  ESTABLISHED; the legacy decision record 11 says that no event from an escalating source appeared in about 22 trading
  days of logs (`docs/decisions/11_absolute_kill_ladder.md` L101-117; HISTORICAL, a runtime claim). The intent behind
  this path is A01-12's question, which stays OPEN. Evidence: the lines named.

### 2.4 The caller, its own figure and the failure routes

- **P05-S020** | FACT | Caller (A01's sequencing; interface): the only non-test call is `main.py` L1016, inside
  `_start_market_open_margin_sync_thread` (L973-1039). The thread returns at once on a trading holiday (L998-999) or
  when it starts at or after 09:15 (L1004-1007); otherwise it sleeps in steps of at most 30 s until 09:15
  (L1008-1010), returns on shutdown (L1011-1012), then reads `get_margins().net` (L1014) and `get_snapshot().total`
  (L1015) and calls `sync_from_broker(new_capital)` (L1016), all in one `try` whose `except Exception` logs ERROR
  `market_open_margin_sync: failed` (L1035-1036). The thread is started at `main.py` L4113-4121, after the drift
  handler's subscription (L3858) and after `signal_processor.start()` (L3974). So `sync_from_broker` runs at most once
  per process, and only in a process started before 09:15. Evidence: the lines named; grep for `sync_from_broker(`.
- **P05-S021** | FACT, INTERPRETATION | FACT: `main.py`'s own figure is `delta = new_capital − old_capital` (L1017),
  the raw broker net minus the snapshot total read just before the sync (L1014-1015); it is logged at INFO and, when
  `abs(delta) > 1.0`, sent as the INFO message "Capital Updated at Market Open" (L1018-1034). INTERPRETATION
  (arithmetic): the snapshot total includes the positional carry (P05-S008) and the raw net does not, so `main.py`'s
  delta differs from the fund manager's FM9 delta by the carry: with a carry of 907.02 and no change of broker net,
  the fund manager publishes no event (delta 0.0) while `main.py` announces −907.02; with a rise of 2,600 and the same
  carry, the fund manager's delta is +2,600 (HARD tier) while `main.py` announces +1,692.98. The message is A01's; the
  carry is this part's. Evidence: the lines named.
- **P05-S022** | FACT | Failure routes: an exception from the SYNC row's INSERT leaves the method before any in-memory
  change, with no event and no invariant check (L1438-1449; `_write_ledger` L2572-2574); a captured violation is
  handled after the events and re-raised (L1539-1541); a `get_margins` or `get_snapshot` failure ends the thread
  before the sync (L1014-1015). In each case `main.py` logs ERROR and sends no message (L1035-1036), and the one-shot
  thread ends: there is no retry. Evidence: the lines named.
- **P05-S023** | HISTORICAL, FACT | Legacy texts against the code: (a) the SYNC row "records the total-level delta so
  rehydrate can distinguish a sync event from a reservation / release" (L1433-1436): FACT: the replay never reads SYNC
  rows; it reads reservation chains, which a SYNC row cannot join for lack of a reservation ID, and Phase 2 selects
  RELEASE_USED rows only (L2011-2022, L1918-1936); (b) H-1: "sync_from_broker was the only mutator skipping
  _check_invariant" (L1457-1461): FACT: it now calls it (L1522-1527); (c) FM9's "sets total" (L23): FACT: since
  FIX 1 the total is the cash plus the carry (L1430-1431, L1449). Evidence: the lines named.

## 3. Ledger writes (`_write_ledger`, L2520-2574): entry types, fields, ordering, failure handling

- **P05-S024** | FACT | `_write_ledger` is recorded at P04-S027 (fifteen columns, one INSERT inside
  `self._store.transaction()`, the telemetry count after the commit, log and re-raise on any exception; its schema line references are corrected at check). This part adds: the fund manager is the only writer of `fm_ledger` (grep: the one
  non-test `INSERT INTO fm_ledger` is L2555) and it never updates or deletes a row (P04-S121); the store's
  `transaction()` opens `BEGIN IMMEDIATE`, commits on success, and on any exception rolls back and re-raises
  (`core/state_store.py` L505-543). Evidence: the lines named; grep for `fm_ledger` in non-test Python files.
- **P05-S025** | FACT, INTERPRETATION | FACT (ordering and stamps): `ledger_id` is `INTEGER PRIMARY KEY AUTOINCREMENT`
  (`core/schema.sql` L519); every writer calls `_write_ledger` while holding `self._lock` (P04-S022), with `ts =
  now_ist().isoformat()` (for example L466, L1437), an aware IST time with the fixed offset +05:30
  (`core/time_authority.py` L59, L94-99); every row carries the instance's `session_id`, `"fm_"` plus 12 hex
  characters set once in the constructor (L356-358, L2566); the stored `date` column is `substr(ts, 1, 10)`
  (`core/schema.sql` L541). INTERPRETATION: within one process, `ledger_id` order is the order in which the fund
  manager made its mutations, and `session_id` separates processes; ordering across processes rests on
  `ledger_id` too, since each process starts after the previous one ends (A01's single-instance lock, not examined
  here). Evidence: the lines named.
- **P05-S026** | FACT | The nine writer sites and the identifiers each row carries (checked at each call):

| Entry type (method, lines) | `reservation_id` | `signal_id` | `trade_id`, `direction` |
|---|---|---|---|
| INIT (`initialize`, L468-476) | — | — | — |
| RESERVE (`reserve`, L584-595) | new ID (L592) | caller's (L591) | — |
| RELEASE (`release`, L658-669) | the ID (L666) | the record's (L665) | — |
| RELEASE (`release_slm_buffer`, L727-737; no caller, P04-S051) | the ID (L734) | — | — |
| TOP_UP (`top_up_reservation`, L838-849) | the ID (L846) | the record's (L845) | — |
| COMMIT (`commit_to_used`, L954-968) | the ID (L962) | the record's (L961) | — |
| RELEASE_USED (`release_used`, L1300-1320) | — | — | both (L1311, L1316) |
| SYNC (`sync_from_broker`, L1438-1446) | — | — | — |
| RESET_PNL (`reset_daily_pnl`, L1702-1711) | — | — | — |

  So a reservation's chain, read by `reservation_id`, can hold only RESERVE, TOP_UP, RELEASE and COMMIT rows;
  RELEASE_USED rows never join a chain and reach a reservation only through `trade_id` and
  `trades.reservation_id` (the store's route for COMMIT margins, P04-S090). The other columns of each row are at
  P04-S029 (SYNC at P05-S012, INIT at P05-S001). Evidence: the lines named.
- **P05-S027** | HISTORICAL, FACT, INTERPRETATION | HISTORICAL: the write-ahead promise: FM10: "If the app crashes
  between the INSERT and the bucket update, rehydrate replays fm_ledger to rebuild in-memory state" (L25-30);
  `_write_ledger`'s docstring: "If this INSERT succeeds and the mutation crashes before completing, rehydrate (B.2)
  replays fm_ledger rows to rebuild in-memory state" (L2541-2546); the schema banner says the same
  (`core/schema.sql` L509-512). FACT: the replay applies only the RESERVE and COMMIT rows of the chains of trades that
  are OPEN or PARTIAL at the restart, and the `pnl_delta` of the day's RELEASE_USED rows; INIT, SYNC, RESET_PNL,
  TOP_UP and RELEASE rows, the margin of RELEASE_USED rows, earlier days' RELEASE_USED rows and the chains of trades
  in any other status are never applied, and the in-memory state is rebuilt on a new seed read from the broker
  (section 4). INTERPRETATION: the write-ahead order guarantees a replay after a crash between
  the INSERT and the in-memory change only for a RESERVE or COMMIT of a trade that is OPEN or PARTIAL at the restart
  (and for a RELEASE_USED P&L of the same day); for every other row it is the re-seed, not the row, that decides the
  state after a restart (P04-S102, P04-S124 for reservations of trades that are not open). Evidence: the lines named;
  L1767-1893, L1967-2146.
- **P05-S028** | FACT, INTERPRETATION | FACT: no ledger row is written for the rehydrate's carry lift, for Phase 2's
  re-addition of the day's P&L, for a replayed reservation or commit, or for a restored reservation (L1767-1893 and
  L1967-2146 contain no `_write_ledger` call; P04-S028 for the restore). INTERPRETATION (arithmetic): after a boot
  with seed 10,000 and a positional carry of 907.02, `_total` is 10,907.02 while the ledger's last total-bearing row is
  the INIT row with 10,000; the carry first appears in the ledger as part of the next SYNC row's `balance_before`
  (P05-S012), and never on a day without a SYNC row (a start at or after 09:15, P05-S020). A reader rebuilding the
  total from the ledger alone therefore misses the carry. Evidence: the lines named.
- **P05-S029** | FACT, INTERPRETATION | (corrected at check: the reader list completed) FACT (interface; the readers are other topics'): the non-test readers of
  `fm_ledger` outside the fund manager, by what they take from the rows the fund manager writes:

| Reader (file, line) | What it reads | Owner |
|---|---|---|
| `core/state_store.py` L1252-1278 `sum_fm_ledger_margin_delta` | signed sum of a chain's `margin_delta` (reconciler check 7) | A03 (method); A12 (caller) |
| `core/state_store.py` L1281-1298 `get_reservation_id_for_signal` | latest RESERVE row's ID for a signal | A03 |
| `core/state_store.py` L2612-2645 `get_fm_ledger_for_date` | every row of a date, by `ts` then `ledger_id` (`reports/daily_report.py` L125; `reports/daily_trade_review.py` L2417) | A03; A15 |
| `core/state_store.py` L2647-2680 `get_daily_realized_net_pnl` | sum of a date's `pnl_delta` (RELEASE_USED and RESET_PNL) | A03 |
| `core/state_store.py` L2682-2722 `get_entry_commit_margin` | COMMIT rows of a trade's reservation (P04-S090) | A03 |
| `core/state_store.py` L2724-2746 `get_day_opening_capital` | first INIT row's `balance_after` by `ts` (`scripts/healthcheck_server.py` L215; `scripts/system_manager.py` L156) | A03; script owners |
| `ops_dashboard/backend/readers/db_reader.py` L373; L454; L472-479 | first INIT `balance_after` (opening capital); latest INIT or SYNC `balance_after` (live total); the day's SYNC count | A15 |
| `reports/daily_trade_review.py` L1042, L2169; L1045, L2172; L2179 | first INIT `balance_after`; sum of RELEASE_USED `pnl_delta`; `MAX(balance_after)` of the day as "peak" | A15 |
| `scripts/preflight/checks/engine.py` L120 | first INIT `balance_after` | script owner |
| `scripts/eod_broker_reconcile.py` L450 | latest row's `balance_after` as the total (P04-S030) | A12 (index, Appendix A) |
| `ops_dashboard/backend/readers/db_reader.py` L331-340 (`realized_loss_today`); L416-419 (in `capital_usage`); L1105-1113 (`ledger_entries`); L1117-1129 (`equity_curve_points`) (added at check) | the day's negative RELEASE_USED `pnl_delta`; the day's RELEASE_USED `pnl_delta` sum; the day's rows newest first, with `balance_before` and `balance_after` as written; the cumulative RELEASE_USED `pnl_delta` | A15 |
| `reports/daily_trade_review.py` L1007 (added at check) | `MAX(ts)` of the day | A15 |

  INTERPRETATION: the INIT row's `balance_after` is the seed, that is broker net minus Σ in live mode (P05-S001,
  P05-S003): on a day with a positional carry the "opening capital" these readers take is lower than the fund
  manager's total by the carry, and the dashboard's "latest INIT or SYNC" figure rises by the carry at the 09:15 SYNC
  row even when broker net has not changed (a SYNC row's balances include the carry, P05-S012); `MAX(balance_after)`
  over a day mixes totals, bucket availabilities and the RESET_PNL row's P&L figure (P04-S030). The meanings are this
  part's; the readings are their owners' (pointers; A03 Q-19 for the INIT ordering). None of the readers added at check takes
  `balance_after` as a capital figure; `ledger_entries` displays the balance columns as written (totals on INIT and
  SYNC rows, bucket availabilities on the others, the P&L figure on RESET_PNL; P04-S030), which the point above about
  mixed meanings covers. Evidence: the lines named; grep
  for `fm_ledger` in non-test Python files.
- **P05-S030** | FACT, INTERPRETATION, HISTORICAL | FACT: `_today_release_used_pnl_rows` selects with `ts >= ?` on
  the text column (L1931), with the floor built as `now_ist()` at midnight, `.isoformat()` (L1772-1774, L1958-1961;
  `main.py` L2750-2752). INTERPRETATION: with every row written by `now_ist().isoformat()` in the one fixed offset
  (P05-S025), the text order follows the time order, including rows whose microseconds are zero and whose text is
  therefore shorter (the "+" that follows the seconds sorts before the "."); a row written with another format would
  break this, and no other writer exists (P05-S024). HISTORICAL: the dashboard's docstring states that `fm_ledger.ts`
  "is a uniform ISO-8601 IST string (single +05:30 offset, fixed width) ... verified across all 58 production INIT
  rows" (`ops_dashboard/backend/readers/db_reader.py` L355-358), a runtime claim; "fixed width" does not hold for a
  time whose microseconds are zero. Evidence: the lines named.
- **P05-S031** | FACT | Failure handling at each writer: the INSERT's exception is logged by `log_exception` (an
  `sqlite3` error, not a `TradingSystemError`, at ERROR with its traceback; `core/logger.py` L316-338) and re-raised
  (L2572-2574); the store has rolled the transaction back (P05-S024); each caller then skips its in-memory change
  (P04-S028). At the INIT row this leaves `_initialized` False and the exception leaves `main.py` L2761, which has
  no local `try` (A01's route); at the SYNC row see P05-S022; at the lifecycle rows see P04-S028, P04-S041, P04-S097.
  Evidence: the lines named.
- **P05-S032** | FACT, INTERPRETATION | FACT (A03 H-04 and Z-01, ledger side): the fund manager only appends; the
  retention script deletes rows older than 365 days (`scripts/db_retention.py` L59, L69; P04-S121; A03's), and no
  trigger prevents it (A03 H-04). The fund manager's own reads that need old rows are the replay's chain and
  reservation lookups (L2002, L2011-2022), the restore's RESERVE read (L2259-2266), the commit-row test (L2230-2234)
  and, through the store, the committed-margin and signal lookups. INTERPRETATION: any trade whose chain is older than
  365 days and still open loses its replay (P05-S048); the lifecycle effects are at P04-S121. Evidence: the lines
  named; A03 AUDIT H-04, Z-01.

## 4. Rehydration and replay (`rehydrate_from_open_trades` L1720-1916 and its helpers)

### 4.1 Contract, steps and the open-trade read

- **P05-S033** | HISTORICAL, FACT | HISTORICAL: the docstring: "Reconstruct in-memory capital state from the
  persistence triangle ... Called once at startup, AFTER initialize(). Walks every OPEN/PARTIAL trade, looks up its
  reservation_id via signal_id -> first RESERVE row in fm_ledger, then replays the ordered RESERVE/COMMIT chain ...
  WITHOUT writing the ledger back ... today's RELEASE_USED rows are walked to rebuild daily_realized_pnl + total.
  That step ONLY adjusts PnL/total; it does NOT touch buckets ... The bin-card invariant is checked ONCE at the end
  ... raises CapitalStateInconsistent" (L1724-1766); FM18 names "_apply_reserve / _apply_release / _apply_commit" as
  the helpers the replay shares (L39-50). FACT against them: (a) the trade row's `reservation_id` is tried first
  (L1993-2001) and the signal lookup returns the latest RESERVE row, not the first (P04-S125); (b) Phase 2 does touch
  the buckets: each row's P&L is added to that row's bucket availability (L1869; the inline comment says so,
  L1852-1858); (c) the replay calls `_apply_reserve` and `_apply_commit` only. Evidence: the lines named.
- **P05-S034** | FACT | The steps, all under the lock (L1767) except the last block: `_assert_initialized` (L1768); a
  `None` floor becomes today's IST midnight (L1770-1774); Phase 1: the positional reserved plus used is noted
  (L1785-1787), `open_trades = self._store.get_all_open_trades()` (L1788) and `_replay_open_trade` is called for each,
  counting a `True` result (L1789-1791); the carry block (L1831-1850; P05-S043); Phase 2 (L1864-1872; P05-S045);
  Phase 3, `_check_invariant("rehydrate", "BL-1")` with a violation captured (L1878-1883). After the lock: a violation
  goes to `_handle_invariant_violation` and `CapitalStateInconsistent(message, anomalies=..., replayed_trades=...,
  replayed_pnl_rows=...)` is raised from it (L1886-1893); otherwise the day's realized sum is read for the log
  (L1896-1897), INFO `fund_manager.rehydrate_complete` is written (L1899-1908), one WARNING
  `fund_manager.rehydrate_anomaly` per anomaly (L1909-1910), and the dict of `replayed_trades`, `replayed_pnl_rows`
  and `anomalies` is returned (L1912-1916). The only caller is `main.py` L2815 (P04-S113). Evidence: the lines named.
- **P05-S035** | FACT | The A03 read used (interface): `get_all_open_trades()` (`core/state_store.py` L1432-1466)
  selects the trades with status OPEN or PARTIAL, with `trade_id`, `signal_id`, `symbol`, `direction`,
  `qty_planned`, `qty_filled`, `status`, `sl_initial`, `entry_target_price`, `entry_actual_price`, `reservation_id`,
  and `o.product` and `o.order_id` from `LEFT JOIN orders o ON o.trade_id = t.trade_id AND o.leg = 'ENTRY'`, ordered
  by symbol; its docstring's column list omits `reservation_id` (L1436-1438). In the trades table `signal_id`,
  `qty_planned` and `entry_target_price` are NOT NULL (`core/schema.sql` L119, L128, L130); the orders table has
  indexes but no uniqueness on (`trade_id`, `leg`) (`core/schema.sql` L315-383). Evidence: the lines named.
- **P05-S036** | INTERPRETATION, UNKNOWN / NOT ESTABLISHED | (corrected at check) With no uniqueness on (`trade_id`,
  `leg`), a trade with two ENTRY order rows would be returned twice and replayed twice. Arithmetic: an INTRADAY chain
  RESERVE 5,250 and COMMIT 5,000 (excess 250) replayed twice leaves intraday availability −10,000 and used +10,000
  instead of −5,000 and +5,000; a RESERVE-only chain replayed twice adds 2 × R to reserved while one record of margin
  R exists (`_apply_reserve` overwrites the one record without a test, L2175-2189), so a later release or commit
  removes R and leaves R in reserved. Two non-test writers create ENTRY rows: the placer's `_persist_entry_orders`
  builds one ENTRY spec per call (`orders/order_placer.py` L4637-4706, spec L4666-4677; A10's); the reconciler's
  recovery `_backfill_entry_order_row` (`orders/order_reconciler.py` L4566-4598, called at L4454 and L4504; A12's)
  returns when an ENTRY row already exists, but its existence read sits in `except Exception: pass` (L4575-4580), so a
  failed read is followed by the insert (L4583-4596; it can only succeed with an `order_id` different from any
  existing row's, the column being the primary key). Whether one trade can hold two ENTRY rows is A10's and A12's
  question: UNKNOWN / NOT ESTABLISHED. Evidence: the lines named.

### 4.2 The per-trade replay (`_replay_open_trade`, L1967-2146)

- **P05-S037** | FACT | Identity and inputs: a NULL `signal_id` gives the anomaly "trade.signal_id is NULL" and a skip
  (L1986-1991; the column is NOT NULL, P05-S035); `rid` is the row's `reservation_id`, else
  `get_reservation_id_for_signal(signal_id)` (L1993-2002), the latest RESERVE row for the signal (P04-S125; A03 P-28,
  replay side); no ID gives "no RESERVE row in fm_ledger for this signal_id" and a skip (L2003-2009); the chain is
  every row with that `reservation_id` in `ledger_id` order (L2011-2022), and an empty chain gives "reservation_id
  present in lookup but no ledger rows found" and a skip (L2023-2030); `symbol` from the trade (L2033); `qty` is
  `qty_filled` when positive, else `qty_planned` with WARNING `fund_manager.rehydrate_qty_fallback` (L2035-2048);
  `price` is `entry_actual_price` when set and non-zero, else `entry_target_price` with WARNING
  `fund_manager.rehydrate_price_fallback` (L2050-2063); `intent` is `PRODUCT_TO_INTENT[product]` when the product maps,
  else INTRADAY or DELIVERY from the first RESERVE row's bucket with WARNING `fund_manager.rehydrate_intent_fallback`,
  or, with no RESERVE row, an anomaly and a skip (L2065-2094; A01 M-28's site L2066). Evidence: the lines named.
- **P05-S038** | FACT, INTERPRETATION | The loop (L2096-2146): the first RESERVE row only (a second is skipped,
  L2103-2104) → `_apply_reserve(reservation_id=rid, bucket=row bucket, margin=row amount, symbol, qty, price, intent,
  signal_id, ts=row ts)` with no `slm_buffer` and no `strategy` (L2105-2115); a COMMIT row before any RESERVE → the
  anomaly "COMMIT ledger row precedes RESERVE", not applied (L2119-2125); otherwise `_apply_commit(reservation_id=rid,
  actual_margin=row amount, excess=row balance_after − row balance_before)` (L2126-2132); any other entry type → the
  anomaly "unexpected entry_type=... in chain for OPEN/PARTIAL trade; not applied" (L2134-2144); the result is whether
  anything was applied (L2146). INTERPRETATION: the bucket, the reserved margin, the committed margin and the excess
  come from the ledger rows; `symbol`, `qty`, `price` and `intent` only fill the record and matter only while a
  replayed record stays live (P05-S041), so the replay does not depend on the leverage map or on the trade's prices.
  The live commit writes `balance_after = balance_before + excess` (L951-960), so the replayed excess equals the live
  one up to float rounding, and a replayed commit reproduces the live one whenever the record's margin was the RESERVE
  amount. Evidence: the lines named.
- **P05-S039** | FACT, HISTORICAL, INTERPRETATION | FACT: the loop's `else` branch can be reached only by TOP_UP and
  RELEASE rows, because RELEASE_USED rows carry no reservation ID (P05-S026). HISTORICAL: the docstring: "RELEASE /
  RELEASE_USED rows in the chain would imply the trade should not be open; they're noted as anomalies but not applied"
  (L1978-1981), which names an entry type that cannot be in a chain and does not mention TOP_UP, a normal step before
  a fill (P04-S057, P04-S058). INTERPRETATION (arithmetic): a skipped RELEASE row gives the live buckets back in the
  two chains that the recovery helpers can leave (P04-S084; whether they occur is A12's): RESERVE 5,250, RELEASE, then restore and COMMIT 5,000 (excess 250)
  left the live run at availability −5,000 and used +5,000, and the replay of RESERVE and COMMIT gives the same;
  RESERVE, COMMIT, then restore and RELEASE net to zero live after the commit, and the replay again gives the same.
  A skipped TOP_UP row does not (P05-S040). Evidence: the lines named.
- **P05-S040** | FACT, INTERPRETATION | TOP_UP, replay side (P04-S062; not re-proved here): the TOP_UP row is skipped as an anomaly (L2134-2144) while the COMMIT row's excess was
  computed from the topped-up margin, so the replayed buckets exceed `_total` by the top-up and Phase 3 fails above
  1.0 rupee; offsets of several trades add and the positional bucket keeps its offset too (for example a DELIVERY entry of 10 at 2,500, topped up by 200.00 on a drift to 2,520 and filled there, leaves the replayed buckets 200.00 above `_total` once the carry is added, `capital/fund_manager.py` L1832-1837); `_handle_invariant_violation` hard-kills and `main.py` exits 3 (`main.py` L2814-2825 logs CRITICAL `capital_state_inconsistent`, closes the store and returns 3), at every boot
  while the trade stays OPEN or PARTIAL; the crash route (record restored from the RESERVE row, then committed) has no
  offset (P04-S062). This part adds: on that failure the anomaly naming the TOP_UP row travels only in the exception's
  context (L1888-1893; `core/exceptions.py` L47-49), because the per-anomaly WARNING lines are written only on success
  (L1909-1910). Evidence: the lines named.
- **P05-S041** | FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED | Replay side of P04-S140 (added at the P04 check from its omission O-04,
  which covers the restore path): a replayed record stays live only when its chain has a RESERVE row and no applied COMMIT (a COMMIT
  pops it, L2206). For such a record the reconciler's check 7 compares the record's margin, the RESERVE amount, with
  the signed `margin_delta` sum of the whole chain (`orders/order_reconciler.py` L4024-4039; `core/state_store.py`
  L1252-1278) and publishes `CapitalDriftDetected(source_module="fund_manager_self_check")` when the difference
  exceeds `capital_drift_tolerance` (L4048-4053; committed 50.0, P05-S080). INTERPRETATION (arithmetic): RESERVE
  +5,250 with a TOP_UP of +40 gives a record of 5,250 against a sum of 5,290, delta −40, inside the tolerance; with a
  top-up of 300 the delta of −300 is LOG_ONLY at every 15-second cycle and the third consecutive LOG_ONLY event
  soft-kills (P05-S071); RESERVE +5,250 then RELEASE −5,250 (a released reservation whose trade was later adopted as
  OPEN and not yet committed: P04-S123, A06 EV-04) gives 5,250 against 0.0, delta +5,250, the HARD tier on the first
  cycle. Whether a chain of either shape exists for an OPEN or PARTIAL trade depends on A12's recovery gates
  (P04-S084): UNKNOWN / NOT ESTABLISHED. Such a record also counts as a live reservation and no commit consumes it
  (P04-S123; P04-S101). Evidence: the lines named.
- **P05-S042** | FACT, INTERPRETATION | Partial closes: FACT: RELEASE_USED rows carry no reservation ID
  (P05-S026), so an OPEN or PARTIAL trade's chain never shows its earlier partial closes, and the replay puts the
  COMMIT row's full `amount` into `used` (L2126-2132); the reconciler's CHECK4 releases a slice with
  `release_used(exit_qty=closed_qty)` and leaves the trade OPEN or PARTIAL (`orders/order_reconciler.py` L2351-2387,
  docstring). INTERPRETATION (arithmetic): an INTRADAY trade of 10 at 100 commits 200.00; a partial close of 4
  releases 4/10 × 200.00 = 80.00 (P04-S088, P04-S089); after a restart the replay puts 200.00 back into `used`, and
  the final close of the remaining 6 releases 6/10 × 200.00 = 120.00, the original committed quantity being the
  denominator (P04-S092), so 80.00 stays in intraday `used` until the process ends and intraday availability is
  80.00 lower for the rest of the session; Phase 2 re-adds only the partial close's P&L (P05-S045). For a positional
  trade the replayed slice also enters the carry and `_total` (P05-S043). Evidence: the lines named.

### 4.3 The carry and the intraday bucket

- **P05-S043** | FACT, HISTORICAL | FACT (L1831-1850): `_intraday_carry = 0.0`; `_positional_carry` = positional
  reserved plus used after Phase 1 minus the same before it, that is everything Phase 1 applied to the positional
  bucket (RESERVE-only chains and the SL-M buffer inside a RESERVE amount included); `positional_avail += carry`;
  `_total += carry`; INFO `fund_manager.rehydrate_carry` when the carry is non-zero. The carry fields are set nowhere
  else except the constructor and `initialize` (0.0; L397-398, L485-486) and are read by `sync_from_broker` (L1430), `get_snapshot` (L1611-1612)
  and `_bucket_base` (L2331-2335); `release_used` does not change them, so after a carried position closes its carry
  stays in the fields for the rest of the process (grep for `_carry` in the file). HISTORICAL: the comment (L1793-1830;
  10-Aug): the broker had "ALREADY removed that margin from the cash we split"; "MEASURED (10-Aug, live): broker `net`
  was 209.80 while 907.02 of CNC stock was held"; "NOT MEASURED: whether a blocked INTRADAY margin is likewise out of
  `net`. It almost certainly is, but the margins() capture that would prove it ... never ran"; "Leaving intraday alone
  is fail-safe in the only direction that matters: today it UNDER-states intraday availability, so the system trades
  smaller, never larger". The constructor's comment gives the incident: "`0.30 * 209.80 - 907.02 = -844.08` and INV6
  hard-killed BOTH books" (L377-396). Evidence: the lines named.
- **P05-S044** | INTERPRETATION, HISTORICAL, UNKNOWN / NOT ESTABLISHED | INTERPRETATION (arithmetic): at a mid-day
  restart with an INTRADAY position open, the replay deducts its committed margin A from 0.70 × seed, and the
  per-bucket guard fails Phase 3 when 0.70 × seed − A < −1.0 (Phase 2's intraday P&L aside). If broker net excludes
  the margin the broker blocks (morning cash 10,000, A = 6,000 committed from a 6,300 reservation, net 4,000), the seed
  is 4,000 and intraday availability ends at 2,800 − 6,300 + 300 = −3,200: hard kill, `CapitalStateInconsistent` and
  exit 3, the failure that the 10-Aug comment describes for the positional bucket; under that assumption the boot
  fails whenever A exceeds about 41 % of the morning cash ((0.70 × 10,000 + 1.0) / 1.70 = 4,118.24). If net does not
  exclude it (net 10,000), availability ends at 7,000 − 6,000 = 1,000 and the boot passes. So the comment's
  "fail-safe" covers sizing only. HISTORICAL: the 10-Aug comment says the intraday property is "NOT MEASURED"
  (L1815-1820); the G3 docstring of 20-Aug says broker net "DOES fall by the margin the broker blocks" and that after
  a mid-session restart "an open intraday position leaves a residual" (`orders/order_reconciler.py` L3710-3712,
  L3744-3747). Which describes the broker, and whether such a restart happened: UNKNOWN / NOT ESTABLISHED (A04 RD-06).
  Evidence: the lines named.

### 4.4 Phase 2, Phase 3 and the failure routes

- **P05-S045** | FACT, INTERPRETATION | Phase 2: FACT: for each row of `_today_release_used_pnl_rows(floor)`
  (P05-S004), `pnl = float(row["pnl_delta"])`, that row's bucket availability += pnl and `_total += pnl`
  (L1864-1872); reserved and used are not touched. The rows include every RELEASE_USED row of the day with a non-zero
  `pnl_delta`: closes of trades opened earlier and partial closes of trades still OPEN or PARTIAL (P05-S042).
  INTERPRETATION (arithmetic): in `_total`, Σ cancels the seed's subtraction (P05-S008); per bucket, each bucket ends at
  its share of (net − Σ) plus its own rows' P&L: net 10,000 and Σ = +300 all in the intraday bucket give intraday
  availability 0.70 × 9,700 + 300 = 7,090 and positional 0.30 × 9,700 = 2,910 (sum 10,000), which is what the process
  had before the restart if M-C1's reading of broker net holds (P05-S009). The docstring's "their bucket movements
  already cancel out" (L1742-1744) holds for closed trades, not for a partial close of an open trade (P05-S042).
  Evidence: the lines named.
- **P05-S046** | FACT, INTERPRETATION | FACT: `main.py` passes one floor to the seed and to the replay (P05-S003); the
  fund manager is the only writer of `fm_ledger` (P05-S024) and between `compute_live_seed` (`main.py` L2758-2760)
  and `rehydrate_from_open_trades` (L2815) it writes only the INIT row (L2761). INTERPRETATION: at boot the seed's Σ
  and Phase 2's rows are the same set of rows, as the M-C1 docstring requires; that `today_realized_pnl_carryover`
  takes no lock would matter only for a caller running while other threads write, and none does at that point of the
  boot. Evidence: the lines named.
- **P05-S047** | FACT, INTERPRETATION | Phase 3 (L1878-1893): `_check_invariant("rehydrate", "BL-1")` runs once
  (per-bucket guards, then the global equality, tolerance 1.0; P05-S058, P05-S059). On a violation,
  `_handle_invariant_violation` runs after the lock (telemetry; `hard_kill(reason="capital_invariant_violated: <message>",
  triggered_by="fund_manager._check_invariant")`; the critical callback, `None` in `main.py`) and
  `CapitalStateInconsistent` is raised from the violation. `main.py` catches it, logs CRITICAL
  `capital_state_inconsistent` with the traceback, closes the store and returns 3 (L2822-2825; A01's); the kill is
  called before the bus subscriptions (L3847, L3858), so its event reaches no handler (A01 C29 (a)). Anomalies alone
  never stop the boot: the skipped trades are logged at WARNING after the success log and the boot goes on (L1909-1910;
  `main.py` L2818-2821 logs the summary at INFO). INTERPRETATION: the boot stops when the replayed figures break the
  invariant, not when a trade cannot be replayed. Evidence: the lines named.
- **P05-S048** | INTERPRETATION | A skipped trade's margin is absent from reserved and used and, for a positional trade,
  from the carry and `_total`. Its later close calls `release_used`, which finds its COMMIT row through
  `trades.reservation_id` while that row exists and deducts the committed margin, or without it a recomputed margin
  (P04-S089, P04-S090), from a `used` that does not hold it: below −1.0 the per-bucket guard and a hard kill, or a
  silent take from other trades' margin in the same bucket (P04-S092, P04-S123). Retention (A03 H-04 and Z-01, replay
  side; P05-S032): a trade still open whose chain is older than 365 days is skipped with "no RESERVE row in fm_ledger
  for this signal_id" (no `reservation_id` on the trade row) or "reservation_id present in lookup but no ledger rows
  found" (with one), and its close takes the recompute with a WARNING (P04-S121). Evidence: P05-S037; L1997-2030.
- **P05-S049** | FACT, INTERPRETATION | FACT: an exception other than the invariant's (a database error in
  `get_all_open_trades` or a chain read, or any other error in Phase 1 or 2) leaves `rehydrate_from_open_trades`
  unchanged, not as `CapitalStateInconsistent`, so `main.py`'s `except CapitalStateInconsistent` lets it pass and it
  leaves `_main_locked` by A01's generic route (the comment names exit code 2 for "the generic unexpected-exception
  path", `main.py` L2784-2786). `_apply_commit` pops without a default (L2206), so a second COMMIT row in one chain
  would raise `KeyError`. INTERPRETATION: no writer path was found that writes two COMMIT rows for one reservation
  (`commit_to_used` checks the record before writing, L935-939; `commit_adopted_entry` tests for a COMMIT row first,
  P04-S078). Evidence: the lines named.

### 4.5 The recovery helpers, the `_apply_*` helpers and the boot order

- **P05-S050** | FACT | The restart-recovery helpers next to the replay (recorded at P04-S078, P04-S079, P04-S081 and
  P04-S083; P04-S139 (added at the P04 check)): `_resolve_reservation_id` (L2214-2224) and the replay use the same lookup (the row's
  `reservation_id`, else the latest RESERVE row for the signal), while their docstrings say "first RESERVE row"
  (L2216-2217, L1995; P04-S125); `_restore_reserve_from_ledger` reads the first RESERVE row of the ID by `ledger_id`
  (L2259-2266), as the replay applies only the first RESERVE of a chain (L2103-2104); both take the margin from that
  row's `amount` (SL-M buffer included, any top-up excluded) and write no row; the restore always derives the intent
  from the bucket (L2275), the replay only when the product does not map (L2066-2085); `_commit_exists` (L2226-2235)
  is used by `commit_adopted_entry` only, not by the replay. Evidence: the lines named.
- **P05-S051** | FACT, HISTORICAL | HISTORICAL: "Pure mutation helpers shared by public methods (after ledger write)
  and rehydrate replay (without ledger write). NEITHER writes the ledger NOR checks the invariant" (L2149-2151), which
  holds. FACT: `_apply_reserve` stores the record without testing for an existing ID (L2177; P04-S037); `_apply_release`
  and `_apply_commit` pop without a default (L2193, L2206); the replay uses `_apply_reserve` and `_apply_commit`, and
  `_apply_release` has one caller, `release` (L673). Replayed records carry `strategy=None` and `slm_buffer=0.0`
  (P04-S044; replayed records cause no per-strategy cap gap, P04-S104, corrected at check, case (b)), and the
  replay touches neither `_commit_claims` nor the MTM fields. Evidence: the lines named.
- **P05-S052** | FACT, INTERPRETATION | A08 RT-11, the fund manager's side of the boot order (A01's sequencing;
  interface): `initialize` (`main.py` L2761) and `rehydrate_from_open_trades` (L2815) run before the A08 threads start
  (L3504, L3796-3797, L3816), before the drift handler's subscription (L3858), the startup reconcile (L3880),
  `signal_processor.start()` (L3974) and the 09:15 thread (L4113); `retest_monitor.rehydrate()` at L3795 is the
  monitor's own restore, not the fund manager's. INTERPRETATION: a reservation made on the monitor's thread before
  L3880 would meet an initialized and rehydrated fund manager whose replayed trades that are flat at the broker (the
  "phantoms" the startup reconcile releases, `main.py` L3869-3879) still hold margin: intraday ones lower the intraday
  availability, positional ones are offset by the carry. At the baseline wiring the evaluation raises before any
  callback, so no such reservation is made on that route (A08 RT-11, RT-01). Evidence: the lines named.

## 5. The capital invariant (`capital/invariant.py` in full; `_check_invariant` L2391-2471, `_handle_invariant_violation` L2473-2516)

### 5.1 `capital/invariant.py`

- **P05-S053** | FACT, HISTORICAL | FACT: the module has 251 lines, imports only `CapitalInvariantViolation` from
  `core.exceptions` (L45-47) and sets `_DEFAULT_TOLERANCE = 0.01` (L49); its only non-test importer is the fund
  manager (`capital/fund_manager.py` L85; grep). HISTORICAL: its docstring: INV2 "margin_available + margin_reserved +
  margin_used == cash_floor + min(0, realized_pnl_today). Tolerance: 0.01 (1 paise). Profits ignored until T+1
  settlement" (L12-15); INV4 a context of "exactly 12 fields" (L17-20); INV6 guards on available, reserved, used and
  cash_floor, each `>= -tolerance` (L23-24); INV7 both sides rounded to 2 dp before the comparison, and
  "Negative-balance guards round the field value too, so a -1e-15 spurious negative is treated as 0" (L25-33); INV8
  imports stdlib and `core.exceptions` only (L34), which holds; INV9 pure, no shared state, no I/O (L35-36), which
  holds. Evidence: the lines named; `wc -l`.
- **P05-S054** | FACT | The helpers: `compute_lhs(a, r, u)` returns `a + r + u` (L56-72); `compute_rhs(cash_floor,
  realized)` returns `cash_floor + min(0.0, realized)` (L75-89); `compute_tradable_balance` returns `compute_rhs`
  (L92-106) and has no non-test caller (grep). None rounds; units are rupees. Evidence: the lines named.
- **P05-S055** | FACT | `assert_capital_invariant(margin_available, margin_reserved, margin_used, cash_floor,
  realized_pnl_today, bucket="global", mutation_type="", reservation_id="", tolerance=0.01)` (L113-123) runs four
  guards in the order available, reserved, used, cash_floor (L154-178); then `lhs = round(compute_lhs(...), 2)`,
  `rhs = round(compute_rhs(...), 2)`, `delta = lhs − rhs`, and raises `CapitalInvariantViolation` when `abs(delta) >
  tolerance`, with the message "Capital invariant violated after <mutation_type!r>: lhs=... rhs=... delta=..." and the
  twelve INV4 fields as context (L185-205); it returns `None` otherwise. INV4 holds. Evidence: the lines named.
- **P05-S056** | FACT | `_guard_non_negative` (L212-251) returns when `value >= -tolerance` (L232-233); otherwise it
  raises `CapitalInvariantViolation` with the message "Capital balance violation: NEGATIVE_<FIELD>: <value>",
  `mutation_type` set to "NEGATIVE_<FIELD>", the unrounded lhs and rhs and their difference, and the other fields
  (L234-251). Its parameter `original_mutation_type` is not used in the body, so the caller's mutation type is not in
  the exception, while the bucket and the `reservation_id` argument (the fund manager's context ID) are. The value is
  not rounded. A NaN value fails the `>=` test and raises (`capital/invariant.py` L155-160, L232-233; for NaN the per-bucket guards, L2427-2443, do not fire). Evidence: the lines
  named.
- **P05-S057** | HISTORICAL, FACT | HISTORICAL: two texts of the module disagree on rounding in the guards: INV7 says
  the guards "round the field value too" (L32-33); `_guard_non_negative`'s docstring says "Do NOT round value before
  comparing: round(-0.014, 2) == -0.01 and -0.01 >= -0.01 would incorrectly pass a genuinely-negative value (FIX-005).
  Arithmetic noise (-1e-15) is handled by tolerance, not rounding" (L227-230). FACT: the code follows the function's
  docstring (L232). INV2's tolerance of 0.01 is only the default: every fund-manager call passes
  `_INVARIANT_TOLERANCE = 1.0` (P04-S005; L2439, L2453, L2464). Evidence: the lines named.

### 5.2 `_check_invariant` and what a violation does

- **P05-S058** | FACT | `_check_invariant(mutation_type, context_id)` (L2391-2471): (1) for each bucket, only when its
  availability, used or reserved is below −1.0, `assert_capital_invariant` with that bucket's three partitions,
  `cash_floor = _bucket_base(bucket)`, `realized_pnl_today = 0.0`, the bucket's name, the mutation type,
  `reservation_id = context_id` and tolerance 1.0 (L2427-2454); (2) always, the global call with the sums of the two
  buckets' partitions, `cash_floor = self._total`, `realized_pnl_today = 0.0`, bucket "global" and tolerance 1.0
  (L2455-2465). A `CapitalInvariantViolation` is logged by `log_exception` at CRITICAL (the class's severity) with the
  twelve fields as structured context (`core/exceptions.py` L101-116; `core/logger.py` L316-338) and re-raised
  (L2466-2471). Evidence: the lines named.
- **P05-S059** | FACT, INTERPRETATION | FACT (control flow): a per-bucket call is made only when one of its partitions is
  below −1.0, and its guards run before its equality, with the same tolerance, so the guard of that partition always
  raises first and the per-bucket equality against `_bucket_base` is never reached (the comment says so,
  L2421-2426). The global equality compares `round(Σ partitions, 2)` with `round(_total, 2)` within 1.0.
  INTERPRETATION: what the fund manager checks is (a) no partition of either bucket below −1.0, (b) no summed
  partition and no total below −1.0, and (c) available + reserved + used over both buckets within 1.0 of `_total`.
  With `realized_pnl_today = 0.0`, INV2's `min(0, P&L)` term is inert, so the module's P7a rule ("Losses count
  immediately; profits are ignored until T+1 settlement", L79) has no effect in this use: `_total` takes every net
  P&L, profit or loss, at once (P04-S087). Evidence: the lines named.
- **P05-S060** | INTERPRETATION | Consequences (arithmetic): the global guards sum the buckets, so intraday availability
  −0.80 and positional availability −0.80, each inside its bucket's −1.0 threshold, sum to −1.60 and fail as a global
  `NEGATIVE_MARGIN_AVAILABLE`; a `_total` below −1.0 always fails (`NEGATIVE_CASH_FLOOR`), whatever the partitions; a
  misplaced amount under 1.0 rupee (for example a wrong-bucket release that makes positional used −0.90) passes every
  test (the M-C3 comment's case, L2414-2421, below its threshold); and equal and opposite offsets between partitions
  that keep each partition at or above −1.0 are not seen. Evidence: L2427-2465; `capital/invariant.py` L154-205,
  L232-233.
- **P05-S061** | FACT | The call sites, with their mutation types and context IDs: "reserve" (rid, L616), "release"
  (rid, L677), "release_slm_buffer" (rid, L760), "TOP_UP" (rid, L873), "commit_to_used" (rid, L978),
  "restore_adopted_reservation" (rid, L1162), "release_used" (the symbol, L1331), "sync_from_broker" (the session ID,
  L1523) and "rehydrate" ("BL-1", L1879); `initialize` and `reset_daily_pnl` make no call (P04-S025). Evidence: grep
  for `_check_invariant(`.
- **P05-S062** | FACT, HISTORICAL | FACT: what a violation leads to, by caller: the lifecycle mutators capture it, call
  `_handle_invariant_violation` after the lock and re-raise (P04-S026); `commit_to_used` handles it in its BL-4
  handler (P04-S073); `sync_from_broker` publishes its events first (P05-S016); `rehydrate_from_open_trades` raises
  `CapitalStateInconsistent` (P05-S047). `_handle_invariant_violation` (L2473-2516) increments the telemetry counter of
  `fm.invariant_violation` (L2492); with a kill switch it calls `hard_kill(reason=f"capital_invariant_violated:
  {exc}", triggered_by="fund_manager._check_invariant")` in a `try` whose failure is logged CRITICAL (L2493-2503),
  without one it logs CRITICAL (L2504-2508); then it calls the critical callback in a `try` (L2509-2516), which
  `main.py` does not wire (P04-S020). Nothing is rolled back (P04-S026). HISTORICAL: the telemetry comment "a 3-balance
  invariant violation handled/escalated (IA-P6-06 — 0 ever, by design)" (L2490-2491), a runtime claim not examined
  here. Evidence: the lines named.
- **P05-S063** | INTERPRETATION | The kill reason carries only the exception's message (L2496): for a guard failure
  "Capital balance violation: NEGATIVE_<FIELD>: <value>", with no mutation type and no bucket; for an equality failure
  the mutation type and the two sides, with no bucket. The bucket and the context ID reach only the CRITICAL log's
  structured context (P05-S058), where a guard failure's mutation type has been replaced (P05-S056). Evidence: L2496;
  `capital/invariant.py` L190-192, L237-238.
- **P05-S064** | HISTORICAL, FACT | Legacy texts against the code: (a) FM19: "_check_invariant calls
  kill_switch.hard_kill BEFORE the existing on_critical_failure callback and BEFORE re-raising" (L51-59): FACT: since
  C.1 `_check_invariant` only logs and re-raises, and the kill runs in `_handle_invariant_violation` after the lock, as
  its own docstring says (L2401-2408, L2466-2471); (b) `CapitalInvariantViolation`'s docstring: "Caller must roll back
  the transaction and halt trading", with context kwargs "expected", "actual", "delta" and "operation"
  (`core/exceptions.py` L101-115): FACT: no caller rolls back (P04-S026) and the raised context is INV4's twelve fields
  (P05-S055); (c) `CapitalStateInconsistent`'s docstring lists "expected", "actual", "delta" and "anomalies"
  (`core/exceptions.py` L119-135): FACT: it is raised with `anomalies`, `replayed_trades` and `replayed_pnl_rows`
  (L1888-1893); (d) FM2's "Checked inside EVERY mutation before commit" (L12-13): checked after the ledger commit and
  the in-memory change (P04-S026). Evidence: the lines named.

## 6. The drift handler (`capital/drift_handler.py` in full) and the `CapitalDriftDetected` event

### 6.1 The event and its publishers

- **P05-S065** | FACT, HISTORICAL | FACT: `CapitalDriftDetected` (`core/events.py` L164-169) is a dataclass adding
  `expected`, `actual` and `delta` (floats, default 0.0) to `Event`'s `source_module` (required), `event_id`, `ts` and
  `payload` (L65-74). HISTORICAL: its docstring: "Broker capital deviates beyond reconciliation tolerance" (L166). The
  type is A01's (A01 M-11). Evidence: the lines named.
- **P05-S066** | FACT | Every non-test publisher (grep for `CapitalDriftDetected(`), at the interface:

| Publisher (file, lines) | `source_module` | `expected` | `actual` | `delta` | Unit, sign | When | Owner |
|---|---|---|---|---|---|---|---|
| `sync_from_broker`, FM9 (`capital/fund_manager.py` L1489-1494) | `fund_manager` | old total | new total | new − old | rupees, signed | at most once per process (09:15) | A09 |
| `sync_from_broker`, overflow (L1512-1517) | `fund_manager_bucket_overflow` | 0.0 | most negative availability | abs(gap) | rupees, not negative | with that sync | A09 |
| CHECK5 `POSITION_GREW` (`orders/order_reconciler.py` L2568-2573) | `order_reconciler` | local quantity | broker quantity | broker − local | shares, signed | at each detection that its alert backoff lets through (L2560-2562) | A12 |
| G3 (`orders/order_reconciler.py` L3914-3919) | `order_reconciler` | expected broker net | broker net | abs(actual − expected) | rupees, not negative | beyond its tolerance, when its alert throttle lets it through (L3898-3900) | A12 |
| check 7 (`orders/order_reconciler.py` L4048-4053) | `fund_manager_self_check` | record margin | chain `margin_delta` sum | margin − sum | rupees, signed | every cycle, one event per drifting reservation | A12 (meaning: this part) |

  Evidence: the lines named; grep (no other non-test construction of the event).
- **P05-S067** | FACT | A01 M-11's four meanings, as the code gives them (A01 keeps the type's record; this is the A09
  side): broker money against the local figure (FM9 compares totals; G3 compares an expected broker net), a most
  negative bucket availability against an expected 0.0 (overflow), share quantities (CHECK5), and a reservation's
  margin against its ledger chain (check 7). The sign conventions differ too: FM9, CHECK5 and check 7 publish a signed
  delta, the overflow event and G3 a non-negative one. The handler tells them apart only by `source_module`
  (P05-S069). Evidence: P05-S066.

### 6.2 The handler

- **P05-S068** | FACT | `CapitalDriftHandler(config, kill_switch=None, logger=None)` (`capital/drift_handler.py`
  L79-99) keeps the config, the kill switch and a logger, resolves three telemetry handles (`drift_handler`,
  `drift.soft_rung`, `drift.hard_rung`; L93-95) and sets `_consecutive_log_only_cycles = 0` (L99).
  `_ESCALATING_SOURCES` is {"fund_manager", "fund_manager_self_check", "fund_manager_bucket_overflow"} (L66-70); the
  tier names are NOISE, LOG_ONLY, SOFT, HARD and SOFT_ESCALATED (L72-76). `get_consecutive_cycles` (L103-109) has no
  non-test caller (grep). Wiring (A01's; interface): `main.py` builds it with `app_config.system.drift_handler`, the
  kill switch and a logger and subscribes `on_drift` without `async_dispatch` (L3853-3858). Evidence: the lines named.
- **P05-S069** | FACT | `on_drift(event)` (L111-128) calls `_handle` in a `try`; any exception is logged
  (`log_exception`, then ERROR `drift_handler.on_drift_failed` with the source and the delta) and not re-raised (DH6).
  `_compute_tier(drift_rs)` (L132-139): HARD if `drift_rs >= hard_kill_threshold_rs`, else SOFT if `>=
  soft_kill_threshold_rs`, else LOG_ONLY if `>= log_only_threshold_rs`, else NOISE: absolute rupee thresholds with
  inclusive lower bounds, relative to nothing. `_handle` (L141-193): telemetry (L144); `drift_rs = abs(event.delta)`
  (L145), so the sign is discarded; the tier (L146); a source outside the escalating set gets INFO "drift event from
  non-escalating source" with the tier and the fields, and the method returns with the counter untouched (L147-162);
  for an escalating source, a WARNING "escalating drift event with ~zero expected; possible publisher bug" when
  `abs(event.expected) < 1.0` (L166-175); then the counter: LOG_ONLY adds 1 and, once the count reaches
  `consecutive_cycles_before_escalate`, a WARNING and the tier SOFT_ESCALATED (L178-187); SOFT or HARD resets it to 0
  (L188-189); NOISE resets it to 0 (L190-191); then `_dispatch` (L193). Evidence: the lines named.
- **P05-S070** | FACT | `_dispatch(tier, event, drift_rs)` (L195-260): NOISE → DEBUG and return (L201-206); any other
  tier → CRITICAL "capital drift detected" with the tier, source, delta, expected, actual and counter (L208-219);
  LOG_ONLY → return (L221-222); no kill switch → CRITICAL "escalation not possible, operator intervention required"
  and return (L224-231); the reason text "capital drift <tier>: delta=Rs<drift_rs> (expected=..., actual=...,
  source=...)" (L233-237); HARD → telemetry and `kill_switch.hard_kill(reason, triggered_by="drift_handler")`
  (L239-246); SOFT or SOFT_ESCALATED → telemetry and `kill_switch.soft_kill(reason, triggered_by="drift_handler")`
  (L247-254); an exception from either is logged CRITICAL "drift_handler: kill_switch invocation failed" (L255-260).
  What the kill switch then does is A13's (`capital/kill_switch.py` L563 `soft_kill`, L690 `hard_kill`; interface).
  Evidence: the lines named.
- **P05-S071** | FACT, INTERPRETATION | FACT (the counter): it counts LOG_ONLY events, not cycles; the three escalating
  sources share it; a NOISE, SOFT or HARD event from any of them resets it; after an escalation it is not reset, so
  every further LOG_ONLY event from an escalating source is again SOFT_ESCALATED until a reset (L178-191); it is an
  instance field with no lock (L99). INTERPRETATION (arithmetic; committed 250, 1,000, 2,500 and 3): check 7 publishes
  one event per drifting reservation per cycle (P05-S066), so three reservations each 300 off escalate to a soft kill
  within one 15-second cycle, and one reservation 300 off escalates at its third cycle, about 45 s (the legacy
  decision record 11 gives the same figure, `docs/decisions/11_absolute_kill_ladder.md` L93); two reservations, one
  300 off and one 100 off, alternate LOG_ONLY and NOISE within each cycle and never escalate; FM9 alone, one event per
  process, can reach a count of 1 at most. Events reach the handler on the publisher's thread (the 09:15 thread, the
  reconciler's thread; P05-S016), so the unlocked counter can be touched from two threads; any effect of that is not
  established. The config's docstring speaks of "consecutive fund_manager events" (`core/config_loader.py`
  L1878-1881), DH4 of "Consecutive-cycle escalation" (L34-40). Evidence: the lines named.
- **P05-S072** | FACT, INTERPRETATION | A01 M-11's handed-off part, the zero-expected warning: FACT: the overflow event
  is built with `expected=0.0` (`capital/fund_manager.py` L1514), so the warning "escalating drift event with ~zero
  expected; possible publisher bug" (L166-175) is written for every overflow event, as A01 recorded. INTERPRETATION:
  it is also written for an FM9 event whose `expected`, the old total, is under 1.0 rupee in size, as after a boot
  seeded at 0.0 with no carry (P05-S019); for check 7, a record margin under 1.0 rupee would do the same. Evidence: the
  lines named; A01 AUDIT M-11.
- **P05-S073** | HISTORICAL, FACT | Legacy texts against the code (A01 M-11's handed-off part; A01 IC-52): DH1:
  "Today that's {"fund_manager"} -- the FM9 sync_from_broker publisher. Events from order_reconciler (G3
  CAPITAL_DRIFT, CHECK2 ORPHAN_ADOPTION, CHECK5 POSITION_GREW) are logged at INFO" (L15-24): FACT: the escalating set
  has three sources (L66-70), and no CHECK2 or ORPHAN_ADOPTION publisher of the event exists (the five sites of
  P05-S066); DH4: "Both escalating sources (fund_manager FM9 and fund_manager_self_check BL-3) share the same counter"
  (L37-40), two of the three; DH2 and the config's docstring (a) say the delta is emitted in rupees "by the escalating
  publisher" FM9 (L25-28; `core/config_loader.py` L1870-1872), one of three; `main.py`'s comment "Only
  fund_manager-sourced events trigger kill_switch escalation" (L3849-3852). The legacy decision record 11 lists the
  three sources (L181-182). Evidence: the lines named.
- **P05-S074** | FACT, INTERPRETATION, HISTORICAL | FACT and INTERPRETATION, per source at the committed thresholds:
  FM9: at most one event per process, tiered on |new − old| (P05-S017 to P05-S019); overflow: always with an invariant
  violation and so a hard kill (P05-S015); check 7: published beyond 50.0 at every cycle, NOISE below 250 (DEBUG
  only, and it resets the shared counter), LOG_ONLY from 250 with escalation after three LOG_ONLY events (P05-S071),
  SOFT from 1,000, HARD from 2,500 (P05-S041 for the replay-side cases);
  CHECK5 and G3: tiered and logged at INFO only, never a kill from the handler. HISTORICAL: decision record 11: "A
  single ≥₹1,000 sample soft-kills; a single ≥₹2,500 sample hard-kills" (L87-90), and two G3 events of 06-Jul with
  `expected=0.0`, `actual=10000.0` and `delta=10000.0`, logged at INFO, which the record calls "a seeding/startup
  artefact ... unresolved" (L119-130); runtime claims, not examined here. Evidence: the lines named.

### 6.3 Configuration, wiring and what the event leaves out

- **P05-S075** | FACT, HISTORICAL | FACT (A02's loader; committed values only): `DriftHandlerConfig`
  (`core/config_loader.py` L1865-1918; `extra="forbid"`, L1883) has `log_only_threshold_rs` 250.0,
  `soft_kill_threshold_rs` 1,000.0, `hard_kill_threshold_rs` 2,500.0 and `consecutive_cycles_before_escalate` 3 as
  defaults (L1884-1887); its validators require each threshold > 0 (L1889-1895), the cycle count ≥ 1 (L1897-1904)
  and log_only < soft_kill < hard_kill (L1906-1918); `SystemConfig.drift_handler` has no default, so the section is
  required (L2021). Committed: `config/system_config.yaml` L726-730, 250.0, 1000.0, 2500.0 and 3, equal to the
  defaults. `main.py` passes the whole object (L3853-3857), so the code-effective values are the committed ones;
  production-effective values: UNKNOWN / NOT ESTABLISHED. HISTORICAL: decision record 11 records that Rama kept the
  values on 28-Jul-2026 ("Option A, LEAVE AS-IS", L3, L21-25), as A01 C22 cites. Evidence: the lines named.
- **P05-S076** | FACT | Subscription order (A01's): the handler is built and subscribed at `main.py` L3853-3858, after
  `rehydrate_from_open_trades` (L2815) and before the startup reconcile (L3880) and the 09:15 thread (L4113); every
  publisher of the event runs after that point (the sync, P05-S020; the reconciler's checks from `reconcile_once()` at
  L3880 on), so no drift event of the running process is published before the handler is subscribed (A01 C29: no
  other event type is published before its subscription). The bus has no lock and dispatches on the exact type (A01
  C29 (d), (e)). Evidence: the lines named.
- **P05-S077** | FACT, INTERPRETATION | FACT: the event carries no reservation or trade ID, no bucket, no unit and no
  cause; check 7's reservation ID goes only to its ERROR log and its `ReconciliationAction` (`orders/order_reconciler.py`
  L4041-4045, L4060-4075); the handler's reason text names the tier, |delta|, expected, actual and source (P05-S070).
  INTERPRETATION: a kill triggered by the handler names a source and an amount; the reservation, trade or bucket behind
  it has to be found in the publishers' own logs. Evidence: the lines named.

## 7. The A03 storage contract used, and the configuration keys (committed values only)

- **P05-S078** | FACT | The store methods this part's code calls (A03's contract; interface), with their error
  behaviour: `transaction()` for the INSERT (P05-S024); `fetch_all` (Phase 2's rows, L1927-1936; the chain,
  L2012-2022) and `fetch_one` (`_commit_exists`, L2230-2234; the restore, L2259-2266), thin wrappers with no `try`
  that return rows, or `None` for no row (`core/state_store.py` L564-586); `get_all_open_trades` (P05-S035);
  `get_reservation_id_for_signal`, the latest RESERVE row by `ORDER BY ledger_id DESC LIMIT 1` (L1281-1298); and
  `get_daily_realized_net_pnl`, for rehydrate's log line only (L1896-1897). None of these calls is wrapped in a `try`
  in the fund manager: a database error propagates to the caller (the seed and rehydrate: `main.py`'s generic route,
  P05-S003, P05-S049; the sync: `main.py`'s `except`, P05-S022). The reconciler's check 7 calls
  `sum_fm_ledger_margin_delta` (no entry-type filter, 0.0 for a chain with no rows; `core/state_store.py`
  L1252-1278) and catches its error per reservation (`orders/order_reconciler.py` L4027-4034). Evidence: the lines
  named.
- **P05-S079** | FACT | The A03 schema used (interface): `fm_ledger` (`core/schema.sql` L518-542), with the
  eight-type CHECK (L521-524), the generated `date` (L541) and indexes on `ts`, `date`, `reservation_id` and
  `session_id` (L544-554); the replay's chain read filters on `reservation_id`, Phase 2 on `entry_type`, `ts` and
  `pnl_delta`; the trades and orders tables as at P05-S035. A03 Q-19 concerns the order of `get_day_opening_capital`'s
  INIT read (P05-S029, P05-S086). Evidence: the lines named.
- **P05-S080** | FACT | The configuration keys that reach this part (committed values; production-effective values
  UNKNOWN / NOT ESTABLISHED):

| Key (`config/system_config.yaml` line) | Committed | Loader rule (`core/config_loader.py`) | Reaches | Code-effective |
|---|---|---|---|---|
| `drift_handler.log_only_threshold_rs` (L727) | 250.0 | default 250.0; > 0; ordered (L1884, L1889-1895, L1906-1918) | the handler, through `main.py` L3853-3857 | 250.0 |
| `drift_handler.soft_kill_threshold_rs` (L728) | 1000.0 | default 1,000.0; as above (L1885) | as above | 1,000.0 |
| `drift_handler.hard_kill_threshold_rs` (L729) | 2500.0 | default 2,500.0; as above (L1886) | as above | 2,500.0 |
| `drift_handler.consecutive_cycles_before_escalate` (L730) | 3 | default 3; ≥ 1 (L1887, L1897-1904) | as above | 3 |
| `order_reconciler.capital_drift_tolerance` (L470) | 50.0 | required; ≥ 0.0 (L1009, L1068-1073) | the reconciler's config (`main.py` L3123, L3132; A12's); check 7's tolerance (`orders/order_reconciler.py` L4024) | 50.0 |
| `order_reconciler.poll_interval_sec` (L469) | 15 | required int (L1008) | the reconciler's config (A12's); the cadence of check 7 | 15 s |
| `capital.intraday_bucket_pct`, `capital.positional_bucket_pct` (L197-198) | 0.70, 0.30 | P04-S116 | the constructor (P04-S116) | 0.70 and 0.30: the INIT split (L478, L481) and `_bucket_base` (L2334-2335) |

  The fund manager reads no file itself (P04-S117); the drift handler reads only its config object. Evidence: the
  lines named.
- **P05-S081** | FACT, HISTORICAL | Constants with no key, used by this part: `_INVARIANT_TOLERANCE = 1.0` (L157; the
  overflow test, L1500-1501, and every `_check_invariant` call); the FM9 trigger, a literal 1.0 (L1488); the rounding
  to 2 dp of the equality (`capital/invariant.py` L185-186) and its default tolerance 0.01 (L49, never used by the
  fund manager); the zero-expected threshold 1.0 (`capital/drift_handler.py` L166); the escalating set (L66-70); and,
  in `main.py` (A01's), the 09:15 time (L994), the 30 s sleep step (L1010) and the notification threshold 1.0
  (L1022); the reconciler's 09:00 to 15:45 window is A12's (`orders/order_reconciler.py` L117-118). HISTORICAL: the
  legacy pending list asks for `_INVARIANT_TOLERANCE` to be made configurable (P04-S118). Evidence: the lines named.
- **P05-S082** | INTERPRETATION | Of the drift ladder, only the three thresholds and the count are configurable: which
  publishers can trigger a kill, the sync's trigger, the time of the sync and the invariant's tolerance are fixed in
  code (P05-S081); A01 IC-49 ("no fixed times" against the 09:15 time) is A01's and is not reopened. Evidence:
  P05-S080, P05-S081.

## 8. Inherited items: the A09 side in this part (facts only; IDs, owners, classifications, treatments and statuses unchanged)

- **P05-S083** | FACT | Item by item, what the record hands to A09 and where this part records the A09-side facts:

| Item (record) | What the record hands to A09 | A09-side facts in this part |
|---|---|---|
| A01 C22 | the drift ladder and the sync semantics; the seed-against-re-sync adjustment difference (Owner field) | the sync's formulas and its events (P05-S010 to P05-S016); no distinction between a deposit, a withdrawal or any other difference, direction ignored (P05-S017); a zero read (P05-S018) and the FIX-164 premise case (P05-S019); the caller (P05-S020) and `main.py`'s own figure (P05-S021); the adjustments agree in `_total` and differ per bucket (P05-S008); the opposite legacy readings of broker net (P05-S009); the ladder (P05-S069 to P05-S071, P05-S075). The history question (R16, A01-12) stays OPEN |
| A01 C27 | the fund manager's lock scope against the C.1 rule (Owner field: "A09 (the lock)") | the daily-loss callback inside `release_used`'s lock is recorded at P04-S096 (as corrected), P04-S126 and P04-S137, P04-S138 (added at the P04 check); this part: P05-S085 |
| A01 C29 | the drift handler (Owner field) | synchronous subscriber that swallows its own errors (P05-S016, P05-S068, P05-S069); subscribed before any drift publish (P05-S076); the only fund-manager publish before the subscriptions is the kill of a failed rehydrate (P05-S047) |
| A01 B-22 | the seed arithmetic and the re-sync (handoff row) | `compute_live_seed` and the call into `initialize` (P05-S003, P05-S004); the funds read (P05-S005, P05-S006); `_total` after boot (P05-S008); the readings of broker net (P05-S009); the identity of the seed's rows with Phase 2's (P05-S046) |
| A01 M-11 | the handler's zero-expected warning and DH1's text (handed-off part) | the event and its five publishers (P05-S065, P05-S066); the four meanings and two sign conventions (P05-S067); the warning on every overflow event, and on an FM9 event after a zero seed (P05-S072); DH1, DH2 and DH4 against the code (P05-S073) |
| A03 D-14 | the lock scope of the breach callback (Owner field) | P05-S084 |
| A03 Q-19 | the meaning of the INIT row (Owner field: "A09, A15 (meaning)") | the INIT row's fields and meaning (P05-S001, P05-S029); one INIT row per process start (P05-S086) |
| A03 Z-01 | the capital ledger's meaning and the replay (Owner field) | the reads that need old rows (P05-S032); a chain older than 365 days on an open trade: skipped with an anomaly, its close falls back (P05-S048) |
| A03 P-28 (replay side) | whether "active" reservations exclude released ones (the question is A09's) | the replay's fallback lookup is the latest RESERVE row for the signal, with no release test (P05-S037, P05-S050; P04-S125); the question is not answered here |
| A03 H-04 (ledger side) | the `fm_ledger` replay (Owner field) | the fund manager only appends (P05-S024, P05-S032); the write-ahead promise against what the replay re-applies (P05-S027) |
| A04 RD-06 | the consumers' decisions on a zero funds read (Owner field) | the seed (P05-S005, P05-S006); the sync (P05-S018, P05-S019); the history (A04-20) stays OPEN |
| A08 RT-11 | "a resumption on the monitor's thread before the startup reconcile would reserve capital" (A08 AUDIT, A09 handoff row) | the fund manager is initialized and rehydrated before the A08 threads start; replayed phantoms still hold margin then (P05-S052) |

  Open Issues context (statuses unchanged; no question asked or answered): A01-12 (C22; history OPEN) at P05-S017,
  P05-S019; A03-16 (H-04) at P05-S032; A03-44 (D-14) at P05-S084; A03-47 (Z-01) at P05-S032, P05-S048; A04-20 (RD-05,
  RD-06) at P05-S005, P05-S006. Evidence: A01 AUDIT C22, C27, C29, B-22, M-11 and its section 8; A03 AUDIT D-14, Q-19,
  Z-01, P-28 row, H-04; A04 AUDIT RD-06; A08 AUDIT RT-11 and its A09 handoff row; Open Issues Register entries named.
- **P05-S084** | FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED | A03 D-14, A09 side: FACT: the EOD sequence that the
  daily-loss callback runs inside `release_used`'s lock (P04-S096, P04-S126) includes step 5c,
  `self._store.checkpoint()` with no argument, its failure logged and the sequence continued
  (`orders/eod_squareoff.py` L499-510); A03 records that with no argument the FIX-088 guard never applies, and, as an
  INTERPRETATION of SQLite, that a TRUNCATE checkpoint can wait up to the 30-second busy timeout (A03 D-14).
  INTERPRETATION: on that route the fund manager's lock is held for the checkpoint's wait too, so other threads'
  reservations, commits, closes and snapshot reads wait with it (P04-S138 (added at the P04 check) for the EOD sequence's 2-second
  sleep). Whether a breach or a blocked checkpoint ever happened: UNKNOWN / NOT ESTABLISHED (P04-S134; A03 D-14).
  Evidence: the lines named; A03 AUDIT D-14.
- **P05-S085** | FACT | A01 C27, A09 side: the C.1 rule (act on a kill or publish only after the capital lock is
  released) is applied in this part by `sync_from_broker` (events and kill after the lock, P05-S016),
  `rehydrate_from_open_trades` (kill after the lock, P05-S047) and `_check_invariant` (raise only, P05-S058), and in
  P04 by every mutator's violation route and the BL-4 handler (P04-S026, P04-S074); the one fund-manager path where a
  kill-switch call and broker work run under the capital lock is the daily-loss callback inside `release_used`
  (P04-S096 as corrected, P04-S126, P04-S137, P04-S138 (added at the P04 check)), which A01 C27 hands to A09. Evidence: the statements named;
  A01 AUDIT C27.
- **P05-S086** | FACT, INTERPRETATION | A03 Q-19, A09 side: FACT: each process writes one INIT row when `main.py` calls
  `initialize` (`main.py` L2761); the H-4 guard stops a second call within a process (P04-S031); its `ts` is IST to the
  microsecond (P05-S025). INTERPRETATION: two INIT rows on one date are the normal result of a restart, and the first
  by `ts` is the earliest process's seed (in live mode, broker net minus that process's Σ, without the carry;
  P05-S029); two INIT rows with the same `ts` text would need two processes writing in the same microsecond. The
  tie-break question is A03's. Evidence: the lines named; A03 AUDIT Q-19.

## 9. UNKNOWNs and points for the AUDIT (no classification)

### 9.1 UNKNOWNs

- **P05-S087** | UNKNOWN / NOT ESTABLISHED | The production-effective values of the keys of section 7 (the drift
  thresholds and count, the reconciler's tolerance and cadence, the bucket split), and on which days production ran in
  live mode. Evidence: no runtime configuration was examined in this part.
- **P05-S088** | UNKNOWN / NOT ESTABLISHED | What the broker's equity `net` contains during the session: today's
  realized P&L or not, the margin blocked for open positions or not, the proceeds of a carried position sold today or
  not. The answer decides whether a mid-day restart leaves `_total` unchanged or moves it by Σ (P05-S009) and whether
  a mid-day restart with open intraday positions passes the end-of-replay check (P05-S044). Evidence: the two
  opposite legacy readings (P05-S009); A04 RD-06 (the broker's field definitions not established).
- **P05-S089** | UNKNOWN / NOT ESTABLISHED | Whether any boot was seeded with 0.0 (a pre-market zero or an adapter
  default), and whether any 09:15 sync produced a drift event or a kill. The only hints are HISTORICAL: decision
  record 11's count of no escalating-source events in about 22 trading days and its two G3 events of 06-Jul with
  `expected=0.0` (P05-S019, P05-S074). Evidence: code and legacy records only.
- **P05-S090** | UNKNOWN / NOT ESTABLISHED | Whether any boot ended with `CapitalStateInconsistent` and exit 3, and
  from which cause (a top-up offset, an intraday position at a mid-day restart, a negative seed); the CRITICAL line
  `capital_state_inconsistent` and the kill switch's state would show it. Evidence: P05-S040, P05-S044, P05-S047.
- **P05-S091** | UNKNOWN / NOT ESTABLISHED | The contents of `fm_ledger` and `orders` that the replay depends on:
  chains with TOP_UP or RELEASE rows on OPEN or PARTIAL trades, RESERVE-only chains of open trades, trades with two
  ENTRY rows, partial closes followed by a restart, chains older than 365 days on open trades. Evidence: P05-S036,
  P05-S040 to P05-S042, P05-S048; no database was examined.
- **P05-S092** | UNKNOWN / NOT ESTABLISHED | Whether check 7 ever published (its ERROR line `BL-3
  CAPITAL_ACCOUNTING_DRIFT`), whether the drift handler ever called the kill switch (`triggered_by="drift_handler"`),
  and whether a bucket overflow or an invariant violation ever occurred; the telemetry comments' "0 ever, by design"
  are HISTORICAL runtime claims (P05-S015, P05-S062). Evidence: code only.

### 9.2 Points for the AUDIT

Pointers only: each names what the AUDIT may examine and the statements that hold the facts; no point is classified
here, and points in other topics' files are listed for their owners.

| Point | What the AUDIT may examine | Statements | Owner of the code |
|---|---|---|---|
| 1 | The live seed and the meaning of broker net: two legacy readings that cannot both hold; under one of them a mid-day restart moves `_total` by the day's realized P&L (up on a loss day) | P05-S003, P05-S004, P05-S008, P05-S009, P05-S088 | A09 (seed arithmetic, B-22); A01 (call site); A12 (G3's text); A04 (the field) |
| 2 | A zero funds read: no guard at the seed or at the sync; at the sync a zero, or the FIX-164 premise case of a zero boot read, reaches the HARD tier; G3 has a zero guard the sync lacks | P05-S005, P05-S006, P05-S018, P05-S019; P05-S002 (corrected at check), P05-S093 (added at check) | A09; A04 (RD-06; A04-20 history OPEN); A01 (thread); A12 (G3) |
| 3 | The drift ladder on the sync's delta: single-sample, absolute, sign discarded, no distinction between a deposit, a withdrawal, a charge or a default | P05-S014, P05-S017, P05-S069, P05-S075 | A09; A13 (kill effects); A01 C22 (A01-12 history OPEN) |
| 4 | `main.py`'s 09:15 message and log use a delta that differs from the fund manager's by the carry | P05-S021 | A01 (message); A09 (carry) |
| 5 | The intraday bucket at a mid-day restart: the carry forced to 0.0 and the end-of-replay guard; the "fail-safe" comment against a boot failure | P05-S043, P05-S044 | A09 |
| 6 | The TOP_UP row skipped by the replay while the COMMIT excess includes it (from P04 point 1) | P05-S040; P04-S062 | A09 |
| 7 | Replayed live records (RESERVE-only chains) against check 7's chain sum: a TOP_UP or a RELEASE in the chain becomes a drift event, up to a hard kill | P05-S041; P04-S140 (added at the P04 check) | A09; A12 (check 7, recovery gates) |
| 8 | Partial closes invisible to the replay; the released slice back in `used` until the process ends | P05-S042, P05-S045 | A09; A12 (CHECK4) |
| 9 | The open-trade read's join: a trade with two ENTRY rows replayed twice | P05-S035, P05-S036 | A03 (query); A10 (ENTRY rows); A09 (replay) |
| 10 | Anomalies never stop the boot; a skipped trade's later close deducts margin `used` does not hold; retention of old chains | P05-S047, P05-S048, P05-S032; P05-S094 (added at check) | A09; A03 (retention, H-04, Z-01) |
| 11 | The write-ahead promise against what the replay re-applies; no row for the carry, Phase 2, the replay or the restore; the INIT row's meaning; the readers that take INIT, the latest row or the maximum `balance_after` as capital | P05-S001, P05-S027, P05-S028, P05-S029, P05-S086 | A09; A15, script owners (readers); A03 (Q-19) |
| 12 | The invariant: per-bucket equality unreachable; global guards sum the buckets; P7a inert; tolerance 1.0 against the module's 0.01; INV7 against the guard's docstring; the mutation type dropped from guard failures; the kill reason without bucket or mutation | P05-S056, P05-S057, P05-S059, P05-S060, P05-S063 | A09 |
| 13 | Legacy texts against code: the sync's docstring ("NOT net of positions") against its body ("CASH"); the SYNC row's purpose; FM9; FM18; FM19; the rehydrate docstring on buckets; the replay docstring on RELEASE_USED; the exception docstrings; DH1, DH2, DH4; `main.py`'s escalation comment | P05-S010, P05-S023, P05-S033, P05-S039, P05-S064, P05-S073 | A09; A01 (exceptions, `main.py` comment) |
| 14 | The overflow event always comes with an invariant violation (its tier changes little); the zero-expected warning on every overflow event | P05-S015, P05-S072 | A09 |
| 15 | The DH4 counter: events, not cycles; shared by three sources; reset by a NOISE event from any; not reset after an escalation; no lock | P05-S071 | A09 |
| 16 | The event's payload: no reservation, trade, bucket, unit or cause; five publishers with four meanings and two sign conventions | P05-S066, P05-S067, P05-S077 | A01 (type, M-11); A09 (handler, fund-manager publishers); A12 (reconciler publishers) |
| 17 | Exceptions other than the invariant's in the replay take the generic boot route; a second COMMIT row would raise `KeyError` | P05-S049 | A09; A01 (boot route) |
| 18 | The carry fields kept after a carried position closes, and their readers (the sync's bases, the snapshot, G3's CHECK 2) | P05-S043, P05-S013 | A09; A12 (G3) |
| 19 | The boot message and banner show the seed, not the total after rehydrate | P05-S007 | A01 |
| 20 | Unused code: `compute_tradable_balance`; `get_consecutive_cycles` (no non-test caller); `_guard_non_negative`'s unused parameter | P05-S054, P05-S056, P05-S068 | A09 |
| 21 | The boot order around the A08 threads, the startup reconcile and the replayed phantoms (A08 RT-11, A09 side) | P05-S052 | A01 (order); A08 (monitor) |
| 22 | The lock held through the EOD checkpoint on the daily-loss route (A03 D-14, A09 side) | P05-S084, P05-S085; P04-S096, P04-S126 | A09 (lock); A12 (EOD); A03 (checkpoint) |

## 10. Statements added at check

The checker's omissions (O-01 to O-03), each added as a new statement numbered after the last. The
check asked six points of section 9.2 to carry its results (points 1, 2, 9, 10, 11 and 14): the corrected statements
P05-S008, P05-S006, P05-S036, P05-S029 and P05-S015 are already cited there; P05-S002 and P05-S093 are added to point
2 and P05-S094 to point 10.

- **P05-S093** | FACT, INTERPRETATION | (added at check, O-01) (malformed funds data; adds to P05-S005, P05-S006 and P05-S018) FACT: the adapter defaults only absent data:
  data that is present but malformed raises. `float(equity.get("net", 0.0))` raises `TypeError` for `None` and
  `ValueError` for a non-numeric string (`broker/zerodha_adapter.py` L1520), and `.get("cash", ...)` or
  `.get("debits", ...)` on an `available` or `utilised` value that is not a dictionary raises `AttributeError`
  (L1521-1522; A04 RD-06 records the `None` case as RD-04). These lines are outside the translating `try`
  (L1510-1513), so the exception is a plain Python error. As the code treats it: at the seed, `compute_live_seed`
  (`main.py` L2074-2078) and its call (L2758-2760) have no `try`, so the boot ends before `initialize`, with no INIT
  row, by the module handler (CRITICAL `unexpected_error`, exit 2; `main.py` L4291-4293); at 09:15 the thread logs
  ERROR and ends with no sync and no retry (L1013-1016, L1035-1036); in the reconciler, G3's read catches only
  `BrokerTimeoutError` and `BrokerAuthError` (`orders/order_reconciler.py` L3790-3799) and G3 is called without a
  `try` (L1019), so the cycle ends before check 7 (L652-654; A12's). INTERPRETATION: the code yields three outcomes: a
  valid zero (0.0), an absent field or a non-dictionary response (0.0, indistinguishable from the valid zero), and a
  present but malformed value (an exception). Whether any occurred: UNKNOWN / NOT ESTABLISHED (A04 RD-06; A04-20's
  history stays OPEN and is not asked). Evidence: the lines named.
- **P05-S094** | FACT, INTERPRETATION, HISTORICAL | (added at check, O-02) (rehydration: trades in EXITING; adds to P05-S027 and P05-S048) FACT: `get_all_open_trades`
  selects OPEN and PARTIAL only (`core/state_store.py` L1463), so a trade in EXITING at the restart is not replayed.
  INTERPRETATION: after the restart its committed margin is in neither `used` nor, for a positional trade, the carry
  and `_total`. FACT: EXITING is written by the kill switch's flatten while a MARKET exit is in flight
  (`core/schema.sql` L152-157; `capital/kill_switch.py` L1521-1543, from OPEN, PARTIAL or PENDING_FILL, L93), by the
  recovery path (`core/state_store.py` L1583 onwards, `mark_recovery_trade_exiting`) and by the placer
  (`orders/order_placer.py` L3824); A13's, A12's and A10's. The reconciler resolves a trade EXITING longer than
  `stuck_exiting_timeout_minutes` (committed 30, `config/system_config.yaml` L474; `orders/order_reconciler.py`
  L1500-1550): flat at the broker → CHECK1 (`_check1_manual_close`, `release_used` at L1366), which deducts the
  committed margin from a `used` that does not hold it after a restart (P05-S048's mechanism: below −1.0 the
  per-bucket guard and a hard kill, or a silent take from other trades' margin in the bucket); still held → EXITING →
  OPEN with "Capital is left as-is: a live position legitimately holds its margin" (L1553-1559), which after a restart
  holds none, so its later close takes the same route. HISTORICAL: the docstrings name a 19-Jun incident of a process
  death mid-exit (`orders/order_reconciler.py` L1506-1508; `core/state_store.py` L1476-1479; runtime claims, not
  examined). Whether a restart with an EXITING trade occurred: UNKNOWN / NOT ESTABLISHED. The routes are A12's
  (resolution) and A13's (the status write); the capital effect is A09's. Evidence: the lines named.
- **P05-S095** | FACT, HISTORICAL | (added at check, O-03) (pointer, A13's; adds to P05-S047 and P05-S090) FACT: the hard kill that a failed replay calls is persisted
  (`capital/kill_switch.py` L727, `_persist_state(KillState.HARD_KILL, ...)`), and the boot clears only kills of a
  previous calendar day (`clear_stale_state`, L315-323; called at `main.py` L2260). So a boot that ends with
  `CapitalStateInconsistent` leaves a HARD_KILL in place for the rest of that day; what a later same-day boot does with
  it is A13's. HISTORICAL: decision record 11 L80-83 ("Same-day kills deliberately persist within the day"). Evidence:
  the lines named.

Added in the independent check (Claude, 01-Dec-2026): facts that the part's check noted on confirmed statements and that
no evidence statement held, each added as a new statement numbered after the last, marked "(added at check)" and naming
the statement it adds to.

- **P05-S096** | FACT | (added at check) (the 09:15 test at the thread's start; adds to P05-S020) The 09:15 test runs
  when the thread starts (`main.py` L997, L1004-1007), late in the boot (L4113), so a process that began before 09:15
  but reaches L4113 after it skips the sync ("started after 09:15, skipping re-sync"). Evidence: the lines named.
- **P05-S097** | INTERPRETATION, HISTORICAL, UNKNOWN / NOT ESTABLISHED | (added at check) (the 41 % threshold; adds to
  P05-S044) The 41 % example assumes that the broker blocks exactly the fund manager's margin; the G3 docstring itself
  records the broker's MIS margin as per instrument and marked to market (`orders/order_reconciler.py` L3739-3741), so
  the exact threshold is UNKNOWN / NOT ESTABLISHED as well. Evidence: the lines named.
- **P05-S098** | FACT | (added at check) (the boot route's log; adds to P05-S040) `main.py` L2823 logs `exc_info=True`
  without the exception's context, so on this route the anomaly list is not logged at all. Evidence: the lines named.
- **P05-S099** | FACT | (added at check) (the reconciler's two sources; adds to P05-S067) CHECK5 and G3 both publish
  `source_module="order_reconciler"` (`orders/order_reconciler.py` L2569, L3915), so the handler cannot tell those two
  apart even by source; among the three escalating sources it applies one rule. Evidence: the lines named.
- **P05-S100** | INTERPRETATION | (added at check) (the shared counter; adds to P05-S017) "counted once" assumes that
  the shared counter is not already at 2 from check-7 LOG_ONLY events, which would make a LOG_ONLY 09:15 event
  SOFT_ESCALATED (P05-S071). Evidence: P05-S017 and P05-S071.
- **P05-S101** | FACT | (added at check) (the generic boot route; adds to P05-S003 and P05-S049) An uncaught exception
  leaves `_main_locked` through `main()`'s `finally` (`main.py` L2187-2190) to the module handlers: a
  `TradingSystemError` exits 1 (L4288-4290), any other exception 2 (L4291-4293). Evidence: the lines named.
