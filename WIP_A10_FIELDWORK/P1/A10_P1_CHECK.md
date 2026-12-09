# A10 P1 CHECK — checker verdicts on the P1 STUDY draft

Draft checked: /home/claude/a10_fieldwork/P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md
Draft SHA-256 at start: 696fd17292cd6ddeeda1f02a84642bb9aea88ca66f2dea918255b501b0c52878
Check started: 09-Dec-2026 12:58 IST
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

STATUS: IN PROGRESS, continues at P1-S051

## Section B — MISSED items
STATUS: IN PROGRESS

## Section C — inherited-item check
STATUS: IN PROGRESS

## Section D — writer's open points
STATUS: IN PROGRESS

## Section E — summary counts
STATUS: IN PROGRESS
