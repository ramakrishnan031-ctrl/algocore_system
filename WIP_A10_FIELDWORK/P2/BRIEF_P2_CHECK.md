# A10 P2 CHECKER (read tools/BRIEF_COMMON.md, then tools/BRIEF_CHECK_COMMON.md)
Draft: /home/claude/a10_fieldwork/P2/A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md (P2-S001 to P2-S144). Writer brief:
P2/BRIEF_P2.md.
Writer's open points to check:
1. Spot-check line numbers throughout (the writer corrected four in its final pass: schema.sql 316 and 320-322,
   order_manager 712, exceptions 262-268).
2. S054: ValueError and RateLimitAbortedError leave place() with no failure handling (trade PENDING, reservation kept, no
   cancel): confirm which exceptions place() catches and the resulting state.
3. Retries (429 up to 3 more; 16388 once; shared budget; same tag): confirm; and the comments at order_placer.py
   L1307-1309 and L1467-1471 against what the protocols actually do.
4. The 16388 branch reachability (adapter's kite_status_code; A04 OA-04): confirm the facts are stated as an OPEN QUESTION
   without studying the adapter's internals beyond its signature/docstring/raised exceptions.
5. S092-S093: the write order and each path where a broker order can exist without a local row: confirm line by line.
6. The entry orders row (price/trigger NULL, order_type "LIMIT" for MARKET retest, leg "ENTRY", product source,
   placed_at): confirm.
7. S079: the one-argument call self._cancel_broker_orders(ids) at order_placer.py:3267 inside _place_co_tgt_exit: confirm
   the call and the signature only (A11 pointer; do not investigate further).
8. S021: line drift ":949" vs L961 (HISTORICAL): confirm.
9. order_placer.py:3929 (_emergency_market_exit) and _cancel_oco_siblings exit-only: confirm the enclosing methods/callers.
