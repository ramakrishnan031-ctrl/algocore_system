# A09 evidence: the position sizer (part P02)

**Status:** DRAFT — evidence for the A09 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 01-Dec-2026; reviewed with the STUDY by ChatGPT, step-5 review passed on 2026-12-01 (Document 04, section 4, step 5); not approved by Rama
**Date:** 2026-12-01
**Revision history:** First version, 2026-12-01: assembled from part P02 of the A09 fieldwork (D-44, working method). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs. 178 statements are carried as written; 10 are carried with the check's correction applied, each marked "(corrected at check)" (P02-S009, S015, S031, S067, S089, S115, S120, S144, S150, S161); the check's 7 omissions are added as P02-S189 to P02-S195, each marked "(added at check)" with the check's omission number (section 9.4); no statement was dropped (the check found none NOT SUPPORTED). The draft's header bullets are carried as section 0 without its working-status bullet; the words "for the lead" are removed from the heading of section 9.2 and from two OPEN QUESTIONs (P02-S181, P02-S183), wording only. Assembled by a read-only assembly helper on Rama's decision of 01-Dec-2026; to be checked by a second helper and then independently by Claude. Checked by a second helper (A09_ASSEMBLY_CHECK, not kept, D-17) and corrected by Claude in the independent check, 01-Dec-2026 18:42 (IST): two facts that the part's check noted on confirmed statements, found in no evidence statement, are added as P02-S196 and P02-S197, each marked "(added at check)" (section 9.4); the section 9.4 preface no longer names the check file. The file holds 197 statements.
**Purpose and scope:** Part P02 of the A09 STUDY fieldwork: `capital/position_sizer.py` in full (`SizingResult`, the constructor, `calculate` and `_calculate` route by route: lot size, input validation, stop direction, the bucket and capital snapshot, the per-book limits, leverage and the unwired live-margin branch, the risk, capital and concentration quantities, the binding rung, sizing mode ON and OFF, lot rounding and the guards, the success return and the breakdown); the failure codes and exceptions and their reachability at the committed files; the sizer's reads from the fund manager (reads only; the fund manager is parts P04 and P05); the construction in `main.py` (A01's file, interface only); the three call sites in A06's `signals/signal_processor.py` (the call contract only; A06 keeps the orchestration, D-44 P1); the configuration keys read, with code defaults; the A09 side of the inherited items; the UNKNOWNs; and the points the AUDIT may examine. It classifies nothing and contains no design for the new system.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; Source Inventory, SRC-10), read on 01-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Worked numbers are arithmetic outside the legacy code: INTERPRETATION, never runtime evidence. Project records: the algocore_system repository, branch `main`, commit `a4a2c12`, read only (the Decision Register, D-44; the Master System Investigation Index, entry A09; the approved A01 to A08 records, cited by ID).
**Related documents:** the A09 STUDY (`A09_STUDY_2026-12-01.md`); the Decision Register, D-21, D-25 and D-44; the Master System Investigation Index, entry A09; the Topic Completion Register, entry A09; Documents 04, 07 and 08; the approved A01 to A08 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A09 evidence files (listed in the STUDY, section 17.2).

## 0. Conventions (from the part's header)

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local
  read-only clone). The clone is shallow (one commit), so `git blame` gives no history: dates below come from the
  code's own comments or from earlier topics' records, and are marked as such.
- **Governing:** Decision Register D-44 (P1, P5 and the working method); Master System Investigation Index, entry A09;
  the approved A01 to A08 RECONCILED TOPIC RECORDS and their AUDITs for the inherited items; Document 08 (method);
  the P02 brief.
- **Scope (P02):** `capital/position_sizer.py` in full; the sizer's reads from the fund manager (reads only; the fund
  manager itself is parts P04 and P05); the `main.py` construction (A01's file, interface only); the three call
  sites in `signals/signal_processor.py` (A06's file, contract only); the configuration keys the sizer reads; the
  inherited items named in the brief (facts only, no reclassification).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  Line references are to the baseline. "Committed value" = the value in the committed configuration file;
  "code-effective value" = the value the code uses under the `main.py` wiring at the committed files;
  "production-effective value" = the value in the running production system, which is UNKNOWN / NOT ESTABLISHED
  throughout this part (no production configuration, log or database was examined).
- **Method notes:** read with Read, grep, sed and `git grep` only; no legacy file was run, imported, tested or
  installed; no endpoint was contacted. Worked numbers marked "arithmetic" were computed by hand or with plain Python
  numbers outside the legacy code; they illustrate the code's formulas and are labelled INTERPRETATION.
- **No classification:** this part records facts and points for the AUDIT; it does not classify findings, decide
  ownership, change earlier topics' items or propose any design.

## 1. SizingResult and the constructor

### 1.1 Module, imports and constants

**P02-S001** — FACT. `capital/position_sizer.py` has 822 lines at the baseline. Its module docstring states the
purpose "Pure calculation of position size (qty) for a signal ... No state mutations, no side effects, no broker
calls (PS1, PS13)", lists the locked design decisions PS1 to PS13, and lists five things the module "does NOT do",
among them "Does not reserve capital (caller calls fund_manager.reserve() after success)" and "Does not introduce
randomness or I/O". Evidence: `capital/position_sizer.py` L1 to L33.

**P02-S002** — FACT. Imports: `math`; `dataclass` and `field` from `dataclasses`; `TYPE_CHECKING` and `Optional`;
`handle` from `core.effect_telemetry` (as `_effect_handle`); `FundManager` only under `TYPE_CHECKING`. `field` is
imported but not used (its only other occurrence is the word "field" in a comment). Evidence:
`capital/position_sizer.py` L34 to L43, L715 (text search for `field`).

**P02-S003** — FACT. Module constants: `_VALID_INTENTS` = {INTRADAY, COVER_ORDER, BRACKET_ORDER, DELIVERY};
`_INTRADAY_INTENTS` = {INTRADAY, COVER_ORDER, BRACKET_ORDER}; `_VALID_TIERS` = {HIGH, MEDIUM, LOW}; `_VALID_SIDES` =
{BUY, SELL}; `_DEFAULT_TIER_MULTIPLIERS` = HIGH 1.0, MEDIUM 0.7, LOW 0.5. Evidence: `capital/position_sizer.py` L49
to L62.

### 1.2 SizingResult

**P02-S004** — FACT. `SizingResult` is a `@dataclass(frozen=True)` with eight fields, in this order and without
defaults: `success: bool`, `qty: int`, `margin_required: float`, `risk_amount: float`, `bucket: str`,
`constraint: str`, `reason: str`, `breakdown: dict`. Evidence: `capital/position_sizer.py` L69 to L101.

**P02-S005** — FACT. The docstring defines the fields: `success` "True if a valid qty was computed"; `qty` "Final
quantity to trade (0 on failure)"; `margin_required` "Capital to reserve = qty * (entry_price / leverage)";
`risk_amount` "Actual rupees at risk = qty * sl_distance"; `bucket` "intraday" | "positional" (PS7); `constraint`
"What bound the qty", with five listed values: RISK, CAPITAL, CONCENTRATION (where "effective" means the DELIVERY key
for a positional entry and the global key for an intraday one, "never mixed"), BELOW_MIN and ZERO_MULTIPLIER
("M-C6: tier_mult × perf_weight <= 0 ... skip (NOT floored to 1 lot)"); `reason` "Human-readable explanation
(non-empty always)"; `breakdown` "Dict with all candidate qtys + tier multiplier for audit". Evidence:
`capital/position_sizer.py` L71 to L93.

**P02-S006** — FACT. Every failure return sets `success=False`, `qty=0`, `margin_required=0.0`, `risk_amount=0.0`
and the bucket already computed; the single success return sets `qty=final_qty`,
`margin_required = final_qty * margin_per_share` and `risk_amount = final_qty * sl_distance`. Evidence: failure
returns `capital/position_sizer.py` L441 to L454, L474 to L487, L530 to L539, L592 to L601, L669 to L684, L696 to
L705, L738 to L752, L770 to L779; success L781 to L782 and L800 to L809.

**P02-S007** — FACT. `margin_per_share = effective_entry_price / leverage`, with
`effective_entry_price = entry_price * (1.0 + entry_offset_pct)`, so the code's `margin_required` is
`qty * entry_price * (1 + entry_offset_pct) / leverage`, while the docstring states `qty * (entry_price / leverage)`.
INTERPRETATION: the two agree whenever `entry_offset_pct` is 0.0, which it is on every non-test call (section 6).
Evidence: `capital/position_sizer.py` L77, L492 to L493, L781.

**P02-S008** — FACT. The code assigns eleven distinct `constraint` values: `INVALID_SL_DISTANCE` (L447),
`QTY_EXPLOSION_GUARD` (L480 and L675), `CAPITAL` (L505), `RISK` (L507), `CONCENTRATION` (L512), `ZERO_MULTIPLIER`
(L598), `MULTIPLIER` (L615), `FLAT` (L628), `REJECTED_LOT_SKEW` (L702), `POSITION_VALUE_CAP` (L744) and `BELOW_MIN`
(L776). The docstring describes five of them (P02-S005); `INVALID_SL_DISTANCE`, `QTY_EXPLOSION_GUARD`, `MULTIPLIER`,
`FLAT`, `REJECTED_LOT_SKEW` and `POSITION_VALUE_CAP` are not described there. Evidence: `capital/position_sizer.py`
L80 to L90 and the lines cited.

**P02-S009** — FACT. (corrected at check) A successful result can carry only `CAPITAL`, `RISK`, `CONCENTRATION`,
`MULTIPLIER` or `FLAT`; a failed result carries `INVALID_SL_DISTANCE`, `QTY_EXPLOSION_GUARD`, `CAPITAL`, `RISK` or
`CONCENTRATION` (the early exit when `raw_qty <= 0`), `ZERO_MULTIPLIER`, `REJECTED_LOT_SKEW`, `POSITION_VALUE_CAP` or
`BELOW_MIN` (the four post-multiplier failure returns hard-code their constraint, L675, L702, L744, L776, so
`MULTIPLIER` and `FLAT` occur only on success). `CAPITAL`, `RISK` and `CONCENTRATION` therefore occur both on success
and on failure: the `constraint` value alone does not tell them apart; `success` does, and so do `qty` (0 on
failure, at least 1 on success, L533 and L802) and the reason text (the zero exit's "qty=0: {constraint} exhausted
...", L525 to L529, against the success text, L788 to L798). The callers test `success`
(`signals/signal_processor.py` L1127, L2123, L2464). Evidence: `capital/position_sizer.py` L503 to L539, L613 to
L615, L627 to L628, L788 to L809 and the failure returns of P02-S006.

**P02-S010** — FACT. `breakdown` by return: `{}` on `INVALID_SL_DISTANCE` (L453); only `{"qty_by_risk": ...}` on the
input `QTY_EXPLOSION_GUARD` (L486); the five-key dict built at L515 to L521 on the `raw_qty <= 0` exit (L538); that
dict plus the mode keys on every later return (L566 to L574, L614 to L620, L629 to L636); and, on success only,
`binding_constraint` and `actual_position_value_rs` (L784 to L785). The key list per route is in section 2.10.
INTERPRETATION: `frozen=True` prevents re-binding the eight attributes but does not make the `breakdown` dict
immutable (standard dataclass behaviour). Evidence: `capital/position_sizer.py` lines cited.

**P02-S011** — FACT. Every return carries a non-empty f-string `reason`, as the docstring states. Evidence:
`capital/position_sizer.py` L91; L448 to L452, L481 to L485, L525 to L529, L575 to L580, L676 to L682, L691 to L695,
L745 to L750, L756 to L769, L788 to L798.

### 1.3 The class, the constructor and `_require_delivery`

**P02-S012** — FACT. The class docstring states "Read-only access to FundManager (get_snapshot only). No writes." and
"Thread-safe: stateless beyond constructor arguments (PS13)", and gives a usage example in which the three policy
limits are passed explicitly ("NI-5: all three are REQUIRED — no defaults") and the three delivery keys are
"Required to size a DELIVERY (positional) entry". Evidence: `capital/position_sizer.py` L108 to L133.

**P02-S013** — FACT. `PositionSizer.__init__` takes `fund_manager`, `leverage_map`, `risk_per_trade_pct`,
`max_concentration_pct` and `max_position_value_pct` with no default, and, with defaults, `min_qty_threshold=1`,
`tier_multipliers=None`, `logger=None`, `instrument_cache=None`, `lot_skew_rejection_threshold=0.25`,
`min_tick_size=0.05`, `max_single_order_qty=10000`, `broker_adapter=None`, `enabled=True`, `flat_value_rs=None`,
`delivery_risk_per_trade_pct=None`, `delivery_max_concentration_pct=None` and
`delivery_max_position_value_pct=None`. Evidence: `capital/position_sizer.py` L135 to L181.

**P02-S014** — FACT. The constructor's comments give the reasons: the three policy limits carry "NO DEFAULT (NI-5,
22-Aug-2026)" because "A silent default here sizes REAL MONEY on a number nobody chose" ("Do not restore a default
to make a call site shorter. Pass the value."); `max_position_value_pct` was moved above the defaulted parameters
(FIX-144 / BUILD 1), described as safe "because EVERY construction site in the tree passes by keyword (20 of 20,
AST-measured at this SHA)"; the defaulted parameters are "LEGITIMATE PROGRAMMING DEFAULTS": "None of these can
ENLARGE a position. They are floors, tick/skew guards, sanity caps and optional collaborators: a wrong value rejects
or shrinks, it never sizes bigger than the three policy limits above allow." Evidence: `capital/position_sizer.py`
L139 to L168.

**P02-S015** — HISTORICAL. (corrected at check) The "20 of 20" count is a measurement at the SHA of its comment and
was not re-made here. FACT (text search at the baseline, not checked by syntax tree): outside test files the only
construction in code is `main.py` L2840 (all arguments by keyword, section 5). The other non-test matches for
`PositionSizer(` are five lines of text, not code: the docstring lines `capital/position_sizer.py` L12 and L116, and
three documentation lines, `docs/audit/integrity_audit_2026.md` L953,
`docs/web_claude/01_module_instructions/module_16_position_sizer.txt` L33 and
`docs/web_claude/01_module_instructions/module_34_main.txt` L116; a search restricted to `*.py` gives only L12, L116
and `main.py` L2840. 33 lines in test files contain `PositionSizer(` (test files are not examined further in this
part). Evidence: `git grep` for `PositionSizer\(` with the mandatory exclusions.

**P02-S016** — FACT. The constructor stores every argument on the instance; it copies `leverage_map` with
`dict(leverage_map)` and the tier map with `dict(tier_multipliers or _DEFAULT_TIER_MULTIPLIERS)`; it resolves three
effect-telemetry handles, `position_sizer`, `sizer.risk_bind` and `sizer.live_margin`. Evidence:
`capital/position_sizer.py` L182 to L209 (copies L183 and L187; handles L203 to L205).

**P02-S017** — FACT. The constructor's only validation: when `enabled` is false and `flat_value_rs` is `None` or
`<= 0`, it raises `ValueError` ("PositionSizer: enabled=False (flat sizing) requires flat_value_rs > 0, got ...").
No other argument is range- or type-checked in the constructor (the percentages, the leverage values, the tier
multipliers, `min_qty_threshold`, `lot_skew_rejection_threshold`, `min_tick_size`, `max_single_order_qty`, the
delivery values when given). Evidence: `capital/position_sizer.py` L182 to L214. (Validation at configuration load:
section 7.)

**P02-S018** — INTERPRETATION. Because the tier map is built with `or`, an empty `tier_multipliers` dict yields the
default multipliers (L187); a map that lacks a tier gives that tier 1.0 through `.get(score_tier, 1.0)` (L520,
L542); a `leverage_map` that lacks an intent gives that intent 1.0 (L388, L409). In the `main.py` build both maps
carry all their keys (section 5), so these defaults are not reached there. Evidence: `capital/position_sizer.py`
lines cited.

**P02-S019** — FACT. `_require_delivery(value, key)` returns `value` when it is not `None`. When it is `None`, it
logs at CRITICAL the event "position_sizer.delivery_limit_missing" with extra fields `key`
("position_sizing.<key>") and `detail` (only when a logger is set), then raises `ValueError`: "PositionSizer:
position_sizing.<key> is not configured; a delivery (positional) entry cannot be sized. This value does NOT fall
back to the intraday (global) setting." Its docstring quotes "Rama's standard, verbatim: 'No Silent Fallbacks:
missing params cause immediate rejection with logged reason.'" Evidence: `capital/position_sizer.py` L216 to L243.

**P02-S020** — FACT. `_require_delivery` is called only when the bucket is "positional", once for each of the three
delivery values; an intraday entry uses the three global values directly. The constructor comment states that
`None` is accepted so that intraday-only callers ("every direct construction in the test suite") need not supply
delivery values, and that in production the class is built "at exactly one site (main.py) from config that now
REQUIRES all three keys, so None is unreachable there". Evidence: `capital/position_sizer.py` L169 to L177, L374 to
L384.

**P02-S021** — HISTORICAL. The comment at L361 to L373 ("22-Aug-2026, fix item 1") states that the earlier
expression let an unset delivery key "SILENTLY INHERIT" the intraday value, that the comment then justifying it
wrongly called the delivery path dormant, and that "this branch sized three real CNC entries on the INTRADAY risk
budget". Whether and when such entries were sized is UNKNOWN / NOT ESTABLISHED (no runtime evidence examined).
Evidence: `capital/position_sizer.py` L361 to L373.

### 1.4 `calculate`, `_calculate`'s contract, `_warn`, logging and telemetry

**P02-S022** — FACT. `calculate(self, *args, **kwargs)` passes its arguments unchanged to `_calculate`, increments
`_fx_verdict` once after `_calculate` returns, and returns the result; an exception raised inside `_calculate`
propagates without the increment ("A raise is not a verdict and is deliberately not counted"). Evidence:
`capital/position_sizer.py` L245 to L252.

**P02-S023** — FACT. The `calculate` docstring says "`_calculate` has eight return sites, all funnel here"; the code
has nine `return SizingResult(` statements in `_calculate` (L441, L474, L530, L592, L669, L696, L738, L770, L800).
INTERPRETATION: the count in the docstring is stale; which return was added after it is not established here
(shallow clone). No behavioural effect: every return passes through `calculate`. Evidence:
`capital/position_sizer.py` L246 to L249 and the lines cited.

**P02-S024** — FACT. `_calculate(self, symbol, side, entry_price, sl_price, intent, score_tier="MEDIUM",
lot_size=1, entry_offset_pct=0.0, perf_weight=1.0)`. Its docstring formula covers the risk, capital and
concentration quantities, their minimum, the tier multiplier and the lot rounding; it does not show `perf_weight`,
the clamp of the tiered quantity to between 1 and twice the raw quantity, the OFF (flat) mode, or any of the guards.
Evidence: `capital/position_sizer.py` L254 to L285.

**P02-S025** — FACT. `_calculate`'s docstring lists `ValueError` for "invalid entry_price, sl_price==entry_price,
bad intent/tier/lot_size/side" and says the result is "always returned, never raises for sizing failures". The code
raises no `ValueError` for `sl_price == entry_price`: the zero distance is caught by the tick guard and returned as
a failed result with constraint `INVALID_SL_DISTANCE` (section 3). The code also raises `ValueError` from
`_require_delivery` (a missing delivery value), which the docstring does not list. Evidence:
`capital/position_sizer.py` L291, L300 to L305, L429 to L454, L238 to L242.

**P02-S026** — FACT. `_warn(msg, extra)` logs at WARNING with `extra` when a logger is set; it is called only at the
two PS10 sites. Its comment (NI-1, 22-Aug-2026) states that an `extra` key equal to a reserved LogRecord attribute
(for example "msg") makes `logging` raise `KeyError`, that "Both PS10 sites above passed 'msg'" before the fix, and
names the pinning test `test_position_sizer.py::test_no_extra_dict_uses_a_reserved_logrecord_key` (present at
`tests/unit/test_position_sizer.py` L565; not run). Evidence: `capital/position_sizer.py` L813 to L822, L343 to
L353.

**P02-S027** — FACT. The logger `main.py` passes is `get_logger("position_sizer")`, which returns a standard-library
`logging.Logger` (`core/logger.py` L266 to L274). The 29 extra-field names the sizer logs (bucket, capital, detail,
effective_mult, entry, entry_price, error, fallback_leverage, final_qty, intent, key, live_leverage, margin_pct,
max_position_value, max_position_value_pct, max_single_order_qty, min_tick_size, perf_weight, position_value,
qty_by_risk, raw_qty, side, sl, sl_distance, sl_price, static_leverage, symbol, tier_mult, tiered_qty) include none of
the standard LogRecord attribute names; "msg" occurs only in comments (L228, L815, L818). Evidence: `main.py` L2851;
`capital/position_sizer.py` L231 to L237, L343 to L353, L402 to L423, L431 to L440, L463 to L473, L582 to L591, L658
to L668, L725 to L737.

**P02-S028** — FACT. Telemetry: `handle(name)` returns one process-wide counter per name and marks it constructed
(`core/effect_telemetry.py` L102 to L114); `EffectCounter.inc()` is `self.n += 1` with no lock (L84 to L87). The
sizer increments `_fx_verdict` on every returned verdict (`capital/position_sizer.py` L251), `_fx_risk_bind` when
the binding rung is classified `RISK` (L510), and `_fx_live_margin` after a live-margin read returns (L396).

**P02-S029** — FACT. The registry `config/expected_managers.yaml` declares the three units: `position_sizer`
"expected-active", acted meaning "a sizing verdict produced (incl. rejections)" (L45 to L50); `sizer.risk_bind`
"expected-dormant", reason "IA-P3-04 — cannot bind for any legal config (ratio >=2 structurally); acted>0 = the
algebra changed" (L226 to L232); `sizer.live_margin` "expected-dormant", reason "IA-P3-02 / FIX-072 —
broker_adapter never passed by main.py; unreachable until wired" (L233 to L239). HISTORICAL: the registry is
"Frozen 01-Aug-2026 against deployed code 297b587" (L4) and its line references (for example "main.py:2428",
"capital/position_sizer.py:176") are to that code, not to the baseline (A04 CS-07 records the same for
`sizer.live_margin`). The `sizer.risk_bind` claim is taken up in section 9.

## 2. Formula walk-through, route by route (`_calculate`, in execution order)

### 2.1 Lot size from the instrument cache (IC7)

**P02-S030** — FACT. The first step of `_calculate`: when `lot_size == 1` and an instrument cache is set,
`lot_size = self._instrument_cache.lot_size(symbol)`; any exception is swallowed (`except Exception: pass`, comment
"InstrumentNotFoundError or missing cache -> keep default") and the passed value 1 is kept, with no log line. A value
other than 1 is used as passed ("Explicit non-1 values from caller take precedence"). Evidence:
`capital/position_sizer.py` L307 to L313.

**P02-S031** — FACT. (corrected at check) The cache's `lot_size(symbol)` returns `self.get_by_symbol(symbol).lot_size`
(`core/instrument_cache.py` L276), and `get_by_symbol` raises `InstrumentNotFoundError` on a miss (L230 to L235). The
cache loader does not reject a single row: a row with a lot size below 1 raises `ConfigSchemaError` inside the row
loop (L164 to L170, loop L140 to L178; the per-row `try` at L141 to L156 wraps only the parsing), so the whole load
fails; in `main.py` a failed load leaves `instrument_cache` as `None` (P02-S128), and the sizer then keeps the passed
lot size. INTERPRETATION: a lot size taken from a loaded cache is therefore an integer (L146) of at least 1. Evidence:
`core/instrument_cache.py` L140 to L178, L230 to L235, L269 to L276 (A05's file, interface only).

**P02-S032** — INTERPRETATION. The sizer cannot tell an explicit 1 from the default 1, so a caller that passes 1
deliberately receives the cache's value. FACT: every committed strategy file sets `lot_size: 1` (16 files under
`config/strategies/`), and the strategy schema defaults `lot_size` to 1 and requires at least 1
(`strategies/schema.py` L126, L279 to L284). So on all three call sites (section 6) the cache's value replaces the
strategy's 1 whenever the cache holds the symbol. The cache's runtime values for the traded symbols are UNKNOWN /
NOT ESTABLISHED (A05's data; no production file examined). Evidence: `git grep` for `lot_size:` in
`config/strategies/*.yaml`; `capital/position_sizer.py` L309.

**P02-S033** — FACT. The cache step runs before input validation (L309 to L313 precede L315 to L339), so it also
runs for a call that then raises `ValueError`. INTERPRETATION: no effect beyond an unneeded lookup. Evidence:
`capital/position_sizer.py` L307 to L339.

### 2.2 Input validation (PS8): order of the checks

**P02-S034** — FACT. After the cache step, `_calculate` checks, in this order: `side` in {BUY, SELL};
`entry_price > 0`; `sl_price > 0`; `intent` in `_VALID_INTENTS`; `score_tier` in `_VALID_TIERS`; `lot_size > 0`.
Each failed check raises `ValueError` (messages in section 3.1). Evidence: `capital/position_sizer.py` L315 to L339.

**P02-S035** — INTERPRETATION. The checks are plain comparisons: a NaN price passes them (`nan <= 0` is false), and
so does an infinite price; `perf_weight` and `entry_offset_pct` are not checked at all. The effects of such inputs
are in section 3.3. Evidence: `capital/position_sizer.py` L320 to L327; arithmetic (Python float comparison).

### 2.3 Stop-loss direction sanity (PS10)

**P02-S036** — FACT. A BUY with `sl_price > entry_price`, or a SELL with `sl_price < entry_price`, produces
`_warn("position_sizer.sl_direction_warning", {side, entry, sl, detail})`, and the calculation continues, as PS10
states ("log WARNING only, calculation proceeds regardless"). Evidence: `capital/position_sizer.py` L21, L341 to
L353.

**P02-S037** — INTERPRETATION. Because `sl_distance = abs(entry_price - sl_price)` (L424), a stop on the wrong side is
sized exactly as a stop on the correct side at the same distance; the WARNING is the only trace in the sizer. A stop
equal to the entry is not warned (the comparisons are strict) and fails at the tick guard (section 3.2). Evidence:
`capital/position_sizer.py` L342, L348, L424, L429.

### 2.4 Bucket and capital snapshot (PS7)

**P02-S038** — FACT. `bucket = "intraday"` when the intent is INTRADAY, COVER_ORDER or BRACKET_ORDER, otherwise
"positional" (that is, DELIVERY); `snap = self._fm.get_snapshot()`; `total_capital = snap.total`;
`avail = snap.intraday_avail` for the intraday bucket and `snap.positional_avail` for the positional one. Evidence:
`capital/position_sizer.py` L52 to L54, L355 to L359.

**P02-S039** — FACT. `total_capital` (the whole account, not the bucket) is the base of the risk budget (L456), the
concentration quantity (L498 to L500) and the position-value cap (L722); only the capital quantity uses the bucket's
availability (L494 to L496). (What the snapshot fields hold: section 4.) Evidence: `capital/position_sizer.py` lines
cited.

### 2.5 Per-book limits (fix item 1)

**P02-S040** — FACT. For the positional bucket, `eff_risk_pct`, `eff_conc_pct` and `eff_max_position_value_pct` come
from `_require_delivery(...)` on the three delivery values; for the intraday bucket they are the three global
values. The two sets are never combined. Evidence: `capital/position_sizer.py` L374 to L384.

**P02-S041** — FACT. COVER_ORDER and BRACKET_ORDER entries use the intraday bucket's availability and the global
limits, like INTRADAY. Evidence: `capital/position_sizer.py` L52 to L54, L356, L381 to L384.

### 2.6 Leverage: the static map and the optional live-margin branch (FIX-072)

**P02-S042** — FACT. `leverage = self._leverage_map.get(intent, 1.0)` ("static fallback"). Then, only when
`self._broker_adapter is not None`: `margin_pct = self._broker_adapter.get_live_margin_pct(symbol, intent)`;
`self._fx_live_margin.inc()`; `live_leverage = 1.0 / margin_pct if margin_pct > 0 else 1.0`;
`leverage = live_leverage`; an INFO log "position_sizer.live_margin_used" with `margin_pct`, `live_leverage` and
`static_leverage`. Any exception in that block gives a WARNING "position_sizer.live_margin_fallback" with `error`
and `fallback_leverage`, and the static value remains. Comments: "FIX-072: Try live margin from broker API first,
fallback to static on error"; "API failed or paper mode: fallback to static leverage". Evidence:
`capital/position_sizer.py` L386 to L423.

**P02-S043** — INTERPRETATION. A returned margin of 0, a negative one or NaN (`nan > 0` is false) gives a leverage
of 1.0, not the static map's value, and no fallback log (L399). A04 RD-10 records that the adapter can return, and
cache for 300 s, a margin of 0.0 when the broker's `total` is missing or zero. Evidence: `capital/position_sizer.py`
L399 to L400; A04 AUDIT, RD-10.

**P02-S044** — INTERPRETATION. A small positive `margin_pct` gives a large leverage, and the live leverage is not
compared with `capital.leverage_safety` or any other bound; those bounds are applied only to the configured map, at
configuration load (section 7). Evidence: `capital/position_sizer.py` L399 to L400; `core/config_loader.py` L389 to
L409.

**P02-S045** — INTERPRETATION. `_fx_live_margin.inc()` runs as soon as the read returns, before the conversion, so a
non-numeric return (for example `None`) would be counted and then raise at `margin_pct > 0`, ending in the fallback
path that the comment says is "deliberately NOT counted". The except path also does not restore the static value:
an exception after L400 (only the INFO log call lies there) would keep the live leverage while the WARNING reports
it as `fallback_leverage`. Both cases need a wired adapter (P02-S046). Evidence: `capital/position_sizer.py` L391 to
L423.

**P02-S046** — FACT. `main.py` constructs the sizer without `broker_adapter`, so in the `main.py` build the live
branch never runs and the static map decides every leverage (as A04 CS-07 and RD-10 record from the broker side).
Evidence: `main.py` L2840 to L2863; `capital/position_sizer.py` L166, L194, L389.

**P02-S047** — FACT. In the `main.py` build the static map is built from `capital.leverage_map` (`main.py` L2678 to
L2683); committed values INTRADAY 5.0, COVER_ORDER 6.0, DELIVERY 1.0, BRACKET_ORDER 5.0 (`config/system_config.yaml`
L208 to L211). INTERPRETATION: since a strategy's intent can only be INTRADAY or DELIVERY (section 6), only 5.0 and
1.0 are used by the sizer at the committed files.

### 2.7 Stop distance, tick guard and the risk quantity

**P02-S048** — FACT. `sl_distance = abs(entry_price - sl_price)`, in rupees per share, not rounded. Evidence:
`capital/position_sizer.py` L424.

**P02-S049** — FACT. Tick guard (FIX-041 Guard 1): when `sl_distance < self._min_tick_size` the call logs at CRITICAL
and returns a failed result with constraint `INVALID_SL_DISTANCE` (details in section 3.2). Comment: "Prevents
ZeroDivisionError and micro-fraction qty explosion. MED #8 enhanced: was sl_distance == 0.0, now sl_distance <
min_tick_size." Evidence: `capital/position_sizer.py` L426 to L454.

**P02-S050** — FACT. Risk budget and risk quantity: `risk_rs = total_capital * eff_risk_pct` (rupees);
`qty_by_risk = int(math.floor(risk_rs / sl_distance))` (whole shares, rounded down). Evidence:
`capital/position_sizer.py` L456 to L457.

**P02-S051** — FACT. Input quantity guard (FIX-041 Guard 2): when `qty_by_risk > self._max_single_order_qty` the call
logs at CRITICAL and returns `QTY_EXPLOSION_GUARD` (section 3.2). The test is on `qty_by_risk` alone, before the
minimum of the three quantities is taken. Evidence: `capital/position_sizer.py` L459 to L487.

### 2.8 Capital and concentration quantities (FIX-066)

**P02-S052** — FACT. `effective_entry_price = entry_price * (1.0 + entry_offset_pct)`;
`margin_per_share = effective_entry_price / leverage`;
`qty_by_capital = int(math.floor(avail / margin_per_share)) if margin_per_share > 0 else 0`. Comment (FIX-066):
"order_placer places at entry_price * (1 + entry_offset_pct), so broker charges margin on that higher price. Reserve
must cover the actual margin." Evidence: `capital/position_sizer.py` L489 to L496.

**P02-S053** — FACT. `qty_by_concentration = int(math.floor((total_capital * eff_conc_pct) / entry_price))`; it uses
`entry_price`, not the effective entry price. Evidence: `capital/position_sizer.py` L498 to L500.

**P02-S054** — FACT. `entry_offset_pct` occurs in no file under `orders/`; the strategy's entry offset is applied in
`_derive_prices` to the entry price itself (LIMIT LONG: trigger × (1 − offset); SHORT: trigger × (1 + offset)),
before the sizer is called. INTERPRETATION: the FIX-066 premise ("order_placer places at entry_price * (1 +
entry_offset_pct)") describes a placement step that no non-test code at the baseline performs, and no call site
passes the parameter (section 6), so `effective_entry_price` always equals `entry_price` in the `main.py` build; if
an offset were passed, the capital and concentration quantities would use different price bases. The derivation
itself is part P01's subject. Evidence: `capital/position_sizer.py` L263, L295 to L298, L489 to L492;
`signals/signal_processor.py` L1777 to L1784 (interface); `git grep` for `entry_offset_pct` (non-test files).

**P02-S055** — INTERPRETATION. `margin_per_share <= 0` (only with `entry_offset_pct <= -1` or a negative leverage)
gives `qty_by_capital = 0`; a leverage of exactly 0 is not guarded and would raise `ZeroDivisionError` at L493. Both
need a direct construction or a call outside the `main.py` wiring, whose map values are bounded at load to at least
1.0 (section 7). Evidence: `capital/position_sizer.py` L493 to L496; `core/config_loader.py` L270 to L289 (the
safety bounds, `min_allowed` at least 1.0), L389 to L409 (each map value within the bounds).

### 2.9 The minimum, the binding rung, the first breakdown and the zero exit

**P02-S056** — FACT. `raw_qty = min(qty_by_risk, qty_by_capital, qty_by_concentration)`. The binding rung is
`CAPITAL` when `qty_by_capital <= qty_by_risk` and `qty_by_capital <= qty_by_concentration`; otherwise `RISK` when
`qty_by_risk <= qty_by_concentration` (and `_fx_risk_bind.inc()` runs); otherwise `CONCENTRATION`. Comment:
"Binding constraint: CAPITAL wins on tie (most conservative), then RISK". Evidence: `capital/position_sizer.py` L502
to L512.

**P02-S057** — INTERPRETATION. On a tie between the risk and concentration quantities (both below the capital
quantity) the rung is reported as `RISK` and the risk-bind counter increments; a three-way tie is `CAPITAL`.
Evidence: `capital/position_sizer.py` L504 to L512.

**P02-S058** — FACT. The breakdown starts with five keys: `qty_by_risk`, `qty_by_capital`, `qty_by_concentration`,
`raw_qty` and `tier_multiplier` (the tier map's value for `score_tier`, or 1.0). Evidence:
`capital/position_sizer.py` L514 to L521.

**P02-S059** — FACT. When `raw_qty <= 0` the call returns a failed result whose constraint is the rung just
classified, with reason "qty=0: {constraint} exhausted for {symbol} (risk_qty=... capital_qty=... conc_qty=...)"
and no log line. Evidence: `capital/position_sizer.py` L523 to L539.

**P02-S060** — INTERPRETATION. `_fx_risk_bind.inc()` (L510) runs before the zero exit (L524), so the counter also
counts a call whose risk quantity was 0 and which then failed; the registry's acted meaning is "the risk-per-trade
term actually bound a size" (`config/expected_managers.yaml` L231). Evidence: `capital/position_sizer.py` L506 to
L510, L523 to L539.

### 2.10 Sizing mode ON (tier multiplier × performance weight)

**P02-S061** — FACT. `tier_mult = self._tier_multipliers.get(score_tier, 1.0)`. When `self._enabled` is true:
`effective_mult = tier_mult * max(0.0, perf_weight)` (comment "perf_weight >= 0 guard"). Evidence:
`capital/position_sizer.py` L541 to L545.

**P02-S062** — FACT. When `effective_mult <= 0` the call returns `ZERO_MULTIPLIER` (section 3.2) with a WARNING
"position_sizer.zero_multiplier_skip". The M-C6 comment (16-Jul-2026) says a zero or negative multiplier means
"size this to nothing" and is skipped rather than floored to one lot, that a negative value can only come from a
negative tier weight ("PositionSizingTierConfig types HIGH/MEDIUM/LOW as bare floats with no ge=0 bound"), and that
the branch is "NOT reachable today: performance_allocator clamps min_weight=0.5 (PA3/PA8) and signal_processor
defaults an unknown strategy to 1.0, so effective_mult >= 0.25 in production". Evidence:
`capital/position_sizer.py` L546 to L601.

**P02-S063** — FACT. Otherwise `tiered_qty = int(math.floor(raw_qty * effective_mult))`, then
`tiered_qty = max(1, min(tiered_qty, raw_qty * 2))` (comment "FIX-133 Item 21: cap at 2x base_qty, floor at 1 — for
a POSITIVE multiplier only"). Evidence: `capital/position_sizer.py` L602 to L605.

**P02-S064** — FACT. When `tiered_qty > raw_qty`, `breakdown["rung_before_multiplier"] = constraint.lower()` and
`constraint = "MULTIPLIER"` (BUG-NI18, 23-Aug-2026: "The QUANTITY is deliberately unchanged — this fixes what is
REPORTED"). The ON branch then records `tier_multiplier_mode` "ON", `tier_weight_applied` (= `tier_mult`),
`perf_weight_applied` (= `round(perf_weight, 4)`), `flat_value_rs_used` None and `qty_by_flat` None. Evidence:
`capital/position_sizer.py` L606 to L620.

**P02-S065** — INTERPRETATION. The floor of 1 is in shares and comes before lot rounding: with a lot size above 1, a
quantity floored to 1 share rounds to 0 at L639 and ends in `BELOW_MIN`. The M-C6 comment's example of the floor's
purpose ("0.3 × 2 lots rounding to 0 should not silently kill a wanted trade", L549 to L551) is not met for lot
sizes above 1 (arithmetic: raw 100 shares = 2 lots of 50; × 0.3 = 30 shares; the floor leaves 30; 30 // 50 = 0 lots;
`BELOW_MIN`). With lot size 1, as in every committed strategy, shares and lots coincide. Evidence:
`capital/position_sizer.py` L549 to L551, L605, L639, L754.

**P02-S066** — INTERPRETATION. With the committed tier weights (HIGH 1.0, MEDIUM 0.70, LOW 0.50, all at most 1.0)
and a performance weight of 1.0 on every call (section 6), `effective_mult` is at most 1.0, so `tiered_qty` never
exceeds `raw_qty`: the 2× cap never binds and `MULTIPLIER` is never reported at the committed files. The floor lifts
the result only when `raw_qty` is 1 and the tier is LOW or MEDIUM (arithmetic: 1 × 0.5 and 1 × 0.7 floor to 0, raised
to 1). Evidence: `config/system_config.yaml` L238 to L240; `capital/position_sizer.py` L602 to L615.

**P02-S067** — INTERPRETATION. (corrected at check) When the multiplier lowers the quantity, the reported constraint
remains the rung that bound `raw_qty` (for example `CONCENTRATION`; only L613 to L615 re-points it, and only upwards)
although the order is smaller than that rung allows; `effective_mult` itself is recorded only on the
`ZERO_MULTIPLIER` route (L574). In the sizer's breakdown the reduction can be read from `raw_qty` (L519) and
`tiered_qty` (L634), whose difference shows it directly, and from the weights (`tier_weight_applied` and
`perf_weight_applied`; the tier weight also under `tier_multiplier`, L520, and `tier_mult`, L635); the success reason
also shows the tier and its weight (L789). On the `trades` row (P02-S145) `raw_qty` and `tiered_qty` are not stored,
so there the reduction is visible only through the stored weights (and `qty` against the stored `qty_by_*`
columns). Evidence: `capital/position_sizer.py` L503 to L520, L574, L602 to L635, L784, L789.

### 2.11 Sizing mode OFF (flat rupees per order, "Option δ")

**P02-S068** — FACT. When `self._enabled` is false: `qty_by_flat = int(math.floor(self._flat_value_rs /
entry_price))`; `tiered_qty = min(raw_qty, qty_by_flat)`; `constraint = "FLAT"` when `qty_by_flat < raw_qty`; the
breakdown records `tier_multiplier_mode` "OFF_FLAT", `tier_weight_applied` None, `perf_weight_applied` None,
`flat_value_rs_used` and `qty_by_flat`. Comment: the tier and performance weight are "NOT applied, so the size is
score-neutral. NO floor-at-1: a flat below 1 lot -> BELOW_MIN skip." Evidence: `capital/position_sizer.py` L621 to
L633.

**P02-S069** — FACT. In both modes the breakdown then records `tiered_qty`, `tier_mult` and
`perf_weight` (= `round(perf_weight, 4)`). INTERPRETATION: in OFF mode `tier_mult` and `perf_weight` are recorded
although neither is applied. Evidence: `capital/position_sizer.py` L634 to L636.

**P02-S070** — FACT. In the `main.py` build `enabled` is the configured `position_sizing.enabled`, committed `true`,
so the ON branch runs at the committed files; the OFF branch needs `position_sizing.flat_value_rs`, which is
commented out in the committed file. Evidence: `config/system_config.yaml` L220, L223; `main.py` L2855 to L2856.

### 2.12 Lot rounding and the guards after it

**P02-S071** — FACT. `final_qty = (tiered_qty // lot_size) * lot_size` (PS6). Evidence: `capital/position_sizer.py`
L638 to L639.

**P02-S072** — FACT. Output quantity guard (BUG-NI17): when `final_qty > self._max_single_order_qty` the call logs
at CRITICAL and returns `QTY_EXPLOSION_GUARD` (section 3.2). The comment keeps the input check ("it fails fast, and
removing it could only ever REMOVE a rejection") and states "LATENT AT TODAY'S CAPITAL, measured: min_tick_size 0.05
caps qty_by_risk at R*risk_pct/0.05 = 2,117 at R=Rs10,587, and the 2x ceiling caps the output at 4,235 ... The output
guard first becomes reachable at about Rs25,000 of capital". Evidence: `capital/position_sizer.py` L641 to L684.

**P02-S073** — INTERPRETATION. The comment's reachability figure assumes the 2× multiplier. With `effective_mult` at
most 1.0 (P02-S066), `final_qty <= raw_qty <= qty_by_risk`, and the input guard already rejects any `qty_by_risk`
above `max_single_order_qty`; so at the committed tier weights and a performance weight of 1.0 the output guard
cannot fire at any capital. Arithmetic: at the comment's capital the code's cap would be 2 × 2,117 = 4,234 shares
(the comment's 4,235 doubles the unrounded 2,117.4). The capital figure "Rs10,587" is HISTORICAL (a comment).
Evidence: `capital/position_sizer.py` L461, L605, L652 to L656.

**P02-S074** — FACT. Lot-skew check (FIX-021): only when `lot_size != 1`, `tiered_qty > 0` and `final_qty > 0`,
`skew = (tiered_qty - final_qty) / tiered_qty`; when `skew > self._lot_skew_rejection_threshold` the call returns
`REJECTED_LOT_SKEW`, with no log line. Evidence: `capital/position_sizer.py` L686 to L705.

**P02-S075** — FACT. Position-value cap (FIX-144 / BUILD 1): `position_value = final_qty * entry_price`;
`max_position_value = eff_max_position_value_pct * total_capital`; when `position_value > max_position_value` the
call logs at CRITICAL and returns `POSITION_VALUE_CAP`. Comments: "REJECT (not clamp) — this fires on an ANOMALY,
not routine sizing"; the 22-Aug-2026 note that the log field and reason used to report the global percentage while
the effective one was enforced, and now report the enforced one. Evidence: `capital/position_sizer.py` L707 to L752.

**P02-S076** — FACT. `BELOW_MIN`: when `final_qty < lot_size` or `final_qty < self._min_qty_threshold` the call
returns `BELOW_MIN` with a mode-specific reason (section 3.2), with no log line. Evidence:
`capital/position_sizer.py` L754 to L779.

**P02-S077** — FACT. After lot rounding the checks run in this order: output quantity guard (L656), lot skew (L688),
position-value cap (L723), `BELOW_MIN` (L754). INTERPRETATION: a zero final quantity passes the first three (0 is not
above the quantity cap; the skew check is skipped when `final_qty` is 0; a value of 0 is not above the value cap) and
is reported `BELOW_MIN`, as the comment at L687 intends. Evidence: `capital/position_sizer.py` lines cited.

### 2.13 The success return

**P02-S078** — FACT. On success: `margin_required = final_qty * margin_per_share`; `risk_amount = final_qty *
sl_distance`; `breakdown["binding_constraint"] = constraint.lower()`; `breakdown["actual_position_value_rs"] =
round(final_qty * entry_price, 2)`; reason (ON) "{symbol} qty={final_qty} [{constraint}-bound
tier={score_tier}({tier_mult})]: risk_qty=... capital_qty=... conc_qty=... lot_size=..." or (OFF) "{symbol}
qty={final_qty} [{constraint}-bound FLAT Rs{flat_value_rs:.0f}]: ... flat_qty=... lot_size=..."; no log line.
Evidence: `capital/position_sizer.py` L781 to L809.

**P02-S079** — INTERPRETATION. `margin_required` and `risk_amount` are unrounded floats; `risk_amount` uses the
unrounded stop distance and, for a stop on the wrong side, the absolute distance (P02-S037). Evidence:
`capital/position_sizer.py` L424, L781 to L782.

### 2.14 Breakdown keys per route

**P02-S080** — FACT. Keys of `breakdown` on each route (the dict object returned is the one built during the call):

| Route | Keys |
|---|---|
| `INVALID_SL_DISTANCE` (L441) | none (empty dict) |
| `QTY_EXPLOSION_GUARD`, input (L474) | `qty_by_risk` |
| `raw_qty <= 0` exit (L530) | `qty_by_risk`, `qty_by_capital`, `qty_by_concentration`, `raw_qty`, `tier_multiplier` |
| `ZERO_MULTIPLIER` (L592) | the five above + `tier_multiplier_mode` ("ON"), `tier_weight_applied`, `perf_weight_applied`, `flat_value_rs_used` (None), `qty_by_flat` (None), `tiered_qty` (0), `tier_mult`, `perf_weight`, `effective_mult` |
| ON mode, every later return (L669, L696, L738, L770, L800) | the five + `rung_before_multiplier` (only when the constraint became `MULTIPLIER`) + `tier_multiplier_mode` ("ON"), `tier_weight_applied`, `perf_weight_applied`, `flat_value_rs_used` (None), `qty_by_flat` (None), `tiered_qty`, `tier_mult`, `perf_weight` |
| OFF mode, every later return (L669, L696, L738, L770, L800) | the five + `tier_multiplier_mode` ("OFF_FLAT"), `tier_weight_applied` (None), `perf_weight_applied` (None), `flat_value_rs_used`, `qty_by_flat`, `tiered_qty`, `tier_mult`, `perf_weight` |
| Success only (L800) | adds `binding_constraint` (lower case) and `actual_position_value_rs` (2 dp) |

Evidence: `capital/position_sizer.py` L453, L486, L515 to L521, L566 to L574, L614 to L620, L629 to L636, L784 to
L785.

**P02-S081** — INTERPRETATION. In ON mode the same tier value is recorded under three keys (`tier_multiplier`,
`tier_weight_applied`, `tier_mult`) and the performance weight under two (`perf_weight_applied`, `perf_weight`); a
successful ON result does not record `effective_mult`. Evidence: `capital/position_sizer.py` L520, L542, L567 to
L574, L617 to L618, L635 to L636.

### 2.15 Units, rounding and worked examples

**P02-S082** — FACT. Units: `total_capital`, `avail`, `risk_rs`, `position_value`, `max_position_value`,
`margin_required`, `risk_amount` in rupees; the percentages are fractions (0.01 = 1 %); prices and `sl_distance` in
rupees per share; quantities whole shares. Rounding: `math.floor` at the risk (L457), capital (L495), concentration
(L499), tiered (L602) and flat (L625) quantities; lot rounding by integer division (L639); no price is rounded to
the tick inside the sizer; the margin and risk outputs are not rounded; the breakdown rounds only `perf_weight`
(4 dp) and `actual_position_value_rs` (2 dp). Evidence: `capital/position_sizer.py` lines cited, L568, L573, L618,
L636, L785.

**P02-S083** — INTERPRETATION. The floors have no tolerance, so a float quotient that falls just below a whole
number loses one share. Arithmetic (plain Python floats, outside the legacy code): capital 10,000, risk 0.01, entry
10.00, a stop computed as entry × (1 − 0.005) gives a distance of 0.05000000000000071 and `qty_by_risk` 1,999 where
the exact value is 2,000. Whether the derivation that feeds the sizer produces such values is part P01's subject.
Evidence: `capital/position_sizer.py` L457.

**P02-S084** — INTERPRETATION. Worked example at the committed values (arithmetic; capital and availability
illustrative): intraday entry, total 10,000, intraday availability 7,000, entry 500.00, stop 495.00 (1 %), tier LOW,
performance weight 1.0, lot size 1: `qty_by_risk` = floor(100 / 5) = 20; margin per share 500 / 5.0 = 100,
`qty_by_capital` = 70; `qty_by_concentration` = floor(1,000 / 500) = 2; `raw_qty` 2, rung `CONCENTRATION`; tiered
floor(2 × 0.5) = 1; final 1; position value 500 against a cap of 4,000; success with `margin_required` 100.0,
`risk_amount` 5.0 and constraint `CONCENTRATION`, although the multiplier halved the quantity. The same inputs as a
positional (DELIVERY) entry with availability 3,000, leverage 1.0 and a 2 % stop (490.00): risk 10, capital 6,
concentration 2, final 1, `margin_required` 500.0. Evidence: `capital/position_sizer.py` L456 to L512, L602 to L605,
L639, L721 to L723, L781 to L782.

**P02-S085** — INTERPRETATION. Leaving the floors aside, at the committed limits (risk 0.01 and concentration 0.10
in both books): `RISK` can bind only when the stop distance is at least 10 % of the entry price (risk quantity at or
below concentration quantity); `CAPITAL` binds only when the bucket's availability falls below the concentration
value divided by the leverage, about 2 % of total capital for an intraday entry (leverage 5.0) and about 10 % for a
positional one (leverage 1.0). Otherwise the rung is `CONCENTRATION`. Integer flooring can produce ties at small
quantities (section 9 gives an example). Evidence: `capital/position_sizer.py` L456 to L512;
`config/system_config.yaml` L208 to L211, L225 to L226, L253 to L254.

## 3. Constraints and failure codes

### 3.1 Exceptions the sizer raises on purpose (`ValueError`)

**P02-S086** — FACT. Input validation raises `ValueError` with these messages, without any log line: "side must be
'BUY' or 'SELL', got {side!r}" (L316 to L319); "entry_price must be > 0, got {entry_price}" (L320 to L323);
"sl_price must be > 0, got {sl_price}" (L324 to L327); "intent {intent!r} not in valid set {sorted(_VALID_INTENTS)}"
(L328 to L331); "score_tier {score_tier!r} not in {sorted(_VALID_TIERS)}" (L332 to L335); "lot_size must be > 0, got
{lot_size}" (L336 to L339). Evidence: `capital/position_sizer.py` L315 to L339.

**P02-S087** — FACT. Two further `ValueError` raises: `_require_delivery` for a missing delivery value on a
positional entry, which logs at CRITICAL first (P02-S019; L226 to L242), and the constructor for `enabled=False`
without a positive `flat_value_rs` (P02-S017; L210 to L214). Evidence: `capital/position_sizer.py` lines cited.

**P02-S088** — FACT. None of these exceptions is turned into a `SizingResult`; `calculate` lets them propagate
without counting a verdict (P02-S022). At the three call sites only `BrokerError` is caught around `calculate`, so a
`ValueError` leaves the sizing block and reaches the paths' generic `except Exception` handlers, which record the
signal status `PLACEMENT_FAILED` with the exception text (A06's exception routing, interface only). Evidence:
`capital/position_sizer.py` L245 to L252; `signals/signal_processor.py` L1111 to L1125 and L1233 to L1238 (FCFS),
L2107 to L2121 and L2345 (gate), L2454 to L2463 and L2616 to L2620 (retest), L1683 (`admit_prepared`).

**P02-S089** — INTERPRETATION. (corrected at check) In the `main.py` build most of these raises cannot be triggered by
the callers' inputs: `side` is always converted to "BUY" or "SELL" (`signals/signal_processor.py` L1032 to L1035,
L2101 to L2104, L2435 to L2436); a strategy's intent can only be INTRADAY or DELIVERY (`strategies/schema.py` L25,
L152 to L158); the tier values the screener produces are HIGH, MEDIUM or LOW (`screening/quality_scorer.py` L122 to
L132; `screening/hard_gate.py` L197 to L203); the lot size is at least 1 (P02-S031, P02-S032); the delivery values are
required by the schema (section 7). Two cases remain. (a) A non-positive entry or stop price: whether any admission
path can deliver one to the sizer is part P01's subject (for the FCFS path `_derive_prices` rejects a non-positive
entry as `INVALID_DERIVED_PRICE`, L1786 to L1798, with the comment at L1787 "M-4: invalid derived input is a
rejection, not a placement failure"). (b) An empty tier on the retest path: the retest monitor rebuilds a parked
candidate with `tier=row.get("tier") or ""` (`screening/retest_monitor.py` L248) and builds it with `tier=tier or ""`
(L363), and the `retest_state.tier` column is nullable (`core/schema.sql` L1324); an empty tier given to the sizer
(`signals/signal_processor.py` L2444, L2457) raises `ValueError` at L332 to L335, routed to `PLACEMENT_FAILED`
(P02-S088). The gate path's `gate_state.tier` is `NOT NULL` (`core/schema.sql` L791; `screening/entry_gate.py`
L220). Whether a stored retest row can lack a tier is UNKNOWN / NOT ESTABLISHED (A08's and A03's files; interface
only).

### 3.2 Failed `SizingResult` returns: condition, code, reason text, log

**P02-S090** — FACT. `INVALID_SL_DISTANCE` — condition `sl_distance < min_tick_size`; reason
"sl_distance={sl_distance:.4f} < min_tick_size={min_tick_size} for {symbol} (entry={entry_price}, sl={sl_price});
cannot size position (ZeroDivisionError guard)"; CRITICAL log "position_sizer.invalid_sl_distance" (symbol,
sl_distance, min_tick_size, entry_price, sl_price); breakdown empty. Evidence: `capital/position_sizer.py` L429 to
L454.

**P02-S091** — FACT. `QTY_EXPLOSION_GUARD` (input) — condition `qty_by_risk > max_single_order_qty`; reason
"qty_by_risk={qty_by_risk} > max_single_order_qty={max_single_order_qty} for {symbol} (sl_distance=...); rejecting
to prevent broker account suspension"; CRITICAL log "position_sizer.qty_explosion_guard" (symbol, qty_by_risk,
max_single_order_qty, sl_distance, entry_price, sl_price); breakdown `{"qty_by_risk": ...}`. Evidence:
`capital/position_sizer.py` L461 to L487.

**P02-S092** — FACT. `CAPITAL`, `RISK` or `CONCENTRATION` (zero exit) — condition `raw_qty <= 0`; reason "qty=0:
{constraint} exhausted for {symbol} (risk_qty=... capital_qty=... conc_qty=...)"; no log; five-key breakdown.
Evidence: `capital/position_sizer.py` L523 to L539.

**P02-S093** — FACT. `ZERO_MULTIPLIER` (ON mode only) — condition `tier_mult * max(0.0, perf_weight) <= 0`; reason
"qty=0: ZERO_MULTIPLIER for {symbol} — effective_mult=... (tier_mult=... × perf_weight=...) sizes this trade to
nothing; skipping rather than flooring to 1 lot"; WARNING log "position_sizer.zero_multiplier_skip" (symbol,
tier_mult, perf_weight, effective_mult, raw_qty). Evidence: `capital/position_sizer.py` L565 to L601.

**P02-S094** — FACT. `QTY_EXPLOSION_GUARD` (output) — condition `final_qty > max_single_order_qty`; reason
"final_qty=... > max_single_order_qty=... for {symbol} (raw_qty=..., tiered_qty=...); the input guard did not see
this because it tests qty_by_risk only; rejecting to prevent broker account suspension"; CRITICAL log
"position_sizer.qty_explosion_guard_output" (symbol, final_qty, raw_qty, tiered_qty, max_single_order_qty,
entry_price). The same code as the input guard is used, so the code alone does not say which guard fired; the
reason text and the log event do. Evidence: `capital/position_sizer.py` L656 to L684, L480.

**P02-S095** — FACT. `REJECTED_LOT_SKEW` — condition `lot_size != 1`, `tiered_qty > 0`, `final_qty > 0` and
`(tiered_qty - final_qty) / tiered_qty > lot_skew_rejection_threshold`; reason "REJECTED_LOT_SKEW for {symbol}:
skew={skew:.1%} exceeds threshold {threshold:.1%} (tiered_qty=..., final_qty=..., lot_size=...)"; no log. Evidence:
`capital/position_sizer.py` L688 to L705.

**P02-S096** — FACT. `POSITION_VALUE_CAP` — condition `final_qty * entry_price > eff_max_position_value_pct *
total_capital`; reason "position_value={:.2f} > max={:.2f} ({eff_max_position_value_pct:.0%} of capital {:.2f}) for
{symbol} (qty=..., price=...); rejecting to prevent catastrophic loss"; CRITICAL log
"position_sizer.position_value_cap_exceeded" (symbol, final_qty, entry_price, position_value, max_position_value,
max_position_value_pct, bucket, capital). Evidence: `capital/position_sizer.py` L721 to L752.

**P02-S097** — FACT. `BELOW_MIN` — condition `final_qty < lot_size` or `final_qty < min_qty_threshold`; reason in ON
mode "qty={final_qty} below minimum for {symbol}: tier={score_tier}({tier_mult}) lot_size=... min_threshold=...
(risk_qty=... capital_qty=... conc_qty=... tiered=...)"; in OFF mode "flat_value_rs Rs{flat:.0f} below 1 lot at
entry Rs{entry:.2f} for {symbol} (qty=... lot_size=...); signal skipped (risk_qty=... capital_qty=... conc_qty=...
flat_qty=...)"; no log. Evidence: `capital/position_sizer.py` L754 to L779.

**P02-S098** — INTERPRETATION. In OFF mode the `BELOW_MIN` reason always names the flat value ("below 1 lot"), also
when the cause is a rung quantity below one lot (with `qty_by_flat` larger) or `min_qty_threshold` above 1; the
quantities in the reason show the actual cause. Evidence: `capital/position_sizer.py` L626, L754, L763 to L769.

**P02-S099** — FACT. Logging by outcome. CRITICAL: the tick guard, the input and output quantity guards, the value
cap and `_require_delivery`. WARNING: the zero multiplier and the live-margin fallback (and the PS10 direction
warning, which is not a failure). INFO: the live-margin read when it succeeds. No log line in the sizer: the zero
exit, `REJECTED_LOT_SKEW`, `BELOW_MIN`, the six validation `ValueError`s, the silent cache miss and the success
return. Evidence: `capital/position_sizer.py` L231, L312 to L313, L316 to L339, L343, L349, L402, L415, L431, L463,
L524 to L539, L582, L658, L688 to L705, L725, L754 to L779, L800 to L809.

### 3.3 Exceptions from invalid or extreme inputs that the code does not intercept

**P02-S100** — INTERPRETATION (code reading and Python float semantics). A NaN entry or stop price passes validation
and the direction check, gives a NaN `sl_distance` that passes the tick guard (`nan < 0.05` is false), and then
`int(math.floor(nan))` at L457 raises `ValueError` ("cannot convert float NaN to integer"), not a `SizingResult`.
Evidence: `capital/position_sizer.py` L320 to L327, L342, L348, L424, L429, L457.

**P02-S101** — INTERPRETATION. An infinite entry price (finite stop) gives `qty_by_risk` 0, `qty_by_capital` 0 and
`qty_by_concentration` 0, classified `CAPITAL`, and a zero-exit failure "CAPITAL exhausted"; an infinite stop price
(finite entry) gives `qty_by_risk` 0 and, with positive capital and concentration quantities, a `RISK` zero exit (the
risk-bind counter increments). Evidence: `capital/position_sizer.py` L424, L457, L492 to L512, L523 to L539.

**P02-S102** — INTERPRETATION. A NaN `perf_weight` becomes 0.0 through `max(0.0, nan)` and gives `ZERO_MULTIPLIER`
(with `perf_weight_applied` recorded as NaN); a negative one gives `ZERO_MULTIPLIER`; an infinite one raises
`OverflowError` at L602 (`math.floor` of infinity). A NaN tier weight passes `effective_mult <= 0` and raises
`ValueError` at L602. Neither is possible with a performance weight of 1.0 and the committed tier weights. Evidence:
`capital/position_sizer.py` L545, L565, L568, L602.

**P02-S103** — INTERPRETATION. With `min_tick_size` at 0 or below (possible only by direct construction; `main.py`
leaves it at 0.05), a zero stop distance passes the tick guard and `risk_rs / sl_distance` raises
`ZeroDivisionError` at L457; the comment at L427 says the guard exists to prevent this. Evidence:
`capital/position_sizer.py` L164, L427 to L429, L457.

**P02-S104** — FACT. Exceptions raised inside `self._fm.get_snapshot()` (which takes the fund manager's lock and runs
a database read of the day's realised PnL) are not caught by the sizer and propagate to the caller. Evidence:
`capital/position_sizer.py` L357; `capital/fund_manager.py` L1591 to L1613 (the lock L1596, the database read
L1599; read only; part P05's subject).

**P02-S105** — INTERPRETATION. A total capital or bucket availability of 0 or below gives zero or negative rung
quantities and a zero-exit failure; a non-numeric price (for example `None`) raises `TypeError` at the first
comparison (L320). Evidence: `capital/position_sizer.py` L320, L456 to L539.

### 3.4 Reachability of each failure at the committed files (INTERPRETATION, arithmetic)

**P02-S106** — INTERPRETATION. `INVALID_SL_DISTANCE` is reachable whenever the stop distance reaching the sizer is
below 0.05: for example a 1 % stop on an entry below Rs5.00, or a 0.3 % stop on an entry below about Rs16.67; the
float effect on one-tick distances is in section 9. Evidence: `capital/position_sizer.py` L429;
`config/system_config.yaml` L229; strategy bounds in `config/strategies/*.yaml` (`sl_min_pct` 0.003 to 0.005).

**P02-S107** — INTERPRETATION. The input `QTY_EXPLOSION_GUARD` needs `qty_by_risk > 10,000`, that is a stop distance
below total capital / 1,000,000 at the 1 % risk; since the tick guard keeps the distance at 0.05 or more, it needs a
total capital above Rs50,000 (0.01 × 50,000 / 0.05 = 10,000). When it fires it rejects on the risk rung alone, even
if the concentration rung would have bounded the order far below 10,000 shares (for example capital 100,000, entry
10.00, distance 0.05: risk quantity 20,000 rejected, concentration quantity 1,000). The production capital is
UNKNOWN / NOT ESTABLISHED (the code comment's "Rs10,587" is HISTORICAL). Evidence: `capital/position_sizer.py` L456
to L487, L498 to L500, L652 to L655; `config/system_config.yaml` L225, L229 to L230.

**P02-S108** — INTERPRETATION. The zero exits are reachable: `CONCENTRATION` 0 when the entry price exceeds 10 % of
total capital (for example above Rs1,000 at a capital of Rs10,000); `CAPITAL` 0 when the bucket's availability is
below one share's margin; `RISK` 0 when the stop distance exceeds 1 % of total capital. Evidence:
`capital/position_sizer.py` L456 to L539.

**P02-S109** — INTERPRETATION. Not reachable at the committed files with a performance weight of 1.0:
`ZERO_MULTIPLIER` (tier weights positive), the output `QTY_EXPLOSION_GUARD` (P02-S073), `POSITION_VALUE_CAP` (the
position value is at most the concentration value, 10 % of total capital, against a 40 % cap, in both books; even at
the 2× clamp it would be 20 %), and, in ON mode with lot size 1 and `min_qty_threshold` 1, `BELOW_MIN` (the floor
keeps `final_qty` at 1 or more); the success codes `MULTIPLIER` and `FLAT` are not reachable either. `REJECTED_LOT_SKEW`
and `BELOW_MIN` become reachable if the instrument cache supplies a lot size above 1 for a traded symbol (UNKNOWN /
NOT ESTABLISHED). Evidence: `capital/position_sizer.py` L565, L605, L656, L688, L723, L754;
`config/system_config.yaml` L226 to L227, L236 to L240, L254, L259.

### 3.5 How the callers turn a failure into a reject code (interface only)

**P02-S110** — FACT. On each of the three call sites, `if not sizing.success: raise
_PipelineReject(f"SIZING_{sizing.constraint}", sizing.reason)`; the paths record a `_PipelineReject` as signal
status `REJECTED_{check}`. So the statuses are `REJECTED_SIZING_<constraint>`, for example
`REJECTED_SIZING_CONCENTRATION`, and for lot skew `REJECTED_SIZING_REJECTED_LOT_SKEW` (the constraint already starts
with "REJECTED_"). The recording is A06's. Evidence: `signals/signal_processor.py` L1127 to L1128, L1201 (FCFS);
L2123 to L2124, L2317 (gate); L2464 to L2465, L2598 (retest).

**P02-S111** — INTERPRETATION. The `SIZING_BROKER_ERROR` route at the three call sites (`except BrokerError` around
`calculate`, which also records an API failure on the kill switch) cannot be reached from the sizer's code at the
baseline: the sizer's only broker call is inside a block that catches every exception (L389 to L423), and its other
external read is the fund manager's database snapshot. Evidence: `capital/position_sizer.py` L389 to L423, L357;
`signals/signal_processor.py` L1122 to L1125, L2118 to L2121, L2460 to L2463.

## 4. What the sizer reads from the fund manager (reads only; the fund manager is parts P04 and P05)

**P02-S112** — FACT. The sizer's only access to the fund manager is one call to `self._fm.get_snapshot()` per
`_calculate` call, after validation and the direction check and before any rung is computed; the reference is
stored at construction. No other fund-manager method or attribute is used. Evidence: `capital/position_sizer.py`
L182, L357 (text search for `_fm`: these two lines only).

**P02-S113** — FACT. `get_snapshot()` returns a frozen `CapitalSnapshot` with eleven fields (`total`,
`intraday_avail`, `intraday_reserved`, `intraday_used`, `positional_avail`, `positional_reserved`, `positional_used`,
`daily_realized_pnl`, `ts`, `intraday_carry`, `positional_carry`), built under the fund manager's `_lock` from its
instance fields, with `daily_realized_pnl` read from the database on every call
(`self._store.get_daily_realized_net_pnl(today)`). Evidence: `capital/fund_manager.py` L207 to L222, L1591 to L1613.

**P02-S114** — FACT. The sizer reads three of the eleven fields: `total` (as `total_capital`) and either
`intraday_avail` or `positional_avail` (as `avail`), by its own bucket decision; it does not read the reserved, used,
carry, daily-PnL or timestamp fields. Evidence: `capital/position_sizer.py` L356 to L359.

**P02-S115** — FACT (interface pointers; the meaning and maintenance of these fields are part P05's subject).
(corrected at check) `total` is the fund manager's `self._total`, set to the broker balance at initialisation (L477);
each bucket's availability starts at the balance times the bucket percentage (L478, L481) and is recomputed at a
broker sync as the bucket's base minus its reserved and used amounts (L1462 to L1467), where the base is the bucket's
share of cash plus its own carry (`_bucket_base`, L2311 to L2335). Reservations and releases move it: the
availability is reduced by `_bucket_deduct_avail` (L2353 to L2357), called from `_apply_reserve` (L2153, call at
L2175), and restored by `_bucket_add_avail` (L2359 onwards). Evidence: `capital/fund_manager.py` lines cited.

**P02-S116** — FACT. The bucket percentages come from `main.py`, which resolves them with
`resolve_bucket_allocation(...)` from `capital.intraday_bucket_pct`, `capital.positional_bucket_pct` and
`capital.conditional_allocation_enabled` (committed 0.70, 0.30 and `false`) and passes them to `FundManager` (A01's
wiring, interface only). Evidence: `main.py` L2702 to L2708, L2718 to L2723; `config/system_config.yaml` L197 to
L199.

**P02-S117** — INTERPRETATION. The risk budget, the concentration quantity and the value cap are fractions of the
account total (both buckets), while the capital quantity uses the bucket's availability: an intraday entry's
concentration limit is 10 % of the whole account, not 10 % of the 70 % intraday bucket. Evidence:
`capital/position_sizer.py` L358 to L359, L456, L494 to L500, L722.

**P02-S118** — FACT. The sizer holds its own copies of the intent sets: its `_INTRADAY_INTENTS` (INTRADAY,
COVER_ORDER, BRACKET_ORDER) and bucket names ("intraday", "positional") match the fund manager's
`_INTRADAY_INTENTS`, `_POSITIONAL_INTENTS` (DELIVERY) and bucket constants at the baseline. INTERPRETATION: the
same membership is held in two files; the risk engine uses the sizer's `bucket` field (section 6), and the fund
manager decides the reservation's bucket from its own sets. Evidence: `capital/position_sizer.py` L52 to L54, L356;
`capital/fund_manager.py` L100 to L101, L108 to L109, L2337 to L2342.

**P02-S119** — FACT. The sizer does not call `FundManager.required_margin`; it computes the margin per share itself
from its own copy of the leverage map. `main.py` passes the same `leverage_map` dict to the fund manager and to the
sizer. INTERPRETATION: with the live branch unwired, the sizer's `margin_required` (qty × entry / leverage) and the
fund manager's helper `required_margin` (`(qty * price) / leverage`, map default 1.0) use the same formula and the
same values. Evidence: `capital/position_sizer.py` L183, L388, L492 to L493, L781; `capital/fund_manager.py` L248 to
L268, L497 to L519; `main.py` L2728, L2842.

**P02-S120** — FACT. (corrected at check) `FundManager.reserve` (part P04's subject) computes `base_margin =
required_margin(qty, price, intent, self._leverage_map)` (L558), adds an SL-M buffer `base_margin *
self._slm_buffer_pct` (FIX-090; L562; `slm_margin_buffer_pct` committed 0.05, `config/system_config.yaml` L203, not
passed, A02 K-08) and fails when the total (L563) exceeds the bucket's current availability (L565 to L567); the
sizer's capital rung divides the availability by the unbuffered margin per share. INTERPRETATION: with a multiplier
of 1.0 (such as the HIGH tier), a binding capital rung, or any binding rung within about 5 % below it, can give a
buffered reservation that exceeds the availability the sizer sized against, so the reservation fails instead of the
size being reduced. Arithmetic (plain numbers): availability 2,000, margin per share 10, capital rung 200,
concentration rung 199 (binding), weight 1.0: reservation 199 x 10 x 1.05 = 2,089.50 > 2,000. At the LOW and MEDIUM
weights (0.5 and 0.7) the sized quantity is at most 70 % of the capital rung for every binding rung (`raw_qty` is at
most the capital rung; 0.7 x 1.05 = 0.735 < 1), which leaves room for the 5 % buffer, except when the one-share floor
lifts the quantity to 1 (1.05 margins per share can exceed an availability between 1.0 and 1.05 margins). Evidence:
`capital/fund_manager.py` L557 to L567; `capital/position_sizer.py` L493 to L495, L602 to L605.

**P02-S121** — FACT. The sizer takes no lock of its own; `get_snapshot()` holds the fund manager's lock only while
it builds the snapshot; the callers take `portfolio_lock` (the fund manager's RLock) after sizing, around the risk
approval and the reservation (A06's sequencing). For the allocator's enforce mode the sized result travels in the
candidate's payload and is admitted later by `admit_prepared`. INTERPRETATION: the availability the sizer read can
change before the reservation; the risk engine's and the reservation's checks inside the lock then decide (parts P03
and P04). Evidence: `capital/fund_manager.py` L427 to L443, L1596; `signals/signal_processor.py` L1112, L1307,
L2108, L2138, L2455, L2474, L1154 to L1158, L1646 to L1659.

**P02-S122** — FACT. The sizer reserves, commits and releases nothing, writes no ledger row and changes no
fund-manager state (PS12; the module docstring's "Does not reserve capital"). Each call still causes one database
read through `get_snapshot()`, whose value the sizer does not use, and the snapshot is read before the tick guard, so
calls that fail at that guard also cause it. INTERPRETATION: against the docstring's "Does not introduce randomness
or I/O" (L32), the sizer's own code performs no I/O beyond logging (and the broker read when wired), but each sizing
call causes a database read in the fund manager. Evidence: `capital/position_sizer.py` L23 to L32, L357, L429;
`capital/fund_manager.py` L1599.

## 5. The construction in `main.py` (A01's file; interface only)

**P02-S123** — FACT. `main.py` imports `PositionSizer` and constructs it once: `ps_cfg =
app_config.system.position_sizing`, then `position_sizer = PositionSizer(...)` with every argument passed by
keyword. Evidence: `main.py` L54, L2839 to L2863.

**P02-S124** — FACT. Arguments passed and their sources:

| Parameter | Value passed | Source | `main.py` line |
|---|---|---|---|
| `fund_manager` | the `FundManager` built at L2718 | wiring | L2841 |
| `leverage_map` | dict of the four intents | `capital.leverage_map.INTRADAY`, `.COVER_ORDER`, `.DELIVERY`, `.BRACKET_ORDER` (dict built at L2678 to L2683) | L2842 |
| `risk_per_trade_pct` | `ps_cfg.risk_per_trade_pct` | `position_sizing.risk_per_trade_pct` | L2843 |
| `max_concentration_pct` | `ps_cfg.max_concentration_pct` | `position_sizing.max_concentration_pct` | L2844 |
| `min_qty_threshold` | `ps_cfg.min_qty_threshold` | `position_sizing.min_qty_threshold` | L2845 |
| `tier_multipliers` | `{"HIGH": ..., "MEDIUM": ..., "LOW": ...}` | `position_sizing.tier_multipliers.HIGH`, `.MEDIUM`, `.LOW` | L2846 to L2850 |
| `logger` | `get_logger("position_sizer")` | wiring | L2851 |
| `instrument_cache` | the cache pre-loaded at L2439 to L2449 (`None` if the load failed) | the file `config/instruments.csv` (not a key) | L2852 |
| `lot_skew_rejection_threshold` | `ps_cfg.lot_skew_rejection_threshold` | `position_sizing.lot_skew_rejection_threshold` | L2853 |
| `max_position_value_pct` | `ps_cfg.max_position_value_pct` | `position_sizing.max_position_value_pct` | L2854 |
| `enabled` | `ps_cfg.enabled` | `position_sizing.enabled` | L2855 |
| `flat_value_rs` | `ps_cfg.flat_value_rs` | `position_sizing.flat_value_rs` | L2856 |
| `delivery_risk_per_trade_pct` | `ps_cfg.delivery_risk_per_trade_pct` | `position_sizing.delivery_risk_per_trade_pct` | L2860 |
| `delivery_max_concentration_pct` | `ps_cfg.delivery_max_concentration_pct` | `position_sizing.delivery_max_concentration_pct` | L2861 |
| `delivery_max_position_value_pct` | `ps_cfg.delivery_max_position_value_pct` | `position_sizing.delivery_max_position_value_pct` | L2862 |

Evidence: `main.py` L2678 to L2683, L2839 to L2863.

**P02-S125** — FACT. Three constructor parameters are not passed and take their defaults: `min_tick_size` (0.05),
`max_single_order_qty` (10000) and `broker_adapter` (`None`). The keys `position_sizing.min_tick_size` and
`position_sizing.max_single_order_qty` exist in the schema (required, no default) and in the committed file, but no
code passes them to the sizer (A02 K-08); `broker_adapter` is left out (A04 RD-10, CS-07). Evidence: `main.py` L2840
to L2863; `capital/position_sizer.py` L164 to L166; `core/config_loader.py` L466 to L467;
`config/system_config.yaml` L229 to L230.

**P02-S126** — FACT. The adapter object exists before the sizer is built: `broker_adapter = ZerodhaAdapter(...)` at
L2383, passed to the startup checks at L2455 and used at L2833 (paper mode); the order placer receives it at L3081 with the
comment "FIX-072: margin cache invalidation on 16388". INTERPRETATION: the sizer's omission of the adapter is not
caused by the adapter being unavailable at that point; the placer's half of FIX-072 is wired and the sizer's half is
not (as A04 CS-07 records from the broker side). Evidence: `main.py` L2383, L2455, L2833, L2840 to L2863, L3081.

**P02-S127** — FACT. The sizer is built after the fund manager's rehydration (L2815 to L2825) and the paper-mode
capital re-sync (L2831 to L2837); it reads the fund manager at call time, not at construction (section 4). Evidence:
`main.py` L2815 to L2863; `capital/position_sizer.py` L357.

**P02-S128** — FACT. The instrument cache passed is the one pre-loaded at L2439 to L2449; on a load exception the
variable stays `None` with an ERROR log, and the comment says the startup checks then block ("missing_config_files"
or "instrument_cache_too_small"; A01's subject). INTERPRETATION: in a build that ran with `instrument_cache=None`
the sizer would keep the passed lot size (P02-S030); whether the startup checks always prevent that is A01's to
establish. Evidence: `main.py` L2432 to L2449, L2852.

**P02-S129** — FACT. The same `leverage_map` dict object is passed to the fund manager (L2728) and to the sizer
(L2842); the sizer copies it at construction (`capital/position_sizer.py` L183). The four map fields and the three
tier fields are required by the schema, so both maps passed always carry all their keys. Evidence: `main.py` L2678 to
L2683, L2728, L2842, L2846 to L2850; `core/config_loader.py` L292 to L327, L453 to L457.

**P02-S130** — FACT. No `try` surrounds the construction. A constructor `ValueError` (flat mode without a positive
flat value) would propagate; the schema's `_validate_flat_value` rejects that configuration at load. INTERPRETATION:
not reachable in the `main.py` build at a configuration that loads. Evidence: `main.py` L2839 to L2863;
`core/config_loader.py` L551 to L561; `capital/position_sizer.py` L210 to L214.

**P02-S131** — FACT. After construction `main.py` logs the sizing mode: with `ps_cfg.enabled` true, INFO
"position_sizing.mode" with mode "ON", the three tier weights and `dynamic_by_winrate`, and the console print
"Tier multiplier: ON (tier weights: {HIGH}/{MEDIUM}/{LOW} x perf_weights)"; otherwise INFO mode "OFF_FLAT" with
`flat_value_rs` and a print of the flat amount. INTERPRETATION (with A02 K-09): the "x perf_weights" text and the
logged `dynamic_by_winrate` describe a weighting that does not occur in this build, because no performance weights
reach the signal processor (section 6). Evidence: `main.py` L2864 to L2879.

**P02-S132** — FACT. `main.py` hands the sizer to the signal processor (`position_sizer=position_sizer`, L3580),
which stores it as `self._sizer`; no other non-test module receives it (the processor's docstring example at L138
is text). Evidence: `main.py` L3580; `signals/signal_processor.py` L138, L161, L203; text search for
`position_sizer` in `main.py` (L54, L2840, L2851, L3580).

## 6. The call contract in `signals/signal_processor.py` (A06's file; contract only, A06 keeps orchestration)

### 6.1 The three call sites and their arguments

**P02-S133** — FACT. The sizer has three non-test call sites, all in `signals/signal_processor.py`: L1112 in
`_process_one` (the FCFS path, whose sized result also feeds the allocator's shadow and enforce routing), L2108 in
`continue_from_gate` (the gate path) and L2455 in `continue_from_retest` (the retest path). No other non-test code
calls `calculate` (the example at `capital/position_sizer.py` L130 is docstring text). Evidence: `git grep` for
`sizer\.calculate\(` and `_sizer\.calculate\(` with the mandatory exclusions.

**P02-S134** — FACT. Arguments at each site (positional, then one keyword):

| Argument | FCFS (L1112 to L1121) | Gate (L2108 to L2117) | Retest (L2455 to L2459) |
|---|---|---|---|
| `symbol` | `symbol` | `symbol` | `symbol` |
| `side` | from the strategy direction (L1032 to L1035) | from `entry.direction` (L2101 to L2104) | from `parked.direction` (L2435 to L2436) |
| `entry_price` | `entry_price` from `_derive_prices` (L1028 to L1030), re-derived from a live quote when the strategy has no pullback wait (L1081 to L1106) | `entry.entry_price` (stored, L2095) | `entry_est` from `_retest_entry_estimate` (L2443) |
| `sl_price` | `sl_price` as above | `entry.sl_price` (stored, L2096) | `structure_sl` from the zone band and `retest_sl_buffer_pct` (L2437 to L2442) |
| `intent` | `strategy_obj.intent` | `strategy_obj.intent` | `strategy_obj.intent` |
| `score_tier` | `screen_result.tier` | `entry.tier` (L2099) | `parked.tier` (L2444) |
| `lot_size` | `strategy_obj.lot_size` | `strategy_obj.lot_size` | `strategy_obj.lot_size` |
| `perf_weight` | `self._perf_weights.get(strategy_obj.name, 1.0)` | same | same |
| `entry_offset_pct` | not passed (0.0) | not passed (0.0) | not passed (0.0) |

The derivation of the entry and stop values is part P01's subject (D-44 P1); the gate path's stored prices are an
interface to A07. Evidence: `signals/signal_processor.py` lines cited.

**P02-S135** — FACT. `side` is "BUY" when the direction is "LONG" or "BUY" and "SELL" otherwise, on all three paths.
Evidence: `signals/signal_processor.py` L1034 to L1035, L2104, L2435 to L2436.

**P02-S136** — FACT. `self._perf_weights` is `dict(perf_weights or {})` from the processor's constructor parameter
`perf_weights` (default `None`); `main.py` constructs the processor without `perf_weights`; no other non-test code
writes `_perf_weights` (text search). INTERPRETATION: the performance weight given to the sizer is 1.0 on every call
in the `main.py` build (as A02 K-09 records). Evidence: `signals/signal_processor.py` L192, L236, L1120, L2116,
L2458; `main.py` L3575 to L3623.

**P02-S137** — FACT. `strategy_obj.lot_size` defaults to 1 in the strategy schema, and every committed strategy file
sets 1, so the sizer's cache step (section 2.1) applies on all three paths. Evidence: `strategies/schema.py` L126;
`config/strategies/*.yaml` (`lot_size: 1`); `capital/position_sizer.py` L309.

**P02-S138** — FACT. A strategy's `intent` can only be INTRADAY or DELIVERY (`strategies/schema.py` L25, L152 to
L158). At the committed files 15 strategies are enabled, 12 with INTRADAY and 3 with DELIVERY (`pb01_breakout_retest`
is disabled), and the master switches are `trade_type: BOTH`, `delivery_enabled: true`, `force_intraday_only: false`.
INTERPRETATION: at the committed files both buckets can be sized; the sizer's COVER_ORDER and BRACKET_ORDER routes
(and their leverage values 6.0 and 5.0) cannot be reached through these call sites. Production values UNKNOWN /
NOT ESTABLISHED. Evidence: `config/strategies/*.yaml` (`intent:` and `enabled:` lines);
`config/system_config.yaml` L142, L149, L155; `strategies/control.py` L67 to L110 (A07's file, interface).

**P02-S139** — FACT (A07's records, cited, not reclassified). The tier comes from the screener as HIGH, MEDIUM or LOW
(`screening/quality_scorer.py` L122 to L132; `screening/hard_gate.py` L197 to L203). A07 QS-05 records that at the
committed files a passing signal reaches the sizer as LOW unless its total is at least 65, MEDIUM at exactly 65
without a timed-out step (65 to 78 with timed-out steps), and never HIGH; QS-01 records the 65, 78 and 72 ceilings.
INTERPRETATION (A09 side, arithmetic at the committed weights): the multiplier applied is 0.50 for nearly every
pass and 0.70 for a MEDIUM pass; the HIGH weight 1.0 is not used; with a performance weight of 1.0 the effective
multiplier is 0.5 or 0.7. Evidence: A07 AUDIT, QS-01 and QS-05; `config/system_config.yaml` L238 to L240.

### 6.2 How the result is used

**P02-S140** — FACT. On all three paths: `except BrokerError` around `calculate` raises
`_PipelineReject("SIZING_BROKER_ERROR", ...)` after recording an API failure on the kill switch; then `if not
sizing.success: raise _PipelineReject(f"SIZING_{sizing.constraint}", sizing.reason)`. (Reachability of the first:
P02-S111; status strings: P02-S110.) Evidence: `signals/signal_processor.py` L1122 to L1128, L2118 to L2124, L2460
to L2465.

**P02-S141** — FACT. FCFS path after a successful sizing: the V3 chain hook receives the entry, stop and screen result
but not the sizing (L1136 to L1143); with the allocator in enforce mode and the strategy in scope, the sizing goes
into the candidate's payload and the signal is handed off (L1147 to L1160); in shadow mode a copy without payload is
observed (L1161 to L1168); the candidate's `margin_required` is `float(getattr(sizing, "margin_required", 0.0))`
(L1643); otherwise `_admit_and_place(..., sizing=sizing, ...)` runs (L1179 to L1187), which `admit_prepared` also
uses for enforce-mode candidates (L1646 to L1659). The allocator itself is A18's (interface only). Evidence:
`signals/signal_processor.py` lines cited.

**P02-S142** — FACT. In `_admit_and_place`, inside `portfolio_lock`, after the per-strategy cap and the
one-trade-per-symbol-direction check (part P03's subject): `self._risk.approve(symbol, side, strategy_obj.intent,
sizing, signal_id, processor_in_flight_count=...)` (L1315 to L1318), then `self._fm.reserve(symbol, sizing.qty,
entry_price, strategy_obj.intent, signal_id, strategy=strategy_name)` (L1328 to L1331). Afterwards `sizing.qty` goes
to the signal alert (L1378), the P1 evidence record with `sizing.breakdown` and `sizing.constraint` (L1442 to L1444),
`self._placer.place(qty=sizing.qty, ..., sizing_breakdown=sizing.breakdown, ...)` (L1446 to L1460, qty L1449,
breakdown L1458) and the S&R observer (L1557). Evidence: `signals/signal_processor.py` L1307 to L1331, L1378, L1442
to L1460, L1557.

**P02-S143** — FACT. The gate and retest paths use the result in the same way: approval (L2145 to L2148; L2481 to
L2483), reservation with `sizing.qty` and the sized entry price (L2158 to L2161 with `entry_price`; L2491 to L2493
with `entry_est`), alert (L2199; L2514 to L2517), evidence record (L2247 to L2249; L2549 to L2551), placement with
`qty=sizing.qty` and `sizing_breakdown=sizing.breakdown` (L2252 to L2265; L2553 to L2561) and the S&R observer
(L2303; L2591). Evidence: `signals/signal_processor.py` lines cited.

**P02-S144** — FACT. (corrected at check) Fields of `SizingResult` read after the call: by the signal processor
`success`, `constraint`, `reason`, `qty`, `breakdown` and `margin_required` (the allocator candidate); by the risk
engine `success`, `reason`, `bucket` and `margin_required` only (text search in `capital/risk_engine.py`:
`sizing_result.bucket` occurs seven times, two of them in comments, L182 and L313, so five code reads, L316, L533,
L539, L564 and L652; `margin_required` 4, L413, L536, L540, L737; `reason` 1, L526; `success` 1, L523); by the fund
manager's `reserve` only the quantity, with the entry price and intent. The order placer receives the quantity and
the breakdown and recomputes `risk_amount = abs(entry_price - sl_price) * qty` and `margin_reserved =
self._fm.required_margin(qty=qty, price=entry_price, intent=intent)` for the trade row; on the gate path its
`entry_price` at L965 and L971 is the FIX-025-adjusted price (L905 to L914), not the sized one. The sizer's
`risk_amount` is read by no non-test code (the `t.risk_amount` hits in `ops_dashboard/backend/readers/db_reader.py`
are the `trades` column), although the risk engine's docstring says it uses it (RE2). Evidence:
`signals/signal_processor.py` lines above; `capital/risk_engine.py` L12 to L13, L182, L313, L316, L413, L523 to L540,
L564, L652, L737; `orders/order_placer.py` L905 to L914, L965 to L973 (A10's file, interface only).

**P02-S145** — FACT. The breakdown reaches the `trades` row through the placer and `orders/order_manager.py`, which
stores ten keys in ten columns (`tier_multiplier_mode`, `tier_weight_applied`, `perf_weight_applied`,
`flat_value_rs_used`, `qty_by_risk`, `qty_by_capital`, `qty_by_concentration`, `qty_by_flat`, `binding_constraint`,
`actual_position_value_rs`; NULL when a key is absent); migration v33 to v34 added these columns. Keys not stored:
`raw_qty`, `tier_multiplier`, `tiered_qty`, `tier_mult`, `perf_weight`, `rung_before_multiplier`. The whole dict
also goes into the P1 evidence record. Evidence: `orders/order_manager.py` L194, L210, L214 to L227, L256 to L259;
`orders/order_placer.py` L886, L1013; `core/migrations.py` L64 to L68; `core/evidence_contract.py` L117, L153 to
L157 (other topics' files; interface only).

**P02-S146** — INTERPRETATION. The stored `binding_constraint` is the sizer's `constraint.lower()` at success; when the
multiplier lowered the size (LOW or MEDIUM), it names the rung that bound the raw quantity, not the multiplier
(P02-S067), and `rung_before_multiplier` is not stored; the reduction can be read from `tier_weight_applied` and
`perf_weight_applied` on the same row. Evidence: `capital/position_sizer.py` L614, L784; `orders/order_manager.py`
L256 to L259.

**P02-S147** — FACT. On each path the price passed to `reserve` is the same value passed to the sizer (FCFS
`entry_price`, gate `entry_price`, retest `entry_est`). INTERPRETATION: the reservation's margin and the sizer's
margin rest on the same price and the same leverage map, so they differ by the fund manager's SL-M buffer only
(P02-S120). Evidence: `signals/signal_processor.py` L1112 to L1116 and L1329, L2108 to L2112 and L2159, L2455 to
L2456 and L2492.

**P02-S148** — FACT. On each path the sizing call comes before the in-flight increment and the `portfolio_lock`
block, and before any reservation exists: FCFS L1112 against L1302 and L1307 (inside `_admit_and_place`); gate L2108
against L2133 and L2138; retest L2455 against L2469 and L2474. INTERPRETATION: a sizing failure leaves nothing to
release; the snapshot timing is P02-S121. (The ordering itself is A06's.) Evidence: `signals/signal_processor.py`
lines cited.

**P02-S149** — INTERPRETATION. Because no call site passes `entry_offset_pct`, FIX-066's parameter has no effect in
the `main.py` build (P02-S054). Evidence: `signals/signal_processor.py` L1112 to L1121, L2108 to L2117, L2455 to
L2459; `capital/position_sizer.py` L263, L492.

**P02-S150** — FACT. (corrected at check) The allocator candidate's `margin_required` (from the sizing) is read by
A18's allocator for its deployment and cash checks (`signals/signal_processor.py` L1145 to L1146, L1643;
`allocation/portfolio_allocator.py` L186, L219, L229 to L230). The committed mode is
`portfolio_allocator.allocator_mode: "shadow"` with `enforce_scope: "v3_only"` (`config/system_config.yaml` L565 to
L566; loader default "off", `core/config_loader.py` L1325). At the committed files `main.py` constructs the allocator
(L3625 to L3631, L3633 to L3651), the FCFS path sends a payload-free copy of each sized candidate to `observe`
(`signals/signal_processor.py` L1161 to L1168), and its `margin_required` feeds the shadow regret simulation
(`_simulate`, `allocation/portfolio_allocator.py` L203 to L230) and the deployment rule (L186). The enforce hand-off
needs mode "enforce" and, under "v3_only", a strategy with `v3_playbook: true`; the only one, `pb01_breakout_retest`
(L67 of its file), is disabled. The allocator's production mode is UNKNOWN / NOT ESTABLISHED. Evidence: the lines
named (interface only).

## 7. Configuration keys read by this part, with code defaults

Committed values are from `config/system_config.yaml` at the baseline; the loader is `core/config_loader.py`
(`SystemConfig.capital` L1998, `SystemConfig.position_sizing` L1999). Production values are UNKNOWN / NOT
ESTABLISHED for every key (no production file examined).

**P02-S151** — FACT. Keys that reach the sizer, or that bound a value that does:

| Key (YAML line) | Committed value | Schema (loader lines): type, validation, schema default | Reaches the sizer | Constructor default | Code-effective value (`main.py` build, committed files) |
|---|---|---|---|---|---|
| `capital.leverage_map.INTRADAY` (L208) | 5.0 | required; finite; within `leverage_safety` (L307 to L315, L389 to L409) | `main.py` L2679, L2842 | none (map required; `.get(intent, 1.0)` for a missing intent) | 5.0 |
| `capital.leverage_map.COVER_ORDER` (L209) | 6.0 | as above | L2680 | as above | 6.0 (not reachable through the call sites, P02-S138) |
| `capital.leverage_map.DELIVERY` (L210) | 1.0 | as above, and pinned to exactly 1.0 (L317 to L327) | L2681 | as above | 1.0 |
| `capital.leverage_map.BRACKET_ORDER` (L211) | 5.0 | as above | L2682 | as above | 5.0 (not reachable through the call sites) |
| `capital.leverage_safety.min_allowed` (L213) | 1.0 | required; finite; at least 1.0 (L250 to L289) | no: bounds the map at load | n/a | load-time bound only |
| `capital.leverage_safety.max_allowed` (L214) | 10.0 | required; at least `min_allowed`; at most `ABSOLUTE_MAX_LEVERAGE` 20.0 (L229, L283 to L288) | no: bounds the map at load | n/a | load-time bound only |
| `position_sizing.enabled` (L220) | true | bool, default True (L479) | L2855 | True | true (ON) |
| `position_sizing.flat_value_rs` (L223, commented out) | absent | optional, default None (L480); required above 0 when `enabled` is false (L551 to L561) | L2856 | None | None |
| `position_sizing.risk_per_trade_pct` (L225) | 0.01 | required; 0 < x < 1 (L462, L515 to L520) | L2843 | none (required) | 0.01 |
| `position_sizing.max_concentration_pct` (L226) | 0.10 | required; 0 < x ≤ 1 (L463, L522 to L527) | L2844 | none (required) | 0.10 |
| `position_sizing.min_qty_threshold` (L227) | 1 | required; at least 1 (L464, L529 to L534) | L2845 | 1 | 1 |
| `position_sizing.lot_skew_rejection_threshold` (L228) | 0.25 | required; 0 < x ≤ 1 (L465, L536 to L541) | L2853 | 0.25 | 0.25 |
| `position_sizing.min_tick_size` (L229) | 0.05 | required; no range validator (L466) | **not passed** | 0.05 | 0.05 (the constructor default) |
| `position_sizing.max_single_order_qty` (L230) | 10000 | required; no range validator (L467) | **not passed** | 10000 | 10000 (the constructor default) |
| `position_sizing.max_position_value_pct` (L236) | 0.40 | required; 0 < x ≤ 1 (L474, L543 to L549) | L2854 | none (required, NI-5) | 0.40 |
| `position_sizing.tier_multipliers.HIGH`, `.MEDIUM`, `.LOW` (L238 to L240) | 1.0, 0.70, 0.50 | required bare floats, no bounds (L453 to L457) | L2846 to L2850 | None → 1.0, 0.7, 0.5 (L58 to L62) | 1.0, 0.70, 0.50 |
| `position_sizing.dynamic_by_winrate` (L241) | true | bool, default True (L476) | no (boot log only, `main.py` L2871) | n/a | no sizing effect |
| `position_sizing.min_multiplier` (L242) | 0.5 | float, default 0.5 (L477) | no (no runtime reader) | n/a | no sizing effect |
| `position_sizing.max_multiplier` (L243) | 2.0 | float, default 2.0 (L478) | no (read only by the auditor) | n/a | no sizing effect |
| `position_sizing.delivery_risk_per_trade_pct` (L253) | 0.01 | `Optional[float]`, no default; `None` rejected; 0 < x ≤ 1 (L497, L501 to L513) | L2860 | None | 0.01 |
| `position_sizing.delivery_max_concentration_pct` (L254) | 0.10 | as above (L498) | L2861 | None | 0.10 |
| `position_sizing.delivery_max_position_value_pct` (L259) | 0.40 | as above (L499) | L2862 | None | 0.40 |

Evidence: `config/system_config.yaml` L196 to L259; `core/config_loader.py` lines cited; `main.py` L2678 to L2683,
L2839 to L2863; `capital/position_sizer.py` L135 to L180.

**P02-S152** — FACT. Keys that shape the sizer's inputs without being sizer keys: `capital.intraday_bucket_pct`,
`capital.positional_bucket_pct` and `capital.conditional_allocation_enabled` (committed 0.70, 0.30, `false`; the
fund manager's buckets, section 4); per strategy, `intent` and `lot_size` (strategy files; A07 and A02); the master
switches `trade_type`, `delivery_enabled` and `force_intraday_only` (which intents trade, P02-S138). No per-strategy
sizing key exists: the strategy schema's comment records that the per-strategy `max_risk_pct` was deleted because
"the sizer always uses the global position_sizing .risk_per_trade_pct". Evidence: `config/system_config.yaml` L142,
L149, L155, L197 to L199; `strategies/schema.py` L121 to L126.

**P02-S153** — INTERPRETATION. Validation gaps at load for the sizer's inputs: `min_tick_size` and
`max_single_order_qty` have no range check (they do not reach the sizer anyway); the tier weights have no bound (the
sizer's own comment says the same, `capital/position_sizer.py` L556 to L557), so a negative weight would produce
`ZERO_MULTIPLIER`, a weight above 2 would be cut by the 2× clamp, and no validator rejects a non-finite weight
(P02-S102). The leverage map is fully validated (finite, within the safety bounds, DELIVERY pinned at 1.0).
Evidence: `core/config_loader.py` L235 to L247, L307 to L327, L389 to L409, L453 to L467.

**P02-S154** — FACT. One tier map serves both books: the sizer applies `self._tier_multipliers` to intraday and
positional entries alike, and only the three delivery percentages are per book; the leverage map is per intent; the
other thresholds (`min_qty_threshold`, `lot_skew_rejection_threshold`, `min_tick_size`, `max_single_order_qty`,
`flat_value_rs`) are shared. The auditor's comment states the same for the tier weights ("`tier_multipliers` is global
for both books (NI-19), so a delivery order is sized on delivery percentages but scaled by the intraday multiplier
ladder"). Evidence: `capital/position_sizer.py` L374 to L384, L542; `core/config_auditor.py` L475 to L478.

### 7.1 Constructor defaults against configured values (A02 K-08, V-33)

**P02-S155** — FACT. Comparison at the committed files:

| Parameter | Constructor default | Committed value | Passed by `main.py` | Value in effect |
|---|---|---|---|---|
| `risk_per_trade_pct`, `max_concentration_pct`, `max_position_value_pct` | none (required) | 0.01, 0.10, 0.40 | yes | configured |
| `min_qty_threshold` | 1 | 1 | yes | configured (equal) |
| `lot_skew_rejection_threshold` | 0.25 | 0.25 | yes | configured (equal) |
| `min_tick_size` | 0.05 | 0.05 | no | default (equal) |
| `max_single_order_qty` | 10000 | 10000 | no | default (equal) |
| `tier_multipliers` | None → 1.0, 0.7, 0.5 | 1.0, 0.70, 0.50 | yes | configured (equal) |
| `enabled` | True | true | yes | configured (equal) |
| `flat_value_rs` | None | absent (schema None) | yes | configured (equal) |
| `delivery_*` (three) | None | 0.01, 0.10, 0.40 | yes | configured |
| `broker_adapter` | None | no key | no | default (None) |

INTERPRETATION: every constructor default in effect equals the committed value; an edit of `min_tick_size` or
`max_single_order_qty` in the file would not reach the sizer (A02 K-08 records this). Evidence:
`capital/position_sizer.py` L135 to L180; `main.py` L2840 to L2863; `config/system_config.yaml` L220 to L259.

**P02-S156** — FACT. The auditor's stale-default guard (group F) has one sizer row,
`PositionSizer.max_position_value_pct`, which has no constructor default and is therefore reported as "required" at
PASS; the sizer's defaulted parameters (`min_qty_threshold`, `lot_skew_rejection_threshold`, `min_tick_size`,
`max_single_order_qty`, `enabled`, `flat_value_rs`, `tier_multipliers`) are not in the guard's registry (A02 V-33
records the guard's behaviour). Evidence: `core/config_auditor.py` L175 to L180, L593 to L669.

**P02-S157** — FACT. The auditor's C2 check mirrors the sizer's 2× clamp as `_SIZER_TIERED_QTY_HARD_CAP = 2.0` ("it
mirrors a literal in another file; if that clamp ever changes, this changes") and warns when
`max_position_value_pct <= max_concentration_pct × min(largest tier weight × max_multiplier, 2.0)`; C2d applies the
same test to the delivery pair. At the committed values: 0.10 × min(1.0 × 2.0, 2.0) = 0.20, below 0.40, so neither
warns (A02 V-27). Its comment adds that "perf_weight is still unwired ... which is why the effective ceiling is 1.0
in practice today". Evidence: `core/config_auditor.py` L392 to L413, L434 to L466, L468 to L494, L449 to L452.

**P02-S158** — INTERPRETATION. The 2× clamp in the sizer is a literal (`raw_qty * 2`), not a key; the key with the
same number, `position_sizing.max_multiplier` (2.0), has no sizing consumer, and the auditor uses it as a
performance-weight bound that the sizer never applies (A02 K-09). Evidence: `capital/position_sizer.py` L605;
`config/system_config.yaml` L243; `core/config_auditor.py` L410 to L413.

**P02-S159** — HISTORICAL. YAML comments on the delivery keys: "NOT a scaffold and NOT inert: the delivery (CNC) path
IS live and HAS traded"; "The values below are TODAY'S EFFECTIVE VALUES -- the same numbers delivery was already
inheriting -- so this change is behaviour-neutral by construction"; for the value cap, "MEASURED UNREACHABLE ... it
cannot bind on a delivery entry while the 70/30 split holds. It is set because the no-fallback contract admits no
absent key." INTERPRETATION: the arithmetic of P02-S109 agrees that the cap cannot bind (concentration keeps the
position value at 10 % of total capital or less); whether delivery entries traded is UNKNOWN / NOT ESTABLISHED
here. Evidence: `config/system_config.yaml` L244 to L259.

**P02-S160** — HISTORICAL. `config/scoring_weights.yaml` records that the scoring-side `tier_multipliers` block was
deleted (BUILD 1 #4): "Position-size tier weights are owned by system_config.position_sizing .tier_multipliers
(0.70/0.50); the sizer never read these (0.75/0.5)". FACT: at the baseline the sizer reads tier weights only from its
constructor argument. Evidence: `config/scoring_weights.yaml` L24 to L27; `capital/position_sizer.py` L187, L542.

**P02-S161** — FACT (pointers only; other topics' readers). (corrected at check) Other non-test readers of
`position_sizing` keys: `core/config_auditor.py` (A02), `scripts/preflight/checks/config_integrity.py` L225 and
`scripts/cron_officer.py` L508 (raw reads of the file; A02 K-48 records their `enabled` reads),
`scripts/system_manager.py` L221, `reports/daily_trade_review.py` L1209 (reads the `position_sizing` block; L1207 the
leverage map), and dashboard readers beyond those that A02 K-08 lists, all in `ops_dashboard/backend/services/`:
`capacity.py` L115 and L272 to L274, `config_view.py` L559, L637, L727 and L822 to L831, `controls.py` L165 and L219,
`operations.py` L30 and `audit.py` L77 (display and report readers, other topics' files). None of them changes what
the sizer receives. Evidence: `git grep` for `position_sizing` with the mandatory exclusions; A02 AUDIT, K-08 and
K-48.

## 8. Inherited items: the A09 side (facts only; IDs, owners, classifications, treatments and statuses unchanged)

Each item keeps its record in the earlier topic (D-44: "A09 records its own side only"). The statements named are
this part's facts on the sizer's side.

**P02-S162** — FACT. A01 M-28 (different fallbacks for an unknown product; A01 AUDIT M-28, ISSUE, owners A01 and the
site owners A09 to A13). Sizer side: `capital/position_sizer.py` does not read `PRODUCT_TO_INTENT` or any broker
product code (text search: "CNC" and "MIS" occur only in comments and one log text); it receives an intent, rejects
an unknown intent with `ValueError` (L328 to L331), and its only intent default is the leverage lookup's 1.0 for a
valid intent missing from the map (L388), which the `main.py` map never lacks (P02-S018, P02-S129). The A09 site that
M-28 names, `capital/fund_manager.py` L2066, belongs to parts P04 and P05. Statements: P02-S003, P02-S018, P02-S034,
P02-S086, P02-S129.

**P02-S163** — FACT. A02 V-27 (the auditor's C2 check: the position cap against the routine ceiling; A02 AUDIT
V-27, MATCH with a recorded conflict; "the sizer's clamp itself is A09's, mirrored as a constant"). Sizer side: the
clamp is the literal `max(1, min(tiered_qty, raw_qty * 2))` (L605), applied only in ON mode after the multiplier;
the auditor's `_SIZER_TIERED_QTY_HARD_CAP = 2.0` mirrors it; at the committed values the value cap cannot bind in
either book, with or without the clamp. Statements: P02-S063, P02-S066, P02-S109, P02-S157, P02-S158, P02-S159.

**P02-S164** — FACT. A02 V-33 (the auditor's stale-default guard; A02 AUDIT V-33, MATCH, owners A02 and A09 for the
constructors). Sizer side: `max_position_value_pct` has no constructor default (L154; NI-5 comment L139 to L146),
so the guard reports it as "required"; the guard does not cover the sizer's defaulted parameters; every default in
effect equals the committed value. Statements: P02-S013, P02-S014, P02-S155, P02-S156.

**P02-S165** — FACT. A02 K-06 (broker product codes compared as literals beside `product_map`; "the BRACKET_ORDER
leverage value"; A02 AUDIT K-06, ISSUE, owner A09 for the leverage map). Sizer side: the sizer receives the full
four-intent map and accepts BRACKET_ORDER and COVER_ORDER as valid intents (L49 to L51), but no call site can pass
either, because a strategy's intent is INTRADAY or DELIVERY; the committed BRACKET_ORDER value 5.0 (and COVER_ORDER
6.0) is therefore never used by the sizer. Statements: P02-S003, P02-S041, P02-S047, P02-S138, P02-S151.

**P02-S166** — FACT. A02 K-08 (four keys validated or configured but not passed; the constructor default applies;
A02 AUDIT K-08, ISSUE, owner A09 for `FundManager` and `PositionSizer`). Sizer side: `position_sizing.min_tick_size`
and `position_sizing.max_single_order_qty` are not passed by `main.py`; the constructor defaults 0.05 and 10000 apply
and equal the committed values; the schema requires both keys without range checks. (The fund manager's
`slm_margin_buffer_pct` is parts P04 and P05's.) Statements: P02-S125, P02-S151, P02-S153, P02-S155.

**P02-S167** — FACT. A02 K-09 (`dynamic_by_winrate`, `min_multiplier` and `max_multiplier` have no behavioural
effect; A02 AUDIT K-09, ISSUE, owner A09 for the sizer and allocator). Sizer side: the sizer applies `perf_weight`
through `max(0.0, perf_weight)` with no floor or cap of its own other than the 2× clamp on the quantity; the
processor always passes 1.0 because `perf_weights` is never supplied; the three keys never reach the sizer; the boot
print "x perf_weights" describes a weighting that does not occur. (The performance allocator is part P06's.)
Statements: P02-S061, P02-S063, P02-S066, P02-S131, P02-S136, P02-S151, P02-S158.

**P02-S168** — FACT. A04 RD-10 (`get_live_margin_pct`: a missing or zero `total` is returned, and cached for 300 s,
as a valid margin of 0.0; not reached in the `main.py` build; A04 AUDIT RD-10, ISSUE, "A09 for the sizer's conversion
and the sizing decision"). Sizer side: the conversion is `1.0 / margin_pct if margin_pct > 0 else 1.0`, so a 0.0
margin gives a leverage of 1.0, not the static value, with no fallback log; only an exception keeps the static value;
the live leverage has no bound; the branch is unreachable because `main.py` passes no adapter. Statements:
P02-S042, P02-S043, P02-S044, P02-S045, P02-S046.

**P02-S169** — FACT. A04 CS-07 (the live margin read has no wired caller, and the placer's 16388 invalidation always
clears an empty cache; A04 AUDIT CS-07, ISSUE, owners A09 for the sizer and A01 for the wiring). Sizer side: the
constructor's `broker_adapter` defaults to `None` and `main.py` does not pass it, while the adapter exists at that
point and is passed to the order placer "for margin cache invalidation"; the registry declares `sizer.live_margin`
expected-dormant; the static map decides every size. Statements: P02-S029, P02-S046, P02-S125, P02-S126.

**P02-S170** — FACT. A05 IN-09 (UNKNOWN: whether one rule was intended for a symbol missing from the cache; A05 AUDIT
IN-09; Open Issues Register A05-02 and A05-03, statuses unchanged). Sizer side: on a cache miss the sizer silently
keeps the passed lot size 1 (`except Exception: pass`, no log); the lookup runs on every call because every
strategy passes 1, which the sizer cannot tell from its default. Statements: P02-S030, P02-S031, P02-S032, P02-S099,
P02-S137.

**P02-S171** — FACT. A07 QS-01 (the 65-point ceiling holds only when no step times out: 78 on the default route and 72
on the V3 enforce route with timed-out steps; A07 AUDIT QS-01, ISSUE with a MATCH part; "the tier's sizing use is
A09's"). Sizer side: the tier is a validated string mapped to a weight; the sizer does not see the score. On the
default route a total of 65 to 78 is tiered MEDIUM by the screener and sized at 0.70, a total below 65 is LOW at
0.50, and no total reaches HIGH; on the V3 enforce route the re-scaled total is tiered with the V3 thresholds
(MEDIUM from 56; HIGH 75 not reached, A07 QS-01 and QS-05). Statements: P02-S003, P02-S034, P02-S061, P02-S139.

**P02-S172** — FACT. A07 QS-05 (the configured tier ladders cannot work as three tiers on the live route; A07 AUDIT
QS-05, ISSUE, owner A09 for "the tier's use in sizing"). Sizer side: at the committed weights the effective multiplier
is 0.5 for nearly every pass and 0.7 at MEDIUM; the HIGH weight 1.0 is not used; with the multiplier at most 1.0 the
2× clamp and the `MULTIPLIER` code cannot occur, the one-share floor matters only at a raw quantity of 1, and the
reported constraint names the rung, not the multiplier that lowered the size. Statements: P02-S066, P02-S067,
P02-S084, P02-S139, P02-S146.

**P02-S173** — FACT. Summary map:

| Inherited item | Earlier record (unchanged) | Statements in this part |
|---|---|---|
| A01 M-28 | A01 AUDIT M-28 | S003, S018, S034, S086, S129, S162 |
| A02 V-27 | A02 AUDIT V-27 | S063, S066, S109, S157, S158, S159, S163 |
| A02 V-33 | A02 AUDIT V-33 | S013, S014, S155, S156, S164 |
| A02 K-06 | A02 AUDIT K-06 | S003, S041, S047, S138, S151, S165 |
| A02 K-08 | A02 AUDIT K-08 | S125, S151, S153, S155, S166 |
| A02 K-09 | A02 AUDIT K-09 | S061, S063, S066, S131, S136, S151, S158, S167 |
| A04 RD-10 | A04 AUDIT RD-10 | S042 to S046, S168 |
| A04 CS-07 | A04 AUDIT CS-07 | S029, S046, S125, S126, S169 |
| A05 IN-09 | A05 AUDIT IN-09; OIR A05-02, A05-03 | S030 to S032, S099, S137, S170 |
| A07 QS-01 | A07 AUDIT QS-01 | S003, S034, S061, S139, S171 |
| A07 QS-05 | A07 AUDIT QS-05 | S066, S067, S084, S139, S146, S172 |

(Statement numbers abbreviated: S003 means P02-S003.) Evidence: the earlier records named; this part's statements.

## 9. UNKNOWNs and points for the AUDIT (no classification)

### 9.1 UNKNOWN / NOT ESTABLISHED

**P02-S174** — UNKNOWN / NOT ESTABLISHED. The production-effective value of every key in section 7, the production
capital level (which decides whether the input quantity guard is reachable, P02-S107), the instrument cache's lot
sizes for the traded symbols (which decide whether `REJECTED_LOT_SKEW` and `BELOW_MIN` are reachable, P02-S109), and
the production distribution of tiers, binding constraints and sizing rejects (the `trades` sizing columns and the
signal statuses would show it; not examined). Evidence: none examined (no production configuration, database or log
in scope).

**P02-S175** — UNKNOWN / NOT ESTABLISHED. Whether the live-margin branch ran in any deployed build (A04 RD-10 and
RD-11 record the same UNKNOWN); whether delivery entries were sized and traded (code and YAML comments say three CNC
entries or round trips, HISTORICAL, P02-S021, P02-S159); whether a sizer exception ever reached the `PLACEMENT_FAILED`
route (P02-S088); whether the allocator ran in shadow or enforce mode (P02-S150); how often the cache-miss fallback
was taken (A05 IN-09). Evidence: as cited.

**P02-S176** — UNKNOWN / NOT ESTABLISHED. The change history of the sizer's lines (when FIX-066, FIX-072, FIX-133,
M-C6, NI-5, BUG-NI17, BUG-NI18 and fix item 1 entered the code): the local clone is shallow, so only the dates
written in comments are available here (A04 CS-07 cites commit `23e47d7`, 16-May-2026, for FIX-072). Evidence:
`git rev-parse --is-shallow-repository` (true); `git log` (one commit).

### 9.2 Points for the AUDIT (not classified)

**P02-S177** — INTERPRETATION (point). Code-carried descriptions that the code does not match: the `constraint` list
in `SizingResult` (five of eleven values, P02-S008); `_calculate`'s "Raises" text for `sl_price == entry_price`
(P02-S025); "eight return sites" against nine (P02-S023); the docstring formula without the multiplier clamp, the
performance weight, the flat mode and the guards (P02-S024); the module's "no I/O" against the snapshot's database
read (P02-S122); PS1's "no broker calls" against the FIX-072 branch when an adapter is wired (P02-S042); the FIX-066
premise about the placer (P02-S054); the M-C6 comment's "2 lots" example of the floor (P02-S065); the BUG-NI17
comment's reachability figure (P02-S073); the risk engine's RE2 docstring on `risk_amount` (P02-S144, part P03's
file).

**P02-S178** — INTERPRETATION (point). The registry's `sizer.risk_bind` entry says the risk term "cannot bind for any
legal config (ratio >=2 structurally); acted>0 = the algebra changed". Arithmetic at the committed limits (plain
numbers, outside the legacy code): (a) when both the concentration and risk quantities floor to 0 (entry above 10 %
of total capital and stop distance above 1 % of it) the rung is reported `RISK` and the counter increments, on a
zero-size failure: capital 10,000, intraday availability 7,000, entry 7,000.00, 1.5 % stop (a committed `sl_pct`):
risk 0, capital 5, concentration 0, reported `RISK`; (b) at the delivery strategies' committed upper stop bound
(`sl_max_pct` 0.08) the continuous ratio is 1.25, not 2, and integer flooring can tie: capital 10,000, positional
availability 3,000, entry 800.00, stop 736.00: risk 1, capital 3, concentration 1, reported `RISK`, size 1;
(c) stops wider than the strategy bounds (gap buffer, retest structure stop, gate's stored prices) are part P01's
subject. Whether such signals reach the sizer in production is UNKNOWN. Evidence: `capital/position_sizer.py` L456
to L512; `config/expected_managers.yaml` L226 to L232; `config/strategies/*.yaml` (`sl_pct`, `sl_max_pct`).

**P02-S179** — INTERPRETATION (point). The tick guard is a strict float comparison with no tolerance: of 99,998 entry
prices on the 0.05 grid from 0.10 to 4,999.95, a stop exactly one tick (0.05) away computed as two two-decimal floats
gave a distance below 0.05 in 46,214 cases (arithmetic, plain Python), which the guard would reject as
`INVALID_SL_DISTANCE` although the distance is one tick. Whether the prices reaching the sizer lie on the tick grid,
and how far apart they can be, is part P01's subject (tick rounding). The floors have the same no-tolerance
character (P02-S083). Evidence: `capital/position_sizer.py` L424, L429, L457.

**P02-S180** — INTERPRETATION (point). The input quantity guard tests the risk rung alone, before the minimum, so it
can reject a signal whose order the concentration rung would have kept far below the cap (P02-S107); the output guard
cannot fire at the committed tier weights and a performance weight of 1.0 (P02-S073). Evidence:
`capital/position_sizer.py` L459 to L487, L641 to L684.

**P02-S181** — INTERPRETATION (point). The live-margin branch: unwired in the `main.py` build (A04 CS-07); a 0.0
margin becomes a leverage of 1.0 (A04 RD-10); the live leverage has no bound; the counter increments before the
value is checked; the except path does not restore the static value (P02-S042 to P02-S046). OPEN QUESTION: A04 CS-07's "Rama" field says STUDY question 14 bears on the treatment, "which margin source sizing should
use; A09's"; the A09 AUDIT may need to put it to Rama (OPEN FOR RAMA candidate). Evidence: A04 AUDIT, CS-07 and
RD-10; `capital/position_sizer.py` L386 to L423.

**P02-S182** — INTERPRETATION (point). Size reporting: the reported and stored binding constraint names the rung
even when the tier multiplier lowered the size (P02-S067, P02-S146); `rung_before_multiplier` and `effective_mult`
(on success) are not stored; three keys carry the same tier weight (P02-S081); the sizer's `risk_amount` has no
reader (P02-S144); in OFF mode the `BELOW_MIN` reason always names the flat value (P02-S098). Evidence: as cited.

**P02-S183** — INTERPRETATION (point). Silent or unlabelled paths: the cache miss keeps lot size 1 with no log
(A05 IN-09; P02-S030); the zero exits, `REJECTED_LOT_SKEW` and `BELOW_MIN` log nothing in the sizer (P02-S099); a
sizer `ValueError` (or a Python `ValueError`/`OverflowError` from a NaN or infinite input, P02-S100 to P02-S102) is
recorded by the caller as `PLACEMENT_FAILED`, while the M-4 comment in `_derive_prices` states "invalid derived
input is a rejection, not a placement failure" (A06's exception routing; P02-S088, P02-S089). OPEN
QUESTION: whether the sizer-side part of this belongs to A09's AUDIT or stays with A06 under D-44.
Evidence: as cited.

**P02-S184** — INTERPRETATION (point). Cross-part interfaces for parts P03 and P04: the capital rung uses the
unbuffered margin while `FundManager.reserve` adds the SL-M buffer (P02-S120); the snapshot is read outside
`portfolio_lock` and, in enforce mode, admitted later (P02-S121, P02-S148); the sizer and the fund manager hold
the same intent sets separately (P02-S118); the risk engine reads the sizer's `bucket` and `margin_required`
(P02-S144). Evidence: as cited.

**P02-S185** — INTERPRETATION (point). Inputs not guarded by the sizer or the loader: the constructor validates only
the flat-mode pair (P02-S017); the tier weights have no bound at load (P02-S153); `min_tick_size` and
`max_single_order_qty` have no range check (not passed anyway); `perf_weight` and `entry_offset_pct` are not checked
(P02-S035). In the `main.py` build these are reached only through configuration values. Evidence: as cited.

**P02-S186** — INTERPRETATION (point). Inert or unused elements: the FIX-066 parameter (never passed, P02-S149); the
COVER_ORDER and BRACKET_ORDER routes and leverage values (P02-S138); the performance weight (always 1.0, A02 K-09,
P02-S136); the flat mode (off at the committed files, P02-S070); the unused `field` import (P02-S002). Evidence: as
cited.

**P02-S187** — HISTORICAL (point). Comment claims recorded but not verified at runtime: "20 of 20" construction sites
(P02-S015); "three real CNC entries" (P02-S021); "Rs10,587" capital (P02-S073); the registry's line references to
code `297b587` (P02-S029); "the delivery (CNC) path IS live and HAS traded" (P02-S159). Evidence: as cited.

### 9.3 Statement count

**P02-S188** — FACT. This draft holds 188 numbered statements, P02-S001 to P02-S188: section 1, 29 (S001 to S029);
section 2, 56 (S030 to S085); section 3, 26 (S086 to S111); section 4, 11 (S112 to S122); section 5, 10 (S123 to
S132); section 6, 18 (S133 to S150); section 7, 11 (S151 to S161); section 8, 12 (S162 to S173); section 9, 15 (S174
to S188).

### 9.4 Statements added at check

The checker's omissions (O-01 to O-07), each added as a new statement numbered after the last (P02-S188 above
counts the draft's 188 statements; with these seven, the part holds 195, and with the two statements added in the independent check below, this file holds 197).

**P02-S189** — INTERPRETATION. (added at check, O-01) (code reading) The constructor comment "None of these can ENLARGE a position ... a wrong value rejects or shrinks,
it never sizes bigger than the three policy limits above allow" (`capital/position_sizer.py` L155 to L158) does not
hold for `tier_multipliers`: a weight above 1.0 (accepted at load, `core/config_loader.py` L453 to L457) lifts
`tiered_qty` above `raw_qty`, that is above the risk and concentration rungs, up to 2x `raw_qty` (L602 to L605); the
code's own BUG-NI18 comment says the multiplier can lift the size "ABOVE the tightest rung" (L606 to L607). Only the
value cap (40 % of total capital at the committed files, a rejection) still applies. Not reachable at the committed
weights (at most 1.0). Bears on P02-S014, P02-S153, P02-S177 and P02-S185.

**P02-S190** — FACT. (added at check, O-02) (interface; A10's and A06's files) The price sized is not always the price placed. On the gate path
`continue_from_gate` passes `release_ltp` to the placer (`signals/signal_processor.py` L2262), and the placer then
moves the entry (FIX-025, `orders/order_placer.py` L905 to L914): a BUY limit becomes `min(entry + buffer,
release_ltp)`, a SELL `max(entry - buffer, release_ltp)`, with the buffer in rupees (committed
`entry_gate.slippage_buffer: 2.0`, `config/system_config.yaml` L649; `main.py` L3074; constructor default 2.0,
`orders/order_placer.py` L579). The sizer and the reservation used the stored entry; the placer's trade-row
`risk_amount` and `margin_reserved` use the moved price (L965 to L973). The FCFS call passes no `release_ltp` (L1446
to L1460). On the retest path the sizer sizes on the estimate `entry_est` and the order is a MARKET entry (L2561).
INTERPRETATION: on the gate path a BUY can be placed up to Rs2.00 above the price whose margin was reserved, the kind
of gap that FIX-066's comment describes (P02-S054), which the parameter never covers because no call passes it. Bears
on P02-S054, P02-S120, P02-S144 and P02-S147.

**P02-S191** — INTERPRETATION. (added at check, O-03) (minor) Every `calculate` call mutates process-wide telemetry counters (L251, L396, L510), while the module
and class docstrings say "No state mutations, no side effects" (L7, L10) and "stateless beyond constructor arguments"
(L113). `EffectCounter.inc` takes no lock (P02-S028) and the processor runs up to five workers
(`signal_processor.worker_count: 5`, `config/system_config.yaml` L345), so concurrent increments rely on the
interpreter; whether any count is ever lost is UNKNOWN / NOT ESTABLISHED (telemetry accuracy only; sizing results
unaffected). Bears on P02-S028 and P02-S177.

**P02-S192** — INTERPRETATION. (added at check, O-04) (conditional; not reachable in the `main.py` build) With an adapter wired, the sizer would compute
`margin_per_share`, the capital rung and `margin_required` from the live leverage (L399 to L400, L493, L781), while
`FundManager.reserve` keeps the static map (`capital/fund_manager.py` L558, `required_margin` L267 to L268) and the
risk engine compares the bucket's availability with the sizer's `margin_required` (`capital/risk_engine.py` L536).
P02-S119's equality of formula and values holds only while the branch is unwired. Bears on P02-S119, P02-S181 and
P02-S184 (parts P03 and P04).

**P02-S193** — FACT. (added at check, O-05) (minor) `_calculate` defaults `score_tier` to "MEDIUM" (L261) with no log, so a caller that omitted the tier
would be sized at the MEDIUM weight silently. All three call sites pass a tier (`signals/signal_processor.py` L1118,
L2114, L2457), so the default is not used in the `main.py` build. Bears on P02-S024 and P02-S185.

**P02-S194** — FACT. (added at check, O-06) (interface; A08's file) An empty tier can reach the sizer on the retest path (`screening/retest_monitor.py`
L248, L363; nullable `retest_state.tier`, `core/schema.sql` L1324), and the sizer then raises `ValueError`, routed to
`PLACEMENT_FAILED`. Whether a stored row can lack a tier is UNKNOWN / NOT ESTABLISHED. Recorded also in the P02-S089
correction; bears on P02-S183.

**P02-S195** — FACT. (added at check, O-07) (minor) The P1 evidence record stores `binding_constraint` as `sizing.constraint`, upper case, on all three paths
(`signals/signal_processor.py` L1444, L2249, L2551), while the `trades` column `binding_constraint` holds the
breakdown's lower-case value (`capital/position_sizer.py` L784; `orders/order_manager.py` L258). The same name carries
two spellings in two stores. Bears on P02-S142, P02-S145 and P02-S182.

Added in the independent check (Claude, 01-Dec-2026): facts that the part's check noted on confirmed statements and that
no evidence statement held, each added as a new statement numbered after the last, marked "(added at check)" and naming
the statement it adds to.

**P02-S196** — FACT. (added at check) (interface, P01's subject; adds to P02-S037) On the retest path the bad-structure
reject runs before sizing (`signals/signal_processor.py` L2446-2452), so a wrong-side stop cannot reach the sizer there.

**P02-S197** — FACT. (added at check) (the tier route in force; adds to P02-S139) The default tier route is the one in
force at the committed files, since `v3_hardgate_mode` is "shadow" (`config/scoring_weights.yaml` L39;
`screening/secondary_screener.py` L96, L202, L310: only "enforce" changes the live tier).
