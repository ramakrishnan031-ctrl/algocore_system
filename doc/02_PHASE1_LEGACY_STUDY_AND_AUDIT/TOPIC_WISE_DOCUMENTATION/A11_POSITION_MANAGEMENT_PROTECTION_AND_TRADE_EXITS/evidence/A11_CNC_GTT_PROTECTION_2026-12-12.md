# A11 evidence: CNC GTT protection (part P5)

**Status:** APPROVED — evidence for the A11 STUDY, approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60)
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: assembled from part P5 of the A11 fieldwork under D-52 D4. The part was written by one read-only helper (Round 5, run 9, 11-Dec-2026) and checked statement by statement against the baseline by a second read-only helper (Round 6, run 11, 11-Dec-2026); Claude's Round 6 E4 resolution record resolved the check. 123 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 103 as written; 20 in corrected form, with the draft wording kept below as "Draft wording:" (for lists, only the changed lines): the 19 statements with a CORRECTED verdict carry the marker "(corrected at check: P5 CHECK A, P5-Snnn)" (P5-S107 corrected in part, Round 6 record, section 2); where the Round 6 record adds a precision, the statement also carries "(corrected at E4: Round 6 record, <point>)" and a "Resolution" line (P5-S017, P5-S027, P5-S039, P5-S121); P5-S091 is changed at E4 only (the H5-4 owner correction; the check had confirmed it). P5-S079, P5-S105, P5-S107 and P5-S123 carry Resolution lines from the record. 5 items that the check found missing, all adopted by the Round 6 record, are carried under their own IDs in the section they belong to, marked "(added at check: P5 CHECK section B)" (P5-M01 to P5-M05; P5-M03 with the record's sweep-order precision; P5-M05 with the record's citation fix, its "OM" read as broker/order_monitor.py). The L1-046 answer in section 12.1 is completed as the check's section C gives it (upheld by the Round 6 record, section 2). Removed: the check's paper-mode sentences in the Check lines of P5-S105 and P5-S107 (Round 6 record, sections 2 and 6; Document 08, section 2); the statements' Live text is kept. No MISSED item of P5 is left unadopted. Total: 128 statements. Nothing dropped, merged or renumbered. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): P5-S119 item (l) gives scripts/backfill_closure_source_w8.py to A12, as P5-S091 reads (F-15); P5-S121 becomes an allocation note, label FACT, as P7-S119 (F-17). Now 102 as written and 21 in corrected form; 128 statements. Approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60): status marked APPROVED; content unchanged.
**Purpose and scope:** Part P5 of the A11 STUDY fieldwork (part plan, section D, P5): orders/cnc_gtt.py (9 functions) and orders/cnc_gtt_monitor.py (23 functions); FH-08 the DELIVERY branch FEE L150-175; FH-34 OP `_finalize_cnc_gtt` L2530-2552. Cited: main.py L3027-3044 and L3109-3136; orders/order_reconciler.py L435-439 and L674-707 (A12's calls); the adapter's GTT methods (A04) and the store's GTT methods (A03) at their call sites; scripts/t2_cnc_gtt_realtest.py mapped as A19's behaviour-under-test boundary only (not production behaviour; not studied further). `CncGttMonitor._announce_paper_carry_blind_spot` (L362-432) is read only as far as needed to establish Live behaviour (Document 08, section 2). Questions F21 to F25, B6 and B8 for the DELIVERY route, A3 (GTT tracking); C11 and H29 to H34. Ledger items, primary (20): A03 H-05, Q-06, Q-07, Q-08, Q-09, U-28; A04 OA-17, OA-24, OA-25, RD-08, RD-16, RD-22, CS-12, PR-01, PR-13, CG-06, CG-15; A09 PD-05, PD-29, FL-09.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 11-Dec-2026 from the local read-only clone by static reading only; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `1c164c94082b37d2eb473807416bcba953c5b878` (written `1c164c9`), read only.
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`); the other A11 evidence files (listed in the STUDY, section 20), in particular `A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md` (P1), `A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md` (P2), `A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md` (P7), `A11_SOURCE_FILE_INVENTORY_2026-12-12.md` and `A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md`; the Decision Register, D-07, D-17, D-21, D-25, D-42, D-48 B1/B2, D-49, D-52 (D1 to D5); the Master System Investigation Index, entries A03, A04, A09, A10 to A13 and A19; Documents 06, 07 and 08; the approved A01 to A10 records (cited by ID).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed. Every line reference is
  at the baseline (paths relative to the clone).
- **Abbreviations:** OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM
  orders/order_protocol_limit.py; CG orders/cnc_gtt.py; CGM orders/cnc_gtt_monitor.py; ORC orders/order_reconciler.py
  (A12); ZA broker/zerodha_adapter.py; SS core/state_store.py; SYS config/system_config.yaml (committed values;
  production values UNKNOWN / NOT ESTABLISHED unless stated). broker/order_monitor.py is written in full (the P5 check
  used "OM" for it at P5-S105 and P5-M05; Round 6 record, section 2, citation fix).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION,
  written in brackets after the statement ID. What the code text shows is FACT; a consequence resting only on Python,
  standard-library or SQLite semantics is INTERPRETATION. No statement in this file carries KNOWN DEFECT (provisional)
  (Round 6 record, section 6); the KNOWN DEFECT tests the part made (conditions (a) to (d) of A01_AUDIT section 1.6)
  are kept with the check's notes. An inherited item's own classification is quoted unchanged, whatever it says.
- **Searches:** every git grep in the clone carried the D-07 exclusions; "non-test code" means every tracked *.py file
  outside tests/ (ops_dashboard/, scripts/ and reports/ included). A10 records were used as leads only. The thread of
  each path is named from its caller chain. No finding classification, no V2 proposal, no recommendation.
- **Live scope:** paper-mode behaviour is out of scope (Document 08, section 2); paper-only code is read only as far as
  needed to establish Live behaviour.
- **How the check is shown (statement format):** every draft statement is followed by "Check (P5 CHECK A): <VERDICT> —
  <the check's note, verbatim>". A corrected statement shows its final text, the marker line "(corrected at check: P5
  CHECK A, P5-Snnn)" and/or "(corrected at E4: Round 6 record, <point>)", then the Check line, then, where the record
  adds to, narrows or departs from the check, "Resolution (<record>, <section or point>): <what it decided>", then
  "Draft wording:" with the writer's text quoted (for lists, "Draft wording (changed lines):"). A CONFIRMED statement
  shows the draft text and its Check line. An item that the check found missing carries its check ID and "(added at
  check: P5 CHECK section B)", then a "Resolution" line from the Round 6 record.
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A11_P5_CNC_GTT_PROTECTION_DRAFT.md` (SHA-256
  `738b1ff17f227a6e0f4efbbafdc0174b9e750c4bca7cf84192b7b73e75aee6c5`), its check `A11_P5_CHECK.md` (SHA-256
  `f61c0145236930e467bb54208193b712cf4b2eba226a3607bdb9a505c4c1c6ef`) and Claude's
  `A11_ROUND6_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt` (SHA-256
  `2fc0ccf33cfd3cd767dd1592b1a2ffe85ea47f0d61565f1a7a9a1ad138127b44`); the inherited-handoff ledger, Revision 3, as the
  writer used it.

## 1. Construction, wiring and reachability of the placer and the monitor; selection of the GTT route (F22, B6, B8)

### 1.1 The placer's construction and boot hydration
- P5-S001 FACT (construction): main.py builds the placer once, in straight-line start-up code with no enclosing
  condition (main.py L3014-3045 sit at one indentation level), as `CncGttPlacer(broker_adapter,
  gtt_sl_limit_offset_pct=app_config.system.capital.gtt_sl_limit_offset_pct, gtt_tgt_limit_offset_pct=
  app_config.system.capital.sl_limit_offset_pct, delivery_enabled=app_config.system.delivery_enabled,
  logger=get_logger("cnc_gtt"), quote_fn=broker_adapter.get_quote, tick_fn=broker_adapter._resolve_tick,
  store=store)` (main.py L3027-3036). The TGT leg's limit offset is the intraday stop-limit offset
  `capital.sl_limit_offset_pct` (main.py L3030; comment main.py L3024-3025 "gtt_tgt offset reuses the small intraday
  sl_limit_offset_pct"). The tick function is the adapter's private `_resolve_tick` (main.py L3034; the M2 pointer
  A04 CL-10, section 12).
  Check (P5 CHECK A): CONFIRMED — main.py L3027-3036 as quoted (L3029 gtt_sl offset, L3030 TGT offset = `capital.sl_limit_offset_pct`, L3031 delivery_enabled, L3033 quote_fn, L3034 `_resolve_tick`, L3035 store); L3014-3045 all at indentation 4 inside start-up code with no enclosing `if`/`try` (main.py L2990-3045 all at indentation 4 or deeper, with no block opener at indentation 4 between them); comment L3024 quoted correctly.
- P5-S002 FACT (what __init__ keeps): CG L58-85 stores the adapter (CG L70), an effect-telemetry handle
  `_effect_handle("cnc_gtt_placer")` (CG L73), `float(gtt_sl_limit_offset_pct)` (CG L74),
  `float(gtt_tgt_limit_offset_pct)` (CG L75), `bool(delivery_enabled)` as `self._delivery_enabled` (CG L76), the
  logger (CG L77), `quote_fn or getattr(adapter, "get_quote", None)` (CG L78), `tick_fn or (lambda _s: DEFAULT_TICK)`
  (CG L79), the store (CG L83), the hot cache `self._trade_gtts: Dict[str, str] = {}` (CG L84) and
  `self._lock = threading.Lock()` (CG L85). No argument is validated in __init__ (CG L58-85).
  Check (P5 CHECK A): CONFIRMED — CG L70, L73-79, L83-85 as stated; no validation in CG L58-85.
- P5-S003 FACT (the placer's `delivery_enabled` has no effect): `self._delivery_enabled` is assigned at CG L76 and is
  read nowhere in orders/cnc_gtt.py; place_for_fill (CG L98-164) contains no delivery test. A `git grep` of
  `_delivery_enabled` over all non-test files (D-07 exclusions; scripts/, ops_dashboard/ and reports/ included) finds
  only CG L76 and the adapter's own attribute (broker/zerodha_adapter.py L420, read at L593 by place_order); a search
  for `delivery_enabled` in getattr/hasattr/.get forms finds no reader of the placer's attribute (the getattr reader at
  main.py L3458 and core/config_auditor.py L271 read `app_config.system`, not the placer). The comment at CG L111-112
  ("any call before the flip is an alarm (delivery_enabled=false today)") and the module docstring's "Phase 1 scope"
  (CG L9-12) are intent text; the committed value is true (P5-S010).
  Check (P5 CHECK A): CONFIRMED — `self._delivery_enabled` assigned at CG L76 and never read in CG (CG L98-164 has no delivery test). Note: `git grep _delivery_enabled` over non-test files also matches docs/audit/flip_push_plan_04aug2026.md L77 (a document quoting the adapter's lock at an older line number), not a reader; the adapter's attribute ZA L420, read ZA L593, as stated. Comment CG L111-112 and docstring CG L9-12 quoted correctly; committed value true (SYS L155).
- P5-S004 FACT (boot hydration): main.py calls `cnc_gtt_placer.hydrate_from_store()` once, right after the
  construction (main.py L3039), and does not read its return value; the engine is then built with
  `cnc_gtt_placer=cnc_gtt_placer` (main.py L3040-3045). A `git grep` of `hydrate_from_store` (non-test files) finds
  this call and scripts/t2_cnc_gtt_realtest.py L592 (A19's, section 11) only. What hydration does: section 8.
  Thread: the main thread at start-up (main.py L3039 is in start-up code before `order_reconciler.start()` at
  main.py L3961).
  Check (P5 CHECK A): CONFIRMED — main.py L3039 (return value unused), engine L3040-3045 with `cnc_gtt_placer=` L3044; non-test callers of `hydrate_from_store`: main.py L3039 and scripts/t2_cnc_gtt_realtest.py L592 only (other grep hits are comments, CG's own log text, PATHS.md and the differently named `rehydrate_from_store`). Main thread: L3039 precedes `order_reconciler.start()` main.py L3961.

### 1.2 The monitor's construction and its callers
- P5-S005 FACT (construction): main.py defines `_market_hours_fn = lambda: market_windows.is_market_open(_now_ist_mh())`
  (main.py L3107-3108) and builds `CncGttMonitor(store=store, adapter=broker_adapter, placer=cnc_gtt_placer,
  fund_manager=fund_manager, kill_switch=kill_switch, notifier=notifier, bus=event_bus,
  logger=get_logger("cnc_gtt_monitor"), mode=mode_label, market_hours_fn=_market_hours_fn,
  cost_calculator=cost_calculator)` (main.py L3109-3121), unconditionally, and passes it to the reconciler as
  `cnc_gtt_monitor=cnc_gtt_monitor` with the same `market_hours_fn` (main.py L3124-3139, L3136-3137). `mode_label` is
  `str(args.mode or "live").upper()` (main.py L2645), so "LIVE" in a Live run; CGM's own default is "LIVE"
  (CGM L69). The monitor and the placer share one CncGttPlacer instance (main.py L3112).
  Check (P5 CHECK A): CONFIRMED — main.py L3107-3121, L3124-3139 (L3136-3137), L2645 (`str(args.mode or "live").upper()`); CGM L69 default "LIVE"; shared placer main.py L3112.
- P5-S006 FACT (__init__): CGM L58-105 stores store, adapter, placer, fund manager, kill switch (CGM L73-77), an
  effect-telemetry handle (CGM L80), notifier, bus, logger, mode (CGM L81-84), the cost calculator (CGM L88), the
  in-hours predicate `market_hours_fn or (lambda: True)` (CGM L91), the pre-open queue `Dict[str, dict]` (CGM L94),
  the adoption warn-once set `_adopt_warned` (CGM L100), the paper warn-once set `_paper_carry_warned` (CGM L104) and
  `self._lock = threading.Lock()` (CGM L105).
  Check (P5 CHECK A): CONFIRMED — CGM L73-77, L80, L81-84, L88, L91, L94, L100, L104, L105.
- P5-S007 FACT (the monitor's callers; exclusive claim): a `git grep` (non-test files, D-07 exclusions, scripts/,
  ops_dashboard/ and reports/ included) for `cnc_gtt_monitor`, `_cnc_gtt_monitor`, `adopt_orphan_gtts` and `CncGttMonitor`
  finds three call sites, all in A12's reconciler: (a) ORC.start: `self._cnc_gtt_monitor.reconcile()` inside
  `try ... except Exception` that logs ERROR "cnc_gtt_monitor startup reconcile failed" (ORC L435-439), after
  `_check_cnc_overnight_positions()` (ORC L428) and before the second `reconcile_once()` (ORC L442) and the poll
  thread's start (ORC L446-451); the first `reconcile_once()` runs synchronously on the main thread at main.py L3880
  (comment main.py L3868-3879 "BUILD 1 INVARIANT"; flag L3881, asserted L3967-3971), before `order_reconciler.start()`
  (main.py L3961), so the adoption prepass (ORC L646 -> `_reconcile` -> L833) first runs there, before the monitor's
  start-up pass (ORC L437); the non-test callers of `reconcile_once` are main.py L3880, ORC L442 and ORC L666 only
  (P5-M04); (b) `_maybe_run_cnc_monitor` (ORC L669-689), called by the poll loop after each
  `reconcile_once()` (ORC L660-667): it returns unless `self._market_hours_fn()` is true (an exception there counts as
  out of hours, ORC L676-681), counts cycles (ORC L682) and calls `reconcile(in_hours=True)` on the first in-hours
  cycle or every `_cnc_monitor_every` cycles, a literal 60 (ORC L335, L683-687), inside `try ... except Exception` that
  logs ERROR (ORC L686-689); (c) `_run_gtt_adoption_prepass` (ORC L691-707), the first step of `_reconcile` (ORC L833),
  calls `adopt_orphan_gtts()` inside `try ... except Exception` that logs ERROR (ORC L704-707). No other caller of
  reconcile, adopt_orphan_gtts or any CGM method exists outside tests (config/expected_managers.yaml L325-329 names
  the class as data only). The reconciler's scheduling and checks are A12's (pointers only).
  (corrected at check: P5 CHECK A, P5-S007)
  Check (P5 CHECK A): CORRECTED — Call sites confirmed by a re-run `git grep` for `cnc_gtt_monitor`, `_cnc_gtt_monitor`, `adopt_orphan_gtts`, `CncGttMonitor` (non-test, D-07 exclusions): ORC L437 (try L436, except L438-439), ORC L687 (L686-689) and ORC L705 (L704-707) only; ORC L428, L446-451, L660-667, L676-685, L335, L833 as stated. Other hits are comments, log texts, PATHS.md, config/expected_managers.yaml L325-329 (data) and a docstring at ZA L850. Correct fact (FACT): ORC L442 is not the first `reconcile_once()`. main.py L3880 runs a synchronous `order_reconciler.reconcile_once()` on the main thread (comment main.py L3868-3879 'BUILD 1 INVARIANT'; flag L3881, asserted main.py L3967-3971) before `order_reconciler.start()` (main.py L3961), so the adoption prepass (ORC L646 -> `_reconcile` -> L833) first runs there, before the monitor's start-up pass (ORC L437). `git grep reconcile_once` (non-test): callers main.py L3880, ORC L442 and ORC L666 only. See P5-M04.
  Draft wording:
  > - P5-S007 FACT (the monitor's callers; exclusive claim): a `git grep` (non-test files, D-07 exclusions, scripts/,
  > ops_dashboard/ and reports/ included) for `cnc_gtt_monitor`, `_cnc_gtt_monitor`, `adopt_orphan_gtts` and `CncGttMonitor`
  > finds three call sites, all in A12's reconciler: (a) ORC.start: `self._cnc_gtt_monitor.reconcile()` inside
  > `try ... except Exception` that logs ERROR "cnc_gtt_monitor startup reconcile failed" (ORC L435-439), after
  > `_check_cnc_overnight_positions()` (ORC L428) and before the first `reconcile_once()` (ORC L442) and the poll
  > thread's start (ORC L446-451); (b) `_maybe_run_cnc_monitor` (ORC L669-689), called by the poll loop after each
  > `reconcile_once()` (ORC L660-667): it returns unless `self._market_hours_fn()` is true (an exception there counts as
  > out of hours, ORC L676-681), counts cycles (ORC L682) and calls `reconcile(in_hours=True)` on the first in-hours
  > cycle or every `_cnc_monitor_every` cycles, a literal 60 (ORC L335, L683-687), inside `try ... except Exception` that
  > logs ERROR (ORC L686-689); (c) `_run_gtt_adoption_prepass` (ORC L691-707), the first step of `_reconcile` (ORC L833),
  > calls `adopt_orphan_gtts()` inside `try ... except Exception` that logs ERROR (ORC L704-707). No other caller of
  > reconcile, adopt_orphan_gtts or any CGM method exists outside tests (config/expected_managers.yaml L325-329 names
  > the class as data only). The reconciler's scheduling and checks are A12's (pointers only).
- P5-S008 INTERPRETATION (cadence at the committed configuration): with `order_reconciler.poll_interval_sec: 15`
  (SYS L469; the poll loop waits that long, ORC L663) and the literal 60 (ORC L335), the in-hours monitor pass runs on
  the first in-hours poll and then about every 15 minutes (60 x 15 s), the figure ORC L335's comment gives; the
  adoption prepass runs on every reconcile_once, that is about every 15 s plus the startup pass. Python's `%` on a
  counter that is incremented only in hours (ORC L682) makes "every 60th in-hours cycle"; the exact wall-clock
  spacing depends on each cycle's duration (UNKNOWN / NOT ESTABLISHED at runtime).
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION correctly labelled (SYS L469; ORC L663, L335, L682-684). Precision: the prepass runs only when `reconcile_once` obtains its non-blocking lock (ORC L640-642); a skipped cycle runs no prepass. Precision: 'plus the startup pass' is two start-up passes, main.py L3880 (main thread, before `order_reconciler.start()`) and ORC L442 (P5-S007 correction).

### 1.3 Selection of the GTT route (F22) and its reachability at the committed configuration
- P5-S009 FACT (the decision source): the one test that sends a trade's protection to the GTT route is
  `if intent == "DELIVERY" and self._cnc_gtt is not None:` in FEE.place_deferred_exits (FEE L151), evaluated before
  and independently of `order_protocol` (FEE L179-187). `self._cnc_gtt` is the placer passed at construction (FEE L62,
  L70; main.py L3044). `intent` is the caller's argument; every OP caller passes `intent=fill_entry.intent`
  (OP L2904, L3198, L3582), and `_FillEntry.intent` is set in OP.place from place()'s own `intent` parameter
  (OP L879, L1603). place() is called by A06's signal processor with `intent=strategy_obj.intent`
  (signals/signal_processor.py L1446-1452; also L2251-2257 and L2553-2556; call sites only). (lead: A10 P5-S007;
  P1-S060)
  Check (P5 CHECK A): CONFIRMED — FEE L151, L179-187, L62, L70; main.py L3044; OP L2904, L3198, L3582 (`intent=fill_entry.intent`); ENTRY `_FillEntry` built in OP.place with `intent=intent` (OP L1590-1606, L1603; parameter OP L879); `rehydrate_fill_map` skips ENTRY legs (OP L817-819, L824-832, no intent), so the fill paths' intent comes only from place(). Non-test callers of OrderPlacer.place: signals/signal_processor.py L1446-1452, L2251-2257, L2553-2556 only (`git grep`), each `intent=strategy_obj.intent`. Lead A10 P5-S007 not relied on.
- P5-S010 FACT (the effective configuration at the readers): `delivery_enabled: true` (SYS L155; code default False,
  core/config_loader.py L2037) is read by main.py into the adapter (main.py L2406), the placer (main.py L3031; no
  effect, P5-S003) and a boot log (main.py L3190-3214); `force_intraday_only: false` (SYS L142; code default True,
  core/config_loader.py L2030) is read into the adapter (main.py L2410), the strategy loader (main.py L3161) and the
  signal processor (main.py L3621); `trade_type: BOTH` (SYS L149; code default "INTRADAY", core/config_loader.py L2044)
  is read into the signal processor (main.py L3620). Further readers (P5-M01): `delivery_enabled` at main.py L2695-2698
  (`_ph3_delivery_active`, the capital bucket split; with `conditional_allocation_enabled: false`, SYS L199, the fixed
  0.70/0.30 split, SYS L197-198, is returned by `resolve_bucket_allocation`, capital/fund_manager.py L138-139, and
  passed to FundManager, main.py L2702-2723; A09's) and at main.py L3458-3464 (when it `is True`, the config auditor's
  A5 BLOCK stops start-up with exit 3 if every will-trade strategy is DELIVERY and conditional allocation is off,
  core/config_auditor.py L266-296; A01/A02's); `force_intraday_only` also at main.py L2697, L2701, L3169-3172, L3191;
  `trade_type` also at main.py L2610, L2698, L2700, L3168, L3193 (boot summary, bucket split, delivery_lock log).
  INTERPRETATION: at the committed configuration the A5 BLOCK does not fire, because twelve enabled INTRADAY strategies
  will trade, so start-up is not stopped. The readers' predicates: the signal processor's gate calls
  `strategy_will_trade(strategy_obj, trade_type=..., force_intraday_only=...)` (signals/signal_processor.py L959-963),
  which returns WILL TRADE for an enabled DELIVERY strategy when `force_intraday_only` is false and `trade_type` is
  BOTH (strategies/control.py L76-116); the loader no longer rewrites intent (strategies/loader.py L134-149); the
  adapter coerces a non-INTRADAY intent only when `force_intraday_only` is true (broker/zerodha_adapter.py L578-584)
  and refuses a CNC order only when `delivery_enabled` is false (broker/zerodha_adapter.py L593-602). These gates are
  A02's, A06's and A04's; P5 records the readers only. Production values: UNKNOWN / NOT ESTABLISHED.
  (corrected at check: P5 CHECK A, P5-S010)
  Check (P5 CHECK A): CORRECTED — The predicates quoted are right (signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149; ZA L578-584, L593-602; SYS L142, L149, L155; core/config_loader.py L2030, L2037, L2044). The reader list is incomplete: `delivery_enabled` is also read at main.py L2695-2698 (`_ph3_delivery_active`, the capital bucket split; with `conditional_allocation_enabled: false`, SYS L199, the fixed 0.70/0.30 split, SYS L197-198, is returned by `resolve_bucket_allocation`, capital/fund_manager.py L138-139, and passed to FundManager, main.py L2702-2723; A09's; at the committed values the positional bucket is 0.30 of capital) and at main.py L3458-3464 (when `is True`, the config auditor's A5 BLOCK stops start-up with exit 3 if every will-trade strategy is DELIVERY and conditional allocation is off, core/config_auditor.py L266-296; A01/A02's); `force_intraday_only` also at main.py L2697, L2701, L3169-3172, L3191; `trade_type` also at main.py L2610, L2698, L2700, L3168, L3193 (boot summary, bucket split, delivery_lock log). FACT. INTERPRETATION: at the committed configuration the A5 BLOCK does not fire, because twelve enabled INTRADAY strategies will trade (config/strategies/*.yaml `intent:`/`enabled:` lines), so start-up is not stopped. See P5-M01.
  Draft wording:
  > - P5-S010 FACT (the effective configuration at the readers): `delivery_enabled: true` (SYS L155; code default False,
  > core/config_loader.py L2037) is read by main.py into the adapter (main.py L2406), the placer (main.py L3031; no
  > effect, P5-S003) and a boot log (main.py L3190-3214); `force_intraday_only: false` (SYS L142; code default True,
  > core/config_loader.py L2030) is read into the adapter (main.py L2410), the strategy loader (main.py L3161) and the
  > signal processor (main.py L3621); `trade_type: BOTH` (SYS L149; code default "INTRADAY", core/config_loader.py L2044)
  > is read into the signal processor (main.py L3620). The readers' predicates: the signal processor's gate calls
  > `strategy_will_trade(strategy_obj, trade_type=..., force_intraday_only=...)` (signals/signal_processor.py L959-963),
  > which returns WILL TRADE for an enabled DELIVERY strategy when `force_intraday_only` is false and `trade_type` is
  > BOTH (strategies/control.py L76-116); the loader no longer rewrites intent (strategies/loader.py L134-149); the
  > adapter coerces a non-INTRADAY intent only when `force_intraday_only` is true (broker/zerodha_adapter.py L578-584)
  > and refuses a CNC order only when `delivery_enabled` is false (broker/zerodha_adapter.py L593-602). These gates are
  > A02's, A06's and A04's; P5 records the readers only. Production values: UNKNOWN / NOT ESTABLISHED.
- P5-S011 FACT (committed strategies that produce a DELIVERY entry): three committed strategy files declare
  `intent: "DELIVERY"`, `enabled: true`, `order_protocol: "LIMIT_TRIPLE"` and `smart_tgt_enabled: false`:
  config/strategies/positional_momentum_long.yaml L10-12, L32; positional_sector_rotation.yaml L10-12, L32;
  positional_swing_long.yaml L10-12, L32. Each is mapped to a scanner in config/scan_webhook_map.yaml L65-75. All other
  committed strategy files declare `intent: "INTRADAY"` (config/strategies/*.yaml, `intent:` lines).
  Check (P5 CHECK A): CONFIRMED — positional_momentum_long.yaml, positional_sector_rotation.yaml, positional_swing_long.yaml L10 intent, L11 enabled, L12 order_protocol, L32 smart_tgt_enabled; config/scan_webhook_map.yaml L65-75; the other 13 files declare `intent: "INTRADAY"` (pb01_breakout_retest.yaml L29-30 disabled).
- P5-S012 FACT (the protocol of a DELIVERY trade): OP.place takes no protocol argument (OP L871-889) and sets
  `order_protocol = self._default_protocol` (OP L961), which is the constructor's `default_order_protocol` default
  "LIMIT_TRIPLE" (OP L572, L617); main.py passes no `default_order_protocol` (main.py L3061-3087). The fill dispatcher
  calls `_place_limit_triple_exits` when `fill_entry.order_protocol == "LIMIT_TRIPLE"` (OP L2156-2163; also OP L1882,
  L2072) and `_place_co_tgt_exit` only for "CO_PLUS_TGT" (OP L2164-2171; also L1890, L2080). So at the committed wiring
  every trade, DELIVERY included, reaches the protective placement through `_place_limit_triple_exits` (P1's), whose
  call at OP L2897 is the GTT route's first entrance (section 3). The strategies' own `order_protocol` field is not
  read by OP.place (OP L871-889); whether any other code reads it is outside P5 (A06/A10).
  Check (P5 CHECK A): CONFIRMED — OP L871-889 (no protocol parameter), L961, L572, L617; main.py L3061-3087 passes no `default_order_protocol` (`git grep`: only OP L555, L572, L617 and docs); dispatch OP L2156-2171, L1881-1895, L2071-2085.
- P5-S013 INTERPRETATION (reachability, said plainly): at the committed configuration the GTT route is reachable:
  an enabled DELIVERY strategy passes the strategy gate (P5-S010, P5-S011), its intent travels unchanged to
  `_FillEntry.intent` (P5-S009), its entry is not coerced or refused by the adapter (P5-S010), and on a fill the
  LIMIT_TRIPLE placement calls FEE with `intent="DELIVERY"` and a wired placer (P5-S009, P5-S012). Whether a
  DELIVERY signal arrives and passes A06's and A09's other gates (scanner, risk, sizing) is outside P5. The monitor is
  reachable whatever the configuration: it is wired unconditionally (P5-S005) and runs at start-up and in hours
  (P5-S007). (The A5 start-up block of P5-S010 does not fire at the committed strategies.) Intent sources: CGM L27 says
  "delivery has traded", as do core/config_loader.py L756-757 and core/config_auditor.py L253; main.py L3105-3106 says
  the old "delivery_enabled=false" note is stale; config/expected_managers.yaml L323, L331 say `delivery_enabled` is
  true from the 04-Aug flip and ">0 is normal" (the flip itself: L324, L332): HISTORICAL intent text only; whether and how often the route ran in production is UNKNOWN / NOT
  ESTABLISHED. The rest of this draft describes what the code does on this route.
  (corrected at check: P5 CHECK A, P5-S013)
  Check (P5 CHECK A): CORRECTED — Reachability INTERPRETATION stands (and the A5 start-up block of P5-S010's correction does not fire at the committed strategies). The intent-source citation is inexact: of the cited texts only CGM L27 says "delivery has traded"; main.py L3105-3106 says the old "delivery_enabled=false" note is stale, and config/expected_managers.yaml L323, L331 say delivery_enabled is true from the 04-Aug flip and ">0 is normal" (the flip itself: L324, L332). Other texts stating delivery has traded: core/config_loader.py L756-757, core/config_auditor.py L253. HISTORICAL intent text only; production UNKNOWN / NOT ESTABLISHED.
  Draft wording:
  > - P5-S013 INTERPRETATION (reachability, said plainly): at the committed configuration the GTT route is reachable:
  > an enabled DELIVERY strategy passes the strategy gate (P5-S010, P5-S011), its intent travels unchanged to
  > `_FillEntry.intent` (P5-S009), its entry is not coerced or refused by the adapter (P5-S010), and on a fill the
  > LIMIT_TRIPLE placement calls FEE with `intent="DELIVERY"` and a wired placer (P5-S009, P5-S012). Whether a
  > DELIVERY signal arrives and passes A06's and A09's other gates (scanner, risk, sizing) is outside P5. The monitor is
  > reachable whatever the configuration: it is wired unconditionally (P5-S005) and runs at start-up and in hours
  > (P5-S007). Intent sources state that delivery has traded (main.py L3105-3106; CGM L26-28; config/expected_managers.yaml
  > L323, L331): HISTORICAL intent text only; whether and how often the route ran in production is UNKNOWN / NOT
  > ESTABLISHED. The rest of this draft describes what the code does on this route.
- P5-S014 FACT (B6, the trigger of the first GTT placement): the first GTT placement for a trade is triggered by the
  entry fill handled in A10's code (OP `_handle_entry_fill` L2156-2163, the status-change fallback L2072 and the
  partial-terminated handler L1882; FH-01, P1's), which calls `_place_limit_triple_exits` (OP L2825-3126), which calls
  FEE.place_deferred_exits with `order_protocol="LIMIT_TRIPLE"`, `qty=qty_filled`, `sl_price=fill_entry.sl_price`,
  `tgt_price=actual_tgt_price` (recomputed by calc_tgt_price from the fill price, OP L2872-2879; FH-36, cited only)
  and `intent=fill_entry.intent` (OP L2897-2908). The call is conditional: `_place_limit_triple_exits` returns with a
  WARNING and no placement when `qty_filled <= 0` (OP L2863-2868), and `calc_tgt_price` / `_resolve_fill_rr` (OP
  L2872-2879) run before the try at OP L2896, so an exception there leaves `_place_limit_triple_exits` without
  reaching FEE or OP's except (FH-36, cited only; P1's; P5-M02). The two later entrances are the exit retry (OP L3575, P2's) and
  the monitor's recreate (CGM L633, section 6). Thread: the fill path's thread (the order monitor's poll thread or the
  event-bus handler that delivers OrderFilled; the Live publisher of OrderFilled is the order monitor,
  broker/order_monitor.py L999-1000, thread L508-511; P1's; P7 consolidates).
  (corrected at check: P5 CHECK A, P5-S014)
  Check (P5 CHECK A): CORRECTED — The chain is right (OP L2156-2163, L2072, L1882; L2825-3126; L2872-2879; L2897-2908) but the call is conditional: `_place_limit_triple_exits` returns with a WARNING and no placement when `qty_filled <= 0` (OP L2863-2868), and `calc_tgt_price` / `_resolve_fill_rr` (OP L2872-2879) run before the try at OP L2896, so an exception there leaves `_place_limit_triple_exits` without reaching FEE or OP's except (FH-36, cited only; P1's). Thread pointer to P1 is right; Live publisher of OrderFilled is the order monitor (broker/order_monitor.py L999-1000, thread L508-511). See P5-M02.
  Draft wording:
  > - P5-S014 FACT (B6, the trigger of the first GTT placement): the first GTT placement for a trade is triggered by the
  > entry fill handled in A10's code (OP `_handle_entry_fill` L2156-2163, the status-change fallback L2072 and the
  > partial-terminated handler L1882; FH-01, P1's), which calls `_place_limit_triple_exits` (OP L2825-3126), which calls
  > FEE.place_deferred_exits with `order_protocol="LIMIT_TRIPLE"`, `qty=qty_filled`, `sl_price=fill_entry.sl_price`,
  > `tgt_price=actual_tgt_price` (recomputed by calc_tgt_price from the fill price, OP L2872-2879; FH-36, cited only)
  > and `intent=fill_entry.intent` (OP L2897-2908). The two later entrances are the exit retry (OP L3575, P2's) and
  > the monitor's recreate (CGM L633, section 6). Thread: the fill path's thread (the order monitor's poll thread or the
  > event-bus handler that delivers OrderFilled; P1's; P7 consolidates).
- P5-S015 FACT and INTERPRETATION (B8, what the code treats as protected on the GTT route and where it is recorded):
  FACT: the placer treats the value returned by `adapter.place_gtt` or `modify_gtt` as the GTT id (CG L134-141) with no
  check of its form and no read-back from the broker (no get_gtt or get_gtts call in CG L98-164); it records the id in
  the hot cache (CG L140-141), attempts a gtt_state ACTIVE insert or update (CG L145-149, L190-227) and returns it;
  OP then writes `trades.exits_verified = 1` with detail "GTT placed (CNC overnight protection); gtt_id=<id>"
  (OP L2546-2550; OM L272-287) without an after-check (P1-S102). The first broker-side verification is the monitor's
  next pass, which counts a row "healthy" when the broker lists the GTT as active and the held quantity equals the row's
  qty, and then stamps `last_verified_at` (CGM L509-512; section 4). INTERPRETATION: between the placement and the
  next monitor pass (start-up, or the in-hours cadence of P5-S008) protection rests on the returned id alone.
  Check (P5 CHECK A): CONFIRMED — CG L134-141, L145-149, L190-227 (no get_gtt/get_gtts in CG L98-164); OP L2546-2550; OM L282-287; CGM L509-512. INTERPRETATION correctly labelled.
- P5-M01 (selection-gate readers missed; affects P5-S010, P5-S102, P5-S119 (a)/(e), R-19). FACT:
  `system.delivery_enabled` is also read at main.py L2695-2698 (`_ph3_delivery_active`, the capital bucket split).
  With `conditional_allocation_enabled: false` (SYS L199), `resolve_bucket_allocation` returns the fixed 0.70/0.30
  split (SYS L197-198; capital/fund_manager.py L138-139), which is passed to FundManager (main.py L2702-2723). It is
  also read at main.py L3458-3464, where, when it `is True`, the config auditor's A5 BLOCK ends start-up with exit 3
  if every will-trade strategy is DELIVERY and conditional allocation is off (core/config_auditor.py L266-296).
  `force_intraday_only` is also read at main.py L2697, L2701, L3169-3172 and L3191; `trade_type` at main.py L2610,
  L2698, L2700, L3168 and L3193. INTERPRETATION: at the committed configuration the A5 BLOCK does not fire, because
  twelve enabled INTRADAY strategies will trade. These readers belong to A01, A02 and A09 (pointers only).
  (added at check: P5 CHECK section B)
  Resolution (Round 6 record, section 2, S010 and MISSED M01): ADOPTED, as S010: extra readers of the switches at
  main.py L2695-2701 (`_ph3_delivery_active`, bucket split; SYS L197-199 0.70/0.30 with conditional allocation off) and
  main.py L3458-3464 (config auditor A5 BLOCK, core/config_auditor.py L266-296). A5 does not fire at the committed
  configuration (12 enabled INTRADAY strategies). Owners A01, A02, A09 (pointers).
- P5-M02 (guards on the fill path before the FEE call; affects P5-S014, and P5-S038 for the CO path). FACT:
  `_place_limit_triple_exits` returns with a WARNING and no placement when `qty_filled <= 0` (OP L2863-2868).
  `calc_tgt_price` and `_resolve_fill_rr` (OP L2872-2879) run before the try at OP L2896, so an exception there leaves
  the method without reaching FEE or OP's except (FH-36; P1's). The CO path has its own `qty_filled <= 0` early return
  (OP L3157-3162).
  (added at check: P5 CHECK section B)
  Resolution (Round 6 record, section 2, S014 and MISSED M02): ADOPTED, as S014; the CO path has its own early return
  (OP L3157-3162).

## 2. The placer: prices, place or modify, validation, broker calls, result, cache and durable state

### 2.1 Inputs, tick and prices (A09's helpers at their call sites)
- P5-S016 FACT (signature and stated contract): `place_for_fill(self, *, symbol, exit_side, qty, sl_price, tgt_price,
  trade_id, tag="") -> CncGttResult` (CG L98-108); the docstring says "Place (or modify, if a GTT already exists for
  this trade) the OCO GTT. Raises BrokerError on a missing LTP or a C8 distance/straddle violation." (CG L109-110).
  Its first statement increments the effect-telemetry counter `self._fx_place.inc()` (CG L113), so the counter counts
  calls, including calls that later raise. Callers (exclusive, `git grep place_for_fill` in non-test files): FEE L153
  (section 3), CGM L633 (`_recreate`, section 6) and scripts/t2_cnc_gtt_realtest.py L377, L492 (A19's, section 11).
  Check (P5 CHECK A): CONFIRMED — CG L98-110, L113; non-test callers (`git grep place_for_fill`): FEE L153, CGM L633, scripts/t2_cnc_gtt_realtest.py L377, L492 (other hits: docstrings, config/expected_managers.yaml L321 data).
- P5-S017 FACT (the tick): `tick = self._safe_tick(symbol)` (CG L114). `_safe_tick` (CG L229-234) returns
  `float(self._tick_fn(symbol))` when it is > 0, else `DEFAULT_TICK`, and returns `DEFAULT_TICK` on any exception
  (`except Exception`, CG L233); `DEFAULT_TICK = 0.05` (orders/price_math.py L27). At the committed wiring `_tick_fn`
  is the adapter's `_resolve_tick` (main.py L3034), whose contract (A04's) is to return the instrument cache's tick, or
  `DEFAULT_TICK` with a once-per-symbol WARNING when the cache is unwired, the symbol unknown or the tick
  non-positive; it never returns a non-positive value (broker/zerodha_adapter.py L1383-1407). INTERPRETATION (float,
  NaN and Decimal semantics): the cache's tick is `float(raw["tick_size"])` validated only by `<= 0`
  (core/instrument_cache.py L147, L171), so a NaN (or infinite) tick passes both that check and
  broker/zerodha_adapter.py L1397; for a NaN tick `_resolve_tick` returns NaN, `_safe_tick`'s `t > 0` test (CG L232)
  is False, and the placer uses DEFAULT_TICK without any raise; an infinite tick passes `_safe_tick` and then makes
  round_to_tick raise decimal.InvalidOperation at CG L115 (0 x Infinity) before any broker call, which reaches OP's
  `except Exception` like the P5-S027 cases. The TypeError route is unreachable from the cache (always float).
  Otherwise the tick used is `_resolve_tick`'s value. Whether the instruments file ever carries such a value is
  UNKNOWN / NOT ESTABLISHED (A04's).
  (corrected at check: P5 CHECK A, P5-S017)
  (corrected at E4: Round 6 record, section 2, S017, precision by Claude)
  Check (P5 CHECK A): CORRECTED — FACT part right: CG L114, L229-234; price_math L27; main.py L3034; ZA L1383-1407 returns DEFAULT_TICK when the cache is None, `tick_size` raises, or the value is None or `<= 0`, else the cache value. The INTERPRETATION is incomplete: the cache's tick is `float(raw["tick_size"])` validated only by `<= 0` (core/instrument_cache.py L147, L171), so a "nan" (or "inf") tick passes both that check and ZA L1397; `_resolve_tick` then returns NaN, and `_safe_tick`'s `t > 0` test (CG L232) is False, so the placer uses DEFAULT_TICK (an inf tick is passed through). So `_safe_tick`'s own fallback is reached on a NaN tick without any raise; the TypeError route is unreachable from the cache (always float). INTERPRETATION (float/NaN semantics). Whether the instruments file ever carries such a value is A04's/A03's (UNKNOWN / NOT ESTABLISHED). Open point 2, section D.
  Resolution (Round 6 record, section 2, S017; section 4, H5-2): UPHELD, with one precision added by Claude
  (INTERPRETATION, Decimal semantics, checked with the standard library): an infinite tick passes _safe_tick and then
  makes round_to_tick raise decimal.InvalidOperation at CG L115 (0 x Infinity) before any broker call; it reaches OP's
  except Exception like the S027 cases. Whether the instruments file ever carries such a value stays UNKNOWN / NOT
  ESTABLISHED (A04's).
  Draft wording:
  > - P5-S017 FACT (the tick): `tick = self._safe_tick(symbol)` (CG L114). `_safe_tick` (CG L229-234) returns
  > `float(self._tick_fn(symbol))` when it is > 0, else `DEFAULT_TICK`, and returns `DEFAULT_TICK` on any exception
  > (`except Exception`, CG L233); `DEFAULT_TICK = 0.05` (orders/price_math.py L27). At the committed wiring `_tick_fn`
  > is the adapter's `_resolve_tick` (main.py L3034), whose contract (A04's) is to return the instrument cache's tick, or
  > `DEFAULT_TICK` with a once-per-symbol WARNING when the cache is unwired, the symbol unknown or the tick
  > non-positive; it never returns a non-positive value (broker/zerodha_adapter.py L1383-1407). INTERPRETATION: on this
  > wiring `_safe_tick`'s own fallbacks are reached only if `_resolve_tick` raises outside its own try (its
  > unguarded steps are the comparison `tick <= 0`, a set operation and a log call, broker/zerodha_adapter.py
  > L1397-1406; the comparison would raise TypeError only for a non-numeric tick from the instrument cache), so the
  > tick used is `_resolve_tick`'s value.
- P5-S018 FACT (trigger prices): `sl_trigger = round_to_tick(sl_price, tick, mode="nearest")` and
  `tgt_trigger = round_to_tick(tgt_price, tick, mode="nearest")` (CG L115-116). A09's `round_to_tick`
  (orders/price_math.py L30-57) quantizes `price / tick` with ROUND_HALF_UP for "nearest" using Decimal on the string
  forms and returns a float; for `tick <= 0` it returns `round(price, 2)` (L46-47), not reachable here (P5-S017).
  Inputs: from the fill path, `sl_price=fill_entry.sl_price` (the strategy stop as placed) and
  `tgt_price=actual_tgt_price` (calc_tgt_price from the fill price, OP L2872-2879, L2902-2903; FH-36, cited only); from
  the monitor's recreate, the row's stored `sl_trigger` and `tgt_trigger` (CGM L635). No check that `sl_price` or
  `tgt_price` is positive, finite or on the expected side precedes the rounding (CG L113-116).
  Check (P5 CHECK A): CONFIRMED — CG L115-116; price_math L30-57 (L46-47 tick<=0 branch; ROUND_HALF_UP via Decimal on str, returns float); OP L2872-2879, L2902-2903; CGM L635; no input check CG L113-116.
- P5-S019 FACT (limit prices): `sl_limit = calc_gtt_limit_price(exit_side, sl_trigger, self._gtt_sl_off, tick)` and
  `tgt_limit = calc_gtt_limit_price(exit_side, tgt_trigger, self._gtt_tgt_off, tick)` (CG L117-118). A09's helper
  (orders/price_math.py L220-252) returns, for "SELL", `round_to_tick(trigger * (1 - offset), tick, mode="down")` and,
  for "BUY", `round_to_tick(trigger * (1 + offset), tick, mode="up")`, and raises ValueError when `trigger_price <= 0`,
  `offset_pct < 0` or the side is neither (L243-252). The returned values are used unchanged as the two legs' LIMIT
  prices (CG L126-130). Offsets at the committed configuration: SL leg `capital.gtt_sl_limit_offset_pct: 0.03`
  (SYS L205), TGT leg `capital.sl_limit_offset_pct: 0.005` (SYS L204; P5-S001); their validators are A02's
  (core/config_loader.py L357-372). (lead: A09 PD-19, R-49, section 12)
  Check (P5 CHECK A): CONFIRMED — CG L117-118, L126-130; price_math L220-252 (raises at L244-245, L246-247, L252); SYS L204-205; core/config_loader.py L357-372.
- P5-S020 FACT and INTERPRETATION (checks absent on the computed prices): CG checks none of `sl_limit > 0`,
  `tgt_limit > 0`, `sl_limit <= sl_trigger` or `tgt_limit <= tgt_trigger` (CG L114-121); nothing re-checks the
  rounding after the helpers return. INTERPRETATION (Decimal ROUND_FLOOR arithmetic): for a SELL leg whose
  `trigger * (1 - offset)` is below one tick the limit rounds down to 0.0 (for example a 0.05 trigger with the 3%
  offset gives 0.0485, floored to 0.0 on a 0.05 tick) and is sent as the leg price (ZA L693-700); whether the broker
  rejects such a leg is A04's and the broker's (UNKNOWN / NOT ESTABLISHED). A non-positive trigger (from a
  non-positive `sl_price` or `tgt_price` rounded at CG L115-116) makes calc_gtt_limit_price raise ValueError at CG L117
  or L118, before any broker call; that ValueError is not the BrokerError the docstring names (CG L110).
  (L1-084, section 12)
  Check (P5 CHECK A): CONFIRMED — FACT and INTERPRETATION correctly separated; arithmetic re-done: 0.05 x 0.97 = 0.0485, Decimal('0.0485')/Decimal('0.05') = 0.97, ROUND_FLOOR -> 0, x 0.05 = 0.00 -> 0.0 (the TGT leg at 0.005 gives 0.04975 -> 0.0 too). The only steps between CG L118 and the broker call (CG L120-121) test the LTP and the triggers, not the limits; ZA L693-700 sends `float(sl_limit)` unchanged. Precision: a non-positive trigger also arises from a positive price below half a tick (for example 0.02 on a 0.05 tick rounds HALF_UP to 0.0), which then raises ValueError at CG L117/L118. Open point 1, section D.

### 2.2 The mandatory LTP and the distance validation
- P5-S021 FACT (fresh LTP): `last_price = self._fresh_ltp(symbol)` (CG L120). `_fresh_ltp` (CG L236-248): when a quote
  function exists it calls `q = self._quote_fn([symbol]) or {}`, `v = q.get(symbol)`,
  `ltp = getattr(v, "last_price", None)`, and returns `float(ltp)` only if `ltp and float(ltp) > 0` (CG L238-244); any
  exception inside is caught (`except Exception`), logged WARNING "cnc_gtt: LTP fetch failed for %s: %s" (CG L245-246)
  and dropped. In every other case (no quote function, symbol absent from the answer, `last_price` absent, None, 0.0 or
  negative, or an exception) it raises `BrokerError("cnc_gtt: no LTP for <symbol>; cannot place GTT (last_price is
  mandatory)")` (CG L247-248). At the committed wiring the quote function is `broker_adapter.get_quote` (main.py L3033);
  A04's contract: Live calls `kite.quote` after the rate limiter, sets `last_price=float(data.get("last_price", 0.0))`
  (0.0 when absent) and omits a symbol the broker did not return (broker/zerodha_adapter.py L1757-1806); its errors
  are translated broker errors, and the rate limiter outside the adapter's try may raise BrokerRateLimitError or
  RateLimitAbortedError (rule 7) — all caught at CG L245 and converted into the BrokerError of CG L247.
  (L1-040, section 12)
  Check (P5 CHECK A): CONFIRMED — CG L120, L236-248 (L242 reads `getattr(v, "last_price", None)` only when `v is not None`); main.py L3033; ZA L1757 (limiter outside try), L1761-1766 (translated), L1773-1798 (`float(data.get("last_price", 0.0))`; absent symbol omitted). Precision: a parse error inside the quote loop (ZA L1773-1798) is raised untranslated, and is also caught at CG L245.
- P5-S022 FACT (distance validation, "C8"): `self._validate_trigger_distance(symbol, last_price, sl_trigger,
  tgt_trigger)` (CG L121; method CG L250-262) raises BrokerError (a) when `not (sl_trigger < ltp < tgt_trigger)`, with
  the text "cnc_gtt: OCO triggers must straddle LTP for <symbol> (need sl<ltp<tgt); got sl=..., tgt=... (SL/TGT
  already breached at fill — handle via emergency exit)" (CG L253-257), and (b) when either `abs(ltp - sl_trigger) / ltp`
  or `abs(tgt_trigger - ltp) / ltp` is below `_MIN_TRIGGER_DISTANCE_PCT = 0.0025` (CG L33, L258-262), with "a trigger
  is within 0.25% of LTP ... Kite rejects". The threshold is a module literal, not configuration (CG L30-33). The
  validation uses the rounded triggers (after CG L115-116) and the fresh LTP, not the fill price. It does not look at
  `exit_side`: it always requires the stop below and the target above the LTP (CG L253).
  Check (P5 CHECK A): CONFIRMED — CG L121, L250-262, L30-33; messages as quoted.
- P5-S023 INTERPRETATION (the side the validation admits): for a SHORT entry (exit_side "BUY") a stop above and a
  target below the LTP fail test (a) (CG L253), so a GTT for a short position is never placed by this code (BrokerError
  at CG L254). At the committed configuration the three DELIVERY strategies are LONG (`direction: "LONG"`,
  config/strategies/positional_momentum_long.yaml L9, positional_sector_rotation.yaml L9, positional_swing_long.yaml
  L9; config/strategy_direction_registry.yaml L99-121), so the SELL exit side is the one reached. (L1-037, section 12)
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION from CG L253; direction L9 in the three files; config/strategy_direction_registry.yaml L99-121.

### 2.3 Place or modify, the broker calls and the result
- P5-S024 FACT (the decision): under `self._lock` the method reads `existing = self._trade_gtts.get(trade_id)`
  (CG L123-124) and releases the lock. It builds `common = dict(symbol, exit_side, qty=int(qty), sl_trigger, sl_limit,
  tgt_trigger, tgt_limit, last_price)` (CG L126-130). If `existing` is truthy it calls
  `self._adapter.modify_gtt(gtt_id=existing, **common)` and sets `modified = True` (CG L131-135); otherwise it calls
  `self._adapter.place_gtt(tag=tag, **common)` and sets `modified = False` (CG L136-138). No `product` is passed, so the
  adapter's default `product: str = "CNC"` applies to both actions (broker/zerodha_adapter.py L713, L768); `tag` is
  passed to place_gtt only. The modify sends the caller's `qty` as the GTT's new quantity (CG L127): the quantity is
  replaced, not added (comment CG L132-133 "MODIFIES the existing GTT to the new cumulative qty"). There is no check
  that the existing GTT is still active at the broker before the modify, and no comparison of the new prices or
  quantity with the cached or stored ones (CG L123-138). The committed product map's DELIVERY code is "CNC"
  (SYS L157-160; the resolver that reads it is A04's broker/product_resolver.py, pointer); no P5 code compares the
  GTT's product with the trade's ENTRY orders row (CG L98-164; CGM L486-541). INTERPRETATION: at the committed
  configuration the GTT's default "CNC" and the map's DELIVERY code agree. (L1-050, section 12)
  Check (P5 CHECK A): CONFIRMED — CG L123-138, L126-130; ZA L713, L768; comment CG L132-133; SYS L157-160 (DELIVERY "CNC" at L160). No active-check or comparison before modify (CG L123-138).
- P5-S025 FACT (A04's contract as relied on): in Live, `place_gtt` acquires the rate limiter outside its try
  (broker/zerodha_adapter.py L739), calls `kite.place_gtt(trigger_type=<OCO>, tradingsymbol=symbol, exchange="NSE",
  trigger_values=[sl_trigger, tgt_trigger], last_price=..., orders=legs)` (L740-744), where the legs are two
  `exit_side` LIMIT orders of `int(qty)` at `sl_limit` and `tgt_limit` with the product (L693-700); it raises the
  translated broker exception on failure (L745-748) and returns `str(resp.get("trigger_id") if isinstance(resp, dict)
  else resp)` (L750), so a dict answer without "trigger_id" returns the string "None". `tag` is a parameter
  (L714) that the method does not use (L726-754). `modify_gtt` acquires the rate limiter outside its try (L787), calls
  `kite.modify_gtt(trigger_id=int(gtt_id), ...)` inside the try (L789-796; a non-numeric id raises inside the try and
  is translated) and returns `str(gtt_id)`, the id it was given (L801). Neither method is gated on `delivery_enabled`
  (L722-725, L773). CG relies on the returned value only; it checks neither its form nor its truthiness (CG L134-141).
  (L1-034, L1-036, section 12)
  Check (P5 CHECK A): CONFIRMED — ZA L739 (limiter outside try), L740-744, L693-700, L745-748, L750 (`str(None)` -> "None" for a dict without trigger_id, or a None response), L714 unused, L787, L789-796 (`int(gtt_id)` inside try), L801, L722-725, L773.
- P5-S026 FACT (after the broker call): under the lock the cache is set `self._trade_gtts[trade_id] = gtt_id`, the raw
  returned string (CG L140-141); then `_persist_state(...)` (CG L145-149), an INFO log "cnc_gtt.placed" with trade_id,
  symbol, gtt_id, modified, qty, exit_side, the four prices and last_price (CG L151-160), and
  `return CncGttResult(gtt_id=str(gtt_id), sl_trigger, sl_limit, tgt_trigger, tgt_limit, modified)` (CG L161-164).
  CncGttResult is a frozen dataclass with exactly those six fields (CG L36-44).
  Check (P5 CHECK A): CONFIRMED — CG L140-141 (raw adapter return cached), L145-149, L151-160, L161-164; CncGttResult frozen with six fields CG L36-44.
- P5-S027 FACT (every exception path out of place_for_fill): place_for_fill has no try of its own (CG L98-164). It can
  raise (a) ValueError from calc_gtt_limit_price (CG L117-118; P5-S020); (b) BrokerError from `_fresh_ltp` (CG L247)
  or `_validate_trigger_distance` (CG L254, L260); (c) whatever modify_gtt or place_gtt raise (CG L134, L137): the
  adapter's translated broker exceptions, and the rate limiter's BrokerRateLimitError or RateLimitAbortedError
  (rule 7); (d) any exception from the logging call (CG L151); (e) decimal.InvalidOperation (an ArithmeticError, not a
  BrokerError) from `round_to_tick` at CG L115-116 for a None, non-numeric or infinite price (`Decimal(str(price))`,
  `quantize`; orders/price_math.py L48-56; a NaN price does not raise there); (f) from `int(qty)` at CG L127,
  TypeError for a None, ValueError for a NaN and OverflowError (not ValueError) for an infinite quantity. The
  exception classes in (e) and (f) are INTERPRETATION (Decimal and int semantics; P5-S112 has the infinite-price
  case); every one reaches OP's `except Exception` (OP L2909, L3202, L3587) or `_recreate`'s (CGM L645) and is
  classified "not LTP" (OP L3345-3359). `_safe_tick` and `_persist_state` swallow their own exceptions (CG L233-234,
  L222-227). Cases (a), (b), (e) and (f) occur before any broker write; in case (c) the cache and
  gtt_state are not written (they follow the broker call, CG L140-149). What the callers do with each: section 3 (FEE
  and OP) and section 6 (`_recreate`).
  (corrected at check: P5 CHECK A, P5-S027)
  (corrected at E4: Round 6 record, section 2, S027, precision by Claude)
  Check (P5 CHECK A): CORRECTED — (a) to (d) are right (CG L117-118, L247, L254, L260, L134, L137, L151; swallowed at CG L233-234, L222-227; cache and row follow the broker call, CG L140-149). The list is not complete. Also raised: decimal.InvalidOperation (an ArithmeticError, not a BrokerError) from `round_to_tick` at CG L115-116 for a None, non-numeric or infinite price (`Decimal(str(price))`, `quantize`; orders/price_math.py L48-56); TypeError or ValueError from `int(qty)` at CG L127 for a None, NaN or infinite quantity. Both occur before any broker call. FACT for the calls; the exception classes are INTERPRETATION (Decimal and int semantics; P5-S112 has the infinite-price case). Every one of them reaches OP's `except Exception` (OP L2909, L3202, L3587) or `_recreate`'s (CGM L645) and is classified "not LTP" (OP L3345-3359).
  Resolution (Round 6 record, section 2, S027): UPHELD, with one precision by Claude: int(qty) (CG L127) raises
  TypeError for None, ValueError for NaN and OverflowError (not ValueError) for an infinite quantity (standard library
  check); a NaN price does not raise in round_to_tick. All reach OP's except Exception (OP L2909, L3202, L3587) or CGM
  L645.
  Draft wording:
  > - P5-S027 FACT (every exception path out of place_for_fill): place_for_fill has no try of its own (CG L98-164). It can
  > raise (a) ValueError from calc_gtt_limit_price (CG L117-118; P5-S020); (b) BrokerError from `_fresh_ltp` (CG L247)
  > or `_validate_trigger_distance` (CG L254, L260); (c) whatever modify_gtt or place_gtt raise (CG L134, L137): the
  > adapter's translated broker exceptions, and the rate limiter's BrokerRateLimitError or RateLimitAbortedError
  > (rule 7); (d) any exception from the logging call (CG L151). `_safe_tick` and `_persist_state` swallow their own
  > exceptions (CG L233-234, L222-227). Cases (a) and (b) occur before any broker write; in case (c) the cache and
  > gtt_state are not written (they follow the broker call, CG L140-149). What the callers do with each: section 3 (FEE
  > and OP) and section 6 (`_recreate`).

### 2.4 The hot cache and the durable gtt_state writes (A03's store methods at their call sites)
- P5-S028 FACT (`_persist_state`, CG L190-227): with no store it returns (CG L198-199; not the committed wiring,
  main.py L3035). It takes `now = now_ist().isoformat()` (CG L200). For a modify it calls
  `self._store.update_gtt_state_legs(gtt_id=..., qty, sl_trigger, sl_limit, tgt_trigger, tgt_limit, updated_at=now)`
  (CG L202-206), whose SQL is `UPDATE gtt_state SET qty, sl_trigger, sl_limit, tgt_trigger, tgt_limit, updated_at
  WHERE gtt_id = ?` in its own transaction, returning the row count (core/state_store.py L2345-2368): the predicate is
  the gtt_id only, with no `status = 'ACTIVE'` condition, although CG's docstring says "UPDATEs the existing ACTIVE
  row" (CG L194-195). If no row was affected it calls `insert_gtt_state(...)` (CG L207-215). For a fresh place it calls
  `insert_gtt_state(gtt_id, trade_id, symbol, exit_side, qty, sl_trigger, sl_limit, tgt_trigger, tgt_limit,
  created_at=now)` (CG L216-221), whose SQL inserts the row with `status` 'ACTIVE' (the parameter default),
  `needs_review` 0 and `last_verified_at = created_at = updated_at` in its own transaction (core/state_store.py
  L2314-2343). Any exception is caught (`except Exception`), logged ERROR "cnc_gtt: gtt_state persist FAILED (broker
  GTT stands; reconcile heals)" with trade_id, gtt_id, modified and the error text, and dropped (CG L222-227);
  place_for_fill then returns success (CG L161-164). (R-31, section 12)
  Check (P5 CHECK A): CONFIRMED — CG L198-200, L202-221, L222-227; SS L2345-2368 (`WHERE gtt_id = ?`, returns `cur.rowcount`), SS L2314-2343 (status default 'ACTIVE' L2327, `needs_review` literal 0 and `last_verified_at = created_at = updated_at` L2338-2342); docstring CG L194-195 quoted correctly.
- P5-S029 FACT and INTERPRETATION (what the persist cannot store): `gtt_state.gtt_id` is `INTEGER PRIMARY KEY`
  (core/schema.sql L1220; A03's DDL) and `trade_id` carries a FOREIGN KEY to trades (L1237). INTERPRETATION (SQLite
  semantics): an id string that converts to an integer (a numeric broker trigger id) is stored as that integer; a
  non-numeric id, such as the "None" of P5-S025, cannot be stored in an INTEGER PRIMARY KEY column and the INSERT fails;
  an id already present fails the primary key. Either failure is swallowed (P5-S028): the broker GTT (if any), the hot
  cache entry (P5-S026) and OP's `exits_verified = 1` (section 3) then exist with no gtt_state row. What follows for
  such a trade: the reconciler's delivery exclusion is built from ACTIVE gtt_state rows only (ORC L865-870; A12's,
  pointer) and the monitor's per-row ladder never sees it (CGM L128, L144-147); the adoption prepass may later insert a
  row for a broker-active GTT without one (section 6). (L1-016, L1-034, section 12)
  Check (P5 CHECK A): CONFIRMED — core/schema.sql L1220, L1237; INTERPRETATION (SQLite INTEGER PRIMARY KEY affinity) correctly labelled; ORC L865-870; CGM L128, L144-147.
- P5-S030 FACT (the hot cache): `self._trade_gtts` maps a trade_id to the last returned gtt_id string (CG L84, L141).
  It is read by place_for_fill (CG L123-124) and by `gtt_for` (CG L87-89), which has no non-test caller (`git grep
  gtt_for(`), and emptied for one trade by `forget` (CG L91-96), called only by CGM L606 (after a GTT exit) and CGM L632
  (before a recreate). It is filled by place_for_fill (CG L141) and by `hydrate_from_store` (CG L178-185). Nothing
  removes an entry when a trade closes by any route other than the monitor's GTT exit (no other caller of `forget`).
  Check (P5 CHECK A): CONFIRMED — CG L84, L141, L123-124, L87-89 (no non-test caller of `gtt_for`), L91-96; `forget` callers CGM L606, L632 only; hydration CG L178-185. Precision: the monitor's "dup" branch (CGM L552-556) also returns without `forget`, so only the non-dup GTT exit (CGM L606) removes an entry for a closed trade.
- P5-S031 FACT and INTERPRETATION (the lock's scope): `self._lock` is held only for the cache read (CG L123-124), the
  cache write (CG L140-141), `gtt_for`, `forget` and the hydration loop (CG L179-185); it is not held across the LTP
  fetch, the validation, the broker call or the persist (CG L120-149). INTERPRETATION: two place_for_fill calls for the
  same trade that both read no cache entry before either writes one would each call place_gtt; the later cache write
  wins and each call inserts its own ACTIVE gtt_state row under its own gtt_id. Which callers can overlap (the fill
  path, the exit retry and the monitor's recreate run on different threads, P5-S014 and section 10) is listed in
  section 10; P7 consolidates the race. (L1-016, section 12)
  Check (P5 CHECK A): CONFIRMED — CG L123-124, L140-141, L88, L95, L179-185; nothing held across CG L120-149. INTERPRETATION correctly labelled.

## 3. The hand-back to A10's code: FH-08's DELIVERY branch and FH-34 at their callers

### 3.1 FH-08's DELIVERY branch (FEE L146-177; the file stays A10's)
- P5-S032 FACT (what place_for_fill receives there): when `intent == "DELIVERY" and self._cnc_gtt is not None`
  (FEE L151), FEE sets `exit_side = "SELL" if entry_side == "BUY" else "BUY"` (FEE L152; any other `entry_side` value
  gives "BUY") and calls `self._cnc_gtt.place_for_fill(symbol=symbol, exit_side=exit_side, qty=qty,
  sl_price=sl_price, tgt_price=tgt_price, trade_id=trade_id, tag=tag)` (FEE L153-156). `order_protocol` and
  `entry_fill` (FEE L124, L133) are not passed; `qty`, `sl_price` and `tgt_price` are passed as received, with no check
  in FEE. Every OP caller passes `tag=trade_id` (OP L2906, L3200, L3584), which place_for_fill forwards to place_gtt
  (CG L137), where it is not used (P5-S025). (lead: A10 P5-S007; P1-S060, CONFIRMED at check)
  Check (P5 CHECK A): CONFIRMED — FEE L151-156, L124, L133; OP L2906, L3200, L3584 (`tag=trade_id`); CG L137; ZA L714 unused.
- P5-S033 FACT (what it returns there): FEE logs INFO "full_entry_engine.cnc_gtt_exit" with trade_id, symbol,
  `res.gtt_id`, `res.modified`, qty, exit_side, `res.sl_trigger`, `res.tgt_trigger` (FEE L157-164) and returns
  `ExitLegsResult(sl_broker_order_id=f"gtt:{res.gtt_id}", sl_internal_id=f"gtt:{res.gtt_id}", sl_order_type="GTT",
  sl_trigger_price=res.sl_trigger, sl_price=res.sl_limit, tgt_broker_order_id=f"gtt:{res.gtt_id}",
  tgt_internal_id=f"gtt:{res.gtt_id}", tgt_price=res.tgt_trigger, tgt_placed=True, is_gtt=True, gtt_id=res.gtt_id)`
  (FEE L165-177). `sl_clamped` and `tgt_clamped` keep their default False (LIM L102-103); `res.tgt_limit` and
  `res.modified` are not carried into the result (FEE L165-177). The ExitLegsResult fields `is_gtt` and `gtt_id` are
  declared at LIM L104-109 (FH-11, P1's).
  Check (P5 CHECK A): CONFIRMED — FEE L157-177; LIM L102-103, L104-109.
- P5-S034 FACT (exceptions at FEE): FEE.place_deferred_exits has no try (FEE L121-211), so every exception of
  place_for_fill (P5-S027) leaves FEE unchanged and reaches the OP caller's except clause. The FEE docstring names only
  ValueError (bad protocol) and BrokerError (FEE L142-144); the GTT branch can also pass on calc_gtt_limit_price's
  ValueError and the rate limiter's RateLimitAbortedError (P5-S027). (P1-S060)
  Check (P5 CHECK A): CONFIRMED — FEE L121-211 has no try; docstring FEE L142-144. Add the exceptions of P5-S027's correction (InvalidOperation, int() errors), which also pass through FEE unchanged.
- P5-S035 FACT (the callers; exclusive claim): `git grep place_deferred_exits` over all non-test files (D-07
  exclusions; scripts/, ops_dashboard/ and reports/ included) finds three calls, OP L2897 (`_place_limit_triple_exits`,
  the fill path), OP L3191 (`_place_co_tgt_exit`, the CO_PLUS_TGT path) and OP L3575 (`_retry_limit_triple_exits`, the
  exit retry); the other matches are the definition (FEE L121), comments or docstrings (OP L117, L490, L2852,
  L2948, L3149), an error-message string and a log event name (FEE L185, L190), and document matches (PATHS.md L358,
  docs/SYSTEM_MAP.md L1143, L1391 and other docs/*.md files); none is a call. No getattr form with the name as a string exists (same search). The TGT-only retry goes through
  `place_deferred_tgt_only` (FEE L213-236), which has no DELIVERY gate (P2-M02, P2's check; pointer to P2 and SQ-1).
  The comment above the gate calls it "the SINGLE centralized gate — all order_placer call sites (full / partial /
  retry) flow through here" (FEE L146-150); it is intent text, and the TGT-only route does not pass through the gate.
  (corrected at check: P5 CHECK A, P5-S035)
  Check (P5 CHECK A): CORRECTED — The three calls are right (OP L2897, L3191, L3575; definition FEE L121; no getattr form). The list of "other matches" is incomplete: the same `git grep` also returns OP L2948 (comment) and FEE L185, L190 (an error-message string and a log event name), plus document matches (PATHS.md L358, docs/SYSTEM_MAP.md L1143, L1391 and other docs/*.md files); none is a call. FEE L213-236 has no DELIVERY gate; FEE L146-150 quoted correctly; OP L2736 is the TGT-only call (in `retry_tgt_for_trade`, OP L2660).
  Draft wording:
  > - P5-S035 FACT (the callers; exclusive claim): `git grep place_deferred_exits` over all non-test files (D-07
  > exclusions; scripts/, ops_dashboard/ and reports/ included) finds three calls, OP L2897 (`_place_limit_triple_exits`,
  > the fill path), OP L3191 (`_place_co_tgt_exit`, the CO_PLUS_TGT path) and OP L3575 (`_retry_limit_triple_exits`, the
  > exit retry); the other matches are the definition (FEE L121) and comments or docstrings (OP L117, L490, L2852,
  > L3149). No getattr form with the name as a string exists (same search). The TGT-only retry goes through
  > `place_deferred_tgt_only` (FEE L213-236), which has no DELIVERY gate (P2-M02, P2's check; pointer to P2 and SQ-1).
  > The comment above the gate calls it "the SINGLE centralized gate — all order_placer call sites (full / partial /
  > retry) flow through here" (FEE L146-150); it is intent text, and the TGT-only route does not pass through the gate.

### 3.2 What each caller does with an `is_gtt` result and with an exception
- P5-S036 FACT (caller 1, the fill path, OP L2896-2953): on success, `if getattr(legs, "is_gtt", False):` calls
  `self._finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, reason)` and returns (OP L2951-2953): no orders row,
  no fill-map entry, no order-monitor tracking, no after-check on this route (comment OP L2947-2950; P1-S038). On any
  exception (`except Exception`, OP L2909): if `self._is_ltp_validation_error(exc)` it calls `_add_to_exit_retry(...)`
  and returns (OP L2911-2919; P2's FH-22); otherwise it logs the exception and CRITICAL
  "LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" with the trade's intent (OP L2922-2938), calls
  `_emergency_market_exit(trade_id, fill_entry, qty_filled, reason=f"sl_placement_failed: {type(exc).__name__}")`
  (OP L2940-2943; P2's FH-29) and `_fire_hard_kill_for_unprotected_position(trade_id, exc)` (OP L2944; P2's FH-26;
  A13's kill switch), and returns (OP L2945). Nothing is re-raised.
  Check (P5 CHECK A): CONFIRMED — OP L2896-2953 as stated (L2909 except, L2911-2919, L2922-2938, L2940-2943, L2944, L2945, L2951-2953; comment L2947-2950). See P5-S014's correction for the guards before the try (OP L2863-2868, L2872-2879).
- P5-S037 FACT and INTERPRETATION (how the placer's own exceptions are classified there): `_is_ltp_validation_error`
  (OP L3330-3359) returns True only for a BrokerError or OrderRejectedError whose `context["kite_status_code"]` is 16418,
  or whose lower-cased message or `context["rejection_reason"]` contains "trigger price" or "ltp cannot be validated"
  (OP L3345-3357); `BrokerError(message)` built with no keyword arguments has an empty context (core/exceptions.py
  L47-49, L158). FACT from the literals: the placer's three BrokerError texts ("cnc_gtt: no LTP for ...", "cnc_gtt: OCO
  triggers must straddle LTP ...", "cnc_gtt: a trigger is within ... of LTP ...", CG L247-248, L254-257, L260-262)
  contain neither phrase, so they return False; calc_gtt_limit_price's ValueError and RateLimitAbortedError are not
  BrokerError or OrderRejectedError and return False. INTERPRETATION: on the fill path a DELIVERY fill whose GTT is
  refused by the placer's own checks (no LTP, triggers not straddling the LTP, a trigger within 0.25%) or whose prices
  make the helper raise is followed by the emergency market exit and the hard kill, as the straddle message itself
  says ("handle via emergency exit", CG L257); a broker rejection from place_gtt or modify_gtt goes to the exit retry
  only if its translated context or text matches (which texts the broker returns is A04's and the broker's: UNKNOWN /
  NOT ESTABLISHED). What the emergency exit sends for a DELIVERY trade (its product from `fill_entry.intent`,
  OP L3935, L3964) is P2's (FH-29).
  Check (P5 CHECK A): CONFIRMED — OP L3330-3359 (also L3341-3342: SLUnplaceableError -> False); core/exceptions.py L47-49, L158 (no `__str__` override in L30-49, so `str(exc)` is the message); the three CG texts contain neither phrase (their symbol part is an NSE tradingsymbol); ValueError, RateLimitAbortedError (core/exceptions.py L284, a TradingSystemError) and decimal.InvalidOperation are not BrokerError/OrderRejectedError. FACT/INTERPRETATION split correct; OP L3935, L3964 product from `fill_entry.intent` as stated (P2's).
- P5-S038 FACT and INTERPRETATION (caller 2, `_place_co_tgt_exit`, OP L3190-3326): on any exception it logs CRITICAL
  "CO_TGT_FAILED_POSITION_UNPROTECTED", calls `_fire_hard_kill_for_unprotected_position` and returns (OP L3202-3220): no
  emergency exit and no retry. On success it has no `is_gtt` test (OP L3222-3326): a GTT result would be persisted as a
  TGT orders row with `broker_order_id=legs.tgt_broker_order_id` ("gtt:<id>"), order type LIMIT, the product resolved
  from the intent and `price=legs.tgt_price` (the TGT trigger) (OP L3235-3253), registered in the fill map under
  `legs.tgt_internal_id` ("gtt:<id>") (OP L3277-3286), tracked by the order monitor with broker id "gtt:<id>"
  (OP L3287-3296) and passed to the after-check (OP L3322-3326). INTERPRETATION (what the code would do): this
  combination needs a DELIVERY trade whose `fill_entry.order_protocol` is "CO_PLUS_TGT"; at the committed wiring every
  trade's protocol is "LIMIT_TRIPLE" (P5-S012), so it is not reached. KNOWN DEFECT test: (c) fails (no committed or
  documented option sets a per-trade CO_PLUS_TGT protocol in OP.place, OP L961); recorded as FACT and INTERPRETATION.
  Check (P5 CHECK A): CONFIRMED — OP L3190-3220 (no retry, no emergency exit), L3222-3326 (no `is_gtt` test), L3235-3253, L3277-3286, L3287-3296, L3322-3326; also a `qty_filled <= 0` early return OP L3157-3162 and a product-resolver-None branch OP L3223-3233 (resolver wired, main.py L3070). Label supported. KNOWN DEFECT conditions (A01_AUDIT section 1.6): (a) fails as well as (c): the CO path implements no handling of a GTT result at all (a requirement not implemented); (b) not established (mis-recording, not a certain failure by language semantics); (c) fails as the writer says (no committed or documented option sets the protocol; OP L961; `default_order_protocol` is passed by no caller, `git grep`); (d) would hold (FEE L146-150 and OP L2947-2950 state that all call sites inherit the GTT gate). FACT and INTERPRETATION is the right label.
- P5-S039 FACT (caller 3, the exit retry, OP L3491-3654): before the FEE call the retry drops a queue entry older than
  `_EXIT_RETRY_TTL_SEC` (OP L3510-3520), skips a trade whose status is not OPEN or PARTIAL (OP L3522-3530) and, when
  `store.get_sl_order_for_trade(trade_id)` finds an SL orders row, calls `retry_tgt_for_trade` instead and returns
  (OP L3532-3542) (P2's FH-24). It then calls FEE with `intent=fill_entry.intent` (OP L3575-3586). With an `is_gtt`
  result it calls `self._finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, "exit_retry")` and returns
  (OP L3650-3654; P2-S109). On an exception: an LTP-validation error with retries left re-queues (OP L3590-3606); an
  LTP-validation error with retries exhausted, or any other error, runs the emergency exit and the hard kill
  (OP L3607-3648). The classification of the placer's exceptions is as in P5-S037. INTERPRETATION: the GTT route
  writes no SL orders row (P5-S041), but SL orders rows have other writers, for example A12's G5b recovery SL
  (`_g5b_crash_recovery_sl` ORC L3159; `insert_order` with leg "SL", ORC L3339-3342; called at ORC L1003 and L3583);
  a DELIVERY trade waiting in the retry queue has no ACTIVE gtt_state row, so it is not in the reconciler's delivery
  exclusion (ORC L865-870, L978-981), and G5b skips only fills younger than 10 s (ORC L174, L3225); OP L3532-3533's
  own comment names "a G5b recovery SL placed while this retry waited for a tick". So the SL-row guard at OP L3536
  diverts a DELIVERY trade only if another writer has placed an SL row for it; whether A12's G5b fires for such a
  trade, and with which product, is A12's (pointer; the writer's SQ-1, P5-S121). For a DELIVERY trade the exit retry is entered only after a first attempt that raised an LTP-validation error (OP
  L2911-2919), which by P5-S037 can come only from the broker's answer, not from the placer's own checks.
  (corrected at check: P5 CHECK A, P5-S039)
  (corrected at E4: Round 6 record, section 2, S039 and S121; section 4, H5-3)
  Check (P5 CHECK A): CORRECTED — FACT part confirmed (OP L3510-3520, L3522-3530, L3532-3542, L3575-3586, L3590-3606, L3607-3648, L3650-3654; `_retry_limit_triple_exits` is called only at OP L3489, `_add_to_exit_retry` only at OP L2912). The INTERPRETATION "the SL-row guard at OP L3536 never diverts" is too strong: the GTT route writes no SL orders row (OP L2530-2552), but SL orders rows have other writers, for example A12's G5b recovery SL (`insert_order(... leg="SL" ...)`, ORC L3327-3342), and a DELIVERY trade waiting in the retry queue has no ACTIVE gtt_state row, so it is not in the reconciler's delivery exclusion (ORC L865-870, L978-981). INTERPRETATION: the guard diverts a DELIVERY trade only if another writer has placed an SL row for it; whether A12's code does so for such a trade is A12's (pointer; the writer's SQ-1, P5-S121). The last sentence (entry only after an LTP-validation error, which only a broker answer can produce) stands.
  Resolution (Round 6 record, section 2, S039 and S121; section 4, H5-3): UPHELD; the record gives the G5b insert as ORC
  L3339-3342 (the check: L3327-3342) and adds that G5b skips only fills younger than 10 s (ORC L174, L3225) and that OP
  L3532-3533's own comment names a G5b recovery SL. Whether G5b fires for such a trade, and with which product, is A12's
  (pointer); SQ-1 goes to P7 as a cross-part item with its premise corrected.
  Draft wording:
  > - P5-S039 FACT (caller 3, the exit retry, OP L3491-3654): before the FEE call the retry drops a queue entry older than
  > `_EXIT_RETRY_TTL_SEC` (OP L3510-3520), skips a trade whose status is not OPEN or PARTIAL (OP L3522-3530) and, when
  > `store.get_sl_order_for_trade(trade_id)` finds an SL orders row, calls `retry_tgt_for_trade` instead and returns
  > (OP L3532-3542) (P2's FH-24). It then calls FEE with `intent=fill_entry.intent` (OP L3575-3586). With an `is_gtt`
  > result it calls `self._finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, "exit_retry")` and returns
  > (OP L3650-3654; P2-S109). On an exception: an LTP-validation error with retries left re-queues (OP L3590-3606); an
  > LTP-validation error with retries exhausted, or any other error, runs the emergency exit and the hard kill
  > (OP L3607-3648). The classification of the placer's exceptions is as in P5-S037. INTERPRETATION: on the GTT route
  > the SL-row guard at OP L3536 never diverts, because the GTT route writes no SL orders row (P5-S041); for a
  > DELIVERY trade the exit retry is entered only after a first attempt that raised an LTP-validation error (OP
  > L2911-2919), which by P5-S037 can come only from the broker's answer, not from the placer's own checks.

### 3.3 FH-34: OP._finalize_cnc_gtt (OP L2530-2552) at its calls OP L2952 and OP L3653
- P5-S040 FACT (what it logs and writes): `_finalize_cnc_gtt(trade_id, fill_entry, qty_filled, legs, reason)` logs
  INFO "order_placer.cnc_gtt_placed" with trade_id, `fill_entry.symbol`, `legs.gtt_id`, qty_filled, `legs.sl_trigger_price`
  as sl_trigger, `legs.sl_price` as sl_limit, `legs.tgt_price` as tgt_trigger and reason (OP L2538-2545), then calls
  `self._om.record_exits_verification(trade_id, 1, f"GTT placed (CNC overnight protection); gtt_id={legs.gtt_id}")`
  inside `try ... except Exception: pass` (OP L2546-2552): a failure of that write is dropped with no log. OM's method
  runs `UPDATE trades SET exits_verified = ?, exits_verify_detail = ?, updated_at = ? WHERE trade_id = ?` in its own
  transaction, with no status predicate (OM L272-287; FH-16, P1's, as consumed). The two calls pass `reason` (the fill
  path's "entry_fill" or the partial path's reason, OP L2952) and the literal "exit_retry" (OP L3653). It reads no
  state and checks nothing about `legs.gtt_id` (OP L2530-2552). (lead: A10 P5-S009; P1-S102)
  Check (P5 CHECK A): CONFIRMED — OP L2530-2552 (log L2538-2545; write L2546-2550 in try/except-pass L2551-2552); OM L272-287 (no status predicate); OP L2952 passes `reason` ("entry_fill" from OP L2162 or the partial reasons of OP L1887, L2077), OP L3653 "exit_retry".
- P5-S041 FACT (what it does not do): it inserts no orders row (no `insert_orders_atomic`), adds no fill-map entry,
  calls no `order_monitor.track`, runs no `_verify_exits_placed`, registers no manager and writes no trades.status or
  gtt_state (OP L2530-2552); its docstring says so (OP L2532-2537). The docstring's "DURABLE gtt_id persistence
  (carry-state columns) lands in Phase 2 — P1 is schema-neutral" (OP L2536-2537) is intent text: the durable mirror is
  written by the placer itself (P5-S028), not by OP. After it returns the trade stays in the status the fill path left
  (OPEN or PARTIAL; P1's) with `exits_verified = 1` and no SL, TGT or EOD orders rows.
  Check (P5 CHECK A): CONFIRMED — OP L2530-2552 performs none of the listed actions; docstring OP L2532-2537 quoted correctly; durable mirror written by the placer (CG L145-149).
- P5-S042 INTERPRETATION (what this means for the later paths; pointers only): (a) P4's exit-fill path
  (`_handle_exit_fill`, OP L2275-2528, FH-30) is driven by fill-map entries of exit legs; a GTT trade has none, so the
  order the broker creates when a GTT triggers is not dispatched by OP, and the trade is closed by the monitor's GTT
  exit instead (section 5), not by OM.close_trade (FH-33); (b) P2's exit retry and TGT retry read SL orders rows
  (OP L3536; OP L2687-2695 per P2-M02), which the GTT route never writes (P2-M02, SQ-1); (c) P1's after-check never runs
  for a GTT result (P1-S038, P1-S102); (d) the manager registrations in `_handle_entry_fill` (OP L2172-2240, FH-05) follow the placement call and do not
  look at the GTT result; their own conditions (a breakeven manager and a strategy object, OP L2174-2179; protocol
  "CO_PLUS_TGT" for the smart target, OP L2204-2205) decide, and P1-S115 records that none is reached on the committed
  wiring (P1's and P3's); (e) the reconciler excludes a trade with an ACTIVE gtt_state row from its
  position, SL and exit checks (ORC L860-883, L975-981; A12's), so a trade whose gtt_state persist failed (P5-S029) is
  not excluded. Each consequence beyond these pointers belongs to the part or topic named.
  Check (P5 CHECK A): CONFIRMED — Pointers verified: (a) exit-fill dispatch needs a fill-map entry (OP L2275-2527; `_fill_map` writes listed at OP L824, L1590-1655, L2634, L2786, L3050-3071, L3278, L3708-3729, L3977; none for a GTT); (b) OP L3536 and Guard 1 OP L2687-2695 (`get_sl_order_for_trade`, L2690); (c) and (d) OP L2172-2240 (L2174-2179, L2204-2205); (e) ORC L860-883, L975-981. INTERPRETATION label right.

## 4. The monitor: each reconcile pass, gathering, matching and every outcome (F21, F23, F24)

### 4.1 One reconcile pass, in execution order
- P5-S043 FACT (entry and the in-hours flag): `reconcile(self, *, in_hours=None) -> List[str]` (CGM L108). With
  `in_hours` None it calls `bool(self._in_hours())` (CGM L111-112), the market-hours predicate of main.py L3108
  (`market_windows.is_market_open(now)`; A01's); the start-up call passes nothing (ORC L437) and the poll call passes
  `in_hours=True` (ORC L687). CGM does not guard the predicate: an exception there leaves reconcile and is caught by
  ORC L438 (start-up), which logs ERROR and skips the whole pass.
  Check (P5 CHECK A): CONFIRMED — CGM L108, L111-112; main.py L3108; ORC L437 (no argument), L687 (`in_hours=True`); predicate unguarded in CGM; ORC L438-439.
- P5-S044 FACT (the order of a pass): (1) if `in_hours` and the pre-open queue is not empty, `_drain_preopen()` runs
  first, before any broker read (CGM L119-120; section 6); (2) `_gather()` (CGM L122); if it returns None the pass
  returns `[*actions, "deferred:broker_unavailable"]` with nothing else done (CGM L123-125); (3)
  `rows = self._store.get_active_gtt_states()` (CGM L128; `SELECT * FROM gtt_state WHERE status = 'ACTIVE'`,
  core/state_store.py L2379-2382), not inside a try; (4) `_announce_paper_carry_blind_spot(rows)` (CGM L132), which
  returns `[]` at once unless `self._mode == "PAPER"` (CGM L393-394), so in Live it does nothing (the rest of that
  method is paper-only and is not traced, rule 9); (5) the rows are grouped by trade_id and every trade with more than
  one ACTIVE row gets `_soft_kill(...)` (CGM L135-142); (6) every row of a trade with exactly one ACTIVE row goes to
  `_handle_row(r, broker_gtts, held_qty, in_hours)` (CGM L144-147); (7) `_orphan_sweep_and_cap(broker_gtts, rows)`
  (CGM L150; section 6); (8) the effect counter adds `len(actions)` if any (CGM L154-155), and the list is returned
  (CGM L156). Neither caller reads the returned list (ORC L437, L687).
  Check (P5 CHECK A): CONFIRMED — CGM L119-120, L122-125, L128 (SS L2379-2382), L132 with L393-394, L135-142, L144-147, L150, L154-156; ORC L437, L687 ignore the return.
- P5-S045 FACT (exceptions inside a pass): there is no try around steps (3) to (7) (CGM L128-150) and none per row
  (CGM L144-147). An exception from the ACTIVE-row read, from a store write inside `_handle_row` that is not itself
  guarded (for example `touch_gtt_state_verified` at CGM L511, `set_gtt_state_needs_review` at CGM L661, the store
  calls of `_finalize_gtt_exit` outside its try, section 5) or from the orphan sweep's row read (CGM L339) leaves
  reconcile; the later rows of that pass are not handled, the orphan sweep and the counter are skipped, and the
  reconciler's catch logs ERROR "cnc_gtt_monitor startup reconcile failed" (ORC L438-439) or "cnc_gtt_monitor.reconcile
  failed" (ORC L688-689); no alert is sent by either catch. The next pass starts again from step (1).
  Check (P5 CHECK A): CONFIRMED — No try in CGM L128-150 or per row; unguarded writes CGM L511, L661, L555, L605 (and L646 in `_recreate`'s except); row read L339; ORC L438-439, L688-689 log only. Precision: step (1) (`_drain_preopen`, CGM L119-120) is also outside any try (its read CGM L683 and the recreate's except write CGM L646).

### 4.2 Gathering (A04's reads at their call sites)
- P5-S046 FACT (`_gather`, CGM L434-483): inside one try it calls `self._adapter.get_gtts() or []`,
  `self._adapter.get_holdings() or []` and `self._adapter.get_positions() or []` (CGM L437-440); any exception
  (`except Exception`) is logged ERROR "cnc_gtt_monitor: broker gather failed", alerted WARNING "GTT reconcile
  deferred" and turned into a None return (CGM L441-445), so one failed read defers the whole pass. The rate limiter's
  errors (rule 7) are caught here too. A04's contracts as relied on: `get_gtts` returns `list(res or [])`
  (broker/zerodha_adapter.py L945), so a None SDK answer is an empty list; `get_holdings` iterates `raw or []`
  (L993) and `get_positions` takes `raw.get("net", [])` only when the answer is a dict, else `[]` (L1277). The Y4 rule
  in the docstrings ("never treat no-data as no-positions", CGM L24-26, L435-436) is implemented for exceptions only;
  an empty list from any of the three reads is used as the broker's answer (CGM L437-440). (L1-034, R-10, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L434-445; ZA L939-945 (`list(res or [])` L945), L986-993, L1266-1277; docstrings CGM L24-26, L435-436 quoted correctly.
- P5-S047 FACT (the broker-GTT map): for each element `g`, `gid = g.get("id")` when `g` is a dict, else
  `getattr(g, "id", None)`; when `gid` is not None the map gets `broker_gtts[str(gid)] = g` (CGM L447-451). An element
  without an id is skipped silently; a repeated id keeps the last element. The GTT payload is the SDK's own dict,
  not translated by the adapter (broker/zerodha_adapter.py L941-945; A04 CS-12). (L1-046, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L447-451; ZA L941-945 returns the SDK's list untranslated.
- P5-S048 FACT (the held quantity per symbol): for every holdings row `sym = getattr(h, "symbol", None) or
  h.get("symbol")` (dict only) and `qty = getattr(h, "qty", 0) or h.get("qty", 0)` (dict only), and when `sym` is
  truthy `held[sym] = held.get(sym, 0) + int(qty)` (CGM L453-458): every row counts, whatever its product or sign,
  and repeated symbols are summed. For every positions row whose `str(product).upper()` is "CNC" (CGM L459-462),
  `held[sym] += max(0, int(qty))` (CGM L463-482): a negative (sold) same-day CNC position adds 0, a positive one adds its
  quantity; non-CNC positions are ignored. Only the product is upper-cased; symbols are used as the broker gives them
  (CGM L455, L463). A04's Live rows: Holding objects with `qty = quantity + t1_quantity`, rows whose total is 0 dropped,
  product as given (default "CNC") (broker/zerodha_adapter.py L992-1002); Position objects from the "net" list with
  quantity 0 dropped and product as given (L1277-1288). (L1-041, L1-042, L1-051, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L453-482 (L455-458 holdings, L459-462 product filter, L463-464, L482 `max(0, int(qty))`); ZA L992-1002 (total = quantity + t1_quantity, 0 dropped, product default "CNC"), L1277-1288 (net list, 0 dropped, product default "").
- P5-S049 INTERPRETATION and UNKNOWN (what the held figure means): `held` is the account's whole quantity of the
  symbol (all holdings rows plus same-day CNC buys), not the trade's: shares of the same symbol held for any other
  reason (a human holding, another trade) are included (CGM L453-482). Whether the broker can report the same shares
  both in holdings (`t1_quantity`) and in the net positions on the day after a buy, which this sum would count twice,
  is the broker's behaviour: UNKNOWN / NOT ESTABLISHED (A04; the comment at CGM L466-481 describes one T+1 case as
  intent text). A negative holdings total is not dropped by the adapter (it drops only 0, L995) nor by the monitor, and
  would lower `held` (A04 RD-16's UNKNOWN stays).
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION and UNKNOWN correctly labelled; CGM L453-482, comment L466-481 intent text; ZA L995 drops only 0.

### 4.3 Matching a gtt_state row with the broker (F23)
- P5-S050 FACT (keys compared): a row is matched with the broker GTT by `str(r["gtt_id"])` against the map's string
  keys (CGM L488, L498), with the held quantity by the exact symbol string `r["symbol"]` (CGM L489, L491), and its
  quantity `int(r["qty"])` is compared with `held` by equality (CGM L490, L510, L515, L531). The broker GTT's status is
  read as `str(bg.get("status", "")).lower()` when the entry is a dict, else "" (CGM L499). `_handle_row` does not read
  or compare the broker GTT's trigger values, leg prices, leg quantities, transaction type or exchange
  (CGM L486-541), does not read the trades row (status, qty_filled, direction) and does not compare the row with the
  placer's hot cache. (L1-046, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L488-491, L498-499 (status "" also when `bg` is falsy, e.g. an empty dict), L510, L515, L519, L531; nothing else of the payload, the trades row or the cache is read in CGM L486-541.
- P5-S051 INTERPRETATION (what the matching cannot see): a GTT whose prices or leg quantity were changed at the broker
  (for example by hand) is "healthy" if it is active and the account holds exactly the row's quantity (CGM L510-512);
  a trade whose status is no longer OPEN or PARTIAL but whose gtt_state row is still ACTIVE is handled by the same
  ladder (the trade status is tested only inside `_finalize_gtt_exit`, section 5).
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION from CGM L486-541 (trades status read only at CGM L552 inside `_finalize_gtt_exit`).

### 4.4 Every outcome of `_handle_row` (F21, F24), in the order of the code
- P5-S052 FACT (rows flagged for review): `if r["needs_review"]: return f"needs_review:{symbol}"` (CGM L495-496) runs
  before any broker comparison: no action, no alert, no write. Such a row still counts in the M2 grouping (CGM
  L135-142) and in the orphan sweep's set of ACTIVE ids (CGM L323), so its broker GTT is neither recreated nor
  swept. No A11 code clears the flag (section 7, P5-S093).
  Check (P5 CHECK A): CONFIRMED — CGM L495-496 precedes L498-501; flagged rows still enter `by_trade` (CGM L135-142) and `active_ids` (CGM L323); no clear in A11 code (see P5-S093).
- P5-S053 FACT (rung 1, the broker reports "triggered"): `triggered = bg is not None and bg_status == "triggered"`
  (CGM L500). If triggered and `held == 0`: `_finalize_gtt_exit(r, reason="GTT_EXIT")` (CGM L504-506; section 5); if
  triggered and `held != 0` (including a negative `held`): `_reprotect(r, held, why="F6: GTT triggered but holding
  still > 0")` (CGM L507; section 6). The code does not read which leg fired or the result of the leg's order in the
  payload (CGM L498-507).
  Check (P5 CHECK A): CONFIRMED — CGM L500, L504-507; the payload's leg or order result is not read (CGM L498-507).
- P5-S054 FACT (rung 2, healthy): if the broker reports "active" (CGM L501) and `held == row_qty`:
  `self._store.touch_gtt_state_verified(r["gtt_id"], self._now())` (`UPDATE gtt_state SET last_verified_at = ?,
  updated_at = ? WHERE gtt_id = ?`, core/state_store.py L2414-2421) and `return f"healthy:{symbol}"` (CGM L510-512).
  Check (P5 CHECK A): CONFIRMED — CGM L501, L510-512; SS L2414-2421.
- P5-S055 FACT (rung 3, quantity mismatch): if `held > 0 and held != row_qty` (whatever the broker status, except
  "triggered", which rung 1 took): `_qty_mismatch(r, held, gtt_present=present_active)` (CGM L515-516; section 6).
  Check (P5 CHECK A): CONFIRMED — CGM L515-516 (reached only when not triggered, rung 1 having returned).
- P5-S056 FACT (rung 4, nothing held): if `held == 0`: when the GTT is active, a forensic log
  "orphan_active_gtt_flat" (CGM L523-524), `_safe_delete_gtt(r["gtt_id"])` (CGM L525) and `_finalize_gtt_exit(r,
  reason="GTT_EXIT")` (CGM L526); otherwise (GTT absent or in any status other than active or triggered)
  `_finalize_gtt_exit(r, reason="GTT_EXIT")` (CGM L527-528). The finalization runs whether or not the delete succeeded
  (`_safe_delete_gtt` swallows its errors, CGM L714-718).
  Check (P5 CHECK A): CONFIRMED — CGM L519-528, L523-525; `_safe_delete_gtt` swallows (CGM L714-718); finalization regardless.
- P5-S057 FACT (rung 5, GTT not active or triggered and the holding equals the row): if `held == row_qty`: in hours,
  `_recreate(r, held, old_status="EXPIRED", why="GTT missing; holding intact")` (CGM L531-534); out of hours,
  `_queue_preopen(r, held)`, a WARNING alert "GTT missing pre-open — <symbol>" and `return f"queued_preopen:{symbol}"`
  (CGM L535-539) (section 6).
  Check (P5 CHECK A): CONFIRMED — CGM L531-539.
- P5-S058 FACT (fall-through): any other case returns `f"noop:{symbol}"` (CGM L541) with no action. INTERPRETATION
  (from the five conditions): it is reached only when the GTT is not triggered, `held < 0` and `held != row_qty`
  (a positive `held` is taken by rung 2, 3 or 5, a zero `held` by rung 4); `held` can be negative only through a
  negative holdings row (P5-S049). A row whose stored qty is zero or negative is not prevented by place_for_fill
  (CG L127 applies `int(qty)` only; section 10).
  Check (P5 CHECK A): CONFIRMED — CGM L541; the INTERPRETATION re-derived from rungs 1-5 (a positive `held` is always taken by rung 2, 3 or 5; zero by rung 4; negative reaches `noop` unless it equals `row_qty`); CG L127.
- P5-S059 FACT (the broker statuses the code names, and the others): `_handle_row` names only "triggered" and "active"
  (CGM L500-501); `adopt_orphan_gtts` and the orphan sweep name only "active" (CGM L185, L326). Every other value the
  broker may send (for example "cancelled", "expired", "rejected", "deleted" or "disabled"; A04's paper record lists
  "active|triggered|cancelled|expired|rejected|deleted", broker/zerodha_adapter.py L813), an empty or missing status,
  a non-dict entry and a GTT absent from the list are all treated alike, as "neither active nor triggered": rung 3,
  4 or 5 then decides on `held` alone. Consequences in the code: a broker-cancelled or broker-rejected GTT with the
  holding intact is recreated in hours and its old row marked "EXPIRED" (CGM L531-534, L631); with nothing held the
  trade is finalised as "GTT_EXIT" (CGM L527-528). The gtt_state statuses that A11 code writes are CLEANED (CGM L555, L605),
  EXPIRED and TRIGGERED (CGM L631, with `old_status` "EXPIRED" from CGM L533 and L687, "TRIGGERED" from CGM L621) and
  ACTIVE by insert (CG L210-221; CGM L234-240); `git grep` of
  `set_gtt_state_status` in non-test files finds no production write of CANCELLED or REJECTED (the only CANCELLED write
  is A19's script, scripts/t2_cnc_gtt_realtest.py L345). (L1-016, R-27, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L500-501, L185, L326; ZA L813 (comment in the paper record); CGM L531-534, L527-528, L631; status writes CGM L555, L605, L631 (via L533, L687, L621), inserts CG L210-221, CGM L234-240; `git grep set_gtt_state_status` (non-test): CGM L555, L605, L631 and scripts/t2_cnc_gtt_realtest.py L345 (CANCELLED) only.
- P5-S060 INTERPRETATION (empty answers through the ladder): because an empty `get_gtts`, `get_holdings` or
  `get_positions` answer is used as data (P5-S046), an empty holdings-and-positions answer while the GTTs are listed:
  rows flagged `needs_review` stand down (CGM L495-496) and rows of an M2 trade are skipped (CGM L144-146); of the
  others, a triggered GTT goes to rung 1 and an active, absent or other-status GTT to rung 4, so every such row is
  finalised as "GTT_EXIT", and only the active ones are first deleted at the broker (CGM L504-506, L519-528). An empty
  GTT list with the holdings intact: only rows whose `held` equals the row's qty reach rung 5, and only in hours
  recreate (a second GTT if the first still stands at the broker); out of hours they are queued (CGM L531-539); a row
  whose `held` differs goes to rung 3 with no delete (no GTT present) and is latched (CGM L515-516, L652-666; section
  6). Whether the broker or SDK ever
  answers a successful call with an empty or None body while positions exist is UNKNOWN / NOT ESTABLISHED (A04 RD-05 and
  OA-17 stay with A04).
  (corrected at check: P5 CHECK A, P5-S060)
  Check (P5 CHECK A): CORRECTED — The INTERPRETATION over-generalises. Empty holdings and positions with GTTs listed: rows flagged `needs_review` stand down (CGM L495-496) and rows of an M2 trade are skipped (CGM L144-146); of the others, a triggered GTT goes to rung 1 and an active, absent or other-status GTT to rung 4, so every such row is finalised as "GTT_EXIT", and only the active ones are first deleted at the broker (CGM L504-506, L519-528). Empty GTT list with holdings intact: only rows whose `held` equals the row's qty reach rung 5, and only in hours recreate (a second GTT if the first still stands); out of hours they are queued (CGM L531-539); a row whose `held` differs goes to rung 3 with no delete (no GTT present) and is latched (CGM L515-516, L652-666). INTERPRETATION; the UNKNOWN on the broker's empty answers stands (A04 RD-05, OA-17).
  Draft wording:
  > - P5-S060 INTERPRETATION (empty answers through the ladder): because an empty `get_gtts`, `get_holdings` or
  > `get_positions` answer is used as data (P5-S046), an empty holdings-and-positions answer while the GTTs are listed
  > would send every ACTIVE row to rung 4: an active GTT would be deleted at the broker and the trade finalised as
  > "GTT_EXIT" (CGM L519-526); an empty GTT list with the holdings intact would send every row to rung 5 and place a
  > second GTT while the first may still stand at the broker (CGM L531-534; section 6). Whether the broker or SDK ever
  > answers a successful call with an empty or None body while positions exist is UNKNOWN / NOT ESTABLISHED (A04 RD-05 and
  > OA-17 stay with A04).
- P5-S061 FACT (more than one ACTIVE row for a trade, "M2"): for every trade_id with more than one ACTIVE row the pass
  calls `_soft_kill(">1 ACTIVE GTT for trade <id> (gtt_ids=[...]) — ownership ambiguity")` (CGM L138-142) and skips
  those rows in the ladder (CGM L144-146): no broker comparison, no delete, no status write. The soft kill and its
  CRITICAL alert repeat on every pass while the rows stay ACTIVE (no once-latch for this case, CGM L134-147, L720-728;
  section 6).
  Check (P5 CHECK A): CONFIRMED — CGM L134-147, L138-142, L144-146, L720-728; no latch for this case (`_adopt_warned` and `_paper_carry_warned` are other cases).

## 5. The GTT exit finalization: close, price, financials, capital release, publication, writes

- P5-S062 FACT (callers and reason): `_finalize_gtt_exit(r, *, reason)` (CGM L544-613) is called only from
  `_handle_row`: rung 1 (triggered, nothing held, CGM L506) and rung 4 (nothing held, GTT active, CGM L526; GTT not
  active, CGM L528), each with `reason="GTT_EXIT"` (`git grep _finalize_gtt_exit`, non-test files). INTERPRETATION:
  a position closed outside the system while its GTT still rests (the "external close" of CGM L521-524) is recorded with
  the same exit reason "GTT_EXIT" as a GTT that fired; the docstring calls the GTT exit "SYSTEM-OWNED (not human)"
  (CGM L13-14, L547-548).
  Check (P5 CHECK A): CONFIRMED — `git grep _finalize_gtt_exit` (non-test): definition CGM L544, calls CGM L506, L526, L528, other hits comments/docstrings (CGM L371, L472); CGM L13-14, L521-524, L547-548.
- P5-S063 FACT (the close gate): first `self._store.mark_trade_closed_gtt(trade_id, exit_reason=reason)` (CGM L552):
  `UPDATE trades SET status = 'CLOSED', exit_reason = ?, updated_at = ? WHERE trade_id = ? AND status IN ('OPEN',
  'PARTIAL')` in its own transaction, returning `rowcount > 0` (core/state_store.py L2423-2437). If it returns False
  the method writes `set_gtt_state_status(r["gtt_id"], "CLEANED", now)` and returns `f"gtt_exit_dup:{symbol}"`
  (CGM L552-556): no exit price, no financials, no release, no publication, no `forget`, no alert. Neither call is in a
  try (P5-S045). INTERPRETATION: a trade in any status other than OPEN or PARTIAL (for example EXITING, written by
  P2's `_mark_trade_exiting`, or already CLOSED or CLOSED_MANUAL by another path) takes the "dup" branch, and its
  ACTIVE row is retired as CLEANED without any capital step on this path. (R-32, L1-022, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L552-556; SS L2423-2437. EXITING writers exist as stated (OP `_mark_trade_exiting` OP L3817, called OP L3894, L3960, P2's FH-29; also A13's capital/kill_switch.py L1521 and SS L1602, A12/A13's).
- P5-S064 FACT (the inputs read back): `trade = self._store.fetch_one("SELECT * FROM trades WHERE trade_id = ?",
  (trade_id,))` (CGM L558-559); `entry_price = float(trade["entry_actual_price"] or 0.0)` or 0.0 without a row
  (CGM L560); `qty = int(trade["qty_filled"] or 0)`, or `int(r["qty"])` without a row (CGM L561);
  `direction = (trade["direction"] if trade else "LONG") or "LONG"` (CGM L562); `exit_side = r["exit_side"]` (CGM L563).
  INTERPRETATION: the quantity used for P&L and release is the trade's `qty_filled`, not the gtt_state row's qty nor
  the quantity that fired; after a re-protect for a smaller remainder (section 6), the final close releases and books
  the whole `qty_filled` at one exit price, and the earlier partly filled leg has no release of its own on this path.
  (L1-089, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L558-563; the INTERPRETATION follows from CGM L561, L583 and `_reprotect`/`_recreate` writing no trades column (CGM L615-650).
- P5-S065 FACT (the exit price, `_resolve_exit_price`, CGM L692-712): (1) it walks `reversed(self._adapter.get_trades()
  or [])` and returns `float(t["average_price"])` for the first trade with `tradingsymbol == symbol`,
  `transaction_type == exit_side`, `float(quantity) > 0` and `float(average_price) > 0` (CGM L695-701); (2) failing
  that, `get_quote([symbol])`'s `last_price` when truthy and > 0 (CGM L704-709); (3) else `float(entry_price or 0.0)`
  (CGM L712). Each broker step's exceptions are swallowed with `except Exception: pass` (CGM L702-703, L710-711), with
  no log. A04's `get_trades` returns the day's trades from `kite.trades()` translated to dicts (broker/zerodha_adapter.py
  L1828-1862), and `[]` in paper (L1841-1842). No label of the source used is stored or logged (the log at CGM
  L607-609 and the trades row carry only the price). A `grep` of CG and CGM for `history`, `get_order`,
  `get_orders` and `.orders(` finds no order-history read; CGM L696 is the only read of the broker's trades list in
  P5 code (`grep get_trades`, CG and CGM; CGM L372 is a docstring). (R-37, L1-039, L1-055, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L692-712; ZA L1828-1862 (`kite.trades()` translated; paper `[]` L1841-1842); CGM L607-609 log and SS L2461-2464 carry the price only; grep of CG and CGM for `history`, `get_order`, `get_orders`, `.orders(`: none; `get_trades`: CGM L696 call and L372 docstring only. Added text (end of run) checked: correct.
- P5-S066 INTERPRETATION (what the exit price can be): the trade match ignores the order id, the quantity and the time,
  so the chosen fill is the last same-symbol, same-side fill in the list's order — possibly another order's (for
  example a same-day intraday SELL of the same symbol); "last in the list is the latest" rests on the broker's
  ordering (A04 RD-08: UNKNOWN / NOT ESTABLISHED). A GTT that fired on an earlier day (for example while the process was
  down) is not in the day's trades, so the price falls back to the current LTP, or to the entry price when the quote
  fails or gives 0.0 (A04 RD-12's 0.0 convention), which makes the gross P&L zero.
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION from CGM L696-701 (no order-id, quantity or time match) and CGM L704-712; A04 RD-08, RD-12 pointers right.
- P5-S067 FACT (costs, release and financials): `pnl = 0.0` (CGM L566); only `if entry_price > 0 and qty > 0`
  (CGM L567): `charges = round_trip_costs_or_zero(self._cost_calculator, qty=qty, entry_price=..., exit_price=...,
  product="CNC", logger=self._log, context=f"gtt_exit trade_id={trade_id}")` (CGM L572-580) — the product is the
  literal "CNC" (comment CGM L568-571) — then, inside one try, `rr = self._fm.release_used(symbol=symbol,
  exit_price=float(exit_price), exit_qty=qty, intent=PRODUCT_TO_INTENT.get("CNC", "DELIVERY"),
  entry_price=float(entry_price), direction=direction, costs=charges, trade_id=trade_id)` (CGM L581-587; the map gives
  "DELIVERY", core/constants.py L5-10), `pnl = float(rr.pnl_delta)` (CGM L588) and
  `self._store.record_gtt_close_financials(trade_id=trade_id, exit_price=float(exit_price), net_pnl=pnl,
  gross_pnl=pnl + charges, charges=charges)` (CGM L591-593). Any exception in that try is logged ERROR
  "cnc_gtt_monitor: capital release failed for %s: %s" and dropped (CGM L594-596). With a 0.0 or missing entry price,
  or a zero quantity, no cost, release or financials step runs and `pnl` stays 0.0 (CGM L566-567). A04's wrapper
  returns 0.0 and logs ERROR when the calculator is None or raises (broker/cost_calculator.py L303-353); the committed
  wiring passes the shared calculator (main.py L3120). A09's `release_used` raises ValueError for a direction other
  than LONG or SHORT and CapitalInvariantViolation on its own invariant, and returns a ReleaseResult with `pnl_delta`
  (capital/fund_manager.py L1204-1260; call site only). The return value of `record_gtt_close_financials` is not read.
  (R-33, R-41, L1-052, L1-055, L1-089, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L566-596 (L572-580 product "CNC", L581-593 one try, L594-596); core/constants.py L5-10; broker/cost_calculator.py L331-337, L338-353 (0.0 with ERROR when None or raising); main.py L3120; release_used ValueError raise at capital/fund_manager.py L1257 and its docstring L1252-1254 (CapitalInvariantViolation per docstring; A09's contract, call site only); return of `record_gtt_close_financials` unused.
- P5-S068 FACT (the financials write): `UPDATE trades SET exit_price = ?, exit_time = COALESCE(exit_time, ?),
  gross_pnl = ?, charges = ?, net_pnl = ?, updated_at = ? WHERE trade_id = ? AND status = 'CLOSED' AND exit_reason LIKE
  'GTT%'` in its own transaction, with the time `_now_ist_iso()` when no exit_time is passed (core/state_store.py
  L2439-2468); CGM passes none (CGM L591-593). INTERPRETATION: the exit time recorded is the monitor pass's time, not
  the trigger or fill time.
  Check (P5 CHECK A): CONFIRMED — SS L2439-2468 (`_now_ist_iso()` at L2456 when no exit_time); CGM L591-593 passes none. INTERPRETATION right.
- P5-S069 FACT (publication): inside `try ... except Exception` the method publishes `PositionClosed(source_module=
  "cnc_gtt_monitor", symbol=symbol, trade_id=trade_id, signal_id=(trade["signal_id"] if trade else "") or "",
  exit_price=float(exit_price), realized_pnl=pnl)` (CGM L597-601); an exception is logged ERROR "PositionClosed publish
  failed" (CGM L602-603). It publishes whether or not the release succeeded and with `realized_pnl` 0.0 when the
  release was skipped or failed. EventBus.publish submits async subscribers and runs sync subscribers in the caller's
  thread, collecting their errors into one EventDispatchError (core/events.py L300-345). The non-test subscribers of
  PositionClosed are the ShadowTracker (sync, orders/shadow_tracker.py L194; built at main.py L2946), the
  SlippageRecorder (async, orders/slippage_recorder.py L114; built at main.py L3095) and, in paper only, the adapter
  (broker/zerodha_adapter.py L476-477) (`git grep PositionClosed`, non-test files); what they do is P6's.
  Check (P5 CHECK A): CONFIRMED — CGM L597-603; core/events.py L300-345 (async L317-319, sync L321-337, EventDispatchError L338-345); subscribers (`git grep PositionClosed`, non-test): orders/shadow_tracker.py L194 (sync; built main.py L2946), orders/slippage_recorder.py L114 (async; built main.py L3095 inside a try, L3093-3101), ZA L476-477 (paper only).
- P5-S070 FACT (the closing writes and the alert): after the publication, `self._store.set_gtt_state_status(r["gtt_id"],
  "CLEANED", self._now())` (CGM L605; no try; `UPDATE gtt_state SET status = ?, updated_at = ? WHERE gtt_id = ?`,
  core/state_store.py L2394-2402), `self._placer.forget(trade_id)` (CGM L606), an INFO log "cnc_gtt_monitor.gtt_exit"
  with trade_id, symbol, gtt_id, exit_price, pnl and reason (CGM L607-609), a WARNING alert "GTT exit — <symbol>" whose
  body ends "Capital released." (CGM L610-612) — sent also when the release was skipped or failed — and
  `return f"gtt_exit:{symbol}"` (CGM L613). The finalization does not call OM.close_trade (FH-33), cancel any order
  or unregister any manager (CGM L544-613).
  Check (P5 CHECK A): CONFIRMED — CGM L605-613; SS L2394-2402; no close_trade, cancel or unregister in CGM L544-613.
- P5-S071 FACT and INTERPRETATION (the commit order and what a stop leaves; L1-022): in execution order the path makes
  (1) the trades CLOSED gate (own transaction, CGM L552), (2) A09's release (its own persistence; A09's), (3) the trades
  financials (own transaction, CGM L591-593), (4) the PositionClosed publication and its sync subscribers' writes
  (CGM L598-601), (5) the gtt_state CLEANED write (own transaction, CGM L605), (6) the cache `forget` (CGM L606) and
  (7) the alert (CGM L610-612). INTERPRETATION: once (1) has committed, any later pass takes the "dup" branch
  (P5-S063), which writes only CLEANED; so a process stop or an exception between (1) and (3) leaves a CLOSED trade
  without financials and, if before (2), without capital release, and no A11 path performs them later; a failure of
  (2) or (3) is logged only (CGM L594-596) and the alert still says "Capital released."; an exception at (5) leaves the
  row ACTIVE, and the next pass reaches the "dup" branch and cleans it. Whether A12's or A09's code later repairs such a
  trade is outside P5 (pointer). (L1-022, R-32, R-33, section 12)
  Check (P5 CHECK A): CONFIRMED — Order re-traced (CGM L552, L558-564, L572-580, L581-593, L597-603, L605, L606, L610-612). INTERPRETATION sound; also the unguarded `fetch_one` (CGM L558-559) between (1) and (2) is one source of such an exception, after which the next pass reaches the dup branch (CGM L552-556).

## 6. Recreate, re-protect, pre-open queue, adoption of orphan GTTs, orphan sweep and cap, soft kill and alerts

### 6.1 Re-protect and recreate
- P5-S072 FACT (`_reprotect`, CGM L615-621): sends a CRITICAL alert "GTT partial/no-fill re-protect — <symbol>" with
  the reason, `held`, the row's qty and the trade id (CGM L618-620), then returns `self._recreate(r, held,
  old_status="TRIGGERED", why=why, critical=True)` (CGM L621). It does not close the trade, book a partial P&L or
  release any capital for a part that may have filled (CGM L615-621). `held` here is any non-zero value, negative
  included (P5-S053), and is passed on as the new quantity with no sign check (CGM L621, L634).
  Check (P5 CHECK A): CONFIRMED — CGM L615-621; no close, booking or release; `held` passed unchanged (CGM L621, L634).
- P5-S073 FACT (`_recreate`, CGM L623-650): inside one try it (1) writes the OLD row's status
  `set_gtt_state_status(r["gtt_id"], old_status, now)` (CGM L631; own transaction, no from-state predicate), (2) calls
  `self._placer.forget(trade_id)` (CGM L632), (3) calls `self._placer.place_for_fill(symbol=symbol,
  exit_side=r["exit_side"], qty=held, sl_price=float(r["sl_trigger"]), tgt_price=float(r["tgt_trigger"]),
  trade_id=trade_id, tag="recreate")` (CGM L633-636), (4) logs INFO "cnc_gtt_monitor.recreated" with the new gtt_id
  (CGM L637-639) and (5) unless `critical`, alerts WARNING "GTT recreated — <symbol>" (CGM L640-643), returning
  `f"recreated:{symbol}"` (CGM L644). On any exception (`except Exception`, CGM L645) it writes
  `set_gtt_state_needs_review(r["gtt_id"], 1, now)` on the OLD row's id (CGM L646; not inside a try), alerts CRITICAL
  "GTT re-protect FAILED — <symbol>" ending "Manual intervention required." (CGM L647-649) and returns
  `f"recreate_failed:{symbol}"` (CGM L650). Because `forget` emptied the cache, place_for_fill takes the place_gtt
  branch and, through `_persist_state`, inserts a NEW ACTIVE row under the new gtt_id (CG L131-138, L216-221). The new
  GTT reuses the stored triggers (re-rounded, P5-S018), recomputes both limits with the current offsets and tick,
  fetches a fresh LTP and re-runs the distance validation (CG L114-121). (L1-023, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L623-650 (L631, L632, L633-636, L637-639, L640-643, L644, L645-650; L646 outside any try); CG L131-138, L216-221, L114-121.
- P5-S074 INTERPRETATION (which row the next pass reads; L1-023): (a) success: the old row is TRIGGERED or EXPIRED, the
  new row ACTIVE, and the next pass's `get_active_gtt_states` returns the new row (core/state_store.py L2379-2382);
  (b) place_for_fill raises (for example the stored stop is now above the LTP after a gap, or no LTP, P5-S021,
  P5-S022): the old row has already left ACTIVE (step 1 committed in its own transaction) and receives
  `needs_review = 1`, but the next pass reads ACTIVE rows only, so the latch on a non-ACTIVE row has no effect on the
  ladder: the trade has no ACTIVE row, drops out of the monitor's ladder and out of the reconciler's delivery exclusion
  (ORC L865-870; A12's, pointer), and only the CRITICAL alert remains; (c) the status write itself raises (step 1):
  the except latches `needs_review` on the still-ACTIVE row (if that write succeeds), so later passes stand down on it
  (P5-S052); (d) the broker accepts the new GTT but its row is not persisted (P5-S028, P5-S029): `_recreate` reports
  success, the trade has no ACTIVE row, the orphan sweep logs the new GTT as an unknown GTT and leaves it (P5-S083), and
  the adoption prepass may adopt it (P5-S078).
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION (a)-(d) re-derived from CGM L128, L631-650, CG L222-227, SS L2379-2382, ORC L865-870, CGM L336-346, L159-253.
- P5-S075 INTERPRETATION (the quantity recreated): the new GTT's quantity is `held`, the account's quantity of the
  symbol (P5-S049), passed unchanged (CGM L533, L621, L634, L687), not the trade's `qty_filled`.
  Check (P5 CHECK A): CONFIRMED — CGM L533, L621, L634, L687.

### 6.2 The pre-open queue
- P5-S076 FACT (`_queue_preopen`, CGM L668-673): under `self._lock` it stores `self._preopen_queue[r["trade_id"]] =
  {"gtt_id", "symbol", "exit_side", "sl_trigger", "tgt_trigger", "qty": held}` (a later entry for the same trade
  replaces the earlier); the queue lives in memory only (CGM L94). It is reached from rung 5 when `in_hours` is false
  (CGM L535), together with a WARNING alert "GTT missing pre-open — <symbol>" (CGM L536-538). INTERPRETATION: since the
  poll path calls the monitor only in hours and with `in_hours=True` (ORC L677-687), this branch is reached only from
  the start-up pass when the market-hours predicate is false (P5-S043).
  Check (P5 CHECK A): CONFIRMED — CGM L668-673, L94, L535-538; INTERPRETATION from ORC L677-687 (poll path passes `in_hours=True` only when the predicate is true) and ORC L437.
- P5-S077 FACT (`_drain_preopen`, CGM L675-689): run first in a pass when `in_hours` is true and the queue is not
  empty (CGM L119-120); under the lock it copies and clears the queue (CGM L678-680); for each entry it reads
  `get_active_gtt_for_trade(trade_id)` (CGM L683; `... WHERE trade_id = ? AND status = 'ACTIVE' ORDER BY created_at
  DESC LIMIT 1`, core/state_store.py L2370-2377; not in a try) and, when a row exists, calls `_recreate(r,
  int(spec["qty"]), old_status="EXPIRED", why="Y1 pre-open queue drain")` (CGM L687-688), else records
  `preopen_skip:<symbol>` (CGM L684-686). It does not re-read the broker before recreating: the GTT list and the
  holding are not re-checked (the gather follows the drain, CGM L119-122), and the quantity is the queued one.
  INTERPRETATION: an exception from the row read leaves the pass after the queue was cleared, so the remaining queued
  entries are lost for this process (the next start-up pass re-detects, section 8); if the GTT had in fact reappeared,
  the drain still places a new GTT and the same pass's orphan sweep then finds the old GTT active with a non-ACTIVE
  row and deletes it as a leak (CGM L336-357).
  Check (P5 CHECK A): CONFIRMED — CGM L675-689 (L678-680, L683 unguarded, SS L2370-2377, L684-688); gather follows at CGM L122. INTERPRETATION sound (sweep CGM L336-357 deletes the old still-active GTT whose row is now EXPIRED). Precision: a lost queue entry is re-detected by the next pass that reaches rung 5, which in hours recreates directly (CGM L531-534), not only by a start-up pass.

### 6.3 Adoption of orphan GTTs (FIX-183 prepass)
- P5-S078 FACT (`adopt_orphan_gtts`, CGM L159-253): `gtts = self._adapter.get_gtts() or []` in a try; an exception is
  logged ERROR "cnc_gtt_adoption: get_gtts failed" and the method returns `["adopt_deferred:broker_unavailable"]`
  without an alert (CGM L173-177). For each element it skips non-dicts (CGM L183-184), statuses other than "active"
  (CGM L185-186) and a None id (CGM L187-189), and skips any GTT that has a gtt_state row in any status
  (`get_gtt_state_by_id(gid)`, CGM L190-191; the store converts the id to int when it can, core/state_store.py
  L2384-2392). It then reconstructs the GTT (CGM L193; P5-S079), finds the open delivery trades of its symbol
  (CGM L203-205; P5-S080) and warns once instead of adopting when the GTT is unreadable (CGM L194-200), has no
  candidate trade (CGM L207-213), more than one (CGM L214-220), or a candidate that already has an ACTIVE row
  (`get_active_gtt_for_trade`, CGM L222-231). Otherwise it inserts an ACTIVE row with the reconstructed fields,
  `trade_id` of the one candidate and `created_at=now` (CGM L233-240; core/state_store.py L2314-2343, which sets
  `last_verified_at = created_at`); an insert failure is logged ERROR and labelled `adopt_insert_failed` (CGM
  L241-245); on success it clears the gid's warn latch, logs INFO "cnc_gtt_adoption.adopted" and returns
  `adopted:<symbol>` (CGM L246-252). The row reads at CGM L190 and L224 are not in a try: an exception leaves the method
  and is caught by ORC L706-707 (ERROR log). Adoption never deletes or modifies a broker GTT (CGM L159-253).
  Check (P5 CHECK A): CONFIRMED — CGM L173-177, L183-191 (SS L2384-2392 int conversion), L193-200, L203-205, L207-231, L233-245 (SS L2338-2342 stamps `last_verified_at = created_at`), L246-252; reads at CGM L190, L224 unguarded -> ORC L704-707; no delete or modify in CGM L159-253. One more unguarded route: see P5-S079's correction.
- P5-S079 FACT (`_reconstruct_from_broker_gtt`, CGM L255-282; a staticmethod, decorator L255): it reads
  `g["condition"]["tradingsymbol"]`, `g["condition"]["trigger_values"]` and `g["orders"]` (CGM L261-264) and returns
  None unless there is a symbol, at least two trigger values and at least two orders (CGM L265-266); it pairs triggers
  with orders by position, sorts by trigger value, takes the lowest as the SL leg and the highest as the TGT leg
  (CGM L268-269), reads each leg's `price` as its limit, the quantity from the SL leg or else the TGT leg, and the
  transaction type likewise (CGM L270-273); inside the try (CGM L267-275), TypeError, ValueError or AttributeError
  give None (CGM L274-275), as do an empty side or a quantity <= 0 (CGM L276-277). The reads at CGM L261-266 lie
  outside that try: a truthy `condition` that is not a dict raises AttributeError at `cond.get` (CGM L262), and a
  truthy non-sized `trigger_values` or `orders` raises TypeError at `len()` (CGM L265) (the exception classes are
  INTERPRETATION, Python semantics); these escape `_reconstruct_from_broker_gtt` and `adopt_orphan_gtts` (no try at CGM
  L193) to ORC L706-707 (ERROR log), and the remaining GTTs of that prepass are not examined. The orphan sweep's
  `_forensic_log_gtt` has the same unguarded shape read (CGM L738), reached from CGM L343 and L349 inside `reconcile`
  with no try (P5-M03). It does not check the legs' product, the exchange, the trigger type,
  that both legs share one side and one quantity, or that the SL is below and the TGT above any price (CGM L255-282).
  These are the broker payload fields that A11 parses itself (A04 CS-12). (L1-046, section 12)
  (corrected at check: P5 CHECK A, P5-S079)
  Check (P5 CHECK A): CORRECTED — CGM L255-282 as described for a dict-shaped `condition`, but the try covers only CGM L267-275. The reads at CGM L261-266 are outside it: a truthy `condition` that is not a dict raises AttributeError at `cond.get` (CGM L262), and a truthy non-sized `trigger_values` or `orders` raises TypeError at `len()` (CGM L265). These escape `_reconstruct_from_broker_gtt` and `adopt_orphan_gtts` (no try at CGM L193) to ORC L706-707 (ERROR log), and the remaining GTTs of that prepass are not examined. FACT (the try's extent); INTERPRETATION (the exception classes, Python semantics). The orphan sweep's `_forensic_log_gtt` has the same unguarded shape read (CGM L738, `(bg.get("condition") or {}).get(...)`), reached from CGM L343, L349 inside `reconcile` with no try, so such a payload ends that monitor pass at ORC L438/L688. See P5-M03. The unchecked fields listed (product, exchange, trigger type, side/qty agreement, ordering) are right.
  Resolution (Round 6 record, section 2, S079 and L1-046; MISSED M03): UPHELD; the precision on the order of the per-row
  ladder and the orphan sweep in a monitor pass (what such a payload loses there) is carried at P5-M03.
  Draft wording:
  > - P5-S079 FACT (`_reconstruct_from_broker_gtt`, CGM L255-282; a staticmethod, decorator L255): it reads
  > `g["condition"]["tradingsymbol"]`, `g["condition"]["trigger_values"]` and `g["orders"]` (CGM L261-264) and returns
  > None unless there is a symbol, at least two trigger values and at least two orders (CGM L265-266); it pairs triggers
  > with orders by position, sorts by trigger value, takes the lowest as the SL leg and the highest as the TGT leg
  > (CGM L268-269), reads each leg's `price` as its limit, the quantity from the SL leg or else the TGT leg, and the
  > transaction type likewise (CGM L270-273); TypeError, ValueError or AttributeError give None (CGM L274-275), as do an
  > empty side or a quantity <= 0 (CGM L276-277). It does not check the legs' product, the exchange, the trigger type,
  > that both legs share one side and one quantity, or that the SL is below and the TGT above any price (CGM L255-282).
  > These are the broker payload fields that A11 parses itself (A04 CS-12). (L1-046, section 12)
- P5-S080 FACT (`_delivery_open_trades_by_symbol`, CGM L284-302): `self._store.get_all_open_trades() or []` in a try;
  an exception is logged ERROR and an empty index returned (CGM L289-293), so every orphan GTT then reads as "no
  trade". The store returns OPEN and PARTIAL trades with the ENTRY orders row's `product` through a LEFT JOIN
  (core/state_store.py L1432-1466). A row is kept when `PRODUCT_TO_INTENT.get(str(t["product"] or "").upper(), "")` is
  "DELIVERY" (CGM L295-300), that is product "CNC" or "NRML" (core/constants.py L5-10); a trade with no ENTRY row
  (product None) is dropped. Trades are indexed by the exact symbol string (CGM L301). The docstring's "DUPLICATE_SYMBOL
  guarantees ≤1 open trade per symbol" (CGM L286-287) is intent text (A06/A09's gate; not verified here).
  (L1-051, L1-052, section 12)
  Check (P5 CHECK A): CONFIRMED — CGM L284-302; SS L1432-1466 (LEFT JOIN on `o.leg = 'ENTRY'`); core/constants.py L5-10; docstring CGM L286-287 intent text. INTERPRETATION to add (SQL join semantics): a trade with more than one ENTRY orders row is returned once per row and would count as several candidates (CGM L214-220, "ambiguous", no adoption); whether that occurs is A10's/A03's.
- P5-S081 INTERPRETATION (what adoption can bind): the match is by symbol only; the GTT's quantity, side and trigger
  levels are not compared with the trade's `qty_filled`, direction, stop or target (CGM L201-240). A GTT placed outside
  the system for a symbol in which the system has exactly one open delivery trade without an ACTIVE row is adopted
  as that trade's protection and from then on managed by the ladder (deleted on a flat holding, recreated, finalised).
  The insert stamps `last_verified_at` although no holding was compared (core/state_store.py L2329-2330).
  FACT: adoption writes no entry in the placer's hot cache (CGM uses the placer only at L606 and L632-633;
  `grep _placer`, CGM). INTERPRETATION: until a restart's hydration (P5-S097), a later place_for_fill for the adopted
  trade (from the fill path or the exit retry) finds no cache entry, places a new GTT and inserts a second ACTIVE row
  (CG L123-138, L216-221), which the next pass reports through the M2 soft kill (P5-S061). (L1-016, section 12)
  Check (P5 CHECK A): CONFIRMED — Open point 5 (section D). Extended text checked: CGM uses the placer only at CGM L75 (assignment), L606, L632-633 (`grep _placer`); adoption writes no cache entry. INTERPRETATION holds for any later place_for_fill call for the adopted trade (CG L123-138, L216-221; M2 at CGM L134-142). Citation detail: the `last_verified_at` stamp is the INSERT's values at SS L2338-2342; SS L2329-2330 is its docstring.
- P5-S082 FACT (`_warn_adopt_once`, CGM L304-311): the WARNING alert (source "cnc_gtt_adoption") is sent once per gtt
  id per process (in-memory set `_adopt_warned`, CGM L100, L308-310); the label is returned every time (CGM L311). The
  checks themselves rerun on every prepass; only the alert is latched. The set is emptied for a gid only on adoption
  (CGM L246) and is lost on restart.
  Check (P5 CHECK A): CONFIRMED — CGM L304-311, L100, L308-310, L246; no persistence.
- P5-M03 (unguarded payload-shape reads in the monitor; affects P5-S079, P5-S108 to P5-S110, L1-046, AP-28). FACT: in
  `_reconstruct_from_broker_gtt` the reads at CGM L261-266 lie outside the try (CGM L267-275), and `adopt_orphan_gtts`
  has no try around the call at CGM L193. The orphan sweep's `_forensic_log_gtt` (CGM L738, `(bg.get("condition") or
  {}).get(...)`) is reached from CGM L343 and L349 inside `reconcile`, again with no try. INTERPRETATION (Python
  semantics): a truthy non-dict `condition` raises AttributeError (CGM L262/L738), and a truthy unsized
  `trigger_values` or `orders` raises TypeError at `len()` (CGM L265). The adoption prepass then ends at ORC L706-707
  (ERROR log) and its remaining GTTs are not examined. The same shape read at CGM L738 (`_forensic_log_gtt`, reached
  from CGM L343, L349) is inside the orphan sweep, which `reconcile` calls at CGM L153 after the per-row ladder (CGM
  L147-150): in a monitor pass the rows have already been handled, and what is lost is the rest of the sweep (later
  leaked GTTs are not deleted, later unknown GTTs not logged) and the telemetry count (CGM L155-156); the cap warning
  (CGM L330-335) has already run. The pass ends at ORC L438 or L688 with an ERROR log.
  (added at check: P5 CHECK section B)
  (corrected at E4: Round 6 record, section 2, MISSED M03, precision by Claude)
  Resolution (Round 6 record, section 2, MISSED M03): ADOPTED with one precision by Claude: in a monitor pass the sweep
  runs after the per-row ladder, so the rows have already been handled; what is lost is the rest of the sweep and the
  telemetry count; the cap warning has already run.
  Check wording (last sentence):
  > The adoption prepass then ends at ORC L706-707 and the monitor pass at ORC L438 or L688 (ERROR log only), and the
  > remaining GTTs and rows of that pass are not handled.

### 6.4 The orphan sweep and the 50-GTT cap
- P5-S083 FACT (`_orphan_sweep_and_cap`, CGM L314-358): `active_ids = {str(r["gtt_id"]) for r in active_rows}`, the
  ACTIVE rows read at the start of the same pass (CGM L128, L150, L323); `active_broker` = broker entries whose status is
  "active" (CGM L324-327). If their number `n >= _GTT_CAP_WARN` (45) it alerts WARNING, or CRITICAL when
  `n >= _GTT_CAP_MAX` (50), "GTT count approaching broker cap" on every such pass, with no once-latch (CGM L49-51,
  L329-334); both limits are module literals. For each active broker GTT whose id is not in `active_ids` it reads
  `get_gtt_state_by_id(gid)` (CGM L339; not in a try): with no row it logs forensic "unknown_gtt_left_alone" and
  records `unknown_gtt:<gid>`, with no alert and no delete (CGM L340-346); with a row in any non-ACTIVE status it logs
  forensic "orphan_gtt_leak", alerts WARNING "Orphan GTT cleaned — <symbol>" stating "-> deleted", calls
  `_safe_delete_gtt(gid)` and records `orphan_deleted:<gid>` (CGM L347-357); the alert precedes the delete and does not
  depend on its outcome.
  Check (P5 CHECK A): CONFIRMED — CGM L314-358 (L323, L324-327, L329-334 with L49-51, L336-346, L347-357; L339 unguarded); alert L353-355 precedes the delete L356.
- P5-S084 INTERPRETATION (the sweep's snapshot): because `active_ids` comes from the rows read before the ladder ran,
  a row that the ladder moved out of ACTIVE in the same pass still protects its old GTT from the sweep in that pass;
  the next pass sweeps it if it is still active at the broker. GTTs placed during the pass are not in `broker_gtts`
  (gathered earlier) and are not examined until the next pass.
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION from CGM L128, L150, L323, L438-451 (gather before the ladder).

### 6.5 Deletion, quantity mismatch, soft kill, alerts and forensic logs
- P5-S085 FACT (`_safe_delete_gtt`, CGM L714-718): `self._adapter.delete_gtt(gtt_id)` in a try; any exception is logged
  ERROR "delete_gtt(%s) failed" and dropped. Callers: rung 4 (CGM L525), the sweep (CGM L356) and the quantity mismatch
  (CGM L660); none checks the outcome. A04's Live contract: the rate limiter outside its try, then
  `kite.delete_gtt(trigger_id=int(gtt_id))`, errors translated (broker/zerodha_adapter.py L957-965).
  Check (P5 CHECK A): CONFIRMED — CGM L714-718; callers CGM L356, L525, L660 only (grep); ZA L957-965 (limiter L957 outside try, `int(gtt_id)` L959 inside).
- P5-S086 FACT (`_qty_mismatch`, CGM L652-666): a forensic log "qty_mismatch" (CGM L657-658); if the GTT is active at
  the broker, `_safe_delete_gtt(r["gtt_id"])` (CGM L659-660); `set_gtt_state_needs_review(r["gtt_id"], 1, now)`
  (CGM L661; not in a try); a CRITICAL alert "GTT qty mismatch — <symbol>" whose body says "Wrong-qty GTT cancelled;
  flagged for manual review. NO auto-recreate, intraday unaffected." (CGM L662-665), sent also when no GTT was present
  or the delete failed; it returns `qty_mismatch:<symbol>`. The row stays ACTIVE with the latch set. INTERPRETATION:
  after a mismatch the position has no broker GTT (deleted when present) and the row is skipped by every later pass
  (P5-S052); because the row stays ACTIVE the reconciler keeps excluding the trade from its own SL checks (ORC
  L865-883, L975-981; A12's); any extra holding of the same symbol (P5-S049) is enough to trigger this branch.
  Check (P5 CHECK A): CONFIRMED — CGM L652-666; INTERPRETATION with ORC L865-883, L975-981 sound.
- P5-S087 FACT (`_soft_kill`, CGM L720-728): logs CRITICAL "cnc_gtt_monitor SOFT_KILL: %s" (CGM L721), calls
  `self._ks.soft_kill(reason=f"cnc_gtt_monitor: {reason}", triggered_by="cnc_gtt_monitor")` in a try whose exception is
  logged ERROR (CGM L722-726), alerts CRITICAL "GTT ownership ambiguity — SOFT_KILL" (CGM L727; sent even if the call
  raised) and returns `f"soft_kill:{reason[:40]}"` (CGM L728). A13's contract at the call: SOFT_KILL blocks new entry
  orders and allows exits and monitoring; it is a no-op when already SOFT_KILL and is ignored under HARD_KILL
  (capital/kill_switch.py L563-584). Consequence for the position (INTERPRETATION): the trade's rows and broker GTTs are
  left as they are (P5-S061); the monitor never clears the soft kill. Its only caller is the M2 check (CGM L140).
  Check (P5 CHECK A): CONFIRMED — CGM L720-728; capital/kill_switch.py L563-584 (docstring L565-570; no-op L573-577; HARD_KILL ignored L578-584); only caller CGM L140.
- P5-S088 FACT (`_alert`, CGM L742-750): with no notifier it returns silently (CGM L744-745); otherwise it calls
  `self._notifier.send(severity=..., title=f"[{self._mode}] {title}", body=..., source_module=source)` in a try whose
  exception is logged ERROR (CGM L746-750) (A14's notifier: the call only). The monitor's alerts: WARNING "GTT reconcile
  deferred" (CGM L443), "GTT missing pre-open" (L536), "GTT recreated" (L641), "GTT exit" (L610), "Orphan GTT cleaned"
  (L353), the cap at 45 (L331-333) and the adoption warnings (L310); CRITICAL "GTT partial/no-fill re-protect" (L618),
  "GTT re-protect FAILED" (L647), "GTT qty mismatch" (L662), "GTT ownership ambiguity — SOFT_KILL" (L727) and the cap at
  50 (L331-333); the paper-only CRITICAL (L428) is out of scope (rule 9). The placer sends no alert (CG L1-262).
  Check (P5 CHECK A): CONFIRMED — CGM L742-750; every `_alert(` call in CGM (L310, L332, L353, L428, L443, L536, L610, L618, L641, L647, L662, L727) is listed with the right severity; CG sends none.
- P5-S089 FACT (forensic logs and time): `_forensic_log` and `_forensic_log_gtt` write WARNING log records
  "cnc_gtt_monitor.forensic" with the event, ids, symbol and detail, and nothing else (CGM L730-740); no forensic
  record is written to the database. `_now()` returns `now_ist().isoformat()` (CGM L752-753), the timestamp of every
  monitor store write.
  Check (P5 CHECK A): CONFIRMED — CGM L730-740, L752-753; no DB write in those methods.

## 7. Guards and status writes in this code (from-state predicates; A4 input)

- P5-S090 FACT (every gtt_state write made by A11 code, with its predicate; exclusive claim): a `git grep -i` for
  `INSERT INTO gtt_state`, `UPDATE gtt_state` and `DELETE FROM gtt_state` over all non-test files (D-07 exclusions;
  scripts/, ops_dashboard/ and reports/ included) finds only the five store methods at core/state_store.py L2334,
  L2361, L2399, L2409 and L2418 (no DELETE anywhere); their non-test callers are CG and CGM only (plus A19's script,
  section 11). In execution terms:

  | Write (A03's method) | SQL predicate | A11 call sites | Value written |
  |---|---|---|---|
  | insert_gtt_state (SS L2314-2343) | none (INSERT; PRIMARY KEY on gtt_id) | CG L210-215, L217-221; CGM L234-240 | status 'ACTIVE', needs_review 0 |
  | update_gtt_state_legs (SS L2345-2368) | `WHERE gtt_id = ?` | CG L203-206 | qty, four prices, updated_at |
  | set_gtt_state_status (SS L2394-2402) | `WHERE gtt_id = ?` | CGM L555, L605 ('CLEANED'); CGM L631 (old_status 'EXPIRED' or 'TRIGGERED') | status |
  | set_gtt_state_needs_review (SS L2404-2412) | `WHERE gtt_id = ?` | CGM L646, L661 | 1 |
  | touch_gtt_state_verified (SS L2414-2421) | `WHERE gtt_id = ?` | CGM L511 | last_verified_at, updated_at |

  None of the four UPDATEs has a from-state (status) predicate or a check of the row's current values; each runs in
  its own transaction. The gtt_state CHECK constraint admits ACTIVE, TRIGGERED, CANCELLED, EXPIRED, REJECTED and
  CLEANED (core/schema.sql L1229-1231; A03's DDL). (L1-025, R-27, R-31, section 12)
  Check (P5 CHECK A): CONFIRMED — `git grep -i` for INSERT/UPDATE/DELETE on gtt_state (non-test): SS L2334, L2361, L2399, L2409, L2418 only (plus a document quoting the INSERT, docs/audit/check1_product_skip_step1_05aug2026.md L197, not a writer); callers CG L203, L210, L217, CGM L234, L511, L555, L605, L631, L646, L661 and scripts/t2_cnc_gtt_realtest.py L345; table rows and core/schema.sql L1229-1231 right.
- P5-S091 FACT (trades writes made on the GTT route, with predicates): OP's `_finalize_cnc_gtt` through
  `record_exits_verification` (`WHERE trade_id = ?`, no status predicate; OM L282-287); the monitor's close gate
  `mark_trade_closed_gtt` (`WHERE trade_id = ? AND status IN ('OPEN', 'PARTIAL')`, core/state_store.py L2429-2437) and
  the financials `record_gtt_close_financials` (`WHERE trade_id = ? AND status = 'CLOSED' AND exit_reason LIKE 'GTT%'`,
  core/state_store.py L2458-2467). The close gate is the only from-state predicate on the GTT route (CGM L544-613;
  CG L98-227; OP L2530-2552). Neither closure axis is written on this route: `grep -i closure` over CG, CGM and FEE
  and over OP L2525-2556 finds nothing, the two trades UPDATEs of the monitor set only the columns quoted above
  (core/state_store.py L2432-2433, L2461-2464), and `git grep set_trade_closure_axes` in non-test Python files finds
  only the reconciler's CHECK1 call (ORC L1340; A12's) and A12's scripts/backfill_closure_source_w8.py L246.
  (R-32, R-33, L1-022, section 12)
  (corrected at E4: Round 6 record, section 4, H5-4)
  Check (P5 CHECK A): CONFIRMED — OM L282-287; SS L2429-2437, L2458-2467. Extended text checked: `grep -i closure` over CG, CGM, FEE and OP L2525-2556 returns nothing; SS L2432-2433, L2461-2464 set only the quoted columns; `git grep set_trade_closure_axes` (non-test .py): definition SS L1772, ORC L1340, scripts/backfill_closure_source_w8.py L246. (The other closure_source writer, OM L657 inside close_trade, is not on this route.)
  Resolution (Round 6 record, section 4, H5-4): added correction by Claude (the check confirmed the statement): the
  draft calls scripts/backfill_closure_source_w8.py "A19's"; the Master System Investigation Index gives it to A12
  (Appendix A, L309). Assembly writes "A12's".
  Draft wording:
  > - P5-S091 FACT (trades writes made on the GTT route, with predicates): OP's `_finalize_cnc_gtt` through
  > `record_exits_verification` (`WHERE trade_id = ?`, no status predicate; OM L282-287); the monitor's close gate
  > `mark_trade_closed_gtt` (`WHERE trade_id = ? AND status IN ('OPEN', 'PARTIAL')`, core/state_store.py L2429-2437) and
  > the financials `record_gtt_close_financials` (`WHERE trade_id = ? AND status = 'CLOSED' AND exit_reason LIKE 'GTT%'`,
  > core/state_store.py L2458-2467). The close gate is the only from-state predicate on the GTT route (CGM L544-613;
  > CG L98-227; OP L2530-2552). Neither closure axis is written on this route: `grep -i closure` over CG, CGM and FEE
  > and over OP L2525-2556 finds nothing, the two trades UPDATEs of the monitor set only the columns quoted above
  > (core/state_store.py L2432-2433, L2461-2464), and `git grep set_trade_closure_axes` in non-test Python files finds
  > only the reconciler's CHECK1 call (ORC L1340; A12's) and A19's scripts/backfill_closure_source_w8.py L246.
  > (R-32, R-33, L1-022, section 12)
- P5-S092 INTERPRETATION (what a late or repeated call can overwrite; L1-025): because the gtt_state UPDATEs match on
  the id alone (P5-S090), (a) the finalization's CLEANED write (CGM L555, L605) overwrites whatever status the row has,
  including a TRIGGERED or EXPIRED set by a concurrent recreate; (b) `_recreate`'s old-status write (CGM L631)
  overwrites a CLEANED row back to EXPIRED or TRIGGERED if it runs late on a row read earlier; (c) `touch` (CGM L511)
  stamps `last_verified_at` on a row whatever its status; (d) the placer's leg update (CG L203-206) rewrites the qty and
  prices of a row whatever its status when the hot cache still names that gtt_id (for example after the monitor marked
  it EXPIRED or TRIGGERED in another thread but before its `forget` ran) and then does not insert, because a row was
  affected (CG L207). Each case needs two paths to act on the same row in an interleaving; which interleavings the
  threads of section 10 allow is P7's consolidation. The close gate (P5-S091) is the one guard against a double
  capital release by this path: a second finalization reaches the "dup" branch (P5-S063).
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION (a)-(d) re-derived from SS L2394-2421, L2345-2368, CG L202-207, CGM L555, L605, L631, L511.
- P5-S093 FACT (the needs_review latch; L1-024): the latch is set to 1 only at CGM L646 (failed recreate) and CGM L661
  (quantity mismatch), and set to 0 only by the INSERT (core/state_store.py L2338); `git grep` of
  `set_gtt_state_needs_review` and of `needs_review` over all non-test files finds no call with 0 and no other UPDATE
  of the column; its readers are CGM L495 (the stand-down rung) and the dashboard's read-only query
  (ops_dashboard/backend/readers/db_reader.py L972; A15's, pointer). No A11 path clears it; the store's docstring
  "latch (1) / clear (0)" (core/state_store.py L2405) and CGM's comment "until the operator clears it" (CGM L493-494)
  are intent text. (L1-024, section 12)
  Check (P5 CHECK A): CONFIRMED — Writers CGM L646, L661 (value 1); INSERT literal 0 SS L2338; `git grep needs_review` (non-test, docs excluded): no other UPDATE, no call with 0; readers CGM L495 and ops_dashboard/backend/readers/db_reader.py L971-972 (A15's: master index A15 covers `ops_dashboard/`); texts SS L2405, CGM L493-494 quoted correctly.
- P5-S094 FACT (the code-defined states on this route, for P7's A4; no model invented): gtt_state.status values written
  by A11: ACTIVE (insert), TRIGGERED (re-protect's old row), EXPIRED (recreate's old row), CLEANED (finalization,
  either branch) (P5-S090); CANCELLED and REJECTED are admitted by the DDL and written by no A11 code (P5-S059).
  gtt_state.needs_review: 0 at insert, 1 on a failed recreate or a mismatch, never back to 0 (P5-S093). trades on this
  route: OPEN or PARTIAL (left by the fill path) with `exits_verified = 1` (P5-S040), then CLOSED with exit_reason
  "GTT_EXIT" and financials (P5-S063, P5-S068). In memory: the placer's trade-to-gtt map (P5-S030), the pre-open queue
  (P5-S076) and the monitor's two warn-once sets (P5-S006, P5-S082).
  Check (P5 CHECK A): CONFIRMED — Summary consistent with P5-S030, S040, S059, S063, S068, S076, S082, S090, S093.
- P5-S095 FACT and INTERPRETATION (guards between paths acting on one trade's GTT; F24, H30): FACT: the placer's lock
  covers the cache read and write only (P5-S031); the monitor's lock covers the pre-open queue only (CGM L669-673,
  L678-680); the reconciler's non-blocking lock wraps `reconcile_once` (ORC L640-656), so it covers the adoption
  prepass (ORC L833) but not the monitor's own pass, which the poll loop calls after `reconcile_once` returns
  (ORC L666-667) and start-up calls after the first `reconcile_once()`, which is main.py L3880 on the main thread, and
  before the second (ORC L435-442; P5-S007, P5-M04); no lock is shared by the fill
  path, the exit retry and the monitor (CG L85; CGM L105; ORC L640). The status predicates are those of P5-S090 and
  P5-S091. Adoption's "trade already holds an ACTIVE row" test (CGM L224) and its insert (CGM L234) are two separate
  store calls under no lock that the placer also takes, so a placement for the same trade between them is not
  excluded by any A11 guard. INTERPRETATION: the only cross-path guards are the trades close gate and, after the fact, the M2 detector
  of two ACTIVE rows (P5-S061), which stops nothing but raises the soft kill. P7 consolidates the races (D16, E20).
  (corrected at check: P5 CHECK A, P5-S095)
  Check (P5 CHECK A): CORRECTED — CG L85, L123-124, L140-141; CGM L105, L669-673, L678-680; ORC L640-656 (non-blocking lock around `_reconcile`), L666-667, L435-442, L833 as stated; extended text checked: CGM L224 and L234 are separate store calls with nothing held between them; INTERPRETATION labelled and unaffected. Correct fact (FACT): start-up calls the monitor's pass after the first `reconcile_once()`, which is main.py L3880 on the main thread, and before the second (ORC L442); 'before the first reconcile_once (ORC L435-442)' is wrong (P5-S007 correction, P5-M04).
  Draft wording:
  > - P5-S095 FACT and INTERPRETATION (guards between paths acting on one trade's GTT; F24, H30): FACT: the placer's lock
  > covers the cache read and write only (P5-S031); the monitor's lock covers the pre-open queue only (CGM L669-673,
  > L678-680); the reconciler's non-blocking lock wraps `reconcile_once` (ORC L640-656), so it covers the adoption
  > prepass (ORC L833) but not the monitor's own pass, which the poll loop calls after `reconcile_once` returns
  > (ORC L666-667) and start-up calls before the first `reconcile_once` (ORC L435-442); no lock is shared by the fill
  > path, the exit retry and the monitor (CG L85; CGM L105; ORC L640). The status predicates are those of P5-S090 and
  > P5-S091. Adoption's "trade already holds an ACTIVE row" test (CGM L224) and its insert (CGM L234) are two separate
  > store calls under no lock that the placer also takes, so a placement for the same trade between them is not
  > excluded by any A11 guard. INTERPRETATION: the only cross-path guards are the trades close gate and, after the fact, the M2 detector
  > of two ACTIVE rows (P5-S061), which stops nothing but raises the soft kill. P7 consolidates the races (D16, E20).

## 8. Tracking and restart (A3, H31, P5 side)

- P5-S096 FACT (A3: what associates a trade with its GTT): (1) the placer's in-memory map trade_id -> gtt_id string
  (CG L84; P5-S030); (2) the durable gtt_state rows, one per broker GTT id, carrying trade_id, symbol, exit side, qty,
  the four prices, status, needs_review and timestamps (core/schema.sql L1219-1238; P5-S090); (3) the monitor's
  in-memory pre-open queue keyed by trade_id (CGM L94; P5-S076). The trades row carries the id only as free text in
  `exits_verify_detail` ("GTT placed (CNC overnight protection); gtt_id=<id>", OP L2549), which no A11 code reads back
  (`git grep exits_verify_detail`, non-test files: the column's DDL at core/schema.sql L239, the write at OM L284, a
  docstring at OP L4228, the migration notes core/migrations.py L72, L129 and one reader outside A11,
  reports/daily_trade_review.py L490, A15's; document matches in docs/*.md; P1-S102). No orders row, fill-map entry or order-monitor
  registration exists for a GTT (P5-S041). The broker's own GTT list is read fresh on every monitor pass and adoption
  prepass and is not stored (CGM L437-451, L174).
  (corrected at check: P5 CHECK A, P5-S096)
  Check (P5 CHECK A): CORRECTED — (1)-(3) and the no-orders-row fact are right (CG L84; core/schema.sql L1219-1238; CGM L94; OP L2549). The stated `git grep exits_verify_detail` result omits core/schema.sql L239 (the column's DDL) and document matches (docs/*.md); with those added the conclusion (no A11 code reads the detail back) stands: the other code hits are OM L284 (write), OP L4228 (docstring), core/migrations.py L72, L129 and reports/daily_trade_review.py L490 (A15's reader). CGM L437-451, L174 right.
  Draft wording:
  > - P5-S096 FACT (A3: what associates a trade with its GTT): (1) the placer's in-memory map trade_id -> gtt_id string
  > (CG L84; P5-S030); (2) the durable gtt_state rows, one per broker GTT id, carrying trade_id, symbol, exit side, qty,
  > the four prices, status, needs_review and timestamps (core/schema.sql L1219-1238; P5-S090); (3) the monitor's
  > in-memory pre-open queue keyed by trade_id (CGM L94; P5-S076). The trades row carries the id only as free text in
  > `exits_verify_detail` ("GTT placed (CNC overnight protection); gtt_id=<id>", OP L2549), which no A11 code reads back
  > (`git grep exits_verify_detail`, non-test files: the write at OM L284, a docstring at OP L4228, the migration notes
  > core/migrations.py L72, L129 and one reader outside A11, reports/daily_trade_review.py L490; P1-S102). No orders row, fill-map entry or order-monitor
  > registration exists for a GTT (P5-S041). The broker's own GTT list is read fresh on every monitor pass and adoption
  > prepass and is not stored (CGM L437-451, L174).
- P5-S097 FACT (boot hydration, `hydrate_from_store`, CG L166-187): with a store it reads `get_active_gtt_states()` in a
  try (an exception is logged ERROR "cnc_gtt: hydrate_from_store failed" and 0 returned, CG L173-177) and, under the
  lock, sets `self._trade_gtts[str(tid)] = str(gid)` for every row whose trade_id is truthy and gtt_id is not None
  (CG L178-185), logs INFO "cnc_gtt.hydrated" with the count and returns it (CG L186-187). It hydrates rows flagged
  `needs_review` like any other ACTIVE row, consults no broker and does not compare rows with each other.
  INTERPRETATION: the SELECT has no ORDER BY (core/state_store.py L2382), so with two ACTIVE rows for one trade the
  row SQLite returns last wins the cache entry, an order SQLite does not define.
  Check (P5 CHECK A): CONFIRMED — CG L166-187 (L171-177, L178-185 under the lock, L186-187); no needs_review filter; INTERPRETATION: SS L2382 has no ORDER BY, so row order is unspecified (SQLite).
- P5-S098 FACT (start-up order on the main thread): main.py hydrates the cache (main.py L3039) before it constructs the
  OrderPlacer (main.py L3061-3087), so no fill path of this process can call place_for_fill before hydration. Before
  `order_reconciler.start()`, main.py runs a synchronous `order_reconciler.reconcile_once()` on the main thread
  (main.py L3880; the monitor is wired into the reconciler at main.py L3109-3121, L3136), so the FIRST adoption prepass
  runs there (ORC L646 -> L833); main.py L3894-3899 then aborts start-up (return 1) if a kill switch is active. It then
  starts the reconciler at main.py L3961, whose `start()` runs `_check_cnc_overnight_positions()` (ORC L428, L743-;
  A12's advisory check), the monitor's start-up pass (ORC L435-439), the second `reconcile_once()` with the adoption
  prepass at its top (ORC L442, L833) and then the poll thread (ORC L446-451). INTERPRETATION: a GTT adopted by the
  main.py L3880 prepass IS checked by the ladder at the start-up monitor pass (ORC L437); only a GTT first adopted by
  the ORC L442 prepass (or a later one) waits for the next monitor pass (the first in-hours poll, P5-S007). main.py
  L3960 starts the order monitor (the fill path's thread) and main.py L3947 connects the live feed before
  `order_reconciler.start()` (main.py L3961), so the start-up monitor pass on the main thread can overlap a fill-path
  placement or an exit retry (P5-M04).
  (corrected at check: P5 CHECK A, P5-S098)
  Check (P5 CHECK A): CORRECTED — main.py L3039 < L3061-3087 < L3961 and ORC L428, L743-, L435-439, L442, L833, L446-451 as stated. Correct fact (FACT): before `order_reconciler.start()` main.py runs a synchronous `order_reconciler.reconcile_once()` on the main thread (main.py L3880; the monitor is wired into the reconciler at main.py L3109-3121, L3136), so the FIRST adoption prepass runs there (ORC L646 -> L833), before the monitor's start-up pass (ORC L437); ORC L442 is the second. main.py L3894-3899 then aborts start-up (return 1) if a kill switch is active. Correct INTERPRETATION: a GTT adopted by the main.py L3880 prepass IS checked by the ladder at the start-up monitor pass (ORC L437); only a GTT first adopted by the ORC L442 prepass (or a later one) waits for the next monitor pass (first in-hours poll). Precision: main.py L3960 starts the order monitor (the fill path's thread) and main.py L3947 connects the live feed before `order_reconciler.start()` (main.py L3961), so the start-up monitor pass on the main thread can overlap a fill-path placement or an exit retry. See P5-M04.
  Draft wording:
  > - P5-S098 FACT (start-up order on the main thread): main.py hydrates the cache (main.py L3039) before it constructs the
  > OrderPlacer (main.py L3061-3087), so no fill path of this process can call place_for_fill before hydration; it then
  > starts the reconciler at main.py L3961, whose `start()` runs `_check_cnc_overnight_positions()` (ORC L428, L743-;
  > A12's advisory check), the monitor's start-up pass (ORC L435-439), the first `reconcile_once()` with the adoption
  > prepass at its top (ORC L442, L833) and then the poll thread (ORC L446-451). INTERPRETATION: at start-up the monitor's
  > ladder runs before the adoption prepass, so a GTT adopted by that first prepass is first checked by the ladder at
  > the next monitor pass (the first in-hours poll, P5-S007).
- P5-S099 FACT (what a restart loses): the pre-open queue (CGM L94), the warn-once sets (CGM L100, L104) and the hot
  cache (CG L84) are memory only; the cache is rebuilt from ACTIVE rows (P5-S097), the queue is not rebuilt as such but
  re-derived by the next pass's rung 5 (CGM L531-539), and the warn-once alerts fire once again. A trade whose GTT
  exists at the broker without an ACTIVE row (persist failure, P5-S029) has no cache entry after a restart, so a later
  place_for_fill for it would place a second GTT rather than modify (CG L123-138), and only the adoption prepass can
  bind the existing GTT to it (P5-S078).
  Check (P5 CHECK A): CONFIRMED — CGM L94, L100, L104; CG L84; re-derivation by rung 5 CGM L531-539; CG L123-138; adoption P5-S078.
- P5-S100 INTERPRETATION (H31, restart cases on the P5 side; P7 consolidates): (a) GTT active, row ACTIVE: hydrated;
  the start-up pass finds it healthy, or, if the GTT fired while the process was down and nothing is held, finalises it
  with the exit price from the day's trades, normally absent for an earlier trigger, so the LTP or the entry price
  (P5-S066); (b) GTT placed, row missing (stop between the broker call and the insert, CG L134-149, or a failed
  insert): no cache entry, no ladder; the adoption prepass adopts it if exactly one open delivery trade of the symbol
  has no ACTIVE row (P5-S078), and until then the trade is outside the reconciler's delivery exclusion (ORC L865-870;
  A12's); (c) stop inside a finalization: P5-S071; (d) stop inside a recreate after the old row's status write and
  before the new GTT's insert: the trade has no ACTIVE row and drops out of the monitor (P5-S074 (b)); a broker GTT
  placed in that window is case (b); (e) a DELIVERY trade waiting in OP's exit-retry queue (P2's, memory) when the
  process stops has no GTT and no row: P5 code has nothing that finds it (the monitor reads gtt_state rows and the
  prepass reads broker GTTs) — the later finder, if any, is A12's (pointer); (f) a row latched `needs_review`
  survives the restart and keeps standing down (P5-S052, P5-S093); (g) a trade in the M2 state (two ACTIVE rows)
  raises the soft kill again at the first pass after the restart (P5-S061).
  Check (P5 CHECK A): CONFIRMED — INTERPRETATION (a)-(g) consistent with the confirmed statements cited; (e) pointer to A12 right (the advisory check reads positions only, ORC L756, and skips symbols of OPEN/PARTIAL trades, ORC L768, L775, L793).
- P5-S101 FACT (what the restart path does not re-verify): neither hydration nor the start-up pass re-reads the trades
  row's status before acting on a row (CG L166-187; CGM L486-541), and hydration does not drop rows of trades that
  are CLOSED (P5-S051).
  Check (P5 CHECK A): CONFIRMED — Hydration reads only `get_active_gtt_states()` (CG L174; SS L2382, a plain SELECT on gtt_state, no trades join) and the ladder (CGM L486-541) reads no trades row; CGM's store reads are L128, L190, L224, L290, L339, L558, L683, of which L558 (the trades row) runs inside the finalization after the close gate. Precision: the close gate `mark_trade_closed_gtt` is an UPDATE with `status IN ('OPEN','PARTIAL')` (SS L2430-2434), a store-side predicate rather than a re-read; when it matches nothing the row goes to CLEANED (CGM L552-555).
- P5-M04 (synchronous start-up reconcile on the main thread; affects P5-S007, P5-S008, P5-S095, P5-S098, P5-S105 (e),
  P5-S119 (a)/(h)). FACT: main.py L3880 calls `order_reconciler.reconcile_once()` synchronously on the main thread.
  The comment at main.py L3868-3879 ("BUILD 1 INVARIANT") explains it, the flag is set at L3881 and asserted at
  L3967-3971. The call runs before `live_feed.connect()` (L3947), `order_monitor.start()` (L3960) and
  `order_reconciler.start()` (L3961), so the first adoption prepass (ORC L646 -> L833) runs there, before the
  monitor's start-up pass (ORC L437); ORC L442 is the second start-up prepass. `git grep reconcile_once` (non-test)
  finds callers main.py L3880, ORC L442 and ORC L666 only. After it, main.py L3887-3893 runs `sweep_stale_orders()`,
  and main.py L3894-3899 aborts start-up (return 1) if any kill switch is active, before the monitor's start-up pass
  can run (A01 and A13's side; pointer). INTERPRETATION: a GTT adopted at main.py L3880 is checked by the ladder in
  the start-up pass. That first prepass cannot race the fill path or the exit retry, because neither thread has
  started yet.
  (added at check: P5 CHECK section B)
  Resolution (Round 6 record, section 2, MISSED M04): ADOPTED. The interpretation is narrow and right: at main.py L3880
  the threads that run the fill path (order monitor, L3960) and the exit retry (live feed consumer, L3947) have not
  started.

## 9. Configuration keys read (H29)

- P5-S102 FACT (the keys that reach P5 code, at their readers; A02 keeps the definitions). Production values: UNKNOWN /
  NOT ESTABLISHED for every row.

  | Key | Reader (file:line) | Use in P5 code | Code default or fallback | Committed value |
  |---|---|---|---|---|
  | system.capital.gtt_sl_limit_offset_pct | main.py L3029 -> CG L74 | SL leg limit offset (CG L117) | 0.03 (core/config_loader.py L350; validator 0 < v < 0.20, L365-372) | 0.03 (SYS L205) |
  | system.capital.sl_limit_offset_pct | main.py L3030 -> CG L75 | TGT leg limit offset (CG L118) | 0.005 (core/config_loader.py L346; validator 0 <= v < 0.10, L357-363) | 0.005 (SYS L204) |
  | system.delivery_enabled | main.py L3031 -> CG L76 | none (stored, never read, P5-S003) | False (core/config_loader.py L2037) | true (SYS L155) |
  | system.order_reconciler.poll_interval_sec | ORC L663 (A12's poll loop) | spacing of the monitor's and prepass's calls (P5-S008) | none (required field, core/config_loader.py L1008) | 15 (SYS L469) |

  The selection gates that decide whether a DELIVERY trade exists (`system.force_intraday_only`, `system.trade_type`,
  and `delivery_enabled` at the adapter) are read by A06's, A04's and A01's code, not by P5's (P5-S010); each strategy
  file's `intent`, `enabled`, `order_protocol` and `smart_tgt_enabled` are not read by P5 code (P5-S011, P5-S012).
  `mode` comes from the command line, not configuration (main.py L2645 -> CGM L84). (R-19, R-50, section 12)
  Check (P5 CHECK A): CONFIRMED — Table rows verified: main.py L3029-3031 -> CG L74-76; CG L117-118; core/config_loader.py L346, L350, L357-372, L1008, L2037; SYS L155, L204, L205, L469; ORC L663. `mode_label = str(args.mode or "live").upper()` (main.py L2645) reaches CGM L84 (`self._mode = mode`) through main.py L3118. Precision: the list of selection-gate readers is incomplete (P5-S010 correction, P5-M01).
- P5-S103 FACT (absence of other configuration reads): a `git grep` of `app_config`, `cfg`, `config`, `.get(` and
  `getattr(` in CG and CGM finds no configuration read: CG reads only its constructor arguments (CG L58-85) and
  `getattr(adapter, "get_quote", None)` (CG L78), and CGM only its constructor arguments (CGM L58-105); the `getattr`
  and `.get` calls in CGM read broker payloads, holdings and positions rows (CGM L185-189, L261-273, L326, L449-464,
  L499, L697-700, L706-707, L738), the monitor's own in-memory maps (CGM L145, L205, L491, L498) and the constant map
  PRODUCT_TO_INTENT (CGM L299, L584; core/constants.py L5-10), not configuration.
  Check (P5 CHECK A): CONFIRMED — Re-ran the grep. Conclusion holds (no configuration read in CG or CGM; the only "config" text is the CGM L383 docstring). Precision: the `.get(`/`getattr(` matches also include CG L89 and L124 (the placer's own cache), CG L241-242 (the quote payload), CGM L279 (the reconstructed payload dict) and CGM L482 (the local `held` map), none of them configuration.
- P5-S104 FACT (fixed values in code, not configurable): `_MIN_TRIGGER_DISTANCE_PCT = 0.0025` (CG L33);
  `_GTT_CAP_MAX = 50`, `_GTT_CAP_WARN = 45` (CGM L50-51); the monitor cadence divisor 60 (ORC L335; A12's); the default
  tick 0.05 (orders/price_math.py L27; via CG L28, L79, L232-234); the product "CNC" (the adapter's defaults,
  broker/zerodha_adapter.py L713, L768; CGM L577 and L584's map lookup); the exchange "NSE" (broker/zerodha_adapter.py
  L743, L792; A04's); the default market-hours predicate `lambda: True` when none is given (CGM L91; main.py passes
  one, L3119); the in-hours default of `reconcile` (CGM L111-112).
  Check (P5 CHECK A): CONFIRMED — CG L33; CGM L50-51; ORC L335; orders/price_math.py L27 with CG L28, L79, L232-234; ZA L713, L768 (product default "CNC"), L743, L792 ("NSE"); CGM L577, L584; CGM L91; main.py L3119; CGM L111-112.

## 10. Locks, threads, callbacks and errors (H30, H32); precision and invalid values (C11)

### 10.1 Threads and locks (H30)
- P5-S105 FACT (the threads that run P5 code): (a) hydration: the main thread at start-up (main.py L3039); (b) the
  first GTT placement: the thread that publishes the fill, in Live the order monitor's daemon thread "order-monitor"
  (broker/order_monitor.py L508-511), through OP's synchronous OrderFilled subscription (OP L693) and the protective
  call chain (P1-S023; P5-S014); `_place_limit_triple_exits` (the GTT route) has two more callers, OP's
  OrderPartiallyTerminated handler (subscription OP L697, L1788 -> L1882) and its OrderStatusChanged fallback when
  `qty_filled > 0` (subscription OP L700, L1914 -> L2032-2072), whose events the order monitor publishes on
  "order-monitor" (broker/order_monitor.py L1038 in `_handle_terminal`; L1334 in `_safe_transition`); and a
  main-thread path at shutdown: main.py L4249-4252 `_shutdown` -> main.py L1768 `order_monitor.cancel_all_entry_orders()`
  -> broker/order_monitor.py L564 `_safe_transition(..., "CANCELLED", entry=entry)` -> broker/order_monitor.py L1334
  OrderStatusChanged carrying `qty_filled=entry.filled_qty` -> OP L2032-2072 -> the GTT route, for a partly filled
  DELIVERY LIMIT_TRIPLE entry still watched (reachability conditional; P5-M05); (c) the exit retry's placement: the
  live feed's tick-consumer thread, created at data/live_feed.py L142-147 ("live-feed-consumer") and restarted at
  L648-653 ("live-feed-consumer-restarted"); callbacks run at L602-606 inside a try/except (L605-618) that logs
  CRITICAL and does not re-raise; the chain is OP L2912 `_add_to_exit_retry` -> L3408
  `register_callback(self._on_ltp_tick_for_retry)` -> L3431 -> L3488-3489 `_retry_limit_triple_exits`
  (data/live_feed.py L526-535 is `_consume_ticks`' docstring; P2-S094); (d) the monitor's start-up pass: the thread that calls
  `order_reconciler.start()` (main.py L3961), the main thread at start-up (ORC L435-439); (e) the monitor's in-hours
  passes, the recreate they call and the adoption prepass: the reconciler's daemon thread "order_reconciler_poll"
  (ORC L446-451, L660-707); the adoption prepass also runs twice on the main thread at start-up (main.py L3880; ORC
  L442 inside `start()`, called from main.py L3961; P5-M04); (f) PositionClosed sync subscribers run on the monitor's thread, async ones on their
  executors (core/events.py L317-327; P5-S069). No P5 method starts a thread or registers a callback (CG L1-262;
  CGM L1-753).
  (corrected at check: P5 CHECK A, P5-S105)
  Check (P5 CHECK A): CORRECTED — (a) and (d) confirmed. (b) incomplete. `_place_limit_triple_exits` (the GTT route) has two more callers: OP's OrderPartiallyTerminated handler (subscription OP L697, L1788 -> L1882) and its OrderStatusChanged fallback when `qty_filled > 0` (subscription OP L700, L1914 -> L2032-2072). The order monitor publishes both on "order-monitor" (OM L1038 in `_handle_terminal`; OM L1334 in `_safe_transition`). There is also a main-thread path at shutdown (FACT): main.py L4249-4252 `_shutdown` -> main.py L1768 `order_monitor.cancel_all_entry_orders()` -> OM L564 `_safe_transition(..., "CANCELLED", entry=entry)` -> OM L1334 OrderStatusChanged carrying `qty_filled=entry.filled_qty` -> OP L2032-2072 -> GTT route, for a partly filled DELIVERY LIMIT_TRIPLE entry still watched (reachability conditional; P5-M05). (c) substance right, citation imprecise: the thread is created at data/live_feed.py L142-147 ("live-feed-consumer") and restarted at L648-653 ("live-feed-consumer-restarted"). Callbacks run at L602-606 inside a try/except (L605-618) that logs CRITICAL and does not re-raise. The chain is OP L2912 `_add_to_exit_retry` -> L3408 `register_callback(self._on_ltp_tick_for_retry)` -> L3431 -> L3488-3489 `_retry_limit_triple_exits`. data/live_feed.py L526-535 is `_consume_ticks`' docstring. (e) incomplete: the adoption prepass also runs twice on the main thread at start-up (main.py L3880; ORC L442 inside `start()`, called from main.py L3961) (P5-M04).
  Resolution (Round 6 record, section 2, S105): UPHELD. Not carried (Document 08, section 2; Round 2 precedent P2-M03):
  the check's two paper-mode sentences (OrderFilled in paper mode; connect() in paper mode), removed from the
  statement's sources and from the Check line above. The check's "OM" at L1038, L1334 and L564 means
  broker/order_monitor.py (Round 6 record, section 2, citation fix); the statement text cites that file in full.
  Draft wording:
  > - P5-S105 FACT (the threads that run P5 code): (a) hydration: the main thread at start-up (main.py L3039); (b) the
  > first GTT placement: the thread that publishes the fill, in Live the order monitor's daemon thread "order-monitor"
  > (broker/order_monitor.py L508-511), through OP's synchronous OrderFilled subscription (OP L693) and the protective
  > call chain (P1-S023; P5-S014); (c) the exit retry's placement: the live feed's single tick-consumer thread
  > (data/live_feed.py L526-535; P2-S094); (d) the monitor's start-up pass: the thread that calls
  > `order_reconciler.start()` (main.py L3961), the main thread at start-up (ORC L435-439); (e) the monitor's in-hours
  > passes, the recreate they call and the adoption prepass: the reconciler's daemon thread "order_reconciler_poll"
  > (ORC L446-451, L660-707); (f) PositionClosed sync subscribers run on the monitor's thread, async ones on their
  > executors (core/events.py L317-327; P5-S069). No P5 method starts a thread or registers a callback (CG L1-262;
  > CGM L1-753).
- P5-S106 FACT (the locks): CG `_lock` (CG L85) guards the hot cache only (P5-S031); CGM `_lock` (CGM L105) guards the
  pre-open queue only (CGM L669-673, L678-680); `_adopt_warned` and `_paper_carry_warned` are read and written without a
  lock (CGM L246, L308-309, L405-407). The reconciler's non-blocking `_lock` covers `reconcile_once` and so the
  adoption prepass, not the monitor's pass (ORC L640-656, L666-667; P5-S095). No P5 lock is held across a broker call,
  a store write or an alert (CG L120-149; CGM L119-156). INTERPRETATION: the two monitor entry points cannot overlap with
  each other on the poll thread (one thread runs them in sequence, ORC L666-667, L833), but the start-up pass (main
  thread) ends before the poll thread starts (ORC L437-451); the fill path (b), the exit retry (c) and a monitor
  recreate (e) can run place_for_fill at the same time for different or the same trade (P5-S031); P7 consolidates.
  Check (P5 CHECK A): CONFIRMED — FACT verified: CG `with self._lock` at L88, L95, L123, L140, L179 (all cache only); CGM at L669, L678 (queue only); `_adopt_warned` and `_paper_carry_warned` used without a lock at CGM L246, L308-309, L405-407; no broker call, store write or alert under either lock. INTERPRETATION precision: (d), the start-up pass's recreate on the main thread, can also overlap (b) and (c), because main.py connects the live feed (L3947) and starts the order monitor (L3960) before `order_reconciler.start()` (L3961). The shutdown-path placement of P5-M05 is a further concurrent caller.
- P5-S107 FACT (blocking calls on these threads): in Live, every broker read or write of P5 code acquires the rate
  limiter inside the adapter (broker/zerodha_adapter.py L739, L787, L939, L957, L986, L1266, L1757, L1844) and every
  alert goes through the notifier on the calling thread (CGM L746-748 -> `TelegramNotifier.send`, object built at
  main.py L2628 and passed at main.py L3115; alerts/telegram_notifier.py L348-396, an HTTP post with a timeout at L707,
  no queue or thread in that module; it returns at L374-382 when Telegram is disabled), so a pass or a placement waits on them; their limits and
  timeouts are A04's and A14's. The durations are UNKNOWN / NOT ESTABLISHED (no surviving runtime evidence).
  (corrected at check: P5 CHECK A, P5-S107)
  Check (P5 CHECK A): CORRECTED — The rate-limiter claim holds for Live only. The cited acquire lines (L739, L787, L939, L957, L986, L1266, L1757, L1844) are the Live branches. The notifier claim is confirmed. CGM L746-748 calls `TelegramNotifier.send` (object built at main.py L2628, passed at main.py L3115), which runs on the caller's thread: alerts/telegram_notifier.py L348-396, an HTTP post with a timeout at L707, and no queue or thread in that module. When Telegram is disabled it returns at L374-382. Durations UNKNOWN as stated.
  Resolution (Round 6 record, section 2, S107): UPHELD IN PART. The writer's claim holds for Live: every cited acquire
  is on the Live branch. The checker's correction lists paper-mode early returns only, which are out of scope (Document
  08, section 2; rule 9): assembly adds "in Live" to the first clause and does not carry the paper list (removed from
  the Check line above). The notifier part is CONFIRMED with the checker's added detail, which the statement now
  carries.
  Draft wording:
  > - P5-S107 FACT (blocking calls on these threads): every broker read or write of P5 code acquires the rate limiter
  > inside the adapter (broker/zerodha_adapter.py L739, L787, L939, L957, L986, L1266, L1757, L1844) and every alert goes
  > through the notifier on the calling thread (CGM L746-748), so a pass or a placement waits on them; their limits and
  > timeouts are A04's and A14's. The durations are UNKNOWN / NOT ESTABLISHED (no surviving runtime evidence).
- P5-M05 (further callers and threads of the first GTT placement; affects P5-S105 (b), P5-S106). FACT: besides
  OrderFilled, `_place_limit_triple_exits` (and so FEE's DELIVERY branch and CG.place_for_fill) is reached from OP's
  OrderPartiallyTerminated handler (OP L697, L1788 -> L1882) and from its OrderStatusChanged fallback (OP L700, L1914
  -> L2032-2072). The order monitor publishes both events on its thread (broker/order_monitor.py L1038 in
  `_handle_terminal`, L1334 in `_safe_transition`). The same fallback is also reached on the MAIN thread at shutdown:
  main.py L4249-4252 -> `_shutdown` (main.py L1599), which stops the reconciler (L1761-1764) and then calls
  `order_monitor.cancel_all_entry_orders()` (L1768). That function, for each watched ENTRY-leg entry
  (broker/order_monitor.py L550-551) whose broker cancel succeeds (L553-554), calls `_safe_transition(...,
  "CANCELLED", entry=entry)` (L564). A successful transition publishes OrderStatusChanged with
  `qty_filled=entry.filled_qty` (broker/order_monitor.py L1322-1342). OP's handler then requires a terminal status (OP
  L1938-1940), a fill-map entry (L1943-1946), the ENTRY leg (L1948) and `qty_filled > 0` (L1961), and takes the
  LIMIT_TRIPLE branch (L2071-2072). FEE's DELIVERY gate (FEE L151) then sends a DELIVERY trade to the placer.
  INTERPRETATION: a partly filled DELIVERY entry still watched at shutdown gets its GTT placed on the main thread
  during shutdown, and an exception there takes OP's emergency-exit and hard-kill branch during shutdown. Whether this
  ever occurred is UNKNOWN / NOT ESTABLISHED. The shutdown sequence is A01's (pointer).
  (added at check: P5 CHECK section B)
  (corrected at E4: Round 6 record, section 2, citation fix)
  Resolution (Round 6 record, section 2, MISSED M05 and the citation fix): ADOPTED. main.py L4249-4252 -> _shutdown
  (L1599) -> reconciler stop (L1761-1764) -> order_monitor.cancel_all_entry_orders() (L1768) -> monitor L550-554, L564
  -> monitor L1322-1342 OrderStatusChanged -> OP L1936-1961, L2071-2072 -> FEE's DELIVERY gate -> CG.place_for_fill, on
  the main thread (the bus calls synchronous handlers in the publisher's thread, core/events.py L321-336). Whether it
  ever occurred: UNKNOWN / NOT ESTABLISHED. A01's sequence. The check writes "OM" for broker/order_monitor.py at L1038,
  L1322-1342, L1334, L550-551, L553-554 and L564; in P5's abbreviations OM is orders/order_manager.py, so the item cites
  broker/order_monitor.py; no other word changes.

### 10.2 Errors (H32): every except clause of P5 code and every unguarded call
- P5-S108 FACT (caught and converted or dropped): CG L175-177 (hydration read: ERROR, returns 0); CG L222-227 (persist:
  ERROR, dropped, placement reported successful); CG L233-234 (tick: silent fallback to 0.05); CG L245-246 (LTP:
  WARNING, then the BrokerError of CG L247); CGM L175-177 (adoption's get_gtts: ERROR, label, no alert); CGM L241-245
  (adoption insert: ERROR, label); CGM L274-275 (payload parse: None, silent); CGM L291-293 (open trades: ERROR, empty
  index); CGM L297-298 (product key: "" silently); CGM L441-445 (gather: ERROR plus WARNING alert, pass deferred);
  CGM L594-596 (release or financials: ERROR only); CGM L602-603 (publication: ERROR only); CGM L645-650 (recreate:
  needs_review plus CRITICAL alert); CGM L702-703 and L710-711 (exit-price sources: silent); CGM L717-718 (delete:
  ERROR); CGM L725-726 (soft kill: ERROR); CGM L749-750 (notifier: ERROR). OP L2551-2552 drops a failed verification
  write silently (P5-S040).
  Check (P5 CHECK A): CONFIRMED — A `grep -n except` of CG and CGM finds exactly the 18 clauses listed (CG L175, L222, L233, L245; CGM L175, L241, L274, L291, L297, L441, L594, L602, L645, L702, L710, L717, L725, L749), with bodies as described. OP L2551-2552 confirmed. Precision: `_fresh_ltp` also raises its BrokerError with no log when the quote returns no usable price (CG L243-247). The handler at CGM L645 itself calls `set_gtt_state_needs_review` (L646) and `_alert` unguarded by another try; a store failure there escapes.
- P5-S109 FACT (raised to the caller): place_for_fill raises as listed in P5-S027, to FEE (no try, P5-S034) and then to
  OP's except clauses (OP L2909, L3202, L3587; P5-S036 to P5-S039) or to `_recreate`'s except (CGM L645). Inside the
  monitor, the unguarded store calls of P5-S045 and the unguarded row reads at CGM L190, L224, L339, L683 raise out of
  `reconcile` or `adopt_orphan_gtts` to the reconciler's catches (ORC L438, L688, L706), which log ERROR and send no
  alert. RateLimitAbortedError (not a BrokerError, rule 7) is caught wherever P5 code uses `except Exception`
  (CG L245; CGM L175, L441) and passes through `_is_ltp_validation_error` as "not LTP" (P5-S037).
  Check (P5 CHECK A): CONFIRMED — OP L2909, L3202, L3587; CGM L645; unguarded store reads CGM L190, L224, L339, L683; reconciler catches ORC L438, L688, L706 (ERROR, no alert). core/exceptions.py L30, L158, L284: RateLimitAbortedError subclasses TradingSystemError, not BrokerError. Precision: the unguarded payload reads at CGM L261-266 and L738 also raise out (P5-S079 correction, P5-M03). The start-up prepass at main.py L3880 is caught at ORC L706 like the others.
- P5-S110 INTERPRETATION (what is lost on the way): a monitor pass that raises loses the rest of its rows, the orphan
  sweep and the effect counter for that pass, and the reconciler's catch adds only an ERROR log (P5-S045); a failed
  release or financials write is never retried by this code (P5-S071); a failed delete is retried only by a later
  orphan sweep, and only when the row is non-ACTIVE (P5-S083); a failed persist leaves the cache entry set, because CG
  L140-141 runs before `_persist_state` (CG L145): a later place_for_fill for the same trade in the same process takes
  the modify branch (CG L124, L131-133), and `_persist_state(modified=True)` falls back to an INSERT when the UPDATE
  matches no row (CG L202-216), which binds the GTT unless that insert fails again (e.g. a non-numeric id, P5-S029);
  only after a restart (cache rebuilt from rows only, CG L174-185) is the adoption prepass the sole binder (P5-S078).
  (corrected at check: P5 CHECK A, P5-S110)
  Check (P5 CHECK A): CORRECTED — First three clauses confirmed (CGM L128-156; P5-S071; P5-S083). The last clause is too strong. A failed persist leaves the cache entry set, because CG L140-141 runs before `_persist_state` (CG L145). A later place_for_fill for the same trade in the same process then takes the modify branch (CG L124, L131-133), and `_persist_state(modified=True)` falls back to an INSERT when the UPDATE matches no row (CG L202-216), which binds the GTT, unless that insert fails again (e.g. a non-numeric id, P5-S029). Only after a restart (cache rebuilt from rows only, CG L174-185) is the adoption prepass the sole binder. INTERPRETATION.
  Draft wording:
  > - P5-S110 INTERPRETATION (what is lost on the way): a monitor pass that raises loses the rest of its rows, the orphan
  > sweep and the effect counter for that pass, and the reconciler's catch adds only an ERROR log (P5-S045); a failed
  > release or financials write is never retried by this code (P5-S071); a failed delete is retried only by a later
  > orphan sweep, and only when the row is non-ACTIVE (P5-S083); a failed persist leaves a broker GTT that only the
  > adoption prepass can bind (P5-S029, P5-S078).

### 10.3 Precision, tick size and invalid values at P5 call sites (C11)
- P5-S111 FACT (rounding and types): triggers and limits are rounded by A09's helpers (P5-S018, P5-S019) to the tick
  from `_resolve_tick` (P5-S017); place_for_fill converts the quantity with `int(qty)` (CG L127, L147) and passes
  prices as floats; the adapter converts them again with `float(...)`/`int(...)` (broker/zerodha_adapter.py L693-700,
  L727, L744). The gtt_id is a string in the cache and the result (CG L141, L162), an INTEGER in gtt_state (core/schema.sql
  L1220), compared as strings by the monitor (CGM L323, L451, L488) and converted to int by the store's lookup
  (core/state_store.py L2388-2391) and by the adapter's modify and delete (broker/zerodha_adapter.py L791, L959).
  The monitor converts quantities with `int()` (CGM L456-458, L464, L482, L490-491, L561) and prices with `float()`
  (CGM L268-271, L560, L699-701, L708-709).
  Check (P5 CHECK A): CONFIRMED — ZA L692-699 (`_gtt_legs` int/float), L727, L744; ZA L750 returns `str(...)` of the trigger id; CG L141, L162; core/schema.sql L1220; CGM L323, L451, L488; SS L2388-2391; ZA L791, L959; CGM L268-271, L490-491, L560-561, L699-701, L708-709. Precision: the `int()` calls in the gather are at CGM L458 and L482 (L456 and L464 read `qty` without conversion).
- P5-S112 FACT and INTERPRETATION (invalid values): no P5 code checks that `qty` is positive (CG L98-164; CGM L623-650),
  that `sl_price` or `tgt_price` is positive or finite (CG L113-116), or that a computed limit is positive
  (P5-S020). INTERPRETATION (Python and Decimal semantics): a fractional quantity is truncated by `int()`; a zero or
  negative quantity reaches place_gtt or modify_gtt as the legs' quantity (the broker's answer is UNKNOWN / NOT
  ESTABLISHED); a NaN price survives the Decimal rounding as NaN and is then refused by the straddle test (a comparison
  with NaN is false, CG L253), giving the BrokerError of CG L254; an infinite price makes Decimal's quantize raise
  InvalidOperation (an ArithmeticError, not a BrokerError) inside round_to_tick, which OP treats as a non-LTP error
  (P5-S037). The 0.25% distance test divides by the LTP, which `_fresh_ltp` guarantees positive (CG L243-244, L258).
  The monitor's `int(r["qty"])` (CGM L490) and `float(r["sl_trigger"])` (CGM L635, L672) read NOT NULL columns
  (core/schema.sql L1224-1228).
  Check (P5 CHECK A): CONFIRMED — FACT parts verified (CG L98-164, L113-116; CGM L623-650; core/schema.sql L1224-1228; CGM L490, L635, L672). The INTERPRETATION follows Python and Decimal semantics. A quiet NaN propagates through the division, quantize and multiply of orders/price_math.py L48-57, and `nan <= 0` is false in calc_gtt_limit_price (orders/price_math.py L244), so a NaN reaches CG L253 and the BrokerError at L254. An infinite price makes quantize signal InvalidOperation, an ArithmeticError. Precision: an infinite LTP passes `_fresh_ltp`'s `float(ltp) > 0` (CG L243-244) but fails the straddle test at CG L253 before the division at L258.
- P5-S113 FACT (precision of the comparisons): the straddle and distance tests compare floats directly (CG L253,
  L258-259); the monitor compares integer quantities by equality (CGM L505, L510, L515, L519, L531); trigger values from
  the broker payload are `float()`-converted and sorted (CGM L268). No tolerance or tick-based comparison is used.
  Check (P5 CHECK A): CONFIRMED — CG L253, L258-259; CGM L505, L510, L515, L519, L531 (integer equality); CGM L268 (float sort). No tolerance found.

## 11. The A19 boundary (F25)

- P5-S114 FACT (what the script constructs and calls in A11 code; mapped only, not studied, not run): a `git grep` of
  scripts/t2_cnc_gtt_realtest.py for A11 names (CncGttPlacer, CncGttMonitor, place_for_fill, hydrate_from_store,
  gtt_for, forget, place_deferred_exits, _finalize_cnc_gtt, full_entry_engine, order_placer) finds: the import
  `from orders.cnc_gtt import CncGttPlacer` (L583); one construction `CncGttPlacer(adapter, gtt_sl_limit_offset_pct=...,
  gtt_tgt_limit_offset_pct=..., delivery_enabled=True, logger=log, quote_fn=adapter.get_quote,
  tick_fn=adapter._resolve_tick, store=store)` (L586-591); one `gtt_placer.hydrate_from_store()` (L592); and two
  `gtt_placer.place_for_fill(symbol=..., exit_side="SELL", qty=...` calls (L377, L492). It names no other A11 class or
  method (no CncGttMonitor, no FEE or OP method); its only other `orders` import is A09's `orders.price_math` (L265).
  The script's own steps, its adapter and its store are A19's and are not described here. The script is a test
  script, not production behaviour (BRIEF_COMMON section 3).
  Check (P5 CHECK A): CONFIRMED — scripts/t2_cnc_gtt_realtest.py L583, L586-591 (arguments as quoted), L592, L377, L492; its other `orders` import is only L265 (orders.price_math). Precision: the grep's other hits are text only (L22 docstring, L131 comment). The script also calls A03 store methods directly (e.g. `store.get_active_gtt_for_trade`, L394, L499), which are A19's and A03's.
- P5-S115 FACT (the store use those calls make, from A11's side; L1-032): constructed with a store, the placer touches
  the database only through that object: `hydrate_from_store` calls `store.get_active_gtt_states()` (CG L174), and
  `place_for_fill` calls, through `_persist_state`, `store.insert_gtt_state(...)` on a fresh place or
  `store.update_gtt_state_legs(...)` (then possibly `insert_gtt_state`) on a modify (CG L202-221). orders/cnc_gtt.py
  imports no store or database module: its imports are `threading`, `dataclasses`, `typing`, `core.effect_telemetry`,
  `core.exceptions`, `core.time_authority` and `orders.price_math` (CG L19-28), and it opens no connection itself
  (CG L1-262). Which database the script's store object opens, and whether any module the script imports opens the live
  database, is not established from A11's side: A03 U-28's UNKNOWN stays with A19 (and A03) (UNKNOWN / NOT
  ESTABLISHED).
  Check (P5 CHECK A): CONFIRMED — CG L174, L201-221; imports CG L19-28 (plus `from __future__ import annotations`, L19); a grep of CG for sqlite, connect(, open(, StateStore or state_store finds nothing. The UNKNOWN stays with A19 and A03.
- P5-S116 HISTORICAL (the boundary as the legacy texts frame it; intent text only): the script's first docstring line
  calls it "SLICE2.5-P1 T2: REAL-API proof (MARKET HOURS ONLY)" (scripts/t2_cnc_gtt_realtest.py L3), and the
  repository map PATHS.md L359 lists it as the "market-hours real-API/TPIN proof — the blocker before enabling
  delivery". Whether the script was ever run against the broker is UNKNOWN / NOT ESTABLISHED and is A19's question.
  Check (P5 CHECK A): CONFIRMED — Script L3 quote exact. PATHS.md L359 (the "Tests / T2" row) contains "market-hours real-API/TPIN proof — the blocker before enabling delivery" verbatim. HISTORICAL label right (open point 4).

## 12. Inherited items, M1 records and the M2 pointer (ID -> statements)

Each item's ID, title, owner, classification, status, treatment and receiving-side question are copied unchanged from ledger
Revision 3; nothing is reclassified. The answers cite this draft's statements, which carry the evidence.

### 12.1 Primary items (20) and the added side of L1-040
- L1-016  A03 H-05 — UNKNOWN: whether more than one ACTIVE `gtt_state` row can exist for an open trade
  Original owner (AUDIT Owner text): A11 (the flows); A03 (the DDL).
  Classification: UNKNOWN / NOT ESTABLISHED; FACT
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A03: can CncGttPlacer.place_for_fill or the monitor's _recreate leave more than one ACTIVE gtt_state row for an open trade, and which A11 path writes each GTT status (ACTIVE, TRIGGERED, EXPIRED; REJECTED is never written)? The UNKNOWN stays unless A11 code establishes it.
  P5 answer (A11 side; the item keeps its UNKNOWN classification): FACT: gtt_state has no uniqueness on trade_id or on
  (trade_id, status): its only key is `gtt_id INTEGER PRIMARY KEY` and its two indexes, on trade_id and on status, are
  not unique (core/schema.sql L1220, L1240-1244; a `git grep -i` for `on gtt_state` and for unique indexes in non-test
  .py and .sql files finds no other). A11 code contains three ways in which a second ACTIVE row for one open trade can
  be inserted, each needing a particular interleaving or prior state (INTERPRETATION): (a) two place_for_fill calls
  for the trade that both find no cache entry (P5-S031); (b) adoption's test-then-insert against a placement for the
  same trade (P5-S095, P5-S078); (c) a place_for_fill for a trade whose ACTIVE row has no cache entry, after adoption
  (P5-S081) or after a start-up whose hydration failed (CG L173-177; P5-S097). place_for_fill's own fallback insert reuses the
  modified id (P5-S028), and `_recreate` moves the old row out of ACTIVE before it places (P5-S073), so neither adds a
  second ACTIVE row by itself. The monitor detects the state after the fact and raises the soft kill on every pass
  (P5-S061, P5-S087). Status writers (P5-S090, P5-S059, P5-S094): ACTIVE by insert (CG L210-221; CGM L234-240),
  TRIGGERED by `_reprotect` (CGM L621 -> L631), EXPIRED by the in-hours recreate and the pre-open drain (CGM L533,
  L687 -> L631), CLEANED by the finalization (CGM L555, L605); CANCELLED and REJECTED are written by no A11 code
  (CANCELLED only by A19's scripts/t2_cnc_gtt_realtest.py L345). Whether such interleavings occur and whether two
  ACTIVE rows for one trade ever existed stays UNKNOWN / NOT ESTABLISHED (P7 consolidates the races).
- L1-022  A03 Q-06 — The GTT exit is a sequence of separate commits: a stop or a failure after the CLOSED gate leaves a closed trade without financials or capital release, which no later pas…
  Original owner (AUDIT Owner text): A11 (sequence and alert); A09 (capital release); A03 (the separate transactions and the guard predicates); the closure-axis wiring with part P (`set_trade_closure_axes`).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5]: In the CNC GTT close path, in what order are the CLOSED gate, the financials, the capital release and the 'Capital released.' alert committed, and what does a stop or failure between them leave?
  P5 answer: commit order and what a stop leaves: P5-S071 (CLOSED gate CGM L552, then A09's release CGM L581-587, the
  financials CGM L591-593, the PositionClosed publication CGM L597-601, the CLEANED write CGM L605, `forget` CGM L606
  and the alert CGM L610-612); the gate and its "dup" branch, after which no A11 path performs the release or the
  financials: P5-S063; costs, release and financials: P5-S067, P5-S068; publication: P5-S069; closing writes and the
  "Capital released." alert, sent also when the release was skipped or failed: P5-S070; the route writes no closure
  axis (in non-test code `set_trade_closure_axes` is called only at ORC L1340, A12's, and by A19's
  backfill script): P5-S091. Whether A12's or A09's code later
  repairs such a trade is outside P5 (pointer A12, A09).
- L1-023  A03 Q-07 — The GTT recreate commits the old row's status before the new GTT is placed; a persist failure of the new row is only logged; the failure mark can land on a row the recon…
  Original owner (AUDIT Owner text): A11; A03 (the separate transactions).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5]: Trace _recreate: the old row's status write, the new place_gtt, the new row's persist and the failure mark; which row does the next reconcile read?
  P5 answer: the old row's status write first (CGM L631), then `forget` (CGM L632) and place_for_fill (CGM L633-636),
  whose new-row persist failure is logged and dropped inside the placer (CG L222-227): P5-S073, P5-S028, P5-S029; the
  failure mark `needs_review = 1` lands on the OLD row's id (CGM L646): P5-S073; which row the next pass reads in each
  case (success; place_for_fill raises; the status write raises; the broker accepts but no row is persisted): P5-S074
  (a) to (d); a late old-status write can turn a CLEANED row back to EXPIRED or TRIGGERED: P5-S092 (b); the quantity
  used: P5-S075.
- L1-024  A03 Q-08 — The `needs_review` latch has a clear operation in the API but no code path clears it
  Original owner (AUDIT Owner text): A11; A03 (the setter).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5]: Which A11 code sets or reads the needs_review latch, and does any A11 path clear it?
  P5 answer: set to 1 only at CGM L646 (failed recreate, on the old row) and CGM L661 (quantity mismatch); read at CGM
  L495 (the stand-down rung) and by A15's dashboard query; no A11 path clears it (only the INSERT writes 0): P5-S093,
  P5-S052, P5-S073, P5-S086; a latch on a row that has already left ACTIVE has no effect on the ladder: P5-S074 (b);
  hydration ignores the flag and it survives a restart: P5-S097, P5-S100 (f).
- L1-025  A03 Q-09 — Status setters without a from-state predicate or a match check (GTT, PB-01, retest, innings, order reconciliation), and the GTT legs update against its caller's "ACTIVE"…
  Original owner (AUDIT Owner text): A03 (setters); A11 (GTT, innings, smart target), A18 (PB-01), A08 (retest), A12 (order reconciliation status).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
  A11 receiving-side question [P5, P6, P3]: For each A11 status setter (GTT state, innings, smart-target state), which from-state predicate or match check exists, and what can a late or repeated call overwrite?
  P5 answer (the GTT state side): none of the four gtt_state UPDATEs that A11 code calls has a from-state predicate or
  a check of the row's current values; all match on gtt_id alone: P5-S090 (table), P5-S028 (the leg update, against
  the docstring's "ACTIVE row"); on trades, the GTT close gate `status IN ('OPEN', 'PARTIAL')` is the route's only
  from-state predicate, and the financials write requires status CLOSED and exit_reason LIKE 'GTT%': P5-S091, P5-S063,
  P5-S068; what a late or repeated call can overwrite (CLEANED over any status; a late EXPIRED or TRIGGERED over
  CLEANED; `touch` on any status; the placer's leg update on a non-ACTIVE row): P5-S092 (a) to (d); cross-path guards:
  P5-S095. The innings side is P6's and the smart-target state side is P3's; P5 code reaches neither.
- L1-032  A03 U-28 — UNKNOWN: whether modules imported by `t2_cnc_gtt_realtest.py` open the live database
  Original owner (AUDIT Owner text): A19 (A11 for the placer).
  Classification: UNKNOWN / NOT ESTABLISHED
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A03: at the A19 boundary, which store use of CncGttPlacer would scripts/t2_cnc_gtt_realtest.py exercise (static reading only; the script is not run)? The UNKNOWN stays unless A11 code establishes it.
  P5 answer: the script constructs one CncGttPlacer with a store and calls `hydrate_from_store` and `place_for_fill`
  (scripts/t2_cnc_gtt_realtest.py L583-592, L377, L492): P5-S114; through those calls the placer uses only the store
  object it is given, `get_active_gtt_states`, `insert_gtt_state` and `update_gtt_state_legs`, and orders/cnc_gtt.py
  imports no store or database module and opens no connection (CG L19-28): P5-S115; HISTORICAL framing: P5-S116. Which
  database the script's store opens is not established from A11's side: the UNKNOWN stays (A19, A03).
- L1-034  A04 OA-17 — Broker answers taken unchecked: `str()` of the order id, `place_gtt`'s "trigger_id" fallback and `get_gtts`' `list(res or [])` hide a missing answer from the callers' ow…
  Original owner (AUDIT Owner text): A04 (the conversions); A10, A11 (the callers' checks).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG10 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: How do CncGttPlacer and CncGttMonitor handle a 'None' or missing GTT id and an empty get_gtts answer, against the monitor's own no-data rule?
  P5 answer: placer: place_gtt returns the string "None" for a dict answer without "trigger_id", and modify_gtt
  returns the id it was given (P5-S025); the placer checks neither form nor truthiness and caches the raw string
  (P5-S025, P5-S026); a non-numeric id cannot be stored in the INTEGER PRIMARY KEY, the failed insert is swallowed,
  and the cache entry and OP's `exits_verified = 1` remain without a row (P5-S029, P5-S028, P5-S040); FEE builds
  "gtt:<id>" order ids from it (P5-S033). Monitor: `or []` on all three reads; the Y4 no-data rule (CGM L24-26,
  L435-436) is implemented for exceptions only, and an empty answer is used as data (P5-S046); an element without an
  id is skipped (P5-S047); what an empty answer does through the ladder (P5-S060); adoption skips non-dicts and a None
  id, and an empty list adopts nothing (P5-S078). The conversions themselves stay A04's.
- L1-036  A04 OA-24 — `place_gtt` accepts a `tag` and uses it nowhere, so the callers' tags are dropped and a GTT placed under an unknown outcome carries no caller-chosen identifier
  Original owner (AUDIT Owner text): A04 (the parameter); A11 (the GTT placer and monitor).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: When place_gtt raises or its outcome is unknown, does CncGttPlacer retry or re-place, and how could a duplicate GTT be told apart without a tag?
  P5 answer: place_for_fill has no try and no retry; an exception from place_gtt or modify_gtt leaves neither the
  cache nor a row written (P5-S027); `tag` reaches place_gtt, which does not use it (P5-S025, P5-S032). Re-placement
  happens only at the callers: on the fill path an exception classified as an LTP-validation error goes to the exit
  retry, which calls place_for_fill again and, with no cache entry, places a new GTT (P5-S036, P5-S037, P5-S039,
  P5-S024); any other exception leads to the emergency exit and the hard kill (P5-S036, P5-S039); `_recreate` does not
  retry and latches the old row (P5-S073). Telling a duplicate apart: no caller-chosen identifier reaches the broker
  (P5-S025); the only binding of a broker GTT without a row to a trade is adoption by symbol (P5-S078, P5-S081), which
  refuses when the trade already has an ACTIVE row (CGM L224-231, with a once-per-id warning, P5-S082); the sweep
  leaves a GTT without any row at the broker with a forensic log only (P5-S083). INTERPRETATION: a GTT that the broker
  accepted under a call that raised to the placer is therefore either adopted or left standing; whether a raise can
  follow a broker acceptance is A04's and the broker's (UNKNOWN / NOT ESTABLISHED).
- L1-037  A04 OA-25 — No validation in the GTT, cancel and modify actions, and no tick snapping in the GTT actions, although FIX-181 calls the snap the net for "ALL placements"
  Original owner (AUDIT Owner text): A04.
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: Which rounding and trigger-distance checks does CncGttPlacer apply to the GTT legs before place_gtt (_validate_trigger_distance, _safe_tick)?
  P5 answer: tick from `_safe_tick` (CG L229-234), positive at the committed wiring (P5-S017); triggers rounded to the
  nearest tick (CG L115-116; P5-S018); limits from calc_gtt_limit_price, rounded down for SELL and up for BUY (CG
  L117-118; P5-S019); no positivity check, no limit-against-trigger check and no re-check after rounding (P5-S020);
  the mandatory fresh LTP (CG L120, L236-248; P5-S021); `_validate_trigger_distance`: the straddle test and the 0.25%
  distance against the fresh LTP (CG L121, L250-262; P5-S022), long-only in effect (P5-S023). The adapter's GTT
  actions themselves stay A04's.
- L1-039  A04 RD-08 — UNKNOWN: the order of the broker's order-history and trades lists, on which "the last element is the latest" rests
  Original owner (AUDIT Owner text): A04 (part RD); part MO, A11 and A12 for the callers' reading.
  Classification: UNKNOWN / NOT ESTABLISHED
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A04: where does the CNC GTT monitor rely on the order of the broker's trades or order-history lists ('the last element is the latest')? The broker-side UNKNOWN stays.
  P5 answer: the monitor relies on the order of the broker's trades list in one place: `_resolve_exit_price` walks
  `reversed(get_trades())` and takes the first match (CGM L696-701; P5-S065); P5 code reads no order history (P5-S065,
  search stated there); what the choice rests on: P5-S066. Other list-order reliances in P5 code: a repeated GTT id
  keeps the last element (P5-S047), and one GTT's triggers and orders are paired by position (P5-S079). The
  broker-side UNKNOWN stays.
- L1-040  A04 RD-12 — `get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some callers read the 0.0 as a price; a requested symbol missing from the answer…
  Original owner (AUDIT Owner text): A04 (part RD, the convention); A11 (smart-target manager), A12 (G5b) and A07 (screener) for the callers' handling (boundary; part CS maps the callers).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG15 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P3, P5]: How do the smart-target manager's start-up check (_startup_ltp_check) and the CNC GTT monitor treat a 0.0 price from get_quote?
  P5 answer (the added side, the CNC GTT monitor): `_resolve_exit_price` takes the quote's `last_price` only when it
  is truthy and > 0; a 0.0, None or absent price, or a symbol missing from the answer, falls through to the entry
  price (CGM L704-712; P5-S065); with no matching trade this makes the gross P&L zero (P5-S066). The placer treats a
  0.0 or missing LTP as no LTP and raises BrokerError (CG L244-248; P5-S021). The smart-target side
  (`_startup_ltp_check`) is P3's.
- L1-041  A04 RD-16 — UNKNOWN: holdings rows with a negative total, a non-CNC product or a repeated symbol are passed through as they come
  Original owner (AUDIT Owner text): A04 (part RD); A11 for the GTT monitor's use.
  Classification: UNKNOWN / NOT ESTABLISHED
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A04: how does the CNC GTT monitor sum and filter holdings rows (product, sign, repeated symbol)? The broker-side UNKNOWN stays.
  P5 answer: holdings rows are summed whatever their product or sign, and a repeated symbol is summed; positions count
  only when their upper-cased product is "CNC", and a negative one adds 0 (CGM L453-482; P5-S048); a negative holdings
  total lowers `held` (P5-S049) and then reaches the fall-through (P5-S058) or, when the GTT is triggered, the
  re-protect with that value (P5-S053, P5-S072). The broker-side UNKNOWN stays.
- L1-042  A04 RD-22 — `get_holdings`: translation and the carried-holdings design
  Original owner (AUDIT Owner text): A04; A11 (caller)
  Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
  A11 receiving-side question [P5]: How does the CNC GTT monitor combine get_holdings (carried T+1 holdings) with same-day positions in its reconcile?
  P5 answer: `held` is the sum of all holdings rows (A04's qty = quantity + t1_quantity) and of the same-day CNC
  positions' max(0, qty) (CGM L453-482; P5-S048); whether the broker reports the same shares in both on the day after
  a buy is UNKNOWN / NOT ESTABLISHED, and the comment at CGM L466-481 is intent text (P5-S049); `held` drives the
  mismatch rung and the recreated quantity (P5-S055, P5-S075).
- L1-046  A04 CS-12 — `get_gtts` hands the SDK's own GTT payload to the CNC GTT monitor, which parses the broker's schema itself
  Original owner (AUDIT Owner text): A04 (the GTT reads' untranslated return) and A11 (the monitor's parsing); boundary.
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG17 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: Which fields of the broker's GTT payload does CncGttMonitor parse itself, and what does it do with an unexpected shape?
  P5 answer: fields parsed by CGM itself: `id` (CGM L449), `status` (CGM L185, L326, L499), and for adoption
  `condition.tradingsymbol`, `condition.trigger_values`, and each order's `price`, `quantity` and `transaction_type`
  (CGM L261-273): P5-S047, P5-S050, P5-S059, P5-S079. Unexpected shapes: an element without an id is skipped
  (P5-S047); a non-dict entry or a missing status reads as status "" in the ladder and in the sweep (P5-S050, P5-S059,
  P5-S083) and is skipped by adoption (P5-S078); an unreadable payload gives None and a once-per-id warning instead of
  an adoption (P5-S079, P5-S082). Besides the skipped and None cases, a truthy non-dict `condition` or an unsized
  `trigger_values`/`orders` raises at CGM L262/L265, outside the try (CGM L267-275), and ends the adoption prepass
  (ORC L706-707); the same shape read at CGM L738 ends a monitor pass (ORC L438/L688) (P5-S079, P5-M03). The ladder
  compares none of the leg prices or quantities of a listed GTT with the row (P5-S050, P5-S051).
  Answer corrected at check: P5 CHECK section C, L1-046 ("The answer is incomplete on unexpected shapes. Besides the
  skipped and None cases, a truthy non-dict `condition` or an unsized `trigger_values`/`orders` raises at CGM
  L262/L265, outside the try (CGM L267-275), and ends the adoption prepass (ORC L706-707). The same shape read at CGM
  L738 ends a monitor pass (ORC L438/L688). (P5-S079 correction; P5-M03.)"); Resolution (Round 6 record, section 2,
  section C): UPHELD (as M03). Draft wording: the answer had no sentence between "(P5-S079, P5-S082)." and "The
  ladder compares"; the other fields are unchanged.
- L1-050  A04 PR-01 — The resolver is declared the single source of product codes, but two A04 order paths act on the literal "CNC": the delivery lock compares it and every OCO-GTT sends it (…
  Original owner (AUDIT Owner text): A04 (the adapter's lock and GTT default); A02 (the keys, K-06); A11 (`orders/cnc_gtt.py`, which passes no product).
  Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
  Status: AGREED  |  Treatment: A04 treatment group TG24 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: Which product does each GTT action from orders/cnc_gtt.py carry (none passed, so the adapter's literal 'CNC'), and is it consistent with the trade's product?
  P5 answer: orders/cnc_gtt.py passes no product, so both GTT actions carry the adapter's default "CNC"
  (broker/zerodha_adapter.py L713, L768) on both legs (P5-S024, P5-S025); the GTT close passes the literal "CNC" to
  the cost calculator and maps it to the DELIVERY bucket for the release (P5-S067). Consistency: P5 code never
  compares the GTT's product with the trade's ENTRY orders row; adoption reads that row's product only to keep CNC or
  NRML trades (P5-S080); the committed product map's DELIVERY code is "CNC" (SYS L157-160), so at the committed
  configuration they agree (P5-S024).
- L1-051  A04 PR-13 — A symbol's broker position is derived by at least four rules: the helper sums every row, end of day keeps the last intraday row's absolute quantity, the reconciler keeps…
  Original owner (AUDIT Owner text): A04 (the helper's docstring and its role); A13 (`_is_position_flat`, unused; the sweep); A12 (end of day's map; the reconciler's snapshot; the two reconcile scripts' maps); A11 (the CNC GTT monitor).
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5]: How does the CNC GTT monitor derive a symbol's broker position (sum of rows, product filter, upper-casing at cnc_gtt_monitor.py L296, L461)?
  P5 answer: the monitor sums every holdings row and every CNC position row (negative positions clipped to 0) per
  symbol; only the product is upper-cased (CGM L461), symbols are used as the broker gives them (P5-S048); `held` is
  the account's quantity, not the trade's (P5-S049); the open delivery trades are indexed by the exact symbol, with
  `.upper()` applied to the product only (CGM L296; P5-S080).
- L1-052  A04 CG-06 — One calculator, three sources for its `product`: the normal exit path derives it from the order protocol (never "CNC"; an unknown protocol defaults to "MIS"), the reconc…
  Original owner (AUDIT Owner text): A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts.
  Classification: ISSUE; FACT; INTERPRETATION
  Status: AGREED  |  Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)
  A11 receiving-side question [P5, P4]: Which product does the GTT close pass to the cost calculator (literal 'CNC'), how is its exit price resolved, and what product does the exit-fill path in order_placer.py derive (protocol map with a 'MIS' default; D-49 item)?
  P5 answer (the GTT side): the GTT close passes the literal product "CNC" (CGM L577; P5-S067); its exit price comes
  from the day's broker trades, else the LTP, else the entry price, with no label of the source (P5-S065, P5-S066).
  The exit-fill path's derivation in order_placer.py is P4's (P4-S095, confirmed at the P4 check); P5 code does not
  reach it.
- L1-055  A04 CG-15 — UNKNOWN: in Live every stored charge is an estimate from configured rates (on CHECK1, CHECK4 and GTT closes sometimes on an estimated exit price), never a broker-reporte…
  Original owner (AUDIT Owner text): A04 (the estimate); A09 and A13 (its use in capital and the daily-loss limit); A12 and A11 (the exit-price resolution and its label).
  Classification: UNKNOWN / NOT ESTABLISHED; HISTORICAL; OPEN QUESTION
  Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
  A11 receiving-side question [P5]: UNKNOWN at A04: where does the GTT close take its exit price (a fill or an estimate) and how is the estimated charge stored? The UNKNOWN stays.
  P5 answer: the exit price is a broker fill price when a matching trade is in the day's list, else the LTP, else the
  entry price, and which one was used is neither stored nor logged (P5-S065, P5-S066); the charges are the estimate of
  `round_trip_costs_or_zero` with product "CNC", 0.0 when the calculator fails (P5-S067), stored as `charges`, with
  `gross_pnl = pnl + charges` and the pass time as exit_time (P5-S067, P5-S068). The UNKNOWN stays (A04).
- L1-084  A09 PD-05 — `marketable_limit_price`'s "Raises" omits the negative-buffer error, and its result is not checked: a SELL at an LTP of about one tick, like a GTT SELL leg at a trigger…
  Original owner (AUDIT Owner text): A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface).
  Classification: ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISSUE parts: the "Raises" omits the negative-buffer error (wording) (…) (AUDIT line 970)
  Status: OPEN QUESTION  |  Treatment: A09 batch 2, group PD-A, T3: treatment OPEN (Open Issues Register A09-37)
  A11 receiving-side question [P5, P2]: How do the GTT placer (_safe_tick; a 0.0 SELL leg, cnc_gtt.py L114-118, L229-234) and the emergency exit (marketable_limit_price at OP L3905; D-49 item) handle a non-positive or invalid helper result?
  P5 answer (the GTT placer side): `_safe_tick` never yields a non-positive tick (P5-S017); calc_gtt_limit_price's
  result is not checked: a SELL leg whose `trigger * (1 - offset)` is below one tick becomes 0.0 and is sent as the
  leg price (INTERPRETATION), and a non-positive trigger makes the helper raise ValueError before any broker call
  (P5-S019, P5-S020); on the fill path that ValueError leads to the emergency exit and the hard kill (P5-S027,
  P5-S034, P5-S037). Whether the broker refuses a 0.0 leg is UNKNOWN / NOT ESTABLISHED (A04). The emergency-exit side
  (marketable_limit_price at OP L3905) is P2's.
- L1-088  A09 PD-29 — A01 C36d's A09 side: the adapter's private `_resolve_tick` as the GTT placer's tick function, and the risk engine's private `_max_open`
  Original owner (AUDIT Owner text): MATCH (A09 side): the private tick function hands the helpers a positive tick, so their contracts hold on this route; the coupling itself is A01's (C36d: ISSUE (minor; a design coupling); group I, AGREED; unchanged); the risk eng…
  Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
  Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
  A11 receiving-side question [P5]: How does CncGttPlacer use the tick function it is given (the adapter's private _resolve_tick, main.py L3034), and what is its fallback?
  P5 answer: main.py passes `tick_fn=broker_adapter._resolve_tick` (main.py L3034; P5-S001); the placer calls it
  through `_safe_tick`, keeps a positive result and falls back to `DEFAULT_TICK` (0.05) on a non-positive result or
  any exception (CG L229-234; orders/price_math.py L27); at the committed wiring the tick used is `_resolve_tick`'s
  own value (P5-S017). A19's script passes the same private function (P5-S114).
- L1-089  A09 FL-09 — `release_used` frees the committed margin of the caller's bucket and quantity, with no check against the commit, no exactly-once guard of its own and no validation of it…
  Original owner (AUDIT Owner text): A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (th…
  Classification: ISSUE, with MATCH parts and latent parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (viii) a conflict between sources that the code resolves one…
  Status: OPEN QUESTION  |  Treatment: A09 batch 5, group FL-D, T3: treatment OPEN (Open Issues Register A09-54)
  A11 receiving-side question [P5, P4]: Which entry price and quantity do the GTT close (its entry_price > 0 test, cnc_gtt_monitor.py L567) and the exit-fill path (the 0.0 default, OP L2323; D-49 item) use for P&L and release, and what happens with a 0.0 or missing entry price?
  P5 answer (the GTT close side): entry price `trades.entry_actual_price` (0.0 when NULL or with no row) and quantity
  `trades.qty_filled` (the row's qty only when no trade row exists) (CGM L560-561; P5-S064); only `if entry_price > 0
  and qty > 0` (CGM L567) are the costs, the release and the financials run; otherwise P&L stays 0.0, nothing is
  released, and the trade is still CLOSED, published with realized_pnl 0.0 and alerted as "Capital released."
  (P5-S067, P5-S069, P5-S070); the release is guarded once per trade only by the close gate (P5-S063, P5-S071). The
  exit-fill path (the 0.0 default at OP L2323) is P4's.

### 12.2 M1 records (ledger section 7)
- R-19  A02 K-42 [table L2309; not in AFR] MATCH (AUDIT table; not in AFR)
  `delivery_enabled` (L155; 1)
  Owner text: A04, A09, A11
  A11 side: `delivery_enabled` reaches the placer as a constructor argument (main.py L3031 -> CG L76) and is read
  nowhere in orders/cnc_gtt.py (P5-S003); its committed value and the readers that gate a DELIVERY trade (A04's,
  A06's) are listed in P5-S010 and P5-S102. The record keeps its classification.
- R-27  A03 H-47 [table L1075; not in AFR] MATCH (AUDIT table; not in AFR)
  Status CHECKs of three newer tables
  Owner text: A11, A08, A18; A03
  A11 side: the gtt_state CHECK admits ACTIVE, TRIGGERED, CANCELLED, EXPIRED, REJECTED and CLEANED (core/schema.sql
  L1229-1231); A11 code writes ACTIVE, TRIGGERED, EXPIRED and CLEANED, and no CANCELLED or REJECTED (P5-S090, P5-S059,
  P5-S094). The other tables of the record are outside P5. The record keeps its classification.
- R-31  A03 Q-33 [table L2260; not in AFR] MATCH (AUDIT table; not in AFR)
  GTT row insert and reads
  Owner text: A11; A03
  A11 side: inserts at CG L210-221 (place_for_fill's persist) and CGM L234-240 (adoption) (P5-S028, P5-S078, P5-S090);
  reads: `get_active_gtt_states` at CGM L128 and CG L174 (P5-S044, P5-S097), `get_active_gtt_for_trade` at CGM L224
  and L683 (P5-S078, P5-S077), `get_gtt_state_by_id` at CGM L190 and L339 (P5-S078, P5-S083). The record keeps its
  classification.
- R-32  A03 Q-34 [table L2261; not in AFR] MATCH (AUDIT table; not in AFR)
  GTT close gate
  Owner text: A11; A03
  A11 side: `mark_trade_closed_gtt` at CGM L552, its `status IN ('OPEN', 'PARTIAL')` predicate and the "dup" branch
  (P5-S063, P5-S091); the commit order around it (P5-S071). The record keeps its classification.
- R-33  A03 Q-35 [table L2262; not in AFR] MATCH (AUDIT table; not in AFR)
  GTT close financials
  Owner text: A11; A03
  A11 side: `record_gtt_close_financials` at CGM L591-593, run only when `entry_price > 0 and qty > 0` and inside the
  release's try, its predicate and its exit_time (P5-S067, P5-S068, P5-S091). The record keeps its classification.
- R-37  A04 RD-29 [table L2881; not in AFR] MATCH (AUDIT table; not in AFR)
  `get_trades`: translation of the day's fills
  Owner text: A04 (A11, A12 callers)
  A11 side: the one caller in P5 code is `_resolve_exit_price` (CGM L696-701), which matches on symbol, side, a
  positive quantity and a positive average price and ignores the order id (P5-S065, P5-S066). The record keeps its
  classification.
- R-41  A04 CG-23 [table L4963; not in AFR] MATCH (AUDIT table; not in AFR)
  The backstop wiring of `round_trip_costs_or_zero` (E4) and the GTT close's "CNC"
  Owner text: A04 (the wrapper); A12, A11 (the calls)
  A11 side: `round_trip_costs_or_zero(..., product="CNC", ...)` at CGM L572-580 with the shared calculator (main.py
  L3120) (P5-S067); P4 adds the exit-fill side. The record keeps its classification.
- R-49  A09 PD-19 [table L1156; not in AFR] MATCH (AUDIT table; not in AFR)
  `calc_sl_price`, `calc_tgt_price` and `calc_gtt_limit_price`: formulas and contracts (components of STUDY section 3.1)
  Owner text: MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (the GTT helper's "Raises" is complete, unlike PD-04's and PD-05's). Owner A09; A10 and A11 (the callers, interface). The copies of t…
  A11 side: CG calls `calc_gtt_limit_price` twice (CG L117-118) with the rounded triggers and the configured offsets,
  and uses its results unchecked (P5-S019, P5-S020); its ValueError leaves place_for_fill (P5-S027). `calc_tgt_price`
  feeds the placer's target from the fill path (OP L2872-2879; P5-S018); `calc_sl_price` is not called by P5 code
  (`grep calc_sl_price`, CG and CGM). P1 and P2 cite the carve-out calls. The record keeps its classification.
- R-50  A09 XC-10 [table L3807; not in AFR] MATCH (AUDIT table; not in AFR)
  The three delivery switches `force_intraday_only` (SYSCFG L142, false), `trade_type` (L149, BOTH) and `delivery_enabled` (L155, true) at A09's side (…
  Owner text: MATCH (A09 side of K-40 to K-42): the switches gate strategies and the broker boundary, as their comments state, and A09 code does not read them; K-05's ISSUE (the readers' predicates and defaults) has no A09 reader amo…
  A11 side: P5 code reads none of `force_intraday_only`, `trade_type` and `delivery_enabled` as a gate; the placer
  stores `delivery_enabled` and never reads it (P5-S003, P5-S010, P5-S102). The record keeps its classification.
- R-10  A04 RD-05 [record L2670; AFR L796] ISSUE; FACT; INTERPRETATION | AGREED
  `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no ord…
  Owner text: A04 (part RD); A11, A12, A13 and part PR for the consumers' decisions (boundary).
  A11 side (P5's added side; P4 first): the monitor turns each read's empty or None answer into a list with `or []`
  and uses it as data (CGM L437-440; P5-S046); what an empty positions or holdings answer does through the ladder:
  P5-S060; the CNC positions filter: P5-S048. The record keeps its topic, ID, owner, classification and status.

### 12.3 M2 pointer (plan annex 3)
- A04 CL-10 (main.py L3034 passes the adapter's private `_resolve_tick` to the placer): pointer to P5-S001 (the wiring), P5-S017 (its use
  through `_safe_tick` and the fallback) and P5-S114 (A19's script passes the same function); no extra fieldwork.


## 13. UNKNOWNs (H34) and points for the AUDIT

Statements P5-S117 and P5-S118. Nothing here is classified (no ISSUE, no MATCH): 13.1 lists what static reading cannot
establish for P5's code; 13.2 indexes points for the AUDIT, each resting on the statements it names, whose labels stand
unchanged. No proposal and no recommendation is made.

### 13.1 What static evidence cannot establish (H34)
- P5-S117 UNKNOWN / NOT ESTABLISHED (H34): static reading at the baseline cannot establish, for this code:
  (a) the production values of the keys of section 9 and of the selection gates, and so whether a DELIVERY trade ever
  reached the GTT route in production (SYS L155, L204-205; P5-S010 to P5-S013, P5-S102);
  (b) whether the broker or the SDK ever answered get_gtts, get_holdings or get_positions with an empty or None body
  while GTTs or positions existed (broker/zerodha_adapter.py L945, L993, L1277; CGM L437-440; P5-S046, P5-S060; A04
  RD-05 and OA-17 stay A04's);
  (c) the broker's answer to a GTT leg priced 0.0 or to a non-positive quantity, and whether place_gtt can answer a
  dict without "trigger_id" (broker/zerodha_adapter.py L693-700, L750; P5-S020, P5-S025, P5-S112);
  (d) which rejection texts and codes the broker returns for place_gtt and modify_gtt, and so which refusals go to the
  exit retry rather than to the emergency exit (OP L3345-3357; P5-S037);
  (e) whether a place_gtt call can raise after the broker accepted the GTT, leaving a GTT that no row records
  (broker/zerodha_adapter.py L739-750; P5-S027; L1-036);
  (f) the order of the broker's trades list, on which the exit price's choice rests, and the correspondence of a GTT's
  `trigger_values` with its `orders` by position (CGM L696-701, L268-269; P5-S066, P5-S079; L1-039 stays UNKNOWN);
  (g) whether the broker reports the same shares both in holdings (`t1_quantity`) and in the net positions, and whether
  a holdings row can carry a negative total (CGM L453-482; P5-S049; L1-041 stays UNKNOWN);
  (h) which GTT statuses other than "active" and "triggered" the broker sends in practice (CGM L499-501; P5-S059);
  (i) whether the interleavings of section 10 occurred, and so whether two ACTIVE rows for one trade, an overwritten
  gtt_state status or a stale leg update ever existed (P5-S031, P5-S092, P5-S095; L1-016 stays UNKNOWN);
  (j) whether a process stop ever fell inside a finalization or a recreate, and how many CLOSED "GTT_EXIT" trades lack
  financials or a capital release (CGM L552-612, L631-650; P5-S071, P5-S074, P5-S100);
  (k) which exit price source (a fill, the LTP or the entry price) each recorded GTT close used, since none is stored
  (CGM L692-712; P5-S065; L1-055 stays UNKNOWN);
  (l) how long the broker calls and the store writes of P5 code held the order-monitor, live-feed and reconciler
  threads (P5-S107);
  (m) whether scripts/t2_cnc_gtt_realtest.py was ever run and which database its store opened (P5-S115, P5-S116;
  L1-032 stays UNKNOWN, A19 and A03).
  Check (P5 CHECK A): CONFIRMED — UNKNOWN items (a)-(m) are not decidable statically. Spot-checked citations: ZA L945, L993, L1277, L693-700, L739-750; OP L3345-3357; CGM L268-269, L453-482, L499-501, L552-612, L631-650, L692-712, L696-701.

### 13.2 Points for the AUDIT (listed, not classified)
- P5-S118 FACT (index of points for the AUDIT; each point restates the statements named and adds nothing):
  AP-01 the placer stores `delivery_enabled` and never reads it (CG L76); its texts tied to the flip, CG L72 and
  L111-112, describe a telemetry alarm before the flip, not a gate in the placer, and CG L9-12 is the "Phase 1 scope"
  text -> P5-S003;
  AP-02 the TGT leg's limit offset is the intraday stop-limit offset `capital.sl_limit_offset_pct` (main.py L3030)
  -> P5-S001, P5-S019;
  AP-03 no positivity or limit-against-trigger check follows calc_gtt_limit_price, so a SELL leg can be sent at 0.0;
  a non-positive trigger raises ValueError, not the BrokerError the docstring names (CG L109-121) -> P5-S020;
  AP-04 the straddle test requires sl < LTP < tgt whatever the exit side, so no GTT is placed for a short position
  (CG L253) -> P5-S022, P5-S023;
  AP-05 the placer's own refusals and the helper's ValueError are not classified as LTP-validation errors and lead, on
  the fill path and in the exit retry, to the emergency exit and the hard kill (OP L3345-3357; CG L247-262)
  -> P5-S036, P5-S037, P5-S039;
  AP-06 the CO_PLUS_TGT exit path has no `is_gtt` test (OP L3222-3326), not reached at the committed wiring -> P5-S038;
  AP-07 place_gtt's returned id is not checked; a non-numeric id cannot be persisted, the persist failure is logged
  only, and `exits_verified = 1` is written regardless (CG L134-149, L222-227; broker/zerodha_adapter.py L750;
  OP L2546-2552) -> P5-S025, P5-S026, P5-S028, P5-S029, P5-S040;
  AP-08 the leg update matches on gtt_id only although the docstring says "the existing ACTIVE row" (CG L194-206;
  core/state_store.py L2345-2368) -> P5-S028, P5-S092;
  AP-09 the placer's lock covers the cache only; no lock is shared by the fill path, the exit retry, the monitor and
  the adoption prepass (CG L120-149; CGM L224, L234) -> P5-S031, P5-S095, P5-S106;
  AP-10 OP's `_finalize_cnc_gtt` drops a failure of the verification write with no log, and its docstring's "lands in
  Phase 2" is intent text (OP L2536-2552) -> P5-S040, P5-S041;
  AP-11 the TGT-only retry route has no DELIVERY gate although FEE's comment calls its gate the single one for all
  call sites (FEE L146-150, L213-236; P2-M02) -> P5-S035, P5-S042;
  AP-12 empty broker answers are used as data although the docstrings state the Y4 no-data rule (CGM L24-26,
  L435-440) -> P5-S046, P5-S060;
  AP-13 `held` is the account's quantity of the symbol, not the trade's, and it drives the mismatch rung, the
  re-protect and the recreated quantity (CGM L453-482) -> P5-S048, P5-S049, P5-S075, P5-S086;
  AP-14 every broker GTT status other than "active" and "triggered" is treated as a missing GTT: a recreate with the
  old row marked EXPIRED, or a finalization as "GTT_EXIT" (CGM L500-541, L631) -> P5-S059;
  AP-15 the ladder compares neither the broker GTT's triggers, leg prices or leg quantities nor the trade's status
  with the row (CGM L486-541) -> P5-S050, P5-S051, P5-S101;
  AP-16 an external close with a resting GTT is finalised with exit_reason "GTT_EXIT", after a delete whose outcome is
  not checked (CGM L519-528) -> P5-S056, P5-S062;
  AP-17 the exit price is the last same-symbol, same-side fill of the day's list, else the LTP, else the entry price,
  with no source label and with broker errors swallowed unlogged; the exit time is the pass time (CGM L692-712;
  core/state_store.py L2439-2468) -> P5-S065, P5-S066, P5-S068;
  AP-18 P&L and release use `trades.qty_filled`, not the GTT's or the fired quantity, and a re-protect books and
  releases nothing for a part that filled (CGM L561, L615-621) -> P5-S064, P5-S072;
  AP-19 the close commits the CLOSED gate first and the release, the financials, the publication and the CLEANED
  write afterwards, each separately; no A11 path completes a trade left after the gate; the "Capital released."
  alert is sent whatever happened; with a 0.0 entry price nothing is released and P&L is 0.0 (CGM L552-612)
  -> P5-S063, P5-S067, P5-S069, P5-S070, P5-S071;
  AP-20 the GTT route writes neither closure axis (core/state_store.py L2432-2433, L2461-2464) -> P5-S091;
  AP-21 `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row,
  and the trade leaves the monitor and the reconciler's delivery exclusion with only a CRITICAL alert
  (CGM L631-650) -> P5-S073, P5-S074;
  AP-22 the pre-open drain re-places with the queued quantity and re-reads neither the GTT list nor the holding
  (CGM L675-689) -> P5-S077;
  AP-23 no code clears `needs_review`, while the store's and CGM's texts describe a clear (core/state_store.py L2405;
  CGM L493-494) -> P5-S093, P5-S052;
  AP-24 a quantity mismatch deletes the broker GTT, latches the row and leaves it ACTIVE, so the position has no broker
  GTT and stays excluded from the reconciler's checks (CGM L652-666) -> P5-S086;
  AP-25 no gtt_state UPDATE carries a from-state predicate (core/state_store.py L2345-2421) -> P5-S090, P5-S092;
  AP-26 adoption binds a broker GTT to a trade by symbol only, writes no cache entry and stamps `last_verified_at`
  without a holding comparison (CGM L159-253; core/state_store.py L2338-2342) -> P5-S078, P5-S081;
  AP-27 the M2 soft kill with its CRITICAL alert, and the cap alerts at 45 and 50, repeat on every pass with no latch
  (CGM L134-147, L329-334, L720-728) -> P5-S061, P5-S083, P5-S087;
  AP-28 an exception inside a monitor pass abandons the remaining rows and the sweep, with an ERROR log at the
  reconciler and no alert (CGM L128-150; ORC L438-439, L688-689) -> P5-S045, P5-S110;
  AP-29 the hot cache keeps an entry for a trade closed by any route other than the monitor's GTT exit (CG L91-96;
  CGM L606, L632) -> P5-S030;
  AP-30 intent texts that differ from the code: CG L72 and L111-112 (a telemetry alarm before the flip; CG L9-12 is
  the "Phase 1 scope" text), CG L109-110 (BrokerError
  only), CG L194-195 ("ACTIVE row"), OP L2536-2537 ("Phase 2"), CGM L286-287 (at most one open trade per symbol),
  FEE L146-150 (the single gate), core/state_store.py L2405 and CGM L493-494 (a clear of the latch) -> P5-S003,
  P5-S020, P5-S028, P5-S041, P5-S080, P5-S035, P5-S093.
  (corrected at check: P5 CHECK A, P5-S118)
  Check (P5 CHECK A): CORRECTED — Index entries match their statements, except as follows. AP-01 and AP-30 say CG L9-12 describes a delivery gate. It does not (FACT): CG L9-12 is the "Phase 1 scope" text (one GTT per trade, in-memory map, persistence and the monitor in Phase 2, static SL/TGT). The placer's only texts tied to the flip are CG L72 and L111-112, which describe a telemetry alarm before the flip, not a gate in the placer. P5-S003 words it correctly as intent text. AP-26: the `last_verified_at` stamp is in the INSERT at SS L2338-2342; L2329-2330 is its docstring. AP-05 and AP-12 rest on P5-S039 and P5-S060, whose INTERPRETATIONs are corrected in this table. Other AP citations spot-checked: CGM L24-26, L134-147, L286-287, L329-334, L493-494, L652-666, L720-728; SS L2405, L2430-2434, L2459-2465.
  Draft wording:
  > - P5-S118 FACT (index of points for the AUDIT; each point restates the statements named and adds nothing):
  > AP-01 the placer stores `delivery_enabled` and never reads it, while CG L9-12 and L111-112 describe a gate (CG L76)
  > -> P5-S003;
  > AP-02 the TGT leg's limit offset is the intraday stop-limit offset `capital.sl_limit_offset_pct` (main.py L3030)
  > -> P5-S001, P5-S019;
  > AP-03 no positivity or limit-against-trigger check follows calc_gtt_limit_price, so a SELL leg can be sent at 0.0;
  > a non-positive trigger raises ValueError, not the BrokerError the docstring names (CG L109-121) -> P5-S020;
  > AP-04 the straddle test requires sl < LTP < tgt whatever the exit side, so no GTT is placed for a short position
  > (CG L253) -> P5-S022, P5-S023;
  > AP-05 the placer's own refusals and the helper's ValueError are not classified as LTP-validation errors and lead, on
  > the fill path and in the exit retry, to the emergency exit and the hard kill (OP L3345-3357; CG L247-262)
  > -> P5-S036, P5-S037, P5-S039;
  > AP-06 the CO_PLUS_TGT exit path has no `is_gtt` test (OP L3222-3326), not reached at the committed wiring -> P5-S038;
  > AP-07 place_gtt's returned id is not checked; a non-numeric id cannot be persisted, the persist failure is logged
  > only, and `exits_verified = 1` is written regardless (CG L134-149, L222-227; broker/zerodha_adapter.py L750;
  > OP L2546-2552) -> P5-S025, P5-S026, P5-S028, P5-S029, P5-S040;
  > AP-08 the leg update matches on gtt_id only although the docstring says "the existing ACTIVE row" (CG L194-206;
  > core/state_store.py L2345-2368) -> P5-S028, P5-S092;
  > AP-09 the placer's lock covers the cache only; no lock is shared by the fill path, the exit retry, the monitor and
  > the adoption prepass (CG L120-149; CGM L224, L234) -> P5-S031, P5-S095, P5-S106;
  > AP-10 OP's `_finalize_cnc_gtt` drops a failure of the verification write with no log, and its docstring's "lands in
  > Phase 2" is intent text (OP L2536-2552) -> P5-S040, P5-S041;
  > AP-11 the TGT-only retry route has no DELIVERY gate although FEE's comment calls its gate the single one for all
  > call sites (FEE L146-150, L213-236; P2-M02) -> P5-S035, P5-S042;
  > AP-12 empty broker answers are used as data although the docstrings state the Y4 no-data rule (CGM L24-26,
  > L435-440) -> P5-S046, P5-S060;
  > AP-13 `held` is the account's quantity of the symbol, not the trade's, and it drives the mismatch rung, the
  > re-protect and the recreated quantity (CGM L453-482) -> P5-S048, P5-S049, P5-S075, P5-S086;
  > AP-14 every broker GTT status other than "active" and "triggered" is treated as a missing GTT: a recreate with the
  > old row marked EXPIRED, or a finalization as "GTT_EXIT" (CGM L500-541, L631) -> P5-S059;
  > AP-15 the ladder compares neither the broker GTT's triggers, leg prices or leg quantities nor the trade's status
  > with the row (CGM L486-541) -> P5-S050, P5-S051, P5-S101;
  > AP-16 an external close with a resting GTT is finalised with exit_reason "GTT_EXIT", after a delete whose outcome is
  > not checked (CGM L519-528) -> P5-S056, P5-S062;
  > AP-17 the exit price is the last same-symbol, same-side fill of the day's list, else the LTP, else the entry price,
  > with no source label and with broker errors swallowed unlogged; the exit time is the pass time (CGM L692-712;
  > core/state_store.py L2439-2468) -> P5-S065, P5-S066, P5-S068;
  > AP-18 P&L and release use `trades.qty_filled`, not the GTT's or the fired quantity, and a re-protect books and
  > releases nothing for a part that filled (CGM L561, L615-621) -> P5-S064, P5-S072;
  > AP-19 the close commits the CLOSED gate first and the release, the financials, the publication and the CLEANED
  > write afterwards, each separately; no A11 path completes a trade left after the gate; the "Capital released."
  > alert is sent whatever happened; with a 0.0 entry price nothing is released and P&L is 0.0 (CGM L552-612)
  > -> P5-S063, P5-S067, P5-S069, P5-S070, P5-S071;
  > AP-20 the GTT route writes neither closure axis (core/state_store.py L2432-2433, L2461-2464) -> P5-S091;
  > AP-21 `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row,
  > and the trade leaves the monitor and the reconciler's delivery exclusion with only a CRITICAL alert
  > (CGM L631-650) -> P5-S073, P5-S074;
  > AP-22 the pre-open drain re-places with the queued quantity and re-reads neither the GTT list nor the holding
  > (CGM L675-689) -> P5-S077;
  > AP-23 no code clears `needs_review`, while the store's and CGM's texts describe a clear (core/state_store.py L2405;
  > CGM L493-494) -> P5-S093, P5-S052;
  > AP-24 a quantity mismatch deletes the broker GTT, latches the row and leaves it ACTIVE, so the position has no broker
  > GTT and stays excluded from the reconciler's checks (CGM L652-666) -> P5-S086;
  > AP-25 no gtt_state UPDATE carries a from-state predicate (core/state_store.py L2345-2421) -> P5-S090, P5-S092;
  > AP-26 adoption binds a broker GTT to a trade by symbol only, writes no cache entry and stamps `last_verified_at`
  > without a holding comparison (CGM L159-253; core/state_store.py L2329-2330) -> P5-S078, P5-S081;
  > AP-27 the M2 soft kill with its CRITICAL alert, and the cap alerts at 45 and 50, repeat on every pass with no latch
  > (CGM L134-147, L329-334, L720-728) -> P5-S061, P5-S083, P5-S087;
  > AP-28 an exception inside a monitor pass abandons the remaining rows and the sweep, with an ERROR log at the
  > reconciler and no alert (CGM L128-150; ORC L438-439, L688-689) -> P5-S045, P5-S110;
  > AP-29 the hot cache keeps an entry for a trade closed by any route other than the monitor's GTT exit (CG L91-96;
  > CGM L606, L632) -> P5-S030;
  > AP-30 intent texts that differ from the code: CG L9-12 and L111-112 (a delivery gate), CG L109-110 (BrokerError
  > only), CG L194-195 ("ACTIVE row"), OP L2536-2537 ("Phase 2"), CGM L286-287 (at most one open trade per symbol),
  > FEE L146-150 (the single gate), core/state_store.py L2405 and CGM L493-494 (a clear of the latch) -> P5-S003,
  > P5-S020, P5-S028, P5-S041, P5-S080, P5-S035, P5-S093.

## 14. Boundary pointers met and scope questions

Statements P5-S119 to P5-S123. Pointers only: nothing on the far side of a boundary is studied here, and the scope
questions do not widen the study (BRIEF_COMMON section 3).

### 14.1 Boundary pointers met: other topics
- P5-S119 FACT (other topics met by P5's code, recorded only as the call, its arguments, the contract or value
  consumed and the predicate):
  (a) A01 (main.py wiring): the placer's construction and hydration (main.py L3027-3039), the engine (L3040-3045), the
  market-hours predicate and the monitor (L3107-3121), the reconciler with the monitor (L3124-3139), `mode_label`
  (L2645) and the reconciler's start (L3961) -> P5-S001, P5-S004, P5-S005, P5-S098;
  (b) A02 (keys, defaults, committed values; production UNKNOWN): SYS L155, L157-160, L204-205, L469;
  core/config_loader.py L346, L350, L357-372, L1008, L2037 -> P5-S010, P5-S102;
  (c) A03 (store methods and DDL): core/state_store.py L1432-1466 and L2314-2468; core/schema.sql L1219-1244
  -> P5-S028, P5-S029, P5-S044, P5-S054, P5-S063, P5-S068, P5-S077, P5-S080, P5-S090, P5-S091, P5-S093;
  (d) A04 (the adapter and its helpers): place_gtt and modify_gtt (broker/zerodha_adapter.py L702-801), get_gtts
  (L932-945), delete_gtt (L947-965), get_holdings (L967-1002), get_positions (L1221-1288), `_resolve_tick`
  (L1383-1407), get_quote (L1730-1806), get_trades (L1828-1862); the rate limiter (broker/rate_limiter.py L177-246);
  `round_trip_costs_or_zero` (broker/cost_calculator.py L303-353); the product resolver
  (broker/product_resolver.py) -> P5-S017, P5-S021, P5-S024, P5-S025, P5-S046 to P5-S048, P5-S065, P5-S067, P5-S085;
  (e) A06 (selection of a DELIVERY trade): signals/signal_processor.py L959-963, L1446-1452; strategies/loader.py
  L134-149; strategies/control.py L76-116 -> P5-S009 to P5-S011;
  (f) A09 (helpers at their call sites): orders/price_math.py L27, L30-57, L220-252; `release_used`
  (capital/fund_manager.py L1204-1260); calc_tgt_price upstream (FH-36, cited) -> P5-S017 to P5-S020, P5-S067;
  (g) A10 (files of A10's scope, examined as A11's hand-back): FEE L121-236 (FH-08), OP L2530-2552 (FH-34) and the
  three placement callers (OP L2896-2953, L3190-3326, L3491-3654) -> section 3;
  (h) A12 (the reconciler): the start-up and in-hours calls (ORC L428-451, L633-707), the delivery exclusion (ORC
  L860-883, L975-981), the advisory `_check_cnc_overnight_positions` (ORC L743) and CHECK1's closure axes (ORC L1340)
  -> P5-S007, P5-S008, P5-S042, P5-S074, P5-S091, P5-S098, P5-S100;
  (i) A13 (kill switch): `soft_kill` (capital/kill_switch.py L563-584) at CGM L722-726, and the hard kill reached
  through OP (FH-26) -> P5-S087, P5-S036;
  (j) A14 (notifier): `send` at CGM L746-750 -> P5-S088;
  (k) A15 (dashboard): the read-only query of `needs_review` (ops_dashboard/backend/readers/db_reader.py L972)
  -> P5-S093;
  (l) A19 (scripts): scripts/t2_cnc_gtt_realtest.py L377, L492, L583-592 -> P5-S114 to P5-S116; A12 (scripts):
  scripts/backfill_closure_source_w8.py L246 (index, Appendix A, L309; as P5-S091 reads since the Round 6 record,
  section 4, H5-4) -> P5-S091.
  (corrected at final check: Claude's Round 10 final check record, F-15)
  Check (P5 CHECK A): CONFIRMED — Pointer lines spot-checked: main.py L3107-3121, L3123-3140; ZA L702, L756, L932, L947, L967, L1221, L1383, L1730, L1828; broker/rate_limiter.py L177; broker/cost_calculator.py L303; capital/fund_manager.py L1204; capital/kill_switch.py L563; ops_dashboard/backend/readers/db_reader.py L972; ORC L1340. Precision: (a) and (h) omit the synchronous start-up `reconcile_once` at main.py L3880 (P5-M04); (a) omits the shutdown path main.py L1599-1772 (P5-M05); (a) and (e) omit the readers listed in P5-M01.
  Resolution (Claude's Round 10 final check record, F-15; ChatGPT's Round 9 review, item 2; assembler's note N-09):
  the Round 6 record (section 4, H5-4) corrected P5-S091: scripts/backfill_closure_source_w8.py is A12's (Master
  System Investigation Index, Appendix A, L309, read at final check). Item (l) still listed it under A19 and is
  corrected the same way; scripts/t2_cnc_gtt_realtest.py stays A19's (index, Appendix A, L371). No earlier topic's
  ownership changes: the index already gives both owners.
  Draft wording (item (l)):
  > (l) A19 (scripts): scripts/t2_cnc_gtt_realtest.py L377, L492, L583-592 and scripts/backfill_closure_source_w8.py
  > L246 -> P5-S114 to P5-S116, P5-S091.

### 14.2 Pointers inside A11 (P1 to P4, P6, P7) and the leads named in BRIEF_P5
- P5-S120 FACT (pointers inside A11; each lead was proved again from the code where used):
  (a) P1: the fill path's call of FEE and its hand-back (P1-S060), OP's routing of `is_gtt` (P1-S038), the
  verification row (P1-S102), the thread of the fill path (P1-S023) and the configuration row of `delivery_enabled`
  (P1-S115) -> P5-S014, P5-S032, P5-S036, P5-S040, P5-S042, P5-S105;
  (b) P2: the exit retry and its call of `_finalize_cnc_gtt` (P2-S109, OP L3650-3654), its thread (P2-S094), the
  emergency exit (FH-29), the hard kill (FH-26), the TGT-only route without a DELIVERY gate (P2-M02) and SQ-1; P2
  answers the emergency-exit side of L1-084 -> P5-S035, P5-S037, P5-S039, P5-S105, P5-S121;
  (c) P3: the smart-target side of L1-040 and L1-025; the smart target is registered only for "CO_PLUS_TGT"
  (OP L2204-2205) -> P5-S042;
  (d) P4: the exit-fill path and `close_trade` (FH-30, FH-33), which a GTT trade does not reach; P4 answers first
  L1-052, L1-089, R-41 and R-10 (P4-S095, P4-S184) -> P5-S042, P5-S062, P5-S070;
  (e) P6: the PositionClosed subscribers of the GTT close (orders/shadow_tracker.py L194; orders/slippage_recorder.py
  L114) and the innings side of L1-025 -> P5-S069;
  (f) P7: the races between the paths (P5-S031, P5-S092, P5-S095, section 10), the restart cases (P5-S100) and the
  code-defined states (P5-S094).
  Check (P5 CHECK A): CONFIRMED — OP L3650-3654, L2204-2205; orders/shadow_tracker.py L194; orders/slippage_recorder.py L114. The leads are cited as leads.

### 14.3 Scope questions
- P5-S121 FACT (SQ-1, P5's side): the GTT route writes no SL orders row (P5-S041), but the exit retry's
  diversion to the TGT retry (OP L3536-3542) is taken whenever another writer has put an SL orders row for the
  DELIVERY trade: A12's G5b recovery SL is such a writer (ORC L3159; `insert_order` with leg "SL", ORC L3339-3342;
  called at ORC L1003 and L3583), a trade waiting in the retry queue has no ACTIVE gtt_state row and so is not in the
  delivery exclusion (ORC L865-870, L978-981), and OP L3532-3533's own comment names "a G5b recovery SL placed while
  this retry waited for a tick"; whether G5b fires for such a trade is conditional and A12's (P5-S039); the TGT-only
  route itself (FEE L213-236) has no DELIVERY gate (P2-M02), and FEE's comment calls the DELIVERY gate the single one
  for all call sites (FEE L146-150; P5-S035). Allocation note (P7-S119; ChatGPT's Round 1 review; Round 8 E4
  addendum Rev 1, P-7): the retry-side facts stay in P2, the CO and CNC protective paths in P3 and P5, and A12's
  recovery adoption is a pointer; the route is consolidated in P7-S119. Not a question for Rama (STUDY section 19.3).
  (corrected at check: P5 CHECK A, P5-S121)
  (corrected at E4: Round 6 record, section 2, S039 and S121; section 4, H5-3)
  (corrected at final check: Claude's Round 10 final check record, F-17)
  Check (P5 CHECK A): CORRECTED — The premise "the diversion ... is never taken (P5-S039)" is too strong (see the P5-S039 correction). The diversion at OP L3536-3542 is taken whenever another writer has put an SL orders row for the DELIVERY trade. A12's G5b recovery SL is such a writer (ORC L3159; `insert_order(... leg="SL" ...)` ORC L3327-3342; called at ORC L1003 and L3583). A trade waiting in the retry queue has no ACTIVE gtt_state row, so it is not in the delivery exclusion (ORC L865-870, L978-981). OP L3532-3533's own comment names "a G5b recovery SL placed while this retry waited for a tick". Whether G5b fires for such a trade is conditional and A12's. The question is otherwise well formed, and its second branch is the live one.
  Resolution (Round 6 record, section 2, S039 and S121; section 4, H5-3): UPHELD; SQ-1's premise is corrected (A12's G5b
  may write the SL row; it joins P2's SQ-1 and the A12 handoff); SQ-1 to SQ-3 go to P7 as cross-part items.
  Resolution (Claude's Round 10 final check record, F-17): aligned with P7-S119, the allocation note for this question
  (Round 8 E4 addendum Rev 1, P-7, accepted by ChatGPT in its Round 9 readiness review): the label OPEN QUESTION
  becomes FACT; every fact is unchanged; the question sentence is replaced by the allocation note. Not a new scope
  decision.
  Draft wording:
  > - P5-S121 OPEN QUESTION (SQ-1, P5's side): the GTT route writes no SL orders row (P5-S041), so for a GTT-protected
  > DELIVERY trade the exit retry's diversion to the TGT retry (OP L3532-3542) is never taken (P5-S039); the TGT-only
  > route itself (FEE L213-236) has no DELIVERY gate (P2-M02), and FEE's comment calls the DELIVERY gate the single one
  > for all call sites (FEE L146-150; P5-S035). Is this P5 side enough for SQ-1, or is a DELIVERY trade that holds an
  > SL orders row by another route (one P5 code does not see) to be followed further by P2 or P7?
- P5-S122 OPEN QUESTION (SQ-2, the CO_PLUS_TGT exit path with a GTT result): `_place_co_tgt_exit` has no `is_gtt`
  test and would record a GTT as a TGT orders row "gtt:<id>" (OP L3222-3326); it needs a DELIVERY trade with protocol
  CO_PLUS_TGT, which the committed wiring does not produce (OP L961; P5-S012, P5-S038). Is the recording as FACT and
  INTERPRETATION with condition (c) failed sufficient, or should the plan place a check (A06, A10) of whether any
  documented option can set that protocol for a DELIVERY strategy?
  Check (P5 CHECK A): CONFIRMED — OP L3222-3326 has no `is_gtt` test; FEE L166-172 sets the `gtt:<id>` ids; OP L961 (`self._default_protocol`). Note: under the P5-S038 check, KNOWN DEFECT condition (a) also fails, not only (c).
- P5-S123 OPEN QUESTION (SQ-3, B8's gaps that P5 code does not find): a DELIVERY trade waiting in OP's in-memory
  exit-retry queue when the process stops is found by no P5 code (P5-S100 (e)). A trade whose GTT was placed but
  whose row was not persisted is met by P5 code: the adoption prepass reads the broker's GTT list and binds a row-less
  GTT when exactly one OPEN/PARTIAL DELIVERY trade of the symbol has no ACTIVE row (CGM L159-253; P5-S078; P5-S100
  (b)); when it cannot bind (no candidate, several candidates, or an unreadable payload) it sends a WARNING alert once
  per GTT id per process (CGM L196-221, L304-311); the orphan sweep also logs every row-less active GTT on each pass
  (CGM L339-346, "unknown_gtt_left_alone", log only). The reconciler's advisory `_check_cnc_overnight_positions` (ORC
  L743) reads positions only (ORC L756) and skips symbols of OPEN/PARTIAL trades (ORC L768, L775, L793), so it would
  not flag either case while the trade is OPEN (INTERPRETATION; A12's); its delivery exclusion (ORC L860-883) is
  A12's. Is whether A12's code finds such a position to be examined at A12 at
  the handoff, or consolidated by P7 inside A11?
  (corrected at check: P5 CHECK A, P5-S123)
  Check (P5 CHECK A): CORRECTED — The second case IS met by P5 code. The adoption prepass reads the broker's GTT list and binds a row-less GTT when exactly one OPEN/PARTIAL DELIVERY trade of the symbol has no ACTIVE row (CGM L159-253; P5-S078; the draft's own P5-S100 (b)). When it cannot bind (no candidate, several candidates, or an unreadable payload), it sends a WARNING alert once per GTT id per process (CGM L196-221, L304-311). The orphan sweep also logs every row-less active GTT on each pass (CGM L339-346, "unknown_gtt_left_alone", log only). The first case (the exit-retry queue lost at a stop) is correctly found by no P5 code (P5-S100 (e)). A12 facts for the question: the advisory check reads positions only (ORC L756) and skips symbols of OPEN/PARTIAL trades (ORC L768, L775, L793), so it would not flag either case while the trade is OPEN (INTERPRETATION; A12's).
  Resolution (Round 6 record, section 2, S123; section 4, H5-3): UPHELD; SQ-3 is corrected (the persist-failure case is
  met by the adoption prepass and the sweep's log; the retry-queue case by none) and goes to P7 as a cross-part item.
  Draft wording:
  > - P5-S123 OPEN QUESTION (SQ-3, B8's gaps that P5 code does not find): a DELIVERY trade waiting in OP's in-memory
  > exit-retry queue when the process stops, and a trade whose GTT was placed but whose row was not persisted, are found
  > by no P5 code (P5-S100 (b), (e)); the reconciler's advisory `_check_cnc_overnight_positions` (ORC L743) and its
  > delivery exclusion (ORC L860-883) are A12's. Is whether A12's code finds such a position to be examined at A12 at
  > the handoff, or consolidated by P7 inside A11?
