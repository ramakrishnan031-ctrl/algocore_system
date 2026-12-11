# A11 P7 CHECK — CROSS-PART SYNTHESIS (checker, Round 8)

- Draft checked: /home/user/a11_fieldwork/P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md (P7-S001 to P7-S133; 19 tables, 231 rows)
- Draft SHA-256 at start: e5f4b469a252346390f7b2f6fb5416765abf56fc0e6b031facd76a1697b5a43d (MATCH)
- Checker brief SHA-256: 9325877e558ac1e665faf590337056c20a8b858407eb66df5980f7036cdc7a5f (MATCH)
- Ledger Revision 3 SHA-256: b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad (MATCH)
- Start: 11-Dec-2026 23:38 IST
- Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878
- The draft was not edited. Verdicts: CONFIRMED / CORRECTED / NOT SUPPORTED / OUT OF SCOPE. No ISSUE or MATCH classification.

## A. Verdict table (statement | verdict | note)

STATUS: IN PROGRESS (continues at P7-S009)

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

## B. MISSED items

STATUS: IN PROGRESS

## C. Inherited items and M1 records

STATUS: IN PROGRESS

## D. Writer's open points

STATUS: IN PROGRESS

## E. Summary counts

STATUS: IN PROGRESS
