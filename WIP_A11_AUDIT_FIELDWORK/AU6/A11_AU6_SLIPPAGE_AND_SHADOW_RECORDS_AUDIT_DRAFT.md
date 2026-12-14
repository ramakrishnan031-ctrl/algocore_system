# A11 AUDIT — PART AU6 — SLIPPAGE AND SHADOW RECORDS — WRITER'S DRAFT

- Part: AU6 (slippage recorder and shadow tracker; STUDY part P6, STUDY section 8)
- Round: AUDIT Round 5 (run 10 of 16)
- Legacy baseline: trading-system-prod-snapshot at 970aabf (970aabf3c78d777d9d34549e021f7c8e756c7bdb), static reading only
- Project records: algocore_system main at 5537631 (5537631d1fcfc732617cc02c9da02064518fbf51), read only
- Record prefix: SH. Started 14-Dec-2026 17:49 IST.
- Status of this draft: writer's draft for Claude; decides nothing for the project.

## 1. Scope, method and intent-source search record

### 1.1 Clone checks, inputs read, code read and searches run

Clone and pin checks at start (14-Dec-2026 17:48 IST; also in AU6/START_LOG.md, 24 lines, all MATCH):

| Check | Result |
|---|---|
| SHA-256 of the 8 fieldwork files and 11 algocore files pinned in the run prompt | 19 of 19 MATCH |
| (i) algocore_system HEAD | 5537631d1fcfc732617cc02c9da02064518fbf51, MATCH |
| (ii) algocore_system `git --no-optional-locks status --short` | nothing, MATCH |
| (iii) legacy clone HEAD | 970aabf3c78d777d9d34549e021f7c8e756c7bdb, MATCH |
| (iv) legacy clone `git --no-optional-locks status --short` | nothing, MATCH |
| (v) legacy clone write-bit find | no output, MATCH |

Clone checks at end: see the end of this sub-section (added at the close of the run).

Inputs read (all read only): briefs/BRIEF_AUDIT_COMMON.md and briefs/BRIEF_AU6.md in full; the investigation direction, the plan checkpoint REV1 and the allocation manifest REV2 (the AU6 parts and the general rules); inputs/allocation/AU6_ALLOCATION.txt in full; tools/backup_wip_audit.sh and tools/scan_identifiers.py (read, never edited); the A11 STUDY lines 1-147 and 517-1020 (sections 8, 10 to 19.3 and 20 as they bear on P6); the P6 evidence file A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md in full (L1-1735, 146 statements); the prior-topic hand-off entries for L1-010, L1-017, L1-018, L1-019, L1-021, L1-025, L1-027, L1-038, L1-048, L1-056, L1-057, L1-069, L1-070, L1-082 and R-02, R-04, R-22, R-25, R-34, R-38; the source-file inventory rows E-078 to E-108; the Decision Register entries D-54 (full), D-52, D-53, D-07, D-42, D-44 and D-48 to D-51 (the parts on audit method and access).

Code read at 970aabf (static, `cat -n`, `sed -n` or `git grep` with the four D-07 exclusions): orders/slippage_recorder.py L1-299 in full; orders/shadow_tracker.py L1-896 in full; the call sites and contracts listed at each record (main.py, core/events.py, core/state_store.py, core/schema.sql, config/system.yaml, config/loader.py, broker/order_monitor.py, broker/zerodha_adapter.py, data/live_feed.py, orders/order_placer.py, orders/eod_squareoff.py, orders/signal_processor.py, config/expected_managers.yaml, core/effect_telemetry.py, scripts/reconstruct_excursions.py, the tests named at each record). Correction to the list just given: the committed configuration file is config/system_config.yaml (SYS) and the loader is core/config_loader.py (CL).

Searches run (all in the legacy clone at 970aabf; every `git grep` carried ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'; no recursive search of the fieldwork tree):
- `git grep -l -i` of "shadow_tracker", "shadow tracker", "slippage_recorder", "SlippageRecorder", "ShadowTracker" over the whole tree (99 files: code, docs, tests), to find every intent source and reader;
- `git grep -n` of "environ" and "getenv" in SR and ST (no match);
- `git grep -l` of "tgt_method:" and `git grep -h` of "sl_method:" / "tgt_method:" in config/strategies/*.yaml (16 files; 16 FIXED_PCT, 16 RISK_REWARD);
- `git grep -n` of "FIX-013" in orders/order_placer.py (L2846, L2870, L3143, L3164);
- `git grep -n` of "order_execution_log", "market_execution_context" in the A15 readers named at P6-S087, and of "'OPEN'" / "exit_reason" in the innings readers (no reader filters innings on "OPEN");
- the further searches named in each record (each with the four exclusions).

### 1.2 Method as applied

The eight steps of BRIEF_AUDIT_COMMON section 4 (D-54 (1)) were applied to every allocated item and to every component and flow of STUDY section 8: the 146 statements of the P6 evidence file were the starting point (step 1); every Document 04 section 5.1 family was searched for intent (step 2; table 1.3); each key and value was searched by name (step 3); each flow was traced on its normal, rejection, exception, retry, restart, shutdown and flag routes (step 4); defaults, fallbacks, literals, signs, rounding, ticks and time were checked (step 5); every section 5.3 category was considered and is named in each record (step 6); each record carries the fields of section 6 (step 7); every code fact relied on was re-read at 970aabf with this draft's own file:line, and "lead: <ID>" marks where a STUDY statement or record led (step 8). STUDY facts were found to agree with the code at every line re-read, apart from the points listed in section 11. Rules applied: a lack of intent alone is not an ISSUE; an item with a MATCH part and an ISSUE part is ISSUE "with MATCH parts"; the KNOWN DEFECT test is conjunctive (a) to (d) and is stated wherever considered; "latent" is used only where the case needs a value, switch or wiring other than the committed one (the committed `shadow_tracker.enabled: false`, SYS L504, makes every tracker route latent); "minor" is used only with its basis; production values and runtime claims stay UNKNOWN / NOT ESTABLISHED; no statement says that a path did or did not run in production. Records are A11-side only; other topics' records are cited, never changed.

### 1.3 Intent-source search record (one row per Document 04 section 5.1 family)

| Family | How searched | What was found (local IDs, section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | SYS read at L488-510 and L664-720; core/schema.sql read at L1-30, L728-770, L1036-1142; CL read at L1139-1150, L2011, L2027-2029; key names searched with `git grep` | The `shadow_tracker` comment and key comments (AU6-IS-002); the innings banner and column comments (AU6-IS-004, AU6-IS-005); the slippage tables' banner and column comments (AU6-IS-018, AU6-IS-020); the band comments (AU6-IS-022); the schema conventions (AU6-IS-023); the loader's 1-to-5 validator (AU6-IS-006, as a stated range, CL L1145-1150) |
| Environment variables (by name only) | `git grep -n` of "environ" and "getenv" in SR and ST; P6-S105 (lead) | None: SR and ST read no environment variable (no match) |
| Strategy files | `git grep` of "sl_method:" and "tgt_method:" in config/strategies/*.yaml; strategies/schema.py L42, L85-95 | 16 strategy files, all `sl_method: "FIXED_PCT"` and `tgt_method: "RISK_REWARD"`; the model is `StrategyConfig` (strategies/schema.py L42), not the `StrategySchema` the tracker's docstrings name (AU6-IS-015). No strategy file states intent for the tracker or the recorder |
| Documents and legacy technical records (docs/, the five technical records) | `git grep -l -i` of the component names (99 files); read: docs/slippage_intelligence.md L1-79; the module 39 spec in full (L1-424); docs/audit/tick_candle_dormancy_25jul2026.md L115-150, L250-260, L280-297; the docs named by P6-S136 (docs/report_data_contract.md L421, docs/phase_c_cutover_runbook.md L142) as leads | The recorder's design (AU6-IS-018, AU6-IS-021); the tracker's locked design SH1 to SH15 (AU6-IS-003, AU6-IS-004, AU6-IS-006, AU6-IS-007, AU6-IS-011, AU6-IS-014, AU6-IS-026 to AU6-IS-028); the dormancy audit (AU6-IS-029). The five existing technical records were not opened in this run (they are not among the inputs this part was given); no intent from them is used |
| Comments and docstrings | SR read in full; ST read in full; main.py L2945-2971, L3089-3101; core/events.py L240-365; SS L2550-2581, L2796-2942 (as cited at each record) | AU6-IS-001, AU6-IS-008 to AU6-IS-010, AU6-IS-012 to AU6-IS-015, AU6-IS-017, AU6-IS-019, AU6-IS-024, AU6-IS-030 to AU6-IS-033 |
| Function and variable names | Read with the code; names that state an intent are cited where used (for example `_best_effort_insert`, `_LEG_UNKNOWN`, `is_tracking`, `_eod_fired_date`) | No name contradicts its code except where recorded (the `ltp` column, SH record for AP-20) |
| Log and alert texts | Every log and alert text in SR and ST read with the code | "reconciler recovery" (AU6-IS-009); "running in degraded mode" (ST L177-180); the WARNING texts of SR L151-152 and L191-192 |
| Tests (stated expectations only; never run) | tests/unit/test_slippage_recorder.py (names, docstrings and asserts at L21-84, L151-153, L173-278); tests/unit/test_shadow_tracker.py (test names L215-1493; read at L1271-1342) | AU6-IS-034, AU6-IS-035 |
| Earlier approved records (A01 to A10, registers) | The inherited records as the P6 evidence file and the hand-off file quote them; the Open Issues Register searched with `grep -n -i` for "shadow", "slippage_recorder", "innings", "market_execution_context", "trade_slippage", "order_execution_log" | A03 H-03, H-10, H-17, P-01, Q-04, Q-09, Q-22, Q-25, Q-44; A04 RD-01, RD-34, MO-05, CG-26; A05 LF-12; A06 PQ-12, PQ-13; A09 PD-01; A02 K-60, K-69, T-14 (cited at each record; their classifications unchanged) |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | `grep -n -i` of "shadow", "slippage", "innings" in the Decision Register (no entry on these components; the hits at L298, L576, L618, L730 concern other matters); Open Issues Register entries A03-22 (P-01), A03-37 (Q-22), A03-38 (Q-04) and A05-12 (LF-12) read | Rama's history answer is OPEN in each of A03-22, A03-37, A03-38 and A05-12; his new-system inputs there are Phase 2 inputs, not legacy intent, and are not used as intent sources. No Rama statement on the tracker or the recorder exists in the registers searched |

## 2. Disposition of every allocated item

STATUS: IN PROGRESS

## 3. ISSUE and UNKNOWN records

Common basis for every shadow-tracker record below: the committed value `shadow_tracker.enabled: false` (config/system_config.yaml L504, FACT about the file) makes `is_tracking`, `on_tick`, `_on_position_closed` and `_on_eod_complete` return at their first statement (orders/shadow_tracker.py L213-214, L228-229, L273-274, L426-427), and every other tracker method that writes or decides is reached only from those four (call sites L265, L398, L407, L449, L488, L601, L632; lead: P6-S013). So every tracker route below needs `enabled: true`, a value other than the committed one: "latent" in this section always has that basis unless another is named. Production values: UNKNOWN / NOT ESTABLISHED.

##### SH-01 — The innings cap: the schema says "at most 3", the loader and the spec allow 1 to 5, and no constraint enforces either (ISSUE, latent)
- Area and flow: STUDY 8.3 and 8.8; shadow tracker, cascade cap; configuration `shadow_tracker.max_innings`.
- Issue category (and categories examined): intended against actual (sources conflict and the code resolves them one way); consistency across components (schema, loader, tracker). Examined also: logic (the cap test), defaults, flow and state. Not applicable: failure handling.
- Intended behaviour and source: AU6-IS-005 (core/schema.sql L738 "UNIQUE(trade_id, inning_number): each trade can have at most 3 innings."; L735-736 "Innings 2 and 3 are simulated"); AU6-IS-039 (orders/shadow_tracker.py L70 "inning_number 2–3 = simulated (no broker orders)"; spec L34 "inning_number: int # 1, 2, or 3"); against AU6-IS-006 (spec L228 "int 1-5, validated"; ST L114 "int 1–5 (default 3)") and AU6-IS-025 (core/config_loader.py L1142 "SH4: total innings allowed (1–5); inning 1 is real"). AU6-IS-002 (SYS L505 "SH4: total innings (1 real + up to 2 simulated)") agrees with 3. The sources conflict: three say at most 3, three say 1 to 5. No later-dated source names and replaces the other (HISTORICAL; none is dated against the others).
- Actual code path: core/config_loader.py L1145-1150 (`_validate_max_innings`, 1 to 5 inclusive); main.py L2954 (`max_innings=sh_cfg.max_innings`); orders/shadow_tracker.py L145 (stored), L403 (`1 < self._max_innings`), L606 (`inning.inning_number < self._max_innings`); core/schema.sql L743-763 (no CHECK on `inning_number`; L761 `UNIQUE(trade_id, inning_number)`).
- Actual behaviour and effective value: the cap is the configured value alone; with 4 or 5 the tracker cascades to innings 4 and 5 and the table accepts them (a UNIQUE pair forbids only a second row with the same pair; SQLite semantics, INTERPRETATION). Committed `max_innings: 3` (SYS L505, FACT about the file), at which the schema comment holds. Production value: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P6-S107, P6-S113, P6-S114 (re-proved at the lines above). The code takes the 1-to-5 reading; the schema banner and the module docstring's "2–3" describe a 3-inning table that nothing enforces.
- Result and classification: ISSUE (a conflict between sources that the code resolves one way). FACT (code and DDL); INTERPRETATION (SQLite UNIQUE semantics); HISTORICAL (the sources). KNOWN DEFECT not considered: (a) fails (no mechanism enforces "at most 3").
- Severity or impact: latent (needs `enabled: true` and `max_innings` 4 or 5; both differ from the committed values).
- Owner: A11 (the tracker's cap); A03 (the schema comment, A03 H-10 item 8 owner text names A11 for item 8); A02 (the loader's range).
- Cross-reference: P6 AP-02; L1-017 (A03 H-10, item 8); SH-40.
- Depends on: none.
- Rama: Rama's intent would be needed to say which reading (3, or 1 to 5) was meant (section 8, question 1).

##### SH-02 — The exit reason "OPEN" is listed by the spec and the schema and never written (ISSUE, latent, minor)
- Area and flow: STUDY 8.3 and 8.6; innings states; the `exit_reason` column.
- Issue category (and categories examined): intended against actual (sources conflict; the code resolves them one way); consistency across components. Examined also: flow and state (how an open inning is represented), readers. Not applicable: calculation.
- Intended behaviour and source: AU6-IS-004 (spec L44 "exit_reason: Optional[str]    # "SL" | "TGT" | "EOD" | "OPEN""; core/schema.sql L755 "SL | TGT | EOD | OPEN; null until closed"); against AU6-IS-026 (spec L103, SH4 step 6: a new inning is created with "exit_price=None, exit_ts=None, exit_reason=None") and the tracker's own dataclass comment (orders/shadow_tracker.py L83 `# "SL" | "TGT" | "EOD" | None`). The sources conflict: "OPEN" as a value, or NULL for an open inning.
- Actual code path: orders/shadow_tracker.py L497-513 (new inning with `exit_reason=None`, L508); L350-355 (inning 1's mapped reason "SL", "TGT" or "EOD"); L263-265 and L449 (close reasons from `_check_hit` or "EOD"); `git grep -n "OPEN"` of orders/shadow_tracker.py: no match.
- Actual behaviour and effective value: an open inning is a row whose six exit fields are NULL; "OPEN" is never written. No innings reader filters on `exit_reason = 'OPEN'` (search in section 1.1: ops_dashboard/backend/readers/db_reader.py L950-956 and L1536-1541 count and take MAX(inning_number); reports/daily_report.py L127 reads through `get_innings_for_date`).
- Evidence and reasoning: lead: P6-S092 (re-proved). The code follows the "null until closed" reading.
- Result and classification: ISSUE (a conflict between sources that the code resolves one way). FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails (no mechanism; wording and design).
- Severity or impact: latent (needs `enabled: true`); minor, basis: no reader uses the value "OPEN" (search above), so no order, exit, close, stored trading status, capital figure, alert, detection, recovery step or audit-trail field changes; the difference is in which representation of "open" the sources name.
- Owner: A11 (the tracker's writes); A03 (the schema comment).
- Cross-reference: P6 AP-03; L1-017 (A03 H-10, A11-side comment differences); SH-40.
- Depends on: none.
- Rama: not needed for the classification.

##### SH-03 — The innings close has no from-state predicate and no row-count check: two closes of one inning, or a cascade that races the EOD copy, leave memory and table inconsistent (ISSUE, latent; KNOWN DEFECT not given)
- Area and flow: STUDY 8.3, 8.6 and 8.9; `_close_inning` from the tick path and from the EOD path; the innings close setter W6; the cascade's registration.
- Issue category (and categories examined): flow and state (a second close and a late registration); concurrency (two threads); intended against actual. Examined also: failure handling (the row-count), consistency across components (store and tracker). Not applicable: units.
- Intended behaviour and source: AU6-IS-028 (spec L321-323, SH15: "Concurrent PositionClosed + on_tick for same symbol: no races, consistent state"); AU6-IS-011 (spec L170, SH8: "No new innings started after EOD."); AU6-IS-012 (orders/shadow_tracker.py L158 "no new innings after EOD"); AU6-IS-007 (SH14 "All acquire same RLock."). AU6-IS-027 (spec L210, SH10: "UPDATE innings WHERE trade_id=? AND inning_number=?") and AU6-IS-033 (core/state_store.py L2848 "Populate closure fields on an existing innings row (SH10).") specify the bare match and say nothing on a row already closed.
- Actual code path: orders/shadow_tracker.py L256-265 (`on_tick` copies matching innings under the lock at L252-259 and calls `_close_inning` outside it); L437-450 (`_on_eod_complete` copies `_active_innings` at L442 and closes each copy at L449); L560-580 (`_close_inning`: the UPDATE and the `pop(trade_id, None)` under the lock, with no test that the inning is still in `_active_innings`; the pop's result is not used); L604-638 (cascade test with the unlocked `_eod_fired` read at L607, then `_start_simulated_inning`, which registers at L526-527); L455-456 (the EOD clear); core/state_store.py L2853-2870 (`UPDATE innings SET ... WHERE trade_id = ? AND inning_number = ?`, no predicate on the exit fields, no row-count read, returns None).
- Actual behaviour and effective value: when the tick path and the EOD path reach the same inning, both UPDATEs write and the later wins: an "SL" or "TGT" close can be replaced by "EOD" at the fallback price, or the reverse; both send an alert (L600-601). A tick close that passed its cascade test before the EOD handler set `_eod_fired` (L440) can register a new inning after the EOD copy (L442): if it registers before the clear (L455-456) it is dropped from memory with its row open; if after, it stays active after EOD. Committed `enabled: false`: no route runs.
- Evidence and reasoning: lead: P6-S057, P6-S093 (as corrected at check: (a) and (c) fail, (b) holds). Re-proved at the lines above. The race needs two threads (the feed consumer and the EOD publisher; P6-S116) and the RLock does not order them: each holds it only for its own copy and its own UPDATE-and-pop.
- Result and classification: ISSUE (the code demonstrates an inconsistent outcome against AU6-IS-028 and AU6-IS-011; the store's bare UPDATE matches AU6-IS-027 as written, which is the MATCH part of the setter's SQL). FACT (lines); INTERPRETATION (the race outcome). KNOWN DEFECT considered: (a) fails: no mechanism exists for a second close of an inning already closed (no still-active test before the UPDATE, no predicate, the pop result unused); (b) holds for the case "both callers reach the same inning" (the second UPDATE always writes); (c) fails: every route needs `enabled: true`, which the committed set-up does not select (SYS L504); (d) not needed. Not a KNOWN DEFECT.
- Severity or impact: latent (`enabled: true`). Impact if enabled: a simulated inning's stored outcome can be the wrong one of two closes, an inning row can stay open for good, and an inning can run after EOD; recovery and record integrity are affected, so "minor" is not given.
- Owner: A11 (the tracker's close and cascade); A03 (the setter's contract, A03 Q-09).
- Cross-reference: P6 AP-04; L1-025 (A03 Q-09; AU6 is an added side: disposition in AU5); SH-05, SH-08.
- Depends on: none.
- Rama: not needed for the classification.

##### SH-04 — The tracker's lock is held across the innings UPDATE, against the comment at ST L261, and its synchronous handlers run on the publishers' threads, not on an "event bus thread" (ISSUE, latent)
- Area and flow: STUDY 8.3, 8.4 and 8.9 (H30); `on_tick`, `_close_inning`, `_on_position_closed`, `_on_eod_complete`; the publishers' threads.
- Issue category (and categories examined): consistency (comment against code; spec against the bus); weakness (lock and thread waits). Examined also: concurrency (lock order), failure handling (busy timeout). Not applicable: calculation.
- Intended behaviour and source: AU6-IS-008 (orders/shadow_tracker.py L261 "# Process hits outside lock to avoid holding lock during DB writes"); against AU6-IS-007 (spec L139-149, SH7 "Under RLock: ... 2. Update innings table via update_inning_close(...) 3. Remove from _active_innings") and the code's own comment ST L555 "Update DB + remove from active under lock." The sources conflict on whether a DB write may run under the lock. On threads: AU6-IS-007 (SH14 "PositionClosed handler fires on event bus thread. EOD handler fires on event bus thread."), against AU6-IS-030 (core/events.py L243 "Synchronous in-process event bus." and L304 "Synchronous subscribers (default): invoked in the caller's thread.").
- Actual code path: orders/shadow_tracker.py L153 (one `threading.RLock`); L252-265 (`on_tick` releases its lock before `_close_inning`); L560-580 (`_close_inning` takes the lock and calls `update_inning_close` inside it); core/state_store.py L2853 (`with self.transaction()`), L531 (`BEGIN IMMEDIATE`), L112 (`PRAGMA busy_timeout = 30000`); orders/shadow_tracker.py L194-195 (synchronous subscriptions); core/events.py L321-336 (synchronous handlers run in the publisher's thread); the lock's other takers L215 (`is_tracking`), L437, L447, L455, L526.
- Actual behaviour and effective value: a thread in `update_inning_close` can hold the tracker's lock for as long as SQLite waits for the write lock, up to 30 s, and `is_tracking` (the signal processor's guard, signals/signal_processor.py L1991), `on_tick` (and with it the candle store's ticks of the same batch, main.py L2964-2969) and the EOD handler wait with it. The two event handlers run on whatever thread published: "order-monitor" for OP's exit-fill publish (orders/order_placer.py L2472-2480 inside `_handle_exit_fill`), the main thread or "order_reconciler_poll" for the reconciler and the CNC GTT monitor, "eod_squareoff_poll", the main thread or a `release_used` caller for EOD; so the inning-1 INSERT (up to the busy timeout), the alert's trades read and `notifier.send` (ST L705-708, L737-742) delay those publishers. Committed `enabled: false`: after construction the lock is never taken.
- Evidence and reasoning: lead: P6-S119, P6-S120, P6-M03 (as resolved: BEGIN IMMEDIATE is core/state_store.py L531). The L261 comment states a purpose ("avoid holding lock during DB writes") that `_close_inning` defeats by re-taking the lock for the write. No lock-order cycle is visible: under its lock ST takes no other Python lock; the EOD path can enter with FundManager's lock held (capital/fund_manager.py L1261 `with self._lock:`, callback at L1361; A13's code, pointer only), and nothing under the tracker's lock calls FundManager (INTERPRETATION).
- Result and classification: ISSUE (sources conflict and the code resolves them one way; the thread model differs from AU6-IS-007's). FACT (lines); INTERPRETATION (wait durations, SQLite busy-wait semantics). KNOWN DEFECT considered: (a) a mechanism exists for the tick loop's own section (the lock is released before the close, L261-265); (b) fails: that mechanism works as its comment intends for its own section, and the write under the lock is the spec's design (SH7). Not a KNOWN DEFECT.
- Severity or impact: latent (`enabled: true`). Impact if enabled: waits on the signal processor's guard, on the tick path and on the order monitor's poll thread during an exit fill; not minor (operational delay on order and exit paths).
- Owner: A11 (the tracker); A01 (the dispatcher and the threads that publish); A03 (the transaction and busy timeout); A13 (FundManager's lock, pointer only).
- Cross-reference: P6 AP-05; P6-M03; SH-10 (the dispatcher batch); SH-36, SH-37 (`is_tracking`).
- Depends on: none.
- Rama: not needed for the classification.

##### SH-05 — A failed close keeps the inning "for reconciler recovery", which no code performs, and the EOD clear then drops it with its row still open (ISSUE, latent)
- Area and flow: STUDY 8.3, 8.6 and 8.7; `_close_inning` failure route; `_on_eod_complete`'s clear.
- Issue category (and categories examined): failure handling (recovery named but absent); intended against actual; flow and state. Examined also: restart, consistency across components (reconciler). Not applicable: units.
- Intended behaviour and source: AU6-IS-009 (orders/shadow_tracker.py L556-558 "The inning stays in _active_innings so a later tick (or the reconciler) can pick it up and try again."; L573-575 log text "leaving inning in active set for reconciler recovery"); AU6-IS-010 (L452-454 "Clear explicitly to prevent zombie accumulation. Failures are already logged in _close_inning."); AU6-IS-004 (core/schema.sql L753-758 "nullable until closed").
- Actual code path: orders/shadow_tracker.py L561-579 (on an UPDATE exception: ERROR log and return, no pop, no cascade); L445-450 and L455-456 (EOD closes each copy, then clears `_active_innings` whatever each close did); search: `git grep -n -w innings` in non-test code outside ST finds no reader or writer that recovers innings (the store's helpers core/state_store.py L2796-2942; reports/daily_report.py L127; ops_dashboard/backend/readers/db_reader.py L956, L1541; scripts/backup_restore_drill.py L58; a docstring at orders/order_reconciler.py L2385-2388; lead: P6-S058 as checked).
- Actual behaviour and effective value: after a failed close the inning is retried only if a later tick hits again (L262-265) or at EOD (L449); if the EOD close fails too, the clear removes it from memory and its row stays open for good in this and every later process (no code reads innings back, SH-08). The "reconciler" named in the comment and the log text has no counterpart. Committed `enabled: false`: no route runs.
- Evidence and reasoning: lead: P6-S057, P6-S058, P6-S062 (re-proved). The FIX-023 comment accepts the loss from memory; it does not provide the recovery that the H-13 comment and the log text promise.
- Result and classification: ISSUE (the recovery stated by AU6-IS-009 does not exist; the open row contradicts AU6-IS-004's "until closed"). FACT; INTERPRETATION (the permanence of the open row rests on SH-08). KNOWN DEFECT considered: (a) fails (no recovery mechanism exists); (c) fails (`enabled: false`). Not a KNOWN DEFECT.
- Severity or impact: latent (`enabled: true` and a failed UPDATE, for example a locked database beyond the busy timeout). Impact: recovery and record integrity; not minor.
- Owner: A11 (the tracker); A12 (the reconciler named in the text; it has no innings code).
- Cross-reference: P6 AP-06; SH-03, SH-08; SH-29 (runtime part).
- Depends on: none.
- Rama: not needed for the classification; the log text's operator meaning could be asked (section 8, question 3).

##### SH-06 — An inning with no tick closes at EOD at its entry price, with no WARNING, and nothing subscribes the innings' symbols; the `live_feed` argument the docstrings describe is never used (ISSUE, latent)
- Area and flow: STUDY 8.1, 8.3 and 8.7; `_on_eod_complete`'s price; the tick supply; the stored `live_feed`.
- Issue category (and categories examined): intended against actual (missing WARNING; unused source); failure handling (a silent fallback); weakness (fabricated zero results); consistency (docstring against code). Examined also: defaults (the entry-price fallback), flow and state. Not applicable: rounding.
- Intended behaviour and source: AU6-IS-011 (spec L166-168, SH8: "Determine current_ltp: if live_feed has last tick for symbol: use it else: use inning.entry_price (fallback, log WARNING)"); spec L54, SH2 ("live_feed, # subscribe to tick updates"); orders/shadow_tracker.py L108 ("live_feed -- used for last-price fallback in EOD handler"); AU6-IS-002 (SYS L500-501 names the mechanism "the EOD close falls back to entry_price when _last_price was never tick-populated" and L503 "RE-ENABLE ONLY once ticks actually flow; nothing else is required."); AU6-IS-029 (docs/audit/tick_candle_dormancy_25jul2026.md: "This is worse than a silent no-op." and "no owner is defined for subscription", L284-292).
- Actual code path: orders/shadow_tracker.py L445-450 (`ltp = self._last_price.get(ing.symbol, ing.entry_price)` at L448, no log); L253 (the only write of `_last_price`, from ticks routed to `on_tick`); L139 (`self._live_feed = live_feed`, never read again: `grep -n "_live_feed"` of ST gives L139 only); no `subscribe` call to the feed in ST (grep: L194-195 are bus subscriptions); the only non-test `LiveFeedManager.subscribe` call is orders/order_placer.py L3404 (OP's exit-retry path; lead: P6-S052).
- Actual behaviour and effective value: a simulated inning whose symbol produced no tick closes at EOD at its own entry price with `pnl_per_share` and `pnl_pct` 0.0 (ST L803-810), with no WARNING; the tracker subscribes no token itself, so even with ticks flowing it receives ticks only for symbols another path subscribed. `live_feed` has no effect in ST. Committed `enabled: false`: no route runs.
- Evidence and reasoning: lead: P6-S061, P6-S052, P6-M01 (re-proved). SYS L503's "nothing else is required" does not follow from the code: re-enabling with ticks flowing for other symbols would still close every unsubscribed inning at its entry price without a WARNING (INTERPRETATION). The legacy counts in SYS L497-502 and the dormancy audit are HISTORICAL accounts, not evidence (P6-S137 (l)).
- Result and classification: ISSUE (the WARNING of AU6-IS-011 is absent; the docstring's use of `live_feed` does not exist; the "nothing else is required" claim of AU6-IS-002 is contradicted by the static code). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT not considered for the WARNING and the docstring: (a) fails (no mechanism).
- Severity or impact: latent (`enabled: true`). Impact: records of simulated outcomes that look real and an absent operator signal; not minor (awareness and record integrity).
- Owner: A11 (the tracker); A05 (the feed and subscriptions, pointer only); A01 (the `live_feed` argument at main.py L2949).
- Cross-reference: P6 AP-07; P6-M01; L1-017 (A11-side comment differences); SH-29 (runtime: whether ticks flowed).
- Depends on: none.
- Rama: Rama's intent would be needed on whether the tracker was meant to subscribe its own symbols (section 8, question 2).

##### SH-07 — `_eod_fired` is never reset, so after midnight in the same process no inning cascades (ISSUE, latent)
- Area and flow: STUDY 8.3 and 8.7; the EOD flag and the two cascade tests.
- Issue category (and categories examined): flow and state (a per-day flag kept across days); intended against actual; time. Examined also: the duplicate-event guard (date-based), restart restore. Not applicable: calculation.
- Intended behaviour and source: AU6-IS-012 (orders/shadow_tracker.py L158 "Set to True when EodSquareoffComplete fires; no new innings after EOD." and L159-160 "BL-13: _eod_fired_date holds the YYYY-MM-DD string of the day the bool was set."); AU6-IS-035 (tests/unit/test_shadow_tracker.py L1272 docstring "After date change, new EOD event updates _eod_fired_date (guard not frozen to D0)."); AU6-IS-026 (spec L83-85, SH3: the cascade conditions name no EOD flag; a cascade is due on any day when the reason is SL or TGT, the cap allows and the market is open). The sources state a per-day EOD state.
- Actual code path: orders/shadow_tracker.py L164 (`_eod_fired = False`), L185 and L440 (`= True`): the only assignments (`grep -n "_eod_fired"` of ST); L404 and L607 (cascade tests read `_eod_fired` with no date comparison); L430 (only the duplicate-event guard compares `_eod_fired_date` with today).
- Actual behaviour and effective value: in a process that stays up past midnight after an EOD, `_eod_fired` stays True, so no inning 2 or 3 starts on any later day of that process, while a new day's `EodSquareoffComplete` is still handled (its date differs, L430-441). Committed `enabled: false`: no route runs.
- Evidence and reasoning: lead: P6-S063, P6-S064 (re-proved). The flag's own comment ties it to a day; the cascade tests ignore the day.
- Result and classification: ISSUE (the code's cascade state is frozen to the first EOD, against AU6-IS-012 and AU6-IS-035's per-day meaning). FACT; INTERPRETATION (the multi-day consequence). KNOWN DEFECT considered: (a) fails (no reset mechanism exists for the cascade flag); (c) fails (`enabled: false`). Not a KNOWN DEFECT.
- Severity or impact: latent (`enabled: true` and a Live process that spans two trading days; whether one ever did is UNKNOWN / NOT ESTABLISHED, P6-S137 (d)).
- Owner: A11 (the tracker); A01 (the service window, whether a process spans days).
- Cross-reference: P6 AP-08; SH-29 (item (d)).
- Depends on: none.
- Rama: not needed for the classification.

##### SH-08 — Innings left open by an earlier process are neither loaded, closed nor updated by a new process (ISSUE, latent; static part of L1-027)
- Area and flow: STUDY 8.7 (A3, H31); start-up restore; innings rows of innings 2 and later with NULL exit fields.
- Issue category (and categories examined): flow and state at restart; failure handling (no recovery). Examined also: consistency across components (no other writer), readers. Not applicable: units.
- Intended behaviour and source: AU6-IS-011 (spec L159-170, SH8: every active inning is closed at EOD with reason "EOD"); AU6-IS-004 (core/schema.sql L753-758 "nullable until closed"); AU6-IS-009 (ST L556-558: an inning whose close failed is picked up "and try again"). No source says what a new process does with an earlier process's open innings (not established); the defect is the one the code itself demonstrates against the "until closed" and SH8 sources.
- Actual code path: orders/shadow_tracker.py L119-195 (`__init__` reads only the eod_squareoff_log row, L172-191; `_active_innings` starts empty, L152); L203-219, L221-265, L415-461 (all three readers see only `_active_innings`); search: `git grep -n` of `insert_inning`, `update_inning_close`, "UPDATE innings", "INSERT INTO innings" in non-test code finds only ST L388, L517, L562 and core/state_store.py L2810, L2856 (lead: P6-S100 as checked); a later `PositionClosed` for the same trade cannot reopen the sequence (inning 1's INSERT meets `UNIQUE(trade_id, inning_number)`, core/schema.sql L761; ST L387-394).
- Actual behaviour and effective value: such rows stay open for good, `is_tracking` returns False for their symbols, and no EOD close is ever written for them. Committed `enabled: false`: no new open row is written. Whether such rows exist in production: UNKNOWN / NOT ESTABLISHED (SH-29).
- Evidence and reasoning: lead: P6-S099, P6-S100 (re-proved). The code shows the permanence statically; the runtime question stays UNKNOWN, as BRIEF_AU6 section 1 directs.
- Result and classification: ISSUE (a defect of flow and state the code itself demonstrates: a row described as open "until closed" can never be closed, against SH8's close-every-active-inning intent). FACT. KNOWN DEFECT considered: (a) fails (no mechanism restores or closes an earlier process's innings); (c) fails (`enabled: false`). Not a KNOWN DEFECT.
- Severity or impact: latent (`enabled: true` and a stop while a simulated inning is active). Impact: restart and record integrity; not minor.
- Owner: A11.
- Cross-reference: P6 AP-10; L1-027 (A03 Q-25; its UNKNOWN classification is unchanged, runtime part at SH-29); SH-03, SH-05.
- Depends on: none.
- Rama: not needed for the classification.

##### SH-09 — The tick close uses the LTP even when the stop was found on the bid or ask, and in LTP mode bid and ask are 0.0 (ISSUE with MATCH part, latent)
- Area and flow: STUDY 8.3; `on_tick` and `_check_hit`; the price written by a tick close.
- Issue category (and categories examined): logic and calculation (the close price against the detection price); intended against actual; consistency across components (feed mode). Examined also: signs (LONG bid, SHORT ask), the 0.0 fallback, invalid values (NaN, negative). Not applicable: restart.
- Intended behaviour and source: AU6-IS-013 (orders/shadow_tracker.py L778-782: "SL simulation uses the fill-side of the book when depth is available. A LONG position exits on the bid (where we'd sell); SHORT exits on the ask (where we'd cover). Using LTP over-optimistically delays simulated stops. When bid/ask are 0.0 (unavailable) we fall back to LTP -- preserves prior behaviour."; data/live_feed.py L279-282 "shadow_tracker uses these for SL simulation to avoid LTP-at-ask optimism. Missing depth falls back to 0.0 and shadow_tracker reverts to LTP-based checks."); AU6-IS-029 (the dormancy audit, L250-256: MODE_FULL "would populate bid/ask (so shadow_tracker could stop being LTP-at-ask optimistic, per Audit #20)" and "If subscribing: use MODE_LTP."); AU6-IS-007 (spec SH6, LTP-only tests, the earlier design).
- Actual code path: orders/shadow_tracker.py L248-249 (`bid`/`ask` from the tick, 0.0 when absent); L263-265 (`hit = _check_hit(...)` then `self._close_inning(ing, ltp, hit)`: the close price is the LTP); L788-799 (LONG stop on `bid if bid > 0.0 else ltp`, SHORT on `ask if ask > 0.0 else ltp`; target on the LTP); data/live_feed.py L283-300 (bid and ask 0.0 unless the raw tick has depth); L191 and L353 (`set_mode(KiteTicker.MODE_LTP, ...)` on subscribe and on reconnect).
- Actual behaviour and effective value: when depth is present, a LONG stop detected on the bid closes at the LTP, which is at or above that bid, so the simulated loss is smaller than the bid-side exit that Audit #20 describes (and the SHORT case mirrors it on the ask; INTERPRETATION). In LTP mode (the committed feed mode in code) bid and ask are 0.0 (INTERPRETATION resting on A05 LF-12's statement about the SDK payload, P6-S051 as corrected), so the stop is tested on the LTP for both directions, which is AU6-IS-013's stated fallback (the MATCH part). A negative, NaN or `None` bid or ask also falls back to the LTP (`> 0.0` test; P6-S128). Committed `enabled: false`: no route runs.
- Evidence and reasoning: lead: P6-S049, P6-S050, P6-S051, P6-S128 (re-proved). The detection and the fill price use different sides of the book.
- Result and classification: ISSUE with MATCH part (the close price contradicts AU6-IS-013's fill-side reasoning; the LTP fallback at 0.0 matches it). FACT (code); INTERPRETATION (the LTP-mode payload; the direction of the bias). KNOWN DEFECT considered: (a) fails for the close price (no fill-side mechanism exists for the price written; the only fill-side mechanism is the detection). Not a KNOWN DEFECT.
- Severity or impact: latent (`enabled: true` and a feed mode with depth, which no committed code selects: data/live_feed.py L191, L353; the `set_mode` wrapper L206-209 has no non-test caller, lead: P6-S051 as corrected).
- Owner: A11 (the tracker's use of bid and ask); A05 (the feed mode and parser).
- Cross-reference: P6 AP-11; L1-057 (A05 LF-12, A11 side); SH-45 (the hit test's MATCH part).
- Depends on: none.
- Rama: not needed for the classification.

##### SH-10 — An exception in the tracker's tick path ends the dispatcher's batch for the candle store too (ISSUE, latent)
- Area and flow: STUDY 8.1 and 8.9 (H32); main.py's `_tick_dispatcher`; `on_tick`'s unguarded steps; the feed's callback guard.
- Issue category (and categories examined): failure handling (one consumer's exception stops another's input); weakness (coupling of a simulation to market-data building); consistency across components. Examined also: threads (one consumer thread), invalid values. Not applicable: calculation.
- Intended behaviour and source: spec L379-386 (step 7, "Preferred wiring (cleaner, test-friendly)": a `_tick_dispatcher` loop calling `candle_store.on_tick` then `shadow_tracker.on_tick`, with no statement on errors); data/live_feed.py L603-604 ("FIX-029: bare except with CRITICAL log + traceback / DO NOT re-raise: consumer thread must be immortal"), which protects the thread, not each consumer. No source states whether one consumer's failure may stop the other's ticks (not established); the weakness is the one the code demonstrates.
- Actual code path: main.py L2964-2969 (the loop has no try; `candle_store.on_tick` at L2968, `shadow_tracker.on_tick(t)` at L2969); orders/shadow_tracker.py L245 (`float(tick["last_price"])`), L248-249 (`float` of bid and ask), and in `_close_inning` L611-615 (cascade read), L608 (`is_market_open`) and `_start_simulated_inning` outside its insert try (L481-513), none caught in ST; data/live_feed.py L605-618 (the guard catches, logs `log_exception` and CRITICAL, and goes on to the next callback).
- Actual behaviour and effective value: an exception from `on_tick` for one tick ends the loop for the rest of that batch, so neither the candle store nor the tracker receives the remaining ticks of the batch; the feed logs CRITICAL once per batch. Committed `enabled: false`: `on_tick` returns at L228-229 before any raise point.
- Evidence and reasoning: lead: P6-S006, P6-S007, P6-S123 (3), P6-S124 (re-proved). Python semantics: an uncaught exception leaves the `for` loop (INTERPRETATION).
- Result and classification: ISSUE (a failure-handling weakness the code demonstrates; intent not established for per-consumer isolation, basis named: a simulation's error drops market data used for candles). FACT; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (no per-consumer isolation mechanism exists in the dispatcher).
- Severity or impact: latent (`enabled: true` and ticks reaching the tracker, UNKNOWN in production, P6-S137 (b)). Impact: lost candle input for the rest of a batch; not minor (market-data integrity).
- Owner: A01 (the dispatcher in main.py); A11 (the tracker's raise points); A05 (the feed guard, pointer only).
- Cross-reference: P6 AP-12; L1-057 (A05 LF-12 owner text names A01 for the dispatcher); SH-04.
- Depends on: none.
- Rama: not needed for the classification.

##### SH-11 — The strategy-derived stop and target are unreachable on the committed wiring; the reachable fallback differs from the spec's rule, inning 1's FIX-013 recalculation never runs, and the docstrings name a `StrategySchema` type (ISSUE, latent)
- Area and flow: STUDY 8.3 and 8.8; `_compute_sl_tgt`, `_derive_sl_tgt_from_strategy`, inning 1's target in `_on_position_closed`; main.py's construction.
- Issue category (and categories examined): intended against actual (the primary path unwired); logic and calculation (the fallback's figures); consistency across components (the copy of the signal processor's rules; the type name). Examined also: defaults (0.01 and 0.02), rounding (SH-13), strategy files. Not applicable: threads.
- Intended behaviour and source: AU6-IS-014 (spec L92-96, SH4: "Fetch original strategy ... Apply strategy.sl_method to new entry_price -> new sl_price / Apply strategy.tgt_method to new entry_price -> new tgt_price (Same derivation rules as signal_processor._derive_prices and _derive_target, already implemented.)"; ST L18-22 "Optional strategies dict for SL/TGT derivation in innings 2+." and "derive new SL/TGT from strategy params (or fallback to effective-pct from trade record)."; ST L821 "Mirrors signal_processor._derive_prices and _derive_target logic."); AU6-IS-036 (ST L318-319 "FIX-013: Recalculate TGT from actual entry price to preserve R:R. SL stays anchored to original strategy level (matches order_placer)." and L321-323, the H-8 comment that the old key made "the FIX-013 RISK_REWARD TGT recalc below never ran"); AU6-IS-015 (ST L113 and L660 "StrategySchema"); AU6-IS-041 (orders/order_placer.py L2846-2848, A10's file: "FIX-013: TGT price is recalculated from avg_fill_price to preserve risk:reward ratio under entry slippage."). Strategy files: all 16 in config/strategies/ use `sl_method: "FIXED_PCT"` and `tgt_method: "RISK_REWARD"` (search, section 1.1).
- Actual code path: main.py L2946-2958 (no `strategies` argument; the only non-test construction, `git grep -n "ShadowTracker("`); orders/shadow_tracker.py L128 (`strategies: Optional[Dict] = None`), L144 (stored); L327 (inning-1 test false, so L346 `tgt_initial = tgt_initial_theoretical`); L666 (strategy test false) and L670-685 (fallback: `sl_pct = abs(trade_entry - trade_sl) / trade_entry`, `tgt_pct = abs(trade_tgt - trade_entry) / trade_entry`, else 0.01 and 0.02; then `entry * (1 ± pct)`); L813-861 (`_derive_sl_tgt_from_strategy`, unreachable); `git grep -n "StrategySchema"` finds only ST L113 and L660; the model is `StrategyConfig` (strategies/schema.py L42; fields L85-95, including `sl_gap_buffer_pct` at L91, which the tracker's copy does not read); orders/order_placer.py L2870-2876 (OP places the target at `calc_tgt_price` of the fill price).
- Actual behaviour and effective value: innings 2 and later take the trade's effective percentages (measured from the actual fill price `trade_entry` against `sl_initial` anchored at the signal level and `tgt_initial` computed before the fill), with no stop band clamp (`sl_min_pct`/`sl_max_pct`), no gap buffer and no R:R recomputation, so their stop and target generally differ from the strategy rule the spec names (INTERPRETATION). Inning 1's `tgt_price` is `tgt_initial`, not the fill-recalculated target that OP placed, although the H-8 comment says the fix makes the recalculation run: with no strategies dict it never runs. The type named in two docstrings does not exist. Committed `enabled: false`: none of these paths runs.
- Evidence and reasoning: lead: P6-S044, P6-S065 to P6-S068, P6-S110 (re-proved); A09 PD-01 (the copy; A09's formulas are not re-audited here).
- Result and classification: ISSUE (the intended derivation of AU6-IS-014 and the recalculation of AU6-IS-036 are unwired; the documented fallback runs instead; the type name is stale). FACT; INTERPRETATION (the size of the differences). KNOWN DEFECT considered: (a) holds (a derivation mechanism exists); (b) fails (the mechanism is unwired); (c) fails (`enabled: false`). Not a KNOWN DEFECT.
- Severity or impact: latent (`enabled: true`). Impact if enabled: simulated innings measured against stops and targets the strategy would not have set, and inning 1's target differs from the real target leg; record integrity of the simulation; not minor.
- Owner: A11 (the tracker's derivation and reachability); A01 (the construction without `strategies`); A09 (the formulas and the "single source" claim, A09 PD-01); A02 (the strategy fields, A02 T-14).
- Cross-reference: P6 AP-14; L1-082 (A09 PD-01, A11 side); L1-010 (A02 T-14; AU6 is an added side: disposition in AU3); SH-13.
- Depends on: none.
- Rama: not needed for the classification.

##### SH-12 — The effect-telemetry registry entry carries line numbers and a key name that do not match the baseline (ISSUE, minor)
- Area and flow: STUDY 8.10; the tracker's effect-telemetry handle and its registry entry (A15's file).
- Issue category (and categories examined): consistency (an intent source against the code). Examined also: whether the code reads the stale fields. Not applicable: flow and state, calculation.
- Intended behaviour and source: AU6-IS-016 (config/expected_managers.yaml L205-211: `ctor: "main.py:2524"`; `effect_point: "orders/shadow_tracker.py:461 _start_simulated_inning (inning row write)"`; `reason: "SH13 shadow.enabled=false (yaml:402) — disabled 25-Jul d31759f (X4 fabrication; VOID set stays)"`).
- Actual code path: main.py L2946 (construction); orders/shadow_tracker.py L465 (`_start_simulated_inning`), L481 (`self._fx_inning.inc()`); config/system_config.yaml L504 (`shadow_tracker.enabled`); core/effect_telemetry.py L280 (the only use of a registry text field by code: the `reason` text before "—" goes into a MISMATCH message); `git grep -n` of "effect_point" and "ctor" in core/effect_telemetry.py, scripts/, ops/ and ops_dashboard/backend: no reader of those two fields.
- Actual behaviour and effective value: the registry's `ctor` and `effect_point` texts point at main.py L2524 and ST L461 (the baseline lines are main.py L2946 and ST L465/L481), and its `reason` names a key "shadow.enabled" at "yaml:402" (the key is `shadow_tracker.enabled` at SYS L504). The `state: expected-dormant` value, which the code reads, matches the committed `enabled: false`.
- Evidence and reasoning: lead: P6-S070, P6-S132 (re-proved). The texts are stale references; the dormant state they declare is right.
- Result and classification: ISSUE (intent-source text that does not match the baseline). FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails (no mechanism; wording).
- Severity or impact: minor, basis: the stale fields are read by no code except the `reason` prefix shown in a MISMATCH message, which fires only if the tracker acts while declared dormant; no order, exit, close, stored status, capital figure, alert content of a trading event, detection, recovery step or audit-trail field changes.
- Owner: A15 (the registry); A11 (the tracker's handle and increment).
- Cross-reference: P6 AP-15; L1-017 (A11-side comment differences).
- Depends on: none.
- Rama: not needed.

##### SH-13 — Simulated stops and targets are neither rounded nor snapped to the tick, while the real legs are (ISSUE, latent, minor)
- Area and flow: STUDY 8.3 and 8.9 (C11); `_compute_sl_tgt` fallback and the hit test.
- Issue category (and categories examined): consistency across components (simulated thresholds against the real legs' tick grid); rounding and ticks. Examined also: precision of P&L figures, equality at the threshold. Not applicable: restart.
- Intended behaviour and source: AU6-IS-014 (spec SH4: the simulated stop and target follow "Same derivation rules as signal_processor._derive_prices and _derive_target"); orders/price_math.py L30-36 (`round_to_tick` docstring: "Round `price` to a valid exchange tick multiple", for "SL/TGT prices and slippage rounding"); AU6-IS-023 (core/schema.sql L15-16 "Rupee precision is 2 decimal places"). No source states whether a simulated threshold must sit on the tick grid (not established); the inconsistency with the real legs is what the code demonstrates.
- Actual code path: orders/shadow_tracker.py L678-683 (`entry_price * (1.0 ± pct)`, unrounded); L482 (the next entry is the previous exit price); L803-810 (unrounded P&L); `grep -n "round(\|tick_size"` of ST: no match; main.py L3088 (`order_placer.set_instrument_cache(instrument_cache)  # IC8: tick rounding`, the real legs' rounding, A10's).
- Actual behaviour and effective value: a simulated stop or target is in general off the instrument's tick grid, so a simulated hit can trigger up to one tick away from where a real leg derived the same way would rest (INTERPRETATION). Committed `enabled: false`: no route runs.
- Evidence and reasoning: lead: P6-S065, P6-S126 (re-proved). The signal-time derivation that the spec names does not round either (signals/signal_processor.py L1748-1900: no `round` or `tick` in that range, `awk` search), so the difference arises against OP's placement rounding, not against the spec's rule.
- Result and classification: ISSUE (an inconsistency the code demonstrates between simulated thresholds and the real legs' grid). FACT; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (no rounding mechanism in the tracker).
- Severity or impact: latent (`enabled: true`); minor, basis: the difference is at most one tick in a simulated threshold of an analytics record that feeds no decision (P6-S088), and no order, exit, close, stored trading status, capital figure, alert, detection, recovery step or audit-trail field of a real trade changes.
- Owner: A11 (the tracker); A09 (the tick-rounding helper, pointer only); A10 (the real legs' rounding, pointer only).
- Cross-reference: P6 AP-16; SH-11.
- Depends on: none.
- Rama: not needed.

##### SH-14 — Innings timestamps mix naive and offset forms in one column, and an unparseable trade time becomes "now" without a log (ISSUE, latent)
- Area and flow: STUDY 8.3 (time reads) and 8.9 (C11); `_parse_ts`, inning 1's times, the close time, inning 2's and 3's entry times.
- Issue category (and categories examined): consistency (format against the schema convention); invalid values (silent substitution); time. Examined also: the date filter of the store's reader, durations. Not applicable: signs.
- Intended behaviour and source: AU6-IS-023 (core/schema.sql L12 "All TEXT timestamps are ISO-8601 IST (e.g., "2026-04-14T09:30:00+05:30")"); core/schema.sql L750 (`entry_ts TEXT NOT NULL, -- ISO-8601 IST`); AU6-IS-033 (core/state_store.py L2851 "exit_ts should be ISO-8601 IST string."); against orders/shadow_tracker.py L866-869 (`_parse_ts`: "Always returns naive IST. FIX-A: Ensures all returned datetimes are naive (no tzinfo) to prevent TypeError on subtraction"). The sources conflict on the stored form only where the naive value is written.
- Actual code path: orders/shadow_tracker.py L358-361 (inning 1's `entry_ts` and `exit_ts` naive, from `_parse_ts` or `self._now().replace(tzinfo=None)`); core/state_store.py L2823, L2827 (`isoformat()` of what it receives); orders/shadow_tracker.py L483 (inning 2's `entry_ts` is inning 1's naive `exit_ts`); L553 (every close writes `now.isoformat()` of an aware time); L589-597 (`exit_ts=now`, aware, which becomes inning 3's `entry_ts`); L871-872 and L880-881 (`_parse_ts` returns the current time for an empty or unparseable string, with no log).
- Actual behaviour and effective value: inning 1's times and inning 2's entry time are written without an offset; every close time and inning 3's entry time carry "+05:30"; so inning 2's row holds one of each (INTERPRETATION from the code). The date prefix is the same, so `get_innings_for_date`'s `substr(entry_ts, 1, 10)` filter (core/state_store.py L2899) is unaffected (lead: P6-S072). A trade time that does not parse becomes the current time silently, so inning 1's `entry_ts` and `duration_sec` would then be wrong with no trace. Committed `enabled: false`: no route runs.
- Evidence and reasoning: lead: P6-S043, P6-S045, P6-S072, P6-S128 (re-proved).
- Result and classification: ISSUE (the stored form differs from AU6-IS-023's convention on two of the five timestamp writes, and the silent substitution is a failure-handling weakness the code demonstrates). FACT; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (no mechanism normalises the stored form or reports a parse failure).
- Severity or impact: latent (`enabled: true`). Impact: record integrity of the simulation's times; "minor" not given because the silent substitution affects the record's trail.
- Owner: A11 (the tracker's times); A03 (the store's write of what it receives).
- Cross-reference: STUDY P6-S072 (no allocated point; recorded under STUDY coverage 8.3 and 8.9); SH-49 (the time helpers' MATCH part).
- Depends on: none.
- Rama: not needed.

##### SH-15 — The inning alert omits the entry price that the spec and the test's docstring require (ISSUE, latent)
- Area and flow: STUDY 8.3; `_send_alert` on every inning close.
- Issue category (and categories examined): intended against actual (alert content). Examined also: severity level, failure handling (the nested read and the outer try), thread of the send. Not applicable: calculation.
- Intended behaviour and source: AU6-IS-028 (spec L315, SH15: "Alert contains symbol, inning_number, entry, exit, pnl_pct"); AU6-IS-035 (tests/unit/test_shadow_tracker.py L1010 docstring "Alert message contains symbol, inning_number, entry, exit, pnl_pct (SH7)."; its asserts, L1032-1036, check only the symbol, the exit price and a "%"); AU6-IS-002 (SYS L506 "SH7: send Telegram INFO on each inning close").
- Actual code path: orders/shadow_tracker.py L689-747: title `f"[{self._mode}] {emoji} {reason} — {inning.symbol}"` (L729-731); body "Exit: ... | Direction: ...", "P&L: ... (...) | Inning: ..." (L732-736); `severity="INFO"` (L737-742); the outer `except Exception` logs ERROR (L743-747).
- Actual behaviour and effective value: the alert carries the symbol, reason, exit price, direction, rupee and percentage P&L and the inning number, and no entry price; it is sent at INFO as SYS L506 states (the MATCH part). Committed `enabled: false`: no alert is sent.
- Evidence and reasoning: lead: P6-S069 (re-proved). The test's docstring and the spec state the entry; the asserts do not test it, so the test does not show a later intent that replaced it.
- Result and classification: ISSUE (alert content differs from AU6-IS-028 and AU6-IS-035's stated content; severity level matches AU6-IS-002). FACT; HISTORICAL. KNOWN DEFECT not considered: (a) fails (no mechanism; content).
- Severity or impact: latent (`enabled: true`). "Minor" not given: the finding concerns operator alert content.
- Owner: A11 (the alert's content); A14 (the notifier, pointer only).
- Cross-reference: STUDY P6-S069 (E-101; no allocated point).
- Depends on: none.
- Rama: not needed.

Common basis for every slippage-recorder record below: no key switches the recorder; main.py constructs it on every start where the try at main.py L3093-3101 succeeds, and it subscribes both handlers asynchronously (orders/slippage_recorder.py L113-114; lead: P6-S008, P6-S013). So the recorder's routes run at the committed configuration unless a record names another condition.

##### SH-16 — Four silent failure routes in the recorder: enrichment reads, the quote read, the trade read and the three best-effort inserts leave no trace (ISSUE with MATCH parts)
- Area and flow: STUDY 8.2, 8.6 and 8.9 (H32); `_enrich_order`, `_record_context`, `_fetch_trade`, the three inserts.
- Issue category (and categories examined): failure handling (losses with no log, count or marker); consistency (the recorder logs some failures and not others). Examined also: whether any failure reaches trading (none), threads. Not applicable: signs.
- Intended behaviour and source: AU6-IS-017 (orders/slippage_recorder.py L11-15 "SAFETY: this NEVER blocks or affects trade execution. ... every handler is additionally wrapped in try/except and every insert is best-effort (returns bool, never raises). A recording failure can only lose a log row, never a trade."); AU6-IS-024 (core/state_store.py L2555-2557 "Returns False on any error (NEVER raises) — slippage logging is best-effort and must not affect trading."); orders/slippage_recorder.py L151 ("recording must never raise") and L174 ("Priority-2: never fail / never block"); AU6-IS-018 (core/schema.sql L1043 "Append-only raw FACTS only"). Rama's history answer on whether a failed slippage write was meant to leave no trace is OPEN (Open Issues Register A03-38); no source states that a failure must leave no trace. Against the silent routes: AU6-IS-045 (docs/locked_decisions.yaml L434-435, `fail_fast_no_silent`: "Every exception must either be logged with full traceback AND raised, OR explicitly handled with documented recovery. NO bare except, NO try/except/log/continue patterns that swallow errors."). The sources conflict: the recorder's best-effort design against the project-wide rule.
- Actual code path: orders/slippage_recorder.py L283-284 (`except Exception: pass` around both enrichment reads); L173-174 (`except Exception: pass` around the quote read); L298-299 (`except Exception: return None` in `_fetch_trade`), then L188-189 (`if not t: return`, no log); L149, L175, L190 (the inserts' bool results not read); core/state_store.py L2570-2571 (`except Exception: return False`, no log). Against: L151-152 and L191-192 (WARNING for any other failure in either handler).
- Actual behaviour and effective value: a failed enrichment read gives a row with `leg` "UNKNOWN" (marked) or NULL strategy and tolerance fields (unmarked); a failed quote read gives a context row with NULL bid, ask, spreads and volume, the same as a quote with no depth (L155 "Missing bid/ask -> NULLs."); a failed or missing trade read writes no roll-up and logs nothing; a failed insert writes no row and logs nothing. None of these reaches a publisher or a trade (the MATCH parts: AU6-IS-017's "never a trade" and AU6-IS-024's "never raises" hold; core/events.py L354-365 drops anything that escapes).
- Evidence and reasoning: lead: P6-S019, P6-S026, P6-S030, P6-S091, P6-S121 (re-proved). The recorder's own WARNING handlers show that failures are meant to be logged where they are caught at handler level; the four routes catch earlier and log nothing, so a lost row cannot be told from an event that never happened.
- Result and classification: ISSUE with MATCH parts (isolation from trading MATCHES AU6-IS-017 and AU6-IS-024; the swallowing with no trace resolves the conflict with AU6-IS-045 one way, and is a failure-handling weakness the code demonstrates, inconsistent with the recorder's own logged failures, against a raw-facts layer, AU6-IS-018). FACT; INTERPRETATION (indistinguishability). KNOWN DEFECT not considered: (a) fails (no trace mechanism exists on the four routes).
- Severity or impact: not latent (committed wiring). "Minor" not given: the finding affects the integrity of the slippage records and the operator's awareness of their loss.
- Owner: A11 (the recorder's routes and its use of the results); A03 (`_best_effort_insert`, A03 Q-04).
- Cross-reference: P6 AP-17; L1-021 (A03 Q-04, A11 side); SH-17, SH-29 (item (i)).
- Depends on: none.
- Rama: not needed for the classification (his history answer is OPEN).

##### SH-17 — A broker 429 on the recorder's post-fill quote read penalizes the "order" category used by protective and exit order calls, against "can NEVER block or fail trade execution" (ISSUE, latent)
- Area and flow: STUDY 8.2 and 8.9; `_record_context`'s quote read through A04's `get_quote_raw` and the 429 translator.
- Issue category (and categories examined): intended against actual (a telemetry read that can slow order calls); consistency across components (recorder and adapter); weakness. Examined also: the limiter's refusal before the call, the context row written after a failure, threads. Not applicable: signs.
- Intended behaviour and source: AU6-IS-018 (core/schema.sql L1045-1046 "Recording is best-effort + decoupled (async event subscribers) so it can NEVER block or fail trade execution."; docs/slippage_intelligence.md L6-7 "it **can never block or fail trade execution**"); AU6-IS-017 (orders/slippage_recorder.py L11 "this NEVER blocks or affects trade execution"); AU6-IS-031 (main.py L3092 "fully decoupled; can never block trade execution."); AU6-IS-020 (core/schema.sql L1121-1122 "absence NEVER blocks recording or execution").
- Actual code path: orders/slippage_recorder.py L157-159 (the quote read on every `OrderFilled`, inside the try); broker/zerodha_adapter.py L1818 (`self._rl.acquire(_CATEGORY_MAP["get_quote"])`, the "quote" bucket), L1821-1824 (failure translated with operation "get_quote_raw"), L1825 (the "quote" attempts reset only on success), L2052-2056 (for a 429: `category = _CATEGORY_MAP.get(operation, "order")`, then backoff and `self._rl.penalize(category, delay)`); L254-269 (`_CATEGORY_MAP` has no "get_quote_raw" key, so the category is "order", the category of `place_order`, `cancel_order`, `modify_order`, `get_order_history` and `delete_gtt`).
- Actual behaviour and effective value: a 429 on the recorder's quote read penalizes and counts the "order" category, which A11's protection and exit paths use; the recorder catches the error silently (SH-16) and still writes a context row with NULL market fields. The size and effect of the freeze are A04's (part RL). The read happens on every Live fill (P6-S025); the recorder sets no limit of its own on these reads (no counter or delay in SR).
- Evidence and reasoning: lead: P6-S026, P6-S134, P6-S135 (re-proved at the adapter lines above; the 429 branch at L2052-2056). The recorder's isolation (async worker and try) stops exceptions reaching trading, but the side effect on the shared limiter passes through it.
- Result and classification: ISSUE (a stated guarantee of AU6-IS-018, AU6-IS-017 and AU6-IS-031 that the code does not keep for this route). FACT (code); INTERPRETATION (the effect on order calls rests on A04's limiter). KNOWN DEFECT: A04 RD-01's KNOWN DEFECT (provisional) for the translator's category stays A04's record, unchanged. For the recorder's own isolation: (a) holds (async dispatch and try); (b) fails: that mechanism works as intended for exceptions, and the category error is A04's mechanism, not the recorder's. Not a KNOWN DEFECT at A11's side.
- Severity or impact: latent (the case needs a broker 429 answer to the quote read, a server answer not established, P6-S137 (j)). Impact if it occurs: a delay or refusal of order calls on A11's protection and exit paths; not minor.
- Owner: A04 (the translator's category, the limiter; A04 RD-01); A11 (the recorder's post-fill read).
- Cross-reference: P6 AP-18; L1-038 (A04 RD-01, A11 side); SH-16, SH-25, SH-41.
- Depends on: none.
- Rama: not needed for the classification.

##### SH-18 — A `slippage_pct` of 0.0 is stored as NULL, and zero prices or quantities are read as absent (ISSUE)
- Area and flow: STUDY 8.2 and 8.9 (C11); `_on_order_filled`'s row.
- Issue category (and categories examined): logic and calculation (truthiness tests on numbers); intended against actual (raw facts). Examined also: the monitor's own 0.0 meaning, the roll-up's tests, NaN. Not applicable: threads.
- Intended behaviour and source: AU6-IS-018 (core/schema.sql L1043 "Append-only raw FACTS only"); AU6-IS-020 (core/schema.sql L1063 `slippage_pct REAL, -- adverse = positive (OM9 convention)`); AU6-IS-037 (core/events.py L102 `slippage_pct: float = 0.0      # positive = unfavorable (OM9)`; broker/order_monitor.py L138-142 "Positive slippage_pct = unfavorable fill ... Returns 0.0 if expected == 0 to avoid ZeroDivisionError.").
- Actual code path: orders/slippage_recorder.py L139 (`round(ev.slippage_pct, 4) if ev.slippage_pct else None`); L123-126 (`expected_price or None`, `avg_fill_price or None`, slippage only when both are truthy); L138 (`slippage_rs` kept when not `None`, so 0.0 is stored); L141 (`filled_qty or None`); broker/order_monitor.py L143-144 (`if expected == 0.0: return 0.0`).
- Actual behaviour and effective value: an exact fill (slippage 0.0) is stored with `slippage_rs` 0.0 and `slippage_pct` NULL in the same row, so a zero-slippage fill and a missing figure look the same in `slippage_pct`, and averages over that column leave out exact fills (SQL AVG skips NULL; INTERPRETATION). The monitor's 0.0 already merges "exact" with "expected unknown" (L143-144); the recorder's NULL keeps that merge in the other direction. A NaN `slippage_pct` is truthy and would be written (P6-S129).
- Evidence and reasoning: lead: P6-S024, P6-S127, P6-S129 (re-proved).
- Result and classification: ISSUE (a raw fact, a zero slippage, is lost, against AU6-IS-018; the two slippage columns of one row disagree). FACT; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (no mechanism distinguishes 0.0 from missing).
- Severity or impact: not latent (every exact fill at the committed wiring). "Minor" not given: the slippage records are the stated input to tolerance calibration (docs/slippage_intelligence.md L57-68, AU6-IS-043), a control input.
- Owner: A11 (the recorder); A04 (the monitor's 0.0 convention, pointer only).
- Cross-reference: P6 AP-19; SH-21.
- Depends on: none.
- Rama: not needed.

##### SH-19 — Column meanings: `market_execution_context.ltp` holds the fill price, `captured_at` is the insert time, `recent_range_pct` and `exchange_timestamp` are never written, and `leg` takes values the schema comment does not list (ISSUE)
- Area and flow: STUDY 8.2 and 8.6; `_record_context` and `_on_order_filled`'s rows.
- Issue category (and categories examined): intended against actual (what each column holds); names (the column name `ltp`); consistency (schema comments against writes). Examined also: time sources, the quote fields read. Not applicable: concurrency.
- Intended behaviour and source: AU6-IS-020 (core/schema.sql L1121-1122 "TABLE 33: market_execution_context — ... Bid/ask/spread at execution"; L1130 `ltp REAL`; L1129 `captured_at TEXT`; L1138 `recent_range_pct REAL`; L1071 `exchange_timestamp TEXT` in TABLE 31; L1057 `leg TEXT NOT NULL, -- ENTRY / SL / TGT`); orders/slippage_recorder.py L6 ("market_execution_context-- best-effort bid/ask/spread at fill (Priority-2)"); against AU6-IS-032 (orders/slippage_recorder.py L30-32: "an unresolved leg still has to write something. It must not be "ENTRY": that silently relabels SL/TGT/EOD fills as entries") and AU6-IS-034 (tests/unit/test_slippage_recorder.py L203-210, an unresolvable order's leg is "UNKNOWN").
- Actual code path: orders/slippage_recorder.py L150 (`self._record_context(trade_id, order_id, ev.symbol, leg, actual)`: the fill price passed as `ltp`); L171-172 (the quote's `last_price` used only when `ltp is None`); L177 (`"captured_at": now_ist().isoformat()` at insert time, after any limiter wait); L175-182 (no `recent_range_pct`); L127-148 (no `exchange_timestamp`; `leg` from the orders row or "UNKNOWN", L133); core/state_store.py L2548-2552 (`_MEC_COLS` lists `recent_range_pct`); orders/order_placer.py L410-411 (`_LEG_EOD = "EOD"` among OP's valid legs, so an orders row can carry "EOD").
- Actual behaviour and effective value: `ltp` is the order's average fill price whenever the event carried one, not a market last price; `captured_at` is the recorder worker's insert time; `recent_range_pct` and `exchange_timestamp` are NULL in every row; `leg` can be "EOD" or "UNKNOWN" besides the three values the schema comment lists. A15's dashboard code records the never-written `exchange_timestamp` too (ops_dashboard/backend/readers/db_reader.py L1840-1844, a HISTORICAL legacy text).
- Evidence and reasoning: lead: P6-S022, P6-S025, P6-S027, P6-S028 (re-proved). For `leg`, the recorder's own comment and test state the "UNKNOWN" choice deliberately, so the schema comment is the stale source there (named, not counted separately).
- Result and classification: ISSUE (the named column `ltp` and the "at execution" capture do not hold what their names and comments state; two columns are never written; the `leg` comment is stale against AU6-IS-032). FACT; INTERPRETATION (`captured_at` after a limiter wait). KNOWN DEFECT not considered: (a) fails (no mechanism writes a market LTP when a fill price exists, or the two unwritten columns).
- Severity or impact: not latent. "Minor" not given: the context rows are the stated input to the spread-against-slippage analysis (docs/slippage_intelligence.md L46-50, AU6-IS-043), and a reader taking `ltp` as a market price would mis-measure.
- Owner: A11 (the recorder's writes); A03 (the schema comments).
- Cross-reference: P6 AP-20; SH-25 (no reader of the table).
- Depends on: none.
- Rama: not needed.

##### SH-20 — The enrichment docstring says "all None on any miss" while a failure of the second read keeps the first read's values (ISSUE, minor, with MATCH part)
- Area and flow: STUDY 8.2; `_enrich_order`.
- Issue category (and categories examined): consistency (docstring against code); failure handling (partial results). Examined also: the key (broker id), the event's trade id precedence. Not applicable: calculation.
- Intended behaviour and source: AU6-IS-019 (orders/slippage_recorder.py L248-250 "(leg, order_type, qty_requested, placed_at, trade_id, signal_id, strategy, tolerance_fraction_used, tolerance_source) from orders + trades; all None on any miss — never raises."; L252-257 "the lookup MUST key on ev.broker_order_id ... orders.trade_id is NOT NULL, so a hit always yields the parent trade").
- Actual code path: orders/slippage_recorder.py L263-284: one try around both reads; the orders row's values are assigned at L270-273 before the trades read at L275-277; `except Exception: pass` at L283-284; the event's trade id wins over the orders row's (L272-273).
- Actual behaviour and effective value: a failure of the trades read leaves `leg`, `order_type`, `qty_requested`, `placed_at` and the trade id filled and the strategy and tolerance fields `None`; a miss of the orders row with the monitor's empty `ev.trade_id` leaves everything `None` and skips the trades read. "Never raises" holds (the MATCH part).
- Evidence and reasoning: lead: P6-S019, P6-S020 (re-proved).
- Result and classification: ISSUE (the "all None on any miss" clause does not describe the partial case). FACT; INTERPRETATION. KNOWN DEFECT not considered: (a) fails (no mechanism; the docstring's clause).
- Severity or impact: minor, basis: the partial result keeps more correct data than the docstring promises; no order, exit, close, stored trading status, capital figure, alert, detection, recovery step or audit-trail field changes, and the row's NULL strategy fields are the same as on a full miss.
- Owner: A11.
- Cross-reference: P6 AP-21; SH-16.
- Depends on: none.
- Rama: not needed.

##### SH-21 — Fill figures substituted by the monitor reach the recorder unmarked and are stored as raw facts (ISSUE, latent)
- Area and flow: STUDY 8.2, 8.6 (G28); the monitor's `OrderFilled` on COMPLETE; the recorder's row; the roll-up through the trades row.
- Issue category (and categories examined): intended against actual (substituted values recorded as facts); consistency across components (monitor and recorder). Examined also: the resulting slippage figures, `is_partial`. Not applicable: threads.
- Intended behaviour and source: AU6-IS-018 (core/schema.sql L1043 "Append-only raw FACTS only"); AU6-IS-020 (L1061 `actual_price REAL, -- avg fill price`; L1065 `filled_qty`); AU6-IS-045 (docs/locked_decisions.yaml L429-430, `broker_is_truth`: "The broker is the source of truth for orders, positions, and capital."); A04 MO-05's own intent sources (`broker_is_truth`, `fail_fast_no_silent`, as that record cites them; unchanged).
- Actual code path: broker/order_monitor.py L989-990 (`final_qty = filled_qty if filled_qty > 0 else entry.qty`; `final_price = avg_price if avg_price > 0 else entry.expected_price`), L996 (slippage from the substituted price), L1006-1007 (published); core/events.py L93-107 (no field marks a substitution); orders/slippage_recorder.py L123-126, L139-142 (the recorder takes the figures as given).
- Actual behaviour and effective value: when the broker's price was 0, `actual_price` equals `intended_price`, `slippage_rs` is 0.0 and `slippage_pct` NULL (SH-18); when the expected price was also 0.0, both prices and `slippage_rs` are NULL; when the broker's quantity was 0, `filled_qty` is the tracked quantity and `is_partial` is 0 unless that is below `orders.qty_requested`. The roll-up inherits the same figures through the trades row (orders/order_placer.py L2340, P6-S039 as checked). The recorder cannot tell a substituted figure from a real one.
- Evidence and reasoning: lead: P6-S038, P6-S039, P6-S096 item (7) (re-proved at the monitor and event lines above).
- Result and classification: ISSUE (A11 side: substituted values enter the raw-facts layer unmarked, against AU6-IS-018 and AU6-IS-045). FACT; INTERPRETATION. KNOWN DEFECT not considered at A11's side: (a) fails (the recorder has no mechanism to detect a substitution); A04 MO-05's classification is unchanged.
- Severity or impact: latent (the case needs a COMPLETE answer from the broker with a zero quantity or price, a server answer not established, P6-S137 (h)). "Minor" not given: record integrity.
- Owner: A04 (the monitor's substitution, A04 MO-05); A11 (the recorder as consumer); A10 (the exit-fill consumer, AU4's side of L1-048).
- Cross-reference: P6 AP-22; L1-048 (A04 MO-05; also AU4); SH-18, SH-23.
- Depends on: none.
- Rama: not needed for the classification.

STATUS: IN PROGRESS (records SH-01 to SH-21 written; continues at SH-22)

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

All legacy intent sources are HISTORICAL (BRIEF_AUDIT_COMMON section 5). Paths are in the legacy clone at 970aabf;
"spec" is docs/web_claude/01_module_instructions/module_39_shadow_tracker_full_spec.txt.

| ID | Source (file:lines, key or record) | Quoted words (exact) |
|---|---|---|
| AU6-IS-001 | orders/shadow_tracker.py L34 and L116 (module and class docstrings) | "SH13 -- enabled=False: all public methods are no-ops." / "enabled -- bool (default True); False = all no-ops" |
| AU6-IS-002 | config/system_config.yaml L492-506 (comment on the `shadow_tracker` section) | "DISABLED 25-Jul-2026 — CONFIG ONLY, the component is deliberately LEFT INTACT." (L493); "this is a switch, not a removal" (L494-495); "because the EOD close falls back to entry_price when _last_price was never tick-populated" (L500-501); "RE-ENABLE ONLY once ticks actually flow; nothing else is required." (L503); "SH13: false = all handlers no-ops; table stays empty" (L504); "SH4: total innings (1 real + up to 2 simulated)" (L505); "SH7: send Telegram INFO on each inning close" (L506) |
| AU6-IS-003 | spec L248-254 (SH13) | "All public methods become no-ops when enabled=False: _on_position_closed: early return / on_tick: early return / EOD handler: early return / innings table still exists, just stays empty. This allows runtime disable without stopping trading." |
| AU6-IS-004 | spec L44 (SH1) and core/schema.sql L755 | spec: "exit_reason: Optional[str]    # "SL" \| "TGT" \| "EOD" \| "OPEN""; schema: "exit_reason     TEXT,                -- SL \| TGT \| EOD \| OPEN; null until closed" |
| AU6-IS-005 | core/schema.sql L734-738 (TABLE 16 banner) | "Innings 2 and 3 are simulated (is_real=0)"; "UNIQUE(trade_id, inning_number): each trade can have at most 3 innings." |
| AU6-IS-006 | spec L228 (SH11); orders/shadow_tracker.py L114 | spec: "max_innings: 3           # int 1-5, validated"; ST: "max_innings     -- int 1–5 (default 3)" |
| AU6-IS-007 | spec L138-157 (SH7) and L256-262 (SH14) | SH7: "_close_inning(inning, exit_price, exit_reason): Under RLock: 1. Compute pnl ... 2. Update innings table via update_inning_close(...) 3. Remove from _active_innings"; SH14: "tick callback fires on live_feed consumer thread. PositionClosed handler fires on event bus thread. EOD handler fires on event bus thread. All acquire same RLock." |
| AU6-IS-008 | orders/shadow_tracker.py L261 (comment in `on_tick`) | "# Process hits outside lock to avoid holding lock during DB writes" |
| AU6-IS-009 | orders/shadow_tracker.py L555-559 (H-13 comment) and L573-575 (log text) | "H-13: on DB failure we do NOT pop and we do NOT cascade. The inning stays in _active_innings so a later tick (or the reconciler) can pick it up and try again."; "SHADOW_INNING_CLOSE_DB_FAILED: leaving inning in active set for reconciler recovery." |
| AU6-IS-010 | orders/shadow_tracker.py L419-420 and L452-454 (FIX-023) | "FIX-023: Belt-and-braces clear of _active_innings after closing all innings. Prevents zombie accumulation if individual _close_inning fails."; "If any _close_inning failed (DB error), it wouldn't have popped from _active_innings. Clear explicitly to prevent zombie accumulation." |
| AU6-IS-011 | spec L159-170 (SH8) | "Determine current_ltp: if live_feed has last tick for symbol: use it else: use inning.entry_price (fallback, log WARNING) ... No new innings started after EOD." |
| AU6-IS-012 | orders/shadow_tracker.py L158-171 (BL-13 comments) | "Set to True when EodSquareoffComplete fires; no new innings after EOD." (L158); "BL-13: _eod_fired_date holds the YYYY-MM-DD string of the day the bool was set." (L159-160); "Mark-before-fire ordering is enforced upstream in eod_squareoff.py: the log row is inserted BEFORE EodSquareoffComplete is published, so a restart that sees the row is guaranteed to have missed the event." (L169-171) |
| AU6-IS-013 | orders/shadow_tracker.py L246-247 and L778-786 (Audit #20); data/live_feed.py L279-282 | ST: "Audit #20: SL simulation uses the fill-side of the book when depth is available. A LONG position exits on the bid (where we'd sell); SHORT exits on the ask (where we'd cover). Using LTP over-optimistically delays simulated stops. When bid/ask are 0.0 (unavailable) we fall back to LTP -- preserves prior behaviour." (L778-782) |
| AU6-IS-014 | spec L87-96 (SH4); orders/shadow_tracker.py L17-22 (SH2, SH4) and L821-822 | spec: "Apply strategy.sl_method to new entry_price -> new sl_price ... (Same derivation rules as signal_processor._derive_prices and _derive_target, already implemented.)"; ST: "Optional strategies dict for SL/TGT derivation in innings 2+." (L18-19); "derive new SL/TGT from strategy params (or fallback to effective-pct from trade record)." (L21-22); "Mirrors signal_processor._derive_prices and _derive_target logic." (L821) |
| AU6-IS-015 | orders/shadow_tracker.py L113 and L660 | "strategies      -- optional dict[str, StrategySchema] for SL/TGT derivation"; "Primary path: look up StrategySchema from self._strategies dict by name" |
| AU6-IS-016 | config/expected_managers.yaml L205-211 (effect-telemetry registry entry) | quoted at SH record for AP-15 |
| AU6-IS-017 | orders/slippage_recorder.py L11-15 and L111-112 | quoted at the records for AP-17 and AP-27 |
| AU6-IS-018 | core/schema.sql L1042-1046; docs/slippage_intelligence.md L3-7 | schema: "Append-only raw FACTS only — all analytics ... are computed ON-DEMAND in reports ... Recording is best-effort + decoupled (async event subscribers) so it can NEVER block or fail trade execution."; doc: "Recording is fully decoupled (async event subscribers) and best-effort — it **can never block or fail trade execution**." |
| AU6-IS-019 | orders/slippage_recorder.py L248-260 (`_enrich_order` docstring) | quoted at the record for AP-21 |
| AU6-IS-020 | core/schema.sql TABLES 31-33 column comments (L1049-1140) | quoted at each record that relies on them |
| AU6-IS-021 | docs/slippage_intelligence.md L18-24 | "rr_damage_pct = (entry_adverse + sl_adverse − tgt_favourable) / planned_sl_distance × 100"; "SL is fixed at the signal level (TGT recalcs from fill, FIX-013), so entry slippage directly inflates risk." |
| AU6-IS-022 | config/system_config.yaml L695 and L710-711 | "Price-band keys MUST match a label in `slippage_bands` (below)."; "Price bands for the slippage-intelligence layer (trade_slippage_log.price_band, v31). Grouping labels only; re-band freely" |
| AU6-IS-023 | core/schema.sql L12 and L17-18 (file header conventions) | "All TEXT timestamps are ISO-8601 IST (e.g., "2026-04-14T09:30:00+05:30")"; "All FK relationships are explicit even though SQLite does not enforce them by default" |
| AU6-IS-024 | core/state_store.py L2555-2558 (`_best_effort_insert` docstring) | "Returns False on any error (NEVER raises) — slippage logging is best-effort and must not affect trading." |

STATUS: IN PROGRESS (further sources added as records are written)

## 10. Records depending on P7-S129, P7-S130 or P7-S132

STATUS: IN PROGRESS

## 11. Records observations (not counted)

STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude

STATUS: IN PROGRESS
