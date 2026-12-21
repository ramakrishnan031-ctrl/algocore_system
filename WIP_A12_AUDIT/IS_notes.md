# A12 AUDIT intent-source notes (working; not a record)
## F3 module instructions
- M22 = docs/web_claude/01_module_instructions/module_22_eod_squareoff.txt (295 lines; HISTORICAL design text)
  L87-91 EOD1 purpose: square off all open intraday positions at 15:17 IST per P1; cancel pending intraday orders first,
    then exit filled positions with staggered MARKET; release reservations; publish PositionClosed.
  L104 inter_order_delay_ms=500 (P8_P13 audit fix). L108-119 EOD3 _fired_for_date flag; idempotent once per day;
    holiday check. L121-127 EOD4 main.py polls every N s (default 5).
  L129-161 EOD5 ordered fire: log; SOFT_KILL reason EOD_SQUAREOFF; cancel pending intraday entries (success ->
    CANCELLED + release EOD_CANCEL; failure -> CRITICAL, leave for reconciler); exits sorted by symbol (Rule 3.7),
    MARKET INTRADAY tag EOD_SQUAREOFF; on exception CRITICAL + mark EOD_EXIT_FAILED, reconciler picks up; sleep
    between; summary; EodSquareoffComplete event; resume() ONLY IF SOFT_KILL set by THIS module; no auto-resume if
    operator hard_kill.
  L163-166 EOD6 only INTRADAY and COVER_ORDER exit; DELIVERY stays. L168-172 EOD7 no fill wait; order_monitor tracks.
  L174-180 EOD8 eod_squareoff_log one row per fire. L182-193 EOD9 restart: no auto-fire if row exists with failures
    (WARNING); recovery fire only if no row today AND past EOD time AND not past 15:30.
  L195-199 EOD10 fire_now bypasses time check; CRITICAL; marks _fired_for_date; keeps SOFT_KILL step.
  L208-212 EOD12 config eod_squareoff: inter_order_delay_ms (0..5000), poll_interval_sec (>=1),
    auto_resume_kill_switch (default true).
  L245-249 tests: resumed only if auto_resume_kill_switch=true; not resumed if HARD_KILL or different reason.
  L265-268 tests: restart 15:18 no row -> recovery; row present -> no fire; 15:31 no row -> WARNING no fire.
  L271-272 fund_manager NOT called for filled exits (order_monitor on fill).
- M25 = docs/web_claude/01_module_instructions/module_25_order_reconciler.txt (379 lines; HISTORICAL)
  locked refs G1 (6 checks, 3-tier, hybrid cadence), P14 (poll 15 s), EV6. RC3 hybrid cadence with a Lock against
  concurrent _reconcile (L41-48). RC5 the 6 checks L62-112: CHECK1 MANUAL_CLOSE (broker has no position for a locally
  OPEN trade -> RECOVERABLE: mark CLOSED_MANUAL, release used capital, WARNING, INFO telegram); CHECK2 ORPHAN_ADOPTION
  (broker position not local -> UNRECOVERABLE: CRITICAL, soft_kill, do NOT auto-adopt); CHECK3 HEALTHY (DEBUG);
  CHECK4 PARTIAL_CLOSE (broker qty < local -> update local qty to broker qty, adjust used capital for the delta,
  WARNING, WARN telegram); CHECK5 POSITION_GREW (broker > local -> CRITICAL, soft_kill); CHECK6 ORPHAN_ORDER (broker
  open order with no local order -> cancel it; on cancel failure CRITICAL + soft_kill).
  RC6 tiers L114-117. RC7 G5b L119-131: no SL at broker -> last DB-known SL price; LONG LTP > sl -> fresh SL-M at sl;
  LTP <= sl -> MARKET exit; SHORT mirrored; placement failure -> CRITICAL + soft_kill. RC8 capital drift L133-146
  (soft_kill, no auto-correct). RC10 reconciliation_log one row per action. RC11 summary "checks_run": 6.
  RC12 L180-186 adapter raise -> log ERROR, abort cycle, retry next poll; 3 consecutive auth errors -> soft_kill.
  RC13 startup reconcile. RC14 reconciler checks POSITIONS, order_monitor ORDERS. RC15 L203-208 idempotent.
  RC17 config order_reconciler poll_interval_sec 15, capital_drift_tolerance 0.02, enable_event_driven.
  RC19 L231-235 positions carry product and side; product_resolver.intent_for maps to INTRADAY vs DELIVERY.
  L332-337 edge: empty broker response -> all local = MANUAL_CLOSE "could be a broker API bug" -> consider threshold
  -> CRITICAL; quote_fn raises -> G5b skips with WARNING.
## F4 locked_decisions.yaml (LD; 3,074 lines; HISTORICAL design record)
- LD eod_squareoff_module L1398-1570: EOD1 injected deps incl. order_monitor (optional). EOD2 check_and_fire gates
  (due, holiday, fired flag); fire_now bypasses all gates, CRITICAL, marks flag. EOD3 L1427-1440 in-memory flag;
  restart: row today -> set flag, no re-fire; no row, past EOD, before 15:30 -> recovery _fire; no row past 15:30 ->
  CRITICAL. EOD4 L1442-1456 soft_kill if not already SOFT/HARD; track _we_set_soft_kill; resume only if
  cfg.auto_resume_kill_switch AND _we_set_soft_kill; never interfere with operator HARD_KILL. EOD5 L1458-1472 step 1
  cancel pending entries + trades.status CANCELLED + fm.release; step 2 MARKET exit (SELL LONG/BUY SHORT) + order
  monitor tracking + INSERT OR IGNORE orders leg 'EOD'; any failure CRITICAL, _mark_exit_failed, continue; rationale
  "MARKET orders guarantee fill". EOD6 L1474-1483 side from direction; qty from qty_filled; tag EOD_SQUAREOFF.
  EOD7 stagger 0..5000 ms, no sleep after last. EOD8 L1498-1511 one row per day, UNIQUE fired_date, INSERT OR
  REPLACE (recovery overwrites partial row). EOD9 L1513-1525 recovery only if no row AND time > eod time AND < 15:30;
  past 15:30 CRITICAL 'EOD missed, broker RMS may have auto-squared', no fire (_MARKET_CLOSE_HARD_STOP); rationale
  avoid double exit after broker RMS. EOD10 entry cancel updates trades.status directly; no state_machine call.
  EOD11 reservation via fm_ledger. EOD12 config section, extra='forbid'.
- LD orders_reconciler RC1-RC20 L2205-2400 (as-built record; differs from M25 in places): RC2 broker_orders_fn=None ->
  CHECK6 skipped. RC4 event-driven non-blocking. RC5 L2242-2253 six checks: (a) MANUAL_CLOSE local OPEN/PARTIAL with no
  broker position -> CLOSED_MANUAL; (b) ORPHAN_ADOPTION -> publish CapitalDriftDetected; (c) HEALTHY not persisted;
  (d) PARTIAL_CLOSE -> update qty_filled; (e) POSITION_GREW -> CapitalDriftDetected; (f) ORPHAN_ORDER = PENDING_FILL
  local order absent from broker open orders. RC6 tiers (CRASH_RECOVERY_SL RECOVERABLE; CAPITAL_DRIFT UNRECOVERABLE).
  RC7 L2265-2276 G5b: no active SL order -> LTP vs sl_initial; SL-M at sl_initial or MARKET; persisted via
  OrderManager.insert_order after placement. RC8 drift margins.net vs fund_manager total. RC10 L2299-2307 non-COSMETIC
  actions inserted after each cycle. RC11 L2309-2316 BrokerTimeoutError: WARNING, skip that check only, cycle
  continues. RC12 auth counter per cycle, soft_kill after 3. RC13 non-reentrant Lock(blocking=False). RC14 startup
  reconcile before thread; "G5b must run before the first trade tick". RC15 no paper special-casing. RC18 G5b via
  adapter.place_order, persisted via insert_order.
- LD G1 L34-: hybrid cadence every 30 s + on state-change events, 6 checks. LD G5b L102-: fresh SL "at last DB-known
  SL level" only if LTP on the favourable side, else exit (conflict with LD RC7 sl_initial; G5b is the earlier
  foundation decision, RC7 the as-built module record). LD P1 L220-: EOD square-off 15:17 IST; "15:17 gives 3min buffer
  before Zerodha RMS auto-square-off at 15:20"; all times from core/market_windows.py. LD P1_market_windows_api L229-:
  is_eod_squareoff_due True when now >= 15:17 same day; caller edge-triggers. LD P14 L343-: reconciler poll 15 s.
  LD CL2-CL3: fail fast, extra='forbid' (config honour principle P2).
## F2 configuration (CFG = config/system_config.yaml; committed values FACT about the file; deployed UNKNOWN)
- CFG L47-57: entry_end 15:00; eod_entry_cutoff 15:15 (FIX-073); eod_squareoff_time 15:17 "EOD ACCOUNTING + EMERGENCY
  BACKSTOP -- NOT the primary MIS square-off"; does WAL checkpoint and reset_daily_pnl "so it must NOT be moved
  earlier"; corrected 28-Aug-2026: earlier "3-min buffer before RMS at 15:20" untraceable (conflicts LD P1).
- CFG L58-89 mis_squareoff_cutoff 15:09: "deliberately EARLIER than any published broker cutoff"; sources Zerodha
  support page + 03-Aug-2026 post, checked 2026-09-03; "RULE: never design to the LATER of two conflicting broker
  deadlines"; "Rama's stated objective: two complete checks finishing 1 min before Zerodha's auto-squareoff";
  published set CAS 15:10-15:12 / non-CAS 15:25 / F&O 15:26 / MCX close-10m; broker charge Rs50+GST per order;
  known cost 15:09 universal; broker_adjustable -> CONFIG never constant; known limitation: absolute IST, not
  session-relative; special_sessions does not move it.
- CFG L90-95 offsets 6m/3m -> 15:03 price-seeking, 15:06 certainty; both passes and post-pass verify complete before
  15:09. CFG L96-102 margin_sec 20 derived; below poll interval fails closed. CFG L104 market_close 15:30 "cutoff for
  EOD-window checks".
- CFG L355-357 kill_switch api_failure_threshold 3, enable_auto_trip. CFG L359-377 eod_squareoff: inter_order_delay_ms
  500 ("between successive MARKET exit orders"), poll_interval_sec 5, auto_resume_kill_switch true ("resume SOFT_KILL
  after EOD fire completes"), exit_protocol LIMIT_THEN_MARKET (Audit 3.3), limit_aggressive_pct 0.01, limit_grace_sec
  120; mis_pass_1/2_market_protection_percent 1.5/2.5 "Chosen by Rama 10-Sep-2026" (n=289 coverage); "not a
  guaranteed fill".
- CFG L468-475 order_reconciler: poll 15 s (P14), capital_drift_tolerance 50.0, _pct 0.10 (FIX-190), human_order_margin
  5000 (FIX-182), alert interval 1800, stuck_exiting_timeout_minutes 30 ("HARD_KILL died mid-exit ... flat ->
  CLOSED_MANUAL, still-held -> OPEN"), check1_mid_fill_defer_sec 0.0. CFG L477-479 eod_reconcile authoritative false
  (SHADOW, alerts INFO, gates nothing), pnl_tolerance 100. CFG L481-484 eod_cleanup signal_retention_days 90,
  trade-linked never pruned.
- F2 CRON = config/cron_registry.yaml (read 21-Dec-2026 22:50 IST): reconcile_positions L439-452 15:45 Mon-Fri
  critical true (an account argument; value not written); eod_cleanup L453-466 15:50 critical false; eod_verify
  L467-480 15:55 critical true; eod_broker_reconcile L481-498 15:58, comment: own credentials so it can verify "even
  if the process was down at 15:17"; SHADOW alongside eod_verify; to become authoritative with eod_verify retired at
  cutover. No entry for reconcile_pnl or backfill script.
- F5 docs/closure_source_contract.md (2026-07-26): L6-10 only two places for values (core + doc); L16-23 first
  principle (unknown -> EXTERNAL CRITICAL; genuine external close fires first time with every source degraded); L27-37
  two axes; L43-51 writers: OWN_SL/OWN_TGT order_placer exit path, OWN_EOD eod_squareoff, OWN_KILL kill_switch,
  EXTERNAL CHECK1; L53-57 no BROKER_RMS/OPERATOR_MANUAL; L59-62 exit_mechanism UNKNOWN never guessed; L66-75 ladder;
  L81-95 row 4 expiry, deferral default 0.0 off, expiry logged; L99-109 contradiction rule; L113-123 not holdings,
  dependent on FIX-183 prepass for carried CNC. CODE: no writer in kill_switch/eod_squareoff; OWN_KILL produced by no
  production path (OM close_trade only with explicit arg; OP L2370-2378 passes none); BF L92 re-types literals; test
  tests/unit/test_closure_source_contract.py L152-174 rglob scan (excl tests/venv/.venv/node_modules/build) would list
  BF L92 by static reading (not run).
- F5 docs/audit/MIS_SQUAREOFF_REJECTION_IDEA_10-Sep-2026.md: L1-31 IDEA incident (HISTORICAL runtime); L54-64 CHECK9
  blind to untracked positions; L68-85 restore failure two modes (state_store SELECT omits transaction_type; no local
  trade) "REGISTERED, NOT FIXED"; L89-107 MIS flattens operator positions while CHECK2 declines: "Any repair has to
  choose a policy deliberately" (REGISTERED, NOT FIXED); L113-118 Block A protected MARKET (1.5 %).
- F5 docs/incident/2026-09-03_naked_position_ANANTRAJ.md: L19 MIS cancelled protection, placed no exit; L91-101 CHECK9
  emergency exit no market_protection; L311-316 all 27 EOD orders LIMIT, MIS never executed; L319-335 G5b local-row gate
  vs CHECK9 broker read; L418-424 two defect sites (check9 emergency exit, MIS).
- F5 docs/design/2026-09-03_exit_path_design.md: L74-89 RC-1 one constructor (marketable LIMIT), no-LTP fallback must
  not be raw MARKET; market_protection only if proven live; L92-102 RC-2 verify cancel BEFORE leaving unprotected;
  G5b gate on broker open orders; L237-259 4F.1 MIS persists nothing -> C6 (protected MARKET) only alongside
  persistence; PASS_1 hardcodes MARKET (zero-hardcoding violation); static tag no trade identity; L312-319 open qns.
- F6 docs/expected_alarms.md: L117-131 RP MISSING/ORPHAN_AT_BROKER CRITICAL, blind to delivery T+1, until D-4(a)
  scope-to-intraday redesign; L458-459 AD-2 RP exit 2 reported FAILED (alert debt); L361-371 alert texts: EOD closes
  INTRADAY (MIS/CO), delivery carried (EOD6), changed 03-Aug.
- F6 docs/03_daily_operations_runbook.md: L80 15:17 "Closes all open positions"; L84 15:55 EVF "Confirms all positions
  closed"; L95-104 manual EOD: "EOD VERIFIED" at 15:55; P&L must match within Rs 5; L186-195 restart after 15:15 with
  same-day SOFT_KILL -> exit 4 "COMMON case", SOFT_KILL "persists overnight by design". docs/RUNBOOK.md L140 15:15
  SOFT_KILL "FIX-154: auto-clears on restart (no open positions)".
- F5 docs/SYSTEM_MAP.md L89 (22-Jul M-O5): fire_now reset on exception or failures; "E.5 ... a retry cannot
  double-square"; L90 B1 two RESET_PNL rows; L92 F1 reset_daily_pnl single caller, halted day no reset, "design item,
  NOT a defect"; L1885-1897 stuck EXITING design (flat -> CHECK1 finalize; held -> revert; fresh left alone);
  L2060-2066 P1 shadow, retirement of eod_verify/reconcile_pnl after >=2 clean shadow weeks + ledger deepening.
