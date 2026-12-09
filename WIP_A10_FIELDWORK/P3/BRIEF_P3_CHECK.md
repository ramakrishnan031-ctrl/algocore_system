# A10 P3 CHECKER (read tools/BRIEF_COMMON.md, then tools/BRIEF_CHECK_COMMON.md)
Drafts to check (both, statement by statement):
- /home/claude/a10_fieldwork/P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md (P3-S001 to P3-S134; writer brief P3/BRIEF_P3.md)
- /home/claude/a10_fieldwork/P3/A10_P3_CARVEOUT_ADDENDUM.md (P3A-S001 to P3A-S021, written by Claude under plan section
  3a). For the addendum, also check that it stays inside the carve-out: only inputs passed, result returned, how the caller
  uses it (including `placeable`), and the caller sequence/handoff at the seven listed calls; anything describing the
  protective-leg implementation, protocol internals or retry implementation is OUT OF SCOPE (A11), and anything
  re-auditing the clamp/target formulas is OUT OF SCOPE (A09).
Write /home/claude/a10_fieldwork/P3/A10_P3_CHECK.md (sections A to E; give the addendum its own sub-table in A).
Writer's open points to check:
1. S019, S096: after a restart the monitor re-watches working ENTRY orders but rehydrate_fill_map does not restore ENTRY
   rows, so their events are dropped silently: confirm from rehydrate_fill_map L773-839, main.py L3955 and the monitor's
   restart path (A04's file: interface only).
2. S043, S045: _on_order_filled reads the fill-map entry without removing it; _handle_entry_fill pops it in a separate
   lock section; the no-double-processing claim rests on the monitor: confirm the lines and the lock sections.
3. S002, S050: breakeven registration unreachable (_FillEntry has no strategy_obj; main.py does not pass
   breakeven_manager): confirm both.
4. S051-S052: smart-target registration ignores smart_tgt.enabled; not reached at LIMIT_TRIPLE: confirm.
5. S030: the PARTIAL FILL alert call omits a required severity argument (TypeError with the TelegramNotifier): confirm the
   notifier's signature (A14's file: signature only).
6. S065, S066, S039, S064 (B1 cancel routes): confirm each route's event to A10 and the resulting states; B1 limits apply.
7. S036, S027, S023, S034, S073: trade status words and the absence of REJECTED: confirm against the code and schema CHECK.
8. S103: orders row vs trades row on a full fill (stale watch-entry figures): confirm.
9. S077: record_entry_fill sets OPEN from any non-terminal status; the trigger raises from a terminal one and A10 swallows
   it: confirm.
10. S012: subscriber order of OrderStatusChanged inferred from construction order: confirm or label INTERPRETATION.
11. S108-S110: inherited-item scoping (23 of P1's 83 to P3, 60 to P5; six handler sides added): confirm IDs and subjects.
