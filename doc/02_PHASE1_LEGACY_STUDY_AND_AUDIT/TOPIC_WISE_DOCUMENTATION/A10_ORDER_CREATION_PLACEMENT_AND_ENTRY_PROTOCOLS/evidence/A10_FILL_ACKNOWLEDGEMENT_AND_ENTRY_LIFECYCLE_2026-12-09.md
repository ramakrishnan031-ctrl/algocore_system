# A10 evidence: acknowledgement, fill and the entry lifecycle (part P3, with the carve-out addendum)

**Status:** DRAFT — evidence for the A10 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 09-Dec-2026; reviewed with the STUDY by ChatGPT at step 5 (Document 04, section 4, step 5): the first version, Revision 1 and Revision 2 not passed (M-01 to M-07), Revision 3 submitted for re-review on 2026-12-09; not approved by Rama
**Date:** 2026-12-09
**Revision history:** First version, 2026-12-09: assembled from part P3 and the P3 carve-out addendum (written by Claude, the lead) of the A10 fieldwork (D-48 helper-pair method; assembly under D-49). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs (D-49 assembly rule 1). 155 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 145 as written; 10 in corrected form, marked "(corrected at check: <check reference>)", with the draft wording kept below as "Draft wording:" (P3-S002, P3-S012, P3-S014, P3-S023, P3-S041, P3-S062, P3-S070, P3-S080, P3-S132, P3A-S009). 7 items that the check found missing are carried as statements under their own IDs in the section they belong to, marked "(added at check)" (P3-M01, P3-M02, P3-M03, P3-M04, P3-M05, P3-M06, P3A-M01). Total: 162 statements. Nothing dropped, merged or renumbered. Of these, the carve-out addendum (section 14) holds 21 statements P3A-S001 to P3A-S021 and 1 added at check (P3A-M01); the P3 draft 134 and 6 added at check. Corrected at Claude's independent check, 09-Dec-2026 15:28 (IST): the addendum's section 7 now also lists A07 RP-16 and A09 PD-02 (mapping only; assembly check H1, H2). Revision 1, 09-Dec-2026 15:57 (IST), after ChatGPT's step-5 review of 09-Dec-2026: M-04 (P3A-S013 narrowed to caller-side facts; P3A-S020's sequence wording narrowed); nothing else changed. Revision 2, 09-Dec-2026 16:29 (IST), after ChatGPT's step-5 re-review of 09-Dec-2026 (not passed; M-05, M-06): Status line only (M-05); nothing else changed. Revision 3, 09-Dec-2026 16:36 (IST), after ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07): Status line only; nothing else changed.
**Purpose and scope:** Part P3 of the A10 STUDY fieldwork: `_FillEntry` and the fill map, the event subscriptions (interface only), the timeout-recovery accessors (entry side), `rehydrate_fill_map`; the partial-fill, status-change and full-fill handlers (entry side), with the A09 capital calls on fill events (caller-side sequencing and call-site inputs and outputs only); the protective-placement handoff points (handoff only, Q1 (b)); the entry-side consequences of cancelling an unfilled entry (B1); the OrderManager entry-lifecycle writes (`update_order_status`, `record_entry_fill`, latency, `update_trade_status`, `link_signal_trade`); correlation; restart (entry side); configuration keys; the A10 side of the inherited items in P3 scope; UNKNOWNs and points for the AUDIT; boundary pointers. Section 14 carries the carve-out addendum (plan section 3a, D-49): the caller-side facts at the seven `clamp_exit_into_band` and fill-time `calc_tgt_price` calls. Direction questions 9, 10, 12-14, 16-18, 20, 23.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 09-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `ac941714a5b32bc8b991731e3c9097c69e6ce814` (written `ac94171`), read only.
**Related documents:** the A10 STUDY (`A10_STUDY_2026-12-09.md`); the Decision Register, D-21 (baseline), D-25 (topic document names), D-28 (topic folder names), D-44 P4 (A09/A10 boundary), D-48 (A10 opening decisions: the inherited handoff list, boundaries B1 and B2, the working method) and D-49 (Q1 (b), the post-fill carve-out, the eleven inherited exit-code items, the STUDY assembly method); the Master System Investigation Index, entries A10, A11 and A12; the Topic Completion Register, entry A10; Documents 04, 06 (section 4.2), 07 and 08; the approved A01 to A09 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A10 evidence files (listed in the STUDY, section 13).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed.
- **Governing:** Decision Register D-48 (handoff list, B1, B2, working method) and D-49 (Q1 (b), the post-fill
  carve-out of plan section 3a, the eleven items of plan section 3b, the assembly method); D-44 P4; Master System
  Investigation Index entries A10, A11 and A12; the A10 investigation direction, Revision 1; the A10 STUDY part plan,
  Revision 2 (sections 3, 3a and 3b); the approved A01 to A09 RECONCILED TOPIC RECORDS; Document 08 (method).
- **Scope of this file:** part P3 as above (plan section 4, P3; plan section 3a for section 14).
- **Boundaries:** A10 = the entry order up to the accepted, working or filled entry order and its handoff. All protective
  stop-loss and target placement, including the first protective orders after an entry fill, is A11's (Q1 (b)); A10
  records the handoff point only, plus the caller-side facts at the seven clamp_exit_into_band / fill-time calc_tgt_price
  calls (plan section 3a). B1: broker/order_monitor.py and its mechanics are A04's; A10 records the entry-side consequences
  of cancelling an unfilled entry. B2: exit work in orders/order_placer.py is A11's, square-off and reconciliation A12's
  (pointers only). A09 owns prices, sizing, risk and capital formulas; A04 the adapter; A03 the database; A01 main.py; A06
  signals/signal_processor.py; A02 configuration definitions (call sites, keys read and code defaults only).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  Line references are file:line at the baseline. Committed value, code-effective value and production-effective value are
  kept apart; production-effective values and runtime behaviour without surviving evidence are UNKNOWN / NOT ESTABLISHED
  (Document 06, section 4.2). Comments, docstrings and names are intent sources, not proof of behaviour.
- **Abbreviations:** OP = orders/order_placer.py; OM = orders/order_manager.py; MON = broker/order_monitor.py (A04's file; interface facts only); EV = core/events.py; SS = core/state_store.py; OSM = broker/order_state_machine.py; FM = capital/fund_manager.py; OPL = orders/order_protocol_limit.py.
- **No classification:** statements describe facts; points for the AUDIT are listed separately and carry no ISSUE / MATCH /
  KNOWN DEFECT classification.
- **How the check is shown:** every draft statement is followed by a line "Check (<part> CHECK <section>): <verdict> — <note>"
  copied from the checker's verdict table. A corrected statement shows the corrected text, the marker "(corrected at check:
  <reference>)", the verdict line and "Draft wording:" with the writer's text (for tables and lists, only the changed lines).
  An item the check found missing carries its check ID (Pn-Mnn) and "(added at check: ...)".
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md` (SHA-256 `bf53f83fe6e3307ff775f6475263a80460c487fa0c9d1ac412e4bec054e70727`) and its check `A10_P3_CHECK.md` (SHA-256 `8a29aedb35d5eae98cf33ee6d8b19898e20511b7bd2eaa9f0e5284c6ac948be2`); the addendum `A10_P3_CARVEOUT_ADDENDUM.md` (SHA-256 `72a4aaf776ebe7b4b81bb852b933f702685045612693e44d6bd2d1fad1393712`), checked in the same check (section A2)

## 1. Fill map and event subscriptions

Abbreviations: OP = orders/order_placer.py; OM = orders/order_manager.py; MON = broker/order_monitor.py (A04's file; interface
facts only); EV = core/events.py (A01/A03 infrastructure; interface only); SS = core/state_store.py (A03; names only).
All line numbers at baseline 970aabf.

### 1.1 _FillEntry (OP:479-536)
- P3-S001 FACT: _FillEntry is a plain class with __slots__ trade_id, reservation_id, symbol, qty, leg, order_protocol, direction,
  side, sl_price, tgt_price, intent, tgt_risk_reward (OP:498-503). Constructor arguments: seven required (trade_id, reservation_id,
  symbol, qty, leg, order_protocol, direction) and five with defaults (side "", sl_price 0.0, tgt_price 0.0, intent "",
  tgt_risk_reward 0.0) (OP:505-519). The only validation is `leg not in _VALID_LEGS` -> ValueError (OP:520-524). No type, sign,
  emptiness or protocol-name check is made on any other field (absent; OP:525-536).
  Check (P3 CHECK A1): CONFIRMED — __slots__ OP:498-503; constructor OP:505-519 (7 required, 5 defaulted); only check `leg not in _VALID_LEGS` OP:520-524.
- P3-S002 FACT: Because the class declares __slots__ and no `strategy_obj` slot, an instance has no `strategy_obj` attribute and
  none can be assigned (Python __slots__ semantics; the attribute name does not appear in OP:498-503). git grep finds no assignment
  of `strategy_obj` on a _FillEntry anywhere in the repository (non-test git grep for `strategy_obj` also hits OP:2177-2183 (the reads
  themselves), signals/signal_processor.py (a local variable, e.g. :948-1002, :1184, :1459), scripts/replay_signals.py:97-159,
  allocation/models.py:25 and allocation/portfolio_allocator.py:73-86 (a different object); none is an attribute assignment on a
  _FillEntry). Consequence for _handle_entry_fill: see section 4.3.
  (corrected at check: P3 CHECK A1, P3-S002)
  Check (P3 CHECK A1): CORRECTED (minor, parenthesis only) — Core FACT confirmed: no `strategy_obj` slot; no assignment of `strategy_obj` on a _FillEntry anywhere. The parenthesis "the other hits are allocation/models.py:25 and allocation/portfolio_allocator.py:73-86" is incomplete: non-test `git grep strategy_obj -- '*.py'` also hits OP:2177-2183 (the reads themselves), signals/signal_processor.py (a local variable, e.g. :948-1002, :1184, :1459) and scripts/replay_signals.py:97-159. None is an attribute assignment on a _FillEntry.
  Draft wording:
  > - P3-S002 FACT: Because the class declares __slots__ and no `strategy_obj` slot, an instance has no `strategy_obj` attribute and
  > none can be assigned (Python __slots__ semantics; the attribute name does not appear in OP:498-503). git grep finds no assignment
  > of `strategy_obj` on a _FillEntry anywhere in the repository (the other hits are allocation/models.py:25 and
  > allocation/portfolio_allocator.py:73-86, a different object). Consequence for _handle_entry_fill: see section 4.3.
- P3-S003 FACT: The docstring states that `leg` drives routing in _on_order_filled and that order_protocol / direction are cached
  "so entry-fill handling can branch ... without a DB round-trip"; for LIMIT_TRIPLE the ENTRY leg also caches side, sl_price,
  tgt_price, intent so the fill handler can place SL + TGT "via FullEntryEngine.place_deferred_exits" (OP:480-496; intent source,
  not proof). The leg taxonomy comment states ENTRY -> _handle_entry_fill ("commit capital, open position") and SL/TGT/EOD ->
  _handle_exit_fill, and that EOD "is a valid value today even though eod_squareoff does not currently populate _fill_map"
  (OP:394-405).
  Check (P3 CHECK A1): CONFIRMED — Docstring OP:480-496; leg taxonomy comment OP:393-405 (quoted text exact). Label intent source correct.
- P3-S004 FACT: Populating sites for the ENTRY leg: place() OP:1588-1607 (P2-S060; the key is result.entry_internal_id, i.e.
  PlacedOrder.internal_order_id returned through the protocol; the stored order_protocol is place()'s local value, P2-S061;
  tgt_risk_reward is `tgt_risk_reward or 0.0`). rehydrate_fill_map (OP:824-832) creates only SL/TGT/EOD rows (P3-S017). The SL/TGT
  rows created by place() at OP:1623-1675 are not reached at the baseline (P2-S063); exit-leg rows created by the exit methods are
  A11's (pointer).
  Check (P3 CHECK A1): CONFIRMED — Insert OP:1588-1607 keyed by result.entry_internal_id; condition also requires result.entry_broker_order_id truthy (OP:1588). tgt_risk_reward `or 0.0` OP:1606.
- P3-S005 FACT (field use by the A10 entry-side handlers, OP:1767-2239): trade_id (every handler), reservation_id (commit_to_used
  OP:1850, 2041, 2119; release OP:1992), qty (logs and the partial-fill alert body OP:1842, 1902, 2032; not used in any arithmetic),
  leg (routing OP:1783, 1818, 1948), order_protocol (protective-handoff branch OP:1881/1889, 2071/2079, 2156/2164; breakeven and
  smart-target registration conditions OP:2175, 2205), symbol (alerts OP:1980; registration OP:2186, 2218, 2224), direction
  (registration OP:2187, 2226). side, sl_price, tgt_price, intent and tgt_risk_reward are not read by the four entry-side handlers
  themselves; the whole fill_entry object is passed to _place_limit_triple_exits / _place_co_tgt_exit (section 5), where their use is
  A11's subject (and the excluded carve-out, section 8).
  Check (P3 CHECK A1): CONFIRMED — Field uses verified OP:1767-2239. qty is also read in the zero-fill log (OP:1970); still no arithmetic use. Note: the PARTIAL FILL alert uses event.symbol (OP:1902, 1907), not fill_entry.symbol.

### 1.2 The fill map and its lock
- P3-S006 FACT: self._fill_map: Dict[str, _FillEntry] and self._fill_map_lock = threading.Lock() are created in __init__
  (OP:645-647, comment "OP5: internal_order_id -> _FillEntry"). The map is in memory only; nothing writes it to the database
  (no persistence call in OP; P1-S040).
  Check (P3 CHECK A1): CONFIRMED — OP:645-647.
- P3-S007 FACT (every access of _fill_map in the entry-side scope, each under _fill_map_lock): insert in place() (OP:1588-1607);
  pop on registration failure (OP:1693-1695, P2-S064); rehydrate insert (OP:813-833); get in _on_order_filled (OP:1775-1776);
  pop in _on_order_partially_terminated (OP:1810-1811); pop in _on_order_status_changed (OP:1943-1944); pop in _handle_entry_fill
  (OP:2099-2100). The lock is released between the get in _on_order_filled (OP:1776) and the pop in _handle_entry_fill (OP:2100);
  no lock is held while either handler calls FundManager, OrderManager or the protective-placement methods.
  Check (P3 CHECK A1): CONFIRMED — All accesses verified with lock. Completeness note: outside the entry-side scope, orders/order_reconciler.py:3447-3464 reads op._fill_map (private attribute, under _fill_map_lock via getattr) — see MISSED P3-M04 (A12 pointer).

### 1.3 Event subscriptions, bus and delivery thread (interface only; A01/A03 own the bus)
- P3-S008 FACT: OrderPlacer.__init__ subscribes three handlers with bus.subscribe(event_type, handler) and no async_dispatch
  argument (OP:693, 697, 700): OrderFilled -> _on_order_filled; OrderPartiallyTerminated -> _on_order_partially_terminated;
  OrderStatusChanged -> _on_order_status_changed. EventBus.subscribe defaults async_dispatch to False, so the handlers are
  synchronous subscribers (EV:268-298); EventBus.publish invokes synchronous subscribers in the publisher's thread, in
  subscription order, calls every subscriber even if one raises, and then raises EventDispatchError to the publisher if any
  raised (EV:300-345). The bus is passed in as `bus=event_bus` from main.py (P1-S044).
  Check (P3 CHECK A1): CONFIRMED — OP:693, 697, 700; EV:268-298 (default async_dispatch False), EV:300-345.
- P3-S009 FACT: Non-test publishers of the three events (git grep): OrderFilled at MON:1000 (_handle_complete) and at
  broker/zerodha_adapter.py:2394 (source_module "zerodha_adapter_paper", the paper-synthesis path; outside this live-only project's
  scope, pointer to A04); OrderPartiallyTerminated at MON:1038 (_handle_terminal); OrderStatusChanged at MON:1334 (_safe_transition).
  INTERPRETATION: in live operation all three events reach OrderPlacer from broker/order_monitor.py, in whichever monitor thread
  called the publishing method; the OP:1771-1772 docstring says "Called from order_monitor's poll thread; must be thread-safe (OP8)".
  Which monitor threads call these methods is A04's subject (section 6 lists the cancel routes).
  Check (P3 CHECK A1): CONFIRMED — Publishers verified by git grep (MON:1000, 1038, 1334; broker/zerodha_adapter.py:2394 source_module "zerodha_adapter_paper"). INTERPRETATION label right.
- P3-S010 FACT (event fields A10 reads, as declared): OrderFilled internal_order_id, broker_order_id, filled_qty (int),
  avg_fill_price (float), filled_at (ISO string) (EV:82-107); OrderPartiallyTerminated internal_order_id, symbol, filled_qty,
  avg_fill_price, filled_at, reason ("CANCELLED" | "FAILED" | "EXPIRED") (EV:111-132); OrderStatusChanged internal_order_id,
  status, qty_filled, avg_fill_price (Optional, None when no fill), rejection_reason (Optional) (EV:196-219). The legacy fields
  OrderFilled.trade_id / signal_id / order_id are not read by A10's handlers (OP:1767-2239).
  Check (P3 CHECK A1): CONFIRMED — EV:82-107, 111-132, 196-219. Note (see MISSED P3-M01): the reason value "EXPIRED" is declared but never produced by the live monitor.
- P3-S011 FACT (interface facts at the publisher that determine what A10 receives; A04 owns them): MON _handle_complete sets
  filled_qty = entry.qty when the polled filled_qty is not > 0 and avg_fill_price = entry.expected_price when the polled average is
  not > 0 (MON:989-990), publishes OrderFilled only if the OSM transition to COMPLETE succeeds (MON:992-994) and then untracks the
  order (MON:1020). The COMPLETE transition itself publishes OrderStatusChanged(COMPLETE) inside _safe_transition before OrderFilled
  is published (MON:992 precedes MON:999; MON:1334). _handle_terminal publishes OrderPartiallyTerminated when entry.filled_qty > 0
  BEFORE the terminal transition, whose OrderStatusChanged follows (MON:1031-1064; comment MON:1026-1029). OrderStatusChanged
  carries avg_fill_price None when the monitor's average is not > 0 and rejection_reason only for FAILED / CANCELLED with a status
  message (MON:1321-1333). INTERPRETATION: the A10 handler cannot distinguish a broker-reported fill quantity/price from the monitor's
  fallback to the requested quantity / expected price.
  Check (P3 CHECK A1): CONFIRMED — MON:989-994, 999-1012, 1020, 1031-1064, 1321-1333.
- P3-S012 FACT: OrderManager also subscribes to OrderStatusChanged (OM:142-144, P2-S081). subscribe appends to a per-type list (EV:298)
  and publish iterates that list in order (EV:322-327); main.py constructs OrderManager (main.py:3046-3050; OM:143-144 subscribe) before
  OrderPlacer (main.py:3061-3087; OP:700). For one OrderStatusChanged publish, OrderManager's orders-row write runs before
  OrderPlacer's handler, in the publisher's thread; these are the only two subscribers (non-test git grep: OM:144 and OP:700; the
  reconciler's own OrderManager, orders/order_reconciler.py:320, is built without a bus and does not subscribe).
  (corrected at check: P3 CHECK A1, P3-S012 (label); D10)
  Check (P3 CHECK A1): CORRECTED (label) — The subscription order can be stated as FACT, not INTERPRETATION: subscribe appends to a per-type list (EV:298) and publish iterates that list in order (EV:322-327); OrderManager is constructed (OM:143-144 subscribe) at main.py:3046-3050 before OrderPlacer at main.py:3061-3087 (OP:700). The caveat "other subscribers ... not inventoried" can be closed: non-test git grep shows only OM:144 and OP:700 subscribe to OrderStatusChanged; the reconciler's own OrderManager (orders/order_reconciler.py:320) is built without a bus and does not subscribe. Correct text: FACT: for one OrderStatusChanged publish, OrderManager's orders-row write runs before OrderPlacer's handler, in the publisher's thread; these are the only two subscribers.
  Draft wording:
  > - P3-S012 FACT: OrderManager also subscribes to OrderStatusChanged (OM:142-144, P2-S081). main.py constructs OrderManager
  > (main.py:3046-3050) before OrderPlacer (main.py:3061-3087), so INTERPRETATION (subscription order, EV:322-327): for one
  > OrderStatusChanged publish, OrderManager's orders-row write runs before OrderPlacer's handler, in the same thread, provided no
  > other subscription order applies; other subscribers to OrderStatusChanged were not inventoried here (A01/P5).

### 1.4 Timeout-recovery accessors (OP:757-771; entry side)
- P3-S013 FACT: get_timeout_recovery_trades() returns list(self._timeout_recovery_queue.keys()) under _timeout_recovery_lock
  (OP:757-763); remove_from_timeout_recovery(trade_id) pops and returns the entry or None under the same lock (OP:765-771). The only
  writer of the queue is place()'s BrokerTimeoutError handler (OP:1457-1463, P2-S052), which stores trade_id -> {signal_id,
  reservation_id, symbol, added_at}. The __init__ comment describes the value as "{signal_id, reservation_id, internal_order_ids:
  list}" and says "order_reconciler polls these and resolves them after 3 cycles (45s)" (OP:655-658); the stored value has no
  internal_order_ids key (OP:1457-1463). Comment vs code: for the AUDIT.
  Check (P3 CHECK A1): CONFIRMED — OP:757-771, 1457-1463, 655-658.
- P3-S014 FACT: Neither accessor is called inside orders/order_placer.py. The readers are orders/order_reconciler.py:4179 (get_timeout_recovery_trades) and
  orders/order_reconciler.py:4261 (remove_from_timeout_recovery) (A12; pointers only). A04 CS-08 (inherited) records that the reconciler is built without the placer; A10 side in section 9.
  (corrected at check: P3 CHECK A1, P3-S014)
  Check (P3 CHECK A1): CORRECTED — "The reader is orders/order_reconciler.py:4179" is incomplete: the reconciler also calls remove_from_timeout_recovery at orders/order_reconciler.py:4261 (A12 pointer). Rest confirmed (no caller inside OP).
  Draft wording:
  > - P3-S014 FACT: Neither accessor is called inside orders/order_placer.py. The reader is orders/order_reconciler.py:4179 (A12; pointer
  > only). A04 CS-08 (inherited) records that the reconciler is built without the placer; A10 side in section 9.
- P3-S015 FACT: A timeout-queued trade has no _fill_map entry and no order_monitor watch from place() (P2-S052): no entry-fill,
  partial or status event for it can be routed by OrderPlacer's handlers during the session (they find nothing in _fill_map and
  return, OP:1778-1780, 1813-1815, 1945-1946).
  Check (P3 CHECK A1): CONFIRMED — Timeout handler raises at OP:1465 before the fill-map insert/track at OP:1588-1620.

### 1.5 rehydrate_fill_map (OP:773-839) and its main.py call (call site only)
- P3-S016 FACT: main.py:3952 calls order_monitor.rehydrate_from_store(store) and main.py:3955 calls
  order_placer.rehydrate_fill_map(store), both before order_monitor.start() (main.py:3960) and signal_processor.start()
  (main.py:3974). The return value of rehydrate_fill_map is not used at main.py:3955.
  Check (P3 CHECK A1): CONFIRMED — main.py:3952, 3955, 3960, 3974; return value unused.
- P3-S017 FACT: rehydrate_fill_map calls state_store.get_open_orders_for_rehydration(); on any exception it logs and returns 0
  (OP:802-810). The query (SS:1041-1078; A03) returns orders joined to trades with orders.status IN ('PENDING','SUBMITTED','OPEN',
  'PARTIAL','TRIGGER_PENDING'), with no filter on leg or trade status. For each row, under _fill_map_lock: skip if order_id is empty;
  skip unless leg.upper() is SL, TGT or EOD; skip if the key already exists; else insert _FillEntry keyed by the broker order_id with
  reservation_id "", qty int(qty_requested or 0), order_protocol and direction from the trades row, and side/sl_price/tgt_price/
  intent/tgt_risk_reward left at defaults (OP:812-833). Returns the count (OP:839).
  Check (P3 CHECK A1): CONFIRMED — OP:802-839; SS:1041-1078. order_protocol is upper-cased (OP:830).
- P3-S018 FACT: ENTRY rows are skipped deliberately; the docstring gives the reason: the reservation_id is gone after restart, capital
  is rebuilt by fund_manager.rehydrate_from_open_trades, and an ENTRY row would route a post-restart fill to _handle_entry_fill and
  commit_to_used with an unknown reservation (OP:790-794). The docstring also says the key is the broker order id "since the original
  ord_-prefixed id from new_order_id() is not persisted, and OrderFilled events for rehydrated legs carry broker_order_id as
  internal_order_id" (OP:784-788).
  Check (P3 CHECK A1): CONFIRMED — OP:784-794.
- P3-S019 FACT: OrderMonitor.rehydrate_from_store (MON:386-480; A04) re-watches every row of the same query, with no leg filter,
  using the broker order id as the synthetic internal_order_id (MON:419-475); ENTRY rows are therefore watched again after restart.
  It first runs _cleanup_orphaned_pending_trades (MON:408; FIX-071 Part B, A04's method; entry-side consequence in section 9).
  INTERPRETATION (combining P3-S017 to P3-S019 with P3-S021): after a restart, a fill, partial termination or terminal status of a
  still-working ENTRY order is published with internal_order_id = broker order id, finds no _fill_map entry, and is dropped silently
  by all three OrderPlacer handlers (no commit_to_used, no record_entry_fill, no protective handoff, no log in OrderPlacer).
  OrderManager's OrderStatusChanged writer still updates the orders row (section 7). What the reconciler then does is A12's.
  Runtime occurrence: UNKNOWN / NOT ESTABLISHED.
  Check (P3 CHECK A1): CONFIRMED — MON:386-480 (no leg filter; synthetic id = broker id MON:423; leg = row leg MON:471); cleanup MON:408. INTERPRETATION correctly labelled; runtime UNKNOWN. See also MISSED P3-M03 (post-restart cancel routes on rehydrated ENTRY rows).

### 1.6 _on_order_filled routing (OP:1767-1786)
- P3-S020 FACT: _on_order_filled reads event.internal_order_id, does self._fill_map.get(internal_id) under the lock (no pop), and
  returns silently if None (comment "Not our trade (could be from another component or already handled)") (OP:1774-1780). It
  dispatches on fill_entry.leg: ENTRY -> self._handle_entry_fill(event, fill_entry) (OP:1783-1784; section 4); any other leg ->
  self._handle_exit_fill(event, fill_entry) (OP:1785-1786; A11 pointer). It does not check the event's broker_order_id, symbol,
  side or quantity against the fill_entry (absent).
  Check (P3 CHECK A1): CONFIRMED — OP:1774-1786.
- P3-S021 FACT: No handler logs an event that finds no _fill_map entry (OP:1778-1780, 1813-1815, 1945-1946: bare return).
  Check (P3 CHECK A1): CONFIRMED — OP:1778-1780, 1813-1815, 1945-1946.
- P3-S022 FACT: Exceptions: _on_order_filled has no try; any exception raised by _handle_entry_fill or _handle_exit_fill propagates
  to EventBus.publish, which logs it and raises EventDispatchError to the publisher (EV:325-345). _handle_entry_fill catches
  exceptions around commit_to_used, record_entry_fill and the two registrations, but not around the protective-placement calls
  (OP:2156-2171; section 5). What the monitor does with EventDispatchError is A04's.
  Check (P3 CHECK A1): CONFIRMED — OP:1767-1786 no try; EV:325-345.

## 2. Partial fills (entry side)

- P3-S023 FACT (what reaches A10 while an entry is partly filled and still working): a broker PARTIAL status is handled by the
  monitor's _handle_partial (MON:773-774; A04), which emits no OrderFilled ("No OrderFilled on PARTIAL -- only on COMPLETE (OM8)",
  MON:979); the OSM transition to PARTIAL publishes OrderStatusChanged(status "PARTIAL"), which OrderPlacer._on_order_status_changed
  ignores because PARTIAL is not in its terminal set (OP:1938-1940). For an ENTRY leg the first PARTIAL poll itself triggers the
  immediate cancel (MON:904-930, FIX-130 Option A, route R3), in the same poll right after the PARTIAL transition; so the "partly
  filled and still working" stage lasts only until that cancel succeeds (then _handle_terminal) or fails (then _fire_orphan,
  P3-S066). INTERPRETATION: while an entry is partly filled and still
  working, A10 records nothing: the trades row keeps its placement status ('PENDING', P2-S091), no capital is committed, no
  record_entry_fill runs and no protective handoff occurs; only OrderManager's writer updates the orders row (status PARTIAL,
  qty_filled, avg_fill_price; section 7). A10 acts only when the order reaches COMPLETE (section 4), a terminal status with a
  fill (this section) or a terminal status with zero fill (section 3).
  (corrected at check: P3 CHECK A1, P3-S023 (completion))
  Check (P3 CHECK A1): CORRECTED (completion) — Facts confirmed (MON:773-774, 908, 979; OP:1938-1940). Missing qualifier: for an ENTRY leg the first PARTIAL poll itself triggers the immediate cancel (MON:904-930, FIX-130 Option A, route R3), in the same poll right after the PARTIAL transition; so the "partly filled and still working" stage lasts only until that cancel succeeds (then _handle_terminal) or fails (then _fire_orphan, P3-S066). Last sentence should also name the zero-fill terminal path (section 3), not only "a terminal status with a fill".
  Draft wording:
  > - P3-S023 FACT (what reaches A10 while an entry is partly filled and still working): a broker PARTIAL status is handled by the
  > monitor's _handle_partial (MON:773-774; A04), which emits no OrderFilled ("No OrderFilled on PARTIAL -- only on COMPLETE (OM8)",
  > MON:979); the OSM transition to PARTIAL publishes OrderStatusChanged(status "PARTIAL"), which OrderPlacer._on_order_status_changed
  > ignores because PARTIAL is not in its terminal set (OP:1938-1940). INTERPRETATION: while an entry is partly filled and still
  > working, A10 records nothing: the trades row keeps its placement status ('PENDING', P2-S091), no capital is committed, no
  > record_entry_fill runs and no protective handoff occurs; only OrderManager's writer updates the orders row (status PARTIAL,
  > qty_filled, avg_fill_price; section 7). A10 acts only when the order reaches COMPLETE (section 4) or a terminal status with a
  > fill (this section).

### 2.1 _on_order_partially_terminated (OP:1788-1912)
- P3-S024 FACT (routing and idempotency): the handler pops the _fill_map entry for event.internal_order_id under the lock and returns
  silently if absent (OP:1809-1815). If the popped entry's leg is not ENTRY it logs WARNING
  "order_placer.partial_terminated_exit_leg_skipped" and returns (OP:1818-1829); the exit-leg entry has then been removed from
  _fill_map by this pop (OP:1811). (Exit-leg consequence: A11 pointer.)
  Check (P3 CHECK A1): CONFIRMED — OP:1809-1829.
- P3-S025 FACT: For an ENTRY leg it takes trade_id = fill_entry.trade_id, qty_filled = event.filled_qty, avg_price =
  event.avg_fill_price (OP:1831-1833), logs WARNING "order_placer.partial_entry_terminated" with reason, qty_filled, qty_requested
  (fill_entry.qty) and avg_fill_price (OP:1835-1845). No check is made that qty_filled > 0, that qty_filled <= fill_entry.qty, that
  avg_price > 0 or that event.reason is one of the documented values (absent; OP:1831-1896). The publisher emits this event only when
  entry.filled_qty > 0 (MON:1033; A04).
  Check (P3 CHECK A1): CONFIRMED — OP:1831-1845; MON:1033. Note: avg_price may be 0.0 when the broker's polled average was falsy (MON:765, 897, 1045); see P3-M05.
- P3-S026 FACT (capital call, A09 owns the method): self._fm.commit_to_used(reservation_id=fill_entry.reservation_id,
  actual_fill_price=avg_price, actual_qty=qty_filled) (OP:1849-1853). The CommitResult returned (capital/fund_manager.py:899, 980-985)
  is not assigned or read (OP:1849). Any exception is caught, logged (log_exception + ERROR
  "order_placer.partial_terminated_commit_failed" with trade_id and reservation_id) and swallowed (OP:1854-1862); the comment says
  "commit_to_used has already fired hard_kill (BL-4)" (OP:1863). FACT (A09 contract as documented, call-site view only): commit_to_used
  raises ValueError for an unknown reservation and re-raises any internal failure after calling kill_switch.hard_kill when a kill
  switch is wired (capital/fund_manager.py:924-930, 986-1040). The handler continues to record_entry_fill and the protective handoff
  after a commit failure (no return in OP:1854-1863).
  Check (P3 CHECK A1): CONFIRMED — OP:1849-1863; FM:899, 924-930, 980-985, 986-1040. Continuation after failure confirmed (no return).
- P3-S027 FACT (trade row): self._om.record_entry_fill(trade_id, avg_fill_price=avg_price, qty_filled=qty_filled,
  filled_at=event.filled_at or now_ist().isoformat()) (OP:1866-1872). Any exception is logged (ERROR
  "order_placer.partial_terminated_record_fill_failed") and swallowed (OP:1873-1878). record_entry_fill writes status 'OPEN' (section
  7); A10 writes no 'PARTIAL' trade status on this path although the trades CHECK allows it (core/schema.sql:158-161; A03 names only).
  INTERPRETATION: after a partial termination the trade row shows status OPEN with qty_filled below qty_planned; qty_planned is not
  changed by A10.
  Check (P3 CHECK A1): CONFIRMED — OP:1866-1878; core/schema.sql:158-161 allows 'PARTIAL'. INTERPRETATION correct (qty_planned untouched by record_entry_fill, OM:410-421).
- P3-S028 FACT (order of operations): pop -> log -> commit_to_used -> record_entry_fill -> protective handoff (section 5) -> alert. No
  step's failure stops a later step, except that an exception raised by the protective-placement call is not caught in this handler
  (OP:1880-1896 has no try), so it would skip the alert and propagate to EventBus.publish (P3-S022).
  Check (P3 CHECK A1): CONFIRMED — Order and no-try at OP:1880-1896 verified.
- P3-S029 FACT (protocol branch): the protective handoff is made only if fill_entry.order_protocol == "LIMIT_TRIPLE" or
  "CO_PLUS_TGT" (OP:1881, 1889). There is no else branch: for any other order_protocol value no protective call is made and nothing
  is logged about it (absent; OP:1880-1896). fill_entry.order_protocol is place()'s local default protocol (P2-S061), which is not
  validated against the known names (P1-S039).
  Check (P3 CHECK A1): CONFIRMED — OP:1881, 1889; no else. Default protocol OP:961 (self._default_protocol), constructor default OP:572.
- P3-S030 FACT (alert): if self._notifier is not None, the handler calls self._notifier.send(title=..., body=..., source_module=...)
  without a severity argument (OP:1899-1910); the body text states "SL placed for <qty_filled> shares | unfilled portion cancelled"
  (OP:1904) regardless of the outcome of the protective handoff and of the event reason. TelegramNotifier.send declares severity as its
  first required parameter (alerts/telegram_notifier.py:348-356), and main.py passes a TelegramNotifier (main.py:2628, 3078).
  INTERPRETATION (Python call semantics): with the baseline notifier this call raises TypeError, which the handler catches and logs at
  ERROR "order_placer: partial_fill notifier.send failed" (OP:1911-1912), so the PARTIAL FILL alert is not delivered. Runtime
  occurrence: UNKNOWN / NOT ESTABLISHED (no logs read).
  Check (P3 CHECK A1): CONFIRMED — OP:1899-1912; alerts/telegram_notifier.py:348-356 (severity first positional, no default); main.py:2628 builds a TelegramNotifier, passed at main.py:3078; no reassignment between them. INTERPRETATION (TypeError, caught at OP:1911-1912) correct; runtime UNKNOWN correctly labelled.
- P3-S031 FACT (orders row on this path): the monitor then publishes OrderStatusChanged for the terminal transition (MON:1063-1064);
  OrderManager writes the orders row (status CANCELLED / FAILED / EXPIRED, qty_filled, avg_fill_price; section 7);
  OrderPlacer._on_order_status_changed finds the _fill_map entry already popped and returns (OP:1943-1946). The docstring states this
  ordering as the idempotency design (OP:1806-1807; MON:1026-1029).
  Check (P3 CHECK A1): CONFIRMED — MON:1063-1064; OP:1943-1946; OP:1806-1807; MON:1026-1029.
- P3-S032 FACT (docstring vs code): the docstring says exit placement "uses the retry mechanism from FIX-012: retry up to 4 times with
  backoff; on final failure, trigger soft_kill (not hard_kill)" (OP:1802-1804). No retry or soft_kill call exists in the handler body
  (OP:1809-1912); whatever happens inside _place_limit_triple_exits / _place_co_tgt_exit is A11's subject. Intent source vs code: for
  the AUDIT (no conclusion here about the A11 methods).
  Check (P3 CHECK A1): CONFIRMED — OP:1802-1804 vs body OP:1809-1912.
- P3-M05 FACT: the primary partial path can also carry avg_fill_price 0.0: MON:765 sets avg_price = latest.avg_price or 0.0, MON:897 stores it on the watch entry when the polled quantity rises, MON:1045 publishes it, OP:1833 passes it to commit_to_used, record_entry_fill, the protective call (OP:1886/1894) and the alert, with no check (P3-S025 records the absent check). Completes P3-S128 (which names only the fallback path).
  (added at check: P3 CHECK section B)

## 3. Status changes (entry side)

### 3.1 _on_order_status_changed (OP:1914-2087)
- P3-S033 FACT (filter): status = (event.status or "").upper(); the handler returns at once unless status is CANCELLED, REJECTED,
  FAILED or EXPIRED (OP:1938-1940). OPEN, SUBMITTED, TRIGGER_PENDING, PARTIAL, COMPLETE and any other value are ignored by A10.
  It then pops the _fill_map entry for event.internal_order_id under the lock and returns silently if absent (OP:1942-1946); a non-ENTRY
  leg is logged (WARNING "order_placer.terminal_status_exit_leg_skipped") and skipped after having been popped (OP:1948-1959; A11
  pointer for the exit-leg consequence).
  Check (P3 CHECK A1): CONFIRMED — OP:1938-1959.
- P3-S034 FACT (what the live publisher sends): the monitor maps a broker "REJECTED" status to the OSM state "FAILED"
  (MON:782-783) and the OSM has no REJECTED state (broker/order_state_machine.py:9-10, OSM1 list of nine states); OrderStatusChanged
  carries the OSM state (MON:1334-1338). INTERPRETATION: from the live monitor, A10 receives a broker rejection as status "FAILED"; the
  "REJECTED" value in A10's filter (OP:1939) and alert condition (OP:1975) is not produced by the monitor at the baseline (it can be
  produced only by another publisher, none found in non-test code, P3-S009).
  Check (P3 CHECK A1): CONFIRMED — MON:782-783; OSM:9-10; MON:1334-1342. Add (P3-M01): the same holds for "EXPIRED" — no broker status maps to it in MON:770-790 and no MON call site transitions to EXPIRED, so EXPIRED in OP:1939 is also not produced by the live monitor.
- P3-S035 FACT (zero-fill path, event.qty_filled <= 0; OP:1963-2015): (1) log WARNING "order_placer.entry_cancelled_zero_fill" with
  trade_id, status, qty_requested, reservation_id (OP:1964-1973); (2) if a notifier is set and status is FAILED or REJECTED: send
  severity "WARNING", title "[<mode>] ORDER REJECTED — <symbol>", body with status, trade_id and the first 200 characters of
  event.rejection_reason or the status; exception logged at ERROR and swallowed (OP:1975-1989); no alert is sent for CANCELLED or
  EXPIRED on this path; (3) self._fm.release(reservation_id=fill_entry.reservation_id, reason=f"entry_{status.lower()}_zero_fill")
  (OP:1990-1994); its boolean return (True released / False not found, capital/fund_manager.py:637-647) is not read; any exception is
  logged (ERROR "order_placer.zero_fill_release_failed") and swallowed (OP:1995-2003); (4) self._om.update_trade_status(trade_id,
  status="FAILED") (OP:2004-2008); any exception logged (ERROR "order_placer.zero_fill_mark_failed_error") and swallowed
  (OP:2009-2014); (5) return (OP:2015).
  Check (P3 CHECK A1): CONFIRMED — OP:1963-2015; FM:637-647.
- P3-S036 FACT: The trade status written on the zero-fill path is "FAILED" for every terminal status, including a CANCELLED entry that
  the system itself cancelled (for example a monitor timeout cancel, section 6). The trades CHECK allows 'CANCELLED' and 'REJECTED*'
  (core/schema.sql:158-161); A10 writes neither on this path. INTERPRETATION: the trade row does not distinguish a broker rejection
  from a cancel or an expiry; the distinction survives only in the orders row status written by OrderManager (section 7) and in logs.
  Check (P3 CHECK A1): CONFIRMED — OP:2004-2008; core/schema.sql:158-161.
- P3-S037 FACT (no orders-row write by OrderPlacer): the handler writes no orders row; the orders row's terminal status is written by
  OrderManager's own OrderStatusChanged subscriber (P3-S012; section 7). Neither handler checks the other's outcome.
  Check (P3 CHECK A1): CONFIRMED — No orders-row write in OP:1914-2087.
- P3-S038 FACT (fallback partial path, event.qty_filled > 0; OP:2017-2087): the comment says this is a fallback for tests that publish
  OrderStatusChanged directly and "Edge cases where OrderPartiallyTerminated wasn't emitted" (OP:2017-2022). Steps: avg_price =
  float(event.avg_fill_price or 0.0) (OP:2024); WARNING "order_placer.partial_entry_terminated_via_status_changed" (OP:2025-2036);
  commit_to_used(reservation_id, actual_fill_price=avg_price, actual_qty=event.qty_filled) with result unread and exceptions logged
  (ERROR "order_placer.partial_commit_failed") and swallowed (OP:2039-2053); record_entry_fill(trade_id, avg_price, event.qty_filled,
  filled_at=now_ist().isoformat()) with exceptions logged (ERROR "order_placer.partial_record_fill_failed") and swallowed
  (OP:2056-2068); protective handoff for LIMIT_TRIPLE / CO_PLUS_TGT with reason f"partial_terminated_{status.lower()}_fallback"
  (OP:2071-2086; section 5); return (OP:2087).
  Check (P3 CHECK A1): CONFIRMED — OP:2017-2087.
- P3-S039 FACT (differences between the fallback and the primary partial handler): the fallback (a) uses avg_fill_price 0.0 when the
  event carries None, and passes it to commit_to_used, record_entry_fill and the protective call (OP:2024, 2042, 2058, 2076, 2084); the
  monitor sends None when its average is not > 0 (MON:1324-1326); (b) uses now_ist() as filled_at, not an event time (OP:2061;
  OrderStatusChanged has no filled_at field, EV:196-219); (c) sends no alert; (d) has no else branch for an unknown protocol, like the
  primary handler. INTERPRETATION: with the live monitor, which publishes OrderPartiallyTerminated before the terminal
  OrderStatusChanged (P3-S011), this fallback is reached only if the partial-terminated event was not published or its handler did not
  pop the entry first; whether that occurred: UNKNOWN / NOT ESTABLISHED.
  Check (P3 CHECK A1): CONFIRMED — (a)-(d) verified (OP:2024, 2042, 2058, 2061, 2076, 2084; MON:1324-1326; EV:196-219). Note: "the partial-terminated event was not published" includes the four direct-_safe_transition cancel routes (R1, R2, R5, R6) when filled_qty > 0 (P3-S064); the INTERPRETATION is consistent with that.
- P3-S040 FACT (exceptions): the zero-fill path catches every step's exception. The fallback path does not wrap the protective calls
  (OP:2071-2086), so their exceptions propagate to EventBus.publish (P3-S022).
  Check (P3 CHECK A1): CONFIRMED — OP:2071-2086 no try. Where that exception then lands: see the P3-S070 correction (the OrderStatusChanged publish failure is caught inside MON _safe_transition, MON:1311-1349).

### 3.2 Per-status summary (entry leg; A10 representation)
- P3-S041 FACT (table; "trade" = trades.status written by A10; "orders" = written by OrderManager's subscriber, section 7; "fill map"
  = OrderPlacer._fill_map):
  | Broker/monitor state (as published) | A10 handler action | trade | capital (A09 call) | fill map | orders row |
  | OPEN (the monitor maps broker OPEN, "TRIGGER PENDING" and SUBMITTED to one handler, MON:85, 770-771, which publishes only OSM state "OPEN", MON:879; no MON call site publishes SUBMITTED or TRIGGER_PENDING) | none (filtered, OP:1939) | unchanged (PENDING) | reservation held | entry kept | OPEN |
  | PARTIAL (working; transient for an ENTRY leg: the first PARTIAL poll triggers the R3 immediate cancel, P3-S023) | none (filtered) | unchanged (PENDING) | held | kept | PARTIAL, qty, avg |
  | COMPLETE -> OrderFilled | _handle_entry_fill (section 4) | OPEN via record_entry_fill | commit_to_used | popped | COMPLETE, filled_at (the orders figures are the stale watch-entry values, P3-S103) |
  | CANCELLED/FAILED, filled > 0 (EXPIRED is not produced by the live monitor; live terminal states are CANCELLED and FAILED only, P3-M01) | _on_order_partially_terminated (2.1) | OPEN (qty_filled < planned) | commit_to_used | popped | terminal status, qty, avg |
  | CANCELLED/FAILED, filled 0 (EXPIRED not produced by the live monitor, P3-M01) | zero-fill path (3.1) | FAILED | release | popped | terminal status |
  | REJECTED (not sent by the live monitor) | as FAILED/CANCELLED (3.1) | FAILED | release | popped | write fails (section 7) |
  | event with no fill-map entry | dropped silently | unchanged | unchanged | — | written if the row exists |
  (corrected at check: P3 CHECK A1, P3-S041 (three rows); P3-M01)
  Check (P3 CHECK A1): CORRECTED — Three rows need correction. (1) Row "SUBMITTED / OPEN / TRIGGER_PENDING": the monitor maps broker OPEN, "TRIGGER PENDING" and SUBMITTED to one handler (MON:85, 770-771) that publishes only OSM state "OPEN" (MON:879); no MON call site publishes SUBMITTED or TRIGGER_PENDING (all _safe_transition targets: MON:564, 840, 879, 908, 992, 1064, 1113, 1123, 1198; _handle_terminal callers MON:780, 783, 930, 968). The orders row is written "OPEN". (2) Row "CANCELLED/FAILED/EXPIRED": EXPIRED is not produced by the live monitor (P3-M01); live terminal states are CANCELLED and FAILED only. (3) Row "PARTIAL (working)": for an ENTRY leg the first PARTIAL poll triggers the R3 immediate cancel (P3-S023 correction), so this row is transient. The COMPLETE row's orders figures are the stale watch-entry values (P3-S103). Other rows confirmed.
  Draft wording (the lines changed at check; every other line as above):
  > | SUBMITTED / OPEN / TRIGGER_PENDING | none (filtered, OP:1939) | unchanged (PENDING) | reservation held | entry kept | status updated |
  > | PARTIAL (working) | none (filtered) | unchanged (PENDING) | held | kept | PARTIAL, qty, avg |
  > | COMPLETE -> OrderFilled | _handle_entry_fill (section 4) | OPEN via record_entry_fill | commit_to_used | popped | COMPLETE, filled_at |
  > | CANCELLED/FAILED/EXPIRED, filled > 0 | _on_order_partially_terminated (2.1) | OPEN (qty_filled < planned) | commit_to_used | popped | terminal status, qty, avg |
  > | CANCELLED/FAILED/EXPIRED, filled 0 | zero-fill path (3.1) | FAILED | release | popped | terminal status |
- P3-S042 FACT (source of truth at each stage, as the code shows): the monitor's OSM is described as the authority for order state
  ("OSM is authoritative", MON:1309-1310; "Single source of truth", broker/order_state_machine.py:4-5; A04). A10's routing truth is the
  in-memory _fill_map (P3-S020); A10's durable entry state is the trades row status; the orders row is a snapshot written from events
  (section 7). No A10 code reads the orders row or the broker to decide an entry-stage transition in OP:1767-2239 (absent); the
  handlers trust the event fields. Reconciliation against the broker is A12's.
  Check (P3 CHECK A1): CONFIRMED — MON:1309-1310; OSM docstring "Single source of truth" is at OSM:5-6 (draft says 4-5; trivial). No A10 read of orders row or broker in OP:1767-2239.
- P3-M01 FACT: the live monitor never publishes status "EXPIRED". The broker-status sets are OPEN/"TRIGGER PENDING"/SUBMITTED, PARTIAL, COMPLETE, CANCELLED, REJECTED (MON:85-89); the dispatcher has no EXPIRED branch, so a broker EXPIRED status falls to the "order_monitor.unknown_status" warning and the order stays watched (MON:770-790); no MON call site transitions to EXPIRED (MON:564, 780, 783, 840, 879, 908, 930, 968, 992, 1064, 1113, 1123, 1198). INTERPRETATION: like REJECTED (P3-S034), the EXPIRED value in A10's terminal filter (OP:1939), in OrderPartiallyTerminated.reason (EV:130; MON:1049 comment) and in the zero-fill release reason is not produced by the live monitor; the published OrderStatusChanged statuses are OPEN, PARTIAL, COMPLETE, CANCELLED and FAILED only. Affects P3-S010, S033, S034, S041, S125. (The OSM also has no PARTIAL -> EXPIRED edge, OSM:15; A04's.)
  (added at check: P3 CHECK section B)

## 4. Full entry fill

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
  Check (P3 CHECK A1): CONFIRMED — OP:2098-2114, 1776, 1784; MON:992-994; OSM:11-20 (terminal no exits; OSM4 at OSM:27-28). Labels right (INTERPRETATION / UNKNOWN). Open point 2: section D.
- P3-S044 FACT (capital, A09 owns the method): self._fm.commit_to_used(reservation_id=fill_entry.reservation_id,
  actual_fill_price=event.avg_fill_price, actual_qty=event.filled_qty) (OP:2117-2122). The CommitResult is not read. Any exception is
  logged (log_exception + ERROR "order_placer.commit_capital_failed" with trade_id, reservation_id) and swallowed (OP:2123-2128); the
  comment states that commit_to_used "has already fired kill_switch.hard_kill before re-raising" and that "DB recording of the fill still
  proceeds so the trade row matches broker truth" (OP:2129-2135). Consequence chain as code facts: commit_to_used's BL-4 handler calls
  kill_switch.hard_kill(reason="commit_to_used failed for reservation_id=...", triggered_by="fund_manager.commit_to_used") when a kill
  switch is wired, then re-raises (capital/fund_manager.py:986-1040). What hard_kill does is A13's (pointer). A10 continues with
  record_entry_fill, the protective handoff and the registrations after a commit failure (no return in OP:2123-2135).
  Check (P3 CHECK A1): CONFIRMED — OP:2117-2135; FM:986-1040 (hard_kill call FM:1025-1028).
- P3-S045 FACT (A09 contract relevant to duplicates, call-site view): commit_adopted_entry's docstring states that a second
  commit_to_used for an already-committed reservation "finds no reservation, raises ValueError, and BL-4 fires hard_kill"
  (capital/fund_manager.py:1085-1087). INTERPRETATION: any double processing of one entry's fill through A10's handlers (P3-S043) would
  reach commit_to_used twice with the same reservation_id and, by that contract, trigger hard_kill on the second call; and a fill
  processed by A10 for a reservation already released (for example by place()'s failure route or by another component) would do the
  same. Runtime occurrence: UNKNOWN / NOT ESTABLISHED.
  Check (P3 CHECK A1): CONFIRMED — FM:1085-1087 (commit_adopted_entry docstring). INTERPRETATION + UNKNOWN labels right.
- P3-S046 FACT (trade row): self._om.record_entry_fill(trade_id, avg_fill_price=event.avg_fill_price, qty_filled=event.filled_qty,
  filled_at=event.filled_at or now_ist().isoformat()) (OP:2138-2144); exceptions logged (ERROR "order_placer.record_fill_failed") and
  swallowed (OP:2145-2150). The event values are passed without conversion (contrast: the protective call converts them with int() and
  float(), OP:2160-2161, 2168-2169). No check that filled_qty equals fill_entry.qty: a COMPLETE fill with a monitor-substituted quantity
  or price (P3-S011) is recorded as received.
  Check (P3 CHECK A1): CONFIRMED — OP:2138-2150, 2160-2161, 2168-2169.
- P3-S047 FACT (docstring): "Exceptions in commit_to_used / record_entry_fill are logged but not re-raised: the trade is open at the
  broker; the reconciler is the backstop for capital/DB drift" (OP:2094-2096). Reconciler behaviour is A12's (pointer).
  Check (P3 CHECK A1): CONFIRMED — OP:2094-2096.

### 4.2 Protective-placement handoff (OP:2152-2171) — see section 5
- P3-S048 FACT: after record_entry_fill, the handler calls _place_limit_triple_exits (LIMIT_TRIPLE) or _place_co_tgt_exit
  (CO_PLUS_TGT) with reason "entry_fill" (OP:2156-2171); details of the trigger, arguments and surrounding state in section 5
  (P3-S055 to P3-S061). No try surrounds these calls.
  Check (P3 CHECK A1): CONFIRMED — OP:2156-2171.

### 4.3 Registration with the breakeven and smart-target managers (handoff points; OP:2173-2239)
- P3-S049 FACT (breakeven, OP:2173-2199): registration requires all of: fill_entry.order_protocol == "LIMIT_TRIPLE";
  self._breakeven_manager is not None; getattr(fill_entry, "strategy_obj", None) is not None; getattr(fill_entry.strategy_obj,
  "trailing_sl_enabled", False) (OP:2174-2179). If met, it reads self._om.get_trade(trade_id) and, if the row exists, calls
  self._breakeven_manager.register_trade(trade_id, symbol, direction, entry_price=float(event.avg_fill_price),
  target_price=float(trade_row["tgt_initial"] or 0), breakeven_trigger_pct / partial_lock_trigger_pct / partial_lock_sl_pct from the
  strategy object's trailing_sl_* attributes) (OP:2180-2193); any exception logged (ERROR "order_placer.breakeven_register_failed") and
  swallowed (OP:2194-2199).
  Check (P3 CHECK A1): CONFIRMED (wording nit) — OP:2173-2199. target_price is `float(trade_row.get("tgt_initial", 0) or 0)` (OP:2189), not `trade_row["tgt_initial"]`; same effect.
- P3-S050 FACT / INTERPRETATION (reachability): (a) _FillEntry has no strategy_obj slot and nothing sets one (P3-S002), so
  getattr(fill_entry, "strategy_obj", None) is always None and the condition at OP:2177 is always false; (b) main.py does not pass
  breakeven_manager, so self._breakeven_manager is None (P1-S045). Either alone prevents the call: at the baseline the breakeven
  registration and the trailing_sl_* reads at OP:2178, 2190-2192 are unreachable (code fact; this is the caller-side answer to A02's
  "trailing_sl_* guard that may be unreachable" lead, direction section 5). The legacy audit text docs/audit/audit_05jul2026.md:669
  states the same two disablers (HISTORICAL intent/record source, line numbers of an older revision).
  Check (P3 CHECK A1): CONFIRMED — (a) OP:498-503 no slot, OP:2177; (b) main.py:3061-3087 passes no breakeven_manager, OP:577/622 default None. docs/audit/audit_05jul2026.md:669 states both disablers (HISTORICAL). Direction Rev 1 line 300 is the A02 lead cited. Open point 3: section D.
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
  Check (P3 CHECK A1): CONFIRMED — OP:2201-2240; OP:1746-1750 contrast; orders/smart_tgt_manager.py:249-264 (ValueError on duplicate; no-op when disabled); main.py:2973-2979 (enabled=True), 3071-3072. Open point 4: section D.
- P3-S052 FACT / INTERPRETATION (reachability at the baseline wiring): the smart-target registration is reached only for a fill_entry
  whose order_protocol is "CO_PLUS_TGT"; fill_entry.order_protocol is place()'s default protocol, "LIMIT_TRIPLE" at the baseline wiring
  (P1-S045, P1-S115, P2-S061). INTERPRETATION: code-effective, the smart-target registration is not reached at the baseline; if the
  protocol were CO_PLUS_TGT, it would register regardless of smart_tgt.enabled (inherited A01 C36a / A02 K-28 subject; A10 side only).
  Check (P3 CHECK A1): CONFIRMED — OP:961 order_protocol = self._default_protocol; OP:572 default "LIMIT_TRIPLE"; main.py:3061-3087 passes no default_order_protocol. INTERPRETATION label right.
- P3-S053 FACT: initial_sl and target_price for the registrations come from the trades row written at create_trade (sl_initial,
  tgt_initial; P2-S082), i.e. the pre-fill values; any fill-time target recomputation inside the protective methods is not written back by
  _handle_entry_fill (no update call in OP:2089-2239; the excluded carve-out, section 8, may add facts here later).
  Check (P3 CHECK A1): CONFIRMED — create_trade at OP:996-1005 writes sl_initial=sl_price, tgt_initial=tgt_price; no update call in OP:2089-2239. The carve-out addendum P3A-S009 now supplies the write-back fact (no write of actual_tgt_price in OP/OM); the pointer "may add facts here later" is satisfied by P3A-S009.
- P3-S054 FACT (what is not done at fill time by A10): no PositionOpened or similar event is published (no bus.publish in
  OP:1767-2239); no orders-row write; no update of trades.sl_initial / tgt_initial; no reconciliation read; no check of a kill-switch state
  before the protective handoff (absent).
  Check (P3 CHECK A1): CONFIRMED — No bus.publish, no kill-switch call/check, no orders write in OP:1767-2240 (grep).

## 5. Protective-placement handoff points (Q1 (b))

Scope: the call, its trigger condition, the arguments and state passed, and what the A10 handler does before and after. The inside of
_place_limit_triple_exits (OP:2825) and _place_co_tgt_exit (OP:3128) is A11's and is not studied here.
- P3-S055 FACT (signatures only): both methods are keyword-only with trade_id: str, fill_entry: _FillEntry, qty_filled: int,
  avg_fill_price: float, reason: str and are annotated -> None (OP:2825-2833, 3128-3136).
  Check (P3 CHECK A1): CONFIRMED — OP:2825-2833, 3128-3136.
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
  Check (P3 CHECK A1): CONFIRMED — All six rows verified (OP:1881-1896, 2071-2086, 2156-2171).
- P3-S057 FACT (state at the moment of handoff): in all six cases the fill_entry has already been popped from _fill_map; commit_to_used
  has been called (success or failure swallowed); record_entry_fill has been called (success or failure swallowed). No A10 code checks
  either outcome before handing off. The trades row is therefore OPEN if record_entry_fill succeeded, or still PENDING if it failed.
  Check (P3 CHECK A1): CONFIRMED (nit) — "OPEN if record_entry_fill succeeded, or still PENDING if it failed": more exactly, its prior status if it failed (normally PENDING; a terminal status when the trigger blocked the write, P3-S077).
- P3-S058 FACT (after the handoff): the partial handler then attempts the PARTIAL FILL alert (P3-S030); the fallback returns; the
  full-fill handler proceeds to the breakeven and smart-target registrations (4.3). The A10 handlers record no entry-side result of the
  protective call (the methods return None; nothing is read or written by the caller afterwards).
  Check (P3 CHECK A1): CONFIRMED — OP:1898-1912; OP:2087; OP:2173-2239; methods annotated -> None.
- P3-S059 FACT (exceptions at the handoff): none of the six calls is inside a try in the calling handler (OP:1880-1896, 2070-2086,
  2152-2171). Whether the called methods catch their own exceptions is A11's subject. INTERPRETATION: an exception escaping a protective
  method would skip the remaining steps of the calling handler (alert / registrations) and propagate to EventBus.publish, which logs it
  and raises EventDispatchError to the monitor (P3-S008, P3-S022); the commit and record steps would already have run.
  Check (P3 CHECK A1): CONFIRMED — No try at OP:1880-1896, 2070-2086, 2152-2171. The final hop ("raises EventDispatchError to the monitor") differs by event: see P3-S070 correction.
- P3-S060 FACT (no handoff): no protective call is made when order_protocol is neither "LIMIT_TRIPLE" nor "CO_PLUS_TGT" (no else
  branch at OP:1881-1896, 2071-2086, 2156-2171), when the event finds no _fill_map entry (P3-S021; this includes every post-restart
  entry event, P3-S019, and every timeout-queued trade, P3-S015), and on the zero-fill path (P3-S035).
  Check (P3 CHECK A1): CONFIRMED
- P3-S061 FACT (pointer): these methods reach FullEntryEngine.place_deferred_exits and the protocol place_exits (plan section 2; P5 map).
  The clamp_exit_into_band and fill-time calc_tgt_price calls on that path are EXCLUDED from this round (section 8).
  Check (P3 CHECK A1): CONFIRMED — Pointer: orders/full_entry_engine.py:121, 200, 206.

## 6. B1 entry cancels (entry-side consequences)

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
  | R4 _handle_partial stuck timeout :960 (:942-978) | legs other than SL/TGT/EOD (:944); an ENTRY leg returns earlier at :940 only when `first_partial` is true (:904, :911); an ENTRY leg seen PARTIAL on a later poll (for example when the R3 _handle_terminal raised before the transition/untrack; the :1037 publish has no try) falls through to this timeout path; INTERPRETATION: in practice the "" leg | partial_fill_timeout elapsed | _handle_terminal(CANCELLED) (:968) | CRITICAL log; _fire_orphan (:970-977) |
  | R5 _check_fill_timeout :1107 (method :1074-1126; called from _handle_open :880) | legs other than SL/TGT/EOD (:1085) | entry OPEN longer than fill_timeout (:1097) | _safe_transition(CANCELLED) directly (:1113); untrack -> OrderStatusChanged(CANCELLED) | _safe_transition(FAILED) (:1123), untrack, on_orphan callback (:1125-1126) -> OrderStatusChanged(FAILED) |
  | R6 _check_price_movement_cancel :1192 (method :1128-1207; called from _handle_open :881) | leg == "ENTRY" only (:1149) | remaining reward / risk below min_pending_rr (FIX-141, :1130-1145; skipped when min_pending_rr <= 0, :1147) | _safe_transition(CANCELLED) directly (:1198); untrack -> OrderStatusChanged(CANCELLED) | ERROR log only (:1200-1207); no transition, no event; order stays watched |
  R3 and R4 publish OrderPartiallyTerminated only if entry.filled_qty > 0 (MON:1033); with a zero recorded fill the zero-fill path
  follows.
  The trigger settings (fill_timeout_sec, partial_fill_timeout_minutes, force-close time, min_pending_rr) are passed to the monitor at
  main.py:3004-3011; they are A04/A02 subjects (keys listed, not studied, section 10).
  (corrected at check: P3 CHECK A1, P3-S062 (R4 qualifier))
  Check (P3 CHECK A1): CORRECTED (R4 qualifier) — Routes R1-R6 verified (MON:530-590, 794-867, 883-978, 1074-1126, 1128-1207; main.py:1761-1774, 3004-3011). Correction to R4: the ENTRY-leg return at MON:940 happens only when `first_partial` is true (MON:904, 911); an ENTRY leg seen PARTIAL on a later poll (for example when the R3 _handle_terminal raised before the transition/untrack, MON:1037 publish has no try) falls through to the R4 timeout path. "In practice the '' leg" should be INTERPRETATION. Also R3/R4 publish OrderPartiallyTerminated only if entry.filled_qty > 0 (MON:1033); with a zero recorded fill the zero-fill path follows.
  Draft wording (the lines changed at check; every other line as above):
  > | R4 _handle_partial stuck timeout :960 (:942-978) | legs other than SL/TGT/EOD (:944); an ENTRY leg returns earlier at :940, so in practice the "" leg | partial_fill_timeout elapsed | _handle_terminal(CANCELLED) (:968) | CRITICAL log; _fire_orphan (:970-977) |
- P3-S063 FACT / INTERPRETATION (A10 consequence of a successful cancel with no fill, R1, R2, R5, R6): OrderStatusChanged(CANCELLED,
  qty_filled 0) -> OrderManager writes the orders row CANCELLED (section 7) -> OrderPlacer zero-fill path: fill-map entry popped,
  FundManager.release(reservation_id, reason "entry_cancelled_zero_fill") and trades.status "FAILED"; no alert (CANCELLED is not in the
  alert condition, OP:1975) (P3-S035, P3-S036). The trade row therefore records a system-initiated cancel (timeout, shutdown, force-close,
  pending-R:R) as FAILED.
  Check (P3 CHECK A1): CONFIRMED — reason string f"entry_{status.lower()}_zero_fill" = "entry_cancelled_zero_fill" (OP:1993).
- P3-S064 FACT / INTERPRETATION (successful cancel with a partial fill): R3 and R4 go through _handle_terminal and so publish
  OrderPartiallyTerminated first -> OrderPlacer _on_order_partially_terminated (section 2.1: commit_to_used, record_entry_fill OPEN,
  protective handoff). R1, R2, R5 and R6 call _safe_transition directly, so no OrderPartiallyTerminated is published; if the watched
  entry's filled_qty is > 0 (possible for R1 and R2, which take every watched ENTRY leg; R5 and R6 run from _handle_open, i.e. an OPEN
  poll), the OrderStatusChanged(CANCELLED, qty_filled > 0) reaches OrderPlacer's fallback partial path (P3-S038: commit, record OPEN,
  protective handoff with avg price 0.0 if the event carries None). The quantity A10 commits and records is the monitor's last polled
  filled_qty (entry.filled_qty), not a broker figure read after the cancel (MON:895-897, 1044; P3-S011). Whether the broker filled more
  between that poll and the cancel: UNKNOWN / NOT ESTABLISHED.
  Check (P3 CHECK A1): CONFIRMED — MON:564, 840, 1113, 1198 direct transitions; MON:895-897, 1044. UNKNOWN label right.
- P3-S065 FACT / INTERPRETATION (cancel failure on R5): the monitor transitions the order to FAILED although the cancel was not
  confirmed (MON:1116-1126). OrderStatusChanged(FAILED, qty_filled 0, rejection_reason = the broker status message if any) reaches
  OrderPlacer's zero-fill path: release of the reservation, trades.status FAILED, and the "ORDER REJECTED — <symbol>" alert with body
  "Broker rejected entry order after placement" (OP:1975-1989) — for an order whose cancel failed, which the monitor itself treats as an
  orphan (on_orphan -> soft_kill, main.py:825-829; A13). The fill-map entry is popped and the order is untracked (MON:1124), so a later
  fill of that order reaches no A10 handler in this session. INTERPRETATION: A10 then holds no reservation, a FAILED trade row and no
  fill routing for an order that may still be live at the broker; recovery is A12's (reconciler) and A04's (orphan handling) subject.
  Check (P3 CHECK A1): CONFIRMED — MON:1116-1126; rejection_reason = entry.status_message from the last (OPEN) poll (MON:766, 1328-1333); OP:1975-1989 alert text "Broker rejected entry order after placement."; main.py:825-829 soft_kill.
- P3-S066 FACT / INTERPRETATION (cancel failure on R3 and R4): _fire_orphan untracks the order and publishes nothing (MON:871-875).
  A10's fill-map entry stays in memory (no pop), the reservation stays held, the trades row stays PENDING, and the partly filled
  position has no A10 protective handoff. Because the order is untracked, no later monitor event will reach A10 for it in this session.
  INTERPRETATION: the fill-map entry is then stale until process exit.
  Check (P3 CHECK A1): CONFIRMED — MON:871-875 (also fires on_orphan -> soft_kill, main.py:825-829).
- P3-S067 FACT (cancel failure on R1, R2, R6): no transition and no event: A10 state is unchanged (fill-map entry kept, reservation held,
  trade PENDING). For R6 the order stays watched and its later events reach A10 normally. For R1 the process is shutting down; for R2 the
  order stays watched (only the successful branch untracks, MON:841).
  Check (P3 CHECK A1): CONFIRMED — R2 force-close fires once per day (MON:812-818), so a failed R2 cancel is not retried by R2; later events of the still-watched order reach A10 normally.
- P3-S068 FACT (thread context): R2 to R6 run inside the monitor's poll cycle (MON:602-630); R1 runs in the thread that calls main.py
  _shutdown, before order_monitor.stop() (main.py:1767-1774). INTERPRETATION: during shutdown R1's events can reach OrderPlacer's
  handlers on the shutdown thread while the poll thread may still be publishing; the handlers' only shared-state guard is
  _fill_map_lock (P3-S007). Runtime interleaving: UNKNOWN / NOT ESTABLISHED.
  Check (P3 CHECK A1): CONFIRMED — MON:602-630 (R2 at MON:615 runs before the per-order loop, outside the per-order try at MON:623); main.py:1767-1774.
- P3-S069 FACT (other monitor entry-side actions that are not cancels; pointers): OrderMonitor._cleanup_orphaned_pending_trades
  (MON:340-385) only logs PENDING trades that have no orders rows ("DETECT-ONLY: never FAILED, never release", MON:371-374) and defers
  them to the reconciler's tag-correlation recovery (A12). The eod_squareoff pending-entry cancels counted by EodSquareoffComplete
  (EV:172-192) are A12's (pointer; not traced here).
  Check (P3 CHECK A1): CONFIRMED — MON:340-385 (DETECT-ONLY MON:371-374); EV:172-192. Note: the rehydrate_from_store docstring (MON:400-403) still says orphans "must be marked FAILED with capital released" — stale intent text vs MON:346-357 (A04's; mention only).
- P3-S070 FACT (exceptions from A10 back to the monitor): the monitor's poll-cycle catch (MON:623-630, "order_monitor.process_order_failed")
  applies only to exceptions escaping _process_order. For OrderStatusChanged, the publish is wrapped in _safe_transition's own try
  (MON:1311-1349): an EventDispatchError from a failing A10 handler (for example the fallback path's protective call, P3-S040) is
  logged as "order_monitor.status_changed_publish_failed" and swallowed there, and the caller then continues (for example untrack at
  MON:565, 841, 1070, 1114, 1199). For OrderFilled (MON:999-1012) and OrderPartiallyTerminated (MON:1037-1051) there is no try: the
  EventDispatchError propagates out of _handle_complete / _handle_terminal to the poll-cycle catch, skipping untrack (MON:1020) after
  OrderFilled, and skipping the terminal transition and untrack (MON:1064-1070) after OrderPartiallyTerminated (so the order stays
  watched; the re-publish is the A04 MO-26 subject). The OSM transition that triggered the publish is not reversed (MON:1309-1310) for
  OrderFilled and OrderStatusChanged; for OrderPartiallyTerminated the terminal transition has not yet happened. For R1 (shutdown) and
  R2 there is no OrderFilled / OrderPartiallyTerminated publish, so nothing propagates. INTERPRETATION: the event is not re-delivered
  to A10. The monitor-side consequences (watch-list state) are A04's.
  (corrected at check: P3 CHECK A1, P3-S070; P3-M02)
  Check (P3 CHECK A1): CORRECTED — The poll-cycle catch (MON:623-630) applies only to exceptions escaping _process_order. For OrderStatusChanged, the publish is wrapped in _safe_transition's own try (MON:1311-1349): an EventDispatchError from a failing A10 handler (for example the fallback path's protective call, P3-S040) is logged as "order_monitor.status_changed_publish_failed" and swallowed there, and the caller then continues (for example untrack at MON:565, 841, 1070, 1114, 1199). For OrderFilled (MON:999-1012) and OrderPartiallyTerminated (MON:1037-1051) there is no try: the EventDispatchError propagates out of _handle_complete / _handle_terminal to the poll-cycle catch, skipping untrack (MON:1020) after OrderFilled, and skipping the terminal transition and untrack (MON:1064-1070) after OrderPartiallyTerminated (so the order stays watched; the re-publish is the A04 MO-26 subject). "The OSM transition is not reversed" is right for OrderFilled and OrderStatusChanged; for OrderPartiallyTerminated the terminal transition has not yet happened. For R1 (shutdown) and R2 there is no OrderFilled/OrderPartiallyTerminated publish, so nothing propagates. Monitor-side consequences remain A04's.
  Draft wording:
  > - P3-S070 FACT (exceptions from A10 back to the monitor): the monitor's poll cycle catches any exception from _process_order and logs
  > "order_monitor.process_order_failed" (MON:623-630); an EventDispatchError raised by a failing A10 handler (P3-S022) is therefore logged
  > by the monitor. The OSM transition that triggered the publish is not reversed (MON:1309-1310). INTERPRETATION: the event is not
  > re-delivered to A10. The monitor-side consequences (watch-list state) are A04's.
- P3-M02 FACT (correction carried as a missed fact, see P3-S070): publish failures reach different catchers by event: OrderStatusChanged inside MON _safe_transition (MON:1311-1349, swallowed, caller continues); OrderFilled and OrderPartiallyTerminated to the poll-cycle catch (MON:623-630), skipping untrack (MON:1020) or the terminal transition and untrack (MON:1064-1070). A10 consequence: an exception from an A10 protective call on the fallback path never reaches the monitor's poll loop; on the full-fill and partial-terminated paths it leaves the order watched (the A01 M-08 / A04 MO-26 subjects; A10 side only).
  (added at check: P3 CHECK section B)
- P3-M06 FACT / INTERPRETATION (duplicate cancels, no duplicate A10 event): _handle_open runs R5 and then R6 on the same entry in the same call (MON:880-881); after R5 has already cancelled (or failed) the order, R6 can issue a second cancel_order on it; any second transition is terminal -> terminal and returns False without publishing (MON:1250-1262), so no second event reaches A10. Brief section 2 asks for repeated events; this is the only repeated-cancel path found.
  (added at check: P3 CHECK section B)

## 7. OrderManager entry-lifecycle writes

A03 owns the schema and StateStore (tables, columns, constraints named only). P2 section 7 covers create_trade, insert_order,
insert_orders_atomic and the transaction primitive (P2-S080 to P2-S094); not repeated.

### 7.1 OrderStatusChanged writer (OM:148-171)
- P3-S071 FACT: OrderManager._on_order_status_changed(event) calls self.update_order_status(broker_order_id=event.broker_order_id,
  status=event.status, qty_filled=event.qty_filled, avg_fill_price=event.avg_fill_price, rejection_reason=getattr(event,
  "rejection_reason", None), filled_at=now_ist().isoformat() if event.status == "COMPLETE" else None) (OM:154-163). Any exception is
  logged at ERROR "order_manager.on_order_status_changed_failed" with internal_order_id, broker_order_id, status, error, and swallowed
  (OM:164-171; docstring: "a DB write failure must not crash order_monitor", OM:150-152). It is called for every OrderStatusChanged
  (OPEN, PARTIAL, COMPLETE, terminal), for every leg, not only the entry.
  Check (P3 CHECK A1): CONFIRMED — OM:148-171.
- P3-S072 FACT: The event's status is written as given; the handler does not filter, map or validate it (OM:156-163). filled_at for
  COMPLETE is the handler's own now_ist(), not a broker time and not OrderFilled.filled_at (OM:155).
  Check (P3 CHECK A1): CONFIRMED — OM:155-163.
- P3-S073 FACT (orders status values, A03 constraint named only): the orders.status CHECK lists PENDING, SUBMITTED, OPEN, PARTIAL,
  COMPLETE, CANCELLED, FAILED, EXPIRED, UNKNOWN_IN_FLIGHT, TRIGGER_PENDING, 'TRIGGER PENDING' and not REJECTED
  (core/schema.sql:343-346). INTERPRETATION: an OrderStatusChanged with status "REJECTED" would fail the CHECK inside the UPDATE and be
  logged and swallowed by P3-S071; the live monitor does not publish REJECTED (P3-S034).
  Check (P3 CHECK A1): CONFIRMED — core/schema.sql:343-346.

### 7.2 update_order_status (OM:726-752)
- P3-S074 FACT: One transaction: UPDATE orders SET status = ?, qty_filled = ?, avg_fill_price = ?, rejection_reason =
  COALESCE(?, rejection_reason), filled_at = COALESCE(?, filled_at), updated_at = now WHERE order_id = broker_order_id (OM:736-752). No
  WHERE condition on the current status, no rowcount check, no return value (absent). Callers (non-test): OM:156 and
  orders/order_reconciler.py:4593 (A12 pointer).
  Check (P3 CHECK A1): CONFIRMED — OM:726-752; callers OM:156, orders/order_reconciler.py:4593 (non-test git grep).
- P3-S075 FACT / INTERPRETATION: (a) avg_fill_price is overwritten unconditionally, so an event carrying None (no fill, or the monitor's
  average not > 0, MON:1324-1326) writes NULL over any earlier value; qty_filled is likewise overwritten; (b) there is no terminal-status
  guard on orders (the only trigger in core/schema.sql is trg_trades_terminal_status_guard on trades, :291-300), so a later event can
  change a terminal orders status; whether the publisher can emit one after a terminal transition is A04's (the OSM rejects transitions
  out of terminal states, broker/order_state_machine.py:10-24); (c) an event whose broker_order_id has no orders row (or is "" — the
  monitor sends "" when it has no watch entry, MON:1312-1318) updates zero rows silently. For the entry leg, place() writes the orders row
  (P2-S091 step 5) before it calls track() (step 6), so monitor events for a newly placed entry find the row (INTERPRETATION from the
  order of calls).
  Check (P3 CHECK A1): CONFIRMED — (a)-(c) verified; only CREATE TRIGGER in core/schema.sql is :291; OSM:11-28; MON:1312-1318.

### 7.3 record_entry_fill (OM:393-432) and latency (OM:434-506)
- P3-S076 FACT: record_entry_fill(trade_id, avg_fill_price, qty_filled, filled_at) runs one transaction: UPDATE trades SET status =
  'OPEN', entry_actual_price = avg_fill_price, entry_time = filled_at, qty_filled = qty_filled, updated_at = now WHERE trade_id = ?
  (OM:408-421); logs INFO "entry_fill_recorded" (OM:422-429); then calls _compute_and_store_latency(trade_id, filled_at) (OM:432). No
  input validation, no WHERE condition on the current trade status, no rowcount check (absent). Exceptions from the UPDATE propagate to the
  caller (all three A10 callers catch them, sections 2-4).
  Check (P3 CHECK A1): CONFIRMED — OM:393-432.
- P3-S077 FACT / INTERPRETATION (status transitions it can make): the UPDATE sets 'OPEN' from any non-terminal status (PENDING,
  PENDING_FILL, UNKNOWN_IN_FLIGHT, PARTIAL, EXITING, OPEN). From a terminal status (CLOSED, CLOSED_MANUAL, FAILED, CANCELLED, REJECTED*)
  the trades trigger raises (RAISE(ABORT) -> sqlite3.IntegrityError per the schema comment, core/schema.sql:286-300); the A10 caller logs
  and swallows it. INTERPRETATION: a fill processed for a trade already marked FAILED (for example by place()'s failure route) is not
  recorded on the trade row, while commit_to_used and the protective handoff still run (sections 4-5). Whether this occurs: UNKNOWN / NOT
  ESTABLISHED.
  Check (P3 CHECK A1): CONFIRMED — core/schema.sql:286-300 (trigger fires only when NEW.status <> OLD.status; 'OPEN' differs from every terminal status, so it always raises from a terminal one); the whole UPDATE statement is aborted, so entry_actual_price/qty_filled are not written either. Open point 9: section D.
- P3-S078 FACT: The OMgr4 locked decision says record_entry_fill sets the columns "in one transaction" (OM:17-19); the latency
  columns are written afterwards in a second, separate transaction (OM:487-495). The trade row is therefore OPEN before the latency columns
  are written; a latency failure does not undo the fill record.
  Check (P3 CHECK A1): CONFIRMED — OM:17-19 vs OM:487-495.
- P3-S079 FACT (_compute_and_store_latency): reads trades.signal_id (OM:461-464), signals.received_at for that signal (OM:467-471), and
  the placed_at of `SELECT placed_at FROM orders WHERE trade_id = ? AND leg = 'ENTRY'` via fetch_one (OM:473-476); computes
  signal_to_order_ms, order_to_fill_ms, total_latency_ms clamped at 0 (OM:454-458, 482-484); writes them if any is not None
  (OM:486-495). Any exception is logged at DEBUG "latency_compute_failed" and swallowed (OM:505-506). INTERPRETATION: placed_at is the DB
  insert time after the broker call returned (P2-S090) and filled_at is the time the monitor detected the fill (MON:997, 1010) or now_ist()
  on the fallback path (OP:2061), so order_to_fill_ms measures from local persistence to local detection, not broker timestamps.
  Check (P3 CHECK A1): CONFIRMED — OM:454-506; placed_at P2-S090; filled_at MON:997/1010, MON:1035 (partial path, via event.filled_at), OP:2061 (fallback).

### 7.4 update_trade_status, link_signal_trade, get_trade, get_orders_for_trade
- P3-S080 FACT: update_trade_status(trade_id, status): one transaction, UPDATE trades SET status = ?, updated_at = ? WHERE trade_id = ?
  (OM:709-716). No Python-side status validation or rowcount check (absent). The trades CHECK accepts PENDING, PENDING_FILL, OPEN,
  PARTIAL, EXITING, CLOSED, CLOSED_MANUAL, CANCELLED, FAILED, UNKNOWN_IN_FLIGHT or a value matching 'REJECTED*' (core/schema.sql:158-161);
  the terminal trigger forbids changing a terminal status (core/schema.sql:291-300). A10 callers in the entry lifecycle: OP:1065
  ("PENDING", P1), OP:1449 ("UNKNOWN_IN_FLIGHT", P2-S052), OP:2005 ("FAILED", zero-fill, P3-S035), OP:4448 (final_status of
  _handle_placement_failure, P2). INTERPRETATION: the zero-fill FAILED write raises only if the trade is already in a different terminal status (caught and
  logged, OP:2009-2014); FAILED -> FAILED passes the trigger (core/schema.sql:286, 297, "WHEN NEW.status <> OLD.status").
  (corrected at check: P3 CHECK A1, P3-S080 (minor))
  Check (P3 CHECK A1): CORRECTED (minor) — Facts and callers confirmed (OM:709-716; OP:1065, 1449, 2005, 4448). The INTERPRETATION needs the trigger's same-status exemption: the FAILED write raises only if the trade is already in a different terminal status; FAILED -> FAILED passes (core/schema.sql:286, 297, "WHEN NEW.status <> OLD.status").
  Draft wording:
  > - P3-S080 FACT: update_trade_status(trade_id, status): one transaction, UPDATE trades SET status = ?, updated_at = ? WHERE trade_id = ?
  > (OM:709-716). No Python-side status validation or rowcount check (absent). The trades CHECK accepts PENDING, PENDING_FILL, OPEN,
  > PARTIAL, EXITING, CLOSED, CLOSED_MANUAL, CANCELLED, FAILED, UNKNOWN_IN_FLIGHT or a value matching 'REJECTED*' (core/schema.sql:158-161);
  > the terminal trigger forbids changing a terminal status (core/schema.sql:291-300). A10 callers in the entry lifecycle: OP:1065
  > ("PENDING", P1), OP:1449 ("UNKNOWN_IN_FLIGHT", P2-S052), OP:2005 ("FAILED", zero-fill, P3-S035), OP:4448 (final_status of
  > _handle_placement_failure, P2). INTERPRETATION: the zero-fill FAILED write raises if the trade is already terminal (caught and logged,
  > OP:2009-2014).
- P3-S081 FACT: link_signal_trade(signal_id, trade_id): one transaction, UPDATE signals SET trade_id = ? WHERE signal_id = ?
  (OM:718-724); no rowcount check; caller place() OP:1028 (P1-S063). Not called by the fill or status handlers.
  Check (P3 CHECK A1): CONFIRMED — OM:718-724; OP:1028.
- P3-S082 FACT: get_trade(trade_id) returns dict(row) of SELECT * FROM trades WHERE trade_id = ? or None (OM:756-761); no exception
  handling inside. A10 entry-side callers: OP:2181 (breakeven registration, unreachable, P3-S050) and OP:2210 (smart-target registration,
  P3-S051); OP:2314 is _handle_exit_fill (A11 pointer).
  Check (P3 CHECK A1): CONFIRMED — OM:756-761; OP:2181, 2210, 2314 (other callers inside OM: OM:550, 707).
- P3-S083 FACT: get_orders_for_trade(trade_id) returns SELECT * FROM orders WHERE trade_id = ? ORDER BY placed_at as dicts (OM:763-769).
  It is not called by the A10 entry-side handlers; its OP callers are retry_tgt_for_trade (OP:2698, via a store argument), _verify_exits_placed
  (OP:4249) and _cancel_oco_siblings (OP:4492) — A11 pointers.
  Check (P3 CHECK A1): CONFIRMED — OM:763-769; OP:2698 (store.get_orders_for_trade, a StateStore method of the same name, not OM's), 4249, 4492.
- P3-S084 FACT (pointers, A11): record_exits_verification and close_trade (OM:508 on) are not studied here.
  Check (P3 CHECK A1): CONFIRMED — Pointer.
- P3-S085 FACT (transactions and ordering on a fill): within one OrderFilled delivery the A10 writes are, in order: (1) OrderManager orders
  row COMPLETE — in the earlier OrderStatusChanged delivery for the COMPLETE transition (P3-S011, P3-S012); (2) FundManager ledger COMMIT
  (A09, inside commit_to_used); (3) trades row OPEN (record_entry_fill transaction); (4) trades latency columns (second transaction);
  then the protective handoff (A11). Each is a separate transaction; there is no transaction spanning capital and trade row (absent).
  Check (P3 CHECK A1): CONFIRMED — Sequence verified (MON:992 then 999; OP:2117-2150; OM:409-421, 487-495).

## 8. Correlation and EXCLUDED call sites

### 8.1 Correlation of order events to trade, signal and reservation
- P3-S086 FACT (identifier chain, in-session): signal_id -> trade_id: trades.signal_id at create_trade (P2-S082) and signals.trade_id via
  link_signal_trade (P3-S081); trade_id -> reservation_id: trades.reservation_id (P2-S082) and _FillEntry.reservation_id (P2-S060);
  broker order -> trade: orders.order_id (broker id, primary key) with orders.trade_id (P2-S084/P2-S085); event -> trade: the
  event's internal_order_id is the _fill_map key, whose value carries trade_id and reservation_id (P3-S020, P3-S024, P3-S033). The
  internal id is PlacedOrder.internal_order_id, generated per adapter place_order call as "ord_" + uuid4 hex (core/ids.py:60-66;
  broker/zerodha_adapter.py:605; A04) and passed to track() as the watch key (P2-S060). It is not stored in the database (OM:14-16).
  Check (P3 CHECK A1): CONFIRMED — core/ids.py:60-66; broker/zerodha_adapter.py:605; OM:14-16.
- P3-S087 FACT: A10's handlers correlate on internal_order_id only. They do not compare event.broker_order_id, symbol, side or quantity
  with the fill-map entry or with the orders row (absent; OP:1774-1786, 1809-1833, 1942-1963, 2098-2122).
  Check (P3 CHECK A1): CONFIRMED
- P3-S088 FACT (stability across retries): each pass of place()'s retry loop that reaches the adapter calls place_order afresh (P2 section
  5), and each adapter call generates a new internal id (broker/zerodha_adapter.py:605). Only the EntryResult of the attempt that returns
  is put into _fill_map (OP:1588-1607). INTERPRETATION: an earlier attempt that produced a broker order but ended in an exception would
  have no fill-map entry and no watch from place(), so its events would not be correlated by A10 (P2-S092(d) records the adapter-side
  question as UNKNOWN / NOT ESTABLISHED).
  Check (P3 CHECK A1): CONFIRMED — Relies on P2 section 5; adapter id generation at broker/zerodha_adapter.py:605.
- P3-S089 FACT (stability across partial fills): the same watch entry, and so the same internal_order_id, is used for every PARTIAL poll
  and the final COMPLETE or terminal event of one order (MON:883-908, 981-1012, 1022-1064; A04). A10 receives a single event at
  COMPLETE or termination carrying the cumulative quantity (P3-S023).
  Check (P3 CHECK A1): CONFIRMED — MON:883-908, 981-1012, 1022-1064.
- P3-S090 FACT (stability across restart): after restart both the monitor and rehydrate_fill_map use the broker order id as the
  internal id (P3-S017, P3-S019); ENTRY rows are not put back into _fill_map. The trade_id and reservation_id are not recoverable from an
  event for a rehydrated ENTRY order through A10 (P3-S019).
  Check (P3 CHECK A1): CONFIRMED
- P3-S091 FACT (event with no matching entry): dropped silently by all three handlers, with no log, metric or alert in OrderPlacer
  (P3-S021). OrderManager's writer still runs for OrderStatusChanged (P3-S071) and matches on broker id.
  Check (P3 CHECK A1): CONFIRMED
- P3-S092 FACT (broker tag, pointer): the entry order's broker tag is truncate_tag_for_broker(tag or trade_id), i.e. the first 16
  characters of the trade_id when no tag is passed (P2-S038; core/ids.py:104-124). A10's fill and status handlers do not use the tag. The
  monitor's orphan cleanup docstring says the reconciler correlates crashed PENDING trades "to its broker order by tag" (MON:351-354;
  A12 pointer). INTERPRETATION: the 16-character tag keeps "trd_" plus 12 hexadecimal characters of the trade id, so it is a truncated,
  not a full, identifier.
  Check (P3 CHECK A1): CONFIRMED — core/ids.py:104-124 (tag[:16]); MON:351-354.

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
  Check (P3 CHECK A1): CONFIRMED — Enclosing methods verified: OPL:324/346 in place_exits (OPL:270), OPL:560 in place_tgt_only (OPL:527); OP:2715 in retry_tgt_for_trade (OP:2660); OP:2872 in _place_limit_triple_exits (OP:2825); OP:3166 in _place_co_tgt_exit (OP:3128); OP:3565 in _retry_limit_triple_exits (OP:3491); _compute_tgt OP:4387-4389.

## 9. Restart and recovery (entry side)

- P3-S094 FACT (in-memory entry-stage state lost on restart): _fill_map (P3-S006), _timeout_recovery_queue (P1-S040, P3-S013) and the
  link from internal_order_id to trade/reservation (P3-S086) exist only in memory. rehydrate_fill_map restores only SL/TGT/EOD rows
  (P3-S017); no code restores ENTRY rows or the timeout queue (git grep: the queue's only writer is OP:1457-1463; no loader exists).
  Check (P3 CHECK A1): CONFIRMED — Queue writer only OP:1458 (grep).
- P3-S095 FACT (durable entry-stage state available at restart): trades rows (status PENDING_FILL / PENDING / UNKNOWN_IN_FLIGHT / OPEN /
  FAILED ..., reservation_id, qty_planned, entry_target_price, sl_initial, tgt_initial; P2-S082), orders rows for entries that reached
  persistence (broker id, status as last written by OrderManager, qty_filled, avg_fill_price; P3-S074), signals.trade_id, and the A09
  ledger (fm_ledger; A09). Nothing durable records the internal_order_id or the fill-map content (OM:14-16).
  Check (P3 CHECK A1): CONFIRMED
- P3-S096 FACT / INTERPRETATION (entry orders still working at restart): the monitor re-watches them under the broker id (P3-S019);
  their fill, partial-termination or terminal events find no _fill_map entry and are ignored by OrderPlacer (P3-S019, P3-S021), so A10
  makes no commit_to_used, no record_entry_fill, no release and no protective handoff for them; OrderManager still updates their orders
  rows. The rehydrate docstring gives the reason for skipping ENTRY rows (P3-S018) and points to fund_manager.rehydrate_from_open_trades
  for capital; A09's commit_adopted_entry docstring says that replay covers only OPEN/PARTIAL trades and that crashed PENDING /
  UNKNOWN_IN_FLIGHT entries are recovered by the reconciler's tag-correlation pass (capital/fund_manager.py:1042-1050; A09/A12
  pointers). Which component closes the gap for a working ENTRY order whose trade row is PENDING at restart, and with what result, is
  A12's subject; at the A10 level it is not handled.
  Check (P3 CHECK A1): CONFIRMED — FM:1042-1050. INTERPRETATION label right. See P3-M03 for the post-restart cancel-route consequence.
- P3-S097 FACT (startup order, call sites only): main.py runs fund_manager.rehydrate_from_open_trades (main.py:2815), later
  order_monitor.rehydrate_from_store (main.py:3952) and order_placer.rehydrate_fill_map (main.py:3955), then order_monitor.start() and
  order_reconciler.start() (main.py:3960-3961), asserts that the synchronous startup reconcile has run (main.py:3968-3971), then starts the
  signal processor (main.py:3974). A01/A12 own that sequence.
  Check (P3 CHECK A1): CONFIRMED — main.py:2815, 3952, 3955, 3960-3961, 3968-3971, 3974.
- P3-S098 FACT (timeout-queued trades): a trade queued at OP:1457-1463 is held in memory only; after restart it is a trades row with
  status UNKNOWN_IN_FLIGHT (if the best-effort status write succeeded, P2-S052) or PENDING, with no orders row from place(). Its recovery
  is the reconciler's (A12; A04 CS-08 records that the reconciler is built without the placer, so get_timeout_recovery_trades is not read in
  production wiring — inherited item, not re-examined here).
  Check (P3 CHECK A1): CONFIRMED — OP:1448-1463.
- P3-S099 UNKNOWN / NOT ESTABLISHED: whether any entry order was working at a restart in production, and what happened to it; no
  database, log or broker evidence was read.
  Check (P3 CHECK A1): CONFIRMED
- P3-M03 FACT / INTERPRETATION (B1 routes on rehydrated ENTRY orders after restart; entry-side consequence): a rehydrated watch entry carries leg = the orders row's leg ("ENTRY"), placed_at = orders.placed_at (MON:452-456, 463-472), filled_qty 0 and tgt_price/sl_price 0.0 (defaults MON:66-71). Therefore R5 (fill timeout, MON:1085-1113) cancels any rehydrated working entry older than fill_timeout_sec at its first OPEN poll; R3 cancels it at its first PARTIAL poll (MON:904-930); R1/R2 also take it; R6 is skipped (MON:1151, tgt/sl 0). Every resulting event carries internal_order_id = broker id and is dropped by OrderPlacer (P3-S019, P3-S021): no release (no reservation in memory, OP:790-794), no trade-status write (the trade row keeps its pre-restart status, for example PENDING), no protective handoff for a partial; OrderManager still writes the orders row CANCELLED (or FAILED on an R5 cancel failure, which also fires on_orphan -> soft_kill, main.py:825-829). Runtime occurrence: UNKNOWN / NOT ESTABLISHED. Recovery is A12's.
  (added at check: P3 CHECK section B)

## 10. Configuration keys read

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
  Check (P3 CHECK A1): CONFIRMED — config/system_config.yaml:642-644; core/config_loader.py:1687-1689; OP:1749, 2204-2208, 2230-2231; main.py:3072.
- P3-S101 FACT (monitor settings that trigger the B1 cancel routes; consumer is A04's monitor, listed for the entry-flow view only):
  order_monitor fill_timeout_sec (committed 60, config/system_config.yaml:194; validator >= 5, core/config_loader.py:415-428);
  partial_fill_timeout_minutes (committed 5, yaml:739); force_close_time (committed "15:15", yaml:740); entry_gate.min_pending_rr
  (committed 1.0, yaml:660; schema default 0.0, core/config_loader.py:1809); wired at main.py:3004-3011. Production-effective values:
  UNKNOWN / NOT ESTABLISHED.
  Check (P3 CHECK A1): CONFIRMED — config/system_config.yaml:194, 739, 740, 660; core/config_loader.py:415-429, 1809; main.py:3004-3011 (min_pending_rr from app_config.system.entry_gate). Production-effective UNKNOWN correctly labelled.
- P3-S102 FACT: No configuration key controls whether A10 commits, releases, records the fill or hands off to protection; those steps
  are unconditional in the handlers (OP:1849, 1867, 1991, 2005, 2040, 2057, 2118, 2139).
  Check (P3 CHECK A1): CONFIRMED

## 11. Inherited items in scope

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
  Check (P3 CHECK A1): CONFIRMED — MON:989-992, 1322-1326, 1006-1007; the watch entry's fill figures are written only at MON:895-897 (_handle_partial). Open point 8: section D.
- P3-S104 FACT (A04 MO-26 / A01 M-08, A10 side): A10's partial and status handlers pop the fill-map entry before any step that can raise
  (OP:1810-1811, 1943-1944), and the only uncaught steps are the protective calls (P3-S059). INTERPRETATION: if the monitor re-publishes
  an OrderPartiallyTerminated after a raising first delivery (the A04 subject of MO-26), the second delivery finds no entry and is dropped
  (P3-S021), so A10 does not commit or record twice; the trade's protective handoff is then not retried by A10. For OrderFilled, the
  monitor does not re-publish after the COMPLETE transition (P3-S070), so a raising A10 handler leaves no second chance either.
  Check (P3 CHECK A1): CONFIRMED — OP:1810-1811, 1943-1944, 2099-2100. INTERPRETATION consistent with MON:1033-1070 and MON:1250-1262 (COMPLETE -> COMPLETE returns False, no re-publish of OrderFilled).
- P3-S105 FACT (A04 MO-03, A10 side): the ORDER REJECTED alert body uses event.rejection_reason or the status (OP:1977); the monitor
  fills rejection_reason from entry.status_message (MON:1328-1333), whose source is the A04 subject of MO-03. INTERPRETATION: if no
  broker text reaches the monitor, the alert's "Reason:" line shows the status word ("FAILED").
  Check (P3 CHECK A1): CONFIRMED — OP:1977; MON:766, 1328-1333.
- P3-S106 FACT (A04 MO-02, A10 side): A10's zero-fill decision tests event.qty_filled <= 0 only (OP:1963) and does not query the broker;
  if a fill reported on a CANCELLED or REJECTED row is not recorded by the monitor (the A04 subject of MO-02), A10 takes the zero-fill
  path (release, FAILED) for that entry.
  Check (P3 CHECK A1): CONFIRMED — OP:1963; MON:895-897 (fill recorded only on PARTIAL polls), MON:779-783.
- P3-S107 FACT (A03 R-06 / A04 MO-11, A10 side): the EOD CO-cancel marker row is inserted with leg 'EOD' and status 'OPEN'
  (orders/eod_squareoff.py:1219-1232; A12's file), a status in the rehydration query (SS:1074-1075); rehydrate_fill_map would therefore
  insert an EOD _FillEntry keyed by that synthetic order id after a restart (OP:818-833) — an exit-leg row (A11/A12 consequence; pointer).
  The marker's comment expects capital release through _on_order_status_changed (orders/eod_squareoff.py:1209-1214); A10's handler skips
  non-ENTRY legs (OP:1948-1959).
  Check (P3 CHECK A1): CONFIRMED — orders/eod_squareoff.py:1209-1232; SS:1074-1075; OP:818-833; OP:1948-1959.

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
  Check (P3 CHECK A1): CONFIRMED — Section C.
- P3-S109 FACT (items of P1-S106 judged outside P3 scope on this static read, for P5 to place): A01 M-07, M-28, M-31, M-44; A03 H-02,
  H-10 (P2), Q-06, Q-24; A04 CL-17, OA-04, OA-07, OA-08, OA-16, OA-17, OA-22, RD-28, CS-07 (P2), CS-10, RL-01, RL-04, RL-16, PR-08,
  PR-09 (P2), PR-10, PR-11, CG-02, CG-05, CG-06, CG-07, CG-12; A05 LF-13, LF-17, IN-06, IN-07, IR-01, DC-08, DC-09, XC-06; A06 WA-06,
  WA-07, PQ-02, EV-07; A07 RP-16, XS-17; A09 PD-02, PD-05, PS-01, PS-06, RE-03 (P2), RE-07, RE-10, RE-12, RE-28, FL-09, FL-10, FL-11,
  FL-16, FL-27, LR-07 (P2), GA-02. This is a writer's scoping note, not a determination.
  Check (P3 CHECK A1): CONFIRMED — Section C (writer's scoping note; the plan section 3b items are all in this list, for P5).
- P3-S110 FACT (count check against P1-S106's 83 IDs): 11.2 maps 23 of them (A01 M-08; A03 P-06, P-09, R-01, R-04, R-06, R-14; A04
  MO-02, MO-03, MO-04, MO-11, MO-12, MO-13, MO-14, MO-26; A05 IN-02; A08 VO-12; A09 FL-02, FL-06, FL-07, LR-05, PD-06, PD-07) and P3-S109
  lists the other 60 (A01 4, A03 4, A04 22, A05 8, A06 4, A07 2, A09 16); 23 + 60 = 83. 11.2 also adds the handler side of six IDs that
  P1 mapped (A04 CS-08, A09 PD-10, A01 C36a, A02 K-28, A02 T-14, A07 XS-19). P5 verifies the complete map of 140.
  Check (P3 CHECK A1): CONFIRMED — Recomputed: P1-S106 has 83 unique IDs; 23 (11.2) + 60 (S109) = 83, no overlap, none missing, none extra; S109 per topic A01 4, A03 4, A04 22, A05 8, A06 4, A07 2, A09 16.

## 12. UNKNOWNs and points for the AUDIT

### 12.1 UNKNOWN / NOT ESTABLISHED
- P3-S111 UNKNOWN / NOT ESTABLISHED: every runtime question in this part: how many entries were partly filled, cancelled by each B1
  route, rejected, or filled; whether any event was dropped for lack of a fill-map entry (no log exists for that case, P3-S021); whether
  any commit_to_used failure, hard_kill, record_entry_fill failure or protective-handoff exception occurred; whether the fallback partial
  path (P3-S038) ever ran; whether the PARTIAL FILL alert ever reached the notifier (P3-S030). No database, log, broker or VM evidence was
  read.
  Check (P3 CHECK A1): CONFIRMED
- P3-S112 UNKNOWN / NOT ESTABLISHED: the real thread interleaving of event deliveries (poll thread, shutdown thread; P3-S043, P3-S068)
  and whether two deliveries for one order ever overlapped.
  Check (P3 CHECK A1): CONFIRMED
- P3-S113 UNKNOWN / NOT ESTABLISHED: whether broker-reported fill quantity/price ever differed from what the monitor published (fallback to
  requested qty / expected price, P3-S011; stale cancel-time figures, P3-S064; stale COMPLETE snapshot, P3-S103).
  Check (P3 CHECK A1): CONFIRMED
- P3-S114 UNKNOWN / NOT ESTABLISHED: production-effective configuration (smart_tgt, monitor timeouts, min_pending_rr) and the protocol in
  effect (P3-S100, P3-S101).
  Check (P3 CHECK A1): CONFIRMED

### 12.2 Points for the AUDIT (facts to compare with intent; not findings)
- P3-S115 OPEN QUESTION: idempotency claims vs code: the docstrings say the three handlers "cannot double-process" (OP:1806-1807,
  1935-1936), but _on_order_filled does a get and _handle_entry_fill pops in a later lock section (P3-S043); duplicate prevention for
  OrderFilled therefore rests on the monitor's OSM (A04). Compare with OP8 ("must be thread-safe", OP:1772) and with FL-06's second-commit
  hard_kill (P3-S045).
  Check (P3 CHECK A1): CONFIRMED
- P3-S116 OPEN QUESTION: post-restart entry events are dropped silently (P3-S019, P3-S096): the rehydrate docstring explains the choice
  for capital (P3-S018), but no A10 code records, alerts or hands off such an event; compare with the intent sources that the reconciler
  is the backstop (OP:2094-2096; MON:395-398) — A12 subject for the remedy side.
  Check (P3 CHECK A1): CONFIRMED — MON:395-398 cited intent verified.
- P3-S117 OPEN QUESTION: events with no fill-map entry are dropped without a log (P3-S021, P3-S091).
  Check (P3 CHECK A1): CONFIRMED
- P3-S118 OPEN QUESTION: trade status vocabulary at the entry stage: A10 writes FAILED for every zero-fill termination (rejection, cancel,
  expiry, system cancels; P3-S036, P3-S063) and OPEN for a partial termination (P3-S027), although the trades CHECK offers CANCELLED,
  REJECTED* and PARTIAL; the trade stays PENDING while the entry is working or partly filled (P3-S023, P3-S041).
  Check (P3 CHECK A1): CONFIRMED
- P3-S119 OPEN QUESTION: failure continuation: after a commit_to_used failure (which fires hard_kill per A09's contract) the handlers still
  record the fill, hand off to protection and register managers (P3-S026, P3-S044); after a record_entry_fill failure they still hand off
  (P3-S057). Compare with OP-NS2 ("commit-first so capital accounting matches broker truth even if exits placement raises", OP:121-124)
  and the BL-4 comment (OP:2129-2135). How hard_kill interacts with the subsequent protective placement is A13/A11's subject.
  Check (P3 CHECK A1): CONFIRMED — OP:121-124 (OP-NS2) verified.
- P3-S120 OPEN QUESTION: the R5 cancel-failure path makes A10 release the reservation, mark the trade FAILED and send "ORDER REJECTED ...
  Broker rejected entry order after placement" for an order whose cancel failed and which may still be live (P3-S065).
  Check (P3 CHECK A1): CONFIRMED
- P3-S121 OPEN QUESTION: R3/R4 cancel failure leaves a stale fill-map entry, a held reservation, a PENDING trade and an unprotected partial
  position with no further A10 event (P3-S066).
  Check (P3 CHECK A1): CONFIRMED
- P3-S122 OPEN QUESTION: the PARTIAL FILL alert call omits the required severity argument (P3-S030) and its body asserts "SL placed" and
  "unfilled portion cancelled" independent of outcome.
  Check (P3 CHECK A1): CONFIRMED
- P3-S123 OPEN QUESTION: unknown order_protocol values get no protective handoff and no log on all three paths (P3-S029, P3-S060).
  Check (P3 CHECK A1): CONFIRMED
- P3-S124 OPEN QUESTION: the breakeven registration is unreachable twice over (P3-S050) and the smart-target registration ignores
  smart_tgt.enabled while the schema and YAML comments say OrderPlacer skips it when disabled (P3-S051, P3-S100(b)); at the baseline
  protocol neither runs (P3-S052).
  Check (P3 CHECK A1): CONFIRMED
- P3-S125 OPEN QUESTION: orders row vs trades row on fills: the orders row can be COMPLETE with qty_filled 0 / NULL price while the trades
  row records the fill (P3-S103); update_order_status overwrites figures without a status guard (P3-S075); orders CHECK lacks REJECTED
  while A10 expects it (P3-S073, P3-S034).
  Check (P3 CHECK A1): CONFIRMED — Add EXPIRED alongside REJECTED as a status A10 expects but the live monitor never publishes (P3-M01).
- P3-S126 OPEN QUESTION: record_entry_fill has no status guard (OPEN from any non-terminal status, including UNKNOWN_IN_FLIGHT and EXITING)
  and its OMgr4 "one transaction" text vs the second latency transaction (P3-S077, P3-S078); latency measures local persistence to local
  detection (P3-S079).
  Check (P3 CHECK A1): CONFIRMED
- P3-S127 OPEN QUESTION: stale or conflicting intent texts met in this part: the FIX-068 queue comment (internal_order_ids; "3 cycles
  (45s)", P3-S013); the FIX-028 docstring's "retry up to 4 times ... soft_kill" (P3-S032); the leg-taxonomy EOD note (P3-S003); the
  rehydrate docstring's "broker-order-id-keyed _fill_map" while in-session keys are internal ids (OP:779-780 vs OP:1588-1607); the EOD
  marker comment's capital-release expectation (P3-S107).
  Check (P3 CHECK A1): CONFIRMED — OP:779-780 ("broker-order-id-keyed _fill_map") vs OP:1588-1607 verified. Could add the MON:400-403 FIX-071 Part B docstring (stale vs MON:346-357; A04's).
- P3-S128 OPEN QUESTION: the fallback partial path passes avg_fill_price 0.0 into commit, record and the protective call when the event
  carries None (P3-S039), and every cancel-time partial figure is the monitor's last poll (P3-S064).
  Check (P3 CHECK A1): CONFIRMED — Could add that the primary partial path can also pass avg 0.0 (P3-M05).

## 13. Boundary pointers (A04, A09, A11, A12, A13)

- P3-S129 FACT (A04): broker/order_monitor.py publishers MON:1000, 1038, 1334; status mapping MON:770-790; cancel routes MON:554, 831, 922,
  960, 1107, 1192; rehydrate_from_store MON:386-480 and _cleanup_orphaned_pending_trades MON:340-385; _fire_orphan MON:871-875; poll-cycle
  exception handling MON:623-630; OSM broker/order_state_machine.py. Only their interface and entry-side consequences are recorded here.
  The paper-synthesis OrderFilled at broker/zerodha_adapter.py:2394 is outside the live-only scope (pointer).
  Check (P3 CHECK A1): CONFIRMED — Pointer list verified.
- P3-S130 FACT (A09): call sites only: FundManager.commit_to_used at OP:1849, 2040, 2118 (inputs reservation_id, fill price, fill qty;
  result unread; exceptions swallowed); FundManager.release at OP:1991 (inputs reservation_id, reason f"entry_{status}_zero_fill"; bool
  unread); fund_manager.rehydrate_from_open_trades (main.py:2815) and commit_adopted_entry (capital/fund_manager.py:1052) as recovery
  pointers. A09 owns their semantics; no formula is re-audited. The fill-time calc_tgt_price and clamp_exit_into_band calls are EXCLUDED
  (P3-S093).
  Check (P3 CHECK A1): CONFIRMED — OP:1849, 2040, 2118, 1991; main.py:2815; FM:1052.
- P3-S131 FACT (A11, pointers only): _place_limit_triple_exits (OP:2825) and _place_co_tgt_exit (OP:3128) and everything they call;
  _handle_exit_fill (OP:2275, routed at OP:1786); exit-leg skips in the partial and status handlers (OP:1818-1829, 1948-1959) and their
  consequence for exit legs; BreakevenManager.register_trade and SmartTgtManager.register_trade internals (orders/breakeven_manager.py:116,
  orders/smart_tgt_manager.py:237); OrderManager.record_exits_verification and close_trade; retry_tgt_for_trade, _verify_exits_placed and
  _cancel_oco_siblings as get_orders_for_trade callers (P3-S083).
  Check (P3 CHECK A1): CONFIRMED — OP:2275 (_handle_exit_fill), 1786; orders/breakeven_manager.py:116; orders/smart_tgt_manager.py:237.
- P3-S132 FACT (A12, pointers only): orders/order_reconciler.py:4179 (timeout-queue read), :4261 (remove_from_timeout_recovery caller),
  :3447-3464 (private read of OrderPlacer._fill_map, P3-M04) and :4593 (update_order_status caller); the
  reconciler's in-flight/tag-correlation recovery of PENDING / UNKNOWN_IN_FLIGHT entries (MON:351-357; capital/fund_manager.py:1042-1050);
  eod_squareoff pending-entry cancels and the EOD CO-cancel marker row (orders/eod_squareoff.py:1209-1232).
  (corrected at check: P3 CHECK A1, P3-S132 (completion); P3-M04)
  Check (P3 CHECK A1): CORRECTED (completion) — Add orders/order_reconciler.py:4261 (remove_from_timeout_recovery caller) and :3447-3464 (private read of OrderPlacer._fill_map, P3-M04) to the A12 pointers. Rest confirmed.
  Draft wording:
  > - P3-S132 FACT (A12, pointers only): orders/order_reconciler.py:4179 (timeout-queue read) and :4593 (update_order_status caller); the
  > reconciler's in-flight/tag-correlation recovery of PENDING / UNKNOWN_IN_FLIGHT entries (MON:351-357; capital/fund_manager.py:1042-1050);
  > eod_squareoff pending-entry cancels and the EOD CO-cancel marker row (orders/eod_squareoff.py:1209-1232).
- P3-S133 FACT (A13, pointers only): kill_switch.hard_kill fired inside commit_to_used on failure (capital/fund_manager.py:1020-1034), as
  relied on by the A10 comments (OP:1863, 2129-2135); soft_kill via the monitor's on_orphan and on_force_close callbacks (main.py:694-701,
  825-829). A10's handlers make no kill-switch call and check no kill-switch state (P3-S054).
  Check (P3 CHECK A1): CONFIRMED — FM:1020-1034; main.py:694-701, 825-829.
- P3-S134 FACT (A01/A03): EventBus semantics (EV:241-345) and main.py wiring/startup order (main.py:2973-2979, 3046-3087, 3952-3976) are
  recorded as interfaces only; schema names and constraints (core/schema.sql:158-161, 291-300, 343-346) and the rehydration query
  (SS:1041-1078) are A03's.
  Check (P3 CHECK A1): CONFIRMED
- P3-M04 FACT (A12 pointer): orders/order_reconciler.py:3447-3464 reads OrderPlacer._fill_map through the private attribute (with _fill_map_lock obtained by getattr) as a fallback SL check; and orders/order_reconciler.py:4261 calls remove_from_timeout_recovery. Under A04 CS-08 (reconciler built without the placer) both are unreached in the main.py wiring (inherited; not re-examined). Completes P3-S007, S014, S132.
  (added at check: P3 CHECK section B)


## 14. Caller-side facts at the clamp and fill-time target calls (D-44 P4; D-49 carve-out)

Written by Claude (lead), 09-Dec-2026, under Rama's boundary decision (ii) of 09-Dec-2026 (plan section 3a): D-44 P4 is
unchanged; A10 records only the inputs passed, the result returned, how the caller uses it (including whether `placeable`
is read), and the caller sequence and handoff, at the calls below. The implementation of `clamp_exit_into_band` and
`calc_tgt_price` is A09's (D-44 P4, P5); the rest of protective-leg placement, the protocols' internals and the retry
implementation are A11's (Q1 (b)) and are not described here. Baseline: trading-system-prod-snapshot `970aabf`. Static
reading only. Statements P3A-S001 onward; to be checked by the Round 4 P3 checker.

### 14.1 Where the calls sit and how they are reached

- P3A-S001 FACT: The fill-time calc_tgt_price calls are at order_placer.py L2872 (in `_place_limit_triple_exits`), L3166
  (in `_place_co_tgt_exit`), L3565 (in `_retry_limit_triple_exits`) and L2715 (in `retry_tgt_for_trade`); the
  clamp_exit_into_band calls are at order_protocol_limit.py L324 and L346 (in `LimitTripleProtocol.place_exits`) and L560
  (in `place_tgt_only`). No clamp_exit_into_band call exists in order_protocol_co.py (git grep, non-test files: only
  order_protocol_limit.py and price_math.py's definition).
  Check (P3 CHECK A2): CONFIRMED — Call sites verified (OP:2715, 2872, 3166, 3565; OPL:324, 346, 560). Non-test git grep: calls only in OPL (definition orders/price_math.py:284); other hits are comments/docstrings (core/exceptions.py:184, OP:2728, screening/secondary_screener.py:22, OPL:309). None in order_protocol_co.py.
- P3A-S002 FACT: The entry-fill handlers call `_place_limit_triple_exits` / `_place_co_tgt_exit` with
  `trade_id`, `fill_entry`, `qty_filled` and `avg_fill_price` (and a `reason`): from the partial-termination handler
  (order_placer.py L1882-1894, `avg_fill_price=avg_price`), from the status-change fallback (L2072-2084,
  `qty_filled=event.qty_filled`, `avg_fill_price=avg_price`) and from `_handle_entry_fill` (L2157-2169,
  `qty_filled=int(event.filled_qty)`, `avg_fill_price=float(event.avg_fill_price)`). Which of the two methods runs follows
  the trade's protocol (P3 sections 2-5). INTERPRETATION (from P1/P2): with the code-effective protocol "LIMIT_TRIPLE"
  (order_placer.py L572, L961), the CO path L3166 is not reached at the baseline.
  Check (P3 CHECK A2): CONFIRMED — OP:1882-1894, 2072-2084, 2157-2169; OP:572, 961. INTERPRETATION label right. See P3A-M01 (avg 0.0 reaching the call).
- P3A-S003 FACT: Both methods return without calling calc_tgt_price when `qty_filled <= 0` (L2863-2868; L3157-3162).
  Check (P3 CHECK A2): CONFIRMED — OP:2863-2868; OP:3157-3162.

### 14.2 calc_tgt_price at the first placement (L2872 LIMIT_TRIPLE; L3166 CO)

- P3A-S004 FACT (inputs): `direction=fill_entry.direction`, `entry_price=avg_fill_price` (the fill price passed by the
  handler), `sl_price=fill_entry.sl_price` (the stop carried on the fill-map entry from placement), and
  `rr_ratio=self._resolve_fill_rr(fill_entry.tgt_risk_reward, fill_entry.trade_id, fill_entry.symbol)` (L2872-2879;
  L3166-3173).
  Check (P3 CHECK A2): CONFIRMED — OP:2872-2879; OP:3166-3173.
- P3A-S005 FACT (R:R input): `_resolve_fill_rr` (L4153-4178) returns the candidate ratio when it is positive, otherwise
  `self._rr_ratio` (the constructor's `rr_ratio`, default 2.0 at L571) and logs WARNING `order_placer.rr_fallback_to_default`.
  Check (P3 CHECK A2): CONFIRMED — OP:4153-4178; OP:571, 616; main.py:3061-3087 passes no rr_ratio, so 2.0 is code-effective.
- P3A-S006 FACT (result use): the returned value is held as `actual_tgt_price`; the caller computes
  `tgt_delta = actual_tgt_price - fill_entry.tgt_price` and logs INFO `order_placer.tgt_recalc_from_fill_price`
  (LIMIT) / `order_placer.co_tgt_recalc_from_fill_price` (CO) with the fill price, the placement-time target
  ("theoretical_tgt"), the new target and the delta (L2880-2893; L3174-3187).
  Check (P3 CHECK A2): CONFIRMED — OP:2880-2893; OP:3174-3187 (the log also carries sl_price).
- P3A-S007 FACT (handoff): `actual_tgt_price` is passed as `tgt_price` to `self._engine.place_deferred_exits` (L2903;
  L3197), with `sl_price=fill_entry.sl_price` and, on the LIMIT path, `entry_fill=avg_fill_price` (L2907); it is also
  passed as `intended_tgt` to `_verify_exits_placed` (L3123; L3325) — an A11 method, pointer only.
  Check (P3 CHECK A2): CONFIRMED — OP:2897-2907 (entry_fill at OP:2907); OP:3191-3201 (no entry_fill on the CO call); OP:3120-3126, 3322-3326. Engine forwards entry_fill on the LIMIT route only (orders/full_entry_engine.py:200-210).
- P3A-S008 FACT (guards absent at the caller): neither L2872 nor L3166 is followed by a check that `actual_tgt_price` is
  positive, finite or on the profit side of the fill before it is handed on; the caller does not round it to the tick
  (no rounding call between L2872 and L2903, or between L3166 and L3197). Any later check or rounding is inside A11's
  protocol code or A04's adapter (not described here).
  Check (P3 CHECK A2): CONFIRMED — No check or rounding between OP:2872 and OP:2903, nor between OP:3166 and OP:3197.
- P3A-S009 FACT (no write-back by A10 found): `actual_tgt_price` is used only at the lines of P3A-S006, S007 and S010 and the exception-path
  log at OP:3212 (in _place_co_tgt_exit's exception handler, A11)
  (grep of order_placer.py: L2872, 2881, 2890, 2903, 3123, 3166, 3175, 3184, 3197, 3212, 3325, 3565, 3581, 3766); no
  statement in order_placer.py or order_manager.py writes it to the trades row; `trades.tgt_initial` is the
  placement-time target written by `create_trade` (L1005; P1/P2). Whether an A11 method records it is A11's to establish.
  (corrected at check: P3 CHECK A2, P3A-S009 (minor))
  Check (P3 CHECK A2): CORRECTED (minor) — Grep list exact (14 lines). But "used only at the lines listed in P3A-S006/S007" is not exact: OP:3212 is the CRITICAL log in _place_co_tgt_exit's exception handler (A11), and OP:3565/3581/3766 are the retry method's own variable (P3A-S010). Correct text: used only at the lines of P3A-S006, S007 and S010 and the exception-path log at OP:3212. The "no write-back" fact is confirmed (no write in OP or OM; tgt_initial from create_trade, OP:1005).
  Draft wording:
  > - P3A-S009 FACT (no write-back by A10 found): `actual_tgt_price` is used only at the lines listed in P3A-S006/S007
  > (grep of order_placer.py: L2872, 2881, 2890, 2903, 3123, 3166, 3175, 3184, 3197, 3212, 3325, 3565, 3581, 3766); no
  > statement in order_placer.py or order_manager.py writes it to the trades row; `trades.tgt_initial` is the
  > placement-time target written by `create_trade` (L1005; P1/P2). Whether an A11 method records it is A11's to establish.
- P3A-M01 FACT (input passed): the fill price the handlers pass can be 0.0 on two paths: the status-change fallback when OrderStatusChanged carries None (OP:2024 -> 2076) and the partial-terminated path when the monitor's recorded average is 0.0 (P3-M05; OP:1833 -> 1886). With qty_filled > 0 the early return (P3A-S003) does not apply, so calc_tgt_price receives entry_price 0.0 (OP:2874, 3168) and, on the LIMIT path, place_exits receives entry_fill 0.0 (OP:2907), the value the protocol's comment calls "fail open, no polarity check" (OPL:281-282). The caller makes no check on the fill price before either call (absent; OP:2863-2907). What calc_tgt_price returns for that input is A09's.
  (added at check: P3 CHECK section B)

### 14.3 calc_tgt_price on the retry paths (L3565; L2715)

- P3A-S010 FACT (L3565, exit-retry re-placement): same inputs as P3A-S004, read from `params.fill_entry`,
  `params.qty_filled` and `params.avg_fill_price` (L3558-3572); the result is passed as `tgt_price` to
  `place_deferred_exits` with `entry_fill=avg_fill_price` (L3575-3586) and as `intended_tgt` to `_verify_exits_placed`
  (L3766). No positivity check or rounding at the caller between L3565 and L3581.
  Check (P3 CHECK A2): CONFIRMED — OP:3558-3586 (calc_tgt_price imported locally at OP:3564), OP:3763-3768.
- P3A-S011 FACT (L2715, target retry `retry_tgt_for_trade`): inputs come from the trades row, not the fill map:
  `direction = trade["direction"] or "LONG"` (L2703), `entry_price = float(trade["entry_actual_price"] or 0.0)` (L2706),
  `sl_price = float(trade["sl_initial"] or 0.0)` (L2707), `rr_ratio=self._resolve_fill_rr(trade["tgt_risk_reward_applied"],
  ...)` (L2720-2721). The call is made only when `entry_price > 0 and sl_price > 0` (L2714).
  Check (P3 CHECK A2): CONFIRMED — OP:2702-2722.
- P3A-S012 FACT (L2715 result use): if the result is `<= 0` (or the call was skipped) the caller falls back to
  `trade["tgt_initial"]` (L2723-2724); if still `<= 0` it returns "skipped_unplaceable" (L2733-2734); otherwise it passes
  the value to `self._engine.place_deferred_tgt_only(..., tgt_price=tgt_price, entry_fill=entry_price)` (L2736-2740).
  The comment at L2726-2732 states that the wrong-side check now lives only in clamp_exit_into_band ("single chokepoint").
  Check (P3 CHECK A2): CONFIRMED — OP:2723-2740, comment OP:2726-2732.

### 14.4 clamp_exit_into_band at the first placement (order_protocol_limit.py L324, L346)

- P3A-S013 FACT (precondition) (corrected at Claude's independent check, after ChatGPT's step-5 review of 09-Dec-2026, M-04): the caller
  obtains `upper_c, lower_c` from `self._circuit_limits(symbol)` (L319) and calls the two clamps only `if upper_c or lower_c`
  (L323); when neither value is truthy, neither clamp is called and the prices are used as received. How
  `_circuit_limits` obtains the band (its quote retrieval, failure handling and return, L252-268) is A11's: pointer only.
  Draft wording: `upper_c, lower_c = self._circuit_limits(symbol)` (L319); the clamps run only `if upper_c or lower_c` (L323).
  `_circuit_limits` (L252-268) returns `(None, None)` when the quote fails or is absent (exception logged at DEBUG), so with no
  band data neither clamp is called and the prices are used as received (the comment at L317-318: "gate fails open").
  Check (P3 CHECK A2): CONFIRMED — OPL:252-268, 317-323.
- P3A-S014 FACT (inputs, SL): `clamp_exit_into_band(sl_price, leg="SL", direction=entry_side, entry_fill=entry_fill,
  upper_circuit=upper_c, lower_circuit=lower_c)` (L324-327); `sl_price` is the value received from the caller
  (`fill_entry.sl_price`, P3A-S007); `entry_fill` defaults to 0.0 (L281), the comment saying "0.0 -> fail open, no
  polarity check" (L281-282).
  Check (P3 CHECK A2): CONFIRMED — OPL:281-282, 324-327.
- P3A-S015 FACT (result use, SL): `placeable` is read: when false the code logs CRITICAL
  `limit_triple.sl_unplaceable_wrong_side` and raises `SLUnplaceableError` (L328-345) before any leg is placed and before
  the TGT clamp; when true `sl_price = sl_res.price` and `sl_was_clamped = sl_res.was_clamped` (L350-351). `reason` is
  used in the log and the exception only.
  Check (P3 CHECK A2): CONFIRMED — OPL:328-345, 350-351.
- P3A-S016 FACT (inputs and result use, TGT): `clamp_exit_into_band(tgt_price, leg="TGT", ...)` with the same band and
  `entry_fill` (L346-349); `placeable` is read: `tgt_unplaceable = not tgt_res.placeable` (L352); only when placeable is
  `tgt_price` replaced by `tgt_res.price` and `tgt_was_clamped` set (L353-355); when unplaceable the received `tgt_price`
  is kept in the variable. WARNING `limit_triple.exit_price_clamped_to_band` is logged when either leg was clamped or the
  TGT is unplaceable (L356-368).
  Check (P3 CHECK A2): CONFIRMED — OPL:346-368.
- P3A-S017 FACT (handoff of the flags): `sl_was_clamped` / `tgt_was_clamped` are returned in the result objects (the SL-only result
  carries `sl_clamped=sl_was_clamped` and `tgt_clamped=False`, L444-445; the full result both flags, L523-524), and `tgt_unplaceable` routes the method to its SL-only return (L452-465). What happens next (SL
  and TGT placement, the SL-only route to the target-retry manager, SLUnplaceableError handling in order_placer.py, which
  tests it at L3341) is A11's (pointer only).
  Check (P3 CHECK A2): CONFIRMED (line nit) — OPL:444-445, 523-524; SL-only return is OPL:452-463 (not 465); OP:3341 SLUnplaceableError test is in _is_ltp_validation_error (pointer).

### 14.5 clamp_exit_into_band on the target retry (order_protocol_limit.py L560)

- P3A-S018 FACT: in `place_tgt_only`, the same precondition applies (L557-559); the call is
  `clamp_exit_into_band(tgt_price, leg="TGT", direction=entry_side, entry_fill=entry_fill, ...)` (L560-563), with
  `entry_fill` from the caller (`entry_price` from the trades row, P3A-S012).
  Check (P3 CHECK A2): CONFIRMED — OPL:557-563; entry_fill forwarded by orders/full_entry_engine.py:213-235 from OP:2739.
- P3A-S019 FACT: `placeable` is read: when false the method logs WARNING `limit_triple.tgt_retry_unplaceable_wrong_side`
  and returns `TgtOnlyResult(placed=False, clamped=True, unplaceable=True)` without placing (L564-575); when true
  `tgt_price = res.price` and `clamped = res.was_clamped` (L576-577). The retry scheduling that follows is A11's.
  Check (P3 CHECK A2): CONFIRMED — OPL:564-577.

### 14.6 Sequence summary (caller side only)

- P3A-S020 FACT: Entry fill event -> A10 handler (P3 sections 2-4) -> `_place_limit_triple_exits` (A11 method) ->
  `qty_filled <= 0` early return, else calc_tgt_price from the fill price, the placement-time stop and the trade's R:R ->
  INFO log of the delta -> `place_deferred_exits` -> `LimitTripleProtocol.place_exits` (A11) -> the caller obtains
  `upper_c`/`lower_c` (A11 pointer) -> if either is truthy: SL clamp (unplaceable: raise before placing anything) then TGT clamp (unplaceable: SL only) -> leg
  placement (A11). The retry paths repeat the target computation (L3565 from the fill map; L2715 from the trades row) and,
  for the target retry, the TGT clamp (L560).
  Check (P3 CHECK A2): CONFIRMED — Sequence consistent with P3A-S001 to S019. Wording narrowed at Claude's independent check
  (ChatGPT's step-5 review of 09-Dec-2026, M-04): "circuit band fetch -> if a band exists" replaced by the caller-side wording above.
- P3A-S021 UNKNOWN / NOT ESTABLISHED: how often the band was available, the clamps changed a price, or an unplaceable
  result occurred in production; no runtime evidence survives in the admitted sources.
  Check (P3 CHECK A2): CONFIRMED — Correctly UNKNOWN / NOT ESTABLISHED.

### 14.7 Inherited items touched (A10 side only; records unchanged)
- A09 PD-06 and PD-07 (clamp result contract; whether callers read `placeable`): P3A-S013 to S019.
- A09 PD-10 (the target at the fill, "formula B", against the placement-time target): P3A-S004 to S012.
- A07 RP-09 (the circuit-proximity rule before and after the fill): P3A-S013 to S016 (post-fill side only; A07 keeps the
  pre-fill decision, D-44 P4).
- A07 RP-16 (the shared circuit margin at the post-fill gate) and A09 PD-02 (the calls that pass no tick): P3A-S013, P3A-S014,
  P3A-S016, P3A-S018 (the argument lists show neither a margin nor a tick argument). (Added at Claude's independent check,
  09-Dec-2026, per A10_ASSEMBLY_CHECK H1 and H2; mapping only, no new fact.)
