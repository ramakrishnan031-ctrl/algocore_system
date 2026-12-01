# A09 P05 — Fund manager: ledger, rehydration, invariant, drift and broker sync — DRAFT

Helper working file under the D-44 working method; not a project record. Part P05 of Phase 1 topic A09 (entry price,
R:R, sizing, risk and capital allocation).

| Field | Entry |
|---|---|
| Part and role | P05 (the fund manager's start-up seed and `initialize` at the interface, `sync_from_broker`, the `fm_ledger` writes, the start-up replay and restart recovery, the capital invariant in `capital/fund_manager.py` and `capital/invariant.py`, the drift handler and the `CapitalDriftDetected` event); DRAFT helper. The checker writes `A09_P05_CHECK.md`; Claude assembles and checks. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone, read with Read, grep, sed and awk only; nothing run, imported, tested or installed; no endpoint contacted. |
| Governing | D-44 (P1, P2, P4, P5 and the working method); Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID; the P05 brief. |
| Scope boundary | Part P04 covers the lifecycle methods (reserve, release, top-up, commit, adopted-entry methods, `release_used`, counts, snapshot, MTM, daily reset) and is cross-referenced by statement ID, not repeated. Where `A09_P04_CHECK.md` corrects a P04 statement, the CHECK governs. Callers' sequencing stays with their topics (D-44 P5): `main.py` (A01), the reconciler (A12), the kill switch (A13), the adapter (A04). |
| Started | 01-Dec-2026 14:25 IST |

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
- Checked parts used for context (the CHECK governs where it corrects): P01 to P04 (`A09_P0n_CHECK.md`).
  Cross-references name their statement IDs; "P04 CHECK O-0n" names an omission recorded by the P04 checker.

## 1. `initialize` and the start-up seed (interface)

- **P05-S001** | FACT, INTERPRETATION | FACT: `initialize(broker_balance)` (L445-495) is recorded at P04-S031 (H-4
  guard, INIT row before the in-memory change, both carries zeroed, no validation, no invariant call). Its INIT row
  carries `amount = broker_balance`, `bucket = "both"`, `balance_before = 0.0`, `balance_after = broker_balance`,
  reason `initialize with broker_balance=<b>` (the float's default text), no signal or reservation ID, and
  `margin_delta` and `pnl_delta` 0.0 (L466-476). INTERPRETATION: the row records the seed. The in-memory `_total`
  equals the seed only until `rehydrate_from_open_trades` adds the positional carry and today's realized P&L, which
  it does without writing any row (P05-S034, P05-S036), so after every boot with a carry or a realized P&L the INIT
  row's `balance_after` is not the total the process trades on. Evidence: the lines named; L1767-1893 contain no
  `_write_ledger` call.
- **P05-S002** | FACT, INTERPRETATION | FACT: `initialize` accepts any number: zero, negative or non-finite (no test of
  the value in L456-488). At boot `rehydrate_from_open_trades` always follows (`main.py` L2815) and always ends with
  one invariant check (L1878-1883). INTERPRETATION (arithmetic): a seed of 0.0 with no open trade passes that check
  (every partition 0.0) and every later `reserve` fails as insufficient capital (P04-S036 step 8) without any kill; a
  negative seed makes both availabilities negative (0.70 and 0.30 of it), and once one is below −1.0 (a seed below
  about −1.43, through the intraday share) the per-bucket guard fails at the end of the replay: hard kill, then
  `CapitalStateInconsistent` and exit 3 (P05-S040, P05-S052). A non-finite seed reaches `_write_ledger` unchanged;
  how SQLite stores it in the `REAL NOT NULL` `balance_after` column is A03's and not examined here. Evidence:
  L456-488, L1878-1893; `main.py` L2761, L2815-2825.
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
  available, used, ts)` (L201-206). In paper mode it returns the paper capital (L1493-1506). In live mode it calls
  `kite.margins(segment="equity")` and raises a translated error if the call fails (L1510-1513); otherwise `equity =
  raw if isinstance(raw, dict) else {}` and `net = float(equity.get("net", 0.0))` (L1518-1520). A valid zero, a
  response that is not a dictionary and a dictionary without `net` all give `net == 0.0`, with no marker; only the
  INFO line `get_margins call_end` records the value (L1526-1530). Evidence: the lines named; A04 AUDIT RD-06.
- **P05-S006** | INTERPRETATION | At the seed the fund manager cannot tell a zero the broker reported from a zero the
  adapter defaulted: `compute_live_seed` passes either on, minus Σ, and `initialize` accepts it (P05-S002). With no
  open trade the result is a zero-capital session in which every reservation fails, with no kill; with open trades
  the outcome depends on the bucket: positional trades are offset by the carry and pass the end-of-replay check,
  intraday trades put the intraday availability below zero and stop the boot (P05-S040). An exception from the broker
  call is not caught at the call site (A01 S-27: "the live seed is a broker call outside any try"), so it leaves
  `_main_locked` by A01's generic route. A04-20's history stays OPEN; this statement records code only. Evidence:
  P05-S002 to P05-S005.
- **P05-S007** | FACT, INTERPRETATION | FACT: the boot's "System Active" INFO message prints `Capital: ₹<seed>`
  (`main.py` L4191-4200) and the welcome banner receives the same value (L4209). INTERPRETATION: on a day with a
  positional carry, or after a mid-day restart with a realized P&L, that figure differs from the fund manager's total
  after rehydrate (P05-S008); the message is A01's. Evidence: the lines named.
- **P05-S008** | FACT, INTERPRETATION | FACT (formulas): the boot gives `_total` = (net_boot − Σ) + C + Σ, where C is
  the positional carry that rehydrate adds (L1832-1837) and Σ the P&L that Phase 2 adds back row by row (L1864-1872),
  so `_total` = net_boot + C after every live boot, whatever Σ is; the 09:15 `sync_from_broker(net_0915)` sets
  `_total` = net_0915 + C (L1430-1431; the intraday carry is always 0.0, L1831). INTERPRETATION: the seed's Σ
  adjustment cancels in `_total`, so both routes leave `_total` equal to broker net plus the positional carry; the FM9
  delta at 09:15 is net_0915 − net_boot plus any change made to `_total` between the two reads (the net P&L of
  closes, none expected before the market opens). The two adjustments that A01 C22 hands to A09 therefore agree in
  `_total`; they differ per bucket, because Phase 2 credits each row's P&L to that row's bucket while the seed's
  subtraction is split 70/30, and because the sync re-splits availability from `_bucket_base` (P05-S013). The sync
  runs only after a start before 09:15 (P05-S020), when Σ is normally 0. Evidence: the lines named; A01 STUDY C22.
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

<!-- END OF SECTION 1 -->

<!-- DRAFT-END -->
