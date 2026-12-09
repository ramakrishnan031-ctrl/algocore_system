# A10 P2 CHECK — Entry protocols and submission (checker output)

- Draft checked: /home/claude/a10_fieldwork/P2/A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md (P2-S001 to P2-S144)
- Draft SHA-256 at start: 2235e22cf66f2df7b0825262580738f923b396868ee0130e331f95be03c8d6ff
- Check started: 09-Dec-2026 12:58 IST; prepared by the A10 P2 checker helper (Claude Opus 5.5). Working file, not a project record.
- Legacy baseline: trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb (HEAD verified; static reading only:
  Read, sed/awk, grep, git grep with the four security exclusions; nothing run, imported or tested; no endpoint contacted)
- Records baseline: algocore_system main @ ac941714a5b32bc8b991731e3c9097c69e6ce814 (HEAD verified; read only)
- Method: every cited file:line opened at the baseline; label checked (FACT / INTERPRETATION / UNKNOWN / HISTORICAL /
  OPEN QUESTION). The writer's draft and its log were not edited.

## A. Verdict table
STATUS: DONE

Verdicts: CONFIRMED / CORRECTED / NOT SUPPORTED / OUT OF SCOPE. "Note" adds context without changing the statement.

| Statement | Verdict | Note |
|---|---|---|
| P2-S001 | CONFIRMED | entry_engine.py 119 lines; imports :27-30 are stdlib only (__future__, abc, dataclasses). |
| P2-S002 | CONFIRMED | :37-65. |
| P2-S003 | CONFIRMED | :67-71; the absent checks are as stated. |
| P2-S004 | CONFIRMED | :39-56; intent source. |
| P2-S005 | CONFIRMED | :78-98 (keyword-only via "*" at :88), body "..." :119. |
| P2-S006 | CONFIRMED | full_entry_engine.py:84-85; order_protocol_co.py:103; order_protocol_limit.py:183. |
| P2-S007 | CONFIRMED | entry_engine.py:16-18, :116-117. |
| P2-S008 | CONFIRMED | Only constructions: order_protocol_co.py:156, order_protocol_limit.py:239, both success=True. |
| P2-S009 | CONFIRMED | OPC4 at order_protocol_co.py:30-35; execute places no TGT (:106-109, :155-165). Mixed FACT/HISTORICAL label acceptable. |
| P2-S010 | CONFIRMED | No rejection_reason argument at either construction. |
| P2-S011 | CONFIRMED | full_entry_engine.py:56-70. |
| P2-S012 | CONFIRMED | git grep (exclusions applied): the only non-test construction is main.py:3040-3045 (plus the docstring example at full_entry_engine.py:46). |
| P2-S013 | CONFIRMED | :93, :95-103. |
| P2-S014 | CONFIRMED | :105-119; no try/except. |
| P2-S015 | CONFIRMED | CNC gate only at :151 (place_deferred_exits). |
| P2-S016 | CORRECTED | The engine call starts at order_placer.py:1345 (`result = self._engine.execute(`), not :1350 (:1350 is the sl_price argument line). FACT. All other citations confirmed (:572, :617, :961, :1354; main.py:3061-3087 passes no default_order_protocol). |
| P2-S017 | CONFIRMED | 16 files in config/strategies/; 13 CO_PLUS_TGT, 3 LIMIT_TRIPLE; lines 11/12 and pb01:31 verified; schema.py:60, :161-167. |
| P2-S018 | CONFIRMED | Note: the same grep also returns ops_dashboard/backend/services/system_logs.py:83 (a logger-name list) and scripts/t2_cnc_gtt_realtest.py:237 (an SQL column list in a script); neither reads a strategy attribute, so the conclusion and the INTERPRETATION label stand. |
| P2-S019 | CONFIRMED | schema.py:57-60 (no default), :26, :161-167. INTERPRETATION on omission correctly labelled. |
| P2-S020 | CONFIRMED | order_placer.py:31-33, :960-961. |
| P2-S021 | CONFIRMED | HISTORICAL label right. Minor line precision: the P8_P13 entry is docs/locked_decisions.yaml:304-315 (:302-303 belong to the preceding entry); the co_protocol entry is config/expected_managers.yaml:198-204. The same ":949" / "805/805" wording also appears in order_protocol_co.py:86 and :112 (comments). MASTER_PENDING:462-468 and order_reconciler.py:2287-2289 verified. Open point 8: see section D. |
| P2-S022 | CONFIRMED | place_deferred_exits :121-211; place_deferred_tgt_only :213-236 (end of file). |
| P2-S023 | CONFIRMED | :61-62; used only at :197 (place_exits). |
| P2-S024 | CONFIRMED | :69, :78-87; main.py:3014-3017. |
| P2-S025 | CONFIRMED | :103; tgt_price unreferenced in :104-165. INTERPRETATION correctly labelled. |
| P2-S026 | CONFIRMED | :113, :115, :116-119, :122-133, :138-142, :144-153, :156-165; effect_telemetry.py:84-87; ids.py:104-124. |
| P2-S027 | CONFIRMED | :123-133; zerodha_adapter.py:505, :510-511. |
| P2-S028 | CONFIRMED | :134-135; adapter docstring ValueError :540. |
| P2-S029 | CONFIRMED | :137-142; exceptions.py:158, :166. |
| P2-S030 | CONFIRMED | :144-153, :156-165. |
| P2-S031 | CONFIRMED | :5-23, :26-36, :73-75, :106-109. |
| P2-S032 | CONFIRMED | :18-20, :127-131; broker behaviour UNKNOWN correctly labelled. |
| P2-S033 | CONFIRMED | INTERPRETATION; expected_managers.yaml:198-204 ("expected-dormant"); runtime UNKNOWN stated. |
| P2-S034 | CONFIRMED | Pointer only. |
| P2-S035 | CONFIRMED | ExitLegsResult :73-109 (decorator :73), TgtOnlyResult :112-128; _exit_side :135-137 used at :302, :550 only. |
| P2-S036 | CONFIRMED | :153-167; price_math.py:159; main.py:3018-3022. |
| P2-S037 | CONFIRMED | :171-195; sl/tgt unreferenced in :196-248. |
| P2-S038 | CONFIRMED | :198, :200, :201-204, :210, :211-219, :224-228, :230-237, :239-248. |
| P2-S039 | CONFIRMED | :210-219; adapter defaults :503-505; docstring :521, :540. |
| P2-S040 | CONFIRMED | :207-209; intent source. |
| P2-S041 | CONFIRMED | :220-221, :223-228. |
| P2-S042 | CONFIRMED | log price :235 = entry_price; :239-248. |
| P2-S043 | CONFIRMED | git grep: def :252, calls :319, :557; price_math.py:322 comment; tests/unit/test_tgt_retry.py:87 comment; body :255-268. |
| P2-S044 | CONFIRMED | Absent checks verified; adapter docstring :510 and :530 (_validate_place_order). |
| P2-S045 | CONFIRMED | Pointer only. |
| P2-S046 | CONFIRMED | :871-889, :996-1015, :1027-1037, :1050-1058, :1064-1071. |
| P2-S047 | CONFIRMED | :1316-1319, :626-628; main.py:3073. |
| P2-S048 | CONFIRMED | :1335-1344. Note: the A-3 comment cites stale lines "OP-LM1 (~:944)" (:1321) and "set ~:959" (:1331); the code is now at :1050 and :1065. |
| P2-S049 | CONFIRMED | :1345-1357; tag not passed; full_entry_engine.py:83; truncation core/ids.py:124. |
| P2-S050 | CONFIRMED | :1358-1402; exceptions carry context via TradingSystemError.__init__ (core/exceptions.py:47-49). |
| P2-S051 | CONFIRMED | :1403-1432; exceptions.py:158, :261. |
| P2-S052 | CONFIRMED | :1433-1465 (log_exception + CRITICAL on status-update failure :1450-1455). |
| P2-S053 | CONFIRMED | :1466-1475; the BrokerError subclasses listed exist at exceptions.py:180, :203, :228, :243, :301. |
| P2-S054 | CONFIRMED | Open point 2 (section D). See also P2-M04 for two further unguarded calls with the same consequence. |
| P2-S055 | CONFIRMED | :1307-1309, :1467-1471; docstring :102-113. A third comment with the same stale claim is not cited: P2-M03. |
| P2-S056 | CONFIRMED | :1477-1501; shared budget :1319, :1377, :1431. |
| P2-S057 | CONFIRMED | :1503-1521; symbol not passed. INTERPRETATION on reachability correctly labelled. |
| P2-S058 | CONFIRMED | :1524-1561. |
| P2-S059 | CONFIRMED | :1539-1545; FAILED default :4398, written at :4448. |
| P2-S060 | CONFIRMED | :1574-1621; order_monitor.py:252-264. |
| P2-S061 | CONFIRMED | :1596 vs :1625, :1738. |
| P2-S062 | CONFIRMED | :1588. INTERPRETATION labelled. |
| P2-S063 | CONFIRMED | :1623-1650, :1652-1675; comments :1564-1566, :1652. |
| P2-S064 | CONFIRMED | :1676-1731; comment :1683-1688; order_placer.py:569; main.py:3067. |
| P2-S065 | CONFIRMED | :1733-1763; smart_on :1746-1750. |
| P2-S066 | CONFIRMED | Ordering verified. |
| P2-S067 | CONFIRMED | awk over :871-1764 finds no `return`; every failure route raises. Route table after S067 verified row by row; note for the "Success" row: the status is PENDING, or PENDING_FILL if the :1065 update failed. |
| P2-S068 | CONFIRMED | :4391-4421; signal_id unused in :4422-4466. |
| P2-S069 | CONFIRMED | :4422-4466; core/logger.py:316-338. See P2-M01 (alert before cancel against the docstring) and P2-M05 (blocklist criterion). |
| P2-S070 | CONFIRMED | Note: in place() as a whole, :1030 (link failure) and :1254 (price drift), both P1 scope, also omit symbol, so five routes in all give "unknown". |
| P2-S071 | CONFIRMED | order_manager.py:709-716; schema.sql:291-300. Note: of the persist / registration / soft routes, only the registration route leaves a committed orders row (soft raises at :1521 before :1525; persist rolls back or never inserts); "(if written)" covers this. See P2-S093. |
| P2-S072 | CONFIRMED | fund_manager.py:637-643 (docstring also lists CapitalInvariantViolation as raised, :645-646; caught at :4453-4454). |
| P2-S073 | CONFIRMED | INTERPRETATION labelled; runtime UNKNOWN stated. |
| P2-S074 | CONFIRMED | grep "_handle_placement_failure(": :1030, :1055, :1092, :1186, :1254, :1300, :1340, :1391, :1399, :1416, :1472, :1498, :1505 (comment), :1517, :1539, :1727; no caller outside order_placer.py in non-test code. Arguments at :1092, :1186, :1254, :1300 verified. |
| P2-S075 | CONFIRMED | :4568-4574; sole caller :4501; inline duplicate :4590-4595; self._adapter :662. |
| P2-S076 | CONFIRMED | :4576-4635; zerodha_adapter.py:1021-1030. |
| P2-S077 | CONFIRMED | :4609 vs :4531; adapter docstring :1031-1033. INTERPRETATION labelled. |
| P2-S078 | CONFIRMED | Only call :2434, inside _handle_exit_fill (def :2275). Open point 9. |
| P2-S079 | CONFIRMED | Open point 7. Enclosing methods: :2608 _persist_sl_only_protected (:2554); :2753, :2776 retry_tgt_for_trade (:2660); :3038 _place_limit_triple_exits (:2825); :3267 _place_co_tgt_exit (:3128); :3698 _retry_limit_triple_exits (:3491); :3856 _cancel_trade_resting_exits (:3831, called from _emergency_market_exit :3879). All exit-side. |
| P2-S080 | CONFIRMED | order_manager.py:66-83. |
| P2-S081 | CONFIRMED | :124-144, :148-171; main.py:3046-3050. |
| P2-S082 | CORRECTED | The sizing-audit columns from sizing_breakdown are TEN, not nine: tier_multiplier_mode, tier_weight_applied, perf_weight_applied, flat_value_rs_used, qty_by_risk, qty_by_capital, qty_by_concentration, qty_by_flat, binding_constraint, actual_position_value_rs (order_manager.py:224-227; values :256-259). FACT. Everything else confirmed (:208-270; ids.py:55-57; no try). |
| P2-S083 | CONFIRMED | state_store.py:506-536; :211, :309, :361, :712, :720. |
| P2-S084 | CONFIRMED | :289-337; git grep callers order_placer.py:3965, order_reconciler.py:3095, :3339, :4584. |
| P2-S085 | CONFIRMED | :339-391. |
| P2-S086 | CONFIRMED | order_placer.py:4637-4706. |
| P2-S087 | CONFIRMED | :4667-4675; OrderInsertSpec :81-83; :387-388; schema.sql:331-332 (and :325 "Order parameters as sent to broker"). |
| P2-S088 | CONFIRMED | :4669, :4671; order_protocol_limit.py:210-216; schema.sql:320-322. |
| P2-S089 | CONFIRMED | :4661; zerodha_adapter.py:149, :571-584. INTERPRETATION and UNKNOWN labelled. |
| P2-S090 | CONFIRMED | order_manager.py:360. |
| P2-S091 | CONFIRMED | Sequence verified; trades table has no broker-ID column (state_store.py:1238 derives entry_broker_order_id from orders by join). |
| P2-S092 | CONFIRMED | Open point 5. Additions: (f) on a 429 or 16388 retry, if the earlier attempt had in fact created a broker order (premise UNKNOWN, P2-S102 / P2-S118), that order gets no row and no cancel, because only the final result is persisted (:1345 loop; :1525). (c) nuance: when product_resolver is None the RuntimeError (:4659-4660) precedes any INSERT (no row, nothing to roll back). |
| P2-S093 | CORRECTED | Part (b) is wrong for the soft route: it raises at :1521 before _persist_entry_orders (:1525), so no orders row exists; on the persist route the INSERT is rolled back or never made. Only the registration-failure route (:1676-1731) leaves the inserted 'PENDING' entry row beside a FAILED trade. FACT. Parts (a) and (c) confirmed. |
| P2-S094 | CONFIRMED | schema.sql:316; persist route :1524-1561. |
| P2-S095 | CONFIRMED | grep over the six files: co :123, :200; limit :211, :382, :466, :580; order_placer.py:3929 only. _emergency_market_exit def :3860, tag :3936. Open point 9. |
| P2-S096 | CONFIRMED | zerodha_adapter.py:494-545, :141-153. Note: the docstring's Raises list omits BrokerRateLimit429Error and BrokerRateLimitError, both of which place() handles (:1403, :1466); A04's docstring. |
| P2-S097 | CONFIRMED | :928-931. |
| P2-S098 | CONFIRMED | co :138, :158, :161; limit :224, :241, :244. |
| P2-S099 | CONFIRMED | Open point 4. ZA6 :20-21; :316. Minor: :316 is adapter implementation (beyond signature/docstring); acceptable as a one-line pointer, or cite it through A04 OA-04. OPEN QUESTION stated. |
| P2-S100 | CONFIRMED | exceptions.py:215-221 (text at :218). |
| P2-S101 | CONFIRMED | :1361-1377, :1403-1432, :1397-1402, :1433-1475. Open point 3. |
| P2-S102 | CONFIRMED | order_placer.py:108-113; exceptions.py:262-268; adapter docstring :507-545 has no idempotency statement. |
| P2-S103 | CONFIRMED | ids.py:55-57, :104-124 (":111-112" docstring). |
| P2-S104 | CONFIRMED | No signal-level duplicate check in :871-1306 (only create_trade :996, link :1028, status :1065 touch the DB). |
| P2-S105 | CONFIRMED | Reconciler reader order_reconciler.py:4179, :4261. |
| P2-S106 | CONFIRMED | :1335 inside the loop. |
| P2-S107 | CONFIRMED | broker_limits.yaml:38; config_loader.py:2205, :2226-2233, :2254-2256. |
| P2-S108 | CORRECTED | The required field `enabled: bool` is at core/config_loader.py:1687; :1686 is `model_config = ConfigDict(extra="forbid")`. FACT. Rest confirmed (system_config.yaml:642; order_placer.py:1746-1750; main.py:3072). |
| P2-S109 | CONFIRMED | system_config.yaml:204; config_loader.py:346, :357-362; main.py:3021. |
| P2-S110 | CONFIRMED | |
| P2-S111 | CONFIRMED | |
| P2-S112 | CONFIRMED | order_manager.py:236, :377; order_placer.py:1065, :1449, :4398, :1393. |
| P2-S113 | CONFIRMED | All 37 IDs exist in direction Revision 1 section 5 under the stated topic; titles match the owners' AUDIT headings. Two mappings missed: section C. |
| P2-S114 | CONFIRMED | Labelled as a writer's scoping note; IDs exist. |
| P2-S115 | CONFIRMED | Direction section 5 leads, lines 299-300. |
| P2-S116 | CONFIRMED | UNKNOWN appropriate. |
| P2-S117 | CONFIRMED | UNKNOWN appropriate. |
| P2-S118 | CONFIRMED | UNKNOWN appropriate. |
| P2-S119 | CONFIRMED | UNKNOWN appropriate. |
| P2-S120 | CONFIRMED | UNKNOWN appropriate. |
| P2-S121 | CONFIRMED | UNKNOWN appropriate. |
| P2-S122 | CONFIRMED | UNKNOWN appropriate. |
| P2-S123 | CONFIRMED | AUDIT POINT, no classification. |
| P2-S124 | CONFIRMED | AUDIT POINT; add P2-M04's two calls. |
| P2-S125 | CONFIRMED | AUDIT POINT; add P2-M02 and P2-M03. |
| P2-S126 | CONFIRMED | AUDIT POINT. |
| P2-S127 | CONFIRMED | AUDIT POINT. |
| P2-S128 | CONFIRMED | AUDIT POINT; see P2-M06 (row status 'PENDING' vs adapter "SUBMITTED"). |
| P2-S129 | CONFIRMED | AUDIT POINT. |
| P2-S130 | CONFIRMED | AUDIT POINT; add P2-M01. |
| P2-S131 | CONFIRMED | AUDIT POINT. |
| P2-S132 | CONFIRMED | AUDIT POINT. |
| P2-S133 | CONFIRMED | AUDIT POINT. |
| P2-S134 | CONFIRMED | AUDIT POINT. |
| P2-S135 | CONFIRMED | AUDIT POINT. |
| P2-S136 | CONFIRMED | AUDIT POINT. |
| P2-S137 | CONFIRMED | AUDIT POINT. |
| P2-S138 | CONFIRMED | Minor: OrderMonitor.untrack is at broker/order_monitor.py:484 (only track's :252 is cited). |
| P2-S139 | CONFIRMED | |
| P2-S140 | CONFIRMED | |
| P2-S141 | CONFIRMED | order_reconciler.py:4179 (get_timeout_recovery_trades), :4261; order_placer.py:4488-4489. |
| P2-S142 | CONFIRMED | :1335, :1545, :1552-1560. |
| P2-S143 | CONFIRMED | |
| P2-S144 | CONFIRMED | signal_processor.py:1446, :2251, :2553 verified as self._placer.place( calls. |

## B. MISSED items
STATUS: DONE

In P2 scope (writer brief items 5, 6, 7, 8) and not recorded in the draft. Static facts at the baseline; runtime UNKNOWN /
NOT ESTABLISHED throughout. No classification.

P2-M01 FACT (intent text vs code). _handle_placement_failure's docstring says "Cancellation is first because once we've
decided to roll back, leaving live orders at the broker is the worst outcome" (order_placer.py:4406-4408), but the body runs
log_exception (:4422) and the notifier.send "ORDER REJECTED" alert (:4425-4437, a notifier call whose exceptions are
swallowed) before the broker cancel (:4440-4445). The draft records the step order (P2-S069) and quotes the docstring
(P2-S068) but does not record the divergence; for the AUDIT list (P2-S130). Whether the notifier call can delay the cancel
is UNKNOWN / NOT ESTABLISHED (notifier implementation outside A10).

P2-M02 FACT (intent text vs code). Three OrderPlacer module-docstring rules differ from the code and are not recorded:
(a) OP-BL19a (order_placer.py:89-93): the retry loop is "scoped ONLY to BrokerRateLimit429Error", while the code also
retries once on OrderRejectedError with kite_status_code 16388 (FIX-072; :1314-1315, :1361-1377); (b) OP-BL19c (:98-101):
on 429 exhaustion "FAILED + release + optional hard_kill -- identical to any other BrokerError", while no hard_kill is
called on the 429-exhausted route or on any loop handler (:1404-1419, :1466-1475; hard_kill only at :1545 on persist
failure); (c) OP-LM2 (:42-44): "Every BrokerError and soft-failure path calls fund_manager.release(reservation_id, reason)
before returning/raising", while the BrokerTimeoutError route keeps the reservation by design (FIX-068 comment
:1434-1437; no release in :1433-1465). For the AUDIT list (P2-S125, P2-S135).

P2-M03 FACT (HISTORICAL comment). A third in-code comment repeats the superseded cancel claim: the A-3 comment says "BL-19
already cancelled the prior attempt's legs, so re-check-then-reject is safe" (order_placer.py:1327-1329). P2-S055 cites
only :1307-1309 and :1467-1471. Neither protocol execute cancels (P2-S055).

P2-M04 FACT. Two calls in the submission loop can raise outside any failure handling, with the same consequence class as
P2-S054 (trade keeps PENDING, reservation not released by place(), no cancel): (a) self._kill_switch.is_active("entry")
at order_placer.py:1335 runs before the try (:1344) on every iteration; (b) self._adapter.invalidate_margin_cache(symbol,
intent) at :1374-1375 runs inside the OrderRejectedError handler with no try; an exception raised there propagates out
of place() instead of continuing the retry. Whether either call can raise is outside A10 (A13 kill switch; A04 adapter,
zerodha_adapter.py:1668 by signature only): UNKNOWN / NOT ESTABLISHED. For the AUDIT list (P2-S124).

P2-M05 FACT. The MIS-blocklist condition in _handle_placement_failure step (6) is not described: is_mis_block_rejection
(core/mis_blocklist.py:38-55) returns True when the lower-cased text of str(exc) plus the exception context's
rejection_reason / reason / message contains "mis orders are currently blocked" (:35). Step (6) is evaluated on every
route that passes symbol, whatever final_status, and is skipped where symbol is "" (P2-S070). main.py:3055-3059 constructs
the shared MisLearnedBlocklist and :3085 passes it (A01 call site). The blocklist's later reader is the screener (A07;
pointer).

P2-M06 FACT. The entry orders row is inserted with status literal 'PENDING' (order_manager.py:377), while the adapter's
own contract says a successful live place_order leaves its internal order "SUBMITTED" (ZA7, zerodha_adapter.py:22-23;
PlacedOrder.status "SUBMITTED" | "PENDING" (paper), :150). A10 does not read PlacedOrder.status (P2-S098), so the row's
first status does not reflect the acknowledged state; later updates come from the A04-fed OrderStatusChanged handler
(P2-S081). Relevant to open point 6 and A03 P-06 (stored vocabulary; owner field names A10 for the placer). For the AUDIT
list (P2-S128).

P2-M07 FACT. Alert coverage by route is not stated: the BrokerTimeoutError route (:1433-1465) and the uncaught
non-BrokerError route (P2-S054, P2-M04) send no Telegram alert (no _handle_placement_failure, no notifier call; CRITICAL
log only on the timeout route, nothing from place() on the uncaught route), while every route through
_handle_placement_failure sends "ORDER REJECTED" unless suppress_alert (P2-S069, P2-S070). What the caller (A06) alerts:
outside P2.

## C. Inherited-item check
STATUS: DONE

Checked against direction Revision 1 section 5 (/home/claude/a10_fieldwork/A10_INVESTIGATION_DIRECTION_REV1_2026-12-09.txt
lines 121-302) and the owners' AUDIT headings in algocore_system main ac94171 (A01_AUDIT_2026-11-05, A02_AUDIT_2026-11-08,
A03_AUDIT_2026-11-10, A04_AUDIT_2026-11-13, A06_AUDIT_2026-11-18, A07_AUDIT_2026-11-24, A08_AUDIT_2026-11-29,
A09_AUDIT_2026-12-06). Nothing was reclassified.

C1. IDs and topics. All 37 rows of the P2-S113 table exist in section 5 under the stated owning topic: A02 T-14, L-44,
K-28; A07 XS-19; A04 CL-17, OA-01, OA-04, OA-07, OA-08, OA-16, OA-17, OA-22, OA-37, RD-28, CS-03, CS-05, CS-07, CS-08,
CS-11, RL-01, RL-02, MO-14, PR-08, PR-09; A03 H-02, H-10, P-09, R-01; A06 EV-05, EV-12, ET-07; A08 VO-04, RT-19, RT-32;
A09 PD-13, PD-14, RE-03, LR-07. The IDs named in P2-S100, P2-S104, P2-S105 and P2-S114 (A04 RL-01, CS-08, CS-10, RL-04,
PR-10, PR-11, CG-*, MO-02/03/04/11/12/13/26; A06 PQ-04, EV-05; A07 RP-01; A09 PD-10, FL-*, LR-05) also exist there.

C2. Subjects. Each "Subject as titled" cell matches the owner's AUDIT heading in substance (for example A04 OA-04 heading
A04_AUDIT L2115; CS-05 L3083; CS-08 L3115; CS-11 L3147; PR-08 L4445; A03 H-10 L854; P-09 L1687; R-01 L2406; A02 T-14
L1156; K-28 L2198; A06 EV-05 L4443; ET-07 L5166; A08 VO-04 L1769; RT-19 L2484; A09 PD-13 L1073; RE-03 L1848; LR-07 L2924).
Minor: the A04 OA-04 heading names both 16388 and 16418; only 16388 is in P2 scope (16418 is tested in exit-side code,
order_placer.py:3334-3347, A11).

C3. A10-side facts cited in the table: verified against the code (CL-17: ZerodhaAdapter imports/annotations at
order_protocol_co.py:49, :80 and order_protocol_limit.py:56, :155; OA-01: a plain BrokerError takes the FAILED + release
route, :1466-1475; H-02: an orders row only for a non-empty broker ID, :4666; EV-05: release before re-raise, :4452;
RE-03: the ENTRY row only after the broker answers, P2-S091; RL-02: BrokerRateLimitError single attempt, :1466). All
correct.

C4. Mappings missed (A10 side in P2 scope; P5 owns the complete map):
- A01 C36a ("SmartTgtManager(enabled=True) overrides the configured master switch"; A01_AUDIT L1068-1076): its A10 side
  cites order_placer.py L1744-1750 ("reads enabled only to word an order alert"), owner field "A10 (the placer never checks
  the switch)". P2 statements: P2-S065, P2-S108 (the writer mapped only A02 K-28 there).
- A06 ET-01 (entry counted at the admit before place(); A06_AUDIT L5082-5092): owner field "A10 (what place() does, and
  whether it can decline an entry without raising: 18.2 item 14, ET-07)". P2 statements: P2-S054, P2-S067 (the writer
  mapped only ET-07).
Possible further mappings for P5 to decide (A10 side thin or shared with P3): A03 P-06 (order terminal/open sets; owner
field names A10 for the placer's stored vocabulary; A03_AUDIT L1646-1656) -> P2-S085, P2-S112, P2-M06; A03 R-04 (the
EventBus order-status writer; owner field "A10 (the writer)"; A03_AUDIT L2448-2458) -> P2-S081 (P3 for the fill
consequences); A04 RL-16 (acquire's 30 s bound, the blocking wait that the 429 retry pacing relies on) -> P2-S051; A04
RD-01 (a quote 429 freezes the order bucket) -> entry pacing only, pointer.

## D. Writer's open points
STATUS: DONE

1. Line numbers (spot-check throughout). The four corrected in the writer's final pass are right: core/schema.sql:316
   (order_id TEXT PRIMARY KEY) and :320-322 (leg CHECK incl. 'CO', O2 comment); orders/order_manager.py:712 (the
   transaction of update_trade_status, method :709-716); core/exceptions.py:262-268 (BrokerRateLimit429Error docstring).
   Further corrections found: P2-S016 (call at :1345, not :1350); P2-S108 (config_loader.py:1687, not :1686); P2-S082
   (ten sizing columns, not nine). Minor precision only: P2-S021 (locked_decisions.yaml:304-315; expected_managers.yaml
   :198-204), P2-S138 (untrack at order_monitor.py:484). Every other cited line checked was right.
2. S054: CONFIRMED. place()'s loop catches exactly OrderRejectedError (:1358), BrokerRateLimit429Error (:1403),
   BrokerTimeoutError (:1433) and BrokerError (:1466); there is no enclosing try around the loop (:1319 at method-body
   level). ValueError (engine :99-103; adapter docstring :540) and RateLimitAbortedError (TradingSystemError,
   exceptions.py:284) are not BrokerError subclasses, so they leave place() with no _handle_placement_failure: the trade
   keeps its prior status (PENDING if :1065 succeeded), the reservation is not released by place(), no cancel is issued.
   Two more calls with the same consequence: P2-M04.
3. Retries: CONFIRMED. 429: up to max_placer_retries (committed 3) further executions (:1319, :1404, :1420-1432); 16388:
   one retry (:1361-1377); one shared range() budget (:1319), so a first 16388 on the final iteration ends the loop with
   result None (H-10 guard :1492-1501); every re-execution passes the same arguments and no tag, so each protocol uses the
   same broker tag trade_id[:16] (:1345-1356; full_entry_engine.py:83; co :115; limit :200). The comments at
   :1307-1309 ("the protocol has already cancelled any legs it placed") and :1467-1471 ("LimitTriple cancels ENTRY on SL
   fail") describe cancels that neither protocol execute performs (co :91-165; limit :171-248: one place_order, no
   cancel_order). A third such comment at :1327-1329 (P2-M03), and docstring OP-BL19a/OP-BL19c divergences (P2-M02).
4. 16388 reachability: CONFIRMED as handled. P2-S099 states it as an OPEN QUESTION (A10 side of A04 OA-04) and P2-S117 as
   UNKNOWN / NOT ESTABLISHED. The adapter is cited by docstring (ZA6 :20-21) and one implementation line (:316, the
   kite_status_code assignment); the latter goes slightly beyond signature/docstring but adds no study of internals and
   is the line OA-04 itself concerns. No adapter internals were studied further.
5. S092-S093: write order CONFIRMED line by line: trades INSERT 'PENDING_FILL' (:996 -> order_manager.py:236), signals
   UPDATE (:1028 -> :718-724), trades 'PENDING' (:1065), broker submission (:1345 -> co :123 / limit :211), orders INSERT
   (:1525 -> :4706 -> :361-391), _fill_map + track (:1588-1621). S092 paths (a)-(e) CONFIRMED; add (f) the retry case.
   S093 CORRECTED in part (b): the soft route writes no orders row (raise :1521 precedes :1525); only the registration
   route leaves a 'PENDING' entry row beside a FAILED trade.
6. Entry orders row: CONFIRMED. price and trigger_price not passed, so stored NULL (:4667-4675; OrderInsertSpec defaults
   :81-83; NULL rule :387-388); order_type from result.order_protocol only, "LIMIT" for LIMIT_TRIPLE including the MARKET
   retest (:4671 vs order_protocol_limit.py:210-216); leg literal "ENTRY", never "CO" (:4669; schema.sql:320-322);
   product from self._product_resolver.resolve(intent) (:4661), not PlacedOrder.product; variety "co"/"regular" from
   result.order_protocol (:4662); placed_at = now_ist() at the insert (order_manager.py:360). Add: status literal 'PENDING'
   while the adapter reports "SUBMITTED" (P2-M06).
7. S079: CONFIRMED. order_placer.py:3267 `self._cancel_broker_orders(broker_ids_to_cancel)` inside _place_co_tgt_exit
   (def :3128); signature :4576-4580 `_cancel_broker_orders(self, broker_order_ids: List[str], reason: str)` with no
   default for reason. Pointer to A11 only; not investigated further.
8. S021: CONFIRMED. docs/MASTER_PENDING_28-Jul-2026.txt:464 and config/expected_managers.yaml:204 cite ":949" (also
   order_protocol_co.py:112); the assignment `order_protocol = self._default_protocol` is at order_placer.py:961. Line
   drift; HISTORICAL label right.
9. CONFIRMED. order_placer.py:3929 is inside _emergency_market_exit (def :3860; tag EXIT_<trade_id> :3936), called only
   from _place_limit_triple_exits (:2940; def :2825) and _retry_limit_triple_exits (:3622, :3643; def :3491): exit-only,
   A11. _cancel_oco_siblings (:4468-4566) is called only at :2434 inside _handle_exit_fill (def :2275): exit-only, A11;
   the entry route (place(), _handle_placement_failure) does not reach it.

## E. Summary counts
STATUS: DONE

- Statements checked: 144 (P2-S001 to P2-S144), plus the route table after P2-S067.
- CONFIRMED: 140 (several with notes). CORRECTED: 4 (P2-S016, P2-S082, P2-S093, P2-S108). NOT SUPPORTED: 0. OUT OF SCOPE: 0
  (no statement breaches Q1 (b), B1, B2 or the A04/A09/A03/A13 boundary; A11/A12/A13 material is pointer-only).
- Labels: no runtime claim found without an UNKNOWN label; INTERPRETATION and HISTORICAL labels appropriate.
- MISSED items: 7 (P2-M01 to P2-M07).
- Inherited items: 37 mapped IDs valid; 2 mappings missed (A01 C36a, A06 ET-01); 4 possible further mappings left to P5.
- Writer's open points: 9 checked; all CONFIRMED, open point 5 with one correction (P2-S093 (b)) and one addition (P2-S092 (f)).
- Check completed: see the last PROGRESS_LOG_CHECK.md line and the final SAVED AND VERIFIED line.
