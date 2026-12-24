# N2: alert call sites in the other topics (read in full at 970aabf; 24-Dec-2026)

Row format: file | line | owner topic | entry point | severity | cause | data passed | on failure | repeat limit

## main.py (A01; callbacks also A13)
main.py|264-285|A01|own urllib POST (no alerts/ code)|none|holiday or weekend start|fixed text with reason, date, next day|silent (every exception passed)|marker file logs/.holiday_notified_<date>, written also when the send failed or was skipped (L2133-2149); ignores telegram.enabled and paper setting; reads TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_PRIMARY
main.py|331-357|A01 (startup check of A02/A07)|TelegramNotifier.from_env + send(write_sentinel=False) + write_critical_sentinel|CRITICAL|boot abort: invalid strategy YAML|names of files and reasons|each wrapped, ERROR log|once per start; sentinel_dir is the literal data_store
main.py|674|A13/A01|notifier.send|CRITICAL|critical-failure callback (after soft_kill)|source, reason|ERROR log|none here; soft_kill itself sends too (second alert for one cause)
main.py|704|A12/A13|notifier.send|WARNING|15:15 circuit breaker|fixed text|ERROR log|once a day by its caller
main.py|744|A13|notifier.send|CRITICAL|3 API failures, HARD_KILL|reason|ERROR log|none here
main.py|782|A09/A13|notifier.send|CRITICAL|daily loss limit; sent BEFORE fire_now and soft_kill|fixed text (says ALL positions)|ERROR log; the close goes on after send returns (up to the 8 s deadline + sentinel fsync + e-mail fallback)|none here
main.py|832|A12/A13|notifier.send|CRITICAL|orphan order (after soft_kill)|order id, reason|ERROR log|none here
main.py|920|A12|notifier.send|WARNING|14:45 pre-alert of open positions|symbol, direction, qty, price per position|ERROR log|once a day (thread ends); literal 14:45 in the code; skipped with INFO log when no open trade
main.py|1024|A09|notifier.send|INFO|09:15 margin re-sync differs by > 1 rupee|old, new, delta|WARNING log|once a day
main.py|1434,1459|A12|send_alert_recorded|CRITICAL|EOD identity conflict / unprotected delivery keeps the service up|symbol, trade id, status, strategy, product|recorded in alert_delivery log line|once per (trade, pipeline) and process
main.py|1513|A01|notifier.send|INFO|clean end-of-day shutdown|time|passed silently|once
main.py|1545|A12|send_alert_recorded|WARNING|EOD shutdown deferred|count|recorded|once per process
main.py|1797|A01|notifier.send|INFO|System Stopping|version, time|ERROR log|once
main.py|2668|A02|notifier.send|WARN|config hash changed since last session|file names|ERROR log|once per start
main.py|3270|A15|notifier.send|CRITICAL|evidence recorder not built|error|passed silently|once per start
main.py|3343-3380|A12/A14|MisSquareoffNotifier + two lambdas + critical_sink|INFO if SELF_TEST in the subject else CRITICAL|self-test, pre-pass, MIS CRITICALs|state, detail|see N1 (MSN)|see N1
main.py|4039|A06/A01|write_critical_sentinel (default folder)|(CRITICAL e-mail)|webhook not reachable at boot, degraded|url, detail|ERROR log|once per start; no Telegram
main.py|4191|A01|notifier.send|INFO|System Active|account id, capital, market state, time|ERROR log|once per start
main.py|1586|A13|none (log only)|-|KillSwitchActivated event|-|-|no alert is attached to the event; BK-07 of A13
## capital/
capital/kill_switch.py|637|A13|notifier.send|WARNING if the reason is one of 2 scheduled literals else CRITICAL|SOFT_KILL activated|reason, text|ERROR log|only on a state change (idempotent)
capital/kill_switch.py|917|A04/A13|notifier.send|CRITICAL|broker refuses the VM address (IP allow-list)|public IP (HTTP probe to 2 services, 5 s each), raw broker error 160 chars|ERROR log|1 per hour (monotonic), stamped BEFORE the send; with no notifier: stamp + CRITICAL log
capital/kill_switch.py|1412|A13|notifier.send|CRITICAL|unknown product in the flatten|product, symbol, qty, trade, site|ERROR log|none (each flatten attempt)
capital/kill_switch.py|1460|A13|notifier.send|CRITICAL|cover order not closed by HARD_KILL|sentinel word, detail|ERROR log|none
capital/kill_switch.py|1508|A13|send_alert_recorded|CRITICAL|exit still failed after the retry limit|symbol, side, qty, trade|recorded|1 per trade per _EXIT_ALERT_DEDUP_SEC, stamped before the send ("Phase 5's")
capital/kill_switch.py|690-754|A13|none|-|HARD_KILL activated|-|-|no alert of its own (A13 KW-S034, BK-07)
capital/strategy_governor.py|175|A09|notifier.send|WARNING|strategy paused after a daily loss|loss, multiple, average, cutoff text|ERROR log|once per pause; HISTORICAL comment: a missing severity lost this alert until 24-Jun
capital/drift_handler.py|195-260|A09|none (via kill switch)|-|capital drift tiers|-|-|SOFT_KILL sends, HARD_KILL does not
## broker/, data/, core/
broker/token_monitor.py|203|A04|notifier.send|CRITICAL|token expired or invalid|raw error text|ERROR log|once per episode (latch); then on_expiry -> soft_kill sends a second CRITICAL
data/live_feed.py|398|A05|notifier.send|WARNING|each websocket reconnect attempt|attempt, total, gap|passed silently|none: one message per attempt
data/live_feed.py|458|A05|notifier.send|WARNING|max reconnects outside market hours|fixed text|passed silently|per event
data/live_feed.py|494|A05|send_alert_recorded|ERROR (comment and docstring say CRITICAL)|max reconnects in market hours|counts|recorded|per event; before it _on_critical_failure (CRITICAL + soft_kill) and soft_kill again
core/effect_telemetry.py|212|A15|notifier.send_critical|CRITICAL (title "CRITICAL Alert")|composition check failed in live|one line|ERROR log|once per start
core/evidence_contract.py|354|A15|notifier.send via critical_sink|CRITICAL|first evidence failure of the day|state, detail|swallowed by the recorder|first of the day, rest counted (_FailureLedger)
core/state_store.py|345|A03|write_critical_sentinel(sentinel_dir = DB folder)|(CRITICAL e-mail)|schema migration refused|versions, flags|ERROR log, raise stands|per refusal
## orders/ and signals/
orders/breakeven_manager.py|365|A11|notifier.send|WARNING|breakeven modify failed after retries|symbol, trade, milestone, SL, error|ERROR log|per milestone failure; no [mode] tag in the title
orders/cnc_gtt_monitor.py|747 (_alert; 13 places: 310, 332, 353, 428, 443, 536, 610, 618, 641, 647, 662, 727)|A11|notifier.send|WARNING or CRITICAL|GTT ladder outcomes|symbol, trade, gtt id, qty|ERROR log|310 once per gtt_id and process; 428 once a day; 332, 443, 536 each cycle
orders/eod_squareoff.py|682,703|A12/A15|notifier.send|INFO|daily summary|trades, P&L, symbols|not caught here (caller?)|once a day
orders/eod_squareoff.py|1802,1866|A12|notifier.send|CRITICAL|EOD recovery failed / EOD missed with open positions|date, error / symbols|ERROR log|once per start
orders/mis_autosquareoff.py|1309-1324|A12|critical_sink (MSN) + notifier.send(message=...)|CRITICAL|critical MIS states|state, detail|ERROR log each|second call always raises TypeError (message=, no body, no source_module): A12 AM-02
orders/order_placer.py|750|A10|notifier.send|WARNING|unknown-sector share too high|counts|passed silently|once per session
orders/order_placer.py|1174|A10|notifier.send|WARNING|slippage guard|side, reason, prices|ERROR log|per order
orders/order_placer.py|1756|A10|notifier.send|INFO|order placed|direction, prices, qty|ERROR log|per order
orders/order_placer.py|1906|A10|notifier.send without severity|(TypeError)|partial fill then terminated|symbol, qty, price|ERROR log every time|A10 AL-04
orders/order_placer.py|1978|A10|notifier.send|WARNING|broker refused the entry after placement|status, trade, reason 200 chars|ERROR log|per order
orders/order_placer.py|2416|A11|notifier.send|INFO|TGT_HIT or SL_HIT exit (EOD exits left to the summary)|symbol, price, P&L|ERROR log|per exit
orders/order_placer.py|4010|A10/A11|send_alert_recorded|CRITICAL|emergency exit after a failed stop|trade, side, qty, price, reason|recorded|per event
orders/order_placer.py|4110,4136|A10|notifier.send|WARNING|low liquidity (spread, depth)|numbers|passed silently|per order
orders/order_placer.py|4372|A10|notifier.send|CRITICAL if the stop is wrong else WARNING|SL/TGT after-check mismatch|trade, detail|ERROR log|per fill
orders/order_placer.py|4427|A10|notifier.send|WARNING|placement failed (unless suppress_alert)|status, reason 200 chars|ERROR log|per order; sent before the cancellation of live orders
orders/order_reconciler.py|525|A12|notifier.send|WARNING|stale orders swept|count|ERROR log|per sweep
orders/order_reconciler.py|801|A12|notifier.send|WARNING|CNC position without local trade at start|symbol, qty|ERROR log|per position and start
orders/order_reconciler.py|1441,1454|A12|notifier.send|INFO own leg / CRITICAL outside close|close found by CHECK1|leg, trade, prices, P&L, evidence|ERROR log|per close
orders/order_reconciler.py|1581|A12|notifier.send|WARNING|stuck EXITING set back to OPEN|symbol, trade, qty|ERROR log|per event
orders/order_reconciler.py|1855|A12|notifier.send|WARNING|naked untracked position|symbol, qty, price|ERROR log|once per symbol and day
orders/order_reconciler.py|1968|A12|notifier.send|CRITICAL|system over-sell flattened|text|ERROR log|once per symbol and process
orders/order_reconciler.py|2161|A12|notifier.send|CRITICAL|cover position not flattened|text|ERROR log|comment: re-fires unbounded for a PENDING trade
orders/order_reconciler.py|2513|A12|notifier.send|WARNING|partial close|trade, qty|ERROR log|per event
orders/order_reconciler.py|2931|A12|notifier.send|CRITICAL|naked position (stop missing at the broker)|SL order, trade, exit result|ERROR log|none: bypass_backoff=True, every cycle
orders/order_reconciler.py|3131|A12|notifier.send|CRITICAL|emergency exit refused, no retry|symbol, trade, verdict, broker text|ERROR log|once per trade and process
orders/order_reconciler.py|3597|A12|notifier.send|WARNING or CRITICAL|duplicate exit leg cancelled|text|ERROR log|per event
orders/order_reconciler.py|3924|A12/A09|notifier.send(context=...)|CRITICAL|capital drift|broker net, expected, delta...|ERROR log|1 per capital_drift_alert_interval_sec (default 1800 s), counted in polls; stamped before the send
orders/order_reconciler.py|4545,4609|A12|notifier.send|CRITICAL / WARNING|recovery ambiguous / adopted|trade, symbol, qty, price|ERROR log|4545 no limit seen (check the caller); 4609 one transition
orders/order_reconciler.py|538-589|A12|(limiter)|-|backoff 1st now, 2nd after 8 polls, 3rd after 32, then every 120|-|-|used by CHECK5 POSITION_GREW (no notifier.send there?) and CHECK9 (bypassed)
orders/shadow_tracker.py|737|A11|notifier.send|INFO|shadow inning ended|price, P&L|ERROR log|per inning
orders/sl_breach_monitor.py|185|A11|notifier.send|ERROR|stop missing and price beyond it: emergency exit|LTP, SL, qty, side; sent BEFORE place_order|ERROR log|once per trade and process
orders/structure_exit_manager.py|333|A11|notifier.send|WARNING|structure break exit|trade, prices|passed silently|per exit
orders/tgt_retry_manager.py|389 (_notify; 151 INFO, 204 CRITICAL, 336 INFO, 366 WARNING)|A11|notifier.send|INFO/WARNING/CRITICAL|crash loop, recovery, placed, gave up|text|ERROR log|crash alert at most once per crash_realert_interval_sec
signals/signal_processor.py|545|A06/A10|notifier.send|INFO|intraday signal accepted|strategy, score, prices, qty; "SIP: NO", "Priority rank: #1 of 1", "Smart TGT: enabled | Timeout: 10 min" are fixed text|ERROR log|per signal
signals/signal_processor.py|1227|A06|notifier.send_warning (method does not exist)|-|signal expired|symbol, age|passed silently: never sent|limiter 60 s
