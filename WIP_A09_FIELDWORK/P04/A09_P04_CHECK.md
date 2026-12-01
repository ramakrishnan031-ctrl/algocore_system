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
