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
STATUS: IN PROGRESS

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
