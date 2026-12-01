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

<!-- CHECK-CONTINUES -->
