# A11 P7 CHECK — CROSS-PART SYNTHESIS (checker, Round 8)

- Draft checked: /home/user/a11_fieldwork/P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md (P7-S001 to P7-S133; 19 tables, 231 rows)
- Draft SHA-256 at start: e5f4b469a252346390f7b2f6fb5416765abf56fc0e6b031facd76a1697b5a43d (MATCH)
- Checker brief SHA-256: 9325877e558ac1e665faf590337056c20a8b858407eb66df5980f7036cdc7a5f (MATCH)
- Ledger Revision 3 SHA-256: b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad (MATCH)
- Start: 11-Dec-2026 23:38 IST
- Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878
- The draft was not edited. Verdicts: CONFIRMED / CORRECTED / NOT SUPPORTED / OUT OF SCOPE. No ISSUE or MATCH classification.

## A. Verdict table (statement | verdict | note)

STATUS: IN PROGRESS (continues at P7-S017)

Legacy paths below are relative to the clone at 970aabf; abbreviations as BRIEF_P7 (OP, OM, FEE, LIM, CO, STM, BEM, SBM, SEM,
TRM, SR, ST, CG, CGM, ORC, ZA, MON, EV, SS, SYS, CL), and PM orders/price_math.py, LF data/live_feed.py, KS
capital/kill_switch.py, eod orders/eod_squareoff.py. "git grep (D-07)" carries the four D-07 exclusions. A table is one
statement; corrected rows are named by row number.

| Statement | Verdict | Note |
|---|---|---|
| P7-S001 | CONFIRMED | P7/A11_P7_WRITER_START_LOG.md has 14 lines, 14 MATCH, 0 DIFFER (the 12 map files, ledger Revision 3 and BRIEF_P7). The six checks' section E totals match the statement exactly (P1 164/134/30/4 MISSED; P2 210/194/16/5; P3 118/108/10/5; P4 193/187/6/3; P5 123/104/19/5; P6 143/131/12/3; NOT SUPPORTED and OUT OF SCOPE 0 in each). The 12 map files re-hashed by this checker still match the writer's log. |
| P7-S002 | CONFIRMED | Legacy HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb and algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878 re-confirmed read-only by this checker. The "no file run" part is the writer's own conduct (not checkable from code); nothing contradicts it. |
| P7-S003 | CONFIRMED | Each carried correction re-proved: route (c) on main at shutdown (MON L546-566: `_safe_transition(..., "CANCELLED")` L564 publishes OrderStatusChanged, MON L1334-1342; called from main.py L1768); the synchronous `reconcile_once()` at main.py L3880 before `order_monitor.start()` L3960; `smart_tgt.enabled` read only at OP L1746-1750 and not in the gate OP L2204-2208; exit-retry store reads OP L3523, L3536 outside the try OP L3574-3586; CGM payload reads before the parse try (see P7-S091 row 7); G5b inserts SL rows (ORC L3339-3342); SR inserts with no duplicate check (SS L2554-2571). |
| P7-S004 | CONFIRMED | main.py L3061-3087 passes neither `default_order_protocol` nor `breakeven_manager`; OP defaults L572, L577, stored L617, L622; `place()` L961. `_place_co_tgt_exit(` non-test callers: OP L1890, L2080, L2165 only (git grep (D-07), *.py). The protocol of every fill-map put in `place()` is that local (OP L1596, L1636, L1661); exit-leg puts are literal LIMIT_TRIPLE or copy the entry's (OP L3983). Note (not a correction): a rehydrated CO_PLUS_TGT row is an exit leg (OP L819-820 keeps only SL/TGT/EOD), so even then it cannot route to `_place_co_tgt_exit`, which only entry-fill dispatchers call; the INTERPRETATION stands. |
| P7-S005 | CONFIRMED | SYS L487 (under `tgt_retry:` L486), L642 (under `smart_tgt:` L641), L504, L634 (under `structure_exit:` L633), L155, L142, L149; the three strategy files L10-11 as stated (the only three with `intent: "DELIVERY"`). |
| P7-S006 | CONFIRMED | All 18 rows re-proved. Row 1: OP L1881-1882, L2071-2072, L2156-2163; FEE L179-180, L205-211; OP L2896-2908. Row 2: main.py L3014-3017, L3040-3045; OP L2164-2165. Row 3: FEE L151; main.py L3027-3036, L3044. Row 4: main.py L3039; CG L166-187. Row 5: main.py L3109-3121, L3136; ORC L437, L687, L705. Row 6: SYS L487; TRM L102-112; main.py L3977. Row 7: TRM L313; OP L3541; FEE L213-236. Row 8: OP L2909-2912, L3408, L3489; main.py L3080. Row 9: `_emergency_market_exit(` at OP L2940, L3622, L3643 only. Row 10: 13 calls of `_fire_hard_kill_for_unprotected_position(` OP L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305, L3626, L3647, L3702. Row 11: OP L1767-1786, L2370, L2434. Row 12: main.py L2973-2988 (L2979 `enabled=True`); STM L150-151, L171-196; OP L2204-2208. Row 13: `BreakevenManager(` only at BEM L65 (docstring) and docs/audit text. Row 14: no non-test `SlBreachMonitor(` and no importer. Row 15: main.py L3426-3427, L3807. Row 16: main.py L3093-3101; SR L113-114. Row 17: main.py L2945-2957, L2964-2971; ST L194-195, L213-214, L228-229, L273-274, L426-427. Row 18: main.py L3955; OP L773. |
| P7-S007 | CONFIRMED | Follows from P7-S006. Condition (c) of A01_AUDIT_2026-11-05.md section 1.6 (L48) admits only the committed input and documented options; BEM and SBM have no constructor call, CO_PLUS_TGT is never passed and `structure_exit_enabled` is false as committed (precedent A01 C7c; the P4 check applied it to SEM the same way). INTERPRETATION label right. |
| P7-S008 | CONFIRMED | Runtime facts; UNKNOWN / NOT ESTABLISHED is the right label. |
| P7-S009 | CORRECTED | Row 1 (thread): `close_trade` runs on the order-monitor thread only. Its one caller is OP L2370 in `_handle_exit_fill`, reached only from `_on_order_filled` (OP L1786), and in a Live process OrderFilled is published only by MON `_handle_complete` (MON L999-1012), called only from `_process_order` (MON L777) on the poll thread. The shutdown route (c) on main publishes OrderStatusChanged for ENTRY legs (MON L551, L564) and leads to a first placement (OP L2071-2072), never to a close. The correct fact is FACT: order-monitor (MON L508-511, L777, L999-1012). Rows 2 to 5 confirmed: OP L3817-3829 (callers L3894, L3960); SS L2423-2437, CGM L552-556; SEM L349-363, L150; SBM L250-288. The trigger reading is right (core/schema.sql L291-299). |
| P7-S010 | CORRECTED | Rule 2 (exclusive list). The A10 list says the A10 status writes go "all through OM `update_trade_status`". It omits OM `record_entry_fill`, which writes `status = 'OPEN'` with no from-state predicate (OM L409-421). Its callers are OP L1867 (route (b)), L2057 (route (c)) and L2139 (route (a)), all A10's entry-fill handling. The search the statement names (`UPDATE trades`) finds OM L412. The other entries are confirmed: SS L1794-1822 (L1818), L1510-1532 (L1528), L1534-1581 (L1577), L1583-1614, L1616-1632 (L1628); ORC L1231, L1566, L4493, L2645-2650; KS L1521-1545 with `_FLATTEN_LIVE_TRADE_STATUSES` at KS L93; eod L898 (CANCELLED, no predicate) and L1729 (exit_reason only); OP L1065, L1449, L2005, L4448 through OM L709-716; scripts L308 and L137. OM L489 and SS L1861 write no status. Label FACT. |
| P7-S011 | CONFIRMED | The transitions follow from P7-S009 and P7-S010. No A11 writer sets PARTIAL. `close_trade` logs "close_trade: partial exit" and still writes CLOSED (OM L573-577, L640-674). INTERPRETATION label right. |
| P7-S012 | CORRECTED | Row 5, minor line fix: the `sl_trail_count` copy is OP L2494-2502 (SELECT L2494-2497, UPDATE L2499-2502; the gate is L2489-2492), not L2496-2504. P7-S113 (R-05) cites L2494-2502 correctly. Rows 1 to 4, 6 and 7 confirmed: SS L1639-1656 (no predicate L1652; callers OP L2620, ORC L4461); SS L1658-1666 (TRM L330, L348, L358); SS L1668-1686 (TRM L356); OM L272-287 (OP L2547, L2970, L4348); SS L2439-2468 (CGM L591; predicate L2464); SBM L257-269. |
| P7-S013 | CORRECTED | The FACT part is confirmed (SS L1687-1699; TRM selects only through it). The closing parenthesis is wrong: SS `get_trade_for_tgt_retry` L1718 selects `t.needs_tgt_retry`, not `exits_verified`, and reports/daily_trade_review.py L491 also reads `needs_tgt_retry`. The only non-test readers of `exits_verified` are reports/daily_trade_review.py L489 and L550 (git grep (D-07); P7-S058 has this right). Also, `needs_tgt_retry` does have a reader in the trading process: SS L1718, a column selected for OP `retry_tgt_for_trade` that OP never uses (OP L2679-2724). So "no reader in the trading process apart from the report and pre-flight counts" should read "no decision reader". The pre-flight count is right (scripts/preflight/checks/state.py L147). |
| P7-S014 | CORRECTED | Row 3, minor line fix: the 'PENDING' literal of OM `insert_order` is at OM L324, not L323. The other rows are confirmed: OM L339-391 (literal L377), called from OP L3025, L2600, L3691, L3253; OP L2769; OM L148-171 -> L726-752 (WHERE L747, rowcount not read), subscribed at OM L144; the track calls listed exist (the CO track call OP L3287 is unreached); SEM L483-501 'OPEN'; SEM L396-402; SBM L271-283 'PENDING'. |
| P7-S015 | CORRECTED | The first part is confirmed: OP L4468-4566 and L4576-4635 call only `cancel_order` and write no row. The exclusive list of other writers is wrong in two ways. (1) SS L1125 is `cancel_stale_paper_orders`, called only from main.py L3949 inside `if is_paper:` (A01's call site; paper-only per rule 9), not by A12. (2) The list omits A12's inserts of exit-leg rows through OM `insert_order`: G5b's SL row (ORC L3339) and CHECK9's 'EOD' MARKET row (ORC L3095). The search should include callers of `insert_order(` / `insert_orders_atomic(`. The rest is confirmed: KS L1651; ORC L507, L1775; eod L902, L997, L1220, L1336, L1686; ORC L4593 (an ENTRY row); scripts/eod_cleanup.py L149, L161; scripts/check_vm_state.py L163. |
| P7-S016 | CONFIRMED | MON L992 (`_safe_transition`), L1334-1342, L999-1012, L1020, L993-994. Subscribers are confirmed by git grep (D-07) of `subscribe(`: OrderStatusChanged OM L144, OP L700; OrderFilled OP L693, SR L113 (async). OM is constructed before OP (main.py L3046, L3061), so OM runs first (EV L322-327). OM swallows its write failure (OM L164-171). |

## B. MISSED items

STATUS: IN PROGRESS

## C. Inherited items and M1 records

STATUS: IN PROGRESS

## D. Writer's open points

STATUS: IN PROGRESS

## E. Summary counts

STATUS: IN PROGRESS
