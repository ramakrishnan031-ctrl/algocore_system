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
