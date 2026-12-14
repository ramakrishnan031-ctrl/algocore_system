# A11 AUDIT — PART AU4: STRUCTURE EXITS, EXIT FILLS AND POSITION CLOSE (writer's draft)

- Topic: Phase 1 topic A11 (position management, protection and trade exits), AUDIT Round 3, part AU4 (writer).
- Baseline: legacy clone trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf);
  project records algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631), read-only.
- STUDY part audited: P4 (STUDY section 6; evidence file A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md).
- Record prefix: XF. Draft created: 14-Dec-2026 12:48 IST. This draft decides nothing for the project; points for Claude are in section 12.

## 1. Scope, method and intent-source search record
STATUS: IN PROGRESS, continues at 1.1 (code read; searches run)

### 1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (14-Dec-2026 12:47 IST; full lines in AU4/START_LOG.md):
- (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH.
- (ii) algocore_system `git --no-optional-locks status --short`: empty: MATCH.
- (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH.
- (iv) legacy clone `git --no-optional-locks status --short`: empty: MATCH.
- (v) legacy clone `find ... ! -type l -perm /222 -print -quit`: no output (no write bit): MATCH.
- The 19 pinned files (two briefs, three inputs, the AU4 slice, the two tools, the STUDY, its nine evidence files and
  the Decision Register): SHA-256 MATCH for each. Tool pins re-checked on resume at 14-Dec-2026 12:52 IST: MATCH.

Clone checks at end: see the end of this sub-section (written at completion).

Inputs and records read (in this order):
- briefs/BRIEF_AUDIT_COMMON.md and briefs/BRIEF_AU4.md, in full.
- inputs/A11_AUDIT_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-13.txt, A11_AUDIT_PLAN_CHECKPOINT_REV1_FOR_CHATGPT_2026-12-13.txt,
  A11_AUDIT_ALLOCATION_MANIFEST_REV2_2026-12-13.txt, in full; inputs/allocation/AU4_ALLOCATION.txt, in full (142 lines:
  A 44, B 36, C 0, D 1, E 19, F 8, G 15, H 2).
- STUDY A11_STUDY_2026-12-12.md: sections 1 and 2, section 6 (6.1 to 6.14) in full, sections 10 to 17 where they name
  P4, section 18.5 (P4 AP-01 to AP-44) in full, section 19 and the evidence index.
- Evidence file evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md in full: P4-S001 to P4-S193 and
  P4-M01 to P4-M03 (196 statements).
- Evidence file A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md (EV-HO): the entries of the 36 primary inherited items and the
  11 added-side items of the AU4 slice (owner, classification, status, treatment, A11 receiving-side question).
- Evidence file A11_SOURCE_FILE_INVENTORY_2026-12-12.md (EV-INV): rows FH-02 to FH-04 and FH-30 to FH-37.
- Decision Register: D-54, D-53, D-52, D-50, D-49, D-48 in full; D-44, D-42, D-07 (decision text).
- The approved A10 AUDIT: sections 1.6 and 1.7 and one part's 5.1 to 5.3 (record form precedent only).

Code read at 970aabf (legacy clone, static only; abbreviations: SEM orders/structure_exit_manager.py, OP
orders/order_placer.py, OM orders/order_manager.py, MON broker/order_monitor.py, ZA broker/zerodha_adapter.py, EV
core/events.py, SS core/state_store.py, PM orders/price_math.py, CL core/config_loader.py, SYS config/system_config.yaml,
ORC orders/order_reconciler.py, KS capital/kill_switch.py, CS data/candle_store.py, FEE orders/full_entry_engine.py):
- SEM L1-672 in full (all 19 functions, module docstring SE1 to SE9, constants L59-79).
- main.py L820-843 (orphan callback), L1617, L1735-1742 (shutdown), L3418-3443 (switches and boot guard), L3545-3572
  (zone infrastructure), L3804-3837 (SEM block), L3950-3960 (rehydration and monitor start).
- OP L393-437 (leg taxonomy and maps), L484-526 (_FillEntry), L662, L688-700 (subscriptions), L773-839
  (rehydrate_fill_map, FH-37, cited only), L1765-1835 (dispatcher and partial-terminated handler), L1914-1960 (status
  handler), L2242-2528 (_format_exit_alert, _handle_exit_fill), L4468-4575 (_cancel_oco_siblings, _resolve_adapter).
- OM L88-110 (exit reasons and closure sources), L140-172 (status handler), L508-769 (close_trade, update_trade_status,
  update_order_status, get_trade, get_orders_for_trade).
- MON L60-90, L610-635, L700-800, L820-835, L860-1095, L1140-1155, L1215-1330 (status mapping, poll loop, orphan,
  partial, complete, terminal, fill timeout, _safe_transition).
- EV L82-108 (OrderFilled), L300-345 (publish, EventDispatchError). ZA L228-262, L494-560, L1021-1155, L1221-1295.
- PM L27-58, L118-218. CL L346-379, L1577-1608. SYS L198-210, L470-476, L505-545, L628-642.
- SS L1050-1078, L1207-1250. ORC L1496-1555. KS L950-1020, L1521, L1590-1665. CS L325-350.
  sr_detector/retest_confirm.py L130-137. core/effect_telemetry.py L244-258. config/expected_managers.yaml L1-40,
  L336-348. core/schema.sql L150-160, L286-301, L338-367. broker/cost_calculator.py L268-346. core/logger.py L33,
  L266-275. FEE L64-65; orders/order_protocol_co.py L83; orders/order_protocol_limit.py L159. orders/eod_squareoff.py
  L1220, L1314, L1336, L1562, L1673, L1686 (order of track and INSERT, by search).

Searches run (every `git grep` in the legacy clone with ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*'
':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'):
- `structure_exit`, `StructureExit`, `_struct_exit_on` over the whole tree (code, config, docs, tests).
- `subscribe(OrderFilled`, `subscribe(OrderPartiallyTerminated`, `subscribe(OrderStatusChanged`, `subscribe(PositionClosed`,
  `OrderFilled(` over non-test *.py.
- `SET.*trigger_price`, `trigger_price *= *?`, `superseded_by *=` over non-test *.py (no writer of an orders row's
  trigger_price and no writer of superseded_by found); `superseded_by` over the whole tree.
- `market_protection=` over non-test *.py; `track(` and `INSERT OR IGNORE INTO orders` in orders/eod_squareoff.py.
- `class .*Handler`, `addHandler`, telegram/CRITICAL bridges in core/ and alerts/; `def get_logger`.
- `EXITING`, `_cancel_trade_resting_exits`, `M-C8`, `_mark` in capital/kill_switch.py; `self._adapter` in OP;
  `self._co =`, `self._limit =` in FEE; `self._adapter =` in the two protocol files.
- `EMERGENCY_EXIT_BUFFER_PCT`, `DEFAULT_SL_LIMIT_OFFSET_PCT`, `sl_limit_offset_pct`, `emergency_exit_buffer_pct` in PM and CL.

## 2. Disposition of every allocated item
STATUS: IN PROGRESS

## 3. ISSUE and UNKNOWN records
STATUS: IN PROGRESS

## 4. MATCH records
STATUS: IN PROGRESS

## 5. Handoffs to other topics
STATUS: IN PROGRESS

## 6. Totals
STATUS: IN PROGRESS

## 7. Could not establish
STATUS: IN PROGRESS

## 8. Draft questions about intent for Rama (NOT asked)
STATUS: IN PROGRESS

## 9. Intent sources cited
STATUS: IN PROGRESS

## 10. Records depending on P7-S129, P7-S130 or P7-S132
STATUS: IN PROGRESS

## 11. Records observations (not counted)
STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude
STATUS: IN PROGRESS
