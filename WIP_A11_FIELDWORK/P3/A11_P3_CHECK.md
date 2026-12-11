# A11 P3 CHECK — SMART TARGET, BREAKEVEN AND STOP-LOSS BREACH (checker: P3 checker, Round 4, run 7 of 16)

- Draft checked: /home/user/a11_fieldwork/P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md (P3-S001 to P3-S118)
- Draft SHA-256 at start: 0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4 (MATCH with the expected value)
- Checker brief SHA-256: c963ee86270244b41780f848818353459ad74586ca79d23062c41e7de64edb4b (MATCH)
- Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba (MATCH)
- Baseline: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb; algocore_system main at 1c164c94082b37d2eb473807416bcba953c5b878
- Check started: 11-Dec-2026 17:41 IST

## A. Verdict table (statement | verdict | note)
STATUS: IN PROGRESS (continues at P3-S026)

Abbreviations as in the draft (OP, OM, CO, STM, BEM, SBM; ZA broker/zerodha_adapter.py). All references at the
baseline. Every fact below was re-read from the code by the checker; the P1, P2 and P4 drafts and checks were used as
leads only.

| Statement | Verdict | Note |
|---|---|---|
| P3-S001 | CONFIRMED | main.py L2973-2988 (4-space indent, main() body, no condition); arguments at L2974-2979, L2982, L2985-2987; on_critical_failure not passed (STM L94 default None, stored L106); set_instrument_cache main.py L2989, STM L153-155; no mode branch in STM L86-151. |
| P3-S002 | CONFIRMED | STM L100-107, L110, L116, L120, L122-123, L129, L139-147, L150-151; EffectCounter/handle core/effect_telemetry.py L102-114; register_on_candle_close data/candle_store.py L197-201 (`fn not in` list; bound methods of one instance compare equal). |
| P3-S003 | CONFIRMED | main.py L2992-2994; data/live_feed.py L378-424 (flag L411-414, call L413-414 outside any try), cleared at L338; handler L522; `connect(threaded=True)` L151. Labels right (third-party handling UNKNOWN). |
| P3-S004 | CONFIRMED | main.py L3071-3072; OP L620-621; the gate and call OP L2204-2240 are P1's. |
| P3-S005 | CONFIRMED | main.py L3974-3977 at main() body level; entry point L4285-4293 (TradingSystemError -> "system_error", exit 1; Exception -> "unexpected_error", exit 2). |
| P3-S006 | CONFIRMED | main.py L1599, L1603; L1747-1764, L1767-1776, L1787-1794; call at L4252 (argument L4255) after `_shutdown_event.wait()` L4249. |
| P3-S007 | CORRECTED (minor) | The grep also finds core/evidence_artefact_manifest.txt L63, a plain file list hashed by core/evidence_contract.py (docstring L265); it imports and constructs nothing, so the conclusion stands (FACT). Every other reference checked: OP L577, L622, L2173-2199, L2517-2526 (the block ends at L2526, not L2525); ops_dashboard/backend/services/system_logs.py L84; config/expected_managers.yaml L335-338; orders/structure_exit_manager.py L73, L649 (comments); main.py has no reference and its OrderPlacer construction (L3061-3087) passes no `breakeven_manager`; non-test `register_on_candle_close` calls are STM L151, L171, main.py L3944, orders/structure_exit_manager.py L150. |
| P3-S008 | CORRECTED (minor) | As P3-S007: the grep also finds core/evidence_artefact_manifest.txt L78 (file list; not an importer). The rest is confirmed: config/expected_managers.yaml L339-342; live-feed callbacks main.py L2971 and OP L3408 only; dispatcher main.py L2964-2969; no call of SBM `on_tick` (SBM L82-100) or `set_token_map` (SBM L69-70; the only non-test `set_token_map` call is the candle store's, main.py L3946). |
| P3-S009 | CONFIRMED | Recursive grep of *.py (D-07 exclusions): non-test hits only signals/signal_processor.py L1745-1746; core/effect_telemetry.py L102-121 compares names only. |
| P3-S010 | CONFIRMED | INTERPRETATION correctly labelled. KNOWN DEFECT: (c) fails for every BEM and SBM path (no non-test construction; no documented option constructs them); (a), (b), (d) not reached. |
| P3-S011 | CONFIRMED | STM L237-300, L173-196; OP L2222 behind OP L2204-2208; core/state_store.py L2238-2272; grep of all non-test files for `insert_smart_tgt_state` and every INSERT/REPLACE form into `smart_tgt_state`: only STM L283 calls it (a docs text aside). |
| P3-S012 | CONFIRMED | OP L572 default "LIMIT_TRIPLE", L961; main.py L3061-3087 passes no `default_order_protocol`. Added check: the fill-map rehydration skips ENTRY legs (OP L818-820; FH-37, cited for this one fact), so a stored CO_PLUS_TGT trade cannot reach the registration gate after a restart either. Registry text config/expected_managers.yaml L184-190 is correctly treated as intent. |
| P3-S013 | CONFIRMED | data/candle_store.py L110-118, L233-251, L253-368 (real L314-329, synthetic L331-347 from L281-287, return L349-351, callbacks L353-368); live feed L173-197, L324-364 (L352); OP L3404 is the only non-test `subscribe` caller outside the live feed (bus subscriptions aside); paper return L138-140. Note: the "mapped" tokens are the store's `_token_map`, which main.py L3946 fills with the whole instrument cache's token map. |
| P3-S014 | CORRECTED (line) | The OP comment "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" is on OP L2221 (`token = 0  # ...`), not L2220 (the `except Exception:` line). STM's uses of `instrument_token` are as stated (L367-370, L799, L804, L268, L286, L184). Labels right. |
| P3-S015 | CONFIRMED | BEM L16, L68; SBM L13-14; BEM L394-396; registry entries as in P3-S007/P3-S008. |
| P3-S016 | CORRECTED (minor) | Keys and state confirmed (STM L265-280, L181-196, L105, L141, L143; core/schema.sql L713-730, PK L714, FK L729). Correction: the INFO text L298 contains `initial_sl` but not `qty` (L296-300); `qty`'s only uses are the stored values (L273, L189, L291). `initial_sl` also seeds `current_sl` at L272 and L290; the stored `initial_sl` key is read by nothing (FACT). |
| P3-S017 | CONFIRMED | STM L167-168, L171, L173, L175-196, L198-201, L203-204; core/state_store.py L2304-2306. |
| P3-S018 | CONFIRMED | STM L161-204 (no status, order-state, direction or value test; L173 and L186-193 unwrapped). INTERPRETATION labelled correctly. |
| P3-S019 | CONFIRMED | STM L839-844, L846-852, L854-867, L870-873, L875-880, L881-891, L892-896; main.py L2978. |
| P3-S020 | CONFIRMED | STM L834-896 writes nothing. Checked the alert claim: in-process log handlers are file and stdout only (core/logger.py L441-452; the only other `addHandler` in non-test code is scripts/alert_watcher.py L479, for its own log); scripts/alert_watcher.py relays sentinel files written by alerts/critical.py (L7, L62-66), not log lines. The reconciler docstring "alert_watcher relays to Telegram" (orders/order_reconciler.py L4088-4089) is an intent text that the code does not bear out. |
| P3-S021 | CONFIRMED | ZA L1757 (acquire outside the try), L1761-1766, L1773-1798, L1787; STM L862-873, L863. INTERPRETATION labelled correctly. |
| P3-S022 | CONFIRMED | STM L237-300 (L254-258, L260-264, L265-280, L282-295, L296-300); core/state_store.py L2238-2272 (14 columns), L505-543; OP L964, L1597, L2230-2231. |
| P3-S023 | CONFIRMED | INTERPRETATION. core/state_store.py L110 (`PRAGMA foreign_keys = ON`), L236; OP L2233-2240; the reconciler's reader is check8 (orders/order_reconciler.py L4104). |
| P3-S024 | CONFIRMED | STM L308-309, L311-314, L316-318; core/state_store.py L2296-2302; OP L2488-2515 (the trail-count copy failure is logged at DEBUG, OP L2503-2506). |
| P3-S025 | CONFIRMED | INTERPRETATION; STM L548-566 (ERROR at L554-557 with no count when untracked). |

## B. MISSED items
STATUS: IN PROGRESS

## C. Inherited items and M1 records
STATUS: IN PROGRESS

## D. Writer's open points
STATUS: IN PROGRESS

## E. Summary counts
STATUS: IN PROGRESS
