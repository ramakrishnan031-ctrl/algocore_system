# A10 PART P3 — ACKNOWLEDGEMENT, FILL AND THE ENTRY LIFECYCLE (DRAFT)

Writer: P3 helper (Round 3). Baseline: trading-system-prod-snapshot 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only). Records: algocore_system main ac94171.
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION. No ISSUE/MATCH classification in this STUDY draft.
Writer draft STATUS: COMPLETE (13 sections; statements P3-S001 to P3-S134; for the Round 4 checker).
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
  tgt_risk_reward is `tgt_risk_reward or 0.0`). rehydrate_fill_map (OP:824-832) creates only SL/TGT/EOD rows (P3-S017). The SL/TGT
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

STATUS: DONE

### 4.1 Pop, capital commit and trade row (_handle_entry_fill OP:2089-2150)
- P3-S043 FACT: _handle_entry_fill(event, fill_entry) pops event.internal_order_id from _fill_map under the lock without checking the
  pop result (OP:2098-2100), then logs INFO "order_placer.fill_received" with trade_id, internal_order_id, broker_order_id,
  avg_fill_price, filled_qty (OP:2105-2114). The fill_entry it uses is the one obtained by _on_order_filled's earlier get (OP:1776,
  1784). INTERPRETATION (concurrency, code facts P3-S007/P3-S020): the get and the pop are two separate lock sections; two deliveries of
  OrderFilled for the same internal_order_id on different threads could both pass the get before either pops, and both would run the
  handler; within one thread a repeated OrderFilled after the first has completed finds no entry and is dropped. The live monitor
  publishes OrderFilled only on a successful OSM transition to COMPLETE (MON:992-994), which the OSM allows once per order (terminal
  states have no exits, broker/order_state_machine.py:10-20; A04). Runtime interleaving: UNKNOWN / NOT ESTABLISHED. The docstrings'
  claim that the three handlers "cannot double-process" (OP:1806-1807, 1935-1936; "Safe to call once per internal_id", OP:2093) rests
  on the pops; _on_order_filled itself does a get (OP:1776).
- P3-S044 FACT (capital, A09 owns the method): self._fm.commit_to_used(reservation_id=fill_entry.reservation_id,
  actual_fill_price=event.avg_fill_price, actual_qty=event.filled_qty) (OP:2117-2122). The CommitResult is not read. Any exception is
  logged (log_exception + ERROR "order_placer.commit_capital_failed" with trade_id, reservation_id) and swallowed (OP:2123-2128); the
  comment states that commit_to_used "has already fired kill_switch.hard_kill before re-raising" and that "DB recording of the fill still
  proceeds so the trade row matches broker truth" (OP:2129-2135). Consequence chain as code facts: commit_to_used's BL-4 handler calls
  kill_switch.hard_kill(reason="commit_to_used failed for reservation_id=...", triggered_by="fund_manager.commit_to_used") when a kill
  switch is wired, then re-raises (capital/fund_manager.py:986-1040). What hard_kill does is A13's (pointer). A10 continues with
  record_entry_fill, the protective handoff and the registrations after a commit failure (no return in OP:2123-2135).
- P3-S045 FACT (A09 contract relevant to duplicates, call-site view): commit_adopted_entry's docstring states that a second
  commit_to_used for an already-committed reservation "finds no reservation, raises ValueError, and BL-4 fires hard_kill"
  (capital/fund_manager.py:1085-1087). INTERPRETATION: any double processing of one entry's fill through A10's handlers (P3-S043) would
  reach commit_to_used twice with the same reservation_id and, by that contract, trigger hard_kill on the second call; and a fill
  processed by A10 for a reservation already released (for example by place()'s failure route or by another component) would do the
  same. Runtime occurrence: UNKNOWN / NOT ESTABLISHED.
- P3-S046 FACT (trade row): self._om.record_entry_fill(trade_id, avg_fill_price=event.avg_fill_price, qty_filled=event.filled_qty,
  filled_at=event.filled_at or now_ist().isoformat()) (OP:2138-2144); exceptions logged (ERROR "order_placer.record_fill_failed") and
  swallowed (OP:2145-2150). The event values are passed without conversion (contrast: the protective call converts them with int() and
  float(), OP:2160-2161, 2168-2169). No check that filled_qty equals fill_entry.qty: a COMPLETE fill with a monitor-substituted quantity
  or price (P3-S011) is recorded as received.
- P3-S047 FACT (docstring): "Exceptions in commit_to_used / record_entry_fill are logged but not re-raised: the trade is open at the
  broker; the reconciler is the backstop for capital/DB drift" (OP:2094-2096). Reconciler behaviour is A12's (pointer).

### 4.2 Protective-placement handoff (OP:2152-2171) — see section 5
- P3-S048 FACT: after record_entry_fill, the handler calls _place_limit_triple_exits (LIMIT_TRIPLE) or _place_co_tgt_exit
  (CO_PLUS_TGT) with reason "entry_fill" (OP:2156-2171); details of the trigger, arguments and surrounding state in section 5
  (P3-S055 to P3-S061). No try surrounds these calls.

### 4.3 Registration with the breakeven and smart-target managers (handoff points; OP:2173-2239)
- P3-S049 FACT (breakeven, OP:2173-2199): registration requires all of: fill_entry.order_protocol == "LIMIT_TRIPLE";
  self._breakeven_manager is not None; getattr(fill_entry, "strategy_obj", None) is not None; getattr(fill_entry.strategy_obj,
  "trailing_sl_enabled", False) (OP:2174-2179). If met, it reads self._om.get_trade(trade_id) and, if the row exists, calls
  self._breakeven_manager.register_trade(trade_id, symbol, direction, entry_price=float(event.avg_fill_price),
  target_price=float(trade_row["tgt_initial"] or 0), breakeven_trigger_pct / partial_lock_trigger_pct / partial_lock_sl_pct from the
  strategy object's trailing_sl_* attributes) (OP:2180-2193); any exception logged (ERROR "order_placer.breakeven_register_failed") and
  swallowed (OP:2194-2199).
- P3-S050 FACT / INTERPRETATION (reachability): (a) _FillEntry has no strategy_obj slot and nothing sets one (P3-S002), so
  getattr(fill_entry, "strategy_obj", None) is always None and the condition at OP:2177 is always false; (b) main.py does not pass
  breakeven_manager, so self._breakeven_manager is None (P1-S045). Either alone prevents the call: at the baseline the breakeven
  registration and the trailing_sl_* reads at OP:2178, 2190-2192 are unreachable (code fact; this is the caller-side answer to A02's
  "trailing_sl_* guard that may be unreachable" lead, direction section 5). The legacy audit text docs/audit/audit_05jul2026.md:669
  states the same two disablers (HISTORICAL intent/record source, line numbers of an older revision).
- P3-S051 FACT (smart target, OP:2201-2239): registration requires fill_entry.order_protocol == "CO_PLUS_TGT",
  self._smart_tgt_manager is not None and self._smart_tgt_config is not None (OP:2204-2208); it does not test
  smart_tgt_config.enabled (contrast the ORDER PLACED alert's smart_on test, OP:1746-1750). It reads get_trade(trade_id) and raises
  RuntimeError("trade ... vanished before register") if None (OP:2210-2212); initial_sl = float(trade_row["sl_initial"]) (OP:2213); the
  instrument token from self._instrument_cache.get_by_symbol(symbol).instrument_token, with any exception (including a None return)
  giving token 0 (comment "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)") and 0 when no cache is set (OP:2214-2221); then
  self._smart_tgt_manager.register_trade(trade_id, symbol, instrument_token=token, direction, entry_price=event.avg_fill_price,
  initial_sl, qty=event.filled_qty, trigger_pct=self._smart_tgt_config.trigger_pct, step_pct=self._smart_tgt_config.step_pct)
  (OP:2222-2232). Any exception is logged (log_exception + CRITICAL "order_placer.smart_tgt_register_failed") and not re-raised
  (OP:2233-2240). SmartTgtManager.register_trade raises ValueError for a trade already registered and is a no-op when the manager's
  enabled flag is False (orders/smart_tgt_manager.py:249-264; A11's file, contract only); main.py constructs it with enabled=True
  (main.py:2973-2979) and passes smart_tgt_config=app_config.system.smart_tgt (main.py:3071-3072).
- P3-S052 FACT / INTERPRETATION (reachability at the baseline wiring): the smart-target registration is reached only for a fill_entry
  whose order_protocol is "CO_PLUS_TGT"; fill_entry.order_protocol is place()'s default protocol, "LIMIT_TRIPLE" at the baseline wiring
  (P1-S045, P1-S115, P2-S061). INTERPRETATION: code-effective, the smart-target registration is not reached at the baseline; if the
  protocol were CO_PLUS_TGT, it would register regardless of smart_tgt.enabled (inherited A01 C36a / A02 K-28 subject; A10 side only).
- P3-S053 FACT: initial_sl and target_price for the registrations come from the trades row written at create_trade (sl_initial,
  tgt_initial; P2-S082), i.e. the pre-fill values; any fill-time target recomputation inside the protective methods is not written back by
  _handle_entry_fill (no update call in OP:2089-2239; the excluded carve-out, section 8, may add facts here later).
- P3-S054 FACT (what is not done at fill time by A10): no PositionOpened or similar event is published (no bus.publish in
  OP:1767-2239); no orders-row write; no update of trades.sl_initial / tgt_initial; no reconciliation read; no check of a kill-switch state
  before the protective handoff (absent).

## 5. Protective-placement handoff points (Q1 (b))

STATUS: DONE

Scope: the call, its trigger condition, the arguments and state passed, and what the A10 handler does before and after. The inside of
_place_limit_triple_exits (OP:2825) and _place_co_tgt_exit (OP:3128) is A11's and is not studied here.
- P3-S055 FACT (signatures only): both methods are keyword-only with trade_id: str, fill_entry: _FillEntry, qty_filled: int,
  avg_fill_price: float, reason: str and are annotated -> None (OP:2825-2833, 3128-3136).
- P3-S056 FACT (the six call sites):
  | Call | Handler | Trigger condition | qty_filled passed | avg_fill_price passed | reason |
  | OP:1882 _place_limit_triple_exits | _on_order_partially_terminated | ENTRY leg popped; order_protocol == "LIMIT_TRIPLE" | event.filled_qty (raw) | event.avg_fill_price (raw) | f"partial_terminated_{event.reason.lower()}" |
  | OP:1890 _place_co_tgt_exit | same | order_protocol == "CO_PLUS_TGT" | same | same | same |
  | OP:2072 _place_limit_triple_exits | _on_order_status_changed fallback | terminal status, qty_filled > 0, entry popped, "LIMIT_TRIPLE" | event.qty_filled (raw) | float(event.avg_fill_price or 0.0) | f"partial_terminated_{status.lower()}_fallback" |
  | OP:2080 _place_co_tgt_exit | same | same, "CO_PLUS_TGT" | same | same | same |
  | OP:2157 _place_limit_triple_exits | _handle_entry_fill | OrderFilled for an ENTRY leg; "LIMIT_TRIPLE" | int(event.filled_qty) | float(event.avg_fill_price) | "entry_fill" |
  | OP:2165 _place_co_tgt_exit | same | "CO_PLUS_TGT" | same | same | "entry_fill" |
  In every case trade_id = fill_entry.trade_id and the whole fill_entry is passed (with reservation_id, side, sl_price, tgt_price,
  intent, tgt_risk_reward, order_protocol, direction, symbol, qty as populated at placement, P2-S060).
- P3-S057 FACT (state at the moment of handoff): in all six cases the fill_entry has already been popped from _fill_map; commit_to_used
  has been called (success or failure swallowed); record_entry_fill has been called (success or failure swallowed). No A10 code checks
  either outcome before handing off. The trades row is therefore OPEN if record_entry_fill succeeded, or still PENDING if it failed.
- P3-S058 FACT (after the handoff): the partial handler then attempts the PARTIAL FILL alert (P3-S030); the fallback returns; the
  full-fill handler proceeds to the breakeven and smart-target registrations (4.3). The A10 handlers record no entry-side result of the
  protective call (the methods return None; nothing is read or written by the caller afterwards).
- P3-S059 FACT (exceptions at the handoff): none of the six calls is inside a try in the calling handler (OP:1880-1896, 2070-2086,
  2152-2171). Whether the called methods catch their own exceptions is A11's subject. INTERPRETATION: an exception escaping a protective
  method would skip the remaining steps of the calling handler (alert / registrations) and propagate to EventBus.publish, which logs it
  and raises EventDispatchError to the monitor (P3-S008, P3-S022); the commit and record steps would already have run.
- P3-S060 FACT (no handoff): no protective call is made when order_protocol is neither "LIMIT_TRIPLE" nor "CO_PLUS_TGT" (no else
  branch at OP:1881-1896, 2071-2086, 2156-2171), when the event finds no _fill_map entry (P3-S021; this includes every post-restart
  entry event, P3-S019, and every timeout-queued trade, P3-S015), and on the zero-fill path (P3-S035).
- P3-S061 FACT (pointer): these methods reach FullEntryEngine.place_deferred_exits and the protocol place_exits (plan section 2; P5 map).
  The clamp_exit_into_band and fill-time calc_tgt_price calls on that path are EXCLUDED from this round (section 8).

## 6. B1 entry cancels (entry-side consequences)

STATUS: DONE

Scope (D-48 B1): A04 keeps broker/order_monitor.py and its broker mechanics (cancel calls, OSM transitions, timing, orphan
verification). For each cancel route this section records only whether it concerns an entry order, the trigger as it bears on the
entry flow, the event or status that reaches A10, and the resulting order/trade-record and capital consequences through A10's
handlers. Every route below runs only for an order the monitor is watching; place() registers the entry with track() after a successful
submission (P2-S060), and rehydrate_from_store re-watches ENTRY rows after restart (P3-S019).

- P3-S062 FACT (route table; MON line of the cancel call -> what follows; A10 consequence per sections 2-3):
  | Route (MON) | Entry? | Trigger (entry-flow view) | Cancel succeeds: transition and event to A10 | Cancel fails | 
  | R1 cancel_all_entry_orders :554 (method :530-590) | legs "" and "ENTRY" only (:551) | graceful shutdown: main.py _shutdown calls it after stopping the reconciler and before order_monitor.stop() (main.py:1761-1774) | _safe_transition(CANCELLED) directly (:564), not _handle_terminal; then untrack (:565) -> OrderStatusChanged(CANCELLED, qty_filled = monitor's last filled_qty) | WARNING/ERROR log only (:567-584); no transition, no event |
  | R2 _check_force_close :831 (method :794-867) | every watched leg except SL/TGT/EOD (:828) | once per day at the force-close time, in the poll cycle (:615, :806-818); then the on_force_close callback (soft_kill, main.py:694-701; A13) | _safe_transition(CANCELLED) directly (:840); untrack (:841) -> OrderStatusChanged(CANCELLED, qty_filled as watched) | CRITICAL log only (:842-858); no event |
  | R3 _handle_partial immediate cancel :922 (method :883-940) | leg == "ENTRY" only (:911) | the first PARTIAL poll of an entry (FIX-130 Option A, :891-892, :910-911) | _handle_terminal(CANCELLED) (:930) -> OrderPartiallyTerminated (filled_qty = entry.filled_qty > 0) then OrderStatusChanged(CANCELLED) | CRITICAL log; _fire_orphan (on_orphan callback + untrack) (:931-939); no event to A10 |
  | R4 _handle_partial stuck timeout :960 (:942-978) | legs other than SL/TGT/EOD (:944); an ENTRY leg returns earlier at :940, so in practice the "" leg | partial_fill_timeout elapsed | _handle_terminal(CANCELLED) (:968) | CRITICAL log; _fire_orphan (:970-977) |
  | R5 _check_fill_timeout :1107 (method :1074-1126; called from _handle_open :880) | legs other than SL/TGT/EOD (:1085) | entry OPEN longer than fill_timeout (:1097) | _safe_transition(CANCELLED) directly (:1113); untrack -> OrderStatusChanged(CANCELLED) | _safe_transition(FAILED) (:1123), untrack, on_orphan callback (:1125-1126) -> OrderStatusChanged(FAILED) |
  | R6 _check_price_movement_cancel :1192 (method :1128-1207; called from _handle_open :881) | leg == "ENTRY" only (:1149) | remaining reward / risk below min_pending_rr (FIX-141, :1130-1145; skipped when min_pending_rr <= 0, :1147) | _safe_transition(CANCELLED) directly (:1198); untrack -> OrderStatusChanged(CANCELLED) | ERROR log only (:1200-1207); no transition, no event; order stays watched |
  The trigger settings (fill_timeout_sec, partial_fill_timeout_minutes, force-close time, min_pending_rr) are passed to the monitor at
  main.py:3004-3011; they are A04/A02 subjects (keys listed, not studied, section 10).
- P3-S063 FACT / INTERPRETATION (A10 consequence of a successful cancel with no fill, R1, R2, R5, R6): OrderStatusChanged(CANCELLED,
  qty_filled 0) -> OrderManager writes the orders row CANCELLED (section 7) -> OrderPlacer zero-fill path: fill-map entry popped,
  FundManager.release(reservation_id, reason "entry_cancelled_zero_fill") and trades.status "FAILED"; no alert (CANCELLED is not in the
  alert condition, OP:1975) (P3-S035, P3-S036). The trade row therefore records a system-initiated cancel (timeout, shutdown, force-close,
  pending-R:R) as FAILED.
- P3-S064 FACT / INTERPRETATION (successful cancel with a partial fill): R3 and R4 go through _handle_terminal and so publish
  OrderPartiallyTerminated first -> OrderPlacer _on_order_partially_terminated (section 2.1: commit_to_used, record_entry_fill OPEN,
  protective handoff). R1, R2, R5 and R6 call _safe_transition directly, so no OrderPartiallyTerminated is published; if the watched
  entry's filled_qty is > 0 (possible for R1 and R2, which take every watched ENTRY leg; R5 and R6 run from _handle_open, i.e. an OPEN
  poll), the OrderStatusChanged(CANCELLED, qty_filled > 0) reaches OrderPlacer's fallback partial path (P3-S038: commit, record OPEN,
  protective handoff with avg price 0.0 if the event carries None). The quantity A10 commits and records is the monitor's last polled
  filled_qty (entry.filled_qty), not a broker figure read after the cancel (MON:895-897, 1044; P3-S011). Whether the broker filled more
  between that poll and the cancel: UNKNOWN / NOT ESTABLISHED.
- P3-S065 FACT / INTERPRETATION (cancel failure on R5): the monitor transitions the order to FAILED although the cancel was not
  confirmed (MON:1116-1126). OrderStatusChanged(FAILED, qty_filled 0, rejection_reason = the broker status message if any) reaches
  OrderPlacer's zero-fill path: release of the reservation, trades.status FAILED, and the "ORDER REJECTED — <symbol>" alert with body
  "Broker rejected entry order after placement" (OP:1975-1989) — for an order whose cancel failed, which the monitor itself treats as an
  orphan (on_orphan -> soft_kill, main.py:825-829; A13). The fill-map entry is popped and the order is untracked (MON:1124), so a later
  fill of that order reaches no A10 handler in this session. INTERPRETATION: A10 then holds no reservation, a FAILED trade row and no
  fill routing for an order that may still be live at the broker; recovery is A12's (reconciler) and A04's (orphan handling) subject.
- P3-S066 FACT / INTERPRETATION (cancel failure on R3 and R4): _fire_orphan untracks the order and publishes nothing (MON:871-875).
  A10's fill-map entry stays in memory (no pop), the reservation stays held, the trades row stays PENDING, and the partly filled
  position has no A10 protective handoff. Because the order is untracked, no later monitor event will reach A10 for it in this session.
  INTERPRETATION: the fill-map entry is then stale until process exit.
- P3-S067 FACT (cancel failure on R1, R2, R6): no transition and no event: A10 state is unchanged (fill-map entry kept, reservation held,
  trade PENDING). For R6 the order stays watched and its later events reach A10 normally. For R1 the process is shutting down; for R2 the
  order stays watched (only the successful branch untracks, MON:841).
- P3-S068 FACT (thread context): R2 to R6 run inside the monitor's poll cycle (MON:602-630); R1 runs in the thread that calls main.py
  _shutdown, before order_monitor.stop() (main.py:1767-1774). INTERPRETATION: during shutdown R1's events can reach OrderPlacer's
  handlers on the shutdown thread while the poll thread may still be publishing; the handlers' only shared-state guard is
  _fill_map_lock (P3-S007). Runtime interleaving: UNKNOWN / NOT ESTABLISHED.
- P3-S069 FACT (other monitor entry-side actions that are not cancels; pointers): OrderMonitor._cleanup_orphaned_pending_trades
  (MON:340-385) only logs PENDING trades that have no orders rows ("DETECT-ONLY: never FAILED, never release", MON:371-374) and defers
  them to the reconciler's tag-correlation recovery (A12). The eod_squareoff pending-entry cancels counted by EodSquareoffComplete
  (EV:172-192) are A12's (pointer; not traced here).
- P3-S070 FACT (exceptions from A10 back to the monitor): the monitor's poll cycle catches any exception from _process_order and logs
  "order_monitor.process_order_failed" (MON:623-630); an EventDispatchError raised by a failing A10 handler (P3-S022) is therefore logged
  by the monitor. The OSM transition that triggered the publish is not reversed (MON:1309-1310). INTERPRETATION: the event is not
  re-delivered to A10. The monitor-side consequences (watch-list state) are A04's.

## 7. OrderManager entry-lifecycle writes

STATUS: DONE

A03 owns the schema and StateStore (tables, columns, constraints named only). P2 section 7 covers create_trade, insert_order,
insert_orders_atomic and the transaction primitive (P2-S080 to P2-S094); not repeated.

### 7.1 OrderStatusChanged writer (OM:148-171)
- P3-S071 FACT: OrderManager._on_order_status_changed(event) calls self.update_order_status(broker_order_id=event.broker_order_id,
  status=event.status, qty_filled=event.qty_filled, avg_fill_price=event.avg_fill_price, rejection_reason=getattr(event,
  "rejection_reason", None), filled_at=now_ist().isoformat() if event.status == "COMPLETE" else None) (OM:154-163). Any exception is
  logged at ERROR "order_manager.on_order_status_changed_failed" with internal_order_id, broker_order_id, status, error, and swallowed
  (OM:164-171; docstring: "a DB write failure must not crash order_monitor", OM:150-152). It is called for every OrderStatusChanged
  (OPEN, PARTIAL, COMPLETE, terminal), for every leg, not only the entry.
- P3-S072 FACT: The event's status is written as given; the handler does not filter, map or validate it (OM:156-163). filled_at for
  COMPLETE is the handler's own now_ist(), not a broker time and not OrderFilled.filled_at (OM:155).
- P3-S073 FACT (orders status values, A03 constraint named only): the orders.status CHECK lists PENDING, SUBMITTED, OPEN, PARTIAL,
  COMPLETE, CANCELLED, FAILED, EXPIRED, UNKNOWN_IN_FLIGHT, TRIGGER_PENDING, 'TRIGGER PENDING' and not REJECTED
  (core/schema.sql:343-346). INTERPRETATION: an OrderStatusChanged with status "REJECTED" would fail the CHECK inside the UPDATE and be
  logged and swallowed by P3-S071; the live monitor does not publish REJECTED (P3-S034).

### 7.2 update_order_status (OM:726-752)
- P3-S074 FACT: One transaction: UPDATE orders SET status = ?, qty_filled = ?, avg_fill_price = ?, rejection_reason =
  COALESCE(?, rejection_reason), filled_at = COALESCE(?, filled_at), updated_at = now WHERE order_id = broker_order_id (OM:736-752). No
  WHERE condition on the current status, no rowcount check, no return value (absent). Callers (non-test): OM:156 and
  orders/order_reconciler.py:4593 (A12 pointer).
- P3-S075 FACT / INTERPRETATION: (a) avg_fill_price is overwritten unconditionally, so an event carrying None (no fill, or the monitor's
  average not > 0, MON:1324-1326) writes NULL over any earlier value; qty_filled is likewise overwritten; (b) there is no terminal-status
  guard on orders (the only trigger in core/schema.sql is trg_trades_terminal_status_guard on trades, :291-300), so a later event can
  change a terminal orders status; whether the publisher can emit one after a terminal transition is A04's (the OSM rejects transitions
  out of terminal states, broker/order_state_machine.py:10-24); (c) an event whose broker_order_id has no orders row (or is "" — the
  monitor sends "" when it has no watch entry, MON:1312-1318) updates zero rows silently. For the entry leg, place() writes the orders row
  (P2-S091 step 5) before it calls track() (step 6), so monitor events for a newly placed entry find the row (INTERPRETATION from the
  order of calls).

### 7.3 record_entry_fill (OM:393-432) and latency (OM:434-506)
- P3-S076 FACT: record_entry_fill(trade_id, avg_fill_price, qty_filled, filled_at) runs one transaction: UPDATE trades SET status =
  'OPEN', entry_actual_price = avg_fill_price, entry_time = filled_at, qty_filled = qty_filled, updated_at = now WHERE trade_id = ?
  (OM:408-421); logs INFO "entry_fill_recorded" (OM:422-429); then calls _compute_and_store_latency(trade_id, filled_at) (OM:432). No
  input validation, no WHERE condition on the current trade status, no rowcount check (absent). Exceptions from the UPDATE propagate to the
  caller (all three A10 callers catch them, sections 2-4).
- P3-S077 FACT / INTERPRETATION (status transitions it can make): the UPDATE sets 'OPEN' from any non-terminal status (PENDING,
  PENDING_FILL, UNKNOWN_IN_FLIGHT, PARTIAL, EXITING, OPEN). From a terminal status (CLOSED, CLOSED_MANUAL, FAILED, CANCELLED, REJECTED*)
  the trades trigger raises (RAISE(ABORT) -> sqlite3.IntegrityError per the schema comment, core/schema.sql:286-300); the A10 caller logs
  and swallows it. INTERPRETATION: a fill processed for a trade already marked FAILED (for example by place()'s failure route) is not
  recorded on the trade row, while commit_to_used and the protective handoff still run (sections 4-5). Whether this occurs: UNKNOWN / NOT
  ESTABLISHED.
- P3-S078 FACT: The OMgr4 locked decision says record_entry_fill sets the columns "in one transaction" (OM:17-19); the latency
  columns are written afterwards in a second, separate transaction (OM:487-495). The trade row is therefore OPEN before the latency columns
  are written; a latency failure does not undo the fill record.
- P3-S079 FACT (_compute_and_store_latency): reads trades.signal_id (OM:461-464), signals.received_at for that signal (OM:467-471), and
  the placed_at of `SELECT placed_at FROM orders WHERE trade_id = ? AND leg = 'ENTRY'` via fetch_one (OM:473-476); computes
  signal_to_order_ms, order_to_fill_ms, total_latency_ms clamped at 0 (OM:454-458, 482-484); writes them if any is not None
  (OM:486-495). Any exception is logged at DEBUG "latency_compute_failed" and swallowed (OM:505-506). INTERPRETATION: placed_at is the DB
  insert time after the broker call returned (P2-S090) and filled_at is the time the monitor detected the fill (MON:997, 1010) or now_ist()
  on the fallback path (OP:2061), so order_to_fill_ms measures from local persistence to local detection, not broker timestamps.

### 7.4 update_trade_status, link_signal_trade, get_trade, get_orders_for_trade
- P3-S080 FACT: update_trade_status(trade_id, status): one transaction, UPDATE trades SET status = ?, updated_at = ? WHERE trade_id = ?
  (OM:709-716). No Python-side status validation or rowcount check (absent). The trades CHECK accepts PENDING, PENDING_FILL, OPEN,
  PARTIAL, EXITING, CLOSED, CLOSED_MANUAL, CANCELLED, FAILED, UNKNOWN_IN_FLIGHT or a value matching 'REJECTED*' (core/schema.sql:158-161);
  the terminal trigger forbids changing a terminal status (core/schema.sql:291-300). A10 callers in the entry lifecycle: OP:1065
  ("PENDING", P1), OP:1449 ("UNKNOWN_IN_FLIGHT", P2-S052), OP:2005 ("FAILED", zero-fill, P3-S035), OP:4448 (final_status of
  _handle_placement_failure, P2). INTERPRETATION: the zero-fill FAILED write raises if the trade is already terminal (caught and logged,
  OP:2009-2014).
- P3-S081 FACT: link_signal_trade(signal_id, trade_id): one transaction, UPDATE signals SET trade_id = ? WHERE signal_id = ?
  (OM:718-724); no rowcount check; caller place() OP:1028 (P1-S063). Not called by the fill or status handlers.
- P3-S082 FACT: get_trade(trade_id) returns dict(row) of SELECT * FROM trades WHERE trade_id = ? or None (OM:756-761); no exception
  handling inside. A10 entry-side callers: OP:2181 (breakeven registration, unreachable, P3-S050) and OP:2210 (smart-target registration,
  P3-S051); OP:2314 is _handle_exit_fill (A11 pointer).
- P3-S083 FACT: get_orders_for_trade(trade_id) returns SELECT * FROM orders WHERE trade_id = ? ORDER BY placed_at as dicts (OM:763-769).
  It is not called by the A10 entry-side handlers; its OP callers are retry_tgt_for_trade (OP:2698, via a store argument), _verify_exits_placed
  (OP:4249) and _cancel_oco_siblings (OP:4492) — A11 pointers.
- P3-S084 FACT (pointers, A11): record_exits_verification and close_trade (OM:508 on) are not studied here.
- P3-S085 FACT (transactions and ordering on a fill): within one OrderFilled delivery the A10 writes are, in order: (1) OrderManager orders
  row COMPLETE — in the earlier OrderStatusChanged delivery for the COMPLETE transition (P3-S011, P3-S012); (2) FundManager ledger COMMIT
  (A09, inside commit_to_used); (3) trades row OPEN (record_entry_fill transaction); (4) trades latency columns (second transaction);
  then the protective handoff (A11). Each is a separate transaction; there is no transaction spanning capital and trade row (absent).

## 8. Correlation and EXCLUDED call sites

STATUS: DONE

### 8.1 Correlation of order events to trade, signal and reservation
- P3-S086 FACT (identifier chain, in-session): signal_id -> trade_id: trades.signal_id at create_trade (P2-S082) and signals.trade_id via
  link_signal_trade (P3-S081); trade_id -> reservation_id: trades.reservation_id (P2-S082) and _FillEntry.reservation_id (P2-S060);
  broker order -> trade: orders.order_id (broker id, primary key) with orders.trade_id (P2-S084/P2-S085); event -> trade: the
  event's internal_order_id is the _fill_map key, whose value carries trade_id and reservation_id (P3-S020, P3-S024, P3-S033). The
  internal id is PlacedOrder.internal_order_id, generated per adapter place_order call as "ord_" + uuid4 hex (core/ids.py:60-66;
  broker/zerodha_adapter.py:605; A04) and passed to track() as the watch key (P2-S060). It is not stored in the database (OM:14-16).
- P3-S087 FACT: A10's handlers correlate on internal_order_id only. They do not compare event.broker_order_id, symbol, side or quantity
  with the fill-map entry or with the orders row (absent; OP:1774-1786, 1809-1833, 1942-1963, 2098-2122).
- P3-S088 FACT (stability across retries): each pass of place()'s retry loop that reaches the adapter calls place_order afresh (P2 section
  5), and each adapter call generates a new internal id (broker/zerodha_adapter.py:605). Only the EntryResult of the attempt that returns
  is put into _fill_map (OP:1588-1607). INTERPRETATION: an earlier attempt that produced a broker order but ended in an exception would
  have no fill-map entry and no watch from place(), so its events would not be correlated by A10 (P2-S092(d) records the adapter-side
  question as UNKNOWN / NOT ESTABLISHED).
- P3-S089 FACT (stability across partial fills): the same watch entry, and so the same internal_order_id, is used for every PARTIAL poll
  and the final COMPLETE or terminal event of one order (MON:883-908, 981-1012, 1022-1064; A04). A10 receives a single event at
  COMPLETE or termination carrying the cumulative quantity (P3-S023).
- P3-S090 FACT (stability across restart): after restart both the monitor and rehydrate_fill_map use the broker order id as the
  internal id (P3-S017, P3-S019); ENTRY rows are not put back into _fill_map. The trade_id and reservation_id are not recoverable from an
  event for a rehydrated ENTRY order through A10 (P3-S019).
- P3-S091 FACT (event with no matching entry): dropped silently by all three handlers, with no log, metric or alert in OrderPlacer
  (P3-S021). OrderManager's writer still runs for OrderStatusChanged (P3-S071) and matches on broker id.
- P3-S092 FACT (broker tag, pointer): the entry order's broker tag is truncate_tag_for_broker(tag or trade_id), i.e. the first 16
  characters of the trade_id when no tag is passed (P2-S038; core/ids.py:104-124). A10's fill and status handlers do not use the tag. The
  monitor's orphan cleanup docstring says the reconciler correlates crashed PENDING trades "to its broker order by tag" (MON:351-354;
  A12 pointer). INTERPRETATION: the 16-character tag keeps "trd_" plus 12 hexadecimal characters of the trade id, so it is a truncated,
  not a full, identifier.

### 8.2 EXCLUDED call sites (Rama's decision (B), 09-Dec-2026; plan section 3a)
- P3-S093 FACT (list only; not studied, not written up, nothing inferred):
  | Call site | Enclosing method (by line position) | Status |
  | orders/order_protocol_limit.py:324 clamp_exit_into_band | LimitTripleProtocol.place_exits | EXCLUDED (carve-out addendum later) |
  | orders/order_protocol_limit.py:346 clamp_exit_into_band | LimitTripleProtocol.place_exits | EXCLUDED (carve-out addendum later) |
  | orders/order_protocol_limit.py:560 clamp_exit_into_band | LimitTripleProtocol.place_tgt_only | EXCLUDED (carve-out addendum later) |
  | orders/order_placer.py:2715 calc_tgt_price | OrderPlacer.retry_tgt_for_trade | EXCLUDED (carve-out addendum later) |
  | orders/order_placer.py:2872 calc_tgt_price | OrderPlacer._place_limit_triple_exits | EXCLUDED (carve-out addendum later) |
  | orders/order_placer.py:3166 calc_tgt_price | OrderPlacer._place_co_tgt_exit | EXCLUDED (carve-out addendum later) |
  | orders/order_placer.py:3565 calc_tgt_price | OrderPlacer._retry_limit_triple_exits | EXCLUDED (carve-out addendum later) |
  _compute_tgt (order_placer.py:4387-4389, calc_tgt_price at :4389) is P1's (P1-S126). The handoff into the methods that contain
  :2872 and :3166 is recorded in section 5 (P3-S056); nothing inside them is described here.

## 9. Restart and recovery (entry side)

STATUS: DONE

- P3-S094 FACT (in-memory entry-stage state lost on restart): _fill_map (P3-S006), _timeout_recovery_queue (P1-S040, P3-S013) and the
  link from internal_order_id to trade/reservation (P3-S086) exist only in memory. rehydrate_fill_map restores only SL/TGT/EOD rows
  (P3-S017); no code restores ENTRY rows or the timeout queue (git grep: the queue's only writer is OP:1457-1463; no loader exists).
- P3-S095 FACT (durable entry-stage state available at restart): trades rows (status PENDING_FILL / PENDING / UNKNOWN_IN_FLIGHT / OPEN /
  FAILED ..., reservation_id, qty_planned, entry_target_price, sl_initial, tgt_initial; P2-S082), orders rows for entries that reached
  persistence (broker id, status as last written by OrderManager, qty_filled, avg_fill_price; P3-S074), signals.trade_id, and the A09
  ledger (fm_ledger; A09). Nothing durable records the internal_order_id or the fill-map content (OM:14-16).
- P3-S096 FACT / INTERPRETATION (entry orders still working at restart): the monitor re-watches them under the broker id (P3-S019);
  their fill, partial-termination or terminal events find no _fill_map entry and are ignored by OrderPlacer (P3-S019, P3-S021), so A10
  makes no commit_to_used, no record_entry_fill, no release and no protective handoff for them; OrderManager still updates their orders
  rows. The rehydrate docstring gives the reason for skipping ENTRY rows (P3-S018) and points to fund_manager.rehydrate_from_open_trades
  for capital; A09's commit_adopted_entry docstring says that replay covers only OPEN/PARTIAL trades and that crashed PENDING /
  UNKNOWN_IN_FLIGHT entries are recovered by the reconciler's tag-correlation pass (capital/fund_manager.py:1042-1050; A09/A12
  pointers). Which component closes the gap for a working ENTRY order whose trade row is PENDING at restart, and with what result, is
  A12's subject; at the A10 level it is not handled.
- P3-S097 FACT (startup order, call sites only): main.py runs fund_manager.rehydrate_from_open_trades (main.py:2815), later
  order_monitor.rehydrate_from_store (main.py:3952) and order_placer.rehydrate_fill_map (main.py:3955), then order_monitor.start() and
  order_reconciler.start() (main.py:3960-3961), asserts that the synchronous startup reconcile has run (main.py:3968-3971), then starts the
  signal processor (main.py:3974). A01/A12 own that sequence.
- P3-S098 FACT (timeout-queued trades): a trade queued at OP:1457-1463 is held in memory only; after restart it is a trades row with
  status UNKNOWN_IN_FLIGHT (if the best-effort status write succeeded, P2-S052) or PENDING, with no orders row from place(). Its recovery
  is the reconciler's (A12; A04 CS-08 records that the reconciler is built without the placer, so get_timeout_recovery_trades is not read in
  production wiring — inherited item, not re-examined here).
- P3-S099 UNKNOWN / NOT ESTABLISHED: whether any entry order was working at a restart in production, and what happened to it; no
  database, log or broker evidence was read.

## 10. Configuration keys read

STATUS: DONE

- P3-S100 FACT: The A10 entry-side handlers (OP:1767-2239) and the OrderManager methods in scope read no configuration file directly. The
  values they use that originate in configuration are: (a) self._smart_tgt_config.trigger_pct and .step_pct at OP:2230-2231, from
  system.smart_tgt passed at main.py:3072; committed trigger_pct 0.005 and step_pct 0.003 (config/system_config.yaml:643-644);
  SmartTgtConfig declares enabled, trigger_pct and step_pct without defaults (core/config_loader.py:1687-1689) — reached only for
  CO_PLUS_TGT (P3-S052); (b) smart_tgt.enabled (committed true, config/system_config.yaml:642) is NOT read by the registration at
  OP:2204-2208 (it is read only for the ORDER PLACED alert, OP:1749, P2-S065); the schema comment says "if False, OrderPlacer skips
  register_trade" (core/config_loader.py:1687) and the YAML comment "if false, OrderPlacer skips SmartTgt wiring"
  (config/system_config.yaml:642) — intent sources vs code, for the AUDIT; (c) strategy attributes trailing_sl_enabled,
  trailing_sl_breakeven_trigger_pct, trailing_sl_partial_lock_trigger_pct, trailing_sl_partial_lock_sl_pct are referenced at OP:2178,
  2190-2192 but unreachable (P3-S050); (d) default_order_protocol (code default "LIMIT_TRIPLE", not wired, P1-S045) decides every
  protocol branch in the handlers through fill_entry.order_protocol (P3-S029).
- P3-S101 FACT (monitor settings that trigger the B1 cancel routes; consumer is A04's monitor, listed for the entry-flow view only):
  order_monitor fill_timeout_sec (committed 60, config/system_config.yaml:194; validator >= 5, core/config_loader.py:415-428);
  partial_fill_timeout_minutes (committed 5, yaml:739); force_close_time (committed "15:15", yaml:740); entry_gate.min_pending_rr
  (committed 1.0, yaml:660; schema default 0.0, core/config_loader.py:1809); wired at main.py:3004-3011. Production-effective values:
  UNKNOWN / NOT ESTABLISHED.
- P3-S102 FACT: No configuration key controls whether A10 commits, releases, records the fill or hands off to protection; those steps
  are unconditional in the handlers (OP:1849, 1867, 1991, 2005, 2040, 2057, 2118, 2139).

## 11. Inherited items in scope

STATUS: DONE (P3 scope only; P5 makes the complete map of 140)

Rules: each item keeps its original owner, ID, classification, status and treatment (direction Revision 1, section 5). Nothing below
reclassifies, reopens or treats an item; it lists only A10-side code facts in P3 scope. Subjects are taken from the one-line findings
of doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md (algocore_system ac94171) only to locate the A10
side. Candidates were taken from the 83 IDs of P1-S106 (P1 section 7.3).

### 11.1 Additional statements made for inherited items
- P3-S103 FACT (A03 R-04 / A04 MO-04, A10 side): on a COMPLETE poll the monitor computes final_qty / final_price (MON:989-990) but passes
  the watch entry to _safe_transition without updating entry.filled_qty / entry.avg_fill_price first (MON:992), so the
  OrderStatusChanged(COMPLETE) that OrderManager writes carries the watch entry's earlier figures (MON:1322-1326: qty_filled =
  entry.filled_qty; avg None if not > 0), while the OrderFilled that A10's _handle_entry_fill records on the trade row carries final_qty /
  final_price (MON:1006-1007). INTERPRETATION: for an entry with no earlier PARTIAL poll, the orders row is written COMPLETE with
  qty_filled 0 and avg_fill_price NULL while the trades row records the fill (P3-S046, P3-S075(a)); A10 does not reconcile the two.
- P3-S104 FACT (A04 MO-26 / A01 M-08, A10 side): A10's partial and status handlers pop the fill-map entry before any step that can raise
  (OP:1810-1811, 1943-1944), and the only uncaught steps are the protective calls (P3-S059). INTERPRETATION: if the monitor re-publishes
  an OrderPartiallyTerminated after a raising first delivery (the A04 subject of MO-26), the second delivery finds no entry and is dropped
  (P3-S021), so A10 does not commit or record twice; the trade's protective handoff is then not retried by A10. For OrderFilled, the
  monitor does not re-publish after the COMPLETE transition (P3-S070), so a raising A10 handler leaves no second chance either.
- P3-S105 FACT (A04 MO-03, A10 side): the ORDER REJECTED alert body uses event.rejection_reason or the status (OP:1977); the monitor
  fills rejection_reason from entry.status_message (MON:1328-1333), whose source is the A04 subject of MO-03. INTERPRETATION: if no
  broker text reaches the monitor, the alert's "Reason:" line shows the status word ("FAILED").
- P3-S106 FACT (A04 MO-02, A10 side): A10's zero-fill decision tests event.qty_filled <= 0 only (OP:1963) and does not query the broker;
  if a fill reported on a CANCELLED or REJECTED row is not recorded by the monitor (the A04 subject of MO-02), A10 takes the zero-fill
  path (release, FAILED) for that entry.
- P3-S107 FACT (A03 R-06 / A04 MO-11, A10 side): the EOD CO-cancel marker row is inserted with leg 'EOD' and status 'OPEN'
  (orders/eod_squareoff.py:1219-1232; A12's file), a status in the rehydration query (SS:1074-1075); rehydrate_fill_map would therefore
  insert an EOD _FillEntry keyed by that synthetic order id after a restart (OP:818-833) — an exit-leg row (A11/A12 consequence; pointer).
  The marker's comment expects capital release through _on_order_status_changed (orders/eod_squareoff.py:1209-1214); A10's handler skips
  non-ENTRY legs (OP:1948-1959).

### 11.2 Items with A10-side facts in P3 scope (ID -> statements; A10 side only)
- P3-S108 FACT (mapping list):
  A01 M-08 (a failing subscriber could leave a filled order watched; the stuck watch entry for A04 and A10 to confirm) -> P3-S008,
    P3-S022, P3-S059, P3-S070, P3-S104 (A10 side: which A10 steps can raise into the publisher).
  A03 P-06 (order terminal/open sets vs the OSM; startup rehydration of non-terminal orders) -> P3-S017, P3-S033, P3-S034, P3-S073
    (A10's terminal filter includes REJECTED, which the OSM lacks; orders CHECK lacks REJECTED).
  A03 P-09 (ENTRY-leg multiplicity) -> P3-S079 (the latency read takes one ENTRY row by fetch_one, no ORDER BY).
  A03 R-01 (OrderManager documented as sole owner of trades/orders SQL) -> P3-S071 to P3-S085 (all A10 entry-lifecycle writes go through
    OrderManager).
  A03 R-04 (EventBus order-status writer overwrites fill figures with stale values) -> P3-S071, P3-S074, P3-S075, P3-S103.
  A03 R-06 (EOD CO-cancel marker row) -> P3-S107 (pointer).
  A03 R-14 (UNKNOWN: LIMIT 1 / single-row reads of a trade's ENTRY order without ORDER BY) -> P3-S079.
  A04 MO-02 (polled fill recorded only on PARTIAL/COMPLETE rows) -> P3-S106.
  A04 MO-03 (no broker rejection text leaves the monitor) -> P3-S035, P3-S105.
  A04 MO-04 (COMPLETE OrderStatusChanged built from the stale watch entry) -> P3-S011, P3-S103.
  A04 MO-11 (UNKNOWN: rehydration of earlier-day and synthetic rows) -> P3-S017, P3-S019, P3-S107.
  A04 MO-12 (cancel finalisation: last polled figures; four of six paths never publish OrderPartiallyTerminated) -> P3-S062, P3-S064.
  A04 MO-13 (failed cancel handled six ways; PARTIAL paths drop the order) -> P3-S065, P3-S066, P3-S067.
  A04 MO-14 (UNKNOWN: monitor cancels pass no variety) -> P3-S062 (A10 consequence of a failed cancel per route: P3-S065 to P3-S067);
    no A10 code passes a variety on these routes (A10 makes no cancel call in OP:1767-2239).
  A04 MO-26 (raising subscribers and the idempotent return) -> P3-S104.
  A04 CS-08 (reconciler built without the placer; the timeout queue never read) -> P3-S013, P3-S014, P3-S098.
  A05 IN-02 (token-0 rows; consumers treat token 0 differently) -> P3-S051 (smart-target registration falls back to token 0 on any
    lookup exception or no cache).
  A08 VO-12 (outcome values beside cancelled/failed/rejected trade rows) -> P3-S036, P3-S063 (A10 writes FAILED for every zero-fill
    terminal status, including system cancels), P3-S077.
  A09 FL-02 (SL-M buffer; the named release at SL-M acceptance has no caller) -> P3-S041 (A10's handlers take no capital action on
    OPEN/acceptance events; the first capital call is commit_to_used at fill or release at zero-fill termination).
  A09 FL-06 (commit_to_used single-shot; a second commit is treated as corruption) -> P3-S043, P3-S044, P3-S045.
  A09 FL-07 (fill above the reservation beyond the buffer raises after the COMMIT) -> P3-S026, P3-S044 (A10 swallows the exception and
    continues to record the fill and hand off).
  A09 LR-05 (replayed RESERVE-only record for an OPEN/PARTIAL trade) -> P3-S044, P3-S057, P3-S077 (A10 writes trades OPEN through
    record_entry_fill even when commit_to_used failed).
  A09 PD-10 (two target formulas; fill-time part) -> P3-S053 (handlers pass pre-fill tgt_initial to registration); the fill-time calc_tgt_price
    calls are EXCLUDED (P3-S093) -> "P3 carve-out addendum".
  A09 PD-06, PD-07 (clamp_exit_into_band behaviour; whether callers read placeable) -> "P3 carve-out addendum" (P3-S093); nothing recorded
    here.
  A01 C36a / A02 K-28 (smart_tgt.enabled) -> P3-S051, P3-S052, P3-S100 (registration does not test enabled; not reached at the baseline
    protocol). These two IDs are mapped by P1 (P1-S105); P3 adds the handler side.
  A02 T-14 / A07 XS-19 (order_protocol) -> P3-S029, P3-S052, P3-S100(d) (handler branches follow place()'s default protocol). Mapped by
    P1/P2; P3 adds the handler side.
- P3-S109 FACT (items of P1-S106 judged outside P3 scope on this static read, for P5 to place): A01 M-07, M-28, M-31, M-44; A03 H-02,
  H-10 (P2), Q-06, Q-24; A04 CL-17, OA-04, OA-07, OA-08, OA-16, OA-17, OA-22, RD-28, CS-07 (P2), CS-10, RL-01, RL-04, RL-16, PR-08,
  PR-09 (P2), PR-10, PR-11, CG-02, CG-05, CG-06, CG-07, CG-12; A05 LF-13, LF-17, IN-06, IN-07, IR-01, DC-08, DC-09, XC-06; A06 WA-06,
  WA-07, PQ-02, EV-07; A07 RP-16, XS-17; A09 PD-02, PD-05, PS-01, PS-06, RE-03 (P2), RE-07, RE-10, RE-12, RE-28, FL-09, FL-10, FL-11,
  FL-16, FL-27, LR-07 (P2), GA-02. This is a writer's scoping note, not a determination.
- P3-S110 FACT (count check against P1-S106's 83 IDs): 11.2 maps 23 of them (A01 M-08; A03 P-06, P-09, R-01, R-04, R-06, R-14; A04
  MO-02, MO-03, MO-04, MO-11, MO-12, MO-13, MO-14, MO-26; A05 IN-02; A08 VO-12; A09 FL-02, FL-06, FL-07, LR-05, PD-06, PD-07) and P3-S109
  lists the other 60 (A01 4, A03 4, A04 22, A05 8, A06 4, A07 2, A09 16); 23 + 60 = 83. 11.2 also adds the handler side of six IDs that
  P1 mapped (A04 CS-08, A09 PD-10, A01 C36a, A02 K-28, A02 T-14, A07 XS-19). P5 verifies the complete map of 140.

## 12. UNKNOWNs and points for the AUDIT

STATUS: DONE (no ISSUE / MATCH classification)

### 12.1 UNKNOWN / NOT ESTABLISHED
- P3-S111 UNKNOWN / NOT ESTABLISHED: every runtime question in this part: how many entries were partly filled, cancelled by each B1
  route, rejected, or filled; whether any event was dropped for lack of a fill-map entry (no log exists for that case, P3-S021); whether
  any commit_to_used failure, hard_kill, record_entry_fill failure or protective-handoff exception occurred; whether the fallback partial
  path (P3-S038) ever ran; whether the PARTIAL FILL alert ever reached the notifier (P3-S030). No database, log, broker or VM evidence was
  read.
- P3-S112 UNKNOWN / NOT ESTABLISHED: the real thread interleaving of event deliveries (poll thread, shutdown thread; P3-S043, P3-S068)
  and whether two deliveries for one order ever overlapped.
- P3-S113 UNKNOWN / NOT ESTABLISHED: whether broker-reported fill quantity/price ever differed from what the monitor published (fallback to
  requested qty / expected price, P3-S011; stale cancel-time figures, P3-S064; stale COMPLETE snapshot, P3-S103).
- P3-S114 UNKNOWN / NOT ESTABLISHED: production-effective configuration (smart_tgt, monitor timeouts, min_pending_rr) and the protocol in
  effect (P3-S100, P3-S101).

### 12.2 Points for the AUDIT (facts to compare with intent; not findings)
- P3-S115 OPEN QUESTION: idempotency claims vs code: the docstrings say the three handlers "cannot double-process" (OP:1806-1807,
  1935-1936), but _on_order_filled does a get and _handle_entry_fill pops in a later lock section (P3-S043); duplicate prevention for
  OrderFilled therefore rests on the monitor's OSM (A04). Compare with OP8 ("must be thread-safe", OP:1772) and with FL-06's second-commit
  hard_kill (P3-S045).
- P3-S116 OPEN QUESTION: post-restart entry events are dropped silently (P3-S019, P3-S096): the rehydrate docstring explains the choice
  for capital (P3-S018), but no A10 code records, alerts or hands off such an event; compare with the intent sources that the reconciler
  is the backstop (OP:2094-2096; MON:395-398) — A12 subject for the remedy side.
- P3-S117 OPEN QUESTION: events with no fill-map entry are dropped without a log (P3-S021, P3-S091).
- P3-S118 OPEN QUESTION: trade status vocabulary at the entry stage: A10 writes FAILED for every zero-fill termination (rejection, cancel,
  expiry, system cancels; P3-S036, P3-S063) and OPEN for a partial termination (P3-S027), although the trades CHECK offers CANCELLED,
  REJECTED* and PARTIAL; the trade stays PENDING while the entry is working or partly filled (P3-S023, P3-S041).
- P3-S119 OPEN QUESTION: failure continuation: after a commit_to_used failure (which fires hard_kill per A09's contract) the handlers still
  record the fill, hand off to protection and register managers (P3-S026, P3-S044); after a record_entry_fill failure they still hand off
  (P3-S057). Compare with OP-NS2 ("commit-first so capital accounting matches broker truth even if exits placement raises", OP:121-124)
  and the BL-4 comment (OP:2129-2135). How hard_kill interacts with the subsequent protective placement is A13/A11's subject.
- P3-S120 OPEN QUESTION: the R5 cancel-failure path makes A10 release the reservation, mark the trade FAILED and send "ORDER REJECTED ...
  Broker rejected entry order after placement" for an order whose cancel failed and which may still be live (P3-S065).
- P3-S121 OPEN QUESTION: R3/R4 cancel failure leaves a stale fill-map entry, a held reservation, a PENDING trade and an unprotected partial
  position with no further A10 event (P3-S066).
- P3-S122 OPEN QUESTION: the PARTIAL FILL alert call omits the required severity argument (P3-S030) and its body asserts "SL placed" and
  "unfilled portion cancelled" independent of outcome.
- P3-S123 OPEN QUESTION: unknown order_protocol values get no protective handoff and no log on all three paths (P3-S029, P3-S060).
- P3-S124 OPEN QUESTION: the breakeven registration is unreachable twice over (P3-S050) and the smart-target registration ignores
  smart_tgt.enabled while the schema and YAML comments say OrderPlacer skips it when disabled (P3-S051, P3-S100(b)); at the baseline
  protocol neither runs (P3-S052).
- P3-S125 OPEN QUESTION: orders row vs trades row on fills: the orders row can be COMPLETE with qty_filled 0 / NULL price while the trades
  row records the fill (P3-S103); update_order_status overwrites figures without a status guard (P3-S075); orders CHECK lacks REJECTED
  while A10 expects it (P3-S073, P3-S034).
- P3-S126 OPEN QUESTION: record_entry_fill has no status guard (OPEN from any non-terminal status, including UNKNOWN_IN_FLIGHT and EXITING)
  and its OMgr4 "one transaction" text vs the second latency transaction (P3-S077, P3-S078); latency measures local persistence to local
  detection (P3-S079).
- P3-S127 OPEN QUESTION: stale or conflicting intent texts met in this part: the FIX-068 queue comment (internal_order_ids; "3 cycles
  (45s)", P3-S013); the FIX-028 docstring's "retry up to 4 times ... soft_kill" (P3-S032); the leg-taxonomy EOD note (P3-S003); the
  rehydrate docstring's "broker-order-id-keyed _fill_map" while in-session keys are internal ids (OP:779-780 vs OP:1588-1607); the EOD
  marker comment's capital-release expectation (P3-S107).
- P3-S128 OPEN QUESTION: the fallback partial path passes avg_fill_price 0.0 into commit, record and the protective call when the event
  carries None (P3-S039), and every cancel-time partial figure is the monitor's last poll (P3-S064).

## 13. Boundary pointers (A04, A09, A11, A12, A13)

STATUS: DONE

- P3-S129 FACT (A04): broker/order_monitor.py publishers MON:1000, 1038, 1334; status mapping MON:770-790; cancel routes MON:554, 831, 922,
  960, 1107, 1192; rehydrate_from_store MON:386-480 and _cleanup_orphaned_pending_trades MON:340-385; _fire_orphan MON:871-875; poll-cycle
  exception handling MON:623-630; OSM broker/order_state_machine.py. Only their interface and entry-side consequences are recorded here.
  The paper-synthesis OrderFilled at broker/zerodha_adapter.py:2394 is outside the live-only scope (pointer).
- P3-S130 FACT (A09): call sites only: FundManager.commit_to_used at OP:1849, 2040, 2118 (inputs reservation_id, fill price, fill qty;
  result unread; exceptions swallowed); FundManager.release at OP:1991 (inputs reservation_id, reason f"entry_{status}_zero_fill"; bool
  unread); fund_manager.rehydrate_from_open_trades (main.py:2815) and commit_adopted_entry (capital/fund_manager.py:1052) as recovery
  pointers. A09 owns their semantics; no formula is re-audited. The fill-time calc_tgt_price and clamp_exit_into_band calls are EXCLUDED
  (P3-S093).
- P3-S131 FACT (A11, pointers only): _place_limit_triple_exits (OP:2825) and _place_co_tgt_exit (OP:3128) and everything they call;
  _handle_exit_fill (OP:2275, routed at OP:1786); exit-leg skips in the partial and status handlers (OP:1818-1829, 1948-1959) and their
  consequence for exit legs; BreakevenManager.register_trade and SmartTgtManager.register_trade internals (orders/breakeven_manager.py:116,
  orders/smart_tgt_manager.py:237); OrderManager.record_exits_verification and close_trade; retry_tgt_for_trade, _verify_exits_placed and
  _cancel_oco_siblings as get_orders_for_trade callers (P3-S083).
- P3-S132 FACT (A12, pointers only): orders/order_reconciler.py:4179 (timeout-queue read) and :4593 (update_order_status caller); the
  reconciler's in-flight/tag-correlation recovery of PENDING / UNKNOWN_IN_FLIGHT entries (MON:351-357; capital/fund_manager.py:1042-1050);
  eod_squareoff pending-entry cancels and the EOD CO-cancel marker row (orders/eod_squareoff.py:1209-1232).
- P3-S133 FACT (A13, pointers only): kill_switch.hard_kill fired inside commit_to_used on failure (capital/fund_manager.py:1020-1034), as
  relied on by the A10 comments (OP:1863, 2129-2135); soft_kill via the monitor's on_orphan and on_force_close callbacks (main.py:694-701,
  825-829). A10's handlers make no kill-switch call and check no kill-switch state (P3-S054).
- P3-S134 FACT (A01/A03): EventBus semantics (EV:241-345) and main.py wiring/startup order (main.py:2973-2979, 3046-3087, 3952-3976) are
  recorded as interfaces only; schema names and constraints (core/schema.sql:158-161, 291-300, 343-346) and the rehydration query
  (SS:1041-1078) are A03's.
