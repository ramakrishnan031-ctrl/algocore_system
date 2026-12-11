EDITS = [
('''  (SS L67, L70-74, L1650 with L1654, L1676 with L1679), and now is tz-aware (TRM L282), so L257 subtracts two aware
  datetimes. A naive stored value would raise TypeError at L257, which nothing in _run_once_locked catches; the cycle
  would end through _loop's handler (L134-135).''','''  (SS L67, L70-74, L1650 with L1654, L1676 with L1680), and now is tz-aware (TRM L282), so L257 subtracts two aware
  datetimes. INTERPRETATION (Python datetime semantics): a naive stored value would raise TypeError at L257, which
  nothing in _run_once_locked catches; the cycle would end through _loop's handler (L134-135).'''),
('''the texts state "30/60/120/240/480" (TRM L26-27; CL
  L1938; SYS L490).''','''the texts state "30/60/120/240/480" (TRM L26-27; CL
  L1934 (docstring) and L1940 (comment); SYS L490).'''),
('''  title, body, source_module="tgt_retry_manager") on the manager thread, inside the cycle, and logs any exception as
  ERROR "tgt_retry_manager.notify_failed" and swallows it. Notifications are sent for "placed" (INFO, L336), "gave up"
  (WARNING, L366), "crash-looping" (CRITICAL, L204) and "recovered" (INFO, L151); none for a single failed attempt''','''  title, body, source_module="tgt_retry_manager") on the manager thread and logs any exception as ERROR
  "tgt_retry_manager.notify_failed" and swallows it. Notifications are sent for "placed" (INFO, L336) and "gave up"
  (WARNING, L366) inside _run_once_locked under _cycle_lock, and for "crash-looping" (CRITICAL, L204) and "recovered"
  (INFO, L151) from _loop's _record_cycle_failure / _record_cycle_success (TRM L135, L137), after run_once has released
  the cycle lock (L264-267); all four on the manager thread; none for a single failed attempt'''),
('''The helper accepts "BUY" or "SELL" as direction (orders/price_math.py L321;''','''The helper accepts "BUY" or "SELL" as direction (orders/price_math.py L326, applied through
  _is_long(direction) at L333;''', 1),
('''A double registration would make the consumer call the method twice for each tick batch, one
  call after the other on the consumer thread (data/live_feed.py L593-605); the second call finds the entries already
  deleted by the first (OP L3485), so one batch fires each entry at most once.''','''A double registration would make the consumer call the method twice for each tick batch, one
  call after the other on the consumer thread (data/live_feed.py L593-605; the feed calls each registered callback in
  turn with the same batch, L602-606), and the first call runs its collected retries before it returns (OP
  L3488-3489). The second call finds the entries already deleted by the first (OP L3485), except an entry whose retry
  failed again with an LTP-validation error at retry_count < 3, which is put back in the map at once (OP L3590-3595);
  the second call, on the same batch, maps and fires it again (L3448-3489). One batch can therefore fire such an entry
  twice, using two of its three attempts; "at most once" holds only for entries that are not re-queued. Whether a
  double registration occurred is UNKNOWN / NOT ESTABLISHED.'''),
('''FEE routes a LIMIT_TRIPLE request to LIM.place_exits (FEE
  L178-179, L205-211) unless its DELIVERY gate takes it (FEE L150-175; P5).''','''FEE routes a LIMIT_TRIPLE request to LIM.place_exits (FEE
  L179-180, L205-211) unless its DELIVERY gate takes it (FEE L151-177, comment L146-150; P5).'''),
('''`spec.price if spec.price > 0 else None` for each row (OM L387); for None this comparison raises TypeError in Python 3.''','''`spec.price if spec.price > 0 else None` for each row (OM L387); INTERPRETATION (Python semantics): for None this
  comparison raises TypeError in Python 3.''', 1),
('''own methods of the same name (KS L1521; orders/structure_exit_manager.py L349, P4), not studied here.''','''own methods of a similar name (KS L1521, _mark_trade_exiting; orders/structure_exit_manager.py L349, _mark_exiting,
  P4), not studied here.''', 1),
]
