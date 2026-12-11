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
STATUS: IN PROGRESS

### 3.1 OP._place_limit_triple_exits (FH-06)
STATUS: IN PROGRESS

### 3.2 OP._place_co_tgt_exit (FH-07)
STATUS: IN PROGRESS

### 3.3 FEE.place_deferred_exits (FH-08; DELIVERY branch is P5's)
STATUS: IN PROGRESS

### 3.4 CO.place_exits with CO._exit_side (FH-09)
STATUS: IN PROGRESS

### 3.5 LIM.place_exits with _partial_sl_only and LIM._exit_side (FH-10)
STATUS: IN PROGRESS

### 3.6 LIM.ExitLegsResult (FH-11, P1 side) and LIM._circuit_limits at its caller (FH-12, P1 side)
STATUS: IN PROGRESS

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
