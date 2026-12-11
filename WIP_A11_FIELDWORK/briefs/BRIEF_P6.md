# A11 PART P6 — SLIPPAGE AND SHADOW RECORDS (writer brief; read briefs/BRIEF_COMMON.md first)

Plan Revision 1, section D, part P6: about 1,200 lines (two A11 index files; the cited lines in main.py,
orders/order_placer.py and signals/signal_processor.py stay their owners'). Abbreviations: SR
orders/slippage_recorder.py; ST orders/shadow_tracker.py; OP orders/order_placer.py; MON orders/order_monitor.py; SP
signals/signal_processor.py; ORC orders/order_reconciler.py; EV core/events.py; SS core/state_store.py; SYS
config/system_config.yaml; CL core/config_loader.py. Line ranges are at the baseline; confirm each one before relying
on it.

## Ledger (overrides BRIEF_COMMON section 2)
Read inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt wherever BRIEF_COMMON names the Revision 1 file.
Revisions 1 and 2 are superseded (kept in inputs/superseded/; do not use them). Copy each item's fields from Revision 3
and cite ledger items by their IDs (L1-nnn, L2-nn, FH-nn, R-nn), never by ledger line numbers.

## Scope
1. SR (299 lines; plan annex 1), its 14 functions and methods: the module functions _is_long L40-L41,
   adverse_entry_slip L44-L47, adverse_sl_slip L50-L54, favorable_tgt_slip L57-L61, calc_rr_damage_pct L64-L73,
   get_price_band L76-L92; the class SlippageRecorder L99-L299 with __init__ L103-L114, _on_order_filled L117-L152,
   _record_context L154-L182, _on_position_closed L185-L192, build_trade_slippage_row L194-L244 (decorator L194; the
   annex gives L195) and its nested _pct L220-L221, _enrich_order L247-L286, _fetch_trade L288-L299. Record: the
   construction (main.py L3093-L3101: every argument as main.py passes it, the try around it and what its failure
   leaves); the subscriptions and their dispatch mode (EV's subscribe and publish: the call and the contract relied on,
   at their call sites only); for each handler, the event fields it reads, the store reads (A03's fetch_one and the
   tables it reads), the quote read (A04's get_quote_raw: the call, the arguments, and the return or exception contract
   relied on), the arithmetic (the sign conventions, the price band, the reward-to-risk damage; A09's formulas only
   where called), the rows written (A03's insert_order_execution_log, insert_market_execution_context and
   insert_trade_slippage_log: the call, the columns supplied, and what the store does with a failure, at the call site
   only) and every exception path, including what reaches the publisher.
2. ST (896 lines), its 17 functions and methods: the dataclass Inning L64-L87 (decorator L64; the annex gives L65); the
   class ShadowTracker L94-L761 with __init__ L119-L195, set_instrument_cache L199-L201, is_tracking L203-L219, on_tick
   L221-L265, _on_position_closed L269-L413, _on_eod_complete L415-L461, _start_simulated_inning L465-L532,
   _close_inning L534-L644, _compute_sl_tgt L648-L685, _send_alert L689-L747, _now L751-L755, _today_ist L757-L761;
   the module functions _check_hit L768-L800, _calc_pnl L803-L810, _derive_sl_tgt_from_strategy L813-L861, _parse_ts
   L864-L881, _make_naive L884-L896. Record: the construction (main.py L2945-L2958, every argument as main.py passes
   it and every constructor parameter it leaves at its default), set_instrument_cache (main.py L2961) and the tick
   dispatcher (main.py L2964-L2971: what it passes to on_tick and how it is registered with the live feed; the feed
   itself is A05's); what the `enabled` flag does in each public method and handler; the PositionClosed and
   EodSquareoffComplete handlers (the event fields read, the store reads, the innings started, closed or left open);
   the tick path (symbol resolution, the hit test, the price used); the stop and target derivation (A09's
   calc_sl_price and calc_tgt_price at their call sites only; the strategies source and its fallback); the inning
   writes (A03's insert_inning and update_inning_close: the call, the columns, the predicate, at the call site only);
   the alerts (A14's notifier: the call only) and the effect-telemetry calls (core/effect_telemetry.py, A15's: the
   call and its consequence only); the market-hours and time reads; and every exception path, including what reaches the
   publisher of each event.
3. Events (G26): list every publisher of OrderFilled, PositionClosed and EodSquareoffComplete in non-test code (git
   grep), with file:line and the thread it publishes on, and say for each which SR or ST handler it reaches and in
   which dispatch mode. The publishers' own logic stays their owners' (A10, A11's other parts, A12, A04): pointers
   only.
4. Decisions influenced (G26): what SR and ST records or state feed back into trading decisions. At least: the signal
   processor's call of is_tracking (SP L1976-L2008, called at SP L928, L2048 and L2405: what is_tracking reads and
   returns; the gate's own logic is A06's and A07's); OP's import and use of get_price_band (OP L247, L989: what the
   function returns for each input; OP's use is A10's); and any other non-test reader of SR's functions or ST's
   methods (git grep). Say plainly, with evidence, which records influence no decision.
5. Reachability at the committed configuration: the keys that switch or shape each component (`shadow_tracker`
   SYS L492-L506 and its loader model in CL; `slippage_bands` SYS L712-L718 and its CL default), what each handler and
   is_tracking do with them, and whether each record is written on the committed wiring. Production values are
   UNKNOWN / NOT ESTABLISHED.
6. Writes and status setters in this code (G28 input to P7; A4 input): every row SR and ST write and every status or
   close write on innings, with its predicate or match check (L1-025's innings side), and the source of each written
   figure (the event, the trades row, the broker quote, the tick); where two sources can disagree, record both
   (P7 consolidates G28).
7. Tracking and restart (A3, H31, P6 side): the in-memory state (active innings, last prices, the EOD flag) and the
   durable rows; what __init__ restores at start-up (the EOD flag from eod_squareoff_log) and what it does with
   innings left open by an earlier process (L1-027); P7 consolidates H31 across parts.
8. The A15 boundary: scripts/reconstruct_excursions.py (only whether an A11 record feeds it; not studied); other
   non-test readers of the SR and ST tables found by git grep (ops_dashboard/, ops/, scripts/, ORC) are listed as
   pointers with their owners, not studied.
9. Questions for this code: G26; G28 for their own writes; A3 (shadow tracking); C11 and H29 to H34.

## Leads from the checked parts P1 to P4 (prove every fact again from the code)
- P1: the event bus's dispatch order and the slippage recorder's executor thread (P1-S157, main.py L3095;
  P1/A11_P1_CHECK.md applies).
- P2: the added side of R-38 (get_quote_raw's raw return contract, at OP's _fetch_ltp), P2-S143 (P2/A11_P2_CHECK.md
  applies); P6 answers R-38 first.
- P3: P3's answer to L1-010 covers the smart_tgt_* fields and leaves the shadow tracker's strategy-derived fields
  (ST L144, L327, L666) to P6; L1-025's innings side is P6's (P3 draft, sections 10 and 12).
- P4: the OrderFilled and PositionClosed receivers (SR L113-L114; ST L194, L269), P4-S076 and P4-S114; P4's side of
  L1-048 (the exit-fill path cannot tell a substituted figure), P4-S096 and P4-S097; the unused import at ST L56
  named by A01 M-31 (L1-008, answered by P4), P4-S159 (P4/A11_P4_CHECK.md applies, including its correction to
  P4-S159).
- Two statements of the checked drafts carry reviewer corrections that are applied at assembly, P3-S033 and P4-S145:
  do not rely on their wording.

## Inherited items (ledger Revision 3; answer each item's "A11 receiving-side question")
- Primary (12): L1-017 A03 H-10; L1-018 A03 H-17; L1-019 A03 P-01; L1-021 A03 Q-04; L1-027 A03 Q-25; L1-038 A04
  RD-01; L1-048 A04 MO-05 [P6, P4]; L1-056 A04 CG-26; L1-057 A05 LF-12; L1-069 A06 PQ-12; L1-070 A06 PQ-13; L1-082
  A09 PD-01.
- P6's added side only (another part answers first): L1-010 A02 T-14 [P3, P6] (the shadow tracker's fields);
  L1-025 A03 Q-09 [P5, P6, P3] (the innings setters).
- M1 records (ledger section 7), P6 first: R-02 A03 H-03; R-04 A03 Q-22; R-22 A02 K-60; R-25 A02 K-69; R-34 A03
  Q-44; R-38 A04 RD-34 (P2 adds).
- No M2 pointer is allocated to P6.

## Rules confirmed in Rounds 1 to 4 (apply them to every statement)
1. Absence claims ("no code reads, calls or writes X"): search every form before writing one: attribute access;
   getattr, hasattr or setattr with the name as a string; dictionary reads of configuration (.get("key"), ["key"]) in
   all non-test files, ops_dashboard/, scripts/ and reports/ included; keyword arguments at constructions; SQL text.
   State the scope of the search in the statement.
2. Exclusive claims ("only", "the one", "every", "never"): list every writer, caller or path that the claim covers,
   including event-driven ones (an OrderFilled, PositionClosed or EodSquareoffComplete subscriber writes too), before
   writing it.
3. Conditional actions: when a value is computed and then sent, written or published, name every guard between the
   computation and the call (the `enabled` flag, comparisons with stored state, locks, early returns, market-hours
   checks); do not write "it is written" when a guard can stop it.
4. Labels: what the code text shows (a call, a signature, a raise statement, the except clauses on a path, a literal,
   a wiring argument) is FACT; a consequence that rests only on Python, standard-library or SQLite semantics (a call
   that cannot bind its arguments raising TypeError, float(None), a comparison with None or NaN, naive against aware
   datetimes, binary-float arithmetic and int() truncation, Decimal behaviour) is INTERPRETATION
   (A01_AUDIT_2026-11-05.md section 1.6, L44).
5. KNOWN DEFECT (provisional) only when all four conditions (a) to (d) of the A01 rule (section 1.6, L45-L50) hold;
   state each condition. A case reachable only through an option, protocol or configuration that the committed wiring
   does not select and no documented option sets fails (c) (precedent: A01 C7c); a requirement that the code simply
   does not implement fails (a). If a condition fails, use FACT and INTERPRETATION and say which condition failed.
6. Threads: name the thread on which each path runs, from its caller chain (the main thread at start-up; the
   publisher's thread for a synchronous subscriber; the subscriber's own executor for an asynchronous one; the live
   feed's callback thread for ticks).
7. Exceptions: follow every escaping exception to the handler that finally catches it (for example the try around
   SR's construction in main.py, the live feed's callback handler, or EventBus.publish's collect-and-raise,
   EV L325-L345, and what the publisher then does) and record what is lost on the way. Check which classes each
   handler catches: the rate limiter's acquire, outside the adapter's try, raises BrokerRateLimitError (a BrokerError)
   on capacity or timeout and, once the shutdown event is set, RateLimitAbortedError (a TradingSystemError, not a
   BrokerError) (broker/rate_limiter.py L177-L246; core/exceptions.py L243, L284).
8. Line references and names: cite the line of the test, call or statement itself, not the comment above it; a range
   starts at the decorator, if any, and ends at the last line of the body. Give a file's full path, or one of the
   abbreviations above, at every mention, and keep a path on one line. Check every cross-reference to another
   statement before saving it.
9. Paper mode: a paper-only behaviour is out of scope (Document 08, section 2): name it where met in one line and do
   not trace it.

## Output
/home/user/a11_fieldwork/P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md, with numbered statements P6-S001,
P6-S002 ..., each labelled and with file:line evidence. Sections:
1 construction, wiring and reachability of the recorder and the tracker at the committed configuration;
2 the slippage recorder: subscriptions, the OrderFilled path, the quote read, the PositionClosed roll-up, the
  arithmetic and the rows written;
3 the shadow tracker: subscriptions, the PositionClosed path, ticks and the hit test, inning start and close, the EOD
  completion, the stop and target derivation, alerts;
4 events: every publisher reaching these handlers, the thread and the dispatch mode (G26);
5 decisions influenced: is_tracking at the signal processor, get_price_band at OP, any other reader (G26);
6 writes and status setters in this code, their predicates and the sources of each written figure (G28 input; A4
  input);
7 tracking and restart (A3, H31, P6 side);
8 the configuration keys read (H29: key, reader file:line, code default or fallback, committed value where quoted,
  production value UNKNOWN / NOT ESTABLISHED);
9 locks, threads, callbacks and errors for this code (H30, H32), and precision and invalid values (C11);
10 the A15 boundary;
11 inherited items and M1 records (ID -> statements);
12 UNKNOWNs (H34) and points for the AUDIT (no ISSUE or MATCH classification);
13 boundary pointers met (A01 to A10, A12 to A15; and P1 to P5, P7 inside A11) and scope questions.
Save, log and back up after every section and sub-section, and at least every 15 minutes.
