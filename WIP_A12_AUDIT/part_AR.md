## 7. Part AR — The order reconciler: the cycle, CHECK1 to CHECK9, closure classification, stuck EXITING, G5b, the stale-order sweep and the interactions with the square-offs (STUDY sections 5, 6 and 9.4; evidence file `A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md`)

### 7.1 Scope, method and the intent-source search record

- Scope: `orders/order_reconciler.py` (ORC), `orders/closure_classifier.py` (CC), `core/closure_source.py` (CS), with the wiring in `main.py` (MAIN L3123-3138, L3880, L3891, L3961) and the store queries the reconciler calls (cited at the interface, A03). The fund manager, the drift handler, the kill switch, the adapter and the order placer are cited at the interface only (A09, A13, A04, A10 and A11; D-61 D3).
- Method: as section 5.1; every statement RC-S001 to RC-S074 compared with its sources; each point RC-P01 to RC-P25 and each item RC-U01 to RC-U08 disposed of in section 7.2.
- Intent-source search record: ORC's docstrings and comments (IS-020 to IS-030, IS-044 to IS-048); CC and CS (IS-031, IS-032); the module instruction M25 (IS-076 to IS-080); the locked decisions G1, G5b, P14 and RC1 to RC20 (IS-090, IS-091, IS-093, IS-097 to IS-099); configuration (IS-056); the closure-vocabulary contract (IS-110 to IS-115); the 03-Sep incident and design records (IS-117, IS-118); the reconciliation redesign and the orphan-adoption note (IS-120, IS-121); SYSTEM_MAP's stuck-EXITING design (IS-124); the alert watcher's docstring (IS-049; outside A12, interface only); the broker rule (IS-151); the approved A03, A04, A09, A10 and A11 records (IS-161 to IS-165). Search terms: "CHECK", "MANUAL_CLOSE", "ORPHAN", "PARTIAL_CLOSE", "POSITION_GREW", "G5b", "sl_initial", "closure_source", "exit_mechanism", "OWN_KILL", "market_protection", "FIX-155", "FIX-B", "stuck", "sweep", "CO_SL_DRIFT" over `docs/`, `config/`, `orders/`, `core/` and `scripts/`.

### 7.2 Disposition of every allocated item

#### 7.2.1 STUDY points allocated to AR

| Point | Subject (short) | Record(s) | Result |
|---|---|---|---|
| RC-P01 | symbol-keyed snapshot ignoring product and side | AR-01 | ISSUE (latent) |
| RC-P02 | uncaught exceptions end the cycle and drop its log rows | AR-02 | ISSUE |
| RC-P03 | docstring "six checks"; tier vocabulary | AR-03 | ISSUE (minor) |
| RC-P04 | CHECK1 exit price: last day-wide fill; LTP later; entry-price fallback | AR-04 | ISSUE |
| RC-P05 | `exit_mechanism` never written; `exit_reason` 'MANUAL' for own exits | AR-05 | ISSUE (minor) |
| RC-P06 | unknown product closes silently without release | AR-06 | ISSUE |
| RC-P07 | system exits without rows classified external and alerted CRITICAL | AR-07 | ISSUE |
| RC-P08 | stuck EXITING: 30-minute minimum and symbol-keyed test | AR-30; AR-01 | MATCH for stuck EXITING (AR-30); ISSUE (latent) for the symbol key (AR-01) |
| RC-P09 | CHECK2 named "ORPHAN_ADOPTION" adopts nothing; the undated "Rama's decision" | AR-10 | ISSUE; OPEN FOR RAMA (Q-01) |
| RC-P10 | oversell and kill flattens without product check, row or protection | AR-11; AR-16; AR-31 | ISSUE (latent) for the oversell flatten; the protection is AR-16's; the kill path's product rules MATCH |
| RC-P11 | CHECK4 cancels both legs, leaves at most an SL; round-trip charge per slice; no row financials; repeated alerts | AR-12 | ISSUE |
| RC-P12 | CHECK5 publishes quantities as a capital event and logs every cycle | AR-13 | ISSUE |
| RC-P13 | CHECK6 blind FAILED and release without predicate, against the recovery prepass's policy | AR-14 | ISSUE |
| RC-P14 | CHECK9's guard counts MARKET rows only; in-memory block list; soft kill each detection | AR-15 | ISSUE |
| RC-P15 | emergency, G5b breach, oversell and flatten MARKET orders without `market_protection` | AR-16 | ISSUE |
| RC-P16 | G5b uses `sl_initial`; a REJECTED SL blocks recovery; no kill, time or EOD gate; no TGT | AR-17; AR-18; AR-37 | ISSUE (no TGT: MATCH with LD RC7) |
| RC-P17 | CHECK7 escalating events every cycle | AR-41 | MATCH (the escalation ladder is A09's and A13's) |
| RC-P18 | the in-flight recovery not wired | AR-23 | ISSUE |
| RC-P19 | the stale-order sweep marks REJECTED and possibly live orders CANCELLED without a broker check | AR-20 | ISSUE |
| RC-P20 | square-off and reconciler interactions | AR-18 | ISSUE (occurrence UNKNOWN) |
| RC-P21 | cancels without variety; EXPIRED not excluded | AR-19 | ISSUE (latent) |
| RC-P22 | CHECK1 claim error as COSMETIC success; failed release leaves no financials, event or alert; known intent with missing price or quantity | AR-06 | ISSUE |
| RC-P23 | failed live-SL read; G3 attribute default; CHECK8's log watcher; MTM to the daily-loss gate in shadow | AR-17; AR-42; AR-21; AR-43 | ISSUE (live-SL read, AR-17; CHECK8, AR-21 latent); MATCH (G3 attribute, MTM) |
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
- **Issue category:** intended against actual (a design rule); state (examined: consistency, data flow).
- **Intended behaviour and source:** M25 CHECK 3: "Broker position matches local trade (symbol, qty, direction)" (IS-076); M25 RC19: positions carry "symbol, qty, avg_price, product, side"; the reconciler maps the product "to system taxonomy (INTRADAY vs DELIVERY)" (IS-079). ORC's own comment discloses the collapse of a same-symbol row ("ledger #2", ORC L2059-2067, IS-023). HISTORICAL.
- **Actual code path:** ORC L877 (`{p.symbol: p for p in raw_positions}`); L889-918 (`abs(bp.qty)` against `qty_filled`); L1553-1608 (stuck EXITING reads the same map).
- **Actual behaviour and effective value:** FACT: of two position rows for one symbol the last wins; product and side are not compared; each of several local trades on one symbol is compared with the whole broker quantity (RC-S007). A LONG local trade and a broker SHORT of the same size read as HEALTHY.
- **Evidence:** RC-S007, RC-S015, RC-S027, RC-S035; the product maps through the literal `PRODUCT_TO_INTENT` (CON L5-10), not `product_resolver.intent_for` as M25 RC19 names (A04 PR-05, OIR A04-37; inherited).
- **Result and classification:** ISSUE (latent: two position rows or two open trades in one symbol are needed; whether the admission rules allow that is A07's, A09's and A10's, EM-U04). FACT; HISTORICAL. KNOWN DEFECT considered: (c) not established. Not given.
- **Severity or impact:** latent: basis — needs two rows or two open trades in one symbol, or a side reversal, not established under the committed set-up.
- **Owner:** A12 (ORC).
- **Cross-reference:** RC-P01; EQ-09 (EOD's like map); A11 lead XF-09 (section 4.3).
- **Rama:** not needed.

##### AR-02 — An exception in any unguarded step ends the reconciliation cycle: the later checks do not run and none of that cycle's actions is written to `reconciliation_log`, against the docstring's and LD RC11's "skip that check, continue" and RC10's "each non-COSMETIC action is persisted" (ISSUE)
- **Area and flow:** `_reconcile` (ORC L816-1097) under `reconcile_once` (L633-656).
- **Issue category:** failure handling; record keeping (examined: consistency across components).
- **Intended behaviour and source:** ORC docstring RC10 "Each non-COSMETIC action is persisted to reconciliation_log" and RC11 "BrokerTimeoutError during any check: log WARNING, skip that check, continue with the remainder" (ORC L1-62, IS-020); LD RC10 and RC11 (IS-099); M25 RC10 "one row per action" and RC12 "abort current reconciliation cycle, schedule retry on next poll" for adapter errors (IS-078). HISTORICAL. The sources differ: M25 aborts the cycle for adapter errors; the docstring and LD continue after a timeout; none intends that the actions already taken go unrecorded.
- **Actual code path:** ORC L849-856 (position read: only timeout and auth caught); L858, L978-981, L887-918, L934-946, L955, L958-966, L1000-1005, L1019-1021, L1067 (unguarded); L1070-1088 (the log write at the end of the cycle); L633-656 (the catch-all that returns []).
- **Actual behaviour and effective value:** FACT: guarded steps are the GTT read, CHECK9, duplicate exits, CHECK7, CHECK8 and the MTM refresh; an exception elsewhere ends the cycle in `reconcile_once`, which logs ERROR and returns [] (RC-S005, RC-S008). INTERPRETATION: state changes made earlier in the cycle stay (a CLOSED_MANUAL claim, a cancelled leg, a placed G5b order) while their `reconciliation_log` rows are lost; a persistent exception repeats every 15 s and blocks every later check, CHECK9 included when the failing step precedes it. Whether a cycle ended this way is UNKNOWN / NOT ESTABLISHED (RC-U05).
- **Evidence:** RC-S005, RC-S006, RC-S008; A04 RD-04 and CS-03, A11 GT-25 (inherited).
- **Result and classification:** ISSUE (the error policies differ: intent conflict IC-13). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (M25 RC12's "abort current reconciliation cycle" matches the ending of the cycle). Not given.
- **Severity or impact:** not minor: later checks (CHECK9 and G5b among them) do not run in a cycle that fails earlier, and actions go unrecorded.
- **Owner:** A12 (ORC); A04 (the adapter's raw exceptions, RD-04, as recorded).
- **Cross-reference:** RC-P02; RC-U05; A04 RD-04, CS-03; A11 GT-25.
- **Rama:** not needed.

##### AR-03 — ORC's texts disagree with its code: "six reconciliation checks" for a cycle of fifteen steps; the tier "CRITICAL" outside RC6's three tiers; CHECK9's "does not auto-place a new SL order (that is G5b's job ... once soft_kill clears)"; RC12's "counter resets on any successful broker call"; the stale `force_intraday_only` reasoning (ISSUE (minor))
- **Area and flow:** ORC's module docstring (L1-62), CHECK9's docstring (L2780-2790), `_finalise_auth_counter` (L717-736) and the comment at L2287-2290.
- **Issue category:** documentation against code (examined: consistency).
- **Intended behaviour and source:** the texts themselves (IS-020, IS-044, IS-024); M25 RC6 (three tiers, IS-076).
- **Actual code path:** ORC L816-1097 (the cycle, RC-S006); tiers "CRITICAL" at the oversell flatten, the in-flight orphan and the duplicate-exit re-place (RC-S009); CHECK9's `_emergency_market_close` (L3019-3155, RC-S050); G5b checks no kill (RC-S056); the auth counter counts cycles (L717-736, RC-S010); CFG L142 `force_intraday_only: false` (RC-S037).
- **Actual behaviour and effective value:** FACT: each text above describes behaviour other than the code's (RC-S009, RC-S037, RC-S048, RC-S056).
- **Evidence:** RC-S006, RC-S009, RC-S010, RC-S037, RC-S048, RC-S056.
- **Result and classification:** ISSUE (minor). FACT. KNOWN DEFECT not considered (no behaviour fails).
- **Severity or impact:** minor: basis — texts only; no order, exit, close, status, capital or alert changes.
- **Owner:** A12 (ORC).
- **Cross-reference:** RC-P03; AR-15; AR-17.
- **Rama:** not needed.

##### AR-04 — CHECK1 books the close at the last day-wide exit-side fill of the symbol (not a quantity-weighted price and not tied to the trade), else the LTP when CHECK1 runs, else the entry price, and releases capital with that P&L (ISSUE)
- **Area and flow:** `_resolve_exit_price` (ORC L1610-1669) and its use by CHECK1 (L1301, L1365-1405) and CHECK4 (L2430-2484).
- **Issue category:** capital and P&L (examined: data flow, consistency with the operator's P&L checks).
- **Intended behaviour and source:** the daily runbook: P&L must match the broker "within Rs 5" (IS-130); CFG `eod_reconcile.pnl_tolerance` 100 (IS-057); the closure contract ranks the broker's naming of "the order that filled" first (IS-114: identity for classification, the same broker read). M25 CHECK1 names no price rule (IS-076). HISTORICAL.
- **Actual code path:** ORC L1625-1647 (matching rows: the symbol's exit-side trades of the day, any time; the last row's `average_price`); L1656-1667 (LTP); L1669 (entry price); L1365 (`release_used(..., exit_price, ...)`); SS L1824-1870 (financials).
- **Actual behaviour and effective value:** FACT: the exit price is one fill's average, possibly another trade's or a fill before this trade's entry; the LTP is read at detection time, up to a cycle or more after the close; the entry-price fallback books zero gross P&L; `exit_source` is "entry_proxy" only when the price equals the entry price (RC-S016). The same price drives the fund manager's P&L and the trade's financials (RC-S018).
- **Evidence:** RC-S016, RC-S018, RC-S038; A04 CG-15 (inherited, UNKNOWN: charges are estimates).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (c) not established (a multi-fill or multi-trade day in one symbol, or a failed trades read, is needed and its occurrence is not established). Not given.
- **Severity or impact:** not minor: the booked P&L and the capital it releases can differ from the broker's for that trade.
- **Owner:** A12 (ORC); A09 (the release formula, unchanged).
- **Cross-reference:** RC-P04; AR-12 (CHECK4 uses the same price); EJ records on the P&L reconciliation (section 8).
- **Rama:** not needed.

##### AR-05 — CHECK1 never writes `exit_mechanism` (it stays NULL, not UNKNOWN) and leaves `exit_reason` 'MANUAL' whatever the verdict, so an own SL, TGT or EOD close reads "MAN" in the daily summary (ISSUE (minor))
- **Area and flow:** CHECK1's claim and classification write (ORC L1230-1258, L1339-1343; SS L1772-1822).
- **Issue category:** record keeping (examined: consistency with the vocabulary).
- **Intended behaviour and source:** the contract: two axes, `closure_source` and `exit_mechanism`, "do not merge them"; `UNKNOWN` (not determinable — "never guessed") (IS-112, IS-113); the contract's purpose: to retire "the 4-way collision (daily-EOD / operator-manual / RMS / kill-flatten)" (IS-110). HISTORICAL.
- **Actual code path:** SS L1794-1822 (`exit_reason='MANUAL'`); ORC L1339-1343 (`set_trade_closure_axes(trade_id, closure_source)`, no mechanism); EOD's summary (EM-S063).
- **Actual behaviour and effective value:** FACT: `exit_mechanism` is not written by CHECK1 (NULL for a new value) and `exit_reason` stays 'MANUAL' (RC-S017, RC-S020).
- **Evidence:** RC-S017, RC-S020; EM-S063.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT not considered.
- **Severity or impact:** minor: basis — the columns are read by the dashboard and the backfill only (RC-S072); no order, exit, close, status, capital or alert changes.
- **Owner:** A12 (ORC, CS).
- **Cross-reference:** RC-P05; EQ-17; AR-08.
- **Rama:** not needed.

##### AR-06 — CHECK1's financials, `PositionClosed` event and alert are sent only when the capital release succeeds: a failed release, an unknown product or a missing price or quantity leaves the trade CLOSED_MANUAL with no alert; a claim error is returned as a COSMETIC success, against the contract's "a genuine external close still fires, on the first occurrence" and M25's CHECK1 actions (ISSUE)
- **Area and flow:** CHECK1 (ORC L1230-1258, L1345-1486).
- **Issue category:** failure handling; alerting (examined: weakness, consistency).
- **Intended behaviour and source:** the contract's first principle: "Every unknown resolves towards the alert"; the acceptance test "a genuine external close still fires, on the first occurrence, with every evidence source degraded" (IS-111); M25 CHECK 1: mark CLOSED_MANUAL, release used capital, log WARNING, send an INFO alert (IS-076); A03 P-28 (EOD11, the reservation lookup; inherited). HISTORICAL.
- **Actual code path:** ORC L1365-1385 (`release_used` in `try`; financials, event and alert only in `else`); L1470-1474 (unknown product: WARNING, nothing else); L1345 (a known intent with price or quantity 0: nothing, no warning); L1233-1258 (a claim exception handled like "already closed", COSMETIC, `success=True`, not logged to `reconciliation_log`).
- **Actual behaviour and effective value:** FACT: in these branches no alert reaches the operator for the close, external or own; only the cycle's summary log line is written (CRITICAL for an external verdict, L1479-1486) (RC-S013, RC-S018, RC-S019). INTERPRETATION: an external close whose release fails is not alerted at all; the next cycle finds no open trade, so it is never alerted.
- **Evidence:** RC-S013, RC-S018, RC-S019; A03 P-11, P-28 and A09 FL-09, FL-16 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) and (b) hold for the branches; (c) not established (a failing release, an unknown product or a missing price under the committed set-up is not established). Not given.
- **Severity or impact:** not minor: an external close can pass without any alert and without its financials.
- **Owner:** A12 (ORC); A09 (the release, as recorded).
- **Cross-reference:** RC-P06, RC-P22; AR-07.
- **Rama:** not needed.

##### AR-07 — The system's own exits that write no `orders` row for the trade (MIS exits, EOD residual exits, the reconciler's oversell and kill flattens) are classified EXTERNAL_UNATTRIBUTED and alerted CRITICAL "RMS/MANUAL CLOSE", while the vocabulary was built to tell own closes from external ones (ISSUE)
- **Area and flow:** CHECK1's classification and alert (ORC L1307-1343, L1436-1469; CC L92-162) for closes made by row-less exits.
- **Issue category:** intended against actual (the vocabulary's purpose); alerting (examined: consistency across components).
- **Intended behaviour and source:** the contract's table: `OWN_EOD` "our EOD square-off leg filled", written by `eod_squareoff`; `OWN_KILL` "kill-switch flatten / orphan sweep" (IS-112); its purpose (IS-110). The first principle requires positive evidence before an own verdict (IS-111), which a row-less exit cannot give. HISTORICAL.
- **Actual code path:** CC L33, L92-162 (only SL, TGT and EOD rows of the trade can be named); MIS exits write no row (EM-S029); EOD residual exits write none (EM-S061); ORC L1949-1952, L2332-2340 (flattens write none).
- **Actual behaviour and effective value:** INTERPRETATION: each such close is classified EXTERNAL and alerted CRITICAL when the release succeeds (RC-S023). How often this happened is UNKNOWN / NOT ESTABLISHED (RC-U01).
- **Evidence:** RC-S022, RC-S023; EM-S029, EM-S061; AM-05; RC-S025 (HISTORICAL: the classifier's own measurement of 26-Jul-2026, own closes recorded as CLOSED_MANUAL).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails (the first principle intends a CRITICAL where no own row exists). Not given.
- **Severity or impact:** not minor: own exits raise CRITICAL "RMS/MANUAL CLOSE" alerts.
- **Owner:** A12 (MIS, EOD, ORC).
- **Cross-reference:** RC-P07; RC-U01; AM-05 (MIS writes no rows); EQ-17; AR-08.
- **Rama:** not needed.

##### AR-08 — The closure vocabulary's "written by" column does not match the code: no production path produces `OWN_KILL`; `eod_squareoff` and `kill_switch` write no `closure_source`; the backfill re-types the OWN values against the "only two places" rule; `OWN_EOD` covers EOD's, the reconciler's and A11's 'EOD' rows alike (ISSUE (minor))
- **Area and flow:** CS, CC, `OrderManager.close_trade` (interface), the backfill script (BF) and the contract.
- **Issue category:** documentation against code; consistency across components.
- **Intended behaviour and source:** the contract: "This document and core/closure_source.py are the ONLY two places these values may appear" (IS-110); the "written by" column (IS-112); the pin test's scan (`tests/unit/test_closure_source_contract.py` L152-174, IS-170). HISTORICAL.
- **Actual code path:** no write of `closure_source` in `capital/kill_switch.py` or EOD (repository search); `orders/order_manager.py` L99-109, L620-628 (maps SL_HIT, TGT_HIT, EOD_SQUAREOFF; OWN_KILL only when a caller passes it; OP L2370-2378 passes none); BF L92 (`{"SL": "OWN_SL", "TGT": "OWN_TGT", "EOD": "OWN_EOD"}`); CC L31-33 (any 'EOD' row names OWN_EOD).
- **Actual behaviour and effective value:** FACT: CHECK1 (through the classifier) and `close_trade` are the runtime writers; OWN_KILL is never produced; BF L92 holds a third copy of the literals; by static reading the pin test's scan, which excludes only test and build folders, would list BF L92 (the test was not run). OWN_EOD names EOD's exits, the reconciler's emergency close and A11's emergency exit without distinction (RC-S071).
- **Evidence:** RC-S021, RC-S024, RC-S071, RC-S072; SN-S070; A11 GT-17 (inherited).
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL; INTERPRETATION (the test's result). KNOWN DEFECT not considered.
- **Severity or impact:** minor: basis — the column is read by the dashboard and the backfill only (RC-S072).
- **Owner:** A12 (CS, CC, BF); A13 (a kill-switch producer, if any is intended); A11 (`close_trade`'s caller).
- **Cross-reference:** RC-P25 (the OWN_EOD part); AR-05; AR-07; EJ records on the backfill (section 8).
- **Rama:** not needed.

##### AR-09 — A `None`, non-dictionary or `net`-less positions response becomes "no positions", and CHECK1 then claims every open non-delivery trade, cancels its legs at the broker and releases its capital, with no bound on how many trades one cycle may close (ISSUE (latent))
- **Area and flow:** the position read (ORC L849-856) and CHECK1 over the empty snapshot (L877-889); the adapter's coercion (ZA L1277; A04's).
- **Issue category:** failure handling (examined: weakness, data flow).
- **Intended behaviour and source:** M25's edge cases: "Empty broker response -> all local trades = MANUAL_CLOSE (be careful: this COULD be a broker API bug. Consider adding a 'too many manual closes' threshold that triggers CRITICAL instead of auto-closing everything)" (M25 L332-337, IS-079); A04 RD-05's sources ("never treat no-data as no-positions", "a failure is never flat"; inherited). HISTORICAL.
- **Actual code path:** ZA L1277 (`net = raw.get("net", []) if isinstance(raw, dict) else []`); ORC L877-889 (every local trade absent from the map goes to CHECK1); no count or threshold in ORC (repository search).
- **Actual behaviour and effective value:** FACT: with an empty list every non-delivery OPEN or PARTIAL trade is claimed CLOSED_MANUAL, its SL and TGT are cancelled at the broker and its capital released, in one cycle (RC-S011 to RC-S018). INTERPRETATION: live positions would be left without protective legs and untracked. Whether such a response arose is UNKNOWN / NOT ESTABLISHED (A04 P03-S276).
- **Evidence:** RC-S006, RC-S011, RC-S013, RC-S014; A04 RD-05 (inherited).
- **Result and classification:** ISSUE (latent: the case needs an unexpected response, not established under the documented set-up). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) fails as in A04 RD-05. Not given.
- **Severity or impact:** latent: basis — needs an unexpected broker response; the effect, if it occurred, removes every protective leg.
- **Owner:** A12 (the consumer decision in ORC); A04 (the coercion, RD-05).
- **Cross-reference:** A04 RD-05; OIR A04-20 (inherited); EQ records on EOD's like read (EM-S049, EM-S060).
- **Rama:** not needed.

##### AR-10 — CHECK2's policy for a broker position with no local trade differs in every source: M25 "CRITICAL ... soft_kill ... Do NOT attempt auto-adoption"; LD RC5 "publish CapitalDriftDetected"; the code (FIX-182, "Per Rama's decision") logs once at INFO and leaves it; the 22-Jul note calls that policy "inverted on a system-only account"; MIS squares the same positions (ISSUE; OPEN FOR RAMA)
- **Area and flow:** `_check2_orphan_adoption` (ORC L1796-1885) and its human-order set; the MIS square-off's selection (EM-S018).
- **Issue category:** intended against actual (conflicting sources); consistency across components.
- **Intended behaviour and source:** M25 CHECK 2: "UNRECOVERABLE (halt). Log CRITICAL. Send CRITICAL alert ... Trigger soft_kill (unknown position = uncontrolled risk). Do NOT attempt auto-adoption" (IS-076); LD RC5 (b) ORPHAN_ADOPTION: publish `CapitalDriftDetected` (IS-097); ORC L1800-1809: "Per Rama's decision the system manages only system trades: we do NOT adopt, protect, or flatten it" (IS-022; undated attribution, RC-S032); the 22-Jul orphan-adoption note: the broker account is system-only, so "an untracked position is a system tracking-loss" and the human-order policy "is inverted" (IS-121; HISTORICAL attribution, the account identifier not reproduced); the MIS IDEA record: "Any repair has to choose a policy deliberately" (IS-116). All HISTORICAL; no project record of Rama's intent (the intent-sources file, section 4).
- **Actual code path:** ORC L1796-1885 (no adoption, no soft kill, no `CapitalDriftDetected`; INFO once a day; a WARNING naked alert once; RECOVERABLE); `_detect_system_oversell` and `_flatten_system_oversell` for the system's own oversell (L1892-1984); MIS selects every broker MIS position, with no ownership filter (EM-S018).
- **Actual behaviour and effective value:** FACT: an untracked position is recorded and left (RC-S031); CHECK2 skips symbols with an EXITING trade (RC-S030).
- **Evidence:** RC-S030 to RC-S032; EM-S018; A11 LC-03 (inherited).
- **Result and classification:** ISSUE (intent conflict IC-07). FACT; HISTORICAL. KNOWN DEFECT not considered (the intent is in conflict). OPEN FOR RAMA.
- **Severity or impact:** not minor: an untracked position gets no protection, kill or adoption from the reconciler, while MIS flattens it at the cutoff.
- **Owner:** A12 (ORC, MIS).
- **Cross-reference:** RC-P09; AM-03 (MIS squares human positions); IC-02 and IC-07 (section 3); question Q-01.
- **Rama:** question Q-01 (one question covers MIS and CHECK2: what the system should do with a position it did not open).

##### AR-11 — The oversell flatten places a MARKET cover for the whole broker quantity with intent INTRADAY, without checking the position's product and without an `orders` row (ISSUE (latent))
- **Area and flow:** `_detect_system_oversell` and `_flatten_system_oversell` (ORC L1892-1984).
- **Issue category:** order placement; record keeping (examined: weakness).
- **Intended behaviour and source:** `_flatten_broker_position`'s docstring: callers must exclude CNC and CO, and an MIS order does not net against a CO position (ORC L2263-2290, IS-024); the 03-Sep design: exits through one constructor and with persistence (IS-118). HISTORICAL.
- **Actual code path:** ORC L1944-1952 (side by sign, abs quantity, MARKET, INTRADAY, tag "rc_oversell_flat"); no product test; no `insert_order`.
- **Actual behaviour and effective value:** FACT: RC-S033. INTERPRETATION: a residual in a non-MIS product would be covered with an MIS order that does not net against it; the cover is untracked.
- **Evidence:** RC-S031, RC-S033.
- **Result and classification:** ISSUE (latent: needs an oversell residual in a non-MIS product). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established. Not given.
- **Severity or impact:** latent: basis — needs a non-MIS oversell residual; the missing protection is AR-16's.
- **Owner:** A12 (ORC).
- **Cross-reference:** RC-P10; AR-16; AR-31; A04 PR-08 (inherited).
- **Rama:** not needed.

##### AR-12 — CHECK4 cancels both protective legs at every partial close and only the SL comes back (through G5b), so the partly closed trade loses its target; each slice is charged a full round trip; the slice's P&L reaches the fund manager but not the `trades` row; M25 asked only to update the quantity and adjust capital (ISSUE)
- **Area and flow:** `_check4_partial_close` (ORC L2351-2541) and G5b in the same or a later cycle.
- **Issue category:** intended against actual; capital and P&L; protection (examined: data flow, consistency across components).
- **Intended behaviour and source:** M25 CHECK 4: "Update local qty to broker qty. Adjust fund_manager used capital for the delta. Log WARNING. Send WARN telegram alert" (IS-076); LD RC5 (d): update `qty_filled` (IS-097); ORC's comment: G5b re-places the SL next cycle (L2503-2505, IS-025); its E4 comment: "real round-trip costs for the CLOSED SLICE only" (L2457-2467, IS-026). HISTORICAL. No source states that the target is to be dropped.
- **Actual code path:** ORC L2412-2418 (compare-and-set); L2430-2484 (price, costs, `release_used`); L2503-2506 (cancel SL and TGT always); L2511-2525 (WARNING alert each detection); G5b places SL only (RC-S057).
- **Actual behaviour and effective value:** FACT: RC-S038, RC-S039. INTERPRETATION: after a partial close the trade has at most an SL, and neither leg until G5b re-places it (in the same cycle when no skip applies) (RC-S040, A11 lead LC-11 second part); A04 CG-08 (inherited) records the entry leg charged again on each slice; A09 LR-06 (inherited) records that the replay cannot see partial closes. Whether a trade went without an SL for a cycle or more is UNKNOWN / NOT ESTABLISHED (RC-U08).
- **Evidence:** RC-S038 to RC-S041, RC-S057; A04 CG-08, A09 LR-06 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails for the cancel (ORC's comment intends the SL's re-placement); not given.
- **Severity or impact:** not minor: the remaining quantity has no target and its charges are over-stated.
- **Owner:** A12 (ORC); A11 (the target side, handoff); A04 (CG-08, as recorded).
- **Cross-reference:** RC-P11; RC-U08; lead 3 (section 4.3); A04 CG-08; A09 LR-06.
- **Rama:** not needed.

##### AR-13 — CHECK5 neither soft-kills nor alerts, publishes share quantities in a capital event documented as "Broker capital deviates", and writes a `reconciliation_log` row every cycle while the difference lasts (ISSUE)
- **Area and flow:** `_check5_position_grew` (ORC L2545-2593).
- **Issue category:** intended against actual (conflicting sources); alerting; record keeping.
- **Intended behaviour and source:** M25 CHECK 5: "UNRECOVERABLE (halt). Log CRITICAL. Soft_kill. CRITICAL alert. Unknown growth = uncontrolled risk" (IS-076); LD RC5 (e): publish `CapitalDriftDetected` (IS-097); EV L165-169: "Broker capital deviates"; M25 RC15: "No cumulative side effects" (IS-079). HISTORICAL. M25 and LD differ.
- **Actual code path:** ORC L2545-2593 (ERROR log and the event under a backoff; POSITION_GREW UNRECOVERABLE each cycle); DH L147-160 (source order_reconciler is non-escalating; A09's).
- **Actual behaviour and effective value:** FACT: RC-S042, RC-S043. With LD RC5 (e) the event matches; with M25 no soft kill and no alert are made.
- **Evidence:** RC-S042, RC-S043; A01 M-11 (R) and M-12 (A) (inherited).
- **Result and classification:** ISSUE (with a MATCH part against LD RC5 (e); intent conflict IC-11). FACT; HISTORICAL. KNOWN DEFECT not considered (the sources conflict).
- **Severity or impact:** not minor: a position larger than recorded raises no alert or kill.
- **Owner:** A12 (ORC); A09 and A13 (the event's handling).
- **Cross-reference:** RC-P12; A01 M-11, M-12.
- **Rama:** not needed (the sources conflict on the reaction; the AFR proposal records both).

##### AR-14 — CHECK6 marks a PENDING_FILL trade FAILED and releases its reservation after three cycles of the order's absence from the open-order list, without reading the order's status or the position and without a status predicate, recording success even on failure; the recovery prepass's own rule says "never FAILED / release on a blind poll"; M25's CHECK6 is a different check that no code runs (ISSUE)
- **Area and flow:** `_check6_orphan_orders` (ORC L2597-2708) and the later routing of the live position (L2124-2145).
- **Issue category:** intended against actual; failure handling; capital (examined: state, consistency).
- **Intended behaviour and source:** ORC L4203: "DEFER the ENTIRE set (never FAILED / release on a blind poll)" (IS-027); ORC's own comment that the FIX-B mark sends a live position to the human-order path (L2124-2145, IS-023); LD RC5 (f): ORPHAN_ORDER = a PENDING_FILL local order absent from broker open orders (IS-097); M25 CHECK 6: a broker open order with no local order is cancelled, with a soft kill on cancel failure (IS-076). HISTORICAL. M25 and LD define different checks.
- **Actual code path:** ORC L2597-2708 (counter in memory; at 3: `UPDATE trades SET status='FAILED' WHERE trade_id=?`, release, RECOVERABLE `success=True`); no code cancels broker orders unknown locally (repository search of ORC).
- **Actual behaviour and effective value:** FACT: RC-S044, RC-S045. INTERPRETATION: an entry that filled but whose fill was not recorded within about 45 s becomes FAILED with released capital while the position is live; CHECK2 then treats it as human and the sweep cancels its ENTRY row (RC-S035, RC-S067). Whether this occurred is UNKNOWN / NOT ESTABLISHED (RC-U02).
- **Evidence:** RC-S035, RC-S044 to RC-S046; A03 R-02, A04 RD-07, A10 AL-02 (inherited).
- **Result and classification:** ISSUE (M25 and LD define different checks: intent conflict IC-12). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established (an unrecorded fill for three cycles under the committed set-up). Not given.
- **Severity or impact:** not minor: a live position can lose its trade, its reservation and its protection.
- **Owner:** A12 (ORC); A10 (the entry fill path, as recorded); A03 (R-02).
- **Cross-reference:** RC-P13; RC-U02; AR-10; AR-20; AR-23; OIR A03-30, A04-19 (inherited).
- **Rama:** not needed.

##### AR-15 — CHECK9's cascade guard counts only MARKET 'EOD' rows; its emergency-close rows stay PENDING because nothing tracks them, so one accepted-then-rejected close suppresses every later emergency exit for the trade; the T2 block list is in memory; the soft kill repeats on each detection (ISSUE)
- **Area and flow:** `_check9_missing_exits` and `_emergency_market_close` (ORC L2774-3155).
- **Issue category:** failure handling; order tracking (examined: state, consistency across components).
- **Intended behaviour and source:** the FIX-155 comment: "Guard against cascade — skip if emergency exit already pending for this trade" (ORC L2884-2885, IS-046); the T2 classifier's purpose (ORC L2712-2725, IS-028); the 03-Sep incident: CHECK9's broker read was right (IS-117). HISTORICAL.
- **Actual code path:** ORC L2886-2898 (MARKET only); L3078-3105 (`insert_order` gives status 'PENDING', `orders/order_manager.py` L308-325); no `order_monitor.track` in ORC (RC-S074); `_emergency_exit_blocked` in memory (L2899-2910); `soft_kill` each detection (L2918).
- **Actual behaviour and effective value:** FACT: RC-S048, RC-S049, RC-S050, RC-S074. INTERPRETATION: an EOD LIMIT 'EOD' row does not stop a second exit (A11 lead LC-09); a PENDING emergency row blocks later exits even after a rejection; a restart forgets the block list. Whether a needed exit was suppressed is UNKNOWN / NOT ESTABLISHED (RC-U07).
- **Evidence:** RC-S047 to RC-S050, RC-S074; A04 MO-09 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established (an accepted-then-rejected close, or an EOD LIMIT row with a confirmed naked position). Not given.
- **Severity or impact:** not minor: a naked position can be left without a further exit attempt, or get two exits.
- **Owner:** A12 (ORC); A11 (its emergency-exit row, lead LC-09); A13 (the soft kill).
- **Cross-reference:** RC-P14, RC-P25; RC-U07; lead 4 (section 4.3); AR-16.
- **Rama:** not needed.

##### AR-16 — The reconciler's MARKET orders (CHECK9's emergency close, G5b's breached-stop exit, the oversell flatten and the kill flatten without an LTP) carry no `market_protection`, which the broker's rule from 1-Apr-2026, the 03-Sep incident record and the 03-Sep design say is rejected (ISSUE)
- **Area and flow:** ORC L1949-1952, L2332-2340, L3078-3105, L3327-3350.
- **Issue category:** intended against actual (an external rule; the legacy's own design); failure handling.
- **Intended behaviour and source:** FACT (web, 21-Dec-2026): market orders need a non-zero market protection from 1 April 2026, "otherwise they will be rejected" (IS-151); the 03-Sep incident record names CHECK9's emergency exit without `market_protection` as a defect site (IS-117); the 03-Sep design: "The no-LTP fallback must NOT be raw MARKET" (IS-118); ORC's T2 classifier lists the rejection text as TERMINAL (IS-028). HISTORICAL apart from the web fact.
- **Actual code path:** the four `place_order` calls above, none passing `market_protection`; ZA L639-654 omits the field when None (A04's).
- **Actual behaviour and effective value:** FACT: RC-S033, RC-S036, RC-S050, RC-S055. INTERPRETATION: under the published rule each is rejected; CHECK9 then blocks the trade after one CRITICAL (AR-15), and G5b retries each cycle with an ERROR log only (AR-17).
- **Evidence:** RC-S033, RC-S036, RC-S050, RC-S051, RC-S055; SN-S090 to SN-S093.
- **Result and classification:** ISSUE. FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) holds; (c) not established (the broker's answer is established only from a published page and HISTORICAL records; the A09 reading). Not given.
- **Severity or impact:** not minor: the last-resort exits of a naked position are orders the broker rejects.
- **Owner:** A12 (ORC); A04 (the adapter field).
- **Cross-reference:** RC-P15; EQ-08 (EOD's MARKET orders); question Q-03.
- **Rama:** question Q-03 (extended to the reconciler's last-resort exits).

##### AR-17 — G5b re-protects at `sl_initial` although the foundation decision says "the last DB-known SL level" and a trailed stop is stored; a REJECTED SL row blocks recovery on every cycle; a failed open-order read counts as "no live SL"; a failed placement is an ERROR log only, against M25's "CRITICAL alert + soft_kill" (ISSUE)
- **Area and flow:** the G5b loop and `_g5b_crash_recovery_sl` (ORC L1000-1005, L3159-3466).
- **Issue category:** intended against actual (conflicting sources); protection; alerting.
- **Intended behaviour and source:** LD G5b: "Place fresh SL at last DB-known SL level, BUT only if current LTP is on the favorable side" (L102-104, IS-091); M25 RC7: "Get last DB-known SL price"; "On placement failure: CRITICAL alert + soft_kill" (IS-077); LD RC7: `sl_initial`, "SL-M" (L2265-2276, IS-098); the FIX-190 comment: "One SL authority per trade" (ORC L3194-3198, IS-047). HISTORICAL. LD G5b and LD RC7 differ on the level (IC-08).
- **Actual code path:** ORC L3186 (`sl_price = trade["sl_initial"]`); `smart_tgt_state.current_sl` holds the trailed stop (SS L2240-2300; A11's); L3199-3214 (a REJECTED row counts as existing); L3425-3466 (a failed read logged at DEBUG, no live SL); L3350-3404 (failures RECOVERABLE, `success=False`, `log.error`, no alert, no kill).
- **Actual behaviour and effective value:** FACT: RC-S053 to RC-S055. INTERPRETATION: after a trail or a breakeven move the recovery stop is looser than the last stop; a trade whose only SL was rejected gets no recovery stop (RC-S054); a failed read can lead to a second SL; a failing G5b repeats each cycle without an alert, and CHECK9 does not cover a trade with no active SL row (RC-S047). Whether a delivery trade without an ACTIVE GTT reached G5b is UNKNOWN / NOT ESTABLISHED (RC-U03; lead 5 (b)).
- **Evidence:** RC-S047, RC-S052 to RC-S057, RC-S065; A09 PD-04, A02 K-07 (inherited).
- **Result and classification:** ISSUE (intent conflict IC-08 on the level). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (d) fails for the level (LD RC7 intends `sl_initial`); for the REJECTED block (c) not established. Not given.
- **Severity or impact:** not minor: a naked trade can stay without a recovery stop and without an alert.
- **Owner:** A12 (ORC); A11 (the trailed stop and the SL rows).
- **Cross-reference:** RC-P16, RC-P23; RC-U03; lead 5 (section 4.3); AR-16; question Q-04.
- **Rama:** question Q-04 (which level a recovery stop should use).

##### AR-18 — G5b and CHECK9 act during the square-off windows: once EOD marks the legs CANCELLED, G5b can place a recovery SL, or a MARKET exit, on a position the square-off is closing; with an active local SL row and the broker leg gone, CHECK9 can place an emergency exit and soft-kill; nothing in either gates on the kill, the time or a pending square-off exit (ISSUE)
- **Area and flow:** the reconciler cycle between a square-off's leg cancel and its exit fill (ORC L1000-1005, L2774-3155, L3159-3404; EOD L947-1025; MIS's leg cancels, EM-S029).
- **Issue category:** consistency across components; order placement (examined: concurrency).
- **Intended behaviour and source:** M22 EOD5 and LD EOD4: the soft kill blocks new entries during EOD (IS-071, IS-094); the FIX-155 comment's purpose (no cascade, IS-046); the 03-Sep design: cancel verified before the position is left unprotected (IS-118). HISTORICAL. No source covers the reconciler during a square-off.
- **Actual code path:** G5b checks no kill, time or 'EOD' row (RC-S056); EOD PASS 1 marks the legs CANCELLED (EM-S046); EOD's LIMIT has trigger 0, so it is not a live SL (ORC L3438-3440).
- **Actual behaviour and effective value:** INTERPRETATION: RC-S070; a G5b SL placed then can fill against a position the EOD exit also closes. Whether either occurred is UNKNOWN / NOT ESTABLISHED (RC-U04).
- **Evidence:** RC-S047, RC-S048, RC-S053, RC-S056, RC-S069, RC-S070; EM-S029, EM-S046.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established. Not given.
- **Severity or impact:** not minor where it occurs: an extra order on a closing position, or a soft kill during the square-off.
- **Owner:** A12 (ORC, EOD, MIS).
- **Cross-reference:** RC-P20; RC-U04; EQ-20; AM-07.
- **Rama:** not needed.

##### AR-19 — The reconciler's cancels pass no variety and its leg selection does not exclude EXPIRED, so a CO leg's cancel would fail and be read as ambiguous (ISSUE (latent))
- **Area and flow:** `_cancel_orphaned_orders_for_trade` (ORC L1671-1763) and `_dedupe_exit_leg` (L3472-3617).
- **Issue category:** order placement (examined: consistency across components).
- **Intended behaviour and source:** `_flatten_broker_position`'s docstring on CO (IS-024); EOD's CO handling (`cancel_co_bracket`, EM-S053); `_mark_order_cancelled_local` itself protects EXPIRED (ORC L1765-1784). HISTORICAL.
- **Actual code path:** ORC L1694-1699 (the selection excludes CANCELLED, COMPLETE, REJECTED and FAILED, not EXPIRED); L1715 (`cancel_order(broker_id)` with no variety); L3541 (the de-dup cancel, no variety; SL de-dup skipped for CO).
- **Actual behaviour and effective value:** FACT: RC-S014, RC-S058. INTERPRETATION: a CO trade's leg cancel goes without its variety and an EXPIRED row is sent to the broker; CO was not used (RC-S037, HISTORICAL).
- **Evidence:** RC-S014, RC-S037, RC-S058; A04 MO-13, PR-14 (inherited).
- **Result and classification:** ISSUE (latent: CO trades are needed). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails (CO not established in use). Not given.
- **Severity or impact:** latent: basis — CO trades.
- **Owner:** A12 (ORC); A04 (the cancel interface).
- **Cross-reference:** RC-P21; A04 MO-13, PR-14.
- **Rama:** not needed.

##### AR-20 — The stale-order sweep marks every non-terminal order of a terminal trade CANCELLED, REJECTED rows included, without asking the broker, so an order still live at the broker is recorded as cancelled (ISSUE)
- **Area and flow:** `sweep_stale_orders` (ORC L472-536), at boot and inside the EOD fire.
- **Issue category:** state; record keeping (examined: consistency across components).
- **Intended behaviour and source:** the sweep's docstring: it "backstops any orphan order row that a broker-side cancel finalized without updating the local DB" (ORC L472-484, IS-045); A03 P-06, R-03 and R-09 (inherited: the status sets). HISTORICAL. The docstring's case is an order already cancelled at the broker.
- **Actual code path:** ORC L486-536 (status not COMPLETE, CANCELLED, FAILED, EXPIRED; trade terminal; one UPDATE; no broker call).
- **Actual behaviour and effective value:** FACT: RC-S067. INTERPRETATION: a leg whose broker cancel raised (RC-S014) or an ENTRY of a trade CHECK6 failed (AR-14) is marked CANCELLED while it may be live (RC-S068); a REJECTED row becomes CANCELLED.
- **Evidence:** RC-S014, RC-S067, RC-S068; A03 P-06, R-03, R-09 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established. Not given.
- **Severity or impact:** not minor: a live order can disappear from the local record.
- **Owner:** A12 (ORC); A03 (the status sets, as recorded).
- **Cross-reference:** RC-P19; AR-14; OIR A03-31, A03-34 (inherited).
- **Rama:** not needed.

##### AR-21 — CHECK8 only logs CO_SL_DRIFT_DETECTED and relies on "alert_watcher relays to Telegram", but the alert watcher reads sentinel files written through `alerts/critical.py` and sends e-mail; nothing turns that log line into an alert (ISSUE (latent))
- **Area and flow:** CHECK8 (ORC L4081-4158); the alert watcher (`scripts/alert_watcher.py`, outside A12).
- **Issue category:** alerting (examined: consistency across components).
- **Intended behaviour and source:** CHECK8's docstring: "Log CRITICAL with grep tag CO_SL_DRIFT_DETECTED (alert_watcher relays to Telegram)" (ORC L4087-4091, IS-030); the alert watcher's docstring: it "Finds .flag sentinel files written by alerts/critical.py, sends each via SMTP email" (L4-8, IS-049). HISTORICAL.
- **Actual code path:** ORC L4139-4156 (log and a RECOVERABLE action; no notifier call); `core/logger.py` (file and stdout handlers only); `write_critical_sentinel` is called by the notifier and other modules, not by ORC (repository search).
- **Actual behaviour and effective value:** FACT: the drift is logged and recorded, not alerted (RC-S062). CO was not used (RC-S037, HISTORICAL).
- **Evidence:** RC-S037, RC-S062; A11 LC-08 (inherited).
- **Result and classification:** ISSUE (latent: CO trades are needed). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails (CO not established in use). Not given.
- **Severity or impact:** latent: basis — CO trades.
- **Owner:** A12 (ORC); the alert watcher's owner for its scope (boundary).
- **Cross-reference:** RC-P23; A11 LC-08.
- **Rama:** not needed.

##### AR-22 — CHECK1 can close a carried delivery trade whose holding is live: the only exclusion is an ACTIVE `gtt_state` row, and a failed GTT read gives an empty exclusion set for the cycle, although the code's own comment says CHECK1 "would wrongly mark it CLOSED_MANUAL" (ISSUE)
- **Area and flow:** the delivery exclusion and CHECK1 (ORC L860-889).
- **Issue category:** failure handling; state (examined: weakness).
- **Intended behaviour and source:** ORC L860-864 (IS-021); the contract §6: the vocabulary is "dependent" on FIX-183's adoption prepass for carried CNC (IS-115); A04 RD-05's citation of the GTT monitor's rule "never treat no-data as no-positions" (inherited). HISTORICAL.
- **Actual code path:** ORC L833 (the FIX-183 prepass, fail-safe); L865-868 (`except Exception: _delivery_rows = []`); L882-889.
- **Actual behaviour and effective value:** FACT: RC-S073. INTERPRETATION: such a trade is claimed CLOSED_MANUAL, its legs cancelled and its capital released while the holding is live. Whether this occurred is UNKNOWN / NOT ESTABLISHED (RC-U06).
- **Evidence:** RC-S065, RC-S073.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established (a failed store read, or a carried trade without an ACTIVE GTT). Not given.
- **Severity or impact:** not minor: a live holding can lose its trade and its protection.
- **Owner:** A12 (ORC); A11 (the GTT state, boundary).
- **Cross-reference:** RC-P24; RC-U06; lead 5 (section 4.3).
- **Rama:** not needed.

##### AR-23 — The in-flight entry recovery in ORC never runs at the committed wiring, because `order_placer` is not passed; its docstring says it replaces the old blind-FAILED path, but CHECK6's blind FAILED remains the live path (ISSUE)
- **Area and flow:** `_recover_in_flight_entries` (ORC L4169-4621) and its gate (L844-845); MAIN L3123-3138.
- **Issue category:** wiring; consistency across components.
- **Intended behaviour and source:** the prepass comment: "Replaces the old post-G5b _check_unknown_in_flight (timeout-only, blind FAILED)" (ORC L835-843; IS-027 family); A10 STUDY 6.2 and D-48 B2 (inherited, IS-164). HISTORICAL.
- **Actual code path:** MAIN L3123-3138 (no `order_placer`); ORC L844-845.
- **Actual behaviour and effective value:** FACT: RC-S001, RC-S064. INTERPRETATION: the A12 consequences are AR-14 (CHECK6 remains the only route) and lead 5 (a) (the recovery's `needs_tgt_retry` flag is not reached).
- **Evidence:** RC-S001, RC-S046, RC-S064, RC-S065; A10 AS-07, A06 EV-04, A09 FL-06, A03 P-08 (inherited).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (b) fails: the recovery is not wired at the committed set-up (MAIN L3123-3138; the A09 reading of (b) for unwired mechanisms); the recovery's semantics are A10's, which A10 records. Not given.
- **Severity or impact:** not minor: timed-out and orphaned entries have no correlating recovery.
- **Owner:** A01 (the wiring); A10 (the semantics); A12 (the code in ORC).
- **Cross-reference:** RC-P18; AR-14; lead 5 (section 4.3); OIR A03-35 (inherited).
- **Rama:** not needed.

##### AR-24 — Runtime occurrence of the reconciler's cases (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** all of part AR.
- **Issue category:** evidence gap.
- **Intended behaviour and source:** Document 06, section 4.2 (runtime behaviour without surviving evidence is UNKNOWN / NOT ESTABLISHED).
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: RC-U01 to RC-U08 (the clone holds no production logs or databases for these cases; INV, SN-S085).
- **Evidence:** RC-U01 to RC-U08.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** not established.
- **Owner:** A12.
- **Cross-reference:** HO-U01; AR-02, AR-07, AR-12, AR-14, AR-15, AR-17, AR-18, AR-22; lead 7 (section 4.3).
- **Rama:** not needed.

### 7.4 MATCH records

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; owner; cross-reference |
|---|---|---|---|---|---|
| AR-30 | Stuck EXITING | SYSTEM_MAP's design: flat → CHECK1 finalise; held → revert; fresh left alone (IS-124); CFG L474 comment (IS-056) | ORC L1500-1608: 30-minute cut-off; quantity 0 → CHECK1; held → `revert_exiting_to_open` with a WARNING | RC-S026 to RC-S029 | MATCH (the symbol key is AR-01). Owner A12; A11 XF-09, lead 1 |
| AR-31 | The kill-path flatten's product rules | `_flatten_broker_position`'s docstring: callers exclude CNC and CO (IS-024) | ORC L2008-2241: CNC spared, CO refused, unknown product reported then flattened, MIS flattened | RC-S034, RC-S036 | MATCH (protection is AR-16). Owner A12; A13 |
| AR-32 | The non-reentrant cycle | M25 RC3 Lock; LD RC13 (IS-080, IS-099) | ORC L633-656: `acquire(blocking=False)`; a running cycle returns [] | RC-S005 | MATCH. Owner A12 |
| AR-33 | The poll interval | LD P14; M25 RC17 (IS-093, IS-079) | CFG L469 15 s; ORC L660-667 | RC-S002, RC-S004 | MATCH. Owner A12 |
| AR-34 | The startup reconciliation | M25 RC13; LD RC14 (IS-099) | MAIN L3880 `reconcile_once()` at boot; `start` runs another before the thread | RC-S003 | MATCH (the boot order is A01 C13's, inherited). Owner A12; A01 |
| AR-35 | The auth-error counter | M25 RC12; LD RC12 (IS-078, IS-099) | ORC L717-736: three consecutive cycles → `soft_kill` | RC-S010 | MATCH (the text "resets on any successful broker call" is AR-03). Owner A12; A13 |
| AR-36 | The CHECK1 claim and idempotency | M25 CHECK 1 and RC15 (IS-076, IS-079) | SS L1794-1822: guarded UPDATE; a second cycle finds no open trade | RC-S013 | MATCH (the claim error is AR-06). Owner A12 |
| AR-37 | G5b places an SL only; persisted after placement | LD RC7, RC18 (IS-098, IS-099) | ORC L3327-3350: `insert_order` leg 'SL' after a successful placement; no TGT | RC-S055, RC-S057 | MATCH (the stop level and the order type are AR-17). Owner A12; A11 |
| AR-38 | The classifier's ladder, contradiction and multiple-leg rules | The contract §4 and §5 (IS-114) | CC L92-162 | RC-S022 | MATCH. Owner A12 |
| AR-39 | The deferral default and the absent RMS and operator values | The contract §2 and §4 row 4 (IS-112, IS-114) | CFG `check1_mid_fill_defer_sec` 0.0; CS L58-64 | RC-S012, RC-S021 | MATCH. Owner A12 |
| AR-40 | CHECK9's naked confirmation from the broker | The 03-Sep incident record: CHECK9's broker read was right (IS-117); the 03-Sep design RC-2 (IS-118) | ORC L2963-3017: SL history or a fresh position read; both failing counts as naked | RC-S047 | MATCH (the guard and the PENDING row are AR-15). Owner A12 |
| AR-41 | CHECK7 publishes per drifting reservation | CHECK7's docstring: one `CapitalDriftDetected` per drifting reservation, source "fund_manager_self_check" (ORC L3994-4004, IS-048) | ORC L3994-4080 | RC-S061 | MATCH (the escalation ladder is A09's and A13's). Owner A12; A09 |
| AR-42 | G3 runs live only and skips unreliable zero margins | ORC docstring RC8 (IS-020) | ORC L3693-3993: skip when the adapter reports no broker-equivalent margins, on timeout, and on 0.0 outside 09:00-15:45 | RC-S059; RC-S060 (HISTORICAL: the docstring's measurements and residuals) | MATCH (the formulas are A09's; A09 LR-02, inherited). Owner A12; A09 |
| AR-43 | The MTM refresh | ORC L3622-3623: "publish it to the FundManager for the pre-trade daily-loss gate" (IS-029) | ORC L3621-3691 publishes; the gate reads it in shadow under CFG L324 (A09's) | RC-S063 | MATCH. Owner A12; A09 (FL-13, inherited) |
| AR-44 | The CNC overnight check at start | ORC L750 docstring: advisory, no exits, no soft kill | ORC L743-812: WARNING log and alert | RC-S066 | MATCH. Owner A12 |
| AR-45 | Non-COSMETIC actions persisted | ORC docstring RC10; LD RC10 (IS-020, IS-099) | ORC L1070-1088 | RC-S006 | MATCH for a completed cycle (the lost rows are AR-02). Owner A12 |

### 7.5 Handoffs to other topics

- A11: the target side after CHECK4 (AR-12) and the trailed stop G5b does not read (AR-17); the emergency-exit row that CHECK9's guard does not count (AR-15).
- A13: whether a kill-switch producer of `OWN_KILL` is intended (AR-08).
- A04: the positions coercion (A04 RD-05) behind AR-09 and the market-protection field behind AR-16, as recorded.
- A10 and A01: the unwired in-flight recovery (AR-23), as A10 records it.

### 7.6 Totals

AR records: ISSUE 23 (AR-01 to AR-23), UNKNOWN / NOT ESTABLISHED 1 (AR-24), MATCH 16 (AR-30 to AR-45). KNOWN DEFECT (provisional) given 0. IDs AR-25 to AR-29 are not used.

### 7.7 Could not establish

- The broker's answer to unprotected MARKET orders on particular days (AR-16; SN-U03).
- Whether the admission rules allow two open trades or two products in one symbol (AR-01; EM-U04).

### 7.8 Draft questions about intent for Rama (plain wording; not asked here)

- Q-04: When the system re-places a missing stop-loss after a crash, should it use the trade's first stop-loss or the latest one (after any trailing)?
