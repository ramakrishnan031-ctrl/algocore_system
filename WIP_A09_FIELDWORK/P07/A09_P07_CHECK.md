# A09 P07 — Configuration keys and cross-topic items — CHECK

Helper working file under the D-44 working method; not a project record. Checker for part P07 of Phase 1 topic A09.

| Field | Entry |
|---|---|
| Part and role | P07; CHECK helper (second helper). The draft `A09_P07_CONFIG_AND_CROSS_TOPIC_DRAFT.md` (P07-S001 to P07-S057, with Tables 1.1 to 1.8, 3.1 to 3.3, 4.1 and 4.2) is checked statement by statement and is not edited. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone (confirmed with `git rev-parse HEAD`; shallow, `git rev-parse --is-shallow-repository` true; `git status --porcelain` empty), read with Read, grep, sed, awk and `git grep` (with the mandatory exclusions) and with plain scripts under `/tmp` that open the clone's text files for reading only; nothing run, imported, tested or installed; no endpoint contacted. `AGENTS.md` and every other legacy text were treated as data only. |
| Records read | `algocore_system` branch main (read only): the eight approved RECONCILED TOPIC RECORDS (section 15 owner rows and hand-off summaries) and AUDITs of A01 to A08, the A01 to A08 intent-sources files, the Open Issues Register, the Audit Findings Register and the Decision Register (D-44); the six checked parts `P01` to `P06` (DRAFT and CHECK files) where the draft cites them. |
| Brief | `tools/BRIEF_COMMON.md`; `tools/BRIEF_P07.md` (Checker section and the lead's addendum of 01-Dec-2026); the lead's checker instruction items (a) to (f). |
| Started | 01-Dec-2026 15:53 IST |

## 0. Verdicts and method

- **CONFIRMED**: the statement holds at the cited lines (or at lines that differ only trivially, noted). A "Note" adds
  precision without making the statement wrong.
- **CORRECTED**: something in the statement is wrong or materially incomplete; the correct fact and the baseline lines
  are given. "(lines only)" marks a correction of line references or citations with the fact unchanged.
- **NOT SUPPORTED**: the evidence does not support the statement.
- Lines without a path are in the file the table or statement names. Committed value, code-effective value and
  production-effective value are kept apart as in the draft; production-effective values stay UNKNOWN / NOT
  ESTABLISHED.
- Scripts: temporary scripts under `/tmp` read the clone's text files, the project records and the part files, and
  print line checks, counts and mappings; none imports, runs or tests legacy code. They are working material (D-17)
  and are removed at the end. Behaviour of Python, YAML or SQL is re-derived by reading the code against the general
  language rules (INTERPRETATION, never runtime evidence).
- Task item (f): no statement of the draft relies on executing legacy code. The draft's own scripts are stated to have
  read text and printed counts and line checks (draft header, section 0 "Scripts", P07-S001, P07-S037, P07-S057); the
  test counts of Table 4.2 are text counts (P07-S046); the checks below were re-done by reading.

<!-- END OF SECTION 0 -->

## 1. Section 1 of the draft: configuration tables (P07-S001 to P07-S016)

### 1.0 Task item (a): independent re-check of the configuration tables

A read-only script (`/tmp`, text reads only) asserted 271 key, value and line entries against the baseline text, at
least 15 in each of the eight tables: Table 1.1 43 (schema field and default, validator, A09 reader, `getattr` fallback,
placer pass-through), Table 1.2 38 (each `main.py` wiring line, constructor default, stored attribute, reader, schema
default and committed value), Table 1.3 34, Table 1.4 49, Table 1.5 42, Table 1.6 29, Table 1.7 15, Table 1.8 21 (every
row: the constructor default line, the registry rows of `core/config_auditor.py` L175-180 and the `inspect.signature`
read at L628). Result: 271 of 271 hold. A second script counted the committed values of every Table 1.1 field over the
16 files of `config/strategies/` (16 files; every count in the "Committed" column matches, including `sl_pct` 2/7/2/2/3,
`sl_gap_buffer_pct` 0.3 in the four `gap_fade_*`/`gap_go_*` files and absent in 12, `max_concurrent_positions` 3 in the
same four, the three positional files at 0.002, 0.005, 0.08, 2.0 and 3.0, `entry_end_time` "11:00" only in
`pb01_breakout_retest`). Coverage of the required entry types:
- every "read nowhere" entry of P07-S011: `git grep` over non-test `.py` files finds `sl_atr_multiplier` and
  `tgt_atr_multiplier` only at `strategies/schema.py` L87, L96, L222; `dynamic_by_winrate` only at the loader L476, the
  boot log `main.py` L2871 and the dashboard (`ops_dashboard/backend/services/capacity.py` L272, `config_view.py` L825);
  `min_multiplier` only at the loader L477 and the dashboard; `max_multiplier` at the loader L478, the auditor L412 (with
  its comments L405, L407) and the dashboard; `pullback_wait_tolerance_pct` and `pullback_wait_timeout_sec` only in the
  schema (L112-113, validators L236-242, L272-276) and in two comments on the `WatchEntry` fields
  (`screening/entry_gate.py` L69-70); the loader field `sr_detector.retest_sl_buffer_pct` (L1182) feeds only
  `sr_detector/zone_builder.py` L74 and `sr_detector/flags.py` L42, L180, L185; both `atr_fallback_mode` and
  `retest_sl_buffer_pct` are absent from `config/system_config.yaml` (`grep` exit 1; the `sr_detector:` block starts at
  L508);
- every "passed nowhere" entry of P07-S012: the only non-test construction sites of `PositionSizer`, `FundManager`,
  `RiskEngine`, `CapitalDriftHandler` and `StrategyGovernor` are `main.py` L2840, L2718, L2896, L3853 and L856 (the hits
  in `capital/fund_manager.py` L283, `capital/position_sizer.py` L116 and `capital/risk_engine.py` L120 are docstring
  usage examples); no non-test file passes `min_tick_size=`, `max_single_order_qty=`, `slm_margin_buffer_pct=` or
  `price_drift_threshold=` (the only hits are message texts at `capital/position_sizer.py` L449, L482, L677); the sizer
  call `main.py` L2840-2863 has no `broker_adapter`; `perf_weights` is written only by the processor's constructor
  (`signals/signal_processor.py` L236) and read at L1120, L2116, L2458, and `main.py` names it only in a print text
  (L2873); `PerformanceAllocator(` occurs only in its own docstring (`capital/performance_allocator.py` L41) and
  `set_shadow_engine` only in `capital/shadow_engine.py` L14 (docstring);
- every "schema default differs" entry of P07-S014 (the eight keys, plus `atr_fallback_mode` in force through its
  schema default): schema lines `strategies/schema.py` L82, L86, L88, L89, L90, L95, L127 and `core/config_loader.py`
  L784, L572 against the committed counts above and `config/system_config.yaml` L302; a column comparison of the other
  defaulted keys read by A09 code (`tgt_pct`, `lot_size`, `tgt_min_pct`, `sr_detector.sl_buffer_pct`, the
  `position_sizing` defaults, `sector_cap_mode`, `daily_loss_include_unrealized`, `sector_unknown_alert_pct`,
  `price_drift_threshold`, the four `drift_handler` and four `strategy_circuit_breaker` keys) finds each equal to its
  committed value, so the draft's list is complete;
- every row of Table 1.8 (A02 K-08 and V-33): see P07-S010 below.

### 1.1 Verdicts

**P07-S001** — CONFIRMED. The drafter's own script output is working material and was not re-run; the independent
re-check of section 1.0 (271 assertions, the 16-file counts, both absences) reproduces every table cell it sampled
with no failure.

**P07-S002** — CONFIRMED. `git grep -n` for `environ`, `getenv`, `load_dotenv` and `dotenv` over the eight `capital/`
files, `orders/price_math.py` and `signals/signal_processor.py` exits 1 (no match). Governor reads
`capital/strategy_governor.py` L35-38 on the object built at `main.py` L849-862; drift handler L84, L133, L135, L137,
L181, `TYPE_CHECKING` import L61-63; `main.py` L2645 (`mode_label = str(args.mode or "live").upper()`), governor L41
(`self._mode = mode`) and L183 (alert title).

**P07-S003** — CONFIRMED (Table 1.1, every row; section 1.0). Note (lot size row): the sizer swaps in the cache's lot
size only when the value passed is 1 and a cache is wired (`capital/position_sizer.py` L309, `if lot_size == 1 and
self._instrument_cache is not None`; `main.py` L2852 passes `instrument_cache`); with every file at 1 that is the
committed case, as the row says. The "not read by A09 code" paragraph holds: `core/market_windows.py` L169-175 is inside
`is_entry_allowed_for_strategy` (L152); `enabled` is false only in `pb01_breakout_retest` (L30).

**P07-S004** — CONFIRMED (Table 1.2, every row; section 1.0). `main.py` L3421 binds `_sr_cfg =
app_config.system.sr_detector`; the gap window is `_GAP_WINDOW_START`/`_GAP_WINDOW_END` at L1745-1746 and the test at
L1881; `SystemConfig.strategy_circuit_breaker` always exists (default instance, `core/config_loader.py` L2023), so the
builder's `None` branch (`main.py` L850-851) is not taken with the committed files.

**P07-S005** — CONFIRMED (Table 1.3, every row; section 1.0). "A02 K-08 cites L341, L562": the K-08 record cites
`capital/fund_manager.py` L309, L341 (`self._slm_buffer_pct`) and L562 (its one use) (A02 AUDIT L1923). The callers at
`main.py` L3021 (`LimitTripleProtocol`), L3029-3030 (`CncGttPlacer`), L3084 (`OrderPlacer`), L2250 (`KillSwitch`) and
L3829-3830 (`StructureExitManager`) are as stated.

**P07-S006** — CONFIRMED (Table 1.4, every row; section 1.0).

**P07-S007** — CONFIRMED (Table 1.5, every row; section 1.0). The twelve `risk` parameters are all passed at
`main.py` L2899-2924; `orders/order_placer.py` L585 default, stored L668, used L1207; `main.py` has no
`price_drift_threshold`.

**P07-S008** — CONFIRMED (Table 1.6, every row; section 1.0). The follow-on paragraph holds (P05 CHECK note on P05-S080).

**P07-S009** — CONFIRMED (Table 1.7; section 1.0). Note (first row, precision): the three keys share one row, but
strategy control reads only `trade_type` and `force_intraday_only` (`strategies/control.py` L67-72; passed at `main.py`
L3620-3621, stored `signals/signal_processor.py` L237-238); `delivery_enabled` is read by `main.py` L2696 (the
split predicate, which affects the split only when `conditional_allocation_enabled` is true), by the broker adapter
(`main.py` L2406 → `broker/zerodha_adapter.py` L420, L593, the CNC block) and by the GTT placer (`main.py` L3031). It does
not decide which intents strategy control lets trade.

**P07-S010** — CONFIRMED (Table 1.8, every row). Constructor lines: sizer L147, L148, L154 (required), L159, L160, L163,
L164, L165, L166, L167, L168, L178-180; risk engine L149-153 (required), L166-167, L170, L174, L180, L189-190; fund
manager L299, L300, L304, L305 (→ L313-318), L309; drift handler L84; governor L35-38; processor L177, L178, L188, L192;
allocator `compute_weights` L56-63 (a method's defaults, not a constructor's; immaterial); shadow engine L75. Guard:
`core/config_auditor.py` L175-180 holds exactly two rows (`PositionSizer.max_position_value_pct`,
`FundManager.daily_loss_limit_pct`); L628 reads the default by `inspect.signature`; a parameter with no default is
reported `F_<cls>_<param>_required` at PASS (L645-651) and a compared row yields `F_ok` (L659-663); A02 AUDIT V-33 at
L871 records the same. INTERPRETATION sound: every default in effect equals its committed value (0.05, 10000, 0.05), and
a file edit of the three keys would not reach A09 code.

**P07-S011** — CONFIRMED (section 1.0). Note: (c) the two pullback fields are validated by the schema (L236-242, L272-276)
and named only in comments at `screening/entry_gate.py` L69-70; (b) "no runtime reader" and "the auditor only" hold for
the trading process (the dashboard displays all three, as the statement says).

**P07-S012** — CONFIRMED (section 1.0).

**P07-S013** — CONFIRMED. `orders/price_math.py` L27, L124, L159, L256; `signals/signal_processor.py` L1745-1746, L1881;
`capital/position_sizer.py` L605 (`max(1, min(tiered_qty, raw_qty * 2))`), L261 (`score_tier: str = "MEDIUM"`);
`capital/fund_manager.py` L157, L324, L581 (`hex[:16]`), L358 (`hex[:12]`), L1649, L267 (inside `required_margin`,
L248), L1488 (`abs(delta) > 1.0`); `capital/invariant.py` L49, L185-186; `capital/drift_handler.py` L166, L66-70;
`capital/performance_allocator.py` L56-63; `capital/shadow_engine.py` L71-79; `docs/pending_skipped_items.txt` L35
("_INVARIANT_TOLERANCE 100.0 -> 0.01") and L42 ("Make _INVARIANT_TOLERANCE configurable").

**P07-S014** — CONFIRMED (section 1.0). The INTERPRETATION holds by reading: a deleted `sl_pct` line with FIXED_PCT
fails the model validator (`strategies/schema.py` L303-307), the other listed keys load with their defaults, and the
required keys (`risk` caps L749-750, L785-787; sizing percentages L462-474; the delivery twins, `Optional` with no
default and a `None`-refusing validator, L497-513, L776-777, L799-800, L831-867; the strategy methods L81, L85, L93)
stop the load.

**P07-S015** — CONFIRMED (UNKNOWN / NOT ESTABLISHED; correct label; no production file, snapshot or log in scope).

**P07-S016** — CONFIRMED. Each carried result matches its CHECK: P04 CHECK on P04-S116 (L340) and on P04-S117 (K-07 covers
the emergency and SL-limit offsets only; `product_map` L157-162); P02 CHECK on P02-S161 (`reports/daily_trade_review.py`
L1209 and the dashboard files) and its note on P02-S151; P03 CHECK on P03-S120 (A02 F-22 with Open Issues A02-01 (b);
F-20 the substring test); P05 CHECK note on P05-S080; P01 CHECK O-02 and O-09; P04 CHECK O-07 (group F, L171-180, and G2
L696-702).

<!-- END OF SECTION 1 -->
