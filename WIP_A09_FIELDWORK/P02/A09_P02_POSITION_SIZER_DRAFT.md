# A09 P02 — THE POSITION SIZER — DRAFT (helper output, working material)

- **Status:** temporary fieldwork draft for Phase 1 topic A09, part P02 (D-44 working method). Not a project record;
  kept on the temporary branch `wip/a09-fieldwork` only. Written by the P02 DRAFT helper; to be checked statement by
  statement by the P02 checker and then by Claude (the lead). No project decision is made here.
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

---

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

**P02-S009** — FACT. A successful result can carry only `CAPITAL`, `RISK`, `CONCENTRATION`, `MULTIPLIER` or `FLAT`;
a failed result carries `INVALID_SL_DISTANCE`, `QTY_EXPLOSION_GUARD`, `CAPITAL`, `RISK` or `CONCENTRATION` (the early
exit when `raw_qty <= 0`), `ZERO_MULTIPLIER`, `REJECTED_LOT_SKEW`, `POSITION_VALUE_CAP` or `BELOW_MIN`. `CAPITAL`,
`RISK` and `CONCENTRATION` therefore occur both on success and on failure; only `success` tells them apart.
Evidence: `capital/position_sizer.py` L503 to L539, L613 to L615, L627 to L628, L800 to L809 and the failure returns
of P02-S006.

**P02-S010** — FACT. `breakdown` by return: `{}` on `INVALID_SL_DISTANCE` (L453); only `{"qty_by_risk": ...}` on the
input `QTY_EXPLOSION_GUARD` (L486); the five-key dict built at L515 to L521 on the `raw_qty <= 0` exit (L538); that
dict plus the mode keys on every later return (L566 to L573, L614 to L620, L629 to L636); and, on success only,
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

**P02-S015** — HISTORICAL. The "20 of 20" count is a measurement at the SHA of its comment and was not re-made here.
FACT (text search at the baseline, not checked by syntax tree): outside test files the only construction is
`main.py` L2840 (all arguments by keyword, section 5); the two other non-test matches for `PositionSizer(` are
docstring text (`capital/position_sizer.py` L12 and L116); 33 lines in test files contain `PositionSizer(` (test
files are not examined further in this part). Evidence: `git grep` for `PositionSizer\(` with the mandatory
exclusions.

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

<!-- END OF SECTION 1 -->
