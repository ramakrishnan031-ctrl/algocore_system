# A10 P3 CHECK — checker verdicts on the P3 draft and the carve-out addendum

Draft checked: /home/claude/a10_fieldwork/P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md
SHA-256 at start: bf53f83fe6e3307ff775f6475263a80460c487fa0c9d1ac412e4bec054e70727
Addendum checked: /home/claude/a10_fieldwork/P3/A10_P3_CARVEOUT_ADDENDUM.md
SHA-256 at start: 72a4aaf776ebe7b4b81bb852b933f702685045612693e44d6bd2d1fad1393712
Baseline: legacy trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main @ ac941714a5b32bc8b991731e3c9097c69e6ce814
Check started: 09-Dec-2026 13:53 IST (checker helper; static reading only; no legacy file run, imported or tested; no endpoint contacted)
Abbreviations as in the draft: OP = orders/order_placer.py; OM = orders/order_manager.py; MON = broker/order_monitor.py; EV = core/events.py; SS = core/state_store.py; OSM = broker/order_state_machine.py; FM = capital/fund_manager.py; OPL = orders/order_protocol_limit.py.

## A. Verdict table
### A1. P3 draft (P3-S001 to P3-S134)
STATUS: DONE (134 statements)

| Statement | Verdict | Note |
|---|---|---|
| P3-S001 | CONFIRMED | __slots__ OP:498-503; constructor OP:505-519 (7 required, 5 defaulted); only check `leg not in _VALID_LEGS` OP:520-524. |
| P3-S002 | CORRECTED (minor, parenthesis only) | Core FACT confirmed: no `strategy_obj` slot; no assignment of `strategy_obj` on a _FillEntry anywhere. The parenthesis "the other hits are allocation/models.py:25 and allocation/portfolio_allocator.py:73-86" is incomplete: non-test `git grep strategy_obj -- '*.py'` also hits OP:2177-2183 (the reads themselves), signals/signal_processor.py (a local variable, e.g. :948-1002, :1184, :1459) and scripts/replay_signals.py:97-159. None is an attribute assignment on a _FillEntry. |
| P3-S003 | CONFIRMED | Docstring OP:480-496; leg taxonomy comment OP:393-405 (quoted text exact). Label intent source correct. |
| P3-S004 | CONFIRMED | Insert OP:1588-1607 keyed by result.entry_internal_id; condition also requires result.entry_broker_order_id truthy (OP:1588). tgt_risk_reward `or 0.0` OP:1606. |
| P3-S005 | CONFIRMED | Field uses verified OP:1767-2239. qty is also read in the zero-fill log (OP:1970); still no arithmetic use. Note: the PARTIAL FILL alert uses event.symbol (OP:1902, 1907), not fill_entry.symbol. |
| P3-S006 | CONFIRMED | OP:645-647. |
| P3-S007 | CONFIRMED | All accesses verified with lock. Completeness note: outside the entry-side scope, orders/order_reconciler.py:3447-3464 reads op._fill_map (private attribute, under _fill_map_lock via getattr) — see MISSED P3-M04 (A12 pointer). |
| P3-S008 | CONFIRMED | OP:693, 697, 700; EV:268-298 (default async_dispatch False), EV:300-345. |
| P3-S009 | CONFIRMED | Publishers verified by git grep (MON:1000, 1038, 1334; broker/zerodha_adapter.py:2394 source_module "zerodha_adapter_paper"). INTERPRETATION label right. |
| P3-S010 | CONFIRMED | EV:82-107, 111-132, 196-219. Note (see MISSED P3-M01): the reason value "EXPIRED" is declared but never produced by the live monitor. |
| P3-S011 | CONFIRMED | MON:989-994, 999-1012, 1020, 1031-1064, 1321-1333. |
| P3-S012 | CORRECTED (label) | The subscription order can be stated as FACT, not INTERPRETATION: subscribe appends to a per-type list (EV:298) and publish iterates that list in order (EV:322-327); OrderManager is constructed (OM:143-144 subscribe) at main.py:3046-3050 before OrderPlacer at main.py:3061-3087 (OP:700). The caveat "other subscribers ... not inventoried" can be closed: non-test git grep shows only OM:144 and OP:700 subscribe to OrderStatusChanged; the reconciler's own OrderManager (orders/order_reconciler.py:320) is built without a bus and does not subscribe. Correct text: FACT: for one OrderStatusChanged publish, OrderManager's orders-row write runs before OrderPlacer's handler, in the publisher's thread; these are the only two subscribers. |
| P3-S013 | CONFIRMED | OP:757-771, 1457-1463, 655-658. |
| P3-S014 | CORRECTED | "The reader is orders/order_reconciler.py:4179" is incomplete: the reconciler also calls remove_from_timeout_recovery at orders/order_reconciler.py:4261 (A12 pointer). Rest confirmed (no caller inside OP). |
| P3-S015 | CONFIRMED | Timeout handler raises at OP:1465 before the fill-map insert/track at OP:1588-1620. |
| P3-S016 | CONFIRMED | main.py:3952, 3955, 3960, 3974; return value unused. |
| P3-S017 | CONFIRMED | OP:802-839; SS:1041-1078. order_protocol is upper-cased (OP:830). |
| P3-S018 | CONFIRMED | OP:784-794. |
| P3-S019 | CONFIRMED | MON:386-480 (no leg filter; synthetic id = broker id MON:423; leg = row leg MON:471); cleanup MON:408. INTERPRETATION correctly labelled; runtime UNKNOWN. See also MISSED P3-M03 (post-restart cancel routes on rehydrated ENTRY rows). |
| P3-S020 | CONFIRMED | OP:1774-1786. |
| P3-S021 | CONFIRMED | OP:1778-1780, 1813-1815, 1945-1946. |
| P3-S022 | CONFIRMED | OP:1767-1786 no try; EV:325-345. |
| P3-S023 | CORRECTED (completion) | Facts confirmed (MON:773-774, 908, 979; OP:1938-1940). Missing qualifier: for an ENTRY leg the first PARTIAL poll itself triggers the immediate cancel (MON:904-930, FIX-130 Option A, route R3), in the same poll right after the PARTIAL transition; so the "partly filled and still working" stage lasts only until that cancel succeeds (then _handle_terminal) or fails (then _fire_orphan, P3-S066). Last sentence should also name the zero-fill terminal path (section 3), not only "a terminal status with a fill". |
| P3-S024 | CONFIRMED | OP:1809-1829. |
| P3-S025 | CONFIRMED | OP:1831-1845; MON:1033. Note: avg_price may be 0.0 when the broker's polled average was falsy (MON:765, 897, 1045); see P3-M05. |
| P3-S026 | CONFIRMED | OP:1849-1863; FM:899, 924-930, 980-985, 986-1040. Continuation after failure confirmed (no return). |
| P3-S027 | CONFIRMED | OP:1866-1878; core/schema.sql:158-161 allows 'PARTIAL'. INTERPRETATION correct (qty_planned untouched by record_entry_fill, OM:410-421). |
| P3-S028 | CONFIRMED | Order and no-try at OP:1880-1896 verified. |
| P3-S029 | CONFIRMED | OP:1881, 1889; no else. Default protocol OP:961 (self._default_protocol), constructor default OP:572. |
| P3-S030 | CONFIRMED | OP:1899-1912; alerts/telegram_notifier.py:348-356 (severity first positional, no default); main.py:2628 builds a TelegramNotifier, passed at main.py:3078; no reassignment between them. INTERPRETATION (TypeError, caught at OP:1911-1912) correct; runtime UNKNOWN correctly labelled. |
| P3-S031 | CONFIRMED | MON:1063-1064; OP:1943-1946; OP:1806-1807; MON:1026-1029. |
| P3-S032 | CONFIRMED | OP:1802-1804 vs body OP:1809-1912. |
| P3-S033 | CONFIRMED | OP:1938-1959. |
| P3-S034 | CONFIRMED | MON:782-783; OSM:9-10; MON:1334-1342. Add (P3-M01): the same holds for "EXPIRED" — no broker status maps to it in MON:770-790 and no MON call site transitions to EXPIRED, so EXPIRED in OP:1939 is also not produced by the live monitor. |
| P3-S035 | CONFIRMED | OP:1963-2015; FM:637-647. |
| P3-S036 | CONFIRMED | OP:2004-2008; core/schema.sql:158-161. |
| P3-S037 | CONFIRMED | No orders-row write in OP:1914-2087. |
| P3-S038 | CONFIRMED | OP:2017-2087. |
| P3-S039 | CONFIRMED | (a)-(d) verified (OP:2024, 2042, 2058, 2061, 2076, 2084; MON:1324-1326; EV:196-219). Note: "the partial-terminated event was not published" includes the four direct-_safe_transition cancel routes (R1, R2, R5, R6) when filled_qty > 0 (P3-S064); the INTERPRETATION is consistent with that. |
| P3-S040 | CONFIRMED | OP:2071-2086 no try. Where that exception then lands: see the P3-S070 correction (the OrderStatusChanged publish failure is caught inside MON _safe_transition, MON:1311-1349). |
| P3-S041 | CORRECTED | Three rows need correction. (1) Row "SUBMITTED / OPEN / TRIGGER_PENDING": the monitor maps broker OPEN, "TRIGGER PENDING" and SUBMITTED to one handler (MON:85, 770-771) that publishes only OSM state "OPEN" (MON:879); no MON call site publishes SUBMITTED or TRIGGER_PENDING (all _safe_transition targets: MON:564, 840, 879, 908, 992, 1064, 1113, 1123, 1198; _handle_terminal callers MON:780, 783, 930, 968). The orders row is written "OPEN". (2) Row "CANCELLED/FAILED/EXPIRED": EXPIRED is not produced by the live monitor (P3-M01); live terminal states are CANCELLED and FAILED only. (3) Row "PARTIAL (working)": for an ENTRY leg the first PARTIAL poll triggers the R3 immediate cancel (P3-S023 correction), so this row is transient. The COMPLETE row's orders figures are the stale watch-entry values (P3-S103). Other rows confirmed. |
| P3-S042 | CONFIRMED | MON:1309-1310; OSM docstring "Single source of truth" is at OSM:5-6 (draft says 4-5; trivial). No A10 read of orders row or broker in OP:1767-2239. |
| P3-S043 | CONFIRMED | OP:2098-2114, 1776, 1784; MON:992-994; OSM:11-20 (terminal no exits; OSM4 at OSM:27-28). Labels right (INTERPRETATION / UNKNOWN). Open point 2: section D. |
| P3-S044 | CONFIRMED | OP:2117-2135; FM:986-1040 (hard_kill call FM:1025-1028). |
| P3-S045 | CONFIRMED | FM:1085-1087 (commit_adopted_entry docstring). INTERPRETATION + UNKNOWN labels right. |
| P3-S046 | CONFIRMED | OP:2138-2150, 2160-2161, 2168-2169. |
| P3-S047 | CONFIRMED | OP:2094-2096. |
| P3-S048 | CONFIRMED | OP:2156-2171. |
| P3-S049 | CONFIRMED (wording nit) | OP:2173-2199. target_price is `float(trade_row.get("tgt_initial", 0) or 0)` (OP:2189), not `trade_row["tgt_initial"]`; same effect. |
| P3-S050 | CONFIRMED | (a) OP:498-503 no slot, OP:2177; (b) main.py:3061-3087 passes no breakeven_manager, OP:577/622 default None. docs/audit/audit_05jul2026.md:669 states both disablers (HISTORICAL). Direction Rev 1 line 300 is the A02 lead cited. Open point 3: section D. |
| P3-S051 | CONFIRMED | OP:2201-2240; OP:1746-1750 contrast; orders/smart_tgt_manager.py:249-264 (ValueError on duplicate; no-op when disabled); main.py:2973-2979 (enabled=True), 3071-3072. Open point 4: section D. |
| P3-S052 | CONFIRMED | OP:961 order_protocol = self._default_protocol; OP:572 default "LIMIT_TRIPLE"; main.py:3061-3087 passes no default_order_protocol. INTERPRETATION label right. |
| P3-S053 | CONFIRMED | create_trade at OP:996-1005 writes sl_initial=sl_price, tgt_initial=tgt_price; no update call in OP:2089-2239. The carve-out addendum P3A-S009 now supplies the write-back fact (no write of actual_tgt_price in OP/OM); the pointer "may add facts here later" is satisfied by P3A-S009. |
| P3-S054 | CONFIRMED | No bus.publish, no kill-switch call/check, no orders write in OP:1767-2240 (grep). |
| P3-S055 | CONFIRMED | OP:2825-2833, 3128-3136. |
| P3-S056 | CONFIRMED | All six rows verified (OP:1881-1896, 2071-2086, 2156-2171). |
| P3-S057 | CONFIRMED (nit) | "OPEN if record_entry_fill succeeded, or still PENDING if it failed": more exactly, its prior status if it failed (normally PENDING; a terminal status when the trigger blocked the write, P3-S077). |
| P3-S058 | CONFIRMED | OP:1898-1912; OP:2087; OP:2173-2239; methods annotated -> None. |
| P3-S059 | CONFIRMED | No try at OP:1880-1896, 2070-2086, 2152-2171. The final hop ("raises EventDispatchError to the monitor") differs by event: see P3-S070 correction. |
| P3-S060 | CONFIRMED | |
| P3-S061 | CONFIRMED | Pointer: orders/full_entry_engine.py:121, 200, 206. |
| P3-S062 | CORRECTED (R4 qualifier) | Routes R1-R6 verified (MON:530-590, 794-867, 883-978, 1074-1126, 1128-1207; main.py:1761-1774, 3004-3011). Correction to R4: the ENTRY-leg return at MON:940 happens only when `first_partial` is true (MON:904, 911); an ENTRY leg seen PARTIAL on a later poll (for example when the R3 _handle_terminal raised before the transition/untrack, MON:1037 publish has no try) falls through to the R4 timeout path. "In practice the '' leg" should be INTERPRETATION. Also R3/R4 publish OrderPartiallyTerminated only if entry.filled_qty > 0 (MON:1033); with a zero recorded fill the zero-fill path follows. |
| P3-S063 | CONFIRMED | reason string f"entry_{status.lower()}_zero_fill" = "entry_cancelled_zero_fill" (OP:1993). |
| P3-S064 | CONFIRMED | MON:564, 840, 1113, 1198 direct transitions; MON:895-897, 1044. UNKNOWN label right. |
| P3-S065 | CONFIRMED | MON:1116-1126; rejection_reason = entry.status_message from the last (OPEN) poll (MON:766, 1328-1333); OP:1975-1989 alert text "Broker rejected entry order after placement."; main.py:825-829 soft_kill. |
| P3-S066 | CONFIRMED | MON:871-875 (also fires on_orphan -> soft_kill, main.py:825-829). |
| P3-S067 | CONFIRMED | R2 force-close fires once per day (MON:812-818), so a failed R2 cancel is not retried by R2; later events of the still-watched order reach A10 normally. |
| P3-S068 | CONFIRMED | MON:602-630 (R2 at MON:615 runs before the per-order loop, outside the per-order try at MON:623); main.py:1767-1774. |
| P3-S069 | CONFIRMED | MON:340-385 (DETECT-ONLY MON:371-374); EV:172-192. Note: the rehydrate_from_store docstring (MON:400-403) still says orphans "must be marked FAILED with capital released" — stale intent text vs MON:346-357 (A04's; mention only). |
| P3-S070 | CORRECTED | The poll-cycle catch (MON:623-630) applies only to exceptions escaping _process_order. For OrderStatusChanged, the publish is wrapped in _safe_transition's own try (MON:1311-1349): an EventDispatchError from a failing A10 handler (for example the fallback path's protective call, P3-S040) is logged as "order_monitor.status_changed_publish_failed" and swallowed there, and the caller then continues (for example untrack at MON:565, 841, 1070, 1114, 1199). For OrderFilled (MON:999-1012) and OrderPartiallyTerminated (MON:1037-1051) there is no try: the EventDispatchError propagates out of _handle_complete / _handle_terminal to the poll-cycle catch, skipping untrack (MON:1020) after OrderFilled, and skipping the terminal transition and untrack (MON:1064-1070) after OrderPartiallyTerminated (so the order stays watched; the re-publish is the A04 MO-26 subject). "The OSM transition is not reversed" is right for OrderFilled and OrderStatusChanged; for OrderPartiallyTerminated the terminal transition has not yet happened. For R1 (shutdown) and R2 there is no OrderFilled/OrderPartiallyTerminated publish, so nothing propagates. Monitor-side consequences remain A04's. |
| P3-S071 | CONFIRMED | OM:148-171. |
| P3-S072 | CONFIRMED | OM:155-163. |
| P3-S073 | CONFIRMED | core/schema.sql:343-346. |
| P3-S074 | CONFIRMED | OM:726-752; callers OM:156, orders/order_reconciler.py:4593 (non-test git grep). |
| P3-S075 | CONFIRMED | (a)-(c) verified; only CREATE TRIGGER in core/schema.sql is :291; OSM:11-28; MON:1312-1318. |
| P3-S076 | CONFIRMED | OM:393-432. |
| P3-S077 | CONFIRMED | core/schema.sql:286-300 (trigger fires only when NEW.status <> OLD.status; 'OPEN' differs from every terminal status, so it always raises from a terminal one); the whole UPDATE statement is aborted, so entry_actual_price/qty_filled are not written either. Open point 9: section D. |
| P3-S078 | CONFIRMED | OM:17-19 vs OM:487-495. |
| P3-S079 | CONFIRMED | OM:454-506; placed_at P2-S090; filled_at MON:997/1010, MON:1035 (partial path, via event.filled_at), OP:2061 (fallback). |
| P3-S080 | CORRECTED (minor) | Facts and callers confirmed (OM:709-716; OP:1065, 1449, 2005, 4448). The INTERPRETATION needs the trigger's same-status exemption: the FAILED write raises only if the trade is already in a different terminal status; FAILED -> FAILED passes (core/schema.sql:286, 297, "WHEN NEW.status <> OLD.status"). |
| P3-S081 | CONFIRMED | OM:718-724; OP:1028. |
| P3-S082 | CONFIRMED | OM:756-761; OP:2181, 2210, 2314 (other callers inside OM: OM:550, 707). |
| P3-S083 | CONFIRMED | OM:763-769; OP:2698 (store.get_orders_for_trade, a StateStore method of the same name, not OM's), 4249, 4492. |
| P3-S084 | CONFIRMED | Pointer. |
| P3-S085 | CONFIRMED | Sequence verified (MON:992 then 999; OP:2117-2150; OM:409-421, 487-495). |
| P3-S086 | CONFIRMED | core/ids.py:60-66; broker/zerodha_adapter.py:605; OM:14-16. |
| P3-S087 | CONFIRMED | |
| P3-S088 | CONFIRMED | Relies on P2 section 5; adapter id generation at broker/zerodha_adapter.py:605. |
| P3-S089 | CONFIRMED | MON:883-908, 981-1012, 1022-1064. |
| P3-S090 | CONFIRMED | |
| P3-S091 | CONFIRMED | |
| P3-S092 | CONFIRMED | core/ids.py:104-124 (tag[:16]); MON:351-354. |
| P3-S093 | CONFIRMED | Enclosing methods verified: OPL:324/346 in place_exits (OPL:270), OPL:560 in place_tgt_only (OPL:527); OP:2715 in retry_tgt_for_trade (OP:2660); OP:2872 in _place_limit_triple_exits (OP:2825); OP:3166 in _place_co_tgt_exit (OP:3128); OP:3565 in _retry_limit_triple_exits (OP:3491); _compute_tgt OP:4387-4389. |
| P3-S094 | CONFIRMED | Queue writer only OP:1458 (grep). |
| P3-S095 | CONFIRMED | |
| P3-S096 | CONFIRMED | FM:1042-1050. INTERPRETATION label right. See P3-M03 for the post-restart cancel-route consequence. |
| P3-S097 | CONFIRMED | main.py:2815, 3952, 3955, 3960-3961, 3968-3971, 3974. |
| P3-S098 | CONFIRMED | OP:1448-1463. |
| P3-S099 | CONFIRMED | |
| P3-S100 | CONFIRMED | config/system_config.yaml:642-644; core/config_loader.py:1687-1689; OP:1749, 2204-2208, 2230-2231; main.py:3072. |
| P3-S101 | CONFIRMED | config/system_config.yaml:194, 739, 740, 660; core/config_loader.py:415-429, 1809; main.py:3004-3011 (min_pending_rr from app_config.system.entry_gate). Production-effective UNKNOWN correctly labelled. |
| P3-S102 | CONFIRMED | |
| P3-S103 | CONFIRMED | MON:989-992, 1322-1326, 1006-1007; the watch entry's fill figures are written only at MON:895-897 (_handle_partial). Open point 8: section D. |
| P3-S104 | CONFIRMED | OP:1810-1811, 1943-1944, 2099-2100. INTERPRETATION consistent with MON:1033-1070 and MON:1250-1262 (COMPLETE -> COMPLETE returns False, no re-publish of OrderFilled). |
| P3-S105 | CONFIRMED | OP:1977; MON:766, 1328-1333. |
| P3-S106 | CONFIRMED | OP:1963; MON:895-897 (fill recorded only on PARTIAL polls), MON:779-783. |
| P3-S107 | CONFIRMED | orders/eod_squareoff.py:1209-1232; SS:1074-1075; OP:818-833; OP:1948-1959. |
| P3-S108 | CONFIRMED | Section C. |
| P3-S109 | CONFIRMED | Section C (writer's scoping note; the plan section 3b items are all in this list, for P5). |
| P3-S110 | CONFIRMED | Recomputed: P1-S106 has 83 unique IDs; 23 (11.2) + 60 (S109) = 83, no overlap, none missing, none extra; S109 per topic A01 4, A03 4, A04 22, A05 8, A06 4, A07 2, A09 16. |
| P3-S111 | CONFIRMED | |
| P3-S112 | CONFIRMED | |
| P3-S113 | CONFIRMED | |
| P3-S114 | CONFIRMED | |
| P3-S115 | CONFIRMED | |
| P3-S116 | CONFIRMED | MON:395-398 cited intent verified. |
| P3-S117 | CONFIRMED | |
| P3-S118 | CONFIRMED | |
| P3-S119 | CONFIRMED | OP:121-124 (OP-NS2) verified. |
| P3-S120 | CONFIRMED | |
| P3-S121 | CONFIRMED | |
| P3-S122 | CONFIRMED | |
| P3-S123 | CONFIRMED | |
| P3-S124 | CONFIRMED | |
| P3-S125 | CONFIRMED | Add EXPIRED alongside REJECTED as a status A10 expects but the live monitor never publishes (P3-M01). |
| P3-S126 | CONFIRMED | |
| P3-S127 | CONFIRMED | OP:779-780 ("broker-order-id-keyed _fill_map") vs OP:1588-1607 verified. Could add the MON:400-403 FIX-071 Part B docstring (stale vs MON:346-357; A04's). |
| P3-S128 | CONFIRMED | Could add that the primary partial path can also pass avg 0.0 (P3-M05). |
| P3-S129 | CONFIRMED | Pointer list verified. |
| P3-S130 | CONFIRMED | OP:1849, 2040, 2118, 1991; main.py:2815; FM:1052. |
| P3-S131 | CONFIRMED | OP:2275 (_handle_exit_fill), 1786; orders/breakeven_manager.py:116; orders/smart_tgt_manager.py:237. |
| P3-S132 | CORRECTED (completion) | Add orders/order_reconciler.py:4261 (remove_from_timeout_recovery caller) and :3447-3464 (private read of OrderPlacer._fill_map, P3-M04) to the A12 pointers. Rest confirmed. |
| P3-S133 | CONFIRMED | FM:1020-1034; main.py:694-701, 825-829. |
| P3-S134 | CONFIRMED | |

### A2. Carve-out addendum (P3A-S001 to P3A-S021)
STATUS: DONE (21 statements)

Boundary check (plan section 3a): every statement stays at inputs passed, result returned, caller use (including `placeable`) and caller sequence/handoff at the seven calls. No statement describes the calc_tgt_price or clamp_exit_into_band implementation (A09) or re-audits a formula. The two statements closest to protocol internals, P3A-S013 (what `_circuit_limits` returns, as the precondition for whether the clamp is called) and P3A-S017 (the clamp flags carried into the result objects and the SL-only route), stop at the precondition/handoff and name A11 for the rest: inside the carve-out. No OUT OF SCOPE verdict.

| Statement | Verdict | Note |
|---|---|---|
| P3A-S001 | CONFIRMED | Call sites verified (OP:2715, 2872, 3166, 3565; OPL:324, 346, 560). Non-test git grep: calls only in OPL (definition orders/price_math.py:284); other hits are comments/docstrings (core/exceptions.py:184, OP:2728, screening/secondary_screener.py:22, OPL:309). None in order_protocol_co.py. |
| P3A-S002 | CONFIRMED | OP:1882-1894, 2072-2084, 2157-2169; OP:572, 961. INTERPRETATION label right. See P3A-M01 (avg 0.0 reaching the call). |
| P3A-S003 | CONFIRMED | OP:2863-2868; OP:3157-3162. |
| P3A-S004 | CONFIRMED | OP:2872-2879; OP:3166-3173. |
| P3A-S005 | CONFIRMED | OP:4153-4178; OP:571, 616; main.py:3061-3087 passes no rr_ratio, so 2.0 is code-effective. |
| P3A-S006 | CONFIRMED | OP:2880-2893; OP:3174-3187 (the log also carries sl_price). |
| P3A-S007 | CONFIRMED | OP:2897-2907 (entry_fill at OP:2907); OP:3191-3201 (no entry_fill on the CO call); OP:3120-3126, 3322-3326. Engine forwards entry_fill on the LIMIT route only (orders/full_entry_engine.py:200-210). |
| P3A-S008 | CONFIRMED | No check or rounding between OP:2872 and OP:2903, nor between OP:3166 and OP:3197. |
| P3A-S009 | CORRECTED (minor) | Grep list exact (14 lines). But "used only at the lines listed in P3A-S006/S007" is not exact: OP:3212 is the CRITICAL log in _place_co_tgt_exit's exception handler (A11), and OP:3565/3581/3766 are the retry method's own variable (P3A-S010). Correct text: used only at the lines of P3A-S006, S007 and S010 and the exception-path log at OP:3212. The "no write-back" fact is confirmed (no write in OP or OM; tgt_initial from create_trade, OP:1005). |
| P3A-S010 | CONFIRMED | OP:3558-3586 (calc_tgt_price imported locally at OP:3564), OP:3763-3768. |
| P3A-S011 | CONFIRMED | OP:2702-2722. |
| P3A-S012 | CONFIRMED | OP:2723-2740, comment OP:2726-2732. |
| P3A-S013 | CONFIRMED | OPL:252-268, 317-323. |
| P3A-S014 | CONFIRMED | OPL:281-282, 324-327. |
| P3A-S015 | CONFIRMED | OPL:328-345, 350-351. |
| P3A-S016 | CONFIRMED | OPL:346-368. |
| P3A-S017 | CONFIRMED (line nit) | OPL:444-445, 523-524; SL-only return is OPL:452-463 (not 465); OP:3341 SLUnplaceableError test is in _is_ltp_validation_error (pointer). |
| P3A-S018 | CONFIRMED | OPL:557-563; entry_fill forwarded by orders/full_entry_engine.py:213-235 from OP:2739. |
| P3A-S019 | CONFIRMED | OPL:564-577. |
| P3A-S020 | CONFIRMED | Sequence consistent with P3A-S001 to S019. |
| P3A-S021 | CONFIRMED | Correctly UNKNOWN / NOT ESTABLISHED. |

## B. MISSED items
STATUS: IN PROGRESS

## C. Inherited-item check
STATUS: IN PROGRESS

## D. Writer's open points
STATUS: IN PROGRESS

## E. Summary counts
STATUS: IN PROGRESS
