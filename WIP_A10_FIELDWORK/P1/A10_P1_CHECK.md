# A10 P1 CHECK — checker verdicts on the P1 STUDY draft

Draft checked: /home/claude/a10_fieldwork/P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md
Draft SHA-256 at start: 696fd17292cd6ddeeda1f02a84642bb9aea88ca66f2dea918255b501b0c52878
Check started: 09-Dec-2026 12:58 IST
Check status: COMPLETE
Baselines: legacy trading-system-prod-snapshot @ 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static reading only);
algocore_system main @ ac941714a5b32bc8b991731e3c9097c69e6ce814.

## Section A — verdict table
Verdicts: CONFIRMED / CORRECTED / NOT SUPPORTED / OUT OF SCOPE. OP = orders/order_placer.py; SP = signals/signal_processor.py;
OM = orders/order_manager.py. Every cited line was opened at baseline 970aabf. "Minor" = line or wording only, fact unchanged.

| Statement | Verdict | Note |
|---|---|---|
| P1-S001 | CONFIRMED | place() spans OP:871-1765 (next def OP:1767); no `return` statement at all in that span (awk over OP:871-1763); raise lines before L1345 as listed. INTERPRETATION label correct. |
| P1-S002 | CONFIRMED | SP:1446, 2251, 2553: bare calls, no assignment. |
| P1-S003 | CONFIRMED | core/exceptions.py L158, 166, 215, 243, 261, 284 as stated; SP:56 import confirmed. (Not listed, not needed: SLUnplaceableError L180, BrokerAuthError L203, ProductNotSupportedError L228, InvalidTransitionError L301 are also BrokerError subclasses.) |
| P1-S004 | CONFIRMED | OP:871-889 (the `-> None` is OP:889, not 890: minor). |
| P1-S005 | CONFIRMED | SP:1182 (_process_one), SP:1654 (admit_prepared); dispatcher SP:390/397 -> _process_one_safe SP:405; main.py:3644 enforce_admit_fn; docstring SP:1282-1288. |
| P1-S006 | CONFIRMED | main.py:3632-3633 (getattr default "off"); committed `portfolio_allocator.allocator_mode: "shadow"` system_config.yaml:565; SP:1149-1172; main.py:3646-3648. Production value correctly UNKNOWN. |
| P1-S007 | CONFIRMED | SP:878-887 (tuple/dict), 1028-1030, 1034-1035, 1081-1106 (re-anchor needs `live_ltp and live_ltp > 0`, SP:1092), 1112-1121, 1328-1340, 1368, 1446-1460. Not passed: release_ltp, entry_order_type: correct. |
| P1-S008 | CONFIRMED | SP:1651-1660. Note (A06 evidence only): admit_prepared builds a fresh _AdmitCtx without `reanchored`, so its P1_ACCEPT record carries reanchored None (SP:1440, 1651) although the payload entry may be M-S1 re-anchored (payload built after SP:1081-1106, SP:1154-1158). |
| P1-S009 | CONFIRMED | SP:1302-1445 in that order. Detail: the shutdown release reason is "shutdown_before_placement" (SP:1403); each pre-call reject sets ac.reservation_id = None after releasing (SP:1395, 1404, 1414), so the outer _PipelineReject handler does not release again. Not stated: _derive_target at SP:1368 can itself raise _PipelineReject (SP:1915, 1938, 1946) after the reservation; the outer handler then releases it (see B, P1-M05). |
| P1-S010 | CONFIRMED | SP:1461-1463, 1543-1561. |
| P1-S011 | CONFIRMED | SP:1464-1484; consistent with the placer side OP:1433-1465 (UNKNOWN_IN_FLIGHT, timeout queue, no release; P2's body). |
| P1-S012 | CONFIRMED | SP:1486-1532. Missing consequence (see B, P1-M01 and D1): the placer has already released and marked the trade FAILED before this branch runs (OP:1466-1475 catches BrokerRateLimitError as a plain BrokerError), so the re-queue release at SP:1522-1524 is a second release call. |
| P1-S013 | CONFIRMED | SP:1533-1538. |
| P1-S014 | CONFIRMED | SP:1188-1191, 1193-1231, 1233-1246. The INTERPRETATION is supported; placer side verified in D1. |
| P1-S015 | CONFIRMED | SP:1661-1704. Also absent there: the entries_rejected metric bump (SP:1199-1200 has it, SP:1661-1680 does not). |
| P1-S016 | CONFIRMED | main.py:865-881 (release_ltp read from entry.extras at main.py:881). |
| P1-S017 | CONFIRMED | SP:2236-2240 comment; not verified (A07). Label FACT for "the comment states" is correct. |
| P1-S018 | CONFIRMED | SP:2034-2250 as listed. Also: no signal-age/expiry check on this route (see B, P1-M06). |
| P1-S019 | CONFIRMED | SP:2251-2266. |
| P1-S020 | CONFIRMED | SP:2267-2369. |
| P1-S021 | CONFIRMED | Key path is `sr_detector.wait_for_retest_enabled` (section sr_detector starts yaml:508; key yaml:529). Stronger than stated: main.py:3423 reads it and main.py:3769 builds RetestMonitor (and so the on_confirm wiring main.py:3784-3788) only when it is true, so at the committed value no RetestMonitor exists. SP:1042-1056; retest_monitor.py:51 (on_confirm param), 189 (call). Production UNKNOWN: correct. |
| P1-S022 | CONFIRMED | SP:2393-2552, SP:188, SP:2642-2657. tgt_price is derived (SP:2467) before the in-flight increment and reservation, so a _derive_target reject on this route releases nothing. |
| P1-S023 | CONFIRMED | SP:2553-2562. |
| P1-S024 | CONFIRMED | SP:2563-2640; no `except Exception` clause in the inner try (SP:2565-2581). |
| P1-S025 | CONFIRMED | (a)-(g) verified; (f) also admit_prepared's finally SP:1699-1703. |
| P1-S026 | CONFIRMED | OP:11-35, OP:883. HISTORICAL label correct. |
| P1-S027 | CONFIRMED | OP:38-213, OP:235. Note: besides the slippage and sector alerts, every _handle_placement_failure call without suppress_alert sends an "ORDER REJECTED" notifier alert (OP:4425-4437; P2 body), i.e. six of the seven pre-submit decline paths in P1 scope. |
| P1-S028 | CONFIRMED | OP:222-248, OP:430. (Also imported: _effect_handle OP:229, log_exception OP:233.) |
| P1-S029 | CONFIRMED | OP:251-276; only non-test caller OP:990 (git grep). |
| P1-S030 | CONFIRMED | OP:279-322; main.py:3220-3228; core/config_auditor.py:567-572. Note: config load rejects a non-numeric or out-of-range override fraction (core/config_loader.py:1736-1745), so the TypeError case is reachable only by a non-config caller; the statement about the function itself stands. |
| P1-S031 | CONFIRMED | OP:345-361; orders/price_math.py:60-76. Note: an unknown mode cannot pass config load (config_loader.py:1777-1784); the OP:359-360 branch is code-reachable only with a non-validated cfg. |
| P1-S032 | CONFIRMED | OP:345-361. |
| P1-S033 | CONFIRMED | OP:380-390; only caller OP:1117 (git grep). |
| P1-S034 | CONFIRMED | Constant names are _LEG_ENTRY/_LEG_SL/_LEG_TGT/_LEG_EOD (minor). Uses OP:2299, 2328, 2699, 4261 confirmed; _EXIT_RETRY_TTL_SEC also used at OP:3513. None used in OP:871-1344 (grep). |
| P1-S035 | CONFIRMED | OP:453-472, constructed OP:3387. |
| P1-S036 | CONFIRMED | OP:498-503, 518, 520-524. |
| P1-S037 | CONFIRMED | OP:564-570. |
| P1-S038 | CONFIRMED | OP:571-595, 626-628, 680. |
| P1-S039 | CONFIRMED | OP:598-603 (minor), OP:617. |
| P1-S040 | CONFIRMED | OP:612-613, 632, 640-643, 646-647, 650-653, 657-659, 674-677. |
| P1-S041 | CONFIRMED | OP:693, 697, 700. |
| P1-S042 | CONFIRMED | OP:702-704. |
| P1-S043 | CONFIRMED | main.py:3014-3059, 3061-3087; OP:548 docstring hit. |
| P1-S044 | CONFIRMED | main.py:3061-3088. |
| P1-S045 | CONFIRMED | Open point 5 (D5). |
| P1-S046 | CONFIRMED | yaml:325 (risk), 656-658 (entry_gate); config_loader.py:807, 1805-1807. git grep (exclusions applied, non-test): only config_loader definitions, ops_dashboard config_view.py:650-651 (display), secondary_screener.py:238/464 and step_executor.py:394 (strategy/threshold objects, different keys' owners). Labels correct. |
| P1-S047 | CONFIRMED | Gap filled: main.py:3588 passes `order_placer=order_placer` to SignalProcessor (construction starts main.py:3575); stored as self._placer at SP:211 (see B, P1-M04). main.py:3955 confirmed. |
| P1-S048 | CONFIRMED | OP:901-904. |
| P1-S049 | CONFIRMED | OP:871-1344. Route 3 explicitly skips the 60 s expiry (SP:2378) and route 2 has no expiry check (SP:2034-2093) (see P1-M06). |
| P1-S050 | CONFIRMED | OP:905-926; main.py:3074; OP:579. |
| P1-S051 | CONFIRMED | OP:928-931; only _tick_for call OP:3902 (grep); OP:631-632, 703; main.py:3088. |
| P1-S052 | CONFIRMED | OP:934-935, 4387-4389; SP:1901-1953. Minor: _derive_target can also raise non-_PipelineReject errors (e.g. float() on a bad tgt_pct/tgt_risk_reward, SP:1925, 1932), which reach the caller's generic handler; the INTERPRETATION stands. |
| P1-S053 | CONFIRMED | OP:938-958; main.py:3083; yaml:659; config_loader.py:1808; OP:592. |
| P1-S054 | CONFIRMED | OP:955-958 before OP:996. This is a SINGLE-release path (only the caller releases: SP:1239-1243 / 2346-2348 / 2621-2623); see D1. |
| P1-S055 | CONFIRMED | OP:961; FullEntryEngine uses `order_protocol or self._default_protocol` (orders/full_entry_engine.py:93; P2), so the placer's non-empty value always governs. |
| P1-S056 | CONFIRMED | OP:964-973; capital/fund_manager.py:497. |
| P1-S057 | CONFIRMED | OP:981-991; orders/slippage_recorder.py:76-92. |
| P1-S058 | CONFIRMED | OP:996-1015; OM:175-209, 208 (new_trade_id), 211 (transaction), 236 ('PENDING_FILL', 'FULL', ..., 0), 263-270. |
| P1-S059 | CONFIRMED | OP:996 not in a try. SINGLE-release path (caller only); see D1. |
| P1-S060 | CONFIRMED | OP:1016-1344: only update_trade_status (OP:1065) and _handle_placement_failure writes. |
| P1-S061 | CONFIRMED | OP:710-728. |
| P1-S062 | CONFIRMED | OP:708, 730-755 (strict `>`: OP:740 returns when frac <= threshold); main.py:3086 (risk_cfg = app_config.system.risk, main.py:2891). |
| P1-S063 | CONFIRMED | OP:1027-1047; OM:718-723. |
| P1-S064 | CORRECTED (minor) | Fact correct; the cited capital/kill_switch.py:510-516 is the docstring; the code is kill_switch.py:519-520 (`intent in ("entry","any")` -> state in SOFT_KILL/HARD_KILL). OP:1050-1058, 618. |
| P1-S065 | CONFIRMED | OP:1060-1071; OM:709-716. Note: a DB-level prior-state check exists outside OM: trigger trg_trades_terminal_status_guard (core/schema.sql:291-300, A03) aborts any status change away from CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or REJECTED*; it does not fire for PENDING_FILL -> PENDING (see P1-M02). |
| P1-S066 | CONFIRMED | OP:1073-1097; core/market_windows.py:177-190 (holiday test is_trading_holiday, market_windows.py:93-106). |
| P1-S067 | CONFIRMED | OP:1103-1109; _fetch_ltp exception log OP:4059-4063 (minor). |
| P1-S068 | CONFIRMED | OP:1110-1129. |
| P1-S069 | CONFIRMED | OP:1134-1192. |
| P1-S070 | CONFIRMED | OP:4036-4064. |
| P1-S071 | CONFIRMED | OP:1197-1226. |
| P1-S072 | CORRECTED (label) | Facts at OP:1228-1272 and fund_manager.py:781 confirmed. The clause "LTP below the original price for any side, since margin is computed on price*qty" depends on A09's formula (required_margin = qty * price / leverage, fund_manager.py:248-262 docstring) and is INTERPRETATION, not FACT. The code comment at OP:1272 ("e.g., SHORT position") is an intent source that conflicts with that reading; record it as such. |
| P1-S073 | CONFIRMED | OP:1274-1289. |
| P1-S074 | CONFIRMED | Open point 6 (D6). |
| P1-S075 | CONFIRMED | OP:1293, 4073-4076; main.py:2241, 2645. |
| P1-S076 | CONFIRMED | OP:4077-4151. Also: notifier exceptions in the liquidity body are swallowed silently (`pass`, OP:4116-4117, 4142-4143). |
| P1-S077 | CONFIRMED | OP:1295-1305. |
| P1-S078 | CONFIRMED | OP:1316-1343; config_loader.py:2205; broker_limits.yaml:38. |
| P1-S079 | CORRECTED | Seven calls and the signature (OP:4391-4400) confirmed. Correction to the last sentence: the GLOB clause is in the CHECK itself, core/schema.sql:158-161: `CHECK (status IN ('PENDING','PENDING_FILL','OPEN','PARTIAL','EXITING','CLOSED','CLOSED_MANUAL','CANCELLED','FAILED','UNKNOWN_IN_FLIGHT') OR status GLOB 'REJECTED*')`; the comment is L152-154. So REJECTED and REJECTED_PRICE_DRIFT pass the committed schema's CHECK; whether the production database carried this schema version is UNKNOWN / NOT ESTABLISHED (A03). See D2. |
| P1-S080 | CONFIRMED | Seven raise lines OP:1034/1058/1097/1192/1258/1305/1343; caller branches SP:1533-1536 -> 1233-1246, SP:2283-2286 -> 2340-2355, SP:2578-2581 -> 2616-2628. |
| P1-S081 | CONFIRMED | Lines verified. Minor addition: notifier None also suppresses the liquidity alerts (OP:4108, 4134) and the ORDER REJECTED alert inside _handle_placement_failure (OP:4425; P2 body). |
| P1-S082 | CONFIRMED | |
| P1-S083 | CONFIRMED | OP:1345-1356; full_entry_engine.py:72-86. |
| P1-S084 | CONFIRMED | |
| P1-S085 | CONFIRMED | full_entry_engine.py:83; order_protocol_co.py:115, 196; order_reconciler.py:223, 238. |
| P1-S086 | CORRECTED (minor) | The get_quote_raw call lines are OP:4051 (inside _fetch_ltp, reached from OP:1108 and OP:1202) and OP:4078 (_check_liquidity), not OP:4079. Rest confirmed. |
| P1-S087 | CONFIRMED | main.py:3074; OP:630, 579, 910, 913; config_loader.py:1803; yaml:649 (entry_gate). |
| P1-S088 | CONFIRMED | Also used via _slippage_decision at OP:388 (max_pct). |
| P1-S089 | CONFIRMED | |
| P1-S090 | CONFIRMED | Minor: tiers are read via getattr with fallback [] (OP:676) and overrides via getattr fallback None (OP:265); committed values yaml:668-706 confirmed; schema config_loader.py:1765-1784. |
| P1-S091 | CORRECTED | The schema field has a default_factory equal to the committed six labels ["0-100","100-200","200-300","300-500","500-1000","1000+"] (core/config_loader.py:2027-2029); "default not read" should be replaced by that. The INTERPRETATION (0.22, "global" at the committed configuration) is correct: all three override maps are {} (yaml:697, 701, 706). |
| P1-S092 | CONFIRMED | config_loader.py:2205; broker_limits.yaml:38. |
| P1-S093 | CONFIRMED | yaml:323 (risk); config_loader.py:816. |
| P1-S094 | CONFIRMED | |
| P1-S095 | CONFIRMED | main.py:3072, 3084 (yaml:206 capital 0.01), 3057, 3021. |
| P1-S096 | CONFIRMED | |
| P1-S097 | CONFIRMED | Readers: main.py:3632-3633 (allocator) and main.py:3423 (`_v2_on` from sr_detector.wait_for_retest_enabled). |
| P1-S098 | CONFIRMED | SP:1453/2257/2556, 1034-1035, 2104, 2435, 1459/2265/2560, 1910-1946, 1082. |
| P1-S099 | CONFIRMED | strategies/schema.py:60, 161-166; 16 files, 13 CO_PLUS_TGT / 3 LIMIT_TRIPLE (grep of config/strategies/*.yaml); no strategy-attribute reader (git grep). |
| P1-S100 | CONFIRMED | OP:1108, 1202, 4051, 4054, 4078, 4081. |
| P1-S101 | CONFIRMED | OP:4057-4058; INTERPRETATION label correct. |
| P1-S102 | CONFIRMED | OP:1111, 1124, 1128, 388, 4097-4098, 1204, 1209, 740, 744, 352. |
| P1-S103 | CONFIRMED | SP:1489, 1520, 1521. |
| P1-S104 | CONFIRMED | Line pairs verified on all three routes. |
| P1-S105 | CORRECTED (3 lines) | See section C: A09 PS-09 must also cite P1-S050 (the FIX-025 gate-path raise of a BUY entry up to the buffer above the sized/reserved price is part of PS-09's own finding); A01 B-36's A10 side is the caller's `now` argument (OP:1077 passes now_ist(), imported OP:236), not the holiday rule; A06 EV-05 should cite P1-S012 (re-queue release) and the double-release paths, while P1-S054/S059 are single-release paths. All other 54 lines: ID, owner topic and cited A10-side facts confirmed. |
| P1-S106 | CONFIRMED | 83 IDs; all in direction Rev 1 section 5 under the stated topics; none overlaps 7.2. |
| P1-S107 | CONFIRMED | Recomputed: 57 + 83 = 140, no duplicates, no ID outside the direction list (direction: A01 7, A02 9, A03 10, A04 40, A05 12, A06 12, A07 7, A08 4, A09 39). |
| P1-S108 | CONFIRMED | Correct UNKNOWN label. |
| P1-S109 | CONFIRMED | SP:2236-2240, 2539-2542. |
| P1-S110 | CONFIRMED | |
| P1-S111 | CONFIRMED | |
| P1-S112 | CONFIRMED | Add the FIX-069 re-queue path (P1-M01) to the paths named. The two-call fact itself is code-established (D1); only the runtime occurrence and effect are UNKNOWN. |
| P1-S113 | CONFIRMED | Eight = R:R gate + seven handler paths. |
| P1-S114 | CORRECTED | "link-path-before-handler" names no real case: a link_signal_trade failure always calls the handler (OP:1029-1033). The single-release cases (caller only) are the R:R gate, required_margin raising and create_trade raising; the two-release cases are the seven handler paths plus the post-submit BrokerError paths, including FIX-069 re-queue (P1-M01). See D1. |
| P1-S115 | CONFIRMED | |
| P1-S116 | CONFIRMED | |
| P1-S117 | CORRECTED (wording) | The drift check (quote, drift_pct, log) runs whenever the adapter is set (OP:1198-1221); only the top-up and the entry replacement need additional_margin > 0 (OP:1228). Rest confirmed (D6). |
| P1-S118 | CONFIRMED | |
| P1-S119 | CONFIRMED | |
| P1-S120 | CONFIRMED | |
| P1-S121 | CONFIRMED | Add: a DB-level prior-state check (schema.sql:291-300) exists for terminal states (P1-M02). |
| P1-S122 | CONFIRMED | Add: the ORDER REJECTED alerts sent through _handle_placement_failure (OP:4425-4437) on six of the seven pre-submit declines; the OP-A-3 comment's stale line references "~:944" and "~:959" (OP:1321, 1331). |
| P1-S123 | CONFIRMED | OP:734-743 (no lock). |
| P1-S124 | CONFIRMED | |
| P1-S125 | CONFIRMED | |
| P1-S126 | CONFIRMED | |
| P1-S127 | CONFIRMED | OP:620-624, 652. |
| P1-S128 | CONFIRMED | OP:657-659, 757-771; SP:1464-1484. |
| P1-S129 | CONFIRMED | SP:1389, 2206, 2519; 1479, 1491, 1535, 2277, 2285, 2572, 2580. |
| P1-S130 | CONFIRMED | OP:773-839; main.py:3955. |
| P1-S131 | CONFIRMED | |

STATUS: COMPLETE (131 statements)

## Section B — MISSED items
Each item is in P1 scope (writer brief items 1, 4, 6, 7 or direction questions 5, 15, 17, 20) and absent from the draft. Labels as they
would be written in the STUDY; no ISSUE/MATCH classification.

- P1-M01 FACT (route 1, FIX-069 re-queue after a placer-side release): place()'s submit loop catches a client-side BrokerRateLimitError
  in its generic `except BrokerError` branch (OP:1466-1475: _handle_placement_failure -> trade status FAILED, OP:4448, and
  fund_manager.release, OP:4452; then re-raise), because BrokerRateLimitError is neither OrderRejectedError, BrokerRateLimit429Error nor
  BrokerTimeoutError (core/exceptions.py:166, 243, 261, 215). All pre-submit quote reads swallow exceptions (_fetch_ltp OP:4059-4064,
  drift try OP:1277-1289, _check_liquidity OP:4147-4151), so in OP:871-1344 a BrokerRateLimitError can reach the caller only from
  engine.execute. The caller's re-queue branch then releases the same reservation_id a second time ("requeued_transient_error",
  SP:1522-1524), or, when retry_count >= 3 or the queue is full, the outer handler releases it (SP:1239-1243). The re-queued signal
  re-runs from _process_one and, if it reaches place() again, creates a new trades row and a new reservation; link_signal_trade
  overwrites signals.trade_id (OM:718-723). INTERPRETATION: the comment's "re-queuing for retry is idempotent" (SP:1487-1488) holds
  for broker orders but the first attempt leaves a FAILED trades row. Routes 2 and 3 have no re-queue (P1-S020, S024).
- P1-M02 FACT (DB guards on entry-stage trade statuses; A03 owns the schema): trades.status CHECK with `OR status GLOB 'REJECTED*'`
  (core/schema.sql:158-161) and trigger trg_trades_terminal_status_guard (schema.sql:291-300) that aborts any status change away from
  CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or REJECTED*. The pre-submit transitions written by A10 (PENDING_FILL -> PENDING, OP:1065;
  -> FAILED / REJECTED / REJECTED_PRICE_DRIFT / CANCELLED via _handle_placement_failure, OP:4448) all start from a non-terminal state.
  The OP:1330-1332 comment relies on this guard. Production schema version: UNKNOWN / NOT ESTABLISHED.
- P1-M03 FACT (call-site consequences of the seven handler calls; P2 owns the body): six of the seven pre-submit handler calls send a
  notifier "ORDER REJECTED — <symbol>" WARNING (OP:4425-4437; the slippage call passes suppress_alert=True, OP:1190). The calls at
  OP:1030 (link failure) and OP:1254 (price drift) pass no symbol, so the alert title reads "unknown" (OP:4429) and the MIS-blocklist
  record, which requires a symbol (OP:4462), is skipped. Pointer for P2; relevant to P1-S079 and to the "does not send Telegram alerts"
  intent line (P1-S027, S122).
- P1-M04 FACT (wiring gap the writer left open, P1-S047): main.py:3588 passes `order_placer=order_placer` into SignalProcessor(...)
  (construction starts main.py:3575); SP:211 stores it as self._placer. The same placer object is also passed to TGTRetryManager
  (main.py:3143-3146; A11 pointer).
- P1-M05 FACT (pre-call reject between reservation and place() on route 1): _derive_target (SP:1368) can raise _PipelineReject
  (REJECTED_NO_ATR_DATA SP:1915-1918, UNKNOWN_TGT_METHOD SP:1938-1941, TGT_DISTANCE_TOO_SMALL SP:1946-1951) after fm.reserve; the outer
  handler writes status "REJECTED_<check>" (SP:1201; for the ATR case the stored status is "REJECTED_REJECTED_NO_ATR_DATA") and releases
  the reservation (SP:1213-1217). On route 3 the same call (SP:2467) precedes the reservation, so nothing is released. A06/A09 own
  the method; this is the caller-side path to place().
- P1-M06 FACT (staleness on the resume routes, direction question 5): route 3 deliberately skips the 60 s expiry (docstring SP:2377-2378,
  comment SP:2396); route 2 has no age/expiry check in SP:2034-2093; place() has none (P1-S049). Signal age at placement on these routes
  is therefore bounded only by the gate/retest components (A07/A08) and the EOD cut-off (OP:1076-1097).
- P1-M07 FACT (locks, direction question 20): place() takes no lock in OP:871-1344 (no `with self._...` or lock use in that range);
  it is entered concurrently from the dispatcher thread pool (SP:390, 397), the two-worker gate-release pool (main.py:865-867), the
  RetestMonitor poll thread (retest_monitor.py:189) and the allocator worker (main.py:3644). Atomicity of the caller's approve+reserve is
  provided by fm.portfolio_lock on the caller side (SP:1307, 2138, 2474), which is released before place() is called. Runtime
  interleavings: UNKNOWN / NOT ESTABLISHED.

STATUS: COMPLETE (7 MISSED items)

## Section C — inherited-item check (against direction Revision 1, section 5)
Method: the 140 IDs were parsed from direction Rev 1 section 5 with their owner topics and compared with draft 7.2 (57) and 7.3 (83).
Result: 57 + 83 = 140; every ID exists in the direction under the stated topic; no ID appears in both lists; no draft ID is outside
the direction list. Subjects of the 41 entered items were checked against the Audit Findings Register one-line findings at ac94171; the
16 not-entered items (MATCH / records observations) against the direction rows. No reclassification made.

A10-side facts cited in 7.2: confirmed for 54 lines; three corrections:
1. A09 PS-09: the register finding includes "on the gate path the placer may place a BUY up to Rs 2.00 above the sized and reserved
   price" (FIX-025). Add P1-S050 (OP:907-914; buffer main.py:3074, committed 2.0) to the cited statements; the existing citations
   (S056, S071, S072, S074) are correct.
2. A01 B-36: the A01 AUDIT's handoff row for A10 (A01_AUDIT_2026-11-05.md L2193) asks the callers to confirm "that their `now`
   arguments stay IST" (the MATCH part). The A10-side fact is: the only MarketWindows call in OrderPlacer (OP:1077) passes now_ist()
   (core.time_authority, imported OP:236); no other _market_windows use in orders/order_placer.py (grep: OP:665, 1076-1089). The holiday
   rule of P1-S066 may stay as context but is not the handed-off point. (MarketWindows.next_trading_day's 30-day cap, B-36's ISSUE part,
   is not reached by A10's call.)
3. A06 EV-05: the register finding names "after a BrokerError from place() (including a client-side limit that FIX-069 re-queues)".
   Cite P1-S012 and P1-M01, and the seven handler paths (P1-S079, S080); P1-S054 and P1-S059 are single-release paths and do not
   evidence a second release (they may stay as the contrast case).

Edge cases requested by the writer:
- B-36: in P1 scope (the EOD cut-off call is pre-submit, OP:1076-1097); A10 side as corrected in point 2.
- L-14: in P1 scope. The A02 finding lists the free-key maps, among them the slippage overrides (config_loader.py:1732-1734). The A10
  consumer is resolve_slippage_fraction (P1-S029: an unmatched key is silently skipped) and the startup warner (P1-S030). The `tiers`
  map named in L-14 (config_loader.py L2271, SlippageTierConfig at L2264) is a different model from entry_gate.slippage_control.tiers
  (list[SlippageTier], config_loader.py:1769), so P1-S090's tiers are not L-14's `tiers`. Mapping S029, S030, S090 acceptable; S090
  only for the overrides part.
- PS-09: in P1 scope for the placement side (FIX-025 and the drift top-up); the sizing/reservation side stays A09's. Add P1-S050 as in
  point 1.

STATUS: COMPLETE

## Section D — writer's open points
D1. "Possible double release" — verdict: CONFIRMED in part, CORRECTED in part. Verified from the code path by path (A09 owns release
semantics; call-site facts only):
- Two release calls (placer OP:4452, then caller): link_signal_trade failure (OP:1030), OP-LM1 (OP:1055), EOD (OP:1092), slippage
  (OP:1186), drift (OP:1254), liquidity (OP:1300), pre-submit kill switch (OP:1340). In each, place() raises OrderRejectedError, SP:1461 /
  2267 / 2563 is not reached, the caller still holds the id (route 1 copies it back, SP:1188-1191) and releases it in the outer handler
  (SP:1239-1243, 1684-1688, 2346-2348, 2621-2623). Same for post-submit BrokerErrors handled at OP:1391-1402, 1416-1419, 1472-1475 (P2),
  and for the FIX-069 re-queue (P1-M01: SP:1522-1524 or SP:1239-1243).
- One release call (caller only): R:R gate (OP:955), required_margin raising (OP:971), create_trade raising (OP:996), and any non-Broker
  exception escaping engine.execute (not caught by OP:1358-1475; P2). P1-S054 and P1-S059 belong here, not among the double releases.
- No release by either: BrokerTimeoutError (OP:1433-1465 keeps it; callers set the id to None, SP:1483, 2281, 2576).
- Release reasons differ: placer "placement_failed: <exc>" (OP:4452); caller "placement_failed" (SP:1241) or
  "requeued_transient_error" (SP:1523). Both sites ignore the boolean return value and log any exception (OP:4451-4454; SP:1240-1243).
- A09 pointer only: FundManager.release's docstring and its first lines say an unknown or already released id returns False
  ("Idempotent", capital/fund_manager.py:643, 651-653). Effect at runtime: UNKNOWN / NOT ESTABLISHED (P1-S112 stands).
D2. GLOB clause — verdict: CORRECTED. Actual clause: core/schema.sql:161 `OR status GLOB 'REJECTED*'`, inside the CHECK at L158-161
  (comment L152-154). See P1-S079 row and P1-M02 (terminal-status trigger L291-300).
D3. Partition — verdict: CONFIRMED (140 = 57 + 83, no overlap, all IDs and owners match direction Rev 1). Three mapping corrections and
  the edge-case views are in section C.
D4. Dormancy values — verdict: CONFIRMED. Committed `portfolio_allocator.allocator_mode: "shadow"` (config/system_config.yaml:565) and
  `sr_detector.wait_for_retest_enabled: false` (yaml:529); production values are labelled UNKNOWN / NOT ESTABLISHED in P1-S006, S021,
  S108, S109. Additional fact for S021: at the committed value no RetestMonitor is constructed (main.py:3423, 3769), so
  continue_from_retest has no wired caller; the allocator is constructed in shadow mode (main.py:3633) and only observes (SP:1161-1168).
D5. liquidity_check_enabled not passed — verdict: CONFIRMED. main.py:3061-3087 passes no liquidity_check_enabled,
  liquidity_max_spread_pct, liquidity_min_depth_qty, price_drift_threshold, rr_ratio, default_order_protocol or breakeven_manager;
  constructor defaults False / 0.5 / 500 / 0.005 / 2.0 / "LIMIT_TRIPLE" / None (OP:571-572, 577, 585, 589-591); _check_liquidity returns
  (True, "") at OP:4075-4076. Committed entry_gate.liquidity_check_enabled true (yaml:658); schema default True (config_loader.py:1807);
  no non-test reader (git grep, section A row S046).
D6. Order of operations for the drift replacement — verdict: CONFIRMED. Line by line: FIX-025 adjustment OP:906-914 -> target fallback
  OP:934-935 -> R:R gate OP:938-958 -> direction/risk_amount OP:964-965 -> margin_reserved OP:971-973 -> band/fraction OP:983-991 ->
  create_trade with entry_target_price, sl_initial, tgt_initial, margin_reserved, risk_amount, qty OP:996-1015 -> link OP:1028 -> OP-LM1
  OP:1050 -> PENDING OP:1065 -> EOD OP:1076 -> slippage guard OP:1103-1192 (uses trigger and sl_price, not entry) -> original_entry_price
  OP:1197 -> drift quote/compare OP:1202-1209 -> top-up OP:1230 -> `entry_price = current_ltp` OP:1261 -> liquidity OP:1293 (does not use
  entry_price) -> kill-switch re-check OP:1335 -> execute OP:1345 with the replaced entry and the unchanged sl_price, tgt_price, qty.
  Qty and the reservation were fixed earlier by the caller (SP:1112-1121 / 1328-1331; SP:2107-2117 / 2158-2161; SP:2455-2459 /
  2491-2493). No write updates the trade row's entry_target_price afterwards (OP:1262-1344).

STATUS: COMPLETE

## Section E — summary counts
- Statements checked: 131 (P1-S001 to P1-S131).
- CONFIRMED: 123 (several with minor line or wording notes that do not change the fact: S004, S034, S039, S067 and others noted).
- CORRECTED: 8 — S064 (line, minor), S072 (label: one clause is INTERPRETATION), S079 (GLOB clause found), S086 (line, minor),
  S091 (schema default exists), S105 (three mapping lines), S114 (case list), S117 (wording).
- NOT SUPPORTED: 0.  OUT OF SCOPE: 0 (Q1 (b), B1, B2 and the A03/A04/A09/A13 boundaries were respected; exit-side items are pointers only).
- MISSED: 7 (P1-M01 to P1-M07).
- Inherited items: 140 = 57 + 83, no overlap; 3 mapping corrections (PS-09, B-36, EV-05).
- Writer's open points: D1 confirmed in part / corrected in part; D2 corrected; D3-D6 confirmed.
- Security: no identifier, path, account or credential value written; no legacy file run or imported; no endpoint contacted. The legacy
  AGENTS.md met during reading was treated as a legacy document, not as instructions.

STATUS: COMPLETE
