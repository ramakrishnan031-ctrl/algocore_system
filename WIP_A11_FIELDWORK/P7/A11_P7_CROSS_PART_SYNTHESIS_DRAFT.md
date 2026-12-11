# A11 P7 — CROSS-PART SYNTHESIS (DRAFT)

Phase 1 topic A11 (position management, protection and trade exits), part P7, writer draft. Round 7.
Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only); algocore_system main at
1c164c94082b37d2eb473807416bcba953c5b878. Ledger: Revision 3 (inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt).
Map: P1 to P6 drafts and checks (leads only; every fact below proved again from the code; "map:" cites the lead).
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
No ISSUE or MATCH classification; no V2 proposal; no recommendation.

## 1. Inputs used and reachability of every A11 component at the committed configuration
STATUS: DONE (P7-S001 to P7-S008)

Conventions. Paths are relative to the legacy clone at 970aabf; abbreviations as BRIEF_P7 (OP, OM, FEE, LIM, CO, STM,
BEM, SBM, SEM, TRM, SR, ST, CG, CGM, ORC, ZA, MON, EV, SS, SYS, CL); also PM orders/price_math.py, KS
capital/kill_switch.py, LF data/live_feed.py. "git grep (D-07)" means a `git grep` over the baseline tree with the four
D-07 exclusions; "non-test" sets aside tests/ and ops_dashboard/tests/. "map: Pn-Sxxx" names the part statement that
led to a fact; the fact itself is proved from the cited code. Threads: "order-monitor" is the order monitor's poll
thread (MON L508-511); "main" the main thread; "live-feed-consumer" the feed's consumer thread (LF L142-147); EV calls
synchronous subscribers on the publisher's thread (EV L321-336).

### 1.1 Inputs used
- P7-S001 FACT (the map and its integrity). The twelve map files (P1 to P6 drafts and checks) and ledger Revision 3 were
  hashed at the start and each matched the expected value of the task (P7/A11_P7_WRITER_START_LOG.md, 14 lines, 14
  MATCH). The six checks' verdict totals, as each check's section E gives them: P1 164 statements, 134 CONFIRMED, 30
  CORRECTED, 4 MISSED (P1-M01 to P1-M04); P2 210, 194 CONFIRMED, 16 CORRECTED, 5 MISSED (P2-M01 to P2-M05); P3 118, 108
  CONFIRMED, 10 CORRECTED, 5 MISSED (P3-M01 to P3-M05); P4 193, 187 CONFIRMED, 6 CORRECTED, 3 MISSED (P4-M01 to
  P4-M03); P5 123, 104 CONFIRMED, 19 CORRECTED, 5 MISSED (P5-M01 to P5-M05); P6 143, 131 CONFIRMED, 12 CORRECTED, 3
  MISSED (P6-M01 to P6-M03); NOT SUPPORTED and OUT OF SCOPE 0 in every check. Where a check corrects a statement or adds
  a MISSED item, this draft follows the check. P3-S033 and P4-S145 carry reviewer corrections applied at assembly: no
  P7 statement relies on their wording.
- P7-S002 FACT (what was proved again). Both baselines were confirmed before reading code: the legacy clone's HEAD is
  970aabf3c78d777d9d34549e021f7c8e756c7bdb and algocore_system is on branch main at
  1c164c94082b37d2eb473807416bcba953c5b878 (`git rev-parse HEAD`, read-only). Every P7 statement cites baseline code
  read for this draft; part statements are cited only as "map:". No legacy file was run, imported or tested; no
  endpoint was contacted.
- P7-S003 FACT (cross-part corrections carried into this synthesis, each re-proved where used). The checks' corrections
  that change a cross-part fact are: route (c) of the entry-fill handling can run on the main thread at shutdown
  through MON `cancel_all_entry_orders` (map: P1-M01, P5-M05; section 8); a synchronous `reconcile_once()` runs on the
  main thread at main.py L3880 before any worker starts (map: P5-M04, P6-S104 as corrected; section 9); `smart_tgt.enabled`
  is read for the ORDER PLACED alert text but not by the registration gate (map: P1-M03; section 7); the exit retry's
  two store reads and the payload-shape reads of CGM are unguarded (map: P2-M01, P5-M03; section 10); A12's G5b
  recovery SL is a second writer of SL orders rows that the exit retry and the TGT retry test (map: P5-S039 and P5-S121
  as corrected, P2-M02; sections 3 and 6); the recorder has no duplicate check (map: P6-M02; section 4).

### 1.2 Reachability at the committed configuration
- P7-S004 FACT (the protocol every new trade carries). main.py constructs the one OrderPlacer without a
  `default_order_protocol` or a `breakeven_manager` argument (main.py L3061-3087); OP's defaults are
  `default_order_protocol="LIMIT_TRIPLE"` and `breakeven_manager=None` (OP L572, L577), stored at OP L617 and L622;
  `place()` sets `order_protocol = self._default_protocol` (OP L961). The fill dispatchers call `_place_co_tgt_exit` only
  when `fill_entry.order_protocol == "CO_PLUS_TGT"` (OP L1889-1890, L2079-2080, L2164-2165), and these three are its
  only non-test callers (git grep (D-07), *.py). INTERPRETATION: every trade entered by this process reaches protection
  through `_place_limit_triple_exits` (OP L1881-1882, L2071-2072, L2156-2157); a CO_PLUS_TGT fill-map entry can exist
  only if `rehydrate_fill_map` reads a stored row whose `order_protocol` is CO_PLUS_TGT (OP L830; FH-37, A10's, cited
  only), which needs a database row from an earlier configuration (UNKNOWN / NOT ESTABLISHED). (map: P1-S012, P5-S012)
- P7-S005 FACT (the switches as committed, SYS): `tgt_retry.enabled: true` (SYS L487), `smart_tgt.enabled: true`
  (SYS L642), `shadow_tracker.enabled: false` (SYS L504), `structure_exit.structure_exit_enabled: false` (SYS L634),
  `delivery_enabled: true` (SYS L155), `force_intraday_only: false` (SYS L142), `trade_type: BOTH` (SYS L149). Three
  committed strategy files declare `intent: "DELIVERY"` and `enabled: true` (config/strategies/positional_momentum_long.yaml
  L10-11, positional_sector_rotation.yaml L10-11, positional_swing_long.yaml L10-11). Production values: UNKNOWN / NOT
  ESTABLISHED.
- P7-S006 TABLE (reachability of every A11 component on the committed wiring and configuration; one row per
  component; "reached" means the code path can run in a Live process at the committed values, not that it ran).

  | # | Component (part) | Constructed / wired | Reached at committed config | Label and evidence |
  |---|---|---|---|---|
  | 1 | First protective placement, LIMIT_TRIPLE (P1): OP `_place_limit_triple_exits` -> FEE `place_deferred_exits` -> LIM `place_exits` | OP built main.py L3061-3087; FEE built main.py L3040-3045 | Reached for every filled entry | FACT: OP L2156-2163, L2071-2072, L1881-1882; OP L2896-2908; FEE L179-180, L205-211 |
  | 2 | CO route (P1, P3): OP `_place_co_tgt_exit`, CO `place_exits` | built (FEE holds `co_protocol`, main.py L3014-3017, L3040-3045) | Not reached for a new trade (P7-S004) | FACT for the gate, INTERPRETATION for the consequence: OP L961, L2164-2165 |
  | 3 | GTT route (P5): FEE DELIVERY branch -> CG `place_for_fill` | CG built main.py L3027-3036, passed to FEE L3044 | Reached when a DELIVERY intent fills (P7-S005) | FACT: FEE L151; INTERPRETATION for reachability (A06 and A09 gates in between are theirs) |
  | 4 | CG boot hydration (P5) | main.py L3039 | Runs on every start | FACT: main.py L3039; CG L166-187 |
  | 5 | CGM (P5) | built unconditionally main.py L3109-3121; passed to ORC L3136 | Reached: ORC calls it at L437, L687, L705 | FACT: ORC L435-439, L686-689, L704-707 (map: P5-S007 as corrected) |
  | 6 | TRM thread (P2) | main.py L3143-3155 | Reached: enabled true; started main.py L3977 | FACT: SYS L487; TRM L102-112 |
  | 7 | TGT-only chain (P2): OP `retry_tgt_for_trade` -> FEE `place_deferred_tgt_only` -> LIM `place_tgt_only` | in OP/FEE/LIM | Reached from TRM L313 and OP L3541 | FACT: TRM L313; OP L3541; FEE L213-236 |
  | 8 | Exit retry (P2): OP `_add_to_exit_retry`, `_on_ltp_tick_for_retry`, `_retry_limit_triple_exits` | OP holds `live_feed` (main.py L3080) | Reached after an LTP-validation error on the first placement | FACT: OP L2909-2912, L3408, L3489; paper mode: never serviced (paper-only, not traced; map: P2-M03) |
  | 9 | Emergency market exit (P2) | in OP | Reached from OP L2940, L3622, L3643 | FACT: git grep (D-07) of `_emergency_market_exit(` |
  | 10 | Hard-kill helper (P2; the kill switch is A13's) | in OP | Reached from 13 OP call sites | FACT: OP L2579 to L3702 (git grep (D-07), 13 calls) |
  | 11 | Exit-fill handler, OCO cancel, trade close (P4): OP `_handle_exit_fill`, `_cancel_oco_siblings`, OM `close_trade` | in OP and OM | Reached for every exit-leg fill in the fill map | FACT: OP L1767-1786, L2370, L2434 |
  | 12 | SmartTgtManager (P3) | built main.py L2973-2988 (`enabled=True` literal L2979); candle callback registered STM L150-151; started main.py L3976 | Thread pool and callbacks live; no trade registered by this process (gate needs CO_PLUS_TGT, OP L2204-2208); `start()` recovers stored `smart_tgt_state` rows (STM L171-196) | FACT; whether stored rows exist: UNKNOWN / NOT ESTABLISHED (map: P3-S011, P3-S012) |
  | 13 | BreakevenManager (P3) | not constructed (git grep (D-07): `BreakevenManager(` only in a docstring, BEM L65, and docs); OP reference None | Dormant | FACT: main.py L3061-3087; OP L577, L622, L2174-2179 |
  | 14 | SlBreachMonitor (P3) | not constructed; no importer | Dormant | FACT: git grep (D-07) of `SlBreachMonitor(`, `sl_breach_monitor import` (none outside the module and tests) |
  | 15 | StructureExitManager (P4) | built only `if _struct_exit_on:` (main.py L3807-3837) | Dormant (flag false, SYS L634) | FACT: main.py L3426-3427, L3807 (map: P4-S009, P4-S010) |
  | 16 | SlippageRecorder (P6) | built in a try, failure logged non-fatal (main.py L3093-3101); subscribes OrderFilled and PositionClosed with `async_dispatch=True` (SR L113-114) | Reached on every such event | FACT |
  | 17 | ShadowTracker (P6) | built main.py L2945-2957; subscribed ST L194-195; ticks via main.py L2964-2971 | Dormant: `enabled` false returns at ST L213-214, L228-229, L273-274, L426-427 | FACT (map: P6-S013) |
  | 18 | Fill-map rehydration (FH-37, A10's; cited only) | main.py L3955 | Runs on every start | FACT: main.py L3955; OP L773 |

- P7-S007 INTERPRETATION (what the table means for the cross-part sections). On the committed wiring the live A11
  paths are rows 1 and 3 to 11, 16 and 18, with SmartTgtManager running but holding only recovered rows (row 12).
  Every statement below about BEM, SBM, SEM, ST's innings or a CO_PLUS_TGT trade describes code that the committed
  configuration does not reach; such statements say so. A KNOWN DEFECT (provisional) label on those paths fails
  condition (c) of the A01 rule (A01_AUDIT_2026-11-05.md section 1.6; precedent A01 C7c).
- P7-S008 UNKNOWN / NOT ESTABLISHED (runtime). Whether the production configuration equalled the committed one, whether
  any DELIVERY entry, LTP-validation error, emergency exit or hard kill occurred, and whether `smart_tgt_state` held rows
  at any start, cannot be established from the repository (Document 06, section 4.2).

## 2. States and transitions (A3, A4)
STATUS: IN PROGRESS, continues at 2.3 (orders rows)

Method. Only states and transitions that the code writes are listed. Each row gives the writer (file:line), the
from-state predicate in the SQL (or its absence), the thread from the caller chain, and the reachability of P7-S006.
The stored vocabularies are A03's: trades.status CHECK (core/schema.sql L152-160: PENDING, PENDING_FILL, OPEN, PARTIAL,
EXITING, CLOSED, CLOSED_MANUAL, CANCELLED, FAILED, UNKNOWN_IN_FLIGHT, REJECTED*), orders.status CHECK (core/schema.sql
L335-347: PENDING, SUBMITTED, OPEN, PARTIAL, COMPLETE, CANCELLED, FAILED, EXPIRED, UNKNOWN_IN_FLIGHT, TRIGGER_PENDING,
"TRIGGER PENDING"), gtt_state.status CHECK (core/schema.sql L1229-1231: ACTIVE, TRIGGERED, CANCELLED, EXPIRED, REJECTED,
CLEANED). The terminal-state trigger `trg_trades_terminal_status_guard` (core/schema.sql L291-299) fires BEFORE UPDATE OF
status when OLD.status is CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or REJECTED* and NEW.status differs, and raises ABORT.

### 2.1 trades.status: every write on an A11 path, and the other topics' writers of the same rows
- P7-S009 TABLE (trades.status writes made by A11 paths; A4).

  | Writer (file:line) | To | From-state predicate in the SQL | Thread (caller chain) | Reached | Terminal trigger | Label |
  |---|---|---|---|---|---|---|
  | OM `close_trade` (UPDATE OM L640-672), only caller on an A11 path OP `_handle_exit_fill` L2370 | CLOSED, with exit_time, exit_price, exit_reason, gross_pnl, charges, net_pnl, cost columns, closure_source, exit_mechanism | `status IN ('OPEN','PARTIAL','EXITING')` (OM L661); rowcount read (OM L674), 0 rows logs WARNING and raises ValueError (OM L675-694) | order-monitor (OrderFilled published at MON L999-1000); main at shutdown only through route (c) events (map: P1-M01) | yes | never met: the WHERE excludes every terminal from-state (comment OM L557-563) | FACT |
  | OP `_mark_trade_exiting` (OP L3817-3829), callers OP L3894 (already flat) and L3960 (after the emergency order is accepted) | EXITING | none: `WHERE trade_id = ?` (OP L3823) | the caller of `_emergency_market_exit`: fill path (order-monitor; main at shutdown), exit retry (live-feed-consumer, OP L3622, L3643) | yes | can be met: on a CLOSED/terminal row the UPDATE changes status, so the trigger raises; caught by `except Exception` and logged WARNING (OP L3826-3829) | FACT; the raise is INTERPRETATION (SQLite trigger semantics) |
  | SS `mark_trade_closed_gtt` (SS L2423-2437), caller CGM `_finalize_gtt_exit` L552 | CLOSED with exit_reason "GTT_EXIT" | `status IN ('OPEN','PARTIAL')` (SS L2433); returns rowcount > 0 | the reconciler's threads: main (ORC.start L437, from main.py L3961) and "order_reconciler_poll" (ORC L446-451, L687) | yes (P7-S006 rows 3, 5) | never met (predicate excludes terminal rows); an EXITING row is also excluded, so a GTT exit of an EXITING trade returns False and only cleans the gtt_state row (CGM L552-556) | FACT; consequence INTERPRETATION |
  | SEM `_mark_exiting` (SEM L349-363), caller `_exit_on_break` | EXITING | none: `WHERE trade_id = ?` (SEM L354) | candle-store-timer (SEM registers on the candle store, SEM L150) | no (SYS L634) | can be met as for OP; caught, ERROR, returns False (SEM L358-363) | FACT; unreached path |
  | SBM `_update_trade_exit` (SBM L250-288) | no status write: sets exit_reason 'EMERGENCY_SL_TICK', exit_price, exit_time | `status IN ('OPEN','PARTIAL')` (SBM L267) | live-feed-consumer if it were wired (it is not) | no (P7-S006 row 14) | not met (no status column written) | FACT; unreached path |

- P7-S010 FACT (the other topics' writers of trades.status that act on A11 trades; pointers only, their logic is
  theirs; rule 2's exclusive list for section 3). A12 `orders/order_reconciler.py`: `mark_trade_manually_closed`
  OPEN/PARTIAL/EXITING -> CLOSED_MANUAL (SS L1794-1822, predicate SS L1818; caller ORC L1231); `revert_exiting_to_open`
  EXITING -> OPEN (SS L1510-1532, predicate SS L1528; caller ORC L1566); recovery writers `adopt_recovery_trade_to_open`
  (SS L1534-1581, predicate UNKNOWN_IN_FLIGHT/PENDING/PENDING_FILL, SS L1577), `mark_recovery_trade_exiting` (SS
  L1583-1614; caller ORC L4493), `fail_recovery_trade` (SS L1616-1632, predicate SS L1628); a raw FAILED write with no
  from-state predicate (ORC L2645-2650). A13 `capital/kill_switch.py` `_mark_trade_exiting`: EXITING with predicate
  `status IN ('OPEN','PARTIAL','PENDING_FILL')` (KS L1521-1545, set KS L93). A12 `orders/eod_squareoff.py`: CANCELLED
  with no from-state predicate (L898) and exit_reason 'EOD_EXIT_FAILED' (L1729). A10 OP: PENDING (OP L1065),
  UNKNOWN_IN_FLIGHT (OP L1449), the route (c) zero-fill write (OP L2005) and the entry-side final status (OP L4448), all
  through OM `update_trade_status` (OM L709-716, no predicate). Search: git grep (D-07) of "UPDATE trades" and
  "update_trade_status(" in non-test *.py (two further hits are scripts/: scripts/backfill_closure_source_w8.py L308,
  closure_source only, and scripts/check_vm_state.py L137, a manual tool; neither runs in the trading process).
- P7-S011 INTERPRETATION (the code-defined trade states on A11 paths). From P7-S009 and P7-S010, the transitions the
  code can write on a trade after the entry fill are: OPEN/PARTIAL -> EXITING (OP L3823, KS L1539, and SEM when
  enabled); OPEN/PARTIAL/EXITING -> CLOSED (OM L640-674); OPEN/PARTIAL -> CLOSED with a GTT exit reason (SS L2430-2435);
  OPEN/PARTIAL/EXITING -> CLOSED_MANUAL and EXITING -> OPEN (A12, SS L1813-1820, L1524-1529). No A11 writer sets PARTIAL
  on a trade, and no A11 writer records a partial exit as a state: `close_trade` writes CLOSED even when
  `exit_qty != qty_filled`, logging WARNING "close_trade: partial exit" (OM L573-577). A protected, modified or
  SL-only trade has no status of its own: it stays OPEN/PARTIAL and is distinguished only by flags (P7-S012) and by
  orders rows (2.3). (map: P4-S120 to P4-S126, P1-S102)

### 2.2 trades: exit columns and the A11 flags
- P7-S012 TABLE (non-status trades columns written by A11 paths).

  | Column(s) | Writer (file:line) | Predicate | Thread | Reached | Label |
  |---|---|---|---|---|---|
  | needs_tgt_retry=1, tgt_retry_count=0, tgt_last_retry_at=now | SS `mark_needs_tgt_retry` (SS L1639-1656) from OP L2620 (`_persist_sl_only_protected`); also A12 ORC L4461 | none (`WHERE trade_id = ?`, SS L1652) | fill path (OP); reconciler (ORC) | yes | FACT |
  | needs_tgt_retry=0 | SS `clear_needs_tgt_retry` (SS L1658-1666) from TRM L330 (placed), L348 (skipped_*), L358 (gave up) | none | tgt-retry-manager | yes | FACT |
  | tgt_retry_count+1, tgt_last_retry_at=now | SS `bump_tgt_retry` (SS L1668-1686) from TRM L356 | none | tgt-retry-manager | yes | FACT |
  | exits_verified, exits_verify_detail | OM `record_exits_verification` (OM L272-287) from OP L2547 (GTT), L2970 (SL-only), L4348 (after-check) | none (`WHERE trade_id = ?`) | fill path; live-feed-consumer for the exit retry's after-check (OP L3763 -> L4348) | yes | FACT |
  | sl_trail_count | OP L2496-2504 (copied from smart_tgt_state) | none | order-monitor | only for a CO_PLUS_TGT fill-map entry (OP L2489-2492) | FACT; unreached for new trades (P7-S004) |
  | exit_price, exit_time, gross_pnl, charges, net_pnl | SS `record_gtt_close_financials` (SS L2439-2468) from CGM L591 | `status = 'CLOSED' AND exit_reason LIKE 'GTT%'` (SS L2464) | reconciler threads | yes | FACT |
  | exit_reason 'EMERGENCY_SL_TICK', exit_price, exit_time | SBM L257-269 | `status IN ('OPEN','PARTIAL')` | none wired | no | FACT; unreached |

- P7-S013 FACT and INTERPRETATION (what the flags mean as written). FACT: the TGT-retry scheduler reads only trades with
  `needs_tgt_retry = 1 AND status IN ('OPEN','PARTIAL')` (SS L1687-1699); a trade that leaves OPEN/PARTIAL keeps its
  flag at 1 until a cycle that never selects it, so no TRM write clears it. INTERPRETATION: on a CLOSED trade the flag
  stays 1 with no reader in the trading process apart from the report and pre-flight counts (scripts/preflight/checks/
  state.py L146-152 counts every row with the flag, whatever the status). `exits_verified` is written three ways with
  no predicate and no reader on an A11 decision path (map: P1-S102 as corrected, P5-S096 as corrected; readers are A15's
  reports/daily_trade_review.py L489-491 and SS `get_trade_for_tgt_retry` L1718).

### 2.3 orders rows of the exit legs
- P7-S014 TABLE (writes of exit-leg orders rows on A11 paths).

  | Write | Writer (file:line) | Status written / predicate | Thread | Reached | Label |
  |---|---|---|---|---|---|
  | INSERT SL and TGT rows | OM `insert_orders_atomic` (OM L339-391, literal 'PENDING' L377) from OP L3025 (first placement), L2600 (SL-only persist), L3691 (exit retry), L3253 (CO TGT) | 'PENDING'; no ON CONFLICT clause | fill path; live-feed-consumer for L3691 | yes (L3253 not reached, P7-S004) | FACT |
  | INSERT TGT row | OM `insert_orders_atomic` from OP L2769 (`retry_tgt_for_trade`) | 'PENDING' | tgt-retry-manager (TRM L313) or live-feed-consumer (OP L3541) | yes | FACT |
  | INSERT EOD row (emergency exit) | OM `insert_order` (OM L289-337, 'PENDING' L323) from OP L3965 | 'PENDING' | caller of `_emergency_market_exit` | yes | FACT |
  | UPDATE status, qty_filled, avg_fill_price | OM `_on_order_status_changed` (OM L148-171) -> `update_order_status` (OM L726-752), subscribed to OrderStatusChanged (OM L144) | broker status from MON; `WHERE order_id = ?` only (OM L750), no from-state predicate, rowcount not read | the publisher's thread: order-monitor (MON `_safe_transition` L1334-1342) | yes, for every tracked leg (OP's track calls OP L2643, L2795, L3059, L3080, L3717, L3738, L3986) | FACT |
  | INSERT OR IGNORE EOD row 'OPEN' | SEM L483-501 | 'OPEN' | candle-store-timer | no (SYS L634) | FACT; unreached |
  | UPDATE status 'CANCELLED' | SEM L396-402 | `WHERE order_id = ?` only | candle-store-timer | no | FACT; unreached |
  | INSERT EOD row 'PENDING' | SBM L271-283 | 'PENDING' | none wired | no | FACT; unreached |

- P7-S015 FACT (the A11 cancels write no orders row). OP `_cancel_broker_orders` (OP L4576-4635) and OP
  `_cancel_oco_siblings` (OP L4468-4566) call only `adapter.cancel_order` and log; neither writes the orders table (no
  store call in either range). A cancelled exit leg's row therefore changes only when the order monitor, polling a
  tracked leg, transitions it and publishes OrderStatusChanged (MON L1211, L1334-1342) for OM to write (OM L148-171).
  The other writers of exit-leg rows are other topics' (pointers): A13 KS L1651 (CANCELLED with a non-terminal
  predicate, KS L1642-1659), A12 ORC L507, L1775 and SS L1125 (called by A12), A12 orders/eod_squareoff.py L902, L997
  and its INSERT OR IGNORE sites L1220, L1336, L1686, A12 ORC L4593 (`update_order_status`), and the scripts
  scripts/eod_cleanup.py L149, L161 and scripts/check_vm_state.py L163 (outside the trading process). Search: git grep
  (D-07) of "UPDATE orders", "INTO orders" and "update_order_status(" in non-test *.py.
- P7-S016 FACT and INTERPRETATION (event order on an exit-leg COMPLETE). FACT: MON `_handle_complete` first calls
  `_safe_transition(..., "COMPLETE")` (MON L992), which publishes OrderStatusChanged (MON L1334-1342), and only then
  publishes OrderFilled (MON L999-1012) and untracks the leg (MON L1020); it returns without publishing when the
  transition is refused (MON L993-994). OrderStatusChanged's synchronous subscribers are OM (OM L144) and OP (OP L700);
  OrderFilled's are OP (OP L693) and, asynchronously, SR (SR L113). INTERPRETATION: when OM's write succeeds, the filled
  leg's row is COMPLETE before OP's `_handle_exit_fill` closes the trade and runs the OCO cancel; OM swallows its own
  write failure (OM L164-171), so a failed write leaves the row at its earlier status while the close proceeds.
  (map: P4-S085 to P4-S090)

### 2.4 gtt_state rows (GTT route; P5)
- P7-S017 TABLE (every gtt_state write in the trading process).

  | Transition | Writer (file:line) | Predicate | Thread | Label |
  |---|---|---|---|---|
  | (none) -> ACTIVE, last_verified_at = created_at | SS `insert_gtt_state` (SS L2314-2343) from CG `_persist_state` L210, L217 (placement) and CGM L234 (adoption of an orphan GTT) | INSERT; gtt_id is the PRIMARY KEY (core/schema.sql L1220) | CG: fill path, live-feed-consumer (exit retry, OP L3575) or reconciler (CGM `_recreate` L633); CGM L234: reconciler | FACT |
  | ACTIVE row legs and qty updated | SS `update_gtt_state_legs` (SS L2345-2368) from CG L203 (modify branch) | `WHERE gtt_id = ?` only, no status term (SS L2365); rowcount 0 falls back to INSERT (CG L208-215) | as above | FACT |
  | ACTIVE -> CLEANED | SS `set_gtt_state_status` (SS L2394-2402) from CGM L555 (trade already terminal) and CGM L605 (after a finalised GTT exit) | `WHERE gtt_id = ?` only (SS L2399) | reconciler | FACT |
  | ACTIVE -> EXPIRED or TRIGGERED, then a new ACTIVE row | CGM `_recreate` L631 (old status "EXPIRED" from rung 5 L536 and the pre-open drain L687; "TRIGGERED" from `_reprotect` L621), then CG `place_for_fill` (CGM L633) | none | reconciler | FACT |
  | needs_review 0 -> 1 | SS `set_gtt_state_needs_review` from CGM L646 (recreate failed) and L661 (qty mismatch) | none; no A11 writer sets it back to 0 (git grep (D-07): the two calls pass 1) | reconciler | FACT |
  | last_verified_at stamped | SS `touch_gtt_state_verified` from CGM L511 (rung 2, healthy) | none | reconciler | FACT |
  | -> CANCELLED | scripts/t2_cnc_gtt_realtest.py L345 only (A19's test script, not the trading process) | none | n/a | FACT (boundary) |

- P7-S018 INTERPRETATION (gtt_state as a state machine). The code writes ACTIVE, TRIGGERED, EXPIRED and CLEANED in the
  trading process; REJECTED is in the CHECK (core/schema.sql L1230-1231) but no non-test code writes it, and CANCELLED
  only the A19 script. No status write carries a from-state predicate, and only ACTIVE rows are read back by the
  placer's hydration and the monitor's pass (SS L2379-2382, CG L174, CGM L128). The `needs_review` latch is a one-way
  stand-down for the monitor (CGM L495-496) that the code never clears. (map: P5-S090 to P5-S097 as corrected)

### 2.5 In-memory state (A3)
- P7-S019 TABLE (in-memory maps and sets that hold A11 state; none survives a restart except as noted).

  | Map (file:line) | Added by | Removed by | Lock | Rebuilt at start-up from | Label |
  |---|---|---|---|---|---|
  | OP `_fill_map` internal id -> _FillEntry (OP L646) | entry legs OP L1590, L1630, L1655 (FH-38, A10's); exit legs OP L2634, L2786, L3050, L3071, L3278, L3708, L3729, L3977; restart OP L824 (FH-37) | pops OP L1695, L1811, L1944, L2100 (A10's), L2296 (exit fill) | `_fill_map_lock`, a threading.Lock (OP L647) | stored orders rows, `rehydrate_fill_map` (OP L773-839; main.py L3955; FH-37 cited only) | FACT |
  | OP `_pending_exit_retry` trade id -> _ExitRetryParams (OP L650) | OP L3387; re-queued OP L3595 | OP L3485 (collected for a tick); entries older than `_EXIT_RETRY_TTL_SEC` are dropped when next collected (OP L3510-3520) | `_pending_exit_retry_lock` (OP L651) | nothing (no reader of a stored source) | FACT |
  | CG `_trade_gtts` trade id -> gtt id (CG L84) | CG L140-141; hydration CG L180-185 | CG `forget` L91-96 (from CGM L606, L632) | CG `_lock` (CG L85) | ACTIVE gtt_state rows (CG L166-187; main.py L3039) | FACT |
  | CGM `_preopen_queue` (CGM L94) | CGM L668-673 | CGM L675-689 (drain clears all) | CGM `_lock` (CGM L105) | nothing | FACT |
  | STM `_tracked` (STM L122) and `_pending_modify` (STM L141) | `register_trade` (STM L237-300); `start()` recovery (STM L173-196) | `unregister_trade` (STM L302-318); `stop()` clears `_tracked` (STM L222-223) | STM `_lock` RLock (STM L123); `_pending_lock` (STM L142) | `smart_tgt_state` rows (STM L173) | FACT; no registration on the committed wiring (P7-S006 row 12) |
  | TRM: no map; state is the trades flags (P7-S012) | | | `_cycle_lock` (TRM L98) | trades rows (SS L1687-1699) | FACT |
  | BEM `_tracked` (BEM L96), SBM `_fired_trade_ids` (SBM L67), SEM `_last_sl_move_candle_ts` (SEM L138), ST `_active_innings` (ST L152) | their register or handler paths | their unregister or close paths | their own locks | ST: no rebuild of innings; others: none | FACT; dormant at the committed configuration (P7-S006 rows 13 to 15, 17) |

- P7-S020 INTERPRETATION (what is recorded where, A3). A protected LIMIT_TRIPLE trade is known to the process through
  three structures that no single writer keeps together: its trades row (status and flags), its orders rows (legs and
  their broker status, as last published by the monitor) and OP's fill map (the exit legs whose fill closes the trade);
  a DELIVERY trade instead through its trades row, its ACTIVE gtt_state row and CG's cache. Only the fill map and CG's
  cache are rebuilt from the store at start-up; the exit-retry queue and CGM's pre-open queue are not (section 9).

### 2.6 What the terminal-state trigger does on A11 paths (A3's schema, as consumed)
- P7-S021 INTERPRETATION (per writer). Of the A11 status writers, only the two raw EXITING writes without a from-state
  predicate, OP L3823 and SEM L354, can reach the trigger: on a row already CLOSED (for example closed by the exit-fill
  handler or by the reconciler between the emergency-exit decision and the write) the trigger aborts the statement and
  sqlite3 raises IntegrityError (SQLite semantics), which OP catches and logs at WARNING "mark EXITING failed" (OP
  L3826-3829) and SEM at ERROR (SEM L358-362), and the row keeps its terminal status. `close_trade` and
  `mark_trade_closed_gtt` exclude terminal rows in their WHERE clauses (OM L661; SS L2433) and so never meet the
  trigger; the flag, exit-column and financial writes do not write `status` and are outside the trigger's `UPDATE OF
  status` scope (core/schema.sql L292). The two raw EXITING writes can, however, move a non-terminal row from a state
  that is not OPEN or PARTIAL (for example PENDING_FILL) to EXITING, which the trigger allows. (map: P4-S116, P2-S129 as
  corrected; ledger L1-028, R-03)

## 3. Races, duplicate actions and sequencing between the paths (D16, E18)
STATUS: IN PROGRESS

## 4. Idempotency across paths (E20)
STATUS: IN PROGRESS

## 5. The consolidated handoff to A12 (G27)
STATUS: IN PROGRESS

## 6. Sources of truth and divergent updates (G28)
STATUS: IN PROGRESS

## 7. Configuration table (H29), with L1-012 and L1-013
STATUS: IN PROGRESS

## 8. Locks, threads, callbacks, schedulers and event ordering (H30)
STATUS: IN PROGRESS

## 9. Restart, recovery, start-up and shutdown order (H31), with L1-002 and L1-003
STATUS: IN PROGRESS

## 10. Errors: escaping exceptions and their final handlers (H32)
STATUS: IN PROGRESS

## 11. Precision, tick sources, quote keys and invalid or non-finite values (C11), with L1-054, L1-067 and L1-085
STATUS: IN PROGRESS

## 12. The boundary map (H33)
STATUS: IN PROGRESS

## 13. Inherited items, M1 records and M2 pointers (ID -> statements)
STATUS: IN PROGRESS

## 14. What static evidence cannot establish (H34) and points for the AUDIT
STATUS: IN PROGRESS

## 15. Cross-part scope questions and open points
STATUS: IN PROGRESS
