# A11 AUDIT — PART AU4 CHECK (structure exits, exit fills and position close)

- Part: AU4 (STUDY part P4, STUDY section 6). Check: Round 4 (AUDIT run 8 of 16), AU4 checker (fresh, read-only).
- Draft checked: /home/user/a11_audit_fieldwork/AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md,
  SHA-256 at the checker's start 3997fead5afecfbedf4a317480a99d8fa23a0b8b9ceacc16aed4c7218d783ea4 (MATCH with the pin).
- Legacy baseline: trading-system-prod-snapshot 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf), read-only.
- Project records: algocore_system main 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631), read-only.
- Started: 14-Dec-2026 15:44 IST. Briefs: BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md, BRIEF_AU4.md, BRIEF_AU4_CHECK.md.
- Slice: inputs/allocation/AU4_ALLOCATION.txt (125 lines: A 44, B 36, C 0, D 1, E 19, F 8, G 15, H 2).

## Section A — Record verdicts (one row per record, XF-01 onward)
STATUS: IN PROGRESS (continues at XF-06)

Method: every cited file:line of each record was opened at 970aabf in the read-only legacy clone (static reading:
sed/awk/grep/git grep with the four D-07 exclusions; nothing run). Abbreviations as the draft's 1.1 (SEM, OP, OM, MON,
ZA, EV, SS, PM, CL, SYS, ORC, KS, CS). "Facts re-proved" lists the lines this checker opened. Intent sources the writer
missed are listed in section D (AU4C-IS-nnn) with the records they affect; a record whose own content is right keeps
CONFIRMED even where section D adds a source.

| ID | Verdict | Note (file:line at 970aabf; for CORRECTED the exact change) |
|---|---|---|
| XF-01 | CONFIRMED | Facts re-proved: main.py L3807 `if _struct_exit_on:`, L3812 try, L3813 import, L3816 `zone_warmer.start()`, L3817-3831 constructor, L3832 `start()`, L3833-3834 INFO, L3835-3837 except/None; SEM L148 `_running = True`, L150 register, L151 `_subscribed = True`, L152-161 INFO; main.py L1737-1741 (stop only when not None); core/logger.py L266-274 (`logging.getLogger`). KNOWN DEFECT (a) holds, (b) holds, (c) fails (switch false at SYS L634; no raise after SEM L150 evident): not given, as recorded. "latent" basis stated (switch + a raise); "not minor" basis (awareness, shutdown) consistent with BRIEF_AUDIT_COMMON 5. Owner A01/A11 right; Depends on none right. |
| XF-02 | CONFIRMED | Facts re-proved: core/effect_telemetry.py L248-256 (expected-absent branch: MISMATCH(iii) only `if name in constructed`, L250-253; else "NEVER-CONSTRUCTED [expected]", L255); config/expected_managers.yaml L9, L18-19, L343-346 (stale "yaml:532", "main.py:3296", "main.py:3292"; actual SYS L634, main.py L3817, L3813); no `register_constructed("structure_exit_manager")` anywhere (main.py calls at L855, L3524, L3563, L3683, L3733, L3778, L3916, L4223-4242 only). KNOWN DEFECT (c) fails (switch): not given. Section D adds AU4C-IS-001 (core/effect_telemetry.py L13-14: a new manager ctor "REQUIRES a registry entry in the SAME diff, plus a handle()/register_constructed() call"), which states the registration call this record finds missing and strengthens its intent basis; no field changes. |
| XF-03 | CONFIRMED | Facts re-proved: SEM L192, L317-322 (abort on a failed mark), L351-356 (UPDATE with no status predicate); core/schema.sql L291-300 (trigger fires only on terminal OLD.status); KS L1521-1546 (`_mark_trade_exiting`, conditional `AND status IN (...)`, `_FLATTEN_LIVE_TRADE_STATUSES = ("OPEN", "PARTIAL", "PENDING_FILL")` at KS L93); SEM reads no kill-switch/session/square-off state (`_now_fn` only at L667-672). SS L1207-1250 confirms the selection is OPEN/PARTIAL with qty_filled > 0 and ENTRY product MIS/CO, so the race window is between the read (L192/L238) and the mark (L317), as recorded. "(a) fails (no mechanism)" for the missing guards is tenable (open point 2, section G). Quotes AU4-IS-007/014/016/038 verified (SEM L36-38, L315-316, L350; KS L1526-1530). |
| XF-04 | CONFIRMED | Facts re-proved: SEM L369-374 (SELECT excludes CANCELLED/FAILED/EXPIRED/COMPLETE), L389 (result discarded), L390-395 (except skips the write), L396-402 (UPDATE with no status predicate), L403-404 (`pass  # broker cancel is what matters; reconciler finalizes DB`); ZA L1027-1029 (contract text), L1060-1074 (Kite exception → `CancelResult(success=False)`); KS L1634 (result also discarded), L1642-1654 (conditional write). KNOWN DEFECT (a) holds, (b) holds (Live branch: a Kite refusal is always a success=False result and is always written CANCELLED), (c) fails (switch), (d) holds: not given, as recorded. Severity basis right (protective orders, stored status, detection of an unprotected position: not minor). |
| XF-05 | CONFIRMED | Facts re-proved: SEM L420-426 (skip when 0), L428-432, L620-632 (None only on an exception; `positions or []`; `return 0` when no MIS row); ZA L1266-1288 (L1277 non-dict → `[]`; L1287 zero-quantity rows dropped); ORC L1524 (timeout default 30), L1540-1545 (flat → `_check1_manual_close`, held → `_resume_exiting_to_open`); SYS L474 (30, FACT about the file). KNOWN DEFECT (b) holds only for the non-dict form; (c) "not established" for the server answer and fails for the wiring: not given, as recorded. AU4-IS-024, AU4-IS-018, AU4-IS-080 quotes verified (SEM L621-623, L413-418; tests/unit/test_structure_exit_manager.py L389-390). |

## Section B — Disposition verdicts (one row per slice line), then the E-ID and FH outcome check
STATUS: IN PROGRESS

## Section C — Proposed new records (full form) and missed items
STATUS: IN PROGRESS

## Section D — Intent-source re-search (one row per Document 04 section 5.1 family), added sources, corrections
STATUS: IN PROGRESS

## Section E — Inherited and added-side items check (one row each)
STATUS: IN PROGRESS

## Section F — The writer's sections 5 to 12, item by item; recomputed totals
STATUS: IN PROGRESS

## Section G — Open points of BRIEF_AU4_CHECK (one verdict each)
STATUS: IN PROGRESS

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: IN PROGRESS

## Section I — Records observations (not counted; nothing changed)
STATUS: IN PROGRESS
