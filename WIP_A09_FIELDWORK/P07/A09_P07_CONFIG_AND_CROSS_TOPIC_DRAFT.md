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
