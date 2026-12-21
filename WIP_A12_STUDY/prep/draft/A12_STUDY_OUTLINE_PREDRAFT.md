# A12 STUDY outline — PRE-DRAFT (work area only; not a record; adapt to ChatGPT's A12 direction)
Model: A10 STUDY sections 1-13. Source 970aabf, read-only clone. Labels per Doc 04/06. Statement IDs per evidence file (Sx-Snnn).
## Planned evidence files (evidence/ subfolder; names to confirm)
- E1 A12_SOURCE_FILE_INVENTORY_<date>.md — 13 files, lines/defs (tool output), function map (from map/functions_970aabf.txt).
- E2 A12_PRIOR_TOPIC_HANDOFFS_<date>.md — 34 OIR entries owned by A12 + 20 mentioning it (N11); A11 P7-S044 rows 1-14, P7-S046, XF-09, LC-08/09/11, A11-03, A11-U-05 (N10); A10 STUDY 6.2 pointers; A04 broker protocol pointers.
- E3 A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_<date>.md — N1, N2, N3 timing; the day's close timeline (15:00 entry_end, 15:03/15:06 MIS checks, 15:09 cutoff, 15:15 force close + soft kill, 15:15 eod_entry_cutoff, 15:17 EOD, 15:30 close, 15:45/15:50/15:55/15:58 crons, 17:35 service end); broker timing sources (N9).
- E4 A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_<date>.md — N4-N7 (cycle order; CHECK1-9, stuck EXITING, G3, G5b, duplicates, MTM, in-flight recovery boundary); closure_classifier + closure_source (N3).
- E5 A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_<date>.md — N8 scripts + schedule; blocklist next-session; startup sweep/reconcile order (main 3866/3880/3886-3893/3961); kill state after EOD.
## STUDY sections
1 Purpose, scope, exclusions/boundaries (A04 protocol, A03 persistence, A11 per-position exits, A13 kill/halt, A16 schedule declarations, A08/A09 capital — G3/CHECK7 at interface), baseline, method (lean D-61), runtime evidence limit, labels, where the direction's questions are answered, security restriction (credential files named by type/location only: accounts.csv, .env, token file, Telegram env names).
2 A12 in brief (the close timeline; who acts on what).
3 Session-close timeline and configuration (trading_hours, eod_squareoff, mis_squareoff_*, circuit_breaker.force_close_time, order_reconciler, eod_reconcile, eod_cleanup; cron registry + crontab).
4 MIS auto-square-off (orchestrator passes, candidates, cancel/verify/exit/restore, market protection, state in memory, notifier, no local rows; timing module invariant; blocklist).
5 EOD square-off (check_and_fire/fire_now/_fire sequence, soft kill/resume, Pass 1 cancels, Pass 2 exits LIMIT_THEN_MARKET, phase-2 promotion, residual sweep, failure marking, recovery of IN_PROGRESS/no-row, summary, reset_daily_pnl, WAL).
6 Reconciler cycle (threads, start, poll, order of checks, error policy RC11/RC12, reconciliation_log).
7 Closure: CHECK1 manual close, classifier ladder, closure_source vocabulary, exit price resolution, orphan-leg cancel, stuck EXITING, capital release, PositionClosed.
8 Broker-state checks: CHECK2 human/oversell, CHECK3, CHECK4 partial, CHECK5 qty drift, CHECK6 orphan entries (FIX-B), CHECK9 naked + emergency close, G5b, duplicate exits, CHECK8, MTM; G3/CHECK7 at the capital interface; in-flight recovery (A10 boundary, interaction only).
9 EOD scripts and reconciliation reports (reconcile_positions, eod_cleanup, eod_verify, eod_broker_reconcile, reconcile_pnl un-cronned, backfill W8 one-shot).
10 Residual positions and the next-session handoff (carried CNC, blocklist TTL, kill state after EOD, startup sweep and reconcile order, IN_PROGRESS recovery).
11 Handoffs received and given (A11 P7-S044 answers; A04/A03/A13/A16 pointers).
12 Configuration consumed (table).
13 Concurrency and restart (threads: eod_squareoff_poll, mis_autosquareoff_poll, order_reconciler_poll, order monitor, daily-loss caller; cron processes concurrent with the service).
14 Inherited items and OIR entries (summary). 15 Intent sources (summary; no comparison). 16 UNKNOWN / NOT ESTABLISHED (consolidated: runtime occurrence of every race; whether backfill W8 ran; broker CAS timing in 2026; Kite market-protection rule start date; position/holdings semantics for carried CNC). 17 Points for the AUDIT (consolidated, no classification: leads in N1-N9). 18 Evidence index.
