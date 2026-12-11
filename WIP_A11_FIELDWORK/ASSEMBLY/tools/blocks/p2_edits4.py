EDITS = [
('''  L3960 (after the emergency order was accepted) (grep of OP). The kill switch has its own method of the same name (KS L1521); the structure-exit manager's method is
  _mark_exiting (orders/structure_exit_manager.py L349, P4); neither is studied here.''','''  L3960 (after the emergency order was accepted) (grep of OP). The kill switch has its own method of the same name
  (KS L1521); the structure-exit manager's method is _mark_exiting (orders/structure_exit_manager.py L349, P4); neither
  is studied here.'''),
('''For a symbol with rows in more than one product (for example a CNC holding row and
  this trade's MIS row)''','''For a symbol with rows in more than one product (for example a row of another product
  (for example a CNC row) and this trade's MIS row)''', 1),
('''  The adapter's own live read logs call_start (ZA L1224-1227) and raises a translated broker exception or, from the rate
  limiter acquire outside the try (ZA L1266), RateLimitAbortedError (broker/rate_limiter.py L236-244); both are caught by
  the helper's bare except (position_helpers L43).''','''  The adapter's own live read logs call_start (ZA L1224-1227) and raises a translated broker exception or, from the rate
  limiter acquire outside the try (ZA L1266), RateLimitAbortedError (broker/rate_limiter.py L236-244) or
  BrokerRateLimitError on a capacity or wait timeout (broker/rate_limiter.py L190-199, L214-223; P2-M05); errors from
  parsing a malformed payload after the try (ZA L1277-1288, after the try at L1268-1271: a "net" value that is not
  iterable, a row that is not a dict, a non-numeric quantity or average price) also arise; all are caught by the
  helper's `except Exception:` (position_helpers L43).'''),
('''In the other direction, an empty or
  malformed positions payload (ZA L1276-1277) is read as a confirmed flat (net 0, L68), and the method skips its order
  (P2-S142) although a position may exist.''','''In the other direction, only some malformed payloads are read
  as a confirmed flat (net 0, position_helpers L68): a payload that is not a dict or has no "net" key (ZA L1277), an
  empty "net" list, and rows with no quantity (int(0), filtered at ZA L1287) or no matching tradingsymbol
  (position_helpers L39-41); the method then skips its order (P2-S142; OP L3889-3895) although a position may exist.
  Other malformed payloads (a "net" value that is None or not iterable, a row that is not a dict, a non-numeric
  quantity or average price) raise at ZA L1277-1288 and give the fallback (position_helpers L43-45; the order is
  placed).'''),
]
