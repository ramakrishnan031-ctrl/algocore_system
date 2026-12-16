## 7. Part AU3 — Smart target, breakeven and SL breach

Made by script from the AU3 writer's draft (SHA-256 c116205c487e7e541d4a4763a157f48ddf057ab7a5df0e6f1e8b51fb372f461f) and its check (SHA-256 0c500371ac34dd2ede242e4d648d4e577cdd84803032a876a4a4a7490c076bb7), with the consolidated resolution applied: 87 operations (AU3-OP-001 onward, ASSEMBLY_OPERATIONS.jsonl), the local intent-source IDs mapped to IS numbers (intent-sources file, section 6), the draft's sections 1 to 9 kept and their headings renumbered (draft section k is section 7.k). The draft's sections 10 to 12 feed sections 12, 13.2 and 15.1.

### 7.1 Scope, method and intent-source search record
STATUS: DONE (14-Dec-2026 13:05 IST)

#### 7.1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (14-Dec-2026 12:47 IST; the part's start log): legacy HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb
(MATCH); legacy `git status --short` empty (MATCH); write-bit search over the legacy clone empty (read-only, MATCH);
algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51 (MATCH); its status empty (MATCH). The 19 pinned files
matched their SHA-256 values. Clone checks at end (14-Dec-2026 13:39 IST; the part's start log): legacy HEAD
970aabf3c78d777d9d34549e021f7c8e756c7bdb (MATCH); legacy `git status --short` empty (MATCH); write-bit search over the
legacy clone empty (read-only, MATCH); algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51 (MATCH); its
status empty (MATCH). The tool pins (tools/backup_wip_audit.sh, tools/scan_identifiers.py) matched at start, at the two
resumes after a context summary (12:54 and 13:23 IST) and again at the end (13:40 IST).

Inputs read in full: the common brief; the writer's brief; the direction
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

#### 7.1.2 Method as applied

The eight steps of the common brief section 4 (D-54 (1); Document 04 sections 5.1 to 5.4): each STUDY statement of
EV-P3 and each allocated line was taken as a lead only; intended behaviour was sought in every Document 04 section 5.1
family (1.3); each value or key was traced by name, not only through the obvious caller; every route was followed
(normal, refusal, exception, retry, restart, shutdown, flag branches; LONG and SHORT; rounding and ticks; locks and
threads); each record names the section 5.3 categories examined; every code fact was re-proved at 970aabf with its own
file:line ("lead: <ID>" where a STUDY statement or an earlier record led). Where the code branches on paper or live
mode, the Live branch was audited (SBM L205-L248; ZA L1115-L1155). For the dormant code (BEM, SBM, and STM with no
registrable trade on the committed wiring) the audit records what the code would do and its reachability on the
committed wiring as FACT; the KNOWN DEFECT test is applied conjunctively, and condition (c) fails wherever the case
needs a wiring that the committed set-up does not produce. No KNOWN DEFECT is given in this part (section 6).
Severity words are used only with their basis stated; "minor" is not used as a severity of this draft (it appears only inside other topics' fields quoted unchanged in section 2.3).

#### 7.1.3 Intent-source search table (one row per Document 04 section 5.1 family)

| Family | How searched | What was found (local IDs, section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | SYS `smart_tgt` block and every reader of its five keys; CL `SmartTgtConfig` and its validator; SCH comments of `smart_tgt_state`, `orders`, `trades`; EM entries for the three classes; the two strategy-schema blocks | IS-137 to IS-139, IS-155, IS-156, IS-168, IS-181. Stale or conflicting: CL L1675 against SCH L722-L723 (per-strategy source); SYS L642 and CL L1687 against main.py L2979; missed and added at check: SCH L304-L311 (trail updates described as new SL orders with `superseded_by`, a cancel-replace design stale against ST1 and P8_P13: IS-454); EM L22-L23 ("Consumer: core/effect_telemetry (Phase B — NOT YET BUILT ...)", stale: core/effect_telemetry.py exists and STM L58 imports it: IS-455); EM L188 `effect_point` "orders/smart_tgt_manager.py:588" and the EM L190 reason "order_placer.py:949" (stale line numbers: STM L596, OP L961); the key `capital.emergency_exit_buffer_pct` (SYS L206; CL L351, L374-L379: IS-459), which SBM's constructor parameter (SBM L51) mirrors but which nothing passes to SBM (added at check: AU3 check D.1; RESOLUTION 6 (AU3)) |
| Environment variables (by name only) | `environ`/`getenv` in STM, BEM, SBM; SMART_TGT, BREAKEVEN, SL_BREACH, TRAIL names over *.py, *.yaml, *.cron, *.sh | none: no environment variable bears on the three classes or their keys |
| Strategy files | the 16 files of config/strategies/ for smart_tgt_enabled (13 true, 3 false), smart_tgt_trail_trigger_pct and _step_pct (0.005 and 0.003 in all 16), order_protocol (13 CO_PLUS_TGT, 3 LIMIT_TRIPLE), trailing_sl_* (absent from all 16) | IS-173, IS-174 |
| Documents and legacy technical records (docs/, the five existing technical records) | git grep of docs/ and PATHS.md (102 legacy documents name the subjects; those stating intent or design are cited; runtime counts in them are HISTORICAL accounts only); the five existing technical records searched (45 matches in 02_REPOSITORY_AND_FILE_MAP.md, 1 each in two others, none bearing on intent beyond the cited rows) | IS-169 to IS-172; missed and added at check: IS-442 to IS-452, IS-457, IS-458 (the locked design decisions P8_P13, G6 and G5b in docs/locked_decisions.yaml; the v2 design specification's warm and crash start, W.7 and R.6; the STM build specification module_32, ST1 to ST15 and its test list; the 24-Jul exits closure recorded as "Agreed by Rama + ChatGPT"; the 24-Jul trailing-stop and modify-path investigations; the D4 exit-policy decision record, OPEN, 19-Jul; the 25-Jul tick-feed decision; the 01-Aug effect-verification contract; the 01-Aug integrity-audit open question OQ-P4-2; the FIX-181 commit dates; all HISTORICAL) (added at check: AU3 check D.1, D.3; RESOLUTION 2.2, 6 (AU3)) |
| Comments and docstrings | STM module docstring ST1 to ST15 and every method docstring and comment; BEM BM1 to BM10 and comments; SBM module and method docstrings and comments; CO L12-L13, L42, L111-L113; OP L21, L2173, L2201-L2203, L2221; SS L2219-L2225; ZA L1092-L1096; EC L8; ORC L1032-L1035 | IS-140 to IS-154, IS-158 to IS-165, IS-167, IS-175, IS-180, IS-182. Stale or contradictory: STM L542-L545 against L731-L732; BEM L89-L90 and L276-L278 against BEM L289-L294 and ZA L1090; SBM L13, L16, L18 against the code; OP L2221; OP L21; missed and added at check: STM L118-L120 and L593-L595 (the effect-telemetry tripwire comments, which state that STM is "Starved today (protocol never assigned)" and that any modify is "the dormancy tripwire": IS-453); STM L210-L213 (the `stop` docstring "wait=True with a short timeout so any in-flight broker modify completes") against L219 `shutdown(wait=False, cancel_futures=True)` (IS-456) (added at check: AU3 check D.1; RESOLUTION 6 (AU3)) |
| Function and variable names | `_is_terminal_order_error`, `_startup_ltp_check`, `_round_sl_to_tick`, `_get_exposed_trades`, `_fire_emergency_exit`, `_fired_trade_ids`, `_MAX_CONSECUTIVE_FAILURES`, `breakeven_applied` | used in the records where a name states a purpose (SB-09, SB-12, SB-21, SB-29); no name contradicts a stronger source |
| Log and alert texts | every log and notifier text in STM, BEM, SBM; OP L861-L862 and L1746-L1750; `SMART_TGT_TRAIL_DB_PERSIST_FAILED`; core/logger.py L33 | IS-149, IS-162, IS-183; texts that claim more than the code does: SBM L188-L192 ("fired", "MISSING"), OP L861 ("ACTIVE") |
| Tests (stated expectations only; never run) | tests/unit/test_smart_tgt_manager.py (66 tests: names and the docstrings cited), tests/unit/test_fix134_sl_breach.py, tests/unit/test_e2_breakeven_sl_column.py, the names in tests/unit/test_fix132_breakeven_manager.py and test_fix148_broker_gaps.py | IS-143 (part), IS-166, IS-178, IS-179; no test states the adverse-move case (SB-05) or concurrent modifies of one trade (SB-08); added at check: the module_32 test list (a build specification's list, not a test file) states expectations the code does not meet (concurrent modifies "serialized correctly (RLock)" L317-L318; "flag trade, do not retry indefinitely" L326-L327; "trade flagged for reconciler" L304-L305): IS-445, part (added at check: AU3 check D.1; RESOLUTION 6 (AU3)) |
| Earlier approved records (A01 to A10 AUDITs and RECONCILED TOPIC RECORDS, registers) | the inherited items' original entries as quoted in EV-HO (owner, classification, status, treatment); A10 AUDIT form; the Audit Findings Register and Open Issues Register entries named in EV-HO (cited only) | used as leads and cross-references ("lead: <ID>"), never as intent sources for the legacy code; section 2.3 quotes them unchanged |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | D-07, D-42, D-44, D-48 to D-54 read; the Open Issues Register entries met (A04-26, A05-02, A05-14, A05-20, A05-21, A05-22, A05-55, A09-38, A10-17, A10-39) as EV-HO cites them | no recorded Rama intent on the behaviour of STM, BEM or SBM in the project registers; legacy documents record a dated Rama decision on the exits (24-Jul-2026, IS-446), the 25-Jul tick-feed decision (IS-450) and open Rama questions (D4, IS-448; OQ-P4-2, IS-452), HISTORICAL accounts of decisions (corrected at check: AU3 check D.1 and D.3, Rama's recorded intent; RESOLUTION 2.2, 6 (AU3)) Draft wording: «no recorded Rama intent on the behaviour of STM, BEM or SBM»; D-49, D-52 and D-54 govern scope and method only; A09-38, A10-17 and A10-39 are OPEN (no answer) |

#### 7.1.4 Focused questions and the records that answer them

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
  SB-25 (BEM retry literals), SB-27 and SB-43 (SBM's buffer and interval); literals with no key are listed in SB-40.

### 7.2 Disposition of every allocated item
STATUS: DONE (14-Dec-2026 13:12 IST). Every line of AU3_ALLOCATION.txt appears once below: section A (29) in 2.1,
section D (2) and the part-level H34 list in 2.2, section B (33) and the three added sides in 2.3, section E (43) in
2.4, section F (2) in 2.5, section G (13) in 2.6; sections C and H have no line.

#### 7.2.1 Points for the AUDIT (STUDY section 18.4; slice section A, 29 lines)

| Item | Subject in brief | Disposition (with words) | Record(s) |
|---|---|---|---|
| A-065 P3-AP01 | `smart_tgt.enabled` gates nothing | CONFIRMED: STM is built with the literal True (main.py L2979); OP's registration gate does not read the key (OP L2204-L2208); the only code reader is OP's ORDER PLACED text (OP L1746-L1750, L861) | SB-01 |
| A-066 P3-AP02 | STM receives no trade on the committed wiring | CONFIRMED and EXTENDED as to the facts; NARROWED as to the result: MATCH with a recorded conflict (SB-02; the point's "against the design that CO trades are trailed" is replaced by later naming sources, IS-446, the 24-Jul closure, and IS-451, the registry reasons). EXTENDED: (corrected at check: AU3 check B, A-066; RESOLUTION 2.2) Draft wording: «CONFIRMED and EXTENDED:» besides the LIMIT_TRIPLE default (OP L572, L617, L961; main.py L3061-L3087 passes no protocol), the restart routes cannot add a trade either (fill-map rehydration skips ENTRY legs, OP L818-L820; `start()` recovers only rows that `register_trade` writes) | SB-02 |
| A-067 P3-AP03 | adverse move produces an advancing stop beyond entry (BC-01) | CONFIRMED (BC-01 applied as STUDY 5.2 and P3-S033 state it) | SB-05 |
| A-068 P3-AP04 | stop within one step of the best price, beyond the close, no close or LTP comparison | CONFIRMED and EXTENDED: the code's own start-up check (STM L870-L880) and a later comment elsewhere (orders/structure_exit_manager.py L545) treat a stop on the wrong side of the price as a condition to test, which the trail path does not do | SB-06 |
| A-069 P3-AP05 | reconnect recompute reads up to 390 candles | CONFIRMED and EXTENDED: the recompute runs at the feed's first reconnect attempt (data/live_feed.py L378, L410-L414), and an empty history leaves `best_price` None, so the pre-disconnect best price is dropped (STM L802-L808) | SB-07 |
| A-070 P3-AP06 | concurrent modifies of one trade; last-handled success wins | CONFIRMED and EXTENDED: the success path sets `current_sl` without re-testing the ratchet (STM L624); `_enabled` is read without the lock against ST9 (STM L29) | SB-08 |
| A-071 P3-AP07 | terminal classification by eight substrings | CONFIRMED; the unregistration is logged at INFO only (STM L675-L678) | SB-09 |
| A-072 P3-AP08 | two rate-limiter tokens per trail, wait failures handled differently | CONFIRMED | SB-10 |
| A-073 P3-AP09 | trail sent with variety "regular" against the CO entry id | CONFIRMED as a static ISSUE; the broker's answer stays UNKNOWN (A11-U-12) | SB-11, SB-31 |
| A-074 P3-AP10 | start-up LTP check changes nothing; 0.0 read as a price | CONFIRMED | SB-12 |
| A-075 P3-AP11 | two rounding docstrings disagree | CONFIRMED (code and test follow L731-L732) | SB-18 |
| A-076 P3-AP12 | memory before unwrapped store calls; swallowed persist failure | CONFIRMED and EXTENDED: after `stop()` clears `_tracked`, an exit fill's `unregister_trade` returns False without the DELETE (STM L312-L313; main.py L1752-L1776), so the row survives (P3-M01 window) | SB-14, SB-13 |
| A-077 P3-AP13 | `smart_tgt_state` UPDATE and DELETE with no predicate or row count; eod_cleanup step 3 | CONFIRMED | SB-15 |
| A-078 P3-AP14 | CRITICAL threshold has no callback and STM no notifier | CONFIRMED and EXTENDED: the no-CO-row failure counts without the threshold test (STM L549-L558); the logger sends no alerts (core/logger.py L33) | SB-16 |
| A-079 P3-AP15 | OP comment "smart_tgt tolerates 0 (LTP lookup fallback)" | CONFIRMED | SB-17 |
| A-080 P3-AP16 | BEM: no instrument filter | CONFIRMED | SB-22 |
| A-081 P3-AP17 | BEM: SL lookup statuses, 'REJECTED', no ORDER BY | CONFIRMED | SB-23 |
| A-082 P3-AP18 | BEM: breakeven stop is entry exactly; thresholds unordered and unvalidated | CONFIRMED and EXTENDED: BEM never reads the SL order's current trigger before moving it (BEM L254-L294), and nearest-tick rounding (BEM L280) can place the breakeven stop up to half a tick on the losing side of an off-tick entry; a third EXTENDED part: P3-S056, a 0 target or a target on the wrong side of entry is not validated and gives milestones in the favourable direction scaled to the entry price (OP L2189; BEM L128, L209, L214-L217) (added at check: AU3 check B, A-082; RESOLUTION 6 (AU3)) | SB-24 |
| A-083 P3-AP19 | BEM: retries sleep; no terminal class; stale comments | CONFIRMED | SB-25 |
| A-084 P3-AP20 | BEM: registration gate cannot open | CONFIRMED, with the second independent condition: no code constructs BEM, so OP's reference is None (OP L577, L622; main.py L3061-L3087) | SB-03 |
| A-085 P3-AP21 | BEM: no persistence and no restore | CONFIRMED as MATCH: BEM's own design text states it (BEM L17, L27) | SB-34 |
| A-086 P3-AP22 | SBM: breach test uses `sl_initial` | NARROWED: SBM's docstring itself names "the initial SL price" (SBM L5-L6), so the comparison matches its intent source; the consequence for advanced stops is recorded in the MATCH row and in SB-30 | SB-35 |
| A-087 P3-AP23 | SBM: docstring conditions not in the SQL; status list; CO trades exposed | CONFIRMED | SB-26 |
| A-088 P3-AP24 | SBM: alert before placement at ERROR; LIMIT against "MARKET"; MARKET fallback unreachable | CONFIRMED, NARROWED in one part: the LIMIT order matches the later FIX-181 comment and test, which name and replace "MARKET" (MATCH with a recorded conflict); the alert timing, severity and wording remain an ISSUE | SB-27 |
| A-089 P3-AP25 | SBM: exit fields before any fill, no status change; 'MARKET' and 'MIS' literals | CONFIRMED | SB-28 |
| A-090 P3-AP26 | SBM: de-duplication set permanent, lost on restart | CONFIRMED and EXTENDED: a failed placement keeps the id in the set, so the trade is never tried again in that process (SBM L171, L237-L242) | SB-29 |
| A-091 P3-AP27 | SBM: no coordination; no token map | CONFIRMED (token map: SB-04; coordination, with STM's and BEM's sides: SB-30) | SB-04, SB-30 |
| A-092 P3-AP28 | per-strategy `smart_tgt_*` fields unread against the `smart_tgt_state` comments | CONFIRMED and NARROWED: the two per-strategy values are MATCH with a recorded conflict (CL L1675-L1679 names the per-strategy values and replaces them); the per-strategy `smart_tgt_enabled` switch, read by no code, stays the ISSUE part (corrected at check: AU3 check B, A-092; RESOLUTION 6 (AU3); draft wording: «CONFIRMED») | SB-19 |
| A-093 P3-AP29 | unused names (STM `import math`, `_MAX_CONSECUTIVE_FAILURES`; OP `new_trade_id`) | CONFIRMED (no behaviour; OP4's wording is not wrong, as corrected P3-S113 reads it) | SB-21 |

#### 7.2.2 UNKNOWN items allocated to AU3 and the part-level H34 list

| Item | Static side checked | Result kept | Separate static record(s) |
|---|---|---|---|
| D-U-12 A11-U-12 (broker behaviour on the smart-target trail) | the call: STM L594-L600 sends the CO ENTRY row's `order_id` (SS L2226-L2234), the rounded trigger and the symbol; ZA L1130-L1137 sends variety "regular"; the reason texts are read by STM L699-L725; the trigger can lie beyond the last close (SB-05, SB-06); two modifies can be in flight (SB-08) | UNKNOWN / NOT ESTABLISHED (SB-31): no broker evidence is among the inputs or in the code read | SB-11 (ISSUE), SB-05, SB-06, SB-08, SB-09 |
| D-U-13 A11-U-13 (BEM and SBM at run time) | no non-test constructor, importer or registration of either class (searches of 1.1); the calls each would make (BEM L289-L294; SBM L221-L229) | UNKNOWN / NOT ESTABLISHED (SB-32) | SB-03, SB-04, SB-22 to SB-29 (static ISSUEs) |
| H34 P3-S112 (C9 broker side of the trail) | as A11-U-12 | UNKNOWN / NOT ESTABLISHED (SB-31) | SB-11 |
| H34 P3-S115 (production `smart_tgt_state` rows and configuration values) | committed values only: SYS L641-L646; strategy files (1.3); no committed database | UNKNOWN / NOT ESTABLISHED (SB-33) | SB-13, SB-40 |
| H34 P3-S116 (broker behaviour of the trail) | as A11-U-12 | UNKNOWN / NOT ESTABLISHED (SB-31) | SB-11, SB-09, SB-08 |
| H34 P3-S117 (BEM and SBM at run time) | as A11-U-13 | UNKNOWN / NOT ESTABLISHED (SB-32) | SB-22 to SB-29 |
| H34 P3-S118 (data shapes: NaN or infinite tick, 0.0 quotes, several CO ENTRY or SL rows) | guards STM L739-L740, BEM L108-L110, SBM L76-L78; ZA L1730 (quote, A04's); SS L2226-L2234, BEM L406-L412 (`LIMIT 1`, no ORDER BY) | UNKNOWN / NOT ESTABLISHED (SB-33) | SB-12, SB-18, SB-23 |

#### 7.2.3 Inherited items and records (slice section B, 33 lines), then the added sides (3)

Original fields are quoted unchanged from EV-HO (ellipses are EV-HO's own); nothing in them is changed by AU3.

| Slice line and item | Original topic and ID; owner; classification; status and treatment (quoted) | A11's side (AU3) | Record(s) |
|---|---|---|---|
| B-004 L1-004 | A01 C36a "A configuration switch (smart_tgt.enabled) is overridden in code and used by nothing."; Owner "A01 (L2979 against MAIN8); A10 (the placer never checks the switch) and A11 (the manager)."; "ISSUE; FACT"; "AGREED", "Group H (AGREED, 06-Nov-2026, with its exceptions)" | STM's own gates (`_enabled`, the duplicate test, the token filter, the arming test, the CO-row lookup) select no trade by protocol or by the key; on the committed wiring the deciding gate is OP's CO_PLUS_TGT test, which no entry reaches | SB-01, SB-02 |
| B-005 L1-005 | A01 C37 "A failing optional feature can leave half its wiring in place."; Owner "A01 wiring; A18, A08, A06, A05 and A11 for the internals."; "ISSUE; FACT, INTERPRETATION"; "AGREED", "Group B (AGREED, 06-Nov-2026)" | the reconnect chain: a failure inside `on_reconnect` part-way leaves earlier trades recomputed and later ones untouched, propagates out of the feed's handler before its gap check, and is not retried for that disconnect | SB-07 |
| B-009 L1-009 | A01 M-44 "Consumer map (AUDIT flow 14)"; Owner "A01; A11, A10"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH)", "n/a (MATCH)" | STM constructed and wired as main.py states; SBM and BEM are consumers of nothing (no importer, constructor or `set_token_map` caller) | SB-42, SB-04 |
| B-010 L1-010 | A02 T-14 "Strategy fields that are configured and that nothing reads (A02's part of the A07 handoff)"; Owner "A02 (fields and files); A06, A07, A10, A11 (consumers)."; "ISSUE; FACT; OPEN QUESTION"; "AGREED", "Batch T3 group G3 (AGREED, 09-Nov-2026)" | `smart_tgt_enabled`, `smart_tgt_trail_trigger_pct` and `_step_pct` have no reader; `trailing_sl_*` are read only behind OP's unreachable BEM gate (AU6 records its own side) | SB-19, SB-03, SB-24 |
| B-015 L1-015 | A02 K-28 "`smart_tgt.enabled`: the required master switch reaches no acting consumer"; Owner "A02 (key); A01 (L2979); A10 (placer); A11 (manager)."; "ISSUE; FACT"; "AGREED", "Batch T5 group G1 (AGREED, 09-Nov-2026)" | no A11 module reads the key; `disable()` has no caller | SB-01 |
| B-026 L1-026 | A03 Q-12 "Memory changes before unwrapped store calls (smart target), a memory-only removal (gate), and an unused delete"; Owner "A11 (smart target), A07 (gate); A03 (the methods)."; "ISSUE; FACT; INTERPRETATION"; "AGREED", "A03 treatment group TG2 (AGREED, 11-Nov-2026)" | register: memory then unwrapped INSERT; unregister: memory then unwrapped DELETE; trail: memory then swallowed UPDATE failure; the shutdown window keeps the row | SB-14, SB-13 |
| B-030 L1-030 | A03 R-34 "Kill-switch flatten writes and dormant classes"; Owner "A13; A11"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH)", "n/a (MATCH)" | BEM's one SELECT; SBM's SELECT and its UPDATE plus INSERT in one transaction; neither class constructed | SB-41 |
| B-031 L1-031 | A03 U-06 "`eod_cleanup.py` step 3 deletes `smart_tgt_state` rows of trades that are not terminal"; Owner "A12 (the rule); A11 (smart-target manager); A03 (the DELETE)."; "ISSUE; FACT; INTERPRETATION"; "AGREED", "A03 treatment group TG5 (AGREED, 11-Nov-2026)" | after the delete a running STM trails from memory and its UPDATE and DELETE match nothing; after a restart the trade is not recovered | SB-15, SB-13 |
| B-035 L1-035 | A04 OA-22 "Varieties: `modify_order` always sends "regular" while the design trails a cover order's stop through it; `cancel_order` defaults to "regular" for callers that pass no v…"; Owner "A04 (the methods); A10 (CO activation), A11 (the trail)."; "ISSUE; FACT; INTERPRETATION"; "AGREED", "A04 treatment group TG14 (AGREED, 13-Nov-2026)" | STM passes no variety; the adapter sends "regular" against the CO entry id; STM's use of `.success` and `.reason`; broker answer UNKNOWN | SB-11, SB-31 |
| B-040 L1-040 | A04 RD-12 "`get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some callers read the 0.0 as a price; a requested symbol missing from the answer…"; Owner "A04 (part RD, the convention); A11 (smart-target manager), A12 (G5b) and A07 (screener) for the callers' handling (boundary; part CS maps the callers)."; "ISSUE; FACT; INTERPRETATION"; "AGREED", "A04 treatment group TG15 (AGREED, 13-Nov-2026)" | `_startup_ltp_check` reads 0.0 as a price (LONG CRITICAL, SHORT "OK") and writes nothing (AU5 records the CNC GTT monitor) | SB-12 |
| B-044 L1-044 | A04 CS-04 "Two callers decide an order's state from substrings of the cancel or modify `reason` text, with lists that differ"; Owner "A12 (the reconciler's markers) and A11 (the smart-target manager's keywords); boundary issue; A04 for the untyped `reason` (OA-20)."; "ISSUE; FACT; INTERPRETATION"; "AGREED", "A04 treatment group TG17 (AGREED, 13-Nov-2026)" | eight case-insensitive substrings mark a refusal terminal and unregister; BEM classifies nothing | SB-09, SB-25 |
| B-047 L1-047 | A04 RL-04 "The target manager takes its own `order` token before the adapter's `modify_order` takes another: two tokens for one broker request, and the two wait failures are counte…"; Owner "A11 (the manager's own `acquire`); A04 (the bucket's accounting, RL1)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED", "A04 treatment group TG19 (AGREED, 13-Nov-2026)" | STM's own wait failure: WARNING, skip, no count; the adapter's wait failure: an exception counted as a modify failure | SB-10 |
| B-053 L1-053 | A04 CG-11 "The slippage module says it "Does not handle live mode", yet its three private rounding helpers are Live order-path code, imported under their underscore names by the sm…"; Owner "A04 (the slippage module); A11 (the smart-target manager's import)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED", "A04 treatment group TG27 (AGREED, 13-Nov-2026)" | STM imports `_round_down_to_tick` (LONG) and `_round_up_to_tick` (any other direction) for the trail trigger only | SB-18 |
| B-058 L1-058 | A05 CA-01 "Live candle volume: the store sums each tick's `volume` argument (FIX-135), against LF11's "not tracked" and comments that still say "always 0"; in LTP mode every real c…"; Owner "A05 (the store and the dispatcher's value); A01 (the dispatcher in `main.py`); A11 (the volume-dependent trail, switched off); A18 (PB-01's choice)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED", "A05 treatment group TG4 (AGREED, 17-Nov-2026)" | the volume branch reads `candle.volume` and does nothing; the switch is false at the committed value | SB-20 |
| B-059 L1-059 | A05 CA-05 "Synthetic flat candles are made as FIX-020 intends, but they continue without limit and with no session check, stay in the 500-candle history until they can push out eve…"; Owner "A05 (the store); A11 (the consumers' treatment of synthetic candles); A01 (the process's daily run length)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED", "A05 treatment group TG6 (AGREED, 17-Nov-2026)" | neither the trail nor the recompute reads `is_synthetic`; the recompute's candles can be synthetic or older than the registration (AU4 records the structure exit) | SB-07 |
| B-060 L1-060 | A05 CA-11 "Reconnect: the open candles are discarded at the first attempt, as LF7, LF16 and G6 intend; the gap minutes become synthetic candles and nothing is backfilled, against G…"; Owner "A05 (the store); A11 (the smart target's recompute); A01 (the reconnect lambda)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED", "A05 treatment group TG6 (AGREED, 17-Nov-2026)" | the recompute takes the extreme of up to 390 closed candles of the token, whatever their origin | SB-07 |
| B-062 L1-062 | A05 IN-03 "Other values `load` lets through without notice: negative tokens, any `exchange` text, unrecognised `is_fno` text read as False, `nan` and `inf` ticks, and repeated symb…"; Owner "A05 (the load); A04 and A11 (their guard forms); part IR (what the writer can produce)."; "ISSUE; FACT; INTERPRETATION"; "AGREED", "A05 treatment group TG11 (AGREED, 17-Nov-2026)" | STM's guard `tick_size <= 0` lets NaN and infinity through; BEM's and SBM's `tick and tick > 0` rejects NaN and lets +inf through | SB-18 |
| B-068 L1-068 | A05 XC-06 "Three consumers are documented as fed by the live feed or its candles, but nothing constructs them: the shadow engine's and the breach monitor's docstrings say "on_tick…"; Owner "A09 (the shadow engine); A11 (the breach monitor and the breakeven manager); A01 (the dispatcher's wiring); A15 (the registry); A05 (the feed and the candle store as their producers, interface only)."; "ISSUE; FACT; HISTORICAL"; "AGREED", "A05 treatment group TG8 (AGREED, 17-Nov-2026)" | SBM's "Wired into the tick dispatcher in main.py" and BEM's usage text; neither class constructed or registered; the registry's `expected-absent` | SB-04, SB-03 |
| B-083 L1-083 | A09 PD-02 "`DEFAULT_TICK`'s comment confines the constant to the case where "a caller has no cache wired (recovery paths, tests)", while live exit paths whose caller holds an adapt…"; Owner "A09 (the constant and its comment); A10 and A12 (the calls that pass no tick or the constant; handoff); A04 (the snap; OA-36, CG-12)."; "ISSUE (minor), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE part: the comment confines the constant to the case where "a caller has no c…"; "OPEN QUESTION", "A09 batch 2, group PD-B, T3: treatment OPEN (Open Issues Register A09-38)" | STM's own literal 0.05 (not DEFAULT_TICK) in four cases; BEM and SBM fall back to DEFAULT_TICK | SB-18 |
| B-087 L1-087 | A09 PD-28 "Helper calls inside classes that no non-test code constructs (A09-AP-18)"; Owner "MATCH (A09 side): no A09-side difference arises from these calls; whether the classes were meant to run, and their reachability, are A11's (handoff). Owner A11 (the classes); A09 (the helpers). A09-AP-18; PD-04; PD-05"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH)", "n/a (MATCH)" | reachability: neither class constructed or reached by a dynamic route; whether they were meant to run: SB-03, SB-04 | SB-41, SB-03, SB-04 |
| B-094 L1-094 | A10 AL-06 "The two post-fill registrations: the breakeven registration's guard reads a `strategy_obj` that `_FillEntry` cannot hold, so it can never be true even with a manager wir…"; Owner "A10 (the guard, the registration conditions, `_FillEntry`); A11 (the managers' behaviour); A01 (the wiring, C36a unchanged); A02 (the key and the strategy fields, K-28 and T-14 unchanged); A05 (token 0, IN-02 unchanged)."; "ISSUE, with a MATCH part. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) the breakeven guard's `strategy_obj` condition can never hold, so FIX-13…"; "OPEN QUESTION", "A10 batch 8, item 4, T3: treatment OPEN (Open Issues Register A10-39); its finalised Phase 2 consideration carried forw…" | the managers' behaviour on registration: BEM skips a target within 0.001, ignores a repeat, stores unchecked values; STM raises on a repeat, stores unchecked values (token 0 included) and inserts the row; neither checks the protocol | SB-03, SB-02, SB-17, SB-24 |
| B-116 R-07 | A03 R-14 "[record L2587; AFR L474] UNKNOWN / NOT ESTABLISHED \| UNKNOWN / NOT ESTABLISHED (no treatment)"; "UNKNOWN: `LIMIT 1` and single-row reads of a trade's ENTRY or SL order without ORDER BY"; Owner text "A10 (multiplicity); A13, A11." | STM's CO-row read, BEM's SL-row read and SBM's product subquery each take `LIMIT 1` with no ORDER BY; stays UNKNOWN / NOT ESTABLISHED (multiplicity is A10's; AU4 records its side) | SB-33, SB-23, SB-26 |
| B-122 R-13 | A05 CA-14 "[record L1038; AFR L992] ISSUE; FACT; HISTORICAL \| AGREED"; "Documents and comments about the candle store that do not describe the code: LF11 to LF14, the "always 0" comments, the module's "Single source of tr…"; Owner text "A05; A15 (the registry's references); A02 and A11 (their comments)." | STM's "always 0 (LF11)" comments (STM L109, L384-L385) against the summed volume | SB-20 |
| B-124 R-15 | A09 PD-04 "[record L947; AFR L1662] ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISS \| OPEN QUESTION"; "`calc_sl_limit_price`'s "Always > 0 for a positive trigger" fails for a SELL trigger below about 0.0503 at the default offset and tick; its "Raises"…"; Owner text "A09 (the helpers); A02 (the loader's caps), A10, A11 and A12 (the callers), interface." | BEM's call of the helper (BEM L281-L283) is its only A11 caller in AU3's files; dormant; the helper is not re-audited (AU1 and AU4 record their sides) | SB-25 |
| B-133 R-24 | A02 K-67 "[table L2334; not in AFR] MATCH (AUDIT table; not in AFR)"; "`smart_tgt` (L641; 5)"; Owner text "A10, A11" | the five keys, their readers and values | SB-40, SB-01 |
| B-139 R-30 | A03 Q-32 "[table L2259; not in AFR] MATCH (AUDIT table; not in AFR)"; "Smart-target trail persistence and restart"; Owner text "A11; A03" | the persist order after a trail matches H-6; restore and its windows | SB-37, SB-13, SB-14 |
| B-149 R-40 | A04 CS-28 "[table L3194; not in AFR] MATCH (AUDIT table; not in AFR)"; "Broker calls in the two A11 modules that no non-test code constructs (`orders/breakeven_manager.py`, `orders/sl_breach_monitor.py`)"; Owner text "A11" | BEM's `modify_order` and SBM's `place_order`; both dormant | SB-41 |
| B-151 R-42 | A04 CG-27 "[table L4967; not in AFR] MATCH (AUDIT table; not in AFR)"; "The tick helpers' behaviour on the Live paths (FIX-014, FIX-181)"; Owner text "A04 (A11 for the smart-target guard)" | STM's guard and directional rounding | SB-18 |
| B-152 R-43 | A05 CA-25 "[table L1092; not in AFR] MATCH (AUDIT table; not in AFR)"; "The read API"; Owner text "A05; A11 (the caller)" | STM's close-callback registration and its history read (AU4 records its side) | SB-38, SB-07 |
| B-153 R-44 | A07 XS-19 "[table L4305; not in AFR] MATCH (AUDIT table; not in AFR)"; "`order_protocol` and A07 (A04 OA-22's A07 side)"; Owner text "MATCH (A07's side): A07 neither reads nor checks the field, and no source says it should; the placer's use is A04's and A10's (OA-22 not counted again). Owner A07 (the absence); A04, A10, A11 (OA-22's owners). INH A04 O…" | STM is reached only through OP's CO_PLUS_TGT gate, which no entry reaches; the trail's variety | SB-02, SB-11 |
| B-161 R-52 | A10 AX-04 "[table L2095; not in AFR] MATCH (AUDIT table; not in AFR)"; "`smart_tgt.trigger_pct` and `step_pct` read without a fallback (OP L2230-L2231; the A10-AP-04 remainder)"; Owner text "MATCH (the consumer side of the two keys). The `smart_tgt.enabled` half of A10-AP-04 is held by part AL (A10-AP-34; A02 K-28: AL-06 (ii)) and AS-11 (iii); the liquidity and drift half by AE-12. Categories examined: inte…" | STM stores the two values unchecked and arms and steps the trail with them (AU1 records its side) | SB-40, SB-36 |
| B-162 R-53 | A10 AX-07 "[table L2098; not in AFR] MATCH (AUDIT table; not in AFR)"; "The placer's `breakeven_manager` (A05 XC-06's A10 side)"; Owner text "MATCH (A10 side of XC-06): the placer's reference stays `None`, as the later "expected-absent" texts and the manager's own comment state; the guard's second unreachable condition (`strategy_obj`, which `_FillEntry` cann…" | BEM never constructed; its registration path unreachable (AU1 records its side) | SB-03 |
| B-167 M2 A05 HA-03 | "(whether a consumer mixes live and historical candles is "its owner's (A08, A11, A18)")"; the D-42 (2) pointer form | pointer only, no extra fieldwork: STM reads only the candle store's own closed candles (live and synthetic) through its close callback and its history read; no broker historical candles; BEM would read the callback's candle only (AU4 records its side) | SB-38, SB-07, SB-22 |
| added side: L1-025 (primary AU5) | A03 Q-09 "Status setters without a from-state predicate or a match check (GTT, PB-01, retest, innings, order reconciliation), and the GTT legs update against its caller's "ACTIVE"…"; Owner "A03 (setters); A11 (GTT, innings, smart target), A18 (PB-01), A08 (retest), A12 (order reconciliation status)."; "ISSUE; FACT; INTERPRETATION"; "AGREED", "A03 treatment group TG5 (AGREED, 11-Nov-2026)" | STM's UPDATE and DELETE match on trade_id only (no from-state predicate, no row count); SBM's trades UPDATE has a status predicate and no row count. Disposition in AU5 | SB-15, SB-28 |
| added side: L1-091 (primary AU1) | A10 AS-01 "Protocol selection: the strategy files' `order_protocol` (13 of 16 CO_PLUS_TGT) is validated but read by no placement code; every entry takes the OrderPlacer's unwired d…"; Owner "A10 (the selection, OP L961, and the absent reader); A02 (the field's definition, A02 T-14 unchanged); A07 (the field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the adapter, OA-22 unchanged); A11 (the sma…"; "ISSUE. FACT (the wiring and the absent reader); HISTORICAL (the sources); INTERPRETATION (no effect of the strategy field). Basis: the sources confli…"; "OPEN QUESTION", "A10 batch 4, item 1, T3: treatment OPEN (Open Issues Register A10-17); its finalised Phase 2 consideration carried forw…" | what STM would do with a CO trade (registration, trail, modify, reconnect, guards); on the committed wiring no trade arrives. Disposition in AU1 | SB-02 (and SB-05 to SB-17 for the would-be behaviour) |
| added side: R-09 (primary AU2) | A04 OA-16 "[record L2283; AFR L780] ISSUE; FACT; INTERPRETATION; OPEN QUESTION \| AGREED"; "The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the adapter without it…"; Owner text "A04 (the chokepoint's default); A10, A11, A12, A13 (each caller's order type and fallback)." | SBM's emergency order passes no `market_protection` (SBM L221-L229; ZA L505) and is a marketable LIMIT; its MARKET fallback is unreachable; STM and BEM send modifies only. Disposition in AU2 | SB-27 |

#### 7.2.4 Function coverage (slice section E, 43 lines)

| E-ID | Function | Outcome (record IDs) |
|---|---|---|
| E-001 | STM `__init__` (L86-151) | SB-01 (literal enabled), SB-38 (callback registered at construction), SB-08 (two-worker executor), SB-16 (threshold, no callback), SB-20 (volume comment) |
| E-002 | STM `set_instrument_cache` (L153-155) | SB-39 (MATCH) |
| E-003 | STM `start` (L161-204) | SB-13 (recovery), SB-12 (start-up check) |
| E-004 | STM `stop` (L206-226) | SB-13 (shutdown window), SB-08 (drain and shutdown) |
| E-005 | STM `disable` (L228-231) | SB-39 (MATCH), SB-08 (`_enabled` unlocked reads; no caller) |
| E-006 | STM `register_trade` (L237-300) | SB-14, SB-02, SB-17 |
| E-007 | STM `unregister_trade` (L302-318) | SB-14, SB-13 |
| E-008 | STM `tracked_trade_ids` (L320-323) | SB-39 (MATCH) |
| E-009 | STM `size` (L325-328) | SB-39 (MATCH) |
| E-010 | STM `on_reconnect` (L334-352) | SB-07 |
| E-011 | STM `_on_candle_close` (L358-373) | SB-38 (MATCH), SB-17 (token 0), SB-44 (the loop L372-L373 has no `try`, so one trade's exception skips the other matching trades of that candle), SB-46 (candles arrive only for subscribed tokens) (added at check: AU3 check B, E-011; RESOLUTION 4) |
| E-012 | STM `_process_candle` (L379-423) | SB-36 (MATCH), SB-20, SB-07 (synthetic candles), SB-05 and SB-06 (the best price of L404-L413 is their input), SB-44 (a NaN high or low sticks in `best_price`) (added at check: AU3 check B, E-012; RESOLUTION 4, 6 (AU3)) |
| E-013 | STM `_submit_modify` (L425-458) | SB-08 |
| E-014 | STM `_drain_modify` (L460-478) | SB-08 |
| E-015 | STM `_flush_inflight` (L480-492) | SB-08 |
| E-016 | STM `_compute_target_sl` (L494-530) | SB-05, SB-06, SB-36 (MATCH), SB-44 (`int(NaN)` raises ValueError and `int(inf)` OverflowError at L518; no NaN or infinity test at L500-L516) (added at check: AU3 check B, E-016; RESOLUTION 4) |
| E-017 | STM `_modify_co_sl` (L536-697) | SB-11, SB-10, SB-09, SB-14, SB-16, SB-08, SB-37 (MATCH) |
| E-018 | STM `_is_terminal_order_error` (L699-725) | SB-09 |
| E-019 | STM `_round_sl_to_tick` (L727-765) | SB-18 |
| E-020 | STM `_maybe_fire_critical` (L767-783) | SB-16 |
| E-021 | STM `_recompute_on_reconnect` (L789-828) | SB-07, SB-08 |
| E-022 | STM `_startup_ltp_check` (L834-896) | SB-12 |
| E-023 | BEM `__init__` (L72-98) | SB-25, SB-34 (MATCH) |
| E-024 | BEM `set_instrument_cache` (L100-102) | SB-43 (MATCH) |
| E-025 | BEM `_tick_for` (L104-112) | SB-43 (MATCH), SB-18 (NaN and infinity) |
| E-026 | BEM `register_trade` (L116-157) | SB-43 (MATCH), SB-24, SB-03 |
| E-027 | BEM `unregister_trade` (L159-166) | SB-43 (MATCH) |
| E-028 | BEM `on_candle_close` (L168-180) | SB-22 |
| E-029 | BEM `tracked_ids` (L182-184) | SB-43 (MATCH) |
| E-030 | BEM `_process_trade` (L188-242) | SB-22, SB-24 |
| E-031 | BEM `_compute_partial_lock_sl` (L244-252) | SB-43 (MATCH), SB-24 |
| E-032 | BEM `_advance_sl` (L254-385) | SB-25, SB-24, SB-41 (MATCH) |
| E-033 | BEM `_get_sl_broker_order_id` (L387-419) | SB-23 |
| E-034 | SBM `__init__` (L42-67) | SB-04, SB-29 |
| E-035 | SBM `set_token_map` (L69-70) | SB-04, SB-43 (MATCH) |
| E-036 | SBM `_tick_for` (L72-80) | SB-43 (MATCH), SB-18 |
| E-037 | SBM `on_tick` (L82-100) | SB-43 (MATCH), SB-04, SB-45 (the throttled pass runs `_check_breaches` under `_lock` on the live-feed consumer thread with no handler, L96-L100) (added at check: AU3 check B, E-037; RESOLUTION 4) |
| E-038 | SBM `_check_breaches` (L102-131) | SB-35 (MATCH), SB-29, SB-45 (the lock is held across the query, the alert, the placement and the write) (added at check: AU3 check B, E-038; RESOLUTION 4) |
| E-039 | SBM `_get_exposed_trades` (L133-159) | SB-26 |
| E-040 | SBM `_fire_emergency_exit` (L161-248) | SB-27, SB-29, SB-41 (MATCH) |
| E-041 | SBM `_update_trade_exit` (L250-288) | SB-28 |
| E-042 | SBM `fired_count` (L291-292) | SB-43 (MATCH) |
| E-043 | SBM `reset_fired` (L294-295) | SB-43 (MATCH), SB-29 |

#### 7.2.5 FH coverage (slice section F, 2 lines)

| FH row and branch | Outcome |
|---|---|
| FH-05, P3 side, branch 1: the BreakevenManager registration in OP `_handle_entry_fill` (OP L2173-L2199) | audited at A11's side: unreachable on two independent conditions (no manager is ever passed, OP L577, L622, main.py L3061-L3087; `strategy_obj` is not a `_FillEntry` slot, OP L498-L503); the call's arguments and BEM's handling of them recorded | SB-03, SB-24 |
| FH-05, P3 side, branch 2: the SmartTgtManager registration in OP `_handle_entry_fill` (OP L2201-L2240) | audited at A11's side: unreachable on the committed wiring (every entry LIMIT_TRIPLE); the arguments (system trigger and step, token 0 on a cache miss, `sl_initial` from the trade row) and the CRITICAL-log handler of a failed registration recorded | SB-02, SB-17, SB-14, SB-40 |
| FH-38, P3 side (CO L123-L133, the SL that `STM._modify_co_sl` modifies) | cited only (D-49, D-52 D1); citing record SB-11 (its A10 facts are not re-audited) |

#### 7.2.6 STUDY coverage (slice section G, 13 lines)

| STUDY subsection or statement range | Records |
|---|---|
| G STUDY 5.1 Construction, wiring and reachability | SB-01, SB-02, SB-03, SB-04, SB-38, SB-42, SB-46 (the candle and tick source of the managers: P3-S013; the only non-test `subscribe()` caller is OP L3404) (added at check: AU3 check B, STUDY 5.1; RESOLUTION 4) |
| G STUDY 5.2 SmartTgtManager | SB-05 to SB-21, SB-36 to SB-40, SB-44 (non-finite values in the trail, P3-S035) (added at check: AU3 check B, STUDY 5.2; RESOLUTION 4) |
| G STUDY 5.3 BreakevenManager (dormant) | SB-03, SB-22 to SB-25, SB-34, SB-41, SB-43 |
| G STUDY 5.4 SlBreachMonitor (dormant) | SB-04, SB-26 to SB-30, SB-35, SB-41, SB-43, SB-45 (SBM's pass on the tick thread, P3-S101, P3-S102, P3-S106) (added at check: AU3 check B, STUDY 5.4; RESOLUTION 4) |
| G STUDY 5.5 Guards against pending, rejected, cancelled, partial or executing protection (D15, D16) | SB-09, SB-12, SB-13, SB-23, SB-25, SB-26 |
| G STUDY 5.6 Tracking and restore (A3, P3 side) | SB-13, SB-14, SB-15, SB-29, SB-34 |
| G STUDY 5.7 Configuration keys read (H29) | SB-01, SB-19, SB-24, SB-40 |
| G STUDY 5.8 Threads, locks, callbacks, restart, errors and precision (H30 to H32; C11) | SB-07, SB-08, SB-10, SB-13, SB-18, SB-25, SB-44 (C11 precision and invalid values), SB-45 (threads, locks, errors) (added at check: AU3 check B, STUDY 5.8; RESOLUTION 4) |
| G STUDY 5.9 Cited-only row FH-38 | SB-11 (cited only, D-49, D-52 D1) |
| G STUDY 5.10 Inherited items, M1 records and the M2 pointer (P3 side) | section 2.3 |
| G STUDY 5.11 UNKNOWNs and points for the AUDIT | sections 2.1 and 2.2; SB-31, SB-32, SB-33 |
| G STUDY 5.12 Boundary pointers and scope questions | section 5 (handoffs); P7-S121 to P7-S125 carried unchanged as allocation notes (STUDY 19.3); section 12 |
| G P3-S001..P3-S118 + P3-M01..P3-M05 (123 statements) | all 123 read in full (EV-P3 L1-L1794). Statements without a source or wrong at the baseline: none found wrong; one reading note (P3-S113 against SB-21) and the observations listed in section 11; 16 statements are cited by no record or range (P3-M02, P3-M03, P3-S013, P3-S015, P3-S016, P3-S027, P3-S035, P3-S048, P3-S056, P3-S060, P3-S093, P3-S099, P3-S101, P3-S102, P3-S104, P3-S106): covered in substance by existing records for P3-M03 (SB-08), P3-S015 (SB-03, SB-04), P3-S027, P3-S048 and P3-S099 (SB-08), P3-S060 (SB-22, SB-24), P3-S093 (SB-29), P3-S104 (pointer only) and P3-S016 (stored `qty` and `initial_sl` read by no STM logic: FACT, no record needed); now covered for P3-M02 (SB-06, SB-36), P3-S056 (SB-24), P3-S035 (SB-44), P3-S101, P3-S102, P3-S106 (SB-45) and P3-S013 (SB-46) (added at check: AU3 check B, statements line; RESOLUTION 4, 6 (AU3)) |

### 7.3 ISSUE and UNKNOWN records
STATUS: DONE (14-Dec-2026 13:28 IST); records SB-01 to SB-33 (30 ISSUE records, SB-01 to SB-30, several with MATCH parts; 3 UNKNOWN / NOT ESTABLISHED records, SB-31 to SB-33)

##### SB-01 — `smart_tgt.enabled` gates nothing: STM is built with a literal True and OP's gate does not read the key (ISSUE)
- Area and flow: construction and wiring (STUDY 5.1, 5.7): main.py L2973-L2988 builds STM; OP's STM registration
  gate (FH-05 branch 2); OP's ORDER PLACED alert text.
- Issue category (and categories examined): intended against actual; consistency across components. Examined also:
  flow and state (which gates remain in STM), failure handling (none involved), weakness (the alert text).
- Intended behaviour and source: IS-137 (SYS L642 "master switch; if false, OrderPlacer skips SmartTgt wiring");
  IS-138 (CL L1687 "master switch; if False, OrderPlacer skips register_trade"); IS-148 (STM ST12 L34
  "enabled=False or disable(): register/candle/reconnect all no-op"); IS-183 (OP L861-L862 "Smart TGT monitoring:
  ACTIVE (FIXED mode)" when `smart_on`, else "Smart TGT monitoring: disabled").
- Actual code path: main.py L2979 `enabled=True` (the same constructor reads `app_config.system.smart_tgt` for
  `volume_dependent_trails` L2986 and `max_modify_failures` L2987, not for `enabled`); STM L105 stores it and tests it
  at L167 (`start`), L254 (`register_trade`), L308 (`unregister_trade`), L340 (`on_reconnect`), L363
  (`_on_candle_close`); `disable()` L228-L231 is the only writer after construction and has no non-test caller (git
  grep of `.disable()` outside tests: none for STM); OP's gate L2204-L2208 tests the protocol, the manager and the
  config object, not `enabled`; the only code reader of the key on a trading path is OP L1746-L1750
  (`getattr(self._smart_tgt_config, "enabled", False)`) feeding the alert text OP L861-L862; the dashboard reads it
  for display (ops_dashboard/backend/services/capacity.py L127, L303-L308).
- Actual behaviour and effective value: committed SYS L642 `enabled: true` (FACT about the file). With true or false
  STM is enabled and OP's gate behaves the same; only the ORDER PLACED text changes. Production value UNKNOWN / NOT
  ESTABLISHED (SB-33).
- Evidence and reasoning: lead: P3-S001, P3-S011, P3-S012, P3-S017, P3-S028, P3-S097; A01 C36a; A02 K-28. Both
  configuration sources say a false switch makes OP skip the manager; neither STM nor OP's gate reads it, so the false
  case differs from intent. At the committed value the alert says monitoring is ACTIVE while STM can receive no trade
  on the committed wiring (SB-02).
- Result and classification: ISSUE. FACT (the wiring and the readers); HISTORICAL (the sources); INTERPRETATION (the
  effect at the committed value). KNOWN DEFECT: not considered: (a) fails (no mechanism reads the key at the gate or
  in STM).
- Severity or impact: the switch's own effect is Latent (it needs `enabled: false`, not the committed value). At the
  committed value the ORDER PLACED text states "ACTIVE" for trades that STM cannot receive (SB-02): an operator-
  awareness impact, so the finding is not minor.
- Owner: A11 (STM's own gates); A01 (main.py L2979); A10 (OP's gate and the alert text); A02 (the key); A14 for the
  alert's wording (cross-reference only).
- Cross-reference: P3-AP01; L1-004, L1-015; R-24 (SB-40); SB-02, SB-39.
- Depends on: none.
- Rama: whether the switch was meant to govern STM and the alert text would need Rama's intent (section 8, Q1).

##### SB-03 — BreakevenManager: never constructed (MATCH with a recorded conflict), and its registration gate cannot open even if wired (ISSUE with a MATCH part)
- Area and flow: BEM's reachability (STUDY 5.1, 5.3): OP FH-05 branch 1 (OP L2173-L2199); OP's unregister on exit
  (OP L2517-L2526); candle-close registration.
- Issue category (and categories examined): intended against actual; consistency across components; flow and state.
  Examined also: weakness (the per-strategy thresholds never reach BEM), failure handling (OP L2194-L2199).
- Intended behaviour and source: IS-158 (BEM L5 "Milestone-based SL advancement for LIMIT_TRIPLE trades."; BM1
  L12 "LIMIT_TRIPLE protocol only"; BM7 L18-L19 "Thresholds configurable per strategy"; usage L67-L68 "candle_store
  fires: mgr.on_candle_close(candle)"); IS-159 (OP L2173 "FIX-132 Item 8: register LIMIT_TRIPLE trades with
  BreakevenManager."; strategies/schema.py L103-L104 "Trailing SL (FIX-132 Item 8): milestone-based SL advancement ---
  Applies to LIMIT_TRIPLE protocol"). Later sources naming BEM: IS-169 (PATHS.md L408, in the section "S&R V2
  Phase B (SNR-V2, 27-Jun)" of L399: "Single SL owner | the structure-exit controller is the ONLY SL-leg writer — do
  NOT co-enable any `strategy.trailing_sl_enabled` (BreakevenManager stays dormant/unwired)"); IS-168 (EM
  L335-L338: "state: expected-absent", "NEVER constructed — 0 refs in main.py (X6); exits thread CLOSED. Census must
  flag as NEVER-CONSTRUCTED [expected]"); IS-161 (BEM L394-L396 "LATENT: main.py never constructs a
  BreakevenManager, so order_placer's reference is always None and register_trade() is never called").
- Actual code path: no non-test constructor or importer of BEM (searches of 1.1; `BreakevenManager(` appears only in
  tests; main.py has no reference); OP L577 `breakeven_manager: Optional[Any] = None`, stored L622; main.py
  L3061-L3087 passes none; gate OP L2174-L2179: protocol LIMIT_TRIPLE (true on every committed entry), manager not
  None (false), `getattr(fill_entry, "strategy_obj", None) is not None` (false for certain: `_FillEntry.__slots__`
  OP L498-L503 has no `strategy_obj`, so no instance can carry it), `trailing_sl_enabled` (absent from all 16
  strategy files; schema default False, strategies/schema.py L105). The candle store's close callbacks are registered
  only by STM (STM L151, L171) and main.py L3944 (`_persist_candle`), and orders/structure_exit_manager.py L150 (`register_on_candle_close(self.on_1m_close)`), which runs only when that manager is built (SYS L634 `structure_exit_enabled: false`); (corrected at check: AU3 check A, SB-03; RESOLUTION 6 (AU3)) Draft wording: «and main.py L3944 (`_persist_candle`);» nothing registers BEM's `on_candle_close`.
- Actual behaviour and effective value: BEM receives no trade by any route; even if constructed and passed to OP, the
  `strategy_obj` condition stays false, so the FIX-132 registration never happens and the `trailing_sl_*` values
  (read only at OP L2190-L2192) never reach BEM. OP's unregister (L2518-L2526) runs only with a manager (never).
- Evidence and reasoning: lead: P3-S007, P3-S053, P3-S055, P3-S057; A10 AL-06; A10 AX-07; A05 XC-06. Dormancy: the
  earlier activation sources (FIX-132) conflict with later texts that name BEM and state that it stays dormant or
  absent (PATHS.md L408; EM L335-L338); the later texts replace the activation intent: MATCH with a recorded conflict
  (A10 AX-07 reads the same texts for OP's reference). Added at check, as the decisive later naming sources for the MATCH part: IS-446 (the 24-Jul-2026 closure naming the breakeven manager), IS-448 (D4 Option B, earlier, OPEN), IS-449, IS-450 and IS-451 (C6 set: BEM "exits thread CLOSED", register IDs "X6, IA-P4-01 family"); they strengthen the writer's PATHS.md L408 (27-Jun) and EM L335-L338. (added at check: AU3 check A, SB-03; RESOLUTION 6 (AU3)) Gate: by the semantics of `__slots__` the guard can never hold,
  so BEM wired as FIX-132 describes would still receive nothing; a defect the code itself demonstrates: ISSUE.
- Result and classification: ISSUE with a MATCH part. FACT (no constructor; the slots); HISTORICAL (the sources).
  KNOWN DEFECT considered for the gate: (a) holds (the guard is implemented); (b) holds (`getattr(..., "strategy_obj",
  None)` is None for every `_FillEntry`); (c) fails (BEM is not constructed on the committed wiring); (d) fails (the
  later sources intend BEM to stay unwired, so the outcome does not contradict every intent source). Not given.
- Severity or impact: none at the committed wiring (BEM absent). The gate defect is Latent (it needs a constructed
  BEM, a wiring the committed set-up does not produce).
- Owner: A11 (BEM's reachability and registration side); A10 (the guard and `_FillEntry`; AL-06); A01 (wiring); A02
  (the strategy fields).
- Cross-reference: P3-AP20; FH-05 branch 1; L1-094, L1-068 (BEM part), L1-010 (`trailing_sl_*`), L1-087 (SB-41),
  R-53; SB-24, SB-32.
- Depends on: none.
- Rama: not needed for the static facts; whether BEM was meant to run only if Claude finds the later "stays dormant"
  texts insufficient (section 8, Q3).

##### SB-04 — SlBreachMonitor: never constructed, its "wired into the tick dispatcher" docstring is stale, and without a token map it would cache no price even if registered (ISSUE) (corrected at check: AU3 check A, SB-04; RESOLUTION 6 (AU3)) Draft wording: «never constructed (MATCH with a recorded conflict), its "wired into the tick dispatcher" docstring is stale, and without a token map it would cache no price even if registered (ISSUE with a MATCH part)»
- Area and flow: SBM's reachability and price source (STUDY 5.1, 5.4): main.py's tick dispatcher (L2964-L2971); SBM
  `__init__` L42-L67, `set_token_map` L69-L70, `on_tick` L82-L100, `_check_breaches` L102-L112.
- Issue category (and categories examined): intended against actual (documentation); consistency across components;
  flow and state. Examined also: weakness (the price source), failure handling (none reached).
- Intended behaviour and source: IS-163 (SBM L13 "Wired into the tick dispatcher in main.py alongside
  candle_store / shadow_tracker."; L14 "Receives tick dict {instrument_token, last_price, ...}."; L15 "Queries DB for
  open trades with exposed SL on a throttled interval (default 5s)."). Later sources naming SBM: IS-168 (EM
  L339-L342 "state: expected-absent", reason "zero importers repo-wide (IA-P4-01b)"); IS-171
  (docs/audit/integrity_audit_2026.md L2904: the docstring's "wired into the tick dispatcher in main.py" against "Zero
  importers repo-wide", marked "KNOWN IA-P4-01b (doc-claim)").
- Actual code path: no non-test importer or constructor (searches of 1.1: only tests/unit/test_fix134_sl_breach.py
  imports SBM); main.py L2964-L2969 `_tick_dispatcher` calls `candle_store.on_tick` and `shadow_tracker.on_tick`
  only, registered at L2971; SBM L63 starts `_token_map` empty; `on_tick` caches an LTP only when
  `self._token_map.get(token)` gives a symbol (L88-L90); only `set_token_map` (L69-L70) fills the map, and it has no
  non-test caller; `_check_breaches` skips a trade with no cached or no positive LTP (L112-L114).
- Actual behaviour and effective value: SBM never runs on the committed wiring; a constructed instance registered
  with the dispatcher would still cache no LTP and check no trade unless some code called `set_token_map`.
- Evidence and reasoning: lead: P3-S008, P3-S009, P3-S010, P3-S071, P3-S072; A05 XC-06; A01 M-44. Absence: the later registry (frozen 01-Aug-2026) names the module but gives only a registered finding ("zero importers repo-wide (IA-P4-01b)", EM L339-L342), which IS-451 L204-L206 distinguishes from "dormant-by-decision"; on the same date (01-Aug) the integrity audit records "OQ-P4-2: FIX-134 wire-or-delete, per half (IA-P4-01) — Rama's; the SL-monitor half is tick-feed-gated" (IS-452), an open question, not a replacement; the 24-Jul closure (IS-446) names the trailing stop, the breakeven manager and the structure-exit manager, not SBM; the 25-Jul feed decision (IS-450) does not name SBM. So the docstring's intended wiring (SBM L13) is not replaced, and the absence is a difference from it: ISSUE part, unresolved in the legacy records (OQ-P4-2 open; governed, per that line, by the feed decision's reopen trigger (a), a matter for Claude and Rama). A further stale text: IS-455 (EM L22-L23 "NOT YET BUILT"). (corrected at check: AU3 check A, SB-04; RESOLUTION 6 (AU3)) Draft wording: «Absence: the later registry (frozen 01-Aug-2026) names the module and records its absence as expected, replacing the docstring's wiring claim as to intended state: MATCH with a recorded conflict.» The docstring itself still states the wiring (a
  stale intent text, as A05 XC-06 records): ISSUE part. The token-map dependency is a code fact that would defeat the
  docstring's design even if registered: ISSUE part.
- Result and classification: ISSUE. FACT (no importer; (corrected at check: AU3 check A, SB-04; RESOLUTION 6 (AU3)) Draft wording: «- Result and classification: ISSUE with a MATCH part. FACT (no importer;» the dispatcher; the map); HISTORICAL (the
  sources). KNOWN DEFECT: for the docstring, not considered: (a) fails (no mechanism; wording). For the token map,
  considered: (a) holds (the LTP cache keyed by the map); (b) holds (with no `set_token_map` call no LTP is ever
  cached); (c) fails (SBM is not constructed); (d) holds (no source intends an empty map; the registry reason is a finding, not intent). Not given. (corrected at check: AU3 check A, SB-04; RESOLUTION 6 (AU3)) Draft wording: «(d) fails (the later registry intends SBM absent). Not given.»
- Severity or impact: none at the committed wiring; the token-map case is Latent (it needs a constructed and
  registered SBM).
- Owner: A11 (SBM); A01 (the dispatcher's wiring); A05 (the feed and the token map's producer, interface only); A15
  (the registry's references).
- Cross-reference: P3-AP27 (token-map part); L1-068 (SBM part), L1-009; SB-26 to SB-30, SB-32, SB-42.
- Depends on: none.
- Rama: whether SBM was meant to be wired is a Rama question (OQ-P4-2 shows it was open on 01-Aug-2026; section 8, Q3 as split at check; not asked). (corrected at check: AU3 check A, SB-04; AU3 check H.4-3; RESOLUTION 6 (AU3)) Draft wording: «- Rama: not needed for the static facts (section 8, Q3 covers whether either dormant class was meant to run).»

##### SB-05 — STM trail: the distance is an absolute value, so an adverse move produces an advancing stop beyond entry (BC-01) (ISSUE)
- Area and flow: STM's trail algorithm (STUDY 5.2): `_process_candle` L404-L415, `_compute_target_sl` L494-L530,
  `_modify_co_sl` L569-L574.
- Issue category (and categories examined): logic and calculation (sign, LONG and SHORT); intended against actual.
  Examined also: flow and state (the ratchet), consistency across components, weakness.
- Intended behaviour and source: IS-139 (SYS L643 "arm trailing once price moves this fraction toward target
  (0.5%)"; CL L1688 "fraction of entry price before first SL trail fires"); IS-140 (STM ST4 L17-L20 "Fixed-step
  trail algorithm: best_price tracked per trade (max for LONG, min for SHORT). steps_count = int((dist - trigger) /
  step). new_sl = entry * (1 + trigger + steps * step) for LONG. Only advance SL (never lower LONG SL; never raise
  SHORT SL)." — no sign is stated for "dist"); IS-184 (orders/structure_exit_manager.py L546-L547 "A LONG SL must
  sit below LTP, a SHORT SL above it — else the move would be an instant stop-out."). No test states the adverse
  case (1.3).
- Actual code path: STM L406 favourable price = high (LONG) or low (other); L408-L413 `best_price` = the first
  favourable price, then max (LONG) or min (SHORT); L508 `distance_pct = abs(best_price - entry_price) /
  entry_price`; L511 arms when `distance_pct >= trigger_pct`; L518 `steps_count = int((distance_pct - trigger_pct) /
  step_pct)`; L521-L524 LONG `new_sl = entry_price * (1.0 + trigger_pct + steps_count * step_pct)`, kept if above
  `current_sl`; L525-L528 SHORT symmetric; `_modify_co_sl` rounds (L570) and compares with `current_sl` only
  (L571-L574).
- Actual behaviour and effective value: with the committed trigger 0.005 and step 0.003 (SYS L643-L644; figures
  illustrative): LONG entry 1000, stop 990, highest high since registration 994: distance 0.006, steps 0, new stop
  1005.0, above `current_sl`, so it is sent as the new trigger: a sell stop above every price seen since entry. SHORT
  symmetric (lowest low at least 0.5 percent above entry gives a stop below entry). The broker's answer (an
  immediate trigger or a refusal) is not established (SB-31).
- Evidence and reasoning: lead: P3-S033 (binding correction BC-01, binding record Rev 1), P3-S030, P3-S031. The
  configuration text arms the trail on a move "toward target"; the code arms it on a move either way; the outcome
  places the stop on the wrong side of the price, the case that the structure-exit comment calls "an instant
  stop-out".
- Result and classification: ISSUE. FACT (the formula); INTERPRETATION (the outcome); HISTORICAL (the sources).
  KNOWN DEFECT considered: (a) holds (the trail computation handles the case); (b) holds (for every best price at
  least `trigger_pct` on the adverse side, the computed stop lies beyond entry and beats a protective `current_sl`:
  certain by arithmetic); (c) fails (no registrable trade on the committed wiring, SB-02); (d) contested (ST4 states
  no sign for "dist"; SYS L643 says "toward target"). Not given.
- Severity or impact: Latent (it needs a registrable CO trade, a wiring the committed set-up does not produce). Were
  it reachable, it would change a protective order.
- Owner: A11; A04 for the broker's handling (SB-31).
- Cross-reference: P3-AP03; BC-01; L1-091 (would-be behaviour); SB-06, SB-31, SB-36.
- Depends on: none.
- Rama: not needed (SYS L643 states the direction; section 8 lists none for this record).

##### SB-06 — STM trail: the new stop lands within one step of the best high or low and can lie beyond the candle's close; the trail path has no test of the side of the current price (ISSUE with a MATCH part)
- Area and flow: STM's trail algorithm and modify (STUDY 5.2): `_process_candle` L404-L423, `_compute_target_sl`
  L494-L530, `_modify_co_sl` L560-L574.
- Issue category (and categories examined): weakness; logic and calculation; consistency across components.
  Examined also: intended against actual (ST4), flow and state.
- Intended behaviour and source: IS-140 (ST4 L17-L20, the formula quoted in SB-05); IS-146 (STM L869 "G5b-style
  check: has price already crossed SL on the wrong side?", a test the code applies only at start-up); IS-184
  (orders/structure_exit_manager.py L545-L547 "WRONG-SIDE pre-check (root-cause; mirror smart_tgt_manager.py:861-878).
  A LONG SL must sit below LTP, a SHORT SL above it — else the move would be an instant stop-out.").
- Actual code path: STM L406 reads only the candle's high or low; the close is never read; no quote is read on the
  trail path (`quote_fn` is used only by `_startup_ltp_check`, L855); L518-L528 give, for a favourable move, a stop with `best_price - new_sl <= step_pct x entry_price` (within one step, inclusive; in exact arithmetic the stop could equal the best price) (corrected at check: AU3 check A, SB-06; RESOLUTION 6 (AU3)) Draft wording: «a stop with `best_price - new_sl < step_pct x entry_price`» (LONG; SHORT symmetric); `_modify_co_sl` compares the rounded
  stop with `current_sl` only (L571-L574).
- Actual behaviour and effective value: committed trigger 0.005, step 0.003 (figures illustrative): LONG entry 1000, a
  candle with high 1010 and close 1004: distance 0.010, steps 1, new stop 1008.0, above the close: a sell stop above
  the last traded price. The formula itself is ST4's (MATCH part, SB-36). Added at check (P3-M02, not cited in the draft): STM L518 truncates a binary floating-point quotient, so when (distance − trigger)/step is a whole number the step count can come out one short (entry 100.0, best 100.8 → (0.0079999…−0.005)/0.003 = 0.999… → steps 0 → stop 100.5, a full step below the best). This is a further ISSUE part of this record (logic and calculation: at an exact step multiple the stop is one step less advanced than ST4's formula gives in exact arithmetic; the error is on the side of a less advanced stop; latent); SB-36 excludes it. (added at check: AU3 check A, SB-06; RESOLUTION 6 (AU3))
- Evidence and reasoning: lead: P3-S031, P3-S032. The code's own start-up check and a later comment elsewhere in the
  codebase treat a stop on the wrong side of the price as a condition to test before sending; the trail path sends
  such a stop untested. The broker's answer is not established (SB-31).
- Result and classification: ISSUE with a MATCH part. FACT (the code path); INTERPRETATION (the outcome); HISTORICAL
  (the sources). KNOWN DEFECT considered: (a) fails (no mechanism tests the side of the price on the trail path). Not
  given.
- Severity or impact: Latent (it needs a registrable CO trade). Were it reachable, it would change a protective order.
- Owner: A11; A04 for the broker's answer.
- Cross-reference: P3-AP04; SB-05, SB-12, SB-31, SB-36.
- Depends on: none.
- Rama: whether a trailed stop may be placed beyond the last price would need Rama's intent (section 8, Q4).

##### SB-07 — Reconnect recompute: up to 390 candles of the token, including candles before the registration and synthetic ones, on the feed's thread at the first reconnect attempt, with no recovery from a failure part-way (ISSUE with a MATCH part)
- Area and flow: the reconnect chain (STUDY 5.2, 5.8): main.py L2992-L2994; data/live_feed.py L378-L424; STM
  `on_reconnect` L334-L352 and `_recompute_on_reconnect` L789-L828; CS `mark_reconnect` L219-L227, `get_candles`
  L211-L217, history size L77, synthetic candles L280-L287 and L332-L345.
- Issue category (and categories examined): flow and state; logic and calculation (the window of the best price);
  failure handling (a failure part-way); consistency across components (threads, synthetic candles). Examined also:
  intended against actual (ST7, ST13), weakness.
- Intended behaviour and source: IS-147 (STM ST7 L25-L26 "on_reconnect(ts): discard best_price, recompute from
  candle history ONCE per trade. Do NOT re-fire per-bar callbacks (G6/LF7)."; ST13 L35-L37 "Reconnect chaining owned
  by main.py. on_reconnect() must be called AFTER candle_store.mark_reconnect() (so partials are discarded before we
  recompute best_price from closed history)."); IS-140 (ST4 "best_price tracked per trade"); IS-179 (test
  L1102-L1103 "FIX-020: SmartTgtManager processes synthetic flat candles for SL trailing.").
  Added at check (missed intent sources): IS-445 (module_32 ST4 L81-L82 "highest_favorable = max across all candles since registration"; ST7 L143 "Fetch candles since registration from candle_store") states the window that the code departs from, and STM's own ST7 docstring (L25-L26) abbreviates the same specification without stating a different window; `_MAX_HISTORY_CANDLES`'s "LF14" (STM L65; locked LF14, docs/locked_decisions.yaml L2551-L2552 "In-memory candle history (deque, max 390)") sizes the store and does not state a recompute window; IS-443 (G6: "Backfill the cache via REST historical API for missed minutes ... Recompute trail SL once on reconnect from current candle history. Alert if gap > 10 minutes"). (added at check: AU3 check A, SB-07; RESOLUTION 6 (AU3))- Actual code path: the lambda calls `candle_store.mark_reconnect(ts)` and then `smart_tgt.on_reconnect(ts)` (main.py
  L2993), the order ST13 states (MATCH part); data/live_feed.py L378-L379 "Called on each reconnect attempt by
  KiteTicker", and the callback runs once per disconnect at the first attempt (L410-L414), before the feed's own gap
  check (L416-L424); STM L343-L344 snapshots the tracked ids and L351-L352 recomputes each in turn; L802 sets
  `best_price` to None; L804 reads `get_candles(token, n=390)` (the store keeps up to 500 closed candles per token,
  CS L77, with no filter by registration or entry time, and carry-forward synthetic candles, CS L280-L287,
  L332-L345); an empty history logs a WARNING and returns with `best_price` left None (L806-L811); otherwise the
  maximum high (LONG) or minimum low (other) becomes `best_price` (L819-L823) and a modify is sent synchronously
  (L827-L828) on the feed's callback thread, including STM's rate-limiter wait and the broker call. Neither method
  has a `try`; an exception (for example from the unwrapped CO-row read, STM L548, SS L2226) leaves the earlier
  trades recomputed, the failing one with `best_price` reset, the rest untouched, propagates out of the feed's handler
  (no `try` around L413-L414), skips its gap check, and is not retried because `_reconnect_notified` is already set
  (L411).
- Actual behaviour and effective value: a favourable extreme traded before the trade's entry (still in the token's
  history) can arm and step the trail as if the trade had seen it; with no history, the pre-disconnect best price is
  dropped and rebuilt from the next candle. Synthetic candles repeat the previous close and cannot create a new
  extreme. FACT about the code; runtime UNKNOWN / NOT ESTABLISHED.
  Added at check (failure part): an exception from the chain also skips the feed's own G6 "gap > 10 minutes" CRITICAL (data/live_feed.py L416-L424) for that reconnect, which G6 requires. (added at check: AU3 check A, SB-07; RESOLUTION 6 (AU3))- Evidence and reasoning: lead: P3-S044, P3-S045, P3-S046, P3-S047, P3-S103, P3-M05; A05 CA-05, CA-11; A01 C37. ST4
  tracks the best price "per trade"; the recompute's window is the token's history, not the trade's life. The order
  of the chain matches ST13; synthetic candles are processed as the FIX-020 test states.
- Result and classification: ISSUE with a MATCH part. FACT (the paths); INTERPRETATION (the effect of the window and
  of a failure). KNOWN DEFECT considered: (a) holds (the recompute handles the reconnect case); (b) holds for the
  window (whenever the token's history holds a more favourable pre-entry extreme, the maximum includes it); (c) fails
  (no registrable trade on the committed wiring); (d) holds (no intent source found supports a window wider than the trade's life: IS-445, ST4 L81-L82 and ST7 L143, "since registration"). Not given ((c) fails). (corrected at check: AU3 check A, SB-07; RESOLUTION 3.5) Draft wording: «(d) contested (ST7 says "from candle history" without a window; ST4 says "per trade"). Not given.»
- Severity or impact: Latent (it needs a registrable CO trade). Were it reachable, it could advance a protective stop
  on prices the trade never saw.
- Owner: A11 (the recompute); A05 (the store and the feed, CA-05, CA-11); A01 (the lambda).
- Cross-reference: P3-AP05; L1-005, L1-059, L1-060, R-43, M2 HA-03; SB-05, SB-08, SB-36.
- Depends on: none.
- Rama: not needed for the static facts.

##### SB-08 — STM threads and locks: two modifies of one trade can run at once and the last success handled wins in memory and in `smart_tgt_state`; unlocked `_inflight_futures` and `_enabled`; in-flight modifies after `stop()` (ISSUE)
- Area and flow: the asynchronous modify and STM's threads (STUDY 5.2, 5.8): executor STM L144-L147; `_submit_modify`
  L425-L458; `_drain_modify` L460-L478; `_flush_inflight` L480-L492; `_modify_co_sl` L536-L662; the reconnect path
  L827-L828; `stop` L206-L226; `disable` L228-L231.
- Issue category (and categories examined): flow and state; consistency across components (threads); intended
  against actual (ST9, the coalescing docstring); weakness. Examined also: failure handling.
- Intended behaviour and source: IS-152 (STM L426-L443, the `_submit_modify` docstring: "Net result: O(N) workers
  spawned, but at most one broker call per trade per drain cycle, always for the most recent target."); IS-140
  (ST4 "Only advance SL (never lower LONG SL; never raise SHORT SL)"); IS-149 (STM L639-L640 "The trail is a
  ratcheting operation (LONG SL only moves up, SHORT only down)"); IS-144 (STM ST9 L29 "Thread safety:
  threading.RLock guards _tracked and _enabled.").
  Added at check: the build specification states the intent the interleavings break: IS-445, test list L317-L318 "Concurrent modify attempts for same trade from candle + reconnect: serialized correctly (RLock)", and ST9 L171-L174 ("_on_candle_close acquires lock", "on_reconnect acquires lock"). (added at check: AU3 check A, SB-08 (2); RESOLUTION 6 (AU3))- Actual code path: (i) the executor has two workers (STM L144-L147); each candle with a new target sets
  `_pending_modify` and submits a worker (L444-L448); a worker pops the newest target and runs `_modify_co_sl`, whose
  broker call (L594-L600) holds no per-trade lock, so a later candle's worker can pop a newer target and call the
  broker for the same trade while the first call is in flight; the reconnect path calls `_modify_co_sl`
  synchronously on the feed's thread (L827-L828) alongside the workers. (ii) Each call tests its target against
  `current_sl` before sending (L571-L574), so both pass if both beat the old stop; the success path sets
  `info["current_sl"] = new_sl` (L624) and increments `trail_count` without re-testing the ratchet, and the UPDATE
  (L646-L652; SS L2286-L2292, no predicate) writes the same value; whichever success is handled last therefore wins
  in memory and in the row (for a LONG, the older and lower stop if its success is handled last). (iii)
  `_inflight_futures` is appended and reassigned in `_submit_modify` (L448-L452) and copied and reassigned in
  `_flush_inflight` (L487-L492) with no lock; a future appended between the copy and the reassignment is not waited
  for. (iv) `_enabled` is read without the lock at L167, L254, L308, L340 and L363, while only `disable()` writes it
  under the lock (L230-L231), against ST9; `disable()` has no non-test caller. (v) `stop()` waits at most 5 s
  (L217), then shuts the executor down with `cancel_futures=True` (L219) and clears `_tracked` (L222-L223); a modify
  still in flight may complete afterwards, find no entry and return (L620-L622), leaving the broker changed while
  memory is empty and the row holds the older stop. The `stop` docstring (STM L210-L213: "wait=True with a short timeout so any in-flight broker modify completes and the broker / DB stay consistent") contradicts L219 `wait=False, cancel_futures=True` (IS-456): a stale, contradicting intent text. (added at check: AU3 check A, SB-08 (1); RESOLUTION 6 (AU3))
- Actual behaviour and effective value: memory and `smart_tgt_state` can regress to an older target than the one sent
  later; which trigger the broker keeps is not established (SB-31). The reconciler's check 8 compares the row with
  the broker's trigger, alert only (ORC L1032-L1035, L4115-L4135; A12's), which is where such a divergence would
  surface.
- Evidence and reasoning: lead: P3-S049, P3-S100, P3-M04; the docstring's "at most one broker call per trade per
  drain cycle" holds per cycle but not across overlapping cycles with two workers, and the success path does not
  re-apply the ratchet that ST4 and H-6 rely on.
- Result and classification: ISSUE. FACT (the code paths); INTERPRETATION (the interleavings). KNOWN DEFECT considered:
  (a) holds (coalescing and the ratchet are implemented); (b) fails (the regression needs a particular order of two
  completions, so the outcome is not certain). Not given.
- Severity or impact: Latent (it needs a registrable CO trade). Were it reachable, it would affect the stored stop and
  the integrity of the trail's record (not minor).
- Owner: A11; A04 for the broker's ordering of two modifies (SB-31); A12 for check 8 (cross-reference only); AU7
  consolidates races across parts.
- Cross-reference: P3-AP06; SB-07, SB-13, SB-15, SB-31, SB-37.
- Depends on: none.
- Rama: not needed for the static facts.

##### SB-09 — STM terminal classification: eight reason substrings, including "order rejected" and "invalid order", end the trail silently (ISSUE)
- Area and flow: STM's handling of a refused modify (STUDY 5.2, 5.5): `_modify_co_sl` L664-L680;
  `_is_terminal_order_error` L699-L725; `unregister_trade` L302-L318.
- Issue category (and categories examined): failure handling; consistency across components (the reconciler's
  markers); intended against actual (what "terminal" means). Examined also: weakness (logging level), flow and state.
- Intended behaviour and source: IS-150 (STM L701-L706 "FIX-045: Detect if error indicates order is in terminal
  state. Terminal errors mean the order is already complete/cancelled and cannot be modified. These should trigger
  unregister, not retry. Transient errors (500, timeout, rate limit) should still retry."; test
  tests/unit/test_smart_tgt_manager.py L1733-L1734 "FIX-045: Terminal error (order already complete) → trade
  unregistered, no retry.").
- Actual code path: STM L711 lower-cases the reason; L714-L723 list "already complete", "already cancelled", "already
  executed", "order complete", "order cancelled", "order rejected", "order not found", "invalid order"; L725 any
  substring match; L666-L680 a match logs at INFO ("SL modification rejected — order already terminal", L675-L678)
  and calls `unregister_trade` (L679), which removes the trade from memory and deletes its row (L314-L316); the
  reason is `str(exc)` of the broker call (ZA L1141-L1147).
- Actual behaviour and effective value: a refusal whose text contains "invalid order" or "order rejected" for a cause
  other than the order's terminal state (for example a refused trigger value) is treated as terminal: the trail ends,
  the row is deleted (so no restart recovers it), and only an INFO line records it, while the cover order may remain
  live with its last trigger. The broker's actual reason texts are not established (SB-31).
- Evidence and reasoning: lead: P3-S039; A04 CS-04. The docstring limits "terminal" to an order already complete or
  cancelled; two of the eight substrings are not limited to that state. The reconciler classifies with its own,
  different markers (A12's; A04 CS-04).
- Result and classification: ISSUE. FACT (the list and the path); INTERPRETATION (the over-broad match); the runtime
  texts UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT considered: (a) holds; (b) fails (whether a non-terminal refusal
  carries one of the substrings depends on broker texts that are not established). Not given.
- Severity or impact: Latent (it needs a registrable CO trade). The end of a trail recorded only at INFO affects
  operator awareness, so it is not minor.
- Owner: A11 (the keywords); A12 (the reconciler's markers); A04 (the untyped `reason`, OA-20).
- Cross-reference: P3-AP07; L1-044; SB-16, SB-31, SB-25 (BEM classifies nothing).
- Depends on: none.
- Rama: not needed for the static facts.

##### SB-10 — STM takes its own "order" token and the adapter takes a second one for the same modify; the two wait failures are handled differently (ISSUE)
- Area and flow: the pacing of the trail's modify (STUDY 5.2, 5.8): STM L576-L589 and L592-L615; ZA L254-L257,
  L1127-L1128; RL L177-L246; main.py L2348, L2385, L2985.
- Issue category (and categories examined): consistency across components; failure handling; intended against
  actual. Examined also: weakness (double consumption), flow and state.
- Intended behaviour and source: IS-151 (STM L111-L115 "Acquire from the "order" bucket before every
  modify_order call so the trail paces itself alongside fresh placements/cancels owned by OrderPlacer."; STM
  L576-L580 "acquire() blocks until a token is available; on timeout (BrokerRateLimitError) we skip this trail tick
  and let the next candle close retry. The ratchet semantics (LONG SL only moves up, SHORT only down) make skipping a
  tick safe").
- Actual code path: one RateLimiter object is built (main.py L2348) and passed to the adapter (main.py L2385) and to
  STM (main.py L2985); STM L583 `self._rl.acquire("order")`, and any exception there logs a WARNING and returns
  (L584-L589) with no failure count; the adapter's live `modify_order` then calls
  `self._rl.acquire(_CATEGORY_MAP["modify_order"])` (ZA L1128; category "order", ZA L257) outside its `try`
  (ZA L1130), so a `BrokerRateLimitError` or `RateLimitAbortedError` there (RL L215, L239) raises into
  STM's `except` (L601-L615), which counts a failure and can reach the CRITICAL threshold (L614).
- Actual behaviour and effective value: each trail consumes two "order" tokens; a wait failure in STM's own acquire
  skips silently, the same failure one call later counts towards the CRITICAL threshold.
- Evidence and reasoning: lead: P3-S038; A04 RL-04. The comment's design ("acquire ... before every modify_order
  call", skip on timeout) is met at STM's own call; the adapter's acquire, which the comment does not mention,
  doubles the consumption and turns the same wait failure into a counted failure.
- Result and classification: ISSUE. FACT (the calls); INTERPRETATION (the double consumption and its effect). KNOWN
  DEFECT considered: (a) holds; (b) holds for the double consumption (two tokens on every live trail, certain); (c)
  fails (no registrable trade on the committed wiring); (d) contested (the comment asks for pacing, which a double
  token still gives, at twice the cost). Not given.
- Severity or impact: Latent (it needs a registrable CO trade).
- Owner: A11 (STM's own acquire); A04 (the bucket's accounting, RL1).
- Cross-reference: P3-AP08; L1-047; SB-16.
- Depends on: none.
- Rama: not needed.

##### SB-11 — The trail is sent as a "regular" modify of the cover order's entry id (static ISSUE; the broker's answer UNKNOWN / NOT ESTABLISHED)
- Area and flow: the trail's broker call (STUDY 5.2; FH-38 cited only): STM L547-L560 and L592-L600; SS
  L2216-L2236; ZA L1084-L1155; OP L4662-L4675 (the CO ENTRY row); CO L122-L135 (cited only).
- Issue category (and categories examined): intended against actual; consistency across components (the A04
  contract). Examined also: failure handling (refusals: SB-09, SB-16), flow and state.
- Intended behaviour and source: IS-141 (STM ST1 L11 "Trail via CO trigger_price modification, not
  cancel-replace (P8_P13)"; SS L2220-L2224 "Return the CO ENTRY order row ... Used by SmartTgtManager to look up the
  broker_order_id for CO trigger_price modification."); IS-173 (CO L27-L28 "OPC2 -- CO uses variety="co",
  order_type="SL", trigger_price=sl_price. ... SL is embedded in CO (no separate SL order)."); IS-175 (ZA L1092
  "Modify price/qty of a pending order.", no variety stated).
- Actual code path: SS L2226-L2235 selects the row with `leg = 'ENTRY' AND variety = 'co'` (`LIMIT 1`); OP
  L4662-L4675 writes that row for a CO entry (`leg="ENTRY"`, `order_type="SL"`, `variety="co"`, the entry's broker
  id); STM L594-L600 calls `modify_order(broker_order_id=co_order_id, trigger_price=new_sl, symbol=symbol)`;
  `modify_order` has no variety parameter (ZA L1084-L1091) and sends `variety="regular"` (ZA L1130-L1136).
- Actual behaviour and effective value: every trail request is a "regular" modify of the cover order's entry id
  carrying the new trigger. Whether the broker accepts it and whether it moves the cover order's stop (and whether
  that stop has an id of its own) is UNKNOWN / NOT ESTABLISHED (SB-31; A11-U-12).
- Evidence and reasoning: lead: P3-S037, P3-S109, P3-S110, P3-S111, P3-S112; A04 OA-22. The cover order's variety
  stated by CO's own docstring is "co"; the modify sends "regular". CO L122-L135 (the cover order's built-in stop) is
  cited only (D-49, D-52 D1); its A10 facts are not re-audited.
- Result and classification: ISSUE (static), with the runtime part UNKNOWN / NOT ESTABLISHED. FACT (the call);
  HISTORICAL (the sources). KNOWN DEFECT considered: (a) holds; (b) fails (the outcome depends on the broker's answer,
  not established); (c) fails (no registrable trade). Not given.
- Severity or impact: Latent (it needs a registrable CO trade).
- Owner: A11 (the trail's call); A04 (the variety of `modify_order`, OA-22); A10 (CO activation; FH-38 cited only).
- Cross-reference: P3-AP09; L1-035, R-44; FH-38 (cited only, D-49, D-52 D1); SB-31, SB-09.
- Depends on: none.
- Rama: not needed (broker evidence, not intent, is missing).

##### SB-12 — STM start-up LTP check: it writes and changes nothing, and reads a 0.0 quote as a price (LONG CRITICAL, SHORT "OK") (ISSUE)
- Area and flow: STM start-up (STUDY 5.2, 5.6): `start` L161-L204 calls `_startup_ltp_check` L834-L896 for every
  recovered row; `quote_fn` is the adapter's `get_quote` (main.py L2978; ZA L1730, L1787).
- Issue category (and categories examined): failure handling; logic and calculation (a 0.0 price); intended against
  actual. Examined also: weakness (alerting), flow and state.
- Intended behaviour and source: IS-146 (STM ST8 L27-L28 "start(): reads smart_tgt_state table, repopulates
  _tracked, runs optional startup LTP check per recovered trade."; L836-L837 "ST8: On restart, verify LTP is not past
  the stored SL on the wrong side."; L869 "G5b-style check: has price already crossed SL on the wrong side?"); the
  CRITICAL text L877-L879 "flagging for reconciler review -- NOT modifying CO".
  Added at check: IS-445, module_32 ST8 L160-L162 "Log CRITICAL, mark trade for reconciler review. Do NOT modify CO." and its test L304-L305 "CRITICAL logged, trade flagged for reconciler, no CO modify": the code marks nothing, so the CRITICAL text "flagging for reconciler review" (L878) claims a flag the specification required and the code does not write; this supports (d) holds. IS-444 (G5b) is context only (the reconciler's decision). (added at check: AU3 check A, SB-12 (2); RESOLUTION 6 (AU3))- Actual code path: L855-L862 take `float(quote.last_price)` with no test for 0.0 (the adapter turns an absent price
  into 0.0, ZA L1787); L870-L873 `wrong_side` is `ltp <= current_sl` (LONG) or `ltp >= current_sl` (SHORT: L872 tests `direction == "SHORT"` explicitly; a direction other than "LONG" or "SHORT" is never "wrong side" and logs "OK", L892-L896); (corrected at check: AU3 check A, SB-12 (1); RESOLUTION 6 (AU3)) Draft wording: «`ltp <= current_sl` (LONG) or `ltp >= current_sl` (other);» a wrong
  side logs CRITICAL (L876-L880) and calls `on_critical_failure` if set (L881-L891; main.py passes none, L2973-L2988);
  otherwise INFO "startup check OK; resuming trail" (L892-L896); the function writes nothing and the trail resumes in
  both cases.
- Actual behaviour and effective value: a 0.0 quote makes every LONG trade's stop look breached (CRITICAL) and every
  SHORT trade's "OK"; a real breach is only a log line; "flagging for reconciler review" writes no flag that the
  reconciler could read.
- Evidence and reasoning: lead: P3-S019, P3-S020, P3-S021; A04 RD-12. The docstring asks for a verification; the code
  logs, writes nothing and resumes; a 0.0 read as a price gives wrong verdicts.
- Result and classification: ISSUE. FACT (the path); INTERPRETATION (the verdicts). KNOWN DEFECT considered: (a)
  holds; (b) holds for the 0.0 case (certain verdicts by comparison); (c) fails for the rows (a wiring the documented set-up does not produce: recovered rows, which the committed wiring never writes, SB-02) and is "not established" for the 0.0 quote (a server answer whose form is not established, SB-33); the same outcome; (corrected at check: AU3 check A, SB-12; RESOLUTION 3.5) Draft wording: «(c) fails (it needs recovered rows, which the committed wiring never writes, SB-02, and a 0.0 quote for a held symbol, not established, SB-33);» (d) holds (a 0.0
  read as a price does not "verify LTP"). Not given.
- Severity or impact: Latent (it needs recovered rows). It affects operator alerts (a false CRITICAL or a false "OK"),
  so it is not minor.
- Owner: A11; A04 (the quote convention, RD-12).
- Cross-reference: P3-AP10; L1-040; SB-13, SB-16, SB-33.
- Depends on: none.
- Rama: not needed.

##### SB-13 — STM restore trusts every `smart_tgt_state` row, and the shutdown and start-up windows let an exit fill leave the row of a closed trade (ISSUE)
- Area and flow: tracking and restore (STUDY 5.6): STM `start` L161-L204, `stop` L206-L226, `unregister_trade`
  L302-L318; OP's exit-fill unregister L2488-L2515; main.py shutdown order L1747-L1776 and start order L3952-L3977;
  EC step 3 (EC L172-L189; deploy/cron/trading-system.cron L99-L100, 15:50 Monday to Friday).
- Issue category (and categories examined): flow and state; failure handling; intended against actual. Examined also:
  consistency across components (start and shutdown order), weakness.
- Intended behaviour and source: IS-156 (SCH L707-L709 "Per-trade trailing SL state for SmartTgtManager crash
  recovery (ST15). One row per active tracked trade. Deleted when trade is unregistered. Repopulated on restart to
  resume trailing from last known SL level."); IS-148 (STM ST11 L32-L33 "stop() unregisters callback, clears
  _tracked (preserves DB)."); IS-146 (ST8 L27-L28).
- Actual code path: `start()` reads every row (STM L173; SS L2306 `SELECT * FROM smart_tgt_state`) and re-tracks each
  (L175-L196) with no check of the trade's status, of a CO ENTRY order or of the direction; the only test is the
  start-up LTP check (SB-12). Shutdown: `smart_tgt.stop()` (main.py L1753) runs before the reconciler's stop (L1762)
  and the order monitor's stop (L1774); after `stop()` clears `_tracked` (STM L222-L223), an exit fill handled by OP
  calls `unregister_trade` (OP L2509), which returns False at STM L312-L313 without the DELETE, so the closed trade's
  row survives (the `sl_trail_count` copy, OP L2489-L2506, still runs). Start-up: `smart_tgt.start()` (main.py L3976,
  no `try`) runs after the order monitor (L3960), the reconciler (L3961) and the signal pipeline (L3974-L3975) have
  started, so an exit fill handled in that window finds the trade untracked and leaves the row in the same way; the
  following `start()` re-tracks it. A re-tracked closed trade is trailed on its token's candles; a modify of its
  terminal cover order is refused and either matches a terminal substring (unregister, SB-09) or counts towards
  CRITICAL (SB-16). EC step 3 at 15:50 deletes rows whose trade is not OPEN or PARTIAL (EC L183-L187).
- Actual behaviour and effective value: memory, the row and the trade's status can diverge across a stop and a
  start; a closed trade can be trailed until a refusal unregisters it or the 15:50 cleanup removes its row.
- Evidence and reasoning: lead: P3-S017, P3-S018, P3-S029, P3-M01; A03 Q-12; A03 U-06. The schema header promises one
  row per active tracked trade; the windows produce rows of inactive trades, and the restore does not test activity.
- Result and classification: ISSUE. FACT (the paths and orders); INTERPRETATION (the windows' effect). KNOWN DEFECT
  considered: (a) holds (the restore is implemented); (b) fails (a leftover row needs an exit fill inside a window,
  not certain). Not given.
- Severity or impact: Latent (it needs registered trades, none on the committed wiring). It concerns recovery and
  restart, so it is not minor.
- Owner: A11; A01 (the start and shutdown order in main.py); A12 (the EOD rule).
- Cross-reference: STUDY 5.6; P3-AP12 (window part); L1-026, L1-031, R-30; SB-09, SB-12, SB-14, SB-15, SB-16.
- Depends on: none.
- Rama: not needed.

##### SB-14 — STM changes memory before unwrapped store calls at registration and unregistration; a failed trail persist is logged and swallowed by design (ISSUE with a MATCH part)
- Area and flow: STM's persistence (STUDY 5.2, 5.6): `register_trade` L237-L300; `unregister_trade` L302-L318; the
  trail's success path L617-L662; OP's handlers L2232-L2240 and L2508-L2515.
- Issue category (and categories examined): failure handling; flow and state; consistency across components (memory
  against the row). Examined also: intended against actual (ST3, ST5, ST15), weakness.
- Intended behaviour and source: IS-148 (STM ST3 L15-L16 "register_trade() / unregister_trade(): add/remove from
  _tracked dict and smart_tgt_state table. ValueError on dup register."); IS-156 (SCH L708 "Deleted when trade is
  unregistered."); IS-149 (STM ST5 L21-L22 "Ghost SL fix: modify broker first; update _tracked + DB only on
  confirm."; H-6, STM L636-L644, quoted in SB-37).
- Actual code path: registration adds the memory entry under the lock (STM L259-L280) and then runs the INSERT
  (L282-L295) outside any `try`; an INSERT failure propagates to OP L2232, which logs CRITICAL
  "order_placer.smart_tgt_register_failed" (L2233-L2239) and does not re-raise; the trade stays tracked in memory with
  no row, so it is trailed now and forgotten at the next restart; a repeat registration of it would raise ValueError
  (L260-L264). Unregistration deletes the memory entry (L314) and then runs the DELETE (L316) outside any `try`; a
  failure propagates to OP L2510-L2515 (ERROR); the row survives and the next `start()` re-tracks a trade that has
  exited (SB-13). A trail success changes memory (L619-L629) before the UPDATE, whose failure is logged as ERROR
  "SMART_TGT_TRAIL_DB_PERSIST_FAILED" and swallowed (L645-L662), as H-6 states (MATCH part).
- Actual behaviour and effective value: memory and the row diverge on a store failure at registration or
  unregistration; the trail persist follows its stated design.
- Evidence and reasoning: lead: P3-S022, P3-S023, P3-S024, P3-S025, P3-S040, P3-S105; A03 Q-12. ST3 pairs each memory
  change with the table; the code makes the memory change first and does not undo it when the store call fails.
- Result and classification: ISSUE with a MATCH part. FACT. KNOWN DEFECT considered: (a) holds; (b) fails (it needs
  a store failure, not certain). Not given.
- Severity or impact: Latent (it needs registered trades). It concerns recovery and the trail's record, so it is not
  minor.
- Owner: A11; A03 (the store methods); A10 (OP's handlers).
- Cross-reference: P3-AP12; L1-026; R-30; SB-13, SB-37.
- Depends on: none.
- Rama: not needed.

##### SB-15 — `smart_tgt_state` UPDATE and DELETE carry no from-state predicate or row-count check; eod_cleanup step 3 deletes rows of trades that are not OPEN or PARTIAL, including non-terminal ones (ISSUE)
- Area and flow: the writes to `smart_tgt_state` (STUDY 5.6): SS L2274-L2302; STM L645-L662 and L316; EC L8 and
  L172-L189; schedule deploy/cron/trading-system.cron L99-L100.
- Issue category (and categories examined): flow and state; consistency across components (the cleanup against STM);
  failure handling (no row count). Examined also: intended against actual, weakness.
- Intended behaviour and source: IS-156 (SCH L707-L709, quoted in SB-13); IS-157 (EC L8 "3. Delete orphaned
  smart_tgt_state rows"); IS-149 (H-6).
- Actual code path: SS L2286-L2292 `UPDATE smart_tgt_state SET current_sl = ?, trail_count = ?, last_trail_ts = ?,
  best_price = ? WHERE trade_id = ?` and SS L2300 `DELETE FROM smart_tgt_state WHERE trade_id = ?`, with no
  from-state predicate; STM checks no row count (L645-L662, L316). EC L184-L186 `DELETE FROM smart_tgt_state WHERE
  trade_id NOT IN (SELECT trade_id FROM trades WHERE status IN ('OPEN', 'PARTIAL'))`, at 15:50 on trading days; the
  trades CHECK allows EXITING ("transitional state set by kill_switch hard_kill while a MARKET exit is in flight", SCH
  L155-L161), UNKNOWN_IN_FLIGHT, PENDING and PENDING_FILL, whose rows the predicate deletes as well.
- Actual behaviour and effective value: a late trail's UPDATE can overwrite a more advanced stored stop (SB-08); after
  the cleanup removes the row of a trade STM still tracks, STM keeps trailing from memory and its UPDATE and DELETE
  match nothing, silently; after a restart the trade is not recovered.
- Evidence and reasoning: lead: P3-S049, P3-S050, P3-S051, P3-S089, P3-S090, P3-S091; A03 U-06; A03 Q-09. "Orphaned"
  in EC L8 is not defined; the predicate treats every status other than OPEN and PARTIAL as orphaned, while the
  schema header keeps one row per active tracked trade.
- Result and classification: ISSUE. FACT (the statements); INTERPRETATION (the effects). KNOWN DEFECT considered: (a)
  holds; (b) holds for the cleanup (a row of an EXITING or UNKNOWN_IN_FLIGHT trade is deleted for certain); (c) fails
  (no row exists on the committed wiring, SB-02); (d) contested ("orphaned" is undefined). Not given.
- Severity or impact: Latent (it needs registered trades). It concerns recovery, so it is not minor.
- Owner: A11 (STM's reliance on the rows); A12 (the EOD rule, U-06, and the script scripts/eod_cleanup.py, cross-reference only: the Master System Investigation Index lists `eod_cleanup.py` under A12, index L311; A19 is testing, index L224-L228); A03 (the statements) (corrected at check: AU3 check A, SB-15; AU3 check G point 9; RESOLUTION 6 (AU3)) Draft wording: «A12 (the EOD rule, U-06); A03 (the statements); A19 (the script, cross- reference only)».
- Cross-reference: P3-AP13; L1-031; L1-025 (added side, disposition in AU5); SB-08, SB-13.
- Depends on: none.
- Rama: not needed.

##### SB-16 — STM's CRITICAL threshold has no wired callback and STM has no notifier: the "alert" is a log line; the no-CO-row failure never reaches the threshold test (ISSUE)
- Area and flow: STM's failure alerting (STUDY 5.2): `_maybe_fire_critical` L767-L783; failure paths L549-L558,
  L601-L615, L682-L697; main.py L2973-L2988; core/logger.py L33.
- Issue category (and categories examined): failure handling; intended against actual; weakness (operator alerts).
  Examined also: consistency across components (where alerts are sent), flow and state (the counter).
- Intended behaviour and source: IS-145 (STM ST10 L30-L31 "3 consecutive modify failures -> CRITICAL log +
  on_critical_failure. Successful modify resets counter."; STM L540 "Failure tracked per-trade; 3 consecutive ->
  CRITICAL + callback."; SYS L646 "CRITICAL alert after this many consecutive modify failures"); IS-183
  (core/logger.py L33 "Does not send alerts (handled by alerts/telegram_notifier.py)").
  Added at check: IS-445, module_32 test list L326-L327 "Trade with no matching CO broker_order_id -> log ERROR, flag trade, do not retry indefinitely" (the no-CO-row case). (added at check: AU3 check A, SB-16; RESOLUTION 6 (AU3))- Actual code path: STM L771 `if failures >= self._max_modify_failures` logs CRITICAL (L772-L776) and calls
  `on_critical_failure` when set (L777-L783); main.py L2973-L2988 passes no `on_critical_failure` (default None, STM
  L94) and the constructor takes no notifier (STM L86-L99); the test is repeated on every failure at or above the
  threshold (no latch), so each further failure logs CRITICAL again; the no-CO-row path increments the counter
  (L549-L553) and logs ERROR (L554-L557) without calling `_maybe_fire_critical`.
- Actual behaviour and effective value: committed `max_modify_failures: 3` (SYS L646; FACT about the file). An
  operator receives nothing from STM itself; whether any log watcher forwards CRITICAL lines is outside AU3's files
  (A14) and not established here. A trade whose CO row is missing fails on every candle with ERROR lines only. Against IS-445 the code flags nothing and retries on every later candle whose target beats `current_sl` (which never advances): an intended-against-actual part, not only "never reaches the threshold test". (added at check: AU3 check A, SB-16; RESOLUTION 6 (AU3))
- Evidence and reasoning: lead: P3-S043, P3-S052. ST10 and the configuration comment describe an alert and a
  callback; the wiring supplies neither, and the logger states that it sends no alerts.
- Result and classification: ISSUE. FACT (the wiring and the paths); HISTORICAL (the sources). KNOWN DEFECT
  considered: (a) holds (the threshold is implemented); (b) holds (with no callback wired the threshold yields only
  log lines, certain); (c) fails (no registrable trade on the committed wiring); (d) holds (ST10 and SYS L646 state
  an alert and a callback). Not given.
- Severity or impact: Latent (it needs a registrable CO trade). It concerns operator alerts and the detection of a
  stop that cannot be trailed, so it is not minor.
- Owner: A11; A01 (the constructor's wiring); A14 (alerting, cross-reference only).
- Cross-reference: P3-AP14; SB-09, SB-10, SB-12, SB-40.
- Depends on: none.
- Rama: not needed.

##### SB-17 — OP's comment "smart_tgt tolerates 0 (LTP lookup fallback)" against STM, which has no such fallback: a trade registered with token 0 is never trailed (ISSUE)
- Area and flow: FH-05 branch 2, the token passed at registration (OP L2212-L2221); STM `register_trade` L237-L300,
  `_on_candle_close` L358-L373, `_recompute_on_reconnect` L804-L811.
- Issue category (and categories examined): intended against actual (the comment against STM); consistency across
  components; weakness (silent). Examined also: flow and state, failure handling.
- Intended behaviour and source: IS-154 (OP L2221 "cache miss; smart_tgt tolerates 0 (LTP lookup fallback)");
  IS-140 (STM ST6 L23-L24 "candle_store fires fn(CandleData) for all symbols. Filter by instrument_token.").
- Actual code path: OP L2212-L2221 sets `token = 0` when no instrument cache is set or the lookup raises; STM stores
  the token unchecked (L268; SS L2259 inserts it); the candle filter keeps a trade only when
  `info["instrument_token"] == candle.instrument_token` (L366-L370), which no instrument's candle satisfies for
  token 0; the recompute reads `get_candles(0, ...)`, gets nothing and logs a WARNING (L804-L811); STM reads a quote
  only in `_startup_ltp_check` (L855): there is no LTP lookup on the trail path; the registration's INFO line
  (L296-L300) does not show the token.
- Actual behaviour and effective value: a CO trade registered with token 0 is tracked and persisted but never
  trailed, with no message saying so.
- Evidence and reasoning: lead: P3-S014; A10 AL-06; A05 IN-02 (Open Issues Register A05-02, cited only). The comment
  promises a fallback that STM does not implement.
- Result and classification: ISSUE. FACT (the paths); HISTORICAL (the comment). KNOWN DEFECT considered: (a) fails
  (no mechanism handles a 0 token; the fallback the comment names does not exist). Not given.
- Severity or impact: Latent (it needs a registrable CO trade and a cache miss).
- Owner: A10 (the comment and the token lookup in OP); A11 (STM's behaviour); A05 (the instrument cache).
- Cross-reference: P3-AP15; FH-05 branch 2; L1-094; SB-02.
- Depends on: none.
- Rama: not needed.

##### SB-18 — STM rounding: the two docstrings disagree on direction (the code follows L731-L732); STM's own fallback tick is the literal 0.05; the three classes' tick guards differ (ISSUE with MATCH parts)
- Area and flow: tick rounding of the trailed stop (STUDY 5.2, 5.8): STM L57 (imports), `_modify_co_sl` L542-L545
  and L569-L574, `_round_sl_to_tick` L727-L765; ZA L1105-L1113; BEM `_tick_for` L104-L112; SBM `_tick_for`
  L72-L80; orders/price_math.py L27.
- Issue category (and categories examined): intended against actual (conflicting docstrings); logic and calculation
  (rounding direction, guards); consistency across components (the literal against DEFAULT_TICK; the adapter's
  snap). Examined also: weakness (NaN and infinite ticks).
- Intended behaviour and source: IS-142 (STM L542-L545 "Directional round (ceil for LONG, floor for SHORT) so
  tick-snap always tightens SL -- never retreats below current_sl. If rounding collapses the advance to a no-op, skip
  the modify silently."); IS-143 (STM L731-L734 "LONG: round DOWN (conservative - less likely to trigger
  prematurely) SHORT: round UP (conservative - less likely to trigger prematurely) Fallback to tick=0.05 with WARNING
  if instrument_cache unavailable."; test L1584-L1585 "FIX-044: LONG SL rounds DOWN to tick (conservative
  rounding)."); IS-153 (STM L125-L128, the instrument cache is wired "so the broker does not reject every update
  with "invalid trigger_price""); IS-175 (ZA L1093-L1096 "`symbol` (when given) lets the adapter snap price +
  trigger_price to the instrument tick").
- Actual code path: STM L57 imports `_round_down_to_tick` and `_round_up_to_tick` from broker/slippage_engine; L739
  reads the cached tick; `tick_size <= 0` (L740-L741) or an exception (L742-L743) gives None, and None becomes the
  literal 0.05 with a WARNING (L746-L751); LONG rounds down (L754-L755), any other direction up (L756-L757);
  `_modify_co_sl` then compares the rounded stop with `current_sl` and skips a non-advance (L571-L574). A NaN tick
  passes `tick_size <= 0` and reaches the helper; +inf passes too. Added at check (consequences): by Decimal semantics (broker/slippage_engine.py L154-L158, L168-L172) a quiet-NaN tick yields a NaN stop, which passes both comparisons at STM L571-L574 (comparisons with NaN are false) and is sent to the adapter, whose snap skips it (`trigger_price > 0` is false for NaN, ZA L1113); a +inf tick gives `Decimal(x)/Infinity = 0` and then `0 * Infinity`, which raises `decimal.InvalidOperation` out of `_round_sl_to_tick` (no `try`), caught only by `_drain_modify`'s catch-all (STM L470-L478) on the asynchronous path and uncaught on the reconnect path (STM L827-L828; SB-07). A direction other than "LONG"/"SHORT" is rounded up (L756-L757) and passes neither comparison at L571-L574. The data shape stays UNKNOWN (SB-33). (added at check: AU3 check A, SB-18; RESOLUTION 6 (AU3)) BEM and SBM use `tick if tick and tick > 0 else
  DEFAULT_TICK` (BEM L110; SBM L78), which rejects NaN and lets +inf through; DEFAULT_TICK is 0.05
  (orders/price_math.py L27). The adapter re-snaps the trigger to the nearest tick when given the symbol (ZA
  L1108-L1113).
- Actual behaviour and effective value: the code follows L731-L732 (LONG down, SHORT up) and the FIX-044 test; the
  "never retreats below current_sl" promise of L542-L545 is kept by the comparison after rounding, not by the
  rounding direction (MATCH parts). The docstring at L542-L545 states the opposite direction (ISSUE part). The
  literal 0.05 equals DEFAULT_TICK at the baseline but is a separate value.
- Evidence and reasoning: lead: P3-S041, P3-S042, P3-S107, P3-S108; A04 CG-11, CG-27; A09 PD-02; A05 IN-03. Two
  docstrings in one file conflict; the later-numbered FIX-044 text and its test match the code, but neither names
  and replaces the other.
- Result and classification: ISSUE with MATCH parts. FACT. KNOWN DEFECT: not considered: (a) fails (no mechanism; a
  wording conflict). For the NaN tick: (a) fails (no mechanism handles a NaN tick: the `<= 0` guard does not reject it), not given; the data shape is not established (SB-33). (corrected at check: AU3 check A, SB-18; RESOLUTION 6 (AU3)) Draft wording: «For a NaN tick the data shape is not established (SB-33).»
- Severity or impact: at the committed values the docstring conflict changes no protective order; the NaN and +inf
  cases are Latent (they need cache values not established).
- Owner: A11; A04 (the slippage helpers, CG-11; the adapter's snap, CG-27); A09 (DEFAULT_TICK, PD-02); A05 (the
  cache's values, IN-03).
- Cross-reference: P3-AP11; L1-053, L1-062, L1-083, R-42; SB-33.
- Depends on: none.
- Rama: not needed.

##### SB-19 — The per-strategy `smart_tgt_*` fields are read by no code, while the `smart_tgt_state` comments name them as the source and the loader's docstring says per-strategy values are not supported (ISSUE with a MATCH part) (corrected at check: AU3 check A, SB-19; RESOLUTION 6 (AU3)) Draft wording: «the loader's docstring says per-strategy values are not supported (ISSUE)»
- Area and flow: configuration read by STM (STUDY 5.7): strategies/schema.py L98-L101 and L236-L241; the 16 files of
  config/strategies/; SCH L722-L723; CL L1675-L1679; OP L2230-L2231.
- Issue category (and categories examined): intended against actual; consistency across components (conflicting
  sources). Examined also: weakness (a switch per strategy that does nothing).
- Intended behaviour and source: IS-155 (SCH L722 "from strategy.smart_tgt_trail_trigger_pct", L723 "from
  strategy.smart_tgt_trail_step_pct"; CL L1675-L1679 "Per-strategy overrides are intentionally NOT supported here —
  today all intraday strategy YAMLs use identical values (trigger_pct=0.005, step_pct=0.003). When a future
  requirement demands per-strategy trails, add the override mechanism here rather than scattering YAML-reading logic
  across the codebase."); IS-174 (13 files `smart_tgt_enabled: true`, 3 `false`, the three positional files
  stating at L3 "no smart_tgt"; all 16 `smart_tgt_trail_trigger_pct: 0.005`, `smart_tgt_trail_step_pct: 0.003`).
  Added at check: module_32 ST3 L65-L66 ("# from strategy.smart_tgt_trail_trigger_pct", the origin of SCH L722-L723) and locked S3 (docs/locked_decisions.yaml L2624-L2637, the field list), the earlier per-strategy design; orders/cnc_gtt.py L10-L11 ("the delivery strategies have smart_tgt_enabled=false, so no trailing"), a stale comment that treats the per-strategy switch as effective. (added at check: AU3 check A, SB-19; RESOLUTION 6 (AU3))- Actual code path: the git grep of 1.1 finds no reader of `smart_tgt_enabled`, `smart_tgt_trail_trigger_pct` or
  `smart_tgt_trail_step_pct` outside their definitions (strategies/schema.py L99-L101) and validator (L236-L241);
  OP L2230-L2231 passes the system values `self._smart_tgt_config.trigger_pct` and `.step_pct`; STM stores them in
  the `trigger_pct` and `step_pct` columns (STM L283-L295; SS L2259-L2270) whose comments name the strategy fields.
- Actual behaviour and effective value: at the committed values the system values (SYS L643-L644) equal every
  strategy file's values (FACT about the files), so no number differs; a strategy's `smart_tgt_enabled: false` would
  not keep its CO trade out of STM.
- Evidence and reasoning: lead: P3-S095, P3-S097; A02 T-14. The schema comments and the loader docstring conflict on
  the source of the two values; the code follows the loader docstring; CL L1675-L1679 (BL-7b) names the per-strategy values ("today all intraday strategy YAMLs use identical values (trigger_pct=0.005, step_pct=0.003)") and states that per-strategy overrides are "intentionally NOT supported": a source that names the earlier per-strategy design (module_32 ST3; S3) and replaces it, so for the two values the result is MATCH with a recorded conflict (MATCH part; SCH L722-L723 stale). The per-strategy `smart_tgt_enabled` switch is not covered by the loader text; S3 lists it and orders/cnc_gtt.py L10-L11 treats it as effective, while no code reads it: ISSUE part.
- Result and classification: ISSUE with a MATCH part. FACT (no reader; (corrected at check: AU3 check A, SB-19; RESOLUTION 6 (AU3)) Draft wording: «neither text names or dates the other. - Result and classification: ISSUE. FACT (no reader;» the values in the files); HISTORICAL (the sources). KNOWN
  DEFECT: not considered: (a) fails (no mechanism reads the fields).
- Severity or impact: no numeric effect at the committed values; Latent if a strategy value or a strategy's
  `smart_tgt_enabled: false` were relied on.
- Owner: A02 (the fields, T-14); A11 (the consumer side); A07 (the strategy files); A03 (the schema comments).
- Cross-reference: P3-AP28; L1-010 (AU6 records its side); SB-02, SB-40.
- Depends on: none.
- Rama: whether per-strategy trail values or switches were intended would need Rama's intent (section 8, Q5).

##### SB-20 — STM's volume-dependent branch is an empty placeholder and its comments say candle volume is "always 0", while the store sums tick volume (ISSUE with a MATCH part)
- Area and flow: STM's candle processing and the volume switch (STUDY 5.2, 5.7): STM L107-L110 and L379-L402; CL
  L1681-L1684, L1690; SYS L645; main.py L2966-L2968; CS L50-L63.
- Issue category (and categories examined): intended against actual (documentation); consistency across components.
  Examined also: logic and calculation (no volume use), weakness.
- Intended behaviour and source: IS-176 (STM L108-L109 "FIX-026: master kill-switch for volume/VWAP-based trail
  logic. Currently CandleData.volume is always 0 (LF11), so this is preventive."; STM L382-L385 "Future
  volume/VWAP-based trail enhancements should check self._volume_dependent_trails and candle.volume > 0 ... Currently
  no such logic exists (LF11: volume always 0)."; CL L1681-L1684 "FIX-026: volume_dependent_trails is a master
  kill-switch for any future volume/VWAP-based trail logic. Currently CandleData.volume is always 0 (LF11), so this
  flag is preventive."; SYS L645 "FIX-026: master kill-switch for volume/VWAP-based trail logic").
- Actual code path: main.py L2967-L2968 passes each tick's `volume` to `candle_store.on_tick`; CS L63 `self.volume +=
  volume`; STM L397-L402 `if self._volume_dependent_trails and hasattr(candle, 'volume') and candle.volume > 0: pass`;
  no trail decision reads volume; committed `volume_dependent_trails: false` (SYS L645; FACT about the file).
- Actual behaviour and effective value: the switch is honoured (no volume logic exists and the flag is false: MATCH
  part); the comments give a stale reason ("(LF11)", candles from LTP only) for volume being 0, since the store now sums tick volume (CS L48, L63; main.py L2966-L2967) (ISSUE part); whether candle volume is in effect 0 depends on the tick mode: the feed sets `KiteTicker.MODE_LTP` at both subscription sites (data/live_feed.py L191, L353; the tick's volume is `raw.get("volume_traded")`, L299), and whether an LTP-mode tick carries `volume_traded` is a broker or library answer not established here (the 25-Jul legacy record, SYSTEM_MAP L83, says it does not: HISTORICAL), so the effective candle volume at the committed MODE_LTP is UNKNOWN / NOT ESTABLISHED. (corrected at check: AU3 check A, SB-20; RESOLUTION 6 (AU3)) Draft wording: «the comments' statement that volume is always 0 does not describe the store at the baseline (ISSUE part).»
- Evidence and reasoning: lead: P3-S030, P3-S034, P3-S094; A05 CA-01; A05 CA-14.
- Result and classification: ISSUE with a MATCH part. FACT (the paths); HISTORICAL (the comments). KNOWN DEFECT: not
  considered: (a) fails (no mechanism; wording).
- Severity or impact: none at the committed values (no trail decision reads volume).
- Owner: A05 (the store, CA-01, CA-14); A11 (STM's comments); A02 (the loader's comment).
- Cross-reference: L1-058, R-13; SB-40.
- Depends on: none.
- Rama: not needed.

##### SB-21 — Unused names: STM's `import math` and `_MAX_CONSECUTIVE_FAILURES`, and OP's `new_trade_id` import (ISSUE)
- Area and flow: module hygiene (STUDY 5.2; OP, A10's file): STM L50, L64, L98; OP L21, L232, L996;
  orders/order_manager.py L208.
- Issue category (and categories examined): weakness (dead names that suggest behaviour the code no longer has).
  Examined also: intended against actual (the replacement comment), consistency.
- Intended behaviour and source: IS-177 (STM L98 "FIX-142: configurable (was hardcoded
  _MAX_CONSECUTIVE_FAILURES)"; OP L21 "OP4 -- trade_id assigned via core.ids.new_trade_id() inside place().").
- Actual code path: STM L50 `import math` with no `math.` use; STM L64 `_MAX_CONSECUTIVE_FAILURES = 3`, named only in
  the L98 comment (the threshold is `self._max_modify_failures`, L107); OP L232 imports `new_trade_id`, named
  elsewhere in OP only in the docstring L21; OP L996 obtains the id from `self._om.create_trade(...)`, whose body
  assigns `trade_id = new_trade_id()` (orders/order_manager.py L208).
- Actual behaviour and effective value: no behaviour; a reader of STM L64 could take 3 as a fixed limit, while the
  configured value (SYS L646) governs. OP4's wording is not wrong as corrected P3-S113 reads it.
- Evidence and reasoning: lead: P3-S052, P3-S113.
- Result and classification: ISSUE. FACT. KNOWN DEFECT: not considered: (a) fails (no mechanism).
- Severity or impact: none (no behaviour).
- Owner: A11 (STM); A10 (OP's import).
- Cross-reference: P3-AP29; L1-009 (the OP4 import); SB-16.
- Depends on: none.
- Rama: not needed.

##### SB-22 — BEM `on_candle_close` has no instrument filter: every candle moves every tracked trade's best price (ISSUE)
- Area and flow: BEM's candle processing (STUDY 5.3; dormant): `on_candle_close` L168-L180; `_process_trade`
  L188-L242.
- Issue category (and categories examined): logic and calculation; intended against actual; consistency across
  components (STM filters, BEM does not). Examined also: flow and state, weakness.
- Intended behaviour and source: IS-158 (BEM BM5 L16 "Driven by candle close (high/low) to detect intrabar
  extremes."; the per-trade record `_TradeInfo` with its own `symbol`, L46-L58; BEM L8 "At 60% of target distance from
  entry → advance SL to breakeven (entry price)"); IS-140 (the sibling's design, STM ST6 L23-L24 "Filter by
  instrument_token.").
- Actual code path: BEM L171 snapshots all tracked trades and L173-L175 passes the same candle to `_process_trade` for
  each, with no comparison of the candle's token or symbol with the trade's; L192 takes the candle's high (LONG) or
  low (other); L196-L206 fold it into `best_price`; L215-L217 compute progress from it; a milestone follows
  (L227-L242).
- Actual behaviour and effective value: a candle of any instrument moves every trade's best price; with a foreign
  price beyond a threshold, a milestone fires and the trade's real stop order is modified (figures illustrative: a
  LONG entry 100, target 103, and a candle of another instrument with high 2000 give a partial-lock stop of 101.2).
- Evidence and reasoning: lead: P3-S058, P3-S059. The design tracks each trade's own extremes; the code feeds it every
  instrument's.
- Result and classification: ISSUE. FACT (the path); INTERPRETATION (the effect). KNOWN DEFECT considered: (a) holds
  (the milestone mechanism handles candle closes); (b) holds (another instrument's candle updates the best price for
  certain, and a price beyond a threshold fires the milestone for certain); (c) fails (BEM is not constructed and
  nothing registers its callback, SB-03); (d) holds (BM5 and the per-trade design intend the trade's own candles).
  Not given.
- Severity or impact: Latent (it needs a constructed and registered BEM). Were it reachable, it would change a
  protective order.
- Owner: A11.
- Cross-reference: P3-AP16; M2 HA-03; SB-03, SB-24, SB-32.
- Depends on: none.
- Rama: not needed.

##### SB-23 — BEM's SL lookup accepts PARTIAL, EXPIRED, UNKNOWN_IN_FLIGHT, PENDING and SUBMITTED rows, excludes a 'REJECTED' the CHECK does not allow, and takes `LIMIT 1` with no ORDER BY (ISSUE)
- Area and flow: BEM's SL-order lookup (STUDY 5.3, 5.5; dormant): `_get_sl_broker_order_id` L387-L419; its caller
  `_advance_sl` L263-L269; SCH L334-L346.
- Issue category (and categories examined): flow and state (the status vocabulary); consistency across components
  (other SL lookups); failure handling (an exception becomes None). Examined also: intended against actual.
- Intended behaviour and source: IS-161 (BEM L388 "BM9: Look up the active SL order's broker order id from
  state_store."; L397-L403 "The status set is left EXACTLY as it was. structure_exit_manager.py:74 derives its
  `_SL_LIVE_EXCLUDE` from this call site by reference ... and `state_store.get_sl_order_for_trade` additionally
  excludes EXPIRED and orders by placed_at. Those divergences are pinned by test, not adopted. Column only.");
  IS-181 (SCH L336-L338 "Kite "REJECTED" maps to FAILED in order_monitor and no raw broker strings reach this
  column", and the CHECK L343-L346).
- Actual code path: BEM L406-L412 `SELECT order_id FROM orders WHERE trade_id = ? AND leg = 'SL' AND status NOT IN
  ('CANCELLED', 'COMPLETE', 'REJECTED', 'FAILED') LIMIT 1`; the CHECK (SCH L343-L346) admits PENDING, SUBMITTED,
  OPEN, PARTIAL, EXPIRED, UNKNOWN_IN_FLIGHT, TRIGGER_PENDING and 'TRIGGER PENDING', all of which pass the filter, and
  no 'REJECTED'; `superseded_by` is not tested; an exception logs ERROR and returns None (L413-L419); None leads to a
  WARNING "breakeven_manager.no_sl_order" and a return with no count and no alert (L263-L269).
- Actual behaviour and effective value: an EXPIRED or UNKNOWN_IN_FLIGHT SL row can be taken as the "active" stop; with
  several qualifying rows the choice is unspecified. Whether a trade can have several such rows is A10's multiplicity
  question (R-07; SB-33).
- Evidence and reasoning: lead: P3-S066, P3-S067; A03 R-14. The docstring calls the target "the active SL order"; the
  filter admits non-active states; the docstring itself records the divergence from the store's own lookup as
  deliberate ("pinned by test, not adopted").
- Result and classification: ISSUE. FACT (the predicate and the CHECK); the multiplicity UNKNOWN / NOT ESTABLISHED.
  KNOWN DEFECT considered: (a) holds; (b) fails (a wrong row needs a non-active or a second qualifying row, not
  certain). Not given.
- Severity or impact: Latent (it needs a constructed BEM).
- Owner: A11 (BEM's predicate); A03 (the vocabulary, R-14); A10 (multiplicity).
- Cross-reference: P3-AP17; R-07 (stays UNKNOWN / NOT ESTABLISHED, SB-33); SB-25.
- Depends on: none.
- Rama: not needed.

##### SB-24 — BEM's stops: breakeven is the entry price exactly (as stated); the thresholds are unordered and unvalidated; BEM never reads the stop's current trigger; nearest-tick rounding can put "breakeven" on the losing side (ISSUE with a MATCH part)
- Area and flow: BEM's milestone arithmetic (STUDY 5.3, 5.7; dormant): `register_trade` L116-L157;
  `_process_trade` L188-L242; `_compute_partial_lock_sl` L244-L252; `_advance_sl` L254-L294; strategies/schema.py
  L103-L108 and L236-L241; OP L2184-L2193.
- Issue category (and categories examined): logic and calculation (units, order, rounding, LONG and SHORT); intended
  against actual; weakness (no validation); flow and state (no read of the current stop). Examined also: consistency
  across components (single SL owner).
- Intended behaviour and source: IS-158 (BEM L8 "At 60% of target distance from entry → advance SL to breakeven
  (entry price)"; L9 "At 80% of target distance from entry → advance SL to 40% of target distance"; BM2 L13; BM3 L14
  "Each milestone fires ONCE per trade (idempotent flag per trade)."; BM7 L18-L19 "Thresholds configurable per
  strategy: breakeven_trigger_pct, partial_lock_trigger_pct, partial_lock_sl_pct (all in % of target distance).");
  IS-159 (strategies/schema.py L105-L108 defaults 60.0, 80.0, 40.0 with "advance SL to breakeven", "SL moves to
  this % of target distance"); IS-169 (PATHS.md L408, the single SL owner).
- Actual code path: breakeven `new_sl = info.entry_price` (BEM L241), as L8 states (MATCH part); `register_trade`
  stores the three percentages as floats unchecked (L143-L145); strategies/schema.py validates the `smart_tgt_*`
  fields (L236-L241) but has no validator for `trailing_sl_*` (L105-L108); partial lock is tested first
  (L227-L235): with `partial_lock_trigger_pct` below `breakeven_trigger_pct` partial lock comes first and sets both
  flags (L316-L320), and a `partial_lock_sl_pct` at or above `partial_lock_trigger_pct` can put the stop at or beyond the best price (the stop, entry + sl_pct/100 × distance, L248-L252, is at or beyond the best price only when the progress at firing is at or below `partial_lock_sl_pct`; a candle that carries the progress past it leaves the stop below the best price) (corrected at check: AU3 check A, SB-24 (1); RESOLUTION 6 (AU3)) Draft wording: «puts the stop at or beyond the best price»; `_advance_sl` reads only the SL order's id (L263), never its trigger, and compares `new_sl` with
  nothing; L280 rounds the trigger to the nearest tick, so an off-tick entry (an average fill price) can give a
  breakeven trigger up to half a tick below entry (LONG) or above it (SHORT).
- Actual behaviour and effective value: at the defaults (60 < 80, 40 < 80) the order is the stated one; no strategy
  file sets `trailing_sl_*` (FACT about the files). Unordered or out-of-range values are accepted silently; a stop
  already beyond `new_sl` (set by another writer, against the single-owner rule) would be moved back; "breakeven"
  can carry a loss of up to half a tick per share.
  Added at check (P3-S056, the same subject of unvalidated inputs; added to the evidence): OP L2189 passes `float(trade_row.get("tgt_initial", 0) or 0)`, so a 0 target (the only schema-valid case: `tgt_initial` NOT NULL, SCH L133) is not caught by the 0.001 skip (BEM L128, which compares with entry) and makes `target_distance` the entry price (L209 `abs(...)`), so the milestones need moves of 60 and 80 percent of entry and the partial-lock stop would sit 40 percent of entry away; and a target on the wrong side of entry still gives a positive distance and milestones in the favourable direction (L209, L214-L217). Latent: it needs a constructed BEM and such a target. (added at check: AU3 check A, SB-24 (2); RESOLUTION 6 (AU3))- Evidence and reasoning: lead: P3-S054, P3-S061, P3-S062 (the current-trigger and rounding parts are not in the
  STUDY: section 2.1, EXTENDED). BM7 makes the thresholds configurable without stating an order or a range.
- Result and classification: ISSUE with a MATCH part. FACT (the code); INTERPRETATION (the effects). KNOWN DEFECT
  considered for the unordered thresholds: (a) holds; (b) holds (given such values the sequence is certain); (c) fails
  (BEM is not constructed and no file sets the values); (d) contested (BM7 states no order). Not given.
- Severity or impact: Latent (it needs a constructed BEM and, for the order case, values other than the committed
  defaults).
- Owner: A11 (BEM); A02 (the fields and their missing validators, T-14); A09 (`round_to_tick` and
  `calc_sl_limit_price`, not re-audited).
- Cross-reference: P3-AP18; L1-010, L1-094; SB-03, SB-22, SB-25.
- Depends on: none.
- Rama: not needed.

##### SB-25 — BEM's modify: retries sleep on the calling thread, no refusal is classified as terminal, the failure count is never compared, the "no symbol" comments contradict BEM's own call, and pre-loop errors leave the milestone armed (ISSUE)
- Area and flow: BEM's submission (STUDY 5.3, 5.8; dormant): `__init__` L72-L98; `_advance_sl` L254-L385;
  `on_candle_close`'s per-trade handler L173-L180; the candle store's callback loop CS L362-L368.
- Issue category (and categories examined): failure handling; consistency across components (a thread shared with
  STM and candle persistence; the adapter contract); intended against actual (the comments). Examined also: weakness
  (the alert text), flow and state.
- Intended behaviour and source: IS-160 (BEM L89-L90 "snapped to a valid tick (modify_order has no symbol, so the
  adapter cannot snap it)."; L277-L278 "modify_order carries no symbol, so the adapter cannot snap this leg — an
  off-tick trigger/limit gets rejected by Zerodha."; BM8 L20 "adapter.modify_order(broker_order_id,
  trigger_price=new_sl) for SL advance."); IS-162 (BEM L257-L261 "BM4: Modify broker SL order; mark milestone only
  on broker confirmation. FIX-148 (GAP 2): Retries up to modify_max_retries with backoff. Sends WARNING Telegram alert
  after all retries exhausted."; the alert body L375 "Original SL still active at broker"); IS-175 (ZA L1090
  `symbol: Optional[str] = None`; L1093-L1096).
- Actual code path: up to `modify_max_retries` attempts (default 3, L78; floor 1, L87); after an exception or a
  refusal the thread sleeps `modify_retry_backoff_sec` (default 2.0, L79) before the next attempt (L306, L346); the
  calling thread would be the candle store's timer thread, which runs every close callback in turn (CS L362-L368);
  no reason is classified, so a stop that already executed or was cancelled is retried like any failure; after the
  last attempt `_consecutive_failures` is incremented (L349-L350) and never compared with anything; the WARNING alert
  (L363-L385) states "Original SL still active at broker" without checking it. The call passes `price=new_limit`,
  `trigger_price=new_trigger` and `symbol=info.symbol` (L289-L294), and the adapter takes `symbol` and snaps to the
  nearest tick (ZA L1090, L1105-L1113), contrary to the comments at L89-L90, L277-L278 and BM8. Steps L263-L283 run
  outside any `try`: `calc_sl_limit_price` raises ValueError for a non-positive trigger (orders/price_math.py
  L202-L206, L215), which ends in the per-trade handler (BEM L176-L180) with the milestone still armed, to be tried
  again on each later candle. For a SELL trigger below about 0.0503 at the default offset and tick the helper's "Always
  > 0" fails (A09 PD-04, not re-audited), so BEM would send a non-positive limit; the broker's answer is not
  established (SB-32).
- Actual behaviour and effective value: one failing milestone holds the shared timer thread for about 4 s plus three
  broker calls per candle; a terminal stop is retried; the alert can assert a broker state that is not true.
- Evidence and reasoning: lead: P3-S063, P3-S064, P3-S065, P3-S114; A09 PD-04. The comments describe an adapter
  without `symbol`; BEM's own call passes it. STM classifies terminal refusals (SB-09); BEM does not.
- Result and classification: ISSUE. FACT (the paths); INTERPRETATION (the blocking and alert effects); HISTORICAL
  (the comments). KNOWN DEFECT considered for the blocking sleep: (a) holds (the retry mechanism); (b) holds (each
  failing attempt but the last sleeps the calling thread, certain); (c) fails (BEM is not constructed); (d) fails
  (FIX-148 intends a backoff and no source requires it to be non-blocking). Not given.
- Severity or impact: Latent (it needs a constructed BEM). The alert wording concerns operator awareness (not minor
  if reached).
- Owner: A11; A04 (the adapter's contract); A09 (`calc_sl_limit_price`, PD-04); A05 (the timer thread).
- Cross-reference: P3-AP19; R-15 (AU1 and AU4 record their sides); L1-044 (BEM classifies nothing); SB-09, SB-24,
  SB-32.
- Depends on: none.
- Rama: not needed.

##### SB-26 — SBM's exposure query does not test `reconciliation_status`, omits PARTIAL and UNKNOWN_IN_FLIGHT from the live-stop statuses, and treats every CO trade and every LIMIT_TRIPLE trade awaiting its stop row as exposed (ISSUE)
- Area and flow: SBM's selection of exposed trades (STUDY 5.4, 5.5; dormant): `_get_exposed_trades` L133-L159; SCH
  L334-L361; broker/order_state_machine.py L64-L74; OP L4677-L4688; CO L28, L36, L159.
- Issue category (and categories examined): intended against actual; consistency across components (the status
  vocabulary; the CO protocol); flow and state. Examined also: weakness (duplicate exits).
- Intended behaviour and source: IS-163 (SBM L5-L7 "For each open trade, if the broker SL order is
  missing/unconfirmed AND current LTP has breached the initial SL price, fire an emergency market exit."; L9-L10
  "This is a BACKUP -- does NOT fire when the broker SL order is confirmed active (reconciliation_status = 'OK' or SL
  order in non-terminal status)."); IS-164 (SBM L134-L139 "A trade is 'exposed' if: 1. Trade status is OPEN or
  PARTIAL with qty_filled > 0 2. No active SL order exists (no non-terminal SL leg, or reconciliation_status =
  'SL_MISSING')"); IS-181 (SCH L358-L361 "NULL=not yet checked; OK=verified at broker; MISMATCH=local≠broker;
  SL_MISSING=SL order not found at broker (naked position detected)."); IS-173 (CO L28 "SL is embedded in CO (no
  separate SL order)."; CO L36 "OPC5 -- sl_broker_order_id="" in EntryResult (SL is inside CO bracket).").
- Actual code path: SBM L140-L158 select trades with status OPEN or PARTIAL and `qty_filled > 0` for which no `orders`
  row exists with `leg = 'SL'`, status in ('OPEN', 'TRIGGER PENDING', 'SUBMITTED', 'PENDING') and `superseded_by IS
  NULL`; `reconciliation_status` is read nowhere in SBM; the write vocabulary (broker/order_state_machine.py
  L64-L74, which SCH L335-L336 names) includes PARTIAL and UNKNOWN_IN_FLIGHT, absent from the list, and the CHECK
  also admits TRIGGER_PENDING (SCH L343-L346), absent too; a CO trade has no SL row (CO L159 returns
  `sl_broker_order_id=""`; OP L4680 writes an SL row only when that id is set); a LIMIT_TRIPLE trade is OPEN with
  `qty_filled > 0` from its fill record until its SL row is inserted by the exits placement (OP L2139-L2163). The
  product subquery takes `LIMIT 1` over `leg IN ('ENTRY','CO')` with no ORDER BY (R-07).
- Actual behaviour and effective value: with an LTP beyond `sl_initial`, SBM would fire on a CO trade protected by its
  bracket stop, on a trade whose stop row is PARTIAL or UNKNOWN_IN_FLIGHT, and on a LIMIT_TRIPLE trade in the window
  before its stop row exists; and it would not fire on a trade whose stop row the reconciler marked SL_MISSING while
  the row's status is still listed. Which status the order monitor stores for a resting stop is A04's mapping, not
  traced here.
- Evidence and reasoning: lead: P3-S073, P3-S074; A03 R-14. Both docstrings name `reconciliation_status`; the SQL
  does not; the list does not cover the write vocabulary's non-terminal states.
- Result and classification: ISSUE. FACT (the SQL, the vocabulary, the CO row); INTERPRETATION (the effects). KNOWN
  DEFECT considered: (a) holds; (b) holds (a CO trade has no SL row, so it is selected for certain); (c) fails (SBM is
  not constructed, SB-04); (d) holds (L9-L10 say the backup does not fire when the stop is active). Not given.
- Severity or impact: Latent (it needs a constructed and fed SBM). Were it reachable, it would place exits on
  protected positions.
- Owner: A11; A03 (the vocabulary); A04 (the status mapping); A10 (the CO and LIMIT_TRIPLE rows).
- Cross-reference: P3-AP23; R-07 (SB-33); SB-04, SB-27, SB-29, SB-30, SB-35.
- Depends on: none.
- Rama: not needed.

##### SB-27 — SBM's emergency exit: the alert says "fired" and "MISSING" at ERROR before anything is placed (docstring: CRITICAL); the marketable LIMIT matches the later FIX-181 text (MATCH with a recorded conflict); the MARKET fallback is unreachable (ISSUE with a MATCH part)
- Area and flow: SBM's emergency exit (STUDY 5.4; dormant): `_fire_emergency_exit` L161-L248; ZA `place_order`
  L494-L506.
- Issue category (and categories examined): failure handling; intended against actual; weakness (the alert's timing
  and content). Examined also: consistency across components (alert severity), logic and calculation (the price).
- Intended behaviour and source: IS-163 (SBM L16 "LIVE mode: places emergency MARKET exit via adapter."; L18
  "Telegram CRITICAL alert on every emergency exit."); IS-165 (SBM L206-L211 "FIX-181: marketable LIMIT (LTP ±
  buffer) instead of MARKET so the emergency exit fills but caps worst-case slippage. ... Falls back to MARKET only if
  we somehow have no positive LTP (LIMIT needs a price)."; tests/unit/test_fix134_sl_breach.py L178-L198, which
  asserts `order_type == "LIMIT"`); IS-166 (the same test file L211-L220, which asserts `severity == "ERROR"`);
  IS-167 (SBM L197-L200 "M-X2: the emergency close already fired; a notifier failure must NOT block it, but it
  must NOT be invisible either").
- Actual code path: L171 adds the trade to the fired set; L178-L181 log CRITICAL; L183-L203 send the alert with
  `severity="ERROR"`, title "EMERGENCY SL", body "Broker SL order MISSING. Emergency {exit_side} fired." before any
  order exists; L213-L217 price a marketable LIMIT when `ltp > 0`, L218-L220 a MARKET otherwise, but the only caller
  passes only a positive LTP (L113-L114), so the MARKET branch is unreachable; L221-L229 call `place_order` without
  `market_protection` (a parameter at ZA L505); a placement failure logs CRITICAL only (L238-L242), with no second
  alert; success logs CRITICAL (L233-L236) and writes the trade (SB-28).
- Actual behaviour and effective value: the operator is told an exit "fired" whether or not it is placed, at ERROR;
  the order is a marketable LIMIT at LTP ± the buffer (default `EMERGENCY_EXIT_BUFFER_PCT`, SBM L34, L51).
- Evidence and reasoning: lead: P3-S076, P3-S077, P3-S078, P3-S079; A04 OA-16. The order type: FIX-181 names and
  replaces "MARKET" and its test agrees: MATCH with a recorded conflict. The severity: the docstring (CRITICAL) and the
  test (ERROR) conflict and neither names the other; the code follows the test: ISSUE. The timing and wording of the
  alert contradict the M-X2 comment's own premise ("already fired"): ISSUE.
- Result and classification: ISSUE with a MATCH part. FACT (the path); HISTORICAL (the sources). KNOWN DEFECT
  considered for the alert: (a) holds; (b) holds (the alert precedes placement on every path, certain); (c) fails (SBM
  is not constructed); (d) contested (the test fixes the severity; nothing fixes the timing). Not given.
- Severity or impact: Latent (it needs a constructed SBM). It concerns operator alerts, so it is not minor.
- Owner: A11; A04 (the chokepoint's `market_protection`, OA-16; `place_order`'s contract); A14 (alert severity,
  cross-reference only).
- Cross-reference: P3-AP24; R-09 (added side, disposition in AU2); SB-28, SB-29, SB-30.
- Depends on: none.
- Rama: not needed.

##### SB-28 — SBM's writes after an emergency exit: exit fields set on a trade that stays OPEN or PARTIAL before any fill, and an orders row that records 'MARKET', 'MIS' and no price although a marketable LIMIT with the position's own product was sent (ISSUE with a MATCH part)
- Area and flow: SBM's stored trace (STUDY 5.4; dormant): `_update_trade_exit` L250-L288, called at L237 (LIVE, after
  a placement) and at L248 (PAPER, with no order).
- Issue category (and categories examined): consistency across components (the orders row against the request sent
  and the schema); intended against actual; flow and state (exit fields with no status change). Examined also: failure
  handling (the swallowed write failure), logic and calculation (`exit_price`).
- Intended behaviour and source: IS-163 (SBM L19 "Stores exit_reason = 'EMERGENCY_SL_TICK' in DB."; SBM L173-L175
  "Bug 7 (FIX-180): derive intent from the position's product so the emergency exit uses the SAME product it was
  opened with (MIS/CNC)."); IS-165 (SBM L206-L211, the FIX-181 marketable LIMIT); IS-181 (SCH L325 "Order
  parameters as sent to broker"; L327 `order_type` "LIMIT/MARKET/SL-M/SL"; L328 `product` "MIS/CNC/CO"; L331 "price
  REAL, -- LIMIT price; null for MARKET"; L320-L322 the leg CHECK, which allows 'EOD'; L146 the `exit_reason` comment
  "SL_HIT/TGT_HIT/EOD/MANUAL/TIMEOUT/CIRCUIT_BREAKER", which has no CHECK and does not list 'EMERGENCY_SL_TICK').
- Actual code path: one store transaction (L257) runs `UPDATE trades SET exit_reason = 'EMERGENCY_SL_TICK',
  exit_price = ?, exit_time = ?, updated_at = ? WHERE trade_id = ? AND status IN ('OPEN', 'PARTIAL')` (L258-L269),
  with the detection LTP as `exit_price` (L237, L248), no status change and no row-count check; then, only when a
  broker id exists, `INSERT INTO orders ... VALUES (?, ?, 'EOD', ?, 'MARKET', 'MIS', 'regular', ?, 'PENDING', ?, ?)`
  (L270-L283), with no `price` column. The request actually sent is order_type "LIMIT" with a price whenever the LTP
  is positive, the only reachable branch (L213-L217; SB-27), and its intent comes from the position's product (L176;
  core/constants.py L5-L10: "MIS" INTRADAY, "CO" COVER_ORDER, "CNC" and "NRML" DELIVERY), the product being read from
  the trade's ENTRY or CO row (L143-L145). A write failure is logged at ERROR "sl_breach_monitor.db_update_failed"
  and swallowed (L284-L288). In PAPER mode the UPDATE runs with no order (L243-L248).
- Actual behaviour and effective value: after a placed emergency exit the trade stays OPEN or PARTIAL with
  `exit_reason`, `exit_price` (the detection LTP, not a fill) and `exit_time` set; the orders row says MARKET, MIS and
  price NULL for an order that was a LIMIT at a price and, for a CO, CNC or NRML position, of another product. If the
  transaction fails, the broker order exists with no orders row and one ERROR line after the CRITICAL
  "emergency_order_placed" (L233-L236).
- Evidence and reasoning: lead: P3-S080, P3-S081. The `exit_reason` value is written as L19 states, and leg 'EOD' is
  a CHECK value: MATCH part. The literals 'MARKET' and 'MIS' and the missing price contradict the same file's later
  FIX-181 and FIX-180 comments and the schema's "as sent to broker" and "LIMIT price": ISSUE. No source states that
  `exit_price` and `exit_time` are set at detection on a trade that stays OPEN or PARTIAL; the schema groups them
  under "-- Exit" (SCH L144-L145) with the closing fields: INTERPRETATION, recorded as part of the ISSUE. How other
  components read an OPEN trade with exit fields set, and the 'EOD' / 'MARKET' / 'PENDING' row (A12's FIX-155 guard
  counts exactly such rows, ORC L2884-L2891, and matches them only because of the 'MARKET' literal), is outside AU3
  (section 5).
- Result and classification: ISSUE with a MATCH part. FACT (the statements and the request sent); HISTORICAL (the
  sources); INTERPRETATION (the meaning of exit fields on an OPEN trade). KNOWN DEFECT considered for the literals:
  (a) holds; (b) holds (every reachable LIVE placement records 'MARKET' for a LIMIT, and every non-MIS position
  records 'MIS'); (c) fails (SBM is not constructed); (d) holds (FIX-181, FIX-180 and SCH L325, L331 state the
  expected record). Not given.
- Severity or impact: Latent (it needs a constructed SBM). It concerns the audit trail of an emergency exit, so it is
  not minor.
- Owner: A11; A10 (the fill handling of the row, which OP's fill map does not hold); A12 (closure classification and the reconciler's reading of the row); A03
  (the `exit_reason` vocabulary and the schema comments, cross-reference only).
- Cross-reference: P3-AP25; L1-025 (added side, disposition in AU5: SBM's trades UPDATE has a status predicate and no
  row count); SB-15, SB-27, SB-29, SB-30.
- Depends on: none.
- Rama: not needed.

##### SB-29 — SBM's de-duplication: the "cooldown" is a permanent in-process mark set before the alert and the order, kept after a failed placement and lost at a restart, after which a handled trade can be exposed again (ISSUE with a MATCH part)
- Area and flow: SBM de-duplication (STUDY 5.4, 5.6; dormant): `_fired_trade_ids` L67; `_check_breaches` L106-L107;
  `_fire_emergency_exit` L171, L238-L242; `fired_count` L290-L292; `reset_fired` L294-L295; `_get_exposed_trades`
  L140-L158.
- Issue category (and categories examined): flow and state (restart); failure handling (no second attempt after a
  failed placement); intended against actual (the word "cooldown"). Examined also: weakness.
- Intended behaviour and source: IS-163 (SBM L20 "Cooldown per trade_id to prevent duplicate emergency exits.");
  IS-178 (tests/unit/test_fix134_sl_breach.py L157-L163 `test_no_duplicate_fire`, which asserts one fire for two
  breaching ticks; L251-L258 `test_reset_fired_allows_refire`).
- Actual code path: a set created empty in `__init__` (L67) and never persisted; L171 adds the trade id before the
  CRITICAL log, the alert and the placement; L106-L107 skip a marked id; no code removes the id of a closed trade;
  only `reset_fired` (L294-L295) clears the set, and neither it nor `fired_count` has a non-test caller (searches of
  1.1). A failed placement (L238-L242) keeps the mark. The exposure query (L140-L158) reads neither `exit_reason` nor
  the 'EOD' row that SB-28 writes.
- Actual behaviour and effective value: at most one emergency attempt per trade id in one process, whatever its
  outcome; after a restart the set is empty, and a handled trade still OPEN or PARTIAL with no SL row in the accepted
  set (SB-26) is exposed again, so a second emergency order for the same position can be placed if the LTP is still
  beyond `sl_initial`.
- Evidence and reasoning: lead: P3-S082, P3-S083. Duplicate prevention within a process is met, as the test states:
  MATCH part. "Cooldown" names a pause that ends; the mark never ends in the process: a wording difference. A failed
  emergency placement is never retried and no further alert follows (SB-27); no source states whether a retry was
  intended (weakness). Across a restart the docstring's "prevent duplicate emergency exits" is not met: INTERPRETATION
  of the docstring's scope, recorded as ISSUE.
- Result and classification: ISSUE with a MATCH part. FACT (the set and its uses); INTERPRETATION (the restart
  duplicate). KNOWN DEFECT considered for the restart duplicate: (a) holds; (b) fails (it needs a restart while the
  trade is still OPEN or PARTIAL, with no accepted SL row and the LTP still beyond the stop); (c) fails (SBM is not
  constructed). Not given.
- Severity or impact: Latent (it needs a constructed SBM and a restart). A second exit order on a live position, or no
  second attempt after a failure, concerns capital protection, so it is not minor.
- Owner: A11; A12 (closure of the trade after the emergency fill, which would end its exposure); A10 (the fill handling).
- Cross-reference: P3-AP26; E-038, E-040 (section 2.4); SB-26, SB-27, SB-28, SB-30.
- Depends on: none.
- Rama: not needed.

##### SB-30 — The three managers read no other exit path and no other manager; only the BEM and structure-exit pair has a guard, a start-up refusal (ISSUE with a MATCH part)
- Area and flow: guards against other exit paths (STUDY 5.5, D16, each manager's own side; Q3 coordination, your
  side): STM L548-L589, L664-L680; BEM L196-L198, L223-L235, L264-L269, L406-L412; SBM L106-L107, L140-L158; OP's
  exit-fill handler L2488-L2526; core/config_auditor.py L215-L238; main.py L3427-L3443; orders/structure_exit_manager.py
  L233, L245.
- Issue category (and categories examined): consistency across components; flow and state. Examined also: failure
  handling (STM's reactive reasons), weakness.
- Intended behaviour and source: IS-163 (SBM L9-L10 "This is a BACKUP -- does NOT fire when the broker SL order is
  confirmed active (reconciliation_status = 'OK' or SL order in non-terminal status)."); IS-164 (SBM L134-L139, the
  exposure docstring, which names "reconciliation_status = 'SL_MISSING'"); IS-169 (PATHS.md L408 "the
  structure-exit controller is the ONLY SL-leg writer — do NOT co-enable any `strategy.trailing_sl_enabled`
  (BreakevenManager stays dormant/unwired)"; core/config_auditor.py L215-L218 "a strategy with trailing_sl_enabled=true
  would ALSO advance that leg for its own trades → two SL owners racing on one order"; main.py L3428-L3430). No source
  read states what STM or SBM should do while the end-of-day square-off, the reconciler, the kill switch, exit retry
  or structure exit is closing the same trade.
- Actual code path: STM's guards are `_tracked` membership, a CO entry row with no status predicate, an advance over
  the in-memory stop and a rate-limiter token (L548-L589); it reads no `trades.status`, no exit order and no other
  path's state, and its tracking ends only at OP's exit fill (OP L2488-L2515, CO_PLUS_TGT), at its own terminal
  reasons (L664-L680; SB-09) or at `stop()`. BEM's guards are `_tracked`, the milestone flags and the SL lookup's
  status filter (L196-L198, L223-L235, L264-L269, L406-L412; SB-23); its tracking ends only at OP L2517-L2526. SBM
  examines OPEN or PARTIAL trades with no SL row in the accepted set (L140-L158) and reads no `exit_reason`, no
  `reconciliation_status` (SB-26), no TGT or EOD row and no other path's state. No manager reads another's state
  (P3-S088): SBM compares the LTP with `sl_initial` only (SBM L110, L116-L120; SB-35), so a stop that STM or BEM has
  advanced is not its reference. The only cross-path guard found: config_auditor finding A4 (L222-L238, Severity.BLOCK) and main.py
  L3436-L3443, which refuse to start (return 3) when `structure_exit_enabled` is true and an enabled strategy has
  `trailing_sl_enabled` true; structure exit takes LIMIT_TRIPLE trades only (structure_exit_manager L233, L245), so it
  does not reach STM's CO trades.
- Actual behaviour and effective value: on the committed wiring none of the three managers acts (SB-02, SB-03, SB-04),
  so no conflict arises from them. Were they wired: STM could send a modify for a trade another path is closing (the
  broker's refusal text then decides, SB-09); BEM could modify an SL row another path is cancelling; SBM could place an
  emergency exit while another path's exit is pending for an OPEN or PARTIAL trade with no live SL row. The
  reconciler's FIX-155 guard (ORC L2884-L2891) is the reverse direction only: it skips its own close when an 'EOD'
  MARKET row is pending.
- Evidence and reasoning: lead: P3-S084 to P3-S088. The single-owner rule of PATHS.md L408 for BEM and structure
  exit is enforced as stated: MATCH part. For SBM, "does NOT fire when the broker SL order is confirmed active" is the
  only stated condition and the code reads less than it (SB-26); firing beside another path's pending exit is not
  addressed by any source: INTERPRETATION, recorded as ISSUE (weakness). The races across parts are P7's; AU7
  consolidates them.
- Result and classification: ISSUE with a MATCH part. FACT (the guards present and absent); INTERPRETATION (the
  consequences if wired). KNOWN DEFECT considered for SBM's exit beside another pending exit: (a) holds; (b) fails (it
  depends on timing and on another path's state); (c) fails (SBM is not constructed). Not given.
- Severity or impact: Latent (no manager acts on the committed wiring). Conflicting exit orders on a live position
  concern capital protection, so it is not minor.
- Owner: A11 (each manager's side); A10 (exit-leg fill handling); A12 (square-off orchestration and the reconciler); A13 (the kill
  switch); A02 and A01 (the start-up guard's rule and its call site, cross-reference only).
- Cross-reference: P3-AP27 (coordination part; the token-map part is SB-04); SB-02, SB-03, SB-04, SB-09, SB-23, SB-26,
  SB-28, SB-29.
- Depends on: none.
- Rama: not needed.

##### SB-31 — The broker's answer to the smart-target trail: whether a "regular" trigger change to the cover order's entry id moves its stop, the stop's own id, the refusal texts, a trigger beyond the last price and two close modifies (UNKNOWN / NOT ESTABLISHED)
- Area and flow: STM's modify at the broker (STUDY 5.2, 5.3; C9, the broker side): STM L594-L600 (the call), SS
  L2226-L2235 (the CO ENTRY row whose `order_id` is used), ZA L1128-L1137 (the request), STM L699-L725 (the reason
  texts read).
- Issue category (and categories examined): intended against actual (the broker side of the trail); failure handling
  (the refusal texts); consistency across components (the broker's order against STM's state).
- Intended behaviour and source: IS-141 (STM L5-L7 "Modifies CO trigger_price in place via adapter.modify_order
  (P8_P13 -- NOT cancel-replace)."; ST1 L11; CO L42 "Does not modify the CO SL after placement (smart_tgt_manager's
  job)"); IS-150 (STM L701-L706, the terminal-reason list); IS-175 (ZA L1092-L1096, the modify docstring).
- Actual code path: the static request only: `self._kite.modify_order(variety="regular", order_id=broker_order_id,
  price=price, quantity=qty, trigger_price=trigger_price)` (ZA L1131-L1137), with STM's `order_id` taken from the
  trade's ENTRY row with variety 'co' (SS L2226-L2235; STM L560, L597); the refusal handling depends on the broker's
  reason text containing one of eight substrings (STM L714-L723; SB-09); the trigger can lie beyond the last close
  (SB-05, SB-06); two modifies of one trade can be in flight (SB-08).
- Actual behaviour and effective value: UNKNOWN / NOT ESTABLISHED at the broker: whether the trigger change addressed
  to the entry id with variety "regular" moves the cover order's stop; whether that stop has an order id of its own;
  which reason texts the broker returns for refused modifies; what it does with a trigger above the last close (LONG)
  or below it (SHORT); and how it orders two modifies of one order sent close together.
- Evidence and reasoning: lead: P3-S032, P3-S037, P3-S039, P3-S049, P3-S112, P3-S116; A11-U-12; A04 OA-22; ledger
  L1-035. The code shows the request and nothing of the answer; no broker evidence is among the inputs or in the code
  read, and static reading cannot supply it. What would settle it: broker documentation or recorded broker responses
  for a cover-order stop modify, which are A04's side.
- Result and classification: UNKNOWN / NOT ESTABLISHED. FACT (the request); UNKNOWN (the answer). KNOWN DEFECT: not
  considered (no established behaviour).
- Severity or impact: not assessed (unknown). If the stop is not moved, every trail would be a no-op at the broker
  while STM records an advance (SB-11); that is a conditional statement only.
- Owner: A11 (the trail); A04 (the broker protocol and the modify contract).
- Cross-reference: A11-U-12 (D-U-12); P3-AP09; H34 P3-S112, P3-S116; L1-035, R-44; SB-05, SB-06, SB-08, SB-09, SB-11.
- Depends on: none.
- Rama: not needed (broker evidence, not intent).

##### SB-32 — BEM and SBM at run time: no run-time behaviour of either class is established, including the broker's answer to BEM's non-positive limit and to SBM's emergency LIMIT (UNKNOWN / NOT ESTABLISHED)
- Area and flow: BEM and SBM at run time (STUDY 5.1, 5.3, 5.4): BEM `_advance_sl` L254-L385 (modify L289-L294; the limit
  from `calc_sl_limit_price` L280-L283); SBM `_fire_emergency_exit` L161-L248 (`place_order` L221-L229).
- Issue category (and categories examined): intended against actual (run time); failure handling (the broker's
  answers).
- Intended behaviour and source: IS-158 (BEM L4-L9, BM1 to BM10 L11-L22); IS-163 (SBM L4-L20); IS-165
  (SBM L206-L211).
- Actual code path: no non-test importer, constructor or registration of either class (searches of 1.1; SB-03, SB-04);
  BEM would send the helper's result as the modify's `price` with no positive check (BEM L280-L294), and the adapter
  snaps only a positive price (ZA L1111-L1112) and passes any other value to the broker call (ZA L1131-L1137); SBM
  would send a marketable LIMIT through `place_order` (SBM L213-L229).
- Actual behaviour and effective value: UNKNOWN / NOT ESTABLISHED: no run-time behaviour of either class, since
  neither runs on the committed wiring; in particular the broker's answer to a non-positive limit from BEM (A09 PD-04's
  case, R-15) and to SBM's emergency LIMIT.
- Evidence and reasoning: lead: P3-S010, P3-S078, P3-S114, P3-S117; A11-U-13. The static ISSUEs of SB-22 to SB-29 state
  what the code would do; nothing establishes what it does at run time. What would settle it: a run of either class,
  which the committed wiring never makes, and broker evidence for the two orders (A04's side).
- Result and classification: UNKNOWN / NOT ESTABLISHED. FACT (no constructor; the calls the code would make); UNKNOWN
  (run time and the broker's answers). KNOWN DEFECT: not considered.
- Severity or impact: not assessed (unknown); none on the committed wiring.
- Owner: A11 (BEM, SBM); A04 (the broker's answers); A09 (the helper's non-positive limit, cross-reference only).
- Cross-reference: A11-U-13 (D-U-13); H34 P3-S117; R-15 (SB-25); SB-03, SB-04, SB-22 to SB-29, SB-41.
- Depends on: none.
- Rama: not needed for the unknown itself (section 8, Q3 asks whether the classes were meant to run).

##### SB-33 — Production state and data shapes: `smart_tgt_state` rows and configuration values in production, NaN or infinite ticks, 0.0 quotes, and more than one CO ENTRY or accepted SL row for a trade (UNKNOWN / NOT ESTABLISHED; R-07 stays UNKNOWN)
- Area and flow: STM restore and every manager's single-row reads (STUDY 5.6, 5.7, 5.8): STM `start` L161-L205 (the
  restore, SB-13) and `_startup_ltp_check` L834-L891 (SB-12); STM `_round_sl_to_tick` L739-L757, BEM `_tick_for` L104-L112, SBM
  `_tick_for` L72-L80 (SB-18); SS L2226-L2235 (STM's CO-row read), BEM L406-L412 (SB-23), SBM L143-L145 (the product
  subquery, SB-26); SYS L641-L646 (SB-40).
- Issue category (and categories examined): flow and state (restore); logic and calculation (tick and quote values);
  consistency across components (row multiplicity).
- Intended behaviour and source: IS-146 (ST8 L27-L28, the restore); IS-156 (SCH L707-L709, the
  `smart_tgt_state` table); IS-137 to IS-139 (the committed keys); IS-181 (SCH L336-L338, L343-L346).
- Actual code path: STM `start` recovers every `smart_tgt_state` row (SB-13); the tick guards differ by class (SB-18);
  the start-up check reads a 0.0 quote as a price (SB-12); STM's CO-row read, BEM's SL-row read and SBM's product
  subquery each take `LIMIT 1` with no ORDER BY.
- Actual behaviour and effective value: UNKNOWN / NOT ESTABLISHED: whether the production database holds
  `smart_tgt_state` rows that `start()` would recover (which would give STM trades to trail despite SB-02); every
  production configuration value (the committed values are FACT about the file only); whether the instrument cache can
  hold a NaN or infinite tick (A05 IN-03); whether an entry or candle price can be NaN or infinite (SB-44) (added at check: AU3 check A, SB-33; RESOLUTION 4); whether `get_quote` returns 0.0 for a held symbol in practice (A04 RD-12);
  whether a trade can have more than one ENTRY row with variety 'co' or more than one SL row in an accepted status
  (R-07; A10's multiplicity).
- Evidence and reasoning: lead: P3-S012, P3-S021, P3-S042, P3-S051, P3-S067, P3-S091, P3-S094, P3-S108, P3-S115,
  P3-S118; R-07 (A03 R-14, UNKNOWN / NOT ESTABLISHED, no treatment). No production database, production configuration,
  feed data or broker data is among the inputs, and D-07 forbids opening local configuration files. What would settle
  it: the production database and configuration (Rama's side), the feed's instrument data (A05) and the broker's quote
  behaviour (A04); row multiplicity is A10's.
- Result and classification: UNKNOWN / NOT ESTABLISHED. FACT (the reads and guards); UNKNOWN (the data). R-07 stays
  UNKNOWN / NOT ESTABLISHED, as inherited. KNOWN DEFECT: not considered.
- Severity or impact: not assessed (unknown). If production holds `smart_tgt_state` rows, SB-12 and SB-13 would be reachable; the candle-driven paths (SB-05 to SB-11, SB-16, SB-17 and the trail-persist part of SB-14) would also need candles for the token, which no committed path supplies except a token the exit-retry path has subscribed (the only non-test `subscribe()` caller, OP L3404 in `_add_to_exit_retry`; data/live_feed.py L173-L192; P3-S013; SB-46); that is a conditional statement only. The legacy records' "smart_tgt_state = 0 rows" (IS-447 L11; integrity_audit L1268) are HISTORICAL accounts only. (corrected at check: AU3 check A, SB-33; RESOLUTION 6 (AU3)) Draft wording: «If production holds `smart_tgt_state` rows, SB-05 to SB-17 would be reachable for those trades; that is a conditional statement only.»
- Owner: A11 (the reads); A10 (multiplicity); A05 (the tick data); A04 (quotes); A03 (R-07's record, unchanged).
- Cross-reference: H34 P3-S115, P3-S118; R-07 (B-116); SB-02, SB-12, SB-13, SB-18, SB-23, SB-26, SB-40.
- Depends on: none.
- Rama: not needed as a question of intent; the production facts are evidence, not intent (section 7).

##### SB-44 — STM's trail has no guard for a NaN or infinite price (ISSUE; Latent) (added at check: AU3 check C, proposed SB-44; RESOLUTION 4)
- Area and flow: STM candle processing (STUDY 5.2, 5.8; C11 precision and invalid values): the candle's high and low
  come from ticks that data/live_feed.py L577-L586 filters, main.py L2964-L2969 passes on and data/candle_store.py
  (CS) accumulates (CS L187-L195, L57-L61); the candle store calls `_on_candle_close` (CS L362-L368; STM L358-L373),
  which calls `_process_candle` (STM L379-L423; best price L404-L413 under `with self._lock`), which calls
  `_compute_target_sl` (STM L494-L530). The reconnect recompute takes the same values from history (STM L813-L825).
- Issue category: failure handling (invalid input values). Categories examined: logic and calculation (precision,
  C11); flow and state (a value that sticks); consistency across components (the feed's filter against STM's
  guards).
- Intended behaviour and source: not established for a non-finite price. No source found in the section D re-search
  states what the trail does with a NaN or infinite price; STM's docstring states the formula only (STM L17-L18
  "best_price tracked per trade (max for LONG, min for SHORT). steps_count = int((dist - trigger) / step)."). The
  live feed's own filter states its intent for the cases it covers (data/live_feed.py L575 "Discard hollow ticks").
- Actual code path: data/live_feed.py L580 (`if token is None or ltp is None or ltp == 0.0`); main.py L2968
  (`candle_store.on_tick(t["instrument_token"], t["last_price"], ts, volume=vol)`); CS L192-L194 (a window opens with
  `open=ltp, high=ltp, low=ltp, close=ltp`), CS L57-L60 (`if ltp > self.high` / `if ltp < self.low`); STM L405-L413;
  STM L500-L518 (`steps_count = int((distance_pct - trigger_pct) / step_pct)` at L518); STM L372-L373 (no `try`);
  CS L363-L368 (`except Exception` → `self._log.error("CandleStore: callback raised: %s" % exc)`); persistence only
  after a successful modify (STM L616-L651).
- Actual behaviour and effective value (FACT about the file; Python float semantics): (1) the feed drops a tick whose
  price is None or 0.0 but passes NaN and plus or minus infinity (L580); the dispatcher passes the price unchanged.
  (2) A NaN that is the first tick of a token's window gives a candle whose high and low are NaN (later ticks never
  replace NaN, as `>` and `<` with NaN are false); a +inf tick at any point sets the high to +inf and a -inf tick the
  low to -inf. (3) STM L408-L409: with no best price yet (the first candle after registration or after a reconnect,
  L802), `best_price = favorable` stores the NaN or infinite value; with a best price already set,
  `max(best, NaN)` and `min(best, NaN)` keep the old value, but `max(best, +inf)` (LONG) and `min(best, -inf)` (SHORT)
  store the infinity. (4) `_compute_target_sl` tests only `best_price is None` (L501), `entry_price == 0.0` (L505),
  `distance_pct < trigger_pct` (L511, false for NaN) and `step_pct <= 0.0` (L515); then L518 raises ValueError for a
  NaN distance (`int(nan)`) and OverflowError for an infinite one (`int(inf)`). A NaN entry price (L504-L508) has the
  same result. (5) The value sticks: `max(nan, x)` and `max(inf, x)` return the first argument, so every later candle
  of that trade raises again and its stop never advances again in that process; the reconnect recompute
  (`max(c.high for c in candles)`, L820-L823) reproduces it while the bad candle is in the store's history (390
  candles, STM L65), because the exception at L825 follows. (6) Each exception leaves `_process_candle` (the lock is
  released by `with`) and `_on_candle_close`, so the other tracked trades of the same token in that candle are not
  processed; the candle store logs ERROR and goes on; no CRITICAL, no `on_critical_failure` (STM L767-L783 is not
  reached) and no mark on the trade; nothing is persisted (L646-L651 run only after a successful modify). Production
  value: whether the feed or a fill price ever carries NaN or infinity is UNKNOWN / NOT ESTABLISHED (A05 for the
  ticks; OP's fill price, `event.avg_fill_price` at OP L2227, for the entry).
- Evidence and reasoning: P3-S035 (EV-P3: the trail's arithmetic on the best price; cited by no draft record, B.6);
  code lines above; SB-18 is the neighbouring case for a NaN or infinite tick SIZE (rounding), not a price, and
  SB-33 lists the data shapes kept UNKNOWN. Not an AU3-IS or AU3C-IS source (none found).
- Result and classification: ISSUE; FACT (static path); the input shape UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT
  considered: (a) fails (no mechanism rejects a non-finite price: the only guards are None and 0.0); (c) fails (STM
  receives no candle on the committed wiring: SB-02, proposed SB-46); not given.
- Severity or impact: Latent (needs a registered trade, subscribed candles and a non-finite price). With those, the
  trade's trail stops for the rest of the process with one ERROR line per candle and no CRITICAL; the broker-side
  stop stays where it was (no unprotected position follows from this alone). "Minor" not used.
- Owner: A11 (STM); A05 (the feed's filter and the candle store, interface only); A10 (the fill price, interface).
- Cross-reference: P3-S035; E-011, E-012, E-016; STUDY 5.2, 5.8; SB-05, SB-06, SB-07, SB-18, SB-33, SB-36; AU7
  (precision and error handling across parts).
- Depends on: none.
- Rama: not needed (no intent question; the data shape is a fact to be established, A05).

##### SB-45 — SBM's throttled pass would hold the live-feed consumer thread and `_lock` through the query, the alert and the placement, with no handler of its own (ISSUE; Latent) (added at check: AU3 check C, proposed SB-45; RESOLUTION 4)
- Area and flow: SBM tick handling (STUDY 5.4, 5.8; threads, locks and errors): `on_tick` L82-L100 (the pass under
  `with self._lock`, L96-L100), `_check_breaches` L102-L131, `_get_exposed_trades` L133-L159, `_fire_emergency_exit`
  L161-L248, `_update_trade_exit` L250-L288; the wiring the docstring names (SBM L13) is main.py's
  `_tick_dispatcher` L2964-L2969, run on the live feed's single consumer thread (data/live_feed.py L563-L618).
- Issue category: failure handling (exceptions); concurrency (blocking under a lock on a shared thread). Categories
  examined: flow and state (`_last_check_time` set first); consistency across components (the dispatcher and the
  feed's queue).
- Intended behaviour and source: SBM L13 "Wired into the tick dispatcher in main.py alongside candle_store /
  shadow_tracker." and L14-L15 "Queries DB for open trades with exposed SL on a throttled interval (default 5s)."
  (IS-163). No source found states that the pass may block the feed or how its errors are handled; the live
  feed's own rule for its consumer (data/live_feed.py L603-L604 "FIX-029: bare except with CRITICAL log + traceback",
  "DO NOT re-raise: consumer thread must be immortal") is the nearest stated intent (HISTORICAL).
- Actual code path: SBM L92-L100 (`now - self._last_check_time < self._check_interval_sec` → return; then
  `with self._lock:` re-test, `self._last_check_time = now` at L99, `self._check_breaches()` at L100); L103 the query
  (`self._store.fetch_all(...)`, L140-L158) with no `try`; L110-L111 `float(trade["sl_initial"])`,
  `int(trade["qty_filled"])` with no `try`; L183-L203 the notifier send (its own `try`, ERROR on failure); L205-L242
  the LIVE placement (`place_order` L221-L229 and `_update_trade_exit` L237 in one `try`, CRITICAL on failure);
  L256-L288 the database write (its own `try`, ERROR and rollback); `self._lock = threading.Lock()` (L65). main.py
  L2964-L2969 (no `try` in the dispatcher); data/live_feed.py L605-L618 (`except Exception` → `log_exception` and
  CRITICAL "subscriber callback raised exception and was caught to protect consumer thread"); L36, L89 (queue
  capacity 10,000), L302-L316 (a full queue logs CRITICAL and calls `soft_kill("LIVEFEED_QUEUE_FULL")`).
- Actual behaviour and effective value (FACT about the file; Latent: no non-test code constructs SBM, SB-04): (1) A
  pass runs on whichever thread calls `on_tick`; wired as L13 says, that is the feed's consumer thread, so the whole
  pass (one query; for each breached trade a synchronous notifier send, a broker placement and a database write)
  runs on that thread while `_lock` is held; no other tick of any token is dispatched to any subscriber meanwhile,
  ticks queue up, and a queue that reaches 10,000 triggers the soft kill. (2) An exception from the query or from
  L110-L111 leaves `_check_breaches` and `on_tick` unhandled; wired inside `_tick_dispatcher` (no `try`), it skips
  `candle_store.on_tick` and `shadow_tracker.on_tick` for the rest of that tick batch and is logged CRITICAL by the
  feed (L605-L618); registered as its own feed callback instead, the same feed handler logs CRITICAL and the other
  callbacks are unaffected. (3) One exception aborts the whole pass, so the exposed trades after the failing row are
  not tested in that pass; because `_last_check_time` was set first (L99), the next attempt waits the full interval
  (5.0 s default, L50) and meets the same failure while its cause persists. (4) Exceptions inside the alert, the
  placement and the write are handled (P3-S106), so they do not reach the thread. Production value: SBM's thread,
  timings and whether the query ever raises are UNKNOWN / NOT ESTABLISHED (SB-32).
- Evidence and reasoning: P3-S101 (SBM's `on_tick` would run on the live-feed consumer thread; `_check_breaches`
  holds `_lock` across the query, the send, the placement and the write); P3-S102 (INTERPRETATION: the blocking and
  the skipped batch, main.py L2964-L2969, data/live_feed.py L602-L618, both confirmed at 970aabf); P3-S106 (no handler
  in `on_tick`, `_check_breaches` or `_get_exposed_trades`); P3-S076, P3-S071; IS-163. None of P3-S101, P3-S102,
  P3-S106 is cited by a draft record (B.6); SB-29, SB-35 and SB-43 cover other parts of the same functions.
- Result and classification: ISSUE (the pass's blocking and its unhandled exceptions on a shared thread); FACT for the
  static path; the consequences under wiring are INTERPRETATION of the code (as P3-S102). KNOWN DEFECT considered:
  (a) holds in part (the feed's handler keeps its thread alive, L605-L618) but no mechanism bounds the blocking or
  isolates SBM's errors from the dispatcher; (c) fails (SBM is not constructed; SB-04); not given.
- Severity or impact: Latent (needs a constructed, wired SBM). With it, a slow pass delays every tick consumer and can
  reach the queue-full soft kill; an exception skips the candle store's ticks for that batch and stops SBM's own
  protection pass for every exposed trade after the failing row. Basis: the code lines above; durations UNKNOWN.
  "Minor" not used.
- Owner: A11 (SBM); A01 (the dispatcher's wiring, main.py L2964-L2969); A05 (the feed's consumer thread and queue,
  interface only); A13 (the soft kill as consequence, interface only); A14 (the send's duration, interface only).
- Cross-reference: P3-S101, P3-S102, P3-S106; E-037, E-038, E-039, E-040; STUDY 5.4, 5.8; SB-04, SB-26, SB-29,
  SB-32, SB-35, SB-43; AU7 (threads and locks across parts).
- Depends on: none.
- Rama: not needed for the static facts (draft section 8, Q3 already asks whether SBM was meant to run).

### 7.4 MATCH records
STATUS: DONE (14-Dec-2026 13:32 IST); records SB-34 to SB-43 (10 MATCH)

Ten MATCH records, SB-34 to SB-43. A MATCH row says only that the code does what its intent source states, for the
behaviour named; the ISSUE parts of the same functions are in the records cross-referenced. Dormant code (BEM, SBM) is
audited for what it would do; its reachability is stated in each row.

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; categories examined; owner; cross-reference |
|---|---|---|---|---|---|
| SB-34 | BEM state and restart (STUDY 5.6; dormant): `__init__` L72-L98, `register_trade` L116-L157, `unregister_trade` L159-L166 | IS-158: BM6 L17 "register_trade / unregister_trade; in-memory state only (no new DB table)."; L27 "Does not persist state to DB (in-memory; reset on restart)" | `_tracked` and `_consecutive_failures` are dicts in memory (L96-L98); BEM's only SQL is the SELECT of L406-L412, so it writes nothing; it has no restore method; a trade enters only through `register_trade`, whose one non-test caller is OP's entry-fill branch (OP L2173-L2199) behind the gate that cannot open (SB-03). After a restart a tracked trade is not re-registered and its milestones are lost, as L27 states | P3-S068, P3-S069, P3-S092; P3-AP21; BEM L17, L27, L96-L98, L406-L412 | MATCH (the stated design; whether the design was wanted is not an AUDIT question). Categories: flow and state; intended against actual; failure handling (restart). Owner A11. Cross-reference: P3-AP21; E-023; SB-03, SB-25 |
| SB-35 | SBM breach test (STUDY 5.4; dormant): `_check_breaches` L102-L131 | IS-163: SBM L5-L7 "if the broker SL order is missing/unconfirmed AND current LTP has breached the initial SL price, fire an emergency market exit." | for each exposed trade not yet fired (L106-L107), `sl_initial` (L110) is compared with the cached LTP: LONG breaches when `ltp <= sl_initial`, SHORT when `ltp >= sl_initial` (L116-L120); a missing or non-positive LTP skips the trade (L112-L114); a breach calls `_fire_emergency_exit` with `qty_filled` and the product of the ENTRY or CO row (L122-L131). Example (INTERPRETATION of the code): LONG, `sl_initial` 990, LTP 989.5 → breach; LTP 990.5 → none. A direction other than "LONG" or "SHORT" never breaches | P3-S075, P3-S076; P3-AP22 (NARROWED, section 2.1) | MATCH: the comparison is with "the initial SL price" as the docstring states; that an advanced stop is not SBM's reference is recorded in SB-30. Categories: logic and calculation; intended against actual. Owner A11. Cross-reference: P3-AP22; E-038; SB-26, SB-29, SB-30 |
| SB-36 | STM trail arithmetic for favourable moves (STUDY 5.2): `_process_candle` L379-L423, `_compute_target_sl` L494-L530 | IS-140: ST4 L17-L20 "best_price tracked per trade (max for LONG, min for SHORT). steps_count = int((dist - trigger) / step). new_sl = entry * (1 + trigger + steps * step) for LONG. Only advance SL (never lower LONG SL; never raise SHORT SL)."; IS-137 to IS-139 (the two fractions) | `distance_pct = abs(best - entry) / entry` (L508); no trail below `trigger_pct` (L511-L512) or with `step_pct <= 0` (L515-L516); `steps_count = int((distance_pct - trigger_pct) / step_pct)` (L518); LONG `entry * (1 + trigger + steps * step)` and no return unless above `current_sl` (L521-L524); SHORT `entry * (1 - trigger - steps * step)` and no return unless below it (L525-L528). Example: LONG entry 1000, trigger 0.005, step 0.003, best high 1010 → distance 0.01, steps 1, new stop 1008.0; best 1004 → none. The tests state the same (tests/unit/test_smart_tgt_manager.py L345 to L476: `test_long_price_crosses_trigger_one_step` L357, `test_long_price_multiple_steps` L376, `test_long_price_retraces_sl_not_lowered` L394, `test_short_price_falls_trigger_pct_trail_fires` L449; `test_short_sl_never_raised` L479) | P3-S030 to P3-S032; P3-S033, P3-AP03 and P3-AP04 for the ISSUE parts; P3-M02 (the binary floating-point truncation at L518, one step short at an exact step multiple) (corrected at check: AU3 check A, SB-36; RESOLUTION 6 (AU3)) Draft wording: «P3-S030 to P3-S032; P3-S033, P3-AP03 and P3-AP04 for the ISSUE parts» | MATCH for favourable moves and the only-advance rule; the adverse-move case (absolute distance) is SB-05, the stop beyond the close SB-06, the rounding SB-18; the exact-multiple precision case (P3-M02) is an ISSUE part of SB-06. (corrected at check: AU3 check A, SB-36; RESOLUTION 6 (AU3)) Draft wording: «the stop beyond the close SB-06, the rounding SB-18.» Categories: logic and calculation; intended against actual. Owner A11. Cross-reference: E-012, E-016; R-52 (STM side); SB-05, SB-06, SB-18, SB-40 |
| SB-37 | STM broker-first order and the persist after a trail (STUDY 5.2, 5.6): `_modify_co_sl` L536-L697 | IS-149: ST5 L21-L22 "Ghost SL fix: modify broker first; update _tracked + DB only on confirm. Failure -> ERROR log + consecutive_failures counter."; H-6 L636-L644 "DB persist runs AFTER broker modify_order succeeded AND after memory mutation. On DB failure we do NOT roll memory back" | the broker call (L596-L600) precedes every state change; on success memory is updated under `_lock` (L619-L631), then `update_smart_tgt_state` runs (L645-L652) and a failure is logged at ERROR with the tag `SMART_TGT_TRAIL_DB_PERSIST_FAILED` and not re-raised (L653-L662); on an exception (L601-L615) or a non-terminal refusal (L682-L697) only `consecutive_failures` changes, with an ERROR line; a terminal refusal unregisters (L664-L680; SB-09) | P3-S036, P3-S039, P3-S040; R-30 (A03 Q-32, MATCH) | MATCH: the order of broker, memory and store and the failure handling are as ST5 and H-6 state. The swallowed persist and its restart consequence are SB-14's ISSUE part and SB-13; the alert threshold SB-16. Categories: flow and state; failure handling; intended against actual. Owner A11; A03 (the table, R-30's side). Cross-reference: E-017; R-30; SB-09, SB-13, SB-14, SB-16 |
| SB-38 | STM candle-close callback and its token filter; the candle store's read API (STUDY 5.2, 5.8): `__init__` L149-L151, `start` L170-L171, `stop` L215, `_on_candle_close` L358-L373, `_recompute_on_reconnect` L804 | IS-148: ST2 L12-L14 "Register self._on_candle_close with candle_store at construction."; ST11 L32-L33 "start() for DB recovery + re-register callback. stop() unregisters callback, clears _tracked (preserves DB)."; IS-140: ST6 L23-L24 "candle_store fires fn(CandleData) for all symbols. Filter by instrument_token." | the callback is registered at construction when enabled (L150-L151) and again at `start` (L171; CS L197-L201 adds it only once, "LF13 ... Idempotent"); `stop` removes it (L215; CS L203-L209, no-op when absent); `_on_candle_close` returns when disabled (L363-L364) and selects tracked trades whose `instrument_token` equals the candle's (L366-L370) before processing each (L372-L373); the reconnect recompute reads `self._candle_store.get_candles(token, n=_MAX_HISTORY_CANDLES)` (L804), the store's read API (CS L211). ST6's "Fast path: dict lookup" (L24) is a scan of `_tracked` (L367-L370): a performance wording with no behaviour difference | P3-S002, P3-S017, P3-S026, P3-S030, P3-S045; R-43 (A05 CA-25, MATCH; AU4 records its side) | MATCH. The token-0 case is SB-17, the history window SB-07. Categories: flow and state; consistency across components (the store's API). Owner A11; A05 (the store's API). Cross-reference: E-001, E-011; R-43; SB-07, SB-17 |
| SB-39 | STM small public helpers (STUDY 5.2): `set_instrument_cache` L153-L155, `disable` L228-L231, `tracked_trade_ids` L320-L323, `size` L325-L328 | IS-148: ST12 L34 "enabled=False or disable(): register/candle/reconnect all no-op."; the method docstrings L154 "wire InstrumentCache for tick_size lookup", L229 "Runtime disable. All subsequent operations become no-ops.", L321 "Return snapshot list of currently tracked trade_ids.", L326 "Return number of currently tracked trades." | `set_instrument_cache` stores the cache (L155; called at main.py L2989); `disable` sets `_enabled = False` under `_lock` (L230-L231), which `register_trade`, `on_reconnect`, `_on_candle_close` and `start` test; `tracked_trade_ids` returns a list copy under `_lock` (L322-L323); `size` returns the count under `_lock` (L327-L328) | P3-S028, P3-S098 | MATCH, each as its docstring states. That `disable` has no non-test caller is part of SB-01; the unlocked reads of `_enabled` are SB-08. Categories: intended against actual; flow and state. Owner A11. Cross-reference: E-002, E-005, E-008, E-009; SB-01, SB-08 |
| SB-40 | Configuration (Q8) for the `smart_tgt` keys other than `enabled`, and the literals with no key (STUDY 5.7): SYS L641-L646; CL L1671-L1701; readers OP L2230-L2231, main.py L2986-L2987 | IS-137 to IS-139 (SYS L643 "arm trailing once price moves this fraction toward target (0.5%)", L644 "trail step size once armed (0.3%)"; CL L1688-L1689 "fraction of entry price before first SL trail fires", "fraction of entry price per subsequent trail step"; CL L1696-L1699 "must be a positive fraction < 1"); IS-145 (SYS L646 "CRITICAL alert after this many consecutive modify failures"); IS-176 (SYS L645, CL L1681-L1684, the volume flag) | committed values (FACT about the file): `trigger_pct: 0.005`, `step_pct: 0.003`, `volume_dependent_trails: false`, `max_modify_failures: 3` (SYS L643-L646); `SmartTgtConfig` (extra "forbid"; the first four fields required, `max_modify_failures` default 3; validator (0, 1) on the two fractions, L1693-L1701); `trigger_pct` and `step_pct` are passed per trade by OP L2230-L2231 with no fallback and used by STM L509, L514 (SB-36); `volume_dependent_trails` reaches STM L110 (main.py L2986); `max_modify_failures` reaches STM L107 as `max(1, value)` (main.py L2987); the dashboard reads the block for display only (ops_dashboard/backend/services/capacity.py L127, L303-L308). Literals with no key: STM `_MAX_HISTORY_CANDLES = 390` (L65, "LF14: 1 full trading day of 1-min candles"), two executor workers (L146), the 5.0 s stop wait (L217), the 0.05 tick fallback (L747); BEM `modify_max_retries` 3 and backoff 2.0 s (L78-L79), thresholds 60, 80 and 40 (L123-L125), the 0.001 skip (L128); SBM `check_interval_sec` 5.0 (L50) (a constructor parameter with no key). SBM's buffer is not a literal with no key: SBM takes `emergency_exit_buffer_pct` as a constructor parameter (SBM L51, default `EMERGENCY_EXIT_BUFFER_PCT`, orders/price_math.py L124), and a key exists, `capital.emergency_exit_buffer_pct` (SYS L206, committed 0.01, "FIX-181: emergency/kill exits use marketable LIMIT (LTP ± 1%)"; CL L351 with validator L374-L379), passed to the kill switch (main.py L2250) and OP (main.py L3084); price_math L123 says the constant is "Overridable via capital.emergency_exit_buffer_pct" (IS-459): keyed, not wired to SBM (never constructed); committed value equal to the default (FACT about the file). (corrected at check: AU3 check A, SB-40; RESOLUTION 6 (AU3)) Draft wording: «and the buffer `EMERGENCY_EXIT_BUFFER_PCT` (L51; orders/price_math.py L124, 0.01).» Production values: UNKNOWN / NOT ESTABLISHED (SB-33) | P3-S094, P3-S096, P3-S097; R-24 (A02 K-67, MATCH); R-52 (A10 AX-04, MATCH; AU1 records its side) | MATCH for definition, schema, loader, validation, read sites and effect of these keys. Not covered here: `enabled` (SB-01), the per-strategy fields (SB-19), the empty volume branch (SB-20), the CRITICAL path's missing callback (SB-16), "toward target" against an absolute distance (SB-05). Categories: consistency across components; intended against actual. Owner A11; A02 (the keys and loader), A10 (OP's read). Cross-reference: R-24, R-52; SB-01, SB-05, SB-16, SB-19, SB-20, SB-36 |
| SB-41 | The dormant classes' SQL, broker and A09 helper calls (STUDY 5.3, 5.4): BEM L280-L294, L406-L412; SBM L140-L158, L213-L229, L257-L283 | IS-172 (02_REPOSITORY_AND_FILE_MAP.md L3515 "`orders` \| 2 \| 714 \| not import-reachable from an entry point", the two files' 419 and 295 lines); IS-168 (EM L335-L342, both "expected-absent"); IS-160 (BM8 L20 "adapter.modify_order(broker_order_id, trigger_price=new_sl) for SL advance.") | BEM: one SELECT (L406-L412), `modify_order(broker_order_id, price=new_limit, trigger_price=new_trigger, symbol=...)` (L289-L294), helpers `round_to_tick` and `calc_sl_limit_price` (L280-L283). SBM: one SELECT (L140-L158), an UPDATE and an INSERT in one transaction (L257-L283), `place_order` (L221-L229) and `marketable_limit_price` (L214-L216). No non-test code constructs either class (searches of 1.1), so none of these calls runs on the committed wiring | P3-S010, P3-S063, P3-S066, P3-S073, P3-S077, P3-S080; L1-030 (A03 R-34, MATCH), L1-087 (A09 PD-28, MATCH), R-40 (A04 CS-28, MATCH) | MATCH: the calls exist as the records list them and are unreachable, as the registry and the file map state. What each call would do is in SB-23 to SB-29; the run time is UNKNOWN (SB-32). Categories: consistency across components; flow and state. Owner A11; A03, A04, A09 (their sides, cross-reference only). Cross-reference: L1-030, L1-087, R-40; E-032, E-040; SB-03, SB-04, SB-32 |
| SB-42 | A11's consumers in main.py (AUDIT flow 14, A11 side): main.py L85, L1603, L1753, L2964-L2994, L3071-L3072, L3976, L4255 | IS-169 (main.py L2991 "Reconnect chain (ST13, MAIN8 step 11)", L3071 "BL-7b: CO_PLUS_TGT trail wiring", L3072 "BL-7b: trigger_pct/step_pct"); IS-147 (ST13 L35-L37 "Reconnect chaining owned by main.py. on_reconnect() must be called AFTER candle_store.mark_reconnect()") | STM is imported (L85), constructed (L2973-L2988), given the instrument cache (L2989), chained after `candle_store.mark_reconnect` in the reconnect callback (L2992-L2994, in the order ST13 states), passed to OP with the `smart_tgt` config (L3071-L3072), started (L3976) and stopped in the shutdown routine (parameter L1603, call L1753, passed at L4255). The tick dispatcher (L2964-L2971) feeds the candle store and the shadow tracker only; BEM and SBM have no consumer | P3-S001, P3-S003 to P3-S008, P3-S010; L1-009 (A01 M-44, MATCH) | MATCH for the consumer map as wired. That STM receives no trade is SB-02; SBM's stale "wired" docstring SB-04; the half-built reconnect recompute SB-07. Categories: flow and state; consistency across components. Owner A01 (main.py); A11 (the consumers). Cross-reference: L1-009; SB-02, SB-04, SB-07, SB-13 |
| SB-43 | BEM and SBM small helpers (STUDY 5.3, 5.4; dormant): BEM `set_instrument_cache` L100-L102, `_tick_for` L104-L112, `register_trade` L116-L157, `unregister_trade` L159-L166, `tracked_ids` L182-L184, `_compute_partial_lock_sl` L244-L252; SBM `set_token_map` L69-L70, `_tick_for` L72-L80, `on_tick` L82-L100, `fired_count` L290-L292, `reset_fired` L294-L295 | IS-158 (BM2 L13 "Two milestones per trade: breakeven (60%) and partial_lock (80%)."; BM6 L17; BEM L101 and L105 "FIX-181 ... falls back to DEFAULT_TICK"; L247 "BM2: SL at partial_lock_sl_pct% of target distance from entry."); IS-163 (SBM L14-L15 "Receives tick dict {instrument_token, last_price, ...}. Queries DB for open trades with exposed SL on a throttled interval (default 5s)."; SBM L73 "falls back to DEFAULT_TICK") | BEM: the cache setter (L102); the tick lookup falls back to `DEFAULT_TICK` (0.05, orders/price_math.py L27) when the cache is absent, the value is not positive or the lookup raises (L106-L112); `register_trade` skips a target within 0.001 of entry (L128-L133), is idempotent (L134-L136) and stores the 60, 80 and 40 defaults or the caller's values (L123-L125, L137-L146); `unregister_trade` removes under `_lock` and returns whether found (L161-L166); `tracked_ids` returns a copy (L183-L184); partial lock = entry ± `partial_lock_sl_pct`/100 × target distance (L248-L252; example LONG entry 100, target 110, 40 → 104.0). SBM: the map setter (L70); the same tick fallback (L74-L80); `on_tick` ignores a missing token or a non-positive LTP (L83-L86), caches the LTP for a mapped token (L88-L90) and runs at most one check per interval under a double test with `_lock` (L92-L100), default 5.0 s (L50); `fired_count` (L291-L292) and `reset_fired` (L295) | P3-S053, P3-S054, P3-S057, P3-S061, P3-S070, P3-S071, P3-S082 | MATCH, each as its docstring or design text states. The ISSUE parts of the same functions: NaN or infinite ticks (SB-18), the unordered thresholds (SB-24), the empty token map (SB-04), the permanent fired set (SB-29); the unlocked LTP-cache write (L88-L90) is a single dict assignment, examined, and the races across parts are AU7's. Categories: intended against actual; logic and calculation. Owner A11. Cross-reference: E-024 to E-027, E-029, E-031, E-035 to E-037, E-042, E-043; SB-04, SB-18, SB-24, SB-29 |

##### SB-02 — STM receives no trade on the committed wiring: OP's CO_PLUS_TGT gate is never met and no restart route adds one (MATCH with a recorded conflict) (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2; the block moved from draft section 3 to this table's section, ID kept) Draft wording: «(ISSUE)»
- Area and flow: how a trade enters STM (STUDY 5.1): OP's entry-fill handler, FH-05 branch 2 (OP L2201-L2240); STM's
  start-up recovery (STM L161-L204); OP's fill-map rehydration (OP L810-L825).
- Issue category (and categories examined): intended against actual; consistency across components; flow and state.
  Examined also: failure handling (OP L2232-L2240), weakness (a constructed, started manager with nothing to do).
- Intended behaviour and source: IS-141 (STM ST1 L11 "Trail via CO trigger_price modification, not cancel-replace
  (P8_P13)"; STM L45 "Does not modify LIMIT_TRIPLE trades (CO only per P8_P13)"; CO L42 "Does not modify the CO SL
  after placement (smart_tgt_manager's job)"); IS-182 (OP L2201-L2203 "BL-7d: register CO_PLUS_TGT trades with
  SmartTgtManager for SL trailing. LIMIT_TRIPLE legs have static SL orders already at the broker; CO legs have a
  CO_TRIGGER that needs server-side trail updates."); IS-173 (CO L12 "Per P8/P13: CO is the default protocol for
  intraday strategies."; 13 of 16 strategy files `order_protocol: "CO_PLUS_TGT"`); IS-174 (13 strategy files
  `smart_tgt_enabled: true`); IS-137 (`enabled: true`). Later sources: IS-168 (EM, "Frozen 01-Aug-2026",
  L184-L190: smart_tgt "state: expected-dormant", reason "starved — protocol never assigned (order_placer.py:949
  unconditional default, X6); modify_order 0 ever; exits thread CLOSED"; EM rule 3, L11-L13: "A dormant entry going
  acted>0 is a MISMATCH — never edit the state to silence it without the decision that makes the new behaviour
  intended."); IS-173 (CO L111-L112 "CO is declared by 12/15 YAMLs and discarded at :949 (X6)"); IS-170
  (docs/audit/audit_05jul2026.md L706 "Decide trailing intent: if wanted, wire BreakevenManager ...; if not, delete it
  and the SmartTgt wiring — one SL owner"); IS-171 (docs/audit/integrity_audit_2026.md L1266-L1269
  "structurally unreachable under the forced LIMIT_TRIPLE — running-but-starved"). Added at check (the decisive later sources; AU3 check A, SB-02; RESOLUTION 2.2): IS-446, docs/audit/forward_shadow_scoping_2026-07-24.md L17-19 ("§1 — Exits thread CLOSED"; "Agreed by Rama + ChatGPT, 24-Jul. No further exit test / mechanism / Cover-Order / order-modification work; the trailing stop, breakeven manager, and structure-exit manager all stay exactly as-is"), later-dated than every activation source (IS-442, P8_P13 of 14-Apr-2026; ST1; BL-7d; the strategy fields; audit L706 of 5-Jul; D4 of 19-Jul, IS-448; the v2 design specification, IS-458) and naming the trailing stop and Cover-Order work; IS-447 (the same day: the trailing stop is unreachable by construction, so "as-is" meant starved); IS-450 (25-Jul: smart_tgt named among the starved consumers; "THIS DOES NOT REOPEN THE EXITS THREAD"); IS-451 L204-L206 (the registry's `reason:` encodes "dormant-by-decision" or "dormant-by-registered-finding"; STM's reason, EM L190, cites the closure: "exits thread CLOSED"); IS-453 (STM L118-L120 "Starved today"). A dated record of a decision on what the system is to be is an intent source (documents family; RESOLUTION 8.4). (added at check: AU3 check A, SB-02; RESOLUTION 2.2)
- Actual code path: OP L572 `default_order_protocol: str = "LIMIT_TRIPLE"`, stored L617; main.py L3061-L3087 passes
  no `default_order_protocol`; OP L961 `order_protocol = self._default_protocol` (git grep of `default_order_protocol`
  and `.order_protocol` outside tests finds no other selection site); the `_FillEntry` protocol is copied from the
  placement (OP L530); OP L2204-L2208 `fill_entry.order_protocol == "CO_PLUS_TGT" and self._smart_tgt_manager is not
  None and self._smart_tgt_config is not None`; OP L818-L820 skip every row whose leg is not SL, TGT or EOD, so no
  ENTRY fill after a restart reaches the gate; STM `start()` recovers only `smart_tgt_state` rows (STM L173; SS
  L2304-L2306), and the only INSERT into that table is SS L2259, called only from STM L283 (`register_trade`).
- Actual behaviour and effective value: every committed entry is LIMIT_TRIPLE, so the gate is false for every fill;
  STM is constructed (main.py L2973), started (main.py L3976) and fed candle callbacks for an empty `_tracked`; no
  stop is trailed. FACT about the code; production behaviour UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P3-S011, P3-S012, P3-S017, P3-S022; A10 AS-01; A07 XS-19. The design and configuration
  sources intend CO trades to be trailed; the later registry and audit texts record dormancy as the expected state and
  defer any change to a decision; the code resolves the conflict towards dormancy. A reading as "MATCH with a recorded
  conflict" (the registry is later-dated and names STM) is tenable; the record is an ISSUE because the registry states
  a telemetry expectation pending "the decision that makes the new behaviour intended" (EM L11-L13; audit L706) while
  the committed configuration (SYS L642; 13 strategy files) still says enabled. Both readings are put to Claude
  (section 12). Corrected at check (AU3 check A, SB-02; RESOLUTION 2.2): the writer's ground for ISSUE (the registry waits for "the decision that makes the new behaviour intended", EM L11-L13) does not hold once the 24-Jul decision is found: the decision keeps the starved state, and rule 3 governs a future activation, not the present dormancy; a later-dated source that names the subject replaces the earlier: MATCH with a recorded conflict (conflict: P8_P13, ST1, BL-7d and the committed `enabled: true` and 13 `CO_PLUS_TGT` files against the 24-Jul closure and the 01-Aug registry). The writer's ISSUE reading is recorded as the conflict: if the closure is read as a freeze on work rather than a statement of intended behaviour, the ISSUE reading would stand; the check finds that reading weaker, because the closure names order-modification and Cover-Order work expressly and the same-day record defines the state kept. SB-01 (the "ACTIVE" text) is unaffected and stays ISSUE.
- Result and classification: MATCH with a recorded conflict (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «ISSUE». FACT (the wiring); HISTORICAL (the sources); INTERPRETATION (the reading of the
  conflict). KNOWN DEFECT considered: (a) holds (the registration gate is implemented); (b) holds (the gate is false
  for certain on every committed entry); (c) fails (the case, a CO trade to trail, is not produced by the documented
  set-up); (d) fails (the later sources intend the dormancy: IS-446; EM L184-L190) (corrected at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «(d) contested (EM L184-L190 records dormancy as expected)». Not given.
- Severity or impact: at the committed values no position's stop is trailed; the initial protective orders are not
  STM's (AU1's subject). The alert text claims monitoring ACTIVE (SB-01).
- Owner: A11 (STM's reachability); A10 (protocol selection and the gate; AS-01); A01 (wiring); A07 (the strategy
  field).
- Cross-reference: P3-AP02; FH-05 branch 2; L1-004, L1-091 (added side, disposition in AU1), L1-094 (STM part), R-44;
  SB-01, SB-17, SB-14, SB-31; A10 AS-01 (an ISSUE on a related subject that cites neither record; A10's record is unchanged; pointer for the step-8 discussion only) (added at check: AU3 check H.4-1; RESOLUTION 2.2).
- Depends on: none.
- Rama: the 24-Jul record is a HISTORICAL account of a Rama decision, so no new intent question is needed for the dormancy itself; Q2 stays only as a confirmation question (section 8; not asked) (corrected at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «whether stop trailing was intended on the live system would need Rama's intent (section 8, Q2)».


##### SB-46 — No committed path subscribes an open position's token, so STM and BEM would receive no candle for it (MATCH with a recorded conflict; the alternative reading is ISSUE) (added at check: AU3 check C, proposed SB-46; RESOLUTION 4)
- Area and flow: the candle input of the managers (STUDY 5.1, 5.2, 5.3): data/live_feed.py `subscribe` L173-L197
  (MODE_LTP, L191), `_on_connect` L324-L364 (re-subscribes only the tracked set, L340-L353); CS `_close_candles`
  L253-L368 (a real candle only for a token with ticks; a synthetic one only for a token with history, L281-L287);
  OP's STM registration L2201-L2240 (no subscription), OP L3361 onward (`_add_to_exit_retry`; its call at L3404 is the one non-test caller of
  `subscribe()`); STM L46 "Does not subscribe to EventBus (driven by candle_store callback)"; STM, BEM and SBM hold no
  reference to the live feed (no `subscribe` or `live_feed` in the three files).
- Issue category: intended against actual; flow and state (an input that never arrives). Categories examined:
  consistency across components (registration against subscription); configuration (none: no key governs it).
- Intended behaviour and source: (earlier) IS-458, docs/v2_design_spec.md L3 "Status: LOCKED", L9 "Document
  version: 1.0 — 2026-04-14", W.7 L782-L783 "Live feed subscribes to ALL open positions (not empty for WARM)" /
  "Smart TGT manager registers all open positions from state_store", R.6 L845-L848 "Smart TGT manager: register
  recovered positions ... Live feed: subscribe + recompute candle history". (Later) IS-450, docs/SYSTEM_MAP.md
  L82, 25-Jul-2026: "THE LIVE TICK→CANDLE FEED IS DELIBERATELY DORMANT. THIS IS A DECISION, NOT A BACKLOG ITEM", "THE
  DECISION: leave the tick feed dormant. Nothing subscribes; nothing ever has", naming `smart_tgt` and
  `BreakevenManager` among the starved consumers, with a reopen trigger "(a) a LIVE SAFETY dependency on ticks is
  identified ... or (b) the ENTRY work materially changes"; L83 "(2) no candle EVER ARRIVES" as one of three
  independent causes of the dormant trail; docs/audit/tick_candle_dormancy_25jul2026.md L193-L195 ("This does not
  reopen the exits thread ... it corrects the cost estimate attached to that decision"). The legacy code's own
  tripwire comment: data/live_feed.py L178-L179 "effect-telemetry (frozen A2.3): ANY call is the dormancy tripwire
  (only latent caller: order_placer exit-retry — IA-P1-06)." The 25-Jul lines read do not name who made the feed
  decision; its leg (4) rests on the 24-Jul exits closure, which names Rama (IS-446).
- Actual code path: as listed under Area and flow; main.py L2964-L2971 (`_tick_dispatcher` registered); OP L3404
  `self._live_feed.subscribe([instrument_token])` inside `_add_to_exit_retry`.
- Actual behaviour and effective value (FACT about the file): no committed path subscribes the token of an open or
  recovered position: OP registers a trade with STM (and would with BEM) without subscribing; STM's `start()` restores
  rows without subscribing; the feed's connect re-subscribes only tokens already passed to `subscribe()`. So on the
  committed wiring no tick, hence no real or synthetic candle, exists for such a token, and STM's `_on_candle_close`
  and BEM's `on_candle_close` are never called for it; SBM's `on_tick` would see no tick either. The one exception is
  a token that the exit-retry path has subscribed (a trade awaiting its first LTP for an exit retry): candles then
  flow for it for the rest of the process (SYSTEM_MAP L82 hazard (i), HISTORICAL). Production subscriptions:
  UNKNOWN / NOT ESTABLISHED (the legacy records' counts, "connected 32 times and carried 0 tokens, 0 ticks, ever",
  SYSTEM_MAP L82, are HISTORICAL accounts).
- Evidence and reasoning: P3-S013 (EV-P3: candles only for subscribed tokens; the only non-test `subscribe()` caller
  is OP L3404), cited by no draft record (B.6);
  IS-450, IS-458, IS-446; SB-02 (registration, the first cause), SB-03 (BEM never
  constructed, the third), SB-33 (narrowed in section A for this reason).
- Result and classification: MATCH with a recorded conflict, by the same reading as SB-02 as corrected (section A):
  the later dated decision states the actual state (nothing subscribes) as intended and supersedes the LOCKED
  v2 design's "subscribes to ALL open positions"; the conflict is recorded. Alternative reading, if Claude does not
  take the 25-Jul text as a decision with authority (its maker is not named in the lines read): ISSUE (intended
  against actual, against IS-458), Latent while no trade is registered. KNOWN DEFECT: not applicable to the MATCH
  reading; under the ISSUE reading (c) fails (no registered trade; SB-02) and (d) holds (the 25-Jul text names it).
- Severity or impact: none at the committed wiring under either reading (no trade is registered, SB-02); the subject
  makes SB-05 to SB-11, SB-16, SB-17 and the trail-persist part of SB-14 unreachable even for a registered or
  recovered trade (SB-33 as corrected).
- Owner: A05 (the feed and the subscription) and A01 (boot wiring) for the subscription; A11 for the consumer side
  (STM, BEM, SBM); A10 (OP's registration site, interface only).
- Cross-reference: P3-S013; E-011; STUDY 5.1; SB-02, SB-03, SB-04, SB-33, SB-38; A05 records on the dormant feed
  (A05 XC-06 is in the slice as L1-068, B-068) and IA-P1-06 (legacy register, HISTORICAL).
- Depends on: none.
- Rama: a confirmation question only if Claude takes the alternative reading: whether the 25-Jul "leave the tick feed
  dormant" decision was Rama's (as the 24-Jul exits closure is recorded to be).

### 7.5 Handoffs to other topics
STATUS: DONE (14-Dec-2026 13:33 IST)

Each row names what A11 hands to or cites from the topic. Nothing in another topic's record or Open Issues Register
entry is changed, reclassified, answered or closed; the inherited items keep their original fields (section 2.3).

| Topic | Their IDs (as inherited or cited) | What A11 hands or cites (records) |
|---|---|---|
| A01 main.py (wiring and call sites) | C36a (L1-004), C37 (L1-005), M-44 (L1-009, MATCH) | the literal `enabled=True` at main.py L2979 (SB-01); the wiring of STM, BEM and SBM and their consumers (SB-02, SB-03, SB-04, SB-42); the reconnect lambda L2992-L2994 (SB-07); the start and shutdown order L1753, L3960-L3976 (SB-13); the constructor with no `on_critical_failure` (SB-16); the start-up guard's call site L3436-L3443 (SB-30, cross-reference only); the tick dispatcher's wiring, main.py L2964-L2969 (SB-45), and no boot subscription of an open position's token (SB-46) (added at check: AU3 check F.1, A01 (if accepted); RESOLUTION 4) |
| A02 configuration definitions | K-28 (L1-015), K-67 (R-24, MATCH), T-14 (L1-010) | the `smart_tgt` keys, their reads and effect (SB-01, SB-40); the per-strategy `smart_tgt_*` fields with no reader (SB-19); BEM's `trailing_sl_*` fields with no validator (SB-24); the loader's volume comment (SB-20); config_auditor finding A4 (SB-30, cross-reference only); SB-40's SBM buffer key `capital.emergency_exit_buffer_pct` (SYS L206; CL L351, L374-L379; not passed to SBM); the registry file `config/expected_managers.yaml`, which the index's path rule gives to A02 (index L66, "`config/` (all YAML and CSV, except `config/cron_registry.yaml`)"), cross-reference only (added at check: AU3 check F.1, A02; RESOLUTION 6 (AU3)) |
| A03 schema (A11's own reads, writes and predicates) | Q-09 (L1-025, added side; disposition in AU5), Q-12 (L1-026), Q-32 (R-30, MATCH), R-14 (R-07, UNKNOWN kept), R-34 (L1-030, MATCH), U-06 (L1-031) | STM's `smart_tgt_state` writes and predicates (SB-14, SB-15); BEM's SL lookup against the status CHECK (SB-23); SBM's exposure query and its trades and orders writes against the schema comments (SB-26, SB-28); R-07 stays UNKNOWN / NOT ESTABLISHED (SB-33) |
| A04 broker protocol, adapter, rate limiter, order monitor | OA-16 (R-09, added side; disposition in AU2), OA-20, OA-22 (L1-035), RD-12 (L1-040), CS-04 (L1-044), RL-04 (L1-047), CG-11 (L1-053), CS-28 (R-40, MATCH), CG-27 (R-42, MATCH) | the trail's call and its variety (SB-11; broker answer SB-31); the 0.0 quote (SB-12); the substring classification (SB-09, SB-25); the two tokens (SB-10); rounding and the adapter's snap (SB-18); BEM's modify with `symbol` (SB-25); SBM's `place_order` without `market_protection` (SB-27); the status mapping behind SBM's live-stop set (SB-26); the broker's answers to BEM's and SBM's orders (SB-32) |
| A05 feed and caches | CA-01 (L1-058), CA-05 (L1-059), CA-11 (L1-060), CA-14 (R-13), CA-25 (R-43, MATCH), IN-03 (L1-062), XC-06 (L1-068), HA-03 (M2 pointer) | candle volume (SB-20); the reconnect history and synthetic candles (SB-07); the store's callback and read API (SB-38); the tick values in the instrument cache (SB-18, SB-33); the feed consumers documented for BEM and SBM (SB-03, SB-04); BEM's unfiltered candle callback (SB-22); the hollow-tick filter, data/live_feed.py L580, which passes NaN and infinity (SB-44); the consumer thread and its queue (SB-45); the subscription (SB-46) (added at check: AU3 check F.1, A05 (if accepted); RESOLUTION 4) |
| A07 strategies | XS-19 (R-44, MATCH) | the strategy files' `order_protocol` and `smart_tgt_*` values (SB-02, SB-19) |
| A09 prices and capital formulas | PD-02 (L1-083), PD-04 (R-15), PD-28 (L1-087, MATCH) | `DEFAULT_TICK` and the tick fallbacks (SB-18); BEM's use of `calc_sl_limit_price` and the non-positive limit (SB-25, SB-32); the helper calls in the dormant classes (SB-41); A09's formulas are not re-audited (D-49) |
| A10 entry and exit legs (OP, CO) | AL-06 (L1-094), AS-01 (L1-091, added side; disposition in AU1), AX-04 (R-52, MATCH), AX-07 (R-53, MATCH) | OP's CO_PLUS_TGT and `trailing_sl_enabled` gates (SB-02, SB-03); OP's token-0 comment (SB-17); OP's unregistration handlers (SB-14, SB-30); OP's unused `new_trade_id` import (SB-21); the fill handling of SBM's 'EOD' row (SB-28); row multiplicity (SB-23, SB-33); FH-05 branches 1 and 2 (section 2.5); FH-38 cited only (SB-11); the fill price as STM's entry, interface (SB-44); the registration site subscribes nothing, interface (SB-46) (added at check: AU3 check F.1, A10 (if accepted); RESOLUTION 4) |
| A12 session close, square-off, closure, reconciliation | U-06's EOD rule (via L1-031, A03's item); check 8 and check 9 of the reconciler (cited, no ID in the slice) | eod_cleanup step 3 and the `smart_tgt_state` rows (SB-13, SB-15) (scripts/eod_cleanup.py, whose step 3 this is, is A12's by the index, Appendix A L311; see the A19 row) (added at check: AU3 check F.1, A12; RESOLUTION 6 (AU3)); the reconciler's terminal markers (SB-09); check 8 CO_SL_DRIFT (SB-08); the FIX-155 guard that counts SBM's 'EOD' MARKET row (SB-28, SB-30); closure of a trade after an emergency exit (SB-29) |
| A13 kill switch | none in the slice | the managers read no kill-switch state (SB-30); the queue-full soft kill as a consequence, interface (SB-45) (added at check: AU3 check F.1, A13 (if accepted); RESOLUTION 4) |
| A14 alerting | none in the slice | STM's CRITICAL with no callback or notifier (SB-16); OP's "Smart TGT monitoring" text (SB-01); SBM's alert severity and timing (SB-27); cross-reference only; the send's duration under SBM's lock (SB-45) (added at check: AU3 check F.1, A14 (if accepted); RESOLUTION 4) |
| A15 reports | none in the slice | the expected-managers registry's consumer core/effect_telemetry.py (A15, index L183) and the registry file config/expected_managers.yaml (A02, by the index's path rule, index L66) (SB-03, SB-04; cross-reference only) (corrected at check: AU3 check F.1, A15; AU3 check G point 9; RESOLUTION 6 (AU3)) Draft wording: «the expected-managers registry entries for the three classes, read by core/effect_telemetry.py (SB-03, SB-04; cross-reference only; the topic of the registry's reader is an open point, section 12)» |
| A19 scripts | none in the slice | none (scripts/eod_cleanup.py is A12's by the index, L311, not A19's, whose subject is testing, L224-L228; its step 3 is in the A12 row) (corrected at check: AU3 check F.1, A19; AU3 check G point 9; RESOLUTION 6 (AU3)) Draft wording: «scripts/eod_cleanup.py step 3 (SB-15, cross-reference only)» |
| AU7 (Round 3 part that consolidates the races across parts, P7) | none in the slice (the writer's brief section 2 item 7 and section 3: "AU7 consolidates") | STM's concurrent modifies (SB-08); the managers' lack of coordination with other exit paths (SB-30); SBM's unlocked LTP cache (SB-43); precision and invalid values (SB-44); a lock held on a shared thread (SB-45) (added at check: AU3 check F.1, AU7 (if accepted); RESOLUTION 4) |

### 7.6 Totals
STATUS: DONE (14-Dec-2026 13:34 IST)

#### 7.6.1 Records by result (46 records: SB-01 to SB-46; no ID reused or renumbered; counted by tools/counts.py over the assembled section 7) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(43 records, SB-01 to SB-43)»)

| Result | Count | Records |
|---|---|---|
| ISSUE | 19 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «18») | SB-01, SB-04 (its MATCH part became an ISSUE part at check: AU3 check A, SB-04), SB-05, SB-08, SB-09, SB-10, SB-11 (static; its broker part UNKNOWN, SB-31), SB-12, SB-13, SB-15, SB-16, SB-17, SB-21, SB-22, SB-23, SB-25, SB-26, SB-44, SB-45 (added at check: AU3 check C, proposed SB-44 and proposed SB-45; RESOLUTION 4) (corrected at resolution: AU3 check F.2, 6.1; RESOLUTION 2.2, 13; recomputed at assembly; draft wording: «SB-01, SB-02, SB-05, SB-08, SB-09, SB-10, SB-11 (static; its broker part UNKNOWN, SB-31), SB-12, SB-13, SB-15, SB-16, SB-17, SB-19, SB-21, SB-22, SB-23, SB-25, SB-26»: SB-02 moved to MATCH, SB-19 gained a MATCH part) |
| ISSUE with a MATCH part (or parts) | 12 | SB-03, SB-06, SB-07, SB-14, SB-18, SB-19 (gained a MATCH part at check: AU3 check A, SB-19), SB-20, SB-24, SB-27, SB-28, SB-29, SB-30 (corrected at resolution: AU3 check F.2, 6.1; RESOLUTION 13; recomputed at assembly; draft wording: «SB-03, SB-04, SB-06, SB-07, SB-14, SB-18, SB-20, SB-24, SB-27, SB-28, SB-29, SB-30») |
| of which a MATCH part is "MATCH with a recorded conflict" | 3 | SB-03 (BEM absent: the 24-Jul closure, the registry reason and PATHS.md L408 replace BEM's usage text), SB-19 (the per-strategy values: CL L1675-L1679 "Per-strategy overrides are intentionally NOT supported here" replaces the schema's "from strategy.…" comments), SB-27 (the marketable LIMIT: FIX-181 replaces "MARKET") (corrected at resolution: AU3 check F.2, 6.1; RESOLUTION 13; recomputed at assembly; draft wording: «SB-03 (BEM absent: the later registry and PATHS.md replace BEM's usage text), SB-04 (SBM absent: the later registry replaces the docstring's wiring), SB-27 (the marketable LIMIT: FIX-181 replaces "MARKET")») |
| UNKNOWN / NOT ESTABLISHED | 3 | SB-31 (A11-U-12), SB-32 (A11-U-13), SB-33 (P3-S115, P3-S118; R-07 kept) |
| MATCH | 12 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «10») | SB-02 (MATCH with a recorded conflict, whole record; result changed at check: AU3 check A, SB-02; RESOLUTION 2.2), SB-34 to SB-43, SB-46 (MATCH with a recorded conflict; the alternative reading ISSUE recorded; added at check: AU3 check C, proposed SB-46; RESOLUTION 4) (draft wording: «SB-34 to SB-43») |
| Total | 46 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «43») | ISSUE 31 + UNKNOWN 3 + MATCH 12 (draft wording: «ISSUE 30 + UNKNOWN 3 + MATCH 10») |

UNKNOWN parts inside ISSUE records (not counted separately): SB-09 (the broker's reason texts), SB-11 (the broker's
answer), SB-12 and SB-18 (data shapes, SB-33), SB-23 (row multiplicity, R-07), SB-44 (the input shape), SB-45 (the pass durations) (added at check: AU3 check F.2, 6.1; RESOLUTION 4, 13; recomputed at assembly).

#### 7.6.2 KNOWN DEFECT and severity

- KNOWN DEFECT given: none. Condition (c) fails in every record where it was reached: STM has no registrable trade on
  the committed wiring (SB-02) and BEM and SBM are not constructed (SB-03, SB-04).
- Considered and not given (26 records) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(25 records)»): SB-03, SB-04 (token-map part), SB-05, SB-06 ((a) fails), SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17 ((a) fails), SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30, SB-44 ((a) fails; (c) fails), SB-45 ((a) holds in part; (c) fails) (added at check: AU3 check C, proposed SB-44 and proposed SB-45; RESOLUTION 4). SB-02 leaves the list: MATCH with a recorded conflict, not applicable (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2). SB-46: not applicable to its MATCH reading; under its alternative ISSUE reading (c) fails and (d) holds (added at check: AU3 check C, proposed SB-46; RESOLUTION 4). (corrected at resolution: AU3 check F.2, 6.2; RESOLUTION 13; recomputed at assembly; draft wording: «SB-02, SB-03, SB-04 (token-map part), SB-05, SB-06 ((a) fails), SB-07, SB-08, SB-09, SB-10, SB-11, SB-12, SB-13, SB-14, SB-15, SB-16, SB-17 ((a) fails), SB-22, SB-23, SB-24, SB-25, SB-26, SB-27, SB-28, SB-29, SB-30.»)
- Of these, condition (d) contested: 5 (SB-05, SB-10, SB-15, SB-24, SB-27); (d) holds but (c) fails: 7 (SB-04 token-map part, SB-07, SB-12, SB-16, SB-22, SB-26, SB-28); (d) fails: 2 (SB-03, SB-25). SB-12's (c) fails for the recovered-row case and is not established for the 0.0 quote (corrected at resolution: AU3 check F.2, 6.2; RESOLUTION 3.5, 13; recomputed at assembly; draft wording: «Of these, condition (d) contested: 7 (SB-02, SB-05, SB-07, SB-10, SB-15, SB-24, SB-27); (d) holds but (c) fails: 5 (SB-12, SB-16, SB-22, SB-26, SB-28); (d) fails: 3 (SB-03, SB-04, SB-25).»)
- Not considered, (a) fails (no mechanism; wording or an unread field): SB-01, SB-04 (docstring part), SB-18, SB-19,
  SB-20, SB-21. Not considered (no established behaviour): SB-31, SB-32, SB-33. MATCH rows: not applicable.
- Severity words used, each with its basis in the record: "Latent" (29 records: SB-01, SB-03 to SB-19, SB-22 to SB-30, SB-44, SB-45 (added at check: AU3 check C, proposed SB-44 and proposed SB-45; RESOLUTION 4: the case needs a registered trade with subscribed candles and a non-finite price, or a constructed and wired SBM); (corrected at resolution: AU3 check F.2, 6.2; RESOLUTION 4, 13; recomputed at assembly) Draft wording: «"Latent" (27 records: SB-01, SB-03 to SB-19, SB-22 to SB-30;»
  the case needs a registrable CO trade,
  recovered rows, or a constructed BEM or SBM); "not minor" (for operator alerts and awareness, recovery and restart,
  the trail's or the emergency exit's record, and capital protection: SB-01, SB-08, SB-09, SB-12 to SB-16, SB-25,
  SB-27 to SB-30); "none at the committed wiring" or "at the committed values" (SB-03, SB-04, SB-18, SB-19, SB-20, SB-46 (under either reading; added at check: AU3 check C, proposed SB-46; RESOLUTION 4, 13; recomputed at assembly));
  "none (no behaviour)" (SB-21); "not assessed (unknown)" (SB-31 to SB-33). "minor" is not used as a severity.

#### 7.6.3 Slice lines dispositioned, against the slice counts (AU3_ALLOCATION.txt, 122 allocation lines)

| Kind (slice section) | Slice count | Dispositioned | Where |
|---|---|---|---|
| A points for the AUDIT (P3-AP01 to P3-AP29) | 29 | 29 (CONFIRMED, CONFIRMED and EXTENDED, or NARROWED; none CORRECTED) | 2.1 |
| B inherited items and records: L1 primary | 21 | 21 | 2.3 |
| B M1 records | 11 | 11 (R-07 kept UNKNOWN / NOT ESTABLISHED; R-13 and R-15 answered at A11's side by ISSUE records; the eight MATCH-table records R-24, R-30, R-40, R-42, R-43, R-44, R-52, R-53 found consistent at A11's side) | 2.3 |
| B M2 pointer (A05 HA-03) | 1 | 1 (pointer only) | 2.3 |
| C | 0 | none | 2 |
| D UNKNOWN items (A11-U-12, A11-U-13) | 2 | 2 (both kept UNKNOWN / NOT ESTABLISHED: SB-31, SB-32) | 2.2 |
| E function coverage (E-001 to E-043) | 43 | 43, each with record IDs | 2.4 |
| F FH rows | 2 | 2: FH-05 branch 1 (SB-03, SB-24) and branch 2 (SB-02, SB-17, SB-14, SB-40); FH-38 cited only (D-49, D-52 D1), citing record SB-11 | 2.5 |
| G STUDY coverage (5.1 to 5.12 and the statement range) | 13 | 13; 123 statements read (P3-S001 to P3-S118, P3-M01 to P3-M05) | 2.6 |
| H | 0 | none | 2 |
| Total | 122 | 122 | |

Not slice lines, also dispositioned: the part-level H34 list of 5 (P3-S112, P3-S115, P3-S116, P3-S117, P3-S118; 2.2;
SB-31, SB-32, SB-33); three added sides (L1-025 disposition in AU5; L1-091 disposition in AU1; R-09 disposition in
AU2; 2.3).

### 7.7 Could not establish
STATUS: DONE (14-Dec-2026 13:34 IST)

What static evidence at 970aabf cannot decide, and why. None of these is answered by assumption in the records.

1. The broker's treatment of the smart-target trail: whether a "regular" trigger change to the cover order's entry
   id moves the cover order's stop, whether that stop has its own id, the refusal texts, a trigger beyond the last
   price, and the order of two close modifies (SB-31; A11-U-12; P3-S112, P3-S116). Why: the code shows only the
   request (ZA L1131-L1137); the answer is the broker's, and no broker evidence is among the inputs (A04's side).
2. The run-time behaviour of BEM and SBM, including the broker's answers to BEM's non-positive limit and SBM's
   marketable LIMIT (SB-32; A11-U-13; P3-S117). Why: neither class is constructed on the committed wiring, so nothing
   ran that could be observed; the records state what the code would do.
3. Production state: whether `smart_tgt_state` rows exist in production for `start()` to recover, and every
   production configuration value (SB-33; P3-S115). Why: no production database or configuration is an input, and
   D-07 forbids opening local configuration files; the committed values are FACT about the files only. Added at check: whether any open position's token is subscribed in production (the candle-driven paths need it; SB-33 as narrowed, SB-46) (added at check: AU3 check F.3, item 3; RESOLUTION 6 (AU3)).
4. Data shapes: NaN or infinite ticks in the instrument cache, a 0.0 quote for a held symbol, and more than one CO
   ENTRY row or accepted SL row for a trade (SB-33; P3-S118; R-07 kept UNKNOWN / NOT ESTABLISHED). Why: these depend
   on feed data, broker responses and the entry side's row creation (A05, A04, A10), not on the A11 code. Added at check: NaN or infinite prices in ticks or fill prices (not only tick sizes in the instrument cache), which STM's trail does not guard (SB-33 as corrected; SB-44) (added at check: AU3 check F.3, item 4; RESOLUTION 6 (AU3)).
5. The interleavings of SB-08 (two modifies of one trade) and the windows of SB-13 (an exit fill during shutdown or
   start-up): the code allows them; how often, or whether, they occur is not decidable statically. SBM's pass durations (SB-45) join this item (added at check: AU3 check F.3, item 5 (if accepted); RESOLUTION 4).
6. Whether any path of the three classes ran in production at any time: not stated anywhere in this draft, in either
   direction (the legacy documents' runtime remarks are HISTORICAL accounts only).

### 7.8 Draft questions about intent for Rama (NOT asked)
STATUS: DONE (14-Dec-2026 13:35 IST)

Drafts only, for Claude to use or drop. Nothing has been raised with Rama; no record depends on an answer to reach
its present result.

- Q1 (SB-01): The settings file says that turning `smart_tgt.enabled` off makes the system skip the smart-target
  trail, but the code ignores that setting and the order message still says "Smart TGT monitoring: ACTIVE". Was this
  switch meant to turn the trail (and that message) off?
- Q2 (SB-02): (a confirmation question only, now that SB-02 is MATCH with a recorded conflict) A record of 24 July 2026 says the exits work, including the trailing stop and the breakeven manager, was closed and agreed by Rama, and a record of 25 July says the live price feed was left off on purpose. Is that still the intended state at this baseline? (corrected at check: AU3 check F.4, Q2; RESOLUTION 2.2, 9.2) Draft wording: «On the committed set-up no trade ever reaches the smart-target trail, because every entry is placed as a LIMIT_TRIPLE order and only cover-order trades are trailed. Was stop trailing meant to be working on the live system at this baseline, or was it meant to stay unused for now?»
- Q3 (SB-03, SB-04, SB-32): (split at check) Q3a (SB-03, the breakeven manager): the same confirmation as Q2: the breakeven manager is named in the 24 July 2026 closure of the exits work, and its entry in the expected-managers list gives the reason "exits thread CLOSED". Is that still the intended state at this baseline? Q3b (SB-04, SB-32, the backup stop-loss breach monitor): the question stays open: the monitor is in the code but nothing starts it; its only record is a finding (IA-P4-01b), and its wire-or-delete question (OQ-P4-2) was recorded on 1 August 2026 as open and Rama's. Was it meant to run, now or later? (corrected at check: AU3 check F.4, Q3; AU3 check H.4-3; RESOLUTION 6 (AU3), 9.2) Draft wording: «The breakeven manager and the backup stop-loss breach monitor are in the code but nothing starts them, and a later internal list marks both as expected to be absent. Were either of them meant to run, now or later?»
- Q4 (SB-06, with SB-05): The trail can move a stop to a price the market has already passed (beyond the last
  candle's close), which would close the position at once, and a move against the trade can also advance the stop.
  Should a trailed stop ever be placed beyond the current price, or only on the protective side of it?
- Q5 (SB-19): Each strategy file sets its own smart-target on or off switch (`smart_tgt_enabled`), but the system uses one system-wide setting for all strategies. Was the per-strategy switch meant to apply? (The per-strategy values are named and set aside by core/config_loader.py L1675-L1679: SB-19's MATCH part.) (corrected at check: AU3 check F.4, Q5; RESOLUTION 6 (AU3)) Draft wording: «Each strategy file sets its own smart-target values and on or off switch, but the system uses one system-wide setting for all strategies. Were the per-strategy values meant to apply?»
- Q6 (SB-46): A record of 25 July 2026 (docs/SYSTEM_MAP.md L82) says that the live tick-to-candle feed was left dormant on purpose ("THIS IS A DECISION"), but the lines read do not say who made that decision. Was that decision Rama's, and is it still the intended state at this baseline? (a confirmation question only; corrected at resolution: RESOLUTION 9.2, question added)

### 7.9 Intent sources cited
STATUS: DONE (14-Dec-2026 13:37 IST); IS-137 to IS-184

All sources are at 970aabf unless another file is named; all are HISTORICAL (legacy statements of intent or design),
except committed key values, which are FACT about the file. No recorded Rama intent bears on the three classes (1.3). (Added at check: this holds for the project registers only; legacy documents record dated Rama decisions and open Rama questions, HISTORICAL accounts: IS-446, IS-448, IS-450, IS-452; see 1.3.) (added at check: AU3 check D.1, D.3; RESOLUTION 6 (AU3))
Quoted words are copied from the lines given; "..." marks an omission.

| ID | Source (file:lines) | Quoted words | Cited by |
|---|---|---|---|
| IS-137 | config/system_config.yaml L641-L642 | "smart_tgt: # BL-7b: SmartTgtManager deployment-wide defaults"; "enabled: true # master switch; if false, OrderPlacer skips SmartTgt wiring" | SB-01, SB-02, SB-33, SB-36, SB-40 |
| IS-138 | core/config_loader.py L1687 | "enabled: bool # master switch; if False, OrderPlacer skips register_trade" | SB-01 |
| IS-139 | config/system_config.yaml L643-L644; core/config_loader.py L1688-L1689, L1696-L1699 | "trigger_pct: 0.005 # arm trailing once price moves this fraction toward target (0.5%)"; "step_pct: 0.003 # trail step size once armed (0.3%)"; "fraction of entry price before first SL trail fires"; "fraction of entry price per subsequent trail step"; "must be a positive fraction < 1" | SB-05, SB-33, SB-36, SB-40 |
| IS-140 | orders/smart_tgt_manager.py L17-L20 (ST4), L23-L24 (ST6) | "Fixed-step trail algorithm: best_price tracked per trade (max for LONG, min for SHORT). steps_count = int((dist - trigger) / step). new_sl = entry * (1 + trigger + steps * step) for LONG. Only advance SL (never lower LONG SL; never raise SHORT SL)."; "candle_store fires fn(CandleData) for all symbols. Filter by instrument_token. Fast path: dict lookup." | SB-05, SB-06, SB-07, SB-08, SB-17, SB-22, SB-36, SB-38 |
| IS-141 | orders/smart_tgt_manager.py L5-L7, L11 (ST1), L45; orders/order_protocol_co.py L42 | "Modifies CO trigger_price in place via adapter.modify_order (P8_P13 -- NOT cancel-replace)."; "Trail via CO trigger_price modification, not cancel-replace (P8_P13)."; "Does not modify LIMIT_TRIPLE trades (CO only per P8_P13)"; "Does not modify the CO SL after placement (smart_tgt_manager's job)" | SB-02, SB-11, SB-31 |
| IS-142 | orders/smart_tgt_manager.py L542-L545 | "Directional round (ceil for LONG, floor for SHORT) so tick-snap always tightens SL -- never retreats below current_sl." | SB-18 |
| IS-143 | orders/smart_tgt_manager.py L731-L734; tests/unit/test_smart_tgt_manager.py L1584-L1585 | "LONG: round DOWN (conservative - less likely to trigger prematurely)"; "SHORT: round UP (conservative - less likely to trigger prematurely)"; "Fallback to tick=0.05 with WARNING if instrument_cache unavailable."; `test_fix044_long_rounds_down_to_tick`, "FIX-044: LONG SL rounds DOWN to tick (conservative rounding)." | SB-18 |
| IS-144 | orders/smart_tgt_manager.py L29 (ST9) | "Thread safety: threading.RLock guards _tracked and _enabled." | SB-08 |
| IS-145 | orders/smart_tgt_manager.py L30-L31 (ST10), L540; config/system_config.yaml L646 | "3 consecutive modify failures -> CRITICAL log + on_critical_failure. Successful modify resets counter."; "Failure tracked per-trade; 3 consecutive -> CRITICAL + callback."; "max_modify_failures: 3 # FIX-142: CRITICAL alert after this many consecutive modify failures" | SB-16, SB-40 |
| IS-146 | orders/smart_tgt_manager.py L27-L28 (ST8), L836-L837, L869 | "start(): reads smart_tgt_state table, repopulates _tracked, runs optional startup LTP check per recovered trade."; "ST8: On restart, verify LTP is not past the stored SL on the wrong side."; "G5b-style check: has price already crossed SL on the wrong side?" | SB-06, SB-12, SB-13, SB-33 |
| IS-147 | orders/smart_tgt_manager.py L25-L26 (ST7), L35-L37 (ST13) | "on_reconnect(ts): discard best_price, recompute from candle history ONCE per trade. Do NOT re-fire per-bar callbacks (G6/LF7)."; "Reconnect chaining owned by main.py. on_reconnect() must be called AFTER candle_store.mark_reconnect() (so partials are discarded before we recompute best_price from closed history)." | SB-07, SB-42 |
| IS-148 | orders/smart_tgt_manager.py L12-L14 (ST2), L15-L16 (ST3), L32-L33 (ST11), L34 (ST12), L154, L229, L321, L326 | "Register self._on_candle_close with candle_store at construction."; "register_trade() / unregister_trade(): add/remove from _tracked dict and smart_tgt_state table. ValueError on dup register."; "Lifecycle: start() for DB recovery + re-register callback. stop() unregisters callback, clears _tracked (preserves DB)."; "enabled=False or disable(): register/candle/reconnect all no-op."; "wire InstrumentCache for tick_size lookup"; "Runtime disable. All subsequent operations become no-ops."; "Return snapshot list of currently tracked trade_ids."; "Return number of currently tracked trades." | SB-01, SB-13, SB-14, SB-38, SB-39 |
| IS-149 | orders/smart_tgt_manager.py L21-L22 (ST5), L636-L644 (H-6) | "Ghost SL fix: modify broker first; update _tracked + DB only on confirm. Failure -> ERROR log + consecutive_failures counter."; "H-6: DB persist runs AFTER broker modify_order succeeded AND after memory mutation. On DB failure we do NOT roll memory back ... The trail is a ratcheting operation (LONG SL only moves up, SHORT only down)" | SB-08, SB-14, SB-15, SB-37 |
| IS-150 | orders/smart_tgt_manager.py L701-L706; tests/unit/test_smart_tgt_manager.py L1733-L1734 | "FIX-045: Detect if error indicates order is in terminal state. Terminal errors mean the order is already complete/cancelled and cannot be modified. These should trigger unregister, not retry. Transient errors (500, timeout, rate limit) should still retry."; "FIX-045: Terminal error (order already complete) → trade unregistered, no retry." | SB-09, SB-31 |
| IS-151 | orders/smart_tgt_manager.py L111-L115 | "Acquire from the "order" bucket before every modify_order call so the trail paces itself alongside fresh placements/cancels owned by OrderPlacer." | SB-10 |
| IS-152 | orders/smart_tgt_manager.py L426-L443 | "newest-wins coalesce of modify_order requests"; "Net result: O(N) workers spawned, but at most one broker call per trade per drain cycle, always for the most recent target." | SB-08 |
| IS-153 | orders/smart_tgt_manager.py L125-L128 | "Used to snap the trailed SL to a valid tick before modify_order so the broker does not reject every update with "invalid trigger_price"." | SB-18 |
| IS-154 | orders/order_placer.py L2221 | "token = 0 # cache miss; smart_tgt tolerates 0 (LTP lookup fallback)" | SB-17 |
| IS-155 | core/schema.sql L722-L723; core/config_loader.py L1675-L1679 | "-- from strategy.smart_tgt_trail_trigger_pct"; "-- from strategy.smart_tgt_trail_step_pct"; "Per-strategy overrides are intentionally NOT supported here — today all intraday strategy YAMLs use identical values (trigger_pct=0.005, step_pct=0.003)." | SB-19 |
| IS-156 | core/schema.sql L707-L709 | "Per-trade trailing SL state for SmartTgtManager crash recovery (ST15). One row per active tracked trade. Deleted when trade is unregistered. Repopulated on restart to resume trailing from last known SL level." | SB-13, SB-14, SB-15, SB-33 |
| IS-157 | scripts/eod_cleanup.py L8 | "3. Delete orphaned smart_tgt_state rows" | SB-15 |
| IS-158 | orders/breakeven_manager.py L4-L9, L11-L22 (BM1 to BM10), L24-L28, L46-L58, L67-L68, L101, L105, L247 | "Milestone-based SL advancement for LIMIT_TRIPLE trades."; "At 60% of target distance from entry → advance SL to breakeven (entry price)"; "At 80% of target distance from entry → advance SL to 40% of target distance"; "LIMIT_TRIPLE protocol only"; "Two milestones per trade: breakeven (60%) and partial_lock (80%)."; "Each milestone fires ONCE per trade"; "Driven by candle close (high/low) to detect intrabar extremes."; "register_trade / unregister_trade; in-memory state only (no new DB table)."; "Thresholds configurable per strategy"; "Thread-safe: threading.RLock guards _tracked dict."; "Does not persist state to DB (in-memory; reset on restart)"; "candle_store fires: mgr.on_candle_close(candle)"; "falls back to DEFAULT_TICK"; "SL at partial_lock_sl_pct% of target distance from entry." | SB-03, SB-22, SB-24, SB-32, SB-34, SB-43 |
| IS-159 | orders/order_placer.py L2173; strategies/schema.py L103-L108 | "FIX-132 Item 8: register LIMIT_TRIPLE trades with BreakevenManager."; "Trailing SL (FIX-132 Item 8): milestone-based SL advancement --- Applies to LIMIT_TRIPLE protocol; all thresholds in % of target distance."; defaults 60.0 "advance SL to breakeven", 80.0 "advance SL to partial lock", 40.0 "SL moves to this % of target distance" | SB-03, SB-24 |
| IS-160 | orders/breakeven_manager.py L20 (BM8), L89-L90, L277-L278 | "adapter.modify_order(broker_order_id, trigger_price=new_sl) for SL advance."; "snapped to a valid tick (modify_order has no symbol, so the adapter cannot snap it)."; "modify_order carries no symbol, so the adapter cannot snap this leg" | SB-25, SB-41 |
| IS-161 | orders/breakeven_manager.py L388, L394-L403 | "BM9: Look up the active SL order's broker order id from state_store."; "LATENT: main.py never constructs a BreakevenManager, so order_placer's reference is always None and register_trade() is never called"; "The status set is left EXACTLY as it was." | SB-03, SB-23 |
| IS-162 | orders/breakeven_manager.py L257-L261, L375 | "BM4: Modify broker SL order; mark milestone only on broker confirmation. FIX-148 (GAP 2): Retries up to modify_max_retries with backoff. Sends WARNING Telegram alert after all retries exhausted."; "Original SL still active at broker" | SB-25 |
| IS-163 | orders/sl_breach_monitor.py L4-L20, L73, L173-L175 | "if the broker SL order is missing/unconfirmed AND current LTP has breached the initial SL price, fire an emergency market exit."; "This is a BACKUP -- does NOT fire when the broker SL order is confirmed active (reconciliation_status = 'OK' or SL order in non-terminal status)."; "Wired into the tick dispatcher in main.py alongside candle_store / shadow_tracker."; "Receives tick dict {instrument_token, last_price, ...}."; "Queries DB for open trades with exposed SL on a throttled interval (default 5s)."; "LIVE mode: places emergency MARKET exit via adapter."; "Telegram CRITICAL alert on every emergency exit."; "Stores exit_reason = 'EMERGENCY_SL_TICK' in DB."; "Cooldown per trade_id to prevent duplicate emergency exits."; "falls back to DEFAULT_TICK"; "Bug 7 (FIX-180): derive intent from the position's product so the emergency exit uses the SAME product it was opened with (MIS/CNC)." | SB-04, SB-26 to SB-30, SB-32, SB-35, SB-43 |
| IS-164 | orders/sl_breach_monitor.py L134-L139 | "Find open trades where the SL order is missing or unconfirmed. A trade is 'exposed' if: 1. Trade status is OPEN or PARTIAL with qty_filled > 0 2. No active SL order exists (no non-terminal SL leg, or reconciliation_status = 'SL_MISSING')" | SB-26, SB-30 |
| IS-165 | orders/sl_breach_monitor.py L206-L211; tests/unit/test_fix134_sl_breach.py L178-L198 | "FIX-181: marketable LIMIT (LTP ± buffer) instead of MARKET so the emergency exit fills but caps worst-case slippage. ... Falls back to MARKET only if we somehow have no positive LTP (LIMIT needs a price)."; `test_live_mode_places_marketable_limit_order`, asserting `order_type == "LIMIT"` (L190) | SB-27, SB-28, SB-32 |
| IS-166 | tests/unit/test_fix134_sl_breach.py L211-L220 | `test_telegram_alert_sent`: `assert call_kwargs["severity"] == "ERROR"` | SB-27 |
| IS-167 | orders/sl_breach_monitor.py L197-L200 | "M-X2: the emergency close already fired; a notifier failure must NOT block it, but it must NOT be invisible either" | SB-27 |
| IS-168 | config/expected_managers.yaml L1-L30 (L4 "Frozen 01-Aug-2026", rule 3 L11-L13), L184-L190, L335-L342 | "A dormant entry going acted>0 is a MISMATCH — never edit the state to silence it without the decision that makes the new behaviour intended."; smart_tgt "state: expected-dormant", "starved — protocol never assigned (order_placer.py:949 unconditional default, X6); modify_order 0 ever; exits thread CLOSED"; breakeven_manager "state: expected-absent", "NEVER constructed — 0 refs in main.py (X6); exits thread CLOSED. Census must flag as NEVER-CONSTRUCTED [expected]"; sl_breach_monitor "state: expected-absent", "zero importers repo-wide (IA-P4-01b)" (noted at check: quoted correctly, but the line references inside the quoted reason, "order_placer.py:949", and EM L188 ":588" are stale at 970aabf (OP L961; STM L596), and EM L22-L23 is stale (IS-455); the registry is not "a telemetry expectation" only: the frozen contract (IS-451, L204-L206) shows that its `reason:` encodes either a decision or a registered finding, so the STM and BEM reasons ("exits thread CLOSED") point to the 24-Jul decision (IS-446) and the SBM reason only to a finding) (added at check: AU3 check D.3; RESOLUTION 2.2, 6 (AU3)) | SB-02, SB-03, SB-04, SB-41 |
| IS-169 | PATHS.md L399, L408; core/config_loader.py L1585; orders/structure_exit_manager.py L34-L35; main.py L3806; core/config_auditor.py L215-L218; main.py L3428-L3430; main.py L2991, L3071-L3072 | "S&R V2 Phase B (SNR-V2, 27-Jun) — Structure-Aware Exit, MIS LIMIT_TRIPLE only"; "Single SL owner \| the structure-exit controller is the ONLY SL-leg writer — do NOT co-enable any `strategy.trailing_sl_enabled` (BreakevenManager stays dormant/unwired)"; "Single SL owner: do NOT co-enable any strategy.trailing_sl_enabled."; "SE4 -- Single SL owner: the structure-exit controller is the ONLY writer of the SL leg."; "Single SL owner — do NOT co-enable trailing_sl_enabled."; "a strategy with trailing_sl_enabled=true would ALSO advance that leg for its own trades → two SL owners racing on one order"; "Q4(c) capital-safety construction guard"; "Reconnect chain (ST13, MAIN8 step 11)"; "BL-7b: CO_PLUS_TGT trail wiring"; "BL-7b: trigger_pct/step_pct" | SB-03, SB-24, SB-30, SB-42 |
| IS-170 | docs/audit/audit_05jul2026.md L669, L686, L706 | "No SL trailing of any kind executes live, while config and alerts claim otherwise."; "Two independent, unwired trailing subsystems"; "Decide trailing intent: if wanted, wire BreakevenManager ...; if not, delete it and the SmartTgt wiring — one SL owner" | SB-02 |
| IS-171 | docs/audit/integrity_audit_2026.md L1262-L1270, L2904; docs/SYSTEM_MAP.md L916; docs/architectural_audit_2026-06-01.md L118 | "structurally unreachable under the forced LIMIT_TRIPLE — running-but-starved"; "`sl_breach_monitor` docstring: "wired into the tick dispatcher in main.py" \| Zero importers repo-wide \| KNOWN IA-P4-01b (doc-claim)"; "MAINTAINED-BUT-NEVER-WIRED — `orders/breakeven_manager.py`"; "SmartTgtManager only works for CO_PLUS_TGT protocol trades. LIMIT_TRIPLE trades use BreakevenManager instead (FIX-132 Item 8)." | SB-02, SB-04 |
| IS-172 | algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md L3515, L2028 (5537631) | "`orders` \| 2 \| 714 \| not import-reachable from an entry point"; "Whether SmartTgtManager is constructed at all in production and with which flags" (an existing technical record; cited for the reachability statement only) | SB-41 |
| IS-173 | orders/order_protocol_co.py L12-L13, L27-L28, L111-L112; config/strategies/ (13 of 16 files `order_protocol: "CO_PLUS_TGT"`) | "Per P8/P13: CO is the default protocol for intraday strategies. CO eliminates the entry-to-SL window race condition atomically."; "OPC2 -- CO uses variety="co", order_type="SL", trigger_price=sl_price. Entry side = signal side. SL is embedded in CO (no separate SL order)."; "CO is declared by 12/15 YAMLs and discarded at :949 (X6)." | SB-02, SB-11, SB-26 |
| IS-174 | config/strategies/ (13 files `smart_tgt_enabled: true`, 3 `false`; `smart_tgt_trail_trigger_pct` 0.005 and `smart_tgt_trail_step_pct` 0.003 in all 16); L3 of the three positional files | "S6: DELIVERY intent, LIMIT_TRIPLE protocol, ATR-based SL/TGT, no smart_tgt" | SB-02, SB-19 |
| IS-175 | broker/zerodha_adapter.py L1090, L1092-L1096 | `symbol: Optional[str] = None`; "Modify price/qty of a pending order."; "`symbol` (when given) lets the adapter snap price + trigger_price to the instrument tick BEFORE the paper/live branch" | SB-11, SB-18, SB-25, SB-31 |
| IS-176 | orders/smart_tgt_manager.py L108-L109; core/config_loader.py L1681-L1684; config/system_config.yaml L645 | "FIX-026: master kill-switch for volume/VWAP-based trail logic. Currently CandleData.volume is always 0 (LF11), so this is preventive."; "volume_dependent_trails: false # FIX-026: master kill-switch for volume/VWAP-based trail logic" | SB-20, SB-40 |
| IS-177 | orders/smart_tgt_manager.py L98 | "max_modify_failures: int = 3, # FIX-142: configurable (was hardcoded _MAX_CONSECUTIVE_FAILURES)" | SB-21 |
| IS-178 | tests/unit/test_fix134_sl_breach.py L157-L163, L251-L258 | `test_no_duplicate_fire` (`assert mon.fired_count == 1` after two breaching ticks); `test_reset_fired_allows_refire` | SB-29 |
| IS-179 | tests/unit/test_smart_tgt_manager.py L1102-L1103 | "FIX-020: SmartTgtManager processes synthetic flat candles for SL trailing." | SB-07 |
| IS-180 | orders/order_reconciler.py L1032-L1035 | "CHECK 8: CO_SL_DRIFT (M-2) -- alert-only; compares broker CO trigger_price against SmartTgtManager-tracked current_sl. MUST NOT call adapter.modify_order in this check" (A12's; cited in 1.3 and by SB-08 as a pointer) | 1.3; SB-08 (pointer) |
| IS-181 | core/schema.sql L144-L146, L320-L322, L325-L331, L336-L338, L343-L346, L358-L361 | "exit_reason TEXT, -- SL_HIT/TGT_HIT/EOD/MANUAL/TIMEOUT/CIRCUIT_BREAKER"; "CHECK (leg IN ('ENTRY','SL','TGT','EOD','CO','CANCEL'))"; "Order parameters as sent to broker"; "-- LIMIT/MARKET/SL-M/SL"; "-- MIS/CNC/CO"; "price REAL, -- LIMIT price; null for MARKET"; "Kite "REJECTED" maps to FAILED in order_monitor and no raw broker strings reach this column"; the status CHECK; "NULL=not yet checked; OK=verified at broker; MISMATCH=local≠broker; SL_MISSING=SL order not found at broker (naked position detected)." | SB-23, SB-26, SB-28, SB-33 |
| IS-182 | orders/order_placer.py L2201-L2203 | "BL-7d: register CO_PLUS_TGT trades with SmartTgtManager for SL trailing. LIMIT_TRIPLE legs have static SL orders already at the broker; CO legs have a CO_TRIGGER that needs server-side trail updates." | SB-02 |
| IS-183 | orders/order_placer.py L861-L862; core/logger.py L33 | "Smart TGT monitoring: ACTIVE (FIXED mode)" if `smart_on` else "Smart TGT monitoring: disabled"; "Does not send alerts (handled by alerts/telegram_notifier.py)" | SB-01, SB-16 |
| IS-184 | orders/structure_exit_manager.py L545-L547 | "WRONG-SIDE pre-check (root-cause; mirror smart_tgt_manager.py:861-878). A LONG SL must sit below LTP, a SHORT SL above it — else the move would be an instant stop-out. Pre-check; do NOT send-and-let-broker-reject." | SB-05, SB-06 |

Sources added at the check (AU3 check, sections D.2 and D.4; HISTORICAL legacy texts; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): IS-442 (SB-02, SB-11, SB-31), IS-443 (SB-07, SB-38), IS-444 (SB-12), IS-445 (SB-05, SB-07, SB-08, SB-12, SB-16, SB-38), IS-446 (SB-02, SB-03, SB-04), IS-447 (SB-02, SB-03), IS-448 (SB-02, SB-03), IS-449 (SB-03), IS-450 (SB-02, SB-03, SB-04, SB-46), IS-451 (SB-02, SB-03, SB-04), IS-452 (SB-04), IS-453 (SB-02, SB-11), IS-454 (SB-11, SB-37), IS-455 (SB-04), IS-456 (SB-08), IS-457 (SB-27), IS-458 (SB-02, SB-13, SB-46), IS-459 (SB-27, SB-40), IS-460 (SB-44, SB-45, SB-46). Notes on cited sources (AU3 check D.3; no misquote found): IS-141 and IS-173 cite the locked decision P8_P13 by name only (the decision itself is IS-442); IS-147 and IS-179 do not cite the governing decision G6 (IS-443), which A05 CA-11 cites; IS-146's "G5b-style check" borrows the reconciler's decision G5b (IS-444), not mischaracterised. (added at check: AU3 check D.2, D.3, D.4, F.5; RESOLUTION 6 (AU3))
