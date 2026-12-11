# A11 P4 CHECK: STRUCTURE EXITS, EXIT-LEG EVENTS, EXIT FILLS AND POSITION CLOSE

- Draft checked: /home/user/a11_fieldwork/P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md
- Draft SHA-256 at start: 2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27 (MATCH)
- Checker brief: briefs/BRIEF_P4_CHECK.md (SHA-256 918db58e8225e1669d103fe225b7021dc1ef918265ac22a17233ed2317444720, MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt (SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba, MATCH)
- Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; project records at main 1c164c94082b37d2eb473807416bcba953c5b878
- Check started: 11-Dec-2026 17:41 IST
- Role: P4 checker (read-only). No finding classification (ISSUE / MATCH) is made here.

## A. Verdict table (statement | verdict | note)
STATUS: DONE (every statement P4-S001 to P4-S193 has a verdict)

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
| P4-S050 | CONFIRMED | Writes to `_fill_map` in non-test code are all inside OP (OP L824 rehydration; placements L1590, L1630, L1655, L2634, L2786, L3050, L3071, L3278, L3708, L3729, L3977; pops L1695, L1811, L1944, L2100, L2296); no other module writes it (git grep). SEM holds no placer reference (L97-125). OP L1774-1780; comment OP L403-404. |
| P4-S051 | CONFIRMED | Label right (INTERPRETATION). OrderFilled published at MON L999-1012 with the adapter's internal id; sync subscriber OP L693 returns (OP L1778-1780); the only other subscriber, the slippage recorder (orders/slippage_recorder.py L113, async), only writes execution-log rows. Stuck-EXITING resolution is ORC's (orders/order_reconciler.py L948-951, L1502-1518; A12). KNOWN DEFECT rule (A01_AUDIT section 1.6): (a) holds (a hand-off mechanism, `track(..., leg="EOD")`, SEM L460-477, whose comment says the fill closes the trade); (b) holds (the OrderFilled internal id is never in `_fill_map`, so OP returns at L1778-1780 every time); (c) fails (reachable only with structure_exit_enabled true, not selected by the committed configuration, SYS L634; precedent A01 C7c); (d) holds (SEM L460-461 comment). So INTERPRETATION is the supported label. Writer's open point 1: see section D. |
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
| P4-S065 | CONFIRMED | Label right (INTERPRETATION). PM L201-217; SEM L536-543, L556-562, L564-567; ZA L1109-1114 (snap only for `price > 0`), L1131-1137 (price passed as given). Arithmetic checked: SELL limit for trigger 0.05 at offset 0.005, tick 0.05 = floor(0.04975/0.05) x 0.05 = 0.0. Writer's open point 5: see section D. |
| P4-S066 | CONFIRMED | SEM L568-577; ZA L1084-1155 (snap L1109-1114 before the paper branch L1116-1126; acquire outside the try L1128; Kite call L1131-1137; success=False on a Kite exception L1141-1147); broker/rate_limiter.py L191, L215, L239; core/exceptions.py L243, L284. |
| P4-S067 | CONFIRMED | SEM L579-598; no notifier call in L514-598. |
| P4-S068 | CONFIRMED | SEM L529, L565-567; ZA L1105-1114, L1438-1447. |
| P4-S069 | CONFIRMED | Label right. main.py L2441, L2522, L3824; SEM L650-656; ZA L1397-1406; broker/slippage_engine.py L175-186. |
| P4-S070 | CONFIRMED | My git grep of non-test *.py for "UPDATE ... orders" (case-insensitive, any spacing) gives exactly the twelve sites listed (SS L1125, L3186; OM L740; SEM L399; capital/kill_switch.py L1651; orders/eod_squareoff.py L902, L997; ORC L507, L1775; scripts/check_vm_state.py L163; scripts/eod_cleanup.py L149, L161); none sets trigger_price or price; no "INSERT OR REPLACE"/"ON CONFLICT" on orders. core/schema.sql L132, L183; sl_trail_count's only non-test writer is OP L2499-2502. |
| P4-S071 | CONFIRMED | Label right (INTERPRETATION). Proved from SEM L263-270 (a support whose band_low is above the candle high is excluded), L531-543 (compare with the stored row), L569-571 (modify), and the absence of any orders trigger/price write (P4-S070). Writer's open point 3: see section D. |
| P4-S072 | CONFIRMED | Label right; SEM L535-537; PM L208-210. |
| P4-S073 | CONFIRMED | Label right; CS L331-347; SEM L517-522, L548. |
| P4-S074 | CONFIRMED | git grep ".modify_order(" in non-test code: breakeven_manager.py L289, smart_tgt_manager.py L596, SEM L569, ZA L1131; "BreakevenManager(" only at breakeven_manager.py L65 (docstring); main.py has no "breakeven" (grep -i); OP L577, L622, L2174-2179, L2204-2208; config_auditor L222-239. |
| P4-S075 | CONFIRMED | git grep of the three names followed by "(" in non-test code: MON L1000, L1038, L1334, ZA L2394, plus the class definitions and a docstring example (core/events.py L82, L111, L196, L251). |
| P4-S076 | CONFIRMED | OM L143-144; OP L693, L697, L700 (in `__init__`); slippage_recorder L113 (async); main.py L3046-3050 then L3061; EV L290-298, L317-327; MON L594-631; MON L551, L564 (shutdown cancel publishes for ENTRY/"" legs only). |
| P4-S077 | CONFIRMED | OP fill-map writes: L2634, L3050, L3071, L3278, L2786, L3708, L3729, L3977 (functions as stated), L824 (rehydration). Not listed: OP.place L1630 (SL) and L1655 (TGT) — FH-38 blocks, cited only (ledger FH-38: run only when the protocol returns their ids). OP L403-404, L411, L491-492, L520-524; reads at L2324, L2328, L2437, L2490. |
| P4-S078 | CONFIRMED | OP L1767-1786, L645-647, L2294-2296. |
| P4-S079 | CONFIRMED | Label right (INTERPRETATION); MON L992-994, L1020. |
| P4-S080 | CONFIRMED | Label acceptable (the path is read from code). OP L2314 is the only store call outside a try in OP L2294-2393 (OM L756-761); EV L325-345; MON L999-1012 (no try), L1014-1020 skipped, L623-630; OSM: COMPLETE has no allowed transition (broker/order_state_machine.py L106, L201-209), and MON L1252-1262 returns False, so L993-994 returns. Not stated: because `untrack` (L1020) never runs, the order stays in `_watched` and is polled (one get_order_history call) every cycle for the rest of the process. Writer's open point 2: see section D. |
| P4-S081 | CONFIRMED | OP L1788-1829; ledger Revision 2 FH-03 gives OP:1817-1830 (L1817 comment, L1830 blank). |
| P4-S082 | CONFIRMED | OP L1914-1959 (statements L1938-1959; docstring L1931-1933). |
| P4-S083 | CONFIRMED | MON L85-89, L779-790; all monitor transition targets (MON L564, L780, L783, L840, L879, L908, L930, L968, L992, L1064, L1113, L1123, L1198) are OPEN, PARTIAL, COMPLETE, CANCELLED or FAILED. |
| P4-S084 | CONFIRMED | Label right (INTERPRETATION); OP L1818-1829, L1948-1959. |
| P4-S085 | CONFIRMED | OM L148-171, L726-752. |
| P4-S086 | CONFIRMED | MON L67-68, L895-897 (only writes of the entry's fill fields in MON, grep), L989-990, L992, L999-1012, L1322-1326. |
| P4-S087 | CONFIRMED | Label right (INTERPRETATION). OP L2275-2526 has no orders write (its writes: close_trade, and the trades UPDATE at L2499-2502); `_cancel_oco_siblings` (L4468-4566) makes none either. KNOWN DEFECT rule considered (the write happens at the committed configuration): (a) holds (a snapshot write of the fill figures, OM L148-163; MON L988 "Update fill data with final values"); (b) holds (`entry.filled_qty` is assigned only at MON L896, so a direct COMPLETE always publishes 0 and avg None, MON L1322-1326); (c) holds (any exit leg that fills between two polls, committed wiring); (d) not shown: MON's own BL-12 docstring says the figures are "pulled from `entry`" (MON L1221-1225), which is what happens, so not every intent source is contradicted. The mechanism is A04's (MON); INTERPRETATION stands, and the case is worth an AUDIT point. |
| P4-S088 | CONFIRMED | Label right; OM L738-752; MON L1252-1262. |
| P4-S089 | CONFIRMED | Label right; OM L164-171; OP L1938-1959; MON L1343-1349. |
| P4-S090 | CONFIRMED | MON L828-829, L911, L943-944, L979, L1085-1086, L1149-1150 (the fill-timeout and price-movement checks are called only from `_handle_open`, L880-881). PARTIAL -> PARTIAL is an allowed OSM transition (broker/order_state_machine.py L104), so OM rewrites the row on every poll that sees PARTIAL. The grep listing is incomplete but not wrong in substance: "PARTIAL" also occurs at OP L2672 (docstring) and L3959 (comment). The range "OP L2275-2574" runs past `_handle_exit_fill` (ends L2526) into FH-34 and FH-13 code; nothing there handles a PARTIAL exit leg either. Writer's open point 9: see section D. |
| P4-S091 | CONFIRMED | MON L705-709, L716-733, L746-757, L871-875; main.py L820-843, L3005. |
| P4-S092 | CONFIRMED | OP L2294-2320, L415-419; OM L756-761. |
| P4-S093 | CONFIRMED | OP L2322-2324; no status read or test in OP L2314-2378. |
| P4-S094 | CONFIRMED | OP L2326-2338, L425-428, L430; core/constants.py L5-10; core/schema.sql L166. |
| P4-S095 | CONFIRMED | Label right (INTERPRETATION); OP L830 (rehydrated protocol may be ""). |
| P4-S096 | CONFIRMED | OP L2340-2341; MON L765, L989-990, L1006-1007. |
| P4-S097 | CONFIRMED | Label right; EV L93-107 (no substitution marker); MON L284-285. |
| P4-S098 | CONFIRMED | OP L2345-2360; broker/cost_calculator.py L272-290 (docstring "Combined CostBreakdown for BUY entry + SELL exit", L282), L303-345, L326-327. |
| P4-S099 | CONFIRMED | Label right (INTERPRETATION); amounts left to A04. |
| P4-S100 | CONFIRMED | OP L2363-2366. |
| P4-S101 | CONFIRMED | Label right. OM L588-593 (NULL skips at L590, 0.0 at L593), L613; OP L2323, L2454. |
| P4-S102 | CONFIRMED | OM L613, L665-670; OP L2355-2360, L2456, L2479; core/schema.sql L147-149, L174-179. |
| P4-S103 | CONFIRMED | OP L2369-2378; OM L508-520, L544-552, L571-577, L588-613, L628-638, L95-97, L105-109; core/closure_source.py L43-51. |
| P4-S104 | CONFIRMED | OM L640-707, L530-531; SS L505-543. closure_source/exit_mechanism are trades columns (core/schema.sql L249-250). |
| P4-S105 | CONFIRMED | Label right; OM L553-570, L661; trades CHECK core/schema.sql L158-161; trigger L291-300. |
| P4-S106 | CONFIRMED | OP L2379-2392, then L2394-2526. |
| P4-S107 | CONFIRMED | Label right (INTERPRETATION). OM L550-552, L593-611 (CRITICAL L594-605), L675-694. close_trade's other ValueErrors (exit_reason, L544-548; closure_source, L629-633) cannot arise here: the reason comes from OP L415-419 and maps to OWN_SL/OWN_TGT/OWN_EOD, all in CLOSURE_SOURCES (core/closure_source.py L49-51). OM L562 says "order_placer.py:2249"; OP L2249 is a parameter line of `_format_exit_alert`; the except clause is OP L2379. Writer's open point 8: see section D. |
| P4-S108 | CONFIRMED | Label right; OM L573-577, L640-673 (no exit quantity column written). |
| P4-S109 | CONFIRMED | OP L2394; OM L707. |
| P4-S110 | CONFIRMED | OP L2242-2273, L2404-2425. |
| P4-S111 | CONFIRMED | Label right; OP L2406. |
| P4-S112 | CONFIRMED | OP L2448-2468; capital/fund_manager.py L1204-1214 (returns ReleaseResult, not read). |
| P4-S113 | CONFIRMED | Label right; OP L2379-2392 precede L2449; OM L553-563. |
| P4-S114 | CONFIRMED | OP L2470-2486; orders/shadow_tracker.py L194, L269; main.py L2946-2958 (bus=event_bus, L2948); orders/slippage_recorder.py L114; main.py L3093-3101; ZA L476-477 (paper only); EV L317-345. |
| P4-S115 | CONFIRMED | OP L2488-2526; P4-S074 for the None breakeven reference. |
| P4-S116 | CONFIRMED | Label right; SS L232-237 (`isolation_level=None`), L549-562; core/schema.sql L292. |
| P4-S117 | CONFIRMED | Label right. Precision: "no lock other than the fill-map lock" holds for Python locks taken in OP L2275-2526; close_trade's `transaction()` takes SQLite's RESERVED lock (BEGIN IMMEDIATE, SS L531) for the UPDATE, and release_used's own locking is A09's. |
| P4-S118 | CONFIRMED | OP L2427-2444 (after the alert L2404-2425, before release_used L2446-2468); P4-S106 returns precede it. |
| P4-S119 | CONFIRMED | OP L4491-4508; OM L763-769. |
| P4-S120 | CONFIRMED | OP L4568-4574, L662; main.py L3014-3022, L3040-3045 (FEE built from them; OP gets `entry_engine=full_engine`, L3062), L3081; FEE L64-65; CO L83; LIM L159. |
| P4-S121 | CONFIRMED | OP L4510-4528. |
| P4-S122 | CONFIRMED | OP L4530-4566; ZA L1021-1082 (acquire L1058; Kite call L1061-1064; CancelResult L1068-1074). |
| P4-S123 | CONFIRMED | Label right (INTERPRETATION); OP L4530-4566 (no write), L2379-2385. |
| P4-S124 | CONFIRMED | Label right; OP L4510, L4527-4528; OM L766. |
| P4-S125 | CONFIRMED | OP L4517, L4531; SEM L389; OP L3267 inside `_place_co_tgt_exit` (OP L3128-3328). |
| P4-S126 | CONFIRMED | Label right; ZA L1058; broker/rate_limiter.py L202-246. |
| P4-S127 | CORRECTED | The monitor does not publish OrderStatusChanged(PARTIAL) only "when the state changes": PARTIAL -> PARTIAL is an allowed OSM transition (broker/order_state_machine.py L104), so `_safe_transition(..., "PARTIAL")` (MON L908) succeeds and publishes (MON L1334-1342) on every poll that reads PARTIAL, and OM rewrites the row each time. Label INTERPRETATION stays; the rest (MON L895-908, L979; OP L1939-1940; P4-S090) is right. |
| P4-S128 | CONFIRMED | Label right; MON L1033-1051, L1064; OP L1809-1829, L1945-1946. |
| P4-S129 | CONFIRMED | Label right; OP L1938-1959. |
| P4-S130 | CONFIRMED | MON L85-89, L782-790; no transition, so the order stays watched (untrack only in L1067, L1070, L1114, L1124, L1020, L875). |
| P4-S131 | CONFIRMED | Label right; OP L1778-1780, L2379-2385. |
| P4-S132 | CONFIRMED | Label right; OP L1778-1780, L1813-1815, L1945-1946 return for an id not in the map; OP L3977. |
| P4-S133 | CONFIRMED | Label right; MON L871-875. |
| P4-S134 | CONFIRMED | Label right. |
| P4-S135 | CONFIRMED | Label right (UNKNOWN / NOT ESTABLISHED); MON L86, L762-765, L773-774. |
| P4-S136 | CONFIRMED | git grep "close_trade(" in non-test code: OM L508 (def), OM L89 (comment), OP L2370 only. |
| P4-S137 | CONFIRMED | Label right. |
| P4-S138 | CONFIRMED | Label right; core/schema.sql L152-161. |
| P4-S139 | CONFIRMED | ORC L1500-1551 (L1524, L1527, L1540-1545, docstring L1504-1511); SS L1468-1508 (L1503-1504); SYS L468, L474; CL L1035, L1061-1066. |
| P4-S140 | CONFIRMED | Label right; SEM L351-356 sets updated_at; no later trades write in SEM; SS L1504; ORC L1540-1545; SEM L369-374. |
| P4-S141 | CONFIRMED | orders/eod_squareoff.py L11-13, L37, L1063; OP L403-404; SS L1244. |
| P4-S142 | CONFIRMED | Label right (pointer list). |
| P4-S143 | CONFIRMED | SEM L351-356, L396-402, L479-499; core/schema.sql L291-300. |
| P4-S144 | CONFIRMED | OM L640-694, L738-752; OP L2499-2502. |
| P4-S145 | CONFIRMED | Label right. KNOWN DEFECT rule applied to the refused-cancel CANCELLED write (SEM L388-405): (a) holds (a cancel helper whose except clause skips the write when the cancel fails, L390-395); (b) holds (ZA returns success=False instead of raising, ZA L1068-1074, and the result is never read, so a refused cancel is always written CANCELLED); (c) fails (reachable only with structure_exit_enabled true, which the committed configuration does not select, SYS L634; precedent A01 C7c); (d) holds (the docstring's intent "cancel the trade's resting SL + TGT", L366). FACT/INTERPRETATION is the right label. |
| P4-S146 | CONFIRMED | core/schema.sql L155-157; OM L565-567, L661. |
| P4-S147 | CONFIRMED | SEM L36-38, L315-322, L420-426; SS L1244-1246. |
| P4-S148 | CONFIRMED | SEM L1-672 read in full: no kill-switch, session or square-off read; `_now_fn` only at L669; L192, L317, L351-356, L369-374, L520, L580. |
| P4-S149 | CONFIRMED | Label right. capital/kill_switch.py L1521-1545 (its mark is conditional on the live set, L1539-1543); OP L3817-3829 (unconditional); SEM L420. |
| P4-S150 | CORRECTED | The kill_switch references are right: KS L956-981 lie in `_persist_state`'s kill-state write (L959-1002); the mark and cancel are at KS L1521 and L1598. The breakeven one is not "in a notifier error path" as a whole: breakeven_manager.py L379-385 is that error path, but L387-398 open `_get_sl_broker_order_id` (docstring to L404), whose SL query with the same four-status exclusion is at L406-412; so SEM's L73 reference is about 10-25 lines off, not unrelated. smart_tgt_manager.py's wrong-side test is L869-879 (cited L861-878 overlaps it); breakeven_manager.py L104-112 matches. Not stated: the kill switch's cancel helper conditions its CANCELLED write on a non-terminal status (KS L1642-1651, "M-C8"), which SEM's "mirror" (L367, L398-402) does not. |
| P4-S151 | CONFIRMED | OP L2294-2296, L2369-2392, L4521-4528. |
| P4-S152 | CONFIRMED | Label right; OM L661; OP L4525-4526. |
| P4-S153 | CONFIRMED | Label right; SS L231-236, L527-531. |
| P4-S154 | CONFIRMED | Label right; ZA L1141-1147; SEM L590-598, L606-611. |
| P4-S155 | CONFIRMED | OP L414-419, L2299; OM L95-97, L102-109. |
| P4-S156 | CONFIRMED | OP L424-430; ORC L99-104; core/constants.py L5-10. |
| P4-S157 | CONFIRMED | git grep in OP: L435 (def), L2699, L4261 only; OP L4510. |
| P4-S158 | CONFIRMED | OP L620-624; main.py L3071-3072, L3084; `_smart_tgt_config` read only at OP L1748-1749, L2207, L2230-2231 (none on the exit path); `_emergency_exit_buffer_pct` read only at OP L3905. |
| P4-S159 | CORRECTED | One line wrong: `truncate_tag_for_broker` is used at SEM L452 (`tag=...`), not L453 (the closing parenthesis). The rest holds: every name imported at SEM L55-70 is used (threading L136; Dict L138; Optional L112, L229; Any throughout; DEFAULT_SL_LIMIT_OFFSET_PCT L111; DEFAULT_TICK L651, L654, L656; EMERGENCY_EXIT_BUFFER_PCT and marketable_limit_price L438; calc_sl_limit_price L565; round_to_tick L529; _strong_close L290, L293). A01 M-31's unused import is orders/shadow_tracker.py L56 (A01_AUDIT_2026-11-05.md L1723: "imports PRODUCT_TO_INTENT and never uses it"); grep of shadow_tracker.py finds the name only at L56. Writer's open point 6: see section D. |
| P4-S160 | CONFIRMED | main.py L3427; SEM L127-129; main.py L3817-3831 (no `enabled=`); CL L1588; SYS L634. |
| P4-S161 | CONFIRMED | SEM L131, L526-528; CL L1589; SYS L635. |
| P4-S162 | CONFIRMED | SEM L132, L287; CL L1590; SYS L636. |
| P4-S163 | CONFIRMED | SEM L133; CL L1591; SYS L637. |
| P4-S164 | CONFIRMED | SEM L134; CL L1592, L1602-1607; SYS L638. |
| P4-S165 | CONFIRMED | SEM L130; CL L1593, L1595-1600; SYS L639. |
| P4-S166 | CONFIRMED | main.py L3829-3830; PM L159; SEM L111, L125, L565-567; CL L346, L351, L357-363, L374-379; SYS L204, L206; PM L124; SEM L62, L438. |
| P4-S167 | CONFIRMED | main.py L3422-3423, L3557-3558; CL L1208 (1800.0); SYS L537; ORC L1524; CL L1035, L1061-1066; SYS L468, L474. |
| P4-S168 | CORRECTED | One line wrong: the tag "STRUCT_EXIT" is at SEM L452, not L453. The rest holds (SEM L127-134; CL L1595-1607; PM L27, L124; OM L592). |
| P4-S169 | CONFIRMED | CS L353-368; main.py L3832, L1737-1741; EV L290-296 (`thread_name_prefix=f"ev_{event_type.__name__}"`). |
| P4-S170 | CONFIRMED | SEM L136, L520, L580; zone_cache.py L33, L43-44; OP L647, L1775-1776, L1810-1811, L1943-1944, L2295-2296; SS L236, L527-531. |
| P4-S171 | CONFIRMED | Label right; broker/rate_limiter.py L202-246; CS L363-368; MON L618-630. |
| P4-S172 | CONFIRMED | SEM L40-42, L138; zone_cache.py L5, L34. |
| P4-S173 | CONFIRMED | OP L773-839 (L803, L813-833, L784-788); SS L1057-1077 (no trades-status filter). Called at main.py L3955, after the monitor's own `rehydrate_from_store` (L3952) and before `order_monitor.start()` (L3960). |
| P4-S174 | CONFIRMED | Label right; SEM L204-206; zone_cache.py L51-56. |
| P4-S175 | CONFIRMED | Label right (INTERPRETATION). The one FH-37 fact is proved from OP L815-832 and SS L1074-1075; the close follows from OP L1776-1786, L2299 (EOD -> EOD_SQUAREOFF), L2328 (LIMIT_TRIPLE -> MIS), OM L661 (EXITING accepted), OM L105-109 (OWN_EOD). The re-tracking is the monitor's (MON L386-482, keyed on the broker id, L423, L463-475), cited only, as the writer says. Writer's open point 7: see section D. |
| P4-S176 | CONFIRMED | Label right; SS L1074-1075; OP L1778-1780. |
| P4-S177 | CONFIRMED | SEM L179-185 and each handled path at the lines given; CS L365-368. |
| P4-S178 | CONFIRMED | OP L2314-2526 at the lines given; P4-S089. |
| P4-S179 | CONFIRMED | Label right. No logging handler in non-test code turns a CRITICAL log into an alert (core/logger.py L33 "Does not send alerts"; no `logging.Handler` subclass found by git grep). |
| P4-S180 | CONFIRMED | SEM L529, L565-567, L437-438, L587, L647-656; PM L27, L127-153; ZA L1109-1114, L1436-1452; OP L2340-2341, L2363-2366; broker/cost_calculator.py L291-300; OM L640-673. |
| P4-S181 | CORRECTED | A NaN candle close does not stop the trail. The zone is selected on the candle's high (LONG) or low (SHORT) (SEM L214-215) and the proposal and the only-tighten test use the band and the stored stop (L526-543); the wrong-side test uses the LTP, and when the quote fails or is not positive its fallback is `float(candle.close)` (L548), a NaN for which both `ltp <= new_sl` and `ltp >= new_sl` are False (Python float semantics: INTERPRETATION), so the guard passes and the modify is sent (L549-571). A NaN close does prevent a break (L289, L292). A NaN band is never selected (L266, L273), so no break and no trail. The other clauses (L644-645, L195-201, L428, L631, negative buffers) are right. |
| P4-S182 | CONFIRMED | Label right. |
| P4-S183 | CONFIRMED | SEM's only `_candle_store.` calls are L150 and L168; candle reads are `symbol` (L188; also L184 in the error log of `on_1m_close`), `high`/`low` (L214), `close` (L286, L310, L339, L548), `ts` (L659); `_strong_close` reads high, low, close (retest_confirm.py L133-136); no open, volume, instrument_token or is_synthetic read. |
| P4-S184 | CONFIRMED | orders/sl_breach_monitor.py L176, orders/cnc_gtt_monitor.py L296-300 and L584, OP L2709 read as stated. |
| P4-S185 | CONFIRMED | Label right: each of (a) to (m) depends on production values, broker answers or runtime timing that the code cannot show. Cited lines checked: EV L93-107 (OrderFilled fields, no substitution flag), OP L2354-2360 and OM L613, MON L86, L762-765, L785-790, SS L232-237 (timeout=30), broker/rate_limiter.py L202-246 (acquire wait loop); the rest were checked under the statements named. |
| P4-S186 | CONFIRMED | AP-01 to AP-18 restate the statements named and the line references read as cited (SEM L62, L192, L204-206, L317, L351-356, L365-410, L420-438, L462-501, L514-611, L620-632, L658-672; main.py L3549, L3807, L3833-3837, L1737; SYS L529, L540, L634; PM L124, L208-210; ZA L505, L531-534, L1111-1112, L1277; core/schema.sql L343-346, L364; CS L331-347; CL L1595-1607; ORC L1500-1551; effect_telemetry.py L248-256). Cross-references to statements match their subjects. Each point keeps the label of its statements (AP-10's KNOWN DEFECT test fails at (c), see P4-S051). |
| P4-S187 | CONFIRMED | AP-19 to AP-39 restate the statements named; cited lines read as stated (OP L1818-1829, L1948-1959, L2314, L2323-2337, L2346-2360, L2379-2392, L2406, L2493-2506, L4510-4531, L4568-4574; OM L148-171, L574-577, L588-611, L741-752; MON L618-630, L705-709, L782-790, L943-944, L989-990, L1006-1007, L1085-1086, L1252-1262; EV L93-107, L325-345; cost_calculator.py L272-290; main.py L820-843; SS L1057-1077). AP-20's cross-reference to P4-S127 is subject to that statement's correction (PARTIAL is published on every PARTIAL poll), which does not change AP-20. |
| P4-S188 | CORRECTED | Correct fact (label FACT stands): SEM's kill-switch references are "956-963" (SEM L350), "971-1017" (SEM L367) and "976-981" (SEM L74), so AP-41's span is KS L956-1017, not L956-981 (P4-S150 itself lists them correctly). AP-40 (SEM L460-461), AP-42 (OM L562 "order_placer.py:2249"; the mapping is OP L2379), AP-43 (core/schema.sql L155-157 name only kill_switch hard_kill) and AP-44 (OP L491-492 "not consulted"; OP L2324, L2328, L2437, L2490 read them) read as stated. AP-41's breakeven reference is as corrected under P4-S150. |
| P4-S189 | CONFIRMED | Pointers checked: main.py L3421-3443, L3549-3572, L3804-3837, L1599, L1617, L1737-1741, L4252, L3014-3019, L3040-3042, L3046-3050, L3061, L3081, L3829-3830, L820-843; CL L346, L351, L357-363, L374-379, L1035, L1061-1066, L1577-1607; SYS L204, L206, L474, L509, L529, L634-639; SS L1207-1250, L1057-1077; OM L640-673, L741-752; OP L2499-2502, L2416-2421, L2448-2458; core/schema.sql L155-161, L291-300, L343-346, L364; ZA L494-506, L560-569, L1021-1082, L1084-1155, L1266, L1277, L1383-1407; MON L1037-1051, L716-733, L746-757; cost_calculator.py L303-345; CS L233-251, L353-368; signal_processor.py L365-373; config_auditor.py L222-239; zone_cache.py L41-49; retest_confirm.py L130-137; PM L27, L124-153, L162-217; fund_manager.py L1204-1214; eod_squareoff.py L11-13, L37, L1063; KS L1521, L1598. Ledger Revision 2 L1-093 owner text names "A14 (delivery)". Minor: zone_cache.py L5 is the class docstring's first line; the TTL is applied at L47-48. |
| P4-S190 | CONFIRMED | OP L2634, L2786, L3050, L3071, L3278, L3708, L3729, L3977 (fill-map writes), L3267 (`_cancel_broker_orders` call), L2699 (inside `retry_tgt_for_trade`, L2660), L3817-3829 (OP `_mark_trade_exiting`), L2489-2526; slippage_recorder.py L113-114; shadow_tracker.py L56, L194, L269 read as stated. The leads named exist with the subjects given (P1-S112, P1-S117, P1-S119, P1-S144, P1-S161; P2-S129, P2-S133, P2-S144, P2-S145, P2-S148 to P2-S150, P2-S152). |
| P4-S191 | CONFIRMED | Scope question: not answered (brief). Cited facts hold: `_flatten_one` SEM L412-510; ORC L1500-1551 with the flat/holding split at L1540-1545; OP L773-839; P4-S050, P4-S139, P4-S140, P4-S175 confirmed. |
| P4-S192 | CONFIRMED | Scope question: not answered. Cited facts hold: OM L148-171; MON L895-908 (avg and qty kept only when a PARTIAL poll raises filled_qty) and L989-994 (final figures used for the event only); ledger Revision 2 marks FH-04 "P4 (cited)"; BRIEF_P4 L30-31 records that D-52 D1 governs. |
| P4-S193 | CONFIRMED | Scope question: not answered. Cited facts hold: MON L785-790 (unknown_status WARNING, no transition), L828-829, L943-944, L1085-1086 (exit-leg exemptions). |

## B. MISSED items
STATUS: DONE (3 items)
- P4-M01 [INTERPRETATION] (adds to P4-S080 and AP-19) When the OrderFilled dispatch for an exit leg raises (the get_trade case of P4-S080), the monitor's `untrack` at MON L1020 is skipped, and no other in-process path untracks a COMPLETE exit leg: the force-close and shutdown cancels skip exit legs (MON L827-828, L550-551), and on every later poll `_handle_complete` returns at MON L992-994 after `_safe_transition` refuses COMPLETE -> COMPLETE with a DEBUG line only (MON L1252-1262). So the leg stays in `_watched` and costs one `get_order_history` broker call per poll cycle until a restart, with no WARNING after the first cycle's "order_monitor.process_order_failed" (MON L623-630). The draft says the close is not retried but not that the leg stays watched.
- P4-M02 [FACT] (intent source for P4-S039, P4-S145, AP-04 and the KNOWN DEFECT test (d) there) The kill switch's `_cancel_trade_resting_exits`, which SEM's comment says it mirrors (SEM L367), writes CANCELLED only `WHERE order_id = ? AND status NOT IN (<terminal set>)` and logs INFO when the write is a no-op, with a comment ("M-C8") that names the overwrite of a filled exit as the outcome to avoid (capital/kill_switch.py L1602-1603, L1642-1659). SEM's UPDATE has no such predicate (SEM L396-402). Like SEM, the kill switch does not read the cancel's result (KS L1634-1640); only the status guard differs. The draft cites KS L1651 only in a grep list (draft L466) and does not record this contrast.
- P4-M03 [FACT] (adds to P4-S077) The list of `_fill_map` writers omits OP.place's SL and TGT blocks, OP L1630 (leg SL, not for CO_PLUS_TGT, L1624-1628) and OP L1655 (leg TGT, L1653), inside `place` (OP L871). Ledger Revision 2 cites them under FH-38 (OP:1623-1650, OP:1652-1675, "run only when the protocol returns their ids, and both protocols return them empty at the baseline"); that last point is the ledger's lead and was not proved in this check. No answer in the draft relies on them (P4-S190), so the omission is a completeness point only.

## C. Inherited items and M1 records check
STATUS: DONE (no discrepancy)
- Primary items (27; draft 12.1): L1-007, L1-008, L1-011, L1-014, L1-028, L1-029, L1-033, L1-043, L1-045, L1-049, L1-061, L1-071 to L1-081, L1-086, L2-04 to L2-07. Added side (5; draft 12.2): L1-048, L1-052, L1-059, L1-089, L1-092. Each title, original owner text, classification, status and treatment in the draft matches ledger Revision 2 exactly (compared line by line), and the set matches BRIEF_P4's allocation (L64-73), including the part tags of the shared items ([P4, P2] on L1-011 and L1-045, [P4, P7] on L1-028).
- M1 records (13; draft 12.3 and 12.4): P4 first R-10, R-16, R-23, R-45, R-46, R-47, R-48, R-51; added side R-07, R-09, R-15, R-41, R-43. Header lines, summaries and owner text match ledger Revision 2 exactly. R-07 and R-16 stay UNKNOWN (P4-S060, P4-S135, P4-S185 (d) and (k)); the A11-side facts recorded for each record were checked under the statements the draft names (P4-S183 and P4-S184 confirmed here).
- FH items: FH-02 (P4-S078, P4-S079) and FH-03 (P4-S081 to P4-S084; the draft uses the ledger's corrected ranges OP:1817-1830 and OP:1948-1959, docstring OP:1931-1933) confirmed. FH-04 was checked as study statements (D-52 D1 governs despite the ledger's "P4 (cited)", BRIEF_P4 L30-31): P4-S085 to P4-S088 confirmed against OM L148-171 and L741-752 and MON L895-908, L989-994. FH-37 is cited with one fact proved (OP L773-839; P4-S173 confirmed); FH-36 and FH-38 are not relied on (see P4-M03 for an omitted FH-38 site).
- M2 pointers A05 HA-03 (P4-S183) and A08 FC-16 are present (draft 12.5).
- Discrepancies with ledger Revision 2: none found.

## D. Writer's open points
STATUS: DONE (all 9 confirmed; point 6 with a line correction)
1. P4-S050/P4-S051, AP-10 (flatten not in the fill map): CONFIRMED. SEM never writes `_fill_map` (no reference in SEM); `_on_order_filled` returns when the internal id has no entry (OP L1776-1780); the only other OrderFilled subscriber is slippage_recorder.py L113 (async, log rows only). The EOD square-off likewise does not write the map (OP L403-404). The comment at SEM L460-461 is not borne out. The KNOWN DEFECT test for P4-S051: (a), (b), (d) hold; (c) fails, as structure_exit_enabled is false as committed (SYS L634; main.py L3807), so the label stays as the draft gives it.
2. P4-S080, AP-19 (get_trade exception): CONFIRMED. OP L2314 is the only store call outside a try in `_handle_exit_fill`; EventBus collects and raises EventDispatchError (EV L325-345); MON L999-1012 is not in a try, so L1014-1020 is skipped and MON L623-630 logs it; the next poll's COMPLETE -> COMPLETE returns False (MON L1252-1262) and `_handle_complete` returns at L993-994. Addition: the leg then stays watched and polled each cycle (P4-M01).
3. P4-S059/P4-S070/P4-S071, AP-12 (trail compares the stored stop): CONFIRMED. SEM L531-543 compare with the row read by `_get_sl_leg`; none of the non-test `UPDATE orders` sites sets trigger_price or price, and the trail writes nothing; a later zone whose candidate stop lies between the stored and the broker stop passes the tighten test against the stored stop and lowers the broker stop. Not a KNOWN DEFECT: (c) fails (switch false as committed).
4. P4-S052, AP-09 (track before insert): CONFIRMED. `track` at SEM L462-477 precedes the INSERT at L479-501; OM's UPDATE ... WHERE order_id = ? (OM L741-752) matches no row and does nothing if the status event arrives first, and the later INSERT writes 'OPEN', which rehydration would read (SS L1057-1077). Timing UNKNOWN, as P4-S185 (c) says.
5. P4-S064/P4-S065, AP-14 (limit 0.0): CONFIRMED. For a SELL stop at trigger 0.05 with offset 0.005 and tick 0.05, 0.05 x 0.995 = 0.04975 rounds down to 0.0 (PM L208-210); SEM L565-571 does not check it; ZA snaps price only when price > 0 (ZA L1111-1112), so 0.0 is sent. The broker's answer is UNKNOWN (P4-S185 (e)).
6. P4-S159, L1-008 (unused import): CONFIRMED with a line correction: `truncate_tag_for_broker` is used at SEM L452, not L453 (see P4-S159, P4-S168). The import and use facts otherwise hold; orders/shadow_tracker.py L56 `PRODUCT_TO_INTENT` is the unused import A01 M-31 names.
7. P4-S173/P4-S175/P4-S176, AP-37 (restart rehydration): CONFIRMED. `rehydrate_fill_map` (OP L773-839) reads rows with no trade-status filter, keys by broker id, and maps a structure-exit EOD row to exit reason EOD_SQUAREOFF; close_trade accepts EXITING (OM L661); main.py calls the monitor's rehydrate (L3952) and then the fill-map rehydrate (L3955) before start (L3960); rows marked CANCELLED are not selected (SS L1057-1077).
8. P4-S106/P4-S107, AP-28/AP-42 (one WARNING, OM L562 reference): CONFIRMED. ValueError comes from the not-found branch (OM L550-552), the ceiling (OM L593-611) and the lost compare-and-swap (OM L675-694), all caught at OP L2379-2385 under "order_placer.exit_fill_already_closed"; the exit_reason and closure_source ValueErrors are unreachable from this caller. OM L562's "order_placer.py:2249" is stale (OP L2249 is a parameter of `_format_exit_alert`); the mapping is OP L2379.
9. P4-S090, AP-21 (PARTIAL exit leg): CONFIRMED. The exit-leg exemptions are MON L828-829, L911, L943-944, L1085-1086, L1149-1150 (the fill-timeout and price-move checks are reached only from `_handle_open`, MON L880-881); nothing in P4's code handles a leg that stays PARTIAL. P4-S090's grep list of comment sites is incomplete (OP L2672, L3959 not listed), which does not change the answer.

## E. Summary counts
STATUS: DONE
- Statements checked: 193 (P4-S001 to P4-S193).
- CONFIRMED: 187.
- CORRECTED: 6 (P4-S127, P4-S150, P4-S159, P4-S168, P4-S181, P4-S188).
- NOT SUPPORTED: 0.
- OUT OF SCOPE: 0.
- MISSED items: 3 (P4-M01 to P4-M03).
- Writer's open points: 9 of 9 confirmed (point 6 with the line correction L452).
- Inherited items and M1 records: 32 items and 13 M1 records checked against ledger Revision 2; no discrepancy.
- KNOWN DEFECT tests (A01_AUDIT section 1.6): P4-S051 and the AP-12 mechanism fail condition (c) (structure_exit_enabled false as committed); P4-S145's refused-cancel write fails (c) likewise; P4-S087 holds (a) to (c) but (d) is not shown (MON L1221-1225), so INTERPRETATION stands. No label was raised to KNOWN DEFECT.
- Check finished: 11-Dec-2026 17:59 IST
