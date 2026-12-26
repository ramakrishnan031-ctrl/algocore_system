# Part 2 notes: reports (draft statements RP-Snnn)

## reports/daily_report.py (DRP, 1,946 lines, read in full 26-Dec 14:25 IST)
- RP-S001 FACT, status: header says a 7-sheet xlsx at 16:05 IST (L4-24). config/cron_registry.yaml L530-555: daily_report RETIRED
  29-Aug-2026 (enabled false, monitored false; "module kept, runnable by hand"); the comment says its Capital, Candles and Telegram sheets
  were ported into daily_trade_review (L530-533). deploy/cron/trading-system.cron has no daily_report line at the baseline; DRP is
  invoked only by hand (python -m reports.daily_report) and by tests (tests/integration/test_full_signal_flow.py L327; test_control_tower
  _phase1d.py L153). Output reports/output/daily_report_<date>.xlsx (L1809-1811).
- RP-S002 FACT, CLI (L1822-1930): --date (default today IST), --db (default data_store/trading_system.db), --output-dir reports/output,
  --config-dir config, --force, --notify; logging.basicConfig INFO to stderr (L1867-1870), not LOG's files; invalid date -> exit 1;
  holiday/weekend -> skip, exit 0 unless --force (L1882-1885; weekend local, holidays by utils.holiday_guard.is_trading_day, a missing
  holiday file counts as trading day, L96-113); missing DB -> exit 1; success -> SUCCESS heartbeat "daily_report" via
  utils.cron_heartbeat.record_heartbeat (A16) and, with --notify, TelegramNotifier.from_env().send_info("Daily report ready: <file>")
  (L1905-1922); exception -> log.exception, FAILED heartbeat with the message, exit 2 (L1924-1930); heartbeat errors swallowed (L1933-1942).
- RP-S003 FACT, inputs (load_report_data L120-210): StateStore getters for the date: signals, trades, orders, fm_ledger,
  screener_results, innings, system_events, reconciliation_log, candles, trade_excursions; get_all_gate_state (error -> []), session row
  (mode, account_id; none -> "UNKNOWN"). YAML read directly, not through the validated loader: system_config.yaml excluded_symbols,
  scoring_weights.yaml min_pass_score (default 60), broker_costs.yaml "zerodha" rates; any error -> silently defaults (L143-161);
  config/strategies/*.yaml name/min_score (L313-334). Candle fallback: data_store/candles/candle_data_<date>.csv when the DB has no
  candles (L177-180, L384-404). Opening capital = balance_after of the first fm_ledger INIT row, else 0.0 (L185-189).
- RP-S004 FACT, sheet 0_EOD_Dashboard (L411-613): red warning row when no signals, no trades and mode UNKNOWN (L437-443). A: date, mode,
  account (the session's account id is written into the file; value not reproduced), opening capital, closing = opening + realized net
  of CLOSED/CLOSED_MANUAL trades (L58, L454-456; comment: no broker funds figure is persisted), uptime = last SHUTDOWN - first STARTUP
  event else "N/A", "Market Hours Traded" = the constant "09:15 - 15:30" (L460, L472: a label, not measured), excluded symbols.
  B: total received, after dedup/excluded (dedup count minus excluded count over all signals), passed screening (trade_id or TRADED/
  PLACED/FILLED), converted (trade_id), sizing rejections and top binding constraint (signal_status), "Silent Dead" = total minus signals
  with trade_id or an explicit disposition (L476-510). C: gross, costs (charges), net, W/L/BE, win rate, best/worst, average R:R achieved
  from sl_initial, capital utilization = margin_reserved of all trades / opening capital, max drawdown % of the running net in list order
  (L513-571). D: ERROR count (event_type contains ERROR), CRITICAL count (contains CRITICAL or KILL except KILL_AUTO_CLEARED), Kill Switch
  Events (contains KILL, auto-clear included), Orphan Orders (recon check_name contains ORPHAN), Reconcile Status OK/REVIEW, rejection
  breakdown by status family (L573-599). E: up to 10 "Auto Tuning" sentences from fixed heuristics (SL hit beyond 0.3% -> "consider
  widening SL by 0.5%"; EOD within 1% of target -> "Consider reducing TGT by 1%"; entry slip > 2% -> "CRITICAL ... Review entry gate")
  (L601-666). These are suggestions written into a file; nothing acts on them in code.
- RP-S005 FACT, sheet 1_Signals (L673-792): one row per signal, 23 columns; "Raw Symbol" repeats the symbol (L744-745); Algo Score = 0
  when there is no screener row (L716: a placeholder that looks like a score); eligible score from screener_results.eligible_score else
  the strategy YAML minimum else "—" (L727-731); signal age = received - triggered seconds; flags Queued/Selected/Rejected/Duplicate/
  Order Passed/Excluded and an Excel formula Delta = F-(G+J+L); totals row of SUM formulas and a "Recon check" note (L781-790).
- RP-S006 FACT, sheet 2_Orders (L799-1046): 43 columns per trade; Fill Entry = entry_actual_price else the planned entry (L915: a
  fallback shown as a fill); Fill SL = SL order trigger else sl_initial (L916); system and fill R:R; slip and slip %; costs: "—" unless
  closed with charges, else the DB cost columns, else a breakdown computed from broker_costs.yaml rates with built-in defaults
  (L337-381, L950-977); ROI = net / (fill entry x qty_filled).
- RP-S007 FACT, sheet 3_Capital (L1053-1226): opening row at the constant time "08:10:00" (L1075); per trade sorted by created_at:
  position value, margin, SL risk, target profit, result (exit_reason else status), net, running balance over ALL trades (L1085-1140);
  "Additional Funds Added" always empty (L1156); closing row labelled "CLOSING (15:17 IST · EOD)" (L1179, a constant); summary rows are
  system-side only; comment says broker rows were removed because no broker figure is captured (L1202-1210).
- RP-S008 FACT, sheet 4_Candles (L1233-1370): closed trades only; entry candle OHLC from trade_excursions entry_candle_* else the
  candle map at the entry minute else "—"; Max Favourable / Max Adverse = mfe_price / mae_price else exit price (L1306-1308: a fallback
  shown as an excursion); missed profit; a tune sentence.
- RP-S009 FACT, sheet 5_Telegram (L1377-1492): writes "Telegram alert history not stored in database." and "Reconstructed from trade
  events:" (L1421-1427); then one row per trade with Module = the constant "order_placer", Alert Type derived from exit_reason
  (ORDER_PLACED / SL_HIT / TGT_HIT / EOD_EXIT), Delivery = the constant "SENT" painted green, Retries = 0 (L1444-1488). No alert record is
  read: the sheet does not show what was sent or delivered.
- RP-S010 FACT, sheet 6_Strategy_Analysis (L1499-1769): per strategy (trades by strategy else signal's strategy else "UNKNOWN"):
  signals, processed (status in a fixed set incl. SIZED/APPROVED/RESERVED), rejected (signal_status.is_rejected), traded, W/L/BE, win
  rate, gross, net, average, max win/loss, capital used = margin_reserved of all trades, "Drawdown %" = min(max loss, 0) / capital used
  (L1580-1582), declared pipeline/horizon from strategies.taxonomy.build_taxonomy_map(config_dir) (L1518-1519, "—" if unknown).
  Time-of-day table: five fixed buckets 09:15-09:30, 09:30-09:45, 09:45-10:30, 10:30-15:17, 15:17-15:30 by entry time / received time;
  here Rejected = signals minus processed (L1683), a different definition from the strategy table's. Score breakdown: average numeric
  step value per strategy from screener_results.step_results; else "No screener data available".
- RP-S011 INTERPRETATION: the sheet-0 closing capital counts CLOSED/CLOSED_MANUAL trades, the sheet-3 running balance counts every
  trade's net_pnl (L454 vs L1140); they agree only if open or cancelled trades carry no net_pnl.
- RP-U001 UNKNOWN / NOT ESTABLISHED: whether DRP ran by hand after 29-Aug-2026, and which xlsx files existed (reports/output holds only
  the marker in the repository).

## reports/signal_status.py (SST, 156 lines, read in full)
- RP-S020 FACT: "the ONE place signal statuses are classified" (L2); rule: classify by the structured signals.status, show the free-text
  rejection_reason only as detail (L4-29; docstring cites two measured miscounts in DRP, HISTORICAL). Vocabularies: QUALIFIED_STATUSES
  (PROCESSED, TRADED, PLACEMENT_FAILED, RESERVED, PROCESSED_NO_PLACER, PASSED; L40-41), KNOWN_OTHER_STATUSES (14 values; L46-48).
- RP-S021 FACT: bucket(status) -> rejected (REJECTED*), skipped (SKIPPED_*), dropped (DROPPED_*), qualified, other (known others,
  GATE_*, RETEST_*), else unmapped (L68-82); is_rejected = bucket rejected (L85-93); has_explicit_disposition = non-empty and not
  unmapped (L96-112); is_dedup_duplicate = status == DUPLICATE (L115-122); is_sizing_rejection = REJECTED_SIZING_* except
  REJECTED_SIZING_VALID (L125-133); sizing_constraint = the suffix (L136-144); family collapses REJECTED_SCORE_<n> to REJECTED_SCORE,
  empty -> UNKNOWN (L147-156). Pure functions; no I/O. Users: DRP (L53) and DTR (to confirm in DTR), and tests.
- RP-S022 INTERPRETATION: is_selected in DRP sheet 1 (L711) and the "processed" set in sheet 6 (L1558) use their own status lists, not
  SST's QUALIFIED_STATUSES; e.g. PLACEMENT_FAILED is qualified in SST but not "selected" in DRP sheet 1.

## reports/style_constants.py (STY, 118 lines, read in full)
- RP-S030 FACT: openpyxl colours, fonts (Arial 9-11), fills, thin grey borders, alignments, number formats, and three maps:
  EXIT_REASON_FILLS (TGT/SL/EOD/MANUAL/TIMEOUT), ALERT_TYPE_FILLS (SIGNAL, ORDER_PLACED, SL_HIT, TGT_HIT, SOFT_KILL, EOD_SUMMARY; no
  EOD_EXIT, which DRP sheet 5 emits), DELIVERY_FILLS (SENT, FAILED; imported by DRP L49, not used: DRP paints the constant "SENT" green
  directly, L1487-1488). Presentation only; no data.

## reports/__init__.py (0 lines) and reports/output/.gitkeep (1 line)
- RP-S040 FACT: reports/__init__.py is empty (package marker). reports/output/.gitkeep holds one comment line (to read in part 6 /
  inventory); reports/output is the default output folder of DRP and (to confirm) DTR; no report file is in the repository.

## reports/daily_trade_review.py (DTR, 2,924 lines) — lines 1-570 read 26-Dec 14:40 IST
- RP-S050 FACT, purpose (docstring L1-62): "NEW consolidated, DB-PURE report" with ten tabs: Dashboard, Reconciliation, Orders, Signals,
  Strategies, Slippage, Capital, Candles, Telegram, Config; Capital/Candles/Telegram PORTED from DRP on 29-Aug-2026; Telegram "NOT a
  delivery log ... 'Sent At'/'Delivery'/'Retries' are derived or literal" (L22-24); output reports/output/
  daily_trade_review_report_<date>.xlsx (L30); guardrail "reads ONLY the DB via StateStore. No yaml/csv/api reads" (L32-34); mode is a
  column, never a code path (L36-37). Three "flag resolutions" (L39-62): exit-trigger time absent (shown "— pending W5"); closure type
  from reconciliation_log, MANUAL_CLOSE is a detection, not a repair; MFE/MAE provenance absent (Data Freshness composite).
  Declared in cron 16:07 Mon-Fri (deploy/cron/trading-system.cron L114-115; config/cron_registry.yaml L556-574, monitored, heartbeat).
- RP-S051 FACT, missing-data labels (L90-97): "— pending W2" broker margin, "— pending W5" exit trigger, "— pending W7" exchange order
  id, "N/A — no data" (source exists, no row), "— pending W0" (no config snapshot for the date). Broker Margin Blocked, Exit Trigger,
  Exit Delay s and Exchange Order ID are ALWAYS these labels (L506, L512, L516, L547): placeholders for data the system never captured.
- RP-S052 FACT, classify_closure (L270-339) precedence: RECON_EOD_CLOSE (STUCK_EXITING recon row + positive EOD marker) > RECON_CLOSE
  (STUCK_EXITING) > ORPHAN_RECOVERY (ORPHAN_ORDER, ORPHAN_ADOPTION, INFLIGHT_ORPHAN, INFLIGHT_ORPHAN_FLATTEN, SYSTEM_OVERSELL) > "—" for
  REJECTED*/CANCELLED > EOD_SQUAREOFF (exit_reason EOD_SQUAREOFF or containing EOD without FAIL) > SYSTEM_CLOSE (MANUAL_CLOSE recon row,
  "MANUAL" in exit_reason or CLOSED_MANUAL) > SL (SL_HIT, EMERGENCY_SL_TICK) > TGT (TGT_HIT) > UNKNOWN for GTT* (side not stored) > "—"
  for open statuses > UNKNOWN; returns an evidence text that goes to Remarks.
- RP-S053 FACT, build_records (L371-562), sources: trades, orders, signals, reconciliation_log, trade_excursions for the date;
  trade_slippage_log WHERE trade_date; screener_results (highest score per signal); sr_detector_results (first by created_at per
  signal); config_snapshots (latest for the date) for min_pass_score (L346-358). One record per trade of the date, sorted by created_at.
- RP-S054 FACT, derived fields: reward = qty x |tgt - entry|; planned RR = trades.tgt_risk_reward_applied else computed; SL %, TGT %;
  ROI % = net / margin_reserved (L427-433; DRP used fill entry x qty instead); allowed slip = tolerance_fraction_used x
  planned_sl_distance; slip delta; slip cost = entry_slippage_rs x qty_filled (L436-445); MFE Cap % = (exit - fill) / (mfe_price - fill)
  x 100 = "Efficiency %", Grade A>=80, B>=60, C>=40, D>=20, else F (L252-263, L447-459); Data Freshness "MFE:RECON" when an excursion
  row exists and "S&R:BACKFILL/DETECT" from sr_detector_results.actual_result (L462-468); trade type from entry order product MIS/CO ->
  INTRADAY, CNC -> DELIVERY; trade result WIN/LOSS/BREAKEVEN unless open or net NULL; Remarks = closure evidence + recovered=1,
  exits_mismatch:<detail>, tgt_retry xN (L486-492). Filled SL/TGT = COMPLETE SL/TGT order avg_fill_price else slippage-log fill price.
  Mode = the set of trades.mode values (L556-559).
- RP-S055 FACT: "Min Score" = the global min_pass_score of the config snapshot, the same value for every row (L501), not the strategy's
  own minimum (DRP used screener eligible_score, then the strategy YAML).
- RP-S056 FACT, Orders sheet (L577-677): 71 columns in nine groups A-I (_COLSPECS L141-189); row tint red for SL, green for TGT;
  net green/red; slip amber when slip delta > 0; closure amber for EOD/SYSTEM/RECON types, red when "_mismatch" (exits_verified = 0,
  UNKNOWN closure or an orphan recon row) (L549-552, L632-640); TOTALS row sums 12 keys (L192-195, L643-660).
- RP-S057 FACT, Signals sheet (L706-955): basis = rows of the signals table (stored after webhook dedup); comment: webhook duplicates
  are dropped before any row is written, so they have no per-signal row (L708-721). Funnel: received = SUM(webhook_audit.
  signals_accepted + signals_rejected) for the date, reached storage = accepted, qualified, traded (L809-813, L906-911); storage-level
  partition with Δ = stored - (qualified + rejected + skipped + other + dropped) = number of unmapped statuses, green if 0 else red
  (L912-919); "Dropped pre-storage ... per-signal NOT captured [W9]" (L920-921). Per signal: screener row preferring PASSED else highest
  score (L795-802); stage reached derived from status substrings (_signal_stage L733-752: ORDER_CREATED, ORDERABLE, CAPITAL_CHECK,
  SECONDARY_FILTER, SCORED, RECEIVED); capital check PASSED / REJECTED: <status> / not reached; final decision; processing ms from
  screener_results.latencies (total_ms else sum of numbers, L771-786); "Duplicate" = status contains DUPLICATE (L826; includes
  REJECTED_DUPLICATE_SYMBOL, which SST's is_dedup_duplicate deliberately excludes).
- RP-S058 FACT, Reconciliation sheet (L957-1138): block 1 SIGNAL-STORAGE (PASS iff no unmapped status); block 2 TRADE (status partition
  entered/cancelled/rejected_failed/pending, PASS iff no unmapped); block 3 CAPITAL: opening = first fm_ledger INIT balance_after,
  ledger realized = SUM(pnl_delta) of RELEASE_USED rows, trades realized = store.get_today_closed_pnl(date) (close date), PASS iff
  |difference| <= 1.0 rupee, PENDING_CAPTURE without an INIT row (L1041-1075); block 4 BROKER: always "PENDING_CAPTURE" with rhs
  "pending W2/W3" because broker P&L, positions and margin are not persisted (L1077-1082). Overall = FAIL if any FAIL, else "PASS — N
  pending capture" (amber title) or PASS (green) (L1084-1092, L1101). Each block has a "Verified-At" = latest received_at / trades
  updated_at / fm_ledger ts of the date (L1002-1007). Comment: the old ORDER block was deleted because it compared the list to itself
  (L966-973).
- RP-S059 INTERPRETATION: because block 4 is always PENDING_CAPTURE, the overall verdict is at best "PASS — 1 pending capture"; the word
  PASS stands beside a broker reconciliation that is never performed (question 12 of the direction).
- RP-S060 FACT, Config sheet (L1141-1368): reads only the latest config_snapshots row of the date (W0); none -> "— pending W0" sheet;
  JSON parse error -> same placeholder; six sections SYSTEM (max_capital = "— not in config (runtime account balance)"), RISK, SCORING
  (weights sorted), SLIPPAGE (tiers liquid/mid/small), BROKER COSTS (zerodha equity; futures/options "not expanded"), STRATEGY = "—
  pending W0.1"; a sub-title row with snapshot id, captured-at, mode, account (an account identifier is written into the file; value
  not reproduced), trade_type and the first 12 characters of the config hash (L1331-1335).
- RP-S061 FACT, Strategies sheet (L1380-1748): five tables. T1 PERFORMANCE per strategy for the day (signals = stored signals of that
  strategy; win = net > 0, loss = net < 0; Win%/Loss% over decided trades only, "FIX 1 (Phase-B.1)" L1490-1501; ROI% = sum net / sum
  capital; sorted by net). T2 TIME-BUCKET: 13 fixed buckets 09:15-15:15 (L1388-1393); signals by VM receipt time, trades by entry fill
  time; a time outside 09:15-15:15 falls in no bucket and is not counted (L1398-1406); empty buckets omitted. T3 LONG vs SHORT: the
  "Signals" column is the trade count (one signal per trade, note L1724-1725, code L1606). T4 RISK:REWARD per strategy: planned SL%/TGT%,
  actual from filled legs, Avg RR from the record's rr_achieved (note says trade_slippage_log.actual_rr). T5 RANKING over a TRAILING
  window of the last 20 distinct entry dates up to the date (L1395, L1425-1487): only CLOSED/CLOSED_MANUAL trades with net_pnl; composite
  = (0.40 win_norm + 0.40 roi_norm + 0.20 rr_norm) x confidence, confidence = min(n/20, 1), min-max across strategies; all equal or all
  missing -> 0.5 each; a missing value among others -> 0.0 (L1409-1418); formula text printed in the note row.
- RP-S062 FACT, Slippage sheet (L1750-1883 build): source = trade_slippage_log rows of the date + Orders records; total cost = (entry +
  SL - TGT slippage) x qty, three legs; header comment: EOD/manual exit slippage is NOT recorded; the slippage tier is resolved at
  runtime and not persisted, so blocks group by recorded price_band, configured tier bps shown only as reference from config_snapshots;
  follow-up "W12" named (L1755-1764). Blocks: summary (count, total, three components, sum check, gross total, % of gross), by band, by
  strategy, by symbol (sorted by cost), worst 20, ten-date trend (L1793-1883).
- RP-S063 FACT, Slippage render (L1886-1988): summary key/value block with the printed note "only ENTRY + SL-exit + TGT-exit slippage is
  captured; EOD/manual-exit slippage is NOT recorded by the roll-up (follow-up)" (L1932-1933); band block note calls slippage.tiers a
  "runtime paper-fill model ... NOT persisted per trade (W12)" (L1944-1945); configured tiers line written over the blank gap row.
- RP-S064 FACT, Dashboard sheet (L1991-2170...): placed first, built last from the same records as the detail sheets; "Deterministic
  highlights only — no AI narrative (that stays Tier-3)" (L1995). Prior day = latest earlier entry date with trades (L2009-2015); the
  prior day's records are rebuilt with build_records/build_signal_records (L2075-2080). Coverage table hard-codes per-section coverage
  text and follow-up tags: Signals "100% (stored basis)" + webhook drop % per date (FIX 2 replaced a hard-coded "82%", L2093-2101);
  Orders "100%" (exit-trigger ts -> W5); Reconciliation "100% internal" (broker PENDING -> W2/W3); Config post-W0 or "— pending W0";
  Strategies "100%"; Slippage "100% (price_band basis)"; MFE/MAE = % of trades with a trade_excursions row ("sparse (reconstructed
  post-EOD) -> W6"); Telegram "0%" ("not in DB -> W1") (L2098-2112). Deltas today vs prior for 7 metrics (L2115-2129). Trading summary:
  placed = records with broker_order_id, filled = qty_filled > 0, closure counts, long/short from T3 (L2132-2144).
- RP-S065 FACT: two win-rate definitions on the same sheet: the delta row uses _win_loss_pct (wins / (wins + losses), L2038) while the
  profitability block computes win_rate = wins / all realized records, breakevens included (L2159); the _day_summary docstring says the
  breakeven case previously made them disagree (L2022-2026). -> point for AUDIT (RP-P0xx).
- RP-S066 FACT: _max_concurrent (L2045-2067) sweeps entry/exit clock times; a record with no exit time is treated as open until 15:30:00
  (L2053); ends sort before starts at equal times.
- RP-S067 FACT, Dashboard capital block (L2168-2188): opening = first INIT balance_after; peak = MAX(balance_after) of the date;
  closing = opening + SUM(RELEASE_USED pnl_delta); drift = |ledger realized - trades realized| where trades realized = SUM(net_pnl) of
  CLOSED/CLOSED_MANUAL trades whose created_at (entry) date is the date (L2175-2178); the Reconciliation sheet's CAPITAL block uses
  store.get_today_closed_pnl(date) instead (to confirm basis in persistence code; owner of StateStore is not A15). -> point for AUDIT.
  Utilization % = max concurrent capital / opening.
- RP-S068 FACT, highlights (L2190-2221): "RECONCILIATION: <overall>" is added whenever overall != "PASS" (L2192-2193); since the BROKER
  block is always PENDING_CAPTURE (RP-S058) the overall is never the bare word PASS, so this flagged line is present on every report
  with no FAIL as well (INTERPRETATION from code, not from a produced file). High slippage when slippage > 25% of gross (L2006,
  L2194-2198); direction skew at >= 20 points on decided trades (L2199-2211); biggest winner/loser by symbol; T5 strategies with < 3
  trades; a fixed closing line naming W2/W3, W6, W1, W12 (L2220-2221).
- RP-S069 FACT, Dashboard render (L2229-2372): banner row 2 "RECONCILIATION: <verdict>" red when any FAIL (with "integrity FAIL takes
  precedence over P&L"), amber when the verdict contains "pending", else green (L2240-2252); sections 2 DATA COVERAGE, 3 YESTERDAY vs
  TODAY, 4 TRADING SUMMARY, 5 PROFITABILITY, 6 CAPITAL, 7 DETERMINISTIC HIGHLIGHTS ("rule-based, not AI"); flagged lines bold dark red.
- RP-S070 FACT, ported sheets header (L2375-2394): Capital, Candles and Telegram were ported from reports/daily_report.py "retired
  29-Aug-2026"; DB-only; NOT carried: daily_report's candle CSV fallback (data_store/candles/*.csv) and its CAPITAL SUMMARY block.
  HISTORICAL: the comment states the candles table held "1.37M rows across 49 trading days" (L2386-2387) — a statement in a comment,
  runtime size UNKNOWN / NOT ESTABLISHED.
- RP-S071 FACT, build_capital_data (L2407-...): rows per trade ordered by created_at; opening from the first fm_ledger INIT row, running
  balance starts at opening or 0.0 when there is no INIT row (L2419-2423); missing direction defaults to LONG (L2430); trade label from
  the ENTRY order (variety co / product CO -> "<side> CO").
- RP-S072 FACT, Capital sheet (L2440-2553): per trade entry = actual or target or 0.0; qty = filled or planned; SL risk and target
  profit from initial levels ("—" when level missing); running balance += net_pnl (0.0 when missing); "Additional Funds Added" always
  blank ("no writer records mid-day fund additions", L2471-2474); opening row shows "— no fm_ledger INIT row for this date" when none;
  closing row has Excel =SUM formulas for columns 8-11 and 13 and the walked balance in column 15 (L2541-2553); net green/red.
- RP-S073 FACT: so the workbook has two "closing" figures computed differently: Dashboard closing = opening + SUM(fm_ledger RELEASE_USED
  pnl_delta) (L2184) and Capital sheet closing = opening (or 0.0) + SUM(trades.net_pnl of all trades of the date) (L2423, L2456, L2478);
  the port comment says "Two places computing one number can disagree" about the dropped CAPITAL SUMMARY (L2389-2393). -> point for AUDIT.
- RP-S074 FACT, Candles sheet (L2556-2692): closed trades only (CLOSED, CLOSED_MANUAL); entry candle found by (symbol, HH:MM of entry
  time) in store.get_candles_for_date; OHLC from trade_excursions entry_candle_* else the candle else "—"; max favourable/adverse from
  trade_excursions mfe/mae price, else the exit price (L2590-2592); tune text rules: SL exit worse than placed by > 0.3% -> "consider
  +0.5% SL buffer"; EOD exit within 1% of target -> info; target hit -> "no tuning needed" (L2599-2612); exit_reason codes compared:
  SL_HIT/SL, EOD, TGT_HIT/TGT (codes owned by the exit writer, A11); trade id cut to 8 characters; broker order id of the ENTRY leg
  written; "Synthetic?" from candles.is_synthetic. Empty sheet note: "No closed trades for this date." only when candle rows exist,
  otherwise the DB-only guardrail note (L2676-2682) — with no closed trades and no candles the second note is shown.
- RP-S075 FACT, Telegram sheet (L2695-2800): ported "VERBATIM" from daily_report's 5_Telegram; docstring: "THIS IS NOT A DELIVERY LOG";
  rows reconstructed from trades; alert type from exit_reason (SL_HIT/SL, TGT_HIT/TGT, EOD, else ORDER_PLACED); literals kept: Module
  "order_placer", Delivery "SENT", Retries 0 (L2731, L2743-2744); "Sent At" = entry time or created_at; trade id cut to 12 characters;
  row 1 amber caveat: rows are reconstructed and "not evidence that any alert was sent" (L2771-2775). Docstring names where real
  delivery evidence lives: CRITICAL sentinels, alert_watcher's log, "F's per-channel records" (L2704-2705; A14 territory).
  Difference from daily_report (RP-S00x): there the literal "SENT" cell is painted green; here the sheet carries the caveat row.
- RP-S076 FACT, generate() (L2807-2843): builds all data first, then renders tab order Dashboard, Reconciliation, Orders, Signals,
  Strategies, Slippage, Capital, Candles, Telegram, Config (ten tabs, L2824-2833); output <output_dir>/daily_trade_review_report_<date>
  .xlsx, overwritten on a rerun (wb.save, no existence check); one INFO log line with net, counts, reconciliation verdict, config state,
  strategies counts and slippage totals (L2837-2842).
- RP-S077 FACT, is_holiday_or_weekend (L2846-2862): weekend -> True locally; holiday half via utils.holiday_guard.is_trading_day;
  FileNotFoundError (no holiday file for the year) -> False (treated as trading day).
- RP-S078 FACT, main() (L2865-2920): CLI --db (default data_store/trading_system.db), --date (default today IST via
  core.time_authority.now_ist), --output-dir (reports/output), --config-dir (config), --force; comment: cron_registry's market_day_only
  is "METADATA ONLY — nothing enforces it" and the crontab "7 16 * * 1-5" excludes only weekends; a mid-week holiday once fired the job
  (L2884-2888, HISTORICAL claim in comment). Non-trading day -> prints skip, heartbeat "daily_trade_review" SUCCESS with
  functional_status SKIPPED if the DB file exists (L2889-2900); missing DB -> "[FATAL] DB not found" exit 2 with NO heartbeat
  (L2902-2904); success -> heartbeat SUCCESS with duration; exception -> heartbeat FAILED (message cut to 200 chars) then re-raise
  (L2907-2918). No Telegram/notify call in this program (contrast daily_report --notify). Heartbeat writer utils.cron_heartbeat
  (owner to confirm; Cron Officer = A13/A04 area per index).
- RP-S079 INTERPRETATION: DTR's own guardrail text says DB-only, and every sheet reads StateStore; the only filesystem reads are the
  holiday YAML (through utils.holiday_guard) and the DB file itself.
- RP-S080 FACT, cross-check outside A15 (cited, not owned): core/state_store.py L3194-3215 get_today_closed_pnl sums net_pnl of
  CLOSED/CLOSED_MANUAL trades by the EXIT date = first 10 chars of COALESCE(exit_time, updated_at). So Reconciliation CAPITAL compares
  the ledger with trades by exit date, while the Dashboard drift (RP-S067) uses trades by entry (created_at) date. Two bases. -> AUDIT.
- RP-S081 FACT, schedule (cited): deploy/cron/trading-system.cron L114-115 "7 16 * * 1-5" runs reports/daily_trade_review.py with .env
  sourced, output appended to logs/cron-daily-trade-review.log; config/cron_registry.yaml L556-574 daily_trade_review: 16:07 Mon-Fri,
  critical false, market_day_only true, monitored true, enabled true; comment L556-560 (01-Jul-2026) places it after excursion
  reconstruction 15:50, eod_verify 15:55, wal_checkpoint 16:00 and daily_report 16:05 (daily_report since retired). A declared schedule
  is not proof of a run: runtime UNKNOWN / NOT ESTABLISHED (RP-U00x).
- RP-S082 FACT: reports/output/.gitkeep = one line "# Placeholder for reports output", starts with a UTF-8 byte-order mark.
- Part 6 holds the other reports/ files: reports/crash_test/day5_master_report.md, day6_ct159_final.md, handoff_day5.md,
  reports/weekly_patterns/patterns_2026-06-03.md (dated reports: HISTORICAL/intent read).
- PART 2 COMPLETE (programs): daily_report.py, daily_trade_review.py, signal_status.py, style_constants.py, __init__.py, output/.gitkeep.
