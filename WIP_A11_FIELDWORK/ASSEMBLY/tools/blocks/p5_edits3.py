EDITS = [
('''INTERPRETATION: on the GTT route
  the SL-row guard at OP L3536 never diverts, because the GTT route writes no SL orders row (P5-S041); for a
  DELIVERY trade''','''INTERPRETATION: the GTT route
  writes no SL orders row (P5-S041), but SL orders rows have other writers, for example A12's G5b recovery SL
  (`_g5b_crash_recovery_sl` ORC L3159; `insert_order` with leg "SL", ORC L3339-3342; called at ORC L1003 and L3583);
  a DELIVERY trade waiting in the retry queue has no ACTIVE gtt_state row, so it is not in the reconciler's delivery
  exclusion (ORC L865-870, L978-981), and G5b skips only fills younger than 10 s (ORC L174, L3225); OP L3532-3533's
  own comment names "a G5b recovery SL placed while this retry waited for a tick". So the SL-row guard at OP L3536
  diverts a DELIVERY trade only if another writer has placed an SL row for it; whether A12's G5b fires for such a
  trade, and with which product, is A12's (pointer; the writer's SQ-1, P5-S121). For a DELIVERY trade'''),
('''an empty holdings-and-positions answer while the GTTs are listed
  would send every ACTIVE row to rung 4: an active GTT would be deleted at the broker and the trade finalised as
  "GTT_EXIT" (CGM L519-526); an empty GTT list with the holdings intact would send every row to rung 5 and place a
  second GTT while the first may still stand at the broker (CGM L531-534; section 6).''','''an empty holdings-and-positions answer while the GTTs are listed:
  rows flagged `needs_review` stand down (CGM L495-496) and rows of an M2 trade are skipped (CGM L144-146); of the
  others, a triggered GTT goes to rung 1 and an active, absent or other-status GTT to rung 4, so every such row is
  finalised as "GTT_EXIT", and only the active ones are first deleted at the broker (CGM L504-506, L519-528). An empty
  GTT list with the holdings intact: only rows whose `held` equals the row's qty reach rung 5, and only in hours
  recreate (a second GTT if the first still stands at the broker); out of hours they are queued (CGM L531-539); a row
  whose `held` differs goes to rung 3 with no delete (no GTT present) and is latched (CGM L515-516, L652-666; section
  6).'''),
('''transaction type likewise (CGM L270-273); TypeError, ValueError or AttributeError give None (CGM L274-275), as do an
  empty side or a quantity <= 0 (CGM L276-277).''','''transaction type likewise (CGM L270-273); inside the try (CGM L267-275), TypeError, ValueError or AttributeError
  give None (CGM L274-275), as do an empty side or a quantity <= 0 (CGM L276-277). The reads at CGM L261-266 lie
  outside that try: a truthy `condition` that is not a dict raises AttributeError at `cond.get` (CGM L262), and a
  truthy non-sized `trigger_values` or `orders` raises TypeError at `len()` (CGM L265) (the exception classes are
  INTERPRETATION, Python semantics); these escape `_reconstruct_from_broker_gtt` and `adopt_orphan_gtts` (no try at CGM
  L193) to ORC L706-707 (ERROR log), and the remaining GTTs of that prepass are not examined. The orphan sweep's
  `_forensic_log_gtt` has the same unguarded shape read (CGM L738), reached from CGM L343 and L349 inside `reconcile`
  with no try (P5-M03).'''),
]
