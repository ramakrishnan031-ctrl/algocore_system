# N3 integration tests (27-Dec-2026)
R = real code path; S = simulated broker/adapter; M = mock
## test_alerts_pipeline (211; 4 tests; unittest): R notifier, sentinel files, watcher run_once; M requests.post, _send_email, cfg MagicMock. T1 L74 one .flag then .delivered; T2 L102 Telegram 500 -> success False, sentinel, delivered; T3 L129 no second mail; T4 L151 json content (title, body, module, ctx). Own runner run_all_tests L173.
 - the call of _send_email mock is not asserted in T1/T2 (no assert mock_smtp called): delivered = renamed file only.
## test_emergency_exit_chain (224; 1 test): R OrderPlacer._emergency_market_exit, OrderManager, protocols, StateStore, CostCalculator with real broker_costs.yaml, bus; S _RecordingAdapter (own place/cancel/positions/quote), _RecordingFundManager; M monitor. Asserts order cancels before flatten L182-187; LIMIT marketable L192-195 (expected value from the same production function); CLOSED, release_used once, costs>0, PositionClosed L207-213; stale retry places nothing L221.
 - position long, signed; says paper adapter strips sign (H-12). fill for the full 10; no partial fill of the exit.
## test_hard_kill_flatten_chain (166; 1): R KillSwitch._exit_all_trades_indestructible + store; S adapter with timeouts/partial; clock and sleep patched. cancels first L141; qty [100, 40] L147; CNC spared (contract changed 02-Aug-2026, Q4) L160-166. Docstring items 3,5,6 stale (describe the old contract; header L11-17 vs L151-166).
## test_fix190_incident_replay (104; 3): R LimitTripleProtocol.place_exits, determine_close_direction; S _Adapter. L77-79 clamp <= 503.35; L92-95 partial result; L101-104 direction.
## test_end_to_end_smoke (799; 10 tests)
 - S1 L126 webhook->PROCESSED: `_build_market_data` patched with rich data L135,169 (screener's own data building not exercised); real screener scoring, sizer, risk, reserve, paper adapter. L158 exact PROCESSED. L162 trade row >= 1.
 - S2 L192: accepts step error/age/skipped/any score; docstring: None data -> TypeError -> STEP_ERROR (documents behaviour).
 - S3 L266 exact REJECTED_OPEN_POSITIONS (comment: accepted nine statuses before 18-Jul-2026; HISTORICAL).
 - S4 L326 DUPLICATE or IN_PROCESS. S5 L363 soft kill -> 403. 
 - S6 L390 EOD fire_now: paper get_positions [] -> no position; asserts only not None, 0 failures: no exit, no cancel exercised.
 - S7 L489, L509 reconciler: OPEN trade absent at the broker -> CLOSED_MANUAL, log row. broker_orders_fn None.
 - PhaseA L700 LONG, L752 SHORT: reserve, place, OrderFilled published by the test for ENTRY and TGT; R placer, manager, FM, costs; asserts used 200 -> 0, gross, realized pnl > 0, one PositionClosed.
## test_full_signal_flow (633; 7 tests)
 - L260 signal_to_close: the signal row is inserted as PROCESSED by the test (L126) and asserted PROCESSED (L269); class text "Webhook POST -> signal processed -> screener passes" not driven. rest as PhaseA + charges > 0.
 - L296 orphans; L313 no OPEN; **L322 daily_report_generates: whole body in try/except Exception: pass (L326-339): AssertionError is an Exception, so it cannot fail once the lifecycle is done.**
 - L385 exact OPEN_POSITIONS, no trade, capital unchanged. 
 - L457 broker rejection: exception swallowed L496; `if trades:` L503; reserved 0, used 0 asserted.
 - L531 SL hit: gross -20, SL_HIT, charges>0, released.
 - HISTORICAL L13-18: scenario 2 advertised as daily loss, never ran it, until 18-Jul-2026; class docstring line L343 still says "(daily loss limit)".
## test_hardening_scenarios (328; 5 tests)
 - L86 sector fold-in: real FM, store, `_effective_sector_margin`. L111 approve pass/reject SECTOR_EXPOSURE; test sets `_sector_cap_mode="enforce"` itself (L120): production default observe/log-only (comment L118): shows the enforce branch only.
 - L183 gate resume with shadow inning -> REJECTED_SHADOW_INNING_ACTIVE; tracker state inserted by hand; shadow_tracker is an A18-owned module? (name only; not examined).
 - L238 QUEUE_FULL retry recovery with real receiver, own queue of size 1.
 - L301 /health 401 is "reachable": authenticated fixture; HISTORICAL 17-Jul-2026 halt, 0 trades. fetch function is a lambda returning the Flask answer.
 - header L26: "Every other wired case here passes secret_token=None".
## test_q9_capital_invariant_wired (419; 6 tests: 4 + 2), helper asserts at every stage
 - I1 avail+reserved+used == total (FM's own snapshot); I2 total moved by SUM(trades.net_pnl); L264 rejected signal: soft kill -> place raises -> all equal; L291 two strategies. L372, L384 reader == truth, costs > 0.
 - scope: entry/TGT/SL full fills by hand-made OrderFilled; no partial fills, no top-up, no slippage, no commit with other price, no CNC, no restart.
 - docs L16-18 say "deliberately UNPUSHED... does NOT fix it" (stale header) vs class text "MIGRATED 20-Jul-2026".
## test_q9_consecutive_losses_wired (411; 13 tests)
 - streak mechanics, gate positive (exact REJECTED_CONSECUTIVE_LOSSES), negative, resume, restart, source-text pins, production config 'max_daily > max_consec'.
 - L217 test_the_streak_is_scoped_to_today: yesterday computed as day=max(1, day-1) (L230): on the 1st of a month yesterday = today, the re-dating changes nothing and `_streak == 0` fails: calendar-dependent (own reading; core now_ist is the real clock in this file L63,80).
 - negative tests assert only "not this status" (L280, L297): None after a timeout also passes.
## test_q9_daily_loss_limit_wired (375; 1 test): both halves; exact REJECTED_DAILY_LOSS; breach callback replaced by a recorder (L275): what the real callback does (alert, soft kill, EOD) not exercised. negative 'status != DAILY_LOSS' passes on None. `_probe` patches _build_market_data.
## test_q9_killswitch_lastmile_wired (226; 3 tests expected): arms kill inside place(); real adapter spy; asserts no broker call, exact message, reservation released. 
## test_q9_live_seed_mc1_wired (615): FM + stub broker; compute_live_seed imported from main (importing main.py)
 - TestNoBrokerReachable: text scan of tests/*.py for KiteConnect( and credentials: covers tests/ only, not indirect (main._build_kite_client call), and skips its own file.
 - cancellation: total == broker net; without subtraction drift = carry; no pnl; per quantity; parity; helper shared.
 - (live_seed, end) L526 reader forced to -1e9 with call count; L592 helper called 2 times. 4+4+1+1+4 = see inventory for counts.
 - killswitch lastmile: 3 tests (L129, L192, L209) all exact.
## test_q9_post_restart_capital_wired (700; 11+3 tests): _restart builds new KillSwitch + FundManager over the same store (L97-156), calls clear_stale_state, initialize, rehydrate. Header L33-37: NOT covered: paper capital re-sync, startup reconcile against broker.
 - L239 total/used/pnl restored; L314, L338 daily loss gate after restart (the gate runs on the OLD wired objects: `_restart` returns fm2 but the probe goes through ctx.fund_manager; only the store value is shared; same for consecutive losses L326) own reading L374-378, L97-156 (only rewire_kill changes the placer).
 - L397, L432, L463 kill state; L536 pending reservation not carried (documents behaviour); L582 two boots; L601 pins "rehydrate is not idempotent within one instance".
 - L635 source text; L650 regex on main.py; L687 one call site.
 - no BTST/CNC trade, no partial, no top-up, no COMMIT with different price, no restart after partial close.
## test_q9_sizing_floors_caps_wired (951; 20 functions/22 cases): real sizer with real FM. exact constraint checks; L670 accepts two constraints; L804, L846 pin "2x ceiling exceeds every clamp arm" (behaviour pinned, "still NI-16 / F2's to resolve"); L874 source scan that PerformanceAllocator is never constructed (reachability); L937 name says "exactly one" asserts 3.
 - only integration file that reaches PositionSizer.calculate by webhook (own statement in its header L9-12: before it the suite called it ZERO times: HISTORICAL).
## Overall (own reading)
 - broker = paper adapter (kite_client None) or hand-made fakes; none exercises the live branch of ZerodhaAdapter; OrderMonitor is a MagicMock in the wired system: polling, partial fills, order status mapping not in the wired tests.
 - the screener's market-data building is patched in every test that passes the screener.
 - fills are published by the tests; entry price = reserved price; full quantity.
 - all wired tests run 10:30 IST in 4 modules; others on the real clock.
