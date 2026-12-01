# A09 P01 — Price derivation and price math — CHECK

Helper working file under the D-44 working method; not a project record. The checker's statement-by-statement check of
`A09_P01_PRICE_DERIVATION_AND_PRICE_MATH_DRAFT.md` (P01-S001 to P01-S157). The draft is not edited.

| Field | Entry |
|---|---|
| Part and role | P01 (price derivation and price math); CHECK helper. Claude assembles and checks. |
| Draft checked | `A09_P01_PRICE_DERIVATION_AND_PRICE_MATH_DRAFT.md`, statements P01-S001 to P01-S157 (draft complete at 01-Dec-2026 12:41 IST, per the progress log). |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (HEAD of the local read-only clone confirmed; working tree clean). Read with Read, grep, `git grep` (mandatory exclusions) and sed only; nothing run, imported, tested or installed; no endpoint contacted. |
| Records read | Decision Register D-44; Master System Investigation Index (owners); A01 AUDIT C36d; A02 AUDIT T-07, T-11, T-12, T-14 (handoff rows), K-22 and A02 RECONCILED TOPIC RECORD section 18.1; A04 AUDIT CG-12, CS-10, OA-36, OA-37; A05 AUDIT XC-04; A06 AUDIT WA-07, EV-07; A07 AUDIT HG-06, HG-07, HG-26, HG-28, RP-09, RP-16, RP-18, EG-01, EG-24; A08 AUDIT RT-32 and A08 RECONCILED TOPIC RECORD (A08-29, A08-AP-44); Open Issues Register A02-03, A06-09. All read only. |
| Started | 01-Dec-2026 13:00 IST |

## 0. Method and verdict key

- **CONFIRMED**: every fact, quotation and line reference was re-read at the cited lines (and the cited record where one
  is cited) and holds; faithful paraphrase is accepted. A "Note" adds precision without changing the statement.
- **CORRECTED**: a fact, quotation, line reference or example is wrong or misleading; the correct fact and the baseline
  lines are given. Tagged (minor) where the substance of the statement survives, (substantive) where a stated fact is
  wrong in content.
- **NOT SUPPORTED**: the cited evidence does not support the statement and no other evidence was found.
- Arithmetic: every numeric INTERPRETATION example was recomputed from the cited lines by hand arithmetic, with Python
  used only as a calculator for IEEE float and `decimal` arithmetic (expressions typed inline, `python3 -I`, run from
  `/tmp`; no file written; nothing from the legacy clone imported or run). This is arithmetic, not runtime evidence.
- Paths are repository-relative at the baseline; "Lx" without a path means the file named in the statement.

## 1. Verdicts per statement

### Block 1: P01-S001 to P01-S025 (section 1.1 to 1.8)

- **P01-S001** | CONFIRMED | 377 lines; imports L17 (`__future__.annotations`), L19 (`dataclass`), L20 (`ROUND_CEILING`,
  `ROUND_FLOOR`, `ROUND_HALF_UP`, `Decimal`); no I/O, configuration read, logging or project import anywhere in L1-377.
- **P01-S002** | CONFIRMED | Constants at L27, L124, L159, L256; functions at L30-57, L60-76, L79-81, L84-97, L100-116,
  L127-153, L162-217, L220-252, L284-377; `ClampResult` decorator L259, class L260-281.
- **P01-S003** | CONFIRMED | Docstring L1-15 quoted correctly ("Single source of truth ...", FIX-004, the LONG/SHORT
  and BUY/SELL convention, "Both are accepted; BUY is mapped to LONG, SELL to SHORT.").
- **P01-S004** | CONFIRMED | L27 `DEFAULT_TICK = 0.05`; comment L23-26 as paraphrased (the comment reads "a handful
  (and FNO/index instruments) use 0.01/0.10/0.50/1.0/5.0"; the paraphrase is faithful).
- **P01-S005** | CONFIRMED | Default tick at L30, L131, L166, L224, L292.
- **P01-S006** | CONFIRMED | `orders/eod_squareoff.py` L1542-1544 and `orders/order_reconciler.py` L2323-2325 pass
  `DEFAULT_TICK` explicitly; `orders/order_protocol_limit.py` L375-379 (`calc_sl_limit_price`) and L324-327, L346-349,
  L560-563 (`clamp_exit_into_band`) and `orders/order_reconciler.py` L3297, L3314 pass no tick. Owners A10 and A12
  (index entries A10, A12).
- **P01-S007** | CONFIRMED | Signature L30 exact; L46-47 `if tick <= 0: return round(price, 2)`.
- **P01-S008** | CONFIRMED | Docstring L43-44 quoted correctly; A04 AUDIT CG-12 ("Actual behaviour", FACT) records the
  cache's load-time rejection of a non-positive tick (`core/instrument_cache.py` L171-177) and that every tick source
  returns a positive value.
- **P01-S009** | CONFIRMED | L48-57 exactly as stated.
- **P01-S010** | CONFIRMED | L50-55: exact, case-sensitive comparison; no validation. Arithmetic: 100.01 / 0.05 = 2000.2;
  ROUND_HALF_UP gives 2000, so 100.0 for "UP"; ROUND_CEILING gives 2001, so 100.05 for "up".
- **P01-S011** | CONFIRMED | No validation and no "Raises" in the docstring (L31-45). Python `decimal` semantics
  (checked by calculator): a quiet NaN propagates through the division and `quantize`, giving NaN; `quantize` of an
  infinity raises `decimal.InvalidOperation`, which is a subclass of `ArithmeticError`, not of `ValueError`; ROUND_CEILING
  and ROUND_FLOOR round towards plus and minus infinity.
- **P01-S012** | CORRECTED (minor: the example does not show the stated cause) | The result holds: 100.025 gives 100.05
  (`Decimal("100.025") / Decimal("0.05")` = 2000.5, ROUND_HALF_UP gives 2001). The stated cause does not follow from this
  example: the binary value of the float 100.025 is 100.0250000000000056843..., above the midpoint, so rounding on the
  binary value would also give 100.05. The FACT that the decision is taken on `str(price)` (L48) holds; a value that
  shows it: 100.175 (binary value 100.1749999999999971578...) gives 100.2 through `str()` (2003.5 rounded half up to
  2004), while half-up rounding on the binary value would give 100.15. Baseline lines: L48, L55-56.
- **P01-S013** | CONFIRMED | Docstring L34-36 quoted correctly; A04 CG-12's owner cell reads "A04 (the slippage module's
  helpers and the adapter's `_resolve_tick`); A09 (`orders/price_math.py`); A10 and A11 ...; A12 ..."; its INTERPRETATION
  (identical for positive ticks; different for a zero or negative tick and an unknown mode; no difference reachable at the
  baseline) is stated as the draft says.
- **P01-S014** | CORRECTED (minor: wording conflicts with P01-S011) | Correct fact: the function contains no `raise`
  statement (L30-57), but its own calls can raise: `quantize` at L56 raises `decimal.InvalidOperation` for an infinite
  price (P01-S011), and the comparison at L46 raises `TypeError` for a `None` tick. Return contract: a float otherwise.
  The caller lists are CONFIRMED: in-file L150, L152, L210, L213, L249, L251, L343-345, L349-351; outside
  `orders/breakeven_manager.py` L280, `orders/cnc_gtt.py` L115-116, `orders/structure_exit_manager.py` L529, each
  `mode="nearest"`.
- **P01-S015** | CONFIRMED | L60-64, L73-76 as stated. Note: the quoted signature omits the annotations `price: float`
  and `default_rs: float` (L61, L63); names, order and return type are exact.
- **P01-S016** | CONFIRMED | Docstring L65-71 quoted correctly. Arithmetic: sorted tiers (100, 1), (200, 2); 100 < 100 is
  false, 100 < 200 is true, so 2.
- **P01-S017** | CORRECTED (minor: where a malformed tier raises) | No validation: CONFIRMED (L73-76); a NaN price matches
  no tier and returns `default_rs`: CONFIRMED (every `nan < x` is false). Correct fact for the second INTERPRETATION: a
  tier entry that is not subscriptable, or an empty tuple, raises in the sort key at L73 (`t[0]`: `TypeError` or
  `IndexError`) before any unpacking; only a sequence of a length other than 2 raises (`ValueError`) on the unpacking at
  L73.
- **P01-S018** | CORRECTED (minor: line) | One non-test caller, `orders/order_placer.py` L356 inside
  `_compute_slippage_tolerance` (L325), "flat_tiers" branch (L355-356): CONFIRMED. Correct line: the cap
  `return min(tol, cfg.hard_max_slippage_rs), sl_dist` is at L361 (L362 is blank); evidence range L325, L355-361.
- **P01-S019** | CONFIRMED | L79-81; no strip; `None` raises `AttributeError`; in-file users L95, L114, L333; no non-test
  file imports `_is_long` from this module (grep); `screening/hard_gate.py` L236-237 strips (`str(side).strip().upper()`),
  as A07 HG-06 point (e) records. Note: other private side parsers exist outside A09 (see section 3, O-08).
- **P01-S020** | CONFIRMED | L84-97; no validation, rounding or bounds; the INTERPRETATION follows from the formula.
- **P01-S021** | CONFIRMED | Only `orders/shadow_tracker.py` L830 (grep); `signals/signal_processor.py` L1836-1839 is the
  same formula inline.
- **P01-S022** | CONFIRMED | L100-116; INTERPRETATION follows from `abs()` at L113.
- **P01-S023** | CONFIRMED | `orders/order_placer.py` L2715 (in `retry_tgt_for_trade`, L2660), L2872
  (`_place_limit_triple_exits`, L2825), L3166 (`_place_co_tgt_exit`, L3128), L3565 with the local import L3564
  (`_retry_limit_triple_exits`, L3491), L4389 (`_compute_tgt`, L4387); `orders/shadow_tracker.py` L330
  (`_on_position_closed`, L269) and L855 (`_derive_sl_tgt_from_strategy`, L813); `_derive_target` writes the formula
  inline (`signals/signal_processor.py` L1930-1936).
- **P01-S024** | CONFIRMED | L124 and comment L119-123 quoted correctly.
- **P01-S025** | CONFIRMED | L127-153: `(exit_side or "").upper()` at L144; checks in the order LTP (L145), buffer (L147),
  side (L149-153); directional modes as stated.

### Block 2: P01-S026 to P01-S050 (sections 1.8 to 1.13)

- **P01-S026** | CONFIRMED | No upper bound or result check (L141-153); the "Raises" text (L141-142) names the side and
  the LTP only, while L147-148 also refuses a negative buffer. Loader cap for `capital.emergency_exit_buffer_pct`:
  `core/config_loader.py` L374-380 (`v < 0 or v >= 0.10` refused). Arithmetic: SELL with buffer 1 gives
  `round_to_tick(0, ...)` = 0.0; NaN LTP passes `ltp <= 0` (false) and returns NaN; an infinite LTP reaches `quantize` and
  raises `decimal.InvalidOperation`. Note: a further sub-tick case is not recorded (section 3, O-01).
- **P01-S027** | CORRECTED (minor: one caller's fallback misstated) | The six callers, their enclosing functions and buffer
  and tick sources are CONFIRMED: `orders/eod_squareoff.py` L1542-1544 (`_place_marketable_limit_exit`, L1516);
  `orders/order_placer.py` L3904-3906 (`_emergency_market_exit`, L3860; `self._emergency_exit_buffer_pct`, `_tick_for`
  L3902); `orders/order_reconciler.py` L2323-2325 (`_flatten_broker_position`, L2243); `orders/sl_breach_monitor.py`
  L214-216 (`_fire_emergency_exit`, L161); `orders/structure_exit_manager.py` L438 (`_flatten_one`, L412);
  `scripts/t2_cnc_gtt_realtest.py` L265, L274-275. Correct fact: "Each caller uses MARKET when it has no positive LTP" is
  wrong for the A19 script, which raises `RuntimeError` ("NO MARKET fallback") on a quote failure or a non-positive LTP
  (L266-273; docstring L41-42 and L263-264). The other five use MARKET with price 0.0: `orders/eod_squareoff.py`
  L1546-1548, `orders/order_placer.py` L3908-3910, `orders/order_reconciler.py` L2327-2329, `orders/sl_breach_monitor.py`
  L218-220, `orders/structure_exit_manager.py` L440-442.
- **P01-S028** | CONFIRMED | `capital/kill_switch.py` L1366-1383: MARKET with price 0.0 without an LTP (L1378-1379);
  `ltp * (1.0 - buf)` for exact "SELL" (L1381-1382), `ltp * (1.0 + buf)` otherwise (L1383); no rounding; docstring
  L1370-1372 says the adapter snaps; no import of `orders.price_math` in `capital/` (grep). A04 CS-10 records the same two
  builders (A04's record).
- **P01-S029** | CONFIRMED | L159 and comment L156-158 quoted correctly.
- **P01-S030** | CONFIRMED | L162-217 as stated; the trigger is not rounded by the function.
- **P01-S031** | CONFIRMED | Docstring L168-199: the two P0 notes (2026-06-15 and 2026-06-16), the offset rationale and
  "Always > 0 for a positive trigger" (L188-189) quoted correctly.
- **P01-S032** | CONFIRMED | Arithmetic (L208-210): trigger 0.05 gives 0.05 x 0.995 = 0.04975, / 0.05 = 0.995, floor 0,
  so 0.0; 0.04 gives 0.0398, floor 0, so 0.0; 0.10 gives 0.0995, / 0.05 = 1.99, floor 1, so 0.05. The threshold for a
  positive SELL result is a trigger of at least 0.05 / 0.995 = 0.05025 ("about one tick" is fair). Loader cap for
  `capital.sl_limit_offset_pct`: `core/config_loader.py` L357-363 (`v < 0 or v >= 0.10` refused).
- **P01-S033** | CONFIRMED | `orders/breakeven_manager.py` L279-283 (`_advance_sl`, L254; `_tick_for` L104-112;
  `round_to_tick(..., mode="nearest")` L280); `orders/order_protocol_limit.py` L375-379 (`place_exits`, L270; trigger
  `sl_price`, replaced by `sl_res.price` at L350 when the band applies; offset from the constructor, L157, L167; no tick);
  `orders/order_reconciler.py` L3297, L3314 (`_g5b_crash_recovery_sl`, L3159; constant offset; no tick);
  `orders/structure_exit_manager.py` L565-567 (`_trail_sl`, L514; L529 nearest; `_tick_for` L647-656). Grep for
  `BreakevenManager` in non-test files: the class (L60), the docstring example (L65), the comment (L395) and three
  comments in `orders/order_placer.py` (L577, L2173, L2517; a parameter, not a construction); comment L394-396 quoted
  correctly.
- **P01-S034** | CONFIRMED | L220-252 as stated; docstring L226-241 (SLICE2.5-P1) quoted correctly.
- **P01-S035** | CONFIRMED | `orders/cnc_gtt.py` L114-118 (`place_for_fill`, L98), `_safe_tick` L229-234, default
  `tick_fn` L79; `main.py` L3027-3036: `gtt_sl_limit_offset_pct` (L3029), `sl_limit_offset_pct` reused as
  `gtt_tgt_limit_offset_pct` (L3030), `tick_fn=broker_adapter._resolve_tick` (L3034). Owner A11 (index entry A11).
- **P01-S036** | CONFIRMED | L255-256 and L293; `git grep -i circuit_margin` over `core/config_loader.py` and
  `config/system_config.yaml`: no match.
- **P01-S037** | CONFIRMED | `screening/hard_gate.py` L29 import, L85 use in `circuit_proximity_reason` (def L53);
  `screening/secondary_screener.py` L24 import with comment L21-23 and no other reference in the file (grep).
- **P01-S038** | CONFIRMED | `screening/hard_gate.py` L85-87 (`upper * (1.0 - margin)`, `lower * (1.0 + margin)`, no
  rounding); the clamp snaps its edges (L343-351). Interface wording respects D-44 P4.
- **P01-S039** | CONFIRMED | L259-281 (frozen dataclass, four fields, `reason` default "ok"); L264-265 quoted correctly;
  the three call sites branch on `placeable` at `orders/order_protocol_limit.py` L328, L352 (then L353), L564.
- **P01-S040** | CONFIRMED | Attribute notes L267-276 quoted correctly.
- **P01-S041** | CONFIRMED | L284-294; every argument after `price` keyword-only (`*` at L286). Note: annotations
  omitted in the quotation (for example `upper_circuit: float | None`); names, order and defaults exact.
- **P01-S042** | CONFIRMED | L330-332 (`(leg or "").upper()`), L333, L335-339 as stated.
- **P01-S043** | CONFIRMED | L341-353 as stated; the upper edge first.
- **P01-S044** | CONFIRMED | Arithmetic: 102 x 0.98 = 99.96 (float 99.96), / 0.05 = 1999.2, floor 1999, so
  `upper_safe` 99.95; 98 x 1.02 = 99.96000000000001, ceiling 2000, so `lower_safe` 100.0; LONG TGT 105: lowered to 99.95
  (L346-347), raised to 100.0 (L352-353); `abs(100.0 - 105)` = 5 > 0.025, so `was_clamped` True; polarity
  `100.0 <= 99` false, so `placeable` True. Docstring band L306-307 quoted correctly; A07 HG-28's ratio 1.0408
  (1.02 / 0.98) matches.
- **P01-S045** | CONFIRMED | `clamped = price` (L341); only the edges are snapped (L343-351).
- **P01-S046** | CONFIRMED | L354. Arithmetic: 99.97 is lowered to 99.95; `abs(99.95 - 99.97)` = 0.01999999999999602,
  not above 0.025, so `was_clamped` False while the price changed.
- **P01-S047** | CONFIRMED | Comment L356-357, condition L358; L359-364 polarity with equality wrong-side; reason text
  L365-373; L375-377.
- **P01-S048** | CONFIRMED | Polarity block L356-373 sits after and outside the two band `if` blocks (L342-353). Reading:
  LONG SL 101, fill 100, no band: `clamped` 101, `101 >= 100` true, so `placeable` False, against docstring L317-318.
  `orders/order_protocol_limit.py` L323 and L559 guard the calls with `if upper_c or lower_c:`.
- **P01-S049** | CONFIRMED | L318-319 and L356-358. Reading with IEEE semantics: a NaN price fails `price <= 0` (false),
  every comparison with NaN is false, so it is neither clamped nor wrong-side: `placeable` True; a NaN fill is truthy but
  `nan > 0` is false, so the polarity test is skipped.
- **P01-S050** | CONFIRMED | No validation of `tick` or `margin_pct` (L284-377); L322 quoted correctly; an infinite circuit
  passes `upper_circuit > 0` and reaches `quantize` (raises `decimal.InvalidOperation`); a negative margin moves the safe
  edges outside the band (arithmetic).

### Block 3: P01-S051 to P01-S075 (sections 1.13 to 3)

- **P01-S051** | CONFIRMED | `orders/order_protocol_limit.py`: `place_exits` (L270) SL leg L324-327, TGT leg L346-349;
  `place_tgt_only` (L527) L560-563; `direction=entry_side`, `entry_fill`, band from `self._circuit_limits(symbol)` (L319,
  L557); no tick or margin argument. Owner A10 (index entry A10).
- **P01-S052** | CONFIRMED | Grep of every name of the module over non-test `*.py` gives exactly the importers of the
  section 1.14 table (13 files, line ranges checked row by row), plus `core/exceptions.py` L184 (docstring of
  `SLUnplaceableError`) and comment-only mentions (for example `orders/order_placer.py` L140, L930, L2728;
  `orders/cnc_gtt.py` L52); no import in `capital/` or `signals/`.
- **P01-S053** | CONFIRMED | `SlBreachMonitor` (L39) appears in no other non-test line (grep).
- **P01-S054** | CONFIRMED | Header L1740-1742, constants L1744-1746, function L1748-1895, next header L1897-1899;
  signature L1748-1753 exact. A07 RP-18 (MATCH): "none of `_derive_prices`'s inputs is an A07 output".
- **P01-S055** | CONFIRMED | Docstring L1754-1774 and module header L21, L32 quoted correctly; the docstring names no HALT
  mode, no ZERO_SL reject and neither INVALID_DERIVED_PRICE reject.
- **P01-S056** | CONFIRMED | L1775; exact `== "LONG"` at L1781, L1836, L1859, L1869, L1885; `strategies/schema.py` L24,
  L143-150.
- **P01-S057** | CONFIRMED | L1778-1798 as stated (reason text and "Check strategy.entry_offset_pct < 1.0."); comment
  L1787-1788; schema L81-82, L188-195, L244-249. The receiver's refusal of a price at or below 0 is A06 WA-07's MATCH part;
  the re-anchor's `live_ltp > 0` test is L1092; `nan <= 0` is false.
- **P01-S058** | CONFIRMED | L1813-1839 as stated; comment L1815-1824 (E.1, 2026-04-25) quoted correctly.
- **P01-S059** | CONFIRMED | L1801-1811 as stated; `atr_multiplier` absent from `signals/signal_processor.py` (grep).
- **P01-S060** | CONFIRMED | L1840-1846; schema L35, L197-204.
- **P01-S061** | CONFIRMED | L1849-1871 as stated; bounds read without `float()`; schema L88-89, L215-220, L308-312,
  L315-319. Note: the `else 0.0` branch of L1850 cannot be reached after the reject at L1786 (section 3, O-07).
- **P01-S062** | CONFIRMED | Arithmetic: LONG entry 100 x 0.999 = 99.9, stop 98.90100000000001, ratio
  0.009999999999999952; SHORT entry 100.1, stop 101.101, ratio 0.010000000000000049 (exactly the draft's values). The
  cross-field rule L303-312 covers FIXED_PCT only. Committed `sl_pct` values (0.008, 0.01, 0.012, 0.015, 0.02) equal no
  bound (0.003, 0.05, 0.005, 0.08).
- **P01-S063** | CONFIRMED | L1873-1893 as stated; L1745-1746.
- **P01-S064** | CONFIRMED | Comment L1873-1876 quoted correctly; no re-check after L1893. Arithmetic: entry 250.09965;
  bounded stop 247.0984542; buffered stop 246.3571588374; ratio 0.014964 (= 1 - 0.988 x 0.997); 0.012 outside the window;
  at `sl_pct` = `sl_max_pct` the ratio exceeds the maximum by `factor` x (1 - `sl_max_pct`), about the buffer.
- **P01-S065** | CONFIRMED | L1886, L1888.
- **P01-S066** | CONFIRMED | L1744-1746, L1881; `now = now_ist()` at L910; `now.time()` at L1029 and L1099;
  `core/time_authority.py` is A01's (index entry A01).
- **P01-S067** | CONFIRMED | L1895; grep for `round(`, `round_to_tick`, `quantize` in `signals/signal_processor.py`:
  none.
- **P01-S068** | CONFIRMED | Checks at L1789-1790, L1843-1844, L1804-1805, L1826-1827; handlers L1201, L1662, L2598
  (the gate path's L2316 has the same form but no derivation runs on that path); A06 EV-07 records the double prefix
  (code path cites L1803-1806 and L1913-1918); generic handler L1233-1246 writes PLACEMENT_FAILED.
- **P01-S069** | CONFIRMED | Grep: calls only at L1028 and L1098; mentions in `screening/entry_gate.py` L66 and
  `orders/shadow_tracker.py` L821 (comments) and the module header L32.
- **P01-S070** | CONFIRMED | Reading with IEEE semantics, checked by calculator: NaN trigger gives NaN entry (`nan <= 0`
  false), NaN stop, NaN ratio, no bound comparison true: (NaN, NaN); infinite trigger gives infinite entry and stop,
  `abs(inf - inf)` = NaN, NaN ratio, no adjustment: (inf, inf). A06 WA-07: "How later stages treat such a price is A07's
  to A10's."
- **P01-S071** | CONFIRMED | Each row matches the lines and statuses above.
- **P01-S072** | CONFIRMED | Signature L1901; `_atr_fallback_mode` and `_tgt_min_pct` set at L224-225; docstring
  L1902-1909 and header L33-34 quoted correctly. Note: the function also uses the logger `self._log` (L1919-1921) for
  the ATR WARNING; no other value input, so the conclusion drawn in P01-S104 holds.
- **P01-S073** | CONFIRMED | L1910-1922 as stated; exact `== "LONG"` at L1926, L1933.
- **P01-S074** | CONFIRMED | L1924-1936; `orders/price_math.py` L113-116; schema L36, L206-213, L94, L322-326, L95,
  L229-234; `tgt_pct` has no field validator (grep).
- **P01-S075** | CONFIRMED | L1937-1941; schema L206-213.

### Block 4: P01-S076 to P01-S100 (sections 3 to 5)

- **P01-S076** | CONFIRMED | L1943-1951 (strict `<`; reason to 5 decimals with method, entry and target); L225
  (`float(tgt_min_pct)`); constructor default 0.003 at L178.
- **P01-S077** | CONFIRMED | The guard is on `abs(tgt_price - entry) / entry` only (L1945); no field validator on
  `tgt_pct` and the cross-field rule covers FIXED_PCT only (schema L94, L322-326); a FIXED_PCT SHORT with `tgt_pct` of 1 or
  more gives `entry * (1 - tgt_pct)` <= 0 with a distance ratio >= 1, which passes. Committed files: all RISK_REWARD,
  `tgt_pct: 0.0` (16 of 16, read).
- **P01-S078** | CONFIRMED | L1953; checks at L1915-1916, L1938-1939, L1946-1947; status form at L1201, L1662, L2598.
- **P01-S079** | CONFIRMED | Reading with IEEE semantics, checked by calculator: NaN entry fails `entry > 0`, guard skipped,
  NaN target; infinite entry and stop give `abs(inf - inf)` = NaN, target NaN, guard comparison false, NaN returned.
- **P01-S080** | CONFIRMED | `_admit_and_place`: in-flight increment L1302-1305, portfolio lock L1307-1344 (cap L1311,
  direction rule L1312-1313, approval L1315-1325, reserve L1327-1340), no-placer return L1351-1363, target L1368, alert
  L1371-1380, placement L1446-1460; retest L2454-2465, L2467, L2469-2472, L2474-2501; V3 L1587-1590; gate L2097. Release on
  reject: L1188-1191 and L1213-1217; `admit_prepared` L1673-1677. The release routing is attributed to A06 (D-44 P1).
- **P01-S081** | CONFIRMED | Docstring L2380-2381 quoted correctly; L2467; FIXED_PCT branch L1924-1929 ignores `sl`.
- **P01-S082** | CONFIRMED | L1578-1603; L1588; L1594-1596; docstring L1584-1585 quoted correctly; the V3 hook (L1136-1143)
  precedes the allocator hand-off (L1147-1160), so on enforce the V3 copy is built at prepare time.
- **P01-S083** | CONFIRMED | Order L1028-1030, L1034-1035, L1042-1056, L1081-1106, L1111-1121; guard L1082; constructor
  argument L190, stored L234; `main.py` L3616 `quote_fn=broker_adapter.get_quote`.
- **P01-S084** | CONFIRMED | L1083-1091 as stated; comment L1066-1070 (D1) quoted correctly.
- **P01-S085** | CONFIRMED | L1092-1106 as stated; `_reanchored` set False at L1081 and True at L1101; comment
  L1078-1080; `_AdmitCtx.reanchored` L117-120; copied at L1180.
- **P01-S086** | CONFIRMED | The second call (L1098-1100) uses the same `now` (L910); the only price-dependent reject of
  `_derive_prices` is the entry <= 0 reject (L1786), unreachable for a positive live price and an offset in [0, 1); the
  other rejects depend on the strategy and the mode only and would have fired in the first call.
- **P01-S087** | CORRECTED (minor: the shadow candidate) | `trigger_price` is unchanged and goes to the placer (L1457),
  the evidence record (L1435) and the V3 build (L1141, L1596): CONFIRMED; comment L1075-1077 quoted correctly. Correct
  fact for the allocator: the trigger is held only in the enforce payload (`AdmitPayload.trigger_price`, built at
  L1634-1638 when `with_payload=True`, L1154-1158). On shadow (L1164-1168, `with_payload=False`) `_build_candidate`
  receives the trigger but returns a `ScoredCandidate` with no price field (L1639-1644; `allocation/models.py` L45-55,
  `payload` None); only `triggered_at` is used, as `triggered_epoch` (L1628-1631).
- **P01-S088** | CONFIRMED | No deviation bound, quote-age test or screening re-check in L1081-1106; A07 RP-09 records the
  missing repeat and Rama's RS-25 statement (24-Nov-2026), A07's record unchanged.
- **P01-S089** | CONFIRMED | L1092: `bool(nan)` is true and `nan > 0` false, so the stale basis and the "unavailable"
  WARNING (L1102-1106); an infinite price passes; 0 or less keeps the stale basis.
- **P01-S090** | CONFIRMED | L1045-1046 (trigger-derived entry and stop), return L1056; comment L1071-1072 quoted
  correctly.
- **P01-S091** | CONFIRMED | L1082; comment L1074-1075; grep finds no `.add(` call on an entry gate in non-test code except
  the docstring example `screening/entry_gate.py` L103; processor comment L2236-2238 quoted correctly; no other
  `pullback_wait` reference in `signals/signal_processor.py` (L1060 comment, L1082 only); A07 EG-01 (ISSUE) records the
  same.
- **P01-S092** | CORRECTED (minor: the shadow candidate) | The consumers on FCFS are CONFIRMED (sizer L1112-1121; V3
  L1138-1141; enforce candidate L1154-1158; `_admit_and_place` L1182-1187, using the values at L1328-1331, L1368,
  L1371-1380, L1436-1441, L1446-1460, L1550-1561); comment L1061-1065 quoted correctly. Correct fact: on shadow
  (L1164-1168) the entry and stop are passed to `_build_candidate` but the returned candidate holds neither (no payload,
  L1632-1638; fields L1639-1644; `allocation/models.py` L45-55); it holds `margin_required` from the sizing (L1643), which
  was computed on them.
- **P01-S093** | CONFIRMED | The ten files with `pullback_wait_enabled: false` are as listed (read in all 16 files);
  `pb01_breakout_retest.yaml` L30 `enabled: false`.
- **P01-S094** | CONFIRMED | Comment L2432-2434 quoted correctly; L2435-2444 as stated.
- **P01-S095** | CONFIRMED | `/ 100.0` at L2438, L2441; constructor default 0.2 with its comment (L188); `float()` without
  validation (L232); `main.py` L3610 passes `_sr_cfg.sl_buffer_pct` (`_sr_cfg = app_config.system.sr_detector`, `main.py`
  L3421); committed 0.2 at `config/system_config.yaml` L540 with the comment quoted; A08 RT-32 (MATCH, A08's side). Note:
  the loader has no validator on this key either (section 3, O-02).
- **P01-S096** | CONFIRMED | L2446-2452; status L2598.
- **P01-S097** | CONFIRMED | L2432-2467 read: no call of `_derive_prices`, no read of `entry_method` or
  `entry_offset_pct`, so none of the listed rules applies.
- **P01-S098** | CONFIRMED | L2454-2459, L2467, L2469-2472, L2491-2493, L2514-2517, L2547-2548, L2553-2562, L2588-2592.
- **P01-S099** | CONFIRMED | L2642-2657 as stated; docstring L2643 and comment L2646-2649 quoted correctly; L2659-2661 is
  the next section header.
- **P01-S100** | CORRECTED (minor: an equivalence stated too narrowly) | Silent fallback when the quote returns nothing;
  only an exception is logged (L2650-2657): CONFIRMED. The arithmetic is CONFIRMED: with the fallback, a LONG passes when
  `band_high > band_low x 0.998` and a SHORT when `band_low < band_high x 1.002` (L2437-2452). Correct fact: these
  conditions are wider than "a band whose high is not below its low": they hold for every band with high >= low and also
  for a band whose high lies up to 0.2 % below its low (for example low 100, high 99.9: LONG stop 99.8, estimate 99.9,
  passes). So, on the fallback, the reject cannot fire for any well-formed band with positive edges.

### Block 5: P01-S101 to P01-S125 (sections 5 to 8)

- **P01-S101** | CONFIRMED | L2553-2562 (`entry_order_type="MARKET"` at L2561); A08 RT-32 records the limit-triple
  protocol's price 0.0 and type MARKET (`orders/order_protocol_limit.py` L210, L216, re-read) and the CO protocol's
  ignoring of the type. Note: "the only non-test call that passes it" means the only call of `place()`; A10's own
  forwarding of the parameter (`orders/order_placer.py` L1355, `orders/full_entry_engine.py` L118) is internal (RT-32 uses
  the same wording).
- **P01-S102** | CONFIRMED | Comment L2539-2542 and docstring L2381-2382 quoted correctly; `config/system_config.yaml`
  L529 `wait_for_retest_enabled: false`.
- **P01-S103** | CORRECTED (substantive, one table row; low impact, observe-only path) | The FCFS, enforce, gate and
  retest rows are CONFIRMED cell by cell at the lines given (FCFS L1028-1030, L1098-1100, L1368, L1112-1121, L1328-1331,
  L1371-1380, L1446-1460, L1138-1141, L1588-1596; enforce L1154-1158, L1634-1638, L1654-1660, L1136-1143, L1147-1160; gate
  L2095-2097, L2107-2117, L2158-2161, L2192-2201, L2251-2266; retest L2437-2443, L2454-2459, L2467, L2491-2493,
  L2514-2517, L2553-2562, L2642-2657). Correct fact for the "Shadow allocator copy" row (it cites no lines): the copy
  holds no entry, stop or trigger and no sizing result; `_build_candidate(..., with_payload=False)` (L1164-1168) returns a
  `ScoredCandidate` with `signal_id`, `symbol`, `strategy_name`, `side`, `intent`, `score`, `tier`, `margin_required` (from
  the sizing, L1643), `sector` and `triggered_epoch`, and `payload` None (L1632-1644; `allocation/models.py` L45-55). The
  cells "Entry: as FCFS", "Stop: as FCFS" and "the FCFS sizing result is copied" should read: entry and stop are passed to
  the builder but not held; only `margin_required` is copied. The cells "Target: not computed", reservation, alert and
  placer "none" and "V3 build: as FCFS" hold (the V3 hook L1136-1143 runs before the allocator hook).
- **P01-S104** | CONFIRMED | `allocation/models.py` L14-33 (`AdmitPayload`; L33 comment "now_ist() captured at PREPARE
  time"); built L1634-1638; passed unchanged at L1654-1660; `_derive_target` depends only on its arguments and the two
  settings (P01-S072 note).
- **P01-S105** | CONFIRMED | L2095-2097; no derivation call in `continue_from_gate`; `screening/entry_gate.py` L209-216
  (rehydration) and L66 (field comment); A07 EG-24 (MATCH at the interface: "re-derives no price").
- **P01-S106** | CONFIRMED | Grep: `_build_v3_signal(` called only at L1138, inside L1136-1143; constructor default
  `v3_chain=None` (L196); late binding `set_v3_chain` (L1573-1576).
- **P01-S107** | CONFIRMED | L522-528 and the fixed "(LIMIT)" label at L537; `_emit_signal_alert` L486-555.
- **P01-S108** | CONFIRMED | P1_ACCEPT records L1427-1445, L2241-2250, L2543-2552; `reanchored` copied at L1180 (False or
  True, L1081/L1101), default `None` (L120) on enforce, `None` at L2245 and L2547; observer calls L1550-1561, L2296-2307,
  L2588-2592.
- **P01-S109** | CONFIRMED | L910, L911, L977, L1029, L1099; `core/market_windows.py` L143-150 and L152-175; `main.py`
  L2320-2322.
- **P01-S110** | CONFIRMED | `config/system_config.yaml` L28 `entry_start: "10:00"`; all 16 files `entry_start_time:
  "09:25"` (read; A02 T-11 records the same). A02 T-07's text reads "INTERPRETATION, for A06 to confirm: ... so at the
  baseline file values it may never act." Note on D-44 P2 wording: see section 2, point (c).
- **P01-S111** | CONFIRMED | L1883, L1885-1888; `sl_gap_buffer_pct: 0.3` at gap_fade_long L26, gap_fade_short L25,
  gap_go_long L26, gap_go_short L26, with the comment "widen SL 0.3% during 09:15-09:30 gap-risk window"; schema default
  L90; no field or model validator names the field (grep of `strategies/schema.py`: L90 only).
- **P01-S112** | CONFIRMED | P01-S105, P01-S097, P01-S082 as checked; `orders/shadow_tracker.py` L813-861 has no buffer
  step.
- **P01-S113** | CONFIRMED | L1802-1811, L1825-1835, L1913-1922, L1945-1951; committed `tgt_min_pct: 0.003`
  (`config/system_config.yaml` L348); `core/schema.sql` L60-66 (`OR status GLOB 'REJECTED*'` at L66); A06 EV-07 (ISSUE)
  records the double prefix.
- **P01-S114** | CONFIRMED | `core/config_loader.py` L569-572 (`atr_fallback_mode: Literal["WARN", "HALT"] = "WARN"` at
  L572; L568 is `pipeline_timeout_sec`, inside the cited range); `main.py` L3593; L177; L224; L1803, L1914; key absent from
  `config/system_config.yaml` (grep), block L344-353.
- **P01-S115** | CONFIRMED | No `atr_multiplier` in the processor (grep); schema L87, L96, L222-227; positional files
  L23 (2.0) and L30 (3.0).
- **P01-S116** | CONFIRMED | Follows from P01-S058, S059, S073 to S080 as checked; no committed file uses ATR (16 of 16
  read).
- **P01-S117** | CONFIRMED | Positional files L9-L36: DELIVERY, LIMIT 0.002, FIXED_PCT 0.02, bounds 0.005 and 0.08,
  RISK_REWARD 1.5, `tgt_pct` 0.0, pullback false, multipliers 2.0 and 3.0, no gap buffer. Arithmetic: entry x 0.998; stop
  entry x 0.98 (ratio 0.02 within 0.005 to 0.08); target entry + 1.5 x 0.02 x entry = entry x 1.03. A02-03 is OPEN in the
  Open Issues Register; its new-system input is in the A02 RECONCILED TOPIC RECORD section 18.1 (row A02-03).
- **P01-S118** | CONFIRMED | No rounding (P01-S067; L2437-2443, L2642-2657). Arithmetic, exact: LONG 99.9,
  98.90100000000001, 101.3985; SHORT 100.1, 101.101, 98.59849999999999; 99.9 / 0.05 = 1998 exactly; the stop and target are
  not multiples of 0.05.
- **P01-S119** | CONFIRMED | Section 6 lines; alert formatting `:,.2f` at L537-539.
- **P01-S120** | CORRECTED (minor: a line range attributed to the wrong file) | The placer comment
  (`orders/order_placer.py` L928-931), the adapter's snap in `place_order` (`broker/zerodha_adapter.py` L564-569 calling
  `_snap_order_to_tick` L1409-1463: "SL" limit down for SELL and up for any other side, trigger nearest; other order types
  nearest), the `modify_order` snap (L1105-1114, only when a symbol is given) and `_resolve_tick` (L1383-1407, one WARNING
  per symbol) are CONFIRMED. Correct reference: "L115-120" are the adapter's import lines (`broker/zerodha_adapter.py`
  L115-120, importing `_round_down_to_tick`, `_round_nearest_to_tick`, `_round_up_to_tick`); the helpers themselves are
  `broker/slippage_engine.py` L147-186 (as A04 CG-12 cites them), not that file's L115-120.
- **P01-S121** | CONFIRMED | Directions at `orders/price_math.py` L150, L152, L210, L213, L249, L251, L343-351; nearest
  pre-rounding at `orders/breakeven_manager.py` L280, `orders/structure_exit_manager.py` L529, `orders/cnc_gtt.py`
  L115-116; no pre-rounding at `orders/order_protocol_limit.py` L375-379 and `orders/order_reconciler.py` L3297, L3314.
- **P01-S122** | CORRECTED (minor: a missing qualifier for the gate path) | On FCFS and enforce the LIMIT entry is submitted
  at the derived entry and snapped to nearest by the adapter, so it can differ from the sized, reserved and target-basis
  entry by up to half a tick: CONFIRMED (`orders/order_protocol_limit.py` L210, L215-216; adapter L1448-1450). Correct
  addition: on the gate path the placer first moves the stored entry towards `release_ltp` (FIX-025:
  `min(entry + buffer, release_ltp)` for BUY, `max(entry - buffer, release_ltp)` for SELL, `orders/order_placer.py`
  L905-926; `release_ltp` passed only at `signals/signal_processor.py` L2262, default `None` at `orders/order_placer.py`
  L884), so there the order price can differ from the reserved entry by more than half a tick (A10's code; interface).
- **P01-S123** | CONFIRMED | P01-S072 to S078 as checked; L1368, L2467, L1588, L2097.
- **P01-S124** | CONFIRMED | `orders/order_placer.py` L2872-2879, L3166-3173, L3565-3572, L2706-2724, L1601-1606
  (`tgt_risk_reward=(tgt_risk_reward or 0.0)` at L1606), L4153-4178, L571, L616; processor L1459, L2265, L2560; `main.py`
  L3061-3087 passes no `rr_ratio`; comments L2870-2871, L3164-3165 quoted correctly.
- **P01-S125** | CONFIRMED | `orders/order_placer.py` L4387-4389, L933-935; processor targets at L1456, L2261, L2558.

### Block 6: P01-S126 to P01-S150 (sections 8 to 11.1)

- **P01-S126** | CONFIRMED | (a) schema L95, L229-234 and formula B (`orders/price_math.py` L113-116); (b) algebra: with
  A = e + (e - s) r and B = f + (f - s) r for a LONG with e, f above s, B - A = (f - e)(1 + r), 2.5 (f - e) at r = 1.5;
  (c) the guard exists only in `_derive_target` (L1945); (d) formula B has no method switch. Logging of the difference:
  `orders/order_placer.py` L2880-2881 and the INFO log L2883-2894.
- **P01-S127** | CONFIRMED | `orders/shadow_tracker.py` L813-861 (ATR mapped at L826-827 and L845-846, `sl = entry_price`
  at L832, twice the distance at L857-859, no ZERO_SL, buffer or guard); docstring L821-822; L666-668 and L327;
  constructor parameter `strategies` default `None` (L128, stored L144); `main.py` L2946-2958 passes no `strategies` and no
  other non-test line sets it (grep); A02 T-14's A11 row records the same.
- **P01-S128** | CONFIRMED | `signals/signal_processor.py` L1836-1839, L1924-1936; `orders/shadow_tracker.py` L848-853;
  `capital/kill_switch.py` L1381-1383.
- **P01-S129** | CONFIRMED | Read locations, schema defaults, validators and committed counts verified against
  `signals/signal_processor.py`, `strategies/schema.py` and all 16 files (direction LONG 10 and SHORT 6; LIMIT 16; offsets
  0.001 in 13 and 0.002 in 3; `sl_pct` 0.008 in 2, 0.01 in 7, 0.012 in 2, 0.015 in 2, 0.02 in 3; bounds 0.003 and 0.05 in
  13, 0.005 and 0.08 in 3; gap buffer 0.3 in 4; RISK_REWARD 16; `tgt_pct` 0.0 in 16; ratio 1.5 in 16; pullback true 6 and
  false 10; multipliers 1.5 and 2.5 in 13, 2.0 and 3.0 in 3). Note: the reject and warning texts also read
  `entry_offset_pct` and `entry_method` (L1794-1795), `sl_min_pct` (L1854) and `sl_max_pct` (L1864); not material.
- **P01-S130** | CONFIRMED | Every cell re-read in the 16 files (line spans, direction, `enabled`, offset, `sl_pct`,
  bounds, gap-buffer lines, pullback flag); the closing sentence (LIMIT, FIXED_PCT, RISK_REWARD, 0.0, 1.5 everywhere;
  DELIVERY for the three positional files) holds.
- **P01-S131** | CONFIRMED | Follows from P01-S129, S130, S062 and S110 as checked.
- **P01-S132** | CONFIRMED | `main.py` L3593, L3594, L3610, L2321, L3616; `core/config_loader.py` L572, L575, L609-614,
  L1153, L1211; constructor L177, L178, L188, L190; `core/market_windows.py` L23, L52; `config/system_config.yaml` L344-353
  (no `atr_fallback_mode`), L348, L540, L28; L1745-1746, L1881.
- **P01-S133** | CONFIRMED | `core/config_loader.py` L1182 (`retest_sl_buffer_pct: float = 0.3`), absent from
  `config/system_config.yaml` (grep); `sr_detector/zone_builder.py` L74, `sr_detector/flags.py` L42, L180, L185; `main.py`
  L3610. A02 K-22 (ISSUE), A08 RT-32 (MATCH) and A08-AP-44 ("three stop-buffer keys for one formula") as cited; A08-29 is
  "A08-Q-23: one stop buffer shared by the entry and the exit", OPEN / not established (A08 RECONCILED TOPIC RECORD).
- **P01-S134** | CONFIRMED | Loader L346, L357-363; L350, L365-372; L351, L374-380; committed L204, L205, L206; `main.py`
  L3021, L3029, L3030, L3829-3830, L3084, L2250; constants used at `orders/order_reconciler.py` L3297, L3314,
  `orders/eod_squareoff.py` L1543, `orders/order_reconciler.py` L2324, `orders/structure_exit_manager.py` L438,
  `scripts/t2_cnc_gtt_realtest.py` L275; defaults of unconstructed classes `orders/breakeven_manager.py` L80 and
  `orders/sl_breach_monitor.py` L51.
- **P01-S135** | CONFIRMED | Grep for `gap_window`, `default_tick`, `reanchor`, `re_anchor`, `circuit_margin` over the loader
  and `config/system_config.yaml`: none; `position_sizing` L219, `min_tick_size: 0.05` L229; A04 CG-12 calls it "a
  different purpose".
- **P01-S136** | CONFIRMED | No runtime configuration snapshot is cited or needed; correctly UNKNOWN / NOT ESTABLISHED.
- **P01-S137** | CONFIRMED | A01 C36d names four private members (`main.py` L3034, L3346, L3389, L3639); L3034 and
  L3639 as stated; `capital/risk_engine.py` L194. Note: the conclusion about the GTT legs holds independently of
  `_resolve_tick`, because `_safe_tick` itself returns `DEFAULT_TICK` unless the tick is above 0 (`orders/cnc_gtt.py`
  L231-232).
- **P01-S138** | CONFIRMED | `broker/zerodha_adapter.py` L121, L1397-1406; A04 OA-36 (MATCH) as cited.
- **P01-S139** | CONFIRMED | As P01-S009 to S014 and S120 (with the corrections recorded there); CG-12's INTERPRETATION is
  left as A04's.
- **P01-S140** | CONFIRMED | A05 XC-04's owner cell names "A09 (`DEFAULT_TICK`)"; its code path cites the two constant
  calls at `orders/eod_squareoff.py` L1542-1544 and `orders/order_reconciler.py` L2323-2325.
- **P01-S141** | CONFIRMED | Each listed behaviour as checked in P01-S011, S017, S026, S049, S070, S079, S089. Note: the
  retest path's structure stop and estimate are not covered (section 3, O-03).
- **P01-S142** | CONFIRMED | Grep: none of `v3_sl`, `v3_tgt`, `v3_rr`, `gate_rr` in `signals/signal_processor.py`; A07 HG-06
  point (e) reads "The module has two side parsers: `_is_long` strips spaces, the proximity rule's test (L88) does not".
  Note: further private side parsers exist outside A09's files (section 3, O-08).
- **P01-S143** | CONFIRMED | L1932-1936; L1459, L2265, L2560; `orders/order_placer.py` L1014
  (`tgt_risk_reward_applied=tgt_risk_reward`); the alert prints prices and a stop-distance percentage, no ratio
  (L537-542).
- **P01-S144** | CONFIRMED | As P01-S036 to S038 and S044; A07 HG-28 (MATCH; owner A07, A09 for the margin).
- **P01-S145** | CONFIRMED | As P01-S057, S083 to S093; A07 RP-09's result, owners and A07-SP-167 are left as A07's.
- **P01-S146** | CONFIRMED | As P01-S051 and S037; A07 RP-16 (MATCH; owners A07, A09, A10).
- **P01-S147** | CONFIRMED | Tier to the sizer (L1118), score to the alert (L1374); `_derive_prices` takes neither.
- **P01-S148** | CONFIRMED | As P01-S103 (gate row) and S105.
- **P01-S149** | CONFIRMED | As P01-S094 to S102 and S133; A08-29 is not answered.
- **P01-S150** | CONFIRMED | Correctly UNKNOWN / NOT ESTABLISHED.

Section 10 table (not a numbered statement): every "Its record, as written" cell was compared with the record and is
accurate: A01 C36d (AUDIT, "ISSUE (minor; a design coupling)"; owner "A01 wiring; A04, A14 and A09 for the attributes");
A04 OA-36 (MATCH; A04); A04 CG-12 (ISSUE (minor); A04, A09, A10, A11, A12); A05 XC-04 (ISSUE (minor), with a MATCH part;
A05, A04, A06, A09, A10 to A13, A19); A06 WA-07 (ISSUE, with MATCH parts; A06, A03, A07 to A10, A05); A07 HG-06 (ISSUE
(minor, latent), with MATCH parts; A07, A02, A18); A07 HG-07 (ISSUE (minor), with a MATCH part; A07, A18); A07 HG-28
(MATCH; A07, A09); A07 RP-09 (ISSUE, two ISSUE parts; A07, A09, A06 and A09, A10); A07 RP-16 (MATCH; A07, A09, A10); A07
RP-18 (MATCH; A07, A09); A07 EG-24 (MATCH at the interface; A06, A07, A09, A10); A08 RT-32 (MATCH, A08's side; A08 with A06,
A09, A10 at the interface). No ID, owner, classification, treatment or status is changed by the draft.

### Block 7: P01-S151 to P01-S157 (section 11.1)

- **P01-S151** | CONFIRMED | Correctly UNKNOWN; the log lines cited exist at L1808-1810, L1853-1856, L1863-1866,
  L1889-1893, L1919-1921.
- **P01-S152** | CONFIRMED | Correctly UNKNOWN; log lines L1093-1097, L1089-1091, L1103-1106.
- **P01-S153** | CONFIRMED | Correctly UNKNOWN (A18's runtime).
- **P01-S154** | CONFIRMED | A06 WA-07's severity cell: "whether such a value ever arrived ... not established".
- **P01-S155** | CONFIRMED | Comment L2236-2238; correctly UNKNOWN.
- **P01-S156** | CONFIRMED | A04 OA-36's row ("HISTORICAL: the warning "fired 8×" up to 01-Aug-2026") and the A04 AUDIT
  row for P02-S321 ("stays UNKNOWN").
- **P01-S157** | CONFIRMED | Correctly UNKNOWN.

Section 11.2 (pointers, not statements): each point cites statements that hold the facts named; no point classifies.
Pointers the lead may add from this check: point 4 or 5, O-01; point 12, O-02, O-04, O-05, O-06; point 14, the gate-path
qualifier of P01-S122; point 15, O-03.

## 2. The drafter's three points

### (a) INTERPRETATION examples resting on the drafter's re-computation

- The examples so labelled or computed are in P01-S010, S011, S012, S016, S017, S026, S032, S044, S046, S048, S049, S062,
  S064, S070, S079, S089 and S118, with plain arithmetic in S100, S117 and S126 (b). Each was confirmed from the cited
  lines by reading and arithmetic (block entries above). All results hold; one explanation does not: P01-S012's cause
  (decimal text against binary value) is not shown by 100.025, whose binary value lies above the midpoint (CORRECTED,
  with 100.175 as a value that shows it).
- No statement depends on executing legacy code. Every example is reproducible by arithmetic from the lines read; the
  draft's convention (section 0) describes an independent re-implementation run outside the clone, which runs no legacy
  file. Approved records used the same kind of working recomputation (A04 AUDIT CG-12, "T7, re-implementation of both as
  read"; A07 AUDIT, "the recomputation by script of section 1"). Flagged statements: none.

### (b) Interface-only statements about A04, A07, A10 to A13 and A18 files (D-44 P5)

- A04: P01-S006, S120, S137, S138 state the adapter's tick contract and snap rules by citing A04's records (OA-36, OA-37,
  CG-12); no sequencing.
- A07: P01-S037, S038, S091, S105, S142, S144 to S148 leave the pre-fill decision, the gate and the stored prices to A07
  (D-44 P4 wording in S038); no sequencing.
- A10: P01-S023, S039, S048, S051, S101, S124, S125, S143 state what A10 passes to or does with A09's helpers; where order
  appears it is attributed to A10 ("A10 owns the post-fill use and the caller sequence", S051; "A10 owns these calls and
  their sequence (D-44 P5)", S124). P01-S018 and S027 describe A10's or the callers' handling of a helper's result (a cap;
  a MARKET fallback), which is content at the interface, not sequencing; S027's content is CORRECTED.
- A11: P01-S021, S023, S033, S035, S053, S112 stay at the interface, with reachability left to A11. P01-S127 goes further
  into the content of A11's `_derive_sl_tgt_from_strategy` (its method mapping and fallbacks), for the single-source
  comparison of scope item 4; it does not sequence A11's callers and leaves reachability to A11. Acceptable; the lead may
  shorten it to a pointer.
- A12 and A13: P01-S006, S027, S028, S033, S134 state calls and formulas; S028 states A13's formula for the same
  single-source comparison ("owner A13; interface").
- A18: P01-S082, S104, S106, S153 leave activation and batch timing to A18.
- A06 (not in the list asked, noted for completeness): P01-S080 and S083 place the derivations relative to A06's
  reservation and re-anchor block; both attribute the routing to A06 (D-44 P1).
- Result: no statement takes a caller's ordering, orchestration or lifecycle into A09; no breach of D-44 P5 found.

### (c) T-07, T-12 and A02-03 as A09-side code facts; A06-09 OPEN; A08-29 not answered (D-44 P2)

- Section 7 (P01-S109 to S117) records code facts and INTERPRETATIONs at the baseline lines; its preface says "not as a
  confirmation of them" and keeps the three items' IDs, owners, classifications and treatments; A06-09 is OPEN in the Open
  Issues Register ("Decision: OPEN QUESTION (Rama answered OPEN on 19-Nov-2026)") and the draft keeps it OPEN; P01-S117
  leaves A02-03 OPEN for Rama and its new-system input in A02's record. A grep of the draft finds no "confirm" applied to
  T-07, T-12 or A02-03.
- A08-29 ("one stop buffer shared by the entry and the exit", OPEN / not established) is stated as not answered in the
  section 5 preface, P01-S133 and S149; no statement answers it.
- One wording point for the lead (not a factual error): P01-S110 says the A09-side reading "agrees with A02 T-07's own
  INTERPRETATION". T-07's text is "INTERPRETATION, for A06 to confirm", and D-44 P2 has A09 record its code facts "without
  calling them a confirmation"; "agrees with" can be read as a confirmation. A neutral pointer (for example "A02 T-07's
  INTERPRETATION, unchanged, says ...") avoids that reading.

## 3. Omissions (in BRIEF_P01's scope, not recorded by the draft)

- **O-01** (scope 1, edge cases) | `marketable_limit_price` and `calc_gtt_limit_price` also return 0.0, without an error,
  for a SELL at about one tick: LTP 0.05 at the default 1 % buffer gives 0.0495, floored to 0.0 (`orders/price_math.py`
  L149-150); trigger 0.05 at the committed 3 % GTT offset gives 0.0485, floored to 0.0 (L248-249). A positive SELL result
  needs an LTP of at least 0.05 / 0.99 (about 0.0505) or a trigger of at least 0.05 / 0.97 (about 0.0515). The draft
  records the zero result only for `calc_sl_limit_price` (P01-S032) and for a buffer of 1 or more (P01-S026).
- **O-02** (scope 2 and 5, retest buffer) | No validator on `sr_detector.sl_buffer_pct` in the loader (`SRDetectorConfig`,
  `core/config_loader.py` L1153 onward, validates only `anchor_intraday_interval`, `require_confidence` and `timeframes`,
  L1225, L1236, L1243), in addition to the processor's unvalidated `float()` (L232). Code effect: a value of 100 or more
  gives a LONG structure stop at or below 0 (L2438), which the bad-structure test then passes (L2447); a negative value
  moves a LONG stop above `band_low`, into the band. Committed value 0.2 (L540). (A02's loader, A08's value, A09's use.)
- **O-03** (scope 2, non-finite values on the retest path) | A NaN band edge gives a NaN structure stop; both comparisons
  at L2447 are false, so no RETEST_BAD_STRUCTURE reject; the NaN stop reaches the sizer (L2455-2456) and `_derive_target`
  (L2467), whose RISK_REWARD target is then NaN with the guard comparison false. `_retest_entry_estimate` keeps a NaN live
  price out (`ltp and ltp > 0`, L2653) and falls back to the band edge. P01-S141's A06 WA-07 summary omits this path.
- **O-04** (scope 2, helper contract) | In `_retest_entry_estimate`, `return float(fallback)` (L2657) lies outside the
  `try` (L2644-2656): a non-numeric fallback raises out of the helper into `continue_from_retest`'s generic handler
  (PLACEMENT_FAILED, L2616-2628).
- **O-05** (scope 2, retest estimate) | The live estimate has no quote-age test and no bound against the trigger or the
  band other than the bad-structure test (L2443-2452, L2642-2657): the retest counterpart of P01-S088.
- **O-06** (scope 2, retest sides) | On the retest path the stop side follows `parked.direction` (L2435, "LONG" or "BUY")
  while the target side follows `strategy.direction` (L1910, exact "LONG"). The diverter parks with
  `direction=strategy_obj.direction` (L1045), so the two agree unless a parked candidate's direction differs from its
  strategy's (A08's production of the parked values).
- **O-07** (scope 2, bounds) | The `else 0.0` branch of `sl_distance_pct` (L1850) cannot be reached after the entry <= 0
  reject (L1786).
- **O-08** (scope 1, direction strings; context for P01-S019 and S142) | Other private side parsers outside A09's files:
  `orders/slippage_recorder.py` L40-41 (A11; `(side or "").upper()`, no strip, `None` gives False),
  `sr_detector/retest_confirm.py` L50-51 (A08; strips), and the processor's side mapping L1035 and display mapping L532
  (A06).
- **O-09** (scope 5, optional) | The strategy fields that bound T-07's effect, `entry_start_time` and `entry_end_time`, are
  not in P01-S129's table: committed "09:25" in all 16 files, "15:00" in 15 and "11:00" in `pb01_breakout_retest` (L72-73);
  read by A01's `is_entry_allowed_for_strategy` (`core/market_windows.py` L169-175). P01-S110 cites A02 T-11 for them.

No omission was found in the price_math caller list (P01-S052), the inherited items (all 13 named in BRIEF_P01 are
covered), the configuration keys named in BRIEF_P01, or the per-path table's four admission paths.

## 4. Totals by verdict

| Verdict | Count | Statements |
|---|---|---|
| CONFIRMED | 146 | all statements not listed below (13 with a Note: S015, S019, S026, S041, S061, S072, S095, S101, S110, S129, S137, S141, S142) |
| CORRECTED (substantive) | 1 | P01-S103 (the shadow allocator row of the per-path table) |
| CORRECTED (minor) | 10 | P01-S012, S014, S017, S018, S027, S087, S092, S100, S120, S122 |
| NOT SUPPORTED | 0 | none |
| Total | 157 | P01-S001 to P01-S157, no gap, no duplicate |

Omissions: 9 (O-01 to O-09). Drafter's points: (a) no statement depends on executing legacy code, every example confirmed,
one explanation corrected (S012); (b) no D-44 P5 breach, S127 the furthest into another topic's content; (c) P2 respected,
A06-09 OPEN, A08-29 not answered, one wording point (S110).

## 5. Check status

- Blocks 1 to 7, sections 2 to 4 complete; the draft was not edited; nothing here is a project record or a decision.

<!-- CHECK-END -->
