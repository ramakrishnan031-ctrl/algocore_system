# A11 P2 CHECK - PROTECTION FAILURE, RETRIES AND EMERGENCY EXIT

- Draft checked: /home/user/a11_fieldwork/P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md (P2-S001 to P2-S210)
- Draft SHA-256 at the start: 9bdb348787715c30687aaa1c1efa75c1ed2cebfcf605116141e8b37bc5715393 (MATCH with briefs/BRIEF_P2_CHECK.md)
- Ledger used: inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, SHA-256 d24dceb69e153c580170ecd48fe1c2de38d8b7018cf91f97288daecb8e9b0cba
- Checker start: 11-Dec-2026 13:39 IST
- Baselines: legacy clone 970aabf3c78d777d9d34549e021f7c8e756c7bdb (paths below are relative to it); algocore_system main 1c164c94082b37d2eb473807416bcba953c5b878
- Abbreviations: OP orders/order_placer.py; OM orders/order_manager.py; FEE orders/full_entry_engine.py; LIM orders/order_protocol_limit.py; TRM orders/tgt_retry_manager.py; ZA broker/zerodha_adapter.py

## A. Verdict table

STATUS: IN PROGRESS (continues at P2-S026)

Verdicts: CONFIRMED / CORRECTED (correct fact, label and file:line given) / NOT SUPPORTED / OUT OF SCOPE. Each cited
line was opened at the baseline. "Note" on a CONFIRMED row records a line precision that does not change the fact.

| Statement | Verdict | Note |
|---|---|---|
| P2-S001 | CONFIRMED | TRM L50-394, L53-69: class, keyword-only signature and defaults as stated. |
| P2-S002 | CONFIRMED | TRM L78-83, L90-91, L96-98; L76 handle() only creates or returns an in-memory counter under a module lock (core/effect_telemetry.py L102-114); no store, broker or network call in L70-98. |
| P2-S003 | CONFIRMED | main.py L2193, L3143-3155; L2233, L2243, L2628, L3061; the three omitted parameters keep TRM L66-68. |
| P2-S004 | CONFIRMED | main.py L2241, L2645 (the constructor at L3154 runs after the refresh); self._mode only in TRM L153, L206, L338, L368; docstring L31-32. |
| P2-S005 | CONFIRMED | main.py L3974-3977; L1599, L1613, L1756-1760 (inside `if tgt_retry_manager is not None`); L4252-4277 with L4265; L4074-4082 with L4080. |
| P2-S006 | CONFIRMED | TRM L103-120. |
| P2-S007 | CONFIRMED | TRM L129-138; `except Exception` only (L134). |
| P2-S008 | CONFIRMED | TRM L122-127. |
| P2-S009 | CONFIRMED | INTERPRETATION is the right label. Precision: the stop event is not tested inside a cycle (TRM L301-322), so the thread finishes every remaining candidate of that cycle before the loop test at L131. |
| P2-S010 | CONFIRMED | TRM L260-267; git grep (non-test .py, D-07 exclusions): the only `.run_once(` call on this class is TRM L133 (regime/runner.py L82 is another class's own method). |
| P2-S011 | CONFIRMED | TRM L273-278. |
| P2-S012 | CONFIRMED | KS L510-526 (L519-522); A13 contract cited at the call only. |
| P2-S013 | CONFIRMED | TRM L29-30 against KS L515; INTERPRETATION correct; no classification made. |
| P2-S014 | CONFIRMED | TRM L282, L287-290, L41-45; core/time_authority.py L58-59, L94-99. |
| P2-S015 | CONFIRMED | MW L263-266, L25-26. now.time() is naive but its wall clock is IST. |
| P2-S016 | CONFIRMED | MW L132-141, L93-106, L75-91; main.py L2317-2329. Note: the special-session lookup is the call at MW L140 (L139 is `t = now.time()`); the helper L75-91 cited beside it holds the logic. |
| P2-S017 | CONFIRMED | (a) to (d) hold from TRM L287-290 and MW L132-141, L263-266; SYS L103-104; CL L92-93. Note: the commented example spans SYS L116-122 (the key at L117 carries no value). |
| P2-S018 | CONFIRMED | TRM L287-293, L136-138. |
| P2-S019 | CONFIRMED | INTERPRETATION; TRM L248-258, L306; SS L1695-1696 (the flag must also still be set). Runtime part correctly UNKNOWN. |
| P2-S020 | CONFIRMED | grep: OP's only MarketWindows use is L1076-1077 (is_past_eod_entry_cutoff(now_ist())) in A10's place path; none in LIM or FEE. |
| P2-S021 | CONFIRMED | SS L1687-1699. |
| P2-S022 | CONFIRMED | TRM L292-299, L136-137, L160-162, L222-231. The ERROR log carries the error text only (no traceback). |
| P2-S023 | CONFIRMED | TRM L301-306, L282. |
| P2-S024 | CONFIRMED | SS L1639-1656; OP L2614-2629 (mark at L2620, WARNING L2625-2629); ORC L4458-4463 (call L4461). git grep: these two are the only non-test callers. TRM writes only L330, L348, L356, L358. |
| P2-S025 | CONFIRMED | TRM L244-258; L257 is outside the try (L253-256). |

## B. MISSED items

STATUS: IN PROGRESS

## C. Inherited items and M1 records

STATUS: IN PROGRESS

## D. Writer's open points

STATUS: IN PROGRESS

## E. Summary counts

STATUS: IN PROGRESS
