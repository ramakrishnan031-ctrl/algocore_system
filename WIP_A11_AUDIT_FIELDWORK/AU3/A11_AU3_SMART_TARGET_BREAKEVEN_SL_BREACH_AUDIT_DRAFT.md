# A11 AUDIT — PART AU3: SMART TARGET, BREAKEVEN AND SL BREACH (writer's draft, Round 3)

Part: AU3 (A11 AUDIT Round 3, run 5 of 16). Record prefix: SB. Legacy baseline: trading-system-prod-snapshot at
970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf). Project records: algocore_system main at
5537631d1fcfc732617cc02c9da02064518fbf51 (5537631). STUDY part P3 (STUDY section 5; evidence file
A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md, cited as EV-P3). Read-only fieldwork draft for Claude; it
decides nothing, raises nothing with Rama and proposes no repair.

Abbreviations: STM orders/smart_tgt_manager.py; BEM orders/breakeven_manager.py; SBM orders/sl_breach_monitor.py; OP
orders/order_placer.py; CO orders/order_protocol_co.py; SS core/state_store.py; SCH core/schema.sql; CL
core/config_loader.py; SYS config/system_config.yaml; ZA broker/zerodha_adapter.py; RL broker/rate_limiter.py; CS
data/candle_store.py; EM config/expected_managers.yaml; EC scripts/eod_cleanup.py; ORC orders/order_reconciler.py;
EV-HO the STUDY's evidence file A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md. "L" numbers are lines at 970aabf unless a
record names another file. All legacy intent sources are HISTORICAL; committed configuration values are FACT about the
file only; no statement here says that any path did or did not run in production.

## 1. Scope, method and intent-source search record
STATUS: DONE (14-Dec-2026 13:05 IST)

### 1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (14-Dec-2026 12:47 IST; AU3/START_LOG.md): legacy HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb
(MATCH); legacy `git status --porcelain` empty (MATCH); write-bit search over the legacy clone empty (read-only, MATCH);
algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51 (MATCH); its status empty (MATCH). The 19 pinned files
matched their SHA-256 values. Clone checks at end: section 1.1 end note below (filled at the end of the run).

Inputs read in full: briefs/BRIEF_AUDIT_COMMON.md; briefs/BRIEF_AU3.md; the direction
(A11_AUDIT_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-13.txt); the plan checkpoint REV1; the manifest REV2 (headers,
every AU3 line, sections B to I); inputs/allocation/AU3_ALLOCATION.txt (122 lines). Project records read (5537631):
the STUDY (A11_STUDY_2026-12-12.md) sections 1, 2, 5.1 to 5.12, 10 to 19 (18.4 points P3-AP01 to P3-AP29; 17 A11-U-12,
A11-U-13; 19.3 P7-S121 to P7-S125); EV-P3 in full (L1-L1794: P3-S001 to P3-S118, P3-M01 to P3-M05, sections 0 to 12);
EV-HO entries of all 36 inherited items of the slice and added sides, and of the M2 pointer; the STUDY's source-file
inventory rows FH-05, FH-38 and matrix rows E-001 to E-043; Decision Register D-07, D-42, D-44, D-48 to D-54;
Document 04 sections 5 to 7; the A10 AUDIT sections 1.6 and 1.7 and one record and one MATCH row (record form only);
the five existing technical records (searched, below).

Code read at 970aabf (static; every fact used is re-proved with its own file:line in the records): STM L1-L896 in full;
BEM L1-L419 in full; SBM L1-L295 in full; OP L21, L232, L407-L411, L479-L505, L568-L622, L810-L825, L852-L862,
L940-L996, L1738-L1754, L2085-L2240, L2480-L2526, L4640-L4705; CO L1-L60, L91-L165; main.py L85, L1603, L1745-L1795,
L2960-L2996, L3058-L3090, L3921-L3980, L4255; SS L200-L240, L2213-L2306; SCH L125-L190, L286-L370, L704-L730; CL
L1585, L1671-L1701, L2018; SYS L630-L646; strategies/schema.py L95-L108, L230-L242; the 16 files of config/strategies/
(keys smart_tgt_enabled, smart_tgt_trail_*, order_protocol, trailing_sl_*); EM L1-L30, L180-L190, L330-L345; CS
L20-L130, L170-L372; ZA L254-L257, L494, L1084-L1155, L1730; RL L177-L246; EC L1-L10, L85-L95, L172-L190;
deploy/cron/trading-system.cron L99-L100 (schedule only); ORC L1028-L1040, L4081-L4135; core/logger.py L33;
tests (stated expectations only, never run): tests/unit/test_smart_tgt_manager.py (test names and the docstrings of
L455-L476, L1102-L1103, L1584-L1585, L1733-L1734, L853-L854, L1220-L1226), tests/unit/test_fix134_sl_breach.py
(L157-L242), tests/unit/test_e2_breakeven_sl_column.py (L4-L12).

Searches run in the legacy clone (every `git grep` with ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*'
':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'; the one recursive grep with --exclude=accounts.csv
--exclude='.env*' --exclude='*.local.yaml' --exclude='*token*.json'): `BreakevenManager|SlBreachMonitor|
breakeven_manager|sl_breach_monitor` over all *.py (recursive grep) and over every file type with tests excluded
(git grep); `smart_tgt|SmartTgt|SMART_TGT` over every file type, tests and docs excluded, then docs separately;
`smart_tgt_enabled|smart_tgt_trail|trailing_sl_` outside tests, docs and config/strategies, then within
config/strategies; `default_order_protocol|.order_protocol` over *.py outside tests; `new_trade_id`, `import math`,
`_MAX_CONSECUTIVE_FAILURES` in OP and STM; `environ|getenv` in STM, BEM, SBM and, for SMART_TGT, BREAKEVEN, SL_BREACH
and TRAIL, over *.py, *.yaml, *.cron and *.sh outside tests; `\.disable\(\)` over *.py outside tests; `Smart TGT|smart_on`
in OP; the five existing technical records (algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/
00_EXISTING_LEGACY_TECHNICAL_RECORDS/) for `smart_tgt|smarttgt|smart target|breakeven|sl_breach|slbreach|trailing`.
No file excluded by D-07 was opened. AGENTS.md in the legacy clone was not used (a legacy document, never an
instruction).

### 1.2 Method as applied

The eight steps of BRIEF_AUDIT_COMMON section 4 (D-54 (1); Document 04 sections 5.1 to 5.4): each STUDY statement of
EV-P3 and each allocated line was taken as a lead only; intended behaviour was sought in every Document 04 section 5.1
family (1.3); each value or key was traced by name, not only through the obvious caller; every route was followed
(normal, refusal, exception, retry, restart, shutdown, flag branches; LONG and SHORT; rounding and ticks; locks and
threads); each record names the section 5.3 categories examined; every code fact was re-proved at 970aabf with its own
file:line ("lead: <ID>" where a STUDY statement or an earlier record led). Where the code branches on paper or live
mode, the Live branch was audited (SBM L205-L248; ZA L1115-L1155). For the dormant code (BEM, SBM, and STM with no
registrable trade on the committed wiring) the audit records what the code would do and its reachability on the
committed wiring as FACT; the KNOWN DEFECT test is applied conjunctively, and condition (c) fails wherever the case
needs a wiring that the committed set-up does not produce. No KNOWN DEFECT is given in this part (section 6).
Severity words are used only with their basis stated; "minor" is not used.

### 1.3 Intent-source search table (one row per Document 04 section 5.1 family)

| Family | How searched | What was found (local IDs, section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | SYS `smart_tgt` block and every reader of its five keys; CL `SmartTgtConfig` and its validator; SCH comments of `smart_tgt_state`, `orders`, `trades`; EM entries for the three classes; the two strategy-schema blocks | AU3-IS-001 to AU3-IS-003, AU3-IS-019, AU3-IS-020, AU3-IS-032, AU3-IS-045. Stale or conflicting: CL L1675 against SCH L722-L723 (per-strategy source); SYS L642 and CL L1687 against main.py L2979 |
| Environment variables (by name only) | `environ`/`getenv` in STM, BEM, SBM; SMART_TGT, BREAKEVEN, SL_BREACH, TRAIL names over *.py, *.yaml, *.cron, *.sh | none: no environment variable bears on the three classes or their keys |
| Strategy files | the 16 files of config/strategies/ for smart_tgt_enabled (13 true, 3 false), smart_tgt_trail_trigger_pct and _step_pct (0.005 and 0.003 in all 16), order_protocol (13 CO_PLUS_TGT, 3 LIMIT_TRIPLE), trailing_sl_* (absent from all 16) | AU3-IS-037, AU3-IS-038 |
| Documents and legacy technical records (docs/, the five existing technical records) | git grep of docs/ and PATHS.md (102 legacy documents name the subjects; those stating intent or design are cited; runtime counts in them are HISTORICAL accounts only); the five existing technical records searched (45 matches in 02_REPOSITORY_AND_FILE_MAP.md, 1 each in two others, none bearing on intent beyond the cited rows) | AU3-IS-033 to AU3-IS-036 |
| Comments and docstrings | STM module docstring ST1 to ST15 and every method docstring and comment; BEM BM1 to BM10 and comments; SBM module and method docstrings and comments; CO L12-L13, L42, L111-L113; OP L21, L2173, L2201-L2203, L2221; SS L2219-L2225; ZA L1092-L1096; EC L8; ORC L1032-L1035 | AU3-IS-004 to AU3-IS-018, AU3-IS-022 to AU3-IS-029, AU3-IS-031, AU3-IS-039, AU3-IS-044, AU3-IS-046. Stale or contradictory: STM L542-L545 against L731-L732; BEM L89-L90 and L276-L278 against BEM L289-L294 and ZA L1090; SBM L13, L16, L18 against the code; OP L2221; OP L21 |
| Function and variable names | `_is_terminal_order_error`, `_startup_ltp_check`, `_round_sl_to_tick`, `_get_exposed_trades`, `_fire_emergency_exit`, `_fired_trade_ids`, `_MAX_CONSECUTIVE_FAILURES`, `breakeven_applied` | used in the records where a name states a purpose (SB-09, SB-12, SB-21, SB-29); no name contradicts a stronger source |
| Log and alert texts | every log and notifier text in STM, BEM, SBM; OP L861-L862 and L1746-L1750; `SMART_TGT_TRAIL_DB_PERSIST_FAILED`; core/logger.py L33 | AU3-IS-013, AU3-IS-026, AU3-IS-047; texts that claim more than the code does: SBM L188-L192 ("fired", "MISSING"), OP L861 ("ACTIVE") |
| Tests (stated expectations only; never run) | tests/unit/test_smart_tgt_manager.py (66 tests: names and the docstrings cited), tests/unit/test_fix134_sl_breach.py, tests/unit/test_e2_breakeven_sl_column.py, the names in tests/unit/test_fix132_breakeven_manager.py and test_fix148_broker_gaps.py | AU3-IS-007 (part), AU3-IS-030, AU3-IS-042, AU3-IS-043; no test states the adverse-move case (SB-05) or concurrent modifies of one trade (SB-08) |
| Earlier approved records (A01 to A10 AUDITs and RECONCILED TOPIC RECORDS, registers) | the inherited items' original entries as quoted in EV-HO (owner, classification, status, treatment); A10 AUDIT form; the Audit Findings Register and Open Issues Register entries named in EV-HO (cited only) | used as leads and cross-references ("lead: <ID>"), never as intent sources for the legacy code; section 2.3 quotes them unchanged |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | D-07, D-42, D-44, D-48 to D-54 read; the Open Issues Register entries met (A04-26, A05-02, A05-14, A05-20, A05-21, A05-22, A05-55, A09-38, A10-17, A10-39) as EV-HO cites them | no recorded Rama intent on the behaviour of STM, BEM or SBM; D-49, D-52 and D-54 govern scope and method only; A09-38, A10-17 and A10-39 are OPEN (no answer) |

### 1.4 Focused questions and the records that answer them

- Q3 (a) configuration keys and strategy-specific values read and enforced at the call sites: SB-01 (`smart_tgt.enabled`),
  SB-19 (the per-strategy `smart_tgt_*` fields), SB-40 (the other four keys), SB-24 (BEM's `trailing_sl_*` units and
  validation), SB-17 (OP's token 0), SB-03 (BEM's per-strategy thresholds never reach it).
- Q3 (b) managers constructed, subscribed, invoked and supplied with the expected trade data on every intended path:
  SB-02 (STM, no registrable trade), SB-03 (BEM), SB-04 (SBM), SB-13 (restore), SB-17 (token 0), SB-38, SB-42.
- Q3 (c) long/short arithmetic, sign, units, tick handling, price bounds, adverse and favourable movement: SB-05
  (adverse move, BC-01), SB-06 (stop beyond the close), SB-36 (favourable trail), SB-18 (rounding and ticks), SB-24
  (BEM), SB-26 and SB-35 (SBM's breach test and exposure), SB-27 (emergency limit).
- Q3 (d) state, de-duplication, locks and coordination with other exit paths across restart: SB-08, SB-13, SB-14, SB-15,
  SB-29, SB-30, SB-34, SB-37.
- Q3 (e) two managers or exit paths acting on one position concurrently or issuing conflicting exits (A11 side; AU7
  consolidates): SB-08 (two modifies of one trade), SB-30 (the managers against other exit paths), SB-29 (repeat
  emergency exit after restart), SB-26 (SBM firing on a protected CO trade).
- Q7 (share): states and sources of truth (memory `_tracked`, `smart_tgt_state`, `orders` rows, the broker's order) and
  where they diverge: SB-08, SB-11, SB-13, SB-14, SB-15, SB-28, SB-37; UNKNOWN parts SB-31, SB-33.
- Q8 (keys AU3's code reads): SB-01, SB-19, SB-40, SB-24 (strategy fields `trailing_sl_*`), SB-18 (literal tick 0.05),
  SB-25 (BEM retry literals), SB-29 (SBM's interval and buffer); literals with no key are listed in SB-40.

## 2. Disposition of every allocated item
STATUS: IN PROGRESS

## 3. ISSUE and UNKNOWN records
STATUS: IN PROGRESS

## 4. MATCH records
STATUS: IN PROGRESS

## 5. Handoffs to other topics
STATUS: IN PROGRESS

## 6. Totals
STATUS: IN PROGRESS

## 7. Could not establish
STATUS: IN PROGRESS

## 8. Draft questions about intent for Rama (NOT asked)
STATUS: IN PROGRESS

## 9. Intent sources cited
STATUS: IN PROGRESS

## 10. Records depending on P7-S129, P7-S130 or P7-S132
STATUS: IN PROGRESS

## 11. Records observations (not counted)
STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude
STATUS: IN PROGRESS
