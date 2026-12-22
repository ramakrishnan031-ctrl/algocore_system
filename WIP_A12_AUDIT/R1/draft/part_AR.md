## 7. Part AR — The order reconciler: the cycle, CHECK1 to CHECK9, closure classification, stuck EXITING, G5b, the stale-order sweep and the interactions with the square-offs (STUDY sections 5, 6 and 9.4; evidence file `A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md`)

### 7.1 Scope, method and the intent-source search record

- Scope: `orders/order_reconciler.py` (ORC), `orders/closure_classifier.py` (CC), `core/closure_source.py` (CS), with the wiring in `main.py` (MAIN L3123-3138, L3880, L3891, L3961) and the store queries the reconciler calls (cited at the interface, A03). The fund manager, the drift handler, the kill switch, the adapter and the order placer are cited at the interface only (A09, A13, A04, A10 and A11; D-61 D3).
- Method: as section 5.1; every statement RC-S001 to RC-S074 compared with its sources; each point RC-P01 to RC-P25 and each item RC-U01 to RC-U08 disposed of in section 7.2.
- Intent-source search record: ORC's docstrings and comments (IS-020 to IS-030, IS-044 to IS-048); CC and CS (IS-031, IS-032); the module instruction M25 (IS-076 to IS-080); the locked decisions G1, G5b, P14 and RC1 to RC20 (IS-090, IS-091, IS-093, IS-097 to IS-099); configuration (IS-056); the closure-vocabulary contract (IS-110 to IS-115); the 03-Sep incident and design records (IS-117, IS-118); the reconciliation redesign and the orphan-adoption note (IS-120, IS-121); SYSTEM_MAP's stuck-EXITING design (IS-124); the alert watcher's docstring (IS-049; outside A12, interface only); the broker rule (IS-151); the approved A03, A04, A09, A10 and A11 records (IS-161 to IS-165); the sources added in Revision 1 (IS-206 to IS-234, IS-237, IS-238). Search terms: "CHECK", "MANUAL_CLOSE", "ORPHAN", "PARTIAL_CLOSE", "POSITION_GREW", "G5b", "sl_initial", "closure_source", "exit_mechanism", "OWN_KILL", "market_protection", "FIX-155", "FIX-B", "stuck", "sweep", "CO_SL_DRIFT" over `docs/`, `config/`, `orders/`, `core/` and `scripts/`.

### 7.2 Disposition of every allocated item

#### 7.2.1 STUDY points allocated to AR

| Point | Subject (short) | Record(s) | Result |
|---|---|---|---|
| RC-P01 | symbol-keyed snapshot ignoring product and side | AR-01; AR-29 | ISSUE (latent) for AR-01; ISSUE for AR-29 (the product is not tested) |
| RC-P02 | uncaught exceptions end the cycle and drop its log rows | AR-02 | ISSUE |
| RC-P03 | docstring "six checks"; tier vocabulary | AR-03 | ISSUE (minor) |
| RC-P04 | CHECK1 exit price: last day-wide fill; LTP later; entry-price fallback | AR-04 | ISSUE |
| RC-P05 | `exit_mechanism` never written; `exit_reason` 'MANUAL' for own exits | AR-05 | ISSUE |
| RC-P06 | unknown product closes silently without release | AR-06 | ISSUE |
| RC-P07 | system exits without rows classified external and alerted CRITICAL | AR-07 | ISSUE |
| RC-P08 | stuck EXITING: 30-minute minimum and symbol-keyed test | AR-30; AR-01 | MATCH for stuck EXITING (AR-30); ISSUE (latent) for the symbol key (AR-01) |
| RC-P09 | CHECK2 named "ORPHAN_ADOPTION" adopts nothing; the undated "Rama's decision" | AR-10 | ISSUE; OPEN FOR RAMA (Q-01) |
| RC-P10 | oversell and kill flattens without product check, row or protection | AR-11; AR-16; AR-26; AR-29; AR-31 | ISSUE (AR-11, AR-26, AR-29); the protection is AR-16's; the kill path's product rules MATCH |
| RC-P11 | CHECK4 cancels both legs, leaves at most an SL; round-trip charge per slice; no row financials; repeated alerts | AR-12 | ISSUE |
| RC-P12 | CHECK5 publishes quantities as a capital event and logs every cycle | AR-13 | ISSUE (OPEN FOR RAMA) |
| RC-P13 | CHECK6 blind FAILED and release without predicate, against the recovery prepass's policy | AR-14 | ISSUE |
| RC-P14 | CHECK9's guard counts MARKET rows only; in-memory block list; soft kill each detection | AR-15 | ISSUE for the guard; MATCH for the block list |
| RC-P15 | emergency, G5b breach, oversell and flatten MARKET orders without `market_protection` | AR-16 | ISSUE (OPEN FOR RAMA) |
| RC-P16 | G5b uses `sl_initial`; a REJECTED SL blocks recovery; no kill, time or EOD gate; no TGT | AR-17; AR-18; AR-37 | ISSUE (AR-17 OPEN FOR RAMA; no TGT: MATCH with LD RC7) |
| RC-P17 | CHECK7 escalating events every cycle | AR-41 | MATCH (the escalation ladder is A09's and A13's) |
| RC-P18 | the in-flight recovery not wired | AR-23 | ISSUE |
| RC-P19 | the stale-order sweep marks REJECTED and possibly live orders CANCELLED without a broker check | AR-20 | ISSUE |
| RC-P20 | square-off and reconciler interactions | AR-18 | ISSUE (occurrence UNKNOWN) |
| RC-P21 | cancels without variety; EXPIRED not excluded | AR-19 | ISSUE (latent) |
| RC-P22 | CHECK1 claim error as COSMETIC success; failed release leaves no financials, event or alert; known intent with missing price or quantity | AR-06 | ISSUE |
| RC-P23 | failed live-SL read; G3 attribute default; CHECK8's log watcher; MTM to the daily-loss gate in shadow | AR-17; AR-42; AR-21; AR-43 | ISSUE (live-SL read, AR-17; CHECK8, AR-21 latent; G3's reaction and tolerance, AR-42); MATCH (the G3 attribute; the MTM refresh, with the inherited A09 FL-13 and FL-19) |
| RC-P24 | CHECK1 can close a carried delivery trade | AR-22 | ISSUE |
| RC-P25 | the reconciler's own exits untracked; the PENDING row blocks later emergency exits; OWN_EOD does not tell 'EOD' rows apart | AR-15; AR-08 | ISSUE |

#### 7.2.2 STUDY UNKNOWN items allocated to AR

| Item | Record | Result |
|---|---|---|
| RC-U01 | AR-07, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| RC-U02 | AR-14, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| RC-U03 | AR-17, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence; lead 5 (b)) |
| RC-U04 | AR-18, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| RC-U05 | AR-02, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| RC-U06 | AR-22, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| RC-U07 | AR-15, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence) |
| RC-U08 | AR-12, AR-24 | UNKNOWN / NOT ESTABLISHED (occurrence) |

### 7.3 ISSUE and UNKNOWN records

##### AR-01 — The reconciler keys the broker snapshot by symbol and compares absolute quantities, ignoring product and side, although M25 has the checks match "symbol, qty, direction" and map each position's product (ISSUE (latent))
- **Area and flow:** the snapshot build and CHECK1, CHECK3, CHECK4, CHECK5 and stuck EXITING (ORC L877-918, L1553-1608).
- **Issue category:** intended against actual (a design rule); logic (quantity without side or product); consistency across components (examined: flow and state).
- **Intended behaviour and source:** M25 CHECK 3: "Broker position matches local trade (symbol, qty, direction)" (IS-076); M25 RC19: positions carry "symbol, qty, avg_price, product, side"; the reconciler maps the product "to system taxonomy (INTRADAY vs DELIVERY)" (IS-079). ORC's own comment discloses the collapse of a same-symbol row ("ledger #2", ORC L2059-2067, IS-023). HISTORICAL. LD RC5 (c): "HEALTHY -- quantities match" (L2247, IS-097), as ORC's docstring (L22); only M25 CHECK 3 asks for the direction too. On two trades in one symbol: the legacy's Ruling 2 of 07-Aug-2026 allows one open position per symbol and makes the symbol eligible again as soon as it is flat (IS-232; a legacy attribution, not a project record).
- **Actual code path:** ORC L877 (one map entry per symbol: `{p.symbol: p for p in raw_positions}`); L889-918 (`abs(bp.qty)` against `qty_filled`); L1535-1545 (the stuck-EXITING step reads the same map).
- **Actual behaviour and effective value:** FACT: of two position rows for one symbol the last wins; product and side are not compared; each of several local trades on one symbol is compared with the whole broker quantity (RC-S007). A LONG local trade and a broker SHORT of the same size read as HEALTHY.
- **Evidence:** RC-S007, RC-S015, RC-S027, RC-S035; the product maps through the literal `PRODUCT_TO_INTENT` (CON L5-10), not `product_resolver.intent_for` as M25 RC19 names (A04 PR-05, OIR A04-37; inherited).
- **Result and classification:** ISSUE (latent: two position rows or two open trades in one symbol are needed; whether the admission rules allow that is A07's, A09's and A10's, EM-U04). FACT; HISTORICAL. KNOWN DEFECT considered: (c) not established: M25 RC19 asks for the product but does not name two rows, and ORC L2059-2067 names the case as not repaired; for the side test (d) also fails (LD RC5 (c) and ORC L22 define HEALTHY by quantity alone). Not given.
- **Severity or impact:** latent: basis: two open trades in one symbol, or a side reversal, are not established under the committed set-up. Two broker rows for one symbol can arise at the committed set-up: a delivery holding is sold (the broker keeps a CNC row of -N that day, HISTORICAL, IS-233) and a new intraday trade in the symbol is allowed the same day (SS L775-783, L934-948).
- **Owner:** A12 (ORC).
- **Cross-reference:** RC-P01; AR-29 (the CNC row of a delivery sale); EQ-09 (EOD's like map); A11 lead XF-09 (section 4.3).
- **Rama:** not needed.

##### AR-02 — An exception in any unguarded step ends the reconciliation cycle: the later checks do not run and none of that cycle's actions is written to `reconciliation_log`, against the docstring's and LD RC11's "skip that check, continue" and RC10's "each non-COSMETIC action is persisted" (ISSUE)
- **Area and flow:** `_reconcile` (ORC L816-1097) under `reconcile_once` (L633-656).
- **Issue category:** failure handling (an exception ends the cycle); flow and state (actions taken without their record) (examined: consistency across components).
- **Intended behaviour and source:** ORC docstring RC10 "Each non-COSMETIC action is persisted to reconciliation_log" and RC11 "BrokerTimeoutError during any check: log WARNING, skip that check, continue with the remainder" (ORC L1-62, IS-020); LD RC10 and RC11 (IS-099); M25 RC10 "one row per action" and RC12 "abort current reconciliation cycle, schedule retry on next poll" for adapter errors (IS-078). HISTORICAL. The sources differ: M25 aborts the cycle for adapter errors; the docstring and LD continue after a timeout; none intends that the actions already taken go unrecorded.
- **Actual code path:** ORC L849-856 (position read: only timeout and auth caught); L858, L887-918, L934-946, L958-966, L978-981, L1000-1005, L1019-1021 (G3, the last broker calls), L1067 (unguarded); L955 (an unguarded call; its body guards the store read and each trade, L1526-1550); L1070-1088 (the log write at the end of the cycle); L633-656 (the catch-all that returns []).
- **Actual behaviour and effective value:** FACT: guarded steps are the GTT read, CHECK9, duplicate exits, CHECK7, CHECK8 and the MTM refresh; an exception elsewhere ends the cycle in `reconcile_once`, which logs ERROR and returns [] (RC-S005, RC-S008). INTERPRETATION: state changes made earlier in the cycle stay (a CLOSED_MANUAL claim, a cancelled leg, a placed G5b order) while their `reconciliation_log` rows are lost; a persistent exception repeats every 15 s and blocks every later check, CHECK9 included when the failing step precedes it. Whether a cycle ended this way is UNKNOWN / NOT ESTABLISHED (RC-U05).
- **Evidence:** RC-S005, RC-S006, RC-S008; A04 RD-04 and CS-03, A11 GT-25 (inherited).
- **Result and classification:** ISSUE (the error policies differ: intent conflict IC-13). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered, in two halves. The ending of the cycle: (d) does not hold (M25 RC12 aborts the cycle for time-out and auth errors; for other exceptions no source names the reaction). The loss of the `reconciliation_log` rows of actions already taken: (a), (b) and (d) hold; (c) not established (it needs a broker answer other than a time-out or an auth error, or a store or fund-manager exception; A04 CS-02, inherited, reads (c) as failing). Not given.
- **Severity or impact:** not minor: later checks (CHECK9 and G5b among them) do not run in a cycle that fails earlier, and actions go unrecorded.
- **Owner:** A12 (ORC); A04 (the adapter's raw exceptions, RD-04, as recorded).
- **Cross-reference:** RC-P02; RC-U05; A04 RD-04, CS-03; A11 GT-25. A04 CS-02 (inherited); AR-51 (nobody is told).
- **Rama:** not needed.

##### AR-03 — ORC's texts disagree with its code: "six reconciliation checks" for a cycle of sixteen steps; the tier "CRITICAL" outside RC6's three tiers; CHECK9's docstring names only a CRITICAL log and a soft kill, while the code also places an emergency MARKET exit (FIX-148); RC12's "counter resets on any successful broker call"; the stale `force_intraday_only` reasoning (ISSUE (minor))
- **Area and flow:** ORC's module docstring (L1-62), CHECK9's docstring (L2780-2790), `_finalise_auth_counter` (L717-736) and the comment at L2287-2290.
- **Issue category:** intended against actual (documentation) (examined: consistency across components).
- **Intended behaviour and source:** the texts themselves (IS-020, IS-044, IS-024); M25 RC6 (three tiers, IS-076); LD RC12: the counter counts cycles (L2318-2327, IS-099). HISTORICAL.
- **Actual code path:** ORC L816-1097 (the cycle, RC-S006); tiers "CRITICAL" at the oversell flatten, the in-flight orphan and the duplicate-exit re-place (RC-S009); CHECK9's `_emergency_market_close` (L3019-3155, RC-S050); G5b checks no kill (RC-S056); the auth counter counts cycles (L717-736, RC-S010); CFG L142 `force_intraday_only: false` (RC-S037).
- **Actual behaviour and effective value:** FACT: each text above describes behaviour other than the code's (RC-S009, RC-S037, RC-S048, RC-S056).
- **Evidence:** RC-S006, RC-S009, RC-S010, RC-S037, RC-S048, RC-S056.
- **Result and classification:** ISSUE (minor). FACT. KNOWN DEFECT not considered (no behaviour fails).
- **Severity or impact:** minor: basis: the texts are stale; the behaviour is the later FIX-148 design (L3021-3026) and LD RC12's rule; no order, exit, close, status, capital or alert changes.
- **Owner:** A12 (ORC).
- **Cross-reference:** RC-P03; AR-15; AR-17.
- **Rama:** not needed.

##### AR-04 — CHECK1 books the close at the last day-wide exit-side fill of the symbol (not a quantity-weighted price and not tied to the trade), else the LTP when CHECK1 runs, else the entry price, and releases capital with that P&L (ISSUE, with a MATCH part)
- **Area and flow:** `_resolve_exit_price` (ORC L1610-1669) and its use by CHECK1 (L1301, L1365-1405) and CHECK4 (L2430-2484).
- **Issue category:** logic and calculation (the exit price and the P&L booked with it) (examined: flow and state, consistency across components).
- **Intended behaviour and source:** the daily runbook: P&L must match the broker "within Rs 5" (IS-130); CFG `eod_reconcile.pnl_tolerance` 100 (IS-057); the closure contract ranks the broker's naming of "the order that filled" first (IS-114: identity for classification, the same broker read). M25 CHECK1 names no price rule (IS-076). FIX-148: "Fetch actual exit price from broker trades() (not breakeven proxy)"; "Priority: broker trades() → LTP quote → entry_price fallback." (ORC L1198-1202, L1614-1618, IS-206). HISTORICAL.
- **Actual code path:** ORC L1625-1647 (matching rows: the symbol's exit-side trades of the day, any time; the last row's `average_price`); L1656-1667 (LTP); L1669 (entry price); L1365 (`release_used(..., exit_price, ...)`); SS L1824-1870 (financials).
- **Actual behaviour and effective value:** FACT: the exit price is one fill's average, possibly another trade's or a fill before this trade's entry; the LTP is read at detection time, up to a cycle or more after the close; the entry-price fallback books zero gross P&L; `exit_source` does not name the source: it is "entry_proxy" when the price equals the entry price and "broker_trades" in every other case, so a last traded price is labelled "broker_trades" and a real broker price equal to the entry price is labelled "entry_proxy" (ORC L1301, L2453-2456, L1656-1665; RC-S016); the label is in the close alert, the log and the stored `action_taken`. Whether the broker's list is in time order is UNKNOWN / NOT ESTABLISHED (A04 RD-08, inherited), so "last" may not mean "latest". The same price drives the fund manager's P&L and the trade's financials (RC-S018). FACT (inherited; A04 CG-05): CHECK1 and CHECK4 cost the close of a SHORT trade as a BUY followed by a SELL.
- **Evidence:** RC-S016, RC-S018, RC-S038; A04 CG-15 (inherited, UNKNOWN: charges are estimates). A04 RD-08, CG-05 (inherited); IA-P5-03 (HISTORICAL).
- **Result and classification:** ISSUE, with a MATCH part: the order of the three sources is FIX-148's. No source intends the last fill of the day for the symbol, whatever its time or trade. FACT; HISTORICAL. KNOWN DEFECT considered: for the last-fill rule (c) not established (a multi-fill or multi-trade day in one symbol is needed); for the two fallbacks (d) fails (FIX-148 intends them). Not given.
- **Severity or impact:** not minor: the booked P&L and the capital it releases can differ from the broker's for that trade.
- **Owner:** A12 (ORC); A09 (the release formula, unchanged).
- **Cross-reference:** RC-P04; AR-12 (CHECK4 uses the same price); EJ records on the P&L reconciliation (section 8).
- **Rama:** not needed.

##### AR-05 — CHECK1 never writes `exit_mechanism` (it stays NULL, not UNKNOWN) and leaves `exit_reason` 'MANUAL' whatever the verdict, so an own SL, TGT or EOD close reads "MAN" in the daily summary (ISSUE)
- **Area and flow:** CHECK1's claim and classification write (ORC L1230-1258, L1339-1343; SS L1772-1822).
- **Issue category:** flow and state (a stored reason that the code knows to be other); consistency across components (the vocabulary).
- **Intended behaviour and source:** the contract: two axes, `closure_source` and `exit_mechanism`, "do not merge them"; `UNKNOWN` (not determinable — "never guessed") (IS-112, IS-113); the contract's purpose: to retire "the 4-way collision (daily-EOD / operator-manual / RMS / kill-flatten)" (IS-110); the decision record of 27-Jul-2026, option CLASSIFY (answered and built): "write the real `exit_reason`, not `MANUAL`" (L125, L129-130); the impact record of the same day keeps MANUAL on the 35 past rows and uses `closure_source` for them (L177-197) (IS-207). HISTORICAL.
- **Actual code path:** SS L1794-1822 (`exit_reason='MANUAL'`); ORC L1339-1343 (`set_trade_closure_axes(trade_id, closure_source)`, no mechanism); EOD's summary (EM-S063).
- **Actual behaviour and effective value:** FACT: `exit_mechanism` is not written by CHECK1 (NULL for a new value) and `exit_reason` stays 'MANUAL' (RC-S017, RC-S020). FACT: `exit_reason` is read by EOD's daily summary message (EOD L749-750, L851), by the daily report (`reports/daily_report.py` L534-536, L623-654, L1303-1328, L1351) and by the dashboard's SL and TGT counts (`ops_dashboard/backend/readers/db_reader.py` L249-250, L1675-1676).
- **Evidence:** RC-S017, RC-S020; EM-S063.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails: no code writes `exit_reason` after the classification. Not given.
- **Severity or impact:** not minor: the daily summary message and the daily report show own SL, TGT and EOD closes as MANUAL and count them so.
- **Owner:** A12 (ORC, CS).
- **Cross-reference:** RC-P05; EQ-17; AR-08.
- **Rama:** not needed.

##### AR-06 — CHECK1's financials, `PositionClosed` event and alert are sent only when the capital release succeeds: a failed release, an unknown product or a missing price or quantity leaves the trade CLOSED_MANUAL with no alert; a claim error is returned as a COSMETIC success, against the contract's "a genuine external close still fires, on the first occurrence" and M25's CHECK1 actions (ISSUE)
- **Area and flow:** CHECK1 (ORC L1230-1258, L1345-1486).
- **Issue category:** failure handling (an alert that depends on another step's success); weakness (alerting) (examined: consistency across components).
- **Intended behaviour and source:** the contract's first principle: "Every unknown resolves towards the alert"; the acceptance test "a genuine external close still fires, on the first occurrence, with every evidence source degraded" (IS-111); M25 CHECK 1: mark CLOSED_MANUAL, release used capital, log WARNING, send an INFO alert (IS-076); A03 P-28 (EOD11, the reservation lookup; inherited). HISTORICAL.
- **Actual code path:** ORC L1365-1385 (`release_used` in `try`; financials, event and alert only in `else`); L1470-1474 (unknown product: WARNING, nothing else); L1345 (a known intent with price or quantity 0: nothing, no warning); L1233-1258 (a claim exception handled like "already closed", COSMETIC, `success=True`, not logged to `reconciliation_log`).
- **Actual behaviour and effective value:** FACT: in these branches no alert reaches the operator for the close, external or own (RC-S013, RC-S018, RC-S019). What remains is CHECK1's own log line for the trade (CRITICAL for an external verdict, L1479-1486) and, after a failed release, a WARNING (L1380-1384) and a `reconciliation_log` row MANUAL_CLOSE, RECOVERABLE, `success` 1 (L1207, L1487-1498). A claim exception is logged at ERROR (L1234) and leaves no row. FACT (inherited; A03 P-10): the line "already in terminal status" (L1240-1245) is written for every refused claim, also when the trade is in a status that is not terminal. INTERPRETATION: an external close whose release fails is not alerted at all; the next cycle finds no open trade, so it is never alerted.
- **Evidence:** RC-S013, RC-S018, RC-S019; A03 P-11, P-28 and A09 FL-09, FL-16 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) and (b) hold for the branches; (d) holds (no source intends the silence); (c) not established (a failing release, an unknown product or a missing price under the committed set-up is not established). Not given.
- **Severity or impact:** not minor: an external close can pass without any alert and without its financials.
- **Owner:** A12 (ORC); A09 (the release, as recorded).
- **Cross-reference:** RC-P06, RC-P22; AR-07. AR-50 (`success` 1 after a failed release); A03 P-10 (inherited).
- **Rama:** not needed.

##### AR-07 — The system's own exits that write no `orders` row for the trade (MIS exits, EOD residual exits, the reconciler's oversell and kill flattens) are classified EXTERNAL_UNATTRIBUTED and alerted CRITICAL "RMS/MANUAL CLOSE", while the vocabulary was built to tell own closes from external ones (ISSUE)
- **Area and flow:** CHECK1's classification and alert (ORC L1307-1343, L1436-1469; CC L92-162) for closes made by row-less exits.
- **Issue category:** intended against actual (the vocabulary's purpose); consistency across components; weakness (alerting).
- **Intended behaviour and source:** the contract's table: `OWN_EOD` "our EOD square-off leg filled", written by `eod_squareoff`; `OWN_KILL` "kill-switch flatten / orphan sweep" (IS-112); its purpose (IS-110). The first principle requires positive evidence before an own verdict (IS-111), which a row-less exit cannot give. HISTORICAL.
- **Actual code path:** CC L33, L92-162 (only SL, TGT and EOD rows of the trade can be named); MIS exits write no row (EM-S029); EOD residual exits write none (EM-S061); ORC L1949-1952, L2332-2340 (flattens write none).
- **Actual behaviour and effective value:** INTERPRETATION: each such close is classified EXTERNAL and alerted CRITICAL when the release succeeds (RC-S023). How often this happened is UNKNOWN / NOT ESTABLISHED (RC-U01).
- **Evidence:** RC-S022, RC-S023; EM-S029, EM-S061; AM-05; RC-S025 (HISTORICAL: the classifier's own measurement of 26-Jul-2026, own closes recorded as CLOSED_MANUAL).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (the first principle intends a CRITICAL where no own row exists). Not given.
- **Severity or impact:** not minor: own exits raise CRITICAL "RMS/MANUAL CLOSE" alerts.
- **Owner:** A12 (MIS, EOD, ORC).
- **Cross-reference:** RC-P07; RC-U01; AM-05 (MIS writes no rows); EQ-17; AR-08; AR-15 (an unrecorded emergency exit); AR-26, AR-29 (flattens without a row).
- **Rama:** not needed.

##### AR-08 — The closure vocabulary's "written by" column does not match the code: no production path produces `OWN_KILL`; `eod_squareoff` and `kill_switch` write no `closure_source`; the backfill re-types the OWN values against the "only two places" rule; `OWN_EOD` covers EOD's, the reconciler's and A11's 'EOD' rows alike (ISSUE (minor))
- **Area and flow:** CS, CC, `OrderManager.close_trade` (interface), the backfill script (BF) and the contract.
- **Issue category:** intended against actual (documentation); consistency across components.
- **Intended behaviour and source:** the contract: "This document and core/closure_source.py are the ONLY two places these values may appear" (IS-110); the "written by" column (IS-112); the pin test's scan (`tests/unit/test_closure_source_contract.py` L152-173, IS-170); the W8 design, section 2 (L56-65), and its build order, section 3 (L75-80): `kill_switch` was to write OWN_KILL, and the caller of `close_trade` was to pass it (IS-208). HISTORICAL.
- **Actual code path:** no write of `closure_source` in `capital/kill_switch.py` or EOD (repository search); `orders/order_manager.py` L99-109, L620-628 (maps SL_HIT, TGT_HIT, EOD_SQUAREOFF; OWN_KILL only when a caller passes it; OP L2370-2378 passes none); BF L92 (`{"SL": "OWN_SL", "TGT": "OWN_TGT", "EOD": "OWN_EOD"}`); CC L31-33 (any 'EOD' row names OWN_EOD).
- **Actual behaviour and effective value:** FACT: CHECK1 (through the classifier) and `close_trade` are the runtime writers; OWN_KILL is never produced; BF L92 holds a third copy of the literals; by static reading the pin test's scan, which excludes only test and build folders, would list BF L92 (the test was not run). OWN_EOD names EOD's exits, the reconciler's emergency close and A11's emergency exit without distinction (RC-S071).
- **Evidence:** RC-S021, RC-S024, RC-S071, RC-S072; SN-S070; A11 GT-17 (inherited).
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL; INTERPRETATION (the test's result). KNOWN DEFECT not considered: no mechanism fails (a missing producer, and texts).
- **Severity or impact:** minor: basis — the column is read by the dashboard and the backfill only (RC-S072).
- **Owner:** A12 (CS, CC, BF); A13 (a kill-switch producer, if any is intended); A11 (`close_trade`'s caller).
- **Cross-reference:** RC-P25 (the OWN_EOD part); AR-05; AR-07; EJ records on the backfill (section 8). A11 XF-58, GT-17 (inherited).
- **Rama:** not needed.

##### AR-09 — A `None`, non-dictionary or `net`-less positions response becomes "no positions", and CHECK1 then claims every open non-delivery trade, cancels its legs at the broker and releases its capital, with no bound on how many trades one cycle may close (ISSUE (latent))
- **Area and flow:** the position read (ORC L849-856) and CHECK1 over the empty snapshot (L877-889); the adapter's coercion (ZA L1277; A04's).
- **Issue category:** failure handling (an unexpected answer read as "no positions"); weakness (no bound) (examined: flow and state).
- **Intended behaviour and source:** M25's edge cases: "Empty broker response -> all local trades = MANUAL_CLOSE (be careful: this COULD be a broker API bug. Consider adding a 'too many manual closes' threshold that triggers CRITICAL instead of auto-closing everything)" (M25 L332-337, IS-079); A04 RD-05's sources ("never treat no-data as no-positions", "a failure is never flat"; inherited). HISTORICAL.
- **Actual code path:** ZA L1277 (`net = raw.get("net", []) if isinstance(raw, dict) else []`); ORC L877-889 (every local trade absent from the map goes to CHECK1); no count or threshold in ORC (repository search).
- **Actual behaviour and effective value:** FACT: with an empty list every non-delivery OPEN or PARTIAL trade is claimed CLOSED_MANUAL, its SL and TGT are cancelled at the broker and its capital released, in one cycle (RC-S011 to RC-S018). INTERPRETATION: live positions would be left without protective legs and untracked. Whether such a response arose is UNKNOWN / NOT ESTABLISHED (A04 P03-S276).
- **Evidence:** RC-S006, RC-S011, RC-S013, RC-S014; A04 RD-05 (inherited).
- **Result and classification:** ISSUE (latent: the case needs an unexpected response, not established under the documented set-up). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) fails as in A04 RD-05. Not given.
- **Severity or impact:** latent: basis — needs an unexpected broker response; the effect, if it occurred, removes every protective leg.
- **Owner:** A12 (the consumer decision in ORC); A04 (the coercion, RD-05).
- **Cross-reference:** A04 RD-05; OIR A04-20 (inherited); EQ-29 (EOD's like read); AM-16 (MIS's like reads); AR-48 (one reading decides).
- **Rama:** not needed.

##### AR-10 — CHECK2's policy for a broker position with no local trade differs in every source: M25 "CRITICAL ... soft_kill ... Do NOT attempt auto-adoption"; LD RC5 "publish CapitalDriftDetected"; the code (FIX-182, "Per Rama's decision") logs once at INFO and leaves it; the 22-Jul note calls that policy "inverted on a system-only account"; MIS squares the same positions (ISSUE; OPEN FOR RAMA)
- **Area and flow:** `_check2_orphan_adoption` (ORC L1796-1885) and its human-order set; the MIS square-off's selection (EM-S018).
- **Issue category:** intended against actual (conflicting sources); consistency across components.
- **Intended behaviour and source:** M25 CHECK 2: "Tier: UNRECOVERABLE (halt)"; "Action: Log CRITICAL. Send CRITICAL alert (sentinel + telegram). Trigger soft_kill (unknown position = uncontrolled risk)." and "Do NOT attempt auto-adoption" (IS-076); LD RC5 (b) ORPHAN_ADOPTION: publish `CapitalDriftDetected` (IS-097); ORC L1800-1809: "Per Rama's decision the system manages only system trades: we do NOT adopt, protect, or flatten it" (IS-022; undated attribution, RC-S032); the 22-Jul orphan-adoption note: the broker account is system-only, so "an untracked position is a system tracking-loss" and the human-order policy "is inverted" (IS-121; HISTORICAL attribution, the account identifier not reproduced); the MIS IDEA record: "Any repair has to choose a policy deliberately" (IS-116). All HISTORICAL; no project record of Rama's intent (the intent-sources file, section 4).
- **Actual code path:** ORC L1796-1885 (no adoption, no soft kill, no `CapitalDriftDetected`; INFO once a day; a WARNING naked alert once; RECOVERABLE); `_detect_system_oversell` and `_flatten_system_oversell` for the system's own oversell (L1892-1984); MIS selects every broker MIS position, with no ownership filter (EM-S018).
- **Actual behaviour and effective value:** FACT: an untracked position is recorded and left (RC-S031); CHECK2 skips symbols with an EXITING trade (RC-S030).
- **Evidence:** RC-S030 to RC-S032; EM-S018; A11 LC-03 (inherited). IA-P5-02; ledger #3 (HISTORICAL, IS-212).
- **Result and classification:** ISSUE (intent conflict IC-07). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (the sources conflict). Not given. OPEN FOR RAMA.
- **Severity or impact:** not minor: an untracked position gets no protection, kill or adoption from the reconciler, while MIS flattens it at the cutoff.
- **Owner:** A12 (ORC, MIS).
- **Cross-reference:** RC-P09; AM-03 (MIS squares human positions); IC-02 and IC-07 (section 3); question Q-01. AR-28 (the system's own entries that reach this path); AR-29; AR-46 (the naked alert).
- **Rama:** question Q-01 (one question covers MIS and CHECK2: what the system should do with a position it did not open).

##### AR-11 — The oversell flatten places a MARKET cover for the whole broker quantity with intent INTRADAY, without checking the position's product and without an `orders` row; it is tried once a day, and after a refused or unfilled cover the system's own residual is filed as an operator's order (ISSUE, with a MATCH part)
- **Area and flow:** `_detect_system_oversell` and `_flatten_system_oversell` (ORC L1892-1984).
- **Issue category:** weakness (no product test, no order row, one attempt); logic (the product of the cover) (examined: intended against actual).
- **Intended behaviour and source:** ORC L1828-1831 and L1940-1942: a system over-sell gets "a covering MARKET order + CRITICAL alert" because "it must not stay open"; SYSTEM_MAP L1393: "covering MARKET, once/day-guarded" (IS-209); `_flatten_broker_position`'s precondition: callers must exclude CNC and CO, and an MIS order does not net against a CO position (ORC L2251-2261, L2263-2290, IS-024). HISTORICAL.
- **Actual code path:** ORC L1832-1836 (the symbol is marked as handled, then the cover is sent); L1944-1952 (side by sign, abs quantity, MARKET, INTRADAY, tag "rc_oversell_flat"); L1838-1885 (the next cycle); no product test; no `insert_order`.
- **Actual behaviour and effective value:** FACT: RC-S033. FACT: the symbol is marked as handled before the cover is sent (ORC L1835), so when the cover is refused or stays unfilled the next cycle files the residual as an operator's order (INFO once, one naked WARNING) and sends no second cover that day. INTERPRETATION: a residual in a non-MIS product would be covered with an MIS order that does not net against it; the cover is untracked. AR-29 shows a normal route to a negative CNC row.
- **Evidence:** RC-S031, RC-S033.
- **Result and classification:** ISSUE, with a MATCH part (the MARKET cover and the CRITICAL alert). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: the product: AR-29; the single attempt: (a) and (b) hold, (c) not established, (d) fails (SYSTEM_MAP: "once/day-guarded"; the alert asks for "MANUAL action", ORC L1957). Not given.
- **Severity or impact:** not minor: a cover in the wrong product, or none after a refusal; the missing protection is AR-16's.
- **Owner:** A12 (ORC).
- **Cross-reference:** RC-P10; AR-16; AR-29; AR-31; A04 PR-08 (inherited).
- **Rama:** not needed.

##### AR-12 — CHECK4 cancels both protective legs at every partial close and only the SL comes back (through G5b), so the partly closed trade loses its target; each slice is charged a full round trip; the slice's P&L reaches the fund manager but not the `trades` row; M25 asked only to update the quantity and adjust capital (ISSUE, with a MATCH part)
- **Area and flow:** `_check4_partial_close` (ORC L2351-2541) and G5b in the same or a later cycle.
- **Issue category:** intended against actual; logic and calculation (charges, released margin, P&L); flow and state (protection of the rest) (examined: consistency across components).
- **Intended behaviour and source:** M25 CHECK 4: "Update local qty to broker qty. Adjust fund_manager used capital for the delta. Log WARNING. Send WARN telegram alert" (IS-076); LD RC5 (d): update `qty_filled` (IS-097); ORC's comment: G5b re-places the SL next cycle (L2503-2505, IS-025); its E4 comment: "real round-trip costs for the CLOSED SLICE only" (L2457-2467, IS-026). CHECK4's docstring: "No terminal net_pnl is written on a partial (trades.net_pnl finalizes at full close ...)"; "PositionClosed is deliberately NOT published on a partial" (ORC L2351-2389), as SYSTEM_MAP L1342 (M-O2) (IS-210). HISTORICAL. On the target the sources conflict: the docstring (L2355-2356: "G5b re-places at the reduced qty", said of SL and TGT) and the alert (L2520) against LD RC7 (SL only) (IC-26).
- **Actual code path:** ORC L2412-2418 (compare-and-set); L2430-2484 (price, costs, `release_used`); L2503-2506 (cancel SL and TGT always); L2511-2525 (WARNING alert each detection); G5b places SL only (RC-S057).
- **Actual behaviour and effective value:** FACT: RC-S038, RC-S039. INTERPRETATION: after a partial close the trade has at most an SL, and neither leg until G5b re-places it (in the same cycle when no skip applies) (RC-S040, A11 lead LC-11 second part); A04 CG-08 (inherited) records the entry leg charged again on each slice; A09 LR-06 (inherited) records that the replay cannot see partial closes. Whether a trade went without an SL for a cycle or more is UNKNOWN / NOT ESTABLISHED (RC-U08). FACT: the full close later writes only the last slice's P&L to the `trades` row (SS L1858-1872; `orders/order_manager.py` L640-673), against the docstring's "finalizes at full close". FACT: the trigger is not only an external close: a part-fill of the trade's own SL or TGT also reaches CHECK4 in the next cycle, and CHECK4 then cancels the rest of the leg that is filling (A11 XF-27, inherited). INTERPRETATION: if the leg that filled in part completes after CHECK4's release, the exit-fill handler releases for the whole order (OP L2341, L2370-2378, L2449-2458): the slice's P&L enters `fm_ledger` twice and more margin is freed than was committed; when the bucket holds no other trade its `used` falls below the invariant's limit, which raises a hard kill (FM L1396-1401, L2427-2440). Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Evidence:** RC-S038 to RC-S041, RC-S057; A04 CG-08, A09 LR-06 (inherited). A11 XF-27, LC-24; A09 FL-09 (inherited).
- **Result and classification:** ISSUE, with a MATCH part: no `PositionClosed` and no P&L on the row at a partial close are deliberate. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: the cancel: (d) fails (for the SL its re-placement is intended; for the target the sources conflict); the row's P&L: (a) fails (no code adds the slices); the double release: (c) not established. Not given.
- **Severity or impact:** not minor: the remaining quantity has no target, its charges are over-stated, the row's P&L is that of the last slice, and a capital figure can be released twice.
- **Owner:** A12 (ORC, CHECK4); A11 (the target side and the exit-fill handler, handoff); A09 (the release); A04 (CG-08, as recorded).
- **Cross-reference:** RC-P11; RC-U08; lead 3 (section 4.3); A04 CG-08; A09 LR-06. A11 XF-27; AR-47 (a cancel that fails here).
- **Rama:** not needed.

##### AR-13 — CHECK5 neither soft-kills nor alerts, publishes share quantities in a capital event documented as "Broker capital deviates", and writes a `reconciliation_log` row every cycle while the difference lasts (ISSUE, with a MATCH part; OPEN FOR RAMA)
- **Area and flow:** `_check5_position_grew` (ORC L2545-2593).
- **Issue category:** intended against actual (conflicting sources); consistency across components (the event's meaning); weakness (alerting).
- **Intended behaviour and source:** M25 CHECK 5: "Tier: UNRECOVERABLE (halt)"; "Action: Log CRITICAL. Soft_kill. CRITICAL alert. Unknown growth = uncontrolled risk" (IS-076); CHECK5's docstring: "Publishes CapitalDriftDetected and logs at ERROR. FIX-038: ERROR logging uses exponential backoff to prevent alert spam." (ORC L2551-2553, IS-211); LD RC5 (e): publish `CapitalDriftDetected` (IS-097); EV L165-169: "Broker capital deviates"; M25 RC15: "No cumulative side effects" (IS-079). HISTORICAL. M25 and LD differ.
- **Actual code path:** ORC L2545-2593 (ERROR log and the event under a backoff; POSITION_GREW UNRECOVERABLE each cycle); DH L147-160 (source order_reconciler is non-escalating; A09's).
- **Actual behaviour and effective value:** FACT: RC-S042, RC-S043. With LD RC5 (e) the event matches; with M25 no soft kill and no alert are made.
- **Evidence:** RC-S042, RC-S043; A01 M-11 (R) and M-12 (A) (inherited).
- **Result and classification:** ISSUE (with a MATCH part against LD RC5 (e); intent conflict IC-11). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (the sources conflict). Not given. OPEN FOR RAMA.
- **Severity or impact:** not minor: a position larger than recorded raises no alert or kill.
- **Owner:** A12 (ORC); A09 and A13 (the event's handling).
- **Cross-reference:** RC-P12; A01 M-11, M-12. AR-42 (the same conflict for the capital drift); IC-11.
- **Rama:** OPEN FOR RAMA: question Q-05 (the sources give opposite reactions: stop new entries and alert, or an event only).

##### AR-14 — CHECK6 reads PENDING_FILL trades only, a status that no placed entry has since FIX-071 (OP L1060-1071), so it examines no working entry; only where the FIX-071 write failed does it mark a trade FAILED and release its reservation after three cycles of absence, without reading the order's status or the position, and it records success even when a write failed; M25's CHECK6 is a different check that no code runs (ISSUE)
- **Area and flow:** `_check6_orphan_orders` (ORC L2597-2708) and the later routing of the live position (L2124-2145).
- **Issue category:** intended against actual (conflicting sources); flow and state (a status that another step has replaced); failure handling (examined: consistency across components).
- **Intended behaviour and source:** ORC L4203: "DEFER the ENTIRE set (never FAILED / release on a blind poll)" (IS-027); ORC's own comment that the FIX-B mark sends a live position to the human-order path (L2124-2145, IS-023); LD RC5 (f): ORPHAN_ORDER = a PENDING_FILL local order absent from broker open orders (IS-097); M25 CHECK 6: a broker open order with no local order is cancelled, with a soft kill on cancel failure (IS-076). HISTORICAL. M25 and LD define different checks. The tiers differ from LD RC6 (L2260: ORPHAN_ORDER is UNRECOVERABLE; the code uses it for cycles 1 and 2 only). Legacy records on this check: `docs/audit/ledger3_design_registration_03aug2026.md` L146-166; `docs/audit/ledger3b_separability_step1_04aug2026.md` L73-77 ("non-atomicity is itself a defect"); `docs/audit/reconciler_product_filter_build_02aug2026.md` L387-413; IA-P5-09 (IS-212). HISTORICAL.
- **Actual code path:** SS L1884-1900 (`t.status = 'PENDING_FILL'` with an ENTRY row); `orders/order_manager.py` L236 (the only write of PENDING_FILL); OP L1060-1071 (PENDING before every broker call); ORC L2597-2708 (counter in memory; at 3: `UPDATE trades SET status='FAILED' WHERE trade_id=?`, release, RECOVERABLE `success=True`); no code cancels broker orders unknown locally (repository search of ORC).
- **Actual behaviour and effective value:** FACT: for a trade in PENDING CHECK6 counts nothing, releases nothing and alerts nothing (SS L1897; OP L1065; ORC L2141-2143: "A `PENDING` (not PENDING_FILL) trade is outside CHECK6's query"). FACT: RC-S044, RC-S045 describe the release route. INTERPRETATION: that route needs a failed status write at OP L1065; then an entry that filled but whose fill was not recorded within about 45 s becomes FAILED with released capital while the position is live; CHECK2 then treats it as human and the sweep cancels its ENTRY row (RC-S035, RC-S067), and a late fill finds no reservation and ends in a hard kill (A09 FL-06, inherited). Whether this occurred is UNKNOWN / NOT ESTABLISHED (RC-U02).
- **Evidence:** RC-S035, RC-S044 to RC-S046; A03 R-02, A04 RD-07, A10 AL-02 (inherited). Ledger #3; IA-P5-09 (HISTORICAL), whose runtime claim is "CHECK6 has never logged a row, ever (0 in 7,804)".
- **Result and classification:** ISSUE (M25 and LD define different checks: intent conflict IC-12). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: for the baseline case (b) fails (the check does what its sources say, for a status that a placed entry no longer has); for the release route (c) not established. Not given.
- **Severity or impact:** not minor for the missing check: a stuck entry is seen by no check (AR-23); the release route is latent: basis: it needs a failed status write.
- **Owner:** A12 (ORC); A10 (the entry fill path, as recorded); A03 (R-02).
- **Cross-reference:** RC-P13; RC-U02; AR-10; AR-20; AR-23; AR-28; AR-50 (the stored success); EQ-13 (the same status in EOD's query); A10 AL-02, A09 FL-06 (inherited); OIR A03-30, A04-19 (inherited). A03 R-07 (inherited).
- **Rama:** not needed.

##### AR-15 — CHECK9's cascade guard counts only MARKET 'EOD' rows; its emergency-close rows stay PENDING because nothing tracks them, so one accepted-then-rejected close suppresses every later emergency exit for the trade; the CRITICAL alert and an UNRECOVERABLE row repeat every cycle; the exit takes its side from the trade, not from the broker (ISSUE, with MATCH parts)
- **Area and flow:** `_check9_missing_exits` and `_emergency_market_close` (ORC L2774-3155).
- **Issue category:** failure handling (a guard fed by an untracked row); flow and state (an order status never updated); logic (side and quantity of the exit) (examined: consistency across components).
- **Intended behaviour and source:** the FIX-155 comment: "skip if emergency exit already pending for this trade (paper-mode timing race)" (ORC L2884-2885, IS-046); the docstring L3021-3026: capital is released "when the market order fills via normal _handle_exit_fill path, or on the next CHECK 1 cycle" (IS-213); the T2 classifier's purpose (ORC L2712-2725, IS-028); the 03-Sep incident: CHECK9's broker read was right (IS-117); the 03-Sep design: "every exit attempt must re-read the broker's position for that symbol immediately before submitting, and abort if flat or if quantity differs" (L63-66) and "persist attempted-and-rejected orders" (L187-191) (IS-118); ORC L3046-3051: "Sell only what is genuinely held ... (never sell what isn't there)"; FIX-190's helper decides "by the ACTUAL broker position, not the local intended direction" (`broker/position_helpers.py` L9-10); the 07-Aug verification H5b lists this guard as a "CONFIRMED DEFECT" of a class, "harmless today" on most intraday paths (IS-231). HISTORICAL.
- **Actual code path:** ORC L2886-2898 (MARKET only); L3078-3105 (`insert_order` gives status 'PENDING', `orders/order_manager.py` L308-325); no `order_monitor.track` in ORC (RC-S074); `_emergency_exit_blocked` in memory (L2899-2910); `soft_kill` each detection (L2918).
- **Actual behaviour and effective value:** FACT: RC-S048, RC-S049, RC-S050, RC-S074. FACT: in the process that sent the order nothing tracks it, so only CHECK1 closes the trade. FACT: the CRITICAL log and alert (L2872-2882, L2931-2940) and a new MISSING_EXITS row (L2948-2959) repeat in every cycle; the soft kill does nothing while one is active (KS L573-577), but sets again after an operator's clear. FACT: when the emergency order is accepted but `insert_order` fails, the code writes one ERROR line and still reports "placed(...)" (ORC L3093-3109). FACT: the exit's side comes from the trade, its size from the absolute broker quantity of the first row with the symbol, whatever its product, limited to the trade's own (L3031, L3044, L3054-3069). FACT: a rejected or failed attempt leaves no order row with payload, broker error and attempt number. INTERPRETATION: an EOD LIMIT 'EOD' row does not stop a second exit (A11 lead LC-09); a PENDING emergency row blocks later exits even after a rejection; after a failed insert the guard does not see that exit, and a close by it is classified as external (AR-07); a reversed position is made larger, and a sold CNC row of the day counts as held. Whether a needed exit was suppressed is UNKNOWN / NOT ESTABLISHED (RC-U07).
- **Evidence:** RC-S047 to RC-S050, RC-S074; A04 MO-09 (inherited).
- **Result and classification:** ISSUE, with MATCH parts: the in-memory block list (ORC L342-346, L3118-3120, IS-213) and the repeated alert (FIX-038, L2872) are intended. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: the guard: (c) not established (an accepted-then-rejected close, or an EOD LIMIT row with a confirmed naked position); the side: (a), (b) and (d) hold; (c) not established (a reversed position and the negative CNC row are known from HISTORICAL records only). Not given.
- **Severity or impact:** not minor: a naked position can be left without a further exit attempt, or get two exits; a reversed position can be enlarged.
- **Owner:** A12 (ORC); A11 (its emergency-exit row, lead LC-09); A13 (the soft kill).
- **Cross-reference:** RC-P14, RC-P25; RC-U07; lead 4 (section 4.3); AR-07; AR-16; AR-25 (a live stop taken for missing); AR-50; EJ-11 (what a restart loses).
- **Rama:** not needed.

##### AR-16 — The reconciler's MARKET orders (CHECK9's emergency close, G5b's breached-stop exit, the oversell flatten and the kill flatten without an LTP) carry no `market_protection`, which the broker's rule from 1-Apr-2026, the 03-Sep incident record and the 03-Sep design say is rejected (ISSUE; OPEN FOR RAMA)
- **Area and flow:** ORC L1949-1952, L2332-2340, L3078-3105, L3327-3350.
- **Issue category:** intended against actual (an external rule; the legacy's own design); failure handling.
- **Intended behaviour and source:** FACT (web, 21-Dec-2026): market orders need a non-zero market protection from 1 April 2026, "otherwise they will be rejected" (IS-151); the 03-Sep incident record names CHECK9's emergency exit without `market_protection` as a defect site (IS-117); the 03-Sep design: "The no-LTP fallback must NOT be raw MARKET" and "persist attempted-and-rejected orders" (L187-191) (IS-118); ORC's T2 classifier lists the rejection text as TERMINAL (IS-028). HISTORICAL apart from the web fact.
- **Actual code path:** the four `place_order` calls above, none passing `market_protection`; ZA L639-654 omits the field when None (A04's).
- **Actual behaviour and effective value:** FACT: RC-S033, RC-S036, RC-S050, RC-S055. INTERPRETATION: under the published rule each is rejected; CHECK9 then blocks the trade after one CRITICAL (AR-15), and G5b retries each cycle with an ERROR log only (AR-17). FACT: a rejected attempt leaves no order row; only the text of a `reconciliation_log` row or a log line names it.
- **Evidence:** RC-S033, RC-S036, RC-S050, RC-S051, RC-S055; SN-S090 to SN-S093.
- **Result and classification:** ISSUE. FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds; (c) not established (the broker's answer is established only from a published page and HISTORICAL records; the A09 reading). Not given. OPEN FOR RAMA.
- **Severity or impact:** not minor: the last-resort exits of a naked position are orders that the published rule says the broker rejects.
- **Owner:** A12 (ORC); A04 (the adapter field).
- **Cross-reference:** RC-P15; EQ-08 (EOD's MARKET orders); question Q-03.
- **Rama:** OPEN FOR RAMA: question Q-03 (it covers the reconciler's last-resort exits too).

##### AR-17 — G5b re-protects at `sl_initial` although the foundation decision says "last DB-known SL level" and a trailed stop is stored; a REJECTED SL row blocks recovery on every cycle; a failed open-order read counts as "no live SL"; a failed placement is an ERROR log only, against M25's "CRITICAL alert + soft_kill"; a price of 0.0 counts as a price (ISSUE, with a MATCH part; OPEN FOR RAMA)
- **Area and flow:** the G5b loop and `_g5b_crash_recovery_sl` (ORC L1000-1005, L3159-3466).
- **Issue category:** intended against actual (conflicting sources); failure handling (silent failures); logic (a zero price; the side) (examined: flow and state).
- **Intended behaviour and source:** LD G5b: "Place fresh SL at last DB-known SL level, BUT only if current LTP is on the favorable side" (L102-104, IS-091); M25 RC7: "Get last DB-known SL price"; "On placement failure: CRITICAL alert + soft_kill" (IS-077), the only source for a failed placement; M25 RC6 (L116): "log WARNING + telegram WARN" for a RECOVERABLE action (IS-076); M25 L336-337: a quote that raises skips the check "with WARNING, does NOT halt (transient quote failure != capital risk)" (IS-079); the P0 note of 15-Jun-2026: "stop-limit (SL), never SL-M (Zerodha API rejects SL-M)" (ORC L28-29, L3170, IS-214); LD RC7: `sl_initial`, "SL-M" (L2265-2276, IS-098); the FIX-190 comment: "One SL authority per trade" (ORC L3194-3198, IS-047). HISTORICAL. LD G5b and LD RC7 differ on the level (IC-08). The 03-Sep design asks, and leaves open, whether re-protection should come before CHECK9's force exit (L108-115, IS-118; IC-22).
- **Actual code path:** ORC L3186 (`sl_price = trade["sl_initial"]`); `smart_tgt_state.current_sl` holds the trailed stop (SS L2240-2300; A11's); L3199-3214 (a REJECTED row counts as existing); L3425-3466 (a failed read logged at DEBUG, no live SL); L3350-3404 (failures RECOVERABLE, `success=False`, `log.error`, no alert, no kill). L3266-3285 (no quote); L3292-3325 (the price test and the side); L3237, L3247-3255 (the side from the trade; the broker quantity tested only for zero); ZA L1787 (an absent `last_price` becomes 0.0).
- **Actual behaviour and effective value:** FACT: RC-S053 to RC-S055. INTERPRETATION: after a trail or a breakeven move the recovery stop is looser than the last stop; a trade whose only SL was rejected gets no recovery stop (RC-S054); a failed read can lead to a second SL; a failing G5b repeats each cycle without an alert, and CHECK9 does not cover a trade with no active SL row (RC-S047). Whether a delivery trade without an ACTIVE GTT reached G5b is UNKNOWN / NOT ESTABLISHED (RC-U03; lead 5 (b)). FACT: G5b sends no message in any branch, success included. FACT: without a quote G5b places nothing: a quote error gives an ERROR line and a RECOVERABLE row with `success=False` (ORC L3266-3279), a symbol missing in the answer only a WARNING (L3281-3285); M25 intends the skip for a transient failure. INTERPRETATION: while quotes keep failing, the trade stays without a stop and no alert says so. FACT: G5b tests only for a missing quote; a quote without `last_price` arrives as 0.0: for a LONG trade the stop then counts as breached and a MARKET SELL is placed ("SL breached") although no price is known; a SHORT gets its SL BUY (latent; A04 RD-12, inherited). FACT: G5b takes the side from the trade and tests the broker quantity only for zero, so (INTERPRETATION) a reversed position gets a stop, or a MARKET exit, that enlarges it. The same comparison reads a NaN quote as a breached stop, for a LONG and a SHORT trade (L3291-3320; A09 PD-14, inherited).
- **Evidence:** RC-S047, RC-S052 to RC-S057, RC-S065; A09 PD-04, A02 K-07 (inherited).
- **Result and classification:** ISSUE (intent conflict IC-08 on the level), with a MATCH part: the order type; the code places a stop-limit SL, which replaces the SL-M of LD RC7 and M25 RC7 (IS-214). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails for the level (LD RC7 intends `sl_initial`); for the REJECTED block (c) not established; the missing alert and kill: (a) fails (no mechanism exists); the failed order-book read taken as "no live SL": (c) not established; the 0.0 price: (a), (b) and (d) hold, (c) fails as in A04 RD-12. Not given. OPEN FOR RAMA.
- **Severity or impact:** not minor: a naked trade can stay without a recovery stop and without an alert.
- **Owner:** A12 (ORC); A11 (the trailed stop and the SL rows).
- **Cross-reference:** RC-P16, RC-P23; RC-U03; lead 5 (section 4.3); AR-16; question Q-04. AR-27 (the same call without the position); A04 RD-12 (inherited); IC-22.
- **Rama:** OPEN FOR RAMA: question Q-04 (which level a recovery stop should use, and whether it should come before a force exit).

##### AR-18 — G5b and CHECK9 act during the square-off windows: once EOD marks the legs CANCELLED, G5b can place a recovery SL, or a MARKET exit, on a position the square-off is closing, and gates on neither the kill, the time nor a pending square-off exit; CHECK9 skips a trade with a COMPLETE leg or a pending MARKET 'EOD' row, but not one with an EOD LIMIT or a MIS exit, and soft-kills in any case (ISSUE)
- **Area and flow:** the reconciler cycle between a square-off's leg cancel and its exit fill (ORC L1000-1005, L2774-3155, L3159-3404; EOD L947-1025; MIS's leg cancels, EM-S029).
- **Issue category:** consistency across components; flow and state (two components act on one position) (examined: weakness).
- **Intended behaviour and source:** M22 EOD5 and LD EOD4: the soft kill blocks new entries during EOD (IS-071, IS-094); the FIX-155 comment's purpose (no cascade, IS-046); the 03-Sep design: cancel verified before the position is left unprotected (IS-118). HISTORICAL. CHECK9's docstring (ORC L2785-2786, IS-044) expects G5b to act only "once soft_kill clears"; no other source covers the reconciler during a square-off.
- **Actual code path:** G5b: ORC L3186-3255 checks no kill, time or 'EOD' row (RC-S056); CHECK9: L2824-2836 (skips a trade with a COMPLETE SL, TGT or EOD row), L2886-2898 (no exit while an 'EOD' MARKET row is PENDING, SUBMITTED or OPEN), L2917-2924 (the soft kill in any case); EOD PASS 1 marks the legs CANCELLED (EM-S046) and waits up to 120 s for its LIMIT exits (CFG L365) while the reconciler runs every 15 s (CFG L469); EOD's LIMIT has trigger 0, so it is not a live SL (ORC L3438-3440).
- **Actual behaviour and effective value:** INTERPRETATION: RC-S070; a G5b SL placed then can fill against a position the EOD exit also closes. Whether either occurred is UNKNOWN / NOT ESTABLISHED (RC-U04).
- **Evidence:** RC-S047, RC-S048, RC-S053, RC-S056, RC-S069, RC-S070; EM-S029, EM-S046.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: no mechanism exists for a square-off in progress.
- **Severity or impact:** not minor where it occurs: an extra order on a closing position, or a soft kill during the square-off.
- **Owner:** A12 (ORC, EOD, MIS).
- **Cross-reference:** RC-P20; RC-U04; EQ-20; AM-07.
- **Rama:** not needed.

##### AR-19 — The reconciler's cancels pass no variety and its leg selection does not exclude EXPIRED, so a CO leg's cancel would fail and be read as ambiguous (ISSUE (latent))
- **Area and flow:** `_cancel_orphaned_orders_for_trade` (ORC L1671-1763) and `_dedupe_exit_leg` (L3472-3617).
- **Issue category:** consistency across components (the cancel's variety; the status sets); weakness (a decision taken on free text) (examined: failure handling).
- **Intended behaviour and source:** `_flatten_broker_position`'s docstring on CO (IS-024); EOD's CO handling (`cancel_co_bracket`, EM-S053); `_mark_order_cancelled_local` itself protects EXPIRED (ORC L1765-1784). HISTORICAL.
- **Actual code path:** ORC L1694-1699 (the selection excludes CANCELLED, COMPLETE, REJECTED and FAILED, not EXPIRED); L1715 (`cancel_order(broker_id)` with no variety); L3541 (the de-dup cancel, no variety; SL de-dup skipped for CO).
- **Actual behaviour and effective value:** FACT: RC-S014, RC-S058. INTERPRETATION: a CO trade's leg cancel goes without its variety and an EXPIRED row is sent to the broker; CO was not used (RC-S037, HISTORICAL). FACT (inherited; A04 CS-04, owner A12 for these markers): the reconciler decides "already gone" or "being processed" from substrings of the broker's reason text (ORC L126-134, IS-191; used at L1731-1762 and L3547-3549); a gone marker sets the row CANCELLED, any other text leaves it. The real texts are UNKNOWN / NOT ESTABLISHED, as A04 records; the result stays A04 CS-04's ISSUE, counted there.
- **Evidence:** RC-S014, RC-S037, RC-S058; A04 MO-13, PR-14 (inherited).
- **Result and classification:** ISSUE (latent: CO trades are needed). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails (CO not established in use). Not given.
- **Severity or impact:** latent: basis — CO trades.
- **Owner:** A12 (ORC); A04 (the cancel interface).
- **Cross-reference:** RC-P21; A04 MO-13, PR-14. A04 CS-04 (inherited); AR-47, AR-49 (cancels that the broker refuses).
- **Rama:** not needed.

##### AR-20 — The stale-order sweep marks every non-terminal order of a terminal trade CANCELLED, REJECTED rows included, without asking the broker, so an order still live at the broker is recorded as cancelled (ISSUE)
- **Area and flow:** `sweep_stale_orders` (ORC L472-536), at boot and inside the EOD fire.
- **Issue category:** flow and state (a status set without a broker check) (examined: consistency across components).
- **Intended behaviour and source:** the sweep's docstring: it "backstops any orphan order row that a broker-side cancel finalized without updating the local DB" (ORC L472-484, IS-045); A03 P-06, R-03 and R-09 (inherited: the status sets). HISTORICAL. The docstring's case is an order already cancelled at the broker.
- **Actual code path:** ORC L486-536 (status not COMPLETE, CANCELLED, FAILED, EXPIRED; trade terminal; one UPDATE; no broker call).
- **Actual behaviour and effective value:** FACT: RC-S067. INTERPRETATION: a leg whose broker cancel raised (RC-S014) or an ENTRY of a trade CHECK6 failed (AR-14) is marked CANCELLED while it may be live (RC-S068); a REJECTED row becomes CANCELLED.
- **Evidence:** RC-S014, RC-S067, RC-S068; A03 P-06, R-03, R-09 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established. Not given.
- **Severity or impact:** not minor: a live order can disappear from the local record.
- **Owner:** A12 (ORC); A03 (the status sets, as recorded).
- **Cross-reference:** RC-P19; AR-14; OIR A03-31, A03-34 (inherited). AR-47 (legs left live after a refused cancel).
- **Rama:** not needed.

##### AR-21 — CHECK8 only logs CO_SL_DRIFT_DETECTED and relies on "alert_watcher relays to Telegram", but the alert watcher reads sentinel files written through `alerts/critical.py` and sends e-mail; nothing turns that log line into an alert (ISSUE (latent))
- **Area and flow:** CHECK8 (ORC L4081-4158); the alert watcher (`scripts/alert_watcher.py`, outside A12).
- **Issue category:** failure handling (an alert that cannot fire); consistency across components.
- **Intended behaviour and source:** CHECK8's docstring: "Log CRITICAL with grep tag CO_SL_DRIFT_DETECTED (alert_watcher relays to Telegram)" (ORC L4087-4091, IS-030); the alert watcher's docstring: it "Finds .flag sentinel files written by alerts/critical.py, sends each via SMTP email" (L4-8, IS-049). HISTORICAL.
- **Actual code path:** ORC L4139-4156 (log and a RECOVERABLE action; no notifier call); `core/logger.py` (file and stdout handlers only); `write_critical_sentinel` is called by the notifier and other modules, not by ORC (repository search).
- **Actual behaviour and effective value:** FACT: the drift is logged and recorded, not alerted (RC-S062). CO was not used (RC-S037, HISTORICAL). FACT (latent; A04 RD-09, inherited): CHECK8 converts `trigger_price` with `float(...)` (L4110), so an order whose field is present but None raises; the exception is caught by the cycle's guard and CHECK8 is skipped.
- **Evidence:** RC-S037, RC-S062; A11 LC-08 (inherited).
- **Result and classification:** ISSUE (latent: CO trades are needed). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails (CO not established in use). Not given.
- **Severity or impact:** latent: basis — CO trades.
- **Owner:** A12 (ORC); A14 (`scripts/alert_watcher.py`, by the index).
- **Cross-reference:** RC-P23; A11 LC-08. A04 RD-09 (inherited).
- **Rama:** not needed.

##### AR-22 — CHECK1 can close a carried delivery trade whose holding is live: the only exclusion is an ACTIVE `gtt_state` row, a failed GTT read gives an empty exclusion set, and the stuck-EXITING route calls CHECK1 with no delivery test at all (ISSUE)
- **Area and flow:** the delivery exclusion and CHECK1 (ORC L860-889).
- **Issue category:** failure handling (a read that fails open); flow and state (premature closure) (examined: weakness).
- **Intended behaviour and source:** ORC L860-864: a carried CNC holding "lives in holdings() not positions(), so CHECK1 would wrongly mark it CLOSED_MANUAL" (IS-021), against L867 "gtt_state read must never break reconcile" (IC-20); the 05-Aug record: "the delivery exclusion is applied at 3 of 4 paths", the empty set after a failed read is "CONFIRMED DESIGN" (`docs/audit/check1_product_skip_step1_05aug2026.md` L212-268, L294-302), and the 04-Aug record on the holdings-blind readers (L24-61) (IS-215); the contract §6: the vocabulary is "dependent" on FIX-183's adoption prepass for carried CNC (IS-115); A04 RD-05's citation of the GTT monitor's rule "never treat no-data as no-positions" (inherited). HISTORICAL.
- **Actual code path:** ORC L833 (the FIX-183 prepass, fail-safe); L865-868 (`except Exception: _delivery_rows = []`); L882-889. ORC L955, L1535-1542 (EXITING trades; no delivery test).
- **Actual behaviour and effective value:** FACT: RC-S073. INTERPRETATION: such a trade is claimed CLOSED_MANUAL, its SL and TGT rows are cancelled (the GTT is not touched, ORC L1696-1699) and its capital is released while the holding is live. Whether this occurred, and whether a CNC trade reaches EXITING, is UNKNOWN / NOT ESTABLISHED (RC-U06).
- **Evidence:** RC-S065, RC-S073.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: the failed read: (d) fails (the comment L867 and the 05-Aug record intend the empty set); a holding without an ACTIVE row and the EXITING route: (c) not established. Not given.
- **Severity or impact:** not minor: a live holding can lose its trade and its protection.
- **Owner:** A12 (ORC); A11 (the GTT state, boundary).
- **Cross-reference:** RC-P24; RC-U06; lead 5 (section 4.3). AR-44 (the start-up check); A11 LC-25 (inherited); IC-20.
- **Rama:** not needed.

##### AR-23 — The in-flight entry recovery in ORC never runs at the committed wiring, because `order_placer` is not passed; the path it replaced is gone and CHECK6 reads PENDING_FILL only, so nothing resolves a timed-out (UNKNOWN_IN_FLIGHT) or crashed (PENDING) entry (ISSUE)
- **Area and flow:** `_recover_in_flight_entries` (ORC L4169-4621) and its gate (L844-845); MAIN L3123-3138.
- **Issue category:** weakness (a mechanism that is not wired); failure handling (restart and time-out recovery); consistency across components.
- **Intended behaviour and source:** the comment at the call site: "Replaces the old post-G5b _check_unknown_in_flight (timeout-only, blind FAILED)" (ORC L835-843; IS-027); `docs/design/a1_e1_orphan_fix_design_02jul2026.md` L82, L99 (both sources, wired into the start-up and the regular reconcile) and SYSTEM_MAP L1378 (IS-216); A10 STUDY 6.2 and D-48 B2 (inherited, IS-164). HISTORICAL.
- **Actual code path:** MAIN L3123-3138 (no `order_placer`); ORC L844-845; OP L1433-1465 (UNKNOWN_IN_FLIGHT), L1065 (PENDING); SS L1897 (CHECK6's query); OM L340-384 (detects and logs only); KS L93 (the kill's list has neither status).
- **Actual behaviour and effective value:** FACT: RC-S001, RC-S064. INTERPRETATION: such a trade keeps its status, and its reservation for the life of the process, until an operator acts; if the order filled, the position has no managed trade: CHECK2 gives a PENDING trade a WARNING only and files an UNKNOWN_IN_FLIGHT one as a human order (ORC L938-946; AR-28). Lead 5 (a): the recovery's `needs_tgt_retry` flag is not reached. FACT: no code writes the `system_events` type RECOVERY, which the schema comment describes as "written when reconciler completes recovery procedure" (`core/schema.sql` L450; A03 Q-03, inherited).
- **Evidence:** RC-S001, RC-S046, RC-S064, RC-S065; A10 AS-07, A06 EV-04, A09 FL-06, A03 P-08 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails: the recovery is not wired at the committed set-up (MAIN L3123-3138; the A09 reading of (b) for unwired mechanisms); the recovery's semantics are A10's, which A10 records. Not given.
- **Severity or impact:** not minor: timed-out and orphaned entries have no correlating recovery.
- **Owner:** A01 (the wiring); A10 (the semantics); A12 (the code in ORC).
- **Cross-reference:** RC-P18; AR-14; lead 5 (section 4.3); OIR A03-35 (inherited). A04 CS-08; A10 AX-01 (part (iv)), which this record answers for A12: the test's result is the same; AR-28.
- **Rama:** not needed.

##### AR-24 — Runtime occurrence of the reconciler's cases (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** all of part AR.
- **Issue category:** UNKNOWN (runtime evidence needed).
- **Intended behaviour and source:** Document 06, section 4.2 (runtime behaviour without surviving evidence is UNKNOWN / NOT ESTABLISHED).
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: RC-U01 to RC-U08 (the clone holds no production logs or databases for these cases; INV, SN-S085).
- **Evidence:** RC-U01 to RC-U08.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** not established.
- **Owner:** A12.
- **Cross-reference:** HO-U01; AR-02, AR-07, AR-12, AR-14, AR-15, AR-17, AR-18, AR-22, AR-25 to AR-29, AR-44, AR-46 to AR-51; lead 7 (section 4.3).
- **Rama:** not needed.

##### AR-25 — CHECK9 takes a live stop for a missing one when the stop was not in the list it read before, and sends an emergency MARKET exit beside it (ISSUE)
- **Area and flow:** `_check9_missing_exits` and `_confirm_genuinely_naked` (ORC L2774-3017), `_emergency_market_close` (L3019-3155).
- **Issue category:** failure handling (a wrong reading of a broker status); flow and state (duplicate exits) (examined: consistency across components).
- **Intended behaviour and source:** the docstring L2963-2983: the read must tell a filled stop from one that "genuinely VANISHED (cancelled/rejected — potentially a naked position)"; naked "ONLY if the SL did NOT fill AND the broker still shows an open position"; both reads failing counts as naked ("Fail-safe") (IS-217). HISTORICAL.
- **Actual code path:** ORC L2792-2812, L2860, L2984-3017, L3078-3086; ZA L1908-1922 (the list keeps OPEN and TRIGGER PENDING only).
- **Actual behaviour and effective value:** FACT: any last status other than COMPLETE counts as "did not fill", "TRIGGER PENDING" included (L3017). INTERPRETATION: a stop in a status the list drops (for example while it is modified), or one placed between the list read and the row read, is taken for missing; CHECK9 then sends a MARKET exit, a soft kill and a CRITICAL alert while the stop is live, and does not cancel the stop.
- **Evidence:** RC-S047, RC-S048; A04 RD-07 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) and (b) hold; (c) not established (a transient status or a placement in that moment is not shown); (d) is open (the return rule intends the outcome, the purpose does not). Not given.
- **Severity or impact:** not minor: an unwanted exit, a soft kill and a possible second fill. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (ORC); A04 (the list, RD-07, as recorded).
- **Cross-reference:** AR-15, AR-16, AR-40; A04 RD-07 (section 4.6).
- **Rama:** not needed.

##### AR-26 — Under a HARD_KILL the reconciler sends a new full-size flatten in every 15 s cycle for an entry that filled unrecorded, without a row, a memory or a cancel of the earlier order (ISSUE)
- **Area and flow:** CHECK2 → `_check2_inflight_orphan` → `_flatten_broker_position` (ORC L926-946, L2034-2223, L2301-2341); the kill's broker sweep (KS L1911-1995).
- **Issue category:** flow and state (the same position processed repeatedly); weakness (no memory, no row) (examined: consistency across components).
- **Intended behaviour and source:** FIX-181, ORC L2014-2018: "we flatten it here as a backstop to the kill_switch broker-position sweep" (IS-222). HISTORICAL. No source speaks of repeated or parallel exits.
- **Actual code path:** ORC L2206-2223, L2313-2341; KS L1916-1995; CFG L469.
- **Actual behaviour and effective value:** FACT: each cycle that still sees the position places another exit for its whole quantity (a LIMIT 1 % through the LTP, or a MARKET without one); nothing is stored or cancelled. INTERPRETATION: a LIMIT that has not filled within 15 s, or the kill's own order, is live beside the new one; if both fill, the position is reversed.
- **Evidence:** RC-S034, RC-S036.
- **Result and classification:** ISSUE (a weakness that the code shows). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: no mechanism against the repeat exists.
- **Severity or impact:** not minor: two or more exits for one position. Occurrence: UNKNOWN / NOT ESTABLISHED (HISTORICAL: INFLIGHT_ORPHAN_FLATTEN had 0 rows in the July and 01-Aug records).
- **Owner:** A12 (ORC); A13 (the kill's sweep).
- **Cross-reference:** AR-10, AR-16, AR-31; EQ-26 (the kill's exits beside EOD's).
- **Rama:** not needed.

##### AR-27 — After a duplicate-stop clean-up the reconciler places a recovery order without testing whether the position still exists, and always reports it as placed (ISSUE)
- **Area and flow:** `_dedupe_exit_leg` (ORC L3509-3617) → `_g5b_crash_recovery_sl` (L3159-3404).
- **Issue category:** failure handling (a result that is not read); weakness (a false alert text) (examined: flow and state).
- **Intended behaviour and source:** SYSTEM_MAP L1393: "re-verify + re-place via G5b if the cancel races a fill" (IS-209); the comment ORC L3578-3580: "Re-place protective SL NOW via the (Layer-1-guarded) G5b path"; G5b's docstring (FIX-186, ORC L3175-3180): skip when the snapshot shows no position (IS-223). HISTORICAL.
- **Actual code path:** ORC L3572-3593, L3199-3255, L3292-3325, L3616.
- **Actual behaviour and effective value:** FACT: the snapshot is not passed, the result is not read and the text "re-placed protective SL (canonical raced to fill)" is fixed. INTERPRETATION: when the kept stop has just filled, G5b places a new order for a position that is closing: a MARKET exit if the price is at or through the stop, otherwise a new stop. The CRITICAL alert says "re-placed" even when nothing was placed.
- **Evidence:** RC-S058, RC-S053 to RC-S055.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: the re-place without a position test: (d) fails (SYSTEM_MAP and the comment intend the re-place); the false text: (a), (b) and (d) hold, (c) not established. Not given.
- **Severity or impact:** not minor: an extra order after a filled stop, and an alert that can be false.
- **Owner:** A12 (ORC).
- **Cross-reference:** AR-17, AR-19, AR-40, AR-49, AR-50, AR-52.
- **Rama:** not needed.

##### AR-28 — CHECK2 recognises the system's own filled entry only while its trade is PENDING or PENDING_FILL: a timed-out or force-cancelled entry that filled is filed as an operator's order, also under a HARD_KILL, and a PENDING one is left without a stop, an alert or a limit in time (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** CHECK2's routing (ORC L926-946), `_check2_orphan_adoption` (L1796-1885), `_check2_inflight_orphan` (L2008-2241).
- **Issue category:** intended against actual; failure handling; flow and state (an entry's status set that is too narrow) (examined: consistency across components).
- **Intended behaviour and source:** FIX-182, L1800-1804 ("the system has no record of this symbol at all"; IS-022); FIX-181, L2010-2018 (under a HARD_KILL also an entry "force-marked CANCELLED while it actually filled"; "The position must not survive the kill") and L2023-2025 ("the normal fill path (order_monitor) will transition this trade to OPEN within a cycle or two") (IS-222). HISTORICAL.
- **Actual code path:** ORC L938-946, L1838-1885, L2225-2241; OP L1433-1465, L1963-2008; OM L1107-1124, L1192-1199, L831-841; SS L709-727.
- **Actual behaviour and effective value:** FACT: an UNKNOWN_IN_FLIGHT, FAILED or CANCELLED trade is not looked up; its position is logged once a day at INFO, gets one WARNING if naked, and is neither protected nor flattened. FACT: for a PENDING trade each cycle writes a WARNING log line and returns COSMETIC, without a limit. INTERPRETATION: a filled entry in one of these states is a live position without a managed trade.
- **Evidence:** RC-S030 to RC-S032, RC-S034, RC-S035; A04 CS-08, A10 AX-01 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered for the PENDING and the UNKNOWN_IN_FLIGHT case: (c) not established (a placement that timed out or crashed after the broker had accepted the order). KNOWN DEFECT contested for the force-cancelled entry under a HARD_KILL: (a), (b) and (d) hold; (c) holds if the docstring's own naming of the case is enough (as KS L1712-1714 names it), and is not established under the A09 reading (no record of an occurrence; `docs/audit/orphan_adoption_forensics_22jul2026.md` L237-241 describes the 16-Jun incident as a PENDING trade). Not given; both outcomes stated (section 15.3).
- **Severity or impact:** not minor: a live position without a stop. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (ORC); A10 and A11 (the statuses, boundary); A01 (the wiring of the recovery).
- **Cross-reference:** AR-10, AR-14, AR-23; A10 AX-01, AL-02 (inherited).
- **Rama:** not needed to classify; Q-01 covers operator orders, this record the system's own entries.

##### AR-29 — CHECK2 takes the normal GTT sale of a carried delivery position for an over-sell by the system and sends a MARKET BUY (MIS) for the quantity sold (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** the delivery monitor's exit (GM L486-613), then CHECK2 in the next cycle (ORC L926-946, L1796-1984).
- **Issue category:** intended against actual; logic (the over-sell signature); consistency across components (examined: flow and state).
- **Intended behaviour and source:** ORC L860-864: delivery trades "are managed by CncGttMonitor ... NOT by the position/SL/exit checks below" (IS-021); GM L13-14: the GTT exit is "the PRIMARY delivery exit path, SYSTEM-OWNED (not human)" (IS-224); ORC L1893-1901: the signature is "a duplicate exit leg that filled" and "Unambiguous-only" (IS-209). HISTORICAL.
- **Actual code path:** ORC L660-667 (the reconciler runs first, then the delivery monitor); GM L504-506, L519-528, L552, L591-593, L605; SS L2423-2468; ORC L865-870, L926-946, L1832-1836, L1902-1937, L1944-1952; CFG L469.
- **Actual behaviour and effective value:** FACT: the monitor closes the trade, writes `exit_time` = now and sets the GTT row to CLEANED; 15 s later the symbol is in neither exclusion set. The over-sell test asks for a LONG trade closed within 300 s, a negative quantity not larger than the traded one and a price within 2 % (skipped when a price is 0); it tests neither the product nor a duplicate leg. HISTORICAL: on the day of the sale the broker shows holdings 0 and a CNC row of -N (IS-233). INTERPRETATION: when the monitor finalises the exit on that day (by an in-hours run or a later start), the reconciler buys the sold quantity back as MIS, with no `orders` row and no tracking. The same follows when the operator sells the holding in Kite (GM L519-528). In the next cycle the symbol is noted as a human one (ORC L1839), which also adds Rs 5,000 to G3's tolerance (CFG L472). EOD's residual sweep skips the symbol (no trade row of the day); the MIS square-off sells it only if a pass is still to come. If the broker refuses the MARKET order (AR-16), the CRITICAL alert calls the closed trade a "NAKED residual, MANUAL action required".
- **Evidence:** RC-S030, RC-S031, RC-S033; IS-233 (the 06-Aug and 07-Aug measurements; the unit test whose residual has the same shape).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT contested: (a) holds; (b) holds for a normal sale finalised that day (the row's average price is 0 or within 2 % of the exit price, which no source in the repository states; the exit time was written; the symbol was not already noted as a human one that day); (d) holds: no source intends a buy-back; (c) holds if GM L469-470's own naming of the case is enough (delivery is enabled, CFG L142, L155), and is not established under the A09 reading used in AR-16 and EQ-08, because the broker's row is known from HISTORICAL records only. Not given; both outcomes stated (section 15.3).
- **Severity or impact:** not minor: an unwanted order for a position that was correctly closed. Occurrence: UNKNOWN / NOT ESTABLISHED (HISTORICAL: SYSTEM_OVERSELL had 0 rows in the July and 01-Aug records; before the F6 repair of 27-Aug-2026 the exit was not finalised on the day of the sale, so the symbol stayed excluded).
- **Owner:** A12 (ORC); A11 (the delivery monitor, boundary).
- **Cross-reference:** AR-01, AR-10, AR-11, AR-16, AR-22, AR-46; IS-021.
- **Rama:** not needed to classify.

##### AR-42 — G3 alerts on capital drift but does not kill, against M25's "DO soft_kill"; its tolerance in session is far wider than the locked decision's (ISSUE, with a MATCH part; OPEN FOR RAMA)
- **Area and flow:** `_g3_capital_drift` (ORC L3693-3990).
- **Issue category:** intended against actual (conflicting sources); weakness (alerting).
- **Intended behaviour and source:** M25 RC8 (L133-146, L301-303): a percentage test against `available`, CRITICAL alert, "Do NOT auto-correct (operator decision). But DO soft_kill to prevent further trading." (IS-218); LD RC8 (L2278-2286): event and CRITICAL alert above `capital_drift_tolerance` (IS-219); ORC's docstring RC8 (L30-38, IS-020): the same bare tolerance; the comments of FIX-182 and FIX-190 (ORC L3865-3875) and CFG L470-472 (IS-056): 10 % in session, Rs 5,000 more with human orders; `docs/decisions/11_absolute_kill_ladder.md` L166-172: the Rs 5,000 stays, "alert-only and non-escalating" (IS-220); LD P1: "no hardcoded times anywhere else" (IS-237). HISTORICAL. The sources differ on the reaction and on the tolerance (IC-21).
- **Actual code path:** ORC L3776-3788 (live only), L3853-3863 (0.0 outside 09:00-15:45; the two times are constants, L117-118), L3871-3890 (tolerance), L3898-3962 (alert at most once in 30 minutes, CFG L473); DH L147-160 (source `order_reconciler` does not escalate).
- **Actual behaviour and effective value:** FACT: event, ERROR line and CRITICAL alert; no kill. FACT (arithmetic): with an expected net of Rs 10,000 the alert starts above Rs 1,000 in session, above Rs 6,000 once a human symbol is noted, and above Rs 50 outside the session. FACT: the skips (paper, time-out, 0.0 outside hours) do what the docstring says; the attribute default for the margins does not change the result. FACT: the window 09:00 to 15:45 is held in ORC itself, not taken from `core/market_windows.py` (A01 C11, inherited: ISSUE (minor), counted there). FACT: the `reconciliation_log` description still calls the expected broker net "local" (ORC L3984-3987), the label that the alert's comment gives up as misleading (L3928-3932).
- **Evidence:** RC-S059, RC-S060; the A09 evidence file `A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md` L187-191 (both tolerance keys are A12's).
- **Result and classification:** ISSUE, with a MATCH part (the live-only run, the zero skip and the alert against LD RC8). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails (the sources conflict). Not given. OPEN FOR RAMA.
- **Severity or impact:** not minor: the reaction decides whether new entries stop, and the tolerance whether an alert goes out.
- **Owner:** A12 (ORC); A09 (the formulas, LR-02) and A13 (the kill switch).
- **Cross-reference:** RC-P23; AR-10 (human symbols); AR-13 and IC-11 (the same conflict for CHECK5); IC-21; A09 LR-02 (inherited).
- **Rama:** OPEN FOR RAMA: question Q-05 (with AR-13).

##### AR-44 — The start-up check for delivery positions carried overnight reads `positions()` only, where a carried holding does not appear, so it cannot warn of what it is for; after a sale it can warn falsely (ISSUE, with a MATCH part; KNOWN DEFECT contested)
- **Area and flow:** `_check_cnc_overnight_positions` (ORC L743-812), once at `start()`.
- **Issue category:** intended against actual; weakness (alerting) (examined: consistency across components).
- **Intended behaviour and source:** the docstring (L744-754): warn of "unexpected overnight carry-over positions"; advisory, no exit, no kill (IS-221); the 04-Aug record: "a check whose entire purpose is spotting CNC positions the system did not open reads `positions()` only" (L66-74, IS-215). HISTORICAL.
- **Actual code path:** ORC L756, L777-812 (L790 tests the quantity only for zero).
- **Actual behaviour and effective value:** FACT: only rows of `get_positions()` are tested. HISTORICAL (ORC L861-863; GM L469-470; the 04-Aug record L68-71): from the day after the purchase a delivery position is in `holdings()`. INTERPRETATION: a delivery position carried from an earlier day never raises the warning. FACT: a negative (sold) CNC row passes the test at L790. HISTORICAL: such a row exists on the day of a sale (IS-233). INTERPRETATION: a start later that day raises a false carry-over WARNING for a closed trade. MATCH part: the check is advisory, as intended.
- **Evidence:** RC-S066; IS-152; A04 RD-22 (inherited).
- **Result and classification:** ISSUE, with a MATCH part. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT contested for the missing warning: (a) holds; (b) holds for every holding of an earlier day; (d) holds (no source intends the gap; the 05-Aug record L422 only calls the reader advisory); (c) holds if the docstring's own naming of the case is enough (delivery is enabled, CFG L142, L155), and is not established under the A09 reading used in AR-16, because the split between the two broker reads is known from HISTORICAL records only. Not given; both outcomes stated (section 15.3).
- **Severity or impact:** not minor: an alert is missing, and one can be false.
- **Owner:** A12 (ORC); A04 (the two reads, RD-22, a match there).
- **Cross-reference:** AR-22; AR-29; A04 RD-22; A09 LR-17 (inherited).
- **Rama:** not needed to classify.

##### AR-46 — CHECK2's WARNING "NO protective stop at the broker" rests on regular open orders only: a delivery position protected by a GTT, and the negative CNC row of a delivery sale, are both reported as naked (ISSUE; KNOWN DEFECT contested)
- **Area and flow:** `_position_is_naked` and the WARNING of `_check2_orphan_adoption` (ORC L1846-1868, L1986-2006).
- **Issue category:** intended against actual; weakness (a false alert) (examined: consistency across components).
- **Intended behaviour and source:** ORC L1850-1851: "A human position WITH its own protection stays silent (FIX-182 unchanged)"; docstring L1990-1991: the default "keeps an operator's own protected manual orders silent" (IS-234). HISTORICAL.
- **Actual code path:** ORC L1852-1868, L1986-2006; MAIN L3134; ZA L1898-1923.
- **Actual behaviour and effective value:** FACT: only OPEN and TRIGGER PENDING regular orders with a trigger price on the opposite side count as protection; a GTT and the product are not looked at. INTERPRETATION: an operator's delivery position with a GTT gives the WARNING on its buy day; a delivery sale gives it as a "short" without a stop. It is sent once a day for each symbol.
- **Evidence:** RC-S031; HISTORICAL (IS-225): IA-P5-06, IA-P8-04, `docs/expected_alarms.md` L262-275, `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L318-333: five alerts on 31-Jul, all false; the records differ on the cause (a held basket with GTTs, or the sale of that day).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT contested for the GTT case: (a), (b) and (d) hold; (c) holds if "its own protection" is meant in general, and fails if it means a regular stop order only, which is all that the docstring describes ("a long needs a SELL stop", L1987-1988). For the sale: (c) not established (no intent source names it; the broker's row is known from HISTORICAL records only). Not given; both outcomes stated (section 15.3).
- **Severity or impact:** not minor: the alert states a fact about the broker that is false; it changes no order, close or capital figure.
- **Owner:** A12 (ORC).
- **Cross-reference:** AR-10; AR-29 (the same negative CNC row); IS-133.
- **Rama:** not needed to classify.

##### AR-47 — A protective leg whose cancellation fails is "left for retry", but after CHECK1 no code cancels it again; it can stay live at the broker and is later written CANCELLED; CHECK4's alert says "Old SL/TGT cancelled" whatever the broker answered (ISSUE)
- **Area and flow:** `_cancel_orphaned_orders_for_trade` (ORC L1671-1763) in CHECK1 and CHECK4.
- **Issue category:** intended against actual; failure handling (a retry that does not exist); flow and state (a live order without a trade).
- **Intended behaviour and source:** ORC L1692: "any other error → leave alone for retry; log ERROR" and L1757 "left for retry"; L2503-2505: "Cancel stale SL/TGT orders (they're sized for old qty)" (IS-025); the exit-fill path's OCO comment, OP L2427-2428: "so a late fill can't re-open a naked position" (IS-226). HISTORICAL.
- **Actual code path:** ORC L1230-1231, L1275-1278, L1716-1721, L1755-1762, L978-981, L2506-2523, L1000-1002; OP L2379-2385; SS L1162, L1197; KS L93; ZA L1058-1074; ORC L472-536.
- **Actual behaviour and effective value:** FACT: in CHECK1 the claim comes before the cancellation and no later reader selects the trade, so a refused or raised cancellation is final; the `reconciliation_log` row keeps `success` 1 and does not name the failed cancellation. FACT: the committed adapter returns a broker error or a time-out as `success=False`; then the close alert is the CRITICAL text with the note "ambiguous_cancel_reason" (CC L108-109); only the rate limiter's wait can raise. FACT: in CHECK4 the quantity is reduced first; the next cycle finds the trade HEALTHY, and an SL row that was not cancelled keeps G5b out (L1000-1002), so the leg of the old size stays until another path meets it (the other leg's fill, EOD's step 3b, the MIS unit or the kill). INTERPRETATION: such a leg can fill after the close and open a reversed position; the over-sell check looks back 300 s (L1889), and later the position is noted as a human one (AR-10). FACT: no reconciler check looks for a working broker order that has no local `orders` row: CHECK6 and CHECK9 test whether a known order ID is in the broker's list (ORC L2611, L2792), and only CHECK2's protective-stop test (L1992-1999) and G5b's live-stop test (L3435-3441) read the list by symbol, for a stop. INTERPRETATION: an exit leg that A11 placed but could not record (A11 RQ-28, RQ-29, inherited) stays live after the trade is closed.
- **Evidence:** RC-S014, RC-S039, RC-S067, RC-S068; A04 PR-12 (inherited).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT not considered for the retry (no mechanism). For CHECK4's alert text: (a), (b) and (d) hold, (c) not established (the broker's refusal is known from HISTORICAL records only; the A09 reading). Not given.
- **Severity or impact:** not minor: a live order can outlast its trade, and a stored status and an alert are false. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (ORC); A04 (the cancel interface, PR-12 as recorded).
- **Cross-reference:** AR-10, AR-12, AR-19, AR-20, AR-49; A04 PR-12, PR-14; A10 AS-08 (inherited: the reconciler as backstop of a failed cancel).
- **Rama:** not needed.

##### AR-48 — CHECK1 closes a trade and releases its capital on one position reading, taken before the open trades are read; a late or stale answer closes a live trade (ISSUE)
- **Area and flow:** the position and trade reads (ORC L847-889) and CHECK1 (L1194-1498).
- **Issue category:** weakness (a decision on one reading); flow and state (premature closure) (examined: failure handling, intended against actual).
- **Intended behaviour and source:** M25 CHECK 1: "check if symbol missing from broker positions", then mark CLOSED_MANUAL and release (IS-076): one reading. ORC L1133-1136 and `docs/audit/check1_deferral_26jul2026.md` L74-78 name the stale-snapshot case and its harm (IS-227). HISTORICAL.
- **Actual code path:** ORC L850, L858, L877-889, L1219-1231, L1162-1165; `orders/order_manager.py` L409-421; CFG L475.
- **Actual behaviour and effective value:** FACT: one reading decides; there is no second read and no entry-age test; the deferral is off (0.0) and would test another case (a leg being filled). INTERPRETATION: an entry recorded OPEN between the two reads is closed at once, with the LTP as its exit price when the day has no exit-side fill of the symbol, its capital released and the CRITICAL text "Position closed externally". The live position is then untracked (AR-10).
- **Evidence:** RC-S006, RC-S011 to RC-S013, RC-S016.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered (no mechanism tests the reading).
- **Severity or impact:** not minor: a live trade can be closed in the records and its capital released. The gap between the two reads exists at the committed set-up; for a broker answer that lags the fill the case is latent (such an answer is not established). Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (ORC).
- **Cross-reference:** AR-09, AR-10, AR-36, AR-39.
- **Rama:** not needed.

##### AR-49 — A duplicate exit leg that the broker does not let the reconciler cancel is dropped without a log line, an alert or a row, under a comment that says all extras are already terminal (ISSUE)
- **Area and flow:** `_dedupe_exit_leg` (ORC L3509-3617), called every cycle by `_check_duplicate_exits` (L3472-3507).
- **Issue category:** failure handling (a refusal that is not handled); weakness (alerting) (examined: intended against actual).
- **Intended behaviour and source:** ORC L3480-3483: the check cancels the duplicate "so the over-sell can never occur regardless of HOW the duplicate arose — the always-on net behind the Layer-1 G5b guard"; the docstring L3513: "Returns [] when there is nothing to do (0 or 1 live legs)" (IS-228). HISTORICAL.
- **Actual code path:** ORC L3536-3558 (L3557-3558: `return []   # all extras already terminal — nothing actually changed.`); compare L1756-1762 (the same refusal in CHECK1 is an ERROR and is marked ambiguous); ZA L1058-1074.
- **Actual behaviour and effective value:** FACT: a refused cancellation leaves two live legs and returns the same empty list as "nothing to do"; it is tried again each cycle. INTERPRETATION: while the refusal lasts, only the adapter's log shows that the duplicate is live; if both legs fill, the position is over-sold.
- **Evidence:** RC-S058; A04 PR-12 (inherited).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) not established (the broker's refusal is known from HISTORICAL records only; the A09 reading). Not given.
- **Severity or impact:** not minor: a live duplicate exit order stays without an alert. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (ORC); A04 (the cancel interface).
- **Cross-reference:** AR-19; AR-47 (the same refusal in CHECK1 and CHECK4); AR-11 (the over-sell cover); AR-52.
- **Rama:** not needed.

##### AR-50 — `reconciliation_log.success` is 1 for actions that failed: CHECK9's emergency exit, CHECK6, CHECK1 after a failed capital release and the duplicate-exit check; two action texts state something that did not happen (ISSUE)
- **Area and flow:** the actions returned by CHECK1, CHECK5, CHECK6, CHECK9 and `_dedupe_exit_leg`, and their storage (ORC L1069-1088).
- **Issue category:** flow and state (a false stored status); intended against actual (examined: consistency across components).
- **Intended behaviour and source:** SCH L657-658: `action_taken` "what reconciler did", `success` "1 = action succeeded; 0 = action failed"; the Audit screen's text "success (a real outcome)" (`ops_dashboard/backend/services/audit.py` L13) (IS-229). HISTORICAL.
- **Actual code path:** ORC L1207, L1380-1384, L1487-1498; L2560-2593; L2670-2681; L2917-2926, L2944-2959; L3582-3617; compare L1976-1984 (the over-sell path stores the real outcome).
- **Actual behaviour and effective value:** FACT: the value is the constant `True` in CHECK5, CHECK6, CHECK9 and the duplicate check; in CHECK1 a failed release does not change it. FACT: CHECK9's text says "soft_kill triggered" also when the call raised; CHECK5's says "CapitalDriftDetected published" also when the backoff held the event back; the duplicate check's text and alert say "re-placed protective SL" without reading G5b's answer. The dashboard shows such rows as "Success" and "Recovery Completed".
- **Evidence:** RC-S018, RC-S043, RC-S044, RC-S058; the 03-Sep incident record L50-59 (HISTORICAL, IS-117).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (b) and (d) hold; (a) is open (a constant can be read as "no mechanism"); (c) not established (a failed exit is known from HISTORICAL records only). Not given.
- **Severity or impact:** not minor: a stored status is false, and one alert can state a stop that was not placed.
- **Owner:** A12 (ORC); A15 (the dashboard readers).
- **Cross-reference:** AR-06 (the failed release), AR-13, AR-14, AR-15, AR-27, AR-45.
- **Rama:** not needed.

##### AR-51 — Nobody is told when the reconciler cannot do its work: repeated time-outs of the position read, and cycles that end on an exception, leave one log line per cycle; only authentication errors are counted (ISSUE)
- **Area and flow:** the position read in `_reconcile` (ORC L847-856) and `reconcile_once` (L633-656).
- **Issue category:** failure handling (errors only logged); weakness (alerting) (examined: intended against actual).
- **Intended behaviour and source:** LD RC11 (L2309-2315) and M25 RC12 (L180-186): skip or abort, retry at the next poll (IS-099, IS-078); ORC L466-469: "its death must be externally visible", said of the stop of these checks (IS-230); LD `fail_fast_no_silent` (L434-437, IS-189) for the caught exception. For a failure that lasts, intent is not established. HISTORICAL.
- **Actual code path:** ORC L849-856, L876, L955, L985, L633-656, L717-736; MAIN L4060-4071; KS L842-880.
- **Actual behaviour and effective value:** FACT: while the position read times out, CHECK1 to CHECK5, stuck EXITING and CHECK9 do not run in any 15-second cycle (CFG L469), and each cycle writes one WARNING line. FACT: a cycle that ends on an exception writes one ERROR line. FACT: neither case is counted, alerted, stored or shown in `/health`. INTERPRETATION: time-outs on the signal side, or general API errors on tracked orders, can raise a kill of their own (KS L842-880; OM L655-690), but neither says that the reconciler's checks do not run.
- **Evidence:** RC-S005, RC-S006, RC-S008, RC-S010; the P1 assessment calls an outage "PROTECTED (fail-safe defer + auth-kill)" and IA-P5-10 (a) records the same posture for the order monitor (HISTORICAL, IS-238).
- **Result and classification:** ISSUE (basis: a weakness that the code shows; for the caught exception also a difference from LD `fail_fast_no_silent`). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT not considered: no mechanism for a lasting failure exists.
- **Severity or impact:** not minor: during a longer read failure the checks that find closed, naked or unknown positions do not run, and no alert says so. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A12 (ORC).
- **Cross-reference:** AR-02, AR-17, AR-35; AM-13 (MIS's like gap in `/health`).
- **Rama:** not needed.

### 7.4 MATCH records

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; owner; cross-reference |
|---|---|---|---|---|---|
| AR-30 | Stuck EXITING | SYSTEM_MAP's design: flat → CHECK1 finalise; held → revert; fresh left alone (IS-124); CFG L474 comment (IS-056) | ORC L1500-1608: 30-minute cut-off; quantity 0 → CHECK1; held → `revert_exiting_to_open` with a WARNING | RC-S026 to RC-S029 | MATCH (the symbol key is AR-01). Owner A12; A11 XF-09, lead 1 |
| AR-31 | The kill-path flatten's product rules | `_flatten_broker_position`'s docstring: callers exclude CNC and CO (IS-024) | ORC L2008-2241: CNC spared, CO refused, unknown product reported then flattened, MIS flattened | RC-S034, RC-S036 | MATCH (protection is AR-16). Owner A12; A13 |
| AR-32 | The non-reentrant cycle | M25 RC3 Lock; LD RC13 (IS-080, IS-099) | ORC L633-656: `acquire(blocking=False)`; a running cycle returns [] | RC-S005 | MATCH. Owner A12 |
| AR-33 | The poll interval | LD P14; M25 RC17 (IS-093, IS-079) | CFG L469 15 s; ORC L660-667 | RC-S002, RC-S004 | MATCH. Owner A12 |
| AR-34 | The startup reconciliation | M25 RC13; LD RC14 (IS-099) | MAIN L3880 `reconcile_once()` at boot; `start` runs another before the thread | RC-S003 | MATCH (the boot order is A01 C13's, inherited). Owner A12; A01 |
| AR-35 | The auth-error counter | M25 RC12; LD RC12 (IS-078, IS-099) | ORC L717-736: three consecutive cycles → `soft_kill` | RC-S010 | MATCH for authentication errors with LD RC12 (M25 L185-186 names `record_api_failure`, the code calls `soft_kill`); time-outs and other exceptions are not counted (AR-51); the text "Counter resets on any successful broker call" is AR-03. Owner A12; A13 |
| AR-36 | The CHECK1 claim and idempotency | M25 CHECK 1 and RC15 (IS-076, IS-079) | SS L1794-1822: guarded UPDATE; a second cycle finds no open trade | RC-S013 | MATCH (the claim error is AR-06; the single reading AR-48). Owner A12 |
| AR-37 | G5b places an SL only; persisted after placement | LD RC7, RC18 (IS-098, IS-099) | ORC L3327-3350: `insert_order` leg 'SL' after a successful placement; no TGT | RC-S055, RC-S057 | MATCH (the stop level and the order type are AR-17). Owner A12; A11 |
| AR-38 | The classifier's ladder, contradiction and multiple-leg rules | The contract §4 and §5 (IS-114) | CC L92-162 | RC-S022 | MATCH. Owner A12 |
| AR-39 | The deferral default and the absent RMS and operator values | The contract §2 and §4 row 4 (IS-112, IS-114) | CFG `check1_mid_fill_defer_sec` 0.0; CS L58-64 | RC-S012, RC-S021 | MATCH (CHECK1's single reading is AR-48). Owner A12 |
| AR-40 | CHECK9's naked confirmation from the broker | the method's docstring (ORC L2963-2983, IS-217); the 03-Sep incident record: CHECK9's broker read was right (IS-117) | ORC L2963-3017: SL history or a fresh position read; both failing counts as naked | RC-S047 | MATCH for a COMPLETE stop, a flat position and both reads failing; a live stop that the list does not show is AR-25 (the guard and the PENDING row are AR-15). Owner A12 |
| AR-41 | CHECK7 publishes per drifting reservation | CHECK7's docstring: one `CapitalDriftDetected` per drifting reservation, source "fund_manager_self_check" (ORC L3994-4004, IS-048) | ORC L3994-4080 | RC-S061 | MATCH (the escalation ladder is A09's and A13's). Owner A12; A09 |
| AR-43 | The MTM refresh | ORC L3622-3623: "publish it to the FundManager for the pre-trade daily-loss gate"; "never block-all, never fabricate, never silent" (L3634-3635) (IS-029) | ORC L3621-3691 publishes; the gate reads it in shadow under CFG L324 (A09's) | RC-S063 | MATCH for the refresh and the outage route; ISSUE (latent) for the fresh stamp after a partial refresh (L3680-3687) and for a NaN price that passes the guard (L3673), as A09 FL-13 and FL-19, inherited and counted there. Owner A12 (the refresh and its guard); A09 |
| AR-45 | Non-COSMETIC actions persisted | ORC docstring RC10; LD RC10 (IS-020, IS-099) | ORC L1070-1088 | RC-S006 | MATCH for the rows being written in a completed cycle; the lost rows are AR-02, the false `success` value is AR-50. Owner A12 |
| AR-52 | Which leg the duplicate-exit rule keeps | ORC L3509-3517, L3530-3533: the earliest-placed leg is the canonical one; no SL part for CO trades (L3485-3490) (IS-228) | ORC L3503-3506, L3518-3555; `orders/order_manager.py` L763-767 (ORDER BY placed_at) | RC-S058 | MATCH for the leg that is kept (the cancel without variety is AR-19; a refused cancel AR-49; the re-place AR-27; the false `success` and text AR-50). Owner A12 |

### 7.5 Handoffs to other topics

- A11: the exit-fill handler's release after CHECK4 has released a slice (AR-12); the finalised GTT exit that CHECK2 meets as a negative CNC row (AR-29); the target side after CHECK4 (AR-12) and the trailed stop G5b does not read (AR-17); the emergency-exit row that CHECK9's guard does not count (AR-15).
- A13: whether a kill-switch producer of `OWN_KILL` is intended (AR-08); the kill's own broker sweep beside the reconciler's repeated flatten (AR-26).
- A14: the alert watcher behind CHECK8's text (AR-21; A11 LC-08 hands over the same point).
- A15: the dashboard's reading of `reconciliation_log.success` and `exit_reason` (AR-05, AR-50).
- A04: the positions coercion (A04 RD-05) behind AR-09 and the market-protection field behind AR-16, as recorded.
- A10 and A01: the unwired in-flight recovery (AR-23, AR-28), as A10 records it (AX-01).

### 7.6 Totals

AR records: ISSUE 36 (AR-01 to AR-23, AR-25 to AR-29, AR-42, AR-44 and AR-46 to AR-51), UNKNOWN / NOT ESTABLISHED 1 (AR-24), MATCH 15 (AR-30 to AR-41, AR-43, AR-45 and AR-52). KNOWN DEFECT (provisional) given 0, contested 4 (AR-28, AR-29, AR-44, AR-46). OPEN FOR RAMA 5 (AR-10, AR-13, AR-16, AR-17, AR-42). AR-42 and AR-44 were MATCH rows in the first version and are ISSUE records now.

### 7.7 Could not establish

- The broker's answer to unprotected MARKET orders on particular days (AR-16; SN-U03).
- Whether the admission rules, in every route, keep two open trades out of one symbol (AR-01; EM-U04): A07's, A09's and A10's.
- The average price in the broker's CNC row of a delivery sale, and whether the over-sell cover of AR-29 ever fired (AR-29).
- The broker's real reason texts for a refused cancel (AR-19, AR-47, AR-49; A04 CS-04).

### 7.8 Draft questions about intent for Rama (plain wording; not asked here)

- Q-04 (OPEN FOR RAMA; AR-17): When the system finds one of its trades without a stop-loss (after a crash or a partial close), (a) should the new stop use the trade's first stop-loss level or the latest one (after any trailing), and (b) should it put the stop back first and exit only if that fails, or exit at once?
- Q-05 (OPEN FOR RAMA; AR-13, AR-42): When the broker shows more shares than the system has recorded, or a capital figure that differs from the system's by more than the allowed amount, should the system stop new trades (soft kill) and alert you, or only alert you?
- Q-03 (section 6.8) also covers the reconciler's last-resort exits (AR-16); Q-01 (section 5.8) covers CHECK2 (AR-10).
