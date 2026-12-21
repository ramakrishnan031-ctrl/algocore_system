# A11 evidence: protection failure, retries and emergency exit (part P2)

**Status:** APPROVED — evidence for the A11 STUDY, approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60)
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: assembled from part P2 of the A11 fieldwork under D-52 D4. The part was written by one read-only helper (Round 1, run 2, 11-Dec-2026) and checked statement by statement against the baseline by a second read-only helper (Round 2, run 4, 11-Dec-2026); Claude's Round 2 E4 resolution record resolved the check. 210 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 193 as written; 17 in corrected form, with the draft wording kept below as "Draft wording:" (for lists, only the changed lines): the 16 statements with a CORRECTED verdict carry the marker "(corrected at check: P2 CHECK A, P2-Snnn)", and P2-S139 carries "(corrected at E4: Round 2 record, section 6, S139, correction added by Claude)" (the check had confirmed it). 4 items that the check found missing, adopted by the Round 2 record, are carried under their own IDs in the section they belong to, marked "(added at check: P2 CHECK section B)" (P2-M01, P2-M02, P2-M04, P2-M05). Not adopted: P2-M03 (the exit-retry queue in paper mode), not carried: paper mode is out of scope (Round 2 record, section 7, M03; Document 08, section 2). Removed: the check's paper-mode note at P2-S088 (its Check line; Round 2 record, section 7); the statement is unchanged. Section 11's ledger citations by Revision 1 line are replaced by item IDs and ledger tables, L1-090's Classification, Status and Treatment and R-49's owner text are ledger Revision 3's, and the FH-11 range is Revision 3's (Round 2 record, sections 6 and 8). Total: 214 statements. Nothing dropped, merged or renumbered. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): P2-S044 gains its E4 marker and Resolution line (F-03); the paper-mode sentences of P2-S143, P2-S161 and P2-S164 are not carried (Live-only; F-11), each with a Resolution line and its draft wording; section 13.2 gains a treatment line for SQ-1 and SQ-2 (F-17). Now 190 as written and 20 in corrected form; 214 statements. Approved by Rama on 2026-12-21 with the A11 topic package (Decision Register, D-60): status marked APPROVED; content unchanged.
**Purpose and scope:** Part P2 of the A11 STUDY fieldwork (part plan, section D, P2; D-52 D1): orders/tgt_retry_manager.py (all 15 functions); LIM TgtOnlyResult (FH-11, P2 side) and LIM `_circuit_limits` at its caller LIM L557 (FH-12, P2 side); OP `_verify_exits_placed` at its caller OP L3763 (FH-14, P2 side); OP `_cancel_broker_orders` at its calls OP L2753, L2776, L3698 and L3856 (FH-17, P2 side); OP `retry_tgt_for_trade` (FH-18); FEE `place_deferred_tgt_only` (FH-19); LIM `place_tgt_only` (FH-20); the exit-retry state (FH-21); OP `_add_to_exit_retry` (FH-22), `_on_ltp_tick_for_retry` (FH-23), `_retry_limit_triple_exits` (FH-24), `_is_ltp_validation_error` (FH-25); OP `_fire_hard_kill_for_unprotected_position` (FH-26: the call and its consequence; the kill switch itself is A13's); OP L3817-3829 (FH-27) and L3831-3858 (FH-28); OP `_emergency_market_exit` with `_fetch_ltp` and `_tick_for` (FH-29); FH-35 where used; FH-36 cited only. Questions B7 (failure paths), C10 (re-placement), D15 (the emergency exit's side), E19, E20 (the retry side), A3 (the exit-retry map); C11 and H29 to H34. Ledger items, primary (11): A01 C11, B-36; A03 P-05; A04 PR-10, PR-11; A05 IN-07, LF-13, LF-17; A09 GA-02; A10 AL-09, AX-09.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 11-Dec-2026 from the local read-only clone by static reading only; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` (D-07), none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `1c164c94082b37d2eb473807416bcba953c5b878` (written `1c164c9`), read only.
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`); the other A11 evidence files (listed in the STUDY, section 20), in particular `A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md` (P1), `A11_SOURCE_FILE_INVENTORY_2026-12-12.md` and `A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md`; the Decision Register, D-07, D-17, D-21, D-25, D-42, D-48 B1/B2, D-49, D-52 (D1 to D5); the Master System Investigation Index, entries A04, A05, A10 to A13; Documents 06, 07 and 08; the approved A01 to A10 records (cited by ID).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed. Paths are at the
  baseline, relative to the legacy repository root.
- **Abbreviations:** TRM orders/tgt_retry_manager.py; OP orders/order_placer.py; FEE orders/full_entry_engine.py; LIM
  orders/order_protocol_limit.py; OM orders/order_manager.py; SS core/state_store.py; MW core/market_windows.py; KS
  capital/kill_switch.py; CL core/config_loader.py; SYS config/system_config.yaml; ZA broker/zerodha_adapter.py; ORC
  orders/order_reconciler.py. "L123" alone means a line of the file named at the head of that sub-section.
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION,
  written in brackets after the statement ID. No statement in this file carries KNOWN DEFECT (provisional) or OPEN
  QUESTION (Round 2 record, section 10: none of the tests made in P2 supports the label).
- **A10 records** are leads only ("lead: A10 <ID>"; A10 statements always with their topic, "A10 P5-S009"); every fact
  is proved from the baseline with file:line. Where a statement compares code with a comment or docstring, the
  comparison is recorded as a fact or a point for the AUDIT, never as ISSUE or MATCH. No V2 design, no recommendation,
  no fix.
- **Ledger items** are cited by ID (L1-nnn, L2-nn, FH-nn, R-nn) and ledger table; never by ledger line.
- **How the check is shown (statement format):** every draft statement is followed by "Check (P2 CHECK A): <VERDICT> —
  <the check's note, verbatim>". A corrected statement shows its final text, the marker line "(corrected at check: P2
  CHECK A, P2-Snnn)" or "(corrected at E4: Round 2 record, <point>)", then the Check line, then, where the record adds
  to, narrows or departs from the check, "Resolution (Round 2 record, <section or point>): <what it decided>", then
  "Draft wording:" with the writer's text quoted (for lists, "Draft wording (changed lines):"). A CONFIRMED statement
  shows the draft text and its Check line. An item that the check found missing carries its check ID and "(added at
  check: P2 CHECK section B)", then a "Resolution" line from the Round 2 record.
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md` (SHA-256
  `9bdb348787715c30687aaa1c1efa75c1ed2cebfcf605116141e8b37bc5715393`), its check `A11_P2_CHECK.md` (SHA-256
  `cfc076f6e9da6b256045b12763609069ae805d69c37a264888d35b346edbba67`) and Claude's
  `A11_ROUND2_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt` (SHA-256
  `e9db97db06f5f4cc18ec12cd0561555f80e941190894d38c0413e319bf3066e4`); the inherited-handoff ledger, Revision 3
  (`A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt`).

## 1. The TGT-retry manager (construction and wiring, thread and schedule, selection, retry, backoff, exhaustion, flag writes, time rules, alerts, health)
Statements P2-S001 to P2-S046. File: TRM, 394 lines, 15 functions (plan annex 1).

### 1.1 Construction and wiring (A01: call sites only)
- P2-S001 [FACT] TRM defines one class, TGTRetryManager (TRM L50-394). __init__ (L53-98) takes keyword-only
  arguments: state_store, order_placer, notifier=None, kill_switch=None, logger=None, poll_interval_sec=30,
  max_attempts=5, backoff_base_sec=30, enabled=True, mode="LIVE", market_hours_guard=True, crash_alert_threshold=3,
  crash_realert_interval_sec=3600 (L53-69).
  Check (P2 CHECK A): CONFIRMED — TRM L50-394, L53-69: class, keyword-only signature and defaults as stated.
- P2-S002 [FACT] The constructor clamps poll_interval_sec, max_attempts and backoff_base_sec with max(1, int(...))
  (L78-80) and the two crash-alert values the same way (L90-91); enabled is coerced with bool() (L81); mode and
  market_hours_guard are stored as given (L82-83). It resolves the effect-telemetry counter "tgt_retry" (L76;
  core/effect_telemetry.py L102-115), and creates a threading.Event, an empty thread slot and a non-reentrant
  threading.Lock named _cycle_lock (L96-98). The constructor makes no database, broker or network call (L70-98).
  Check (P2 CHECK A): CONFIRMED — TRM L78-83, L90-91, L96-98; L76 handle() only creates or returns an in-memory counter under a module lock (core/effect_telemetry.py L102-114); no store, broker or network call in L70-98.
- P2-S003 [FACT] main.py builds the one instance inside _main_locked (def at main.py L2193): tgt_cfg =
  app_config.system.tgt_retry (main.py L3143); TGTRetryManager(state_store=store, order_placer=order_placer,
  notifier=notifier, kill_switch=kill_switch, logger=get_logger("tgt_retry_manager"), poll_interval_sec,
  max_attempts, backoff_base_sec and enabled from tgt_cfg, mode=mode_label) (main.py L3144-3155). It passes no
  market_hours_guard, crash_alert_threshold or crash_realert_interval_sec, so the code defaults True, 3 and 3600 apply
  (TRM L66-68). The objects passed are built at main.py L2233 (StateStore), L2243 (KillSwitch), L2628
  (TelegramNotifier) and L3061 (OrderPlacer).
  Check (P2 CHECK A): CONFIRMED — main.py L2193, L3143-3155; L2233, L2243, L2628, L3061; the three omitted parameters keep TRM L66-68.
- P2-S004 [FACT] mode_label is str(args.mode or "live").upper() (main.py L2241, refreshed at L2645). The manager uses
  self._mode only inside alert titles (TRM L153, L206, L338, L368). TRM has no paper or live branch (L1-394); its
  docstring says "no paper/live special-casing here" (L31-32).
  Check (P2 CHECK A): CONFIRMED — main.py L2241, L2645 (the constructor at L3154 runs after the refresh); self._mode only in TRM L153, L206, L338, L368; docstring L31-32.
- P2-S005 [FACT] Start: main.py L3977 calls tgt_retry_manager.start() after signal_processor.start() (L3974),
  entry_gate.start() (L3975) and smart_tgt.start() (L3976). Stop: _shutdown (def main.py L1599; parameter L1613)
  calls tgt_retry_manager.stop() inside a try whose exception is logged as "tgt_retry_manager.stop error" (main.py
  L1756-1760); the shutdown call passes the instance at main.py L4265 (call L4252-4277). Health: main.py passes
  tgt_retry_manager.health_snapshot as tgt_retry_provider to start_healthcheck_server (main.py L4074-4082, at L4080).
  Check (P2 CHECK A): CONFIRMED — main.py L3974-3977; L1599, L1613, L1756-1760 (inside `if tgt_retry_manager is not None`); L4252-4277 with L4265; L4074-4082 with L4080.

### 1.2 Thread and schedule (H30)
- P2-S006 [FACT] start() (TRM L102-120): if not enabled it logs "tgt_retry_manager.disabled" and returns without a
  thread (L103-105); if a thread exists and is alive it returns (L106-107); otherwise it clears the stop event and
  starts a daemon threading.Thread named "tgt-retry-manager" with target _loop (L108-112), then logs
  "tgt_retry_manager.started" with the three schedule values (L113-120).
  Check (P2 CHECK A): CONFIRMED — TRM L103-120.
- P2-S007 [FACT] _loop (TRM L129-138) repeats while the stop event is not set: run_once(); an Exception goes to
  _record_cycle_failure (L134-135), otherwise _record_cycle_success runs (L136-137); then it waits on the stop event
  for poll_interval seconds (L138). The first cycle runs as soon as the thread starts (L130-133). Only Exception is
  caught (L134); a BaseException that is not an Exception would end the thread.
  Check (P2 CHECK A): CONFIRMED — TRM L129-138; `except Exception` only (L134).
- P2-S008 [FACT] stop() (TRM L122-127) sets the stop event, joins the thread for at most 5.0 s if it is alive, and sets
  the thread slot to None whether or not the join finished.
  Check (P2 CHECK A): CONFIRMED — TRM L122-127.
- P2-S009 [INTERPRETATION] If stop() is called while a cycle is inside retry_tgt_for_trade (which makes broker calls,
  section 2) for longer than 5 s, stop() returns while the daemon thread is still finishing that cycle; the thread
  leaves at the next loop test (TRM L131), and as a daemon thread it does not hold the process open (L110). Whether
  this happened at runtime is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION is the right label. Precision: the stop event is not tested inside a cycle (TRM L301-322), so the thread finishes every remaining candidate of that cycle before the loop test at L131.
- P2-S010 [FACT] run_once (TRM L260-267) takes _cycle_lock without blocking; if the lock is held it returns [] at once
  (L262-263), and _loop counts that as a clean cycle (L136-137). The only non-test caller of run_once is _loop (TRM
  L133; a git grep of the non-test Python files found no other caller).
  Check (P2 CHECK A): CONFIRMED — TRM L260-267; git grep (non-test .py, D-07 exclusions): the only `.run_once(` call on this class is TRM L133 (regime/runner.py L82 is another class's own method).

### 1.3 Per-cycle guards: kill switch and market hours (time rules; ledger L1-001 and L1-006)
- P2-S011 [FACT] When a kill switch was given, _run_once_locked first calls self._kill_switch.is_active() with no
  argument (TRM L273-276); True ends the cycle with an empty list (L276); an exception from the call is swallowed and the
  cycle continues ("fail-open", L277-278).
  Check (P2 CHECK A): CONFIRMED — TRM L273-278.
- P2-S012 [FACT] (A13 contract relied on; call only) KillSwitch.is_active(intent="entry") (KS L510) returns True for
  SOFT_KILL or HARD_KILL when the intent is "entry" or "any" (KS L519-520) and True only for HARD_KILL when the intent is
  "exit" (KS L521-522). The manager passes no intent, so the default "entry" applies and the cycle is skipped under
  SOFT_KILL as well as HARD_KILL.
  Check (P2 CHECK A): CONFIRMED — KS L510-526 (L519-522); A13 contract cited at the call only.
- P2-S013 [INTERPRETATION] TRM's docstring says the manager "Skips while the kill switch is active (a flatten is in
  progress, not a target)" (TRM L29-30); the code also skips under SOFT_KILL, for which the kill switch's own docstring
  says "soft_kill allows exits" (KS L515). Recorded for the AUDIT; no classification.
  Check (P2 CHECK A): CONFIRMED — TRM L29-30 against KS L515; INTERPRETATION correct; no classification made.
- P2-S014 [FACT] The market-hours guard: now = now_ist() (TRM L282), which returns datetime.now(tz=IST), a tz-aware
  +05:30 value (core/time_authority.py L58-59, L94-99). When market_hours_guard is True and
  is_within_market_hours(now.time(), DEFAULT_MARKET_OPEN, DEFAULT_MARKET_CLOSE) is False, the cycle returns an empty
  list (TRM L287-290). The manager imports only these three names from MW (TRM L41-45).
  Check (P2 CHECK A): CONFIRMED — TRM L282, L287-290, L41-45; core/time_authority.py L58-59, L94-99.
- P2-S015 [FACT] is_within_market_hours (MW L263-266) returns open_t <= now_t <= close_t: a time-of-day comparison with
  both bounds inclusive; DEFAULT_MARKET_OPEN is time(9, 15) and DEFAULT_MARKET_CLOSE is time(15, 30) (MW L25-26). The
  manager passes the time of day of an IST-aware datetime (now.time()), so the wall-clock value compared is IST.
  Check (P2 CHECK A): CONFIRMED — MW L263-266, L25-26. now.time() is naive but its wall clock is IST.
- P2-S016 [FACT] The shared derivation, MarketWindows.is_market_open (MW L132-141), returns False on a weekend or a
  configured holiday (is_trading_holiday, MW L93-106), uses a special session's times for that date (MW L75-91, L139)
  and tests market_open <= t < market_close (MW L141). main.py builds the shared instance from the configured
  trading_hours, holidays and special sessions (main.py L2317-2329). The TGT-retry manager is given no MarketWindows
  instance (main.py L3144-3155) and does not import the class (TRM L41-45).
  Check (P2 CHECK A): CONFIRMED — MW L132-141, L93-106, L75-91; main.py L2317-2329. Note: the special-session lookup is the call at MW L140 (L139 is `t = now.time()`); the helper L75-91 cited beside it holds the logic.
- P2-S017 [FACT] Differences of the manager's rule from the shared derivation, from the code: (a) no weekend or holiday
  test: on a Saturday, a Sunday or a configured holiday, a cycle between 09:15:00 and 15:30:00 IST passes the guard
  (TRM L287-290; MW L263-266); (b) no special-session substitution: a special session outside 09:15-15:30 is outside
  the manager's window (SYS L116-121 holds only a commented example, so no special session is committed); (c) the close
  bound is inclusive, so only the instant 15:30:00.000000 differs from is_market_open's half-open interval; (d) the
  bounds are the module constants, not the configured trading_hours.market_open and market_close (committed "09:15"
  and "15:30", SYS L103-104; loader defaults "09:15" and "15:30", CL L92-93): at the committed values the bounds are
  equal, and a changed trading_hours setting would not reach the manager.
  Check (P2 CHECK A): CONFIRMED — (a) to (d) hold from TRM L287-290 and MW L132-141, L263-266; SYS L103-104; CL L92-93. Note: the commented example spans SYS L116-122 (the key at L117 carries no value).
- P2-S018 [FACT] Outside the window the loop neither stops nor sleeps longer: the cycle returns [] (TRM L290), _loop
  counts it as a clean cycle (L136-137) and waits one poll interval (L138). Outside the window no candidate is read, no
  attempt is made or counted and no flag is written (L287-293).
  Check (P2 CHECK A): CONFIRMED — TRM L287-293, L136-138.
- P2-S019 [INTERPRETATION] The backoff clock (tgt_last_retry_at) keeps running outside the window, so a candidate that
  becomes due after 15:30 is attempted at the first cycle after 09:15 on the next day on which the process runs, if its
  trade is still OPEN or PARTIAL then (TRM L248-258, L306; SS L1695-1696). Whether the process runs across days or on
  non-trading days is UNKNOWN / NOT ESTABLISHED (A01 runtime).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION; TRM L248-258, L306; SS L1695-1696 (the flag must also still be set). Runtime part correctly UNKNOWN.
- P2-S020 [FACT] (ledger L1-006) The TGT-retry manager is not a caller of the MarketWindows class: it calls the module
  function is_within_market_hours with the time of day of now_ist(), an IST-aware value (P2-S014). No other P2 code
  calls MarketWindows or is_within_market_hours: in OP the only use is the entry cut-off check in A10's place path
  (OP L1076-1077, which passes now_ist()), outside P2's functions; LIM and FEE have none (grep of the three files).
  Check (P2 CHECK A): CONFIRMED — grep: OP's only MarketWindows use is L1076-1077 (is_past_eod_entry_cutoff(now_ist())) in A10's place path; none in LIM or FEE.

### 1.4 Candidate selection (A03: reads and predicates)
- P2-S021 [FACT] The candidate read is self._store.get_tgt_retry_candidates() (TRM L293): SELECT trade_id, symbol,
  tgt_retry_count, tgt_last_retry_at FROM trades WHERE needs_tgt_retry = 1 AND status IN ('OPEN', 'PARTIAL') ORDER BY
  tgt_last_retry_at (SS L1687-1699). There is no filter on date, product, protocol, broker state or kill state.
  Check (P2 CHECK A): CONFIRMED — SS L1687-1699.
- P2-S022 [FACT] An exception from the candidate read is caught, logged as ERROR "tgt_retry_manager.candidate_query_failed"
  and the cycle returns [] (TRM L292-299). No exception then reaches _loop, so _record_cycle_success runs, resets the
  consecutive-failure count and stamps last_clean_cycle_at (L136-137, L160-162): a persistent read failure gives one
  ERROR log per cycle, no crash-loop alert, and health_snapshot keeps reporting "running" (L222-231).
  Check (P2 CHECK A): CONFIRMED — TRM L292-299, L136-137, L160-162, L222-231. The ERROR log carries the error text only (no traceback).
- P2-S023 [FACT] For each candidate, in the order read: trade_id, symbol, retry_count = int(tgt_retry_count or 0) and
  last_retry_at = tgt_last_retry_at (TRM L301-305); the due test _is_due(retry_count, last_retry_at, now) (L306) uses
  the single now read at the start of the cycle (L282) for every candidate.
  Check (P2 CHECK A): CONFIRMED — TRM L301-306, L282.
- P2-S024 [FACT] The flag is set by StateStore.mark_needs_tgt_retry: UPDATE trades SET needs_tgt_retry = 1,
  tgt_retry_count = 0, tgt_last_retry_at = now, updated_at = now WHERE trade_id = ? (SS L1639-1656). Its callers are
  (a) OP._persist_sl_only_protected after the SL-only position is persisted (OP L2614-2629; P1's FH-13; a failure is
  logged as WARNING "order_placer.tgt_retry_flag_failed" and the path continues, OP L2625-2629), and (b) A12's
  reconciler recovery step "Owe a TGT -> flag TGTRetryManager" (ORC L4458-4463; A12; pointer only). The manager never
  sets the flag: its only flag writes are clear_needs_tgt_retry (TRM L330, L348, L358) and bump_tgt_retry (L356).
  Check (P2 CHECK A): CONFIRMED — SS L1639-1656; OP L2614-2629 (mark at L2620, WARNING L2625-2629); ORC L4458-4463 (call L4461). git grep: these two are the only non-test callers. TRM writes only L330, L348, L356, L358.

### 1.5 What is retried, and the backoff (E19)
- P2-S025 [FACT] _backoff_for(retry_count) returns backoff_base * 2 ** max(0, int(retry_count)) (TRM L244-246).
  _is_due returns True when last_retry_at is empty or None (L251-252) or cannot be parsed by datetime.fromisoformat
  (ValueError or TypeError, L253-256); otherwise it returns (now - last).total_seconds() >= _backoff_for(retry_count)
  (L257-258). The subtraction at L257 is outside the try.
  Check (P2 CHECK A): CONFIRMED — TRM L244-258; L257 is outside the try (L253-256).
- P2-S026 [FACT] Both writers of tgt_last_retry_at store datetime.now(_IST).isoformat(), which carries the +05:30 offset
  (SS L67, L70-74, L1650 with L1654, L1676 with L1680), and now is tz-aware (TRM L282), so L257 subtracts two aware
  datetimes. INTERPRETATION (Python datetime semantics): a naive stored value would raise TypeError at L257, which
  nothing in _run_once_locked catches; the cycle would end through _loop's handler (L134-135). A git grep of the non-test code found no other writer of
  tgt_last_retry_at (SS L1650, L1676 only; the schema column is TEXT, NULL by default, core/schema.sql L200).
  (corrected at check: P2 CHECK A, P2-S026)
  Check (P2 CHECK A): CORRECTED — Label only; the facts are right: SS L67, L70-74, L1650 with L1654; for bump_tgt_retry the parameters are at SS L1680 (L1679 is the closing quotes); core/schema.sql L200. The only other non-test mention, core/migrations.py L49-51, is a table rebuild that copies existing values and gives the new column its DEFAULT (NULL); it writes no new value. The clause on a naive stored value (TypeError at TRM L257) is a hypothetical resting on Python datetime semantics: INTERPRETATION under the A01 AUDIT 1.6 convention, as the draft itself labels P2-S092 and P2-S200; the rest is FACT.
  Draft wording:
  > - P2-S026 [FACT] Both writers of tgt_last_retry_at store datetime.now(_IST).isoformat(), which carries the +05:30 offset
  > (SS L67, L70-74, L1650 with L1654, L1676 with L1679), and now is tz-aware (TRM L282), so L257 subtracts two aware
  > datetimes. A naive stored value would raise TypeError at L257, which nothing in _run_once_locked catches; the cycle
  > would end through _loop's handler (L134-135). A git grep of the non-test code found no other writer of
  > tgt_last_retry_at (SS L1650, L1676 only; the schema column is TEXT, NULL by default, core/schema.sql L200).
- P2-S027 [FACT] Schedule at the committed values (backoff_base_sec 30, max_attempts 5, poll_interval_sec 30; SYS
  L486-490): the flag stamps tgt_last_retry_at = now with count 0 (SS L1649-1650), so attempt 1 is due 30 s after the
  flag (30 * 2**0); each counted attempt stamps now and the new count n (SS L1673-1679), so attempt n+1 is due 30 * 2**n
  s after attempt n: 60, 120, 240 and 480 s; the fifth counted attempt makes the count 5 and gives up (TRM L356-358).
  The waits derived from the code are 30, 60, 120, 240 and 480 s; the texts state "30/60/120/240/480" (TRM L26-27; CL
  L1934 (docstring) and L1940 (comment); SYS L490). Real attempt times are rounded up to the 30 s poll (TRM L138) and depend on cycle duration, which
  is UNKNOWN / NOT ESTABLISHED.
  (corrected at check: P2 CHECK A, P2-S027)
  Check (P2 CHECK A): CORRECTED — The schedule is right (SS L1649-1650, L1673-1680; TRM L244-258, L356-358; attempts due 30, 60, 120, 240 and 480 s after the previous stamp; the fifth counted attempt gives up). The cited loader line is wrong: CL L1938 is `poll_interval_sec: int = 30`; the "30/60/120/240/480" text is at CL L1934 (docstring) and CL L1940 (comment). TRM L26-27 and SYS L490 are right. Label FACT stands.
  Draft wording:
  > - P2-S027 [FACT] Schedule at the committed values (backoff_base_sec 30, max_attempts 5, poll_interval_sec 30; SYS
  > L486-490): the flag stamps tgt_last_retry_at = now with count 0 (SS L1649-1650), so attempt 1 is due 30 s after the
  > flag (30 * 2**0); each counted attempt stamps now and the new count n (SS L1673-1679), so attempt n+1 is due 30 * 2**n
  > s after attempt n: 60, 120, 240 and 480 s; the fifth counted attempt makes the count 5 and gives up (TRM L356-358).
  > The waits derived from the code are 30, 60, 120, 240 and 480 s; the texts state "30/60/120/240/480" (TRM L26-27; CL
  > L1938; SYS L490). Real attempt times are rounded up to the 30 s poll (TRM L138) and depend on cycle duration, which
  > is UNKNOWN / NOT ESTABLISHED.
- P2-S028 [FACT] The retried action: for a due candidate the manager increments the telemetry counter (TRM L312;
  EffectCounter.inc only adds 1 to an int slot, core/effect_telemetry.py L84-87) and calls
  self._placer.retry_tgt_for_trade(trade_id) (TRM L313), that is OP.retry_tgt_for_trade (section 2). Any exception
  from the call is logged as ERROR "tgt_retry_manager.retry_raised" with the traceback and becomes the outcome "failed"
  (L314-320). The outcome is appended and passed to _apply_outcome with the count read at selection (L321-322).
  Check (P2 CHECK A): CONFIRMED — TRM L312-322; core/effect_telemetry.py L84-87.
- P2-S029 [FACT] The manager passes only trade_id. Every placement guard (trade status, SL standing, an existing TGT,
  the band, the price) is inside retry_tgt_for_trade (section 2). The manager's own guards are the kill switch, the
  market-hours window, the candidate predicate and the due test (TRM L273-307); it has no guard of its own on the
  trade's protocol, product, quantity, broker position or order state.
  Check (P2 CHECK A): CONFIRMED — TRM L273-307; no protocol, product, quantity, position or order-state test in TRM.

### 1.6 Outcomes, exhaustion and the flag writes (E19; ledger L1-020, L1-090)
- P2-S030 [FACT] _apply_outcome (TRM L326-383), outcome "placed": clear_needs_tgt_retry(trade_id) (L330), INFO log
  "tgt_retry_manager.placed" with attempts = prior_count + 1 (L331-335) and an INFO notification "TGT placed on retry"
  (L336-343).
  Check (P2 CHECK A): CONFIRMED — TRM L329-344.
- P2-S031 [FACT] Outcomes "skipped_closed", "skipped_no_sl" and "skipped_has_tgt": clear_needs_tgt_retry (L348) and an
  INFO log "tgt_retry_manager.cleared" (L349-352); no notification. The comment above says "(DEBUG only)" (L347) and
  the call is self._log.info (L349).
  Check (P2 CHECK A): CONFIRMED — TRM L346-353.
- P2-S032 [FACT] Every other outcome string (the comment names "failed" and "skipped_unplaceable", L355): new_count =
  bump_tgt_retry(trade_id) (L356); if new_count >= max_attempts: clear_needs_tgt_retry (L358), WARNING log
  "tgt_retry_manager.gave_up" (L359-365) and a WARNING notification "TGT retry gave up ... position remains
  SL-protected (exits via SL or EOD square-off)" (L366-374); otherwise an INFO log "tgt_retry_manager.attempt_failed"
  with next_backoff_sec (L376-383).
  Check (P2 CHECK A): CONFIRMED — TRM L355-383.
- P2-S033 [FACT] Exhaustion: after the give-up the flag is 0 and the count is kept (clear_needs_tgt_retry sets only
  needs_tgt_retry and updated_at, SS L1658-1666), so the candidate read no longer selects the trade (SS L1695). Nothing
  in the manager re-arms it; only another mark_needs_tgt_retry call (P2-S024) does, and that resets the count to 0 (SS
  L1649). At give-up the manager takes no other action: no exit, no kill-switch call, no SL change (TRM L356-374). The
  position keeps whatever SL leg stands; the manager does not check it.
  Check (P2 CHECK A): CONFIRMED — SS L1658-1666, L1695, L1649; TRM L356-374.
- P2-S034 [FACT] (ledger L1-020) The store writes reached from TRM L330-358: clear_needs_tgt_retry is UPDATE trades SET
  needs_tgt_retry = 0, updated_at = ? WHERE trade_id = ? (SS L1662-1665); bump_tgt_retry is UPDATE trades SET
  tgt_retry_count = tgt_retry_count + 1, tgt_last_retry_at = ?, updated_at = ? WHERE trade_id = ?, then SELECT
  tgt_retry_count (SS L1671-1685; it returns 0 when no row exists). Neither has a status predicate or a
  needs_tgt_retry predicate; each sets updated_at to the current IST time; each runs in its own store transaction (SS
  L1661, L1671).
  Check (P2 CHECK A): CONFIRMED — SS L1661-1666 (SQL at L1663), L1671-1685.
- P2-S035 [FACT] The only status filter on this path is the candidate SELECT at the start of the cycle (SS L1696).
  Between that read and the write, retry_tgt_for_trade runs (TRM L313), and other threads can change the trade's status
  (the exit-retry, hard-kill and emergency paths write EXITING, sections 3 to 5; P4's exit-fill path closes the trade).
  A write at TRM L330, L348, L356 or L358 then lands on the row whatever its status is at that moment, EXITING or
  CLOSED included. The outcome "skipped_closed" is returned when the re-read trade row is missing, when its status is
  not OPEN or PARTIAL (OP L2679-2681), or when its qty_filled is 0 or less (OP L2683-2685); in the second case the clear
  at TRM L348 writes a row whose status is no longer OPEN or PARTIAL and moves its updated_at; in the first case the
  UPDATE matches no row (SS L1663).
  Check (P2 CHECK A): CONFIRMED — OP L2679-2685; SS L1663. "Hard-kill path writes EXITING" is A13's flatten (KS L1521), not OP's helper (OP L3780-3815 writes nothing); as a summary of other threads' writers it stands.
- P2-S036 [FACT] (A12 and A03 pointer) The stuck-EXITING reader selects trades WHERE t.status = 'EXITING' AND
  t.updated_at <= cutoff (SS L1468-1508, predicate at L1503-1504), called from ORC _check_stuck_exiting (ORC L1500, call
  at L1527); its docstring calls updated_at "the moment they entered EXITING" (SS L1470-1471).
  Check (P2 CHECK A): CONFIRMED — SS L1468-1508 (predicate L1503-1504; docstring L1470-1471); ORC L1500, L1527.
- P2-S037 [INTERPRETATION] A TGT-retry write that lands on an EXITING row (P2-S035) moves updated_at forward, so the
  EXITING age measured by that reader restarts at the write and the reader's cutoff is reached later. Static evidence
  only; whether it happened is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION; runtime UNKNOWN stated.
- P2-S038 [FACT] (ledger L1-090) The manager writes only the trade_ids that the same cycle's SELECT returned, and the
  SELECT requires OPEN or PARTIAL at that moment (P2-S021): a row already CLOSED before a cycle's SELECT is not
  selected and not written by the manager. A trade that stays OPEN or PARTIAL across days with the flag set is
  selected on the later day and its updated_at moves on that day (it is not a closed row at selection).
  Check (P2 CHECK A): CONFIRMED — SS L1695-1696; TRM L301-322. On a later day the row's updated_at moves only when the candidate is due and an outcome write runs (TRM L306).
- P2-S039 [INTERPRETATION] (ledger L1-090) A manager write on a CLOSED row needs the close to happen between the SELECT
  and the write of the same cycle (P2-S035). A cycle starts only inside 09:15-15:30 IST (P2-S014), and the manager puts
  no time limit on a cycle (TRM L260-324 has no timeout), so a write on a later IST date than the close would need one
  cycle to run past midnight: the code does not show it, and whether it can happen is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION; TRM L260-324 has no timeout.

### 1.7 Errors inside the cycle, alerts and health (H32)
- P2-S040 [FACT] _apply_outcome is called outside the per-trade try (TRM L309-322). An exception from
  clear_needs_tgt_retry or bump_tgt_retry ends the cycle (later candidates are not processed in that cycle), releases
  _cycle_lock in run_once's finally (L266-267) and is counted by _loop as a cycle failure (L134-135).
  Check (P2 CHECK A): CONFIRMED — TRM L309-322 (try covers L312-313 only), L264-267, L134-135.
- P2-S041 [INTERPRETATION] If bump_tgt_retry raises after an attempt was dispatched, that attempt is not counted and
  tgt_last_retry_at is not moved, so the trade stays due and is attempted again at the next cycle, 30 s later (TRM
  L248-258, L356; P2-S027); three such cycles in a row reach the crash-alert threshold (P2-S042).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION. bump_tgt_retry's UPDATE and SELECT are one transaction (SS L1671-1685), so a raise rolls the increment back as well.
- P2-S042 [FACT] _record_cycle_failure (TRM L164-181) increments _consecutive_failures, logs ERROR
  "tgt_retry_manager.cycle_error" with the traceback (L168-176), and calls _fire_crash_alert when the count is at least
  crash_alert_threshold (3) and _crash_alert_due() is True (L177-181). _crash_alert_due is True when no alert has been
  sent (L186-187), or when at least crash_realert_interval_sec (3600 s) has passed since the last one (L188-192; an
  exception there returns True, L190-191). _fire_crash_alert stamps the time, logs CRITICAL "tgt_retry_manager.crash_loop"
  and sends a CRITICAL notification "TGT retry manager crash-looping ... The TGT safety net is DOWN" (L194-214).
  Check (P2 CHECK A): CONFIRMED — TRM L164-214.
- P2-S043 [FACT] _record_cycle_success (TRM L142-162): if the count had reached the threshold it logs WARNING
  "tgt_retry_manager.recovered" and sends an INFO notification (L146-159); it then sets the count to 0, clears the last
  alert time and stamps last_clean_cycle_at = now_ist() (L160-162). Every early return counts as clean: the busy lock
  (L263), an active kill switch (L276), outside the window (L290) and a failed candidate read (L299).
  Check (P2 CHECK A): CONFIRMED — TRM L142-162, L263, L276, L290, L299.
- P2-S044 [FACT] _notify (TRM L385-394) does nothing when notifier is None; otherwise it calls notifier.send(severity,
  title, body, source_module="tgt_retry_manager") on the manager thread and logs any exception as ERROR
  "tgt_retry_manager.notify_failed" and swallows it. Notifications are sent for "placed" (INFO, L336) and "gave up"
  (WARNING, L366) inside _run_once_locked under _cycle_lock, and for "crash-looping" (CRITICAL, L204) and "recovered"
  (INFO, L151) from _loop's _record_cycle_failure / _record_cycle_success (TRM L135, L137), after run_once has released
  the cycle lock (L264-267); all four on the manager thread; none for a single failed attempt
  (INFO log only, L376-383) or a cleared flag (L349-352).
  (corrected at check: P2 CHECK A, P2-S044)
  (corrected at E4: Round 2 record, section 6, S044; marker added at final check, F-03)
  Check (P2 CHECK A): CORRECTED — _notify and the four notifications are as stated (TRM L385-394; L151, L204, L336, L366). Not all are "inside the cycle": "placed" (L336) and "gave up" (L366) are sent inside _run_once_locked under _cycle_lock; "crash-looping" (L204) and "recovered" (L151) are sent from _loop's _record_cycle_failure / _record_cycle_success (TRM L135, L137) after run_once has returned and released the lock (L266-267). All four run on the manager thread. FACT.
  Resolution (Round 2 record, section 6, S044): UPHELD: "crash-looping" (TRM L204) and "recovered" (TRM L151) are sent
  from _loop's _record_cycle_failure / _record_cycle_success (L135, L137), after run_once has released the cycle lock;
  the record gives the release as L264-267 (the try/finally), which the text uses in place of the check's L266-267;
  all four on the manager thread. (Line added at final check, F-03.)
  Draft wording:
  > - P2-S044 [FACT] _notify (TRM L385-394) does nothing when notifier is None; otherwise it calls notifier.send(severity,
  > title, body, source_module="tgt_retry_manager") on the manager thread, inside the cycle, and logs any exception as
  > ERROR "tgt_retry_manager.notify_failed" and swallows it. Notifications are sent for "placed" (INFO, L336), "gave up"
  > (WARNING, L366), "crash-looping" (CRITICAL, L204) and "recovered" (INFO, L151); none for a single failed attempt
  > (INFO log only, L376-383) or a cleared flag (L349-352).
- P2-S045 [FACT] health_snapshot (TRM L216-240): disabled gives ok True, state "disabled"; enabled with no live thread
  gives ok False, "dead"; a count at or above the threshold gives ok False, "crash_loop"; otherwise ok True, "running";
  it adds consecutive_failures and last_clean_cycle_at. It reads _enabled, _thread, _consecutive_failures and
  _last_clean_cycle_at without a lock (L221-239), from the caller's thread. The health server (boundary;
  scripts/healthcheck_server.py L99-104) stores it as checks["tgt_retry"] and overall_ok is the AND of every check's
  "ok" (scripts/healthcheck_server.py L120).
  Check (P2 CHECK A): CONFIRMED — TRM L216-240; scripts/healthcheck_server.py L99-104, L120 (a provider exception is stored as ok False, L103-104).
- P2-S046 [INTERPRETATION] Because a failed candidate read is a "clean" cycle (P2-S022, P2-S043), the crash-loop alert
  and the health state cover exceptions that escape run_once (for example a store write in _apply_outcome, P2-S040, or
  L257) but not a persistent failure of the candidate read itself, which shows only as ERROR logs. Recorded for the
  AUDIT.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION.

## 2. The TGT-only re-placement chain
Statements P2-S047 to P2-S075. Code: OP.retry_tgt_for_trade OP L2660-2823 (FH-18);
FEE.place_deferred_tgt_only FEE L213-236 (FH-19); LIM.place_tgt_only LIM L527-622 (FH-20); LIM.TgtOnlyResult LIM
L112-128 (FH-11, P2 side; ledger Revision 3's range; draft wording "LIM L113-133", corrected at check: P2 CHECK A,
P2-S064; Round 2 record, section 6); LIM._circuit_limits LIM L252-268 at its caller LIM L557 (FH-12, P2 side); FH-36 cited only
at LIM L560 and OP L2715/L2720. Leads: A10 P5-S008, P5-S009 (pointer table).

### 2.1 Callers and the fresh re-read (OP.retry_tgt_for_trade, FH-18)
- P2-S047 [FACT] OP.retry_tgt_for_trade(trade_id) -> str (OP L2660-2823). Its non-test callers are the TGT-retry
  manager (TRM L313, section 1) and the exit-retry path inside _retry_limit_triple_exits (OP L3541, section 3) (git
  grep of the non-test code). Its docstring lists six return strings: "placed", "skipped_closed", "skipped_no_sl",
  "skipped_has_tgt", "skipped_unplaceable" and "failed" (OP L2670-2676). (lead: A10 P5-S008)
  Check (P2 CHECK A): CONFIRMED — OP L2660-2677; git grep: callers TRM L313 and OP L3541 only.
- P2-S048 [FACT] It re-reads the trade through store = self._om._store (OP L2678) with get_trade_for_tgt_retry
  (OP L2679): SELECT trade_id, signal_id, symbol, direction, qty_filled, entry_actual_price, sl_initial, tgt_initial,
  status, needs_tgt_retry, tgt_retry_count, tgt_risk_reward_applied and o.product FROM trades t LEFT JOIN orders o ON
  o.trade_id = t.trade_id AND o.leg = 'ENTRY' WHERE t.trade_id = ?, read with fetch_one (SS L1701-1729). The method
  does not use needs_tgt_retry or tgt_retry_count (OP L2680-2823).
  Check (P2 CHECK A): CONFIRMED — OP L2678-2679; SS L1701-1729; needs_tgt_retry and tgt_retry_count are not read in OP L2680-2823.
- P2-S049 [FACT] Its guards, in order: (1) no row, or status not OPEN or PARTIAL: "skipped_closed" (OP L2680-2681);
  (2) qty = int(qty_filled or 0) <= 0: "skipped_closed" (L2683-2685); (3) store.get_sl_order_for_trade(trade_id) is
  None: WARNING "order_placer.tgt_retry_skipped_no_sl" and "skipped_no_sl" (L2690-2695); (4) any orders row with leg
  "TGT" whose status is not in _TERMINAL_ORDER_STATUSES: "skipped_has_tgt" (L2698-2700).
  Check (P2 CHECK A): CONFIRMED — OP L2680-2700.
- P2-S050 [FACT] "SL standing" is read from the local orders table only: get_sl_order_for_trade returns the newest row
  (ORDER BY placed_at DESC LIMIT 1) WHERE leg = 'SL' AND status NOT IN ('CANCELLED', 'COMPLETE', 'FAILED', 'EXPIRED',
  'REJECTED') (SS L1750-1770). The guard makes no broker read (order history, positions or GTT), and it does not compare
  the SL row's quantity or trigger with the trade; it tests only "is None" (OP L2690).
  Check (P2 CHECK A): CONFIRMED — SS L1750-1770; OP L2690.
- P2-S051 [FACT] The TGT guard reads every orders row of the trade (SS L1731-1748) and compares status with
  _TERMINAL_ORDER_STATUSES = {"COMPLETE", "CANCELLED", "FAILED", "EXPIRED", "REJECTED"} (OP L435-437; FH-35). The SL
  lookup's SQL set (SS L1764-1765) holds the same five values. Every other status value counts as live, including
  'PENDING', the status that insert_orders_atomic writes (OM L377).
  Check (P2 CHECK A): CONFIRMED — SS L1731-1748, L1764-1765; OP L435-437, L2698-2700; OM L377.
- P2-S052 [FACT] The method makes no kill-switch check, no market-hours check and no check of the trade's order protocol
  (OP L2678-2823). It holds no lock across its guards and the placement; the only lock it takes is _fill_map_lock for the
  fill-map write (OP L2785).
  Check (P2 CHECK A): CONFIRMED — OP L2678-2823: no kill-switch, market-hours or protocol test; OP's own lock is _fill_map_lock at L2785 only.

### 2.2 Side, intent and price (A09's values: call site, inputs, value, use only; FH-36 cited)
- P2-S053 [FACT] direction = trades.direction or "LONG" (OP L2703); entry_side "BUY" for LONG, else "SELL"; exit_side
  the other side (L2704-2705); entry_price = float(entry_actual_price or 0.0) and sl_price = float(sl_initial or 0.0)
  (L2706-2707); product = the ENTRY row's product or "" (L2708); intent = _PRODUCT_TO_INTENT.get(product, "INTRADAY")
  (L2709), the map being {"MIS": "INTRADAY", "CO": "COVER_ORDER", "CNC": "DELIVERY", "NRML": "DELIVERY"}
  (core/constants.py L5-10, imported at OP L430). A missing or unknown product gives "INTRADAY".
  Check (P2 CHECK A): CONFIRMED — OP L2703-2709, L430; core/constants.py L5-10.
- P2-S054 [FACT] (FH-36, cited only: OP L2715 and L2720; A09's formula not re-audited; lead: A10 AL-20, A10 STUDY
  5.9) When entry_price > 0 and sl_price > 0: tgt_price = calc_tgt_price(direction, entry_price, sl_price,
  rr_ratio=self._resolve_fill_rr(trade["tgt_risk_reward_applied"], trade_id, symbol)) (OP L2713-2722).
  _resolve_fill_rr (OP L4153-4178) returns the stored ratio when it is above 0, otherwise logs WARNING
  "order_placer.rr_fallback_to_default" and returns self._rr_ratio (L4166-4178), whose constructor default is 2.0
  (OP L571, L616); main.py passes no rr_ratio (main.py L3061-3087). The returned tgt_price is used as it comes: when it
  is 0 or less, or when entry_price or sl_price is 0 or less, the stored tgt_initial is used (OP L2723-2724); when that
  is also 0 or less the method returns "skipped_unplaceable" with no broker call (L2733-2734).
  Check (P2 CHECK A): CONFIRMED — OP L2713-2724, L2733-2734; OP L4153-4178 (L4166-4178); OP L571, L616; main.py L3061-3087 passes no rr_ratio. FH-36 cited only.
- P2-S055 [FACT] OP's comment records that the earlier per-caller wrong-side clause and the place-then-cancel re-check
  were removed because the wrong-side invariant "is now enforced inside the placeability gate (clamp_exit_into_band) at
  the single chokepoint" (OP L2726-2732). OP itself tests only tgt_price > 0 before the call (L2733).
  Check (P2 CHECK A): CONFIRMED — OP L2726-2733.

### 2.3 FEE and LIM (FH-19, FH-20, FH-11 and FH-12, P2 side)
- P2-S056 [FACT] OP calls self._engine.place_deferred_tgt_only(symbol, entry_side, qty, tgt_price, intent, trade_id,
  tag=trade_id, entry_fill=entry_price) (OP L2736-2740); self._engine is the entry engine given to the constructor (OP
  L604), the FullEntryEngine built at main.py L3040 and passed at main.py L3062.
  Check (P2 CHECK A): CONFIRMED — OP L2736-2740, L604; main.py L3040-3045, L3062.
- P2-S057 [FACT] FEE.place_deferred_tgt_only (FEE L213-236) passes every argument to self._limit.place_tgt_only and
  returns its result (FEE L232-236); self._limit is the LimitTripleProtocol given at construction (FEE L65; built at
  main.py L3018-3022 with adapter=broker_adapter). It has no protocol test: every TGT retry goes to LIM whatever the
  trade's protocol; its docstring says "CO_PLUS_TGT is out of scope" (FEE L228-230).
  Check (P2 CHECK A): CONFIRMED — FEE L213-236 (call L232-236), L65; main.py L3018-3022. The "out of scope" text is FEE L229-230. place_deferred_tgt_only also has no DELIVERY gate, unlike place_deferred_exits (FEE L151-177): P2-M02.
- P2-S058 [FACT] LIM.place_tgt_only (LIM L527-622) computes order_tag = truncate_tag_for_broker(tag or trade_id) and
  exit_side = _exit_side(entry_side) (L549-550), where _exit_side returns "SELL" for "BUY" and "BUY" otherwise (LIM
  L135-137), then upper_c, lower_c = self._circuit_limits(symbol) (L557).
  Check (P2 CHECK A): CONFIRMED — LIM L549-550, L135-137, L557.
- P2-S059 [FACT] (FH-12, P2 side: caller LIM L557) _circuit_limits (LIM L252-268) calls self._adapter.get_quote([symbol]),
  takes quotes.get(symbol), and returns (upper_circuit, lower_circuit) read with getattr and a None default (L255-261);
  any exception is logged at DEBUG "limit_triple.circuit_limits_fetch_failed" and (None, None) is returned, as it is when
  no quote comes back (L262-268).
  Check (P2 CHECK A): CONFIRMED — LIM L252-268.
- P2-S060 [FACT] (FH-36, cited only: LIM L560) Only when upper_c or lower_c is truthy (LIM L559) does LIM call
  clamp_exit_into_band(tgt_price, leg="TGT", direction=entry_side, entry_fill=entry_fill, upper_circuit=upper_c,
  lower_circuit=lower_c) (L560-563). The helper accepts "BUY" or "SELL" as direction (orders/price_math.py L326, applied through
  _is_long(direction) at L333;
  _is_long accepts "LONG" or "BUY", orders/price_math.py L79-81). Use of the result: placeable False gives WARNING
  "limit_triple.tgt_retry_unplaceable_wrong_side" and TgtOnlyResult(placed=False, clamped=True, unplaceable=True) with
  no broker call (LIM L564-575); otherwise tgt_price = res.price and clamped = res.was_clamped (L576-577).
  (corrected at check: P2 CHECK A, P2-S060)
  Check (P2 CHECK A): CORRECTED — Call, inputs and use are right (LIM L559-577). Wrong line for the direction contract: orders/price_math.py L321 is a blank line; clamp_exit_into_band (def L284) documents "direction: "LONG"/"SHORT" (or "BUY"/"SELL")" at L326 and applies _is_long(direction) at L333 (_is_long L79-81). FACT.
  Draft wording:
  > - P2-S060 [FACT] (FH-36, cited only: LIM L560) Only when upper_c or lower_c is truthy (LIM L559) does LIM call
  > clamp_exit_into_band(tgt_price, leg="TGT", direction=entry_side, entry_fill=entry_fill, upper_circuit=upper_c,
  > lower_circuit=lower_c) (L560-563). The helper accepts "BUY" or "SELL" as direction (orders/price_math.py L321;
  > _is_long accepts "LONG" or "BUY", orders/price_math.py L79-81). Use of the result: placeable False gives WARNING
  > "limit_triple.tgt_retry_unplaceable_wrong_side" and TgtOnlyResult(placed=False, clamped=True, unplaceable=True) with
  > no broker call (LIM L564-575); otherwise tgt_price = res.price and clamped = res.was_clamped (L576-577).
- P2-S061 [FACT] When both circuit values are missing or falsy (for example after a failed quote read, P2-S059),
  clamp_exit_into_band is not called (LIM L559): this path then makes no band clamp and no wrong-side test against the
  fill, and the price computed by OP is sent unchanged (L579-588).
  Check (P2 CHECK A): CONFIRMED — LIM L559, L579-588.
- P2-S062 [INTERPRETATION] So the "single chokepoint" wrong-side test that OP's comment relies on (P2-S055) runs on the
  TGT-retry path only when the quote returns at least one circuit limit. Whether a quote read failed at runtime is
  UNKNOWN / NOT ESTABLISHED. Recorded for the AUDIT.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION; runtime UNKNOWN stated.
- P2-S063 [FACT] The broker call is self._adapter.place_order(symbol, side=exit_side, qty, price=tgt_price,
  order_type="LIMIT", intent, tag=order_tag) (LIM L579-588), with the adapter's default variety "regular" (ZA L504).
  A BrokerError is logged as WARNING "limit_triple.tgt_retry_place_failed" plus log_exception and gives
  TgtOnlyResult(placed=False, clamped=clamped) (LIM L589-599); an empty broker_order_id gives WARNING
  "limit_triple.tgt_retry_empty_broker_id" and placed=False (L601-606); otherwise INFO "limit_triple.tgt_retry_placed"
  and TgtOnlyResult(placed=True, tgt_broker_order_id, tgt_internal_id=placed.internal_order_id, tgt_price, clamped)
  (L608-622).
  Check (P2 CHECK A): CONFIRMED — LIM L579-622; ZA L504.
- P2-S064 [FACT] (FH-11, P2 side) TgtOnlyResult (LIM L112-128: decorator L112, class L113, last field L126-128) is a frozen dataclass with placed, tgt_broker_order_id
  (None), tgt_internal_id (None), tgt_price (None), clamped (False) and unplaceable (False). Its docstring and
  place_tgt_only's say the method never raises (LIM L118, L544).
  (corrected at check: P2 CHECK A, P2-S064)
  Check (P2 CHECK A): CORRECTED — Fields, defaults and the "NEVER raises" texts are right (LIM L121-128; L118, L544). The range is not: TgtOnlyResult spans LIM L112-128 (decorator L112, class L113, last field L126-128); L129-133 are blank lines and the next "Helpers" banner. The ledger's FH-11 range "LIM:113-133" carries the same over-extension (section C). FACT.
  Draft wording:
  > - P2-S064 [FACT] (FH-11, P2 side) TgtOnlyResult (LIM L113-133) is a frozen dataclass with placed, tgt_broker_order_id
  > (None), tgt_internal_id (None), tgt_price (None), clamped (False) and unplaceable (False). Its docstring and
  > place_tgt_only's say the method never raises (LIM L118, L544).
- P2-S065 [FACT] Only BrokerError is caught around place_order (LIM L579-589). The adapter documents ValueError for invalid
  inputs (ZA L540) and acquires the rate limiter in its live path before its own try (ZA L621-622; the try begins at
  ZA L638); the limiter raises RateLimitAbortedError when the shutdown event is set (broker/rate_limiter.py L236-244),
  and that class derives from TradingSystemError, not BrokerError (core/exceptions.py L284). Such an exception, or one
  from _exit_side, truncate_tag_for_broker or clamp_exit_into_band, leaves place_tgt_only and retry_tgt_for_trade (no
  try around OP L2736) and reaches the caller: the manager's handler (TRM L314-320, "failed") or the exit-retry path
  (section 3).
  Check (P2 CHECK A): CONFIRMED — LIM L579-599; ZA L540, L621-622, L638; broker/rate_limiter.py L236-244; core/exceptions.py L284. Note: the limiter's acquire also raises BrokerRateLimitError on a capacity or wait timeout (broker/rate_limiter.py L190-199, L214-223), outside the adapter's try; that one is a BrokerError (core/exceptions.py L243), so LIM catches it and returns placed=False (see P2-M05).
- P2-S066 [FACT] place_tgt_only makes no SL, kill-switch, market-hours or trade-status check (LIM L527-622); its
  quantity is the one OP passes, trades.qty_filled (OP L2683).
  Check (P2 CHECK A): CONFIRMED — LIM L527-622; OP L2683.
- P2-M02 [FACT; INTERPRETATION; reachability UNKNOWN / NOT ESTABLISHED] (FH-19; the gate itself is FH-08, P5) The
  TGT-only route bypasses FEE's DELIVERY gate. FEE.place_deferred_exits sends intent DELIVERY to the GTT placer when
  one is wired (FEE L151-177), and its comment calls that "the SINGLE centralized gate — all order_placer call sites
  (full / partial / retry) flow through here" (FEE L146-150). FEE.place_deferred_tgt_only (FEE L213-236), called by
  retry_tgt_for_trade (OP L2736-2740), goes straight to LIM.place_tgt_only (FEE L232-236) with no intent test. The
  intent comes from the ENTRY order's product (OP L2708-2709, map from core/constants.py L5-10: CNC and NRML ->
  DELIVERY), so for such a trade the retried TGT would be a day LIMIT order (LIM L527-622) for which the adapter
  resolves DELIVERY to "CNC" (ZA L587; SYS L157-162) and which passes the delivery lock at the committed
  delivery_enabled true and force_intraday_only false (ZA L579-584, L593; SYS L142, L155; main.py L2406, L2410), not a
  leg of the GTT. Reachability: retry_tgt_for_trade needs a non-terminal SL row first (guard 1, OP L2687-2695), and the
  GTT path writes no day-leg order rows (_finalize_cnc_gtt docstring, OP L2532-2537), so a DELIVERY trade reaches the
  placement only if another writer gives it an SL row and the needs_tgt_retry flag (for example the reconciler's
  recovery adoption, ORC L4458-4463, whose SL comes from G5b: A12's). Whether that happens is UNKNOWN / NOT ESTABLISHED
  (the subject of SQ-1). Whether "retry" in the FEE comment means only the exit retry, which does pass the gate (OP
  L3574-3586), is INTERPRETATION. The draft says the TGT-only chain has no protocol test (P2-S057, P2-S181) but not that
  it has no DELIVERY gate. KNOWN DEFECT rule: (a) fails (a requirement the route omits, C10e); not supported.
  (added at check: P2 CHECK section B)
  Resolution (Round 2 record, section 7, M02; section 9): ADOPTED: FEE L213-236 has no intent test, against the gate
  and its comment at FEE L146-151; intent from the ENTRY product (OP L2708-2709; core/constants.py L5-10); committed
  force_intraday_only false (SYS L142) and delivery_enabled true (SYS L155), so ZA L579-602 lets a CNC LIMIT through.
  Reachability UNKNOWN / NOT ESTABLISHED (guard 1 needs a non-terminal SL row, OP L2687-2695). It adds a fact to
  SQ-1; the agreed allocation notes for SQ-1 are unchanged (P2-M02's route is P2's own ledger row FH-19, so no
  A11-owned path was omitted). KNOWN DEFECT (section 10): (a) fails; not supported.

### 2.4 After placement: persistence and fill-map registration in OP
- P2-S067 [FACT] result.placed False gives "skipped_unplaceable" when result.unplaceable is True, otherwise "failed" (OP
  L2741-2744). final_tgt = result.tgt_price (L2748).
  Check (P2 CHECK A): CONFIRMED — OP L2741-2748.
- P2-S068 [FACT] If self._product_resolver is None, the placed TGT is cancelled through
  _cancel_broker_orders([tgt_broker_order_id], reason="tgt_retry_no_product_resolver") and "failed" is returned (OP
  L2752-2756). main.py passes product_resolver=product_resolver (main.py L3070; built at main.py L2349), so this branch
  is not taken on the committed wiring.
  Check (P2 CHECK A): CONFIRMED — OP L2752-2756; main.py L3070, L2349.
- P2-S069 [FACT] resolved_product = self._product_resolver.resolve(intent) (OP L2757) is outside any try.
  ProductResolver.resolve raises ValueError for an intent outside its valid set and ProductNotSupportedError for an
  unmapped or empty code (broker/product_resolver.py L95-125). The intents OP can pass are INTRADAY, COVER_ORDER and
  DELIVERY (P2-S053), each mapped to a non-empty code in the committed product_map (SYS L157-161), so at the committed
  values the call does not raise.
  Check (P2 CHECK A): CONFIRMED — OP L2757; broker/product_resolver.py L95-125 onward; SYS L157-162.
- P2-S070 [INTERPRETATION] If resolve did raise, the exception would leave retry_tgt_for_trade after the TGT was placed
  at the broker and before any orders row or fill-map entry exists (OP L2736-2769); the manager would count "failed"
  (TRM L314-320) and the next attempt's TGT guard (OP L2698-2700) would not see the first TGT. Not reachable at the
  committed product_map (P2-S069).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION; OP L2736-2769, L2698-2700.
- P2-S071 [FACT] Persistence: OrderInsertSpec(broker_order_id=result.tgt_broker_order_id, leg="TGT",
  transaction_type=exit_side, order_type="LIMIT", product=resolved_product, variety="regular", qty_requested=qty,
  price=final_tgt) (OP L2758-2767), written by self._om.insert_orders_atomic(trade_id, [spec]) (L2769): one INSERT INTO
  orders with status 'PENDING', qty_filled 0, the price (NULL when not above 0) and placed_at = updated_at = now, in one
  store transaction (OM L339-391; status literal OM L377). On an exception: log_exception, CRITICAL
  "order_placer.tgt_retry_persist_failed", _cancel_broker_orders([tgt_broker_order_id], reason="tgt_retry_persist_failed")
  (section 6) and "failed" (OP L2770-2779).
  Check (P2 CHECK A): CONFIRMED — OP L2758-2779; OM L339-391 (L377, L387); OrderInsertSpec is a frozen dataclass with no validation (OM L66-83).
- P2-S072 [FACT] Registration: under _fill_map_lock, _fill_map[result.tgt_internal_id] = _FillEntry(trade_id,
  reservation_id="", symbol, qty, leg=_LEG_TGT, order_protocol="LIMIT_TRIPLE", direction) (OP L2784-2794); then
  self._order_monitor.track(internal id, broker id, symbol, side=exit_side, qty, expected_price=final_tgt,
  placed_at=now_ist(), leg="TGT") (L2795-2804). OrderMonitor.track raises ValueError when the internal id is already
  watched (broker/order_monitor.py L289-292; A04 contract). An exception in this block is logged (log_exception and
  CRITICAL "order_placer.tgt_retry_track_failed") and the method still returns "placed" (OP L2805-2813); the comment
  says "the reconciler is the backstop" and "Treat as placed so the flag clears" (L2811-2813).
  Check (P2 CHECK A): CONFIRMED — OP L2784-2813; broker/order_monitor.py L289-293.
- P2-S073 [FACT] Success: INFO "order_placer.tgt_retry_placed" with tgt_price, qty and clamped, and "placed" (OP
  L2815-2823). retry_tgt_for_trade writes no trades column (no trades UPDATE in OP L2678-2823); the flag is cleared by
  the manager (TRM L330).
  Check (P2 CHECK A): CONFIRMED — OP L2815-2823; no trades write in OP L2678-2823 (insert_orders_atomic writes orders only, OM L361-391).
- P2-S074 [FACT] The fill-map entry of every retried TGT carries order_protocol "LIMIT_TRIPLE" (OP L2792), whatever the
  trade's protocol; the ENTRY row's product drives only the intent (OP L2708-2709).
  Check (P2 CHECK A): CONFIRMED — OP L2792, L2708-2709.

### 2.5 What "re-placement" is on this chain (C10)
- P2-S075 [FACT] (C10) On the TGT-only chain, re-placement is a new TGT LIMIT order at a price recomputed from the stored
  entry fill, the stored SL and the stored ratio (or tgt_initial), clamped into the current band when the quote gives one
  (P2-S054, P2-S060). There is no modify or cancel of an existing TGT (a live one gives "skipped_has_tgt") and no change
  to the SL (OP L2660-2823; LIM L527-622).
  Check (P2 CHECK A): CONFIRMED — OP L2660-2823; LIM L527-622. The ratio is the stored one or, when absent, the 2.0 fallback (OP L4166-4178).

## 3. The exit-retry mechanism (state, registration, tick callback, retry, LTP-validation errors, verification at L3763)
Statements P2-S076 to P2-S118. Code: FH-21 (OP L450, L453-472, L650-653), FH-22 OP
_add_to_exit_retry L3361-3429, FH-23 OP _on_ltp_tick_for_retry L3431-3489, FH-24 OP _retry_limit_triple_exits
L3491-3777 with _verify_exits_placed at its caller L3763 (FH-14, P2 side), FH-25 OP _is_ltp_validation_error
L3330-3359. Leads: A10 P5-S009, P5-S012 (pointer table), A10 AX-09.

### 3.1 The exit-retry state (FH-21; A3, the exit-retry map)
- P2-S076 [FACT] _EXIT_RETRY_TTL_SEC = 180.0 (OP L450) is a module constant, not a configuration key. Its comment gives
  the intent: a fire delayed past it "means the feed was silent for minutes, by when G5b (~15-30s recovery SL) + the
  reconciler duplicate-exit/CHECK defense have already protected the position — so a stale entry is dropped, not placed"
  (OP L444-449; an intent source; A12's G5b is not studied here).
  Check (P2 CHECK A): CONFIRMED — OP L450 (module constant); comment L444-449, quoted text at L446-448. Only OP and tests name it (git grep); it is no configuration key.
- P2-S077 [FACT] _ExitRetryParams (OP L453-472; the brief's range L454-477 includes the next banner) is a dataclass with
  trade_id, fill_entry (a _FillEntry), qty_filled, avg_fill_price, reason, retry_count = 0, MAX_RETRIES = 3 and
  enqueued_at = None (L463-472). MAX_RETRIES is an annotated field with a default, so it is a per-instance value fixed
  in code, not a configuration key. The docstring says "On first valid tick (LTP > 0), we retry placement up to
  MAX_RETRIES times" (L460-461).
  Check (P2 CHECK A): CONFIRMED — OP L453 (@dataclass), L454 (class), docstring L455-462 (quoted text L460-461), fields L463-472 (MAX_RETRIES L469, enqueued_at L472); L473-474 blank, L475-477 the "Internal fill-map entry" banner. Open point 9, section D.
- P2-S078 [FACT] The state lives in the OrderPlacer instance only: _pending_exit_retry, a dict trade_id ->
  _ExitRetryParams (OP L650), guarded by _pending_exit_retry_lock, a threading.Lock (L651); _live_feed, the
  LiveFeedManager passed at construction (L652; main.py L3080, built at main.py L2927-2937); and
  _ltp_callback_registered = False (L653). Nothing in it is written to the database (OP L3361-3777 has no store write
  for the map), so a restart loses every pending entry (H31).
  Check (P2 CHECK A): CONFIRMED — OP L650-653; main.py L3080. The feed is built at main.py L2927-2938 (the closing parenthesis is L2938, not L2937). The map is named only in OP (git grep), so nothing persists or rehydrates it.
- P2-S079 [FACT] Writers of the map: _add_to_exit_retry under the lock (OP L3386-3395); _on_ltp_tick_for_retry deletes
  under the lock (L3444-3486, delete at L3485); _retry_limit_triple_exits re-adds under the lock (L3594-3595). No other
  OP code reads or writes _pending_exit_retry (grep of OP: L650, L651, L3386-3387, L3444-3450, L3466-3471, L3485,
  L3594-3595) and no other file names it (git grep of the non-test code).
  Check (P2 CHECK A): CONFIRMED — git grep: _pending_exit_retry at OP L650, L3387, L3445, L3450, L3466, L3471, L3485, L3595; its lock at L651, L3386, L3444, L3594; all other hits are docs and tests.

### 3.2 Which errors enter the exit retry (FH-25)
- P2-S080 [FACT] _is_ltp_validation_error(exc) (OP L3330-3359) returns False for SLUnplaceableError (L3341-3342); for a
  BrokerError or OrderRejectedError it returns True when exc.context["kite_status_code"] == 16418 (L3345-3348), or when
  the lower-cased message contains "trigger price" or "ltp cannot be validated" (L3352-3355), or when
  context["rejection_reason"] contains one of them (L3351, L3356-3357); every other exception gives False (L3359).
  context is the dict that TradingSystemError stores at raise time (core/exceptions.py L47-49); what A04 puts into it is
  A04's contract.
  Check (P2 CHECK A): CONFIRMED — OP L3330-3359; core/exceptions.py L47-49.
- P2-S081 [FACT] Callers: OP L2911 in P1's _place_limit_triple_exits (FH-06), where True sends the trade to
  _add_to_exit_retry and returns (OP L2909-2919), and OP L3590 in _retry_limit_triple_exits (section 3.5). The only
  caller of _add_to_exit_retry is OP L2912 (grep of OP; no other file names it).
  Check (P2 CHECK A): CONFIRMED — OP L2909-2919 (test L2911, call L2912-2918, return L2919) and L3590; _add_to_exit_retry is called only at OP L2912 (git grep).
- P2-S082 [INTERPRETATION] The test keys on message text and one numeric code; a rejection of the same kind phrased
  differently would take the other branch (emergency exit and hard kill, OP L2921-2944). What the broker sends at
  runtime is UNKNOWN / NOT ESTABLISHED (A04).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, with UNKNOWN / NOT ESTABLISHED for the broker side, as labelled. OP L2921-2944 (log_exception L2922, CRITICAL L2923-2938, emergency exit L2940-2943, hard kill L2944).

### 3.3 Queueing, subscription and callback registration (FH-22; ledger L2-01, L2-08, L2-09, L1-100)
- P2-S083 [FACT] _add_to_exit_retry (OP L3361-3429) logs WARNING "order_placer.exit_ltp_validation_error_retry_queued"
  (L3377-3384), then under _pending_exit_retry_lock stores _ExitRetryParams(trade_id, fill_entry, qty_filled,
  avg_fill_price, reason, retry_count=0, enqueued_at=now_ist()) at key trade_id, replacing any earlier entry for that
  trade (L3386-3395).
  Check (P2 CHECK A): CONFIRMED — OP L3377-3384, L3386-3395.
- P2-S084 [FACT] It subscribes only when self._live_feed is not None and self._instrument_cache is not None (OP L3398):
  row = self._instrument_cache.get_by_symbol(symbol) (L3401); when row is not None it calls
  self._live_feed.subscribe([row.instrument_token]) (L3402-3404), registers the callback if not yet registered (L3407-3409)
  and logs INFO "order_placer.exit_retry_subscribed_to_ltp" (L3411-3418); otherwise ERROR
  "order_placer.exit_retry_symbol_not_in_cache" (L3419-3423). Any exception in L3400-3423 is caught: log_exception and
  ERROR "order_placer.exit_retry_subscribe_failed" (L3424-3429). The queued entry is not removed on any of these
  branches.
  Check (P2 CHECK A): CONFIRMED — OP L3398-3429.
- P2-S085 [FACT] (ledger L2-01) InstrumentCache.get_by_symbol returns the row or raises InstrumentNotFoundError; it never
  returns None (core/instrument_cache.py L223-236; A05 contract). So the "not in cache" branch (OP L3419-3423) cannot
  run: for a symbol missing from the cache, get_by_symbol raises at L3401, the handler at L3424-3429 logs
  "exit_retry_subscribe_failed", nothing is subscribed and, on a first add, the callback is not registered; the entry
  stays in the map (L3386-3395).
  Check (P2 CHECK A): CONFIRMED — core/instrument_cache.py L223-236 (raise at L231-235 when the lookup gives None; it never returns None). KNOWN DEFECT rule (A01 AUDIT 1.6) for the dead else branch: (a) holds (L3419-3423), (b) holds, (c) not established (whether a symbol absent from the cache can be queued is UNKNOWN, A05/A10), (d) fails (the handler L3424-3429 leaves the state the else branch would have left: entry queued, nothing subscribed; only the log event differs). FACT is the supported label. Open point 5, section D.
- P2-S086 [FACT] (ledger L2-01) The same call is made inside the tick callback for every pending entry, under the lock,
  before any tick is matched (OP L3449-3453). An entry whose symbol is missing from the cache makes get_by_symbol raise
  there, so _on_ltp_tick_for_retry raises before it removes or collects any entry (L3455-3486 not reached); the
  exception reaches the feed's consumer loop, which logs it as CRITICAL and continues (data/live_feed.py L602-617). The
  same happens at every later tick batch while that entry is in the map, and the only remover of an entry is L3485, which
  is not reached.
  Check (P2 CHECK A): CONFIRMED — OP L3444-3453 (mapping under the lock opened at L3444); no handler in L3431-3489; data/live_feed.py L602-618 (the CRITICAL call spans L613-618). KNOWN DEFECT rule (S086-S087): (a) holds (the `if row is not None` check at OP L3452 is a mechanism for a symbol with no row); (b) holds (get_by_symbol raises instead, so the check can never skip the entry and nothing in the method catches); (d) holds (no pending exit retry fires and the TTL never drops, against the FIX-061 docstring OP L458-461 and the H-3 comment L444-449); (c) not established (as P2-S085). KNOWN DEFECT is not supported; the labels as written are.
- P2-S087 [INTERPRETATION] (ledger L2-01) While one such entry is queued, no other pending exit retry can fire either
  (all entries are mapped in the same loop, L3450-3453), and the 180 s TTL cannot drop it because the TTL is tested only
  inside _retry_limit_triple_exits (L3511-3520), which is not reached. The entry stays until the process stops. Whether a
  symbol absent from the cache can reach this path at runtime is UNKNOWN / NOT ESTABLISHED (A05, A10).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled. OP L3450-3453; the only TTL test is L3511-3520, reached only through L3488-3489. KNOWN DEFECT test: P2-S086 note.
- P2-S088 [FACT] (ledger L2-09) The subscription at OP L3404 is reached only when (a) P1's placement raised an exception
  that _is_ltp_validation_error accepts (OP L2909-2912), (b) the placer has a live feed and an instrument cache (L3398),
  and (c) the symbol is in the cache (L3401-3402). On the committed wiring the placer is built with live_feed=live_feed
  (main.py L3080), the feed is constructed unconditionally (main.py L2927-2937) and connected at main.py L3947, and the
  cache is set at main.py L3088 from InstrumentCache.load, which leaves it None only if loading raised (main.py
  L2439-2449). Condition (a) is a broker response, so whether the path ran at runtime is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — OP L2909-2912, L3398, L3401-3402; main.py L3080, L2927-2938, L3947, L3088, L2439-2449.
  Resolution (Round 2 record, section 7, M03): the check's note on paper mode (its last sentence) is not carried:
  paper mode is out of scope (Document 08, section 2; BRIEF_COMMON section 3); the statement is unchanged.
- P2-S089 [FACT] (ledger L2-09; A05 contract) LiveFeedManager.subscribe increments its dormancy counter, whose comment
  names the exit retry as the "only latent caller" (data/live_feed.py L179-180), records the tokens and, when connected,
  subscribes the new ones in LTP mode (L181-197); the recorded set is re-subscribed at every connect (L324-352). OP never
  calls unsubscribe (grep of OP), so a token subscribed for an exit retry stays subscribed for the life of the process.
  Check (P2 CHECK A): CONFIRMED — data/live_feed.py L173-197 (comment L178-179, increment L180), L324-353 (re-subscribe L352-353); grep of OP: no unsubscribe and no unregister_callback.
- P2-S090 [FACT] (ledger L1-100, L2-08) Registration: if not self._ltp_callback_registered, OP calls
  self._live_feed.register_callback(self._on_ltp_tick_for_retry) and then sets the flag to True (OP L3407-3409). This
  check-then-set runs after the `with self._pending_exit_retry_lock` block has ended (L3386-3395) and under no other OP
  lock. The flag is never reset and OP never calls unregister_callback (grep of OP: the flag appears at L653, L3407,
  L3409 only).
  Check (P2 CHECK A): CONFIRMED — OP L3386-3395, L3407-3409; the flag appears at L653, L3407, L3409 only (grep).
- P2-S091 [FACT] (ledger L2-08; A05 contract) register_callback holds the feed's own lock and skips a callable only when
  an existing weak reference dereferences to the same object (`weak_cb() is fn`, data/live_feed.py L218-222); a bound
  method is stored as a WeakMethod (L224-227). unregister_callback uses the same identity test (L241-244).
  Check (P2 CHECK A): CONFIRMED — data/live_feed.py L211-232 (lock L218, identity test L220-222, WeakMethod L225-227), L234-244 (test L242).
- P2-S092 [INTERPRETATION] (ledger L2-08, L1-100) Each access to self._on_ltp_tick_for_retry creates a new bound-method
  object and a WeakMethod dereference creates another, so the feed's identity test does not match the same bound method
  (A05 LF-13 records this for the registry); OP's own flag is therefore the only guard against a second registration,
  and that flag is not protected against two _add_to_exit_retry calls running at once (P2-S090). If two such calls
  overlapped on different threads, both could register. The callback also cannot be removed through
  unregister_callback, and OP never tries. Whether two calls ever overlapped is UNKNOWN / NOT ESTABLISHED; which threads
  run P1's caller is P1's subject (A10 AL-18: synchronous delivery on the publisher's thread).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION (Python bound-method semantics are INTERPRETATION under the A01 AUDIT 1.6 convention). A05's record: A05_RECONCILED_TOPIC_RECORD_2026-11-17.md L313 (TG3: LF-13 to LF-15, the identity test cannot match a bound method).
- P2-S093 [INTERPRETATION] A double registration would make the consumer call the method twice for each tick batch, one
  call after the other on the consumer thread (data/live_feed.py L593-605; the feed calls each registered callback in
  turn with the same batch, L602-606), and the first call runs its collected retries before it returns (OP
  L3488-3489). The second call finds the entries already deleted by the first (OP L3485), except an entry whose retry
  failed again with an LTP-validation error at retry_count < 3, which is put back in the map at once (OP L3590-3595);
  the second call, on the same batch, maps and fires it again (L3448-3489). One batch can therefore fire such an entry
  twice, using two of its three attempts; "at most once" holds only for entries that are not re-queued. Whether a
  double registration occurred is UNKNOWN / NOT ESTABLISHED.
  (corrected at check: P2 CHECK A, P2-S093)
  Check (P2 CHECK A): CORRECTED — Correct fact (INTERPRETATION; whether a double registration occurred is UNKNOWN / NOT ESTABLISHED): the consumer would call the method twice per batch, one call after the other (data/live_feed.py L602-606), and the first call runs its collected retries before it returns (OP L3488-3489). An entry whose retry fails again with an LTP-validation error at retry_count < 3 is put back in the map at once (OP L3590-3595), so the second call, on the same batch, maps and fires it again (L3448-3489). One batch can therefore fire such an entry twice, using two of its three attempts; the draft's "at most once" holds only for entries that are not re-queued.
  Draft wording:
  > - P2-S093 [INTERPRETATION] A double registration would make the consumer call the method twice for each tick batch, one
  > call after the other on the consumer thread (data/live_feed.py L593-605); the second call finds the entries already
  > deleted by the first (OP L3485), so one batch fires each entry at most once.

### 3.4 The tick callback (FH-23)
- P2-S094 [FACT] _on_ltp_tick_for_retry(ticks) (OP L3431-3489) runs on the feed's single consumer thread, which calls
  each registered callback with the batch of ticks that have a token and a non-zero last_price (data/live_feed.py
  L526-545, L576-605). It returns at once for an empty batch (L3438-3439) and, under the lock, when the map is empty
  (L3444-3446).
  Check (P2 CHECK A): CONFIRMED — data/live_feed.py L526-545 (docstring: one consumer thread), L576-590 (filter: token present, last_price neither None nor 0.0), L593-606; OP L3438-3439, L3444-3446. A dead consumer is restarted by the health check (data/live_feed.py L626-664), still one consumer at a time.
- P2-S095 [FACT] Under the lock it maps instrument_token -> symbol for every pending entry (only when the cache is not
  None, L3448-3453), then for each tick with a mapped token and last_price > 0 (L3455-3460) collects every pending entry
  of that symbol, logs INFO "order_placer.exit_retry_first_ltp_received" with the LTP and retry_count, deletes the entry
  from the map and appends it to a local list (L3462-3486). After the lock is released it calls
  _retry_limit_triple_exits(params) for each collected entry, one after the other, on the consumer thread (L3488-3489);
  the comment says "collect work under lock, execute retries outside lock" (L3441-3442).
  Check (P2 CHECK A): CONFIRMED — OP L3441-3489 (mapping L3448-3453, tick loop L3455-3460, collection L3464-3486, INFO L3475-3483, delete L3485, append L3486, retries L3488-3489).
- P2-S096 [FACT] The tick's price is not passed on: the retry uses the queued fill_entry.sl_price, avg_fill_price and
  qty_filled (OP L3559-3586). The tick only triggers the attempt. When the cache is None, no token is mapped and no
  entry ever fires (L3449-3453).
  Check (P2 CHECK A): CONFIRMED — OP L3558-3586, L3449-3460.
- P2-S097 [FACT] No exception handling exists in _on_ltp_tick_for_retry (OP L3431-3489): an exception from the mapping
  loop or from _retry_limit_triple_exits leaves the method, and the consumer loop catches it, logs CRITICAL and goes on
  (data/live_feed.py L602-617). Entries collected after the one that raised are not processed in that call and are no
  longer in the map (deleted at L3485), so they are not retried.
  Check (P2 CHECK A): CONFIRMED — OP L3431-3489 has no try; data/live_feed.py L605-618. Open point 6, section D.
- P2-S098 [INTERPRETATION] Each fired entry runs broker calls (placement, and on failure the emergency exit's positions
  read, quote and order, section 5) on the feed's consumer thread, so while it runs no other tick consumer registered on
  the feed is served (single consumer thread, data/live_feed.py L526-535). The duration is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled; data/live_feed.py L526-529, L602-606. The hard kill, when fired, also runs on this thread (OP L3626, L3647, L3702).

### 3.5 The retry (FH-24, OP L3491-3777)
- P2-S099 [FACT] Stale drop: when enqueued_at is set and (now_ist() - enqueued_at) > 180 s, WARNING
  "order_placer.exit_retry_dropped_stale" and return (OP L3510-3520): no placement, no emergency exit, no hard kill, no
  notification, no database write. enqueued_at is set once when the trade is queued (L3394) and is not refreshed when the
  entry is re-queued (L3594-3595 re-adds the same object), so the 180 s run from the first queueing.
  Check (P2 CHECK A): CONFIRMED — OP L3510-3520, L3394, L3594-3595. Open point 6, section D.
- P2-S100 [FACT] Fresh re-read: get_trade_for_tgt_retry (OP L3523; SS L1701-1729); no row or status not OPEN or PARTIAL:
  WARNING "order_placer.exit_retry_skipped_closed" and return (L3524-3530).
  Check (P2 CHECK A): CONFIRMED — OP L3523-3530; SS L1701-1729.
- P2-S101 [FACT] SL already standing: when get_sl_order_for_trade(trade_id) is not None (any non-terminal SL row,
  SS L1750-1770), INFO "order_placer.exit_retry_sl_exists_place_tgt_only", a call to self.retry_tgt_for_trade(trade_id)
  and return (OP L3536-3542). The return value of retry_tgt_for_trade is discarded, and the path sets no needs_tgt_retry
  flag.
  Check (P2 CHECK A): CONFIRMED — OP L3532-3542 (comment L3532-3535, test L3536, INFO L3537-3540, call L3541, return L3542); SS L1750-1770 (excludes CANCELLED, COMPLETE, FAILED, EXPIRED, REJECTED). The flag's only writers are OP L2620 and ORC L4461 (grep).
- P2-S102 [INTERPRETATION] So when the SL exists but retry_tgt_for_trade does not place the TGT ("failed" or
  "skipped_unplaceable"), nothing in this path arranges another TGT attempt; the TGT-retry manager picks the trade up only
  if some other path set needs_tgt_retry (P2-S024). An exception from retry_tgt_for_trade here (P2-S065) leaves the
  callback (P2-S097).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION. No try around OP L3541; retry_tgt_for_trade sets no needs_tgt_retry (writers OP L2620, ORC L4461 only).
- P2-S103 [FACT] Otherwise: retry_count += 1 (OP L3544) and INFO "order_placer.exit_retry_attempt" (L3548-3556); the
  quantity is the queued qty_filled, not re-read (L3560); (FH-36 cited only, OP L3565 and L3570) actual_tgt_price =
  calc_tgt_price(direction=fill_entry.direction, entry_price=avg_fill_price, sl_price=fill_entry.sl_price,
  rr_ratio=_resolve_fill_rr(fill_entry.tgt_risk_reward, ...)) (L3564-3572), used as the TGT price and as the verify
  target; then self._engine.place_deferred_exits(order_protocol="LIMIT_TRIPLE", symbol, entry_side=fill_entry.side,
  qty=qty_filled, sl_price=fill_entry.sl_price, tgt_price=actual_tgt_price, intent=fill_entry.intent, trade_id,
  tag=trade_id, entry_fill=avg_fill_price) (L3574-3586). FEE routes a LIMIT_TRIPLE request to LIM.place_exits (FEE
  L179-180, L205-211) unless its DELIVERY gate takes it (FEE L151-177, comment L146-150; P5). The placement itself is P1's (FH-08, FH-10).
  (corrected at check: P2 CHECK A, P2-S103)
  Check (P2 CHECK A): CORRECTED — Line references: FEE selects LIM for LIMIT_TRIPLE at FEE L179-180 (L178 is blank) and calls place_exits at L205-211; the DELIVERY gate is FEE L151-177 with its comment L146-150 (ledger Revision 2, FH-08, which corrects the Revision 1 range the draft uses). Label FACT unchanged; the rest is right: OP L3544, L3548-3556, L3560, L3564-3572, L3574-3586; the same price is the verify target at L3765.
  Draft wording:
  > - P2-S103 [FACT] Otherwise: retry_count += 1 (OP L3544) and INFO "order_placer.exit_retry_attempt" (L3548-3556); the
  > quantity is the queued qty_filled, not re-read (L3560); (FH-36 cited only, OP L3565 and L3570) actual_tgt_price =
  > calc_tgt_price(direction=fill_entry.direction, entry_price=avg_fill_price, sl_price=fill_entry.sl_price,
  > rr_ratio=_resolve_fill_rr(fill_entry.tgt_risk_reward, ...)) (L3564-3572), used as the TGT price and as the verify
  > target; then self._engine.place_deferred_exits(order_protocol="LIMIT_TRIPLE", symbol, entry_side=fill_entry.side,
  > qty=qty_filled, sl_price=fill_entry.sl_price, tgt_price=actual_tgt_price, intent=fill_entry.intent, trade_id,
  > tag=trade_id, entry_fill=avg_fill_price) (L3574-3586). FEE routes a LIMIT_TRIPLE request to LIM.place_exits (FEE
  > L178-179, L205-211) unless its DELIVERY gate takes it (FEE L150-175; P5). The placement itself is P1's (FH-08, FH-10).
- P2-S104 [FACT] On an exception that is an LTP-validation error with retry_count < MAX_RETRIES (3): the same params
  object is re-added under the lock and WARNING "order_placer.exit_retry_still_failing_ltp" (OP L3590-3606).
  Check (P2 CHECK A): CONFIRMED — OP L3587-3606 (re-add of the same object L3594-3595; WARNING L3597-3605).
- P2-S105 [FACT] On an LTP-validation error with retry_count >= 3: log_exception, CRITICAL
  "order_placer.exit_retry_exhausted LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED", then
  _emergency_market_exit(trade_id, fill_entry, qty_filled, reason="sl_retries_exhausted_after_3") and
  _fire_hard_kill_for_unprotected_position(trade_id, exc) (OP L3607-3627). On any other exception: log_exception,
  CRITICAL "order_placer.exit_retry_non_ltp_error LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED", the same two calls
  with reason "sl_retry_non_ltp_error: <type>" (L3629-3648). Sections 4 and 5 describe the two calls.
  Check (P2 CHECK A): CONFIRMED — OP L3607-3627 (reason built from MAX_RETRIES, L3624), L3629-3648.
- P2-S106 [FACT] (E19 limits) The exit retry therefore makes at most three placement attempts after the first failed
  placement (retry_count 1 and 2 re-queue, 3 escalates; OP L3544, L3592), each started by a tick with LTP > 0 for the
  symbol, and only within 180 s of the first queueing (P2-S099). There is no backoff between attempts other than the
  arrival of the next qualifying tick (L3455-3489).
  Check (P2 CHECK A): CONFIRMED — OP L3544, L3592, L3510-3520, L3455-3489. A fire that finds an SL standing (L3536-3542) returns before the count and uses no attempt.
- P2-S107 [FACT] (ledger L1-096) Texts: the method's docstring says "After MAX_RETRIES: triggers soft_kill and logs
  CRITICAL" (OP L3496-3497); the FIX-028 docstring says "retry up to 4 times with backoff; on final failure, trigger
  soft_kill (not hard_kill)" (OP L1802-1804); OP-NS5 says to fire kill_switch.hard_kill (OP L141-145) and, in its
  22-Jul-2026 update, that the hard kill is retained as an anomaly circuit-breaker after the FIX-148 emergency exit (OP
  L146-160). The code calls no soft_kill anywhere in OP (grep of OP: "soft_kill" appears only in comments and
  docstrings, OP L1324, L1803, L3497); the exhausted and non-LTP branches call the emergency exit and the hard-kill
  helper (P2-S105).
  Check (P2 CHECK A): CONFIRMED — OP L3496-3497, L1802-1804, L141-145, L146-160; grep of OP: "soft_kill" only at L1324, L1803, L3497, all comments or docstrings.
- P2-S108 [HISTORICAL] OP-NS5's update records that the hard kill was retained by "Rama, Decision 7, 22-Jul" and cites
  live firings on 15, 16 and 19 June (OP L151-155). Legacy text; not verified here.
  Check (P2 CHECK A): CONFIRMED — HISTORICAL; the quoted words are at OP L152-155, inside the cited L151-155.
- P2-S109 [FACT] Success with a GTT result: when legs.is_gtt is True, _finalize_cnc_gtt(trade_id, fill_entry,
  qty_filled, legs, "exit_retry") and return (OP L3650-3654; P5's FH-34).
  Check (P2 CHECK A): CONFIRMED — OP L3650-3654; FEE L151-177 (is_gtt=True at L175); ExitLegsResult.is_gtt defaults False (LIM L108).
- P2-S110 [FACT] With no product resolver: CRITICAL "order_placer.exit_retry_no_product_resolver" and return (OP
  L3657-3662), leaving the legs just placed at the broker with no orders row, no fill-map entry and no tracking. Not
  taken on the committed wiring (main.py L3070).
  Check (P2 CHECK A): CONFIRMED — OP L3656-3662; main.py L3070 (resolver built at main.py L2349).
- P2-S111 [FACT] Otherwise product = self._product_resolver.resolve(fill_entry.intent) (OP L3664, outside any try) and
  two OrderInsertSpec rows: SL (broker id legs.sl_broker_order_id, order_type legs.sl_order_type, price legs.sl_price,
  trigger legs.sl_trigger_price) and TGT (broker id legs.tgt_broker_order_id, "LIMIT", price legs.tgt_price), both with
  qty_requested = qty_filled and variety "regular" (L3665-3688), written by insert_orders_atomic (L3690-3691).
  Check (P2 CHECK A): CONFIRMED — OP L3664-3691; broker/product_resolver.py L95-125 (raises ValueError or ProductNotSupportedError).
- P2-S112 [FACT] On a persistence exception: log_exception, CRITICAL "order_placer.exit_retry_persist_failed",
  _cancel_broker_orders([legs.sl_broker_order_id, legs.tgt_broker_order_id], reason="exit_retry_persist_failed: <type>")
  and _fire_hard_kill_for_unprotected_position(trade_id, persist_exc), then return (OP L3692-3703). No emergency exit is
  called on this branch: the position is left with its just-placed legs cancelled (section 6) and the hard kill fired
  (section 4).
  Check (P2 CHECK A): CONFIRMED — OP L3692-3703.
- P2-S113 [FACT] The success path does not test legs.tgt_placed (OP L3650-3777; the only test of tgt_placed in OP is
  at L2961, in P1's _place_limit_triple_exits, which sends an SL-only result to _persist_sl_only_protected,
  OP L2961-2965). LIM.place_exits returns an SL-only result with tgt_placed=False and tgt_broker_order_id,
  tgt_internal_id and tgt_price all None when the TGT is unplaceable or not placed (LIM L433-446, returned at L463, L490
  and L502), and FEE returns that result unchanged (FEE L205-211).
  Check (P2 CHECK A): CONFIRMED — grep: OP L2961 is the only tgt_placed test in OP; LIM L73-110 (docstring L75-87), L433-446, L463, L490, L502; FEE L205-211. Precision: "not placed" is a BrokerError from the TGT placement (LIM L465-490) or an empty broker id (L492-502); any other exception from the TGT placement propagates with the SL live (P2-M04). Open point 1, section D.
- P2-S114 [FACT] For such a result the TGT spec carries price=None (OP L3686). insert_orders_atomic evaluates
  `spec.price if spec.price > 0 else None` for each row (OM L387); INTERPRETATION (Python semantics): for None this
  comparison raises TypeError in Python 3.
  The SL row was inserted first in the same transaction (OM L361-391), and the store transaction rolls back on any
  exception and re-raises (SS L506-541, ROLLBACK at L534-541). The exception is caught at OP L3692, so the persistence
  branch of P2-S112 runs: the call cancels [the live SL's broker id, None] and fires the hard-kill helper.
  (corrected at check: P2 CHECK A, P2-S114)
  Check (P2 CHECK A): CORRECTED — Label only; the facts are right: OP L3679 and L3686 (TGT broker id and price None); OM L361-391 (the SL row is executed first; the TGT row's parameters, evaluated at L387, fail before its execute); SS L505-541 (BEGIN IMMEDIATE L531, ROLLBACK L534-541, re-raise L541); OP L3692-3703. The clause "for None this comparison raises TypeError in Python 3" is language semantics: INTERPRETATION under the A01 AUDIT 1.6 convention, as the draft itself labels P2-S092 and P2-S200; the rest is FACT. KNOWN DEFECT test: P2-S115 note.
  Draft wording:
  > - P2-S114 [FACT] For such a result the TGT spec carries price=None (OP L3686). insert_orders_atomic evaluates
  > `spec.price if spec.price > 0 else None` for each row (OM L387); for None this comparison raises TypeError in Python 3.
  > The SL row was inserted first in the same transaction (OM L361-391), and the store transaction rolls back on any
  > exception and re-raises (SS L506-541, ROLLBACK at L534-541). The exception is caught at OP L3692, so the persistence
  > branch of P2-S112 runs: the call cancels [the live SL's broker id, None] and fires the hard-kill helper.
- P2-S115 [INTERPRETATION] So on the exit-retry path an SL-only placement result (SL live, TGT not placed) ends with the
  live SL being cancelled and the hard kill fired, where P1's first-placement path keeps the SL and flags the TGT retry
  (OP L2955-2975, FIX-190 Bug C; LIM L79-85 says the caller "must NOT treat this as POSITION_UNPROTECTED"). What the
  cancel does with the None id is in section 6. This is a static reading of the code; whether it occurred is UNKNOWN /
  NOT ESTABLISHED. Point for the AUDIT, where the KNOWN DEFECT test is applied; not labelled KNOWN DEFECT here.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L2955-2975; LIM L79-86. KNOWN DEFECT rule (A01 AUDIT 1.6): (a) fails: the exit-retry path has no handler, check or branch for an SL-only result (no tgt_placed test in OP L3650-3777); FIX-190's mechanism is in LIM (L428-446) and P1's caller (OP L2955-2975), and the path omits it, which the A01 AUDIT treats as a requirement the path omits, not a failing mechanism (C10e). (Taking OM L387's comparison as the mechanism instead, (c) fails: OrderInsertSpec.price is typed float, OM L81.) (b) holds for the consequence (certain for a None price); (c) holds (LIM L79-86, L428-432, L447-450: made for a rejected or unplaceable TGT, which needs only broker or market conditions); (d) holds on the sources that name the case (LIM L79-86, L428-432; OP L2955-2960). KNOWN DEFECT is not supported. Open point 1, section D.
- P2-S116 [FACT] Registration after a full success: under _fill_map_lock the SL entry (reservation_id from fill_entry,
  leg SL, order_protocol "LIMIT_TRIPLE"), then track(SL, expected_price=legs.sl_trigger_price); then the TGT entry and
  track(TGT, expected_price=legs.tgt_price); INFO "order_placer.exit_retry_success" (OP L3705-3756). Any exception in
  this block is caught: log_exception and CRITICAL "order_placer.exit_retry_track_failed" (L3771-3776), with no cancel,
  no hard kill and no emergency exit.
  Check (P2 CHECK A): CONFIRMED — OP L3705-3756, L3771-3776.
- P2-M01 [FACT; occurrence UNKNOWN / NOT ESTABLISHED] (FH-24) The exit retry's two store reads are outside any try:
  get_trade_for_tgt_retry (OP L3523; SS L1701-1729) and get_sl_order_for_trade (OP L3536; SS L1750-1770). Both run
  through StateStore.fetch_one (SS L564-574), which catches nothing. An exception from either leaves
  _retry_limit_triple_exits before retry_count is incremented (OP L3544) and before any placement, re-queue, emergency
  exit or hard kill; it then leaves _on_ltp_tick_for_retry (no handler, OP L3431-3489) and is logged CRITICAL by the
  feed (data/live_feed.py L605-618). The entry was already deleted from the map (OP L3485), so it is not retried, and
  the batch's remaining collected entries (OP L3486-3489), also deleted, are not attempted. Nothing is written to the
  store. The draft gives the reads without this path (P2-S100, P2-S101) and lists the escapes from the mapping loop,
  OP L3541 and OP L3664 but not these two (P2-S187, P2-S193 (c), corrected in section A). Whether such a read error
  occurs at runtime is UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT rule: (a) fails (no handler for the case on the path:
  an omission, C10e); not supported.
  (added at check: P2 CHECK section B)
  Resolution (Round 2 record, section 7, M01): ADOPTED: OP L3523 and L3536 come before the only try (L3574); the entry
  was already deleted (OP L3485); L3488-3489 have no try; the feed catches and logs CRITICAL (data/live_feed.py
  L605-618). KNOWN DEFECT (section 10): (a) fails; not supported.
- P2-M04 [FACT; INTERPRETATION; occurrence UNKNOWN / NOT ESTABLISHED] (FH-24, FH-28, FH-29; LIM's leg handling is P1's,
  FH-10) On the exit retry, an exception other than BrokerError from the TGT placement leaves LIM.place_exits with the
  SL already live: LIM catches only BrokerError around the TGT place_order (LIM L465-490), after the SL was placed (LIM
  L381-414). Two such exceptions can arise: the adapter's ValueError for a LIMIT price of 0 or less (ZA L2106-2109,
  raised before the paper branch and the limiter, ZA L555-562), because the exit retry computes the TGT with no
  positivity test (OP L3563-3586; compare retry_tgt_for_trade OP L2723, L2733-2734) and LIM's band clamp, which turns
  such a price into an SL-only result, runs only when a band is available (LIM L319-356, L452-463; price_math
  L335-339); and RateLimitAbortedError from the acquire outside the adapter's try (ZA L622; broker/rate_limiter.py
  L236-244) when the shutdown event is set while the TGT leg waits for a token. Neither is an LTP-validation error (OP
  L3341-3359), so OP takes the non-LTP branch: CRITICAL, _emergency_market_exit and the hard kill (OP L3587,
  L3629-3648). The live SL has no orders row (rows are written only at OP L3690-3691, after a normal return) and no
  fill-map entry, so the emergency exit's resting-exit cancel, which reads only the orders table (OP L3831-3858), does
  not cancel it, although its comment gives the purpose as stopping resting SL/TGT that "survive as orphans that later
  re-fire into a naked position" (OP L3877-3879); the closing order is then placed (OP L3927-3947). Whether the hard
  kill's own cancellation reaches that SL is A13's. The draft gives the non-LTP branch (P2-S105) and the band clamp's
  refusal (P2-S196) but not this path with a live, unrecorded SL. KNOWN DEFECT rule for the resting-exit cancel: (a)
  holds (it is the mechanism for resting legs before an emergency flatten, OP L3832-3833, L3877-3879); (b) holds (an SL
  with no orders row is never selected); (c) not established (the case needs a TGT of 0 or less with no band, or a
  shutdown abort between the legs); (d) fails (its docstring calls the cancel "Best-effort", L3833). Not supported.
  (added at check: P2 CHECK section B)
  Resolution (Round 2 record, section 7, M04; section 11, C-1): ADOPTED: LIM L465-490 catches only BrokerError, after
  the SL at L381-414; ValueError at ZA L2106-2109; RateLimitAbortedError from the acquire at ZA L622 (outside the try
  at L638); OP L3587-3648; the resting-exit cancel reads only orders rows (OP L3831-3858). Claude's cross-reference:
  the same mechanism answers P1-S037's handoff question for the first placement (OP L2909-2944, emergency exit at
  L2940): an SL accepted by the failed attempt has no orders row and is not cancelled before the closing order.
  Recorded once here, with a pointer from P1-S037. KNOWN DEFECT (section 10): (c) not established; (d) fails; not
  supported.

### 3.6 The verification call at OP L3763 (FH-14, P2 side)
- P2-S117 [FACT] After the registrations, inside the same try, the path calls _verify_exits_placed(trade_id,
  symbol=fill_entry.symbol, protocol="LIMIT_TRIPLE", intended_sl=fill_entry.sl_price, intended_tgt=actual_tgt_price,
  qty_filled, sl_clamp_price=(legs.sl_trigger_price if legs.sl_clamped else None), tgt_clamp_price=(legs.tgt_price if
  legs.tgt_clamped else None)) (OP L3763-3769). The keywords match the method's signature (OP L4213-4224). It returns
  None and the caller uses nothing from it; its docstring says it is "ALERT-ONLY — never cancels or re-places" and
  records the verdict on the trade (OP L4225-4229). An exception from it is caught by the same handler as the
  registrations (L3771-3776). Its body (reads, the verdict write, alerts) is P1's (FH-14, FH-15, FH-16).
  Check (P2 CHECK A): CONFIRMED — OP L3763-3769, L4213-4224, L4225-4229, L3771-3776.
- P2-S118 [HISTORICAL] The comment at OP L3758-3762 records that the call previously passed a `legs=legs` keyword the
  method does not accept, "masked because this retry path was itself dead until 23-Jun; fixed here". Legacy text; the
  runtime history is not verified.
  Check (P2 CHECK A): CONFIRMED — HISTORICAL; OP L3758-3762.

## 4. Protection failure: the hard-kill path, marking the trade exiting, cancelling resting exits
Statements P2-S119 to P2-S133. Code: FH-26 OP L3780-3815; FH-27 OP L3817-3829; FH-28 OP
L3831-3858. The kill switch itself is A13's: only the call and its consequence for the position are recorded. Lead: A10
P5-S009.

### 4.1 The hard-kill helper (FH-26; B7 failure paths)
- P2-S119 [FACT] _fire_hard_kill_for_unprotected_position(trade_id, exc) (OP L3780-3815): when self._kill_switch is
  None it logs CRITICAL "order_placer.hard_kill_not_configured LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED" and
  returns (L3795-3801); otherwise it calls self._kill_switch.hard_kill(reason=f"LIMIT_TRIPLE exits failed after ENTRY
  filled: {type(exc).__name__}: {exc}", triggered_by="order_placer._place_limit_triple_exits") (L3802-3809); any
  exception gives log_exception and CRITICAL "order_placer.hard_kill_failed" (L3810-3815). It returns None, never
  re-raises, takes no lock, writes nothing itself and sends no notification itself. main.py passes kill_switch (main.py
  L3069), so the None branch is not taken on the committed wiring.
  Check (P2 CHECK A): CONFIRMED — OP L3780-3815; main.py L3069.
- P2-S120 [FACT] Its 13 callers are all in OP: L2579 and L2611 (P1's _persist_sl_only_protected, OP L2554), L2944,
  L2988, L3042 and L3101 (P1's _place_limit_triple_exits, OP L2825), L3219, L3229, L3268 and L3305 (P1's
  _place_co_tgt_exit, OP L3128), and L3626, L3647 and L3702 (P2's _retry_limit_triple_exits) (grep of OP; no other file
  calls it). The reason text and triggered_by are the same literal for every caller, the cover-order and SL-only callers
  included (OP L3804-3808).
  Check (P2 CHECK A): CONFIRMED — git grep: the 13 calls listed, none outside OP in non-test code; enclosing methods OP L2554, L2825, L3128, L3491; literal at OP L3804-3808.
- P2-S121 [FACT] (A13 contract; call only) KillSwitch.hard_kill(reason, triggered_by) (KS L690-754): under the kill
  switch's lock, when not already HARD_KILL, it persists the state first (KS L725-727; comment "if this raises, abort")
  and sets the in-memory state (L729-733); it then publishes the event and logs CRITICAL "HARD_KILL ACTIVATED" (L745-751)
  and runs its cancellation (L753-754). Its docstring says it blocks all orders and attempts to cancel open broker orders
  (L694), that on the adapter path the flatten is dispatched to a worker and the call returns at once (L700-705), and
  that a repeat call starts no second flatten worker (L715-717). OP ignores the returned CancellationReport (OP
  L3803-3809); an exception from hard_kill (for example a persist failure) is caught by OP as "hard_kill_failed" (OP
  L3810-3815).
  Check (P2 CHECK A): CONFIRMED — KS L690-754 (lock L721, persist L725-727, state L729-733, publish and CRITICAL L745-751, _run_cancel L753-754; docstring L694, L700-705, L715-717); OP L3803-3815.
- P2-S122 [FACT] (A13 contract) The kill switch's flatten works on trades whose status is in ("OPEN", "PARTIAL",
  "PENDING_FILL") (KS L93). A trade that P2's code has marked EXITING is outside that set. What the flatten worker does
  is A13's subject (pointer).
  Check (P2 CHECK A): CONFIRMED — KS L93 (A13; pointer only).
- P2-S123 [FACT] In P2's caller, the hard kill is fired after _emergency_market_exit has returned, whatever it returned
  (the bool is not read; OP L3622-3626, L3643-3647), and on the persistence-failure branch after the cancel of the
  just-placed legs with no emergency exit (L3698-3702). If _emergency_market_exit raises (P2-S146), the hard-kill call
  after it is not reached: there is no try around OP L3622 or L3643.
  Check (P2 CHECK A): CONFIRMED — OP L3622-3626, L3643-3647, L3698-3702; both emergency-exit calls run inside the handler of the try at L3574, which does not cover its own handler.
- P2-S124 [INTERPRETATION] The position-level consequence of the hard kill from P2's code is therefore what A13's flatten
  does for trades still OPEN, PARTIAL or PENDING_FILL: a trade that the emergency exit marked EXITING is left to its
  emergency order and to A12's stuck-EXITING handling, while a trade whose emergency exit failed (not marked EXITING,
  P2-S150) stays in the flatten's set. Runtime outcomes are UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; KS L93; OP L3894, L3960.
- P2-S125 [FACT] P2's exit paths do not consult the kill switch: _on_ltp_tick_for_retry (OP L3431-3489),
  _retry_limit_triple_exits (L3491-3777), _emergency_market_exit (L3860-4024) and retry_tgt_for_trade (L2660-2823) make
  no is_active call, and the adapter's place_order has no kill-switch test (a grep of ZA for "kill" finds only comments,
  ZA L1422 and L2361). Only the TGT-retry manager checks it (TRM L273-278).
  Check (P2 CHECK A): CONFIRMED — grep of OP: is_active only at L1050 and L1335 (entry paths; L39 is the module docstring); ZA "kill" at L1422, L2361 (and L1237 without case), all comments; TRM L273-278.
- P2-S126 [INTERPRETATION] So after one trade's failure fires HARD_KILL, another trade's pending exit retry or emergency
  exit can still place orders while the kill switch's flatten worker runs (P2-S125, P2-S121). Whether this happened is
  UNKNOWN / NOT ESTABLISHED. P7 consolidates the cross-path races.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; no kill-switch test on these paths (P2-S125).

### 4.2 Marking the trade EXITING (FH-27)
- P2-S127 [FACT] _mark_trade_exiting(trade_id) (OP L3817-3829) runs, in one store transaction, UPDATE trades SET status =
  'EXITING', updated_at = now WHERE trade_id = ? (L3821-3825), with no status predicate; any exception gives WARNING
  "order_placer: mark EXITING failed" and is swallowed (L3826-3829). Its docstring gives the purpose: "so a concurrent
  flatten path does not re-select and double-sell it" (L3818-3819).
  Check (P2 CHECK A): CONFIRMED — OP L3817-3829 (docstring L3818-3819, UPDATE L3821-3825, handler L3826-3829).
- P2-S128 [FACT] (A03 trigger relied on) trg_trades_terminal_status_guard aborts an UPDATE OF status on a trades row
  whose old status is CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or REJECTED* when the new status differs (core/schema.sql
  L291-300); the abort reaches Python as sqlite3.IntegrityError (core/schema.sql L287). So on a closed row
  _mark_trade_exiting fails and logs the WARNING above; on an OPEN, PARTIAL, PENDING_FILL or EXITING row it writes EXITING
  and moves updated_at. The trigger is created with IF NOT EXISTS at boot (core/schema.sql L288-291); whether it
  exists in the production database is UNKNOWN / NOT ESTABLISHED (A03).
  Check (P2 CHECK A): CONFIRMED — core/schema.sql L291-300 (trigger), L288-291 (IF NOT EXISTS, re-applied at boot). The IntegrityError class rests on the schema comment L287, an intent source (sqlite3 behaviour is INTERPRETATION under the A01 AUDIT 1.6 convention); the outcome does not depend on the class, since OP L3826 catches any Exception.
- P2-S129 [FACT] Its callers are _emergency_market_exit only, at OP L3894 (the broker reports flat; nothing placed) and
  L3960 (after the emergency order was accepted) (grep of OP). The kill switch has its own method of the same name
  (KS L1521); the structure-exit manager's method is _mark_exiting (orders/structure_exit_manager.py L349, P4); neither
  is studied here.
  (corrected at check: P2 CHECK A, P2-S129)
  Check (P2 CHECK A): CORRECTED — Minor: the structure-exit manager's method is named _mark_exiting (orders/structure_exit_manager.py L349, docstring "Mark the trade EXITING"), not _mark_trade_exiting; only the kill switch has a method of the same name (KS L1521). The rest is right: OP's method is called only at OP L3894 and L3960 (git grep). Label FACT unchanged.
  Draft wording:
  > - P2-S129 [FACT] Its callers are _emergency_market_exit only, at OP L3894 (the broker reports flat; nothing placed) and
  > L3960 (after the emergency order was accepted) (grep of OP). The kill switch and the structure-exit manager have their
  > own methods of the same name (KS L1521; orders/structure_exit_manager.py L349, P4), not studied here.
- P2-S130 [INTERPRETATION] The EXITING write follows the order placement (OP L3929-3960), so between the positions read
  (L3886) and the write another flatten path that selects OPEN, PARTIAL or PENDING_FILL still sees the trade. On the
  "already flat" branch the trade becomes EXITING with no exit order from this path (L3889-3895), and its resolution is
  left to A12's stuck-EXITING reader (SS L1468-1508). Runtime timing is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; OP L3886-3895, L3929-3960; SS L1468-1508.

### 4.3 Cancelling the trade's resting exits (FH-28)
- P2-S131 [FACT] _cancel_trade_resting_exits(trade_id) (OP L3831-3858) reads SELECT order_id FROM orders WHERE trade_id
  = ? AND leg IN ('SL','TGT') AND status NOT IN ('CANCELLED','FAILED','EXPIRED','COMPLETE') (L3835-3840), keeps the
  truthy order_id values (L3846-3849) and, when there are any, calls _cancel_broker_orders(ids,
  reason=f"emergency_exit_cancel_resting:{trade_id}") (L3855-3858); a read exception gives WARNING "order_placer: query
  resting exits failed" and return (L3850-3854).
  Check (P2 CHECK A): CONFIRMED — OP L3831-3858.
- P2-S132 [FACT] Its exclusion list has four values and omits REJECTED, which _TERMINAL_ORDER_STATUSES (OP L435-437) and
  the SL lookup's SQL (SS L1764-1765) include, so a row in REJECTED status is sent for cancellation. EOD legs are not
  read (leg IN ('SL','TGT') only).
  Check (P2 CHECK A): CONFIRMED — OP L3837-3838 against L435-437 and SS L1764-1765.
- P2-S133 [FACT] Its only caller is _emergency_market_exit, at OP L3879, before the positions read (grep of OP). The
  emergency exit does not look at the cancel's outcome before it reads positions and places its order (L3879-3886);
  section 6 describes what _cancel_broker_orders does.
  Check (P2 CHECK A): CONFIRMED — git grep: in OP only L3879; KS and the structure-exit manager have their own _cancel_trade_resting_exits (KS L1598; orders/structure_exit_manager.py L365), which do not call OP's. OP L3879-3888.

## 5. The emergency market exit (quantity, price, order, writes, failures)
Statements P2-S134 to P2-S158. Code: FH-29 OP L3860-4024 (_emergency_market_exit), with
_tick_for (OP L4026-4034) and _fetch_ltp (OP L4036-4064). The quantity helpers are A04's (call and contract only); the
price helper is A09's (call site, inputs, returned value and use only); the adapter is A04's. Leads: A10 P5-S054, P5-S056
(the D-49 items); the code below is my own reading.

### 5.1 Entry, sequence and the guards it does not have
- P2-S134 [FACT] _emergency_market_exit(trade_id, fill_entry, qty, reason) -> bool (OP L3860-3862). Docstring: "FIX-148
  (GAP 1): Best-effort emergency MARKET exit when SL placement fails permanently. Returns True if order was successfully
  placed." and "Does NOT handle capital release" (OP L3864-3868). Its three callers are OP L2940 (P1's
  _place_limit_triple_exits, non-LTP exception; qty_filled; reason "sl_placement_failed: <type>"), OP L3622 (P2's retry,
  retries exhausted; reason "sl_retries_exhausted_after_3" via params.MAX_RETRIES) and OP L3643 (P2's retry, non-LTP
  error; reason "sl_retry_non_ltp_error: <type>") (grep of OP). All three discard the returned bool and call
  _fire_hard_kill_for_unprotected_position on the next line (OP L2944, L3626, L3647); none wraps the call in a try.
  Check (P2 CHECK A): CONFIRMED — OP L3860-3868; callers L2940 (inside the handler that starts at L2909), L3622, L3643; next lines L2944, L3626, L3647.
- P2-S135 [FACT] The order of steps is: effect counter inc (OP L3873); fallback side = the opposite of fill_entry.side
  (L3875); cancel the trade's resting SL/TGT rows (L3879; P2-S131); positions read through determine_close_direction
  (L3886-3888); "already flat" exit (L3889-3895); qty = ex_qty (L3896); LTP and tick (L3901-3902); price and order type
  (L3903-3910); CRITICAL "order_placer.emergency_exit_attempt SL_PLACEMENT_FAILED" with side, qty, order type, price,
  LTP and reason (L3912-3924); place_order inside a try (L3926-3947); CRITICAL "order_placer.emergency_market_exit_placed"
  (L3949-3956); mark EXITING (L3960); persist, fill-map registration and order-monitor track inside one try
  (L3962-3999); the alert (L4010-4022); return True (L4024).
  Check (P2 CHECK A): CONFIRMED — OP L3873-4024 (the try at L3963, comment L3962).
- P2-S136 [FACT] The method makes no kill-switch call (P2-S125), does not re-read the trade row or its status before it
  acts, has no in-flight marker or per-trade guard against a second concurrent run for the same trade, and holds no lock
  across its steps; the only lock taken is _fill_map_lock around the fill-map insert (OP L3976-3985) (OP L3860-4024 read
  in full). The guard against a second exit is the broker positions read (P2-S137) and, after acceptance, the EXITING
  status (P2-S153).
  Check (P2 CHECK A): CONFIRMED — OP L3860-4024. Precision: the only OP lock is _fill_map_lock (L3976); the store writes it calls (L3960, L3965) each take a database write lock for their own transaction (SS L531), and the adapter's internal locks are A04's.

### 5.2 The quantity (ledger L2-02, L2-03; A04's helpers, call and contract only)
- P2-S137 [FACT] (A04 contract) broker_net_qty(adapter, symbol) (broker/position_helpers.py L27-45) returns None when the
  adapter is None or on any exception (L34-35, L43-45); otherwise it sums int(qty) over every row of adapter.get_positions()
  whose symbol equals the symbol, with no test of the row's product or exchange, and returns that signed sum (L36-42).
  determine_close_direction(adapter, symbol, fallback_side, fallback_qty) (L48-68) returns (fallback_side, max(0,
  int(fallback_qty or 0))) when the net is None (L62-63), ("SELL", net) for a positive net (L64-65), ("BUY", -net) for a
  negative net (L66-67) and (None, 0) for a zero net (L68). The live get_positions reads kite's "net" list, keeps the
  rows whose quantity is not zero and gives each row a symbol (tradingsymbol, no exchange), a signed qty and a product
  (ZA L1266-1288); a payload that is not a dict gives an empty list (ZA L1276-1277).
  Check (P2 CHECK A): CONFIRMED — broker/position_helpers.py L27-68; ZA L1221-1295 (acquire L1266, try L1268-1271, "net" L1277, rows L1278-1288). The parsing at ZA L1277-1288 runs after the adapter's try, so a malformed payload can raise there (P2-S141).
- P2-S138 [FACT] The emergency exit calls determine_close_direction(self._adapter, symbol, fallback_side, qty) (OP
  L3886-3888), where qty is the caller's qty_filled (P2-S134), and then sends side and qty = ex_qty (L3896) with
  intent=fill_entry.intent (L3935). The quantity sent is therefore the broker's net for the symbol across every product
  row, not the trade's own filled quantity, and the product is the one the adapter resolves from this trade's intent
  (ZA L578-587). (Ledger L2-02.)
  Check (P2 CHECK A): CONFIRMED — OP L3886-3888, L3896, L3935; ZA L578-587 (force_intraday coercion L578-584, resolve L587).
- P2-S139 [INTERPRETATION] (L2-02) For a symbol with rows in more than one product (for example a row of another product
  (for example a CNC row) and this trade's MIS row), or with another open position in the same symbol, the net mixes them: the emergency order can
  exceed or fall short of this trade's quantity, can take the opposite side to this trade's exit, and is sent under this
  trade's product only, so the other rows can be left or a new position opened in this trade's product. Whether such a
  symbol overlap occurred in production is UNKNOWN / NOT ESTABLISHED; whether the entry side can admit two open trades in
  one symbol is A10's (pointer).
  (corrected at E4: Round 2 record, section 6, S139, correction added by Claude)
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, A10 pointer, as labelled; position_helpers L39-41 (no product or exchange test).
  Resolution (Round 2 record, section 6, S139): the checker called the statement right; Claude's correction: the
  example "a CNC holding row" becomes "a row of another product (for example a CNC row)": the helper sums the "net"
  rows of the symbol (position_helpers L39-41; ZA L1276-1288); whether holdings appear in that list is outside the
  admitted repository, so the neutral wording avoids the claim. Minor.
  Draft wording:
  > - P2-S139 [INTERPRETATION] (L2-02) For a symbol with rows in more than one product (for example a CNC holding row and
  > this trade's MIS row), or with another open position in the same symbol, the net mixes them: the emergency order can
  > exceed or fall short of this trade's quantity, can take the opposite side to this trade's exit, and is sent under this
  > trade's product only, so the other rows can be left or a new position opened in this trade's product. Whether such a
  > symbol overlap occurred in production is UNKNOWN / NOT ESTABLISHED; whether the entry side can admit two open trades in
  > one symbol is A10's (pointer).
- P2-S140 [FACT] (L2-03) When the positions read fails, broker_net_qty swallows the exception with no log (position_helpers
  L43-45), and determine_close_direction returns the fallback side and the caller's qty (L62-63). OP cannot tell this
  result from a broker-confirmed long or short: it receives only (side, ex_qty) (OP L3886-3888) and logs neither the
  read failure nor the use of the fallback; its attempt log at L3912-3924 shows the side and qty but not their source.
  The adapter's own live read logs call_start (ZA L1224-1227) and raises a translated broker exception or, from the rate
  limiter acquire outside the try (ZA L1266), RateLimitAbortedError (broker/rate_limiter.py L236-244) or
  BrokerRateLimitError on a capacity or wait timeout (broker/rate_limiter.py L190-199, L214-223; P2-M05); errors from
  parsing a malformed payload after the try (ZA L1277-1288, after the try at L1268-1271: a "net" value that is not
  iterable, a row that is not a dict, a non-numeric quantity or average price) also arise; all are caught by the
  helper's `except Exception:` (position_helpers L43).
  (corrected at check: P2 CHECK A, P2-S140)
  Check (P2 CHECK A): CORRECTED — (1) position_helpers L43 is `except Exception:`, not a bare except. (2) Besides RateLimitAbortedError, the acquire outside the adapter's try (ZA L1266) raises BrokerRateLimitError on a capacity or wait timeout (broker/rate_limiter.py L190-199, L214-223; P2-M05). (3) Errors from parsing a malformed payload after the try (ZA L1277-1288: a "net" value that is not iterable, a row that is not a dict, a non-numeric quantity or average price) also reach L43 and give the fallback. Each is caught by L43, so the draft's outcome (fallback with no log in OP) stands. Label FACT unchanged; the rest is right (L43-45, L62-63; OP L3886-3888, L3912-3924; ZA L1224-1227).
  Draft wording:
  > - P2-S140 [FACT] (L2-03) When the positions read fails, broker_net_qty swallows the exception with no log (position_helpers
  > L43-45), and determine_close_direction returns the fallback side and the caller's qty (L62-63). OP cannot tell this
  > result from a broker-confirmed long or short: it receives only (side, ex_qty) (OP L3886-3888) and logs neither the
  > read failure nor the use of the fallback; its attempt log at L3912-3924 shows the side and qty but not their source.
  > The adapter's own live read logs call_start (ZA L1224-1227) and raises a translated broker exception or, from the rate
  > limiter acquire outside the try (ZA L1266), RateLimitAbortedError (broker/rate_limiter.py L236-244); both are caught by
  > the helper's bare except (position_helpers L43).
- P2-S141 [INTERPRETATION] (L2-03) On the fallback the emergency exit sends the caller's qty in the trade's own exit side
  without knowing the broker position. If the position was already flat (for example closed by a concurrent flatten),
  that order opens a reverse position; the helper's docstring states the choice ("callers fall back to their intended exit
  so the kill switch still errs toward flattening", position_helpers L15-17). In the other direction, only some malformed payloads are read
  as a confirmed flat (net 0, position_helpers L68): a payload that is not a dict or has no "net" key (ZA L1277), an
  empty "net" list, and rows with no quantity (int(0), filtered at ZA L1287) or no matching tradingsymbol
  (position_helpers L39-41); the method then skips its order (P2-S142; OP L3889-3895) although a position may exist.
  Other malformed payloads (a "net" value that is None or not iterable, a row that is not a dict, a non-numeric
  quantity or average price) raise at ZA L1277-1288 and give the fallback (position_helpers L43-45; the order is
  placed). Whether either case happened is UNKNOWN / NOT ESTABLISHED.
  (corrected at check: P2 CHECK A, P2-S141)
  Check (P2 CHECK A): CORRECTED — Correct fact (open point 7): only some malformed payloads read as flat. Flat (net 0, position_helpers L68; skip at OP L3889-3895): a payload that is not a dict or has no "net" key (ZA L1277), an empty "net" list, and rows with no quantity (int(0), filtered at ZA L1287) or no matching tradingsymbol. Fallback instead (helper returns None at position_helpers L43-45; the order is placed): a "net" value that is None or not iterable, a row that is not a dict, or a non-numeric quantity or average price, which raise at ZA L1277-1288. The first half (fallback when the read fails; docstring L15-17) is right. Label INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, unchanged.
  Draft wording:
  > - P2-S141 [INTERPRETATION] (L2-03) On the fallback the emergency exit sends the caller's qty in the trade's own exit side
  > without knowing the broker position. If the position was already flat (for example closed by a concurrent flatten),
  > that order opens a reverse position; the helper's docstring states the choice ("callers fall back to their intended exit
  > so the kill switch still errs toward flattening", position_helpers L15-17). In the other direction, an empty or
  > malformed positions payload (ZA L1276-1277) is read as a confirmed flat (net 0, L68), and the method skips its order
  > (P2-S142) although a position may exist. Whether either case happened is UNKNOWN / NOT ESTABLISHED.
- P2-S142 [FACT] When determine_close_direction returns side None or ex_qty <= 0, the method logs CRITICAL
  "order_placer.emergency_exit_skipped_already_flat" with trade_id, symbol and reason, calls _mark_trade_exiting(trade_id)
  and returns True (OP L3889-3895). No order row is written, no fill-map entry is made, no alert is sent, and the resting
  SL/TGT cancels have already been sent (L3879). The trade is left EXITING with no exit order (P2-S130).
  Check (P2 CHECK A): CONFIRMED — OP L3889-3895, L3879.

### 5.3 The price (ledger L1-011, L1-045, L1-084; A09's helper: call site, inputs, value, use only)
- P2-S143 [FACT] (R-38 A04 RD-34 contract, added side) _fetch_ltp(symbol) (OP L4036-4064) returns None when self._adapter
  is None (L4048-4049); otherwise it calls self._adapter.get_quote_raw([f"NSE:{symbol}"]) (L4051), returns None for an
  empty result, a missing key or a non-positive last_price (L4052-4058), and returns None on any exception with a DEBUG log
  "order_placer.fetch_ltp_failed" (L4059-4064). In Live, get_quote_raw takes a
  rate-limiter token outside its try (ZA L1818), translates a kite exception (L1819-1824) and returns the raw dict or {}
  (L1826).
  (corrected at final check: Claude's Round 10 final check record, F-11)
  Check (P2 CHECK A): CONFIRMED — OP L4036-4064; ZA L1808-1826 (paper L1816-1817, acquire L1818, translation L1819-1824, return L1826).
  Resolution (Claude's Round 10 final check record, F-11; assembly check AC-11): Live-only (Document 08, section 2;
  BRIEF_COMMON section 3): the paper-mode clause and the paper-mode conclusion ("So in paper mode ... MARKET branch")
  are not carried, as the Round 2 record did for the paper note at P2-S088 (section 7, M03); the Live facts are
  unchanged.
  Draft wording:
  > - P2-S143 [FACT] (R-38 A04 RD-34 contract, added side) _fetch_ltp(symbol) (OP L4036-4064) returns None when self._adapter
  > is None (L4048-4049); otherwise it calls self._adapter.get_quote_raw([f"NSE:{symbol}"]) (L4051), returns None for an
  > empty result, a missing key or a non-positive last_price (L4052-4058), and returns None on any exception with a DEBUG log
  > "order_placer.fetch_ltp_failed" (L4059-4064). get_quote_raw returns {} in paper mode (ZA L1816-1817); in live it takes a
  > rate-limiter token outside its try (ZA L1818), translates a kite exception (L1819-1824) and returns the raw dict or {}
  > (L1826). So in paper mode the emergency exit always takes the MARKET branch (P2-S145).
- P2-S144 [FACT] _tick_for(symbol) (OP L4026-4034) returns DEFAULT_TICK (0.05, orders/price_math.py L27) when no
  instrument cache is set (L4028-4029), when tick_size raises (L4033-4034; tick_size raises InstrumentNotFoundError for an
  unknown symbol, core/instrument_cache.py L278-285, L230-235) or when the tick is not positive (L4032). main.py sets the
  cache on OP (main.py L3088 -> OP set_instrument_cache).
  Check (P2 CHECK A): CONFIRMED — OP L4026-4034; price_math L27; core/instrument_cache.py L278-285; main.py L3088, OP L702-704.
- P2-S145 [FACT] When _fetch_ltp gives a positive LTP, exit_price = marketable_limit_price(side, ltp,
  self._emergency_exit_buffer_pct, tick) and the order type is LIMIT (OP L3903-3907); otherwise exit_price = 0.0 and the
  order type is MARKET (L3908-3910). self._emergency_exit_buffer_pct is the constructor argument (OP L624), whose default is
  EMERGENCY_EXIT_BUFFER_PCT (OP L593; 0.01 at price_math L124) and which main.py passes as
  app_config.system.capital.emergency_exit_buffer_pct (main.py L3084). (A09 contract) marketable_limit_price(exit_side, ltp,
  buffer_pct, tick_size) (price_math L127-153) raises ValueError for ltp <= 0 (L145-146) and for buffer_pct < 0
  (L147-148), returns round_to_tick(ltp * (1 - buffer_pct), tick, mode="down") for SELL (L149-150) and
  round_to_tick(ltp * (1 + buffer_pct), tick, mode="up") for BUY (L151-152), and raises ValueError for any other side
  (L153). round_to_tick uses Decimal with ROUND_FLOOR for "down" and ROUND_CEILING for "up" (L48-57), and plain
  round(price, 2) when the tick is not positive (L46-47). Its "Raises" text names only the side and LTP errors (L141-142).
  Check (P2 CHECK A): CONFIRMED — OP L3903-3910, L593, L624; main.py L3084; price_math L124, L127-153, L30-57 (L46-47, L48-57); docstring Raises L141-142.
- P2-S146 [FACT] The marketable_limit_price call (OP L3904-3906) is outside any try. A ValueError from it would leave the
  method after the resting cancels (L3879) and before any order, log or EXITING write, and would reach the caller, which
  has no try around the call (OP L2940, L3622, L3643), so the hard-kill call on the caller's next line would not run
  (P2-S123). On the committed wiring the three ValueError conditions are not met from this call site: ltp > 0 is tested
  first (L3903); the side is "SELL" or "BUY" from L3875 or from the helper (position_helpers L63-67); and a negative
  buffer is refused when the configuration loads (core/config_loader.py L374-380, "must be >= 0 and < 0.10"). The
  constructor default (OP L593) is not validated by OP itself.
  Check (P2 CHECK A): CONFIRMED — OP L3903-3906 (no try), callers L2940, L3622, L3643 (none in a try); position_helpers L63-67; OP L3875; core/config_loader.py L374-380. A non-finite LTP also passes L3903 (OP L4057-4058 returns +inf) and fails inside the helper's rounding (P2-S199, P2-S200), escaping the same way. Open point 3, section D.
- P2-S147 [FACT] (L1-084, P2 side) OP does not check the helper's result before placing (OP L3904-3937). For a SELL, the
  result rounds down to a tick multiple, so an LTP whose (1 - buffer) value is below one tick gives 0.0 (for example LTP
  0.05, buffer 0.01, tick 0.05: 0.0495 floors to 0.0; price_math L149-150, L56). The adapter refuses a LIMIT with price <=
  0 with ValueError in _validate_place_order (ZA L2106-2109), called before the tick snap and the rate limiter (ZA
  L555-562); OP catches it with every other exception at L3938 and returns False (P2-S150). There is no MARKET fallback for
  a LIMIT that the adapter refuses (the MARKET branch is taken only when no positive LTP was read, L3908-3910). A
  non-finite LTP or price is not tested by OP (L3903 tests only "ltp and ltp > 0"); A09's PD-14 subject (L1-085) is
  P7's.
  Check (P2 CHECK A): CONFIRMED — price_math L149-150, L56 (floor on the tick grid); ZA L2106-2109 via L555-562; OP L3938-3947, L3908-3910, L3903. KNOWN DEFECT rule (A01 AUDIT 1.6): (a) fails: OP has no check for a computed price of zero (the comment at OP L3898-3900 gives MARKET only for no positive LTP), and the adapter's refusal is a working check; (b) holds (arithmetic under the code's ROUND_FLOOR, certain whenever LTP x (1 - buffer) is below one tick, i.e. an LTP of one tick); (c) not established (whether an instrument trading at one tick can be traded under the committed set-up is A10's and A05's); (d) holds (price_math L120-123: emergency exits "must FILL"). KNOWN DEFECT is not supported; FACT as written. Open point 4, section D.
- P2-S148 [FACT] (L1-045 and L1-011, P2 side) For the emergency exit: the tick source is OP's instrument cache, falling back
  to DEFAULT_TICK 0.05 (P2-S144); the buffer source is the configured capital.emergency_exit_buffer_pct passed by main.py
  (P2-S145), not the code constant (the constant is only the constructor default); the rounding is away from the LTP
  (SELL down, BUY up) by the helper (P2-S145). The adapter then snaps a LIMIT price to the nearest tick of its own tick
  source (ZA L567-569, L1449-1450), resolved from its instrument cache with a DEFAULT_TICK fallback and a one-time WARNING
  per symbol (ZA L1383-1407). This path uses no SL-limit offset (sl_limit_offset_pct is LIM's, main.py L3018-3022;
  section 8).
  Check (P2 CHECK A): CONFIRMED — OP L4026-4034, L3903-3907; main.py L3084; ZA L567-569, L1383-1407, L1449-1450; main.py L3018-3022 (offset at L3021).
- P2-S149 [INTERPRETATION] (L1-045) When OP's tick and the adapter's tick for a symbol are the same, the adapter's nearest
  snap leaves the helper's away-from-LTP result unchanged. On the committed wiring OP and the adapter hold the same InstrumentCache object (main.py L2441, set on the single
  adapter at L2522 and on OP at L3088; the adapter is built once at L2383; no non-test caller of InstrumentCache.reload)
  and fall back alike for a None, 0 or negative tick (OP L4026-4034; ZA L1383-1407), so one side on 0.05 and the other
  on the instrument's tick cannot arise. The two ticks differ only for a NaN tick_size, which OP replaces with 0.05 (OP
  L4032) and the adapter keeps (ZA L1397, `tick <= 0` is False for NaN; Python float semantics), the A05 IN-03 class
  (ledger item L1-062, P3's); then the nearest snap can move the price back toward the LTP by up to half of the
  adapter's tick. Whether a NaN tick ever loaded is UNKNOWN / NOT ESTABLISHED.
  (corrected at check: P2 CHECK A, P2-S149)
  Check (P2 CHECK A): CORRECTED — Correct fact (label INTERPRETATION unchanged): on the committed wiring OP and the adapter hold the same InstrumentCache object (main.py L2441, set on the single adapter at L2522 and on OP at L3088; the adapter is built once at L2383; no non-test caller of InstrumentCache.reload) and fall back alike (OP L4026-4034; ZA L1383-1407), so the draft's example (one side on 0.05, the other on the instrument's tick) cannot arise. The two ticks differ only for a NaN tick_size, which OP replaces with 0.05 (L4032) and the adapter keeps (ZA L1397, `tick <= 0` is False for NaN), the A05 IN-03 class (ledger L1-062, P3's). Whether a NaN tick ever loaded is UNKNOWN / NOT ESTABLISHED.
  Draft wording:
  > - P2-S149 [INTERPRETATION] (L1-045) When OP's tick and the adapter's tick for a symbol are the same, the adapter's nearest
  > snap leaves the helper's away-from-LTP result unchanged. When they differ (for example one side falls back to 0.05 and the
  > other has the instrument's own tick), the nearest snap can move the price back toward the LTP by up to half of the
  > adapter's tick. Whether the two tick sources differed for any symbol at runtime is UNKNOWN / NOT ESTABLISHED.

### 5.4 The order and its failure
- P2-S150 [FACT] The order is self._adapter.place_order(symbol, side, qty, price=exit_price, order_type=exit_order_type,
  intent=fill_entry.intent, tag=truncate_tag_for_broker(f"EXIT_{trade_id}")) (OP L3929-3937), through OP's own adapter
  (OP L662; main.py L3081), with variety left at "regular" (ZA L504) and market_protection left at None, which omits the
  field (ZA L505, L531-534). On any exception OP logs CRITICAL "order_placer.emergency_market_exit_failed" with trade_id,
  symbol and the error text, and returns False (OP L3938-3947). On that branch there is no second attempt, no MARKET
  fallback, no EXITING write, no order row, no fill-map entry, no track and no alert from this method; the trade's resting
  SL/TGT cancels have already been sent (L3879). The exceptions that can arrive include ValueError from validation (ZA
  L560-562, L2091-2109), ProductNotSupportedError from the resolver (ZA L587), OrderRejectedError for a refused CNC (ZA
  L593-602), RateLimitAbortedError from the acquire outside the try (ZA L622) and the translated broker exceptions (ZA
  L655-661).
  Check (P2 CHECK A): CONFIRMED — OP L3927-3947, L662; main.py L3081; ZA L504-505, L531-534, L560-562, L2091-2109, L587, L593-602, L622, L655-661. The list says "include": it does not name BrokerRateLimitError from the acquire at ZA L622 (P2-M05). That None "omits the field" is the adapter's own comment on kiteconnect (ZA L531-534, L650-652), a library outside the admitted repository.
- P2-S151 [INTERPRETATION] After a failed emergency order the position has no exit order from this path and, once the
  resting cancels are accepted at the broker, no resting SL or TGT either. What remains is the caller's hard kill (P2-S123)
  and A13's flatten of trades still OPEN, PARTIAL or PENDING_FILL (P2-S122, P2-S124); this trade was not marked EXITING, so
  it stays in that set. Whether, and how fast, the flatten closed such a position is UNKNOWN / NOT ESTABLISHED (A13).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; OP L3938-3947 (no EXITING write on failure); KS L93.
- P2-S152 [FACT] (R-09 A04 OA-16, A11 side) The MARKET branch (exit_price 0.0, OP L3908-3910) is placed without
  market_protection (OP L3929-3937 passes no such argument), so the protection band is omitted on the wire (ZA L505,
  L531-534, L653); A04's opt-in band is not used by this caller. Whether the broker applied any default protection to such
  an order is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — OP L3908-3910, L3929-3937; ZA L505, L653. That a None market_protection "omits the field on the wire" is the adapter's own comment on kiteconnect (ZA L531-534, L650-652), a library outside the admitted repository; the draft keeps the broker side UNKNOWN / NOT ESTABLISHED.

### 5.5 After acceptance: EXITING, persistence, tracking, the alert
- P2-S153 [FACT] After place_order returns, OP logs CRITICAL "order_placer.emergency_market_exit_placed" with the
  broker_order_id (OP L3949-3956) and calls _mark_trade_exiting(trade_id) (L3960; P2-S127, P2-S128). The comment gives the
  purpose: so a concurrent HARD_KILL flatten "does not re-select and double-sell" (L3958-3959).
  Check (P2 CHECK A): CONFIRMED — OP L3949-3956, L3958-3960.
- P2-S154 [FACT] In one try (OP L3963-3999): product = self._product_resolver.resolve(fill_entry.intent), or "MIS" when no
  resolver is set (L3964); self._om.insert_order(trade_id, broker_order_id, leg="EOD", transaction_type=side,
  order_type, product, variety="regular", qty_requested=qty, price=exit_price) (L3965-3975), which inserts one orders row
  with status 'PENDING' in its own store transaction and stores a price of 0.0 as NULL (orders/order_manager.py
  L308-337, L324, L333); a _FillEntry(trade_id, reservation_id, symbol, qty, leg=_LEG_EOD, order_protocol, direction)
  under _fill_map_lock keyed by placed.internal_order_id (OP L3976-3985); and self._order_monitor.track(...,
  expected_price=exit_price, leg="EOD") (L3986-3995). Any exception logs ERROR "order_placer.emergency_market_exit_track_failed"
  (L3996-3999) and the method still returns True. The steps are not atomic with each other: a failure in one leaves the
  earlier ones in place (for example a row with no fill-map entry or no track).
  Check (P2 CHECK A): CONFIRMED — OP L3962-3999; OM L289-337 (transaction L309, 'PENDING' L324, price to NULL L333).
- P2-S155 [FACT] The fill-map entry carries leg _LEG_EOD = "EOD" (OP L410, L3982), and _LEG_TO_EXIT_REASON maps "EOD" to
  "EOD_SQUAREOFF" (OP L415-419). The _FillEntry for the emergency order leaves side, sl_price, tgt_price, intent and
  tgt_risk_reward at their defaults (OP L3977-3985; defaults L514-518); the class docstring says these fields are "not
  consulted" on exit legs (L488-492). What the exit-fill handler does with an EOD-leg fill is P4's (pointer).
  Check (P2 CHECK A): CONFIRMED — OP L410, L3982, L415-419; _FillEntry defaults L514-518, docstring L488-492; the call L3977-3985 sets none of the defaulted fields.
- P2-S156 [FACT] For the MARKET branch the expected price passed to track is 0.0 (OP L3992, L3909); the order monitor then
  takes a fresh LTP as the slippage baseline, falling back to 0.0 on failure (broker/order_monitor.py L271-276, L284-285).
  track raises ValueError when the internal order id is already watched (order_monitor L289-293); OP catches it at L3996.
  Check (P2 CHECK A): CONFIRMED — OP L3909, L3992; broker/order_monitor.py L271-276, L284-285 (fallback L316 onward), L289-293; OP L3996.
- P2-S157 [FACT] The alert is send_alert_recorded(self._notifier, self._log, severity="CRITICAL", title=f"[{self._mode}]
  EMERGENCY EXIT -- {symbol}", body naming the trade, the order type, side, qty, the price when non-zero and the reason,
  source_module="order_placer") (OP L4010-4022); its result is ignored. The helper is documented to never raise and always
  leave a record (alerts/delivery.py L74-89). The alert is sent only after an accepted order; the "already flat" branch
  (P2-S142) and the failure branch (P2-S150) send none from this method.
  Check (P2 CHECK A): CONFIRMED — OP L4001-4024 (call L4010-4022); alerts/delivery.py L74-89.
- P2-S158 [FACT] The method releases no capital, closes no trade, writes no exit reason and clears no TGT-retry flag
  (docstring OP L3867-3868; body L3860-4024); those follow from the order's fill on the normal exit-fill path (P4) or from
  A12's handling of a stuck EXITING trade (SS L1468-1508; pointer).
  Check (P2 CHECK A): CONFIRMED — OP L3867-3868, L3860-4024.

## 6. Cancels in the failure and retry paths (FH-17, P2 side)
Statements P2-S159 to P2-S169. Code: OP._cancel_broker_orders (OP L4576-4635) at P2's four
calls, OP L2753-2755, L2776-2778, L3698-3701 and L3856-3858. The adapter's cancel_order is A04's (call and contract
only). P1's calls and A10's entry-side call are pointers (P2-S169).

### 6.1 The helper and the adapter call
- P2-S159 [FACT] _cancel_broker_orders(broker_order_ids, reason) -> None (OP L4576-4635) takes the adapter from
  self._engine._co._adapter, else self._engine._limit._adapter (L4590-4595); with none it logs CRITICAL
  "order_placer.cancel_no_adapter CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" and returns (L4596-4605). Otherwise, for
  each id in list order, it calls adapter.cancel_order(bid) with no variety argument (L4607-4609); an exception gives
  log_exception and CRITICAL "order_placer.cancel_raised CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" and the loop goes on
  (L4610-4620); a result whose success is falsy gives CRITICAL "order_placer.cancel_rejected
  CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" with the broker reason (L4622-4630); otherwise INFO "order_placer.cancel_ok"
  (L4631-4635). Its docstring says it "Never raises" (L4587). It returns nothing, writes nothing to the store, sends no
  notification, and does not wait for or re-read the broker's order state.
  Check (P2 CHECK A): CONFIRMED — OP L4576-4635 (docstring "Never raises" L4587; adapter lookup L4590-4595; no-adapter L4596-4605; loop L4607-4609; raised L4610-4620; rejected L4622-4630; ok L4631-4635).
- P2-S160 [FACT] On the committed wiring the engine's two protocols hold the same broker_adapter (main.py L3014-3022,
  passed to FullEntryEngine at L3040-3045; stored as self._adapter at orders/order_protocol_co.py L83 and LIM L159), the
  object OP also holds as self._adapter for its own placements (OP L662; main.py L3081). The no-adapter branch is not
  taken on the committed wiring.
  Check (P2 CHECK A): CONFIRMED — main.py L3014-3022, L3040-3045; orders/order_protocol_co.py L83; LIM L159; FEE L64-65; OP L662; main.py L3081.
- P2-S161 [FACT] (A04 contract, call only) ZerodhaAdapter.cancel_order(broker_order_id, variety="regular") -> CancelResult
  (ZA L1021-1082). Docstring: it "does not raise on kite-level rejection (returns success=False instead). State machine
  transition is the CALLER's responsibility" (L1027-1029). In Live it takes a rate-limiter token outside its try
  (L1058), so a rate-limiter abort reaches OP as an exception (caught at OP L4610); an exception from kite.cancel_order
  is logged and returned as success=False with the error text (ZA L1060-1074). It does not check the id it is given.
  (corrected at final check: Claude's Round 10 final check record, F-11)
  Check (P2 CHECK A): CONFIRMED — ZA L1021-1082 (docstring L1027-1029, paper L1043-1056, acquire L1058, try L1060-1074). The acquire at L1058 can also raise BrokerRateLimitError (P2-M05), likewise caught at OP L4610.
  Resolution (Claude's Round 10 final check record, F-11; assembly check AC-11): Live-only (Document 08, section 2;
  BRIEF_COMMON section 3): the paper-mode sentence is not carried, as the Round 2 record did for the paper note at
  P2-S088 (section 7, M03); the Live facts are unchanged.
  Draft wording:
  > - P2-S161 [FACT] (A04 contract, call only) ZerodhaAdapter.cancel_order(broker_order_id, variety="regular") -> CancelResult
  > (ZA L1021-1082). Docstring: it "does not raise on kite-level rejection (returns success=False instead). State machine
  > transition is the CALLER's responsibility" (L1027-1029). In paper mode it marks a known paper order CANCELLED and
  > returns success=True for any id, known or not (L1043-1056). In live mode it takes a rate-limiter token outside its try
  > (L1058), so a rate-limiter abort reaches OP as an exception (caught at OP L4610); an exception from kite.cancel_order
  > is logged and returned as success=False with the error text (ZA L1060-1074). It does not check the id it is given.

### 6.2 P2's four calls
- P2-S162 [FACT] The four calls and what the caller does next:
  (a) OP L2753-2755, retry_tgt_for_trade with no product resolver: [result.tgt_broker_order_id],
      reason "tgt_retry_no_product_resolver", then "failed" (L2756); not reached on the committed wiring (P2-S068).
  (b) OP L2776-2778, retry_tgt_for_trade after the TGT row's persist failed: [result.tgt_broker_order_id], reason
      "tgt_retry_persist_failed", then "failed" (L2779).
  (c) OP L3698-3701, the exit retry after the SL and TGT rows' persist failed: [legs.sl_broker_order_id,
      legs.tgt_broker_order_id], reason "exit_retry_persist_failed: <type>", then the hard-kill helper (L3702).
  (d) OP L3856-3858, _cancel_trade_resting_exits: the trade's SL/TGT order ids not in four terminal statuses (P2-S131,
      P2-S132), reason "emergency_exit_cancel_resting:<trade_id>", then the emergency exit goes on to its positions read
      (P2-S133).
  No caller receives an outcome (the helper returns None), so each continues the same way whether the cancels succeeded,
  were rejected or raised.
  Check (P2 CHECK A): CONFIRMED — OP L2752-2756, L2776-2779, L3698-3702, L3855-3858; the helper returns None (L4580).
- P2-S163 [FACT] (None ids) The ids at (a) and (b) are truthy: both calls follow the result.placed test (OP L2741-2744),
  and LIM returns placed=True only with a truthy broker id (LIM L601-606, L616-622). The ids at (d) are filtered to truthy
  values (OP L3846-3849), as are A10's at OP L4440. The list at (c) is built from the placement result with no filter; on
  the SL-only result of P2-S113 and P2-S114 its second element is None, and the helper passes it to cancel_order as given
  (OP L4607-4609).
  Check (P2 CHECK A): CONFIRMED — OP L2741-2744; LIM L601-606, L616-622; OP L3846-3849, L4440; OP L3698-3701 (no filter), L4607-4609. Open point 8, section D.
- P2-S164 [INTERPRETATION] For that None: in Live the adapter spends a rate-limiter token and passes order_id=None
  to the SDK (ZA L1058-1064).
  What the SDK and the broker do with it is UNKNOWN / NOT ESTABLISHED; an exception there returns success=False, which
  OP logs as "cancel_rejected ... CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" (OP L4622-4630), a manual-intervention tag
  for an order that does not exist. The SL's id is first in the list, so the SL's cancel is attempted before the None.
  (corrected at final check: Claude's Round 10 final check record, F-11)
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, SDK and broker side UNKNOWN / NOT ESTABLISHED, as labelled; ZA L1043-1056, L1058-1074; OP L4622-4630.
  Resolution (Claude's Round 10 final check record, F-11; assembly check AC-11): Live-only (Document 08, section 2;
  BRIEF_COMMON section 3): the paper-mode clause is not carried, as the Round 2 record did for the paper note at
  P2-S088 (section 7, M03); the Live facts are unchanged.
  Draft wording:
  > - P2-S164 [INTERPRETATION] For that None: in paper mode the adapter reports success (ZA L1043-1056) and OP logs
  > "cancel_ok"; in live mode the adapter spends a rate-limiter token and passes order_id=None to the SDK (ZA L1058-1064).
  > What the SDK and the broker do with it is UNKNOWN / NOT ESTABLISHED; an exception there returns success=False, which
  > OP logs as "cancel_rejected ... CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" (OP L4622-4630), a manual-intervention tag
  > for an order that does not exist. The SL's id is first in the list, so the SL's cancel is attempted before the None.
- P2-S165 [FACT] No orders row is touched by the helper (OP L4576-4635). The legs cancelled at (a), (b) and (c) have no
  orders row (the persist was not reached, or was rolled back: P2-S068, P2-S071, P2-S112, P2-S114) and no fill-map entry
  or track (registration follows persistence: OP L2784-2804, L3705-3756). At (d) the rows exist and keep their stored
  status after the cancel call; their later status update is the order monitor's and the reconciler's (A04, A12;
  pointer).
  Check (P2 CHECK A): CONFIRMED — OP L4576-4635; OP L2784-2804, L3705-3756.
- P2-S166 [INTERPRETATION] (E20) If a cancel at (a) or (b) fails, a TGT stays live at the broker that the local store
  does not record (P2-S165). retry_tgt_for_trade returns "failed", the manager bumps the count and retries after the
  backoff (P2-S032), and the next attempt's TGT guard reads only the orders table (P2-S050, P2-S051), so a second TGT can
  be placed for the same trade. How a fill of an order with no fill-map entry is handled is P3's, P4's and A12's subject
  (pointer). Whether this happened is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled.
- P2-S167 [INTERPRETATION] (E20) If a cancel at (c) fails, the just-placed SL or TGT stays live with no orders row while
  the hard kill's flatten runs for the trade (P2-S122). If a cancel at (d) fails, or a resting leg fills while its cancel
  is in flight, the emergency exit's positions read (OP L3886) sees only the position at that moment: a leg still live
  can fill after the emergency order, and the two exits together can exceed the position. The emergency exit does not
  wait for or confirm the cancels (P2-S133). In each case the only trace is the CRITICAL log line (P2-S159). Whether this
  happened is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L3879-3888.
- P2-S168 [FACT] The helper always cancels with the adapter's default variety "regular" (OP L4609; ZA L1024). The legs
  P2's paths cancel were placed with the regular variety: LIM passes no variety to place_order (no "variety" in
  orders/order_protocol_limit.py; ZA L504 default), and the exit-retry rows record variety "regular" (OP L3673, L3684).
  At (d) the rows read are those of trades that reached the emergency exit, whose callers are the LIMIT_TRIPLE paths
  (P2-S134); the query itself does not filter by variety or protocol (OP L3835-3840).
  Check (P2 CHECK A): CONFIRMED — OP L4609; ZA L1024, L504; "variety" does not occur in LIM (grep count 0); OP L3673, L3684, L3835-3840.
- P2-S169 [FACT] (pointers) The same helper is called by P1 at OP L2608 (_persist_sl_only_protected), L3038
  (_place_limit_triple_exits) and L3267 (_place_co_tgt_exit), and by A10's placement-failure handler at OP L4442 (grep of
  OP: eight call lines, the four of P2-S162 included). Those calls are not studied here.
  Check (P2 CHECK A): CONFIRMED — grep of OP: calls at L2608, L2753, L2776, L3038, L3267, L3698, L3856, L4442. Pointer for P1 (not P2's scope): the call at OP L3267 passes only the id list, while the helper's reason parameter has no default (OP L4576-4580), so that call itself would raise TypeError inside the handler, before the hard kill at L3268.

## 7. Duplicate-action and ordering guards inside P2's code (E20)
Statements P2-S170 to P2-S178. This section brings together the guards proved in sections 1
to 6, and adds the facts needed to show which are absent. Cross-path races with other parts and topics are P7's (E20
consolidation); here only P2's code is read.

### 7.1 Where P2's code runs
- P2-S170 [FACT] P2's code runs on: the TGT-retry manager's daemon thread (TRM L102-120, L129-138; P2-S005 to P2-S007),
  which calls retry_tgt_for_trade at TRM L313; the live feed's single consumer thread, which runs
  _on_ltp_tick_for_retry and, after the map lock is released, _retry_limit_triple_exits for each collected entry (OP
  L3441-3489; P2-S094), and with it the TGT-only call at OP L3541, the emergency exit at L3622 and L3643, the cancels
  at L3698 and the hard-kill calls; and the thread that runs P1's _place_limit_triple_exits, for the emergency exit at OP
  L2940 (P1's subject; pointer).
  Check (P2 CHECK A): CONFIRMED — TRM L102-120 (thread L109-111), L129-138, L313; OP L3441-3489, L3541, L3622, L3643, L3698; OP L2940 (P1, pointer).

### 7.2 Guards present
- P2-S171 [FACT] The guards in P2's code, with their scope:
  (a) TRM: one cycle at a time per manager (_cycle_lock taken without blocking, P2-S010), and candidates handled one by
      one in that cycle (TRM L301-322); the kill-switch skip (P2-S011) and the market-hours window (P2-S014 to P2-S017).
  (b) retry_tgt_for_trade: status OPEN or PARTIAL and qty_filled > 0 (P2-S049 (1) and (2)); an SL row standing
      (P2-S050); no live TGT row (P2-S051). All are reads of the local database; no lock is held from these reads to the
      insert of the new TGT row (P2-S052).
  (c) Exit retry: each queued entry is removed from the map under _pending_exit_retry_lock before it runs, so one queued
      entry starts one retry (OP L3444-3486); the 180 s stale drop (P2-S099); status OPEN or PARTIAL (P2-S100); an SL row
      standing sends the trade to the TGT-only call instead of a second SL (P2-S101; the H-3 comment, OP L3532-3535).
  (d) Emergency exit: the broker positions read sets side and qty and skips the order on a confirmed flat (P2-S137 to
      P2-S142); the resting SL/TGT cancels are sent first (P2-S133); after acceptance the trade is marked EXITING, which
      takes it out of A13's flatten set (P2-S153, P2-S122).
  Check (P2 CHECK A): CONFIRMED — References as cited. Precision on (c): with a double registration a re-queued entry can run twice on one batch (P2-S093, corrected); one queueing still starts one retry.

### 7.3 Guards absent, and what that leaves open
- P2-S172 [FACT] Absent from P2's code (read in full at the lines cited): a lock or in-flight marker shared by the two
  callers of retry_tgt_for_trade, which run on different threads (TRM L313; OP L3541; P2-S052); a lock or marker held
  from the exit retry's SL check to its placement (OP L3536-3586); an in-flight marker or per-trade lock in the emergency
  exit, whose EXITING write follows the order (P2-S136, P2-S130); a kill-switch check outside TRM (P2-S125); a check of the
  cancels' outcome before the emergency order (P2-S133, P2-S162); a lock around the tick-callback registration's
  check-then-set (P2-S090). _add_to_exit_retry writes nothing to the store (OP L3361-3429), so the queue is not visible to
  any database reader.
  Check (P2 CHECK A): CONFIRMED — OP L3361-3429, L3536-3586, L3860-4024, L3407-3409; TRM L313; OP L3541.
- P2-S173 [INTERPRETATION] (E20, duplicate TGT) needs_tgt_retry is set at OP L2620 (P1) and by the reconciler's recovery
  adoption (ORC L4458-4463, A12), and the H-3 comment names a recovery SL placed while an exit retry waits (OP
  L3532-3535); so one trade can be reachable by both callers of retry_tgt_for_trade. Two concurrent calls for one trade can
  both pass the TGT guard, a read of the orders table (OP L2698-2700), before either inserts its TGT row (L2769), because
  the quote read and the placement lie between them (P2-S059, P2-S063); each would then place a TGT. Whether the two
  threads ever overlapped on one trade is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L2620; ORC L4458-4463 (mark at L4461); OP L3532-3535, L2697-2700, L2769.
- P2-S174 [INTERPRETATION] (E20, duplicate SL) The exit retry's SL check reads only the orders table (P2-S101, P2-S050). An
  SL that is live at the broker with no orders row (for example one that a failed cancel left, P2-S167, or one accepted
  before P1's placement raised, P1's subject) is not seen, and the retry places a new SL and TGT. Whether this happened is
  UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; SS L1750-1770.
- P2-S175 [INTERPRETATION] (E20, emergency exit and other flatten paths) Between the emergency exit's positions read (OP
  L3886) and its EXITING write (L3960), A13's flatten (OPEN, PARTIAL and PENDING_FILL trades, KS L93) or any other flatten
  path for the same symbol can read the same broker position and place its own exit. Each reverse-aware read is a
  point-in-time read, so two paths that both read before either order fills can both exit the same quantity; the helper
  module's docstring describes that case (position_helpers L4-7). On P2's own paths the hard kill is fired after the
  emergency exit returns (P2-S123), so P2's emergency order precedes the kill it fires; other paths and other trades are
  not ordered with it. Runtime: UNKNOWN / NOT ESTABLISHED; P7 consolidates.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, as labelled; OP L3886, L3960; KS L93; position_helpers L4-7; OP L3622-3626, L3643-3647.

### 7.4 Order of broker action and local record
- P2-S176 [FACT] In each P2 path the broker action comes before the local record: TGT-only chain, placement (OP L2736),
  then the orders row (L2769), then the fill-map entry and track (L2784-2804), then the manager's flag write (TRM L330);
  exit retry, placement (OP L3574-3586), then two orders rows (L3690-3691), then fill-map entries and tracks (L3705-3756),
  then the verify call (L3763); emergency exit, cancels, positions read, order, EXITING, orders row, fill-map entry,
  track, alert (P2-S135). A failure or a stop between the two leaves a broker order with no local row (P2-S070, P2-S110,
  P2-S154, P2-S165).
  Check (P2 CHECK A): CONFIRMED — OP L2736, L2769, L2784-2804; TRM L330 (and L348, L356-358 for the other outcomes); OP L3574-3586, L3690-3691, L3705-3756, L3763; P2-S135.

### 7.5 Restart
- P2-S177 [FACT] What survives a restart: the TGT-retry state is in the trades table (needs_tgt_retry, tgt_retry_count,
  tgt_last_retry_at; P2-S024, P2-S026), and the manager reads it again on its next cycle (P2-S021). The exit-retry map and
  _ltp_callback_registered are instance attributes only (OP L650-653; P2-S078) and are lost, with no database record of
  the queued trades (P2-S172). The emergency exit keeps no in-flight state, and its orders row follows the EXITING write
  (P2-S135). The fill map's rebuild at boot is FH-37 (P7; pointer).
  Check (P2 CHECK A): CONFIRMED — OP L650-653; the map is named only in OP (git grep); no restore code.
- P2-S178 [INTERPRETATION] A restart while a trade is queued for exit retry leaves it with no SL, no TGT and no retry
  pending in P2's code; whatever recovers it after the restart (for example the reconciler's recovery adoption, ORC
  L4406 onward) is A12's subject (pointer). A stop after the emergency order is accepted and before its orders row is
  written leaves a broker order with no local row; finding it is A12's subject (pointer). Runtime: UNKNOWN / NOT
  ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, runtime UNKNOWN / NOT ESTABLISHED, A12 pointers, as labelled; ORC L4406 onward.

## 8. FH-35 as used, and the configuration keys read (H29)
Statements P2-S179 to P2-S186. FH-35 is the ledger row "OrderPlacer maps and settings used by
the exit paths: _LEG_TO_EXIT_REASON OP:415-419, _PROTOCOL_TO_PRODUCT OP:425-428, _TERMINAL_ORDER_STATUSES OP:435-437,
smart_tgt_manager and config, breakeven_manager, emergency_exit_buffer_pct" (ledger row FH-35). A02 keeps the key
definitions; committed values are quoted from config/system_config.yaml; production values are UNKNOWN / NOT
ESTABLISHED (P2-S185).

### 8.1 FH-35 where P2's code uses it
- P2-S179 [FACT] _TERMINAL_ORDER_STATUSES (OP L435-437) is read once in P2's code, by the TGT guard at OP L2699 (P2-S051).
  P2's two other status filters are separate literals: the SL lookup's SQL (SS L1764-1765, the same five values) and
  _cancel_trade_resting_exits's four-value list (OP L3838, without REJECTED; P2-S132).
  Check (P2 CHECK A): CONFIRMED — grep: _TERMINAL_ORDER_STATUSES read at OP L2699 and L4261 (the latter outside P2's ranges); SS L1764-1765; OP L3838.
- P2-S180 [FACT] _LEG_TO_EXIT_REASON (OP L415-419) and _PROTOCOL_TO_PRODUCT (OP L425-428) are not read in P2's code; they
  are read in the exit-fill handler at OP L2299 and L2328 (P4). P2's code writes the fill-map fields they are applied to:
  leg "TGT" with order_protocol "LIMIT_TRIPLE" (OP L2786-2794); legs "SL" and "TGT" with "LIMIT_TRIPLE" (L3705-3756); leg
  "EOD" with fill_entry.order_protocol (L3977-3985). Through those maps an emergency-exit fill carries exit reason
  "EOD_SQUAREOFF", a retried TGT's fill "TGT_HIT", and a "LIMIT_TRIPLE" entry the product "MIS".
  Check (P2 CHECK A): CONFIRMED — grep: the maps are read only at OP L2299 and L2328; OP L425-428 ("LIMIT_TRIPLE" -> "MIS"); OP L2786-2794, L3705-3756, L3977-3985.
- P2-S181 [INTERPRETATION] The retried TGT's fill-map entry always says "LIMIT_TRIPLE" (P2-S074), and neither
  retry_tgt_for_trade nor its callers test the trade's protocol (P2-S052; the reconciler's flag write at ORC L4458-4463
  has no protocol test in the lines read). So a TGT retried for a trade whose ENTRY product is CO or CNC would be placed
  with the intent derived from that product (OP L2708-2709) but mapped as MIS at the exit-fill handler. The
  TgtRetryConfig docstring describes the feature as for "A LIMIT_TRIPLE trade whose SL is live" (CL L1931-1932). Whether
  a non-LIMIT_TRIPLE trade is ever flagged is UNKNOWN / NOT ESTABLISHED (A12 for the flag setter; P3 and P5 for the CO
  and CNC paths; scope question SQ-1). An emergency exit's fill carries the same exit reason as a scheduled EOD
  square-off (P4 records what the handler stores).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled; OP L2792, L2708-2709; ORC L4458-4463; CL L1931-1932.
- P2-S182 [FACT] smart_tgt_manager, smart_tgt_config and breakeven_manager (OP L575-577, L620-622) are not used in P2's
  code (grep of OP: their uses are at L1747-1749, L2176-2236 and L2488-2491, outside OP L2660-2823 and L3330-4064).
  emergency_exit_buffer_pct is the key at P2-S184 (g).
  Check (P2 CHECK A): CONFIRMED — grep of OP: uses at L1747-1749, L2176-2236, L2488-2491; constructor L575-577, L620-622.

### 8.2 Configuration keys read by P2's code (H29)
- P2-S183 [FACT] The tgt_retry section: SystemConfig.tgt_retry is optional, built from TgtRetryConfig when absent
  (Field(default_factory=TgtRetryConfig), CL L2010), and refuses unknown keys (extra="forbid", CL L1936). main.py reads
  it once, tgt_cfg = app_config.system.tgt_retry (main.py L3143), and passes four values to the manager (L3150-3153).
  Check (P2 CHECK A): CONFIRMED — CL L2010, L1936; main.py L3143, L3150-3153.
- P2-S184 [FACT] Keys, readers, code defaults and committed values:
  (a) system.tgt_retry.enabled: main.py L3153; default True (CL L1937; TRM L64); committed true (SYS L487). False makes
      start() return without a thread (P2-S006).
  (b) system.tgt_retry.poll_interval_sec: main.py L3150; default 30 (CL L1938; TRM L61); loader refuses < 1 (CL
      L1942-1947); TRM applies max(1, int(v)) (P2-S002); committed 30 (SYS L488).
  (c) system.tgt_retry.max_attempts: main.py L3151; default 5 (CL L1939; TRM L62); loader refuses < 1 (CL L1949-1954);
      TRM max(1, int(v)); committed 5 (SYS L489).
  (d) system.tgt_retry.backoff_base_sec: main.py L3152; default 30 (CL L1940; TRM L63); loader refuses < 1 (CL
      L1956-1961); TRM max(1, int(v)); committed 30 (SYS L490).
  (e) TRM's market_hours_guard (default True, TRM L66), crash_alert_threshold (3, L67) and crash_realert_interval_sec
      (3600, L68) are constructor parameters that main.py does not pass (main.py L3144-3155): code values only, no key.
  (f) trading_hours.market_open "09:15" and market_close "15:30" (SYS L103-104) and the special sessions (SYS
      L116-121): not read by TRM, which uses MW's module constants (P2-S014 to P2-S017).
  (g) capital.emergency_exit_buffer_pct: main.py L3084 -> OP constructor (default EMERGENCY_EXIT_BUFFER_PCT, OP L593;
      0.01 at price_math L124) -> self._emergency_exit_buffer_pct (OP L624) -> marketable_limit_price at OP L3905;
      loader default 0.01 (CL L351); loader refuses v < 0 or v >= 0.10 (CL L374-380); committed 0.01 (SYS L206). main.py
      also passes the key to the kill switch (main.py L2250; A13's).
  (h) capital.sl_limit_offset_pct: main.py L3021 -> LimitTripleProtocol, used for the SL legs that place_exits builds
      (P1's; reached from the exit retry, P2-S103); loader default 0.005 (CL L346); loader refuses v < 0 or v >= 0.10 (CL
      L357-363); committed 0.005 (SYS L204). The TGT-only chain and the emergency exit do not use it.
  (i) system.product_map.zerodha: read through ProductResolver (main.py L2349) at OP L2757, L3664 and L3964, and by the
      adapter at ZA L587; committed INTRADAY "MIS", DELIVERY "CNC", COVER_ORDER "CO", BRACKET_ORDER "" (SYS L157-162).
  (j) OrderPlacer rr_ratio (default 2.0, OP L571): main.py does not pass it (main.py L3061-3087), so 2.0 is the fallback
      ratio inside _resolve_fill_rr (FH-36, cited only; OP L4153-4178).
  (k) Code constants that set P2's limits, not keys: _EXIT_RETRY_TTL_SEC = 180.0 (OP L450); _ExitRetryParams.MAX_RETRIES
      = 3 (OP L469); DEFAULT_TICK = 0.05 (price_math L27); the LTP-validation message tests (OP L3330-3359).
  Check (P2 CHECK A): CONFIRMED — (a) to (k) checked: CL L1937-1940, L1942-1961, L346, L351, L357-363, L374-380; TRM L61-68; main.py L3143-3155, L3084, L3021, L2250, L2349, L3061-3087 (no rr_ratio); SYS L487-490, L204, L206, L157-162, L103-104; OP L571, L593, L624, L3905, L450, L469; price_math L27, L124. Precision on (f): the commented example under special_sessions spans SYS L116-122 (L122 is its last line).
- P2-S185 [UNKNOWN / NOT ESTABLISHED] The production value of every key in P2-S184. Only the committed file was read;
  no production configuration or runtime record of the loaded values survives in the evidence read.
  Check (P2 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED is the right label.
- P2-S186 [FACT] (ledger L1-011, P2 side) The emergency exit takes the configured capital.emergency_exit_buffer_pct
  (main.py L3084), not the code constant, which is only OP's constructor default (OP L593); it uses no SL-limit offset.
  The exit retry's SL legs get LIM's configured sl_limit_offset_pct (main.py L3021), inside P1's placement. The TGT-only
  chain uses neither.
  Check (P2 CHECK A): CONFIRMED — main.py L3084, L3021; OP L593.

## 9. Locks, threads, callbacks, restart and errors for this code (H30 to H32), and precision and invalid values (C11)
Statements P2-S187 to P2-S201. Mostly a consolidation of sections 1 to 8 for P7, with the
added facts proved here.

### 9.1 Threads, callbacks and schedules (H30)
- P2-S187 [FACT] The manager's thread is named "tgt-retry-manager" and is a daemon (TRM L109-111); it wakes every
  poll_interval_sec (P2-S007). The feed's consumer thread calls each registered callback inside a try that logs CRITICAL
  and does not re-raise, so that "consumer thread must be immortal" (data/live_feed.py L602-618). An exception that
  leaves _on_ltp_tick_for_retry (P2-S097, P2-S102, P2-S111, P2-S146) therefore ends OP's handling of that batch and is
  logged by the feed, not by OP. The healthcheck reads the manager's health_snapshot as a provider (main.py L4080;
  P2-S045). P1's fill handling runs the emergency exit at OP L2940 (pointer).
  Check (P2 CHECK A): CONFIRMED — TRM L109-111; data/live_feed.py L602-618 (quoted words L604); main.py L4080. The list of exceptions that leave the callback omits the exit retry's own store reads (P2-M01).
- P2-S188 [INTERPRETATION] (E19) The exit retry has no timer: it fires only on a tick with LTP > 0 for the queued symbol
  (P2-S095, P2-S106), and the 180 s stale test runs only when an entry fires (P2-S099). An entry whose symbol receives no
  qualifying tick is never retried, dropped or escalated, and stays in the map until the process ends; the position
  then has no SL and no TGT from this path. Whether that occurred is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, occurrence UNKNOWN / NOT ESTABLISHED, as labelled; OP L3455-3489, L3510-3520 (no timer anywhere in OP for the map). Open point 6, section D.
- P2-S189 [FACT] The callback: the bound method _on_ltp_tick_for_retry is registered once per OP instance through the
  flag (P2-S090), held by the feed as a WeakMethod (data/live_feed.py L224-227) and never removed (P2-S090). The feed
  calls it with every validated batch, whatever the symbols (L593-606); OP returns at once when its map is empty (OP
  L3444-3446).
  Check (P2 CHECK A): CONFIRMED — OP L3407-3409; data/live_feed.py L225-227, L593-606; OP L3444-3446.

### 9.2 Locks (H30)
- P2-S190 [FACT] The locks P2's code takes: TRM _cycle_lock (TRM L96-98; taken without blocking, L260-267); OP
  _pending_exit_retry_lock (threading.Lock, OP L651) for the map's three writers and the tick mapping (OP L3386-3395,
  L3444-3486, L3594-3595); OP _fill_map_lock (threading.Lock, OP L647) for fill-map inserts only (OP L2785-2794,
  L3976-3985, and the exit retry's inserts in L3705-3756); each store write's transaction, which begins with BEGIN
  IMMEDIATE and rolls back and re-raises on error (SS L506-541); the feed's lock in register_callback and in the dispatch
  snapshot (data/live_feed.py L218, L593-596); the kill switch's lock inside hard_kill (A13). OP holds none of its own
  locks during a broker call: the retries run after the map lock is released (OP L3488-3489), and the fill-map lock
  covers only the dict insert. The map lock is held while instrument_cache.get_by_symbol runs for every pending entry
  (OP L3449-3453; P2-S086).
  Check (P2 CHECK A): CONFIRMED — TRM L98, L262-267; OP L651, L647; SS L506-541; data/live_feed.py L218, L593-596. Precision: P2's calls also take the feed's lock in subscribe (data/live_feed.py L181-183, from OP L3404) and the order monitor's lock in track (broker/order_monitor.py L289, from OP L2795, L3717, L3738, L3986); the adapter's internal locks are A04's. Neither is held across a broker call by OP.
- P2-S191 [INTERPRETATION] No lock spans a whole P2 action on a trade (guards, broker call, local records), so each guard
  in section 7 is a check-then-act across broker calls (P2-S172). P2's code does not nest two of OP's locks in the lines
  read, so it shows no lock-order cycle among them; a store transaction can wait on another writer (BEGIN IMMEDIATE; the
  busy behaviour is A03's, pointer).
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION, as labelled.

### 9.3 Restart and recovery (H31)
- P2-S192 [FACT] At boot main.py starts the manager (main.py L3977); its first cycle reads every flagged OPEN or PARTIAL
  trade (P2-S021), with the backoff measured from the stored tgt_last_retry_at (P2-S025, P2-S026), so the TGT retry
  carries across a restart. The exit-retry map and the registration flag start empty (OP L650-653), and OP has no code
  that refills them: the map is written only at OP L3387, L3485 and L3595 (grep of OP). P2-S177 and P2-S178 give what is
  lost. The fill map's rebuild at boot is FH-37 (rehydrate_fill_map, OP L773; P7, cited).
  Check (P2 CHECK A): CONFIRMED — main.py L3977; OP L650-653, L3387, L3485, L3595 (grep), L773.

### 9.4 Errors (H32)
- P2-S193 [FACT] What each P2 path catches and what escapes:
  (a) TRM cycle: a candidate-read error gives ERROR and an empty, "clean" cycle (P2-S022, P2-S046); an exception from
      retry_tgt_for_trade gives ERROR "tgt_retry_manager.retry_raised" with the traceback and the outcome "failed" (TRM
      L309-320); an exception from _apply_outcome leaves the cycle and counts as a cycle failure (P2-S040 to P2-S042).
  (b) retry_tgt_for_trade: a BrokerError from the TGT placement is caught in LIM (P2-S065); a quote failure gives no band
      (P2-S059); a ValueError or RateLimitAbortedError from the adapter, an error from the guards' reads, and an error
      from resolve (P2-S069) escape to the caller; a persist error is caught and the TGT cancelled (P2-S071); a
      registration error is caught and the result is still "placed" (P2-S072).
  (c) Exit retry: placement errors are split into LTP-validation (re-queue or escalate) and other (escalate) (P2-S104,
      P2-S105); persist errors give a cancel and the hard kill (P2-S112); registration and verify errors give CRITICAL
      only (P2-S116, P2-S117); errors in the mapping loop, from retry_tgt_for_trade at OP L3541 or from resolve at L3664
      escape to the feed (P2-S097, P2-S102, P2-S111, P2-S187); the exit retry's store reads, get_trade_for_tgt_retry
      (OP L3523) and get_sl_order_for_trade (OP L3536), are outside any try, and an exception there also escapes to the
      feed (data/live_feed.py L605-618) after the entry was deleted from the map (OP L3485), with no attempt, no
      emergency exit and no hard kill (P2-M01).
  (d) Emergency exit: positions-read, LTP and tick errors become fallbacks (P2-S140, P2-S143, P2-S144); the price
      helper's errors escape (P2-S146); an order error gives CRITICAL and False (P2-S150); persist, registration and
      track errors give ERROR and True (P2-S154); the alert never raises (P2-S157); the resting-exit read error gives
      WARNING and no cancel (P2-S131); each cancel error gives CRITICAL (P2-S159); the EXITING write error gives WARNING
      (P2-S127).
  (e) Hard-kill helper: every exception is caught (P2-S119).
  (corrected at check: P2 CHECK A, P2-S193)
  Check (P2 CHECK A): CORRECTED — (c) is incomplete: the exit retry's store reads, get_trade_for_tgt_retry (OP L3523) and get_sl_order_for_trade (OP L3536), are outside any try; an exception there also escapes to the feed (data/live_feed.py L605-618) after the entry was deleted from the map (OP L3485), with no attempt, no emergency exit and no hard kill (P2-M01). The rest of (a) to (e) is right as cited. Label FACT unchanged.
  Draft wording (changed lines):
  > escape to the feed (P2-S097, P2-S102, P2-S111, P2-S187).
- P2-S194 [INTERPRETATION] (H32) P2's code sends a notification for a TGT-retry success or give-up (P2-S030, P2-S032) and
  for an accepted emergency order (P2-S157). It sends none for a failed emergency order (P2-S150), an exit-retry entry
  dropped as stale (P2-S099), collected entries lost after an exception (P2-S097), a failed cancel (P2-S159), an "already
  flat" skip (P2-S142) or a failed candidate read (P2-S022); those leave log lines only, most of them CRITICAL. What the
  kill switch notifies is A13's. Whether the log lines were watched is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION with UNKNOWN / NOT ESTABLISHED, as labelled.
- P2-M05 [FACT; occurrence UNKNOWN / NOT ESTABLISHED] (FH-17, FH-20, FH-24, FH-29; the adapter and limiter are A04's)
  The rate limiter's acquire also raises BrokerRateLimitError, for a request above the bucket's capacity or when
  max_wait_sec passes without a token (broker/rate_limiter.py L181-184, L190-199, L214-223). It is a BrokerError
  (core/exceptions.py L243) raised locally, before any broker call, from the acquires outside the adapter's try that
  P2's paths reach: place_order ZA L622, cancel_order ZA L1058, get_positions ZA L1266, get_quote_raw ZA L1818. The
  draft names only RateLimitAbortedError from these acquires (P2-S065, P2-S140, P2-S150, P2-S161) and treats
  BrokerRateLimitError only as a broker-429 class (P2-S205). On P2's paths: the TGT-only placement catches it and
  returns placed=False, outcome "failed" (LIM L579-599; OP L2741-2744); on the exit retry the SL leg's handler re-raises
  it (LIM L392-408) and, its text holding neither keyword, the classifier rejects it (OP L3345-3357), so the non-LTP
  branch runs (OP L3629-3648), while a TGT-leg one is caught (LIM L475-490) and gives the SL-only result of P2-S113 to
  P2-S115; the emergency exit's place_order treats it as a failed order and returns False (OP L3938-3947); a cancel logs
  "cancel_raised" (OP L4610-4620); the positions read gives the fallback side and qty (position_helpers L43-45,
  L62-63); the LTP read gives None and the MARKET branch (OP L4059-4064, L3908-3910). Whether the limiter waits past
  max_wait_sec at runtime is UNKNOWN / NOT ESTABLISHED.
  (added at check: P2 CHECK section B)
  Resolution (Round 2 record, section 7, M05): ADOPTED: broker/rate_limiter.py L190-199 and L214-223 (docstring
  L183-184); core/exceptions.py L243 (client-side, distinct from BrokerRateLimit429Error at L261; ZA comment
  L72-73); acquires outside the adapter's try at ZA L622, L1058, L1266, L1818; the classifier matches neither
  keyword (OP L3330-3359).

### 9.5 Precision and invalid values (C11)
- P2-S195 [FACT] (TGT price) calc_tgt_price returns entry ± risk × rr with no rounding and no floor (price_math
  L113-116). With a band, LIM places the value clamp_exit_into_band returns (A09's, cited only; P2-S060); without one, the
  unrounded value (P2-S061). The adapter snaps a LIMIT price to the nearest tick of its own tick source before sending
  (ZA L567-569, L1449-1450; A04's rule) and returns the snapped price as PlacedOrder.price (ZA L675). LIM returns its own
  tgt_price, not placed.price (LIM L616-622), and OP stores that value in the orders row and passes it to track as the
  expected price (OP L2748, L2766, L2795-2804). The stored TGT price can therefore differ from the price sent by up to
  half a tick.
  Check (P2 CHECK A): CONFIRMED — price_math L113-116; ZA L567-569, L1449-1450, L675; LIM L616-622; OP L2748, L2766, L2795-2804.
- P2-S196 [FACT] (non-positive TGT) For a SHORT trade calc_tgt_price gives entry − risk × rr (price_math L116), which is
  0 or less when risk × rr ≥ entry. On the TGT-only chain OP replaces a result of 0 or less with the stored tgt_initial
  and returns "skipped_unplaceable" with no broker call when that is also 0 or less (OP L2713-2724, L2733-2734;
  P2-S054), so no price of 0 or less reaches the adapter from that chain; a positive price on the wrong side of the
  fill is refused only by the clamp, which runs only when a band is returned (P2-S060 to P2-S062). On the exit retry,
  actual_tgt_price (OP L3565-3572) goes to place_exits with no positivity test in OP (L3574-3586); what LIM does with
  it is P1's (pointer), and an SL-only result then follows P2-S113 to P2-S115. Whether such inputs occur is UNKNOWN /
  NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — price_math L116; OP L2713-2724, L2733-2734, L3565-3586; LIM L559-577 and price_math L335-339 (a band clamp refuses a price of 0 or less). Pointer: on the exit retry with no band, a TGT of 0 or less reaches the adapter's ValueError (ZA L2106-2109) after the SL was placed (LIM L465-490 catches only BrokerError), which is P2-M04's case rather than an SL-only result.
- P2-S197 [FACT] (emergency price) The price is rounded away from the LTP on OP's tick (P2-S145, P2-S148); a SELL at about
  one tick can give 0.0, which the adapter refuses (P2-S147). The orders row and the alert carry exit_price before the
  adapter's snap (OP L3974, L4018; ZA L567-569), and a 0.0 price is stored as NULL (OM L333).
  Check (P2 CHECK A): CONFIRMED — OP L3974, L4018; ZA L567-569; OM L333.
- P2-S198 [FACT] (quantities) retry_tgt_for_trade uses int(qty_filled or 0) and skips 0 or less (OP L2683-2685); the exit
  retry sends the queued qty_filled, not re-read and not converted (P2-S103); the emergency exit sends the helper's int
  net or max(0, int(fallback_qty or 0)) and skips 0 or less (position_helpers L41, L63; OP L3889). The adapter refuses a
  qty that is not a positive int with ValueError (ZA L2097-2100), which the emergency exit treats as a failed order
  (P2-S150).
  Check (P2 CHECK A): CONFIRMED — OP L2683-2685, L3560; position_helpers L41, L63; OP L3889; ZA L2097-2100.
- P2-S199 [FACT] (non-finite values; pointer for P7's L1-085) _fetch_ltp keeps an LTP only when float(last_price) > 0 (OP
  L4057-4058): a NaN fails the test and gives None (the MARKET branch), while +inf passes and reaches
  marketable_limit_price (OP L3903-3906), whose round_to_tick converts it with Decimal(str(price)) and calls quantize
  (price_math L48-57).
  Check (P2 CHECK A): CONFIRMED — OP L4057-4058, L3903-3906; price_math L48-57.
- P2-S200 [INTERPRETATION] In Python's default decimal context, quantize of an infinite value raises InvalidOperation, which
  is not a ValueError; it would leave the emergency exit through the unguarded helper call (P2-S146), and the caller's
  hard kill would not run. This is a reading of the language's rules, not an executed test. Whether a quote can carry an
  infinite last_price is UNKNOWN / NOT ESTABLISHED.
  Check (P2 CHECK A): CONFIRMED — INTERPRETATION is the right label (language rules); occurrence UNKNOWN / NOT ESTABLISHED.
- P2-S201 [FACT] (time values) The manager compares tz-aware IST times and stores ISO strings with +05:30 (P2-S014,
  P2-S026). The exit retry's age test subtracts enqueued_at = now_ist() from now_ist() (OP L3394, L3510-3520), both from
  core/time_authority.py now_ist (L94-99), which returns a tz-aware IST datetime.
  Check (P2 CHECK A): CONFIRMED — OP L236 (import), L3394, L3510-3520; core/time_authority.py L58-59, L94-99.

## 10. The cited-only row FH-36 (pointers; any fact relied on, proved)
Statements P2-S202 to P2-S204. FH-36 is cited only (ledger row FH-36: "The carve-out calls,
CITED ONLY from A10 STUDY 5.9 and A10 AL-20 (not re-studied; A09's formulas not re-audited)"). Lead: A10 AL-20, A10
STUDY 5.9.

- P2-S202 [FACT] (FH-36, cited only) P2's carve-out calls are LIM L560 (clamp_exit_into_band in place_tgt_only), OP L2715
  with L2720 (calc_tgt_price with _resolve_fill_rr in retry_tgt_for_trade) and OP L3565 with L3570 (the same pair in the
  exit retry). Their call sites, inputs and use are recorded at P2-S054 (OP L2715, L2720), P2-S060 and P2-S061 (LIM
  L560) and P2-S103 (OP L3565, L3570). The formulas themselves are A09's and are not re-audited here.
  Check (P2 CHECK A): CONFIRMED — LIM L560; OP L2715, L2720, L3565, L3570.
- P2-S203 [FACT] The facts relied on, proved from the code: calc_tgt_price returns entry ± abs(entry − sl) × rr with no
  rounding or floor (price_math L100-116); _is_long accepts "LONG" or "BUY" (price_math L79-81), so the exit retry's
  fill_entry.direction and LIM's entry_side both select the formula's side; _resolve_fill_rr returns the stored ratio
  when it is above 0 and otherwise self._rr_ratio, 2.0 on the committed wiring, with a WARNING (OP L4153-4178, L571;
  P2-S184 (j)); clamp_exit_into_band accepts "BUY" or "SELL" as direction (price_math L326, applied through
  _is_long(direction) at L333), and LIM uses its placeable,
  price and was_clamped fields (LIM L564-577).
  (corrected at check: P2 CHECK A, P2-S203)
  Check (P2 CHECK A): CORRECTED — Wrong line, as at P2-S060: orders/price_math.py L321 is a blank docstring line; clamp_exit_into_band (def L284) states the direction contract at L326 ("LONG"/"SHORT" (or "BUY"/"SELL")) and applies _is_long(direction) at L333. The rest is right: price_math L100-116, L79-81; OP L4153-4178, L571; LIM L564-577. Label FACT unchanged.
  Draft wording:
  > - P2-S203 [FACT] The facts relied on, proved from the code: calc_tgt_price returns entry ± abs(entry − sl) × rr with no
  > rounding or floor (price_math L100-116); _is_long accepts "LONG" or "BUY" (price_math L79-81), so the exit retry's
  > fill_entry.direction and LIM's entry_side both select the formula's side; _resolve_fill_rr returns the stored ratio
  > when it is above 0 and otherwise self._rr_ratio, 2.0 on the committed wiring, with a WARNING (OP L4153-4178, L571;
  > P2-S184 (j)); clamp_exit_into_band accepts "BUY" or "SELL" as direction (price_math L321), and LIM uses its placeable,
  > price and was_clamped fields (LIM L564-577).
- P2-S204 [FACT] The two P2 calls differ in their inputs: the TGT-only chain uses the stored entry_actual_price,
  sl_initial and tgt_risk_reward_applied, falls back to tgt_initial and refuses a price of 0 or less (OP L2706-2734);
  the exit retry uses the queued avg_fill_price, fill_entry.sl_price and fill_entry.tgt_risk_reward, with no fallback
  and no positivity test (OP L3559-3586; P2-S196).
  Check (P2 CHECK A): CONFIRMED — OP L2706-2734, L3559-3586.

## 11. Inherited items, M1 records and the M2 pointer (ID -> statements)
Statement P2-S205 (the M2 pointer's one added fact). Each item's ID, owner, classification,
status and treatment are copied unchanged from the ledger (Revision 3; items cited by ID); a "…" is the ledger's own
truncation. (Assembly note: the writer copied Revision 1 and cited each item by its Revision 1 line; the line citations
are replaced by item IDs and ledger tables (BRIEF_ASSEMBLY rule 11; Round 2 record, section 8; P2 CHECK section C, C.3
(2)), and L1-090's three fields and R-49's owner text are Revision 3's (C.3 (1), C.3 (3)). Draft wording: "copied
unchanged from the ledger (Revision 1, line given)"; each item's "(ledger Lnnn)".) Each record keeps its topic, ID, owner, classification and status (D-42 form); P2 records A11-side facts
only, with no ISSUE/MATCH classification of its own.

### 11.1 Primary items (11)
- L1-001 A01 C11 (ledger table L1). Owner: "A01 for `main.py`, `core/market_windows.py` and `utils/holiday_guard.py`; the
  consumers' constants belong to A04 (token monitor), A11 (TGT retry), A12 (reconciler), A15 (dashboard, watchman), A20
  (pre-flight)." Classification: ISSUE; FACT, INTERPRETATION, OPEN QUESTION. Status: AGREED in part; OPEN QUESTION in
  part (A01-09: the exact calendar failure behaviour). Treatment: Group D (AGREED, 06-Nov-2026, with its exceptions);
  A01-09 (OPEN). -> P2-S014 to P2-S019 (the rules applied, the differences from the shared derivation, the loop outside
  its window), P2-S184 (f) (trading_hours not read); the kill-switch guard beside it, P2-S011 to P2-S013.
- L1-006 A01 B-36 (ledger table L1). Owner: "A01; the callers' owners (A05 live feed, A06 signal processor and webhook
  receiver, A10 order placer, A11 shadow tracker, A12 EOD, A18 regime and V3 capture) for their call sites."
  Classification: ISSUE; FACT. Status: AGREED. Treatment: Group D (AGREED, 06-Nov-2026, with its exceptions). ->
  P2-S014, P2-S020 (no P2 caller of the MarketWindows class; the manager passes an IST-aware time to the module
  function), P2-S201.
- L1-020 A03 P-05 (ledger table L1). Owner: "A03 (the setters); A11 (the retry manager); A12 (stuck-EXITING reader); A09
  (governor windows)." Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A03 treatment group TG5
  (AGREED, 11-Nov-2026). -> P2-S030 to P2-S037.
- L1-090 A09 GA-02 (ledger table L1). Owner: "A09 (the two queries); A03 (the column's use as a clock, R-13; the writers'
  SQL); A10, A11, A12 and A13 (the callers that stamp `updated_at`, interface); A07 (SL-13, the script's day key)."
  Classification: "UNKNOWN / NOT ESTABLISHED, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. UNKNOWN parts (a) to
  (f): no source states which P&L, which day key, w…". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)". Treatment:
  "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)". (Fields corrected at check: P2 CHECK section C, C.3 (1);
  corrected at E4: Round 2 record, section 8: ledger Revision 3's values, the same as Revision 2's, in place of the
  draft's Revision 1 shifted fields. Draft wording of the three fields: Classification: "FACT (re-read): today's figure
  sums `gross_pnl` of the strategy's CLOSED and CLOSED_MANUAL rows whose `updated_at` text starts with today's IST
  date;…". Status: "07-Dec-2026, A09 issue discussion batch 1 (A09-14, A09-Q-01, second part; A09-31, GA-R1; answered
  OPEN; Open Issues Register); read-back confirmed by…". Treatment: "not established. (AUDIT line 3395)".) -> P2-S034, P2-S035, P2-S038, P2-S039; the EXITING writes of P2's other paths,
  P2-S127, P2-S153.
- L1-096 A10 AL-09 (ledger table L1). Owner: "A10 (the texts); A11 (what the protective methods do on failure)."
  Classification: "ISSUE (minor). FACT; HISTORICAL. The FIX-028 text describes behaviour differently in a way that
  changes meaning: its "on final failure, trigger soft_…". Status: OPEN QUESTION. Treatment: "A10 batch 8, item 5, T3:
  treatment OPEN (Open Issues Register A10-40); its finalised Phase 2 consideration carried forw…". -> P2-S104 to
  P2-S108 (limits, texts, history), P2-S119 to P2-S124 (the hard kill fired), P2-S134, P2-S146, P2-S150, P2-S151 (the
  emergency exit and its failure), P2-S032, P2-S033 (the TGT-retry give-up: no kill), P2-S188 (no time-based
  escalation). Related OIR entry A10-40 (ledger table L4): cited only.
- L1-100 A10 AX-09 (ledger table L1). Owner: "MATCH: the lock use, the synchronous subscription and the transaction rule are
  as stated. Counted elsewhere: the unlocked sector counters (AE-10); the get-then-pop window (AX-02); the synchronous
  protective work inside `publish()…". Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN
  records only). Status: n/a (MATCH). Treatment: n/a (MATCH). -> P2-S079, P2-S090, P2-S092, P2-S190 (the map's lock;
  the registration's unlocked check-then-set).
- L2-01 A05 IN-07 (ledger table L2). Owner: "A10 (the consumer's code and its classification); A05 (the cache's contract,
  which the record finds kept)." Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A05 treatment
  group TG12 (AGREED, 17-Nov-2026). -> P2-S085 to P2-S087.
- L2-02 A04 PR-10 (ledger table L2). Owner: "A04 (the helper's symbol-net contract); A13 (the kill switch's flatten and retry
  decisions; boundary); A10 (the emergency exit; boundary)." Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL.
  Status: AGREED. Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026). -> P2-S137 to P2-S139.
- L2-03 A04 PR-11 (ledger table L2). Owner: "A04 (the helpers; the adapter's unlogged failure classes are parts RD and RL);
  A13 and A10 (the callers' logs; boundary)." Classification: ISSUE; FACT; INTERPRETATION. Status: AGREED. Treatment: A04
  treatment group TG25 (AGREED, 13-Nov-2026). -> P2-S140 to P2-S142.
- L2-08 A05 LF-13 (ledger table L2). Owner: "A05." Classification: ISSUE; INTERPRETATION; FACT; HISTORICAL. Status: AGREED.
  Treatment: A05 treatment group TG3 (AGREED, 17-Nov-2026). -> P2-S090 to P2-S093, P2-S189.
- L2-09 A05 LF-17 (ledger table L2). Owner: "A05 (the feed); A10 (the subscribing caller); A15 (the census)."
  Classification: ISSUE; FACT; HISTORICAL; INTERPRETATION. Status: AGREED. Treatment: A05 treatment group TG8 (AGREED,
  17-Nov-2026). -> P2-S084, P2-S088, P2-S089.

### 11.2 P2's added side (5)
- L1-011 A02 K-07 [P4, P2] (ledger table L1). Owner: "A02 (the keys); A12 (EOD, reconciler); A11 (structure exit); A19 (t2
  script); A13 and A10 (configured consumers)." Classification: ISSUE; FACT. Status: AGREED in part; OPEN QUESTION in
  part (the SL offset's design details, A02-11; the emergency exit buffer part AGREED, group G2). Treatment: "Two parts:
  the SL offset decided with Open Issues Register A02-11 (AGREED in part, 08-Nov-2026: the Phase 2 input as re…". ->
  P2-S145, P2-S148, P2-S184 (g) and (h), P2-S186. P4 answers first.
- L1-045 A04 CS-10 [P4, P2] (ledger table L1). Owner: "A13 (the kill switch's builder) and A10, A11, A12 for their builders'
  tick sources (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36)." Classification: ISSUE;
  FACT; INTERPRETATION. Status: AGREED. Treatment: A04 treatment group TG18 (AGREED, 13-Nov-2026). -> P2-S144, P2-S145,
  P2-S148, P2-S149. P4 answers first.
- L1-084 A09 PD-05 [P5, P2] (ledger table L1). Owner: "A09 (the helpers); A10, A11 and A12 (the callers' handling of the
  result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface)." Classification: "ISSUE (minor,
  latent). FACT; HISTORICAL; INTERPRETATION. ISSUE parts: the "Raises" omits the negative-buffer error (wording) (…)
  (AUDIT line 970)". Status: OPEN QUESTION. Treatment: A09 batch 2, group PD-A, T3: treatment OPEN (Open Issues Register
  A09-37). -> P2-S145 (the "Raises" text), P2-S146, P2-S147, P2-S197. P5 answers first (the GTT placer).
- L1-097 A10 AL-15 [P1, P2] (ledger table L1). Owner: "MATCH (continuation as the docstring and the BL-4 comment state);
  failure handling; owner A10 (the continuation); A09 (LR-05, FL-16, FL-07 unchanged: the ledger consequences); A04
  (CG-02 unchanged; disposed as an A11 pointer unde…". Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE
  and UNKNOWN records only). Status: n/a (MATCH). Treatment: n/a (MATCH). -> P2 side (protection after a kill fires):
  P2-S011 to P2-S013 (the TGT retry skips while any kill state is active), P2-S125, P2-S126, P2-S172 (the exit retry
  and the emergency exit do not check the kill switch). The commit-failure continuation is P1's.
- L1-099 A10 AL-20 [P1, P2] (ledger table L1). Owner: "MATCH (A10's calls against A10's own texts: the fill-based target,
  the ratio fallback, the fill as the gate reference, the fail-open precondition, `placeable` read everywhere); logic and
  calculation (inputs and use), flow and sta…". Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and
  UNKNOWN records only). Status: n/a (MATCH). Treatment: n/a (MATCH). -> P2-S060 to P2-S062, P2-S067, P2-S073,
  P2-S102, P2-S117, P2-S195, P2-S202 to P2-S204. P1 answers first.

### 11.3 M1 records (D-42 form; A11-side facts only)
- R-09 A04 OA-16 (ledger section 7): "ISSUE; FACT; INTERPRETATION; OPEN QUESTION | AGREED"; owner text "A04 (the chokepoint's
  default); A10, A11, A12, A13 (each caller's order type and fallback)". P2 first (P3 and P4 add their sides). ->
  P2-S150, P2-S152 (the emergency exit's MARKET fallback is sent without the band). Related OIR entry A04-17 (ledger
  L993): cited only.
- R-21 A02 K-59 (ledger section 7): "MATCH (AUDIT table; not in AFR)"; "`tgt_retry` (L486; 4)"; owner text "A11". ->
  P2-S001 to P2-S003, P2-S027, P2-S183, P2-S184 (a) to (d).
- R-28 A03 P-36 (ledger section 7): "MATCH (AUDIT table; not in AFR)"; "TGT retry reads and SL lookup"; owner text "A03; A10,
  A11". -> P2-S021, P2-S048 to P2-S051, P2-S100, P2-S101, P2-S179. Related OIR entries A03-33 and A03-34
  (ledger table L4): cited only; the status sets are at P2-S051, P2-S132 and P2-S179.
- R-29 A03 P-37 (ledger section 7): "MATCH (AUDIT table; not in AFR)"; "TGT flag setters (contract part)"; owner text "A03;
  A11". -> P2-S024, P2-S030 to P2-S034.
- R-38 A04 RD-34 (ledger section 7), added side (P6 first): "MATCH (AUDIT table; not in AFR)"; "`get_quote_raw`: the raw
  return contract"; owner text "A04 (A10, A11, A13 callers)". -> P2-S143.
- R-49 A09 PD-19 (ledger section 7), added side (P5 first): "MATCH (AUDIT table; not in AFR)"; "`calc_sl_price`,
  `calc_tgt_price` and `calc_gtt_limit_price`: formulas and contracts (components of STUDY section 3.1)"; owner text
  "MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (the GTT helper's "Raises" is
  complete, unlike PD-04's and PD-05's). Owner A09; A10 and A11 (the callers, interface). The copies of t…". (Owner text
  restored as ledger Revision 3 gives it: P2 CHECK section C, C.3 (3); Round 2 record, section 8. Draft wording: "...
  coded as their docstrings state (…). Owner A09; ...".) -> P2 cites the carve-out calls: P2-S054, P2-S103, P2-S195, P2-S202 to
  P2-S204.

### 11.4 M2 pointer
- A04 OA-07 (ledger section 6, M2: "a broker 429 on "an exit placed by A11 to A13" is raised once to its caller"). P2's
  code places and cancels exits, so it touches the subject. -> P2-S065, P2-S105, P2-S150, P2-S161, P2-S193, P2-S205.
- P2-S205 [FACT] BrokerRateLimitError and BrokerRateLimit429Error are BrokerError subclasses (core/exceptions.py L243,
  L261); RateLimitAbortedError is not (it derives from TradingSystemError, L284). On P2's paths: LIM's TGT-only placement
  catches BrokerError and returns placed=False (P2-S065), so a 429 raised as either BrokerError subclass becomes "failed"
  and a later retry by the manager (P2-S032), while RateLimitAbortedError leaves retry_tgt_for_trade (P2-S193 (b)); the
  exit retry sends any placement exception that is not an LTP-validation error to the emergency exit and the hard kill
  (P2-S105); the emergency exit treats any exception from place_order as a failed order (P2-S150); a cancel's rate-limit
  abort is logged per id (P2-S159, P2-S161). Which exception the adapter raises for a broker 429 is A04's.
  Check (P2 CHECK A): CONFIRMED — core/exceptions.py L158, L243, L261, L284. Precision: on the exit retry a BrokerError on the TGT leg (a 429 included) is caught inside LIM (L475-490) and becomes the SL-only result of P2-S113 to P2-S115, not an exception at OP L3587; the limiter's own BrokerRateLimitError is P2-M05.

### 11.5 Plan questions answered by this part
- B7 (the failure paths): sections 3.5, 4, 5.4, 6 and 9.4. C10 (the re-placement): P2-S075. D15 (the emergency exit's
  side): P2-S135, P2-S137 to P2-S141. E19: P2-S025 to P2-S033, P2-S099, P2-S104 to P2-S106, P2-S188. E20 (the retry
  side): section 7. A3 (the exit-retry map): P2-S076 to P2-S079, P2-S177, P2-S192. C11: section 9.5. H29: section 8.
  H30: sections 9.1 and 9.2. H31: sections 7.5 and 9.3. H32: section 9.4. H33: section 13. H34: section 12.

## 12. UNKNOWNs (H34) and points for the AUDIT
Statements P2-S206 to P2-S208. No ISSUE or MATCH classification is made here; the points
are for the AUDIT, where the KNOWN DEFECT test is applied (no statement in this draft carries that label).

### 12.1 What static evidence cannot establish (H34)
- P2-S206 [UNKNOWN / NOT ESTABLISHED] Runtime facts this reading cannot establish, each recorded where it arises:
  (a) the production values of every configuration key (P2-S185);
  (b) whether the process ran across days or on non-trading days, and so whether TGT retries ran then (P2-S019,
      P2-S039);
  (c) whether a TGT-retry flag write landed on an EXITING or CLOSED row (P2-S037, P2-S039);
  (d) whether any exit retry was queued, fired, dropped as stale, lost after an exception or left without a tick
      (P2-S087, P2-S097, P2-S099, P2-S188), or registered twice (P2-S092);
  (e) whether the SL-only result reached the exit retry's persist step (P2-S115);
  (f) whether the emergency exit ran, and with what result: a netted quantity (P2-S139), the fallback (P2-S141), a
      failed order (P2-S151), a tick mismatch (P2-S149), a zero or non-finite price (P2-S147, P2-S200);
  (g) what the SDK and the broker do with a None cancel id (P2-S164), and whether any cancel failed and left a live
      leg (P2-S166, P2-S167);
  (h) whether two paths ever acted on one trade at once (P2-S126, P2-S173 to P2-S175);
  (i) whether the terminal-status trigger exists in the production database (P2-S128);
  (j) whether the broker applied any protection to a MARKET order sent without the band (P2-S152);
  (k) how long the consumer thread was held by a retry (P2-S098), and whether the log lines were watched (P2-S194).
  Check (P2 CHECK A): CONFIRMED — UNKNOWN / NOT ESTABLISHED is the right label; each item points to the statement where it arises.
- P2-S207 [HISTORICAL] Legacy texts about runtime, not verified: the emergency exit's telemetry comment says the
  "FIX-148/181 emergency path has 0 executions ever (audit P5.2)" (OP L3870-3872); OP-NS5 cites live hard-kill firings on
  15, 16 and 19 June (OP L151-155; P2-S108); the comment at OP L3758-3762 says the exit-retry path "was itself dead until
  23-Jun" (P2-S118).
  Check (P2 CHECK A): CONFIRMED — HISTORICAL; OP L3870-3872, L151-155 (quoted words L152-155), L3758-3762.

### 12.2 Points for the AUDIT (static readings; each with its statements)
- P2-S208 [FACT] Index of points for the AUDIT, without classification. Each point carries the labels of the statements
  it names (FACT or INTERPRETATION there) and adds no new finding.
  1. The manager's kill-switch call passes no intent, so the default "entry" makes it skip under SOFT_KILL as well as
     HARD_KILL, against its docstring (TRM L273-278; KS L510-526; P2-S011 to P2-S013).
  2. The manager's market window uses module constants, with no weekend, holiday or special-session test (TRM L282-290;
     P2-S017).
  3. A failed candidate read is a "clean" cycle and never reaches the crash-loop alert (TRM L292-299; P2-S022,
     P2-S046).
  4. The flag writes have no status predicate and move updated_at (SS L1658-1685; P2-S034 to P2-S037).
  5. The wrong-side test of the TGT retry runs only when the quote returns a band (LIM L559; P2-S061, P2-S062).
  6. place_tgt_only's docstring says "NEVER raises"; it catches only BrokerError (LIM L544, L589; P2-S065).
  7. A queued exit retry whose symbol is missing from the cache blocks every queued exit retry (OP L3449-3453; P2-S085
     to P2-S087).
  8. The tick-callback registration is an unlocked check-then-set, and the feed cannot de-duplicate or remove a bound
     method (OP L3407-3409; P2-S090 to P2-S093).
  9. The exit retry has no timer: the 180 s drop runs only when a tick fires, without escalation (OP L3510-3520;
     P2-S099, P2-S188).
  10. An exception in a fired retry loses the other collected entries (OP L3485-3489; P2-S097).
  11. The SL-exists branch discards retry_tgt_for_trade's result (OP L3536-3542; P2-S101, P2-S102).
  12. An SL-only result in the exit retry reaches insert_orders_atomic with price None, raises TypeError
      (INTERPRETATION, P2-S114), and the
      persist-failure branch cancels the live SL and fires the hard kill (OP L3686, L3692-3702; OM L387; P2-S113 to
      P2-S115).
  13. The soft_kill texts against the hard kill in the code (OP L1802-1804, L3496-3497; P2-S107).
  14. The exit retry and the emergency exit make no kill-switch check (P2-S125, P2-S126).
  15. EXITING is written after the emergency order; on the "already flat" branch the trade becomes EXITING with no exit
      order (OP L3889-3895, L3960; P2-S130, P2-S142).
  16. The resting-exit cancel query omits REJECTED (OP L3838; P2-S132).
  17. The emergency quantity is the symbol's net across products, sent under the trade's intent (OP L3886-3896,
      L3935; position_helpers L36-42; P2-S138, P2-S139).
  18. A failed positions read gives an unlogged fallback; only a non-dict payload, a missing or empty "net" list and
      rows lacking a quantity or the matching tradingsymbol read as flat, and other malformed payloads raise at ZA
      L1277-1288 and give the fallback (position_helpers L43-45, L62-68; P2-S140, P2-S141).
  19. The price helper is called outside any try, so an exception from it skips the caller's hard kill (OP L3904-3906;
      P2-S146, P2-S200).
  20. A SELL near one tick gives 0.0, which the adapter refuses, and no MARKET fallback follows (OP L3903-3947;
      price_math L149-150; ZA L2106-2109; P2-S147).
  21. The MARKET fallback is sent without the protection band (OP L3929-3937; ZA L505, L531-534; P2-S152).
  22. The emergency order is recorded with leg "EOD", whose exit reason is "EOD_SQUAREOFF" (OP L3982, L415-419; P2-S155,
      P2-S180).
  23. A failed emergency order sends no alert from P2's code (OP L3938-3947; P2-S150, P2-S194).
  24. _cancel_broker_orders passes a None id through, and no caller gets an outcome (OP L3698-3701, L4607-4609;
      P2-S162 to P2-S167).
  25. Two callers of retry_tgt_for_trade on different threads share no guard beyond the orders-table read (TRM L313;
      OP L3541, L2698-2700; P2-S173).
  26. Every retried TGT's fill-map entry says "LIMIT_TRIPLE" (OP L2792; P2-S074, P2-S181).
  27. The stored TGT and emergency prices are the values before the adapter's tick snap (P2-S195, P2-S197).
  28. A restart loses the exit-retry queue with no database trace (OP L650-653, L3361-3429; P2-S177, P2-S178).
  29. resolve() is called outside a try on both retry paths after the broker placement (OP L2757, L3664; P2-S069,
      P2-S070, P2-S111); not reachable at the committed product_map.
  (corrected at check: P2 CHECK A, P2-S208)
  Check (P2 CHECK A): CORRECTED — Point 18 repeats the over-general reading corrected at P2-S141: only a non-dict payload, a missing or empty "net" list and rows lacking a quantity or the matching tradingsymbol read as flat; other malformed payloads raise at ZA L1277-1288 and give the fallback. Point 12 carries P2-S114's label (its TypeError step is INTERPRETATION). The other 27 points match their statements and lines. Label FACT (an index) unchanged.
  Draft wording (changed lines):
  > 12. An SL-only result in the exit retry reaches insert_orders_atomic with price None, raises TypeError, and the
  > 18. A failed positions read gives an unlogged fallback, and an empty or malformed payload reads as flat (position_helpers
  > L43-45, L62-68; ZA L1276-1277; P2-S140, P2-S141).

## 13. Boundary pointers met and scope questions
Statements P2-S209 to P2-S210, and scope questions SQ-1 and SQ-2. Pointers only; each
boundary owner's subject is not studied here.

### 13.1 Boundary pointers met (H33)
- P2-S209 [FACT] Topics met by P2's code, with where:
  (a) A01 (wiring, call sites): main.py L3143-3155 (the manager), L3014-3045 (protocols and engine), L3061-3088 (the
      placer), L2250 (the kill switch's buffer), L3977 (start), L4080 (health provider), L4252-4277 (shutdown).
  (b) A02 (keys): section 8.
  (c) A03 (store reads and writes, trigger, transaction): SS L506-541, L1468-1508, L1639-1770; core/schema.sql L291-300;
      OM L289-391 (P2-S021 to P2-S026, P2-S034, P2-S048 to P2-S051, P2-S127, P2-S128, P2-S154).
  (d) A04 (adapter and helpers, contracts only): ZA place_order L494-689, cancel_order L1021-1082, get_positions
      L1221-1295, get_quote_raw L1808-1826, _resolve_tick and _snap_order_to_tick L1383-1463, _validate_place_order
      L2080-2137; broker/position_helpers.py L27-68; broker/order_monitor.py L252-310; core/exceptions.py. A04 R-10
      (RD-05, P4's record: get_positions gives [] for an unexpected response) bears on P2-S141.
  (e) A05 (feed and cache): data/live_feed.py L211-244, L593-618; core/instrument_cache.py L223-236, L278-285 (P2-S085
      to P2-S094, P2-S189).
  (f) A09 (formulas, call site and use only): price_math calc_tgt_price L100-116, marketable_limit_price L127-153,
      round_to_tick L30-57, clamp_exit_into_band at LIM L560 (sections 2, 5, 10).
  (g) A10 (entry side; leads used): OP L1076-1077, L4436-4446; leads A10 AL-09, AL-15, AL-18, AL-20, AX-09, P5-S008,
      P5-S009, P5-S054, P5-S056.
  (h) A12: the stuck-EXITING reader (SS L1468-1508; ORC L1500, L1527), the recovery adoption that flags a TGT retry (ORC
      L4406-4470) and the "G5b recovery SL" the H-3 comment names (OP L3532-3535); finding broker orders with no local
      row (P2-S165, P2-S176, P2-S178).
  (i) A13: KillSwitch.is_active, hard_kill and the flatten set (KS L93, L510-526, L690-754); its notifications.
  (j) Parts: P1 (the first placement, OP L2825-3126 and L2554-2658; the thread for OP L2940; LIM.place_exits; the verify
      body); P3 (the CO path; SQ-1); P4 (the exit-fill handler, OP L2299, L2328; first answers to L1-011 and L1-045); P5
      (FEE's DELIVERY gate L151-177 with its comment L146-150, _finalize_cnc_gtt; first answers to L1-084 and R-49); P6 (first answer to R-38); P7
      (E20 and H29 to H34 consolidation; FH-37; L1-085, for which P2-S199 and P2-S200 give the emergency exit's facts).
  (corrected at check: P2 CHECK A, P2-S209)
  Check (P2 CHECK A): CORRECTED — (j): FEE's DELIVERY gate is FEE L151-177 with its comment L146-150 (ledger Revision 2, FH-08), not L150-175. The rest is right: main.py L3143-3155, L3014-3045, L3061-3088, L2250, L3977, L4080, L4252-4277; SS L506-541, L1468-1508, L1639-1770; core/schema.sql L291-300; OM L289-391; the ZA ranges in (d); R-10 is A04 RD-05, allocated to P4 (ledger L1171; part plan L404); data/live_feed.py L211-244, L593-618; core/instrument_cache.py L223-236, L278-285; OP L1076-1077, L4436-4446; ORC L1500, L4406-4470; KS L93, L510-526, L690-754.
  Draft wording (changed lines):
  > (FEE's DELIVERY gate L150-175, _finalize_cnc_gtt; first answers to L1-084 and R-49); P6 (first answer to R-38); P7
- P2-S210 [FACT] Writes by P2's code, for P7's source-of-truth map: trades.needs_tgt_retry, tgt_retry_count,
  tgt_last_retry_at and updated_at (TRM via SS L1658-1685); trades.status = 'EXITING' and updated_at (OP L3817-3829);
  orders rows inserted 'PENDING' (OP L2769, L3690-3691, L3965-3975); the in-memory fill map, order-monitor watch list and
  exit-retry map (OP L2784-2804, L3705-3756, L3976-3995, L3386-3395). It writes no trades exit fields, no capital
  record and no GTT state.
  Check (P2 CHECK A): CONFIRMED — SS L1658-1685; OP L3817-3829, L2769, L3690-3691, L3965-3975, L2784-2804, L3705-3756, L3976-3995, L3386-3395. Precision for P7's map: P2's calls also reach trades.exits_verified and exits_verify_detail through _finalize_cnc_gtt (OP L3653 -> L2546-2553) and _verify_exits_placed (OP L3763; docstring L4225-4229), whose bodies are P5's and P1's (OM L272-284).

### 13.2 Scope questions
- SQ-1 (P2-S181; P2-S057, P2-S074) The TGT-only chain makes no protocol test, and the reconciler's recovery adoption
  sets needs_tgt_retry with no protocol test in the lines read (ORC L4458-4463). Is the TGT retry of a trade whose ENTRY
  product is CO or CNC (intent from the ENTRY product, OP L2708-2709; fill-map entry "LIMIT_TRIPLE", OP L2792) in A11's
  scope, and for which part (P2, P3 or P5), or is the reachability question A12's?
- SQ-2 (P2-S174) The H-3 comment names a "G5b recovery SL placed while this retry waited for a tick" (OP L3532-3535).
  The interaction between the reconciler's recovery SL and a queued exit retry (the exit retry's SL check reads only the
  orders table) involves A12's code: record it as an A12 pointer only, or study it in A11 under P7's E20 consolidation?
- Treatment (Claude's Round 10 final check record, F-17): SQ-1 and SQ-2 are consolidated as P7-S119 and P7-S120,
  allocation notes under ChatGPT's Round 1 review (Round 8 E4 addendum Rev 1, P-7; STUDY section 19.3); neither is a
  question for Rama.
