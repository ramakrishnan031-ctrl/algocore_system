# A10 PART P3 — ACKNOWLEDGEMENT, FILL AND THE ENTRY LIFECYCLE (DRAFT)

Writer: P3 helper (Round 3). Baseline: trading-system-prod-snapshot 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only). Records: algocore_system main ac94171.
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION. No ISSUE/MATCH classification in this STUDY draft.
Excluded this round (Rama (B), 09-Dec-2026): clamp_exit_into_band and fill-time calc_tgt_price call details; listed as call sites only in section 8.

## 1. Fill map and event subscriptions

STATUS: DONE

Abbreviations: OP = orders/order_placer.py; OM = orders/order_manager.py; MON = broker/order_monitor.py (A04's file; interface
facts only); EV = core/events.py (A01/A03 infrastructure; interface only); SS = core/state_store.py (A03; names only).
All line numbers at baseline 970aabf.

### 1.1 _FillEntry (OP:479-536)
- P3-S001 FACT: _FillEntry is a plain class with __slots__ trade_id, reservation_id, symbol, qty, leg, order_protocol, direction,
  side, sl_price, tgt_price, intent, tgt_risk_reward (OP:498-503). Constructor arguments: seven required (trade_id, reservation_id,
  symbol, qty, leg, order_protocol, direction) and five with defaults (side "", sl_price 0.0, tgt_price 0.0, intent "",
  tgt_risk_reward 0.0) (OP:505-519). The only validation is `leg not in _VALID_LEGS` -> ValueError (OP:520-524). No type, sign,
  emptiness or protocol-name check is made on any other field (absent; OP:525-536).
- P3-S002 FACT: Because the class declares __slots__ and no `strategy_obj` slot, an instance has no `strategy_obj` attribute and
  none can be assigned (Python __slots__ semantics; the attribute name does not appear in OP:498-503). git grep finds no assignment
  of `strategy_obj` on a _FillEntry anywhere in the repository (the other hits are allocation/models.py:25 and
  allocation/portfolio_allocator.py:73-86, a different object). Consequence for _handle_entry_fill: see section 4.3.
- P3-S003 FACT: The docstring states that `leg` drives routing in _on_order_filled and that order_protocol / direction are cached
  "so entry-fill handling can branch ... without a DB round-trip"; for LIMIT_TRIPLE the ENTRY leg also caches side, sl_price,
  tgt_price, intent so the fill handler can place SL + TGT "via FullEntryEngine.place_deferred_exits" (OP:480-496; intent source,
  not proof). The leg taxonomy comment states ENTRY -> _handle_entry_fill ("commit capital, open position") and SL/TGT/EOD ->
  _handle_exit_fill, and that EOD "is a valid value today even though eod_squareoff does not currently populate _fill_map"
  (OP:394-405).
- P3-S004 FACT: Populating sites for the ENTRY leg: place() OP:1588-1607 (P2-S060; the key is result.entry_internal_id, i.e.
  PlacedOrder.internal_order_id returned through the protocol; the stored order_protocol is place()'s local value, P2-S061;
  tgt_risk_reward is `tgt_risk_reward or 0.0`). rehydrate_fill_map (OP:824-832) creates only SL/TGT/EOD rows (P3-S011). The SL/TGT
  rows created by place() at OP:1623-1675 are not reached at the baseline (P2-S063); exit-leg rows created by the exit methods are
  A11's (pointer).
- P3-S005 FACT (field use by the A10 entry-side handlers, OP:1767-2239): trade_id (every handler), reservation_id (commit_to_used
  OP:1850, 2041, 2119; release OP:1992), qty (logs and the partial-fill alert body OP:1842, 1902, 2032; not used in any arithmetic),
  leg (routing OP:1783, 1818, 1948), order_protocol (protective-handoff branch OP:1881/1889, 2071/2079, 2156/2164; breakeven and
  smart-target registration conditions OP:2175, 2205), symbol (alerts OP:1980; registration OP:2186, 2218, 2224), direction
  (registration OP:2187, 2226). side, sl_price, tgt_price, intent and tgt_risk_reward are not read by the four entry-side handlers
  themselves; the whole fill_entry object is passed to _place_limit_triple_exits / _place_co_tgt_exit (section 5), where their use is
  A11's subject (and the excluded carve-out, section 8).

### 1.2 The fill map and its lock
- P3-S006 FACT: self._fill_map: Dict[str, _FillEntry] and self._fill_map_lock = threading.Lock() are created in __init__
  (OP:645-647, comment "OP5: internal_order_id -> _FillEntry"). The map is in memory only; nothing writes it to the database
  (no persistence call in OP; P1-S040).
- P3-S007 FACT (every access of _fill_map in the entry-side scope, each under _fill_map_lock): insert in place() (OP:1588-1607);
  pop on registration failure (OP:1693-1695, P2-S064); rehydrate insert (OP:813-833); get in _on_order_filled (OP:1775-1776);
  pop in _on_order_partially_terminated (OP:1810-1811); pop in _on_order_status_changed (OP:1943-1944); pop in _handle_entry_fill
  (OP:2099-2100). The lock is released between the get in _on_order_filled (OP:1776) and the pop in _handle_entry_fill (OP:2100);
  no lock is held while either handler calls FundManager, OrderManager or the protective-placement methods.

### 1.3 Event subscriptions, bus and delivery thread (interface only; A01/A03 own the bus)
- P3-S008 FACT: OrderPlacer.__init__ subscribes three handlers with bus.subscribe(event_type, handler) and no async_dispatch
  argument (OP:693, 697, 700): OrderFilled -> _on_order_filled; OrderPartiallyTerminated -> _on_order_partially_terminated;
  OrderStatusChanged -> _on_order_status_changed. EventBus.subscribe defaults async_dispatch to False, so the handlers are
  synchronous subscribers (EV:268-298); EventBus.publish invokes synchronous subscribers in the publisher's thread, in
  subscription order, calls every subscriber even if one raises, and then raises EventDispatchError to the publisher if any
  raised (EV:300-345). The bus is passed in as `bus=event_bus` from main.py (P1-S044).
- P3-S009 FACT: Non-test publishers of the three events (git grep): OrderFilled at MON:1000 (_handle_complete) and at
  broker/zerodha_adapter.py:2394 (source_module "zerodha_adapter_paper", the paper-synthesis path; outside this live-only project's
  scope, pointer to A04); OrderPartiallyTerminated at MON:1038 (_handle_terminal); OrderStatusChanged at MON:1334 (_safe_transition).
  INTERPRETATION: in live operation all three events reach OrderPlacer from broker/order_monitor.py, in whichever monitor thread
  called the publishing method; the OP:1771-1772 docstring says "Called from order_monitor's poll thread; must be thread-safe (OP8)".
  Which monitor threads call these methods is A04's subject (section 6 lists the cancel routes).
- P3-S010 FACT (event fields A10 reads, as declared): OrderFilled internal_order_id, broker_order_id, filled_qty (int),
  avg_fill_price (float), filled_at (ISO string) (EV:82-107); OrderPartiallyTerminated internal_order_id, symbol, filled_qty,
  avg_fill_price, filled_at, reason ("CANCELLED" | "FAILED" | "EXPIRED") (EV:111-132); OrderStatusChanged internal_order_id,
  status, qty_filled, avg_fill_price (Optional, None when no fill), rejection_reason (Optional) (EV:196-219). The legacy fields
  OrderFilled.trade_id / signal_id / order_id are not read by A10's handlers (OP:1767-2239).
- P3-S011 FACT (interface facts at the publisher that determine what A10 receives; A04 owns them): MON _handle_complete sets
  filled_qty = entry.qty when the polled filled_qty is not > 0 and avg_fill_price = entry.expected_price when the polled average is
  not > 0 (MON:989-990), publishes OrderFilled only if the OSM transition to COMPLETE succeeds (MON:992-994) and then untracks the
  order (MON:1020). The COMPLETE transition itself publishes OrderStatusChanged(COMPLETE) inside _safe_transition before OrderFilled
  is published (MON:992 precedes MON:999; MON:1334). _handle_terminal publishes OrderPartiallyTerminated when entry.filled_qty > 0
  BEFORE the terminal transition, whose OrderStatusChanged follows (MON:1031-1064; comment MON:1026-1029). OrderStatusChanged
  carries avg_fill_price None when the monitor's average is not > 0 and rejection_reason only for FAILED / CANCELLED with a status
  message (MON:1321-1333). INTERPRETATION: the A10 handler cannot distinguish a broker-reported fill quantity/price from the monitor's
  fallback to the requested quantity / expected price.
- P3-S012 FACT: OrderManager also subscribes to OrderStatusChanged (OM:142-144, P2-S081). main.py constructs OrderManager
  (main.py:3046-3050) before OrderPlacer (main.py:3061-3087), so INTERPRETATION (subscription order, EV:322-327): for one
  OrderStatusChanged publish, OrderManager's orders-row write runs before OrderPlacer's handler, in the same thread, provided no
  other subscription order applies; other subscribers to OrderStatusChanged were not inventoried here (A01/P5).

### 1.4 Timeout-recovery accessors (OP:757-771; entry side)
- P3-S013 FACT: get_timeout_recovery_trades() returns list(self._timeout_recovery_queue.keys()) under _timeout_recovery_lock
  (OP:757-763); remove_from_timeout_recovery(trade_id) pops and returns the entry or None under the same lock (OP:765-771). The only
  writer of the queue is place()'s BrokerTimeoutError handler (OP:1457-1463, P2-S052), which stores trade_id -> {signal_id,
  reservation_id, symbol, added_at}. The __init__ comment describes the value as "{signal_id, reservation_id, internal_order_ids:
  list}" and says "order_reconciler polls these and resolves them after 3 cycles (45s)" (OP:655-658); the stored value has no
  internal_order_ids key (OP:1457-1463). Comment vs code: for the AUDIT.
- P3-S014 FACT: Neither accessor is called inside orders/order_placer.py. The reader is orders/order_reconciler.py:4179 (A12; pointer
  only). A04 CS-08 (inherited) records that the reconciler is built without the placer; A10 side in section 9.
- P3-S015 FACT: A timeout-queued trade has no _fill_map entry and no order_monitor watch from place() (P2-S052): no entry-fill,
  partial or status event for it can be routed by OrderPlacer's handlers during the session (they find nothing in _fill_map and
  return, OP:1778-1780, 1813-1815, 1945-1946).

### 1.5 rehydrate_fill_map (OP:773-839) and its main.py call (call site only)
- P3-S016 FACT: main.py:3952 calls order_monitor.rehydrate_from_store(store) and main.py:3955 calls
  order_placer.rehydrate_fill_map(store), both before order_monitor.start() (main.py:3960) and signal_processor.start()
  (main.py:3974). The return value of rehydrate_fill_map is not used at main.py:3955.
- P3-S017 FACT: rehydrate_fill_map calls state_store.get_open_orders_for_rehydration(); on any exception it logs and returns 0
  (OP:802-810). The query (SS:1041-1078; A03) returns orders joined to trades with orders.status IN ('PENDING','SUBMITTED','OPEN',
  'PARTIAL','TRIGGER_PENDING'), with no filter on leg or trade status. For each row, under _fill_map_lock: skip if order_id is empty;
  skip unless leg.upper() is SL, TGT or EOD; skip if the key already exists; else insert _FillEntry keyed by the broker order_id with
  reservation_id "", qty int(qty_requested or 0), order_protocol and direction from the trades row, and side/sl_price/tgt_price/
  intent/tgt_risk_reward left at defaults (OP:812-833). Returns the count (OP:839).
- P3-S018 FACT: ENTRY rows are skipped deliberately; the docstring gives the reason: the reservation_id is gone after restart, capital
  is rebuilt by fund_manager.rehydrate_from_open_trades, and an ENTRY row would route a post-restart fill to _handle_entry_fill and
  commit_to_used with an unknown reservation (OP:790-794). The docstring also says the key is the broker order id "since the original
  ord_-prefixed id from new_order_id() is not persisted, and OrderFilled events for rehydrated legs carry broker_order_id as
  internal_order_id" (OP:784-788).
- P3-S019 FACT: OrderMonitor.rehydrate_from_store (MON:386-480; A04) re-watches every row of the same query, with no leg filter,
  using the broker order id as the synthetic internal_order_id (MON:419-475); ENTRY rows are therefore watched again after restart.
  It first runs _cleanup_orphaned_pending_trades (MON:408; FIX-071 Part B, A04's method; entry-side consequence in section 9).
  INTERPRETATION (combining P3-S017 to P3-S019 with P3-S021): after a restart, a fill, partial termination or terminal status of a
  still-working ENTRY order is published with internal_order_id = broker order id, finds no _fill_map entry, and is dropped silently
  by all three OrderPlacer handlers (no commit_to_used, no record_entry_fill, no protective handoff, no log in OrderPlacer).
  OrderManager's OrderStatusChanged writer still updates the orders row (section 7). What the reconciler then does is A12's.
  Runtime occurrence: UNKNOWN / NOT ESTABLISHED.

### 1.6 _on_order_filled routing (OP:1767-1786)
- P3-S020 FACT: _on_order_filled reads event.internal_order_id, does self._fill_map.get(internal_id) under the lock (no pop), and
  returns silently if None (comment "Not our trade (could be from another component or already handled)") (OP:1774-1780). It
  dispatches on fill_entry.leg: ENTRY -> self._handle_entry_fill(event, fill_entry) (OP:1783-1784; section 4); any other leg ->
  self._handle_exit_fill(event, fill_entry) (OP:1785-1786; A11 pointer). It does not check the event's broker_order_id, symbol,
  side or quantity against the fill_entry (absent).
- P3-S021 FACT: No handler logs an event that finds no _fill_map entry (OP:1778-1780, 1813-1815, 1945-1946: bare return).
- P3-S022 FACT: Exceptions: _on_order_filled has no try; any exception raised by _handle_entry_fill or _handle_exit_fill propagates
  to EventBus.publish, which logs it and raises EventDispatchError to the publisher (EV:325-345). _handle_entry_fill catches
  exceptions around commit_to_used, record_entry_fill and the two registrations, but not around the protective-placement calls
  (OP:2156-2171; section 5). What the monitor does with EventDispatchError is A04's.

## 2. Partial fills (entry side)

STATUS: DONE

- P3-S023 FACT (what reaches A10 while an entry is partly filled and still working): a broker PARTIAL status is handled by the
  monitor's _handle_partial (MON:773-774; A04), which emits no OrderFilled ("No OrderFilled on PARTIAL -- only on COMPLETE (OM8)",
  MON:979); the OSM transition to PARTIAL publishes OrderStatusChanged(status "PARTIAL"), which OrderPlacer._on_order_status_changed
  ignores because PARTIAL is not in its terminal set (OP:1938-1940). INTERPRETATION: while an entry is partly filled and still
  working, A10 records nothing: the trades row keeps its placement status ('PENDING', P2-S091), no capital is committed, no
  record_entry_fill runs and no protective handoff occurs; only OrderManager's writer updates the orders row (status PARTIAL,
  qty_filled, avg_fill_price; section 7). A10 acts only when the order reaches COMPLETE (section 4) or a terminal status with a
  fill (this section).

### 2.1 _on_order_partially_terminated (OP:1788-1912)
- P3-S024 FACT (routing and idempotency): the handler pops the _fill_map entry for event.internal_order_id under the lock and returns
  silently if absent (OP:1809-1815). If the popped entry's leg is not ENTRY it logs WARNING
  "order_placer.partial_terminated_exit_leg_skipped" and returns (OP:1818-1829); the exit-leg entry has then been removed from
  _fill_map by this pop (OP:1811). (Exit-leg consequence: A11 pointer.)
- P3-S025 FACT: For an ENTRY leg it takes trade_id = fill_entry.trade_id, qty_filled = event.filled_qty, avg_price =
  event.avg_fill_price (OP:1831-1833), logs WARNING "order_placer.partial_entry_terminated" with reason, qty_filled, qty_requested
  (fill_entry.qty) and avg_fill_price (OP:1835-1845). No check is made that qty_filled > 0, that qty_filled <= fill_entry.qty, that
  avg_price > 0 or that event.reason is one of the documented values (absent; OP:1831-1896). The publisher emits this event only when
  entry.filled_qty > 0 (MON:1033; A04).
- P3-S026 FACT (capital call, A09 owns the method): self._fm.commit_to_used(reservation_id=fill_entry.reservation_id,
  actual_fill_price=avg_price, actual_qty=qty_filled) (OP:1849-1853). The CommitResult returned (capital/fund_manager.py:899, 980-985)
  is not assigned or read (OP:1849). Any exception is caught, logged (log_exception + ERROR
  "order_placer.partial_terminated_commit_failed" with trade_id and reservation_id) and swallowed (OP:1854-1862); the comment says
  "commit_to_used has already fired hard_kill (BL-4)" (OP:1863). FACT (A09 contract as documented, call-site view only): commit_to_used
  raises ValueError for an unknown reservation and re-raises any internal failure after calling kill_switch.hard_kill when a kill
  switch is wired (capital/fund_manager.py:924-930, 986-1040). The handler continues to record_entry_fill and the protective handoff
  after a commit failure (no return in OP:1854-1863).
- P3-S027 FACT (trade row): self._om.record_entry_fill(trade_id, avg_fill_price=avg_price, qty_filled=qty_filled,
  filled_at=event.filled_at or now_ist().isoformat()) (OP:1866-1872). Any exception is logged (ERROR
  "order_placer.partial_terminated_record_fill_failed") and swallowed (OP:1873-1878). record_entry_fill writes status 'OPEN' (section
  7); A10 writes no 'PARTIAL' trade status on this path although the trades CHECK allows it (core/schema.sql:158-161; A03 names only).
  INTERPRETATION: after a partial termination the trade row shows status OPEN with qty_filled below qty_planned; qty_planned is not
  changed by A10.
- P3-S028 FACT (order of operations): pop -> log -> commit_to_used -> record_entry_fill -> protective handoff (section 5) -> alert. No
  step's failure stops a later step, except that an exception raised by the protective-placement call is not caught in this handler
  (OP:1880-1896 has no try), so it would skip the alert and propagate to EventBus.publish (P3-S022).
- P3-S029 FACT (protocol branch): the protective handoff is made only if fill_entry.order_protocol == "LIMIT_TRIPLE" or
  "CO_PLUS_TGT" (OP:1881, 1889). There is no else branch: for any other order_protocol value no protective call is made and nothing
  is logged about it (absent; OP:1880-1896). fill_entry.order_protocol is place()'s local default protocol (P2-S061), which is not
  validated against the known names (P1-S039).
- P3-S030 FACT (alert): if self._notifier is not None, the handler calls self._notifier.send(title=..., body=..., source_module=...)
  without a severity argument (OP:1899-1910); the body text states "SL placed for <qty_filled> shares | unfilled portion cancelled"
  (OP:1904) regardless of the outcome of the protective handoff and of the event reason. TelegramNotifier.send declares severity as its
  first required parameter (alerts/telegram_notifier.py:348-356), and main.py passes a TelegramNotifier (main.py:2628, 3078).
  INTERPRETATION (Python call semantics): with the baseline notifier this call raises TypeError, which the handler catches and logs at
  ERROR "order_placer: partial_fill notifier.send failed" (OP:1911-1912), so the PARTIAL FILL alert is not delivered. Runtime
  occurrence: UNKNOWN / NOT ESTABLISHED (no logs read).
- P3-S031 FACT (orders row on this path): the monitor then publishes OrderStatusChanged for the terminal transition (MON:1063-1064);
  OrderManager writes the orders row (status CANCELLED / FAILED / EXPIRED, qty_filled, avg_fill_price; section 7);
  OrderPlacer._on_order_status_changed finds the _fill_map entry already popped and returns (OP:1943-1946). The docstring states this
  ordering as the idempotency design (OP:1806-1807; MON:1026-1029).
- P3-S032 FACT (docstring vs code): the docstring says exit placement "uses the retry mechanism from FIX-012: retry up to 4 times with
  backoff; on final failure, trigger soft_kill (not hard_kill)" (OP:1802-1804). No retry or soft_kill call exists in the handler body
  (OP:1809-1912); whatever happens inside _place_limit_triple_exits / _place_co_tgt_exit is A11's subject. Intent source vs code: for
  the AUDIT (no conclusion here about the A11 methods).

## 3. Status changes (entry side)

STATUS: DONE

### 3.1 _on_order_status_changed (OP:1914-2087)
- P3-S033 FACT (filter): status = (event.status or "").upper(); the handler returns at once unless status is CANCELLED, REJECTED,
  FAILED or EXPIRED (OP:1938-1940). OPEN, SUBMITTED, TRIGGER_PENDING, PARTIAL, COMPLETE and any other value are ignored by A10.
  It then pops the _fill_map entry for event.internal_order_id under the lock and returns silently if absent (OP:1942-1946); a non-ENTRY
  leg is logged (WARNING "order_placer.terminal_status_exit_leg_skipped") and skipped after having been popped (OP:1948-1959; A11
  pointer for the exit-leg consequence).
- P3-S034 FACT (what the live publisher sends): the monitor maps a broker "REJECTED" status to the OSM state "FAILED"
  (MON:782-783) and the OSM has no REJECTED state (broker/order_state_machine.py:9-10, OSM1 list of nine states); OrderStatusChanged
  carries the OSM state (MON:1334-1338). INTERPRETATION: from the live monitor, A10 receives a broker rejection as status "FAILED"; the
  "REJECTED" value in A10's filter (OP:1939) and alert condition (OP:1975) is not produced by the monitor at the baseline (it can be
  produced only by another publisher, none found in non-test code, P3-S009).
- P3-S035 FACT (zero-fill path, event.qty_filled <= 0; OP:1963-2015): (1) log WARNING "order_placer.entry_cancelled_zero_fill" with
  trade_id, status, qty_requested, reservation_id (OP:1964-1973); (2) if a notifier is set and status is FAILED or REJECTED: send
  severity "WARNING", title "[<mode>] ORDER REJECTED — <symbol>", body with status, trade_id and the first 200 characters of
  event.rejection_reason or the status; exception logged at ERROR and swallowed (OP:1975-1989); no alert is sent for CANCELLED or
  EXPIRED on this path; (3) self._fm.release(reservation_id=fill_entry.reservation_id, reason=f"entry_{status.lower()}_zero_fill")
  (OP:1990-1994); its boolean return (True released / False not found, capital/fund_manager.py:637-647) is not read; any exception is
  logged (ERROR "order_placer.zero_fill_release_failed") and swallowed (OP:1995-2003); (4) self._om.update_trade_status(trade_id,
  status="FAILED") (OP:2004-2008); any exception logged (ERROR "order_placer.zero_fill_mark_failed_error") and swallowed
  (OP:2009-2014); (5) return (OP:2015).
- P3-S036 FACT: The trade status written on the zero-fill path is "FAILED" for every terminal status, including a CANCELLED entry that
  the system itself cancelled (for example a monitor timeout cancel, section 6). The trades CHECK allows 'CANCELLED' and 'REJECTED*'
  (core/schema.sql:158-161); A10 writes neither on this path. INTERPRETATION: the trade row does not distinguish a broker rejection
  from a cancel or an expiry; the distinction survives only in the orders row status written by OrderManager (section 7) and in logs.
- P3-S037 FACT (no orders-row write by OrderPlacer): the handler writes no orders row; the orders row's terminal status is written by
  OrderManager's own OrderStatusChanged subscriber (P3-S012; section 7). Neither handler checks the other's outcome.
- P3-S038 FACT (fallback partial path, event.qty_filled > 0; OP:2017-2087): the comment says this is a fallback for tests that publish
  OrderStatusChanged directly and "Edge cases where OrderPartiallyTerminated wasn't emitted" (OP:2017-2022). Steps: avg_price =
  float(event.avg_fill_price or 0.0) (OP:2024); WARNING "order_placer.partial_entry_terminated_via_status_changed" (OP:2025-2036);
  commit_to_used(reservation_id, actual_fill_price=avg_price, actual_qty=event.qty_filled) with result unread and exceptions logged
  (ERROR "order_placer.partial_commit_failed") and swallowed (OP:2039-2053); record_entry_fill(trade_id, avg_price, event.qty_filled,
  filled_at=now_ist().isoformat()) with exceptions logged (ERROR "order_placer.partial_record_fill_failed") and swallowed
  (OP:2056-2068); protective handoff for LIMIT_TRIPLE / CO_PLUS_TGT with reason f"partial_terminated_{status.lower()}_fallback"
  (OP:2071-2086; section 5); return (OP:2087).
- P3-S039 FACT (differences between the fallback and the primary partial handler): the fallback (a) uses avg_fill_price 0.0 when the
  event carries None, and passes it to commit_to_used, record_entry_fill and the protective call (OP:2024, 2042, 2058, 2076, 2084); the
  monitor sends None when its average is not > 0 (MON:1324-1326); (b) uses now_ist() as filled_at, not an event time (OP:2061;
  OrderStatusChanged has no filled_at field, EV:196-219); (c) sends no alert; (d) has no else branch for an unknown protocol, like the
  primary handler. INTERPRETATION: with the live monitor, which publishes OrderPartiallyTerminated before the terminal
  OrderStatusChanged (P3-S011), this fallback is reached only if the partial-terminated event was not published or its handler did not
  pop the entry first; whether that occurred: UNKNOWN / NOT ESTABLISHED.
- P3-S040 FACT (exceptions): the zero-fill path catches every step's exception. The fallback path does not wrap the protective calls
  (OP:2071-2086), so their exceptions propagate to EventBus.publish (P3-S022).

### 3.2 Per-status summary (entry leg; A10 representation)
- P3-S041 FACT (table; "trade" = trades.status written by A10; "orders" = written by OrderManager's subscriber, section 7; "fill map"
  = OrderPlacer._fill_map):
  | Broker/monitor state (as published) | A10 handler action | trade | capital (A09 call) | fill map | orders row |
  | SUBMITTED / OPEN / TRIGGER_PENDING | none (filtered, OP:1939) | unchanged (PENDING) | reservation held | entry kept | status updated |
  | PARTIAL (working) | none (filtered) | unchanged (PENDING) | held | kept | PARTIAL, qty, avg |
  | COMPLETE -> OrderFilled | _handle_entry_fill (section 4) | OPEN via record_entry_fill | commit_to_used | popped | COMPLETE, filled_at |
  | CANCELLED/FAILED/EXPIRED, filled > 0 | _on_order_partially_terminated (2.1) | OPEN (qty_filled < planned) | commit_to_used | popped | terminal status, qty, avg |
  | CANCELLED/FAILED/EXPIRED, filled 0 | zero-fill path (3.1) | FAILED | release | popped | terminal status |
  | REJECTED (not sent by the live monitor) | as FAILED/CANCELLED (3.1) | FAILED | release | popped | write fails (section 7) |
  | event with no fill-map entry | dropped silently | unchanged | unchanged | — | written if the row exists |
- P3-S042 FACT (source of truth at each stage, as the code shows): the monitor's OSM is described as the authority for order state
  ("OSM is authoritative", MON:1309-1310; "Single source of truth", broker/order_state_machine.py:4-5; A04). A10's routing truth is the
  in-memory _fill_map (P3-S020); A10's durable entry state is the trades row status; the orders row is a snapshot written from events
  (section 7). No A10 code reads the orders row or the broker to decide an entry-stage transition in OP:1767-2239 (absent); the
  handlers trust the event fields. Reconciliation against the broker is A12's.

## 4. Full entry fill

STATUS: IN PROGRESS

## 5. Protective-placement handoff points (Q1 (b))

STATUS: IN PROGRESS

## 6. B1 entry cancels (entry-side consequences)

STATUS: IN PROGRESS

## 7. OrderManager entry-lifecycle writes

STATUS: IN PROGRESS

## 8. Correlation and EXCLUDED call sites

STATUS: IN PROGRESS

## 9. Restart and recovery (entry side)

STATUS: IN PROGRESS

## 10. Configuration keys read

STATUS: IN PROGRESS

## 11. Inherited items in scope

STATUS: IN PROGRESS

## 12. UNKNOWNs and points for the AUDIT

STATUS: IN PROGRESS

## 13. Boundary pointers (A04, A09, A11, A12, A13)

STATUS: IN PROGRESS
