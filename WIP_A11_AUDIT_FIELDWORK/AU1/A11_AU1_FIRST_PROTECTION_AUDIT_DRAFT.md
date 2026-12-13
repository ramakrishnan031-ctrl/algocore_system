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
STATUS: IN PROGRESS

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
