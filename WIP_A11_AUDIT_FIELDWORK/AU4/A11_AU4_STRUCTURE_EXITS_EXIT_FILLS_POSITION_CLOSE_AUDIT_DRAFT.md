# A11 AUDIT — PART AU4: STRUCTURE EXITS, EXIT FILLS AND POSITION CLOSE (writer's draft)

- Topic: Phase 1 topic A11 (position management, protection and trade exits), AUDIT Round 3, part AU4 (writer).
- Baseline: legacy clone trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf);
  project records algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631), read-only.
- STUDY part audited: P4 (STUDY section 6; evidence file A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md).
- Record prefix: XF. Draft created: 14-Dec-2026 12:48 IST. This draft decides nothing for the project; points for Claude are in section 12.

## 1. Scope, method and intent-source search record
STATUS: IN PROGRESS, continues at 1.1 (code read; searches run)

### 1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (14-Dec-2026 12:47 IST; full lines in AU4/START_LOG.md):
- (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH.
- (ii) algocore_system `git --no-optional-locks status --short`: empty: MATCH.
- (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH.
- (iv) legacy clone `git --no-optional-locks status --short`: empty: MATCH.
- (v) legacy clone `find ... ! -type l -perm /222 -print -quit`: no output (no write bit): MATCH.
- The 19 pinned files (two briefs, three inputs, the AU4 slice, the two tools, the STUDY, its nine evidence files and
  the Decision Register): SHA-256 MATCH for each. Tool pins re-checked on resume at 14-Dec-2026 12:52 IST: MATCH.

Clone checks at end: see the end of this sub-section (written at completion).

Inputs and records read (in this order):
- briefs/BRIEF_AUDIT_COMMON.md and briefs/BRIEF_AU4.md, in full.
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

## 2. Disposition of every allocated item
STATUS: IN PROGRESS

## 3. ISSUE and UNKNOWN records
STATUS: IN PROGRESS

Conventions: code facts are FACT at 970aabf unless marked; "lead: <ID>" names the STUDY statement that led to the
fact, which was proved again from the code at the lines given. Intent sources are cited by their AU4-IS IDs (section 9);
all legacy intent sources are HISTORICAL. "Structure exit" below means orders/structure_exit_manager.py (SEM); at the
committed configuration it is not built (structure_exit_enabled false, SYS L634; XF-39), so every SEM record is about a
path that runs only with a switch setting other than the committed one.

##### XF-01 — A raise after start() inside main.py's wiring try leaves the callback registered and the stop skipped (ISSUE, latent)
- Area and flow: STUDY 6.1; SEM construction and wiring (main.py call sites; A01 owns main.py); the failure route of
  the wiring try and the shutdown route.
- Issue category (and categories examined): failure handling; flow and state (categories examined: intended against
  actual, flow and state, failure handling, consistency across components, weakness).
- Intended behaviour and source: a failed wiring leaves the structure exit not running: the except branch logs "sr_detector
  V2 StructureExitManager wiring failed" and sets the manager to None (main.py L3835-3837, AU4-IS-034); "Dormant ...
  not constructed, no subscribe, no action" when not wired (AU4-IS-011); stop() "Unsubscribe from CandleStore"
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

##### XF-02 — The census line for the structure exit reads "NEVER-CONSTRUCTED [expected]" whether or not it is built (ISSUE, latent)
- Area and flow: STUDY 6.1; the effect-telemetry registry entry for the structure exit and the EOD census (A15's
  mechanism), A11's side (SEM and its main.py block register nothing).
- Issue category (and categories examined): consistency across components; intended against actual (categories
  examined: intended against actual, consistency across components, weakness).
- Intended behaviour and source: the registry's rules say a dormant or absent entry that acts or is constructed is a
  mismatch: mismatch class "(iii) absent-but-constructed" and "(iv) constructed-but-unregistered (B2)", and "A new
  manager ctor in main.py REQUIRES an entry here" (AU4-IS-035, config/expected_managers.yaml L8-19); the structure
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
  is aborted this cycle" (AU4-IS-007); "EXITING FIRST ... if the write fails we keep the original SL and bail"
  (AU4-IS-014); the mark is described as a "mirror" of the kill switch's (AU4-IS-016), whose own mark is "CONDITIONAL on
  the trade still being live ... An unconditional write would clobber whatever the fill thread had already advanced
  the trade to" (AU4-IS-038, KS L1526-1530). No source states that SEM reads the kill switch, the session or the
  square-off time.
- Actual code path: SEM._process_close L187-225 (trade read L192); _exit_on_break L300-347 (mark L317-322);
  _mark_exiting L349-363 (`UPDATE trades SET status = ?, updated_at = ? WHERE trade_id = ?`, L353-356); core/schema.sql
  L291-300 (trigger on terminal origins); KS L1535-1543 (the kill switch's conditional mark, for contrast).
- Actual behaviour and effective value: FACT: the mark is the first write and a failed write aborts the exit (L317-322):
  MATCH with AU4-IS-007/014. FACT: the UPDATE has no status predicate; the A03 trigger refuses only terminal origins
  (schema L294-299), so a trade already EXITING (marked by the kill switch, KS L1521, or the emergency exit) between
  the read at L192 and the mark is marked again and the cancel and flatten follow. FACT: SEM has no read of the kill
  switch, of the session or of the square-off time; `_now_fn` serves only timestamps (L667-672). INTERPRETATION: two
  flatten orders can then be live for one position, unless the broker already reports the symbol flat (L420-426); and
  a flatten can go out after the square-off time.
- Evidence and reasoning: lead: P4-S035, P4-S148, P4-S149. SEM L192, L317, L351-356, L667-672; KS L1526-1543; schema
  L291-300. The "mirror" text claims the kill switch's behaviour, which carries the predicate SEM's write lacks.
- Result and classification: ISSUE, with MATCH parts (the order mark-first and the abort on a failed mark MATCH;
  the missing predicate, re-read and kill/session reads are the ISSUE: consistency across components against
  AU4-IS-016/038, and a flow-and-state weakness). KNOWN DEFECT not considered for the missing guards: (a) fails (no
  mechanism).
- Severity or impact: latent (needs structure_exit_enabled true and a concurrent exit path). Not minor: it bears on
  exit orders (a possible second flatten).
- Owner: A11 (SEM's mark and guards); A03 (the trigger, A03 R-02 kept); A13 (the kill switch's state, call side
  only); A12 (session close and square-off, pointer).
- Cross-reference: P4 AP-03; L1-028 (A03 R-02); XF-09; XF-30; AU7 consolidates races.
- Depends on: none.
- Rama: whether SEM was meant to yield to an exit already in progress is not stated by any source; intent would be
  needed only if the AUDIT wanted to go beyond the "mirror" text (section 8).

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
