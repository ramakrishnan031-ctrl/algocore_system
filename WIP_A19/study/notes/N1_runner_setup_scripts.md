# N1 runner, set-up, scripts (read in full, 27-Dec-2026)
(run_tests, requirements-dev, conftests, sim_kite: see group-1 notes in summary; places: run_tests.py L17-21; conftest L58-109 L149-209 L257-338 L359-403 L406-487; integration/conftest L198 L204 L226 L298 L340-345 L399-414.)
## scripts/test_webhook.py (13)
- Flask app, /health answers ok,port 5000,test_mode True; binds all interfaces, port 5000 (L7-13). No check. Not a pytest test (outside tests/). "bypasses holiday guard for connectivity testing" L1. Same port as the service.
## scripts/load_test_signals.py (332)
- Doc: "Starts a mock webhook server internally (or targets a running instance)" L6-8. Code: no server; always posts to --target, default http://localhost:5000 (L52, L95-105, L179-190).
- Payload = 12 real scanner names, 20 real symbols, prices 100-149, trigger time now (L54-66, L85-92, L184). Nothing marks it as a test; no confirm flag, no market-hours check; only text "Do NOT run against production VM during market hours" L28. So on a running service the signals are ordinary signals (INTERPRETATION; whether run: UNKNOWN).
- Checks L235-256: burst >=50 HTTP 200 and p95<=5000 ms; sustained >=80% 200; overflow >=1 503. HTTP 200 only: refused/duplicate stocks are answered 200 too (A06), body kept but never looked at (L117). Pairs symbol/scanner repeat after 60 (lcm 20,12), so 100/200/250 signals hold <=60 distinct pairs per slot.
- overflow: 200 signals, the 503 threshold is 240 waiting (A06 WD-10), <=60 distinct => assertion cannot be met by queue depth from an empty queue (INTERPRETATION on A06's record).
- Report dir reports/load_test, run in dry-run returns 0 w/out report. Token on command line -> URL (L98-99).
- 0 = transport failure counts as status 0 (L137).
## scripts/replay_signals.py (243)
- Doc RP1 "Read-only: NO database writes" L16; code opens StateStore(Path(db)) L185, default the live DB L227 => A03 D-03/D-05: creates/migrates/schema at open. Contradiction.
- RP2 "Uses same screener/sizer logic as live (parity)", "same formula as live sizer" L17, L133. Code: reads the STORED screener score, compares with min_score (L106-131), no row -> tier MEDIUM and goes on; sizing = fixed capital 100000, 1 % risk, floor, lot; margin = qty*price/5 (L151-163). No PositionSizer, no caps, tier unused, SL = trigger price*(1-sl_pct); no kill/risk/capital. So WOULD_TRADE != live.
- sl_pct 0 (ATR strategies allowed) -> distance 0 -> "SL distance too small" REJECTED (L138-149).
- DATE(received_at) on IST offset text = UTC date (A03 R-12) L47.
- Output replay_<from>.csv; no signals => no file.
## scripts/t2_cnc_gtt_realtest.py (606): REAL orders
- Gate: confirm flag + 09:15-15:30 clock only, no weekday/holiday (L122-125, L558-566). Default account = an account identifier literal L544 (and L48): type/location only.
- "Whether this script ever passed is NOT recorded here" L7-8. Doc L26 "no failure path leaves a naked or unprotected CNC position"; L30 "GTT is deleted ONLY when the position is confirmed FLAT"; L33-34 "actual broker net qty, so it can never accidentally go short"; "never imported" L12 (two unit tests import it).
- (b1) _net_qty returns 0 on any error (L300-310) -> ensure_flat "already flat" True (L316-318) -> finally deletes the GTT (L425-433): a failed positions read = held position, GTT deleted, no alert (log.info).
- (b2) BUY not terminal after 12 polls (24 s) -> treated as held (L368), GTT for full qty; never cancelled anywhere (no cancel_order call in the file); ensure_flat held 0 -> flat -> GTT deleted, BUY still working -> later fill unprotected.
- (b3) square SELL not COMPLETE (OPEN) -> flat False -> ensure_flat sees held -> second SELL, first not cancelled (L411-425, L316-323).
- (b4) reads positions "day" row, first match on symbol, product not looked at (L304-307), while the text says net.
- (b5) close-overnight: SELL without looking at holding or at whether GTT fired; GTT still live during SELL (L439-460).
- place_for_fill failure after BUY -> exception -> finally ensure_flat OK (matches text).
- P2 check: broker_ok two legs, SELL, CNC, qty; triggers not compared though doc PASS CRITERIA says "[SL,TGT] ascending" (L65-66, L390-393; comment L101-104 admits).
- dry run: paper adapter; still loads token file and calls real LTP (L160, L474-476); "touches no live DB" holds; throwaway dirs data_store/t2_proof_* never removed.
- isolation guard L193-204 good.
