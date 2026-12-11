# A11 P5 CHECK — CNC GTT PROTECTION (checker, Round 6 run 11)

Draft checked: /home/user/a11_fieldwork/P5/A11_P5_CNC_GTT_PROTECTION_DRAFT.md (P5-S001 to P5-S123)
Draft SHA-256 at start: 738b1ff17f227a6e0f4efbbafdc0174b9e750c4bca7cf84192b7b73e75aee6c5 (MATCH)
Checker brief SHA-256 at start: 3e8f3bcda1a638d2cbc3b9d8c30cf19d1f90dbbba0751d7f5174eb8c306ec56c (MATCH)
Ledger Revision 3 SHA-256 at start: b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad (MATCH)
Checker start: 11-Dec-2026 21:00 IST
Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878.
Abbreviations: as BRIEF_P5 (OP, OM, FEE, LIM, CG, CGM, ORC, ZA, SS, SYS).

## A. Verdict table (statement | verdict | note)
STATUS: IN PROGRESS, continues at P5-S026

Legend: CONFIRMED / CORRECTED (correct fact, label and file:line given) / NOT SUPPORTED / OUT OF SCOPE. Every fact
below was re-read at the legacy baseline 970aabf; A10, P1 to P4 texts were used as leads only. Paths as BRIEF_P5's
abbreviations; "SS" core/state_store.py.

| Statement | Verdict | Note |
|---|---|---|
| P5-S001 | CONFIRMED | main.py L3027-3036 as quoted (L3029 gtt_sl offset, L3030 TGT offset = `capital.sl_limit_offset_pct`, L3031 delivery_enabled, L3033 quote_fn, L3034 `_resolve_tick`, L3035 store); L3014-3045 all at indentation 4 inside start-up code with no enclosing `if`/`try` (main.py L2990-3045 all at indentation 4 or deeper, with no block opener at indentation 4 between them); comment L3024 quoted correctly. |
| P5-S002 | CONFIRMED | CG L70, L73-79, L83-85 as stated; no validation in CG L58-85. |
| P5-S003 | CONFIRMED | `self._delivery_enabled` assigned at CG L76 and never read in CG (CG L98-164 has no delivery test). Note: `git grep _delivery_enabled` over non-test files also matches docs/audit/flip_push_plan_04aug2026.md L77 (a document quoting the adapter's lock at an older line number), not a reader; the adapter's attribute ZA L420, read ZA L593, as stated. Comment CG L111-112 and docstring CG L9-12 quoted correctly; committed value true (SYS L155). |
| P5-S004 | CONFIRMED | main.py L3039 (return value unused), engine L3040-3045 with `cnc_gtt_placer=` L3044; non-test callers of `hydrate_from_store`: main.py L3039 and scripts/t2_cnc_gtt_realtest.py L592 only (other grep hits are comments, CG's own log text, PATHS.md and the differently named `rehydrate_from_store`). Main thread: L3039 precedes `order_reconciler.start()` main.py L3961. |
| P5-S005 | CONFIRMED | main.py L3107-3121, L3124-3139 (L3136-3137), L2645 (`str(args.mode or "live").upper()`); CGM L69 default "LIVE"; shared placer main.py L3112. |
| P5-S006 | CONFIRMED | CGM L73-77, L80, L81-84, L88, L91, L94, L100, L104, L105. |
| P5-S007 | CONFIRMED | Re-ran `git grep` for `cnc_gtt_monitor`, `_cnc_gtt_monitor`, `adopt_orphan_gtts`, `CncGttMonitor` (non-test, D-07 exclusions): call sites ORC L437 (try L436, except L438-439), ORC L687 (L686-689) and ORC L705 (L704-707) only; ORC L428, L442, L446-451, L660-667, L676-685, L335, L833 as stated. Other hits are comments, log texts, PATHS.md, config/expected_managers.yaml L325-329 (data) and a docstring at ZA L850. |
| P5-S008 | CONFIRMED | INTERPRETATION correctly labelled (SYS L469; ORC L663, L335, L682-684). Precision: the prepass runs only when `reconcile_once` obtains its non-blocking lock (ORC L640-642); a skipped cycle runs no prepass. |
| P5-S009 | CONFIRMED | FEE L151, L179-187, L62, L70; main.py L3044; OP L2904, L3198, L3582 (`intent=fill_entry.intent`); ENTRY `_FillEntry` built in OP.place with `intent=intent` (OP L1590-1606, L1603; parameter OP L879); `rehydrate_fill_map` skips ENTRY legs (OP L817-819, L824-832, no intent), so the fill paths' intent comes only from place(). Non-test callers of OrderPlacer.place: signals/signal_processor.py L1446-1452, L2251-2257, L2553-2556 only (`git grep`), each `intent=strategy_obj.intent`. Lead A10 P5-S007 not relied on. |
| P5-S010 | CORRECTED | The predicates quoted are right (signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149; ZA L578-584, L593-602; SYS L142, L149, L155; core/config_loader.py L2030, L2037, L2044). The reader list is incomplete: `delivery_enabled` is also read at main.py L2695-2698 (`_ph3_delivery_active`, the capital bucket split; with `conditional_allocation_enabled: false`, SYS L199, the fixed 0.70/0.30 split, SYS L197-198, is returned by `resolve_bucket_allocation`, capital/fund_manager.py L138-139, and passed to FundManager, main.py L2702-2723; A09's; at the committed values the positional bucket is 0.30 of capital) and at main.py L3458-3464 (when `is True`, the config auditor's A5 BLOCK stops start-up with exit 3 if every will-trade strategy is DELIVERY and conditional allocation is off, core/config_auditor.py L266-296; A01/A02's); `force_intraday_only` also at main.py L2697, L2701, L3169-3172, L3191; `trade_type` also at main.py L2610, L2698, L2700, L3168, L3193 (boot summary, bucket split, delivery_lock log). FACT. INTERPRETATION: at the committed configuration the A5 BLOCK does not fire, because twelve enabled INTRADAY strategies will trade (config/strategies/*.yaml `intent:`/`enabled:` lines), so start-up is not stopped. See P5-M01. |
| P5-S011 | CONFIRMED | positional_momentum_long.yaml, positional_sector_rotation.yaml, positional_swing_long.yaml L10 intent, L11 enabled, L12 order_protocol, L32 smart_tgt_enabled; config/scan_webhook_map.yaml L65-75; the other 13 files declare `intent: "INTRADAY"` (pb01_breakout_retest.yaml L29-30 disabled). |
| P5-S012 | CONFIRMED | OP L871-889 (no protocol parameter), L961, L572, L617; main.py L3061-3087 passes no `default_order_protocol` (`git grep`: only OP L555, L572, L617 and docs); dispatch OP L2156-2171, L1881-1895, L2071-2085. |
| P5-S013 | CORRECTED | Reachability INTERPRETATION stands (and the A5 start-up block of P5-S010's correction does not fire at the committed strategies). The intent-source citation is inexact: of the cited texts only CGM L27 says "delivery has traded"; main.py L3105-3106 says the old "delivery_enabled=false" note is stale, and config/expected_managers.yaml L323, L331 say delivery_enabled is true from the 04-Aug flip and ">0 is normal" (the flip itself: L324, L332). Other texts stating delivery has traded: core/config_loader.py L756-757, core/config_auditor.py L253. HISTORICAL intent text only; production UNKNOWN / NOT ESTABLISHED. |
| P5-S014 | CORRECTED | The chain is right (OP L2156-2163, L2072, L1882; L2825-3126; L2872-2879; L2897-2908) but the call is conditional: `_place_limit_triple_exits` returns with a WARNING and no placement when `qty_filled <= 0` (OP L2863-2868), and `calc_tgt_price` / `_resolve_fill_rr` (OP L2872-2879) run before the try at OP L2896, so an exception there leaves `_place_limit_triple_exits` without reaching FEE or OP's except (FH-36, cited only; P1's). Thread pointer to P1 is right; Live publisher of OrderFilled is the order monitor (broker/order_monitor.py L999-1000, thread L508-511). See P5-M02. |
| P5-S015 | CONFIRMED | CG L134-141, L145-149, L190-227 (no get_gtt/get_gtts in CG L98-164); OP L2546-2550; OM L282-287; CGM L509-512. INTERPRETATION correctly labelled. |
| P5-S016 | CONFIRMED | CG L98-110, L113; non-test callers (`git grep place_for_fill`): FEE L153, CGM L633, scripts/t2_cnc_gtt_realtest.py L377, L492 (other hits: docstrings, config/expected_managers.yaml L321 data). |
| P5-S017 | CORRECTED | FACT part right: CG L114, L229-234; price_math L27; main.py L3034; ZA L1383-1407 returns DEFAULT_TICK when the cache is None, `tick_size` raises, or the value is None or `<= 0`, else the cache value. The INTERPRETATION is incomplete: the cache's tick is `float(raw["tick_size"])` validated only by `<= 0` (core/instrument_cache.py L147, L171), so a "nan" (or "inf") tick passes both that check and ZA L1397; `_resolve_tick` then returns NaN, and `_safe_tick`'s `t > 0` test (CG L232) is False, so the placer uses DEFAULT_TICK (an inf tick is passed through). So `_safe_tick`'s own fallback is reached on a NaN tick without any raise; the TypeError route is unreachable from the cache (always float). INTERPRETATION (float/NaN semantics). Whether the instruments file ever carries such a value is A04's/A03's (UNKNOWN / NOT ESTABLISHED). Open point 2, section D. |
| P5-S018 | CONFIRMED | CG L115-116; price_math L30-57 (L46-47 tick<=0 branch; ROUND_HALF_UP via Decimal on str, returns float); OP L2872-2879, L2902-2903; CGM L635; no input check CG L113-116. |
| P5-S019 | CONFIRMED | CG L117-118, L126-130; price_math L220-252 (raises at L244-245, L246-247, L252); SYS L204-205; core/config_loader.py L357-372. |
| P5-S020 | CONFIRMED | FACT and INTERPRETATION correctly separated; arithmetic re-done: 0.05 x 0.97 = 0.0485, Decimal('0.0485')/Decimal('0.05') = 0.97, ROUND_FLOOR -> 0, x 0.05 = 0.00 -> 0.0 (the TGT leg at 0.005 gives 0.04975 -> 0.0 too). The only steps between CG L118 and the broker call (CG L120-121) test the LTP and the triggers, not the limits; ZA L693-700 sends `float(sl_limit)` unchanged. Precision: a non-positive trigger also arises from a positive price below half a tick (for example 0.02 on a 0.05 tick rounds HALF_UP to 0.0), which then raises ValueError at CG L117/L118. Open point 1, section D. |
| P5-S021 | CONFIRMED | CG L120, L236-248 (L242 reads `getattr(v, "last_price", None)` only when `v is not None`); main.py L3033; ZA L1757 (limiter outside try), L1761-1766 (translated), L1773-1798 (`float(data.get("last_price", 0.0))`; absent symbol omitted). Precision: a parse error inside the quote loop (ZA L1773-1798) is raised untranslated, and is also caught at CG L245. |
| P5-S022 | CONFIRMED | CG L121, L250-262, L30-33; messages as quoted. |
| P5-S023 | CONFIRMED | INTERPRETATION from CG L253; direction L9 in the three files; config/strategy_direction_registry.yaml L99-121. |
| P5-S024 | CONFIRMED | CG L123-138, L126-130; ZA L713, L768; comment CG L132-133; SYS L157-160 (DELIVERY "CNC" at L160). No active-check or comparison before modify (CG L123-138). |
| P5-S025 | CONFIRMED | ZA L739 (limiter outside try), L740-744, L693-700, L745-748, L750 (`str(None)` -> "None" for a dict without trigger_id, or a None response), L714 unused, L787, L789-796 (`int(gtt_id)` inside try), L801, L722-725, L773. |

## B. MISSED items
STATUS: IN PROGRESS

## C. Inherited items and M1 records
STATUS: IN PROGRESS

## D. Writer's open points
STATUS: IN PROGRESS

## E. Summary counts
STATUS: IN PROGRESS
