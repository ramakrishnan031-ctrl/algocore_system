# A11 evidence: handoff receipt and first protection (part P1)

**Status:** APPROVED — evidence for the A11 STUDY, approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60)
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: assembled from part P1 of the A11 fieldwork under D-52 D4. The part was written by one read-only helper (Round 1, run 1, 11-Dec-2026) and checked statement by statement against the baseline by a second read-only helper (Round 2, run 3, 11-Dec-2026); Claude's Round 2 E4 resolution record resolved the check. 164 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 133 as written; 31 in corrected form, with the draft wording kept below as "Draft wording:" (for tables, only the changed rows). The 30 statements with a CORRECTED verdict carry the marker "(corrected at check: P1 CHECK A, P1-Snnn)"; where the Round 2 record adds a precision, a correction or a pointer, the statement also carries "(corrected at E4: Round 2 record, <point>)" and a "Resolution" line (P1-S002, P1-S100, P1-S102, P1-S120, P1-S123, P1-S124, P1-S145, P1-S154, P1-S159, P1-S164); P1-S037 is changed at E4 only (its pointer to P2-M04). 4 items that the check found missing, all adopted by the Round 2 record, are carried under their own IDs in the section they belong to, marked "(added at check: P1 CHECK section B)" (P1-M01, P1-M02, P1-M03, P1-M04; P1-M02 and P1-M03 with the record's precisions). Ledger item L1-093's Classification, Status and Treatment fields in section 10 are replaced by ledger Revision 3's (Round 2 record, section 5). No MISSED item of P1 is left unadopted and no sentence is removed. Total: 168 statements. Nothing dropped, merged or renumbered. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): P1-M01 takes the Round 2 record's lines in its text (F-01); P1-S120, P1-S123, P1-S124, P1-S145, P1-S154, P1-S159 and P1-S164 gain the Resolution lines this history names (F-02). No statement text changes otherwise; 168 statements. Approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60): status marked APPROVED; content unchanged.
**Purpose and scope:** Part P1 of the A11 STUDY fieldwork (part plan, section D, P1; D-52 D1): the receiving side of the six protective calls after an entry fill (FH-01: OP L1882/L1890, L2072/L2080, L2157/L2165); the registration calls OP L2172-2240 (FH-05, call side; the managers' side is P3's); the first protective placement: OP `_place_limit_triple_exits` (FH-06), OP `_place_co_tgt_exit` (FH-07), FEE `place_deferred_exits` (FH-08, except its DELIVERY branch, P5's), CO `place_exits` with `_exit_side` (FH-09), LIM `place_exits` with `_partial_sl_only` and `_exit_side` (FH-10), LIM ExitLegsResult (FH-11, P1 side) and LIM `_circuit_limits` at its caller (FH-12, P1 side); the proof of protection: OP `_persist_sl_only_protected` (FH-13), OP `_verify_exits_placed` at its first-placement callers (FH-14), OP L4182-4211 (FH-15), OM `record_exits_verification` (FH-16); OP `_cancel_broker_orders` at its first-protection calls (FH-17); FH-35 where used; FH-36 and FH-38 cited only. Questions A1, A2, A3 (receipt), B5, B6, B7 (the first placement), B8; C11 and H29 to H34 for this code. Ledger items, primary (7): A10 AS-01, AS-09, AS-11, AL-08, AL-15, AL-18, AL-20.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 11-Dec-2026 from the local read-only clone by static reading only; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `1c164c94082b37d2eb473807416bcba953c5b878` (written `1c164c9`), read only.
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`); the other A11 evidence files (listed in the STUDY, section 20), in particular `A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md` (P2), `A11_SOURCE_FILE_INVENTORY_2026-12-12.md` and `A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md`; the Decision Register, D-07, D-17, D-21, D-25, D-44 P4, D-48 B1/B2, D-49, D-52 (D1 to D5); the Master System Investigation Index, entries A10 to A13; Documents 06, 07 and 08; the approved A01 to A10 records (cited by ID).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed. All line numbers are at
  the baseline.
- **Abbreviations:** OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; CO
  orders/order_protocol_co.py; LIM orders/order_protocol_limit.py.
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  No statement in this file carries KNOWN DEFECT (provisional) after the check and Claude's E4 record (P1-S055: condition
  (c) fails). Comments, docstrings and names are intent sources, not proof of behaviour.
- **A10 records** are leads only ("lead: A10 <ID>"); every fact is proved from the baseline code. A10's files keep their
  owner; A11 studies the protective and exit code in them under D-52 D1 (FH-01 to FH-35); FH-36 to FH-38 stay cited only.
- **No classification:** no ISSUE / MATCH classification, no V2 design, no recommendation, no fix; points for the AUDIT
  are descriptive (section 11.2).
- **Numbering:** statement numbers are unique (P1-S001 to P1-S164). Two stand out of sequence because the writer added
  them after later sections had been numbered: P1-S137 (section 8.3) and P1-S157 (section 8.1). Items added at check
  carry the check's IDs (P1-M01 to P1-M04). Ledger items are cited by ID (L1-nnn, L2-nn, FH-nn, R-nn); A10 statements
  with their topic.
- **How the check is shown (statement format):** every draft statement is followed by "Check (P1 CHECK A): <VERDICT> —
  <the check's note, verbatim>". A corrected statement shows its final text, the marker line(s) "(corrected at check:
  P1 CHECK A, P1-Snnn)" and, where Claude's Round 2 E4 record changed it, "(corrected at E4: Round 2 record, <point>)",
  then the Check line, then, where the record adds to, narrows or departs from the check, "Resolution (Round 2 record,
  <section or point>): <what it decided>", then "Draft wording:" with the writer's text quoted (for tables, "Draft
  wording (row n):" with the changed rows only). A CONFIRMED statement shows the draft text and its Check line. An item
  that the check found missing carries its check ID and "(added at check: P1 CHECK section B)", then a "Resolution" line
  from the Round 2 record.
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md` (SHA-256
  `b44a1652eaf81de63e09fd03ee72b3ed5a81c3917f1b9b7b825bb645587ca06b`), its check `A11_P1_CHECK.md` (SHA-256
  `77169b7e5d89d92b4136edb7ee7a37ec0d256de0ed054572b5ff8a6b1cc17822`) and Claude's
  `A11_ROUND2_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt` (SHA-256
  `e9db97db06f5f4cc18ec12cd0561555f80e941190894d38c0413e319bf3066e4`); the inherited-handoff ledger, Revision 3
  (`A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt`).

## 1. The handoff receipt (the six calls; A1, A2)
(the protective methods' own behaviour, including whether they raise, is in section 3; cross-referenced.)

### 1.1 The events and the publishing thread (A1)

- P1-S001 FACT: OrderPlacer subscribes three handlers at construction: OrderFilled -> `_on_order_filled` (OP L693),
  OrderPartiallyTerminated -> `_on_order_partially_terminated` (OP L697) and OrderStatusChanged ->
  `_on_order_status_changed` (OP L700). None passes `async_dispatch`, so each is a synchronous subscriber
  (core/events.py L268-298, the `else` branch L297-298). `EventBus.publish` invokes the synchronous subscribers in the
  publishing thread one after another, logs each exception, and raises `EventDispatchError` after all of them have run
  (core/events.py L300-345; loop L325-336; raise L338-345). The comment at OP L691-692 calls the subscription
  "synchronous". (lead: A10 P5-S001)
  Check (P1 CHECK A): CONFIRMED — OP L693, L697, L700 (comment L691-692); core/events.py subscribe L268-298 (`else` L297-298), publish L300-345 (loop L325-336, raise L338-345).
- P1-S002 FACT (A04 file, cited at the publish sites only): in Live the three events are published by
  broker/order_monitor.py on its polling thread, except that OrderStatusChanged is also published on the main thread
  at shutdown (below): the thread is created with target `_poll_loop`, name "order-monitor",
  `daemon=True` (order_monitor L508-513); `_poll_loop` (L594-600) calls `_poll_cycle` at L600; `_poll_cycle`
  (L602-631) calls `_process_order` at L624 inside the `try` at L623, whose `except` (L625-630) logs
  "order_monitor.process_order_failed" (L620 is the lock of the skip test); `_process_order`'s status dispatch calls
  `_handle_complete` for the broker's complete status and `_handle_terminal` with "CANCELLED" or "FAILED" for its
  cancelled and rejected statuses (L776-783). `_handle_complete` publishes OrderFilled only after a successful
  transition to COMPLETE (L992-994, publish L999-1012); `_handle_terminal` publishes OrderPartiallyTerminated, when
  `entry.filled_qty > 0`, before its terminal transition (L1033-1051; transition L1064); `_safe_transition` publishes
  OrderStatusChanged after every committed transition (publish L1334-1342; a publish failure is logged and not
  re-raised, L1343-1349). OrderStatusChanged is also published from `cancel_all_entry_orders` (monitor L530-566;
  `_safe_transition(..., "CANCELLED")` at L564, ENTRY filter L551), which main.py `_shutdown` calls at main.py L1768,
  on the main thread after `_shutdown_event.wait()` (main.py L4249) and before `order_monitor.stop()` (main.py L1774),
  so while the poll thread is still running (P1-M01). The other route (c) publishers (L840 in `_check_force_close`;
  L1064 in `_handle_terminal`; L1113, L1123 in `_check_fill_timeout`; L1198 in `_check_price_movement_cancel`) are
  reached only from `_poll_cycle`. A second OrderFilled publisher, broker/zerodha_adapter.py L2394 (`source_module`
  "zerodha_adapter_paper"), is a paper path and is not studied (Live-only rule).
  (corrected at check: P1 CHECK A, P1-S002)
  (corrected at E4: Round 2 record, section 3)
  Check (P1 CHECK A): CORRECTED — FACT, two corrections. (1) `_poll_loop` is monitor L594-600 and its `_poll_cycle()` call is at L600; the status dispatch (L776-783) is in `_process_order`, which `_poll_cycle` (L602-631) calls at L620 inside a `try` whose `except` logs "order_monitor.process_order_failed" (L623-631). (2) Not all three events are published on the polling thread: OrderStatusChanged is also published from `cancel_all_entry_orders` (monitor L530-566; `_safe_transition(..., "CANCELLED")` at L564, ENTRY filter L551), which main.py `_shutdown` calls at main.py L1768, on the main thread after `_shutdown_event.wait()` (main.py L4249) and before `order_monitor.stop()` (main.py L1774), so while the poll thread is still running. The other cited lines (L508-513, L992-994, L999-1012, L1033-1051, L1064, L1334-1349, adapter L2394) are right.
  Resolution (Round 2 record, section 3, S002): UPHELD, with a precision on the checker's own line: `_poll_cycle` calls `_process_order` at monitor L624 inside the try at L623 (except L625-630); L620 is the lock of the skip test. The main-thread publisher is `cancel_all_entry_orders` (monitor L530-566; `_safe_transition` at L564), called by main.py L1768 after `_shutdown_event.wait()` (L4249) and before `order_monitor.stop()` (L1774). The other route (c) publishers (L840, L1064, L1113, L1123, L1198) are reached only from `_poll_cycle`.
  Draft wording:
  > - P1-S002 FACT (A04 file, cited at the publish sites only): in Live the three events are published by
  > broker/order_monitor.py on its polling thread: the thread is created with target `_poll_loop`, name "order-monitor",
  > `daemon=True` (order_monitor L508-513); `_poll_loop` calls `_poll_cycle` (L594-599), whose status dispatch calls
  > `_handle_complete` for the broker's complete status and `_handle_terminal` with "CANCELLED" or "FAILED" for its
  > cancelled and rejected statuses (L776-783). `_handle_complete` publishes OrderFilled only after a successful
  > transition to COMPLETE (L992-994, publish L999-1012); `_handle_terminal` publishes OrderPartiallyTerminated, when
  > `entry.filled_qty > 0`, before its terminal transition (L1033-1051; transition L1064); `_safe_transition` publishes
  > OrderStatusChanged after every committed transition (publish L1334-1342; a publish failure is logged and not
  > re-raised, L1343-1349). A second OrderFilled publisher, broker/zerodha_adapter.py L2394 (`source_module`
  > "zerodha_adapter_paper"), is a paper path and is not studied (Live-only rule).
- P1-S003 FACT (A04 file; the values the A11 side receives): OrderFilled carries `filled_qty` = the broker's filled
  quantity if > 0, else the tracked order's qty, and `avg_fill_price` = the broker's average price if > 0, else the
  tracked `expected_price` (order_monitor L989-990; the broker price is `latest.avg_price` or 0.0, L765).
  OrderPartiallyTerminated carries `entry.filled_qty`, `entry.avg_fill_price` without substitution and
  `reason=osm_state` (L1038-1050); its callers pass "CANCELLED" (L780, L930, L968) or "FAILED" (L783); the comment at
  L1049 also names "EXPIRED", which no caller passes. OrderStatusChanged carries `status=to_state`,
  `qty_filled=entry.filled_qty` and `avg_fill_price` = `entry.avg_fill_price` when > 0.0, else None (L1319-1326). Field
  types: core/events.py L82-107 (`filled_qty: int`, `avg_fill_price: float`), L111-133 (`reason: str`), L196-223
  (`qty_filled: int`, `avg_fill_price: Optional[float]`).
  Check (P1 CHECK A): CONFIRMED — monitor L765, L989-990, L1038-1050 (callers L780, L930, L968, L783; comment L1049), L1319-1326; core/events.py L82-107, L111-133, L196-223.
- P1-M01 FACT, INTERPRETATION and UNKNOWN / NOT ESTABLISHED (the shutdown publisher of route (c); A1, H30, H31;
  affects P1-S002, P1-S007, P1-S023, P1-S126). FACT: `OrderMonitor.cancel_all_entry_orders` (broker/order_monitor.py
  L530-566) cancels each tracked ENTRY leg (filter L551, `cancel_order` L554) and on success calls
  `_safe_transition(entry.internal_order_id, "CANCELLED", entry=entry)` (L564), which publishes OrderStatusChanged
  with `qty_filled=entry.filled_qty` (L1319-1342). main.py's `_shutdown` calls it at main.py L1768 (comment
  L1765-1766, FIX-129: "Cancel pending ENTRY orders before stopping the monitor. SL/TGT/EOD legs are preserved — exit
  protection remains active at the broker."), on the main thread after `_shutdown_event.wait()` returns (main.py
  L4249-4252), after `smart_tgt.stop()`, `tgt_retry_manager.stop()` and `order_reconciler.stop()` (main.py L1753,
  L1758, L1762) and before `order_monitor.stop()` (main.py L1774). The rate limiter holds the same event (main.py
  L2348), and an acquire that has to wait raises RateLimitAbortedError once the event is set (broker/rate_limiter.py
  L236-244). INTERPRETATION: for an ENTRY leg with `filled_qty > 0` at shutdown, OP's route (c) (P1-S006) runs the
  first protective placement on the main thread while the poll thread is still running; a rate-limit wait during its
  SL or TGT placement would raise RateLimitAbortedError and take OP's generic route (CRITICAL, emergency exit, hard
  kill; P1-S131), and an SL-only result would set a retry flag after the TGT retry manager has stopped. UNKNOWN / NOT
  ESTABLISHED: whether a partially filled ENTRY was pending at any shutdown.
  (added at check: P1 CHECK section B)
  (corrected at E4: Round 2 record, section 4, M01; applied in the text at final check, F-01)
  Resolution (Round 2 record, section 4, M01): ADOPTED, with the lines monitor L530-566 (ENTRY filter L551, transition
  L564); main.py L1753, L1758, L1762, L1768, L1774, L4249-4252; main.py L2348; broker/rate_limiter.py L236-244 (the
  check's L235 is the comment line above the test); occurrence UNKNOWN / NOT ESTABLISHED.

### 1.2 The caller chains and the six calls (A1)

- P1-S004 FACT (route (a), the complete fill): OrderFilled -> `OP._on_order_filled` (OP L1767-1786) reads the
  fill-map row with `get()` under `_fill_map_lock` (L1775-1776); a missing row returns without a log (L1778-1780,
  comment "Not our trade"); leg "ENTRY" goes to `_handle_entry_fill` (L1783-1784), any other leg to
  `_handle_exit_fill` (L1785-1786; P4's). `_handle_entry_fill` (L2089-2240) pops the row under the lock without
  testing the result (L2098-2100), logs `order_placer.fill_received` (L2105-2114), calls `FundManager.commit_to_used`
  (L2117-2122; A09's method) and `OrderManager.record_entry_fill` (L2138-2144; A10's), then makes the protective call
  (L2156-2171). (lead: A10 P5-S001, P5-S006)
  Check (P1 CHECK A): CONFIRMED — OP L1767-1786, L2089-2240, pop L2098-2100 untested, L2105-2114, L2117-2122, L2138-2144, L2156-2171.
- P1-S005 FACT (route (b), partial fill then terminal): OrderPartiallyTerminated -> `OP._on_order_partially_terminated`
  (OP L1788-1912) pops the row under the lock (L1809-1811); a missing row returns (L1813-1815); a non-ENTRY row is
  logged (`order_placer.partial_terminated_exit_leg_skipped`) and skipped (L1817-1829; FH-03, P4's); then
  `commit_to_used` (L1848-1853), `record_entry_fill` (L1866-1872), the protective call (L1880-1896) and the PARTIAL FILL
  alert (L1898-1912).
  Check (P1 CHECK A): CONFIRMED — OP L1788-1912; pop L1809-1811; L1813-1815; L1817-1829; L1848-1853; L1866-1872; L1880-1896; L1898-1912.
- P1-S006 FACT (route (c), the status-change fallback): OrderStatusChanged -> `OP._on_order_status_changed`
  (OP L1914-2087) returns unless the upper-cased status is CANCELLED, REJECTED, FAILED or EXPIRED (L1938-1940); pops the
  row under the lock (L1942-1946); logs and skips a non-ENTRY row (L1948-1959; FH-03, P4's); for `qty_filled <= 0`
  releases the reservation and marks the trade FAILED (L1963-2015; A10's); for `qty_filled > 0` logs
  `order_placer.partial_entry_terminated_via_status_changed` (L2025-2036), calls `commit_to_used` (L2039-2044) and
  `record_entry_fill` (L2056-2062), makes the protective call (L2070-2086) and returns (L2087).
  Check (P1 CHECK A): CONFIRMED — OP L1938-1940, L1942-1946, L1948-1959, L1963-2015, L2025-2036, L2039-2044, L2056-2062, L2070-2086, L2087.
- P1-S007 FACT: in `_handle_terminal` the monitor publishes OrderPartiallyTerminated before the transition that
  publishes OrderStatusChanged (order_monitor L1033-1051, then L1064), and route (b) pops the row (OP L1810-1811), so
  the OrderStatusChanged that follows finds no row and returns at OP L1945-1946. The monitor also makes five terminal
  transitions outside `_handle_terminal` that publish OrderStatusChanged with no OrderPartiallyTerminated before it:
  order_monitor L564 (shutdown cancel of entry legs, filter L551), L840 (force-close cancel of non-exit legs, filter
  L828-829), L1113 (fill-timeout cancel), L1123 (FAILED after a failed timeout cancel) and L1198 (pending-R:R cancel).
  INTERPRETATION: route (c) with `qty_filled > 0` is reached when one of those five transitions finds
  `entry.filled_qty > 0`; the code comment names this case ("Edge cases where OrderPartiallyTerminated wasn't emitted",
  OP L2017-2022). UNKNOWN / NOT ESTABLISHED: whether that occurred at runtime.
  Check (P1 CHECK A): CONFIRMED — monitor L1033-1051 then L1064; OP L1810-1811, L1945-1946; the five direct transitions L564 (filter L551), L840 (filter L828-829), L1113, L1123, L1198; OP comment L2017-2022; labels right. Note: the L564 transition runs on the main thread (see P1-S002, P1-M01).
- P1-S008 FACT (the six calls; all keyword arguments trade_id, fill_entry, qty_filled, avg_fill_price, reason):

  | Site | Handler | Protocol test | trade_id | qty_filled | avg_fill_price | reason |
  |---|---|---|---|---|---|---|
  | OP L2157-2163 | `_handle_entry_fill` | "LIMIT_TRIPLE" (L2156) | `fill_entry.trade_id` (L2102) | `int(event.filled_qty)` | `float(event.avg_fill_price)` | "entry_fill" |
  | OP L2165-2171 | `_handle_entry_fill` | "CO_PLUS_TGT" (L2164) | as above | as above | as above | "entry_fill" |
  | OP L1882-1888 | `_on_order_partially_terminated` | "LIMIT_TRIPLE" (L1881) | `fill_entry.trade_id` (L1831) | `event.filled_qty` (L1832; no conversion) | `event.avg_fill_price` (L1833; no conversion) | `f"partial_terminated_{event.reason.lower()}"` |
  | OP L1890-1896 | `_on_order_partially_terminated` | "CO_PLUS_TGT" (L1889) | as above | as above | as above | as above |
  | OP L2072-2078 | `_on_order_status_changed` | "LIMIT_TRIPLE" (L2071) | `fill_entry.trade_id` | `event.qty_filled` (no conversion) | `float(event.avg_fill_price or 0.0)` (L2024) | `f"partial_terminated_{status.lower()}_fallback"` |
  | OP L2080-2086 | `_on_order_status_changed` | "CO_PLUS_TGT" (L2079) | as above | as above | as above | as above |

  `fill_entry` is the `_FillEntry` row of the filled ENTRY order: route (a) the row read at L1776 and passed at L1784;
  route (b) the row popped at L1811; route (c) the row popped at L1944. (lead: A10 P5-S001; confirmed)
  Check (P1 CHECK A): CONFIRMED — All six rows (sites, tests, arguments, conversions, reason strings) and the `fill_entry` sources (L1776/L1784, L1811, L1944) verified.
- P1-S009 FACT: the reason strings received. With the monitor's values (P1-S003), route (b) yields
  "partial_terminated_cancelled" or "partial_terminated_failed"; route (c) yields
  "partial_terminated_<status>_fallback" for the status admitted at OP L1939 (the monitor's five direct transitions of
  P1-S007 use CANCELLED and FAILED).
  Check (P1 CHECK A): CONFIRMED — OP L1939; reason built at OP L1887/L1895 and L2077/L2085.
- P1-S010 FACT: the fill price received. Route (a): the monitor substitutes the tracked expected price when the broker
  reports none (order_monitor L990), the expected price being place()'s `entry_price` given to `track()` (OP L1615), so
  0.0 reaches OP L2161/L2169 only if that expected price is 0.0. Route (b): `event.avg_fill_price` is the monitor's
  `entry.avg_fill_price` without substitution (order_monitor L1045) and is passed unconverted (OP L1833, L1886, L1894).
  Route (c): the monitor sends None for a non-positive price (order_monitor L1324-1326) and OP L2024 turns None into 0.0,
  passed at L2076 and L2084. No handler tests `avg_fill_price > 0` before the protective call (OP L1831-1896,
  L2023-2086, L2102-2171). What the protective methods do with 0.0: section 3.5 (AL-08). (lead: A10 P5-S001)
  (corrected at check: P1 CHECK A, P1-S010)
  Check (P1 CHECK A): CORRECTED — FACT, one line: route (b)'s price is published at monitor L1045 (`avg_fill_price=entry.avg_fill_price`); L1044 is `filled_qty`. The rest (monitor L990, OP L1615, L1833, L1886, L1894, monitor L1324-1326, OP L2024, L2076, L2084, no `> 0` test) is right.
  Draft wording:
  > - P1-S010 FACT: the fill price received. Route (a): the monitor substitutes the tracked expected price when the broker
  > reports none (order_monitor L990), the expected price being place()'s `entry_price` given to `track()` (OP L1615), so
  > 0.0 reaches OP L2161/L2169 only if that expected price is 0.0. Route (b): `event.avg_fill_price` is the monitor's
  > `entry.avg_fill_price` without substitution (order_monitor L1044) and is passed unconverted (OP L1833, L1886, L1894).
  > Route (c): the monitor sends None for a non-positive price (order_monitor L1324-1326) and OP L2024 turns None into 0.0,
  > passed at L2076 and L2084. No handler tests `avg_fill_price > 0` before the protective call (OP L1831-1896,
  > L2023-2086, L2102-2171). What the protective methods do with 0.0: section 3.5 (AL-08). (lead: A10 P5-S001)
- P1-S011 FACT: the quantity received. Route (a): `int(event.filled_qty)`, the broker's filled quantity or, when that is
  0, the tracked order's qty (order_monitor L989). Route (b): `entry.filled_qty`, published only when > 0
  (order_monitor L1033). Route (c): `event.qty_filled`, > 0 by the branch test (OP L2023). No handler compares
  `qty_filled` with `fill_entry.qty` (the requested qty) before the call; routes (b) and (c) only log both
  (OP L1835-1845, L2025-2036).
  Check (P1 CHECK A): CONFIRMED — monitor L989, L1033; OP L2023; logs OP L1835-1845, L2025-2036.
- P1-S012 FACT (the content of fill_entry; FH-38, cited): the ENTRY row is built in place() at OP L1589-1607 with
  trade_id, reservation_id, symbol, qty, leg "ENTRY", order_protocol, direction, side, sl_price, tgt_price, intent and
  `tgt_risk_reward or 0.0`, and is inserted before `order_monitor.track` (L1609-1620). `order_protocol` is place()'s
  local value, set from `self._default_protocol` (OP L961), which is the constructor argument `default_order_protocol`,
  default "LIMIT_TRIPLE" (OP L572, L617); main.py constructs the OrderPlacer without that argument (main.py
  L3061-3086), and no other non-test assignment of OrderPlacer's `_default_protocol` exists (git grep of the clone with
  the D-07 exclusions; FEE's own `_default_protocol`, FEE L67, belongs to the engine). INTERPRETATION: on the committed
  wiring every `fill_entry.order_protocol` is "LIMIT_TRIPLE", so the three CO_PLUS_TGT calls (OP L1890, L2080, L2165)
  are not reached. (lead: A10 AS-01, P5-S003)
  Check (P1 CHECK A): CONFIRMED — OP L1589-1607, L1609-1620, L961, L572, L617; main.py L3061-3087 passes no `default_order_protocol`; FEE L67 is the engine's own; no other assignment found (git grep with the D-07 exclusions). INTERPRETATION correctly labelled.
- P1-S013 FACT: no `else` follows the `elif` at any of the three sites (OP L1881-1896, L2071-2086, L2156-2171): an
  `order_protocol` other than the two literals makes no protective call and writes no log at that point; `_FillEntry`
  validates `leg` (OP L520-524) but not `order_protocol` (OP L505-536). There is no separate DELIVERY protocol value at
  the handoff: a DELIVERY-intent trade carries "DELIVERY" in `fill_entry.intent` (OP L1603) and passes through the same
  if/elif; its turn to the CNC GTT branch is inside FEE.place_deferred_exits (section 3.3). (lead: A10 P5-S003)
  Check (P1 CHECK A): CONFIRMED — No `else` after the three `elif`s; `_FillEntry` validates only `leg` (OP L520-524); intent at OP L1603.

### 1.3 The identity and status of the trade at the call (A2)

- P1-S014 FACT: the trade's identity at the call is `fill_entry.trade_id` (OP L1831, L2073, L2102), the value written
  into the row by place() (OP L1591). No handler reads the trades row before the protective call: the only `get_trade`
  calls in `_handle_entry_fill` come after it, in the registrations (OP L2181, L2210); the other two handlers make none
  (OP L1788-1912, L1914-2087).
  Check (P1 CHECK A): CONFIRMED — OP L1831, L2073, L2102, L1591; `get_trade` only at OP L2181, L2210.
- P1-S015 FACT: the trade's status at the call. Before the fill the row is PENDING_FILL (the INSERT literal in
  OM.create_trade, OM L236) or PENDING (OP L1064-1070) (A10's writes, cited). UNKNOWN_IN_FLIGHT cannot be the trade's
  status at the protective call: place() writes it only on its timeout path (OP L1449) and then re-raises (OP L1465)
  before the ENTRY fill-map row is built (OP L1588-1607), so a fill for that trade finds no row and the handlers return
  (P1-S017 (i)); at the call the earlier status is PENDING (OP L1064-1070) or, if that update failed, PENDING_FILL
  (OM L236). Each handler
  calls `OM.record_entry_fill` before the protective call; it runs `UPDATE trades SET status = 'OPEN',
  entry_actual_price = ?, entry_time = ?, qty_filled = ?, updated_at = ? WHERE trade_id = ?` with no status predicate
  and no row-count check (OM L393-432; SQL L409-420). Its exception is logged and swallowed (OP L1873-1878, L2063-2068,
  L2145-2150) and the protective call follows either way. INTERPRETATION: at the call the row is OPEN with the fill's
  price and quantity if that update succeeded, otherwise it keeps its earlier status; the protective method is not told
  which. (lead: A10 P5-S002)
  (corrected at check: P1 CHECK A, P1-S015)
  Check (P1 CHECK A): CORRECTED — FACT: UNKNOWN_IN_FLIGHT cannot be the trade's status at the protective call. place() writes it only on its timeout path (OP L1449) and then re-raises (OP L1465) before the ENTRY fill-map row is built (OP L1588-1607), so a fill for that trade finds no row and the handlers return (P1-S017 (i)). At the call the earlier status is PENDING (OP L1064-1070) or, if that update failed, PENDING_FILL (OM L236). The UPDATE (OM L410-421; the transaction opens at L409), the swallowed exception and the INTERPRETATION are right.
  Draft wording:
  > - P1-S015 FACT: the trade's status at the call. Before the fill the row is PENDING_FILL (the INSERT literal in
  > OM.create_trade, OM L236), PENDING (OP L1064-1070) or UNKNOWN_IN_FLIGHT (OP L1449) (A10's writes, cited). Each handler
  > calls `OM.record_entry_fill` before the protective call; it runs `UPDATE trades SET status = 'OPEN',
  > entry_actual_price = ?, entry_time = ?, qty_filled = ?, updated_at = ? WHERE trade_id = ?` with no status predicate
  > and no row-count check (OM L393-432; SQL L409-420). Its exception is logged and swallowed (OP L1873-1878, L2063-2068,
  > L2145-2150) and the protective call follows either way. INTERPRETATION: at the call the row is OPEN with the fill's
  > price and quantity if that update succeeded, otherwise it keeps its earlier status; the protective method is not told
  > which. (lead: A10 P5-S002)
- P1-S016 FACT: capital before the call. Each handler calls `FundManager.commit_to_used(reservation_id,
  actual_fill_price, actual_qty)` before `record_entry_fill` (OP L1848-1853, L2039-2044, L2117-2122; A09's method); its
  exception is logged and swallowed (OP L1854-1863, L2045-2053, L2123-2135). The comments at OP L1863 and L2129-2135
  state that `commit_to_used` has already fired hard_kill on such a failure (an intent source; A09's and A13's side,
  not studied). No handler reads the kill switch before the protective call (OP L1788-1896, L1914-2086, L2089-2171).
  Whether the protective methods read it: section 3 (AL-15).
  Check (P1 CHECK A): CONFIRMED — OP L1848-1863, L2039-2053, L2117-2135; comments L1863, L2129-2135; no kill-switch read in the handlers.

### 1.4 Guards, deduplication and ownership before protection starts (A2)

- P1-S017 FACT (present): (i) fill-map membership: an event whose `internal_order_id` has no row is ignored without a
  log (OP L1778-1780, L1813-1815, L1945-1946); (ii) the leg test: only ENTRY rows reach a protective call
  (OP L1783-1786, L1817-1829, L1948-1959); (iii) route (c)'s status filter (L1938-1940) and its `qty_filled > 0` test
  (L2023); (iv) the protocol if/elif (P1-S013); (v) in routes (b) and (c) the row is popped under `_fill_map_lock`
  (L1810-1811, L1943-1944), which the docstrings name as the idempotency mechanism (L1806-1807, L1935-1936).
  Check (P1 CHECK A): CONFIRMED — (i) to (v) verified, including docstrings L1806-1807, L1935-1936.
- P1-S018 FACT (route (a)): `_on_order_filled` reads the row with `get()` and releases the lock (L1775-1776);
  `_handle_entry_fill` pops it in a second lock acquisition and does not test the pop's result (L2099-2100), so route
  (a) has no check of its own that the row was still present. INTERPRETATION: on route (a) deduplication rests on the
  publisher: the monitor publishes OrderFilled only after a successful transition to COMPLETE (order_monitor L992-994),
  and its single polling thread delivers synchronously (P1-S001, P1-S002); a second delivery for the same
  `internal_order_id` between OP L1776 and L2100 would need a second publishing thread. UNKNOWN / NOT ESTABLISHED:
  whether such a double delivery occurred at runtime.
  Check (P1 CHECK A): CONFIRMED — OP L1775-1776, L2099-2100; monitor L992-994. The only Live OrderFilled publisher is monitor L1000 (the shutdown path of P1-M01 publishes OrderStatusChanged only), so the INTERPRETATION holds; UNKNOWN correctly kept.
- P1-S019 FACT (absent before the protective call, in all three handlers): no read of the trade's current status
  (P1-S014); no test that protective orders already exist for the trade (no orders-table or broker read in OP
  L1788-1896, L1914-2086, L2089-2171); no `avg_fill_price > 0` test (P1-S010); no comparison of `qty_filled` with the
  requested qty (P1-S011); no kill-switch test (P1-S016); no test of `fill_entry.sl_price` or `tgt_price`; no broker
  position read; no ownership check other than fill-map membership. What the protective methods themselves check:
  section 3.
  Check (P1 CHECK A): CONFIRMED — No status read, orders/broker read, price, qty, kill-switch, sl/tgt or position check in OP L1788-1896, L1914-2086, L2089-2171.

### 1.5 What the handlers do with the outcome (A1)

- P1-S020 FACT: both protective methods are declared `-> None` (OP L2833, L3135), and each of the six calls is a bare
  expression statement whose value is neither assigned nor tested (OP L1882-1888, L1890-1896, L2072-2078, L2080-2086,
  L2157-2163, L2165-2171). The handlers learn nothing of the protective outcome; protection failure is handled, if at
  all, inside the protective methods (section 3). (lead: A10 P5-S005; confirmed)
  Check (P1 CHECK A): CONFIRMED — OP L2833, L3135 (`-> None`); six bare expression statements.
- P1-S021 FACT: after the call, route (b) sends the "PARTIAL FILL" alert when a notifier is wired, with the body
  beginning "{symbol}: {qty_filled}/{fill_entry.qty} qty filled @ {avg_price:.2f}" (OP L1902-1903) and including
  "SL placed for {qty_filled} shares | unfilled portion cancelled" (OP L1898-1912), whenever the protective method
  returns (on every returned route, including SL-only, emergency exit and hard kill); the alert block follows the
  protective call with no `finally`, so when the protective method raises (the exceptions listed in P1-S148) the
  handler is left before L1898 and no PARTIAL FILL alert is sent; route (c) returns at L2087 with no alert; route (a) continues to the two registrations (section 2) and ends.
  (lead: A10 P5-S004)
  (corrected at check: P1 CHECK A, P1-S021)
  Check (P1 CHECK A): CORRECTED — FACT, scope of "whatever the protective outcome": the alert block (OP L1898-1912) follows the protective call with no `finally`; when the protective method raises (the exceptions listed in P1-S148), the handler is left before L1898 and no PARTIAL FILL alert is sent. "Whatever the outcome" holds only when the protective method returns (on every returned route, including SL-only, emergency exit and hard kill). The body also begins "{symbol}: {qty_filled}/{fill_entry.qty} qty filled @ {avg_price:.2f}" (OP L1902-1903).
  Draft wording:
  > - P1-S021 FACT: after the call, route (b) sends the "PARTIAL FILL" alert when a notifier is wired, with the body
  > "SL placed for {qty_filled} shares | unfilled portion cancelled" (OP L1898-1912), whatever the protective outcome;
  > route (c) returns at L2087 with no alert; route (a) continues to the two registrations (section 2) and ends.
  > (lead: A10 P5-S004)
- P1-S022 FACT: no handler wraps its protective call in try/except (OP L1880-1896, L2070-2086, L2156-2171).
  INTERPRETATION: an exception leaving a protective method would leave the handler and reach `EventBus.publish`, which
  logs it and raises `EventDispatchError` to the publisher after the other subscribers have run (core/events.py
  L325-345); on route (a) the registrations at OP L2173-2240 would then not run. Whether either protective method can
  raise to its caller is established in section 3 (AL-18).
  Check (P1 CHECK A): CONFIRMED — No `try` around the six calls; core/events.py L325-345; registrations OP L2173-2240.
- P1-S023 FACT (thread and timing; H30): everything from the handler down to the protective methods runs synchronously
  on the thread that called `EventBus.publish` (P1-S001), in Live the order monitor's "order-monitor" daemon thread
  (P1-S002), with one exception: a route (c) event published by the shutdown cancel (monitor L564, from
  `cancel_all_entry_orders` called at main.py L1768) runs the handler and any protective call on the main thread, while
  the poll thread is still running until `order_monitor.stop()` (main.py L1774) (P1-M01); the handler returns only after the protective call returns, so the monitor's poll cycle waits for it
  (core/events.py L325-327). UNKNOWN / NOT ESTABLISHED: its duration (no surviving runtime evidence; A10 AL-10 stays
  UNKNOWN). (lead: A10 P5-S001)
  (corrected at check: P1 CHECK A, P1-S023)
  Check (P1 CHECK A): CORRECTED — FACT, one exception to the thread claim: a route (c) event published by the shutdown cancel (monitor L564, from `cancel_all_entry_orders` called at main.py L1768) runs the handler and any protective call on the main thread, while the poll thread is still running until `order_monitor.stop()` (main.py L1774). Otherwise right (core/events.py L325-327); UNKNOWN duration correctly kept. See P1-M01.
  Draft wording:
  > - P1-S023 FACT (thread and timing; H30): everything from the handler down to the protective methods runs synchronously
  > on the thread that called `EventBus.publish` (P1-S001), in Live the order monitor's "order-monitor" daemon thread
  > (P1-S002); the handler returns only after the protective call returns, so the monitor's poll cycle waits for it
  > (core/events.py L325-327). UNKNOWN / NOT ESTABLISHED: its duration (no surviving runtime evidence; A10 AL-10 stays
  > UNKNOWN). (lead: A10 P5-S001)
- P1-S024 FACT (AS-11; FH-38, cited): the "ORDER PLACED" alert is sent at the end of place() (OP L1742-1763), after
  the ENTRY order is placed and registered (OP L1588-1621) and before any fill event; its body comes from
  `_format_order_placed_body` (OP L844-869) and states "Fill: ₹{entry_price}" and "SL: ₹{sl_price} ✓ | TGT:
  ₹{tgt_price} ✓" (OP L866-867) from place()'s planned values. The protective orders are placed later, inside the fill
  handlers (P1-S004 to P1-S008). INTERPRETATION: when the alert is sent, no protective order exists yet for a
  LIMIT_TRIPLE trade (the entry protocol returns no SL or TGT id; proved in section 9), so the tick marks do not report
  placed protection. Which A11 alerts report the actual protective outcome: section 3 and section 10 (L1-093).
  (lead: A10 AS-11)
  Check (P1 CHECK A): CONFIRMED — OP L1742-1763, L1588-1621, L844-869, L866-867; INTERPRETATION correctly labelled (entry protocols return no SL/TGT id, P1-S139). Not wrong but incomplete: the body's last line is "Smart TGT monitoring: ACTIVE (FIXED mode)" or "... disabled" (OP L860-863, L868), from `smart_on` = manager wired and config wired and `smart_tgt.enabled` (OP L1746-1750); see P1-M03.
  Resolution (Round 2 record, section 2 (F-1)): the statement stands as written; the check's note above is added as
  the checker gives it (the alert's smart-target line: P1-M03).

## 2. The manager registrations (the call side; FH-05)
(the managers' own side is P3's.)

- P1-S025 FACT: both registrations are made only in `_handle_entry_fill` (route (a)) and after its protective call
  (OP L2156-2171): first BreakevenManager (OP L2173-2199), then SmartTgtManager (OP L2201-2240). Routes (b) and (c)
  make no registration (OP L1788-1912, L1914-2087). Neither registration reads the protective outcome (P1-S020); each
  runs whatever the protective call did. (lead: A10 P5-S004)
  Check (P1 CHECK A): CONFIRMED — OP L2156-2171, L2173-2199, L2201-2240; routes (b), (c) make none.
- P1-S026 FACT (BreakevenManager gate): four conditions, all required (OP L2174-2179): `fill_entry.order_protocol ==
  "LIMIT_TRIPLE"`; `self._breakeven_manager is not None`; `getattr(fill_entry, "strategy_obj", None) is not None`;
  `getattr(fill_entry.strategy_obj, "trailing_sl_enabled", False)`. `_FillEntry` declares `__slots__` without
  "strategy_obj" (OP L498-503) and defines no such attribute (OP L479-536), so an instance cannot carry it and the
  third condition is false for every row; no code in the clone sets `strategy_obj` on a fill-map row (git grep, D-07
  exclusions: the only fill-entry uses are OP L2177, L2178 and L2183). Separately, main.py constructs the OrderPlacer
  without `breakeven_manager` (main.py L3061-3086), so `self._breakeven_manager` keeps its default None (OP L577, L622).
  INTERPRETATION: the BreakevenManager registration is not reached on the committed wiring and could not be reached
  even with a manager wired. (lead: A10 AL-06)
  Check (P1 CHECK A): CONFIRMED — OP L2174-2179, `__slots__` L498-503 without strategy_obj, L479-536; uses only at OP L2177, L2178, L2183; main.py passes no `breakeven_manager`; OP L577, L622.
- P1-S027 FACT (BreakevenManager call, as written): inside `try` (OP L2180-2193): `get_trade(trade_id)` (L2181); a None
  row skips the registration with no log (L2182, no `else`); otherwise `register_trade(trade_id=trade_id,
  symbol=fill_entry.symbol, direction=fill_entry.direction, entry_price=float(event.avg_fill_price),
  target_price=float(trade_row.get("tgt_initial", 0) or 0), breakeven_trigger_pct=float(s.trailing_sl_breakeven_trigger_pct),
  partial_lock_trigger_pct=float(s.trailing_sl_partial_lock_trigger_pct),
  partial_lock_sl_pct=float(s.trailing_sl_partial_lock_sl_pct))` with `s = fill_entry.strategy_obj` (L2183-2193); the
  keywords match `BreakevenManager.register_trade`'s parameters (orders/breakeven_manager.py L116-126). Any exception
  is logged (`log_exception`, then ERROR `order_placer.breakeven_register_failed` with trade_id and the error text) and
  not re-raised (L2194-2199); the return value is not read.
  Check (P1 CHECK A): CONFIRMED — OP L2180-2199; keywords match orders/breakeven_manager.py L116-126.
- P1-S028 FACT (SmartTgtManager gate): three conditions (OP L2204-2208): `fill_entry.order_protocol == "CO_PLUS_TGT"`;
  `self._smart_tgt_manager is not None`; `self._smart_tgt_config is not None`. main.py passes both
  (`smart_tgt_manager=smart_tgt`, main.py L3071; `smart_tgt_config=app_config.system.smart_tgt`, main.py L3072; the
  manager is constructed at main.py L2973-2988), and the OrderPlacer constructor raises ValueError if a manager is given
  without a config (OP L597-603). INTERPRETATION: with every `order_protocol` "LIMIT_TRIPLE" on the committed wiring
  (P1-S012), the first condition is never met and `SmartTgtManager.register_trade` is not reached from OP.
  (lead: A10 AS-01, AL-06)
  Check (P1 CHECK A): CONFIRMED — OP L2204-2208; main.py L3071, L3072, L2973-2988; ValueError OP L597-603.
- P1-S029 FACT (SmartTgtManager call, as written): inside `try` (OP L2209-2232): `get_trade(trade_id)` (L2210); a None
  row raises `RuntimeError("trade ... vanished before register")` (L2211-2212); `initial_sl =
  float(trade_row["sl_initial"])` (L2213; INTERPRETATION: a NULL column would raise TypeError); `token = 0`, replaced by
  `instrument_cache.get_by_symbol(symbol).instrument_token` when a cache is set, any exception there resetting it to 0
  (L2214-2221, comment "cache miss; smart_tgt tolerates 0"); then `register_trade(trade_id, symbol,
  instrument_token=token, direction, entry_price=event.avg_fill_price` (unconverted)`, initial_sl,
  qty=event.filled_qty, trigger_pct=self._smart_tgt_config.trigger_pct, step_pct=self._smart_tgt_config.step_pct)`
  (L2222-2232), whose keywords match `SmartTgtManager.register_trade`'s parameters (orders/smart_tgt_manager.py
  L237-248). `trigger_pct` and `step_pct` are read as plain attributes with no fallback (L2230-2231). Any exception,
  including the RuntimeError above and the ValueError that `register_trade` raises for a trade already registered
  (smart_tgt_manager.py L251, L260-262), is logged (`log_exception`, then CRITICAL `order_placer.smart_tgt_register_failed`
  with trade_id, symbol and error) and not re-raised (OP L2233-2240; comment "Do NOT re-raise: trade is open;
  reconciler + manual ops as backstop"); the return value is not read. (lead: A10 AX-04)
  (corrected at check: P1 CHECK A, P1-S029)
  Check (P1 CHECK A): CORRECTED — Label only. "(L2213; a NULL column would raise TypeError)" is interpreter semantics (`float(None)`), INTERPRETATION, not FACT. All lines verified: OP L2209-2240, L2211-2212, L2213, L2214-2221, L2222-2232, L2230-2231; smart_tgt_manager.py L237-248, L251, L260-262.
  Draft wording:
  > - P1-S029 FACT (SmartTgtManager call, as written): inside `try` (OP L2209-2232): `get_trade(trade_id)` (L2210); a None
  > row raises `RuntimeError("trade ... vanished before register")` (L2211-2212); `initial_sl =
  > float(trade_row["sl_initial"])` (L2213; a NULL column would raise TypeError); `token = 0`, replaced by
  > `instrument_cache.get_by_symbol(symbol).instrument_token` when a cache is set, any exception there resetting it to 0
  > (L2214-2221, comment "cache miss; smart_tgt tolerates 0"); then `register_trade(trade_id, symbol,
  > instrument_token=token, direction, entry_price=event.avg_fill_price` (unconverted)`, initial_sl,
  > qty=event.filled_qty, trigger_pct=self._smart_tgt_config.trigger_pct, step_pct=self._smart_tgt_config.step_pct)`
  > (L2222-2232), whose keywords match `SmartTgtManager.register_trade`'s parameters (orders/smart_tgt_manager.py
  > L237-248). `trigger_pct` and `step_pct` are read as plain attributes with no fallback (L2230-2231). Any exception,
  > including the RuntimeError above and the ValueError that `register_trade` raises for a trade already registered
  > (smart_tgt_manager.py L251, L260-262), is logged (`log_exception`, then CRITICAL `order_placer.smart_tgt_register_failed`
  > with trade_id, symbol and error) and not re-raised (OP L2233-2240; comment "Do NOT re-raise: trade is open;
  > reconciler + manual ops as backstop"); the return value is not read. (lead: A10 AX-04)
- P1-S030 FACT (order and failure): route (a) runs commit_to_used -> record_entry_fill -> protective call ->
  BreakevenManager registration -> SmartTgtManager registration (OP L2117-2240), the order that the module docstring's
  OP-NS2 states ("commit → record → exits → smart_tgt register", OP L121-124). A registration failure is only logged:
  no alert, no retry, no change to the protective orders, no trade-row write and no hard_kill (OP L2194-2199,
  L2233-2240). An exception leaving the protective call would prevent both registrations (P1-S022). The comment at
  OP L2202-2203 states that LIMIT_TRIPLE "legs have static SL orders already at the broker" (intent source only).
  Check (P1 CHECK A): CONFIRMED — OP L121-124 (OP-NS2), L2194-2199, L2233-2240, comment L2202-2203.

## 3. The first protective placement (sub-sections per function, in call order)

Call order (FACT): handler -> `OP._place_limit_triple_exits` (OP L2825-3126) or `OP._place_co_tgt_exit`
(OP L3128-3326) -> `FEE.place_deferred_exits` (OP L2897, L3191; FEE L121-211) -> `LIM.place_exits` (FEE L206-211) or
`CO.place_exits` (FEE L200-204), or, for intent "DELIVERY" with a CNC GTT placer, `CncGttPlacer.place_for_fill`
(FEE L151-156; P5's). The sub-sections follow that order. (lead: A10 P5-S007)

### 3.1 OP._place_limit_triple_exits (FH-06)

- P1-S031 FACT (inputs and sources): keyword-only inputs trade_id, fill_entry, qty_filled, avg_fill_price and reason
  (OP L2825-2833), supplied by the three handlers (P1-S008). From `fill_entry` the method reads direction, sl_price,
  tgt_price, tgt_risk_reward, trade_id, symbol, side, intent and reservation_id (OP L2873-2880, L2899-2906, L3050-3057,
  L3122). It reads no database row and makes no broker read of its own before the placement call (OP L2863-2908).
  Check (P1 CHECK A): CONFIRMED — OP L2825-2833; reads at L2873-2880, L2899-2906, L3050-3057, L3122; no DB or broker read before L2908.
- P1-S032 FACT (guard present; guards absent): `qty_filled <= 0` logs WARNING
  `order_placer.limit_triple_exits_skipped_zero_qty` and returns, with no alert and no state write (OP L2863-2868).
  There is no other input check before the placement: none of `avg_fill_price > 0`, `sl_price > 0`, the stop being on
  the protective side of the fill, the direction, side or intent values, the trade's status, or protective orders
  already existing for the trade (OP L2863-2908).
  Check (P1 CHECK A): CONFIRMED — OP L2863-2868; no other check before L2908.
- P1-S033 FACT (the carve-out values; FH-36, cited only): the target is recalculated at OP L2872-2879 by
  `calc_tgt_price(direction=fill_entry.direction, entry_price=avg_fill_price, sl_price=fill_entry.sl_price,
  rr_ratio=self._resolve_fill_rr(fill_entry.tgt_risk_reward, fill_entry.trade_id, fill_entry.symbol))`.
  `_resolve_fill_rr` (OP L4153-4178) returns `float(tgt_risk_reward)` when it is truthy and > 0, else logs WARNING
  `order_placer.rr_fallback_to_default` and returns `self._rr_ratio` (constructor default 2.0, OP L571; main.py passes
  no `rr_ratio`, main.py L3061-3086). The returned `actual_tgt_price` is (i) logged with the placement-time target
  `fill_entry.tgt_price` and the difference (OP L2880-2894), (ii) passed as `tgt_price` to `place_deferred_exits`
  (OP L2903) and (iii) passed as `intended_tgt` to `_verify_exits_placed` (OP L3123). The stop is not recalculated:
  `fill_entry.sl_price` is passed as `sl_price` (OP L2902) and as `intended_sl` (OP L3122). Nothing in OP L2825-3126
  writes `actual_tgt_price` to the trades row (`tgt_initial` is written only at trade creation, OP L1005). A09's formula
  is not re-audited; A10's caller-side facts: A10 STUDY 5.9. (lead: A10 STUDY 5.9)
  Check (P1 CHECK A): CONFIRMED — OP L2872-2879, L4153-4178, L571, L2880-2894, L2903, L3123, L2902, L3122, L1005.
- P1-S034 FACT: the target recalculation (OP L2872-2879) and its log (OP L2883-2894) run before the `try` at OP L2896.
  `calc_tgt_price` contains no raise statement (orders/price_math.py L100-116) and `_resolve_fill_rr` none
  (OP L4153-4178). INTERPRETATION: an exception there could arise only from operand types; the code-defined sources
  are floats and strings (`_FillEntry` defaults OP L514-518; `direction` set to "LONG"/"SHORT" in place(), OP L964;
  the fill price, P1-S010); if one did arise it would leave the method unhandled (P1-S022).
  Check (P1 CHECK A): CONFIRMED — pm L100-116 has no `raise`; OP L4153-4178 none; OP L514-518, L964; INTERPRETATION labelled.
- P1-S035 FACT (the placement call): inside `try` (OP L2896-2908):
  `self._engine.place_deferred_exits(order_protocol="LIMIT_TRIPLE", symbol=fill_entry.symbol,
  entry_side=fill_entry.side, qty=qty_filled, sl_price=fill_entry.sl_price, tgt_price=actual_tgt_price,
  intent=fill_entry.intent, trade_id=trade_id, tag=trade_id, entry_fill=avg_fill_price)`. `order_protocol` is the
  literal "LIMIT_TRIPLE", not `fill_entry.order_protocol`. The result is held as `legs`. (lead: A10 P5-S007)
  Check (P1 CHECK A): CONFIRMED — OP L2896-2908; literal "LIMIT_TRIPLE".
- P1-S036 FACT (the exception route): `except Exception as exc` (OP L2909) catches everything raised below, including
  BrokerError and its subclasses SLUnplaceableError and OrderRejectedError (core/exceptions.py L158, L166, L180) and
  ValueError (the adapter's input validation, A04: broker/zerodha_adapter.py L2090-2115; `calc_sl_limit_price`,
  orders/price_math.py L199-216). If `self._is_ltp_validation_error(exc)` (OP L2911; FH-25, P2's) is true, it calls
  `_add_to_exit_retry(trade_id, fill_entry, qty_filled, avg_fill_price, reason)` (OP L2912-2918; FH-22, P2's) and
  returns (OP L2919), with no log, alert or state write at this level. Otherwise it calls `log_exception` and logs
  CRITICAL "order_placer.limit_triple_exits_failed LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED: ENTRY filled but
  SL/TGT placement raised; position has no protection" with trade_id, symbol, qty_filled, sl_price, the placement-time
  `fill_entry.tgt_price` (not `actual_tgt_price`), intent, reason, error and error_type (OP L2922-2938); then
  `_emergency_market_exit(trade_id, fill_entry, qty_filled, reason=f"sl_placement_failed: {type(exc).__name__}")`
  (OP L2940-2943; FH-29, P2's) and `_fire_hard_kill_for_unprotected_position(trade_id, exc)` (OP L2944; FH-26, P2's;
  the kill switch is A13's); then returns (OP L2945). The exception is not re-raised. (lead: A10 P5-S009)
  Check (P1 CHECK A): CONFIRMED — OP L2909-2945; core/exceptions.py L158, L166, L180; adapter L2090-2115; pm L199-216.
- P1-S037 FACT and INTERPRETATION (where the exception arose is not distinguished): LIM.place_exits places the SL
  before the TGT (LIM L381-426, then L465-474) and catches only BrokerError around each adapter call (LIM L392,
  L475). FACT: a non-BrokerError raised by the TGT adapter call (for example the adapter's ValueError for a LIMIT
  price <= 0, broker/zerodha_adapter.py L2106-2109) leaves `place_exits` after the SL order was accepted
  (LIM L410-426), and the SL's ids never reach OP. INTERPRETATION: OP then logs "position has no protection"
  (OP L2923-2926) and runs the emergency exit and the hard kill while the SL order placed by this attempt may stand at
  the broker, absent from the orders table and the fill map; a TGT price <= 0 reaches the adapter only when no circuit
  data was obtained (LIM L319-323; the clamp marks a non-positive price unplaceable, orders/price_math.py L335-339) and
  the recalculated target is not positive (for example a SHORT trade with a 0.0 fill price, section 3.5). Whether the
  emergency exit cancels such an order is P2's (FH-28, FH-29); the mechanism is recorded once, in P2, at P2-M04
  (pointer). UNKNOWN / NOT ESTABLISHED: whether this occurred at runtime.
  (corrected at E4: Round 2 record, section 7, P2-M04; section 11, C-1)
  Check (P1 CHECK A): CONFIRMED — LIM L381-426, L392, L465-475; adapter L2106-2109 (the validation, adapter L560-562, runs before any broker call; the Live token acquire L622 is outside the adapter's `try` at L638); LIM L319-323; pm L335-339; SHORT target from 0.0 is negative (pm L113-116). Labels right.
  Resolution (Round 2 record, section 7, P2-M04; section 11, C-1): Claude's cross-reference: the mechanism of P2-M04 answers P1-S037's handoff question for the first placement (OP L2909-2944, emergency exit at L2940): an SL accepted by the failed attempt has no orders row and is not cancelled before the closing order. Recorded once in P2 (P2-M04), with this pointer from P1-S037.
  Draft wording:
  > - P1-S037 FACT and INTERPRETATION (where the exception arose is not distinguished): LIM.place_exits places the SL
  > before the TGT (LIM L381-426, then L465-474) and catches only BrokerError around each adapter call (LIM L392,
  > L475). FACT: a non-BrokerError raised by the TGT adapter call (for example the adapter's ValueError for a LIMIT
  > price <= 0, broker/zerodha_adapter.py L2106-2109) leaves `place_exits` after the SL order was accepted
  > (LIM L410-426), and the SL's ids never reach OP. INTERPRETATION: OP then logs "position has no protection"
  > (OP L2923-2926) and runs the emergency exit and the hard kill while the SL order placed by this attempt may stand at
  > the broker, absent from the orders table and the fill map; a TGT price <= 0 reaches the adapter only when no circuit
  > data was obtained (LIM L319-323; the clamp marks a non-positive price unplaceable, orders/price_math.py L335-339) and
  > the recalculated target is not positive (for example a SHORT trade with a 0.0 fill price, section 3.5). Whether the
  > emergency exit cancels such an order is P2's (FH-28, FH-29). UNKNOWN / NOT ESTABLISHED: whether this occurred at
  > runtime.
- P1-S038 FACT (the DELIVERY result): if `getattr(legs, "is_gtt", False)` (OP L2951), the method calls
  `_finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, reason)` (OP L2952; FH-34, P5's) and returns (OP L2953):
  no orders-table insert, no fill-map rows, no monitor tracking and no after-check on this route (comment
  OP L2947-2950). FEE sets `is_gtt=True` only on its DELIVERY branch (FEE L165-177; section 3.3).
  Check (P1 CHECK A): CONFIRMED — OP L2947-2953; FEE L165-177.
- P1-S039 FACT (the SL-only result): if `not legs.tgt_placed` (OP L2961), the method calls
  `_persist_sl_only_protected(trade_id, fill_entry, qty_filled, legs, reason)` (OP L2962-2965; FH-13, section 4.1),
  then `record_exits_verification(trade_id, 0, "TGT unplaced (SL standing; TGT retry queued)")` inside `try ... except
  Exception: pass` (OP L2969-2974), and returns (OP L2975); the comment says "No fresh alert" (OP L2966-2968). No
  after-check runs on this route.
  Check (P1 CHECK A): CONFIRMED — OP L2961-2975.
- P1-S040 FACT (no product resolver): if `self._product_resolver is None` (OP L2979), it logs CRITICAL
  "order_placer.limit_triple_exits_no_product_resolver LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" and calls
  `_fire_hard_kill_for_unprotected_position(trade_id, RuntimeError("product_resolver missing; cannot persist exit
  legs"))`, then returns (OP L2983-2992): the accepted SL and TGT orders are not persisted, tracked or cancelled on
  this route. main.py passes `product_resolver=product_resolver` (main.py L3070).
  Check (P1 CHECK A): CONFIRMED — OP L2979-2992; main.py L3070.
- P1-S041 FACT (the order rows): `product = self._product_resolver.resolve(fill_entry.intent)` (OP L2994; outside any
  `try`; A04's resolver) and `exit_side = "SELL" if fill_entry.side == "BUY" else "BUY"` (OP L2995). Two
  `OrderInsertSpec` rows (OP L2996-3018): SL with `broker_order_id=legs.sl_broker_order_id`, leg "SL",
  `transaction_type=exit_side`, `order_type=legs.sl_order_type`, product, variety "regular", `qty_requested=qty_filled`,
  `price=legs.sl_price` (the stop-limit price) and `trigger_price=legs.sl_trigger_price`; TGT with
  `broker_order_id=legs.tgt_broker_order_id`, leg "TGT", exit_side, order_type "LIMIT", product, variety "regular",
  `qty_requested=qty_filled` and `price=legs.tgt_price`. Then `self._om.insert_orders_atomic(trade_id, specs)`
  (OP L3024-3025), which inserts both rows in one transaction with status 'PENDING', `qty_filled` 0, `avg_fill_price`
  NULL, and a price or trigger that is not > 0 stored as NULL (OM L339-392; A10's helper, cited at this call site).
  Check (P1 CHECK A): CONFIRMED — OP L2994-3025; OM L339-392 ('PENDING' L377; NULL for not > 0, L387-388).
- P1-S042 FACT (persist failure): on any exception (OP L3026) the method calls `log_exception`, logs CRITICAL
  "order_placer.limit_triple_exits_persist_failed LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED: SL/TGT placed at
  broker but DB persist failed; cancelling legs" (OP L3027-3037), calls `_cancel_broker_orders([sl id, tgt id],
  reason=f"limit_triple_exits_persist_failed: {type(exc).__name__}")` (OP L3038-3041; section 5) and
  `_fire_hard_kill_for_unprotected_position(trade_id, exc)` (OP L3042), and returns (OP L3043). INTERPRETATION: no
  emergency exit runs on this route, so after successful cancels the filled position has no protective order until
  another component acts (the hard kill's flatten is A13's).
  Check (P1 CHECK A): CONFIRMED — OP L3026-3043; INTERPRETATION labelled.
- P1-S043 FACT (registration for tracking): after the persist, under `_fill_map_lock`,
  `_fill_map[legs.sl_internal_id] = _FillEntry(trade_id, reservation_id=fill_entry.reservation_id, symbol,
  qty=qty_filled, leg "SL", order_protocol "LIMIT_TRIPLE", direction)` (OP L3049-3058), then
  `order_monitor.track(internal_order_id=legs.sl_internal_id, broker_order_id=legs.sl_broker_order_id, symbol,
  side=exit_side, qty=qty_filled, expected_price=legs.sl_trigger_price, placed_at=now, leg="SL")` (OP L3059-3068);
  then the same for the TGT (OP L3070-3089; `expected_price=legs.tgt_price`, leg "TGT"); the comment cites OP-AR1
  (row before track, OP L3045-3046). The exit rows leave side, sl_price, tgt_price, intent and tgt_risk_reward at their
  defaults (OP L514-518).
  Check (P1 CHECK A): CONFIRMED — OP L3045-3089; defaults OP L514-518.
- P1-S044 FACT (tracking failure): on any exception in that block (OP L3090) the method calls `log_exception`, logs
  CRITICAL "order_placer.limit_triple_exits_track_failed LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED: SL/TGT
  persisted but track() failed; exits may not update DB on fill" (OP L3091-3097), cancels nothing (comment
  OP L3098-3100: "reconciler will catch any monitor coverage gap"), calls `_fire_hard_kill_for_unprotected_position`
  (OP L3101) and returns (OP L3102). Rows already inserted into `_fill_map` are not removed on this route (no pop in
  OP L3090-3102), unlike place()'s cleanup (OP L1693-1695).
  Check (P1 CHECK A): CONFIRMED — OP L3090-3102; no pop; place()'s cleanup pop at OP L1695.
- P1-S045 FACT (success): INFO "order_placer.limit_triple_exits_placed" with trade_id, symbol, qty_filled,
  sl_broker_id, sl_order_type, tgt_broker_id and reason (OP L3104-3115); then `_verify_exits_placed(trade_id, symbol,
  protocol="LIMIT_TRIPLE", intended_sl=fill_entry.sl_price, intended_tgt=actual_tgt_price, qty_filled,
  sl_clamp_price=legs.sl_trigger_price if legs.sl_clamped else None, tgt_clamp_price=legs.tgt_price if
  legs.tgt_clamped else None)` (OP L3120-3126; section 4.2). The method contains no notifier or alert call on any route
  (no `_notifier` or `send_alert` in OP L2825-3328); alerts, if any, come from the helpers it calls (P2's, section 4).
  Check (P1 CHECK A): CONFIRMED — OP L3104-3126; no `_notifier`/`send` in OP L2825-3328.
- P1-S046 FACT (writes in execution order, success route): (1) the SL and TGT orders rows in one transaction
  (OP L3025); (2) the fill-map rows and monitor tracking (OP L3049-3089); (3) the after-check's writes (section 4.2).
  The method itself writes nothing to the trades row on this route.
  Check (P1 CHECK A): CONFIRMED — Order of writes verified.
- P1-S047 FACT (locks and thread; H30): the method takes `_fill_map_lock` twice, each time only around one dict
  assignment (OP L3049-3058, L3070-3079); the broker calls below it run with no OrderPlacer lock held; everything runs
  on the handler's thread (P1-S023).
  Check (P1 CHECK A): CONFIRMED — OP L3049-3058, L3070-3079.

### 3.2 OP._place_co_tgt_exit (FH-07)

- P1-S048 FACT (inputs and guard): the same keyword-only inputs (OP L3128-3136). `qty_filled <= 0` logs WARNING
  `order_placer.co_tgt_exit_skipped_zero_qty` and returns (OP L3157-3162); no other input check before the placement
  (OP L3157-3201).
  Check (P1 CHECK A): CONFIRMED — OP L3128-3136, L3157-3162.
- P1-S049 FACT (the carve-out value; FH-36, cited only): the target is recalculated at OP L3166-3173 with the same
  inputs as at OP L2872 and is logged with the placement-time target (OP L3174-3188), passed as `tgt_price`
  (OP L3197) and as `intended_tgt` (OP L3325). The method places no stop: the cover order's stop is the bracket placed
  at entry (`CO.execute`, `trigger_price=sl_price`, `variety="co"`, CO L123-133; FH-38, cited). (lead: A10 STUDY 5.9)
  Check (P1 CHECK A): CONFIRMED — OP L3166-3188, L3197, L3325; CO L123-133.
- P1-S050 FACT (the placement call): inside `try` (OP L3190-3201): `place_deferred_exits(order_protocol="CO_PLUS_TGT",
  symbol, entry_side=fill_entry.side, qty=qty_filled, sl_price=fill_entry.sl_price` (comment "Not used by CO protocol,
  but required by signature")`, tgt_price=actual_tgt_price, intent=fill_entry.intent, trade_id, tag=trade_id)`; no
  `entry_fill` is passed (FEE default 0.0, FEE L133; FEE's CO route does not use it, FEE L199-204).
  Check (P1 CHECK A): CONFIRMED — OP L3190-3201; FEE L133 default; FEE L199-204.
- P1-S051 FACT (the exception route): `except Exception` (OP L3202): `log_exception`; CRITICAL
  "order_placer.co_tgt_exit_failed CO_TGT_FAILED_POSITION_UNPROTECTED: CO ENTRY filled but TGT placement raised;
  position has no take-profit protection" (OP L3203-3218); `_fire_hard_kill_for_unprotected_position(trade_id, exc)`
  (OP L3219); return (OP L3220). This route has no LTP-validation test, no exit retry and no emergency exit (contrast
  OP L2911-2943).
  Check (P1 CHECK A): CONFIRMED — OP L3202-3220.
- P1-S052 FACT (no GTT test): the method tests neither `legs.is_gtt` nor `legs.tgt_placed` (OP L3190-3326), while
  FEE's DELIVERY branch does not test `order_protocol` (FEE L151) and returns `tgt_broker_order_id` and
  `tgt_internal_id` "gtt:<id>" (FEE L165-177). INTERPRETATION: a CO_PLUS_TGT trade with intent "DELIVERY" would have its
  GTT persisted as a TGT orders row and tracked by the order monitor as a TGT leg (OP L3237-3296); with every
  `order_protocol` "LIMIT_TRIPLE" on the committed wiring (P1-S012) this route is not reached.
  Check (P1 CHECK A): CONFIRMED — No `is_gtt`/`tgt_placed` test in OP L3190-3326; FEE L151, L165-177; INTERPRETATION labelled.
- P1-S053 FACT (no product resolver): OP L3223-3233 repeat the pattern of P1-S040 (CRITICAL with the
  CO_TGT_FAILED_POSITION_UNPROTECTED tag; hard kill with `RuntimeError("product_resolver missing; cannot persist TGT
  leg")`; return): the accepted TGT stays at the broker unpersisted and untracked.
  Check (P1 CHECK A): CONFIRMED — OP L3223-3233.
- P1-S054 FACT (the order row): `product = resolve(fill_entry.intent)` (OP L3235), `exit_side` (OP L3236), one
  `OrderInsertSpec` (`broker_order_id=legs.tgt_broker_order_id`, leg "TGT", exit_side, "LIMIT", product, variety
  "regular", `qty_requested=qty_filled`, `price=legs.tgt_price`; OP L3237-3248) and
  `insert_orders_atomic(trade_id, specs)` (OP L3252-3253).
  Check (P1 CHECK A): CONFIRMED — OP L3235-3253.
- P1-S055 FACT and INTERPRETATION (latent): on a persist failure (OP L3254) the method logs CRITICAL
  "order_placer.co_tgt_exit_persist_failed CO_TGT_FAILED_POSITION_UNPROTECTED: TGT placed at broker but DB persist
  failed; cancelling leg" (OP L3255-3266) and then calls `self._cancel_broker_orders(broker_ids_to_cancel)` with one
  argument (OP L3267), while the method's signature requires `broker_order_ids` and `reason`, with no default and no
  decorator (OP L4576-4580). FACT: the one-argument call, the two-parameter signature and the route's reachability.
  INTERPRETATION (Python semantics): the call as written cannot bind its required `reason` parameter, so if executed it
  raises TypeError before any cancel is attempted; the TypeError is raised inside the `except` block, which has no
  enclosing `try`, so the hard kill at OP L3268 is not reached and the exception leaves `_place_co_tgt_exit` into the
  handler and `EventBus.publish` (P1-S022). Latent: the route is not reached while every `order_protocol` is
  "LIMIT_TRIPLE" (P1-S012). KNOWN DEFECT test (A01 AUDIT section 1.6): (a), (b) and (d) hold; (c) fails (the case
  cannot arise under the documented set-up: a CO_PLUS_TGT fill needs `default_order_protocol="CO_PLUS_TGT"`, which
  main.py L3061-3087 does not pass); the KNOWN DEFECT (provisional) label is not supported (precedent A01 C7c). (lead:
  A10 P5-S011, P2-S079)
  (corrected at check: P1 CHECK A, P1-S055)
  Check (P1 CHECK A): CORRECTED — Label. The facts are right: one-argument call at OP L3267 inside the `except` of OP L3254-3269; `_cancel_broker_orders(self, broker_order_ids, reason)` with no default and no decorator (OP L4576-4580); hard kill at L3268; route reachable only with `order_protocol` "CO_PLUS_TGT". KNOWN DEFECT test (A01 AUDIT section 1.6): (a) holds (a persist-failure handler that cancels and hard-kills, OP L3254-3269); (b) holds (a call that cannot bind its required `reason` fails for certain whenever executed); (c) FAILS: the case cannot arise under the documented set-up, because CO_PLUS_TGT reaches a fill only through `default_order_protocol="CO_PLUS_TGT"`, which main.py (L3061-3087) does not pass and no documented option, flag or configuration key sets (P1-S012; the strategy files' `order_protocol` is read by no placement code), and the only callers of `_place_co_tgt_exit` are OP L1890, L2080, L2165; (d) holds (the log's "cancelling leg", OP L3259, the docstring's "Never raises", OP L4587, and no source supports the outcome). Supported label: FACT (the call, the signature, the reachability) and INTERPRETATION (the TypeError at binding, so no cancel, the hard kill at L3268 skipped and the exception leaving through the handler to `EventBus.publish`, is Python semantics); latent on the committed wiring (compare A01's C7c, downgraded when (c) failed).
  Resolution (Round 2 record, sections 3 and 10): UPHELD: condition (c) fails; supported label FACT (the call at OP L3267, the signature OP L4576-4580, the reachability) and INTERPRETATION (the TypeError and what follows), latent; precedent A01 C7c. The P2 checker's pointer at P2-S169 independently confirms the one-argument call. No KNOWN DEFECT (provisional) remains in P1.
  Draft wording:
  > - P1-S055 KNOWN DEFECT (provisional) (latent): on a persist failure (OP L3254) the method logs CRITICAL
  > "order_placer.co_tgt_exit_persist_failed CO_TGT_FAILED_POSITION_UNPROTECTED: TGT placed at broker but DB persist
  > failed; cancelling leg" (OP L3255-3266) and then calls `self._cancel_broker_orders(broker_ids_to_cancel)` with one
  > argument (OP L3267), while the method's signature requires `broker_order_ids` and `reason`, with no default and no
  > decorator (OP L4576-4580). FACT: the call as written cannot bind its required `reason` parameter, so if executed it
  > raises TypeError before any cancel is attempted; the TypeError is raised inside the `except` block, which has no
  > enclosing `try`, so the hard kill at OP L3268 is not reached and the exception leaves `_place_co_tgt_exit` into the
  > handler and `EventBus.publish` (P1-S022). Latent: the route is not reached while every `order_protocol` is
  > "LIMIT_TRIPLE" (P1-S012). (lead: A10 P5-S011, P2-S079)
- P1-S056 FACT (tracking and its failure): under `_fill_map_lock`, `_fill_map[legs.tgt_internal_id] =
  _FillEntry(trade_id, reservation_id, symbol, qty=qty_filled, leg "TGT", order_protocol "CO_PLUS_TGT", direction)`
  (OP L3277-3286), then `order_monitor.track(... expected_price=legs.tgt_price, leg="TGT")` (OP L3287-3296); on any
  exception: `log_exception`, CRITICAL "order_placer.co_tgt_exit_track_failed CO_TGT_FAILED_POSITION_UNPROTECTED: TGT
  persisted but track() failed; exit may not update DB on fill", hard kill and return (OP L3297-3306); no cancel and
  no fill-map cleanup.
  Check (P1 CHECK A): CONFIRMED — OP L3271-3306 (`_fill_map` L3277-3286, track L3287-3296, except L3297-3306).
- P1-S057 FACT (success): INFO "order_placer.co_tgt_exit_placed" with trade_id, symbol, qty_filled, tgt_broker_id,
  tgt_price and reason (OP L3308-3318); then `_verify_exits_placed(trade_id, symbol, protocol="CO_PLUS_TGT",
  intended_sl=None, intended_tgt=actual_tgt_price, qty_filled)` with no clamp prices (OP L3322-3326; section 4.2).
  No notifier call (P1-S045).
  Check (P1 CHECK A): CONFIRMED — OP L3308-3326.
- P1-S058 FACT (the hard-kill label at the CO calls): `_fire_hard_kill_for_unprotected_position` (FH-26, P2's) builds
  the reason "LIMIT_TRIPLE exits failed after ENTRY filled: ..." and `triggered_by="order_placer._place_limit_triple_exits"`
  for every caller (OP L3803-3809), including the four CO calls (OP L3219, L3229, L3268, L3305); its hard_kill call is
  wrapped and a failure is logged (OP L3802-3815), and with no kill switch it logs CRITICAL and returns
  (OP L3795-3801). main.py passes `kill_switch=kill_switch` (main.py L3069).
  Check (P1 CHECK A): CONFIRMED — OP L3780-3815 (reason/triggered_by L3803-3809; no kill switch L3795-3801; wrapped call L3802-3815); CO calls L3219, L3229, L3268, L3305; main.py L3069.

### 3.3 FEE.place_deferred_exits (FH-08; DELIVERY branch is P5's)

- P1-S059 FACT (signature and callers): keyword-only order_protocol, symbol, entry_side, qty, sl_price, tgt_price,
  intent, trade_id, `tag=""` and `entry_fill=0.0` (comment "actual entry fill -> LIMIT_TRIPLE placeability gate"),
  returning ExitLegsResult (FEE L121-134; the class is LIM's, imported at FEE L34). Callers: OP L2897 and L3191 (the
  first placement) and OP L3575 (P2's exit retry). The docstring states "Raises: ValueError if order_protocol is not
  LIMIT_TRIPLE or CO_PLUS_TGT. BrokerError on broker-side failure (SL or TGT)." (FEE L142-144). (lead: A10 P5-S007)
  Check (P1 CHECK A): CONFIRMED — FEE L121-134, L34, L142-144; callers OP L2897, L3191, L3575.
- P1-S060 FACT (the DELIVERY branch: when it is taken and what it hands on; P5 studies it): the first test is
  `intent == "DELIVERY" and self._cnc_gtt is not None` (FEE L151), made before and independently of `order_protocol`.
  main.py constructs the engine with `cnc_gtt_placer=cnc_gtt_placer` unconditionally (main.py L3027-3046; the placer's
  own `delivery_enabled` argument, main.py L3031, is P5's). When taken, the branch derives `exit_side` locally
  (FEE L152), calls `self._cnc_gtt.place_for_fill(symbol, exit_side, qty, sl_price, tgt_price, trade_id, tag)`
  (FEE L153-156; `entry_fill` is not passed), logs INFO `full_entry_engine.cnc_gtt_exit` (FEE L157-164) and hands back
  an ExitLegsResult with `sl_broker_order_id`, `sl_internal_id`, `tgt_broker_order_id` and `tgt_internal_id` all
  "gtt:<gtt_id>", `sl_order_type` "GTT", `sl_trigger_price=res.sl_trigger`, `sl_price=res.sl_limit`,
  `tgt_price=res.tgt_trigger`, `tgt_placed=True`, `is_gtt=True` and `gtt_id` (FEE L165-177), which OP routes to
  `_finalize_cnc_gtt` (P1-S038). The branch spans FEE L146-177 (comment L146-150, code L151-177); the plan's range
  "L150 to L175" stops two lines before the return statement closes at L177. FEE has no `try` (FEE L121-211), so an
  exception from `place_for_fill` reaches OP's `except` at OP L2909 (LIMIT_TRIPLE caller) or L3202 (CO caller); what
  `place_for_fill` raises is P5's.
  Check (P1 CHECK A): CONFIRMED — FEE L146-177 (comment L146-150, code L151-177), L151-164, L165-177; main.py L3027-3046, L3031; FEE has no `try`.
- P1-S061 FACT (protocol routing): otherwise `order_protocol == "LIMIT_TRIPLE"` selects `self._limit`, "CO_PLUS_TGT"
  selects `self._co`, and any other value raises `ValueError("place_deferred_exits only supports LIMIT_TRIPLE or
  CO_PLUS_TGT, got ...")` (FEE L179-187); both first-placement callers pass literals (OP L2898, L3192). FEE logs INFO
  `full_entry_engine.place_deferred_exits` with trade_id, symbol, entry_side, qty, sl_price, tgt_price, intent and
  protocol (FEE L189-196); the CO route calls `place_exits(symbol, entry_side, qty, tgt_price, intent, trade_id, tag)`
  without sl_price or entry_fill (FEE L199-204); the LIMIT_TRIPLE route calls `place_exits(symbol, entry_side, qty,
  sl_price, tgt_price, intent, trade_id, tag, entry_fill)` (FEE L205-211). The protocol's result is returned
  unchanged.
  Check (P1 CHECK A): CONFIRMED — FEE L179-187, L189-196, L199-204, L205-211; OP L2898, L3192.
- P1-S062 FACT (no logic or state in FEE): `place_deferred_exits` has no try/except, no validation of qty, prices,
  sides or intent, no lock, no database access and no alert (FEE L121-211). Its protocol objects are those built in
  main.py (`CoPlusTgtProtocol(adapter, logger)`, main.py L3014-3017; `LimitTripleProtocol(adapter, logger,
  sl_limit_offset_pct=app_config.system.capital.sl_limit_offset_pct)`, main.py L3018-3022) and injected at FEE L56-70.
  The comment at FEE L146-150 calls the DELIVERY test "the SINGLE centralized gate — all order_placer call sites
  (full / partial / retry) flow through here".
  Check (P1 CHECK A): CONFIRMED — FEE L121-211; main.py L3014-3022; FEE L56-70; comment L146-150.

### 3.4 CO.place_exits with CO._exit_side (FH-09)

- P1-S063 FACT (inputs): keyword-only symbol, entry_side, qty, tgt_price, intent, trade_id and `tag=""` (CO L169-179);
  no sl_price and no entry_fill. The return annotation is the string "ExitLegsResult"; the class is imported inside
  the method from orders.full_entry_engine (CO L193), which takes it from LIM (FEE L34).
  Check (P1 CHECK A): CONFIRMED — CO L169-179, L193; FEE L34.
- P1-S064 FACT (tag and side): `order_tag = truncate_tag_for_broker(tag or trade_id)` (CO L196), which returns
  `tag[:16]` (core/ids.py L104-124), that is "trd_" and the first 12 hex characters of the trade id (the id format:
  core/ids.py L39, L55-57). `exit_side = _exit_side(entry_side)` (CO L197), which returns "SELL" for "BUY" and "BUY"
  for any other value, including an empty or lower-case value (CO L61-62).
  Check (P1 CHECK A): CONFIRMED — CO L196-197, L61-62; core/ids.py L39, L55-57, L104-124.
- P1-S065 FACT (the adapter call; A04's contract): inside `try` (CO L199-208): `self._adapter.place_order(symbol,
  side=exit_side, qty, price=tgt_price, order_type="LIMIT", intent, tag=order_tag)`; no trigger_price, no variety
  (adapter default "regular", broker/zerodha_adapter.py L494-505) and no market_protection. CO makes no circuit-band
  fetch, clamp, placeability or side check and no tick rounding before the call (CO L193-208). The adapter's
  documented contract: returns a PlacedOrder with internal_order_id and broker_order_id; raises ValueError for invalid
  inputs and BrokerError subclasses for broker failures (zerodha_adapter.py L494-545; validation L2090-2115). Whether
  and how the adapter snaps the price to the tick is A04's.
  Check (P1 CHECK A): CONFIRMED — CO L193-208; adapter L494-505 (variety default L504), L494-545, L2090-2115.
- P1-S066 FACT (failures): BrokerError -> `log_exception`, CRITICAL "co_plus_tgt.tgt_failed_phase2
  CO_TGT_PLACEMENT_FAILED" (trade_id, symbol, tgt_price, error) and re-raise (CO L209-220; comment "Propagate to
  OrderPlacer for hard_kill (position unprotected)"). A non-BrokerError such as the adapter's ValueError propagates
  without that log (no other `except`). An empty broker_order_id logs CRITICAL "co_plus_tgt.tgt_empty_broker_id_phase2
  CO_TGT_PLACEMENT_FAILED" and raises `OrderRejectedError("TGT leg returned empty broker_order_id", leg="TGT")`
  (CO L222-235). All three reach OP's `except` at OP L3202 (P1-S051).
  Check (P1 CHECK A): CONFIRMED — CO L209-235; OP L3202.
- P1-S067 FACT (success): INFO "co_plus_tgt.tgt_placed phase2_complete" (CO L237-244); returns
  `ExitLegsResult(sl_broker_order_id="", sl_internal_id="", sl_order_type="", sl_trigger_price=0.0, sl_price=0.0,
  tgt_broker_order_id, tgt_internal_id, tgt_price=tgt_price)` (CO L246-255), so `tgt_placed` takes its default True,
  the clamp flags False and `is_gtt` False (LIM L96, L102-103, L108). The docstring's "tgt_order_type="LIMIT""
  (CO L187) names a field that ExitLegsResult does not have (LIM L88-109) (an intent source only).
  Check (P1 CHECK A): CONFIRMED — CO L237-255, L187; LIM L88-109 (defaults L96, L102-103, L108).
- P1-S068 FACT (state): `CO.place_exits` has no lock, no database access, no alert and no retry (CO L169-255). It does
  not read or modify the cover order's bracket stop, which `CO.execute` placed (CO L123-133; FH-38, cited); the
  bracket's later modification is P3's (SmartTgtManager).
  Check (P1 CHECK A): CONFIRMED — CO L169-255; CO L123-133.

### 3.5 LIM.place_exits with _partial_sl_only and LIM._exit_side (FH-10)

- P1-S069 FACT (inputs): keyword-only symbol, entry_side, qty (comment "the filled qty"), sl_price, tgt_price, intent,
  trade_id, `tag=""` and `entry_fill=0.0` (comment "0.0 -> fail open, no polarity check") (LIM L270-283). At the first
  placement: `entry_side=fill_entry.side`, `qty=qty_filled`, `sl_price=fill_entry.sl_price`,
  `tgt_price=actual_tgt_price`, `entry_fill=avg_fill_price` (OP L2897-2908 through FEE L206-211).
  Check (P1 CHECK A): CONFIRMED — LIM L270-283; OP L2897-2908 via FEE L206-211.
- P1-S070 FACT (tag and side): `order_tag = truncate_tag_for_broker(tag or trade_id)` (LIM L301; P1-S064);
  `exit_side = _exit_side(entry_side)` (LIM L302), which returns "SELL" for "BUY" and "BUY" for any other value
  (LIM L135-137).
  Check (P1 CHECK A): CONFIRMED — LIM L301-302, L135-137.
- P1-S071 FACT (the band): `upper_c, lower_c = self._circuit_limits(symbol)` (LIM L319; section 3.6), with the clamp
  flags set False (LIM L320-322). The clamp block runs only when `upper_c or lower_c` is truthy (LIM L323); otherwise
  the stop and the target pass unchanged and no placeability check is made.
  Check (P1 CHECK A): CONFIRMED — LIM L319-323.
- P1-S072 FACT (the stop clamp; FH-36, cited only, LIM L324): `clamp_exit_into_band(sl_price, leg="SL",
  direction=entry_side, entry_fill=entry_fill, upper_circuit=upper_c, lower_circuit=lower_c)` (LIM L324-327). If not
  placeable: CRITICAL "limit_triple.sl_unplaceable_wrong_side" (trade_id, symbol, sl_price, entry_fill, the two
  circuit values, reason, detail) and `raise SLUnplaceableError("SL clamp lands on the wrong side of the entry fill",
  ...)` (LIM L328-345), before any order is placed. Otherwise `sl_price = sl_res.price` and `sl_was_clamped` (LIM
  L350-351). (lead: A10 STUDY 5.9)
  Check (P1 CHECK A): CONFIRMED — LIM L324-345, L350-351.
- P1-S073 FACT (the target clamp; LIM L346): `clamp_exit_into_band(tgt_price, leg="TGT", ...)` (LIM L346-349);
  `tgt_unplaceable = not tgt_res.placeable` (LIM L352); when placeable, `tgt_price = tgt_res.price` and
  `tgt_was_clamped` (LIM L353-355); an unplaceable target keeps the unclamped value, used afterwards only in a log. A
  WARNING "limit_triple.exit_price_clamped_to_band" is logged when either leg was clamped or the target is unplaceable
  (LIM L356-367). (lead: A10 STUDY 5.9)
  Check (P1 CHECK A): CONFIRMED — LIM L346-367 (L352, L353-355, L356-367).
- P1-S074 FACT (the clamp facts relied on, proved from the cited lines; A09's helper, not re-audited): the clamp
  returns `placeable=False` for a non-positive price (orders/price_math.py L335-339); clamps into
  `[lower*(1+margin), upper*(1-margin)]`, with the defaults margin 0.02 and tick 0.05
  (price_math.py L341-353, L256, L27): the band edges are tick-snapped (L343-345, L349-351), but a price already inside
  the band is returned unchanged, not snapped (L341-353; `was_clamped` only when the move exceeds half a tick, L354);
  makes the side check only when `entry_fill > 0` ("fail open"; the test `if entry_fill and entry_fill > 0:` at L358,
  comments L356-357); and
  raises ValueError only for a leg other than "TGT" or "SL" (L331-332). LIM passes no tick and no margin (LIM L324-327,
  L346-349), so the defaults apply.
  (corrected at check: P1 CHECK A, P1-S074)
  Check (P1 CHECK A): CORRECTED — FACT, one line and one precision. The side check is the test `if entry_fill and entry_fill > 0:` at pm L358 (comments L356-357; L355 is blank). The band edges are tick-snapped (pm L343-345, L349-351) but a price already inside the band is returned unchanged, not snapped (pm L341-353; `was_clamped` only when the move exceeds half a tick, L354). The other facts (L335-339, L256, L27, L331-332; LIM passes no tick or margin) are right.
  Draft wording:
  > - P1-S074 FACT (the clamp facts relied on, proved from the cited lines; A09's helper, not re-audited): the clamp
  > returns `placeable=False` for a non-positive price (orders/price_math.py L335-339); clamps into
  > `[lower*(1+margin), upper*(1-margin)]`, tick-snapped, with the defaults margin 0.02 and tick 0.05
  > (price_math.py L341-353, L256, L27); makes the side check only when `entry_fill > 0` ("fail open", L355-357); and
  > raises ValueError only for a leg other than "TGT" or "SL" (L331-332). LIM passes no tick and no margin (LIM L324-327,
  > L346-349), so the defaults apply.
- P1-S075 FACT (the stop-limit price; A09's helper, cited): `sl_order_type = "SL"` (LIM L374); `sl_limit_price =
  calc_sl_limit_price(exit_side=exit_side, trigger_price=sl_price, offset_pct=self._sl_limit_offset_pct)`
  (LIM L375-379), outside any `try`. No `tick_size` is passed, so the helper's default 0.05 applies
  (price_math.py L162-166, L27); the helper raises ValueError for `trigger_price <= 0` or an exit side other than BUY or
  SELL (price_math.py L199-216). LIM does not test the returned limit before using it (LIM L375-391).
  `self._sl_limit_offset_pct` comes from the constructor (default `DEFAULT_SL_LIMIT_OFFSET_PCT` 0.005, LIM L157,
  price_math.py L159; set from `app_config.system.capital.sl_limit_offset_pct`, main.py L3018-3022).
  Check (P1 CHECK A): CONFIRMED — LIM L374-391, L157; pm L162-166, L27, L159, L199-216 (raises L201-206, L214-217); main.py L3018-3022.
- P1-S076 FACT (the stop order; A04's contract): inside `try` (LIM L381-391): `self._adapter.place_order(symbol,
  side=exit_side, qty, price=sl_limit_price, order_type="SL", intent, tag=order_tag, trigger_price=sl_price)`; no
  variety (default "regular") and no market_protection. `except BrokerError` logs CRITICAL
  "limit_triple.sl_failed_position_unprotected" (trade_id, symbol, qty, sl_price, sl_order_type, intent, detail "ENTRY
  already filled; SL placement failed; TGT not attempted; caller must hard_kill and cancel any live position"), calls
  `log_exception` and re-raises (LIM L392-408). A non-BrokerError (the adapter's ValueError, zerodha_adapter.py
  L2090-2115) propagates without that log. An empty SL broker_order_id raises `OrderRejectedError("adapter returned
  empty broker_order_id for SL order", leg="SL")` with no log in LIM (LIM L410-414). Success logs INFO
  "limit_triple.sl_placed" (LIM L416-426).
  Check (P1 CHECK A): CONFIRMED — LIM L381-426 (except L392-408, empty id L410-414, INFO L416-426).
- P1-S077 FACT (`_partial_sl_only`, nested at LIM L433-446): a closure that returns ExitLegsResult with the SL's broker
  and internal ids, `sl_order_type`, `sl_trigger_price=sl_price` (the trigger after any clamp),
  `sl_price=sl_limit_price`, target ids and price None, `tgt_placed=False`, `sl_clamped=sl_was_clamped` and
  `tgt_clamped=False`. It is returned on three routes: target unplaceable (LIM L452-463; WARNING
  "limit_triple.tgt_unplaceable_sl_standing"), target BrokerError (LIM L475-490; CRITICAL
  "limit_triple.tgt_failed_sl_standing" and `log_exception`) and empty target id (LIM L492-502; CRITICAL
  "limit_triple.tgt_failed_sl_standing"). On none of them does LIM retry, write or alert.
  Check (P1 CHECK A): CONFIRMED — LIM L433-446, L452-463, L475-490, L492-502.
- P1-S078 FACT (the target order): inside `try` (LIM L465-474): `place_order(symbol, side=exit_side, qty,
  price=tgt_price, order_type="LIMIT", intent, tag=order_tag)`; no trigger, variety or market_protection. Only
  BrokerError is caught (LIM L475); a non-BrokerError (for example ValueError for a price <= 0, zerodha_adapter.py
  L2106-2109) leaves `place_exits` after the SL was accepted (P1-S037). Success logs INFO "limit_triple.tgt_placed"
  (LIM L504-512) and returns the full ExitLegsResult (LIM L514-525: both legs' ids, `sl_order_type`,
  `sl_trigger_price=sl_price`, `sl_price=sl_limit_price`, `tgt_price`, `sl_clamped`, `tgt_clamped`; `tgt_placed`
  default True).
  Check (P1 CHECK A): CONFIRMED — LIM L465-525.
- P1-S079 FACT (absent): `LIM.place_exits` makes no check of its own on qty (the adapter's is A04's), no check that the
  stop and the target lie on the correct side of the fill when there is no band data (P1-S071) or when
  `entry_fill <= 0` (P1-S074), no check of the stop against the current market price, no check for exit orders that
  already exist for the trade, and takes no lock, writes nothing and sends no alert (LIM L270-525). The two adapter
  calls are sequential, with no wait for a broker status beyond `place_order`'s return (LIM L382-391, L466-474); the A11
  side treats a non-empty broker_order_id as placed (LIM L410, L492). What a returned id means at the broker (accepted
  versus later rejected) is A04's contract.
  Check (P1 CHECK A): CONFIRMED — LIM L270-525, L382-391, L466-474, L410, L492.
- P1-S080 FACT (intent texts beside the code): the method docstring's "Raises: BrokerError on any leg failure ...
  position has only SL if TGT failed" (LIM L295-298) and the module's OPL3 "If TGT fails after SL: SL still stands;
  raise" (LIM L33-35) describe a raise on a target failure; the code returns the SL-only result instead
  (LIM L475-502), as ExitLegsResult's docstring (FIX-190 Bug C, LIM L80-86) states. OP's docstring for
  `_place_limit_triple_exits` likewise says a protocol raise means "position is live with NO SL" and "If the protocol
  raises, either nothing or only SL is placed" (OP L2850-2861). (Intent sources only; compared at the AUDIT.)
  Check (P1 CHECK A): CONFIRMED — LIM L295-298, L32-35, L475-502, L80-86; OP L2850-2861. Intent sources correctly marked.
- P1-S081 FACT and INTERPRETATION (AL-08: `entry_fill` 0.0): a 0.0 fill price reaches LIM on routes (b) and (c)
  (P1-S010) and as `entry_fill` (OP L2907). FACT: in `place_exits` `entry_fill` is used only as the clamp's side
  reference and in logs (LIM L325, L333, L344, L347, L458); with 0.0 the side check is skipped (price_math.py
  L358, comments L356-357), so neither the stop nor the target can be found wrong-side. The stop trigger stays `fill_entry.sl_price`
  (clamped into the band when band data exists) and its limit is computed from it (LIM L375-379): the fill price does
  not enter the stop. The target was computed in OP from `entry_price` 0.0 (OP L2872-2879), for which `calc_tgt_price`
  returns `|0 - sl| * rr` for LONG and `-(|0 - sl| * rr)` for SHORT (price_math.py L113-116). INTERPRETATION: for a
  LONG trade the target is the stop price times the ratio; when band data exists it is clamped down only when it
  exceeds the snapped upper edge (price_math.py L342-347), and a target below the snapped lower edge is raised
  (L348-353), so the clamp-down holds only when the target `|sl| x rr` exceeds `upper x (1 - 0.02)` (typical with the
  committed `tgt_risk_reward` 1.5 and a stop inside the band, but conditional); without band data it is sent as it is;
  for a SHORT trade the target is negative, which the clamp marks
  unplaceable when band data exists (SL-only result, section 4.1), and which otherwise reaches the adapter as a LIMIT
  price <= 0 and raises ValueError after the SL was accepted (P1-S037). The after-check compares the placed orders
  with these same values (section 4.2). UNKNOWN / NOT ESTABLISHED: whether a 0.0 fill price reached this code at
  runtime. (lead: A10 AL-08; A10 STUDY 5.9)
  (corrected at check: P1 CHECK A, P1-S081)
  Check (P1 CHECK A): CORRECTED — FACT/INTERPRETATION, lines and one condition. The skipped side check is pm L358 (comments L356-357), not L355-357. The LONG target is clamped down only when it exceeds the snapped upper edge (pm L342-347), and a target below the snapped lower edge is raised (pm L348-353); so "clamped down to the upper band limit when band data exists" holds only when the target `|sl| x rr` exceeds `upper x (1 - 0.02)` (typical with the committed `tgt_risk_reward` 1.5 and a stop inside the band, but conditional). The rest (LIM L325, L333, L344, L347, L458; LIM L375-379; OP L2872-2879, L2907; pm L113-116; the SHORT outcomes) is right.
  Draft wording:
  > - P1-S081 FACT and INTERPRETATION (AL-08: `entry_fill` 0.0): a 0.0 fill price reaches LIM on routes (b) and (c)
  > (P1-S010) and as `entry_fill` (OP L2907). FACT: in `place_exits` `entry_fill` is used only as the clamp's side
  > reference and in logs (LIM L325, L333, L344, L347, L458); with 0.0 the side check is skipped (price_math.py
  > L355-357), so neither the stop nor the target can be found wrong-side. The stop trigger stays `fill_entry.sl_price`
  > (clamped into the band when band data exists) and its limit is computed from it (LIM L375-379): the fill price does
  > not enter the stop. The target was computed in OP from `entry_price` 0.0 (OP L2872-2879), for which `calc_tgt_price`
  > returns `|0 - sl| * rr` for LONG and `-(|0 - sl| * rr)` for SHORT (price_math.py L113-116). INTERPRETATION: for a
  > LONG trade the target is the stop price times the ratio, clamped down to the upper band limit when band data exists
  > (price_math.py L341-346), else sent as it is; for a SHORT trade the target is negative, which the clamp marks
  > unplaceable when band data exists (SL-only result, section 4.1), and which otherwise reaches the adapter as a LIMIT
  > price <= 0 and raises ValueError after the SL was accepted (P1-S037). The after-check compares the placed orders
  > with these same values (section 4.2). UNKNOWN / NOT ESTABLISHED: whether a 0.0 fill price reached this code at
  > runtime. (lead: A10 AL-08; A10 STUDY 5.9)

### 3.6 LIM.ExitLegsResult (FH-11, P1 side) and LIM._circuit_limits at its caller (FH-12, P1 side)

- P1-S082 FACT (ExitLegsResult, the P1 side): a frozen dataclass (LIM L73) with required `sl_broker_order_id`,
  `sl_internal_id`, `sl_order_type`, `sl_trigger_price` and `sl_price` (LIM L88-92) and optional `tgt_broker_order_id`,
  `tgt_internal_id` and `tgt_price` (None), `tgt_placed` (True), `sl_clamped` and `tgt_clamped` (False), `is_gtt`
  (False) and `gtt_id` (None) (LIM L93-109). Producers at the first placement: the full LIM result (LIM L514-525),
  `_partial_sl_only` (LIM L433-446), CO (CO L246-255) and FEE's DELIVERY branch (FEE L165-177). Readers in P1's code:
  `_place_limit_triple_exits` reads `is_gtt` through `getattr` (OP L2951), `tgt_placed` (OP L2961), the broker and
  internal ids, `sl_order_type`, `sl_price`, `sl_trigger_price` and `tgt_price` (OP L2996-3089) and the clamp flags
  (OP L3124-3125); `_place_co_tgt_exit` reads only the target ids and price (OP L3239-3296); `_persist_sl_only_protected`:
  section 4.1. Because of the defaults, a CO result reports `tgt_placed=True` and `is_gtt=False` (P1-S067). The
  docstring's "On full success both legs are present" (LIM L78) is not enforced by the class (no validation in
  LIM L73-109).
  Check (P1 CHECK A): CONFIRMED — LIM L73-109, L514-525, L433-446; CO L246-255; FEE L165-177; OP L2951, L2961, L2996-3089, L3124-3125, L3239-3296; LIM L78.
- P1-S083 FACT (`_circuit_limits` at LIM L319): `_circuit_limits(symbol)` (LIM L252-268) calls
  `self._adapter.get_quote([symbol])` (LIM L256), takes `quotes.get(symbol)` when the dict is truthy (LIM L257), and
  returns `(getattr(q, "upper_circuit", None), getattr(q, "lower_circuit", None))` when a quote exists (LIM L258-262);
  any exception is logged at DEBUG "limit_triple.circuit_limits_fetch_failed" and swallowed (LIM L263-267); otherwise
  it returns `(None, None)` (LIM L268). The adapter's Quote declares both fields Optional with default None, and the
  live parser sets each from the quote's circuit-limit field when present and truthy, else None
  (broker/zerodha_adapter.py L209-222, L1796-1797; A04's). INTERPRETATION: when the quote call fails, returns no entry
  or carries no circuit fields, `place_exits` places the stop and the target unclamped and unchecked (P1-S071), and the
  failure leaves only a DEBUG log. The quote call is one broker read per first placement, made on the handler's thread
  (P1-S023); its rate limiting is A04's.
  Check (P1 CHECK A): CONFIRMED — LIM L252-268; adapter L209-222, L1796-1797; INTERPRETATION labelled.

## 4. Proof of protection: persistence and verification (B8)

### 4.1 OP._persist_sl_only_protected (FH-13)

- P1-S084 FACT (caller and inputs): one caller in the clone, `_place_limit_triple_exits` when `not legs.tgt_placed`
  (OP L2961-2965; P1-S039), with keyword-only trade_id, fill_entry, qty_filled, legs and reason (OP L2554-2557). It is
  reached by LIM's three SL-only results (P1-S077); `_place_co_tgt_exit` makes no such call (P1-S052). The call at
  OP L2962 is not inside a `try` (OP L2947-2975), so an exception leaving the helper leaves `_place_limit_triple_exits`
  and reaches the handler and the publisher (P1-S022). (lead: A10 P5-S009)
  Check (P1 CHECK A): CONFIRMED — Only caller OP L2962 (git grep); OP L2554-2557, L2947-2975.
- P1-S085 FACT (log, no alert): the helper first logs CRITICAL "order_placer.limit_triple_tgt_unplaced_sl_protected"
  with trade_id, symbol, qty_filled, sl_broker_id, reason and the detail "TGT not placed (e.g. circuit band); position
  protected by the live SL; exits via SL or EOD; NOT escalating" (OP L2567-2577). It makes no notifier call
  (OP L2554-2658), and the caller's comment says "No fresh alert" (OP L2966-2968). The logging module states that it
  "Does not send alerts" (core/logger.py L33); the root logger's handlers are a queue to the file handlers and stdout
  (core/logger.py L431-452); the only other `addHandler` in non-test Python is the alert watcher's own log file
  (scripts/alert_watcher.py L479), and the watcher delivers sentinel files written through alerts/critical.py, not log
  lines (scripts/alert_watcher.py L5-9; alerts/critical.py L10, "Pure sentinel writer"). No non-test code outside OP
  names these log tags (git grep, D-07 exclusions; documents and tests excluded). INTERPRETATION: within the code the
  SL-only state yields log lines and the trade-row verdict (P1-S091), not an alert. UNKNOWN / NOT ESTABLISHED: whether
  any process outside the code watched these log lines at runtime.
  Check (P1 CHECK A): CONFIRMED — OP L2567-2577, L2966-2968; core/logger.py L33, L431-452; scripts/alert_watcher.py L479, L5-9; alerts/critical.py L10; no other non-test reader of the tags.
- P1-S086 FACT (no product resolver): if `self._product_resolver is None` the helper calls
  `_fire_hard_kill_for_unprotected_position(trade_id, RuntimeError("product_resolver missing; cannot persist SL"))` and
  returns (OP L2578-2583): no cancel, no orders row, no retry flag and no tracking, so the accepted SL stays at the
  broker unrecorded. main.py passes a resolver (main.py L3070). The docstring's "Does NOT emergency-exit or HARD_KILL"
  (OP L2561-2562) speaks of the missing target, not of this branch (intent source only).
  Check (P1 CHECK A): CONFIRMED — OP L2578-2583, L2561-2562; main.py L3070.
- P1-S087 FACT (the SL row): `product = self._product_resolver.resolve(fill_entry.intent)` (OP L2584) and
  `exit_side = "SELL" if fill_entry.side == "BUY" else "BUY"` (OP L2585) run outside any `try`; one `OrderInsertSpec`
  (`broker_order_id=legs.sl_broker_order_id`, leg "SL", `transaction_type=exit_side`, `order_type=legs.sl_order_type`,
  product, variety "regular", `qty_requested=qty_filled`, `price=legs.sl_price` (the stop-limit price),
  `trigger_price=legs.sl_trigger_price`) (OP L2586-2598) is inserted by `insert_orders_atomic(trade_id, specs)` inside
  `try` (OP L2599-2600): the same INSERT as P1-S041 (status 'PENDING', `qty_filled` 0, `avg_fill_price` NULL, a price
  or trigger not > 0 stored as NULL; OM L360-391). `orders.order_id` is the table's primary key and receives the
  broker order id (core/schema.sql L316; OM L382).
  Check (P1 CHECK A): CONFIRMED — OP L2584-2600; OM L360-391; core/schema.sql L316; OM L382.
- P1-S088 FACT (persist failure): any exception from the insert -> `log_exception`; CRITICAL
  "order_placer.sl_only_persist_failed LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" with trade_id and error
  (OP L2601-2607); `_cancel_broker_orders([legs.sl_broker_order_id], reason="sl_only_persist_failed")` (OP L2608-2610;
  section 5); `_fire_hard_kill_for_unprotected_position(trade_id, exc)` (OP L2611); return (OP L2612). No emergency
  exit runs on this route (contrast OP L2940-2943), and no retry flag or tracking is written. INTERPRETATION: after a
  successful cancel the filled position has no protective order until another component acts (the hard kill's
  consequence is A13's), as on the full-result persist failure (P1-S042).
  Check (P1 CHECK A): CONFIRMED — OP L2601-2612.
- P1-S089 FACT (the TGT-retry flag): after a successful insert, inside `try`, `self._om._store.mark_needs_tgt_retry(
  trade_id)` (OP L2619-2620) reaches through OrderManager's private `_store` attribute to the StateStore method, which
  runs `UPDATE trades SET needs_tgt_retry = 1, tgt_retry_count = 0, tgt_last_retry_at = ?, updated_at = ? WHERE
  trade_id = ?` with no status predicate and returns `cur.rowcount > 0` (core/state_store.py L1639-1656); OP does not
  read that value and logs INFO "order_placer.tgt_retry_flagged" (OP L2621-2624). Any exception is logged WARNING
  "order_placer.tgt_retry_flag_failed" and the helper continues (OP L2625-2629; comment "Best-effort", OP L2614-2618).
  The column is `needs_tgt_retry INTEGER NOT NULL DEFAULT 0` (core/schema.sql L198). Its scheduling query selects only
  rows with `needs_tgt_retry = 1 AND status IN ('OPEN', 'PARTIAL')` (core/state_store.py L1687-1699; the TGT retry is
  P2's). INTERPRETATION: a zero-row update is still logged as flagged; and when `record_entry_fill` failed before the
  protective call (P1-S015), the flagged row keeps a status outside ('OPEN', 'PARTIAL') and that query does not select
  it. Another writer of the flag is the reconciler (orders/order_reconciler.py L4461; A12's).
  Check (P1 CHECK A): CONFIRMED — OP L2614-2629; core/state_store.py L1639-1656, L1687-1699; core/schema.sql L198; orders/order_reconciler.py L4461.
- P1-S090 FACT (tracking): `now = now_ist()` (OP L2631); inside `try`, under `_fill_map_lock`,
  `_fill_map[legs.sl_internal_id] = _FillEntry(trade_id, reservation_id=fill_entry.reservation_id, symbol,
  qty=qty_filled, leg=_LEG_SL, order_protocol="LIMIT_TRIPLE", direction)` (OP L2632-2642), then
  `order_monitor.track(internal_order_id=legs.sl_internal_id, broker_order_id=legs.sl_broker_order_id, symbol,
  side=exit_side, qty=qty_filled, expected_price=legs.sl_trigger_price, placed_at=now, leg="SL")` (OP L2643-2652). On
  any exception: `log_exception` and CRITICAL "order_placer.sl_only_track_failed" (trade_id, error) only
  (OP L2653-2658): no hard kill, no cancel and no fill-map cleanup, unlike the full-result route (P1-S044, OP L3101).
  The helper returns None on every route; nothing is created for the missing target (no TGT row, fill-map row or
  tracking).
  Check (P1 CHECK A): CONFIRMED — OP L2631-2658.
- P1-S091 FACT and INTERPRETATION (the verdict written by the caller): after the helper returns, the caller writes
  `record_exits_verification(trade_id, 0, "TGT unplaced (SL standing; TGT retry queued)")` inside `try ... except
  Exception: pass` (OP L2969-2974) whatever the helper did, since the helper returns None and the caller does not
  distinguish its routes. No after-check runs on this route (OP L2961-2975). INTERPRETATION: on the resolver-None route
  (P1-S086) and the persist-failure route (P1-S088) the text "SL standing" is written after the SL was left unrecorded
  or a cancel of it was attempted, and after a flag failure (P1-S089) "TGT retry queued" is written although no flag
  was set; on those routes the column disagrees with the helper's own outcome.
  Check (P1 CHECK A): CONFIRMED — OP L2961-2975; INTERPRETATION labelled.

### 4.2 OP._verify_exits_placed at its first-placement callers (FH-14, P1 side)

- P1-S092 FACT (callers and inputs): keyword-only trade_id, symbol, protocol, intended_sl (Optional), intended_tgt,
  qty_filled, and `sl_clamp_price` / `tgt_clamp_price` defaulting to None (OP L4213-4224). First-placement calls:
  OP L3120-3126 (LIMIT_TRIPLE full result: `intended_sl=fill_entry.sl_price`, `intended_tgt=actual_tgt_price`,
  `sl_clamp_price=legs.sl_trigger_price if legs.sl_clamped else None`, `tgt_clamp_price=legs.tgt_price if
  legs.tgt_clamped else None`) and OP L3322-3326 (CO_PLUS_TGT: `intended_sl=None`, no clamp prices); the third caller,
  OP L3763, is P2's. The method runs only after the persist and the tracking succeeded (OP L3104-3126, L3308-3326): not
  on the GTT, SL-only or failure routes (OP L2909-2953, L2961-2975, L2979-3043, L3090-3102, L3202-3233, L3254-3269,
  L3297-3306). The docstring states "ALERT-ONLY — never cancels or re-places" and "Ground truth = the persisted exit
  order rows (which mirror what was sent to the broker)" (OP L4225-4234; intent source). (lead: A10 P5-S009)
  Check (P1 CHECK A): CONFIRMED — OP L4213-4224, L3120-3126, L3322-3326, L3763, L4225-4234.
- P1-S093 FACT (what it reads): `self._om.get_orders_for_trade(trade_id)` (OP L4248-4249), that is `SELECT * FROM
  orders WHERE trade_id = ? ORDER BY placed_at` (OM L763-769). On any read exception it logs ERROR
  "order_placer.exits_verify_read_failed" and returns (OP L4250-4255), with no verdict written and no alert. It makes no
  broker, adapter or order-monitor call (OP L4213-4385).
  Check (P1 CHECK A): CONFIRMED — OP L4248-4255; OM L763-769.
- P1-S094 FACT (`_live`): a row is live for a leg when `o.get("leg") == leg` and `o.get("status") not in
  _TERMINAL_ORDER_STATUSES` (OP L4257-4262), the set {COMPLETE, CANCELLED, FAILED, EXPIRED, REJECTED} (OP L435-437).
  The rows just inserted carry 'PENDING' (OM L377) and count as live; so does any other non-terminal row of the same
  trade and leg, including 'UNKNOWN_IN_FLIGHT' and 'TRIGGER_PENDING', which the orders table admits
  (core/schema.sql L343-346).
  Check (P1 CHECK A): CONFIRMED — OP L4257-4262, L435-437; OM L377; core/schema.sql L343-346.
- P1-S095 FACT (the SL check; LIMIT_TRIPLE only): when `protocol == "LIMIT_TRIPLE" and intended_sl is not None`
  (OP L4272): no live SL row -> problem "SL MISSING (no live SL order)" and `sl_ok = False` (OP L4273-4276); more than
  one -> "DUPLICATE_SL (<n> live SL orders)", `sl_ok = False` (OP L4278-4284); the first row in placed_at order supplies
  `placed_sl = float(trigger_price or price or 0.0)` (OP L4285-4286); a price mismatch is a note when the clamp explains
  it, otherwise the problem "SL trigger <placed> != intended <intended>" with `sl_ok = False` (OP L4287-4295);
  `int(qty_requested or 0) != int(qty_filled)` -> "SL qty ... != filled ...", `sl_ok = False` (OP L4296-4298). For
  CO_PLUS_TGT no SL check is made (`intended_sl=None`, OP L3324; comment OP L4270-4271: the stop is in the broker's CO
  bracket).
  Check (P1 CHECK A): CONFIRMED — OP L4270-4298 (L4286 `float(o.get("trigger_price") or o.get("price") or 0.0)`).
- P1-S096 FACT (the TGT check; both protocols): no live TGT row -> "TGT MISSING (no live TGT order)" (OP L4302-4305);
  more than one -> "DUPLICATE_TGT (<n> live TGT orders)" (OP L4307-4310); `placed_tgt = float(price or 0.0)` of the
  first row (OP L4311-4312); a mismatch -> a note or the problem "TGT <placed> != intended <intended>"
  (OP L4313-4321); a quantity mismatch -> a problem (OP L4322-4324). Each TGT problem sets `tgt_ok = False`, a value not
  read afterwards (OP L4301-4385).
  Check (P1 CHECK A): CONFIRMED — OP L4300-4324; `tgt_ok` unread.

### 4.3 OP._exit_price_mismatch and OP._explained_by_clamp (FH-15)

- P1-S097 FACT: `_exit_price_mismatch(placed, intended)` returns True when either value is falsy (0, 0.0 or None),
  else whether `abs(placed - intended) > max(0.05, abs(intended) * 0.002)` (OP L4182-4193). `_explained_by_clamp(placed,
  clamp_price)` returns False when `clamp_price is None` or `placed` is falsy, else `not _exit_price_mismatch(placed,
  clamp_price)` (OP L4195-4211). `_exit_price_mismatch` is called by `_explained_by_clamp` (OP L4211) as well as by
  `_verify_exits_placed` (OP L4287-4288, L4313-4314; grep of orders/). The tolerance 0.05 and the fraction 0.002 are
  literals (OP L4192), not configuration and not the instrument's tick. INTERPRETATION: a placed or intended price of 0
  always counts as a mismatch; a stored NULL (a value not > 0, OM L387-388) is read as 0.0 only for the TGT price
  (OP L4312) or for an SL row whose trigger and price are both NULL, and is then reported as a problem, never as
  clamp-explained; an SL row with a NULL trigger is read as its stop-limit `price` (OP L4286), which normally differs
  from the intended trigger by the offset and is then reported as a mismatch, not clamp-explained; the clamp prices
  passed (P1-S092) are LIM's clamp outputs (LIM L350-355), so a clamped leg verifies when its stored price equals that
  output within the tolerance. (lead: A10 P5-S009)
  (corrected at check: P1 CHECK A, P1-S097)
  Check (P1 CHECK A): CORRECTED — FACT and INTERPRETATION, two precisions. (1) `_exit_price_mismatch` is called by `_explained_by_clamp` (OP L4211) as well as by `_verify_exits_placed` (OP L4287-4288, L4313-4314); the draft lists L4211 but says "both are called only from `_verify_exits_placed`". (2) INTERPRETATION: a stored NULL is read as 0.0 only for the TGT price (OP L4312) or for an SL row whose trigger and price are both NULL; an SL row with a NULL trigger is read as its stop-limit `price` (OP L4286), which normally differs from the intended trigger by the offset and is then reported as a mismatch, not clamp-explained. The functions (OP L4182-4211) and the literals (OP L4192) are right.
  Draft wording:
  > - P1-S097 FACT: `_exit_price_mismatch(placed, intended)` returns True when either value is falsy (0, 0.0 or None),
  > else whether `abs(placed - intended) > max(0.05, abs(intended) * 0.002)` (OP L4182-4193). `_explained_by_clamp(placed,
  > clamp_price)` returns False when `clamp_price is None` or `placed` is falsy, else `not _exit_price_mismatch(placed,
  > clamp_price)` (OP L4195-4211). Both are called only from `_verify_exits_placed` (OP L4211, L4287-4288, L4313-4314;
  > grep of orders/). The tolerance 0.05 and the fraction 0.002 are literals (OP L4192), not configuration and not the
  > instrument's tick. INTERPRETATION: a placed or intended price of 0 always counts as a mismatch; a price stored as NULL
  > (a value not > 0, OM L387-388) is read as 0.0 and reported as a problem, never as clamp-explained; the clamp prices
  > passed (P1-S092) are LIM's clamp outputs (LIM L350-355), so a clamped leg verifies when its stored price equals that
  > output within the tolerance. (lead: A10 P5-S009)

### 4.4 The verdict, OM.record_exits_verification (FH-16) and what the code treats as protected (B8)

- P1-S098 FACT (verdict, record, alert): `verified = 1` when there is no problem, else 0; `detail` is the problems
  joined by "; ", else the notes, else "ok" (OP L4326-4332); INFO "order_placer.exits_verify" with protocol, verified,
  detail, qty_filled and the intended, placed and clamp prices of both legs (OP L4334-4344);
  `self._om.record_exits_verification(trade_id, verified, detail)` inside `try`, a failure logged ERROR
  "order_placer.exits_verify_record_failed" (OP L4346-4353); when verified, return (OP L4355-4356). Otherwise severity
  is "CRITICAL" if `not sl_ok` else "WARNING" (OP L4359), logged as CRITICAL "order_placer.exits_verify_mismatch
  EXITS_AFTERCHECK_SL_MISMATCH" or WARNING "order_placer.exits_verify_mismatch" (OP L4360-4369); then, when a notifier
  is wired (main.py passes one, main.py L3078), `notifier.send(severity=severity, title=f"[{self._mode}] EXIT CHECK —
  {symbol}", body="SL/TGT after-check FAILED (<protocol>) for trade <trade_id>:\n<detail>", source_module="order_placer")`,
  a send failure logged ERROR "order_placer.exits_verify_alert_failed" (OP L4370-4385). Nothing is cancelled,
  re-placed, retried or escalated, and no trades.status is written (OP L4213-4385). Within P1's methods (sections 3
  and 4) this is the only notifier call (P1-S045, P1-S085); route (b)'s PARTIAL FILL alert is sent by the handler
  whatever the outcome (P1-S021); alerts from the emergency exit and the hard kill are P2's and A13's.
  Check (P1 CHECK A): CONFIRMED — OP L4326-4385; main.py L3078.
- P1-S099 FACT (FH-16): `record_exits_verification(self, trade_id, verified: int, detail: str) -> None` (OM L272-274)
  runs, inside `self._store.transaction()`, `UPDATE trades SET exits_verified = ?, exits_verify_detail = ?, updated_at =
  ? WHERE trade_id = ?` with `int(verified)`, detail and `now_ist().isoformat()` (OM L282-287): no status predicate, no
  row-count check and no `try` of its own (the docstring's "Best-effort UPDATE" rests on the callers, OM L280-281).
  Callers: OP L2547 (GTT route; `except Exception: pass`, OP L2551-2552), OP L2970 (SL-only route; `except Exception:
  pass`, OP L2973-2974) and OP L4348 (the after-check; ERROR log); no other caller in the clone (git grep, D-07
  exclusions). The columns are nullable, `exits_verified INTEGER` and `exits_verify_detail TEXT` (core/schema.sql
  L238-239), and OM.create_trade does not set them (the only OM reference is L284), so a trade that took none of these
  routes keeps NULL. INTERPRETATION: each call overwrites the previous verdict (for example a later retry's, OP L3763,
  P2's), and each moves trades.updated_at. (lead: A10 P5-S009)
  Check (P1 CHECK A): CONFIRMED — OM L272-287; callers OP L2547, L2970, L4348 only; core/schema.sql L238-239.
- P1-S100 INTERPRETATION (what the after-check can and cannot establish): the rows it reads were inserted moments
  earlier by the same method from the same `legs` (P1-S041, P1-S054), on the same thread and with no wait; the order
  monitor cannot update them in between because the check runs on the monitor's own thread (P1-S023), while writes by
  other threads (for example A12's reconciler) are not excluded by any lock. The stored SL trigger, SL limit and TGT
  price are the protocol's values, not the submitted ones: LIM keeps only the ids from the adapter's PlacedOrder
  (LIM L410, L435-436, L492, L515-521), whose `price` and `trigger_price` fields it does not read
  (broker/zerodha_adapter.py L141-153), while the adapter snaps price and trigger to the tick after validation
  (broker/zerodha_adapter.py L560-569, L1409-1463; A04's). On the first placement the check can therefore detect a
  duplicate or extra non-terminal row of the same leg (for example from an earlier attempt) and a quantity difference
  (not expected here, since the row's qty is `qty_filled` itself). For the rows just inserted, a stored NULL price
  cannot arise (the adapter accepted the order only after rejecting price or trigger <= 0, adapter L2106-2115, and the
  rows store the same `legs` values that were sent, OP L2996-3018) and a clamped price cannot differ from the clamp
  price passed (the check receives `legs.sl_trigger_price` / `legs.tgt_price`, OP L3124-3125, the very values stored,
  OP L3005-3006, L3016); those two detections therefore come only from another non-terminal row of the same leg read
  first in `placed_at` order (OP L4257-4262, L4285, L4311; OM L763-769, ORDER BY placed_at). It cannot establish whether the broker accepted, rejected, triggered or cancelled the
  orders, the prices submitted after the snap, or the state at any later time. The docstring's "mirror what was sent
  to the broker" (OP L4231-4232) holds for ids, sides and quantities, not for the snapped prices.
  (corrected at check: P1 CHECK A, P1-S100)
  (corrected at E4: Round 2 record, section 3)
  Check (P1 CHECK A): CORRECTED — INTERPRETATION, narrowed. For the rows just inserted, a stored NULL price cannot arise (the adapter accepted the order only after rejecting price or trigger <= 0, adapter L2106-2115, and the rows store the same `legs` values that were sent, OP L2996-3018) and a clamped price cannot differ from the clamp price passed (the check receives `legs.sl_trigger_price` / `legs.tgt_price`, OP L3124-3125, the very values stored, OP L3005-3006, L3016). Those two detections therefore come only from another non-terminal row of the same leg read first in `placed_at` order (OP L4285, L4311). The rest (no lock against other writers; pre-snap prices; adapter L141-153, L560-569, L1409-1463; OP L4231-4232) is right.
  Resolution (Round 2 record, section 3, S100): UPHELD: the rows store the same legs values that are passed as clamp prices (OP L3005-3006, L3016 against L3124-3125) and the adapter refuses a price or trigger of 0 or less before acceptance; so a NULL price or an unexplained clamp can come only from an older non-terminal row of the same leg read first (OP L4257-4262, L4285, L4311; OM L763-769, ORDER BY placed_at).
  Draft wording:
  > - P1-S100 INTERPRETATION (what the after-check can and cannot establish): the rows it reads were inserted moments
  > earlier by the same method from the same `legs` (P1-S041, P1-S054), on the same thread and with no wait; the order
  > monitor cannot update them in between because the check runs on the monitor's own thread (P1-S023), while writes by
  > other threads (for example A12's reconciler) are not excluded by any lock. The stored SL trigger, SL limit and TGT
  > price are the protocol's values, not the submitted ones: LIM keeps only the ids from the adapter's PlacedOrder
  > (LIM L410, L435-436, L492, L515-521), whose `price` and `trigger_price` fields it does not read
  > (broker/zerodha_adapter.py L141-153), while the adapter snaps price and trigger to the tick after validation
  > (broker/zerodha_adapter.py L560-569, L1409-1463; A04's). On the first placement the check can therefore detect a
  > duplicate or extra non-terminal row of the same leg (for example from an earlier attempt), a price stored as NULL, a
  > clamped price that does not match the band output, and a quantity difference (not expected here, since the row's
  > qty is `qty_filled` itself). It cannot establish whether the broker accepted, rejected, triggered or cancelled the
  > orders, the prices submitted after the snap, or the state at any later time. The docstring's "mirror what was sent
  > to the broker" (OP L4231-4232) holds for ids, sides and quantities, not for the snapped prices.
- P1-S101 HISTORICAL (documentary claims in the legacy repository; not runtime proof): docs/SYSTEM_MAP.md L1407
  records an after-check mismatch caused by a circuit-band clamp, before the clamp-aware comparison was added; and
  docs/incident/2026-09-03_naked_position_ANANTRAJ.md L177-200 records a trade row with `exits_verified = 1` and
  `exits_verify_detail = ok` for a trade that, per that note, was without working exits for a period. Neither claim is
  verified here against runtime data (UNKNOWN / NOT ESTABLISHED); both are leads for the AUDIT on what the verdict
  column proves.
  Check (P1 CHECK A): CONFIRMED — HISTORICAL correct: docs/SYSTEM_MAP.md L1407; docs/incident/2026-09-03_naked_position_ANANTRAJ.md L177-200; UNKNOWN kept.
- P1-S102 FACT and INTERPRETATION (B8: what the code treats as protected and where it is recorded). FACT: on the
  full-result route a non-empty broker order id returned by the adapter is treated as a placed leg (LIM L410, L492;
  P1-S079); each leg is recorded as an orders row with status 'PENDING' (P1-S041), entered in the fill map and tracked
  by the order monitor (P1-S043), and the after-check's verdict is written to trades.exits_verified /
  exits_verify_detail (P1-S098, P1-S099). On the SL-only route the SL's id alone is treated as protection ("the SL is
  live, so the position IS protected", OP L2558-2559): one orders row, its tracking, `needs_tgt_retry = 1` and
  `exits_verified = 0` with "TGT unplaced (SL standing; TGT retry queued)" (P1-S087 to P1-S091). On the GTT route
  (P5's) `_finalize_cnc_gtt` writes `exits_verified = 1` with "GTT placed (CNC overnight protection); gtt_id=<id>"
  (OP L2546-2552), with no orders row and no after-check. On the CO route only the target is recorded; the stop is the
  entry's bracket (P1-S049). None of these routes writes trades.status (the protective methods of sections 3 and 4
  contain no status write; OP's own status UPDATE is `_mark_trade_exiting`, OP L3817-3829, P2's). Apart from its
  writers, the only non-test Python that names the verdict columns is reports/daily_trade_review.py L489-490 and L550
  (git grep, D-07 exclusions; a reader taking whole rows without naming the columns would not show in that search):
  no component found reads the verdict to act. Readers of the retry flag besides the scheduling query: the same report
  (L491), a pre-flight check (scripts/preflight/checks/state.py L140-152; outside A11) and `get_trade_for_tgt_retry`
  (core/state_store.py L1701-1729; `t.needs_tgt_retry` selected at L1718; P2's retry path), whose callers do not use
  that field (`retry_tgt_for_trade`, OP L2679-2823, P2-S048; the exit retry, OP L3523-3530, which reads status only).
  INTERPRETATION: what P1's
  code records is that orders were submitted and their ids stored; nothing on P1's routes establishes that the broker
  holds working protective orders after the first placement; later confirmation rests on the order monitor's polls
  (A04's; exit events P4's) and on the reconciler
  (A12's; the orders table's `reconciliation_status`, core/schema.sql L358-361). UNKNOWN / NOT ESTABLISHED: whether, at
  runtime, protective orders recorded this way were working at the broker.
  (corrected at check: P1 CHECK A, P1-S102)
  (corrected at E4: Round 2 record, section 3)
  Check (P1 CHECK A): CORRECTED — FACT, one omission: besides the scheduling query, the report and the pre-flight check, the retry flag is read by `get_trade_for_tgt_retry` (core/state_store.py L1701-1729; `t.needs_tgt_retry` selected at L1718; P2's retry path). The other facts (LIM L410, L492; OP L2558-2559, L2546-2552, L3817-3829; reports/daily_trade_review.py L489-491, L550; scripts/preflight/checks/state.py L140-152; core/schema.sql L358-361) are right.
  Resolution (Round 2 record, section 3, S102): UPHELD, with a precision: `get_trade_for_tgt_retry` selects `t.needs_tgt_retry` (SS L1718), but neither caller uses that field (`retry_tgt_for_trade`, OP L2679-2823, P2-S048; the exit retry, OP L3523-3530, which reads status only).
  Draft wording:
  > - P1-S102 FACT and INTERPRETATION (B8: what the code treats as protected and where it is recorded). FACT: on the
  > full-result route a non-empty broker order id returned by the adapter is treated as a placed leg (LIM L410, L492;
  > P1-S079); each leg is recorded as an orders row with status 'PENDING' (P1-S041), entered in the fill map and tracked
  > by the order monitor (P1-S043), and the after-check's verdict is written to trades.exits_verified /
  > exits_verify_detail (P1-S098, P1-S099). On the SL-only route the SL's id alone is treated as protection ("the SL is
  > live, so the position IS protected", OP L2558-2559): one orders row, its tracking, `needs_tgt_retry = 1` and
  > `exits_verified = 0` with "TGT unplaced (SL standing; TGT retry queued)" (P1-S087 to P1-S091). On the GTT route
  > (P5's) `_finalize_cnc_gtt` writes `exits_verified = 1` with "GTT placed (CNC overnight protection); gtt_id=<id>"
  > (OP L2546-2552), with no orders row and no after-check. On the CO route only the target is recorded; the stop is the
  > entry's bracket (P1-S049). None of these routes writes trades.status (the protective methods of sections 3 and 4
  > contain no status write; OP's own status UPDATE is `_mark_trade_exiting`, OP L3817-3829, P2's). Apart from its
  > writers, the only non-test Python that names the verdict columns is reports/daily_trade_review.py L489-490 and L550
  > (git grep, D-07 exclusions; a reader taking whole rows without naming the columns would not show in that search):
  > no component found reads the verdict to act. Readers of the retry flag besides the scheduling query: the same report
  > (L491) and a pre-flight check (scripts/preflight/checks/state.py L140-152; outside A11). INTERPRETATION: what P1's
  > code records is that orders were submitted and their ids stored; nothing on P1's routes establishes that the broker
  > holds working protective orders after the first placement; later confirmation rests on the order monitor's polls
  > (A04's; exit events P4's) and on the reconciler
  > (A12's; the orders table's `reconciliation_status`, core/schema.sql L358-361). UNKNOWN / NOT ESTABLISHED: whether, at
  > runtime, protective orders recorded this way were working at the broker.

## 5. Cancels at the first protection (FH-17, P1 side)

- P1-S103 FACT (the method): `_cancel_broker_orders(self, broker_order_ids: List[str], reason: str) -> None`
  (OP L4576-4580): both parameters are required, with no default and no decorator. Its docstring: "OP-BL8d:
  best-effort cancel each broker order ... Never raises" (OP L4581-4589; intent source). (lead: A10 P5-S011)
  Check (P1 CHECK A): CONFIRMED — OP L4576-4589.
- P1-S104 FACT (the adapter it reaches): the adapter is taken from the engine's private attributes,
  `self._engine._co._adapter`, else `self._engine._limit._adapter` (OP L4590-4595; the same lookup as
  `_resolve_adapter`, OP L4568-4574, written out again inline), not from OrderPlacer's own `self._adapter`
  (OP L662, the `broker_adapter` argument). FEE holds the two protocols as `_co` and `_limit` (FEE L64-65) and each
  protocol holds its adapter as `_adapter` (CO L83, LIM L159); main.py builds both protocols and OrderPlacer with the
  same `broker_adapter` (main.py L3014-3022, L3081). With no adapter found it logs CRITICAL "order_placer.cancel_no_adapter
  CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" (broker_order_ids, reason, detail "no adapter reachable from engine;
  orders likely orphaned") and returns (OP L4596-4605).
  Check (P1 CHECK A): CONFIRMED — OP L4590-4605, L4568-4574, L662; FEE L64-65; CO L83; LIM L159; main.py L3014-3022, L3081.
- P1-S105 FACT (per id): for each id, `adapter.cancel_order(bid)` with no variety (OP L4607-4609), so the adapter's
  default `variety="regular"` applies (broker/zerodha_adapter.py L1021-1025). The first-placement orders were placed
  with the adapter's default variety too (LIM and CO pass none: P1-S065, P1-S076, P1-S078; zerodha_adapter.py L504),
  and OP records variety "regular" in their rows (OP L2593, L3003, L3014, L3244). An exception -> `log_exception`,
  CRITICAL "order_placer.cancel_raised CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" (broker_order_id, reason, error) and
  the next id (OP L4610-4620); a result whose `success` is falsy -> CRITICAL "order_placer.cancel_rejected
  CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" with broker_reason (OP L4622-4630); otherwise INFO
  "order_placer.cancel_ok" (OP L4631-4635).
  Check (P1 CHECK A): CONFIRMED — OP L4607-4635, L2593, L3003, L3014, L3244; adapter L1021-1025, L504.
- P1-S106 FACT (the adapter contract relied on; A04's): `cancel_order(broker_order_id, variety="regular") ->
  CancelResult` "does not raise on kite-level rejection (returns success=False instead). State machine transition is
  the CALLER's responsibility" (zerodha_adapter.py L1021-1029); in Live it acquires a rate-limit token outside its
  `try` (L1058) and turns any exception from the broker call into `success=False` with the error text (L1060-1074).
  INTERPRETATION: an exception reaching OP's per-id `except` would come from outside that `try`, for example the rate
  limiter's acquire, which raises RateLimitAbortedError when the shutdown event fires (broker/rate_limiter.py
  L236-244); OP catches it per id.
  Check (P1 CHECK A): CONFIRMED — adapter L1021-1029, L1058, L1060-1074; broker/rate_limiter.py L236-244; INTERPRETATION labelled.
- P1-S107 FACT (what the method does not do): it returns None and reports no outcome to its caller; it writes no
  orders or trades row, makes no order-monitor call, changes no fill-map row, sends no alert and does not wait for or
  confirm the cancellation at the broker (OP L4576-4635). INTERPRETATION: at P1's calls the orders concerned were never
  inserted (their insert is what failed) and never tracked, so after the attempt no row and no tracking record the
  order or its cancellation; the log lines are the only trace.
  Check (P1 CHECK A): CONFIRMED — OP L4576-4635.
- P1-S108 FACT (the three first-protection calls):

  | Site | Route | ids | reason | Then |
  |---|---|---|---|---|
  | OP L2608-2610 | `_persist_sl_only_protected`, SL row insert failed (P1-S088) | `[legs.sl_broker_order_id]` | "sl_only_persist_failed" | hard kill (OP L2611), return |
  | OP L3038-3041 | `_place_limit_triple_exits`, SL and TGT rows insert failed (P1-S042) | `broker_ids_to_cancel = [legs.sl_broker_order_id, legs.tgt_broker_order_id]` (OP L3020-3022) | f"limit_triple_exits_persist_failed: {type(exc).__name__}" | hard kill (OP L3042), return |
  | OP L3267 | `_place_co_tgt_exit`, TGT row insert failed | `broker_ids_to_cancel = [legs.tgt_broker_order_id]` (OP L3250) | none (one argument) | INTERPRETATION (Python binding semantics): TypeError before any cancel; hard kill at OP L3268 not reached (P1-S055) |

  The first two run on the committed wiring when their insert fails; the third is on the CO route, not reached while
  every `order_protocol` is "LIMIT_TRIPLE" (P1-S012).
  (corrected at check: P1 CHECK A, P1-S108)
  Check (P1 CHECK A): CORRECTED — Label of the third row only: "TypeError before any cancel; hard kill at OP L3268 not reached" is INTERPRETATION (Python binding semantics), see P1-S055; sites, ids, reasons and the first two rows are FACT and right (OP L2608-2611, L3020-3022, L3038-3042, L3250, L3267-3268).
  Draft wording (row 3):
  > | OP L3267 | `_place_co_tgt_exit`, TGT row insert failed | `broker_ids_to_cancel = [legs.tgt_broker_order_id]` (OP L3250) | none (one argument) | TypeError before any cancel; hard kill at OP L3268 not reached (P1-S055) |
- P1-S109 FACT (no cancel on the other first-protection routes): P1's methods make no cancel call on the generic
  exception route (OP L2909-2945; the emergency exit's own cancel, `_cancel_trade_resting_exits` at OP L3879, is P2's),
  the resolver-None routes (OP L2578-2583, L2979-2992, L3223-3233) or the tracking-failure routes (OP L2653-2658,
  L3090-3102, L3297-3306). INTERPRETATION: on those routes an order accepted by this attempt stays at the broker
  unless another component cancels it; for the SL left by a non-BrokerError from the TGT call, see P1-S037. (On CO's
  exception route, OP L3202-3220, CO placed no order of its own that was returned to OP; the entry's bracket stop is
  untouched, P1-S068.)
  Check (P1 CHECK A): CONFIRMED — No cancel on OP L2909-2945, L2578-2583, L2979-2992, L3223-3233, L2653-2658, L3090-3102, L3297-3306; OP L3879 is P2's.
- P1-S110 FACT (boundary; AS-09, P1 side): the other calls of `_cancel_broker_orders` are P2's (OP L2753, L2776,
  L3698, L3856) and A10's (OP L4442); `_cancel_oco_siblings`, which passes a variety (`adapter.cancel_order(bid,
  variety=variety)`, OP L4531), is P4's. INTERPRETATION: on P1's routes cancel requests reach the adapter only through
  `_cancel_broker_orders`, always with the default variety "regular", which is the variety of the orders P1's code
  places; the one-argument call at OP L3267 never reaches the adapter. (lead: A10 AS-09, P5-S011)
  Check (P1 CHECK A): CONFIRMED — Callers of `_cancel_broker_orders`: OP L2608, L2753, L2776, L3038, L3267, L3698, L3856, L4442; `_cancel_oco_siblings` OP L4531 (variety).

## 6. Tracking after the first protection (A3, the receipt side)

- P1-S111 FACT (the in-memory association): `_fill_map` is a dict from internal order id to `_FillEntry`, guarded by
  `_fill_map_lock` (OP L645-647). The handler has already removed the ENTRY row before the protective call (route (a)
  OP L2098-2100; routes (b) and (c) OP L1810-1811, L1943-1944). The first placement then adds, keyed by the protocol's
  internal order ids: SL and TGT rows on the LIMIT_TRIPLE full result (OP L3049-3058, L3070-3079); one SL row on the
  SL-only route (OP L2632-2642); one TGT row on the CO route (OP L3277-3286). Each row carries trade_id,
  reservation_id, symbol, `qty=qty_filled`, leg, a literal order_protocol ("LIMIT_TRIPLE" or "CO_PLUS_TGT") and
  direction; side, sl_price, tgt_price, intent and tgt_risk_reward keep their defaults "", 0.0, 0.0, "" and 0.0
  (OP L514-518). The link from these rows to the position is their `trade_id` field; OP keeps no in-memory index from a
  trade to its exit rows (OP L604-689).
  Check (P1 CHECK A): CONFIRMED — OP L645-647 (dict L646, `threading.Lock` L647); pops L2098-2100, L1810-1811, L1943-1944; rows L3049-3058, L3070-3079, L2632-2642, L3277-3286; defaults L514-518. The other per-trade dicts in OP L604-689 (`_pending_exit_retry` L650, `_timeout_recovery_queue`) hold retry and recovery state, not exit rows.
- P1-S112 FACT (the monitor registration): each leg is passed to `order_monitor.track(internal_order_id,
  broker_order_id, symbol, side=exit_side, qty=qty_filled, expected_price, placed_at=now, leg)` with `expected_price`
  = `legs.sl_trigger_price` for the SL and `legs.tgt_price` for the TGT (OP L3059-3068, L3080-3089, L2643-2652,
  L3287-3296). What `track` stores and how the monitor polls are A04's. The monitor substitutes the tracked expected
  price when the broker reports no average price on a complete fill (order_monitor L990; P1-S003), so for an SL leg the
  substitute is the trigger price; its use at the exit fill is P4's. Events for these ids return to OP's handlers,
  whose non-ENTRY branches are P4's (OP L1785-1786, L1817-1829, L1948-1959).
  Check (P1 CHECK A): CONFIRMED — OP L3059-3068, L3080-3089, L2643-2652, L3287-3296; monitor L990; OP L1785-1786, L1817-1829, L1948-1959.
- P1-S113 FACT (the durable association): the orders rows inserted at the first placement (trade_id, leg, the broker
  order id as `order_id`, status 'PENDING', prices; P1-S041, P1-S054, P1-S087) are the only durable record linking the
  trade to its protective orders; the trades table has no column naming a protective order (core/schema.sql
  L117-255). The trades row gains, at most, `needs_tgt_retry = 1` (SL-only route, P1-S089) and the
  `exits_verified` / `exits_verify_detail` verdict (P1-S099); its status is not changed by the protective methods
  (P1-S102).
  Check (P1 CHECK A): CONFIRMED — trades table core/schema.sql L117-255 has no column naming a protective order (`closure_source`, `exit_mechanism` L249-250 are not order ids).
- P1-S114 FACT (the target on record): the recalculated target is not written to the trades row (P1-S033); the trades
  row keeps `tgt_initial`, written at creation from place()'s value (OP L1005), while the TGT orders row holds
  `legs.tgt_price`, the protocol's (possibly clamped) price (OP L3016, L3246). The frozen R:R column
  `tgt_risk_reward_applied` (written at creation, OP L1014; core/schema.sql L227-232, whose comment says it is "Read at
  fill by _place_*_exits") is not read by the first placement, which reads `fill_entry.tgt_risk_reward` (OP L2878,
  L3172); the column's readers in OP are the TGT retry (OP L2721; P2's). INTERPRETATION: after the first placement the
  trade's target exists in three places that can differ: trades.tgt_initial (placement time), the TGT orders row (fill
  time, after the clamp) and the logs. (lead: A10 STUDY 5.9)
  Check (P1 CHECK A): CONFIRMED — OP L1005, L1014, L3016, L3246, L2878, L3172; only OP reader of `tgt_risk_reward_applied` L2721 (L4160 is a docstring); core/schema.sql L227-232.
- P1-S115 FACT (registrations): no manager registration is reached on the committed wiring (P1-S026, P1-S028); no
  exit-retry entry is made on a successful placement (`_pending_exit_retry` is written by `_add_to_exit_retry`,
  OP L3387 in OP L3361-3429, reached from the LTP-validation route, P1-S036, also re-written by
  `_retry_limit_triple_exits` after a repeated LTP error, OP L3594-3595, and deleted in `_on_ltp_tick_for_retry`,
  OP L3485, all P2's); the LIMIT_TRIPLE route keeps no GTT state (the
  GTT route is P5's).
  (corrected at check: P1 CHECK A, P1-S115)
  Check (P1 CHECK A): CORRECTED — FACT, one word: `_pending_exit_retry` is written by `_add_to_exit_retry` (OP L3387) and also re-written by `_retry_limit_triple_exits` after a repeated LTP error (OP L3594-3595) and deleted in `_on_ltp_tick_for_retry` (OP L3485), all P2's; not "only by `_add_to_exit_retry`". The point made (no exit-retry entry on a successful first placement) holds.
  Draft wording:
  > - P1-S115 FACT (registrations): no manager registration is reached on the committed wiring (P1-S026, P1-S028); no
  > exit-retry entry is made on a successful placement (`_pending_exit_retry` is written only by `_add_to_exit_retry`,
  > OP L3361-3429, P2's, reached from the LTP-validation route, P1-S036); the LIMIT_TRIPLE route keeps no GTT state (the
  > GTT route is P5's).
- P1-S116 FACT and INTERPRETATION (partial associations on the failure routes): resolver None (OP L2578-2583,
  L2979-2992, L3223-3233): no orders row, no fill-map row, no tracking for orders that were accepted; persist failure
  (OP L2601-2612, L3026-3043, L3254-3269): no orders row; a cancel attempted (section 5) on OP L2601-2612 and
  L3026-3043 only; on the CO persist-failure route (OP L3254-3269) no cancel is attempted, because the one-argument call
  at OP L3267 cannot bind (INTERPRETATION, P1-S055); tracking failure
  (OP L3090-3102, L3297-3306, L2653-2658): the orders rows exist and, depending on where the exception arose inside the
  `try` (OP L3048-3089), a fill-map row may exist without monitor tracking, and rows already inserted are not removed
  (P1-S044, P1-S056, P1-S090); the LIM non-BrokerError case: an accepted SL with no row, fill-map row or tracking
  (P1-S037). INTERPRETATION: a fill-map row without tracking receives no monitor event for its order, and the orders
  row of an untracked order is updated by no monitor poll; what later finds such orders is outside P1 (A12's
  reconciler; P7 for restart).
  (corrected at check: P1 CHECK A, P1-S116)
  Check (P1 CHECK A): CORRECTED — FACT and INTERPRETATION, one route: on the CO persist-failure route (OP L3254-3269) no cancel is attempted, because the one-argument call at OP L3267 cannot bind (INTERPRETATION, P1-S055); "a cancel attempted" holds for OP L2601-2612 and L3026-3043 only. The rest is right (`try` at OP L3048; ranges verified).
  Draft wording:
  > - P1-S116 FACT and INTERPRETATION (partial associations on the failure routes): resolver None (OP L2578-2583,
  > L2979-2992, L3223-3233): no orders row, no fill-map row, no tracking for orders that were accepted; persist failure
  > (OP L2601-2612, L3026-3043, L3254-3269): no orders row, a cancel attempted (section 5); tracking failure
  > (OP L3090-3102, L3297-3306, L2653-2658): the orders rows exist and, depending on where the exception arose inside the
  > `try` (OP L3048-3089), a fill-map row may exist without monitor tracking, and rows already inserted are not removed
  > (P1-S044, P1-S056, P1-S090); the LIM non-BrokerError case: an accepted SL with no row, fill-map row or tracking
  > (P1-S037). INTERPRETATION: a fill-map row without tracking receives no monitor event for its order, and the orders
  > row of an untracked order is updated by no monitor poll; what later finds such orders is outside P1 (A12's
  > reconciler; P7 for restart).
- P1-S117 FACT (restart, cited FH-37 fact relied on; P7's): `rehydrate_fill_map` rebuilds only SL, TGT and EOD rows
  from the orders table (OP L818-820) and skips ENTRY rows (docstring OP L790-794); the rebuilt rows carry no
  tgt_risk_reward, side, sl_price, tgt_price or intent (OP L824-832). INTERPRETATION: an entry that fills after a
  restart finds no ENTRY row, so the handlers return at OP L1778-1780, L1813-1815 or L1945-1946 and none of the six
  protective calls runs for it (P1-S017 (i)); what protects such a position is outside P1's code (P7, FH-37; A12's
  reconciler).
  Check (P1 CHECK A): CONFIRMED — OP L773-839: leg filter L818-820, docstring L790-794, rows L824-832 (keyed by broker order id, L815, L824); handlers return at L1778-1780, L1813-1815, L1945-1946.

## 7. FH-35 as used, and the configuration keys read (H29)

### 7.1 FH-35 where P1's code uses it

- P1-S118 FACT (`_TERMINAL_ORDER_STATUSES`): the set {COMPLETE, CANCELLED, FAILED, EXPIRED, REJECTED} (OP L435-437).
  In P1's code it is read only by the after-check's `_live` (OP L4261; P1-S094); its other OP use is the TGT retry's
  idempotency test (OP L2699; P2's). Its comment says it "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES"
  (OP L432-434); that set is {COMPLETE, CANCELLED, FAILED, EXPIRED}, without REJECTED (orders/order_reconciler.py
  L108-110). The orders table's status CHECK admits no 'REJECTED' value (core/schema.sql L343-346; its comment, L336-338,
  says the monitor maps the broker's REJECTED to FAILED), so the extra member matches no stored row. (lead: A10 P5-S012)
  Check (P1 CHECK A): CONFIRMED — OP L432-437, L4261, L2699; orders/order_reconciler.py L108-110; core/schema.sql L336-338, L343-346.
- P1-S119 FACT (`_LEG_TO_EXIT_REASON`, `_PROTOCOL_TO_PRODUCT`): P1's code reads neither map; it writes the values they
  are later keyed on: the exit rows' leg, `_LEG_SL` / `_LEG_TGT` (OP L408-409; used at OP L2639, L3055, L3076, L3283),
  and a literal `order_protocol` ("LIMIT_TRIPLE" at OP L2640, L3056, L3077; "CO_PLUS_TGT" at OP L3284), never
  `fill_entry.intent` (the exit rows' intent stays "", P1-S111). The reader is `_handle_exit_fill` (P4's): leg -> exit
  reason by `_LEG_TO_EXIT_REASON` (OP L2299; map OP L415-419), protocol -> product by `_PROTOCOL_TO_PRODUCT` with "MIS"
  and a WARNING for an unknown protocol (OP L2328-2337; map OP L425-428), product -> intent by `_PRODUCT_TO_INTENT`
  (OP L2338; core/constants.py L5-10). INTERPRETATION: for every exit row written at the first placement the exit side
  derives product "MIS" and intent "INTRADAY" (LIMIT_TRIPLE) or "CO" and "COVER_ORDER" (CO_PLUS_TGT), whatever the
  trade's own intent; what follows from that is P4's.
  Check (P1 CHECK A): CONFIRMED — OP L408-409, L415-419, L425-428, L2639-2640, L3055-3056, L3076-3077, L3283-3284, L2299, L2328-2338; core/constants.py L5-10.
- P1-S120 FACT (smart_tgt_manager and its config): P1's use is the registration gate and call of P1-S028 and P1-S029
  (OP L2204-2240): the manager (constructed at main.py L2973-2988, passed at main.py L3071, stored at OP L620) and the
  config object `app_config.system.smart_tgt` (main.py L3072, stored at OP L621). OP also reads the config object's
  `enabled`, through `getattr(self._smart_tgt_config, "enabled", False)` at OP L1749, for place()'s ORDER PLACED alert
  (`smart_on`, OP L1746-1750, giving "Smart TGT monitoring: ACTIVE (FIXED mode)" or "... disabled", OP L860-863, L868;
  recorded by A10 AS-11 part (iii); P1-M03); `trigger_pct` and `step_pct` (OP L2230-2231) are the only reads in P1's own
  code. The call site is not reached on the committed wiring (P1-S028). (lead: A10 AX-04)
  (corrected at check: P1 CHECK A, P1-S120)
  (corrected at E4: Round 2 record, section 2 (F-1))
  Check (P1 CHECK A): CORRECTED — FACT: OP also reads the config object's `enabled`, through `getattr(self._smart_tgt_config, "enabled", False)` at OP L1749 in place()'s ORDER PLACED alert (`smart_on`, OP L1746-1750, giving "Smart TGT monitoring: ACTIVE (FIXED mode)" or "... disabled", OP L860-863, L868; recorded by A10 AS-11 part (iii)). `trigger_pct` and `step_pct` (OP L2230-2231) are the only reads in P1's code, not the only `_smart_tgt_config` reads in OP. The rest (OP L620, L621; main.py L2973-2988, L3071-3072) is right.
  Resolution (Round 2 record, section 2 (F-1)): UPHELD: the check's correction stands as applied:
  `system.smart_tgt.enabled` is read (OP L1749, the ORDER PLACED alert line;
  ops_dashboard/backend/services/capacity.py L127, L304, a display row) but not by the registration gate (OP
  L2204-2208). (Line added at final check, F-02.)
  Draft wording:
  > - P1-S120 FACT (smart_tgt_manager and its config): P1's use is the registration gate and call of P1-S028 and P1-S029
  > (OP L2204-2240): the manager (constructed at main.py L2973-2988, passed at main.py L3071, stored at OP L620) and the
  > config object `app_config.system.smart_tgt` (main.py L3072, stored at OP L621), of which OP reads only `trigger_pct`
  > and `step_pct` (OP L2230-2231, the only `_smart_tgt_config.` reads in OP). The call site is not reached on the
  > committed wiring (P1-S028). (lead: A10 AX-04)
- P1-S121 FACT (breakeven_manager): constructor parameter default None (OP L577), stored at OP L622, not passed by
  main.py (main.py L3061-3087); P1's use is the gate of P1-S026, never satisfied. (lead: A10 AX-07)
  Check (P1 CHECK A): CONFIRMED — OP L577, L622; main.py L3061-3087 passes none.
- P1-S122 FACT (emergency_exit_buffer_pct): constructor parameter default `EMERGENCY_EXIT_BUFFER_PCT` (OP L593; 0.01 at
  orders/price_math.py L124), stored at OP L624, passed by main.py from `app_config.system.capital.
  emergency_exit_buffer_pct` (main.py L3084), and read only in `_emergency_market_exit` (OP L3905; FH-29, P2's), which
  P1's generic exception route calls (OP L2940-2943). P1's own methods do not read it.
  Check (P1 CHECK A): CONFIRMED — OP L593, L624, L3905; pm L124; main.py L3084. Note: main.py also passes the same key to the kill switch (main.py L2250; A13's); P1's methods do not read it.

### 7.2 Configuration keys read on P1's routes (H29)

- P1-S123 FACT (the keys; committed values are quoted as committed values only):
  Resolution (Round 2 record, section 2 (F-1), row system.smart_tgt.enabled; section 3, row system.delivery_enabled):
  the enabled row: UPHELD as the check gives it. The delivery_enabled row: a correction added by Claude (the checker
  called the row right): the adapter also reads the key (main.py L2406 -> ZA L420), and ZA L593-602 refuses a real CNC
  order with OrderRejectedError when it is false (A04's). (Line added at final check, F-02.)

  | Key | Reader (file:line) | Code default or fallback | Validation | Committed value | Production value |
  |---|---|---|---|---|---|
  | `system.capital.sl_limit_offset_pct` | main.py L3021 -> LIM constructor (LIM L157) -> `calc_sl_limit_price(offset_pct=...)` at LIM L375-379; also main.py L3030 (CncGttPlacer's `gtt_tgt_limit_offset_pct`, P5's) | 0.005 in CapitalConfig (core/config_loader.py L346); LIM's parameter default `DEFAULT_SL_LIMIT_OFFSET_PCT` 0.005 (LIM L157; orders/price_math.py L159) | 0 <= v < 0.10 (core/config_loader.py L357-363); the helper raises ValueError for v < 0 (price_math.py L205-206) | 0.005 (config/system_config.yaml L204) | UNKNOWN / NOT ESTABLISHED |
  | `system.smart_tgt.trigger_pct` | OP L2230 (object passed at main.py L3072) | none: a required field (core/config_loader.py L1688); no fallback at the read | 0 < v < 1 (core/config_loader.py L1693-1701) | 0.005 (config/system_config.yaml L643) | UNKNOWN / NOT ESTABLISHED; the read site is not reached (P1-S028) |
  | `system.smart_tgt.step_pct` | OP L2231 | none: a required field (core/config_loader.py L1689) | as above | 0.003 (config/system_config.yaml L644) | UNKNOWN / NOT ESTABLISHED; not reached |
  | `system.smart_tgt.enabled` | OP L1749 (getattr, default False) for the ORDER PLACED alert's smart-target line (OP L1746-1750; place() is A10's) and ops_dashboard/backend/services/capacity.py L127, L304 (a display row); no reader applies it to the registration gate (OP L2204-2208); main.py passes the literal `enabled=True` to SmartTgtManager (main.py L2979) | a required field (core/config_loader.py L1687) | none | true (config/system_config.yaml L642) | UNKNOWN / NOT ESTABLISHED |
  | `system.capital.emergency_exit_buffer_pct` | main.py L3084 -> OP L624 -> OP L3905 (P2's) | 0.01 (core/config_loader.py L351; OP L593; price_math.py L124) | 0 <= v < 0.10 (core/config_loader.py L374-380) | 0.01 (config/system_config.yaml L206) | UNKNOWN / NOT ESTABLISHED |
  | `system.delivery_enabled` (P5's; the DELIVERY branch's placer) | main.py L3031 -> CncGttPlacer; also the adapter (main.py L2406 -> broker/zerodha_adapter.py L420), which refuses a real CNC order with OrderRejectedError when it is false (broker/zerodha_adapter.py L593-602; A04's) | False (core/config_loader.py L2037) | not read here | true (config/system_config.yaml L155) | UNKNOWN / NOT ESTABLISHED |
  (corrected at check: P1 CHECK A, P1-S123)
  (corrected at E4: Round 2 record, section 2 (F-1), row system.smart_tgt.enabled; section 3, row system.delivery_enabled)
  Check (P1 CHECK A): CORRECTED — FACT, the `system.smart_tgt.enabled` row: "no reader in OP or main.py" is wrong. OP L1749 reads it (getattr, default False) for the ORDER PLACED alert's smart-target line (OP L1746-1750); ops_dashboard/backend/services/capacity.py L127 and L304 read it for a display row. No reader applies it to the registration gate (OP L2204-2208), and main.py passes the literal `enabled=True` (main.py L2979). The other rows are right (main.py L3021, L3030, L3031, L3084; core/config_loader.py L346, L351, L357-363, L374-380, L1687-1701, L2037; config/system_config.yaml L155, L204, L206, L642-644; LIM L157; pm L124, L159, L205-206).
  Draft wording (rows 4, 6):
  > | `system.smart_tgt.enabled` | no reader in OP or main.py (git grep of the clone's non-test Python, D-07 exclusions); main.py passes the literal `enabled=True` to SmartTgtManager (main.py L2979) | a required field (core/config_loader.py L1687) | none | true (config/system_config.yaml L642) | UNKNOWN / NOT ESTABLISHED |
  > | `system.delivery_enabled` (P5's; the DELIVERY branch's placer) | main.py L3031 -> CncGttPlacer | False (core/config_loader.py L2037) | not read here | true (config/system_config.yaml L155) | UNKNOWN / NOT ESTABLISHED |

- P1-S124 FACT (an intent text on a key that the code does not apply): the comment on `SmartTgtConfig.enabled` says "if
  False, OrderPlacer skips register_trade" (core/config_loader.py L1687) and the committed file's comment says "if
  false, OrderPlacer skips SmartTgt wiring" (config/system_config.yaml L642); OrderPlacer's gate tests the protocol,
  the manager and the config object only (OP L2204-2208), so the registration gate does not test the key, which is read
  only for the ORDER PLACED alert's text (OP L1749) and a dashboard display (ops_dashboard/backend/services/capacity.py
  L127, L304) (P1-S123, P1-M03). (Intent sources; compared at the AUDIT.)
  (corrected at check: P1 CHECK A, P1-S124)
  (corrected at E4: Round 2 record, section 2 (F-1))
  Check (P1 CHECK A): CORRECTED — FACT: "no code reads the key" is wrong (OP L1749 for the alert text; ops_dashboard capacity.py L127, L304 for display; see P1-S123). What holds: OrderPlacer's registration gate does not test it (OP L2204-2208). The two intent texts (core/config_loader.py L1687; config/system_config.yaml L642) are quoted correctly.
  Resolution (Round 2 record, section 2 (F-1)): UPHELD: "no code reads the key" is replaced by the readers given in
  P1-S123; what holds is that the registration gate does not test it. (Line added at final check, F-02.)
  Draft wording:
  > - P1-S124 FACT (an intent text on a key that the code does not apply): the comment on `SmartTgtConfig.enabled` says "if
  > False, OrderPlacer skips register_trade" (core/config_loader.py L1687) and the committed file's comment says "if
  > false, OrderPlacer skips SmartTgt wiring" (config/system_config.yaml L642); OrderPlacer's gate tests the protocol,
  > the manager and the config object only (OP L2204-2208), and no code reads the key (P1-S123). (Intent sources;
  > compared at the AUDIT.)
- P1-M03 FACT and INTERPRETATION (the reader of `smart_tgt.enabled` and the smart-target line of the ORDER PLACED
  alert; A2, H29; L1-093's question; affects P1-S024, P1-S120, P1-S123, P1-S124, P1-S145, P1-S154, P1-S159 (j)). FACT:
  place()'s alert computes `smart_on = self._smart_tgt_manager is not None and self._smart_tgt_config is not None and
  getattr(self._smart_tgt_config, "enabled", False)` (OP L1746-1750) and `_format_order_placed_body` ends the body
  with "Smart TGT monitoring: ACTIVE (FIXED mode)" if `smart_on`, else "Smart TGT monitoring: disabled" (OP L860-863,
  L868). At the committed wiring both objects are passed (main.py L3071-3072) and `enabled` is true
  (config/system_config.yaml L642), so the line reads ACTIVE for every placed entry, while OP's registration gate
  requires `order_protocol == "CO_PLUS_TGT"` (OP L2204-2208), which no entry has on the committed wiring (P1-S012,
  P1-S028). ops_dashboard/backend/services/capacity.py L127, L304 also reads the key, for a display row. A10 records
  the alert text as AS-11 part (iii) (A10_AUDIT_2026-12-09.md L1319, L1325-1326). INTERPRETATION (A11 side): the
  smart-target monitoring that the alert announces corresponds to no SmartTgtManager registration that OP makes for
  any trade placed on the committed wiring (OP L2204-2208); SmartTgtManager.start() also restores tracked trades from
  its own stored state (orders/smart_tgt_manager.py L161-200), which is P3's subject; the text is A10's, the
  unreached registration is A11's side of L1-093.
  (added at check: P1 CHECK section B)
  (corrected at E4: Round 2 record, section 2 (F-1); section 4, M03)
  Resolution (Round 2 record, section 2 (F-1) and section 4, M03): ADOPTED as a statement, with Claude's precision:
  "no registration" means that OP makes none for any trade placed on the committed wiring (OP L2204-2208);
  SmartTgtManager.start() also restores tracked trades from its own stored state (orders/smart_tgt_manager.py
  L161-200), which is P3's subject.
  Check wording (INTERPRETATION sentence):
  > INTERPRETATION (A11 side): the smart-target monitoring that the alert announces corresponds to no SmartTgtManager
  > registration for any trade on the committed wiring; the text is A10's, the unreached registration is A11's side of
  > L1-093.
- P1-M04 FACT, INTERPRETATION and UNKNOWN / NOT ESTABLISHED (the strategy ratio that `_resolve_fill_rr` returns at
  the first placement; H29, B6; affects P1-S123, P1-S125, P1-S033). FACT: the three non-test `place()` calls
  (signals/signal_processor.py L1446, L2251, L2553) pass `tgt_risk_reward=getattr(strategy_obj, "tgt_risk_reward",
  None)` (L1459, L2265, L2560); place() takes it (OP L887) into the ENTRY row as `tgt_risk_reward or 0.0` (OP L1606),
  and the first placement passes the row's value to `_resolve_fill_rr` (OP L2877-2878, L3171-3172). The strategy schema
  defaults the field to 2.0 and rejects v <= 0 (strategies/schema.py L95, L229-234); every committed strategy file sets
  `tgt_risk_reward: 1.5` (16 of 16, config/strategies/*.yaml). The draft's key table (P1-S123) omits this key and
  P1-S125 describes only the fallback. INTERPRETATION: on the committed configuration the ratio used for the
  fill-time target is 1.5 and the 2.0 fallback needs a strategy object without the attribute. Production values:
  UNKNOWN / NOT ESTABLISHED. (The key and the strategy files are A07's and A02's; recorded here at P1's read only.)
  (added at check: P1 CHECK section B)
  Resolution (Round 2 record, section 4, M04): ADOPTED: signals/signal_processor.py L1459, L2265, L2560; OP L887,
  L1606; strategies/schema.py L95, L229-234; all 16 committed strategy files set tgt_risk_reward: 1.5 (git grep, 16 of
  16).

### 7.3 Code-level settings on P1's routes (not configuration keys)

- P1-S125 FACT: `rr_ratio` default 2.0 (OP L571, stored at OP L616), not passed by main.py (main.py L3061-3087), is the
  value `_resolve_fill_rr` returns when `fill_entry.tgt_risk_reward` is falsy or not > 0, with a WARNING
  "order_placer.rr_fallback_to_default" (OP L4153-4178; P1-S033); `default_order_protocol` "LIMIT_TRIPLE" (OP L572,
  stored at OP L617; P1-S012); `DEFAULT_TICK` 0.05 (orders/price_math.py L27) and `DEFAULT_CIRCUIT_MARGIN_PCT` 0.02
  (price_math.py L256), applied because LIM passes no tick and no margin to the A09 helpers (P1-S074, P1-S075); the
  after-check tolerance literals 0.05 and 0.002 (OP L4192; P1-S097); the variety literal "regular" in the rows
  (OP L2593, L3003, L3014, L3244) and the adapter's default variety for placement and cancel (P1-S105); the broker tag,
  the first 16 characters of the trade id (core/ids.py L104-124; P1-S064). UNKNOWN / NOT ESTABLISHED: how often, at
  runtime, the R:R fallback was used (no surviving runtime evidence examined).
  Check (P1 CHECK A): CONFIRMED — OP L571, L616, L572, L617, L4153-4178, L4192, L2593, L3003, L3014, L3244; pm L27, L256; core/ids.py L104-124; UNKNOWN kept.

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)

### 8.1 Locks, threads and callbacks (H30)

- P1-S126 FACT (thread and callbacks): all of P1's code runs synchronously on the thread that published the fill event
  (P1-S001, P1-S023), in Live the order monitor's "order-monitor" daemon thread (order_monitor L508-513), except that a
  route (c) event published by the shutdown cancel (monitor L564 via main.py L1768) runs P1's code on the main thread,
  concurrently with the poll thread (stopped later, main.py L1774) (P1-S023, P1-M01). P1's methods
  start no thread, timer or scheduler and register no callback (OP L2554-2658, L2825-3326, L4182-4385, L4576-4635;
  FEE L121-211; CO L169-255; LIM L252-525); the LTP-validation route hands the work to `_add_to_exit_retry`
  (OP L2912-2918), whose LTP-tick subscription is P2's (OP L3361-3429).
  (corrected at check: P1 CHECK A, P1-S126)
  Check (P1 CHECK A): CORRECTED — FACT, the thread clause: a route (c) event published by the shutdown cancel (monitor L564 via main.py L1768) runs P1's code on the main thread, concurrently with the poll thread (stopped later, main.py L1774); see P1-S023, P1-M01. The rest is right: no thread, timer, scheduler or callback in OP L2554-2658, L2825-3326, L4182-4385, L4576-4635, FEE L121-211, CO L169-255, LIM L252-525 (L2616 is a comment); OP L2912-2918, L3361-3429.
  Draft wording:
  > - P1-S126 FACT (thread and callbacks): all of P1's code runs synchronously on the thread that published the fill event
  > (P1-S001, P1-S023), in Live the order monitor's "order-monitor" daemon thread (order_monitor L508-513). P1's methods
  > start no thread, timer or scheduler and register no callback (OP L2554-2658, L2825-3326, L4182-4385, L4576-4635;
  > FEE L121-211; CO L169-255; LIM L252-525); the LTP-validation route hands the work to `_add_to_exit_retry`
  > (OP L2912-2918), whose LTP-tick subscription is P2's (OP L3361-3429).
- P1-S127 FACT (locks): the only OrderPlacer lock P1's code takes is `_fill_map_lock` (a `threading.Lock`, OP L647),
  each time around one dict assignment (OP L2633-2642, L3049-3058, L3070-3079, L3277-3286; P1-S047). No OrderPlacer
  lock is held across a broker call, a database write or the after-check. The database writes run inside the
  StateStore's `transaction()` (OM L282, L361; core/state_store.py L1644; the store's locking is A03's); the adapter's
  rate limiter is acquired inside `place_order` and `cancel_order` (broker/zerodha_adapter.py L622, L1058; A04's).
  Other writers of `_fill_map` take the same lock: place() (OP L1609-1620; FH-38), `rehydrate_fill_map` (OP L813;
  FH-37) and the handlers' pops (OP L1810-1811, L1943-1944, L2099-2100).
  Check (P1 CHECK A): CONFIRMED — Every `_fill_map` write in OP is under `_fill_map_lock` (L813, L1589, L1629, L1654, L1693, L1810, L1943, L2099, L2295, L2633, L2785, L3049, L3070, L3277, L3707, L3728, L3976); OM L282, L361; core/state_store.py L1644; adapter L622, L1058.
- P1-S128 INTERPRETATION (blocking on the monitor thread): one first placement makes, on the monitor's thread, one quote
  read (LIM L256) and up to two order placements (LIM L382-391, L466-474) or one (CO L200-208), plus cancel calls on a
  persist failure (section 5), each of which may wait on the adapter's rate limiter (A04's); the monitor's poll cycle
  does not advance meanwhile (P1-S023). UNKNOWN / NOT ESTABLISHED: the durations (A10 AL-10 stays UNKNOWN).
  Check (P1 CHECK A): CONFIRMED — INTERPRETATION correctly labelled; LIM L256, L382-391, L466-474; CO L200-208; UNKNOWN kept.
- P1-S157 FACT (other subscribers of the same events): `EventBus.publish` first submits the asynchronous subscribers to
  their executors and then calls the synchronous ones in registration order (core/events.py L298, L317-336).
  OrderManager subscribes synchronously to OrderStatusChanged (OM L143-144) and is constructed with the bus before
  OrderPlacer (main.py L3046-3050, L3061), so on route (c)'s event OM's handler runs before OP's (OM's handler is A10's
  and, for exit legs, P4's FH-04). SlippageRecorder subscribes to OrderFilled with `async_dispatch=True`
  (orders/slippage_recorder.py L113; constructed at main.py L3095; P6's), so its work runs on its own executor thread,
  not on the monitor's.
  Check (P1 CHECK A): CONFIRMED — core/events.py L298 (registration order), L318-319 (async submit) before L325-336 (sync loop); OM L143-144; main.py L3046-3050 before L3061; orders/slippage_recorder.py L113; main.py L3095.

### 8.2 Restart and recovery (H31)

- P1-S129 FACT (what survives a restart): durable writes of the first protection are the orders rows (P1-S113),
  `trades.needs_tgt_retry` (P1-S089; the schema comment says it "Survives restart (read from DB each retry cycle)",
  core/schema.sql L193-197) and `trades.exits_verified` / `exits_verify_detail` (P1-S099); in memory only are the
  fill-map rows (OP L646) and the monitor's tracking (A04's). At restart the exit rows of the fill map are rebuilt from
  the orders rows by `rehydrate_fill_map`, and ENTRY rows are not (P1-S117; FH-37, P7's).
  Check (P1 CHECK A): CONFIRMED — core/schema.sql L193-197 (text at L197), L198; OP L646.
- P1-S130 FACT and INTERPRETATION (no recovery logic in P1's code): P1's methods contain no check, before placing, for
  exit orders that already exist at the broker or in the orders table (P1-S019, P1-S032, P1-S079), and no idempotency
  key other than the broker tag, which is the same 16-character trade-id prefix for every order of the trade (P1-S064).
  INTERPRETATION: a process stop after the adapter accepted an order and before its row was inserted (between LIM
  L382 / L466 and OP L3025, L3253 or L2600) leaves an order at the broker that no orders row, fill-map row or tracking
  records, and the restart sources of P7 (the orders rows) do not contain it; what later finds it is outside P1 (A12's
  reconciler; P7). UNKNOWN / NOT ESTABLISHED: whether such a stop occurred at runtime.
  Check (P1 CHECK A): CONFIRMED — No pre-placement existence check; tag P1-S064; LIM L382, L466; OP L3025, L3253, L2600; INTERPRETATION and UNKNOWN correctly labelled.

### 8.3 Errors (H32)

- P1-S131 FACT (the error catalogue of the first protection; "generic route" = OP L2909-2945: LTP test, then either the
  exit retry or CRITICAL + emergency exit + hard kill, never re-raised):

  | Source (file:line) | Raised | Caught / handled | Consequence |
  |---|---|---|---|
  | commit_to_used, record_entry_fill (OP L2117-2150 and the route (b)/(c) equivalents) | any | logged, swallowed (P1-S015, P1-S016) | protection proceeds |
  | target recalculation and its log (OP L2872-2894; CO route L3166-3188) | INTERPRETATION: only from operand types (P1-S034) | not caught | INTERPRETATION: leaves the protective method, the handler and `publish` (EventDispatchError, P1-S022) |
  | FEE routing (FEE L185-187) | ValueError for another protocol | n/a | unreachable: literal protocols (P1-S061) |
  | `_circuit_limits` (LIM L256-267) | any | DEBUG log, swallowed | unclamped, unchecked placement (P1-S083) |
  | clamp of the stop (LIM L324-345) | SLUnplaceableError | OP generic route (`_is_ltp_validation_error` returns False for it, OP L3341-3342) | emergency exit + hard kill |
  | `calc_sl_limit_price` (LIM L375-379; price_math.py L199-216) | ValueError (trigger <= 0; the side is always BUY or SELL, LIM L135-137) | outside LIM's `try`; OP generic route | emergency exit + hard kill |
  | SL `place_order` (LIM L381-408) | BrokerError and its subclasses (core/exceptions.py L158, L166, L180, L203, L215, L228, L243, L261, L301) | LIM: CRITICAL log, re-raise; OP generic route | LTP-type errors (OP L3344-3357) -> exit retry (P2's); others -> emergency exit + hard kill |
  | SL `place_order` | ValueError (zerodha_adapter.py L2090-2115); RateLimitAbortedError, a TradingSystemError raised by the limiter on shutdown (core/exceptions.py L284; broker/rate_limiter.py L236-244; the acquire at zerodha_adapter.py L622 is outside the adapter's `try` at L638) | not caught by LIM; OP generic route (not LTP-type, OP L3345, L3359) | emergency exit + hard kill |
  | empty SL id (LIM L410-414) | OrderRejectedError | OP generic route | as above |
  | TGT `place_order` (LIM L465-502) | BrokerError, or an empty id | converted to the SL-only result (P1-S077) | `_persist_sl_only_protected` (section 4.1) |
  | TGT `place_order` | non-BrokerError (ValueError, RateLimitAbortedError) | not caught by LIM; OP generic route | the accepted SL is unknown to OP (P1-S037) |
  | CO TGT `place_order` (CO L199-235) | BrokerError (logged, re-raised), other exceptions, empty id (OrderRejectedError) | OP L3202-3220 | CRITICAL + hard kill; no retry, no emergency exit (P1-S051) |
  | handlers of the generic route: `_add_to_exit_retry`, `_emergency_market_exit`, `_fire_hard_kill_for_unprotected_position` (P2's) | whatever they let out | raised inside OP's `except`, which has no enclosing `try` | would leave the protective method; `_emergency_market_exit` makes calls outside its own `try` blocks (OP L3879, L3886-3888, L3901-3906), and an exception there would skip the hard kill at OP L2944 (P2's to establish, FH-29) |
  | `self._product_resolver.resolve` (OP L2584, L2994, L3235) | whatever the resolver raises (A04's) | not caught | leaves the method and the handler; accepted orders unrecorded and untracked, no hard kill |
  | `insert_orders_atomic` (OP L2600, L3025, L3253) | any (for example a duplicate `order_id`, core/schema.sql L316) | persist-failure routes | cancel + hard kill (P1-S042, P1-S088); INTERPRETATION: TypeError on the CO route (P1-S055) |
  | fill map + `track` (OP L3048-3102, L3275-3306, L2632-2658) | any | CRITICAL; hard kill on the full and CO routes only | rows not cleaned up (P1-S044, P1-S056, P1-S090) |
  | `mark_needs_tgt_retry` (OP L2619-2629) | any | WARNING, continue | no retry flag (P1-S089) |
  | `record_exits_verification` (OP L2547, L2970, L4348) | any | swallowed silently (OP L2551-2552, L2973-2974) or ERROR (OP L4349-4353) | verdict column unchanged |
  | after-check read (OP L4248-4255); alert send (OP L4370-4385) | any | ERROR, return / ERROR | no verdict / no alert |
  | `cancel_order` per id (OP L4607-4635) | any | CRITICAL, next id | no confirmation (P1-S107) |
  | hard-kill call (OP L3795-3815; P2's helper) | any from hard_kill | logged (OP L3810-3815) | the kill's outcome is A13's |
  (corrected at check: P1 CHECK A, P1-S131)
  Check (P1 CHECK A): CORRECTED — Label of two cells only. The FACT table carries two consequences that rest on interpreter semantics: "TypeError on the CO route (P1-S055)" (insert row) and "only from operand types ... leaves ... (EventDispatchError)" (recalculation row); both are INTERPRETATION (the draft itself so labels them at P1-S034, P1-S022). Every source line and handler is right, including core/exceptions.py L158, L166, L180, L203, L215, L228, L243, L261, L301 (all BrokerError subclasses, InvalidTransitionError at L301 included), L284 (RateLimitAbortedError, a TradingSystemError); rate_limiter L236-244; adapter L622 outside the `try` at L638; OP L3341-3342, L3344-3359.
  Draft wording (rows 2, 15):
  > | target recalculation and its log (OP L2872-2894; CO route L3166-3188) | only from operand types (P1-S034) | not caught | leaves the protective method, the handler and `publish` (EventDispatchError, P1-S022) |
  > | `insert_orders_atomic` (OP L2600, L3025, L3253) | any (for example a duplicate `order_id`, core/schema.sql L316) | persist-failure routes | cancel + hard kill (P1-S042, P1-S088); TypeError on the CO route (P1-S055) |

- P1-S137 FACT (the escalation order at P1's call sites): P1's methods hold 10 of the 13 calls of
  `_fire_hard_kill_for_unprotected_position` (OP L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305;
  the others, OP L3626, L3647, L3702, are P2's). Only the call at OP L2944 is preceded by `_emergency_market_exit`
  (OP L2940-2943); the other nine fire the hard kill with no emergency exit of P1's own. The helper's docstring says
  "callers now run _emergency_market_exit BEFORE this, so at kill time the position is normally already flat"
  (OP L3788-3793; intent source). What the hard kill does with the position is A13's (FH-26 is P2's for the helper).
  Check (P1 CHECK A): CONFIRMED — Thirteen calls (OP L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305; P2's L3626, L3647, L3702); only L2944 follows `_emergency_market_exit` (L2940-2943); docstring OP L3788-3793.
- P1-M02 FACT and INTERPRETATION (route (c)'s exception path; A1, H32; L1-098's "where such an exception goes";
  affects P1-S149). FACT: `_safe_transition` publishes OrderStatusChanged inside a `try` (broker/order_monitor.py
  L1311-1342; comment L1309-1310: a failure "is logged but does not reverse the transition (OSM is authoritative)")
  whose `except Exception` logs ERROR "order_monitor.status_changed_publish_failed" with internal_order_id, to_state and
  error, and does not re-raise (L1343-1349); every route (c) publisher (L564, L840, L1064, L1113, L1123, L1198) goes
  through it. OP's route (c) pops the row before the protective call (OP L1943-1944) and wraps nothing (P1-S022).
  Before EventDispatchError (core/events.py L338-345), the bus logs its own ERROR for each failed subscriber
  (core/events.py L329-335). INTERPRETATION: an exception leaving a route (c) protective call (P1-S148) is logged by
  the bus at ERROR, becomes EventDispatchError in `EventBus.publish` and ends in the monitor's ERROR log: two ERROR
  lines, no re-raise; the transition stands, the event is not re-published for that order, and no second protective
  attempt follows. P1-S149 gives the consequence for OrderFilled and OrderPartiallyTerminated only; P1-S002 cites
  L1343-1349 for the log, not for this consequence.
  (added at check: P1 CHECK section B)
  (corrected at E4: Round 2 record, section 4, M02)
  Resolution (Round 2 record, section 4, M02): ADOPTED, with a precision: before EventDispatchError (core/events.py
  L338-345) the bus logs its own ERROR for each failed subscriber (L329-335); the monitor then logs
  "order_monitor.status_changed_publish_failed" (monitor L1343-1349). Two ERROR lines, no re-raise.
  Check wording (INTERPRETATION sentence):
  > INTERPRETATION: an exception leaving a route (c) protective call (P1-S148) becomes EventDispatchError in
  > `EventBus.publish` and ends in that ERROR log; the transition stands, the event is not re-published for that order,
  > and no second protective attempt follows.

### 8.4 Precision, tick size and invalid values (C11)

- P1-S132 FACT (tick): P1's code itself rounds no price to the instrument's tick. The target from `calc_tgt_price` is
  unrounded (orders/price_math.py L113-116); the stop trigger is `fill_entry.sl_price` as received: the clamp snaps the
  band edges (price_math.py L343-345, L349-351), a stop already inside the band is returned unchanged, unsnapped
  (price_math.py L341-353), and only a stop moved to an edge carries the edge's snap to `DEFAULT_TICK` 0.05, not the
  instrument's tick (P1-S074); the SL limit is rounded by
  `calc_sl_limit_price` to 0.05, directionally (price_math.py L208-213; LIM passes no tick, P1-S075). The adapter snaps
  price and trigger to the instrument tick (fallback 0.05) after its validation and before submission
  (broker/zerodha_adapter.py L560-569, L1383-1463; A04's), which OP's comment names "the sole snap point" (OP L928-931).
  The orders rows store the pre-snap values (P1-S100).
  (corrected at check: P1 CHECK A, P1-S132)
  Check (P1 CHECK A): CORRECTED — FACT: "snapped only when the clamp runs" is wrong. The clamp snaps the band edges (pm L343-345, L349-351); a stop already inside the band is returned unchanged, unsnapped (pm L341-353); only a stop moved to an edge carries the edge's 0.05 snap. The rest is right: pm L113-116, L208-213; adapter L560-569, L1383-1463; OP comment L928-931 ("the sole snap point").
  Draft wording:
  > - P1-S132 FACT (tick): P1's code itself rounds no price to the instrument's tick. The target from `calc_tgt_price` is
  > unrounded (orders/price_math.py L113-116); the stop trigger is `fill_entry.sl_price` as received, snapped only when
  > the clamp runs, and then to `DEFAULT_TICK` 0.05, not the instrument's tick (P1-S074); the SL limit is rounded by
  > `calc_sl_limit_price` to 0.05, directionally (price_math.py L208-213; LIM passes no tick, P1-S075). The adapter snaps
  > price and trigger to the instrument tick (fallback 0.05) after its validation and before submission
  > (broker/zerodha_adapter.py L560-569, L1383-1463; A04's), which OP's comment names "the sole snap point" (OP L928-931).
  > The orders rows store the pre-snap values (P1-S100).
- P1-S133 FACT (quantity): the adapter requires `isinstance(qty, int)` and qty > 0 (broker/zerodha_adapter.py
  L2097-2100). Route (a) passes `int(event.filled_qty)`; routes (b) and (c) pass the event's value unconverted
  (P1-S008), annotated `int` in the event dataclasses (core/events.py L111-133, L196-223), which Python does not
  enforce; the value is the monitor's `entry.filled_qty` (A04's). INTERPRETATION: a non-int value there would make the
  adapter raise ValueError at the SL, before any order is placed, and the generic route would follow (P1-S131).
  Check (P1 CHECK A): CONFIRMED — adapter L2097-2100; core/events.py L111-133, L196-223; INTERPRETATION labelled.
- P1-S134 FACT (prices): the adapter requires price > 0 for LIMIT and SL orders and trigger > 0 for SL orders
  (broker/zerodha_adapter.py L2106-2115). P1's code checks neither the stop, nor the SL limit, nor the target before the
  call (P1-S032, P1-S075, P1-S079); the clamp rejects a non-positive price only when band data exists
  (price_math.py L335-339; LIM L323). Consequences proved above: a 0.0 fill price (P1-S081, AL-08); a non-positive stop
  (`calc_sl_limit_price` ValueError or SLUnplaceableError, P1-S131); a non-positive target (SL-only result with band
  data, else the adapter's ValueError after the SL was accepted, P1-S037).
  Check (P1 CHECK A): CONFIRMED — adapter L2106-2115; pm L335-339; LIM L323.
- P1-S135 FACT and INTERPRETATION (R-15 at P1's call site): `calc_sl_limit_price`'s docstring says the limit is "Always
  > 0 for a positive trigger" (price_math.py L188-190); R-15 (A09 PD-04) records that this fails for a SELL trigger
  below about 0.0503 at the default offset and tick (A09's finding, not re-audited). At LIM L375-379 the returned limit
  is not tested (P1-S075) and goes to the adapter as the SL price; the adapter's check raises ValueError for a price
  <= 0 (broker/zerodha_adapter.py L2106-2109) before any order is placed; LIM does not catch it and OP takes the generic
  route (CRITICAL, emergency exit, hard kill; P1-S036). INTERPRETATION: on P1's route that case yields no protective
  order, not a stop with a zero limit. UNKNOWN / NOT ESTABLISHED: whether such a trigger reached this code at runtime.
  Check (P1 CHECK A): CONFIRMED — pm L188-190; LIM L375-379; adapter L2106-2109; R-15 cited, not re-audited; labels right.
- P1-S136 FACT (side and direction values): the exit side is derived from the entry side in six places of P1's
  methods with the same rule, "SELL" for "BUY", else "BUY" (OP L2585, L2995, L3236, L3273; LIM L135-137; CO L61-62);
  on P1's first-placement path the rule also appears in FEE's DELIVERY branch (FEE L152; P5's), and elsewhere in OP at
  L1574, L2705, L3665, L3875 and L4656 (A10's and P2's); so an empty or
  lower-case side yields "BUY"; the direction used by `calc_tgt_price` treats any value other than LONG or BUY as SHORT
  (price_math.py L79-82). INTERPRETATION: the code-defined sources set side to BUY or SELL and direction to LONG or
  SHORT at place() (FH-38; P1-S034), so these fall-throughs are not reached on the committed path; no check guards them.
  (corrected at check: P1 CHECK A, P1-S136)
  Check (P1 CHECK A): CORRECTED — FACT, the count: on P1's first-placement path the rule also appears in FEE's DELIVERY branch (FEE L152; P5's), and elsewhere in OP at L1574, L2705, L3665, L3875 and L4656 (A10's and P2's). "Six places" holds only for P1's OP methods (L2585, L2995, L3236, L3273) plus LIM L135-137 and CO L61-62. pm L79-82 and the INTERPRETATION are right.
  Draft wording:
  > - P1-S136 FACT (side and direction values): the exit side is derived from the entry side in six places with the same
  > rule, "SELL" for "BUY", else "BUY" (OP L2585, L2995, L3236, L3273; LIM L135-137; CO L61-62), so an empty or
  > lower-case side yields "BUY"; the direction used by `calc_tgt_price` treats any value other than LONG or BUY as SHORT
  > (price_math.py L79-82). INTERPRETATION: the code-defined sources set side to BUY or SELL and direction to LONG or
  > SHORT at place() (FH-38; P1-S034), so these fall-throughs are not reached on the committed path; no check guards them.

## 9. The cited-only rows FH-36 and FH-38 (pointers; any fact relied on, proved)

- P1-S138 FACT (FH-36, P1's calls; pointers): `calc_tgt_price` at OP L2872-2879 (P1-S033) and OP L3166-3173
  (P1-S049); `_resolve_fill_rr` at OP L2877 and L3171 (P1-S033); `clamp_exit_into_band` at LIM L324-327 (P1-S072) and
  LIM L346-349 (P1-S073). For each, the inputs, the returned value and its use are recorded at those statements;
  A10's caller-side record is A10 STUDY 5.9 and A10 AL-20, not repeated; A09's formulas are not re-audited. Facts
  relied on, proved from the cited lines: `calc_tgt_price` has no raise and no rounding (orders/price_math.py
  L100-116; P1-S034, P1-S132); the clamp's placeability, band, side-check and raise facts (price_math.py L331-373;
  P1-S074); `_resolve_fill_rr`'s fallback (OP L4153-4178; P1-S033). The other FH-36 calls (LIM L560; OP L2715, L3565;
  `_resolve_fill_rr` at OP L2720, L3570) are P2's. (lead: A10 STUDY 5.9, AL-20, P5-S013)
  (corrected at check: P1 CHECK A, P1-S138)
  Check (P1 CHECK A): CORRECTED — FACT, one range: the clamp's side check is pm L358-373 (comments L356-357), outside the cited "pm L331-357"; the cited facts span pm L331-373. The call sites (OP L2872-2879, L3166-3173, L2877, L3171; LIM L324-327, L346-349) and the P2 calls (LIM L560; OP L2715, L3565; `_resolve_fill_rr` at L2720, L3570) are right and match ledger FH-36. (OP L4389, `_compute_tgt`, is place()'s own target, not an FH-36 carve-out call.)
  Draft wording:
  > - P1-S138 FACT (FH-36, P1's calls; pointers): `calc_tgt_price` at OP L2872-2879 (P1-S033) and OP L3166-3173
  > (P1-S049); `_resolve_fill_rr` at OP L2877 and L3171 (P1-S033); `clamp_exit_into_band` at LIM L324-327 (P1-S072) and
  > LIM L346-349 (P1-S073). For each, the inputs, the returned value and its use are recorded at those statements;
  > A10's caller-side record is A10 STUDY 5.9 and A10 AL-20, not repeated; A09's formulas are not re-audited. Facts
  > relied on, proved from the cited lines: `calc_tgt_price` has no raise and no rounding (orders/price_math.py
  > L100-116; P1-S034, P1-S132); the clamp's placeability, band, side-check and raise facts (price_math.py L331-357;
  > P1-S074); `_resolve_fill_rr`'s fallback (OP L4153-4178; P1-S033). The other FH-36 calls (LIM L560; OP L2715, L3565;
  > `_resolve_fill_rr` at OP L2720, L3570) are P2's. (lead: A10 STUDY 5.9, AL-20, P5-S013)
- P1-S139 FACT (FH-38, the fact relied on for A3 and B5: the entry protocols return empty SL and TGT ids): place()
  obtains its EntryResult from `self._engine.execute(...)` (OP L1345); FEE.execute returns the selected protocol's
  result unchanged (FEE L114); `LIM.execute` has one return, `EntryResult(success=True, entry_broker_order_id=...,
  sl_broker_order_id="", tgt_broker_order_id="", entry_internal_id=..., sl_internal_id="", tgt_internal_id="",
  order_protocol="LIMIT_TRIPLE")` (LIM L239-248; comments "deferred to place_exits()"), and `CO.execute` has one,
  with the same empty SL and TGT fields and `order_protocol="CO_PLUS_TGT"` (CO L156-165; its other exits raise,
  CO L134-142). (lead: A10 P2-S008, P2-S030, P2-S042)
  Check (P1 CHECK A): CONFIRMED — OP L1345; FEE L114; LIM L239-248; CO L156-165, L134-142.
- P1-S140 FACT (FH-38, consequence in place() and `_persist_entry_orders`): place()'s SL block runs only when
  `result.order_protocol != "CO_PLUS_TGT" and result.sl_internal_id and result.sl_broker_order_id` (OP L1624-1628;
  block to L1650) and its TGT block only when `result.tgt_internal_id and result.tgt_broker_order_id` (OP L1653; block
  to L1675); with the empty ids of P1-S139 neither runs, so place() registers only the ENTRY row and tracking
  (OP L1589-1621). `_persist_entry_orders` (OP L4637-4706) adds an SL spec only `if result.sl_broker_order_id`
  (OP L4680) and a TGT spec only `if result.tgt_broker_order_id` (OP L4692), so it persists only the ENTRY row; its
  comment says "normally empty here; kept for safety" (OP L4677-4679). The range "OP L4677-L4701" of the ledger and the
  A10 sweep note is the SL and TGT blocks inside that method (OP L4677-4701), not the whole method. INTERPRETATION:
  a trade's first protective SL and TGT orders are placed by the fill-time code of sections 3 and 4 (or, for DELIVERY,
  by P5's GTT branch), never at entry (later re-placements are P2's); the only stop placed at entry is the CO bracket
  (P1-S141). (lead: A10 P2-S060, P2-S063, P2-S064, P2-S086)
  Check (P1 CHECK A): CONFIRMED — OP L1623-1650 (condition L1624-1628), L1652-1675 (condition L1653); `_persist_entry_orders` OP L4637-4706, SL spec `if` L4680, TGT spec `if` L4692, comment L4677-4679; matches ledger Rev2 FH-38.
- P1-S141 FACT (FH-38, CO.execute's bracket; relied on in P1-S049): the CO entry order is placed with
  `order_type="SL"`, `trigger_price=sl_price` (comment "built-in SL bracket") and `variety="co"` (CO L123-133); a
  BrokerError is re-raised (CO L134-135) and an empty id raises OrderRejectedError (CO L137-142). Its later
  modification is P3's. (lead: A10 P2-S027, P2-S032)
  Check (P1 CHECK A): CONFIRMED — CO L123-133, L134-135, L137-142.
- P1-S142 FACT (FH-38, the ENTRY row the receipt depends on; relied on in P1-S012 and P1-S024): place() builds the
  ENTRY `_FillEntry` (OP L1589-1607) and inserts it under the lock before `order_monitor.track` (OP L1609-1620); its
  failure cleanup (OP L1676-1731) is A10's. The "ORDER PLACED" alert follows at OP L1742-1763 (P1-S024). No other
  FH-38 fact is relied on.
  Check (P1 CHECK A): CONFIRMED — OP L1589-1607, L1609-1620, L1676-1731, L1742-1763. Note: place() facts outside FH-38's range (ledger L3: OP L1563-1731), such as OP L961, L964, L1005, L1014, L1064-1070, L1449 and the alert L1742-1763, are cited as A10's where used (P1-S012, P1-S015, P1-S024, P1-S033, P1-S034, P1-S114).

## 10. Inherited items and M1 records (ID -> statements)

Each item's ID, owner, classification, status and treatment are copied unchanged from the ledger (Revision 3, table
L1 and section 7, including the ledger's own truncation marks); nothing is reclassified. The answers give P1's side
only. (Assembly note: the writer copied Revision 1; Revision 3 gives the same values for these items except L1-093's
Classification, Status and Treatment, which are replaced by Revision 3's: P1 CHECK section C; Round 2 record,
section 5. Draft wording: "copied unchanged from the ledger (Revision 1, table L1 and section 7, including the
ledger's own truncation marks)".)

### 10.1 Primary items (7)

**L1-091 A10 AS-01** (ledger L1-091). Owner: "A10 (the selection, OP L961, and the absent reader); A02 (the field's
definition, A02 T-14 unchanged); A07 (the field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the
adapter, OA-22 unchanged); A11 (the sma…". Classification: "ISSUE. FACT (the wiring and the absent reader); HISTORICAL
(the sources); INTERPRETATION (no effect of the strategy field). Basis: the sources confli…". Status: "OPEN QUESTION".
Treatment: "A10 batch 4, item 1, T3: treatment OPEN (Open Issues Register A10-17); its finalised Phase 2 consideration
carried forw…". Question [P1, P3]: under which conditions does the registration reach SmartTgtManager.register_trade,
and what does the manager then do?
- P1-S143 FACT (answer, P1 side): the registration is reached only on route (a), after the protective call and
  whatever its outcome (P1-S025, P1-S030), when all three conditions hold: `fill_entry.order_protocol == "CO_PLUS_TGT"`,
  a manager and a config wired (OP L2204-2208; P1-S028). main.py wires both (main.py L3071-3072), but every
  `order_protocol` is "LIMIT_TRIPLE" on the committed wiring (P1-S012), so the call is not reached; the key
  `smart_tgt.enabled` plays no part (P1-S123, P1-S124). As written, the call passes trade_id, symbol, the instrument
  token (0 on a cache miss), direction, the unconverted fill price, `sl_initial` from the trades row, the filled qty and
  the config's `trigger_pct` and `step_pct`, and any failure is logged CRITICAL and not re-raised (P1-S029). What the
  manager then does is P3's (orders/smart_tgt_manager.py L237 onwards). Statements: P1-S012, P1-S025, P1-S028, P1-S029,
  P1-S030, P1-S120, P1-S123, P1-S124.
  Check (P1 CHECK A): CONFIRMED — OP L2204-2208, L2209-2240; main.py L3071-3072; smart_tgt_manager.py L237. Note: "`smart_tgt.enabled` plays no part" holds for the registration; the key is read for the ORDER PLACED alert's smart-target line (P1-S123 and P1-S124 corrected; P1-M03).
  Resolution (Round 2 record, section 2 (F-1)): the statement stands as written; the check's note above is added as
  the checker gives it ("plays no part" holds for the registration; the key's readers: P1-S123, P1-S124, P1-M03).

**L1-092 A10 AS-09** (ledger L1-092). Owner: "A10 (the placer's holdings, comment and cancel arguments); A04 (the
cancel's default, OA-22 unchanged; the injection contract, CS-11 unchanged).". Classification: "ISSUE (minor, with a
latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): two routes to one adapter, one through private attributes,
against the…". Status: "OPEN QUESTION". Treatment: "A10 batch 6, item 3, T3: treatment OPEN (Open Issues Register
A10-30); its finalised Phase 2 consideration carried forw…". Question [P1, P4]: how do the exit-side cancels reach the
adapter (`_cancel_oco_siblings` passing a variety, OP L4531; the one-argument `_cancel_broker_orders` call at
OP L3267), and what happens at that call?
- P1-S144 FACT and INTERPRETATION (answer, P1 side): P1's cancels go through `_cancel_broker_orders` only (P1-S108,
  P1-S110), which
  reaches the adapter through the engine's private protocol attributes, not the injected `self._adapter` (P1-S104), and
  calls `cancel_order(bid)` with the adapter's default variety "regular", the variety of the orders P1 places
  (P1-S105, P1-S106); it reports no outcome and writes nothing (P1-S107). At OP L3267 the call passes one argument to a
  method that requires `reason` (FACT). INTERPRETATION (Python binding semantics): the call cannot bind the required
  `reason`, so if executed it raises TypeError before any cancel, inside an `except` block with no
  enclosing `try`: the TGT placed at the broker is not cancelled, the hard kill at OP L3268 is skipped, and the
  exception leaves `_place_co_tgt_exit` into the handler and the publisher (P1-S055: the KNOWN DEFECT (provisional)
  label is not supported, condition (c) fails; latent: the CO route is not reached while every entry is LIMIT_TRIPLE,
  P1-S012). `_cancel_oco_siblings`
  (OP L4531, with a variety) is P4's. Statements: P1-S042, P1-S055, P1-S088, P1-S103 to P1-S110.
  (corrected at check: P1 CHECK A, P1-S144)
  Check (P1 CHECK A): CORRECTED — Label. The KNOWN DEFECT (provisional) label it repeats is not supported (condition (c) fails; P1-S055), and "raises TypeError ... the TGT placed at the broker is not cancelled, the hard kill at OP L3268 is skipped, and the exception leaves ..." is INTERPRETATION (Python binding semantics), not FACT. The cancel facts (P1-S104 to P1-S107; OP L4531 with a variety, P4's) are right.
  Draft wording:
  > - P1-S144 FACT (answer, P1 side): P1's cancels go through `_cancel_broker_orders` only (P1-S108, P1-S110), which
  > reaches the adapter through the engine's private protocol attributes, not the injected `self._adapter` (P1-S104), and
  > calls `cancel_order(bid)` with the adapter's default variety "regular", the variety of the orders P1 places
  > (P1-S105, P1-S106); it reports no outcome and writes nothing (P1-S107). At OP L3267 the one-argument call cannot
  > bind the required `reason`, so if executed it raises TypeError before any cancel, inside an `except` block with no
  > enclosing `try`: the TGT placed at the broker is not cancelled, the hard kill at OP L3268 is skipped, and the
  > exception leaves `_place_co_tgt_exit` into the handler and the publisher (P1-S055, labelled KNOWN DEFECT
  > (provisional), latent: the CO route is not reached while every entry is LIMIT_TRIPLE, P1-S012). `_cancel_oco_siblings`
  > (OP L4531, with a variety) is P4's. Statements: P1-S042, P1-S055, P1-S088, P1-S103 to P1-S110.

**L1-093 A10 AS-11** (ledger L1-093). Owner: "A10 (the body and the log); A14 (delivery); A11 (the protective orders and
the smart-target registration, unchanged).". Classification: "ISSUE (minor), with a MATCH part. FACT; HISTORICAL;
INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…". Status: "OPEN
QUESTION". Treatment: "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2
consideration carried forw…". (Copied as ledger Revision 3 gives them, the same as Revision 2.) (Fields corrected at
check: P1 CHECK section C, L1-093; corrected at E4: Round 2 record, section 5.) Question [P1]: when are the protective
orders actually placed relative to the "ORDER PLACED" alert's SL and TGT tick marks, and does any A11 alert report the
real protection state?

Draft wording of the three fields:

> Classification: "TGT: Rs <tgt_price> (tick)", "Smart TGT monitoring (…) (AUDIT line 1324)". Status: "minor, basis
> above. (AUDIT line 1328)". Treatment: "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH
> part: the alert's timing and title (sent at s…". (Copied as the ledger gives them; see the open point in section 12.)

- P1-S145 FACT and INTERPRETATION (answer): the alert is sent at the end of place(), after the entry order is placed
  and before any fill (P1-S024); the entry protocols return no SL or TGT id (P1-S139, P1-S140), so the protective orders
  are placed only later, in the fill handlers (P1-S004 to P1-S008, section 3); the tick marks come from place()'s
  planned values (P1-S024). Within P1's code no alert reports the protection actually placed on success: the methods
  of sections 3 and 4 make one notifier call, the after-check's "EXIT CHECK" alert, sent only on a mismatch and judged
  from the orders rows just written, not from the broker (P1-S098, P1-S100); the SL-only state and the failure routes
  produce CRITICAL log lines without a notifier call (P1-S045, P1-S085, P1-S091); route (b)'s PARTIAL FILL alert says
  "SL placed" whenever the protective call returns, whatever happened (P1-S021 as corrected); alerts from the emergency
  exit and the hard kill are P2's and A13's. The ORDER PLACED body's last line reads "Smart TGT monitoring: ACTIVE (FIXED
  mode)" whenever a manager, a config and `smart_tgt.enabled` are set (OP L1746-1750, L860-863, L868), as they are on
  the committed wiring (main.py L3071-3072; config/system_config.yaml L642), while the registration it announces is
  never reached for a LIMIT_TRIPLE trade (P1-S028); the text is A10's (A10 AS-11 part (iii)), the unreached
  registration is the A11 side (P1-M03).
  INTERPRETATION: on the committed wiring an operator receives the "ORDER PLACED" tick marks, and the smart-target
  monitoring line, before protection exists and, after the fill, route (b)'s PARTIAL FILL alert when the protective
  call returns (OP L1898-1912), and otherwise an alert only when the after-check finds a mismatch or a P2/A13 path
  alerts. Statements:
  P1-S021, P1-S024, P1-S028, P1-S045, P1-S085, P1-S091, P1-S098, P1-S100, P1-S102, P1-S139, P1-S140, P1-M03.
  (corrected at check: P1 CHECK A, P1-S145)
  (corrected at E4: Round 2 record, section 2 (F-1))
  Check (P1 CHECK A): CORRECTED — FACT and INTERPRETATION, two points. (1) The INTERPRETATION "after the fill, an alert only when the after-check finds a mismatch or a P2/A13 path alerts" omits route (b)'s PARTIAL FILL alert, which follows every route (b) protective call that returns (OP L1898-1912; P1-S021 as corrected). (2) The answer omits the ORDER PLACED body's smart-target line: "Smart TGT monitoring: ACTIVE (FIXED mode)" whenever a manager, a config and `smart_tgt.enabled` are set (OP L1746-1750, L860-863, L868), as they are at the committed wiring (main.py L3071-3072; config/system_config.yaml L642), while the registration it announces is never reached for a LIMIT_TRIPLE trade (P1-S028); A10 AS-11 part (iii) records the text (A10_AUDIT_2026-12-09.md L1325-1326); the A11-side fact is the unreached registration (P1-M03). The rest (P1-S024, P1-S098, P1-S100, P1-S139, P1-S140) is right.
  Resolution (Round 2 record, section 2 (F-1)): UPHELD: the INTERPRETATION gains route (b)'s PARTIAL FILL alert, sent
  when the protective call returns (OP L1898-1912; P1-S021 as corrected), and the ORDER PLACED body's line "Smart TGT
  monitoring: ACTIVE (FIXED mode)", shown whenever a manager, a config and enabled are set, as they are on the
  committed wiring, while the registration it announces is never reached for a LIMIT_TRIPLE trade (P1-S028). (Line
  added at final check, F-02.)
  Draft wording:
  > - P1-S145 FACT and INTERPRETATION (answer): the alert is sent at the end of place(), after the entry order is placed
  > and before any fill (P1-S024); the entry protocols return no SL or TGT id (P1-S139, P1-S140), so the protective orders
  > are placed only later, in the fill handlers (P1-S004 to P1-S008, section 3); the tick marks come from place()'s
  > planned values (P1-S024). Within P1's code no alert reports the protection actually placed on success: the methods
  > of sections 3 and 4 make one notifier call, the after-check's "EXIT CHECK" alert, sent only on a mismatch and judged
  > from the orders rows just written, not from the broker (P1-S098, P1-S100); the SL-only state and the failure routes
  > produce CRITICAL log lines without a notifier call (P1-S045, P1-S085, P1-S091); route (b)'s PARTIAL FILL alert says
  > "SL placed" whatever happened (P1-S021); alerts from the emergency exit and the hard kill are P2's and A13's.
  > INTERPRETATION: on the committed wiring an operator receives the "ORDER PLACED" tick marks before protection exists
  > and, after the fill, an alert only when the after-check finds a mismatch or a P2/A13 path alerts. Statements:
  > P1-S021, P1-S024, P1-S045, P1-S085, P1-S091, P1-S098, P1-S100, P1-S102, P1-S139, P1-S140.

**L1-095 A10 AL-08** (ledger L1-095). Owner: "A10 (the conversion and the absent check); A04 (the published figures, MO-12
unchanged); A09 (`commit_to_used`, `calc_tgt_price` with 0.0); A11 (the protective legs).". Classification: "ISSUE
(latent). FACT; HISTORICAL; INTERPRETATION. Basis: A10 accepts a price that FIX-013 and the schema describe as the actual
fill and, on the fall…". Status: "OPEN QUESTION". Treatment: "A10 batch 8, item 2, T3: treatment OPEN (Open Issues
Register A10-37); its finalised Phase 2 consideration carried forw…". Question [P1]: what does
LimitTripleProtocol.place_exits do when entry_fill is 0.0, and which protective prices result?
- P1-S146 FACT and INTERPRETATION (answer): 0.0 reaches the protective call on routes (b) and (c), and on route (a)
  only if the tracked expected price was 0.0 (P1-S010); no handler or protective method tests it (P1-S019, P1-S032).
  In `place_exits` 0.0 disables the clamp's side check for both legs (P1-S074, P1-S081); the stop keeps
  `fill_entry.sl_price` (clamped into the band when band data exists) and its limit follows from it (P1-S075, P1-S081).
  The target, recomputed in OP from 0.0, is the stop times the ratio for LONG and its negative for SHORT (P1-S081).
  INTERPRETATION: LONG: the target is sent unclamped without band data, or clamped down into the band, in which case
  the after-check treats the difference as clamp-explained and records `exits_verified = 1` with a note and no alert
  (P1-S097, P1-S098); SHORT: with band data the target is unplaceable and the SL-only route follows (section 4.1),
  without band data the adapter's ValueError leaves `place_exits` after the SL was accepted and OP runs the emergency
  exit and the hard kill while that SL may stand unrecorded (P1-S037). Statements: P1-S010, P1-S019, P1-S032, P1-S037,
  P1-S074, P1-S075, P1-S081, P1-S097, P1-S098.
  Check (P1 CHECK A): CONFIRMED — Labels right. "Clamped down into the band" is conditional as corrected at P1-S081; in that case the TGT mismatch is clamp-explained (`tgt_clamp_price` = `legs.tgt_price`, OP L3125, L4313-4321), `verified = 1`, no alert (OP L4326-4356).

**L1-097 A10 AL-15** (ledger L1-097). Owner: "MATCH (continuation as the docstring and the BL-4 comment state); failure
handling; owner A10 (the continuation); A09 (LR-05, FL-16, FL-07 unchanged: the ledger consequences); A04 (CG-02
unchanged; disposed as an A11 pointer unde…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and
UNKNOWN records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)". Question [P1, P2]: after a commit or record
failure the handler continues: does protective placement still run, and what protection is placed after a kill switch
fires?
- P1-S147 FACT and INTERPRETATION (answer, P1 side): yes; a `commit_to_used` or `record_entry_fill` exception is logged
  and swallowed and the protective call follows on all three routes (P1-S015, P1-S016). Neither the handlers nor the
  protective methods read the kill switch (P1-S016, P1-S019; the only kill-switch references in OP L2554-3330 are the
  docstring lines OP L2853 and L3150 and the hard-kill helper calls, P1-S137), and the adapter's `place_order` contains
  no kill-switch test (broker/zerodha_adapter.py L494-692). INTERPRETATION: after a kill switch fires (for example the
  hard kill that the comments at OP L1863 and L2129-2135 attribute to `commit_to_used`), P1's code places the same
  protection as otherwise (section 3); what the kill switch does to the position and to those orders is A13's. When
  `record_entry_fill` failed, the row keeps its earlier status, so an SL-only trade's retry flag is not selected by the
  retry query (P1-S089). P2's side (the failure handling) is P2's. Statements: P1-S015, P1-S016, P1-S019, P1-S089,
  P1-S137.
  Check (P1 CHECK A): CONFIRMED — OP L2853, L3150 name `kill_switch.hard_kill` in docstrings; the other mentions in OP L2554-3330 are comments or docstrings naming hard_kill (L2861, L2921, L2939, L3155) and the helper calls; no kill-switch read; adapter L494-692 has no kill-switch test; INTERPRETATION labelled.

**L1-098 A10 AL-18** (ledger L1-098). Owner: "MATCH (the handoff where and as OP-NS1 to NS3 state; the synchronous mode as
OP:690-691 states); flow and state, failure handling; owner A10 (the call sites); A11 (whether its methods raise; their
duration); A04 and A01 (the watc…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN
records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)". Question [P1]: can an exception leave
`_place_limit_triple_exits` or `_place_co_tgt_exit` into A10's handlers, and what work runs synchronously on the
publisher's thread?
- P1-S148 FACT (answer: exceptions): yes. From `_place_limit_triple_exits`: the target recalculation and its log before
  the `try` (only from operand types, P1-S034); exceptions raised by the helpers called inside its `except` (P2's, with
  `_emergency_market_exit`'s calls outside its own `try` blocks, P1-S131); `resolve` (OP L2994, P1-S041); and, through
  `_persist_sl_only_protected` (called outside any `try`), its `resolve` at OP L2584 (P1-S084, P1-S087). The
  after-check's read, record and alert are wrapped (P1-S093, P1-S098). From `_place_co_tgt_exit`: the recalculation
  (P1-S049), `resolve` at OP L3235 (P1-S054) and (INTERPRETATION, Python semantics; P1-S055) certainly when executed,
  the TypeError at OP L3267. No
  handler catches them (P1-S022).
  (corrected at check: P1 CHECK A, P1-S148)
  Check (P1 CHECK A): CORRECTED — Label of one clause: "certainly when executed, the TypeError at OP L3267" is INTERPRETATION (Python semantics; P1-S055), not FACT. The other exception sources are right (OP L2872-2894 before the `try` at L2896; L2994; L2962 outside any `try` -> L2584; L3166-3188; L3235; the wrapped after-check parts L4248-4255, L4346-4353, L4370-4385).
  Draft wording:
  > - P1-S148 FACT (answer: exceptions): yes. From `_place_limit_triple_exits`: the target recalculation and its log before
  > the `try` (only from operand types, P1-S034); exceptions raised by the helpers called inside its `except` (P2's, with
  > `_emergency_market_exit`'s calls outside its own `try` blocks, P1-S131); `resolve` (OP L2994, P1-S041); and, through
  > `_persist_sl_only_protected` (called outside any `try`), its `resolve` at OP L2584 (P1-S084, P1-S087). The
  > after-check's read, record and alert are wrapped (P1-S093, P1-S098). From `_place_co_tgt_exit`: the recalculation
  > (P1-S049), `resolve` at OP L3235 (P1-S054) and, certainly when executed, the TypeError at OP L3267 (P1-S055). No
  > handler catches them (P1-S022).
- P1-S149 FACT and INTERPRETATION (answer: where such an exception goes; A04's lines cited at the publish sites only):
  `EventBus.publish` logs it and raises EventDispatchError after the other subscribers (P1-S001). The OrderFilled and
  OrderPartiallyTerminated publish calls have no `try` around them (order_monitor L999-1012, L1037-1051), so the
  "order_monitor.complete" log and the `untrack` (L1014-1020), or the terminal transition (L1064), are skipped; the poll
  cycle catches the exception per order and logs it (order_monitor L623-631). INTERPRETATION: a re-published
  OrderPartiallyTerminated on a later poll finds no fill-map row, because the row was popped before the protective
  call (P1-S017 (v)), so no second protective placement follows from that re-publication; on route (a) the
  registrations do not run (P1-S022).
  Check (P1 CHECK A): CONFIRMED — monitor L999-1012, L1014-1020, L1037-1051, L1064, L623-631; INTERPRETATION right. Incomplete for route (c), whose publish sits inside `_safe_transition`'s `try` (monitor L1311-1342; except L1343-1349): see P1-M02.
- P1-S150 FACT (answer: synchronous work; durations UNKNOWN, A10 AL-10): on the publisher's thread, in order:
  commit_to_used and record_entry_fill (P1-S004 to P1-S006); the target recalculation; one quote read; the SL and TGT
  placements (or the CO TGT); the orders-row insert; the fill-map writes and `track` calls; the after-check's read and
  record (and alert on a mismatch); on failure routes, the cancels, the emergency exit and the hard kill (P2's, A13's);
  then, on route (a), the registrations (P1-S023, P1-S126 to P1-S128). Statements: P1-S001, P1-S017, P1-S022, P1-S023,
  P1-S034, P1-S041, P1-S049, P1-S054, P1-S055, P1-S084, P1-S087, P1-S093, P1-S098, P1-S126 to P1-S128, P1-S131.
  Check (P1 CHECK A): CONFIRMED — Sequence verified; the quote read is on the LIMIT_TRIPLE route only (CO makes none).

**L1-099 A10 AL-20** (ledger L1-099). Owner: "MATCH (A10's calls against A10's own texts: the fill-based target, the ratio
fallback, the fill as the gate reference, the fail-open precondition, `placeable` read everywhere); logic and calculation
(inputs and use), flow and sta…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN
records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)". Question [P1, P2]: with A10's caller-side facts cited
(A10 STUDY 5.9), what does the protective implementation do with the clamped prices and the "placeable" results?
- P1-S151 FACT (answer, P1 side; A09's formulas not re-audited): stop unplaceable -> SLUnplaceableError before any
  order, then OP's generic route (emergency exit, hard kill) (P1-S072, P1-S131); stop placeable -> the clamped price
  replaces the stop, becomes the SL trigger and the base of the SL limit (P1-S072, P1-S075); target unplaceable -> the
  SL-only result (P1-S073, P1-S077), persisted with a retry flag and verdict 0 (section 4.1); target placeable -> the
  clamped price replaces the target (P1-S073). The clamp flags travel in ExitLegsResult to the after-check as the clamp
  prices that can excuse a mismatch (P1-S082, P1-S092, P1-S097); the clamped prices are stored in the orders rows and
  given to `track` as expected prices (P1-S041, P1-S043), and are not written to the trades row (P1-S033, P1-S114).
  Without band data no clamp and no placeability check run (P1-S071, P1-S083); with a 0.0 fill the side check is
  skipped (P1-S081). The fill-based target and the ratio fallback: P1-S033, P1-S049, P1-S125. P2's calls (LIM L560;
  OP L2715, L3565) are P2's. Statements: P1-S033, P1-S041, P1-S043, P1-S049, P1-S071 to P1-S077, P1-S081 to P1-S083,
  P1-S092, P1-S097, P1-S114, P1-S125, P1-S131.
  Check (P1 CHECK A): CONFIRMED — LIM L324-367, L433-463; OP L2996-3018, L3049-3089, L3120-3126; FH-36 P2 calls LIM L560, OP L2715, L3565.

### 10.2 M1 records, P1's added side (4)

**R-15 A09 PD-04** (ledger section 7): "[record L947; AFR L1662] ISSUE (minor, latent). FACT; HISTORICAL;
INTERPRETATION. ISS | OPEN QUESTION"; "`calc_sl_limit_price`'s "Always > 0 for a positive trigger" fails for a SELL
trigger below about 0.0503 at the default offset and tick; its "Raises"…"; Owner text: "A09 (the helpers); A02 (the
loader's caps), A10, A11 and A12 (the callers), interface." P3 answers first.
- P1-S152 FACT (A11 side at P1's call site): LIM calls the helper with no tick (default 0.05) and the configured offset
  (P1-S075; key and cap 0 <= v < 0.10 at P1-S123), outside any `try`, and does not test the returned limit; a limit
  <= 0 makes the adapter raise ValueError before the SL is placed, and OP's generic route follows (P1-S135, P1-S131).
  The record keeps its topic, ID, owner, classification and status. Statements: P1-S075, P1-S123, P1-S131, P1-S135.
  Check (P1 CHECK A): CONFIRMED — LIM L375-379 (no tick passed; untested result); config cap core/config_loader.py L357-363; adapter L2106-2109.

**R-49 A09 PD-19** (ledger section 7): "[table L1156; not in AFR] MATCH (AUDIT table; not in AFR)"; "`calc_sl_price`,
`calc_tgt_price` and `calc_gtt_limit_price`: formulas and contracts (components of STUDY section 3.1)"; Owner text:
"MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (the GTT helper's "Raises" is
complete, unlike PD-04's and PD-05's). Owner A09; A10 and A11 (the callers, interface). The copies of t…". P5 answers
first; P1 cites the carve-out calls.
- P1-S153 FACT (A11 side, P1's calls): P1's code calls `calc_tgt_price` at OP L2872 and L3166 with the fill price, the
  stored stop and the resolved ratio, and uses the result as the target to place and to verify (P1-S033, P1-S049); the
  helper has no raise (P1-S034) and, with a 0.0 fill, yields the values of P1-S081. P1's files (OP, LIM, CO, FEE, OM)
  contain no call of `calc_sl_price` or `calc_gtt_limit_price` (grep). The record keeps its topic, ID, owner,
  classification and status. Statements: P1-S033, P1-S034, P1-S049, P1-S081, P1-S138.
  Check (P1 CHECK A): CONFIRMED — OP L2872, L3166; no `calc_sl_price` or `calc_gtt_limit_price` in OP, LIM, CO, FEE or OM (grep, no match).

**R-52 A10 AX-04** (ledger section 7): "[table L2095; not in AFR] MATCH (AUDIT table; not in AFR)"; "`smart_tgt.trigger_pct`
and `step_pct` read without a fallback (OP L2230-L2231; the A10-AP-04 remainder)"; Owner text: "MATCH (the consumer side
of the two keys). The `smart_tgt.enabled` half of A10-AP-04 is held by part AL (A10-AP-34; A02 K-28: AL-06 (ii)) and
AS-11 (iii); the liquidity and drift half by AE-12. Categories examined: inte…". P3 answers first.
- P1-S154 FACT (A11 side): the two keys are read as plain attributes with no fallback at OP L2230-2231 (P1-S029); the
  config model makes them required, with no code default, and validates 0 < v < 1; committed values 0.005 and 0.003;
  production values UNKNOWN / NOT ESTABLISHED (P1-S123); the read site is not reached on the committed wiring
  (P1-S028); `smart_tgt.enabled` is read at OP L1749 for the alert line and by
  ops_dashboard/backend/services/capacity.py L127, L304 for display, not by the registration gate (OP L2204-2208)
  (P1-S123, P1-S124). The record keeps its topic, ID, owner, classification and status. Statements: P1-S028, P1-S029,
  P1-S120, P1-S123, P1-S124.
  (corrected at check: P1 CHECK A, P1-S154)
  (corrected at E4: Round 2 record, section 2 (F-1))
  Check (P1 CHECK A): CORRECTED — FACT: "`smart_tgt.enabled` is read by no code" is wrong (OP L1749 for the alert line; ops_dashboard/backend/services/capacity.py L127, L304 for display); it is not read by the registration gate (OP L2204-2208). The rest is right (OP L2230-2231; core/config_loader.py L1688-1689, L1693-1701; config/system_config.yaml L643-644).
  Resolution (Round 2 record, section 2 (F-1)): UPHELD: "no code reads the key" is replaced by the readers given in
  P1-S123; what holds is that the registration gate does not test it. (Line added at final check, F-02.)
  Draft wording:
  > - P1-S154 FACT (A11 side): the two keys are read as plain attributes with no fallback at OP L2230-2231 (P1-S029); the
  > config model makes them required, with no code default, and validates 0 < v < 1; committed values 0.005 and 0.003;
  > production values UNKNOWN / NOT ESTABLISHED (P1-S123); the read site is not reached on the committed wiring
  > (P1-S028); `smart_tgt.enabled` is read by no code (P1-S123, P1-S124). The record keeps its topic, ID, owner,
  > classification and status. Statements: P1-S028, P1-S029, P1-S120, P1-S123, P1-S124.

**R-53 A10 AX-07** (ledger section 7): "[table L2098; not in AFR] MATCH (AUDIT table; not in AFR)"; "The placer's
`breakeven_manager` (A05 XC-06's A10 side)"; Owner text: "MATCH (A10 side of XC-06): the placer's reference stays
`None`, as the later "expected-absent" texts and the manager's own comment state; the guard's second unreachable
condition (`strategy_obj`, which `_FillEntry` cann…". P3 answers first.
- P1-S155 FACT (A11 side): `breakeven_manager` defaults to None and main.py passes none (P1-S121); the registration
  gate also requires a `strategy_obj` that `_FillEntry`'s `__slots__` cannot hold, so it cannot be met even with a
  manager wired (P1-S026); the call as written and its failure handling: P1-S027. The record keeps its topic, ID,
  owner, classification and status. Statements: P1-S026, P1-S027, P1-S121.
  Check (P1 CHECK A): CONFIRMED — OP L577, L622, L2174-2179, L498-503; main.py L3061-3087.

### 10.3 Direction questions for P1's code -> statements

- P1-S156 FACT (index): A1 (the handoff): P1-S001 to P1-S013. A2 (identity, status, guards): P1-S014 to P1-S019,
  P1-S026 to P1-S029. A3 (association with protective orders, receipt side): P1-S111 to P1-S117, P1-S139 to P1-S142.
  B5 (the trigger): P1-S004 to P1-S013, P1-S031 to P1-S035. B6 (construction and submission): section 3
  (P1-S031 to P1-S083), P1-S087. B7 (partial fills, missing, duplicate, rejected or cancelled legs at the first
  placement): P1-S007, P1-S011, P1-S018, P1-S037, P1-S044, P1-S077, P1-S079, P1-S094 to P1-S096, P1-S100, P1-S107 to
  P1-S109, P1-S116. B8 (proof of protection): P1-S084 to P1-S102. C11: P1-S132 to P1-S136 (with P1-S074, P1-S075,
  P1-S081). H29: P1-S118 to P1-S125. H30: P1-S023, P1-S047, P1-S126 to P1-S128, P1-S157. H31: P1-S117, P1-S129, P1-S130.
  H32: P1-S022, P1-S036, P1-S131, P1-S137. H33: section 12. H34: section 11.
  Check (P1 CHECK A): CONFIRMED — Index consistent with the statements.

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)

### 11.1 What static evidence cannot establish (H34)

- P1-S158 UNKNOWN / NOT ESTABLISHED (runtime facts needed and not available from the code; each stays UNKNOWN):
  (1) whether route (c) with `qty_filled > 0` occurred (P1-S007); (2) whether route (a) received a double delivery
  (P1-S018); (3) the duration of the synchronous work on the monitor thread (P1-S023, P1-S128; A10 AL-10 stays
  UNKNOWN); (4) whether a non-BrokerError from the target call left an accepted SL unrecorded (P1-S037); (5) whether a
  0.0 fill price reached the protective code (P1-S081, P1-S146); (6) whether any process outside the code watched the
  CRITICAL log lines (P1-S085); (7) whether protective orders recorded as placed were working at the broker, which the
  after-check cannot establish (P1-S100, P1-S102); (8) the production values of the keys read (P1-S123); (9) how often
  the R:R fallback was used (P1-S125); (10) whether a process stop left accepted orders unrecorded (P1-S130); (11)
  whether R-15's low-trigger case reached the code (P1-S135); (12) the runtime truth of the legacy documents' claims
  about the verdict column (P1-S101); (13) the prices actually submitted after the adapter's tick snap, which the
  orders rows do not hold (P1-S100, P1-S132; A04's); (14) what the broker did with each returned order id after
  `place_order` returned (accepted, rejected later, triggered; A04's contract, P1-S079).
  Check (P1 CHECK A): CONFIRMED — Each item correctly UNKNOWN / NOT ESTABLISHED. (Whether a route (c) placement ever ran at shutdown, P1-M01, would join the list.)

### 11.2 Points for the AUDIT (descriptive; no classification)

- P1-S159 OPEN QUESTION (points the AUDIT may examine; each with its statements):
  (a) intent texts against code on a target failure: LIM's OPL3 and `place_exits` docstring say raise; the code returns
  the SL-only result; OP's `_place_limit_triple_exits` docstring says a protocol raise means "NO SL" (P1-S080);
  (b) the CRITICAL "position has no protection" log and the emergency exit while an SL accepted by the same attempt
  may stand, unrecorded (P1-S036, P1-S037);
  (c) the SL-only verdict "SL standing; TGT retry queued" written whatever the helper did (P1-S091), and the CRITICAL
  level of a log whose detail says "NOT escalating" (P1-S085);
  (d) the after-check: it reads only the rows just written, from the same values; the docstring's "mirror what was
  sent to the broker" against the adapter's snap; `tgt_ok` set and never read; the literal tolerance (P1-S096,
  P1-S097, P1-S100); and the legacy documents' claims on the verdict (P1-S101);
  (e) failure routes that leave accepted orders unrecorded and uncancelled (resolver None, tracking failure) or
  fill-map rows without tracking, and the SL-only tracking failure without escalation (P1-S040, P1-S044, P1-S053,
  P1-S056, P1-S086, P1-S090, P1-S109, P1-S116);
  (f) the hard-kill helper: the "LIMIT_TRIPLE ... `_place_limit_triple_exits`" label at the CO calls (P1-S058) and its
  docstring's "callers now run _emergency_market_exit BEFORE this" against nine of P1's ten calls (P1-S137);
  (g) `_circuit_limits` failing at DEBUG, leaving the legs unclamped and unchecked (P1-S083);
  (h) the one-argument cancel call at OP L3267 (P1-S055; the KNOWN DEFECT (provisional) label is not supported,
  condition (c) fails; latent);
  (i) LIM catching only BrokerError around the adapter calls, so a ValueError or RateLimitAbortedError from the target
  call leaves after the SL was accepted (P1-S037, P1-S078, P1-S131);
  (j) configuration texts: `smart_tgt.enabled` described as a gate, read for the alert text (OP L1749) and the
  ops_dashboard display but not by the registration gate (P1-S124); the "mirrors"
  comment on `_TERMINAL_ORDER_STATUSES` (P1-S118); the frozen R:R column's "Read at fill by _place_*_exits" against
  the in-memory read (P1-S114);
  (k) docstring and class texts: CO's "tgt_order_type" field (P1-S067); ExitLegsResult's "both legs are present" not
  enforced (P1-S082); `_persist_sl_only_protected`'s "Does NOT ... HARD_KILL" beside its resolver-None hard kill
  (P1-S086); `_cancel_broker_orders`' "Never raises" beside the call that cannot bind (P1-S055, P1-S103);
  (l) the retry flag: written through a private attribute, its row count unread, and not selected by the retry query
  when the trade's status stayed non-OPEN after a record failure (P1-S089);
  (m) alert texts against the protective state: "ORDER PLACED" tick marks before protection exists, "SL placed" in the
  PARTIAL FILL alert whatever the outcome (P1-S021, P1-S024, P1-S145);
  (n) absent input checks before placement: fill price, stop side and sign, target sign, quantity type, existing
  exits (P1-S019, P1-S032, P1-S079, P1-S133, P1-S134, P1-S136);
  (o) a 0.0 fill on a LONG trade can be recorded `exits_verified = 1` with a clamp note (P1-S146);
  (p) after a restart an entry fill gets no first protection from OP because ENTRY rows are not rehydrated (P1-S117;
  P7's to establish);
  (q) the exit rows carry a literal protocol and no intent, from which the exit side derives product and intent
  (P1-S119; P4's consumer).
  (corrected at check: P1 CHECK A, P1-S159)
  (corrected at E4: Round 2 record, section 2 (F-1); section 3, P1-S055)
  Check (P1 CHECK A): CORRECTED — (h): the KNOWN DEFECT (provisional) label is not supported (P1-S055; condition (c) fails). (j): `smart_tgt.enabled` is read (OP L1749, alert text; ops_dashboard display), only not by the registration gate. The other points stand as descriptive OPEN QUESTION items, subject to the corrections at P1-S021, P1-S081, P1-S097 and P1-S100.
  Resolution (Round 2 record, section 2 (F-1); section 3, P1-S055): UPHELD: in (j), enabled is read (alert text;
  dashboard display), not by the registration gate; in (h), the label follows P1-S055 (condition (c) fails; no KNOWN
  DEFECT). (Line added at final check, F-02.)
  Draft wording:
  > - P1-S159 OPEN QUESTION (points the AUDIT may examine; each with its statements):
  > (a) intent texts against code on a target failure: LIM's OPL3 and `place_exits` docstring say raise; the code returns
  > the SL-only result; OP's `_place_limit_triple_exits` docstring says a protocol raise means "NO SL" (P1-S080);
  > (b) the CRITICAL "position has no protection" log and the emergency exit while an SL accepted by the same attempt
  > may stand, unrecorded (P1-S036, P1-S037);
  > (c) the SL-only verdict "SL standing; TGT retry queued" written whatever the helper did (P1-S091), and the CRITICAL
  > level of a log whose detail says "NOT escalating" (P1-S085);
  > (d) the after-check: it reads only the rows just written, from the same values; the docstring's "mirror what was
  > sent to the broker" against the adapter's snap; `tgt_ok` set and never read; the literal tolerance (P1-S096,
  > P1-S097, P1-S100); and the legacy documents' claims on the verdict (P1-S101);
  > (e) failure routes that leave accepted orders unrecorded and uncancelled (resolver None, tracking failure) or
  > fill-map rows without tracking, and the SL-only tracking failure without escalation (P1-S040, P1-S044, P1-S053,
  > P1-S056, P1-S086, P1-S090, P1-S109, P1-S116);
  > (f) the hard-kill helper: the "LIMIT_TRIPLE ... `_place_limit_triple_exits`" label at the CO calls (P1-S058) and its
  > docstring's "callers now run _emergency_market_exit BEFORE this" against nine of P1's ten calls (P1-S137);
  > (g) `_circuit_limits` failing at DEBUG, leaving the legs unclamped and unchecked (P1-S083);
  > (h) the one-argument cancel call at OP L3267 (P1-S055, KNOWN DEFECT (provisional), latent);
  > (i) LIM catching only BrokerError around the adapter calls, so a ValueError or RateLimitAbortedError from the target
  > call leaves after the SL was accepted (P1-S037, P1-S078, P1-S131);
  > (j) configuration texts: `smart_tgt.enabled` described as a gate that no code reads (P1-S124); the "mirrors"
  > comment on `_TERMINAL_ORDER_STATUSES` (P1-S118); the frozen R:R column's "Read at fill by _place_*_exits" against
  > the in-memory read (P1-S114);
  > (k) docstring and class texts: CO's "tgt_order_type" field (P1-S067); ExitLegsResult's "both legs are present" not
  > enforced (P1-S082); `_persist_sl_only_protected`'s "Does NOT ... HARD_KILL" beside its resolver-None hard kill
  > (P1-S086); `_cancel_broker_orders`' "Never raises" beside the call that cannot bind (P1-S055, P1-S103);
  > (l) the retry flag: written through a private attribute, its row count unread, and not selected by the retry query
  > when the trade's status stayed non-OPEN after a record failure (P1-S089);
  > (m) alert texts against the protective state: "ORDER PLACED" tick marks before protection exists, "SL placed" in the
  > PARTIAL FILL alert whatever the outcome (P1-S021, P1-S024, P1-S145);
  > (n) absent input checks before placement: fill price, stop side and sign, target sign, quantity type, existing
  > exits (P1-S019, P1-S032, P1-S079, P1-S133, P1-S134, P1-S136);
  > (o) a 0.0 fill on a LONG trade can be recorded `exits_verified = 1` with a clamp note (P1-S146);
  > (p) after a restart an entry fill gets no first protection from OP because ENTRY rows are not rehydrated (P1-S117;
  > P7's to establish);
  > (q) the exit rows carry a literal protocol and no intent, from which the exit side derives product and intent
  > (P1-S119; P4's consumer).

## 12. Boundary pointers met (A03, A04, A09, A10, A12, A13; P2 to P7 inside A11) and scope questions

### 12.1 Boundary pointers met (H33, P1's code)

- P1-S160 FACT (pointers to other topics; each crossing recorded at the call site only):

  | Topic | Where P1's code meets it | Statements |
  |---|---|---|
  | A01 (main.py wiring) | OrderPlacer, protocols, engine, SmartTgtManager, CncGttPlacer construction (main.py L2973-2988, L3014-3045, L3061-3088) | P1-S012, P1-S026, P1-S028, P1-S060, P1-S062, P1-S104, P1-S120 to P1-S123 |
  | A02 (configuration) | `capital.sl_limit_offset_pct`, `capital.emergency_exit_buffer_pct`, `smart_tgt.*`, `delivery_enabled` (definitions and validators in core/config_loader.py) | P1-S123, P1-S124 |
  | A03 (persistence) | the orders INSERT (OM L360-391), the trades UPDATEs (OM L282-287; core/state_store.py L1644-1656), the schema columns read or written (core/schema.sql L198, L238-239, L316-364), the store's `transaction()` | P1-S041, P1-S087, P1-S089, P1-S099, P1-S113, P1-S127 |
  | A04 (adapter, monitor) | `place_order` (contract broker/zerodha_adapter.py L494-545, validation L2090-2115, tick snap L560-569 and L1383-1463), `cancel_order` (L1021-1082), `get_quote` and Quote (L209-222, L1796-1797), PlacedOrder (L141-153); the monitor's publish sites and poll loop (order_monitor L508-513, L623-631, L989-1012, L1033-1064, L1319-1349) and `track` | P1-S002, P1-S003, P1-S065, P1-S076, P1-S083, P1-S100, P1-S105, P1-S106, P1-S112, P1-S132 to P1-S134, P1-S149 |
  | A05 (instruments) | the SmartTgt registration call reads `self._instrument_cache.get_by_symbol(symbol).instrument_token` (OP L2215-2221; cache wired by `set_instrument_cache`, OP L702-704, main.py L3088); the token-0 case is A05's (ledger L1-094 owner text "A05 (token 0, IN-02 unchanged)") | P1-S029 |
  | A09 (formulas, capital) | `calc_tgt_price`, `clamp_exit_into_band`, `calc_sl_limit_price`, `DEFAULT_TICK` (cited); `commit_to_used` (call only) | P1-S016, P1-S033, P1-S072 to P1-S075, P1-S081, P1-S135, P1-S138, P1-S152, P1-S153 |
  | A10 (entry side) | the handlers' call sites, place() and `_persist_entry_orders` (FH-38), `record_entry_fill`, `insert_orders_atomic` (helper cited), the cancel call at OP L4442; A10 records used as leads | P1-S004 to P1-S015, P1-S110, P1-S139 to P1-S142 |
  | A12 (reconciliation, session close) | the reconciler as the later finder of unrecorded or unprotected orders and as another writer of `needs_tgt_retry` (orders/order_reconciler.py L4461); the orders table's `reconciliation_status` | P1-S089, P1-S102, P1-S116, P1-S117, P1-S130 |
  | A13 (kill switch) | `_fire_hard_kill_for_unprotected_position` -> `kill_switch.hard_kill` (OP L3795-3815): the call and its consequence only | P1-S036, P1-S040, P1-S042, P1-S044, P1-S051, P1-S053, P1-S056, P1-S058, P1-S086, P1-S088, P1-S137, P1-S147 |
  | A14 (alert delivery; named in AS-11's owner text) | the notifier object wired at main.py L3078, used by the after-check's EXIT CHECK alert | P1-S098, P1-S145 |
  (corrected at check: P1 CHECK A, P1-S160)
  Check (P1 CHECK A): CORRECTED — FACT, one missing pointer: A05 (instruments). The SmartTgt registration call reads `self._instrument_cache.get_by_symbol(symbol).instrument_token` (OP L2215-2221; cache wired by `set_instrument_cache`, OP L702-704, main.py L3088; P1-S029), and the token-0 case is A05's (ledger L1-094 owner text "A05 (token 0, IN-02 unchanged)"). The other rows are right (PlacedOrder: decorator adapter L140, class L141-153).
  Draft wording: the table as drafted had no A05 row (the row above is added at assembly); every other row is
  unchanged.

- P1-S161 FACT (pointers inside A11): P2: the generic failure route's helpers (`_is_ltp_validation_error`,
  `_add_to_exit_retry`, `_emergency_market_exit`, `_fire_hard_kill_for_unprotected_position`,
  `_cancel_trade_resting_exits`), the TGT retry that consumes `needs_tgt_retry`, the after-check's third caller
  (OP L3763) and the cancels at OP L2753, L2776, L3698, L3856 (P1-S036, P1-S089, P1-S092, P1-S110, P1-S131); P3: what
  SmartTgtManager and BreakevenManager do with a registration, and the CO bracket's modification (P1-S029, P1-S068,
  P1-S143); P4: the exit-leg branches of the handlers, `_handle_exit_fill`, the product and intent derived from the exit
  rows' protocol, and `_cancel_oco_siblings` (P1-S112, P1-S119, P1-S144); P5: FEE's DELIVERY branch,
  `CncGttPlacer.place_for_fill` and `_finalize_cnc_gtt` (P1-S038, P1-S060, P1-S102); P6: SlippageRecorder's
  asynchronous OrderFilled subscription (P1-S157); P7: `rehydrate_fill_map` (FH-37) and the consolidation of C11 and H29
  to H34 (P1-S117, P1-S129, P1-S130).
  Check (P1 CHECK A): CONFIRMED — Pointers consistent with the plan's part allocation.
- P1-S162 FACT (a cross-pointer to another part's ledger item): L1-090 (A09 GA-02, [P2]) asks whether the TGT-retry
  flag writes can move a closed trade's `updated_at`. P1's first-protection writes that stamp `trades.updated_at` are
  `record_exits_verification` (OM L286; calls at OP L2547, L2970, L4348) and `mark_needs_tgt_retry`
  (core/state_store.py L1651, L1654; call at OP L2620), both without a status predicate (P1-S089, P1-S099); at the
  first placement the trade has just filled. The item stays P2's.
  Check (P1 CHECK A): CONFIRMED — Ledger Rev2 L1-090 question (L714) as stated; OM L282-287 (`updated_at` L286); core/state_store.py L1644-1654 (L1651, L1654); calls OP L2547, L2970, L4348, L2620.

### 12.2 Scope questions

- P1-S163 OPEN QUESTION (scope): none that requires expanding P1's study. Files outside the nine index files and the
  FH rows were read only at their call sites or to prove a single fact relied on: core/events.py, core/logger.py,
  core/exceptions.py, core/ids.py, core/constants.py, core/config_loader.py, core/state_store.py, core/schema.sql,
  broker/zerodha_adapter.py, broker/order_monitor.py, broker/rate_limiter.py, orders/price_math.py,
  orders/order_reconciler.py, orders/smart_tgt_manager.py, orders/breakeven_manager.py, orders/slippage_recorder.py,
  alerts/critical.py, scripts/alert_watcher.py, scripts/preflight/checks/state.py, reports/daily_trade_review.py,
  main.py and config/system_config.yaml (committed values only). The one candidate considered and not raised: whether
  CRITICAL log lines reach an operator; the code shows they do not become alerts (P1-S085), and anything outside the
  code is UNKNOWN (P1-S158 (6)).
  Check (P1 CHECK A): CONFIRMED — OPEN QUESTION (scope) properly framed; nothing requires expanding P1.

### 12.3 Open points for Claude (range and record notes; nothing here changes a record)

- P1-S164 FACT (notes for the lead):
  (1) FH-08's DELIVERY branch is given as "FEE L150 to L175" in the plan and brief; at the baseline the branch is
  FEE L146-177 (comment L146-150, code L151-177; the return closes at L177) (P1-S060).
  (2) FH-03 (P4's row) gives the route (c) exit-leg skip as "OP:1955-1966"; at the baseline that skip is OP L1948-1959,
  and OP L1961-1968 begin the zero-fill path (P1-S006, P1-S017).
  (3) The FH-38 range "OP._persist_entry_orders OP:4677-4701" is the SL and TGT blocks inside the method; the method
  spans OP L4637-4706 (P1-S140).
  (4) Ledger L1-093 (A10 AS-11): superseded by the ledger revision. Ledger Revision 2 (its revision note (1), the
  pipe-safe re-read), unchanged in Revision 3, gives L1-093 Classification "ISSUE (minor), with a MATCH part. FACT;
  HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…",
  Status "OPEN QUESTION" and Treatment "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its
  finalised Phase 2 consideration carried forw…", matching AFR L1874 and A10_AUDIT_2026-12-09.md L1326; section 10
  carries these values.
  (5) P1-S055: the KNOWN DEFECT (provisional) label is not supported (condition (c) fails); P1-S055 carries FACT and
  INTERPRETATION (latent): the call at OP L3267 cannot bind as written, but its route is unreachable on the committed
  wiring (P1-S012).
  (6) The ledger's FH-35 settings include `emergency_exit_buffer_pct`, which P1's own methods do not read (only
  `_emergency_market_exit`, OP L3905, P2's) (P1-S122).
  (corrected at check: P1 CHECK A, P1-S164)
  (corrected at E4: Round 2 record, section 3, S164; section 5)
  Check (P1 CHECK A): CORRECTED — Item (4) is superseded: ledger Rev2 (its revision note (1), the pipe-safe re-read) gives L1-093 Classification "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…", Status "OPEN QUESTION" and Treatment "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2 consideration carried forw…", matching AFR L1874 and A10_AUDIT_2026-12-09.md L1326 (section C). Items (1), (2), (3) and (6) are right, and (1) to (3) now match ledger Rev2's corrected L3 ranges; item (5): see P1-S055 (label not supported).
  Resolution (Round 2 record, section 3, S164; section 5): UPHELD: item (4) is resolved by ledger Revision 2; item (5)
  follows P1-S055. (Line added at final check, F-02.)
  Draft wording:
  > - P1-S164 FACT (notes for the lead):
  > (1) FH-08's DELIVERY branch is given as "FEE L150 to L175" in the plan and brief; at the baseline the branch is
  > FEE L146-177 (comment L146-150, code L151-177; the return closes at L177) (P1-S060).
  > (2) FH-03 (P4's row) gives the route (c) exit-leg skip as "OP:1955-1966"; at the baseline that skip is OP L1948-1959,
  > and OP L1961-1968 begin the zero-fill path (P1-S006, P1-S017).
  > (3) The FH-38 range "OP._persist_entry_orders OP:4677-4701" is the SL and TGT blocks inside the method; the method
  > spans OP L4637-4706 (P1-S140).
  > (4) Ledger L1-093 (A10 AS-11): its "Classification" field holds an alert-body fragment ("TGT: Rs <tgt_price>
  > (tick)", "Smart TGT monitoring (…) (AUDIT line 1324)"), its "Status" field "minor, basis above. (AUDIT line 1328)" and
  > its "Treatment" field the classification text; copied unchanged in section 10; the source is A10_AUDIT_2026-12-09.md
  > L1319-1329 per the ledger.
  > (5) P1-S055 carries the label KNOWN DEFECT (provisional) with "latent": the call at OP L3267 cannot bind as written,
  > but its route is unreachable on the committed wiring (P1-S012); the lead may prefer a different label.
  > (6) The ledger's FH-35 settings include `emergency_exit_buffer_pct`, which P1's own methods do not read (only
  > `_emergency_market_exit`, OP L3905, P2's) (P1-S122).
