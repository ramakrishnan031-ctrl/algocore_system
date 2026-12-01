# A09 P04 — Fund manager: reservation, commit and release — CHECK

Helper working file under the D-44 working method; not a project record. Checker for part P04 of Phase 1 topic A09.

| Field | Entry |
|---|---|
| Part and role | P04; CHECK helper (second helper). The draft `A09_P04_FUND_MANAGER_LIFECYCLE_DRAFT.md` (P04-S001 to P04-S136) is checked statement by statement and is not edited. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone, read with Read, grep, sed and awk only; nothing run, imported, tested or installed; no endpoint contacted. |
| Records read | Decision Register D-44; Master System Investigation Index entries A09 to A12 and Appendix A; A01 AUDIT M-28; A02 AUDIT K-06, K-07, K-08; A03 AUDIT H-04, H-10, P-11, P-12, P-28, Q-06, Q-18, Q-43, R-05, R-07, U-01, U-08; A04 AUDIT CG-07, CG-15, RL-16, OA-10; A06 AUDIT PQ-02, EV-03, EV-04, EV-05, ET-03, ET-13, XA-01; A08 AUDIT RT-05; the checked parts P01 and P02 (`A09_P01_CHECK.md`, `A09_P02_CHECK.md`) where the draft cites them. |
| Brief correction applied | `orders/cnc_gtt_monitor.py` belongs to A11 in the approved index (entry A11, Paths), not A12 as the P04 brief says; the draft follows the index (P04-S115), which is right. |
| Started | 01-Dec-2026 13:59 IST |

## 0. Verdicts and method

- **CONFIRMED**: the statement holds at the cited lines (or at lines that differ only trivially, noted). A "Note" adds
  precision without making the statement wrong.
- **CORRECTED**: something in the statement is wrong or materially incomplete; the correct fact and the baseline lines
  are given. "(lines only)" marks a correction of line references with the fact unchanged.
- **NOT SUPPORTED**: the evidence does not support the statement.
- Lines without a path are in `capital/fund_manager.py`. Arithmetic is plain numbers by hand (INTERPRETATION, never
  runtime evidence). No statement of the draft was found to rely on executing legacy code (item (f) of the task):
  every behavioural claim is read from the code; the few that rest on Python language semantics (P04-S040 `math.isnan`
  on a very large `int`; P04-S068 `re.search(r"qty=(\d+)", ...)` on `qty=10.0` and on a negative number) are general
  language facts, not executions of legacy code.

<!-- END OF SECTION 0 -->

## 1. Statements P04-S001 to P04-S025

**P04-S001** — CONFIRMED. `wc -l` gives 2,583. L78-83 (`math`, `threading`, `time`, `uuid`, `dataclass`, `typing`),
L85, L86, L87, L88, L89, L90, L91, L93-94 (`TYPE_CHECKING` import of `KillSwitch`), L160 (`PRODUCT_TO_INTENT as
_PRODUCT_TO_INTENT`, after the constants). Note: L76 also has `from __future__ import annotations` (not listed;
immaterial).

**P04-S002** — CONFIRMED. L4-7; FM1 to FM20 at L9-68 (FM2 L12-13, FM3 L14-15, FM4 L16-17, FM5 L18, FM6 L19-20, FM7
L21, FM10 L25-30, FM12 L32-33, FM14 L35, FM17 L38, FM20 L60-68); L70-74 with "Does not deduct broker costs (caller
passes net values)" at L73. The quotations match the text (ellipses mark omitted words only).

**P04-S003** — CONFIRMED. L100, L101, L102, L106, L108-109. Text search: `_ALL_INTENTS` is read only at L319;
`_VALID_DIRECTIONS` only at L1256 and L1259.

**P04-S004** — CONFIRMED. `signals/signal_processor.py` L782-800: the import sits in a `try` (L791-799) whose `except
Exception: pass` falls through to `return None` (L800); docstring L785-787 as quoted. The sizer's own copies:
`capital/position_sizer.py` L49-54 (`_VALID_INTENTS`, `_INTRADAY_INTENTS`), P02-S118 CONFIRMED in `A09_P02_CHECK.md`.

**P04-S005** — CONFIRMED. L157; FIX-113 comment L149-156 (paper ±0.05-0.50, live ±0.10-0.50, "1.0 rupee catches
genuine errors (10+ rupee drift)"); readers L1500-1501 and L2427-2464 (three `tolerance=_INVARIANT_TOLERANCE`
arguments, L2439, L2453, L2464); `capital/invariant.py` L49 `_DEFAULT_TOLERANCE: float = 0.01`. A repository grep finds
the name in code only in the fund manager (other hits are legacy documents).

**P04-S006** — CONFIRMED. L163-175; uses L1116, L2218, L2221, L2278, L2280, L2284 only; `orders/mis_autosquareoff.py`
L134 defines an unrelated `_row_get(row, key, default=None)`.

**P04-S007** — CONFIRMED. L112-146 (L138-139; L140-141 with `delivery = 1.0` giving `(0.0, 1.0)`; L142-143; L144-146);
`main.py` L2702-2708 (only non-test caller), L2718-2723.

**P04-S008** — CONFIRMED. INTERPRETATION sound: on the enabled branch the result is `(1.0 - delivery, delivery)` (L146),
so its sum is 1.0 up to float rounding, far inside the 1e-9 tolerance (L324). `core/config_loader.py` L382-387 checks
each value for `0 < v < 1`; `core/config_auditor.py` reads `intraday_bucket_pct` only to format a finding message (L282-294),
not to sum. Committed 0.70 and 0.30 at `config/system_config.yaml` L197-198.

**P04-S009** — CONFIRMED. `config/system_config.yaml` L199 (false), L142 (`force_intraday_only: false`), L149
(`trade_type: BOTH`), L155 (`delivery_enabled: true`); `main.py` L2695-2701. Note: the `main.py` comment at L2692 ("While
force_intraday_only=true (current state)") is stale against the committed file (HISTORICAL; A01's file).

**P04-S010** — CONFIRMED. L182-188, L191-196, L199-204, L207-222 (eleven fields: total, six bucket values,
`daily_realized_pnl`, `ts` with the comment at L217, two carries defaulted 0.0 at L221-222).

**P04-S011** — CONFIRMED. L568-577 (`margin=total_margin`, `bucket=bucket`); L824-833 (existing ID,
`margin=additional_margin`, bucket); L543-553 (0.0 and ""); L1363-1368 (`reservation_id=""`); `release` returns `bool`
(L637, L653, L687). Call sites read only `success`, `reason_if_failed`, `reservation_id`:
`signals/signal_processor.py` L1337-1340, L2167-2170, L2498-2500.

**P04-S012** — CONFIRMED. `@dataclass` (not frozen) L229, class L230-241, `slm_buffer` L240, `strategy` L241. Exactly
three constructions (text search for `_Reservation(`): L2177-2189 (all eleven fields), L744-755, L858-869 (neither
passes `strategy`). Comments L856, L743; docstring L1551-1553.

**P04-S013** — CONFIRMED. L248-268 (`leverage_map.get(intent, 1.0)` L267, `(qty * price) / leverage` L268); callers
L558, L941-943, L1409, L519; method L497-519 with the H-3 docstring L503-518. Non-test importers of
`capital.fund_manager` take `FundManager` (`main.py` L52, `orders/eod_squareoff.py` L55, `orders/order_placer.py`
L226, `orders/order_reconciler.py` L73, `capital/position_sizer.py` L43), `CapitalSnapshot` (`capital/risk_engine.py`
L68), `resolve_bucket_allocation` (`main.py` L52) or the two intent sets (`signals/signal_processor.py` L792-793); none
imports the module function.

**P04-S014** — CONFIRMED. L2337-2342; L557, L1263. `commit_to_used` prices with `res.intent`, which comes from `reserve`
(validated) or from the restore (`"INTRADAY"`/`"DELIVERY"`, L2275), so the 1.0x default is reachable only through the
method `required_margin` (A10's two calls, `orders/order_placer.py` L971-973, L1224-1225).

**P04-S015** — CONFIRMED. L294-310 (defaults at L299, L300, L304, L305-308, L309).

**P04-S016** — CONFIRMED. L312-318; L340 `dict(leverage_map)`; `main.py` L2678-2683 builds one dict passed to the fund
manager (L2728) and to the sizer (L2842).

**P04-S017** — CONFIRMED. L319-323, L324-328, L329-332.

**P04-S018** — CONFIRMED. L311-341 contain no check of the leverage values, of extra keys, of each percentage's range or
of `slm_margin_buffer_pct`. Loader bounds: `core/config_loader.py` L235-247 (finite), L292-327 (`LeverageMapConfig`,
DELIVERY pin L317-327), L389-409 (within `leverage_safety`); `slm_margin_buffer_pct` has no validator (L345; validators
exist only at L357, L365, L374, L382, L389).

**P04-S019** — CONFIRMED. L334-344, L348-352, L354, L358-362, L2566, L365-375, L397-398, L401, L404, L412, L420-422.
`self._bus`: assignment L335, sole use L1532.

**P04-S020** — CONFIRMED. `main.py` L2718-2736; `leverage_map` L2677-2683; `_make_daily_loss_cb` L2729-2734; no
`on_critical_failure` or `slm_margin_buffer_pct` argument. The other `on_critical_failure=` arguments belong to
`LiveFeedManager` (`main.py` L2927, argument L2930) and `OrderMonitor` (L2998, argument L3006). A02 K-08 records the
buffer key as not passed.

**P04-S021** — CONFIRMED. L354; property L426-443 returning `self._lock` (L443); docstring L428-442 as quoted.

**P04-S022** — CONFIRMED. Every lock line named holds (L456, L540, L648, L703, L810 after L807-808, L933, L1099 and
L1141, L1154, L1191, L1261 after L1256-1260, L1420, L1559, L1575, L1588, L1596, L1624, L1634, L1645, L1656, L1665,
L1681, L1693, L1767). `today_realized_pnl_carryover` (L1938-1965) and the method `required_margin` take no lock. Note:
the `portfolio_lock` property (L426-443) also takes none (it returns the lock); `prune_unrealized_mtm` builds its `keep`
set before taking the lock (L1680-1681).

**P04-S023** — CONFIRMED. L1099-1128, L1133-1134, L1135-1142; L1191-1200, L1201-1202; comments L1129-1132 and L1201.

**P04-S024** — CONFIRMED. `core/state_store.py` L531 (`BEGIN IMMEDIATE`); L1599; L1275 → L1397; L1346; L1105, L1112;
L1156; L1193-1199; L1697 then L1702; callback L1356-1361 inside the `with` block opened at L1261. Note: `commit_adopted_entry`
also reads at L1101 (`_resolve_reservation_id`, a store lookup when the row has no `reservation_id`, L2221-2223), and
`rehydrate_from_open_trades` reads under the lock (L1788, L2002, L2012; part P05's).

**P04-S025** — CONFIRMED. L616, L677, L760, L873, L978, L1162, L1331; `commit_adopted_entry` and
`release_adopted_reservation` reach the check through L1134 and L1202. `initialize` and `reset_daily_pnl` contain no
call.

<!-- END OF BLOCK 1 (P04-S001 to P04-S025) -->

## 2. Statements P04-S026 to P04-S050

**P04-S026** — CONFIRMED. Captures and post-lock handling: L615-634, L676-686, L759-769, L872-891, L1161-1169,
L1330-1373; `commit_to_used` L994-995 inside the outer `except` (L986). `_handle_invariant_violation` L2473-2516:
telemetry, `hard_kill` in its own `try` (L2493-2503), then `on_critical` in its own `try` (L2509-2516). No rollback
code exists in any mutator. `main.py` wiring as P04-S020.

**P04-S027** — CORRECTED (lines only). The facts hold: `_write_ledger` L2520-2574, fifteen inserted columns
(L2555-2567), `self._store.transaction()` L2552, telemetry L2571, log and re-raise L2572-2574; writers L470, L586,
L660, L729, L840, L956, L1302, L1440, L1704. Correct schema lines: the table is `core/schema.sql` L518-542 (not
L518-541); `entry_type` is L521 and its CHECK spans L522-524 (the eight values on L523-524, `TOP_UP` on L524), not
"CHECK L521-523".

**P04-S028** — CONFIRMED. Each pair as named (L468/L477, L584/L600, L658/L673, L727/L740, L838/L852, L954/L972,
L1300/L1323, L1438/L1449, L1702 with no in-memory change); every INSERT precedes its mutation, so an INSERT exception
leaves memory unchanged. Restore path L2237-2307 writes no row (docstring L2245-2248).

**P04-S029** — CONFIRMED. Each row of the table matches the `_write_ledger` arguments at the cited lines, with the
defaults of L2529-2536 (`signal_id`, `reservation_id`, `reason`, `direction`, `trade_id` None; `margin_delta`,
`pnl_delta`, `costs` 0.0) for the cells marked "—" or 0.0.

**P04-S030** — CORRECTED (lines only). The facts and the INTERPRETATION hold; several line references are off. Correct
lines: `amount` comment `core/schema.sql` L525 (not L524); `balance_before`/`balance_after` comments L527-528 (not
L526-527); `trade_id` comment L535 (not L533); `pnl_delta` comment L537 (not L535); RESET_PNL's `balance_before` and
`balance_after` are L1707-1708 (not L1706-1707; L1706 is `bucket`); the store docstring naming RELEASE_USED and RESET_PNL
is `core/state_store.py` L2664-2666 (not L2663-2665). Lines that hold: buffer release `amount` L730, `release` L661,
COMMIT call L954-968 without `trade_id`, RESET_PNL `pnl_delta` L1710, `scripts/eod_broker_reconcile.py` L441-457 (the
query at L450, "total" at L452). Note: the index (Appendix A) assigns `scripts/eod_broker_reconcile.py` to A12, so "the
script owner" is A12.

**P04-S031** — CONFIRMED. L445-495: guard L457-465; INIT row L468-476; L477-488; log L490-495; no validation of
`broker_balance`; no invariant call. Only non-test caller `main.py` L2761; seed L2754-2760.

**P04-S032** — CONFIRMED. L2337-2342; L2344-2345; L2353-2387 (each tests `bucket == _INTRADAY_BUCKET` only); L2347-2348
and L2350-2351 have no caller (text search: definitions only); `_bucket_base` L2311-2335 used at L1454-1455 and
L2434, L2448 only.

**P04-S033** — CONFIRMED. RESERVE rows get `bucket=bucket` from `_bucket_for_intent` (L557, L588); the restore reads
the row's bucket (L2270).

**P04-S034** — CONFIRMED. L2578-2583; calls at L541, L649, L704, L811, L934, L1100, L1155, L1192, L1262, L1421, L1768
(text search). Note: `get_live_reservations` (L1543-1560) and `today_realized_pnl_carryover` (L1938-1965; by design,
docstring L1953-1954) also skip it; the draft's "not by" list omits them, without effect on the statement.

**P04-S035** — CONFIRMED. L521-529; docstring L530-539.

**P04-S036** — CONFIRMED. Steps (1) to (13) at L541, L543-547, L548-555, L557, L558, L562-563, L565, L567-577,
L581-582, L584-595, L600-612 with L2175-2189, L615-620, L622-629 (L626 comment), L631-634.

**P04-S037** — CONFIRMED. L581 (`uuid.uuid4().hex[:16]`); L2177 assigns without a membership test.

**P04-S038** — CONFIRMED. L558-563, L587, L593; `config/system_config.yaml` L207-211; buffer 0.05 from L309 (not
passed). Arithmetic: 10 x 2,500 / 5 = 5,000.00; x 0.05 = 250.00; total 5,250.00 = 21 % of 25,000; DELIVERY 25,000.00 +
1,250.00 = 26,250.00.

**P04-S039** — CONFIRMED. L557, L565, L567; docstring L134-136. Note (omission O-06 below): a bucket's availability can
also fall below zero at a close, through `release_used` (L1324 adds margin plus a possibly negative net P&L), and at a
restore (omission O-03), not only through a negative commit excess.

**P04-S040** — CONFIRMED. L543-558: only the type and the finiteness are tested. The `except TypeError` (L554-555) is
not reachable by `int`/`float` values; an `int` too large for a float makes `math.isnan` raise `OverflowError`
(language fact), which is not caught. Negative inputs: `total_margin > avail_before` (L567) passes, `_bucket_deduct_avail`
raises the availability and `_bucket_add_reserved` makes reserved negative (L2175-2176); below −1.0 the per-bucket
guard (L2427-2440 or L2441-2454; `capital/invariant.py` L232-233) raises and the violation is handled after the lock
(L632-634). A04 OA-10 Owner: "A04 (A09 for a quantity ceiling)".

**P04-S041** — CORRECTED (interpretation). The FACT part holds: `ValueError` from L557 and any `_write_ledger`
exception (L584-595) precede the state change; after a violation the record is in `_reservations` (L600-612) and in the
ledger, `hard_kill` has been called (L632-633 → L2493-2498) and the caller gets the exception (L634); A06's handler then
has no ID to release (`signals/signal_processor.py` L1340 is not reached). Correct interpretation of the last clause:
the signal lookup is not a route back in practice. Every non-test caller of `get_reservation_id_for_signal` starts from
a `trades` row (the EOD cancel's pending trades, `orders/eod_squareoff.py` L864-910; `_resolve_reservation_id`'s trade
row, L2214-2224; the replay's open trades, L2002), and no trade row is created for a signal whose `reserve` raised
(the placer, which creates it, is never called). So no non-test code releases such a record in the running process; it
holds availability and both counts until the next restart, when it leaves memory (P04-S102). BL-3 check 7 sees it among
the live reservations but only compares margins (`orders/order_reconciler.py` L4016-4039; part P05).

**P04-S042** — CONFIRMED. `signals/signal_processor.py` L1327-1338, L2157-2168, L2490-2499; L1201
(`f"REJECTED_{rej.check}"`); `ops_dashboard/backend/readers/db_reader.py` L53-57 (`REJECTED_RESERVE_FAILED` in
`_CAPITAL_REJECT_STATUSES`). `reserve` makes no broker call (L521-635).

**P04-S043** — CONFIRMED. No `self._log` call in L521-635 (text search of the range).

**P04-S044** — CONFIRMED. L611, L2188; no strategy column in the INSERT (L2555-2560); restore L2288-2298 and replay
L2105-2115 pass neither `slm_buffer` nor `strategy`. (The effect on the per-strategy cap: see the correction at
P04-S104.)

**P04-S045** — CONFIRMED. L562, L610, L2187; comment L560-561; `config/system_config.yaml` L203 and L204 as quoted.

**P04-S046** — CONFIRMED. L562-567; consistent with P02-S120 as CORRECTED in `A09_P02_CHECK.md` (L437-445 of that
file: any binding rung within about 5 % below the capital rung, with a weight of 1.0).

**P04-S047** — CONFIRMED. L637-687 as described; `_apply_release` L2191-2195; docstring L638-647.

**P04-S048** — CONFIRMED. L656, L661, L668 use `res.margin`; no `self._log` call in L637-687.

**P04-S049** — CONFIRMED. L651-653; the EOD cancel reads the result (`orders/eod_squareoff.py` L910-916); the other
callers call `release` as a statement (`signals/signal_processor.py` 21 sites, `orders/order_placer.py` L1991, L4452,
`orders/order_reconciler.py` L2660), and the reconciler also discards the `bool` that `release_adopted_reservation`
returns (L4334, L4362).

**P04-S050** — CONFIRMED. L651-653 (presence only); L935-939 with L986-1040; L1105-1112, L2253-2268. A06 EV-04's
heading and text use the phrase "a second capital owner".

<!-- END OF BLOCK 2 (P04-S026 to P04-S050) -->

## 3. Statements P04-S051 to P04-S075

**P04-S051** — CONFIRMED. `git grep -c release_slm_buffer` (whole repository, mandatory exclusions): fund manager 5
hits, `docs/audit/integrity_audit_2026.md` 1, `docs/audit/q9_money_path_coverage_map_18jul2026.md` 1,
`docs/audit/system_security_audit_02jul2026.md` 1, `tests/unit/test_phase19_batch2.py` 3 (L83, L177, L181). Note: the
five fund-manager hits are the comment in `reserve` (L561), the definition (L689), two log keys (L708, L715) and the
invariant label (L760); "definition, docstring and log keys" is loose wording, without effect.

**P04-S052** — CONFIRMED. `docs/audit/system_security_audit_02jul2026.md` L152 and `docs/audit/integrity_audit_2026.md`
L2049-2052 as quoted (the source uses an em dash where the draft writes "--");
`ops_dashboard/backend/readers/db_reader.py` L501-503; A04 OA-10's "Actual behaviour" field: "No non-test caller is
shown to pass ... "SL-M"".

**P04-S053** — CONFIRMED. L705-718, L727-737, L740-741, L744-756, L759-764; after the lock the violation is handled
first (L767-769), then the INFO line and `True` (L771-779).

**P04-S054** — CONFIRMED. L744-755 (no `strategy`); replay L2134-2144. Arithmetic checked: reserve 5,250.00 (buffer
250.00); buffer release → record 5,000.00; fill at 2,500 → actual 5,000.00, excess 0.00. Live: availability −5,000.00,
used +5,000.00 (balanced). Replay: RESERVE −5,250.00, buffer RELEASE not applied, COMMIT pops 5,250.00 from reserved,
used +5,000.00, excess 0.00 → the three balances are 250.00 short of the total → end-of-replay violation. Not reachable
(no caller).

**P04-S055** — CONFIRMED. L562-563, L941-947, L2197-2210; at a fill price p' the excess is non-negative exactly while
p' ≤ 1.05 × the reserved price (same quantity and intent).

**P04-S056** — CONFIRMED. L781-786; docstring L787-806.

**P04-S057** — CONFIRMED. L807-808, L810-817, L819-833 (no state change, no log), L835-849, L851-853, L855-869,
L871-877, L879-886, L888-891.

**P04-S058** — CONFIRMED. `orders/order_placer.py` L1194-1290 (only non-test caller, L1230); `main.py` L3081
(`broker_adapter`); `_fetch_ltp` L4036-4058 returns `None` unless the LTP is positive (L4058); L1203-1209; L585, L668
(default 0.005; `main.py` L3061-3087 passes no `price_drift_threshold`); L1224-1226; L1228-1234 (reason
`f"price drift {drift_pct*100:.2f}% → ₹{current_ltp:.2f}"`); L1236-1258; release L4452; L1261; trade row L971-973 and
L993-1010 before the check.

**P04-S059** — CONFIRMED. `orders/order_placer.py` L1274-1276 (re-raise `OrderRejectedError`), L1277-1289 (log with
"proceeding with original price"). Note: after a `CapitalInvariantViolation` the TOP_UP row and the record's raised
margin stay applied (P04-S026), while the placer keeps the pre-drift `entry_price` (L1261 is not reached).

**P04-S060** — CONFIRMED. L267-268; `orders/order_placer.py` L1224-1228 and the comment at L1272. With a positive
quantity and leverage, `additional_margin > 0` exactly when the LTP exceeds the entry, for either side.

**P04-S061** — CONFIRMED. L858-869 (no `strategy`), L1588-1589; `signals/signal_processor.py` L760-772 (effective
L772). Arithmetic checked: `open_partial` 0, `active_incl_pending` 1 (the topped-up PENDING_FILL trade), tagged
reservations 1 → `max(0 + 1, 1) + 1 = 2`; with the tag kept, `max(0 + 2, 1) + 1 = 3`; a cap of 2 rejects only when
effective > 2 (L773), so the third entry is admitted in that window.

**P04-S062** — CONFIRMED (traced line by line; exact arithmetic below). The statement's facts, arithmetic and
conclusion hold.

- Live path. `reserve(…, 10, 2500.0, "INTRADAY", …)`: base 10 x 2,500 / 5 = 5,000.00 (L558), buffer 250.00 (L562),
  total 5,250.00 (L563); RESERVE row `amount` 5,250.00 (L584-595); `_apply_reserve`: availability −5,250.00, reserved
  +5,250.00, record margin 5,250.00 (L2175-2189). The placer's top-up: 10 x 2,520 / 5 − 10 x 2,500 / 5 = 5,040.00 −
  5,000.00 = 40.00 (`orders/order_placer.py` L1224-1226); `top_up_reservation`: TOP_UP row +40.00 (L838-849),
  availability −40.00, reserved +40.00 (L852-853), record margin 5,290.00 (L857-869). `commit_to_used(rid, 2520.0,
  10)`: actual 5,040.00 (L941-943); excess 5,290.00 − 5,040.00 = 250.00 (L947); COMMIT row `amount` 5,040.00 with
  `balance_after − balance_before` = 250.00 (L951-968); `_apply_commit`: reserved −5,290.00, used +5,040.00,
  availability +250.00 (L2206-2210). Net: availability −5,040.00, reserved 0.00, used +5,040.00: balanced.
- Replay after a restart with the trade OPEN or PARTIAL. `initialize` re-seeds (L477-488). `_replay_open_trade` reads
  the chain by `ledger_id` (L2012-2022): RESERVE → `_apply_reserve(margin=5,250.00)` (L2102-2117); TOP_UP → the `else`
  branch records the anomaly "unexpected entry_type='TOP_UP' … not applied" (L2134-2144) and applies nothing; COMMIT →
  `actual_margin` 5,040.00 (L2126), `excess` = `balance_after − balance_before` = 250.00 (L2127), `_apply_commit` pops
  the record of margin 5,250.00 (reserved −5,250.00), used +5,040.00, availability +250.00 (L2128-2132, L2206-2210).
  Net: availability −5,000.00, reserved 0.00, used +5,040.00, so availability + reserved + used rises by 40.00 while
  `_total` does not move (the carry block L1831-1837 touches the positional bucket only; Phase 2, L1864-1872, adds each
  P&L to both an availability and `_total`, so it keeps the offset).
- The check. `_check_invariant("rehydrate", "BL-1")` (L1878-1883): the per-bucket guards run only when a partition is
  below −1.0 (L2427-2454); the global `assert_capital_invariant` (L2455-2465) rounds both sides to 2 dp and raises when
  `abs(lhs − rhs) > tolerance` (`capital/invariant.py` L185-189): delta 40.00 > 1.0 → `CapitalInvariantViolation`,
  captured (L1880-1881); after the lock `_handle_invariant_violation` runs (L1886-1887: telemetry, then `hard_kill`
  through the wired kill switch, `on_critical` None), then `CapitalStateInconsistent` is raised (L1888-1893).
- Crash route: the restore re-applies the RESERVE amount 5,250.00 (L2259-2298), the commit's excess is 5,250.00 −
  5,040.00 = 210.00, live availability −5,040.00 and used +5,040.00, and a later replay gives −5,250.00 + 210.00 =
  −5,040.00: no offset, as the draft says.

Precision added (none changes the verdict): (i) interface, A01's: `main.py` L2814-2825 catches
`CapitalStateInconsistent`, logs CRITICAL `capital_state_inconsistent`, closes the store and returns 3, so the boot
stops at every restart while such a trade stays OPEN or PARTIAL, after `hard_kill` has been called; (ii) the timeout
route of `commit_adopted_entry` (record still in memory at 5,290.00) commits with excess 250.00 like the normal path and
has the same offset; only the crash route lacks it; (iii) offsets of several topped-up trades add, so trades each
topped up by 1.0 rupee or less can still fail together; (iv) the positional bucket keeps the offset too: DELIVERY 10 at
2,500 reserves 26,250.00, a drift to 2,520 tops up 200.00 (26,450.00), the fill commits 25,200.00 with excess 1,250.00;
replay: availability −26,250.00 + 1,250.00 = −25,000.00, used +25,200.00, and the carry 25,200.00 is added to both the
positional availability and `_total` (L1832-1837): lhs − rhs = +200.00 → failure (whether a DELIVERY entry reaches the
placer's drift check is A10's).

**P04-S063** — CONFIRMED. L894-899; docstring L900-931 as quoted (L910, L912-917).

**P04-S064** — CONFIRMED. L932-934, L935-939, L941-943, L944-947, L949-968, L972-976 with L2197-2210 (availability
changed only `if excess != 0.0`, L2209-2210), L978 (not captured), L980-985.

**P04-S065** — CONFIRMED. L941-947, L2206-2210. Arithmetic: full fill 5,000.00 to used, 250.00 returned; partial 6 x
2,500 / 5 = 3,000.00 to used, 2,250.00 returned.

**P04-S066** — CONFIRMED. No validation in L932-985. Note: for a NaN price the per-bucket guards do not fire (NaN
comparisons are false, L2427-2443), but the global call's INV6 guard raises because `value >= -tolerance` is false for
NaN (`capital/invariant.py` L155-160, L232-233); an infinite price trips the per-bucket guard. Either way BL-4 follows.

**P04-S067** — CONFIRMED. L941-943, L957; L1264-1277. Note: within one process `self._leverage_map` is assigned only
at L340 and never changed, so the commit's leverage equals the reservation's for the same intent; the two differ only for
a record restored after a restart under a changed map or a bucket-derived intent (P04-S079, P04-S080), which is the
restart case M-C7 addresses.

**P04-S068** — CONFIRMED. L963-966; `core/state_store.py` L2714-2719 (regex at L2716), docstring L2691-2692; A03 Q-43
row (MATCH; A09; A03). The formatting cases are language facts.

**P04-S069** — CONFIRMED. L2206 (pop); `orders/order_placer.py` L1849 (`_on_order_partially_terminated`), L2040
(`_on_order_status_changed`, note text at L2034), L2118 (`_handle_entry_fill`). OPEN QUESTION correctly left to A10.

**P04-S070** — CONFIRMED. L562-563, L947, L2209-2210; with no caller of `release_slm_buffer`, the excess (or a full
release) is the only return route of the buffer.

**P04-S071** — CONFIRMED. `orders/order_placer.py` L1849, L2040, L2118 (statements); `orders/order_reconciler.py`
L4447, L4501 (statements).

**P04-S072** — CONFIRMED. Comment L944-946; L947, L2209-2210; L2427-2440; `capital/invariant.py` L232-233. Arithmetic
checked: 10 x 100 / 5 = 200.00 + 10.00 = 210.00 reserved, availability 0.00; fill at 106: 212.00, excess −2.00,
availability −2.00 < −1.0 → violation at L978 → L994-995 (BL-9) and L1020-1028 (BL-4). P01-S103 and P02-CHECK O-02
support the two reachability examples.

**P04-S073** — CONFIRMED. L932, L986-1040 as described (L994-995; L1006-1019; L1020-1034; L1035-1039; L1040);
`_handle_invariant_violation`'s `triggered_by` L2497; docstring L926-928.

**P04-S074** — CONFIRMED. L932-933; comment L987-988.

**P04-S075** — CONFIRMED. L935-939, L986-1040; the recovery guards L1105, L1122-1128.

<!-- END OF BLOCK 3 (P04-S051 to P04-S075) -->

## 4. Statements P04-S076 to P04-S100

**P04-S076** — CONFIRMED. `orders/order_placer.py` L1848-1863, L2039-2054, L2117-2135; `orders/order_reconciler.py`
L4446-4451, L4500-4503; docstring L910. Note: the first placer handler carries a similar comment ("commit_to_used has
already fired hard_kill (BL-4)", L1863), and so does the reconciler at L4449-4450; "the last with the comment" is true
but not exclusive.

**P04-S077** — CONFIRMED. Block comment L1042-1050 as quoted.

**P04-S078** — CONFIRMED. L1052-1142: L1100, L1101 with L2214-2224, L1105 with L2226-2235 (guarded by `if rid and`),
L1106-1110, L1112, L1113-1118, L1122-1127, L1128, L1133-1134, L1135-1142; docstring gates L1070-1092.

**P04-S079** — CONFIRMED. L2237-2307: L2253-2257, L2259-2268, L2270-2275, L2278-2286, L2288-2298 (no `slm_buffer`,
no `strategy`), L2299-2306. Note: the symbol falls back to "" (L2278), the quantity to 0 and the price to 0.0; the
record's `signal_id` and `ts` come from the ledger row (L2296-2297). See omission O-03 (no availability test before the
re-application).

**P04-S080** — CONFIRMED. L2275, L941-943. Arithmetic: 10 x 600 / 5 = 1,200.00 against 10 x 600 / 6 = 1,000.00. Note:
with the buffer the original COVER_ORDER RESERVE row holds 1,050.00, so the restored commit at the same price has an
excess of 1,050.00 − 1,200.00 = −150.00, which reaches the per-bucket guard if the bucket has less than about 149.00 of
slack (P04-S072's mechanism).

**P04-S081** — CONFIRMED. L2253-2268 (memory and the first RESERVE row only); L1105 before L1112; L1193-1200 has no
COMMIT or RELEASE test.

**P04-S082** — CONFIRMED. L1144-1170.

**P04-S083** — CONFIRMED. L1172-1202; docstring L1183-1187.

**P04-S084** — CONFIRMED. Arithmetic on `margin_delta`: RESERVE +R, RELEASE −R, second RELEASE −R → −R. After a COMMIT
the record is absent (L2206), the restore re-applies the RESERVE and `release()` returns it, writing a RELEASE row after
the COMMIT while `used` keeps the committed margin. Gates: `orders/order_reconciler.py` L4329-4332 and L4436-4442 (also
L4358 in `_recovery_fail_dead` and L4493-4499 in `_recovery_flatten_under_kill`; `_recovery_defer_resting` has none,
its restore being idempotent). See omission O-04 for how BL-3 check 7 would see such a restored record.

**P04-S085** — CONFIRMED. L1191-1202: no claim between L1200 and the lock taken again inside `release()` (L648).

**P04-S086** — CONFIRMED. L1204-1214; docstring L1215-1255 as quoted.

**P04-S087** — CONFIRMED. L1256-1260, L1261-1263, L1275-1277, L1281-1285, L1287-1288, L1299-1320, L1323-1326,
L1330-1334, L1335-1361, L1363-1368, L1370-1373.

**P04-S088** — CONFIRMED. L1275-1326. Arithmetic: LONG (2,520 − 2,500) x 10 = 200.00, net 170.00; used −5,000.00,
availability +5,170.00, total +170.00; SHORT −200.00, net −230.00.

**P04-S089** — CONFIRMED. L1376-1409 (WARNING when the store returns `None` or a non-positive quantity, L1402-1408;
fallback L1409, silent with `trade_id=None`); comments L1264-1274; docstring L1383-1395.

**P04-S090** — CONFIRMED. `core/state_store.py` L2682-2722 (L2699-2703, L2705-2711, L2714-2719, L2720-2721, no `try`);
`orders/order_placer.py` L996-1010 (`reservation_id=reservation_id`, L1009). A03 Q-18 Owner: "A09 (caller); A03
(method contract)".

**P04-S091** — CONFIRMED. L1285; `orders/order_placer.py` L2449-2458 (charges from the cost calculator, 0.0 on failure,
L2343-2360); `orders/order_reconciler.py` L1366-1375 and L2470-2479 (`round_trip_costs_or_zero`, L1356-1364,
L2460-2468); `orders/cnc_gtt_monitor.py` L582-587 (L572-580). L73, L38.

**P04-S092** — CONFIRMED. L1396-1401, L1323; docstring L1386-1388.

**P04-S093** — CORRECTED (lines only). The facts and the INTERPRETATION hold: L1263; comment L2417-2418;
`orders/order_placer.py` L425-428, L2326-2338, L2947-2953; `orders/cnc_gtt_monitor.py` L584. Correct reconciler lines:
the skip on an empty intent is the condition at `orders/order_reconciler.py` L1345 (CHECK1) and L2449 (CHECK4), with
CHECK4's warning at L2496-2498; L2450 (cited) is the exit-price line.

**P04-S094** — CONFIRMED. L1335-1361; `core/state_store.py` L2647-2680 (sum of `pnl_delta` for the date; docstring
L2664-2666 names RELEASE_USED and RESET_PNL); L1347 uses `_total` after L1326.

**P04-S095** — CONFIRMED. L1340, L1345-1361; comment L1341-1344. Arithmetic checked: breach when L ≥ 0.03 x (10,000 −
L), so L ≥ 300 / 1.03 = 291.2621…; at paisa granularity 291.26 does not fire (limit 291.2622) and 291.27 does (limit
291.2619); 2.9126 % of the opening (assuming `_total` moves only by the day's net P&L). Note: the test is a level test
(L1348): whenever no reset follows a breach (for example `fire_now` raising before its step 7, the EOD instance not
wired, or the reset failing: `main.py` L794-809; `orders/eod_squareoff.py` L529-534), every later close of the day
fires the callback again while the sum stays at or below the limit.

**P04-S096** — CORRECTED (one clause; precision added). The FACT part holds: `main.py` L756-817 (CRITICAL L775-778,
notifier L780-792, `fire_now` L794-809, `soft_kill` L811-814); `orders/eod_squareoff.py` L238-288, step 7 L529-534.
The INTERPRETATION about the lock holds (the call at L1361 is inside the `with` block opened at L1261). Wrong clause:
"After step 7 the day's realized sum ... is 0.0 for the rest of the day". Correct fact: step 7 writes a RESET_PNL row of
minus the day's sum (L1702-1711), so the sum restarts at 0.0 and from then on equals the net P&L of the closes booked
after the reset (including the exits of the EOD sequence itself); the losses booked before the reset no longer count
in that figure for the rest of the day. Precision added: (i) the EOD sequence run under the fund-manager lock includes
a fixed 2-second sleep (`orders/eod_squareoff.py` L417-424) meant to let phantom fills arrive and be processed by other
threads, whose fund-manager calls then wait on the lock (omission O-02); (ii) the callback's final `kill_switch.soft_kill`
is not wrapped in a `try` (`main.py` L811-814; omission O-01).

**P04-S097** — CONFIRMED. L1256-1260, L1263, L1397, L1300-1320, L1330-1334, L1370-1373; `orders/order_placer.py`
L2459-2469 (comment L2468); `orders/order_reconciler.py` L1380-1384, L2485-2495 (comment L2486-2489);
`orders/cnc_gtt_monitor.py` L594-596; docstring L914-916. Omission O-01: a fourth route, an exception from the daily-loss
callback after the mutation.

**P04-S098** — CONFIRMED. `orders/order_reconciler.py` L1376-1379, L2480-2483; `orders/cnc_gtt_monitor.py` L588-593;
`margin_released` is read by no non-test caller (text search).

**P04-S099** — CONFIRMED. L1204-1374 has no reservation key or guard; A03 Q-06 (Owner A11, A09, A03) and A03 P-11
(CHECK1 claim) as cited.

**P04-S100** — CONFIRMED. L1543-1560; docstring L1551-1554; `orders/order_reconciler.py` L4016;
`capital/risk_engine.py` L447-458.

<!-- END OF BLOCK 4 (P04-S076 to P04-S100) -->

## 5. Statements P04-S101 to P04-S125

**P04-S101** — CONFIRMED. L1562-1576; docstring L1563-1574 as quoted; `capital/risk_engine.py` L605-607 and L660-663
(through `getattr`, inside `_run_checks` L470); `signals/signal_processor.py` L727-728.

**P04-S102** — CONFIRMED. L404, L2193, L2206 (the only pops; `_apply_release` is called only from `release`, L673, and
`_apply_commit` only from `commit_to_used`, L972, and the replay, L2128). Note: for A03 P-11 point (4) the record stays
held in the running process only when the step between the CANCELLED commit and the release fails by an exception
(for example in the lookup at `orders/eod_squareoff.py` L908, caught at L937-940); after a process stop the restart
rebuilds memory at once, as the last sentence says.

**P04-S103** — CONFIRMED. L1578-1589; docstring L1579-1587; `signals/signal_processor.py` L770 inside the
`portfolio_lock` blocks opened at L1307, L2138, L2474, before `reserve`.

**P04-S104** — CORRECTED (interpretation; substantive for the AUDIT pointer). The FACT part holds: records with
`strategy` `None` are not counted (L1589): topped-up (L858-869), restored (L2288-2298), replayed (L2105-2115) and
buffer-released (L744-755, dead code). The conclusion about A06's cap must be split by kind (cap:
`signals/signal_processor.py` L760-772, floor statuses OPEN, PARTIAL, PENDING_FILL at L763-764):
(a) a topped-up record belongs to a PENDING_FILL trade, which the floor counts; the cap undercounts only while at least
one reservation of the same strategy without a trade row (reserved-not-placed) is held at the same time, by min(number
of untagged records, number of reserved-not-placed reservations) (P04-S061's example: 1);
(b) a replayed record belongs to an OPEN or PARTIAL trade (the replay walks only those, `core/state_store.py`
L1432-1434), which the `open_partial` term already counts, so its missing tag causes no gap (a tag would count it
twice);
(c) a restored record (crash case of the recovery path; in the timeout case the original tagged record is kept, L2256-2257)
belongs to a trade in UNKNOWN_IN_FLIGHT, PENDING or PENDING_FILL (`core/state_store.py` L1577, L1609, L1628); for
UNKNOWN_IN_FLIGHT and PENDING neither term counts it, so the cap undercounts by one per such record even with no other
reservation in flight; for PENDING_FILL case (a) applies.
So the docstring's "no gap" fails after a top-up (with a reserved-not-placed reservation of the strategy in flight) and
after a crash-case recovery restore whose trade is UNKNOWN_IN_FLIGHT or PENDING; replayed records cause no gap.

**P04-S105** — CONFIRMED. L1591-1613 (no `_assert_initialized`; L1598-1599; L1601-1613). Callers:
`allocation/portfolio_allocator.py` L164 (`_capacity_snapshot`), L305 (`_run_enforce_batch`);
`capital/position_sizer.py` L357 (`_calculate`); `capital/risk_engine.py` L296 (`_approve`); `main.py` L1015 (`_run`
inside `_start_market_open_margin_sync_thread`, before L1016), L2832 (`_main_locked`); `orders/order_reconciler.py`
L3801 (`_g3_capital_drift`); `utils/startup_checks.py` L994 (`check_paper_capital_consistency`). No other non-test
caller (grep).

**P04-S106** — CONFIRMED. L1596-1613 (one lock hold; the store read at L1599 inside it).

**P04-S107** — CONFIRMED. L420-422; L1615-1625, L1627-1635, L1637-1646, L1652-1658, L1660-1672, L1674-1685;
`_MTM_STALE_AFTER_SEC` L1649-1650; comment L414-419. None writes the ledger, checks the invariant or tests
initialization.

**P04-S108** — CORRECTED (one fact). Correct: `_refresh_unrealized_mtm` (`orders/order_reconciler.py` L3621-3690)
stamps the map **fresh** (`available=True`) at L3653 when no trade is open ("Nothing open → MTM is trivially 0 and
fresh", L3652) and at L3686 when at least one trade was updated; it stamps it **unavailable** at L3640 (the open-trade
read failed), L3663 (the quote call failed) and L3682 (open trades but no usable quote), and `_reconcile` does so at
L1062 after an unhandled refresh error. The draft lists L3653 among the "unavailable" stamps. The rest holds: L3676,
L3673-3674, L3647; `capital/risk_engine.py` L695; `remove_unrealized_mtm` and `get_total_unrealized_mtm` have no
non-test caller (grep: a design document only); the INTERPRETATION stands.

**P04-S109** — CONFIRMED. L1687-1716 (L1695-1697, L1699-1711, L1713-1716); no in-memory change; docstring L1688-1691.

**P04-S110** — CONFIRMED. `orders/eod_squareoff.py` L529-534 (only caller, L531); `_fire` called from L230
(`check_and_fire`), L274 (`fire_now`), L1788 and L1887 (restart recovery); `fire_now` L238-288 (docstring L252-256 as
quoted); `orders/mis_autosquareoff.py` L10 (docstring).

**P04-S111** — CORRECTED (one clause). The first and last sentences hold (`core/state_store.py` L2676-2680; L1918-1936
selects RELEASE_USED rows with non-zero `pnl_delta` only). Wrong clause: a mid-session reset sets the realized figure
"to 0.0 for the rest of the day". Correct fact: the reset brings the day's sum to 0.0 at that moment (L1702-1711); from
then on the figure that `get_snapshot` gives the pre-trade gate and that the post-trade check reads is the net P&L of
the closes booked after the reset, so the pre-reset losses drop out of it for the rest of the day.

**P04-S112** — CONFIRMED. Every row was re-derived by grep (`self._fm.<method>`, `fund_manager.<method>`, `getattr(self._fm,
...)`, and the bare forms `fm.reserve(`/`fm.release(`, which occur only in docstrings) over non-test Python files, and
every enclosing function was checked by the nearest preceding `def` (the risk engine's L605, L660, L695 lie in
`_run_checks` L470, after its nested helper `reject` L506; `main.py` L3643 lies in `_main_locked` after the nested
`_tick_dispatcher`). All 21 processor `release` sites, the placer's L1991 and L4452, the EOD L910 and the reconciler
L2660 are listed; no non-test call site is missing for any method in the brief's scope. The table stays interface-only
(file, line, function, owner, with short argument notes), as D-44 P5 requires. The two `.release()` lock calls named
(`orders/order_reconciler.py` L656, `orders/tgt_retry_manager.py` L267) are the only other `.release()` hits.

**P04-S113** — CONFIRMED. `main.py` L1016, L2815, L2075-2078 (`compute_live_seed`, L2074). No `FundManager(`
construction exists outside `main.py` L2718 (grep), so no script or dashboard module can call a fund-manager method;
`scripts/eod_broker_reconcile.py` L441-457 and `scripts/preflight/checks/engine.py` L140 onwards read `fm_ledger`
directly.

**P04-S114** — CORRECTED (lines). The FACT holds for `reserve` (`signals/signal_processor.py` L1328-1331, L2158-2161,
L2491-2493), `commit_to_used` (`orders/order_placer.py` L1849-1853, L2040-2044, L2118-2122) and `release_used`. Correct
lines for `commit_adopted_entry`'s arguments: `filled_qty` at `orders/order_reconciler.py` L4414 (`filled_quantity`,
falling back to `quantity` when the former is missing or zero) and `avg_price` at L4415 (`average_price`); L4416 (cited)
is the broker order ID. The INTERPRETATION holds.

**P04-S115** — CONFIRMED. Index entry A11, Paths (`orders/cnc_gtt.py`; `orders/cnc_gtt_monitor.py`); A03 AUDIT Q-06
Owner "A11 (sequence and alert); A09 (capital release); A03 (...)". D-44 P5 also names A11 among the callers' topics.
The lead's correction to the brief agrees.

**P04-S116** — CORRECTED (lines only, one cell). Correct: `conditional_allocation_enabled: bool = False` is at
`core/config_loader.py` L340 (L339 is a comment line). Every other cell holds: `config/system_config.yaml` L197-199,
L203, L207-211, L213-214, L316, L325; loader L332-333, L382-387, L345, L307-315, L389-409, L317-327 (pin), L232, L229,
L787, L848-853, L807; fund-manager defaults L299, L300, L304, L309, L314-317; `main.py` L2677-2683, L2702-2708,
L2722-2723, L2727; `orders/order_placer.py` L585. See omission O-07 for the auditor's reads.

**P04-S117** — CORRECTED (citation, minor). The FACT holds: the fund manager reads no file; the three offset keys are
consumed elsewhere (`sl_limit_offset_pct` `main.py` L3021, L3030, L3829-3830; `gtt_sl_limit_offset_pct` `main.py`
L3029 → `orders/cnc_gtt.py` L62-74; `emergency_exit_buffer_pct` `main.py` L2250, L3084). Correct citation: A02 K-07
covers `emergency_exit_buffer_pct` and `sl_limit_offset_pct` only (its "Area and flow"), not `gtt_sl_limit_offset_pct`;
`product_map` spans `config/system_config.yaml` L157-162 (`BRACKET_ORDER: ""` at L162), not L157-161.

**P04-S118** — CONFIRMED. L157, L324, L581, L358, L1649, L267; `docs/pending_skipped_items.txt` L35 ("100.0 -> 0.01")
and L42.

**P04-S119** — CONFIRMED. `config/system_config.yaml` L197-198 comments; A02 K-06 ("`capital.leverage_map.BRACKET_ORDER`
is 5.0 (L211) for a product whose code is empty").

**P04-S120** — CONFIRMED. 26 rows, one per item of the brief's list (A01 1, A02 1, A03 12, A04 4, A06 7, A08 1). Each
"hands to A09" cell matches the record's text or Owner field: M-28 (fallback None at L2066 then the RESERVE row's
bucket; sites' owners include A09); K-08 (four keys incl. `slm_margin_buffer_pct` and `risk.price_drift_threshold`;
Owner A09 for `FundManager`); H-04 ("`fm_ledger` replay (A09) over a window longer than retention"); H-10 (item 3
`shadow_trades.live_status`, "A09 or A18"); P-11 ("the capital consequences of (1), (2) and (4) are A09's"); P-12 (A09
lock scope); P-28 ("the question is A09's"); Q-06 (A09 capital release); Q-18 (A09 caller); Q-43 (A09; A03); R-05,
R-07 (A09 release; capital semantics); U-01, U-08; CG-07 (A09 NET-contract readers); CG-15 (A09 and A13); RL-16 ("the
fund manager's C.1 fix keeps its lock outside such waits ... A09's", in the record's text; Owner field A04 only);
OA-10 ("A09 for a quantity ceiling"); PQ-02 (durations of drained signals' calls); EV-03 ("the reservation's fate");
EV-04; EV-05 ("what a second release does is A09's"); ET-03 ("the reservation and what other signals see while it is
held"); ET-13 (match row, release as `"entry_throttled"`); XA-01 (A09's check 10); RT-05 ("the sizing and reservation
of a second entry, interface"). The A09-side facts cited in each row hold at the statements named. IDs, owners,
classifications and statuses are not altered.

**P04-S121** — CONFIRMED. L2555 (only INSERT; no UPDATE or DELETE of `fm_ledger` in the file); `scripts/db_retention.py`
L59, L69 (365 days); L2230-2234, L2259-2266; `core/state_store.py` L2705-2709, L1287-1297, L2674-2679.

**P04-S122** — CONFIRMED. INTERPRETATION sound: no RELEASE_USED row means no `pnl_delta` for the day's sum
(L2674-2679); after a restart the replay walks only OPEN/PARTIAL trades and the live seed subtracts only today's
RELEASE_USED P&L (`main.py` L2075-2078; L1918-1936), so the P&L reaches neither the day's sum nor the seed's
subtraction. A03 P-11 cites `orders/order_reconciler.py` L1230 and L1365 (the `release_used` call itself is L1366).

**P04-S123** — CONFIRMED. INTERPRETATION sound: the replay applies a RESERVE with no COMMIT (L2102-2117) and the record
stays in `_reservations`; `release_used` then falls back (L1409, no COMMIT row) and deducts from `used` (L1323). Note:
the record also counts in `count_live_reservations` beside the OPEN trade (part P03's reading).

**P04-S124** — CORRECTED (one case). Correct for R-05: in A03 R-05 case (i) the database failure after the accepted
broker cancel rolls back both rows, so the trade stays PENDING_FILL (it has not "left PENDING_FILL"); its record stays
live until the reconciler's check 6 releases it (a PENDING_FILL trade whose broker order is absent from the open-order
list for three consecutive cycles, `orders/order_reconciler.py` L2616-2665, release L2657-2663) or until a restart. The
shared description "whose trade has left PENDING_FILL" fits P-11 point (4) and U-01 only, as the statement's own last
sentence implies. The rest holds (L404, L2191-2195).

**P04-S125** — CONFIRMED. `core/state_store.py` L1281-1298 (`ORDER BY ledger_id DESC LIMIT 1`; docstring L1283-1285);
fund-manager docstrings L1730-1731, L1995, L2216-2217; L2221-2223; `orders/eod_squareoff.py` L908-910; A06 EV-05 (c)
describes the FIX-069 re-queue and a later reprocessing of the same signal; A03 P-28 row as cited.

<!-- END OF BLOCK 5 (P04-S101 to P04-S125) -->

## 6. Statements P04-S126 to P04-S136

**P04-S126** — CONFIRMED. C.1 routes: L615-634 and the other captures (P04-S026), L932-933 with L986-988 (P04-S074),
L1129-1132 and L1201 (P04-S023); the callback at L1356-1361 runs inside the lock (opened L1261) and `main.py` L756-817
runs the notifier, `fire_now` and `soft_kill`. Note: the held sequence also includes the EOD module's fixed 2-second
sleep (`orders/eod_squareoff.py` L424; omission O-02).

**P04-S127** — CONFIRMED. `signals/signal_processor.py` L1403, L2220, L2526 (reasons as quoted); one lock acquisition
and one `_write_ledger` transaction per `reserve` and `release` call (L540, L584-595; L648, L658-669).

**P04-S128** — CONFIRMED. Order on the fused path: `reserve` L1328, alert L1370-1371, late checks L1384-1405,
throttle L1407-1418 (`release(..., "entry_throttled")` L1413; gate L2228, retest L2533); A06 ET-03 Owner names "A09
(the reservation and what other signals see while it is held)"; counts L1562-1589 and the sector sum
`capital/risk_engine.py` L447-458.

**P04-S129** — CONFIRMED (UNKNOWN / NOT ESTABLISHED correctly labelled; no runtime configuration was examined).

**P04-S130** — CONFIRMED (UNKNOWN correctly labelled). Note: a HISTORICAL claim bears on its last part, see omission
O-05.

**P04-S131** — CONFIRMED (UNKNOWN). Note: O-05 is a HISTORICAL claim about RESERVE rows without a closing row, not
about records held in a running process; the UNKNOWN stands.

**P04-S132** — CONFIRMED (UNKNOWN). The INFO key `order_placer.price_drift_top_up_success` is at
`orders/order_placer.py` L1263.

**P04-S133** — CONFIRMED (UNKNOWN). CRITICAL key `commit_to_used_failed_hard_kill` at L1011.

**P04-S134** — CONFIRMED (UNKNOWN). CRITICAL key `fund_manager.daily_loss_breach` at L1350.

**P04-S135** — CONFIRMED (UNKNOWN).

**P04-S136** — CONFIRMED (UNKNOWN). WARNING key `fund_manager.release_used_commit_unresolved` at L1403.

Points for the AUDIT (draft section 12.2; pointers, not statements): their statement references resolve. Three points
should carry this check's corrections when assembled: point 3 (P04-S104: replayed records cause no gap; the restore
gap concerns crash-case records whose trades are UNKNOWN_IN_FLIGHT or PENDING), point 10 (P04-S096, P04-S111: the
day's sum restarts at 0.0 and then carries post-reset closes) and point 14 (P04-S108: L3653 is a fresh stamp). Point 1
is supported by P04-S062 as CONFIRMED.

<!-- END OF BLOCK 6 (P04-S126 to P04-S136) -->

## 7. Omissions within the P04 brief's scope

**O-01** — FACT, INTERPRETATION (`release_used` failure routes; adds to P04-S097). The daily-loss callback is called
without a `try` (L1356-1361), after the RELEASE_USED row and the in-memory change (L1300-1326). In the wired callback
the notifier and `fire_now` are wrapped (`main.py` L780-792, L794-809) but the final `kill_switch.soft_kill(...)` is
not (L811-814). INTERPRETATION: an exception there would leave `release_used` after the mutation, with no
`ReleaseResult`, and reach the callers' broad `except` (P04-S097), where the reconciler's CHECK4 handler would log
"margin NOT freed" although it was freed (`orders/order_reconciler.py` L2490-2495). Whether `soft_kill` can raise is
A13's.

**O-02** — FACT, INTERPRETATION (precision to P04-S096 and P04-S126). The EOD sequence that the callback runs under the
fund-manager lock contains a fixed `time.sleep(2)` (`orders/eod_squareoff.py` L417-424) whose stated purpose is to let
phantom fills "Arrive via order_monitor poll ... Update the state_machine and DB" on other threads; any fund-manager
call those threads make in that window (for example `commit_to_used` for a phantom entry fill, which takes the lock at
L933) waits until the callback returns. The EOD module's own lock is held only around its flag updates
(`orders/eod_squareoff.py` L270-271, L221-227), so no lock-order cycle was found there. The sequencing is A12's.

**O-03** — FACT, INTERPRETATION (restore path; adds to P04-S079 and P04-S082). `_restore_reserve_from_ledger` re-applies
the RESERVE amount through `_apply_reserve` (L2288-2298) without the availability test that `reserve` makes (L565-577),
so a restore can take the bucket's availability below zero. `restore_adopted_reservation` checks the invariant at once
(L1161-1162): availability below −1.0 trips the per-bucket guard (L2427-2454) and the hard kill runs after the lock
(L1167-1169). `commit_adopted_entry` and `release_adopted_reservation` check only at the end of the commit or release
(L978; L677).

**O-04** — FACT, INTERPRETATION (pointer to part P05; bears on P04-S079 and P04-S084). A restored record's margin is the
RESERVE amount, while BL-3 check 7 compares each live record's margin with the signed sum of its chain's
`margin_delta` (`orders/order_reconciler.py` L4026-4039) and publishes a `CapitalDriftDetected` with source
`fund_manager_self_check` beyond its tolerance (L4047-4053). A chain with a TOP_UP row (+top-up) or an earlier RELEASE
row (−R, P04-S084) differs from the restored margin by that amount. The check and its tolerance are P05's.

**O-05** — HISTORICAL (bears on P04-S130 and P04-S131). The `main.py` comment at L2793-2800 (A01's file; truth not
assumed) states that 10 reservations dated 15 to 18 Jun 2026, totalling Rs1,628.13, "carry NO terminating row and never
will", all on CANCELLED or CLOSED_MANUAL trades, deliberately left unreconciled; its rule is said to live in
`docs/04_db_schema_reference.md`. So a legacy record claims that RESERVE chains without a closing row existed; the
runtime UNKNOWN of P04-S130 stands.

**O-06** — INTERPRETATION with arithmetic (adds to P04-S039 and P04-S092). `release_used` adds the released margin plus
the net P&L to the bucket's availability (L1324) and the P&L to `_total` (L1326). A net loss larger than the released
margin plus the bucket's free availability drives the availability below −1.0; the global sum still balances, but the
per-bucket guard (L2427-2454) raises, so the close ends in a violation and a hard kill after the lock (L1371-1373).
Arithmetic: INTRADAY bucket with availability 0.00, a SHORT of 10 at 100 (committed 200.00) closed at 120 with costs
30.00: gross −200.00, net −230.00, availability 0.00 + 200.00 − 230.00 = −30.00 < −1.0. Whether such a close occurred:
UNKNOWN / NOT ESTABLISHED.

**O-07** — FACT (configuration; adds to P04-S116 and P04-S117; A02's file). The configuration auditor's stale-default
guard (group F) imports `capital.fund_manager` and reads `FundManager.__init__`'s default for `daily_loss_limit_pct`
by `inspect.signature`, warning when it differs from `risk.daily_loss_limit_pct` (`core/config_auditor.py` L171-180,
L617-644); the guard does not cover `slm_margin_buffer_pct`, the one fund-manager key that relies on the constructor
default (A02 K-08). The auditor's G2 also warns when `leverage_map.INTRADAY` or `COVER_ORDER` exceeds 10 (L696-702),
which the loader's committed `max_allowed: 10.0` already prevents.

<!-- END OF SECTION 7 -->

## 8. Totals

| Verdict | Count | Statements |
|---|---|---|
| CONFIRMED | 124 | all others |
| CORRECTED | 12 | substantive (fact, clause or interpretation): P04-S041, S096, S104, S108, S111, S124; lines or citation only: P04-S027, S030, S093, S114, S116, S117 |
| NOT SUPPORTED | 0 | — |
| Total | 136 | P04-S001 to P04-S136, no gaps |

Omissions: 7 (O-01 to O-07). Statements relying on executing legacy code: none. Call-site map (section 9): complete
for every method in the brief's scope and interface-only. P04-S062: CONFIRMED by a line-by-line trace (offset +40.00 in
the example; `CapitalStateInconsistent`; boot exit 3 through `main.py` L2822-2825).

Finished: see the progress log.

<!-- CHECK-END -->
