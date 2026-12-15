# A11 AUDIT — PART AU7 CHECK (LIFECYCLE, CONCURRENCY, RESTART AND BOUNDARY MAP)

- Part: AU7 (Phase 1 topic A11, position management, protection and trade exits); checker of AUDIT Round 8 (run 14 of 16).
- Draft checked: /home/user/a11_audit_fieldwork/AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md,
  SHA-256 at checker start b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d (MATCH with the pinned value).
- Baseline: legacy clone trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read-only, static reading only).
- Project records: algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (read-only).
- Checker start: 15-Dec-2026 17:46 IST.
- Governing briefs: BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md, BRIEF_AU7.md, BRIEF_AU7_CHECK.md (all pinned, MATCH).

## Section A — Record verdicts (LC-01 to LC-24)
STATUS: IN PROGRESS (LC-01 to LC-05 checked; continues at LC-06, draft L703)

Every cited file:line was opened at 970aabf (legacy clone, static reading). "Form note" = a point on citation form
(BRIEF_AU7 section 1) that changes no fact; such notes are collected in Section G, open point 1.

| ID | Verdict | Note (file:line at 970aabf; for CORRECTED the exact change) |
|---|---|---|
| LC-01 | CORRECTED (result unchanged: ISSUE, with a MATCH part; KNOWN DEFECT considered, not given) | Confirmed: OP `_mark_trade_exiting` L3817-3829 (UPDATE without status predicate L3822-3825; WARNING L3826-3829), calls L3894 (already-flat branch) and L3960 (after acceptance, comment L3958-3959); SEM `_mark_exiting` L349-363 (UPDATE L353-356, ERROR and `return False` L358-363); KS L93 `_FLATTEN_LIVE_TRADE_STATUSES = ("OPEN", "PARTIAL", "PENDING_FILL")`, KS `_mark_trade_exiting` L1521-1557 with `AND status IN (...)` at L1540; core/schema.sql L291-299 (trigger on OLD.status CLOSED, CLOSED_MANUAL, FAILED, CANCELLED, GLOB 'REJECTED*'); SYS L634 `structure_exit_enabled: false`; ORC `_check_stuck_exiting` docstring from L1502. KNOWN DEFECT reasoning and "latent"/"not minor" bases hold. Changes: (1) "All three EXITING writers cite one fix (FIX-190)" is wrong: OP cites FIX-190 Bug A (OP L3818, L3958) and KS cites FIX-190 (KS L1522), but SEM's docstring cites no fix; it says "mirror kill_switch.py:956-963" (SEM L350), and the schema comment AU7-IS-004 cites "FIX-179 (v29)" (core/schema.sql L155). (2) Name AU7-IS-003 as a STALE intent source: KS L954-964 at 970aabf is the KS9 persist-first docstring and a store transaction, not an EXITING write; the write it mirrors is now KS L1521-1557 (and the conditional form there postdates the unconditional text SEM copied). (3) Precision: the quoted M-C8 text is KS L1526-1531 (L1532 continues "(every decision is re-derived ...)"). |
| LC-02 | CORRECTED (precision only; result unchanged: ISSUE, with MATCH parts; runtime UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given) | Confirmed: OP L1771-1772 (AU7-IS-006), L3045-3046 (AU7-IS-007), L444-449 (AU7-IS-008); locks OP L647, L651, TRM L98, CG L85, CGM L105, STM L123 (RLock) and L142; OM `close_trade` predicate `AND status IN ('OPEN', 'PARTIAL', 'EXITING')` L661; OP ValueError -> WARNING "exit_fill_already_closed" and `return` L2379-2385; SS `mark_trade_closed_gtt` predicate L2433; `git grep` (D-07) of "EXITING" in OP: L3818, L3824, L3828, L3958 only (no reader); fill map L3049-3050 before `track` L3059. Change: "The OCO cancel skips every leg other than SL and TGT (OP L4524-4526)" is exact only for non-CO trades: OP L4520-4523 cancel the ENTRY row of a CO_PLUS_TGT trade with variety 'co' even when COMPLETE, and the terminal-row skip (L4527-4528) applies only in the SL/TGT branch. For the reached LIMIT_TRIPLE path the statement (EOD leg skipped) holds. |
| LC-03 | CONFIRMED | OP L2896-2898 (`place_deferred_exits`), insert L3025, fill map L3049-3050, `track` L3059; TGT retry `place_deferred_tgt_only` L2736, insert L2769, fill map L2785-2786; exit retry L3574-3575, insert L3691; emergency `place_order` L3929, resolver and insert L3964-3965 (inside the try at L3963); CG `modify_gtt` L134 / `place_gtt` L137, cache L140-141, comment L143-144 (AU7-IS-009 quoted exactly), persist L145. KNOWN DEFECT ((a) fails for the stop case; (b) not reached) and "not minor" bases hold. "Depends on: P7-S130" for the GTT-route MATCH part only is an audit-of-facts mark in the same sense as AU5's GT-47 and GT-04 marks, which the AU5 check confirmed as marks (AU5 check F.6); see Section G point 12. Form note: FP-05 and FP-06 are CORRECTED by the AU1 check (line references, a second exception class, added intent sources) but are cited without "as corrected"; nothing LC-03 relies on changes. |
| LC-04 | CORRECTED (form only; result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Confirmed: main.py L1627 (AU7-IS-010), L3958 signal handlers, L3960-3961, L3976-3977 (no try; body-level statements of `_main_locked`); main.py L2187-2190 (try/finally releasing the instance lock only); `__main__` L4285-4293 (CRITICAL, `sys.exit(1)`/`sys.exit(2)`); main.py L2979 `enabled=True`; STM `start()` L161-173 (AU7-IS-011 at L163-164; `get_all_smart_tgt_states()` L173, no try) and casts from L186; TRM `start()` L102-112 (daemon thread "tgt-retry-manager", L110). The INTERPRETATION that the started workers end with the interpreter is supported: MON L508-511, ORC L446-449, signal_processor L314-317, entry_gate L167-170, clock_skew_probe L78-81, token_monitor L103-106 all start `daemon=True` threads; no `atexit` hook in main.py (git grep, D-07). Change: the KNOWN DEFECT consideration omits condition (b); add "(b) not reached ((a) fails)". |
| LC-05 | CORRECTED (result unchanged: ISSUE; protection of the position UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given) | Confirmed: core/state_store.py L1050-1054 (AU7-IS-012) and the WHERE clause L1074-1075 (no leg term); MON `rehydrate_from_store` L386-460 (AU7-IS-013 L388-396; no leg filter in the loop L419-460); main.py L3952, L3955, L1765-1770 (entry cancel at shutdown); OP `_on_order_filled` L1774-1786 (`get` L1775-1776; silent `return` L1778-1780, comment L1779); FH-37 leg filter OP L818-820 and docstring L790-794 (cited only). Changes: (1) Basis of the ISSUE: AU7-IS-012 states the purpose of the exit-leg columns and is not an intent source for an ENTRY fill; the record's own KNOWN DEFECT lines say no source states that OP handles a post-restart ENTRY fill and that FH-37's text agrees with the skip. "Intended against actual" as the primary category is therefore not supported. The ISSUE stands on (i) a weakness the code itself demonstrates (OP's own ENTRY fill is discarded with no log at any level, under a comment, L1779, that describes another case) and (ii) a conflict between sources that the code resolves one way: OP's failure-policy text "position is live with NO SL. This is a capital-protection breach" (OP L2852-2853) against FH-37's deliberate ENTRY skip (OP L790-794); primary category failure handling / weakness. (2) Severity: "latent" is supported only for the failed-cancel branch (a broker answer other than the established one); a stop that skips `_shutdown` (for example LC-04's route, or a kill signal outside SIGINT/SIGTERM) needs no non-committed input, configuration, switch, wiring or server answer, so "latent" does not apply to that branch; "not minor" stands. (3) Overlap: the static finding is the same as proposed FP-41 (AU1 check; unresolved; AU1 check L227, basis OP L2852-2853); LC-05 cross-references it and establishes its own facts from the code (open point 3), but if Claude adopts FP-41 the two count one finding twice: scope note H-1. |

## Section B — Disposition verdicts (every slice line), then the E-ID and FH outcome check
STATUS: IN PROGRESS

## Section C — Proposed new records and missed items
STATUS: IN PROGRESS

## Section D — Intent-source re-search (level 2)
STATUS: IN PROGRESS

## Section E — Inherited and added-side items check
STATUS: IN PROGRESS

## Section F — The writer's sections 5 to 12, item by item; recomputed totals
STATUS: IN PROGRESS

## Section G — Open points of BRIEF_AU7_CHECK section 2
STATUS: IN PROGRESS

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: IN PROGRESS

## Section I — Records observations (not counted; nothing changed)
STATUS: IN PROGRESS
