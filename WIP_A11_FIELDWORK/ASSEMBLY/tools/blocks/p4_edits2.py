EDITS = [
('''At the baseline the last two match (smart_tgt_manager.py L869-879; breakeven_manager.py L104-112), but
  kill_switch.py L956-981 lie in the kill-state persistence and breakeven_manager.py L382-398 in a notifier error path;
  the kill switch's EXITING mark and resting-exit cancel are at KS L1521 and L1598 (P2-S133 as checked). These are stale
  line references.''','''At the baseline the last two match (smart_tgt_manager.py L869-879; breakeven_manager.py L104-112), but
  kill_switch.py L956-981 lie in the kill-state persistence (`_persist_state`'s kill-state write, KS L959-1002), and of
  breakeven_manager.py L382-398, L379-385 is a notifier error path while L387-398 open `_get_sl_broker_order_id`
  (docstring to L404), whose SL query with the same four-status exclusion is at L406-412, so the L73 reference is about
  10-25 lines off, not unrelated; the kill switch's EXITING mark and resting-exit cancel are at KS L1521 and L1598
  (P2-S133 as checked). These are stale line references. The kill switch's cancel helper conditions its CANCELLED write
  on a non-terminal status (KS L1642-1651, "M-C8"), which SEM's "mirror" (L367, L398-402) does not (P4-M02).'''),
('''(threading L136; Any, Dict, Optional in signatures; truncate_tag_for_broker L453;''','''(threading L136; Any, Dict, Optional in signatures; truncate_tag_for_broker L452;''', 1),
('''the tag "STRUCT_EXIT"
  (SEM L453)''','''the tag "STRUCT_EXIT"
  (SEM L452)'''),
('''  (zone_cache.py L51-56); the same holds whenever a set has outlived the TTL (P4-S024).''','''  (sr_detector/zone_cache.py L51-56); the same holds whenever a set has outlived the TTL (P4-S024).'''),
('''Invalid values in the structure exit: a NaN candle close or band makes every comparison
  False, so no break and no trail (L288-295, L540-543); a NaN''','''Invalid values in the structure exit: a NaN band is never selected (L266, L273), so no
  break and no trail; a NaN candle close prevents a break (L288-295) but does not stop the trail: the zone is selected
  on the candle's high (LONG) or low (SHORT) (L214-215), the proposal and the only-tighten test use the band and the
  stored stop (L526-543), and only a failed or non-positive quote makes the LTP fall back to the close (L548,
  L634-645), a NaN for which both wrong-side tests are False (Python float semantics: INTERPRETATION), so the modify is
  sent (L549-571); a NaN'''),
('''  AP-41 SEM's "mirror" references to kill_switch.py L956-981 and breakeven_manager.py L382-398 (SEM L73-74, L350,
  L367) -> P4-S150;''','''  AP-41 SEM's "mirror" references to kill_switch.py L956-1017 and breakeven_manager.py L382-398 (SEM L73-74, L350,
  L367) -> P4-S150;'''),
]
