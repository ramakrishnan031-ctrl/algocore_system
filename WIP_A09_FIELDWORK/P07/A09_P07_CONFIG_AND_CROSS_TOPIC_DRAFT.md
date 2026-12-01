# A09 P07 — Configuration keys and cross-topic items — DRAFT

Helper working file under the D-44 working method; not a project record. Part P07 of Phase 1 topic A09 (entry price,
R:R, sizing, risk and capital allocation).

| Field | Entry |
|---|---|
| Part and role | P07 (configuration keys and cross-topic items); DRAFT helper. The checker writes `A09_P07_CHECK.md`; Claude assembles and checks. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone (HEAD confirmed, working tree clean); read with Read, grep, sed, awk and `git grep` (mandatory exclusions) only, plus plain scripts outside the clone that read its text files; nothing run, imported, tested or installed; no endpoint contacted. |
| Governing | D-44 (P1 to P5 and the working method); Master System Investigation Index, entry A09 (L125 to L132); the approved A01 to A08 RECONCILED TOPIC RECORDS (section 15.2 owner rows) and AUDITs, cited by ID; the Open Issues Register; the Audit Findings Register. |
| Inputs | The six checked parts: `P01` to `P06`, each a DRAFT and a CHECK file. Where a CHECK corrects or adds to a draft (a CORRECTED verdict, a Note or an omission O-xx), the CHECK governs and is cited as "Pnn CHECK". |
| Started | 01-Dec-2026 15:30 IST |

## 0. Conventions

- Labels: FACT; INTERPRETATION; UNKNOWN / NOT ESTABLISHED; HISTORICAL (what a legacy comment, docstring, document or
  record says; its truth is not assumed); OPEN QUESTION. No finding is classified in this part (no ISSUE, MATCH or
  KNOWN DEFECT); earlier topics' IDs, owners, classifications, treatments and statuses are cited unchanged.
- Evidence: repository-relative path and line numbers at the baseline (Lx or Lx-Ly). "grep" means `git grep -n` over
  non-test files with the mandatory exclusions of the common brief. "Pnn-Sxxx" is a statement of a checked part;
  "Pnn CHECK O-xx" is an omission recorded by that part's checker.
- Values: committed value (the text of a configuration file at the baseline); schema default (A02's loader
  `core/config_loader.py` or the strategy schema `strategies/schema.py`; interface only); constructor default (the
  default of an A09 constructor parameter); code fallback (a `getattr` or `.get` default at the reader);
  code-effective value (what the code would use with the committed files under the `main.py` wiring);
  production-effective value: UNKNOWN / NOT ESTABLISHED throughout (no production configuration, log or database is in
  scope).
- "A09 code": the eight `capital/` files of the index entry (`position_sizer.py`, `risk_engine.py`, `fund_manager.py`,
  `invariant.py`, `drift_handler.py`, `strategy_governor.py`, `performance_allocator.py`, `shadow_engine.py`),
  `orders/price_math.py`, and the A09 decision content inside A06's `signals/signal_processor.py` that D-44 P1 names
  (L744 to L865, L1081 to L1106, L1748 to L1953, L2436 to L2467, L2642 to L2661). `main.py` (A01), the loader and the
  schema (A02) are cited at the interface only.
- Boundaries kept (D-44): callers' sequencing stays with their topic (P5); A06 keeps orchestration, statuses, exception
  routing and which branch calls `release()`; A07 keeps the pre-fill circuit rule (P4); A04 keeps the quote retrieval;
  A08 keeps the meaning and production of the band and buffer (A08-29 is not answered); A06-09 stays OPEN (P2). No V2
  design, no recommendation.
- Scripts (working material, not kept, D-17): `/tmp` scripts that read the part files, the project records and the
  legacy clone's text files, and print counts and line checks; none imports or runs legacy code.

## 1. Configuration keys and environment variables read by A09 code

Built from the configuration sections of the six parts (P01 section 9; P02 section 7; P03 section 9; P04 section 10;
P05 section 7; P06 section 6), with their CHECK verdicts, notes and omissions applied, and re-verified in the code at
the baseline. Committed values are file text; production-effective values are UNKNOWN / NOT ESTABLISHED for every key
(P07-S015).

- **P07-S001** | FACT | Method and re-verification. Every row below comes from a checked part statement (cited in the
  row) and was re-verified at the baseline by a read-only script of 256 line assertions (each a file, a line number and
  the text expected at that line: the committed value in `config/system_config.yaml`, the schema field and default in
  `core/config_loader.py` or `strategies/schema.py`, the `main.py` wiring line, the A09 constructor parameter or its
  stored attribute, and the A09 reader line) plus two absence checks (`atr_fallback_mode` and `retest_sl_buffer_pct`
  do not occur in `config/system_config.yaml`). Result: 256 of 256 assertions hold; both absences hold. Committed values
  across the 16 strategy files were counted by script (`grep` of each key over `config/strategies/*.yaml`). Evidence:
  the lines cited in the tables; the script's output (working material, D-17).
- **P07-S002** | FACT | No environment variable is read by A09 code: a `git grep` for `environ`, `getenv`, `load_dotenv`
  and `dotenv` over the eight `capital/` files of the index entry, `orders/price_math.py` and
  `signals/signal_processor.py` finds no match. No A09 class reads a configuration file: every configured value reaches
  A09 code as a constructor argument or a configuration object built by `main.py` (A01's wiring): the sizer, the risk
  engine and the fund manager take plain arguments (P02-S013; P03 section 1.3; P04-S117); the governor reads
  `getattr(config, ...)` on the object passed by the builder (`capital/strategy_governor.py` L35-38; `main.py`
  L849-862); the drift handler reads its `DriftHandlerConfig` object (`capital/drift_handler.py` L84, reads L133-181;
  the type import at L61-63 is under `TYPE_CHECKING`); the processor's A09 functions read attributes stored by its
  constructor (Table 1.2); `orders/price_math.py` reads no configuration at all (P01-S001). The performance allocator
  and the shadow engine read no key and no environment variable (P06-S100). The one non-key input that reaches the
  governor, `mode`, is the command-line option `--mode` (`main.py` L2645, `mode_label = str(args.mode or
  "live").upper()`), used by the governor only in its alert title (`capital/strategy_governor.py` L41, L183; P06
  section 2.1). Evidence: the lines named; grep.

- **P07-S003** | FACT | Table 1.1: the strategy fields read by A09 code (files `config/strategies/*.yaml`, 16 files;
  schema `strategies/schema.py`, A02's, interface). Reader lines are in `signals/signal_processor.py` unless named.

| Field | A09 reader | Schema default; validation (`strategies/schema.py`) | Code fallback at the reader | Committed (16 files) | Part statements |
|---|---|---|---|---|---|
| `direction` | `_derive_prices` L1775; `_derive_target` L1910; FCFS side mapping L1034-1035; gate side from the stored entry L2098, L2104; retest side from the parked candidate L2435 | none (required, L58); LONG or SHORT (L24, L143-150) | none | LONG 10, SHORT 6 | P01-S129, P01-S130; P01 CHECK O-06 |
| `entry_method` | L1779 (texts also L1794-1795) | none (required, L81); MARKET or LIMIT (L34, L188-195) | none | LIMIT 16 | P01-S129 (CHECK note) |
| `entry_offset_pct` | L1780 (`float()`; texts L1794-1795) | 0.0 (L82); 0 <= x < 1 (L244-249) | none | 0.001 in 13; 0.002 in the 3 positional files | P01-S129 |
| `sl_method` | L1801 | none (required, L85); FIXED_PCT or ATR (L35, L197-204) | none | FIXED_PCT 16 | P01-S129 |
| `sl_pct` | L1814 (`float()`) | 0.0 (L86); above 0 for FIXED_PCT and within the bounds (L303-312) | none | 0.008 in 2, 0.01 in 7, 0.012 in 2, 0.015 in 2, 0.02 in 3 | P01-S129, P01-S130 |
| `sl_min_pct` | L1852, L1857 (text L1854) | 0.003 (L88); 0 < x < 1 (L215-220); at most `sl_max_pct` (L315-319) | none | 0.003 in 13; 0.005 in 3 | P01-S129 (CHECK note) |
| `sl_max_pct` | L1862, L1867 (text L1864) | 0.05 (L89); as `sl_min_pct` | none | 0.05 in 13; 0.08 in 3 | P01-S129 |
| `sl_gap_buffer_pct` | L1877 (`getattr(..., 0.0)`, `float()`) | 0.0 (L90); no validator | 0.0 | 0.3 in 4 (`gap_fade_*`, `gap_go_*`); omitted in 12 | P01-S129, P01-S130 |
| `tgt_method` | L1911 | none (required, L93); FIXED_PCT, RISK_REWARD or ATR (L36, L206-213) | none | RISK_REWARD 16 | P01-S129 |
| `tgt_pct` | L1925 (`float()`; FIXED_PCT branch only) | 0.0 (L94); above 0 only for FIXED_PCT (L322-326); no upper bound | none | 0.0 in 16 | P01-S129 |
| `tgt_risk_reward` | L1932 (`float()`); passed to the placer as `tgt_risk_reward` at L1459, L2265, L2560 (`getattr(..., None)`) | 2.0 (L95); above 0 (L229-234) | `None` at the placer pass-through | 1.5 in 16 | P01-S129, P01-S143 |
| `pullback_wait_enabled` | L1082 (the re-anchor switch) | none (required, L111); boolean | none | true in 6; false in 10 | P01-S091, P01-S093, P01-S129 |
| `name` | `strategy_obj.name` as the `perf_weights` key L1120, L2116, L2458 and in message texts L1830, L1890; the cap's SQL key (L761-767) and the reservation tag (L1330, L2160, L2493) use `strategy_name`, the name under which the processor looked the strategy up | none (required, L53) | — | one per file | P01-S129; P03-S086, P03-S087 |
| `intent` | sizer argument L1117, L2113, L2456; `approve` L1316, L2146, L2482; `reserve` L1329, L2159, L2492; the book of the symbol-direction rule through `_pipeline_for_intent` L781-800 | none (required, L59); INTRADAY or DELIVERY (L152-158) | — | INTRADAY 13; DELIVERY 3 (the positional files) | P02-S152; P03-S091, P03-S092, P03-S116 |
| `lot_size` | sizer argument L1119, L2115, L2457 | 1 (L126) | the sizer replaces the passed value with the instrument cache's lot size on a hit and keeps it silently on a miss (`capital/position_sizer.py` L309-313) | 1 in 16 | P02-S030, P02-S031 (as CORRECTED), P02-S152, P02-S170 |
| `max_concurrent_positions` | `_enforce_strategy_position_cap` L760 (`getattr(..., 2)`) | 2 (L127); no validator | 2 (not reached: the loader's objects carry the field) | 2 in 12; 3 in 4 (`gap_fade_long`, `gap_fade_short`, `gap_go_long`, `gap_go_short`) | P03-S086, P03-S088 (as CORRECTED: sixteen files, 2 in twelve) |
| `sl_atr_multiplier`, `tgt_atr_multiplier` | read by no non-test code (grep: only `strategies/schema.py` L87, L96 and the validator L222) | 1.5 and 2.5 (L87, L96); above 0 (L222-227) | — | 1.5 and 2.5 in 13; 2.0 and 3.0 in the 3 positional files | P01-S129; grep (this part) |

  Not read by A09 code (context, their readers' topics keep them): `enabled` (strategy control, A07); `entry_start_time`
  and `entry_end_time` (A01's `is_entry_allowed_for_strategy`, `core/market_windows.py` L169-175; committed "09:25" in
  all 16 files, "15:00" in 15 and "11:00" in `pb01_breakout_retest`; P01 CHECK O-09; P06-S101 CHECK note);
  `pullback_wait_tolerance_pct` (0.005 in 16) and `pullback_wait_timeout_sec` (180 in 16), read by nothing (A02 T-14;
  A07 EG-01). Evidence: the lines named; the 16 files.

- **P07-S004** | FACT | Table 1.2: the processor-held settings that the A09 functions in `signals/signal_processor.py`
  read (path: `main.py` wiring line (A01's) → constructor parameter → stored attribute → A09 reader).

| Key | Path into A09 code | Schema default; validation (`core/config_loader.py`) | Constructor default | Committed (`config/system_config.yaml`) | Code-effective | Part statements |
|---|---|---|---|---|---|---|
| `signal_processor.atr_fallback_mode` | `main.py` L3593 → L177 → L224 → L1803, L1914 | "WARN"; `Literal["WARN", "HALT"]` (L568-572) | "WARN" | absent (block L344-353) | "WARN" (the schema default) | P01-S132 |
| `signal_processor.tgt_min_pct` | L3594 → L178 → L225 → L1945 | 0.003; 0 < x < 1 (L573-575, L609-614) | 0.003 | 0.003 (L348) | 0.003 | P01-S132 |
| `sr_detector.sl_buffer_pct`, passed as `retest_sl_buffer_pct` | L3610 → L188 → L232 → L2438, L2441 (used as a percent) | 0.2 (L1211, class `SRDetectorConfig` L1153); no validator on the field (the class validates only `anchor_intraday_interval`, `require_confidence` and `timeframes`, L1225, L1236, L1243) | 0.2 | 0.2 (L540) | 0.2 | P01-S132, P01-S133; P01 CHECK O-02 |
| `sr_detector.retest_sl_buffer_pct` (loader field of the same name) | not read by A09 code; feeds A08's V1 proposal (`sr_detector/zone_builder.py` L74, `sr_detector/flags.py` L42, L180, L185) | 0.3 (L1182) | — | absent | 0.3 at A08's readers | P01-S133 (A02 K-22, A08 RT-32, A08-AP-44 unchanged; A08-29 not answered) |
| (no key) `quote_fn`, the re-anchor's quote source | L3616 (`broker_adapter.get_quote`) → L190 → L234 → L1082, L1085 | — | `None` | — | wired | P01-S083 |
| (no key) `perf_weights` | not passed by `main.py` → L192 → L236 (`dict(perf_weights or {})`) → L1120, L2116, L2458 (`.get(name, 1.0)`) | — | `None` | — | 1.0 for every strategy | P02-S131, P02-S136, P02-S167 |
| (no key) `strategy_governor` | L3618 (`_build_strategy_governor`, L846-862) → L191 → L235 → L985, L2088, L2427 | the block `strategy_circuit_breaker` (Table 1.6) | `None` | — | constructed | P06-S035 to P06-S037 |
| (no key) the gap window 09:15 to 09:30 | fixed in the code, L1745-1746, L1881 | — | — | — | fixed | P01-S132, P01-S135 |
| `signal_queue.expiry_sec` (A06's key; context for A06 WA-06, section 2) | L3614 → L175 → L222 → L917 (the age test before the A09 steps) | required `int` (L196) | 60 | 600 (L127) | 600 | section 2 (P07-S017) |

- **P07-S005** | FACT | Table 1.3: the `capital` block (`config/system_config.yaml` L196-214; schema class at
  `SystemConfig.capital`, `core/config_loader.py` L1998).

| Key (YAML line) | Committed | Schema (loader lines) | A09 reader | Constructor default | Passed by `main.py` | Code-effective | Part statements |
|---|---|---|---|---|---|---|---|
| `capital.intraday_bucket_pct` (L197) | 0.70 | required float, 0 < x < 1 (L332, L382-387) | the fund manager, through `resolve_bucket_allocation` (`main.py` L2702-2708, L2722) | 0.70 (`capital/fund_manager.py` L299) | yes (the effective split) | 0.70 | P04-S116; P05-S080 |
| `capital.positional_bucket_pct` (L198) | 0.30 | as above (L333, L382-387) | as above (`main.py` L2723) | 0.30 (L300) | yes | 0.30 | P04-S116; P05-S080 |
| `capital.conditional_allocation_enabled` (L199) | false | bool, default False (L340) | `main.py` only (L2703): selects the branch of `resolve_bucket_allocation` | — | — | the fixed split | P04-S116 (as CORRECTED: L340, not L339) |
| `capital.slm_margin_buffer_pct` (L203) | 0.05 | float, default 0.05, no validator (L345) | the fund manager (A02 K-08 cites L341, L562) | 0.05 (L309) | **no** (`main.py` L2718-2736) | 0.05, the constructor default; a file edit has no effect | P04-S020, P04-S116; P03-S117; A02 K-08 |
| `capital.leverage_map.INTRADAY` (L208) | 5.0 | required, finite, within `leverage_safety` (L307-315, L389-409) | the sizer and the fund manager (dict built at `main.py` L2677-2683; passed at L2842 and L2728) | sizer: none (the map is required); fund manager: 5.0 (default map L313-318) | yes | 5.0 | P02-S151; P04-S116 |
| `capital.leverage_map.COVER_ORDER` (L209) | 6.0 | as above | as above | sizer: none; fund manager: 6.0 | yes | 6.0; no strategy intent can be COVER_ORDER, so no call site uses it (P02-S138) | P02-S151, P02-S165; P04-S116 |
| `capital.leverage_map.DELIVERY` (L210) | 1.0 | as above, and pinned to exactly 1.0 (L317-327; `_DELIVERY_PINNED_LEVERAGE` L232) | as above | sizer: none; fund manager: 1.0 | yes | 1.0 | P02-S151; P04-S116 |
| `capital.leverage_map.BRACKET_ORDER` (L211) | 5.0 | as above | as above | sizer: none; fund manager: 5.0 | yes | 5.0; unusable: the product has no broker code (A02 K-06) and no strategy intent can be BRACKET_ORDER (P02-S165) | P02-S151, P02-S165; P04-S116, P04-S119 |
| `capital.leverage_safety.min_allowed`, `.max_allowed` (L213, L214) | 1.0, 10.0 | required; the map must lie within them; `max_allowed` at most `ABSOLUTE_MAX_LEVERAGE` 20.0 (L229, L250-289) | not read by A09 code (a load-time bound) | — | — | bound only | P02-S151; P04-S116 |
| `capital.sl_limit_offset_pct` (L204) | 0.005 | 0.005; 0 <= x < 0.10 (L346, L357-363) | not read by A09 code: reaches `orders/price_math.py`'s helpers only as an argument from other topics' callers (`main.py` L3021, L3030, L3829-3830) | the helper constant `DEFAULT_SL_LIMIT_OFFSET_PCT` 0.005 (`orders/price_math.py` L159), used instead at `orders/order_reconciler.py` L3297, L3314 (A12's) | — | 0.005 | P01-S134; A02 K-07 |
| `capital.gtt_sl_limit_offset_pct` (L205) | 0.03 | 0.03; 0 < x < 0.20 (L350, L365-372) | as above (`main.py` L3029, the GTT stop leg; `orders/cnc_gtt.py` L62-74) | none | — | 0.03 | P01-S134; P04-S117 (as CORRECTED: not in A02 K-07) |
| `capital.emergency_exit_buffer_pct` (L206) | 0.01 | 0.01; 0 <= x < 0.10 (L351, L374-380) | as above (`main.py` L3084, the order placer; L2250, the kill switch, which uses its own formula, P01-S028) | the helper constant `EMERGENCY_EXIT_BUFFER_PCT` 0.01 (`orders/price_math.py` L124), used instead at A11's and A12's sites (P01-S134) | — | 0.01 | P01-S134; A02 K-07 |

- **P07-S006** | FACT | Table 1.4: the `position_sizing` block (`config/system_config.yaml` L219-259; schema class
  at `SystemConfig.position_sizing`, `core/config_loader.py` L1999). Constructor lines are in
  `capital/position_sizer.py`; wiring lines in `main.py` L2839-2863.

| Key (YAML line) | Committed | Schema (loader lines) | Passed by `main.py` | Constructor default | Code-effective | Part statements |
|---|---|---|---|---|---|---|
| `position_sizing.enabled` (L220) | true | bool, default True (L479) | L2855 | True (L167) | true (ON) | P02-S151 |
| `position_sizing.flat_value_rs` (L223, commented out) | absent | optional, default None (L480); required above 0 when `enabled` is false (L551-561) | L2856 | None (L168) | None | P02-S151 |
| `position_sizing.risk_per_trade_pct` (L225) | 0.01 | required; 0 < x < 1 (L462, L515-520) | L2843 | none (required, L147) | 0.01 | P02-S151 |
| `position_sizing.max_concentration_pct` (L226) | 0.10 | required; 0 < x <= 1 (L463, L522-527) | L2844 | none (required, L148) | 0.10 | P02-S151 |
| `position_sizing.min_qty_threshold` (L227) | 1 | required; at least 1 (L464, L529-534) | L2845 | 1 (L159) | 1 | P02-S151 |
| `position_sizing.lot_skew_rejection_threshold` (L228) | 0.25 | required; 0 < x <= 1 (L465, L536-541) | L2853 | 0.25 (L163) | 0.25 | P02-S151 |
| `position_sizing.min_tick_size` (L229) | 0.05 | required; no range validator (L466) | **no** | 0.05 (L164) | 0.05, the constructor default | P02-S151, P02-S166; A02 K-08 |
| `position_sizing.max_single_order_qty` (L230) | 10000 | required; no range validator (L467) | **no** | 10000 (L165) | 10000, the constructor default | P02-S151, P02-S166; A02 K-08 |
| `position_sizing.max_position_value_pct` (L236) | 0.40 | required; 0 < x <= 1 (L474, L543-549) | L2854 | none (required, L154; the NI-5 comment L139-146) | 0.40 | P02-S151, P02-S164 |
| `position_sizing.tier_multipliers.HIGH`, `.MEDIUM`, `.LOW` (L238-240) | 1.0, 0.70, 0.50 | required bare floats, no bounds (L453-457) | L2846-2850 | None → 1.0, 0.7, 0.5 (L160; module defaults L58-62) | 1.0, 0.70, 0.50; read at L542 | P02-S061, P02-S151; P02 CHECK O-01 |
| `position_sizing.dynamic_by_winrate` (L241) | true | bool, default True (L476) | no: the boot log only (`main.py` L2871) | — | no sizing effect | P02-S151; P06-S099; A02 K-09 |
| `position_sizing.min_multiplier` (L242) | 0.5 | float, default 0.5 (L477) | no: no runtime reader (the A15 dashboard reads the raw file) | — | no sizing effect | P02-S151 (CHECK note); P06-S099 |
| `position_sizing.max_multiplier` (L243) | 2.0 | float, default 2.0 (L478) | no: read only by A02's auditor (`core/config_auditor.py` L412) | — | no sizing effect | P02-S151, P02-S158; P06-S099 |
| `position_sizing.delivery_risk_per_trade_pct` (L253) | 0.01 | `Optional[float]`, no default; `None` rejected; 0 < x <= 1 (L497, L501-513) | L2860 | None (L178) | 0.01 | P02-S151 |
| `position_sizing.delivery_max_concentration_pct` (L254) | 0.10 | as above (L498) | L2861 | None (L179) | 0.10 | P02-S151 |
| `position_sizing.delivery_max_position_value_pct` (L259) | 0.40 | as above (L499) | L2862 | None (L180) | 0.40 | P02-S151 |
| (no key) the sizer's `broker_adapter` | — | — | **no** (the adapter exists at that point and is passed to the order placer) | None (L166) | None: the live-margin branch is unreachable | P02-S029, P02-S046, P02-S169 |

- **P07-S007** | FACT | Table 1.5: the `risk` block (`config/system_config.yaml` L261-325; schema `RiskConfig`,
  `core/config_loader.py` L747-881, `extra="forbid"` L748). Constructor lines are in `capital/risk_engine.py`; wiring
  lines in `main.py` L2896-2925.

| Key (YAML line) | Committed | Schema (loader lines) | Passed by `main.py` | Constructor default | A09 reader beyond the engine | Code-effective | Part statements |
|---|---|---|---|---|---|---|---|
| `risk.max_open_positions` (L271) | 5 | `int`, required; at least 1 (L749, L824-829) | L2899 | none (L149) | `main.py` L3639 reads `_max_open` (default 5) for the allocator (A18) | 5 | P03-S115, P03-S121 |
| `risk.max_daily_trades` (L272) | 10 | `int`, required; at least 1 (L750, L824-829) | L2900 | none (L150) | the processor's metrics read `_max_daily` (L730, default 0; A06's) | 10 | P03-S115 |
| `risk.max_open_delivery_positions` (L283) | 3 | `Optional[int]`, no default; `null` rejected; at least 1 (L776, L831-846) | L2918 | None, refused on use (L166) | — | 3 | P03-S115 |
| `risk.max_daily_delivery_trades` (L284) | 5 | as above (L777, L831-846) | L2919 | None, refused on use (L167) | — | 5 | P03-S115 |
| `risk.one_trade_per_symbol_direction_per_day` (L302) | true | `bool`, default False (L784) | L2901 | False (L180); stored at L203 | the processor's rule reads `_one_trade_per_symbol_direction` (L834, default False) | true (rule on) | P03-S115, P03-S118; A02 L-42 |
| `risk.max_sector_exposure_pct` (L313) | 0.40 | `float`, required; 0 < x <= 1 (L785, L848-853) | L2902 | none (L151) | — | 0.40 (observe mode) | P03-S115 |
| `risk.delivery_max_sector_exposure_pct` (L314) | 0.40 | `Optional[float]`, no default; `null` rejected; 0 < x <= 1 (L799, L855-867) | L2923 | None, refused on use (L189) | — | 0.40 (observe mode) | P03-S115 |
| `risk.max_consecutive_losses` (L315) | 4 | `int`, required; at least 1 (L786, L824-829) | L2903 | none (L152) | — | 4 | P03-S115 |
| `risk.daily_loss_limit_pct` (L316) | 0.03 | `float`, required; 0 < x <= 1 (L787, L848-853) | L2904 (engine); L2727 (fund manager) | engine: none (L153); fund manager: 0.03 (`capital/fund_manager.py` L304; validated (0, 1], L329-332) | — | 0.03 | P03-S115; P04-S116 |
| `risk.delivery_daily_loss_limit_pct` (L317) | 0.03 | `Optional[float]`, no default; `null` rejected; 0 < x <= 1 (L800, L855-867) | L2924 | None, refused on use (L190) | — | 0.03 | P03-S115 |
| `risk.sector_cap_mode` (L322) | observe | `str`, default "observe"; "observe" or "enforce" (L815, L869-874) | L2911 | "observe" (L174), with coercion of any other value (L202) | — | observe | P03-S115 |
| `risk.daily_loss_include_unrealized` (L324) | false | `bool`, default False (L806) | L2906 | False (L170) | — | false (shadow) | P03-S115 |
| `risk.sector_unknown_alert_pct` (L323) | 0.20 | `float`, default 0.20; 0 to 1 (L816, L876-881) | to the order placer (L3086), not to A09 code | — | — | 0.20 (A10's) | P03-S115 |
| `risk.price_drift_threshold` (L325) | 0.005 | `float`, default 0.005 (L807) | **no**: not passed to the placer; the placer's own default applies (`orders/order_placer.py` L585) | — | the fund manager's `top_up_reservation` is triggered by the placer at this threshold (A10's side) | 0.005 | P03-S115; P04-S058, P04-S116; A02 K-08 |

  Also from the strategy files: `max_concurrent_positions`, `intent` and `name` (Table 1.1). Evidence: the lines named.

- **P07-S008** | FACT | Table 1.6: the `drift_handler` and `strategy_circuit_breaker` blocks.

| Key (YAML line) | Committed | Schema (loader lines) | Path into A09 code | Code fallback | Code-effective | Part statements |
|---|---|---|---|---|---|---|
| `drift_handler.log_only_threshold_rs` (L727) | 250.0 | default 250.0; above 0; ordered (L1884, L1889-1895, L1906-1918) | the config object `app_config.system.drift_handler` (`main.py` L3853-3857) → `capital/drift_handler.py` L137 | none (attribute of the object) | 250.0 | P05-S080 |
| `drift_handler.soft_kill_threshold_rs` (L728) | 1000.0 | default 1,000.0; as above (L1885) | as above → L135 | none | 1,000.0 | P05-S080 |
| `drift_handler.hard_kill_threshold_rs` (L729) | 2500.0 | default 2,500.0; as above (L1886) | as above → L133 | none | 2,500.0 | P05-S080 |
| `drift_handler.consecutive_cycles_before_escalate` (L730) | 3 | default 3; at least 1 (L1887, L1897-1904) | as above → L181 | none | 3 | P05-S080 |
| `strategy_circuit_breaker.enabled` (L733) | true | default True (L1841); class `StrategyCircuitBreakerConfig` with `extra="forbid"` | the builder `main.py` L849, L856-862 → `capital/strategy_governor.py` L35 | True | true; read once at construction | P06-S099 |
| `strategy_circuit_breaker.loss_multiplier` (L734) | 2.0 | default 2.0 (L1842); no bound | L36 | 2.0 | 2.0 | P06-S099 |
| `strategy_circuit_breaker.cutoff_time` (L735) | "12:00" | default "12:00" (L1843); no format check | L37 with `_parse_hhmm` L191-196 | "12:00"; 12:00 on any parse failure | 12:00 | P06-S099 |
| `strategy_circuit_breaker.lookback_days` (L736) | 10 | default 10 (L1844); no bound | L38 | 10 | 10 (calendar days) | P06-S099 |

  Not A09 code's keys, though they shape what A09 code receives (P05-S080, CHECK note):
  `order_reconciler.capital_drift_tolerance` (L470, 50.0, required, at least 0.0, L1009, L1068-1073) and
  `order_reconciler.poll_interval_sec` (L469, 15, L1008) are read by A12's reconciler, whose check 7 publishes the
  `fund_manager_self_check` drift events that the A09 handler escalates; `capital_drift_tolerance_pct` (L471) and
  `human_order_margin_tolerance` (L472) widen only G3's tolerance (A12's). Evidence: the lines named.

- **P07-S009** | FACT | Table 1.7: other topics' keys that shape A09 code's inputs without being read by it (context;
  their owners keep them). Values from `config/system_config.yaml`.

| Key (line) | Committed | Reader (owner) | What it shapes on the A09 side | Part statements |
|---|---|---|---|---|
| `force_intraday_only` (L142), `trade_type` (L149), `delivery_enabled` (L155) | false, BOTH, true | strategy control (A07, `signals/signal_processor.py` L959-972 with L193-194, L237-238); `main.py` L2695-2701 (A01's) | which intents trade (so which A09 books are used, P02-S138); the fund manager's split only when `capital.conditional_allocation_enabled` is true (P04-S009) | P02-S152; P03-S116; P04-S117 |
| `trading_hours.entry_start` (L28), `entry_end` (L47) | "10:00", "15:00" | A01's `MarketWindows` (`main.py` L2321) | the window in which the gap buffer can act (T-07; P01-S110) and in which the governor can pause (P06-S101) | P01-S132; P06-S101 |
| `trading_hours.eod_squareoff_time` (L49) | "15:17" | A12's end-of-day job | the RESET_PNL row behind check 7 of the risk engine (P03-S058) | P03-S117 |
| `signal_processor.worker_count` (L345) | 5 | A06's executor | how many admissions contend for `portfolio_lock` (P03-S117) and how many governor checks can run at once (P06-S030) | P03-S117; P06-S101 |
| `signal_processor.per_symbol_cooldown_sec` (L353) | 300 | A06's entry throttle | applied after approval and reservation, beside the symbol-direction rule (A06 ET-05) | P03-S117, P03-S128 |
| `entry_gate.slippage_buffer` (L649) | 2.0 | the order placer (A10; `main.py` L3074) | on the gate path a BUY can be placed up to Rs2.00 above the price whose margin was reserved | P02 CHECK O-02 |
| `portfolio_allocator.allocator_mode` (L565) | "shadow" | A18's allocator | the shadow copy of each FCFS candidate; in enforce mode the allocator holds `portfolio_lock` for its batch | P02-S150 (as CORRECTED); P03 CHECK O-04 |
| `order_reconciler.stuck_exiting_timeout_minutes` (L474) | 30 | A12's reconciler | when an EXITING trade is resolved through CHECK1 and `release_used` | P05 CHECK O-02 |

- **P07-S010** | FACT, INTERPRETATION | Table 1.8: constructor defaults against configured values (A02 K-08 and V-33), at
  the committed files and the `main.py` wiring.

| Constructor parameter | Constructor default | Committed value | Passed by `main.py` | In effect | The auditor's stale-default guard (group F, `core/config_auditor.py` L175-180, L593-669; A02's) |
|---|---|---|---|---|---|
| `PositionSizer.risk_per_trade_pct`, `max_concentration_pct`, `max_position_value_pct` | none (required) | 0.01, 0.10, 0.40 | yes | configured | one row, `PositionSizer.max_position_value_pct`: reported "required" at PASS (P02-S156) |
| `PositionSizer.min_qty_threshold`, `lot_skew_rejection_threshold`, `tier_multipliers`, `enabled`, `flat_value_rs` | 1, 0.25, None (→ 1.0, 0.7, 0.5), True, None | 1, 0.25, 1.0/0.70/0.50, true, absent | yes | configured (equal to the defaults) | not in the registry (P02-S156) |
| `PositionSizer.min_tick_size`, `max_single_order_qty` | 0.05, 10000 | 0.05, 10000 | **no** | the defaults (equal) | not in the registry |
| `PositionSizer.delivery_*` (three) | None | 0.01, 0.10, 0.40 | yes | configured | not in the registry |
| `PositionSizer.broker_adapter` | None | no key | no | None | — |
| `RiskEngine` (the twelve parameters from the `risk` block) | required, or None / False / "observe" | as Table 1.5 | yes, every one (P03-S110) | configured; no constructor default in effect | no `RiskEngine` row (P03-S119) |
| `FundManager.intraday_bucket_pct`, `positional_bucket_pct` | 0.70, 0.30 | 0.70, 0.30 | yes (the effective split) | configured (equal) | not in the registry |
| `FundManager.daily_loss_limit_pct` | 0.03 | 0.03 | yes | configured (equal) | one row: the default is read by `inspect.signature` and compared with the key: `F_ok` (A02 V-33; P04 CHECK O-07) |
| `FundManager.leverage_map` | None → 5.0 / 6.0 / 1.0 / 5.0 | 5.0 / 6.0 / 1.0 / 5.0 | yes | configured (equal) | not in the registry |
| `FundManager.slm_margin_buffer_pct` | 0.05 | 0.05 | **no** | the default (equal) | not in the registry (P04 CHECK O-07) |
| `CapitalDriftHandler.config` | none (an object) | the block | yes | configured | — |
| `StrategyGovernor` (four `getattr` fallbacks) | True, 2.0, "12:00", 10 | true, 2.0, "12:00", 10 | yes (the block object) | configured (equal) | — |
| `SignalProcessor.atr_fallback_mode`, `tgt_min_pct`, `retest_sl_buffer_pct` | "WARN", 0.003, 0.2 | absent (schema "WARN"), 0.003, 0.2 | yes | configured (equal) | — |
| `SignalProcessor.perf_weights` | None | no key | **no** | 1.0 for every strategy | — |
| `PerformanceAllocator.compute_weights` (`lookback_days`, `min_history_days`, `min_weight`, `max_weight`) | 10, 5, 0.5, 2.0 | no key | class never constructed | none | — |
| `ShadowEngine` (`enabled`, `logger`) | True, None | no key | class never constructed | none | — |

  INTERPRETATION: at the committed files every constructor default in effect equals the committed value of its key; a
  file edit of `position_sizing.min_tick_size`, `position_sizing.max_single_order_qty` or
  `capital.slm_margin_buffer_pct` would not reach A09 code (A02 K-08 records this), and the guard covers two of the A09
  constructors' parameters only. Evidence: P02-S155, P02-S156; P03-S110, P03-S118, P03-S119; P04-S116, P04 CHECK O-07;
  P06-S099, P06-S100; A02 AUDIT K-08 and V-33 (row L871).

- **P07-S011** | FACT | Keys read nowhere at runtime by the trading process (validated or committed, no consumer):
  (a) the strategy fields `sl_atr_multiplier` and `tgt_atr_multiplier` (validated at `strategies/schema.py` L222-227;
  no other non-test reader, grep); (b) `position_sizing.dynamic_by_winrate` (a boot log line only, `main.py` L2871),
  `position_sizing.min_multiplier` (no runtime reader) and `position_sizing.max_multiplier` (A02's auditor only), the
  three of A02 K-09 (the A15 dashboard displays all three from the raw file, P02-S151 CHECK note); (c) the strategy
  fields `pullback_wait_tolerance_pct` and `pullback_wait_timeout_sec` (A02 T-14; A07 EG-01); (d) the loader field
  `sr_detector.retest_sl_buffer_pct` is absent from the file and read by A08's V1 proposal, not by A09 code
  (P01-S133). Evidence: grep; the lines named.
- **P07-S012** | FACT | Values passed nowhere (a configured or available value that the A09 consumer does not
  receive): `position_sizing.min_tick_size` and `position_sizing.max_single_order_qty` (not passed to the sizer);
  `capital.slm_margin_buffer_pct` (not passed to the fund manager); `risk.price_drift_threshold` (not passed to the
  order placer, whose default triggers the fund manager's top-up); `perf_weights` (a processor parameter that `main.py`
  never passes, so the sizer always receives 1.0); the sizer's `broker_adapter` (no key; not passed, so the live-margin
  branch is unreachable); the performance allocator's and the shadow engine's parameters (no key; neither class is
  constructed, P06-S061, P06-S080); `capital.leverage_map.COVER_ORDER` and `BRACKET_ORDER` reach both classes but no
  strategy intent can use them (P02-S138, P02-S165). Evidence: P02-S046, P02-S136, P02-S155, P02-S166; P04-S020,
  P04-S116; P06-S061, P06-S080, P06-S100; A02 K-06, K-08, K-09.
- **P07-S013** | FACT | Values in A09 code with no configuration key (constants and literals): `DEFAULT_TICK` 0.05,
  `EMERGENCY_EXIT_BUFFER_PCT` 0.01, `DEFAULT_SL_LIMIT_OFFSET_PCT` 0.005 and `DEFAULT_CIRCUIT_MARGIN_PCT` 0.02
  (`orders/price_math.py` L27, L124, L159, L256; P01-S002, P01-S135); the gap window 09:15 to 09:30
  (`signals/signal_processor.py` L1745-1746, L1881); the sizer's 2x clamp `raw_qty * 2` (`capital/position_sizer.py`
  L605; P02-S158) and its silent `score_tier="MEDIUM"` default (L261; P02 CHECK O-05); the fund manager's
  `_INVARIANT_TOLERANCE = 1.0` (L157), the 1e-9 sum tolerance (L324), the ID lengths 16 and 12 (L581, L358),
  `_MTM_STALE_AFTER_SEC = 45.0` (L1649), the 1.0x fallback of `required_margin` (L267) and the FM9 trigger 1.0 (L1488)
  (P04-S118; P05-S081); `capital/invariant.py`'s default tolerance 0.01 (L49, never used by the fund manager) and its
  2-dp rounding (L185-186); the drift handler's zero-expected threshold 1.0 (L166) and its escalating set (L66-70)
  (P05-S081); the performance allocator's `compute_weights` defaults 10, 5, 0.5 and 2.0 (L56-63) and the shadow
  engine's `enabled=True` (L71-79) (P06-S100). HISTORICAL: the legacy pending list asks for `_INVARIANT_TOLERANCE` to be
  made configurable (`docs/pending_skipped_items.txt` L35, L42; P04-S118). Evidence: the lines named.
- **P07-S014** | FACT, INTERPRETATION | Schema defaults against committed values (column comparison of Tables 1.1 to
  1.6): the schema default differs from the committed value for `entry_offset_pct` (0.0 against 0.001 or 0.002),
  `sl_pct` (0.0 against 0.008 to 0.02 in all 16; with FIXED_PCT the validator refuses 0.0, so a deleted line stops the
  load), `sl_min_pct` (0.003 against 0.005 in the 3 positional files), `sl_max_pct` (0.05 against 0.08 in the same 3),
  `sl_gap_buffer_pct` (0.0 against 0.3 in 4 files), `tgt_risk_reward` (2.0 against 1.5 in all 16),
  `max_concurrent_positions` (2 against 3 in 4 files) and `risk.one_trade_per_symbol_direction_per_day` (False against
  true); for every other defaulted key read by A09 code the schema default equals the committed value, and
  `signal_processor.atr_fallback_mode` is in force only through its schema default ("WARN"). INTERPRETATION: a line
  deleted from a file would load silently with the schema default for these keys (for example the symbol-direction
  rule off, or a 2.0 ratio), while a deleted required key (the caps, the sizing percentages, the delivery twins, the
  strategy methods) stops the load; P03-S118 and A02 L-42 record the direction flag's case. Evidence: Tables 1.1 to
  1.6; P03-S118.
- **P07-S015** | UNKNOWN / NOT ESTABLISHED | The production-effective value of every key in this section, the deployed
  configuration tree and strategy files, and whether any production file differed from the committed text (A17's
  deployment facts; A02's effective-settings records). Evidence: no runtime configuration snapshot, production file or
  log is in scope (P01-S136, P02-S174, P03 section 11.1, P04-S116 heading, P05-S087, P06-S116).
- **P07-S016** | FACT | CHECK results carried into this section (the CHECK governs): P04-S116's line for
  `conditional_allocation_enabled` is L340 (P04 CHECK); P04-S117: A02 K-07 covers `emergency_exit_buffer_pct` and
  `sl_limit_offset_pct`, not `gtt_sl_limit_offset_pct`, and `product_map` spans L157-162 (P04 CHECK); P02-S161: the
  readers of `position_sizing` also include `reports/daily_trade_review.py` L1209 and further dashboard files (P02
  CHECK; none changes what the sizer receives); P03-S120: the "production" 0.05 for `risk.daily_loss_limit_pct` in
  `scripts/revert_temp_config.py` is A02 F-22 with Open Issues A02-01 (b), F-20 being the "TEMP" substring test (P03
  CHECK); P02-S151: the three performance keys are also displayed by the dashboard (P02 CHECK note); P05-S080: check 7
  uses `capital_drift_tolerance` alone (P05 CHECK note); P01 CHECK O-02 (no validator on `sr_detector.sl_buffer_pct`)
  and O-09 (the strategy entry-window fields); P04 CHECK O-07 (the auditor's reads of the fund-manager default and its
  G2 leverage warning). Evidence: the CHECK files named.

<!-- END OF SECTION 1 -->

## 2. Remaining inherited items, traced from the A09 side (facts only; IDs, owners, classifications, treatments and statuses unchanged)

The items of the brief that no part P01 to P06 traces: A06 WA-06, A07 SL-29 and SL-30, A07 EG-01 (beyond the
pointers at P01-S091 and P06-S044) and A07 XS-08; A06 PQ-02 is checked for P04's coverage. Section 2.6 adds the A09 side
of the Open Issues entries that no part statement names (found by the script of section 3). Each record keeps its
own text; this part records A09-side code facts and reclassifies nothing. Lines are in `signals/signal_processor.py`
unless named.

### 2.1 A06 WA-06: the signal's age before the A09 steps

The record (A06 AUDIT WA-06; ISSUE, with MATCH parts and an UNKNOWN part; Owner "A06 (receiver); part PQ for the
processor's age check and the expiry order"; handed to "A07 to A10": "a NaN or infinite trigger price, and a
`triggered_at` later than receipt, can be queued with an accepted signal", A06 AUDIT L2271; A09 owner row, A06 RECONCILED
TOPIC RECORD section 15.2).

- **P07-S017** | FACT | The time base of the A09 steps on the FCFS path. `_process_one` takes `now = now_ist()` at
  L910, before the processor's age test (L915-921: `age_sec = (now - triggered_aware).total_seconds()`; reject
  `EXPIRED` only when `age_sec > self._signal_expiry_sec`), with `self._signal_expiry_sec` = `signal_queue.expiry_sec`,
  committed 600 (`config/system_config.yaml` L127; `main.py` L3614; constructor default 60, L175). Every A09 step after
  it uses that `now` or no time at all: the governor receives `now.time()` (L986-988); `_derive_prices` receives
  `now_time=now.time()` for the gap-window test (L1028-1030 and, on a re-anchor, L1098-1100); the sizer (L1112-1121),
  the per-strategy cap and the symbol-direction rule (L1311-1313), `approve` (L1315-1318), `reserve` (L1328-1331) and
  `_derive_target` (L1368) receive no time argument. No A09 function receives `triggered_at`: within the FCFS run it
  goes to the screener (L999, A07's), the V3 build (L1141, A18's), the allocator candidate (L1157, L1167, used there as
  `triggered_epoch`, L1628-1631, A18's) and `_admit_and_place` (L1187), which uses it only in the P1 evidence record
  (L1429) and in the FIX-069 re-queue dictionary (L1515). Evidence: the lines named; `grep -n triggered_at`
  over the file.
- **P07-S018** | FACT, HISTORICAL | On the two resume paths no age test precedes the A09 steps. `continue_from_gate`
  runs the kill switch, the global window (`now = now_ist()`, L2042), the shadow guard, the strategy lookup, strategy
  control, the per-strategy window and the governor (`now.time()`, L2089-2091) and then the A09 steps (L2095-2161);
  `continue_from_retest` does the same with `now` from L2399 (governor L2428), its comment "Last-mile gates (NO 60s
  expiry — park-and-resume)" (L2396) and its docstring "NOT the :607 60s expiry" (L2377-2379) (HISTORICAL; A06 PQ-08
  records these texts against the code, A06's). Neither path passes `triggered_at` to an A09 function. Evidence: the
  lines named.
- **P07-S019** | INTERPRETATION | A09 side of WA-06: the signal's age enters no A09 decision. On FCFS the price basis of
  `_derive_prices` is the trigger price (L1028), a scan-time price that the age test lets through at any age up to
  600 s at the committed value, or with a `triggered_at` later than the moment of receipt (a negative age passes, as
  WA-06 records); the only A09-side replacement of that basis is the live-price re-anchor for the ten strategies without
  pullback wait when a quote arrives (L1081-1106), which itself has no quote-age or deviation test (P01-S088). The six
  pullback strategies are sized, reserved and placed on the trigger basis whatever its age (P01-S091). The gap-window
  test reads the processing time, not the scan time (P01-S086), and cannot act at the committed entry windows
  (P01-S110). WA-06's results (its ISSUE, MATCH and UNKNOWN parts) and STUDY question 10 stay A06's. Evidence: P07-S017,
  P07-S018; P01-S086, P01-S088, P01-S091, P01-S110.

### 2.2 A07 SL-29 and SL-30: strategy control before sizing on the three paths

The records (A07 AUDIT L1175-1176; both MATCH; owner A07 for the logic, A06 for the call sites; the SL hand-off row to
A09, L1209: "on all three processor paths the governor check runs after strategy control and the per-strategy window
(SL-29, SL-30)").

- **P07-S020** | FACT | FCFS order (`_process_one` and `_admit_and_place`): strategy control L959-972 (A07's logic;
  a refusal raises `_PipelineReject` with `TRADE_TYPE` or `STRATEGY_CONTROL`); the per-strategy window L977-982 (A01's);
  the governor L985-990 (A09); screening L998-1020 (A07's); `_derive_prices` L1028-1030; the retest diverter L1042-1056
  (A08's); the re-anchor L1081-1106; the sizer L1112-1128; then, inside `portfolio_lock` (L1307), the per-strategy cap
  L1311, the symbol-direction rule L1312-1313, `approve` L1315-1325 and `reserve` L1328-1338. Evidence: the lines named.
- **P07-S021** | FACT | Gate path (`continue_from_gate`): strategy control L2062-2075; the per-strategy window
  L2078-2083; the governor L2088-2093; the stored entry, stop, target, direction and tier L2095-2099; the sizer
  L2107-2124; the in-flight increment L2133-2136; inside `portfolio_lock` (L2138) the cap L2141, the symbol-direction
  rule L2142-2143, `approve` L2145-2155 and `reserve` L2158-2168. Retest path (`continue_from_retest`): strategy control
  L2411-2418; the per-strategy window L2420-2425; the governor L2427-2430; the structure stop L2435-2442, the entry
  estimate L2443 and the bad-structure reject L2447-2452; the sizer L2454-2465; the target L2467; the in-flight
  increment L2469-2472; inside `portfolio_lock` (L2474) the cap L2477, the rule L2478-2479, `approve` L2480-2489 and
  `reserve` L2490-2499. Evidence: the lines named.
- **P07-S022** | FACT, INTERPRETATION | A09 side of SL-29 and SL-30. FACT: on all three paths every A09 step (the
  governor, the price derivation or structure pricing, the sizer, the per-strategy cap, the symbol-direction rule, the
  risk engine and the reservation) runs only after strategy control has let the strategy trade, and a strategy-control
  refusal leaves no reservation behind (there is none at that point; A07 SL-29). The governor receives `strategy_name`
  and `now.time()` at all three sites (L986-988, L2089-2091, L2428; P06 section 2.2). INTERPRETATION: strategy control
  bounds which strategies' signals ever reach the A09 decisions, and A09's governor never sees a signal that strategy
  control refuses. The reachability of the two resume paths stays as A07 SL-30 states it in the fixed wording
  (`EntryGate.add()` has no non-test caller; `EntryGate.start()` can rehydrate `gate_state` rows; the retest path's
  reachability is A08's and A18's); whether L2062 or L2411 ever ran is A07 SL-06's UNKNOWN. SL-29 and SL-30 stay A07's
  MATCH records. Evidence: P07-S020, P07-S021; A07 AUDIT L1175-1176, L1209.

### 2.3 A07 EG-01: the gate is never fed; the gate-path prices

The record (A07 AUDIT L3172-3184; ISSUE; Owner "A07 (the gate and its entry contract); A06 (the processor's routing
and the comment L1074 to L1075, interface); A09 (the re-anchor); A02 (the strategy files and the fields, A02 T-14)";
its result: "the skipped re-anchor is A09's decision, handed off").

- **P07-S023** | FACT, HISTORICAL | The re-anchor's switch is the strategy's `pullback_wait_enabled` (L1082, the only
  non-test reader of the field): for the six strategies whose files set it true (`first_pullback_long`,
  `first_pullback_short`, `open_high_breakdown_short`, `open_low_breakout_long`, `vwap_bounce_long`,
  `vwap_rejection_short`; all enabled, all INTRADAY) the re-anchor does not run, on the premise that the comment states:
  "Pullback strategies skip this (EntryGate already waits for current price)" (L1074-1075, HISTORICAL). No non-test
  code calls `EntryGate.add()` and no line routes a pullback strategy's signal to the gate (P01-S091; A07 EG-01), and the
  processor's own comment says "nothing calls EntryGate.add(), so only gate_state rows rehydrated at boot can reach it"
  (L2236-2238). Evidence: the lines named; `config/strategies/*.yaml` (grep for `pullback_wait_enabled: true`).
- **P07-S024** | FACT | The gate-path prices on the A09 side: `continue_from_gate` reads the stored entry, stop and
  target (L2095-2097) and the stored tier (L2099), and calls neither `_derive_prices` nor `_derive_target`, so no offset,
  bound, ATR rule or `tgt_min_pct` guard applies to them (P01-S105, P01-S148; A07 EG-24); the sizer receives the stored
  entry, stop and tier (L2107-2117), the reservation is made at the stored entry (L2158-2161), and the placer receives
  `release_ltp` (L2262), with which it can move the entry by up to the rupee buffer (`entry_gate.slippage_buffer`,
  committed 2.0; P02 CHECK O-02). The rows that can reach this path are those `EntryGate.start()` rehydrates from
  `gate_state` (`screening/entry_gate.py` L209-216); whether such rows existed in production is UNKNOWN / NOT
  ESTABLISHED (A07 EG-01, fixed wording). HISTORICAL: the `WatchEntry` field comment says the entry is the "derived entry
  from _derive_prices" (`screening/entry_gate.py` L66; A07 IS-622). Evidence: the lines named.
- **P07-S025** | INTERPRETATION | A09 side of EG-01: a passed signal of any of the six pullback strategies is admitted
  through FCFS on the trigger-derived basis, without the gate's wait (A07's) and without the re-anchor (A09's decision
  content at L1082), as P01-S091 and EG-01 record; for those strategies the A09 entry, stop, target, quantity and
  reservation all rest on the scan-time price (P07-S019). Whether any of the six traded this way, under which commit and
  configuration, is UNKNOWN / NOT ESTABLISHED (A07-SU-01); A07-Q13 (OPEN FOR RAMA, treatment) and EG-01's result stay
  A07's. Evidence: P07-S023; P01-S091, P01-S092.

### 2.4 A07 XS-08: documents against the code where A09 parts are described

The record (A07 AUDIT L4202-4216; ISSUE (minor), with MATCH parts; Owner "A07 (the components described); A06 (the
processor's part of the architecture document); A09 (the sizing note's subject, interface)").

- **P07-S026** | HISTORICAL, FACT | The architecture document (`docs/01_system_architecture.md`; dated 2026-06-03 at
  `37e6698670504652a73c05d39b98bf0c56cc0737` by A07 XS-08, IS-565) describes A09 checks as screening: the processor
  "runs screening pipeline (quality scorer → step executor → secondary screener → entry gate), sizes positions, places
  orders" (L66-68); the step executor is a "10-step screening pipeline (symbol validation, market hours, sector
  exposure, consecutive losses, position limits, etc.)" (L97-98); the secondary screener is "Post-sizing validation (lot
  size, minimum qty)" (L99). FACT (A09 side at the baseline): sector exposure, consecutive losses and open positions are
  checks 8, 6 and 4 of the risk engine, which runs after sizing inside `portfolio_lock` (P03-S033, P03-S041 to
  P03-S047, P03-S052, P03-S053, P03-S060 to P03-S063; P07-S020); the lot size and the minimum quantity are applied by the
  sizer (lot rounding, lot skew and `BELOW_MIN`, P02-S071 to P02-S077), and the screener runs before sizing and makes
  no lot-size or minimum-quantity check (A07 XS-08, FACT (1)). Evidence: the lines named.
- **P07-S027** | HISTORICAL, FACT, INTERPRETATION | The tier measurement note
  (`docs/design/sizing/tier_multiplier_measurement_06aug2026.md`; 06-Aug-2026; "Citations at the deployed SHA
  `0197923`", L3-5; "MEASUREMENT ONLY", L4) describes the sizer's tier chain in its §1 table (L58-70): the thresholds
  "from config" at `config/system_config.yaml:508-509` (XS-08's ISSUE part (2), A07's); the tier "passed
  **positionally, arg 6** into the sizer" at `signals/signal_processor.py:963`, `:1901`, `:2222`; "looked up in the
  multiplier table" at `capital/position_sizer.py:467`; "multiplied by the per-strategy performance weight" at `:470`;
  "applied: `tiered_qty = floor(raw_qty × effective_mult)`" at `:527`; "floored at 1, capped at 2× (FIX-133)" at
  `:530`. FACT at the baseline: the tier is the sixth positional argument of the three sizer calls (L1118, L2114,
  L2457); the lookup is `capital/position_sizer.py` L542, the multiplication by `max(0.0, perf_weight)` L545, the floor
  L602 and the clamp `max(1, min(tiered_qty, raw_qty * 2))` L605 (P02-S061, P02-S063). INTERPRETATION: the note's line
  numbers belong to another commit than the baseline, while the steps it names for the sizer correspond to the baseline
  lines above; its headline counts (for example "true for 111 of 483 trades", L7-8) are HISTORICAL runtime claims on a
  production corpus that is not examined here (UNKNOWN / NOT ESTABLISHED). XS-08's results stay A07's. Evidence: the
  lines named.

### 2.5 A06 PQ-02: covered by part P04

- **P07-S028** | FACT | A06 PQ-02 (A06 AUDIT L3539 onward; hand-off row L4011: "drained signals at shutdown reach risk
  approval and reservation before the `SHUTDOWN` reject releases it") is covered on the A09 side by P04-S127
  (CONFIRMED in the P04 CHECK: a RESERVE row and then a RELEASE row with the reasons "shutdown_before_placement",
  "shutdown_before_gate_placement" or "shutdown_before_retest_placement", L1403, L2220, L2526; one lock acquisition and
  one transaction per call, durations UNKNOWN / NOT ESTABLISHED) and by the P04-S120 row. Nothing is added here.
  Evidence: P04-S120, P04-S127 and their CHECK verdicts.

### 2.6 The A09 side of the Open Issues entries that no part statement names

The script of section 3 found five of the 22 Open Issues entries naming A09 that no part statement cites by its entry
ID: A03-12, A03-17, A05-48, A06-09 and A07-21. Three are covered through their underlying records (P07-S029); two need
an A09-side fact recorded here (P07-S030, P07-S031). No entry's status, answer or input is changed and no question is
asked or answered.

- **P07-S029** | FACT | Coverage through the underlying records: A03-12 (U-01; Owner field "A12 and A09 (meaning of the
  cancel and the capital release)") is covered by P04-S120 (U-01 row), P04-S102 and P04-S124 (as CORRECTED in the P04
  CHECK, the shared description fits U-01); A03-17 (H-06, H-07, H-08, H-10; Owner field "A09 or A18 (item 3)") is
  covered for item 3 by P06-S106 with P06-S071, P06-S079 and P06-S080, and P04-S120's H-10 row (no fund-manager content;
  the fund manager's own column-comment differences are P04-S030, lines as corrected in the P04 CHECK); A06-09 (who
  confirms A02's effect readings for T-07, T-12 and A02-03; Decision OPEN) is covered by P01 section 7, P01-S109 to
  P01-S117, recorded "as A09-side code facts beside A02's readings, not as a confirmation of them" (P01 draft section 7
  preface; P01 CHECK point (c), with its wording note on P01-S110), and stays OPEN (D-44 P2). Evidence: the statements
  and CHECK files named; Open Issues Register A03-12 (L901), A03-17 (L976), A06-09 (L3135).
- **P07-S030** | FACT | A05-48 (IR-06 part b: a missing `fno_symbols.csv`; Owner field "A09, A18 (consumers of the
  sector)"): no A09 code reads the F&O list or the instrument cache's `is_fno` flag. A `git grep -i` for `fno`, `f&o`
  and `is_fno` over `capital/` and `orders/price_math.py` finds only comments (`capital/position_sizer.py` L294, a
  docstring on F&O lot sizes; `orders/price_math.py` L24, a comment on tick sizes; and `capital/kill_switch.py` L832,
  A13's file), and none in the processor's A09 functions (L744-865, L1748-1953, L2432-2467, L2642-2661). A09's
  consumer of the refresh output that IR-06 names is the sector, read by the risk engine through `sector_lookup_fn`
  (`main.py` L2908, `instrument_cache.sector`; check 8, P03-S127). A05 IR-06 records that `is_fno` has no Live reader
  (A05 IN-06). Evidence: grep; the lines named; A05 AUDIT IR-06 (L2239 onward).
- **P07-S031** | FACT, INTERPRETATION | A07-21 (QS-04, the rounding rule for the screening score; Impact field: "the
  tier's sizing effect is A09's"): FACT: the sizer receives the tier as a string and maps it to a weight with
  `self._tier_multipliers.get(score_tier, 1.0)` (`capital/position_sizer.py` L542), committed HIGH 1.0, MEDIUM 0.70,
  LOW 0.50 (`config/system_config.yaml` L238-240; P02-S061, P02-S139); it never sees the score. A07 QS-04 records that
  the total is rounded half to even before the tier marks are compared, so a value of 64.5 becomes 64 (LOW) where
  half-up rounding gives 65 (MEDIUM) (A07 AUDIT L2360 onward; Open Issues Register A07-21, L4062). INTERPRETATION
  (arithmetic on the A09 side): at that boundary the rounding rule decides between the multipliers 0.50 and 0.70, a
  ratio of 1.4 in `tiered_qty` before the floor, the 2x clamp, lot rounding and the guards (P02-S063, P02-S071 to
  P02-S077), with the performance weight at 1.0 (P02-S136). Whether any signal's total fell on such a boundary is
  UNKNOWN / NOT ESTABLISHED (A07 QS-11). Evidence: the lines named; A07 AUDIT QS-04; the Audit Findings Register row
  (L1372).

<!-- END OF SECTION 2 -->

## 3. Coverage matrix: the 76 owner-row items, the 22 Open Issues entries and the related records

Built by script from the approved records and the checked parts (P07-S032). "Primary" names the statements that record
A09's side of the item (each part's inherited-items row or statement, or this part's section 2); "Supporting" names the
statements those rows cite; "CHECK" names any cited statement that its CHECK corrected (the CHECK governs) and any CHECK
omission that adds to the item ("none CORRECTED": every cited part statement is CONFIRMED in its CHECK; this part's
own P07 statements are not yet checked, the P07 CHECK follows); the last column lists other part statements that
name the item (raw script search).
IDs, owners, classifications, treatments and statuses of every item stay as their records state them.

- **P07-S032** | FACT | Method. (1) The 76 items were read by script from the `| A09 |` row of each approved RECONCILED
  TOPIC RECORD's section 15 table (A01 L305; A02 L342; A03 L406; A04 L415; A05 L467; A06 L532; A07 L544; A08 L508): A01 7,
  A02 5, A03 21, A04 9, A05 4, A06 11, A07 16, A08 3. (2) The 22 Open Issues entries were read by script from the 297
  entries of the Open Issues Register: 19 name A09 in their Owner field and 3 (A07-02, A07-21, A07-33) in other fields,
  exactly the lists of the brief. (3) The six parts were parsed by script: 849 statements (P01 157, P02 188, P03 148,
  P04 136, P05 92, P06 128), all checked: 795 CONFIRMED, 54 CORRECTED, 0 NOT SUPPORTED (P05-S087 to P05-S092 confirmed
  collectively); 37 omissions (P01 9, P02 7, P03 7, P04 7, P05 3, P06 4). (4) Each item was mapped to its covering
  statements from the parts' inherited-items sections and summary maps (P01 section 10; P02-S162 to P02-S173; P03-S121
  to P03-S135; P04-S120 to P04-S128; P05-S083 to P05-S086; P06-S104 to P06-S115) and this part's section 2; the script
  resolved every cited ID: 347 distinct statements, none missing; 25 of them CORRECTED in their CHECK (shown in the
  rows). (5) A raw search for each item ID over every statement, verdict and omission text listed the other mentions.
  Evidence: the records and files named; the scripts' output (working material, D-17).
- **P07-S033** | FACT | Result: every one of the 76 owner-row items and the 22 Open Issues entries has at least one
  covering statement; no item is without coverage. Covered only by this part: A06 WA-06 (P07-S017 to P07-S019), A07
  SL-29 and SL-30 (P07-S020 to P07-S022), A07 XS-08 (P07-S026, P07-S027), and the entries A05-48 (P07-S030) and A07-21
  (P07-S031); A07 EG-01 is covered by P07-S023 to P07-S025 with P01-S091 and P06-S044; A03-12, A03-17 and A06-09 are
  covered through their underlying records (P07-S029). Evidence: Tables 3.1 and 3.2.
- **P07-S034** | FACT | Fourteen of the 76 items have an Owner field or owner cell that does not name A09 (by the
  script's reading of each record's Owner line or last cells); they reach A09 only through the hand-off tables: A02
  V-27, A04 OA-36, A04 RL-16, A06 PQ-02, A06 WA-06, A06 WA-07, A06 XA-01, A07 HG-06, A07 HG-07, A07 QS-01, A07 SL-09,
  A07 SL-29, A07 SL-30 and A08 RT-11 (for example RL-16's Owner field names A04 only, P04 CHECK on P04-S120; WA-06's
  names A06 only, A08 AUDIT XW-07). Their owners are not changed. Evidence: the records named; the script.

### 3.1 The 76 owner-row items

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A01 C22 | A01 RTR L305 | P05-S083 | P05-S008 to P05-S021, P05-S069 to P05-S071, P05-S075 | P05-S008 CORRECTED, P05-S015 CORRECTED | — |
| A01 C27 | A01 RTR L305 | P05-S083, P05-S085 | P04-S096, P04-S126 | P04-S096 CORRECTED; P04 CHECK O-01, O-02 | — |
| A01 C29 | A01 RTR L305 | P05-S083 | P05-S016, P05-S047, P05-S068 to P05-S069, P05-S076 | none CORRECTED | — |
| A01 C36d | A01 RTR L305 | P01-S137, P03-S121 | P01-S035, P03-S013, P03-S093, P03-S101, P03-S113, P03-S115 | none CORRECTED; P01 CHECK note on S137 | P03-S135 |
| A01 B-22 | A01 RTR L305 | P05-S083 | P05-S003 to P05-S009, P05-S046 | P05-S006 CORRECTED, P05-S008 CORRECTED | — |
| A01 M-11 | A01 RTR L305 | P05-S083 | P05-S065 to P05-S067, P05-S072 to P05-S073 | none CORRECTED | — |
| A01 M-28 | A01 RTR L305 | P02-S162, P04-S120 | P02-S003, P02-S018, P02-S034, P02-S086, P02-S129, P04-S013 to P04-S014, P04-S041, P04-S079 to P04-S080, P04-S093, P04-S097, P05-S037 | P04-S041 CORRECTED, P04-S093 CORRECTED | P02-S173 |
| A02 V-27 | A02 RTR L342 | P02-S163 | P02-S063, P02-S066, P02-S109, P02-S157 to P02-S159 | none CORRECTED | P02-S173 |
| A02 V-33 | A02 RTR L342 | P02-S164, P07-S010 | P02-S013 to P02-S014, P02-S155 to P02-S156 | none CORRECTED; P04 CHECK O-07 | P02-S173 |
| A02 K-06 | A02 RTR L342 | P02-S165 | P02-S003, P02-S041, P02-S047, P02-S138, P02-S151, P04-S116, P04-S119, P07-S005 | P04-S116 CORRECTED | P02-S173 |
| A02 K-08 | A02 RTR L342 | P02-S166, P04-S120, P07-S010, P07-S012 | P02-S125, P02-S151, P02-S153, P02-S155, P03-S115, P03-S117, P04-S020, P04-S116 | P04-S116 CORRECTED; P04 CHECK O-07 | P02-S161, P02-S173, P03-S040, P04-S058, P04-S117 |
| A02 K-09 | A02 RTR L342 | P02-S167, P06-S102 | P02-S061, P02-S063, P02-S066, P02-S131, P02-S136, P02-S151, P02-S158, P06-S061 to P06-S063, P06-S115, P07-S011 | none CORRECTED | P02-S173, P02-S186, P06-S099, P06-S108, P06-S123 |
| A03 D-14 | A03 RTR L406 | P05-S084 | P04-S096, P04-S126 | P04-S096 CORRECTED; P04 CHECK O-02 | P05-S083 |
| A03 H-04 | A03 RTR L406 | P04-S121, P05-S083 | P04-S120, P05-S024, P05-S027, P05-S032 | none CORRECTED | P05-S048 |
| A03 H-10 | A03 RTR L406 | P06-S106 | P04-S120, P06-S068, P06-S071, P06-S079 to P06-S080, P06-S127 | none CORRECTED | P06-S124 |
| A03 H-49 | A03 RTR L406 | P06-S105 | P06-S066, P06-S071, P06-S075 to P06-S084, P06-S125 | none CORRECTED | — |
| A03 P-07 | A03 RTR L406 | P03-S122, P03-S130 | P03-S024, P03-S041 to P03-S042, P03-S049, P03-S066, P03-S090, P03-S095, P03-S108 | P03-S024 CORRECTED | P03-S135 |
| A03 P-11 | A03 RTR L406 | P04-S122 to P04-S124 | P04-S120, P04-S028 | P04-S124 CORRECTED | P04-S099, P04-S102 |
| A03 P-12 | A03 RTR L406 | P03-S123, P04-S120 | P03-S027, P03-S103, P03-S105, P04-S024, P04-S096 | P04-S096 CORRECTED | P03-S135, P03-S141 |
| A03 P-13 | A03 RTR L406 | P03-S124 | P03-S024, P03-S027, P03-S042, P03-S049, P03-S069, P03-S104 | P03-S024 CORRECTED | P03-S135, P03-S141 |
| A03 P-14 | A03 RTR L406 | P03-S125 | P03-S007, P03-S028, P03-S060, P03-S074 to P03-S076 | P03-S125 CORRECTED | P03-S135 |
| A03 P-28 | A03 RTR L406 | P04-S125, P05-S083 | P04-S120, P05-S037, P05-S050 | none CORRECTED | — |
| A03 Q-06 | A03 RTR L406 | P04-S120 | P04-S097, P04-S099, P04-S115 | none CORRECTED | — |
| A03 Q-18 | A03 RTR L406 | P04-S120 | P04-S089 to P04-S090, P04-S097 | none CORRECTED | — |
| A03 Q-19 | A03 RTR L406 | P05-S083, P05-S086 | P05-S001, P05-S029 | P05-S029 CORRECTED | P05-S079 |
| A03 Q-42 | A03 RTR L406 | P03-S126 | P03-S023, P03-S054, P03-S056, P03-S058 | none CORRECTED | P03-S135 |
| A03 Q-43 | A03 RTR L406 | P04-S120 | P04-S068 | none CORRECTED | — |
| A03 R-05 | A03 RTR L406 | P04-S120, P04-S124 | P04-S102 | P04-S124 CORRECTED; P04 CHECK on S124 (R-05 case (i)) | — |
| A03 R-07 | A03 RTR L406 | P04-S120 | P04-S049 to P04-S050, P04-S075 | none CORRECTED | — |
| A03 R-13 | A03 RTR L406 | P06-S104 | P06-S011, P06-S017 to P06-S024, P06-S090 | none CORRECTED | P06-S117, P06-S120, P06-S128 |
| A03 U-01 | A03 RTR L406 | P04-S120, P04-S124 | P04-S102 | P04-S124 CORRECTED | — |
| A03 U-08 | A03 RTR L406 | P04-S120 | — | none CORRECTED | — |
| A03 Z-01 | A03 RTR L406 | P05-S083 | P05-S032, P05-S048 | none CORRECTED | — |
| A04 OA-10 | A04 RTR L415 | P04-S120 | P04-S040 | none CORRECTED | P04-S052 |
| A04 OA-36 | A04 RTR L415 | P01-S138 | P01-S004 to P01-S005, P01-S120 | P01-S120 CORRECTED | P01-S035, P01-S137, P01-S156 |
| A04 RD-06 | A04 RTR L415 | P05-S083 | P05-S005 to P05-S006, P05-S018 to P05-S019 | P05-S006 CORRECTED; P05 CHECK O-01 | P05-S009, P05-S044, P05-S088 |
| A04 RD-10 | A04 RTR L415 | P02-S168 | P02-S042 to P02-S046 | none CORRECTED | P02-S125, P02-S173, P02-S175, P02-S181 |
| A04 CS-07 | A04 RTR L415 | P02-S169 | P02-S029, P02-S046, P02-S125 to P02-S126 | none CORRECTED | P02-S173, P02-S176, P02-S181 |
| A04 RL-16 | A04 RTR L415 | P04-S120, P04-S126 | P04-S023, P04-S026, P04-S074 | none CORRECTED | — |
| A04 CG-07 | A04 RTR L415 | P04-S120 | P04-S086, P04-S091 | none CORRECTED | — |
| A04 CG-12 | A04 RTR L415 | P01-S139 | P01-S009 to P01-S014, P01-S120 to P01-S121 | P01-S012 CORRECTED, P01-S014 CORRECTED, P01-S120 CORRECTED | P01-S008, P01-S135 |
| A04 CG-15 | A04 RTR L415 | P04-S120 | P04-S088, P04-S094 | none CORRECTED | P04-S091 |
| A05 IN-09 | A05 RTR L467 | P02-S170 | P02-S030 to P02-S032, P02-S099, P02-S137 | P02-S031 CORRECTED | P02-S173, P02-S175, P02-S183 |
| A05 IR-06 | A05 RTR L467 | P03-S127, P07-S030 | P03-S063, P03-S075 to P03-S076 | P03-S063 CORRECTED | P03-S081, P03-S135, P03-S137 |
| A05 XC-04 | A05 RTR L467 | P01-S140 | P01-S004 to P01-S006 | none CORRECTED | — |
| A05 XC-06 | A05 RTR L467 | P06-S109 | P06-S066, P06-S069, P06-S072 to P06-S074, P06-S080, P06-S084 | none CORRECTED | P06-S082, P06-S118, P06-S124 |
| A06 WA-06 | A06 RTR L532 | P07-S017 to P07-S019 | P01-S086, P01-S088, P01-S091 | none CORRECTED | — |
| A06 WA-07 | A06 RTR L532 | P01-S141 | P01-S011, P01-S017, P01-S026, P01-S049, P01-S057, P01-S070, P01-S079, P01-S089 | P01-S017 CORRECTED; P01 CHECK O-03 (the retest path) | P01-S154 |
| A06 PQ-02 | A06 RTR L532 | P04-S127, P07-S028 | P04-S120 | none CORRECTED | — |
| A06 EV-03 | A06 RTR L532 | P04-S120 | P04-S102 | none CORRECTED | — |
| A06 EV-04 | A06 RTR L532 | P04-S120 | P04-S050, P04-S081, P04-S084, P05-S041 | none CORRECTED | — |
| A06 EV-05 | A06 RTR L532 | P04-S120 | P04-S049, P04-S125 | none CORRECTED | — |
| A06 EV-10 | A06 RTR L532 | P06-S110, P03-S134 | P06-S066, P06-S070 to P06-S071, P06-S080, P03-S093, P03-S101 | none CORRECTED | P03-S121, P03-S135, P06-S082, P06-S124 |
| A06 ET-03 | A06 RTR L532 | P04-S120, P04-S128 | — | none CORRECTED | — |
| A06 ET-05 | A06 RTR L532 | P03-S128 | P03-S093 to P03-S098, P03-S108 | P03-S096 CORRECTED | P03-S135, P03-S146 |
| A06 ET-13 | A06 RTR L532 | P04-S120 | P04-S047, P04-S049 | none CORRECTED | — |
| A06 XA-01 | A06 RTR L532 | P03-S134, P04-S120 | P04-S042 | none CORRECTED | — |
| A07 SL-08 | A07 RTR L544 | P06-S111 | P06-S028, P06-S061 to P06-S062, P06-S094 | none CORRECTED | — |
| A07 SL-09 | A07 RTR L544 | P06-S112 | P06-S017, P06-S019, P06-S094, P06-S111 | none CORRECTED | — |
| A07 SL-12 | A07 RTR L544 | P06-S113 | P06-S085 to P06-S098 | none CORRECTED; P06 CHECK O-03 | — |
| A07 SL-29 | A07 RTR L544 | P07-S020, P07-S022 | — | none CORRECTED | — |
| A07 SL-30 | A07 RTR L544 | P07-S021 to P07-S022 | P06-S044 | none CORRECTED | — |
| A07 QS-01 | A07 RTR L544 | P02-S171 | P02-S003, P02-S034, P02-S061, P02-S139 | none CORRECTED | P02-S173 |
| A07 QS-05 | A07 RTR L544 | P02-S172 | P02-S066 to P02-S067, P02-S084, P02-S139, P02-S146 | P02-S067 CORRECTED | P02-S173 |
| A07 HG-06 | A07 RTR L544 | P01-S142 | P01-S019, P01-S056, P01-S094 | none CORRECTED; P01 CHECK O-08 | — |
| A07 HG-07 | A07 RTR L544 | P01-S143 | P01-S074, P01-S124 | none CORRECTED | — |
| A07 HG-28 | A07 RTR L544 | P01-S144 | P01-S036 to P01-S038, P01-S044 | none CORRECTED | — |
| A07 EG-01 | A07 RTR L544 | P07-S023 to P07-S025 | P01-S091, P06-S044 | none CORRECTED | P06-S115 |
| A07 EG-24 | A07 RTR L544 | P01-S148 | P01-S103, P01-S105, P07-S024 | P01-S103 CORRECTED | — |
| A07 RP-09 | A07 RTR L544 | P01-S145 | P01-S057, P01-S083 to P01-S093 | P01-S087 CORRECTED, P01-S092 CORRECTED | — |
| A07 RP-16 | A07 RTR L544 | P01-S146 | P01-S036 to P01-S037, P01-S051 | none CORRECTED | — |
| A07 RP-18 | A07 RTR L544 | P01-S147, P03-S129 | P01-S054, P03-S021, P03-S035, P03-S102 | P03-S021 CORRECTED | P03-S135 |
| A07 XS-08 | A07 RTR L544 | P07-S026 to P07-S027 | — | none CORRECTED | — |
| A08 RT-05 | A08 RTR L508 | P04-S120 | P04-S040 | none CORRECTED | — |
| A08 RT-11 | A08 RTR L508 | P05-S083 | P05-S052 | none CORRECTED | — |
| A08 RT-32 | A08 RTR L508 | P01-S149 | P01-S094 to P01-S102, P01-S133 | P01-S100 CORRECTED | — |

### 3.2 The 22 Open Issues Register entries naming A09

Statuses, answers and Phase 2 inputs unchanged; no question is asked or answered.

| Entry | Register (field naming A09) | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A01-12 | OIR L219 (Owner) | P05-S017, P05-S019 | P05-S083 | none CORRECTED | — |
| A03-12 | OIR L901 (Owner) | P07-S029 | P04-S102, P04-S120, P04-S124 | P04-S124 CORRECTED | — |
| A03-16 | OIR L961 (Owner) | P05-S032 | P04-S121, P05-S083 | none CORRECTED | — |
| A03-17 | OIR L976 (Owner) | P07-S029, P06-S106 | P06-S071, P06-S079 to P06-S080, P04-S120, P04-S030 | P04-S030 CORRECTED | — |
| A03-32 | OIR L1201 (Owner) | P03-S130 | P03-S122 | none CORRECTED | P03-S135 |
| A03-33 | OIR L1216 (Owner) | P03-S131 | P03-S024 to P03-S025, P03-S042, P03-S049, P03-S069, P03-S095, P03-S101 | P03-S024 CORRECTED | P03-S135 |
| A03-44 | OIR L1381 (Owner) | P05-S084 | P05-S083 | none CORRECTED | — |
| A03-47 | OIR L1426 (Owner) | P05-S032, P05-S048 | P05-S083 | none CORRECTED | — |
| A04-20 | OIR L1832 (Owner) | P05-S005 to P05-S006 | P05-S083 | P05-S006 CORRECTED; P05 CHECK O-01 | — |
| A05-02 | OIR L2179 (Owner) | P02-S170 | P02-S030 to P02-S032 | P02-S031 CORRECTED | P02-S173 |
| A05-47 | OIR L2824 (Owner) | P03-S132 | P03-S127 | none CORRECTED | P03-S135 |
| A05-48 | OIR L2839 (Owner) | P07-S030 | P03-S127 | none CORRECTED | — |
| A05-55 | OIR L2944 (Owner) | P06-S114 | P06-S070, P06-S080, P06-S082, P06-S084 | none CORRECTED | — |
| A06-02 | OIR L3030 (Owner) | P03-S133 | P03-S102 to P03-S103, P03-S106 | none CORRECTED; P03 CHECK O-04 | P03-S135, P03-S141 |
| A06-08 | OIR L3120 (Owner) | P06-S115 | P06-S045 | none CORRECTED | — |
| A06-09 | OIR L3135 (Owner) | P07-S029 | P01-S109 to P01-S117 | none CORRECTED; P01 CHECK point (c) | — |
| A07-03 | OIR L3792 (Owner) | P06-S114 | P06-S028, P06-S094, P06-S111 | none CORRECTED | — |
| A07-05 | OIR L3822 (Owner) | P06-S114 | P06-S087, P06-S113 | none CORRECTED | P06-S097 |
| A07-06 | OIR L3837 (Owner) | P06-S114, P06-S126 | P06-S085 to P06-S098 | none CORRECTED; P06 CHECK O-03 | — |
| A07-02 | OIR L3777 (other field) | P06-S114 | P06-S028, P06-S094, P06-S111 | none CORRECTED | — |
| A07-21 | OIR L4062 (other field) | P07-S031 | P02-S061, P02-S139 | none CORRECTED | — |
| A07-33 | OIR L4242 (other field) | P06-S112, P06-S114 | — | none CORRECTED | — |

### 3.3 Related records (not in the owner rows)

Records that name A09 or touch A09 code without being in an A09 owner row: first the candidates flagged by the checked
parts (lead's addendum, 01-Dec-2026), then the records found by the scripted check of P07-S035. Their owners are not
changed and nothing here treats them as handed off. "Context only" means no A09-side statement is needed or claimed.

| Record | Owner cell as written (or the A09 mention) | A09 code it touches | A09-side statements | Flagged by |
|---|---|---|---|---|
| A03 P-22 | "A03; A09" (MATCH; A03 AUDIT L1778) | risk engine checks 4 and 5, delivery branches (`capital/risk_engine.py`) | P03-S041, P03-S048 | P03 CHECK O-03 |
| A03 P-23 | "A03; A09" (MATCH; L1779) | risk engine checks 9 and 10 (contrary and duplicate) | P03-S065 to P03-S066 | P03 CHECK O-03 |
| A03 P-25 | "A03; A09" (MATCH; L1781) | risk engine check 6, the consecutive-loss streak (FIX-183) | P03-S052 to P03-S053 | P03 CHECK O-03 |
| A03 R-12 | "A12, A09; A03 (storage format of the time stamps)" (ISSUE (latent); L2560-2572) | the allocator's `DATE()` on `created_at` and `exit_time` (`capital/performance_allocator.py` L142, L146; class never built) | P06-S107, P06-S057 to P06-S058, P06-S090 | P06 draft |
| A03 R-15 | withdrawn; pointers only, not counted (L2599 onward) | the shadow engine (pointer to H-49) and the allocator (pointer to A02 K-09) | P06-S108 | P06 draft |
| A06 EV-20 | "A06; A09 (the lock); A03" (MATCH; A06 AUDIT L4919) | the `RESERVED` write inside `portfolio_lock` (`signals/signal_processor.py` L1307-1344, L2138-2171, L2474-2501) | P03-S102, P03-S105, P03-S123 | P03 CHECK O-03 |
| A06 PQ-20 | "Owner A06 (call sites); A01 (the class ...)" (MATCH; A06 AUDIT L3997) | the governor receives `now.time()` (L986-988, L2089-2091, L2428) | P06-S016, P06-S115 | P06 draft |
| A02 K-49 | "A09, A06, A10, A20" (MATCH (13); ISSUE K-08 for `price_drift_threshold`; A02 AUDIT L2316) | the `risk` block and the two private reads of the engine's attributes | P03-S115, P03-S134, P07-S007 | P03 draft |
| A02 K-72 | "A09" (MATCH (4); A02 AUDIT L2339; the display default handed to A15, L2383) | the governor's four keys (`capital/strategy_governor.py` L35-38) | P06-S099, P06-S102, P07-S008 | P06 draft |
| A02 L-12 (items 3 and 4) | "A02." (ISSUE; A02 AUDIT L366-387) | `cutoff_time`'s HH:MM format (`capital/strategy_governor.py` L37, L191-196); the positivity and order of `min_multiplier` and `max_multiplier` (no runtime reader) | P06-S102, P06-S007 to P06-S008 | P06 draft |
| A02 L-42 | "A02" (MATCH; A02 AUDIT L524) | the schema default False of `risk.one_trade_per_symbol_direction_per_day` (`core/config_loader.py` L784) against the committed true | P03-S118, P03-S134, P07-S014 | P03 draft |
| A02 F-20 | "A02." (A02 AUDIT L1630) | `scripts/revert_temp_config.py`, whose table also holds a 0.05 "production" value for `risk.daily_loss_limit_pct` (that value is A02 F-22, Open Issues A02-01 (b)) | P03-S120, P03-S134 | P03 draft and CHECK (S120 CORRECTED) |
| A02 F-41 | "A20; A02 (values)" (MATCH; A02 AUDIT L1740) | the pre-flight's literal caps 5 and 10 (`scripts/preflight/checks/config_integrity.py` L71-72) beside `risk.max_open_positions` and `risk.max_daily_trades` | P03-S119, P03-S134 | P03 draft |
| A07 SL-13 | "A07 (the script); A03 and the writers' owners (the updates)." (A07 AUDIT L958) | the governor's day key `trades.updated_at` (`capital/strategy_governor.py` L95-99, L111-122) | P06-S090, P06-S104, P06-S115 | P06 draft |
| A07 IC-011 and XS-17 | IC-011: OPEN QUESTION on the owner cells of A01 W-23, A01 S-53 and A04 CS-31 (A07 intent-sources file L720); XS-17: records observation (A07 AUDIT L4290) | the governor builder (`main.py` L846-862, A01's); D-44 P3 keeps the three owner cells and does not close IC-011 | P06-S115 | P06 draft; D-44 P3 |
| A06-08 and D-38 (cite only) | Open Issues A06-08, Decision AGREED (D-38, reading (b)); its Owner field names A09 (the strategy governor) among the calls before the screening call | the governor call before the screening call (`signals/signal_processor.py` L985-990) | P06-S045, P06-S115 | P06 draft; also Table 3.2 |
| A01 R16 | row L2263 of A01's question table: "Needed by A09 to classify C22's handed-off consequence" | the 09:15 sync and the drift ladder (C22; Open Issues A01-12) | P05-S017, P05-S019, P05-S083 | script |
| A01 S-27 | "A01 (call site); A09; A13" (row L520); MATCH, "A09 and A13 own the internals; B-22" (L1994) | the construction block `main.py` L2677-2925 (fund manager, sizer, risk engine) | P02-S123 to P02-S132, P03-S109 to P03-S114, P05-S003 to P05-S004 | script |
| A01 W-08 | "A01; A09, A12" (row L529) | the event-bus subscriptions `main.py` L3846-3866, the drift handler's included (L3853-3857) | P05-S076 | script |
| A01 W-23 | "A01 (call site); A09, A07" (row L532); MATCH (L2006) | the governor builder `main.py` L846-862 and its call site L3618 | P06-S035 to P06-S037, P06-S115, P06-S122 | script; P06 draft |
| A02 K-40 | "NO MATCH PART: K-05 \|\| A04, A06, A07, A09" (row L2307) | `force_intraday_only` (L142) | P07-S009, P02-S152, P03-S116 | script |
| A02 K-41 | "NO MATCH PART: K-05 \|\| A06, A07, A09" (row L2308) | `trade_type` (L149) | P07-S009, P02-S152, P03-S116 | script |
| A02 K-42 | "NO MATCH PART: K-05 \|\| A04, A09, A11" (row L2309) | `delivery_enabled` (L155) | P07-S009, P02-S152, P03-S116 | script |
| A02 K-47 | "MATCH (9), FACT; ISSUE K-07 (2), K-08 (`slm_margin_buffer_pct`), K-10 (`max_allowed`) ... \|\| A09, A10, A11, A13" (row L2314) | the `capital` block | P07-S005, P01-S134, P02-S151, P04-S116 | script |
| A02 K-48 | "MATCH (12), FACT; ISSUE K-08 (2), K-09 (3) \|\| A09, A20, A16" (row L2315) | the `position_sizing` block | P07-S006, P02-S151 | script |
| A02 K-71 | "MATCH (4), FACT ... \|\| A09" (row L2338) | the `drift_handler` block | P07-S008, P05-S080 | script |
| A03 H-03 | "A03; A09 (`fm_ledger` meaning), A11 (slippage tables), A20 (pre-flight tables)." (A03 AUDIT L756) | `fm_ledger`'s identifier columns without a FOREIGN KEY (`core/schema.sql` L518-542) | P05-S079, P04-S030 | script |
| A03 H-30 | "MATCH; FACT \|\| A09; A03" (row L1058) | `fm_ledger.entry_type`, the eight-type CHECK (`core/schema.sql` L521-524) | P05-S079 | script |
| A03 H-36 | "MATCH; FACT \|\| A09; A03" (row L1064) | `trades.reservation_id`, read by `_resolve_reservation_id` (`capital/fund_manager.py` L2221-2223) | P04-S125 | script |
| A03 P-05 | "A03 (the setters); A11 (the retry manager); A12 (stuck-EXITING reader); A09 (governor windows)." (A03 AUDIT L1632) | writes that move `updated_at`, the governor's day key | P06-S090, P06-S104 | script |
| A03 P-09 | "A03 (the joins); A10 (the multiplicity, P04-S212); A09, A12 (consumers)." (A03 AUDIT L1687) | the open-trade read's join used by the replay: a trade with two ENTRY rows is replayed twice | P05-S035 to P05-S036 | script |
| A03 P-16, P-17, P-19, P-24 | "MATCH; FACT \|\| A03; A09" (rows L1772, L1773, L1775, L1780) | the executed, settled and open trade sets (Open Issues A03-33) | P03-S131 | script; also Table 3.2 |
| A03 R-32 | "MATCH with a recorded conflict (replaced by the later source); FACT \|\| A09" (row L2638) | the fund manager's ledger write-ahead (`_write_ledger`, `capital/fund_manager.py` L2520-2574) | P05-S024, P05-S027 | script |
| A03 R-42 | "MATCH; FACT \|\| A06, A09, A10, A11, A12, A13" (row L2648) | the runtime reads of trades, orders and the ledger by A09 code | P05-S078, P03-S105 | script |
| A04 RD-27 | "MATCH; FACT; UNKNOWN / NOT ESTABLISHED ... \|\| A04 (A09 for sizing)" (row L2880) | `get_live_margin_pct`, whose only consumer is the sizer's unreachable live-margin branch | P02-S042 to P02-S046 | script |
| A05 IN-15 | "MATCH; FACT \|\| A05; A09 (the lambda's use)" (row L1990) | the sector lambda (`main.py` L2908) into `capital/risk_engine.py` `_resolve_sector` (L819-836) | P03-S074 to P03-S077 | script |
| A06 ET-06 | "A06 (the throttle's admission order); A07 and A09 (the admission decisions before it, decision B); A18 ..." (A06 AUDIT L5152) | the cap, the rule, the engine and the reservation inside `portfolio_lock` | P03-S133 | script; also Table 3.2 (A06-02) |
| A06 EV-06 | "A06; A09 (the release)." (A06 AUDIT L4520) | the FIX-069 re-queue: the release before it and a later reservation for the same signal | P04-S049, P04-S125 | script |
| A06 EV-08 | "A06 (the statuses the pipeline leaves); A12 ...; A03 (retention); A09, A10 and ..." (A06 AUDIT L4597) | rows left `RESERVED` or parked at a stop; the reservation's fate in memory and at a restart | P04-S102, P04-S124, P05-S033 to P05-S052 | script |
| A06 EV-22 | "MATCH ... Owner A06; A04 (RD-14 ...); A09 (the re-anchor decision)" (row L4921) | the re-anchor's `get_quote([symbol])` call (L1085) | P01-S084 | script |
| A07 HG-22 | "A07 (the rule); A05 (the reference data the quote carries); A09 (the margin constant)." (A07 AUDIT L2966) | `DEFAULT_CIRCUIT_MARGIN_PCT` (`orders/price_math.py` L256) | P01-S036 to P01-S037 | script |
| A07 HG-26 | "MATCH ... Owner A07; A09 (the margin constant)" (row L2987) | the same constant | P01-S036, P01-S144 | script |
| A07 HG-27 | "MATCH ... Owner A07; A06 (...). That the unchecked price reaches A09's and A10's ..." (row L2988) | the unchecked trigger price reaching `_derive_prices` | P01-S141 | script |
| A07 QS-17 | "MATCH; FACT. Owner A07; A09 (the multiplier)" (row L2509) | the tier's multiplier (`capital/position_sizer.py` L542) | P02-S061, P02-S139 | script |
| A07 RP-04 | "A06 (ET-06; the throttle); A07 (...); A09 (the admission decisions after screening); A04 (the limiter); A03 (the store); A15 (the recorder)." (A07 AUDIT L3597) | the admission order under `portfolio_lock` | P03-S102 to P03-S108 | script |
| A07 RP-11 | "A02 (the configuration); A07 (its readers); A01, A06, A09, A18 (their keys)." (A07 AUDIT L3695) | A09's configuration keys | P07-S003 to P07-S014 | script |
| A07 RP-12 | "A07; A06, A08, A09, A10 (their steps of each path)." (A07 AUDIT L3709) | A09's steps on each admission path | P01-S103, P07-S020 to P07-S021 | script |
| A07 RP-14 | "A06 (the claim); A07 (no guard of its own, as designed); A09" (row L3734) | the A09-side per-symbol guards: the symbol-direction rule and check 10; `reserve` has none | P03-S093 to P03-S098, P04-S040 | script |
| A07 RP-21 | MATCH (row L3741): "the stages added later (the per-strategy window, the governor, the retest diverter, the re-anchor, ...)" | the governor and the re-anchor stages | P07-S020, P01-S083 | script |
| A07 SX-17 | "A07 (the executor); A06 (...); A09 (admission decisions after screening)." (A07 AUDIT L2053) | the admission order under `portfolio_lock` | P03-S102 to P03-S108 | script |
| A07 SX-30 | "MATCH. Owner A07; A09 (the decisions not taken here)" (row L2118) | the price, sizing, risk and capital decisions that screening does not take | context only | script (context only) |
| A08 RT-19 | "A08 (...); A06 and A07 (...); A03 (...); A09 and A10 (sizing, placement and the slippage guard, interface)." (A08 AUDIT L2484) | a NaN band edge or price on the retest path reaching the sizer and `_derive_target` | P01-S094 to P01-S102 | script; P01 CHECK O-03 |
| A01 S-07 | L1293: "crash recovery is done scenario-independently by the startup reconcile and the rehydrates (A12, A09, A04)" | the fund manager's rehydration | P05-S033 to P05-S052 | script |
| A02 T-26 | row L1273: "the inverted SL arithmetic is the consumer's (`signal_processor.py` L1836 to L1839; A06, A09)" | `_derive_prices`' SHORT stop | P01-S056, P01-S058 | script |
| A03 R-02 | L2429: "a lost race would leave a held position recorded CANCELLED or FAILED (the capital consequence is A09's and A12's)"; also the Audit Findings Register (L462) | the capital records of a trade written CANCELLED or FAILED while held | context only | script (context only; nearest A09-side facts P04-S124 and P05 CHECK O-02, pointer only) |
| A04 CS-05 | L3089: "which reservation, if any, is then released is A06's and A09's to establish" | the release after a placement exception | P04-S049 | script |
| A06 EV-11 | L4743: "only the later admission checks (A09's) could stop a second order" | the symbol-direction rule and `reserve` on a second resumption | P03-S093 to P03-S098, P04-S040 | script |
| A06 EV-19 | row L4918: "strategy control (A07), per-strategy window (A01), governor (A09), each added later between the lookup and the screener" | the order of the processor's steps before and after screening | P07-S020, P03-S102 | script |
| A06 PQ-08 | L3922: "the lot size it passes to the sizer is `strategy_obj.lot_size` (L1119; the sizer is A09's)" | the sizer's lot-size input | P02-S030, P02-S170, P07-S003 | script |
| A07 QS-04 | L2369: "the tier's sizing effect is A09's"; also the Audit Findings Register (L1372) | the tier-to-multiplier map | P07-S031 | script |
| A07 RP-01 | L3561: "after a pass, A06's and A09's later statuses" | the statuses after a pass (A06's writes) | context only | script (context only) |
| A07 SR-19 | L1607: "the heartbeat, then A09's `_derive_prices`" | `_derive_prices` after screening | P01-S054 to P01-S071 | script |
| A08 XW-07 | L3237: records observation that lists A07 EG-01's Owner as naming A09 | none directly (EG-01's A09 side is section 2.3) | context only | script (context only) |

- **P07-S035** | FACT | The scripted check for other records naming A09. (1) Every headed record and table row of the
  eight approved AUDITs was read by script for an Owner field or owner cells naming A09: 109 records, of which 62 are
  owner-row items, 8 are addendum candidates (A02 K-49, K-72; A03 P-22, P-23, P-25, R-12, R-15; A06 EV-20) and 39 are in
  neither list (all in Table 3.3). (2) Records that name A09 only outside their owner field and are in none of those
  lists: 11 (A01 S-07, A02 T-26, A03 R-02, A04 CS-05, A06 EV-11, EV-19, PQ-08, A07 QS-04, RP-01, SR-19, A08 XW-07; all in
  Table 3.3). (3) The Audit Findings Register has 19 rows naming A09: 16 are owner-row items, A08 RT-19 is found by (1),
  and A03 R-02 and A07 QS-04 are found by (2). (4) The candidates A06 PQ-20, A02 L-12, L-42, F-20, F-41, A07 SL-13,
  IC-011 and XS-17 do not name A09 in their owner cells; the parts flagged them because they touch A09 code. The check
  reads Owner lines and owner cells as written; a record that concerns A09 code without naming A09 in any field is not
  found by it (the limit that A07 XS-09 records for A07). Evidence: the eight AUDITs; the Audit Findings Register; the
  scripts' output.
- **P07-S036** | FACT | Records observation (no change to A03): A03 H-10 item 3 names the shadow engine's method
  `record_signal` (A03 AUDIT L861); the method is `record_shadow_trade` (`capital/shadow_engine.py` L91), no
  `record_signal` exists in the repository's Python files (`git grep record_signal -- '*.py'`, no match), and the
  record's line L103 is right (P06-S127 (a), CONFIRMED in the P06 CHECK). Evidence: the lines named.

<!-- END OF SECTION 3 -->
