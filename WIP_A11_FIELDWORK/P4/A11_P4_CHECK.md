# A11 P4 CHECK: STRUCTURE EXITS, EXIT-LEG EVENTS, EXIT FILLS AND POSITION CLOSE

- Draft checked: /home/user/a11_fieldwork/P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md
- Draft SHA-256 at start: 2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27 (MATCH)
- Checker brief: briefs/BRIEF_P4_CHECK.md (SHA-256 918db58e8225e1669d103fe225b7021dc1ef918265ac22a17233ed2317444720, MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt (SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba, MATCH)
- Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; project records at main 1c164c94082b37d2eb473807416bcba953c5b878
- Check started: 11-Dec-2026 17:41 IST
- Role: P4 checker (read-only). No finding classification (ISSUE / MATCH) is made here.

## A. Verdict table (statement | verdict | note)
STATUS: IN PROGRESS, continues at P4-S026

Checked at the baseline (legacy clone 970aabf). Verdicts: CONFIRMED / CORRECTED / NOT SUPPORTED / OUT OF SCOPE. Every
verdict below was made by opening the cited lines; no other draft or check was used as evidence.

| Statement | Verdict | Note |
|---|---|---|
| P4-S001 | CONFIRMED | main.py L3421-3423, L3426-3427 as quoted. |
| P4-S002 | CONFIRMED | main.py L3436-3443; core/config_auditor.py L222-239 (the auditor itself also tests `structure_exit_enabled ... is True`, L224, and counts only strategies with `enabled` truthy, default True, L228); CL L1588. |
| P4-S003 | CONFIRMED | main.py L3549, L3557-3558, L3559-3562, L3564-3568, L3569-3572; signals/signal_processor.py L365-373. Not exhaustive (the same try also imports, builds the zone knobs and scoring, L3550-3556, and calls `effect_telemetry.register_constructed("ohlc_fetchers")`, L3563); nothing stated is wrong. |
| P4-S004 | CONFIRMED | main.py L3807-3837 exactly as quoted; no `enabled=` keyword in L3817-3831. |
| P4-S005 | CONFIRMED | candle_store.start() L3922, register_on_candle_close(_persist_candle) L3944, order_monitor.start() L3960; retest block L3769, warmer start L3796. |
| P4-S006 | CONFIRMED | Label right (INTERPRETATION). main.py L3480-3487 includes `_struct_exit_on`; L3769 requires `_v2_on`. |
| P4-S007 | CONFIRMED | main.py L1599, L1617, L1731-1746, L1753, L1758, L1762, L1768, L1774, L1792; call L4252 (argument L4269) after `_shutdown_event.wait()` L4249; grep of main.py gives "_shutdown(" at L1599 and L4252 only. |
| P4-S008 | CONFIRMED | Label right (INTERPRETATION); main.py L3832-3837, L1737. |
| P4-S009 | CONFIRMED | SYS L509, L529, L634; CL L1577-1607 (`extra="forbid"` L1587, default False L1588). |
| P4-S010 | CONFIRMED | Label right. Non-test importers of SEM: main.py L3813 only (git grep, non-test *.py), so no SEM code runs when L3807 is false. |
| P4-S011 | CONFIRMED | config/expected_managers.yaml L343-346 (header L1-24); the HISTORICAL tag on the reason's line numbers is right (flag now SYS L634, guard main.py L3807, import L3813). |
| P4-S012 | CONFIRMED | SEM L97-140 as quoted; PM L159 = 0.005. No store, broker or network call in L114-140. |
| P4-S013 | CONFIRMED | SEM L127-134; CL L1588-1607, L346, L357-362. My own git grep of non-test *.py/*.yaml for the five key names finds only SEM L130-134, CL L1589-1607 and SYS L635-639, plus the distinct sr_detector field (CL L1211, SYS L540, read by main.py L3610 and screening/retest_monitor.py L297 from the sr_detector config). |
| P4-S014 | CONFIRMED | Label right (INTERPRETATION); SYS L635-639 equal CL L1589-1593 defaults and the SEM getattr fallbacks. |
| P4-S015 | CONFIRMED | SEM L144-171; CS L197-209 (register under `self._lock`, idempotent `if fn not in`; unregister swallows ValueError). |
| P4-S016 | CONFIRMED | CS L110-118 (thread "candle-store-timer", daemon), L233-251 (_timer_loop calls `_close_candles()` at L251), L313-347, L353-360, L362-368; main.py L2940-2943 (interval 60). Loop order is candle-major (for each candle, every callback, L363-366). |
| P4-S017 | CONFIRMED | SEM L204 is the only zone read; no enqueue/fetch call in SEM L1-672; main.py L3557-3568, L3820. |
| P4-S018 | CONFIRMED | SEM imports L53-70; main.py L3807-3837 has no register call; my grep of non-test *.py for `register_constructed(`, `_effect_handle(`, `effect_telemetry.handle(` shows no structure-exit name; core/effect_telemetry.py L248-256 (handle() and register_constructed() are the only writers of `_constructed`, L102-120). |
| P4-S019 | CONFIRMED | Label right. core/effect_telemetry.py is on the A15 path list (Master Index, A15 "Paths"), so the boundary attribution holds. |
| P4-S020 | CONFIRMED | SEM L175-185. |
| P4-S021 | CONFIRMED | SEM L187-225; tuples L78-79. |
| P4-S022 | CONFIRMED | SEM L229-254; SS L1207-1250 (query text as stated); SS L215-225 (per-thread connection via threading.local), fetch_all L576-586. |
| P4-S023 | CONFIRMED | Label right (INTERPRETATION); SS L1240-1248 (inner JOIN on ENTRY, ORDER BY t.symbol only). |
| P4-S024 | CONFIRMED | sr_detector/zone_cache.py L36-39, L41-49, L75-76; SEM reads only support/resistance, confidence, band_low, band_high (L264-277, L289-292, L311, L341, L526-528); SYS L537 = 1800. |
| P4-S025 | CONFIRMED | SEM L256-277. |

## B. MISSED items
STATUS: IN PROGRESS

## C. Inherited items and M1 records check
STATUS: IN PROGRESS

## D. Writer's open points
STATUS: IN PROGRESS

## E. Summary counts
STATUS: IN PROGRESS
