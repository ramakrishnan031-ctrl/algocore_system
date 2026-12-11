# A11 P7 — CROSS-PART SYNTHESIS (DRAFT)

Phase 1 topic A11 (position management, protection and trade exits), part P7, writer draft. Round 7.
Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only); algocore_system main at
1c164c94082b37d2eb473807416bcba953c5b878. Ledger: Revision 3 (inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt).
Map: P1 to P6 drafts and checks (leads only; every fact below proved again from the code; "map:" cites the lead).
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
No ISSUE or MATCH classification; no V2 proposal; no recommendation.
Status: all fifteen sections DONE; statements P7-S001 to P7-S133.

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
STATUS: DONE (P7-S009 to P7-S021)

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
  | UPDATE status, qty_filled, avg_fill_price | OM `_on_order_status_changed` (OM L148-171) -> `update_order_status` (OM L726-752), subscribed to OrderStatusChanged (OM L144) | broker status from MON; `WHERE order_id = ?` only (OM L747), no from-state predicate, rowcount not read | the publisher's thread: order-monitor (MON `_safe_transition` L1334-1342) | yes, for every tracked leg (OP's track calls OP L2643, L2795, L3059, L3080, L3717, L3738, L3986) | FACT |
  | INSERT OR IGNORE EOD row 'OPEN' | SEM L483-501 | 'OPEN' | candle-store-timer | no (SYS L634) | FACT; unreached |
  | UPDATE status 'CANCELLED' | SEM L396-402 (UPDATE L399) | `WHERE order_id = ?` only | candle-store-timer | no | FACT; unreached |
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
  | ACTIVE row legs and qty updated | SS `update_gtt_state_legs` (SS L2345-2368) from CG L203 (modify branch) | `WHERE gtt_id = ?` only, no status term (SS L2364); rowcount 0 falls back to INSERT (CG L208-215) | as above | FACT |
  | ACTIVE -> CLEANED | SS `set_gtt_state_status` (SS L2394-2402) from CGM L555 (trade already terminal) and CGM L605 (after a finalised GTT exit) | `WHERE gtt_id = ?` only (SS L2399) | reconciler | FACT |
  | ACTIVE -> EXPIRED or TRIGGERED, then a new ACTIVE row | CGM `_recreate` L631 (old status "EXPIRED" from rung 5 L533 and the pre-open drain L687; "TRIGGERED" from `_reprotect` L621), then CG `place_for_fill` (CGM L633) | none | reconciler | FACT |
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
STATUS: DONE (P7-S022 to P7-S033)

### 3.1 The shared guards that exist
- P7-S022 FACT (the only cross-path guards in the code). (a) OP's `_fill_map_lock` around each fill-map get, put and
  pop (OP L647; L1775-1776, L1810-1811, L1943-1944, L2099-2100, L2295-2296), with every exit leg put in the map before
  the monitor is told to track it (OP comment L3045-3046 "OP-AR1"; put L3049-3050 before track L3059; also L3070-3080,
  L3708-3717, L3729-3738, L3976-3986). (b) The close compare-and-swap: `close_trade` writes CLOSED only from
  OPEN/PARTIAL/EXITING and raises ValueError on 0 rows (OM L661, L674-694), which OP maps to "already closed" and a
  return before the OCO cancel, the capital release and the PositionClosed publication (OP L2379-2385). (c) The GTT
  close compare-and-swap (SS L2430-2435) with CGM's duplicate branch (CGM L552-556). (d) SQLite's serialisation of each
  write transaction (BEGIN IMMEDIATE, SS L531). (e) Path-local guards listed in P7-S023. No application lock, in-flight
  marker or per-trade mutex is shared between two A11 components: the managers' locks (STM L123, L142; TRM L98; CG L85;
  CGM L105; OP L647, L651) each guard their own structures only (map: P2-S171, P2-S172, P4-S151).
- P7-S023 FACT (path-local re-reads before a broker action). `retry_tgt_for_trade` re-reads status OPEN/PARTIAL and
  qty > 0, an SL row not in the terminal set, and no live TGT row (OP L2678-2700); the exit retry re-reads status
  OPEN/PARTIAL and an SL row (OP L3522-3542) after its 180 s stale test (OP L3510-3520); the emergency exit reads the
  broker's net position for the symbol and skips on flat (OP L3886-3895) but reads no trade status (OP L3860-3947 holds
  no store read before the order); the exit-fill handler reads the trade row (OP L2314) but tests no status before the
  close (OP L2314-2366). Each re-read is a point-in-time read of the database or the broker, with no lock held until the
  broker call.

### 3.2 Pairs of paths (D16, E18)
- P7-S024 TABLE (each pair: shared state, threads, guards present and absent, reachability at the committed
  configuration; what the code would do on an unreached path is labelled so).

  | # | Pair | Shared state | Threads | Guards present / absent | Reached | Label |
  |---|---|---|---|---|---|---|
  | 1 | Exit-fill handler (SL leg) vs exit-fill handler (TGT leg) of one trade (OCO double fill) | trades row; fill map; broker position | both order-monitor (same thread, serial) | present: CAS (P7-S022 b); OCO cancel after a won close (OP L2434-2438) skips terminal rows (set OP L4510, test L4527) and every leg other than SL/TGT and a CO entry (OP L4521-4526). Absent: nothing stops the broker filling both before the cancel lands | yes | FACT for guards; INTERPRETATION: the second fill is logged "exit_fill_already_closed" and returns (OP L2379-2385), and the position it opens at the broker is seen by no A11 handler |
  | 2 | Exit-fill handler vs emergency exit, one trade | trades row; orders rows; broker position | order-monitor vs the placement thread (order-monitor, live-feed-consumer for the exit retry, main at shutdown) | present: emergency exit's resting-leg cancel by orders rows (OP L3831-3858) and broker positions read (OP L3886-3895); CAS on close accepts EXITING (OM L661). Absent: a status read in the emergency exit; a check of the cancels' outcome before its order (P7-S023) | yes (the emergency exit runs only after a failed protective placement, so resting legs exist only when a leg was placed, P2-M04) | INTERPRETATION: an SL that fills between the positions read and the emergency order fill leaves two closing orders for one position; the first fill closes the trade, the second is "already closed" |
  | 3 | TRM `retry_tgt_for_trade` vs exit retry's TGT-only call, one trade | orders rows (TGT guard); broker | tgt-retry-manager vs live-feed-consumer (OP L3541) | present: TGT-row guard (OP L2697-2700). Absent: any lock from the guard to the TGT row insert (OP L2769), which follows the broker placement (OP L2736-2740) | conditional: both need the trade flagged (OP L2620 or A12 ORC L4461) and an SL row (P2-M02; map: P2-S173) | INTERPRETATION: both calls can pass the guard and each place a TGT; occurrence UNKNOWN / NOT ESTABLISHED |
  | 4 | TRM / exit retry vs exit-fill handler, one trade | trades status; orders rows | tgt-retry-manager or live-feed-consumer vs order-monitor | present: status re-read (P7-S023). Absent: a lock from the re-read to the placement; a status re-read after placement | yes | INTERPRETATION: if the SL fills after the re-read, the OCO cancel (OP L2434) runs before the new TGT row exists, the TGT stays live at the broker, and its later fill meets the CAS as "already closed" |
  | 5 | Exit retry vs A12's G5b recovery SL | orders rows (SL guard) | live-feed-consumer vs order_reconciler_poll | present: SL-row check (OP L3536); G5b persists its SL row after placing (place ORC L3328, insert L3339). Absent: a lock between the check and the exit retry's placement (OP L3574-3586) | conditional (A12's G5b conditions) | INTERPRETATION: a G5b SL placed after the check and before the exit retry's placement gives two SL orders (the H-3 comment names this class, OP L3532-3535); occurrence UNKNOWN |
  | 6 | First GTT placement (CG) vs CGM adoption prepass, one DELIVERY trade | gtt_state rows (gtt_id PRIMARY KEY); CG cache | fill path vs reconciler (main at L3880; then order_reconciler_poll) | present: adoption skips a GTT whose id has a row (CGM L190) and a trade with an ACTIVE row (CGM L224); the PRIMARY KEY (core/schema.sql L1220). Absent: a lock between CG's broker call (CG L137) and its persist (CG L145) | yes (P7-S006 rows 3, 5) | INTERPRETATION: whichever INSERT is second fails on the key and is logged (CG L222-227 or CGM's own except); one row results; adoption writes no CG cache entry (CGM uses the placer only at L75, L606, L632-633), so a later `place_for_fill` for that trade places a second GTT (map: P5-S081, P5 check D5) |
  | 7 | GTT exit finalisation (CGM) vs exit-fill handler, one DELIVERY trade | trades status | reconciler vs order-monitor | present: both CAS (SS L2433; OM L661). Note: `mark_trade_closed_gtt` excludes EXITING, `close_trade` accepts it | conditional (a DELIVERY trade with a day-leg in the fill map exists only after an emergency exit, OP L3977) | INTERPRETATION: whichever close is first wins; the loser releases no capital (OP L2379-2385; CGM L552-556) |
  | 8 | Emergency exit or exit-fill handler vs A13's hard-kill flatten | trades status; broker position | caller thread vs the kill switch's flatten worker (A13's) | present: OP marks EXITING after its order (OP L3960); KS's own EXITING write is conditional (KS L1537-1543, set KS L93); KS's flatten selects OPEN/PARTIAL/PENDING_FILL. Absent in A11: any read of the kill state in OP's exit paths | yes (OP fires the hard kill after its emergency exit, OP L2940-2944, L3622-3626, L3643-3647) | FACT for the calls; what the flatten does is A13's (pointer) |
  | 9 | A11 exits vs A12's reconciler closures (CLOSED_MANUAL, stuck-EXITING revert) | trades status | order_reconciler_poll vs order-monitor | present: CAS on both sides (SS L1818; OM L661); revert only from EXITING (SS L1528) | yes | FACT; the reconciler's decisions are A12's (section 5) |
  | 10 | Structure exit vs exit-fill handler, emergency exit or kill switch | trades status; orders; broker position | candle-store-timer vs the others | present: SEM's own guards (SEM L317-322, L420-426). Absent: status re-read before its mark; from-state predicate on its mark (SEM L354); any look at EOD legs in flight (map: P4-S148, P4-S149) | no (SYS L634) | INTERPRETATION on an unreached path: two flatten orders can be live for one position |
  | 11 | SmartTgtManager modify vs exit-fill handler, OCO cancel or the reconciler (CO trades) | CO entry order at the broker; smart_tgt_state | smart-tgt-modify workers, live-feed reconnect thread vs order-monitor | present: STM's advance test against `current_sl` (STM L563-574); unregister on exit fill (OP L2509). Absent: a status read; a lock across the broker modify (map: P3-S049, P3 check D6) | no for new trades (P7-S004); only for rows recovered at `start()` | INTERPRETATION on an unreached path |
  | 12 | BEM or SBM vs any other exit path | trades, orders, broker | candle-store-timer; live-feed-consumer | as P3 section 5 (map) | no (not constructed) | FACT for non-construction; the rest unreached |

- P7-S025 INTERPRETATION (sequencing among the exit triggers, E18). At the committed configuration the exit of a
  LIMIT_TRIPLE trade is decided by whichever of these reaches the broker first: its SL leg, its TGT leg (both resting
  orders), an emergency exit after a failed placement, A13's hard-kill flatten, and A12's end-of-day and reconciler
  paths (pointers, section 5). The code does not order them: the first fill to reach OP's handler closes the trade
  with its own leg's reason (`_LEG_TO_EXIT_REASON`, OP L415-419; an EOD leg gives EOD_SQUAREOFF), and every later
  close attempt on the trade meets a compare-and-swap. Structure exit, breakeven and the breach monitor would add three
  more triggers with the same lack of ordering, but none is constructed at the committed configuration (P7-S006).
  (map: P4-S152, P3 section 5.4)
- P7-S026 FACT (EOD legs and the OCO cancel). The OCO cancel skips every row whose leg is not SL or TGT, apart from a CO entry (OP L4521-4528),
  and the exit-fill handler cancels nothing else (OP L2275-2528). An EOD leg placed by the emergency exit (OP L3965-3973)
  therefore stays live at the broker when an SL or TGT fill closes the trade first. INTERPRETATION: such a leg can
  fill afterwards; its fill-map entry leads to `_handle_exit_fill`, whose close meets the CAS (OP L2379-2385), and the
  position change at the broker is handled by no A11 code. (map: P4-S121, P4-S152)
- P7-S027 FACT (the shutdown window, P1-M01 and P5-M05 re-proved). `_shutdown` stops SmartTgtManager (main.py L1753),
  TRM (L1758) and the reconciler (L1762) before `order_monitor.cancel_all_entry_orders()` (L1768) and
  `order_monitor.stop()` (L1774); MON's cancel transitions each cancelled ENTRY leg through `_safe_transition` (MON L564),
  which publishes OrderStatusChanged on the main thread (MON L1334-1342). OP's route (c) handler pops the entry under the
  fill-map lock (OP L1943-1944) and, for `qty_filled > 0`, runs the first protective placement (OP L2071-2072) on the
  main thread while the poll thread still runs. INTERPRETATION: an SL-only outcome then sets `needs_tgt_retry` after TRM
  has stopped, and an LTP-validation error queues an exit retry whose consumer thread is stopped at L1788 shortly after;
  both are left to the next process (section 9). Occurrence UNKNOWN / NOT ESTABLISHED.
- P7-S028 INTERPRETATION (get-then-pop on OrderFilled). `_on_order_filled` reads the fill-map entry with `get` (OP
  L1775-1776) and the entry handler pops it later without testing the result (OP L2099-2100), while route (b) and route
  (c) pop and test (OP L1810-1813, L1943-1946). On the order monitor's single poll thread these events are serial; only
  the shutdown route (c) on the main thread (P7-S027) runs concurrently with the poll thread, and then the order state
  machine's refusal of a second terminal transition (MON L992-994 for COMPLETE; A04's OSM) is the guard between them.
  Whether both a COMPLETE and a CANCELLED transition can be accepted for one ENTRY is A04's (pointer).

### 3.3 What D16 and E18 leave to the AUDIT
- P7-S029 FACT (absent guards, consolidated). Across A11 there is no per-trade lock or in-flight exit marker shared by
  the exit-fill handler, the emergency exit, the TGT retry, the exit retry and the GTT monitor; the only cross-path
  marker is the EXITING status, written after the emergency order (OP L3960) and not read by OP's other paths (git grep
  (D-07) of "EXITING" in OP: the mark L3824 and comments only), by TRM or by CGM (CGM's close predicate excludes it, SS
  L2433).
- P7-S030 INTERPRETATION (duplicate broker actions that the code permits). From P7-S024 rows 1 to 6 and P7-S026: a
  second TGT (row 3), a second SL (row 5), a second GTT (row 6), a closing order beside a filled leg (rows 2 and 4) and an
  EOD leg left live after a close (P7-S026). Each rests on a timing window; none is shown to have occurred (UNKNOWN /
  NOT ESTABLISHED).
- P7-S031 FACT (sequencing of broker action and local record, all A11 paths). In every A11 placement the broker call
  precedes the orders row and the fill-map entry: first placement (LIM legs, then OP L3025, L3049-3080), TGT retry (OP
  L2736, L2769, L2786-2795), exit retry (OP L3574-3586, L3691, L3708-3738), emergency exit (OP L3929, L3960-3986), GTT
  (CG L134-145). A stop or an exception between them leaves a broker order with no local row (map: P2-S176).
- P7-S032 INTERPRETATION (KNOWN DEFECT test, consolidated for section 3). No pair above is labelled KNOWN DEFECT
  (provisional): for the reached pairs (rows 1 to 9) condition (b) is not established, because each outcome needs a
  timing window whose occurrence static evidence cannot show; for rows 10 to 12 condition (c) fails (unreached at the
  committed configuration; precedent A01 C7c).
- P7-S033 UNKNOWN / NOT ESTABLISHED. How often two of these threads acted on one trade within the windows above, the
  broker's handling of two closing orders for one position, and the duration of each window.

## 4. Idempotency across paths (E20)
STATUS: DONE (P7-S034 to P7-S043)

- P7-S034 TABLE (what deduplicates each repeated event, retry or callback; FACT for the mechanism, with the label of
  the consequence in the last column).

  | Repetition | Deduplicated by | Not deduplicated | Label |
  |---|---|---|---|
  | OrderFilled for one exit leg, in one process | the order monitor's refusal of COMPLETE -> COMPLETE (MON L992-994) and the untrack (MON L1020); OP's fill-map pop (OP L2295-2296) so a second event returns at OP L1776-1780 | nothing further on the A11 side | FACT |
  | OrderFilled for an exit leg after a restart | FH-37 (cited only): `rehydrate_fill_map` re-adds every leg whose orders row is PENDING, SUBMITTED, OPEN, PARTIAL or TRIGGER_PENDING, with no trade-status filter (SS L1057-1077; main.py L3955), after A12's start-up sweep has marked CANCELLED every non-terminal orders row of a CLOSED, CLOSED_MANUAL, CANCELLED or FAILED trade (main.py L3886-3893; ORC L472-516, filter L487-491); then the close CAS (OM L661, L674-694) | the exit-fill handler's steps before the close: the trade read, the costing (OP L2314-2366), and the async recorder's rows (P6-M02) | FACT; INTERPRETATION: a leg whose fill was already processed before the stop but whose row stayed non-terminal is swept before the rehydration; if the sweep failed (P7-S037), a repeated fill is processed again only up to the CAS, which refuses it |
  | Two closes of one trade by different paths (exit fill, GTT finaliser, A12's CLOSED_MANUAL) | each close is a CAS from a live set to a terminal status (OM L661; SS L2433; SS L1818); only the winner releases capital and publishes PositionClosed (OP L2379-2385 return before L2434-2486; CGM L552-556 before L567-603) | none on the A11 side | FACT; INTERPRETATION: at most one PositionClosed per trade from these three paths, because all three write a terminal status that the other two predicates exclude |
  | PositionClosed delivered to subscribers | ST: UNIQUE(trade_id, inning_number) (core/schema.sql L761; map: P6-S048), dormant | SR: no UNIQUE key and no check; every delivery inserts a `trade_slippage_log` row (SR L185-192, L190; map: P6-M02) | FACT |
  | OrderStatusChanged repeated (for example PARTIAL on every poll) | none needed for status: OM writes the same values again (OM L737-752) | the write itself repeats (map: P4-S127 as corrected) | FACT |
  | First protective placement for one entry | the ENTRY's fill-map pop under the lock (OP L1810-1813 route (b), L1943-1946 route (c)); route (a) pops without testing (OP L2099-2100; P7-S028) | no check for exit legs already at the broker or in the orders table before LIM is called (OP L2825-2908; map: P1 section 1.4) | FACT; INTERPRETATION for route (a) |
  | TGT retry, one trade | TRM: one cycle at a time (`_cycle_lock` non-blocking, TRM L260-267); per call the TGT-row guard (OP L2697-2700); the flag cleared on "placed" (TRM L330) | a lock between the two callers (TRM L313, OP L3541); P7-S024 row 3 | FACT; INTERPRETATION for the race |
  | TGT retry after the broker accepted but the row insert failed | the cancel of the new TGT (OP L2776-2778) and "failed" (OP L2779), after the insert raised (OP L2768-2775) | the attempt counter is bumped and the next cycle may place again (TRM L356) if the cancel failed (OP's cancel logs only, OP L4610-4630) | FACT; INTERPRETATION |
  | Exit retry, one trade | removal from the map under the lock before the retry runs (OP L3444-3486); the 180 s stale drop (OP L3510-3520); `MAX_RETRIES` (OP L469) | a second registration of the tick callback makes one batch fire a re-queued entry twice (map: P2-S093 as corrected) | FACT; INTERPRETATION |
  | Emergency exit | none: each caller calls it once on its failure branch (OP L2940, L3622, L3643) | no in-flight marker; EXITING is written after the order (OP L3960) | FACT |
  | GTT placement for one trade | CG's cache: a second call modifies the GTT instead of placing (CG L123-135); the cache is rebuilt from ACTIVE rows at start-up (CG L166-187) | adoption writes no cache entry (P7-S024 row 6); a cache entry lost with a failed persist is rebuilt only from rows (map: P5-S110 as corrected) | FACT; INTERPRETATION |
  | GTT exit finalisation | the CAS (SS L2430-2435) and the CLEANED write on the duplicate branch (CGM L552-556) | the alert per pass for anomalies is latched by `needs_review` (CGM L495-496, L646, L661) or by in-memory warn-once sets (CGM L100, L104), which a restart empties | FACT |
  | SmartTgtManager registration | the duplicate test (STM L260-264) and the `smart_tgt_state` primary key on trade_id (core/schema.sql L714) | n/a on the committed wiring | FACT; unreached |
  | `mark_needs_tgt_retry` called again for one trade | none | each call resets `tgt_retry_count` to 0 and restarts the backoff (SS L1646-1652) | FACT; INTERPRETATION: repeated SL-only outcomes or recovery adoptions restart the five-attempt budget |

- P7-S035 FACT (broker calls are not deduplicated by the A11 code). No A11 broker call carries an idempotency key that
  the A11 code checks: the tags passed are `trade_id` for the TGT retry (OP L2738), `EXIT_<trade_id>` for the emergency
  exit (OP L3934), "STRUCT_EXIT" for SEM (SEM L452), a caller tag for the GTT (CG L137), and the code reads no broker
  order list by tag before placing. Whether the broker rejects a duplicate by tag is A04's and the broker's (UNKNOWN /
  NOT ESTABLISHED).
- P7-S036 INTERPRETATION (writes that are idempotent by value). OM `update_order_status` (OM L726-752),
  `record_exits_verification` (OM L272-287), `set_gtt_state_status` (SS L2394-2402) and `clear_needs_tgt_retry` (SS
  L1658-1666) write the same values when repeated and have no from-state predicate; repetition changes `updated_at`
  only. `bump_tgt_retry` (SS L1668-1686) and the recorder's inserts are not idempotent by value.
- P7-S037 FACT (restart and repeated events, the boundary of FH-37). The fill-map rehydration is A10's (FH-37, cited
  only); the one fact relied on here is that it selects by order status only (SS L1074-1075), so an exit leg of a trade
  already terminal but whose orders row stayed non-terminal would be put back in the map (map: P4-S173, P4 check D7).
  Before it, on the main thread, A12's sweep marks CANCELLED every non-terminal orders row whose trade is CLOSED,
  CLOSED_MANUAL, CANCELLED or FAILED (main.py L3886-3893, before L3955; ORC L472-516, filter L487-491, UPDATE with a
  non-terminal predicate L506-510); the sweep logs and returns 0 when its read or its update raises (ORC L493-496,
  L514-516), and main.py logs any raise (main.py L3892-3893). INTERPRETATION: such a leg reaches the map only when the
  sweep failed or the trade's status is outside the sweep's list (a REJECTED* or UNKNOWN_IN_FLIGHT trade, core/schema.sql
  L157-160); a later fill of a leg of a CLOSED trade reaches `close_trade`, whose CAS refuses it, and OP logs
  "exit_fill_already_closed" and returns (OP L2379-2385); nothing is released twice.
- P7-S038 INTERPRETATION (concurrent callbacks). The callbacks that can run at once on one trade are listed in P7-S024;
  E20's "concurrent callbacks" in A11 are the order monitor's poll thread (exit fills), the live-feed consumer (exit
  retry), the TRM thread, the reconciler's threads (CGM) and, at shutdown, the main thread (route (c)). The only
  writes made atomic across them are the CAS closes (P7-S022 b, c).
- P7-S039 FACT (what is not idempotent across a restart). The exit-retry queue, CGM's pre-open queue and warn-once
  sets, STM's in-memory consecutive-failure counts (STM L195 resets them to 0 on recovery) and the TGT retry's crash
  counters (TRM L92-94, L142-181) are not persisted; their counts restart from zero in a new process.
- P7-S040 INTERPRETATION (E20 answer, P7 side). The A11 code makes a trade's close and its capital release
  idempotent across paths (CAS), makes the first protective placement single per ENTRY event (fill-map pop), and keeps
  one GTT per trade within a process (cache); it does not make the TGT retry, the exit retry, the emergency exit or the
  recorder's rows idempotent across threads or repeated events (P7-S034 rows 7 to 10, 4).
- P7-S041 UNKNOWN / NOT ESTABLISHED. Whether any event was republished in production, and whether the broker
  deduplicated any repeated order.
- P7-S042 FACT (the recorder's duplicate rows, consumer side). The three slippage tables carry no UNIQUE constraint
  (core/schema.sql L1050-1077, L1083-1115, L1123-1140) and the store's inserts have no predicate (SS L2554-2571); the
  readers that count them are A15's (map: P6-S087 as corrected).
- P7-S043 FACT (the KNOWN DEFECT test for section 4). For the reached rows, condition (b) is not established (each
  duplicate needs a repeated event or an overlap whose occurrence is runtime), so no row carries KNOWN DEFECT
  (provisional).

## 5. The consolidated handoff to A12 (G27)
STATUS: DONE (P7-S044 to P7-S053)

A12's files, per the master index (algocore_system doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/
MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md L156): orders/eod_squareoff.py, orders/mis_autosquareoff.py,
orders/order_reconciler.py (ORC), orders/closure_classifier.py, core/closure_source.py and two core timing and blocklist
files. Every row below is a pointer at the point of handoff; what A12 decides there is A12's.

### 5.1 Every point where A12 code acts on A11 state, or A11 code hands a trade, an order or a GTT to A12
- P7-S044 TABLE (handoff points; thread named per row; "A11 state" is what A11 code wrote or reads).

  | # | A12 code (pointer) | A11 state read or written | Thread | What the A11 side sees | Label |
  |---|---|---|---|---|---|
  | 1 | ORC calls CGM (A11's): `reconcile()` at start (ORC L435-439), the adoption prepass at the top of every `_reconcile` (ORC L833, L691-707), `reconcile(in_hours=True)` from the poll (ORC L669-689) | gtt_state rows, CG cache, delivery trades (P5) | main (main.py L3880, then `order_reconciler.start()` L3961 runs ORC L428-442 on main); afterwards order_reconciler_poll (ORC L446-451, L660-667) | CGM runs only inside A12's cycle; each call is wrapped and logged (ORC L438-439, L688-689, L706-707) | FACT (map: P5-S007 as corrected, P5-M04) |
  | 2 | ORC's delivery exclusion: ACTIVE gtt_state rows read (ORC L865-870; SS L2379-2382); their trades skipped in checks 1, 3, 4, 5 (ORC L882-883) and in CHECK9, G5b and the duplicate-exit check (ORC L978-981); their symbols skipped in CHECK2 (ORC L927) | gtt_state.status = 'ACTIVE' (written by CG L203-217 and CGM L234) | order_reconciler_poll; main at start | a DELIVERY trade with no ACTIVE row (a failed recreate, or a placed GTT whose row was not persisted) is not excluded (map: P5-S074 (b), (d)); `_check_stuck_exiting` (ORC L955, L1500-1551) has no delivery exclusion | FACT; INTERPRETATION for the consequence |
  | 3 | CHECK1 manual close (ORC L888-889 -> L1194-1499): CAS to CLOSED_MANUAL (SS L1794-1821, predicate L1818; call ORC L1231); cancel of non-terminal SL and TGT rows at the broker (ORC L1275 -> L1671-1763, SELECT L1696-1699) with a local CANCELLED write (ORC L1765-1786, non-terminal predicate); closure axes (ORC L1340; SS L1772-1792, COALESCE); capital release (ORC L1366); PositionClosed (ORC L1407) | trades status of an A11 trade; its SL/TGT orders rows | order_reconciler_poll; main at start | OP's fill-map entries of the cancelled legs leave the map only when the order monitor reports the cancel (OP L1942-1959); EOD legs are not in the SELECT; ORC holds no STM, CG or fill-map write (grep of ORC for `smart_tgt`, `unregister`, `.forget(`, `_fill_map`: only CHECK8's read and the G5b fallback read, row 6) | FACT |
  | 4 | Stuck-EXITING check (ORC L955 -> L1500-1551): trades EXITING with `updated_at` older than `stuck_exiting_timeout_minutes` (ORC L1522-1527; SYS L474 = 30; SS L1468-1508); broker flat -> CHECK1 (ORC L1540-1542); held -> `revert_exiting_to_open` (ORC L1553-1566; SS L1510-1532, predicate L1528) | the EXITING status written by OP `_mark_trade_exiting` (OP L3817-3829, after the emergency order, OP L3960) and by SEM `_mark_exiting` (SEM L349-363; unreached) | order_reconciler_poll; main at start | an EXITING trade left by the emergency exit is finished by its exit fill (OM L661 accepts EXITING) or by this check, not earlier than 30 minutes after the mark (map: P4-S139, P4-S140) | FACT |
  | 5 | CHECK4 partial close (ORC L911-912 -> L2351-2544): `qty_filled` CAS (ORC L2412-2416), cancel of SL/TGT rows (ORC L2506 -> L1671), no PositionClosed (docstring ORC L2385-2389) | trades.qty_filled; SL/TGT legs | order_reconciler_poll | no `needs_tgt_retry` write (git grep (D-07) of `mark_needs_tgt_retry` in ORC: L4461 only) | FACT; INTERPRETATION in P7-S047 |
  | 6 | G5b crash-recovery SL (ORC L1000-1005 -> L3159-3407): for an OPEN/PARTIAL non-delivery trade with no non-terminal SL row (SS L1750-1770); price from `trades.sl_initial` (ORC L3186); skips on an existing SL row (ORC L3200-3210), a fill younger than 10 s (ORC L174, L3224-3231), a live SL at the broker or in OP's fill map (ORC L3238-3243 -> L3425-3466; fill-map fallback under OP's `_fill_map_lock`, ORC L3447-3464), a flat broker position (ORC L3247-3255) or no LTP (ORC L3281-3285); places (ORC L3328) and inserts the SL row (ORC L3339-3342) | orders SL rows; OP's `_fill_map` (read only); `trades.sl_initial` | order_reconciler_poll; main at start | the G5b SL is not tracked by the order monitor and not put in OP's fill map (ORC holds no `order_monitor` or `track(`: git grep of ORC) | FACT; INTERPRETATION in P7-S046 |
  | 7 | Duplicate-exit invariant (ORC L1011-1016 -> L3472-3620): for each OPEN/PARTIAL non-delivery trade, SL (not for a CO trade) and TGT rows outside CANCELLED, COMPLETE, REJECTED, FAILED, EXPIRED (ORC L3470, L3517-3521); keeps the earliest-placed, cancels the others at the broker and writes CANCELLED locally (ORC L3536-3555); re-places an SL through G5b if none remains (ORC L3560-3584) | SL/TGT orders rows written by LIM, the TGT retry (OP L2769) and the exit retry (OP L3691) | order_reconciler_poll; main at start | a second TGT or SL from the races of P7-S024 rows 3 and 5 is cancelled by A12 within a cycle when both rows are live | FACT; INTERPRETATION for the effect |
  | 8 | CHECK9 missing exits (ORC L984-997 -> L2774-2962): SL row whose broker id is not in the open-order list, no completed SL/TGT/EOD row, trade still OPEN/PARTIAL (ORC L2802-2852); after a naked confirmation (ORC L2860) a soft kill and, unless an EOD MARKET row is PENDING/SUBMITTED/OPEN (ORC L2884-2892), an emergency close (ORC L2915) | orders rows of A11's legs; the EOD leg of OP's emergency exit | order_reconciler_poll; main at start | OP's emergency exit stores its leg with `order_type` LIMIT whenever an LTP is positive (OP L3903-3910, insert L3965-3975), so the guard counts it only on its MARKET fallback (map: P3-S081 for SBM's MARKET row, unreached) | FACT; INTERPRETATION in P7-S048 |
  | 9 | CHECK8 CO SL drift (ORC L1032-1047 -> L4081-4168): reads `smart_tgt_state` (ORC L4104; SS L2304) and the broker open orders (ORC L4108), alert only | STM's table | order_reconciler_poll; main at start | returns at once when the table is empty (ORC L4105-4106); rows exist only from an earlier configuration (P7-S006 row 12) | FACT |
  | 10 | In-flight entry recovery, adopt (ORC L844-845 -> L4406-4481): `adopt_recovery_trade_to_open` (ORC L4436; SS L1534-1581, predicate L1577), then `mark_needs_tgt_retry` (ORC L4461; SS L1639-1656) | trades flags read by TRM (SS L1687-1699) | order_reconciler_poll; main at start | A11's TRM receives the trade; the SL is to come from G5b in the same cycle (comment ORC L4458-4459) | FACT; INTERPRETATION in P7-S049 |
  | 11 | EOD square-off (`_fire`, eod L326-570; thread "eod_squareoff_poll", eod L308, started from main.py L4094-4100; also `fire_now` from the daily-loss callback, main.py L796-799): cancels SL/TGT rows of OPEN/PARTIAL MIS/CO trades (eod L407, L947-1025; SS L1135-1168, leg filter L1164) with a local CANCELLED write (eod L997); exits OPEN/PARTIAL MIS/CO trades with qty > 0 (eod L1027-1426; SS L1207-1250) by an order tagged "EOD_SQUAREOFF" (eod L1300-1308), tracked by the order monitor with leg EOD (eod L1312-1322) and recorded as an 'EOD' row (eod L1331-1349); runs the stale-order sweep (eod L442-444) | SL/TGT rows; trades selected by status | eod_squareoff_poll (or the daily-loss caller's thread) | DELIVERY is not touched (eod L23-24); EXITING trades are not selected; eod writes no OP fill-map entry (OP comment L403-404; grep of eod_squareoff.py for `_fill_map`: none) | FACT; INTERPRETATION in P7-S046 |
  | 12 | MIS auto-square-off (built main.py L3359-3379, started L3380; thread "mis_autosquareoff_poll", mis_autosquareoff.py L410-411): per symbol, cancels SL/TGT legs of OPEN/PARTIAL MIS trades (mis_autosquareoff.py L815, L825-839; SS L1170-1201) at the broker only, places the exit (L869), and on a failed cancel re-places the SL leg (`_restore_protection`, L917; place L1035) | SL/TGT rows (read) | mis_autosquareoff_poll | it writes no orders or trades row and tracks nothing (grep of mis_autosquareoff.py for `track(`, `insert_order`, `transaction()`, `order_monitor`: none); the cancelled legs' rows change when the order monitor reports the cancel | FACT |
  | 13 | Stale-order sweep (ORC L472-537; main.py L3886-3893 at start, eod L442-444 at EOD) | non-terminal orders rows of CLOSED, CLOSED_MANUAL, CANCELLED, FAILED trades -> CANCELLED (local only) | main; eod_squareoff_poll | runs before the fill-map rehydration at start (P7-S037) | FACT |
  | 14 | Closure classification: OM `close_trade` derives `closure_source` from the A11 exit reason (OM L105-109, L628) and validates it (OM L629-633); A12's CHECK1 writes its own (ORC L1340) | trades.closure_source | order-monitor (OP's close); order_reconciler_poll | OP passes no `closure_source` (OP L2370-2378), so the mapping decides (SL_HIT, TGT_HIT, EOD_SQUAREOFF) | FACT |

### 5.2 What the handoff means for the A11 side
- P7-S045 FACT (no code cancels an emergency exit's EOD leg). Search: git grep (D-07) of `cancel_order(` and
  `_cancel_broker_orders(` in non-test *.py, and each caller's row source read: MON L554 (ENTRY only, L550-551), L831
  (skips SL, TGT, EOD, L828-829), L922 (ENTRY, L911), L960 (exit legs exempt, L944), L1107 (exit legs exempt), L1192
  (ENTRY only); broker/position_helpers.py L98 (a CO entry); KS L1634 (SL/TGT, KS L1608); eod L885 (pending entries),
  L982 (SL/TGT, SS L1164), L1645 (eod's own phase-1 LIMITs); mis_autosquareoff.py L654 (its own PASS_1 order), L830
  (SL/TGT, SS L1200); OP L2608, L2753, L2776, L3038, L3267, L3698, L4442 (orders just placed by the same call), L3856
  (SL/TGT, OP L3836-3838), L4531 (OCO: SL/TGT and a CO entry, OP L4521-4528); ORC L1715 (SL/TGT, L1698), L3541 (SL/TGT
  duplicates); SEM L389 (SL/TGT, SEM L369-374). INTERPRETATION: an EOD leg placed by OP's emergency exit (OP L3929,
  row L3965-3975) stays at the broker until it fills or the broker ends it; locally only the stale-order sweep marks
  its row CANCELLED once the trade is terminal (P7-S044 row 13). (map: P4-S152, P7-S026)
- P7-S046 INTERPRETATION (exits placed by A12 close no trade on the A11 side in the same process). OP's
  `_on_order_filled` returns when the internal id is not in the fill map (OP L1775-1780). The EOD square-off's order is
  tracked by the monitor but not in the fill map (P7-S044 row 11), the G5b SL is neither tracked nor in the map (row 6),
  and the MIS auto-square-off's exit and restored SL are neither (row 12). Their fills therefore reach no A11 close;
  the trade stays OPEN until A12's CHECK1 finds the broker flat and writes CLOSED_MANUAL with A12's classification (ORC
  L888-889, L1231, L1340). After a restart, a non-terminal row of such a leg (an EOD row of eod_squareoff, or a G5b SL
  row) is selected by the fill-map rehydration (FH-37, cited only; SS L1057-1077) and its later fill closes the trade
  through OP with the leg's exit reason (OP L415-419). Whether A12 intends this is A12's (OPEN QUESTION for A12).
- P7-S047 INTERPRETATION (after a partial close by A12). CHECK4 cancels the trade's SL and TGT legs and leaves G5b to
  re-place the SL at the reduced quantity on a later cycle (ORC L2355-2356 docstring; L2506); it sets no
  `needs_tgt_retry`, and TRM acts only on flagged trades (SS L1687-1699). No A11 path then places a TGT for that
  trade: the trade continues SL-only until its SL fills, A12's square-off or CHECK1. (pointer; A12's decision)
- P7-S048 INTERPRETATION (CHECK9's cascade guard and the emergency exit). CHECK9 reaches a trade only while it is
  OPEN/PARTIAL (ORC L2842-2852), and the emergency exit writes EXITING after its order (OP L3960). The guard at ORC
  L2884-2892 therefore matters for an emergency LIMIT leg only in the window between OP L3929 and L3960, or when the
  EXITING write failed (OP L3826-3829 logs only); in that case the guard does not count the LIMIT row and CHECK9 may
  send A12's own emergency close for the same position (ORC L2915). CHECK9 also needs an SL row whose broker id is not
  open (ORC L2802-2818), which the emergency exit's callers (a failed first placement or exit retry, OP L2940, L3622,
  L3643) do not always leave. Occurrence UNKNOWN / NOT ESTABLISHED.
- P7-S049 INTERPRETATION (the adopt flag and TRM's first attempt). `mark_needs_tgt_retry` sets `tgt_retry_count` 0 and
  `tgt_last_retry_at` now (SS L1647-1652), so TRM finds the trade due after `backoff_base_sec * 2**0` = 30 s (TRM
  L244-257; SYS L490). If G5b has not inserted the SL row by then (any skip of row 6), `retry_tgt_for_trade` returns
  "skipped_no_sl" (OP L2689-2695) and TRM clears the flag (TRM L346-353); a G5b SL placed on a later cycle then
  leaves the trade SL-only, as in P7-S047. Occurrence UNKNOWN / NOT ESTABLISHED.
- P7-S050 FACT (A12 paths that do not select an A11 trade in EXITING). The EOD square-off's position and exit-leg
  reads take OPEN/PARTIAL only (SS L1135-1168, L1207-1250), the MIS auto-square-off's leg read likewise (SS
  L1170-1201), and ORC's checks 1 to 5, CHECK9, G5b and the duplicate-exit check work on `get_all_open_trades`
  (OPEN/PARTIAL, SS L1432-1466). An EXITING trade is handled by A12 only through the stuck-EXITING check (row 4).
  INTERPRETATION: an emergency exit in flight at the square-off time is not squared off again by A12 unless its
  EXITING write failed.
- P7-S051 FACT (threads at the boundary). A12 acts on A11 state from order_reconciler_poll (ORC L446-451), from main at
  start-up (main.py L3880, L3886-3893, L3961), from eod_squareoff_poll (eod L308) or the daily-loss caller's thread
  (main.py L796-799), and from mis_autosquareoff_poll (mis_autosquareoff.py L410-411); none of them takes an A11 lock
  except ORC's fallback read under OP's `_fill_map_lock` (ORC L3452-3455).
- P7-S052 UNKNOWN / NOT ESTABLISHED. Which of these handoffs occurred in production, and the broker's handling of a
  leg cancelled by A12 while it fills.
- P7-S053 FACT (KNOWN DEFECT test for section 5). The decisions in rows 1 to 14 are A12's (pointers); no A11 statement
  in this section is labelled KNOWN DEFECT (provisional): condition (b) is not established for P7-S046 to P7-S049
  (each needs a runtime sequence), and A12's intent is not A11's to judge.

## 6. Sources of truth and divergent updates (G28)
STATUS: DONE (P7-S054 to P7-S063)

### 6.1 What each A11 decision reads
- P7-S054 TABLE (per A11 decision: the store, memory or broker answer it reads; "event" means the order monitor's
  event payload, itself from the broker poll, A04's).

  | # | Decision (reached?) | Trade state from | Order state from | Position / quantity from | Price from | Label |
  |---|---|---|---|---|---|---|
  | 1 | First protective placement, LIMIT_TRIPLE (reached) | fill-map entry, memory (OP L1810-1811, L1943-1944) | none read before placing | event `qty_filled` (OP L2830-2831) | event `avg_fill_price`; SL and TGT from the fill-map entry (OP L2872-2880); LIM's placeability gate reads a broker quote (LIM L256) | FACT |
  | 2 | GTT placement (reached for DELIVERY) | CG cache, memory (CG L123-124) | none | the quantity passed by FEE (FEE L152-155) | triggers passed by FEE from the fill entry; a fresh broker LTP (CG L120, L236-249) for the straddle check (CG L121, L250-257) | FACT |
  | 3 | Exit-fill close (reached) | trades row (OP L2314-2324) | fill-map entry (leg, protocol) | event `filled_qty` (OP L2341) | event `avg_fill_price` (OP L2340); entry price from the trades row (OP L2323) | FACT |
  | 4 | OCO cancel (reached) | none | orders rows of the trade (OP L4510-4528) | none | none | FACT |
  | 5 | TGT retry (reached) | trades row via `get_trade_for_tgt_retry` (OP L2679-2684) | orders rows: SL (OP L2690), TGT (OP L2698-2700) | `trades.qty_filled` (OP L2683) | `entry_actual_price`, `sl_initial`, `tgt_risk_reward_applied`, `tgt_initial` from the trades row (OP L2705-2723) | FACT |
  | 6 | TRM candidate choice (reached) | trades flags (SS L1687-1699) | none | none | none | FACT |
  | 7 | Exit retry (reached) | trades row re-read (OP L3522-3530) | SL row (OP L3536) | queued `qty_filled` (OP L3560) | the tick's `last_price` as trigger only (OP L3457); placement from queued fill price and fill-entry SL (OP L3561-3581) | FACT |
  | 8 | Emergency exit (reached) | none (P7-S023) | orders rows for the resting-leg cancel (OP L3836-3838) | broker net position via `determine_close_direction` (OP L3886-3897; broker/position_helpers.py L48, A04's) | broker LTP via `get_quote_raw` (OP L3901, L4036-4058) | FACT |
  | 9 | CGM reconcile (reached) | ACTIVE gtt_state rows (CGM L128) and trades rows | broker GTT list (CGM L438) | broker holdings and positions (CGM L439-440; map: P5-S049) | exit price: broker trades, then LTP, then entry price (CGM L693-712) | FACT |
  | 10 | CGM adoption (reached) | trades rows; gtt_state | broker GTT list (CGM L174) | none | the broker GTT's own fields (map: P5-S078) | FACT |
  | 11 | SR rows (reached) | trades row on PositionClosed (SR L187, L288) | event payload on OrderFilled (SR L117) | none | broker quote for market context (SR L158-159) | FACT |
  | 12 | STM trail (no new trade) | `smart_tgt_state` (STM L171-196) | broker CO order (modify) | stored qty | candles and `quote_fn` (map: P3 section 3) | FACT; unreached for new trades |
  | 13 | BEM, SBM, SEM, ST (not reached) | as P3, P4, P6 (map) | | | | FACT for non-reach (P7-S006) |

### 6.2 State updated by more than one path, from different sources
- P7-S055 TABLE (divergent updates; each row: the state, its writers and their sources).

  | # | State | Writers and the source each acts on | Guard between them | Label |
  |---|---|---|---|---|
  | 1 | trades.status terminal | OP close from an exit-leg fill event (OM L661); CGM from the broker GTT list and holdings (SS L2433); A12 CHECK1 from broker positions (SS L1818); A12 stuck-EXITING revert (SS L1528); KS (A13's) | CAS on each terminal write (P7-S022 b, c) | FACT |
  | 2 | trades exit price and P&L | OP from the fill event (OP L2340-2366); CGM from broker trades, LTP or entry price (CGM L693-712), written only under `exit_reason LIKE 'GTT%'` (SS L2464); A12 CHECK1 (ORC L1298, L1392) | only the CAS winner writes | FACT |
  | 3 | trades.closure_source | OM `close_trade` from the A11 exit reason (OM L105-109, L628, L657); A12's classifier verdict through `set_trade_closure_axes` (ORC L1340; SS L1786-1789, COALESCE); the A12 backfill script (scripts/backfill_closure_source_w8.py L246, L308); no writer on the GTT close (SS L2430-2435, L2459-2465 set no closure_source) | COALESCE on A12's write only | FACT; INTERPRETATION: a GTT-closed trade keeps closure_source NULL unless the backfill script sets it |
  | 4 | orders.status of an exit leg | OM from each OrderStatusChanged, no status predicate (OM L737-752); A12 local CANCELLED after a broker cancel: ORC L1775-1777 (non-terminal predicate), eod L997-998 (no predicate); the sweep with no broker read (ORC L506-510, non-terminal predicate); SEM L396-402 (no predicate; unreached) | none between OM and the others | FACT; INTERPRETATION: a row written CANCELLED locally is overwritten by a later monitor report for the same broker id, and eod's write can overwrite any status |
  | 5 | trades.qty_filled | A10's entry fill; A12 CHECK4 from broker positions (ORC L2412-2416); A12 recovery adoption (SS L1534-1581) | CHECK4's CAS on the old value (ORC L2414-2416) | FACT; A11 reads it in the TGT retry (OP L2683) and G5b reads it (ORC L3187) |
  | 6 | gtt_state status | CG at placement (CG L203-217); CGM from the broker list (CGM L555, L605, L631); A19 script L345 (scripts/t2_cnc_gtt_realtest.py, on its own database per its text L487) | none (map: P5-S090) | FACT |
  | 7 | OP fill map vs orders table | puts and pops in memory (P7-S019); rows in SQLite; rebuilt from rows at start (FH-37, cited only); read by A12's G5b fallback (ORC L3447-3464) | the lock for memory only | FACT |
  | 8 | Capital release for one trade | OP (OP L2449-2458, intent from the protocol, OP L2328-2338); CGM (CGM L582-588, intent DELIVERY); A12 CHECK1 (ORC L1366) | the close CAS decides which runs (P7-S022) | FACT; the ledger is A09's |
  | 9 | Protective SL price | first placement and exit retry from the fill-map entry (OP L2875, L3580); TGT retry and G5b from `trades.sl_initial` (OP L2707; ORC L3186); CGM recreate from `gtt_state.sl_trigger` (CGM L635) | none needed while no trail runs | FACT; INTERPRETATION: on the committed wiring nothing moves a stop (STM holds no new trade, BEM not built, P7-S006), so these sources agree unless an earlier configuration's rows differ |

- P7-S056 INTERPRETATION (a DELIVERY trade closed by an OP exit leg). A DELIVERY trade reaches OP's exit-fill handler
  only through a leg in the fill map: the emergency exit's EOD leg (put at OP L3976-3984 with the entry's
  `order_protocol`) or a rehydrated row (FH-37). Its orders row carries the product the resolver gives for the
  DELIVERY intent (OP L3964; broker/product_resolver.py L12-13, "DELIVERY->CNC"), but the handler derives product
  "MIS" from the protocol LIMIT_TRIPLE (OP L425-428, L2328) and costs and releases the close as INTRADAY (OP L2338,
  L2347-2351, L2449-2458), while CGM's close of the same kind of trade uses CNC and DELIVERY (CGM L572-587). Whether
  the intent changes the release is A09's (pointer). (map: P4-S094, P4-S095, P5-S037)
- P7-S057 FACT (closure_source per close path, consolidated). OP's closes write OWN_SL, OWN_TGT or OWN_EOD from the leg
  (OP L415-419; OM L105-109, L628); OP passes no explicit value (OP L2370-2378). CGM's GTT close writes none (P7-S055
  row 3). A12's CHECK1 writes its verdict (ORC L1340). Search: git grep (D-07) of `closure_source` writers in non-test
  *.py: OM L657, SS L1788, scripts/backfill_closure_source_w8.py L246, L308 (orders/closure_classifier.py L83 builds a
  verdict, A12's).
- P7-S058 FACT (exits_verified). `trades.exits_verified` is written only by OM `record_exits_verification` (OM
  L272-287; callers OP L2547, L2970, L4348) and read only by reports/daily_trade_review.py L489, L550 (A15's per the
  master index L183); no A11 decision reads it (git grep (D-07), non-test).
- P7-S059 FACT (quantity sources, consolidated). The first placement sizes from the fill event (OP L2830-2831); the TGT
  retry from `trades.qty_filled` (OP L2683); the exit retry from the queued quantity (OP L3560); the emergency exit
  from the broker net position, falling back to its argument on a broker error (OP L3886-3897); CGM's recreate from
  the account's held quantity, not the trade's (map: P5-S075; CGM L533, L621); the exit-fill close from the fill event
  (OP L2341), closing the whole trade (map: P4-S108).
- P7-S060 INTERPRETATION (where the sources can disagree on one trade). (a) Broker position vs `trades.qty_filled`:
  after A12's CHECK4 or an external partial close the emergency exit and CGM follow the broker while the TGT retry
  follows the row; (b) order status in the table vs the broker: the TGT and exit retries trust the table's SL row
  (P7-S054 rows 5, 7) while G5b first trusts the broker's open orders (ORC L3435-3442); (c) gtt_state vs the broker
  GTT list: corrected by CGM only in hours and on its cadence (ORC L669-689), and not for a trade without an ACTIVE row
  (P7-S044 row 2); (d) the fill map vs the table: the map is the only route from a fill to a close (OP L1775-1780),
  and after a restart it is rebuilt from the table (FH-37), so an exit leg with no row (P7-S031) is closed by no A11
  code.
- P7-S061 FACT (the entry price used for P&L). The exit-fill close and the TGT retry read `trades.entry_actual_price`
  (OP L2323, L2705); the first placement and the exit retry use the entry fill event's average price held in memory
  (OP L2874, L3561). The entry row's value is written by A10's entry-fill handling (pointer).
- P7-S062 UNKNOWN / NOT ESTABLISHED. Whether the broker, the table and the fill map disagreed for any trade in
  production, and the broker's answer for an order cancelled and filled at once.
- P7-S063 FACT (KNOWN DEFECT test for section 6). P7-S056 fails condition (c) unless a DELIVERY trade's emergency exit
  ran (it needs a GTT refusal on the fill path, map: P5-S037), and condition (b) for the capital consequence is A09's;
  no statement in this section is labelled KNOWN DEFECT (provisional).

## 7. Configuration table (H29), with L1-012 and L1-013
STATUS: DONE (P7-S064 to P7-S071)

A02 keeps every key's definition. "Committed" quotes config/system_config.yaml (SYS) at the baseline; the production
value of every row is UNKNOWN / NOT ESTABLISHED (no production configuration is in the evidence). CL is
core/config_loader.py. Search scope for readers: git grep (D-07) of non-test files for the attribute name, `getattr`
strings and keyword arguments (map: P1 section 7 as corrected by P1-M03 and P1-M04, P2 section 8, P3 section 7, P4
section 10 as corrected, P5 section 9 with P5-M01, P6 section 8).

### 7.1 The table
- P7-S064 TABLE (one row per key that reaches A11 code; "unit" is how the consumer applies the value).

  | # | Key | A11 reader (file:line) | Loader default / validator | Consumer default, floor or cast | Unit at the consumer | Committed | Reached | Label |
  |---|---|---|---|---|---|---|---|---|
  | 1 | capital.sl_limit_offset_pct | main.py L3021 -> LIM (SL legs of the first placement and the exit retry); main.py L3030 -> CG `_gtt_tgt_off` (CG L75, used L118); main.py L3829-3830 -> SEM (`getattr(..., 0.005)`, SEM L125) | 0.005 (CL L346); 0 <= v < 0.10 (CL L357-363) | CG `float()` (CG L75); SEM `float()` (SEM L125); PM raises on v < 0 (PM L205-206, L246-247) | fraction: `trigger * (1 ± v)` (PM L209-212, L249-251) | 0.005 (SYS L204) | yes (SEM row no) | FACT |
  | 2 | capital.gtt_sl_limit_offset_pct | main.py L3029 -> CG `_gtt_sl_off` (CG L74, used L117) | 0.03 (CL L350); 0 < v < 0.20 (CL L365-372) | `float()` (CG L74) | fraction (PM L249-251) | 0.03 (SYS L205) | yes (DELIVERY) | FACT |
  | 3 | capital.emergency_exit_buffer_pct | main.py L3084 -> OP L624 -> OP L3905 | 0.01 (CL L351); 0 <= v < 0.10 (CL L374-380) | OP parameter default 0.01 (OP L593; PM L124); PM raises on v < 0 (PM L147-148) | fraction: `ltp * (1 ± v)` (PM L150-152) | 0.01 (SYS L206) | yes | FACT; SEM and SBM use the constant 0.01 instead (SEM L438; map: P4-S166, P3-S096) |
  | 4 | delivery_enabled | main.py L3031 -> CG L76 (stored, never read in CG; map: P5-S003) | False (CL L2037) | `bool()` (CG L76) | flag | true (SYS L155) | n/a | FACT; its other readers are A01's and A09's (main.py L2695-2698, L3458-3464; map: P5-M01) |
  | 5 | tgt_retry.enabled | main.py L3153 -> TRM L81 | True (CL L1937) | `bool()` (TRM L81); TRM default True (TRM L64) | flag | true (SYS L487) | yes | FACT |
  | 6 | tgt_retry.poll_interval_sec | main.py L3150 -> TRM L78 | 30 (CL L1938); >= 1 (CL L1942-1947) | `max(1, int(v))` (TRM L78); TRM default 30 (TRM L61) | seconds | 30 (SYS L488) | yes | FACT |
  | 7 | tgt_retry.max_attempts | main.py L3151 -> TRM L79 | 5 (CL L1939); >= 1 (CL L1949-1954) | `max(1, int(v))` (TRM L79); default 5 (TRM L62) | count | 5 (SYS L489) | yes | FACT |
  | 8 | tgt_retry.backoff_base_sec | main.py L3152 -> TRM L80 | 30 (CL L1940); >= 1 (CL L1956-1961) | `max(1, int(v))` (TRM L80); default 30 (TRM L63) | seconds, `base * 2**count` (TRM L244-246) | 30 (SYS L490) | yes | FACT |
  | 9 | smart_tgt.enabled | OP L1746-1750 (`getattr(..., "enabled", False)`, ORDER PLACED alert text only); A15's display (ops_dashboard/backend/services/capacity.py L127, L304); STM gets the literal `enabled=True` (main.py L2979) | required (CL L1687) | getattr fallback False (OP L1749) | flag | true (SYS L642) | alert text only | FACT (map: P1-M03, P3-S097) |
  | 10 | smart_tgt.trigger_pct | OP L2230 (registration argument) | required (CL L1688); 0 < v < 1 (CL L1693-1701) | `float()` (STM L274) | fraction: `distance_pct = abs(best - entry) / entry` compared with it; new SL `entry * (1 ± trigger + n*step)` (STM L507-526) | 0.005 (SYS L643) | no (P7-S006 row 12) | FACT |
  | 11 | smart_tgt.step_pct | OP L2231 | required (CL L1689); 0 < v < 1 | `float()` (STM L275); `step_pct <= 0` returns no trail (STM L515) | fraction (STM L518-526) | 0.003 (SYS L644) | no | FACT |
  | 12 | smart_tgt.volume_dependent_trails | main.py L2986 -> STM L110 | required (CL L1690) | STM default False (STM L97) | flag | false (SYS L645) | constructed; no trade | FACT |
  | 13 | smart_tgt.max_modify_failures | main.py L2987 -> STM L107 | 3 (CL L1691), no validator | `max(1, v)` (STM L107); default 3 (STM L98) | count | 3 (SYS L646) | constructed; no trade | FACT |
  | 14 | structure_exit.structure_exit_enabled | main.py L3426-3427 (`getattr(..., False)`); SEM L127-129 | False (CL L1588) | `bool(getattr(..., False))` | flag | false (SYS L634) | no | FACT |
  | 15 | structure_exit.sl_buffer_pct | SEM L131 | 0.2 (CL L1589), no validator | `float(getattr(..., 0.2))` | percent: `band * (1 ± v / 100.0)` (SEM L526-528) | 0.2 (SYS L635) | no | FACT (map: P4-S161) |
  | 16 | structure_exit.break_buffer_pct | SEM L132 | 0.0 (CL L1590), no validator | `float(getattr(..., 0.0))` | percent: `v / 100.0` (SEM L287) | 0.0 (SYS L636) | no | FACT |
  | 17 | structure_exit.require_strong_close, break_strong_close_frac, min_zone_confidence | SEM L133, L134, L130 | True; 0.6 with 0 <= v <= 1; "HIGH" in {HIGH, MEDIUM, LOW} (CL L1591-1607) | `bool()`, `float()`, `str().upper()` with the same fallbacks | flag; fraction of the candle range; label | true, 0.6, HIGH (SYS L637-639) | no | FACT (map: P4-S163 to P4-S165) |
  | 18 | shadow_tracker.enabled, max_innings, alert_per_inning | main.py L2945, L2954-2956 -> ST | required; max_innings 1 <= v <= 5 (CL L1139-1150) | ST defaults True, 3, True (ST L129-131) used by no non-test caller | flag; count; flag | false, 3, true (SYS L504-506) | constructed; dormant | FACT (map: P6-S106 to P6-S108) |
  | 19 | slippage_bands | main.py L3097 -> SR (`list(price_bands or [])`, SR L104, L109) | six labels (CL L2027-2029), no validator | `[]` when None, giving a NULL band (SR L79-80) | price-band labels, not a percentage | six labels (SYS L712-718) | yes | FACT (map: P6-S109) |
  | 20 | product_map.zerodha | ProductResolver (main.py L2349) at OP L2757, L3664, L3964 | as loaded | resolver raises for an empty code (broker/product_resolver.py L12-13) | product codes | MIS, CNC, CO, "" (SYS L157-162) | yes | FACT (map: P2-S184 (i)) |
  | 21 | order_reconciler.poll_interval_sec | ORC L663 (A12's loop that runs CGM; cadence every 60 cycles, ORC L335) | required (CL L1008) | none in A11 | seconds | 15 (SYS L469) | yes | FACT; A12's reader |
  | 22 | order_reconciler.stuck_exiting_timeout_minutes | ORC L1524 (A12's; `int(getattr(..., 30) or 30)`) | 30; >= 1 (CL L1035, L1061-1066) | `or 30` | minutes | 30 (SYS L474) | yes | FACT; A12's reader, ends an A11 EXITING state (P7-S044 row 4) |
  | 23 | strategy `tgt_risk_reward` (A07's field; strategies/schema.py L95, L229-234) | via `place()` into the ENTRY fill-map entry (OP L887, L1590-1606), then `_resolve_fill_rr` at the first placement (OP L2877-2878) and the exit retry (OP L3570-3571); the TGT retry reads `trades.tgt_risk_reward_applied` (OP L2720-2721) | default 2.0, v > 0 | OP `rr_ratio` fallback 2.0 (OP L571; OP L4153-4178) | ratio | 1.5 in 16 of 16 strategy files (map: P1-M04) | yes | FACT |
  | 24 | strategy `trailing_sl_*` (four fields) | OP L2178, L2190-2192 (BEM gate) | strategies/schema.py L105-108, no validator | `float()` (OP L2190-2192) | percent of the target distance (BEM L18-19, L52-54, L248) | set by no committed file (map: P3-S095) | no | FACT |
  | 25 | strategy `smart_tgt_enabled`, `smart_tgt_trail_trigger_pct`, `smart_tgt_trail_step_pct` | no reader outside the schema (map: P3-S095) | strategies/schema.py L99-101, L236-242 | n/a | n/a | 13 true, 3 false; 0.005, 0.003 | n/a | FACT |

### 7.2 L1-012 and L1-013
- P7-S065 FACT (L1-012: consumer-side floors, casts and fallbacks in A11 code). (a) TRM floors all three numbers with
  `max(1, int(v))` (TRM L78-80) and casts `enabled` with `bool()` (TRM L81); the loader already refuses values below 1
  (CL L1942-1961). (b) STM floors `max_modify_failures` with `max(1, v)` (STM L107), which the loader does not
  validate (CL L1691); STM casts the stored or passed `trigger_pct` and `step_pct` with `float()` (STM L190-191,
  L274-275) and returns no trail when `step_pct <= 0` (STM L515). (c) SEM replaces any missing attribute with its own
  fallback and casts each value (SEM L127-134), and main.py passes `getattr(capital, "sl_limit_offset_pct", 0.005)`
  (main.py L3829-3830). (d) ST takes the three values with no floor of its own; its defaults (ST L129-131) are used by
  no non-test caller. (e) CG casts both offsets with `float()` and `delivery_enabled` with `bool()` (CG L74-76); the PM
  helpers raise ValueError on a negative offset or buffer (PM L147-148, L205-206, L246-247). (f) SR turns a None band
  list into `[]` (SR L104, L109). (g) OP falls back to False for `smart_tgt.enabled` (OP L1749) and to 2.0 for the R:R
  (OP L4153-4178). (h) A12's reader of `stuck_exiting_timeout_minutes` adds `or 30` (ORC L1524).
- P7-S066 INTERPRETATION (L1-012: code-effective values on the committed configuration). Every committed value in
  P7-S064 passes its loader validator, so each floor and cast leaves it unchanged: TRM runs at 30 s, 5 attempts and a
  30 s base (`30/60/120/240/480`, CL L1934-1935); STM's failure limit is 3; the GTT offsets are 0.03 and 0.005; the
  emergency buffer is 0.01; the shadow tracker would allow 3 innings but is disabled; SEM's values are 0.2 and 0.0
  percent but SEM is not built. A floor changes a value only for inputs the loader also refuses (TRM) or does not
  validate (STM `max_modify_failures` <= 0 becomes 1; SEM's two buffers accept negatives, map: P4-S168). Python's
  `int()` on a float and `float()` on a string are Python semantics (INTERPRETATION).
- P7-S067 FACT (L1-013: fraction or percentage at each A11 consumer of a *_pct key). Fractions: `sl_limit_offset_pct`,
  `gtt_sl_limit_offset_pct`, `emergency_exit_buffer_pct` (PM L150-152, L209-212, L249-251), `smart_tgt.trigger_pct` and
  `step_pct` (STM L507-526; the loader's message says "0.005 for 0.5%, NOT 5 for 5%", CL L1697-1700),
  `structure_exit.break_strong_close_frac` (map: P4-S164) and CG's constant `_MIN_TRIGGER_DISTANCE_PCT = 0.0025` (CG
  L33, L258-261, printed with `:.2%`). Percentages: `structure_exit.sl_buffer_pct` and `break_buffer_pct` (divided by
  100.0 at SEM L287, L526-528) and the strategy `trailing_sl_*` fields (BEM L248; BEM L18-19). Neither: the
  `slippage_bands` labels. Each committed value agrees with its consumer's unit as a magnitude (0.005 = 0.5%, 0.03 = 3%,
  0.01 = 1%, 0.2 = 0.2%); the same suffix carries both units across keys (A02's naming).
- P7-S068 FACT (a key whose stated intent the code does not apply). `smart_tgt.enabled`'s comments say it makes
  OrderPlacer skip registration (CL L1687; SYS L642); OP's registration gate does not read it (OP L2204-2208), and the
  only readers are the alert text (OP L1749) and A15's display (map: P1-M03, P3-S097).
- P7-S069 FACT (values with no key, consolidated). OP `rr_ratio` 2.0 (OP L571), `_EXIT_RETRY_TTL_SEC` 180.0 (OP
  L450), `MAX_RETRIES` 3 (OP L469); TRM `market_hours_guard` True, `crash_alert_threshold` 3,
  `crash_realert_interval_sec` 3600 (TRM L66-68; not passed, main.py L3144-3155); STM `enabled=True` and
  `async_modify=True` (main.py L2979, L2982), executor `max_workers=2` (STM L144-147); CG
  `_MIN_TRIGGER_DISTANCE_PCT` 0.0025 (CG L33); CGM GTT caps 50 and 45 (map: P5-S104); A12's monitor cadence 60 cycles
  (ORC L335); `DEFAULT_TICK` 0.05 (PM L27); `EMERGENCY_EXIT_BUFFER_PCT` 0.01 (PM L124) used by SEM and SBM.
- P7-S070 INTERPRETATION (what the configuration does not control on the committed wiring). Whether a trade is
  trailed (STM, BEM), structure-exited or shadowed is decided by construction and the protocol, not by the keys alone:
  `smart_tgt.enabled` does not gate registration (P7-S068), the trail runs only for CO_PLUS_TGT (P7-S004), BEM is never
  constructed (P7-S006 row 13), and SEM and ST are off by their flags.
- P7-S071 UNKNOWN / NOT ESTABLISHED. The production value of every key in P7-S064 and whether any production file
  differed from the committed one.

## 8. Locks, threads, callbacks, schedulers and event ordering (H30)
STATUS: DONE (P7-S072 to P7-S079)

### 8.1 Threads, the A11 work each runs, and the locks taken
- P7-S072 TABLE (threads that run A11 code in a Live process; "reached" per P7-S006).

  | # | Thread (name, where created) | A11 work on it | Locks taken (A11's) | Reached | Label |
  |---|---|---|---|---|---|
  | 1 | "order-monitor" (MON L508-511; A04's) | OrderFilled -> OP `_on_order_filled` (OP L693, L1767-1786): first placement (GTT route included) and `_handle_exit_fill` (close, OCO cancel, capital release, PositionClosed publication); OrderPartiallyTerminated (OP L697, L1788) and OrderStatusChanged (OP L700, L1914) routes; PositionClosed's synchronous subscribers (ST L194) | `_fill_map_lock` around each get, put and pop (OP L647); `_pending_exit_retry_lock` when queuing a retry (OP L3386) | yes | FACT (map: P1-S126, P4 section 11) |
  | 2 | "live-feed-consumer" (LF L142-147; "live-feed-consumer-restarted", LF L648-653; A05's) | OP `_on_ltp_tick_for_retry` and `_retry_limit_triple_exits` (OP L3408, L3431-3489), the TGT-only call from it (OP L3541) and an emergency exit on its failure (OP L3622, L3643); `_tick_dispatcher` -> ST `on_tick` (main.py L2964-2971; ST dormant) | `_pending_exit_retry_lock` (OP L3444-3486), `_fill_map_lock` | yes (when a retry is queued) | FACT (map: P2-S094, P5 check item 3) |
  | 3 | KiteTicker callback thread (LF L378-414; A05's) | STM `on_reconnect` through the lambda (main.py L2992-2994) | STM `_lock` (STM L123) | constructed; no registered trade | FACT (map: P3-S098) |
  | 4 | "candle-store-timer" (data/candle_store.py L113-116; A05's) | STM `_on_candle_close` (STM L150-151); SEM, BEM would run here (not built) | STM `_lock`, `_pending_lock` (STM L123, L142) | constructed; no registered trade | FACT |
  | 5 | "smart-tgt-modify" executor, 2 workers (STM L144-147) | STM `_drain_modify` -> `_modify_co_sl` | STM `_pending_lock` | no trade | FACT |
  | 6 | "tgt-retry-manager" (TRM L108-112, daemon) | `run_once` -> OP `retry_tgt_for_trade` (TRM L313) | `_cycle_lock` non-blocking (TRM L98, L262-267); OP `_fill_map_lock` inside the retry | yes | FACT |
  | 7 | "order_reconciler_poll" (ORC L446-451, daemon; A12's) | CGM `adopt_orphan_gtts` and `reconcile(in_hours=True)` (ORC L691-707, L669-689), CG `place_for_fill` from CGM's recreate; A12's actions on A11 state (P7-S044) | CGM `_lock` (CGM L105) for the pre-open queue; CG `_lock` (CG L85) for the cache; ORC's non-blocking `_lock` (ORC L337, L640) covers `reconcile_once` only | yes | FACT (map: P5-S105, P5-S106 as corrected) |
  | 8 | "ev_OrderFilled" and "ev_PositionClosed" executors, one worker each (EV L290-296; SR's async subscriptions SR L113-114) | SR `_on_order_filled`, `_on_position_closed` | none (A03's transaction only) | yes | FACT (map: P6 section 9) |
  | 9 | main | start-up: CG hydration (main.py L3039), the synchronous `reconcile_once` with the adoption prepass (main.py L3880), the sweep (L3886-3893), ORC `start()` with CGM's start pass (L3961; ORC L428-442), STM `start()` recovery (L3976), TRM `start()` (L3977); shutdown: `_shutdown` (main.py L1599) including route (c) through MON `cancel_all_entry_orders` (P7-S027) | as the code called | yes | FACT |
  | 10 | A12's "eod_squareoff_poll" (eod L308) and "mis_autosquareoff_poll" (mis_autosquareoff.py L410-411); A13's flatten worker | A12 and A13 actions on A11 rows and broker legs (P7-S044 rows 11, 12; P7-S024 row 8) | none of A11's | yes | FACT (pointers) |

### 8.2 Callbacks, schedulers and dispatch mode
- P7-S073 FACT (dispatch mode). EventBus runs synchronous subscribers on the publisher's thread in registration order
  and submits asynchronous ones first to their own one-worker executors (EV L290-296, L300-338); a synchronous
  subscriber's exception is collected and re-raised to the publisher as EventDispatchError after all ran (EV L325-341).
  A11's subscriptions: OP to OrderFilled, OrderPartiallyTerminated and OrderStatusChanged, synchronous (OP L693, L697,
  L700); ST to PositionClosed and EodSquareoffComplete, synchronous (ST L194-195); SR to OrderFilled and PositionClosed,
  asynchronous (SR L113-114). The other subscribers of these events: OM to OrderStatusChanged, synchronous (OM L144),
  and the paper adapter to PositionClosed (broker/zerodha_adapter.py L477; paper only, one line per the brief).
  Search: git grep (D-07) of `subscribe(` for these five event types, non-test.
- P7-S074 FACT (event order on one thread). For OrderStatusChanged OM's handler runs before OP's, because OM is
  constructed with the bus before OP (main.py L3046-3050, L3061-3087; map: P1-S157). For OrderFilled SR's work is submitted
  before OP's synchronous handler runs, so SR's row and OP's close proceed in parallel. For PositionClosed published
  by OP (OP L2473), CGM (CGM L598) or A12's CHECK1 (ORC L1407), SR's roll-up is submitted first and ST's handler then
  runs on the publisher's thread (order-monitor, order_reconciler_poll or main). INTERPRETATION: SR's roll-up reads the
  trade row (SR L187) on its own thread with no ordering against the publisher's later writes (for OP, the OCO cancel
  and release follow the close, OP L2434-2458, and the publication is after them, OP L2473), so the row SR reads is the
  closed row.
- P7-S075 FACT (callbacks outside the bus). The live feed calls every registered tick callback in turn, each inside its
  own try that logs CRITICAL and continues (LF L602-618); OP registers `_on_ltp_tick_for_retry` once per process behind
  an unlocked flag (OP L3407-3409; map: P2-S093 as corrected); main.py registers `_tick_dispatcher` (main.py L2971).
  The candle store calls its close callbacks in a loop with a per-callback except (data/candle_store.py L364-367);
  STM registers at construction when enabled (STM L150-151). The reconnect callback is a single function (LF L248,
  L413-414) that main.py sets to a lambda calling the candle store and STM in sequence (main.py L2992-2994).
- P7-S076 FACT (schedulers that drive A11 work). TRM's loop (`_stop_event.wait(poll_interval)`, 30 s committed); A12's
  reconciler loop every `poll_interval_sec` (ORC L660-667; 15 s committed) running CGM's adoption on every cycle and
  CGM's reconcile on the first in-hours cycle and every 60th cycle after (ORC L669-689, L335); the order monitor's poll
  (A04's) for exit fills; the live feed for the exit retry; the candle store's timer for STM. No A11 module owns a
  cron entry or a timer of its own besides TRM's thread (map: P2 section 9, P5-S105).

### 8.3 What the locks do and do not cover
- P7-S077 FACT (lock scope). No A11 lock is held across a broker call: OP takes `_fill_map_lock` around single dict
  operations only (map: P1-S127), the exit-retry lock is released before the retries run (OP L3443-3489, "collect work
  under lock, execute retries outside lock", L3441-3442), CG and CGM hold their locks only for the cache and the queue
  (map: P5-S106), STM's broker call runs outside `_lock` (map: P3-S099), and TRM's `_cycle_lock` spans one whole cycle
  including broker calls but is taken by TRM alone (TRM L262-267). The one cross-module lock use is A12's read of OP's
  fill map under OP's own lock (ORC L3452-3455).
- P7-S078 INTERPRETATION (blocking). A first placement, an exit-fill close and a PositionClosed publication run on the
  order monitor's poll thread, so broker calls and rate-limiter waits inside them delay the monitor's next poll (map:
  P1-S128); a GTT recreate or an adoption delays A12's reconciler cycle; SR's work is off the publisher's thread.
  Durations: UNKNOWN / NOT ESTABLISHED (R-16 A10 AL-10 stays UNKNOWN).
- P7-S079 FACT (shared state with no lock). CGM's `_adopt_warned` and `_paper_carry_warned` (map: P5-S106), OP's
  `_ltp_callback_registered` (OP L3407-3409), STM's `_inflight_futures` (map: P3-S099) and TRM's crash counters (TRM
  L92-94, L142-181, read by `health_snapshot` on another thread, TRM L215-238) are read and written without a lock.

## 9. Restart, recovery, start-up and shutdown order (H31), with L1-002 and L1-003
STATUS: DONE (P7-S080 to P7-S089)

The orchestration is A01's (main.py, master index L57); the fill-map rehydration is A10's (FH-37, cited only: OP
L773-839, called at main.py L3955); A12's start-up steps are pointers.

### 9.1 Start-up order, as it touches A11
- P7-S080 TABLE (main.py start-up steps in order; all on the main thread; "guard" is the try around the call site).

  | # | main.py line | Step | A11 effect | Guard at the call | Label |
  |---|---|---|---|---|---|
  | 1 | L2945-2957 | ShadowTracker built | subscribes PositionClosed and EodSquareoffComplete (ST L194-195) | none | FACT |
  | 2 | L2964-2971 | `_tick_dispatcher` registered with the feed | ST `on_tick` on every tick batch once the feed runs | none | FACT |
  | 3 | L2973-2988, L2992-2994 | SmartTgtManager built | candle-close callback registered (STM L150-151); executor created (STM L144-147); reconnect lambda | none | FACT |
  | 4 | L3027-3036, L3039 | CncGttPlacer built; `hydrate_from_store()` | cache rebuilt from ACTIVE gtt_state rows (CG L166-187; read in a try, CG L173-177) | none at the call; the method's own try | FACT |
  | 5 | L3046-3050, L3061-3087 | OrderManager, OrderPlacer built | OM and OP bus subscriptions (OM L144; OP L693-700) | none | FACT |
  | 6 | L3093-3101 | SlippageRecorder built | async subscriptions (SR L113-114) | try; failure logged WARNING, non-fatal | FACT |
  | 7 | L3109-3121, L3133-3136 | CncGttMonitor built and passed to the reconciler | none until the reconciler runs | none | FACT |
  | 8 | L3143-3155 | TGTRetryManager built | none until `start()` | none | FACT |
  | 9 | L3357, L3380 | A12's MIS notifier and auto-square-off threads started | A12 may cancel A11 legs from now on (P7-S044 row 12) | none | FACT (pointer) |
  | 10 | L3807-3837 | StructureExitManager block (flag false) | not built (SYS L634) | try, logs ERROR, sets None (L3812, L3835-3837) | FACT |
  | 11 | L3866 | `eod.post_wire_init()` | A12's restart-recovery fire may run the whole square-off now (eod L182-189, L1736-1887): it cancels SL/TGT legs and exits positions before the order monitor runs | none (map: P6-S102 as corrected) | FACT (pointer) |
  | 12 | L3880 | `order_reconciler.reconcile_once()` | adoption prepass (CGM), recovery adopt with the TGT flag, CHECK1 to CHECK9, G5b, duplicate exits (P7-S044) | inside `reconcile_once` (ORC L652-654) | FACT |
  | 13 | L3886-3893 | `sweep_stale_orders()` | non-terminal rows of terminal trades -> CANCELLED (P7-S037) | try, logs ERROR | FACT |
  | 14 | L3894-3899 | kill-switch abort | `return 1`: no `_shutdown` (main.py L2187-2190 only releases the lock) | n/a | FACT |
  | 15 | L3922, L3947 | candle store started; feed connected | "candle-store-timer", "live-feed-consumer", watchdog threads (data/candle_store.py L113-116; LF L142-147, L687-692) | none | FACT |
  | 16 | L3952, L3955 | MON `rehydrate_from_store` (A04's); OP `rehydrate_fill_map` (FH-37) | non-terminal exit legs back in the fill map | none | FACT; FH-37 cited only |
  | 17 | L3958 | `_install_signal_handlers()` (L1570-1579) | from here SIGINT/SIGTERM set `_shutdown_event` | none | FACT |
  | 18 | L3960, L3961 | MON started; ORC `start()` | exit fills processed from now on; ORC runs `_check_cnc_overnight_positions` (ORC L428), CGM's start pass (L435-439), a second `reconcile_once` (L442), then the poll thread (L446-451), all but the last on main | ORC L436-439 for CGM; none at main.py | FACT |
  | 19 | L3974, L3975 | signal processor and entry gate started (A06, A07) | new entries possible from now on | none | FACT (pointer) |
  | 20 | L3976 | `smart_tgt.start()` | candle callback re-registered (STM L171); `smart_tgt_state` read (STM L173) and rows recovered (STM L175-196); a guarded LTP check per row (STM L203-204, L854-863) | none | FACT |
  | 21 | L3977 | `tgt_retry_manager.start()` | "tgt-retry-manager" thread (TRM L102-112) | none | FACT |
  | 22 | L3988-4000, L4094-4100 | webhook thread; EOD scheduler thread (A12) | A12's EOD fire on its schedule (P7-S044 row 11) | none | FACT |
  | 23 | L4249, L4252-4277 | wait; `_shutdown` | section 9.3 | n/a | FACT |

### 9.2 L1-002 and L1-003 (A11 receiving side)
- P7-S081 FACT (L1-002: which A11 start-up calls run after worker threads have started). Threads started before the
  A11 calls: A12's MIS threads at main.py L3357 and L3380, and, from step 10 on, the threads started at main.py
  L3504-3816 where their flags are on (A08, A18; A01's count); then the candle-store timer and the feed threads
  (L3922, L3947), the order monitor (L3960) and the reconciler's poll thread (L3961, ORC L446-451). A11 calls after
  them: `smart_tgt.start()` (L3976) and `tgt_retry_manager.start()` (L3977) run after the order monitor, the
  reconciler, the signal processor and the entry gate have started and after the signal handlers (L3958);
  StructureExitManager's construction and `start()` (L3817-3832) run after the A12 threads and before the feed (not
  reached at the committed configuration); `cnc_gtt_placer.hydrate_from_store()` (L3039) and the SlippageRecorder
  construction (L3093-3101) run before every `start()` in this list (git grep of main.py for `.start()`, `start_polling(`
  and `threading.Thread(` between L2180 and L3101: none).
- P7-S082 FACT (L1-002: which of them can raise). `hydrate_from_store` catches its store read (CG L173-177) and does
  nothing else that calls out; the SlippageRecorder construction is in a try (main.py L3093-3101); `TGTRetryManager.start`
  only starts a thread (TRM L102-112). `SmartTgtManager.start` has no try around its store read
  (`get_all_smart_tgt_states`, STM L173) or the `float()` and `int()` casts of each stored row (STM L186-195); its LTP
  check catches every Exception (STM L854-863). RateLimitAbortedError is an Exception (core/exceptions.py L30, L284)
  raised by the rate limiter only while it waits for tokens and `_shutdown_event` is set (broker/rate_limiter.py
  L236-245; the limiter is built with that event, main.py L2348); the only rate-limited call among these A11 steps is
  STM's LTP check, which catches it. INTERPRETATION: on the committed wiring `smart_tgt.start()` raises only on a store
  error or a stored row with a NULL or non-numeric value (Python semantics); `tgt_retry_manager.start()` only if a
  thread cannot be started.
- P7-S083 FACT (L1-002 and L1-003: what happens after a raise in a late step). Nothing in `_main_locked` catches it: the
  exception leaves `main()` through its try/finally, which releases the instance lock only (main.py L2187-2190), and
  the `__main__` block logs CRITICAL and calls `sys.exit(1)` for a TradingSystemError or `sys.exit(2)` otherwise (main.py
  L4285-4293). `_shutdown` (main.py L1599) is not called on this route. Every A11 thread is a daemon ("tgt-retry-manager",
  TRM L110-111) or an executor worker (STM L144-147; EV L290-296), and so are the order monitor, the feed and the
  candle store threads (MON L508-511; LF L142-147; data/candle_store.py L113-116).
- P7-S084 INTERPRETATION (L1-003: what stays live, and what A11 state is left). If `smart_tgt.start()` raises, TRM's
  thread, the webhook and the EOD scheduler are never started (main.py L3977-4100) while the order monitor, the
  reconciler and the signal processor are already running; the process then exits through `sys.exit` and the daemon
  threads end with the interpreter (Python semantics; whether any non-daemon thread of another topic keeps it alive is
  A01's). Left behind: in memory nothing survives the exit (fill map, exit-retry queue, STM's tracked set, CGM's queue);
  durable state is what the start-up steps already wrote (A12's closes, G5b SL rows, the adoption's TGT flags, CGM's
  gtt_state changes, the sweep's CANCELLED rows) and every order already at the broker (G5b SLs, recreated GTTs, A12's
  square-off orders), with no `cancel_all_entry_orders`, `live_feed.disconnect` or `store.close` (main.py L1768-1828 not
  reached). Bus subscriptions and the STM and tick callbacks (rows 1 to 6 of P7-S080) stay registered until the
  process ends; none is unregistered on this route.

### 9.3 Shutdown order, as it touches A11
- P7-S085 FACT (`_shutdown`, main.py L1599-1831; every step in its own try that logs ERROR). In order: the kill
  switch's flatten drain (L1643-1656); the webhook and the signal processor (L1686, L1690); A08 and A18 runners; the
  structure exit (L1737-1741; None at the committed configuration); the zone warmer (L1742-1745); the entry gate
  (L1748); SmartTgtManager (L1752-1755); TGTRetryManager (L1756-1760); the reconciler (L1761-1764); the order
  monitor's `cancel_all_entry_orders()` (L1767-1772) and `stop()` (L1773-1776); the clock probe and token monitor; the
  feed's `disconnect()` (L1787-1790); the candle store (L1791-1794); `store.close()` (L1828). The EventBus's executors
  are not shut down here (no bus argument, main.py L4252-4277).
- P7-S086 INTERPRETATION (the shutdown window across parts; M2 A05 CA-10). The A11 managers stop before the order
  monitor: STM at L1753 and TRM at L1758 (and SEM at L1739 when built), while the monitor keeps polling until L1774
  and the feed delivers ticks until L1788. Exit fills in that window are still closed by OP (its handlers are not
  stopped), the exit retry still runs on ticks, but a TGT flag set in the window (route (c), P7-S027) waits for the
  next process, and A12's reconciler is already stopped (L1762), so a G5b SL is not placed for an adoption in the
  window. SR's queued executor tasks can run after `store.close()` (L1828); its inserts then fail and return False
  (SS L2554-2571; map: P6 section 9).

### 9.4 Restart and recovery per A11 state
- P7-S087 TABLE (what a new process finds, per item; "next start" means the steps of P7-S080).

  | # | Item at the stop | Durable form | What the next start does with it | Label |
  |---|---|---|---|---|
  | 1 | Open LIMIT_TRIPLE position with resting SL/TGT | trades OPEN; orders rows SL/TGT | A12's checks at L3880 against broker positions; rows not terminal go back in the fill map (FH-37) and to the monitor (L3952); G5b places an SL if no SL row exists | FACT |
  | 2 | Protective order accepted by the broker, row not yet written | none (P7-S031) | no fill-map entry and no row: its fill closes nothing on the A11 side; A12's G5b sees it only through the broker's open orders (ORC L3435-3442) | INTERPRETATION |
  | 3 | GTT of a DELIVERY trade | gtt_state ACTIVE | CG cache rebuilt (L3039); adoption prepass at L3880; CGM's start pass at L3961 (ORC L437) | FACT |
  | 4 | Queued exit retry | none (OP L650, memory) | lost; the trade has no SL or TGT row (the first placement failed); A12's G5b may place an SL; no TGT flag is set on this route | INTERPRETATION (map: P2 section 9) |
  | 5 | Emergency exit in flight | trades EXITING; orders 'EOD' row | the EOD row returns to the fill map if not terminal (FH-37) and its fill closes the trade; otherwise A12's stuck-EXITING check after 30 minutes (P7-S044 row 4) | FACT |
  | 6 | TGT retry flag | trades `needs_tgt_retry`, count, last attempt (SS L1639-1686) | TRM resumes at L3977 with the stored count and backoff | FACT |
  | 7 | CGM pre-open queue; warn-once sets | none (CGM L94, L100, L104) | lost; a missing GTT is found again on the next in-hours pass (CGM L530-537); the alerts fire once more | INTERPRETATION |
  | 8 | `needs_review` latch | gtt_state column | kept; the row stays stood down (CGM L495-496) | FACT |
  | 9 | STM registration | `smart_tgt_state` rows | recovered at L3976 (none written on the committed wiring) | FACT |
  | 10 | Exit-fill handler stopped between the close and the capital release | trades CLOSED | no A11 code repeats the release; capital rehydration at start is A09's (main.py L2815) | INTERPRETATION (pointer) |
  | 11 | SR task queued but not run | none | lost (map: P6 section 9) | INTERPRETATION |

- P7-S088 FACT (FH-37, the only fact relied on). The rehydration selects orders rows by status only and puts SL, TGT
  and EOD legs into the fill map with the trade's protocol (OP L773-839; SS L1057-1077), after A12's sweep (P7-S037).
  The rest of FH-37 is A10's (cited only).
- P7-S089 UNKNOWN / NOT ESTABLISHED. Whether any start-up stopped part-way or any shutdown left an item of P7-S087 in
  production.

## 10. Errors: escaping exceptions and their final handlers (H32)
STATUS: DONE (P7-S090 to P7-S096)

### 10.1 Escaping paths and what each loses
- P7-S090 FACT (the classes the handlers catch). Every final handler named in P7-S091 is an `except Exception` clause,
  except OP's `except ValueError` for a double close (OP L2379-2385). BrokerError (core/exceptions.py L158),
  OrderRejectedError (L166), SLUnplaceableError (L180) and BrokerRateLimitError (L243) are TradingSystemErrors through
  BrokerError; RateLimitAbortedError (L284) is a TradingSystemError and not a BrokerError; TradingSystemError subclasses
  Exception (L30). So each of these classes is caught by every handler in P7-S091; the only class test on an A11 path is
  OP's LTP-validation test, which matches a BrokerError or OrderRejectedError with code 16418 or the words "trigger
  price" or "ltp cannot be validated" and never an SLUnplaceableError (OP L3330-3359).
- P7-S091 TABLE (each place where an exception leaves an A11 step, the handler that finally catches it, the thread, and
  what is lost on the way; "reached" as in P7-S006).

  | # | Raised at (reached?) | Route | Final handler (thread) | Lost on the way | Label |
  |---|---|---|---|---|---|
  | 1 | Exit-fill handler, steps outside its tries: `_LEG_TO_EXIT_REASON[...]` (OP L2299), `get_trade` (OP L2314), the casts at OP L2323 and L2340-2341 (reached for every exit-leg fill) | OP `_on_order_filled` (OP L1767-1786) is a synchronous subscriber; EV logs and collects the error (EV L325-336) and raises EventDispatchError (EV L338-345); MON's `_handle_complete` publishes OrderFilled outside a try (MON L999-1012) | MON poll loop's per-order except, "order_monitor.process_order_failed" (MON L623-630) (order-monitor) | the fill-map entry, already popped (OP L2295-2296); the close, the capital release, PositionClosed and the STM unregister; MON's `untrack` (MON L1020) is skipped, and later polls return at MON L993-994 because the transition to COMPLETE already happened (MON L992), so the fill is not delivered again | FACT (map: P4-M01, P4-S080) |
  | 2 | Exit-fill handler, guarded steps: cost (OP L2346-2360), `close_trade` (OP L2369-2392), OCO sibling cancel (OP L2433-2444), `release_used` (OP L2448-2468), PositionClosed (OP L2472-2486), STM and BEM unregister (OP L2508-2526) | the step's own try | OP itself (order-monitor): each step logs and continues, except `close_trade`: a ValueError returns at OP L2385 ("order_placer.exit_fill_already_closed"), any other exception returns at OP L2392 ("order_placer.close_trade_failed", CRITICAL) | cost failure: charges 0.0 (OP L2360); close failure: no sibling cancel, release or PositionClosed, and the fill-map entry is gone; release failure: capital stays used (the comment at OP L2468 names the reconciler's capital-drift check as the backstop) | FACT |
  | 3 | OrderStatusChanged subscribers: OM `_on_order_status_changed` (OM L148-171), OP `_on_order_status_changed` (OP L1914-2088, A10's) (reached on every MON transition) | OM catches its own (OM L154-171); an OP raise goes through EV (L338-345) | MON `_safe_transition`'s except, "order_monitor.status_changed_publish_failed", ERROR (MON L1343-1349) (order-monitor; main during `cancel_all_entry_orders` at shutdown, MON L553-584) | OM: that event's orders-row status write; OP, for an exit leg: only the pop and log at OP L1944-1959 | FACT (map: P1-M02) |
  | 4 | First protective placement: anything FEE, LIM or CG raises (reached for every entry fill) | `_place_limit_triple_exits`' `except Exception` (OP L2909) | OP itself: an LTP-validation error goes to the exit-retry queue (OP L2911-2919); every other exception logs CRITICAL, runs the emergency exit and fires the hard kill (OP L2921-2945); nothing is re-raised (order-monitor; main for route (c) at shutdown) | the protective legs; the emergency exit and the kill (A13's kill switch) replace them | FACT |
  | 5 | Emergency exit's price step: `marketable_limit_price` (OP L3904) lies before the exit's two tries (place OP L3926-3947; insert OP L3963-3996) (reached only through row 4 and the exit retry's failure branches, OP L3622, L3643) | leaves `_emergency_market_exit`; from row 4 it leaves the except block, so the hard kill at OP L2944 is not fired; from the exit retry it reaches row 6's handler | for row 4: the handler of the event that called the placement: MON L623-630 for OrderFilled and OrderPartiallyTerminated (MON L999-1012, L1037-1051), MON L1343-1349 for OrderStatusChanged (order-monitor; main at shutdown) | the emergency exit and the hard kill for that trade | FACT for the structure; INTERPRETATION for what can raise there (P7-S101 row 3) |
  | 6 | Exit retry: the store reads at OP L3523 and L3536 and the TGT-only call at OP L3541 lie outside a try (its placement is inside one, OP L3574-3586) (reached after an LTP-validation error) | `_retry_limit_triple_exits` called from `_on_ltp_tick_for_retry` (OP L3488-3489), a feed callback (OP L3408) | LF's per-callback except, CRITICAL (LF L605-618) (live-feed-consumer) | the entry being retried and every later entry collected in the same batch: each was deleted from the queue at OP L3485 before the loop at OP L3488-3489 | FACT (map: P2-M01) |
  | 7 | CGM payload-shape reads: `cond.get` and `len(...)` at CGM L262-265 (before the try at CGM L267-275; called at CGM L193), `(bg.get("condition") or {}).get` at CGM L738, `int(qty)` at CGM L457; `_handle_row` per row with no per-row try (CGM L144-147) (reached: CGM wired) | `adopt_orphan_gtts`, `reconcile` | ORC's excepts at L705-707 (prepass inside `reconcile_once`), L686-689 (in-hours) and L436-439 (start), each ERROR (order_reconciler_poll; main at start-up, main.py L3880 and L3961) | the rest of that pass: the later broker GTTs or gtt_state rows and the orphan sweep (CGM L150) | FACT (map: P5-M03); INTERPRETATION that the next pass repeats the work |
  | 8 | TRM cycle: the casts and `_is_due` (TRM L304-306) and `_apply_outcome` (TRM L322) lie outside the per-trade try (TRM L309-320), which turns a placer raise into "failed" (reached) | `run_once` | `_loop`'s except: `_record_cycle_failure` logs ERROR and, past the threshold, a throttled CRITICAL alert (TRM L129-138, L164-181) (tgt-retry-manager) | the later candidates of that cycle, until the next interval (TRM L138) | FACT |
  | 9 | SR handlers (reached) | EV async dispatch (EV L319) | `_run_async_handler` logs ERROR (EV L354-365) (EV executor threads "ev_OrderFilled", "ev_PositionClosed", EV L290-296) | that event's slippage row; no retry | FACT |
  | 10 | ST handlers (dormant) | synchronous subscribers of PositionClosed and EodSquareoffComplete (ST L194-195) | each publisher wraps its publish: OP L2472-2486, CGM L597-603, ORC L1406-1421 (A12's), eod L513-527 (A12's) (publisher's thread) | nothing at the committed configuration (ST returns while disabled, P7-S006 row 17) | FACT |
  | 11 | STM (reached only for recovered rows) | candle callback; modify worker | the candle store's per-callback except (data/candle_store.py L364-367) (candle-store-timer); `_drain_modify`'s except (STM L469-478) (STM executor) | that candle's evaluation; that modify | FACT |
  | 12 | Start-up: `smart_tgt.start()`, `tgt_retry_manager.start()` (main.py L3976-3977) | `main()`'s try/finally (main.py L2187-2190) | `__main__` (main.py L4285-4293) (main) | `_shutdown` is not run (P7-S083, P7-S084) | FACT |
  | 13 | Shutdown steps (P7-S085) | each step's own try | `_shutdown` (main.py L1599-1831) (main) | that step only | FACT |
  | 14 | A12's reconcile cycle (pointer) | `reconcile_once` | ORC L652-654 (main at start-up; order_reconciler_poll) | the rest of that cycle | FACT (pointer) |

- P7-S092 INTERPRETATION (rate-limit errors on the first placement and the exit retry). The rate limiter raises
  BrokerRateLimitError when its wait limit passes (broker/rate_limiter.py L191, L215) and RateLimitAbortedError when
  `_shutdown_event` is set while it waits (broker/rate_limiter.py L236-245); `_shutdown` sets that event first
  (main.py L1629), before the order monitor stops (main.py L1773-1776). Neither matches OP's LTP-validation test unless
  its text carries the keywords (P7-S090), so on the first placement either one takes row 4's emergency-exit and
  hard-kill route, and on the exit retry the failure branch (OP L3587 onward). An entry fill processed between L1629 and
  L1776 whose placement has to wait for tokens therefore ends in an emergency exit (whose own placement can abort the
  same way and return False, OP L3938-3947) and a hard kill during shutdown. Reached only if the order bucket is empty
  at that moment (UNKNOWN / NOT ESTABLISHED); the limiter is A04's and the kill switch A13's (pointers).
- P7-S093 FACT (no in-process alert from a log line). The root logger's handlers are a queue to four file handlers and
  stdout (core/logger.py L435-452); `git grep` (D-07) of `logging.Handler)` and `addHandler(` in non-test *.py finds only
  core/logger.py L452 and scripts/alert_watcher.py L479 (its own log file). So the handlers of rows 1, 3, 5, 6, 7 and 9
  write log records and send no notifier message; row 4 fires A13's hard kill (its alerting is A13's) and row 8 sends
  TRM's crash alert through its notifier (TRM L194-204, L385-394).
  Whether anything outside the process watches the log files is UNKNOWN / NOT ESTABLISHED (A15's and ops', pointer).

### 10.2 Backstops for the losses
- P7-S094 INTERPRETATION (what repairs each loss, as the code stands). Row 1: the trade stays OPEN with no fill-map
  entry; A12's CHECK1 is the path that closes it once the broker position is flat (P7-S044 row 3; P7-S046). Row 2 close
  failure: the same. Row 6: the lost retry leaves the trade with no SL or TGT row; A12's G5b may place an SL, and no TGT
  flag is set on this route (P7-S087 row 4). Row 7: the next CGM pass (in-hours cadence, ORC L682-689). Row 8: the
  next TRM cycle. Row 9: none (no retry, no durable queue). Row 5: none on the A11 side; the position stays without
  protection or kill until A12's checks or an operator act.

### 10.3 Tests and limits
- P7-S095 FACT (KNOWN DEFECT test for section 10). Row 1: OP's failure policy names a `get_trade` result of None and a
  close ValueError (OP L2284-2292) but no mechanism for a raise from `get_trade` or the casts, so condition (a) fails.
  Row 6: the retry has a mechanism for placement failure only (OP L3574-3587, try and except), so (a) fails for the store reads. Row 7:
  (a) holds (`_reconstruct_from_broker_gtt` returns None for an unparseable payload, CGM L255-282, and the caller warns
  and continues, CGM L194-200); (b) holds by Python semantics (a truthy non-dict `condition` raises AttributeError at
  CGM L262, before the try at L267); (c) holds for a malformed payload, which that step exists to reject; (d) is not
  established, because the reconciler's stated intent for a prepass failure ("a prepass failure must not stop the
  reconcile's own safety checks", ORC L691-707) is what happens. Row 5 is tested in P7-S103. No statement in this
  section is labelled KNOWN DEFECT (provisional).
- P7-S096 UNKNOWN / NOT ESTABLISHED. Whether any of rows 1 to 9 raised in production, whether a broker GTT payload
  ever had a non-dict `condition`, and whether log files were watched.

## 11. Precision, tick sources, quote keys and invalid or non-finite values (C11), with L1-054, L1-067 and L1-085
STATUS: DONE (P7-S097 to P7-S105)

The instrument cache (core/instrument_cache.py, A05's, master index L93) is loaded once (main.py L2441) and the same
object is given to the adapter (main.py L2522), STM (main.py L2989) and OP (main.py L3088); its `tick_size` returns the
stored value or raises InstrumentNotFoundError (core/instrument_cache.py L278-285). PM is A09's (index L129); the
adapter and broker/slippage_engine.py are A04's (index L84).

### 11.1 Tick sources and fallbacks (L1-054)
- P7-S097 TABLE (every tick function on an A11 path; NaN and +inf columns are INTERPRETATION, Python float semantics).

  | # | Function (reached?) | Source | Fallback and when | NaN tick | +inf tick | Label |
  |---|---|---|---|---|---|---|
  | 1 | OP `_tick_for` (OP L4026-4034), used by the emergency exit (OP L3902) (reached) | OP's cache, `tick_size` (OP L4031) | DEFAULT_TICK (PM L27) when no cache, on any exception, or unless `tick and tick > 0` (OP L4028-4034); no log | DEFAULT_TICK | kept | FACT; NaN and inf columns INTERPRETATION |
  | 2 | CG `_safe_tick` (CG L229-234) (reached for DELIVERY) | `tick_fn` = ZA `_resolve_tick` (main.py L3034; ZA L1383-1407): the cache value, else DEFAULT_TICK when no cache, on an exception, or when the value is None or `<= 0`, with one WARN per symbol (ZA L1397-1406) | CG: DEFAULT_TICK unless `float(t) > 0`, and on any exception (CG L231-234); default `tick_fn` returns DEFAULT_TICK (CG L79) | ZA keeps it, CG turns it into DEFAULT_TICK | kept | FACT; NaN and inf columns INTERPRETATION (map: P5-S017 as corrected) |
  | 3 | STM `_round_sl_to_tick` (STM L727-765) (reached only for recovered rows) | STM's cache (STM L737-739) | the literal 0.05 with a WARNING each time (STM L746-751) when no cache, on an exception, or when `tick_size <= 0` (STM L740) | kept | kept | FACT; NaN and inf columns INTERPRETATION (map: P3-S041, P3-S042) |
  | 4 | BEM `_tick_for` (BEM L104-112) (not constructed) | BEM's cache | DEFAULT_TICK as row 1 (BEM L106-112) | DEFAULT_TICK | kept | FACT (map: P3-S108) |
  | 5 | SBM `_tick_for` (SBM L72-80) (not constructed) | SBM's cache | DEFAULT_TICK as row 1 (SBM L74-80) | DEFAULT_TICK | kept | FACT (map: P3-S108) |
  | 6 | SEM `_tick_for` (SEM L647-656) (dormant; given the cache at main.py L3824 when built) | SEM's cache | DEFAULT_TICK as row 1 (SEM L650-656) | DEFAULT_TICK | kept | FACT (map: P4-S045) |
  | 7 | TRM, SR, ST, CGM | none of their own (git grep (D-07) of `tick_size`, `DEFAULT_TICK`, `_tick_for`, `round_to_tick` and `0.05` in the four files: no match); CGM re-places a GTT through CG (CGM L633), so row 2 applies; the TGT retry's prices go through FEE and LIM (A10's) | - | - | - | FACT |

- P7-S098 FACT (rounding helpers and precision; M2 A09 PD-03). A11 files round prices with PM's `round_to_tick` (PM L30-57:
  `Decimal(str(price))` divided by `Decimal(str(tick))`, quantized with ROUND_CEILING, ROUND_FLOOR or ROUND_HALF_UP and
  returned as a float; a tick `<= 0` falls back to `round(price, 2)`, PM L46-47) at BEM L280, SEM L529 and CG L115-116,
  and through PM's `calc_sl_limit_price` (BEM L281-283, SEM L565-567), `calc_gtt_limit_price` (CG L117-118) and
  `marketable_limit_price` (SBM L214-216, SEM L438). These are the round_to_tick callers in the three A11 files named by
  A09 PD-03 (git grep (D-07) of `round_to_tick`, `calc_sl_limit_price`, `calc_gtt_limit_price` and
  `marketable_limit_price` in the nine A11 files: BEM, SEM and CG call `round_to_tick` directly; SBM only
  `marketable_limit_price`). STM instead imports A04's `_round_down_to_tick` and `_round_up_to_tick` under their
  underscore names (STM L57; broker/slippage_engine.py L147-172), the same Decimal method with ROUND_FLOOR and
  ROUND_CEILING but no fallback for a tick `<= 0`. OP's emergency exit uses PM's `marketable_limit_price` (OP L3904).
  INTERPRETATION: for a finite positive tick both implementations give the same result for the same mode; each returns
  a binary float, so the value sent is the nearest float to the tick multiple (Python semantics).
- P7-S099 INTERPRETATION (L1-054 answer: where the sources differ). For a finite positive cache tick every A11 function
  returns the same tick. They differ for a symbol the cache does not hold (all fall back to 0.05; ZA warns once per
  symbol, STM warns each time, OP, BEM, SBM, SEM and CG do not log), for a NaN tick (STM and ZA keep it; OP, BEM, SBM,
  SEM and CG fall back) and for +inf (all keep it, and the Decimal rounding of P7-S098 then raises InvalidOperation:
  zero times infinity). Whether the cache can hold a NaN or infinite tick is A05's IN-03 (L1-062, not an A11 item):
  UNKNOWN / NOT ESTABLISHED here.

### 11.2 Quote keys and tick literals (L1-067)
- P7-S100 FACT (L1-067 answer). Search: `git grep` (D-07) of `NSE:`, `"NSE"` and `'NSE'` in the nine A11 files and OP.
  In the nine A11 files the only built key is SR's `f"NSE:{symbol}"`, used for the request and the lookup on one line
  (SR L159). On the A11 path in OP (A10's file, index L138) the emergency exit's `_fetch_ltp` builds it twice (OP L4051
  request, L4054 lookup); OP L4078 and L4081 are `_check_liquidity`, an entry-side check (A10's). Every other A11 quote
  read passes the bare symbol to the adapter, which builds the key itself (A04's): CG L240 (`quote_fn` =
  `broker_adapter.get_quote`, main.py L3033), CGM L705, STM L855 (main.py L2978) and SEM L638. No A11 code normalises a
  symbol before building a key. Tick literals: STM L747 is the only `0.05` used as a tick in the nine files (the other
  matches, STM L734 and L745, are a docstring and a comment); BEM, SBM, SEM and CG import DEFAULT_TICK from PM (BEM L39,
  SBM L33, SEM L61, CG L28), and OP uses it in `_tick_for` (OP L4029-4034).

### 11.3 Non-finite prices on the A11 exit paths (L1-085)
- P7-S101 TABLE (how each A11 exit path treats a NaN or +inf price from a helper or a quote; outcome columns are
  INTERPRETATION, Python float and Decimal semantics; search: `git grep` (D-07) of `isfinite`, `isnan`, `isinf` and
  `math.` in the nine A11 files, OP, FEE, LIM and PM finds none; STM imports `math` at STM L50 and uses no `math.`
  name).

  | # | Path (reached?) | Where the price comes from and its test | NaN | +inf | Label |
  |---|---|---|---|---|---|
  | 1 | First protective placement, LIMIT_TRIPLE (reached) | SL and TGT from the fill entry (A10's; derived by A09, PD-14); LIM computes the SL limit with PM's `calc_sl_limit_price` (LIM L375-377), which tests only `trigger_price <= 0` and `offset_pct < 0` (PM L201-206) | passes PM's tests; `round_to_tick` returns NaN (PM L46-57); what the adapter does with it is A04's | `round_to_tick` raises InvalidOperation; caught at OP L2909 and, not being an LTP-validation error, routed to the emergency exit and the hard kill (P7-S091 row 4) | FACT for the tests; INTERPRETATION for the outcomes |
  | 2 | GTT placement, CG `place_for_fill` (reached for DELIVERY) | SL and TGT rounded at CG L115-118; LTP from `_fresh_ltp`, kept only if `ltp and float(ltp) > 0` (CG L243), else BrokerError (CG L247); straddle and distance tests (CG L250-261) | a NaN price fails the straddle test (CG L253) and a NaN LTP fails CG L243: BrokerError either way | an infinite price raises InvalidOperation at CG L115 or L116; an infinite LTP passes CG L243 and fails the straddle test (CG L253) | FACT for the tests; INTERPRETATION for the outcomes (map: P5-S112, P5-S027 as corrected). Each raise reaches OP L2909; none matches the LTP-validation keywords (OP L3353-3357), so row 4 of P7-S091 applies |
  | 3 | Emergency exit (reached) | LTP from `_fetch_ltp`, kept only if `float(last_price) > 0` (OP L4057-4058); then `if ltp and ltp > 0` (OP L3903) | `_fetch_ltp` returns None: a MARKET order at price 0.0 (OP L3908-3910) | passes both tests; `marketable_limit_price` (OP L3904-3906) raises InvalidOperation in `round_to_tick`, outside the exit's tries (P7-S091 row 5): no emergency order, and on the first-placement route no hard kill | FACT for the tests; INTERPRETATION for the outcomes (map: P2-S199, P2-S200, P2-S146 as confirmed) |
  | 4 | Exit fill, OP `_handle_exit_fill` (reached) | `avg_fill_price` from the monitor, which substitutes the expected price unless `avg_price > 0` (MON L990, A04's); OP casts it (OP L2340) and tests nothing | replaced by the expected price at MON L990 | kept: gross P&L infinite (OP L2363-2366), passed to `close_trade`, the cost calculator and `release_used` (A10's, A04's and A09's) | FACT for the tests; INTERPRETATION for the outcomes |
  | 5 | TGT retry, OP `retry_tgt_for_trade` (reached) | stored entry price and `sl_initial` (OP L2706-2707), used only if both `> 0` (OP L2714); `calc_tgt_price` has no test (PM L100-116); `tgt_price <= 0` gives "skipped_unplaceable" (OP L2733-2734) | a stored NaN is not usable (SQLite stores a NaN REAL as NULL, which `or 0.0` turns into 0.0): no TGT price from it | an infinite stored price passes and gives an infinite TGT sent to FEE's TGT-only placement (OP L2736-2740; A10's); a raise there is caught by TRM's per-trade try (TRM L309-320) or reaches LF from the exit retry (P7-S091 row 6) | FACT for the tests; INTERPRETATION for SQLite and the outcomes |
  | 6 | GTT exit, CGM `_resolve_exit_price` (reached for DELIVERY) | broker trade price and LTP kept only if `> 0` (CGM L699-700, L708); else the entry price with no test (CGM L712) | skipped; falls to the next source | kept and used as the exit price for the P&L and PositionClosed (CGM L597-601) | FACT for the tests; INTERPRETATION for the outcomes |
  | 7 | GTT adoption, CGM `_reconstruct_from_broker_gtt` (reached) | `float()` of each broker trigger and leg price (CGM L268-271); no finite test | accepted; the sort by trigger (CGM L268) then has no defined order | accepted into the adopted gtt_state row | FACT for the code; INTERPRETATION for the outcomes |
  | 8 | SR records (reached) | event values and quote depth; only `bid > 0` is tested (SR L168) | stored as received (SQLite NULL for NaN) | stored as received | INTERPRETATION (map: P6-S129) |
  | 9 | STM, BEM, SBM, SEM (dormant or recovered rows only) | candle, LTP and stored values | no action or a raise inside the manager's handler | a raise in Decimal rounding | INTERPRETATION (map: P3-S035, P3-S042, P3-S108, P4-S181 as corrected) |

- P7-S102 INTERPRETATION (L1-085 answer). No A11 exit path tests for a non-finite value (search in P7-S101). The `> 0`
  tests (OP L3903, L4058; CG L243; CGM L699-700, L708; MON L990) drop a NaN but keep +inf; the `<= 0` tests (PM L46,
  L201, L244; STM L740) keep both. So a NaN mostly becomes "no price" (a MARKET exit, a BrokerError, a skipped source),
  while +inf either raises InvalidOperation in Decimal rounding, which OP's first-placement handler turns into the
  emergency route (rows 1 and 2) and which escapes the emergency exit itself (row 3), or flows into P&L, capital and
  records (rows 4 to 8). Whether any broker quote, fill or A09 helper produced a non-finite value is A04's and A09's
  (L1-085 is A09's PD-14).

### 11.4 Tests and limits
- P7-S103 FACT (KNOWN DEFECT test for section 11 and P7-S091 row 5). Row 3 of P7-S101: (a) holds (the `> 0` tests at
  OP L4058 and L3903 decide between LIMIT and MARKET); (b) holds by Decimal semantics for +inf; (c) fails: the tests
  exist to reject non-positive prices, and no validation step on the path exists to reject an infinite quote, which
  the A01 rule excludes (an input that no validation exists for). Rows 1, 2, 4 and 5 fail (c) the same way; rows 6 to
  8 fail (a) for a non-finite value (no mechanism); row 9 also fails (c) as unreached (P7-S007). No statement in this
  section is labelled KNOWN DEFECT (provisional).
- P7-S104 UNKNOWN / NOT ESTABLISHED. Whether the cache held a NaN, infinite or unknown-symbol tick for any traded
  symbol, whether any quote, fill or stored price was non-finite, and the adapter's handling of a NaN price (A04's).
- P7-S105 FACT (precision of stored values, for the AUDIT). The A11 paths store prices as Python floats (for example the
  GTT triggers and limits, CG L145-149; the exit price and P&L, OP L2369-2378), so a stored price is the float nearest
  to the rounded Decimal (P7-S098); no A11 path stores a Decimal or a string price (search: `git grep` (D-07) of
  `Decimal` in the nine A11 files finds none; the Decimal work is in PM and broker/slippage_engine.py).

## 12. The boundary map (H33)
STATUS: DONE (P7-S106 to P7-S108)

Owners are taken from the approved Master System Investigation Index
(doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md in
algocore_system; "index Lnn" is that file's line). A11's own files are the nine named at index L147; A11 owns no
script (index L282).

- P7-S106 TABLE (the boundary map: every call, datum, state or decision that crosses between A11 code and another
  topic's code on the paths of this synthesis; "in" means the other topic acts on A11, "out" that A11 calls or reads the
  other topic).

  | # | Topic (index line) | Direction and crossing | A11-side evidence | Other side | Where in this draft | Label |
  |---|---|---|---|---|---|---|
  | 1 | A01 (L57) | in: construction, start, stop, the shutdown event; out: the event bus and the exception classes | main.py L2945-3155 and L3807-3837 build A11 objects; L3976-3977 start STM and TRM; L1752-1760 stop them; L1629 sets `_shutdown_event` | main.py; core/events.py (EV L290-345, L354-365); core/exceptions.py | P7-S073, P7-S080 to P7-S086, P7-S090 | FACT |
  | 2 | A02 (L66) | out: configuration keys and loader validation | the readers of P7-S064; core/config_loader.py L374-379 bounds the emergency buffer | config/system_config.yaml; config/strategies/; core/config_loader.py | P7-S064 to P7-S071 | FACT |
  | 3 | A03 (L75) | out: every durable A11 state (trades and orders rows, gtt_state, smart_tgt_state, the slippage and market-context tables) through store methods; in: the restore drill lists `smart_tgt_state` (scripts/backup_restore_drill.py L57, index L290) | sections 2, 4 and 6 | core/state_store.py; core/schema.sql | P7-S009 to P7-S021, P7-S034 to P7-S043, P7-S054 to P7-S063 | FACT |
  | 4 | A04 (L84) | out: broker orders, GTT actions and quotes through the adapter; the tick resolver (main.py L3034); the close-direction helper (OP L3886-3889; broker/position_helpers.py L48-68); A04's rounding helpers (STM L57); the cost helper (CGM L44); in: the order monitor's events (MON L999-1012, L1037-1051, L1334-1342) and the rate limiter's errors | P7-S091, P7-S092, P7-S097 to P7-S101 | broker/zerodha_adapter.py, broker/order_monitor.py, broker/rate_limiter.py, broker/position_helpers.py, broker/slippage_engine.py, broker/cost_calculator.py | sections 8, 10 and 11 | FACT |
  | 5 | A05 (L93) | in: tick callbacks (the exit retry, OP L3408; the tick dispatcher, main.py L2964-2971) and candle callbacks (STM L150-151); out: instrument ticks (main.py L2441, L2522, L2989, L3088) | P7-S075, P7-S086 (M2 A05 CA-10), P7-S097 | data/live_feed.py, data/candle_store.py, core/instrument_cache.py | sections 8, 9 and 11; the F&O ban list has no A11 reader (P7-S109) | FACT |
  | 6 | A06 (L102) | none direct: A11 receives a trade only through A10's fill handling; the signal processor and the webhook start after the A11 start-up calls except STM and TRM (main.py L3974, L3988-4000) | main.py L3974-4000 | signals/ | P7-S080 | FACT |
  | 7 | A07 (L111) | none direct: the entry gate starts at main.py L3975 | main.py L3975 | screening/entry_gate.py | P7-S080 | FACT |
  | 8 | A08 (L120) | out: SEM imports `_strong_close` from sr_detector/retest_confirm.py (SEM L70) and consumes zones (dormant, P7-S006 row 15); index L120 keeps the owning logic with A11 where it is an exit manager | SEM L70 | sr_detector/ | P7-S006 | FACT |
  | 9 | A09 (L129) | out: PM's rounding and price helpers (P7-S098); the fund manager's `release_used` (OP L2448-2468; CGM L582-587); in: the SL and TGT prices A09 derives (PD-14) | P7-S056, P7-S098, P7-S101 | orders/price_math.py; capital/fund_manager.py | sections 6 and 11 | FACT |
  | 10 | A10 (L138) | in and out: the receiving side of the handoff: OP's fill map and handlers, first placement, exit retry, emergency exit, TGT retry and exit-fill close; OM's `close_trade`; FEE's GTT branch (FEE L151-153) and LIM; OP imports SR's `get_price_band` and STM (OP L247-248); FH-36, FH-37 and FH-38 cited only | sections 1 to 6 | orders/order_placer.py, orders/order_manager.py, orders/full_entry_engine.py, orders/order_protocol_limit.py | throughout | FACT |
  | 11 | A12 (L156) | in: the fourteen handoff points of P7-S044; `scripts/eod_cleanup.py` deletes `smart_tgt_state` rows whose trade is not OPEN or PARTIAL (scripts/eod_cleanup.py L185; index L311) | P7-S044 | orders/order_reconciler.py, orders/eod_squareoff.py, orders/mis_autosquareoff.py, core/closure_source.py, scripts/eod_cleanup.py | section 5 | FACT |
  | 12 | A13 (L165) | out: OP's hard kill (OP L3780-3815), CGM's soft kill (CGM L720-728; wired main.py L3114), TRM's kill-switch check (TRM L275; wired main.py L3148); in: the flatten drain at shutdown (main.py L1643-1656) | P7-S091 row 4, P7-S092 | capital/kill_switch.py | sections 9 and 10 | FACT |
  | 13 | A14 (L174) | out: notifier sends: OP's exit alert (OP L2406-2425), TRM's `_notify` (TRM L385-394), CGM's `_alert` (CGM L742-750); the notifier is a TelegramNotifier (main.py L2628) | P7-S093 | alerts/telegram_notifier.py | section 10 | FACT |
  | 14 | A15 (L183) | out: logging (core/logger.py L435-452) and effect telemetry (STM L58, TRM L46, ST L52, CG L25, CGM L42); in: readers of A11 state: reports/daily_trade_review.py L489-492 (`exits_verified`, `needs_tgt_retry`), the ops dashboard's gtt_state reader (ops_dashboard/backend/readers/db_reader.py L966-975), and scripts/reconstruct_excursions.py, named at OP L2395-2402 (index L150, L331) | P7-S058, P7-S093 | reports/, ops_dashboard/, core/logger.py, core/effect_telemetry.py | sections 6 and 10 | FACT |
  | 15 | A16 (L192) | none found: A11 owns no script, so no A11 file is scheduled (index L282) | - | - | - | FACT |
  | 16 | A17 (L201) | none found on these paths | - | - | - | FACT |
  | 17 | A18 (L219) | none direct; its runners are stopped before STM at shutdown (P7-S085) | main.py L1700-1717 (the regime runner, the portfolio allocator and the V3 chain, stopped after the signal processor at L1690 and before the structure exit at L1737-1741) | regime/, v3_chain/, allocation/ | P7-S085 | FACT (pointer) |
  | 18 | A19 (L228) | in: scripts/t2_cnc_gtt_realtest.py builds a CncGttPlacer (L583) and calls `place_for_fill` (L377, L492) (index L150, L231, L371); tests are not used as evidence here | CG L98-164 | scripts/t2_cnc_gtt_realtest.py | P7-S006 row 3 | FACT |
  | 19 | A20 (L210) | in: scripts/preflight/checks/state.py L140-152 counts trades with `needs_tgt_retry = 1` (index L358) | TRM's flag | scripts/preflight/checks/state.py | section 2 | FACT |

- P7-S107 FACT (inbound importers of A11 modules, the scope of rows 10, 18 and 1). `git grep` (D-07) of `from orders.<m>
  import` and `import orders.<m>` for the nine A11 modules in non-test *.py finds: main.py L75-77, L84-85, L3094,
  L3813 (A01); orders/full_entry_engine.py L31 and orders/order_placer.py L247-248 (A10); scripts/t2_cnc_gtt_realtest.py
  L583 (A19); no other topic imports an A11 module.
- P7-S108 FACT (where the index names no owner). Every file met on the paths of this synthesis has an owner in the
  index's Paths lines or Appendix A (rows 1 to 19); none was found without one.

## 13. Inherited items, M1 records and M2 pointers (ID -> statements)
STATUS: DONE (P7-S109 to P7-S115)

### 13.1 New facts needed for the items
- P7-S109 FACT (L1-063 to L1-066: readers of the F&O ban list). Search: `git grep` (D-07), case-insensitive, of `fno`
  and `banned` in the nine A11 files and in OP, OM, FEE and LIM: no match; repository-wide (non-test *.py and *.sql)
  `fno_ban` occurs only in the loader's model (core/config_loader.py L2025), the table (core/schema.sql L988-999), the
  dashboard's configuration view (ops_dashboard/backend/services/config_view.py L34, L257), the restore drill's table
  list (scripts/backup_restore_drill.py L67) and A05's script, whose `is_symbol_fno_banned` (scripts/fetch_fno_ban.py
  L220-234) has no non-test caller (its docstring says so, L31). No A11 entry-side or exit decision reads the list.
- P7-S110 FACT (R-11: `get_open_orders`). Search: `git grep` (D-07) of `open_orders`, `broker_orders_fn` and the
  quoted name in the nine A11 files: no match; in OP the only hit is the store's `get_open_orders_for_rehydration`
  (OP L803, FH-37). The non-test callers of the adapter's `get_open_orders` are A04's monitor (MON L122) and A12's code:
  `mis_autosquareoff.py` L628 and L999, ORC L4108 (CHECK8), and ORC's `broker_orders_fn` (wired at main.py L3134; called
  at ORC L1999, L2611, L2792, L3437, the last being G5b's SL test, P7-S044 row 6). The opening's finding stands: no A11
  caller.
- P7-S111 FACT (R-03, R-05, R-06, R-12: raw SQL and status sets in A11 files). Search: `git grep` (D-07) of
  `.execute(`, `transaction(`, `fetch_one(`, `fetch_all(` and of INSERT, UPDATE and DELETE text in the nine A11 files.
  Raw writes: SBM `_update_trade_exit` (UPDATE trades, SBM L258-269; INSERT INTO orders, SBM L271-283) and SEM
  (UPDATE trades status EXITING, SEM L352-356; UPDATE orders CANCELLED, SEM L397-402; INSERT OR IGNORE INTO orders, SEM
  L483-499): both modules are not reached at the committed configuration (P7-S006 rows 14, 15). Raw reads on reached
  paths: CGM L558 and SR L266, L275, L292; on unreached paths: BEM L406, SBM L140, SEM L369, L606, ST L280, L611, L705.
  No A11 file inserts a trades row. Status sets written as literals: BEM L409 `NOT IN ('CANCELLED','COMPLETE',
  'REJECTED','FAILED')`; SEM L75 (the same four) and L76 `('CANCELLED','FAILED','EXPIRED','COMPLETE')`, used at SEM L372
  and L609; SBM L147 and L266 trades `IN ('OPEN','PARTIAL')` and SBM L153 orders `IN ('OPEN','TRIGGER PENDING',
  'SUBMITTED','PENDING')`; CGM compares broker GTT statuses in lower case ("active" CGM L185, L326; "triggered" and
  "active" CGM L500-501). The reached A11 status writes go through store methods (P7-S009, P7-S017).
- P7-S112 FACT (R-08, R-39: the adapter at A11's call sites). The A11 constructors take the adapter untyped (`Any`;
  comments name the Zerodha adapter at BEM L74 and SEM L100), and main.py passes the one Zerodha adapter (main.py
  L3028, L3111, and to STM through `quote_fn` at L2978). Adapter methods called (git grep (D-07) of `self._adapter.` and
  the injected functions in the nine files): STM `modify_order` (STM L596) and `quote_fn` (STM L855); CG `modify_gtt`
  (CG L134), `place_gtt` (CG L137), `quote_fn` (CG L240), `tick_fn` (CG L231); CGM `get_gtts` (CGM L174, L438),
  `get_holdings` (L439), `get_positions` (L440), `get_trades` (L696), `get_quote` (L705), `delete_gtt` (L716); SR
  `get_quote_raw` (SR L159); SEM `place_order` (L445), `cancel_order` (L389), `modify_order` (L569), `get_positions`
  (L625), `get_quote` (L638); BEM `modify_order` (BEM L289); SBM `place_order` (SBM L221); TRM and ST none.

### 13.2 Answers (fields copied unchanged from ledger Revision 3; nothing reclassified)
- P7-S113 FACT (primary items and the added side).
  - L1-002  A01 C14 — The stop-signal handlers are set only after 7 to 12 threads have started; no failed start runs the shutdown routine.
    Original owner (AUDIT Owner text): A01 (A03 for the close semantics; A17 for the unit).
    Classification: ISSUE; FACT, INTERPRETATION
    Status: AGREED  |  Treatment: Group B (AGREED, 06-Nov-2026)
    Answer (P7): P7-S080, P7-S081, P7-S082, P7-S083, P7-S084. `smart_tgt.start()` and `tgt_retry_manager.start()` run after the order monitor, the reconciler, the signal processor and the entry gate have started (main.py L3960-3977); `hydrate_from_store()` and the SlippageRecorder construction run before any `start()`; StructureExitManager is not built at the committed configuration. `SmartTgtManager.start` can raise from its store read and casts (STM L173, L186-195); RateLimitAbortedError can reach only STM's LTP check, which catches it (STM L854-863). A raise ends the process through `__main__` without `_shutdown` (main.py L2187-2190, L4285-4293), leaving no in-memory A11 state and the durable writes of P7-S084.
  - L1-003  A01 C15 — The late start-up steps are unguarded; a failure there leaves the workers and the webhook server running.
    Original owner (AUDIT Owner text): A01 for the orchestration; which calls can raise is for A12, A04, A05, A06, A07, A11 and A15.
    Classification: ISSUE; FACT, INTERPRETATION
    Status: AGREED  |  Treatment: Group B (AGREED, 06-Nov-2026)
    Answer (P7): P7-S082, P7-S083, P7-S084, P7-S091 row 12. Unguarded late A11 steps: main.py L3976 and L3977. If L3976 raises, TRM's thread, the webhook and the EOD scheduler are never started, while the order monitor, the reconciler and the signal processor already run until the process exits; the bus subscriptions and the STM and tick callbacks stay registered until then.
  - L1-012  A02 K-12 — Consumer-side floors and fallbacks replace values that the loader accepts
    Original owner (AUDIT Owner text): A02 (keys; the missing loader bounds are part L's, STUDY 13.2 item 7); A06 (receiver, throttle); A11 (smart TGT); A12 (MIS).
    Classification: ISSUE; INTERPRETATION
    Status: AGREED  |  Treatment: Batch T5 group G3 (AGREED, 09-Nov-2026)
    Answer (P7): P7-S064, P7-S065, P7-S066. Floors and casts: TRM `max(1, int(v))` (TRM L78-80); STM `max(1, v)` (STM L107); SEM `getattr` fallbacks and casts (SEM L127-134); CG `float()` (CG L74-76); SR `[]` for None (SR L104, L109); OP's parameter defaults; ORC's `or 30` (A12's). At the committed values the code-effective values equal the committed ones (P7-S066).
  - L1-013  A02 K-21 — The `_pct` suffix means a fraction in some keys and a percentage in others
    Original owner (AUDIT Owner text): A02 (key names); the consumers' owners for unit handling (A08, A11, A10, A12, A18, A04).
    Classification: ISSUE; FACT
    Status: AGREED  |  Treatment: Batch T5 group G3 (AGREED, 09-Nov-2026)
    Answer (P7): P7-S064, P7-S067. Fractions: `sl_limit_offset_pct`, `gtt_sl_limit_offset_pct`, `emergency_exit_buffer_pct`, `smart_tgt.trigger_pct` and `step_pct`, `break_strong_close_frac`, CG's `_MIN_TRIGGER_DISTANCE_PCT`; percentages: `structure_exit.sl_buffer_pct` and `break_buffer_pct` (divided by 100, SEM L287, L526-528) and the strategy `trailing_sl_*` fields (BEM L248); `slippage_bands` are labels. Each agrees with its committed value's form (P7-S067).
  - L1-028  A03 R-02 — Raw `trades` status writes without a from-state predicate: the trigger stops only terminal origins, by design, so edges outside the documented transition map remain poss…
    Original owner (AUDIT Owner text): A10, A11, A12 (the writers); A03 (the trigger's storage scope; part H owns its DDL).
    Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
    Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
    Answer (P7): P7 side (P4 answers first): P7-S009, P7-S010, P7-S011, P7-S021. A11-path trades-status writes: OM `close_trade` (predicate OPEN/PARTIAL/EXITING, OM L661), SS `mark_trade_closed_gtt` (OPEN/PARTIAL, SS L2433), and the raw EXITING writes OP L3823 and SEM L354 with no from-state predicate; only the two raw writes can meet the terminal trigger, which aborts them on a terminal row (caught and logged, OP L3826-3829, SEM L358-363).
  - L1-054  A04 CG-12 — Tick rounding exists twice (the slippage module's helpers and `orders/price_math.round_to_tick`), the 0.05 fallback is resolved by seven separate tick functions and held…
    Original owner (AUDIT Owner text): A04 (the slippage module's helpers and the adapter's `_resolve_tick`); A09 (`orders/price_math.py`); A10 and A11 (the callers' own tick functions and the literal 0.05); A12 (`DEFAULT_TICK` at end of day and in the reconciler, CS-…
    Classification: ISSUE; FACT; INTERPRETATION
    Status: AGREED  |  Treatment: A04 treatment group TG27 (AGREED, 13-Nov-2026)
    Answer (P7): P7-S097, P7-S098, P7-S099. Tick sources and fallbacks per function in P7-S097; rounding helpers in P7-S098; the sources differ only for an unknown symbol (logging), a NaN tick and an infinite tick (P7-S099).
  - L1-063  A05 FB-01 — A list for the day can be stored in part with nothing to mark it: a row that fails to store is only logged, and rows the parser skips or a body cut after a complete line…
    Original owner (AUDIT Owner text): A05 (the script); A03 (the transaction helper, U-24's storage side, interface only).
    Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
    Status: AGREED  |  Treatment: A05 treatment group TG16 (AGREED, 17-Nov-2026)
    Answer (P7): P7-S109: no A11 entry-side or exit decision reads the F&O ban list at the baseline.
  - L1-064  A05 FB-02 — A second successful run on the same date replaces the rows it lists and deletes none, so the stored list can be the union of two lists; a fail-closed sentinel written by…
    Original owner (AUDIT Owner text): A05 (the script); A03 (the table and key, interface only).
    Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
    Status: AGREED  |  Treatment: A05 treatment group TG16 (AGREED, 17-Nov-2026)
    Answer (P7): P7-S109: no A11 exit decision reads the list.
  - L1-065  A05 FB-07 — UNKNOWN, with a MATCH part: the parser handles the documented format and rejects the documented bad bodies; what it does with forms outside that format (a leading byte-o…
    Original owner (AUDIT Owner text): A05.
    Classification: UNKNOWN / NOT ESTABLISHED; FACT; INTERPRETATION; HISTORICAL
    Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
    Answer (P7): P7-S109: as FB-01; A05's UNKNOWN stays UNKNOWN / NOT ESTABLISHED.
  - L1-066  A05 FB-14 — Readers of the list; equity trading unaffected (D6; A03 H-17's A05 side)
    Original owner (AUDIT Owner text): A05; A03 (H-17 unchanged); A07, A11 (any future gating)
    Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
    Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
    Answer (P7): P7-S109: the A11 readers of the list are none.
  - L1-067  A05 XC-04 — Symbol text, `NSE:<symbol>` quote keys and the 0.05 tick fallback are each handled separately at several sites; no shared helper normalises a symbol or builds a key
    Original owner (AUDIT Owner text): A05 (the cache, the refresh, the daily script, the ban-list parser and the alias tool); A04 (the adapter's keys); A06 (the webhook); A09 (`DEFAULT_TICK`); A10, A11, A12, A13 and A19 (their own keys, literals and fallbacks).
    Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
    Status: AGREED  |  Treatment: A05 treatment group TG17 (AGREED, 17-Nov-2026)
    Answer (P7): P7-S100. A11 builds `NSE:<symbol>` keys only in SR (SR L159) and, on the A11 path in OP, in the emergency exit's `_fetch_ltp` (OP L4051, L4054); every other A11 quote read passes the bare symbol to the adapter; the only tick literal is STM's 0.05 (STM L747), the rest use DEFAULT_TICK.
  - L1-085  A09 PD-14 — Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` returns NaN or infinity past its `<= 0` reject, against the M-4 comment's "inva…
    Original owner (AUDIT Owner text): A09 (the functions); A06 (the receiver and the routing; WA-07 unchanged); A07 (screening, interface); part PS (the sizer's handling, cited); A10, A11 and A12 (the exit callers; handoff).
    Classification: ISSUE (latent), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) no A09-side function refuses a non-finite price, and several ret…
    Status: OPEN QUESTION  |  Treatment: A09 batch 2, group PD-E, T3: treatment OPEN (Open Issues Register A09-41)
    Answer (P7): P7-S101, P7-S102, P7-S103, P7-S091 row 5. No A11 exit path tests for a non-finite value; `> 0` tests drop a NaN and keep +inf; an infinite price raises InvalidOperation in Decimal rounding (routed to the emergency exit on the first placement, escaping the emergency exit itself) or flows into P&L and records.
- P7-S114 FACT (M1 records allocated to P7; each keeps its topic, ID, owner, classification and status).
  - R-01  A02 T-07 [record L1058; AFR L260] ISSUE; FACT; INTERPRETATION | AGREED
    Owner text: A02 (schema and files); consumers A06, A10, A11.
    A11 side (P7): P7-S064, P7-S067: at each A11 consumer the `_pct` value's unit (fraction or percentage), with the dividing line (SEM L287, L526-528; BEM L248).
  - R-03  A03 H-09 [record L840; AFR L391] ISSUE; FACT; INTERPRETATION | AGREED
    Owner text: A03; A10, A11, A12 (the transitions).
    A11 side (P7): P7-S009, P7-S021, P7-S111: the A11 paths insert no trades row (P7-S111); of their status UPDATEs only the raw EXITING writes OP L3823 and SEM L354 can meet the trigger.
  - R-05  A03 R-01 [record L2406; AFR L461] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED
    Owner text: A10 (OrderManager and the order placer); A11, A12, A13 (their raw writers); A03 (storage).
    A11 side (P7): P7-S111, P7-S009: raw `trades` and `orders` SQL in the nine A11 files is in SBM (L258-283) and SEM (L352-356, L397-402, L483-499), both not reached at the committed configuration; on the A11 path in OP the raw writes are `_mark_trade_exiting` (OP L3823) and the CO-only trail-count copy (OP L2494-2502).
  - R-06  A03 R-09 [record L2518; AFR L469] ISSUE; FACT; INTERPRETATION | AGREED
    Owner text: A12, A11, A13, A10 (the sets); A03 (the stored vocabulary).
    A11 side (P7): P7-S111: the status sets written as literals in A11 raw SQL (BEM L409; SBM L147, L153, L266; SEM L75-76, L372, L609) differ from one another; all are on paths not reached at the committed configuration.
  - R-08  A04 CL-17 [record L732; AFR L712] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED
    Owner text: A04 (the adapter contract); the consumers' owners for their annotations and branches (A10, A11, A12, A13; A01 for `main.py`).
    A11 side (P7): P7-S112: A11 constructors type the adapter as `Any` with comments naming the Zerodha adapter (BEM L74, SEM L100); main.py passes the one Zerodha adapter (main.py L3028, L3111).
  - R-11  A04 RD-07 [record L2698; AFR L798] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED
    Owner text: A04 (part RD, the filter); A11, A12 and part MO for the callers' decisions (boundary).
    A11 side (P7): P7-S110: no A11 file calls `get_open_orders` in any form; the A12 callers that act on A11 trades are named there.
  - R-12  A04 MO-25 [record L4099; AFR L858] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED
    Owner text: A04 (the monitor's, the state machine's and the adapter's sets; the mapping); A10, A11, A12, A13, A20 (their sets, boundary); A03 (the stored vocabulary).
    A11 side (P7): P7-S111: A11's own sets (as R-06) and CGM's broker GTT status words in lower case (CGM L185, L326, L500-501); the trades, orders and gtt_state sets A11 writes are listed in P7-S009, P7-S014 and P7-S017.
  - R-14  A05 IN-09 [record L1928; AFR L1024] UNKNOWN / NOT ESTABLISHED | UNKNOWN / NOT ESTABLISHED (no treatment)
    Owner text: A05 (the contract); the consumers' owners (A04, A06, A08, A09, A10, A11).
    A11 side (P7): P7-S097, P7-S099: for a symbol missing from the cache every A11 tick function falls back to 0.05, with different logging (ZA once per symbol; STM every time; OP, BEM, SBM, SEM and CG none). The record stays UNKNOWN / NOT ESTABLISHED; this is A11-side evidence only.
  - R-16  A10 AL-10 [record L1800; AFR L1888] UNKNOWN / NOT ESTABLISHED. (AUDIT line 1808) | UNKNOWN / NOT ESTABLISHED (no treatment)
    Owner text: A10 (its handlers' runtime); A04, A09, A11 for their sides.
    A11 side (P7): P7 side (P4 first): stays UNKNOWN / NOT ESTABLISHED. A11-side code facts on the fill lifecycle's failure routes: P7-S091 rows 1 to 3 (an exception in a fill or status handler, what is lost); runtime occurrence: P7-S033, P7-S041, P7-S096.
  - R-17  A01 S-28 [table L521; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: A01 (call site); A05, A11
    A11 side (P7): P7-S080 rows 1 to 4, P7-S006: the A11 constructions on the A05 side (ShadowTracker and the tick dispatcher, main.py L2945-2971; SmartTgtManager with the candle store, L2973-2994).
  - R-18  A01 S-29 [table L522; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: A01 (call site); A04, A10, A11, A12
    A11 side (P7): P7-S080 rows 4 to 10, P7-S006: CncGttPlacer with the adapter (main.py L3027-3039), CncGttMonitor and its hand-over to the reconciler (L3109-3136), TGTRetryManager with the placer (L3143-3155), StructureExitManager (L3807-3837).
  - R-20  A02 K-47 [table L2314; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: A09, A10, A11, A13
    A11 side (P7): P7-S064 rows 1 to 3: the A11 readers of `capital` keys are `sl_limit_offset_pct`, `gtt_sl_limit_offset_pct` and `emergency_exit_buffer_pct` (SYS L204-206).
  - R-26  A03 H-28 [table L1056; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: A03; A10, A11, A12
    A11 side (P7): P7-S009, P7-S011, P7-S021.
  - R-35  A03 R-25 [table L2631; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: A10, A11, A12, A13
    A11 side (P7): P7-S009 rows 2 and 4, P7-S021: OP catches the abort and logs WARNING (OP L3826-3829); SEM catches it and logs ERROR (SEM L358-363).
  - R-36  A03 R-42 [table L2648; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: A06, A09, A10, A11, A12, A13
    A11 side (P7): P7-S054 (every A11 decision's reads), P7-S106 row 12 (TRM's kill-state read, TRM L275).
  - R-39  A04 CS-18 [table L3184; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: A11
    A11 side (P7): P7-S112, P7-S100: the adapter methods each A11 file calls, with lines.
  - R-54  A10 AX-10 [table L2101; not in AFR] MATCH (AUDIT table; not in AFR)
    Owner text: MATCH: the rebuild does what its docstring states, in the stated order. Counted elsewhere: the dropped post-restart entry events and the PENDING_FILL / UNKNOWN_IN_FLIGHT trades no start-up query reads (A10-AP-27, part A…
    A11 side (P7): P7-S087, P7-S088, P7-S037: what a restart finds per A11 state, and A12's sweep before the fill-map rehydration (FH-37 cited only).
- P7-S115 FACT (M2 pointers, plan annex 3).
  - A05 CA-10 (A11 managers stopped early; main.py L1739, L1753): P7-S085, P7-S086, P7-S027. SEM stops at main.py
    L1739 (when built), STM at L1753 and TRM at L1758, before the order monitor at L1774 and the feed at L1788.
  - A09 PD-03 (round_to_tick callers in three A11 files): P7-S098. BEM L280, SEM L529, CG L115-116 call it directly;
    PM's helpers that call it are used at BEM L281-283, SEM L438 and L565-567, SBM L214-216 and CG L117-118.

## 14. What static evidence cannot establish (H34) and points for the AUDIT
STATUS: DONE (P7-S116 to P7-S118)

No ISSUE or MATCH classification is made here; the points are for the AUDIT, where the KNOWN DEFECT test is applied.
No statement in this draft carries the KNOWN DEFECT (provisional) label (P7-S032, P7-S043, P7-S053, P7-S063, P7-S095,
P7-S103).

### 14.1 What static evidence cannot establish (H34), consolidated across parts
- P7-S116 UNKNOWN / NOT ESTABLISHED (cross-part runtime facts; each stays UNKNOWN). (1) The production configuration
  and whether it equalled the committed one, including the switches of P7-S005 (P7-S008, P7-S071). (2) Whether any
  DELIVERY entry, LTP-validation error, exit retry, emergency exit or hard kill occurred, and whether
  `smart_tgt_state` held rows at any start (P7-S008). (3) Whether two paths acted on one trade within the windows of
  P7-S024 (P7-S033). (4) Whether any event was published twice, and the broker's handling of a repeated or crossing
  action (P7-S041). (5) Which A12 handoffs of P7-S044 occurred (P7-S052). (6) Whether the broker, the tables and the
  fill map disagreed for any trade (P7-S062). (7) The duration of the synchronous work on the order monitor's thread
  and of rate-limiter waits (P7-S078; R-16 A10 AL-10 stays UNKNOWN). (8) Whether a start-up stopped part-way or a
  shutdown left any item of P7-S087 (P7-S089), and whether an entry fill was processed in the shutdown window of
  P7-S092. (9) Whether any escaping exception of P7-S091 occurred, whether a broker GTT payload had another shape, and
  whether the log files were watched (P7-S093, P7-S096). (10) Whether a NaN, infinite or unknown-symbol tick or a
  non-finite price reached an A11 path (P7-S104). (11) Whether the production database carries the trigger and CHECK
  constraints that this draft reads from core/schema.sql (section 2's method note, P7-S021; map: P2-S206 (i)).
- P7-S117 FACT (the parts' own H34 lists stand as their records; cited as the map, not copied). P1-S158; P2-S206 and
  the HISTORICAL legacy texts of P2-S207; P3-S115 to P3-S118; P4-S185; P5-S117; P6-S137. Nothing in this synthesis
  turns any of them into a FACT.

### 14.2 Points for the AUDIT (cross-part; listed, not classified)
- P7-S118 OPEN QUESTION (each point names the P7 statements it rests on; the parts' own indexes stand as well: P1-S159,
  P2-S208, P3-AP01 onward, P4-S186 and P4-S187, P5-S118, P6-S138 and P6-S139).
  1. An exception outside the exit-fill handler's tries leaves the trade open with no fill-map entry and no redelivery;
     the handler's failure policy names a None trade and a double close only (P7-S091 rows 1 and 2, P7-S095).
  2. One exception in a fired exit retry loses every entry collected in that batch (P7-S091 row 6).
  3. The emergency exit's price step lies outside its tries; an infinite LTP leaves no emergency order and, on the
     first-placement route, no hard kill (P7-S091 row 5, P7-S101 row 3, P7-S103).
  4. CGM's payload reads before the parse step's try abort the whole pass, against "Returns None if unparseable"
     (P7-S091 row 7, P7-S095).
  5. Rate-limit errors during shutdown route a first placement to the emergency exit and the hard kill (P7-S092).
  6. Logged-only handlers raise no operator alert in-process (P7-S093).
  7. CHECK9's cascade guard counts only EOD MARKET rows, while the emergency exit stores a LIMIT row when it has an LTP
     (P7-S044 row 8, P7-S048).
  8. A DELIVERY trade closed by an OP exit leg is costed and released as MIS/INTRADAY (P7-S056).
  9. GTT closes leave `closure_source` NULL (P7-S057).
  10. The recovery adopt's TGT flag is cleared by TRM's first attempt ("skipped_no_sl") before G5b places an SL
      (P7-S049).
  11. CHECK4 leaves a partially closed trade SL-only (P7-S047); exits placed by A12 close no trade on the A11 side
      until CHECK1 marks it CLOSED_MANUAL (P7-S046).
  12. The A11 managers stop before the order monitor and the feed; SR's queued tasks can run after `store.close()`
      (P7-S086).
  13. The raw EXITING writes carry no from-state predicate (P7-S009, P7-S021).
  14. The tick sources differ for NaN, infinite and unknown-symbol ticks, and two rounding implementations coexist
      (P7-S097 to P7-S099).
  15. No A11 exit path tests for a non-finite price (P7-S102).
  16. `smart_tgt.enabled`'s stated intent is not applied (P7-S068).
  17. Status sets written as literals differ between A11 modules (P7-S111; unreached modules).
  18. A broker action precedes its local record on every A11 placement, so a stop between them leaves an order the
      process does not know (P7-S031, P7-S087 row 2).

## 15. Cross-part scope questions and open points
STATUS: DONE (P7-S119 to P7-S133)

Each scope question is taken as its part's check leaves it. P7 records the cross-part facts it needs, proved again
from the code, and answers none of them: every decision stays open, and where Rama must decide the line says OPEN FOR
RAMA.

### 15.1 The parts' scope questions
- P7-S119 OPEN QUESTION (P2 SQ-1, with P2-M02 and P5 SQ-1 as corrected by the P5 check; one route). Facts: the TGT-only
  chain has no protocol and no DELIVERY test (FEE `place_deferred_tgt_only`, FEE L213-236, call L232-236; called from
  OP L2736-2740), while FEE's comment calls its DELIVERY branch "the SINGLE centralized gate" for "full / partial /
  retry" (FEE L146-151). `retry_tgt_for_trade` takes the intent from the stored ENTRY product (OP L2708-2709) and
  registers the retried TGT as "LIMIT_TRIPLE" (OP L2788-2794); its guard 1 needs a non-terminal SL row (OP L2687-2695),
  and the GTT route writes no day-leg row (OP L2530-2537). A DELIVERY trade can get an SL row from A12's G5b (ORC
  L3327-3342) and the TGT flag from A12's recovery adoption, which makes no protocol test (ORC L4458-4463); a trade in
  the exit-retry queue has no ACTIVE gtt_state row, so it is outside A12's delivery exclusion (ORC L865-870, L978-981),
  and the exit retry's SL test reads only the orders table (OP L3536). INTERPRETATION: a DELIVERY trade reaches the
  TGT-only placement, as a day LIMIT order, only through those A12 writers; whether it did is UNKNOWN / NOT
  ESTABLISHED. The route touches P2, P5 and A12 (P7-S044 rows 6 and 10, P7-S049). OPEN FOR RAMA: which part or topic
  follows a DELIVERY trade into the TGT-only route.
- P7-S120 OPEN QUESTION (P2 SQ-2). Facts: the H-3 comment names "a G5b recovery SL placed while this retry waited for
  a tick" (OP L3532-3535); the exit retry's test is `get_sl_order_for_trade` (OP L3536), a read of the orders table;
  G5b writes its SL row after placing it and registers no fill-map entry (P7-S044 row 6). P7 has consolidated the
  interplay as a pair in P7-S024 row 5 and in P7-S034; G5b's own decision stays A12's. OPEN FOR RAMA: whether that
  consolidation is enough or A12's study takes the G5b side further.
- P7-S121 OPEN QUESTION (P3-SQ1). Facts: neither BEM nor SBM is constructed on the committed wiring (P7-S006 rows 13
  and 14), and BEM's own docstring says so (BEM L394-396); every BEM and SBM path fails KNOWN DEFECT condition (c)
  (P7-S007). OPEN FOR RAMA: whether the AUDIT compares their internals with intent.
- P7-S122 OPEN QUESTION (P3-SQ2). Facts: SBM's row is leg 'EOD', type 'MARKET', status 'PENDING' (SBM L276-277), which
  CHECK9's cascade guard counts (ORC L2886-2891); OP's emergency row is a LIMIT when an LTP is found (OP L3903-3910,
  stored at OP L3965-3975), which the guard does not count (P7-S044 row 8, P7-S048). P7 has recorded the cross-part
  facts; what CHECK9 then does is A12's. OPEN FOR RAMA: whether the interplay is A12's to examine or stays in P7's
  record.
- P7-S123 OPEN QUESTION (P3-SQ3). Facts: STM sends its trailed stop through the adapter's `modify_order` (STM L596;
  P7-S112) with the price from its own trail arithmetic (STM L503-526); the broker's treatment of a stop beyond the
  last price is A04's contract and runtime (UNKNOWN / NOT ESTABLISHED; map: P3-S116; P7-S117). OPEN FOR RAMA: whether the split (request side in A11,
  broker side in A04 and H34) is the intended one.
- P7-S124 OPEN QUESTION (P3-SQ4). Facts: `SlBreachMonitor(` has no non-test caller (P7-S006 row 14); SBM defines
  `set_token_map` (SBM L69), and the only non-test `set_token_map(` call is the candle store's (main.py L3946; search:
  `git grep` (D-07) in non-test *.py). OPEN FOR RAMA: whether recording the docstring's route without designing one is
  the intended depth.
- P7-S125 OPEN QUESTION (P3-SQ5, with P3-S113 as corrected). Facts: OP imports `new_trade_id` (OP L232) and uses it
  nowhere else in OP; OP4's text (OP L21) is right about the chain, because `place()` gets the id from OM
  `create_trade`, which assigns `new_trade_id()` (OM L200, L208). OP is A10's (index L138). OPEN FOR RAMA: whether a
  record at A11's side is enough for L1-009.
- P7-S126 OPEN QUESTION (P4 SQ-1). Facts: SEM is not built at the committed configuration (SYS L634; P7-S006 row 15);
  its flatten order goes to the adapter directly (SEM L445) and SEM never touches OP's fill map (search: `git grep`
  (D-07) of `fill_map`, `order_placer` and `_placer` in SEM: no match), so in-process its fill closes no trade in A11
  code; A12's stuck-EXITING check ends the EXITING state (ORC L1500-1566; P7-S044 row 4), and after a restart the
  rehydration may return the EOD row to the fill map (FH-37, cited only). OPEN FOR RAMA: whether the end-to-end outcome
  of a structure exit is followed inside A11 or left to A12.
- P7-S127 OPEN QUESTION (P4 SQ-2). Facts: an exit leg's orders row receives its fill figures only from OM's
  OrderStatusChanged handler, which copies the event's `qty_filled` and `avg_fill_price` (OM L154-163); MON uses its
  final figures for OrderFilled only (MON L989-1012); OP's exit-fill handler writes the trades row, not the orders row
  (P7-S009). MON is A04's (index L84), OM A10's (index L138). OPEN FOR RAMA: whose examination the row's content is.
- P7-S128 OPEN QUESTION (P4 SQ-3). Facts: an exit leg the broker reports with an unmapped status stays watched with a
  WARNING on each poll (MON L785-790); SL, TGT and EOD legs are skipped by the monitor's force-close pass (MON
  L827-829), its stuck-PARTIAL fallback (MON L943-944) and its fill timeout (MON L1085-1086); A12's start-up sweep cancels non-terminal rows only for terminal trades (P7-S037). OPEN FOR RAMA: whether
  the plan places the end of such a leg (A04, A12) or A11 stops at the recorded consequence.
- P7-S129 OPEN QUESTION (P5 SQ-2). Facts: OP tests `is_gtt` on the first placement and the exit retry (OP L2951,
  L3652) but not in `_place_co_tgt_exit` (OP L3128 onward), which a new trade never reaches (P7-S004); KNOWN DEFECT
  conditions (a) and (c) fail (map: P5-S122 as confirmed, P5-S038). OPEN FOR RAMA: whether the plan places a check of
  whether any documented option can set CO_PLUS_TGT for a DELIVERY strategy.
- P7-S130 OPEN QUESTION (P5 SQ-3, as corrected by the P5 check). Facts: the exit-retry queue is memory only (OP L650),
  so a DELIVERY trade queued at a stop is found by no A11 code (P7-S087 row 4); a GTT placed without its gtt_state row
  is met by CGM's adoption prepass (CGM L159-253) and logged by the orphan sweep (CGM L339-346); A12's
  `_check_cnc_overnight_positions` reads broker positions only (ORC L755-756). OPEN FOR RAMA: whether A12 examines the
  first case at the handoff or P7's record is enough.
- P7-S131 OPEN QUESTION (P6 SQ-1). Facts from the index (rule 11): reports/ is A15's (index L183) and
  scripts/backup_restore_drill.py is A03's (Appendix A, index L290). The readers named are reports/daily_report.py and
  reports/daily_trade_review.py (map: P6-S142 as confirmed; P7-S106 row 14) and the drill's table list (P7-S106 row 3).
  None feeds a trading decision (map: P6-S088, P6-S133). OPEN FOR RAMA: whether that index placement settles the
  question.

### 15.2 New scope questions from the synthesis
- P7-S132 OPEN QUESTION (new; facts only).
  - P7-SQ1: exits that A12 places (EOD square-off, MIS auto-square-off, G5b-adjacent closes) close an A11 trade only
    through CHECK1 as CLOSED_MANUAL (P7-S046; OP L1775-1780). OPEN FOR RAMA: whether the closure classification,
    costs and capital release of such trades are followed in A11 or in A12.
  - P7-SQ2: between `_shutdown_event.set()` (main.py L1629) and the monitor's stop (main.py L1773-1776) a first
    placement can be routed to the emergency exit and the hard kill by a rate-limit abort (P7-S092); the path crosses
    A01, A04, A10, A11 and A13. OPEN FOR RAMA: which topic examines it.
  - P7-SQ3: an exception escaping the exit-fill handler ends in A04's monitor loop, which does not deliver the fill
    again (P7-S091 row 1; MON L992-994, L1020). OPEN FOR RAMA: whether the loss of redelivery is examined at A04, A10 or
    A11.

### 15.3 Open points for Claude
- P7-S133 OPEN QUESTION (points this writer could not settle from static reading).
  1. P7-S095, row 7 of P7-S091: KNOWN DEFECT conditions (a) to (c) hold for CGM's payload read before the parse try
     (CGM L261-267), and (d) was judged not established because the reconciler's stated intent for a prepass failure
     is met (ORC L691-707); the judgement on (d) is for the AUDIT.
  2. P7-S092: whether a placement waits for tokens during shutdown depends on the order bucket's state
     (broker/rate_limiter.py L225-245), which static reading cannot settle.
  3. P7-S101 row 1: the adapter's handling of a NaN price on the first placement (A04's place path) was not traced in
     P7.
  4. P7-S006 row 3 and P7-S119: whether any DELIVERY trade reached the TGT-only route (A12's writers) is UNKNOWN.
