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

Code read at 970aabf (static, `cat -n`, `sed -n` or `git grep` with the four D-07 exclusions): orders/slippage_recorder.py L1-299 in full; orders/shadow_tracker.py L1-896 in full; the call sites and contracts listed at each record (main.py, core/events.py, core/state_store.py, core/schema.sql, config/system.yaml, config/loader.py, broker/order_monitor.py, broker/zerodha_adapter.py, data/live_feed.py, orders/order_placer.py, orders/eod_squareoff.py, orders/signal_processor.py, config/expected_managers.yaml, core/effect_telemetry.py, scripts/reconstruct_excursions.py, the tests named at each record). (IN PROGRESS: completed list and searches below.)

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
