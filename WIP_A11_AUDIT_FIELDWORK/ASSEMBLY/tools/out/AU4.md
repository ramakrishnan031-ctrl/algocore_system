## 8. Part AU4 — Structure exits, exit fills and position close

Made by script from the AU4 writer's draft (SHA-256 3997fead5afecfbedf4a317480a99d8fa23a0b8b9ceacc16aed4c7218d783ea4) and its check (SHA-256 f7d80f90ec263da4e170a5b3e97951b700b10ea4e98a3629269f23c488bd7617), with the consolidated resolution applied: 56 operations (AU4-OP-001 onward, ASSEMBLY_OPERATIONS.jsonl), the local intent-source IDs mapped to IS numbers (intent-sources file, section 6), the draft's sections 1 to 9 kept and their headings renumbered (draft section k is section 8.k). The draft's sections 10 to 12 feed sections 12, 13.2 and 15.1.

### 8.1 Scope, method and intent-source search record
STATUS: DONE (1.1 to 1.4; clone checks at start and end MATCH)

#### 8.1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (14-Dec-2026 12:47 IST; full lines in the part's start log):
- (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH.
- (ii) algocore_system `git --no-optional-locks status --short`: empty: MATCH.
- (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH.
- (iv) legacy clone `git --no-optional-locks status --short`: empty: MATCH.
- (v) legacy clone `find ... ! -type l -perm /222 -print -quit`: no output (no write bit): MATCH.
- The 19 pinned files (two briefs, three inputs, the AU4 slice, the two tools, the STUDY, its nine evidence files and
  the Decision Register): SHA-256 MATCH for each. Tool pins re-checked on each resume (14-Dec-2026 12:52, 13:19 and 13:42 IST) and before
  each backup from 13:44 IST: MATCH.

Clone checks at end: MATCH, 14-Dec-2026 13:53 IST (the 1.1 end block, below).

Inputs and records read (in this order):
- the common brief and the writer's brief, in full.
- inputs/A11_AUDIT_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-13.txt, A11_AUDIT_PLAN_CHECKPOINT_REV1_FOR_CHATGPT_2026-12-13.txt,
  A11_AUDIT_ALLOCATION_MANIFEST_REV2_2026-12-13.txt, in full; inputs/allocation/AU4_ALLOCATION.txt, in full (142 lines:
  A 44, B 36, C 0, D 1, E 19, F 8, G 15, H 2).
- STUDY A11_STUDY_2026-12-12.md: sections 1 and 2, section 6 (6.1 to 6.14) in full, sections 10 to 17 where they name
  P4, section 18.5 (P4 AP-01 to AP-44) in full, section 19 and the evidence index.
- Evidence file evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md in full: P4-S001 to P4-S193 and
  P4-M01 to P4-M03 (196 statements).
- Evidence file A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md (EV-HO): the entries of the 36 primary inherited items and the
  11 added-side items of the AU4 slice (owner, classification, status, treatment, A11 receiving-side question).
- Evidence file A11_SOURCE_FILE_INVENTORY_2026-12-12.md (EV-INV): rows FH-02 to FH-04 and FH-30 to FH-37.
- Decision Register: D-54, D-53, D-52, D-50, D-49, D-48 in full; D-44, D-42, D-07 (decision text).
- The approved A10 AUDIT: sections 1.6 and 1.7 and one part's 5.1 to 5.3 (record form precedent only).

Code read at 970aabf (legacy clone, static only; abbreviations: SEM orders/structure_exit_manager.py, OP
orders/order_placer.py, OM orders/order_manager.py, MON broker/order_monitor.py, ZA broker/zerodha_adapter.py, EV
core/events.py, SS core/state_store.py, PM orders/price_math.py, CL core/config_loader.py, SYS config/system_config.yaml,
ORC orders/order_reconciler.py, KS capital/kill_switch.py, CS data/candle_store.py, FEE orders/full_entry_engine.py):
- SEM L1-672 in full (all 19 functions, module docstring SE1 to SE9, constants L59-79).
- main.py L820-843 (orphan callback), L1617, L1735-1742 (shutdown), L3418-3443 (switches and boot guard), L3545-3572
  (zone infrastructure), L3804-3837 (SEM block), L3950-3960 (rehydration and monitor start).
- OP L393-437 (leg taxonomy and maps), L484-526 (_FillEntry), L662, L688-700 (subscriptions), L773-839
  (rehydrate_fill_map, FH-37, cited only), L1765-1835 (dispatcher and partial-terminated handler), L1914-1960 (status
  handler), L2242-2528 (_format_exit_alert, _handle_exit_fill), L4468-4575 (_cancel_oco_siblings, _resolve_adapter).
- OM L88-110 (exit reasons and closure sources), L140-172 (status handler), L508-769 (close_trade, update_trade_status,
  update_order_status, get_trade, get_orders_for_trade).
- MON L60-90, L610-635, L700-800, L820-835, L860-1095, L1140-1155, L1215-1330 (status mapping, poll loop, orphan,
  partial, complete, terminal, fill timeout, _safe_transition).
- EV L82-108 (OrderFilled), L300-345 (publish, EventDispatchError). ZA L228-262, L494-560, L1021-1155, L1221-1295.
- PM L27-58, L118-218. CL L346-379, L1577-1608. SYS L198-210, L470-476, L505-545, L628-642.
- SS L1050-1078, L1207-1250. ORC L1496-1555. KS L950-1020, L1521, L1590-1665. CS L325-350.
  sr_detector/retest_confirm.py L130-137. core/effect_telemetry.py L244-258. config/expected_managers.yaml L1-40,
  L336-348. core/schema.sql L150-160, L286-301, L338-367. broker/cost_calculator.py L268-346. core/logger.py L33,
  L266-275. FEE L64-65; orders/order_protocol_co.py L83; orders/order_protocol_limit.py L159. orders/eod_squareoff.py
  L1220, L1314, L1336, L1562, L1673, L1686 (order of track and INSERT, by search).

Searches run (every `git grep` in the legacy clone with ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*'
':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'):
- `structure_exit`, `StructureExit`, `_struct_exit_on` over the whole tree (code, config, docs, tests).
- `subscribe(OrderFilled`, `subscribe(OrderPartiallyTerminated`, `subscribe(OrderStatusChanged`, `subscribe(PositionClosed`,
  `OrderFilled(` over non-test *.py.
- `SET.*trigger_price`, `trigger_price *= *?`, `superseded_by *=` over non-test *.py (no writer of an orders row's
  trigger_price and no writer of superseded_by found); `superseded_by` over the whole tree.
- `market_protection=` over non-test *.py; `track(` and `INSERT OR IGNORE INTO orders` in orders/eod_squareoff.py.
- `class .*Handler`, `addHandler`, telegram/CRITICAL bridges in core/ and alerts/; `def get_logger`.
- `EXITING`, `_cancel_trade_resting_exits`, `M-C8`, `_mark` in capital/kill_switch.py; `self._adapter` in OP;
  `self._co =`, `self._limit =` in FEE; `self._adapter =` in the two protocol files.
- `EMERGENCY_EXIT_BUFFER_PCT`, `DEFAULT_SL_LIMIT_OFFSET_PCT`, `sl_limit_offset_pct`, `emergency_exit_buffer_pct` in PM and CL.
- `environ`, `getenv` in SEM, OP and OM (no hit: no environment variable is read by this code).
- `structure_exit`, `StructureExit`, `structure-exit` over *.md (37 files; the hits read; those stating intent are in 1.3).
- `trailing_sl_enabled`, `order_protocol` over the YAML files (strategy files; strategies/schema.py L105 for the default).
- `OWN_KILL` over non-test *.py (core/closure_source.py L46, L50, L55 and a comment at OM L624 only: no caller passes it).
- `_handle_exit_fill`, `close_trade(`, `_cancel_oco_siblings`, `StructureExitManager` over tests/ (ten files; stated
  expectations only, nothing run).
- Code added on the second reading: OM L95-110, L508-543 (signature, docstring); SS L1207-1250; ZA L494-540, L640-660;
  OP L2242-2273, L4468-4575 again; orders/eod_squareoff.py L8-14, L35-38; core/constants.py L1-12; ORC L100-105;
  config/strategies/positional_*.yaml (three files) L1-12.
- Read and searched while writing sections 7 to 12, all static, with the D-07 exclusions on every git grep:
  - re-reads for the section 9 quotes: SEM L5-46, L386-418, L460-461, L647-656; CL L1578-1589; SYS L206, L634-639;
    PM L119-123, L186-191; OP L396-404, L432-437, L484-492, L1937-1940, L2310-2322; OM L553-570, L618-627; MON
    L889-892, L1047-1050, L1079-1081; ORC L1502-1516; CS L331, L345; KS L1526-1530, L1600-1603, L1642-1648; ZA
    L1395-1406; main.py L3424-3435, L3804-3806; config/expected_managers.yaml L8-19, L343-346; core/config_auditor.py
    L215-221; PATHS.md L402-410; docs/audit/audit_05jul2026.md L193, L223; docs/audit/tick_candle_dormancy_25jul2026.md
    L46, L72-73, L109; docs/SYSTEM_MAP.md L80-83; docs/incident/2026-09-03_naked_position_ANANTRAJ.md L394-412;
    core/closure_source.py L40-50;
  - `OWN_KILL` over *.py, tests included, and `closure_source=` over non-test *.py (section 12, point 1);
  - `order_protocol`, `intent` and `enabled` read from each committed config/strategies/*.yaml (*.local.yaml skipped;
    section 12, point 4);
  - the P4 evidence file, P4-S069, P4-S145 and P4-S189 to P4-S193; the plan checkpoint REV1, sections 5.2 to 5.4.
  One search here was a deviation (section 1.2).

Clone checks at end (1.1 end block; 14-Dec-2026 13:53 IST):
- (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH.
- (ii) algocore_system `git --no-optional-locks status --short`: empty: MATCH.
- (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH.
- (iv) legacy clone `git --no-optional-locks status --short`: empty: MATCH.
- (v) legacy clone `find ... ! -type l -perm /222 -print -quit`: no output (no write bit): MATCH.
- Tool pins (tools/backup_wip_audit.sh, tools/scan_identifiers.py): SHA-256 MATCH at 13:53 IST.

#### 8.1.2 Method as applied
- Step 1: the 196 statements of the P4 evidence file (P4-S001 to P4-S193, P4-M01 to P4-M03) and the 44 points P4 AP-01
  to AP-44 were the starting list; every record names its statements as "lead: <ID>".
- Step 2: intent was sought in every section 5.1 family (table 1.3). Each source a record relies on has a local ID in
  section 9 (IS-185 to IS-264). Every legacy intent source is HISTORICAL. Where no source was found, the record
  says so; a lack of intent evidence alone was not made an ISSUE.
- Step 3: every search in the legacy clone was a `git grep` with the four D-07 exclusions (list in 1.1); no recursive
  grep was needed.
- Step 4: the routes traced: CandleStore close → SEM (break, then trail); the monitor's three events → OM and OP
  handlers → `_handle_exit_fill` → close_trade → alert, OCO cancel, release_used, PositionClosed, unregistration; the
  orphan route (MON → main.py callback); restart (FH-37, cited only); the A12 handoff (stuck-EXITING, EOD square-off:
  pointers only).
- Step 5: defaults, units, signs and ticks were checked for each key read (structure_exit.*,
  capital.sl_limit_offset_pct, capital.emergency_exit_buffer_pct as not read) and for each price built (flatten LIMIT,
  trail trigger and limit, gross P&L): XF-07, XF-13, XF-15, XF-44, XF-45, XF-47, XF-49, XF-59.
- Step 6: each record lists the section 5.3 categories examined (intended against actual; logic and calculation; flow
  and state; failure handling; consistency across components; weakness).
- Step 7: every field of the common brief section 6 is present in each block; MATCH rows carry the short form.
- Step 8: every code fact was re-read at 970aabf; where a STUDY lead was wrong or imprecise at the baseline it is noted
  in section 11 (no STUDY statement changed).
- Live branch: where the adapter branches on paper and live (place_order, modify_order, cancel_order, get_positions,
  get_quote) the Live branch was read. Tests: read for stated expectations only, never run. No python was run on any
  legacy file; no helper script was written (no tools folder of the part was created).
- Results, labels, KNOWN DEFECT (conditions (a) to (d), conjunctive) and the severity words "latent" and "minor" follow
  the common brief section 5. Committed values are FACT about the file; production values are UNKNOWN / NOT
  ESTABLISHED throughout.
- Order of writing (logged): the records (sections 3 and 4) first, then 1.2 to 1.4 and section 2, which cite record IDs.
  Four section 3 blocks were amended after section 4 began (XF-06 and XF-16: P4-S181's abs() and NaN-close clauses;
  XF-22 and XF-37: a HISTORICAL legacy count, IS-263); no ID or result changed.
- Deviation (logged in the part's progress log at the time): one shell command that included a `python3 -c` call was refused by
  the permission system before it ran; no python ran.
- Deviation (logged in the part's progress log at the time, 13:51 IST): to find the P4 evidence file, a recursive grep for
  "P4-S19[123]" over *.md was run from the fieldwork root folder without excluding the other parts' folders. Its
  filter did not match the paths as printed, so the output listed one other part's draft (in AU2/) by file name. No
  line of it was displayed, opened or used, and nothing in this draft depends on it. The evidence file was then read at
  its algocore_system path. No other deviation; no backup interval exceeded three records or 15 minutes.

#### 8.1.3 Intent-source search record (one row per section 5.1 family)

| Family | How searched | What was found (intent-source IDs) |
|---|---|---|
| Configuration | SYS L198-210, L470-476, L505-545, L628-642 read; CL StructureExitConfig L1577-1608 and the capital fields L346-379 read; `structure_exit`, `sl_limit_offset_pct`, `emergency_exit_buffer_pct` searched | The structure_exit block's comments (IS-010, IS-212, IS-213), the loader docstring (IS-214), the emergency-buffer comments (IS-215), the SL-offset comment (SYS L204, XF-47); committed values quoted as FACT about the file in each record |
| Environment variables | `environ`, `getenv` in SEM, OP, OM | None read by this code (no hit); nothing to compare |
| Strategy files | `trailing_sl_enabled`, `order_protocol` over the YAML files; strategies/schema.py L105 | No strategy file sets trailing_sl_enabled (schema default false), so the boot guard (XF-40) passes at committed files; the three committed LIMIT_TRIPLE strategies (config/strategies/positional_momentum_long.yaml, positional_sector_rotation.yaml, positional_swing_long.yaml, L10-12) are enabled with intent "DELIVERY", while SEM takes only trades whose ENTRY product is MIS or CO (XF-42): a reachability note for Claude, section 12 |
| Documentation | `structure_exit` and related names over *.md (37 files), the hits read; docs on the close and the exit fill found through them | PATHS.md L402-410 (IS-258); docs/audit/audit_05jul2026.md L193, L223 (IS-259); docs/design/terminal_state_write_guard_design_07jul2026.md L53-57, L98 (IS-255); docs/audit/tick_candle_dormancy_25jul2026.md L46, L72-73, L109 (IS-256); docs/v3/V3_STEP8_TRADE_MGMT_GAPMAP.md L35, L40 (only-tighten and the EXITING-first exit described as present; read, consistent with IS-186 and IS-191; not cited separately); docs/incident/2026-09-03_naked_position_ANANTRAJ.md L400-412 (IS-263, a HISTORICAL runtime count). The other hits name the structure exit in inventories, plans and audits of other subjects (for example docs/audit/limit_triple_modify_path_2026-07-24.md L67: "deliberate, staged default-off") and state no further intent for this code; added at check: docs/closure_source_contract.md L41-48 (IS-465), named by OM L101 and L627 (added at check: AU4 check D, documentation; RESOLUTION 6 (AU4)) |
| Comments and docstrings | SEM L1-672 in full; OP L393-437, L484-526, L1765-1960, L2242-2528, L4468-4575; OM L88-110, L140-172, L508-707; MON and ZA at the call sites; schema L150-160, L286-310, L338-367 | SE1 to SE9 and the method docstrings (IS-185 to IS-211); OP's leg, map and handler texts (IS-220 to IS-236); OM's texts (IS-237 to IS-241); A04's monitor and adapter texts as consumed (IS-242 to IS-247, IS-250); schema (IS-012, IS-261); A09 and A13 texts (IS-218, IS-219, IS-262); stale or contradictory ones are XF-33 to XF-36, XF-20 and the EOD square-off header (section 12); added at check: core/effect_telemetry.py L14-15 and L24-26 (IS-461, IS-462), orders/eod_squareoff.py L11-13 and L37 (IS-015, quoted in XF-48 and section 12 point 3), ops_dashboard/backend/readers/db_reader.py L2465-2471 (IS-463, a measured HISTORICAL account), alerts/delivery.py L5-6 and L32-38 (IS-464) (added at check: AU4 check D, comments and docstrings; RESOLUTION 6 (AU4)) |
| Names | Function, constant and log names read with the code | Names consistent with behaviour except `_SL_LIVE_EXCLUDE` and `_RESTING_EXIT_EXCLUDE` (defined, never used, XF-33) and "exit_fill_already_closed" (named for one of three causes, XF-26); `_cancel_trade_resting_exits` shares its name with the kill switch's helper but not that helper's terminal guard on the CANCELLED write (XF-04; P4-M02); added at check: the CRITICAL "order_placer.close_trade_failed" is also logged after a committed close whose read-back raised (XF-61), so the name can misdescribe the outcome (added at check: AU4 check D, names; RESOLUTION 4, 6 (AU4)) |
| Log text | Every log call in SEM and on the exit-fill path read | "using first" (IS-209 context, XF-42), "no double-exit" (XF-05), "exit_aborted_no_exiting_mark" (XF-03), "CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" (XF-54), the CRITICAL "exit_fill_trade_missing" and "close_trade_failed" (XF-26, XF-32), core/logger.py L33 for what reaches an alert (IS-009) |
| Tests (stated expectations only, never run) | tests/unit/test_structure_exit_manager.py, test_config_auditor.py L87-132; the ten test files found by name (1.1), the H-2 and W8 tests read at their docstrings | IS-257 (SEM tests: static support, gap backstop, sequences); the A4 guard's expectations (XF-40); tests/unit/test_h2_exiting_close_release.py L1-21 (IS-264: EXITING is meant to be closed by the exit fill, XF-58); tests/unit/test_w8_closure_source_writer.py L112-119 (an explicit OWN_KILL is written when passed; no caller passes it: section 12) |
| Earlier records | EV-HO entries of the 47 inherited and added-side items; STUDY section 6; the A10 AUDIT (form only) | Each inherited item's classification, status and treatment quoted in 2.3; A04 CG-07's fail-open policy (XF-52), A10 AS-09 (XF-54), A08's zone records (XF-43), A02 K-07 and A09 PD-20 (XF-07, XF-47), A01 M-28 and M-31 (XF-53, XF-57), A03 R-02, R-03, R-14 (XF-03, XF-04, XF-12) |
| Rama's intent | The Open Issues Register entries named in EV-HO and the STUDY for these subjects | A03-31, A02-11, A08-23 and A08-31 record Rama's legacy statements as OPEN (IS-014); no dated Rama statement of intent for the structure exit or the exit-fill path was found; questions drafted in section 8, not asked |

#### 8.1.4 Focused questions (direction, FOCUSED AUDIT QUESTIONS) and the records that answer them

| Question | Sub-question | Records |
|---|---|---|
| Q4 | Construction and activation gates consistent with configuration and intended behaviour | XF-39, XF-40, XF-41 (MATCH); XF-01, XF-02 (ISSUE); committed reachability: not built (SYS L634), and no committed MIS LIMIT_TRIPLE strategy (section 12) |
| Q4 | Structure-exit signals, locks, callbacks, order placement, fill processing and close transitions sequenced safely | XF-42 to XF-46, XF-56, XF-58 (MATCH); XF-03, XF-04, XF-05, XF-06, XF-08, XF-09, XF-11, XF-12, XF-14, XF-16, XF-17, XF-29, XF-30, XF-31 (ISSUE) |
| Q4 | Every exit-fill route updates the correct trade and position state exactly once | XF-48, XF-49, XF-50, XF-58 (MATCH: one close and one release per trade on the fill path); XF-09, XF-18, XF-19, XF-21, XF-22, XF-25, XF-26, XF-27, XF-30, XF-31 (ISSUE: routes that close nothing, close too much, or record nothing) |
| Q4 | What happens when a callback, fill handler, database write or downstream close step raises | XF-41, XF-49, XF-52, XF-55 (MATCH); XF-01, XF-10, XF-18, XF-26, XF-28, XF-29, XF-32 (ISSUE); P7-S132 SQ3 dependency marked on XF-18 and XF-32 |
| Q4 | Exit paths classified and closed consistently, without claiming A12-owned behaviour | XF-51, XF-53, XF-57, XF-58 (MATCH: classification by the filled leg); XF-09, XF-27, XF-31 (ISSUE); A12's closes (EOD square-off, CHECK1, stuck-EXITING) are pointers only (XF-09, XF-48, section 5); the OWN_KILL observation is put to Claude (section 12) |
| Q7 (this part's share) | Exit and close states and transitions; sources of truth (fill map, orders rows, trades rows, broker positions); where broker and local state can diverge | States: OPEN/PARTIAL → EXITING (XF-03) → CLOSED (XF-50, XF-58) or A12's CLOSED_MANUAL (XF-09); fill map (XF-48, XF-31), orders rows (XF-04, XF-08, XF-12, XF-22), trades rows (XF-27, XF-50), broker positions (XF-05, XF-06, XF-59); divergence points: XF-04, XF-05, XF-09, XF-11, XF-22, XF-27, XF-30, XF-31; AU7 consolidates |
| Q8 (keys this code reads) | Definition, schema, loader, default, validation, read sites, fallbacks, effectiveness; stale or contradictory sources | structure_exit.* (XF-15, XF-39, XF-43, XF-44, XF-45); capital.sl_limit_offset_pct (XF-47, effective); capital.emergency_exit_buffer_pct (XF-07, not effective here); sr_detector switches and TTL as read on the way (XF-39, XF-17); strategy trailing_sl_enabled (XF-40); stale or contradictory texts XF-20, XF-33 to XF-36 |

### 8.2 Disposition of every allocated item
STATUS: DONE (2.1 to 2.6; slice lines: A 44, B 36, C 0, D 1, E 19, F 8, G 15, H 2 = 125 of 125; added side 11)

#### 8.2.1 Points for the AUDIT (slice part A: 44 lines, A-094 to A-137 = P4 AP-01 to AP-44)

Disposition words: CONFIRMED (the point holds at 970aabf as the STUDY states it), EXTENDED (it holds and the record adds a
related fact), NARROWED, CORRECTED. A point that is a fact may end in a MATCH record where the code does what its intent
source says.

| Item | Subject in brief | Disposition | Record(s) |
|---|---|---|---|
| A-094 P4 AP-01 | Manager and zone infrastructure built only when the switches are on; both false as committed | CONFIRMED (main.py L3426-3427, L3549, L3807; SYS L529, L634); MATCH with the intent texts | XF-39 |
| A-095 P4 AP-02 | A raise after start() leaves the callback registered and the stop skipped; the census line | CONFIRMED, both halves | XF-01, XF-02 |
| A-096 P4 AP-03 | EXITING mark without from-state predicate or re-read; no kill-switch, session or square-off read | CONFIRMED | XF-03 |
| A-097 P4 AP-04 | Resting-exit cancel's result not read; CANCELLED written whatever the broker answered | CONFIRMED (KNOWN DEFECT considered, not given) | XF-04 |
| A-098 P4 AP-05 | None or unexpected positions response read as flat after the mark and cancels | CONFIRMED | XF-05 |
| A-099 P4 AP-06 | Flatten quantity is the symbol's net MIS quantity, preferred to the trade's | EXTENDED: also abs() drops the broker sign while the side comes from the local direction (P4-S181) | XF-06 |
| A-100 P4 AP-07 | Flatten buffer is the literal constant, not capital.emergency_exit_buffer_pct | CONFIRMED (equal values at committed files) | XF-07 |
| A-101 P4 AP-08 | MARKET branch passes no market_protection | CONFIRMED as a fact; MATCH with SEM's text and the adapter's contract; broker answer UNKNOWN | XF-46 |
| A-102 P4 AP-09 | Flatten order tracked before its row is inserted | CONFIRMED | XF-08 |
| A-103 P4 AP-10 | Flatten order not in the fill map: its fill closes no trade; the trade stays EXITING | CONFIRMED (the end of the exit is A12's under the allocation note P4-S191 / P7-S126) (corrected at check: AU4 check B, A-103; RESOLUTION 6 (AU4), 9.1) Draft wording: «CONFIRMED (Depends on P7-S132)» | XF-09 |
| A-104 P4 AP-11 | Break alert sent whatever the flatten's outcome; a failed send leaves no log line | CONFIRMED | XF-10 |
| A-105 P4 AP-12 | Trail compares with the stored stop and writes nothing, so a lower zone can lower the stop | EXTENDED: with a static zone the same modify is re-sent on every candle, against the stated test expectation | XF-11 |
| A-106 P4 AP-13 | Trail reads the oldest qualifying SL row; EXPIRED not excluded; superseded_by not read | CONFIRMED | XF-12 |
| A-107 P4 AP-14 | Trail limit can be 0.0 and is not checked before the modify | CONFIRMED | XF-13 |
| A-108 P4 AP-15 | Debounce map never pruned; candles without ts share the key "" | CONFIRMED | XF-14 |
| A-109 P4 AP-16 | structure_exit.sl_buffer_pct not tied to sr_detector.sl_buffer_pct; the buffers unchecked | CONFIRMED | XF-15 |
| A-110 P4 AP-17 | Synthetic candles not told apart | EXTENDED: no candle value is checked; a NaN close with a failed quote passes the wrong-side guard (P4-S181 as corrected) | XF-16 |
| A-111 P4 AP-18 | Open trade without a zone set passed over without a log line | CONFIRMED | XF-17 |
| A-112 P4 AP-19 | get_trade exception escapes the fill dispatch; no redelivery; no close | CONFIRMED (Depends on P7-S132, SQ3) | XF-18 |
| A-113 P4 AP-20 | Exit-leg branches of the partially-terminated and status handlers remove the entry and log only | CONFIRMED | XF-19 |
| A-114 P4 AP-21 | An exit leg that stays PARTIAL meets no timeout, re-placement or alert | EXTENDED: the monitor's own texts disagree on whether exit legs keep the timeout (A04 MO-16's subject, L1-049, cited; XF-20 MATCH on the A11 side) (corrected at check: AU4 check B, A-114; RESOLUTION 2.3) Draft wording: «(L1-049's A11 side)» | XF-20 |
| A-115 P4 AP-22 | Kite REJECTED reaches OP as FAILED; EXPIRED not at all | EXTENDED: OP's status handler lists EXPIRED, a status it never receives for an exit leg | XF-21 |
| A-116 P4 AP-23 | OM writes exit-leg rows with no status predicate; COMPLETE row with qty_filled 0 and avg NULL | CONFIRMED (KNOWN DEFECT contested; a HISTORICAL legacy count added) | XF-22 |
| A-117 P4 AP-24 | OrderFilled does not mark a substituted quantity or price | CONFIRMED | XF-23 |
| A-118 P4 AP-25 | Costing call carries no direction | CONFIRMED (KNOWN DEFECT considered, not given) | XF-24 |
| A-119 P4 AP-26 | Costing failure stored as charges 0.0 with a log line only | CONFIRMED as a fact; MATCH on the A11 side with the stated fail-open policy (A04 CG-07 holds the weakness) | XF-52 |
| A-120 P4 AP-27 | Entry price NULL or 0 becomes 0.0 and skips the ceiling | CONFIRMED | XF-25 |
| A-121 P4 AP-28 | One WARNING for a lost CAS, a missing trade and the ceiling | CONFIRMED | XF-26 |
| A-122 P4 AP-29 | An exit fill smaller than the trade's quantity closes the whole trade | CONFIRMED | XF-27 |
| A-123 P4 AP-30 | A protocol outside the map is costed and released as MIS/INTRADAY with a WARNING | CONFIRMED as a fact; MATCH with the site's stated posture | XF-53 |
| A-124 P4 AP-31 | Only TGT_HIT and SL_HIT closes send an alert | CONFIRMED as a fact; MATCH with the comment ("EOD exits are intentionally excluded") | XF-51 |
| A-125 P4 AP-32 | Trail-count copy through OM's private `_store`, outside a transaction, DEBUG-only failure | CONFIRMED | XF-28 |
| A-126 P4 AP-33 | `_resolve_adapter` reaches the adapter through private attributes | CONFIRMED as a fact; MATCH at the committed wiring; whether A11's site should carry its own ISSUE is put to Claude (section 12) | XF-54 |
| A-127 P4 AP-34 | OCO terminal set lacks EXPIRED; EOD legs never cancelled; refused or raised cancel WARNING only | CONFIRMED | XF-29 |
| A-128 P4 AP-35 | A fill after the close recorded nowhere; an EOD leg in flight not cancelled | CONFIRMED | XF-30 |
| A-129 P4 AP-36 | Orphaned exit leg: soft kill and CRITICAL alert; map entry and row left | CONFIRMED as a fact; MATCH with the monitor's and callback's stated handling | XF-55 |
| A-130 P4 AP-37 | After a restart a flatten row still OPEN is rehydrated and closes as EOD_SQUAREOFF; a CANCELLED-while-live row is not rehydrated | CONFIRMED (FH-37 cited only) | XF-31 |
| A-131 P4 AP-38 | No route that leaves a trade open after its exit leg filled alerts the operator | CONFIRMED (Depends on P7-S132 for the get_trade route) | XF-32 |
| A-132 P4 AP-39 | OCO cancels and exit-fill writes run on the poll thread inside the dispatch | CONFIRMED as a fact; MATCH with the stated threading | XF-56 |
| A-133 P4 AP-40 | SEM L460-461 says the flatten's fill "flows through to close the trade" | CONFIRMED (the comment is contradicted by the code) | XF-09 |
| A-134 P4 AP-41 | SEM's "mirror" references stale | EXTENDED: the mirrored KS cancel's terminal guard is not copied, and two status-set constants are unused | XF-33 |
| A-135 P4 AP-42 | OM L562 "order_placer.py:2249" stale; the mapping is OP L2379 | CONFIRMED (OP L2249 lies in `_format_exit_alert`'s signature) | XF-34 |
| A-136 P4 AP-43 | Schema comment on EXITING names only the kill switch | CONFIRMED | XF-35 |
| A-137 P4 AP-44 | `_FillEntry` says exit-leg protocol and direction are "not consulted"; the handler reads both | CORRECTED: the docstring's "not consulted" concerns the four LIMIT_TRIPLE entry fields, which the handler indeed does not read; what the code contradicts is "populated for symmetry" (no exit-leg construction populates them) (corrected at check: AU4 check B, A-137; RESOLUTION 6 (AU4)) Draft wording: «CONFIRMED» | XF-36 |

Count: 44 lines, 44 dispositions (CONFIRMED 37, of which 8 end in MATCH records; EXTENDED 6, of which 1 ends in a MATCH record, A-114 / XF-20; NARROWED 0; CORRECTED 1, A-137) (corrected at check: AU4 check B, A-137 and A-114; AU4 check F, kinds table; RESOLUTION 2.3, 6 (AU4)) Draft wording: «(CONFIRMED 38, of which 8 end in MATCH records; EXTENDED 6; NARROWED 0; CORRECTED 0)».

#### 8.2.2 UNKNOWN items allocated to AU4, and the part-level H34 list (STUDY section 17 map)

Slice part D (1 line):

| Item | Static side checked at 970aabf | Result | Separate static record(s) | Record |
|---|---|---|---|---|
| D-U-16 A11-U-16 (exit-leg events and fill reports) | MON L762-765, L770-790, L894-908, L989-990, L1006-1007, L1322-1326; OP L1809-1829, L1938-1959; OM L148-171, L726-752; EV L93-107 | UNKNOWN / NOT ESTABLISHED (no new admissible evidence; a HISTORICAL legacy count noted, IS-263) | XF-19, XF-20, XF-21, XF-22, XF-23 (ISSUE, runtime parts UNKNOWN) | XF-37 |

Part-level H34 list (P4-S135, P4-S185), item by item:

| H34 item | Static side checked | Result | Separate static record(s) | Record |
|---|---|---|---|---|
| P4-S135 (A11-U-16; R-16 A10 AL-10, A11 side) | as D-U-16 above | UNKNOWN / NOT ESTABLISHED | XF-19 to XF-23 | XF-37 |
| P4-S185 (a) production key values; whether the structure exit was built or run | main.py L3427, L3807; SYS L634 (false, FACT about the file) | UNKNOWN / NOT ESTABLISHED | XF-39 (MATCH) | XF-38 |
| P4-S185 (b) get_positions None or unexpected shape; default protection on a MARKET flatten | SEM L620-632; ZA L1277; ZA L505, L531-534, L647-653 | UNKNOWN / NOT ESTABLISHED | XF-05 (ISSUE), XF-46 (MATCH) | XF-38 |
| P4-S185 (c) a status event before the flatten row's INSERT | SEM L462-501 | UNKNOWN / NOT ESTABLISHED | XF-08 (ISSUE) | XF-38 |
| P4-S185 (d) more than one qualifying SL row | SEM L606-611 (R-07 stays UNKNOWN) | UNKNOWN / NOT ESTABLISHED | XF-12 (ISSUE) | XF-38 |
| P4-S185 (e) broker answer to a modify with price 0.0, and to a flatten after square-off time | ZA L1111-1112; SEM L667-672 | UNKNOWN / NOT ESTABLISHED | XF-13, XF-03 (ISSUE) | XF-38 |
| P4-S185 (f) substituted quantity or price in an OrderFilled | MON L989-990, L1006-1007; EV L93-107 | UNKNOWN / NOT ESTABLISHED | XF-23 (ISSUE) | XF-37 |
| P4-S185 (g) an open trade without entry_actual_price | OP L2323 | UNKNOWN / NOT ESTABLISHED | XF-25 (ISSUE) | XF-38 |
| P4-S185 (h) the cost calculator failing on this path | OP L2354-2360; OM L613 | UNKNOWN / NOT ESTABLISHED | XF-52 (MATCH; the weakness is A04 CG-07's) | XF-38 |
| P4-S185 (i) exit-leg rows written COMPLETE with 0 and NULL | OM L148-171, L726-752; MON L1322-1326 | UNKNOWN / NOT ESTABLISHED (HISTORICAL count IS-263 noted) | XF-22 (ISSUE) | XF-37 |
| P4-S185 (j) a fill after the close; an EOD leg in flight; two flattens live | OP L2379-2385, L4510-4528; SEM L192, L317, L420 | UNKNOWN / NOT ESTABLISHED | XF-30, XF-29, XF-03 (ISSUE) | XF-38 |
| P4-S185 (k) how often exit legs were partly filled, cancelled, failed, expired or orphaned | MON L86, L762-765, L785-790, L705-757 | UNKNOWN / NOT ESTABLISHED (R-16 stays UNKNOWN) | XF-19, XF-20, XF-21 (ISSUE), XF-55 (MATCH) | XF-37 |
| P4-S185 (l) after a restart: re-tracking and exit fills during the downtime | OP L773-839 and SS L1057-1077 (FH-37, cited only) | UNKNOWN / NOT ESTABLISHED | XF-31 (ISSUE) | XF-38 |
| P4-S185 (m) how long broker calls and writes held the timer and poll threads | broker/rate_limiter.py L202-246; SS L232-237 (as the STUDY cites them) | UNKNOWN / NOT ESTABLISHED | XF-56 (MATCH) | XF-38 |

Count: part D 1 line, 1 disposition; H34 list 14 items (P4-S135 and P4-S185 (a) to (m)), 14 outcomes; none upgraded.

#### 8.2.3 Inherited items and records allocated to AU4 (slice part B: 36 lines), then the added-side items (11)

Owner, classification, status and treatment are quoted unchanged from EV-HO (A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md),
including its own truncation marks ("…"). Nothing in another topic's record is changed. Where the manifest names
other parts ("also:"), AU4 gives the disposition and the other parts record their own sides.

| Item | Original topic and ID | Owner; classification; status and treatment (quoted unchanged) | A11's side (at 970aabf) | Record(s) |
|---|---|---|---|---|
| B-007 L1-007 | A01 M-28 | "A01 (the constant, which defines no fallback); the sites' owners A09, A10, A11, A12, A13 (pointers: each site's posture is the owner's to examine, section 8)."; "ISSUE; FACT, INTERPRETATION"; "AGREED \| Treatment: Group I (AGREED, 06-Nov-2026, with its exceptions); A01's part only; the site postures are their owners'" | The exit-fill site's posture: a protocol outside the map is costed and released as MIS/INTRADAY with a WARNING (OP L2328-2337), as its comment states; the "INTRADAY" default at L2338 is never needed | XF-53 |
| B-008 L1-008 | A01 M-31 | "A01; A10, A11."; "ISSUE; FACT"; "AGREED \| Treatment: Group I (AGREED, 06-Nov-2026, with its exceptions)" | The lockstep comment (OP L424) names the reconciler's alias of the shared constant, which OP also imports; the lockstep holds for the exit path. No SEM import is unused; the unused import is orders/shadow_tracker.py L56 (AU6's). SEM's other stale texts: XF-33 | XF-57; XF-33 |
| B-011 L1-011 (also AU2) | A02 K-07 | "A02 (the keys); A12 (EOD, reconciler); A11 (structure exit); A19 (t2 script); A13 and A10 (configured consumers)."; "ISSUE; FACT"; "AGREED in part; OPEN QUESTION in part (the SL offset's design details, A02-11; the emergency exit buffer part AGREED, group G2) \| Treatment: Two parts: the SL offset decided with Open Issues Register A02-11 (AGREED in part, 08-Nov-2026: the Phase 2 input as re…" | Structure exit: the flatten's buffer is the constant, the configured key does not reach it (ISSUE, latent); the trail's SL offset is the configured key (MATCH). AU2 records the emergency exit's side | XF-07; XF-47 |
| B-014 L1-014 | A02 K-22 | "A02; A08 (detector, flags, retest); A06 (signal processor); A11 (structure exit)."; "ISSUE; FACT"; "AGREED \| Treatment: Batch T5 group G3 (AGREED, 09-Nov-2026)" | structure_exit.sl_buffer_pct is read (SEM L131) and tied to nothing; "match Phase A" is a comment only | XF-15 |
| B-028 L1-028 (also AU7) | A03 R-02 | "A10, A11, A12 (the writers); A03 (the trigger's storage scope; part H owns its DDL)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED \| Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)" | SEM's EXITING write has no from-state predicate and no re-read (ISSUE); close_trade's CLOSED write carries its predicate in the UPDATE (MATCH). AU7 records the cross-part edges | XF-03; XF-50 |
| B-029 L1-029 | A03 R-03 | "A12 (EOD); A11 (structure exit); A03 (no trigger or guard on `orders.status`)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED \| Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)" | SEM's helper writes CANCELLED with no terminal guard whatever the broker answered; OM's event write has no predicate; the OCO helper writes no status | XF-04; XF-22; XF-29 |
| B-033 L1-033 | A04 OA-12 | "A04."; "ISSUE; FACT; INTERPRETATION"; "AGREED \| Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)" | The trail sends a nearest-rounded trigger and a directional limit on the shared tick; the adapter's re-rounding leaves both as sent (INTERPRETATION); the 0.0 limit is a separate A11 point | XF-45; XF-13 |
| B-043 L1-043 | A04 CS-01 | "A13 (the kill switch's helper) and A11 (the structure exit manager's helper); boundary issue; A04 for the result contract (OA-20, OA-21)."; "ISSUE; FACT; INTERPRETATION"; "AGREED \| Treatment: A04 treatment group TG17 (AGREED, 13-Nov-2026)" | SEM's helper does not read the CancelResult (SEM L389) and writes CANCELLED (KNOWN DEFECT considered, not given) | XF-04 |
| B-045 L1-045 (also AU2) | A04 CS-10 | "A13 (the kill switch's builder) and A10, A11, A12 for their builders' tick sources (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36)."; "ISSUE; FACT; INTERPRETATION"; "AGREED \| Treatment: A04 treatment group TG18 (AGREED, 13-Nov-2026)" | The structure exit's builder: tick from the shared instrument cache through `_tick_for` (DEFAULT_TICK fallback), rounding away from the LTP by A09's helper, MARKET when no positive LTP; AU2 records the emergency exit's builder | XF-07 (MATCH parts); XF-46; XF-59 |
| B-049 L1-049 | A04 MO-16 | "A04 (A02 for the configuration comment and schema docstring)."; "ISSUE; FACT; INTERPRETATION; OPEN QUESTION"; "AGREED \| Treatment: A04 treatment group TG21 (AGREED, 13-Nov-2026)" | An exit leg that stays PARTIAL meets nothing in A11's code; the monitor's texts disagree on exit legs | XF-20 |
| B-061 L1-061 | A05 HA-16 | "A05; A01 (wiring); A08, A11, A18 (the consumers)"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH) \| Treatment: n/a (MATCH)" | SEM reads zones only from the ZoneCache instance main.py passes (main.py L3820); no warmer or fetcher of its own | XF-43 |
| B-071 L1-071 | A08 CZ-01 | "A08 (the scorer). The consumers that act on HIGH, at the interface: part VO (the flags), part RT (the divert), A11 (the structure exit), A18 (the V3 records)."; "ISSUE, with MATCH parts; FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 2, group CZ-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | SEM acts on zones whose label equals the configured class (committed HIGH), consumed as labels | XF-43 |
| B-072 L1-072 | A08 CZ-12 | "A08 (the class and its default: this part; its assignment in the detector: part VO); part RT (the divert's zone filter), part SC (the export's copy), A11 (the structure exit), A18 (the V3 records and gates), at the interface. Cou…"; "ISSUE (latent), with a MATCH part; FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 2, group CZ-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | SEM reads ScoredZone.confidence only; confidence_class is never read | XF-43 |
| B-073 L1-073 | A08 FC-05 | "A08 (the zone cache, the warmer and the interplay of the two TTLs); A02 (the two keys, interface); part RT and A11 (the readers, interface)."; "UNKNOWN / NOT ESTABLISHED; FACT; HISTORICAL; INTERPRETATION"; "UNKNOWN / NOT ESTABLISHED (no treatment) \| Treatment: None (UNKNOWN / NOT ESTABLISHED items receive no treatment)" | SEM relies on ZoneCache.get's TTL test and applies no age check of its own; A08's UNKNOWN stays A08's | XF-43; XF-17 |
| B-074 L1-074 | A08 FC-06 | "A08 (the zone builder's choice at L99; `warm`); part VO (the V1 detector's use and row); part CZ (the effect on the scores); A18 (the capture's call without a daily series and its record, interface)."; "ISSUE (minor), with a MATCH part; KNOWN DEFECT (provisional) for part (i)'s prior-day vote; FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 3, group FC-C, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | SEM checks no interval, method or touch count behind a zone | XF-43 |
| B-075 L1-075 | A08 FC-11 | "A08 (the warmer's feed); A11 (the structure exit's read and fallback, interface); A06 (the dispatcher's hook, interface); A01 (the wiring, interface)."; "ISSUE (latent), with an UNKNOWN part; FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 3, group FC-B, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | With no zone set SEM returns without a log line, after a restart or past the TTL | XF-17 |
| B-076 L1-076 | A08 VO-11 | "A08 (the V1 proposal and the comparison: this part); A02 (the keys, K-22); part RT (the V2 values, cited); A11 (the structure exit's use of its key, interface); part XW (A08-Q-23, cited)."; "ISSUE (minor), with MATCH parts; FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 4, group VO-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | SEM uses its own key in percent with the same formula shape as the V2 retest stops, untied to them | XF-15; XF-45 |
| B-077 L1-077 | A08 RT-02 | "A08 (the predicate and its texts in A08's file); A02 (the configuration and loader comments, interface); A11 (the reuse, interface)."; "ISSUE (minor, latent), with a MATCH part; FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 5, group RT-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | SEM reuses the private predicate with the polarity inverted, as its comment says; the fraction is a position within the range | XF-44 |
| B-078 L1-078 | A08 XW-01 | "A02 (the schema and the file, interface); A08 (the readers and the mechanisms that receive the values; the core's side, CZ-11); A11 (the structure exit's checked fraction, interface)."; "ISSUE (minor, latent); FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 6, group XW, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | The loader checks the fraction and the class; SEM checks none of its keys; sl_buffer_pct and break_buffer_pct pass unchecked | XF-15 |
| B-079 L1-079 | A08 XW-02 | "A08 (the four classes' missing registration: parts FC's and RT's files; counted here as cross-cutting, the registration wiring, by Claude's decision of 29-Nov-2026); A15 (the telemetry mechanism, interface); A02 (the registry fil…"; "ISSUE (minor, latent); FACT; HISTORICAL; INTERPRETATION"; "AGREED \| Treatment: A08 batch 6, group XW, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)" | SEM does not register either; its census line reads "NEVER-CONSTRUCTED [expected]" whether or not it is built | XF-02 |
| B-080 L1-080 | A08 XW-18 | "MATCH: each combination builds and starts what the later comments describe, row 4 included. How zones reach a position with no signal in the current process is FC-11's ISSUE (cited); whether the structure exit was meant to be use…"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH) \| Treatment: n/a (MATCH)" | SEM is built and started only with its switch, also with the retest switch off; not built at committed values | XF-39 |
| B-081 L1-081 | A08 XW-20 | "MATCH at the interface: the exit receives the zone set, the zone fields and the predicate it expects, and uses the predicate as its comments say. Handed to A11 (section 5): the import of a private A08 name, which the July legacy…"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH) \| Treatment: n/a (MATCH)" | The handed point (a private A08 name imported, SEM L67-70): the reuse is the comment's stated intent ("reuse ... rather than re-implement"); the dependency on a private name is recorded as a fact in XF-44, no separate ISSUE | XF-43; XF-44 |
| B-086 L1-086 | A09 PD-20 | "MATCH (A09 side): the constants hold the committed values their comments name, the offset's constant serves the recovery path its comment names, and the helpers take the configured value wherever a caller passes it, as "Overridab…"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH) \| Treatment: n/a (MATCH)" | SEM passes the constant for the flatten buffer (no configured value passed) and the configured offset for the trail | XF-07; XF-47 |
| B-104 L2-04 | A04 CG-02 (D-49) | "A04 (the calculator's contract); A10 (the normal exit path's 0.0 default and the gross P&L against it)."; "ISSUE; FACT; INTERPRETATION"; "AGREED \| Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)" | The exit-fill path's 0.0 entry price: whole exit value as gross P&L, buy side costed at 0.0, ceiling skipped | XF-25 |
| B-105 L2-05 | A04 CG-05 (D-49) | "A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades without a direction)."; "ISSUE; FACT; INTERPRETATION"; "AGREED \| Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)" | The call passes no direction; a SHORT is costed by the BUY-entry, SELL-exit formula | XF-24 |
| B-106 L2-06 | A04 CG-07 (D-49) | "A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED \| Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)" | The normal path's branch follows the stated fail-open policy: charges 0.0, cost columns NULL, ERROR line; the weakness stays CG-07's | XF-52 |
| B-107 L2-07 | A09 FL-27 (D-49) | "MATCH (A09 sides; CG-07 and CG-15 keep their records) for the arithmetic against the code's texts; whether the NET contract was adopted is IC-524, counted as an ISSUE part in FL-09 (viii); owner A09; the cost wording against FM17…"; "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)"; "n/a (MATCH) \| Treatment: n/a (MATCH)" | Call side only: release_used after a won close with the event's figures, the derived intent, the entry price, direction, charges and trade id; failure logged and the handler continues; the arithmetic is A09's and not re-audited (D-49) | XF-49 |
| B-119 R-10 (also AU5) | A04 RD-05 | "[record L2670; AFR L796] ISSUE; FACT; INTERPRETATION \| AGREED"; Owner text: "A04 (part RD); A11, A12, A13 and part PR for the consumers' decisions (boundary)." | SEM reads [] (from None or an unexpected response) as flat and skips the flatten after the mark and the cancels; AU5 records P5's side | XF-05 |
| B-125 R-16 (also AU7) | A10 AL-10 | "[record L1800; AFR L1888] UNKNOWN / NOT ESTABLISHED. (AUDIT line 1808) \| UNKNOWN / NOT ESTABLISHED (no treatment)"; Owner text: "A10 (its handlers' runtime); A04, A09, A11 for their sides." | Stays UNKNOWN / NOT ESTABLISHED; the A11-side static facts for exit legs are recorded; AU7 records its side | XF-37 |
| B-132 R-23 | A02 K-66 | "[table L2333; not in AFR] MATCH (AUDIT table; not in AFR)"; "`structure_exit` (L633; 6)"; Owner text: "A11, A02" | The six keys of the block, their readers, defaults and checks: switch (MATCH), class and break keys (MATCH), the two buffers unchecked and untied (ISSUE) | XF-39; XF-43; XF-44; XF-45; XF-15 |
| B-154 R-45 | A08 FC-24 | "[table L1517; not in AFR] MATCH (AUDIT table; not in AFR)"; "The zone cache's store, its TTL test and its readers' fall-through"; Owner text: "MATCH (the store, the TTL test and the fall-through, as the docstrings state). Owner A08 (the cache); part RT and A11 (the readers, interface). The age's clock is FC-02; no eviction FC-03; the re-warm scan FC-04; the "P…" | SEM's fall-through on a miss or an expired set is a silent return | XF-43; XF-17 |
| B-155 R-46 | A08 XW-12 | "[table L3272; not in AFR] MATCH (AUDIT table; not in AFR)"; "Units at the point of use (A02 K-21's A08 side)"; Owner text: "MATCH (A08 side): within the A08 keys each `_pct` is a percentage and each `_frac` and `_mult` a fraction or multiple, as the comments say; the comment that describes the strong-close fraction as a region ("the strong 6…" | SEM's units at the point of use: the two `_pct` keys divided by 100, the `_frac` a position within the range, capital.sl_limit_offset_pct a fraction | XF-44; XF-45; XF-47 |
| B-156 R-47 | A08 XW-15 | "[table L3275; not in AFR] MATCH (AUDIT table; not in AFR)"; "The switches, the structure-exit boot guard, the processor's arguments and the structure-exit block at the interface (A01 S-33 and A02 V-22 at A08's…"; Owner text: "MATCH: the switches, the guard and the structure-exit block behave as their comments state; at the committed values the guard and the structure-exit block do not run. A01 S-33, S-35 and A02 V-22 keep their records. Cite…" | The switches, the boot guard and the SEM block behave as their texts say; not run at committed values | XF-39; XF-40 |
| B-157 R-48 | A08 XW-22 | "[table L3282; not in AFR] MATCH (AUDIT table; not in AFR)"; "The consumer interfaces of A08 code as a whole: the importers, the consumers that receive A08 objects or values, and the readers of A08's tables, sta…"; Owner text: "MATCH at the interface: no consumer outside these lists was found, and each receives the A08 object or value that its call names; the consumers' internal logic is their owners' (D-41, P3). Owner the consumers' topics (A…" | SEM receives the zone set, the zone fields and the predicate its calls name; its internal logic is audited in this part | XF-43; XF-44 |
| B-160 R-51 | A10 AS-28 | "[table L1419; not in AFR] MATCH (AUDIT table; not in AFR)"; "The entry row's product posture for an unknown product (A01 M-28's A10 side)"; Owner text: "MATCH (A10 side: no fallback, as HIGH #7 states); failure handling; owner A10 (the entry site); A01 (M-28 unchanged); A11 (the exit site's "MIS" fallback)" | The exit site's "MIS" fallback with a WARNING | XF-53 |
| B-168 M2 A08 FC-16 | A08 FC-16 | "(the structure exit reads both zone sides, "A11's")" (D-42 (2) list-with-pointer form) | Pointer: SEM reads support zones for LONG and resistance zones for SHORT (SEM L263-277) | XF-43 |

Count, slice part B: 36 lines, 36 dispositions (L1 23, L2 4, M1 8, M2 1).

Added-side items (manifest "also: AU4"; primary part named): A11-side facts and records, disposition in the primary part.

| Item | Original topic and ID | Owner; classification; status and treatment (quoted unchanged) | A11's side in AU4 (at 970aabf) | Record(s) |
|---|---|---|---|---|
| L1-048 (disposition in AU6) | A04 MO-05 | "A04 (A10 and A11 for the consumers)."; "ISSUE; FACT; HISTORICAL"; "AGREED \| Treatment: A04 treatment group TG20 (AGREED, 13-Nov-2026)" | The exit-fill handler uses the substituted figures and cannot tell them apart | XF-23 |
| L1-052 (disposition in AU5) | A04 CG-06 | "A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts."; "ISSUE; FACT; INTERPRETATION"; "AGREED \| Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)" | The exit-fill path derives CO or MIS from the cached protocol, MIS with a WARNING otherwise; the GTT literal is AU5's | XF-53 |
| L1-059 (disposition in AU3) | A05 CA-05 | "A05 (the store); A11 (the consumers' treatment of synthetic candles); A01 (the process's daily run length)."; "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED \| Treatment: A05 treatment group TG6 (AGREED, 17-Nov-2026)" | SEM does not tell synthetic candles apart: they drive the trail; a break needs a negative break buffer | XF-16 |
| L1-089 (disposition in AU5) | A09 FL-09 | "A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (th…"; "ISSUE, with MATCH parts and latent parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (viii) a conflict between sources that the code resolves one…"; "OPEN QUESTION \| Treatment: A09 batch 5, group FL-D, T3: treatment OPEN (Open Issues Register A09-54)" | The exit-fill path passes the 0.0-defaulted entry price and the event's quantity to release_used, once per won close | XF-25; XF-49 |
| L1-092 (disposition in AU1) | A10 AS-09 | "A10 (the placer's holdings, comment and cancel arguments); A04 (the cancel's default, OA-22 unchanged; the injection contract, CS-11 unchanged)."; "ISSUE (minor, with a latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): two routes to one adapter, one through private attributes, against the…"; "OPEN QUESTION \| Treatment: A10 batch 6, item 3, T3: treatment OPEN (Open Issues Register A10-30); its finalised Phase 2 consideration carried forw…" | The OCO helper reaches the same adapter through the engine's private attributes and passes each row's variety (MATCH at the committed wiring; section 12 point) | XF-54 |
| R-07 (disposition in AU3) | A03 R-14 | "[record L2587; AFR L474] UNKNOWN / NOT ESTABLISHED \| UNKNOWN / NOT ESTABLISHED (no treatment)"; "UNKNOWN: `LIMIT 1` and single-row reads of a trade's ENTRY or SL order without ORDER BY"; Owner text: "A10 (multiplicity); A13, A11." | SEM's SL read has an ORDER BY placed_at with LIMIT 1 and takes the oldest qualifying row; multiplicity stays UNKNOWN | XF-12 |
| R-09 (disposition in AU2) | A04 OA-16 | "[record L2283; AFR L780] ISSUE; FACT; INTERPRETATION; OPEN QUESTION \| AGREED"; "The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the adapter without it…"; Owner text: "A04 (the chokepoint's default); A10, A11, A12, A13 (each caller's order type and fallback)." | The structure exit's MARKET fallback passes no protection band, as the adapter's contract allows | XF-46 |
| R-15 (disposition in AU3) | A09 PD-04 | "[record L947; AFR L1662] ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISS \| OPEN QUESTION"; "`calc_sl_limit_price`'s "Always > 0 for a positive trigger" fails for a SELL trigger below about 0.0503 at the default offset and tick; its "Raises"…"; Owner text: "A09 (the helpers); A02 (the loader's caps), A10, A11 and A12 (the callers), interface." | The trail does not check the limit before the modify | XF-13 |
| R-41 (disposition in AU5) | A04 CG-23 | "[table L4963; not in AFR] MATCH (AUDIT table; not in AFR)"; "The backstop wiring of `round_trip_costs_or_zero` (E4) and the GTT close's "CNC""; Owner text: "A04 (the wrapper); A12, A11 (the calls)" | The normal exit-fill path does not call the E4 wrapper; its own branch follows the same fail-open policy; the call carries no direction | XF-52; XF-24 |
| R-43 (disposition in AU3) | A05 CA-25 | "[table L1092; not in AFR] MATCH (AUDIT table; not in AFR)"; "The read API"; Owner text: "A05; A11 (the caller)" | SEM uses only the push interface (register and unregister) and calls no candle read method (P4-S183) | XF-16; XF-41 |
| M2 A05 HA-03 (disposition in AU3) | A05 HA-03 | "(whether a consumer mixes live and historical candles is "its owner's (A08, A11, A18)")" (D-42 (2) list-with-pointer form) | SEM receives historical candles only as A08's zone sets and mixes them with pushed candles in no computation of its own (P4-S183) | XF-16; XF-43 |

Count, added side: 11 items, 11 A11-side entries.

#### 8.2.4 Function coverage (slice part E: 19 lines, E-044 to E-062; SEM at 970aabf)

| E-ID | Function (lines) | Outcome (record IDs) |
|---|---|---|
| E-044 | `StructureExitManager.__init__` (L97-140) | The six configuration reads without range checks: XF-15 (ISSUE); the SL offset argument: XF-47 (MATCH); the lock and the debounce map: XF-14 |
| E-045 | `start` (L144-161) | XF-41 (MATCH); XF-01 (the raise after start, ISSUE) |
| E-046 | `stop` (L163-171) | XF-41 (MATCH); XF-01 (stop skipped after a raise, ISSUE) |
| E-047 | `on_1m_close` (L175-185) | XF-41 (MATCH: never raises) |
| E-048 | `_process_close` (L187-225) | XF-42, XF-43 (MATCH); XF-17 (no zone set, ISSUE) |
| E-049 | `_find_open_limit_triple_trade` (L229-254) | XF-42 (MATCH); XF-06 (several trades on one symbol, ISSUE) |
| E-050 | `_select_zone` (L256-277) | XF-43 (MATCH) |
| E-051 | `_is_confirmed_break` (L281-298) | XF-44 (MATCH); XF-16 (synthetic candles and a negative buffer, ISSUE) |
| E-052 | `_exit_on_break` (L300-347) | XF-03, XF-10 (ISSUE); XF-60 (no try around L328: a raise from `_flatten_one` skips the break alert and leaves the trade EXITING with its exits cancelled; ISSUE) (added at check: AU4 check B, E-052; RESOLUTION 4) |
| E-053 | `_mark_exiting` (L349-363) | XF-03 (ISSUE); XF-35 (the schema comment, ISSUE minor) |
| E-054 | `_cancel_trade_resting_exits` (L365-410) | XF-04 (ISSUE); XF-33 (its "mirror" text, ISSUE minor) |
| E-055 | `_flatten_one` (L412-510) | XF-05, XF-06, XF-07, XF-08, XF-09 (ISSUE); XF-46 (MATCH); XF-31 (its row after a restart, ISSUE); XF-60 (SEM L436-438 outside the place try, against L418 "never raises"; ISSUE) (added at check: AU4 check B, E-055; RESOLUTION 4) |
| E-056 | `_trail_sl` (L514-598) | XF-11, XF-13, XF-14, XF-16 (ISSUE); XF-45 (MATCH) |
| E-057 | `_get_sl_leg` (L602-618) | XF-12 (ISSUE) |
| E-058 | `_broker_mis_qty` (L620-632) | XF-59 (MATCH as a helper); XF-05, XF-06 (the callers' use, ISSUE) |
| E-059 | `_ltp` (L634-645) | XF-59 (MATCH as a helper); XF-16 (the NaN-close fallback in the trail, ISSUE) |
| E-060 | `_tick_for` (L647-656) | XF-59 (MATCH) |
| E-061 | `_candle_ts` (L658-665) | XF-14 (the "" key, ISSUE) |
| E-062 | `_now_iso` (L667-672) | XF-59 (MATCH) |

Count: 19 E-IDs, 19 with an outcome.

#### 8.2.5 FH coverage (slice part F: 8 rows), branch by branch for AU4's branches

| FH row | Branch | Outcome (record IDs) |
|---|---|---|
| FH-02 (OP L1767-1786) | Entry read under the lock; no entry: silent return | XF-48 (MATCH); its consequence for the flatten: XF-09; for A12's exits: XF-48 (Depends on P7-S132, SQ1) |
| FH-02 | ENTRY leg → `_handle_entry_fill` | A10's branch (entry side), not audited here; noted in XF-48 |
| FH-02 | Exit leg → `_handle_exit_fill` | XF-48, XF-49 (MATCH); a raise inside the dispatch: XF-18 (ISSUE, Depends on P7-S132, SQ3) |
| FH-03 (OP L1817-1830) | Partially-terminated handler, exit-leg branch | XF-19 (ISSUE, with MATCH parts) |
| FH-03 (OP L1948-1959; docstring L1931-1933) | Status-changed handler, exit-leg branch (CANCELLED, FAILED; REJECTED and EXPIRED as listed) | XF-19 (ISSUE, with MATCH parts); XF-21 (REJECTED arrives as FAILED, EXPIRED never; ISSUE) |
| FH-04 (OM L148-171) | The orders-row write for exit-leg rows (D-52 D1) | XF-22 (ISSUE; KNOWN DEFECT contested) |
| FH-30 (OP L2275-2528) | Map removal, leg to reason, INFO log | XF-49, XF-57 (MATCH) |
| FH-30 | get_trade raises | XF-18 (ISSUE; Depends on P7-S132) |
| FH-30 | get_trade returns None: CRITICAL and return | XF-32 (ISSUE, with MATCH parts: the CRITICAL return matches its text, no alert) |
| FH-30 | Entry price, direction, product and intent | XF-25 (0.0 entry, ISSUE); XF-53 (unknown protocol, MATCH); XF-49 (direction from the row or the entry, MATCH) |
| FH-30 | Exit price and quantity from the event | XF-23 (ISSUE); XF-27 (smaller than the trade's quantity, ISSUE) |
| FH-30 | Costing call and its failure | XF-24 (no direction, ISSUE); XF-52 (fail-open branch, MATCH) |
| FH-30 | Gross P&L by direction | XF-49 (MATCH) |
| FH-30 | close_trade: ValueError branch | XF-26 (ISSUE); XF-30 (a fill after the close, ISSUE) |
| FH-30 | close_trade: other exception, CRITICAL and return | XF-32 (ISSUE); XF-61 (a raise in the read-back after the committed close takes this branch with the trade CLOSED: no OCO cancel, release or PositionClosed; ISSUE) (added at check: AU4 check B, FH-30; RESOLUTION 4) |
| FH-30 | Net P&L read-back; alert gate | XF-49, XF-51 (MATCH) |
| FH-30 | OCO cancel call in a try | XF-29 (ISSUE, with MATCH parts); XF-56 (thread, MATCH) |
| FH-30 | release_used and PositionClosed in tries | XF-49 (MATCH; release arithmetic A09's, cited) |
| FH-30 | Trail-count copy (CO_PLUS_TGT with the SmartTgt manager) | XF-28 (ISSUE, with MATCH parts) |
| FH-30 | Unregistrations (SmartTgt, Breakeven), call side | XF-49 (MATCH) |
| FH-31 (OP L2243-2273) | Label from the reason, sign from net P&L, title and body | XF-51 (MATCH); the stale pointer into its signature from OM L562: XF-34 |
| FH-32 (OP L4468-4566) | Rows read; a raise gives ERROR and return | XF-29 (ISSUE, with MATCH parts) |
| FH-32 (OP L4568-4574, call L4501) | Adapter resolution; None gives CRITICAL and return | XF-54 (MATCH at the committed wiring; section 12 point) |
| FH-32 | Selection: CO bracket ENTRY; SL and TGT outside the local terminal set (EXPIRED not in it; EOD never) | XF-29 (ISSUE, with MATCH parts) |
| FH-32 | Cancel with the row's variety; raised or refused → WARNING; success → INFO | XF-29 (MATCH part for the reading of the result; ISSUE for no retry or alert) |
| FH-33 (OM L508-707; only caller OP L2370) | Reason validation; trade read; ValueError when absent | XF-50 (MATCH); XF-26 (the shared WARNING downstream, ISSUE) |
| FH-33 | Partial-exit WARNING; no exit quantity stored | XF-27 (ISSUE) |
| FH-33 | The 10x ceiling | XF-25, XF-26 (ISSUE) |
| FH-33 | Closure source derived from the reason; exit_mechanism NULL | XF-57, XF-58 (MATCH); the OWN_KILL observation: section 12 |
| FH-33 | One transaction, compare-and-swap over OPEN, PARTIAL, EXITING; cas_no_op and ValueError; read-back | XF-50, XF-58 (MATCH) |
| FH-33 | Comment at OM L562 pointing to "order_placer.py:2249" | XF-34 (ISSUE, minor) |
| FH-35 (as used by FH-30 and FH-32) | `_LEG_TO_EXIT_REASON` (OP L415-419) | XF-57 (MATCH) |
| FH-35 | `_PROTOCOL_TO_PRODUCT` (OP L425-428) and the shared PRODUCT_TO_INTENT | XF-53, XF-57 (MATCH) |
| FH-35 | `_TERMINAL_ORDER_STATUSES` (OP L435-437) | XF-57 (not used by this code; the OCO helper's own set: XF-29) |
| FH-35 | Other settings: `_smart_tgt_manager`, `_breakeven_manager`, `smart_tgt_config`, `emergency_exit_buffer_pct` | XF-57 (MATCH); XF-28 (the gate of the trail-count copy) |
| FH-37 (not in the slice; cited) | `rehydrate_fill_map` (OP L773-839), call site main.py L3955 | cited only (D-49, D-52 D1), cited by XF-31 (and XF-53 for the empty-protocol case) |

Count: 8 FH rows of the slice (FH-02, FH-03, FH-04, FH-30, FH-31, FH-32, FH-33, FH-35), each with an outcome for every
AU4 branch listed (35 branch lines); FH-37 cited only.

#### 8.2.6 STUDY coverage (slice part G: 15 lines) and STUDY section 19 lines (slice part H: 2 lines)

| STUDY subsection | Statements (evidence file) | Records |
|---|---|---|
| 6.1 Construction, wiring, reachability | P4-S001 to P4-S019 | XF-01, XF-02, XF-15, XF-39, XF-40, XF-41, XF-47 |
| 6.2 The break decision and the structure exit (E17) | P4-S020 to P4-S053, P4-M02 | XF-03 to XF-10, XF-16, XF-17, XF-42, XF-43, XF-44, XF-46, XF-59 |
| 6.3 The structure trail of the stop-loss (C10) | P4-S054 to P4-S074 | XF-11 to XF-14, XF-16, XF-45, XF-47 |
| 6.4 The exit-fill dispatcher and the exit-leg branches (FH-02 to FH-04) | P4-S075 to P4-S091, P4-M01, P4-M03 | XF-18 to XF-22, XF-48, XF-55, XF-56 |
| 6.5 The exit-fill handler and the close (FH-30, FH-31, FH-33) | P4-S092 to P4-S117 | XF-23 to XF-28, XF-49 to XF-53 |
| 6.6 The OCO sibling cancel (FH-32) | P4-S118 to P4-S126 | XF-29, XF-54, XF-56 |
| 6.7 Later exit-leg events (B7) | P4-S127 to P4-S135 | XF-19, XF-20, XF-21, XF-30, XF-37, XF-55 |
| 6.8 Partial versus full exit, the close, the handoff to A12 (G27); status writes | P4-S136 to P4-S146 (P4-S145 in BC-02's applied text) | XF-03, XF-04, XF-09, XF-22, XF-27, XF-35, XF-50 |
| 6.9 Sequencing and guards against the other exit paths (E18, own side) | P4-S147 to P4-S154 | XF-03, XF-11, XF-12, XF-30, XF-33, XF-58 |
| 6.10 FH-35 as used; the keys read (H29) | P4-S155 to P4-S168 | XF-07, XF-15, XF-47, XF-53, XF-57 |
| 6.11 Threads, restart, errors, precision (H30 to H32, C11) | P4-S169 to P4-S182 | XF-06, XF-14, XF-16, XF-17, XF-31, XF-32, XF-56, XF-59 |
| 6.12 Inherited items, M1 records and the M2 pointers | P4-S183, P4-S184 and the evidence file's section 12 | Section 2.3; XF-16, XF-43, XF-53 |
| 6.13 UNKNOWNs and points for the AUDIT | P4-S185 to P4-S188 | Sections 2.1 and 2.2; XF-37, XF-38 |
| 6.14 Boundary pointers and scope questions | P4-S189 to P4-S193 | XF-09, XF-22 (P4-S192, SQ-2), XF-48; sections 5, 10 and 12 |
| Statement line: P4-S001..P4-S193 (193) + P4-M01..P4-M03 (3) = 196 | All 196 read in full | Every record names its leads; statements without a source: none found; wrong at the baseline: P4-S077's last clause (evidence file L659-661: its exit-leg `order_protocol` and `direction` fields are described as "populated for symmetry but not consulted" (OP L491-492), though `_handle_exit_fill` reads both) misreads OP L484-492, which says that of `side`, `sl_price`, `tgt_price`, `intent` (XF-36 as corrected; a records observation, AUDIT section 13.2) (corrected at check: AU4 check B, G statements line; RESOLUTION 6 (AU4), 10 item 2) Draft wording: «statements without a source or wrong at the baseline: none found» (section 11 holds the precision notes) |

| Section 19 line (slice part H) | Carried as | Where |
|---|---|---|
| P7-S129, P7-S130, P7-S132: OPEN FOR RAMA, preserved | Not answered, relabelled or turned into allocation notes; the A11-side facts of P7-S132 (SQ1, SQ3) audited; P7-S129 and P7-S130 not audited in AU4 and no AU4 record depends on them | Section 10 (XF-18, XF-32, XF-48 marked "Depends on: P7-S132 (OPEN FOR RAMA)"; XF-09's dependency is not supported: SEM's flatten is placed by A11, and the end of a structure exit is the allocation note P7-S126 / P4-S191) (corrected at check: AU4 check B, H P7 line; RESOLUTION 6 (AU4), 9.1) Draft wording: «Section 10 (XF-09, XF-18, XF-32, XF-48 marked "Depends on: P7-S132 (OPEN FOR RAMA)")» |
| P4-S191, P4-S193 (F-17 allocation notes; P5-S121 is AU5's) | Carried unchanged as allocation notes accepted at the STUDY review; their facts are cited in XF-09 (P4-S191, SQ-1) and XF-21 (P4-S193, SQ-3) without reopening them; P7-S126 to P7-S128 (P4's scope questions) also carried unchanged as allocation notes (STUDY 19.3) | Sections 10 and 12 (no contradiction found) |

Count: part G 15 lines, 15 dispositions; part H 2 lines, 2 dispositions.

### 8.3 ISSUE and UNKNOWN records
STATUS: DONE (records XF-01 to XF-38)

Conventions: code facts are FACT at 970aabf unless marked; "lead: <ID>" names the STUDY statement that led to the
fact, which was proved again from the code at the lines given. Intent sources are cited by their AU4-IS IDs (section 9);
all legacy intent sources are HISTORICAL. "Structure exit" below means orders/structure_exit_manager.py (SEM); at the
committed configuration it is not built (structure_exit_enabled false, SYS L634; XF-39), so every SEM record is about a
path that runs only with a switch setting other than the committed one.

##### XF-01 — A raise after start() inside main.py's wiring try leaves the callback registered and the stop skipped (ISSUE, latent; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.1; SEM construction and wiring (main.py call sites; A01 owns main.py); the failure route of
  the wiring try and the shutdown route.
- Issue category (and categories examined): failure handling; flow and state (categories examined: intended against
  actual, flow and state, failure handling, consistency across components, weakness).
- Intended behaviour and source: a failed wiring leaves the structure exit not running: the except branch logs "sr_detector
  V2 StructureExitManager wiring failed" and sets the manager to None (main.py L3835-3837, IS-011); "Dormant ...
  not constructed, no subscribe, no action" when not wired (IS-195); stop() "Unsubscribe from CandleStore"
  (SEM L164) is called at shutdown only for a non-None manager (main.py L1736-1741).
- Actual code path: main.py L3812-3837 (try: import L3813, zone_warmer.start L3816, constructor L3817-3831, start()
  L3832, INFO log L3833-3834; except L3835-3837); SEM.start L144-161 (registers on_1m_close at L150 before its own INFO
  log L152-161); main.py `_shutdown` L1737-1741.
- Actual behaviour and effective value: FACT: if anything raised after `register_on_candle_close` at SEM L150 (SEM's
  own INFO log L152-161, or main.py L3833-3834), the except branch sets `structure_exit_manager = None` (L3837) with
  no `stop()`; the callback stays registered and `_running` stays True (SEM L148), so on_1m_close keeps acting
  (SEM L177-180), while `_shutdown` skips the stop because the name is None (L1737). INTERPRETATION: both later
  statements are logging calls on a standard `logging.Logger` (core/logger.py L266-274) with no reserved `extra` keys,
  so no such raise is evident at the baseline. Committed value: structure_exit_enabled false (SYS L634, FACT about the
  file), so the block does not run; production value UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S008. main.py L3832-3837, L1737; SEM L148-152. The log text "wiring failed" and
  the None value tell the operator and the shutdown that nothing is running, while the registered callback would run.
- Result and classification: ISSUE (weakness of failure handling demonstrated by the code: the except branch does not
  undo start()). INTERPRETATION for the consequence. KNOWN DEFECT considered: (a) holds (the except branch is the
  mechanism for a failed wiring); (b) holds (whenever a raise follows L150, the callback stays registered, by the
  code's semantics); (c) fails (the block runs only with structure_exit_enabled true, not the committed value, and no
  raise after L150 is evident); not given.
- Severity or impact: latent (needs structure_exit_enabled true and a raise after SEM L150, neither committed nor
  established). Not minor: it would affect operator awareness and the shutdown route.
- Owner: A01 (main.py wiring and shutdown, call sites); A11 (SEM.start ordering, SEM L148-161).
- Cross-reference: P4 AP-02 (first half); XF-02; XF-39.
- Depends on: none.
- Rama: no intent or decision needed for the record; the intent sources are the code's own texts.

##### XF-02 — The census line for the structure exit reads "NEVER-CONSTRUCTED [expected]" whether or not it is built (ISSUE, latent; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.1; the effect-telemetry registry entry for the structure exit and the EOD census (A15's
  mechanism), A11's side (SEM and its main.py block register nothing).
- Issue category (and categories examined): consistency across components; intended against actual (categories
  examined: intended against actual, consistency across components, weakness).
- Intended behaviour and source: the registry's rules say a dormant or absent entry that acts or is constructed is a
  mismatch: mismatch class "(iii) absent-but-constructed" and "(iv) constructed-but-unregistered (B2)", and "A new
  manager ctor in main.py REQUIRES an entry here" (IS-217, config/expected_managers.yaml L8-19); the structure
  exit's entry is `state: expected-absent` with reason "structure_exit_enabled=false (yaml:532; ctor guard main.py:3296;
  import main.py:3292)" (L343-346).
- Actual code path: core/effect_telemetry.py L248-256; config/expected_managers.yaml L343-346; SEM imports L53-70 (no
  effect_telemetry import); main.py L3807-3837 (no `register_constructed` call; the zone block registers only
  "ohlc_fetchers", L3563).
- Actual behaviour and effective value: FACT: the census prints "effect_census | <name>: NEVER-CONSTRUCTED [expected]"
  for an expected-absent name that was never registered (L254-255) and MISMATCH(iii) only for a registered one
  (L249-253); nothing registers the structure exit, so the line reads "NEVER-CONSTRUCTED [expected]" in both states.
  At the committed value (false) the line is true. FACT: the entry's line references are stale (the switch is SYS
  L634; the import and constructor are main.py L3813 and L3817).
- Evidence and reasoning: lead: P4-S018, P4-S019. The rule (iii) the registry states cannot fire for this entry, so the
  census would not reveal a built structure exit.
- Result and classification: ISSUE (intended against actual at the interface; FACT, INTERPRETATION). KNOWN DEFECT
  considered: (a) holds (the census check); (b) holds (a never-registered name always prints "NEVER-CONSTRUCTED");
  (c) fails (the structure exit is not built at the committed value); not given.
- Severity or impact: latent (needs structure_exit_enabled true). Not minor: it bears on operator awareness of what is
  running.
- Owner: A15 (the census mechanism); A08 (registration wiring of the V2 objects, A08 XW-02, kept); A01 (main.py block);
  A11 (SEM registers nothing).
- Cross-reference: P4 AP-02 (second half); L1-079 (A08 XW-02); XF-01; XF-39.
- Depends on: none.
- Rama: no.

##### XF-03 — The EXITING mark has no from-state predicate and no re-read, and SEM reads no kill-switch, session or square-off state (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 6.2 and 6.9; the break exit, step 1 (the mark) and its guards against other exit paths (E18,
  SEM's side).
- Issue category (and categories examined): flow and state; consistency across components (categories examined:
  intended against actual, logic, flow and state, failure handling, consistency across components, weakness).
- Intended behaviour and source: "EXITING marked BEFORE cancel + flatten, ALWAYS. If the EXITING write fails the exit
  is aborted this cycle" (IS-191); "EXITING FIRST ... if the write fails we keep the original SL and bail"
  (IS-198); the mark is described as a "mirror" of the kill switch's (IS-200), whose own mark is "CONDITIONAL on
  the trade still being live ... An unconditional write would clobber whatever the fill thread had already advanced
  the trade to" (IS-219, KS L1526-1530). No source states that SEM reads the kill switch, the session or the
  square-off time.
- Actual code path: SEM._process_close L187-225 (trade read L192); _exit_on_break L300-347 (mark L317-322);
  _mark_exiting L349-363 (`UPDATE trades SET status = ?, updated_at = ? WHERE trade_id = ?`, L353-356); core/schema.sql
  L291-300 (trigger on terminal origins); KS L1535-1543 (the kill switch's conditional mark, for contrast).
- Actual behaviour and effective value: FACT: the mark is the first write and a failed write aborts the exit (L317-322):
  MATCH with IS-191/014. FACT: the UPDATE has no status predicate; the A03 trigger refuses only terminal origins
  (schema L294-299), so a trade already EXITING (marked by the kill switch, KS L1521, or the emergency exit) between
  the read at L192 and the mark is marked again and the cancel and flatten follow. FACT: SEM has no read of the kill
  switch, of the session or of the square-off time; `_now_fn` serves only timestamps (L667-672). INTERPRETATION: two
  flatten orders can then be live for one position, unless the broker already reports the symbol flat (L420-426); and
  a flatten can go out after the square-off time.
- Evidence and reasoning: lead: P4-S035, P4-S148, P4-S149. SEM L192, L317, L351-356, L667-672; KS L1526-1543; schema
  L291-300. The "mirror" text claims the kill switch's behaviour, which carries the predicate SEM's write lacks.
- Result and classification: ISSUE, with MATCH parts (the order mark-first and the abort on a failed mark MATCH;
  the missing predicate, re-read and kill/session reads are the ISSUE: consistency across components against
  IS-200/038, and a flow-and-state weakness). KNOWN DEFECT not considered for the missing guards: (a) fails (no
  mechanism).
- Severity or impact: latent (needs structure_exit_enabled true and a concurrent exit path). Not minor: it bears on
  exit orders (a possible second flatten).
- Owner: A11 (SEM's mark and guards); A03 (the trigger, A03 R-02 kept); A13 (the kill switch's state, call side
  only); A12 (session close and square-off, pointer).
- Cross-reference: P4 AP-03; L1-028 (A03 R-02); XF-09; XF-30; AU7 consolidates races.
- Depends on: none.
- Rama: whether SEM was meant to yield to an exit already in progress is not stated by any source; intent would be
  needed only if the AUDIT wanted to go beyond the "mirror" text (section 8).

##### XF-04 — The resting-exit cancel's result is not read, and CANCELLED is written for each row whatever the broker answered (ISSUE, latent; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.2 and 6.8; the break exit, step 2 (`_cancel_trade_resting_exits`); orders status writes.
- Issue category (and categories examined): failure handling; intended against actual; consistency across components
  (categories examined: all six).
- Intended behaviour and source: "cancel resting SL + TGT (so a late leg-fill can't re-open a naked pos)"
  (IS-199); the helper is described as a "mirror" of the kill switch's (IS-200), whose CANCELLED write is
  conditional: "never overwrite a TERMINAL order status ... Writing CANCELLED over that would record a FILLED exit as
  cancelled" (IS-218, KS L1642-1648, P4-M02); the adapter's contract: cancel_order "does not raise on kite-level
  rejection (returns success=False instead). State machine transition is the CALLER's responsibility after
  inspecting the result" (IS-251, ZA L1027-1029); SEM's own comment "broker cancel is what matters; reconciler
  finalizes DB" (IS-201).
- Actual code path: SEM L365-410: SELECT of SL and TGT rows not CANCELLED, FAILED, EXPIRED or COMPLETE (L369-374);
  `self._adapter.cancel_order(oid)` with the result neither assigned nor read (L389); an exception skips the write
  (L390-395); `UPDATE orders SET status = 'CANCELLED', updated_at = ? WHERE order_id = ?` (L396-402) with no status
  predicate; a write failure swallowed (L403-404). ZA.cancel_order L1060-1074 turns a Kite exception into
  `CancelResult(success=False)`.
- Actual behaviour and effective value: FACT: a refused cancel (success False) is written CANCELLED; a row that became
  COMPLETE or PARTIAL between the SELECT and the UPDATE is overwritten to CANCELLED; the flatten then follows (L328).
  INTERPRETATION: a leg left live at the broker could fill after the flatten and open a reverse position, the outcome
  IS-199 names; after a restart such a row is not rehydrated (XF-31). Runtime: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S037, P4-S038, P4-S039, P4-S145 (as BC-02 applies it), P4-M02. SEM L388-405;
  ZA L1027-1029, L1068-1074; KS L1634-1654 (like SEM, the kill switch does not read the result; only its status guard
  differs).
- Result and classification: ISSUE (intended against actual: the "mirror" claim and IS-218; the adapter's contract
  IS-251 puts the reading of the result on the caller). KNOWN DEFECT considered for the refused-cancel CANCELLED
  write: (a) holds (a cancel helper whose except clause skips the write when the call raises, L390-395); (b) holds (ZA
  returns success False instead of raising, L1068-1074, and the result is never read, so a refused cancel is always
  written CANCELLED); (c) fails (the path is reachable only with structure_exit_enabled true, not the committed
  value); (d) holds (IS-218 names the overwrite as the harm to avoid; IS-199 names the late fill; no source
  states the unconditional write as intended); not given.
- Severity or impact: latent (switch setting). Not minor: it bears on protective orders, the stored order status and
  the detection of an unprotected position.
- Owner: A11 (SEM's helper); A04 (the CancelResult contract, A04 CS-01 kept); A03 (no guard on orders.status, A03
  R-03 kept); A13 (the kill switch's helper, contrast only).
- Cross-reference: P4 AP-04; L1-029 (A03 R-03); L1-043 (A04 CS-01); XF-31; XF-33.
- Depends on: none.
- Rama: Rama's statement about the legacy system on the orders CANCELLED writes is recorded OPEN (Open Issues Register
  A03-31, 11-Nov-2026); no legacy intent is established; no new question is needed for this record.

##### XF-05 — A None or unexpected positions response is read as flat after the mark and the cancels, and the flatten is skipped (ISSUE, with a MATCH part, latent; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.2; the break exit, step 3 (`_flatten_one` and `_broker_mis_qty`); A04's get_positions
  contract (call and contract only).
- Issue category (and categories examined): failure handling; intended against actual (categories examined: intended
  against actual, logic, flow and state, failure handling, weakness).
- Intended behaviour and source: `_broker_mis_qty` returns "None on fetch failure (caller errs toward flattening). 0 =
  broker reports flat" (IS-208); "a broker-flat symbol is skipped (gap backstop, no double-exit)" (IS-202); the
  test's stated expectation "local trade still OPEN (DB lag) but broker reports flat → mark EXITING, cancel, but DO
  NOT place a flatten" (IS-257, tests/unit/test_structure_exit_manager.py L389-390).
- Actual code path: SEM L420-426 (skip when held_qty == 0), L428-432, L620-632 (None only when get_positions raises;
  `for p in positions or []` and `return 0` when no MIS row matches); ZA.get_positions L1266-1288 (`net = raw.get("net",
  []) if isinstance(raw, dict) else []`, L1277; rows with quantity 0 dropped, L1287).
- Actual behaviour and effective value: FACT: only an exception gives None and the local-quantity flatten; a non-dict
  response, a response without the symbol, or a position under a product string other than "MIS" gives 0, which is read
  as flat, so the flatten is skipped after the trade was marked EXITING and its resting legs were cancelled (L317-325).
  INTERPRETATION: the position could be left with no exit order from this path and, where the cancels took effect, no
  resting legs, until A12's stuck-EXITING check returns the trade to OPEN after the timeout (ORC L1543-1545; 30 minutes
  at the committed value, SYS L474). Whether such a response occurred: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S041, P4-S042, P4-S140. A malformed answer is a fetch failure in substance, but
  reaches the "flat" branch, against "caller errs toward flattening".
- Result and classification: ISSUE, with a MATCH part (a genuine empty net list skips the flatten as IS-202 and
  IS-257 intend). KNOWN DEFECT considered: (a) holds (the None fallback to the local quantity); (b) holds for a
  non-dict response (it always becomes 0); (c) not established (the form of such a server answer is not established)
  and fails for the wiring (structure_exit_enabled false); not given.
- Severity or impact: latent (switch setting and a server answer not established). Not minor: it bears on an exit
  order and an unprotected position.
- Owner: A11 (SEM's reading of the answer); A04 (get_positions' [] for an unexpected response, A04 RD-05 kept); A12
  (stuck-EXITING resolution, pointer).
- Cross-reference: P4 AP-05; R-10 (A04 RD-05, A11 side); XF-09; P4-S185 (b) in XF-38.
- Depends on: none.
- Rama: no.

##### XF-06 — The flatten quantity is the symbol's net MIS quantity at the broker, preferred to the trade's (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 6.2; the break exit, step 3 (`_flatten_one` quantity).
- Issue category (and categories examined): logic; flow and state (categories examined: intended against actual,
  logic, flow and state, consistency across components).
- Intended behaviour and source: "qty prefers broker truth" (IS-202, SEM L415); SE1 "MIS / LIMIT_TRIPLE static-leg
  trades ONLY" (IS-187); the trade lookup itself anticipates more than one open LIMIT_TRIPLE trade per symbol and
  uses the first (SEM L249-253, log text "open LIMIT_TRIPLE trades for %s; using first").
- Actual code path: SEM L420 (`held_qty = self._broker_mis_qty(symbol)`), L428-429 (`use_qty = held_qty if held_qty > 0
  else local_qty`), L629-631 (the first position row with the symbol and product MIS); SEM L242-254 (first match).
- Actual behaviour and effective value: FACT: the quantity is the broker's net MIS quantity for the symbol, used even
  when larger than the trade's qty_filled; only the first matching trade is marked EXITING (L192, L254, L317).
  INTERPRETATION: with two open LIMIT_TRIPLE trades on one symbol, the flatten would close both positions while the
  second trade stays OPEN with its own resting SL and TGT live, which could then fill and open a reverse position.
  FACT: `abs()` drops the broker quantity's sign (L631) and the side comes from the local direction (L434), as the
  parity note intends ("live qty is signed, paper qty already abs — abs() covers both", IS-208, SEM L621-623).
  INTERPRETATION: where the symbol's net MIS position is opposite to the trade's direction (possible in the multi-trade
  case, for example a LONG and a SHORT trade on one symbol, or with a position the system did not open), the flatten
  adds that quantity in the same direction as the position instead of closing it.
- Evidence and reasoning: lead: P4-S043, P4-S181 (the abs() clause). The single-trade case does what IS-202 says; the multi-trade case, which
  the code anticipates at L249-253, is not reconciled with the per-symbol quantity.
- Result and classification: ISSUE, with MATCH parts (MATCH for one trade per symbol; weakness of logic for the case the
  code anticipates). KNOWN DEFECT not considered: (a) fails (no mechanism for the multi-trade case).
- Severity or impact: latent (switch setting and two open trades on one symbol). Not minor: it bears on exit orders.
- Owner: A11.
- Cross-reference: P4 AP-06; XF-03.
- Depends on: none.
- Rama: no.

##### XF-07 — The flatten's buffer is the literal EMERGENCY_EXIT_BUFFER_PCT, not capital.emergency_exit_buffer_pct (ISSUE, with MATCH parts, latent; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.2 and 6.10; the flatten price (Q8 for capital.emergency_exit_buffer_pct).
- Issue category (and categories examined): intended against actual; consistency across components (categories
  examined: intended against actual, logic and calculation (units, ticks, signs), consistency across components).
- Intended behaviour and source: "FIX-181: default buffer past LTP for a marketable-LIMIT emergency/kill exit ...
  Overridable via capital.emergency_exit_buffer_pct" (IS-215, PM L119-123); the key's comment "emergency/kill exits
  use marketable LIMIT (LTP ± 1%)" (SYS L206); the loader field `emergency_exit_buffer_pct: float = 0.01` with the
  check ">= 0 and < 0.10" (CL L351, L374-379).
- Actual code path: SEM imports the constant (L62) and calls `marketable_limit_price(exit_side, ltp,
  EMERGENCY_EXIT_BUFFER_PCT, tick)` (L438); PM L124 (`EMERGENCY_EXIT_BUFFER_PCT = 0.01`), L127-153 (fraction; SELL
  rounds down, BUY rounds up); main.py L3817-3831 passes no buffer to SEM (only `sl_limit_offset_pct`, L3829-3830).
- Actual behaviour and effective value: FACT: the configured key does not reach this path; the constant (0.01, a
  fraction) and the committed key (0.01, SYS L206) are equal, so at the committed values the price is the same.
  Production value of the key: UNKNOWN / NOT ESTABLISHED. MATCH parts: units agree (both fractions); the price is
  rounded away from the touch on the exit side (PM L149-152); the tick is SEM's `_tick_for` from the same instrument
  cache the adapter uses (main.py L3824), DEFAULT_TICK 0.05 on a miss (SEM L647-656).
- Evidence and reasoning: lead: P4-S044, P4-S045. A configured value other than 0.01 would not reach the structure
  exit's flatten, against "Overridable via capital.emergency_exit_buffer_pct".
- Result and classification: ISSUE, with MATCH parts (FACT; INTERPRETATION for the effect). KNOWN DEFECT considered:
  (a) holds (the configured key and the "Overridable" route exist); (b) holds (a non-default key never reaches SEM);
  (c) fails (the structure exit is not built at the committed value, and the committed key equals the constant);
  not given.
- Severity or impact: latent (needs structure_exit_enabled true and a key value other than 0.01).
- Owner: A11 (SEM's choice of the constant); A02 (the key, A02 K-07 kept); A09 (the constant and helper, A09 PD-20
  kept); A04 (the snap rule, A04 CS-10 kept); A01 (main.py arguments).
- Cross-reference: P4 AP-07; L1-011 (A02 K-07, emergency-buffer part); L1-086 (A09 PD-20); L1-045 (A04 CS-10, A11
  builder's tick source); XF-47 (the SL offset key, which does reach SEM).
- Depends on: none.
- Rama: no (Rama's legacy statement on A02-11 is recorded OPEN; no legacy intent is inferred).

##### XF-08 — The flatten order is tracked before its orders row is inserted (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 6.2, 6.8 and 6.11; the break exit, step 3 (track, then INSERT OR IGNORE of the 'EOD' row).
- Issue category (and categories examined): flow and state; weakness (categories examined: intended against actual,
  flow and state, failure handling, consistency across components, weakness).
- Intended behaviour and source: "Persist the EOD exit leg (best-effort; mirrors eod_squareoff)" (IS-204, SEM
  L479); "Hand off to order_monitor (leg='EOD')" (IS-203). The EOD square-off also tracks before it inserts
  (orders/eod_squareoff.py L1314 then L1336; L1673 then L1686).
- Actual code path: SEM L462-477 (`order_monitor.track(..., leg="EOD")`), then L479-501 (INSERT OR IGNORE with status
  'OPEN', qty_filled 0, avg_fill_price NULL); OM.update_order_status L736-752 (`UPDATE orders ... WHERE order_id = ?`).
- Actual behaviour and effective value: FACT: the order is in the monitor's watch before its row exists; a status event
  published by the poll thread before the INSERT commits updates no row (0 rows, no error), and the INSERT then writes
  'OPEN' and qty 0 for an order that may already be filled; the store's rehydration query selects 'OPEN' rows (SS
  L1074-1075). Runtime timing: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S052. The order of the two steps mirrors the EOD square-off as the comment says
  (MATCH part); the window it leaves is a flow-and-state weakness the code demonstrates.
- Result and classification: ISSUE, with MATCH parts. KNOWN DEFECT not considered: (a) fails (no mechanism orders the
  event after the INSERT).
- Severity or impact: latent (switch setting; timing not established). Not minor: it bears on a stored order status
  and on restart (XF-31).
- Owner: A11 (SEM's order of steps); A04 (the monitor's poll, call side); A12 (the EOD square-off's same order,
  pointer only).
- Cross-reference: P4 AP-09; XF-31; P4-S185 (c) in XF-38.
- Depends on: none.
- Rama: no.

##### XF-09 — The flatten's fill closes no trade: the order is not in the placer's fill map, and the trade stays EXITING until A12's stuck-EXITING check (ISSUE, latent; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.2, 6.4 and 6.8; the end of a structure exit: the flatten's OrderFilled, the dispatcher, the
  close and the handoff to A12.
- Issue category (and categories examined): intended against actual; flow and state; consistency across components
  (categories examined: all six).
- Intended behaviour and source: "Hand off to order_monitor (leg='EOD') so the fill flows through to close the trade —
  identical to the EOD squareoff exit path" (IS-203, SEM L460-461). Contradictory source: OP's leg taxonomy says
  "EOD is reserved for eod_squareoff-originated tracks; it is a valid value today even though eod_squareoff does not
  currently populate _fill_map" (IS-220, OP L403-404); the rehydration docstring names the outcome of a missing
  entry: "_handle_exit_fill is never called and the trade never closes in DB (release_used + PositionClosed never fire
  either)" (IS-236, OP L778-782). A12's check is described for HARD_KILL and emergency flattens (IS-252, ORC
  L1504-1505), not for the structure exit.
- Actual code path: SEM L97-140 (no reference to the placer), L462-477 (track only); MON L999-1012 (OrderFilled);
  OP._on_order_filled L1774-1780 (no entry: `return`); OM status handler L148-171 (updates the 'EOD' row); ORC
  `_check_stuck_exiting` L1500-1551 (`stuck_exiting_timeout_minutes`, L1524; flat → `_check1_manual_close`,
  L1540-1542; held → `_resume_exiting_to_open`, L1543-1545).
- Actual behaviour and effective value: FACT: SEM never writes OP's `_fill_map`; the flatten's OrderFilled finds no
  entry and returns, so no close_trade, no release_used and no PositionClosed follow in this code; the trade stays
  EXITING. INTERPRETATION (pointer to A12): after the timeout (committed 30 minutes, SYS L474, FACT about the file) the
  reconciler finds the broker flat and closes the trade through CHECK1 as CLOSED_MANUAL ("CLOSED_MANUAL + release
  capital + cancel orphan SL/TGT", ORC L1510-1511), not with a structure-exit reason, and the capital stays committed
  until then. After a restart the same order may close the trade as EOD_SQUAREOFF instead (XF-31).
- Evidence and reasoning: lead: P4-S050, P4-S051, P4-S139, P4-S140, P4-S191 (SQ-1, allocation note carried unchanged).
  The comment at SEM L460-461 is not borne out within one process.
- Result and classification: ISSUE (intended against actual against IS-203; the sources conflict, and the code
  follows IS-220's description of EOD tracks). KNOWN DEFECT considered: (a) holds (the hand-off to the monitor with
  leg 'EOD' is the mechanism meant to close the trade, L460-473); (b) holds (with no fill-map entry the fill always
  returns at OP L1778-1780); (c) fails (structure_exit_enabled false as committed); (d) holds (no source states the
  structure exit's flatten is to be finished by the reconciler; IS-220 describes EOD square-off tracks only);
  not given.
- Severity or impact: latent (switch setting). Not minor: it bears on the close, the stored status, the closure
  classification and a capital figure (release delayed until A12's check).
- Owner: A11 (SEM's hand-off; the receiving side at OP L1774-1780 as A11 audits it under FH-02); A12 (stuck-EXITING
  resolution, CHECK1 classification, costs and release: pointer only).
- Cross-reference: P4 AP-10; P4 AP-40 (the comment as intent source); XF-31; XF-48; P4-S191 (allocation note).
- Depends on: none (the end of a structure exit is the allocation note P7-S126 / P4-S191, carried unchanged; P7-S132 SQ1 shares the receiving-side mechanism OP L1775-1780, see XF-48). (corrected at check: AU4 check A, XF-09; AU4 check G point 3; RESOLUTION 6 (AU4), 9.1) Draft wording: «P7-S132 (OPEN FOR RAMA): the receiving-side fact (an exit order with no fill-map entry is closed only through A12's CHECK1 as CLOSED_MANUAL) is the one P7-S132 SQ1 names; whether it is followed in A11 or A12 is not decided here.»
- Rama: whether the structure exit's flatten was meant to close the trade itself is stated only by IS-203; a
  question is drafted in section 8 (not asked).

##### XF-10 — The break alert is sent whatever the flatten's outcome, and a failed send leaves no log line (ISSUE, latent)
- Area and flow: STUDY 6.2; the break exit's alert (A14 owns the notifier; call side).
- Issue category (and categories examined): failure handling; weakness (operator awareness) (categories examined:
  intended against actual, flow and state, failure handling, weakness).
- Intended behaviour and source: the alert is "best-effort" (SEM L330); its body states the sequence "EXITING → cancel
  SL/TGT → marketable flatten" (SEM L342). No source states that the alert reports the flatten's outcome.
- Actual code path: SEM._exit_on_break L327-347: `_flatten_one` (L328) returns None in every case; the alert follows
  unconditionally when a notifier is wired (L331-345); `except Exception: pass` (L346-347).
- Actual behaviour and effective value: FACT: the WARNING alert is sent after every exit that passed the mark,
  including when the flatten was skipped (broker read as flat, L421-426; no quantity, L430-432) or its order failed
  (CRITICAL log only, L454-458); the body does not distinguish these; a failed send leaves no log line. INTERPRETATION:
  the operator may read "marketable flatten" for an exit that placed no order.
- Evidence and reasoning: lead: P4-S033, P4-S034. SEM L327-347, L412-458.
- Result and classification: ISSUE (a failure-handling weakness the code demonstrates; intent for an outcome-aware
  alert is not established, but the body's text asserts a flatten that may not have happened). KNOWN DEFECT not
  considered: (a) fails (no mechanism reports the outcome).
- Severity or impact: latent (switch setting). Not minor: it bears on operator alerts and the detection of an
  unprotected position.
- Owner: A11 (SEM's alert); A14 (the notifier, call side).
- Cross-reference: P4 AP-11; XF-05; XF-32.
- Depends on: none.
- Rama: no.

##### XF-11 — The trail compares with the stored stop and writes nothing, so a later, lower zone can lower the broker stop (ISSUE, latent; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.3; the structure trail (ACTION A): the stop it compares with, the only-tighten guard, what is
  recorded after a modify.
- Issue category (and categories examined): intended against actual; logic; flow and state (categories examined: all
  six).
- Intended behaviour and source: "ONLY-TIGHTEN : LONG new_sl > current_sl · SHORT new_sl < current_sl" (IS-186,
  SEM L23); "SE6 -- Tighten-only (never widens risk)" (IS-192, SEM L39); "SE6: ONLY-TIGHTEN — never widen risk"
  (IS-205, SEM L539); "The live static SL leg row (order_id + current trigger/limit)" (IS-207, SEM L603-604);
  the test "test_action_a_static_support_no_redundant_modify" states "current SL == new_sl 97.8 → strict > fails" and
  expects no modify (IS-257, tests/unit/test_structure_exit_manager.py L229-235), which presumes that the stored
  stop is the trailed one.
- Actual code path: SEM._trail_sl L514-598: `sl_row = self._get_sl_leg(trade_id)` (L531), `current_sl =
  float(sl_row["trigger_price"] or sl_row["price"] or 0.0)` (L535), guards L540-543, modify L568-571, on success only the
  debounce map and an INFO log (L579-589); no write of the orders row. Search: no non-test code writes an orders row's
  trigger_price (`SET.*trigger_price`, `trigger_price *= *?`, section 1.1).
- Actual behaviour and effective value: FACT: after a successful modify the orders row keeps the trigger it was placed
  with; the next candle's guard compares the new zone's stop with that stored value, not with the stop now at the
  broker. INTERPRETATION: for a LONG, if a later candle selects a zone whose stop is above the stored (original) stop but
  below the last trailed stop, the guard passes and the modify lowers the broker stop, widening risk; the SHORT mirror
  raises it. With a static zone the same modify is sent again on every new candle, since the stored stop stays below
  the proposed one (contrast the test's expectation above). The INFO log's "old_sl" is the stored value, not the
  broker's. Committed: not built (SYS L634).
- Evidence and reasoning: lead: P4-S059, P4-S070, P4-S071. SEM L531-543, L568-589; search of writers (section 1.1).
- Result and classification: ISSUE (intended against actual against IS-192/021). KNOWN DEFECT considered: (a)
  holds (the only-tighten guard, L540-543); (b) holds (no write of the stored trigger after a modify, so the guard
  always compares with the placed stop; the outcome follows whenever such a zone sequence occurs); (c) fails
  (structure_exit_enabled false as committed); (d) holds (every source found says tighten-only); not given.
- Severity or impact: latent (switch setting and a zone sequence). Not minor: it bears on a protective order.
- Owner: A11.
- Cross-reference: P4 AP-12; XF-12; XF-45.
- Depends on: none.
- Rama: no.

##### XF-12 — The trail reads the oldest qualifying SL row; EXPIRED is not excluded and superseded_by is not read (ISSUE, latent; runtime part UNKNOWN; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.3 and 6.9; the trail's SL row (`_get_sl_leg`) and the trail's lack of a check on a leg being
  replaced by another path.
- Issue category (and categories examined): logic; consistency across components (categories examined: intended
  against actual, logic, flow and state, consistency across components, weakness).
- Intended behaviour and source: "The live static SL leg row" (IS-207); the status sets are said to "mirror the
  existing call sites verbatim" (IS-196, SEM L72-74); the schema's replacement chain: "when a trail SL update
  creates a new SL order at the broker, the old SL row stays (status=CANCELLED) but its superseded_by points to the new
  SL's order_id" (IS-261, core/schema.sql L308-310); OP's terminal set includes EXPIRED (OP L432-437,
  IS-222), as does SEM's own resting-exit query (SEM L76, L372).
- Actual code path: SEM._get_sl_leg L602-618 (`... AND leg = 'SL' AND status NOT IN ('CANCELLED','COMPLETE',
  'REJECTED','FAILED') ORDER BY placed_at LIMIT 1`); orders status CHECK (core/schema.sql L343-346: EXPIRED allowed,
  REJECTED not a stored value); superseded_by L364 (no writer found, section 1.1).
- Actual behaviour and effective value: FACT: with more than one SL row not in the four statuses (an EXPIRED one, or one
  whose stored status lags the broker), the trail takes the oldest and modifies that order; SEM excludes EXPIRED in its
  cancel query (L372) but not here. FACT: SEM holds no lock shared with other paths that place or replace an SL (its
  RLock guards only the debounce map, L520, L580). INTERPRETATION: the modify can then target a dead order (refused,
  WARNING "structure_exit.modify_failed", L590-598, no retry beyond the next candle) while the live SL is never
  trailed. Whether a trade ever had two qualifying SL rows: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S059, P4-S060. SEM L72-76, L369-374, L602-618; schema L343-346, L364.
- Result and classification: ISSUE (consistency across components and within SEM; weakness of logic), runtime part
  UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT considered: (a) holds (the status filter and ORDER BY are the mechanism for
  picking the live leg); (b) not certain (it fails only when an older qualifying row exists, which is not established);
  (c) fails (switch setting); not given.
- Severity or impact: latent (switch setting; multiplicity not established). Not minor: it bears on a protective order.
- Owner: A11 (the read); A03 (the schema chain and multiplicity, A03 R-14 UNKNOWN kept); A10 (multiplicity at
  placement, pointer).
- Cross-reference: P4 AP-13; R-07 (A03 R-14, added side, disposition in AU3); XF-11; P4-S185 (d) in XF-38.
- Depends on: none.
- Rama: no.

##### XF-13 — The trail's limit can come out 0.0 and is not checked before the modify (ISSUE, latent; runtime part UNKNOWN)
- Area and flow: STUDY 6.3 and 6.11 (C11); the trail's limit price and the modify (A09's helper and A04's modify: call,
  arguments and contract).
- Issue category (and categories examined): logic and calculation (ticks, rounding); failure handling (categories
  examined: intended against actual, logic and calculation, failure handling, consistency across components).
- Intended behaviour and source: the helper's docstring: "Positive limit price snapped to a valid `tick_size`
  multiple. Always > 0 for a positive trigger, satisfying the adapter's 'price > 0 for SL' check" (PM L188-190,
  IS-262); the trail's own guards are described as "root-cause, NOT broker-rejection reliance" (SEM L22).
- Actual code path: SEM L564-571 (`new_limit = calc_sl_limit_price(exit_side, new_sl, self._sl_limit_offset_pct,
  tick_size=tick)` outside the try; then `modify_order(order_id, price=new_limit, trigger_price=new_sl, symbol=symbol)`);
  PM L208-213 (SELL: trigger × (1 − offset) rounded down); ZA.modify_order L1109-1114 (a price not > 0 is not snapped)
  and L1131-1137 (sent as given).
- Actual behaviour and effective value: FACT: for a SELL stop at about one tick (below about 0.0503 at offset 0.005
  and tick 0.05) the rounded-down limit is 0.0; SEM does not check it and sends price 0.0 with the trigger. The offset
  is capital.sl_limit_offset_pct, passed by main.py (L3829-3830; committed 0.005, SYS L204; loader check ">= 0 and <
  0.10", CL L357-363), so the helper's offset ValueError cannot arise from the committed loader. A ValueError from the
  helper (trigger <= 0) is outside the try and ends in on_1m_close's catch-all ERROR log (SEM L179-185); the guards make
  new_sl > 0 for a LONG (L540). The broker's answer to price 0.0: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S064, P4-S065. The helper's "Always > 0" fails at the smallest triggers (A09's
  record); A11's side is the absence of any check before the modify.
- Result and classification: ISSUE (weakness of calculation guarding, A11 side), runtime part UNKNOWN / NOT
  ESTABLISHED. KNOWN DEFECT not considered for the A11 side: (a) fails (no check exists); the helper's own condition is
  A09's (A09 PD-04 kept).
- Severity or impact: latent (switch setting and a stop at about one tick).
- Owner: A11 (the call and the absent check); A09 (the helper, A09 PD-04 kept); A04 (modify's snap and wire, A04 OA-12
  kept).
- Cross-reference: P4 AP-14; R-15 (A09 PD-04, added side, disposition in AU3); L1-033 (A04 OA-12, A11 side in XF-45);
  P4-S185 (e) in XF-38.
- Depends on: none.
- Rama: no.

##### XF-14 — The trail's debounce map is never pruned, and candles without a ts share the key "" (ISSUE, with a MATCH part; minor for the map's growth, latent for the "" key)
- Area and flow: STUDY 6.3 and 6.11 (H30, H31); the per-candle debounce.
- Issue category (and categories examined): weakness; flow and state (categories examined: intended against actual,
  flow and state, weakness).
- Intended behaviour and source: "Debounce: at most ONE SL move per (trade, candle) — Action A only" (IS-186, SEM
  L25); "the per-candle debounce map is in-memory and naturally re-derives on boot" (IS-193, SEM L40-42).
- Actual code path: SEM L138 (map created), L520-522 (read under the RLock), L579-581 (written only after a
  successful modify); `_candle_ts` L658-665 ("" when the candle has no ts). The three lines are the only occurrences
  of the map's name in SEM (search).
- Actual behaviour and effective value: FACT: no entry is ever removed; one entry per trailed trade accumulates for
  the process's life. FACT: a candle without ts gives the key ""; after one successful move on such a candle every
  later ts-less candle is debounced for that trade. FACT: the committed candle store always sets ts on real and
  synthetic candles (CS L325, L343). The map is in memory and empty after a restart, as IS-193 says (MATCH part).
- Evidence and reasoning: lead: P4-S055, P4-S056. SEM L138, L520-522, L579-581, L658-665; CS L325, L343.
- Result and classification: ISSUE, with a MATCH part (in-memory, re-derived on boot, as stated). KNOWN DEFECT not
  considered: (a) fails (no pruning mechanism; no ts-less candle source at the baseline).
- Severity or impact: minor for the map's growth (basis: one string entry per trailed trade, read only by the same
  trade's debounce compare; it changes no protective order, exit, close, stored status or capital figure, and the
  structure exit is not built at the committed values); latent for the "" key (needs a candle source without ts, not
  the committed candle store, and the switch setting).
- Owner: A11.
- Cross-reference: P4 AP-15; XF-45.
- Depends on: none.
- Rama: no.

##### XF-15 — structure_exit.sl_buffer_pct is not tied to sr_detector.sl_buffer_pct, and neither sl_buffer_pct nor break_buffer_pct is range- or sign-checked (ISSUE, latent)
- Area and flow: STUDY 6.1 and 6.10 (H29; Q8 for the structure_exit keys); the constructor's reads and the loader.
- Issue category (and categories examined): consistency across components; weakness (input validation) (categories
  examined: intended against actual, logic (units, signs), consistency across components, weakness).
- Intended behaviour and source: "sl_buffer_pct: 0.2 # SL-to-structure buffer (LONG below support.band_low / SHORT above
  resistance.band_high) — match Phase A" (IS-212, SYS L635) and the loader's "(match Phase A)" (CL L1589);
  "break_buffer_pct: 0.0 # extra margin beyond the band for a confirmed break (0 = any close past)" (IS-213, SYS
  L636); the Phase A key "sr_detector.sl_buffer_pct: 0.2 # structure SL beyond the broken level by this %" (SYS L540).
- Actual code path: CL StructureExitConfig L1587-1607 (validators only for min_zone_confidence, L1595-1600, and
  break_strong_close_frac in [0, 1], L1602-1607); SEM L127-134 (`float(getattr(...))`, no checks); SEM L526-528 (stop
  from sl_buffer_pct / 100), L287-292 (break from break_buffer_pct / 100); CL L1211 (sr_detector.sl_buffer_pct, a
  separate field); main.py L3610 (A08's retest takes `_sr_cfg.sl_buffer_pct`).
- Actual behaviour and effective value: FACT: the two sl_buffer_pct keys are separate fields, both 0.2 in the
  committed file (SYS L540, L635; FACT about the file); nothing ties them. FACT: a negative sl_buffer_pct would put a
  LONG's stop above band_low (and a SHORT's below band_high), and a negative break_buffer_pct would confirm a break with
  the close inside the band (XF-16); both pass the loader and SEM. Units: both are percentages (divided by 100),
  matching the comments. Production values: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S013, P4-S058, P4-S168, P4-S181. The comments state a direction ("below", "above",
  "beyond the band") that no check enforces, and a tie ("match Phase A") that no code makes.
- Result and classification: ISSUE (consistency across components; input-validation weakness against the stated
  direction). KNOWN DEFECT not considered: (a) fails (no tie and no check exist).
- Severity or impact: latent (needs a key value other than the committed ones and the switch setting).
- Owner: A02 (the keys and loader, A02 K-22 kept); A08 (the Phase A key and the sr_detector block's checks, A08 VO-11 and
  XW-01 kept); A11 (SEM's reads, SEM L127-134).
- Cross-reference: P4 AP-16; L1-014 (A02 K-22); L1-076 (A08 VO-11); L1-078 (A08 XW-01); R-23 (A02 K-66); XF-16.
- Depends on: none.
- Rama: no.

##### XF-16 — Candle inputs are not checked: synthetic candles drive the trail and, with a negative break_buffer_pct, could confirm a break; a NaN close passes the trail's wrong-side guard when the quote fails (ISSUE, with an UNKNOWN part, latent)
- Area and flow: STUDY 6.2, 6.3 and 6.12; the 1-minute close callback's input (A05's CandleData; call and use only).
- Issue category (and categories examined): weakness (input handling); intended against actual (categories examined:
  intended against actual, logic, consistency across components, weakness).
- Intended behaviour and source: "Break = a 1-MINUTE candle CLOSE beyond the band (+ optional strong close). NEVER an
  LTP touch / wick" (IS-189, SEM L32-33); the candle store's "FIX-020: Synthetic flat candles for silent tokens",
  marked `is_synthetic=True` (IS-253, CS L331, L345). No source states whether the structure exit should act on
  synthetic candles.
- Actual code path: SEM._process_close L187-225 and _is_confirmed_break L281-298 (no read of `is_synthetic`; no
  occurrence in SEM, search); CS L331-347 (open = high = low = close = previous close); sr_detector/retest_confirm.py
  L133-135 (a flat bar is "strong" when close >= high for is_long, close <= low otherwise).
- Actual behaviour and effective value: FACT: for a synthetic LONG candle the zone is selected with `band_low < close`
  (L264-266), so `close < band_low * (1 - buf)` cannot hold for buf >= 0 (committed 0.0, SYS L636); with a negative
  break_buffer_pct (unchecked, XF-15) it can, and the flat bar passes the strong-close test, so a synthetic candle,
  which records no trade, would confirm a break (symmetrically for SHORT). FACT: synthetic candles carry their own
  minute ts and so pass the debounce and drive the trail like real ones; the wrong-side guard then uses the quote, or
  the synthetic close as fallback (L548).
  FACT (candle values): SEM checks no candle value for NaN. A NaN close makes both break tests False (L288-295), so the
  trail runs; the zone is selected on the candle's high (LONG) or low (SHORT) (L214-215) and the proposal and the
  only-tighten test use the band and the stored stop (L526-543); when the quote fails or is not positive, `_ltp`
  returns the close as fallback (L548, L637-645), and for a NaN both `ltp <= new_sl` and `ltp >= new_sl` are False
  (Python float semantics; INTERPRETATION), so the wrong-side guard passes and the modify is sent (L549-571). The
  docstring's intent for the fallback is "so a quote hiccup never blocks a guard" (SEM L635-636); with a NaN close the
  guard is not applied at all. Whether the candle store ever emits a NaN close: UNKNOWN / NOT ESTABLISHED (A05's).
- Evidence and reasoning: lead: P4-S031, P4-S073, P4-S181 (as corrected at the P4 check). A break confirmed on a candle
  with no trades conflicts with SE3's "candle CLOSE" requirement only where the key is set outside its stated
  direction. The NaN case defeats the wrong-side guard that SEM L545-547 describes ("Pre-check; do NOT
  send-and-let-broker-reject").
- Result and classification: ISSUE (latent weakness for the break part and for the NaN-close part), with an UNKNOWN /
  NOT ESTABLISHED part (whether synthetic candles were meant to drive the trail: no source, and no defect is
  demonstrated by the code; whether a NaN close occurs). KNOWN DEFECT not considered: (a) fails (no mechanism
  distinguishes synthetic candles or checks candle values).
- Severity or impact: latent (break part: needs a negative break_buffer_pct and the switch setting; NaN part: needs a
  NaN close from the candle store, a failed or non-positive quote on the same candle and the switch setting). Not minor:
  the NaN part bears on a protective order (a stop moved without the wrong-side check).
- Owner: A11 (the use); A05 (the synthetic candles and the read API, A05 CA-05 and CA-25 kept).
- Cross-reference: P4 AP-17; L1-059 (A05 CA-05, added side, disposition in AU3); R-43 (A05 CA-25, added side,
  disposition in AU3); M2 A05 HA-03 (added side, disposition in AU3); XF-15; XF-44.
- Depends on: none.
- Rama: whether the structure exit was meant to act on synthetic candles is not stated anywhere; a question is drafted in
  section 8 (not asked).

##### XF-17 — An open trade whose symbol has no zone set is passed over without a log line, after a restart or once the set has outlived its TTL (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 6.2 and 6.11 (H31); the zone read (A08's ZoneCache; call and use only).
- Issue category (and categories examined): weakness (operator awareness); flow and state across restart (categories
  examined: intended against actual, flow and state, failure handling, weakness).
- Intended behaviour and source: "SE2 -- HIGH-confidence zones only (min_zone_confidence). No valid zone → DO NOTHING
  (leave the current SL)" (IS-188); "STEP 2.2 — zones (synchronous cache read; miss/expiry → leave SL)" (SEM L203);
  "SE7 -- ... Stateless across restart" (IS-193).
- Actual code path: SEM L204-206 (`zs = self._zone_cache.get(symbol)`; `if zs is None: return`, no log); the cache is
  built empty at boot (main.py L3557-3558) and filled by A08's warmer (A08 FC-11, kept).
- Actual behaviour and effective value: FACT: a miss returns silently on every candle, as SE2 and the comment at L203
  intend (MATCH part). INTERPRETATION: after a restart, an open LIMIT_TRIPLE trade whose symbol the warmer has not
  stored gets no trail and no break exit, with no log line, until a set is stored (A08 FC-11: the warmer is fed by
  signal arrivals and the re-warm of symbols already cached); the same whenever a set has outlived the TTL (committed
  1800 s, SYS L537, FACT about the file). The resting SL and TGT legs keep protecting the trade meanwhile.
- Evidence and reasoning: lead: P4-S024, P4-S174. SEM L203-206; main.py L3557-3558.
- Result and classification: ISSUE, with MATCH parts (doing nothing on a miss MATCHES SE2; the silent, possibly
  lasting inactivity after a restart is a weakness of operator awareness the code demonstrates, against SE7's
  "stateless across restart"). KNOWN DEFECT not considered: (a) fails (no mechanism reports or re-warms for open trades
  in SEM).
- Severity or impact: latent (switch setting).
- Owner: A11 (SEM's silent return); A08 (the cache's fill and TTL, A08 FC-05, FC-06, FC-11 and FC-24 kept).
- Cross-reference: P4 AP-18; L1-073 (A08 FC-05, UNKNOWN kept); L1-074 (A08 FC-06); L1-075 (A08 FC-11); R-45 (A08
  FC-24); XF-43.
- Depends on: none.
- Rama: no (Rama's legacy statement on A08-31, positions open at a restart, is recorded OPEN).

##### XF-18 — A get_trade exception escapes the exit-fill dispatch: no close, no redelivery, and the leg stays watched (ISSUE)
- Area and flow: STUDY 6.4, 6.5 and 6.11 (H32); the exit-fill handler's trade read and the exception route through
  A04's event bus and monitor (call sites only).
- Issue category (and categories examined): failure handling; flow and state (categories examined: all six).
- Intended behaviour and source: the handler's failure policy: "get_trade returning None is unrecoverable: log
  CRITICAL and return (no close, no release). Reconciler is the backstop ... release_used, publish, unregister failures
  are logged but not re-raised" (IS-226, OP L2284-2292); OM's handler explains why it swallows: "a DB write failure
  must not crash order_monitor (EventBus propagates subscriber exceptions back to the publisher)" (IS-237, OM
  L149-153). No source states the behaviour for an exception from the trade read.
- Actual code path: OP._handle_exit_fill L2294-2296 (map entry popped first), L2314 (`self._om.get_trade(trade_id)`
  outside any try); OM.get_trade L756-761 (`fetch_one`); EV.publish L325-345 (logs the subscriber error and raises
  EventDispatchError to the publisher); MON._handle_complete L992 (transition, which publishes OrderStatusChanged
  first), L999-1012 (publish, not in a try), L1020 (untrack, skipped); MON L623-630 (`log.exception`
  "order_monitor.process_order_failed"); MON L1250-1262 (a later COMPLETE -> COMPLETE is refused with a DEBUG line) and
  L993-994 (return).
- Actual behaviour and effective value: FACT: an exception from the trade read leaves the trade OPEN, PARTIAL or
  EXITING with no close, no release_used and no PositionClosed, and the OCO sibling uncancelled; the fill-map entry is
  already gone; the monitor does not publish the fill again and never untracks the leg, which is polled each cycle
  until a restart with no WARNING after the first cycle. The leg's orders row carries the COMPLETE status the earlier
  OrderStatusChanged wrote (XF-22). Runtime occurrence: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S080, P4-M01. OP L2294-2320; EV L325-345; MON L992-1020, L623-630, L1250-1262. Of
  the handler's steps before the close, only the trade read can raise on a database error: L2299 is a validated map
  lookup (`_VALID_LEGS`, OP L520-524), L2340-2341 convert the monitor's always-numeric figures (MON L989-990), and the
  costing call is in a try (L2346-2360).
- Result and classification: ISSUE (failure handling; the handler's stated policy covers a missing trade but not an
  exception, and the exception reaches the monitor, which OM's own text names as the hazard). KNOWN DEFECT not
  considered: (a) fails (no mechanism handles the exception in the handler).
- Severity or impact: not minor: a filled exit leaves the trade open in the database with capital committed and a
  sibling leg live, and recovery rests on A12's reconciliation; occurrence depends on a database error at that moment.
- Owner: A11 (the handler's unguarded read); A04 (the monitor loop and redelivery, call site only); A10 (OM.get_trade,
  call only); A12 (the backstop, pointer).
- Cross-reference: P4 AP-19; XF-22; XF-32; P4-M01.
- Depends on: P7-S132 (OPEN FOR RAMA): SQ3 names this route (an exception escaping the exit-fill handler ends in A04's
  monitor loop with no redelivery); whether the loss of redelivery is examined at A04, A10 or A11 is not decided here.
- Rama: no intent question; the placement of the redelivery question is P7-S132 (OPEN FOR RAMA), not answered here.

##### XF-19 — The exit-leg branches of the partially-terminated and status handlers remove the entry and log only (ISSUE, with MATCH parts)
- Area and flow: STUDY 6.4 and 6.7 (B7); FH-03, the exit-leg branches of A10's handlers (A11 audits these branches
  only).
- Issue category (and categories examined): failure handling; flow and state (categories examined: intended against
  actual, flow and state, failure handling, consistency across components, weakness).
- Intended behaviour and source: "Only handle entry legs; exit legs are logged and skipped" (OP L1817) and "Exit-leg
  terminal statuses (SL/TGT/EOD) are logged and skipped: those legs have different capital accounting (release_used, not
  commit/release reservation) and are outside scope of FIX-017 / FIX-028" (IS-225, OP L1931-1933). No source states
  what should follow for the trade when an exit leg ends without a full fill.
- Actual code path: OP._on_order_partially_terminated L1809-1829 (pop L1810-1811; exit leg: WARNING
  "order_placer.partial_terminated_exit_leg_skipped" with trade, leg, reason and qty, L1818-1829); OP._on_order_status_changed
  L1938-1959 (statuses CANCELLED, REJECTED, FAILED, EXPIRED, L1939; pop L1943-1944; exit leg: WARNING
  "order_placer.terminal_status_exit_leg_skipped", L1948-1958).
- Actual behaviour and effective value: FACT: both branches remove the map entry and log WARNING only: no trades write,
  no re-protection, no release, no alert. INTERPRETATION: an SL or TGT that part-fills and then ends leaves the trade's
  stored quantity above the position and the remainder without that leg; an SL that ends unfilled (cancelled at the
  broker, or rejected and mapped to FAILED, XF-21) leaves the position without its stop; detection is left to A12's
  reconciliation. Runtime occurrence: UNKNOWN / NOT ESTABLISHED (XF-37).
- Evidence and reasoning: lead: P4-S081, P4-S082, P4-S084, P4-S127, P4-S128, P4-S129. OP L1809-1829, L1938-1959.
- Result and classification: ISSUE, with MATCH parts (the branches log and skip as their texts say: MATCH; nothing in
  A11's code handles the trade's state or alerts the operator when a protective leg ends unfilled or part-filled: a
  failure-handling weakness the code demonstrates). KNOWN DEFECT not considered: (a) fails (no mechanism).
- Severity or impact: not minor: it bears on the detection of an unprotected position and on operator awareness.
- Owner: A11 (the exit-leg branches, FH-03); A10 (the handlers' entry side, not audited here); A12 (reconciliation,
  pointer).
- Cross-reference: P4 AP-20; FH-03; XF-21; XF-37.
- Depends on: none.
- Rama: no.

##### XF-21 — A Kite REJECTED exit leg reaches OP as FAILED, and a Kite EXPIRED one not at all, although OP's handler lists EXPIRED (ISSUE, latent; runtime part UNKNOWN; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.7 (B7); A04's status mapping as it reaches A11's exit-leg branch (call and contract only).
- Issue category (and categories examined): consistency across components (categories examined: intended against
  actual, flow and state, consistency across components, failure handling).
- Intended behaviour and source: OP's status handler acts on "CANCELLED", "REJECTED", "FAILED", "EXPIRED" (OP L1939);
  the monitor's own comment names EXPIRED as a reason it may publish: `reason=osm_state,  # "CANCELLED" | "FAILED" |
  "EXPIRED"` (IS-245, MON L1049).
- Actual code path: MON L770-790 (Kite REJECTED → `_handle_terminal(entry, "FAILED")`, L782-783; any status outside the
  five sets, EXPIRED included, → WARNING "order_monitor.unknown_status" only, L785-790); MON status sets L85-89.
- Actual behaviour and effective value: FACT: a rejected exit leg reaches OP as FAILED and goes through XF-19's branch;
  an EXPIRED one is never transitioned, published or untracked: it is polled each cycle with a WARNING, its map entry
  and row keep their last values. Whether Kite reports EXPIRED for these orders: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S083, P4-S130, P4-S193 (SQ-3, allocation note carried unchanged). MON L782-790,
  L1049; OP L1939.
- Result and classification: ISSUE (consistency across components: OP and the monitor's comment expect EXPIRED, the
  mapping never yields it), runtime part UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT considered: (a) holds (OP's branch for
  EXPIRED); (b) holds (it can never receive EXPIRED); (c) not established (the broker's use of EXPIRED for these
  orders is not established); not given.
- Severity or impact: latent (needs a broker answer, EXPIRED, not established). Not minor: it bears on the detection
  of an ended protective leg.
- Owner: A04 (the mapping); A11 (the exit-leg branch, FH-03).
- Cross-reference: P4 AP-22; XF-19; XF-29; XF-37; P4-S193 (allocation note).
- Depends on: none.
- Rama: no.

##### XF-22 — OM writes an exit leg's orders row with no status predicate, and a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL was seen; nothing writes the fill afterwards (ISSUE; KNOWN DEFECT contested; runtime part UNKNOWN)
- Area and flow: STUDY 6.4 and 6.8; FH-04 (OM._on_order_status_changed as it applies to exit-leg orders rows, D-52 D1),
  with the monitor's event content as consumed (A04's).
- Issue category (and categories examined): intended against actual; flow and state; consistency across components
  (categories examined: all six).
- Intended behaviour and source: OM: "Persist the broker-reported status snapshot to the orders table" (IS-237, OM
  L149-150); the monitor: "on successful transition, publishes OrderStatusChanged with a broker-authoritative snapshot
  (broker_order_id / qty_filled / avg_fill_price pulled from `entry`)" (IS-242, MON L1221-1225). Added at check: "Update fill data with final values" (IS-247, MON L988), which states the intent that the entry carry the final figures before L992's transition; IS-463 (ops_dashboard/backend/readers/db_reader.py L2465-2471), a measured HISTORICAL account that records the outcome and states no intent for the row (added at check: AU4 check A, XF-22; RESOLUTION 3.4).
- Actual code path: OM L148-171 (handler; exceptions logged ERROR and swallowed), L726-752 (`UPDATE orders SET status =
  ?, qty_filled = ?, avg_fill_price = ?, ... WHERE order_id = ?`: no status predicate, row count not read); MON
  L1322-1326 (`qty_filled = entry.filled_qty`, `avg_fill_price = entry.avg_fill_price if > 0.0 else None`), L67-68
  (defaults 0 and 0.0), L895-897 (updated only on PARTIAL), L989-992 (final figures computed for OrderFilled but not
  stored on the entry before the transition's event); OP L2275-2526 (no orders write).
- Actual behaviour and effective value: FACT: an exit leg first seen COMPLETE is written COMPLETE with qty_filled 0 and
  avg_fill_price NULL (filled_at set); one seen PARTIAL first keeps the last partial figures; the exit-fill handler
  never writes the fill to the leg's row. FACT: with no predicate, an event overwrites whatever the row holds (a
  CANCELLED written by SEM's helper, XF-04, is replaced by COMPLETE if the leg in fact filled and is still watched); a
  row that does not exist yet (XF-08) is not updated and the miss is not reported. Whether rows were in fact written
  this way: UNKNOWN / NOT ESTABLISHED. HISTORICAL: a legacy incident report counts orders.qty_filled and
  orders.avg_fill_price as zero in every one of the 1315 orders rows it measured, finds no reader of either column, and
  names the structure exit's flatten INSERT (SEM L490) as a writer of qty_filled 0 (IS-263,
  docs/incident/2026-09-03_naked_position_ANANTRAJ.md L400-412); a legacy text stating a runtime fact stays HISTORICAL
  (plan REV1 section 5.1) and does not make the runtime part FACT.
- Evidence and reasoning: lead: P4-S085, P4-S086, P4-S087, P4-S088, P4-S192 (SQ-2). OM L148-171, L726-752; MON
  L1322-1326, L895-897, L989-992. IS-247 (MON L988); IS-463 (HISTORICAL) (added at check: AU4 check A, XF-22; RESOLUTION 3.4).
- Result and classification: ISSUE (the stored fill figures of a filled exit leg are zero or NULL; FACT, INTERPRETATION),
  runtime part UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT considered: (a) holds (OM's persistence of the snapshot for
  COMPLETE); (b) holds (whenever an exit leg completes without a PARTIAL poll, the figures written are 0 and NULL, by the
  code's semantics); (c) holds (OM's text says it persists the snapshot, and an exit leg first seen COMPLETE arises
  under the documented set-up); (d): the sources support the reading that the outcome contradicts them: OM L149-150 ("broker-reported status snapshot"), MON L1221-1222 ("broker-authoritative snapshot") and MON L988 ("Update fill data with final values", IS-247); "pulled from `entry`" (MON L1223) names where the values are read, not an intended outcome of 0/NULL, and no source found states that a filled leg's row should carry 0/NULL (the two HISTORICAL accounts, IS-263 and IS-463, record the outcome as measured and state no intent for the row). The tenable contest is on attribution, not on (d): reading 1, the FH-04 exit-leg row write (A11's under D-52 D1, P7-S127) is the mechanism for the case and its stored result fails for certain, so all four conditions hold; reading 2, OM's write persists the event exactly as received and the step that fails by the code's semantics is A04's (MON L988-992, L1322-1326), so (b) fails for A11's own mechanism and the classification of the producing step is A04's. Both readings tenable: KNOWN DEFECT contested, none given. (corrected at check: AU4 check A, XF-22; AU4 check G point 1; RESOLUTION 3.4) Draft wording: «(d) contested: IS-242 calls the snapshot "broker-authoritative", which the outcome contradicts, and also says the figures are "pulled from `entry`", which the outcome follows; both readings are tenable, so none is given.» The mechanism that produces the figures is A04's (MON L1322-1326); A11's side is that
  nothing on the exit path writes the fill.
- Severity or impact: not minor: it bears on a stored order record and the integrity of the audit trail.
- Owner: A04 (the event's figures); A10 (OM's handler, entry side); A11 (FH-04 for exit-leg rows; the absence of a
  later write on the exit path).
- Cross-reference: P4 AP-23; FH-04; XF-04; XF-08; XF-37 (A11-U-16); P4-S192.
- Depends on: none.
- Rama: no.

##### XF-23 — OrderFilled does not mark a substituted quantity or price, and the exit-fill handler uses the figures as reported (ISSUE, latent; runtime part UNKNOWN)
- Area and flow: STUDY 6.5; the exit figures consumed by `_handle_exit_fill` (A04's event content, consumed).
- Issue category (and categories examined): weakness (audit-trail and capital-figure integrity); consistency across
  components (categories examined: intended against actual, logic, consistency across components, weakness).
- Intended behaviour and source: "Update fill data with final values" (IS-247, MON L988). No source states that a
  substituted figure is to be marked or treated differently.
- Actual code path: MON L989-990 (`final_qty = filled_qty if filled_qty > 0 else entry.qty`; `final_price = avg_price if
  avg_price > 0 else entry.expected_price`), L1006-1007; EV L93-107 (no marker field); OP L2340-2341 (`exit_price =
  float(event.avg_fill_price)`, `exit_qty = int(event.filled_qty)`), then costs L2346-2353, gross L2363-2366, close
  L2370-2378, release L2449-2458, PositionClosed L2473-2480.
- Actual behaviour and effective value: FACT: a zero broker quantity becomes the leg's requested quantity and a zero
  price the price expected at track time; nothing in the event tells the handler, which reads neither `expected_price`
  nor `slippage_pct`; the substituted figures flow into the charges, the gross P&L, the closed row, release_used and
  PositionClosed. Whether any OrderFilled carried a substituted figure: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S096, P4-S097. MON L989-990, L1006-1007; EV L93-107; OP L2340-2480.
- Result and classification: ISSUE (weakness the code demonstrates: an estimated figure is stored as a fill without a
  mark), runtime part UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT not considered on A11's side: (a) fails (no mechanism to
  detect a substitution).
- Severity or impact: latent (needs a broker answer of 0 quantity or 0 price on COMPLETE, not established). Not minor:
  it would change a stored capital figure.
- Owner: A04 (the event and the substitution, A04 MO-05 kept); A11 (the use on the exit path).
- Cross-reference: P4 AP-24; L1-048 (A04 MO-05, added side, disposition in AU6); XF-37 (A11-U-16).
- Depends on: none.
- Rama: no.

##### XF-24 — The costing call carries no direction, so a SHORT's charges follow the "BUY entry + SELL exit" formula (ISSUE; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.5; the exit-fill handler's charges (A04's calculator: call, inputs, value, use).
- Issue category (and categories examined): logic and calculation (signs, LONG and SHORT) (categories examined:
  intended against actual, logic and calculation, consistency across components).
- Intended behaviour and source: the calculator's method: "Combined CostBreakdown for BUY entry + SELL exit (v14)"
  (IS-248, broker/cost_calculator.py L282); the handler: "computes direction-aware gross PnL and round-trip
  charges" (IS-226, OP L2279) and "Direction-correct gross PnL (EF-3)" (OP L2362).
- Actual code path: OP L2346-2353 (`round_trip_breakdown(qty=exit_qty, entry_price=entry_price, exit_price=exit_price,
  product=product)`); broker/cost_calculator.py L272-290 (no direction parameter; BUY at the entry price, SELL at the
  exit price); OP L2363-2366 (gross P&L by direction: LONG, else SHORT).
- Actual behaviour and effective value: FACT: the gross P&L is direction-aware; the charges are not: for a SHORT (entry
  SELL, exit BUY) the side-dependent charges are computed on the opposite prices. The same charges are stored (OM
  L664-670), used for net P&L (OM L613), passed to release_used as costs (OP L2456) and reach PositionClosed through
  net P&L. The amount of the difference is A04's.
- Evidence and reasoning: lead: P4-S098, P4-S099. OP L2346-2366; broker/cost_calculator.py L272-290.
- Result and classification: ISSUE (logic and calculation for SHORT trades; FACT, INTERPRETATION). KNOWN DEFECT
  considered: (a) holds (the round-trip costing); (b) holds (for every SHORT the BUY leg is priced at the entry);
  (c) holds (the handler handles SHORT, OP L2365-2366; no committed key that disables SHORT entries was found by a
  search of SYS for "short"); (d) fails (IS-248 states the BUY-entry/SELL-exit formula the outcome follows); not
  given.
- Severity or impact: not minor: it changes stored capital figures (charges, net P&L) for any SHORT trade this path
  closes; how many SHORT trades were closed in production is UNKNOWN / NOT ESTABLISHED.
- Owner: A04 (the round-trip contract, A04 CG-05 kept); A11 (the call on the exit path, FH-30); A12 (other callers,
  pointer).
- Cross-reference: P4 AP-25; L2-05 (A04 CG-05, D-49); R-41 (A04 CG-23, added side, disposition in AU5).
- Depends on: none.
- Rama: no.

##### XF-25 — An entry price of NULL or 0 becomes 0.0 and skips close_trade's ceiling (ISSUE, latent; KNOWN DEFECT considered, not given; runtime part UNKNOWN)
- Area and flow: STUDY 6.5 and 6.11 (C11); the entry price consumed by the exit-fill handler and the close's sanity
  ceiling (FH-30, FH-33).
- Issue category (and categories examined): logic and calculation; failure handling (invalid values) (categories
  examined: intended against actual, logic and calculation, failure handling, weakness).
- Intended behaviour and source: close_trade's ceiling: "sanity-bound gross_pnl. A bug in _handle_exit_fill (or upstream
  cost computation) producing gross_pnl ~= 1e9 would corrupt fund_manager.daily_realized_pnl ... Raise rather than write
  poisoned PnL into the trades table" (IS-240, OM L579-587). No source states that a missing entry price is to be
  read as 0.0.
- Actual code path: OP L2323 (`entry_price = float(trade_row.get("entry_actual_price") or 0.0)`), L2346-2353 (costing
  at entry 0.0), L2363-2366 (gross), L2449-2458 (release_used with entry_price 0.0); OM L588-593 (ceiling only when
  `entry_actual_price is not None and entry_qty_filled > 0`, then only when `entry_value > 0`).
- Actual behaviour and effective value: FACT: with entry_actual_price NULL or 0 a LONG's gross P&L becomes exit_price ×
  qty and a SHORT's −(exit_price × qty); the buy side is costed at 0.0; the ceiling is skipped (NULL at L590, 0.0 at
  L593), so the whole exit value is written as gross P&L and passed on; the release arithmetic is A09's. Whether an
  open trade can lack entry_actual_price: UNKNOWN / NOT ESTABLISHED (A10's entry side).
- Evidence and reasoning: lead: P4-S101. OP L2323; OM L588-613. The ceiling exists to stop exactly a phantom P&L of this
  size, and the 0.0 fallback routes around it.
- Result and classification: ISSUE (intended against actual against IS-240), runtime part UNKNOWN / NOT
  ESTABLISHED. KNOWN DEFECT considered: (a) holds (the ceiling); (b) holds (a NULL or 0 entry always skips it); (c) not
  established (whether such a trade can reach this path is A10's and not established); (d) holds (no source states a
  0.0 entry as intended); not given.
- Severity or impact: latent (needs an open trade without an entry price, not established). Not minor: it would change
  stored capital figures and the daily realized P&L.
- Owner: A11 (the 0.0 fallback on the exit path and the use of the ceiling); A04 (the calculator's contract for a zero
  price, A04 CG-02 kept); A09 (release arithmetic, cited only under D-49); A10 (entry price at fill, pointer).
- Cross-reference: P4 AP-27; L2-04 (A04 CG-02, D-49); L1-089 (A09 FL-09, added side, disposition in AU5); P4-S185 (g) in
  XF-38.
- Depends on: none.
- Rama: no.

##### XF-26 — One WARNING "order_placer.exit_fill_already_closed" covers a lost compare-and-swap, a missing trade and the ceiling; the last two leave the trade open (ISSUE, with a MATCH part; KNOWN DEFECT considered, not given)
- Area and flow: STUDY 6.5 and 6.11 (H32); the close's ValueError branch in the exit-fill handler.
- Issue category (and categories examined): failure handling; intended against actual (categories examined: intended
  against actual, flow and state, failure handling, weakness).
- Intended behaviour and source: the handler: "close_trade raising ValueError("already CLOSED") means a double-fire (e.g.
  OCO SL+TGT race): log WARNING, skip release_used + publish" (IS-226, OP L2288-2289) and "Double-close (e.g. OCO
  race): DB already CLOSED, capital already released" (IS-013, OP L2380); close_trade's "Raises: ValueError:
  exit_reason not in taxonomy; trade_id not found; or trade is already CLOSED (double-close guard)" (IS-238, OM
  L540-542); the ceiling's "Raise rather than write poisoned PnL" (IS-240).
- Actual code path: OP L2379-2385 (every ValueError → WARNING "order_placer.exit_fill_already_closed" with the error
  text, then return); OM L550-552 (trade not found), L590-611 (ceiling: CRITICAL "close_trade.gross_pnl_implausible",
  then ValueError), L675-694 (compare-and-swap lost: WARNING "close_trade.cas_no_op", then ValueError); the return comes
  before the alert, the OCO cancel, release_used, PositionClosed and the unregistrations (OP L2394-2526).
- Actual behaviour and effective value: FACT: the three causes end the same way. For a lost compare-and-swap the trade is already terminal (the skip is the intended double-close guard, MATCH part) or not yet open: OM L568-570 ("the not-yet-open PENDING* states fall through to rowcount == 0") and L676-677 ("or the trade never opened (PENDING*)"); for a PENDING* trade IS-013's "DB already CLOSED, capital already released" does not describe the state either (whether an exit leg can fill on a PENDING* trade is not established). For the ceiling the trade stays OPEN, PARTIAL or EXITING although its exit leg filled; for a trade not found by close_trade's own read there is no row to stay open, and the filled exit is recorded on no trade; (corrected at check: AU4 check A, XF-26; RESOLUTION 6 (AU4)) Draft wording: «For a lost compare-and-swap the trade is already terminal and the skip is the intended double-close guard (MATCH part). For the ceiling and for a trade not found by close_trade's own read, the trade stays OPEN, PARTIAL or EXITING although its exit leg filled;» nothing is
  released, the sibling is not cancelled, and the placer's line says "already_closed". The mapping comment at OM L562
  points to "order_placer.py:2249", which is OP L2379 at the baseline (XF-34).
- Evidence and reasoning: lead: P4-S106, P4-S107, P4-S179. OP L2379-2392; OM L550-552, L590-611, L675-694.
- Result and classification: ISSUE, with a MATCH part (the double-close skip MATCHES IS-226/049; folding the
  ceiling and the missing trade into the same "already closed" path contradicts IS-013's "DB already CLOSED,
  capital already released" for those causes and leaves a filled exit unhandled). KNOWN DEFECT considered: (a) holds
  (the ValueError branch); (b) holds (a ceiling ValueError always takes it); (c) not established (whether a ceiling
  breach or a vanished trade can arise at runtime is not established); not given.
- Severity or impact: not minor: it bears on the close, a capital release, a protective sibling and operator awareness.
- Owner: A11 (the handler's branch); A10 (close_trade's raises, OM, entry side of the file).
- Cross-reference: P4 AP-28; XF-25; XF-32; XF-34; XF-50.
- Depends on: none.
- Rama: no.

##### XF-27 — An exit fill smaller than the trade's quantity closes the whole trade, with one WARNING as the only trace (ISSUE; runtime part UNKNOWN)
- Area and flow: STUDY 6.8 (G27); partial versus full exit and the close (FH-33).
- Issue category (and categories examined): flow and state; logic (categories examined: intended against actual, logic,
  flow and state, failure handling).
- Intended behaviour and source: close_trade: "exit_qty: shares closed (for ledger consistency; schema stores qty_filled
  from entry, not from exit)" (IS-238, OM L530-531) and its WARNING "close_trade: partial exit (exit_qty=%d,
  entry_qty=%d)" (OM L574-577). No source states what should become of the remainder.
- Actual code path: OM L573-577 (WARNING when exit_qty differs from qty_filled), L640-673 (status CLOSED for the whole
  trade, P&L as computed by the caller on exit_qty); OP L2341, L2363-2366, L2433-2458 (OCO cancel and release on
  exit_qty).
- Actual behaviour and effective value: FACT: the trade is CLOSED with P&L for exit_qty only; the OCO cancel then removes
  its other resting leg; any remainder held at the broker has no open trade row in this code. Whether legs were sized
  below the trade's quantity is P1's and P2's (placement); runtime: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S108, P4-S138. OM L573-577, L640-673; OP L2433-2458.
- Result and classification: ISSUE (flow-and-state weakness the code demonstrates: a partial close is recorded as a
  full close, leaving a remainder untracked and unprotected), runtime part UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT not
  considered: (a) fails (no mechanism for a partial close).
- Severity or impact: not minor where it occurs: it bears on a close, a protective order and a capital figure; whether
  it can occur depends on leg sizing (not established here).
- Owner: A11 (the exit-fill handler's use of close_trade); A10 (close_trade, OM); A12 (reconciliation of a remainder,
  pointer).
- Cross-reference: P4 AP-29; XF-29; XF-50.
- Depends on: none.
- Rama: no.

##### XF-28 — The trail-count copy uses OM's private `_store`, outside a transaction, with no status predicate, and a failure is logged at DEBUG only (ISSUE, with MATCH parts)
- Area and flow: STUDY 6.5; after the close: the CO_PLUS_TGT trail-count copy and the managers' unregistration (call
  side; the managers are P3's).
- Issue category (and categories examined): failure handling; weakness (audit-trail integrity); consistency across
  components (categories examined: intended against actual, flow and state, failure handling, consistency across
  components, weakness).
- Intended behaviour and source: "v14: copy sl_trail_count from smart_tgt_state before unregister deletes the row"
  (IS-232, OP L2488).
- Actual code path: OP L2489-2506 (for CO_PLUS_TGT with a SmartTgtManager: `self._om._store.fetch_one("SELECT trail_count
  FROM smart_tgt_state WHERE trade_id = ?")`, then `self._om._store.execute("UPDATE trades SET sl_trail_count = ? WHERE
  trade_id = ?")`; any exception → `self._log.debug(...)`), then `unregister_trade` (L2508-2515, ERROR on failure);
  BreakevenManager unregistration only when wired (L2517-2526); core/schema.sql L291-300 (the trigger fires only on
  `UPDATE OF status`).
- Actual behaviour and effective value: FACT: the copy runs before the unregistration, as IS-232 says (MATCH part).
  FACT: it reaches into OM's private store, runs as a single statement outside `transaction()`, has no status predicate
  (the trigger does not block it on a CLOSED row, since it is not a status write), and a failure leaves sl_trail_count
  at its default with a DEBUG line only. Whether CO_PLUS_TGT trades occur at the baseline is A10's (not established
  here).
- Evidence and reasoning: lead: P4-S115, P4-S116. OP L2488-2526; schema L291-300.
- Result and classification: ISSUE, with MATCH parts (the copy and its order MATCH IS-232; the DEBUG-only failure is
  a failure-handling weakness the code demonstrates; the private-attribute route is a consistency weakness). KNOWN
  DEFECT not considered: (a) fails for the silent loss (no mechanism reports it).
- Severity or impact: not minor: a lost copy silently degrades the audit trail of a closed trade (sl_trail_count).
  Whether the path runs depends on CO_PLUS_TGT trades (A10's).
- Owner: A11 (the call side in the exit-fill handler); A10 (OM's store, file owner); P3's managers (unregistration,
  managers' side, AU3).
- Cross-reference: P4 AP-32; XF-49.
- Depends on: none.
- Rama: no.

##### XF-29 — The OCO helper's terminal set lacks EXPIRED, it never cancels EOD legs, and a refused or raised cancel is logged WARNING only (ISSUE, with MATCH parts)
- Area and flow: STUDY 6.6; FH-32 (`_cancel_oco_siblings`), after the close and the alert.
- Issue category (and categories examined): consistency across components; failure handling (categories examined:
  intended against actual, logic, flow and state, failure handling, consistency across components, weakness).
- Intended behaviour and source: "cancel any open sibling exit legs after one side fills ... cancels every row that: has
  a broker_order_id, is not the current fill, is not already terminal, and represents an exit leg (SL/TGT) OR a CO
  bracket ENTRY (variety=co) ... Best-effort: a failed cancel logs but does not raise -- the reconciler picks up any
  orphans" (IS-234, OP L4474-4489); "cancel the sibling exit leg so a late fill can't re-open a naked position after
  we've already claimed the exit" (IS-230, OP L2427-2428); OP's module terminal set includes EXPIRED (IS-222,
  OP L432-437).
- Actual code path: OP L4491-4499 (rows from `get_orders_for_trade`, ordered by placed_at, OM L763-769), L4501-4508
  (adapter via `_resolve_adapter`; None → CRITICAL log and return), L4510 (`terminal = {"COMPLETE", "CANCELLED",
  "REJECTED", "FAILED"}`), L4512-4528 (selection: ENTRY only for CO_PLUS_TGT with variety "co"; otherwise only SL and TGT
  legs not in `terminal`), L4530-4566 (cancel with the row's variety; raised → WARNING "oco_sibling_cancel_raised";
  success False → WARNING "oco_sibling_cancel_rejected"; success → INFO); no database write.
- Actual behaviour and effective value: FACT: the selection and the WARNING-only handling of a failed cancel follow
  IS-234 (MATCH parts); the CancelResult is read (contrast XF-04). FACT: an EXPIRED SL or TGT row is sent a cancel
  (EXPIRED is terminal in OP L435-437 but not here); an EOD leg (the structure exit's flatten, the emergency exit's leg)
  is never cancelled; every qualifying row is cancelled, so an older SL row beside a re-placed one is cancelled too.
  INTERPRETATION: a refused or raised cancel leaves the sibling live at the broker with no retry, alert or kill; if it
  then fills, XF-30 follows.
- Evidence and reasoning: lead: P4-S121, P4-S122, P4-S123, P4-S124. OP L4474-4566; OP L432-437; OM L763-769.
- Result and classification: ISSUE, with MATCH parts (the EXPIRED gap is an inconsistency with OP's own terminal set;
  the EOD-leg exclusion leaves an exit order live against IS-230's purpose; the WARNING-only handling MATCHES
  IS-234). KNOWN DEFECT not considered: (a) fails (no mechanism selects EOD legs; no mechanism treats EXPIRED as
  terminal here).
- Severity or impact: for the EXPIRED gap, minor (basis: the extra cancel is refused or no-op at the broker and logged
  WARNING; it changes no protective order, exit, close, stored status or capital figure). For the EOD-leg exclusion and
  the unalerted failed cancel, not minor: they bear on exit orders and the detection of a reverse position.
- Owner: A11 (FH-32); A04 (the cancel contract, call only).
- Cross-reference: P4 AP-34; L1-043 (A04 CS-01, contrast); XF-04; XF-30; XF-54 (_resolve_adapter).
- Depends on: none.
- Rama: no.

##### XF-30 — A fill after the close is logged "already_closed" and recorded nowhere, and an EOD leg in flight is not cancelled when an SL or TGT fill wins (ISSUE)
- Area and flow: STUDY 6.7 and 6.9 (E18, the exit-fill side); a second exit fill and the EOD leg in flight.
- Issue category (and categories examined): flow and state; failure handling (categories examined: intended against
  actual, flow and state, failure handling, consistency across components, weakness).
- Intended behaviour and source: the double-close guard: "Double-close (e.g. OCO race): DB already CLOSED, capital
  already released" (IS-013) and the OCO ordering "so a sibling fill racing this cancel still finds the trade CLOSED
  and short-circuits via the double-close warning path" (IS-230, OP L2429-2432); the OCO's purpose "so a late fill
  can't re-open a naked position" (IS-230).
- Actual code path: OP L2379-2385 (ValueError → WARNING, return); OM L640-694 (compare-and-swap); OP L4521-4528 (EOD legs
  not selected).
- Actual behaviour and effective value: FACT: a second exit fill still in the map loses the compare-and-swap and returns
  after the WARNING; its quantity, price and costs are recorded on no trade, and nothing in this code handles the
  position it opens. FACT: when an SL or TGT fill wins, an EOD leg in flight (emergency exit's leg in the map; the
  structure exit's flatten outside it) is not cancelled; if it fills, it opens a reverse position that no handler in
  this code sees. A12's reconciliation is the backstop (pointer). Runtime: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P4-S131, P4-S152. OP L2379-2385, L4521-4528.
- Result and classification: ISSUE (flow-and-state weakness the code demonstrates; the double-close short-circuit
  itself MATCHES IS-013/051 for the capital, but the second fill's position is left unhandled, against the OCO's
  stated purpose). KNOWN DEFECT not considered: (a) fails (no mechanism records a post-close fill or cancels the EOD
  leg).
- Severity or impact: not minor: it bears on exit orders, a possible reverse position and the audit trail.
- Owner: A11 (exit-fill handler and OCO); A12 (reconciliation of the reverse position, pointer).
- Cross-reference: P4 AP-35; XF-03; XF-29; XF-58.
- Depends on: none.
- Rama: no.

##### XF-31 — After a restart a structure-exit flatten row still OPEN is rehydrated and its fill closes the trade as EOD_SQUAREOFF, and a resting row marked CANCELLED while live is not rehydrated (ISSUE, latent)
- Area and flow: STUDY 6.11 (H31); restart: the fill-map rehydration (FH-37, cited only: call site and use) as it meets
  the structure exit's rows.
- Issue category (and categories examined): consistency (across a restart); flow and state (categories examined:
  intended against actual, flow and state, consistency across components, weakness).
- Intended behaviour and source: the rehydration exists so "a post-restart exit fill closes the trade in DB" (IS-236,
  main.py L3953-3954; OP L775-782); SEM's comment says the flatten's fill closes the trade "identical to the EOD
  squareoff exit path" (IS-203); SE7 "Stateless across restart: the EXITING status covers in-flight exits durably"
  (IS-193).
- Actual code path: main.py L3955 (`order_placer.rehydrate_fill_map(store)`, before `order_monitor.start()` L3960);
  OP.rehydrate_fill_map L773-839 (cited only: SL, TGT and EOD rows of SS L1057-1077, statuses PENDING, SUBMITTED, OPEN,
  PARTIAL, TRIGGER_PENDING, no trade-status filter; protocol from the trade, L830); SEM L479-501 (the 'EOD' row,
  status 'OPEN'); SEM L396-402 (CANCELLED written whatever the broker answered, XF-04); OP L2299, L2328, OM L105-109
  (EOD → EOD_SQUAREOFF → OWN_EOD).
- Actual behaviour and effective value: FACT (FH-37 cited): a flatten row still 'OPEN' at a restart (unfilled, or
  written 'OPEN' after its fill, XF-08) gets a fill-map entry as an EOD leg with protocol LIMIT_TRIPLE; a fill then
  reported under that broker id is closed by `_handle_exit_fill` as EOD_SQUAREOFF/OWN_EOD with MIS costing, unlike the
  same fill before a restart (XF-09: EXITING, then A12's CHECK1 as CLOSED_MANUAL). FACT: a resting SL or TGT row that SEM
  marked CANCELLED while the order stayed live is outside the five statuses and is not rehydrated, so its later fill
  finds no entry. Whether the monitor re-tracks such rows is FH-37's (P7); fills during the downtime: UNKNOWN / NOT
  ESTABLISHED.
- Evidence and reasoning: lead: P4-S173, P4-S175, P4-S176. OP L773-839 (cited); SS L1057-1077; SEM L396-402,
  L479-501; OM L105-109.
- Result and classification: ISSUE (the same order is classified and closed differently depending on whether a restart
  came between placement and fill; a live leg recorded CANCELLED drops out of recovery). KNOWN DEFECT not considered:
  (a) fails (no mechanism makes the two routes agree).
- Severity or impact: latent (switch setting). Not minor: it bears on closure classification, recovery and restart.
- Owner: A11 (SEM's rows and the exit-fill close); P7 / A10 (rehydration, FH-37, cited only (D-49, D-52 D1)); A12
  (CHECK1 classification, pointer).
- Cross-reference: P4 AP-37; FH-37 (cited only (D-49, D-52 D1)); XF-04; XF-08; XF-09; P4-S185 (l) in XF-38.
- Depends on: none.
- Rama: no.

##### XF-32 — None of the routes that leave a trade open after its exit leg filled alerts the operator (ISSUE, with MATCH parts)
- Area and flow: STUDY 6.5, 6.8 and 6.11 (H32); errors and outcomes that leave a trade open after its exit leg filled.
- Issue category (and categories examined): failure handling; weakness (operator awareness) (categories examined:
  intended against actual, failure handling, consistency across components, weakness).
- Intended behaviour and source: "get_trade returning None is unrecoverable: log CRITICAL and return (no close, no
  release). Reconciler is the backstop" (IS-226, OP L2286-2287); "Does not send alerts (handled by
  alerts/telegram_notifier.py)" (IS-009, core/logger.py L33). No source states that these routes alert.
- Actual code path: OP L2314 (get_trade exception, XF-18); L2315-2320 (missing trade: CRITICAL log, return); L2379-2385
  (ceiling or missing trade inside close_trade: WARNING, XF-26); L2386-2392 (any other close exception: CRITICAL log,
  return); SEM L462-501 (the flatten's fill reaches no closing handler, XF-09). core/logger.py L33, L266-275 (a
  standard logger; no alert bridge was found in core/ or alerts/, section 1.1).
- Actual behaviour and effective value: FACT: each route ends with a log line (CRITICAL, WARNING or none) and no
  notifier call; the CRITICAL lines do not reach the operator's alert channel through the logger. The structure exit's
  break alert is sent before the flatten's outcome is known (XF-10); the orphan path's alert is main.py's (XF-55).
- Evidence and reasoning: lead: P4-S179. OP L2314-2320, L2379-2392; SEM L462-501; core/logger.py L33.
- Result and classification: ISSUE, with MATCH parts (the missing-trade route does what IS-226 says: CRITICAL log,
  reconciler as backstop; no route alerts the operator although a filled exit has left the trade open: a weakness of
  operator awareness the code demonstrates). KNOWN DEFECT not considered: (a) fails (no alert mechanism on these
  routes).
- Severity or impact: not minor: it bears on operator awareness and on the detection of an unprotected or unrecorded
  position.
- Owner: A11 (the exit-fill handler and SEM); A14 (alerting, pointer); A12 (the backstop, pointer).
- Cross-reference: P4 AP-38; XF-09; XF-10; XF-18; XF-26.
- Depends on: P7-S132 (OPEN FOR RAMA), for the get_trade-exception route only (SQ3, as XF-18); the other routes do
  not depend on it.
- Rama: no.

##### XF-33 — SEM's "mirror" comments cite stale lines and claim behaviour the code does not copy; two status-set constants are unused (ISSUE, minor)
- Area and flow: STUDY 6.2, 6.3 and 6.9; intent sources in SEM's comments (comments and line references that do not
  match the baseline code).
- Issue category (and categories examined): intended against actual (stale or contradictory intent sources);
  consistency across components (categories examined: intended against actual, consistency across components).
- Intended behaviour and source: "Status sets (mirror the existing call sites verbatim so behaviour is identical). SL-leg
  lookup live set → breakeven_manager.py:382-398; resting-exit cancel set → kill_switch.py:976-981" (IS-196, SEM
  L72-76); "mirror kill_switch.py:956-963" (L350) and "mirror kill_switch.py:971-1017" (L366-367) (IS-200).
- Actual code path: SEM L73-76, L350, L366-367; KS L950-1020 (the kill-state persistence and load, `_persist_state` and
  `_load_state_from_store`), KS L1521 (the EXITING mark), KS L1598 (the resting-exit cancel), KS L1642-1654 (its guarded
  CANCELLED write, "M-C8"); orders/breakeven_manager.py L382-398 (cited by P4-S150 as about 10-25 lines off its SL
  query); SEM L75-76 (`_SL_LIVE_EXCLUDE`, `_RESTING_EXIT_EXCLUDE`, defined and never used: the queries at L372 and L609
  repeat the literals; search of SEM).
- Actual behaviour and effective value: FACT: the kill-switch line references point to unrelated code at the baseline;
  the kill switch's mark and cancel are at KS L1521 and L1598, and both are guarded where SEM's are not (XF-03, XF-04).
  FACT: the two constants are unused. The two other references (smart_tgt_manager.py L861-878 and
  breakeven_manager.py L104-112, SEM L545, L648-649) match at the baseline (lead: P4-S150 as checked).
- Evidence and reasoning: lead: P4-S150 (as corrected at check). SEM L72-76, L350, L366-367; KS L950-1020, L1521-1543,
  L1598-1654.
- Result and classification: ISSUE (stale and contradictory intent sources, named; the substantive differences are
  recorded in XF-03 and XF-04). Not considered: (a) fails (no mechanism; wording and references only).
- Severity or impact: minor (basis: comments, line references and two unused names; they change no protective order,
  exit, close, stored status or capital figure, and the behaviour they misdescribe is recorded in XF-03 and XF-04).
- Owner: A11 (SEM's texts).
- Cross-reference: P4 AP-41; XF-03; XF-04 (L1-008's A11 side, the lockstep comment and SEM's imports, is in XF-57).
- Depends on: none.
- Rama: no.

##### XF-34 — close_trade's comment points to "order_placer.py:2249" for the ValueError mapping, which is OP L2379 at the baseline (ISSUE, minor)
- Area and flow: STUDY 6.5; an intent source in OM's close_trade (a line reference that does not match the baseline).
- Issue category (and categories examined): intended against actual (stale intent source) (categories examined:
  intended against actual).
- Intended behaviour and source: "we raise the SAME ValueError the caller already maps to "already closed → skip the
  capital release" (order_placer.py:2249)" (IS-239, OM L560-562).
- Actual code path: OM L560-562; OP L2379-2385 (the except clause that maps the ValueError).
- Actual behaviour and effective value: FACT: the mapping is at OP L2379 at the baseline; L2249 lies in
  `_format_exit_alert`'s signature (OP L2243-2251). The described behaviour itself (the caller skips the release on a
  ValueError) is as stated.
- Evidence and reasoning: lead: P4-S107. OM L562; OP L2249, L2379.
- Result and classification: ISSUE (stale line reference in an intent source, named). Not considered: (a) fails (no
  mechanism).
- Severity or impact: minor (basis: a comment's line number; it changes no protective order, exit, close, stored
  status or capital figure).
- Owner: A10 (OM's text, file owner); A11 (as the FH-33 auditor).
- Cross-reference: P4 AP-42; XF-26; XF-50.
- Depends on: none.
- Rama: no.

##### XF-35 — The schema's comment on EXITING names only the kill switch (ISSUE, minor)
- Area and flow: STUDY 6.8; an intent source in the schema (A03's) for the EXITING state A11 writes and accepts.
- Issue category (and categories examined): intended against actual (incomplete intent source) (categories examined:
  intended against actual, consistency across components).
- Intended behaviour and source: "FIX-179 (v29): EXITING — transitional state set by kill_switch hard_kill while a
  MARKET exit is in flight (before the fill handler / reconciler closes the row)" (IS-012, core/schema.sql
  L155-157).
- Actual code path: SEM L351-356 (the structure exit's EXITING write); OM L565-567, L661 (close_trade accepts EXITING;
  comment "an emergency/HARD_KILL flatten"); ORC L1504-1505 (names HARD_KILL and the emergency flatten).
- Actual behaviour and effective value: FACT: EXITING is written by the kill switch (KS L1541), the emergency flatten (OP L3824), the recovery path under HARD_KILL (SS L1602) and the structure exit (SEM L351-356); the schema's comment names only the kill switch, (corrected at check: AU4 check A, XF-35; RESOLUTION 6 (AU4)) Draft wording: «EXITING is also written by the structure exit (and, per the texts at OM L565-567 and ORC L1504-1505, by the emergency flatten); the schema's comment names only the kill switch,» and its "the
  fill handler ... closes the row" does not hold for the structure exit's flatten (XF-09).
- Evidence and reasoning: lead: P4-S146. core/schema.sql L155-157; SEM L351-356; OM L565-567, L661.
- Result and classification: ISSUE (incomplete intent source, named). Not considered: (a) fails (no mechanism).
- Severity or impact: minor (basis: a schema comment; it changes no protective order, exit, close, stored status or
  capital figure; the structure exit's different end is recorded in XF-09).
- Owner: A03 (the schema text); A11 (its EXITING write, as the reader of the comment).
- Cross-reference: P4 AP-43; XF-09; XF-03.
- Depends on: none.
- Rama: no.

##### XF-36 — `_FillEntry`'s docstring says the four LIMIT_TRIPLE entry fields are "populated for symmetry" on exit legs, and no exit-leg construction populates them (corrected at check: AU4 check A, XF-36; RESOLUTION 6 (AU4)) Draft wording: «`_FillEntry` describes the exit-leg protocol and direction as "not consulted", and the exit-fill handler reads both» (ISSUE, minor)
- Area and flow: STUDY 6.4 and 6.5; an intent source in OP's `_FillEntry` docstring.
- Issue category (and categories examined): intended against actual (contradictory intent source) (categories
  examined: intended against actual, consistency across components).
- Intended behaviour and source: "On exit legs these fields are populated for symmetry but not consulted" (IS-223,
  OP L491-492; the fields named before it are `side`, `sl_price`, `tgt_price`, `intent`, L488-490, and the class text
  also names `order_protocol` / `direction` as cached "so entry-fill handling can branch", L484-486).
- Actual code path: OP L2324 (`direction = trade_row.get("direction") or fill_entry.direction`), L2328 (product from
  `fill_entry.order_protocol`), L2437 (OCO's `order_protocol`), L2490 (the CO_PLUS_TGT branch).
- Actual behaviour and effective value: FACT: on exit legs `side`, `sl_price`, `tgt_price` and `intent` keep their defaults and are not read ("not consulted" holds); `order_protocol` and `direction` are read (L2324, L2328, L2437, L2490), which the docstring neither states nor denies. FACT: no exit-leg construction populates the four fields (OP L824-832, L1630-1638, L1655-1663, L2634-2642, L2786-2794, L3050-3058, L3071-3079, L3278-3286, L3708-3716, L3729-3737, L3977-3985: each closes after `direction=`), against "On exit legs these fields are populated for symmetry". The reading that the docstring describes the exit-leg protocol and direction as "not consulted" is withdrawn: by the paragraph's grammar (OP L488-492) "these fields" are the four fields named at L488-490, and L484-486 ("so entry-fill handling can branch") do not state that exit handling does not read `order_protocol` / `direction`. (corrected at check: AU4 check A, XF-36; RESOLUTION 6 (AU4)) Draft wording: «FACT: on exit legs the handler consults the cached `order_protocol` (product, intent, OCO selection, trail-count branch) and `direction` (fallback). INTERPRETATION: read narrowly, "these fields" are side, sl_price, tgt_price and intent, which the handler does not read; read as covering the class's cached fields, the text is contradicted. Either way the text does not say that protocol and direction are consulted on exit legs.»
- Evidence and reasoning: lead: P4-S077. OP L484-492, L2324, L2328, L2437, L2490.
- Result and classification: ISSUE (misleading intent source, named). Not considered: (a) fails (no mechanism).
- Severity or impact: minor (basis: a docstring; it changes no protective order, exit, close, stored status or capital
  figure).
- Owner: A10 (OP's text, file owner); A11 (FH-30 auditor).
- Cross-reference: P4 AP-44; XF-49; XF-57.
- Depends on: none.
- Rama: no.

##### XF-37 — Exit-leg events and fill reports in production (A11-U-16) (UNKNOWN / NOT ESTABLISHED)
- Area and flow: STUDY 6.7 and 6.13; the runtime side of exit-leg events and fill reports.
- Issue category (and categories examined): runtime evidence (categories examined: flow and state, failure handling,
  consistency across components, on the static side only).
- Intended behaviour and source: not applicable to the runtime question; the static intent sources are cited in the
  records named below.
- Actual code path (static side checked at 970aabf): MON L762-765 (the fill figures are taken from the last history
  entry; a missing average price is read as 0.0), L770-790 (status mapping), L894-908 (PARTIAL), L989-990 (the
  substitution of a zero quantity or price), L1322-1326 (the status event's figures); OP L1809-1829, L1938-1959 (the
  exit-leg branches); OM L148-171, L726-752 (the orders row written from the event).
- Actual behaviour and effective value: how often the outcomes of P4-S127 to P4-S133 occurred in production, how the
  broker reported partial fills of exit legs, whether any OrderFilled carried a substituted quantity or price, and
  whether orders rows of exit legs were written COMPLETE with qty_filled 0 and avg_fill_price NULL: UNKNOWN / NOT
  ESTABLISHED. No new admissible evidence exists (no surviving runtime record was in scope; both legacy machines are
  terminated); the static code was read again and does not decide these questions. One legacy text states a runtime
  count bearing on the last question (all orders rows measured had qty_filled and avg_fill_price zero, IS-263;
  see XF-22); it stays HISTORICAL (plan REV1 section 5.1).
- Evidence and reasoning: lead: P4-S135, P4-S185 (f), (i), (k); STUDY section 17 (A11-U-16). R-16 (A10 AL-10) stays
  UNKNOWN / NOT ESTABLISHED.
- Result and classification: UNKNOWN / NOT ESTABLISHED (runtime evidence needed and not surviving). The static defects
  and weaknesses are recorded separately: XF-19, XF-20, XF-21, XF-22, XF-23. KNOWN DEFECT not considered (no mechanism
  is under test in this record).
- Severity or impact: none assigned (runtime unknown).
- Owner: A11 (its side); A04 (the monitor and broker reports); A10 (AL-10's runtime, kept).
- Cross-reference: A11-U-16; P4-S135; R-16 (A10 AL-10); XF-19 to XF-23; XF-38.
- Depends on: none.
- Rama: no (runtime evidence, not intent, would be needed; none survives in scope).

##### XF-38 — Runtime facts of the structure-exit and exit-fill paths that static reading cannot establish (P4-S185 items other than A11-U-16's) (UNKNOWN / NOT ESTABLISHED)
- Area and flow: STUDY 6.13 (the part-level H34 list, P4-S185 (a) to (e), (g), (h), (j), (l), (m)).
- Issue category (and categories examined): runtime evidence (static side examined in the records named below).
- Intended behaviour and source: not applicable to the runtime questions.
- Actual code path (static side checked at 970aabf): main.py L3427, L3807 and SYS L634 (a); SEM L620-632 and ZA L1277,
  ZA L505, L531-534 (b); SEM L462-501 (c); SEM L606-611 (d); ZA L1111-1112 and SEM L667-672 (e); OP L2323 (g); OP
  L2354-2360 and OM L613 (h); OP L2379-2385, L4510-4528 (j); OP L773-839 and SS L1057-1077, cited only (l);
  broker/rate_limiter.py L202-246 and SS L232-237 as the STUDY cites them (m; not re-read here: the timing question is
  not decided by the code).
- Actual behaviour and effective value: UNKNOWN / NOT ESTABLISHED for each: (a) the production values of the keys read
  and whether the structure exit was ever built or run (committed false, FACT about the file); (b) whether the broker
  ever answered get_positions with None or an unexpected shape, and whether it applied a default protection to a MARKET
  flatten; (c) whether a status event for a flatten order was ever published before its INSERT committed; (d) whether a
  trade ever had more than one SL row qualifying for the trail's read; (e) the broker's answer to a modify with price
  0.0 and to a flatten after the square-off time; (g) whether an open trade reaching this path ever lacked
  entry_actual_price; (h) whether the cost calculator ever failed here; (j) whether an exit leg ever filled after its
  trade was closed or after an SL or TGT fill won while an EOD leg was in flight, and whether two flatten orders were
  ever live for one position; (l) after a restart, whether the monitor re-tracked rehydrated rows and what became of
  exit fills during the downtime; (m) how long broker calls and SQLite writes held the timer and poll threads. No new
  admissible evidence exists.
- Evidence and reasoning: lead: P4-S185.
- Result and classification: UNKNOWN / NOT ESTABLISHED. Separate static records: (a) XF-39; (b) XF-05, XF-46; (c) XF-08;
  (d) XF-12; (e) XF-13, XF-03; (g) XF-25; (h) XF-52; (j) XF-30, XF-03; (l) XF-31; (m) XF-56; (f), (i), (k) in XF-37. KNOWN DEFECT not considered (no mechanism is under test in this record).
- Severity or impact: none assigned (runtime unknown).
- Owner: A11 (its side); A04, A12, P7 for theirs (pointers).
- Cross-reference: P4-S185; XF-37.
- Depends on: none.
- Rama: Rama's legacy statement on whether the structure exit was switched on in production is recorded OPEN (Open
  Issues Register A08-23, 30-Nov-2026); no new question.

##### XF-60 — A raise inside the flatten, after the EXITING mark and the cancels, ends the break exit with no flatten order and no alert; the trade stays EXITING with its resting exits cancelled (ISSUE, latent; KNOWN DEFECT considered, not given) (added at check: AU4 check C, proposed XF-60; RESOLUTION 4)
- Area and flow: STUDY 6.2 and 6.11 (H32, errors); the break exit `_exit_on_break` (E-052) and `_flatten_one` (E-055),
  with `_ltp` (E-059).
- Issue category (and categories examined): failure handling; intended against actual; weakness (detection of an
  unprotected position, operator awareness) (categories examined: intended against actual, logic and calculation
  (non-finite values), flow and state, failure handling, weakness).
- Intended behaviour and source: `_flatten_one`: "Reverse-aware single-position flatten: marketable LIMIT (LTP ± emergency
  buffer), MARKET fallback ... Best-effort — never raises." (IS-202, SEM L413-418); `_exit_on_break`: "SE5: EXITING →
  cancel resting SL+TGT → reverse-aware flatten. STRICT order; abort (and retry next candle) if EXITING cannot be
  marked." (SEM L301-302), and step 2's purpose "cancel resting SL + TGT (so a late leg-fill can't re-open a naked pos)"
  (SEM L324); `_ltp`: "Fallback on any miss so a quote hiccup never blocks a guard" (SEM L635-636); A09's helper
  documents only "Raises: ValueError: exit_side not "BUY"/"SELL", or ltp <= 0." (PM L141-142). All HISTORICAL.
- Actual code path: SEM L317 (mark EXITING, no predicate, XF-03) → L325 (`_cancel_trade_resting_exits`: broker cancels and
  CANCELLED rows, XF-04) → L328 `self._flatten_one(trade, symbol, is_long)` with no try around the call → L436 `ltp =
  self._ltp(symbol, fallback=0.0)` → L437 `if ltp and ltp > 0:` (true for +inf) → L438 `marketable_limit_price(exit_side,
  ltp, EMERGENCY_EXIT_BUFFER_PCT, tick)`, outside the place try (L444-458) → PM L145 lets +inf pass, L150 or L152 call
  `round_to_tick(inf × (1 ∓ 0.01), tick, ...)` → PM L48-56: `Decimal(str(price))` is Decimal('Infinity') and
  `(d_price / d_tick).quantize(Decimal("1"), rounding=...)` raises decimal.InvalidOperation (a subclass of Exception;
  checker's script AU4_CHECK/tools/semantics_check.py on literals) → the raise leaves `_flatten_one` and `_exit_on_break`
  (the alert block L331-347 is not reached) → `on_1m_close` L179-185 logs ERROR "structure_exit_manager.on_close_error".
  Second route (paper only): `_ltp`'s `float(getattr(q, "last_price", 0.0) or 0.0)` at L644 lies outside its try
  (L637-640); the live adapter already casts `last_price` with `float()` inside get_quote (ZA L1787), so a non-numeric
  value can reach L644 only from the injected paper quote provider (ZA L1741-1755).
- Actual behaviour and effective value: FACT: after such a raise the trade is EXITING (SEM L351-356), its resting SL and
  TGT have been sent cancels and written CANCELLED (L365-410), no flatten order is placed, no 'EOD' row is inserted, and
  no break alert is sent; the only trace is the ERROR line. On later candles the trade is no longer selected (SS
  L1207-1250 returns OPEN or PARTIAL only), so SEM does nothing more for it. A12's stuck-EXITING check acts after the
  stuck timeout (ORC L1500-1551; 30 minutes at SYS L474, FACT about the file): with the position still held it resumes
  the trade to OPEN (ORC L1540-1545, L1553); what re-protects it then is A12's (pointer). INTERPRETATION: between the
  raise and A12's resolution the position is open at the broker with no protective order and no alert. Whether a quote
  ever carried an infinite (or, in paper, non-numeric) last price: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: SEM L301-347, L412-458, L634-645; PM L30-57, L127-153; ZA L1741-1755, L1785-1787; SS
  L1207-1250; ORC L1500-1553; SYS L474; checker's semantics script. Lead (cross-part, cited only): P7-S101 row 9
  ("STM, BEM, SBM, SEM ... +inf: a raise in Decimal rounding", INTERPRETATION) and P7-S118 point 15 ("No A11 exit path
  tests for a non-finite price"), which name the raise but not SEM's resulting state; P4-S181 (as corrected) covers NaN
  and non-positive values only.
- Result and classification: ISSUE (a failure-handling weakness the code demonstrates: the strict order leaves the trade
  marked and unprotected when the step after the cancels raises, against "never raises" and SE5's stated order). KNOWN
  DEFECT considered: (a) holds (the `ltp > 0` branch and the helper are the mechanism for the LTP case); (b) holds
  (Decimal('Infinity').quantize raises for certain); (c) not established (no source shows that an infinite quote arises
  under the documented set-up); not given.
- Severity or impact: latent (the switch setting: `structure_exit_enabled: false`, SYS L634, so SEM is not constructed; and a quote value not established) (corrected at resolution: RESOLUTION 4, 7.2: the committed strategy set does yield MIS LIMIT_TRIPLE trades, so the strategy-set clause is dropped; the quote clause is kept as a separate input condition of this record (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)) Draft wording: «latent (switch setting, a strategy set that yields an MIS LIMIT_TRIPLE trade, and a quote value not established)».
  Not minor: it bears on protective orders (cancelled), an exit (not placed), the stored status (EXITING)
  and the detection of an unprotected position.
- Owner: A11 (SEM); A09 (the helper's documented raises, call only); A04 (get_quote and the paper quote provider,
  pointer); A12 (stuck-EXITING resolution and re-protection, pointer).
- Cross-reference: XF-03; XF-04; XF-05; XF-09; XF-10; XF-46; XF-59; P7-S101 row 9 and P7-S118 point 15 (AU7's
  cross-part side; L1-085 as P7-S101 answers it).
- Depends on: none.
- Rama: no.

##### XF-61 — A raise in close_trade's read-back after its commit is logged "close_trade_failed" and skips the OCO cancel, release_used and PositionClosed for a trade that is CLOSED (ISSUE; runtime part UNKNOWN; KNOWN DEFECT considered, not given) (added at check: AU4 check C, proposed XF-61; RESOLUTION 4)
- Area and flow: STUDY 6.5 and 6.11 (H32); the exit-fill handler's close step (FH-30) and close_trade's read-back
  (FH-33).
- Issue category (and categories examined): failure handling; flow and state; weakness (audit-trail integrity)
  (categories examined: intended against actual, flow and state, failure handling, weakness).
- Intended behaviour and source: the handler "Close[s] the trade and release[s] used capital on SL/TGT/EOD fill ...
  finalizes the trade row (OrderManager.close_trade), releases used capital (FundManager.release_used), publishes
  PositionClosed, and unregisters from SmartTgtManager when applicable" (IS-226, OP L2277-2282); the OCO cancel
  exists "so a late fill can't re-open a naked position after we've already claimed the exit" (IS-230, OP
  L2427-2428); close_trade returns the row "read-back for caller (persisted truth)" (OM L707). The failure policy (OP
  L2284-2292) names a None trade, a ValueError and failures of release, publish and unregister; it does not name a raise
  from close_trade after its write. HISTORICAL.
- Actual code path: OM L640-674 (`with self._store.transaction()`: the UPDATE to CLOSED commits when the block ends),
  L695-706 (INFO "trade_closed"), L707 `return self.get_trade(trade_id)` (OM L756-761: `fetch_one`, outside the
  transaction and outside any try); OP L2386-2392 (`except Exception`: `log_exception`, CRITICAL
  "order_placer.close_trade_failed", return) before the alert (L2404-2425), the OCO cancel (L2433-2444), release_used
  (L2448-2468), PositionClosed (L2472-2486) and the trail-count copy and unregistrations (L2488-2526).
- Actual behaviour and effective value: FACT: when the read-back raises, the trade row is already CLOSED with its P&L and
  costs, but the sibling exit leg is not cancelled, used capital is not released, no PositionClosed is published, the
  CO_PLUS_TGT trail count is not copied and the managers are not unregistered; the CRITICAL line says the close failed
  although it was written. INTERPRETATION: the live sibling can then fill and take the double-close branch (XF-26,
  XF-30), and the capital stays used until a backstop corrects it (OP L2468's "reconciler's CAPITAL_DRIFT check",
  A12's, pointer). Whether such a read failure occurred: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: OM L640-707, L756-761; OP L2277-2292, L2369-2392, L2404-2526. Not covered by XF-32 (whose
  subject is routes that leave the trade open) nor by XF-49/XF-50 (MATCH for the sequence and the transaction).
- Result and classification: ISSUE (a failure-handling weakness the code demonstrates: a won close is handled as a failed
  one, against the handler's stated sequence). KNOWN DEFECT considered: (a) holds (the `except Exception` branch); (b)
  holds (any raise from L707 takes that branch and skips the later steps); (c) not established (no source shows the
  read-back failing after a committed write under the documented set-up); not given.
- Severity or impact: no "latent" word (a store read failure is not one of the common brief 5's latent kinds; same
  basis as XF-18). Not minor: it bears on a protective sibling, a capital release and audit-trail integrity.
- Owner: A11 (the handler's branch); A10 (close_trade and the file, OM); A12 (the backstop, pointer).
- Cross-reference: XF-18; XF-26; XF-30; XF-32; XF-49; XF-50.
- Depends on: none (the exception does not escape the handler, so P7-S132 SQ3 does not apply).
- Rama: no.

### 8.4 MATCH records
STATUS: DONE (records XF-39 to XF-59)

Each row: ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless
marked) | Evidence | Result; categories examined; owner; cross-reference. Committed values are FACT about the file;
production values UNKNOWN / NOT ESTABLISHED.

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour | Evidence | Result; categories; owner; cross-reference |
|---|---|---|---|---|---|
| XF-39 | STUDY 6.1: what builds the structure exit and the zone infrastructure | "SE9 -- Dormant when structure_exit_enabled=false: not constructed, no subscribe, no action" (IS-195); "false = StructureExitManager not constructed; zero pipeline change" (IS-010, SYS L634); loader docstring (IS-214, CL L1582-1584); "Shares the ZoneCache/ZoneWarmer infra (so it builds when EITHER retest or structure-exit is on)" (IS-216, main.py L3424-3425); "Dormant unless structure_exit_enabled" (IS-011) | main.py L3426-3427 reads the switch; the zone block runs only if `_v2_on or _struct_exit_on` (L3549); the SEM block only if `_struct_exit_on` (L3807) and refuses without the cache and warmer (L3808-3810); SEM.start is a no-op when disabled (L146-147). Committed: wait_for_retest_enabled false (SYS L529), structure_exit_enabled false (SYS L634), so neither is built; production UNKNOWN | lead: P4-S001 to P4-S006, P4-S009, P4-S010 | MATCH; intended against actual, flow and state, consistency; A01 (main.py), A08 (zone infrastructure), A11 (SEM); P4 AP-01, L1-080 (A08 XW-18), R-47 (A08 XW-15), XF-01, XF-02 |
| XF-40 | STUDY 6.1: the single-SL-owner boot guard | "SE4 -- Single SL owner ... Do NOT co-enable strategy.trailing_sl_enabled" (IS-190); SYS L634 and CL L1585 comments; "Q4(c) capital-safety construction guard ... fail-fast BEFORE any structure-exit / zone infra is built" (IS-216, main.py L3428-3435); the auditor's A4 comment (IS-260, core/config_auditor.py L215-221); a legacy audit asking for this check (IS-259, docs/audit/audit_05jul2026.md L193, L223) | main.py L3436-3443: when `_struct_exit_on is True`, group A is re-run with the strategies and the A4 finding stops the boot (CRITICAL log, store closed, return 3); core/config_auditor.py L222-239: BLOCK when the switch is on and an enabled strategy has trailing_sl_enabled true; stated test expectations tests/unit/test_config_auditor.py L95-132 | lead: P4-S002; code as cited | MATCH; intended against actual, consistency; A01 (main.py), A02 (auditor), A11 (the owner rule's subject); R-47 (A08 XW-15), XF-39 |
| XF-41 | STUDY 6.1 and 6.11: SEM start, stop and the 1-minute close callback | "SE9: subscribe on_1m_close to CandleStore. No-op when disabled" (SEM L145); "Unsubscribe from CandleStore. Idempotent; best-effort" (SEM L164); "CandleStore 1m-close callback. NEVER raises (would break sibling cbs)" (IS-197, SEM L176) | SEM L144-161 (registers once, `_subscribed` guard, INFO log); L163-171 (unregister in a try, WARNING on failure, flags cleared); L175-185 (acts only when enabled and running; any exception from `_process_close` logged ERROR "structure_exit_manager.on_close_error" and not re-raised); main.py L1737-1741 (stop at shutdown when built) | lead: P4-S007, P4-S015, P4-S016, P4-S020 | MATCH; flow and state, failure handling; A11 (A01 for the shutdown call site); E-045, E-046, E-047; XF-01 |
| XF-42 | STUDY 6.2: which trade a candle acts on, and its direction | "SE1 -- MIS / LIMIT_TRIPLE static-leg trades ONLY. CO (SL in broker bracket) and CNC (SL in OCO GTT) are NEVER touched" (IS-187, SEM L28-29); "The OPEN/PARTIAL MIS LIMIT_TRIPLE trade for ``symbol`` ... filtering order_protocol == 'LIMIT_TRIPLE' drops CO_PLUS_TGT (CO) ... CNC is excluded by the product scope. Returns None when there is no such trade" (IS-209, SEM L230-235); "unknown direction — leave the SL alone" (SEM L201) | SEM `_process_close` L187-201 (no symbol, no trade or a direction outside `_LONG`/`_SHORT` (L78-79) returns); `_find_open_limit_triple_trade` L229-254: the store read inside a try (ERROR "structure_exit.trade_lookup_failed", None), rows kept when the symbol matches and the upper-cased protocol is LIMIT_TRIPLE, WARNING "... using first" for more than one. The store query (A03's, SS L1207-1250) gives status OPEN or PARTIAL, qty_filled > 0, ENTRY product MIS or CO, ORDER BY symbol only. CO and CNC trades never reach the manager: CNC by the product filter, CO_PLUS_TGT by the protocol filter. Which same-symbol trade is first is not fixed by the SQL text (INTERPRETATION, P4-S023); what the flatten does in that case is XF-06 | lead: P4-S021, P4-S022, P4-S023 | MATCH; intended against actual, logic, failure handling; A11 (A03 for the query); E-048, E-049; XF-06 (the case of several same-symbol trades), XF-17 |
| XF-43 | STUDY 6.2: the zone set and the zone chosen | "SE2 -- HIGH-confidence zones only (min_zone_confidence). No valid zone → DO NOTHING (leave the current SL)" (IS-188, SEM L30-31); "Reference the candle EXTREME, not the close ... high (LONG) / low (SHORT) keeps trail ... and break ... coherent on the same selected zone" (IS-210, SEM L208-213); "LONG → the highest SUPPORT whose band_low is below ``ref`` ... SHORT → the lowest RESISTANCE whose band_high is above ``ref``" (IS-210, SEM L257-261); "only HIGH-confidence zones drive trail/break" (IS-213, SYS L639) | SEM L204-206 (zone set from A08's `ZoneCache.get`; None returns, see XF-17); L214 (ref = candle high for LONG, low for SHORT); `_select_zone` L256-277: LONG takes support zones whose upper-cased confidence equals `_conf` and band_low < ref and returns the one with the highest band_high; SHORT takes resistance zones with the class and band_high > ref and returns the one with the lowest band_low. Both sides of the cache are read (support for LONG, resistance for SHORT). Committed class HIGH (SYS L639; schema accepts only HIGH, MEDIUM, LOW, CL L1595-1600). The manager applies no age, completeness or touch test of its own (P4-S024, P4-S027): how A08 labels HIGH and how old a set may be stay A08's (CZ-01, CZ-12, FC-05, FC-06) | lead: P4-S024, P4-S025, P4-S026, P4-S027 | MATCH; intended against actual, logic, consistency (with A08's interface); A11 (A08 for the zone cache and the labels); E-050; L1-071 (A08 CZ-01), L1-072 (A08 CZ-12), L1-073 (A08 FC-05), L1-074 (A08 FC-06), L1-081 (A08 XW-20), R-45 (A08 FC-24), R-48 (A08 XW-22), M2 A08 FC-16, L1-061 (A05 HA-16), XF-17 |
| XF-44 | STUDY 6.2: the break decision (E17) | "SE3 -- Break = a 1-MINUTE candle CLOSE beyond the band (+ optional strong close). NEVER an LTP touch / wick" (IS-189, SEM L32-33); "LONG : a 1m candle CLOSE below the nearest HIGH support band AND a strong LOWER close (bearish). SHORT mirror" (IS-185, SEM L9-12); "NOTE the polarity flip vs the entry-side confirm" (IS-211, SEM L282-285); "reuse Phase A's pure strong-close predicate ... byte-identical to the entry-side confirm (only the is_long polarity flips for the exit side)" (SEM L67-69); "a break requires a strong close" and "adverse-frac threshold for the break close (in [0,1])" (IS-213, SYS L637-638) | `_is_confirmed_break` SEM L281-298: close = float(candle.close), buf = break_buffer_pct / 100; LONG broke when close < band_low × (1 − buf), strong = `_strong_close(candle, frac, is_long=False)`; SHORT broke when close > band_high × (1 + buf), strong with is_long=True; False unless broke; False when require_strong_close and not strong. A08's predicate (sr_detector/retest_confirm.py L130-137) is reused, not copied: a private A08 name imported directly (SEM L70), as the comment at SEM L67-69 intends; the dependency on a private name is A08 XW-20's handed point (L1-081) and is not a separate ISSUE here. The decision reads only the candle's close, high and low, the zone's band and three keys; no LTP, no wick test; it runs before the trail on every candle (L219-225). Committed: break_buffer_pct 0.0, require_strong_close true, break_strong_close_frac 0.6 (SYS L636-638; frac range checked by the schema, CL L1602-1606). The threshold's wording across A08's texts is A08 RT-02's; synthetic candles are XF-16; unchecked buffers XF-15 | lead: P4-S028, P4-S029, P4-S030, P4-S032 | MATCH; intended against actual, logic and calculation (signs, polarity), consistency; A11 (A08 for `_strong_close`); E-051; L1-077 (A08 RT-02), R-46 (A08 XW-12), XF-15, XF-16 |
| XF-45 | STUDY 6.3: the trail's steps other than the stop compared with (C10) | "LONG SL → support.band_low × (1 − sl_buffer_pct/100), tick-snapped. SHORT SL → resistance.band_high × (1 + sl_buffer_pct/100), tick-snapped. Two pre-modify guards ... ONLY-TIGHTEN ... WRONG-SIDE : LONG ltp > new_sl · SHORT ltp < new_sl (else skip)" (IS-186, SEM L19-25); "SE6 -- Tighten-only (never widens risk)" (IS-192, SEM L39); "A LONG SL must sit below LTP, a SHORT SL above it ... Pre-check; do NOT send-and-let-broker-reject" (IS-205, SEM L545-547 and L549-551); "Leave the prior SL active; do not crash, do not mark the debounce" (IS-206, SEM L591); "SE8 -- Parity: modify / cancel / flatten all use the adapter's paper/live split" (IS-194, SEM L43-44) | `_trail_sl` SEM L514-598, one caller (L225): new_sl_raw as the docstring says (L525-528, percent units), rounded to the nearest tick of `_tick_for` (L529); only-tighten: LONG returns unless new_sl > current_sl, SHORT unless new_sl < current_sl (L540-543; which stop is current is XF-11 and XF-12); wrong-side: LTP from `_ltp` with the candle close as fallback, LONG skips when ltp <= new_sl, SHORT when ltp >= new_sl, WARNING "structure_exit.skip_wrong_side" (L548-562); limit from A09's `calc_sl_limit_price` (side SELL for LONG, BUY for SHORT; offset XF-47; call only; limit 0.0 is XF-13) (L564-567); `modify_order(order_id, price, trigger_price, symbol)` in a try, WARNING "structure_exit.modify_raised" on a raise (L568-577); success sets the debounce and logs INFO "structure_exit.sl_trailed", failure logs WARNING "structure_exit.modify_failed" and leaves the prior stop and the debounce unset (L579-598). Live branch of the modify: ZA L1128-1147 (limiter token, kite.modify_order, a Kite error returned as success False). L1-033, A11 side: the manager's tick and the adapter's come from one InstrumentCache (main.py L2441, L2522, L3824), so the adapter's nearest re-rounding (ZA L1109-1114) leaves the manager's directional limit as sent (P4-S069; INTERPRETATION); the asymmetry itself is A04 OA-12's. No alert on any trail outcome (P4-S067): the prior protective order stays in place on every failure path; no intent for an alert was found | lead: P4-S054, P4-S057, P4-S061, P4-S062, P4-S063, P4-S064, P4-S066, P4-S067, P4-S068, P4-S069 | MATCH; intended against actual, logic and calculation (signs, units, ticks), failure handling; A11 (A09 for the helper, A04 for modify_order); E-056 (with XF-11, XF-13, XF-14); L1-033 (A04 OA-12, A11 side), XF-11, XF-12, XF-13, XF-14, XF-47 |
| XF-46 | STUDY 6.2: the flatten's MARKET fallback and its order arguments | "Reverse-aware single-position flatten: marketable LIMIT (LTP ± emergency buffer), MARKET fallback ... exit_side is derived from the local trade direction (broker qty sign differs paper vs live) ... Best-effort — never raises" (IS-202, SEM L413-418); "reverse-aware marketable-LIMIT flatten (MARKET fallback)" (IS-185, SEM L17); the adapter's contract: "None (the default) OMITS the field entirely, exactly as `price` does for MARKET orders, so every pre-existing caller — ENTRY, SL, TGT, EOD — is byte-identical on the wire" (IS-250, ZA L523-534; an A04 text) | SEM L434-453: exit side SELL for LONG and BUY for SHORT from the local direction; with a positive LTP a marketable LIMIT (XF-07 for the buffer), otherwise price 0.0 and order_type MARKET; `place_order(symbol, side, qty, price, order_type, intent="INTRADAY", tag="STRUCT_EXIT")`, so variety "regular", trigger 0.0 and market_protection None (ZA L494-506); the adapter sends price None for MARKET and omits market_protection (ZA L647-653, comment L649-651). A raise logs CRITICAL and returns (L454-458; the missing alert is XF-10, the missing retry and leave-open route XF-32). The call matches both A11's text and the adapter's stated contract. Whether Zerodha applied a default protection band to such an order: UNKNOWN / NOT ESTABLISHED (no admissible runtime evidence); whether a protection band should be used is A04 OA-16's subject (R-09, disposition in AU2) | lead: P4-S046, P4-S047 | MATCH, runtime part UNKNOWN / NOT ESTABLISHED; intended against actual, consistency (with A04's contract), failure handling; A11 (the call), A04 (the adapter and its opt-in band); E-055 (with XF-05 to XF-09); P4 AP-08, R-09 (A04 OA-16, added side, disposition in AU2), XF-07, XF-10, XF-32 |
| XF-47 | STUDY 6.3 and 6.10: capital.sl_limit_offset_pct reaches the trail (Q8) | "sl_limit_offset_pct: 0.005 # P0 2026-06-15: SL legs are SL (stop-limit); limit = trigger ± 0.5% so triggered stops fill" (SYS L204); "Mirrors config capital.sl_limit_offset_pct; kept here so the pure helper has a sane fallback when a caller has no config wired" (PM L155-158); loader field "limit offset past trigger for SL (stop-limit) legs" with the check "0 is allowed ... but negative or >= 10% is a typo" (CL L346, L357-363) | main.py L3829-3830 passes `getattr(app_config.system.capital, "sl_limit_offset_pct", 0.005)` to the constructor; SEM L111 (default DEFAULT_SL_LIMIT_OFFSET_PCT 0.005, PM L159) and L125 (`float(...)`); used as a fraction at L565-567. Units agree (fraction in key, loader, constant and helper). Committed 0.005 (SYS L204); production UNKNOWN / NOT ESTABLISHED. The configured key reaches this path, unlike the emergency buffer (XF-07). A11 side of L1-011's SL-offset part and of L1-086: no bypass on the trail; A02-11's design details stay A02's (OPEN QUESTION, kept) | lead: P4-S064, P4-S166 | MATCH; intended against actual, consistency (key, loader, constant), logic and calculation (units); A11 (the read), A02 (the key), A09 (the constant), A01 (main.py argument); E-044 (with XF-15); L1-011 (A02 K-07, SL-offset part, A11 side), L1-086 (A09 PD-20, A11 side), XF-07, XF-13 |
| XF-48 | STUDY 6.4: the fill dispatcher (FH-02) | "Dispatches on fill_entry.leg to the appropriate handler. Called from order_monitor's poll thread; must be thread-safe (OP8)" and "Not our trade (could be from another component or already handled)" (IS-224, OP L1768-1772, L1779); "SL/TGT/EOD → _handle_exit_fill (release capital, close position) ... EOD is reserved for eod_squareoff-originated tracks; it is a valid value today even though eod_squareoff does not currently populate _fill_map" (IS-220, OP L396-404) | OP `_on_order_filled` L1767-1786: the entry is read under `_fill_map_lock` without removal (L1775-1776); no entry returns silently (L1778-1780); ENTRY goes to A10's `_handle_entry_fill` (L1783-1784), every other leg to `_handle_exit_fill` (L1785-1786), which removes the entry under a second lock acquisition (L2294-2296). `_FillEntry` refuses a leg outside {ENTRY, SL, TGT, EOD} (OP L411, L520-524). The events are built only by A04's monitor (MON L999-1012, L1037-1051, L1334-1342); OP subscribes at L693, L697, L700; all run on the poll thread (P4-S076); the monitor publishes OrderFilled once per transition to COMPLETE and untracks (MON L992-994, L1020), so a second OrderFilled for one id finds no entry (INTERPRETATION, P4-S079). The dispatcher does what its texts say. Its silent return is the route by which the structure exit's flatten (XF-09) and A12's exits close nothing here (before a restart; after a restart their 'EOD' rows, still 'OPEN', are rehydrated and a fill closes the trade here as EOD_SQUAREOFF, as XF-31 records for SEM's rows: orders/eod_squareoff.py L1336-1343 and L1686-1693, SS L1057-1077, OP L819-832, FH-37 cited only; OP L2299, OM L105-109) (added at check: AU4 check A, XF-48; RESOLUTION 5.7, 6 (AU4)); the EOD square-off's header claims fill-flow closing ("Publishes PositionClosed via order_monitor fill flow", orders/eod_squareoff.py L11-13, L37), against OP L403-404: A12's text, recorded for A12 in section 5 and section 12, not decided here | lead: P4-S075, P4-S076, P4-S077, P4-S078, P4-S079, P4-M03 | MATCH (A11 side); flow and state, consistency across components, failure handling; A10 (the file), A11 (the exit-leg route), A04 (the events), A12 (its exits' closing); FH-02; XF-09, XF-18 (the get_trade raise inside the dispatch), XF-31. Depends on: P7-S132 (OPEN FOR RAMA), SQ1, for the A12-placed exits only; listed in section 10 |
| XF-49 | STUDY 6.5: the exit-fill handler's sequence and its call sides (FH-30) | "Close the trade and release used capital on SL/TGT/EOD fill ... Pops the _fill_map entry, computes direction-aware gross PnL and round-trip charges, finalizes the trade row (OrderManager.close_trade), releases used capital (FundManager.release_used), publishes PositionClosed, and unregisters from SmartTgtManager when applicable" with its failure policy (IS-226, OP L2276-2292); "Direction-correct gross PnL (EF-3)" and "close_trade first (authoritative DB state + double-close guard)" (IS-228, OP L2362, L2368); the OCO ordering comment (IS-230, OP L2427-2432); "Continue: trade is CLOSED in DB; reconciler's CAPITAL_DRIFT check is the backstop" and "realized_pnl uses NET (after charges)" (IS-231, OP L2468, L2470-2471) | OP `_handle_exit_fill` L2294-2526 in this order: map removal (L2294-2296); reason from the leg (L2299; XF-57); INFO "order_placer.exit_fill_received" (L2301-2312); `get_trade` (L2314; raise XF-18; None gives CRITICAL and return, L2315-2320); entry price, direction from the row or the entry (L2322-2324); product and intent (L2328-2338; XF-53); exit price and quantity from the event (L2340-2341; XF-23); costing (L2345-2360; XF-24, XF-52); gross P&L, LONG as (exit − entry) × qty, any other direction as (entry − exit) × qty (L2362-2366); close_trade (L2369-2378; XF-50) with ValueError and other-exception returns (L2379-2392; XF-26); net P&L from the read-back row (L2394); alert (L2404-2425; XF-51); OCO cancel in a try (L2433-2444; XF-29); `release_used(symbol, exit_price, exit_qty, intent, entry_price, direction, costs, trade_id)` in a try, ERROR on failure and continue (L2448-2468); PositionClosed with the net P&L in a try (L2472-2486); trail-count copy (XF-28) and the two unregistrations in tries (L2488-2526). release_used and PositionClosed run only after a won close (P4-S113). Each step is as the docstring and comments say; release_used's arithmetic (A09 FL-27, L2-07) is cited only and not re-audited (D-49) | lead: P4-S092, P4-S093, P4-S100, P4-S106, P4-S109, P4-S112, P4-S113, P4-S114, P4-S115, P4-S117 | MATCH (sequence and call sides); flow and state, failure handling, consistency; A10 (the file), A11 (the exit side), A09 (release_used), P3 (the managers' own side); FH-30; L2-07 (A09 FL-27, A11 call side), XF-18, XF-23 to XF-30, XF-50 to XF-53, XF-57 |
| XF-50 | STUDY 6.5 and 6.8: close_trade's single transaction and compare-and-swap (FH-33) | "Writes exit_time, exit_price, exit_reason, gross_pnl, charges, net_pnl=gross_pnl-charges, and sets status='CLOSED' in one transaction ... Raises: ValueError: exit_reason not in taxonomy; trade_id not found; or trade is already CLOSED (double-close guard)" (IS-238, OM L521-543); "The WHERE turns the finalize into a compare-and-swap: exactly ONE caller flips the row ... H-2: EXITING stays in the live set ... the exit fill is MEANT to close it, with REAL costs, immediately" (IS-239, OM L553-570); the legacy design's transitions "OPEN,PARTIAL ─► CLOSED (close_trade — SL/TGT/EOD fill ...)" and "EXITING ─► CLOSED ★ H-2 (close_trade accepts EXITING ...)" (IS-255, docs/design/terminal_state_write_guard_design_07jul2026.md L54, L57) | OM close_trade L544-707, only non-test caller OP L2370 (P4-S136): reason checked against {TGT_HIT, SL_HIT, MANUAL_CLOSE, EOD_SQUAREOFF} (L544-548, L95-97); trade read, ValueError when absent (L550-552); the ceiling (L588-611; XF-25, XF-26); net = gross − charges (L613); closure source derived from the reason (OWN_SL, OWN_TGT, OWN_EOD; L628, L105-109) and validated; one `transaction()` with `UPDATE trades SET status = 'CLOSED', ... WHERE trade_id = ? AND status IN ('OPEN', 'PARTIAL', 'EXITING')` (L640-673); rowcount 1 wins; otherwise WARNING "close_trade.cas_no_op" and ValueError (L675-694); a won close returns the read-back row (L707). Terminal and not-yet-open rows are not updated, so the terminal-status trigger is never tripped from here (P4-S105). The single transaction and the compare-and-swap are as stated. Not covered here: no exit quantity is stored (XF-27), the stale line reference at OM L562 (XF-34) | lead: P4-S103, P4-S104, P4-S105, P4-S136 | MATCH (the transaction and the compare-and-swap); intended against actual, flow and state, consistency (with the schema trigger); A10 (the file), A11 (the close), A03 (the schema and trigger); FH-33; L1-028 (A03 R-02, the close's own predicate, A11 side), XF-25, XF-26, XF-27, XF-34, XF-58 |
| XF-51 | STUDY 6.5: the exit alert and its TGT/SL-only gate (FH-31) | "Telegram alert: TARGET HIT / STOP LOSS HIT (optional). EOD exits are intentionally excluded — covered by EOD DAILY SUMMARY" (IS-229, OP L2404-2405); "Label (emoji + word) comes from the canonical exit_reason; the P&L SIGN comes from the SIGNED net P&L — the SAME value persisted in trades.net_pnl ... NEVER a leg/outcome assumption" (IS-233, OP L2252-2261) | OP L2406: alert only with a notifier and exit_reason TGT_HIT or SL_HIT, after a won close; `_format_exit_alert` (staticmethod, OP L2242-2273): "TARGET HIT" for TGT_HIT, "STOP LOSS HIT" otherwise (reached only for SL_HIT, given the gate), sign from `float(net_pnl) >= 0`, net P&L from the read-back row (L2394), title with the mode, body with exit price, direction and absolute net P&L; `notifier.send(severity="INFO", ..., source_module="order_placer")` in a try, ERROR on failure (L2416-2425). EOD-leg closes send no alert here, as the comment says. INTERPRETATION: the EOD leg also carries the emergency exit's flatten (P2's) and, after a restart, a structure-exit flatten (XF-31); those paths alert at their own start (the structure exit's break alert, XF-10); whether the EOD daily summary covers them is A14/A15's and not traced. The leave-open routes that end before this point are XF-32 | lead: P4-S110, P4-S111 | MATCH; intended against actual, consistency (label and sign with the stored row), failure handling; A10 (the file), A11 (the exit alert), A14 (the notifier); FH-31; P4 AP-31, XF-10, XF-31, XF-32 |
| XF-52 | STUDY 6.5: a costing failure on the exit-fill path | "FAIL-OPEN BY DESIGN: a cost-calculation failure must NEVER block a capital release ... logged LOUDLY so it is attributable rather than silent. Mirrors order_placer.py's existing policy on the normal exit path deliberately — one policy, not two" (IS-249, broker/cost_calculator.py L320-327, an A04 text that names this path) | OP L2345-2360: `round_trip_breakdown(qty, entry_price, exit_price, product)` in a try; any exception gives `log_exception`, ERROR "order_placer.cost_calc_failed" with trade and product, charges 0.0 and cost_breakdown None; the close then writes net = gross − 0.0 (OM L613) and the six cost columns NULL (OM L665-670); release_used gets costs 0.0 (OP L2456) and PositionClosed the gross figure as net (L2479). The handler does what the stated policy says (fail open, loud log); the marks of a failure are the ERROR line and the NULL cost columns (P4-S102). The policy's weakness (no failure flag, capital figures off by the costs) is A04 CG-07's record (L2-06, AGREED, TG26), kept unchanged; A11 records no second ISSUE on the same subject, since the handler follows the stated intent | lead: P4-S098, P4-S102 | MATCH (A11 side); intended against actual, failure handling, consistency (with the E4 wrapper's policy); A10 (the file), A11 (the exit-fill call), A04 (the calculator and the policy, CG-07 kept); FH-30; P4 AP-26, L2-06 (A04 CG-07, A11 side), XF-24, XF-49 |
| XF-53 | STUDY 6.5 and 6.10: product and intent for a protocol outside the map (FH-35 as used) | "order_protocol → broker product code, used to derive product for CostCalculator and intent for FundManager.release_used on exit. The trades table does not persist product/intent, so we recover them from the protocol cached on _FillEntry" (IS-004, OP L421-424); "Derive product/intent from the cached order_protocol ... protocol is authoritative at fill time" and "safe default: intraday" (IS-227, OP L2326-2327, L2337) | OP L2328-2338: `_PROTOCOL_TO_PRODUCT.get(protocol, "")` (CO_PLUS_TGT → CO, LIMIT_TRIPLE → MIS, OP L425-428); an empty result logs WARNING "order_placer.exit_fill_unknown_protocol" with trade and protocol and uses MIS; intent from the shared PRODUCT_TO_INTENT (core.constants, imported OP L430) with an "INTRADAY" default that the two-value product never needs (P4-S095). trades.order_protocol is NOT NULL (core/schema.sql L166). A protocol outside the two keys (one added later, or an empty string on a rehydrated row, OP L830, FH-37 cited only) is costed and released as MIS/INTRADAY with one WARNING per fill: the site's posture is as its comment states. The cross-site difference in unknown-product postures is A01 M-28's (L1-007, AGREED, A01's part only; "the site postures are their owners'"): this site's posture is "MIS, WARNING" | lead: P4-S094, P4-S095 | MATCH; intended against actual, consistency across components, failure handling; A10 (the file), A11 (the exit-fill use), A01 (the constant); FH-35 (the map as used); P4 AP-30, L1-007 (A01 M-28, A11 site posture), R-51 (A10 AS-28), L1-052 (A04 CG-06, added side, disposition in AU5), XF-57 |
| XF-54 | STUDY 6.6: how the OCO helper reaches the adapter (FH-32, `_resolve_adapter`) | "Reach through the engine to the shared broker adapter" (IS-235, OP L4569); "Best-effort: a failed cancel logs but does not raise -- the reconciler picks up any orphans" (IS-234, OP L4474-4489) | OP `_resolve_adapter` L4568-4574: `getattr(self._engine, "_co", None)` and its `_adapter`, else the engine's `_limit` and its `_adapter`; called at L4501; None gives CRITICAL "order_placer.oco_no_adapter CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" and no cancels (L4501-4507). The placer's own `self._adapter = broker_adapter` (OP L662, comment L661 "FIX-072: Optional broker adapter for margin cache invalidation on 16388") is not used here. In the committed wiring both routes reach one object: FEE's `_co` and `_limit` (FEE L64-65; main.py L3040) are the two protocols built with `adapter=broker_adapter` (main.py L3014, L3018), stored as `self._adapter` (orders/order_protocol_co.py L83; orders/order_protocol_limit.py L159). So the variety-carrying cancel (L4531) goes to the shared adapter, as the docstring says. The private-attribute coupling is a weakness only under another wiring (an engine without these attributes): the same pattern on A10's entry-failure cancels is A10 AS-09's record (L1-092, OPEN QUESTION, Open Issues Register A10-30), kept unchanged; whether A11's site of the pattern should carry its own ISSUE is put to Claude in section 12 | lead: P4-S119, P4-S120 | MATCH (committed wiring); intended against actual, consistency across components, weakness (examined); A10 (the file and the engine), A11 (the OCO helper's use), A04 (the adapter); FH-32 (the adapter route); P4 AP-33, L1-092 (A10 AS-09, added side, disposition in AU1), XF-29; design note, not a finding: the private-attribute route is noted beside XF-28's weakness (`self._om._store`) and A10 AS-09's pattern; XF-54 stays MATCH, its behaviour matching OP L4569's stated intent; no new record (corrected at resolution: RESOLUTION 8.7) |
| XF-55 | STUDY 6.4 and 6.7: an exit leg the broker no longer reports (orphan) | "OM11 extension: empty history is unexpected for a tracked order. After 3 consecutive empties treat as orphan — broker may have lost it" and "Fail-safe ... Better to fire a false-positive orphan callback (reservation released, manual review) than miss a real orphan" (IS-246, MON L706-707, L721-724; A04 texts); the callback's alert "Action: Soft kill triggered." (IS-254, main.py L834-837) | MON L705-757: after three empty histories, with the second source unavailable or not listing the order, `_fire_orphan` calls the orphan callback and untracks (MON L871-875); main.py `_make_orphan_cb` (L820-843, wired at L3005): CRITICAL log, `kill_switch.soft_kill(reason="orphan_order:...")`, CRITICAL alert "Orphan Order Detected". No order event is published on this path, so OP's map entry stays and OM's row keeps its last status (P4-S091, P4-S133). For an exit leg the operator is alerted at CRITICAL and new entries are stopped (soft kill, A13's consequence); the trade and its row are left for manual review, as the comments describe. The kill switch's own effects are A13's; the second-source check is A04's | lead: P4-S091, P4-S133 | MATCH; failure handling, flow and state, intended against actual; A04 (the monitor), A01 (the callback in main.py), A13 (soft kill), A11 (the exit leg's fate); FH-02 (no event reaches it); P4 AP-36, XF-32 |
| XF-56 | STUDY 6.4, 6.6 and 6.11: the thread that runs the exit-fill writes and the OCO cancels | "Called from order_monitor's poll thread; must be thread-safe (OP8)" (IS-224, OP L1771-1772); "Runs after close_trade (which guards against double-exit) and before release_used" (IS-230, OP L2429-2432) | The handlers, the close, the OCO cancels, release_used and PositionClosed run on the monitor's poll thread inside the OrderFilled dispatch (P4-S076, P4-S169); each watched order is processed in its own try, `order_monitor.process_order_failed` logged on a raise (MON L618-630); OP's `_fill_map_lock` is held only for the get or pop (OP L647, L1775-1776, L2295-2296); writes use `BEGIN IMMEDIATE` and a 30-second busy timeout (SS L236, L527-531); no lock is held across a broker call or the close (P4-S170). INTERPRETATION (P4-S171, P4-S126): a limiter wait in a cancel or a busy wait in a write delays the other watched orders of that cycle; no stated limit on that delay was found. Thread use and locking are as the texts say; the cross-part races are AU7's | lead: P4-S126, P4-S169, P4-S170, P4-S171 | MATCH; flow and state (threads, locks), failure handling; A04 (the poll loop), A10 (the file), A11 (the exit side); FH-30, FH-32; P4 AP-39, XF-18 (what a raise inside the dispatch does) |
| XF-57 | STUDY 6.10: FH-35's maps and settings where the exit-fill code uses them; L1-008's A11 questions | "BL-7d: exit-leg → OrderManager.close_trade exit_reason taxonomy. Must match orders.order_manager._VALID_EXIT_REASONS" (IS-221, OP L413-414); "Keep in lockstep with order_reconciler._PRODUCT_TO_INTENT" (IS-004, OP L421-424); "MANUAL_CLOSE is deliberately ABSENT: order_placer's _LEG_TO_EXIT_REASON never produces it" (IS-241, OM L99-104) | `_LEG_TO_EXIT_REASON` (OP L415-419: SL → SL_HIT, TGT → TGT_HIT, EOD → EOD_SQUAREOFF), used at OP L2299; its three values are members of `_VALID_EXIT_REASONS` (OM L95-97) and keys of `_EXIT_REASON_TO_CLOSURE_SOURCE` (OM L105-109), so close_trade's two validations cannot fail for a mapped leg. `_PROTOCOL_TO_PRODUCT` (OP L425-428) used at OP L2328 (XF-53); the reconciler name in its comment is at the baseline the shared constant imported as `_PRODUCT_TO_INTENT` (ORC L101-104), the same object OP imports (OP L429-430); both products OP's map yields (CO, MIS) are keys of it (core/constants.py L5-10), so the lockstep the comment asks for holds. `_TERMINAL_ORDER_STATUSES` (OP L435-437) is not used by this code (its uses OP L2699, L4261 are P1's and P2's); the OCO helper uses its own set (XF-29). Settings: `self._smart_tgt_manager` gates the trail-count copy and one unregistration (OP L2489-2515); `self._breakeven_manager` (OP L622) is None in the committed wiring; `smart_tgt_config` and `emergency_exit_buffer_pct` are not read on the exit path (P4-S158). L1-008, A11 side: no import in SEM is unused (each name at SEM L55-70 is used); the unused import A01 M-31 names is orders/shadow_tracker.py L56, a P6 file (AU6's); the SEM "mirror" texts are XF-33 | lead: P4-S155, P4-S156, P4-S157, P4-S158, P4-S159 | MATCH; consistency across components, intended against actual; A10 (the file), A11 (the exit-fill use), A01 (the shared constant); FH-35 (as used by FH-30 and FH-32); L1-008 (A01 M-31, A11 side), L1-007 (A01 M-28), XF-29, XF-33, XF-53 |
| XF-58 | STUDY 6.9: the first exit fill closes the trade with its own leg's reason; the close accepts EXITING | "H-2: EXITING stays in the live set (an emergency/HARD_KILL flatten leaves a trade EXITING while its MARKET exit is in flight; the exit fill is MEANT to close it, with REAL costs, immediately)" (IS-239, OM L565-570); "EXITING is a TRANSITIONAL state ..., so the exit fill is meant to close it" (IS-264, tests/unit/test_h2_exiting_close_release.py L14-16, a stated test expectation); "close_trade raising ValueError("already CLOSED") means a double-fire (e.g. OCO SL+TGT race): log WARNING, skip release_used + publish" (IS-226, OP L2288-2289); "EXITING ─► CLOSED ★ H-2 (close_trade accepts EXITING ...)" (IS-255, L57) | Guards on the exit-fill path: the map removal per internal id (OP L2294-2296), the close's compare-and-swap over OPEN, PARTIAL, EXITING (OM L640-673, L661) and, after a won close, the OCO cancel (XF-29). So the first exit fill to reach the handler for an OPEN, PARTIAL or EXITING trade closes it with its own leg's reason, whichever path started the exit (an SL fill on a trade the structure exit or the kill switch marked EXITING closes as SL_HIT and OWN_SL); a later fill takes the ValueError branch (XF-26, XF-30). Exactly one close and one release per trade on this path (P4-S113). This is what the texts describe. Not covered here: the absent status re-read and kill or session reads on the structure exit's side (XF-03), the EOD leg in flight (XF-30), restart (XF-31); the cross-part races are AU7's. Fact noted for Claude: close_trade's comment says a caller declares OWN_KILL by passing closure_source (OM L623-625; core/closure_source.py L46), and no non-test caller passes it (the only caller, OP L2369-2378, passes none; git grep of OWN_KILL); closure classification is A12's, so this is put to Claude in section 12, not assessed here | lead: P4-S105, P4-S151, P4-S152 | MATCH; flow and state, consistency (classification by the filled leg), intended against actual; A10 (the file), A11 (the close), A12 (closure classification), A13 (kill-path exits); FH-30, FH-33; XF-03, XF-26, XF-29, XF-30, XF-31, XF-50 |
| XF-59 | STUDY 6.11: SEM's helpers `_ltp`, `_tick_for`, `_now_iso` and `_broker_mis_qty` as helpers | "Current LTP via adapter.get_quote (bare-symbol key). Fallback on any miss so a quote hiccup never blocks a guard" (SEM L635-636); "Instrument tick for ``symbol`` (DEFAULT_TICK fallback) — mirror breakeven_manager.py:104-112" (SEM L648-649); "Absolute MIS qty for ``symbol`` at the broker, or None on fetch failure (caller errs toward flattening). 0 = broker reports flat. Parity: live qty is signed, paper qty already abs — abs() covers both" (IS-208, SEM L621-623); "SE8 -- Parity" (IS-194, SEM L43-44) | `_ltp` (SEM L634-645): `get_quote([symbol])` (the adapter strips the "NSE:" prefix, ZA L1774); exception, missing key or a price not > 0 returns the caller's fallback. `_tick_for` (L647-656): DEFAULT_TICK 0.05 (PM L27) with no cache, on a raise, or for a falsy or non-positive tick (a NaN tick also falls back, since NaN > 0 is False); main.py passes the shared instrument cache (L3824); the cited breakeven_manager.py L104-112 matches at the baseline (P4-S150). `_now_iso` (L667-672): `now_fn().isoformat()`, falling back to core.time_authority.now_ist on a raise; used only for timestamps (P4-S148). `_broker_mis_qty` (L620-632): `get_positions()` in a try (WARNING and None on a raise), `abs(int(qty or 0))` of the first row with the symbol and product "MIS", else 0. Each helper does what its docstring says. What the callers do with their results is recorded elsewhere: the None, [] and unexpected-response readings (XF-05, R-10), the per-symbol quantity and the sign (XF-06), the NaN-close fallback in the trail (XF-16), `_candle_ts` (E-061) in XF-14 and `_get_sl_leg` (E-057) in XF-12 | lead: P4-S041, P4-S044, P4-S053, P4-S148, P4-S150 | MATCH (the helpers as helpers); failure handling, logic (fallbacks, units, ticks), consistency (paper and live parity; the Live branch read); A11 (SEM), A04 (get_quote, get_positions), A09 (DEFAULT_TICK); E-058, E-059, E-060, E-062; XF-05, XF-06, XF-12, XF-14, XF-16 |

##### XF-20 — An exit leg that stays PARTIAL meets no timeout, re-placement or alert; the monitor's texts disagree on whether exit legs keep the timeout (MATCH (A11 side); the A04 text conflict is A04 MO-16's, cited) (result changed at check: AU4 check A, XF-20; RESOLUTION 2.3; the block moved from draft section 3 to this table's section, ID kept) Draft wording: «(ISSUE, with MATCH parts)»
- Area and flow: STUDY 6.7 (B7); A04's stuck-PARTIAL handling as it applies to exit legs (call side and contract
  only), and A11's code.
- Issue category (and categories examined): consistency across components (conflicting texts); flow and state
  (categories examined: intended against actual, flow and state, failure handling, consistency across components).
- Intended behaviour and source: conflicting A04 texts: "Exit legs (SL/TGT/EOD) keep the timeout path" (IS-243,
  MON L891-892) against "timeout-based fallback for non-ENTRY legs stuck in PARTIAL ... exit legs are exempt" (MON
  L942-944) and, for the fill timeout, "Exit legs (SL/TGT/EOD) are exempt: they must remain open until price crosses or
  EOD squareoff handles cleanup" (IS-244, MON L1079-1081).
- Actual code path: MON._handle_partial L894-908 (fill figures updated; transition PARTIAL, which publishes
  OrderStatusChanged), L942-977 (timeout skipped for SL, TGT and EOD), L979 (no OrderFilled on PARTIAL); MON
  L1085-1086; OP L1939 (PARTIAL ignored); OM L148-171 (the row written PARTIAL with the monitor's figures).
- Actual behaviour and effective value: FACT: an exit leg in PARTIAL stays watched, live at the broker for its
  remainder, with no timeout, re-placement or alert in the monitor or in A11's code; the trade stays open until the leg
  completes (then XF-49's close) or A12's EOD square-off acts (pointer). The leg's remainder keeps protecting, as
  IS-244 intends (MATCH part).
- Evidence and reasoning: lead: P4-S090. MON L891-892, L942-944, L979, L1079-1086.
- Result and classification: MATCH (A11 side); the A04 text conflict is A04 MO-16's, cited (L1-049: ISSUE, AGREED, A04 treatment group TG21); on A11's side the behaviour (no action; the leg's remainder stays live and protecting until it completes or A12's EOD square-off acts) matches IS-244 (MON L1079-1081: "they must remain open until price crosses or EOD squareoff handles cleanup"), and a lack of intent evidence alone does not make an ISSUE (result changed at check: AU4 check A, XF-20; RESOLUTION 2.3). Draft wording: «ISSUE, with MATCH parts (the conflict between A04's texts is resolved one way by the
  code; A04 MO-16 keeps its record; A11's side has no mechanism and none is required by any A11 source)». KNOWN DEFECT
  not considered: (a) fails on A11's side (no mechanism); the monitor's mechanism is A04's.
- Severity or impact: no severity word: the conflict is in A04's texts; A11's code changes nothing here.
- Owner: A04 (the monitor and its texts, A04 MO-16 kept); A11 (no handling on its side); A12 (EOD square-off, pointer).
- Cross-reference: P4 AP-21; L1-049 (A04 MO-16); XF-37.
- Depends on: none.
- Rama: no.


### 8.5 Handoffs to other topics
STATUS: DONE (12 topic rows, one FH-37 row and one row for the other A11 parts)

Every line below is a pointer. No other topic's record is changed: each one cited stays as its topic recorded it ("kept"),
and A11's side is in the AU4 record named. A12, A13, A14 and A15 have no record cited here; the AU4 records name the
facts that fall to them.

| Topic | Their ID(s) cited | What A11 hands or cites | AU4 record(s) |
|---|---|---|---|
| A01 (main.py) | M-28, M-31 | Cites M-28 for the shared `_PRODUCT_TO_INTENT` constant and A11's posture at its site (XF-53, XF-57). Cites M-31: the unused import it names is in orders/shadow_tracker.py L56, a P6 file (AU6), and SEM has none (XF-57). Hands the main.py side of these: the wiring try, where a raise after SEM.start() leaves the callback registered and skips the stop (XF-01); the census line in the same block (XF-02); the arguments passed to SEM (XF-07, XF-47); the soft-kill callback for an orphan exit leg (main.py L834-837, XF-55); the construction, boot guard and shutdown call sites (XF-39 to XF-41) | XF-01, XF-02, XF-07, XF-39, XF-40, XF-41, XF-47, XF-53, XF-55, XF-57 |
| A02 (configuration) | K-07, K-22, K-66 | Cites K-07: capital.emergency_exit_buffer_pct is not read by SEM, which uses the literal constant (XF-07); the sl_limit_offset part of the same point reaches SEM and takes effect (XF-47). Cites K-22: no range or sign check on the structure_exit keys, and structure_exit.sl_buffer_pct is not tied to sr_detector.sl_buffer_pct (XF-15). Cites K-66 (R-23) for the committed structure_exit values, which are FACT about the file only (XF-39, XF-43 to XF-45). Hands the config auditor's owner rule as SEM's subject (XF-40) | XF-07, XF-15, XF-39, XF-40, XF-43, XF-44, XF-45, XF-47 |
| A03 (schema) | R-02, R-03, R-14 | Cites R-02, the trigger: SEM's EXITING mark has no from-state predicate (XF-03), while close_trade has its own predicate (XF-50). Cites R-03, no guard on orders.status (XF-04, XF-22, XF-29). Cites R-14, multiplicity, kept UNKNOWN (XF-12; added side, disposition in AU3). Hands the schema comment on EXITING, which names only the kill switch (XF-35, A03's text), and the product scope of get_open_intraday_positions as SEM relies on it (XF-42) | XF-03, XF-04, XF-12, XF-22, XF-29, XF-35, XF-42, XF-50 |
| A04 (adapter, monitor, costs) | OA-12, OA-16, CS-01, CS-10, MO-05, MO-16, RD-05, CG-02, CG-05, CG-06, CG-07, CG-23 | Cites each as kept. Hands the A04-side facts that A11's records rest on (A04 decides on them): the Kite REJECTED-to-FAILED mapping, with EXPIRED never mapped (XF-21); the event figures written to exit-leg orders rows (XF-22); no mark on a substituted quantity or price (XF-23); the monitor's conflicting texts on exit-leg timeouts (A04 MO-16's own subject, cited; XF-20 MATCH on the A11 side) (corrected at check: AU4 check F, section 5, A04; RESOLUTION 2.3) Draft wording: «the monitor's conflicting texts on exit-leg timeouts (XF-20)»; a round-trip contract that carries no direction (XF-24); the contract for a zero price (XF-25); get_positions returning [] for an unexpected response (XF-05); the cancel result contract (XF-04, XF-29); MARKET sent without market_protection (XF-46, with OA-16 as added side, disposition in AU2); get_quote's last price taken without a finite test (XF-60, pointer) (added at check: AU4 check F, section 5, A04 (if accepted); RESOLUTION 4); costing fail-open (XF-52); the poll thread (XF-56); the orphan exit leg (XF-55); the monitor loop's lack of redelivery after a raise (XF-18); modify's snap (XF-13, XF-45); get_quote and get_positions as SEM's helpers call them (XF-59); the adapter reached through a private attribute (XF-54); runtime exit-leg reports (XF-37) | XF-04, XF-05, XF-07, XF-13, XF-18, XF-20 to XF-25, XF-29, XF-37, XF-45, XF-46, XF-52, XF-54, XF-55, XF-56, XF-59 |
| A05 (candle feed) | CA-05, CA-25, HA-03, HA-16 | Cites CA-05 (synthetic candles), CA-25 (the read API) and HA-03, all added side, disposition in AU3 (XF-16, XF-41, XF-43), and HA-16 (XF-43). Hands two points: a NaN close, which passes the trail's wrong-side guard when the quote fails (XF-16); and whether 1-minute closes reach SEM at the baseline while the tick-to-candle feed is dormant (section 12) | XF-16, XF-41, XF-43 |
| A08 (zones) | CZ-01, CZ-12, FC-05, FC-06, FC-11, FC-16, FC-24, VO-11, RT-02, XW-01, XW-02, XW-12, XW-15, XW-18, XW-20, XW-22 | Cites each as kept. Hands: SEM's direct import of A08's private `_strong_close` (SEM L70), recorded within A08 XW-20's point (L1-081), with no separate ISSUE (XF-44); a zone set that is missing or past its TTL leaves an open trade unmanaged with no log line (XF-17, SEM side); the census entry (XF-02, with XW-02); the Phase A buffer key, which is not tied to SEM's key (XF-15) | XF-02, XF-15, XF-17, XF-39, XF-40, XF-43, XF-44, XF-45, XF-47 |
| A09 (formulas) | PD-04, PD-20, FL-09, FL-27 | Cites PD-04: calc_sl_limit_price can return 0.0 and SEM does not check it (XF-13; added side, disposition in AU3). Cites PD-20: SEM uses the EMERGENCY_EXIT_BUFFER_PCT constant (XF-07), while the sl_limit_offset reaches SEM (XF-47). Cites FL-09 (added side, disposition in AU5) and FL-27 (D-49) for release_used on the exit side (XF-25, XF-49). Cites DEFAULT_TICK as SEM's fallback (XF-59); marketable_limit_price documents only ValueError while Decimal rounding raises InvalidOperation on +inf (XF-60, call only) (added at check: AU4 check F, section 5, A09 (if accepted); RESOLUTION 4) | XF-07, XF-13, XF-25, XF-47, XF-49, XF-59 |
| A10 (placer and OM, entry side and file owner) | AL-10, AS-09, AS-28 | Cites AL-10 for the runtime of exit-leg events, kept (XF-37); AS-09 for the OCO helper's adapter route (XF-54; added side, disposition in AU1; whether A11's site should carry its own ISSUE is a section 12 point); AS-28 (XF-53). Hands A10's own texts: close_trade's stale "order_placer.py:2249" pointer (XF-34) and `_FillEntry`'s "populated for symmetry" (XF-36 as corrected) (corrected at check: AU4 check F, section 5, A10; RESOLUTION 6 (AU4)) Draft wording: «`_FillEntry`'s "not consulted" (XF-36)». Hands, call side only: OM.get_trade raising (XF-18); close_trade's raises, ceiling and partial-exit WARNING (XF-26, XF-27); OM's private `_store` (XF-28); an entry price of NULL or 0 at fill (XF-25); SL-row multiplicity at placement (XF-12); the entry branches of the handlers, not audited here (XF-19, XF-48); close_trade's read-back after the commit (XF-61, call side) (added at check: AU4 check F, section 5, A10 (if accepted); RESOLUTION 4) | XF-12, XF-18, XF-19, XF-22, XF-25 to XF-28, XF-31, XF-34, XF-36, XF-37, XF-48 to XF-54, XF-56 to XF-58 |
| A12 (square-off, CHECK1, reconciliation, closure classification) | none cited | Hands these as pointers; A12 decides on each: stuck-EXITING resolution of a SEM flatten whose fill closes no trade (XF-09; allocation note P7-S126 / P4-S191) (corrected at check: AU4 check F, section 5, A12; RESOLUTION 6 (AU4), 9.1) Draft wording: «(XF-09; P7-S132 SQ1)»; the remainder after a partial exit fill (XF-27); the reverse position left by a fill after the close (XF-30); CHECK1 classification of a rehydrated SEM flatten row (XF-31); the backstop for routes that leave a trade open (XF-18, XF-19, XF-32); the EOD square-off doing the same steps in the same order (XF-08); SEM reading no session-close or square-off state (XF-03); the orders/eod_squareoff.py header text against OP L403-404 (XF-48, section 12); OWN_KILL never passed to close_trade (XF-58, section 12); the restart split of A12's own EOD rows: after a restart they are rehydrated and a fill closes the trade through OP as EOD_SQUAREOFF (XF-48 as corrected; P7-S132 SQ1 not answered); the docs/closure_source_contract.md writer columns for OWN_EOD and OWN_KILL (IS-465; with XF-58); the stuck-EXITING re-protection after a raise in the flatten (XF-60) and the capital backstop after a skipped release (XF-61) (added at check: AU4 check F, section 5, A12; RESOLUTION 4, 5.7, 6 (AU4)) | XF-03, XF-05, XF-08, XF-09, XF-18, XF-19, XF-20, XF-24, XF-27, XF-30, XF-31, XF-32, XF-48, XF-58 |
| A13 (kill switch) | none cited | Hands: SEM reads no kill-switch state before its mark and flatten (XF-03, call side only); the kill switch's helper, set against SEM's cancel write as a contrast (XF-04); soft kill and the orphan exit leg (XF-55); kill-path exits, classified by the filled leg (XF-58) | XF-03, XF-04, XF-55, XF-58 |
| A14 (alerts) | none cited | Hands: the break alert is sent whatever the flatten's outcome, and a failed send leaves no log line (XF-10, notifier call side); no route that leaves a trade open after its exit leg filled alerts the operator (XF-32); the exit alert's gate (XF-51, MATCH); no break alert when the flatten raises (XF-60) and no exit alert after a committed close whose read-back raised (XF-61) (added at check: AU4 check F, section 5, A14 (if accepted); RESOLUTION 4) | XF-10, XF-32, XF-51 |
| A15 (telemetry, census) | none cited | Hands: the census line reads "NEVER-CONSTRUCTED [expected]" for the structure exit whether or not it is built (XF-02; the census mechanism is A15's) | XF-02 |
| FH-37 (rehydration; P7 and A10) | FH-37 | Cited only (D-49, D-52 D1): the rehydration of a SEM flatten row that is still OPEN (XF-31) | XF-31 |
| Other A11 parts (each disposition there; AU4 gives only its side) | as listed | AU1: L1-092 (A10 AS-09). AU2: R-09 (A04 OA-16); L1-011 and L1-045 (also AU2). AU3: L1-059 (A05 CA-05), R-07 (A03 R-14), R-15 (A09 PD-04), R-43 (A05 CA-25), M2 A05 HA-03; the P3 managers' side of the unregistrations and the trail-count copy (XF-28, XF-49). AU5: L1-052 (A04 CG-06), L1-089 (A09 FL-09), R-41 (A04 CG-23); R-10 (also AU5). AU6: L1-048 (A04 MO-05); the shadow-tracker import of A01 M-31. AU7: L1-028 and R-16 (also AU7); Q7 consolidation (states and sources of truth, section 1.4); the restart route (XF-31); the P7-S132 dependencies (section 10); for AU7, P7-S101 row 9 and P7-S118 point 15 (L1-085 as P7-S101 answers it) as the cross-part side of XF-60 (added at check: AU4 check F, section 5, other A11 parts (if accepted); RESOLUTION 4, 12 item 2) | XF-12, XF-13, XF-16, XF-23, XF-25, XF-28, XF-31, XF-37, XF-41, XF-43, XF-46, XF-49, XF-50, XF-52, XF-53, XF-54, XF-57 |

### 8.6 Totals
STATUS: DONE

Records: 61 (XF-01 to XF-61; no ID reused or renumbered; counted by tools/counts.py over the assembled section 8) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «59 (XF-01 to XF-59)»).

| Result | Count | Records |
|---|---|---|
| ISSUE | 37 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «36») | XF-01 to XF-19, XF-21 to XF-36, XF-60, XF-61 (added at check: AU4 check C; RESOLUTION 4). With MATCH parts (or a MATCH part): 12 (XF-03, XF-05, XF-06, XF-07, XF-08, XF-14, XF-17, XF-19, XF-26, XF-28, XF-29, XF-32). With an UNKNOWN / NOT ESTABLISHED part (runtime or intent): 10 (XF-12, XF-13, XF-16, XF-21, XF-22, XF-23, XF-25, XF-27, XF-60, XF-61) (corrected at resolution: AU4 check F, section 6; RESOLUTION 2.3, 4, 13; recomputed at assembly; draft wording: «XF-01 to XF-36. With MATCH parts (or a MATCH part): 13 (XF-03, XF-05, XF-06, XF-07, XF-08, XF-14, XF-17, XF-19, XF-20, XF-26, XF-28, XF-29, XF-32). With an UNKNOWN / NOT ESTABLISHED part (runtime or intent): 8 (XF-12, XF-13, XF-16, XF-21, XF-22, XF-23, XF-25, XF-27)») |
| UNKNOWN / NOT ESTABLISHED | 2 | XF-37 (A11-U-16), XF-38 (the other P4-S185 items) |
| MATCH | 22 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «21») | XF-20 (MATCH on the A11 side, A04 MO-16 cited; block form after the table; result changed at check: AU4 check A, XF-20; RESOLUTION 2.3), XF-39 to XF-59 (draft wording: «XF-39 to XF-59»). XF-46 has a runtime part UNKNOWN / NOT ESTABLISHED; XF-48, XF-49, XF-50, XF-52 and XF-54 are MATCH for the scope stated in the row. No "MATCH with a recorded conflict" |

KNOWN DEFECT:
- given: none.
- contested (two readings tenable, none given): 1 (XF-22; on attribution, A11's FH-04 write against A04's producing step, not on (d): AU4 check A, XF-22; RESOLUTION 3.4) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «1 (XF-22; condition (d)).»)
- considered and not given: 14 (XF-01, XF-02, XF-04, XF-05, XF-07, XF-09, XF-11, XF-12, XF-21, XF-24, XF-25, XF-26, XF-60, XF-61). Each record says which condition fails: (c) for XF-01, XF-02, XF-04, XF-07, XF-09, XF-11 and XF-12 (switch setting or wiring); (c) not established for XF-05, XF-21, XF-25, XF-26, XF-60 and XF-61; (d) for XF-24; (b) not certain also for XF-12 (added at check: AU4 check C, proposed XF-60 and proposed XF-61; RESOLUTION 4) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «12 (XF-01, XF-02, XF-04, XF-05, XF-07, XF-09, XF-11, XF-12, XF-21, XF-24, XF-25, XF-26). ... (c) not established for XF-05, XF-21, XF-25 and XF-26; ...»).
- not considered, (a) fails (no mechanism): the other 22 ISSUE records (XF-03, XF-06, XF-08, XF-10, XF-13 to XF-19, XF-23, XF-27 to XF-36; XF-20 leaves the list as MATCH: RESOLUTION 2.3) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «the other 23 ISSUE records (XF-03, XF-06, XF-08, XF-10, XF-13 to XF-20, XF-23, XF-27 to XF-36)»); the UNKNOWN records XF-37 and XF-38 put no mechanism under test.
- A prior topic's KNOWN DEFECT: none cited.

Severity words used (each with its basis in the record):
- "latent": 22 records (XF-01 to XF-13, XF-14 for the "" key, XF-15, XF-16, XF-17, XF-21, XF-23, XF-25, XF-31, XF-60 (added at check: AU4 check C, proposed XF-60; RESOLUTION 4, 7.2)). These latent records also say "not minor": XF-01 to XF-06, XF-08 to XF-12, XF-16, XF-21, XF-23, XF-25, XF-31, XF-60 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «"latent": 21 records (XF-01 to XF-13, XF-14 for the "" key, XF-15, XF-16, XF-17, XF-21, XF-23, XF-25, XF-31). These latent records also say "not minor": XF-01 to XF-06, XF-08 to XF-12, XF-16, XF-21, XF-23, XF-25, XF-31.»).
- "minor": 6 records (XF-14 for the map's growth, XF-29 for the EXPIRED gap, XF-33, XF-34, XF-35, XF-36).
- "not minor", no latent word: XF-18, XF-19, XF-22, XF-24, XF-26, XF-27, XF-28, XF-30, XF-32, and XF-29 for its
    EOD-leg and failed-cancel parts; XF-61 (added at check: AU4 check C, proposed XF-61; RESOLUTION 4).
- no severity word: XF-20 (now MATCH: RESOLUTION 2.3) and the UNKNOWN records XF-37 and XF-38 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «XF-20 (the conflict is in A04's texts)»).

Items dispositioned per kind (section 2), against the slice counts of inputs/allocation/AU4_ALLOCATION.txt:

| Kind | Slice lines | Dispositioned | Where |
|---|---|---|---|
| A (points for the AUDIT, STUDY section 18) | 44 | 44 (CONFIRMED 37, EXTENDED 6, NARROWED 0, CORRECTED 1) (corrected at resolution: AU4 check B, A-137; AU4 check F, kinds table; RESOLUTION 6 (AU4), 13; recomputed at assembly) Draft wording: «44 (CONFIRMED 38, EXTENDED 6, NARROWED 0, CORRECTED 0)» | 2.1 |
| B (inherited items and records, primary part) | 36 | 36 | 2.3 |
| C (Open Issues Register entries) | 0 | 0 | none in the slice |
| D (consolidated UNKNOWN items) | 1 | 1 (D-U-16, A11-U-16: XF-37) | 2.2 |
| E (functions and methods) | 19 | 19 (E-044 to E-062, each with an outcome) | 2.4 |
| F (FH rows, branches as the STUDY gives them) | 8 | 8 (35 branch lines, each with an outcome; FH-37 cited only, outside the slice) | 2.5 |
| G (areas, flows and statements) | 15 | 15 | 2.6 |
| H (STUDY section 19) | 2 | 2 | 2.6 |
| Total | 125 | 125 | |

Also: the added-side items (11, each marked "disposition in AU<k>" in 2.3) and the part-level H34 list (14 items:
P4-S135 and P4-S185 (a) to (m); P4-S135 and (f), (i), (k) in XF-37, the other ten in XF-38) each have an A11-side
entry.

### 8.7 Could not establish
STATUS: DONE (11 points)

Static reading at 970aabf cannot decide the points below. Both legacy machines are terminated, and no surviving runtime
record was in scope. Committed values are FACT about the file only. Legacy texts that state runtime facts stay
HISTORICAL (plan REV1 section 5.1).

| # | What | Why static evidence cannot decide it | Record(s) |
|---|---|---|---|
| 1 | How often the outcomes of P4-S127 to P4-S133 occurred in production; how the broker reported partial fills of exit legs; whether exit-leg orders rows were written COMPLETE with qty_filled 0 and avg_fill_price NULL (A11-U-16) | Runtime evidence is needed and none survives. The one legacy count (IS-263) is HISTORICAL | XF-37, XF-22 |
| 2 | Production values of the structure_exit and capital keys this code reads, and whether the structure exit was ever built or run in production | Only the committed files can be read, and structure_exit_enabled is false there. Rama's legacy statement is recorded OPEN (Open Issues Register A08-23) | XF-38 (a), XF-39, XF-07, XF-15 |
| 3 | Broker answers the code depends on: success False for a refused cancel; a None or unexpectedly shaped positions response; a default market protection for a MARKET flatten that sends none; a modify with price 0.0; a flatten after the square-off time; EXPIRED for these order types; a COMPLETE with quantity 0 or price 0 | These are server behaviours. The code shows only how each answer would be handled, and no recorded broker answer is in scope | XF-04, XF-05, XF-46, XF-13, XF-21, XF-23, XF-38 (b), (e) |
| 4 | Whether CandleStore delivers 1-minute closes to SEM at the baseline, since the tick-to-candle feed is documented as dormant | The feed's wiring and runtime are A05's; SEM's side is only the registered callback | XF-41, XF-16; section 12 |
| 5 | Whether a NaN close can reach SEM | No check exists on either side. Whether the store can emit one is A05's and runtime | XF-16 |
| 6 | Whether a trade can hold more than one SL row that the trail's query would select | Multiplicity is A03 R-14's UNKNOWN, kept, and depends on placement (A10) | XF-12, XF-38 (d) |
| 7 | Whether an open trade reaching the exit-fill path can lack entry_actual_price, or have it at 0 | This depends on the entry side (A10) and on runtime | XF-25, XF-38 (g) |
| 8 | Whether a close_trade ceiling breach, or a trade that has vanished, can arise at the exit fill | The conditions depend on runtime prices and on other writers | XF-26 |
| 9 | Whether an exit leg can fill for fewer shares than the trade holds | This depends on leg sizing at placement (A10) and on broker partial fills | XF-27 |
| 10 | Timing: whether a flatten order's status event can be published before its INSERT commits; whether an exit leg can fill after the close, or after an SL or TGT fill won while an EOD leg was in flight; how long broker calls and SQLite writes hold the timer and poll threads | These are thread timing and broker latency, which the code does not fix | XF-08, XF-30, XF-56, XF-38 (c), (j), (m) |
| 11 | Intent: whether synthetic candles were meant to drive the trail; whether SEM was meant to yield to an exit already in progress; whether the flatten was meant to close the trade itself | No source states the first two. The third is stated only by IS-203, and IS-220 describes EOD tracks differently. Drafted for Rama in section 8, not asked | XF-16, XF-03, XF-09 |
| 12 | Whether a quote carried an infinite (or, in paper, non-numeric) last price (added at check: AU4 check F, section 7 (if accepted); RESOLUTION 4) | Quote values are A04's and runtime; no surviving runtime record is an input | XF-60 |
| 13 | Whether close_trade's read-back ever failed after its commit (added at check: AU4 check F, section 7 (if accepted); RESOLUTION 4) | A store read failure is a runtime event; no surviving runtime record is an input | XF-61 |

How many SHORT trades the exit-fill path closed (XF-24), and whether CO_PLUS_TGT trades reached the trail-count copy
(XF-28), are also UNKNOWN / NOT ESTABLISHED. Both are runtime facts, stated in those records.

### 8.8 Draft questions about intent for Rama (NOT asked)
STATUS: DONE (3 draft questions; none asked)

These are drafts only. Nothing is raised at this stage. None touches P7-S129, P7-S130 or P7-S132, or the Open Issues
Register entries recorded OPEN (A02-11, A03-31, A08-23, A08-31).

| # | Draft question (plain wording) | Record | Why intent would help |
|---|---|---|---|
| 1 | When the structure exit closes a position because a support or resistance level broke, was its exit order meant to close the trade by itself when it fills (exit price, charges and capital release at that moment)? Or was the trade meant to stay "exiting" until the end-of-day checks find it? | XF-09 | SEM's own text (IS-203) says the fill should close the trade. The placer's text (IS-220) describes such orders as tracked but not closed through the fill path. The question is about the structure exit's intent only. Where A12's exits are closed (P7-S132) is not touched |
| 2 | Some 1-minute candles are filled in by the system when no trade happened in that minute. Should those candles be allowed to move the stop-loss, or to count as a break of a level? Or should only candles built from real trades count? | XF-16 | No source says either way. With the committed settings a filled-in candle cannot confirm a break. It can still move the stop |
| 3 | Before the structure exit marks a trade as "exiting" and closes it, should it stand aside in any of these cases: the kill switch is on; the square-off time has passed; another exit has already marked the trade "exiting"? | XF-03 | SEM's text says it mirrors the kill switch's steps. No source says whether it should give way to an exit already in progress or to the end-of-day square-off |

### 8.9 Intent sources cited
STATUS: DONE (IS-185 to IS-264; 87 used, AU4-IS-069 not used)

Every source is a legacy text at 970aabf and is HISTORICAL (the common brief section 5). The two tests are stated
test expectations, read only and not run. IS-014 is a register record, not a file. Quotes are verbatim; "..." marks
words left out. Abbreviations are as in 1.1. "Cited by" lists the records in sections 3 and 4. A source cited only in the
section 1.3 search table says so.

| ID | Source (file:lines) | Quoted words | Cited by |
|---|---|---|---|
| IS-185 | SEM L5-17 (module docstring, ACTION B) | "ACTION B (evaluated first) — CONFIRMED STRUCTURE BREAK → EXIT. LONG : a 1m candle CLOSE below the nearest HIGH support band AND a strong LOWER close (bearish). SHORT mirror ... On a confirmed break the position is flattened in the MANDATORY order ... 1. mark trade status = EXITING (BEFORE anything else), 2. cancel the resting SL + TGT legs, 3. reverse-aware marketable-LIMIT flatten (MARKET fallback)." | XF-44, XF-46 |
| IS-186 | SEM L19-25 (ACTION A) | "TRAIL THE SL TO STRUCTURE (tighten-only, once per candle) ... ONLY-TIGHTEN : LONG new_sl > current_sl · SHORT new_sl < current_sl. WRONG-SIDE : LONG ltp > new_sl · SHORT ltp < new_sl (else skip). Debounce: at most ONE SL move per (trade, candle) — Action A only." | XF-11, XF-14, XF-45 |
| IS-187 | SEM L28-29 (SE1) | "MIS / LIMIT_TRIPLE static-leg trades ONLY. CO (SL in broker bracket) and CNC (SL in OCO GTT) are NEVER touched; delivery is off." | XF-06, XF-42 |
| IS-188 | SEM L30-31 (SE2) | "HIGH-confidence zones only (min_zone_confidence). No valid zone → DO NOTHING (leave the current SL)." | XF-17, XF-43 |
| IS-189 | SEM L32-33 (SE3) | "Break = a 1-MINUTE candle CLOSE beyond the band (+ optional strong close). NEVER an LTP touch / wick." | XF-16, XF-44 |
| IS-190 | SEM L34-35 (SE4) | "Single SL owner: the structure-exit controller is the ONLY writer of the SL leg. Do NOT co-enable strategy.trailing_sl_enabled." | XF-40 |
| IS-191 | SEM L36-38 (SE5) | "EXITING marked BEFORE cancel + flatten, ALWAYS. If the EXITING write fails the exit is aborted this cycle (the original SL still protects) and retried next candle — the invariant is never violated." | XF-03 |
| IS-192 | SEM L39 (SE6) | "Tighten-only (never widens risk); at most one SL move per candle." | XF-11, XF-45 |
| IS-193 | SEM L40-42 (SE7) | "No DB schema change. Stateless across restart: the EXITING status covers in-flight exits durably; the per-candle debounce map is in-memory and naturally re-derives on boot." | XF-14, XF-17, XF-31 |
| IS-194 | SEM L43-44 (SE8) | "Parity: modify / cancel / flatten all use the adapter's paper/live split, so structure-exit behaves identically in PAPER." | XF-45, XF-59 |
| IS-195 | SEM L45-46 (SE9) | "Dormant when structure_exit_enabled=false: not constructed, no subscribe, no action (existing flows byte-identical)." | XF-01, XF-39 |
| IS-196 | SEM L72-76 | "Status sets (mirror the existing call sites verbatim so behaviour is identical). ... SL-leg lookup live set → breakeven_manager.py:382-398 ... resting-exit cancel set → kill_switch.py:976-981" | XF-12, XF-33 |
| IS-197 | SEM L176 | "CandleStore 1m-close callback. NEVER raises (would break sibling cbs)." | XF-41 |
| IS-198 | SEM L315-316 | "1. EXITING FIRST. Without it the reconciler's G5b/CHECK1 could re-arm an SL mid-exit; if the write fails we keep the original SL and bail." | XF-03 |
| IS-199 | SEM L324 | "2. cancel resting SL + TGT (so a late leg-fill can't re-open a naked pos)." | XF-04 |
| IS-200 | SEM L350, L366-367 | "Mark the trade EXITING (mirror kill_switch.py:956-963). Returns success."; "Cancel the trade's resting SL + TGT before flatten (mirror kill_switch.py:971-1017). order_id is the broker-assigned PK." | XF-03, XF-04, XF-33 |
| IS-201 | SEM L404 | "broker cancel is what matters; reconciler finalizes DB" | XF-04 |
| IS-202 | SEM L413-418 | "Reverse-aware single-position flatten: marketable LIMIT (LTP ± emergency buffer), MARKET fallback. Parity-safe — exit_side is derived from the local trade direction (broker qty sign differs paper vs live), qty prefers broker truth, and a broker-flat symbol is skipped (gap backstop, no double-exit). ... Best-effort — never raises." | XF-05, XF-06, XF-46 |
| IS-203 | SEM L460-461 | "Hand off to order_monitor (leg='EOD') so the fill flows through to close the trade — identical to the EOD squareoff exit path." | XF-08, XF-09, XF-31 |
| IS-204 | SEM L479 | "Persist the EOD exit leg (best-effort; mirrors eod_squareoff)." | XF-08 |
| IS-205 | SEM L539, L545-547 | "SE6: ONLY-TIGHTEN — never widen risk."; "WRONG-SIDE pre-check (root-cause; mirror smart_tgt_manager.py:861-878). A LONG SL must sit below LTP, a SHORT SL above it — else the move would be an instant stop-out. Pre-check; do NOT send-and-let-broker-reject." | XF-11, XF-45 |
| IS-206 | SEM L591 | "Leave the prior SL active; do not crash, do not mark the debounce." | XF-45 |
| IS-207 | SEM L603-604 | "The live static SL leg row (order_id + current trigger/limit). order_id is the broker-assigned PK (the adapter's modify target)." | XF-11, XF-12 |
| IS-208 | SEM L621-623 | "Absolute MIS qty for ``symbol`` at the broker, or None on fetch failure (caller errs toward flattening). 0 = broker reports flat. Parity: live qty is signed, paper qty already abs — abs() covers both." | XF-05, XF-06, XF-59 |
| IS-209 | SEM L230-235 | "The OPEN/PARTIAL MIS LIMIT_TRIPLE trade for ``symbol``. ... filtering order_protocol == 'LIMIT_TRIPLE' drops CO_PLUS_TGT (CO) and guarantees a static local SL leg (SE1). CNC is excluded by the product scope. Returns None when there is no such trade." | XF-42 |
| IS-210 | SEM L208-213, L257-261 | "Reference the candle EXTREME, not the close ... high (LONG) / low (SHORT) keeps trail (close still inside) and break (close beyond) coherent on the same selected zone."; "LONG → the highest SUPPORT whose band_low is below ``ref`` ... SHORT → the lowest RESISTANCE whose band_high is above ``ref``." | XF-43 |
| IS-211 | SEM L282-285 | "A 1m CLOSE beyond the band (+ optional strong close). NOTE the polarity flip vs the entry-side confirm: a LONG SUPPORT break is bearish → strong close near the candle LOW (_strong_close is_long=False); a SHORT RESISTANCE break is bullish → strong close near the HIGH (is_long=True)." | XF-44 |
| IS-010 | SYS L634 | "★ MASTER flag (paper+live). false = StructureExitManager not constructed; zero pipeline change. Single SL owner — do NOT co-enable strategy.trailing_sl_enabled" | XF-39 |
| IS-212 | SYS L635; CL L1589 | "sl_buffer_pct: 0.2 # SL-to-structure buffer (LONG below support.band_low / SHORT above resistance.band_high) — match Phase A"; "sl_buffer_pct: float = 0.2 # SL-to-structure buffer (match Phase A)" | XF-15 |
| IS-213 | SYS L636-639 | "break_buffer_pct: 0.0 # extra margin beyond the band for a confirmed break (0 = any close past)"; "decision (c) — a break requires a strong close (LONG strong-low / SHORT strong-high)"; "adverse-frac threshold for the break close (in [0,1])"; "decision (b) — only HIGH-confidence zones drive trail/break" | XF-15, XF-43, XF-44 |
| IS-214 | CL L1578-1585 (StructureExitConfig docstring) | "ONE default-off master flag (`structure_exit_enabled`) gates the whole module in BOTH paper + live. When disabled (the default) StructureExitManager is not constructed and nothing subscribes to the candle feed → zero pipeline change. Single SL owner: do NOT co-enable any strategy.trailing_sl_enabled." | XF-39 |
| IS-215 | PM L119-123; SYS L206 | "FIX-181: default buffer past LTP for a marketable-LIMIT emergency/kill exit ... Overridable via capital.emergency_exit_buffer_pct"; "emergency_exit_buffer_pct: 0.01 # FIX-181: emergency/kill exits use marketable LIMIT (LTP ± 1%) so they fill but cap worst-case slippage" | XF-07 |
| IS-216 | main.py L3424-3425, L3428-3435 | "Shares the ZoneCache/ZoneWarmer infra (so it builds when EITHER retest or structure-exit is on). Dormant by default."; "Q4(c) capital-safety construction guard: structure_exit makes StructureExitManager the SINGLE SL owner ... fail-fast BEFORE any structure-exit / zone infra is built." | XF-39, XF-40 |
| IS-011 | main.py L3804-3806 | "Needs the same warmed ZoneCache; push-driven by CandleStore 1m closes. Dormant unless structure_exit_enabled. Single SL owner — do NOT co-enable trailing_sl_enabled." | XF-01, XF-39 |
| IS-217 | config/expected_managers.yaml L8-19, L343-346 | "A new manager ctor in main.py REQUIRES an entry here IN THE SAME DIFF."; the entry for structure_exit_manager: "state: expected-absent", "reason: "structure_exit_enabled=false (yaml:532; ctor guard main.py:3296; import main.py:3292)"" | XF-02 |
| IS-012 | core/schema.sql L155-157 | "FIX-179 (v29): EXITING — transitional state set by kill_switch hard_kill while a MARKET exit is in flight (before the fill handler / reconciler closes the row)" | XF-35 |
| IS-218 | KS L1642-1646 (the quoted words; L1600-1603 hold the docstring and the M-C8 "must stay identical" comment, which are not quoted) (corrected at check: AU4 check D, correction 3; RESOLUTION 6 (AU4)) Draft wording: «KS L1600-1603, L1642-1648» | "never overwrite a TERMINAL order status ... Writing CANCELLED over that would record a FILLED exit as cancelled" | XF-04 |
| IS-219 | KS L1526-1530 | "CONDITIONAL on the trade still being live ... An unconditional write would clobber whatever the fill thread had already advanced the trade to" | XF-03 |
| IS-220 | OP L396-404 | "SL/TGT/EOD → _handle_exit_fill (release capital, close position) ... EOD is reserved for eod_squareoff-originated tracks; it is a valid value today even though eod_squareoff does not currently populate _fill_map." | XF-09, XF-48 |
| IS-221 | OP L413-414 | "BL-7d: exit-leg → OrderManager.close_trade exit_reason taxonomy. Must match orders.order_manager._VALID_EXIT_REASONS" | XF-57 |
| IS-004 | OP L421-424 | "order_protocol → broker product code, used to derive product for CostCalculator and intent for FundManager.release_used on exit. The trades table does not persist product/intent, so we recover them from the protocol cached on _FillEntry" | XF-53, XF-57 |
| IS-222 | OP L432-437 | "Terminal order statuses — an order in one of these is no longer live ... Mirrors order_reconciler._TERMINAL_ORDER_STATUSES." (set: "COMPLETE", "CANCELLED", "FAILED", "EXPIRED", "REJECTED") | XF-12, XF-29 |
| IS-223 | OP L484-492 (`_FillEntry` docstring) | "On exit legs these fields are populated for symmetry but not consulted." | XF-36 (as corrected: "populated for symmetry" is the contradicted part) (corrected at check: AU4 check D, correction 1; RESOLUTION 6 (AU4)) Draft wording: «XF-36» |
| IS-224 | OP L1768-1772, L1779 | "Not our trade (could be from another component or already handled)" | XF-48, XF-56 |
| IS-225 | OP L1817, L1931-1933 | "Exit-leg terminal statuses (SL/TGT/EOD) are logged and skipped: those legs have different capital accounting (release_used, not commit/release reservation) and are outside scope of FIX-017 / FIX-028" | XF-19 |
| IS-226 | OP L2276-2292 | "get_trade returning None is unrecoverable: log CRITICAL and return (no close, no release). Reconciler is the backstop ... release_used, publish, unregister failures are logged but not re-raised" | XF-18, XF-24, XF-26, XF-32, XF-49, XF-58 |
| IS-227 | OP L2326-2327, L2337 | "safe default: intraday" | XF-53 |
| IS-228 | OP L2362, L2368 | "close_trade first (authoritative DB state + double-close guard)" | XF-49 |
| IS-013 | OP L2380 | "Double-close (e.g. OCO race): DB already CLOSED, capital already released" | XF-26, XF-30 |
| IS-229 | OP L2404-2405 | "Telegram alert: TARGET HIT / STOP LOSS HIT (optional). EOD exits are intentionally excluded — covered by EOD DAILY SUMMARY" | XF-51 |
| IS-230 | OP L2427-2432 | "cancel the sibling exit leg so a late fill can't re-open a naked position after we've already claimed the exit" | XF-29, XF-30, XF-49, XF-56 |
| IS-231 | OP L2446-2447, L2468, L2470-2471 | "realized_pnl uses NET (after charges)" | XF-49 |
| IS-232 | OP L2488 | "v14: copy sl_trail_count from smart_tgt_state before unregister deletes the row." | XF-28 |
| IS-233 | OP L2252-2261 | "Label (emoji + word) comes from the canonical exit_reason; the P&L SIGN comes from the SIGNED net P&L — the SAME value persisted in trades.net_pnl ... NEVER a leg/outcome assumption" | XF-51 |
| IS-234 | OP L4474-4489 | "cancel any open sibling exit legs after one side fills ... cancels every row that: has a broker_order_id, is not the current fill, is not already terminal, and represents an exit leg (SL/TGT) OR a CO bracket ENTRY (variety=co) ... Best-effort: a failed cancel logs but does not raise -- the reconciler picks up any orphans" | XF-29, XF-54 |
| IS-235 | OP L4569 | "Reach through the engine to the shared broker adapter" | XF-54 |
| IS-236 | OP L775-782; main.py L3953-3954 | "_handle_exit_fill is never called and the trade never closes in DB (release_used + PositionClosed never fire either)" | XF-09, XF-31 |
| IS-237 | OM L149-153 | "a DB write failure must not crash order_monitor (EventBus propagates subscriber exceptions back to the publisher)" | XF-18, XF-22 |
| IS-238 | OM L521-543 (close_trade docstring) | "Writes exit_time, exit_price, exit_reason, gross_pnl, charges, net_pnl=gross_pnl-charges, and sets status='CLOSED' in one transaction ... Raises: ValueError: exit_reason not in taxonomy; trade_id not found; or trade is already CLOSED (double-close guard)" | XF-26, XF-27, XF-50 |
| IS-239 | OM L553-570 | "The WHERE turns the finalize into a compare-and-swap: exactly ONE caller flips the row ... (order_placer.py:2249). ... H-2: EXITING stays in the live set (an emergency/HARD_KILL flatten leaves a trade EXITING while its MARKET exit is in flight; the exit fill is MEANT to close it, with REAL costs, immediately)." | XF-34, XF-50, XF-58 |
| IS-240 | OM L579-587 | "sanity-bound gross_pnl. A bug in _handle_exit_fill (or upstream cost computation) producing gross_pnl ~= 1e9 would corrupt fund_manager.daily_realized_pnl ... Raise rather than write poisoned PnL into the trades table" | XF-25, XF-26 |
| IS-241 | OM L99-104 | "MANUAL_CLOSE is deliberately ABSENT: order_placer's _LEG_TO_EXIT_REASON never produces it" | XF-57 |
| IS-242 | MON L1221-1225 (an A04 text, as consumed) | "on successful transition, publishes OrderStatusChanged with a broker-authoritative snapshot (broker_order_id / qty_filled / avg_fill_price pulled from `entry`)" | XF-22 |
| IS-243 | MON L889-892 (an A04 text) | "ENTRY legs are cancelled immediately on first partial fill detection. Exit legs (SL/TGT/EOD) keep the timeout path." | XF-20 |
| IS-244 | MON L1079-1081 (an A04 text) | "Exit legs (SL/TGT/EOD) are exempt: they must remain open until price crosses or EOD squareoff handles cleanup." | XF-20 |
| IS-245 | MON L1049; OP L1939 | MON: `reason=osm_state,  # "CANCELLED" \| "FAILED" \| "EXPIRED"`; OP: `if status not in ("CANCELLED", "REJECTED", "FAILED", "EXPIRED"):` | XF-21 |
| IS-246 | MON L706-707, L721-724 (an A04 text) | "Fail-safe ... Better to fire a false-positive orphan callback (reservation released, manual review) than miss a real orphan" | XF-55 |
| IS-247 | MON L988 (an A04 text) | "Update fill data with final values" | XF-23, XF-22 (added at check: AU4 check D, correction 2; RESOLUTION 6 (AU4)) |
| AU4-IS-069 | not used | (number left unassigned; no source carries it) | none |
| IS-248 | broker/cost_calculator.py L282 (an A04 text) | "Combined CostBreakdown for BUY entry + SELL exit (v14)" | XF-24 |
| IS-249 | broker/cost_calculator.py L320-327 (an A04 text that names this path) | "FAIL-OPEN BY DESIGN: a cost-calculation failure must NEVER block a capital release ... logged LOUDLY so it is attributable rather than silent. Mirrors order_placer.py's existing policy on the normal exit path deliberately — one policy, not two" | XF-52 |
| IS-250 | ZA L523-534 (an A04 text) | "None (the default) OMITS the field entirely, exactly as `price` does for MARKET orders, so every pre-existing caller — ENTRY, SL, TGT, EOD — is byte-identical on the wire" | XF-46 |
| IS-251 | ZA L1027-1029 (an A04 text) | "does not raise on kite-level rejection (returns success=False instead). State machine transition is the CALLER's responsibility after inspecting the result" | XF-04 |
| IS-009 | core/logger.py L33 | "Does not send alerts (handled by alerts/telegram_notifier.py)" | XF-32 |
| IS-252 | ORC L1502-1516 (an A12 text, cited) | "A HARD_KILL / emergency flatten marks a trade EXITING before flattening (Bug A, FIX-190). EXITING is meant to be transient (EXITING -> CLOSED/CLOSED_MANUAL once the exit reconciles)." | XF-09 |
| IS-253 | CS L331, L345 (an A05 text) | "FIX-020: Synthetic flat candles for silent tokens"; `is_synthetic=True,` | XF-16 |
| IS-254 | main.py L834-837 | "Action: Soft kill triggered." | XF-55 |
| IS-255 | docs/design/terminal_state_write_guard_design_07jul2026.md L53-54, L57, L98 | "EXITING ─► CLOSED ★ H-2 (close_trade accepts EXITING ...)" | XF-50, XF-58 |
| IS-256 | docs/audit/tick_candle_dormancy_25jul2026.md L46, L72-73, L109 | "structure_exit.on_1m_close REGISTERED structure_exit_manager.py:150 (flag-off)"; "when `structure_exit_enabled` is false, StructureExitManager is not constructed and *it* does not subscribe."; "never called ... yes — `structure_exit_enabled: false`, deliberate" (emphasis marks left out) | section 1.3 only (search record; section 12 point 5) |
| IS-257 | tests/unit/test_structure_exit_manager.py L200-216, L229-235, L290-318, L389-390 (stated test expectations) | "local trade still OPEN (DB lag) but broker reports flat → mark EXITING, cancel, but DO NOT place a flatten" | XF-05, XF-11 |
| IS-258 | PATHS.md L402-410 | "Off ⇒ `StructureExitManager` NOT constructed, nothing subscribes ⇒ byte-identical."; "EXITING-first ⇒ reconciler CHECK1/G5b never re-arm" | section 1.3 only (search record) |
| IS-259 | docs/audit/audit_05jul2026.md L193, L223 | "Single-SL-owner rule is comment-enforced only."; "Add auditor contradiction check for structure_exit × trailing_sl_enabled before either ships enabled." | XF-40 |
| IS-260 | core/config_auditor.py L215-221 | "A4 — SNR-V2 SINGLE SL OWNER (Q4(c)): structure_exit_enabled (system flag) makes the StructureExitManager the sole owner of the SL leg ... Only a LIVE contradiction when structure-exit is on AND ≥1 ENABLED strategy trails → BLOCK." | XF-40 |
| IS-014 | Open Issues Register entries A03-31 (11-Nov-2026), A02-11, A08-23 (30-Nov-2026) and A08-31, as EV-HO and the STUDY name them | Rama's legacy statements on these subjects are recorded OPEN; no legacy intent is inferred from them, and no dated Rama statement of intent for the structure exit or the exit-fill path was found | section 1.3 only (named in the Rama bullets of XF-04, XF-07, XF-17, XF-38) |
| IS-261 | core/schema.sql L308-310 | "when a trail SL update creates a new SL order at the broker, the old SL row stays (status=CANCELLED) but its superseded_by points to the new SL's order_id" | XF-12 |
| IS-262 | PM L188-190 (an A09 text) | "Always > 0 for a positive trigger, satisfying the adapter's "price > 0 for SL" check." | XF-13 |
| IS-263 | docs/incident/2026-09-03_naked_position_ANANTRAJ.md L400-412 (a legacy runtime account) | "The single candidate (`structure_exit_manager.py:490`) is an INSERT hardcoding `qty_filled=0` — a writer."; "The columns are written-zero and never-read." (emphasis marks and symbols left out); the table at L399-404 (columns "rows" and "`>0`") gives `orders.qty_filled` and `orders.avg_fill_price` 1315 rows each, 0 above zero | XF-22, XF-37 |
| IS-264 | tests/unit/test_h2_exiting_close_release.py L14-16 (a stated test expectation) | "EXITING is a TRANSITIONAL state ..., so the exit fill is meant to close it" | XF-58 |

Sources added at the check (AU4 check, section D; HISTORICAL legacy texts; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): IS-461 (XF-02), IS-462 (XF-14), IS-015 (XF-09; XF-48 and section 12 point 3, where the draft quotes it without a section 9 ID: registered here, AU4 check D correction 4), IS-463 (XF-22, XF-37), IS-464 (XF-10), IS-465 (XF-31, XF-48, XF-58) (added at check: AU4 check D, F; RESOLUTION 6 (AU4))
