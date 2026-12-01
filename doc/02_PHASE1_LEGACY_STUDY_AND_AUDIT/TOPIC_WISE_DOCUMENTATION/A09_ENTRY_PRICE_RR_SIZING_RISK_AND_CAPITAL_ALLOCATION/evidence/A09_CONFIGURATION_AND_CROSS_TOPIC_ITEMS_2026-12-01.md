# A09 evidence: configuration keys and cross-topic items (part P07)

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: assembled from part P07 of the A09 fieldwork (D-44, working method). The part was written by one read-only helper and checked statement by statement against the baseline, the records and the other six checked parts by a second read-only helper; where the check corrects or adds, the check governs. 47 statements are carried as written; 10 are carried with the check's correction applied, each marked "(corrected at check)" (P07-S017, S026, S032, S034, S035, S039, S041, S042, S046, S056); within them, the 11 mentions that the check found missing from the last column of Table 3.1, the line reference of Table 3.3's row A03 H-36, three date cells of Table 4.1 and the Lines column of Table 4.2 (each of its 90 rows one less) are corrected in place; the check's 3 omissions are added as P07-S058 to P07-S060, each marked "(added at check)" with the check's omission number (section 6); no statement was dropped (the check found none NOT SUPPORTED). Cross-references to the parts' check omissions are written as the statements added for them in the parts' evidence files (P01-S158 to P01-S166, P02-S189 to P02-S195, P03-S149 to P03-S155, P04-S137 to P04-S143, P05-S093 to P05-S095, P06-S129 to P06-S132). Wording only: the headings of section 5 name the AUDIT and the assembly instead of "the lead"; the section 3 preface no longer says the P07 check is still to come; the Table 3.3 preface names Claude's addendum to the P07 brief; P07-S056 says where the related records go "is not decided here"; P07-S057 no longer names its readers. The helpers' header table is not carried. Assembled by a read-only assembly helper on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:43 (IST): the references to the parts' check notes and verdicts are written as the statements and lines that hold their content (P07-S003 with Table 1.1, P07-S006 with Table 1.4, P07-S008 with Table 1.7, P07-S011, P07-S016, P07-S028, P07-S029, P07-S034, P07-S036, P07-S038, P07-S041 with Table 4.1, and P07-S056); P07-S047 names `tests/unit/test_sr_v2_continue.py` L109 and the fixture `ops_dashboard/tests/conftest.py` L204 (`tests/conftest.py` holds no such line; re-read at the baseline); in Tables 3.1 to 3.3 the Check cells of A01 C36d, A03 R-05, A06-09 and A02 F-20 name statements instead of check notes (P01-S110 being reworded in the P01 evidence file); the section 0 convention on omission markers, P07-S032's provenance note and the section 6 preface no longer name the check file; one fact that the part's check noted on a confirmed statement, found in no evidence statement, is added as P07-S061, marked "(added at check)". The file holds 61 statements. Revision 1, 01-Dec-2026 19:38 (IST), after ChatGPT's STUDY review: the A08 RT-19 row's subject wording aligned with the corrected P01-S160 (the sizer raises before `_derive_target`); nothing else changed.
**Purpose and scope:** Part P07 of the A09 STUDY fieldwork: (1) every configuration key and environment variable that A09 code reads: committed value, code default, loader rule and code-effective value at the committed files, with the production-effective value UNKNOWN / NOT ESTABLISHED; (2) the inherited items not traced by parts P01 to P06, traced from the A09 side (A06 WA-06; A07 SL-29, SL-30, EG-01 and XS-08; A06 PQ-02; the A09 side of the Open Issues entries that no part statement names); (3) the coverage matrix of the 76 owner-row items, the 22 Open Issues Register entries naming A09 and the related records (IDs, owners, classifications, treatments and statuses unchanged; A06-09 OPEN; nothing re-owned or reclassified); (4) the intent sources for the AUDIT, collected and not compared: code docstrings and comments, legacy documents (the legacy `AGENTS.md` read as a legacy document only), the approved records' A09 statements and the tests (stated expectations only; nothing run); and (5) the UNKNOWNs and the points for the AUDIT. It classifies nothing and contains no design for the new system.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), read on 01-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: the algocore_system repository, branch `main`, commit `a4a2c12`, read only (the Decision Register, D-44; the Master System Investigation Index, entry A09; the Topic Completion Register, entry A09; the Open Issues Register; the Audit Findings Register; the approved A01 to A08 RECONCILED TOPIC RECORDS, AUDITs and intent-sources files, cited by ID).
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`); the A09 prior-topic handoffs evidence (`A09_PRIOR_TOPIC_HANDOFFS_2026-12-01.md`, built from section 3 of this file); the Decision Register, D-17, D-21, D-25 and D-44; the Master System Investigation Index, entry A09; the Topic Completion Register, entry A09; the Open Issues Register; the Audit Findings Register; Documents 04, 07 and 08; the approved A01 to A08 RECONCILED TOPIC RECORDS, AUDITs and intent-sources files (cited by ID); the other A09 evidence files (listed in the STUDY, section 17.2).

## 0. Conventions

- Labels: FACT; INTERPRETATION; UNKNOWN / NOT ESTABLISHED; HISTORICAL (what a legacy comment, docstring, document or
  record says; its truth is not assumed); OPEN QUESTION. No finding is classified in this part (no ISSUE, MATCH or
  KNOWN DEFECT); earlier topics' IDs, owners, classifications, treatments and statuses are cited unchanged.
- Evidence: repository-relative path and line numbers at the baseline (Lx or Lx-Ly). "grep" means `git grep -n` over
  non-test files with the mandatory exclusions of the common brief. "Pnn-Sxxx" is a statement of a checked part;
  "(added at check, O-xx)" marks a statement added from omission O-xx of that part's check; "(added at check)" alone marks a statement added in the independent check (section 6).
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
| `direction` | `_derive_prices` L1775; `_derive_target` L1910; FCFS side mapping L1034-1035; gate side from the stored entry L2098, L2104; retest side from the parked candidate L2435 | none (required, L58); LONG or SHORT (L24, L143-150) | none | LONG 10, SHORT 6 | P01-S129, P01-S130; P01-S163 (added at the P01 check) |
| `entry_method` | L1779 (texts also L1794-1795) | none (required, L81); MARKET or LIMIT (L34, L188-195) | none | LIMIT 16 | P01-S129 |
| `entry_offset_pct` | L1780 (`float()`; texts L1794-1795) | 0.0 (L82); 0 <= x < 1 (L244-249) | none | 0.001 in 13; 0.002 in the 3 positional files | P01-S129 |
| `sl_method` | L1801 | none (required, L85); FIXED_PCT or ATR (L35, L197-204) | none | FIXED_PCT 16 | P01-S129 |
| `sl_pct` | L1814 (`float()`) | 0.0 (L86); above 0 for FIXED_PCT and within the bounds (L303-312) | none | 0.008 in 2, 0.01 in 7, 0.012 in 2, 0.015 in 2, 0.02 in 3 | P01-S129, P01-S130 |
| `sl_min_pct` | L1852, L1857 (text L1854) | 0.003 (L88); 0 < x < 1 (L215-220); at most `sl_max_pct` (L315-319) | none | 0.003 in 13; 0.005 in 3 | P01-S129 |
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
  all 16 files, "15:00" in 15 and "11:00" in `pb01_breakout_retest`; P01-S166 (added at the P01 check); P06-S101; P06-S134 (added at check));
  `pullback_wait_tolerance_pct` (0.005 in 16) and `pullback_wait_timeout_sec` (180 in 16), read by nothing (A02 T-14;
  A07 EG-01). Evidence: the lines named; the 16 files.

- **P07-S004** | FACT | Table 1.2: the processor-held settings that the A09 functions in `signals/signal_processor.py`
  read (path: `main.py` wiring line (A01's) → constructor parameter → stored attribute → A09 reader).

| Key | Path into A09 code | Schema default; validation (`core/config_loader.py`) | Constructor default | Committed (`config/system_config.yaml`) | Code-effective | Part statements |
|---|---|---|---|---|---|---|
| `signal_processor.atr_fallback_mode` | `main.py` L3593 → L177 → L224 → L1803, L1914 | "WARN"; `Literal["WARN", "HALT"]` (L568-572) | "WARN" | absent (block L344-353) | "WARN" (the schema default) | P01-S132 |
| `signal_processor.tgt_min_pct` | L3594 → L178 → L225 → L1945 | 0.003; 0 < x < 1 (L573-575, L609-614) | 0.003 | 0.003 (L348) | 0.003 | P01-S132 |
| `sr_detector.sl_buffer_pct`, passed as `retest_sl_buffer_pct` | L3610 → L188 → L232 → L2438, L2441 (used as a percent) | 0.2 (L1211, class `SRDetectorConfig` L1153); no validator on the field (the class validates only `anchor_intraday_interval`, `require_confidence` and `timeframes`, L1225, L1236, L1243) | 0.2 | 0.2 (L540) | 0.2 | P01-S132, P01-S133; P01-S159 (added at the P01 check) |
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
| `position_sizing.tier_multipliers.HIGH`, `.MEDIUM`, `.LOW` (L238-240) | 1.0, 0.70, 0.50 | required bare floats, no bounds (L453-457) | L2846-2850 | None → 1.0, 0.7, 0.5 (L160; module defaults L58-62) | 1.0, 0.70, 0.50; read at L542 | P02-S061, P02-S151; P02-S189 (added at the P02 check) |
| `position_sizing.dynamic_by_winrate` (L241) | true | bool, default True (L476) | no: the boot log only (`main.py` L2871) | — | no sizing effect | P02-S151; P06-S099; A02 K-09 |
| `position_sizing.min_multiplier` (L242) | 0.5 | float, default 0.5 (L477) | no: no runtime reader (the A15 dashboard reads the raw file) | — | no sizing effect | P02-S161, corrected at check; P06-S099 |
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

  Not A09 code's keys, though they shape what A09 code receives (P05-S080; `orders/order_reconciler.py` L4024 for check 7, L3871-3880 for G3):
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
| `entry_gate.slippage_buffer` (L649) | 2.0 | the order placer (A10; `main.py` L3074) | on the gate path a BUY can be placed up to Rs2.00 above the price whose margin was reserved | P02-S190 (added at the P02 check) |
| `portfolio_allocator.allocator_mode` (L565) | "shadow" | A18's allocator | the shadow copy of each FCFS candidate; in enforce mode the allocator holds `portfolio_lock` for its batch | P02-S150 (as CORRECTED); P03-S152 (added at the P03 check) |
| `order_reconciler.stuck_exiting_timeout_minutes` (L474) | 30 | A12's reconciler | when an EXITING trade is resolved through CHECK1 and `release_used` | P05-S094 (added at the P05 check) |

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
| `FundManager.daily_loss_limit_pct` | 0.03 | 0.03 | yes | configured (equal) | one row: the default is read by `inspect.signature` and compared with the key: `F_ok` (A02 V-33; P04-S143 (added at the P04 check)) |
| `FundManager.leverage_map` | None → 5.0 / 6.0 / 1.0 / 5.0 | 5.0 / 6.0 / 1.0 / 5.0 | yes | configured (equal) | not in the registry |
| `FundManager.slm_margin_buffer_pct` | 0.05 | 0.05 | **no** | the default (equal) | not in the registry (P04-S143 (added at the P04 check)) |
| `CapitalDriftHandler.config` | none (an object) | the block | yes | configured | — |
| `StrategyGovernor` (four `getattr` fallbacks) | True, 2.0, "12:00", 10 | true, 2.0, "12:00", 10 | yes (the block object) | configured (equal) | — |
| `SignalProcessor.atr_fallback_mode`, `tgt_min_pct`, `retest_sl_buffer_pct` | "WARN", 0.003, 0.2 | absent (schema "WARN"), 0.003, 0.2 | yes | configured (equal) | — |
| `SignalProcessor.perf_weights` | None | no key | **no** | 1.0 for every strategy | — |
| `PerformanceAllocator.compute_weights` (`lookback_days`, `min_history_days`, `min_weight`, `max_weight`) | 10, 5, 0.5, 2.0 | no key | class never constructed | none | — |
| `ShadowEngine` (`enabled`, `logger`) | True, None | no key | class never constructed | none | — |

  INTERPRETATION: at the committed files every constructor default in effect equals the committed value of its key; a
  file edit of `position_sizing.min_tick_size`, `position_sizing.max_single_order_qty` or
  `capital.slm_margin_buffer_pct` would not reach A09 code (A02 K-08 records this), and the guard covers two of the A09
  constructors' parameters only. Evidence: P02-S155, P02-S156; P03-S110, P03-S118, P03-S119; P04-S116, P04-S143 (added at the P04 check);
  P06-S099, P06-S100; A02 AUDIT K-08 and V-33 (row L871).

- **P07-S011** | FACT | Keys read nowhere at runtime by the trading process (validated or committed, no consumer):
  (a) the strategy fields `sl_atr_multiplier` and `tgt_atr_multiplier` (validated at `strategies/schema.py` L222-227;
  no other non-test reader, grep); (b) `position_sizing.dynamic_by_winrate` (a boot log line only, `main.py` L2871),
  `position_sizing.min_multiplier` (no runtime reader) and `position_sizing.max_multiplier` (A02's auditor only), the
  three of A02 K-09 (the A15 dashboard displays all three from the raw file, P02-S161, corrected at check); (c) the strategy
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
  L605; P02-S158) and its silent `score_tier="MEDIUM"` default (L261; P02-S193 (added at the P02 check)); the fund manager's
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
- **P07-S016** | FACT | Corrections and additions from the parts' checks that this section carries: P04-S116's line for `conditional_allocation_enabled` is L340 (P04-S116, corrected at check); P04-S117: A02 K-07 covers `emergency_exit_buffer_pct` and `sl_limit_offset_pct`, not `gtt_sl_limit_offset_pct`, and `product_map` spans L157-162 (P04-S117, corrected at check); P02-S161: the readers of `position_sizing` also include `reports/daily_trade_review.py` L1209 and further dashboard files (P02-S161, corrected at check; none changes what the sizer receives); P03-S120: the "production" 0.05 for `risk.daily_loss_limit_pct` in `scripts/revert_temp_config.py` is A02 F-22 with Open Issues A02-01 (b), F-20 being the "TEMP" substring test (P03-S120, corrected at check); the three performance keys are also displayed by the dashboard (`ops_dashboard/backend/services/capacity.py` L272-274, `config_view.py` L822-831; P02-S161, corrected at check); check 7 uses `capital_drift_tolerance` alone, while `capital_drift_tolerance_pct` and `human_order_margin_tolerance` widen only G3's tolerance (`orders/order_reconciler.py` L4024, L3871-3880); P01-S159 (added at the P01 check) (no validator on `sr_detector.sl_buffer_pct`) and P01-S166 (added at the P01 check) (the strategy entry-window fields); P04-S143 (added at the P04 check) (the auditor's reads of the fund-manager default and its G2 leverage warning). Evidence: the statements and lines named.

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

- **P07-S017** | FACT | (corrected at check) The time base of the A09 steps on the FCFS path. `_process_one` takes
  `now = now_ist()` at L910, before the processor's age test (L915-921: `age_sec = (now - triggered_aware).total_seconds()`;
  reject `EXPIRED` only when `age_sec > self._signal_expiry_sec`), with `self._signal_expiry_sec` =
  `signal_queue.expiry_sec`, committed 600 (`config/system_config.yaml` L127; `main.py` L3614; constructor default 60,
  L175). The A09 steps after it use that `now`, no time argument, or a clock reading of their own: the governor
  receives `now.time()` (L986-988), but its day and lookback queries read `today_ist()` (`capital/strategy_governor.py`
  L92-93, L106-109); `_derive_prices` receives `now_time=now.time()` for the gap-window test (L1028-1030 and, on a
  re-anchor, L1098-1100); the sizer (L1112-1121), the per-strategy cap and the symbol-direction rule (L1311-1313, inside
  `portfolio_lock`, L1307, in `_admit_and_place`, L1277), `approve` (L1315-1318), `reserve` (L1328-1331) and
  `_derive_target` (L1368) receive no time argument; of these, the symbol-direction rule takes `today =
  now_ist().date().isoformat()` (L840), the risk engine's `_approve` reads the date once ("Read date once",
  `capital/risk_engine.py` L293) and `reserve` stamps its ledger row with its own timestamp (`capital/fund_manager.py`
  L582). No A09 function receives `triggered_at`: within the FCFS run it goes to the screener (L999, A07's), the V3
  build (L1141, A18's), the allocator candidate (L1157, L1167, used there as `triggered_epoch`, L1628-1631 and L1644,
  A18's) and `_admit_and_place` (L1187), which uses it only in the P1 evidence record (L1429) and in the FIX-069
  re-queue dictionary (L1515); `_process_one`'s reject handler also writes it into the `P2_REJECT` evidence record
  (L1208; the wrapper `_process_one_safe` has another at L451), and neither is an A09 function. None of the four own
  clock readings uses `triggered_at`, so P07-S019's conclusion stands. Evidence: the lines named; `grep -n
  triggered_at` over the file.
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
  committed 2.0; P02-S190 (added at the P02 check)). The rows that can reach this path are those `EntryGate.start()` rehydrates from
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

- **P07-S026** | HISTORICAL, FACT | (corrected at check) The architecture document (`docs/01_system_architecture.md`;
  dated 2026-06-03 at `37e6698670504652a73c05d39b98bf0c56cc0737` by A07 XS-08, IS-565) describes A09 checks as
  screening: the processor "runs screening pipeline (quality scorer → step executor → secondary screener → entry gate),
  sizes positions, places orders" (L66-68); the step executor is a "10-step screening pipeline (symbol validation,
  market hours, sector exposure, consecutive losses, position limits, etc.)" (L99-100); the secondary screener is
  "Post-sizing validation (lot size, minimum qty)" (L101) (L97 is the heading "### Screening Layer" and L98 the
  quality-scorer line; A07 XS-08 cites the span "L97 to L102"). FACT (A09 side at the baseline): sector exposure,
  consecutive losses and open positions are checks 8, 6 and 4 of the risk engine (`capital/risk_engine.py` L733, L673,
  L543), which runs after sizing inside `portfolio_lock` (P03-S033, P03-S041 to P03-S047, P03-S052, P03-S053, P03-S060
  to P03-S063; P07-S020); the lot size and the minimum quantity are applied by the sizer (lot rounding, lot skew and
  `BELOW_MIN`, P02-S071 to P02-S077), and the screener runs before sizing and makes no lot-size or minimum-quantity
  check (A07 XS-08, FACT (1)). Evidence: the lines named.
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
  (a RESERVE row and then a RELEASE row with the reasons "shutdown_before_placement",
  "shutdown_before_gate_placement" or "shutdown_before_retest_placement", L1403, L2220, L2526; one lock acquisition and
  one transaction per call, durations UNKNOWN / NOT ESTABLISHED) and by the P04-S120 row. Nothing is added here.
  Evidence: P04-S120, P04-S127; `signals/signal_processor.py` L1403, L2220, L2526.

### 2.6 The A09 side of the Open Issues entries that no part statement names

The script of section 3 found five of the 22 Open Issues entries naming A09 that no part statement cites by its entry
ID: A03-12, A03-17, A05-48, A06-09 and A07-21. Three are covered through their underlying records (P07-S029); two need
an A09-side fact recorded here (P07-S030, P07-S031). No entry's status, answer or input is changed and no question is
asked or answered.

- **P07-S029** | FACT | Coverage through the underlying records: A03-12 (U-01; Owner field "A12 and A09 (meaning of the
  cancel and the capital release)") is covered by P04-S120 (U-01 row), P04-S102 and P04-S124 (as corrected at check: the shared description fits U-01); A03-17 (H-06, H-07, H-08, H-10; Owner field "A09 or A18 (item 3)") is
  covered for item 3 by P06-S106 with P06-S071, P06-S079 and P06-S080, and P04-S120's H-10 row (no fund-manager content;
  the fund manager's own column-comment differences are P04-S030, lines as corrected at check); A06-09 (who
  confirms A02's effect readings for T-07, T-12 and A02-03; Decision OPEN) is covered by P01 section 7, P01-S109 to
  P01-S117, recorded "as A09-side code facts beside A02's readings, not as a confirmation of them" (the P01 evidence file, section 7 preface; P01-S110), and stays OPEN (D-44 P2). Evidence: the statements named; Open Issues Register A03-12 (L901), A03-17 (L976), A06-09 (L3135).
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

## 3. Coverage matrix: the 76 owner-row items, the 22 Open Issues entries and the related records

Built by script from the approved records and the checked parts (P07-S032). "Primary" names the statements that record
A09's side of the item (each part's inherited-items row or statement, or this part's section 2); "Supporting" names the
statements those rows cite; "CHECK" names any cited statement that its CHECK corrected (the CHECK governs) and any CHECK
omission that adds to the item ("none CORRECTED": every cited part statement is CONFIRMED in its CHECK; this part's
own P07 statements were checked afterwards by the P07 check, whose corrections this file applies); the last column lists other part statements that
name the item (raw script search).
IDs, owners, classifications, treatments and statuses of every item stay as their records state them.

- **P07-S032** | FACT | (corrected at check: the last column of Table 3.1) Method. (1) The 76 items were read by script from the `| A09 |` row of each approved RECONCILED
  TOPIC RECORD's section 15 table (A01 L305; A02 L342; A03 L406; A04 L415; A05 L467; A06 L532; A07 L544; A08 L508): A01 7,
  A02 5, A03 21, A04 9, A05 4, A06 11, A07 16, A08 3. (2) The 22 Open Issues entries were read by script from the 297
  entries of the Open Issues Register: 19 name A09 in their Owner field and 3 (A07-02, A07-21, A07-33) in other fields,
  exactly the lists of the brief. (3) The six parts were parsed by script: 849 statements (P01 157, P02 188, P03 148,
  P04 136, P05 92, P06 128), all checked: 795 CONFIRMED, 54 CORRECTED, 0 NOT SUPPORTED (P05-S087 to P05-S092 confirmed
  collectively); 37 omissions (P01 9, P02 7, P03 7, P04 7, P05 3, P06 4). (4) Each item was mapped to its covering
  statements from the parts' inherited-items sections and summary maps (P01 section 10; P02-S162 to P02-S173; P03-S121
  to P03-S135; P04-S120 to P04-S128; P05-S083 to P05-S086; P06-S104 to P06-S115) and this part's section 2; the script
  resolved every cited ID: 347 distinct statements, none missing; 25 of them CORRECTED in their CHECK (shown in the
  rows). (5) A raw search for each item ID over every statement, verdict and omission text listed the other mentions; it
  missed 11 mentions written without their topic prefix (found at the P07 check), which are added to
  the last column of Table 3.1, each marked "(added at check)"; coverage is unaffected, and Table 3.2's last column
  matches the raw search.
  Evidence: the records and files named; the scripts' output (working material, D-17).
- **P07-S033** | FACT | Result: every one of the 76 owner-row items and the 22 Open Issues entries has at least one
  covering statement; no item is without coverage. Covered only by this part: A06 WA-06 (P07-S017 to P07-S019), A07
  SL-29 and SL-30 (P07-S020 to P07-S022), A07 XS-08 (P07-S026, P07-S027), and the entries A05-48 (P07-S030) and A07-21
  (P07-S031); A07 EG-01 is covered by P07-S023 to P07-S025 with P01-S091 and P06-S044; A03-12, A03-17 and A06-09 are
  covered through their underlying records (P07-S029). Evidence: Tables 3.1 and 3.2.
- **P07-S034** | FACT | (corrected at check) Thirteen of the 76 items have an Owner field or owner cell that does not
  name A09; they reach A09 only through the hand-off tables. A06 WA-07's Owner field gives "later use of the price" to
  "A07 to A10" (A06 AUDIT L2068-2069), a range that includes A09, and A07 SL-09 is a records observation with no Owner
  field (A07 AUDIT L908). The other eleven name neither A09 nor a range that includes it: A02 V-27 ("A02", L865), A04
  OA-36 ("A04", L2463), A04 RL-16 ("A04.", L3575), A06 WA-06 (L2018), A06 XA-01 (L6350-6351), A07 HG-06 (L2742), HG-07
  (L2756), QS-01 (L2318), SL-29 (L1175), SL-30 (L1176) and A08 RT-11 (L2372) (for example RL-16's Owner field names A04
  only, A04 AUDIT L3575; WA-06's names A06 only, A08 AUDIT XW-07, L3237). A06 PQ-02's Owner field
  names A09: "A07, A09, A04 (the durations of the calls made by drained signals)" (A06 AUDIT L3595-3596, the field
  continuing on its second line), so it is not among the thirteen. Their owners are not changed. Evidence: the records
  named.

### 3.1 The 76 owner-row items

| Item | Owner row | Primary (A09 side) | Supporting | CHECK | Other part statements naming it |
|---|---|---|---|---|---|
| A01 C22 | A01 RTR L305 | P05-S083 | P05-S008 to P05-S021, P05-S069 to P05-S071, P05-S075 | P05-S008 CORRECTED, P05-S015 CORRECTED | P05-S096, P05-S100 (added at check) |
| A01 C27 | A01 RTR L305 | P05-S083, P05-S085 | P04-S096, P04-S126 | P04-S096 CORRECTED; P04-S137, P04-S138 (added at the P04 check) | — |
| A01 C29 | A01 RTR L305 | P05-S083 | P05-S016, P05-S047, P05-S068 to P05-S069, P05-S076 | none CORRECTED | — |
| A01 C36d | A01 RTR L305 | P01-S137, P03-S121 | P01-S035, P03-S013, P03-S093, P03-S101, P03-S113, P03-S115 | none CORRECTED; P01-S035 (`_safe_tick` falls back to `DEFAULT_TICK`) | P03-S135 |
| A01 B-22 | A01 RTR L305 | P05-S083 | P05-S003 to P05-S009, P05-S046 | P05-S006 CORRECTED, P05-S008 CORRECTED | — |
| A01 M-11 | A01 RTR L305 | P05-S083 | P05-S065 to P05-S067, P05-S072 to P05-S073 | none CORRECTED | — |
| A01 M-28 | A01 RTR L305 | P02-S162, P04-S120 | P02-S003, P02-S018, P02-S034, P02-S086, P02-S129, P04-S013 to P04-S014, P04-S041, P04-S079 to P04-S080, P04-S093, P04-S097, P05-S037 | P04-S041 CORRECTED, P04-S093 CORRECTED | P02-S173 |
| A02 V-27 | A02 RTR L342 | P02-S163 | P02-S063, P02-S066, P02-S109, P02-S157 to P02-S159 | none CORRECTED | P02-S173 |
| A02 V-33 | A02 RTR L342 | P02-S164, P07-S010 | P02-S013 to P02-S014, P02-S155 to P02-S156 | none CORRECTED; P04-S143 (added at the P04 check) | P02-S173 |
| A02 K-06 | A02 RTR L342 | P02-S165 | P02-S003, P02-S041, P02-S047, P02-S138, P02-S151, P04-S116, P04-S119, P07-S005 | P04-S116 CORRECTED | P02-S173 |
| A02 K-08 | A02 RTR L342 | P02-S166, P04-S120, P07-S010, P07-S012 | P02-S125, P02-S151, P02-S153, P02-S155, P03-S115, P03-S117, P04-S020, P04-S116 | P04-S116 CORRECTED; P04-S143 (added at the P04 check) | P02-S161, P02-S173, P03-S040, P04-S058, P04-S117, P03-S134 (added at check) |
| A02 K-09 | A02 RTR L342 | P02-S167, P06-S102 | P02-S061, P02-S063, P02-S066, P02-S131, P02-S136, P02-S151, P02-S158, P06-S061 to P06-S063, P06-S115, P07-S011 | none CORRECTED | P02-S173, P02-S186, P06-S099, P06-S108, P06-S123 |
| A03 D-14 | A03 RTR L406 | P05-S084 | P04-S096, P04-S126 | P04-S096 CORRECTED; P04-S138 (added at the P04 check) | P05-S083 |
| A03 H-04 | A03 RTR L406 | P04-S121, P05-S083 | P04-S120, P05-S024, P05-S027, P05-S032 | none CORRECTED | P05-S048, P06-S082 (added at check) |
| A03 H-10 | A03 RTR L406 | P06-S106 | P04-S120, P06-S068, P06-S071, P06-S079 to P06-S080, P06-S127 | none CORRECTED | P06-S124, P06-S082 (added at check) |
| A03 H-49 | A03 RTR L406 | P06-S105 | P06-S066, P06-S071, P06-S075 to P06-S084, P06-S125 | none CORRECTED | P06-S108, P06-S135 (added at check) |
| A03 P-07 | A03 RTR L406 | P03-S122, P03-S130 | P03-S024, P03-S041 to P03-S042, P03-S049, P03-S066, P03-S090, P03-S095, P03-S108 | P03-S024 CORRECTED | P03-S135 |
| A03 P-11 | A03 RTR L406 | P04-S122 to P04-S124 | P04-S120, P04-S028 | P04-S124 CORRECTED | P04-S099, P04-S102; P04-S144 (added at check) |
| A03 P-12 | A03 RTR L406 | P03-S123, P04-S120 | P03-S027, P03-S103, P03-S105, P04-S024, P04-S096 | P04-S096 CORRECTED | P03-S135, P03-S141 |
| A03 P-13 | A03 RTR L406 | P03-S124 | P03-S024, P03-S027, P03-S042, P03-S049, P03-S069, P03-S104 | P03-S024 CORRECTED | P03-S135, P03-S141 |
| A03 P-14 | A03 RTR L406 | P03-S125 | P03-S007, P03-S028, P03-S060, P03-S074 to P03-S076 | P03-S125 CORRECTED | P03-S135 |
| A03 P-28 | A03 RTR L406 | P04-S125, P05-S083 | P04-S120, P05-S037, P05-S050 | none CORRECTED | — |
| A03 Q-06 | A03 RTR L406 | P04-S120 | P04-S097, P04-S099, P04-S115 | none CORRECTED | — |
| A03 Q-18 | A03 RTR L406 | P04-S120 | P04-S089 to P04-S090, P04-S097 | none CORRECTED | — |
| A03 Q-19 | A03 RTR L406 | P05-S083, P05-S086 | P05-S001, P05-S029 | P05-S029 CORRECTED | P05-S079 |
| A03 Q-42 | A03 RTR L406 | P03-S126 | P03-S023, P03-S054, P03-S056, P03-S058 | none CORRECTED | P03-S135 |
| A03 Q-43 | A03 RTR L406 | P04-S120 | P04-S068 | none CORRECTED | — |
| A03 R-05 | A03 RTR L406 | P04-S120, P04-S124 | P04-S102 | P04-S124 CORRECTED (R-05 case (i)) | — |
| A03 R-07 | A03 RTR L406 | P04-S120 | P04-S049 to P04-S050, P04-S075 | none CORRECTED | — |
| A03 R-13 | A03 RTR L406 | P06-S104 | P06-S011, P06-S017 to P06-S024, P06-S090 | none CORRECTED | P06-S117, P06-S120, P06-S128 |
| A03 U-01 | A03 RTR L406 | P04-S120, P04-S124 | P04-S102 | P04-S124 CORRECTED | — |
| A03 U-08 | A03 RTR L406 | P04-S120 | — | none CORRECTED | — |
| A03 Z-01 | A03 RTR L406 | P05-S083 | P05-S032, P05-S048 | none CORRECTED | — |
| A04 OA-10 | A04 RTR L415 | P04-S120 | P04-S040 | none CORRECTED | P04-S052 |
| A04 OA-36 | A04 RTR L415 | P01-S138 | P01-S004 to P01-S005, P01-S120 | P01-S120 CORRECTED | P01-S035, P01-S137, P01-S156 |
| A04 RD-06 | A04 RTR L415 | P05-S083 | P05-S005 to P05-S006, P05-S018 to P05-S019 | P05-S006 CORRECTED; P05-S093 (added at the P05 check) | P05-S009, P05-S044, P05-S088 |
| A04 RD-10 | A04 RTR L415 | P02-S168 | P02-S042 to P02-S046 | none CORRECTED | P02-S125, P02-S173, P02-S175, P02-S181 |
| A04 CS-07 | A04 RTR L415 | P02-S169 | P02-S029, P02-S046, P02-S125 to P02-S126 | none CORRECTED | P02-S173, P02-S176, P02-S181 |
| A04 RL-16 | A04 RTR L415 | P04-S120, P04-S126 | P04-S023, P04-S026, P04-S074 | none CORRECTED | — |
| A04 CG-07 | A04 RTR L415 | P04-S120 | P04-S086, P04-S091 | none CORRECTED | — |
| A04 CG-12 | A04 RTR L415 | P01-S139 | P01-S009 to P01-S014, P01-S120 to P01-S121 | P01-S012 CORRECTED, P01-S014 CORRECTED, P01-S120 CORRECTED | P01-S008, P01-S135, P01-S006 (added at check) |
| A04 CG-15 | A04 RTR L415 | P04-S120 | P04-S088, P04-S094 | none CORRECTED | P04-S091 |
| A05 IN-09 | A05 RTR L467 | P02-S170 | P02-S030 to P02-S032, P02-S099, P02-S137 | P02-S031 CORRECTED | P02-S173, P02-S175, P02-S183 |
| A05 IR-06 | A05 RTR L467 | P03-S127, P07-S030 | P03-S063, P03-S075 to P03-S076 | P03-S063 CORRECTED | P03-S081, P03-S135, P03-S137, P03-S132 (added at check) |
| A05 XC-04 | A05 RTR L467 | P01-S140 | P01-S004 to P01-S006 | none CORRECTED | — |
| A05 XC-06 | A05 RTR L467 | P06-S109 | P06-S066, P06-S069, P06-S072 to P06-S074, P06-S080, P06-S084 | none CORRECTED | P06-S082, P06-S118, P06-S124 |
| A06 WA-06 | A06 RTR L532 | P07-S017 to P07-S019 | P01-S086, P01-S088, P01-S091 | none CORRECTED | — |
| A06 WA-07 | A06 RTR L532 | P01-S141 | P01-S011, P01-S017, P01-S026, P01-S049, P01-S057, P01-S070, P01-S079, P01-S089 | P01-S017 CORRECTED; P01-S160 (added at the P01 check) (the retest path) | P01-S154 |
| A06 PQ-02 | A06 RTR L532 | P04-S127, P07-S028 | P04-S120 | none CORRECTED | — |
| A06 EV-03 | A06 RTR L532 | P04-S120 | P04-S102 | none CORRECTED | — |
| A06 EV-04 | A06 RTR L532 | P04-S120 | P04-S050, P04-S081, P04-S084, P05-S041 | none CORRECTED | — |
| A06 EV-05 | A06 RTR L532 | P04-S120 | P04-S049, P04-S125 | none CORRECTED | — |
| A06 EV-10 | A06 RTR L532 | P06-S110, P03-S134 | P06-S066, P06-S070 to P06-S071, P06-S080, P03-S093, P03-S101 | none CORRECTED | P03-S121, P03-S135, P06-S082, P06-S124 |
| A06 ET-03 | A06 RTR L532 | P04-S120, P04-S128 | — | none CORRECTED | — |
| A06 ET-05 | A06 RTR L532 | P03-S128 | P03-S093 to P03-S098, P03-S108 | P03-S096 CORRECTED | P03-S135, P03-S146, P03-S117 (added at check) |
| A06 ET-13 | A06 RTR L532 | P04-S120 | P04-S047, P04-S049 | none CORRECTED | — |
| A06 XA-01 | A06 RTR L532 | P03-S134, P04-S120 | P04-S042 | none CORRECTED | P03-S135 (added at check) |
| A07 SL-08 | A07 RTR L544 | P06-S111 | P06-S028, P06-S061 to P06-S062, P06-S094 | none CORRECTED | — |
| A07 SL-09 | A07 RTR L544 | P06-S112 | P06-S017, P06-S019, P06-S094, P06-S111 | none CORRECTED | — |
| A07 SL-12 | A07 RTR L544 | P06-S113 | P06-S085 to P06-S098 | none CORRECTED; P06-S131 (added at the P06 check) | — |
| A07 SL-29 | A07 RTR L544 | P07-S020, P07-S022 | — | none CORRECTED | — |
| A07 SL-30 | A07 RTR L544 | P07-S021 to P07-S022 | P06-S044 | none CORRECTED | — |
| A07 QS-01 | A07 RTR L544 | P02-S171 | P02-S003, P02-S034, P02-S061, P02-S139 | none CORRECTED | P02-S173 |
| A07 QS-05 | A07 RTR L544 | P02-S172 | P02-S066 to P02-S067, P02-S084, P02-S139, P02-S146 | P02-S067 CORRECTED | P02-S173, P02-S171 (added at check) |
| A07 HG-06 | A07 RTR L544 | P01-S142 | P01-S019, P01-S056, P01-S094 | none CORRECTED; P01-S165 (added at the P01 check) | — |
| A07 HG-07 | A07 RTR L544 | P01-S143 | P01-S074, P01-S124 | none CORRECTED | — |
| A07 HG-28 | A07 RTR L544 | P01-S144 | P01-S036 to P01-S038, P01-S044 | none CORRECTED | — |
| A07 EG-01 | A07 RTR L544 | P07-S023 to P07-S025 | P01-S091, P06-S044 | none CORRECTED | P06-S115 |
| A07 EG-24 | A07 RTR L544 | P01-S148 | P01-S103, P01-S105, P07-S024 | P01-S103 CORRECTED | — |
| A07 RP-09 | A07 RTR L544 | P01-S145 | P01-S057, P01-S083 to P01-S093 | P01-S087 CORRECTED, P01-S092 CORRECTED | P01-S038 (added at check) |
| A07 RP-16 | A07 RTR L544 | P01-S146 | P01-S036 to P01-S037, P01-S051 | none CORRECTED | P01-S038 (added at check) |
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
| A04-20 | OIR L1832 (Owner) | P05-S005 to P05-S006 | P05-S083 | P05-S006 CORRECTED; P05-S093 (added at the P05 check) | — |
| A05-02 | OIR L2179 (Owner) | P02-S170 | P02-S030 to P02-S032 | P02-S031 CORRECTED | P02-S173 |
| A05-47 | OIR L2824 (Owner) | P03-S132 | P03-S127 | none CORRECTED | P03-S135 |
| A05-48 | OIR L2839 (Owner) | P07-S030 | P03-S127 | none CORRECTED | — |
| A05-55 | OIR L2944 (Owner) | P06-S114 | P06-S070, P06-S080, P06-S082, P06-S084 | none CORRECTED | — |
| A06-02 | OIR L3030 (Owner) | P03-S133 | P03-S102 to P03-S103, P03-S106 | none CORRECTED; P03-S152 (added at the P03 check) | P03-S135, P03-S141 |
| A06-08 | OIR L3120 (Owner) | P06-S115 | P06-S045 | none CORRECTED | — |
| A06-09 | OIR L3135 (Owner) | P07-S029 | P01-S109 to P01-S117 | none CORRECTED | — |
| A07-03 | OIR L3792 (Owner) | P06-S114 | P06-S028, P06-S094, P06-S111 | none CORRECTED | — |
| A07-05 | OIR L3822 (Owner) | P06-S114 | P06-S087, P06-S113 | none CORRECTED | P06-S097 |
| A07-06 | OIR L3837 (Owner) | P06-S114, P06-S126 | P06-S085 to P06-S098 | none CORRECTED; P06-S131 (added at the P06 check) | — |
| A07-02 | OIR L3777 (other field) | P06-S114 | P06-S028, P06-S094, P06-S111 | none CORRECTED | — |
| A07-21 | OIR L4062 (other field) | P07-S031 | P02-S061, P02-S139 | none CORRECTED | — |
| A07-33 | OIR L4242 (other field) | P06-S112, P06-S114 | — | none CORRECTED | — |

### 3.3 Related records (not in the owner rows)

Records that name A09 or touch A09 code without being in an A09 owner row: first the candidates flagged by the checked
parts (Claude's addendum to the P07 brief, 01-Dec-2026), then the records found by the scripted check of P07-S035. Their owners are not
changed and nothing here treats them as handed off. "Context only" means no A09-side statement is needed or claimed.
Owner cells are quoted as written; a statement ID inside a quoted cell (for example "P04-S212" in A03 P-09's cell) is
the earlier topic's own STUDY statement, not an A09 part statement.

| Record | Owner cell as written (or the A09 mention) | A09 code it touches | A09-side statements | Flagged by |
|---|---|---|---|---|
| A03 P-22 | "A03; A09" (MATCH; A03 AUDIT L1778) | risk engine checks 4 and 5, delivery branches (`capital/risk_engine.py`) | P03-S041, P03-S048 | P03-S151 (added at the P03 check) |
| A03 P-23 | "A03; A09" (MATCH; L1779) | risk engine checks 9 and 10 (contrary and duplicate) | P03-S065 to P03-S066 | P03-S151 (added at the P03 check) |
| A03 P-25 | "A03; A09" (MATCH; L1781) | risk engine check 6, the consecutive-loss streak (FIX-183) | P03-S052 to P03-S053 | P03-S151 (added at the P03 check) |
| A03 R-12 | "A12, A09; A03 (storage format of the time stamps)" (ISSUE (latent); L2560-2572) | the allocator's `DATE()` on `created_at` and `exit_time` (`capital/performance_allocator.py` L142, L146; class never built) | P06-S107, P06-S057 to P06-S058, P06-S090 | P06 draft |
| A03 R-15 | withdrawn; pointers only, not counted (L2599 onward) | the shadow engine (pointer to H-49) and the allocator (pointer to A02 K-09) | P06-S108 | P06 draft |
| A06 EV-20 | "A06; A09 (the lock); A03" (MATCH; A06 AUDIT L4919) | the `RESERVED` write inside `portfolio_lock` (`signals/signal_processor.py` L1307-1344, L2138-2171, L2474-2501) | P03-S102, P03-S105, P03-S123 | P03-S151 (added at the P03 check) |
| A06 PQ-20 | "Owner A06 (call sites); A01 (the class ...)" (MATCH; A06 AUDIT L3997) | the governor receives `now.time()` (L986-988, L2089-2091, L2428) | P06-S016, P06-S115 | P06 draft |
| A02 K-49 | "A09, A06, A10, A20" (MATCH (13); ISSUE K-08 for `price_drift_threshold`; A02 AUDIT L2316) | the `risk` block and the two private reads of the engine's attributes | P03-S115, P03-S134, P07-S007 | P03 draft |
| A02 K-72 | "A09" (MATCH (4); A02 AUDIT L2339; the display default handed to A15, L2383) | the governor's four keys (`capital/strategy_governor.py` L35-38) | P06-S099, P06-S102, P07-S008 | P06 draft |
| A02 L-12 (items 3 and 4) | "A02." (ISSUE; A02 AUDIT L366-387) | `cutoff_time`'s HH:MM format (`capital/strategy_governor.py` L37, L191-196); the positivity and order of `min_multiplier` and `max_multiplier` (no runtime reader) | P06-S102, P06-S007 to P06-S008 | P06 draft |
| A02 L-42 | "A02" (MATCH; A02 AUDIT L524) | the schema default False of `risk.one_trade_per_symbol_direction_per_day` (`core/config_loader.py` L784) against the committed true | P03-S118, P03-S134, P07-S014 | P03 draft |
| A02 F-20 | "A02." (A02 AUDIT L1630) | `scripts/revert_temp_config.py`, whose table also holds a 0.05 "production" value for `risk.daily_loss_limit_pct` (that value is A02 F-22, Open Issues A02-01 (b)) | P03-S120, P03-S134 | P03-S120 (corrected at check) |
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
| A03 H-36 | "MATCH; FACT \|\| A09; A03" (row L1064) | `trades.reservation_id`, read by `_resolve_reservation_id` at `capital/fund_manager.py` L2218-2220 (the function L2214-2224; L2221-2223 is its fallback by signal ID; corrected at check) | P04-S125 | script |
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
| A08 RT-19 | "A08 (...); A06 and A07 (...); A03 (...); A09 and A10 (sizing, placement and the slippage guard, interface)." (A08 AUDIT L2484) | a NaN band edge or price on the retest path reaching the sizer, which raises `ValueError` before `_derive_target` | P01-S094 to P01-S102 | script; P01-S160 (added at the P01 check) |
| A01 S-07 | L1293: "crash recovery is done scenario-independently by the startup reconcile and the rehydrates (A12, A09, A04)" | the fund manager's rehydration | P05-S033 to P05-S052 | script |
| A02 T-26 | row L1273: "the inverted SL arithmetic is the consumer's (`signal_processor.py` L1836 to L1839; A06, A09)" | `_derive_prices`' SHORT stop | P01-S056, P01-S058 | script |
| A03 R-02 | L2429: "a lost race would leave a held position recorded CANCELLED or FAILED (the capital consequence is A09's and A12's)"; also the Audit Findings Register (L462) | the capital records of a trade written CANCELLED or FAILED while held | context only | script (context only; nearest A09-side facts P04-S124 and P05-S094 (added at the P05 check), pointer only) |
| A04 CS-05 | L3089: "which reservation, if any, is then released is A06's and A09's to establish" | the release after a placement exception | P04-S049 | script |
| A06 EV-11 | L4743: "only the later admission checks (A09's) could stop a second order" | the symbol-direction rule and `reserve` on a second resumption | P03-S093 to P03-S098, P04-S040 | script |
| A06 EV-19 | row L4918: "strategy control (A07), per-strategy window (A01), governor (A09), each added later between the lookup and the screener" | the order of the processor's steps before and after screening | P07-S020, P03-S102 | script |
| A06 PQ-08 | L3922: "the lot size it passes to the sizer is `strategy_obj.lot_size` (L1119; the sizer is A09's)" | the sizer's lot-size input | P02-S030, P02-S170, P07-S003 | script |
| A07 QS-04 | L2369: "the tier's sizing effect is A09's"; also the Audit Findings Register (L1372) | the tier-to-multiplier map | P07-S031 | script |
| A07 RP-01 | L3561: "after a pass, A06's and A09's later statuses" | the statuses after a pass (A06's writes) | context only | script (context only) |
| A07 SR-19 | L1607: "the heartbeat, then A09's `_derive_prices`" | `_derive_prices` after screening | P01-S054 to P01-S071 | script |
| A08 XW-07 | L3237: records observation that lists A07 EG-01's Owner as naming A09 | none directly (EG-01's A09 side is section 2.3) | context only | script (context only) |

- **P07-S035** | FACT | (corrected at check) The scripted check for other records naming A09. (1) Every headed record
  and table row of the eight approved AUDITs was read by script for an Owner field (continuation lines included) or
  owner cells naming A09: 109 records, after excluding the hand-off rows whose first cell is "A09" (20 rows in the A02
  to A07 AUDITs; hand-off rows, not records): 63 are owner-row items (A06 PQ-02 among them, P07-S034), 8 are addendum
  candidates (A02 K-49, K-72; A03 P-22, P-23, P-25, R-12, R-15; A06 EV-20) and 38 are in neither list (all in Table
  3.3). (2) Records that name A09 only outside their owner field and are in none of those lists: 12 (A01 R16, A01 S-07,
  A02 T-26, A03 R-02, A04 CS-05, A06 EV-11, EV-19, PQ-08, A07 QS-04, RP-01, SR-19, A08 XW-07; all in Table 3.3). A01
  R16 does not name A09 in an owner cell: it is a row of A01's table of the STUDY's questions (A01 AUDIT section 9,
  L2242, columns "R | Code facts | Intent sources | Disposition | Needed now?"; row L2263), with A09 in the "Needed now?"
  column (the total of 109 is unchanged, the two corrected counts offsetting). (3) The Audit Findings Register has 19
  rows naming A09 (L136, L386, L433, L441, L452, L462, L467, L801, L815, L1033, L1067, L1200, L1316, L1319, L1369,
  L1372, L1373, L1428, L1570): 16 are owner-row items, A08 RT-19 is found by (1), and A03 R-02 and A07 QS-04 are found
  by (2). (4) The candidates A06 PQ-20, A02 L-12, L-42, F-20, F-41, A07 SL-13, IC-011 and XS-17 do not name A09 in
  their owner cells; the parts flagged them because they touch A09 code. The check reads Owner lines and owner cells as
  written; a record that concerns A09 code without naming A09 in any field is not found by it (the limit that A07
  XS-09 records for A07); four further A07 AUDIT rows that name A09 outside an owner field are recorded at P07-S058.
  Evidence: the eight AUDITs; the Audit Findings Register; the scripts' output.
- **P07-S036** | FACT | Records observation (no change to A03): A03 H-10 item 3 names the shadow engine's method
  `record_signal` (A03 AUDIT L861); the method is `record_shadow_trade` (`capital/shadow_engine.py` L91), no
  `record_signal` exists in the repository's Python files (`git grep record_signal -- '*.py'`, no match), and the
  record's line L103 is right (P06-S127 (a)). Evidence: the lines named.

## 4. Intent sources for the AUDIT (collected; not compared)

Collected only: no source is compared with the code here, no conflict is resolved and nothing is classified; the AUDIT
compares them (Document 08). Every legacy text is HISTORICAL (its truth is not assumed); a legacy text that attributes a
decision to Rama is the legacy's attribution, not a project decision. Dates are those the source gives (a file name, a
header, a dated label in a comment) or that an approved record gives; "no date" where neither does. Tests are stated
expectations only: they were read as text, never run.

- **P07-S037** | FACT | Method. Four searches, all read-only: (1) the A09 code (the eight `capital/` files,
  `orders/price_math.py` and the A09 ranges of `signals/signal_processor.py`) for module docstrings with requirement
  IDs and for comment or docstring lines carrying a dated or labelled change tag (FIX-, BUG-, NI-, M-C, BL-, H-, C.,
  "Wave-", "BUILD", "TICK", "Diary", "SLICE", "PHASE-", a date); (2) the 474 files under `docs/` and the root `.md`
  files (`AGENTS.md`, `DEPLOYMENT.md`, `GEMINI.md`, `PATHS.md`, `README.md`, `UNPUSHED_LEDGER.md`) for 60 A09 names and
  requirement-ID patterns (the class, module and function names of section 0, the A09 configuration keys, `fm_ledger`,
  `PS1` to `PS13`, `RE1` to `RE18`, `FM1` to `FM20`, `DH1` to `DH4`, `PA1` to `PA10`, `INV1` to `INV10`, `SPW4`, `SPW5`),
  followed by a reading of the primary design documents at the lines cited; (3) the approved A01 to A08 intent-sources
  files and RECONCILED TOPIC RECORDS for entries and hand-off summaries tied to A09; (4) `tests/` for files that import
  or construct A09 classes or call the processor's A09 functions. `AGENTS.md` was read as a legacy document only; no
  personal detail from it is copied. Evidence: the scripts' output (working material, D-17).

### 4.1 Code docstrings and comments in A09 code

- **P07-S038** | FACT, HISTORICAL | The module docstrings that state requirements (HISTORICAL; lines at the baseline):
  `capital/position_sizer.py` L1-33 (PS1 to PS13, L10-25, and five "does NOT do" bullets, L28-32; P02-S001);
  `capital/risk_engine.py` L1-56 (RE1 to RE12, RE14, RE16 to RE18, L10-48; RE13 labels the `risk:` block of the YAML and
  RE15 the store's risk helpers; five "does NOT do" bullets, L51-55; P03-S001; RE13 at `config/system_config.yaml` L261, RE15 at `core/state_store.py` L614); `capital/fund_manager.py`
  L1-75 (FM1 to FM20; P04 section 1.1); `capital/invariant.py` L1-44 (INV1 to INV10, with FM11; P05 section 5.1);
  `capital/drift_handler.py` L1-51 (DH1 to DH6, with FM9 and FM19; P05 section 6.2); `capital/strategy_governor.py`
  L1-10 (no requirement IDs; P06 section 1.1); `capital/performance_allocator.py` L1-19 (PA1 to PA10; P06 section 3.1);
  `capital/shadow_engine.py` L1-20 (no requirement IDs; P06 section 4.1); `orders/price_math.py` L1-15 ("Single source of
  truth", FIX-004; P01-S003); `signals/signal_processor.py` L32 (SPW4) and the docstrings of `_derive_prices`
  (from L1748), `_derive_target` (from L1901), `_enforce_strategy_position_cap` (L745-759, H-7, Wave-5),
  `_enforce_one_trade_per_symbol_direction` (L803-833, TICK 2) and `_retest_entry_estimate` (from L2642) (P01 sections 2
  to 5; P03 section 6). Evidence: the lines named; `grep` for the ID patterns over L1-120 of each file.
- **P07-S039** | FACT | (corrected at check: two file entries and the counts' standing) Dated or labelled change comments in A09 code (script count of comment or docstring lines
  carrying such a tag):
  `capital/position_sizer.py`: 40 lines, tags 16-Jul-2026, 22-Aug-2026, 23-Aug-2026, BUG-NI17, BUG-NI18, BUILD 1, Diary #4, FIX-021, FIX-041, FIX-066, FIX-072, FIX-132, FIX-133, FIX-144, M-C6, NI-1, NI-5;
  `capital/risk_engine.py`: 55 lines, tags 02-Jul, 16-Jul, 18-Jun, 2026-04-26, 2026-06-15, 2026-06-19, 22-Aug-2026, 23-Aug-2026, 27-Jul, 27-Jul-2026, BUG A, BUG-NI9, BUILD 1, FIX-018, FIX-019, FIX-035, FIX-181, FIX-183, FIX-185, H-7, NI-3, PHASE-3, SLICE2;
  `capital/fund_manager.py`: 110 lines, tags 10-Aug, 10-Aug-2026, 2026-04-25, 2026-07-17, 24-Jun, BL-1, BL-2, BL-4, BL-5, BL-7, BL-9, BUILD 1, C.1, FIX-035, FIX-051, FIX-075, FIX-090, FIX-113, FIX-165, FIX-166, FIX-185, H-1, H-4, H-7, M-C1, M-C3, M-C5, M-C7, M-C8, M-O2, PHASE-3, SLICE2, Wave-5;
  `capital/invariant.py`: 1 lines, tags FIX-005;
  `capital/drift_handler.py`: 3 lines outside the module docstring (L68, L69, L80), 6 with it (adding L2, L38 and L41, the last carrying BL-9), tags BL-2, BL-3, BL-9, H-1 (corrected at check);
  `capital/strategy_governor.py`: 3 lines, tags 04-Aug-2026, 24-Jun, FIX-130;
  `capital/performance_allocator.py`: 1 lines, tags FIX-132;
  `capital/shadow_engine.py`: 1 lines, tags FIX-135;
  `orders/price_math.py`: 9 lines outside the module docstring (L35, L119, L171, L190, L226, L255, L274, L299, L302), tags 22-Jun, 2026-06-15 and 2026-06-16 (the two "P0" tags on `calc_sl_limit_price`'s docstring, the stop-limit rule), FIX-014, FIX-181, FIX-190, SLICE2.5 (corrected at check);
  `signals/signal_processor.py` (A09 ranges only): 20 lines, tags 09-Aug-2026, 2026-04-25, 27-Jul, 27-Jul-2026, BL-16, FIX-067, FIX-128, FIX-130, FIX-181, H-7, M-S1, TICK 2, Wave-5.
  Their dates, where given, are the comments' own (for example "M-C6 (16-Jul-2026)", "BUG-NI18 (23-Aug-2026)",
  "C.1 (2026-04-25)", the governor's L144, "D3 04-Aug-2026"); their truth is not assumed. The
  counts are indicative only: they cannot be reproduced exactly from the stated rule (corrected at check), and the
  AUDIT should re-search a file before relying on its list. Evidence: the script's output.
- **P07-S040** | FACT | The part statements that already quote A09 docstrings or comments (text search: a statement
  mentioning a docstring, comment, module text or header with a quotation), by part:
  P01 (43): P01-S003 to P01-S004, P01-S006, P01-S008, P01-S013, P01-S016, P01-S020, P01-S024, P01-S026, P01-S029, P01-S031, P01-S033 to P01-S034, P01-S036, P01-S044, P01-S048, P01-S054 to P01-S055, P01-S057 to P01-S058, P01-S060, P01-S064, P01-S069, P01-S072, P01-S076, P01-S081 to P01-S082, P01-S084 to P01-S085, P01-S087, P01-S090 to P01-S092, P01-S094 to P01-S096, P01-S099, P01-S102, P01-S104 to P01-S105, P01-S120, P01-S127 to P01-S128;
  P02 (40): P02-S001, P02-S005, P02-S012, P02-S014 to P02-S015, P02-S019 to P02-S021, P02-S023 to P02-S027, P02-S030, P02-S042, P02-S045, P02-S049, P02-S052, P02-S056, P02-S061 to P02-S063, P02-S065, P02-S068, P02-S072 to P02-S073, P02-S075, P02-S089, P02-S107, P02-S122, P02-S126, P02-S128, P02-S152, P02-S154, P02-S157, P02-S159, P02-S164, P02-S177, P02-S183, P02-S187;
  P03 (46): P03-S001, P03-S003, P03-S005 to P03-S006, P03-S008, P03-S010 to P03-S011, P03-S013, P03-S016, P03-S018 to P03-S020, P03-S022, P03-S025 to P03-S028, P03-S032, P03-S035, P03-S041, P03-S043, P03-S046, P03-S049 to P03-S050, P03-S052, P03-S058, P03-S070, P03-S073 to P03-S075, P03-S085, P03-S091, P03-S094 to P03-S097, P03-S101, P03-S103, P03-S110 to P03-S111, P03-S116, P03-S119, P03-S122, P03-S128, P03-S139, P03-S144;
  P04 (38): P04-S002, P04-S004 to P04-S005, P04-S010, P04-S012 to P04-S013, P04-S021, P04-S030, P04-S035, P04-S039, P04-S045, P04-S047, P04-S052, P04-S056, P04-S060, P04-S063 to P04-S064, P04-S068, P04-S073, P04-S076 to P04-S077, P04-S083, P04-S086, P04-S089 to P04-S093, P04-S095, P04-S097, P04-S100 to P04-S101, P04-S103 to P04-S104, P04-S110, P04-S119 to P04-S120, P04-S125;
  P05 (24): P05-S004, P05-S009 to P05-S010, P05-S014 to P05-S015, P05-S019, P05-S027, P05-S030, P05-S033, P05-S039, P05-S043 to P05-S045, P05-S049 to P05-S050, P05-S053, P05-S057, P05-S059, P05-S062, P05-S064 to P05-S065, P05-S071, P05-S073, P05-S092;
  P06 (36): P06-S001 to P06-S004, P06-S007, P06-S010 to P06-S011, P06-S013, P06-S019, P06-S027 to P06-S028, P06-S038, P06-S044, P06-S047, P06-S050 to P06-S052, P06-S061, P06-S063, P06-S065 to P06-S066, P06-S070 to P06-S071, P06-S073 to P06-S074, P06-S081, P06-S083, P06-S090, P06-S095, P06-S104, P06-S106, P06-S110, P06-S119 to P06-S121, P06-S123.
  (227 statements in all.) Evidence: the parts' statements.

### 4.2 Legacy documents

- **P07-S041** | HISTORICAL | (corrected at check: two date cells and one line range) The primary A09 design and decision sources, read at the lines cited (all HISTORICAL):

| Source | Lines | Date as given | A09 subject | Already cited by |
|---|---|---|---|---|
| `docs/web_claude/01_module_instructions/module_15_fund_manager.txt` | L1-266 (17 requirement lines) | no date in the file; the approved records date this instruction set to 2026-04-17 (`bcf03b5`): A07 IS-642 (module 16), A06 WA-06 (module 19), A07 EG-01 (module 31) | the fund manager's build instruction (FM IDs) | — |
| `docs/web_claude/01_module_instructions/module_16_position_sizer.txt` | L1-166 (13 requirement lines; the tier input L46; PS5 L61-64) | as above (A07 IS-642: 2026-04-17, `bcf03b5`) | the sizer's build instruction (PS IDs) | A07 IS-642 |
| `docs/web_claude/01_module_instructions/module_17_risk_engine.txt` | L1-230 (17 requirement lines) | as above | the risk engine's build instruction (RE IDs) | — |
| `docs/web_claude/01_module_instructions/module_23_invariant.txt` | L1-195 (10 requirement lines) | as above | the capital invariant (INV IDs) | — |
| `docs/web_claude/01_module_instructions/module_30_signal_processor_wiring.txt` | SPW4 L113-135; SPW5 L136 onward | 2026-04-17 (A07 XS-08, module 30) | `_derive_prices(trigger_price, strategy)` and `_derive_target(entry, sl, strategy)` as designed | A07 XS-08 (other lines) |
| `docs/web_claude/01_module_instructions/module_20_signal_processor.txt`, `module_25_order_reconciler.txt`, `module_34_main.txt` | A09 hits L28-269; L8-353; L109-438 | as above | the processor's sizing and reservation steps; the reconciler's capital checks (A12's); the construction of the capital objects (A01's) | — |
| `docs/locked_decisions.yaml` | meta L22-26 (`created: "2026-04-14"`, "LOCKED"); Q1 L187-193; P4 L270-277; P5 L278-283; P11a L317-323; P10 L404-411; OP-LM1 and the next block L626-662; EOD11 L1542-1552; INV1 to INV10 L1573-1715; RC8 L2278-2285; S7 L2690-2698; QS5 L2829-2843 | 2026-04-14 (meta) | `max_open_positions` "Default value: 10" (Q1); the caps enforced in the risk engine (P4, P5); the sizer's four layers with binding-layer logging (P10); the price-based pullback wait (P11a); release of the reservation on a last-mile kill switch (OP-LM1); the reservation lookup through `fm_ledger` (EOD11, FM6); the invariant (INV); G3 capital drift (RC8, A12's); SHORT stop arithmetic "inverted in position_sizer (PS10)" (S7); the tier passed to the sizer (QS5, PS5) | A02 IS-141 (Q1); A07 IS-623 (P11a) |
| `docs/v2_design_spec.md` | A09 hits L87-882 | header 2026-04-14 | the consolidated design specification's capital, sizing and risk sections | — |
| `docs/CONFIG_GUIDE.md` | A09 hits L35-809; Section 1 "Capital & Risk" L56-158 (daily loss L60, buckets L79, leverage L86, sizing L95-125, caps L126-148, tier weights L149-158); price buffers L233-240; drift handler L402-410; `strategy_circuit_breaker` L411-416 | header 2026-06-19 | the configuration guide's A09 keys | A02 IS-134, IS-140, IS-141; P06-S103 |
| `docs/02_strategy_yaml_guide.md` | A09 hits L22-152 | no date | the strategy fields that drive entry, stop and target | — |
| `docs/01_system_architecture.md` | L66-68, L82-88, L99-101 (step executor L99-100, secondary screener L101; A07 XS-08 cites the span L97 to L102; corrected at check) | 2026-06-03 (A07 XS-08) | the capital layer (fund manager "Double-entry capital accounting", buckets 70/30; drift handler "Monitors FundManager vs broker margins"); A09 checks described as screening | A07 XS-08; P07-S026 |
| `docs/04_db_schema_reference.md` | A09 hits L5-367 | header 04-Aug-2026 | `fm_ledger` and the trade tables' capital columns; the rule for reservations with no terminating row (P04-S141 (added at the P04 check)) | P04-S141 (added at the P04 check) |
| `docs/foundation_engineering_rules.md` | L100-105 | origin 06-Aug-2026 (L105) | "THE CONCRETE INVARIANT (Rama's ...)": the sum of all reservations across both pipelines can never exceed real capital (L101; a legacy attribution) | A01 intent-sources exclusion note (L1072) |
| `docs/decisions/01_e4_w10_pnl_contract.md` | L9-30 | header 19-Jul-2026 | the `pnl_delta` contract (the daily-loss input); status OPEN | A04 IS-110 |
| `docs/decisions/02_d1_concentration_sizing.md` | L8-18 | status line "Evidence package updated 19-Jul" (L3); A02 IS-147 dates the decision records' status lines 2026-07-19 to 2026-07-28 (corrected at check: "18jul2026" occurs only inside a cited file name, L12) | the concentration cap; "OPEN — Rama's call" | A02 IS-147 |
| `docs/decisions/06_performance_allocator.md` | L1-30 | header 19-Jul-2026 | wire the allocator or leave `perf_weight` at 1.0; OPEN | A02 IS-137, CD-17 |
| `docs/decisions/10_entry_throttle_admission.md` | L12 | header 19-Jul-2026 | arrival order against ranked admission | A02 IS-147 |
| `docs/decisions/11_absolute_kill_ladder.md` | L85-97; A09 hits L93-182 | header 28-Jul-2026 | the drift ladder's rupee thresholds ("Option A, LEAVE AS-IS", as the legacy records it) | A01 intent sources (B) L858; Open Issues A01-12 |
| `docs/decisions/DESIGN_midnight_day_floor.md` | L1-103 | header 21-Jul-2026 | the M-C1 live seed and rehydrate hazard | — |
| `docs/design/sizing/` (seven files) | `current_sizing_chain_06aug2026.md` L5-210 (live-margin claim L134-136); `tier_multiplier_measurement_06aug2026.md` L3-5, L58-70; `config_surface_review_06aug2026.md` L34-255; `delivery_config_surface_06aug2026.md` L5-516; `dependency_map_06aug2026.md` L19-186; `margin_calibration_07aug2026.md` L1-4 and following; `sizing_thread_conclusions_06aug2026.md` L12-456 | 06-Aug-2026 (six); 07-Aug-2026 (margin calibration) | the sizing chain, the tier multiplier, the delivery configuration surface, the intraday divisor | A04 CD-08; A07 XS-08, IS-644; P07-S027 |
| `docs/design/b1_daily_loss_unrealized_mtm_design_02jul2026.md` | L10-89 | 02-Jul-2026 | the daily-loss unrealized MTM switch | — |
| `docs/design/a1_e1_orphan_fix_design_02jul2026.md`, `a2_timeout_retry_design_02jul2026.md` | L41; capital lines L16-130 | 02-Jul-2026 (file names) | the adopted-entry recovery (the fund manager's adopted-entry methods); the reservation on a timeout | — |
| `docs/design/f6_delivery_exit_predicate_design_06aug2026.md` | A09 hits L114-744 | 06-Aug-2026 | the delivery book's capital references | — |
| `docs/v3/V3_STEP5_RISK_SIZING_GAPMAP.md`, `V3_STEP6_PORTFOLIO_ALLOCATOR_PLAN.md`, `V3_PHASE0_INVESTIGATION_GAP_ANALYSIS.md` | L5-69; L7-170; L12-110 | headers 12-Jul-2026, 12-Jul-2026, 11-Jul-2026 | the V3 risk and sizing gap map (the sizer's `sl_price` as an input); the allocator plan (A18's) | A05 IS-57; A08 IS-595 |
| `docs/pending_skipped_items.txt` | L30-35, L42 | no date | `_INVARIANT_TOLERANCE` to be made configurable and its value changed | P04-S118 |
| `docs/audit/rulings_1_2_verification_07aug2026.md` | L23-27, L127, L394, L705-744, L822 | 07-Aug-2026 | Ruling 2 and its OPEN-1 on `risk.one_trade_per_symbol_direction_per_day` | P03-S128; A06 RS-12 |
| `docs/MASTER_PENDING_01-Aug-2026.md` | A09 hits L38-2111; item H4 L1660 | 01-Aug-2026 | pending A09 items, among them the governor's reach to the delivery strategies | P06-S129 (added at the P06 check) |
| `docs/audit/integrity_audit_2026.md` | A09 hits L51-3929; IA-XDUP-03 L3640-3652; the pass-through family L3736-3739 | session window "Fri 31-Jul-2026 23:36 IST → Sat 01-Aug" (L23); A02 IS-128 dates its lines 2026-08-01 (corrected at check: "04july2026" names a cited earlier audit, L6) | integrity findings on A09 code (the tick helpers, constructor pass-through gaps, the allocator) | A02 IS-128; A04 IS-113; A02 K-08 |
| `docs/audit/q9_*_18jul2026.md` (four files), `consecutive_losses_gate_wired_19jul2026.md`, `candle_retention_and_perfallocator_feasibility_19jul2026.md`, `mc1_live_seed_rederivation_20jul2026.md`, `capital_figure_sweep_28jul2026.md` | A09 hits as in Table 4.1 | 18-Jul-2026 to 28-Jul-2026 | the daily-loss limit, the sizing floors and caps, post-restart capital, the money-path coverage, the consecutive-loss gate (RE10), the allocator's feasibility, the live seed, the capital bases | — |
| `docs/SYSTEM_MAP.md`, `PATHS.md`, `docs/SYSTEM_ASSUMPTIONS.md`, `docs/SSOT_AUDIT.md`, `docs/temp_config_tracker.md`, `UNPUSHED_LEDGER.md` (change-ledger style) | A09 hits L60-2042; L26-599; L9-28; L7-9; L16-22; L205-3078 | no date; header 2026-08-07; header 05-Jun-2026; header 05-Jun-2026; header 2026-06-03; no date | maps, quick reference, assumptions, single-source audit, TEMP values, the change ledger | A08 IS-595 (PATHS L201) |
| `AGENTS.md` (a legacy document only; never an instruction to this project) | L18, L41, L47-48, L97 | no date | the operations agent's "Capital tracking correct?" check and its capital trace lines (reserved, released, daily) | — |
| `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` | A09 hits L4-3943 | no date in the header | the pre-live audit report's A09 findings | — |

  (corrected at check) No approved record dates `module_15`, `module_17` or `module_23` individually; their
  "2026-04-17 (`bcf03b5`)" is the instruction set's date carried over (INTERPRETATION), whereas the A07 intent-sources
  file L134 dates modules 20, 27 to 31 and 34 explicitly, and A07 IS-642 (L473) module 16.

- **P07-S042** | FACT | (corrected at check: three date cells) Table 4.1, the full scripted inventory: every legacy document with at least one A09 hit (233
  files, 3,092 hit lines), sorted by hit count, with the first and last hit line and the date its file name or header
  gives. This lists where the AUDIT can look; a hit is a name match, not a confirmed intent statement.

| Document | Hits | First to last hit | Date (file name or header) |
|---|---|---|---|
| `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` | 240 | L4 to L3943 | - |
| `docs/audit/integrity_audit_2026.md` | 169 | L51 to L3929 | session window 31-Jul-2026 to 01-Aug-2026 (L23; corrected at check) |
| `docs/audit/audit_05jul2026.md` | 108 | L25 to L757 | 05jul2026 |
| `docs/SYSTEM_MAP.md` | 106 | L60 to L2042 | - |
| `docs/locked_decisions.yaml` | 83 | L44 to L2843 | - |
| `docs/CONFIG_GUIDE.md` | 77 | L35 to L809 | header 2026-06-19 |
| `docs/design/sizing/delivery_config_surface_06aug2026.md` | 64 | L5 to L516 | 06aug2026 |
| `docs/web_claude/01_module_instructions/module_17_risk_engine.txt` | 60 | L1 to L221 | - |
| `docs/audit/secondary_filtration_execution_pipeline_audit.md` | 58 | L81 to L534 | - |
| `docs/crash_test_info_04jun2026.md` | 55 | L71 to L918 | 04jun2026 |
| `docs/web_claude/01_module_instructions/module_15_fund_manager.txt` | 55 | L1 to L266 | - |
| `docs/MASTER_PENDING_01-Aug-2026.md` | 54 | L38 to L2111 | 01-Aug-2026 |
| `docs/web_claude/07_crash_test/03_detailed_scenarios.md` | 52 | L27 to L1562 | header 04-Jun-2026 |
| `docs/audit/item4_partA_inventory_survey_05aug2026.md` | 51 | L72 to L546 | 05aug2026 |
| `docs/audit/q9_batch4_sizing_floors_caps_18jul2026.md` | 46 | L13 to L472 | 18jul2026 |
| `docs/architectural_audit_2026-06-01.md` | 43 | L14 to L477 | 2026-06-01 |
| `docs/web_claude/01_module_instructions/module_16_position_sizer.txt` | 40 | L1 to L136 | - |
| `PATHS.md` | 39 | L26 to L599 | header 2026-08-07 |
| `docs/design/sizing/config_surface_review_06aug2026.md` | 36 | L34 to L255 | 06aug2026 |
| `docs/audit/rulings_1_2_verification_07aug2026.md` | 35 | L8 to L725 | 07aug2026 |
| `docs/design/f6_delivery_exit_predicate_design_06aug2026.md` | 33 | L114 to L744 | 06aug2026 |
| `docs/web_claude/01_module_instructions/module_23_invariant.txt` | 32 | L2 to L175 | - |
| `docs/v2_design_spec.md` | 31 | L87 to L882 | header 2026-04-14 |
| `docs/web_claude/00_source_documents/v2_design_spec.md` | 31 | L87 to L882 | header 2026-04-14 |
| `docs/audit/q9_money_path_coverage_map_18jul2026.md` | 29 | L40 to L170 | 18jul2026 |
| `docs/audit/e4_investigation_17jul2026.md` | 27 | L32 to L259 | 17jul2026 |
| `docs/audit/candle_retention_and_perfallocator_feasibility_19jul2026.md` | 26 | L1 to L241 | 19jul2026 |
| `docs/campaign_practices.md` | 26 | L309 to L1796 | header 02-Aug-2026 |
| `docs/audit/HANDOFF_05-Aug-EVENING.md` | 24 | L18 to L1132 | header 05-Aug-2026 |
| `docs/04_db_schema_reference.md` | 23 | L5 to L367 | header 04-Aug-2026 |
| `docs/audit/ledger_3a_9_5_step1_03aug2026.md` | 23 | L153 to L732 | 03aug2026 |
| `docs/audit/mc5_mc6_testmain_16jul2026.md` | 23 | L56 to L211 | 16jul2026 |
| `docs/audit/boot_path_pair_design_20jul2026.md` | 22 | L40 to L368 | 20jul2026 |
| `docs/audit/q9_batch5_post_restart_capital_18jul2026.md` | 22 | L47 to L399 | 18jul2026 |
| `docs/audit/mc1_live_seed_rederivation_20jul2026.md` | 21 | L49 to L250 | 20jul2026 |
| `docs/web_claude/03_audit_responses/deep_system_audit_2026-04-24_closure.md` | 21 | L33 to L220 | 2026-04-24 |
| `docs/design/sizing/current_sizing_chain_06aug2026.md` | 20 | L5 to L210 | 06aug2026 |
| `UNPUSHED_LEDGER.md` | 19 | L205 to L3078 | - |
| `docs/audit/capital_figure_sweep_28jul2026.md` | 19 | L10 to L112 | 28jul2026 |
| `docs/audit/capital_snapshot_verify_2026-07-25.md` | 19 | L3 to L156 | 2026-07-25 |
| `docs/audit/consecutive_losses_gate_wired_19jul2026.md` | 19 | L1 to L392 | 19jul2026 |
| `docs/audit/effect_verification_contract_01aug2026.md` | 19 | L47 to L173 | 01aug2026 |
| `docs/v3/V3_PHASE0_INVESTIGATION_GAP_ANALYSIS.md` | 19 | L12 to L110 | header 11-Jul-2026 |
| `docs/audit/q9_batch1_daily_loss_wired_18jul2026.md` | 18 | L16 to L163 | 18jul2026 |
| `docs/decisions/DESIGN_midnight_day_floor.md` | 18 | L1 to L103 | header 21-Jul-2026 |
| `docs/design/sizing/dependency_map_06aug2026.md` | 18 | L19 to L186 | 06aug2026 |
| `docs/v3/V3_STEP5_RISK_SIZING_GAPMAP.md` | 18 | L5 to L69 | header 12-Jul-2026 |
| `docs/web_claude/07_crash_test/01_framework_bible.md` | 18 | L28 to L570 | header 04-Jun-2026 |
| `docs/audit/f1_trades_sector_16jul2026.md` | 17 | L8 to L165 | 16jul2026 |
| `docs/audit/mc_cluster_investigation_16jul2026.md` | 17 | L38 to L123 | 16jul2026 |
| `docs/audit/e4_w10_done_17jul2026.md` | 16 | L19 to L277 | 17jul2026 |
| `docs/web_claude/03_audit_responses/extra_findings.md` | 16 | L47 to L228 | - |
| `docs/audit/b1_midnight_floor_deploy_21jul2026.md` | 15 | L3 to L127 | 21jul2026 |
| `docs/audit/daily_report_redesign_phase0_data_audit_30jun2026.md` | 15 | L40 to L237 | 30jun2026 |
| `docs/audit/db_schema_review_15jun2026.md` | 15 | L24 to L217 | 15jun2026 |
| `docs/audit/live_seed_mc1_wired_18jul2026.md` | 15 | L39 to L314 | 18jul2026 |
| `docs/design/sizing/sizing_thread_conclusions_06aug2026.md` | 15 | L12 to L456 | 06aug2026 |
| `docs/web_claude/00_source_documents/locked_decisions.yaml` | 15 | L44 to L384 | - |
| `docs/web_claude/03_audit_responses/full_system_audit_2026-04-26.md` | 15 | L184 to L290 | 2026-04-26 |
| `docs/report_data_contract.md` | 14 | L46 to L401 | - |
| `docs/v3/V3_STEP6_PORTFOLIO_ALLOCATOR_PLAN.md` | 14 | L7 to L170 | header 12-Jul-2026 |
| `docs/web_claude/01_module_instructions/module_25_order_reconciler.txt` | 14 | L8 to L353 | - |
| `docs/audit/MONDAY_POST_SESSION_CHECKLIST.md` | 13 | L26 to L260 | header 19-Jul-2026 |
| `docs/audit/daily_report_ledger_order_25jul2026.md` | 13 | L1 to L84 | 25jul2026 |
| `docs/audit/system_flow_review_15jun2026.md` | 13 | L38 to L101 | 15jun2026 |
| `docs/audit/system_security_audit_02jul2026.md` | 13 | L18 to L181 | 02jul2026 |
| `docs/chatgpt_project_clarification.md` | 13 | L105 to L288 | header 2026-07-10 |
| `docs/decisions/06_performance_allocator.md` | 13 | L1 to L30 | header 19-Jul-2026 |
| `docs/web_claude/01_module_instructions/module_20_signal_processor.txt` | 13 | L28 to L269 | - |
| `docs/web_claude/01_module_instructions/module_34_main.txt` | 13 | L109 to L438 | - |
| `docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md` | 12 | L14 to L334 | 22jul2026 |
| `docs/gui_project/G0_BACKEND_INVESTIGATION_REPORT.md` | 12 | L50 to L249 | header 2026-07-02 |
| `docs/web_claude/03_audit_responses/mega_memory_and_fix_plan.txt` | 12 | L57 to L345 | - |
| `docs/audit/full_system_audit_04july2026.md` | 11 | L39 to L212 | 04july2026 |
| `docs/design/sizing/tier_multiplier_measurement_06aug2026.md` | 11 | L39 to L235 | 06aug2026 |
| `docs/02_strategy_yaml_guide.md` | 10 | L22 to L152 | - |
| `docs/audit/THURSDAY_CONTINGENCY_06-Aug-2026.md` | 10 | L75 to L316 | 06-Aug-2026 |
| `docs/audit/masking_premise_sweep_19jul2026.md` | 10 | L3 to L72 | 19jul2026 |
| `docs/audit/q9_batch3_capital_invariant_18jul2026.md` | 10 | L27 to L121 | 18jul2026 |
| `docs/web_claude/02_phase_instructions/consolidated_pre_phase_c.txt` | 10 | L165 to L510 | - |
| `docs/web_claude/03_audit_responses/deep_system_audit_2026-04-25.md` | 10 | L53 to L150 | 2026-04-25 |
| `docs/web_claude/03_audit_responses/full_audit_raw_dump.txt` | 10 | L107 to L447 | - |
| `docs/web_claude/07_crash_test/02_scenario_catalog.md` | 10 | L77 to L987 | header 04-Jun-2026 |
| `docs/audit/e4_w10_outcome_impact_19jul2026.md` | 9 | L17 to L95 | 19jul2026 |
| `docs/audit/q9_coverage_matrix_final_18jul2026.md` | 9 | L24 to L75 | 18jul2026 |
| `docs/web_claude/01_module_instructions/module_27_strategies.txt` | 9 | L43 to L219 | - |
| `docs/web_claude/01_module_instructions/module_30_signal_processor_wiring.txt` | 9 | L43 to L137 | - |
| `docs/audit/monday_post_session_results_20jul2026.md` | 8 | L63 to L384 | 20jul2026 |
| `docs/audit/reconciliation_redesign_design_30jul2026.txt` | 8 | L65 to L369 | 30jul2026 |
| `docs/audit/reservation_nonatomicity_latent_or_live_04aug2026.md` | 8 | L44 to L125 | 04aug2026 |
| `docs/decisions/11_absolute_kill_ladder.md` | 8 | L93 to L182 | header 28-Jul-2026 |
| `docs/decisions/ACTIONS_not_decisions.md` | 8 | L335 to L354 | header 2026-06-15 |
| `docs/design/b1_daily_loss_unrealized_mtm_design_02jul2026.md` | 8 | L10 to L89 | 02jul2026 |
| `docs/web_claude/01_module_instructions/module_21_order_placer.txt` | 8 | L21 to L211 | - |
| `docs/web_claude/02_phase_instructions/phase_g_medium_fixes.txt` | 8 | L54 to L169 | - |
| `docs/05_incident_response.md` | 7 | L110 to L179 | - |
| `docs/MASTER_PENDING_28-Jul-2026.txt` | 7 | L115 to L428 | 28-Jul-2026 |
| `docs/audit/STOP_PROCEDURE_06-Aug-2026.md` | 7 | L98 to L126 | 06-Aug-2026 |
| `docs/audit/q9_batch2_killswitch_toctou_18jul2026.md` | 7 | L31 to L182 | 18jul2026 |
| `docs/web_claude/01_module_instructions/module_37_integration_smoke.txt` | 7 | L60 to L139 | - |
| `docs/audit/ADDENDUM_capital_drift_05-Aug-2026.md` | 6 | L19 to L365 | 05-Aug-2026 |
| `docs/audit/fix2_preflight_capital_checks_10aug2026.md` | 6 | L31 to L238 | 10aug2026 |
| `docs/audit/fixes_15jul2026.md` | 6 | L1 to L113 | 15jul2026 |
| `docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` | 6 | L157 to L315 | 30jul2026 |
| `docs/audit/slice25_never_run_pieces_26jul2026.md` | 6 | L32 to L130 | 26jul2026 |
| `docs/audit/system_audit_14jun2026.md` | 6 | L29 to L195 | 14jun2026 |
| `docs/audit/t2_multi_stock_blockers_28jul2026.md` | 6 | L31 to L291 | 28jul2026 |
| `docs/audit/throttle_selection_and_record_correction_19jul2026.md` | 6 | L27 to L275 | 19jul2026 |
| `docs/temp_config_tracker.md` | 6 | L16 to L22 | header 2026-06-03 |
| `docs/v3/V3_STEP7_ENTRY_ENGINE_GAPMAP.md` | 6 | L13 to L27 | header 12-Jul-2026 |
| `docs/web_claude/01_module_instructions/module_22_eod_squareoff.txt` | 6 | L97 to L271 | - |
| `docs/web_claude/02_phase_instructions/phase_i_final_verdict.txt` | 6 | L38 to L122 | - |
| `docs/web_claude/03_audit_responses/deep_system_audit_2026-04-24.md` | 6 | L26 to L200 | 2026-04-24 |
| `docs/web_claude/04_post_build_ops/task1_audit_closeout_mempalace.txt` | 6 | L57 to L228 | - |
| `docs/01_system_architecture.md` | 5 | L39 to L121 | - |
| `docs/MASTER_PENDING_30-Jul-2026.md` | 5 | L356 to L579 | 30-Jul-2026 |
| `docs/audit/broker_closing_capital_zero_21jul2026.md` | 5 | L9 to L57 | 21jul2026 |
| `docs/audit/capital_snapshot_and_backup_retention_24jul2026.md` | 5 | L7 to L34 | 24jul2026 |
| `docs/audit/capital_snapshot_redirect_25jul2026.md` | 5 | L21 to L77 | 25jul2026 |
| `docs/audit/e4_w10_deploy_20jul2026.md` | 5 | L3 to L174 | 20jul2026 |
| `docs/audit/ledger3b_separability_step1_04aug2026.md` | 5 | L14 to L48 | 04aug2026 |
| `docs/audit/opening_capital_double_count_25jul2026.md` | 5 | L12 to L127 | 25jul2026 |
| `docs/audit/pre15jun_large_orphans_22jul2026.md` | 5 | L30 to L100 | 22jul2026 |
| `docs/audit/pre_deploy_review_checklist_14jul2026.md` | 5 | L18 to L85 | 14jul2026 |
| `docs/audit/slice25_execution_plan_27jul2026.md` | 5 | L76 to L344 | 27jul2026 |
| `docs/audit/wave7_triage_21jul2026.md` | 5 | L29 to L81 | 21jul2026 |
| `docs/decisions/01_e4_w10_pnl_contract.md` | 5 | L9 to L30 | header 19-Jul-2026 |
| `docs/design/p1_eod_broker_sync_assessment_02jul2026.md` | 5 | L52 to L68 | 02jul2026 |
| `docs/expected_alarms.md` | 5 | L154 to L316 | - |
| `docs/pending_skipped_items.txt` | 5 | L30 to L35 | - |
| `docs/v3/V3_STEP10_PIPELINE_PLUMBING_PLAN.md` | 5 | L22 to L175 | header 12-Jul-2026 |
| `docs/web_claude/01_module_instructions/module_41_interactive_startup.txt` | 5 | L398 to L469 | - |
| `docs/web_claude/01_module_instructions/modules_38_39_40_final.txt` | 5 | L18 to L220 | - |
| `docs/web_claude/03_audit_responses/second_audit_response.txt` | 5 | L107 to L184 | - |
| `docs/audit/STOP_PROCEDURE_05-Aug-2026.md` | 4 | L291 to L299 | 05-Aug-2026 |
| `docs/audit/artifact_baseline_reconciliation_19jul2026.md` | 4 | L56 to L117 | 19jul2026 |
| `docs/audit/check1_product_skip_step1_05aug2026.md` | 4 | L56 to L419 | 05aug2026 |
| `docs/audit/deploy_behaviour_delta_prediction_14jul2026.md` | 4 | L40 to L48 | 14jul2026 |
| `docs/audit/followup_investigation_15jul2026.md` | 4 | L30 to L209 | 15jul2026 |
| `docs/audit/mc8_investigation_16jul2026.md` | 4 | L21 to L84 | 16jul2026 |
| `docs/audit/q6_two_pipeline_design_14jul2026.md` | 4 | L16 to L23 | 14jul2026 |
| `docs/audit/signal_mortality_census_19jul2026.md` | 4 | L122 to L201 | 19jul2026 |
| `docs/decisions/RUNBOOK_e4_w10_deploy.md` | 4 | L20 to L52 | - |
| `docs/design/p1_eod_broker_reconcile_build_design_02jul2026.md` | 4 | L15 to L100 | 02jul2026 |
| `docs/first_day_live_runbook.md` | 4 | L13 to L18 | header 2026-06-03 |
| `docs/web_claude/01_module_instructions/consolidated_module_41_with_context.txt` | 4 | L321 to L396 | - |
| `docs/web_claude/03_audit_responses/system_audit_v2_21042026.md` | 4 | L12 to L160 | - |
| `docs/SSOT_AUDIT.md` | 3 | L7 to L9 | header 05-Jun-2026 |
| `docs/SYSTEM_ASSUMPTIONS.md` | 3 | L9 to L28 | header 05-Jun-2026 |
| `docs/audit/FRIDAY_MORNING_07-Aug-2026.md` | 3 | L19 to L92 | 07-Aug-2026 |
| `docs/audit/ROLLBACK_AND_ATTENDANCE_23-Aug-2026.md` | 3 | L467 to L789 | 23-Aug-2026 |
| `docs/audit/batch1_done_16jul2026.md` | 3 | L107 to L114 | 16jul2026 |
| `docs/audit/decision_packages_19jul2026.md` | 3 | L41 to L90 | 19jul2026 |
| `docs/audit/decision_readiness_triage_19jul2026.md` | 3 | L19 to L66 | 19jul2026 |
| `docs/audit/effect_telemetry_phaseB_build_01aug2026.md` | 3 | L58 to L141 | 01aug2026 |
| `docs/audit/f1_daily_loss_after_halt_21jul2026.md` | 3 | L21 to L33 | 21jul2026 |
| `docs/audit/mk3_fk_enforcement_25jul2026.md` | 3 | L105 to L131 | 25jul2026 |
| `docs/audit/mo5_investigation_22jul2026.md` | 3 | L27 to L40 | 22jul2026 |
| `docs/audit/orphan_adoption_22jul2026.md` | 3 | L167 to L306 | 22jul2026 |
| `docs/audit/paper_overnight_carry_26jul2026.md` | 3 | L91 to L153 | 26jul2026 |
| `docs/audit/pending_reconciliation_14jul2026.md` | 3 | L24 to L207 | 14jul2026 |
| `docs/audit/sizing_interaction_impact_report_13jul2026.md` | 3 | L5 to L66 | 13jul2026 |
| `docs/audit_2026-05-18_completed.md` | 3 | L45 to L111 | 2026-05-18 |
| `docs/decisions/DESIGN_09_prune_retention.md` | 3 | L31 to L128 | - |
| `docs/web_claude/03_audit_responses/pre_live_audit_response.txt` | 3 | L70 to L93 | - |
| `docs/web_claude/03_audit_responses/response_54_audit_accounts_nse.txt` | 3 | L75 to L78 | - |
| `README.md` | 2 | L40 to L68 | no document date ("live since 11-May-2026", L9, is the go-live date the header states; corrected at check) |
| `docs/RUNBOOK.md` | 2 | L141 to L153 | header 05-Jun-2026 |
| `docs/audit/VISUAL_APPROVAL_LEDGER_19-Aug-2026.md` | 2 | L33 to L647 | 19-Aug-2026 |
| `docs/audit/alert_stream_fixes_26jul2026.md` | 2 | L363 to L365 | 26jul2026 |
| `docs/audit/attribution_gloss_sweep_21jul2026.md` | 2 | L32 to L33 | 21jul2026 |
| `docs/audit/audit_remediation_status_02jul2026.md` | 2 | L16 to L44 | 02jul2026 |
| `docs/audit/deploy_done_16jul2026.md` | 2 | L20 to L83 | 16jul2026 |
| `docs/audit/deploy_done_batch1_16jul2026.md` | 2 | L113 to L114 | 16jul2026 |
| `docs/audit/deploy_done_mc_cluster_16jul2026.md` | 2 | L82 to L83 | 16jul2026 |
| `docs/audit/deployment_evidence_pb01_shadow_14jul2026.md` | 2 | L26 to L53 | 14jul2026 |
| `docs/audit/e4_w10_deploy_stopped_20jul2026.md` | 2 | L27 to L28 | 20jul2026 |
| `docs/audit/gemini_watchman_alerts_21jul2026.md` | 2 | L28 to L65 | 21jul2026 |
| `docs/audit/kill_persist_busy_timeout_25jul2026.md` | 2 | L68 to L69 | 25jul2026 |
| `docs/audit/mc8_async_hardkill_16jul2026.md` | 2 | L31 to L32 | 16jul2026 |
| `docs/audit/mc_cluster_consolidation_16jul2026.md` | 2 | L63 to L225 | 16jul2026 |
| `docs/audit/monday_preboot_readiness_19jul2026.md` | 2 | L92 to L102 | 19jul2026 |
| `docs/audit/slice25_decomposition_26jul2026.md` | 2 | L113 to L165 | 26jul2026 |
| `docs/audit/w8_backfill_run_28jul2026.md` | 2 | L24 to L25 | 28jul2026 |
| `docs/audit/wave7_nine_investigation_22jul2026.md` | 2 | L33 to L34 | 22jul2026 |
| `docs/broker_integration_audit_2026-06-02.md` | 2 | L216 to L231 | 2026-06-02 |
| `docs/decisions/00_INDEX.md` | 2 | L16 to L29 | header 19-Jul-2026 |
| `docs/decisions/02_d1_concentration_sizing.md` | 2 | L8 to L18 | status line 19-Jul (L3; corrected at check) |
| `docs/disaster_recovery.md` | 2 | L78 to L107 | header 2026-06-23 |
| `docs/ops/offmarket_deploy_plan_03jul2026.md` | 2 | L207 to L219 | 03jul2026 |
| `docs/v3/V3_STEP4_HARDGATE_SCORER_PLAN.md` | 2 | L15 to L146 | header 11-Jul-2026 |
| `docs/v3/V3_STEP9_EXIT_ENGINE_GAPMAP.md` | 2 | L13 to L36 | header 12-Jul-2026 |
| `docs/web_claude/00_source_documents/g1_to_g10_summary.txt` | 2 | L40 to L51 | - |
| `docs/web_claude/01_module_instructions/kickoff_module_38.txt` | 2 | L26 to L41 | - |
| `docs/web_claude/01_module_instructions/module_39_shadow_tracker_full_spec.txt` | 2 | L95 to L96 | - |
| `docs/web_claude/03_audit_responses/address_four_concerns.txt` | 2 | L51 to L71 | - |
| `docs/web_claude/03_audit_responses/deep_system_audit_2026-04-21.md` | 2 | L210 to L268 | 2026-04-21 |
| `docs/web_claude/03_audit_responses/startup_flow_redesign_discussion.txt` | 2 | L45 to L244 | - |
| `docs/web_claude/07_crash_test/00_index_and_addendum.md` | 2 | L162 to L230 | header 04-Jun-2026 |
| `DEPLOYMENT.md` | 1 | L32 to L32 | header 2026-04-21 |
| `docs/03_daily_operations_runbook.md` | 1 | L71 to L71 | - |
| `docs/DEPLOY_CALENDAR_28-JUL_TO_04-AUG.txt` | 1 | L528 to L528 | header 27-Jul-2026 |
| `docs/audit/BOOT_PROOF_75e637c_26-Aug-2026.md` | 1 | L273 to L273 | 26-Aug-2026 |
| `docs/audit/batch_classification_16jul2026.md` | 1 | L34 to L34 | 16jul2026 |
| `docs/audit/check1_deferral_26jul2026.md` | 1 | L149 to L149 | 26jul2026 |
| `docs/audit/check1_external_close_26jul2026.md` | 1 | L132 to L132 | 26jul2026 |
| `docs/audit/check1_w8_build_order_26jul2026.md` | 1 | L33 to L33 | 26jul2026 |
| `docs/audit/ct_harness_safety_18jul2026.md` | 1 | L46 to L46 | 18jul2026 |
| `docs/audit/d3_band_inversion_robustness_19jul2026.md` | 1 | L15 to L15 | 19jul2026 |
| `docs/audit/f2_config_reload_investigation_24jul2026.md` | 1 | L56 to L56 | 24jul2026 |
| `docs/audit/fix_sprint_21jul2026.md` | 1 | L68 to L68 | 21jul2026 |
| `docs/audit/flip_push_plan_04aug2026.md` | 1 | L136 to L136 | 04aug2026 |
| `docs/audit/forward_shadow_capacity_and_d4_feasibility_19jul2026.md` | 1 | L88 to L88 | 19jul2026 |
| `docs/audit/integration_deploy_15jul2026.md` | 1 | L84 to L84 | 15jul2026 |
| `docs/audit/locked_contract_staleness_sweep_22jul2026.md` | 1 | L85 to L85 | 22jul2026 |
| `docs/audit/memory_compaction_20jul2026.md` | 1 | L62 to L62 | 20jul2026 |
| `docs/audit/mo5_deploy_22jul2026.md` | 1 | L91 to L91 | 22jul2026 |
| `docs/audit/ms4_gate1_impact_artifact_13jul2026.md` | 1 | L44 to L44 | 13jul2026 |
| `docs/audit/orphan_adoption_forensics_22jul2026.md` | 1 | L29 to L29 | 22jul2026 |
| `docs/audit/pyc_orphan_sweep_28jul2026.md` | 1 | L40 to L40 | 28jul2026 |
| `docs/audit/regime_phase1_investigation_18jul2026.md` | 1 | L268 to L268 | 18jul2026 |
| `docs/audit/senco_double_entry_27jul2026.md` | 1 | L101 to L101 | 27jul2026 |
| `docs/audit/system_health_audit_15jul2026.md` | 1 | L134 to L134 | 15jul2026 |
| `docs/audit/tick_candle_dormancy_25jul2026.md` | 1 | L240 to L240 | 25jul2026 |
| `docs/audit/wave7_reachability_recheck_22jul2026.md` | 1 | L46 to L46 | 22jul2026 |
| `docs/decisions/10_entry_throttle_admission.md` | 1 | L12 to L12 | header 19jul2026 |
| `docs/decisions/DESIGN_ct_harness_safety.md` | 1 | L50 to L50 | header 21-Jul-2026 |
| `docs/design/a1_e1_orphan_fix_design_02jul2026.md` | 1 | L41 to L41 | 02jul2026 |
| `docs/foundation_engineering_rules.md` | 1 | L105 to L105 | - |
| `docs/incident/2026-09-03_naked_position_ANANTRAJ.md` | 1 | L107 to L107 | 2026-09-03 |
| `docs/trading_system_project_specific_rules.md` | 1 | L146 to L146 | - |
| `docs/web_claude/01_module_instructions/module_18_kill_switch.txt` | 1 | L4 to L4 | - |
| `docs/web_claude/01_module_instructions/module_28_scorer_executor.txt` | 1 | L73 to L73 | - |

### 4.3 The approved records' A09 statements

- **P07-S043** | FACT | Entries of the approved intent-sources files tied to A09 code or naming A09 (script: a table row
  whose text names an A09 file, `price_math`, `_derive_prices`, `_derive_target` or A09), by file (`evidence/` of each
  topic folder): A01 (`A01_AUDIT_INTENT_SOURCES_2026-11-05.md`): IS-7.11 (L285; C.1, publish only after releasing the
  capital lock), IS-10.06 (L337; DH1 and the escalating set), H-n (L472), CD-26 (L1043), and the A01-12 conflict notes
  (L858-865); A02 (`A02_AUDIT_INTENT_SOURCES_2026-11-06.md`): IS-128 (L219), IS-134 (L225), IS-137 (L228), IS-138
  (L229), IS-140 (L231), IS-141 (L232), IS-144 (L235), IS-146 (L237), IS-147 (L238), CD-16 (L318), CD-17 (L319); A03:
  rows 48 (L405) and 60 (L417); A04: IS-33 (L139), IS-110 (L265), IS-113 (L268), CD-08 (L341), CD-47 (L380), question
  14 (L485); A05: IS-26 (L96), IS-57 (L159), IS-163 (L191), IS-172 (L218), IS-177 (L238), CD-11 (L384); A06: IS-107
  (L233), IC-24 (L384), CD-12 (L409), CD-20 (L417), RS-12 (L452), rows 44 (L541), 33 (L606) and 42 (L615); A07: IS-001
  (L159), IS-003 (L161), IS-004 (L162), IS-005 (L163), IS-019 (L184), IS-025 (L190), IS-034 (L255), IS-045 (L346), IS-608
  (L393), IS-622 (L431), IS-059 (L457), IS-060 (L458), IS-061 (L459), IS-642 (L473), IS-644 (L475), IS-072 (L515, L779),
  IC-011 (L720), ISA-Q2 (L917); A08: IS-003 (L173), IS-004 (L174), IS-006 (L176), IS-018 (L188), IS-030 (L257), IS-057
  (L353), IS-070 (L366), IS-093 (L447), IS-595 (L464), IC-004 (L590). Evidence: the files and lines named.
- **P07-S044** | FACT | The approved records' own statements of what A09 receives: the A09 owner rows and hand-off
  summaries of the RECONCILED TOPIC RECORDS (A01 L305 and L317; A02 L342; A03 L406 and L419; A04 L415 and L428; A05 L467
  and L480; A06 L532 and L548; A07 L544 and L560; A08 L508 and L520), the AUDITs' per-part hand-off rows to A09 (for
  example A06 AUDIT L2271, L4011, L4952, L5215, L6551; A07 AUDIT L1209), the Open Issues entries of Table 3.2 and the
  Decision Register's D-44 (P1 to P5). Their items and statements are mapped in section 3. Evidence: the lines named.
- **P07-S045** | HISTORICAL | Statements attributed to Rama in the legacy sources and bearing on A09 (legacy
  attributions, not project decisions; listed for the AUDIT's Rama-statement search): the capital invariant "Rama's"
  (`docs/foundation_engineering_rules.md` L101); Ruling 2 and its OPEN-1 on the symbol-direction flag
  (`docs/audit/rulings_1_2_verification_07aug2026.md` L23-27, L127, L394; A06 RS-12); the one-trade-per-symbol switch
  turned on by Rama (A02 IS-144, RS-03), the sector cap's enforce mode only with Rama's approval (A02 IS-144, RS-04);
  the decision records' "OPEN — Rama's call" on the concentration cap, the allocator and the throttle's admission order
  (A02 IS-137, IS-147); decision 11's "Option A, LEAVE AS-IS" (Open Issues A01-12); the E4/W10 `pnl_delta` contract
  (A04 IS-110, RS-09). The project's own records of Rama's statements are the Open Issues Register's answers (all
  cited unchanged in section 3). Evidence: the lines named.

### 4.4 Tests (stated expectations only; read as text, never run)

- **P07-S046** | FACT | (corrected at check: the Lines column) Table 4.2: the 90 test files that import or construct an A09 class or call one of the
  processor's A09 functions (script; "A09 subject" names which A09 code the file touches; counts are of test functions
  and of `assert`, `.assert...(` and `pytest.raises` lines).

| Test file | A09 subject | Test functions | Assertion lines | Lines |
|---|---|---|---|---|
| `tests/crash_test/ct_day2_isolated.py` | fund_manager | 5 | 0 | 274 |
| `tests/crash_test/ct_day3_isolated.py` | position_sizer, risk_engine, fund_manager | 9 | 3 | 412 |
| `tests/crash_test/ct_day3_isolated_batch2.py` | position_sizer, risk_engine, fund_manager, invariant, strategy_governor | 5 | 0 | 343 |
| `tests/crash_test/test_capital_invariant_violation.py` | fund_manager | 0 | 0 | 98 |
| `tests/crash_test/test_double_release.py` | fund_manager | 0 | 0 | 100 |
| `tests/crash_test/test_fund_manager_edges.py` | fund_manager | 1 | 0 | 134 |
| `tests/crash_test/test_position_sizer_edges.py` | position_sizer, fund_manager | 0 | 0 | 113 |
| `tests/integration/conftest.py` | position_sizer, risk_engine, fund_manager | 0 | 0 | 414 |
| `tests/integration/test_alerts_pipeline.py` | fund_manager | 4 | 14 | 211 |
| `tests/integration/test_emergency_exit_chain.py` | price_math, fund_manager | 1 | 13 | 224 |
| `tests/integration/test_end_to_end_smoke.py` | risk_engine | 11 | 61 | 799 |
| `tests/integration/test_hardening_scenarios.py` | position_sizer, risk_engine, fund_manager | 5 | 25 | 328 |
| `tests/integration/test_q9_capital_invariant_wired.py` | fund_manager, invariant | 6 | 34 | 419 |
| `tests/integration/test_q9_consecutive_losses_wired.py` | risk_engine | 13 | 33 | 411 |
| `tests/integration/test_q9_daily_loss_limit_wired.py` | risk_engine, fund_manager | 1 | 32 | 375 |
| `tests/integration/test_q9_live_seed_mc1_wired.py` | fund_manager | 14 | 56 | 615 |
| `tests/integration/test_q9_post_restart_capital_wired.py` | position_sizer, fund_manager | 13 | 57 | 700 |
| `tests/integration/test_q9_sizing_floors_caps_wired.py` | position_sizer, fund_manager, performance_allocator | 21 | 109 | 951 |
| `tests/unit/test_a1e1_recovery_matrix.py` | fund_manager | 21 | 84 | 596 |
| `tests/unit/test_a3_entry_kill_recheck.py` | fund_manager | 4 | 23 | 228 |
| `tests/unit/test_alert_watcher.py` | fund_manager | 40 | 83 | 883 |
| `tests/unit/test_b1_reconciler_mtm.py` | fund_manager | 6 | 12 | 148 |
| `tests/unit/test_config_auditor.py` | position_sizer | 57 | 94 | 629 |
| `tests/unit/test_delivery_config_independence.py` | position_sizer, risk_engine, fund_manager | 21 | 42 | 570 |
| `tests/unit/test_diary4_tier_multiplier.py` | position_sizer, fund_manager | 19 | 46 | 259 |
| `tests/unit/test_drift_handler.py` | drift_handler | 14 | 49 | 477 |
| `tests/unit/test_e2_capital_tightening.py` | fund_manager, drift_handler | 10 | 32 | 434 |
| `tests/unit/test_e3_hygiene.py` | fund_manager | 9 | 28 | 801 |
| `tests/unit/test_e4_event_loop_safety.py` | sp_a09 | 16 | 30 | 736 |
| `tests/unit/test_e4_w10_pnl_contract.py` | fund_manager | 20 | 42 | 598 |
| `tests/unit/test_eod_lifecycle_pipeline_aware.py` | risk_engine | 23 | 54 | 571 |
| `tests/unit/test_evidence_contract.py` | risk_engine | 84 | 227 | 1632 |
| `tests/unit/test_fix063_two_pass_eod.py` | fund_manager | 3 | 6 | 254 |
| `tests/unit/test_fix066_entry_offset_margin.py` | position_sizer, fund_manager | 5 | 16 | 284 |
| `tests/unit/test_fix067_ms1_fresh_anchor.py` | fund_manager, sp_a09 | 7 | 27 | 249 |
| `tests/unit/test_fix073_eod_entry_cutoff.py` | fund_manager | 5 | 13 | 371 |
| `tests/unit/test_fix075_price_drift.py` | fund_manager | 6 | 20 | 511 |
| `tests/unit/test_fix129_cold_start_safety.py` | fund_manager | 8 | 10 | 160 |
| `tests/unit/test_fix129_rejection_handling.py` | fund_manager | 5 | 11 | 309 |
| `tests/unit/test_fix130_sl_gap_buffer.py` | sp_a09 | 6 | 11 | 194 |
| `tests/unit/test_fix130_strategy_governor.py` | strategy_governor | 9 | 19 | 274 |
| `tests/unit/test_fix133_dynamic_sizing.py` | position_sizer, fund_manager | 5 | 9 | 129 |
| `tests/unit/test_fix135_shadow_engine.py` | shadow_engine | 17 | 27 | 279 |
| `tests/unit/test_fix148_broker_gaps.py` | fund_manager | 18 | 49 | 771 |
| `tests/unit/test_fix181.py` | price_math, fund_manager | 44 | 79 | 593 |
| `tests/unit/test_fix1_carried_position_rehydrate.py` | fund_manager | 10 | 49 | 530 |
| `tests/unit/test_fund_manager.py` | fund_manager | 85 | 259 | 2512 |
| `tests/unit/test_gate8_sector_toctou.py` | position_sizer, risk_engine, fund_manager | 3 | 14 | 139 |
| `tests/unit/test_h7_strategy_cap_toctou.py` | fund_manager, sp_a09 | 7 | 17 | 247 |
| `tests/unit/test_h8_shadow_tracker_strategy_column.py` | price_math | 2 | 5 | 122 |
| `tests/unit/test_instrument_cache_integration.py` | position_sizer, fund_manager | 14 | 17 | 393 |
| `tests/unit/test_invariant.py` | invariant | 34 | 33 | 729 |
| `tests/unit/test_main.py` | position_sizer, risk_engine, fund_manager | 81 | 123 | 1293 |
| `tests/unit/test_mc1_live_seed_rehydrate.py` | fund_manager | 11 | 47 | 452 |
| `tests/unit/test_mc3_per_bucket_invariant.py` | fund_manager, invariant | 5 | 9 | 250 |
| `tests/unit/test_mc5_commit_adopted_cas.py` | fund_manager | 5 | 20 | 261 |
| `tests/unit/test_mc6_zero_multiplier_skip.py` | position_sizer, fund_manager | 7 | 22 | 152 |
| `tests/unit/test_mc7_release_committed_margin.py` | fund_manager | 6 | 17 | 266 |
| `tests/unit/test_mo1_flatten_quote_key.py` | price_math | 2 | 10 | 94 |
| `tests/unit/test_mo2_check4_partial_capital.py` | fund_manager | 7 | 29 | 322 |
| `tests/unit/test_ni17_qty_cap_guards_the_output.py` | position_sizer, fund_manager | 4 | 12 | 100 |
| `tests/unit/test_ni18_constraint_reports_multiplier.py` | position_sizer, fund_manager | 4 | 12 | 105 |
| `tests/unit/test_ni19_segment_split_is_partial_by_design.py` | position_sizer | 4 | 4 | 84 |
| `tests/unit/test_ni3_delivery_count_caps_are_live.py` | risk_engine | 4 | 14 | 119 |
| `tests/unit/test_ni5_position_sizer_policy_required.py` | position_sizer, risk_engine, fund_manager | 6 | 10 | 172 |
| `tests/unit/test_ni9_delivery_count_caps_required.py` | risk_engine, fund_manager | 4 | 6 | 90 |
| `tests/unit/test_nocil_clamp_fix.py` | price_math | 11 | 33 | 296 |
| `tests/unit/test_one_trade_per_symbol_direction.py` | sp_a09 | 19 | 24 | 241 |
| `tests/unit/test_order_placer.py` | fund_manager | 126 | 415 | 5139 |
| `tests/unit/test_order_reconciler.py` | fund_manager, drift_handler | 97 | 346 | 3702 |
| `tests/unit/test_p0_live_day1_fixes.py` | price_math, position_sizer, risk_engine, fund_manager | 25 | 51 | 527 |
| `tests/unit/test_phase19_batch2.py` | fund_manager | 5 | 17 | 201 |
| `tests/unit/test_phase3_delivery_caps_conditional_capital.py` | risk_engine, fund_manager | 11 | 20 | 241 |
| `tests/unit/test_portfolio_allocator.py` | fund_manager | 19 | 45 | 292 |
| `tests/unit/test_position_sizer.py` | position_sizer, fund_manager | 47 | 138 | 1170 |
| `tests/unit/test_position_sizer_delivery_contract.py` | position_sizer | 5 | 10 | 114 |
| `tests/unit/test_price_math.py` | price_math | 21 | 41 | 287 |
| `tests/unit/test_risk_engine.py` | position_sizer, risk_engine, fund_manager | 49 | 128 | 1516 |
| `tests/unit/test_signal_processor.py` | position_sizer, risk_engine, fund_manager, sp_a09 | 79 | 155 | 2500 |
| `tests/unit/test_slice1_rr_aftercheck.py` | fund_manager | 24 | 57 | 642 |
| `tests/unit/test_slippage_control.py` | price_math | 34 | 50 | 294 |
| `tests/unit/test_sr_v2_continue.py` | sp_a09 | 7 | 33 | 246 |
| `tests/unit/test_strategies.py` | sp_a09 | 37 | 69 | 685 |
| `tests/unit/test_structure_exit_manager.py` | price_math | 23 | 63 | 565 |
| `tests/unit/test_t2_limit_paths.py` | price_math | 7 | 20 | 196 |
| `tests/unit/test_tgt_retry.py` | fund_manager | 25 | 77 | 641 |
| `tests/unit/test_tick2_pipeline_scoped_daily_gate.py` | risk_engine, sp_a09 | 16 | 28 | 300 |
| `tests/unit/test_tick_failsafe_snap.py` | price_math | 12 | 18 | 158 |
| `tests/unit/test_time_authority_sweep.py` | risk_engine | 5 | 12 | 164 |
| `tests/unit/test_unit3a_leverage_validation.py` | fund_manager | 19 | 30 | 304 |

  (corrected at check) The "Lines" column gives each file's line count; the draft's column was one more in all 90
  rows (it counted the empty piece after the final newline), for example `tests/unit/test_fix130_strategy_governor.py`
  has 274 lines and `tests/unit/test_fund_manager.py` 2,512. The selection is broader than "import or construct an A09
  class": some rows reach A09 code only through mocks or indirect paths (for example `_MockRiskEngine` in
  `tests/unit/test_evidence_contract.py` L1355-1356, `_MockFundManager` in `tests/unit/test_order_placer.py`
  L171-172); a scan for imports of the eight `capital/` modules and `orders/price_math.py`, constructions of the A09
  classes and calls of the processor's A09 functions finds no test file outside the 90.

- **P07-S047** | FACT | The test functions of the 44 files dedicated to A09 code (name and line; the name states the
  expectation; nothing was run). The parts cite tests in only eight places (`tests/unit/test_position_sizer.py`,
  P02-S026; `tests/unit/test_phase19_batch2.py`, P04-S051; `tests/unit/test_fix130_strategy_governor.py`, P06-S028 and
  P06-S033; `tests/unit/test_fix135_shadow_engine.py`, P06-S078 to P06-S081; `tests/integration/test_q9_sizing_floors_caps_wired.py`,
  P06-S061 to P06-S065; `tests/unit/test_sr_v2_continue.py` L109 (writes `_perf_weights`); `ops_dashboard/tests/conftest.py` L204 (a fixture holding the three performance keys);
  `tests/crash_test/ct_day3_isolated_batch2.py`, P06-S130 (added at the P06 check)).

  - `tests/unit/test_price_math.py` (21): `test_calc_sl_price_long` L24, `test_calc_sl_price_short` L30, `test_calc_sl_price_accepts_buy_sell_side` L36, `test_calc_tgt_price_long_rr2` L51, `test_calc_tgt_price_short_rr2` L58, `test_calc_tgt_price_matches_order_placer_formula` L65, `test_calc_tgt_price_matches_shadow_tracker_formula` L77, `test_calc_tgt_price_sl_equals_entry_gives_entry` L89, `test_gate_tgt_long_clamped_below_fill_unplaceable` L148, `test_gate_tgt_long_clamped_above_fill_placeable` L161, `test_gate_tgt_short_clamped_above_fill_unplaceable` L173, `test_gate_tgt_short_clamped_below_fill_placeable` L185, `test_gate_sl_long_clamped_below_fill_is_benign_placeable` L196, `test_gate_sl_long_clamped_at_or_above_fill_unplaceable` L209, `test_gate_sl_short_clamped_above_fill_is_benign_placeable` L220, `test_gate_sl_short_clamped_at_or_below_fill_unplaceable` L231, `test_gate_inside_band_unchanged_placeable` L241, `test_gate_no_band_data_passthrough_placeable` L252, `test_gate_nonpositive_price_unplaceable` L261, `test_gate_zero_entry_fill_fails_open_placeable` L270, `test_gate_invalid_leg_raises` L280.
  - `tests/unit/test_nocil_clamp_fix.py` (11): `test_e2_place_exits_tgt_unplaceable_nocil_replay` L85, `test_e2_place_exits_tgt_unplaceable_short` L108, `test_e3_place_exits_sl_unplaceable_raises_nothing_placed` L127, `test_e3_benign_sl_clamp_still_places_both_legs` L142, `test_e4_place_tgt_only_unplaceable_not_placed` L164, `test_e4_place_tgt_only_placeable_after_band_relaxes` L176, `test_e6_tgt_retry_cycle_no_typeerror` L196, `test_e7_clamp_gate_is_sole_chokepoint` L214, `test_e8_gate_verdict_uses_settled_average_not_an_earlier_fill` L232, `test_e9_normal_long_targets_stay_placeable` L272, `test_e7_co_and_reconciler_assert_never_clamp` L287.
  - `tests/unit/test_tick_failsafe_snap.py` (12): `test_resolve_tick_present_is_symbol_specific` L53, `test_resolve_tick_missing_falls_back_and_warns` L60, `test_resolve_tick_cache_none_falls_back` L67, `test_resolve_tick_nonpositive_falls_back` L72, `test_missing_tick_warning_throttled_once_per_symbol` L78, `test_snap_missing_symbol_never_unrounded` L88, `test_snap_iris_005` L95, `test_snap_tinytick_001_symbol_specific` L101, `test_snap_sl_rounds_away_from_trigger_direction_preserved` L107, `test_modify_order_live_snaps_price_and_trigger` L118, `test_modify_order_parity_snaps_in_both_modes` L127, `test_no_bypass_place_order_submits_snapped_price` L145.
  - `tests/unit/test_position_sizer.py` (47): `test_risk_bound_qty` L144, `test_capital_bound_qty` L165, `test_concentration_bound_qty` L184, `test_tier_high_full_size` L207, `test_tier_medium_reduces_qty` L216, `test_tier_low_reduces_qty_audit_regression` L226, `test_lot_size_rounding_snaps_down` L245, `test_lot_size_larger_than_computed_qty_fails` L255, `test_fix021_high_skew_rejected` L272, `test_fix021_acceptable_skew_proceeds` L296, `test_fix021_lot_size_one_never_rejected` L317, `test_fix021_threshold_configurable` L337, `test_intraday_uses_intraday_bucket` L379, `test_delivery_uses_positional_bucket` L391, `test_intraday_exhausted_positional_has_cash_fails` L404, `test_margin_calc_intraday_5x_leverage` L422, `test_margin_calc_delivery_1x_leverage` L434, `test_sl_wrong_side_buy_logs_warning` L454, `test_sl_wrong_side_sell_logs_warning` L467, `test_sl_direction_warning_buy_with_a_real_logger` L509, `test_sl_direction_warning_sell_with_a_real_logger` L535, `test_the_real_logger_check_could_have_gone_red` L551, `test_no_extra_dict_uses_a_reserved_logrecord_key` L565, `test_entry_price_zero_raises_valueerror` L618, `test_sl_equals_entry_returns_failure` L629, `test_invalid_intent_raises_valueerror` L640, `test_invalid_tier_raises_valueerror` L651, `test_invalid_lot_size_raises_valueerror` L662, `test_invalid_side_raises_valueerror` L673, `test_determinism_same_inputs_same_result` L688, `test_breakdown_shows_all_three_candidates` L706, `test_reason_nonempty_on_success_and_failure` L722, `test_success_implies_qty_meets_minimums` L737, `test_risk_amount_equals_qty_times_sl_distance` L759, `test_sizing_result_is_frozen` L774, `test_sl_distance_uses_abs_regardless_of_side` L791, `test_fix041_sl_distance_zero` L810, `test_fix041_sl_distance_micro_fraction` L825, `test_fix041_qty_explosion_guard` L840, `test_fix041_penny_stock_guard` L858, `test_fix041_normal_sl_distance_proceeds` L871, `test_fix144_position_value_exceeds_cap_rejected` L888, `test_fix144_position_value_within_cap_proceeds` L918, `test_fix144_cap_logs_critical` L937, `test_fix072_live_margin_used_over_static` L976, `test_fix072_fallback_to_static_on_api_failure` L1017, `test_fix072_no_adapter_uses_static` L1062.
  - `tests/unit/test_position_sizer_delivery_contract.py` (5): `test_unconfigured_delivery_refuses_it_does_not_inherit` L65, `test_each_missing_delivery_key_is_named_individually` L77, `test_delivery_knob_set_but_intraday_uses_global` L90, `test_delivery_bucket_applies_the_delivery_risk` L100, `test_delivery_max_position_value_is_inert_on_intraday` L110.
  - `tests/unit/test_diary4_tier_multiplier.py` (19): `test_on_mode_score_based_sizing_unchanged` L54, `test_schema_default_enabled_is_true` L63, `test_shipped_config_default_enabled_is_true` L70, `test_on_mode_breakdown_fields` L76, `test_off_mode_three_scores_yield_same_qty` L90, `test_off_mode_flat_value_caps_qty` L98, `test_off_mode_safety_ceiling_caps_below_flat` L110, `test_off_mode_skip_when_below_one_lot` L119, `test_off_mode_lot_size_rounding_floor` L128, `test_off_mode_breakdown_fields` L135, `test_off_path_is_mode_agnostic_parity` L148, `test_pydantic_rejects_off_without_positive_flat` L176, `test_pydantic_accepts_on_with_null_flat_value` L181, `test_pydantic_accepts_off_with_positive_flat` L186, `test_sizer_init_rejects_off_without_flat` L191, `test_create_trade_persists_sizing_breakdown` L198, `test_preflight_tier_mode_check_on` L237, `test_preflight_tier_mode_check_off` L245, `test_cron_officer_eod_tier_mode_line` L253.
  - `tests/unit/test_fix066_entry_offset_margin.py` (5): `test_entry_offset_pct_applied_to_margin` L88, `test_entry_offset_pct_zero_unchanged_margin` L137, `test_entry_offset_pct_default_zero` L167, `test_entry_offset_pct_one_percent` L194, `test_qty_by_capital_reduced_with_offset` L226.
  - `tests/unit/test_fix133_dynamic_sizing.py` (5): `test_high_perf_weight_larger_qty` L45, `test_low_perf_weight_smaller_qty` L56, `test_perf_weight_zero_skips_the_trade` L67, `test_perf_weight_large_capped_at_2x` L92, `test_perf_weight_breakdown_recorded` L105.
  - `tests/unit/test_mc6_zero_multiplier_skip.py` (7): `test_zero_multiplier_skips_instead_of_flooring_to_one_lot` L64, `test_negative_multiplier_skips_too` L76, `test_negative_tier_times_zero_perf_is_negative_zero_and_still_skips` L93, `test_tiny_positive_multiplier_still_gets_one_lot` L110, `test_normal_positive_multiplier_is_unchanged` L123, `test_the_2x_cap_and_scaling_are_unchanged` L132, `test_production_is_unaffected_because_the_allocator_clamps_min_weight` L145.
  - `tests/unit/test_ni17_qty_cap_guards_the_output.py` (4): `test_the_premise_the_input_guard_cannot_see_this` L69, `test_the_multiplier_carries_the_ORDER_past_a_cap_the_input_never_trips` L77, `test_production_settings_are_unaffected` L88, `test_the_input_guard_still_works_and_was_not_moved` L95.
  - `tests/unit/test_ni18_constraint_reports_multiplier.py` (4): `test_the_rung_is_named_when_it_actually_binds` L61, `test_the_rung_is_NOT_named_when_the_multiplier_lifts_above_it` L71, `test_a_shrinking_multiplier_still_names_the_rung` L83, `test_ni18_changed_the_label_and_NOT_the_quantity` L91.
  - `tests/unit/test_ni19_segment_split_is_partial_by_design.py` (4): `test_the_three_percentage_rungs_are_split_per_book` L48, `test_the_five_mechanics_are_global_and_that_is_recorded` L56, `test_a_delivery_order_is_sized_on_delivery_percentages` L70, `test_the_boundary_is_exactly_these_eight` L78.
  - `tests/unit/test_ni5_position_sizer_policy_required.py` (6): `test_policy_limits_have_no_default` L77, `test_programming_defaults_are_kept_and_unchanged` L86, `test_omitting_a_policy_limit_raises` L94, `test_the_classification_matches_riskengines_stated_contract` L105, `test_behaviour_is_unchanged_when_the_values_are_passed` L119, `test_every_construction_site_in_the_tree_passes_all_three` L132.
  - `tests/unit/test_risk_engine.py` (49): `test_all_checks_pass` L256, `test_kill_switch_active_rejects` L279, `test_kill_switch_none_skips_check` L296, `test_sizing_valid_failure` L321, `test_capital_insufficient_intraday` L339, `test_capital_insufficient_positional` L357, `test_open_positions_at_limit` L378, `test_open_positions_counts_in_flight` L409, `test_fix185_hard_cap_burst_via_reservations` L438, `test_fix185_reservations_allow_final_slot` L471, `test_daily_trades_at_limit` L496, `test_bugb_daily_cap_burst_via_reservations` L535, `test_bugb_daily_cap_allows_final_slot` L562, `test_bugb_rejected_does_not_burn_daily_quota` L587, `test_bugb_restart_floor_via_pending_fill` L615, `test_bugb_replay_18jun_overshoot` L643, `test_consecutive_losses_at_limit` L680, `test_breakeven_not_counted_as_loss` L702, `test_zero_pnl_not_counted_as_loss` L734, `test_daily_loss_at_limit` L754, `test_daily_loss_positive_pnl_not_rejected` L771, `test_fix035_daily_loss_includes_unrealized_mtm` L786, `test_fix035_daily_loss_unrealized_keeps_under_limit` L812, `test_fix035_daily_loss_unrealized_offsets_realized_loss` L833, `test_sector_exposure_at_limit` L854, `test_sector_exposure_counts_in_flight_and_open` L879, `test_sector_cap_observe_mode_logs_would_reject_not_rejects` L913, `test_sector_exposure_sums_multi_position_resting_book_by_sector` L941, `test_risk_engine_docstring_references_the_real_sector_method` L957, `test_sector_exposure_statuses_default_is_byte_identical` L969, `test_effective_sector_margin_folds_reserved_not_placed` L985, `test_effective_sector_margin_no_double_count_pending_and_reservation` L1009, `test_effective_sector_margin_degrades_loudly` L1030, `test_duplicate_symbol_open` L1057, `test_duplicate_symbol_in_flight` L1075, `test_fix019_contrary_position_open_long_send_short` L1097, `test_fix019_contrary_position_concurrent_long_short` L1122, `test_fix019_same_direction_not_blocked_by_contrary_check` L1145, `test_fix019_no_existing_position_approve_normally` L1176, `test_check_order_first_failing_wins` L1193, `test_short_circuit_checks_run_length` L1215, `test_sector_lookup_raises_uses_unknown` L1237, `test_snapshot_has_all_nine_fields` L1263, `test_no_schism_same_margin_as_sizer` L1294, `test_determinism_same_inputs_same_result` L1330, `test_b1_shadow_off_enforces_realized_only_but_logs_would_reject` L1363, `test_b1_enforce_on_rejects_on_realized_plus_unrealized` L1385, `test_b1_enforce_on_but_stale_falls_back_to_realized_only_with_warn` L1403, `test_b1_enforce_realized_only_still_rejects_regression` L1424.
  - `tests/unit/test_ni3_delivery_count_caps_are_live.py` (4): `test_no_surviving_claim_that_the_delivery_count_caps_are_inert` L56, `test_the_stale_claim_sweep_can_go_red` L62, `test_the_antecedent_is_false_in_the_shipped_config` L75, `test_the_branch_ni3_redescribes_is_the_branch_that_is_wired` L92.
  - `tests/unit/test_ni9_delivery_count_caps_required.py` (4): `test_the_signature_no_longer_carries_the_silent_defaults` L52, `test_gating_a_DELIVERY_entry_without_the_caps_REFUSES` L61, `test_an_INTRADAY_entry_is_unaffected_by_the_missing_caps` L74, `test_supplying_the_caps_restores_normal_gating` L85.
  - `tests/unit/test_gate8_sector_toctou.py` (3): `test_reserved_not_placed_folds_into_effective_via_real_reservation` L85, `test_full_approve_rejects_when_reservation_pushes_over_cap` L107, `test_no_reservation_effective_equals_db_truth` L131.
  - `tests/unit/test_tick2_pipeline_scoped_daily_gate.py` (16): `test_intraday_completed_blocks_intraday_and_ALLOWS_delivery` L102, `test_delivery_completed_blocks_delivery_and_ALLOWS_intraday` L110, `test_cover_orders_count_as_INTRADAY` L117, `test_delivery_is_a_CLOSED_set_and_intraday_is_its_COMPLEMENT` L125, `test_an_unresolvable_product_blocks_BOTH_pipelines` L139, `test_pipeline_None_reproduces_the_OLD_gate_exactly` L148, `test_multiple_ENTRY_legs_do_not_double_count` L158, `test_the_SENCO_shape_is_still_blocked` L173, `test_FAILED_and_REJECTED_attempts_still_do_not_consume_the_day` L181, `test_direction_still_scopes_the_gate` L191, `test_yesterdays_trade_does_not_block_today` L198, `test_paper_and_live_resolve_IDENTICALLY` L205, `test_gate_passes_the_pipeline_and_names_it_in_the_reject` L227, `test_gate_2_and_gate_3_are_untouched` L238, `test_the_gate_does_not_depend_on_the_processor_INSTANCE` L249, `test_the_gate_RUNS_on_a_bare_stub__the_carried_countermeasure` L266.
  - `tests/unit/test_one_trade_per_symbol_direction.py` (19): `test_off_is_a_true_no_op_and_never_even_reads_the_store` L84, `test_the_SHIPPED_config_has_the_rule_ON` L98, `test_the_CODE_default_stays_off_so_an_absent_key_cannot_silently_enable_it` L110, `test_todays_senco_reentry_is_blocked_when_ON` L122, `test_todays_senco_reentry_is_ALLOWED_when_OFF` L130, `test_a_short_entry_after_a_long_exit_is_allowed` L137, `test_a_second_short_after_a_short_IS_blocked` L144, `test_a_broker_rejected_entry_does_not_consume_the_days_slot` L152, `test_the_gate_reuses_fix181s_status_set_rather_than_restating_it` L161, `test_first_trade_of_the_day_is_never_blocked` L172, `test_a_different_symbol_is_not_blocked` L176, `test_yesterdays_trade_does_not_block_today` L181, `test_an_open_position_still_blocks_a_same_direction_entry` L188, `test_the_block_fires` L204, `test_the_opposite_direction_still_passes` L209, `test_a_rejected_order_does_not_consume_the_slot` L214, `test_the_first_trade_of_the_day_is_never_blocked` L218, `test_the_day_boundary_releases_the_symbol_tomorrow` L221, `test_it_blocks_only_the_traded_direction_across_a_full_day` L233.
  - `tests/unit/test_h7_strategy_cap_toctou.py` (7): `test_toctou_burst_old_pattern_blows_cap_new_pattern_enforces` L103, `test_dedup_single_cap_check_and_all_paths_route_through_it` L179, `test_under_cap_allows` L194, `test_at_cap_rejects` L202, `test_live_reservation_counts_toward_cap` L213, `test_other_strategy_not_counted` L226, `test_count_live_reservations_for_strategy_is_scoped` L237.
  - `tests/unit/test_fund_manager.py` (85): `test_initialize_splits_buckets_correctly` L112, `test_initialize_writes_ledger_row` L128, `test_margin_intraday_5x_leverage` L144, `test_margin_delivery_1x_leverage` L151, `test_margin_not_notional` L158, `test_reserve_intraday_draws_from_intraday_bucket` L171, `test_reserve_delivery_draws_from_positional_bucket` L187, `test_reserve_insufficient_returns_failure_no_state_change` L202, `test_reserve_writes_ledger_row` L218, `test_reservation_id_is_16_hex_chars` L231, `test_release_restores_available` L248, `test_release_twice_second_returns_false` L263, `test_release_unknown_id_returns_false` L277, `test_commit_full_fill_moves_reserved_to_used` L291, `test_commit_partial_fill_excess_returns_to_available` L305, `test_commit_higher_fill_price_deducts_deficit_from_available` L323, `test_commit_higher_fill_price_invariant_holds_across_many_fills` L342, `test_release_used_profit_increases_available_and_pnl` L361, `test_release_used_loss_decreases_daily_pnl` L379, `test_release_used_short_profit` L394, `test_release_used_short_loss` L410, `test_release_used_rejects_invalid_direction` L426, `test_daily_loss_limit_breach_fires_callback` L440, `test_sync_from_broker_updates_total_recomputes_available` L461, `test_sync_from_broker_does_not_touch_reserved_or_used` L474, `test_sync_never_subtracts_used_from_broker_balance` L492, `test_get_snapshot_returns_frozen_consistent_view` L518, `test_drain_intraday_can_still_reserve_delivery` L541, `test_cross_bucket_borrowing_forbidden` L559, `test_constructor_bucket_pct_not_summing_to_1_raises` L579, `test_constructor_missing_leverage_entry_raises` L592, `test_invariant_violation_raises_capital_invariant_violation` L609, `test_reset_daily_pnl_zeroes_pnl_leaves_reserved_used` L644, `test_fix035_update_unrealized_mtm_stores_value` L675, `test_fix035_get_total_unrealized_mtm_sums_all_trades` L700, `test_b1_mtm_freshness_status` L720, `test_b1_prune_set_based` L745, `test_b1_mtm_does_not_touch_capital_invariant` L761, `test_fix035_remove_unrealized_mtm_cleans_up` L782, `test_fix035_thread_safe_unrealized_mtm_operations` L809, `test_ledger_write_failure_rolls_back_mutation` L841, `test_thread_safety_100_concurrent_reserve_release` L874, `test_bl5_write_ahead_ledger_row_precedes_state_mutation` L921, `test_bl5_session_id_in_every_ledger_row` L962, `test_bl5_entry_type_check_constraint_rejects_bogus_value` L987, `test_bl5_margin_delta_positive_on_reserve` L1012, `test_bl5_margin_delta_negative_on_release_used` L1029, `test_bl5_pnl_delta_positive_on_long_profit` L1051, `test_bl5_pnl_delta_positive_on_short_profit` L1075, `test_bl5_direction_null_on_non_release_used_entries` L1098, `test_bl5_dead_capital_ledger_table_is_removed` L1119, `test_rehydrate_with_no_open_trades_is_noop` L1216, `test_rehydrate_replays_reserve_only` L1233, `test_rehydrate_replays_reserve_commit` L1267, `test_rehydrate_replays_full_cycle_short` L1295, `test_rehydrate_direction_lookup_from_trade_row` L1336, `test_rehydrate_missing_ledger_rows_is_anomaly` L1363, `test_rehydrate_raises_on_invariant_violation` L1383, `test_rehydrate_does_not_write_ledger_entries` L1414, `test_rehydrate_preserves_post_snapshot_equality` L1442, `test_rehydrate_multiple_reservations` L1519, `test_rehydrate_replays_todays_realized_pnl` L1553, `test_rehydrate_ignores_prior_days_pnl` L1581, `test_rehydrate_uses_entry_actual_price_over_target` L1606, `test_rehydrate_uses_qty_filled_over_planned` L1637, `test_bl9_invariant_violation_on_reserve_fires_hard_kill` L1691, `test_bl9_invariant_violation_on_release_fires_hard_kill` L1716, `test_bl9_invariant_violation_on_commit_fires_hard_kill` L1740, `test_bl9_invariant_violation_on_release_used_fires_hard_kill` L1772, `test_bl9_hard_kill_exception_does_not_swallow_invariant_violation` L1804, `test_bl9_invariant_violation_still_fires_on_critical_callback` L1829, `test_bl9_invariant_violation_with_kill_switch_none_degrades_gracefully` L1854, `test_c1_hard_kill_runs_with_lock_released` L1900, `test_c1_handle_invariant_violation_called_only_after_lock_release` L1960, `test_bl3_get_live_reservations_returns_locked_snapshot_copy` L1999, `test_bl4_commit_to_used_normal_path_no_hard_kill` L2066, `test_bl4_commit_to_used_ledger_write_failure_triggers_hard_kill` L2084, `test_bl4_commit_to_used_apply_failure_triggers_hard_kill` L2116, `test_bl4_commit_to_used_invariant_failure_still_triggers_bl4_hard_kill` L2143, `test_bl4_commit_to_used_hard_kill_called_before_reraise` L2176, `test_bl4_commit_to_used_with_kill_switch_none_logs_no_crash` L2206, `test_bl4_commit_to_used_kill_switch_failure_still_reraises_original` L2238, `test_bl4_commit_to_used_bl4_handler_does_not_fire_on_critical_callback` L2272, `test_fix051_500_mutations_exact_sum_no_drift` L2319, `test_fix051_correct_after_restart` L2359.
  - `tests/unit/test_unit3a_leverage_validation.py` (19): `test_01_the_shipped_config_loads` L91, `test_02_absolute_ceiling_is_an_internal_constant` L98, `test_03_neutrality_oracle_reproduces_real_production_margins` L128, `test_04_cover_and_bracket_orders_still_resolve` L144, `test_05_each_missing_intent_is_rejected` L153, `test_09_intraday_dropped_decimal_low_is_rejected` L159, `test_10_delivery_is_pinned_to_exactly_one` L165, `test_11_zero_is_rejected` L173, `test_12_negative_is_rejected` L178, `test_13_above_the_ceiling_is_rejected` L183, `test_13b_bracket_and_delivery_are_now_covered_too` L193, `test_14_non_finite_is_rejected_explicitly` L200, `test_14b_nan_would_have_survived_a_bounds_only_check` L206, `test_15_governance_block_validates_itself` L223, `test_16_absolute_ceiling_cannot_be_raised_from_yaml` L229, `test_17_a_deliberate_governance_widening_is_permitted_without_code` L237, `test_18_parity_one_validator_serves_both_modes` L244, `test_mutation_map_documents_what_must_break_this_file` L264, `test_unit3b_cases_15_and_16_are_named_and_unasserted` L278.
  - `tests/unit/test_mc3_per_bucket_invariant.py` (5): `test_t1_per_bucket_negative_used_raises` L112, `test_t2_per_bucket_negative_reserved_raises` L138, `test_t3_both_buckets_guarded` L157, `test_t4_no_false_positive_on_legitimate_states` L186, `test_t5_tolerance_boundary` L232.
  - `tests/unit/test_mc5_commit_adopted_cas.py` (5): `test_two_concurrent_nongating_callers_cannot_double_commit` L101, `test_the_claim_is_released_so_a_later_legitimate_call_is_still_guarded` L175, `test_the_claim_is_released_when_the_commit_fails` L194, `test_a_gating_caller_still_commits_normally` L223, `test_the_caller_gate_still_admits_exactly_one_winner` L245.
  - `tests/unit/test_mc7_release_committed_margin.py` (6): `test_t1_green_release_reverses_committed_margin_across_leverage_change` L122, `test_t1_red_recompute_fallback_reproduces_drift` L142, `test_t2_warm_restart_same_leverage_used_to_zero` L166, `test_t3_partial_release_proportional_committed_margin` L183, `test_t4_multi_bucket_each_reverses_committed` L210, `test_t5_mc1_carryover_preserved_after_fix` L239.
  - `tests/unit/test_mc1_live_seed_rehydrate.py` (11): `test_T1_core_double_count_red_green` L140, `test_T1a_loss_day_sign` L166, `test_T1b_multi_trade` L188, `test_T1c_multi_bucket_parity_to_paper` L210, `test_T2_paper_untouched` L248, `test_T3_cold_boot_noop` L275, `test_T4_sync_drift_red_green` L296, `test_T5a_divergent_midnight_floors_break_the_cancellation` L353, `test_T5b_single_shared_floor_survives_midnight` L385, `test_T5c_no_arg_carryover_still_matches_today_floor` L410, `test_boot_derives_the_day_floor_once_and_passes_it_to_both` L423.
  - `tests/unit/test_fix1_carried_position_rehydrate.py` (10): `test_a_carried_delivery_with_swept_cash_does_not_kill_the_boot` L195, `test_b_carried_delivery_with_high_cash_initialises_correctly` L219, `test_c_the_carry_stays_visible_as_exposure` L237, `test_d_rehydration_creates_no_artificial_capacity` L258, `test_e_boot_and_0915_sync_agree_exactly` L283, `test_f_no_carry_is_byte_identical_to_today` L325, `test_f2_no_carry_reports_zero_on_both_carry_fields` L353, `test_g_genuine_negative_capital_still_raises` L381, `test_h_case8_settlement_sweep_lands_on_the_0915_sync` L435, `test_h2_case8_survives_any_depth_of_sweep_on_both_paths` L505.
  - `tests/unit/test_invariant.py` (34): `test_valid_balances_no_pnl` L64, `test_valid_balances_with_realized_loss` L76, `test_valid_balances_realized_profit_ignored` L89, `test_valid_zero_balances` L106, `test_off_by_paise_passes` L122, `test_off_by_rupee_raises` L135, `test_negative_available_raises` L153, `test_negative_reserved_raises` L169, `test_negative_used_raises` L185, `test_negative_cash_floor_raises` L201, `test_negative_realized_pnl_allowed` L217, `test_negative_guard_within_tolerance_allowed` L230, `test_custom_tolerance_passes` L259, `test_custom_tolerance_raises` L272, `test_context_dict_has_all_12_fields` L290, `test_context_lhs_rhs_delta_correct` L314, `test_context_caller_fields_preserved` L330, `test_compute_lhs_sums_correctly` L353, `test_compute_rhs_profit_case` L361, `test_compute_rhs_loss_case` L368, `test_compute_rhs_zero_pnl` L375, `test_compute_tradable_balance_matches_compute_rhs` L382, `test_severity_is_critical` L397, `test_isa_state_error` L405, `test_isa_trading_system_error` L413, `test_pure_same_inputs_same_result` L425, `test_thread_safe_50_concurrent_calls` L457, `test_importable_from_capital_invariant` L507, `test_inv7_sub_paise_drift_does_not_raise` L518, `test_inv7_half_paise_drift_passes` L539, `test_inv7_rupee_breach_still_raises` L557, `test_inv7_negative_guard_ignores_sub_paise_negative` L583, `test_fix005_minus_0_014_raises_with_tolerance_0_01` L604, `test_fix005_minus_0_009_passes_with_tolerance_0_01` L634.
  - `tests/unit/test_drift_handler.py` (14): `test_noise_tier_no_log_no_kill` L111, `test_log_only_tier_critical_log_no_kill` L126, `test_soft_kill_tier_invokes_soft_kill` L142, `test_hard_kill_tier_invokes_hard_kill` L157, `test_consecutive_log_only_escalates_to_soft` L176, `test_consecutive_counter_resets_on_noise` L194, `test_consecutive_counter_resets_on_soft_tier` L212, `test_reconciler_sourced_event_logs_info_only` L234, `test_non_escalating_source_does_not_escalate_or_reset_counter` L253, `test_subscriber_exception_does_not_propagate` L282, `test_kill_switch_none_logs_escalation_impossible` L310, `test_drift_handler_config_validation` L325, `test_fund_manager_self_check_source_escalates` L364, `test_escalating_sources_frozenset_contents` L390.
  - `tests/unit/test_e2_capital_tightening.py` (10): `test_h1_sync_bucket_overflow_raises` L129, `test_h1_sync_bucket_overflow_publishes_drift_with_correct_source_module` L145, `test_h1_sync_bucket_overflow_fires_hard_kill` L175, `test_h3_fund_manager_required_margin_matches_free_function` L199, `test_h3_order_placer_writes_trade_margin_from_required_margin_not_hardcode` L224, `test_h4_second_initialize_logs_warning_and_noop` L248, `test_h4_second_initialize_preserves_ledger_row_count` L279, `test_h5_transaction_uses_begin_immediate` L306, `test_h5_eight_concurrent_writers_no_locked_errors` L320, `test_escalating_sources_includes_fund_manager_bucket_overflow` L383.
  - `tests/unit/test_fix130_strategy_governor.py` (9): `test_disabled_never_pauses` L90, `test_no_history_allows_trading` L100, `test_pause_fired_when_loss_exceeds_threshold` L110, `test_no_pause_when_loss_below_threshold` L128, `test_no_pause_after_cutoff_time` L145, `test_already_paused_returns_true` L161, `test_telegram_alert_sent_on_pause` L180, `test_pause_alert_dispatches_with_required_severity` L201, `test_pause_alert_states_both_restart_branches` L222.
  - `tests/unit/test_fix135_shadow_engine.py` (17): `test_records_and_returns_id` L55, `test_persists_to_db` L66, `test_disabled_returns_none` L82, `test_rejected_signal_recorded` L92, `test_long_sl_hit` L111, `test_long_tgt_hit` L127, `test_short_sl_hit` L141, `test_short_tgt_hit` L156, `test_no_hit_stays_open` L170, `test_unknown_token_ignored` L184, `test_disabled_ignores_ticks` L198, `test_close_all_eod` L207, `test_eod_with_price_map` L227, `test_already_closed_not_double_closed` L240, `test_disabled_returns_zero` L252, `test_returns_all_trades_for_date` L261, `test_empty_date_returns_empty` L276.
  - `tests/unit/test_fix130_sl_gap_buffer.py` (6): `test_long_buffer_applied_in_window` L113, `test_short_buffer_applied_in_window` L127, `test_no_buffer_after_gap_window` L139, `test_no_buffer_when_zero` L148, `test_at_window_boundaries` L157, `test_strategy_schema_has_field` L168.
  - `tests/unit/test_fix067_ms1_fresh_anchor.py` (7): `test_t1_d1_convention_calls_get_quote_with_a_list` L154, `test_t2_fresh_sl_and_tgt_reanchored_from_live_ltp` L167, `test_t3_sizing_and_reservation_use_fresh_anchor` L184, `test_t4_h7_portfolio_lock_section_unchanged_by_reanchor` L201, `test_t5_retest_entry_estimate_uses_live_ltp_via_list_convention` L217, `test_t6_parity_paper_style_provider_same_reanchor` L228, `test_pullback_strategy_skips_fresh_reanchor` L244.
  - `tests/unit/test_sr_v2_continue.py` (7): `test_confirm_reserves_and_places_market_with_structure_sl` L150, `test_short_confirm_reserves_and_places_market_with_structure_sl_above` L164, `test_short_bad_structure_when_entry_above_sl_releases_nothing` L182, `test_retest_timeout_keeps_reservation_and_marks_unknown` L203, `test_reject_after_reserve_releases_capital` L217, `test_reject_before_reserve_holds_no_capital` L226, `test_dormant_seam_helpers_are_noops` L236.
  - `tests/integration/test_q9_capital_invariant_wired.py` (6): `test_invariant_holds_at_every_stage_of_a_losing_round_trip` L230, `test_invariant_holds_through_a_winning_round_trip` L246, `test_rejected_signal_moves_no_capital` L264, `test_invariant_holds_with_concurrent_positions_across_strategies` L291, `test_reader_equals_independent_ground_truth` L372, `test_the_double_counted_costs_discrepancy_is_gone_and_stays_gone` L384.
  - `tests/integration/test_q9_consecutive_losses_wired.py` (13): `test_each_losing_close_advances_the_streak_by_exactly_one` L150, `test_the_loss_sizing_actually_stays_inside_both_daily_limits` L163, `test_a_winning_close_resets_the_streak_to_zero` L188, `test_a_loss_after_a_win_starts_a_fresh_streak_not_a_resumed_one` L204, `test_the_streak_is_scoped_to_today` L217, `test_at_the_threshold_the_next_signal_is_rejected_consecutive_losses` L249, `test_at_threshold_minus_one_the_gate_does_not_fire` L269, `test_after_a_win_breaks_the_streak_trading_resumes` L284, `test_the_streak_is_identical_after_a_restart` L312, `test_the_gate_still_fires_on_the_restored_streak` L326, `test_the_gate_has_no_paper_or_live_branch` L351, `test_the_streak_has_exactly_one_data_source` L374, `test_production_config_leaves_the_gate_reachable` L389.
  - `tests/integration/test_q9_daily_loss_limit_wired.py` (1): `test_daily_loss_limit_both_halves_positive_and_negative` L267.
  - `tests/integration/test_q9_live_seed_mc1_wired.py` (14): `test_the_stub_broker_is_not_an_adapter_and_holds_no_credentials` L174, `test_the_wired_fixture_never_builds_a_real_client` L183, `test_no_test_constructs_a_real_client_or_reads_live_credentials` L201, `test_the_guard_would_catch_the_real_doors_but_not_exception_imports` L223, `test_live_seed_lands_total_exactly_on_broker_net` L244, `test_without_the_subtraction_todays_pnl_is_counted_twice` L282, `test_with_no_realized_pnl_the_subtraction_is_a_noop` L301, `test_the_capital_picture_quantity_by_quantity` L316, `test_paper_and_live_seeds_each_land_correctly` L352, `test_both_modes_use_the_same_restore_function` L383, `test_the_carryover_equals_exactly_what_phase_2_re_applies` L446, `test_the_reset_pnl_row_cannot_reach_the_cancellation` L463, `test_the_rehydrate_reader_call_is_observational_only` L526, `test_both_sides_still_call_the_shared_helper` L592.
  - `tests/integration/test_q9_post_restart_capital_wired.py` (13): `test_open_position_and_realized_pnl_are_restored_quantity_by_quantity` L239, `test_the_reader_still_agrees_with_the_snapshot_after_restart` L288, `test_realized_pnl_is_identical_after_a_restart` L314, `test_the_limit_still_enforces_on_the_restored_value` L338, `test_a_same_day_kill_is_still_armed_after_a_restart` L397, `test_a_prior_day_kill_is_auto_cleared_by_the_restart` L432, `test_the_restored_kill_still_blocks_an_entry_at_the_last_mile` L463, `test_a_pending_reservation_is_released_not_restored_and_not_lost` L536, `test_two_boot_cycles_produce_identical_state` L582, `test_rehydrate_is_not_idempotent_within_one_instance` L601, `test_rehydrate_has_no_mode_branch` L635, `test_the_live_seed_still_subtracts_the_carryover` L650, `test_there_is_exactly_one_restore_call_site` L687.
  - `tests/integration/test_q9_sizing_floors_caps_wired.py` (21): `test_a_real_signal_reaches_the_sizer_and_concentration_binds` L264, `test_position_value_stays_within_the_concentration_cap` L329, `test_risk_arm_binds_only_when_the_stop_is_wide` L357, `test_capital_arm_binds_only_when_the_bucket_is_nearly_exhausted` L391, `test_the_tier_multiplier_actually_scales_the_quantity` L434, `test_concentration_arm_rejects_a_price_above_the_cap` L477, `test_zero_multiplier_places_nothing_and_leaks_no_capital` L519, `test_a_positive_multiplier_does_not_skip` L562, `test_a_negative_tier_multiplier_is_treated_as_zero` L579, `test_the_floor_engages_but_never_exceeds_the_binding_arm` L607, `test_the_floor_never_exceeds_a_cap_across_the_price_range` L645, `test_below_min_rejects_rather_than_placing_a_zero_quantity` L670, `test_invalid_sl_distance_rejects_before_any_division` L694, `test_qty_explosion_guard_rejects_an_absurd_risk_arm` L709, `test_lot_skew_rejects_when_rounding_wastes_too_much` L730, `test_position_value_cap_rejects_when_it_can_be_reached` L748, `test_a_multiplier_above_one_exceeds_every_clamp_arm` L804, `test_the_ceiling_itself_is_exactly_two_times_raw` L846, `test_perf_weight_is_never_wired_in_production` L874, `test_the_sizer_has_no_mode_branch` L924, `test_there_is_exactly_one_sizing_call_site_on_the_entry_path` L937.
  - `tests/crash_test/ct_day3_isolated_batch2.py` (5): `ct070` L101, `ct075` L132, `ct084` L179, `ct086` L224, `ct087` L269.
  - `tests/unit/test_phase3_delivery_caps_conditional_capital.py` (11): `test_allocation_cases` L93, `test_allocation_dormancy_flag_off_ignores_active_types` L100, `test_count_open_delivery_only_cnc_and_open_statuses` L112, `test_count_daily_delivery_only_today_cnc` L123, `test_open_delivery_cap_rejects_4th` L136, `test_daily_delivery_cap_rejects_6th` L149, `test_delivery_under_cap_approves` L163, `test_inertness_intraday_bucket_ignores_delivery_cap` L177, `test_inertness_count_open_delivery_zero_when_no_cnc` L192, `test_mis_regression_global_cap_unchanged` L203, `test_reject_path_zero_positional_no_borrow` L223.
  - `tests/unit/test_delivery_config_independence.py` (21): `test_t1_recorded_cnc_risk_legs_are_unchanged` L167, `test_t1_every_leg_equals_the_pre_change_arithmetic` L181, `test_t1_shipped_delivery_values_equal_todays_effective_values` L194, `test_t2_changing_an_mis_key_does_not_move_any_delivery_limit` L210, `test_t2_changing_a_delivery_key_does_not_move_any_intraday_limit` L221, `test_t2_delivery_keys_actually_bind_on_a_delivery_entry` L232, `test_t2_gate_daily_loss_is_per_book_both_directions` L284, `test_t2_gate_sector_cap_is_per_book` L300, `test_t3_t4_missing_or_null_delivery_key_rejects_naming_the_key` L338, `test_t3_t4_rejection_is_not_a_fallback` L357, `test_t3_sizer_refuses_rather_than_inheriting` L373, `test_t3_gate_refuses_rather_than_inheriting` L382, `test_t5_the_shipped_config_loads` L394, `test_t5_valid_variants_are_not_rejected` L408, `test_t5_the_rejection_path_is_reachable_only_by_removing_or_nulling` L447, `test_t6_intraday_result_is_identical_however_delivery_is_configured` L463, `test_t6_intraday_legs_equal_the_pre_change_arithmetic` L476, `test_t7_drift_comparator_reads_no_sizing_or_risk_percentage` L490, `test_t7_drift_operands_are_snapshot_fields_only` L514, `test_b5_no_surviving_claim_that_delivery_is_never_live` L536, `test_b5_position_value_cap_reports_what_it_enforced` L548.

  Evidence: the test files at the lines named (text only).

## 5. UNKNOWNs, and points for the AUDIT and the assembly (no classification)

### 5.1 UNKNOWN / NOT ESTABLISHED

- **P07-S048** | UNKNOWN / NOT ESTABLISHED | The production-effective value of every key of section 1, the deployed
  configuration tree and strategy files, the command-line `--mode` the production process ran with, and whether any
  production file differed from the committed text. Would settle it: the deployed configuration files and the boot
  logs' configuration lines (A02's and A17's records). Evidence: P07-S015.
- **P07-S049** | UNKNOWN / NOT ESTABLISHED | A06 WA-06, A09 side: whether any signal with a `triggered_at` later than
  its receipt, or close to the 600-second limit, reached the A09 steps; how old the trigger prices that `_derive_prices`
  used were in practice; on which signals the re-anchor actually ran (the `_reanchored` evidence field exists,
  L1081-1101, but no runtime record is examined). Evidence: P07-S017 to P07-S019.
- **P07-S050** | UNKNOWN / NOT ESTABLISHED | A07 EG-01, A09 side: whether any of the six pullback strategies traded
  on the trigger basis, under which commit and configuration (A07-SU-01), and whether `gate_state` rows ever existed for
  `EntryGate.start()` to rehydrate (EG-01, fixed wording). Evidence: P07-S023 to P07-S025.
- **P07-S051** | UNKNOWN / NOT ESTABLISHED | A07 SL-29 and SL-30, A09 side: whether the strategy-control and governor
  calls on the resume paths (L2062, L2088; L2411, L2427) ever ran (A07 SL-06; P06-S118), and the retest path's
  reachability (A08's and A18's). Evidence: P07-S021, P07-S022.
- **P07-S052** | UNKNOWN / NOT ESTABLISHED | The runtime figures that legacy documents give for A09 behaviour (for
  example the tier note's "111 of 483 trades", the governor's pauses and rejections that P06-S034 cites, the drift
  events of decision 11): none is verified here, and the production corpus they rest on is not in scope. Evidence:
  P07-S027; P06-S116.
- **P07-S053** | UNKNOWN / NOT ESTABLISHED | A07-21, A09 side: whether any signal's total fell on a rounding boundary
  that changed its tier and so its multiplier (A07 QS-11). Evidence: P07-S031.
- **P07-S054** | UNKNOWN / NOT ESTABLISHED | Completeness of the intent-source collection: the 233 documents of Table
  4.1 were found by name matches and only the primary sources of P07-S041 were read at the lines cited, so a document
  that states A09 intent in other words may be missing (the limit A07 XS-09 records for A07); the dates of the
  module-instruction files rest on the approved records, because the clone is shallow (one commit; P06-S118). Evidence:
  P07-S037, P07-S041, P07-S042.
- **P07-S055** | UNKNOWN / NOT ESTABLISHED | Completeness of the related-records check: records that concern A09 code
  without naming A09 in any field are not found by the scripted check (P07-S035); the parts' own flags (Table 3.3, first
  block) are the other source. Evidence: P07-S035.

### 5.2 Points for the AUDIT and the assembly (raised, not classified)

- **P07-S056** | INTERPRETATION | (corrected at check: one example and one count) Points that the assembly and the AUDIT may need, each with the statements that hold
  the facts: (1) twenty-five statements cited in the matrix are corrected at check (P07-S032; rows of Tables 3.1 and 3.2), and the STUDY carries their corrected text (for example P04-S124's R-05 case and P01-S103's
  shadow row; P03-S088's file count, also corrected at check, is cited in section 1, Table 1.1, not in the
  matrix); (2) six items are covered only by this part (WA-06, SL-29, SL-30, XS-08; the
  entries A05-48 and A07-21; P07-S033) and had no second-helper check when this part was
  drafted (the P07 check has since checked them against the code, correcting one clause of P07-S017 and two line
  references of P07-S026); (3) Table 3.3 has 63 rows: 16 candidate rows
  and 47 script rows holding 50 records, of which 38 have A09 in an owner cell and 12 name A09 elsewhere (A01 R16 among
  them; P07-S035), among them the two Audit Findings
  Register rows A03 R-02 and A07 QS-04 that no list held (P07-S035); where they go is not decided here, and none is
  treated as handed off; (4) the A03 H-10 item 3 method-name observation (P07-S036; no change to A03); (5) A03 H-49's
  index question, whether the shadow engine and `shadow_trades` are recorded under A09 or A18, stays an OPEN QUESTION
  (P06-S125); (6) A06-09 stays OPEN (D-44 P2) (P07-S029; P01-S110);
  (7) the schema defaults that differ from committed values (P07-S014) and the values passed nowhere (P07-S012) bear on
  A02 K-08, K-09 and L-42 without changing them; (8) the legacy capital invariant attributed to Rama
  (`docs/foundation_engineering_rules.md` L101) and the other legacy attributions of P07-S045 are intent sources only;
  Rama's answers in the Open Issues Register govern, and for the batch-6 history questions Rama's instruction recorded at
  A01-12 is not to infer history from code, current behaviour or conflicting documents; (9) A07-06 (Rama's
  capital-metrics note) has its groundwork in P06 section 5 and is for the AUDIT's discussion with Rama. Evidence: the
  statements named.

### 5.3 Part status

- **P07-S057** | FACT | Statements P07-S001 to P07-S057; sections 1 to 5 complete; nothing here is a project record or a decision. No legacy file was run, imported, tested or
  installed, no endpoint was contacted, and no file was written outside `P07/` except temporary scripts and their
  outputs under `/tmp`. Evidence: the progress log; the saved backups.

## 6. Statements added at check

The checker's omissions (O-01 to O-03), each added as a new statement numbered after the last.

- **P07-S058** | FACT | (added at check, O-01) (related records; context only) The scripted check of P07-S035 misses four A07 AUDIT rows that name A09 outside
  an owner field and are in neither list nor Table 3.3: in section 2.6 "By focused question (Q1 to Q26)" (L467), Q15
  (L487: "The exact decision handed to A09; what A07 does not decide", pointing to SX-30, RP-18 and RP-09) and Q18 (L490:
  "... the handoff to A09", pointing to SL-08 to SL-14 and SL-43 to SL-45); and the study-point rows A07-SP-162 (L288,
  repeated L3534: "the multiplier is A09's", pointing to QS-05, QS-01 and RP-18) and A07-SP-167 (L293, repeated L3539: "a
  placement constraint A09 or A10 owns", counted in RP-09). Table 3.3 already lists the comparable A01 question row R16.
  Every record they point to is covered (SX-30 in Table 3.3; RP-18, RP-09, QS-05, QS-01, SL-08, SL-09 and SL-12 in the
  owner rows; SL-13 a candidate). Their owners and statuses are unchanged; they are context only. Evidence: A07 AUDIT
  the lines named.
- **P07-S059** | FACT | (added at check, O-02) (configuration; adds to P07-S003, P07-S010 and P07-S012) The sizer's `calculate` parameter `entry_offset_pct`
  (FIX-066, default 0.0, `capital/position_sizer.py` L263) is passed by none of the three calls (seven positional
  arguments and `perf_weight` by keyword: `signals/signal_processor.py` L1112-1121, L2108-2117, L2455-2459), so the
  FIX-066 margin buffer is 0.0 in the `main.py` build (P02-S134, P02-S149). The strategy field of the same name reaches
  only `_derive_prices` (L1780), which applies the offset to the entry price itself (P02-S054). The lists of values
  passed nowhere (P07-S012) and of method defaults in effect (Table 1.8, which lists `compute_weights`) do not name
  it.
- **P07-S060** | FACT | (added at check, O-03) (configuration; adds to P07-S004) Table 1.2's `quote_fn` row lists the re-anchor's reads (L1082, L1085) only;
  `_retest_entry_estimate` (L2642) also uses it (L2645, L2650) for the retest path's entry estimate (P07-S021, L2443).
  Evidence: `signals/signal_processor.py` L2642-2650.

Added in the independent check (Claude, 01-Dec-2026): facts that the part's check noted on confirmed statements and that
no evidence statement held, each added as a new statement numbered after the last, marked "(added at check)" and naming
the statement it adds to.

- **P07-S061** | FACT | (added at check) (configuration; adds to P07-S019) Of the ten strategies without pullback wait,
  `pb01_breakout_retest` is disabled (`enabled: false`, `config/strategies/pb01_breakout_retest.yaml` L30), so strategy
  control refuses it before the re-anchor; nine enabled strategies can reach it. Evidence: the lines named.
