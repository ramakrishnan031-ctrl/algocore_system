EDITS = [
('''"ANCHOR_ONLY") is a field of the analysis object (models.py L169-175, L207), which the manager never reads.''','''"ANCHOR_ONLY") is a field of the analysis object (sr_detector/models.py L169-175, L207), which the manager never
  reads.''', 1),
('''So the limiter's BrokerRateLimitError and RateLimitAbortedError (broker/
  rate_limiter.py L191, L215, L239;''','''So the limiter's BrokerRateLimitError and RateLimitAbortedError
  (broker/rate_limiter.py L191, L215, L239;'''),
('''  broker id (OP L815-824; FH-37, cited); never by the structure exit (P4-S050) or the EOD square-off (OP L403-404).''','''  broker id (OP L815-824; FH-37, cited); never by the structure exit (P4-S050) or the EOD square-off (OP L403-404).
  OP.place's SL and TGT blocks also write it (OP L1624-1631, L1653-1656; ledger row FH-38, cited only; P4-M03).'''),
('''  finds only trade-status tests and an entry alert title: OM L661, OP L1907, L2680, L3524, SEM L230).''','''  finds only trade-status tests and an entry alert title: OM L661, OP L1907, L2680, L3524, SEM L230; the comment sites
  OP L2672 and L3959 also match).'''),
('''its watch entry and publishes OrderStatusChanged(PARTIAL) when the state changes (MON L895-908);''','''its watch entry and publishes OrderStatusChanged(PARTIAL) on every poll that reads PARTIAL, since PARTIAL -> PARTIAL
  is an allowed transition (broker/order_state_machine.py L104; MON L895-908, L1334-1342);''', 1),
('''OM writes the orders
  row PARTIAL with that quantity (P4-S085);''','''OM writes (and rewrites)
  the orders row PARTIAL with that quantity each time (P4-S085);'''),
]
