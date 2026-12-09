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
STATUS: DONE

P3 draft:
- P3-M01 FACT: the live monitor never publishes status "EXPIRED". The broker-status sets are OPEN/"TRIGGER PENDING"/SUBMITTED, PARTIAL, COMPLETE, CANCELLED, REJECTED (MON:85-89); the dispatcher has no EXPIRED branch, so a broker EXPIRED status falls to the "order_monitor.unknown_status" warning and the order stays watched (MON:770-790); no MON call site transitions to EXPIRED (MON:564, 780, 783, 840, 879, 908, 930, 968, 992, 1064, 1113, 1123, 1198). INTERPRETATION: like REJECTED (P3-S034), the EXPIRED value in A10's terminal filter (OP:1939), in OrderPartiallyTerminated.reason (EV:130; MON:1049 comment) and in the zero-fill release reason is not produced by the live monitor; the published OrderStatusChanged statuses are OPEN, PARTIAL, COMPLETE, CANCELLED and FAILED only. Affects P3-S010, S033, S034, S041, S125. (The OSM also has no PARTIAL -> EXPIRED edge, OSM:15; A04's.)
- P3-M02 FACT (correction carried as a missed fact, see P3-S070): publish failures reach different catchers by event: OrderStatusChanged inside MON _safe_transition (MON:1311-1349, swallowed, caller continues); OrderFilled and OrderPartiallyTerminated to the poll-cycle catch (MON:623-630), skipping untrack (MON:1020) or the terminal transition and untrack (MON:1064-1070). A10 consequence: an exception from an A10 protective call on the fallback path never reaches the monitor's poll loop; on the full-fill and partial-terminated paths it leaves the order watched (the A01 M-08 / A04 MO-26 subjects; A10 side only).
- P3-M03 FACT / INTERPRETATION (B1 routes on rehydrated ENTRY orders after restart; entry-side consequence): a rehydrated watch entry carries leg = the orders row's leg ("ENTRY"), placed_at = orders.placed_at (MON:452-456, 463-472), filled_qty 0 and tgt_price/sl_price 0.0 (defaults MON:66-71). Therefore R5 (fill timeout, MON:1085-1113) cancels any rehydrated working entry older than fill_timeout_sec at its first OPEN poll; R3 cancels it at its first PARTIAL poll (MON:904-930); R1/R2 also take it; R6 is skipped (MON:1151, tgt/sl 0). Every resulting event carries internal_order_id = broker id and is dropped by OrderPlacer (P3-S019, P3-S021): no release (no reservation in memory, OP:790-794), no trade-status write (the trade row keeps its pre-restart status, for example PENDING), no protective handoff for a partial; OrderManager still writes the orders row CANCELLED (or FAILED on an R5 cancel failure, which also fires on_orphan -> soft_kill, main.py:825-829). Runtime occurrence: UNKNOWN / NOT ESTABLISHED. Recovery is A12's.
- P3-M04 FACT (A12 pointer): orders/order_reconciler.py:3447-3464 reads OrderPlacer._fill_map through the private attribute (with _fill_map_lock obtained by getattr) as a fallback SL check; and orders/order_reconciler.py:4261 calls remove_from_timeout_recovery. Under A04 CS-08 (reconciler built without the placer) both are unreached in the main.py wiring (inherited; not re-examined). Completes P3-S007, S014, S132.
- P3-M05 FACT: the primary partial path can also carry avg_fill_price 0.0: MON:765 sets avg_price = latest.avg_price or 0.0, MON:897 stores it on the watch entry when the polled quantity rises, MON:1045 publishes it, OP:1833 passes it to commit_to_used, record_entry_fill, the protective call (OP:1886/1894) and the alert, with no check (P3-S025 records the absent check). Completes P3-S128 (which names only the fallback path).
- P3-M06 FACT / INTERPRETATION (duplicate cancels, no duplicate A10 event): _handle_open runs R5 and then R6 on the same entry in the same call (MON:880-881); after R5 has already cancelled (or failed) the order, R6 can issue a second cancel_order on it; any second transition is terminal -> terminal and returns False without publishing (MON:1250-1262), so no second event reaches A10. Brief section 2 asks for repeated events; this is the only repeated-cancel path found.

Carve-out addendum:
- P3A-M01 FACT (input passed): the fill price the handlers pass can be 0.0 on two paths: the status-change fallback when OrderStatusChanged carries None (OP:2024 -> 2076) and the partial-terminated path when the monitor's recorded average is 0.0 (P3-M05; OP:1833 -> 1886). With qty_filled > 0 the early return (P3A-S003) does not apply, so calc_tgt_price receives entry_price 0.0 (OP:2874, 3168) and, on the LIMIT path, place_exits receives entry_fill 0.0 (OP:2907), the value the protocol's comment calls "fail open, no polarity check" (OPL:281-282). The caller makes no check on the fill price before either call (absent; OP:2863-2907). What calc_tgt_price returns for that input is A09's.

## C. Inherited-item check
STATUS: DONE

- IDs and owner topics: every ID in P3-S108 and P3-S109 is in direction Revision 1 section 5 under the stated topic. The 83 IDs of P1-S106 (confirmed by the P1 checker as in the direction) are partitioned exactly into 23 (11.2) + 60 (P3-S109), recomputed with no overlap and no omission. The six handler-side additions exist in the direction: A01 C36a (line 137), A02 T-14 (150), A02 K-28 (153), A04 CS-08 (184), A07 XS-19 (244), A09 PD-10 (259). The addendum's items A09 PD-06 (256), PD-07 (257), PD-10 (259) and A07 RP-09 (241) also exist.
- Subjects: the one-line subjects in P3-S108 match the findings register (algocore_system ac94171, AUDIT_FINDINGS_REGISTER_2026-11-06.md) for M-08, P-06, P-09, R-01, R-04, R-06, R-14, MO-02, MO-03, MO-04, MO-11, MO-12, MO-13, MO-14, MO-26, CS-08, C36a, K-28, IN-02, VO-12, FL-02, FL-06, FL-07, LR-05, PD-06, PD-07, PD-10.
- A10-side facts cited: verified through the statement verdicts in A1 (all cited statements CONFIRMED or CORRECTED only in detail; none NOT SUPPORTED). Two suggestions, no reclassification: (1) A04 MO-12 / MO-13 / MO-26 and A01 M-08 lines may also cite the P3-S070 correction (publish-failure catchers by event, P3-M02); (2) the A02 T-14 line may also cite P3-S050, because the direction's A02 lead (line 300) joins order_protocol and the trailing_sl_* guard.
- Plan section 3b items (A05 IN-07; A04 CS-10, PR-10, PR-11, CG-02, CG-05, CG-06, CG-07; A09 PD-05, FL-09, FL-27) are all in P3-S109 (for P5); P3 records no exit-code fact for them, which is consistent with 3b (P5 records the handoff point and the A11 explanation). No owner, ID, classification, status or treatment is changed by the draft or the addendum.

## D. Writer's open points
STATUS: DONE

1. S019, S096 (post-restart ENTRY events dropped): CONFIRMED. OP:812-833 skips every leg except SL/TGT/EOD; main.py:3955 call; MON:386-480 re-watches every row of the same query with no leg filter, keyed by the broker id (MON:423, 463-475). Events for those orders find no fill-map entry and are dropped silently by all three OP handlers (OP:1778-1780, 1813-1815, 1945-1946). Extension: the monitor's own cancel routes act on these rehydrated ENTRY orders (P3-M03).
2. S043, S045 (get vs pop): CONFIRMED. _on_order_filled: get under lock OP:1775-1776 (no pop); _handle_entry_fill: pop under a second, separate lock section OP:2099-2100, result unchecked; partial/status handlers pop at OP:1810-1811 and OP:1943-1944. No-double-processing for OrderFilled rests on the monitor: OrderFilled is published only after a successful COMPLETE transition (MON:992-994), the OSM rejects any transition out of a terminal state including self-loops (OSM:11-20, 27-28), and _safe_transition returns False for terminal -> terminal (MON:1250-1262). The poll loop is one thread (MON:594-600); R1 (shutdown thread) never publishes OrderFilled. Runtime interleaving UNKNOWN.
3. S002, S050 (breakeven unreachable): CONFIRMED both disablers (OP:498-503 no strategy_obj slot and no assignment anywhere; main.py:3061-3087 passes no breakeven_manager, default None OP:577, 622).
4. S051-S052 (smart target ignores enabled; not reached): CONFIRMED (OP:2204-2208 no enabled test; OP:961/572 LIMIT_TRIPLE; main.py passes no default_order_protocol).
5. S030 (missing severity): CONFIRMED. TelegramNotifier.send(self, severity, title, body, source_module, context=None, write_sentinel=True) (alerts/telegram_notifier.py:348-356); the OP:1906-1910 call passes title, body, source_module only, so Python raises TypeError (missing positional 'severity'), caught at OP:1911-1912. INTERPRETATION label correct; delivery UNKNOWN at runtime only in the sense that no logs were read.
6. S065, S066, S039, S064 (B1 cancel routes): CONFIRMED, with two corrections elsewhere: R4's ENTRY exclusion holds only on the first PARTIAL poll (P3-S062), and the publish-failure catcher differs by event (P3-S070 / P3-M02). B1 limits respected by the draft (no broker mechanics studied beyond the interface).
7. S036, S027, S023, S034, S073 (status words; REJECTED): CONFIRMED. Trade: FAILED on every zero-fill termination (OP:2005-2008), OPEN via record_entry_fill (OM:413), unchanged (PENDING after OP:1065) while working; trades CHECK allows PARTIAL, CANCELLED and REJECTED* (core/schema.sql:158-161). Orders CHECK lacks REJECTED (core/schema.sql:343-346); the monitor maps broker REJECTED to FAILED (MON:782-783). Add: EXPIRED is not published either (P3-M01).
8. S103 (orders row vs trades row on a full fill): CONFIRMED (MON:989-992 compute final figures without writing them to the watch entry; MON:1322-1326 build OrderStatusChanged from the entry; watch entry fill figures written only at MON:895-897; OrderFilled carries final_qty/final_price MON:1006-1007).
9. S077 (record_entry_fill from terminal): CONFIRMED. UPDATE sets 'OPEN' with no status condition (OM:410-421); the trigger (core/schema.sql:291-300) raises when OLD is terminal and NEW differs, which 'OPEN' always does; all three callers swallow (OP:1873-1878, 2063-2068, 2145-2150).
10. S012 (subscriber order): CORRECTED to FACT: list append (EV:298) and in-order iteration (EV:322-327), construction order main.py:3046 before 3061; only two subscribers exist (OM:144, OP:700). See A1.
11. S108-S110 (inherited scoping): CONFIRMED (section C).

## E. Summary counts
STATUS: DONE

- P3 draft (134 statements): CONFIRMED 125 (three with wording/line nits: S042, S049, S057); CORRECTED 9 (S002, S012, S014, S023, S041, S062, S070, S080, S132); NOT SUPPORTED 0; OUT OF SCOPE 0.
- Carve-out addendum (21 statements): CONFIRMED 20 (one line nit, S017); CORRECTED 1 (S009); NOT SUPPORTED 0; OUT OF SCOPE 0. The addendum stays inside the plan section 3a carve-out.
- MISSED items: P3 six (P3-M01 to P3-M06); addendum one (P3A-M01).
- Main corrections: S070/M02 (publish-failure catchers differ by event: OrderStatusChanged errors are swallowed inside MON _safe_transition; OrderFilled / OrderPartiallyTerminated errors reach the poll-cycle catch and skip untrack / the terminal transition); S041/M01 (the live monitor publishes only OPEN, PARTIAL, COMPLETE, CANCELLED, FAILED: no SUBMITTED, TRIGGER_PENDING or EXPIRED); S023/S062 (ENTRY partials are cancelled at the first PARTIAL poll; R4's ENTRY exclusion holds only on that first poll); S012 (subscriber order is a FACT; only two subscribers); S014/S132/M04 (reconciler also calls remove_from_timeout_recovery at :4261 and reads _fill_map privately at :3447-3464); S080 (FAILED -> FAILED passes the trigger); S002 (grep-hit parenthesis incomplete).
- Writer's open points: 10 CONFIRMED, 1 CORRECTED (point 10, S012 upgraded to FACT).
- Inherited-item mapping: confirmed (23 + 60 = 83; six handler-side additions valid; no record changed).
- Labels: no runtime claim found labelled FACT without surviving evidence; UNKNOWN / NOT ESTABLISHED used correctly throughout.
Check completed: see the last progress-log line for the time.
