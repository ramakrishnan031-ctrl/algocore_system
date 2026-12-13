# A11 AUDIT — PART AU1 — HANDOFF RECEIPT AND FIRST PROTECTION — WRITER'S DRAFT (Round 1)

Part: AU1 (STUDY part P1; STUDY section 3; evidence file A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md).
Round: AUDIT Round 1 (run 1 of 16). Record prefix: FP.
Baseline: legacy trading-system-prod-snapshot at 970aabf (970aabf3c78d777d9d34549e021f7c8e756c7bdb);
algocore_system at 5537631 (5537631d1fcfc732617cc02c9da02064518fbf51), read-only.
Draft started: 13-Dec-2026 19:30 IST. This draft decides nothing for the project; points for Claude are in section 12.

## 1. Scope, method and intent-source search record
STATUS: DONE (section 1.1 end-of-run clone checks added at the end of the run)

### 1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (13-Dec-2026 19:30 IST; START_LOG.md): (i) algocore_system HEAD
5537631d1fcfc732617cc02c9da02064518fbf51, MATCH; (ii) algocore_system `git status --porcelain` empty, MATCH; (iii)
legacy HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb, MATCH; (iv) legacy `git status --porcelain` empty, MATCH; (v)
legacy read-only check (`find ... ! -type l -perm /222 -print -quit` printed nothing), MATCH. All 19 pinned input
SHA-256 values and the two tool pins MATCH (START_LOG.md). Clone checks at the end: see the last paragraph of 1.1.

Inputs read: briefs/BRIEF_AUDIT_COMMON.md and briefs/BRIEF_AU1.md (in full, in that order); the direction (SCOPE,
AUDIT METHOD, MANDATORY STUDY COVERAGE A to G, FOCUSED AUDIT QUESTIONS 1 to 8, EVIDENCE AND OUTPUT REQUIREMENTS,
SAFETY); the plan REV1 sections 2 to 7; the manifest REV2 (structure, section F, section I counts) and
allocation/AU1_ALLOCATION.txt. Project records (algocore_system at 5537631, read-only): A11 STUDY sections 1 to 3,
10 to 20 (section 3 in full; sections 17 and 18.2 for P1-S158 and P1-S159); EV-P1
(evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md) in full, all 168 statements (P1-S001 to P1-S164,
P1-M01 to P1-M04); EV-INV section 2 (FH rows) and section 5 (coverage matrix B); EV-HO entries L1-091 to L1-099,
R-15, R-49, R-52, R-53; Decision Register D-07, D-44 (P4), D-48 to D-54 (D-54 in full); Document 04 sections 5 and
6; Document 08 sections 6 to 11; the A10 AUDIT sections 1.6 and 1.7 and records AS-01, AS-09, AS-11, AL-04, AL-06,
AL-08, AL-09, AL-11 to AL-20 (rows), AX-04, AX-07; the A09 AUDIT records PD-04 and PD-19; the A04 RECONCILED TOPIC
RECORD (searched for `cancel_order` and snapping: L60, L101, L267); the Open Issues Register summary rows A10-17,
A10-30, A10-31, A10-37 (L5931, L5944, L5945, L5951); the five existing legacy technical records (searched, see 1.3).

Code read at 970aabf (static only; every reference in this draft re-proved here): OP L1-235 (module docstring),
L392-437, L478-536, L565-700, L773-869, L887-1065 (parts), L1563-1786, L1788-2240, L2554-2660, L2825-3330,
L3330-3345, L3780-3880, L4150-4390, L4576-4640; LIM L1-140, L150-160, L250-527; CO L58-64, L169-256; FEE L56-212;
OM L270-290, L339-432, L763-770; orders/price_math.py L20-120, L160-218 (and the clamp's side check at L356-358 as
cited only, FH-36); broker/zerodha_adapter.py L556-645, L2085-2118 (A04's: call, arguments, contract);
broker/rate_limiter.py L230-248; core/exceptions.py L30-300 (class hierarchy); broker/order_monitor.py L386-440,
L1033-1064, L1311-1349 (A04's: facts relied on); core/state_store.py L1041-1075, L1639-1656, L1687-1699;
core/schema.sql L198, L227-232, L336-346; orders/order_reconciler.py L106-110; capital/kill_switch.py L1600-1640
(A13's: fact relied on); core/events.py L241-340 (A01's: fact relied on); core/config_loader.py L1671-1700;
config/system_config.yaml L142-155, L204-206, L641-646; broker/product_resolver.py L95-107; main.py L2349,
L2973-2993, L3014-3046, L3061-3089 (A01's: wiring and call sites).

Searches run (legacy clone; every `git grep` carried `':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*'
':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'`; no recursive grep was run in the legacy clone):
`_fire_hard_kill_for_unprotected_position` and `_emergency_market_exit(` in OP; `default_order_protocol`,
`default_protocol` (whole tree, tests filtered); `class RateLimitAbortedError|BrokerError|OrderRejectedError|
SLUnplaceableError`; `smart_tgt|sl_limit_offset_pct|emergency_exit_buffer|delivery_enabled|cnc_gtt|breakeven` in
config/system_config.yaml; `smart_tgt` and `SmartTgtManager(` in main.py; `smart_tgt\.enabled`,
`smart_tgt_config.enabled`, `SmartTgtConfig` in `*.py`; `OP-LM3|OPL3|OP-NS5|OP-BL8|FIX-190|Bug C` in
docs/locked_decisions.yaml; `place_exits|after-check|exits_verified|SL-only|tgt_placed` in
docs/web_claude/01_module_instructions/; test-file searches for `_persist_sl_only_protected`, `_verify_exits_placed`,
`_cancel_broker_orders`, `tgt_failed_sl_standing`, `PARTIAL FILL`, `record_exits_verification`,
`mark_needs_tgt_retry`, `_circuit_limits`, `exits_verified`, `tgt_placed is False`, `tgt_placed=False`;
`cnc_gtt|LimitTripleProtocol(|ProductResolver(|breakeven|FullEntryEngine(` in main.py; `class EventBus`;
`def hard_kill|cancel_order` in capital/kill_switch.py; `rehydrat` in broker/order_monitor.py;
`def get_open_orders_for_rehydration` in core/state_store.py. In algocore_system (read-only, plain grep of
named files): the STUDY, EV-P1, the A10, A09 and A04 records, the Open Issues Register rows, and the five existing
legacy technical records (grep for `place_exits`, `order_placer`, `protective`, `SL-only`, `hard kill`,
`order_protocol_limit`, `first protection`, `exit legs`).

Clone checks at the end: recorded at the end of the run in PROGRESS_LOG.md and START_LOG.md (see the final line of
this paragraph once written).

### 1.2 Method as applied

D-54 (1) and the eight steps of BRIEF_AUDIT_COMMON section 4 were applied to every allocated item and to each P1 flow
(handoff receipt, first placement on both protocols, the SL-only route, persistence, tracking, the after-check, the
failure routes, the cancels): (1) the 168 statements of EV-P1 and STUDY section 3 were read in full as leads; (2) intent
was sought in every Document 04 section 5.1 family (1.3); (3) each value and key on P1's routes was searched by name
with the four exclusions; (4) each flow was traced on its normal, rejection, exception, retry, restart, shutdown and
flag routes; (5) defaults, constants, units, signs (LONG and SHORT), ticks and precedence were checked; (6) every
section 5.3 category was considered and the examined ones are named in each record; (7) each record carries every
field of BRIEF_AUDIT_COMMON section 6; (8) every code fact relied on was re-proved at 970aabf with this draft's own
references; a STUDY or earlier-topic lead is marked "lead: <ID>". Live branch only (the adapter's paper branch,
broker/zerodha_adapter.py L608-619, is not audited). The STUDY's labels and indexes were not taken as outcomes.
FH-36 calls (calc_tgt_price at OP L2872 and L3166; clamp_exit_into_band at LIM L324 and L346) and FH-38 (place(),
`_persist_entry_orders`, LIM.execute, CO.execute) are cited only (D-49, D-52 D1): only a fact relied on is proved.
A crossing flow is audited on its A11 side and cross-referenced to its owner (section 5). KNOWN DEFECT was considered
by the four conjunctive conditions; severity words are used only with a stated basis.

### 1.3 Intent-source search record (one row per Document 04 section 5.1 family)

| Family | How searched | What was found (local IDs in section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | P1's keys searched by name in config/system_config.yaml, core/config_loader.py, core/schema.sql, main.py (exclusions on): `smart_tgt.*`, `capital.sl_limit_offset_pct`, `capital.emergency_exit_buffer_pct`, `delivery_enabled`, `force_intraday_only`, `default_order_protocol` / `default_protocol`, `tgt_risk_reward_applied` | `smart_tgt.enabled` stated as a master switch in the YAML and the schema comment (AU1-IS-020) but tested by no gate (FP-10); `smart_tgt.trigger_pct`/`step_pct` required and validated (A10 AX-04; FP-35); `capital.sl_limit_offset_pct: 0.005` passed to LIM (main.py L3021; AU1-IS-031; FP-25); the schema comment "Read at fill by _place_*_exits" (AU1-IS-022; FP-10); no key selects the protocol (FP-18). Committed values are FACT about the file only |
| Environment variables (by name only) | `os.environ` / `getenv` reads in OP, LIM, CO, FEE, OM on P1's routes, by reading the code ranges of 1.1 | None on P1's routes |
| Strategy files | `order_protocol`, `tgt_risk_reward`, `trailing_sl_*` as A10 AS-01 and the STUDY record them (13 of 16 files declare CO_PLUS_TGT; `tgt_risk_reward` 1.5 in all 16) | The declared protocol is not read (FP-18, A10 AS-01); `tgt_risk_reward` reaches the first placement through the fill entry (FH-36, cited only; FP-10 part (c)) |
| Documents and legacy technical records (docs/, the five existing technical records) | docs/locked_decisions.yaml (OP-LM3 and its 2026-07-22 note), docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md, docs/audit/audit_05jul2026.md, docs/audit/integrity_audit_2026.md, docs/audit/trailing_stop_never_fired_2026-07-24.md, docs/audit/wave7_reachability_recheck_22jul2026.md and docs/SYSTEM_MAP.md by grep; module_21 instructions searched (no P1 match); the five existing legacy technical records in algocore_system grepped (scope note SN-01, section 12) | AU1-IS-004 (OP-LM3 and its superseding note, a later-dated source naming the earlier); AU1-IS-009 (Decision 7 and the route list "emergency flatten before every kill"); AU1-IS-030 (dead `order_protocol` field). The existing technical records describe actual structure (02_REPOSITORY_AND_FILE_MAP.md L1884-1900, L1836-1844) and state no P1 intent beyond the code's docstrings: none used as an intent source |
| Comments and docstrings | Module docstrings of OP (L1-235), LIM (L1-41), CO, FEE; method docstrings and inline comments on P1's routes | The main intent family for P1: AU1-IS-001 to AU1-IS-003, AU1-IS-005 to AU1-IS-008, AU1-IS-010 to AU1-IS-015, AU1-IS-017 to AU1-IS-019, AU1-IS-021, AU1-IS-023, AU1-IS-025 to AU1-IS-029, AU1-IS-031 to AU1-IS-036, AU1-IS-038 to AU1-IS-043. Stale or contradictory texts are named in FP-01, FP-03, FP-06, FP-07, FP-10, FP-11, FP-17, FP-19, FP-20 |
| Function and variable names | P1's names read as statements of intent: `_persist_sl_only_protected`, `_fire_hard_kill_for_unprotected_position`, `_verify_exits_placed`, `_cancel_broker_orders`, `_explained_by_clamp`, `ExitLegsResult`, `tgt_placed`, `_TERMINAL_ORDER_STATUSES` | Names consistent with the docstrings, except the hard-kill helper's fixed label (FP-07) and "protected" on routes where the SL was cancelled (FP-03) |
| Log and alert texts | Every log and alert text on P1's routes read; grep tags `LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED`, `CO_TGT_FAILED_POSITION_UNPROTECTED`, `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED`, `EXITS_AFTERCHECK_SL_MISMATCH` | Texts that contradict the state: FP-01 ("position has no protection" with an SL standing), FP-03 ("NOT escalating" at CRITICAL; "SL standing; TGT retry queued" on every route), FP-13 (ORDER PLACED tick marks; PARTIAL FILL "SL placed") |
| Tests (stated expectations only; never run) | Test files found by the searches of 1.1, read for their stated expectations | AU1-IS-016 (after-check: SL missing CRITICAL, TGT-only WARN, clamp-explained verified); AU1-IS-037 (TGT failure returns SL-only, SL stands) |
| Earlier approved records | A10 AUDIT (AS-01, AS-09, AS-11, AL-04, AL-08, AL-15, AL-18, AL-20, AX-04, AX-07), A09 AUDIT (PD-04, PD-19), A04 RECONCILED TOPIC RECORD (L60, L101, L267) | A10 AX-07: the breakeven manager is expected-absent (AU1-IS-039); A04: the adapter snaps prices to the tick after validation and leaves an order PENDING when the limiter raises (FP-02, FP-04); the inherited items of section 2.3 |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | Decision Register D-07, D-44, D-48 to D-54; Open Issues Register rows A10-17, A10-30, A10-31, A10-37; legacy "Decision 7" as recorded in OP L152 and the forensics document (HISTORICAL, legacy attribution) | No Decision Register entry states P1's protective behaviour. A10-17: "History: OPEN QUESTION (AS-Q1); Treatment: OPEN QUESTION (T3)"; A10-30, A10-31, A10-37: "History: not asked; Treatment: OPEN QUESTION (T3)". The legacy "Decision 7" (hard kill retained as an anomaly circuit-breaker) is a HISTORICAL legacy text, not a project decision (AU1-IS-007, AU1-IS-009) |

### 1.4 Focused questions for AU1 and the records that answer them

- Q1 (a) Is every entry-fill route delivered to the correct A11 handler as intended? Routes (a), (b), (c) deliver to
  `_place_limit_triple_exits` or `_place_co_tgt_exit` at the filled quantity: FP-21, FP-22, FP-23 (MATCH); the
  protocol is always LIMIT_TRIPLE: FP-18; after a restart no route delivers: FP-16 (UNKNOWN).
- Q1 (b) Are the first SL and target placed, verified and recorded consistently across every order, product and
  strategy route reached? FP-24 to FP-30, FP-37 (MATCH); SL-only route: FP-20 (MATCH with a recorded conflict),
  FP-03; verification: FP-04, FP-15; CO route (not reached): FP-09, FP-19; DELIVERY: AU5's (section 2.5).
- Q1 (c) Can an accepted broker-side leg exist without a local record, or can local verification report success
  without independently verifying broker state? Yes on named routes: FP-01, FP-02, FP-05, FP-09 (unrecorded legs);
  FP-04, FP-15 (verification from local rows only).
- Q1 (d) Partial fills, duplicate fills, zero or invalid values, exceptions, process interruption: FP-22 (partial,
  duplicate), FP-23 (zero quantity), FP-14 and FP-15 (invalid or 0.0 values), FP-01, FP-02, FP-05, FP-06 (exceptions),
  FP-16 (restart), FP-02 (shutdown window).
- Q1 (e) Protocol, product and intent inference at the A10/A11 boundary (A11's side): FP-18 (protocol), FP-17 (exit
  rows carry a literal protocol and no intent), FP-05 (product resolution outside the try).
- Q2 (first placement: recorded prices before or after the adapter's snap; is the recorded value the effective broker
  value?): the orders rows record LIM's values before the adapter's tick snap (broker/zerodha_adapter.py L564-569);
  the recorded value is not established to be the broker's: FP-04 (with FP-15).
- Q7 (part share: state progression from entry fill to first protection, sources of truth, divergence points):
  fill-map pop, commit, trades row OPEN, protocol calls, orders rows PENDING, fill-map rows, monitor tracking, verdict
  columns: FP-21, FP-29, FP-33; divergence points: FP-01, FP-02, FP-05, FP-06, FP-09 (broker leg without row), FP-03
  and FP-12 (verdict and flag against state), FP-16 (restart). AU7 consolidates (section 5).
- Q8 (own keys): `capital.sl_limit_offset_pct` FP-25; `smart_tgt.enabled`, `smart_tgt.trigger_pct`,
  `smart_tgt.step_pct` FP-10, FP-35; the protocol (no key) FP-18; the frozen R:R column FP-10 part (c);
  `capital.emergency_exit_buffer_pct` (read by the emergency exit, P2's; not on P1's own placement) cited in FP-01.

## 2. Disposition of every allocated item
STATUS: DONE

Slice counts (allocation/AU1_ALLOCATION.txt): A 17, B 7, C 0, D 0, E 0, F 17, G 13, H 0 (54 lines). Each line has
one disposition or outcome below; the added-side items R-15, R-49, R-52 and R-53 (not slice lines of AU1) follow in
2.3.

### 2.1 Points for the AUDIT (P1-S159 (a) to (q); slice lines A-019 to A-035)

| Item | Subject in brief | Disposition | Record(s) |
|---|---|---|---|
| A-019 P1-S159 (a) | LIM's OPL3 and `place_exits` docstring say raise on a target failure; the code returns the SL-only result; OP's docstring says a protocol raise means "NO SL" | CONFIRMED, with an EXTENDED part: two later-dated sources not cited by the STUDY replace the raise texts and name the earlier one (docs/locked_decisions.yaml L669-675, "[SUPERSEDED 2026-07-22, doc-only]", naming OP-LM3; OP L48-52 "[REFINED 2026-07-22, doc-only]"), so the target-failure behaviour is a MATCH with a recorded conflict; OP's "NO SL" text is carried in FP-01, where a raise can follow an accepted SL | FP-20 (MATCH with a recorded conflict); FP-01 |
| A-020 P1-S159 (b) | CRITICAL "position has no protection" and the emergency exit while an SL from the same attempt may stand unrecorded | CONFIRMED and EXTENDED: the emergency exit's resting-exit cancel (OP L3831-3857) and the hard kill's own resting-exit cancel (capital/kill_switch.py L1605-1634, A13's) both select from the orders table, which holds no row for that SL, so neither reaches it | FP-01 (ISSUE, latent); FP-02 for the shutdown route |
| A-021 P1-S159 (c) | SL-only verdict written whatever the helper did; CRITICAL log saying "NOT escalating" | CONFIRMED | FP-03 (ISSUE) |
| A-022 P1-S159 (d) | after-check reads only the rows just written; "mirror" docstring against the snap; `tgt_ok` unread; literal tolerance; legacy claims (P1-S101) | CONFIRMED; the legacy claims stay HISTORICAL (UNKNOWN as runtime truth) | FP-04 (ISSUE with MATCH parts) |
| A-023 P1-S159 (e) | failure routes leaving accepted orders unrecorded and uncancelled, fill-map rows without tracking, SL-only tracking failure without escalation | CONFIRMED; NARROWED for the resolver-None routes, which the committed wiring does not reach (main.py L2349, L3070: the resolver is always passed; latent) | FP-05 (ISSUE, latent), FP-06 (ISSUE) |
| A-024 P1-S159 (f) | hard-kill label at the CO calls; docstring "callers now run _emergency_market_exit BEFORE this" against 9 of 10 calls | CONFIRMED (re-proved: of P1's ten calls only OP L2944 follows an emergency exit, L2940) | FP-07 (ISSUE) |
| A-025 P1-S159 (g) | `_circuit_limits` fails at DEBUG | CONFIRMED; the fail-open itself is intended (LIM L253-254, L317-318) | FP-08 (ISSUE with a MATCH part) |
| A-026 P1-S159 (h) | one-argument cancel at OP L3267 | CONFIRMED: KNOWN DEFECT not given, (a), (b), (d) hold, (c) fails; latent | FP-09 (ISSUE, latent) |
| A-027 P1-S159 (i) | LIM catches only BrokerError; ValueError or RateLimitAbortedError from the TGT call after the SL was accepted | CONFIRMED; split by route: ValueError and other non-BrokerError exceptions in FP-01; RateLimitAbortedError (the shutdown-window route) in FP-02, which depends on P7-S132 | FP-01, FP-02 |
| A-028 P1-S159 (j) | `smart_tgt.enabled` described as a gate; "mirrors" comment on `_TERMINAL_ORDER_STATUSES`; "Read at fill by _place_*_exits" | CONFIRMED | FP-10 (ISSUE, latent, with a minor part) |
| A-029 P1-S159 (k) | CO "tgt_order_type"; ExitLegsResult "both legs present"; `_persist_sl_only_protected` "Does NOT ... HARD_KILL"; `_cancel_broker_orders` "Never raises" | CONFIRMED | FP-11 (ISSUE, minor) |
| A-030 P1-S159 (l) | retry flag: private attribute, row count unread, not selected when the status is non-OPEN | CONFIRMED | FP-12 (ISSUE) |
| A-031 P1-S159 (m) | ORDER PLACED tick marks; "SL placed" in PARTIAL FILL | CONFIRMED and EXTENDED: the PARTIAL FILL call omits the required `severity` (alerts/telegram_notifier.py L348-356), so with the wired notifier the alert is never sent (A10 AL-04 part (i)); P1-S021 and P1-S145 say it is sent (section 11, RO-01) | FP-13 (ISSUE) |
| A-032 P1-S159 (n) | absent input checks: fill price, stop side and sign, target sign, quantity type, existing exits | CONFIRMED | FP-14 (ISSUE, latent) |
| A-033 P1-S159 (o) | 0.0 fill on LONG recorded `exits_verified = 1` | CONFIRMED (with or without band data the verdict is 1: "ok" without, a clamp note with) | FP-15 (ISSUE, latent) |
| A-034 P1-S159 (p) | no first protection after a restart (ENTRY rows not rehydrated) | CONFIRMED and EXTENDED: the monitor re-tracks non-terminal ENTRY rows (broker/order_monitor.py L386-440; core/state_store.py L1057-1075, no leg predicate), so such a fill reaches OP and is dropped at the pop (OP L1778-1780); what protects the position is P7's and A12's | FP-16 (UNKNOWN / NOT ESTABLISHED) |
| A-035 P1-S159 (q) | exit rows carry a literal protocol and no intent | CONFIRMED; NARROWED: on the committed wiring a DELIVERY intent takes the GTT branch (FEE L151; main.py L3027-3045), so the derived MIS product differs from the trade's only on a non-committed wiring (latent) | FP-17 (ISSUE, latent, with MATCH parts) |

### 2.2 UNKNOWN items allocated to AU1 and the part-level H34 list

UNKNOWN items allocated: none (slice section D: 0 lines). Part-level H34 list (P1-S158, STUDY section 17 map), each
kept UNKNOWN / NOT ESTABLISHED:

| P1-S158 item (A11-U) | Static side checked | Result | Separate static record |
|---|---|---|---|
| (1) route (c) with `qty_filled > 0` occurred (U-02) | route (c) is reachable when no OrderPartiallyTerminated preceded it (OP L2017-2022, L2023-2087) | UNKNOWN / NOT ESTABLISHED | FP-22 (MATCH, static) |
| (2) double delivery on route (a) (U-04) | the pop under the lock makes a second delivery return (OP L2098-2100; L1810-1815; L1942-1946) | UNKNOWN / NOT ESTABLISHED | FP-22 |
| (3) duration of the synchronous work (U-07) | the work runs on the publisher's thread inside `publish()` (core/events.py L300-340) | UNKNOWN / NOT ESTABLISHED (A10 AL-10 stays UNKNOWN) | FP-21 |
| (4) a non-BrokerError from the target call left an accepted SL unrecorded (U-09) | the route exists (LIM L465-474; OP L2909-2945) | UNKNOWN / NOT ESTABLISHED | FP-01, FP-02 (ISSUE) |
| (5) a 0.0 fill price reached the protective code (U-10) | 0.0 reaches routes (b) and (c) unchecked (OP L1833, L2024) | UNKNOWN / NOT ESTABLISHED | FP-14, FP-15 (ISSUE) |
| (6) a process outside the code watched the CRITICAL lines (U-09) | routes whose only signal is a CRITICAL log (OP L2567-2577, L2653-2658) | UNKNOWN / NOT ESTABLISHED | FP-03, FP-06 |
| (7) protective orders recorded as placed were working at the broker (U-06) | the after-check reads local rows only (OP L4248-4262) | UNKNOWN / NOT ESTABLISHED | FP-04 (ISSUE) |
| (8) production values of the keys read (U-01) | committed values: `sl_limit_offset_pct` 0.005, `smart_tgt.enabled` true, `trigger_pct` 0.005, `step_pct` 0.003 (FACT about the file) | UNKNOWN / NOT ESTABLISHED | FP-25, FP-10, FP-35 |
| (9) how often the R:R fallback was used (U-02) | `_resolve_fill_rr` falls back with a WARNING (FH-36, cited only) | UNKNOWN / NOT ESTABLISHED | none (cited only) |
| (10) a process stop left accepted orders unrecorded (U-08) | shutdown route FP-02; no-row routes FP-05 | UNKNOWN / NOT ESTABLISHED | FP-02, FP-05 |
| (11) R-15's low-trigger case reached the code (U-02) | LIM L374-379 calls the helper; its ValueError precedes the SL call (A09 PD-04, A11 side in 2.3) | UNKNOWN / NOT ESTABLISHED | none (added side, disposition in AU3) |
| (12) runtime truth of the legacy claims on the verdict (U-18) | HISTORICAL texts (docs/SYSTEM_MAP.md L1407; docs/incident/2026-09-03_naked_position_ANANTRAJ.md L184-185, L196-198) | UNKNOWN / NOT ESTABLISHED | FP-04 |
| (13) prices submitted after the adapter's snap (U-06) | the rows hold the pre-snap values (OP L2996-3018; adapter L564-569, A04's) | UNKNOWN / NOT ESTABLISHED | FP-04 |
| (14) what the broker did with each returned id (U-14) | a non-empty id is treated as placed (LIM L410-414, L492-502) | UNKNOWN / NOT ESTABLISHED (A04's contract) | FP-04 |

### 2.3 Inherited items and records allocated to AU1

Original fields quoted unchanged from EV-HO (ledger Revision 3; "…" as there).

| Item | Original topic, ID, owner, classification, status, treatment (quoted) | A11's side | Record(s) |
|---|---|---|---|
| B-091 L1-091 (also AU3) | A10 AS-01. Owner: "A10 (the selection, OP L961, and the absent reader); A02 (the field's definition, A02 T-14 unchanged); A07 (the field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the adapter, OA-22 unchanged); A11 (the sma…". Classification: "ISSUE. FACT (the wiring and the absent reader); HISTORICAL (the sources); INTERPRETATION (no effect of the strategy field). Basis: the sources confli…". Status: "OPEN QUESTION". Treatment: "A10 batch 4, item 1, T3: treatment OPEN (Open Issues Register A10-17); its finalised Phase 2 consideration carried forw…" | Every first protection takes the LIMIT_TRIPLE route; the CO first protection and the CO-gated SmartTgt registration are unreachable on the committed wiring; the registration does not test `smart_tgt.enabled` | FP-18 (ISSUE); FP-35 (MATCH, call side); FP-10; FP-09 and FP-19 (CO route, latent) |
| B-092 L1-092 (also AU4) | A10 AS-09. Owner: "A10 (the placer's holdings, comment and cancel arguments); A04 (the cancel's default, OA-22 unchanged; the injection contract, CS-11 unchanged).". Classification: "ISSUE (minor, with a latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): two routes to one adapter, one through private attributes, against the…". Status: "OPEN QUESTION". Treatment: "A10 batch 6, item 3, T3: treatment OPEN (Open Issues Register A10-30); its finalised Phase 2 consideration carried forw…" | P1's three exit-side calls use the same lookup (OP L4592-4595) and the default variety; P1's exit legs are all "regular" (OP L2593, L3003, L3014, L3244), so the default is the right variety on P1's routes; the one-argument call at L3267 cannot bind | FP-34 (MATCH, P1 calls L2608, L3038); FP-09 (L3267) |
| B-093 L1-093 | A10 AS-11. Owner: "A10 (the body and the log); A14 (delivery); A11 (the protective orders and the smart-target registration, unchanged).". Classification: "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…". Status: "OPEN QUESTION". Treatment: "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2 consideration carried forw…" | No protective order exists when ORDER PLACED is sent (exits are placed only at the fill); no A11 alert reports the real protection state on the success route; the smart-target line announces a registration that is never reached | FP-13 (ISSUE); FP-18 |
| B-095 L1-095 | A10 AL-08. Owner: "A10 (the conversion and the absent check); A04 (the published figures, MO-12 unchanged); A09 (`commit_to_used`, `calc_tgt_price` with 0.0); A11 (the protective legs).". Classification: "ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. Basis: A10 accepts a price that FIX-013 and the schema describe as the actual fill and, on the fall…". Status: "OPEN QUESTION". Treatment: "A10 batch 8, item 2, T3: treatment OPEN (Open Issues Register A10-37); its finalised Phase 2 consideration carried forw…" | With `entry_fill` 0.0 the side check is off; LONG target `|sl| x rr`, verified 1; SHORT target negative: SL-only with band data, else the adapter's ValueError after the SL was accepted | FP-15 (ISSUE, latent); FP-14; FP-01 |
| B-097 L1-097 (also AU2) | A10 AL-15. Owner: "MATCH (continuation as the docstring and the BL-4 comment state); failure handling; owner A10 (the continuation); A09 (LR-05, FL-16, FL-07 unchanged: the ledger consequences); A04 (CG-02 unchanged; disposed as an A11 pointer unde…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)" | Protective placement still runs after a commit or record failure; P1's code reads no kill-switch state before placing; a record failure leaves the status outside OPEN, which the retry query then misses | FP-36 (MATCH); FP-12 |
| B-098 L1-098 | A10 AL-18. Owner: "MATCH (the handoff where and as OP-NS1 to NS3 state; the synchronous mode as OP:690-691 states); flow and state, failure handling; owner A10 (the call sites); A11 (whether its methods raise; their duration); A04 and A01 (the watc…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)" | P1's methods can raise into the handlers: before the `try` (OP L2872-2894, L3166-3188), at L2994-2995 and L3235-3236, and at L3267; the bus logs and raises EventDispatchError to the publisher (core/events.py L300-340) | FP-21 (MATCH); FP-05, FP-09, FP-14 |
| B-099 L1-099 (also AU2) | A10 AL-20. Owner: "MATCH (A10's calls against A10's own texts: the fill-based target, the ratio fallback, the fill as the gate reference, the fail-open precondition, `placeable` read everywhere); logic and calculation (inputs and use), flow and sta…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)" | LIM reads `placeable` for both legs (LIM L328, L352) and routes SL-unplaceable to the generic route and TGT-unplaceable to SL-only; the clamped prices are the ones sent and stored | FP-27 (MATCH); FH-36 cited only |

Items for which AU1 is an added side (primary part elsewhere):

| Item | Original (quoted from EV-HO) | A11-side facts (AU1) | Record(s) |
|---|---|---|---|
| R-15 A09 PD-04 | "ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION." Status "OPEN QUESTION". Owner text: "A09 (the helpers); A02 (the loader's caps), A10, A11 and A12 (the callers), interface." | LIM L374-379 calls `calc_sl_limit_price` with the trigger after the clamp and the configured offset (main.py L3021: 0.005); a ValueError from it (trigger <= 0) or a limit of 0.0 (SELL trigger below about 0.0503, PD-04) arises before the SL call, so no order is placed and OP's generic route follows (emergency exit, hard kill) | FP-14 (part); disposition in AU3 |
| R-49 A09 PD-19 | "MATCH (AUDIT table; not in AFR)". Owner text: "MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (…). Owner A09; A10 and A11 (the callers, interface)." | The first placement calls `calc_tgt_price` at OP L2872 and L3166 (FH-36, cited only) with the fill price and `_resolve_fill_rr`; the result is passed as `tgt_price` and becomes the after-check's intended value | FP-15, FP-04; disposition in AU5 |
| R-52 A10 AX-04 | "MATCH (AUDIT table; not in AFR)". Owner text: "MATCH (the consumer side of the two keys). …" | OP L2230-2231 read `trigger_pct` and `step_pct` only inside the CO-gated block (OP L2204-2208), unreachable on the committed wiring | FP-35; disposition in AU3 |
| R-53 A10 AX-07 | "MATCH (AUDIT table; not in AFR)". Owner text: "MATCH (A10 side of XC-06): the placer's reference stays `None`, as the later "expected-absent" texts and the manager's own comment state; …" | `breakeven_manager` is not passed by main.py (L3061-3088), so the registration at OP L2173-2178 never runs; its `strategy_obj` condition can never hold (`_FillEntry.__slots__`, OP L498-503) | FP-35; disposition in AU3 |

### 2.4 Function coverage (E-IDs)

None allocated (slice section E: 0 lines); AU1's code lies in A10's files.

### 2.5 FH coverage (slice section F: 17 lines)

| FH row (AU1 branches) | Outcome |
|---|---|
| FH-01 receiving side of the six calls: route (a) OP L2157, L2165 | FP-21 (MATCH); FP-14 |
| FH-01 route (b) OP L1882, L1890 | FP-22 (MATCH); FP-14, FP-15; FP-13 (alert after the call) |
| FH-01 route (c) OP L2072, L2080 | FP-22 (MATCH); FP-15 |
| FH-01 return values unread; exceptions into the handlers | FP-21; FP-05, FP-09, FP-14 |
| FH-05 call side, BreakevenManager OP L2172-2199 | FP-35 (MATCH; managers' side AU3) |
| FH-05 call side, SmartTgtManager OP L2201-2240 | FP-35 (MATCH); FP-18, FP-10 (managers' side AU3) |
| FH-06 guard (zero quantity) OP L2863-2868 | FP-23 (MATCH) |
| FH-06 target recalculation OP L2872-2894 (FH-36 call) | cited only (D-49, D-52 D1), citing record FP-15 |
| FH-06 placement call and exception route OP L2896-2945 (LTP route; generic route) | FP-39 (MATCH, LTP route); FP-27 (MATCH, SLUnplaceableError); FP-01, FP-02 (ISSUE) |
| FH-06 GTT result OP L2951-2953 | AU5's (DELIVERY); not audited here |
| FH-06 SL-only result OP L2961-2975 | FP-20 (MATCH with a recorded conflict); FP-03 |
| FH-06 resolver None OP L2979-2992 | FP-05 (ISSUE, latent) |
| FH-06 rows and persist OP L2994-3043 | FP-28 (MATCH); FP-05 (resolution outside the try) |
| FH-06 fill map and tracking OP L3045-3102 | FP-29 (MATCH); FP-06 |
| FH-06 success log and after-check OP L3104-3126 | FP-04; FP-37 |
| FH-07 guard, recalculation (FH-36), call OP L3157-3201 | FP-23 (MATCH); cited only for L3166 (citing FP-19) |
| FH-07 exception route OP L3202-3220 | FP-19 (ISSUE, latent) |
| FH-07 resolver None OP L3223-3233 | FP-05 |
| FH-07 row and persist failure OP L3235-3269 | FP-09 (ISSUE, latent); FP-28 (row form) |
| FH-07 tracking and failure OP L3271-3306 | FP-06 |
| FH-07 success and after-check OP L3308-3326 | FP-04 |
| FH-08 non-DELIVERY routing FEE L179-211 | FP-30 (MATCH) |
| FH-08 DELIVERY branch FEE L146-177 | AU5's (not audited here; the fact relied on in FP-17: the gate at FEE L151) |
| FH-09 CO.place_exits CO L169-255, `_exit_side` CO L61-62 | FP-31 (MATCH); FP-19 (empty id); FP-11 (docstring); FP-26 (side) |
| FH-10 LIM.place_exits: band fetch and clamps LIM L319-367 | FP-27 (MATCH); FP-08 |
| FH-10 SL leg LIM L368-426 | FP-24 (MATCH), FP-25 (MATCH) |
| FH-10 TGT leg and SL-only returns LIM L428-503 | FP-20; FP-01, FP-02 |
| FH-10 full result LIM L504-525; `_exit_side` LIM L135-137 | FP-37; FP-26 |
| FH-11 ExitLegsResult LIM L73-109 (P1 side) | FP-37 (MATCH); FP-11 (docstring part) |
| FH-12 `_circuit_limits` LIM L252-268 at caller L319 (P1 side) | FP-08 |
| FH-13 `_persist_sl_only_protected` OP L2554-2658 | FP-20 (MATCH part); FP-03, FP-05, FP-06, FP-11, FP-12 |
| FH-14 `_verify_exits_placed` at L3120 and L3322 | FP-04; FP-15 |
| FH-15 `_exit_price_mismatch`, `_explained_by_clamp` | FP-32 (MATCH) |
| FH-16 OM.record_exits_verification | FP-33 (MATCH) |
| FH-17 calls L2608, L3038 | FP-34 (MATCH) |
| FH-17 call L3267 | FP-09 |
| FH-35 where P1's code uses it (`_LEG_SL`, `_LEG_TGT`, `_TERMINAL_ORDER_STATUSES`; smart-target settings; breakeven manager) | FP-38 (MATCH); FP-10; FP-35 |
| FH-36 (LIM L324, L346; OP L2872, L3166) | cited only (D-49, D-52 D1), citing records FP-27, FP-15, FP-19 |
| FH-38 (OP.place L1563-1731, `_persist_entry_orders` L4677-4701, LIM.execute L239-248, CO.execute L123-133, L156-165) | cited only (D-49, D-52 D1), citing records FP-18 (protocol at placement), FP-13 (ORDER PLACED) |

### 2.6 STUDY coverage (slice section G: 13 lines)

| STUDY subsection | Records |
|---|---|
| 3.1 The handoff receipt | FP-21, FP-22, FP-23, FP-14, FP-16, FP-18 |
| 3.2 The manager registrations (call side) | FP-35, FP-10, FP-18 |
| 3.3 The first protective placement | FP-20, FP-24 to FP-31, FP-37, FP-39, FP-01, FP-02, FP-05, FP-08, FP-09, FP-19 |
| 3.4 Proof of protection | FP-03, FP-04, FP-15, FP-32, FP-33 |
| 3.5 Cancels at the first protection | FP-34, FP-09, FP-28 |
| 3.6 Tracking after the first protection | FP-29, FP-06, FP-17 |
| 3.7 FH-35 as used and the keys read | FP-38, FP-10, FP-25, FP-35 |
| 3.8 Locks, threads, restart, errors, precision | FP-21, FP-29, FP-16, FP-01, FP-14, FP-04 |
| 3.9 Cited-only rows FH-36 and FH-38 | cited only (2.5) |
| 3.10 Inherited items and M1 records | 2.3 |
| 3.11 UNKNOWNs and points for the AUDIT | 2.1, 2.2 |
| 3.12 Boundary pointers and scope questions | section 5; section 12 |
| P1-S001 to P1-S164 and P1-M01 to P1-M04 (168) | read in full; statements without a source or wrong at the baseline: section 11 (RO-01 to RO-04) |

## 3. ISSUE and UNKNOWN records
STATUS: IN PROGRESS

## 4. MATCH records
STATUS: IN PROGRESS

## 5. Handoffs to other topics
STATUS: IN PROGRESS

## 6. Totals
STATUS: IN PROGRESS

## 7. Could not establish
STATUS: IN PROGRESS

## 8. Draft questions about intent for Rama (NOT asked)
STATUS: IN PROGRESS

## 9. Intent sources cited
STATUS: IN PROGRESS

## 10. Records depending on P7-S129, P7-S130 or P7-S132
STATUS: IN PROGRESS

## 11. Records observations (not counted)
STATUS: IN PROGRESS

## 12. Scope notes and open points for Claude
STATUS: IN PROGRESS
