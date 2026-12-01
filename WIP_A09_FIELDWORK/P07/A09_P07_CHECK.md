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

## 2. Section 2 of the draft: remaining inherited items (P07-S017 to P07-S031)

### 2.0 Task item (c): the six items covered only by P07, against the code

A06 WA-06 (P07-S017 to P07-S019), A07 SL-29 (P07-S020, P07-S022), A07 SL-30 (P07-S021, P07-S022), A07 XS-08 (P07-S026,
P07-S027), Open Issues A05-48 (P07-S030) and A07-21 (P07-S031) were each re-read in `signals/signal_processor.py`,
`capital/`, `screening/`, `docs/` and the records. The record descriptions in the section prefaces hold: A06 AUDIT WA-06
(heading L1974; "ISSUE, with MATCH parts and an UNKNOWN part", L2009; Owner L2018) and its hand-off row L2271; A07 AUDIT
SL-29 and SL-30 (L1175-1176, both MATCH, Owner A07 for the logic, A06 for the call site or orchestration) and the hand-off
row L1209, whose last clause is the quoted sentence; EG-01 (L3172-3184; Owner as quoted; "the skipped re-anchor is A09's
decision, handed off"); XS-08 (L4202-4216; ISSUE (minor), with MATCH parts; Owner as quoted). Results: one clause of
P07-S017 corrected and two line references of P07-S026 corrected; everything else holds (verdicts below).

### 2.1 Verdicts

**P07-S017** — CORRECTED (one clause). The cited lines hold: `now = now_ist()` L910; the age test L915-921 (reject only
when `age_sec > self._signal_expiry_sec`); governor L985-988; `_derive_prices` L1028-1030 and L1098-1100; sizer L1112-1121;
cap and rule L1311-1313 inside `portfolio_lock` (L1307, in `_admit_and_place`, L1277); `approve` L1315-1318; `reserve`
L1328-1331; `_derive_target` L1368; `triggered_at` at L999, L1141, L1157, L1167, L1629 (`triggered_epoch`, L1644), L1187,
L1429 and L1515; no A09 function receives `triggered_at`. Wrong: "Every A09 step after it uses that `now` or no time at
all". Correct: four A09 steps take their own clock reading: the governor's day and lookback queries (`today_ist()`,
`capital/strategy_governor.py` L92-93, L106-109), the symbol-direction rule (`today = now_ist().date().isoformat()`,
`signals/signal_processor.py` L840), the risk engine's `_approve` ("Read date once", `capital/risk_engine.py` L293) and
`reserve`'s ledger timestamp (`capital/fund_manager.py` L582); none of them uses `triggered_at`, so P07-S019's conclusion
stands. Note: the enumeration of `triggered_at` uses within the FCFS run omits the `P2_REJECT` evidence record of
`_process_one`'s reject handler (L1208; the wrapper `_process_one_safe` has another at L451); neither is an A09 function.

**P07-S018** — CONFIRMED. `continue_from_gate` (L2010): kill switch L2038-2039, `now = now_ist()` L2042, window L2043, shadow
guard L2048, lookup L2051-2057, strategy control L2062-2075, per-strategy window L2078-2083, governor L2088-2093, then the
stored prices L2095-2099; `continue_from_retest` (L2375): `now` L2399, governor L2428, comment L2396 ("Last-mile gates (NO
60s expiry — park-and-resume)"), docstring L2377-2379. Neither function has a `triggered_at` reference.

**P07-S019** — CONFIRMED (INTERPRETATION sound). The processor's test lets a negative age pass (`age_sec > expiry` is false);
the re-anchor has no quote-age or deviation test (L1092: `if live_ltp and live_ltp > 0`). Note: of the ten strategies
without pullback wait, `pb01_breakout_retest` is disabled (`enabled: false`, `config/strategies/pb01_breakout_retest.yaml`
L30), so strategy control refuses it before the re-anchor; nine enabled strategies can reach it.

**P07-S020** — CONFIRMED. L959-972, L977-982, L985-990, L998-1020, L1028-1030, L1042-1056, L1081-1106, L1112-1128,
L1307, L1311, L1312-1313, L1315-1325, L1328-1338. Before L959 only non-A09 steps run (kill switch, windows, age, shadow
guard L928, scanner mapping and strategy lookup L939-953).

**P07-S021** — CONFIRMED. Gate: L2062-2075, L2078-2083, L2088-2093, L2095-2099, L2107-2124, L2133-2136, L2138, L2141,
L2142-2143, L2145-2155, L2158-2168. Retest: L2411-2418, L2420-2425, L2427-2430, L2435-2442, L2443, L2447-2452,
L2454-2465, L2467, L2469-2472, L2474, L2477, L2478-2479, L2480-2489, L2490-2499.

**P07-S022** — CONFIRMED. The governor sites L986-988, L2089-2091, L2428; SL-30's fixed reachability wording and its SL-06
pointer are as quoted (A07 AUDIT L1176).

**P07-S023** — CONFIRMED. `git grep pullback_wait_enabled` over non-test `.py` files: the reader L1082, a comment L1060 and
the schema field `strategies/schema.py` L111. The six files set it true (each `enabled: true`, intent INTRADAY); comment
L1074-1075 and L2236-2238 as quoted; `EntryGate.add` occurs only in a docstring (`screening/entry_gate.py` L103) and a log
text (L320).

**P07-S024** — CONFIRMED. L2095-2097, L2099; `continue_from_gate` (L2010-2374) calls neither `_derive_prices` nor
`_derive_target` (their only call sites are L1028, L1098, L1368, L1588, L2467); sizer L2107-2117; reserve L2158-2161;
`release_ltp` L2262; `screening/entry_gate.py` L209-216 (the `WatchEntry` built from the `gate_state` row) and L66.

**P07-S025** — CONFIRMED (INTERPRETATION sound; A07-SU-01 and A07-Q13 as recorded, A07 AUDIT L319, L389).

**P07-S026** — CORRECTED (lines only). In `docs/01_system_architecture.md` the step-executor sentence is at L99-100 and the
secondary-screener sentence at L101 (L97 is the heading "### Screening Layer" and L98 the quality-scorer line); A07 XS-08
cites the span "L97 to L102". The processor sentence L66-68, the dating (2026-06-03, `37e6698670504652a73c05d39b98bf0c56cc0737`,
IS-565) and the A09-side facts hold: the risk engine's checks 4, 6 and 8 are OPEN_POSITIONS, CONSECUTIVE_LOSSES and
SECTOR_EXPOSURE (`capital/risk_engine.py` L543, L673, L733).

**P07-S027** — CONFIRMED. Tier note L3 (date), L4 ("MEASUREMENT ONLY"), L5 (deployed SHA `0197923`), L8 ("true for 111 of 483
trades"), §1 table L58-68 (L62 thresholds "from config" at `config/system_config.yaml:508-509`; L64 "passed positionally,
arg 6" at `:963`, `:1901`, `:2222`; L65 `:467`; L66 `:470`; L67 `:527`; L68 `:530`); baseline: tier sixth positional argument
at L1118, L2114, L2457; `capital/position_sizer.py` L542, L545, L602, L605.

**P07-S028** — CONFIRMED. A06 AUDIT L3539 (PQ-02 heading) and L4011 (hand-off row, quoted text present); `signals/signal_processor.py`
L1403, L2220, L2526; P04 CHECK on P04-S127 CONFIRMED.

**P07-S029** — CONFIRMED. Open Issues Register A03-12 (L901; U-01's Owner text as quoted), A03-17 (L976; "A09 or A18 (item 3)"),
A06-09 (L3135; Decision OPEN QUESTION); P04 CHECK on P04-S124 ("fits P-11 point (4) and U-01 only") and on P04-S030 (lines
only); P06-S106 (CONFIRMED in the P06 CHECK); the P01 draft's section 7 preface (L693) and the P01 CHECK point (c) (L501)
with its wording note on P01-S110 (L510).

**P07-S030** — CONFIRMED. `git grep -n -i` for `fno`, `f&o`, `is_fno` over `capital/` and `orders/price_math.py`: only the three
comments named (`capital/position_sizer.py` L294, `orders/price_math.py` L24, `capital/kill_switch.py` L832); no hit in the
processor's A09 ranges; `main.py` L2908. Open Issues A05-48 (L2839) Owner text as quoted; A05 AUDIT IR-06 (L2239) records
"`is_fno` has no Live reader (IN-06)".

**P07-S031** — CONFIRMED. `capital/position_sizer.py` L261 (`score_tier: str`), L542; `config/system_config.yaml` L238-240;
A07 AUDIT QS-04 (L2360; impact L2369), Open Issues A07-21 (L4062, Impact field), Audit Findings Register L1372; the score is
rounded by `int(round(final_score))` (`screening/quality_scorer.py` L108), and Python's `round` rounds half to even
(language rule, INTERPRETATION). Arithmetic: 0.70 / 0.50 = 1.4.

<!-- END OF SECTION 2 -->

## 3. Section 3 of the draft: coverage matrix and related records (P07-S032 to P07-S036)

### 3.0 Task item (b): independent rebuild of the coverage matrix

Read-only scripts rebuilt the matrix from the approved records and the part files, without using the draft's tables:
- the 76 items read from the `| A09 |` rows of the eight RECONCILED TOPIC RECORDS (A01 section 15 L305, which has no 15.2
  subsection; A02 to A08 section 15.2 at L342, L406, L415, L467, L532, L544, L508): A01 7, A02 5, A03 21, A04 9, A05 4,
  A06 11, A07 16, A08 3;
- the 297 entries of the Open Issues Register: 19 name A09 in their Owner field and 3 (A07-02, A07-21, A07-33) only in other
  fields: 22 (a first pass found a 23rd, A06-47, only because the parser carried rows of the following "## A07" section
  into the last A06 entry; corrected, the count is 22);
- the six parts: 849 statements (P01 157, P02 188, P03 148, P04 136, P05 92, P06 128), every one with a verdict: 795
  CONFIRMED, 54 CORRECTED, 0 NOT SUPPORTED (the P05 collective line for S087 to S092 included); 37 omissions (9, 7, 7, 7, 3, 4).

Against Tables 3.1 and 3.2: the item set of Table 3.1 equals the 76 items (no duplicate, none missing or extra) and each
"Owner row" cell names the right line; the entry set of Table 3.2 equals the 22 entries and each register line (the entry's
heading) and field type is right; every cited statement exists (ranges expanded); the Primary and Supporting columns hold
347 distinct statements (328 part statements and 19 of this part's); 25 of the 328 are CORRECTED in their CHECK, and the
CHECK column flags exactly those 25 in every row (no unflagged CORRECTED citation, no flag on a CONFIRMED statement, no
"none CORRECTED" row with a CORRECTED citation). The tables state no owner, classification, treatment or status of their own,
and every item and entry keeps its ID. Primary statements that do not repeat the item's ID cover it through their section
(P07-S017, S018, S020, S021 under the headings of sections 2.1 and 2.2) or through the underlying record, as the parts' own
maps state (P05-S083 maps A03-16 to P05-S032, A03-44 to P05-S084, A03-47 to P05-S032 and S048, A04-20 to P05-S005 and S006;
P06-S106 is H-10 item 3 for A03-17). The five entries that no part statement names by entry ID are exactly A03-12, A03-17,
A05-48, A06-09 and A07-21 (A06-09 is named in the P01 CHECK only). Result: every item and entry maps to existing statements;
no item lacks coverage. Two flags the matrix cannot yet carry: this CHECK corrects P07-S017 (one clause) and P07-S026
(lines only), cited as Primary in the rows A06 WA-06 and A07 XS-08.

### 3.1 Task item (d): the related-records table (Table 3.3)

Table 3.3 has 63 rows: the 16 candidates of the lead's addendum (rows at draft L631-646, all present) and 47 script-found rows
holding 50 records (L662 holds four). A script compared every quoted owner cell with the approved AUDIT text: each quotation
is verbatim at the cited line or inside the headed record that starts there (the Owner line follows the heading), and the
notation "X || Y" reproduces the classification cell and the owner cell of the cited table row (K-40 to K-42, K-47, K-48,
K-71, H-30, H-36, P-16, P-17, P-19, P-24, R-32, R-42, RD-27, IN-15). The A06 PQ-08 quotation wraps across A06 AUDIT
L3921-3922 (cited L3922). Rows without a quotation hold: A03 R-15 (withdrawn, L2599), A07 IC-011 (A07 intent-sources file
L720, which leaves the boundary question to A07-SP-181) and XS-17 (L4290), A06-08 (Owner names "A09 (the strategy
governor)"; D-38 reading (b)), A08 XW-07 (L3237); D-44 P3 keeps the three owner cells and does not close IC-011. The word
"hand" occurs in the table only inside quoted record text (A02 K-72's display default handed to A15, L2383; A01 R16); no
row treats a record as handed off to A09, and no owner is changed. Code cells sampled hold (`capital/performance_allocator.py`
L142, L146; `core/schema.sql` L518-542, L521-524; `capital/fund_manager.py` L2520; `capital/risk_engine.py` L819;
`capital/strategy_governor.py` L95-99; `scripts/preflight/checks/config_integrity.py` L71-72; `signals/signal_processor.py`
L1344, L2171, L2501; `main.py` L3846-3866), except one line reference (P07-S035 below).

### 3.2 Verdicts

**P07-S032** — CORRECTED (minor; one table column). Steps (1) to (4) and every count reproduce exactly (section 3.0). Step
(5)'s output, the last column of Table 3.1 ("Other part statements naming it"), misses 11 mentions in 10 rows, apparently
because the search matched only IDs written with their topic prefix: add P03-S134 to A02 K-08 ("(K-08)"); P06-S082 to A03
H-04 and to A03 H-10; P06-S108 to A03 H-49; P01-S006 to A04 CG-12; P03-S132 to A05 IR-06; P03-S117 to A06 ET-05; P03-S135 to
A06 XA-01; P02-S171 to A07 QS-05; P01-S038 to A07 RP-09 and to A07 RP-16. Coverage is unaffected (each item already has its
Primary statements); Table 3.2's last column matches the raw search.

**P07-S033** — CONFIRMED (section 3.0). No statement of P01 to P06 names WA-06, SL-29, SL-30 or XS-08; EG-01 is named by
P01-S091, P06-S044 and P06-S115. Note: two of the P07 statements cited as Primary are corrected in this CHECK (P07-S017,
P07-S026).

**P07-S034** — CORRECTED. A06 PQ-02's Owner field names A09: "A07, A09, A04 (the durations of the calls made by drained
signals)" (A06 AUDIT L3595-3596; the field continues on its second line). Correct: thirteen of the 76 items have an Owner
field or owner cell that does not name A09. Of these, A06 WA-07's Owner field gives "later use of the price" to "A07 to A10"
(A06 AUDIT L2068-2069), a range that includes A09, and A07 SL-09 is a records observation with no Owner field (A07 AUDIT
L908). The other eleven name neither A09 nor a range that includes it: A02 V-27 ("A02", L865), A04 OA-36 ("A04", L2463), A04
RL-16 ("A04.", L3575), A06 WA-06 (L2018), A06 XA-01 (L6350-6351), A07 HG-06 (L2742), HG-07 (L2756), QS-01 (L2318), SL-29
(L1175), SL-30 (L1176) and A08 RT-11 (L2372). The two examples cited hold (P04 CHECK on P04-S120 for RL-16; A08 XW-07,
L3237, for WA-06). No owner is changed.

**P07-S035** — CORRECTED (counts inside groups (1) and (2); one line reference). An independent scan of every headed record's
Owner field (continuation lines included) and every ID-led table row's owner cell (or "Owner ..." text in a result cell)
finds 109 records naming A09, after excluding the hand-off rows whose first cell is "A09" (20 rows in the A02 to A07
AUDITs; hand-off rows, not records). Correct split: 63 owner-row
items (PQ-02 among them, see P07-S034), the 8 addendum candidates, and 38 others in Table 3.3. A01 R16 does not name A09 in
an owner cell: it is a row of A01's table of the STUDY's questions (A01 AUDIT section 9, L2242; columns "R | Code facts |
Intent sources | Disposition | Needed now?"; row L2263), with A09 in the "Needed now?" column, so it belongs to group (2),
which then has 12 records (the total of 109 is unchanged because the two errors offset). (3) CONFIRMED: the Audit Findings
Register has 19 rows naming A09 (L136, L386, L433, L441, L452, L462, L467, L801, L815, L1033, L1067, L1200, L1316, L1319,
L1369, L1372, L1373, L1428, L1570): 16 owner-row items, A03 R-02, A07 QS-04 and A08 RT-19. (4) CONFIRMED: none of the eight
candidates names A09 in an owner field or cell. Line reference in Table 3.3 (row A03 H-36): `trades.reservation_id` is read
by `_resolve_reservation_id` at `capital/fund_manager.py` L2218-2220 (the function is L2214-2224); L2221-2223 is its
fallback by signal ID. See omission O-01 for records the scan finds outside every list.

**P07-S036** — CONFIRMED. A03 AUDIT L861 names `record_signal`; `capital/shadow_engine.py` L91 (`def record_shadow_trade(`) and
L103 (`live_status: str = "TRADED"`); `git grep -n record_signal -- '*.py'` with the mandatory exclusions exits 1; P06 CHECK on
P06-S127 (a) CONFIRMED.

<!-- END OF SECTION 3 -->

## 4. Section 4 of the draft: intent sources (P07-S037 to P07-S047)

### 4.0 Task item (e): sample of the intent-source citations

Entries re-read at the cited file and line (well over the 30 required): 12 code-docstring entries of P07-S038 (the nine
module-docstring spans and their ID sets by script; `capital/position_sizer.py` L10-25 and L28-32; `capital/risk_engine.py`
L10 (RE1), L41 (RE18), L51-55; `orders/price_math.py` L4 and L8; `signals/signal_processor.py` L32, L745-759, L804-833); 31
legacy-document entries of P07-S041 (`module_16_position_sizer.txt` 166 lines, L46, L61-64; `module_30_...txt` L113, L136;
`docs/locked_decisions.yaml` L22-26, Q1 L187 with "Default value: 10" at L189, P4 L270, P5 L278, P11a L317, P10 L404, EOD11
L1542, INV block L1573, RC8 L2278, S7 L2690 with "inverted in position_sizer (PS10)" at L2695, QS5 L2829;
`docs/CONFIG_GUIDE.md` "Created 2026-06-19" L6 and L56, L60, L79, L86, L95, L126, L149, L233, L402, L411-416;
`docs/foundation_engineering_rules.md` L100-105; the six decision records' status lines and dates; the sizing chain L134-136;
`docs/v2_design_spec.md` L9; `docs/04_db_schema_reference.md` L5; `docs/pending_skipped_items.txt` L30-35, L42; the rulings
document L23-27; `docs/MASTER_PENDING_01-Aug-2026.md` L1660 (item H4 inside a long row); the integrity audit L3640-3652,
L3736-3739; `AGENTS.md` L18, L41, L47-48, L97; four header dates); 13 approved intent-source entries of P07-S043 (A01 L285,
L337, L1043; A02 L219, L232, L319; A03 L405; A04 L265; A05 L159; A06 L452; A07 L431, L473; A08 L464); P07-S044's ten
record lines; and, by script, all 90 rows of Table 4.2 and all 602 test-function names and lines of P07-S047. Results: three
wrong citations among the legacy-document entries (two dates, one line range: P07-S041, P07-S042), an incomplete tag
inventory (P07-S039) and an off-by-one column (P07-S046); every other entry holds. Tests are treated as stated expectations
only (read as text; names and assertion counts; nothing run), and `AGENTS.md` as a legacy document only: the draft quotes
one check phrase from it ("Capital tracking correct?") and copies no personal detail (the identifier scan of the draft
reports no finding).

### 4.1 Verdicts

**P07-S037** — CONFIRMED. `git ls-files docs | wc -l` gives 474; the six root `.md` files are as listed. The searches are
described, not reproducible in full (the 60 names are given by category); see P07-S039 and P07-S042 for the results checked.

**P07-S038** — CONFIRMED. Module docstrings end at L33, L56, L75, L44, L51, L10, L19, L20 and L15; their ID sets are PS1 to
PS13; RE1 to RE12, RE14, RE16 to RE18 (RE13 is the YAML's `risk:` label, `config/system_config.yaml` L261); FM1 to FM20;
INV1 to INV10 with FM11; DH1 to DH6 with FM9 and FM19; none; PA1 to PA10; none; none. Note: the docstring of
`_enforce_one_trade_per_symbol_direction` opens at L804 (L803 ends the signature).

**P07-S039** — CORRECTED (minor; inventory). The per-file counts cannot be reproduced from the stated rule, and at least one
tag list is incomplete: `orders/price_math.py` carries tagged comment or docstring lines outside its module docstring at
L35 (FIX-014), L119 (FIX-181), L171 ("P0 (2026-06-15)"), L190 ("P0 (2026-06-16, ...)"), L226 (SLICE2.5), L255 (FIX-190),
L274 and L299 (22-Jun) and L302 (FIX-190): nine lines, not five, and the tags 2026-06-15 and 2026-06-16 (both on
`calc_sl_limit_price`'s docstring, the stop-limit rule) are missing. `capital/drift_handler.py` has three such lines
outside its module docstring (L68, L69, L80) or six with it (adding L2, L38, L41, the last carrying BL-9), not four. The
example tags quoted hold (`capital/position_sizer.py` L546, L606; `capital/fund_manager.py` L1474; the governor's L144
reads "D3 04-Aug-2026"). The counts are indicative only; the AUDIT should re-search a file before relying on its list.

**P07-S040** — CONFIRMED. The six lists expand to 43, 40, 46, 38, 24 and 36 statements (227, no duplicates); sampled
statements (P01-S128, P02-S187, P03-S144, P04-S125, P05-S092, P06-S123) each quote a docstring or comment.

**P07-S041** — CORRECTED (two dates, one line range). (1) `docs/decisions/02_d1_concentration_sizing.md`: the file gives no
"18-Jul-2026"; its status line reads "Evidence package updated 19-Jul" (L3), and "18jul2026" occurs only inside a cited file
name (`q9_batch4_sizing_floors_caps_18jul2026.md`, L12); A02 IS-147 dates the decision records' status lines 2026-07-19 to
2026-07-28 (A02 intent-sources file L238). (2) `docs/audit/integrity_audit_2026.md`: "04july2026" is the name of a cited
earlier audit (L6); the register's own session window is "Fri 31-Jul-2026 23:36 IST → Sat 01-Aug" (L23), and A02 IS-128
dates its lines 2026-08-01 (A02 intent-sources file L219). (3) `docs/01_system_architecture.md`: the A09-relevant lines are
L66-68, L82-88 and L99-101 (step executor L99-100, secondary screener L101; A07 XS-08 cites the span L97 to L102), not
"L97-99" (see P07-S026). Every other row sampled holds. Note: no approved record dates `module_15`, `module_17` or
`module_23` individually; their "2026-04-17 (`bcf03b5`)" is the set's date carried over (INTERPRETATION), whereas the A07
intent-sources file L134 dates modules 20 and 27 to 31 and 34 explicitly, and A07 IS-642 (L473) module 16.

**P07-S042** — CORRECTED (two date cells). 233 rows and 3,092 hit lines (row count and sum re-computed). Date column:
`docs/audit/integrity_audit_2026.md` and `docs/decisions/02_d1_concentration_sizing.md` as in P07-S041; and `README.md`'s
"header 11-May-2026" is the go-live date the header states ("live since 11-May-2026", L9), not a date of the document.
Of the 40 "header" dates, the other 37 hold: 34 match the first date in the file's first lines (by script), and three were
read: `docs/decisions/01_e4_w10_pnl_contract.md` ("UPDATE 19-Jul-2026", L7), `DEPLOYMENT.md` (L15) and the deploy
calendar ("Written 27-Jul-2026", L5). The per-row hit lines depend on the drafter's 60-name pattern and were not
re-derived; as the statement says, a hit is a name match, not an intent statement.

**P07-S043** — CONFIRMED (13 entries sampled at the cited lines; each names an A09 file, function or A09).

**P07-S044** — CONFIRMED. RTR lines A01 L317, A03 L419, A04 L428, A05 L480, A06 L548, A07 L560, A08 L520 are the hand-off
summaries; A06 AUDIT L4952, L5215, L6551 and A07 AUDIT L1209 are A09 hand-off rows.

**P07-S045** — CONFIRMED (HISTORICAL). `docs/foundation_engineering_rules.md` L101; the rulings document L23-27; A02 IS-144
(L235) with RS-03 (L346) and RS-04 (L347); A02 IS-137 (L228), IS-147 (L238); decision 11 L3 ("CLOSED 28-Jul-2026 — Option A,
LEAVE AS-IS"); A04 IS-110 (L265). All are listed as legacy attributions, not project decisions.

**P07-S046** — CORRECTED (one column). The "Lines" column is one more than the file's line count in all 90 rows (it counts the
empty piece after the final newline): for example `tests/unit/test_fix130_strategy_governor.py` has 274 lines, not 275,
`tests/unit/test_fund_manager.py` 2,512, not 2,513. The test-function and assertion-line counts match in all 90 rows. Note:
the selection is broader than "import or construct an A09 class": some rows reach A09 code only through mocks or indirect
paths (for example `_MockRiskEngine` in `tests/unit/test_evidence_contract.py` L1355-1356, `_MockFundManager` in
`tests/unit/test_order_placer.py` L171-172); a scan for imports of the eight `capital/` modules and `orders/price_math.py`,
constructions of the A09 classes and calls of the processor's A09 functions finds no test file outside the 90.

**P07-S047** — CONFIRMED. All 602 names and lines in the 44 files are function definitions at the stated lines; the counts
in brackets match; the parts cite exactly the eight test files named (a search of the twelve part files).

<!-- END OF SECTION 4 -->

## 5. Section 5 of the draft: UNKNOWNs, points for the lead, draft status (P07-S048 to P07-S057)

**P07-S048** — CONFIRMED (UNKNOWN / NOT ESTABLISHED; correct label).

**P07-S049** — CONFIRMED (UNKNOWN / NOT ESTABLISHED). The `_reanchored` evidence field: `signals/signal_processor.py` L1081
(`False`), L1101 (`True`), L1180 (copied to the admission context).

**P07-S050** — CONFIRMED (UNKNOWN / NOT ESTABLISHED; A07-SU-01 and EG-01's fixed wording as recorded).

**P07-S051** — CONFIRMED (UNKNOWN / NOT ESTABLISHED). L2062, L2088, L2411, L2427; P06-S118 records the gate and retest
governor calls as UNKNOWN.

**P07-S052** — CONFIRMED (UNKNOWN / NOT ESTABLISHED). Tier note L8; P06-S034 (HISTORICAL pauses "Fired live" on 03-Aug-2026,
not verified); decision 11 (L87-97).

**P07-S053** — CONFIRMED (UNKNOWN / NOT ESTABLISHED; A07 QS-11 as cited in A07-21's Impact field).

**P07-S054** — CONFIRMED (UNKNOWN / NOT ESTABLISHED). The clone is shallow (`git rev-parse --is-shallow-repository` true).
The limit is real: see P07-S041's note on the module dates and P07-S039.

**P07-S055** — CONFIRMED (UNKNOWN / NOT ESTABLISHED). Note: the independent scan of this CHECK finds two question rows and
two study-point rows of the A07 AUDIT that name A09 and are in no list (omission O-01); every record they point to is
already covered.

**P07-S056** — CORRECTED (minor; one example and one count). (1) P03-S088 is not one of the 25 CORRECTED statements cited in
the matrix: it is cited only in section 1 (Table 1.1, `max_concurrent_positions` row), although it is CORRECTED in the P03
CHECK, so the advice holds for it as a section 1 citation; P04-S124 and P01-S103 are matrix citations as stated. (3) Table
3.3 has 63 rows, not 63 records: 16 candidate rows and 47 script rows holding 50 records; and the split of the 50 is 38
with A09 in an owner cell and 12 naming A09 elsewhere (A01 R16 belongs to the second group; P07-S035). Points (2) and (4)
to (9) hold: Open Issues A01-12's Resolution records Rama's instruction "Do not infer history from code, current behaviour or
conflicting documents" (register L219 onward), and A07-06's Owner field names A09 for "the capital metrics".

**P07-S057** — CONFIRMED. The `P07/` folder holds only the draft and the log besides this CHECK; nothing in the draft relies
on executing legacy code (task item (f)).

<!-- END OF SECTION 5 -->

## 6. Omissions within the P07 brief's scope

**O-01** — FACT (lead's addendum; related records; context only). The scripted check of P07-S035 misses four A07 AUDIT rows
that name A09 outside an owner field and are in neither list nor Table 3.3: in section 2.6 "By focused question (Q1 to Q26)"
(L467), Q15 (L487: "The exact decision handed to A09; what A07 does not decide", pointing to SX-30, RP-18 and RP-09) and Q18
(L490: "... the handoff to A09", pointing to SL-08 to SL-14 and SL-43 to SL-45); and the study-point rows A07-SP-162 (L288,
repeated L3534: "the multiplier is A09's", pointing to QS-05, QS-01 and RP-18) and A07-SP-167 (L293, repeated L3539: "a
placement constraint A09 or A10 owns", counted in RP-09). Table 3.3 already lists the comparable A01 question row R16. Every
record they point to is covered (SX-30 in Table 3.3; RP-18, RP-09, QS-05, QS-01, SL-08, SL-09 and SL-12 in the owner rows;
SL-13 a candidate). Their owners and statuses are unchanged; listing them as "context only" would complete the table.

**O-02** — FACT (configuration; adds to P07-S003, P07-S010 and P07-S012). The sizer's `calculate` parameter
`entry_offset_pct` (FIX-066, default 0.0, `capital/position_sizer.py` L263) is passed by none of the three calls (seven
positional arguments and `perf_weight` by keyword: `signals/signal_processor.py` L1112-1121, L2108-2117, L2455-2459), so the
FIX-066 margin buffer is 0.0 in the `main.py` build (P02-S134, P02-S149; P02 CHECK on P02-S007). The strategy field of the
same name reaches only `_derive_prices` (L1780), which applies the offset to the entry price itself (P02-S054). The draft's
lists of values passed nowhere (P07-S012) and of method defaults in effect (Table 1.8, which lists `compute_weights`) do not
name it.

**O-03** — FACT (configuration; adds to P07-S004). Table 1.2's `quote_fn` row lists the re-anchor's reads (L1082, L1085)
only; `_retest_entry_estimate` (L2642) also uses it (L2645, L2650) for the retest path's entry estimate (P07-S021, L2443).

<!-- END OF SECTION 6 -->

## 7. Totals

| Verdict | Count | Statements |
|---|---|---|
| CONFIRMED | 47 | all others (notes on P07-S003, S009, S011, S017, S019, S033, S038, S041, S046, S055, among others) |
| CORRECTED | 10 | substantive: P07-S017 (four A09 steps read the clock themselves), P07-S034 (PQ-02's Owner field names A09: 13 items, WA-07's range spans A09), P07-S035 (63 / 8 / 38 split; A01 R16 not an owner cell; one Table 3.3 line), P07-S041 and P07-S042 (two dates taken from cited file names: decision 02, the integrity audit), P07-S032 (last column of Table 3.1 misses 11 mentions in 10 rows); minor: P07-S026 (lines only), P07-S039 (tag inventory), P07-S046 (Lines column +1 in all 90 rows), P07-S056 (one example, one count) |
| NOT SUPPORTED | 0 | — |
| Total | 57 | P07-S001 to P07-S057, no gaps |

Omissions: 3 (O-01 to O-03). Statements relying on executing legacy code: none. Task items: (a) 271 configuration
assertions over all eight tables, every "read nowhere", "passed nowhere" and "schema default differs" entry and every
Table 1.8 row: all hold (O-02 and O-03 add one passed-nowhere parameter and two reader lines); (b) coverage rebuilt
independently: 76 items and 22 entries, all mapped to existing statements, 347 distinct citations (328 part, 19 P07), the 25
CORRECTED part statements all flagged, no ID, owner, classification or status changed; the P07 corrections of this CHECK
touch the matrix rows A06 WA-06 (P07-S017) and A07 XS-08 (P07-S026); (c) the six P07-only items hold against the code,
with one clause of P07-S017 and two line references of P07-S026 corrected; (d) Table 3.3: 63 rows, owner cells verbatim,
none treated as handed off, one line reference corrected; (e) more than 50 intent-source entries sampled, plus all 90 test
rows and 602 test names by script: three citation errors and one off-by-one column; tests read as stated expectations
only; `AGENTS.md` read as a legacy document only, no personal detail copied; (f) none.

Finished: see the progress log.

<!-- CHECK-END -->
