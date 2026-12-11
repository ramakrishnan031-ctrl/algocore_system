# A11 P4 CHECK: STRUCTURE EXITS, EXIT-LEG EVENTS, EXIT FILLS AND POSITION CLOSE

- Draft checked: /home/user/a11_fieldwork/P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md
- Draft SHA-256 at start: 2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27 (MATCH)
- Checker brief: briefs/BRIEF_P4_CHECK.md (SHA-256 918db58e8225e1669d103fe225b7021dc1ef918265ac22a17233ed2317444720, MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt (SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba, MATCH)
- Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; project records at main 1c164c94082b37d2eb473807416bcba953c5b878
- Check started: 11-Dec-2026 17:41 IST
- Role: P4 checker (read-only). No finding classification (ISSUE / MATCH) is made here.

## A. Verdict table (statement | verdict | note)
STATUS: IN PROGRESS, continues at P4-S065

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
| P4-S026 | CONFIRMED | SEM L266, L273; sr_detector/models.py L87-101 (confidence L96); `confidence_class` is a field of SRAnalysis (models.py L189-207, L207; constant L175), not of ScoredZone; CL L1595-1600. |
| P4-S027 | CONFIRMED | Label right (INTERPRETATION). |
| P4-S028 | CONFIRMED | SEM L281-298. |
| P4-S029 | CONFIRMED | Import SEM L70 (comment L67-69); sr_detector/retest_confirm.py L130-137 as stated. |
| P4-S030 | CONFIRMED | Label right. For LONG (is_long=False) `pos = (high - close)/rng >= 0.6`, i.e. the close in the lowest 40% of the range; the ledger names RT-02 (L1-077) and OIR A08-22 on this reading. |
| P4-S031 | CONFIRMED | Label right (INTERPRETATION). CS L331-347 (flat synthetic candle, ts = close_ts); SEM L266, L289 (for band_low >= 0 and buf >= 0, `close < band_low*(1-buf)` cannot hold when `band_low < close`); degenerate branch retest_confirm.py L134-135. |
| P4-S032 | CONFIRMED | SEM L281-298, L219-225. |
| P4-S033 | CONFIRMED | SEM L300-347. |
| P4-S034 | CONFIRMED | Label right; SEM L330-347 (`except Exception: pass`, no log). |
| P4-S035 | CONFIRMED | SEM L349-363; SS L505-543 (BEGIN IMMEDIATE L531, COMMIT L533, ROLLBACK L536, re-raise L541). |
| P4-S036 | CONFIRMED | Label right. core/schema.sql L291-300 (RAISE(ABORT) only when NEW.status <> OLD.status from a terminal OLD); EXITING is in the trades CHECK (core/schema.sql L159). |
| P4-S037 | CONFIRMED | SEM L365-410; ZA L1021-1025 default variety "regular". My git grep (all tracked files) finds `_SL_LIVE_EXCLUDE`/`_RESTING_EXIT_EXCLUDE` only at SEM L75-76 plus comments/docs (orders/breakeven_manager.py L399 comment, a docs/audit file, a test). |
| P4-S038 | CONFIRMED | ZA L1026-1030 (docstring), L1058 (acquire outside the try), L1060-1074 (CancelResult success=False); core/schema.sql L291-300 (only trigger on a status), L343-346 (orders CHECK has no REJECTED); MON L782-783. |
| P4-S039 | CONFIRMED | Label right (INTERPRETATION). |
| P4-S040 | CONFIRMED | SEM L412-442. |
| P4-S041 | CONFIRMED | SEM L620-632; ZA L1266 (acquire outside try), L1268-1271, L1276-1288. Not stated: the int()/float() conversions of each row (ZA L1278-1288) are outside the try too, so a malformed row raises out of get_positions; SEM's L626 catches it and returns None (the local-quantity flatten). |
| P4-S042 | CONFIRMED | Label right (INTERPRETATION); ZA L1277; SEM L629-632, L421-426, L317-325. |
| P4-S043 | CONFIRMED | Label right; SEM L429, L629-631; SS L1247-1248. |
| P4-S044 | CONFIRMED | SEM L647-656, L62, L438; PM L27, L124, L127-153; SYS L206; CL L351, L374-379; ZA L567-569, L1383-1407, L1436-1452; main.py L3824. |
| P4-S045 | CONFIRMED | Label right. Same InstrumentCache object proved from code: main.py L2441 (load), L2522 (`broker_adapter.set_instrument_cache(instrument_cache)`), L3824; broker/slippage_engine.py L175-186; NaN case SEM L654, ZA L1397. |
| P4-S046 | CONFIRMED | SEM L444-458; ZA L494-506 (defaults), L560-562, L587, L622, L655-661; core/ids.py L104-124 (`tag[:16]`). |
| P4-S047 | CONFIRMED | ZA L505, L531-534, L647-653 (price None for MARKET, market_protection passed as None); the "omits" rests on the adapter comment, as stated; broker behaviour UNKNOWN as stated. |
| P4-S048 | CONFIRMED | SEM L460-477; MON L284-285, L289-293. |
| P4-S049 | CONFIRMED | SEM L479-510. |
| P4-S050 | CONFIRMED | Writes to `_fill_map` in non-test code are all inside OP (OP L824 rehydration; placements L1590, L1630, L1655, L2634, L2786, L3050, L3071, L3278, L3708; pops L1695, L1811, L1944, L2100, L2296); no other module writes it (git grep). SEM holds no placer reference (L97-125). OP L1774-1780; comment OP L403-404. |
| P4-S051 | CONFIRMED | Label right (INTERPRETATION). OrderFilled published at MON L999-1012 with the adapter's internal id; sync subscriber OP L693 returns (OP L1778-1780); the only other subscriber, the slippage recorder (orders/slippage_recorder.py L113, async), only writes execution-log rows. Stuck-EXITING resolution is ORC's (orders/order_reconciler.py L948-951, L1502-1518; A12). |
| P4-S052 | CONFIRMED | Label right (INTERPRETATION). SEM L462-477 then L479-501; OM L148-171, L737-752 (`WHERE order_id = ?`, no row matched raises nothing); SS L1074-1075. |
| P4-S053 | CONFIRMED | SEM L634-645; ZA L1774. |
| P4-S054 | CONFIRMED | git grep "_trail_sl" in non-test code: SEM L225 and L514 only. SEM L214-225, L294-298. |
| P4-S055 | CONFIRMED | SEM L136, L517-522, L579-581, L658-665; uses of `_last_sl_move_candle_ts` in non-test code: L138, L521, L581 only (git grep). |
| P4-S056 | CONFIRMED | Label right (INTERPRETATION). Note: every CandleData from the store carries `ts=close_ts` (CS L325, L343), so the "" key arises only for a candle object without ts (a test double). |
| P4-S057 | CONFIRMED | SEM L524-529, L131, L650-656; PM L46-57; CL L1589, L1595-1607; SYS L635. |
| P4-S058 | CONFIRMED | My grep matches. Precision: the reader at screening/retest_monitor.py L297 is `RetestDiverter.__init__` (class at L264), built at main.py L3789-3792 with `config=_sr_cfg` (L3791), not the RetestMonitor class; the reference given is right. |
| P4-S059 | CONFIRMED | SEM L531-537, L602-618; SS L564-574 (fetch_one, no transaction), L215-225. |
| P4-S060 | CONFIRMED | Label right (INTERPRETATION); core/schema.sql L343-346, L364; SEM L606-611. |
| P4-S061 | CONFIRMED | SEM L540-543. |
| P4-S062 | CONFIRMED | SEM L545-562. |
| P4-S063 | CONFIRMED | Label right (INTERPRETATION). The last clause reads awkwardly: for a candle whose close stayed at or above band_low (LONG), the close lies above the proposed stop band_low x 0.998 except within the half tick of nearest rounding, so the close fallback alone passes the wrong-side guard; that is what the code gives (SEM L526-529, L548-555). |
| P4-S064 | CONFIRMED | SEM L564-567, L125; PM L162-217; main.py L3829-3830; CL L346, L357-363; SYS L204. |

## B. MISSED items
STATUS: IN PROGRESS

## C. Inherited items and M1 records check
STATUS: IN PROGRESS

## D. Writer's open points
STATUS: IN PROGRESS

## E. Summary counts
STATUS: IN PROGRESS
