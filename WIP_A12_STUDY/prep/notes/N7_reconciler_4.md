# N7 order_reconciler.py 3693-4621 at 970aabf (PREPARATION NOTES, not a record)
## G3 _g3_capital_drift 3693-3988 (boundary A08/A09 fund manager; A12 reconciliation side)
- Two checks: CHECK 1 expected_broker_net = snapshot.total - held - daily_realized_pnl vs margins.net; CHECK 2 held_today (held minus carry) vs margins.used (debug log only, no alert: "owed: measure a T+1 carry").
- Docstring records 20-Aug-2026 measurements (4 false CRITICAL alarms decomposed exactly) = HISTORICAL claim in code comment, no surviving log here (label HISTORICAL / code-comment claim).
- Known residuals (a) flat leverage 5.0 vs per-instrument MIS margin (INFERRED in comment), (b) 5% reserve buffer, (c) mid-session restart carry 0.0.
- Skipped when adapter lacks produces_broker_equivalent_margins (paper) -> live-only project: live path runs.
- get_margins: Timeout -> skip; Auth -> counter; other exceptions propagate (caller?).
- FIX-189: net==0.0 outside market hours skip (window _MARGIN_RELIABLE_OPEN/_CLOSE: VERIFY values).
- Tolerance: base capital_drift_tolerance; in-hours max(base, |expected|*capital_drift_tolerance_pct) (FIX-190 band kept); + human_order_margin_tolerance if any human order symbol today.
- Alert throttled (capital_drift_alert_interval_sec default 30 min); publish CapitalDriftDetected(source order_reconciler, expected, actual, delta) - NOT escalating per drift_handler _ESCALATING_SOURCES (comment; VERIFY drift_handler). Notifier send uses body= (correct signature) — contrast MIS _emit message=.
- reconciliation_log row only on new episode or alert; tier UNRECOVERABLE.
## CHECK7 _check7_capital_accounting_drift 3990-4074
- fm live reservations vs store.sum_fm_ledger_margin_delta(rid); |delta|>capital_drift_tolerance -> CapitalDriftDetected source fund_manager_self_check (escalating source per comment -> kill ladder: VERIFY A08/A13); one action per rid, tier UNRECOVERABLE. Orphan direction deferred "Phase E". Runs every cycle, no throttle (LEAD: repeated escalation events each 15 s cycle while drift persists? VERIFY drift_handler dedupe).
## CHECK8 _check8_co_sl_drift 4078-4156
- smart_tgt_state current_sl vs broker CO trigger (open orders); 1 paise tolerance; CRITICAL log CO_SL_DRIFT_DETECTED, alert only (alert_watcher relays); no modify. Broker errors propagate (get_open_orders) to caller's policy. Boundary A11 (SmartTgt).
## In-flight recovery prepass _recover_in_flight_entries 4158-4621 (boundary A10; A12 only for interaction)
- Feeds: order_placer timeout queue + store.get_orphaned_pending_trades (crash). One get_all_orders; unreachable -> defer all.
- correlate_entry_by_tag: AMBIGUOUS -> CRITICAL alert, no adopt/release; ABSENT -> poll budget _RECOVERY_ABSENCE_POLL_BUDGET then fail_recovery_trade + release_adopted_reservation; MATCH terminal filled>0 -> adopt (atomic adopt_recovery_trade_to_open, commit_adopted_entry, backfill ENTRY row LIMIT/COMPLETE, mark_needs_tgt_retry, WARNING alert) or under HARD_KILL (ks.is_active("exit")) -> mark EXITING + _emergency_market_close (MARKET, no market_protection; leg EOD) finalized later by stuck-EXITING -> CHECK1; terminal zero fill -> FAILED + release; resting -> restore reserve, defer.
- CONTRAST (LEAD for AUDIT): this path says "never FAILED/release on a blind poll"; CHECK6 FIX-B (2146-2240) marks PENDING_FILL trades FAILED + releases after 3 cycles absent from OPEN orders without checking COMPLETE status or position. Two policies for the same situation (entry not visible as open).
- Product from broker order, default "MIS". Entry time proxy = trade.created_at.
