# A09 P02 — THE POSITION SIZER — CHECK (checker helper output, working material)

- **Status:** temporary fieldwork check for Phase 1 topic A09, part P02 (D-44 working method). Not a project record;
  kept on the temporary branch `wip/a09-fieldwork` only. Written by the P02 CHECK helper, started 01-Dec-2026 12:47
  IST. No project decision is made here; ownership and classification are left to Claude (the lead).
- **Checked:** `P02/A09_P02_POSITION_SIZER_DRAFT.md`, statements P02-S001 to P02-S188 (the draft was not edited).
- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local
  read-only clone, shallow, one commit; confirmed with `git rev-parse HEAD`). Project records:
  `algocore_system`, branch `main`, read only (D-44; the A01 to A08 AUDITs and RECONCILED TOPIC RECORDS).
- **Method:** every statement was checked against the cited baseline lines with Read, grep, sed, awk and `git grep`
  (with the mandatory exclusions). No legacy file was run, imported, tested or installed; no endpoint was contacted.
  Worked numbers were re-derived by reading the code and by plain arithmetic (by hand or with plain Python numbers
  outside the legacy code, never by calling legacy code). Where a draft statement depends on executing legacy code,
  it is flagged (none found; see the point (a) notes).
- **Verdicts:** CONFIRMED (the statement and its evidence hold; minor notes may be added); CORRECTED (part of the
  statement is wrong or incomplete: the correct fact and the baseline lines are given); NOT SUPPORTED (the cited
  evidence does not support the statement). "Note" lines add precision without changing the verdict.

---

## Block 1 — P02-S001 to P02-S025

**P02-S001** — CONFIRMED. 822 lines (`wc -l`); docstring L1 to L33 with PS1 to PS13 (L10 to L25) and five "does
NOT do" bullets (L28 to L32), quotes exact (the first quote is an elided form of L5 to L7).

**P02-S002** — CONFIRMED. L36 to L43 as stated; `grep -n field` gives only L37 (the import) and L715 (comment "the
log field"). Note: L34 also holds `from __future__ import annotations`, not listed by the draft.

**P02-S003** — CONFIRMED. L49 to L62 exactly (`_VALID_SIDES` L56).

**P02-S004** — CONFIRMED. L69 to L101: `@dataclass(frozen=True)`, eight fields in that order, no defaults.

**P02-S005** — CONFIRMED. L71 to L93; quotes match (the "never mixed" fragment is from "they are never mixed",
L86; the ZERO_MULTIPLIER quote is elided from L88 to L90).

**P02-S006** — CONFIRMED. All eight failure returns (L441, L474, L530, L592, L669, L696, L738, L770) set
`success=False, qty=0, margin_required=0.0, risk_amount=0.0, bucket=bucket`; success L800 with L781 to L782.

**P02-S007** — CONFIRMED. L77, L492, L493, L781. The interpretation holds: the three call sites pass seven
positional arguments (symbol to lot_size) and `perf_weight` by keyword, so `entry_offset_pct` (eighth parameter,
L263) keeps 0.0 (`signals/signal_processor.py` L1112 to L1121, L2108 to L2117, L2455 to L2459).

**P02-S008** — CONFIRMED. `grep 'constraint="'` and `grep 'constraint = "'` give exactly the eleven values at the
lines stated (L447, L480, L675, L505, L507, L512, L598, L615, L628, L702, L744, L776); docstring list L80 to L90 has
five.

**P02-S009** — CORRECTED (minor wording). The lists of success and failure codes are right (the four post-multiplier
failure returns hard-code their constraint, L675, L702, L744, L776, so `MULTIPLIER` and `FLAT` occur only on
success). But "only `success` tells them apart" is too narrow: `qty` (0 on failure, at least 1 on success, L533 and
L802) and the reason text (the zero exit's "qty=0: {constraint} exhausted ...", L525 to L529, against the success
text, L788 to L798) also distinguish them. Correct fact: the `constraint` value alone does not distinguish success
from failure for CAPITAL, RISK and CONCENTRATION; `success` (or `qty`, or the reason) does. The callers test
`success` (`signals/signal_processor.py` L1127, L2123, L2464).

**P02-S010** — CONFIRMED. L453, L486, L515 to L521 with L538, L566 to L574, L614 to L620, L629 to L636, L784 to
L785. Note: the ZERO_MULTIPLIER return gets only L566 to L574 (it returns at L592 before L634 to L636), as the table
in P02-S080 shows.

**P02-S011** — CONFIRMED. Every return's reason is a non-empty f-string (L448 to L452, L481 to L485, L525 to L529,
L575 to L580, L676 to L682, L691 to L695, L745 to L750, L756 to L769, L788 to L798); docstring L91.

**P02-S012** — CONFIRMED. L112, L113, L119, L124 within L108 to L133.

**P02-S013** — CONFIRMED. L135 to L181, every parameter and default as stated.

**P02-S014** — CONFIRMED. Quotes at L139 to L141, L146, L149 to L153, L155 to L158. Note (see omission O-01): the
comment's claim "None of these can ENLARGE a position ... it never sizes bigger than the three policy limits above
allow" is recorded by the draft as a quotation only; the code contradicts it for `tier_multipliers` (a weight above
1.0 lifts `tiered_qty` above the risk and concentration rungs, up to 2x `raw_qty`, L602 to L605; the code's own
BUG-NI18 comment says so, L606 to L607).

**P02-S015** — CORRECTED. The HISTORICAL part and the conclusion hold (the only non-test code construction is
`main.py` L2840, all by keyword; 33 test-file lines contain `PositionSizer(`, confirmed by `git grep` with the
mandatory exclusions). But the non-test matches other than `main.py` L2840 are five, not two: the docstring lines
`capital/position_sizer.py` L12 and L116, and three documentation lines, `docs/audit/integrity_audit_2026.md` L953,
`docs/web_claude/01_module_instructions/module_16_position_sizer.txt` L33 and
`docs/web_claude/01_module_instructions/module_34_main.txt` L116 (text, not code). A search restricted to `*.py`
gives only L12, L116 and `main.py` L2840.

**P02-S016** — CONFIRMED. L182 to L209: all eighteen arguments stored; copies L183 and L187; handles L203 to L205.

**P02-S017** — CONFIRMED. L210 to L214 is the only check in L182 to L214. Note: the check runs after the three
telemetry handles are resolved (L203 to L205), so a constructor that raises has already marked the three units
constructed (`core/effect_telemetry.py` L113); not reachable in the `main.py` build at a configuration that loads
(P02-S130).

**P02-S018** — CONFIRMED. L187 (`or`), L520 and L542 (`.get(score_tier, 1.0)`), L388 and L409
(`.get(intent, 1.0)`); `main.py` L2678 to L2683 (four keys) and L2846 to L2850 (three keys). Note: a non-empty map
lacking MEDIUM or LOW would size that tier at 1.0, above its default weight (direct construction only).

**P02-S019** — CONFIRMED. L216 to L243; event name, extra keys, message and the docstring quote match.

**P02-S020** — CONFIRMED. L374 to L384; constructor comment L169 to L177 quoted correctly.

**P02-S021** — CONFIRMED. L361 to L373. Note: the code's words are "SILENTLY INHERITED" (L369); the draft quotes the
prefix "SILENTLY INHERIT".

**P02-S022** — CONFIRMED. L245 to L252.

**P02-S023** — CONFIRMED. L247 says "eight return sites"; `grep -n "return SizingResult("` gives nine, at L441, L474,
L530, L592, L669, L696, L738, L770, L800.

**P02-S024** — CONFIRMED. L254 to L285. Note: the docstring's Args list (L287 to L298) also omits `perf_weight`.

**P02-S025** — CONFIRMED. L291, L300 to L305, L429 to L454, L238 to L242. Note: the Raises text names "invalid
entry_price" but not an invalid `sl_price`, which also raises (L324 to L327).

<!-- END OF BLOCK 1 -->

---

## Block 2 — P02-S026 to P02-S050

**P02-S026** — CONFIRMED. `_warn` L813 to L822; `grep "_warn("` gives only L343 and L349 besides the definition;
NI-1 comment L814 to L820; the pinning test exists at `tests/unit/test_position_sizer.py` L565 (located by grep, not
run).

**P02-S027** — CONFIRMED. `core/logger.py` L266 to L274 returns `logging.getLogger(name)`; `core/logger.py` contains
no `setLoggerClass`, `setLogRecordFactory` or `makeRecord` (grep). The 29 extra names re-counted from L233 to L236,
L345 to L352, L405 to L409, L418 to L421, L434 to L438, L466 to L471, L585 to L589, L661 to L666, L728 to L735; none
is a standard LogRecord attribute. Note: `msg` also occurs as `_warn`'s parameter name (L813, L822), which is not an
extra key; the quoted string "msg" occurs only in the comments L228, L815 and L818.

**P02-S028** — CONFIRMED. `core/effect_telemetry.py` L102 to L114 (lock only in `handle`), L84 to L87 (`inc` is
`self.n += 1`, no lock); sizer L251, L510, L396.

**P02-S029** — CONFIRMED. `config/expected_managers.yaml` L4, L45 to L50, L226 to L232, L233 to L239 as quoted. A04
AUDIT CS-07 ("Intended behaviour and source") records that the registry's references "main.py:2428" and
"position_sizer.py:298-307" are to `297b587`.

**P02-S030** — CONFIRMED. L307 to L313; no log call in the `except`.

**P02-S031** — CORRECTED (minor precision). `lot_size(symbol)` returns `self.get_by_symbol(symbol).lot_size`
(`core/instrument_cache.py` L276), and `get_by_symbol` raises `InstrumentNotFoundError` on a miss (L230 to L235). But
the loader does not reject a single row: a row with a lot size below 1 raises `ConfigSchemaError` inside the row loop
(L164 to L170, loop L140 to L178; the per-row `try` at L141 to L156 wraps only the parsing), so the whole load fails.
The interpretation holds (a lot size from a loaded cache is an integer, L146, of at least 1). In `main.py` a failed
load leaves `instrument_cache` as `None` (P02-S128), and the sizer then keeps the passed lot size.

**P02-S032** — CONFIRMED. `git grep lot_size config/strategies/` gives `lot_size: 1` in all 16 files;
`strategies/schema.py` L126 (default 1) and L279 to L284 (validator, at least 1); sizer L309.

**P02-S033** — CONFIRMED. L309 to L313 precede L315 to L339.

**P02-S034** — CONFIRMED. L316, L320, L324, L328, L332, L336, in that order.

**P02-S035** — CONFIRMED (Python float semantics: `nan <= 0` and `inf <= 0` are false; a negative infinity fails
the `<= 0` checks and raises). `perf_weight` and `entry_offset_pct` are not checked anywhere in L307 to L339.

**P02-S036** — CONFIRMED. L341 to L353; PS10 at L21. Note: the WARNING is emitted only when a logger is set (L821).

**P02-S037** — CONFIRMED. L342, L348 (strict comparisons), L424, L429. Note (interface, P01's subject): on the
retest path the bad-structure reject runs before sizing (`signals/signal_processor.py` L2446 to L2452), so a
wrong-side stop cannot reach the sizer there.

**P02-S038** — CONFIRMED. L52 to L54, L356 to L359.

**P02-S039** — CONFIRMED. L456, L498 to L500, L722 use `total_capital`; L494 to L496 uses `avail`.

**P02-S040** — CONFIRMED. L374 to L384.

**P02-S041** — CONFIRMED. L52 to L54, L356, L381 to L384.

**P02-S042** — CONFIRMED. L386 to L423, each step and both quotes (L387, L413) as stated. Note: both log calls
also carry `symbol` and `intent`, and run only when a logger is set (L401, L414).

**P02-S043** — CONFIRMED. L399 (`margin_pct > 0` is false for 0, a negative value and NaN) to L400; no exception,
so no fallback log, but the INFO "position_sizer.live_margin_used" is still written with `live_leverage` 1.0
(L401 to L411). A04 AUDIT RD-10 records the cached 0.0 (300 s) as stated.

**P02-S044** — CONFIRMED. No bound on `live_leverage` in L389 to L423; `core/config_loader.py` L389 to L409 bounds
only the four configured map values (and L270 to L289 the bounds themselves).

**P02-S045** — CONFIRMED. L391, L396 (count before conversion), L399 (`None > 0` raises `TypeError` in Python 3),
L412 to L423 (the except path logs `fallback_leverage: leverage` without resetting it; only the INFO log call, L401
to L411, follows L400).

**P02-S046** — CONFIRMED. `main.py` L2840 to L2863 (no `broker_adapter`); sizer L166, L194, L389. A04 CS-07 and RD-10
record the same.

**P02-S047** — CONFIRMED. `main.py` L2678 to L2683; `config/system_config.yaml` L208 to L211 (5.0, 6.0, 1.0, 5.0). The
interpretation rests on `strategies/schema.py` L25 and L152 to L158 (intent INTRADAY or DELIVERY only).

**P02-S048** — CONFIRMED. L424.

**P02-S049** — CONFIRMED. L426 to L454; comment L427 to L428 quoted exactly. Note: the CRITICAL log needs a logger
(L430).

**P02-S050** — CONFIRMED. L456 to L457.

<!-- END OF BLOCK 2 -->

---

## Block 3 — P02-S051 to P02-S075

**P02-S051** — CONFIRMED. L459 to L487; the test (L461) uses `qty_by_risk` only, before `min()` at L503.

**P02-S052** — CONFIRMED. L489 to L496; comment L489 to L491 quoted exactly.

**P02-S053** — CONFIRMED. L498 to L500 divides by `entry_price`.

**P02-S054** — CONFIRMED. `git grep entry_offset_pct -- 'orders/*'` (mandatory exclusions) finds nothing; non-test
`.py` hits are only the sizer, `signals/signal_processor.py` L1759 to L1796 and `strategies/schema.py` L82, L244 to
L248; `_derive_prices` L1777 to L1784 applies the offset to the entry itself. Note (see omission O-02): the literal
premise (`entry_price * (1 + entry_offset_pct)`) is performed nowhere, but the order placer does place the gate
path's entry at a price other than the sized one (FIX-025, `orders/order_placer.py` L905 to L914; A10's file,
interface only).

**P02-S055** — CONFIRMED. L493 to L496 (`margin_per_share > 0` guard; a float division by an exact 0 raises
`ZeroDivisionError` before the guard); `core/config_loader.py` L270 to L289 (`min_allowed` at least 1.0) and L389 to
L409. The live branch cannot give 0 or a negative leverage either (L399 gives a positive value or 1.0).

**P02-S056** — CONFIRMED. L502 to L512.

**P02-S057** — CONFIRMED. With `qty_by_risk == qty_by_concentration < qty_by_capital` the first test fails and the
`elif` (L506) is true; a three-way tie meets the first test (L504).

**P02-S058** — CONFIRMED. L514 to L521.

**P02-S059** — CONFIRMED. L523 to L539; no log call.

**P02-S060** — CONFIRMED. L506 to L510 precede L523 to L539; `config/expected_managers.yaml` L231. Note: the same
increment also counts calls that then fail at `ZERO_MULTIPLIER`, `REJECTED_LOT_SKEW`, `POSITION_VALUE_CAP` or
`BELOW_MIN` (all after L510).

**P02-S061** — CONFIRMED. L541 to L545.

**P02-S062** — CONFIRMED. L546 to L601; quotes match (the "bare floats" quote spans L556 to L557, the "NOT reachable"
quote L561 to L563). Note: the comment's premise (the allocator's 0.5 floor) is moot in the `main.py` build, where
no performance weights reach the sizer (P02-S136); the WARNING needs a logger (L581).

**P02-S063** — CONFIRMED. L602 to L605.

**P02-S064** — CONFIRMED. L606 to L620; BUG-NI18 quote at L612.

**P02-S065** — CONFIRMED. Re-derived by plain arithmetic: floor(100 x 0.3) = 30 (the float product is exactly 30.0);
max(1, min(30, 200)) = 30; (30 // 50) x 50 = 0 (L639); 0 passes L656, skips L688 (`final_qty > 0` false), passes
L723, and fails L754 (0 < 50): `BELOW_MIN`. Comment L549 to L551.

**P02-S066** — CONFIRMED. `config/system_config.yaml` L238 to L240; with a multiplier m <= 1 and `raw_qty` >= 1,
max(1, min(floor(raw x m), 2 raw)) <= raw, so L613 is never true; at raw 1, floor(0.5) = floor(0.7) = 0 is lifted to
1, and at raw >= 2 the floored LOW or MEDIUM value is already >= 1. (The performance weight of 1.0 is checked at
P02-S136.)

**P02-S067** — CORRECTED. The first part holds: when the multiplier lowers the size, `constraint` keeps the rung
from L504 to L512 (only L613 to L615 re-points it, and only upwards), and `effective_mult` is recorded only on the
`ZERO_MULTIPLIER` route (L574). But "the reduction can be read only from `tier_weight_applied` and
`perf_weight_applied`" is wrong for the sizer's breakdown: it also records `raw_qty` (L519) and `tiered_qty` (L634),
whose difference shows the reduction directly, and the tier weight again under `tier_multiplier` (L520) and
`tier_mult` (L635); the success reason also shows the tier and its weight (L789). On the `trades` row (P02-S145)
`raw_qty` and `tiered_qty` are not stored, so there the reduction is visible only through the stored weights (and
`qty` against the stored `qty_by_*` columns).

**P02-S068** — CONFIRMED. L621 to L633; the comment quote is from L622 to L624.

**P02-S069** — CONFIRMED. L634 to L636.

**P02-S070** — CONFIRMED. `config/system_config.yaml` L220 (`enabled: true`) and L223 (`# flat_value_rs: 5000`,
commented out); `main.py` L2855 to L2856.

**P02-S071** — CONFIRMED. L638 to L639.

**P02-S072** — CONFIRMED. L641 to L684; quotes from L648 to L649 and L652 to L655.

**P02-S073** — CONFIRMED. Re-derived: 10,587 x 0.01 = 105.87; / 0.05 = 2,117.4; floor 2,117; 2 x 2,117 = 4,234;
2 x 2,117.4 = 4,234.8, which the comment rounds to 4,235. With m <= 1, `final_qty` <= `tiered_qty` <= `raw_qty` <=
`qty_by_risk` <= `max_single_order_qty` (L461), so L656 cannot be true. (With a 2x multiplier, 2 x floor(R x 0.01 /
0.05) first exceeds 10,000 at R = 25,005, consistent with the comment's "about Rs25,000".)

**P02-S074** — CONFIRMED. L686 to L705; no log call.

**P02-S075** — CONFIRMED. L707 to L752; quotes from L710 to L711 and L715 to L720.

<!-- END OF BLOCK 3 -->

---

## Block 4 — P02-S076 to P02-S100

**P02-S076** — CONFIRMED. L754 to L779; no log call.

**P02-S077** — CONFIRMED. L656, L688, L723, L754 in that order; comment L686 to L687.

**P02-S078** — CONFIRMED. L781 to L809; both reason formats as quoted; no log call.

**P02-S079** — CONFIRMED. L424, L781 to L782 (no rounding).

**P02-S080** — CONFIRMED. Each row re-checked against L453, L486, L515 to L521, L566 to L574, L614 to L620, L629
to L636, L784 to L785; the same dict object is passed to every return after L515.

**P02-S081** — CONFIRMED. L520, L617 and L635 (tier value, all `.get(score_tier, 1.0)` or `tier_mult` from L542);
L618 and L636 (performance weight); no `effective_mult` key outside L574.

**P02-S082** — CONFIRMED. Floors at L457, L495, L499, L602, L625; L639; no tick rounding in the file; outputs L781
to L782 unrounded; `round(perf_weight, 4)` at L568, L573, L618, L636 (keys `perf_weight_applied` and `perf_weight`)
and `round(..., 2)` at L785. (The reason strings format some values, for example `:.4f` at L449, which is not
rounding of a returned value.)

**P02-S083** — CONFIRMED (point (a): re-derived by plain arithmetic, no legacy code): 10.0 x (1 - 0.005) prints as
9.95 but is the double 9.9499999999999992894...; 10.0 minus it = 0.05000000000000071; 100.0 / 0.05000000000000071 =
1999.9999999999716; floor 1,999. The `_derive_prices` FIXED_PCT form `entry * (1 - sl_pct)` is its docstring (`signals/signal_processor.py`
L1763); its exact code is P01's subject, as the draft says.

**P02-S084** — CONFIRMED (point (a): re-derived). Intraday: risk floor(100 / 5) = 20; capital floor(7,000 / 100) = 70;
concentration floor(1,000 / 500) = 2; L504 false (70 > 20), L506 false (20 > 2), so `CONCENTRATION`; tiered
max(1, min(floor(2 x 0.5), 4)) = 1; final 1; value 500 <= 4,000; `margin_required` 100.0, `risk_amount` 5.0.
Positional: risk floor(100 / 10) = 10, capital floor(3,000 / 500) = 6, concentration 2, final 1, `margin_required`
500.0. All as stated.

**P02-S085** — CONFIRMED. Continuous algebra: risk qty <= concentration qty iff 0.01 T / d <= 0.10 T / E iff
d >= 0.10 E; capital qty <= concentration qty iff A x L / E <= 0.10 T / E iff A <= 0.10 T / L (2 % of T at L = 5.0,
10 % at L = 1.0). Note: ties go to `CAPITAL` (L504), so "at or below" rather than "below"; with flooring the
boundaries are approximate, as the draft says.

**P02-S086** — CONFIRMED. L315 to L339; the six messages are exact; no log call.

**P02-S087** — CONFIRMED. L226 to L242 (CRITICAL only when a logger is set, L227); L210 to L214.

**P02-S088** — CONFIRMED (point (b)). Code path re-traced: FCFS outer `try` L895, sizing `try` L1111 catches only
`BrokerError` (L1122), so a `ValueError` reaches `except Exception` L1233 and `update_signal_status(...,
"PLACEMENT_FAILED", str(exc))` L1238; gate: outer `try` L2033, sizing `try` L2107 (`except BrokerError` L2118), generic
handler L2340, status L2345; retest: outer `try` L2392, sizing `try` L2454 (`except BrokerError` L2460), generic
handler L2616, status L2620. No intermediate `except Exception` lies between the sizing `try` and the outer handler
on any path. `admit_prepared`'s generic handler (L1681 to L1683) is real but cannot receive a sizer exception: the
enforce path does not call the sizer (see point (c) at P02-S121). Ownership of the routing stays an open point
(D-44 P1: A06 keeps exception routing); not decided here.

**P02-S089** — CORRECTED (minor completeness). The listed facts hold: `side` conversion (L1035, L2104, L2436);
intent literal (`strategies/schema.py` L25, L152 to L158); screener tiers (`screening/quality_scorer.py` L122 to
L132; `screening/hard_gate.py` L197 to L203); `INVALID_DERIVED_PRICE` with the M-4 comment
(`signals/signal_processor.py` L1786 to L1798, comment L1787). But a non-positive price is not the only remaining
case: on the retest path the tier passes through the retest monitor, which rebuilds a parked candidate with
`tier=row.get("tier") or ""` (`screening/retest_monitor.py` L248) and builds it with `tier=tier or ""` (L363), and
the `retest_state.tier` column is nullable (`core/schema.sql` L1324); an empty tier given to the sizer
(`signals/signal_processor.py` L2444, L2457) raises `ValueError` at L332 to L335, routed to `PLACEMENT_FAILED`
(P02-S088). (The gate path's `gate_state.tier` is `NOT NULL`, `core/schema.sql` L791; `screening/entry_gate.py` L220.)
Whether a stored retest row can lack a tier is UNKNOWN / NOT ESTABLISHED (A08's and A03's files; interface only).

**P02-S090** — CONFIRMED. L429 to L454.

**P02-S091** — CONFIRMED. L461 to L487.

**P02-S092** — CONFIRMED. L523 to L539.

**P02-S093** — CONFIRMED. L565 to L601 (reason L575 to L580; WARNING L581 to L591 when a logger is set).

**P02-S094** — CONFIRMED. L656 to L684; same code string at L480 and L675.

**P02-S095** — CONFIRMED. L688 to L705.

**P02-S096** — CONFIRMED. L721 to L752.

**P02-S097** — CONFIRMED. L754 to L779; both reason texts as quoted.

**P02-S098** — CONFIRMED. L626 (`tiered_qty = min(raw_qty, qty_by_flat)`), L754 and L763 to L769: the OFF reason is
fixed text whatever the cause.

**P02-S099** — CONFIRMED. CRITICAL L231, L431, L463, L658, L725; WARNING L582, L415 and the PS10 `_warn` (L343,
L349, L822); INFO L402; no log at L524 to L539, L688 to L705, L754 to L779, L316 to L339, L312 to L313, L800 to L809.
Every log call is conditional on a logger being set.

**P02-S100** — CONFIRMED (Python semantics checked with plain numbers: `nan <= 0`, `nan < 0.05` are false;
`math.floor(nan)` raises `ValueError: cannot convert float NaN to integer`). L320 to L327, L342, L348, L424, L429,
L457. Note: the fund manager's snapshot is read (L357) before the raise.

<!-- END OF BLOCK 4 -->

---

## Block 5 — P02-S101 to P02-S125

**P02-S101** — CONFIRMED (plain arithmetic, no legacy code). Infinite entry with stop 495, capital 10,000,
availability 7,000, leverage 5: risk floor(100 / inf) = 0, capital floor(7,000 / inf) = 0, concentration
floor(1,000 / inf) = 0; L504 true, so `CAPITAL`; zero exit. Infinite stop with entry 500: risk 0, capital 70,
concentration 2; L504 false, L506 true, so `RISK`, and L510 increments.

**P02-S102** — CONFIRMED (plain Python: `max(0.0, nan)` is 0.0; `round(nan, 4)` is nan; `math.floor(inf)` raises
`OverflowError`; `nan <= 0` is false and `math.floor(nan)` raises `ValueError`). L545, L565, L568, L602.

**P02-S103** — CONFIRMED. L164 (default 0.05), L427 to L429 (`0 < 0` is false), L457 (division by an exact 0.0
raises `ZeroDivisionError`); `main.py` L2840 to L2863 does not pass `min_tick_size`.

**P02-S104** — CONFIRMED. Sizer L357 has no `try`; `capital/fund_manager.py` L1591 to L1613 (`with self._lock` L1596;
`self._store.get_daily_realized_net_pnl(today)` L1599).

**P02-S105** — CONFIRMED. L456 to L539 (non-positive total or availability gives `raw_qty <= 0`); L320 is the first
price comparison (`None <= 0` raises `TypeError`; checked with plain Python).

**P02-S106** — CONFIRMED. 0.01 x 5.00 = 0.05 and 0.05 / 0.003 = 16.67 (plain arithmetic); L429;
`config/system_config.yaml` L229; the committed `sl_min_pct` values are 0.003 (13 intraday files) and 0.005 (the 3
positional files).

**P02-S107** — CONFIRMED (plain arithmetic): 0.01 T / d > 10,000 iff d < T / 1,000,000; at d = 0.05, T = 50,000
gives exactly 10,000 (not rejected) and any larger T rejects; capital 100,000, entry 10.00, d 0.05: risk
floor(1,000 / 0.05) = 20,000 (> 10,000, rejected at L461) while concentration floor(10,000 / 10) = 1,000.

**P02-S108** — CONFIRMED. L456 to L539. Note: "CONCENTRATION 0" means the concentration quantity is 0; the reported
code is `CONCENTRATION` only when the capital and risk quantities are both positive (with the risk quantity also 0
the code is `RISK`, L506, as P02-S178 (a) shows; with the capital quantity 0 it is `CAPITAL`, L504).

**P02-S109** — CONFIRMED. With m <= 1, `final_qty` <= `raw_qty` <= floor(0.10 T / E), so `final_qty` x E <= 0.10 T,
below 0.40 T (L721 to L723), in both books (`config/system_config.yaml` L226, L236, L254, L259); with lot size 1 and
threshold 1, `tiered_qty` >= 1 (L605) gives `final_qty` >= 1 (L639, L754); `MULTIPLIER` needs m > 1 (L613) and `FLAT`
needs OFF mode (L628).

**P02-S110** — CONFIRMED. `signals/signal_processor.py` L1127 to L1128 and L1201; L2123 to L2124 and L2316 to L2318;
L2464 to L2465 and L2598 (also `admit_prepared` L1662 for an enforce candidate's later rejects, not a sizing code).

**P02-S111** — CONFIRMED. L389 to L423 (`except Exception` L412); the cache lookup is also inside `except Exception`
(L310 to L313); `get_snapshot` (`capital/fund_manager.py` L1591 to L1613) makes no broker call. Note: the conclusion
assumes the state store's `get_daily_realized_net_pnl` does not raise `BrokerError` (A03's store; not examined here).

**P02-S112** — CONFIRMED. `grep -n _fm capital/position_sizer.py` gives L182 and L357 only.

**P02-S113** — CONFIRMED. `capital/fund_manager.py` L207 to L222 (eleven fields; `@dataclass(frozen=True)` L207),
L1591 to L1613.

**P02-S114** — CONFIRMED. L356 to L359.

**P02-S115** — CORRECTED (citation). The pointers to L477, L478, L481, L1462 to L1467 and `_bucket_base` L2311 to L2335
are right. But "reservations and releases move it (for example L558 to L567)" cites the reservation's margin
computation and availability check, not the movement: the availability is reduced by `_bucket_deduct_avail`
(`capital/fund_manager.py` L2353 to L2357), called from `_apply_reserve` (L2153, call at L2175), and restored by
`_bucket_add_avail` (L2359 onwards).

**P02-S116** — CONFIRMED. `main.py` L2702 to L2708, L2718 to L2723; `config/system_config.yaml` L197 to L199.

**P02-S117** — CONFIRMED. L358 to L359, L456, L494 to L500, L722.

**P02-S118** — CONFIRMED. `capital/fund_manager.py` L100 to L101, L108 to L109, L2337 to L2342 (`_bucket_for_intent`,
used by `reserve` at L557).

**P02-S119** — CONFIRMED. `capital/fund_manager.py` L248 to L268 (module function, `.get(intent, 1.0)`), L497 to L519
(method); `main.py` L2728 and L2842 (the same dict object); the sizer copies it at L183.

**P02-S120** — CORRECTED (minor, interpretation scope). The facts hold (`capital/fund_manager.py` L557 to L567:
`base_margin` L558, buffer L562, total L563, test against the bucket's current availability L565 to L567;
`slm_margin_buffer_pct` committed 0.05, `config/system_config.yaml` L203, not passed, A02 K-08). But the failure case
is not limited to "the capital rung binds": with a multiplier of 1.0 any binding rung within about 5 % below the
capital rung gives the same result. Arithmetic (plain numbers): availability 2,000, margin per share 10, capital rung
200, concentration rung 199 (binding), weight 1.0: reservation 199 x 10 x 1.05 = 2,089.50 > 2,000. The LOW and MEDIUM
conclusion holds for every binding rung, because `raw_qty` <= the capital rung: 0.7 x 1.05 = 0.735 < 1, except when
the one-share floor lifts the quantity to 1 (1.05 x margin per share can exceed an availability between 1.0 and 1.05
margins).

**P02-S121** — CONFIRMED (point (c) confirmed from the sizer side). `self._sizer` is used only at
`signals/signal_processor.py` L1112, L2108 and L2455 (and stored at L203); the enforce hand-off puts the sized result
in the candidate's payload (L1150 to L1160, `_build_candidate` L1634 to L1638); `admit_prepared` (L1646 to L1660)
passes `sizing=p.sizing` to `_admit_and_place` and does not size again. `portfolio_lock` is the fund manager's RLock
(`capital/fund_manager.py` L427 to L443); taken at L1307, L2138, L2474 after sizing.

**P02-S122** — CONFIRMED. L23 to L32, L357 (before the tick guard at L429); `capital/fund_manager.py` L1599 (the
value goes into `daily_realized_pnl`, a field the sizer does not read).

**P02-S123** — CONFIRMED. `main.py` L54, L2839 to L2863.

**P02-S124** — CONFIRMED. Every row matches `main.py` L2678 to L2683 and L2839 to L2863; the cache is loaded from
`config_dir / "instruments.csv"` (L2441) and stays `None` on any exception (L2439, L2445 to L2449).

**P02-S125** — CONFIRMED. `main.py` L2840 to L2863; sizer L164 to L166; `core/config_loader.py` L466 to L467 (plain
required fields, no validator); `config/system_config.yaml` L229 to L230; A02 AUDIT K-08 ("Four keys validated or
configured but not passed") and A04 AUDIT RD-10 and CS-07 as cited.

<!-- END OF BLOCK 5 -->

---

## Block 6 — P02-S126 to P02-S150

**P02-S126** — CONFIRMED. `main.py` L2383 (the only construction of the adapter), L2455, L2833, L3081 (comment as
quoted). Note: the adapter is also passed at L2771 (paper-capital consistency check) and L4114 (market-open margin
sync).

**P02-S127** — CONFIRMED. `main.py` L2815 to L2825, L2831 to L2837, then L2839 to L2863; sizer L357.

**P02-S128** — CONFIRMED. `main.py` L2432 to L2449 (comment L2434 to L2438 names both blocking checks), L2852.

**P02-S129** — CONFIRMED. `main.py` L2678 to L2683, L2728, L2842, L2846 to L2850; sizer L183;
`core/config_loader.py` L292 to L327 (four required map fields), L453 to L457 (three required tier fields).

**P02-S130** — CONFIRMED. The construction sits at function-body level of `_main_locked` (`main.py` L2193), not
inside any `try`; `core/config_loader.py` L551 to L561; sizer L210 to L214. Note: the caller wraps
`_main_locked` in `try/finally` without `except` (`main.py` L2187 to L2190), so such an error would end the process
after releasing the instance lock.

**P02-S131** — CONFIRMED. `main.py` L2864 to L2879; A02 AUDIT K-09 records the "x perf_weights" print and the log.

**P02-S132** — CONFIRMED. `main.py` L3580; `signals/signal_processor.py` L138 (docstring), L161, L203; `git grep` for
`._sizer` and `position_sizer=` in non-test Python finds no other holder.

**P02-S133** — CONFIRMED. `git grep "sizer\.calculate("` (mandatory exclusions): the three sites plus the sizer's
docstring L130; other hits are documentation files under `docs/`, not code.

**P02-S134** — CONFIRMED. Every cell re-checked at L1028 to L1035, L1081 to L1106, L1112 to L1121, L2095 to L2104,
L2108 to L2117, L2435 to L2444, L2455 to L2459. Note: the FCFS re-anchor also needs `self._quote_fn` set and a
positive live price (L1082, L1092).

**P02-S135** — CONFIRMED. L1035, L2104, L2435 to L2436.

**P02-S136** — CONFIRMED. L192, L236, L1120, L2116, L2458; `main.py` L3575 to L3623 has no `perf_weights`; no other
non-test writer (git grep).

**P02-S137** — CONFIRMED. As P02-S032.

**P02-S138** — CONFIRMED. Re-counted from the 16 files: 15 enabled (12 INTRADAY, 3 DELIVERY), `pb01_breakout_retest`
(INTRADAY) disabled; `config/system_config.yaml` L142, L149, L155; `strategies/control.py` L67 to L110 (with these
switches both intents pass).

**P02-S139** — CONFIRMED. Scorer and hard-gate lines as cited; A07 AUDIT QS-05 and QS-01 say what the draft says
(QS-05: "MEDIUM only at 65 ... with timeouts up to 78, MEDIUM from 65 to 78, HIGH never"; QS-01: 65, 78 and 72).
Note: the default route is the one in force at the committed files, since `v3_hardgate_mode` is "shadow"
(`config/scoring_weights.yaml` L39; `screening/secondary_screener.py` L96, L202, L310: only "enforce" changes the
live tier).

**P02-S140** — CONFIRMED. L1122 to L1128, L2118 to L2124, L2460 to L2465.

**P02-S141** — CONFIRMED. L1136 to L1143 (`_build_v3_signal` takes no sizing), L1147 to L1160, L1161 to L1168, L1643,
L1179 to L1187, L1646 to L1659. Note: "otherwise" includes shadow mode, which falls through to the same fused
admission after `observe` (comment L1174: "OFF / shadow / enforce-out-of-scope"); at the committed files the
allocator runs in shadow mode (P02-S150).

**P02-S142** — CONFIRMED. L1307 to L1331, L1378, L1442 to L1444, L1446 to L1460 (qty L1449, breakdown L1458), L1557.
Note: the P1 record's `binding_constraint` is `sizing.constraint` as returned (upper case, for example
"CONCENTRATION", L1444), while the `trades` column `binding_constraint` is the breakdown's lower-case value (sizer
L784; `orders/order_manager.py` L258).

**P02-S143** — CONFIRMED. L2145 to L2148, L2481 to L2483; L2158 to L2161, L2491 to L2493; L2199, L2514 to L2517; L2247
to L2249, L2549 to L2551; L2251 to L2266, L2553 to L2562; L2303, L2591. Note: the gate placement also passes
`release_ltp` (L2262, FIX-025) and the retest placement is a MARKET entry (L2561); see omission O-02.

**P02-S144** — CORRECTED (minor count). `sizing_result.bucket` occurs seven times in `capital/risk_engine.py`, but two
are comments (L182, L313); the code reads are five (L316, L533, L539, L564, L652). The other counts hold:
`margin_required` 4 (L413, L536, L540, L737), `reason` 1 (L526), `success` 1 (L523). The rest holds: the placer's
recomputation (`orders/order_placer.py` L965 to L973); the RE2 docstring (`capital/risk_engine.py` L12 to L13); no
non-test code reads the sizer's `risk_amount` (the `t.risk_amount` hits in `ops_dashboard/backend/readers/db_reader.py`
are the `trades` column). Note: on the gate path the placer's `entry_price` at L965 and L971 is the FIX-025-adjusted
price (L905 to L914), not the sized one.

**P02-S145** — CONFIRMED. `orders/order_manager.py` L194, L210, L214 to L227, L256 to L259; `orders/order_placer.py`
L886, L1013; `core/migrations.py` L64 to L69; `core/evidence_contract.py` L117, L151 to L157; the P1 record write is
`signals/signal_processor.py` L1443 (and L2248, L2550).

**P02-S146** — CONFIRMED. L614, L784; `orders/order_manager.py` L256 to L259.

**P02-S147** — CONFIRMED. L1112 to L1116 with L1329; L2108 to L2112 with L2159; L2455 to L2456 with L2492. Note: the
reservation price equals the sized price, but the placed price can differ (gate FIX-025 adjustment; retest MARKET
entry); see omission O-02.

**P02-S148** — CONFIRMED. L1112 / L1302 / L1307; L2108 / L2133 / L2138; L2455 / L2469 / L2474.

**P02-S149** — CONFIRMED. As P02-S007 and P02-S054.

**P02-S150** — CORRECTED (incomplete). The cited facts hold (L1145 to L1146, L1643; `allocation/portfolio_allocator.py`
L186, L219, L229 to L230; `main.py` L3625 to L3631). But the committed mode is left out: `portfolio_allocator.
allocator_mode: "shadow"` and `enforce_scope: "v3_only"` (`config/system_config.yaml` L565 to L566; loader default
"off", `core/config_loader.py` L1325). At the committed files `main.py` constructs the allocator (L3633 to L3651),
the FCFS path sends a payload-free copy of each sized candidate to `observe` (`signals/signal_processor.py` L1161 to
L1168), and its `margin_required` feeds the shadow regret simulation (`_simulate`, `allocation/portfolio_allocator.py`
L203 to L230) and the deployment rule (L186). The enforce hand-off needs mode "enforce" and, under "v3_only", a
strategy with `v3_playbook: true`; the only one, `pb01_breakout_retest` (L67 of its file), is disabled. Production
mode UNKNOWN / NOT ESTABLISHED.

<!-- END OF BLOCK 6 -->

---

## Block 7 — P02-S151 to P02-S175

**P02-S151** — CONFIRMED. Every row re-checked: `config/system_config.yaml` L196 to L259 (values, and L223 commented
out); `core/config_loader.py` L229, L235 to L247, L250 to L289, L292 to L327, L389 to L409, L453 to L480, L497 to L561
(types, validators and defaults as stated); `SystemConfig.capital` L1998 and `.position_sizing` L1999; `main.py`
L2678 to L2683, L2839 to L2863; sizer L135 to L180, L58 to L62. Note: besides the boot log and the auditor, the
three performance-weight keys are also displayed by the dashboard (`ops_dashboard/backend/services/capacity.py` L272
to L274; `config_view.py` L825 to L831; A15's, no sizing effect), so "no runtime reader" and "read only by the
auditor" are true of the trading process only.

**P02-S152** — CONFIRMED. `config/system_config.yaml` L142, L149, L155, L197 to L199; `strategies/schema.py` L121 to
L126 (quote from L122 to L124).

**P02-S153** — CONFIRMED. `core/config_loader.py` L235 to L247, L307 to L327, L389 to L409, L453 to L467 (no validator
on the tier fields, `min_tick_size` or `max_single_order_qty`); sizer comment L556 to L557. Note (omission O-01): a
tier weight between 1.0 and 2.0 is also accepted and lifts `tiered_qty` above the binding rung (reported as
`MULTIPLIER`), up to 2x `raw_qty`.

**P02-S154** — CONFIRMED. L374 to L384, L542 (no bucket in the tier lookup); `core/config_auditor.py` L475 to L478
quoted exactly.

**P02-S155** — CONFIRMED. Table re-checked against sizer L135 to L180, `main.py` L2840 to L2863 and
`config/system_config.yaml` L220 to L259.

**P02-S156** — CONFIRMED. `core/config_auditor.py` L175 to L180 (one `PositionSizer` row, one `FundManager` row);
L593 to L669 (`required` outcome at `Severity.PASS`, L622, L633 to L634, L645 to L651). A02 AUDIT V-33 agrees.

**P02-S157** — CONFIRMED. `core/config_auditor.py` L392 to L398 (constant and the quoted M3 comment, L397), L401 to
L413, L434 to L466, L449 to L452 (quote), L468 to L494 (C2d). Arithmetic re-derived: max tier weight 1.0 x
`max_multiplier` 2.0 = 2.0, min(2.0, 2.0) = 2.0; 0.10 x 2.0 = 0.20 < 0.40 in both books, so neither check warns.

**P02-S158** — CONFIRMED. L605; `config/system_config.yaml` L243; `core/config_auditor.py` L412 (the auditor caps the
performance weight at `max_multiplier`, a bound the sizer does not apply, L545).

**P02-S159** — CONFIRMED. `config/system_config.yaml` L245, L251 to L252, L255 to L258 quoted correctly.

**P02-S160** — CONFIRMED. `config/scoring_weights.yaml` L24 to L27 quoted correctly; sizer L187, L542.

**P02-S161** — CORRECTED (incomplete list). The four named readers are right (`core/config_auditor.py`;
`scripts/preflight/checks/config_integrity.py` L225; `scripts/cron_officer.py` L508; `scripts/system_manager.py`
L221), and none changes what the sizer receives. But the list misses `reports/daily_trade_review.py` L1209 (reads
the `position_sizing` block; L1207 the leverage map), and the dashboard readers go beyond those A02 K-08 lists:
`ops_dashboard/backend/services/capacity.py` L115 and L272 to L274, `config_view.py` L559, L637, L727 and L822 to
L831, `controls.py` L165 and L219, `operations.py` L30, `audit.py` L77 (`git grep position_sizing` with the
mandatory exclusions; display and report readers, other topics' files).

**P02-S162** — CONFIRMED. Sizer: no `PRODUCT_TO_INTENT`; "CNC" only at L235 (log detail text), L362 and L372
(comments), "MIS" only at L363 (comment); L328 to L331, L388. A01 AUDIT M-28 (heading "Different fallbacks for an
unknown product"; ISSUE; Owner A01 and the sites' owners A09 to A13; the A09 site `capital/fund_manager.py` L2066,
confirmed at the baseline).

**P02-S163** — CONFIRMED. A02 AUDIT V-27 row: "MATCH with a recorded conflict"; "the sizer's clamp itself is A09's,
mirrored as a constant"; sizer L605.

**P02-S164** — CONFIRMED. A02 AUDIT V-33 row (MATCH; owners "A02; A09 (the constructors)"); sizer L154, L139 to L146.

**P02-S165** — CONFIRMED. A02 AUDIT K-06 (ISSUE; owner includes "A09 (leverage map)"); sizer L49 to L51. Note: K-06's
own reason that the BRACKET_ORDER value "can never apply" is the empty broker code (unsupported, PR3); the draft's
sizer-side reason (no strategy intent can be BRACKET_ORDER) is a second, consistent reason.

**P02-S166** — CONFIRMED. A02 AUDIT K-08 (ISSUE; owner includes "A09 (`FundManager`, `PositionSizer`)").

**P02-S167** — CONFIRMED. A02 AUDIT K-09 (ISSUE; owner includes "A09 (sizer, allocator)"); sizer L545, L605.

**P02-S168** — CONFIRMED. A04 AUDIT RD-10 (ISSUE; Owner "A04 (part RD); A09 for the sizer's conversion and the sizing
decision; part CS for the unwired consumer"); sizer L399, L412 to L423.

**P02-S169** — CONFIRMED. A04 AUDIT CS-07 (ISSUE). Note: its Owner field also names A10 (the invalidation before the
retry) and A04 (the read and its cache), besides A09 and A01.

**P02-S170** — CONFIRMED. A05 AUDIT IN-09 (UNKNOWN / NOT ESTABLISHED) names the sizer's silent fallback explicitly
("the position sizer keeps the passed lot size, `capital/position_sizer.py` L309 to L313"); Open Issues Register
A05-02 and A05-03 (IN-09 parts a and b) exist as cited.

**P02-S171** — CONFIRMED. A07 AUDIT QS-01 (ISSUE, with a MATCH part; "the tier's sizing use is A09's" in its severity
field; 65 / 78 on the default route, 56 / 72 on enforce, v3 HIGH 75 unreachable).

**P02-S172** — CONFIRMED. A07 AUDIT QS-05 (ISSUE; Owner includes "A09 (the tier's use in sizing)").

**P02-S173** — CONFIRMED. Every row matches the "Statements" lists of P02-S162 to P02-S172; the eleven items are those
the P02 brief names.

**P02-S174** — CONFIRMED (a statement of unknowns; nothing in scope establishes these values).

**P02-S175** — CONFIRMED. A04 RD-10 and RD-11 record the UNKNOWN as stated. Note: "three ... round trips" is the
loader's comment (`core/config_loader.py` L484 to L485), "three real CNC entries" the sizer's (L372); the YAML comment
says only "IS live and HAS traded" (`config/system_config.yaml` L245). For the allocator, the committed mode is
"shadow" (P02-S150).

<!-- END OF BLOCK 7 -->

---

## Block 8 — P02-S176 to P02-S188

**P02-S176** — CONFIRMED. `git rev-parse --is-shallow-repository` gives `true` and `git log --oneline` one commit;
A04 AUDIT CS-07 and RD-10 cite `23e47d7` (2026-05-16) for FIX-072.

**P02-S177** — CONFIRMED. Each item matches the statement it cites (P02-S008, S025, S023, S024, S122, S042, S054,
S065, S073, S144); PS1's "no broker calls" is at L7 and L10. Note: the list can take two more items from the
omissions below: the constructor's "None of these can ENLARGE a position" (O-01) and the "No state mutations, no
side effects" / "stateless" texts against the telemetry increments (O-03).

**P02-S178** — CONFIRMED (point (a): re-derived by reading and plain arithmetic, no legacy code). (a) entry 7,000.00,
1.5 % stop: distance 105.0; risk floor(100 / 105) = 0, capital floor(7,000 / 1,400) = 5, concentration
floor(1,000 / 7,000) = 0; L504 false, L506 true (0 <= 0): `RISK`, L510 increments, zero exit at L524. (b) entry
800.00, stop 736.00 (800 x 0.92 = 736.0 exactly in floats): distance 64.0; risk floor(1.5625) = 1, capital
floor(3,000 / 800) = 3, concentration floor(1.25) = 1; `RISK` by the tie at L506, L510 increments; LOW: max(1,
min(floor(0.5), 2)) = 1, final 1, success. Continuous ratio (0.01 / 0.10) x (800 / 64) = 1.25. The committed
`sl_pct` 0.015 (`first_pullback_*`) and `sl_max_pct` 0.08 (the three positional files) are as stated;
`config/expected_managers.yaml` L226 to L232.

**P02-S179** — CONFIRMED (point (a): re-derived by plain arithmetic, no legacy code): entries c / 100 for c = 10 to
499,995 in steps of 5 give 99,998 prices; with the stop at (c - 5) / 100 the float distance is below 0.05 in 46,214
cases (the same count with the stop at (c + 5) / 100). L424, L429, L457.

**P02-S180** — CONFIRMED. As P02-S107 and P02-S073.

**P02-S181** — CONFIRMED. As P02-S042 to P02-S046. A04 AUDIT CS-07's "Rama" field reads: "STUDY question 14 bears on
the treatment (which margin source sizing should use; A09's), not on this classification". The OPEN QUESTION is left
to the lead. See also O-04 (the basis split that a wired adapter would create).

**P02-S182** — CONFIRMED. As P02-S067 (with its correction: inside the breakdown `raw_qty` and `tiered_qty` show the
reduction; on the `trades` row they are not stored), P02-S146, P02-S081, P02-S144, P02-S098. See also O-07.

**P02-S183** — CONFIRMED (point (b)). The code path is confirmed at P02-S088 (no intermediate handler; `except
Exception` at `signals/signal_processor.py` L1233, L2340, L2616 writes `PLACEMENT_FAILED`); the M-4 comment is at
L1787. The OPEN QUESTION stays open and is not decided here: D-44 P1 gives A06 "exception routing", while D-44 P5 has
A09 study each A09-owned function's "failure routes and return or exception contract"; which of the two this point
falls under is for the lead (and, if needed, Rama). A further route to the same status is the empty retest tier
(P02-S089 correction; O-06).

**P02-S184** — CONFIRMED. As P02-S120 (with its scope correction), P02-S121, P02-S148, P02-S118, P02-S144.

**P02-S185** — CONFIRMED. As P02-S017, P02-S153, P02-S035. See also O-05 (the silent `score_tier` default).

**P02-S186** — CONFIRMED. As P02-S149, P02-S138, P02-S136, P02-S070, P02-S002.

**P02-S187** — CONFIRMED. As P02-S015, P02-S021, P02-S073, P02-S029, P02-S159.

**P02-S188** — CONFIRMED. `grep -c` finds 188 statement headers, none duplicated; the section counts (29, 56, 26, 11,
10, 18, 11, 12, 15) add up to 188.

<!-- END OF BLOCK 8 -->

---

## Omissions (in the P02 brief's scope, not in the draft)

**O-01** — INTERPRETATION (code reading). The constructor comment "None of these can ENLARGE a position ... a wrong
value rejects or shrinks, it never sizes bigger than the three policy limits above allow" (`capital/position_sizer.py`
L155 to L158) does not hold for `tier_multipliers`: a weight above 1.0 (accepted at load, `core/config_loader.py`
L453 to L457) lifts `tiered_qty` above `raw_qty`, that is above the risk and concentration rungs, up to 2x `raw_qty`
(L602 to L605); the code's own BUG-NI18 comment says the multiplier can lift the size "ABOVE the tightest rung"
(L606 to L607). Only the value cap (40 % of total capital at the committed files, a rejection) still applies. Not
reachable at the committed weights (at most 1.0). Bears on P02-S014, S153, S177, S185.

**O-02** — FACT (interface; A10's and A06's files). The price sized is not always the price placed. On the gate path
`continue_from_gate` passes `release_ltp` to the placer (`signals/signal_processor.py` L2262), and the placer then
moves the entry (FIX-025, `orders/order_placer.py` L905 to L914): a BUY limit becomes `min(entry + buffer,
release_ltp)`, a SELL `max(entry - buffer, release_ltp)`, with the buffer in rupees (committed
`entry_gate.slippage_buffer: 2.0`, `config/system_config.yaml` L649; `main.py` L3074; constructor default 2.0,
`orders/order_placer.py` L579). The sizer and the reservation used the stored entry; the placer's trade-row
`risk_amount` and `margin_reserved` use the moved price (L965 to L973). The FCFS call passes no `release_ltp`
(L1446 to L1460). On the retest path the sizer sizes on the estimate `entry_est` and the order is a MARKET entry
(L2561). INTERPRETATION: on the gate path a BUY can be placed up to Rs2.00 above the price whose margin was
reserved, the kind of gap that FIX-066's comment describes (P02-S054), which the parameter never covers because no
call passes it. Bears on P02-S054, S120, S144, S147.

**O-03** — INTERPRETATION (minor). Every `calculate` call mutates process-wide telemetry counters (L251, L396, L510),
while the module and class docstrings say "No state mutations, no side effects" (L7, L10) and "stateless beyond
constructor arguments" (L113). `EffectCounter.inc` takes no lock (P02-S028) and the processor runs up to five
workers (`signal_processor.worker_count: 5`, `config/system_config.yaml` L345), so concurrent increments rely on the
interpreter; whether any count is ever lost is UNKNOWN / NOT ESTABLISHED (telemetry accuracy only; sizing results
unaffected). Bears on P02-S028, S177.

**O-04** — INTERPRETATION (conditional; not reachable in the `main.py` build). With an adapter wired, the sizer would
compute `margin_per_share`, the capital rung and `margin_required` from the live leverage (L399 to L400, L493, L781),
while `FundManager.reserve` keeps the static map (`capital/fund_manager.py` L558, `required_margin` L267 to L268) and
the risk engine compares the bucket's availability with the sizer's `margin_required` (`capital/risk_engine.py`
L536). P02-S119's equality of formula and values holds only while the branch is unwired. Bears on P02-S119, S181,
S184 (parts P03 and P04).

**O-05** — FACT (minor). `_calculate` defaults `score_tier` to "MEDIUM" (L261) with no log, so a caller that omitted
the tier would be sized at the MEDIUM weight silently. All three call sites pass a tier (`signals/signal_processor.py`
L1118, L2114, L2457), so the default is not used in the `main.py` build. Bears on P02-S024, S185.

**O-06** — FACT (interface; A08's file). An empty tier can reach the sizer on the retest path (`screening/retest_monitor.py`
L248, L363; nullable `retest_state.tier`, `core/schema.sql` L1324), and the sizer then raises `ValueError` routed to
`PLACEMENT_FAILED`. Whether a stored row can lack a tier is UNKNOWN / NOT ESTABLISHED. Recorded as the P02-S089
correction; bears on P02-S183.

**O-07** — FACT (minor). The P1 evidence record stores `binding_constraint` as `sizing.constraint`, upper case, on all
three paths (`signals/signal_processor.py` L1444, L2249, L2551), while the `trades` column `binding_constraint` holds
the breakdown's lower-case value (`capital/position_sizer.py` L784; `orders/order_manager.py` L258). The same name
carries two spellings in two stores. Bears on P02-S142, S145, S182.

(Also recorded as corrections rather than omissions: the committed allocator mode "shadow", P02-S150; the further
readers of `position_sizing`, P02-S161.)

---

## Notes on the drafter's points (a) to (d)

- **(a) Worked numbers.** Re-derived by reading and plain arithmetic (by hand, or plain Python numbers in a scratch
  directory outside the legacy clone): P02-S065, S073, S083, S084, S085, S101, S106, S107, S157, S178 (both
  examples) and S179 (46,214 of 99,998, exactly). All hold. One extra example was added at P02-S120. No draft
  statement depends on running legacy code: the one test mentioned (P02-S026) is cited by location and was not run,
  and the Python behaviours cited (NaN, infinity, `None` comparisons, `max(0.0, nan)`) are language behaviour, checked
  with plain numbers.
- **(b) P02-S183.** Code path confirmed (P02-S088): a sizer `ValueError` leaves the sizing `try` (which catches only
  `BrokerError`) and is written `PLACEMENT_FAILED` by each path's outer `except Exception`. The ownership question is
  kept open and not decided (D-44 P1 and P5 quoted at P02-S183).
- **(c) Enforce path.** Confirmed from the sizer side (P02-S121): `self._sizer.calculate` is called only at L1112, L2108
  and L2455; `admit_prepared` passes the payload's `sizing` to `_admit_and_place` and sizes nothing. At the committed
  files the enforce hand-off is not taken (allocator "shadow"; scope "v3_only" with its only playbook strategy
  disabled; P02-S150).
- **(d) Interface only.** P02-S123 to P02-S150 describe what is passed, from which key, and how the result is read. They
  classify nothing in A01's or A06's files: ordering, exception routing, allocator logic and statuses are marked as the
  owners' (P02-S088, S110, S141, S148, S150). The one judgement on `main.py` wiring (P02-S126, INTERPRETATION) states
  only that the adapter existed when the sizer was built, and follows A04 CS-07.

---

## Totals

| Verdict | Count | Statements |
|---|---|---|
| CONFIRMED | 178 | all statements not listed below (several with notes) |
| CORRECTED | 10 | P02-S009, S015, S031, S067, S089, S115, S120, S144, S150, S161 |
| NOT SUPPORTED | 0 | none |
| **Total checked** | **188** | P02-S001 to P02-S188 |

Omissions: 7 (O-01 to O-07). Substantive corrections: P02-S150 (committed allocator mode "shadow" left out), P02-S089
(an empty retest tier is a further route to a sizer `ValueError`), P02-S120 (the buffered-reservation failure is not
limited to a binding capital rung), P02-S067 (the reduction can be read in the breakdown from `raw_qty` and
`tiered_qty`), P02-S161 (incomplete list of readers). Minor ones: P02-S009 (wording), S015 (three `docs/` matches),
S031 (a bad row fails the whole load), S115 (citation), S144 (two of the seven `bucket` hits are comments).

<!-- END OF CHECK -->
