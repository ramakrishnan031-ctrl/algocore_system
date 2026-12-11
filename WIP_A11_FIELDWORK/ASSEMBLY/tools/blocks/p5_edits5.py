EDITS = [
('''through OP's synchronous OrderFilled subscription (OP L693) and the protective
  call chain (P1-S023; P5-S014); (c) the exit retry's placement: the live feed's single tick-consumer thread
  (data/live_feed.py L526-535; P2-S094);''','''through OP's synchronous OrderFilled subscription (OP L693) and the protective
  call chain (P1-S023; P5-S014); `_place_limit_triple_exits` (the GTT route) has two more callers, OP's
  OrderPartiallyTerminated handler (subscription OP L697, L1788 -> L1882) and its OrderStatusChanged fallback when
  `qty_filled > 0` (subscription OP L700, L1914 -> L2032-2072), whose events the order monitor publishes on
  "order-monitor" (broker/order_monitor.py L1038 in `_handle_terminal`; L1334 in `_safe_transition`); and a
  main-thread path at shutdown: main.py L4249-4252 `_shutdown` -> main.py L1768 `order_monitor.cancel_all_entry_orders()`
  -> broker/order_monitor.py L564 `_safe_transition(..., "CANCELLED", entry=entry)` -> broker/order_monitor.py L1334
  OrderStatusChanged carrying `qty_filled=entry.filled_qty` -> OP L2032-2072 -> the GTT route, for a partly filled
  DELIVERY LIMIT_TRIPLE entry still watched (reachability conditional; P5-M05); (c) the exit retry's placement: the
  live feed's tick-consumer thread, created at data/live_feed.py L142-147 ("live-feed-consumer") and restarted at
  L648-653 ("live-feed-consumer-restarted"); callbacks run at L602-606 inside a try/except (L605-618) that logs
  CRITICAL and does not re-raise; the chain is OP L2912 `_add_to_exit_retry` -> L3408
  `register_callback(self._on_ltp_tick_for_retry)` -> L3431 -> L3488-3489 `_retry_limit_triple_exits`
  (data/live_feed.py L526-535 is `_consume_ticks`' docstring; P2-S094);'''),
('''(e) the monitor's in-hours
  passes, the recreate they call and the adoption prepass: the reconciler's daemon thread "order_reconciler_poll"
  (ORC L446-451, L660-707);''','''(e) the monitor's in-hours
  passes, the recreate they call and the adoption prepass: the reconciler's daemon thread "order_reconciler_poll"
  (ORC L446-451, L660-707); the adoption prepass also runs twice on the main thread at start-up (main.py L3880; ORC
  L442 inside `start()`, called from main.py L3961; P5-M04);'''),
('''every broker read or write of P5 code acquires the rate limiter
  inside the adapter (broker/zerodha_adapter.py L739, L787, L939, L957, L986, L1266, L1757, L1844) and every alert goes
  through the notifier on the calling thread (CGM L746-748), so a pass''','''in Live, every broker read or write of P5 code acquires the rate
  limiter inside the adapter (broker/zerodha_adapter.py L739, L787, L939, L957, L986, L1266, L1757, L1844) and every
  alert goes through the notifier on the calling thread (CGM L746-748 -> `TelegramNotifier.send`, object built at
  main.py L2628 and passed at main.py L3115; alerts/telegram_notifier.py L348-396, an HTTP post with a timeout at L707,
  no queue or thread in that module; it returns at L374-382 when Telegram is disabled), so a pass'''),
('''a failed persist leaves a broker GTT that only the
  adoption prepass can bind (P5-S029, P5-S078).''','''a failed persist leaves the cache entry set, because CG
  L140-141 runs before `_persist_state` (CG L145): a later place_for_fill for the same trade in the same process takes
  the modify branch (CG L124, L131-133), and `_persist_state(modified=True)` falls back to an INSERT when the UPDATE
  matches no row (CG L202-216), which binds the GTT unless that insert fails again (e.g. a non-numeric id, P5-S029);
  only after a restart (cache rebuilt from rows only, CG L174-185) is the adoption prepass the sole binder (P5-S078).'''),
]
