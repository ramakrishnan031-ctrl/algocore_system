# A11 AUDIT — PART AU3 CHECK (smart target, breakeven and SL breach)

- Part: AU3 (record prefix SB). Check round: Round 4 (A11 AUDIT, run 7 of 16). Role: checker (fresh, read-only).
- Draft checked: /home/user/a11_audit_fieldwork/AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md
  (writer of Round 3, run 5; records SB-01 to SB-43), SHA-256 at checker start
  c116205c487e7e541d4a4763a157f48ddf057ab7a5df0e6f1e8b51fb372f461f (MATCH with the pinned value).
- Legacy baseline: trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read-only, static).
- Project records: algocore_system main at 5537631d1fcfc732617cc02c9da02064518fbf51 (read-only).
- Checker started: 14-Dec-2026 15:43 IST. Last updated: 14-Dec-2026 16:02 IST.
- Governing briefs: BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md, BRIEF_AU3.md, BRIEF_AU3_CHECK.md (all SHA-256 MATCH).

## Section A — Record verdicts
STATUS: IN PROGRESS

## Section B — Disposition verdicts (slice lines), E-ID and FH outcome check
STATUS: IN PROGRESS

## Section C — Proposed new records and missed items
STATUS: IN PROGRESS

## Section D — Intent-source re-search (level 2)
STATUS: IN PROGRESS (D.1 to D.3 written 16:02 IST; continues with any source found during sections A and C)

Every git grep below ran in the legacy clone at 970aabf with the four D-07 exclusions
(':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml'
':(exclude,glob)**/*token*.json'); the one recursive grep over docs/web_claude carried --exclude=accounts.csv
--exclude='.env*' --exclude='*.local.yaml' --exclude='*token*.json'. All sources are legacy texts: HISTORICAL. Runtime
counts quoted in them are HISTORICAL accounts only and are not used as facts.

### D.1 One row per Document 04 section 5.1 family

| Family | How searched (checker) | What found | Sources added |
|---|---|---|---|
| Configuration by key | system_config.yaml `smart_tgt` block (L641-L646) and git grep of `smart_tgt\|breakeven\|sl_breach\|trailing_sl\|emergency_exit` over config/*.yaml; CL `SmartTgtConfig` L1671-L1701 and `emergency_exit_buffer_pct` L351, L374-L379; SCH header and comments of `orders` (L300-L361), `trades`, `smart_tgt_state` (L705-L730); EM header (L1-L30) and the three entries | The writer's rows confirmed (AU3-IS-001 to -003, -019, -020, -032, -045). Missed: SCH L304-L311 (trail updates as new SL orders with `superseded_by`, a cancel-replace design stale against ST1 and P8_P13); EM L22-L23 ("Consumer: core/effect_telemetry (Phase B — NOT YET BUILT ...)", stale: core/effect_telemetry.py exists and STM L58 imports it); EM L188 `effect_point` "orders/smart_tgt_manager.py:588" and EM L187 reason "order_placer.py:949" (stale line numbers: the modify call is STM L596, the protocol line OP L961); the key `capital.emergency_exit_buffer_pct` (SYS L206 "FIX-181: emergency/kill exits use marketable LIMIT (LTP ± 1%)"; CL L351) which SBM's constructor parameter (SBM L51) mirrors but which nothing passes to SBM (SB-40 calls the buffer a literal with no key) | AU3C-IS-013, AU3C-IS-014, AU3C-IS-018 |
| Environment variables (by name only) | git grep of `environ\|getenv` in the three class files (no match); names SMART_TGT, BREAKEVEN, SL_BREACH, TRAIL as the writer did | none: confirmed the writer's row | none |
| Strategy files | git grep over config/strategies (16 files): `order_protocol: "CO_PLUS_TGT"` 13 files; `smart_tgt_enabled: true` 13 files; `trailing_sl` 0 files | confirmed the writer's counts (AU3-IS-037, -038) | none |
| Documents and legacy technical records | git grep of docs/ and PATHS.md for `smart_tgt`, `breakeven`, `sl_breach`, `trailing stop`, `exits thread`, `FIX-132`, `FIX-134`, `FIX-181`, `register_on_candle_close`, `subscribe`; recursive grep of docs/web_claude for the three subjects (20 files; module_32 read in full; v2_design_spec.md and locked_decisions.yaml read for the subjects); the 24-Jul and 25-Jul records read at the cited lines | The writer cited none of the following, and several bear on results: the locked design decisions P8_P13, G6 and G5b (docs/locked_decisions.yaml); the v2 design specification's warm and crash start (W.7, R.6); the STM build specification module_32 (ST1 to ST15 and its test list); the 24-Jul exits closure recorded as "Agreed by Rama + ChatGPT"; the 24-Jul trailing-stop and modify-path investigations; the D4 exit-policy decision record (OPEN, 19-Jul); the 25-Jul tick-feed decision; the 01-Aug effect-verification contract; the 01-Aug integrity-audit open question OQ-P4-2; the FIX-181 commit dates | AU3C-IS-001 to AU3C-IS-011, AU3C-IS-016, AU3C-IS-017 |
| Comments and docstrings | STM, BEM, SBM read in full at 970aabf; every comment compared with the writer's list | Missed: STM L118-L120 and L593-L595 (the effect-telemetry tripwire comments, which state that STM is "Starved today (protocol never assigned)" and that any modify is "the dormancy tripwire"); STM L210-L213 (`stop` docstring "wait=True with a short timeout so any in-flight broker modify completes" against L219 `shutdown(wait=False, cancel_futures=True)`) | AU3C-IS-012, AU3C-IS-015 |
| Function and variable names | the names in the three classes and OP's two gates | confirmed the writer's row; no name contradicts a stronger source | none |
| Log and alert texts | every log and notifier text in the three classes; OP L860-L863 and L1744-L1750 | confirmed the writer's row (AU3-IS-013, -026, -047) | none |
| Tests (stated expectations only; never run) | names and docstrings of tests/unit/test_smart_tgt_manager.py, test_fix134_sl_breach.py, test_fix132_breakeven_manager.py; the module_32 test list (L250-L340) | the module_32 test list states expectations the code does not meet (concurrent modifies "serialized correctly (RLock)" L317-L318; "flag trade, do not retry indefinitely" L326-L327; "trade flagged for reconciler" L304-L305); see AU3C-IS-004 | AU3C-IS-004 (part) |
| Earlier approved records | A10 AUDIT AS-01 (the protocol selection; ISSUE, A10-17 OPEN), A10 AX-07, A10 AL-06, A05 XC-06, A05 CA-11 as quoted by the writer and EV-HO | used as leads only; A10 AS-01 cites none of the 24-Jul or 25-Jul records either (git grep of the A10 AUDIT for "exits thread", "forward_shadow", "24-Jul": none) | none |
| Rama's recorded intent | Decision Register D-07, D-42, D-44, D-48 to D-54 (as the writer); legacy documents recording dated Rama decisions or open Rama questions (git grep "Rama" in the records named above) | Project registers: no Rama intent on the three classes (writer confirmed). But legacy documents record a dated Rama decision on the exits (24-Jul, AU3C-IS-005) and the 25-Jul tick-feed decision (AU3C-IS-009), and open Rama questions (D4, AU3C-IS-007; OQ-P4-2, AU3C-IS-011). The writer's 1.3 row "no recorded Rama intent on the behaviour of STM, BEM or SBM" is CORRECTED: true of the project registers only; the legacy records are HISTORICAL accounts of decisions | AU3C-IS-005, AU3C-IS-007, AU3C-IS-009, AU3C-IS-011 |

### D.2 Added sources (AU3C-IS), with the records they affect

| ID | Source (file:lines at 970aabf) | Quoted words | Records affected |
|---|---|---|---|
| AU3C-IS-001 | docs/locked_decisions.yaml L1-L27 (header), L304-L316 (P8_P13) | header L4-L5 "Single source of truth for every design decision made during the v2 design review"; L24 `created: "2026-04-14"`; L26 `status: "LOCKED — consolidated spec is the authoritative interpretation"`; P8_P13 L306 "order_protocol field per strategy YAML: 'CO_PLUS_TGT' default, 'LIMIT_TRIPLE' fallback when stock has CO blocked. Smart TGT modifies CO trigger_price for trail SL (not cancel-replace)." | SB-02 (the earliest activation source: CO default and STM trailing it), SB-11 (the modify of the CO trigger), SB-31 |
| AU3C-IS-002 | docs/locked_decisions.yaml L124-L134 (G6) | L126 "On gap detected: discard partially-built candles. Backfill the cache via REST historical API for missed minutes (don't re-fire smart_tgt callbacks for those bars). Recompute trail SL once on reconnect from current candle history. Alert if gap > 10 minutes." | SB-07 (the reconnect recompute's history), SB-38 |
| AU3C-IS-003 | docs/locked_decisions.yaml L102-L112 (G5b; affects order_reconciler, cited as the decision STM's "G5b-style" check borrows, STM L869) | L104 "Place fresh SL at last DB-known SL level, BUT only if current LTP is on the favorable side of that SL. If price has already crossed the SL on the wrong side, place an immediate MARKET exit instead of a fresh SL it would trip instantly." | SB-12 (context: STM's check detects only; acting is the reconciler's per G5b) |
| AU3C-IS-004 | docs/web_claude/01_module_instructions/module_32_smart_tgt_manager.txt (the STM build specification; undated, written before the code it specifies) L81-L82, L136, L143, L148, L155-L165, L171-L174, L304-L305, L317-L318, L326-L327, L73 | ST4 "highest_favorable = max across all candles since registration (for LONG) or min (for SHORT)."; ST6 "Fast path: dict lookup by instrument_token."; ST7 "Fetch candles since registration from candle_store (get_candles(token, n=many))"; "Log WARNING with reconnect gap duration."; ST8 "If LTP is past current_sl on the wrong side: Audit-defensive: trail SL is stale, broker may have already triggered exit. Log CRITICAL, mark trade for reconciler review. Do NOT modify CO."; "quote_fn=None at construction: skip LTP check, resume from stored state. Log WARNING."; ST9 "_on_candle_close acquires lock." "on_reconnect acquires lock (long hold OK; reconnect is rare)."; tests "LTP past SL on wrong side -> CRITICAL logged, trade flagged for reconciler, no CO modify"; "Concurrent modify attempts for same trade from candle + reconnect: serialized correctly (RLock)"; "Trade with no matching CO broker_order_id -> log ERROR, flag trade, do not retry indefinitely"; ST3 "Called by order_monitor on exit (COMPLETE/CANCELLED)." | SB-07 ("since registration" states the intent SB-07's history part departs from), SB-08 (concurrent modifies were to be serialized), SB-12 ("mark trade for reconciler review": the code marks nothing), SB-16 (no-CO-row case: "flag trade, do not retry indefinitely"), SB-38 (ST6 "dict lookup by instrument_token"), SB-05 (the specification itself uses `abs(best_price - entry_price)`, L84, and calls the result a "favorable advance") |
| AU3C-IS-005 | docs/audit/forward_shadow_scoping_2026-07-24.md L3 (dated 2026-07-24), L17-L19 (§1) | "§1 — Exits thread CLOSED (recorded first, per instruction)"; "Agreed by Rama + ChatGPT, 24-Jul. No further exit test / mechanism / Cover-Order / order-modification work; the trailing stop, breakeven manager, and structure-exit manager all stay exactly as-is." followed by the measured reason and a reopen trigger ("exits are revisited only after the entry logic (M-S4) materially changes") | SB-02, SB-03 (a later-dated source that names the trailing stop and the breakeven manager and keeps them as they were; the registry's "exits thread CLOSED", EM L187 and L337, refers to it); SB-04 (it does not name SBM); open points 1 and 2 |
| AU3C-IS-006 | docs/audit/trailing_stop_never_fired_2026-07-24.md L3, L10-L12, L84-L94 (same day) | L11 "The only SL-trailing engine (`SmartTgtManager`) registers a trade only when its protocol is `CO_PLUS_TGT` ...; the router assigns the LIMIT_TRIPLE default unconditionally ..., discarding the 13/16 strategies that declare `CO_PLUS_TGT`. So no trade is ever registered"; L86 "Clearly marked and separate from the finding above. The sequencing is Rama's." (the "as-is" state the 24-Jul closure kept was known that day; the runtime counts in it are HISTORICAL accounts) | SB-02, SB-03 (what "as-is" meant on 24-Jul) |
| AU3C-IS-007 | docs/decisions/05_d4_exit_policy.md L3, L20-L23 (updated 19-Jul) | "Status: OPEN — Rama's call."; "Option A — keep the current static exits"; "Option B — enable the as-built breakeven rule via config (`trailing_sl_enabled` → BreakevenMgr 60/80)."; "Option C — build a new BE-after-0.5R rule" | SB-02, SB-03 (earlier than AU3C-IS-005; the 24-Jul closure is the later record) |
| AU3C-IS-008 | docs/audit/limit_triple_modify_path_2026-07-24.md L3-L5, L11 | "Feeds Rama's decision 5A (the order-protocol substitution)."; "the as-built LIMIT_TRIPLE stop-mover (`BreakevenManager`) is never constructed in main.py ..." (HISTORICAL) | SB-03 |
| AU3C-IS-009 | docs/SYSTEM_MAP.md L82-L83 (25-Jul-2026); docs/audit/tick_candle_dormancy_25jul2026.md L193 | L82 "THE LIVE TICK→CANDLE FEED IS DELIBERATELY DORMANT. THIS IS A DECISION, NOT A BACKLOG ITEM"; "THE DECISION: leave the tick feed dormant. Nothing subscribes"; the starved consumers named include "`smart_tgt` (never registered ...)" and "`BreakevenManager` (never constructed ...)"; reopen trigger "(a) a LIVE SAFETY dependency on ticks is identified"; L83 "THE TRAIL IS A THREE-FIX JOB, each cause INDEPENDENT and INDIVIDUALLY SUFFICIENT: (1) nothing is ever REGISTERED ... (2) no candle EVER ARRIVES ... (3) `BreakevenManager` is NEVER CONSTRUCTED"; "THIS DOES NOT REOPEN THE EXITS THREAD (closed 24-Jul)"; tick_candle_dormancy L193 "\"Wire the trail\" is a three-fix job, not one." | SB-02, SB-03, proposed SB-46 (no subscription feeds the consumers), SB-04 (SBM is not named; its tick dependency falls under the feed decision's reopen trigger (a)) |
| AU3C-IS-010 | docs/audit/effect_verification_contract_01aug2026.md L6-L7, L103-L108, L153, L158, L204-L206 | L6 "Status: <PENDING — Phase A contract FROZEN; GATE awaiting Rama's approval>"; L7 "NO CODE EXISTS YET."; C6 set: BEM "0 references in main.py ...; exits thread CLOSED", register ID "X6, IA-P4-01 family"; SBM "zero importers repo-wide", register ID "IA-P4-01(b)"; L153 "Dormant units: the β/γ tripwires (acted > 0 ⇒ MISMATCH — the finding class going live or a dormancy decision being violated)"; L158 smart_tgt "starved ...; exits thread CLOSED"; L204-L206 "expected-dormant carries the reason AND the register ID — \"dormant-by-decision\" and \"dormant-by-registered-finding\" are both encoded in `reason:`" | open points 1 and 2 (the registry's state alone does not state intent; its reason does: STM and BEM cite the exits decision, SBM only a finding); SB-02, SB-03, SB-04 |
| AU3C-IS-011 | docs/audit/integrity_audit_2026.md L1194-L1196 (phase P4, "Sat 01-Aug-2026"), L1327-L1338 (IA-P4-01), L1452-L1453 (OQ-P4-2) | "OQ-P4-2: FIX-134 wire-or-delete, per half (IA-P4-01) — Rama's; the SL-monitor half is tick-feed-gated (⛔ the dormant-feed reopen trigger governs, not this audit)." | SB-04 (on the date the registry was frozen, SBM's wire-or-delete was recorded as an open question for Rama, not a decision); open point 2 |
| AU3C-IS-012 | orders/smart_tgt_manager.py L118-L120, L593-L595 | "effect-telemetry (ledger #1, frozen contract A2.3): dormant tripwire — a broker modify executed. Starved today (protocol never assigned)."; "any reach of this modify is the dormancy tripwire — counted at dispatch, success or raise." | SB-02 (STM's own comment records its starvation as the expected state); SB-11 |
| AU3C-IS-013 | core/schema.sql L304-L311 | "possibly multiple SL versions (trail updates)"; "when a trail SL update creates a new SL order at the broker, the old SL row stays (status=CANCELLED) but its superseded_by points to the new SL's order_id." | SB-11, SB-37 (a stale cancel-replace description, contradicting ST1, P8_P13 and AU3C-IS-001; STM writes no orders row) |
| AU3C-IS-014 | config/expected_managers.yaml L22-L23; L187-L188 | "Consumer: core/effect_telemetry (Phase B — NOT YET BUILT; until then this file is the frozen contract artifact)."; `effect_point: "orders/smart_tgt_manager.py:588 adapter.modify_order("` | SB-04 (the registry's consumer statement is stale at 970aabf: core/effect_telemetry.py exists, STM L58 imports it; the line references are stale: STM L596, OP L961) |
| AU3C-IS-015 | orders/smart_tgt_manager.py L210-L213 against L217-L219 | "drain + shut down the modify executor (if async path is enabled). wait=True with a short timeout so any in-flight broker modify completes and the broker / DB stay consistent." | SB-08 (the docstring contradicts the code's `wait=False, cancel_futures=True`) |
| AU3C-IS-016 | docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L303, L310 | "7f93c2f 16-Jun 16:46 FIX-181 tick-snap on SL/TGT, marketable-LIMIT emergency exits"; "478673f 23-Jun 23:11 FIX-181 fail-safe tick snap (DEFAULT_TICK fallback) + snap modify_order" | SB-27 (dates FIX-181's emergency-exit change; open point 6) |
| AU3C-IS-017 | docs/web_claude/00_source_documents/v2_design_spec.md L3-L9 ("Status: LOCKED", "Document version: 1.0 — 2026-04-14"), L782-L783, L845-L848 | W.7 "Live feed subscribes to ALL open positions (not empty for WARM)"; "Smart TGT manager registers all open positions from state_store"; R.6 "Smart TGT manager: register recovered positions"; "For each: recompute trail SL once from current candle history"; "Live feed: subscribe + recompute candle history" | SB-02 and SB-13 (the earliest restart design; module_32 ST8 and ST15 later replaced it with the `smart_tgt_state` recovery); proposed SB-46 (subscription of open positions) |
| AU3C-IS-018 | config/system_config.yaml L206; core/config_loader.py L351, L374-L379; orders/price_math.py L123 | "emergency_exit_buffer_pct: 0.01 # FIX-181: emergency/kill exits use marketable LIMIT (LTP ± 1%) so they fill but cap worst-case slippage"; price_math L123 "Overridable via capital.emergency_exit_buffer_pct." | SB-40 (the buffer has a key), SB-27 |

### D.3 Corrections to cited sources (misquoted, misdated, mischaracterised, stale)
- 1.3, row "Rama's recorded intent": CORRECTED as in D.1 (legacy records of dated Rama decisions and open Rama
  questions exist; HISTORICAL).
- 1.3, row "Documents": the search missed the sources of D.2 (AU3C-IS-001 to -011, -016, -017), including the
  legacy design authority files (locked_decisions.yaml, v2_design_spec.md) and the STM build specification.
- AU3-IS-032 (EM): quoted correctly, but the line references inside the quoted reason ("order_placer.py:949") and EM
  L188 ("smart_tgt_manager.py:588") are stale at 970aabf (OP L961; STM L596); and EM L22-L23 is stale (AU3C-IS-014).
  The writer treats the registry as "a telemetry expectation" only; the contract (AU3C-IS-010, L204-L206) shows that
  the registry's `reason:` encodes either a decision or a registered finding, so the STM and BEM reasons ("exits
  thread CLOSED") point to the 24-Jul decision (AU3C-IS-005), and the SBM reason points only to a finding.
- AU3-IS-005 and AU3-IS-037 ("P8_P13", "Per P8/P13") cite the locked decision by name only; the decision itself
  (AU3C-IS-001) was not opened. No misquote.
- AU3-IS-011 (ST7, ST13) and AU3-IS-043: the governing decision G6 (AU3C-IS-002) was not cited; A05 CA-11, which the
  writer quotes in 2.3, cites it.
- AU3-IS-010 ("G5b-style check"): the decision G5b (AU3C-IS-003) belongs to the reconciler; the record does not
  mischaracterise it.
- No cited source was found misquoted (each quoted line of section 9 that a record relies on was opened; the
  spot-check covered AU3-IS-001 to -005, -009, -013, -018, -019, -022 to -029, -032 to -035, -046, -047).

## Section E — Inherited and added-side items check
STATUS: IN PROGRESS

## Section F — Writer's sections 5 to 12, item by item; recomputed totals
STATUS: IN PROGRESS

## Section G — Open points of the checker brief
STATUS: IN PROGRESS

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: IN PROGRESS

## Section I — Records observations (not counted; nothing changed)
STATUS: IN PROGRESS
