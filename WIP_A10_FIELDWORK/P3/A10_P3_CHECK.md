# A10 P3 CHECK — checker verdicts on the P3 draft and the carve-out addendum

Draft checked: /home/claude/a10_fieldwork/P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md
SHA-256 at start: bf53f83fe6e3307ff775f6475263a80460c487fa0c9d1ac412e4bec054e70727
Addendum checked: /home/claude/a10_fieldwork/P3/A10_P3_CARVEOUT_ADDENDUM.md
SHA-256 at start: 72a4aaf776ebe7b4b81bb852b933f702685045612693e44d6bd2d1fad1393712
Baseline: legacy trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main @ ac941714a5b32bc8b991731e3c9097c69e6ce814
Check started: 09-Dec-2026 13:53 IST (checker helper; static reading only; no legacy file run, imported or tested; no endpoint contacted)
Abbreviations as in the draft: OP = orders/order_placer.py; OM = orders/order_manager.py; MON = broker/order_monitor.py; EV = core/events.py; SS = core/state_store.py; OSM = broker/order_state_machine.py; FM = capital/fund_manager.py; OPL = orders/order_protocol_limit.py.

## A. Verdict table
### A1. P3 draft (P3-S001 to P3-S134)
STATUS: IN PROGRESS (S001-S025 done)

| Statement | Verdict | Note |
|---|---|---|
| P3-S001 | CONFIRMED | __slots__ OP:498-503; constructor OP:505-519 (7 required, 5 defaulted); only check `leg not in _VALID_LEGS` OP:520-524. |
| P3-S002 | CORRECTED (minor, parenthesis only) | Core FACT confirmed: no `strategy_obj` slot; no assignment of `strategy_obj` on a _FillEntry anywhere. The parenthesis "the other hits are allocation/models.py:25 and allocation/portfolio_allocator.py:73-86" is incomplete: non-test `git grep strategy_obj -- '*.py'` also hits OP:2177-2183 (the reads themselves), signals/signal_processor.py (a local variable, e.g. :948-1002, :1184, :1459) and scripts/replay_signals.py:97-159. None is an attribute assignment on a _FillEntry. |
| P3-S003 | CONFIRMED | Docstring OP:480-496; leg taxonomy comment OP:383-395 (the comment block sits at OP:383-395, not 394-405; the quoted text is exact). Label intent source correct. |
| P3-S004 | CONFIRMED | Insert OP:1588-1607 keyed by result.entry_internal_id; condition also requires result.entry_broker_order_id truthy (OP:1588). tgt_risk_reward `or 0.0` OP:1606. |
| P3-S005 | CONFIRMED | Field uses verified OP:1767-2239. qty is also read in the zero-fill log (OP:1970); still no arithmetic use. Note: the PARTIAL FILL alert uses event.symbol (OP:1902, 1907), not fill_entry.symbol. |
| P3-S006 | CONFIRMED | OP:645-647. |
| P3-S007 | CONFIRMED | All accesses verified with lock. Completeness note: outside the entry-side scope, orders/order_reconciler.py:3447-3464 reads op._fill_map (private attribute, under _fill_map_lock via getattr) — see MISSED P3-M04 (A12 pointer). |
| P3-S008 | CONFIRMED | OP:693, 697, 700; EV:268-298 (default async_dispatch False), EV:300-345. |
| P3-S009 | CONFIRMED | Publishers verified by git grep (MON:1000, 1038, 1334; broker/zerodha_adapter.py:2394 source_module "zerodha_adapter_paper"). INTERPRETATION label right. |
| P3-S010 | CONFIRMED | EV:82-107, 111-132, 196-219. Note (see MISSED P3-M01): the reason value "EXPIRED" is declared but never produced by the live monitor. |
| P3-S011 | CONFIRMED | MON:989-994, 999-1012, 1020, 1031-1064, 1321-1333. |
| P3-S012 | CORRECTED (label) | The subscription order can be stated as FACT, not INTERPRETATION: subscribe appends to a per-type list (EV:298) and publish iterates that list in order (EV:322-327); OrderManager is constructed (OM:143-144 subscribe) at main.py:3046-3050 before OrderPlacer at main.py:3061-3087 (OP:700). The caveat "other subscribers ... not inventoried" can be closed: non-test git grep shows only OM:144 and OP:700 subscribe to OrderStatusChanged; the reconciler's own OrderManager (orders/order_reconciler.py:320) is built without a bus and does not subscribe. Correct text: FACT: for one OrderStatusChanged publish, OrderManager's orders-row write runs before OrderPlacer's handler, in the publisher's thread; these are the only two subscribers. |
| P3-S013 | CONFIRMED | OP:757-771, 1457-1463, 655-658. |
| P3-S014 | CORRECTED | "The reader is orders/order_reconciler.py:4179" is incomplete: the reconciler also calls remove_from_timeout_recovery at orders/order_reconciler.py:4261 (A12 pointer). Rest confirmed (no caller inside OP). |
| P3-S015 | CONFIRMED | Timeout handler raises at OP:1465 before the fill-map insert/track at OP:1588-1620. |
| P3-S016 | CONFIRMED | main.py:3952, 3955, 3960, 3974; return value unused. |
| P3-S017 | CONFIRMED | OP:802-839; SS:1041-1078. order_protocol is upper-cased (OP:830). |
| P3-S018 | CONFIRMED | OP:784-794. |
| P3-S019 | CONFIRMED | MON:386-480 (no leg filter; synthetic id = broker id MON:423; leg = row leg MON:471); cleanup MON:408. INTERPRETATION correctly labelled; runtime UNKNOWN. See also MISSED P3-M03 (post-restart cancel routes on rehydrated ENTRY rows). |
| P3-S020 | CONFIRMED | OP:1774-1786. |
| P3-S021 | CONFIRMED | OP:1778-1780, 1813-1815, 1945-1946. |
| P3-S022 | CONFIRMED | OP:1767-1786 no try; EV:325-345. |
| P3-S023 | CORRECTED (completion) | Facts confirmed (MON:773-774, 908, 979; OP:1938-1940). Missing qualifier: for an ENTRY leg the first PARTIAL poll itself triggers the immediate cancel (MON:904-930, FIX-130 Option A, route R3), in the same poll right after the PARTIAL transition; so the "partly filled and still working" stage lasts only until that cancel succeeds (then _handle_terminal) or fails (then _fire_orphan, P3-S066). Last sentence should also name the zero-fill terminal path (section 3), not only "a terminal status with a fill". |
| P3-S024 | CONFIRMED | OP:1809-1829. |
| P3-S025 | CONFIRMED | OP:1831-1845; MON:1033. Note: avg_price may be 0.0 when the broker's polled average was falsy (MON:765, 897, 1045); see P3-M05. |
