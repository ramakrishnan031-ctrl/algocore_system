# A11 evidence: smart target, breakeven and stop-loss breach (part P3)

**Status:** APPROVED — evidence for the A11 STUDY, approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60)
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: assembled from part P3 of the A11 fieldwork under D-52 D4. The part was written by one read-only helper (Round 3, run 5, 11-Dec-2026) and checked statement by statement against the baseline by a second read-only helper (Round 4, run 7, 11-Dec-2026); Claude's Round 4 E4 resolution record resolved the check, and the binding corrections record (Revision 1) governs P3-S033. 118 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 106 as written; 12 in corrected form, with the draft wording kept below as "Draft wording:": the 10 statements with a CORRECTED verdict carry the marker "(corrected at check: P3 CHECK A, P3-Snnn)"; P3-S018 carries "(corrected at E4: Round 4 record, section 5, H-2)"; P3-S033 carries "(binding correction BC-01, binding record Rev 1)" and reads exactly as the binding record's section 1 text. 5 items that the check found missing, adopted by the Round 4 record, are carried under their own IDs in the section they belong to, marked "(added at check: P3 CHECK section B)" (P3-M01 to P3-M05; P3-M02 is the same point as the P3-S032 correction and is cross-referenced there). The L1-004 answer is reworded and the L1-026 and L1-031 answers cite P3-M01 (Round 4 record, section 2). No MISSED item of P3 is left unadopted and no sentence is removed. Total: 123 statements. Nothing dropped, merged or renumbered. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): P3-S034, P3-S036 and P3-S046 gain their E4 markers (F-03); one line of P3-S036 is re-wrapped so that a comparison sign does not begin a line (F-21); section 12.3 gains a treatment line for P3-SQ1 to P3-SQ5 (F-17). No statement text changes; 123 statements. Approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60): status marked APPROVED; content unchanged.
**Purpose and scope:** Part P3 of the A11 STUDY fieldwork (part plan, section D, P3; D-52 D1): orders/smart_tgt_manager.py (22 functions), orders/breakeven_manager.py (11) and orders/sl_breach_monitor.py (10); the managers' side of FH-05; FH-38 cited only (CO execute L123-133: the cover order's built-in stop-loss, which SmartTgtManager._modify_co_sl modifies; question C9). Questions C9, C10, C12, D13, D14, D15, D16 (each manager's own guards), A3 (tracking), and whether each manager is constructed, registered and reachable at the committed configuration; C11 and H29 to H34. Ledger items, primary (21): A01 C36a, C37, M-44; A02 T-14, K-28; A03 Q-12, R-34, U-06; A04 OA-22, RD-12, CS-04, RL-04, CG-11; A05 CA-01, CA-05, CA-11, IN-03, XC-06; A09 PD-02, PD-28; A10 AL-06.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 11-Dec-2026 from the local read-only clone by static reading only; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `1c164c94082b37d2eb473807416bcba953c5b878` (written `1c164c9`), read only.
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`); the other A11 evidence files (listed in the STUDY, section 20), in particular `A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md` (P1), `A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md` (P4), `A11_SOURCE_FILE_INVENTORY_2026-12-12.md` and `A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md`; the Decision Register, D-07, D-17, D-21, D-25, D-42, D-48 B1/B2, D-49, D-52 (D1 to D5); the Master System Investigation Index, entries A04, A05, A10 to A13; Documents 06, 07 and 08; the approved A01 to A10 records (cited by ID).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed. All line numbers are at
  the baseline.
- **Abbreviations:** OP orders/order_placer.py; OM orders/order_manager.py; CO orders/order_protocol_co.py; STM
  orders/smart_tgt_manager.py; BEM orders/breakeven_manager.py; SBM orders/sl_breach_monitor.py.
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  No statement in this file carries KNOWN DEFECT (provisional) (Round 4 record, section 6: none proposed or supported in
  P3). Comments, docstrings and names are intent sources, not proof of behaviour.
- **Fieldwork, not findings:** no finding classification (no ISSUE / MATCH), no V2 proposal, no recommendation. A10
  records are leads only (A10 statements with their topic); ledger items are cited by ID.
- **How the check is shown (statement format):** every draft statement is followed by "Check (P3 CHECK A): <VERDICT> —
  <the check's note, verbatim>" (the check's verdicts include "CORRECTED (minor)", "CORRECTED (line)" and "CORRECTED
  (interpretation)"). A corrected statement shows its final text, the marker line "(corrected at check: P3 CHECK A,
  P3-Snnn)", "(corrected at E4: Round 4 record, <point>)" or "(binding correction BC-01, binding record Rev 1)", then the
  Check line, then, where the record adds to, narrows or departs from the check, "Resolution (<record>, <section or
  point>): <what it decided>", then "Draft wording:" with the writer's text quoted. A CONFIRMED statement shows the draft
  text and its Check line. An item that the check found missing carries its check ID and "(added at check: P3 CHECK
  section B)", then a "Resolution" line from the Round 4 record.
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md` (SHA-256
  `0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4`), its check `A11_P3_CHECK.md` (SHA-256
  `9e960214bc14bb2f2c357ee07b482347791e1db908dae9c2e2319d125f0f8f65`), Claude's
  `A11_ROUND4_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt` (SHA-256
  `d85b706ff08a482eb0a9c2b73e83a48a215f5b9a5cd0911aa324f303f38962d7`) and `A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md`
  (SHA-256 `2856aca58a83752c3e344a0720fa5e2cf2ee408505110269d4af797ba75165d9`); the inherited-handoff ledger, Revision 2
  as the writer used it (Revision 3 changes no P3 entry).

## 1. Construction, wiring and reachability of the three components at the committed configuration

Conventions. All line numbers are at the baseline (legacy clone 970aabf; every file cited below was confirmed
hash-equal to its baseline blob for STM, BEM, SBM, CO, OP and main.py). "git grep, D-07 exclusions" means
`git grep` over the baseline tree with ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*'
':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'; "non-test" sets aside tests/ and
ops_dashboard/tests/, and documents (docs/, *.md) are read only as intent sources. Threads are named from the
caller chain (Round 1 and 2 rule 4).

### 1.1 SmartTgtManager (STM): constructed, wired, started, stopped

- P3-S001 FACT (construction): `main()` (def main.py L2085) constructs SmartTgtManager at function-body level, with no
  enclosing condition and no paper/live branch (main.py L2973-2988): `adapter=broker_adapter` (L2974),
  `state_store=store` (L2975), `candle_store=candle_store` (L2976), `logger=get_logger("smart_tgt_manager")` (L2977),
  `quote_fn=broker_adapter.get_quote` (L2978), `enabled=True` as a literal (L2979), `async_modify=True` (L2982),
  `rate_limiter=rate_limiter` (L2985), `volume_dependent_trails=app_config.system.smart_tgt.volume_dependent_trails`
  (L2986) and `max_modify_failures=app_config.system.smart_tgt.max_modify_failures` (L2987). `on_critical_failure`
  is not passed, so it keeps its default None (STM L94, stored at L106). main.py then calls
  `smart_tgt.set_instrument_cache(instrument_cache)` (main.py L2989; STM L153-155). The constructor itself has no
  mode branch (STM L86-151). (lead: A01 C36a, ledger L1-004)
  Check (P3 CHECK A): CONFIRMED — main.py L2973-2988 (4-space indent, main() body, no condition); arguments at L2974-2979, L2982, L2985-2987; on_critical_failure not passed (STM L94 default None, stored L106); set_instrument_cache main.py L2989, STM L153-155; no mode branch in STM L86-151.
- P3-S002 FACT (what the constructor does): it stores its arguments (STM L100-106, L110, L116, L139), floors
  `max_modify_failures` at 1 (`max(1, ...)`, L107), creates `_tracked` (a dict) and `_lock` (a `threading.RLock`)
  (L122-123), leaves `_instrument_cache` None until set (L129), creates `_pending_modify` (dict), `_pending_lock` (a
  `threading.Lock`) and `_inflight_futures` (list) (L141-143) and, because `async_modify` is true, a
  `ThreadPoolExecutor(max_workers=2, thread_name_prefix="smart-tgt-modify")` (L144-147). It resolves the
  effect-telemetry counter "smart_tgt" (L120), which marks the name as constructed (core/effect_telemetry.py
  L102-114). Because `enabled` is truthy it registers `self._on_candle_close` with the candle store at construction
  (STM L150-151); `register_on_candle_close` appends the bound method under the store's lock unless an equal callable
  is already in the list (data/candle_store.py L197-201).
  Check (P3 CHECK A): CONFIRMED — STM L100-107, L110, L116, L120, L122-123, L129, L139-147, L150-151; EffectCounter/handle core/effect_telemetry.py L102-114; register_on_candle_close data/candle_store.py L197-201 (`fn not in` list; bound methods of one instance compare equal).
- P3-S003 FACT (the reconnect chain): main.py sets the live feed's reconnect callback to
  `lambda ts: (candle_store.mark_reconnect(ts), smart_tgt.on_reconnect(ts))` (main.py L2992-2994). The live feed
  calls it from `_on_reconnect` (data/live_feed.py L378-424) once per disconnect: the flag `_reconnect_notified` is
  set before the call (L411-414) and cleared only in `_on_connect` (L338); the call is outside any `try` in
  `_on_reconnect`. `_on_reconnect` is the KiteTicker `on_reconnect` handler (L522) of a ticker connected with
  `threaded=True` (L151). INTERPRETATION: the tuple's elements are evaluated left to right, so an exception in
  `mark_reconnect` prevents `on_reconnect`, and an exception from either leaves `_on_reconnect` for the third-party
  ticker library, whose handling is outside the repository (UNKNOWN / NOT ESTABLISHED). The thread is the KiteTicker
  library's callback thread (INTERPRETATION from `connect(threaded=True)`; its name is not in the repository).
  (lead: A01 C37, ledger L1-005)
  Check (P3 CHECK A): CONFIRMED — main.py L2992-2994; data/live_feed.py L378-424 (flag L411-414, call L413-414 outside any try), cleared at L338; handler L522; `connect(threaded=True)` L151. Labels right (third-party handling UNKNOWN).
- P3-S004 FACT (the OrderPlacer wiring): main.py passes `smart_tgt_manager=smart_tgt` and
  `smart_tgt_config=app_config.system.smart_tgt` to the OrderPlacer (main.py L3071-3072), which stores them (OP
  L620-621). The registration gate and call that use them are P1's (OP L2204-2240; P1-S028, P1-S029 as checked).
  Check (P3 CHECK A): CONFIRMED — main.py L3071-3072; OP L620-621; the gate and call OP L2204-2240 are P1's.
- P3-S005 FACT (start): main.py L3976 calls `smart_tgt.start()` after `signal_processor.start()` (L3974) and
  `entry_gate.start()` (L3975) and before `tgt_retry_manager.start()` (L3977), at main()'s body level with no `try`.
  An exception there leaves `main()` for the entry point, which logs CRITICAL "system_error" or "unexpected_error"
  and exits 1 or 2 (main.py L4285-4293). What `start()` does is P3-S017 to P3-S020. (The unguarded late start-up
  steps as such are A01's C15, ledger L1-003, P7's item: pointer only.)
  Check (P3 CHECK A): CONFIRMED — main.py L3974-3977 at main() body level; entry point L4285-4293 (TradingSystemError -> "system_error", exit 1; Exception -> "unexpected_error", exit 2).
- P3-S006 FACT (stop): `_shutdown` (def main.py L1599; parameter `smart_tgt` L1603) calls `smart_tgt.stop()` in a
  `try` whose `except Exception` logs ERROR "smart_tgt.stop error: %s" (main.py L1752-1755). It runs after
  `entry_gate.stop()` (L1747-1750) and before `tgt_retry_manager.stop()` (L1756-1760), `order_reconciler.stop()`
  (L1761-1764), the ENTRY-order cancels and `order_monitor.stop()` (L1767-1776), `live_feed.disconnect()`
  (L1787-1790) and `candle_store.stop()` (L1791-1794). main() calls `_shutdown(... smart_tgt=smart_tgt ...)` at
  main.py L4252-4277 (argument L4255) after `_shutdown_event.wait()` (L4249), so `stop()` runs on the main thread.
  What `stop()` does is P3-S021.
  Check (P3 CHECK A): CONFIRMED — main.py L1599, L1603; L1747-1764, L1767-1776, L1787-1794; call at L4252 (argument L4255) after `_shutdown_event.wait()` L4249.

### 1.2 BreakevenManager (BEM) and SlBreachMonitor (SBM): not constructed in non-test code

- P3-S007 FACT (BEM): git grep (D-07 exclusions) for "BreakevenManager" and "breakeven_manager" over the non-test
  tree finds the module itself; OP's constructor parameter and its uses (OP L577 default None, L622, the
  registration gate and call L2173-2199, the unregistration L2517-2526); a logger-name list
  (ops_dashboard/backend/services/system_logs.py L84); the effect-telemetry registry entry
  (config/expected_managers.yaml L335-338: `state: expected-absent`, reason "NEVER constructed — 0 refs in main.py
  (X6) ..."); a file-list entry (core/evidence_artefact_manifest.txt L63, a plain file list hashed by
  core/evidence_contract.py, docstring L265; it imports and constructs nothing); and two comments in orders/structure_exit_manager.py (L73, L649). main.py has no reference to either name
  (grep), and its OrderPlacer construction passes no `breakeven_manager` (main.py L3061-3087), so OP's reference
  stays None (OP L577, L622). No non-test code calls `register_on_candle_close` with BEM's `on_candle_close`: the
  non-test calls are STM L151 and L171, main.py L3944 (`_persist_candle`) and orders/structure_exit_manager.py L150.
  (lead: A10 AX-07, A09 PD-28)
  (corrected at check: P3 CHECK A, P3-S007)
  Check (P3 CHECK A): CORRECTED (minor) — The grep also finds core/evidence_artefact_manifest.txt L63, a plain file list hashed by core/evidence_contract.py (docstring L265); it imports and constructs nothing, so the conclusion stands (FACT). Every other reference checked: OP L577, L622, L2173-2199, L2517-2526 (the block ends at L2526, not L2525); ops_dashboard/backend/services/system_logs.py L84; config/expected_managers.yaml L335-338; orders/structure_exit_manager.py L73, L649 (comments); main.py has no reference and its OrderPlacer construction (L3061-3087) passes no `breakeven_manager`; non-test `register_on_candle_close` calls are STM L151, L171, main.py L3944, orders/structure_exit_manager.py L150.
  Draft wording:
  > - P3-S007 FACT (BEM): git grep (D-07 exclusions) for "BreakevenManager" and "breakeven_manager" over the non-test
  > tree finds the module itself; OP's constructor parameter and its uses (OP L577 default None, L622, the
  > registration gate and call L2173-2199, the unregistration L2517-2525); a logger-name list
  > (ops_dashboard/backend/services/system_logs.py L84); the effect-telemetry registry entry
  > (config/expected_managers.yaml L335-338: `state: expected-absent`, reason "NEVER constructed — 0 refs in main.py
  > (X6) ..."); and two comments in orders/structure_exit_manager.py (L73, L649). main.py has no reference to either name
  > (grep), and its OrderPlacer construction passes no `breakeven_manager` (main.py L3061-3087), so OP's reference
  > stays None (OP L577, L622). No non-test code calls `register_on_candle_close` with BEM's `on_candle_close`: the
  > non-test calls are STM L151 and L171, main.py L3944 (`_persist_candle`) and orders/structure_exit_manager.py L150.
  > (lead: A10 AX-07, A09 PD-28)
- P3-S008 FACT (SBM): the same grep for "SlBreachMonitor" and "sl_breach_monitor" finds, outside the module, only
  the registry entry (config/expected_managers.yaml L339-342: `class: orders.sl_breach_monitor`, `state:
  expected-absent`, reason "zero importers repo-wide (IA-P4-01b)"), a file-list entry
  (core/evidence_artefact_manifest.txt L78; not an importer) and documents. The live feed's tick callbacks
  registered in non-test code are main.py L2971 (`_tick_dispatcher`, which calls `candle_store.on_tick` and
  `shadow_tracker.on_tick`, main.py L2964-2969) and OP L3408 (`_on_ltp_tick_for_retry`, P2's); none reaches
  `SlBreachMonitor.on_tick` (SBM L82-100), and nothing calls `set_token_map` (SBM L69-70). (lead: A01 M-44, ledger
  L1-009)
  (corrected at check: P3 CHECK A, P3-S008)
  Check (P3 CHECK A): CORRECTED (minor) — As P3-S007: the grep also finds core/evidence_artefact_manifest.txt L78 (file list; not an importer). The rest is confirmed: config/expected_managers.yaml L339-342; live-feed callbacks main.py L2971 and OP L3408 only; dispatcher main.py L2964-2969; no call of SBM `on_tick` (SBM L82-100) or `set_token_map` (SBM L69-70; the only non-test `set_token_map` call is the candle store's, main.py L3946).
  Draft wording:
  > - P3-S008 FACT (SBM): the same grep for "SlBreachMonitor" and "sl_breach_monitor" finds, outside the module, only
  > the registry entry (config/expected_managers.yaml L339-342: `class: orders.sl_breach_monitor`, `state:
  > expected-absent`, reason "zero importers repo-wide (IA-P4-01b)") and documents. The live feed's tick callbacks
  > registered in non-test code are main.py L2971 (`_tick_dispatcher`, which calls `candle_store.on_tick` and
  > `shadow_tracker.on_tick`, main.py L2964-2969) and OP L3408 (`_on_ltp_tick_for_retry`, P2's); none reaches
  > `SlBreachMonitor.on_tick` (SBM L82-100), and nothing calls `set_token_map` (SBM L69-70). (lead: A01 M-44, ledger
  > L1-009)
- P3-S009 FACT (no dynamic route): outside tests, the only `importlib` / `__import__` uses are
  `__import__("datetime")` in signals/signal_processor.py L1745-1746 (recursive grep of *.py, D-07 exclusions);
  core/effect_telemetry.py loads the registry's names and states and compares them with the set of names that
  called `handle()` or `register_constructed()` (L102-121, L152-200); it imports no listed class. The registry's
  `class:` field is therefore text only.
  Check (P3 CHECK A): CONFIRMED — Recursive grep of *.py (D-07 exclusions): non-test hits only signals/signal_processor.py L1745-1746; core/effect_telemetry.py L102-121 compares names only.
- P3-S010 INTERPRETATION (reachability): on the committed wiring BEM and SBM are dormant code: neither is
  constructed, fed with candles or ticks, or given trades, so none of their logic (sections 3 and 4) runs; those
  sections record what the code would do, labelled as such. The KNOWN DEFECT test is not applied to their internals:
  every path in them fails condition (c) (reachable only through a construction that the committed wiring does not
  make and no documented option sets).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION correctly labelled. KNOWN DEFECT: (c) fails for every BEM and SBM path (no non-test construction; no documented option constructs them); (a), (b), (d) not reached.

### 1.3 What feeds SmartTgtManager trades and candles

- P3-S011 FACT (trade sources): a trade enters STM's `_tracked` only through `register_trade` (STM L237-300) or
  `start()`'s recovery from `smart_tgt_state` (STM L173-196). The only non-test caller of `register_trade` is OP
  L2222, behind the gate `fill_entry.order_protocol == "CO_PLUS_TGT"` and a wired manager and config (OP
  L2204-2208; P1-S028). The only non-test writer that inserts `smart_tgt_state` rows is
  `StateStore.insert_smart_tgt_state` (core/state_store.py L2238-2272), called only at STM L283 (git grep of *.py,
  *.sql and *.sh for "insert_smart_tgt_state" and "INSERT INTO smart_tgt_state", D-07 exclusions, non-test).
  (lead: A10 AS-01, AL-06)
  Check (P3 CHECK A): CONFIRMED — STM L237-300, L173-196; OP L2222 behind OP L2204-2208; core/state_store.py L2238-2272; grep of all non-test files for `insert_smart_tgt_state` and every INSERT/REPLACE form into `smart_tgt_state`: only STM L283 calls it (a docs text aside).
- P3-S012 INTERPRETATION (trades on the committed wiring): every entry's `order_protocol` is "LIMIT_TRIPLE" on the
  committed wiring (P1-S012 as checked; OP L961, L572), so `register_trade` is not reached and no code path writes a
  `smart_tgt_state` row; `start()` can then recover rows only if the production database already held some from an
  earlier configuration or version (UNKNOWN / NOT ESTABLISHED). The registry describes the manager as
  `expected-dormant`, reason "starved — protocol never assigned ... modify_order 0 ever" (config/expected_managers.yaml
  L184-190; intent source, not proof of runtime).
  Check (P3 CHECK A): CONFIRMED — OP L572 default "LIMIT_TRIPLE", L961; main.py L3061-3087 passes no `default_order_protocol`. Added check: the fill-map rehydration skips ENTRY legs (OP L818-820; FH-37, cited for this one fact), so a stored CO_PLUS_TGT trade cannot reach the registration gate after a restart either. Registry text config/expected_managers.yaml L184-190 is correctly treated as intent.
- P3-S013 FACT (candle source): the candle store's timer thread "candle-store-timer" (data/candle_store.py
  L110-118; `_timer_loop` L233-251) calls `_close_candles` (L253-368), which emits a real candle for each token that
  had ticks (`is_synthetic=False`, L327) and a synthetic flat candle (O=H=L=C=previous close, volume 0,
  `is_synthetic=True`, L331-347) for each mapped token that had no ticks but has history (L281-287); with no candle at
  all it returns (L349-351); otherwise it appends to the history and calls every registered callback outside the lock,
  each in its own `try` whose `except Exception` logs ERROR "CandleStore: callback raised" (L353-368). Ticks reach
  the store only from the live feed's `_tick_dispatcher` (main.py L2964-2971), for subscribed tokens. The live feed
  subscribes the tokens passed to `subscribe()` (data/live_feed.py L173-197) and re-subscribes that tracked set on
  connect (`_on_connect` L324-364, the call at L352); the only
  non-test caller of `subscribe()` outside the live feed is OP L3404, in `_add_to_exit_retry` (P2's; git grep of
  `.subscribe(` in *.py, D-07 exclusions, bus subscriptions set aside). In paper mode `connect()` returns before any
  WebSocket (data/live_feed.py L138-140): paper-only, not traced.
  Check (P3 CHECK A): CONFIRMED — data/candle_store.py L110-118, L233-251, L253-368 (real L314-329, synthetic L331-347 from L281-287, return L349-351, callbacks L353-368); live feed L173-197, L324-364 (L352); OP L3404 is the only non-test `subscribe` caller outside the live feed (bus subscriptions aside); paper return L138-140. Note: the "mapped" tokens are the store's `_token_map`, which main.py L3946 fills with the whole instrument cache's token map.
- P3-S014 INTERPRETATION (candles on the committed wiring): even a registered CO trade would receive
  `_on_candle_close` calls only for an instrument token that something had subscribed, and on the committed wiring
  that is only the exit-retry path of OP L3404; the subscription design is A05's (pointer, section 12). The OP comment
  at the registration call, "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" (OP L2221), names a fallback
  that STM does not contain: STM uses `instrument_token` only in the equality filter of `_on_candle_close` (STM
  L367-370), in `get_candles(token, ...)` on reconnect (L799, L804) and in the stored row (L268, L286, L184); a trade
  registered with token 0 matches only candles whose token is 0 (FACT for the uses; INTERPRETATION for the
  consequence).
  (corrected at check: P3 CHECK A, P3-S014)
  Check (P3 CHECK A): CORRECTED (line) — The OP comment "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" is on OP L2221 (`token = 0  # ...`), not L2220 (the `except Exception:` line). STM's uses of `instrument_token` are as stated (L367-370, L799, L804, L268, L286, L184). Labels right.
  Draft wording:
  > - P3-S014 INTERPRETATION (candles on the committed wiring): even a registered CO trade would receive
  > `_on_candle_close` calls only for an instrument token that something had subscribed, and on the committed wiring
  > that is only the exit-retry path of OP L3404; the subscription design is A05's (pointer, section 12). The OP comment
  > at the registration call, "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" (OP L2220), names a fallback
  > that STM does not contain: STM uses `instrument_token` only in the equality filter of `_on_candle_close` (STM
  > L367-370), in `get_candles(token, ...)` on reconnect (L799, L804) and in the stored row (L268, L286, L184); a trade
  > registered with token 0 matches only candles whose token is 0 (FACT for the uses; INTERPRETATION for the
  > consequence).
- P3-S015 FACT (intent sources on the wiring of BEM and SBM; ledger L1-068): BEM's usage text says "candle_store
  fires: mgr.on_candle_close(candle)" (BEM L68) and BM5 "Driven by candle close" (L16); SBM's module docstring says
  "Wired into the tick dispatcher in main.py alongside candle_store / shadow_tracker" and "Receives tick dict"
  (SBM L13-14). BEM's own `_get_sl_broker_order_id` docstring says "LATENT: main.py never constructs a
  BreakevenManager, so order_placer's reference is always None and register_trade() is never called" (BEM L394-396),
  and the registry marks both `expected-absent` (P3-S007, P3-S008). The code agrees with BEM L394-396 and with the
  registry, not with BEM L68 or SBM L13-14 (P3-S007, P3-S008). Comments and docstrings are intent sources only.
  Check (P3 CHECK A): CONFIRMED — BEM L16, L68; SBM L13-14; BEM L394-396; registry entries as in P3-S007/P3-S008.

## 2. SmartTgtManager: state, start-up recovery, registration, trailing, the CO stop modification, reconnect, alerts

Scope note: everything in this section is what STM's code does; on the committed wiring no trade reaches
`register_trade` (P3-S012), so the trade-level paths below run only for trades recovered from `smart_tgt_state`
(P3-S017) or registered under another wiring. Labels follow that: FACT for the code text, INTERPRETATION for
consequences, UNKNOWN / NOT ESTABLISHED for runtime.

### 2.1 State and lifecycle

- P3-S016 FACT (state held): `_tracked` maps a trade_id to a dict with the keys trade_id, symbol, instrument_token,
  direction, entry_price, initial_sl, current_sl, qty, trigger_pct, step_pct, best_price, trail_count,
  last_trail_ts and consecutive_failures (STM L265-280; the same keys at recovery, L181-196). Other state: `_enabled`
  (L105), `_pending_modify` (trade_id -> newest target SL, L141), `_inflight_futures` (L143). `qty` and `initial_sl`
  are stored (L271-273, L187-189, L289-291) and the stored keys are read by no STM logic (grep of STM): `qty`'s only
  uses are the stored values (L273, L189, L291), and the INFO text (L296-300) does not contain it; `initial_sl` also
  seeds `current_sl` (L272, L290) and appears in the INFO text (L298). The `smart_tgt_state` row (core/schema.sql L713-730) holds the same fields except consecutive_failures,
  plus `registered_at`; `trade_id` is its PRIMARY KEY and references trades(trade_id) (L714, L729).
  (corrected at check: P3 CHECK A, P3-S016)
  Check (P3 CHECK A): CORRECTED (minor) — Keys and state confirmed (STM L265-280, L181-196, L105, L141, L143; core/schema.sql L713-730, PK L714, FK L729). Correction: the INFO text L298 contains `initial_sl` but not `qty` (L296-300); `qty`'s only uses are the stored values (L273, L189, L291). `initial_sl` also seeds `current_sl` at L272 and L290; the stored `initial_sl` key is read by nothing (FACT).
  Draft wording:
  > - P3-S016 FACT (state held): `_tracked` maps a trade_id to a dict with the keys trade_id, symbol, instrument_token,
  > direction, entry_price, initial_sl, current_sl, qty, trigger_pct, step_pct, best_price, trail_count,
  > last_trail_ts and consecutive_failures (STM L265-280; the same keys at recovery, L181-196). Other state: `_enabled`
  > (L105), `_pending_modify` (trade_id -> newest target SL, L141), `_inflight_futures` (L143). `qty` and `initial_sl`
  > are stored (L271-273, L187-189, L289-291) and read by no STM logic (grep of STM: their only other use is the INFO
  > text, L298). The `smart_tgt_state` row (core/schema.sql L713-730) holds the same fields except consecutive_failures,
  > plus `registered_at`; `trade_id` is its PRIMARY KEY and references trades(trade_id) (L714, L729).
- P3-S017 FACT (start(), recovery): `start()` returns at once if `_enabled` is false (STM L167-168; never on the
  committed wiring, P3-S001). It re-registers the candle callback (L171), reads every row with
  `get_all_smart_tgt_states()` (L173), which is `SELECT * FROM smart_tgt_state` with no predicate, no ORDER BY and no
  join to `trades` (core/state_store.py L2304-2306), and under `_lock` adds each row whose trade_id is not already
  tracked (L175-196), converting entry_price, initial_sl, current_sl, trigger_pct and step_pct with `float()`, qty and
  trail_count with `int()`, best_price with `float()` unless NULL, and setting consecutive_failures to 0 (L181-196). It
  logs INFO "recovered N trade(s)" when rows exist (L198-201), then calls `_startup_ltp_check` for every row read,
  including rows that were already tracked (L203-204). Thread: the main thread (P3-S005).
  Check (P3 CHECK A): CONFIRMED — STM L167-168, L171, L173, L175-196, L198-201, L203-204; core/state_store.py L2304-2306.
- P3-S018 FACT and INTERPRETATION (what recovery does not check): no test of the trade's status in `trades`, of the
  CO order's state, of `direction`, or of the stored values (L161-204); neither the store read (L173) nor the
  conversions (L186-193) are wrapped. INTERPRETATION: a row left behind for a trade that has since closed (for
  example after an unregistration whose DELETE failed, P3-S025) is recovered and processed like an open trade; and an
  exception from the read or a conversion leaves `start()` and then `main()` (main.py L3976 unguarded, P3-S005).
  (corrected at E4: Round 4 record, section 5, H-2)
  Check (P3 CHECK A): CONFIRMED — STM L161-204 (no status, order-state, direction or value test; L173 and L186-193 unwrapped). INTERPRETATION labelled correctly.
  Resolution (Round 4 record, section 5, H-2): the citation for the failed-DELETE case is P3-S025, not P3-S026 (the
  P3 checker's own P3-M01 cites P3-S025 for it); correction added for assembly. Cosmetic.
  Draft wording:
  > - P3-S018 FACT and INTERPRETATION (what recovery does not check): no test of the trade's status in `trades`, of the
  > CO order's state, of `direction`, or of the stored values (L161-204); neither the store read (L173) nor the
  > conversions (L186-193) are wrapped. INTERPRETATION: a row left behind for a trade that has since closed (for
  > example after an unregistration whose DELETE failed, P3-S026) is recovered and processed like an open trade; and an
  > exception from the read or a conversion leaves `start()` and then `main()` (main.py L3976 unguarded, P3-S005).

### 2.2 Start-up LTP check (ST8)

- P3-S019 FACT (`_startup_ltp_check`, STM L834-896): with no `quote_fn` it logs WARNING and returns (L839-844;
  main.py passes `broker_adapter.get_quote`, main.py L2978). Under `_lock` it reads symbol, current_sl and direction,
  returning if the trade is no longer tracked (L846-852). In a `try` it calls `self._quote_fn([symbol])`, takes
  `quotes.get(symbol)` (None -> WARNING "no quote for ... on startup LTP check", return) and `ltp =
  float(quote.last_price)`; any exception -> WARNING "startup LTP fetch failed", return (L854-867). `wrong_side` is
  `direction == "LONG" and ltp <= current_sl` or `direction == "SHORT" and ltp >= current_sl` (L870-873). Wrong side
  -> CRITICAL "... LTP=... is past current_sl=... on wrong side; flagging for reconciler review -- NOT modifying CO"
  (L875-880) and, if set, `on_critical_failure(trade_id, text)` with its exception logged ERROR (L881-891); otherwise
  INFO "startup check OK ... resuming trail" (L892-896).
  Check (P3 CHECK A): CONFIRMED — STM L839-844, L846-852, L854-867, L870-873, L875-880, L881-891, L892-896; main.py L2978.
- P3-S020 FACT (what follows the check): the method writes nothing and keeps the trade in `_tracked` in every
  outcome: no flag, no database write, no unregistration, no order action, no notifier (L834-896); "flagging for
  reconciler review" names no mechanism in the code. With `on_critical_failure` None on the committed wiring
  (P3-S001), a wrong-side finding ends in the CRITICAL log line; no handler turns log lines into alerts (core/logger.py
  L33, L431-452; lead: P1-S085 as checked).
  Check (P3 CHECK A): CONFIRMED — STM L834-896 writes nothing. Checked the alert claim: in-process log handlers are file and stdout only (core/logger.py L441-452; the only other `addHandler` in non-test code is scripts/alert_watcher.py L479, for its own log); scripts/alert_watcher.py relays sentinel files written by alerts/critical.py (L7, L62-66), not log lines. The reconciler docstring "alert_watcher relays to Telegram" (orders/order_reconciler.py L4088-4089) is an intent text that the code does not bear out.
- P3-S021 FACT and INTERPRETATION (L1-040, the 0.0 price): `get_quote` builds `last_price=float(data.get("last_price",
  0.0))` (broker/zerodha_adapter.py, hereafter ZA, L1787), omits a symbol that the broker's answer lacks (ZA
  L1773-1798), and takes its "quote" rate-limit token outside its `try` (ZA L1757); broker errors are translated and
  raised (ZA L1761-1766). The check has no test for a zero or negative LTP (L862-873). INTERPRETATION: a 0.0 price
  makes a LONG trade "wrong side" (0.0 <= current_sl) and yields the CRITICAL line; for a SHORT trade 0.0 >= current_sl
  is false, so the check logs "startup check OK ... resuming trail"; a symbol missing from the answer yields a WARNING
  and no check; every exception from `get_quote`, including BrokerRateLimitError and RateLimitAbortedError, is caught by
  the `except Exception` at L863. In no case does the outcome change what the manager does next (P3-S020).
  Check (P3 CHECK A): CONFIRMED — ZA L1757 (acquire outside the try), L1761-1766, L1773-1798, L1787; STM L862-873, L863. INTERPRETATION labelled correctly.

### 2.3 Registration, unregistration, stop and disable

- P3-S022 FACT (`register_trade`, L237-300): parameters trade_id, symbol, instrument_token, direction, entry_price,
  initial_sl, qty, trigger_pct, step_pct (L237-248). `_enabled` false -> DEBUG "disabled; ... ignored" and return
  (L254-258). Under `_lock`: a trade already tracked -> `ValueError("... already registered ...")` (L260-264);
  otherwise the dict of P3-S016 with current_sl = initial_sl, best_price None, trail_count 0 and consecutive_failures 0
  (L265-280). After the lock: `insert_smart_tgt_state(...)` with `registered_at=now_ist_iso()` (L282-295): one INSERT
  of 14 columns inside `BEGIN IMMEDIATE ... COMMIT`, rolled back and re-raised on any exception (core/state_store.py
  L2238-2272, L505-543); then INFO (L296-300). No validation of direction, prices, qty, token, trigger_pct or step_pct
  (L237-300), and no protocol parameter: STM itself has no CO-only test; the CO restriction is OP's gate (OP L2204-2208)
  and the CO-row lookup in `_modify_co_sl` (P3-S036). The only non-test caller is OP L2222 (P3-S011), which passes
  `fill_entry.direction` ("LONG" or "SHORT", set at OP L964 and stored at OP L1597) and the config's trigger_pct and
  step_pct (OP L2230-2231). (lead: A10 AL-06)
  Check (P3 CHECK A): CONFIRMED — STM L237-300 (L254-258, L260-264, L265-280, L282-295, L296-300); core/state_store.py L2238-2272 (14 columns), L505-543; OP L964, L1597, L2230-2231.
- P3-S023 INTERPRETATION (L1-026 Q-12, registration): the trade enters memory before the INSERT, and the INSERT is not
  wrapped (L282-295). If it raises (an existing row with the same PRIMARY KEY, a foreign-key failure under `PRAGMA
  foreign_keys = ON`, core/state_store.py L110, or a lock timeout, timeout=30 at L236), the exception leaves
  `register_trade` with the trade still in `_tracked`; OP's caller logs CRITICAL "order_placer.smart_tgt_register_failed"
  and does not re-raise (OP L2233-2240; P1-S029). The trade is then trailed from memory without a row, so a restart does
  not recover it and the reconciler's reader of the table does not see it; a second `register_trade` for it raises
  ValueError.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION. core/state_store.py L110 (`PRAGMA foreign_keys = ON`), L236; OP L2233-2240; the reconciler's reader is check8 (orders/order_reconciler.py L4104).
- P3-S024 FACT (`unregister_trade`, L302-318): `_enabled` false -> return False with no memory or database change
  (L308-309); under `_lock`: untracked -> False (L311-313); else `del self._tracked[trade_id]` (L314); after the lock,
  `delete_smart_tgt_state(trade_id)` (L316): `DELETE FROM smart_tgt_state WHERE trade_id = ?` in a transaction
  (core/state_store.py L2296-2302), not wrapped; INFO and return True (L317-318). It does not touch `_pending_modify`.
  Callers: STM's terminal-error path (L679, P3-S039) and OP's exit-fill handler (OP L2509, inside a `try` that logs
  ERROR "order_placer.smart_tgt_unregister_failed", OP L2508-2515; P4's), which first copies
  `smart_tgt_state.trail_count` into `trades.sl_trail_count` by direct SQL (OP L2488-2506; P4's).
  Check (P3 CHECK A): CONFIRMED — STM L308-309, L311-314, L316-318; core/state_store.py L2296-2302; OP L2488-2515 (the trail-count copy failure is logged at DEBUG, OP L2503-2506).
- P3-S025 INTERPRETATION (L1-026 Q-12, unregistration): memory changes before the unwrapped DELETE; if the DELETE
  raises, the trade is gone from memory but its row stays, and the next `start()` recovers it with no status check
  (P3-S018). A target already queued in `_pending_modify` is not cleared; when its worker runs, `_modify_co_sl` first
  reads the CO row, then finds the trade untracked and returns before any broker call (L548-566), or, if no CO row
  exists, logs ERROR "no CO entry order" without counting (L549-558).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; STM L548-566 (ERROR at L554-557 with no count when untracked).
- P3-S026 FACT (`stop()`, L206-226): unregisters the candle callback (L215; a no-op if absent, data/candle_store.py
  L203-209); if an executor exists, waits up to 5.0 s for the futures in `_inflight_futures` (`_flush_inflight`,
  L480-492, `concurrent.futures.wait(..., timeout=...)`), then `shutdown(wait=False, cancel_futures=True)` in a `try`
  whose `except Exception: pass` swallows any error (L216-221); clears `_tracked` (L222-223) and `_pending_modify`
  (L224-225); logs INFO "SmartTgtManager stopped" (L226). It writes nothing to `smart_tgt_state` (docstring L209; no
  store call) and does not change `_enabled`. Thread: the main thread (P3-S006).
  Check (P3 CHECK A): CONFIRMED — STM L206-226 (L215, L216-221, L222-225, L226), L480-492; data/candle_store.py L203-209.
- P3-S027 INTERPRETATION (stop with work in flight): a modify still running after the 5 s wait continues on its worker
  thread; on success it finds the trade untracked and returns before the database update (L619-622), so the broker can
  hold a newer trigger than `smart_tgt_state`; queued tasks are cancelled; and a callback the candle store had already
  snapshotted (data/candle_store.py L360) can still run once after `stop()`, finding `_tracked` empty.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION (stdlib executor semantics); STM L619-622; data/candle_store.py L360.
- P3-S028 FACT (`disable()`, `tracked_trade_ids()`, `size()`): `disable()` sets `_enabled = False` under `_lock`
  (L228-231); `tracked_trade_ids()` and `size()` return a snapshot list and a count under `_lock` (L320-328). No
  non-test code calls any of the three (git grep of *.py, D-07 exclusions, for the method names as attributes and as
  strings). With `_enabled` false, `register_trade`, `unregister_trade`, `on_reconnect`, `_on_candle_close` and
  `start()` return early (L254, L308, L340, L363, L167), while `_process_candle`, `_drain_modify` and `_modify_co_sl`
  do not test the flag (L379-478, L536-697). INTERPRETATION (L1-004): the gates inside STM that decide whether a trade
  is trailed are `_enabled` (fixed True by main.py, P3-S001; `disable()` unreachable), the duplicate test in
  `register_trade`, the guards of `_compute_target_sl` (P3-S031) and of `_modify_co_sl` (P3-S036); of these only the
  last two act on a tracked trade, and STM has no CO-only check or `smart_tgt.enabled` read of its own (P3-S022;
  section 7).
  Check (P3 CHECK A): CONFIRMED — STM L228-231, L320-328; grep of all non-test *.py for `.disable(`, `tracked_trade_ids`, `.size()` and the names as strings: only the definitions. Early returns L167, L254, L308, L340, L363; no flag test in L379-478, L536-697. INTERPRETATION fair; the instrument-token selection of `_on_candle_close` (L366-370) is a further gate on which trades are processed (listed in the draft's L1-004 answer).
- P3-S029 FACT and INTERPRETATION (L1-031 U-06; the EOD delete): scripts/eod_cleanup.py step 3 runs `DELETE FROM
  smart_tgt_state WHERE trade_id NOT IN (SELECT trade_id FROM trades WHERE status IN ('OPEN', 'PARTIAL'))`
  (scripts/eod_cleanup.py L172-188, the DELETE at L185); the committed cron entry runs the script at 15:50 on weekdays
  (deploy/cron/trading-system.cron L99-100; schedule quoted, path not reproduced). STM relies on the rows only for
  restart recovery (P3-S017). INTERPRETATION: a running STM is not affected in memory: the trade stays tracked and
  trailing continues; a later successful trail's UPDATE matches no row and writes nothing (WHERE trade_id = ? only, no
  rowcount check, core/state_store.py L2283-2294), and a later unregistration deletes nothing; after a restart the
  trade is not recovered, so its trail stops while the cover order's stop stays at the broker at its last trigger.
  Which non-terminal statuses the predicate removes is A03 U-06's and A12's subject (the rule is A12's).
  Check (P3 CHECK A): CONFIRMED — scripts/eod_cleanup.py L91-93, L172-189 (DELETE L185; the dry-run branch L175-181 only counts); deploy/cron/trading-system.cron L99-100 (15:50, Mon-Fri); core/state_store.py L2283-2294. INTERPRETATION labelled.

### 2.4 Trailing (C12): candle callback, best price and the target SL

- P3-S030 FACT (`_on_candle_close` L358-373 and `_process_candle` L379-423): `_on_candle_close` returns if `_enabled`
  is false (L363-364), collects under `_lock` the tracked trades whose `instrument_token` equals the candle's
  (L366-370) and calls `_process_candle` for each outside the lock, with no `try` (L372-373). `_process_candle`, under
  `_lock` (L387-415): returns if the trade is untracked (L388-390); runs the volume branch `if
  self._volume_dependent_trails and hasattr(candle, 'volume') and candle.volume > 0: pass` (L397-402), which does
  nothing; takes `candle.high` for "LONG" and `candle.low` for any other direction (L405-406); sets best_price to it
  when None, else to the max (LONG) or min (other) of the two (L408-413); computes `target_sl =
  self._compute_target_sl(info)` (L415). Outside the lock, a non-None target goes to `_submit_modify` when
  `async_modify` is on and an executor exists (the committed wiring, main.py L2982), else to `_modify_co_sl`
  synchronously (L417-423). It reads no other candle field (`is_synthetic`, `ts`, `close`, `symbol` are unread).
  Thread: candle-store-timer (P3-S013). An exception escaping `_process_candle` ends the loop for the remaining trades
  of that candle and is logged by the candle store as ERROR "CandleStore: callback raised" (data/candle_store.py
  L365-368); the `with` statement releases `_lock`.
  Check (P3 CHECK A): CONFIRMED — STM L358-373, L379-423 (L387-415, L397-402, L405-413, L415, L417-423); data/candle_store.py L365-368.
- P3-S031 FACT (`_compute_target_sl` L494-530): returns None when best_price is None (L500-502), when `entry_price ==
  0.0` (L504-506), when `distance_pct < trigger_pct` with `distance_pct = abs(best_price - entry_price) / entry_price`
  (L508-512), or when `step_pct <= 0.0` (L514-516); otherwise `steps_count = int((distance_pct - trigger_pct) /
  step_pct)` (L518); for "LONG" `new_sl = entry_price * (1.0 + trigger_pct + steps_count * step_pct)`, None if `new_sl
  <= current_sl` (L521-524); for any other direction `new_sl = entry_price * (1.0 - trigger_pct - steps_count *
  step_pct)`, None if `new_sl >= current_sl` (L525-528); returns new_sl (L530). It calls no A09 helper: the formula is
  STM's own, as the docstring's ST4 states it (L17-20). trigger_pct and step_pct are fractions of the entry price (the
  config validator requires 0 < v < 1, core/config_loader.py L1693-1701; comments L1688-1689).
  Check (P3 CHECK A): CONFIRMED — STM L494-530; ST4 L17-20; core/config_loader.py L1693-1701 (comments L1688-1689).
- P3-S032 INTERPRETATION (where a trailed SL lands): for a distance d at or above trigger, trigger + steps x step <= d
  < trigger + (steps + 1) x step in real arithmetic; the code computes in binary floats and truncates with `int()` (STM
  L508, L518), so at an exact step multiple the step count can come out one short (Python float semantics: entry
  100.0, best 100.8 gives distance_pct 0.007999999999999972 and steps 0, so the LONG target is 100.5, not 100.8). A
  LONG trail therefore puts the SL in [best - step x entry, best]: at most one step below the highest high since
  registration, and not always equal to it when d is an exact step multiple (at d = trigger the SL is the trigger
  level the candle's high touched); SHORT symmetrically within one step above the lowest low. Nothing compares
  the new SL with the candle's close or with an LTP (L494-530, L536-600). So when a candle closes more than one step
  below its high, a LONG trail asks for a trigger above that close (SHORT: below it). What the broker does with such a
  trigger is UNKNOWN / NOT ESTABLISHED (broker evidence; A04).
  (corrected at check: P3 CHECK A, P3-S032)
  Check (P3 CHECK A): CORRECTED (minor) — INTERPRETATION confirmed in real arithmetic, and no comparison with a close or LTP exists in L494-530 or L536-600; broker treatment UNKNOWN, correctly labelled. Correction: the code computes in binary floats and truncates with `int()` (STM L508, L518), so at an exact step multiple the step count can come out one short (Python float semantics: entry 100.0, best 100.8 gives distance_pct 0.007999999999999972 and steps 0, so the LONG target is 100.5, not 100.8). The SL therefore lies in [best - step x entry, best], and "equal to it when d is an exact step multiple" does not always hold (INTERPRETATION).
  Resolution (Round 4 record, section 2): UPHELD (Claude re-ran the arithmetic); the record merges the point with MISSED
  P3-M02 (same point); P3-M02 is carried under its own ID in section 8.5 with a cross-reference here (BRIEF_ASSEMBLY
  section 3, rule 2).
  Draft wording:
  > - P3-S032 INTERPRETATION (where a trailed SL lands): for a distance d at or above trigger, trigger + steps x step <= d
  > < trigger + (steps + 1) x step, so a LONG trail puts the SL in (best - step x entry, best]: at most one step below the
  > highest high since registration, and equal to it when d is an exact step multiple (at d = trigger the SL is the
  > trigger level the candle's high touched); SHORT symmetrically within one step above the lowest low. Nothing compares
  > the new SL with the candle's close or with an LTP (L494-530, L536-600). So when a candle closes more than one step
  > below its high, a LONG trail asks for a trigger above that close (SHORT: below it). What the broker does with such a
  > trigger is UNKNOWN / NOT ESTABLISHED (broker evidence; A04).
- P3-S033 INTERPRETATION (adverse moves): `distance_pct` is an absolute value (L508), so it also grows when price moves
  against the trade. For a LONG trade whose highest high since registration is at least trigger_pct below entry
  (price fell after the fill and stayed there), the function returns entry x (1 + trigger + steps x step), above entry
  and above every high seen; SHORT symmetrically (a lowest low at least trigger_pct above entry yields an SL below
  entry). It is submitted only if it passes the existing ratchet comparison with current_sl (L521-528) and still
  passes after tick rounding (L570-574); with current_sl on the ordinary protective side of entry, it passes the
  comparison. The docstring (ST4, L17-20) states no sign, and the committed yaml comment says "arm trailing once
  price moves this fraction toward target" (config/system_config.yaml L643): intent sources for the AUDIT. Reachable
  only with a tracked trade (P3-S012), so the KNOWN DEFECT test fails at (c).
  (binding correction BC-01, binding record Rev 1)
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION. Formula L508 with abs(); guards before (L500-506, L511-516) and after (L521-528; `_modify_co_sl` L570-574) compare only with current_sl, which an above-entry LONG target always beats; direction handling L405-413, L519-528. KNOWN DEFECT conditions: (a) holds (the arming comparison L508-512); (b) holds (by arithmetic the case always yields a stop above entry, LONG; below entry, SHORT); (c) fails (needs a tracked trade; the committed wiring registers none, P3-S012, and no documented option selects CO_PLUS_TGT); (d) not established (ST4, STM L17-20, states `dist` with no sign and "Only advance SL", which the outcome satisfies; only config/system_config.yaml L643 says "toward target"). Label INTERPRETATION is the one the evidence supports. See section D, point 1.
  Resolution (Round 4 record, section 4; binding record Rev 1, sections 1 and 3 (N-2)): the check did not change
  the statement, so no checker correction conflicts with the binding record; BC-01 is applied in the record's
  Revision 1 wording: the clause ", and, being above the initial SL, it is sent on" is deleted and the N-2 sentence
  ("It is submitted only if ...") is inserted after "(... yields an SL below entry)."; the label stays INTERPRETATION.
  Draft wording:
  > - P3-S033 INTERPRETATION (adverse moves): `distance_pct` is an absolute value (L508), so it also grows when price moves
  > against the trade. For a LONG trade whose highest high since registration is at least trigger_pct below entry
  > (price fell after the fill and stayed there), the function returns entry x (1 + trigger + steps x step), above entry
  > and above every high seen, and, being above the initial SL, it is sent on; SHORT symmetrically (a lowest low at least
  > trigger_pct above entry yields an SL below entry). The docstring (ST4, L17-20) states no sign, and the committed
  > yaml comment says "arm trailing once price moves this fraction toward target" (config/system_config.yaml L643): intent
  > sources for the AUDIT. Reachable only with a tracked trade (P3-S012), so the KNOWN DEFECT test fails at (c).
- P3-S034 INTERPRETATION (L1-058 CA-01, L1-059 CA-05; volume and synthetic candles): no decision reads
  `candle.volume`: the only read is in the empty branch (P3-S030), and `volume_dependent_trails` is false at the
  committed value (config/system_config.yaml L645). Synthetic candles are not distinguished (no read of `is_synthetic`);
  their high and low equal the previous close (P3-S013), which a candle already processed for the trade cannot exceed
  (LONG) or undercut (SHORT), so a synthetic candle changes best_price only while best_price is None (right after
  registration or recovery with a NULL best_price), and then the previous close can drive a trail; a reconnect
  recompute finds no candles only for a token with no history (data/candle_store.py L211-217), and synthetic candles
  are made only for tokens with history (L281-287), so after such a recompute the next candle for that token is a
  real one (P3-S045). The intent texts "Currently CandleData.volume is always 0 (LF11)" (STM
  L109, L384-385) are not what the store does now: it sums each tick's volume argument into the candle
  (data/candle_store.py L33, L48, L63, L190, L324; main.py L2967-2968 passes `int(t.get("volume") or 0)`; A05 CA-01's
  subject).
  (corrected at check: P3 CHECK A, P3-S034)
  (corrected at E4: Round 4 record, section 2; marker added at final check, F-03)
  Check (P3 CHECK A): CORRECTED (minor) — Facts confirmed (STM L109, L384-385, L397-402; config/system_config.yaml L645; data/candle_store.py L33, L48, L63, L190, L324; main.py L2967-2968). Correction to the parenthesis: "after a reconnect recompute that found no candles" cannot lead to a synthetic candle setting best_price: the recompute finds no candles only when the token has no history (data/candle_store.py L211-217), and a synthetic candle is made only for a token with history (L284-287), so the next candle for that token is a real one (INTERPRETATION). The registration and recovery cases stand.
  Resolution (Round 4 record, section 2): UPHELD; the record gives the synthetic-candle lines as data/candle_store.py
  L281-287 (the check: L284-287); the record's lines are used.
  Draft wording:
  > - P3-S034 INTERPRETATION (L1-058 CA-01, L1-059 CA-05; volume and synthetic candles): no decision reads
  > `candle.volume`: the only read is in the empty branch (P3-S030), and `volume_dependent_trails` is false at the
  > committed value (config/system_config.yaml L645). Synthetic candles are not distinguished (no read of `is_synthetic`);
  > their high and low equal the previous close (P3-S013), which a candle already processed for the trade cannot exceed
  > (LONG) or undercut (SHORT), so a synthetic candle changes best_price only while best_price is None (right after
  > registration or recovery with a NULL best_price, or after a reconnect recompute that found no candles, P3-S045), and
  > then the previous close can drive a trail. The intent texts "Currently CandleData.volume is always 0 (LF11)" (STM
  > L109, L384-385) are not what the store does now: it sums each tick's volume argument into the candle
  > (data/candle_store.py L33, L48, L63, L190, L324; main.py L2967-2968 passes `int(t.get("volume") or 0)`; A05 CA-01's
  > subject).
- P3-S035 INTERPRETATION (C11 in the trail; invalid values): the trail tests only None best_price, a zero entry and a
  non-positive step (L500-516); there is no NaN, infinity or negative test. A NaN entry_price passes `== 0.0`, makes
  `distance_pct` NaN, `NaN < trigger_pct` is false, and `int(NaN)` at L518 raises ValueError inside `_process_candle`'s
  `with self._lock` (P3-S030 handler); a NaN high or low from a candle sets best_price to NaN while it is None, after
  which `max(NaN, x)` keeps NaN and every later candle raises at L518. Where such values could come from is outside STM
  (OP's fill price; A05's ticks).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION (float semantics: `max(nan, x)` returns nan; `int(nan)` raises ValueError); STM L408-413, L500-518.

### 2.5 The cover order's stop modification (`_modify_co_sl`, ST5) and FH-38's cited CO entry

- P3-S036 FACT (order of operations, L536-697): (1) `co_row = self._state_store.get_co_entry_order_for_trade(trade_id)`
  (L548): `SELECT * FROM orders WHERE trade_id = ? AND leg = 'ENTRY' AND variety = 'co' LIMIT 1`, no status
  predicate, no ORDER BY (core/state_store.py L2216-2236); not wrapped. None -> under `_lock` consecutive_failures + 1
  if tracked, ERROR "no CO entry order for ...; cannot trail SL to ...", return, with no `_maybe_fire_critical` call
  (L549-558). (2) `co_order_id = co_row["order_id"]` (L560). (3) Under `_lock`: return if untracked; read symbol,
  direction, current_sl (L563-569). (4) `new_sl = self._round_sl_to_tick(symbol, new_sl, direction)` (L570); return
  silently if the rounded LONG value is <= current_sl or, for `direction == "SHORT"` (L573), the rounded value
  is >= current_sl (L571-574); a direction other than "LONG" or "SHORT" is rounded up (L756-757; rounding treats every
  non-LONG value as SHORT, L754-757) and passes neither L571 nor L573, so no advance test applies to it after rounding
  (`_compute_target_sl` treats it as SHORT, L525-528). (5) With a rate limiter: `self._rl.acquire("order")` in a `try`; any exception -> WARNING "rate limiter
  acquire raised ... skipping trail" and return, uncounted (L581-589). (6) `self._fx_modify.inc()` (an integer
  increment that cannot raise, core/effect_telemetry.py L84-87), then `self._adapter.modify_order(
  broker_order_id=co_order_id, trigger_price=new_sl, symbol=symbol)` outside `_lock` (L592-600). (7) Exception ->
  ERROR with traceback; under `_lock` failure count + 1 (return if untracked); `_maybe_fire_critical` (L601-615).
  (8) `result.success` -> P3-S040. (9) Otherwise -> P3-S039. The CO-row lookup is the only CO test in STM: a trade
  without such a row is never modified, and its counter rises without a CRITICAL from this path.
  (corrected at check: P3 CHECK A, P3-S036)
  (corrected at E4: Round 4 record, section 2; marker added at final check, F-03)
  Check (P3 CHECK A): CORRECTED (minor) — Step (4): the second test is `direction == "SHORT"` (STM L573), not "another direction"; a direction other than "LONG" or "SHORT" is rounded up (L756-757) and passes neither L571 nor L573, so no advance test applies to it after rounding (FACT; `_compute_target_sl` treats it as SHORT, L525-528). Steps (1)-(3), (5)-(9) confirmed: core/state_store.py L2216-2236; STM L548-560, L563-569, L581-589, L592-600 (`inc()` is inside the try, L595; core/effect_telemetry.py L84-87), L601-615.
  Resolution (Round 4 record, section 2): UPHELD; the record adds that rounding treats every non-LONG value as SHORT
  (STM L754-757).
  Draft wording:
  > - P3-S036 FACT (order of operations, L536-697): (1) `co_row = self._state_store.get_co_entry_order_for_trade(trade_id)`
  > (L548): `SELECT * FROM orders WHERE trade_id = ? AND leg = 'ENTRY' AND variety = 'co' LIMIT 1`, no status
  > predicate, no ORDER BY (core/state_store.py L2216-2236); not wrapped. None -> under `_lock` consecutive_failures + 1
  > if tracked, ERROR "no CO entry order for ...; cannot trail SL to ...", return, with no `_maybe_fire_critical` call
  > (L549-558). (2) `co_order_id = co_row["order_id"]` (L560). (3) Under `_lock`: return if untracked; read symbol,
  > direction, current_sl (L563-569). (4) `new_sl = self._round_sl_to_tick(symbol, new_sl, direction)` (L570); return
  > silently if the rounded LONG value is <= current_sl or the rounded value for another direction is >= current_sl
  > (L571-574). (5) With a rate limiter: `self._rl.acquire("order")` in a `try`; any exception -> WARNING "rate limiter
  > acquire raised ... skipping trail" and return, uncounted (L581-589). (6) `self._fx_modify.inc()` (an integer
  > increment that cannot raise, core/effect_telemetry.py L84-87), then `self._adapter.modify_order(
  > broker_order_id=co_order_id, trigger_price=new_sl, symbol=symbol)` outside `_lock` (L592-600). (7) Exception ->
  > ERROR with traceback; under `_lock` failure count + 1 (return if untracked); `_maybe_fire_critical` (L601-615).
  > (8) `result.success` -> P3-S040. (9) Otherwise -> P3-S039. The CO-row lookup is the only CO test in STM: a trade
  > without such a row is never modified, and its counter rises without a CRITICAL from this path.
- P3-S037 FACT (what is sent, and the A04 contract relied on; L1-035 OA-22): the request carries the ENTRY row's
  `order_id`, `trigger_price=new_sl` and `symbol`, and no price, qty or variety (L596-600). That ENTRY row is written
  with `variety = "co"` when the entry result's protocol is CO_PLUS_TGT (OP L4662, L4669-4673; A10's entry-side
  persistence, cited for this one fact), and the CO entry is the single broker order placed with the built-in stop
  (FH-38, section 9). The adapter's `modify_order(broker_order_id, price=None, qty=None, trigger_price=None,
  symbol=None)` (ZA L1084-1091) snaps a positive trigger to the nearest tick of `_resolve_tick(symbol)` (ZA L1109-1114;
  `_resolve_tick` ZA L1383-1407), takes its own "order" token outside its `try` (ZA L1128; category map ZA L257), and
  calls `kite.modify_order(variety="regular", order_id=..., price=None, quantity=None, trigger_price=...)` (ZA
  L1130-1137); any broker exception is logged and returned as `ModifyResult(success=False, reason=str(exc))`, success
  as `ModifyResult(success=True, reason="")` (ZA L1138-1147; the dataclass ZA L163-167). So every STM trail goes out with
  variety "regular" against the cover order's entry id. STM relies on `.success` and `.reason` (L617, L666, L694,
  L697) and on exceptions from before the adapter's `try` (the acquire). UNKNOWN / NOT ESTABLISHED: whether the broker
  accepts a trigger change addressed that way, and the reason texts it returns (broker evidence; A04 OA-22).
  Check (P3 CHECK A): CONFIRMED — STM L596-600; OP L4662, L4669-4673; ZA L1084-1091, L1109-1114, L1128, L257, L1130-1137, L1138-1147, L163-167; STM reads `.success` L617 and `.reason` L666, L694, L697. UNKNOWN correctly kept for the broker side. See section D, point 2.
- P3-S038 FACT (L1-047 RL-04; two tokens): main.py builds one RateLimiter (main.py L2348, with the shutdown event) and
  passes it to the adapter (main.py L2385) and to STM (main.py L2985). A trail therefore takes STM's "order" token
  (L583) and then the adapter's (ZA L1128). The limiter's `acquire` raises BrokerRateLimitError (a BrokerError) on
  capacity or timeout and RateLimitAbortedError (a TradingSystemError, not a BrokerError) once the shutdown event is set
  (broker/rate_limiter.py L177-246, raises at L191, L215, L239; core/exceptions.py L243, L284). STM's first acquire is
  caught by `except Exception` -> WARNING, return, no count, no alert (L584-589). The adapter's acquire is outside the
  adapter's `try`, so its exception leaves `modify_order` and reaches STM's `except Exception` at L601 -> ERROR, count +
  1, `_maybe_fire_critical` (L601-615). INTERPRETATION: a rate-limit wait failure counts toward the CRITICAL threshold
  when it happens at the second token and not when it happens at the first.
  Check (P3 CHECK A): CONFIRMED — main.py L2348, L2385, L2985; STM L583-589; ZA L1128; broker/rate_limiter.py L191, L215, L239; core/exceptions.py L158, L243, L284; STM L601-615.
- P3-S039 FACT (L1-044 CS-04; `_is_terminal_order_error` L699-725 and its use): empty or None reason -> False
  (L708-709); otherwise True if the lower-cased reason contains any of "already complete", "already cancelled",
  "already executed", "order complete", "order cancelled", "order rejected", "order not found", "invalid order"
  (L711-725). On a failed result: terminal -> under `_lock` read symbol (return if untracked), INFO "SL modification
  rejected — order already terminal (...), unregistering trade ...", `self.unregister_trade(trade_id)` (P3-S024),
  return (L664-680); non-terminal -> under `_lock` count + 1 (return if untracked), ERROR "modify_order failed ...
  (failure n/max)", `_maybe_fire_critical` (L682-697). INTERPRETATION: the class rests on substrings of the broker
  exception text that the adapter passes through (ZA L1146); any reason containing "invalid order", whatever the
  cause, stops the trail for the trade and deletes its row; a terminal state whose text contains none of the eight
  substrings is counted as transient and leads to repeated CRITICAL lines (P3-S043). The terminal path writes neither
  `trades` nor `orders`, sends no alert and tells no other component. The texts the broker returns are UNKNOWN / NOT
  ESTABLISHED.
  Check (P3 CHECK A): CONFIRMED — STM L699-725, L664-680, L682-697; ZA L1146. INTERPRETATION and UNKNOWN labelled.
- P3-S040 FACT (success: memory, then database; ST5 "Ghost SL fix"; L1-026): on `result.success`, under `_lock`
  (return if untracked: "race: trade unregistered during broker call"): old_sl kept, `current_sl = new_sl`,
  consecutive_failures 0, trail_count + 1, last_trail_ts = `now_ist_iso()`, symbol and best_price read (L617-630);
  INFO "trailed SL for ... old -> new (trail #n)" (L632-635); then `update_smart_tgt_state(trade_id, current_sl,
  trail_count, last_trail_ts, best_price)` (L645-652): `UPDATE smart_tgt_state SET current_sl, trail_count,
  last_trail_ts, best_price WHERE trade_id = ?` in a transaction (core/state_store.py L2274-2294); its exception is
  logged ERROR "SMART_TGT_TRAIL_DB_PERSIST_FAILED: memory+broker remain consistent at new_sl; DB still holds old_sl ..."
  and not re-raised, and memory is not rolled back (L653-662; comment H-6, L636-644). Memory and the row change only
  after the broker's success, as ST5 states (L21-22). best_price is persisted only here, so the row's best_price is the
  value at the last successful trail. INTERPRETATION: after a persist failure the row keeps the older trigger, which a
  restart recovers as current_sl (P3-S017); no other code reads the grep tag (git grep, D-07 exclusions).
  Check (P3 CHECK A): CONFIRMED — STM L617-662 (comment H-6 L636-644); core/state_store.py L2274-2294; ST5 L21-22. Grep tag read by no other non-test code.
- P3-S041 FACT (L1-053 CG-11, L1-083 PD-02, R-42; `_round_sl_to_tick` L727-765): STM imports `_round_down_to_tick` and
  `_round_up_to_tick` from broker/slippage_engine.py by their private names (STM L57), a module whose docstring says it
  "Does not handle live mode" (broker/slippage_engine.py L34-36). The tick: with a cache set, `tick_size(symbol)` in a
  `try`; a value `<= 0` -> None; any exception -> None (L736-743); None -> the literal 0.05 with WARNING "tick_size
  unavailable for ... using fallback 0.05" (L745-751). LONG -> `_round_down_to_tick(raw_sl, tick)` (Decimal
  ROUND_FLOOR, broker/slippage_engine.py L161-172); any other direction -> `_round_up_to_tick` (ROUND_CEILING, L147-158)
  (STM L754-757); DEBUG with both values (L760-763). Its only caller is `_modify_co_sl` L570, for the new trigger only.
  `InstrumentCache.tick_size` raises InstrumentNotFoundError for a symbol not in the cache (core/instrument_cache.py
  L278-285). The literal 0.05 is STM's own (STM imports nothing from orders/price_math.py). INTERPRETATION: the 0.05
  fallback applies when no cache is wired (not the committed wiring: main.py L2989), when the symbol is not in the
  cache, when the cached tick is zero or negative, or when the comparison raises (a None tick). The method's docstring
  says LONG rounds DOWN and SHORT UP "(conservative - less likely to trigger prematurely)" (L731-732), as the code does,
  while `_modify_co_sl`'s docstring says "ceil for LONG, floor for SHORT ... so tick-snap always tightens SL" (L542-544):
  the two intent texts disagree and the code follows L731-732, moving the trigger away from price by less than one tick
  before the "no advance" test (L571-574). The adapter's second, nearest-tick snap (ZA L1113-1114) uses the same cache
  object (main.py L2989 for STM; the adapter's cache per the P2 check, lead P2-S149) and leaves a value already on that
  tick grid unchanged (Decimal arithmetic; INTERPRETATION).
  Check (P3 CHECK A): CONFIRMED — STM L57, L736-757, L760-763, L570; broker/slippage_engine.py L34-36, L147-158 (ROUND_CEILING), L161-172 (ROUND_FLOOR); core/instrument_cache.py L278-285. The adapter's cache is the same object, proved: main.py L2522 (adapter) and L2989 (STM) both pass `instrument_cache`; `_resolve_tick` ZA L1383-1407. See section D, point 9.
- P3-S042 INTERPRETATION (C11; L1-062 IN-03, the cache's values): the guard `tick_size <= 0` catches zero, negatives
  and (through TypeError) None, but not NaN or infinity (`NaN <= 0` and `inf <= 0` are false), so such a tick reaches
  the Decimal helpers. Under the decimal module's default context (not run; semantics only) a NaN tick gives a NaN
  trigger, which fails both "no advance" tests (L571-574) and is sent; the adapter's `trigger_price > 0` is false for
  NaN, so it neither snaps nor rejects it (ZA L1113-1114, L1136). An infinite tick makes the Decimal arithmetic raise
  (zero times infinity is an invalid operation), outside the `try` of `_round_sl_to_tick`, so the exception leaves
  `_modify_co_sl` (P3-S048 or P3-S046 handlers). Whether such ticks can be in the cache is A05 IN-03's subject.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION (decimal semantics: a quiet NaN propagates; 0 x Infinity raises InvalidOperation); STM L740, L755-757, L571-574; ZA L1109-1114. The handlers are P3-S048 (`_drain_modify`) and P3-S047 (reconnect), not P3-S046; trivial cross-reference slip.
- P3-S043 FACT (alerts: `_maybe_fire_critical` L767-783): when `failures >= self._max_modify_failures` (3 at the
  committed value, floored at 1, P3-S002), CRITICAL "N consecutive modify failures for ... manual intervention
  required" and, if set, `on_critical_failure(trade_id, reason)` with its exception logged ERROR (L771-783). Its
  callers are the exception path (L614) and the non-terminal failure path (L697); not the no-CO-row path (L549-558) or
  the first rate-limit path (L581-589). The counter resets only on a success (L625) or a restart (L195). STM holds no
  notifier and makes no notifier call (grep of STM: no `notifier`, no `send`). INTERPRETATION: every failure at or
  beyond the threshold logs CRITICAL again; on the committed wiring (`on_critical_failure` None, P3-S001) the outcome is
  log lines only: no alert, no kill switch, no exit order, no unregistration; the trade stays tracked and each later
  qualifying candle tries again. Increments from the no-CO-row path count toward the threshold of a later failure.
  Check (P3 CHECK A): CONFIRMED — STM L767-783, L614, L697, L549-558, L581-589, L625, L195; no notifier, `send` or bus call in STM (grep).

### 2.6 Reconnect (ST7, ST13)

- P3-S044 FACT (`on_reconnect` L334-352): returns if `_enabled` is false (L340-341); snapshots the tracked ids under
  `_lock` (L343-344); logs WARNING "on_reconnect at ...: recomputing trail for N trade(s)" (L346-349); calls
  `_recompute_on_reconnect` for each id, with no `try` (L351-352). Thread: the live feed's reconnect callback (P3-S003).
  Check (P3 CHECK A): CONFIRMED — STM L334-352.
- P3-S045 FACT (`_recompute_on_reconnect` L789-828): under `_lock`: return if untracked; read the token and direction;
  set best_price to None (L795-802). Then `self._candle_store.get_candles(token, n=_MAX_HISTORY_CANDLES)` with
  `_MAX_HISTORY_CANDLES = 390` (L65, L804), which returns up to the last 390 closed candles of that token from the
  store's in-memory history (at most 500 per token), oldest first, with no time filter (data/candle_store.py L77,
  L211-217). No candles -> WARNING "no closed candles ... after reconnect; skipping recompute" and return, best_price
  left None (L806-811). Otherwise, under `_lock` (return if untracked): best = max of `c.high` for LONG, min of `c.low`
  otherwise, over all returned candles (L814-823), then `_compute_target_sl` (L825); outside the lock a non-None target
  goes to `_modify_co_sl` directly (L827-828), not through `_submit_modify`, although `async_modify` is on.
  Check (P3 CHECK A): CONFIRMED — STM L789-828, L65; data/candle_store.py L77, L211-217, L358 (deque maxlen 500).
- P3-S046 INTERPRETATION (L1-060 CA-11, L1-059 CA-05; what the recompute reads): the candles are filtered neither by
  the trade's registration time (`registered_at` is written to the row, L294, but not kept in `_tracked`, L265-280)
  nor by `is_synthetic`. After a reconnect, best_price can therefore come from candles that closed before the trade was
  registered (the token's history spans up to 390 minutes), for example an earlier high of the day for a LONG trade,
  and the trail can then move the stop toward a level the trade never saw, within the rules of P3-S031 to P3-S033.
  Synthetic candles in the history carry the previous close as high and low and add no new extreme; the gap minutes
  are in the history as synthetic flat candles for every mapped token with history: the timer thread closes candles
  whatever the feed does (data/candle_store.py L233-251, L281-287, L331-359; the H-9 guard at L288-307 only logs a
  WARNING), and main.py L3946 maps the whole instrument cache; what the history lacks is the gap's real prices (the
  store discards partial candles at `mark_reconnect`, data/candle_store.py L219-227, and backfills nothing; A05's). The modify on this path runs synchronously on the live feed's callback
  thread, and any exception from it ends the loop for the remaining trades and leaves the live feed's `_on_reconnect`
  (data/live_feed.py L413-414).
  (corrected at check: P3 CHECK A, P3-S046)
  (corrected at E4: Round 4 record, section 2; marker added at final check, F-03)
  Check (P3 CHECK A): CORRECTED — "the gap minutes are not in the history at all" is wrong for a token with history: the timer thread keeps closing candles during a disconnect and emits a synthetic flat candle for every token in the store's token map that has history (data/candle_store.py L233-251, L281-287, L331-347, L353-359), and main.py L3946 maps every instrument-cache token; the gap minutes are therefore in the history as synthetic candles (as ledger L1-060's title says), and what the history lacks is the gap's real prices (FACT). The rest is confirmed: `registered_at` written (STM L294) but not kept (L265-280); no `is_synthetic` filter; synchronous modify on the live feed's thread (L827-828); an exception ends the loop (L351-352) and leaves `_on_reconnect` (data/live_feed.py L413-414).
  Resolution (Round 4 record, section 2): UPHELD; the record adds that the H-9 guard at data/candle_store.py L288-307
  only logs a WARNING and that main.py L3946 maps the whole instrument cache.
  Draft wording:
  > - P3-S046 INTERPRETATION (L1-060 CA-11, L1-059 CA-05; what the recompute reads): the candles are filtered neither by
  > the trade's registration time (`registered_at` is written to the row, L294, but not kept in `_tracked`, L265-280)
  > nor by `is_synthetic`. After a reconnect, best_price can therefore come from candles that closed before the trade was
  > registered (the token's history spans up to 390 minutes), for example an earlier high of the day for a LONG trade,
  > and the trail can then move the stop toward a level the trade never saw, within the rules of P3-S031 to P3-S033.
  > Synthetic candles in the history carry the previous close as high and low and add no new extreme; the gap minutes
  > are not in the history at all (the store discards partial candles at `mark_reconnect`, data/candle_store.py
  > L219-227, and backfills nothing; A05's). The modify on this path runs synchronously on the live feed's callback
  > thread, and any exception from it ends the loop for the remaining trades and leaves the live feed's `_on_reconnect`
  > (data/live_feed.py L413-414).
- P3-S047 INTERPRETATION (L1-005 C37; a chain that fails part-way): if `mark_reconnect` raises, `on_reconnect` is not
  called and every tracked trade keeps its pre-gap best_price. If an unwrapped call raises during one trade's recompute
  (the CO-row read, L548; the Decimal rounding, P3-S042; the database helpers are the ones that can raise), the trades
  already processed keep their recomputed best_price and any accepted new trigger, the failing trade keeps best_price
  None or the recomputed value, and the remaining trades keep their old best_price. Nothing records the interruption,
  and since the live feed's `_reconnect_notified` stays True until the next `_on_connect` (data/live_feed.py L338,
  L411-412), the chain does not run again for that disconnect. Adapter-side failures do not interrupt it: they come
  back as a failed ModifyResult or are caught at L601.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; main.py L2993; STM L351-352, L548, L570, L679 (the terminal path's unwrapped DELETE is a further raiser); data/live_feed.py L338, L411-414.
- P3-M05 (H33, the reconnect boundary; INTERPRETATION on FACT): `smart_tgt.on_reconnect` runs inside the live feed's
  `_on_reconnect` before its gap check (data/live_feed.py L413-414, then L416-424). The recompute's synchronous
  modifies (two rate-limiter waits and a broker call per trade, P3-S038, P3-S045) delay the "feed gap > 10 min"
  CRITICAL and its `on_critical_failure` call for that attempt, and an exception escaping the chain (P3-S047) leaves
  `_on_reconnect` before L416, so that attempt's gap check does not run. The draft records the exception leaving
  `_on_reconnect` (P3-S046, P3-S047) but not what it skips. The gap alert itself is A05's.
  (added at check: P3 CHECK section B)
  Resolution (Round 4 record, section 2, MISSED): UPHELD: smart_tgt.on_reconnect runs before the live feed's gap check
  (data/live_feed.py L410-424); its synchronous modifies delay the gap CRITICAL, and an exception skips that attempt's
  check. The gap alert is A05's.

### 2.7 Asynchronous modify (B.4): executor and coalescing

- P3-S048 FACT (`_submit_modify` L425-458, `_drain_modify` L460-478, `_flush_inflight` L480-492): `_submit_modify`
  stores the newest target in `_pending_modify[trade_id]` under `_pending_lock` (L444-445), submits
  `_drain_modify(trade_id)` to the executor, appends the future to `_inflight_futures` and rebuilds that list without
  completed futures, outside any lock (L446-452); a RuntimeError from `submit` (executor shut down) pops the pending
  target and drops the request with no log (L453-458). `_drain_modify` pops the pending target under `_pending_lock`
  (L465-466); None -> return (L467-468); else `_modify_co_sl` in a `try` whose `except Exception` logs ERROR
  "_drain_modify: unhandled error for ..." with the traceback (L469-478). `_flush_inflight` waits for a snapshot of the
  futures with a timeout and rebuilds the list (L486-492). Threads: submission on candle-store-timer; work on the
  executor's two threads named with the prefix "smart-tgt-modify" (L145-147).
  Check (P3 CHECK A): CONFIRMED — STM L425-492 (L444-458, L465-478, L486-492), L145-147.
- P3-S049 INTERPRETATION (concurrent modifies of one trade): nothing marks a trade as having a modify in flight.
  Two executor workers can run `_modify_co_sl` for the same trade at once (a newer target arrives and is popped by
  the second worker while the first worker's broker call runs), and the reconnect path calls `_modify_co_sl` on the
  live feed's thread while a worker may be doing the same. Each call re-reads current_sl and tests the advance before
  its broker call (L563-574), but `_lock` is released for the call (L591-600), and the success handler sets current_sl
  to its own new_sl without comparing it with the value now in memory (L623-624). Memory and `smart_tgt_state` can
  therefore end on whichever success was handled last, which need not be the more advanced trigger or the one the
  broker applied last. How the broker orders two modifies of one order is UNKNOWN / NOT ESTABLISHED.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; STM L144-147, L425-478, L563-574, L591-600, L617-630 (no comparison with the value now in memory at L623-624). See section D, point 6.

### 2.8 Database accesses in execution order (A03: the call, its order and its predicate), and the alerts

- P3-S050 FACT (every STM database access): each thread uses its own SQLite connection (core/state_store.py L215-225,
  `check_same_thread=True` L235, `timeout=30` L236); writes run in `BEGIN IMMEDIATE ... COMMIT`, rolled back and
  re-raised on error (L505-543); reads use `fetch_one` / `fetch_all` outside a transaction (L564-586).
  (a) `start()`: `SELECT * FROM smart_tgt_state` (no predicate) -> memory (main thread). (b) `register_trade`: memory
  add -> `INSERT INTO smart_tgt_state (...)` (caller's thread: OP's entry-fill handler, P1's). (c) `unregister_trade`:
  memory delete -> `DELETE FROM smart_tgt_state WHERE trade_id = ?` (caller's thread: OP's exit-fill handler, P4's; or
  STM's terminal path on an executor or live-feed thread). (d) `_modify_co_sl`: `SELECT * FROM orders WHERE trade_id = ?
  AND leg = 'ENTRY' AND variety = 'co' LIMIT 1` -> [broker modify] -> memory update -> `UPDATE smart_tgt_state SET
  current_sl, trail_count, last_trail_ts, best_price WHERE trade_id = ?` (executor or live-feed thread). No STM path
  reads `trades`, and none writes `trades`, `orders` or any other table (STM L1-896; the only store calls are L173,
  L283, L316, L548, L646).
  Check (P3 CHECK A): CONFIRMED — core/state_store.py L215-225, L235-236, L505-543, L564-586; STM store calls only at L173, L283, L316, L548, L646 (grep of `_state_store`).
- P3-S051 INTERPRETATION (L1-025 Q-09, P3's added side; the setters' predicates): the UPDATE and the DELETE match on
  `trade_id` only, with no from-state predicate and no rowcount check, and the INSERT's only duplicate check is the
  PRIMARY KEY (core/state_store.py L2259-2264, L2286-2291, L2300). A late successful trail after another path removed
  the row (eod_cleanup step 3, P3-S029; OP's exit path through `unregister_trade`) writes nothing and says nothing;
  a late success with a less advanced trigger overwrites a more advanced stored one (P3-S049); and the CO-row read
  takes whichever ENTRY row with variety 'co' SQLite returns first, with no ORDER BY (R-07's subject; section 10).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; core/state_store.py L2259-2264, L2286-2291, L2300, L2226-2236.
- P3-S052 FACT (what STM emits): log lines only (INFO, WARNING, ERROR, CRITICAL, DEBUG through its logger, main.py
  L2977) and the optional `on_critical_failure` callback (two call sites, L779 and L883), which main.py does not wire
  (P3-S001). CRITICAL lines: L772-776 (threshold) and L876-880 (start-up wrong side). STM has no notifier, publishes no
  event (the module docstring says "Does not subscribe to EventBus", L46; no bus call in STM) and changes no trade
  state. Unused at module level: `import math` (L50) and `_MAX_CONSECUTIVE_FAILURES = 3` (L64; mentioned only in the
  comment at L98).
  Check (P3 CHECK A): CONFIRMED — STM L50 (`math` never used), L64 (`_MAX_CONSECUTIVE_FAILURES` only in the L98 comment), L46, L772-776, L876-880, L779, L883; main.py L2977.

## 3. BreakevenManager: triggers, values, submission, persistence

Every BEM path below is dormant on the committed wiring (P3-S007, P3-S010): the section records what the code would
do. Thread names are those of the caller that would run it.

### 3.1 Constructor and state

- P3-S053 FACT (constructor and state): `BreakevenManager.__init__` (BEM L72-98) takes `adapter`, `state_store`,
  `logger` and the optional `notifier=None` (L77), `modify_max_retries=3`, floored at 1 by `max(1, ...)` (L78, L87),
  `modify_retry_backoff_sec=2.0` (L79, L88), `sl_limit_offset_pct=DEFAULT_SL_LIMIT_OFFSET_PCT` (L80, L95; 0.005 at
  orders/price_math.py L159) and `instrument_cache=None` (L81, L91; late binding through `set_instrument_cache`,
  L100-102). Its state is three in-memory structures: `_tracked` (dict trade_id -> `_TradeInfo`, L96), `_lock` (a
  `threading.RLock`, L97) and `_consecutive_failures` (dict, L98). `_TradeInfo` (L45-57) holds symbol, direction,
  entry price, target price, the three percentages, `best_price` (None at start) and the two milestone flags (False
  at start). BEM creates no thread or executor, has no `start()` or `stop()`, and resolves no effect-telemetry handle
  (no "effect" or "telemetry" text in BEM). No non-test code constructs it (P3-S007), so OP's `_breakeven_manager` is
  always None (OP L577 default None, stored at L622).
  Check (P3 CHECK A): CONFIRMED — BEM L72-98, L100-102, L45-57 (decorator L45; `_TradeInfo` also holds `trade_id`, L47); orders/price_math.py L159; no thread, executor, start/stop or telemetry text in BEM (grep); OP L577, L622.

### 3.2 Registration and unregistration

- P3-S054 FACT (`register_trade`, L116-157): when `abs(target_price - entry_price) < 0.001` it logs WARNING
  "breakeven_manager.register_skip: target too close to entry" and returns without tracking (L128-133); under
  `_lock` a second registration of a tracked id returns silently ("idempotent", L134-136); otherwise it stores a
  `_TradeInfo` with the prices and percentages converted by `float()` (L137-146) and logs INFO
  "breakeven_manager.registered" (L147-157). `direction` is stored unchecked (L140): every value other than "LONG" is
  handled as the short side by `_process_trade` (L192, L203-206, L214-217), by `_compute_partial_lock_sl` (L249-252)
  and by `_advance_sl` (exit side "BUY", L275). The percentages are not range-checked here, and the strategy schema
  declares the three `trailing_sl_*` percentages with defaults only and no validator (strategies/schema.py L106-108;
  "trailing_sl" appears nowhere else in that file).
  Check (P3 CHECK A): CONFIRMED — BEM L128-157, L140; non-LONG handling L192, L203-206, L214-217, L249-252, L275; strategies/schema.py L105-108 (no validator; "trailing_sl" only at L105-108 in that file).
- P3-S055 FACT (the only caller, OP's entry-fill side): OP's `_handle_entry_fill` (def OP L2089) calls
  `register_trade` (OP L2184-2193) only when the fill's `order_protocol == "LIMIT_TRIPLE"`, `self._breakeven_manager
  is not None`, the fill entry has a `strategy_obj` and `getattr(strategy_obj, "trailing_sl_enabled", False)` is
  truthy (OP L2174-2179), and only when `self._om.get_trade(trade_id)` returns a row (OP L2181-2182). It passes
  `entry_price=float(event.avg_fill_price)` (L2188), `target_price=float(trade_row.get("tgt_initial", 0) or 0)`
  (L2189) and the strategy's three percentages (L2190-2192); an exception is logged (`log_exception` and ERROR
  "order_placer.breakeven_register_failed", L2194-2199) and entry-fill handling continues. `_FillEntry` declares
  `__slots__` without `strategy_obj` (OP L498-503), and outside tests the only `strategy_obj` reads on a fill entry are
  OP L2177-2183 (git grep, D-07 exclusions); INTERPRETATION (slots semantics): `getattr(fill_entry, "strategy_obj",
  None)` is always None, so this gate cannot open even with a wired manager (lead: A10 AL-06, ledger L1-094). No
  committed strategy file sets `trailing_sl_enabled` (section 7), so the schema default False (strategies/schema.py
  L105) would also keep it shut. Thread: the caller of OP's entry-fill handler (P1's side).
  Check (P3 CHECK A): CONFIRMED — OP L2089, L2174-2199; `_FillEntry` (OP L479, plain class) declares `__slots__` L498-503 without `strategy_obj`; non-test `strategy_obj` reads on a fill entry only OP L2177-2183 (git grep; other hits are other objects). INTERPRETATION (slots semantics) labelled. strategies/schema.py L105. See section D, point 3.
- P3-S056 INTERPRETATION (a missing or one-sided target): a NULL or 0 `tgt_initial` reaches BEM as 0.0 (OP L2189),
  so `target_distance` becomes the entry price itself (BEM L209); the 60 % and 80 % milestones then need a move of
  60 % and 80 % of the entry price, and the partial-lock stop would sit 40 % of the entry price beyond entry
  (L247-252). Because `target_distance` is an absolute value (L209) and progress is measured only in the trade's
  favourable direction (L214-217), a target on the wrong side of entry still yields a positive distance and
  milestones in the favourable direction. How `tgt_initial` is written for a LIMIT_TRIPLE trade is P1's side.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; OP L2189; BEM L209, L214-217, L247-252. Note: `trades.tgt_initial` is NOT NULL (core/schema.sql L133), so from a schema-valid row only the 0 case arises; the `or 0` handles NULL in code.
- P3-S057 FACT (`unregister_trade`, L159-166, and its caller): it deletes the id from `_tracked` under `_lock`, logs
  INFO "breakeven_manager.unregistered" and returns True, or returns False for an unknown id; it does not remove the
  id from `_consecutive_failures`, whose entries are removed only by a successful modify (L311). The only non-test
  caller is OP's `_handle_exit_fill` (def OP L2275) at OP L2517-2526, guarded only by `self._breakeven_manager is not
  None` (L2518): unlike the STM block before it (OP L2488-2492, which requires `order_protocol == "CO_PLUS_TGT"`), it
  applies to every exit fill whatever the protocol; an exception is logged (ERROR
  "order_placer.breakeven_unregister_failed", L2521-2526). `tracked_ids()` (L182-184) has no non-test caller (git
  grep, D-07 exclusions: the definition is the only hit outside tests/).
  Check (P3 CHECK A): CONFIRMED — BEM L159-166, L311; OP L2275, L2488-2492, L2517-2526; `tracked_ids` (BEM L182-184) has no non-test caller (grep).

### 3.3 The trigger: candle close and the milestone test (D13)

- P3-S058 FACT (`on_candle_close`, L168-180): it copies `_tracked` under `_lock` (L170-171) and then, outside the
  lock, calls `_process_trade(trade_id, info, candle)` for every tracked trade with the same candle (L173-175); an
  exception for one trade is logged as ERROR "breakeven_manager.on_candle_close_error" with `str(exc)` and no
  traceback, and the loop continues (L176-180). Nothing compares the candle's `symbol` or `instrument_token`
  (data/candle_store.py L27-28) with the trade's symbol, here or in `_process_trade` (L188-242). Nothing registers
  `on_candle_close` with the candle store (P3-S007); the class docstring's usage line "candle_store fires:
  mgr.on_candle_close(candle)" (L68) is intent only.
  Check (P3 CHECK A): CONFIRMED — BEM L168-180, L188-242: no comparison of `candle.symbol` / `candle.instrument_token` (data/candle_store.py L27-28) with the trade; BEM L68 intent only. See section D, point 7.
- P3-S059 INTERPRETATION (the missing instrument filter, if BEM were wired): the candle store calls each callback
  once for each closed candle of each instrument (data/candle_store.py L353-368), so a registered BEM would fold the
  high or low of every instrument into the `best_price` of every tracked trade, and a milestone could fire, and a
  modify be sent for a trade, on another instrument's prices. Not a KNOWN DEFECT: condition (c) fails for every BEM
  path (P3-S010). Point for the AUDIT (section 11).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; data/candle_store.py L353-368. KNOWN DEFECT: (c) fails (BEM never constructed or registered); the statement names it.
- P3-S060 FACT (`_process_trade`, L188-242): the price is the candle's `high` for a LONG trade and its `low`
  otherwise, read with `getattr(..., None)`; None returns (L191-194). Under `_lock` it returns if the trade was
  unregistered, and sets `best_price` to the first extreme seen, or to the max (LONG) or min (other) of the old value
  and the new one (L196-207). It returns if `target_distance = abs(target - entry)` is not positive (L209-211),
  computes progress as `(best - entry) / distance * 100` for LONG and `(entry - best) / distance * 100` otherwise
  (L213-217), and returns if progress is negative (L219-220). Under `_lock` it decides: partial lock when not yet
  applied and progress >= `partial_lock_trigger_pct`; breakeven when not yet applied, partial lock is not chosen in
  this pass and progress >= `breakeven_trigger_pct` (L222-235). Partial lock calls `_advance_sl(trade_id, info,
  _compute_partial_lock_sl(...), "partial_lock")` (L237-239); breakeven calls `_advance_sl(trade_id, info,
  info.entry_price, "breakeven")` (L240-242).
  Check (P3 CHECK A): CONFIRMED — BEM L188-242 (L191-194, L196-207, L209-211, L213-220, L222-235, L237-242).
- P3-S061 FACT (D13: trigger values and stop values): defaults 60, 80 and 40 percent (BEM L123-125; strategy schema
  defaults 60.0, 80.0 and 40.0, strategies/schema.py L106-108), all percent of |target - entry| (L18-19, L52-54).
  The breakeven stop is the entry price exactly (L241), with no allowance for charges or slippage; the partial-lock
  stop is entry plus (LONG) or minus (other) `partial_lock_sl_pct` percent of the distance (L247-252). A milestone
  flag is set only after a successful modify (L309-320), and a partial-lock success also sets the breakeven flag
  (L318-320); each milestone therefore succeeds at most once per registration (BM3, L14). A milestone whose modify
  fails stays armed and is tried again on each later candle, because `best_price` only moves in the favourable
  direction (L203-206); nothing limits the number of such passes. When progress reaches the partial-lock threshold
  before breakeven succeeded, breakeven is skipped (L233).
  Check (P3 CHECK A): CONFIRMED — BEM L123-125, L18-19, L52-54, L241, L247-252, L309-320, L14, L203-206, L233; strategies/schema.py L106-108.
- P3-S062 INTERPRETATION (thresholds and pre-fill prices): nothing orders the three percentages (P3-S054): a
  `partial_lock_sl_pct` at or above `partial_lock_trigger_pct` would put the stop at or beyond the best price, and a
  partial-lock trigger below the breakeven trigger would make partial lock the first milestone. The first candle
  processed after registration sets `best_price` from that whole candle's high or low (L201-202), which can include
  prices traded before the fill.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; BEM L128-146, L201-202, L222-235.

### 3.4 Submission (`_advance_sl`) and the A04 modify contract

- P3-S063 FACT (`_advance_sl`, L254-385, in execution order): (1) `_get_sl_broker_order_id(trade_id)` (L263; SQL
  P3-S066); no id -> WARNING "breakeven_manager.no_sl_order" and return, with no failure count and no alert
  (L264-269). (2) Exit side "SELL" for LONG, "BUY" otherwise (L275). (3) Tick from `_tick_for(info.symbol)` (L279;
  L104-112: DEFAULT_TICK 0.05, orders/price_math.py L27, when no cache is wired, when the cache returns a falsy or
  non-positive tick, or when it raises). (4) A09 call site: `round_to_tick(new_sl, tick, mode="nearest")` (L280;
  orders/price_math.py L30-57) returns `new_trigger`, sent as `trigger_price`. (5) A09 call site:
  `calc_sl_limit_price(exit_side, new_trigger, self._sl_limit_offset_pct, tick_size=tick)` (L281-283;
  orders/price_math.py L162-217) returns `new_limit`, sent as `price`. Steps (1) to (5) are outside any `try` in
  `_advance_sl`; `calc_sl_limit_price` raises ValueError for a trigger <= 0, a negative offset or an unknown side
  (orders/price_math.py L201-206, L214-217), which would end in `on_candle_close`'s per-trade handler (P3-S058)
  with the milestone still armed. (6) Up to `modify_max_retries` attempts (L287):
  `self._adapter.modify_order(broker_order_id, price=new_limit, trigger_price=new_trigger, symbol=info.symbol)`
  (L289-294); an exception -> ERROR "breakeven_manager.modify_failed", `time.sleep(backoff)` unless it was the last
  attempt, next attempt (L295-307); `result.success` -> drop the failure count, set the flag(s) under `_lock` only if
  the trade is still tracked, INFO "breakeven_manager.sl_advanced" with `round(new_sl, 2)`, return (L309-333); a
  failed result -> ERROR "breakeven_manager.modify_rejected", sleep unless last (L335-346). (7) After the last failed
  attempt: `_consecutive_failures[trade_id]` += 1 (L349-350), WARNING "breakeven_manager.modify_retries_exhausted"
  (L352-361) and, when a notifier is set, `notifier.send(severity="WARNING", title=f"Breakeven SL modify failed --
  {info.symbol}", body=... "Original SL still active at broker", source_module="breakeven_manager")`, whose failure
  is logged as ERROR (L363-385). The count is never compared with a threshold. The A09 helpers are not re-audited.
  Check (P3 CHECK A): CONFIRMED — BEM L254-385 in the order stated; L104-112; orders/price_math.py L27, L30-57, L162-217 (raises L201-206, L214-217). A09 helpers recorded at call sites only.
- P3-S064 FACT (A04 contract at the modify): the adapter's `modify_order` takes `symbol` (broker/zerodha_adapter.py
  L1090) and, when given, snaps a positive price and trigger to the nearest tick from `_resolve_tick` (L1105-1114);
  live, it calls `self._rl.acquire(_CATEGORY_MAP["modify_order"])` (category "order", L1128, L257) outside its `try`,
  then `self._kite.modify_order(variety="regular", order_id=..., price=..., quantity=None, trigger_price=...)`
  (L1130-1137), and turns any exception from that call into `ModifyResult(success=False, reason=str(exc))`
  (L1141-1147). The rate limiter's BrokerRateLimitError and RateLimitAbortedError (broker/rate_limiter.py
  L177-L246) therefore reach BEM's `except Exception` (L295) and count as a failed attempt. BEM's comments
  "modify_order has no symbol, so the adapter cannot snap it" (L89-90) and "modify_order carries no symbol, so the
  adapter cannot snap this leg" (L277-278) do not match the adapter at the baseline, and the docstring's call form
  "adapter.modify_order(broker_order_id, trigger_price=new_sl)" (BM8, L20) is not the call made (L289-294). Unlike STM
  (STM L699-725) BEM classifies no broker reason as terminal: a modify refused because the stop already executed or
  was cancelled is attempted `modify_max_retries` times like any other failure. Paper: the adapter returns success
  without a broker call (broker/zerodha_adapter.py L1116-1126); not traced.
  Check (P3 CHECK A): CONFIRMED — ZA L1090, L1105-1114, L1128, L257, L1130-1137, L1141-1147, L1116-1126; broker/rate_limiter.py L177-246; BEM L89-90, L277-278, L20, L289-295; STM L699-725 for contrast.
- P3-S065 INTERPRETATION (blocking): the retries sleep on the calling thread (L306, L346): with the defaults, one
  failing milestone holds that thread for two sleeps of 2 s plus three broker calls, and tracked trades are handled
  one after another (L173-175). The calling thread would be the candle-store timer thread, which runs every candle
  callback in turn (data/candle_store.py L353-368) and also drives STM (P3-S013).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; BEM L287-307, L345-346, L173-175; data/candle_store.py L353-368.

### 3.5 The SL-order lookup and persistence

- P3-S066 FACT (`_get_sl_broker_order_id`, L387-419; lead R-07): `SELECT order_id FROM orders WHERE trade_id = ? AND
  leg = 'SL' AND status NOT IN ('CANCELLED', 'COMPLETE', 'REJECTED', 'FAILED') LIMIT 1` (L406-412), with no ORDER BY
  and no `superseded_by` predicate; any exception -> ERROR "breakeven_manager.db_lookup_error" and None (L414-419).
  The `orders.status` CHECK allows PENDING, SUBMITTED, OPEN, PARTIAL, COMPLETE, CANCELLED, FAILED, EXPIRED,
  UNKNOWN_IN_FLIGHT, TRIGGER_PENDING and 'TRIGGER PENDING' (core/schema.sql L343-346), so the lookup accepts PENDING,
  SUBMITTED, OPEN, PARTIAL, EXPIRED, UNKNOWN_IN_FLIGHT and both trigger-pending spellings, and its 'REJECTED' names a
  value the CHECK does not allow. The docstring records the column fix (E2), says the status set was kept because
  orders/structure_exit_manager.py L72-76 mirrors it, and notes that `state_store.get_sl_order_for_trade` also
  excludes EXPIRED and orders by placed_at (L390-403).
  Check (P3 CHECK A): CONFIRMED — BEM L387-419 (SQL L406-412); core/schema.sql L343-346; docstring L390-403 (it names structure_exit_manager.py:74; the mirror set is at orders/structure_exit_manager.py L72-75).
- P3-S067 INTERPRETATION (which row is modified): with more than one SL row of a trade in an accepted status (a
  superseded row whose status is still accepted, an EXPIRED row, an UNKNOWN_IN_FLIGHT row beside a live one), the
  row SQLite returns first is modified; if the broker no longer holds that order, the modify fails and the milestone
  stays armed (P3-S061).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; BEM L406-412 (no ORDER BY, no `superseded_by`); a failed modify leaves the milestone armed (BEM L309-320, P3-S061).
- P3-S068 FACT (no persistence): BEM keeps its state in memory only (docstring L17, L27); its only state-store call
  is the read at L406; it writes no table, has no recovery or start method, and nothing registers trades that are
  already open when the process starts (the only `register_trade` call is in OP's entry-fill handler, P3-S055).
  Check (P3 CHECK A): CONFIRMED — BEM L17, L27; only store call L406; no write, no start/recovery; the only `register_trade` call is OP L2184.
- P3-S069 INTERPRETATION (restart): after a restart every `best_price`, milestone flag and failure count is gone,
  and a trade that reached a milestone before the restart is no longer tracked at all (P3-S068); the stop already
  moved at the broker stays where it is.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; follows from P3-S068.

## 4. SlBreachMonitor: price source and timing, exposed trades, the emergency order, writes, de-duplication

Every SBM path below is dormant on the committed wiring (P3-S008, P3-S010): the section records what the code would
do. The thread named is the one the module docstring intends (SBM L13).

### 4.1 Constructor, state, price source and timing

- P3-S070 FACT (constructor and state): `SlBreachMonitor.__init__` (SBM L42-67) takes `state_store` and the
  optional `adapter=None` (L45), `instrument_cache=None` (L46), `logger` (default
  `logging.getLogger("sl_breach_monitor")`, L56), `notifier=None` (L48), `mode="LIVE"` (L49),
  `check_interval_sec=5.0` (L50) and `emergency_exit_buffer_pct=EMERGENCY_EXIT_BUFFER_PCT` (L51; 0.01 at
  orders/price_math.py L124). Its state: `_token_map` (empty dict, L63), `_last_check_time` (0.0, L64), `_lock` (a
  `threading.Lock`, L65), `_ltp_cache` (dict symbol -> LTP, L66) and `_fired_trade_ids` (set, L67). It creates no
  thread, has no `start()` or `stop()`, resolves no effect-telemetry handle (no "effect" or "telemetry" text in SBM)
  and is constructed by no non-test code (P3-S008).
  Check (P3 CHECK A): CONFIRMED — SBM L42-67; orders/price_math.py L124; no thread, start/stop or telemetry text (grep).
- P3-S071 FACT (price source and timing, `on_tick`, L82-100): it reads `instrument_token` and `last_price` (default
  0.0) from the tick dict and returns when the token is None or `ltp <= 0` (L83-86); it caches the LTP under the
  symbol only when the token is in `_token_map` (L88-90), outside the lock; then a `time.monotonic()` throttle
  returns when less than `check_interval_sec` has passed since the last check (L92-94), re-tests under `_lock`, sets
  `_last_check_time` and runs `_check_breaches()` while holding `_lock` (L96-100). The check is started by a tick of
  any instrument and covers every exposed trade with that trade's last cached LTP; `_ltp_cache` entries are never
  removed or aged. The intended thread is the live feed's consumer thread "live-feed-consumer" (data/live_feed.py
  L142-147) through the tick dispatcher (SBM L13; main.py L2963-2971), which does not call SBM (P3-S008).
  `set_token_map` (L69-70) has no non-test caller: the `set_token_map` calls in main.py are the candle store's
  (main.py L3946) (git grep, D-07 exclusions).
  Check (P3 CHECK A): CONFIRMED — SBM L82-100 (precisely: the LTP is cached when the token maps to a truthy symbol, L88-90); data/live_feed.py L142-147; main.py L2963-2971, L3946; no non-test caller of SBM `set_token_map` (git grep; capital/shadow_engine.py has its own `set_token_map`, also not this one).
- P3-S072 INTERPRETATION (price source on the committed code): even with `on_tick` wired, `_token_map` would stay
  empty (P3-S071), no LTP would be cached (L88-90), and `_check_breaches` would skip every trade at L112-114 while
  still querying the database every 5 s (L103). A tick whose `last_price` is None would raise TypeError at `ltp <= 0`
  (L85) into the caller. A cached LTP can be as old as the symbol's last tick, so after an unsubscribe or a stall of
  that symbol the decision would use an old price. These rest on Python semantics and the code text above.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; SBM L85, L88-90, L103, L112-114.

### 4.2 Exposed trades and the breach test

- P3-S073 FACT (`_get_exposed_trades`, L133-159): one `fetch_all` (outside a transaction, core/state_store.py
  L564-586): `SELECT t.trade_id, t.symbol, t.direction, t.sl_initial, t.qty_filled, (SELECT o2.product FROM orders
  o2 WHERE o2.trade_id = t.trade_id AND o2.leg IN ('ENTRY','CO') LIMIT 1) AS product FROM trades t WHERE t.status
  IN ('OPEN', 'PARTIAL') AND t.qty_filled > 0 AND NOT EXISTS (SELECT 1 FROM orders o WHERE o.trade_id = t.trade_id
  AND o.leg = 'SL' AND o.status IN ('OPEN', 'TRIGGER PENDING', 'SUBMITTED', 'PENDING') AND o.superseded_by IS NULL)`
  (L140-158). The product subquery has no ORDER BY. No `reconciliation_status` column is read, although the method
  docstring names "reconciliation_status = 'SL_MISSING'" (L138) and the module docstring says the monitor does not
  fire when "reconciliation_status = 'OK' or SL order in non-terminal status" (L9-10). The status list omits PARTIAL,
  UNKNOWN_IN_FLIGHT and the underscore spelling TRIGGER_PENDING, which the orders CHECK allows (core/schema.sql
  L343-346); PARTIAL and UNKNOWN_IN_FLIGHT are non-terminal states of the order state machine
  (broker/order_state_machine.py L65-73, L101-105).
  Check (P3 CHECK A): CONFIRMED — SBM L140-158, L138, L9-10; core/schema.sql L343-346; broker/order_state_machine.py L64-74 (STATES), L101-105 (PARTIAL and UNKNOWN_IN_FLIGHT have outgoing transitions; TERMINAL_STATES L76-81).
- P3-S074 INTERPRETATION (which trades count as exposed): a trade with a filled quantity in OPEN or PARTIAL counts as
  exposed when its SL rows are all PARTIAL, UNKNOWN_IN_FLIGHT, TRIGGER_PENDING (underscore), EXPIRED, CANCELLED,
  FAILED or COMPLETE, or superseded, or when it has no SL row at all. That includes a LIMIT_TRIPLE trade between its
  entry fill and the insertion of its SL row (OP defers the SL to its exit placement, comment OP L4677-4679; P1's
  side), every CO trade, whose stop lives inside the bracket (CO L159 `sl_broker_order_id=""`; OP L4680-4689 inserts
  an SL row only for a non-empty id), and a trade whose SL executed (COMPLETE) before its exit fill reached `trades`.
  Trades in EXITING or any other status are never examined (L147).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; OP L4677-4689; CO L159; SBM L147.
- P3-S075 FACT (`_check_breaches`, L102-131): for each exposed trade it skips an id in `_fired_trade_ids`
  (L106-107), takes `float(trade["sl_initial"])` and `int(trade["qty_filled"])` (L110-111), skips a missing or
  non-positive cached LTP (L112-114), and declares a breach when direction is "LONG" and `ltp <= sl_initial` or
  "SHORT" and `ltp >= sl_initial` (L116-120); any other direction never breaches. On a breach it calls
  `_fire_emergency_exit(...)` with the query's product (L122-131), the method's only caller (git grep). The test uses
  `sl_initial`; SBM reads no SL row's trigger price, no `smart_tgt_state.current_sl` and nothing of BEM, so a stop
  moved by a trail or a milestone is not the one compared.
  Check (P3 CHECK A): CONFIRMED — SBM L102-131 (L106-107, L110-114, L116-120, L122-131); the only call of `_fire_emergency_exit` is L123 (grep).
- P3-S076 INTERPRETATION (errors in the pass): a NULL `sl_initial` or `qty_filled` would raise TypeError at L110 or
  L111, but both columns are NOT NULL (core/schema.sql L132, L129) and the query requires `t.qty_filled > 0` (SBM
  L148), so that case needs a row the committed schema does not allow (a production schema that differs is UNKNOWN /
  NOT ESTABLISHED); a database error would raise from L140; each ends the pass for every remaining trade and propagates
  through `on_tick` (no handler in SBM) to the tick caller, while `_last_check_time` is already set (L99), so the next
  attempt comes 5 s later.
  (corrected at check: P3 CHECK A, P3-S076)
  Check (P3 CHECK A): CORRECTED — `trades.sl_initial` and `trades.qty_filled` are both NOT NULL (core/schema.sql L132, L129), and the query's `t.qty_filled > 0` (SBM L148) would exclude a NULL anyway; so the TypeError at L110/L111 needs a row the committed schema does not allow (a production schema that differs is UNKNOWN / NOT ESTABLISHED). The rest is confirmed: a database error raises from L140; no handler in `_check_breaches` or `on_tick`; `_last_check_time` is set first (L99).
  Draft wording:
  > - P3-S076 INTERPRETATION (errors in the pass): a NULL `sl_initial` or `qty_filled` would raise TypeError at L110 or
  > L111, and a database error would raise from L140; each ends the pass for every remaining trade and propagates
  > through `on_tick` (no handler in SBM) to the tick caller, while `_last_check_time` is already set (L99), so the next
  > attempt comes 5 s later.

### 4.3 The emergency order

- P3-S077 FACT (`_fire_emergency_exit`, L161-248, in execution order): (1) the trade id is added to
  `_fired_trade_ids` (L171) before anything else; (2) exit side "SELL" for LONG, "BUY" otherwise (L172); (3)
  `intent = PRODUCT_TO_INTENT.get(product or "", "INTRADAY")` (L176; core/constants.py L5-10: MIS -> INTRADAY, CO
  -> COVER_ORDER, CNC and NRML -> DELIVERY); (4) CRITICAL "sl_breach_monitor.EMERGENCY_SL: ..." (L178-181); (5) when a
  notifier is set, `send(severity="ERROR", title=f"[{self._mode}] EMERGENCY SL -- {symbol}", body=... "Broker SL
  order MISSING. Emergency {exit_side} fired." ..., source_module="sl_breach_monitor")` before any placement; a send
  failure is logged as ERROR and the close proceeds (L183-203); (6) when `mode == "LIVE"` and an adapter is set
  (L205): tick from `_tick_for` (L212; L72-80, DEFAULT_TICK fallback as in BEM), A09 call site
  `marketable_limit_price(exit_side, ltp, self._emergency_exit_buffer_pct, tick)` (orders/price_math.py L127-153)
  -> price, order type "LIMIT" when `ltp > 0` (L213-217), else price 0.0 and "MARKET" (L218-220);
  `self._adapter.place_order(symbol=..., side=exit_side, qty=qty, price=exit_price, order_type=exit_order_type,
  intent=intent, tag=truncate_tag_for_broker("sl_breach_exit"))` (L221-229); an empty broker id raises RuntimeError
  (L230-232); success -> CRITICAL "sl_breach_monitor.emergency_order_placed" (L233-236) and `_update_trade_exit(trade_id,
  ltp, broker_order_id, exit_side, qty)` (L237); any exception in this block -> CRITICAL
  "sl_breach_monitor.emergency_order_FAILED: <symbol> error=<exc>" with no traceback (L238-242). (7) Otherwise (mode
  not "LIVE" or no adapter): INFO "paper_mode_skip" and `_update_trade_exit(trade_id, ltp, None, ...)` (L243-248);
  paper, not traced.
  Check (P3 CHECK A): CONFIRMED — SBM L161-248 in the order stated; core/constants.py L5-10; orders/price_math.py L127-153.
- P3-S078 FACT (A04 contract at the placement): `place_order` (broker/zerodha_adapter.py L494-506) receives no
  `trigger_price` (default 0.0), no `variety` (default "regular") and no `market_protection` (default None). Before
  the broker call the adapter validates (L560-562), snaps price to tick (L567-569), may coerce a non-INTRADAY intent
  to INTRADAY under `force_intraday_only` (L578-584), resolves the product (L587) and refuses a CNC product when
  delivery is disabled with OrderRejectedError (L593-602); live, it acquires the rate limiter outside its `try` (L622)
  and translates any broker exception (L638-661). Every one of these exceptions, and the rate limiter's
  BrokerRateLimitError and RateLimitAbortedError (broker/rate_limiter.py L177-L246), ends in SBM's handler at L238.
  The tag "sl_breach_exit" has 14 characters, so `truncate_tag_for_broker` (`tag[:16]`, core/ids.py L104-124) and the
  adapter's own truncation (L636-637) leave it unchanged; it carries no trade id. The product resolution and the
  coercion are A04's.
  Check (P3 CHECK A): CONFIRMED — ZA L494-506, L560-562, L567-569, L578-584, L587, L593-602, L622 (acquire outside the try), L636-637, L638-661; core/ids.py L104-124; tag "sl_breach_exit" is 14 characters.
- P3-S079 INTERPRETATION (unreachable branch, failure and alert wording): the MARKET branch (L218-220) cannot be
  reached, because the only caller passes an LTP it has already required to be positive (L112-114, L128). After a
  failed placement the trade stays in `_fired_trade_ids` (L171), so no later pass of the same process tries again,
  and the operator has received a message saying the emergency exit "fired" (L191), with the failure only in a
  CRITICAL log line (L239-242). The docstring's "Telegram CRITICAL alert on every emergency exit" (L18) is an
  ERROR-severity send (L186) sent before placement, and its "emergency MARKET exit" (L16) is a marketable LIMIT
  (L213-217).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; SBM L112-114, L128, L171, L186, L191, L213-220, L239-242, L7, L16, L18. (A NaN LTP passes L113 but never breaches, L117-120, so it cannot reach L218 either.)

### 4.4 Writes

- P3-S080 FACT (`_update_trade_exit`, L250-288): one `self._store.transaction()` (L257) runs `UPDATE trades SET
  exit_reason = 'EMERGENCY_SL_TICK', exit_price = ?, exit_time = ?, updated_at = ? WHERE trade_id = ? AND status IN
  ('OPEN', 'PARTIAL')` (L258-269), with `exit_price` = the LTP at detection (L237, L248) and both times
  `now_ist().isoformat()` (L255), and then, when a broker id exists, `INSERT INTO orders (order_id, trade_id, leg,
  transaction_type, order_type, product, variety, qty_requested, status, placed_at, updated_at) VALUES (?, ?, 'EOD',
  ?, 'MARKET', 'MIS', 'regular', ?, 'PENDING', ?, ?)` (L270-283). An exception is logged as ERROR
  "sl_breach_monitor.db_update_failed" with no traceback (L284-288); the store's transaction rolls both statements
  back and re-raises into that handler (core/state_store.py L505-543). The UPDATE leaves `status` unchanged and its
  row count is not checked; `trades.exit_reason` has no CHECK (core/schema.sql L146), and the terminal-status trigger
  fires only on an UPDATE OF status (core/schema.sql L291-300). The INSERT supplies every NOT NULL column without a
  default (core/schema.sql L316-353) and leg 'EOD' is allowed (L320-322); it writes no `price` (NULL, L331) although
  a LIMIT price was sent, and writes order_type 'MARKET' and product 'MIS' as literals, whatever order type and
  product were used.
  Check (P3 CHECK A): CONFIRMED — SBM L250-288; core/state_store.py L505-543; core/schema.sql L146, L291-300, L316-353 (NOT NULL columns without default all supplied), L320-322, L331. See section D, point 4.
- P3-S081 INTERPRETATION (what the writes leave): after a placed emergency order the trade keeps status OPEN or
  PARTIAL with `exit_reason`, `exit_price` and `exit_time` set before any fill, and `exit_price` is the detection LTP,
  not a fill price. If the UPDATE matched no row (the trade left OPEN or PARTIAL in between), the INSERT still adds
  the order row; if the transaction fails, the broker order exists with no `orders` row. SBM does not hand the order
  to OP's fill handling or to the order monitor, does not cancel the trade's resting exit orders (TGT, any SL) and
  does not change the trade's status. How other components treat the 'EOD' / 'MARKET' / 'PENDING' row (A12's check9
  guard counts exactly such rows, orders/order_reconciler.py L2884-2891) and an OPEN trade with exit fields set is
  outside P3 (section 12).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; SBM L257-283; orders/order_reconciler.py L2884-2891 (guard: `leg = 'EOD' AND order_type = 'MARKET' AND status IN ('PENDING','SUBMITTED','OPEN')`, no product term), whose meaning is A12's.

### 4.5 De-duplication

- P3-S082 FACT (`_fired_trade_ids`): a set (L67), added to before the alert and the order (L171), tested in
  `_check_breaches` (L106-107), never pruned when a trade closes and cleared only by `reset_fired()` (L294-295);
  `reset_fired` and `fired_count` (L290-292) have no non-test caller (git grep, D-07 exclusions). The docstring's
  "Cooldown per trade_id to prevent duplicate emergency exits" (L20) is a permanent mark for the life of the process;
  the set is not persisted.
  Check (P3 CHECK A): CONFIRMED — SBM L67, L171, L106-107, L290-295, L20; `reset_fired` / `fired_count` have no non-test caller (grep).
- P3-S083 INTERPRETATION (restart and duplicates): after a restart the set is empty; a trade already handled keeps
  status OPEN or PARTIAL (P3-S080) and, unless an SL row in the accepted set exists by then, is exposed again, since
  the query reads neither `exit_reason` nor the 'EOD' row (L140-158); a second emergency order could then be placed
  for the same position. Within one process at most one emergency order is attempted per trade id, whatever its
  outcome.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; SBM L140-158, L171.

## 5. Guards against pending, rejected, cancelled, partially filled or executing protection and against other exit paths (D15, D16, each manager's own side)

Guards present and absent in P3's code only; the races across parts are P7's.

### 5.1 SmartTgtManager

- P3-S084 FACT (STM's guards before a modify): (a) the trade must be in `_tracked` (under `_lock`, STM L563-566);
  (b) a CO entry row must exist (L548-558): `get_co_entry_order_for_trade` selects `leg = 'ENTRY' AND variety = 'co'
  LIMIT 1` with no status predicate (core/state_store.py L2216-2236); (c) the tick-rounded new stop must still be an
  advance over the in-memory `current_sl` (L570-574); (d) a rate-limiter token (L581-589). STM reads no
  `trades.status`, no status, quantity or filled quantity of the CO row, no exit order (TGT, EOD) and no state of
  another exit path, and keeps no per-trade in-flight mark (P3-S049). Its only order-state guard is reactive: after
  the broker refuses a modify, a reason containing "already complete", "already cancelled", "already executed",
  "order complete", "order cancelled", "order rejected", "order not found" or "invalid order" (case-insensitive,
  L699-725) unregisters the trade (L664-680); any other refusal or an exception counts as a failure (L601-615,
  L682-697; P3-S039, P3-S043).
  Check (P3 CHECK A): CONFIRMED — STM L563-566, L548-558, L570-574, L581-589, L699-725, L664-680, L601-615, L682-697; core/state_store.py L2216-2236. Note: guard (c) applies to "LONG" and "SHORT" only (see P3-S036).
- P3-S085 FACT (other exit paths and STM): the non-test callers that end STM's tracking are OP's exit-fill handler
  (OP L2488-2515, for a CO_PLUS_TGT fill entry) and STM's own terminal path (L679); scripts/eod_cleanup.py deletes
  `smart_tgt_state` rows only (P3-S029). No other exit path (end-of-day square-off, structure exit, exit retry,
  reconciler) calls STM: outside STM, OP and main.py the non-test references to "smart_tgt" are configuration,
  state-store helpers, dashboards, comments, the reconciler's read-only M-2 comparison (orders/order_reconciler.py
  L4083-4104, A12's) and a backup-drill table list (git grep, D-07 exclusions).
  Check (P3 CHECK A): CONFIRMED — OP L2488-2515; STM L679; scripts/eod_cleanup.py L185; orders/order_reconciler.py L4081-4158 (check8 reads `smart_tgt_state` and the CO row and only logs; no write or modify). The grep also shows core/migrations.py L40, L117 (table lists), config/expected_managers.yaml L184-190, core/evidence_artefact_manifest.txt L80 and ops_dashboard logger/label lists; none calls STM. `stop()` (STM L222-223) also clears tracking, at shutdown.

### 5.2 BreakevenManager

- P3-S086 FACT (BEM's guards): its order-state guard is the lookup's status filter (P3-S066): an SL row that is
  PENDING, SUBMITTED, OPEN, PARTIAL, EXPIRED, UNKNOWN_IN_FLIGHT or trigger-pending is modified; a CANCELLED, COMPLETE
  or FAILED row, or no row, stops the move with a WARNING (L264-269). Other guards: `_tracked` membership (L196-198,
  L223-226, L313-315) and the milestone flags (L227-235). BEM reads no `trades.status`, no quantity of the SL row, no
  exit order and no state of another exit path; the only path that ends its tracking is OP's exit-fill handler, for
  every protocol (P3-S057).
  Check (P3 CHECK A): CONFIRMED — BEM L406-412, L264-269, L196-198, L223-235, L313-315; OP L2517-2526.

### 5.3 SlBreachMonitor

- P3-S087 FACT (SBM's guards): a trade is examined only in status OPEN or PARTIAL with `qty_filled > 0`; an SL row
  in OPEN, 'TRIGGER PENDING', SUBMITTED or PENDING with no `superseded_by` excludes it (P3-S073); a trade id already
  in `_fired_trade_ids` is skipped (P3-S082); only "LONG" and "SHORT" can breach (P3-S075). SBM reads no
  `exit_reason`, no `reconciliation_status`, no TGT or EOD order row and no state of another exit path (exit retry,
  end-of-day square-off, structure exit, the reconciler's emergency close); its `_lock` is private to the instance
  (L65) and serialises only its own passes.
  Check (P3 CHECK A): CONFIRMED — SBM L140-158, L106-107, L116-120, L65, L96-100.

### 5.4 The five protection conditions (D15) and other exit paths (D16), by manager

- P3-S088 INTERPRETATION (summary from P3-S084 to P3-S087; for BEM and SBM, what the code would do):

  | Condition | STM (modifies the CO stop) | BEM (modifies the SL row) | SBM (places an emergency exit) |
  |---|---|---|---|
  | protection pending (PENDING, SUBMITTED) | no status read; modify sent | row accepted; modify sent | counted as live; no exit |
  | protection rejected or failed | no status read; broker reason decides (P3-S084) | FAILED row skipped; 'REJECTED' is not a CHECK value | FAILED row counts as missing; exit placed |
  | protection cancelled | no status read; reason "already cancelled" / "order cancelled" unregisters | row skipped | counts as missing; exit placed |
  | protection partially filled (PARTIAL) | no quantity read | row accepted; modify sent with no quantity | counts as missing; exit for the whole `qty_filled` |
  | protection executing or executed (COMPLETE) | reason "already complete" / "already executed" unregisters | row skipped | counts as missing while the trade is OPEN or PARTIAL; exit placed |
  | another path closing the trade | no check; tracking ends only at the exit fill | no check; tracking ends only at the exit fill | EXITING trades not examined; an OPEN or PARTIAL trade with a resting exit is |

  No manager reads another's state: STM does not read BEM or SBM, BEM does not read `smart_tgt_state`, and SBM
  compares with `sl_initial` only (P3-S075). The registration gates keep STM (CO_PLUS_TGT) and BEM (LIMIT_TRIPLE) on
  different trades (OP L2174-2175, L2201-2240; P1's side); SBM's query has no protocol test (L140-158).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION summary consistent with P3-S084 to P3-S087 as checked; OP L2174-2175, L2204-2208; SBM L140-158.

## 6. Tracking and restore (A3, P3 side)

- P3-S089 FACT (STM: what ties a trade to the manager and to its protective order): in memory, `_tracked`
  (P3-S016), `_pending_modify` and `_inflight_futures` (P3-S048); stored, one `smart_tgt_state` row per tracked trade,
  inserted at registration, updated after each successful trail and deleted at unregistration (P3-S050), and removed
  by scripts/eod_cleanup.py step 3 when the trade is not OPEN or PARTIAL (P3-S029). No order id is stored: each modify looks up the CO entry
  row by trade_id (P3-S084 (b)) and modifies that row's `order_id` (STM L560, L597). At the exit fill OP copies the
  stored `trail_count` into `trades.sl_trail_count` before unregistering (OP L2488-2506; core/schema.sql L183).
  Check (P3 CHECK A): CONFIRMED — STM L265-280, L141-143, L283, L646, L316, L560, L597; scripts/eod_cleanup.py L185; OP L2488-2506; core/schema.sql L183.
- P3-S090 FACT (STM restore): the only restore is `start()` reading every `smart_tgt_state` row into `_tracked`, with
  `consecutive_failures` set to 0 (P3-S017), followed by the start-up LTP check (P3-S019 to P3-S021). Pending modify
  targets, in-flight futures and failure counts are not stored and not restored. The reconnect recompute (P3-S045) is
  not a restore: it works on trades already in `_tracked`.
  Check (P3 CHECK A): CONFIRMED — STM L173-204, L195; L789-828.
- P3-S091 INTERPRETATION (STM restore on the committed wiring): no registration writes rows (P3-S012) and step 3 of
  eod_cleanup deletes the rows of trades not OPEN or PARTIAL (P3-S029), so a restart normally restores nothing; whether the production
  database holds `smart_tgt_state` rows is UNKNOWN / NOT ESTABLISHED. For a restored trade, a modify that the broker
  applied but whose success was not stored (the process stopped between L596 and L646) leaves the older stop in the
  row; the code's own comment says the effect is at worst one wasted modify (L636-644).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION / UNKNOWN; STM L596-646, L636-644.
- P3-S092 FACT (BEM): `_tracked` and `_consecutive_failures` in memory only (P3-S053); the SL order is looked up at
  each move (P3-S066); nothing is stored and nothing is restored (P3-S068, P3-S069).
  Check (P3 CHECK A): CONFIRMED — BEM L96-98, L387-419; no store write.
- P3-S093 FACT (SBM): SBM tracks no trade; it derives the exposed set from the database at each pass (P3-S073). In
  memory it keeps `_fired_trade_ids`, `_ltp_cache`, `_token_map` and `_last_check_time` (P3-S070); its stored traces
  of an action (`trades.exit_reason = 'EMERGENCY_SL_TICK'`, `exit_price`, `exit_time` and the 'EOD' orders row,
  P3-S080) are never read back by SBM. Nothing is restored (P3-S083). P7 consolidates H31.
  Check (P3 CHECK A): CONFIRMED — SBM L63-67, L133-159, L250-288; no read of `exit_reason` or the 'EOD' row.

## 7. Configuration keys read (H29)

Search scope for every row: git grep (D-07 exclusions) of all non-test files, including ops_dashboard/, scripts/ and
reports/, for the attribute, `getattr` / `hasattr` / `setattr` strings, `.get("key")` / `["key"]`, keyword arguments
and SQL text. Production values: UNKNOWN / NOT ESTABLISHED for every row (no production configuration is in scope).
Key ownership stays with A02.

- P3-S094 FACT (system keys, `system.smart_tgt.*`; model core/config_loader.py L1671-1701, required on SystemConfig
  at L2018, `extra="forbid"` at L1686):

  | Key | Reader (file:line) | Code default or fallback | Committed value (config/system_config.yaml) |
  |---|---|---|---|
  | smart_tgt.enabled | OP L1746-1750 (`getattr(self._smart_tgt_config, "enabled", False)`, notification text only); ops_dashboard/backend/services/capacity.py L127, L304 (display, `.get("enabled", False)`); no STM reader (main.py passes the literal `enabled=True`, L2979) | required, no default (L1687); getattr fallback False at OP L1749 | true (L642) |
  | smart_tgt.trigger_pct | OP L2230 (argument of `register_trade`); capacity.py L305 (display) | required (L1688); validator 0 < v < 1 (L1693-1701) | 0.005 (L643) |
  | smart_tgt.step_pct | OP L2231; capacity.py L306 (display) | required (L1689); same validator | 0.003 (L644) |
  | smart_tgt.volume_dependent_trails | main.py L2986 -> STM L110 -> used at STM L397 | required (L1690); STM parameter default False (STM L97) | false (L645) |
  | smart_tgt.max_modify_failures | main.py L2987 -> STM L107 (`max(1, ...)`) -> used at STM L695, L771-773; capacity.py L307 (display) | 3 (L1691), no validator; STM parameter default 3 (STM L98) | 3 (L646) |
  Check (P3 CHECK A): CONFIRMED — core/config_loader.py L1671-1701, L1686, L1687-1691, L2018; config/system_config.yaml L641-646; OP L1746-1750; ops_dashboard/backend/services/capacity.py L127, L303-307; main.py L2986-2987; STM L97-98, L107, L110, L397, L695, L771-773. Search (all non-test files, every form) also finds only section labels in ops_dashboard/backend/services/audit.py L81 and config_view.py L48 (display grouping, no key read).

- P3-S095 FACT (strategy fields; strategies/schema.py): `smart_tgt_enabled` (required, L99),
  `smart_tgt_trail_trigger_pct` (default 0.005, L100) and `smart_tgt_trail_step_pct` (default 0.003, L101), validated
  0 < v < 1 (L236-242), have no reader outside the schema: the other hits are comments (core/schema.sql L722-723,
  orders/cnc_gtt.py L11). Committed: 13 of the 16 files in config/strategies/ set `smart_tgt_enabled: true`, 3 set
  false (positional_momentum_long, positional_sector_rotation, positional_swing_long), and all 16 set 0.005 and 0.003
  (git grep). `trailing_sl_enabled` (default False, L105), `trailing_sl_breakeven_trigger_pct` (60.0, L106),
  `trailing_sl_partial_lock_trigger_pct` (80.0, L107) and `trailing_sl_partial_lock_sl_pct` (40.0, L108), with no
  validator, are read at OP L2178 (`getattr(..., "trailing_sl_enabled", False)`) and OP L2190-2192, and
  `trailing_sl_enabled` also by core/config_auditor.py L217-237 and the start-up contradiction check at main.py
  L3429-3441 (A02's; the structure exit they protect is P4's); no committed strategy file sets any `trailing_sl_*` field (0 hits).
  Check (P3 CHECK A): CONFIRMED — strategies/schema.py L99-101, L105-108, L236-242; comments core/schema.sql L722-723, orders/cnc_gtt.py L11; config/strategies/: 16 files, 13 `smart_tgt_enabled: true`, 3 false (the three named), all 16 at 0.005 / 0.003, no `trailing_sl` key; readers OP L2178, L2190-2192, core/config_auditor.py L217-237, main.py L3429-3441.
- P3-S096 FACT (values with no configuration key): STM's `enabled=True` and `async_modify=True` are literals at
  main.py L2979 and L2982; `_MAX_HISTORY_CANDLES = 390` (STM L65) and the executor's `max_workers=2` (STM L144-147) are
  constants. BEM's `modify_max_retries` (3), `modify_retry_backoff_sec` (2.0) and `sl_limit_offset_pct` (0.005) and
  SBM's `mode` ("LIVE"), `check_interval_sec` (5.0) and `emergency_exit_buffer_pct` (0.01) are constructor defaults
  that no code sets (neither class is constructed, P3-S007, P3-S008). The A09 constants used here are DEFAULT_TICK
  0.05, DEFAULT_SL_LIMIT_OFFSET_PCT 0.005 and EMERGENCY_EXIT_BUFFER_PCT 0.01 (orders/price_math.py L27, L159, L124).
  Check (P3 CHECK A): CONFIRMED — main.py L2979, L2982; STM L65, L144-147; BEM L78-80; SBM L49-51; orders/price_math.py L27, L124, L159.
- P3-S097 INTERPRETATION (what the keys select on the committed configuration): `smart_tgt.enabled` does not gate
  STM: OP's registration gate (OP L2204-2208) does not read it and main.py passes `enabled=True` (L2979), so
  `enabled: false` would change only the order-placed notification text (OP L1746-1750) and the dashboards, although
  the YAML comment (config/system_config.yaml L642) and the model comment (core/config_loader.py L1687) say it makes
  OrderPlacer skip SmartTgt. The per-strategy `smart_tgt_*` values are read by no code, and the `smart_tgt_state`
  column comments name them as the source of `trigger_pct` and `step_pct` (core/schema.sql L722-723) while OP passes
  the system values (OP L2230-2231). (Correction applied from the P1 check, P1-M03: `smart_tgt.enabled` is read, at
  OP L1749 and by the dashboard.)
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; OP L2204-2208 (no `enabled` term), main.py L2979; every non-test reader of the key: OP L1749 (getattr, notification text) and ops_dashboard/backend/services/capacity.py L304 (display); none in STM, BEM, SBM, main.py or scripts (grep, all forms). Comments config/system_config.yaml L642, core/config_loader.py L1687; core/schema.sql L722-723; OP L2230-2231. See section D, point 5.

## 8. Locks, threads, callbacks, restart and errors (H30 to H32); precision and invalid values (C11)

### 8.1 Threads and locks (H30)

- P3-S098 FACT (STM: which thread runs what): the main thread runs construction, `set_instrument_cache`, `start()`
  with recovery and the start-up LTP check, and `stop()` (P3-S001, P3-S005, P3-S006, P3-S017, P3-S026); the
  candle-store timer thread runs `_on_candle_close`, `_process_candle` and `_submit_modify` (P3-S013, P3-S030,
  P3-S048); the two executor threads with the prefix "smart-tgt-modify" run `_drain_modify` -> `_modify_co_sl`, and
  from it `unregister_trade` on a terminal reason (P3-S039, P3-S048); the KiteTicker callback thread (data/live_feed.py
  L151, L522; `_on_reconnect` L378-424) runs `on_reconnect` -> `_recompute_on_reconnect` -> `_modify_co_sl`
  synchronously (P3-S044, P3-S045); OP's fill-handling threads run `register_trade` (P1's side) and
  `unregister_trade` (P4's side) (P3-S022, P3-S024).
  Check (P3 CHECK A): CONFIRMED — Thread attribution from the caller chains: main.py L2973-2989, L3976, L1752-1755; data/candle_store.py L113-117; STM L145-147; data/live_feed.py L151, L522, L378-424.
- P3-S099 FACT (STM: shared state and locks): `_pending_modify` is guarded by `_pending_lock` (L444-445, L457-458,
  L465-466); `_inflight_futures` is appended to and rebuilt with no lock by `_submit_modify` on the candle thread
  (L448-452) and snapshotted and rebuilt with no lock by `_flush_inflight` (L487-492), whose only caller is `stop()`
  on the main thread (L217). The broker call and the state-store calls of `_modify_co_sl` run outside `_lock`
  (L591-600, L645-652), and the INSERT of `register_trade` runs after `_lock` is released (L282-295). Each thread
  uses its own SQLite connection (core/state_store.py L215-225; the comment at L208 names STM's pool of at most 2).
  Check (P3 CHECK A): CONFIRMED — STM L444-445, L457-458, L465-466, L224-225, L448-452, L487-492, L217 (the only non-test caller of `_flush_inflight`), L548, L591-600, L645-652, L282-295; core/state_store.py L208, L215-225.
- P3-S100 INTERPRETATION (STM races, for P7): beside the concurrent modifies of one trade (P3-S049), a future
  appended on the candle thread while `stop()` rebuilds `_inflight_futures` can be left out of the rebuilt list, so
  the 5 s wait would not cover it (Python list semantics; reachable only during shutdown with a callback still
  running, since `stop()` first unregisters the callback, P3-S026).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION (list semantics); STM L215, L448-452, L487-492.
- P3-S101 FACT (BEM and SBM, as the code would run): BEM's `on_candle_close`, `_process_trade` and `_advance_sl` (with
  its sleeps and broker calls) would run on the candle-store timer thread and `register_trade` / `unregister_trade` on
  OP's fill threads; `_tracked` is accessed under `_lock` (L134-146, L161-164, L170-171, L183-184, L196-207, L223-235,
  L313-320), `_consecutive_failures` without it (L311, L349-350). SBM's `on_tick` would run on the live-feed consumer
  thread (P3-S071); `_ltp_cache` is written outside `_lock` (L88-90) and read under it (L112); `_check_breaches` holds
  `_lock` across the database query, the notifier send, the placement and the database write (L96-100, L103,
  L183-203, L221-237).
  Check (P3 CHECK A): CONFIRMED — BEM L134-146, L161-164, L170-171, L183-184, L196-207, L223-235, L313-320, L311, L349-350; SBM L88-90, L96-100, L112, L103, L183-203, L221-237.
- P3-S102 INTERPRETATION (blocking, if wired): an SBM pass would hold the live-feed consumer thread through the
  query, the alert and the placement. The dispatcher calls its subscribers one after another with no handler of its
  own (main.py L2964-2969), so an exception from SBM would skip the rest of that tick batch for the candle store and
  the shadow tracker and be logged CRITICAL by the live feed's handler (data/live_feed.py L602-618). BEM's sleeps would
  hold the candle-store timer thread likewise (P3-S065).
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION; main.py L2964-2969; data/live_feed.py L602-618.
- P3-M04 (H30; FACT): ST9 says the RLock "guards _tracked and _enabled" (STM L29), but `_enabled` is read without
  `_lock` at L167, L254, L308, L340 and L363 and written under it only in `disable()` (L230-231), which has no caller.
  Low materiality.
  (added at check: P3 CHECK section B)
  Resolution (Round 4 record, section 2, MISSED): UPHELD: ST9 says the RLock guards _enabled (STM L29); _enabled is read
  unlocked (L167, L254, L308, L340, L363). Low materiality.

### 8.2 Callbacks and their order

- P3-S103 FACT (callback order): the candle store runs its close callbacks in list order, each in its own `try`
  (data/candle_store.py L353-368). STM's `_on_candle_close` is appended at STM's construction (STM L150-151; main.py
  L2973-2988), before `_persist_candle` (main.py L3944), and `start()`'s second registration adds nothing because an
  equal callable is already listed (data/candle_store.py L197-201). STM selects trades by the candle's
  `instrument_token` (L366-370); BEM has no such selection (P3-S058). The reconnect lambda builds the tuple
  `(candle_store.mark_reconnect(ts), smart_tgt.on_reconnect(ts))` (main.py L2993; P3-S003), whose elements Python
  evaluates left to right (INTERPRETATION by language semantics), so the candle store's reconnect mark comes first.
  Check (P3 CHECK A): CONFIRMED — data/candle_store.py L197-201, L353-368; STM L150-151, L171; main.py L2973-2988, L3944, L2993; STM L366-370.

### 8.3 Restart (H31, P3 side)

- P3-S104 FACT (pointer): stopping is P3-S026 and P3-S027; restore is P3-S089 to P3-S093; the unchecked recovery is
  P3-S018. P7 consolidates H31 across parts.
  Check (P3 CHECK A): CONFIRMED — Pointer only.
- P3-M01 (H31, D16; restart and shutdown windows; INTERPRETATION on FACT): `stop()` clears `_tracked` but leaves
  `_enabled` True (STM L222-223), and `unregister_trade` returns False for an untracked id before its DELETE (STM
  L311-313, L316). In `_shutdown`, `smart_tgt.stop()` (main.py L1752-1755) runs before `order_reconciler.stop()`
  (L1761-1764) and `order_monitor.stop()` (L1773-1776); an exit fill that OP's exit-fill handler processes in that
  window (OP L2488-2515) copies the trail count but leaves the trade's `smart_tgt_state` row. At start-up the
  fill-map rehydration (main.py L3955) and `order_monitor.start()` (L3960) come before `smart_tgt.start()` (L3976), so
  an exit fill of a stored CO trade in that window also finds the trade untracked and leaves its row, which `start()`
  then recovers with no status check (P3-S018). The draft names only the failed-DELETE route (P3-S018, P3-S025).
  Reachable only for registered or recovered trades (P3-S012).
  (added at check: P3 CHECK section B)
  Resolution (Round 4 record, section 2, MISSED): UPHELD: STM.stop() clears _tracked (L222-223) and unregister_trade
  returns False for an untracked id before its DELETE (L311-316). Shutdown stops smart_tgt (main.py L1753) before the
  reconciler (L1762) and the monitor (L1774); start-up rehydrates and starts the monitor (L3952-3960) before
  smart_tgt.start() (L3976). An exit fill in either window leaves the smart_tgt_state row, recovered later with no
  status check. Reachable only with a registered or recovered trade (P3-S012). Adds to L1-026 and L1-031.

### 8.4 Errors (H32): caught, logged, alerted, retried, swallowed or propagated

- P3-S105 FACT (STM error paths, each to its final handler): (a) recovery read or conversion in `start()` (L173,
  L186-193): not caught in STM; main.py L3976 is unguarded, so the error leaves `main()` (P3-S005, P3-S018). (b)
  `register_trade`: a duplicate raises ValueError (L260-264); an INSERT failure propagates after the trade was added
  to `_tracked` (L265-280 before L282-295) and nothing removes it; both reach OP's handler, which logs CRITICAL
  "order_placer.smart_tgt_register_failed" and continues (OP L2233-2240). (c) `unregister_trade`: see P3-S024 (the
  caller's handler, OP L2510-2515, logs ERROR). (d) `_on_candle_close` / `_process_candle`: no handler; the candle
  store's per-callback handler logs ERROR and the remaining trades of that candle are skipped (P3-S030). (e)
  `_modify_co_sl`: no CO row -> ERROR and failure count without the threshold test (L549-558); rate-limiter exception
  -> WARNING and skip, no count (L581-589); broker exception -> ERROR with traceback, count, threshold test (L601-615);
  failed result -> terminal: INFO and unregister (L664-680), otherwise ERROR, count, threshold test (L682-697); state
  persist failure -> ERROR "SMART_TGT_TRAIL_DB_PERSIST_FAILED", swallowed (L653-662); an exception from the CO-row read
  or the tick rounding propagates to `_drain_modify`'s catch-all ERROR (L469-478) or, on the reconnect path, as in
  P3-S047. (f) threshold: CRITICAL log, callback None on the committed wiring (P3-S043). (g) `_submit_modify` after
  executor shutdown: dropped with no log (L453-458). (h) start-up LTP check: P3-S019 to P3-S021.
  Check (P3 CHECK A): CONFIRMED — Each path checked: STM L173, L186-193, L260-264, L265-295, L316, L372-373, L549-558, L581-589, L601-615, L664-697, L653-662, L469-478, L453-458; OP L2233-2240, L2510-2515; main.py L3976. (The terminal path's unregister DELETE, L679 -> L316, also propagates, as in (c).)
- P3-S106 FACT (BEM and SBM error paths, as the code would run): BEM: `register_trade` / `unregister_trade` raise
  only into OP's handlers (ERROR, OP L2194-2199, L2521-2526); `on_candle_close` catches every exception per trade
  (ERROR, no traceback, L176-180), including a ValueError of `calc_sl_limit_price` (P3-S063); the SL lookup turns any
  exception into ERROR "db_lookup_error" and None, then WARNING "no_sl_order" (L414-419, L264-269); `_tick_for`
  returns DEFAULT_TICK on any exception, with no log (L111-112); modify exceptions and refusals are logged ERROR and
  retried, then WARNING and a WARNING alert, a failed alert logged ERROR (P3-S063). SBM: no handler in `on_tick`,
  `_check_breaches` or `_get_exposed_trades` (P3-S076); `_tick_for` as BEM's (L79-80); a failed alert -> ERROR, the
  close proceeds (L196-203); every placement exception -> CRITICAL with no traceback and no retry (L238-242,
  P3-S079); a database write failure -> ERROR, rolled back, swallowed (L284-288).
  Check (P3 CHECK A): CONFIRMED — BEM L176-180, L414-419, L264-269, L111-112, L295-385; OP L2194-2199, L2521-2526; SBM L82-159 (no handler), L79-80, L196-203, L238-242, L284-288.

### 8.5 Precision and invalid values (C11)

- P3-S107 FACT (rounding at P3's call sites): STM rounds the new stop directionally (down for LONG, up for any other direction) to
  the instrument tick (P3-S041) and passes `symbol`, so the adapter snaps it again to the nearest tick
  (broker/zerodha_adapter.py L1109-1114); BEM rounds the trigger to the nearest tick and computes the limit with the
  tick (P3-S063), and the adapter snaps both again; SBM computes a marketable limit with the tick (P3-S077) and the
  adapter snaps it in `place_order` (L564-569). STM, OP and the adapter receive the same InstrumentCache object
  (main.py L2522, L2989, L3088); no code gives one to BEM or SBM, whose `_tick_for` then returns DEFAULT_TICK 0.05
  (BEM L106-107, SBM L74-75). No P3 path sends a quantity in a modify (STM P3-S037; BEM `quantity=None` at the
  adapter); SBM's emergency order uses the stored `qty_filled` (L111), not a broker position quantity.
  Check (P3 CHECK A): CONFIRMED — STM L754-757; ZA L1109-1114, L564-569; BEM L279-294; SBM L212-216; main.py L2522, L2989, L3088; BEM L106-107, SBM L74-75; ZA L1135 (`quantity=None` when qty not given); SBM L111. See section D, point 9.
- P3-S108 INTERPRETATION (invalid values; Python float semantics): BEM's and SBM's `_tick_for` map a NaN tick to
  DEFAULT_TICK (`NaN > 0` is False) but let +inf through (BEM L110, SBM L78). A NaN LTP passes SBM's `ltp <= 0`
  guards (L85, L113) and then compares False both ways, so no breach is declared (L117-120). A NaN target or entry
  passes BEM's 0.001 test (L128) and its distance test (L210) and gives a NaN progress that meets no threshold
  (L219-235), so no milestone fires. STM's NaN and infinity cases are P3-S035 and P3-S042.
  Check (P3 CHECK A): CONFIRMED — INTERPRETATION (float semantics); BEM L110, L128, L210, L219-235; SBM L78, L85, L113, L117-120.
- P3-M02 (C11, precision of the trail arithmetic; INTERPRETATION by float semantics): `_compute_target_sl` works in
  binary floats with no tolerance and truncates with `int()` (STM L508, L518, L522, L526), so at an exact step
  multiple the step count can be one short (entry 100.0, best 100.8: steps 0). Section 8.5 records the tick rounding
  and the NaN / infinity cases but not this (see the P3-S032 correction).
  (added at check: P3 CHECK section B)
  Resolution (Round 4 record, section 2, S032 and MISSED): UPHELD "as S032"; the record merges it with the P3-S032
  correction (same point). Carried here under its own ID (BRIEF_ASSEMBLY section 3, rule 2); the corrected text is at
  P3-S032.

## 9. Cited-only row FH-38 (CO L123-L133; any fact relied on, proved)

FH-38 is cited only (ledger Revision 2, row FH-38: for P3, "CO:123-133: the SL that SmartTgtManager._modify_co_sl
modifies; C9"). CO.execute is A10's entry-side code and is not studied again; the facts P3 relies on are proved here.

- P3-S109 FACT (the cited lines): inside a `try` (CO L122), `co_placed = self._adapter.place_order(symbol=symbol,
  side=side, qty=qty, price=entry_price, order_type="SL", intent=intent, tag=order_tag, trigger_price=sl_price,
  variety="co")` (CO L123-133; comments "CO uses SL order_type" L128 and "built-in SL bracket" L131); a BrokerError is
  re-raised (L134-135).
  Check (P3 CHECK A): CONFIRMED — CO L122-135 (L128, L131).
- P3-S110 FACT (facts relied on by P3, proved): (1) the cover order's stop is the `trigger_price=sl_price` of this
  single placement: CO.execute (CO L91-165) places no other order, and returns `entry_broker_order_id =
  co_placed.broker_order_id` with `sl_broker_order_id=""` ("OPC5: SL inside CO bracket", L158-159) and
  `order_protocol="CO_PLUS_TGT"` (L164). (2) OP stores that id as the ENTRY row with `order_type "SL"` and `variety
  "co"` for CO_PLUS_TGT (OP L4662, L4666-4675) and writes no SL row for an empty id (OP L4680). (3) That ENTRY row is
  the one STM's lookup selects (`leg = 'ENTRY' AND variety = 'co'`, core/state_store.py L2216-2236) and whose
  `order_id` STM modifies with `trigger_price` (STM L548, L560, L596-600; P3-S036, P3-S037). (4) With no SL row, a
  CO trade counts as exposed to SBM (P3-S074).
  Check (P3 CHECK A): CONFIRMED — CO L91-165 (one placement; L158-159, L164); OP L4662, L4666-4675, L4680; core/state_store.py L2216-2236; STM L548, L560, L596-600; SBM L149-155.
- P3-S111 FACT (context, not relied on): `sl_price` is CO.execute's parameter (CO L98), supplied by the entry side
  (A10's); CO's effect-telemetry comment says CO "is declared by 12/15 YAMLs and discarded at :949 (X6)" (L111-113),
  and whether CO_PLUS_TGT is reachable is P1's (P3-S012); the module docstring says CO "Does not modify the CO SL after
  placement (smart_tgt_manager's job)" (L42).
  Check (P3 CHECK A): CONFIRMED — CO L98, L111-113, L42.
- P3-S112 UNKNOWN / NOT ESTABLISHED (C9, the broker side): whether a trigger change addressed to the cover order's
  entry id with variety "regular" (P3-S037) moves the cover order's stop at the broker, and whether the broker gives
  that stop an order id of its own. Static evidence cannot settle it (broker evidence; lead: A04 OA-22, ledger
  L1-035).
  Check (P3 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED is the right label: ZA L1131-1137 shows the request only.

## 10. Inherited items, M1 records and the M2 pointer (ID -> statements)

Fields copied unchanged from ledger Revision 2 (ID, title, owner, classification, status, treatment); nothing is
reclassified. Each answer gives the A11 (P3) side only, with statement numbers.

### 10.1 New statements needed for the items

- P3-S113 FACT (L1-009, the OP4 import): OP imports `from core.ids import new_trade_id, truncate_tag_for_broker`
  (OP L232); the only other occurrence of `new_trade_id` in OP is the OP4 docstring line "trade_id assigned via
  core.ids.new_trade_id() inside place()" (OP L21) (grep of OP for every form). The trade id is assigned by
  OrderManager: `trade_id = new_trade_id()` (orders/order_manager.py L208; import L54; docstring OMgr2 L200).
  The name is imported and not used in OP (FACT). INTERPRETATION: `place()` (OP L871) obtains the id from
  `self._om.create_trade(...)` (OP L996), whose body assigns `trade_id = new_trade_id()` (OM L175, L208); so OP4's
  "assigned via core.ids.new_trade_id() inside place()" is right about the function and the outer call, and only omits
  that OM makes the call. (OP is A10's file; recorded at A11's side as the item asks.)
  (corrected at check: P3 CHECK A, P3-S113)
  Check (P3 CHECK A): CORRECTED (interpretation) — FACT parts confirmed: OP L232 (import), L21 (OP4 text), no other `new_trade_id` in OP; OM L54, L200, L208. The INTERPRETATION overstates: `place()` (OP L871) obtains the id from `self._om.create_trade(...)` (OP L996), whose body assigns `trade_id = new_trade_id()` (OM L175, L208); so OP4's "assigned via core.ids.new_trade_id() inside place()" is right about the function and the outer call, and only omits that OM makes the call. The import is unused in OP (FACT).
  Draft wording:
  > - P3-S113 FACT (L1-009, the OP4 import): OP imports `from core.ids import new_trade_id, truncate_tag_for_broker`
  > (OP L232); the only other occurrence of `new_trade_id` in OP is the OP4 docstring line "trade_id assigned via
  > core.ids.new_trade_id() inside place()" (OP L21) (grep of OP for every form). The trade id is assigned by
  > OrderManager: `trade_id = new_trade_id()` (orders/order_manager.py L208; import L54; docstring OMgr2 L200).
  > INTERPRETATION: the name is imported and not used in OP, and OP's OP4 docstring does not describe where the id is
  > assigned. (OP is A10's file; recorded at A11's side as the item asks.)
- P3-S114 FACT and INTERPRETATION (R-15, A11 side): among P3's files only BEM calls `calc_sl_limit_price` (BEM
  L281-283; STM imports nothing from orders/price_math.py, P3-S041; SBM imports `marketable_limit_price`, SBM L32-36).
  BEM sends the result as the modify's `price` with no check that it is positive (L281-294); the adapter snaps only a
  positive price (broker/zerodha_adapter.py L1111-1112) and passes any other value to the broker call (L1131-1137).
  INTERPRETATION: a non-positive limit from the helper (A09 PD-04's case) would be sent as it is; the broker's answer is
  UNKNOWN / NOT ESTABLISHED. BEM is dormant (P3-S010).
  Check (P3 CHECK A): CONFIRMED — BEM L281-294; STM imports (L50-59); SBM L32-36; ZA L1111-1112, L1131-1137; orders/price_math.py L208-210 (a SELL limit can round down to 0.0). UNKNOWN for the broker's answer.

### 10.2 Primary items (21)

- L1-004 A01 C36a — A configuration switch (smart_tgt.enabled) is overridden in code and used by nothing.
  Owner: A01 (L2979 against MAIN8); A10 (the placer never checks the switch) and A11 (the manager). Classification:
  ISSUE; FACT. Status: AGREED. Treatment: Group H (AGREED, 06-Nov-2026, with its exceptions).
  Answer [P3]: STM's own gates are `_enabled` (the literal True from main.py L2979; tested in `start`, `register_trade`,
  `on_reconnect` and `_on_candle_close`), `disable()` (no non-test caller), the duplicate check of `register_trade`,
  the selection of tracked trades by the candle's `instrument_token`, the trigger arming of `_compute_target_sl` and,
  at modify time, the CO-row lookup (`leg = 'ENTRY' AND variety = 'co'`), which is STM's only CO-only check; none
  selects which trades register (reworded at E4: Round 4 record, section 2, inherited items; draft wording: "none of
  them is a registration condition"; `_enabled` and the duplicate test act in `register_trade`, STM L254-264). On the
  committed wiring `_enabled` stays True and the deciding gate is OP's
  CO_PLUS_TGT registration gate, which no entry reaches: P3-S001, P3-S011, P3-S012, P3-S017, P3-S022, P3-S028,
  P3-S030, P3-S031, P3-S044, P3-S084, P3-S097.
- L1-005 A01 C37 — A failing optional feature can leave half its wiring in place.
  Owner: A01 wiring; A18, A08, A06, A05 and A11 for the internals. Classification: ISSUE; FACT, INTERPRETATION.
  Status: AGREED. Treatment: Group B (AGREED, 06-Nov-2026).
  Answer [P3]: `on_reconnect` snapshots the tracked ids and runs `_recompute_on_reconnect` for each, which recomputes
  best_price from up to 390 closed candles and may send a modify synchronously on the KiteTicker thread; a failure
  part-way leaves the earlier trades recomputed, the failing one partly, the rest untouched, with nothing recorded and
  no second run for that disconnect: P3-S003, P3-S044, P3-S045, P3-S046, P3-S047, P3-S103.
- L1-009 A01 M-44 — Consumer map (AUDIT flow 14)
  Owner: A01; A11, A10. Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only).
  Status: n/a (MATCH). Treatment: n/a (MATCH).
  Answer [P3]: SBM has no non-test importer or constructor; nothing registers its `on_tick` with the live feed or the
  tick dispatcher and nothing calls `set_token_map`, so even a constructed instance would cache no LTP; its docstring's
  "Wired into the tick dispatcher" is intent only: P3-S008, P3-S009, P3-S010, P3-S071, P3-S072. The unused
  `new_trade_id` import: P3-S113.
- L1-010 A02 T-14 — Strategy fields that are configured and that nothing reads (A02's part of the A07 handoff)
  Owner: A02 (fields and files); A06, A07, A10, A11 (consumers). Classification: ISSUE; FACT; OPEN QUESTION. Status:
  AGREED. Treatment: Batch T3 group G3 (AGREED, 09-Nov-2026).
  Answer [P3 side; P6 answers the shadow tracker's fields]: the three `smart_tgt_*` strategy fields have no reader;
  STM receives the system values `smart_tgt.trigger_pct` and `step_pct` through OP L2230-2231 instead, and its
  `enabled` is the literal True. BEM's units (`trailing_sl_*`, percent of the target distance, divided by 100 or
  compared with a percentage inside BEM) are read only at OP L2178 and L2190-2192, behind a gate that cannot open:
  P3-S054, P3-S055, P3-S061, P3-S094, P3-S095, P3-S097.
- L1-015 A02 K-28 — `smart_tgt.enabled`: the required master switch reaches no acting consumer
  Owner: A02 (key); A01 (L2979); A10 (placer); A11 (manager). Classification: ISSUE; FACT. Status: AGREED. Treatment:
  Batch T5 group G1 (AGREED, 09-Nov-2026).
  Answer [P3]: no A11 module reads `smart_tgt.enabled`; its readers are OP L1749 (A10's file; notification text only)
  and the dashboard (display). In practice the trail is on for a trade registered through OP's CO_PLUS_TGT gate
  (never reached on the committed wiring) or recovered from `smart_tgt_state`, and nothing turns it off (`disable()`
  has no caller): P3-S001, P3-S011, P3-S012, P3-S017, P3-S028, P3-S094, P3-S097 (P1-M03 correction applied).
- L1-026 A03 Q-12 — Memory changes before unwrapped store calls (smart target), a memory-only removal (gate), and an
  unused delete
  Owner: A11 (smart target), A07 (gate); A03 (the methods). Classification: ISSUE; FACT; INTERPRETATION. Status:
  AGREED. Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026).
  Answer [P3]: `register_trade` adds the trade to `_tracked` before an unwrapped INSERT (a failure leaves the trade
  trailed in memory with no row); `unregister_trade` removes it from memory before an unwrapped DELETE (a failure
  leaves a row that the next restart recovers); a successful trail changes memory before the UPDATE, whose failure is
  logged and swallowed (memory ahead of the row): P3-S022, P3-S023, P3-S024, P3-S025, P3-S040, P3-S105; and P3-M01
  (the shutdown and start-up windows in which an exit fill leaves the row; added at check, Round 4 record, section 2).
- L1-030 A03 R-34 — Kill-switch flatten writes and dormant classes
  Owner: A13; A11. Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only). Status:
  n/a (MATCH). Treatment: n/a (MATCH).
  Answer [P3]: BEM's SQL is one SELECT of the SL order id (P3-S066); SBM's are the exposed-trades SELECT (P3-S073) and,
  in one transaction, an UPDATE of `trades` and an INSERT into `orders` (P3-S080). Neither class is constructed by
  non-test code: P3-S007, P3-S008, P3-S010.
- L1-031 A03 U-06 — `eod_cleanup.py` step 3 deletes `smart_tgt_state` rows of trades that are not terminal
  Owner: A12 (the rule); A11 (smart-target manager); A03 (the DELETE). Classification: ISSUE; FACT; INTERPRETATION.
  Status: AGREED. Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026).
  Answer [P3]: STM relies on the rows only for restart recovery; after the delete a running STM keeps trailing in
  memory, its UPDATEs and DELETE match nothing, and after a restart the trade is not recovered, so its trail stops:
  P3-S017, P3-S029, P3-S051, P3-S089, P3-S090, P3-S091; and P3-M01 (the shutdown and start-up windows; added at check,
  Round 4 record, section 2).
- L1-035 A04 OA-22 — Varieties: `modify_order` always sends "regular" while the design trails a cover order's stop
  through it; `cancel_order` defaults to "regular" for callers that pass no v…
  Owner: A04 (the methods); A10 (CO activation), A11 (the trail). Classification: ISSUE; FACT; INTERPRETATION. Status:
  AGREED. Treatment: A04 treatment group TG14 (AGREED, 13-Nov-2026).
  Answer [P3]: the trail sends no variety; the adapter sends "regular" against the cover order's entry id; STM uses
  `.success` (memory, then `smart_tgt_state`) and `.reason` (terminal keywords -> unregister; otherwise a failure
  count and, at the threshold, a CRITICAL log); whether the broker accepts it is UNKNOWN: P3-S037, P3-S039, P3-S040,
  P3-S043, P3-S105, P3-S110, P3-S112.
- L1-040 A04 RD-12 — `get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some
  callers read the 0.0 as a price; a requested symbol missing from the answer…
  Owner: A04 (part RD, the convention); A11 (smart-target manager), A12 (G5b) and A07 (screener) for the callers'
  handling (boundary; part CS maps the callers). Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED.
  Treatment: A04 treatment group TG15 (AGREED, 13-Nov-2026).
  Answer [P3 side; P5 answers the CNC GTT monitor]: `_startup_ltp_check` reads the quote's price with no test for
  0.0; a 0.0 price makes every LONG trade's stop look breached (CRITICAL) and every SHORT trade's "OK"; it writes
  nothing either way: P3-S019, P3-S020, P3-S021.
- L1-044 A04 CS-04 — Two callers decide an order's state from substrings of the cancel or modify `reason` text, with
  lists that differ
  Owner: A12 (the reconciler's markers) and A11 (the smart-target manager's keywords); boundary issue; A04 for the
  untyped `reason` (OA-20). Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A04 treatment
  group TG17 (AGREED, 13-Nov-2026).
  Answer [P3]: eight case-insensitive substrings ("already complete", "already cancelled", "already executed", "order
  complete", "order cancelled", "order rejected", "order not found", "invalid order") mark a refusal as terminal and
  unregister the trade; any other refusal is a counted failure; BEM classifies nothing: P3-S039, P3-S064, P3-S084,
  P3-S105.
- L1-047 A04 RL-04 — The target manager takes its own `order` token before the adapter's `modify_order` takes another:
  two tokens for one broker request, and the two wait failures are counte…
  Owner: A11 (the manager's own `acquire`); A04 (the bucket's accounting, RL1). Classification: ISSUE; FACT;
  INTERPRETATION; HISTORICAL. Status: AGREED. Treatment: A04 treatment group TG19 (AGREED, 13-Nov-2026).
  Answer [P3]: STM acquires "order" at L583 before the broker call; a failed wait (either exception class) is a WARNING
  and a skipped trail with no failure count, while the adapter's own failed wait inside the call is counted as a
  failure: P3-S038, P3-S084, P3-S105.
- L1-053 A04 CG-11 — The slippage module says it "Does not handle live mode", yet its three private rounding helpers
  are Live order-path code, imported under their underscore names by the sm…
  Owner: A04 (the slippage module); A11 (the smart-target manager's import). Classification: ISSUE; FACT;
  INTERPRETATION; HISTORICAL. Status: AGREED. Treatment: A04 treatment group TG27 (AGREED, 13-Nov-2026).
  Answer [P3]: STM imports `_round_down_to_tick` (used for LONG) and `_round_up_to_tick` (any other direction), for the
  new trail trigger only: P3-S041, P3-S107.
- L1-058 A05 CA-01 — Live candle volume: the store sums each tick's `volume` argument (FIX-135), against LF11's "not
  tracked" and comments that still say "always 0"; in LTP mode every real c…
  Owner: A05 (the store and the dispatcher's value); A01 (the dispatcher in `main.py`); A11 (the volume-dependent trail,
  switched off); A18 (PB-01's choice). Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL. Status: AGREED.
  Treatment: A05 treatment group TG4 (AGREED, 17-Nov-2026).
  Answer [P3]: the volume branch reads `candle.volume` and does nothing; the switch is false at the committed value;
  no trail decision reads volume: P3-S030, P3-S034, P3-S094.
- L1-059 A05 CA-05 — Synthetic flat candles are made as FIX-020 intends, but they continue without limit and with no
  session check, stay in the 500-candle history until they can push out eve…
  Owner: A05 (the store); A11 (the consumers' treatment of synthetic candles); A01 (the process's daily run length).
  Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL. Status: AGREED. Treatment: A05 treatment group TG6 (AGREED,
  17-Nov-2026).
  Answer [P3 side; P4 answers the structure exit]: neither the trail nor the recompute reads `is_synthetic`; a
  synthetic candle can move best_price only while it is None, and the recompute's 390 candles can be synthetic or
  older than the registration; BEM would not distinguish them either: P3-S030, P3-S034, P3-S046, P3-S060.
- L1-060 A05 CA-11 — Reconnect: the open candles are discarded at the first attempt, as LF7, LF16 and G6 intend; the
  gap minutes become synthetic candles and nothing is backfilled, against G…
  Owner: A05 (the store); A11 (the smart target's recompute); A01 (the reconnect lambda). Classification: ISSUE; FACT;
  INTERPRETATION; HISTORICAL. Status: AGREED. Treatment: A05 treatment group TG6 (AGREED, 17-Nov-2026).
  Answer [P3]: the recompute reads up to 390 closed candles of the trade's token from the store's history and takes
  their extreme as best_price, whatever their origin; synthetic gap candles carry the previous close: P3-S034,
  P3-S045, P3-S046.
- L1-062 A05 IN-03 — Other values `load` lets through without notice: negative tokens, any `exchange` text,
  unrecognised `is_fno` text read as False, `nan` and `inf` ticks, and repeated symb…
  Owner: A05 (the load); A04 and A11 (their guard forms); part IR (what the writer can produce). Classification: ISSUE;
  FACT; INTERPRETATION. Status: AGREED. Treatment: A05 treatment group TG11 (AGREED, 17-Nov-2026).
  Answer [P3]: STM's guard is `tick_size <= 0` -> fallback 0.05, which NaN and infinity pass; BEM's and SBM's guard is
  `tick and tick > 0` -> DEFAULT_TICK, which NaN fails and +inf passes; no code gives BEM or SBM a cache: P3-S041,
  P3-S042, P3-S063, P3-S107, P3-S108.
- L1-068 A05 XC-06 — Three consumers are documented as fed by the live feed or its candles, but nothing constructs
  them: the shadow engine's and the breach monitor's docstrings say "on_tick…
  Owner: A09 (the shadow engine); A11 (the breach monitor and the breakeven manager); A01 (the dispatcher's wiring); A15
  (the registry); A05 (the feed and the candle store as their producers, interface only). Classification: ISSUE; FACT;
  HISTORICAL. Status: AGREED. Treatment: A05 treatment group TG8 (AGREED, 17-Nov-2026).
  Answer [P3]: SBM's docstring says "Wired into the tick dispatcher in main.py" (SBM L13) and BEM's usage text says
  "candle_store fires: mgr.on_candle_close(candle)" (BEM L68); the code constructs neither and registers neither, the
  dispatcher calls only the candle store and the shadow tracker, and the registry marks both `expected-absent`, which
  matches the code and BEM's own "LATENT" note (BEM L394-396): P3-S007, P3-S008, P3-S010, P3-S015, P3-S058, P3-S071.
- L1-083 A09 PD-02 — `DEFAULT_TICK`'s comment confines the constant to the case where "a caller has no cache wired
  (recovery paths, tests)", while live exit paths whose caller holds an adapt…
  Owner: A09 (the constant and its comment); A10 and A12 (the calls that pass no tick or the constant; handoff); A04
  (the snap; OA-36, CG-12). Classification: ISSUE (minor), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE
  part: the comment confines the constant to the case where "a caller has no c… Status: OPEN QUESTION. Treatment: A09
  batch 2, group PD-B, T3: treatment OPEN (Open Issues Register A09-38).
  Answer [P3]: STM's literal 0.05 (its own, not DEFAULT_TICK) applies when no cache is wired, the symbol is missing,
  the cached tick is zero or negative, or the comparison raises, and only for the new trail trigger; BEM and SBM fall
  back to DEFAULT_TICK in the same cases plus a NaN tick, for the modify's trigger and limit (BEM) and the emergency
  limit (SBM): P3-S041, P3-S063, P3-S077, P3-S107.
- L1-087 A09 PD-28 — Helper calls inside classes that no non-test code constructs (A09-AP-18)
  Owner: MATCH (A09 side): no A09-side difference arises from these calls; whether the classes were meant to run, and
  their reachability, are A11's (handoff). Owner A11 (the classes); A09 (the helpers). A09-AP-18; PD-04; PD-05.
  Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only). Status: n/a (MATCH).
  Treatment: n/a (MATCH).
  Answer [P3]: neither class is constructed or reached by any dynamic route; their A09 helper calls (BEM
  `round_to_tick` and `calc_sl_limit_price` at L280-283, SBM `marketable_limit_price` at L214-216) are reachable only
  through those classes, and their public extras
  (`tracked_ids`, `set_token_map`, `fired_count`, `reset_fired`) have no non-test caller; orders/structure_exit_manager.py
  only mirrors BEM in comments: P3-S007, P3-S008, P3-S009, P3-S010, P3-S057, P3-S063, P3-S066, P3-S071, P3-S077,
  P3-S082.
- L1-094 A10 AL-06 — The two post-fill registrations: the breakeven registration's guard reads a `strategy_obj` that
  `_FillEntry` cannot hold, so it can never be true even with a manager wir…
  Owner: A10 (the guard, the registration conditions, `_FillEntry`); A11 (the managers' behaviour); A01 (the wiring,
  C36a unchanged); A02 (the key and the strategy fields, K-28 and T-14 unchanged); A05 (token 0, IN-02 unchanged).
  Classification: ISSUE, with a MATCH part. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) the breakeven guard's
  `strategy_obj` condition can never hold, so FIX-13… Status: OPEN QUESTION. Treatment: A10 batch 8, item 4, T3:
  treatment OPEN (Open Issues Register A10-39); its finalised Phase 2 consideration carried forw…
  Answer [P3]: BEM.register_trade skips a target within 0.001 of entry, ignores a repeat, and stores the values
  unchecked (direction, percentages); STM.register_trade raises on a repeat, stores the values unchecked (token 0
  included) and inserts the row; neither checks the protocol: P3-S014, P3-S022, P3-S023, P3-S054, P3-S055, P3-S056.

### 10.3 Added side only (another part answers first)

- L1-025 A03 Q-09 — Status setters without a from-state predicate or a match check (GTT, PB-01, retest, innings, order
  reconciliation), and the GTT legs update against its caller's "ACTIVE"…
  Owner: A03 (setters); A11 (GTT, innings, smart target), A18 (PB-01), A08 (retest), A12 (order reconciliation
  status). Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A03 treatment group TG5 (AGREED,
  11-Nov-2026).
  P3 side [P5, P6 first]: STM's UPDATE and DELETE of `smart_tgt_state` match on trade_id only, with no from-state
  predicate or row-count check, so a late trail can overwrite a more advanced stored stop or write nothing after a
  removal; SBM's trades UPDATE has a status predicate (OPEN, PARTIAL) but no row-count check: P3-S049, P3-S050,
  P3-S051, P3-S080, P3-S081.
- L1-091 A10 AS-01 — Protocol selection: the strategy files' `order_protocol` (13 of 16 CO_PLUS_TGT) is validated but
  read by no placement code; every entry takes the OrderPlacer's unwired d…
  Owner: A10 (the selection, OP L961, and the absent reader); A02 (the field's definition, A02 T-14 unchanged); A07
  (the field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the adapter, OA-22 unchanged); A11
  (the sma… Classification: ISSUE. FACT (the wiring and the absent reader); HISTORICAL (the sources); INTERPRETATION
  (no effect of the strategy field). Basis: the sources confli… Status: OPEN QUESTION. Treatment: A10 batch 4, item
  1, T3: treatment OPEN (Open Issues Register A10-17); its finalised Phase 2 consideration carried forw…
  P3 side [P1 first]: what the manager then does: registration (P3-S022, P3-S023), trailing and the modify (P3-S030 to
  P3-S043), reconnect (P3-S044 to P3-S047), guards (P3-S084, P3-S085); on the committed wiring no trade arrives
  (P3-S011, P3-S012).

### 10.4 Table L3 row with a P3 side

- FH-05 (P1, P3): manager registrations after the handoff in `_handle_entry_fill` (BEM OP:2172-2199; STM
  OP:2201-2240). P3 side (what the managers do with the registrations): P3-S022, P3-S023, P3-S054, P3-S055, P3-S056.
  FH-38 (cited only): section 9 (P3-S109 to P3-S112).

### 10.5 M1 records (each keeps its topic, ID, owner, classification and status)

- R-07 A03 R-14 — UNKNOWN / NOT ESTABLISHED | UNKNOWN / NOT ESTABLISHED (no treatment). "UNKNOWN: `LIMIT 1` and
  single-row reads of a trade's ENTRY or SL order without ORDER BY". Owner text: A10 (multiplicity); A13, A11.
  A11 side (P4 adds): STM's CO-row read (P3-S051), BEM's SL-row read (P3-S066, P3-S067) and SBM's product subquery
  (P3-S073) each take `LIMIT 1` with no ORDER BY. The record stays UNKNOWN: whether a trade can have several such rows
  is A10's multiplicity question.
- R-13 A05 CA-14 — ISSUE; FACT; HISTORICAL | AGREED. "Documents and comments about the candle store that do not
  describe the code: LF11 to LF14, the "always 0" comments, the module's "Single source of tr…". Owner text: A05; A15
  (the registry's references); A02 and A11 (their comments). A11 side: STM's comments "Currently CandleData.volume is
  always 0 (LF11)" (STM L109, L384-385) against the store's summed volume: P3-S034.
- R-15 A09 PD-04 — ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISS | OPEN QUESTION. "`calc_sl_limit_price`'s
  "Always > 0 for a positive trigger" fails for a SELL trigger below about 0.0503 at the default offset and tick; its
  "Raises"…". Owner text: A09 (the helpers); A02 (the loader's caps), A10, A11 and A12 (the callers), interface. A11
  side (P4, P1 add): P3-S063, P3-S114.
- R-24 A02 K-67 — MATCH (AUDIT table; not in AFR). "`smart_tgt` (L641; 5)". Owner text: A10, A11. A11 side: the five
  keys, their readers and values: P3-S094, P3-S097.
- R-30 A03 Q-32 — MATCH (AUDIT table; not in AFR). "Smart-target trail persistence and restart". Owner text: A11; A03.
  A11 side: P3-S017, P3-S018, P3-S040, P3-S050, P3-S089, P3-S090, P3-S091.
- R-40 A04 CS-28 — MATCH (AUDIT table; not in AFR). "Broker calls in the two A11 modules that no non-test code
  constructs (`orders/breakeven_manager.py`, `orders/sl_breach_monitor.py`)". Owner text: A11. A11 side: BEM's
  `modify_order` (P3-S063, P3-S064) and SBM's `place_order` (P3-S077, P3-S078); both dormant (P3-S010).
- R-42 A04 CG-27 — MATCH (AUDIT table; not in AFR). "The tick helpers' behaviour on the Live paths (FIX-014,
  FIX-181)". Owner text: A04 (A11 for the smart-target guard). A11 side: P3-S041, P3-S042, P3-S107.
- R-43 A05 CA-25 — MATCH (AUDIT table; not in AFR). "The read API". Owner text: A05; A11 (the caller). A11 side (P4
  adds): STM's registration of its close callback and its history read for the recompute: P3-S002, P3-S045, P3-S046,
  P3-S103.
- R-44 A07 XS-19 — MATCH (AUDIT table; not in AFR). "`order_protocol` and A07 (A04 OA-22's A07 side)". Owner text:
  MATCH (A07's side): A07 neither reads nor checks the field, and no source says it should; the placer's use is A04's
  and A10's (OA-22 not counted again). Owner A07 (the absence); A04, A10, A11 (OA-22's owners). INH A04 O… A11 side:
  STM is reached only through OP's CO_PLUS_TGT gate, which no entry reaches; the trail's variety is P3-S037:
  P3-S011, P3-S012, P3-S037.
- R-52 A10 AX-04 — MATCH (AUDIT table; not in AFR). "`smart_tgt.trigger_pct` and `step_pct` read without a fallback
  (OP L2230-L2231; the A10-AP-04 remainder)". Owner text: MATCH (the consumer side of the two keys). The
  `smart_tgt.enabled` half of A10-AP-04 is held by part AL (A10-AP-34; A02 K-28: AL-06 (ii)) and AS-11 (iii); the
  liquidity and drift half by AE-12. Categories examined: inte… A11 side (P1 adds): STM stores the two values
  unchecked and arms and steps the trail with them: P3-S022, P3-S031, P3-S094.
- R-53 A10 AX-07 — MATCH (AUDIT table; not in AFR). "The placer's `breakeven_manager` (A05 XC-06's A10 side)". Owner
  text: MATCH (A10 side of XC-06): the placer's reference stays `None`, as the later "expected-absent" texts and the
  manager's own comment state; the guard's second unreachable condition (`strategy_obj`, which `_FillEntry` cann… A11
  side (P1 adds): P3-S007, P3-S053, P3-S055.
- R-09 A04 OA-16 (added side; P2 first) — ISSUE; FACT; INTERPRETATION; OPEN QUESTION | AGREED. "The protection band
  is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the
  adapter without it…". Owner text: A04 (the chokepoint's default); A10, A11, A12, A13 (each caller's order type and
  fallback). P3 side: SBM's emergency order passes no `market_protection` and is a marketable LIMIT; its MARKET
  fallback is unreachable; STM and BEM send modifies only: P3-S077, P3-S078, P3-S079.

### 10.6 M2 pointer and Open Issues Register entries met

- M2, A05 HA-03 (whether a consumer mixes live and historical candles is "its owner's (A08, A11, A18)"): STM reads only
  the candle store's own closed candles (live and synthetic), through its close callback and its history read for the
  recompute; it reads no broker historical candles; BEM would read the callback's candle only: P3-S013, P3-S030,
  P3-S045, P3-S046, P3-S058.
- Open Issues Register entries met (cited only; they stay with their topics): A04-26 (OA-22; L1-035), A05-14 and A05-20
  (CA-01; L1-058), A05-21 (CA-05; L1-059), A05-22 (CA-11; L1-060), A05-55 (XC-06; L1-068), A09-38 (PD-02; L1-083),
  A10-17 (AS-01; L1-091), A10-39 (AL-06; L1-094), A05-02 (IN-09: the tick fallback for a missing symbol, P3-S041, and
  OP's token 0 on a cache miss, P3-S014).

## 11. UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification)

### 11.1 What static repository evidence cannot establish (H34)

- P3-S115 UNKNOWN / NOT ESTABLISHED (production state): whether the production database holds `smart_tgt_state` rows
  that `start()` would recover, and every production configuration value of section 7 (P3-S012, P3-S091, P3-S094).
  Needs the production database and configuration.
  Check (P3 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED; correct.
- P3-S116 UNKNOWN / NOT ESTABLISHED (broker behaviour of the trail): whether a trigger change addressed to the cover
  order's entry id with variety "regular" moves the cover order's stop; whether that stop has its own order id; the
  reason texts the broker returns for refused modifies (on which the terminal-keyword test depends); what the broker
  does with a trigger above the last close (LONG) or below it (SHORT); and how it orders two modifies of one order
  sent close together (P3-S032, P3-S037, P3-S039, P3-S049, P3-S112). Needs broker evidence (A04's side).
  Check (P3 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED; correct.
- P3-S117 UNKNOWN / NOT ESTABLISHED (BEM and SBM at run time): no run-time behaviour of either class is established,
  because neither is constructed (P3-S010); in particular the broker's answer to a non-positive limit from BEM
  (P3-S114) and to SBM's emergency LIMIT (P3-S078).
  Check (P3 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED; correct.
- P3-S118 UNKNOWN / NOT ESTABLISHED (data shapes): whether the instrument cache can hold a NaN or infinite tick (A05
  IN-03; P3-S042, P3-S108), whether `get_quote` returns 0.0 for a held symbol in practice (A04 RD-12; P3-S021), and
  whether a trade can have more than one ENTRY row with variety 'co' or more than one SL row in an accepted status
  (R-07, A10's multiplicity; P3-S051, P3-S067).
  Check (P3 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED; correct.

### 11.2 Points for the AUDIT (actual against intended; no classification)

Each point names the code fact and the intent source to compare; KNOWN DEFECT is not proposed for any (condition (c)
fails for every STM trade path and every BEM and SBM path, P3-S010, P3-S012).

- P3-AP01 `smart_tgt.enabled` gates nothing (literal True, OP gate without the key) against the YAML and model
  comments that say it skips SmartTgt (P3-S001, P3-S097; L1-004, L1-015).
- P3-AP02 STM receives no trade on the committed wiring (OP's CO_PLUS_TGT gate, every entry LIMIT_TRIPLE) against the
  design that CO trades are trailed (CO L42; STM docstrings) (P3-S011, P3-S012; L1-091).
- P3-AP03 The trail's distance is an absolute value, so an adverse move can produce an advancing stop above entry
  (LONG) or below entry (SHORT), against "moves this fraction toward target" (config/system_config.yaml L643)
  (P3-S033).
- P3-AP04 A trailed stop lands within one step of the best high or low and can sit beyond the candle's close, with no
  comparison with the close or an LTP (P3-S032).
- P3-AP05 The reconnect recompute reads up to 390 candles, including candles before registration and synthetic ones
  (P3-S046; L1-059, L1-060).
- P3-AP06 Concurrent modifies of one trade (two executor workers, or a worker and the reconnect thread) with
  last-handled-success-wins in memory and in `smart_tgt_state`; the unlocked `_inflight_futures` list (P3-S049,
  P3-S100).
- P3-AP07 Terminal classification by eight reason substrings, including "invalid order", against the reconciler's own
  markers (P3-S039; L1-044).
- P3-AP08 Two rate-limiter tokens per trail, and the two wait failures handled differently (P3-S038; L1-047).
- P3-AP09 The trail goes out with variety "regular" against the cover order's entry id (P3-S037, P3-S112; L1-035).
- P3-AP10 The start-up LTP check writes and changes nothing and reads a 0.0 price as a price (LONG CRITICAL, SHORT
  "OK") (P3-S019 to P3-S021; L1-040).
- P3-AP11 The two rounding docstrings disagree; the code follows L731-732 (P3-S041; L1-053, L1-083).
- P3-AP12 Memory changes before unwrapped store calls at registration and unregistration; a swallowed persist
  failure after a trail (P3-S023, P3-S025, P3-S040; L1-026).
- P3-AP13 `smart_tgt_state` UPDATE and DELETE with no from-state predicate or row-count check; eod_cleanup step 3
  removes rows of trades not OPEN or PARTIAL while STM keeps trailing (P3-S029, P3-S051; L1-025, L1-031).
- P3-AP14 The CRITICAL threshold has no wired callback and STM has no notifier: the alert exists only as a log line
  (P3-S043, P3-S052).
- P3-AP15 OP's comment "smart_tgt tolerates 0 (LTP lookup fallback)" against STM, which has no such fallback
  (P3-S014).
- P3-AP16 BEM: no instrument filter in `on_candle_close` (P3-S058, P3-S059), against BM5 (L16) and the per-trade
  design.
- P3-AP17 BEM: the SL lookup accepts PARTIAL, EXPIRED, UNKNOWN_IN_FLIGHT, PENDING and SUBMITTED rows, excludes a
  'REJECTED' the CHECK does not allow, and has no ORDER BY (P3-S066, P3-S067; R-07).
- P3-AP18 BEM: the breakeven stop is the entry price exactly; the thresholds are unordered and unvalidated (P3-S054,
  P3-S061, P3-S062).
- P3-AP19 BEM: retries sleep on the calling thread; no terminal classification; comments about the adapter's symbol
  snapping and the BM8 call form do not match the code (P3-S064, P3-S065).
- P3-AP20 BEM: the registration gate cannot open (`strategy_obj` is not a `_FillEntry` slot) (P3-S055; L1-094,
  A10's).
- P3-AP21 BEM: no persistence and no restore (by its own design text, BM6 and L27) (P3-S068, P3-S069).
- P3-AP22 SBM: the breach test uses `sl_initial`, not the current stop (P3-S075).
- P3-AP23 SBM: the docstrings' `reconciliation_status` conditions are not in the SQL; its live-SL status list omits
  PARTIAL, UNKNOWN_IN_FLIGHT and TRIGGER_PENDING; CO trades and the LIMIT_TRIPLE window before the SL row count as
  exposed (P3-S073, P3-S074).
- P3-AP24 SBM: the alert says "fired" at ERROR severity before placement (docstring: CRITICAL), and the order is a
  marketable LIMIT (docstring: MARKET); the MARKET fallback is unreachable (P3-S077, P3-S079; R-09).
- P3-AP25 SBM: the writes set exit fields before any fill without a status change, and the orders row records
  'MARKET' and 'MIS' literals with no price (P3-S080, P3-S081).
- P3-AP26 SBM: the de-duplication set is permanent for the process and lost on restart; a repeat after restart is
  possible (P3-S082, P3-S083).
- P3-AP27 SBM: no coordination with other exit paths, and no token map, so no price even if wired (P3-S072,
  P3-S087, P3-S088).
- P3-AP28 The per-strategy `smart_tgt_*` fields are read by no code while the `smart_tgt_state` comments name them as
  the source (P3-S095, P3-S097; L1-010).
- P3-AP29 Unused names: STM's `import math` and `_MAX_CONSECUTIVE_FAILURES` (P3-S052); OP's `new_trade_id` import
  (P3-S113, A10's file).

## 12. Boundary pointers met (A01 to A10, A12, A13; P1, P2, P4 to P7 inside A11) and scope questions

### 12.1 Other topics (pointers only; their IDs, owners and classifications unchanged)

- A01: STM's construction, cache wiring, reconnect lambda, unguarded start and stop in `_shutdown` (main.py
  L2973-2994, L3976, L1752-1755); the tick dispatcher with no BEM or SBM (main.py L2964-2971); start-up ordering
  (L1-002, L1-003, P7's). Statements P3-S001 to P3-S006, P3-S102, P3-S103.
- A02: the `system.smart_tgt` model and keys (core/config_loader.py L1671-1701), the strategy fields
  (strategies/schema.py L99-108, L236-242), core/config_auditor.py L217-237 and main.py L3429-3441. Section 7.
- A03: the STM store helpers (core/state_store.py L2213-2306), transactions and per-thread connections (L215-225,
  L505-543), the tables and CHECKs (core/schema.sql: trades, the status trigger L291-300, orders L315-368,
  smart_tgt_state L713-730) and scripts/eod_cleanup.py step 3 (L172-188). P3-S050, P3-S051, P3-S066, P3-S073, P3-S080.
- A04: `modify_order` (broker/zerodha_adapter.py L1084-1155), `place_order` (L494-689, including the intent coercion
  and product resolution L578-602), `get_quote`, `_resolve_tick`, the rate limiter (broker/rate_limiter.py L177-246) and
  the slippage module's private rounding helpers (broker/slippage_engine.py L147-172). P3-S037, P3-S038, P3-S041,
  P3-S064, P3-S078.
- A05: the candle store (callbacks, history, synthetic candles, volume), the live feed (reconnect, consumer thread,
  subscriber handler) and the instrument cache. P3-S013, P3-S034, P3-S045, P3-S046, P3-S071, P3-S103.
- A06, A08: not met in P3's code.
- A07: the strategy files' `order_protocol` (R-44 pointer only). P3-S011, P3-S012.
- A09: orders/price_math.py helpers and constants (call sites only; formulas not re-audited). P3-S063, P3-S077,
  P3-S096, P3-S114.
- A10: OP's registration gates and `_FillEntry` (OP L2173-2240, L498-503), the exit-fill unregistrations (OP
  L2488-2526, P4's inside A11), `_persist_entry_orders` (OP L4655-4701), CO.execute (FH-38) and OM's `new_trade_id`.
  P3-S011, P3-S055, P3-S057, P3-S109 to P3-S113.
- A12: the reconciler's read-only M-2 comparison of `smart_tgt_state` (orders/order_reconciler.py L1032-1037,
  L4083-4104), its check9 guard that counts 'EOD' / 'MARKET' / pending rows (L2884-2891), and the rule behind
  eod_cleanup step 3. P3-S029, P3-S081, P3-S085.
- A13: only through R-34's subject (the SQL of the two dormant classes); no A13 code met. P3-S066, P3-S073, P3-S080.
- Also met (outside the list): the effect-telemetry registry config/expected_managers.yaml (L184-190, L335-342; A15
  per L1-068's owner text). P3-S007, P3-S008, P3-S012.
- P3-M03 (the next consumer of the stored trail; pointer to A12; FACT): the reconciler's check8 (orders/
  order_reconciler.py L1032-1037, L4081-4158) reads every `smart_tgt_state` row (L4104), takes the CO ENTRY row's id
  (L4123-4128) and compares the broker's open-order trigger with the row's `current_sl` at a 0.01 tolerance
  (L4108-4137), logging CRITICAL "CO_SL_DRIFT_DETECTED" (L4139). The states in which the row lags memory and the broker
  (P3-S040 persist failure, P3-S049 out-of-order success) and the missing row after eod_cleanup step 3 (P3-S029, not
  compared) therefore meet that check. The draft cites check8 only as a read-only comparison (P3-S085, section 12.1)
  and does not record it as the next consumer in the Document 08 chain. Its meaning is A12's.
  (added at check: P3 CHECK section B)
  Resolution (Round 4 record, section 2, MISSED): UPHELD: the reconciler's check8 reads every smart_tgt_state row and
  compares current_sl with the broker trigger at 0.01 (orders/order_reconciler.py L4100-4140, "CO_SL_DRIFT_DETECTED"):
  the stored trail's next reader. A12 pointer.

### 12.2 Other parts inside A11

- P1: the call side of both registrations (FH-05; OP L2173-2240), how `tgt_initial` is written (P3-S056), and the
  LIMIT_TRIPLE window before the SL row exists (P3-S074).
- P2: OP's tick subscriber for the exit retry (OP L3396-3412; P3-S008, P3-S013) and R-09 (first); the shared
  instrument cache (lead P2-S149; P3-S041).
- P4: the exit-fill handler's unregistrations and the trail-count copy (P3-S024, P3-S057, P3-S089); the structure
  exit's candle callback (orders/structure_exit_manager.py L150) and its comments mirroring BEM (L72-76, L647-651);
  L1-059's structure-exit side; R-07, R-15 and R-43 additions.
- P5: L1-040's CNC GTT monitor side; L1-025's GTT setters.
- P6: L1-010's shadow-tracker fields; L1-025's innings.
- P7: races (P3-S049, P3-S088, P3-S100), restart (section 6, H31), configuration consolidation (section 7) and the
  SBM / check9 interplay (P3-S081).

### 12.3 Scope questions

- P3-SQ1: BEM and SBM internals are recorded as what the code would do (P3-S010). Should the AUDIT compare their
  internals with intent at all, given that every path fails condition (c) and BEM states its own latency (BEM
  L394-396)?
- P3-SQ2: SBM's 'EOD' / 'MARKET' / 'PENDING' row matches A12's check9 guard (orders/order_reconciler.py L2884-2891):
  is the interplay A12's or P7's to consolidate (P3-S081)?
- P3-SQ3: For the trail's trigger beyond the last close (P3-S032) and the adverse-move trail (P3-S033), P3 records the
  request side only; the broker's treatment is left with A04 (OA-22) and H34 (P3-S116). Is that the intended split?
- P3-SQ4: L1-009 asks what "would construct and feed" SBM: P3 recorded the docstring's intended route and the absent
  `set_token_map` call (P3-S071, P3-S072) and designed nothing. Is that the intended depth?
- P3-SQ5: OP's unused `new_trade_id` import and its OP4 docstring (P3-S113) are in A10's file: is the record at A11's
  side, as L1-009 asks, enough?
- Treatment (Claude's Round 10 final check record, F-17): P3-SQ1 to P3-SQ5 are consolidated as P7-S121 to P7-S125,
  allocation notes (Round 8 E4 addendum Rev 1, P-8, accepted by ChatGPT; STUDY section 19.3); none is a question for
  Rama.
