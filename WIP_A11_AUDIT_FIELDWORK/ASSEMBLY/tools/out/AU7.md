## 11. Part AU7 — Lifecycle, concurrency, restart and boundary map

Made by script from the AU7 writer's draft (SHA-256 b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d) and its check (SHA-256 d0d092921f85d44d97f9e3d61d031d20fd0d15b4246fdd4cba5aac5c8610504d), with the consolidated resolution applied: 82 operations (AU7-OP-001 onward, ASSEMBLY_OPERATIONS.jsonl), the local intent-source IDs mapped to IS numbers (intent-sources file, section 6), the draft's sections 1 to 9 kept and their headings renumbered (draft section k is section 11.k). The draft's sections 10 to 12 feed sections 12, 13.2 and 15.1.

### 11.1 Scope, method and intent-source search record

STATUS: DONE

Scope: what STUDY part P7 studied (STUDY sections 9 to 14; evidence file
evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md, EV-P7, 135 statements), as the cross-part
part written after AU1 to AU6 were written and checked; the 108 lines of inputs/allocation/AU7_ALLOCATION.txt. AU7 adds
the cross-part view and does not repeat the parts' audits (the writer's brief section 1).

#### 11.1.1 Clone checks, inputs, code read and searches

Clone checks (the part's start log): at the start (15-Dec-2026 15:19 IST) and at each resume (15:28, 15:50 and 16:14 IST):
legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb, `git --no-optional-locks status --short` empty, no file or
folder with a write bit (`find ... ! -type l -perm /222 -print -quit`: no output); algocore_system HEAD
5537631d1fcfc732617cc02c9da02064518fbf51, status empty; all 32 pinned files MATCH at each check. End checks (15-Dec-2026 16:31 IST, before
the final save): legacy HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb, status empty, no write bit (no output);
algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51, status empty; both tool pins MATCH.

Inputs read: both briefs in full at every run; the direction (SCOPE, AUDIT METHOD, MANDATORY STUDY COVERAGE A to G,
FOCUSED AUDIT QUESTIONS 1, 7 and 8 for this part, EVIDENCE AND OUTPUT REQUIREMENTS, SAFETY); plan REV1 sections 2 to 7;
manifest REV2 (header and sections C, D, F, G, H, I) and the AU7 slice (108 lines); the STUDY (sections 1, 2, 9 to 14,
17, 18.1, 19 and 20); EV-P7, all 135 statements (section 2.6 row "P7-S001..P7-S133" gives the runs); EV-HO (the 29 B
entries, the two added sides, the 25 L4 entries and the four reference-only entries entry by entry; the rest by heading);
EV-INV for FH-37's row and the paths cited; the twelve files of the six checked parts selectively (every "AU7" and
"P7-S" mention, record headings, verdict tables, sections 10 and 12), never in full in one step; the Decision Register
(D-54, D-52 and a search for lifecycle terms); the Open Issues Register at the 25 entries' lines; the A01 AUDIT at
L521-522 (S-28, S-29); the Master System Investigation Index at the lines of section 2.6.5; the five existing legacy
technical records (searched; 03_STARTUP_RUNTIME_AND_SCHEDULER.md read at its start and teardown lines).

Code read at 970aabf (static only; lines in the records and tables): main.py (construction L2927-3155 and L3807;
start-up L3866-4000; signal handlers L1570-1579; `_shutdown` L1599-1831; `main()` L2185-2190; `__main__` L4285-4293); (corrected at check: AU7 check F.11, O-03; AU7 check B.2, STUDY section 13 (2); RESOLUTION 6 (AU7)) Draft wording: «`__main__` L4286-4293);»
OP (fill map and locks L647-653, dispatcher L1767-1786, first-placement except L2909-2944, exit-fill handler, TGT retry,
exit retry L3404-3489 and L3510-3541, emergency exit L3817-3984, tick and LTP helpers L4026-4058); OM `close_trade`;
CG; CGM (reconcile L108-156, parse L258-276, gather L434-447, GTT close L549-556); TRM; STM; SR; ST; SEM, BEM, SBM
(constructors, sets and raw writes); core/events.py; data/live_feed.py; data/candle_store.py; MON (thread, poll except,
status-change except); ORC (start L428-452, poll loop L656-708, cycle call sites L830-1047, CHECK9 guard, recovery
adopt); core/exceptions.py; core/schema.sql; core/state_store.py (the methods cited); broker/rate_limiter.py;
broker/zerodha_adapter.py (method definitions); orders/price_math.py; config/system_config.yaml; core/config_loader.py.

Searches run (every `git grep` in the legacy clone carried the four D-07 exclusions of the common brief section 7:
`':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml'
':(exclude,glob)**/*token*.json'`): `isfinite|isnan|isinf` over OP, FEE, LIM, CO, PM and the nine A11 files (A-015,
LC-13); every form of the open-order list (`get_open`, `open_order`, `.orders`, `"orders"`, `getattr(...order`) over the
nine A11 files and OP, OM, FEE, LIM, CO (LC-17); BreakevenManager and SLBreachMonitor constructor calls in non-test *.py
(LC-18); `fno` and `banned`, case-insensitive (LC-23); the readers of EXITING (LC-02); `subscribe(` in the A11 files and
OM (section 2.6.2); the non-test callers of CGM's `reconcile` (section 2.6.4 row 7); `os.environ|getenv(` over the nine
A11 files and OP, OM, FEE, LIM, CO (section 1.3: no match); lifecycle terms over docs/ (section 1.3); six A11 method
names over tests/ (section 1.3); and the searches named in each record. In algocore_system only the named files were
searched (`grep -n` on the STUDY, the evidence files, the registers, the index, the technical records); in
/home/user/a11_audit_fieldwork only the twelve named part files and AU7's own files. No recursive search of the
fieldwork tree was run.

Recorded deviations (Round 7, as RESOLUTION section 11 states them): W-1, in the first run, and W-2, in the writer's first resume (15:43 IST), one composed shell command each began with an empty interpreter call, which the environment blocked before anything ran (no effect; the work was redone by a clean command); W-3: eight MATCH records were saved in one save (Claude's finding at the Round 7 return checks); the runs stopped three times (two on a context compaction, one at an own-choice saved point) and were resumed three times from the last saved point with every pin and check repeated; no work was repeated and nothing unsaved was lost. The writer's logs stay outside the AUDIT. (corrected at resolution: RESOLUTION 12 item 6; RESOLUTION 11 (Round 7)) Draft wording: «Recorded deviations (the part's progress log): in the first and third runs one composed shell command each began with an empty interpreter call, which the environment blocked before anything ran (no effect; the work was redone by a clean command); the first and third runs stopped on a context compaction and were resumed from the last saved point with every pin and check repeated; no work was repeated and nothing unsaved was lost.»

#### 11.1.2 Method as applied

The eight steps of the common brief section 4, for the cross-part subjects of the writer's brief section 3: the STUDY's P7
statements and the parts' records were leads only ("lead: <ID>"); every code fact relied on was re-proved at 970aabf
with this writer's file:line; intent was sought in every Document 04 section 5.1 family (1.3), kept apart from evidence
of actual behaviour (code is never an intent source for itself); each value's readers were found by name; flows were
traced on their normal, failure, retry, restart, shutdown and flag routes; reachability at the committed configuration
is stated for every path (section 2.6, row "STUDY 9.1"). A part record that covers a subject in full is a disposition
by pointer (plan REV1 section 4.3); an LC record is written only for what is cross-part or for an allocated item no part
record covers. The checks' verdicts are applied (CORRECTED: the check's text applies); the checks' proposals, contested
readings, owner notes and scope notes are cross-referenced as unresolved and never relied on (section 12, item 1).
Results, labels, the conjunctive KNOWN DEFECT rule and severity words follow the common brief section 5; no runtime
claim is made; the three OPEN FOR RAMA items are audited for their A11-side facts only (section 10).

#### 11.1.3 Intent-source search record (one row per Document 04 section 5.1 family)

| Family | How searched | What was found (HISTORICAL; cited in section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | each key an A11 path reads, by name, in config/system_config.yaml, core/config_loader.py and the strategy schema (section 2.6.1) | key comments stating intent: IS-390, IS-010, IS-403, IS-406 to IS-408; stale or contradictory ones named in section 2.6.1 (rows 4, 8, 9, 13, 14, 16, 20) |
| Environment variables (by name only) | `git grep` of `os.environ` and `getenv(` over the nine A11 files and OP, OM, FEE, LIM, CO | none: no A11 path reads an environment variable |
| Strategy files | committed strategy YAML for the fields A11 reads (`tgt_risk_reward`, `trailing_sl_*`, `smart_tgt_*`, intent and protocol) | values as FACT about the files (section 2.6.1 rows 21 to 23; three DELIVERY strategies, LC-16); no lifecycle intent stated |
| Documents and legacy technical records | `git grep` of EXITING, rehydration, exit-retry and emergency-exit terms over docs/ (61 files hit; runtime accounts there are HISTORICAL); the five existing technical records searched for the A11 objects and the start-up and teardown order | docs/CONFIG_GUIDE.md L399-400 (IS-413: the stuck-EXITING resolution, as section 2.6.1 row 20 reads); docs/SYSTEM_MAP.md L1075-1077 (IS-414: (corrected at check: AU7 check D, correction 7; RESOLUTION 6 (AU7)) Draft wording: «docs/SYSTEM_MAP.md L1075-1076 (IS-414:» A13's conditional EXITING write, as IS-371 states); the technical record's teardown order omits the A11 managers' stops (observation O-04) |
| Comments and docstrings | read at every code site cited | the main intent sources of this part: IS-371 to IS-020, IS-391 to IS-402, IS-011, IS-404, IS-405, IS-409 to IS-411 |
| Function and variable names | read with the code (`_mark_trade_exiting`, `_EXIT_RETRY_TTL_SEC`, `_TERMINAL_ORDER_STATUSES`, `_PROTOCOL_TO_PRODUCT`, `cancel_all_entry_orders`) | names consistent with the docstrings cited; none states an intent the comments contradict |
| Log and alert texts | read at the handlers of section 2.6.4 and the alert calls of section 2.6.5 | log keys only ("order_monitor.process_order_failed", "cnc_gtt_monitor.reconcile failed", the LF CRITICAL text); CGM's "GTT reconcile deferred" alert; no text states that a log line raises an alert (LC-08) |
| Tests (stated expectations only; never run) | `git grep` in tests/ of `_mark_trade_exiting`, `rehydrate_fill_map`, `mark_trade_closed_gtt`, `_on_ltp_tick_for_retry`, `stuck_exiting`, `_shutdown(` | IS-412: the kill switch's tests state that its EXITING write must not clobber an in-flight or terminal trade (tests/unit/test_mc8_async_hardkill.py L305, L326); the only `_mark_trade_exiting` tests are A13's (two files), none OP's; no test states a cross-path ordering for the A11 exit paths |
| Earlier approved records and registers | A01 AUDIT (C14, C15, S-28, S-29), the inherited items' original records through EV-HO, the A10 AUDIT's AX-10 and AL-10, the Master Index | the inherited items' classifications are carried unchanged (section 2.3); A01 C20 (A01 AUDIT L391; IC-55 at L298) records the shutdown order against the "reverse of start" texts as a documentation mismatch (A01's ISSUE, cited, not changed; section 12 item 9); no earlier record states an intended cross-path guard for A11 |
| Rama's recorded intent | the Decision Register (lifecycle, race, restart and shutdown terms; D-52, D-54) and the Open Issues Register answers of the 25 entries | no Rama statement of intent on the A11 lifecycle subjects; every one of the 25 entries is "Rama answered OPEN" (section 2.3), so no Rama intent is established for them |

#### 11.1.4 Focused questions and the records that answer them

| Question (direction, FOCUSED AUDIT QUESTIONS) | Records and tables |
|---|---|
| Q7 (1): the full state progression from entry fill through first protection, management, exit intent, broker order, exit fill, local close and handoff | section 2.6 row "STUDY 9.2"; LC-01, LC-05, LC-10, LC-11, LC-14, LC-19, LC-24; FP-16, RQ-04, RQ-14, SB-14, SB-15, XF-03, XF-22, XF-50, XF-58, GT-22, SH-03 |
| Q7 (2): every competing source of truth and every point where broker and local state can diverge | LC-15, LC-16, LC-03, LC-05; GT-17; section 2.6 row "STUDY 9.6" |
| Q7 (3): idempotency, concurrency, restart, duplicate or lost events and shutdown races | LC-02, LC-03, LC-04, LC-05, LC-06, LC-07, LC-24; sections 2.6.2, 2.6.3, 2.6.4; RQ-09, RQ-27, SB-08, GT-06, SH-26, SH-27, XF-18 |
| Q7 (4): the A10/A11, A11/A12 and other boundaries and handoff contracts | section 2.6.5; section 5; LC-09, LC-10, LC-11 (A12), LC-07 (A01, A04, A13), LC-16 (A10), LC-17, LC-22 (A04), LC-18 (A01), LC-23 (A05) |
| Q8: configuration per key, with stale or contradictory intent sources | section 2.6.1 (24 rows); LC-20, LC-21; SB-01, FP-10, GT-33, XF-15 |
| Q1, the A10/A11 boundary side: every entry-fill route delivered to the intended A11 handler; protocol, product and intent inferred consistently | section 2.6.5, A10 row; LC-05 (the post-restart ENTRY fill reaches no handler), LC-16 (protocol against intent at exit); FP-16, FP-17, FP-18, XF-53 |

### 11.2 Disposition of every allocated item

STATUS: DONE (2.1 to 2.6, with 2.6.1 to 2.6.5)

Every line of inputs/allocation/AU7_ALLOCATION.txt has exactly one row below, whose first cell begins with the line's
key. A pointer ("pointer to XF-18, counted there") is a disposition by a part record that covers the subject in full
(plan REV1 section 4.3); the part's record keeps its own result, wording and number. Part records are cited as the
checks give them (CONFIRMED: the draft applies; CORRECTED: the check's text applies).

#### 11.2.1 Points for the AUDIT (slice section A: P7-S118 points 1 to 18)

| Item | Subject in brief | Disposition | Record(s) |
|---|---|---|---|
| A-001 P7-S118 point 1 | An exception outside the exit-fill handler's tries leaves the trade open, no fill-map entry, no redelivery | CONFIRMED: `get_trade` at OP L2314 runs after the fill-map pop (OP L2294-2296) and outside any try; pointer to XF-18 (AU4; CONFIRMED by the AU4 check; depends on P7-S132 SQ3), counted there, with XF-32 (no alert on the routes that leave a trade open); the log-only final handler across parts is LC-08 | XF-18, XF-32; LC-08 |
| A-002 P7-S118 point 2 | One exception in a fired exit retry loses every entry collected in that batch | CONFIRMED: pointer to RQ-09 as corrected by the AU2 check (store reads OP L3523, L3536 and `resolve()` L3664 outside any try), counted there; the LF per-callback CRITICAL as final handler is in LC-08 | RQ-09; LC-08 |
| A-003 P7-S118 point 3 | The emergency exit's price step lies outside its tries; an infinite LTP leaves no order and, on the first-placement route, no hard kill | CONFIRMED: pointer to RQ-18 (AU2; CONFIRMED) for the step outside the tries, counted there; EXTENDED by LC-13 for the +inf cause across the A11 exit paths (Decimal InvalidOperation at `marketable_limit_price`, OP L3904) | RQ-18; LC-13 |
| A-004 P7-S118 point 4 | CGM's payload reads before the parse step's try abort the whole pass, against "Returns None if unparseable" | CONFIRMED: CGM L262 (`cond.get`) and L265 (`len`) run before the try at L267-275, under the docstring's "Returns None if unparseable." (CGM L260); pointer to GT-25 as corrected by the AU5 check (two payload shapes raise outside any try; the pass is abandoned and ORC logs ERROR, ORC L437-439, L684-689), counted there | GT-25 |
| A-005 P7-S118 point 5 | Rate-limit errors during shutdown route a first placement to the emergency exit and the hard kill | CONFIRMED and consolidated: pointer to FP-02 (AU1) and RQ-29 as corrected (AU2) for each part's side; LC-07 records the one route in time from main.py L1629 to L1774 (RateLimitAbortedError is a TradingSystemError, core/exceptions.py L284; LIM catches BrokerError only). Depends on P7-S132 SQ2 (OPEN FOR RAMA) | LC-07; FP-02, RQ-29 |
| A-006 P7-S118 point 6 | Logged-only handlers raise no operator alert in-process | CONFIRMED: LC-08 (the final handlers on six routes write log records only; a MATCH part: the logger sends no alert, as core/logger.py L32-33 states) | LC-08 |
| A-007 P7-S118 point 7 | CHECK9's cascade guard counts only EOD MARKET rows, while the emergency exit stores a LIMIT row with an LTP | CONFIRMED: LC-09 (ORC L2886-2891 against OP L3903-3910, L3963-3970) | LC-09 |
| A-008 P7-S118 point 8 | A DELIVERY trade closed by an OP exit leg is costed and released as MIS/INTRADAY | CONFIRMED and consolidated: LC-16 (OP L425-428, L2328-2338 against CGM L572-587; three committed DELIVERY strategies); part sides RQ-25 (AU2), XF-53 (AU4), GT-02 and GT-08 (AU5, GT-08 as corrected) | LC-16; RQ-25, XF-53, GT-08 |
| A-009 P7-S118 point 9 | GTT closes leave `closure_source` NULL | CONFIRMED: SS `mark_trade_closed_gtt` and `record_gtt_close_financials` (SS L2423-2468) write no closure axis; pointer to GT-17 (AU5; CONFIRMED), counted there | GT-17 |
| A-010 P7-S118 point 10 | The recovery adopt's TGT flag is cleared by TRM's first attempt ("skipped_no_sl") before G5b places an SL | NARROWED: the flag is cleared only when G5b's SL row is not yet stored when TRM's first attempt runs, 30 s after the flag at the committed backoff (TRM L244-246; SYS L490); the clear itself is certain on that outcome (TRM L345-352) | LC-10 |
| A-011 P7-S118 point 11 | CHECK4 leaves a partially closed trade SL-only, unless the exit retry's TGT-only call places a TGT | CONFIRMED: LC-11 (CHECK4 writes no TGT flag; TRM selects flagged rows only, SS L1694-1696; the exit retry's TGT-only call needs a queued entry within 180 s); with the A12-placed-exit part (CHECK1 CLOSED_MANUAL, before a restart only: after a restart non-terminal A12 'EOD' and G5b 'SL' rows are rehydrated, FH-37, cited only, and close the trade through OP's exit-fill handler, XF-48 as corrected by the AU4 check) depending on P7-S132 SQ1 (corrected at check: AU7 check B, A-011; AU7 check C, missed item 1; RESOLUTION 5.7) Draft wording: «with the A12-placed-exit part (CHECK1 CLOSED_MANUAL) depending on P7-S132 SQ1» | LC-11 |
| A-012 P7-S118 point 12 | The A11 managers stop before the order monitor and the feed; SR's queued tasks can run after `store.close()` | CONFIRMED: LC-06 (main.py L1753, L1758, L1762 before L1768, L1774, L1788, L1828), with SH-27 (AU6) for `EventBus.shutdown` never called | LC-06; SH-27 |
| A-013 P7-S118 point 13 | The raw EXITING writes carry no from-state predicate | NARROWED: confirmed for OP L3823 and SEM L354 (unreached); A03's trigger blocks the change from every terminal origin (core/schema.sql L291-299), so the effect is limited to non-terminal rows outside the live set (PENDING, PENDING_FILL, UNKNOWN_IN_FLIGHT); pointers RQ-14 as corrected (AU2) and XF-03 (AU4) for each part's write | LC-01; RQ-14, XF-03 |
| A-014 P7-S118 point 14 | The tick sources differ for NaN, infinite and unknown-symbol ticks; two rounding implementations coexist | CONFIRMED: LC-12 | LC-12 |
| A-015 P7-S118 point 15 | No A11 exit path tests for a non-finite price | CONFIRMED: `git grep` (D-07) of `isfinite|isnan|isinf` finds nothing in OP, FEE, LIM, CO, PM or the nine A11 files; LC-13; pointer to XF-60 (AU4: SEM's flatten with an infinite LTP raises InvalidOperation outside the place try; adopted in AU4; shared facts, not a shared finding) (corrected at resolution: RESOLUTION 4, 8.5, 12 item 2) | LC-13 |
| A-016 P7-S118 point 16 | `smart_tgt.enabled`'s stated intent is not applied | CONFIRMED: SYS L642 and CL L1687 state the gate; OP's gate (OP L2204-2208) does not read the key and STM gets `enabled=True` (main.py L2979); pointer to SB-01 (AU3; CONFIRMED) and FP-10 (AU1; CONFIRMED), counted there | SB-01, FP-10 |
| A-017 P7-S118 point 17 | Status sets written as literals differ between A11 modules (unreached modules) | CONFIRMED: LC-14 (with the reached OP part and the unreached BEM, SBM, SEM parts labelled) | LC-14 |
| A-018 P7-S118 point 18 | A broker action precedes its local record on every A11 placement | NARROWED: confirmed on the four OP routes (first placement, TGT retry, exit retry, emergency exit); on the GTT route the adoption prepass binds a broker GTT with no row (CGM L159-253), as CG L143-144 states (MATCH part) | LC-03 |

#### 11.2.2 UNKNOWN items allocated to AU7 (slice section D) and the part-level H34 list

Both legacy machines are terminated and no runtime evidence is in scope (plan REV1 section 5.1): every item below stays
UNKNOWN / NOT ESTABLISHED. The static side checked is listed; where the static code itself shows a defect, the separate
ISSUE record is named (its runtime part kept UNKNOWN).

| Item | Static side checked (970aabf) | Result | Separate static record(s) |
|---|---|---|---|
| D-U-01 A11-U-01 | Committed switches and values (FACT about the file): `structure_exit_enabled: false` (SYS L634), `shadow_tracker.enabled: false` (SYS L504), `smart_tgt.enabled: true` (SYS L642), `tgt_retry.enabled: true` (SYS L487), `delivery_enabled: true` (SYS L155); every A11 key's reader and committed value in section 2.6.1 | UNKNOWN / NOT ESTABLISHED (production configuration) | LC-18, LC-20, LC-21 (MATCH, static); SB-01 |
| D-U-02 A11-U-02 | Which paths are reachable at the committed values (section 2.6, row "STUDY 9.1"); three committed DELIVERY strategies (positional_momentum_long.yaml L10-12 and two others, lead AU4); STM's recovery reads `smart_tgt_state` at start (STM L173) | UNKNOWN / NOT ESTABLISHED (occurrence of any DELIVERY entry, LTP-validation error, exit retry, emergency exit or hard kill; rows at any start) | LC-16, LC-04 |
| D-U-03 A11-U-03 | The guards and windows between paths (no shared per-trade lock; EXITING written after the order and read by no A11 path, OP L3823, L3960); TRM's first backoff against A12's adoption (TRM L244-246; SS L1647-1652) | UNKNOWN / NOT ESTABLISHED (interleavings) | LC-02, LC-10 |
| D-U-04 A11-U-04 | What deduplicates repeated events: the close compare-and-swaps (OM L661, SS L2433, SS L1818); no idempotency key read before any A11 broker call (lead P7-S035) | UNKNOWN / NOT ESTABLISHED (republished events; the broker's handling of repeated or crossing actions) | LC-24 (MATCH); LC-02 |
| D-U-05 A11-U-05 | The A12 handoff points as A11 meets them (section 2.6.5, A12 row): CHECK9's guard, the adoption flag, CHECK4, CHECK1 | UNKNOWN / NOT ESTABLISHED (which handoffs occurred) | LC-09, LC-10, LC-11 |
| D-U-06 A11-U-06 | The sources each A11 decision reads and the divergent writers (LC-15); a placement before its record (LC-03); the post-restart ENTRY fill with no fill-map entry (LC-05) | UNKNOWN / NOT ESTABLISHED (disagreement for any trade) | LC-15, LC-03, LC-05 |
| D-U-07 A11-U-07 | The synchronous A11 work on the order monitor's poll thread (exit-fill close, first placement with its broker calls; section 2.6.2) and the limiter's wait and abort (broker/rate_limiter.py L236-244); R-16 A10 AL-10 stays UNKNOWN (added side, section 2.3) | UNKNOWN / NOT ESTABLISHED (durations) | none (no defect shown by the code alone); LC-07 for the abort route |
| D-U-08 A11-U-08 | Start-up and shutdown order (section 2.6.3); what a stop leaves (LC-03, LC-05, LC-06; RQ-27 for the exit-retry queue); the shutdown window's entry fill (LC-07) | UNKNOWN / NOT ESTABLISHED (whether a start-up stopped part-way, what a stop left, an entry fill in the window) | LC-03, LC-04, LC-05, LC-06, LC-07 |
| D-U-09 A11-U-09 | Each escaping path's final handler (section 2.6.4); CGM's payload reads before its try (GT-25); handlers write log records only (LC-08) | UNKNOWN / NOT ESTABLISHED (occurrence; other payload shapes; whether logs were watched) | LC-08, LC-07; GT-25 |
| D-U-10 A11-U-10 | No `isfinite`, `isnan` or `isinf` in the A11 paths; positivity tests treat NaN and +inf oppositely; tick getters differ | UNKNOWN / NOT ESTABLISHED (whether such a value reached an A11 path) | LC-12, LC-13 |
| D-U-11 A11-U-11 | The trigger and CHECK constraints as committed in core/schema.sql (L152-160, L291-299, L343-346) and their effect on A11 writes | UNKNOWN / NOT ESTABLISHED (whether the production database carried them) | LC-19 (MATCH, static), LC-01 |
| D-U-14 A11-U-14 | The adapter methods A11 calls exist on the passed adapter (LC-22); the A11 code does not read the broker's answer after `place_order` beyond the returned id (lead P1-S079; LC-03); part records for each answer: RQ-23 (None id cancel), RQ-20 (MARKET without the band), GT-09 (empty answers as data), XF-13 (modify at 0.0); L1-039 and L1-041 stay UNKNOWN (GT-29, GT-30) | UNKNOWN / NOT ESTABLISHED (the broker's and the SDK's answers) | none new (the parts' records stand) |
| D-U-17 A11-U-17 | The orders table's only key is `order_id` (core/schema.sql L315-316) with plain indexes on `trade_id`, `status` and `leg` (L370-377): no constraint limits a trade to one ENTRY or one accepted SL row; R-07 stays UNKNOWN (A10's) | UNKNOWN / NOT ESTABLISHED (row multiplicity at run time) | none (the parts' P3 and P4 items stand: AU3 and AU4 records) |
| D-U-18 A11-U-18 | No test, script run or legacy runtime claim is used as evidence in this part; the legacy texts cited are HISTORICAL; L1-032 stays UNKNOWN (GT-28, AU5) | UNKNOWN / NOT ESTABLISHED | none |

Part-level H34 list (STUDY section 17 map; slice section D note):

| H34 statement | Static side | Result |
|---|---|---|
| P7-S116 (1) to (11) | Each item is the D-U row of the same number above (A11-U-01 to A11-U-11), with the static side checked there | UNKNOWN / NOT ESTABLISHED, each kept |
| P7-S117 | The parts' own H34 lists stand as their records (P1-S158; P2-S206 and P2-S207; P3-S115 to P3-S118; P4-S185; P5-S117; P6-S137); nothing in AU7 turns any of them into a FACT | FACT about the lists (carried); their items stay UNKNOWN / NOT ESTABLISHED in the parts |

#### 11.2.3 Inherited items and records (slice section B), Open Issues Register entries (slice section C) and added sides

Original topic, ID, owner, classification, status and treatment are quoted unchanged from EV-HO
(evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md; the line of each entry given); "…" marks EV-HO's own truncation. No
record or entry of another topic is changed, reclassified, answered or closed.

Inherited items (slice section B, 29 lines):

| Item | Original record (quoted unchanged from EV-HO) | A11's side | Record(s) |
|---|---|---|---|
| B-002 L1-002 | EV-HO L219: "A01 C14 — The stop-signal handlers are set only after 7 to 12 threads have started; no failed start runs the shutdown routine." Owner: "A01 (A03 for the close semantics; A17 for the unit)." Classification: "ISSUE; FACT, INTERPRETATION". Status: "AGREED"; Treatment: "Group B (AGREED, 06-Nov-2026)" | The late A11 start-up steps run after the worker threads: the feed (main.py L3947), the monitor (L3960) and the reconciler (L3961) start before STM (L3976) and TRM (L3977); `_install_signal_handlers()` runs at L3958 under a comment saying "install signal handlers BEFORE starting threads" (L3956-3957) after `candle_store.start()` (L3922) and `live_feed.connect()` (L3947). A raise in STM's recovery leaves TRM unstarted and runs no `_shutdown` | LC-04; section 2.6.3 |
| B-003 L1-003 | EV-HO L232: "A01 C15 — The late start-up steps are unguarded; a failure there leaves the workers and the webhook server running." Owner: "A01 for the orchestration; which calls can raise is for A12, A04, A05, A06, A07, A11 and A15." Classification: "ISSUE; FACT, INTERPRETATION". Status: "AGREED"; Treatment: "Group B (AGREED, 06-Nov-2026)" | A11 calls that can raise late: STM `start()` (unguarded store read and casts, STM L173, L186-190); TRM `start()` only starts its daemon thread (TRM L102-112); SEM is not built at the committed values (main.py L3807) | LC-04; SB-13 |
| B-012 L1-012 | EV-HO L355: "A02 K-12 — Consumer-side floors and fallbacks replace values that the loader accepts". Owner: "A02 (keys; the missing loader bounds are part L's, STUDY 13.2 item 7); A06 (receiver, throttle); A11 (smart TGT); A12 (MIS)." Classification: "ISSUE; INTERPRETATION". Status: "AGREED"; Treatment: "Batch T5 group G3 (AGREED, 09-Nov-2026)" | A11's floors, casts and fallbacks (TRM L78-81, STM L107, SEM L125-134, CG L74-76, SR L109, OP L1746-1750) leave every committed value unchanged; the unvalidated cases stay in SB-40 and XF-15 | LC-20; SB-40, XF-15; section 2.6.1 |
| B-013 L1-013 | EV-HO L368: "A02 K-21 — The `_pct` suffix means a fraction in some keys and a percentage in others". Owner: "A02 (key names); the consumers' owners for unit handling (A08, A11, A10, A12, A18, A04)." Classification: "ISSUE; FACT". Status: "AGREED"; Treatment: "Batch T5 group G3 (AGREED, 09-Nov-2026)" | Fractions at every reached A11 consumer; percentages only at unreached SEM and BEM; committed magnitudes agree with each consumer's unit | LC-21; section 2.6.1 |
| B-054 L1-054 | EV-HO L922: "A04 CG-12 — Tick rounding exists twice (the slippage module's helpers and `orders/price_math.round_to_tick`), the 0.05 fallback is resolved by seven separate tick functions and held…". Owner: "A04 (the slippage module's helpers and the adapter's `_resolve_tick`); A09 (`orders/price_math.py`); A10 and A11 (the callers' own tick functions and the literal 0.05); A12 (…". Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED"; Treatment: "A04 treatment group TG27 (AGREED, 13-Nov-2026)" | A11's tick getters (OP L4026-4034, CG L229-234, STM L740-748) and STM's import of A04's Decimal helpers (STM L57) | LC-12 |
| B-063 L1-063 | EV-HO L1042: "A05 FB-01 — A list for the day can be stored in part with nothing to mark it: a row that fails to store is only logged, and rows the parser skips or a body cut after a complete line…". Owner: "A05 (the script); A03 (the transaction helper, U-24's storage side, interface only)." Classification: "ISSUE; FACT; INTERPRETATION; HISTORICAL". Status: "AGREED"; Treatment: "A05 treatment group TG16 (AGREED, 17-Nov-2026)" | No A11 decision reads the F&O ban list | LC-23 |
| B-064 L1-064 | EV-HO L1055: "A05 FB-02 — A second successful run on the same date replaces the rows it lists and deletes none, so the stored list can be the union of two lists; a fail-closed sentinel written by…". Owner: "A05 (the script); A03 (the table and key, interface only)." Classification: "ISSUE; FACT; INTERPRETATION; HISTORICAL". Status: "AGREED"; Treatment: "A05 treatment group TG16 (AGREED, 17-Nov-2026)" | As B-063 | LC-23 |
| B-065 L1-065 | EV-HO L1068: "A05 FB-07 — UNKNOWN, with a MATCH part: the parser handles the documented format and rejects the documented bad bodies; what it does with forms outside that format (a leading byte-o…". Owner: "A05." Classification: "UNKNOWN / NOT ESTABLISHED; FACT; INTERPRETATION; HISTORICAL". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)"; Treatment: "OPEN" | As B-063; the record stays UNKNOWN / NOT ESTABLISHED (A11 has no reader, so nothing in A11 changes it) | LC-23 |
| B-066 L1-066 | EV-HO L1081: "A05 FB-14 — Readers of the list; equity trading unaffected (D6; A03 H-17's A05 side)". Owner: "A05; A03 (H-17 unchanged); A07, A11 (any future gating)". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)"; Treatment: "n/a (MATCH)" | As B-063: no A11 gating exists | LC-23 |
| B-067 L1-067 | EV-HO L1094: "A05 XC-04 — Symbol text, `NSE:<symbol>` quote keys and the 0.05 tick fallback are each handled separately at several sites; no shared helper normalises a symbol or builds a key". Owner: "A05 (the cache, the refresh, the daily script, the ban-list parser and the alias tool); A04 (the adapter's keys); A06 (the webhook); A09 (`DEFAULT_TICK`); A10, A11, A12, A13 and A19 (their own keys, literals and fallbacks)." Classification: "ISSUE; FACT; INTERPRETATION; HISTORICAL". Status: "AGREED"; Treatment: "A05 treatment group TG17 (AGREED, 17-Nov-2026)" | A11's own keys (SR L159 and OP L4051, L4054 build `f"NSE:{symbol}"`; the other A11 quote reads pass the bare symbol) and the 0.05 literal and fallbacks (STM L746-748; PM L27) | LC-12 |
| B-085 L1-085 | EV-HO L1331: "A09 PD-14 — Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` returns NaN or infinity past its `<= 0` reject, against the M-4 comment's "inva…". Owner: "A09 (the functions); A06 (the receiver and the routing; WA-07 unchanged); A07 (screening, interface); part PS (the sizer's handling, cited); A10, A11 and A12 (the exit callers; handoff)." Classification: "ISSUE (latent), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) no A09-side function refuses a non-finite price, and several ret…". Status: "OPEN QUESTION"; Treatment: "A09 batch 2, group PD-E, T3: treatment OPEN (Open Issues Register A09-41)" | The A11 exit callers test positivity only; NaN and +inf are treated oppositely; +inf escapes on the emergency exit and is refused by the close ceiling on the exit-fill path | LC-13 |
| B-110 R-01 | EV-HO L1690: "A02 T-07 [record L1058; AFR L260] ISSUE; FACT; INTERPRETATION \| AGREED". "The `*_pct` unit convention differs inside the schema". Owner text: "A02 (schema and files); consumers A06, A10, A11." | As B-013 | LC-21 |
| B-112 R-03 | EV-HO L1712: "A03 H-09 [record L840; AFR L391] ISSUE; FACT; INTERPRETATION \| AGREED". "The terminal-state trigger covers status UPDATEs only, while its comment claims every writer". Owner text: "A03; A10, A11, A12 (the transitions)." | Every A11 write of `trades.status` is an UPDATE within the trigger's scope; no A11 file inserts or deletes a trades row | LC-19; LC-01 |
| B-114 R-05 | EV-HO L1734: "A03 R-01 [record L2406; AFR L461] ISSUE; FACT; INTERPRETATION; HISTORICAL \| AGREED". "OrderManager is documented as the owner of all `trades` and `orders` INSERT and UPDATE SQL, while six other runtime modules issue their own, one of t…". Owner text: "A10 (OrderManager and the order placer); A11, A12, A13 (their raw writers); A03 (storage)." | A11's raw writers (lead P7-S111, re-proved for the reached one): OP L3823 (A10's file, A11 row; reached) and, unreached, SEM L352-356, L397-402, L483-499 and SBM L257-283; the reached A11 status writes otherwise go through store methods (OM L661, SS L2433) | LC-01 (the raw EXITING writes); LC-19; LC-14 |
| B-115 R-06 | EV-HO L1745: "A03 R-09 [record L2518; AFR L469] ISSUE; FACT; INTERPRETATION \| AGREED". "Order and trade status sets are copied as literals in the runtime raw SQL and differ between sites". Owner text: "A12, A11, A13, A10 (the sets); A03 (the stored vocabulary)." | A11's literal sets (OP L435-437, L3835-3840; BEM L409; SEM L75-76, L372, L609; SBM L147, L153, L266) | LC-14 |
| B-117 R-08 | EV-HO L1770: "A04 CL-17 [record L732; AFR L712] ISSUE; FACT; INTERPRETATION; HISTORICAL \| AGREED". "No broker-adapter interface: the design's abstract `BrokerBase` was never built, and the callers are bound to the Zerodha adapter". Owner text: "A04 (the adapter contract); the consumers' owners for their annotations and branches (A10, A11, A12, A13; A01 for `main.py`)." | The A11 constructors take the adapter untyped and their comments name the Zerodha adapter; every method A11 calls exists on the one adapter main.py passes | LC-22 |
| B-120 R-11 | EV-HO L1812: "A04 RD-07 [record L2698; AFR L798] ISSUE; FACT; INTERPRETATION; HISTORICAL \| AGREED". "`get_open_orders` keeps `OPEN` and `TRIGGER PENDING` only, while its own docstring and its callers use it as the list of orders that still exist". Owner text: "A04 (part RD, the filter); A11, A12 and part MO for the callers' decisions (boundary)." | Searched in every form: no A11 code calls `get_open_orders` (the only A11-file hits are store methods and a payload key) | LC-17 |
| B-121 R-12 | EV-HO L1823: "A04 MO-25 [record L4099; AFR L858] ISSUE; FACT; INTERPRETATION; HISTORICAL \| AGREED". "Status vocabularies and sets across files: three vocabularies, four "broker open" sets with three memberships, differing terminal and "still open" se…". Owner text: "A04 (the monitor's, the state machine's and the adapter's sets; the mapping); A10, A11, A12, A13, A20 (their sets, boundary); A03 (the stored vocabulary)." | As B-115; CGM compares broker GTT statuses in lower case (lead P7-S111: CGM L185, L326, L500-501) | LC-14 |
| B-123 R-14 | EV-HO L1845: "A05 IN-09 [record L1928; AFR L1024] UNKNOWN / NOT ESTABLISHED \| UNKNOWN / NOT ESTABLISHED (no treatment)". "UNKNOWN: whether one rule was intended for a symbol missing from the cache; the consumers handle a miss in five different ways and the cache raises n…". Owner text: "A05 (the contract); the consumers' owners (A04, A06, A08, A09, A10, A11)." | Stays UNKNOWN / NOT ESTABLISHED (no A11 evidence establishes the intended rule). Static side: an unknown symbol gives the tick 0.05 at every A11 getter, logged differently (LC-12); the exit retry's dead "not in cache" branch is AU2's (RQ-07; L2-01 A05 IN-07) | LC-12; RQ-07 |
| B-126 R-17 | EV-HO L1887: "A01 S-28 [table L521; not in AFR] MATCH (AUDIT table; not in AFR)". "7 Construction". Owner text: "A01 (call site); A05, A11" | A11 objects built in "Market data and exits" (main.py L2927-L2994): ST L2946, STM L2973 | LC-18 |
| B-127 R-18 | EV-HO L1898: "A01 S-29 [table L522; not in AFR] MATCH (AUDIT table; not in AFR)". "7 Construction". Owner text: "A01 (call site); A04, A10, A11, A12" | A11 objects built in "The order stack" (main.py L2996-L3155): CG L3027, OP L3061, SR L3095, CGM L3109, TRM L3144 | LC-18 |
| B-129 R-20 | EV-HO L1920: "A02 K-47 [table L2314; not in AFR] MATCH (AUDIT table; not in AFR)". "`capital` (L196; 13)". Owner text: "A09, A10, A11, A13" | A11 reads three `capital` keys: `sl_limit_offset_pct`, `gtt_sl_limit_offset_pct`, `emergency_exit_buffer_pct` (section 2.6.1 rows 1 to 3; main.py L3021, L3029-3030, L3084) | LC-20, LC-21; FP-25, GT-34, GT-48, RQ-41 |
| B-135 R-26 | EV-HO L1986: "A03 H-28 [table L1056; not in AFR] MATCH (AUDIT table; not in AFR)". "`trades.status` and the terminal trigger". Owner text: "A03; A10, A11, A12" | As B-112 | LC-19 |
| B-144 R-35 | EV-HO L2085: "A03 R-25 [table L2631; not in AFR] MATCH (AUDIT table; not in AFR)". "Trigger-abort handling at the raw `trades` status writers". Owner text: "A10, A11, A12, A13" | OP L3826-3829 and SEM L358-362 catch the abort and log; the predicated A11 closes never meet it | LC-19 (and LC-01's MATCH part) |
| B-145 R-36 | EV-HO L2096: "A03 R-42 [table L2648; not in AFR] MATCH (AUDIT table; not in AFR)". "Runtime reads (trades, orders, ledger, kill state, shadow, slippage, GTT, EOD pre-alert)". Owner text: "A06, A09, A10, A11, A12, A13" | A11's runtime reads (lead P7-S054, P7-S111): store methods, and raw SELECTs by key on reached paths at CGM L558-559 and SR L266, L275, L292 (unreached: BEM, SBM, SEM, ST); each covered on its own path: GT-16 (AU5: the GTT close's unguarded trade read, CGM L558-559) and SH-20 (AU6: the recorder's two enrichment reads, SR L263-284); the sources each decision reads are consolidated in LC-15 | LC-15; GT-16, SH-20 |
| B-148 R-39 | EV-HO L2132: "A04 CS-18 [table L3184; not in AFR] MATCH (AUDIT table; not in AFR)". "A11's call sites (smart target, CNC GTT placer and monitor, structure exit, slippage recorder)". Owner text: "A11" | As B-117: the adapter methods A11 calls (STM, CG, CGM, SR, SEM, BEM, SBM) | LC-22 |
| B-163 R-54 | EV-HO L2315: "A10 AX-10 [table L2101; not in AFR] MATCH (AUDIT table; not in AFR)". "Restart recovery, entry side (STUDY 8.2), beyond A10-AP-24 and A10-AP-27". Owner text: "MATCH: the rebuild does what its docstring states, in the stated order. Counted elsewhere: the dropped post-restart entry events and the PENDING_FILL / UNKNOWN_IN_FLIGHT trades no start-up query reads (A10-AP-27, part A…" | A10's rebuild stays A10's MATCH (FH-37 cited only). The A11 receiving side of a post-restart ENTRY fill (the dropped event that A10-AP-27 counts on A10's side) is LC-05 | LC-05; FH-37 (section 2.5) |
| B-166 M2 A05 CA-10 | EV-HO L2353: "A05 CA-10 ("A11 managers stopped early", main.py L1739, L1753)" (pointer; EV-HO: "pointer to P7-S085, P7-S086, P7-S027") | The code touches the subject: SEM stop L1739 (None at the committed values), STM stop L1753, TRM L1758, before the monitor (L1774) and the feed (L1788) | pointer to LC-06 (D-42 (2) form) |
| B-169 M2 A09 PD-03 | EV-HO L2380: "A09 PD-03 (round_to_tick callers in three A11 files)" (pointer; EV-HO: "pointer to P7-S098") | The code touches the subject: `round_to_tick` called in BEM, SEM and CG (lead P7-S115 check: BEM L280, SEM L529, CG L115-116), beside STM's import of A04's helpers (STM L57) | pointer to LC-12 (D-42 (2) form) |

Items for which AU7 is an added side (manifest "also: AU7"; disposition in AU4):

| Item | Original record (EV-HO) | AU7's A11-side facts | Record(s) |
|---|---|---|---|
| B-028 L1-028 (disposition in AU4) | EV-HO L569: "A03 R-02 — Raw `trades` status writes without a from-state predicate: the trigger stops only terminal origins, by design, so edges outside the documented transition map remain poss…" | The cross-part view of the raw EXITING writes against A13's conditional write and A03's trigger | LC-01; LC-19 |
| B-125 R-16 (disposition in AU4) | EV-HO L1873: "A10 AL-10 [record L1800; AFR L1888] UNKNOWN / NOT ESTABLISHED. (AUDIT line 1808) \| UNKNOWN / NOT ESTABLISHED (no treatment)" | Stays UNKNOWN / NOT ESTABLISHED: the synchronous A11 work on the order monitor's poll thread is listed in section 2.6.2; its duration is A11-U-07 (section 2.2) | section 2.6.2; D-U-07 |

Open Issues Register entries (slice section C, 29 lines). Topic, ID and wording are the OIR heading at the line given
(checked against the OIR at 5537631); owner field and status are quoted from EV-HO section 6 ("…" EV-HO's truncation).
Nothing is answered, re-asked, closed or re-owned; A11's side only.

| Entry | OIR entry (quoted unchanged) | A11's side | Record or pointer |
|---|---|---|---|
| C-01 A03-03 | OIR L766 "A03-03 — H-05 (STUDY question 8, the GTT part): "At most one ACTIVE GTT row per open trade"". Owner field: "Rama answers; Claude records. Topic: A11 (the GTT flows, and whether the fresh-placement path can create a second ACTIVE row); A03 (the DDL)." Status: "History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (10-Nov-2026: …" | The fresh-placement path and adoption against one ACTIVE row per trade, answered statically by AU5 | pointer to GT-27 (AU5; L1-016 UNKNOWN) and GT-06, GT-22 |
| C-02 A03-17 | OIR L976 "A03-17 — H-06, H-07, H-08, H-10 (STUDY question 8): Status values listed only in schema comments". Owner field: "Rama answers; Claude records. AUDIT Owner fields: H-06: A12 (writer and meaning); A15 (dashboard mapping); A03 (comment and no CHECK); H-07: A12; A03 (comment, no CHECK); part Q (replacement); H-08: …". Status: "History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (10-Nov-2026: …" | A11's literal status sets and the stored vocabulary; the EXITING comment names only the kill switch | LC-14; XF-35 (AU4, as corrected) |
| C-03 A03-22 | OIR L1051 "A03-22 — P-01 (STUDY question 9, part 2): The completion record when the first write failed". Owner field: "… A11 (`Shad…" (EV-HO truncation). Status: "History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (10-Nov-2026: …" | The OIR owner field names "A11 (`ShadowTracker`)" (OIR L1060): the tracker learns of EOD from the event and, after a restart, from the log row; AU6 gives its side as MATCH under B-019 L1-019 (A03 P-01) and read this entry (AU6 section 1.3) | pointer to SH-34, SH-31 (AU6) |
| C-04 A03-30 | OIR L1171 "A03-30 — R-02 (STUDY question 15, part 1(b)): Trade status writes that do not check the current status". Owner field: "Rama answers; Claude records. AUDIT Owner fields: R-02: A10, A11, A12 (the writers); A03 (the trigger's storage scope; part H owns its DDL)." Status: "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: …" | A11's raw EXITING writes (OP L3823; SEM L354 unreached) | LC-01; RQ-14, XF-03 |
| C-05 A03-31 | OIR L1186 "A03-31 — R-03 (STUDY question 15, part 1(c)): Order CANCELLED writes that do not protect a filled order". Owner field: "Rama answers; Claude records. AUDIT Owner fields: R-03: A12 (EOD); A11 (structure exit); A03 (no trigger or guard on `orders.status`)." Status: "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: …" | SEM's local CANCELLED write (SEM L396-402, no predicate; unreached), recorded by AU4, which read the entry (Rama's answer OPEN) | pointer to XF-04 (AU4) and AU4 section 1.3 |
| C-06 A03-33 | OIR L1216 "A03-33 — P-17, P-19, P-16, P-24, P-36 (STUDY question 16(b), (c) and (d)): The executed, settled and open trade sets". Owner field: "Rama answers; Claude records. AUDIT Owner fields: P-17: A03; A09; P-19: A03; A09; P-16: A03; A09; P-24: A03; A09; P-36: A03; A10, A11." Status: "History: OPEN QUESTION for (b), for (c) and for (d) (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: …" | P-36's A11 side: the TGT retry's candidate and SL reads (cited only by AU2) | pointer to RQ-34 (AU2, MATCH) and RQ-15 |
| C-07 A03-34 | OIR L1231 "A03-34 — P-06, R-09, P-36 (STUDY question 16(e)): Which order statuses count as finished, and which as still open". Owner field: "Rama answers; Claude records. AUDIT Owner fields: P-06: A03 (the SQL sets); A12 (EOD and MIS cancel flows); A04 and A10 (order monitor and placer, the stored vocabulary); R-09: A12, A11, A13, A10 (th…". Status: "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: …" | A11's finished and still-open sets | LC-14; RQ-15 |
| C-08 A03-36 | OIR L1261 "A03-36 — H-16, Q-22 (STUDY question 17(a)): The unused daily symbol statistics table". Owner field: "… Q-22: A03; A07 (screener), A11 (innings), A12 (reconciliation reade…". Status: "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: …" | Q-22's A11 side is the innings readers (OIR owner field: "A11 (innings)"); H-16's table is not on an A11 path in the STUDY; the AU6 check read the entry (its section 1.3) | pointer to SH-28 (AU6), MATCH on the A11 side (result changed at check: AU6 check A, SH-28; RESOLUTION 2.4; A03 Q-22 and A03-37 stay as A03 records them) (added at check: AU7 check B, C-08; RESOLUTION 2.4) |
| C-09 A03-37 | OIR L1276 "A03-37 — Q-22, P-21 (STUDY question 17(b)): The other store methods that nothing calls". Owner field: "Rama answers; Claude records. AUDIT Owner fields: Q-22: A03; A07 (screener), A11 (innings), A12 (reconciliation readers), A16 (heartbeat reader); P-21: A03." Status: "History: OPEN QUESTION for (a) and for (b) (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: …" | The innings readers with no caller (lead SH-28, which the AU6 check gives MATCH on the A11 side); A03 Q-22 and A03-37 stay as A03 records them | pointer to SH-28 (AU6) |
| C-10 A03-38 | OIR L1291 "A03-38 — Q-04 (STUDY question 18): Slippage-recording failures that leave no trace". Owner field: "Rama answers; Claude records. AUDIT Owner fields: Q-04: A03 (the store method); A11 (the recorder's use of the result)." Status: "History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: …" | The recorder's silent failure routes | pointer to SH-16 (AU6); LC-08 (log-only handlers) |
| C-11 A04-17 | OIR L1787 "A04-17 — OA-16, OA-15 related (STUDY question 12): The protected-MARKET band: MIS auto-square-off only, or every MARKET order". Owner field: "Rama answers; Claude records. Topic: A04 (the chokepoint's default; the call); A10, A11, A12, A13 (each caller's order type and fallback); A17 (the installed packages)." Status: "History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: …" | The emergency exit's MARKET fallback passes no market protection | pointer to RQ-20 (AU2) |
| C-12 A04-19 | OIR L1817 "A04-19 — RD-07 (STUDY question 15): Non-final broker statuses and the open-order list". Owner field: "Rama answers; Claude records. Topic: A04 (part RD, the filter); A11, A12 and part MO for the callers' decisions." Status: "History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: …" | No A11 caller of the open-order list | LC-17 |
| C-13 A04-20 | OIR L1832 "A04-20 — RD-05, RD-06 (STUDY question 16): A broker response of an unexpected shape". Owner field: "Rama answers; Claude records. Topic: A04 (part RD); A01, A09, A11, A12, A13 and part PR for the consumers' decisions." Status: "History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: …" | A11's consumers of broker answers: empty answers used as data and payload shapes that raise (CGM); quotes and fills with non-finite values | pointer to GT-09, GT-25 (AU5); LC-13 |
| C-14 A04-26 | OIR L1922 "A04-26 — OA-22 (STUDY question 34): Trailing a cover order's stop through the smart target manager in Live". Owner field: "Rama answers; Claude records. Topic: A04 (the methods); A10 (cover-order activation; question 28); A11 (the trail)." Status: "History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: …" | STM's trail through `modify_order` (regular variety); STM receives no new trade at the committed wiring | pointer to SB-11 and SB-02 (AU3; SB-02 as corrected by the AU3 check) |
| C-15 A05-02 | OIR L2179 "A05-02 — IN-09, part a (STUDY question 26): One rule for a symbol missing from the instrument cache". Owner field: "Rama answers; Claude records. Topic: A05 (the cache contract); the consumers' owners (A04, A06, A08, A09, A10, A11)." Status: "History: OPEN QUESTION (Rama answered OPEN on 15-Nov-2026). Treatment: AGREED in part (15-Nov-2026: …" | A11's handling of a missing symbol at its tick getters | LC-12; RQ-07 |
| C-16 A05-12 | OIR L2329 "A05-12 — LF-12 (STUDY question 4, part a): LTP mode only". Owner field: "… A11 (the shadow tracker's use of `bid` and `a…". Status: "History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: …" | The shadow tracker's bid and ask reads (dormant) | pointer to SH-09 (AU6) |
| C-17 A05-13 | OIR L2344 "A05-13 — LF-12 (STUDY question 4, part b): Which time a tick belongs to". Owner field: "… A11 (the shadow tracker's use of `bid` and `a…". Status: "History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: …" | As C-16: the A11 side named in the owner field is the shadow tracker's use of the tick (dormant); the AU6 check read the entry (its section 1.3) | pointer to SH-09 (AU6) |
| C-18 A05-14 | OIR L2359 "A05-14 — LF-12, CA-01 (STUDY question 4, part c): Where live tick volume was meant to come from". Owner field: "… A11 (the shadow tracker's use of `bid` and `a…". Status: "History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: …" | STM's volume-dependent trail (switched off, SYS L645) | pointer to SB-20 (AU3) for the volume-dependent trail and to SH-09 (AU6) for the shadow tracker's use of `bid` and `ask` (the OIR owner field names two A11 sides: "A11 (the shadow tracker's use of `bid` and `ask`)" (LF-12) and "A11 (the volume-dependent trail, switched off)" (CA-01)) (corrected at check: AU7 check B, C-18; AU7 check G point 2; RESOLUTION 6 (AU7)) Draft wording: «pointer to SB-20 (AU3)» |
| C-19 A05-20 | OIR L2449 "A05-20 — CA-01 (STUDY question 9): A live candle's volume". Owner field: "Rama answers; Claude records. Topic: CA-01: A05 (the store and the dispatcher's value); A01 (the dispatcher in `main.py`); A11 (the volume-dependent trail, switched off); A18 (PB-01's choice)." Status: "History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: …" | As C-18 | pointer to SB-20 (AU3) |
| C-20 A05-21 | OIR L2464 "A05-21 — CA-05 (STUDY question 10, limits part): How long synthetic candles continue". Owner field: "Rama answers; Claude records. Topic: CA-05: A05 (the store); A11 (the consumers' treatment of synthetic candles); A01 (the process's daily run length)." Status: "History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: …" | The candle consumers in A11 (STM for recovered rows; SEM unreached) | pointer to SB-07 (AU3: the reconnect recompute includes synthetic candles; entry read in AU3 section 1.3) and XF-16 (AU4: synthetic candles drive SEM's trail) |
| C-21 A05-22 | OIR L2479 "A05-22 — CA-11 (STUDY question 11, gap-filling part): The minutes lost during a reconnect". Owner field: "Rama answers; Claude records. Topic: CA-11: A05 (the store); A11 (the smart target's recompute); A01 (the reconnect lambda)." Status: "History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: …" | STM's reconnect recompute | pointer to SB-07 (AU3) |
| C-22 A05-55 | OIR L2944 "A05-55 — XC-06 (STUDY question 39, part a): The shadow engine in the Live system". Owner field: "Rama answers; Claude records. Topic: XC-06: A09 (the shadow engine); A11 (the breach monitor and the breakeven manager); A01 (the dispatcher's wiring); A15 (the registry); A05 (the feed and the candl…". Status: "History: OPEN QUESTION (Rama answered OPEN on 17-Nov-2026). Treatment: AGREED in part (17-Nov-2026: …" | BEM and SBM are never constructed (LC-18) | pointer to SB-03, SB-04 (AU3; SB-04 as corrected by the AU3 check) |
| C-23 A06-08 | OIR L3120 "A06-08 — STUDY section 17, point 1: The A06-to-A07 hand-over line". Owner field: "Rama decides; Claude records. Topic: A06 and A07 (the boundary). …". Status: "Decision: AGREED (20-Nov-2026, D-38: reading (b); Rama had answered OPEN on 19-Nov-2026). New-system input: AGREED in part (19-Nov-2026: …" | No A11 code is on the A06-to-A07 line: A11 receives a trade only through A10's fill handling (boundary map row A06, section 2.6.5) | none needed (no A11 side found) |
| C-24 A08-22 | OIR L4617 "A08-22 — RT-02, A08-Q-18: whether the strong close meant at least 60 % of the way up or anywhere in the upper 60 %". Owner field: "Rama answers; Claude records. Topic: A08 (`sr_detector/retest_confirm.py`); A11's reuse at the interface only." Status: "History: OPEN QUESTION (Rama answered OPEN / not established, on 30-Nov-2026). Not a V2 design decision." | SEM's import of `_strong_close` (SEM L70) with `break_strong_close_frac` 0.6 (SYS L638); unreached | pointer to XF-44 (AU4: the break decision, its disposition of B-077 L1-077 A08 RT-02; lead EV-HO: EV-P4 P4-S030) |
| C-25 A08-31 | OIR L4752 "A08-31 — XW-18 and FC-11, A08-Q-25 (FC-R1 merged): the structure exit on its own, and positions open at a restart". Owner field: "Rama answers; Claude records. Topic: A08 (part XW's question, with part FC's FC-R1); A11's structure exit at the interface only." Status: "History: OPEN QUESTION (Rama answered OPEN / not established, on 30-Nov-2026, both parts). Not a V2 design decision." | SEM on its own and at a restart (unreached); AU4 read the entry (AU4 section 1.3, IS-014) | pointer to XF-17 (AU4: an open trade with no zone set after a restart is passed over without a log line) |
| C-b1 A09-10 | the slice's words (manifest section C): "(false match; not an A11 handoff)"; EV-HO L2598-2600 reads "FALSE MATCH: "A11" is the item label of ChatGPT's guide ... Not an A11 handoff." (corrected at check: AU7 check B, C-b1; RESOLUTION 6 (AU7)) Draft wording: «EV-HO: "(false match; not an A11 handoff)"» | reference only | reference only |
| C-b2 A10-34 | the slice's words (manifest section C): "(reference only)"; EV-HO L2601-2603 ends "Reference only (AL-03 is not on A10's A11 row)" (corrected at check: AU7 check B, C-b2; RESOLUTION 6 (AU7)) Draft wording: «EV-HO: "(reference only)"» | reference only | reference only |
| C-b3 A10-37 | the slice's words (manifest section C): "(reference only)"; EV-HO L2604-2605 "Reference only." (corrected at check: AU7 check B, C-b3; RESOLUTION 6 (AU7)) Draft wording: «EV-HO: "(reference only)"» | reference only | reference only |
| C-b4 A10-40 | the slice's words (manifest section C): "(reference only)"; EV-HO L2606-2607 "Reference only." (corrected at check: AU7 check B, C-b4; RESOLUTION 6 (AU7)) Draft wording: «EV-HO: "(reference only)"» | reference only | reference only |

#### 11.2.4 Function coverage (slice section E)

None allocated (slice section E is empty). The functions met on the cross-part paths are audited in the parts' 2.4
tables; AU7 cites them by file:line in its records.

#### 11.2.5 FH coverage (slice section F)

| Row | Branches | Outcome | Citing record(s) |
|---|---|---|---|
| FH-37 | A10's fill-map rehydration, OP `rehydrate_fill_map` (OP L773-839; called at main.py L3955 after the order monitor's rehydration at L3952); the one fact relied on: it rebuilds SL, TGT and EOD legs only (OP L819-820) from rows selected by status (core/state_store.py L1074-1075) | cited only (D-49, D-52 D1); A10's side is not re-audited | LC-05 (an ENTRY leg is watched again by the monitor but not put back in the fill map); LC-03 (a broker order with no row cannot be rebuilt); LC-16 (a rehydrated exit leg carries the stored `order_protocol`, OP L830, so a DELIVERY trade's LIMIT_TRIPLE leg is costed as MIS) |

#### 11.2.6 STUDY coverage (slice sections G and H) and the consolidated tables

| Item | Subject | Records | Notes |
|---|---|---|---|
| STUDY 9.1 | Inputs and reachability at the committed configuration | LC-18 (MATCH); every LC record states its paths' reachability | Re-proved: built unconditionally ST, STM (`enabled=True`), CG, OP, SR (in a try), CGM, TRM (main.py L2946, L2973, L3027, L3061, L3095, L3109, L3144); SEM only if `structure_exit_enabled` (main.py L3807; SYS L634 false); BEM and SBM constructed nowhere. Reached at the committed values: OP's first placement, exit fill, OCO cancel, TGT retry (TRM `enabled: true`, SYS L487), exit retry (after an LTP-validation error), emergency exit (after a placement failure); CG and CGM for DELIVERY (`delivery_enabled: true`, SYS L155; `force_intraday_only: false`, SYS L142; three committed DELIVERY strategies); SR (subscribed). Constructed but holding no new trade: STM (its gate is CO_PLUS_TGT only, OP L2204-2208, and new CO_PLUS_TGT trades do not reach it, lead P7-S004; recovered rows only); ST (built; `enabled: false`, SYS L504). Not reached: SEM, BEM, SBM. The parts' section 1 findings are the map (AU1 to AU6) |
| STUDY 9.2 | States and transitions (A3, A4) | LC-01, LC-14, LC-19, LC-24; LC-05, LC-10, LC-11; part records XF-03, XF-22, XF-50, XF-58 (AU4), RQ-04, RQ-14 (AU2), GT-22 (AU5), SH-03 (AU6), SB-14, SB-15 (AU3) | trades.status writers on A11 paths: OM `close_trade` L640-672 (predicate L661), SS `mark_trade_closed_gtt` L2423-2437 (predicate L2433), OP L3823 and SEM L354 (no predicate); other topics' writers of the same rows: KS L1521-1545 (A13; predicate), SS L1794-1822 (A12 CHECK1; predicate L1818), SS L1510-1532 (A12 revert), eod (A12) (lead P7-S009 to P7-S011); terminal-state trigger core/schema.sql L291-299 (as consumed); flags SS L1639-1699; in-memory maps: OP fill map (L647), exit-retry queue (L651), CG cache (L85), CGM pre-open queue (lead P7-S039), STM tracked set (STM L123). Q7 sub-question 1: section 1.4 |
| STUDY 9.3 | Races, duplicate actions and sequencing (D16, E18) | LC-02, LC-03, LC-09, LC-10, LC-11; SB-08, SB-30, RQ-24, GT-05, GT-06, GT-22, GT-27, SH-03, SH-04, XF-29, XF-30, XF-56 | Each pair's shared state, guards and threads: LC-02 and section 2.6.2; A12's reconciler where it acts on an A11 trade: pointers in section 2.6.5 |
| STUDY 9.4 | Idempotency (E20) | LC-24 (MATCH), LC-02; FP-21, FP-22 (AU1); RQ-24 (AU2); SH-16, SH-24 (AU6) | Deduplicated: the closes (compare-and-swaps), the first placement per ENTRY (fill-map pop), one GTT per trade in a process (CG cache). Not deduplicated: the TGT retry against the exit retry, the emergency exit, SR's rows (lead P7-S034, P7-S040); no A11 broker call carries a checked idempotency key (lead P7-S035) |
| STUDY 9.5 | The consolidated handoff to A12 (G27) | LC-09, LC-10, LC-11, LC-05; section 2.6.5 (A12 row) | Every point where A12 acts on A11 state is listed in 2.6.5; A12's logic is cited by call site only |
| STUDY 9.6 | Sources of truth and divergent updates (G28) | LC-15, LC-16; GT-17 (closure_source on GTT closes) | Q7 sub-question 2: section 1.4 |
| STUDY 9.7 | Precision, tick sources, quote keys and non-finite values (C11; L1-054, L1-067, L1-085) | LC-12, LC-13 | B-054, B-067, B-085 in section 2.3 |
| STUDY section 10 | Configuration consumed (H29), consolidated | LC-20, LC-21 (MATCH); SB-01, FP-10; section 2.6.1 | Each part audited its own keys (AU1 FP-10, FP-25; AU2 RQ-32, RQ-41; AU3 SB-01, SB-19, SB-24, SB-40; AU4 XF-07, XF-15, XF-47, XF-53, XF-57; AU5 GT-33, GT-34, GT-48; AU6 SH-38, SH-39); AU7 adds the per-key view (2.6.1) |
| STUDY section 11 | Locks, threads, callbacks, schedulers and event ordering (H30), consolidated | LC-02, LC-07; section 2.6.2 | SH-57 (AU6; proposed at the AU6 check and adopted as a record, ISSUE, latent): the facts are recorded in 2.6.2 row 2 without a result of AU7's own (corrected at resolution: RESOLUTION 4 (SH-57), 5.3) Draft wording: «Proposed SH-57 (AU6 check; unresolved): the facts are recorded in 2.6.2 row 2 without a result» |
| STUDY section 12 | Restart, recovery, start-up and shutdown order (H31; L1-002, L1-003), consolidated | LC-03, LC-04, LC-05, LC-06, LC-07; section 2.6.3 | B-002 and B-003 in section 2.3 |
| STUDY section 13 | Errors: escaping exceptions and their final handlers (H32), consolidated | LC-07, LC-08, LC-13; section 2.6.4 | Each part audited its own routes (XF-18, RQ-09, RQ-11, RQ-18, RQ-29, GT-25, SH-16, FP-01, FP-02) |
| STUDY section 14 | The boundary map (H33), consolidated | section 2.6.5; LC-09 to LC-11 (A12), LC-07 (A01, A04, A13), LC-17, LC-22 (A04), LC-18 (A01), LC-23 (A05) | Owners from the Master System Investigation Index (index lines in 2.6.5) |
| P7-S001..P7-S133 (and P7-M01, P7-M02) | The 135 statements of the P7 evidence file | as cited per record | All 135 statements read across this writer's four runs (Draft-wording blocks of the evidence file skipped; its Check and Resolution lines read as needed): sections 0 to 3, 5.2, 9 and 14.2 in the second run; sections 7, 12 and 13.1 in the third; sections 4, 5, 6, 8, 9, 10, 11, 12, 13.2, 14.1 and 15 in the fourth (section 1.1). Statements without a source or wrong at the baseline: section 11 (none found wrong in the statements relied on; the one-line differences are O-03) |
| EV-HO | All of EV-HO (the 29 B entries of this slice, the two added sides, the 25 L4 entries and the four reference-only entries read entry by entry; the other entries by heading); EV-INV for the paths and rows cited | section 2.3 | No EV-HO entry is changed; FH-37's row in EV-INV is cited in 2.5 |
| P7-S129, P7-S130, P7-S132 | OPEN FOR RAMA, preserved | section 10 (AU7's LC-03, LC-07, LC-11 and the parts' pointers) | Not answered, not relabelled; no owner topic chosen; A11 neither broadened nor narrowed |
| P7-S131 | Answered (STUDY 19.2), carried unchanged | none | Carried unchanged |
| P7-S119 to P7-S128 | Allocation notes (STUDY 19.3), carried unchanged | none (no AU7 record depends on them) | Carried unchanged, with P4-S191, P4-S193 and P5-S121 (F-17); AU2's SQ-1 and SQ-2 stay the allocation notes P7-S119 and P7-S120 (AU2 check) |

##### 11.2.6 (1) Configuration per key (STUDY section 10; H29; Q8) (draft heading number 2.6.1, written "2.6 (1)" at assembly because the renumbered four-part number reads as an IPv4 address to the identifier scan of the backup; text references to "2.6.1" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)

A02 keeps every definition. "Committed" is FACT about config/system_config.yaml (SYS) at 970aabf; every production value
is UNKNOWN / NOT ESTABLISHED (A11-U-01). CL is core/config_loader.py. Rows re-proved at 970aabf where a line is given;
the table carries no result (the results are in the records named).

| # | Key | A11 read site(s) | Loader default / validation | Consumer floor, cast or fallback | Committed (SYS) | Effective at the committed value | Records | Stale or contradictory intent sources |
|---|---|---|---|---|---|---|---|---|
| 1 | capital.sl_limit_offset_pct | main.py L3021 (LIM), L3030 (CG `_gtt_tgt_off`), SEM via main.py L3829-3830 (unreached) | 0.005 (CL L346); 0 <= v < 0.10 (lead P7-S064: CL L357-363) | CG `float()` (CG L75); SEM `float()` (SEM L125) | 0.005 (L204) | yes (fraction; SEM row no) | FP-25, GT-34, XF-47; LC-20, LC-21 | none found |
| 2 | capital.gtt_sl_limit_offset_pct | main.py L3029 (CG `_gtt_sl_off`) | 0.03 (CL L350) | `float()` (CG L74) | 0.03 (L205) | yes (DELIVERY) | GT-48 | none found |
| 3 | capital.emergency_exit_buffer_pct | main.py L3084 -> OP L624 | 0.01 (CL L351) | OP parameter default 0.01 (lead P7-S064: OP L593) | 0.01 (L206) | yes | RQ-41; XF-07 (SEM's literal instead; L1-011 is AU2's and AU4's) | none found |
| 4 | delivery_enabled | main.py L3031 -> CG L76 (stored, never read in CG) | False (lead P7-S064: CL L2037) | `bool()` (CG L76) | true (L155) | not read by A11 | GT-33 (MATCH with a recorded conflict) | main.py L3024-3026 says CG is "Inert until a DELIVERY intent flows (gated by delivery_enabled + force_intraday_only)" while CG never reads the flag; main.py L3104-3106 itself calls a Phase-2 "delivery_enabled=false / no activation" note stale (NI-12); CG's own texts are stale against SYS L155 `delivery_enabled: true`: CG L111-112 "any call before the flip is an alarm (delivery_enabled=false today)" and CG L71-72 "dormant tripwire until the 4-Aug flip" (IS-016; AU5 cites them as IS-016 under GT-33) (added at check: AU7 check B, STUDY section 10 (2); RESOLUTION 6 (AU7)) |
| 5 | tgt_retry.enabled | main.py L3153 -> TRM L81 | lead P7-S064: True (CL L1937) | `bool()` (TRM L81) | true (L487) | yes | RQ-32; LC-20 | none found |
| 6 | tgt_retry.poll_interval_sec | main.py L3150 -> TRM L78 | 30; >= 1 (lead P7-S064) | `max(1, int(v))` (TRM L78) | 30 (L488) | yes | RQ-32; LC-20 | none found |
| 7 | tgt_retry.max_attempts | main.py L3151 -> TRM L79 | 5; >= 1 (lead P7-S064) | `max(1, int(v))` (TRM L79) | 5 (L489) | yes | RQ-32; LC-20 | none found |
| 8 | tgt_retry.backoff_base_sec | main.py L3152 -> TRM L80 | 30; >= 1 (lead P7-S064) | `max(1, int(v))` (TRM L80); `base * 2**count` (TRM L246) | 30 (L490) | yes | RQ-32; LC-10, LC-20 | SYS L490's "nth retry waits base*2**(n-1)" agrees with `2**count` when the first retry has count 0; the adoption's reset to 0 (SS L1647-1652) makes every adoption's first wait 30 s (LC-10) |
| 9 | smart_tgt.enabled | OP L1746-1750 (alert text only); STM gets the literal `enabled=True` (main.py L2979) | required (CL L1687) | getattr fallback False (OP L1749) | true (L642) | gates nothing | SB-01, FP-10 | CL L1687 "master switch; if False, OrderPlacer skips register_trade" and SYS L642 "if false, OrderPlacer skips SmartTgt wiring": not applied (OP L2204-2208) |
| 10 | smart_tgt.trigger_pct, step_pct | OP's registration arguments (lead P7-S064: OP L2230-2231) | required; 0 < v < 1 (CL L1697-1700 message) | `float()` (lead P7-S064: STM L274-275); `step_pct <= 0` returns no trail | 0.005, 0.003 (L643-644) | no new trade (recovered rows only) | SB-40; LC-21 | none found |
| 11 | smart_tgt.volume_dependent_trails | main.py -> STM (lead P7-S064: main.py L2986, STM L110) | required (CL L1690) | STM default False | false (L645) | constructed; no trade | SB-20 | STM's comments on candle volume (SB-20) |
| 12 | smart_tgt.max_modify_failures | main.py -> STM L107 | 3 (CL L1691), no validator | `max(1, v)` (STM L107) | 3 (L646) | constructed; no trade | SB-40; LC-20 | none found |
| 13 | structure_exit.structure_exit_enabled | main.py L3426-3427 (`getattr(..., False)`); SEM L127-129 | False (CL L1588) | `bool(getattr(..., False))` | false (L634) | SEM not built | XF-15 and AU4's SEM records; LC-18 | SYS L634, main.py L3806 and CL L1585 state a single SL owner and that `trailing_sl_enabled` must not be co-enabled (SEM L35 likewise); core/config_auditor.py's co-enablement finding is `Severity.BLOCK` (L231-237, BLOCK at L232), and main.py L3436-3443 enforces it: when `structure_exit_enabled is True` and an enabled strategy has `trailing_sl_enabled` true, `_main_locked` logs CRITICAL "q4c_structure_exit_trailing_sl_contradiction", closes the store and returns 3 before SEM is built (comment main.py L3428-3435, IS-498), as SB-30 records; not reached at the committed values (SYS L634 false); both managers unreached (corrected at check: AU7 check B, STUDY section 10 (1); AU7 check C, missed item 2; AU7 check D, IS-498, correction 6; RESOLUTION 6 (AU7)) Draft wording: «core/config_auditor.py L217-237 warns on co-enablement (no other code enforces it; both managers unreached)» |
| 14 | structure_exit.sl_buffer_pct, break_buffer_pct | SEM L131-132 | 0.2, 0.0 (CL L1589-1590), no validator | `float(getattr(..., fallback))` | 0.2, 0.0 (L635-636) | no (SEM unbuilt) | XF-15; LC-21 | SYS L635 "match Phase A" names no unit while SEM divides by 100 (lead P7-S067); XF-15 records the untied duplicate |
| 15 | structure_exit.require_strong_close, break_strong_close_frac, min_zone_confidence | SEM L130, L133-134 | True; 0.6; "HIGH" (CL L1591-1592 and lead P7-S064) | `bool()`, `float()`, `str().upper()` with fallbacks | true, 0.6, HIGH (L637-639) | no | XF-44; AU4's SEM records | none found |
| 16 | shadow_tracker.enabled, max_innings, alert_per_inning | main.py -> ST (lead P7-S064: main.py L2945, L2954-2956) | required; 1 <= max_innings <= 5 (lead P7-S064) | ST defaults used by no non-test caller | false, 3, true (L504-506) | ST built and dormant | SH-38, SH-01 | SYS L504 "false = all handlers no-ops"; AU6's A-168 disposition records the tracker reading the EOD log whatever `enabled` says (NARROWED there) |
| 17 | slippage_bands | main.py -> SR (`list(price_bands or [])`, SR L109) | six labels, no validator (lead P7-S064) | `[]` when None | six labels (lead P7-S064: L712-718) | yes (labels) | SH-39, SH-44 | none found |
| 18 | product_map.zerodha | ProductResolver (lead P7-S064: main.py L2349) at OP L3964 and the TGT retry and exit retry | as loaded | resolver raises for an empty code (lead P7-S064) | MIS, CNC, CO, "" (lead P7-S064: L157-162) | yes | XF-53, RQ-25; LC-16 | OP L421-424 and L2326-2327 derive the exit product from the protocol, not from this map (LC-16) |
| 19 | order_reconciler.poll_interval_sec (A12's reader; drives CGM) | ORC (lead P7-S064: ORC L663; CGM every 60 cycles, ORC L335) | required | none in A11 | 15 (L469) | yes | GT-40; section 2.6.2 row 7 | none found |
| 20 | order_reconciler.stuck_exiting_timeout_minutes (A12's reader; ends an A11 EXITING) | ORC L1524 (`int(getattr(..., 30) or 30)`) | 30; >= 1 (lead P7-S064) | `or 30` | 30 (L474) | yes | LC-01 (EXITING), section 2.6.5 | SYS L474 comment: "resolve trades stuck in EXITING (HARD_KILL died mid-exit)": A11's emergency exit also writes EXITING (LC-01; XF-35) |
| 21 | strategy `tgt_risk_reward` (A07's field) | via the fill entry at the first placement and the exit retry; `trades.tgt_risk_reward_applied` on the TGT retry (lead P7-S064) | default 2.0, v > 0 | OP `rr_ratio` fallback 2.0 (lead P7-S064: OP L571) | 1.5 in 16 of 16 files (lead AU1 section 1.3) | yes | FP-10 part (iii), RQ-26; FH-36 cited only | none found |
| 22 | strategy `trailing_sl_*` | OP L2178 (BEM gate) | no validator | `float()` | set by no committed file (lead P7-S064) | no (BEM unbuilt) | SB-24, SB-03, FP-35 | see row 13 |
| 23 | strategy `smart_tgt_enabled`, `smart_tgt_trail_trigger_pct`, `smart_tgt_trail_step_pct` | no reader outside the schema (lead P7-S064) | schema only | n/a | 13 true, 3 false; 0.005, 0.003 | n/a | SB-19 | the `smart_tgt_state` comments name them as the source (SB-19) |
| 24 | values with no key (literals) | OP `rr_ratio` 2.0 (L571), `_EXIT_RETRY_TTL_SEC` 180.0 (L450), `MAX_RETRIES` 3 (L469); TRM `market_hours_guard`, crash thresholds (lead P7-S069: TRM L66-68); TRM's market window is the module constants `DEFAULT_MARKET_OPEN` 09:15 and `DEFAULT_MARKET_CLOSE` 15:30 (core/market_windows.py L25-26, used at TRM L287-288), not the configured `trading_hours` (SYS L27 onward) (added at check: AU7 check B, STUDY section 10 (3); RESOLUTION 6 (AU7)); STM `async_modify=True` (main.py L2982), executor 2 workers; CG `_MIN_TRIGGER_DISTANCE_PCT` 0.0025 (lead P7-S069: CG L33); PM `DEFAULT_TICK` 0.05 (PM L27), `EMERGENCY_EXIT_BUFFER_PCT` 0.01 (PM L124) used by SEM and SBM | none | n/a | n/a | as coded | LC-12 (tick literal), XF-07, SB-40, RQ-32, RQ-02 (TRM's market window) (added at check: AU7 check B, STUDY section 10 (3); RESOLUTION 6 (AU7)) | IS-377 (OP L444-449) explains the 180 s TTL by G5b and the reconciler's defence |

##### 11.2.6 (2) Threads, locks, callbacks and dispatch (STUDY section 11; H30) (draft heading number 2.6.2, written "2.6 (2)" at assembly for the same reason as 2.6 (1); text references to "2.6.2" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)

Re-proved at 970aabf (lines given; "lead" where a line is taken from the STUDY's P7 statements and not re-read). LF is
data/live_feed.py (A05's). Dispatch rule (EV, A03's file): `publish` first submits every asynchronous subscriber to its
own one-worker executor (EV L290-296, L317-319), then calls the synchronous subscribers on the publisher's thread in
registration order, each in a try that logs ERROR and collects the exception (EV L321-336), and raises
EventDispatchError to the publisher after all have run (EV L338-345). A11's subscriptions: OP to OrderFilled,
OrderPartiallyTerminated and OrderStatusChanged, synchronous (OP L693, L697, L700); ST to PositionClosed and
EodSquareoffComplete, synchronous (ST L194-195); SR to OrderFilled and PositionClosed, asynchronous (SR L113-114); OM
(A10's) to OrderStatusChanged, synchronous (OM L144), built before OP (main.py L3046-3050 against L3061), so OM's
handler runs first. No row below carries a result; the records named do.

| # | Thread or dispatch route (where created) | A11 work on it (reached at the committed values?) | Locks taken, and what they do and do not cover | Records |
|---|---|---|---|---|
| 1 | "order-monitor" (MON L508-511; A04's) | OrderFilled -> OP `_on_order_filled` (sync, OP L693): the first placement (GTT route included) and the exit-fill close with OCO cancel, capital release and the PositionClosed publication, whose synchronous subscriber ST runs on the same thread (ST L194); OM's OrderStatusChanged handler before OP's (reached) | OP `_fill_map_lock` around single dict operations (lead P7-S077); `_pending_exit_retry_lock` when a retry is queued (lead P7-S072 row 1); CG `_lock` around the cache read (CG L123-124) and the cache write (CG L140-141) only, with the broker call between them outside it (CG L134, L137). No lock spans a trade's whole exit; broker calls and limiter waits on this thread delay the next poll (durations UNKNOWN, A11-U-07, R-16 A10 AL-10) | LC-02, LC-03, LC-06, LC-07; XF-56, FP-21, FP-22, GT-06 |
| 2 | "live-feed-consumer" (LF L142-147; "live-feed-consumer-restarted", LF L648-653; A05's) | Every callback registered with `register_callback` (stored as weak references, LF L211-232) is called in turn on this one thread, each inside its own try that logs CRITICAL and continues (LF L594-618). Two A11-relevant callbacks: main.py's `_tick_dispatcher` (registered at construction, main.py L2971), which for each tick calls `candle_store.on_tick` then `shadow_tracker.on_tick` with no try of its own (main.py L2964-2969); and OP's `_on_ltp_tick_for_retry` (registered on the first queued exit retry behind the unlocked flag `_ltp_callback_registered`, OP L3407-3409), which collects due retries under `_pending_exit_retry_lock` and runs them outside it (OP L3441-3489), with the TGT-only call and an emergency exit on failure (lead P7-S072 row 2). So OP's exit-retry callback and ST's `on_tick` are called on the same consumer thread, in registration order within a batch (the dispatcher first) (exit retry reached when a retry is queued; ST built, `enabled: false`) | `_pending_exit_retry_lock` covers the queue only, not the retries' broker calls (OP L3441-3442 comment, L3488-3489); the registration flag is read and written outside any lock (OP L3407-3409); `_tick_dispatcher`'s weak reference stays alive while `_main_locked` (main.py L2193) runs to its wait | RQ-08, RQ-09, SH-10; LC-08; SH-57 (AU6; adopted as a record, ISSUE, latent; RESOLUTION 5.3 proves the same consumer thread): the facts only are recorded here (corrected at resolution: RESOLUTION 4 (SH-57), 5.3) Draft wording: «proposed SH-57 (AU6 check; unresolved): the facts only are recorded here» |
| 3 | KiteTicker callback thread (reconnect; LF L410-414) | The single reconnect callback (LF L246-248) is main.py's lambda calling `candle_store.mark_reconnect` then STM `on_reconnect` (main.py L2992-2994) (STM constructed; no new trade registered) | STM `_lock` (RLock, STM L123) | SB-07, SB-08 |
| 4 | "candle-store-timer" (data/candle_store.py L113-116; A05's) | STM `_on_candle_close`, registered at construction when `enabled` (STM L150-151) and again in `start()` (STM L170-171); SEM and BEM would run here (not built) | STM `_lock`, `_pending_lock` (STM L123, L142) | SB-08, SB-30 |
| 5 | "smart-tgt-modify" executor, two workers (STM L144-147) | STM's asynchronous modify (no new trade) | STM `_pending_lock` | SB-08 |
| 6 | "tgt-retry-manager" (TRM L109-110, daemon) | `run_once` -> OP `retry_tgt_for_trade` inside a try that logs ERROR (TRM L309-316) (reached: `tgt_retry.enabled: true`) | `_cycle_lock`, taken non-blocking by TRM alone (TRM L98, L262-267); it spans one TRM cycle and orders nothing against rows 1, 2 and 7 | LC-02, LC-10; RQ-24 |
| 7 | "order_reconciler_poll" (ORC L446-451, daemon; A12's) | Each cycle: `reconcile_once` (ORC L640 onward), which runs CGM's adoption prepass (ORC L691-707), then `_maybe_run_cnc_monitor` (ORC L669-689), which runs CGM `reconcile(in_hours=True)` on the first in-hours cycle and every 60th after (ORC L335, L683-687), with the GTT recreate through CG; A12's checks acting on A11 trades (section 2.6.5) (reached; `order_reconciler.poll_interval_sec` 15, SYS L469) | ORC's non-blocking `_lock` covers `reconcile_once` only (ORC L337, L640-642); CGM `_lock` (CGM L105) for the pre-open queue; CG `_lock` for the cache (row 1). Nothing orders this thread's actions on a trade against rows 1, 2 and 6 | LC-02, LC-09, LC-10, LC-11; GT-06, GT-22, GT-23, GT-25, GT-40 |
| 8 | "ev_OrderFilled" and "ev_PositionClosed" executors, one worker each (EV L290-296) | SR `_on_order_filled`, `_on_position_closed` (async, SR L113-114), submitted before the publisher's synchronous handlers run (EV L317-319 before L325) (reached) | none of A11's (A03's transaction only); the executors are shut down only by `EventBus.shutdown`, which nothing calls (SH-27) | LC-06; SH-26, SH-27 |
| 9 | main thread (start-up and shutdown) | Start-up: CG hydration (main.py L3039), the synchronous `reconcile_once` with the adoption prepass (main.py L3880), ORC `start()` with CGM's start pass (main.py L3961; ORC L428-442), STM `start()` (main.py L3976), TRM `start()` (main.py L3977); shutdown: `_shutdown` (main.py L1599) (section 2.6.3) | as each callee takes them | LC-04, LC-06, LC-07 |
| 10 | A12's EOD and MIS square-off threads; A13's flatten (pointers, lead P7-S072 row 10) | A12 and A13 actions on A11 rows and broker legs (section 2.6.5) | none of A11's | LC-01 (A13's conditional write), LC-02 |

##### 11.2.6 (3) Restart, recovery, start-up and shutdown order (STUDY section 12; H31; L1-002, L1-003) (draft heading number 2.6.3, written "2.6 (3)" at assembly for the same reason as 2.6 (1); text references to "2.6.3" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)

The orchestration is A01's (main.py; call sites only); the fill-map rehydration is A10's (FH-37, cited only). All steps
run on the main thread of `_main_locked` (main.py L2193). Lines re-proved at 970aabf unless marked "lead".

Start-up, the steps that touch A11, in order:

| # | main.py line | Step | A11 effect | Guard at the call site | Records |
|---|---|---|---|---|---|
| 1 | L2964-2971 | `_tick_dispatcher` registered with the feed (ST built before it, lead P7-S080 row 1) | ST `on_tick` on every batch once the feed runs | none | SH-10 |
| 2 | L2973-2994 | STM built; reconnect lambda | candle-close callback registered (STM L150-151); executor (STM L144-147) | none | SB-08 |
| 3 | L3027-3039 | CG built; `hydrate_from_store()` (L3039) | the one-GTT-per-trade cache rebuilt from ACTIVE `gtt_state` rows (comment L3037-3038 "Never blocks startup") | the method's own try (lead P7-S080 row 4) | GT-32 |
| 4 | L3046-3050, L3061 | OM, then OP built | bus subscriptions, OM's first (section 2.6.2) | none | LC-02 |
| 5 | L3093-3101, L3109, L3144 | SR (in a try), CGM, TRM built | none until started (CGM through ORC) | SR only (lead P7-S080 row 6) | LC-18 |
| 6 | L3807 | SEM block (flag false) | not built (SYS L634) | try (lead P7-S080 row 10) | LC-18 |
| 7 | L3866 | `eod.post_wire_init()` (A12's) | A12's restart fire may square off before the monitor runs (lead P7-S080 row 11; pointer) | none | section 2.6.5 |
| 8 | L3880 | `order_reconciler.reconcile_once()` (A12's), comment "DO NOT REORDER" (L3878) | CGM adoption prepass (ORC L691-707), recovery adopt with the TGT flag, A12's checks (pointer) | inside `reconcile_once` | LC-10, LC-11; GT-23 |
| 9 | L3891 | `sweep_stale_orders()` (A12's) | non-terminal rows of terminal trades swept (lead P7-S037) | try, ERROR (L3890-3893) | none (A12's step) |
| 10 | L3894-3899 | kill switch active: `store.close()` and `return 1` | no `_shutdown`: A12's threads started earlier (lead P7-S080 row 9) are not stopped by `_shutdown` (L1-002's subject) | n/a | B-002 |
| 11 | L3922, L3947 | `candle_store.start()`, `live_feed.connect()` | "candle-store-timer" and "live-feed-consumer" threads (data/candle_store.py L113-116; LF L142-147) | none | B-002 |
| 12 | L3952, L3955 | MON `rehydrate_from_store` (A04's); OP `rehydrate_fill_map` (A10's, FH-37) | the monitor watches every non-terminal row again (SS L1074-1075 select by status); OP puts back SL, TGT and EOD legs only (OP L819-820), with the stored protocol (OP L830) | none | LC-05, LC-16; FH-37 |
| 13 | L3958 | `_install_signal_handlers()` (L1570-1579) | from here SIGINT and SIGTERM set `_shutdown_event` (L1573); the comment says "install signal handlers BEFORE starting threads" (L3956-3957) while steps 1 to 11 have started threads (L1-002) | none | LC-04; B-002 |
| 14 | L3960, L3961 | MON `start()`; ORC `start()` | exit fills processed from here; ORC runs `_check_cnc_overnight_positions` (ORC L428), CGM `reconcile()` (ORC L435-439), a second `reconcile_once` (ORC L442), then its poll thread (ORC L446-451) | ORC L436-439 for CGM only | LC-04; GT-25 |
| 15 | L3976 | `smart_tgt.start()` | callback re-registered (STM L170-171); `smart_tgt_state` read and rows recovered (lead P7-S080 row 20) | none (L1-003) | LC-04; SB-13 |
| 16 | L3977 | `tgt_retry_manager.start()` | "tgt-retry-manager" thread (TRM L109-110) | none | LC-04 |
| 17 | L4249, L4252 | `_shutdown_event.wait()`; `_shutdown(...)` | the shutdown order below | n/a | LC-06 |

Shutdown (`_shutdown`, main.py L1599; every step in its own try that logs ERROR, lead P7-S085):

| # | main.py line | Step | A11 effect | Records |
|---|---|---|---|---|
| 1 | L1629 | `_shutdown_event.set()` first ("FIX-060", L1628) | the rate limiter aborts waiting acquisitions from here (broker/rate_limiter.py L236-244) | LC-07; FP-02, RQ-29 |
| 2 | L1643-1656 (lead) | A13's flatten drain | A13's exits on A11 trades may finish | LC-01 |
| 3 | L1739 | SEM `stop()` (None at the committed values) | none | LC-06 |
| 4 | L1753, L1758 | STM `stop()`, TRM `stop()` | no TGT retry from here; a TGT flag set later waits for the next process | LC-06 |
| 5 | L1762 | ORC `stop()` | no CGM pass, no G5b and no adoption from here | LC-06 |
| 6 | L1768, L1774 | MON `cancel_all_entry_orders()`, then `stop()` | until L1774 exit fills and first placements still run on "order-monitor" (OP's handlers are never unsubscribed) | LC-06, LC-07 |
| 7 | L1788, L1792 | feed `disconnect()`; candle store `stop()` | until L1788 the exit retry still runs on ticks | LC-06 |
| 8 | L1828 | `store.close()` | SR's queued tasks can still run after it (the bus's executors are never shut down) | LC-06; SH-26, SH-27 |

What a restart keeps, loses and re-verifies, per A11 item:

| Item at the stop | Durable form | What the next start does (start-up step) | Records |
|---|---|---|---|
| Open position with resting SL and TGT legs | trades OPEN; orders rows | rows back in the monitor and the fill map (step 12); A12's checks against the broker (step 8) | LC-15; XF-31 (AU4: a resting row marked CANCELLED while live is not rehydrated) |
| Protective or closing order accepted, row not yet written | none | no row and no fill-map entry: nothing on the A11 side finds it again; A12 sees it only through the broker's lists (pointer) | LC-03 |
| ENTRY leg still working | orders row (ENTRY) | watched again by the monitor (step 12) but not put back in OP's fill map (OP L819-820): its fill finds no entry at OP's dispatcher | LC-05; FP-16; FP-41's finding, counted once in LC-05 (FP-41 not adopted; ID retired) (corrected at resolution: RESOLUTION 4 (FP-41), 5.6) Draft wording: «proposed FP-41 (AU1 check; unresolved)» |
| GTT of a DELIVERY trade | `gtt_state` ACTIVE | cache rebuilt (step 3); adoption prepass (step 8); CGM's start pass (step 14) | GT-32, GT-23 |
| Queued exit retry | none (OP L650, memory) | lost; no TGT flag is set on this route | RQ-27 (depends on P7-S130) |
| Emergency exit in flight | trades EXITING; orders `EOD` row | the row returns to the fill map if not terminal (step 12); otherwise A12's stuck-EXITING check after 30 minutes (ORC L1524; pointer) | LC-01, LC-09 |
| TGT retry flag | trades `needs_tgt_retry` and count (SS L1639-1699, lead) | TRM resumes with the stored count (step 16) | LC-10 |
| CGM pre-open queue; warn-once sets | none (CGM L94, L100, L104) | lost; found again on the next in-hours pass | GT-19, GT-32 |
| STM registration | `smart_tgt_state` rows | recovered at step 15 (none written on the committed wiring) | SB-13; LC-04 |
| A trade closed before the capital release ran | trades CLOSED | no A11 code repeats the release (capital rehydration at start is A09's; pointer) | LC-24 |
| SR task queued but not run | none | lost | SH-27 |

##### 11.2.6 (4) Escaping exceptions and their final handlers (STUDY section 13; H32) (draft heading number 2.6.4, written "2.6 (4)" at assembly for the same reason as 2.6 (1); text references to "2.6.4" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)

Classes (core/exceptions.py, re-proved): TradingSystemError subclasses Exception (L30); BrokerError (L158),
OrderRejectedError (L166), SLUnplaceableError (L180), BrokerRateLimitError (L243) and BrokerRateLimit429Error (L261) are
BrokerErrors; RateLimitAbortedError (L284) and EventDispatchError (L393) are TradingSystemErrors and not BrokerErrors.
Every final handler below is an `except Exception` clause (so it catches each of these classes), except OP's
`except ValueError` for a double close (OP L2379-2385, lead P7-S090) and `__main__`, which catches TradingSystemError,
then Exception (main.py L4286-4293). The narrower A11-path handlers that decide a route: LIM's `except BrokerError`
around the SL leg (log and re-raise) and around the TGT leg (SL-only result) (lead P7-S090: LIM L392-408, L475-490),
so a non-BrokerError from the TGT leg (RateLimitAbortedError; the adapter's ValueError) escapes LIM with the SL live;
CGM's parse try (TypeError, ValueError, AttributeError; CGM L267-275) after unguarded reads (CGM L261-265). No final
handler sends a notifier message except where named; the log handlers write files and stdout only (LC-08).

| # | Raised at (reached at the committed values?) | Route | Final handler (thread) | What is lost on the way | Records |
|---|---|---|---|---|---|
| 1 | Exit-fill handler steps outside its tries: the leg-to-reason lookup, `get_trade` (OP L2314) and the casts (lead P7-S091 row 1) (reached for every exit-leg fill) | OP's synchronous OrderFilled handler; EV collects the error and raises EventDispatchError (EV L325-345); MON publishes outside a try (lead MON L999-1012) | MON's per-order except, "order_monitor.process_order_failed" (MON L623-630) ("order-monitor") | the fill-map entry (popped before, OP L2294-2296); the close, the OCO cancel, the release and PositionClosed; no redelivery | XF-18 (depends on P7-S132 SQ3), XF-32; LC-08 |
| 2 | Exit-fill guarded steps (cost, `close_trade`, OCO cancel, release, publication) (reached) | each step's own try | OP itself: a double close returns before the release (OP L2379-2385); any other close failure logs CRITICAL and returns (lead P7-S091 row 2) | on a close failure: the OCO cancel, the release and PositionClosed | LC-24, LC-08; XF-23 |
| 3 | OrderStatusChanged subscribers: OM's handler (A10's), OP's (A10's file, A11 exit-leg branch) (reached on every transition) | EV (L338-345) | MON `_safe_transition`'s except, "order_monitor.status_changed_publish_failed", ERROR (MON L1343-1349) ("order-monitor"; main during `cancel_all_entry_orders` at shutdown, lead P7-S091 row 3) | OM: that event's orders-row write; OP: the exit-leg pop and log only | XF-19; LC-08 |
| 4 | First protective placement: anything FEE, LIM or CG raises (reached for every entry fill) | OP `_place_limit_triple_exits`' `except Exception` (OP L2909) | OP itself: an LTP-validation error is queued for the exit retry (OP L2911-2919); every other exception logs CRITICAL, runs the emergency exit and fires the hard kill (OP L2921-2944) ("order-monitor"; main at shutdown) | the protective legs, which the emergency exit and A13's hard kill replace; where the TGT leg raises a non-BrokerError after the SL was accepted, the SL stays live with no orders row and no fill-map entry (lead P7-M01) | FP-01, FP-02 (depends on P7-S132 SQ2); LC-03, LC-07 |
| 5 | Emergency exit's price step before its tries (OP L3904) (reached only through row 4 or the exit retry's failure branches) | leaves `_emergency_market_exit`; from row 4 it leaves the except block before OP L2944 | the handler of the calling event: MON L623-630 or L1343-1349; from the exit retry, row 6's | the emergency exit and, on the row-4 route, the hard kill | RQ-18; LC-13 |
| 6 | Exit retry: store reads and the TGT-only call outside a try (lead RQ-09 as corrected: OP L3523, L3536, L3541; `resolve()` L3664); an SL-only LIM result on this route (lead P7-M02) (reached after an LTP-validation error) | `_retry_limit_triple_exits` from the feed callback (OP L3488-3489) | LF's per-callback except, CRITICAL (LF L605-618) ("live-feed-consumer"); for the SL-only result OP's persist except cancels the SL and fires the hard kill (RQ-11) | the entry retried and every later entry of the batch, each deleted from the queue before the loop (OP L3485, L3488-3489) | RQ-09, RQ-11, RQ-29 (depends on P7-S132 SQ2); LC-08 |
| 7 | CGM payload reads before the parse try (CGM L261-265) and `_handle_row` with no per-row try (lead GT-25 as corrected) (reached: CGM wired) | `adopt_orphan_gtts`, `reconcile` | ORC's excepts, each ERROR: L705-707 (prepass), L686-689 (in-hours), L436-439 (start) ("order_reconciler_poll"; main at start-up); both `reconcile()` call sites discard the returned list of action labels (ORC L437, L687), whose docstring says "for logging/tests" (CGM L109); a broker-gather deferral alerts WARNING inside CGM itself for `reconcile()` (CGM `_gather` L436-445; return at L122-125), but not for the adoption prepass, whose own broker read logs ERROR and returns `["adopt_deferred:broker_unavailable"]` with no alert (CGM L173-177); its result is also discarded at ORC L705 (corrected at check: AU7 check B.2, STUDY section 13 (1) (supersedes the main row's CONFIRMED); AU7 check H, H-5; RESOLUTION 6 (AU7)) Draft wording: «a broker-gather deferral alerts WARNING inside CGM itself (CGM L441-445)» | the rest of that pass | GT-25; GT-51 (AU5; adopted as a record) for the prepass's ERROR-only deferral and its discarded labels (corrected at resolution: RESOLUTION 4 (GT-51), 5.2) Draft wording: «proposed GT-51 (AU5 check; unresolved) for the prepass's discarded labels» |
| 8 | TRM cycle steps outside the per-trade try (TRM L309-320) (reached) | `run_once` | `_loop`'s except, `_record_cycle_failure` (TRM L129-138): ERROR, and past the threshold a throttled CRITICAL alert through TRM's notifier (lead P7-S093) ("tgt-retry-manager") | the later candidates of that cycle until the next interval | RQ-03 |
| 9 | SR handlers (reached) | EV asynchronous dispatch (EV L317-319) | `_run_async_handler`, ERROR (EV L354-365) ("ev_OrderFilled", "ev_PositionClosed") | that event's slippage row; no retry | SH-16; LC-08 |
| 10 | ST handlers (dormant) | synchronous PositionClosed and EodSquareoffComplete subscribers (ST L194-195) | each publisher's wrap (lead P7-S091 row 10: OP, CGM, A12's ORC and eod) | nothing at the committed values (ST disabled) | SH-05 |
| 11 | STM (recovered rows only) | candle callback; modify worker | the candle store's per-callback except; STM `_drain_modify`'s except (lead P7-S091 row 11) | that candle's evaluation; that modify | SB-16 |
| 12 | Start-up: `smart_tgt.start()`, `tgt_retry_manager.start()` (main.py L3976-3977) | `main()`'s try/finally (main.py L2187-2190) | `__main__` (main.py L4285-4293) (corrected at check: AU7 check B.2, STUDY section 13 (2); AU7 check F.11, O-03; RESOLUTION 6 (AU7)) Draft wording: «`__main__` (main.py L4286-4293)», CRITICAL and exit (main) | `_shutdown` is not run; TRM not started if STM raises | LC-04 |
| 13 | Shutdown steps | each step's own try (lead P7-S085) | `_shutdown` (main.py L1599) (main) | that step only | LC-06 |
| 14 | A12's reconcile cycle (pointer) | `reconcile_once` | ORC L652-654, ERROR (main at start-up; "order_reconciler_poll") | the rest of that cycle (A12's) | section 2.6.5 |

##### 11.2.6 (5) Boundary map and handoff contracts (STUDY section 14; H33; Q1's A10/A11 side; Q7 sub-question 4) (draft heading number 2.6.5, written "2.6 (5)" at assembly for the same reason as 2.6 (1); text references to "2.6.5" mean this table) (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)

Owners from the Master System Investigation Index (doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/
MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md at 5537631; "index Lnn" is its Paths line, re-read for each row). A11's
nine files are at index L147; A11 owns no script (index L282). "in": the other topic acts on A11; "out": A11 calls or
reads the other topic. Another topic's logic stays its own: the call, its arguments and the contract relied on are
recorded; nothing in that topic's records is changed. Inbound importers of the nine A11 modules: A01 (main.py), A10
(OP L247-248; FEE's CG branch) and A19's test script (lead P7-S107).

| Topic (index line) | Direction and crossing | A11-side evidence (970aabf) | Contract relied on | Records |
|---|---|---|---|---|
| A01 (L57) | in: construction, start, stop, the shutdown event; out: the event bus and the exception classes | construction (main.py L2946-3155, SEM L3807); starts L3976-3977; stops L1739, L1753, L1758; `_shutdown_event.set()` L1629; EV L290-345, L354-365; core/exceptions.py L30-L411 | the start-up and shutdown order of section 2.6.3; synchronous dispatch on the publisher's thread (section 2.6.2) | LC-04, LC-06, LC-07, LC-18 |
| A02 (L66) | out: configuration keys and the loader's validation | the readers of section 2.6.1 | the committed values (FACT about the file); production values UNKNOWN | LC-20, LC-21; section 2.6.1 |
| A03 (L75) | out: every durable A11 state through store methods and the reached raw writes (OP L3823; CGM L558-559 and SR reads); the terminal trigger as consumed (core/schema.sql L291-299) | sections 2.6.3 and LC-19 | the predicates and the trigger as written; A03's DDL unchanged | LC-01, LC-14, LC-19, LC-24 |
| A04 (L84) | out: broker orders, GTT actions and quotes through the adapter (ZA methods, LC-22); the tick resolver passed to CG (main.py L3034); the close-direction helper (OP L3886-3889); A04's Decimal helpers (STM L57); in: the order monitor's events (MON publishing; MON L623-630, L1343-1349 handlers) and the rate limiter's errors (broker/rate_limiter.py L236-244) | ZA L494-L1828 (LC-22) | the adapter's methods and their returns as used (A11 reads only the returned id after `place_order`); BrokerError classes as caught (section 2.6.4); the monitor's mapping is A04's | LC-07, LC-12, LC-17, LC-22; D-U-14 |
| A05 (L93) | in: tick callbacks (OP L3408; main.py L2964-2971) on "live-feed-consumer" and candle callbacks (STM L150-151); the reconnect lambda (main.py L2992-2994); out: instrument ticks | LF L594-618; section 2.6.2 rows 2 to 4 | per-callback isolation in LF (LF L605-618); the cache's tick for a known symbol | LC-12, LC-23; RQ-07, SH-10 |
| A06 (L102) | none direct: A11 receives a trade only through A10's fill handling; the signal processor starts after the A11 construction (main.py L3974) | main.py L3974 | none | none (C-23: no A11 side found) |
| A07 (L111) | none direct (entry gate main.py L3975) | main.py L3975 | none | none |
| A08 (L120) | out: SEM imports `_strong_close` (SEM L70) and reads zones (unreached) | SEM L70 | A08's function as imported (OIR A08-22, A08-31: pointers in section 2.3) | XF-44, XF-17 (AU4) |
| A09 (L129) | out: PM's price and rounding helpers; the fund manager's `release_used` (OP's exit fill; CGM L572-587); in: the SL and TGT prices A09 derives (FH-36, cited only) | PM L27, L124; OP L425-428, L2328-2338 | A09's formulas not re-audited (D-49); the release's arithmetic is A09's | LC-12, LC-13, LC-16; FH-36 cited only (with LC-16) |
| A10 (L138): the A10/A11 handoff (Q1, boundary side) | in and out: A10 ends at the filled entry; A11 receives it in OP's synchronous OrderFilled handler, which dispatches on the fill entry's leg (OP L1767-1786: an ENTRY leg goes to the first placement, any other leg to the exit-fill close; an id with no fill-map entry returns at OP L1778-1780). Entry-fill routes: (1) an ENTRY fill registered in the fill map (the first placement; FEE's GTT branch for intent DELIVERY, FEE L151-153); (2) OrderPartiallyTerminated (OP L697, lead P7-S072 row 1); (3) an ENTRY fill after a restart, whose ENTRY row is watched by the monitor but not rebuilt in the fill map (OP L819-820): returns at OP L1778-1780; (4) the declared CO_PLUS_TGT, which never reaches the receiving side at the committed wiring (FP-18) | `_FillEntry` carries `order_protocol` and `intent` (OP L479-535, `intent` default "" at L517); exit rows carry a literal protocol and no intent (FP-17); the exit-fill handler derives product and intent from the protocol (OP L2328-2338) while the emergency exit's row stores `resolve(fill_entry.intent)` (OP L3964) | protocol, product and intent: the protocol decides product and intent at exit (OP L421-424 comment, IS-004); the DELIVERY intent decides CNC on the GTT route (CGM L570-571, IS-400); the two disagree for a DELIVERY trade closed through an OP leg (LC-16) | LC-05, LC-16; FP-16, FP-17, FP-18, XF-53; FH-36, FH-37, FH-38 cited only (D-49, D-52 D1) |
| A12 (L156) | in: (1) ORC calls CGM: `reconcile()` at start (ORC L435-439) and in hours (ORC L683-689), each result discarded; the adoption prepass (ORC L833, L691-707); (2) the delivery exclusion by ACTIVE `gtt_state` rows (ORC L866); (3) CHECK1's CLOSED_MANUAL close of an A11 trade (ORC L888-889, L1231; SS L1818); (4) the stuck-EXITING check (ORC L955; timeout ORC L1524); (5) CHECK4's partial close (ORC L911-912, L2506); (6) G5b's recovery SL (ORC L1003); (7) the duplicate-exit check (ORC L1012); (8) CHECK9's missing exits and cascade guard (ORC L987; L2884-2892); (9) CHECK8 reads `smart_tgt_state` (ORC L1037); (10) the recovery adopt and TGT flag (ORC L845; L4436, L4461); (11) EOD square-off and (12) MIS auto-square-off cancelling A11 legs (lead P7-S044 rows 11, 12); (13) the stale-order sweep (main.py L3891); (14) closure classification of A11 closes (OM's mapping; CHECK1's own, lead P7-S044 row 14); also scripts/eod_cleanup.py deletes `smart_tgt_state` rows of trades not OPEN or PARTIAL (scripts/eod_cleanup.py L185) | the A11 state each point reads or writes (lead P7-S044) | A12's decisions are A12's (pointers); A11 relies on: the TGT flag reaching TRM (SS L1639-1699), G5b supplying the SL after an adoption (ORC L4458-4459, IS-389), CHECK9's guard recognising an emergency exit (IS-388), CHECK1 finishing trades whose exits A12 placed | LC-09, LC-10, LC-11 (SQ1 part depends on P7-S132), LC-01 (EXITING), LC-24; GT-23, GT-25, GT-40, XF-48, RQ-35; GT-51 (AU5; adopted as a record) (corrected at resolution: RESOLUTION 4 (GT-51), 5.2) Draft wording: «proposed GT-51 (AU5 check; unresolved)» |
| A13 (L165) | out: OP's hard kill (OP L3780) after the emergency exit (OP L2944); CGM's soft kill (CGM L720-728; wired main.py L3114); TRM's kill-switch check (TRM L273-276; wired main.py L3148); in: the flatten drain at shutdown (lead P7-S085) and A13's own conditional EXITING write | OP L2940-2944; CGM L720; TRM L273-276 | the kill switch's call and consequence are A13's | LC-01, LC-07; FP-06, FP-07, RQ-13, GT-24 |
| A14 (L174) | out: notifier sends (OP's exit alert OP L2406-2407; TRM's and CGM's alerts, CGM L742); the notifier is a TelegramNotifier (main.py L2628); no log line becomes an alert in-process | OP L2406; CGM L441-445, L742 | the notifier's delivery is A14's | LC-08 (O-02) |
| A15 (L183) | out: logging and effect telemetry; in: readers of A11 state (reports, the ops dashboard, the slippage and innings tables; lead P7-S106 row 14 as corrected) | core/logger.py (LC-08) | the readers are A15's | LC-08; SH-28 (AU6), C-08, C-09 |
| A16 (L192) | none found (A11 owns no script, index L282) | none | none | none |
| A17 (L201) | none found on these paths | none | none | none |
| A18 (L219) | none direct; its runners stop before STM at shutdown (lead P7-S085) | main.py L1739 onward | none | LC-06 |
| A19 (L228) | in: scripts/t2_cnc_gtt_realtest.py builds CG and calls `place_for_fill` (lead P7-S106 row 18; not used as evidence) | CG | none relied on | none |
| A20 (L210) | in: the preflight state check counts trades with `needs_tgt_retry = 1` (lead P7-S106 row 19) | TRM's flag (SS L1639-1699) | none relied on | LC-10 |

### 11.3 ISSUE and UNKNOWN records

STATUS: DONE (LC-01 to LC-16; ISSUE and UNKNOWN records; MATCH records follow in section 4)

Form: the common brief section 6. Every code fact below was re-proved by this writer at 970aabf (file:line given);
STUDY statements and part records are leads ("lead: <ID>"). A part record cited as covering a subject keeps its own
result and wording; an LC record adds only the cross-part view (two or more parts, or a part and another topic).
Reachability (STUDY 9.1, P7-S006, re-proved in section 2.6 row "STUDY 9.1"): "reached" means the code path can run in a
Live process at the committed values, never that it ran.

##### LC-01 — The two raw EXITING writes on A11 paths carry no from-state predicate, against the conditional write that the same fix family states as required in A13's flatten (ISSUE, with a MATCH part; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.2 (A4 trades.status transitions), 9.3 (races); P7-S118 point 13. The EXITING mark of the
  emergency exit (OP, AU2's path, reached) and of the structure exit (SEM, AU4's path, unreached: SYS L634
  `structure_exit_enabled: false`), against A13's kill-switch flatten write of the same state and A03's
  terminal-state trigger (as consumed).
- **Issue category (and categories examined):** consistency across components (primary); flow and state; intended
  against actual; failure handling; logic; weakness.
- **Intended behaviour and source:** IS-371 (KS L1526-1531, M-C8, HISTORICAL; L1532 continues "(every decision is re-derived ..."): (corrected at check: AU7 check A, LC-01 (3); AU7 check D, correction 2; RESOLUTION 6 (AU7)) Draft wording: «IS-371 (KS L1526-1532, M-C8, HISTORICAL):» "the write is CONDITIONAL on the
  trade still being live ... An unconditional write would clobber whatever the fill thread had already advanced the
  trade to (e.g. CLOSED) and resurrect a finished trade as EXITING. Conditioning on the live set makes the losing side
  of the race a clean no-op instead." IS-372 (OP L3818-3819): "mark a trade EXITING (best-effort) so a concurrent
  flatten path does not re-select and double-sell it." IS-373 (SEM L350): "Mark the trade EXITING (mirror
  kill_switch.py:956-963)." IS-373 is a STALE intent source: KS L954-964 at 970aabf is the KS9 persist-first docstring and a store transaction, not an EXITING write; the write it mirrors is now KS L1521-1557, and the conditional form there postdates the unconditional text SEM copied (added at check: AU7 check A, LC-01 (2); RESOLUTION 6 (AU7)). IS-012 (core/schema.sql L155-157): "EXITING — transitional state set by kill_switch
  hard_kill while a MARKET exit is in flight". OP cites FIX-190 Bug A (OP L3818, L3958) and KS cites FIX-190 (KS L1522), but SEM's docstring cites no fix (it says "mirror kill_switch.py:956-963", SEM L350), and the schema comment IS-012 cites "FIX-179 (v29)" (core/schema.sql L155); (corrected at check: AU7 check A, LC-01 (1); RESOLUTION 6 (AU7)) Draft wording: «All three EXITING writers cite one fix (FIX-190);» the conditional form
  is the later text (M-C8) and names the unconditional form as the fault it removes.
- **Actual code path (970aabf):** OP `_mark_trade_exiting` L3817-3829 (`UPDATE trades SET status = ?, updated_at = ?
  WHERE trade_id = ?`, L3823; `except Exception` logs WARNING "mark EXITING failed", L3826-3829), called at OP L3960
  after the emergency order is accepted (comment L3958-3959) and on the already-flat branch (lead: RQ-14 as corrected,
  OP L3894); SEM `_mark_exiting` L349-363 (same UPDATE, L354; ERROR and `return False`, L358-363). A13: KS
  `_mark_trade_exiting` L1521-1545 adds `AND status IN (...)` over `_FLATTEN_LIVE_TRADE_STATUSES = ("OPEN", "PARTIAL",
  "PENDING_FILL")` (KS L93, L1540-1541). A03: `trg_trades_terminal_status_guard` (core/schema.sql L291-299) raises
  ABORT on a status change from CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or REJECTED*.
- **Actual behaviour and effective value:** FACT: on a row already terminal the trigger aborts OP's and SEM's UPDATE
  and the row keeps its status; OP logs WARNING and goes on to persist and track the emergency order, SEM returns
  False. INTERPRETATION (SQLite trigger semantics): the trigger, not the A11 SQL, gives the A11 writes the protection
  that KS's predicate gives A13's write, so the "resurrect a finished trade" case of IS-371 cannot occur through
  OP L3823 or SEM L354; a non-terminal row that is not OPEN or PARTIAL (PENDING, PENDING_FILL, UNKNOWN_IN_FLIGHT) can
  still be moved to EXITING, which KS's predicate would allow only for PENDING_FILL. Committed values: SEM unreached;
  OP reached after a first-placement or exit-retry failure (P7-S006 row 9). Production values UNKNOWN / NOT
  ESTABLISHED.
- **Evidence and reasoning:** leads P7-S009, P7-S011, P7-S021 (CONFIRMED at P7 CHECK), RQ-14 (AU2, as corrected:
  the OP write and its two call sites), XF-03 (AU4: SEM's write, no re-read, no kill-switch read), XF-35 (AU4, as
  corrected: the schema comment names only the kill switch). Cross-part view added here: the three writers of one
  state in three modules apply two different rules, and the one that states the rule (IS-371) is A13's; the
  trigger (A03's) bounds the effect to non-terminal rows. MATCH part: the trigger's abort is caught on both A11 paths
  and logged (OP L3826-3829 WARNING; SEM L358-362 ERROR), so no exception leaves either mark.
- **Result and classification:** ISSUE (consistency across components; FACT for the SQL texts, INTERPRETATION for
  the trigger's effect), with a MATCH part (the caught abort). KNOWN DEFECT considered, not given: (a) holds (the
  mark is a mechanism for the concurrent-flatten case of IS-372); (b) fails (on a terminal row the trigger
  blocks the change for certain, and a non-terminal non-live row at the moment of the mark is not a certain outcome
  of any route); (c) holds for OP (the emergency exit is reached), fails for SEM (unreached); (d) fails for the
  terminal case (the trigger's outcome agrees with IS-371's aim).
- **Severity or impact:** latent for the non-terminal case (it needs a trade whose status is PENDING, PENDING_FILL or
  UNKNOWN_IN_FLIGHT when the emergency exit runs, which no route at the committed wiring is shown to produce); not
  minor (the write decides whether A12's stuck-EXITING check and A13's flatten select the trade).
- **Owner:** A11 (OP's and SEM's writes); A13 (KS's write, cited); A03 (the trigger, as consumed); A12 (the readers of
  EXITING, cited: ORC L1500-1551, per XF-09 as corrected).
- **Cross-reference:** P7-S118 point 13; RQ-14; XF-03; XF-35; L1-028 (A03 R-02; B-028, AU4 primary, AU7 added side:
  section 2.3); C-04 (A03-30); section 2.6.5 (A13 and A03 rows).
- **Depends on:** none.
- **Rama:** Rama's intent would be needed on whether the A11 EXITING marks were meant to carry the live-set condition
  that M-C8 states for the kill switch (question Q-01, section 8).

##### LC-02 — No per-trade lock or in-flight exit marker is shared by the A11 exit paths; the code permits duplicate broker actions within timing windows (ISSUE, with MATCH parts; runtime part UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.3 (D16, E18) and 9.4 (E20), consolidated: the exit-fill handler (AU4), the emergency
  exit, the TGT retry and the exit retry (AU2), the GTT placer and monitor (AU5), the smart target (AU3), against
  A13's flatten and A12's reconciler (pointers). Reached pairs: P7-S024 rows 1 to 9; unreached: rows 10 to 12 (SEM,
  STM for new trades, BEM, SBM).
- **Issue category (and categories examined):** weakness (primary); flow and state (sequencing); consistency across
  components; failure handling; intended against actual.
- **Intended behaviour and source:** IS-375 (OP L1771-1772): "Called from order_monitor's poll thread; must be
  thread-safe (OP8)." IS-376 (OP L3045-3046): "OP-AR1 (atomic registration): _fill_map insert FIRST, track()
  SECOND". IS-377 (OP L444-449, H-3): a stale exit-retry entry is dropped because "G5b (~15-30s recovery SL) + the
  reconciler duplicate-exit/CHECK defense have already protected the position". IS-371 (KS, A13's): "No lock is
  needed: broker truth stays authoritative". No source found states that two A11 exit paths must not act on one trade
  at once, or names a shared per-trade guard; intent for a cross-path guard is not established.
- **Actual code path (970aabf):** the locks are each module's own: OP `_fill_map_lock` L647 and
  `_pending_exit_retry_lock` L651; TRM `_cycle_lock` L98; CG `_lock` L85; CGM `_lock` L105 (STM L123, L142 per SB-08).
  The cross-path guards are the close compare-and-swap (OM `close_trade` predicate L661, ValueError mapped to
  "already closed" and `return` at OP L2379-2385), the GTT close compare-and-swap (lead: GT-16; SS L2433) and SQLite's
  write serialisation. The only cross-path marker is EXITING, which OP writes at L3823 and reads nowhere (git grep
  (D-07) of "EXITING" in OP: L3818, L3824, L3828, L3958, docstring, write, log and comment only). On the reached LIMIT_TRIPLE path (and for every non-CO trade) the OCO cancel skips every leg other than SL and TGT (OP L4524-4526) and terminal rows (L4527-4528); for a CO_PLUS_TGT trade OP L4520-4523 cancel the ENTRY row with variety 'co' even when COMPLETE, and the terminal-row skip (L4527-4528) applies only in the SL/TGT branch. (corrected at check: AU7 check A, LC-02; RESOLUTION 6 (AU7)) Draft wording: «The OCO cancel skips every leg other than SL and TGT (OP L4524-4526) and terminal rows (L4527-4528).»
- **Actual behaviour and effective value:** FACT: each path re-reads state at a point in time (P7-S023) and holds no
  lock from the read to its broker call; INTERPRETATION: the code permits a second TGT (TRM against the exit retry's
  TGT-only call; lead RQ-24), a second SL (exit retry against A12's G5b recovery SL), a second GTT (CG placement
  against the adoption prepass; lead GT-06), a closing order beside a filled leg (the emergency exit or a retry
  against an exit fill) and an EOD leg left live after an SL or TGT close (OP L4524-4526; lead XF-29, XF-30). Each
  rests on a timing window; whether any occurred is UNKNOWN / NOT ESTABLISHED (A11-U-03, A11-U-04). MATCH parts: the
  close and the capital release are single per trade across paths by the compare-and-swap (P7-S040), and the
  fill-map registration precedes tracking as IS-376 states (OP L3049-3050 before L3059).
- **Evidence and reasoning:** leads P7-S022 to P7-S032 (P7-S024 as corrected at P7 CHECK); part records covering
  each pair on its own side: SB-08 and SB-30 (AU3), RQ-24 (AU2), GT-06 as corrected and GT-05, GT-22, GT-27 (AU5; the
  AU5 check's F.1 correction adds the last three to the list handed to AU7), SH-03 and SH-04 (AU6), XF-29, XF-30,
  XF-56 (AU4). Cross-part view added here: no guard spans two modules, so every pair across parts rests only on the
  database compare-and-swaps, which protect the close and the GTT close but not a broker placement.
- **Result and classification:** ISSUE (weakness demonstrated by the code: duplicate broker actions are permitted;
  FACT for the absent guards, INTERPRETATION for the windows), with MATCH parts (close and release single by
  compare-and-swap; OP-AR1 order). Runtime part UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT considered, not given: (a)
  holds only for the compare-and-swaps (no mechanism exists for a duplicate placement, so for that case (a) fails);
  (b) fails (each outcome needs a timing window; not certain); (c) holds for rows 1 to 9 of P7-S024, fails for rows 10
  to 12 (unreached); (d) not assessed further given (a) and (b).
- **Severity or impact:** not minor: a second protective or closing order changes the broker position or the
  protective orders; no severity word beyond that is given, since the frequency is UNKNOWN / NOT ESTABLISHED.
- **Owner:** A11 (its paths); A12 (G5b and the reconciler, pointer), A13 (the flatten, pointer), A04 (the broker's
  handling of two closing orders, contract only).
- **Cross-reference:** STUDY 9.3, 9.4; P7-S118 points (none by number: this is the D16/E18 consolidation); SB-08,
  SB-30, RQ-24, GT-05, GT-06, GT-22, GT-27, SH-03, SH-04, XF-29, XF-30, XF-56; SB-45 (AU3; proposed at the AU3 check and adopted as a record); (corrected at resolution: RESOLUTION 4 (SB-45), 8.5) Draft wording: «proposed SB-45 (AU3 check; unresolved);»
  D-U-03, D-U-04 (section 2.2); section 2.6.2.
- **Depends on:** none.
- **Rama:** Rama's intent would be needed on whether the exit paths were meant to share a per-trade guard (question
  Q-02, section 8).

##### LC-03 — On every A11 placement the broker call precedes the local record, so a stop or a raise between them leaves a broker order that no A11 structure holds (ISSUE, with a MATCH part on the GTT route; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.3 (sequencing), 12 (restart); P7-S118 point 18. First placement (AU1), TGT retry and
  exit retry and emergency exit (AU2), GTT placement (AU5); all reached at the committed configuration except where
  the trigger is absent.
- **Issue category (and categories examined):** failure handling (primary); flow and state; consistency across
  components; intended against actual; weakness.
- **Intended behaviour and source:** IS-017 (CG L143-144, GTT route): "persist to the durable gtt_state
  (best-effort — the broker GTT is the authority; a lagging local mirror is healed by the reconcile)". For the OP
  routes no source states how a broker order without its orders row is to be recovered; IS-376 orders only the
  fill-map put before the tracking call. Intent for the OP routes: not established.
- **Actual code path (970aabf):** first placement: FEE `place_deferred_exits` called at OP L2896-2898, rows inserted
  at OP L3025, fill map at L3049-3050, tracking L3059; TGT retry: `place_deferred_tgt_only` OP L2736, insert L2769,
  fill map L2786; exit retry: `place_deferred_exits` OP L3574-3575, insert L3691; emergency exit: `place_order` OP
  L3929, insert OP L3965; GTT: `place_gtt` CG L137 (or `modify_gtt` L134), cache L140-141, persist from L145.
- **Actual behaviour and effective value:** FACT: in each sequence the broker call returns before any orders row,
  fill-map entry or gtt_state row exists. INTERPRETATION: a process stop (or an exception on a statement between the
  two, for example the resolver and product steps that AU1 and AU2 record outside their tries) leaves a live broker
  order that the order monitor does not track and that `rehydrate_fill_map` (FH-37, A10's, cited only) cannot rebuild,
  since it reads stored rows only (P7-S088). On the GTT route the adoption prepass binds a broker GTT with no row to
  the trade (lead: GT-47, MATCH in AU5), as IS-017 states: MATCH part. Whether A12's reconciler finds an untracked
  OP order is A12's (pointer). Occurrence UNKNOWN / NOT ESTABLISHED (A11-U-08, A11-U-14).
- **Evidence and reasoning:** leads P7-S031 (CONFIRMED at P7 CHECK), P7-S087 row 2; part records on the routes:
  FP-05 and FP-06 (AU1: resolver None and tracking failures after the broker accepted), RQ-28 (AU2: `resolve()`
  outside a try after the broker placement), XF-08 (AU4: SEM's flatten tracked before its row; unreached), GT-04 and
  GT-47 (AU5). Cross-part view added here: the order "broker first, record second" is uniform on all five placement
  routes, and only the GTT route has a stated and coded recovery.
- **Result and classification:** ISSUE (failure handling; FACT for the order of calls, INTERPRETATION for the stop
  case), with a MATCH part (GTT route: IS-017 and the adoption prepass). KNOWN DEFECT considered, not given: (a)
  fails for the stop case on the OP routes (no mechanism handles it); (b) not reached; (c) holds (a stop or an
  exception can arise under the documented set-up); (d) not established (no OP-route intent found).
- **Severity or impact:** not minor (an untracked broker order affects the detection of an unprotected or
  over-protected position and recovery); no further severity word, the frequency being UNKNOWN / NOT ESTABLISHED.
- **Owner:** A11 (the placement sequences); A10 (FH-37, cited only); A12 (the reconciler's orphan handling, pointer);
  A04 (the adapter and the monitor's tracking contract).
- **Cross-reference:** P7-S118 point 18; FP-05, FP-06, RQ-28, XF-08, GT-04, GT-47; FH-37 (section 2.5); LC-05 and
  LC-06 (restart and shutdown); D-U-08, D-U-14 (section 2.2); section 2.6.3.
- **Depends on:** P7-S130 (OPEN FOR RAMA), for the GTT-route MATCH part only (the adoption prepass, CGM L159-253, is
  a mechanism that P7-S130's facts name); the OP-route ISSUE depends on none.
- **Rama:** Rama's intent would be needed on how a broker order placed just before a stop was meant to be recovered
  on the OP routes (question Q-03, section 8).

##### LC-04 — A raise in the unguarded smart-target start-up step stops the start-up after the order monitor and the reconciler run, so the TGT retry thread is never started and no shutdown routine runs (ISSUE, latent; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY section 12 (H31), L1-002 and L1-003 (A01 C14, C15; A11 receiving side): the late A11
  start-up calls in main.py (A01's code, call sites only) and what A11 state is left when one raises. Cross-part:
  STM (AU3) raising stops TRM (AU2) from starting.
- **Issue category (and categories examined):** failure handling (primary); flow and state (ordering); consistency
  across components; intended against actual.
- **Intended behaviour and source:** IS-378 (main.py L1627): "Reverse-order shutdown (MAIN15)." (the shutdown
  routine is the stated path for stopping the workers); IS-379 (STM L163-164): "ST8: Startup recovery -- reads
  smart_tgt_state table and repopulates _tracked. Runs optional LTP check per recovered trade." No source states what
  should happen to the later start-up steps when STM's recovery raises; intent for that case is not established. The
  orchestration's own findings are A01's (C14 and C15, AGREED, Group B: quoted in section 2.3), not intent sources.
- **Actual code path (970aabf):** main.py L3960 `order_monitor.start()`, L3961 `order_reconciler.start()`, L3976
  `smart_tgt.start()`, L3977 `tgt_retry_manager.start()`, none in a try; STM `start()` reads
  `get_all_smart_tgt_states()` with no try (STM L173) and casts each row with `float()` and `int()` (STM L186-190 and
  on); `main()` wraps `_main_locked` in try/finally that only releases the instance lock (main.py L2187-2190); the
  `__main__` block logs CRITICAL and calls `sys.exit(1)` or `sys.exit(2)` (main.py L4285-4293); `_shutdown` (main.py
  L1599) is not on this route. TRM `start()` only starts the daemon thread "tgt-retry-manager" (TRM L102-112).
- **Actual behaviour and effective value:** FACT: when STM's store read or a cast raises, L3977 and the later steps do
  not run while the order monitor and the reconciler already run; the exception leaves `main()`, the process exits
  with no `cancel_all_entry_orders`, `live_feed.disconnect` or `store.close`. INTERPRETATION (Python semantics): the
  daemon threads end with the interpreter; until then exit fills are still handled and a TGT flag set in that time
  waits for the next process. Committed configuration: STM is built with `enabled=True` (main.py L2979) and holds
  only recovered rows (P7-S006 row 12), so the raise needs a store error or a stored row with a NULL or non-numeric
  value; production state UNKNOWN / NOT ESTABLISHED (A11-U-08).
- **Evidence and reasoning:** leads P7-S080 to P7-S084 (P7-S081 as corrected at P7 CHECK); SB-13 (AU3: STM restore
  trusts every row; its own side of the cast); EV-HO L1-002 and L1-003 (A11 side "answered"). Cross-part view added:
  the order L3976 before L3977 makes the TGT retry (AU2's protection path for SL-only trades) depend on STM's
  recovery (AU3's), which on the committed wiring holds no trade of this process.
- **Result and classification:** ISSUE (failure handling demonstrated by the code: an unguarded late step whose raise
  leaves a protection worker unstarted while fills flow; FACT for the calls, INTERPRETATION for the daemon-thread
  end). KNOWN DEFECT considered, not given: (a) fails (no mechanism handles a raise at L3976); (b) not reached ((a) fails) (added at check: AU7 check A, LC-04; RESOLUTION 3.5, 6 (AU7)); (c) holds (a store
  error can arise); (d) not established (no intent found for the case).
- **Severity or impact:** latent (needs a store error or a malformed `smart_tgt_state` row, neither established at
  the committed state); not minor (it affects the TGT retry of SL-only positions and an orderly shutdown).
- **Owner:** A01 (the orchestration, C14 and C15 keep A01's record); A11 (STM's unguarded recovery; the TRM start's
  dependence); A03 (the store read, as consumed).
- **Cross-reference:** L1-002 (B-002), L1-003 (B-003), section 2.3; SB-13; RQ-03 (AU2, TRM's failure handling); LC-06;
  section 2.6.3 (rows 20 and 21).
- **Depends on:** none.
- **Rama:** none needed for the A11 facts; the orchestration remains A01's.

##### LC-05 — After a restart an ENTRY leg still working at the stop is watched again by the order monitor but not by OP, so its fill returns at OP's dispatcher with no first protection and no log line (ISSUE; what protects the position UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY section 12 (restart) and Q7 (restart and lost events), Q1 (A10/A11 boundary side): the
  receiving side of an entry fill delivered after a restart. Cross-part: AU1's FP-16 left the restart consolidation
  to AU7; the fill-map rehydration is FH-37 (A10's; cited only, D-49, D-52 D1); the monitor's rehydration is A04's.
- **Issue category (and categories examined):** failure handling / weakness (primary); flow and state; consistency across components; intended against actual (examined: IS-380 states the purpose of the exit-leg columns and is not an intent source for an ENTRY fill). (corrected at check: AU7 check A, LC-05 (1); RESOLUTION 5.6, 6 (AU7)) Draft wording: «- **Issue category (and categories examined):** intended against actual (primary); flow and state; failure handling; consistency across components.»
- **Intended behaviour and source:** IS-380 (core/state_store.py L1050-1054, B.1, about exit legs): "Without those
  columns a non-terminal exit fill landing post-restart would dispatch to a missing _fill_map entry and silently fail
  to close the trade." IS-381 (broker/order_monitor.py L388-396, A04's): "reload _watched from persisted
  non-terminal orders ... this method simply restores fill-polling." IS-382 (OP L1779, the dispatcher's comment
  on its silent return): "Not our trade (could be from another component or already handled)". FH-37's own reason
  for skipping ENTRY legs (OP L790-794: "their reservation_id is gone post-restart and capital state is reconstructed
  by fund_manager.rehydrate_from_open_trades") is A10's and is cited only. No source states how an ENTRY that fills
  after a restart is to receive its first protection.
- **Actual code path (970aabf):** main.py L3952 `order_monitor.rehydrate_from_store(store)` (A04's): reads
  `get_open_orders_for_rehydration()`, whose WHERE clause selects every leg with status PENDING, SUBMITTED, OPEN,
  PARTIAL or TRIGGER_PENDING (core/state_store.py L1074-1075; no leg term); main.py L3955 `rehydrate_fill_map` (FH-37,
  cited only: SL, TGT and EOD legs only, OP L819-820). OP `_on_order_filled` (OP L1774-1786): `get` under the
  fill-map lock (L1775-1776); `if fill_entry is None: return` (L1778-1780) with no log; dispatch to
  `_handle_entry_fill` only for a fill-map ENTRY entry (L1783-1784).
- **Actual behaviour and effective value:** FACT: an ENTRY order working at a process stop that ended without
  `_shutdown`'s entry cancel (main.py L1768) or whose cancel failed is polled again after the restart, and its
  OrderFilled event ends at OP L1778-1780: no first protection, no fill-map entry, no log line from A11 code.
  INTERPRETATION: OP's comment describes the return as "Not our trade", which does not fit OP's own stored ENTRY.
  Whether A12's start-up or poll checks protect such a position is A12's (pointer) and UNKNOWN / NOT ESTABLISHED for
  its occurrence (A11-U-08).
- **Evidence and reasoning:** leads P7-S087, P7-S088 (CONFIRMED at P7 CHECK); FP-16 as corrected by the AU1 check
  (UNKNOWN for what protects the position); FP-41 (proposed at the AU1 check; not adopted as a separate record: its finding is the same static finding as this record's and is counted once, here; the ID FP-41 is retired and not reused, RESOLUTION 4, 5.6, 8.5, 8.6): the facts above were established from the code by this writer, and FP-41's own evidence is added: route (b), OP L1810-1815 ("Not our trade or already handled"), with no log at any level, and the only other production subscriber of OrderFilled, orders/slippage_recorder.py L113, which records slippage and gives no protection. (corrected at check: AU7 check A, LC-05 (3); AU7 check H, H-1; RESOLUTION 4 (FP-41), 5.6, 8.5) Draft wording: «proposed FP-41 (AU1 check; unresolved), whose subject this record overlaps: the facts above were established from the code by this writer.» Cross-part view added: the monitor (A04)
  and OP's rehydration (A10, cited) select different leg sets from one query, and the A11 receiving side meets the
  difference with a silent return.
- **Result and classification:** ISSUE, on (i) a weakness the code itself demonstrates (OP's own ENTRY fill is discarded with no log at any level, under a comment, OP L1779, that describes another case) and (ii) a conflict between sources that the code resolves one way: OP's failure-policy text "position is live with NO SL. This is a capital-protection breach" (OP L2852-2853, IS-500) against FH-37's deliberate ENTRY skip (OP L790-794, IS-501); primary category failure handling / weakness (IS-380 states the purpose of the exit-leg columns and is not an intent source for an ENTRY fill, so "intended against actual" is not the primary category), with the protection of the position UNKNOWN / NOT ESTABLISHED. (corrected at check: AU7 check A, LC-05 (1); AU7 check D, IS-500, IS-501; RESOLUTION 5.6, 6 (AU7)) Draft wording: «- **Result and classification:** ISSUE (intended against actual: the silent post-restart dispatch failure that IS-380 names for exit legs occurs for an ENTRY leg, under a comment that describes another case), with the protection of the position UNKNOWN / NOT ESTABLISHED.» KNOWN DEFECT considered, not given: (a) holds (the
  dispatcher's lookup is the mechanism); (b) holds (by code semantics the lookup returns None for every such fill);
  (c) not established (no source says that a post-restart ENTRY fill is handled by OP; FH-37's text says ENTRY is
  skipped on purpose); (d) fails (FH-37's stated intent agrees with the skip).
- **Severity or impact:** latent for the failed entry-cancel branch only (a broker answer other than the established one); a stop that skips `_shutdown` (for example LC-04's route, or a kill signal outside SIGINT/SIGTERM, main.py L1575-1579) needs no non-committed input, configuration, switch, wiring or server answer, so "latent" does not apply to that branch; not minor (the detection and protection of an open position). (corrected at check: AU7 check A, LC-05 (2); AU7 check G point 7; RESOLUTION 5.6, 6 (AU7)) Draft wording: «- **Severity or impact:** latent (needs a stop without the entry cancel, or a failed cancel, while an ENTRY is working, then a fill after the restart); not minor (the detection and protection of an open position).»
- **Owner:** A11 (the receiving side, OP L1774-1786); A10 (FH-37, cited only); A04 (the monitor's rehydration,
  contract); A12 (any recovery of the position, pointer); A01 (the start-up order).
- **Cross-reference:** FP-16 (its cross-reference names LC-05); FP-41's finding, counted once in this record (FP-41 not adopted; ID retired); (corrected at resolution: AU7 check A, LC-05 (3); RESOLUTION 4 (FP-41), 5.6, 8.6) Draft wording: «- **Cross-reference:** FP-16; proposed FP-41 (AU1 check; unresolved);» FH-37 (section 2.5); XF-48 (AU4: the same
  silent return for orders with no fill-map entry); P7-S132 SQ1 (not depended on: SQ1 concerns exits A12 places);
  LC-03; D-U-08 (section 2.2); section 2.6.3.
- **Depends on:** none.
- **Rama:** Rama's intent would be needed on whether an entry that fills after a restart was meant to receive first
  protection from OP (question Q-04, section 8).

##### LC-06 — The shutdown routine stops the A11 managers and the reconciler before the order monitor and the feed, so first placements, exit fills and exit retries still run in the window while their follow-up workers are stopped; SR's queued tasks can run after `store.close()` (ISSUE, with a MATCH part; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY section 12 (shutdown order), 9.3 (P7-S027, the shutdown window); P7-S118 point 12; M2 A05
  CA-10 ("A11 managers stopped early", main.py L1739, L1753). Cross-part: AU1 (route (c) first placement), AU2 (TRM,
  exit retry), AU3 (STM), AU6 (SR), A12 (reconciler), A04 (monitor), A05 (feed).
- **Issue category (and categories examined):** flow and state (ordering; primary); failure handling; consistency
  across components; intended against actual.
- **Intended behaviour and source:** IS-378 (main.py L1627): "Reverse-order shutdown (MAIN15)."; IS-008
  (main.py L1628): "FIX-060: Set shutdown event FIRST so rate limiter aborts immediately"; IS-383 (core/events.py L348,
  EventBus.shutdown docstring, as AU6's SH-27 quotes it): "Call at process exit".
- **Actual code path (970aabf):** main.py `_shutdown` L1599: `_shutdown_event.set()` L1629; SEM stop L1739 (None at
  the committed configuration); `smart_tgt.stop()` L1753; `tgt_retry_manager.stop()` L1758;
  `order_reconciler.stop()` L1762; `order_monitor.cancel_all_entry_orders()` L1768; `order_monitor.stop()` L1774;
  `live_feed.disconnect()` L1788; `store.close()` L1828; each step in its own try (lead P7-S085).
- **Actual behaviour and effective value:** FACT: the stop order is the reverse of the start order for the feed, the monitor and the reconciler against the two managers (start: feed L3947, monitor L3960, reconciler L3961, STM L3976, TRM L3977), as IS-378 states: MATCH part; STM is started before TRM (L3976, L3977) and also stopped before TRM (L1753, L1758), so that pair is stopped in start order and the MATCH part stands for the other pairs only. The order in which `_shutdown` stops STM, the reconciler, the monitor and the feed is the one the MAIN15 module specification states (docs/web_claude/01_module_instructions/module_34_main.txt L299-317, IS-497: "Clean shutdown order (reverse of start):" ... "5. smart_tgt.stop()" "6. order_reconciler.stop()" "7. order_monitor.stop()" "8. live_feed.disconnect()" ... "11. store.close()"); A01 C20 (A01_AUDIT_2026-11-05.md L391; IC-55 at L298; IS-504) already records the "reverse of start" texts as a documentation mismatch (pointer; A01's record unchanged). (corrected at check: AU7 check A, LC-06 (1); AU7 check D, IS-497, IS-504; AU7 check H, H-6; RESOLUTION 5.8, 6 (AU7)) Draft wording: «FACT: the stop order is the reverse of the start order for these workers (start: feed L3947, monitor L3960, reconciler L3961, STM L3976, TRM L3977), as IS-378 states: MATCH part.»
  INTERPRETATION: between L1758 and L1774 the monitor still polls and publishes on its thread and the entry cancel at
  L1768 publishes on the main thread (MON `_safe_transition`), so OP's route (c) can run a first placement whose
  SL-only outcome sets a TGT flag after TRM has stopped, an LTP-validation error queues an exit retry whose consumer
  stops at L1788, and an adoption needing a G5b SL meets a stopped reconciler; all are left to the next process
  (where the exit-retry queue is lost: RQ-27). SR's asynchronous tasks have no shutdown (nothing calls
  `EventBus.shutdown`: SH-27) and can meet the closed store after L1828 (lead P7-S086). The rate-limit route in the
  same window is LC-07. Occurrence UNKNOWN / NOT ESTABLISHED (A11-U-08).
- **Evidence and reasoning:** leads P7-S027, P7-S085, P7-S086 (CONFIRMED at P7 CHECK); RQ-27 (AU2), SB-13 (AU3: the
  shutdown window and STM's row), SH-26 and SH-27 (AU6), FP-02 (AU1, the rate-limit part). Cross-part view added:
  reverse order is applied to workers whose duties are not symmetric: the producers of follow-up work (the monitor's
  fills, the feed's ticks) outlive the consumers (TRM, the reconciler, the exit-retry consumer is the feed's own
  thread).
- **Result and classification:** ISSUE (flow and state: work produced in the window is left for a process that may not keep it); the ordering ISSUE rests on the weakness the code demonstrates (follow-up work produced in the shutdown window is not handed on), not on a difference from an intended order, since the MAIN15 specification states the stop order `_shutdown` runs (IS-497); with a MATCH part (the reverse order of IS-378, for the pairs other than STM and TRM). KNOWN DEFECT considered, not given: (a) fails for the follow-up work (no mechanism hands it on); (b) not reached ((a) fails); (c) holds (a fill or an LTP-validation error in the window can arise at the committed configuration); (d) not established (MAIN15 states the order only; for the order itself (d) fails, IS-497). (corrected at check: AU7 check A, LC-06 (2); AU7 check D, IS-497; RESOLUTION 3.5, 5.8, 6 (AU7)) Draft wording: «- **Result and classification:** ISSUE (flow and state: work produced in the window is left for a process that may not keep it), with a MATCH part (the reverse order of IS-378). KNOWN DEFECT considered, not given: (a) fails for the follow-up work (no mechanism hands it on); (d) not established (MAIN15 states the order only).»
- **Severity or impact:** not minor (a TGT flag or an exit retry left for the next process concerns the protection
  of an open position); frequency UNKNOWN / NOT ESTABLISHED.
- **Owner:** A01 (the shutdown routine); A11 (the window's effects on A11 work); A04, A05, A12 (their workers, call
  sites only).
- **Cross-reference:** P7-S118 point 12; B-166 M2 A05 CA-10 (section 2.3); RQ-27, SB-13, SH-26, SH-27, FP-02; LC-07;
  section 2.6.3.
- **Depends on:** P7-S130 (OPEN FOR RAMA), for the queued-exit-retry clause as it affects a DELIVERY trade only (the record's INTERPRETATION that an exit retry queued in the window is left to the next process, where the exit-retry queue is lost, RQ-27, is for a DELIVERY trade the first case of P7-S130, STUDY L973); the ordering ISSUE and the MATCH part depend on none; the result does not turn on the open question; nothing is answered (the rate-limit route of the same window is LC-07, which depends on P7-S132). (corrected at check: AU7 check A.2, LC-06 (3) (supersedes the A row's change list); AU7 check H, H-4; RESOLUTION 5.8, 8.1, 9.1) Draft wording: «- **Depends on:** none (the rate-limit route of the same window is LC-07, which depends on P7-S132).»
- **Rama:** none needed for the facts.

##### LC-07 — The shutdown window's rate-limit route: between the shutdown event and the order monitor's stop, a protective placement that waits for a token is aborted with an exception OP treats as a protection failure, ending in the emergency exit and the hard kill (ISSUE; occurrence UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY sections 12 and 13 (H31, H32), P7-S118 point 5; P7-S132 SQ2 (OPEN FOR RAMA; this record
  audits the A11-side facts only and decides no topic). Cross-part: first placement (AU1, FP-01 and FP-02), exit
  retry (AU2, RQ-29), the shutdown order (A01), the limiter and adapter (A04), the hard kill (A13).
- **Issue category (and categories examined):** consistency across components (primary: an A04 abort class meets
  A11 handlers that classify it as a protection failure); failure handling; flow and state; intended against actual.
- **Intended behaviour and source:** IS-008 (main.py L1628): "FIX-060: Set shutdown event FIRST so rate limiter
  aborts immediately". IS-384 (OP L2921): "All other errors: attempt emergency market exit, then hard_kill".
  No source states whether an abort caused by the shutdown itself is meant to count as a protection failure; intent
  for that case is not established.
- **Actual code path (970aabf):** main.py L1629 `_shutdown_event.set()` before `order_monitor.cancel_all_entry_orders()`
  L1768 and `order_monitor.stop()` L1774; the limiter shares the event (main.py L2348) and raises
  RateLimitAbortedError when the event is set during a wait (broker/rate_limiter.py L236-244); RateLimitAbortedError
  subclasses TradingSystemError, not BrokerError (core/exceptions.py L284), while BrokerRateLimitError is a BrokerError
  (L243); the adapter's acquire sits before its try (ZA L622, L638). LIM's SL leg re-raises BrokerError only (LIM L392,
  L408) and its TGT leg catches BrokerError only (LIM L465, L475, L490). OP's first placement: `except Exception`
  (OP L2909); LTP-validation test (OP L2911; class test OP L3345); otherwise emergency exit (OP L2940) and hard kill
  (OP L2944).
- **Actual behaviour and effective value:** FACT: an entry fill handled in the window (on the poll thread, or on the
  main thread through the entry cancel's route (c), LC-06) whose SL or TGT placement waits for a token gets
  RateLimitAbortedError, which neither LIM leg catches; OP sends it to the emergency exit and the hard kill. Raised
  on the TGT leg, it leaves the accepted SL live with no orders row and no fill-map entry (P7-M01); the emergency
  order itself can be aborted the same way and return False (OP L3938-3947, lead P7-M01 Resolution), and the hard
  kill fires either way. On the exit retry the same class takes RQ-29's route. Reached only if the "order" bucket
  cannot supply the tokens at that moment: UNKNOWN / NOT ESTABLISHED (A11-U-09).
- **Evidence and reasoning:** leads P7-S092 (as corrected at P7 CHECK), P7-M01 (adopted, corrected at E4); FP-02
  (AU1; depends on P7-S132), RQ-29 (AU2, as corrected; its shutdown-abort part depends on P7-S132 SQ2), RQ-06 (AU2;
  the AU2 check removes its dependency: its TGT-only abort reaches neither the emergency exit nor the hard kill).
  Cross-part view added: the two parts' routes are one route in time, opened by the shutdown routine's first step;
  the order monitor keeps delivering fills (A04) after the limiter is set to abort (A04), so every protective
  placement in the window that must wait is turned into a protection failure.
- **Result and classification:** ISSUE (consistency across components: FACT for the classes and the order of calls;
  INTERPRETATION for the outcome); occurrence UNKNOWN / NOT ESTABLISHED. KNOWN DEFECT considered, not given, as FP-02
  and P7-M01 give it for the live unrecorded SL: (a) holds (the resting-exit cancels are the mechanism); (b) holds (an
  SL with no row is never selected); (c) not established (an empty bucket in the window is not established); (d) fails
  (both cancels are documented as best-effort, OP L3832-3833, KS L1600-1602).
- **Severity or impact:** latent (needs an entry fill in the window and an empty "order" bucket); not minor (a hard
  kill and a possibly live unrecorded SL).
- **Owner:** A11 (OP's and LIM's classification of the abort on A11's rows); A01 (the shutdown order); A04 (the
  limiter and the adapter, contract only); A13 (the hard kill, call and consequence); which topic examines the route
  is P7-S132 SQ2 (OPEN FOR RAMA).
- **Cross-reference:** P7-S118 point 5 (A-005); FP-01, FP-02, RQ-06, RQ-29; LC-06; section 10; section 2.6.4.
- **Depends on:** P7-S132 (OPEN FOR RAMA), SQ2: the A11-side facts stand; which topic examines the route is open.
- **Rama:** the scope question is P7-S132 SQ2, already OPEN FOR RAMA; nothing further is drafted here.

##### LC-08 — The final handlers of the A11 escaping-exception routes write log records only; no log line raises an operator alert in-process, while one A12 comment says CRITICAL log lines are relayed (ISSUE, with a MATCH part; KNOWN DEFECT not considered: (a) fails (no mechanism))
- **Area and flow:** STUDY section 13 (H32), P7-S118 point 6; the final handlers of P7-S091 rows 1, 3, 5, 6, 7 and 9
  across AU2, AU4, AU5 and AU6, and the logging set-up (core/logger.py, outside A11; A14 owns alerting).
- **Issue category (and categories examined):** intended against actual (a conflict between sources that the code
  resolves one way; primary); failure handling; consistency across components; weakness (operator awareness).
- **Intended behaviour and source:** IS-385 (core/logger.py L32-33): "What This Module Does NOT Do: - Does not
  send alerts (handled by alerts/telegram_notifier.py)". IS-386 (orders/order_reconciler.py L4088-4089, A12's
  file): "Log CRITICAL with grep tag ``CO_SL_DRIFT_DETECTED`` (alert_watcher relays to Telegram)." IS-387
  (alerts/critical.py L65, A14's file): "Write an atomic sentinel .flag file for a CRITICAL alert (CR2, CR3)." The
  sources conflict: IS-386 implies that a CRITICAL log line reaches the operator; IS-385 and IS-387 place
  alerting in the notifier and in sentinel files.
- **Actual code path (970aabf):** root logger handlers: a queue handler feeding file handlers through a
  QueueListener, plus stdout (core/logger.py L435-452; `root.addHandler(h)` L452). Final handlers on A11 routes (lead
  P7-S091): EV's synchronous-dispatch collection and MON's publish path for the exit-fill handler (row 1; XF-18);
  MON `_safe_transition`'s ERROR (row 3); the emergency exit's price step leaving the except block (row 5; RQ-18); LF's
  per-callback CRITICAL for the exit retry (row 6; RQ-09); ORC's ERROR excepts around CGM (row 7; GT-25); EV's async
  ERROR for SR (row 9; SH-16). The exceptions to the pattern: OP's first-placement route fires A13's hard kill (row 4)
  and TRM's loop sends a throttled CRITICAL alert through its notifier (row 8; TRM L129-138, L164-181 per P7-S091).
- **Actual behaviour and effective value:** FACT: on rows 1, 3, 5, 6, 7 and 9 the only trace is a log record, written
  to files and stdout; no A11 handler on those rows calls a notifier or writes a sentinel. Whether anything outside
  the process watched the log files is UNKNOWN / NOT ESTABLISHED (A11-U-09; ops' and A15's, pointer). MATCH part: the
  code agrees with IS-385 (the logger sends no alert) and IS-387 (alerts are sentinel files and the notifier).
- **Evidence and reasoning:** leads P7-S090, P7-S091 (as corrected), P7-S093 (CONFIRMED at P7 CHECK), STUDY section 14
  (the alert_watcher lead for A14). Part records for each route: XF-18 and XF-32 (AU4), RQ-03, RQ-09, RQ-18, RQ-22
  (AU2), GT-25 (AU5), SB-16 (AU3, STM's CRITICAL with no callback), SH-16 (AU6), FP-03 (AU1, the SL-only CRITICAL
  log). Cross-part view added: the same absence holds on every route of four parts, and the one stated relay of log
  lines (IS-386) is not what the relay code does (IS-387; A14's): the watcher reads `.flag` sentinel files written by alerts/critical.py and sends each by SMTP e-mail, not to Telegram (scripts/alert_watcher.py L5-8, quoted words L7-8: "Finds .flag sentinel files written by alerts/critical.py, sends each via SMTP email", IS-502), so IS-386 is wrong on the channel as well as on the source (added at check: AU7 check A, LC-08; AU7 check H, H-7; RESOLUTION 6 (AU7)).
- **Result and classification:** ISSUE (a conflict between intent sources that the code resolves one way, and a
  weakness for the detection of an unprotected or unclosed position), with a MATCH part (agreement with IS-385 and
  IS-387). KNOWN DEFECT not considered: (a) fails (no alerting mechanism exists on these routes).
- **Severity or impact:** not minor: it affects operator alerts and the detection of an unprotected position (BRIEF
  rule); no further severity word.
- **Owner:** A11 (its handlers' choice of log-only); A14 (alerting and the relay, pointer); A12 (ORC's comment,
  pointer); A04 and A05 (MON's and LF's handlers, call sites only).
- **Cross-reference:** P7-S118 point 6 (A-006); XF-18, XF-32, RQ-03, RQ-09, RQ-18, RQ-22, GT-25, SB-16, SH-16, FP-03;
  section 2.6.4; section 11 (the A12 comment, observation O-02); section 12 (A14 lead).
- **Depends on:** none.
- **Rama:** Rama's intent would be needed on whether A11's logged-only failures were meant to reach the operator
  (question Q-05, section 8).

##### LC-09 — A12's CHECK9 cascade guard counts only MARKET 'EOD' rows, while A11's emergency exit stores its 'EOD' row as LIMIT whenever it has a positive LTP (ISSUE, latent; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.5 (G27, the A12 handoff), P7-S118 point 7: the A11 emergency exit's row (AU2's path)
  as A12's CHECK9 reads it (A12's logic, cited by call site and predicate only).
- **Issue category (and categories examined):** consistency across components (primary); intended against actual;
  flow and state; failure handling.
- **Intended behaviour and source:** IS-388 (orders/order_reconciler.py L2884-2885, A12's file): "FIX-155: Guard
  against cascade — skip if emergency exit already pending for this trade (paper-mode timing race)." IS-372 (OP's
  EXITING mark exists so that a concurrent flatten "does not re-select and double-sell").
- **Actual code path (970aabf):** A11: OP `_emergency_market_exit` sets `exit_order_type = "LIMIT"` with a marketable
  price when `ltp and ltp > 0` (OP L3903-3907) and "MARKET" with price 0.0 otherwise (L3908-3910); it inserts the row
  with `leg="EOD"` and that order type (OP L3963-3970) and marks EXITING after the order (OP L3960). A12 (pointer):
  CHECK9 acts only on a trade whose re-read status is OPEN or PARTIAL (ORC L2842-2846), logs "CHECK9 MISSING_EXITS"
  (ORC L2878-2882), and its guard counts `leg = 'EOD' AND order_type = 'MARKET' AND status IN ('PENDING',
  'SUBMITTED', 'OPEN')` (ORC L2886-2891) before A12's own emergency close (ORC L2915).
- **Actual behaviour and effective value:** FACT: an A11 emergency row with a positive LTP is LIMIT and is never
  counted by the guard. INTERPRETATION: the guard matters only while the trade is still OPEN or PARTIAL, that is
  between the emergency order (OP L3929) and the EXITING write (OP L3960), or after that write failed (OP L3826-3829
  logs only, LC-01); in that case CHECK9 can send A12's own close for a position A11 is already closing. CHECK9 also
  needs an SL row whose broker id is not open, which the emergency exit's callers do not always leave (lead P7-S048).
  Occurrence UNKNOWN / NOT ESTABLISHED (A11-U-05).
- **Evidence and reasoning:** leads P7-S044 row 8, P7-S048 (CONFIRMED at P7 CHECK), P7-S053; RQ-21 (AU2: the
  emergency row's leg "EOD"); no part record names the guard (AU2 cites CHECK9 only in IS-005). Cross-topic view
  added: A12's guard and A11's row were written to agree (IS-388 names the emergency exit) and do not agree on
  the order type.
- **Result and classification:** ISSUE (consistency across components; FACT for the predicate and the order type,
  INTERPRETATION for the window). KNOWN DEFECT considered, not given: (a) holds (the guard is the mechanism for the
  case); (b) holds for the count (a LIMIT row is never counted, by SQL semantics); (c) not established (CHECK9 must run
  inside the window or after a failed EXITING write, with an SL row not open); (d) not assessed further given (c).
- **Severity or impact:** latent (a narrow window or a failed write); not minor (a second closing order).
- **Owner:** A12 (CHECK9 and its guard; pointer, nothing changed); A11 (the emergency row's form).
- **Cross-reference:** P7-S118 point 7 (A-007); RQ-21; LC-01; section 2.6.5 (A12 row).
- **Depends on:** none.
- **Rama:** none for A11; whether the guard was meant to count LIMIT rows is A12's.

##### LC-10 — The recovery adopt's TGT flag can be cleared by TRM's first attempt as "skipped_no_sl" before G5b places the SL, leaving the trade SL-only (ISSUE, latent; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.5 (G27), P7-S118 point 10: A12's recovery adopt (flag set, pointer) and A11's TGT retry
  (AU2's TRM and `retry_tgt_for_trade`).
- **Issue category (and categories examined):** flow and state (sequencing; primary); consistency across components;
  intended against actual.
- **Intended behaviour and source:** IS-389 (orders/order_reconciler.py L4458-4459, A12's file): "Owe a TGT ->
  flag TGTRetryManager. The SL comes from G5b THIS cycle (recovery runs as a prepass, before the G5b loop)."
  IS-020 (OP L2687-2689): "Guard 1: the SL must still be standing. A retry must NEVER leave a naked TGT ... If the
  SL is gone the reconciler (CHECK9 / G5b) owns recovery, not this path." IS-390 (SYS L490 comment):
  "backoff_base_sec: 30 # nth retry waits base*2**(n-1): 30/60/120/240/480s".
- **Actual code path (970aabf):** A12 (pointer): `mark_needs_tgt_retry` at ORC L4461; the store sets
  `needs_tgt_retry = 1, tgt_retry_count = 0, tgt_last_retry_at = ?` (core/state_store.py L1647-1652). A11: TRM's
  backoff is `self._backoff_base * (2 ** max(0, int(retry_count)))` (TRM L246, in `_backoff_for` from L244), so a
  count of 0 is due after 30 s at the committed `backoff_base_sec: 30` (SYS L490); `retry_tgt_for_trade` returns
  "skipped_no_sl" when no SL row exists (OP L2690-2695); TRM clears the flag on that outcome (TRM L345-352).
- **Actual behaviour and effective value:** FACT: if G5b has not inserted the SL row when TRM's first attempt runs,
  the flag is cleared and no later TRM cycle selects the trade (core/state_store.py L1694-1696 selects flagged rows
  only). INTERPRETATION: a G5b SL placed on a later cycle then leaves the trade SL-only, as IS-389's sequence did
  not expect; IS-020's "SL is gone" case is not this case (the SL is not yet placed). Occurrence UNKNOWN / NOT
  ESTABLISHED (A11-U-03, A11-U-05).
- **Evidence and reasoning:** leads P7-S049 (CONFIRMED at P7 CHECK), P7-S053; RQ-35 (AU2 MATCH row on the outcome
  strings) and AU5's note at its L617 meet the outcome but not the adopt sequence. Cross-topic view added: A12's
  stated order (flag first, SL "THIS cycle") meets A11's fixed first backoff with no test of the SL's arrival.
- **Result and classification:** ISSUE (flow and state; FACT for the writes and the backoff, INTERPRETATION for the
  sequence). KNOWN DEFECT considered, not given: (a) holds (the flag and TRM are the mechanism); (b) not established
  (a G5b skip or delay is needed); (c) holds (the adopt is reached at start-up and on ORC's cycle); (d) not reached ((b) not established) (added at check: AU7 check A, LC-10; RESOLUTION 3.5, 6 (AU7)).
- **Severity or impact:** latent (needs G5b to skip or lag the 30 s); not minor (a position left SL-only).
- **Owner:** A12 (the adopt and G5b, pointer); A11 (TRM's clear on "skipped_no_sl").
- **Cross-reference:** P7-S118 point 10 (A-010); RQ-35, RQ-30 (the "(DEBUG only)" comment over the INFO log); LC-11;
  section 2.6.5.
- **Depends on:** none.
- **Rama:** none for A11 beyond Q-06 (section 8), whether a skipped first attempt was meant to keep the flag.

##### LC-11 — After A12's CHECK4 partial close the trade is left SL-only (no TGT flag), and exits that A12 places close no trade on the A11 side until CHECK1 marks it CLOSED_MANUAL (ISSUE, with a MATCH part; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.5 (G27), P7-S118 point 11: A12's CHECK4 and its exits (pointers) against A11's TGT
  retry (AU2) and exit-fill dispatcher (AU4).
- **Issue category (and categories examined):** flow and state (primary); consistency across components; intended
  against actual.
- **Intended behaviour and source:** IS-391 (orders/order_reconciler.py L2355-2356, A12's file): "update
  qty_filled, cancel stale SL/TGT (G5b re-places at the reduced qty on the next cycle), Telegram alert." IS-392
  (core/state_store.py L1798-1801, A03's file): CHECK 1 runs "when broker position is gone but the local trade is
  still live — indicating a manual broker close, an SL-hit not relayed to the system". IS-393 (OP L403-404): "EOD
  is reserved for eod_squareoff-originated tracks; it is a valid value today even though eod_squareoff does not
  currently populate _fill_map."
- **Actual code path (970aabf):** A12 (pointer): CHECK4 cancels the stale legs (ORC L2504-2506, comment "G5b will
  detect no active SL on next cycle and place a fresh one") and writes no TGT flag. A11: TRM selects only
  `needs_tgt_retry = 1 AND status IN ('OPEN', 'PARTIAL')` (core/state_store.py L1694-1696); the exit retry's TGT-only
  call needs no flag (lead: OP L3536-3541, within the 180 s TTL, OP L450); OP's dispatcher returns for an id with no
  fill-map entry (OP L1778-1780, LC-05).
- **Actual behaviour and effective value:** FACT: after CHECK4, no A11 path places a TGT for the trade unless an
  exit-retry entry for it is still queued and an SL row exists; the trade continues SL-only. FACT: an A12-placed exit (EOD square-off, G5b SL, MIS auto-square-off) has no fill-map entry, so its fill closes nothing in A11 and the trade stays OPEN or EXITING until A12's CHECK1 writes CLOSED_MANUAL (lead P7-S046) (before a restart; after a restart such rows, if still non-terminal, are rehydrated into OP's fill map by FH-37 (OP L818-832, cited only): the EOD square-off's rows (orders/eod_squareoff.py L1336-1343, leg 'EOD', status 'OPEN'), A12's emergency close row (ORC L3098, leg "EOD") and G5b's recovery SL (ORC L3339-3350, `insert_order(... leg="SL" ...)`), so a later fill of such an order closes the trade through OP's exit-fill handler `_handle_exit_fill`, not through CHECK1: XF-48 as corrected by the AU4 check). MATCH part: the CLOSED_MANUAL route agrees with IS-392 and IS-393 (the texts say the fill map is not populated for A12's exits and CHECK1 finalises), before a restart: IS-393 (OP L403-404) is right for the live map before a restart only, and A12's own text says the EOD fill flow closes the trade (orders/eod_squareoff.py L11-13 and L37, IS-015: "Publishes PositionClosed via order_monitor fill flow (not directly)."; "Does NOT call fund_manager on exit fills (order_monitor's flow)"), which contradicts IS-393 before a restart and agrees with it after one. (corrected at check: AU7 check A, LC-11; AU7 check D, correction 5, IS-015; AU7 check H, H-3; RESOLUTION 5.7) Draft wording: «FACT: an A12-placed exit (EOD square-off, G5b SL, MIS auto-square-off) has no fill-map entry, so its fill closes nothing in A11 and the trade stays OPEN or EXITING until A12's CHECK1 writes CLOSED_MANUAL (lead P7-S046). MATCH part: the CLOSED_MANUAL route agrees with IS-392 and IS-393 (the texts say the fill map is not populated for A12's exits and CHECK1 finalises).» Occurrence UNKNOWN / NOT ESTABLISHED (A11-U-05).
- **Evidence and reasoning:** leads P7-S046, P7-S047 (as corrected at P7 CHECK), P7-S053; XF-09 (as corrected) and XF-48 (AU4, as corrected by the AU4 check: the post-restart rehydration of A12's rows); (corrected at check: AU7 check A, LC-11; AU7 check G point 1; RESOLUTION 5.7) Draft wording: «XF-09 (as corrected) and XF-48 (AU4);» no part record covers CHECK4. Cross-topic view added: CHECK4's text names only the SL re-placement, and
  A11's TGT retry is driven only by a flag CHECK4 does not set.
- **Result and classification:** ISSUE for the SL-only outcome after CHECK4 (flow and state; INTERPRETATION), with a
  MATCH part (the CLOSED_MANUAL route for A12-placed exits, before a restart (added at check: AU7 check A, LC-11; RESOLUTION 5.7)). KNOWN DEFECT considered, not given: (a) fails for the TGT
  after CHECK4 (no mechanism re-places it); for the A12-placed exits (a) and (b) hold but (d) fails (IS-392 and
  IS-393 describe the route).
- **Severity or impact:** not minor (a position left SL-only); latent only in that CHECK4 needs a partial close at
  the broker.
- **Owner:** A12 (CHECK4, CHECK1 and the closure classification; pointers); A11 (the TGT retry's flag-only trigger;
  the dispatcher's return).
- **Cross-reference:** P7-S118 point 11 (A-011); XF-09, XF-48; LC-05, LC-10; P7-S132 SQ1 (the A12-placed exits' side
  is AU4's XF-48, which depends on it; this record's MATCH part rests on the code and the two texts only).
- **Depends on:** P7-S132 (OPEN FOR RAMA), SQ1, for the A12-placed-exit part only (which topic follows the
  classification, costs and capital release is open); the CHECK4 part depends on none.
- **Rama:** none for A11 beyond P7-S132 SQ1.

##### LC-12 — The A11 tick sources agree for a finite positive cache tick but differ for an unknown symbol, a NaN tick and an infinite one, and two Decimal rounding implementations coexist (ISSUE, latent, with a MATCH part; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.7 (C11), P7-S118 point 14; L1-054 (A04 CG-12), L1-067 (A05 XC-04), M2 A09 PD-03 (A11
  side). Tick functions of OP (emergency exit, AU2), CG (AU5), STM (AU3), BEM, SBM, SEM (AU3, AU4; unreached).
- **Issue category (and categories examined):** consistency across components (primary); logic and calculation
  (rounding, units, ticks); intended against actual; failure handling (fallback logging).
- **Intended behaviour and source:** IS-394 (orders/price_math.py L4, A09's file): "Single source of truth for
  SL and target price calculations." IS-395 (OP L4027): "FIX-181: instrument tick for `symbol`; falls back to
  DEFAULT_TICK." IS-396 (broker/slippage_engine.py L35, A04's file): "Does not handle live mode." (the module whose
  private helpers STM imports).
- **Actual code path (970aabf):** OP `_tick_for` L4026-4034 (cache `tick_size`; DEFAULT_TICK when no cache, on an
  exception, or unless `tick and tick > 0`; no log); CG `_safe_tick` L229-234 (DEFAULT_TICK unless `t > 0`, on an
  exception; the `tick_fn` is A04's `_resolve_tick`, warn-once set at ZA L423-425); STM: literal `tick_size = 0.05`
  with a WARNING (STM L746-748) and a `tick_size <= 0` test (STM L740); PM `DEFAULT_TICK = 0.05` (PM L27) and
  `round_to_tick` with `if tick <= 0: return round(price, 2)` (PM L46-47); STM imports A04's `_round_down_to_tick`
  and `_round_up_to_tick` (STM L57; broker/slippage_engine.py L147, L161, Decimal ROUND_CEILING at L157). Quote keys:
  SR L159 and OP L4051, L4054 build `f"NSE:{symbol}"`; other A11 quote reads pass the bare symbol (lead P7-S100).
- **Actual behaviour and effective value:** FACT: for a finite positive cache tick every reached A11 function returns
  that tick (MATCH part with IS-395). INTERPRETATION (Python float and Decimal semantics): an unknown symbol gives
  0.05 everywhere, logged once per symbol by ZA, each time by STM, and not at all by OP and CG; a NaN tick is kept by
  STM's `<= 0` test and by ZA, and replaced by OP's and CG's `> 0` tests; an infinite tick passes every test and by Decimal semantics a finite value divided by Infinity is 0 with no signal, the quantize gives 0, and the multiplication `0 * Infinity` then raises InvalidOperation (PM L56 `(d_price / d_tick).quantize(...) * d_tick`; broker/slippage_engine.py L157 and the same form in `_round_down_to_tick`; checked by the checker on literals only; the AU3 check's corrected text of SB-18 says the same); with an infinite price the InvalidOperation arises at `.quantize`. (corrected at check: AU7 check A, LC-12 (1); RESOLUTION 6 (AU7)) Draft wording: «the Decimal division then raises InvalidOperation.» Whether the instrument cache can hold a NaN or infinite tick is A05's
  (L1-062, IN-03): UNKNOWN / NOT ESTABLISHED (A11-U-10). Reached: OP (emergency exit) and CG (DELIVERY); STM only for
  recovered rows; BEM, SBM, SEM unreached.
- **Evidence and reasoning:** leads P7-S097 to P7-S100 (CONFIRMED at P7 CHECK); SB-18 (AU3, as corrected: STM's
  literal and the three classes' tick getters), GT-01 (AU5, leg prices unchecked), SH-13 (AU6: shadow prices not
  rounded; "minor" not supported per the AU6 check). Cross-part view added: the "single source" of IS-394 holds for
  the price helpers but not for the tick lookups or the rounding implementation, which differ by module.
- **Result and classification:** ISSUE (consistency across components; FACT for the code, INTERPRETATION for the NaN
  and infinity outcomes), with a MATCH part (finite positive ticks). KNOWN DEFECT considered, not given: (a) holds
  (the fallbacks are the mechanism); (b) fails for the reached functions with a finite tick, not established for
  NaN or infinity; (c) not established (a non-finite cache value is not established at the committed set-up); (d) not reached (added at check: AU7 check A, LC-12 (2); RESOLUTION 3.5, 6 (AU7)).
- **Severity or impact:** latent (needs an unknown symbol, a NaN or an infinite tick in the cache); not minor: a
  wrong tick changes a protective or exit price.
- **Owner:** A11 (its tick getters and literal); A09 (PM, cited); A04 (ZA `_resolve_tick`, the slippage helpers, CG-12
  keeps its record); A05 (the cache values, IN-03).
- **Cross-reference:** P7-S118 point 14 (A-014); L1-054 (B-054), L1-067 (B-067), B-169 M2 A09 PD-03 (section 2.3);
  SB-18, GT-01, SH-13; SB-44 (AU3; proposed at the AU3 check and adopted as a record); LC-13. (corrected at resolution: RESOLUTION 4 (SB-44), 8.5) Draft wording: «proposed SB-44 (AU3 check; unresolved); LC-13.»
- **Depends on:** none.
- **Rama:** none needed for the facts.

##### LC-13 — No A11 exit path tests for a non-finite price: the `> 0` tests drop a NaN but keep +inf, and +inf ends in an escaping InvalidOperation on the emergency exit or in a refused close on the exit-fill path (ISSUE, latent; runtime UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.7 (C11), P7-S118 points 15 and 3 (the +inf part); L1-085 (A09 PD-14, A11 side). Paths:
  first placement (AU1), emergency exit and TGT retry (AU2), exit fill (AU4), GTT placement, exit price and adoption
  (AU5), SR (AU6); the managers (AU3, AU4) unreached or recovered rows only.
- **Issue category (and categories examined):** failure handling (primary); logic and calculation; consistency
  across components; intended against actual.
- **Intended behaviour and source:** IS-397 (OP L4046, the docstring of `_fetch_ltp`): "Best-effort: returns
  None on any error or if no adapter/positive LTP." (a usable price is a positive one). No source in A11 states how a
  NaN or an infinite price is to be treated; intent for non-finite values is not established. A09's PD-14 (L1-085)
  keeps its own record.
- **Actual code path (970aabf):** `git grep` (D-07) of `isfinite|isnan|isinf` over OP, FEE, LIM, CO, PM and the nine
  A11 files: no match (exit status 1). Positivity tests: OP `_fetch_ltp` `return ltp if ltp > 0 else None` (OP L4058);
  emergency exit `if ltp and ltp > 0` (OP L3903) then `marketable_limit_price` (OP L3904); CG `if ltp and float(ltp) >
  0` (CG L243); CGM's broker trade and LTP tests (CGM L699-700, L708) and the entry-price fallback with no test (CGM
  L712); PM `if tick <= 0` (PM L46).
- **Actual behaviour and effective value:** INTERPRETATION (Python float and Decimal semantics): a NaN fails every
  `> 0` test and becomes "no price" (a MARKET emergency order at 0.0, a BrokerError on the GTT route, a skipped
  source); +inf passes them: on the emergency exit `marketable_limit_price` raises InvalidOperation before the exit's
  tries, which escapes (RQ-18) and, on the first-placement route, skips the hard kill (P7-S091 row 5); on the exit-fill
  path an infinite exit price with a positive entry value is refused by `close_trade`'s ceiling and logged
  "exit_fill_already_closed", leaving the trade open (XF-25, XF-26); on CGM's exit price and SR's records it flows
  into P&L, PositionClosed and rows. Whether any quote, fill or helper produced a non-finite value is UNKNOWN / NOT
  ESTABLISHED (A11-U-10; A04's and A09's sides).
- **Evidence and reasoning:** leads P7-S101, P7-S102 (corrected at P7 CHECK and at E4, P-1), P7-S103; RQ-18 (AU2),
  XF-25 and XF-26 (AU4, as corrected), GT-01 (AU5), SH-18 (AU6, as corrected); XF-60 (AU4: SEM's flatten with an infinite LTP, `ltp > 0` being true for +inf, raises InvalidOperation in the price helper outside the place try; proposed at the AU4 check and adopted in AU4) and SB-44 (AU3; proposed at the AU3 check and adopted) overlap this subject: pointer to XF-60; the records share facts, not a finding, and each keeps its own subject (RESOLUTION 8.5); (corrected at resolution: RESOLUTION 4 (XF-60, SB-44), 8.5, 12 item 2) Draft wording: «proposed XF-60 (AU4 check; unresolved) and proposed SB-44 (AU3 check; unresolved) overlap this subject:» the facts here were established from the code by
  this writer. Cross-part view added: the same positivity idiom is used on every reached path and treats NaN and +inf
  oppositely.
- **Result and classification:** ISSUE (failure handling demonstrated by the code: an infinite price escapes as an
  exception on one path and silently leaves a trade open on another), with the occurrence UNKNOWN / NOT ESTABLISHED.
  KNOWN DEFECT considered, not given: (a) holds (the positivity tests are the mechanism for invalid prices); (b) holds
  for +inf by Decimal semantics; (c) not established (no source says non-finite values are handled, and their arrival
  is not established); (d) not established.
- **Severity or impact:** latent (needs a non-finite quote, fill or helper value); not minor (the hard kill is skipped
  on one route and a trade is left open on another).
- **Owner:** A11 (its tests at the call sites); A09 (PD-14 keeps its record); A04 (quotes and fills, contract).
- **Cross-reference:** P7-S118 points 3 and 15 (A-003, A-015); L1-085 (B-085, section 2.3); RQ-18, XF-25, XF-26,
  GT-01, SH-18; XF-60 (AU4) and SB-44 (AU3), both adopted (pointer to XF-60); LC-12. (corrected at resolution: RESOLUTION 4 (XF-60, SB-44), 8.5, 12 item 2) Draft wording: «proposed XF-60 and SB-44 (unresolved); LC-12.»
- **Depends on:** none.
- **Rama:** none needed for the facts.

##### LC-14 — Order-status sets written as literals differ between A11 modules and from the stored vocabulary; on the reached path OP's resting-exit set differs from OP's own terminal set (ISSUE, with the unreached modules labelled; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.2 (states as consumed), P7-S118 point 17; R-03, R-05, R-06, R-12 (A03 and A04 records;
  A11 side). Reached: OP (A10's file, A11 rows: the emergency exit's resting-exit cancel, AU2; the TGT-retry guard,
  AU2). Unreached: BEM, SBM (AU3), SEM (AU4).
- **Issue category (and categories examined):** consistency across components (primary); flow and state;
  intended against actual.
- **Intended behaviour and source:** IS-003 (OP L432-434): "Terminal order statuses — an order in one of these is
  no longer live ... Mirrors order_reconciler._TERMINAL_ORDER_STATUSES." IS-374 (KS L89-92, A13's): "SINGLE source
  for both the flatten's SELECT and its EXITING write-condition — they MUST agree." IS-398 (core/schema.sql
  L336-339, A03's comment): "OrderStateMachine.STATES is the write vocabulary; Kite "REJECTED" maps to FAILED in
  order_monitor and no raw broker strings reach this column."
- **Actual code path (970aabf):** stored vocabulary (A03's, as consumed): `CHECK (status IN ('PENDING','SUBMITTED',
  'OPEN','PARTIAL','COMPLETE','CANCELLED','FAILED','EXPIRED','UNKNOWN_IN_FLIGHT','TRIGGER_PENDING','TRIGGER
  PENDING'))` (core/schema.sql L343-346). OP `_TERMINAL_ORDER_STATUSES` = COMPLETE, CANCELLED, FAILED, EXPIRED,
  REJECTED (OP L435-437); OP's resting-exit cancel query `NOT IN ('CANCELLED','FAILED','EXPIRED','COMPLETE')` (OP
  L3835-3840). Unreached: BEM L409 `NOT IN ('CANCELLED', 'COMPLETE', 'REJECTED', 'FAILED')`; SEM `_SL_LIVE_EXCLUDE`
  (same four, L75) and `_RESTING_EXIT_EXCLUDE` (CANCELLED, FAILED, EXPIRED, COMPLETE; L76), never referenced, with the
  sets repeated inline at SEM L372 and L609; SBM live set `IN ('OPEN', 'TRIGGER PENDING', 'SUBMITTED', 'PENDING')`
  (SBM L153).
- **Actual behaviour and effective value:** FACT: "REJECTED" appears in OP's terminal set and in BEM's and SEM's
  exclusions although the stored vocabulary cannot hold it; EXPIRED is missing from BEM's and SEM-L75's exclusions;
  SBM's live set omits PARTIAL, UNKNOWN_IN_FLIGHT and the underscore TRIGGER_PENDING. INTERPRETATION: on the reached
  path the difference between OP's two sets is only the unstorable "REJECTED" (RQ-15 records the cancel query's
  omission); on the unreached modules an EXPIRED SL row would count as live for BEM and SEM, and a PARTIAL or
  TRIGGER_PENDING stop as absent for SBM.
- **Evidence and reasoning:** leads P7-S111 (as corrected at P7 CHECK); RQ-15 (AU2, as corrected), SB-23 and SB-26
  (AU3), XF-12 and XF-33 (AU4). Cross-part view added: no shared constant is used across the A11 modules, against the
  single-source rule that A13 states for its own sets (IS-374), and two sets name a status the vocabulary forbids
  (IS-398).
- **Result and classification:** ISSUE (consistency across components; FACT), with the BEM, SBM and SEM parts on
  unreached paths. KNOWN DEFECT considered, not given: (a) holds (the filters are mechanisms); (b) fails on the reached
  path ("REJECTED" cannot be stored, so OP's two sets select the same rows); (c) fails for BEM, SBM, SEM (unreached); (d) not reached ((b) fails on the reached path, (c) fails on the unreached ones) (added at check: AU7 check A, LC-14; RESOLUTION 3.5, 6 (AU7)).
- **Severity or impact:** latent for the unreached modules (needs construction); on the reached path no protective
  order, exit or stored status changes at the committed values, but the severity word "minor" is not used because the
  sets feed the detection of a live SL (BRIEF rule).
- **Owner:** A11 (its literals); A03 (the vocabulary, as consumed); A04 (the order state machine's mapping, contract).
- **Cross-reference:** P7-S118 point 17 (A-017); R-03 (B-112), R-05 (B-114), R-06 (B-115), R-12 (B-121); C-02
  (A03-17), C-07 (A03-34); RQ-15, SB-23, SB-26, XF-12, XF-33.
- **Depends on:** none.
- **Rama:** none needed for the facts.

##### LC-15 — The A11 exit paths size and judge one position from five different quantity sources and two order-state sources, and no A11 path reconciles them (ISSUE, with a MATCH part; disagreement in production UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.6 (G28; Q7 sub-question 2): every point where broker state and local state can diverge
  across the reached A11 exit paths: first placement (AU1), TGT retry, exit retry and emergency exit (AU2), exit-fill
  close (AU4), GTT recreate (AU5); A12's CHECK4 and G5b (pointers).
- **Issue category (and categories examined):** consistency across components (primary); flow and state; intended
  against actual; weakness.
- **Intended behaviour and source:** IS-018 (orders/cnc_gtt_monitor.py L5-6, module docstring; lead IS-018):
  "The BROKER GTT is the authority; ``gtt_state`` is the durable local mirror." IS-017 (CG L143-144): "the broker
  GTT is the authority; a lagging local mirror is healed by the reconcile". For the OP routes no source names which
  quantity or order-state source governs an exit; intent for them is not established.
- **Actual code path (970aabf):** quantity: first placement from the entry fill event's `qty_filled` (OP L2829-2831,
  parameter of the placement); TGT retry from `trades.qty_filled` (OP L2683); exit retry from the queued quantity (OP
  L3560); emergency exit from the broker net position through A04's `determine_close_direction`, with the argument as
  the fallback (OP L3886-3897); GTT recreate from the account's held quantity (CGM L531-534, L619-621); exit-fill close
  from the fill event's `filled_qty` (OP L2340-2341), closing the whole trade (lead XF-27). Order state: the TGT retry
  and the exit retry trust the table's SL row (OP L2690, L3536); A12's G5b consults the broker only after the table
  (lead P7-S060 (b), pointer). GTT state: CGM compares `gtt_state` with the broker list on A12's cadence (lead GT-40).
- **Actual behaviour and effective value:** FACT: five quantity sources for one position, and no A11 path compares
  the broker position with `trades.qty_filled` before it places. INTERPRETATION: after an external or A12 partial
  close (CHECK4 rewrites `qty_filled` from broker positions, ORC L2412-2416 per P7-S055 row 5, pointer) the emergency
  exit and CGM follow the broker while the TGT retry follows the row and a queued exit retry follows its own copy; the
  broker net is taken across products (lead RQ-16) and the held quantity is the account's, not the trade's (lead
  GT-10). MATCH part: on the GTT route the broker is the stated authority and CGM corrects the mirror from it, as
  IS-018 and IS-017 state. Whether the sources disagreed for any trade is UNKNOWN / NOT ESTABLISHED (A11-U-06).
- **Evidence and reasoning:** leads P7-S054, P7-S055, P7-S059, P7-S060 (as corrected at P7 CHECK), P7-S062; part
  records each covering one source on its own path: RQ-16 and RQ-17 (AU2: net across products; the positions-read
  fallback), XF-06 and XF-27 (AU4: net MIS quantity on SEM's path; a smaller fill closes the whole trade), GT-10 and
  GT-40 (AU5). Cross-part view added here: the sources differ by path, so one partial close leaves the reached paths
  acting on different quantities, and only the GTT route has a stated authority and a corrector.
- **Result and classification:** ISSUE (consistency across components and weakness: FACT for the sources,
  INTERPRETATION for the divergence after a partial close), with a MATCH part (the GTT route). KNOWN DEFECT considered,
  not given: (a) fails for the OP routes (no mechanism compares the sources); (b) not reached ((a) fails for the OP routes) (added at check: AU7 check A, LC-15; RESOLUTION 3.5, 6 (AU7)); (c) holds (a partial close is a handled
  case: CHECK4 exists for it); (d) not established (no OP-route intent found).
- **Severity or impact:** latent (needs a partial or external close, or a second product in the same symbol); not
  minor (an exit or protective order of the wrong size changes the broker position).
- **Owner:** A11 (its sources at each path); A04 (`determine_close_direction` and the positions read, contract;
  L1-051 A04 PR-13 keeps its record); A12 (CHECK4 and G5b, pointers); A09 (the release quantity, pointer).
- **Cross-reference:** STUDY 9.6; RQ-16, RQ-17, XF-06, XF-27, GT-10, GT-40; LC-11 (CHECK4); D-U-06 (section 2.2);
  section 2.6.5.
- **Depends on:** none.
- **Rama:** Rama's intent would be needed on which quantity an exit was meant to follow when the broker and the trade
  row differ (question Q-07, section 8).

##### LC-16 — A DELIVERY trade closed through an OP exit leg is costed as MIS and released as INTRADAY, while the GTT close of the same kind of trade uses CNC and DELIVERY (ISSUE, latent; a conflict between sources that the code resolves one way; KNOWN DEFECT considered, not given)
- **Area and flow:** STUDY 9.6 (G28), P7-S118 point 8: the exit-fill handler's product and intent (AU4) on the legs
  that a DELIVERY trade can carry in OP's fill map: the emergency exit's EOD leg after a GTT refusal (AU2, AU5), the
  TGT retry's day TGT after A12's adoption flag (AU2, AU5), a rehydrated row (FH-37, A10's, cited only); against CGM's
  GTT close (AU5). Committed: three enabled strategy files declare intent "DELIVERY" with protocol "LIMIT_TRIPLE"
  (config/strategies/positional_momentum_long.yaml L10-12, lead AU4 section 12 point 4) and `delivery_enabled: true`
  (SYS L155).
- **Issue category (and categories examined):** consistency across components (primary); intended against actual;
  logic and calculation (cost and release inputs); flow and state.
- **Intended behaviour and source:** IS-004 (OP L421-424, BL-10a): "order_protocol → broker product code, used to
  derive product for CostCalculator and intent for FundManager.release_used on exit. The trades table does not persist
  product/intent, so we recover them from the protocol cached on _FillEntry." IS-399 (OP L2326-2327): "Derive
  product/intent from the cached order_protocol. The trades table does not persist product; protocol is authoritative
  at fill time." IS-400 (CGM L570-571): "product is CNC by construction: this path only ever handles delivery GTT
  exits." The sources conflict once a DELIVERY trade uses LIMIT_TRIPLE: IS-004 and IS-399 make the protocol
  decide the product; IS-400 and the DELIVERY intent make it CNC. No source dates one against the other.
- **Actual code path (970aabf):** `_PROTOCOL_TO_PRODUCT` maps "LIMIT_TRIPLE" to "MIS" (OP L425-428); the exit-fill
  handler takes `product` from the fill entry's protocol, defaulting to "MIS", and `intent` from the product (OP
  L2328-2338), ignoring the fill entry's own `intent`. The emergency exit stores its orders row with
  `product = resolve(fill_entry.intent)` (OP L3964) and puts the EOD leg in the fill map with the entry's protocol (OP
  L3976-3984); the TGT retry puts its leg with the literal protocol "LIMIT_TRIPLE" (OP L2786-2794). CGM costs with
  `product="CNC"` and releases with intent DELIVERY (CGM L572-587).
- **Actual behaviour and effective value:** FACT: for a DELIVERY trade whose EOD or TGT leg fills through OP, the
  orders row carries the resolver's product for DELIVERY while the close is costed with "MIS" and released with intent
  "INTRADAY"; the same trade closed by its GTT is costed with "CNC" and released as DELIVERY. INTERPRETATION: the
  stored charges and the capital release of one trade depend on which path closed it; the release arithmetic is A09's
  (pointer). Reached at the committed configuration only after a GTT refusal on the fill path (lead GT-02), an A12
  adoption flag on a DELIVERY trade (lead GT-08, RQ-25) or a restart with such a leg stored; occurrence UNKNOWN / NOT
  ESTABLISHED (A11-U-02).
- **Evidence and reasoning:** leads P7-S056 (as corrected at P7 CHECK), P7-S063; RQ-25 (AU2: the TGT-only route has no
  protocol or DELIVERY test; its fill costed and released as MIS / INTRADAY), XF-53 (AU4: a protocol outside the map is
  costed as MIS with a WARNING; MATCH with the site's posture), GT-02 and GT-08 (AU5). Cross-part view added here: the
  emergency-exit route of a DELIVERY trade (AU5's refusal, AU2's exit, AU4's handler) meets the same derivation as
  RQ-25's route, and the two closes of one DELIVERY trade use different product and intent.
- **Result and classification:** ISSUE (a conflict between intent sources that the code resolves one way, by the
  protocol; FACT for the code, INTERPRETATION for the consequence). KNOWN DEFECT considered, not given: (a) holds (the
  protocol map is the mechanism); (b) holds (by dict semantics every LIMIT_TRIPLE leg gives "MIS"); (c) holds
  conditionally (DELIVERY trades are in the committed set; the leg needs a refusal, a flag or a restart); (d) fails
  (IS-004 and IS-399 state the protocol-derived product as the rule); the capital consequence's (b) and (d)
  are A09's, as P7-S063 records.
- **Severity or impact:** latent (needs a GTT refusal, an adoption flag or a restart with such a leg); not minor (the
  stored charges and the capital release change).
- **Owner:** A11 (the handler's derivation on A11 rows of OP); A10 (OP's file; the fill entry's fields); A09 (the
  release, pointer); A04 (the cost calculator and the resolver, contract); A12 (the adoption flag, pointer).
- **Cross-reference:** P7-S118 point 8 (A-008); RQ-25, XF-53, GT-02, GT-08; FH-37 (section 2.5); LC-15.
- **Depends on:** none (P7-S130's facts are the memory-only exit-retry queue, the adoption prepass and A12's overnight
  check, STUDY 19.1; this record rests on neither; AU5's listing of GT-02 and GT-08 under P7-S130 stays AU5's).
- **Rama:** Rama's intent would be needed on whether a delivery trade closed by a day order was meant to be costed and
  released as delivery (question Q-08, section 8).

##### LC-25 — The GTT close's compare-and-swap excludes EXITING, so a GTT fire on an EXITING delivery trade is treated as a duplicate: the gtt_state row is cleaned and nothing closes, costs or releases the trade on the A11 side (ISSUE; reach at the committed configuration NOT ESTABLISHED; KNOWN DEFECT considered, not given) (added at check: AU7 check C, proposed LC-25; RESOLUTION 4)
- **Area and flow:** STUDY 9.2 and 9.4 (states, idempotency), cross-part: AU5 (CGM `_finalize_gtt_exit`, the GTT close)
  against AU2 and AU4 (OP's EXITING write and OM's close) and A12 (CHECK1, the stuck-EXITING check; pointers); draft
  section 12 item 3 (open point) and LC-24 (MATCH).
- **Issue category (and categories examined):** consistency across components (primary); intended against actual; flow
  and state; failure handling.
- **Intended behaviour and source:** IS-411 (CGM L553-554, comment in the refused branch): "already finalised by
  another observer (or already terminal) — just ensure the gtt_state row is cleaned so it stops being reconciled.";
  IS-019 (core/state_store.py L2424-2428, `mark_trade_closed_gtt` docstring): "Returns True iff THIS call
  transitioned the row — a duplicate observer (postback + reconcile, 3.5e) gets False and MUST NOT double-release
  capital." (both HISTORICAL). The same fix family's other closes accept EXITING: OM L661 and SS L1818 (IS-405
  context, LC-19, LC-24).
- **Actual code path (970aabf):** CGM `_finalize_gtt_exit` L544-556: `if not self._store.mark_trade_closed_gtt(...)`
  (L552) -> `set_gtt_state_status(r["gtt_id"], "CLEANED", ...)` (L555) and `return f"gtt_exit_dup:{symbol}"` (L556),
  before the trade read, the costs, the release and PositionClosed (L558 onward); SS `mark_trade_closed_gtt`
  L2423-2437, predicate `AND status IN ('OPEN', 'PARTIAL')` (L2433). EXITING writers: OP `_mark_trade_exiting`
  L3817-3829 (calls L3894, L3960; no predicate); SEM L349-363 (not built); A13's flatten L1521-1557, which skips a
  trade whose ENTRY row's product is CNC (capital/kill_switch.py L1748-1760: "HARD_KILL flattens intraday only").
- **Actual behaviour and effective value:** FACT: for a trade whose status is EXITING, the GTT close's update matches no
  row, so CGM takes the duplicate branch: the `gtt_state` row becomes CLEANED and the call returns with no
  `trades` close, no cost record, no release and no PositionClosed; the trade stays EXITING. INTERPRETATION: the row
  is then outside the ACTIVE-row delivery exclusion that A12 applies (ORC L866), and the trade is ended only by A12
  (CHECK1's CLOSED_MANUAL, SS L1818, or the stuck-EXITING check after 30 minutes, ORC L955, L1524; pointers), so a
  system-owned GTT exit is recorded as a manual close. Reach: at the committed configuration no established route
  marks a delivery trade EXITING while its GTT is ACTIVE: A13's flatten skips CNC (above), SEM is not built (SYS
  L634), and OP's emergency exit would have to run for a trade that already holds an ACTIVE GTT (for example a failed
  `modify_gtt` of a cached GTT, CG L123-137); whether that arises is NOT ESTABLISHED. Occurrence UNKNOWN / NOT
  ESTABLISHED.
- **Evidence and reasoning:** draft section 12 item 3 (facts re-proved here, with the A13 route removed: see the AU7 check, section F,
  item 12.3); GT-22 (quotes the predicate only), GT-17 (closure axes on GTT closes), LC-01, LC-19, LC-24. The branch's
  own comment (IS-411) states that a refusal means another observer finalised the trade or the trade is terminal;
  an EXITING trade is neither, so the code's outcome differs from its stated premise (the common brief section 5:
  intended against actual).
- **Result and classification:** ISSUE (consistency across components: the GTT close's live set differs from OM's
  and CHECK1's; intended against actual on the refused branch). KNOWN DEFECT considered, not given: (a) holds (the
  compare-and-swap gate and the duplicate branch); (b) holds (for an EXITING row the update matches nothing by SQL
  semantics, every time); (c) not established (no source says CGM handles an EXITING trade, and no established
  committed route produces the case); (d) not reached. The committed route that would put a delivery trade in EXITING while its GTT is ACTIVE is NOT ESTABLISHED and is not asserted, so the record is never a KNOWN DEFECT on this evidence ("(c) not established", RESOLUTION 8.3). Adopted as an AU7 cross-part record and flagged for ChatGPT's review (RESOLUTION 4; RESOLUTION 14, Q3: adopted with every qualification); placed in AU7, not AU5, because it joins AU5's close with the EXITING writers of AU2 and AU4 (AU7 check H, H-2); GT-22 (AU5) carries a pointer to it (corrected at resolution: RESOLUTION 4, 12 item 2).
- **Severity or impact:** no severity word: the reach is not established, so "latent" is not supported on the
  evidence; where the case occurs it concerns the capital release, the costs and the closure record of a closed
  position (not minor).
- **Owner:** A11 (CGM's close; AU5's subject); A03 (the predicate as written, as consumed); A12 (CHECK1 and the
  stuck-EXITING check, pointers); A13 (its flatten's CNC scope, call and consequence only).
- **Cross-reference:** draft section 12 item 3; LC-24 (MATCH stands: a refused close is not a double close); LC-01;
  GT-22, GT-17 (AU5); D-U-04 (A11-U-04) unchanged.
- **Depends on:** none (P7-S130's facts are the memory-only queue, the adoption prepass and A12's overnight check;
  P7-S132 SQ1 concerns exits that A12 places).
- **Rama:** Rama's intent would be needed on whether a GTT fire on a trade already marked EXITING was meant to close it
  as a GTT exit. Rama's intent stays with Rama; no question is drafted or asked on this record (RESOLUTION 9.2) (corrected at resolution: RESOLUTION 9.2).

### 11.4 MATCH records

STATUS: DONE (LC-17 to LC-24)

Form: the common brief section 6 (short form). Every code fact re-proved at 970aabf by this writer; intent sources are
HISTORICAL (section 9). A MATCH row is written only where no part record covers the subject in full; elsewhere the
dispositions in section 2 point to the part records.

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; categories examined; owner; cross-reference |
|---|---|---|---|---|---|
| LC-17 | R-11 (A04 RD-07), A11 side; OIR A04-19 (C-12): whether any A11 code relies on the adapter's open-order list | IS-402 (ZA L1866, A04's): "Return all broker-side orders that are OPEN or TRIGGER PENDING."; its "Used by" list (ZA L1868-1872) names only order_reconciler checks | `git grep` (D-07) over the nine A11 files and OP, OM, FEE, LIM, CO for `get_open`, `open_order`, `.orders`, `"orders"` and `getattr(...order`: the only hits are OP L803 (`get_open_orders_for_rehydration`, a store method, FH-37), SEM L101, L232, L238 (`get_open_intraday_positions`, a store method), SEM L508 (`getattr(placed, ...)`) and CGM L264 (a GTT payload key); the non-test callers of `get_open_orders` are A12's reconciler through `broker_orders_fn` (main.py L3134 binds `broker_orders_fn=broker_adapter.get_open_orders` into A12's OrderReconciler, used by CHECK6, CHECK9 and CHECK8 through `self._broker_orders_fn`, ORC L958, L985, L1992-1999) and directly at ORC L4108; A12's MIS auto square-off (orders/mis_autosquareoff.py L628 and L999, A12's file, index L156); and A04's monitor (MON L122, whose second-source check reaches the adapter through its cache); no A11 caller (RESOLUTION 7.1 completes the check's list). (corrected at check: AU7 check A, LC-17; RESOLUTION 7.1) Draft wording: «the non-test callers of `get_open_orders` are A04's (MON L122) and A12's (orders/mis_autosquareoff.py L628, L999; ORC L4108).» The A11 code judges leg liveness from the orders table (OP L2690-2700, L3835-3840) | lead P7-S110 (CONFIRMED at P7 CHECK); searched in every form (the writer's brief section 2) | MATCH: no A11 decision rests on the filter's membership, so the A04 record has no A11-side consequence; categories examined: consistency across components, intended against actual; owner A04 (the filter), A12 and A04 MON (the callers); cross-reference B-120, C-12, LC-14 |
| LC-18 | R-17 and R-18 (A01 S-28, S-29), A11 side; STUDY 9.1: construction of the A11 objects | IS-010 (SYS L634): "false = StructureExitManager not constructed; zero pipeline change"; IS-011 (main.py L3804-3806): "Dormant unless structure_exit_enabled. Single SL owner — do NOT co-enable trailing_sl_enabled."; IS-403 (SYS L504): "SH13: false = all handlers no-ops; table stays empty"; IS-404 (main.py L3090-3092): "via ASYNC event subscribers — fully decoupled; can never block trade execution" | main.py builds ST (L2946), STM (L2973, `enabled=True` L2979), CG (L3027; hydrate L3039), OP (L3061), SR inside a try (L3093-3095), CGM (L3109), TRM (L3144) unconditionally, and SEM (L3817; start L3832) only under `if _struct_exit_on:` (L3807); `git grep` (D-07) of non-test *.py finds no constructor call of BreakevenManager (only its docstring, orders/breakeven_manager.py L65) or SLBreachMonitor. Reachability at the committed values: section 2.6, row "STUDY 9.1" | leads P7-S006, P7-S080 (CONFIRMED at P7 CHECK); A01 S-28 "Market data and exits" L2927-L2994 and S-29 "The order stack" L2996-L3155 (A01_AUDIT L521-522) | MATCH (construction as the A01 rows and the cited texts state; SEM unbuilt at `structure_exit_enabled: false`, ST built and dormant at `enabled: false`); the gap between `smart_tgt.enabled` and construction is SB-01 and FP-10 (not repeated); categories examined: intended against actual, flow and state; owner A01 (call sites), A11 (the objects); cross-reference B-126, B-127, LC-04 |
| LC-19 | R-03 (A03 H-09), R-26 (A03 H-28), R-35 (A03 R-25), A11 side: the terminal trigger and every A11 write of `trades.status` | IS-401 (core/schema.sql L272-276): "it forbids CHANGING status once the row is terminal, catching EVERY writer including any future raw SQL"; IS-405 (OM L676-680): "D-1: lost the finalize race (row already terminal) ... so capital is released exactly once. No status was written (0 rows) — nothing to undo, and trg_trades_terminal_status_guard is never tripped" | The trigger fires BEFORE UPDATE OF status from a terminal origin (core/schema.sql L291-299). Every A11 status write is an UPDATE: OM `close_trade` (A10's file, A11 row) with `status IN ('OPEN','PARTIAL','EXITING')` (OM L661); SS `mark_trade_closed_gtt` with `status IN ('OPEN','PARTIAL')` (SS L2433); OP L3823 and SEM L354 (raw, no predicate, LC-01); no A11 file inserts or deletes a trades row (lead P7-S111). The predicated writes exclude terminal rows, so they never meet the trigger; the raw writes catch its abort (OP L3826-3829, SEM L358-362) | leads P7-S009, P7-S011, P7-S021 (CONFIRMED at P7 CHECK), P7-S111 (as corrected) | MATCH on the A11 side (every A11 status write is within the trigger's UPDATE scope, and each abort is either excluded by a predicate or caught); the raw writes' missing predicate for non-terminal rows is LC-01's ISSUE (not repeated); categories examined: flow and state, failure handling, consistency across components; owner A03 (the trigger), A11 (its writes); cross-reference B-112, B-135, B-144, LC-01, D-U-11 |
| LC-20 | L1-012 (A02 K-12), A11 side; STUDY section 10 (H29): consumer-side floors, casts and fallbacks in A11 code | IS-406 (core/config_loader.py L1697-1700): the trail keys "must be a positive fraction < 1 (e.g. 0.005 for 0.5%, NOT 5 for 5%)"; IS-407 (SYS L488-490): "retry loop cadence"; "give up after 5 (position stays SL-protected)"; "nth retry waits base*2**(n-1): 30/60/120/240/480s" | TRM `max(1, int(...))` on the three numbers and `bool()` (TRM L78-81); STM `max(1, max_modify_failures)` (STM L107); SEM `float(getattr(..., fallback))` and `bool(getattr(...))` (SEM L125-134); CG `float()` and `bool()` (CG L74-76); SR `list(price_bands or [])` (SR L109); OP `getattr(..., "enabled", False)` (OP L1746-1750). At the committed values (SYS L204-206, L487-490, L635-646) each cast or floor returns the committed value unchanged (INTERPRETATION, Python semantics) | leads P7-S064 (as corrected), P7-S065, P7-S066 (CONFIRMED at P7 CHECK) | MATCH at the committed values (no floor or fallback changes an effective value); the unvalidated cases stay with the part records: SB-40 (STM's unvalidated limit), XF-15 (SEM's buffers accept negatives), FP-10 and SB-01 (the `enabled` fallback's key); categories examined: intended against actual, logic (casts and floors), consistency across components; owner A02 (definitions), A11 (its reads); cross-reference B-012, B-129, section 2.6.1 |
| LC-21 | L1-013 (A02 K-21) and R-01 (A02 T-07), A11 side: fraction or percentage at each A11 consumer of a `*_pct` key | IS-406 (as above); IS-408 (SYS L204, L643): "limit = trigger ± 0.5%"; "arm trailing once price moves this fraction toward target (0.5%)" | Fractions on reached paths: `sl_limit_offset_pct`, `gtt_sl_limit_offset_pct`, `emergency_exit_buffer_pct` through PM's helpers (lead P7-S067: PM L150-152, L209-212, L249-251), and the STM trail keys (lead P7-S067: STM L507-526; STM recovered rows only). Percentages only on unreached SEM (`/ 100.0`, lead P7-S067: SEM L287, L526-528) and BEM (lead P7-S067: BEM L248). Committed magnitudes agree with each consumer's unit (0.005 = 0.5 %, 0.03 = 3 %, 0.01 = 1 %) | leads P7-S064, P7-S067 (CONFIRMED at P7 CHECK); SB-40, GT-48, RQ-41, XF-15 | MATCH on the reached A11 consumers (each applies the unit its key's comment states); SEM's percent keys carry no unit in their comments (SYS L635-636) and are unreached; the naming difference across keys stays A02's (K-21, T-07); categories examined: logic and calculation (units), intended against actual, consistency across components; owner A02, A11; cross-reference B-013, B-110, section 2.6.1 |
| LC-22 | R-08 (A04 CL-17) and R-39 (A04 CS-18), A11 side: the adapter at A11's call sites | IS-409 (BEM L74; SEM L100): "adapter: Any,        # ZerodhaAdapter with .modify_order()"; "adapter: Any,            # ZerodhaAdapter: modify_order/cancel_order/get_quote/get_positions/place_order" | The A11 constructors take the adapter untyped (BEM L74, SEM L100, STM L88 `adapter,`); main.py passes the one Zerodha adapter (lead P7-S112). Every adapter method A11 calls exists on it: `place_order` ZA L494, `place_gtt` L702, `modify_gtt` L756, `get_gtts` L932, `delete_gtt` L947, `get_holdings` L967, `cancel_order` L1021, `modify_order` L1084, `get_positions` L1221, `get_quote` L1730, `get_quote_raw` L1808, `get_trades` L1828 | lead P7-S112 (as corrected at P7 CHECK) | MATCH (each call names a method the passed adapter defines; the absence of an interface is A04's CL-17, not changed); categories examined: consistency across components, intended against actual; owner A04 (the adapter contract), A11 (its call sites); cross-reference B-117, B-148, section 2.6.5 |
| LC-23 | L1-063 to L1-066 (A05 FB-01, FB-02, FB-07, FB-14), A11 side: readers of the F&O ban list | IS-410 (scripts/fetch_fno_ban.py L30-31, A05's): "The ban list currently has NO runtime consumer that gates NSE-EQ entries (is_symbol_fno_banned() is referenced only by tests)." | `git grep` (D-07), case-insensitive, of `fno` and `banned` in the nine A11 files and OP, OM, FEE, LIM: no match (exit status 1) | lead P7-S109 (CONFIRMED at P7 CHECK) | MATCH (no A11 entry-side or exit decision reads the list, as IS-410 states; the four A05 records keep their classifications, FB-07 stays UNKNOWN); categories examined: intended against actual; owner A05; cross-reference B-063 to B-066 |
| LC-24 | STUDY 9.4 (E20), cross-part: one close and one capital release per trade across the three close paths (exit fill AU4, GTT close AU5, A12's CHECK1 pointer) | IS-405 (as above); IS-013 (OP L2380): "Double-close (e.g. OCO race): DB already CLOSED, capital already released."; IS-411 (CGM L553-554): "already finalised by another observer (or already terminal) — just ensure the gtt_state row is cleaned" | Each close is a compare-and-swap from a live set to a terminal status: OM L661 (`OPEN, PARTIAL, EXITING`), `won = cur.rowcount == 1` L674, ValueError mapped to a return before the release at OP L2379-2385; SS L2433 (`OPEN, PARTIAL`), with the duplicate branch writing CLEANED and returning before CGM's release (CGM L552-556); A12's CHECK1 write SS L1813-1818 (`OPEN, PARTIAL, EXITING`; pointer). Each predicate excludes the other two's terminal outcome (INTERPRETATION, SQL semantics) | leads P7-S022, P7-S034 row 3, P7-S040 (CONFIRMED at P7 CHECK); FP-21, FP-22 (AU1: the first placement single per ENTRY event); GT-16 (AU5) | MATCH (at most one terminal close, one release and one PositionClosed per trade from these paths, as the three texts state); the GTT predicate's live set omits EXITING (SS L2433 against OM L661 and SS L1818), so an EXITING trade is refused by the GTT close and CGM's duplicate branch cleans the row (CGM L552-556); no part record names this difference (GT-22 quotes the predicate only), and it is left as an open point for Claude (section 12, item 3), not classified here; the paths that are not idempotent are LC-02; categories examined: flow and state, consistency across components, failure handling; owner A11 (OP and CGM closes), A10 (OM's file), A12 (CHECK1, pointer), A03 (the predicates' store); cross-reference LC-02, D-U-04 |

### 11.5 Handoffs to other topics

STATUS: DONE

What A11 hands to or cites from each topic; nothing in any other topic's records or Open Issues Register entries is
changed, reclassified, answered or closed. The full crossing list is section 2.6.5.

| Topic | Their ID(s), if any | What A11 hands or cites |
|---|---|---|
| A01 | C14, C15 (L1-002, L1-003); S-28, S-29 (R-17, R-18); C20 (cited); M2 A05 CA-10's call sites | The A11 effects of the start-up and shutdown order (LC-04, LC-06, LC-07; section 2.6.3); the signal-handler placement and the unguarded late steps are A01's (cited, not changed) |
| A02 | K-12, K-21, T-07, K-47 (L1-012, L1-013, R-01, R-20) | A11's reads, floors, casts and units per key (section 2.6.1; LC-20, LC-21); the definitions and key names stay A02's |
| A03 | H-09, H-28, R-01, R-09, R-25, R-42 (R-03, R-26, R-05, R-06, R-35, R-36); OIR A03-03, A03-17, A03-22, A03-30, A03-31, A03-33, A03-34, A03-36, A03-37, A03-38 | A11's own writes, reads and predicates on `trades`, `orders` and `gtt_state` (LC-01, LC-14, LC-15, LC-19, LC-24); the GTT close's trades predicate as consumed (SS L2433, `AND status IN ('OPEN', 'PARTIAL')`; LC-25) (added at check: AU7 check F.5, A03; RESOLUTION 4); the trigger, the CHECK constraints and the store methods stay A03's |
| A04 | CG-12, CL-17, RD-07, MO-25, CS-18 (L1-054, R-08, R-11, R-12, R-39); OIR A04-17, A04-19, A04-20, A04-26 | The adapter calls and arguments at A11's call sites (LC-22), the absence of any A11 `get_open_orders` caller (LC-17), the status sets A11 copies (LC-14), the rate limiter's abort as A11 meets it (LC-07); the adapter, the monitor, the limiter and the mapping stay A04's |
| A05 | FB-01, FB-02, FB-07, FB-14, XC-04, IN-09, CA-10 (L1-063 to L1-067, R-14, M2); OIR A05-02, A05-12 to A05-14, A05-20 to A05-22, A05-55 | No A11 reader of the F&O ban list (LC-23); A11's tick getters, quote keys and literals (LC-12); the feed's callback isolation as A11 relies on it (section 2.6.2); IN-09 stays UNKNOWN |
| A06, A07 | OIR A06-08 (C-23) | No direct crossing: A11 receives a trade only through A10's fill handling |
| A08 | OIR A08-22, A08-31 (C-24, C-25) | SEM's import of `_strong_close` and its zone reads (unreached); pointers to AU4's XF-44 and XF-17 |
| A09 | PD-14, PD-03 (L1-085, M2) | The exit callers' handling of non-finite prices (LC-13) and the rounding implementations A11 uses (LC-12); the release arithmetic and FH-36's formulas stay A09's (cited only) |
| A10 | AX-10, AL-10 (R-54, R-16 added side); FH-36, FH-37, FH-38 | The receiving side of the filled entry (LC-05, LC-16; section 2.6.5 A10 row); FH-37 cited only (section 2.5); the entry side and the rebuild stay A10's |
| A12 | the fourteen handoff points (lead P7-S044); P7-S132 SQ1 | CHECK9's guard against A11's emergency-exit row (LC-09), the adoption flag and TRM's first attempt (LC-10), CHECK4 and CHECK1 on A11 trades (LC-11) (CHECK1 ends a trade that A12's exit closed before a restart only: after a restart, A12 'EOD' and G5b 'SL' rows still non-terminal are rehydrated by FH-37 and close the trade through OP's exit-fill handler, LC-11 as corrected), CHECK1 and the stuck-EXITING check ending an EXITING delivery trade whose GTT close was refused (LC-25) (added at check: AU7 check F.5, A12; RESOLUTION 4, 5.7), the stuck-EXITING check (LC-01), the GTT reconcile call sites and their discarded result (section 2.6.4 row 7); A12's decisions stay A12's |
| A13 | none | The hard kill after the emergency exit and its shutdown-window route (LC-07), A13's conditional EXITING write as the comparison source (LC-01); the hard kill's flatten skips a trade whose ENTRY product is CNC (capital/kill_switch.py L1748-1760, IS-499), so it is no route to an EXITING delivery trade (LC-25, reach) (added at check: AU7 check F.5, A13; RESOLUTION 4); the kill switch stays A13's |
| A14 | none | Whether A11's logged-only failures reach the operator (LC-08; O-02); the alert watcher relays `.flag` sentinel files by SMTP e-mail, not log lines to Telegram (IS-502) (added at check: AU7 check F.5, A14; RESOLUTION 6 (AU7)) |
| A15 | OIR A03-36, A03-37's A15 side (pointers) | Readers of A11 state; the logger as the final destination of A11's escaping errors (LC-08) |
| A16, A17, A19, A20 | none | No crossing relied on (section 2.6.5) |
| A18 | none | Its runners stop before STM at shutdown (section 2.6.3); nothing relied on |

### 11.6 Totals

STATUS: DONE

| Measure | Count | Detail |
|---|---|---|
| Records | 25 (corrected at resolution: RESOLUTION 4, 13; recomputed at assembly; draft wording: «24») | LC-01 to LC-25 (LC-25 added at check: AU7 check C, proposed LC-25; RESOLUTION 4); no ID reused or renumbered; counted by tools/counts.py over the assembled section 11 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «LC-01 to LC-24; no ID reused or renumbered») |
| ISSUE | 17 (corrected at resolution: RESOLUTION 4, 13; recomputed at assembly; draft wording: «16») | LC-01 to LC-16 and LC-25; with MATCH parts: LC-01, LC-02, LC-03, LC-06, LC-08, LC-11, LC-12, LC-15; LC-16 is a conflict between sources that the code resolves one way; LC-05's ISSUE rests on a code-demonstrated weakness and a conflict between sources (AU7 check A, LC-05; RESOLUTION 5.6); runtime parts kept UNKNOWN / NOT ESTABLISHED inside LC-02, LC-05, LC-07, LC-13, LC-15, and LC-25's reach at the committed configuration NOT ESTABLISHED (corrected at resolution: RESOLUTION 4, 5.6, 13; recomputed at assembly; draft wording: «LC-01 to LC-16; with MATCH parts: LC-01, LC-02, LC-03, LC-06, LC-08, LC-11, LC-12, LC-15; LC-16 is a conflict between sources that the code resolves one way; runtime parts kept UNKNOWN / NOT ESTABLISHED inside LC-02, LC-05, LC-07, LC-13, LC-15») |
| UNKNOWN / NOT ESTABLISHED records | 0 | the allocated UNKNOWN items stay UNKNOWN in section 2.2 (14 items and the H34 list), with no separate record needed beyond the ISSUE records named there |
| MATCH | 8 | LC-17 to LC-24 |
| KNOWN DEFECT (provisional) given | 0 | none |
| KNOWN DEFECT contested | 0 | none |
| KNOWN DEFECT considered and not given | 16 (corrected at resolution: RESOLUTION 4, 13; recomputed at assembly; draft wording: «15») | LC-01 to LC-07, LC-09 to LC-16, LC-25 (each record states which conditions hold and which fail; the condition lists of LC-04, LC-06, LC-10, LC-12, LC-14 and LC-15 completed at check, AU7 check A; RESOLUTION 3.5) (corrected at resolution: RESOLUTION 3.5, 4, 13; recomputed at assembly; draft wording: «LC-01 to LC-07, LC-09 to LC-16 (each record states which conditions hold and which fail)») |
| KNOWN DEFECT not considered ((a) fails, no mechanism) | 1 | LC-08 |
| Severity words used | "latent" | with its basis in LC-01 (the non-terminal case), LC-04, LC-05 (the failed entry-cancel branch only; a stop that skips `_shutdown` is not latent: AU7 check A, LC-05 (2); RESOLUTION 5.6), LC-07, (corrected at resolution: RESOLUTION 5.6, 13; recomputed at assembly; draft wording: «with its basis in LC-01 (the non-terminal case), LC-04, LC-05, LC-07,») LC-09, LC-10, LC-11 (the CHECK4 case), LC-12, LC-13, LC-14 (the unreached modules), LC-15, LC-16; LC-25 carries no severity word (its reach is not established, so "latent" is not supported; not minor where the case occurs) (added at check: AU7 check C, proposed LC-25; RESOLUTION 4); "minor" is given to no record (where it is withheld the record states why, the common brief section 5) |
| Slice section A (points) | 18 of 18 | CONFIRMED 15 (A-003 with an EXTENDED part, LC-13), NARROWED 3 (A-010, A-013, A-018), CORRECTED 0, EXTENDED alone 0 |
| Slice section B (inherited, primary) | 29 of 29 | each with its A11 side and record or pointer (section 2.3); plus 2 added sides (B-028, B-125; disposition in AU4) |
| Slice section C (Open Issues Register) | 29 of 29 | C-01 to C-25 with an A11-side disposition (record or pointer); C-b1 to C-b4 reference only |
| Slice section D (UNKNOWN items) | 14 of 14 | all kept UNKNOWN / NOT ESTABLISHED; H34 list P7-S116 and P7-S117 |
| Slice section E (functions) | 0 of 0 | none allocated (section 2.4) |
| Slice section F (FH rows) | 1 of 1 | FH-37 cited only (D-49, D-52 D1), citing records LC-05, LC-03, LC-16 |
| Slice section G (STUDY coverage) | 14 of 14 | STUDY 9.1 to 9.7, sections 10 to 14, the 135 statements, EV-HO |
| Slice section H (STUDY section 19) | 3 of 3 | P7-S129 (OPEN FOR RAMA line), P7-S131, P7-S119 |
| All slice lines | 108 of 108 | one row each in section 2 (keys checked against inputs/allocation/AU7_ALLOCATION.txt) |
| E-IDs with an outcome | 0 | none allocated |
| FH rows / branches with an outcome | 1 row (one branch: the rebuild of SL, TGT and EOD legs relied on) | FH-37 |
| Records depending on OPEN FOR RAMA items | 4 (corrected at resolution: RESOLUTION 5.8, 13; recomputed at assembly; draft wording: «3») | LC-03 (P7-S130, GTT-route MATCH part), LC-06 (P7-S130, the queued-exit-retry clause as it affects a DELIVERY trade only; added at check: AU7 check A.2, LC-06; RESOLUTION 5.8), LC-07 (P7-S132 SQ2), LC-11 (P7-S132 SQ1, A12-placed-exit part); LC-25: none (corrected at resolution: RESOLUTION 5.8, 9.1, 13; recomputed at assembly; draft wording: «LC-03 (P7-S130, GTT-route MATCH part), LC-07 (P7-S132 SQ2), LC-11 (P7-S132 SQ1, A12-placed-exit part)») |
| Intent sources | 54 cited by the writer; 13 added at the check (corrected at resolution: RESOLUTION 6 (AU7), 13; recomputed at assembly; draft wording: «54») | IS-371 to IS-414; IS-411 to IS-504 (AU7 check D; their IS numbers are in the intent-sources file, section 6) (corrected at resolution: RESOLUTION 6 (AU7), 13; recomputed at assembly; draft wording: «IS-371 to IS-414») |
| Draft questions for Rama | 8 | Q-01 to Q-08 |
| Records observations | 4 | O-01 to O-04 |
| Scope notes and open points | 9 | section 12 |
| Consolidated tables | 5 | 2.6.1 (24 key rows), 2.6.2 (10), 2.6.3 (17 start-up, 8 shutdown, 11 restart), 2.6.4 (14), 2.6.5 (19 topics) |

### 11.7 Could not establish

STATUS: DONE

Both legacy machines are terminated and no runtime evidence is in scope (plan REV1 section 5.1); every item below is
UNKNOWN / NOT ESTABLISHED and no statement here says that a path did or did not run in production.

| # | What static evidence cannot decide | Why | Records |
|---|---|---|---|
| 1 | The production configuration of every A11 key and switch | only the committed file is evidence (FACT about the file) | D-U-01; section 2.6.1 |
| 2 | Whether any DELIVERY entry, LTP-validation error, exit retry, emergency exit, hard kill or A12 adoption occurred | occurrence is a runtime fact | D-U-02; LC-10, LC-16 |
| 3 | Whether two A11 paths (or an A11 path and A12's reconciler) ever interleaved on one trade inside the windows the code permits | thread timing and broker latency are runtime facts | D-U-03; LC-02, LC-09, LC-10 |
| 4 | How the broker treated a repeated, crossing or late action (a cancel after a fill, a second TGT, a modify on a filled order) | the broker's and the SDK's answers are not in the repository | D-U-04, D-U-14; LC-02, LC-03 |
| 5 | Whether a stop or a start-up left any item of section 2.6.3 (a broker order with no row, a working ENTRY leg, a queued retry, an EXITING trade) | no surviving runtime record | D-U-08; LC-03, LC-04, LC-05, LC-06 |
| 6 | Whether the order bucket was empty while a protective placement waited between the shutdown event and the monitor's stop | the limiter's state is a runtime fact | LC-07 (depends on P7-S132 SQ2) |
| 7 | How long the synchronous A11 work held the order monitor's poll thread | durations are runtime facts (R-16 A10 AL-10 stays UNKNOWN) | D-U-07; section 2.6.2 row 1 |
| 8 | Whether anything outside the process watched the log files to which A11's final handlers write | the log consumers are outside the repository's runtime evidence (A14's and A15's, pointers) | D-U-09; LC-08 |
| 9 | Whether a NaN, infinite, zero or unknown-symbol value ever reached an A11 call site | quote and fill values are runtime facts | D-U-10; LC-12, LC-13 |
| 10 | Whether the production database carried the committed trigger and CHECK constraints | the deployed schema is not evidence | D-U-11; LC-19 |
| 11 | Whether more than one ENTRY or accepted SL row existed for a trade | row multiplicity is a runtime fact; no constraint forbids it | D-U-17 |
| 12 | The intended single rule for a symbol missing from the instrument cache | no intent source states it (R-14 A05 IN-09 stays UNKNOWN) | B-123; LC-12 |
| 13 | Which disagreement between broker and local quantity or order state arose for any trade | a runtime fact | D-U-06; LC-15 |
| 14 | Whether any committed route marks a delivery trade EXITING while its GTT is ACTIVE | not established statically: A13's flatten skips CNC (capital/kill_switch.py L1748-1760); SEM is not built (SYS L634); OP's emergency exit on such a trade needs a prior failure on a trade already holding a GTT | LC-25 (added at check: AU7 check F.7; RESOLUTION 4) |

### 11.8 Draft questions about intent for Rama (NOT asked)

STATUS: DONE (Q-01 to Q-08)

Nothing here is asked or raised; each question is tied to a record and decides nothing.

| ID | Question (plain wording) | Record |
|---|---|---|
| Q-01 | When the emergency exit (and, if it were switched on, the structure exit) marks a trade as "exiting", was that mark meant to apply only while the trade is still open, as the kill switch's own mark does? | LC-01 |
| Q-02 | Were the different ways a position can be exited (stop or target fill, the emergency exit, the target retry, the exit retry, the GTT monitor) meant to coordinate so that only one of them acts on a trade at a time? | LC-02 |
| Q-03 | If the process stops just after the broker accepts a protective or closing order but before the system records it, how was that order meant to be found again on the next start? | LC-03 |
| Q-04 | If an entry order is still working when the process stops and fills after the restart, was the system meant to place its stop and target at that point? | LC-05 |
| Q-05 | Were failures that the system only writes to its log files (for example a fill that could not close a trade) meant to reach you as an alert? | LC-08 |
| Q-06 | When the first target retry finds no stop yet (for example while a recovery stop is still being placed), was the retry meant to wait and try again rather than give up? | LC-10 |
| Q-07 | When the broker shows a different position size from the system's own trade record (for example after a partial close), which of the two was an exit or a new stop meant to follow? | LC-15 |
| Q-08 | When a delivery (overnight) trade is closed by a same-day order instead of its GTT (for example by the emergency exit), was its cost and the money it frees meant to be counted as delivery or as intraday? | LC-16 |

### 11.9 Intent sources cited

Sources added at the check (AU7 check, section D; HISTORICAL legacy texts, IS-503 a test's stated expectation only and IS-504 an approved project record; their words are in the intent-sources file; each is listed with the records it bears on): IS-411 and IS-019 (LC-25; LC-24), IS-496 (LC-25; LC-16, context: OP's exit-fill close of a DELIVERY trade is a second path, contrary to this text), IS-497 (LC-06: its MATCH part and the basis of its ISSUE; LC-04, context), IS-498 (table 2.6.1 row 13; SB-30, consistent), IS-016 (table 2.6.1 row 4; STALE against SYS L155 `delivery_enabled: true`), IS-499 (LC-25, reach; section 5, A13 row), IS-500 and IS-501 (LC-05: the two conflicting sources of its ISSUE), IS-015 (LC-11: the restart limit), IS-502 (LC-08; section 5, A14 row), IS-503 (LC-25; LC-24), IS-504 (LC-06; A01's record, not changed). The corrections to cited sources (AU7 check D, corrections 1 to 7) are applied in the rows of IS-371, IS-373, IS-386, IS-393 and IS-003 below, in section 1.3 (IS-414's line range) and in table 2.6.1 row 13 (added at check: AU7 check D, F.9; RESOLUTION 6 (AU7))

STATUS: DONE (IS-371 to IS-414)

All legacy intent sources are HISTORICAL; code is never an intent source for itself.

| Local ID | Source (file:lines at 970aabf, or record) | Quoted words | Cited by |
|---|---|---|---|
| IS-371 | capital/kill_switch.py L1526-1531 (L1532 continues) (corrected at check: AU7 check D, correction 2; AU7 check F.9; RESOLUTION 6 (AU7)) Draft wording: «capital/kill_switch.py L1526-1532» (A13's file; M-C8 docstring of `_mark_trade_exiting`) | "M-C8: the write is CONDITIONAL on the trade still being live. ... An unconditional write would clobber whatever the fill thread had already advanced the trade to (e.g. CLOSED) and resurrect a finished trade as EXITING. Conditioning on the live set makes the losing side of the race a clean no-op instead." | LC-01 |
| IS-372 | orders/order_placer.py L3818-3819 (docstring of `_mark_trade_exiting`) | "FIX-190 (Bug A): mark a trade EXITING (best-effort) so a concurrent flatten path does not re-select and double-sell it." | LC-01 |
| IS-373 | orders/structure_exit_manager.py L350 | "Mark the trade EXITING (mirror kill_switch.py:956-963). Returns success." STALE: KS L954-964 at 970aabf is KS9's persist-first docstring and a store transaction; the EXITING write is KS L1521-1557, now conditional (L1540) (added at check: AU7 check D, correction 1; RESOLUTION 6 (AU7)) | LC-01 |
| IS-012 | core/schema.sql L155-157 | "FIX-179 (v29): EXITING — transitional state set by kill_switch hard_kill while a MARKET exit is in flight (before the fill handler / reconciler closes the row)." | LC-01 |
| IS-374 | capital/kill_switch.py L89-93 | "M-C8: trade statuses the flatten treats as live. SINGLE source for both the flatten's SELECT and its EXITING write-condition — they MUST agree." | LC-01 |
| IS-375 | orders/order_placer.py L1771-1772 (docstring of `_on_order_filled`) | "Called from order_monitor's poll thread; must be thread-safe (OP8)." | LC-02 |
| IS-376 | orders/order_placer.py L3045-3046 | "OP-AR1 (atomic registration): _fill_map insert FIRST, track() SECOND for each leg." | LC-02, LC-03 |
| IS-377 | orders/order_placer.py L444-449 (H-3 comment above `_EXIT_RETRY_TTL_SEC`) | "a fire delayed past it means the feed was silent for minutes, by when G5b (~15-30s recovery SL) + the reconciler duplicate-exit/CHECK defense have already protected the position — so a stale entry is dropped, not placed." | LC-02 |
| IS-017 | orders/cnc_gtt.py L143-144 | "SLICE2.5-P2: persist to the durable gtt_state (best-effort — the broker GTT is the authority; a lagging local mirror is healed by the reconcile)." | LC-03 |
| IS-378 | main.py L1627 (docstring of `_shutdown`; A01's file) | "Reverse-order shutdown (MAIN15)." | LC-04, LC-06 |
| IS-379 | orders/smart_tgt_manager.py L163-164 | "ST8: Startup recovery -- reads smart_tgt_state table and repopulates _tracked. Runs optional LTP check per recovered trade." | LC-04 |
| IS-380 | core/state_store.py L1050-1054 (docstring of `get_open_orders_for_rehydration`; A03's file) | "B.1 (2026-04-25): ... Without those columns a non-terminal exit fill landing post-restart would dispatch to a missing _fill_map entry and silently fail to close the trade." | LC-05 |
| IS-381 | broker/order_monitor.py L388-396 (A04's file) | "Audit #21: reload _watched from persisted non-terminal orders. ... this method simply restores fill-polling." | LC-05 |
| IS-382 | orders/order_placer.py L1779 | "# Not our trade (could be from another component or already handled)" | LC-05 |
| IS-008 | main.py L1628 (A01's file) | "FIX-060: Set shutdown event FIRST so rate limiter aborts immediately" | LC-06, LC-07 |
| IS-383 | core/events.py L348 (docstring of `EventBus.shutdown`) | "Shut down all async executor threads. Call at process exit." | LC-06 |
| IS-384 | orders/order_placer.py L2921 | "# All other errors: attempt emergency market exit, then hard_kill" | LC-07 |
| IS-385 | core/logger.py L32-33 | "What This Module Does NOT Do: - Does not send alerts (handled by alerts/telegram_notifier.py)" | LC-08 |
| IS-386 | orders/order_reconciler.py L4088-4089 (A12's file) | "Log CRITICAL with grep tag ``CO_SL_DRIFT_DETECTED`` (alert_watcher relays to Telegram)." Mischaracterised: the watcher reads `.flag` sentinel files written by alerts/critical.py and sends each by SMTP e-mail, so the text is wrong on the source and on the channel (scripts/alert_watcher.py L5-8; IS-502) (added at check: AU7 check D, correction 3; RESOLUTION 6 (AU7)) | LC-08 |
| IS-387 | alerts/critical.py L65 (A14's file) | "Write an atomic sentinel .flag file for a CRITICAL alert (CR2, CR3)." | LC-08 |
| IS-388 | orders/order_reconciler.py L2884-2885 (A12's file) | "FIX-155: Guard against cascade — skip if emergency exit already pending for this trade (paper-mode timing race)." | LC-09 |
| IS-389 | orders/order_reconciler.py L4458-4459 (A12's file) | "4) Owe a TGT -> flag TGTRetryManager. The SL comes from G5b THIS cycle (recovery runs as a prepass, before the G5b loop)." | LC-10 |
| IS-020 | orders/order_placer.py L2687-2689 | "Guard 1: the SL must still be standing. A retry must NEVER leave a naked TGT — a TGT fill with no SL is an unprotected reverse. If the SL is gone the reconciler (CHECK9 / G5b) owns recovery, not this path." | LC-10 |
| IS-390 | config/system_config.yaml L490 (comment) | "backoff_base_sec: 30 # nth retry waits base*2**(n-1): 30/60/120/240/480s" | LC-10 |
| IS-391 | orders/order_reconciler.py L2355-2356 (A12's file) | "FIX-148 (A3): position/order side — update qty_filled, cancel stale SL/TGT (G5b re-places at the reduced qty on the next cycle), Telegram alert." | LC-11 |
| IS-392 | core/state_store.py L1798-1800 (A03's file) | "Called by order_reconciler CHECK 1 when broker position is gone but the local trade is still live — indicating a manual broker close, an SL-hit not relayed to the system" | LC-11 |
| IS-393 | orders/order_placer.py L403-404 | "EOD is reserved for eod_squareoff-originated tracks; it is a valid value today even though eod_squareoff does not currently populate _fill_map." True for the live map before a restart only: FH-37 rehydrates non-terminal EOD rows after a restart (OP L818-832, cited only), and IS-015 states that the EOD fill flow closes the trade (added at check: AU7 check D, correction 5; RESOLUTION 5.7) | LC-11 |
| IS-394 | orders/price_math.py L4 (A09's file) | "Single source of truth for SL and target price calculations." | LC-12 |
| IS-395 | orders/order_placer.py L4027 | "FIX-181: instrument tick for `symbol`; falls back to DEFAULT_TICK." | LC-12 |
| IS-396 | broker/slippage_engine.py L35 (A04's file) | "Does not handle live mode." | LC-12 |
| IS-397 | orders/order_placer.py L4046 (docstring of `_fetch_ltp`) | "Best-effort: returns None on any error or if no adapter/positive LTP." | LC-13 |
| IS-003 | orders/order_placer.py L432-434 | "Terminal order statuses — an order in one of these is no longer live (Task: TGT-retry idempotency guard checks this to detect an already-live TGT). Mirrors order_reconciler._TERMINAL_ORDER_STATUSES." Itself inexact, a contradictory source: OP's set (OP L432-437) has five values including REJECTED, ORC L108-110 has four without it (added at check: AU7 check D, correction 4; RESOLUTION 6 (AU7)) | LC-14 |
| IS-398 | core/schema.sql L336-339 (A03's comment on orders.status) | "O2 (v25): OrderStateMachine.STATES is the write vocabulary; Kite "REJECTED" maps to FAILED in order_monitor and no raw broker strings reach this column." | LC-14 |
| IS-018 | orders/cnc_gtt_monitor.py L5-6 (module docstring) | "The BROKER GTT is the authority; ``gtt_state`` is the durable local mirror." | LC-15 |
| IS-004 | orders/order_placer.py L421-424 (BL-10a comment above `_PROTOCOL_TO_PRODUCT`) | "BL-10a: order_protocol → broker product code, used to derive product for CostCalculator and intent for FundManager.release_used on exit. The trades table does not persist product/intent, so we recover them from the protocol cached on _FillEntry. Keep in lockstep with order_reconciler._PRODUCT_TO_INTENT." | LC-16 |
| IS-399 | orders/order_placer.py L2326-2327 (comment in the exit-fill handler) | "Derive product/intent from the cached order_protocol. The trades table does not persist product; protocol is authoritative at fill time." | LC-16 |
| IS-400 | orders/cnc_gtt_monitor.py L570-571 (comment in the GTT close) | "product is CNC by construction: this path only ever handles delivery GTT exits." | LC-16 |
| IS-401 | core/schema.sql L272-276 (A03's comment on the terminal-state trigger) | "The trades.status CHECK above validates the value SET, not TRANSITIONS ... This trigger is the data-layer keystone: it forbids CHANGING status once the row is terminal, catching EVERY writer including any future raw SQL." | LC-19 |
| IS-402 | broker/zerodha_adapter.py L1866-1872 (A04's docstring of `get_open_orders`) | "Return all broker-side orders that are OPEN or TRIGGER PENDING. Used by: - order_reconciler CHECK 6 (ORPHAN_ORDER) ... - order_reconciler CHECK 8 (CO_SL_DRIFT, M-2)" | LC-17 |
| IS-010 | config/system_config.yaml L634 (comment) | "★ MASTER flag (paper+live). false = StructureExitManager not constructed; zero pipeline change. Single SL owner — do NOT co-enable strategy.trailing_sl_enabled" | LC-18 |
| IS-011 | main.py L3804-3806 (A01's file; comment) | "SNR-V2 Phase B: StructureExitManager (structure-aware exit). ... Dormant unless structure_exit_enabled. Single SL owner — do NOT co-enable trailing_sl_enabled." | LC-18 |
| IS-403 | config/system_config.yaml L504 (comment) | "SH13: false = all handlers no-ops; table stays empty" | LC-18 |
| IS-404 | main.py L3090-3092 (A01's file; comment) | "Slippage intelligence Phase 1 (v31): record raw execution facts ... via ASYNC event subscribers — fully decoupled; can never block trade execution." | LC-18 |
| IS-405 | orders/order_manager.py L676-680 (comment in `close_trade`) | "D-1: lost the finalize race (row already terminal) or the trade never opened (PENDING*). Raise the signal the caller already maps to "already closed → skip the capital release" so capital is released exactly once. No status was written (0 rows) — nothing to undo, and trg_trades_terminal_status_guard is never tripped" | LC-19, LC-24 |
| IS-406 | core/config_loader.py L1697-1700 (validator message) | "must be a positive fraction < 1 (e.g. 0.005 for 0.5%, NOT 5 for 5%)" | LC-20, LC-21 |
| IS-407 | config/system_config.yaml L488-490 (comments) | "retry loop cadence"; "give up after 5 (position stays SL-protected)"; "nth retry waits base*2**(n-1): 30/60/120/240/480s" | LC-20 |
| IS-408 | config/system_config.yaml L204, L643 (comments) | "SL legs are SL (stop-limit); limit = trigger ± 0.5% so triggered stops fill"; "arm trailing once price moves this fraction toward target (0.5%)" | LC-21 |
| IS-409 | orders/breakeven_manager.py L74; orders/structure_exit_manager.py L100 (comments) | "# ZerodhaAdapter with .modify_order()"; "# ZerodhaAdapter: modify_order/cancel_order/get_quote/get_positions/place_order" | LC-22 |
| IS-410 | scripts/fetch_fno_ban.py L30-31 (A05's file; docstring) | "The ban list currently has NO runtime consumer that gates NSE-EQ entries (is_symbol_fno_banned() is referenced only by tests)." | LC-23 |
| IS-013 | orders/order_placer.py L2380 (comment) | "Double-close (e.g. OCO race): DB already CLOSED, capital already released." | LC-24 |
| IS-411 | orders/cnc_gtt_monitor.py L553-554 (comment) | "already finalised by another observer (or already terminal) — just ensure the gtt_state row is cleaned so it stops being reconciled." | LC-24 |
| IS-412 | tests/unit/test_mc8_async_hardkill.py L305, L326 (A13's tests; stated expectations only, never run) | "test_c_mark_trade_exiting_does_not_clobber_an_unknown_in_flight_trade"; "test_c1b_mark_trade_exiting_is_a_clean_noop_on_a_terminal_trade" | section 1.3 (tests family; consistent with IS-371, LC-01) |
| IS-413 | docs/CONFIG_GUIDE.md L399-400 | "`stuck_exiting_timeout_minutes: 30` — an EXITING trade older than this is auto-resolved (flat→CLOSED_MANUAL, still-held→OPEN)." | section 1.3; section 2.6.1 row 20 |
| IS-414 | docs/SYSTEM_MAP.md L1075-1077 | "**DB writes are CONDITIONAL** (no global lock; broker truth stays authoritative): `trades→EXITING` conditioned on the live set, `orders→CANCELLED` on NOT-terminal, both sharing one module constant with the SELECTs that feed them." | section 1.3 (documents family; A13's flatten, consistent with IS-371, LC-01) |
