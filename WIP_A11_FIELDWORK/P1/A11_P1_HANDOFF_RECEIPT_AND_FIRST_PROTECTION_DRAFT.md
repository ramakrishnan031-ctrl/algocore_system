# A11 PART P1 — HANDOFF RECEIPT AND FIRST PROTECTION (writer draft, Round 1)

Topic: A11 (position management, protection and trade exits), Phase 1 legacy study. Part P1, writer role.
Legacy baseline: trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read-only, static reading only).
Project records: algocore_system @ main 1c164c94082b37d2eb473807416bcba953c5b878 (read-only).
Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py;
CO orders/order_protocol_co.py; LIM orders/order_protocol_limit.py. All line numbers are at the baseline.
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
A10 records are leads only ("lead: A10 <ID>"); every fact below is proved from the baseline code.
No ISSUE / MATCH classification, no V2 design, no recommendation, no fix.

## 1. The handoff receipt (the six calls; A1, A2)
STATUS: DONE (the protective methods' own behaviour, including whether they raise, is in section 3; cross-referenced)

### 1.1 The events and the publishing thread (A1)

- P1-S001 FACT: OrderPlacer subscribes three handlers at construction: OrderFilled -> `_on_order_filled` (OP L693),
  OrderPartiallyTerminated -> `_on_order_partially_terminated` (OP L697) and OrderStatusChanged ->
  `_on_order_status_changed` (OP L700). None passes `async_dispatch`, so each is a synchronous subscriber
  (core/events.py L268-298, the `else` branch L297-298). `EventBus.publish` invokes the synchronous subscribers in the
  publishing thread one after another, logs each exception, and raises `EventDispatchError` after all of them have run
  (core/events.py L300-345; loop L325-336; raise L338-345). The comment at OP L691-692 calls the subscription
  "synchronous". (lead: A10 P5-S001)
- P1-S002 FACT (A04 file, cited at the publish sites only): in Live the three events are published by
  broker/order_monitor.py on its polling thread: the thread is created with target `_poll_loop`, name "order-monitor",
  `daemon=True` (order_monitor L508-513); `_poll_loop` calls `_poll_cycle` (L594-599), whose status dispatch calls
  `_handle_complete` for the broker's complete status and `_handle_terminal` with "CANCELLED" or "FAILED" for its
  cancelled and rejected statuses (L776-783). `_handle_complete` publishes OrderFilled only after a successful
  transition to COMPLETE (L992-994, publish L999-1012); `_handle_terminal` publishes OrderPartiallyTerminated, when
  `entry.filled_qty > 0`, before its terminal transition (L1033-1051; transition L1064); `_safe_transition` publishes
  OrderStatusChanged after every committed transition (publish L1334-1342; a publish failure is logged and not
  re-raised, L1343-1349). A second OrderFilled publisher, broker/zerodha_adapter.py L2394 (`source_module`
  "zerodha_adapter_paper"), is a paper path and is not studied (Live-only rule).
- P1-S003 FACT (A04 file; the values the A11 side receives): OrderFilled carries `filled_qty` = the broker's filled
  quantity if > 0, else the tracked order's qty, and `avg_fill_price` = the broker's average price if > 0, else the
  tracked `expected_price` (order_monitor L989-990; the broker price is `latest.avg_price` or 0.0, L765).
  OrderPartiallyTerminated carries `entry.filled_qty`, `entry.avg_fill_price` without substitution and
  `reason=osm_state` (L1038-1050); its callers pass "CANCELLED" (L780, L930, L968) or "FAILED" (L783); the comment at
  L1049 also names "EXPIRED", which no caller passes. OrderStatusChanged carries `status=to_state`,
  `qty_filled=entry.filled_qty` and `avg_fill_price` = `entry.avg_fill_price` when > 0.0, else None (L1319-1326). Field
  types: core/events.py L82-107 (`filled_qty: int`, `avg_fill_price: float`), L111-133 (`reason: str`), L196-223
  (`qty_filled: int`, `avg_fill_price: Optional[float]`).

### 1.2 The caller chains and the six calls (A1)

- P1-S004 FACT (route (a), the complete fill): OrderFilled -> `OP._on_order_filled` (OP L1767-1786) reads the
  fill-map row with `get()` under `_fill_map_lock` (L1775-1776); a missing row returns without a log (L1778-1780,
  comment "Not our trade"); leg "ENTRY" goes to `_handle_entry_fill` (L1783-1784), any other leg to
  `_handle_exit_fill` (L1785-1786; P4's). `_handle_entry_fill` (L2089-2240) pops the row under the lock without
  testing the result (L2098-2100), logs `order_placer.fill_received` (L2105-2114), calls `FundManager.commit_to_used`
  (L2117-2122; A09's method) and `OrderManager.record_entry_fill` (L2138-2144; A10's), then makes the protective call
  (L2156-2171). (lead: A10 P5-S001, P5-S006)
- P1-S005 FACT (route (b), partial fill then terminal): OrderPartiallyTerminated -> `OP._on_order_partially_terminated`
  (OP L1788-1912) pops the row under the lock (L1809-1811); a missing row returns (L1813-1815); a non-ENTRY row is
  logged (`order_placer.partial_terminated_exit_leg_skipped`) and skipped (L1817-1829; FH-03, P4's); then
  `commit_to_used` (L1848-1853), `record_entry_fill` (L1866-1872), the protective call (L1880-1896) and the PARTIAL FILL
  alert (L1898-1912).
- P1-S006 FACT (route (c), the status-change fallback): OrderStatusChanged -> `OP._on_order_status_changed`
  (OP L1914-2087) returns unless the upper-cased status is CANCELLED, REJECTED, FAILED or EXPIRED (L1938-1940); pops the
  row under the lock (L1942-1946); logs and skips a non-ENTRY row (L1948-1959; FH-03, P4's); for `qty_filled <= 0`
  releases the reservation and marks the trade FAILED (L1963-2015; A10's); for `qty_filled > 0` logs
  `order_placer.partial_entry_terminated_via_status_changed` (L2025-2036), calls `commit_to_used` (L2039-2044) and
  `record_entry_fill` (L2056-2062), makes the protective call (L2070-2086) and returns (L2087).
- P1-S007 FACT: in `_handle_terminal` the monitor publishes OrderPartiallyTerminated before the transition that
  publishes OrderStatusChanged (order_monitor L1033-1051, then L1064), and route (b) pops the row (OP L1810-1811), so
  the OrderStatusChanged that follows finds no row and returns at OP L1945-1946. The monitor also makes five terminal
  transitions outside `_handle_terminal` that publish OrderStatusChanged with no OrderPartiallyTerminated before it:
  order_monitor L564 (shutdown cancel of entry legs, filter L551), L840 (force-close cancel of non-exit legs, filter
  L828-829), L1113 (fill-timeout cancel), L1123 (FAILED after a failed timeout cancel) and L1198 (pending-R:R cancel).
  INTERPRETATION: route (c) with `qty_filled > 0` is reached when one of those five transitions finds
  `entry.filled_qty > 0`; the code comment names this case ("Edge cases where OrderPartiallyTerminated wasn't emitted",
  OP L2017-2022). UNKNOWN / NOT ESTABLISHED: whether that occurred at runtime.
- P1-S008 FACT (the six calls; all keyword arguments trade_id, fill_entry, qty_filled, avg_fill_price, reason):

  | Site | Handler | Protocol test | trade_id | qty_filled | avg_fill_price | reason |
  |---|---|---|---|---|---|---|
  | OP L2157-2163 | `_handle_entry_fill` | "LIMIT_TRIPLE" (L2156) | `fill_entry.trade_id` (L2102) | `int(event.filled_qty)` | `float(event.avg_fill_price)` | "entry_fill" |
  | OP L2165-2171 | `_handle_entry_fill` | "CO_PLUS_TGT" (L2164) | as above | as above | as above | "entry_fill" |
  | OP L1882-1888 | `_on_order_partially_terminated` | "LIMIT_TRIPLE" (L1881) | `fill_entry.trade_id` (L1831) | `event.filled_qty` (L1832; no conversion) | `event.avg_fill_price` (L1833; no conversion) | `f"partial_terminated_{event.reason.lower()}"` |
  | OP L1890-1896 | `_on_order_partially_terminated` | "CO_PLUS_TGT" (L1889) | as above | as above | as above | as above |
  | OP L2072-2078 | `_on_order_status_changed` | "LIMIT_TRIPLE" (L2071) | `fill_entry.trade_id` | `event.qty_filled` (no conversion) | `float(event.avg_fill_price or 0.0)` (L2024) | `f"partial_terminated_{status.lower()}_fallback"` |
  | OP L2080-2086 | `_on_order_status_changed` | "CO_PLUS_TGT" (L2079) | as above | as above | as above | as above |

  `fill_entry` is the `_FillEntry` row of the filled ENTRY order: route (a) the row read at L1776 and passed at L1784;
  route (b) the row popped at L1811; route (c) the row popped at L1944. (lead: A10 P5-S001; confirmed)
- P1-S009 FACT: the reason strings received. With the monitor's values (P1-S003), route (b) yields
  "partial_terminated_cancelled" or "partial_terminated_failed"; route (c) yields
  "partial_terminated_<status>_fallback" for the status admitted at OP L1939 (the monitor's five direct transitions of
  P1-S007 use CANCELLED and FAILED).
- P1-S010 FACT: the fill price received. Route (a): the monitor substitutes the tracked expected price when the broker
  reports none (order_monitor L990), the expected price being place()'s `entry_price` given to `track()` (OP L1615), so
  0.0 reaches OP L2161/L2169 only if that expected price is 0.0. Route (b): `event.avg_fill_price` is the monitor's
  `entry.avg_fill_price` without substitution (order_monitor L1044) and is passed unconverted (OP L1833, L1886, L1894).
  Route (c): the monitor sends None for a non-positive price (order_monitor L1324-1326) and OP L2024 turns None into 0.0,
  passed at L2076 and L2084. No handler tests `avg_fill_price > 0` before the protective call (OP L1831-1896,
  L2023-2086, L2102-2171). What the protective methods do with 0.0: section 3.5 (AL-08). (lead: A10 P5-S001)
- P1-S011 FACT: the quantity received. Route (a): `int(event.filled_qty)`, the broker's filled quantity or, when that is
  0, the tracked order's qty (order_monitor L989). Route (b): `entry.filled_qty`, published only when > 0
  (order_monitor L1033). Route (c): `event.qty_filled`, > 0 by the branch test (OP L2023). No handler compares
  `qty_filled` with `fill_entry.qty` (the requested qty) before the call; routes (b) and (c) only log both
  (OP L1835-1845, L2025-2036).
- P1-S012 FACT (the content of fill_entry; FH-38, cited): the ENTRY row is built in place() at OP L1589-1607 with
  trade_id, reservation_id, symbol, qty, leg "ENTRY", order_protocol, direction, side, sl_price, tgt_price, intent and
  `tgt_risk_reward or 0.0`, and is inserted before `order_monitor.track` (L1609-1620). `order_protocol` is place()'s
  local value, set from `self._default_protocol` (OP L961), which is the constructor argument `default_order_protocol`,
  default "LIMIT_TRIPLE" (OP L572, L617); main.py constructs the OrderPlacer without that argument (main.py
  L3061-3086), and no other non-test assignment of OrderPlacer's `_default_protocol` exists (git grep of the clone with
  the D-07 exclusions; FEE's own `_default_protocol`, FEE L67, belongs to the engine). INTERPRETATION: on the committed
  wiring every `fill_entry.order_protocol` is "LIMIT_TRIPLE", so the three CO_PLUS_TGT calls (OP L1890, L2080, L2165)
  are not reached. (lead: A10 AS-01, P5-S003)
- P1-S013 FACT: no `else` follows the `elif` at any of the three sites (OP L1881-1896, L2071-2086, L2156-2171): an
  `order_protocol` other than the two literals makes no protective call and writes no log at that point; `_FillEntry`
  validates `leg` (OP L520-524) but not `order_protocol` (OP L505-536). There is no separate DELIVERY protocol value at
  the handoff: a DELIVERY-intent trade carries "DELIVERY" in `fill_entry.intent` (OP L1603) and passes through the same
  if/elif; its turn to the CNC GTT branch is inside FEE.place_deferred_exits (section 3.3). (lead: A10 P5-S003)

### 1.3 The identity and status of the trade at the call (A2)

- P1-S014 FACT: the trade's identity at the call is `fill_entry.trade_id` (OP L1831, L2073, L2102), the value written
  into the row by place() (OP L1591). No handler reads the trades row before the protective call: the only `get_trade`
  calls in `_handle_entry_fill` come after it, in the registrations (OP L2181, L2210); the other two handlers make none
  (OP L1788-1912, L1914-2087).
- P1-S015 FACT: the trade's status at the call. Before the fill the row is PENDING_FILL (the INSERT literal in
  OM.create_trade, OM L236), PENDING (OP L1064-1070) or UNKNOWN_IN_FLIGHT (OP L1449) (A10's writes, cited). Each handler
  calls `OM.record_entry_fill` before the protective call; it runs `UPDATE trades SET status = 'OPEN',
  entry_actual_price = ?, entry_time = ?, qty_filled = ?, updated_at = ? WHERE trade_id = ?` with no status predicate
  and no row-count check (OM L393-432; SQL L409-420). Its exception is logged and swallowed (OP L1873-1878, L2063-2068,
  L2145-2150) and the protective call follows either way. INTERPRETATION: at the call the row is OPEN with the fill's
  price and quantity if that update succeeded, otherwise it keeps its earlier status; the protective method is not told
  which. (lead: A10 P5-S002)
- P1-S016 FACT: capital before the call. Each handler calls `FundManager.commit_to_used(reservation_id,
  actual_fill_price, actual_qty)` before `record_entry_fill` (OP L1848-1853, L2039-2044, L2117-2122; A09's method); its
  exception is logged and swallowed (OP L1854-1863, L2045-2053, L2123-2135). The comments at OP L1863 and L2129-2135
  state that `commit_to_used` has already fired hard_kill on such a failure (an intent source; A09's and A13's side,
  not studied). No handler reads the kill switch before the protective call (OP L1788-1896, L1914-2086, L2089-2171).
  Whether the protective methods read it: section 3 (AL-15).

### 1.4 Guards, deduplication and ownership before protection starts (A2)

- P1-S017 FACT (present): (i) fill-map membership: an event whose `internal_order_id` has no row is ignored without a
  log (OP L1778-1780, L1813-1815, L1945-1946); (ii) the leg test: only ENTRY rows reach a protective call
  (OP L1783-1786, L1817-1829, L1948-1959); (iii) route (c)'s status filter (L1938-1940) and its `qty_filled > 0` test
  (L2023); (iv) the protocol if/elif (P1-S013); (v) in routes (b) and (c) the row is popped under `_fill_map_lock`
  (L1810-1811, L1943-1944), which the docstrings name as the idempotency mechanism (L1806-1807, L1935-1936).
- P1-S018 FACT (route (a)): `_on_order_filled` reads the row with `get()` and releases the lock (L1775-1776);
  `_handle_entry_fill` pops it in a second lock acquisition and does not test the pop's result (L2099-2100), so route
  (a) has no check of its own that the row was still present. INTERPRETATION: on route (a) deduplication rests on the
  publisher: the monitor publishes OrderFilled only after a successful transition to COMPLETE (order_monitor L992-994),
  and its single polling thread delivers synchronously (P1-S001, P1-S002); a second delivery for the same
  `internal_order_id` between OP L1776 and L2100 would need a second publishing thread. UNKNOWN / NOT ESTABLISHED:
  whether such a double delivery occurred at runtime.
- P1-S019 FACT (absent before the protective call, in all three handlers): no read of the trade's current status
  (P1-S014); no test that protective orders already exist for the trade (no orders-table or broker read in OP
  L1788-1896, L1914-2086, L2089-2171); no `avg_fill_price > 0` test (P1-S010); no comparison of `qty_filled` with the
  requested qty (P1-S011); no kill-switch test (P1-S016); no test of `fill_entry.sl_price` or `tgt_price`; no broker
  position read; no ownership check other than fill-map membership. What the protective methods themselves check:
  section 3.

### 1.5 What the handlers do with the outcome (A1)

- P1-S020 FACT: both protective methods are declared `-> None` (OP L2833, L3135), and each of the six calls is a bare
  expression statement whose value is neither assigned nor tested (OP L1882-1888, L1890-1896, L2072-2078, L2080-2086,
  L2157-2163, L2165-2171). The handlers learn nothing of the protective outcome; protection failure is handled, if at
  all, inside the protective methods (section 3). (lead: A10 P5-S005; confirmed)
- P1-S021 FACT: after the call, route (b) sends the "PARTIAL FILL" alert when a notifier is wired, with the body
  "SL placed for {qty_filled} shares | unfilled portion cancelled" (OP L1898-1912), whatever the protective outcome;
  route (c) returns at L2087 with no alert; route (a) continues to the two registrations (section 2) and ends.
  (lead: A10 P5-S004)
- P1-S022 FACT: no handler wraps its protective call in try/except (OP L1880-1896, L2070-2086, L2156-2171).
  INTERPRETATION: an exception leaving a protective method would leave the handler and reach `EventBus.publish`, which
  logs it and raises `EventDispatchError` to the publisher after the other subscribers have run (core/events.py
  L325-345); on route (a) the registrations at OP L2173-2240 would then not run. Whether either protective method can
  raise to its caller is established in section 3 (AL-18).
- P1-S023 FACT (thread and timing; H30): everything from the handler down to the protective methods runs synchronously
  on the thread that called `EventBus.publish` (P1-S001), in Live the order monitor's "order-monitor" daemon thread
  (P1-S002); the handler returns only after the protective call returns, so the monitor's poll cycle waits for it
  (core/events.py L325-327). UNKNOWN / NOT ESTABLISHED: its duration (no surviving runtime evidence; A10 AL-10 stays
  UNKNOWN). (lead: A10 P5-S001)
- P1-S024 FACT (AS-11; FH-38, cited): the "ORDER PLACED" alert is sent at the end of place() (OP L1742-1763), after
  the ENTRY order is placed and registered (OP L1588-1621) and before any fill event; its body comes from
  `_format_order_placed_body` (OP L844-869) and states "Fill: ₹{entry_price}" and "SL: ₹{sl_price} ✓ | TGT:
  ₹{tgt_price} ✓" (OP L866-867) from place()'s planned values. The protective orders are placed later, inside the fill
  handlers (P1-S004 to P1-S008). INTERPRETATION: when the alert is sent, no protective order exists yet for a
  LIMIT_TRIPLE trade (the entry protocol returns no SL or TGT id; proved in section 9), so the tick marks do not report
  placed protection. Which A11 alerts report the actual protective outcome: section 3 and section 10 (L1-093).
  (lead: A10 AS-11)

## 2. The manager registrations (the call side; FH-05)
STATUS: DONE (the managers' own side is P3's)

- P1-S025 FACT: both registrations are made only in `_handle_entry_fill` (route (a)) and after its protective call
  (OP L2156-2171): first BreakevenManager (OP L2173-2199), then SmartTgtManager (OP L2201-2240). Routes (b) and (c)
  make no registration (OP L1788-1912, L1914-2087). Neither registration reads the protective outcome (P1-S020); each
  runs whatever the protective call did. (lead: A10 P5-S004)
- P1-S026 FACT (BreakevenManager gate): four conditions, all required (OP L2174-2179): `fill_entry.order_protocol ==
  "LIMIT_TRIPLE"`; `self._breakeven_manager is not None`; `getattr(fill_entry, "strategy_obj", None) is not None`;
  `getattr(fill_entry.strategy_obj, "trailing_sl_enabled", False)`. `_FillEntry` declares `__slots__` without
  "strategy_obj" (OP L498-503) and defines no such attribute (OP L479-536), so an instance cannot carry it and the
  third condition is false for every row; no code in the clone sets `strategy_obj` on a fill-map row (git grep, D-07
  exclusions: the only fill-entry uses are OP L2177, L2178 and L2183). Separately, main.py constructs the OrderPlacer
  without `breakeven_manager` (main.py L3061-3086), so `self._breakeven_manager` keeps its default None (OP L577, L622).
  INTERPRETATION: the BreakevenManager registration is not reached on the committed wiring and could not be reached
  even with a manager wired. (lead: A10 AL-06)
- P1-S027 FACT (BreakevenManager call, as written): inside `try` (OP L2180-2193): `get_trade(trade_id)` (L2181); a None
  row skips the registration with no log (L2182, no `else`); otherwise `register_trade(trade_id=trade_id,
  symbol=fill_entry.symbol, direction=fill_entry.direction, entry_price=float(event.avg_fill_price),
  target_price=float(trade_row.get("tgt_initial", 0) or 0), breakeven_trigger_pct=float(s.trailing_sl_breakeven_trigger_pct),
  partial_lock_trigger_pct=float(s.trailing_sl_partial_lock_trigger_pct),
  partial_lock_sl_pct=float(s.trailing_sl_partial_lock_sl_pct))` with `s = fill_entry.strategy_obj` (L2183-2193); the
  keywords match `BreakevenManager.register_trade`'s parameters (orders/breakeven_manager.py L116-126). Any exception
  is logged (`log_exception`, then ERROR `order_placer.breakeven_register_failed` with trade_id and the error text) and
  not re-raised (L2194-2199); the return value is not read.
- P1-S028 FACT (SmartTgtManager gate): three conditions (OP L2204-2208): `fill_entry.order_protocol == "CO_PLUS_TGT"`;
  `self._smart_tgt_manager is not None`; `self._smart_tgt_config is not None`. main.py passes both
  (`smart_tgt_manager=smart_tgt`, main.py L3071; `smart_tgt_config=app_config.system.smart_tgt`, main.py L3072; the
  manager is constructed at main.py L2973-2988), and the OrderPlacer constructor raises ValueError if a manager is given
  without a config (OP L597-603). INTERPRETATION: with every `order_protocol` "LIMIT_TRIPLE" on the committed wiring
  (P1-S012), the first condition is never met and `SmartTgtManager.register_trade` is not reached from OP.
  (lead: A10 AS-01, AL-06)
- P1-S029 FACT (SmartTgtManager call, as written): inside `try` (OP L2209-2232): `get_trade(trade_id)` (L2210); a None
  row raises `RuntimeError("trade ... vanished before register")` (L2211-2212); `initial_sl =
  float(trade_row["sl_initial"])` (L2213; a NULL column would raise TypeError); `token = 0`, replaced by
  `instrument_cache.get_by_symbol(symbol).instrument_token` when a cache is set, any exception there resetting it to 0
  (L2214-2221, comment "cache miss; smart_tgt tolerates 0"); then `register_trade(trade_id, symbol,
  instrument_token=token, direction, entry_price=event.avg_fill_price` (unconverted)`, initial_sl,
  qty=event.filled_qty, trigger_pct=self._smart_tgt_config.trigger_pct, step_pct=self._smart_tgt_config.step_pct)`
  (L2222-2232), whose keywords match `SmartTgtManager.register_trade`'s parameters (orders/smart_tgt_manager.py
  L237-248). `trigger_pct` and `step_pct` are read as plain attributes with no fallback (L2230-2231). Any exception,
  including the RuntimeError above and the ValueError that `register_trade` raises for a trade already registered
  (smart_tgt_manager.py L251, L260-262), is logged (`log_exception`, then CRITICAL `order_placer.smart_tgt_register_failed`
  with trade_id, symbol and error) and not re-raised (OP L2233-2240; comment "Do NOT re-raise: trade is open;
  reconciler + manual ops as backstop"); the return value is not read. (lead: A10 AX-04)
- P1-S030 FACT (order and failure): route (a) runs commit_to_used -> record_entry_fill -> protective call ->
  BreakevenManager registration -> SmartTgtManager registration (OP L2117-2240), the order that the module docstring's
  OP-NS2 states ("commit → record → exits → smart_tgt register", OP L121-124). A registration failure is only logged:
  no alert, no retry, no change to the protective orders, no trade-row write and no hard_kill (OP L2194-2199,
  L2233-2240). An exception leaving the protective call would prevent both registrations (P1-S022). The comment at
  OP L2202-2203 states that LIMIT_TRIPLE "legs have static SL orders already at the broker" (intent source only).

## 3. The first protective placement (sub-sections per function, in call order)
STATUS: DONE (3.1 to 3.6)

Call order (FACT): handler -> `OP._place_limit_triple_exits` (OP L2825-3126) or `OP._place_co_tgt_exit`
(OP L3128-3326) -> `FEE.place_deferred_exits` (OP L2897, L3191; FEE L121-211) -> `LIM.place_exits` (FEE L206-211) or
`CO.place_exits` (FEE L200-204), or, for intent "DELIVERY" with a CNC GTT placer, `CncGttPlacer.place_for_fill`
(FEE L151-156; P5's). The sub-sections follow that order. (lead: A10 P5-S007)

### 3.1 OP._place_limit_triple_exits (FH-06)
STATUS: DONE

- P1-S031 FACT (inputs and sources): keyword-only inputs trade_id, fill_entry, qty_filled, avg_fill_price and reason
  (OP L2825-2833), supplied by the three handlers (P1-S008). From `fill_entry` the method reads direction, sl_price,
  tgt_price, tgt_risk_reward, trade_id, symbol, side, intent and reservation_id (OP L2873-2880, L2899-2906, L3050-3057,
  L3122). It reads no database row and makes no broker read of its own before the placement call (OP L2863-2908).
- P1-S032 FACT (guard present; guards absent): `qty_filled <= 0` logs WARNING
  `order_placer.limit_triple_exits_skipped_zero_qty` and returns, with no alert and no state write (OP L2863-2868).
  There is no other input check before the placement: none of `avg_fill_price > 0`, `sl_price > 0`, the stop being on
  the protective side of the fill, the direction, side or intent values, the trade's status, or protective orders
  already existing for the trade (OP L2863-2908).
- P1-S033 FACT (the carve-out values; FH-36, cited only): the target is recalculated at OP L2872-2879 by
  `calc_tgt_price(direction=fill_entry.direction, entry_price=avg_fill_price, sl_price=fill_entry.sl_price,
  rr_ratio=self._resolve_fill_rr(fill_entry.tgt_risk_reward, fill_entry.trade_id, fill_entry.symbol))`.
  `_resolve_fill_rr` (OP L4153-4178) returns `float(tgt_risk_reward)` when it is truthy and > 0, else logs WARNING
  `order_placer.rr_fallback_to_default` and returns `self._rr_ratio` (constructor default 2.0, OP L571; main.py passes
  no `rr_ratio`, main.py L3061-3086). The returned `actual_tgt_price` is (i) logged with the placement-time target
  `fill_entry.tgt_price` and the difference (OP L2880-2894), (ii) passed as `tgt_price` to `place_deferred_exits`
  (OP L2903) and (iii) passed as `intended_tgt` to `_verify_exits_placed` (OP L3123). The stop is not recalculated:
  `fill_entry.sl_price` is passed as `sl_price` (OP L2902) and as `intended_sl` (OP L3122). Nothing in OP L2825-3126
  writes `actual_tgt_price` to the trades row (`tgt_initial` is written only at trade creation, OP L1005). A09's formula
  is not re-audited; A10's caller-side facts: A10 STUDY 5.9. (lead: A10 STUDY 5.9)
- P1-S034 FACT: the target recalculation (OP L2872-2879) and its log (OP L2883-2894) run before the `try` at OP L2896.
  `calc_tgt_price` contains no raise statement (orders/price_math.py L100-116) and `_resolve_fill_rr` none
  (OP L4153-4178). INTERPRETATION: an exception there could arise only from operand types; the code-defined sources
  are floats and strings (`_FillEntry` defaults OP L514-518; `direction` set to "LONG"/"SHORT" in place(), OP L964;
  the fill price, P1-S010); if one did arise it would leave the method unhandled (P1-S022).
- P1-S035 FACT (the placement call): inside `try` (OP L2896-2908):
  `self._engine.place_deferred_exits(order_protocol="LIMIT_TRIPLE", symbol=fill_entry.symbol,
  entry_side=fill_entry.side, qty=qty_filled, sl_price=fill_entry.sl_price, tgt_price=actual_tgt_price,
  intent=fill_entry.intent, trade_id=trade_id, tag=trade_id, entry_fill=avg_fill_price)`. `order_protocol` is the
  literal "LIMIT_TRIPLE", not `fill_entry.order_protocol`. The result is held as `legs`. (lead: A10 P5-S007)
- P1-S036 FACT (the exception route): `except Exception as exc` (OP L2909) catches everything raised below, including
  BrokerError and its subclasses SLUnplaceableError and OrderRejectedError (core/exceptions.py L158, L166, L180) and
  ValueError (the adapter's input validation, A04: broker/zerodha_adapter.py L2090-2115; `calc_sl_limit_price`,
  orders/price_math.py L199-216). If `self._is_ltp_validation_error(exc)` (OP L2911; FH-25, P2's) is true, it calls
  `_add_to_exit_retry(trade_id, fill_entry, qty_filled, avg_fill_price, reason)` (OP L2912-2918; FH-22, P2's) and
  returns (OP L2919), with no log, alert or state write at this level. Otherwise it calls `log_exception` and logs
  CRITICAL "order_placer.limit_triple_exits_failed LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED: ENTRY filled but
  SL/TGT placement raised; position has no protection" with trade_id, symbol, qty_filled, sl_price, the placement-time
  `fill_entry.tgt_price` (not `actual_tgt_price`), intent, reason, error and error_type (OP L2922-2938); then
  `_emergency_market_exit(trade_id, fill_entry, qty_filled, reason=f"sl_placement_failed: {type(exc).__name__}")`
  (OP L2940-2943; FH-29, P2's) and `_fire_hard_kill_for_unprotected_position(trade_id, exc)` (OP L2944; FH-26, P2's;
  the kill switch is A13's); then returns (OP L2945). The exception is not re-raised. (lead: A10 P5-S009)
- P1-S037 FACT and INTERPRETATION (where the exception arose is not distinguished): LIM.place_exits places the SL
  before the TGT (LIM L381-426, then L465-474) and catches only BrokerError around each adapter call (LIM L392,
  L475). FACT: a non-BrokerError raised by the TGT adapter call (for example the adapter's ValueError for a LIMIT
  price <= 0, broker/zerodha_adapter.py L2106-2109) leaves `place_exits` after the SL order was accepted
  (LIM L410-426), and the SL's ids never reach OP. INTERPRETATION: OP then logs "position has no protection"
  (OP L2923-2926) and runs the emergency exit and the hard kill while the SL order placed by this attempt may stand at
  the broker, absent from the orders table and the fill map; a TGT price <= 0 reaches the adapter only when no circuit
  data was obtained (LIM L319-323; the clamp marks a non-positive price unplaceable, orders/price_math.py L335-339) and
  the recalculated target is not positive (for example a SHORT trade with a 0.0 fill price, section 3.5). Whether the
  emergency exit cancels such an order is P2's (FH-28, FH-29). UNKNOWN / NOT ESTABLISHED: whether this occurred at
  runtime.
- P1-S038 FACT (the DELIVERY result): if `getattr(legs, "is_gtt", False)` (OP L2951), the method calls
  `_finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, reason)` (OP L2952; FH-34, P5's) and returns (OP L2953):
  no orders-table insert, no fill-map rows, no monitor tracking and no after-check on this route (comment
  OP L2947-2950). FEE sets `is_gtt=True` only on its DELIVERY branch (FEE L165-177; section 3.3).
- P1-S039 FACT (the SL-only result): if `not legs.tgt_placed` (OP L2961), the method calls
  `_persist_sl_only_protected(trade_id, fill_entry, qty_filled, legs, reason)` (OP L2962-2965; FH-13, section 4.1),
  then `record_exits_verification(trade_id, 0, "TGT unplaced (SL standing; TGT retry queued)")` inside `try ... except
  Exception: pass` (OP L2969-2974), and returns (OP L2975); the comment says "No fresh alert" (OP L2966-2968). No
  after-check runs on this route.
- P1-S040 FACT (no product resolver): if `self._product_resolver is None` (OP L2979), it logs CRITICAL
  "order_placer.limit_triple_exits_no_product_resolver LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" and calls
  `_fire_hard_kill_for_unprotected_position(trade_id, RuntimeError("product_resolver missing; cannot persist exit
  legs"))`, then returns (OP L2983-2992): the accepted SL and TGT orders are not persisted, tracked or cancelled on
  this route. main.py passes `product_resolver=product_resolver` (main.py L3070).
- P1-S041 FACT (the order rows): `product = self._product_resolver.resolve(fill_entry.intent)` (OP L2994; outside any
  `try`; A04's resolver) and `exit_side = "SELL" if fill_entry.side == "BUY" else "BUY"` (OP L2995). Two
  `OrderInsertSpec` rows (OP L2996-3018): SL with `broker_order_id=legs.sl_broker_order_id`, leg "SL",
  `transaction_type=exit_side`, `order_type=legs.sl_order_type`, product, variety "regular", `qty_requested=qty_filled`,
  `price=legs.sl_price` (the stop-limit price) and `trigger_price=legs.sl_trigger_price`; TGT with
  `broker_order_id=legs.tgt_broker_order_id`, leg "TGT", exit_side, order_type "LIMIT", product, variety "regular",
  `qty_requested=qty_filled` and `price=legs.tgt_price`. Then `self._om.insert_orders_atomic(trade_id, specs)`
  (OP L3024-3025), which inserts both rows in one transaction with status 'PENDING', `qty_filled` 0, `avg_fill_price`
  NULL, and a price or trigger that is not > 0 stored as NULL (OM L339-392; A10's helper, cited at this call site).
- P1-S042 FACT (persist failure): on any exception (OP L3026) the method calls `log_exception`, logs CRITICAL
  "order_placer.limit_triple_exits_persist_failed LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED: SL/TGT placed at
  broker but DB persist failed; cancelling legs" (OP L3027-3037), calls `_cancel_broker_orders([sl id, tgt id],
  reason=f"limit_triple_exits_persist_failed: {type(exc).__name__}")` (OP L3038-3041; section 5) and
  `_fire_hard_kill_for_unprotected_position(trade_id, exc)` (OP L3042), and returns (OP L3043). INTERPRETATION: no
  emergency exit runs on this route, so after successful cancels the filled position has no protective order until
  another component acts (the hard kill's flatten is A13's).
- P1-S043 FACT (registration for tracking): after the persist, under `_fill_map_lock`,
  `_fill_map[legs.sl_internal_id] = _FillEntry(trade_id, reservation_id=fill_entry.reservation_id, symbol,
  qty=qty_filled, leg "SL", order_protocol "LIMIT_TRIPLE", direction)` (OP L3049-3058), then
  `order_monitor.track(internal_order_id=legs.sl_internal_id, broker_order_id=legs.sl_broker_order_id, symbol,
  side=exit_side, qty=qty_filled, expected_price=legs.sl_trigger_price, placed_at=now, leg="SL")` (OP L3059-3068);
  then the same for the TGT (OP L3070-3089; `expected_price=legs.tgt_price`, leg "TGT"); the comment cites OP-AR1
  (row before track, OP L3045-3046). The exit rows leave side, sl_price, tgt_price, intent and tgt_risk_reward at their
  defaults (OP L514-518).
- P1-S044 FACT (tracking failure): on any exception in that block (OP L3090) the method calls `log_exception`, logs
  CRITICAL "order_placer.limit_triple_exits_track_failed LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED: SL/TGT
  persisted but track() failed; exits may not update DB on fill" (OP L3091-3097), cancels nothing (comment
  OP L3098-3100: "reconciler will catch any monitor coverage gap"), calls `_fire_hard_kill_for_unprotected_position`
  (OP L3101) and returns (OP L3102). Rows already inserted into `_fill_map` are not removed on this route (no pop in
  OP L3090-3102), unlike place()'s cleanup (OP L1693-1695).
- P1-S045 FACT (success): INFO "order_placer.limit_triple_exits_placed" with trade_id, symbol, qty_filled,
  sl_broker_id, sl_order_type, tgt_broker_id and reason (OP L3104-3115); then `_verify_exits_placed(trade_id, symbol,
  protocol="LIMIT_TRIPLE", intended_sl=fill_entry.sl_price, intended_tgt=actual_tgt_price, qty_filled,
  sl_clamp_price=legs.sl_trigger_price if legs.sl_clamped else None, tgt_clamp_price=legs.tgt_price if
  legs.tgt_clamped else None)` (OP L3120-3126; section 4.2). The method contains no notifier or alert call on any route
  (no `_notifier` or `send_alert` in OP L2825-3328); alerts, if any, come from the helpers it calls (P2's, section 4).
- P1-S046 FACT (writes in execution order, success route): (1) the SL and TGT orders rows in one transaction
  (OP L3025); (2) the fill-map rows and monitor tracking (OP L3049-3089); (3) the after-check's writes (section 4.2).
  The method itself writes nothing to the trades row on this route.
- P1-S047 FACT (locks and thread; H30): the method takes `_fill_map_lock` twice, each time only around one dict
  assignment (OP L3049-3058, L3070-3079); the broker calls below it run with no OrderPlacer lock held; everything runs
  on the handler's thread (P1-S023).

### 3.2 OP._place_co_tgt_exit (FH-07)
STATUS: DONE

- P1-S048 FACT (inputs and guard): the same keyword-only inputs (OP L3128-3136). `qty_filled <= 0` logs WARNING
  `order_placer.co_tgt_exit_skipped_zero_qty` and returns (OP L3157-3162); no other input check before the placement
  (OP L3157-3201).
- P1-S049 FACT (the carve-out value; FH-36, cited only): the target is recalculated at OP L3166-3173 with the same
  inputs as at OP L2872 and is logged with the placement-time target (OP L3174-3188), passed as `tgt_price`
  (OP L3197) and as `intended_tgt` (OP L3325). The method places no stop: the cover order's stop is the bracket placed
  at entry (`CO.execute`, `trigger_price=sl_price`, `variety="co"`, CO L123-133; FH-38, cited). (lead: A10 STUDY 5.9)
- P1-S050 FACT (the placement call): inside `try` (OP L3190-3201): `place_deferred_exits(order_protocol="CO_PLUS_TGT",
  symbol, entry_side=fill_entry.side, qty=qty_filled, sl_price=fill_entry.sl_price` (comment "Not used by CO protocol,
  but required by signature")`, tgt_price=actual_tgt_price, intent=fill_entry.intent, trade_id, tag=trade_id)`; no
  `entry_fill` is passed (FEE default 0.0, FEE L133; FEE's CO route does not use it, FEE L199-204).
- P1-S051 FACT (the exception route): `except Exception` (OP L3202): `log_exception`; CRITICAL
  "order_placer.co_tgt_exit_failed CO_TGT_FAILED_POSITION_UNPROTECTED: CO ENTRY filled but TGT placement raised;
  position has no take-profit protection" (OP L3203-3218); `_fire_hard_kill_for_unprotected_position(trade_id, exc)`
  (OP L3219); return (OP L3220). This route has no LTP-validation test, no exit retry and no emergency exit (contrast
  OP L2911-2943).
- P1-S052 FACT (no GTT test): the method tests neither `legs.is_gtt` nor `legs.tgt_placed` (OP L3190-3326), while
  FEE's DELIVERY branch does not test `order_protocol` (FEE L151) and returns `tgt_broker_order_id` and
  `tgt_internal_id` "gtt:<id>" (FEE L165-177). INTERPRETATION: a CO_PLUS_TGT trade with intent "DELIVERY" would have its
  GTT persisted as a TGT orders row and tracked by the order monitor as a TGT leg (OP L3237-3296); with every
  `order_protocol` "LIMIT_TRIPLE" on the committed wiring (P1-S012) this route is not reached.
- P1-S053 FACT (no product resolver): OP L3223-3233 repeat the pattern of P1-S040 (CRITICAL with the
  CO_TGT_FAILED_POSITION_UNPROTECTED tag; hard kill with `RuntimeError("product_resolver missing; cannot persist TGT
  leg")`; return): the accepted TGT stays at the broker unpersisted and untracked.
- P1-S054 FACT (the order row): `product = resolve(fill_entry.intent)` (OP L3235), `exit_side` (OP L3236), one
  `OrderInsertSpec` (`broker_order_id=legs.tgt_broker_order_id`, leg "TGT", exit_side, "LIMIT", product, variety
  "regular", `qty_requested=qty_filled`, `price=legs.tgt_price`; OP L3237-3248) and
  `insert_orders_atomic(trade_id, specs)` (OP L3252-3253).
- P1-S055 KNOWN DEFECT (provisional) (latent): on a persist failure (OP L3254) the method logs CRITICAL
  "order_placer.co_tgt_exit_persist_failed CO_TGT_FAILED_POSITION_UNPROTECTED: TGT placed at broker but DB persist
  failed; cancelling leg" (OP L3255-3266) and then calls `self._cancel_broker_orders(broker_ids_to_cancel)` with one
  argument (OP L3267), while the method's signature requires `broker_order_ids` and `reason`, with no default and no
  decorator (OP L4576-4580). FACT: the call as written cannot bind its required `reason` parameter, so if executed it
  raises TypeError before any cancel is attempted; the TypeError is raised inside the `except` block, which has no
  enclosing `try`, so the hard kill at OP L3268 is not reached and the exception leaves `_place_co_tgt_exit` into the
  handler and `EventBus.publish` (P1-S022). Latent: the route is not reached while every `order_protocol` is
  "LIMIT_TRIPLE" (P1-S012). (lead: A10 P5-S011, P2-S079)
- P1-S056 FACT (tracking and its failure): under `_fill_map_lock`, `_fill_map[legs.tgt_internal_id] =
  _FillEntry(trade_id, reservation_id, symbol, qty=qty_filled, leg "TGT", order_protocol "CO_PLUS_TGT", direction)`
  (OP L3277-3286), then `order_monitor.track(... expected_price=legs.tgt_price, leg="TGT")` (OP L3287-3296); on any
  exception: `log_exception`, CRITICAL "order_placer.co_tgt_exit_track_failed CO_TGT_FAILED_POSITION_UNPROTECTED: TGT
  persisted but track() failed; exit may not update DB on fill", hard kill and return (OP L3297-3306); no cancel and
  no fill-map cleanup.
- P1-S057 FACT (success): INFO "order_placer.co_tgt_exit_placed" with trade_id, symbol, qty_filled, tgt_broker_id,
  tgt_price and reason (OP L3308-3318); then `_verify_exits_placed(trade_id, symbol, protocol="CO_PLUS_TGT",
  intended_sl=None, intended_tgt=actual_tgt_price, qty_filled)` with no clamp prices (OP L3322-3326; section 4.2).
  No notifier call (P1-S045).
- P1-S058 FACT (the hard-kill label at the CO calls): `_fire_hard_kill_for_unprotected_position` (FH-26, P2's) builds
  the reason "LIMIT_TRIPLE exits failed after ENTRY filled: ..." and `triggered_by="order_placer._place_limit_triple_exits"`
  for every caller (OP L3803-3809), including the four CO calls (OP L3219, L3229, L3268, L3305); its hard_kill call is
  wrapped and a failure is logged (OP L3802-3815), and with no kill switch it logs CRITICAL and returns
  (OP L3795-3801). main.py passes `kill_switch=kill_switch` (main.py L3069).

### 3.3 FEE.place_deferred_exits (FH-08; DELIVERY branch is P5's)
STATUS: DONE

- P1-S059 FACT (signature and callers): keyword-only order_protocol, symbol, entry_side, qty, sl_price, tgt_price,
  intent, trade_id, `tag=""` and `entry_fill=0.0` (comment "actual entry fill -> LIMIT_TRIPLE placeability gate"),
  returning ExitLegsResult (FEE L121-134; the class is LIM's, imported at FEE L34). Callers: OP L2897 and L3191 (the
  first placement) and OP L3575 (P2's exit retry). The docstring states "Raises: ValueError if order_protocol is not
  LIMIT_TRIPLE or CO_PLUS_TGT. BrokerError on broker-side failure (SL or TGT)." (FEE L142-144). (lead: A10 P5-S007)
- P1-S060 FACT (the DELIVERY branch: when it is taken and what it hands on; P5 studies it): the first test is
  `intent == "DELIVERY" and self._cnc_gtt is not None` (FEE L151), made before and independently of `order_protocol`.
  main.py constructs the engine with `cnc_gtt_placer=cnc_gtt_placer` unconditionally (main.py L3027-3046; the placer's
  own `delivery_enabled` argument, main.py L3031, is P5's). When taken, the branch derives `exit_side` locally
  (FEE L152), calls `self._cnc_gtt.place_for_fill(symbol, exit_side, qty, sl_price, tgt_price, trade_id, tag)`
  (FEE L153-156; `entry_fill` is not passed), logs INFO `full_entry_engine.cnc_gtt_exit` (FEE L157-164) and hands back
  an ExitLegsResult with `sl_broker_order_id`, `sl_internal_id`, `tgt_broker_order_id` and `tgt_internal_id` all
  "gtt:<gtt_id>", `sl_order_type` "GTT", `sl_trigger_price=res.sl_trigger`, `sl_price=res.sl_limit`,
  `tgt_price=res.tgt_trigger`, `tgt_placed=True`, `is_gtt=True` and `gtt_id` (FEE L165-177), which OP routes to
  `_finalize_cnc_gtt` (P1-S038). The branch spans FEE L146-177 (comment L146-150, code L151-177); the plan's range
  "L150 to L175" stops two lines before the return statement closes at L177. FEE has no `try` (FEE L121-211), so an
  exception from `place_for_fill` reaches OP's `except` at OP L2909 (LIMIT_TRIPLE caller) or L3202 (CO caller); what
  `place_for_fill` raises is P5's.
- P1-S061 FACT (protocol routing): otherwise `order_protocol == "LIMIT_TRIPLE"` selects `self._limit`, "CO_PLUS_TGT"
  selects `self._co`, and any other value raises `ValueError("place_deferred_exits only supports LIMIT_TRIPLE or
  CO_PLUS_TGT, got ...")` (FEE L179-187); both first-placement callers pass literals (OP L2898, L3192). FEE logs INFO
  `full_entry_engine.place_deferred_exits` with trade_id, symbol, entry_side, qty, sl_price, tgt_price, intent and
  protocol (FEE L189-196); the CO route calls `place_exits(symbol, entry_side, qty, tgt_price, intent, trade_id, tag)`
  without sl_price or entry_fill (FEE L199-204); the LIMIT_TRIPLE route calls `place_exits(symbol, entry_side, qty,
  sl_price, tgt_price, intent, trade_id, tag, entry_fill)` (FEE L205-211). The protocol's result is returned
  unchanged.
- P1-S062 FACT (no logic or state in FEE): `place_deferred_exits` has no try/except, no validation of qty, prices,
  sides or intent, no lock, no database access and no alert (FEE L121-211). Its protocol objects are those built in
  main.py (`CoPlusTgtProtocol(adapter, logger)`, main.py L3014-3017; `LimitTripleProtocol(adapter, logger,
  sl_limit_offset_pct=app_config.system.capital.sl_limit_offset_pct)`, main.py L3018-3022) and injected at FEE L56-70.
  The comment at FEE L146-150 calls the DELIVERY test "the SINGLE centralized gate — all order_placer call sites
  (full / partial / retry) flow through here".

### 3.4 CO.place_exits with CO._exit_side (FH-09)
STATUS: DONE

- P1-S063 FACT (inputs): keyword-only symbol, entry_side, qty, tgt_price, intent, trade_id and `tag=""` (CO L169-179);
  no sl_price and no entry_fill. The return annotation is the string "ExitLegsResult"; the class is imported inside
  the method from orders.full_entry_engine (CO L193), which takes it from LIM (FEE L34).
- P1-S064 FACT (tag and side): `order_tag = truncate_tag_for_broker(tag or trade_id)` (CO L196), which returns
  `tag[:16]` (core/ids.py L104-124), that is "trd_" and the first 12 hex characters of the trade id (the id format:
  core/ids.py L39, L55-57). `exit_side = _exit_side(entry_side)` (CO L197), which returns "SELL" for "BUY" and "BUY"
  for any other value, including an empty or lower-case value (CO L61-62).
- P1-S065 FACT (the adapter call; A04's contract): inside `try` (CO L199-208): `self._adapter.place_order(symbol,
  side=exit_side, qty, price=tgt_price, order_type="LIMIT", intent, tag=order_tag)`; no trigger_price, no variety
  (adapter default "regular", broker/zerodha_adapter.py L494-505) and no market_protection. CO makes no circuit-band
  fetch, clamp, placeability or side check and no tick rounding before the call (CO L193-208). The adapter's
  documented contract: returns a PlacedOrder with internal_order_id and broker_order_id; raises ValueError for invalid
  inputs and BrokerError subclasses for broker failures (zerodha_adapter.py L494-545; validation L2090-2115). Whether
  and how the adapter snaps the price to the tick is A04's.
- P1-S066 FACT (failures): BrokerError -> `log_exception`, CRITICAL "co_plus_tgt.tgt_failed_phase2
  CO_TGT_PLACEMENT_FAILED" (trade_id, symbol, tgt_price, error) and re-raise (CO L209-220; comment "Propagate to
  OrderPlacer for hard_kill (position unprotected)"). A non-BrokerError such as the adapter's ValueError propagates
  without that log (no other `except`). An empty broker_order_id logs CRITICAL "co_plus_tgt.tgt_empty_broker_id_phase2
  CO_TGT_PLACEMENT_FAILED" and raises `OrderRejectedError("TGT leg returned empty broker_order_id", leg="TGT")`
  (CO L222-235). All three reach OP's `except` at OP L3202 (P1-S051).
- P1-S067 FACT (success): INFO "co_plus_tgt.tgt_placed phase2_complete" (CO L237-244); returns
  `ExitLegsResult(sl_broker_order_id="", sl_internal_id="", sl_order_type="", sl_trigger_price=0.0, sl_price=0.0,
  tgt_broker_order_id, tgt_internal_id, tgt_price=tgt_price)` (CO L246-255), so `tgt_placed` takes its default True,
  the clamp flags False and `is_gtt` False (LIM L96, L102-103, L108). The docstring's "tgt_order_type="LIMIT""
  (CO L187) names a field that ExitLegsResult does not have (LIM L88-109) (an intent source only).
- P1-S068 FACT (state): `CO.place_exits` has no lock, no database access, no alert and no retry (CO L169-255). It does
  not read or modify the cover order's bracket stop, which `CO.execute` placed (CO L123-133; FH-38, cited); the
  bracket's later modification is P3's (SmartTgtManager).

### 3.5 LIM.place_exits with _partial_sl_only and LIM._exit_side (FH-10)
STATUS: DONE

- P1-S069 FACT (inputs): keyword-only symbol, entry_side, qty (comment "the filled qty"), sl_price, tgt_price, intent,
  trade_id, `tag=""` and `entry_fill=0.0` (comment "0.0 -> fail open, no polarity check") (LIM L270-283). At the first
  placement: `entry_side=fill_entry.side`, `qty=qty_filled`, `sl_price=fill_entry.sl_price`,
  `tgt_price=actual_tgt_price`, `entry_fill=avg_fill_price` (OP L2897-2908 through FEE L206-211).
- P1-S070 FACT (tag and side): `order_tag = truncate_tag_for_broker(tag or trade_id)` (LIM L301; P1-S064);
  `exit_side = _exit_side(entry_side)` (LIM L302), which returns "SELL" for "BUY" and "BUY" for any other value
  (LIM L135-137).
- P1-S071 FACT (the band): `upper_c, lower_c = self._circuit_limits(symbol)` (LIM L319; section 3.6), with the clamp
  flags set False (LIM L320-322). The clamp block runs only when `upper_c or lower_c` is truthy (LIM L323); otherwise
  the stop and the target pass unchanged and no placeability check is made.
- P1-S072 FACT (the stop clamp; FH-36, cited only, LIM L324): `clamp_exit_into_band(sl_price, leg="SL",
  direction=entry_side, entry_fill=entry_fill, upper_circuit=upper_c, lower_circuit=lower_c)` (LIM L324-327). If not
  placeable: CRITICAL "limit_triple.sl_unplaceable_wrong_side" (trade_id, symbol, sl_price, entry_fill, the two
  circuit values, reason, detail) and `raise SLUnplaceableError("SL clamp lands on the wrong side of the entry fill",
  ...)` (LIM L328-345), before any order is placed. Otherwise `sl_price = sl_res.price` and `sl_was_clamped` (LIM
  L350-351). (lead: A10 STUDY 5.9)
- P1-S073 FACT (the target clamp; LIM L346): `clamp_exit_into_band(tgt_price, leg="TGT", ...)` (LIM L346-349);
  `tgt_unplaceable = not tgt_res.placeable` (LIM L352); when placeable, `tgt_price = tgt_res.price` and
  `tgt_was_clamped` (LIM L353-355); an unplaceable target keeps the unclamped value, used afterwards only in a log. A
  WARNING "limit_triple.exit_price_clamped_to_band" is logged when either leg was clamped or the target is unplaceable
  (LIM L356-367). (lead: A10 STUDY 5.9)
- P1-S074 FACT (the clamp facts relied on, proved from the cited lines; A09's helper, not re-audited): the clamp
  returns `placeable=False` for a non-positive price (orders/price_math.py L335-339); clamps into
  `[lower*(1+margin), upper*(1-margin)]`, tick-snapped, with the defaults margin 0.02 and tick 0.05
  (price_math.py L341-353, L256, L27); makes the side check only when `entry_fill > 0` ("fail open", L355-357); and
  raises ValueError only for a leg other than "TGT" or "SL" (L331-332). LIM passes no tick and no margin (LIM L324-327,
  L346-349), so the defaults apply.
- P1-S075 FACT (the stop-limit price; A09's helper, cited): `sl_order_type = "SL"` (LIM L374); `sl_limit_price =
  calc_sl_limit_price(exit_side=exit_side, trigger_price=sl_price, offset_pct=self._sl_limit_offset_pct)`
  (LIM L375-379), outside any `try`. No `tick_size` is passed, so the helper's default 0.05 applies
  (price_math.py L162-166, L27); the helper raises ValueError for `trigger_price <= 0` or an exit side other than BUY or
  SELL (price_math.py L199-216). LIM does not test the returned limit before using it (LIM L375-391).
  `self._sl_limit_offset_pct` comes from the constructor (default `DEFAULT_SL_LIMIT_OFFSET_PCT` 0.005, LIM L157,
  price_math.py L159; set from `app_config.system.capital.sl_limit_offset_pct`, main.py L3018-3022).
- P1-S076 FACT (the stop order; A04's contract): inside `try` (LIM L381-391): `self._adapter.place_order(symbol,
  side=exit_side, qty, price=sl_limit_price, order_type="SL", intent, tag=order_tag, trigger_price=sl_price)`; no
  variety (default "regular") and no market_protection. `except BrokerError` logs CRITICAL
  "limit_triple.sl_failed_position_unprotected" (trade_id, symbol, qty, sl_price, sl_order_type, intent, detail "ENTRY
  already filled; SL placement failed; TGT not attempted; caller must hard_kill and cancel any live position"), calls
  `log_exception` and re-raises (LIM L392-408). A non-BrokerError (the adapter's ValueError, zerodha_adapter.py
  L2090-2115) propagates without that log. An empty SL broker_order_id raises `OrderRejectedError("adapter returned
  empty broker_order_id for SL order", leg="SL")` with no log in LIM (LIM L410-414). Success logs INFO
  "limit_triple.sl_placed" (LIM L416-426).
- P1-S077 FACT (`_partial_sl_only`, nested at LIM L433-446): a closure that returns ExitLegsResult with the SL's broker
  and internal ids, `sl_order_type`, `sl_trigger_price=sl_price` (the trigger after any clamp),
  `sl_price=sl_limit_price`, target ids and price None, `tgt_placed=False`, `sl_clamped=sl_was_clamped` and
  `tgt_clamped=False`. It is returned on three routes: target unplaceable (LIM L452-463; WARNING
  "limit_triple.tgt_unplaceable_sl_standing"), target BrokerError (LIM L475-490; CRITICAL
  "limit_triple.tgt_failed_sl_standing" and `log_exception`) and empty target id (LIM L492-502; CRITICAL
  "limit_triple.tgt_failed_sl_standing"). On none of them does LIM retry, write or alert.
- P1-S078 FACT (the target order): inside `try` (LIM L465-474): `place_order(symbol, side=exit_side, qty,
  price=tgt_price, order_type="LIMIT", intent, tag=order_tag)`; no trigger, variety or market_protection. Only
  BrokerError is caught (LIM L475); a non-BrokerError (for example ValueError for a price <= 0, zerodha_adapter.py
  L2106-2109) leaves `place_exits` after the SL was accepted (P1-S037). Success logs INFO "limit_triple.tgt_placed"
  (LIM L504-512) and returns the full ExitLegsResult (LIM L514-525: both legs' ids, `sl_order_type`,
  `sl_trigger_price=sl_price`, `sl_price=sl_limit_price`, `tgt_price`, `sl_clamped`, `tgt_clamped`; `tgt_placed`
  default True).
- P1-S079 FACT (absent): `LIM.place_exits` makes no check of its own on qty (the adapter's is A04's), no check that the
  stop and the target lie on the correct side of the fill when there is no band data (P1-S071) or when
  `entry_fill <= 0` (P1-S074), no check of the stop against the current market price, no check for exit orders that
  already exist for the trade, and takes no lock, writes nothing and sends no alert (LIM L270-525). The two adapter
  calls are sequential, with no wait for a broker status beyond `place_order`'s return (LIM L382-391, L466-474); the A11
  side treats a non-empty broker_order_id as placed (LIM L410, L492). What a returned id means at the broker (accepted
  versus later rejected) is A04's contract.
- P1-S080 FACT (intent texts beside the code): the method docstring's "Raises: BrokerError on any leg failure ...
  position has only SL if TGT failed" (LIM L295-298) and the module's OPL3 "If TGT fails after SL: SL still stands;
  raise" (LIM L33-35) describe a raise on a target failure; the code returns the SL-only result instead
  (LIM L475-502), as ExitLegsResult's docstring (FIX-190 Bug C, LIM L80-86) states. OP's docstring for
  `_place_limit_triple_exits` likewise says a protocol raise means "position is live with NO SL" and "If the protocol
  raises, either nothing or only SL is placed" (OP L2850-2861). (Intent sources only; compared at the AUDIT.)
- P1-S081 FACT and INTERPRETATION (AL-08: `entry_fill` 0.0): a 0.0 fill price reaches LIM on routes (b) and (c)
  (P1-S010) and as `entry_fill` (OP L2907). FACT: in `place_exits` `entry_fill` is used only as the clamp's side
  reference and in logs (LIM L325, L333, L344, L347, L458); with 0.0 the side check is skipped (price_math.py
  L355-357), so neither the stop nor the target can be found wrong-side. The stop trigger stays `fill_entry.sl_price`
  (clamped into the band when band data exists) and its limit is computed from it (LIM L375-379): the fill price does
  not enter the stop. The target was computed in OP from `entry_price` 0.0 (OP L2872-2879), for which `calc_tgt_price`
  returns `|0 - sl| * rr` for LONG and `-(|0 - sl| * rr)` for SHORT (price_math.py L113-116). INTERPRETATION: for a
  LONG trade the target is the stop price times the ratio, clamped down to the upper band limit when band data exists
  (price_math.py L341-346), else sent as it is; for a SHORT trade the target is negative, which the clamp marks
  unplaceable when band data exists (SL-only result, section 4.1), and which otherwise reaches the adapter as a LIMIT
  price <= 0 and raises ValueError after the SL was accepted (P1-S037). The after-check compares the placed orders
  with these same values (section 4.2). UNKNOWN / NOT ESTABLISHED: whether a 0.0 fill price reached this code at
  runtime. (lead: A10 AL-08; A10 STUDY 5.9)

### 3.6 LIM.ExitLegsResult (FH-11, P1 side) and LIM._circuit_limits at its caller (FH-12, P1 side)
STATUS: DONE

- P1-S082 FACT (ExitLegsResult, the P1 side): a frozen dataclass (LIM L73) with required `sl_broker_order_id`,
  `sl_internal_id`, `sl_order_type`, `sl_trigger_price` and `sl_price` (LIM L88-92) and optional `tgt_broker_order_id`,
  `tgt_internal_id` and `tgt_price` (None), `tgt_placed` (True), `sl_clamped` and `tgt_clamped` (False), `is_gtt`
  (False) and `gtt_id` (None) (LIM L93-109). Producers at the first placement: the full LIM result (LIM L514-525),
  `_partial_sl_only` (LIM L433-446), CO (CO L246-255) and FEE's DELIVERY branch (FEE L165-177). Readers in P1's code:
  `_place_limit_triple_exits` reads `is_gtt` through `getattr` (OP L2951), `tgt_placed` (OP L2961), the broker and
  internal ids, `sl_order_type`, `sl_price`, `sl_trigger_price` and `tgt_price` (OP L2996-3089) and the clamp flags
  (OP L3124-3125); `_place_co_tgt_exit` reads only the target ids and price (OP L3239-3296); `_persist_sl_only_protected`:
  section 4.1. Because of the defaults, a CO result reports `tgt_placed=True` and `is_gtt=False` (P1-S067). The
  docstring's "On full success both legs are present" (LIM L78) is not enforced by the class (no validation in
  LIM L73-109).
- P1-S083 FACT (`_circuit_limits` at LIM L319): `_circuit_limits(symbol)` (LIM L252-268) calls
  `self._adapter.get_quote([symbol])` (LIM L256), takes `quotes.get(symbol)` when the dict is truthy (LIM L257), and
  returns `(getattr(q, "upper_circuit", None), getattr(q, "lower_circuit", None))` when a quote exists (LIM L258-262);
  any exception is logged at DEBUG "limit_triple.circuit_limits_fetch_failed" and swallowed (LIM L263-267); otherwise
  it returns `(None, None)` (LIM L268). The adapter's Quote declares both fields Optional with default None, and the
  live parser sets each from the quote's circuit-limit field when present and truthy, else None
  (broker/zerodha_adapter.py L209-222, L1796-1797; A04's). INTERPRETATION: when the quote call fails, returns no entry
  or carries no circuit fields, `place_exits` places the stop and the target unclamped and unchecked (P1-S071), and the
  failure leaves only a DEBUG log. The quote call is one broker read per first placement, made on the handler's thread
  (P1-S023); its rate limiting is A04's.

## 4. Proof of protection: persistence and verification (B8)
STATUS: IN PROGRESS

## 5. Cancels at the first protection (FH-17, P1 side)
STATUS: IN PROGRESS

## 6. Tracking after the first protection (A3, the receipt side)
STATUS: IN PROGRESS

## 7. FH-35 as used, and the configuration keys read (H29)
STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)
STATUS: IN PROGRESS

## 9. The cited-only rows FH-36 and FH-38 (pointers; any fact relied on, proved)
STATUS: IN PROGRESS

## 10. Inherited items and M1 records (ID -> statements)
STATUS: IN PROGRESS

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)
STATUS: IN PROGRESS

## 12. Boundary pointers met (A03, A04, A09, A10, A12, A13; P2 to P7 inside A11) and scope questions
STATUS: IN PROGRESS
