## 5. Part AU1 — Handoff receipt and first protection

Made by script from the AU1 writer's draft (SHA-256 746fd9847deb6c56fe4e5efa42100717db4912ef765c8498c51690a20e207704) and its check (SHA-256 43c1f534b1be4112bf08c92c11636e2fa5b60b462ab8b698fa6e3f2cc9514e80), with the consolidated resolution applied: 81 operations (AU1-OP-001 onward, ASSEMBLY_OPERATIONS.jsonl), the local intent-source IDs mapped to IS numbers (intent-sources file, section 6), the draft's sections 1 to 9 kept and their headings renumbered (draft section k is section 5.k). The draft's sections 10 to 12 feed sections 12, 13.2 and 15.1.

### 5.1 Scope, method and intent-source search record
STATUS: DONE (end-of-run clone checks recorded in 1.1)

#### 5.1.1 Clone checks, inputs read, code read, searches run

Clone checks at start (13-Dec-2026 19:30 IST; the part's start log): (i) algocore_system HEAD
5537631d1fcfc732617cc02c9da02064518fbf51, MATCH; (ii) algocore_system `git status --porcelain` empty, MATCH; (iii)
legacy HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb, MATCH; (iv) legacy `git status --porcelain` empty, MATCH; (v)
legacy read-only check (`find ... ! -type l -perm /222 -print -quit` printed nothing), MATCH. All 19 pinned input
SHA-256 values and the two tool pins MATCH (the part's start log). Clone checks at the end: last paragraph of 1.1 (all MATCH).

Inputs read: the common brief and the writer's brief (in full, in that order); the direction (SCOPE,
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

Abbreviations used in this draft (legacy files, as the STUDY uses them): OP = orders/order_placer.py; LIM =
orders/order_protocol_limit.py; CO = orders/order_protocol_co.py; FEE = orders/full_entry_engine.py; OM =
orders/order_manager.py; "Lnnn" = line at 970aabf.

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

Clone checks at the end (13-Dec-2026 20:17 IST; the part's start log and the part's progress log): (i) algocore_system HEAD
5537631d1fcfc732617cc02c9da02064518fbf51, MATCH; (ii) algocore_system `git --no-optional-locks status --short` empty,
MATCH; (iii) legacy HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb, MATCH; (iv) legacy `git --no-optional-locks status
--short` empty, MATCH; (v) legacy read-only check printed nothing, MATCH. Tool pins (backup_wip_audit.sh,
scan_identifiers.py) MATCH. The first end status check was run as `git status --porcelain` without
`--no-optional-locks`; both `.git/index` modification times predate this run's start, so no index was written.

#### 5.1.2 Method as applied

D-54 (1) and the eight steps of the common brief section 4 were applied to every allocated item and to each P1 flow
(handoff receipt, first placement on both protocols, the SL-only route, persistence, tracking, the after-check, the
failure routes, the cancels): (1) the 168 statements of EV-P1 and STUDY section 3 were read in full as leads; (2) intent
was sought in every Document 04 section 5.1 family (1.3); (3) each value and key on P1's routes was searched by name
with the four exclusions; (4) each flow was traced on its normal, rejection, exception, retry, restart, shutdown and
flag routes; (5) defaults, constants, units, signs (LONG and SHORT), ticks and precedence were checked; (6) every
section 5.3 category was considered and the examined ones are named in each record; (7) each record carries every
field of the common brief section 6; (8) every code fact relied on was re-proved at 970aabf with this draft's own
references; a STUDY or earlier-topic lead is marked "lead: <ID>". Live branch only (the adapter's paper branch,
broker/zerodha_adapter.py L608-619, is not audited). The STUDY's labels and indexes were not taken as outcomes.
FH-36 calls (calc_tgt_price at OP L2872 and L3166; clamp_exit_into_band at LIM L324 and L346) and FH-38 (place(),
`_persist_entry_orders`, LIM.execute, CO.execute) are cited only (D-49, D-52 D1): only a fact relied on is proved.
A crossing flow is audited on its A11 side and cross-referenced to its owner (section 5). KNOWN DEFECT was considered
by the four conjunctive conditions; severity words are used only with a stated basis.

#### 5.1.3 Intent-source search record (one row per Document 04 section 5.1 family)

| Family | How searched | What was found (local IDs in section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | P1's keys searched by name in config/system_config.yaml, core/config_loader.py, core/schema.sql, main.py (exclusions on): `smart_tgt.*`, `capital.sl_limit_offset_pct`, `capital.emergency_exit_buffer_pct`, `delivery_enabled`, `force_intraday_only`, `default_order_protocol` / `default_protocol`, `tgt_risk_reward_applied` | `smart_tgt.enabled` stated as a master switch in the YAML and the schema comment (IS-038) but tested by no gate (FP-10); `smart_tgt.trigger_pct`/`step_pct` required and validated (A10 AX-04; FP-35); `capital.sl_limit_offset_pct: 0.005` passed to LIM (main.py L3021; IS-047; FP-25); the schema comment "Read at fill by _place_*_exits" (IS-039; FP-10); no key selects the protocol (FP-18). Committed values are FACT about the file only |
| Environment variables (by name only) | `os.environ` / `getenv` reads in OP, LIM, CO, FEE, OM on P1's routes, by reading the code ranges of 1.1 | None on P1's routes |
| Strategy files | `order_protocol`, `tgt_risk_reward`, `trailing_sl_*` as A10 AS-01 and the STUDY record them (13 of 16 files declare CO_PLUS_TGT; `tgt_risk_reward` 1.5 in all 16) | The declared protocol is not read (FP-18, A10 AS-01); `tgt_risk_reward` reaches the first placement through the fill entry (FH-36, cited only; FP-10 part (c)) |
| Documents and legacy technical records (docs/, the five existing technical records) | docs/locked_decisions.yaml (OP-LM3 and its 2026-07-22 note), docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md, docs/audit/audit_05jul2026.md, docs/audit/integrity_audit_2026.md, docs/audit/trailing_stop_never_fired_2026-07-24.md, docs/audit/wave7_reachability_recheck_22jul2026.md and docs/SYSTEM_MAP.md by grep; module_21 instructions searched (no P1 match); the five existing legacy technical records in algocore_system grepped (scope note SN-01, section 12) | IS-024 (OP-LM3 and its superseding note, a later-dated source naming the earlier); IS-028 (Decision 7 and the route list "emergency flatten before every kill"); IS-046 (dead `order_protocol` field). The existing technical records describe actual structure (02_REPOSITORY_AND_FILE_MAP.md L1884-1900, L1836-1844) and state no P1 intent beyond the code's docstrings: none used as an intent source (scope note SN-01; observation RO-04) |
| Comments and docstrings | Module docstrings of OP (L1-235), LIM (L1-41), CO, FEE; method docstrings and inline comments on P1's routes | The main intent family for P1: IS-021 to IS-023, IS-025 to IS-027, IS-029 to IS-034, IS-002 to IS-037, IS-003, IS-040, IS-042 to IS-004, IS-047 to IS-052, IS-054 to IS-059. Stale or contradictory texts are named in FP-01, FP-03, FP-06, FP-07, FP-10, FP-11, FP-17, FP-19, FP-20 |
| Function and variable names | P1's names read as statements of intent: `_persist_sl_only_protected`, `_fire_hard_kill_for_unprotected_position`, `_verify_exits_placed`, `_cancel_broker_orders`, `_explained_by_clamp`, `ExitLegsResult`, `tgt_placed`, `_TERMINAL_ORDER_STATUSES` | Names consistent with the docstrings, except the hard-kill helper's fixed label (FP-07) and "protected" on routes where the SL was cancelled (FP-03) |
| Log and alert texts | Every log and alert text on P1's routes read; grep tags `LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED`, `CO_TGT_FAILED_POSITION_UNPROTECTED`, `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED`, `EXITS_AFTERCHECK_SL_MISMATCH` | Texts that contradict the state: FP-01 ("position has no protection" with an SL standing), FP-03 ("NOT escalating" at CRITICAL; "SL standing; TGT retry queued" on every route), FP-13 (ORDER PLACED tick marks; PARTIAL FILL "SL placed") |
| Tests (stated expectations only; never run) | Test files found by the searches of 1.1, read for their stated expectations | IS-035 (after-check: SL missing CRITICAL, TGT-only WARN, clamp-explained verified); IS-053 (TGT failure returns SL-only, SL stands) |
| Earlier approved records | A10 AUDIT (AS-01, AS-09, AS-11, AL-04, AL-08, AL-15, AL-18, AL-20, AX-04, AX-07), A09 AUDIT (PD-04, PD-19), A04 RECONCILED TOPIC RECORD (L60, L101, L267) | A10 AX-07: the breakeven manager is expected-absent (IS-055); A04: the adapter snaps prices to the tick after validation and leaves an order PENDING when the limiter raises (FP-02, FP-04); the inherited items of section 2.3 |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | Decision Register D-07, D-44, D-48 to D-54; Open Issues Register rows A10-17, A10-30, A10-31, A10-37; legacy "Decision 7" as recorded in OP L152 and the forensics document (HISTORICAL, legacy attribution) | No Decision Register entry states P1's protective behaviour. A10-17: "History: OPEN QUESTION (AS-Q1); Treatment: OPEN QUESTION (T3)"; A10-30, A10-31, A10-37: "History: not asked; Treatment: OPEN QUESTION (T3)". The legacy "Decision 7" (hard kill retained as an anomaly circuit-breaker) is a HISTORICAL legacy text, not a project decision (IS-001, IS-028) |

#### 5.1.4 Focused questions for AU1 and the records that answer them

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
  `smart_tgt.step_pct` FP-10, FP-35; the protocol (no key) FP-18; the frozen R:R column FP-10 part (iii);
  `capital.emergency_exit_buffer_pct` (read by the emergency exit, P2's; not on P1's own placement) cited in FP-38; the emergency exit reached from P1's routes: FP-01, FP-02.

### 5.2 Disposition of every allocated item
STATUS: DONE

Slice counts (allocation/AU1_ALLOCATION.txt): A 17, B 7, C 0, D 0, E 0, F 17, G 13, H 0 (54 lines). Each line has
one disposition or outcome below; the added-side items R-15, R-49, R-52 and R-53 (not slice lines of AU1) follow in
2.3.

#### 5.2.1 Points for the AUDIT (P1-S159 (a) to (q); slice lines A-019 to A-035)

| Item | Subject in brief | Disposition | Record(s) |
|---|---|---|---|
| A-019 P1-S159 (a) | LIM's OPL3 and `place_exits` docstring say raise on a target failure; the code returns the SL-only result; OP's docstring says a protocol raise means "NO SL" | CONFIRMED, with an EXTENDED part: the raise texts (LIM's OPL3, L32-35, and the `place_exits` docstring, L295-298, both undated) are replaced by LIM L80-86 (FIX-190 Bug C: "the protocol no longer raises ... raising used to ...") and by the subject identity with two later-dated sources not cited by the STUDY, which name OP-LM3, not OPL3 or the docstring (docs/locked_decisions.yaml L669-675, "[SUPERSEDED 2026-07-22, doc-only]"; OP L48-52 "[REFINED 2026-07-22, doc-only]"); NARROWED: the BrokerTimeoutError sub-case of a target failure is FP-40 (corrected at check: AU1 check B, A-019; RESOLUTION 4, 6 (AU1)) Draft wording: «two later-dated sources not cited by the STUDY replace the raise texts and name the earlier one (docs/locked_decisions.yaml L669-675, "[SUPERSEDED 2026-07-22, doc-only]", naming OP-LM3; OP L48-52 "[REFINED 2026-07-22, doc-only]")», so the target-failure behaviour is a MATCH with a recorded conflict; OP's "NO SL" text (OP L2852-2853) still describes the SL-leg raise and is not replaced; it is carried in FP-01, where a raise can follow an accepted SL (corrected at check: AU1 check B, A-019; RESOLUTION 6 (AU1)) Draft wording: «OP's "NO SL" text is carried in FP-01, where a raise can follow an accepted SL» | FP-20 (MATCH with a recorded conflict); FP-01 |
| A-020 P1-S159 (b) | CRITICAL "position has no protection" and the emergency exit while an SL from the same attempt may stand unrecorded | CONFIRMED and EXTENDED: the emergency exit's resting-exit cancel (OP L3831-3857) and the hard kill's own resting-exit cancel (capital/kill_switch.py L1605-1634, A13's) both select from the orders table, which holds no row for that SL, so neither reaches it; EXTENDED by FP-40: a BrokerTimeoutError at the SL call takes the same generic route (CRITICAL "position has no protection", emergency exit, kill) while the SL's broker state is unknown and it has no row; FP-01's intent cite is OP L2852-2859 (added at check: AU1 check B, A-020; RESOLUTION 4, 6 (AU1)) | FP-01 (ISSUE, latent); FP-02 for the shutdown route |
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
| A-034 P1-S159 (p) | no first protection after a restart (ENTRY rows not rehydrated) | CONFIRMED and EXTENDED: the monitor re-tracks non-terminal ENTRY rows (broker/order_monitor.py L386-440; core/state_store.py L1057-1075, no leg predicate), so such a fill reaches OP and is dropped: route (a) reads with `get` (OP L1775-1776) and returns at L1778-1780 (routes (b) and (c) return after their pops at L1813-1815, L1945-1946); the silent drop under a comment that does not describe this case is a static ISSUE counted once in LC-05 (FP-41's finding; FP-16's UNKNOWN stands for what then protects the position) (corrected at check: AU1 check B, A-034; RESOLUTION 4, 6 (AU1)) Draft wording: «so such a fill reaches OP and is dropped at the pop (OP L1778-1780)»; what protects the position is P7's and A12's | FP-16 (UNKNOWN / NOT ESTABLISHED) |
| A-035 P1-S159 (q) | exit rows carry a literal protocol and no intent | CONFIRMED; NARROWED: on the committed wiring a DELIVERY intent takes the GTT branch (FEE L151; main.py L3027-3045), so the derived MIS product differs from the trade's only on a non-committed wiring (latent) | FP-17 (ISSUE, latent, with MATCH parts) |

#### 5.2.2 UNKNOWN items allocated to AU1 and the part-level H34 list

UNKNOWN items allocated: none (slice section D: 0 lines). Part-level H34 list (P1-S158, STUDY section 17 map), each
kept UNKNOWN / NOT ESTABLISHED:

| P1-S158 item (A11-U) | Static side checked | Result | Separate static record |
|---|---|---|---|
| (1) route (c) with `qty_filled > 0` occurred (U-02) | route (c) is reachable when no OrderPartiallyTerminated preceded it (OP L2017-2022, L2023-2087) | UNKNOWN / NOT ESTABLISHED | FP-22 (MATCH, static) |
| (2) double delivery on route (a) (U-04) | route (a)'s guard is the `get` at OP L1775-1780 and its pop at L2098-2100 is untested (P1-S018), so a second delivery returns only if it arrives after the first `_handle_entry_fill` popped the row (routes (b), (c): pops at L1810-1815, L1942-1946) (corrected at check: AU1 check B, draft 2.2 row (2); RESOLUTION 6 (AU1)) Draft wording: «the pop under the lock makes a second delivery return (OP L2098-2100; L1810-1815; L1942-1946)» | UNKNOWN / NOT ESTABLISHED | FP-22 |
| (3) duration of the synchronous work (U-07) | the work runs on the publisher's thread inside `publish()` (core/events.py L300-340) | UNKNOWN / NOT ESTABLISHED (A10 AL-10 stays UNKNOWN) | FP-21 |
| (4) a non-BrokerError from the target call left an accepted SL unrecorded (U-09) | the route exists (LIM L465-474; OP L2909-2945) | UNKNOWN / NOT ESTABLISHED | FP-01, FP-02 (ISSUE) |
| (5) a 0.0 fill price reached the protective code (U-10) | 0.0 reaches routes (b) and (c) unchecked (OP L1833, L2024) | UNKNOWN / NOT ESTABLISHED | FP-14, FP-15 (ISSUE) |
| (6) a process outside the code watched the CRITICAL lines (U-09) | routes whose only signal is a CRITICAL log (OP L2567-2577, L2653-2658) | UNKNOWN / NOT ESTABLISHED | FP-03, FP-06 |
| (7) protective orders recorded as placed were working at the broker (U-06) | the after-check reads local rows only (OP L4248-4262) | UNKNOWN / NOT ESTABLISHED | FP-04 (ISSUE) |
| (8) production values of the keys read (U-01) | committed values: `sl_limit_offset_pct` 0.005, `smart_tgt.enabled` true, `trigger_pct` 0.005, `step_pct` 0.003 (FACT about the file) | UNKNOWN / NOT ESTABLISHED | FP-25, FP-10, FP-35 |
| (9) how often the R:R fallback was used (U-02) | `_resolve_fill_rr` falls back with a WARNING (FH-36, cited only) | UNKNOWN / NOT ESTABLISHED | none (cited only) |
| (10) a process stop left accepted orders unrecorded (U-08) | shutdown route FP-02; no-row routes FP-05 | UNKNOWN / NOT ESTABLISHED | FP-02, FP-05 |
| (11) R-15's low-trigger case reached the code (U-02) | LIM L374-379 calls the helper; its ValueError precedes the SL call (A09 PD-04, A11 side in 2.3) | UNKNOWN / NOT ESTABLISHED | none (added side, disposition in AU3) |
| (12) runtime truth of the legacy claims on the verdict (U-18) | HISTORICAL texts (docs/SYSTEM_MAP.md L1407; docs/incident/2026-09-03_naked_position_ANANTRAJ.md L184-185, L199-200) | UNKNOWN / NOT ESTABLISHED | FP-04 |
| (13) prices submitted after the adapter's snap (U-06) | the rows hold the pre-snap values (OP L2996-3018; adapter L564-569, A04's) | UNKNOWN / NOT ESTABLISHED | FP-04 |
| (14) what the broker did with each returned id (U-14) | a non-empty id is treated as placed (LIM L410-414, L492-502) | UNKNOWN / NOT ESTABLISHED (A04's contract) | FP-04 |

#### 5.2.3 Inherited items and records allocated to AU1

Original fields quoted unchanged from EV-HO (ledger Revision 3; "…" as there).

| Item | Original topic, ID, owner, classification, status, treatment (quoted) | A11's side | Record(s) |
|---|---|---|---|
| B-091 L1-091 (also AU3) | A10 AS-01. Owner: "A10 (the selection, OP L961, and the absent reader); A02 (the field's definition, A02 T-14 unchanged); A07 (the field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the adapter, OA-22 unchanged); A11 (the sma…". Classification: "ISSUE. FACT (the wiring and the absent reader); HISTORICAL (the sources); INTERPRETATION (no effect of the strategy field). Basis: the sources confli…". Status: "OPEN QUESTION". Treatment: "A10 batch 4, item 1, T3: treatment OPEN (Open Issues Register A10-17); its finalised Phase 2 consideration carried forw…" | Every first protection takes the LIMIT_TRIPLE route; the CO first protection and the CO-gated SmartTgt registration are unreachable on the committed wiring; the registration does not test `smart_tgt.enabled` | FP-18 (ISSUE); FP-35 (MATCH, call side); FP-10; FP-09 and FP-19 (CO route, latent) |
| B-092 L1-092 (also AU4) | A10 AS-09. Owner: "A10 (the placer's holdings, comment and cancel arguments); A04 (the cancel's default, OA-22 unchanged; the injection contract, CS-11 unchanged).". Classification: "ISSUE (minor, with a latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): two routes to one adapter, one through private attributes, against the…". Status: "OPEN QUESTION". Treatment: "A10 batch 6, item 3, T3: treatment OPEN (Open Issues Register A10-30); its finalised Phase 2 consideration carried forw…" | P1's three exit-side calls use the same lookup (OP L4592-4595) and the default variety; P1's exit legs are all "regular" (OP L2593, L3003, L3014, L3244), so the default is the right variety on P1's routes; the one-argument call at L3267 cannot bind | FP-34 (MATCH, P1 calls L2608, L3038); FP-09 (L3267) |
| B-093 L1-093 | A10 AS-11. Owner: "A10 (the body and the log); A14 (delivery); A11 (the protective orders and the smart-target registration, unchanged).". Classification: "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…". Status: "OPEN QUESTION". Treatment: "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2 consideration carried forw…" | No protective order exists when ORDER PLACED is sent (exits are placed only at the fill); no A11 alert reports the real protection state on the success route; the smart-target line announces a registration that is never reached | FP-13 (ISSUE); FP-18 |
| B-095 L1-095 | A10 AL-08. Owner: "A10 (the conversion and the absent check); A04 (the published figures, MO-12 unchanged); A09 (`commit_to_used`, `calc_tgt_price` with 0.0); A11 (the protective legs).". Classification: "ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. Basis: A10 accepts a price that FIX-013 and the schema describe as the actual fill and, on the fall…". Status: "OPEN QUESTION". Treatment: "A10 batch 8, item 2, T3: treatment OPEN (Open Issues Register A10-37); its finalised Phase 2 consideration carried forw…" | With `entry_fill` 0.0 the side check is off; LONG target `|sl| x rr`, verified 1; SHORT target negative: SL-only with band data, else the adapter's ValueError after the SL was accepted | FP-15 (ISSUE, latent); FP-14; FP-01 |
| B-097 L1-097 (also AU2) | A10 AL-15. Owner: "MATCH (continuation as the docstring and the BL-4 comment state); failure handling; owner A10 (the continuation); A09 (LR-05, FL-16, FL-07 unchanged: the ledger consequences); A04 (CG-02 unchanged; disposed as an A11 pointer unde…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)" | Protective placement still runs after a commit or record failure; P1's code reads no kill-switch state before placing; a record failure leaves the status outside OPEN, which the retry query then misses | FP-36 (ISSUE, with a MATCH part: placement under HARD_KILL against the adjacent comment OP L2129-2135 and the kill switch's texts capital/kill_switch.py L6, L512-516, L694-698, IS-420; A10's AL-15 classification, MATCH, owner and treatment unchanged) (corrected at check: AU1 check B and E, B-097; RESOLUTION 2.1) Draft wording: «FP-36 (MATCH)»; FP-12 |
| B-098 L1-098 | A10 AL-18. Owner: "MATCH (the handoff where and as OP-NS1 to NS3 state; the synchronous mode as OP:690-691 states); flow and state, failure handling; owner A10 (the call sites); A11 (whether its methods raise; their duration); A04 and A01 (the watc…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)" | P1's methods can raise into the handlers: before the `try` (OP L2872-2894, L3166-3188), at L2994-2995 and L3235-3236, and at L3267; the bus logs and raises EventDispatchError to the publisher (core/events.py L300-340) | FP-21 (MATCH); FP-05, FP-09, FP-14 |
| B-099 L1-099 (also AU2) | A10 AL-20. Owner: "MATCH (A10's calls against A10's own texts: the fill-based target, the ratio fallback, the fill as the gate reference, the fail-open precondition, `placeable` read everywhere); logic and calculation (inputs and use), flow and sta…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)". Treatment: "n/a (MATCH)" | LIM reads `placeable` for both legs (LIM L328, L352) and routes SL-unplaceable to the generic route and TGT-unplaceable to SL-only; the clamped prices are the ones sent and stored | FP-27 (MATCH); FH-36 cited only |

Items for which AU1 is an added side (primary part elsewhere):

| Item | Original (quoted from EV-HO) | A11-side facts (AU1) | Record(s) |
|---|---|---|---|
| R-15 A09 PD-04 | "ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION." Status "OPEN QUESTION". Owner text: "A09 (the helpers); A02 (the loader's caps), A10, A11 and A12 (the callers), interface." | LIM L374-379 calls `calc_sl_limit_price` with the trigger after the clamp and the configured offset (main.py L3021: 0.005); a ValueError from it (trigger <= 0) or a limit of 0.0 (SELL trigger below about 0.0503, PD-04) arises before the SL call, so no order is placed and OP's generic route follows (emergency exit, hard kill) | FP-14 (part); disposition in AU3 |
| R-49 A09 PD-19 | "MATCH (AUDIT table; not in AFR)". Owner text: "MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (…). Owner A09; A10 and A11 (the callers, interface)." | The first placement calls `calc_tgt_price` at OP L2872 and L3166 (FH-36, cited only) with the fill price and `_resolve_fill_rr`; the result is passed as `tgt_price` and becomes the after-check's intended value | FP-15, FP-04; disposition in AU5 |
| R-52 A10 AX-04 | "MATCH (AUDIT table; not in AFR)". Owner text: "MATCH (the consumer side of the two keys). …" | OP L2230-2231 read `trigger_pct` and `step_pct` only inside the CO-gated block (OP L2204-2208), unreachable on the committed wiring | FP-35; disposition in AU3 |
| R-53 A10 AX-07 | "MATCH (AUDIT table; not in AFR)". Owner text: "MATCH (A10 side of XC-06): the placer's reference stays `None`, as the later "expected-absent" texts and the manager's own comment state; …" | `breakeven_manager` is not passed by main.py (L3061-3088), so the registration at OP L2173-2178 never runs; its `strategy_obj` condition can never hold (`_FillEntry.__slots__`, OP L498-503) | FP-35; disposition in AU3 |

#### 5.2.4 Function coverage (E-IDs)

None allocated (slice section E: 0 lines); AU1's code lies in A10's files.

#### 5.2.5 FH coverage (slice section F: 17 lines)

| FH row (AU1 branches) | Outcome |
|---|---|
| FH-01 receiving side of the six calls: route (a) OP L2157, L2165 | FP-21 (MATCH); FP-14 |
| FH-01 route (b) OP L1882, L1890 | FP-22 (MATCH); FP-14, FP-15; FP-13 (alert after the call) |
| FH-01 route (c) OP L2072, L2080 | FP-22 (MATCH); FP-15 |
| FH-01 return values unread; exceptions into the handlers | FP-21; FP-05, FP-09, FP-14; the lookup-miss branches (OP L1778-1780, L1813-1815, L1945-1946: return with no log): LC-05 (FP-41's finding, counted once there; route (a)'s guard is the `get`, OP L1775-1780) (added at check: AU1 check B, FH-01; RESOLUTION 4) |
| FH-05 call side, BreakevenManager OP L2172-2199 | FP-35 (MATCH; managers' side AU3) |
| FH-05 call side, SmartTgtManager OP L2201-2240 | FP-35 (MATCH); FP-18, FP-10 (managers' side AU3) |
| FH-06 guard (zero quantity) OP L2863-2868 | FP-23 (MATCH) |
| FH-06 target recalculation OP L2872-2894 (FH-36 call) | cited only (D-49, D-52 D1), citing record FP-15 |
| FH-06 placement call and exception route OP L2896-2945 (LTP route; generic route) | FP-39 (MATCH, LTP route); FP-27 (MATCH, SLUnplaceableError); FP-01, FP-02 (ISSUE); FP-40 (ISSUE: the BrokerTimeoutError sub-cases of the placement call, the generic route for an SL timeout and the SL-only route for a target timeout) (added at check: AU1 check B, FH-06; RESOLUTION 4) |
| FH-06 GTT result OP L2951-2953 | AU5's (DELIVERY); not audited here |
| FH-06 SL-only result OP L2961-2975 | FP-20 (MATCH with a recorded conflict); FP-03 (FP-20 narrowed by FP-40) (added at check: AU1 check B, FH-06; RESOLUTION 4) |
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
| FH-10 SL leg LIM L368-426 | FP-24 (MATCH), FP-25 (MATCH); FP-40 (a BrokerTimeoutError at the SL leg, treated as a rejection by `except BrokerError` at LIM L392) (added at check: AU1 check B, FH-10; RESOLUTION 4) |
| FH-10 TGT leg and SL-only returns LIM L428-503 | FP-20; FP-01, FP-02; FP-40 (a BrokerTimeoutError at the TGT leg, treated as a rejection by `except BrokerError` at LIM L475) (added at check: AU1 check B, FH-10; RESOLUTION 4) |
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

#### 5.2.6 STUDY coverage (slice section G: 13 lines)

| STUDY subsection | Records |
|---|---|
| 3.1 The handoff receipt | FP-21, FP-22, FP-23, FP-14, FP-16, FP-18; LC-05 (FP-41's finding: the receiving side's silent lookup miss after a restart); FP-36 (the receipt after a commit failure under a hard kill; result changed to ISSUE) (added at check: AU1 check B, STUDY 3.1; RESOLUTION 2.1, 4) |
| 3.2 The manager registrations (call side) | FP-35, FP-10, FP-18 |
| 3.3 The first protective placement | FP-20, FP-24 to FP-31, FP-37, FP-39, FP-01, FP-02, FP-05, FP-08, FP-09, FP-19; FP-40 (BrokerTimeoutError at a protective leg) (added at check: AU1 check B, STUDY 3.3; RESOLUTION 4) |
| 3.4 Proof of protection | FP-03, FP-04, FP-15, FP-32, FP-33 |
| 3.5 Cancels at the first protection | FP-34, FP-09, FP-28 |
| 3.6 Tracking after the first protection | FP-29, FP-06, FP-17 |
| 3.7 FH-35 as used and the keys read | FP-38, FP-10, FP-25, FP-35 |
| 3.8 Locks, threads, restart, errors, precision | FP-21, FP-29, FP-16, FP-01, FP-14, FP-04; FP-40 (errors: the timeout class); LC-05 (FP-41's finding: restart); FP-36 (threads: P1's placement concurrent with the kill's flatten thread; ISSUE after correction) (added at check: AU1 check B, STUDY 3.8; RESOLUTION 2.1, 4) |
| 3.9 Cited-only rows FH-36 and FH-38 | cited only (2.5) |
| 3.10 Inherited items and M1 records | 2.3 (B-097's record FP-36 now ISSUE, with a MATCH part) (added at check: AU1 check B, STUDY 3.10; RESOLUTION 2.1) |
| 3.11 UNKNOWNs and points for the AUDIT | 2.1, 2.2 |
| 3.12 Boundary pointers and scope questions | section 5; section 12 |
| P1-S001 to P1-S164 and P1-M01 to P1-M04 (168) | read in full; statements without a source or wrong at the baseline: section 11 (RO-01 to RO-04) |

### 5.3 ISSUE and UNKNOWN records
STATUS: DONE (records FP-01 to FP-19)

##### FP-01 — An exception other than BrokerError from the target call after the SL was accepted: OP treats it as "no protection", runs the emergency exit and the hard kill, and the accepted SL is left working with no orders row, no tracking and no cancel (ISSUE, latent; KNOWN DEFECT considered, not given)

- **Area and flow:** LIM.place_exits: SL call accepted (LIM L381-391, id tested at L410-414) → TGT call (LIM L465-474)
  raises an exception outside the BrokerError hierarchy (the only handler is `except BrokerError`, LIM L475) → out of
  FEE.place_deferred_exits (FEE L205-211) → OP `_place_limit_triple_exits` `except Exception` (OP L2909) →
  `_is_ltp_validation_error` false (OP L3330-3345) → CRITICAL (OP L2922-2938) → `_emergency_market_exit` (OP
  L2940-2943), whose first step `_cancel_trade_resting_exits` selects SL/TGT rows from the orders table (OP L3831-3857,
  called at L3879) → `_fire_hard_kill_for_unprotected_position` (OP L2944); the kill's own resting-exit cancel also
  selects from the orders table (capital/kill_switch.py L1598-1634; A13's, consequence only).
- **Issue category:** Failure handling; Flow and state (broker state against local state); Intended against actual
  (log text against state). Examined also: logic and calculation (the exception-class test), consistency across
  components (LIM's catch against OP's reading of a raise), weakness.
- **Intended behaviour and source:** IS-025 (OP L2850-2859 (L2852-2853: "place_deferred_exits raises BrokerError → position is live with NO SL"; L2857-2859: "TGT succeeded after SL failure is not possible ... If the protocol raises, either nothing or only SL is placed") (corrected at check: AU1 check A, FP-01 (1); RESOLUTION 6 (AU1)) Draft wording: «OP L2850-2857»: "place_deferred_exits raises BrokerError → position is
  live with NO SL" and "If the protocol raises, either nothing or only SL is placed": the docstring names the "only SL"
  outcome); IS-023 (LIM L84-86: "A genuine SL failure (position truly unprotected) still raises"); IS-022 (LIM
  L294-298: "Raises: BrokerError on any leg failure ... position has only SL if TGT failed"); IS-029 (FIX-190 Bug E,
  OP L3877-3878: "cancel this trade's resting SL/TGT FIRST so they don't survive as orphans that later re-fire into a
  naked position"); IS-060 (capital/kill_switch.py L1599-1601, the same purpose for the kill's flatten); IS-028
  (forensics document L133-138: the emergency flatten "cancels this trade's resting exits (Bug E)", the kill's sweep "a
  second, independent reverse-aware backstop"). All HISTORICAL.
- **Actual code path:** LIM L381-426, L465-502; broker/zerodha_adapter.py L560-562 (`_validate_place_order`; ValueError
  "price must be > 0 for LIMIT" at L2106-2109) and L622 (limiter; BrokerRateLimitError is a BrokerError,
  core/exceptions.py L243; RateLimitAbortedError is not, L284: FP-02); OP L2896-2945, L3831-3857, L3860-3880;
  capital/kill_switch.py L1605-1634.
- **Actual behaviour and effective value:** FACT: when the TGT call raises an exception outside the BrokerError
  hierarchy after the SL call returned a non-empty id, `place_exits` returns nothing and the SL's ids are lost with its
  frame (precision: the SL broker id survives only in LIM's INFO log `limit_triple.sl_placed`, LIM L416-426; the CRITICAL that names `sl_still_standing`, LIM L476-488, is not reached on this route) (added at check: AU1 check A, FP-01 (3); RESOLUTION 6 (AU1)); no ExitLegsResult reaches OP, so OP writes no orders row, no fill-map row and no tracking for that SL. FACT: OP
  logs CRITICAL "... ENTRY filled but SL/TGT placement raised; position has no protection" (OP L2923-2926), calls the
  emergency exit, whose resting-exit cancel finds only orders rows (none exists for this SL), then the hard kill, whose
  resting-exit cancel reads the same table. INTERPRETATION: the accepted SL stays working at the broker after the
  position is closed; if it triggers later it opens a position in the other direction, the outcome the Bug E texts
  name. The exceptions that can arise at the TGT call: ValueError from the adapter's validation when the target is not
  positive (a SHORT entry with a 0.0 fill price and no band data, P1-S081, P1-S146; FP-15), or another non-BrokerError
  inside the adapter. Production occurrence: UNKNOWN / NOT ESTABLISHED (P1-S158 (4)).
- **Evidence and reasoning:** P1-S036, P1-S037 and its Resolution (P2-M04), P1-S078, P1-S081, P1-S131, P1-S146 (lead:
  P1-S037; P2-M04). The OP docstring names the "only SL is placed" outcome of a raise, yet the handler applies the
  "NO SL" treatment to every raise; both cancel mechanisms that the Bug E texts describe select local rows, so by
  construction they cannot reach an order whose id never returned to OP.
- **Result and classification:** ISSUE. FACT (the catch, the route, the selects); HISTORICAL (the sources);
  INTERPRETATION (the surviving SL's later effect). Basis: intended against actual: Bug E's stated purpose (no orphan
  resting exit after an emergency flatten) is not met on this route, and the CRITICAL text states the opposite of the
  possible state. KNOWN DEFECT considered: (a) holds (the Bug E cancel and the kill's resting-exit cancel are the
  mechanisms for orphan exits before a flatten); (b) holds for the case (a select on the orders table cannot return an
  order never inserted: certain by the code's semantics); (c) not established: the code says it handles the case (OP L2857-2859; L2856 is "we are inside an event handler; the reconciler is the backstop.") (corrected at check: AU1 check A, FP-01 (2); RESOLUTION 6 (AU1)) Draft wording: «(OP L2856-2857)», but whether a non-BrokerError can follow an accepted SL under the documented set-up rests on a server
  answer whose form is not established (a 0.0 average price published by the monitor, A04's; A10 AL-08) or on an
  adapter-internal failure that is not established; (d) holds (every intent source found wants resting exits cancelled
  before a flatten). Not given.
- **Severity or impact:** latent (needs a 0.0 fill price on a SHORT entry without band data, a server answer outside the
  established ones, or another non-BrokerError at the TGT call). Not minor: it affects the detection of an orphaned
  protective order, the state after recovery and the operator's view (the CRITICAL text).
- **Owner:** A11 (OP's exception route and LIM's catch on the exit legs; the files stay A10's). A04 (the adapter's
  exceptions and validation: contract cited); A13 (the kill's resting-exit cancel: consequence only); A10 (the 0.0
  price at the handoff, AL-08).
- **Cross-reference:** FP-40 (a BrokerTimeoutError at the TGT is a BrokerError and is caught at LIM L475; it is outside FP-01) (added at check: AU1 check A, FP-01; RESOLUTION 4); P1-S159 (b), (i); FP-02; FP-14; FP-15; A10 AL-08 (L1-095); P2-M04 (AU2's emergency exit);
  P1-S158 (4).
- **Depends on:** none (the RateLimitAbortedError route is FP-02).
- **Rama:** Rama's intent would be needed on whether a raise after an accepted SL was meant to be handled as an
  unprotected position (section 8, Q-01).

##### FP-02 — The shutdown-window rate-limit route: a RateLimitAbortedError at the target call after the SL was accepted leaves the SL working and unrecorded before the emergency exit and the hard kill (ISSUE, latent; depends on P7-S132)

- **Area and flow:** LIM TGT call (LIM L465-474) → adapter live path `self._rl.acquire(...)` (broker/zerodha_adapter.py
  L622, before the SDK `try` at L638) → `RateLimiter.acquire` raises RateLimitAbortedError when the shutdown event is
  set during its wait (broker/rate_limiter.py L236-244) → not caught by LIM (L475 catches BrokerError only;
  RateLimitAbortedError derives from TradingSystemError, core/exceptions.py L284) → OP generic route (OP L2909-2945) as
  in FP-01.
- **Issue category:** Failure handling (shutdown); Flow and state. Examined also: consistency across components (the
  limiter's exception class against LIM's catch), weakness.
- **Intended behaviour and source:** as FP-01 (IS-025, IS-023, IS-029, IS-060); the exception's own
  docstring (core/exceptions.py L285-292, IS-061): "Raised when a RateLimiter.acquire() call is waiting for tokens
  but the system shutdown_event fires. This allows graceful shutdown" and "shutdown is an expected operation, not a
  failure". HISTORICAL.
- **Actual code path:** broker/zerodha_adapter.py L620-622; broker/rate_limiter.py L236-244; LIM L465-490; OP
  L2909-2945; A04 RECONCILED TOPIC RECORD L101 ("PENDING left if the limiter raises", A04's).
- **Actual behaviour and effective value:** FACT: at the TGT call the abort is raised before any SDK call, so no TGT
  is sent; the SL accepted moments earlier has no row, no tracking and no cancel (FP-01's mechanism); OP logs "position
  has no protection", runs the emergency exit (its own placement goes through the same adapter and limiter; what that
  does during shutdown is P2's) and the hard kill. INTERPRETATION: an "expected operation, not a failure" by the
  exception's docstring reaches the handling written for an unprotected position. Whether a fill-time placement runs
  inside the shutdown window, and which topic follows that route, is P7-S132's question (OPEN FOR RAMA); not answered
  here.
- **Evidence and reasoning:** P1-S037, P1-S078, P1-S131, P1-M01 (lead: P1-S131; P7-S132). Code lines above.
- **Result and classification:** ISSUE (A11-side facts only). FACT; HISTORICAL; INTERPRETATION. Basis: as FP-01
  (intended against actual for Bug E's purpose; the CRITICAL text against the possible state). KNOWN DEFECT
  considered: (a) holds; (b) holds (as FP-01); (c) not established (whether the case arises in the documented shutdown
  sequence depends on P7-S132, OPEN FOR RAMA); (d) holds. Not given.
- **Severity or impact:** latent (needs an entry fill handled while the shutdown event is set and the limiter waits).
  Not minor (orphaned protective order; recovery state).
- **Owner:** A11 (A11-side facts); A04 (limiter and adapter: contract cited); A01 (the shutdown sequence, cited only);
  which topic follows the route: P7-S132, OPEN FOR RAMA, not decided here.
- **Cross-reference:** P1-S159 (i); FP-01; P1-S158 (10); P7-S132.
- **Depends on:** P7-S132 (OPEN FOR RAMA).
- **Rama:** P7-S132 stays OPEN FOR RAMA; no further intent question from this record.

##### FP-03 — The SL-only route records "TGT unplaced (SL standing; TGT retry queued)" whatever the helper did, and opens with a CRITICAL log whose detail says "NOT escalating" (ISSUE)

- **Area and flow:** OP `_place_limit_triple_exits` SL-only branch (OP L2961-2975) → `_persist_sl_only_protected` (OP
  L2554-2658: CRITICAL L2567-2577; resolver None L2578-2583; insert L2585-2600; persist failure L2601-2612; retry flag
  L2619-2629; fill map and tracking L2631-2652; tracking failure L2653-2658) → returns None on every route → OP
  L2969-2974 `record_exits_verification(trade_id, 0, "TGT unplaced (SL standing; TGT retry queued)")`.
- **Issue category:** Flow and state (stored verdict against state); Failure handling; Intended against actual (log
  level against its own text). Examined also: consistency across components (LIM logs the same expected route at
  WARNING), weakness (audit trail).
- **Intended behaviour and source:** IS-031 (OP L2966-2968: "record the verdict (readable). No fresh alert — the
  SL-only state is an expected, handled condition (FIX-190 Bug C: SL is standing, TGT is owed to TGTRetryManager)");
  IS-034 (OM L275-281: detail is "'ok' or a human-readable description of what mismatched", "available for
  audit/reports"); IS-030 (OP L2558-2565: "persist + track an SL-only protected position ... Does NOT
  emergency-exit or HARD_KILL — a missing TGT is an opportunity cost"); IS-023 ("The caller keeps the SL and must
  NOT treat this as POSITION_UNPROTECTED"). HISTORICAL.
- **Actual code path:** OP L2554-2658, L2961-2975; OM L272-287; LIM L452-463 (the NOCIL SL-only route logged at WARNING)
  and L475-502 (target failures logged CRITICAL "NOT escalating").
- **Actual behaviour and effective value:** FACT: the helper returns None on all its routes and the caller writes the
  same verdict after it: (i) resolver None: hard kill fired, no row, no flag, the SL left working; (ii) persist
  failure: the SL's cancel attempted and the hard kill fired, no flag; (iii) flag failure: WARNING only; (iv) tracking
  failure: CRITICAL only. On (i) and (ii) the stored "SL standing; TGT retry queued" is false (no retry flag was set; on
  (ii) the SL was asked to be cancelled); on (iii) "retry queued" is false. FACT: every SL-only entry, including the
  NOCIL wrong-side route that LIM itself logs at WARNING (LIM L453), first logs CRITICAL with the detail "...; NOT
  escalating" (OP L2567-2577). INTERPRETATION: the verdict columns cannot tell a working SL with a queued retry from a
  cancelled SL after a hard kill; the CRITICAL level on what the comment calls an expected, handled condition, and the
  lack of level on the true failures (iii), conflict with IS-031.
- **Evidence and reasoning:** P1-S085, P1-S086, P1-S087 to P1-S091, P1-S102 (lead: P1-S091). The write at OP L2970 is
  unconditional after a call whose result is None by declaration (OP L2557).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: a stored status text written
  regardless of the outcome it describes (flow and state; integrity of the audit trail) against IS-031 and
  IS-034; and the log level against its own detail. KNOWN DEFECT considered: (a) holds (the verdict write); (b)
  holds on routes (i) and (ii) (the write is unconditional, so the text is wrong for certain there); (c) fails for
  route (i) (the resolver is always wired, main.py L2349, L3070) and is not established for route (ii) (whether a
  persist failure arises at this point under the documented set-up is not established); (d) holds. Not given.
- **Severity or impact:** route (i) latent (needs a wiring without a product resolver). Route (ii): no severity word
  (a database failure is not a configuration, switch, wiring or server answer); impact: the integrity of the audit
  trail and the detection of a position whose stop was cancelled. The level part affects operator awareness. Not minor. Added part (missed configuration read site, IS-423): the verdict text "TGT retry queued" (OP L2970-2972) and the INFO "tgt_retry_flagged" are also false for every SL-only trade when `tgt_retry.enabled` is false: the key (config/system_config.yaml L486-487, committed `true`; comment "standalone TGT retry — re-place a TGT left unplaced by FIX-190 Bug C (SL still protects)") is passed only to TGTRetryManager (main.py L3143-3155, `enabled=tgt_cfg.enabled` L3153; orders/tgt_retry_manager.py L81, L103) and is not read by P1, which flags and writes "retry queued" regardless; latent (needs the switch set to `false`). (added at check: AU1 check A, FP-03; RESOLUTION 6 (AU1))
- **Owner:** A11 (files A10's); A03 (the verdict columns: A11's own write only).
- **Cross-reference:** P1-S159 (c); FP-05 (route (i)); FP-06 (route (iv)); FP-12 (route (iii)); FP-20 (the SL-only
  behaviour); FP-33 (the write).
- **Depends on:** none.
- **Rama:** not needed for the classification (the code's own comment states the intent).

##### FP-04 — The first-placement after-check reads only the orders rows just written from the protocol's own values, before the adapter's tick snap, and no broker state; its docstring says the rows "mirror what was sent to the broker"; `tgt_ok` is set and never read; the tolerance is a literal (ISSUE with MATCH parts)

- **Area and flow:** OP `_verify_exits_placed` (OP L4213-4385) at its P1 callers OP L3120-3126 (LIMIT_TRIPLE) and
  L3322-3326 (CO_PLUS_TGT): read `OM.get_orders_for_trade` (OP L4248-4255; OM L763-769, `ORDER BY placed_at`) →
  `_live` (OP L4257-4262, `_TERMINAL_ORDER_STATUSES`) → SL check (OP L4270-4298) → TGT check (OP L4300-4324) → verdict
  (OP L4326-4331) → INFO log (OP L4334-4344) → `record_exits_verification` (OP L4347-4353) → alert on a mismatch (OP
  L4358-4385). The rows were inserted by the same method moments before (OP L2996-3025; L3237-3253).
- **Issue category:** Intended against actual (the check's purpose and its "mirror" claim); Weakness (a verification
  that cannot see the broker; a computed flag unused; a literal tolerance). Examined also: logic and calculation
  (tolerance, clamp explanation), flow and state (what the verdict asserts), consistency across components (rows
  against the adapter's snapped values).
- **Intended behaviour and source:** IS-033 (OP L4225-4229: "verify the just-placed SL/TGT exits landed at the
  intended price + qty. ALERT-ONLY — never cancels or re-places"; L4231-4232: "Ground truth = the persisted exit order
  rows (which mirror what was sent to the broker)"; L4243-4246 (corrected at check: AU1 check A, FP-04 (1); RESOLUTION 6 (AU1)) Draft wording: «L4244-4247»: SL missing or wrong CRITICAL, TGT WARN, clamp-explained
  "verified=1, no alert"); IS-035 (tests/unit/test_slice1_rr_aftercheck.py L245-L370: the same mapping and the CO
  case); IS-062 (HISTORICAL accounts: docs/SYSTEM_MAP.md L1407, a clamp-caused mismatch before the clamp-aware
  comparison; docs/incident/2026-09-03_naked_position_ANANTRAJ.md L184-185 and L199-200, a trade row with
  `exits_verified = 1`, "ok", described as having spent about 2.5 minutes "without working exits").
- **Actual code path:** OP L4182-4193 (`max(0.05, abs(intended) * 0.002)`, L4192), L4195-4211, L4213-4385; OP
  L2996-3018 (rows from `legs`), L3120-3126 (intended SL = `fill_entry.sl_price`, intended TGT = `actual_tgt_price`,
  clamp prices = `legs.sl_trigger_price` / `legs.tgt_price` when clamped); LIM L410, L492, L504-525 (only the ids of
  the adapter's PlacedOrder are kept); broker/zerodha_adapter.py L564-569 (`_snap_order_to_tick` after validation;
  A04's).
- **Actual behaviour and effective value:** FACT: the check reads only local rows, on the publishing thread, with no
  broker read; the stored SL trigger, SL limit and TGT price are the protocol's values, while the adapter snaps price
  and trigger to the tick after validation and LIM keeps none of the snapped values; the rows therefore hold the
  submitted price only where no snap changed it (the SL limit is already tick-rounded by `calc_sl_limit_price` at the
  default tick, orders/price_math.py L208-213 (L214 is `else:`) (corrected at check: AU1 check A, FP-04 (2); RESOLUTION 6 (AU1)) Draft wording: «orders/price_math.py L209-214»). FACT: for the rows just written a price difference can only be the
  clamp's, which the check is given as the explanation (OP L3124-3125), so on the first placement it can detect only another non-terminal row of the same leg read first, more than one live row of a leg (flagged `DUPLICATE_SL` / `DUPLICATE_TGT`, OP L4278-4284, L4307-4310; comment "LAYER 4 (RAMCOIND fix, 25-Jun): >1 live SL = a same-path double place ... this is the cheap placement-time guard", IS-422: a further MATCH part), or a quantity difference; a failed read logs ERROR and returns with no verdict written (OP L4250-4255), a further route with no after-check (corrected at check: AU1 check A, FP-04 (3), (4); RESOLUTION 6 (AU1)) Draft wording: «on the first placement it can detect only another non-terminal row of the same leg read first, or a quantity difference» (not expected, the rows store
  `qty_filled`). FACT: `tgt_ok` is assigned (OP L4301, L4305, L4310, L4321, L4324) and never read; the alert severity
  uses `sl_ok` only (OP L4359). FACT: the tolerance floor is a literal 0.05 rupee, not the instrument's tick.
  INTERPRETATION: `exits_verified = 1` records that the rows match the values they were written from, not that the
  broker holds working orders at the intended prices; the HISTORICAL incident note describes exactly that gap. MATCH
  parts (FACT): alert-only; the severity mapping and the clamp explanation as the docstring and tests state; CO skips
  the SL check (OP L4270-4272) as the docstring states. Routes with no after-check: the SL-only route (FP-03) and every
  failure route (FP-01, FP-05, FP-06, FP-09).
- **Evidence and reasoning:** P1-S092 to P1-S102 (P1-S096, P1-S097, P1-S100 and P1-S101 especially) (lead: P1-S100).
  Q2: the recorded prices are those before the adapter's snap; whether they equal the effective broker values is not
  established (P1-S158 (13)); the after-check cannot establish it.
- **Result and classification:** ISSUE, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. Basis: intended against
  actual ("verify ... landed" and "mirror what was sent to the broker" against a read of pre-snap local rows only) and
  a weakness the code demonstrates (an unused computed flag; a tolerance not tied to the tick). KNOWN DEFECT
  considered: (a) holds (the check); (b) fails (the mechanism works as its docstring defines it, the rows being its
  stated ground truth; a broker-side difference is not a function it states it detects). Not given.
- **Severity or impact:** not minor: the stored verdict is read as proof of protection (P1-S102: the verdict's reader
  is a report), and it bears on the detection of an unprotected position and on the audit trail.
- **Owner:** A11 (the check; files A10's). A04 (the snap and what a returned id means: contract cited).
- **Cross-reference:** P1-S159 (d); FP-15 (0.0 fill verified); FP-03; FP-32, FP-33 (MATCH parts); P1-S158 (7), (12),
  (13), (14); Q2 (section 1.4).
- **Depends on:** none.
- **Rama:** intent on what the verdict column was meant to prove would be needed (section 8, Q-02).

##### FP-05 — Resolver None, and product resolution outside the `try`: accepted legs left with no orders row and no cancel (ISSUE, latent; KNOWN DEFECT considered, not given)

- **Area and flow:** after the protocol returned accepted legs: LIMIT_TRIPLE full result OP L2979-2992 (resolver None:
  CRITICAL and hard kill, return); CO OP L3223-3233 (the same); SL-only OP L2578-2583 (the same); the resolution itself
  `self._product_resolver.resolve(fill_entry.intent)` at OP L2994, L3235 and L2584, each outside any `try`.
- **Issue category:** Failure handling; Flow and state (broker legs without local rows). Examined also: intended
  against actual, consistency across components (the persist-failure route cancels, this route does not), weakness.
- **Intended behaviour and source:** IS-025 (OP L2860-2861 (L2858-2859 is the "only SL" sentence) (corrected at check: AU1 check A, FP-05 (1); RESOLUTION 6 (AU1)) Draft wording: «L2858-2860»: "Persist/track failures AFTER broker ack: cancel the
  broker orders best-effort, hard_kill, do not re-raise"); IS-036 (OP L3154-3155, the same for CO); OP L2980-2982 (L2983 opens the log call) (corrected at check: AU1 check A, FP-05 (2); RESOLUTION 6 (AU1)) Draft wording: «OP L2980-2983»
  (comment: "Should never happen ... Log CRITICAL so the exits-placed-but-not-persisted state is surfaced",
  IS-063); IS-059 (OP-BL8e, OP L77-81: "hard_kill ONLY fires when DB persist fails AFTER broker accepted
  orders"; written for the entry sequence: its scope over the exit legs is an INTERPRETATION). HISTORICAL.
- **Actual code path:** OP L2578-2585, L2979-2995, L3223-3236; broker/product_resolver.py L95-107 (`resolve`, L95, raises ValueError for an intent outside the four and ProductNotSupportedError when the broker is not mapped or the code is empty, docstring L106-109; the INTERPRETATION that the same resolver resolved the same intent in `_persist_entry_orders`, OP L4661, covers both classes, so (c) still fails and the latent basis holds) (corrected at check: AU1 check A, FP-05 (3); RESOLUTION 6 (AU1)) Draft wording: «(`resolve` raises ValueError for an intent outside the four)»; main.py L2349 and L3070 (the resolver always passed).
- **Actual behaviour and effective value:** FACT: on resolver None the accepted SL and TGT (or TGT, or SL) stay at the
  broker with no orders row, no tracking and no cancel; only the hard kill fires (whose resting-exit cancel reads the
  orders table: FP-01's fact). FACT: if `resolve` raised, the exception would leave the method with the legs accepted,
  no row, no cancel and no hard kill, into A10's handler (none of the six calls is wrapped) and the bus, which logs it
  and raises EventDispatchError to the publisher (core/events.py L300-340). INTERPRETATION: neither route is reached on
  the committed wiring: the resolver is always passed, and the same resolver resolved the same intent when the entry's
  orders were persisted (FH-38, cited only), so `resolve` does not raise here for an intent that reached a fill.
- **Evidence and reasoning:** P1-S040, P1-S041, P1-S053, P1-S086, P1-S109 (lead: P1-S040). Code lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: intended against actual (the
  docstring's cancel-then-kill after a broker acknowledgement is not applied when persistence is impossible) and the
  inconsistency with the persist-failure route (OP L3026-3043, which cancels). KNOWN DEFECT considered: (a) holds; (b)
  holds for the resolver-None route (no cancel is coded, so the legs stay for certain); (c) fails (the documented
  set-up always wires a resolver, and an intent that `resolve` refuses cannot reach a fill on the committed path); (d)
  holds. Not given.
- **Severity or impact:** latent (needs a wiring without a resolver, or an intent the entry path would not persist).
  Not minor (orphaned protective orders; recovery).
- **Owner:** A11 (files A10's). A01 (the wiring, cited); A04 (the resolver's contract, cited).
- **Cross-reference:** P1-S159 (e); FP-03 (route (i)); FP-06; FP-28 (the persist-failure route); A10 AL-18 (L1-098).
- **Depends on:** none.
- **Rama:** not needed.

##### FP-06 — Tracking failures after the rows persisted: the full and CO routes hard-kill without the cancel the docstring states and leave fill-map rows without tracking; the SL-only route logs CRITICAL only (ISSUE)

- **Area and flow:** full result OP L3045-3102 (fill map SL L3049-3058, `track` SL L3059-3068, fill map TGT
  L3070-3079, `track` TGT L3080-3089 in one `try`; except L3090-3102: CRITICAL, no cancel, no fill-map cleanup, hard
  kill); CO OP L3271-3306 (the same pattern); SL-only OP L2631-2658 (except L2653-2658: CRITICAL only).
- **Issue category:** Consistency across components (three routes, three treatments of one failure); Failure handling;
  Intended against actual (a docstring against an inline comment in the same method). Examined also: flow and state
  (a fill-map row for an untracked leg), weakness.
- **Intended behaviour and source:** Added at check (AU1 check A, FP-06 (2) to (4); RESOLUTION 6 (AU1)): IS-417 (OP L176-199, OP-EF2a to OP-EF2c, "EF-2 (locked 2026-04-19, Phase E.6)"), the entry-side rule for the same failure: cleanup "1. Pop any _fill_map entries this trade added pre-raise. 2. untrack() every successfully-tracked leg ... 4. Delegate to _handle_placement_failure (BL-8 helper): cancel broker orders + mark trade FAILED + release reservation" and OP-EF2b "Does NOT fire kill_switch.hard_kill ... This is "protocol-only failure" class per OP-BL8e; hard_kill is reserved for DB/broker drift scenarios"; OP L3045-3046 ("Symmetric to the place() flow above") points to that flow; these are entry-side and older than the exit-side texts, a further (stale, entry-side) conflicting source, not a replacement. OP-EF2c (OP L195-199: "Trigger today is near-impossible (new_order_id uses UUID4, collision probability ~0)") is a HISTORICAL source on the occurrence that the record calls "not established", which stands (a source's expectation is not a runtime fact). IS-424 (forensics L141-143: "HARD_KILL is now the terminal for the genuinely-unprotectable case (SL cannot be placed) and for DB/broker-drift") is a source for the kill on these routes. (added at check: AU1 check A, FP-06; RESOLUTION 6 (AU1)) IS-025 (OP L2860-2861 (corrected at check: AU1 check A, FP-06 (1); RESOLUTION 6 (AU1)) Draft wording: «L2858-2860»: "Persist/track failures AFTER broker ack: cancel the
  broker orders best-effort, hard_kill, do not re-raise"); the inline comment OP L3098-3100 (IS-064: "Do NOT
  cancel here: persistence succeeded and reconciler will catch any monitor coverage gap on the next cycle. Escalate
  since the condition is unexpected"); IS-036 (OP L3154-3155, CO: cancel and hard kill); IS-051 (OP-AR1, OP
  L163-169: "cleanup on track-failure pops the just-inserted _fill_map row"; OP L3045-3046: "Symmetric to the place()
  flow above"). HISTORICAL. The sources conflict (docstring against inline comment).
- **Actual code path:** OP L2631-2658, L3045-3102, L3271-3306; broker/order_monitor.py L281-293 (`track` raises
  ValueError when the internal id is already watched; A04's).
- **Actual behaviour and effective value:** FACT: on the full route a `track` failure leaves the SL's fill-map row
  (and the TGT's, if its `track` failed) in place without tracking; the legs stay at the broker with their rows; the
  hard kill fires; nothing is cancelled. FACT: on the SL-only route the same failure is logged CRITICAL and nothing
  else happens (no hard kill, no cleanup), and FP-03's verdict follows. INTERPRETATION: an untracked leg's fill
  publishes no event, so the trade is not closed by P4's path when that leg fills (the log text says so: "exits may not
  update DB on fill", OP L3095); the two LIMIT_TRIPLE routes treat the same failure differently, and neither as the
  docstring states; OP-AR1's cleanup is not applied on the exit side. Whether `track` can fail under the documented
  set-up (a duplicate internal id) is not established.
- **Evidence and reasoning:** P1-S043, P1-S044, P1-S056, P1-S090, P1-S116 (lead: P1-S044, P1-S090).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: a conflict between sources that the
  code resolves one way on one route (inline comment over docstring) and another way on the other (no escalation),
  with OP-AR1's cleanup absent. KNOWN DEFECT considered: (a) holds; (b) fails (each route does what its nearest text
  says; no outcome is certain to contradict every source). Not given.
- **Severity or impact:** not minor (the detection of a leg's fill and the recovery of an untracked leg are
  affected); no latent word (a duplicate-id `track` failure is not a configuration, switch, wiring or server answer).
- **Owner:** A11 (files A10's). A04 (`track`'s contract, cited); A12 (the reconciler named as backstop, cited only).
- **Cross-reference:** P1-S159 (e); FP-03; FP-29 (the success route); FP-05.
- **Depends on:** none.
- **Rama:** intent on which treatment was meant for a tracking failure would be needed (section 8, Q-03).

##### FP-07 — The hard-kill helper: a fixed "LIMIT_TRIPLE ... `_place_limit_triple_exits`" reason and source on every call, the four CO calls and the SL-only helper's two included; its docstring says "callers now run _emergency_market_exit BEFORE this", which holds for one of P1's ten calls (ISSUE)

- **Area and flow:** `_fire_hard_kill_for_unprotected_position` (OP L3780-3815): kill switch None → CRITICAL tagged
  `LIMIT_TRIPLE_EXITS_FAILED_POSITION_UNPROTECTED` (OP L3795-3801); else `hard_kill(reason="LIMIT_TRIPLE exits failed
  after ENTRY filled: <type>: <exc>", triggered_by="order_placer._place_limit_triple_exits")` (OP L3802-3809). P1's
  ten calls: OP L2579, L2611 (SL-only helper), L2944, L2988, L3042, L3101 (LIMIT_TRIPLE), L3219, L3229, L3268, L3305
  (CO). An emergency exit precedes only L2944 (OP L2940-2943).
- **Issue category:** Intended against actual (docstring against callers); Flow and state (the kill's recorded reason
  and source); Consistency across components. Examined also: failure handling.
- **Intended behaviour and source:** IS-027 (OP L3788-3793: "RATIONALE (updated 2026-07-22, behaviour unchanged):
  callers now run _emergency_market_exit BEFORE this, so at kill time the position is normally already flat — the kill
  is retained (Decision 7) as an anomaly circuit-breaker"); IS-001 (OP-NS5 update, OP L146-160: "_place_limit_
  triple_exits now runs _emergency_market_exit ... BEFORE _fire_hard_kill_for_unprotected_position"); IS-028
  (forensics document L140: "a repair exists (emergency flatten before every kill)"). HISTORICAL.
- **Actual code path:** OP L3780-3815 and the ten calls above; `git grep` of `_fire_hard_kill_for_unprotected_position`
  and `_emergency_market_exit(` over OP (exclusions on): emergency exits at OP L2940, L3622, L3643 only.
- **Actual behaviour and effective value:** FACT: every call records the same reason prefix and the same
  `triggered_by`, whether it comes from the CO method (four calls) or the SL-only helper (two calls) or from a
  persist, resolver or tracking failure rather than a placement raise. FACT: nine of P1's ten calls run no emergency exit
  first; on those routes the position is open at kill time (on the CO routes its bracket stop is working; on the
  resolver-None and tracking-failure routes the accepted legs are working). INTERPRETATION: the docstring's "normally
  already flat" describes one route (OP L2940-2944); the kill's record names a method and a protocol that did not fire it on the four CO calls (L3219, L3229, L3268, L3305), which are reached only on a wiring that selects CO_PLUS_TGT (FP-18), so the label part is latent; the SL-only helper's two calls (L2579, L2611) are on the LIMIT_TRIPLE route and `_persist_sl_only_protected`'s only caller is `_place_limit_triple_exits` (OP L2962), so their protocol and `triggered_by` are right (corrected at check: AU1 check A, FP-07; RESOLUTION 6 (AU1)) Draft wording: «the kill's record names a method and a protocol that did not fire it on six of the ten calls»; what the kill then does (its own flatten) is A13's.
- **Evidence and reasoning:** P1-S058, P1-S137 (lead: P1-S137). Code lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: intended against actual (the
  docstring and the forensics text state an emergency exit before every kill; nine of ten P1 calls have none), and a
  fixed label that misattributes the kill (flow and state of the audit trail). KNOWN DEFECT: not considered: (a) fails
  (no mechanism: neither an emergency-exit step nor a per-caller label is coded at those calls).
- **Severity or impact:** not minor: the kill's recorded reason and source (audit trail) are wrong for the four CO calls (that label part latent: reached only on a CO_PLUS_TGT wiring), and the docstring's rationale ("callers now run _emergency_market_exit BEFORE this", position already flat) is false for nine of ten calls, with no latent word for the persist and tracking routes (L2611, L3042, L3101) (corrected at check: AU1 check A, FP-07; RESOLUTION 6 (AU1)) Draft wording: «the kill's recorded reason and source (audit trail) are wrong for six calls, and the stated rationale (position already flat) is false for nine»; no protective order changes because of the label.
- **Owner:** A11 (the helper and its calls; files A10's); A13 (the kill switch: call and consequence).
- **Cross-reference:** P1-S159 (f); FP-03, FP-05, FP-06, FP-09, FP-19 (the calls); P2's calls L3626, L3647, L3702
  (AU2's).
- **Depends on:** none.
- **Rama:** not needed for the classification; whether a kill without a prior emergency exit was meant on persist,
  resolver and tracking failures is covered by section 8, Q-03.

##### FP-08 — `_circuit_limits` fails open with a DEBUG record only (or none), so the placeability gate is off for that placement without an operator-visible record (ISSUE with a MATCH part)

- **Area and flow:** LIM `_circuit_limits` (LIM L252-268) at its P1 caller LIM L319: `get_quote([symbol])`; on any
  exception DEBUG "limit_triple.circuit_limits_fetch_failed" and `(None, None)` (LIM L263-268); a quote missing or
  `None` returns `(None, None)` with no log (LIM L256-262, L268); the caller tests `if upper_c or lower_c:` (LIM L323), so
  with no band data neither leg is clamped and neither is tested for the wrong side of the fill (LIM L324-367 skipped).
- **Issue category:** Weakness (a protective check disabled without a visible record); Failure handling. Examined
  also: intended against actual (the fail-open itself), flow and state.
- **Intended behaviour and source:** IS-002 (LIM L253-254: "best-effort (upper, lower) circuit limits from a quote.
  Returns (None, None) if unavailable so the caller places prices as-is"; LIM L317-318: "Best-effort on the band fetch:
  no circuit data -> place as-is (gate fails open) and Bug C still handles any broker-side TGT rejection"); IS-049
  (LIM L304-316: the gate is the NOCIL fix; an SL unplaceable "-> the position cannot be stopped -> raise
  SLUnplaceableError"). The level of the failure record: not established. HISTORICAL.
- **Actual code path:** LIM L252-268, L319-367.
- **Actual behaviour and effective value:** FACT: the fail-open is coded as stated (MATCH part). FACT: a quote failure
  is recorded at DEBUG, and a missing quote entry is not recorded; the SL is then placed at `fill_entry.sl_price` with no
  test that it lies on the protective side of the fill. INTERPRETATION: the NOCIL gate, the only pre-placement test of
  the stop's side (FP-14), can be off for a placement with nothing at INFO or above showing it; Bug C covers a broker
  rejection of the target only, not a wrong-side stop that the broker accepts. The effective logger level of the legacy
  process is UNKNOWN / NOT ESTABLISHED (A01's and A02's).
- **Evidence and reasoning:** P1-S071, P1-S083 (lead: P1-S083).
- **Result and classification:** ISSUE, with a MATCH part (the fail-open). FACT; HISTORICAL; INTERPRETATION. Basis:
  intent on the record level is not established; the weakness the code itself demonstrates is that a protective check
  stated as such (IS-049) is disabled without an operator-visible record. KNOWN DEFECT considered: (a) holds; (b)
  fails (the mechanism works as its docstring states). Not given.
- **Severity or impact:** not minor (operator awareness of a disabled protective check; the detection of a stop that
  cannot protect).
- **Owner:** A11 (FH-12, P1 side; file A10's). A04 (`get_quote`: contract cited); A09 (the clamp formula, FH-36 cited
  only).
- **Cross-reference:** P1-S159 (g); FP-14; FP-27; AU2 for the caller LIM L557.
- **Depends on:** none.
- **Rama:** not needed.

##### FP-09 — The one-argument cancel at OP L3267 cannot bind: a TypeError replaces the cancel and the hard kill on the CO persist-failure route and leaves the handler (ISSUE, latent; KNOWN DEFECT (provisional) not supported: (c) fails)

- **Area and flow:** OP `_place_co_tgt_exit` persist failure (OP L3254-3269): `self._cancel_broker_orders(
  broker_ids_to_cancel)` (OP L3267) against the signature `(self, broker_order_ids, reason)` with no default (OP
  L4576-4580) → TypeError at the call, inside the `except` block, so the hard kill at OP L3268 is not reached → the
  TypeError leaves `_place_co_tgt_exit`, `_handle_entry_fill` (OP L2164-2171) and `_on_order_filled`, into the bus,
  which logs it and raises EventDispatchError to the publisher (core/events.py L300-340; A01's and A04's).
- **Issue category:** Logic (call against signature); Failure handling. Examined also: intended against actual, flow
  and state (an accepted TGT with no row), consistency across components (the other two P1 calls pass `reason`, OP
  L2608-2610, L3038-3041).
- **Intended behaviour and source:** IS-036 (OP L3154-3155: "Persist/track failures AFTER broker ack: cancel the
  broker order best-effort, hard_kill, do not re-raise"); IS-037 (OP L4581-4588: "best-effort cancel each broker
  order ... Never raises"; OP-BL8d, OP L72-76). HISTORICAL.
- **Actual code path:** OP L3254-3269, L4576-4580; OP L961 (`order_protocol = self._default_protocol`), L572 and L617
  (default "LIMIT_TRIPLE"); main.py L3061-3088 (no `default_order_protocol`); FEE L61, L93.
- **Actual behaviour and effective value:** FACT (added at check: AU1 check A, FP-09; RESOLUTION 3.2, 6 (AU1)): the TypeError leaves `_place_co_tgt_exit` into whichever of the three handlers called it — `_handle_entry_fill` (L2165) / `_on_order_filled`, `_on_order_partially_terminated` (L1890; the PARTIAL FILL alert block L1898-1912 is then skipped) or `_on_order_status_changed` (L2080) — then the bus (core/events.py L300-345, EventDispatchError L338-345); the draft named route (a) only. FACT: if reached, the accepted TGT stays at the broker with no row and no
  cancel, no hard kill fires, and an exception leaves the event handler. FACT: the route needs a CO_PLUS_TGT entry,
  which the committed wiring never selects (FP-18).
- **Evidence and reasoning:** P1-S055, P1-S103, P1-S144 (lead: P1-S055; A10 AS-09 receiving-side question).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) holds (cancel then kill); (b)
  holds (a call missing a required positional argument raises TypeError, certain by language semantics); (c) fails
  (the documented set-up produces no CO_PLUS_TGT entry); (d) holds. Not given: the STUDY's provisional label is not
  supported.
- **Severity or impact:** latent (needs a wiring that selects CO_PLUS_TGT). If reached, not minor (an orphaned target,
  no kill, an exception out of the handler).
- **Owner:** A11 (the call, FH-07 and FH-17; file A10's). A10 (AS-09: the cancel's lookup and arguments, unchanged).
- **Cross-reference:** P1-S159 (h), (k); FP-11 ("Never raises"); FP-18; FP-19; FP-34; A10 AS-09 (L1-092).
- **Depends on:** none.
- **Rama:** not needed.

##### FP-10 — Configuration texts on P1's routes that the code does not apply: `smart_tgt.enabled` stated as a gate on the registration; the "Mirrors order_reconciler" comment on `_TERMINAL_ORDER_STATUSES`; the frozen R:R column "Read at fill by _place_*_exits" (ISSUE: latent part (i), minor parts (ii) and (iii))

- **Area and flow:** (i) `smart_tgt.enabled` (config/system_config.yaml L642; core/config_loader.py L1687) → main.py
  L2973-2988 (manager built, the key not read) and L3071-3072 (manager and whole config passed) → OP registration gate
  L2204-2208 (protocol, manager, config; not the key); the key's readers: OP L1746-1750 (ORDER PLACED text) and
  ops_dashboard/backend/services/capacity.py L127, L304 (display; A15's). (ii) OP L432-437 against
  orders/order_reconciler.py L107-110 and core/schema.sql L336-346. (iii) core/schema.sql L227-232 against OP
  L2877-2878 and L3171-3172 (the first placement reads `fill_entry.tgt_risk_reward`; FH-36 call, cited only) and OP
  L1014 (the column written at creation); the column's reader is the TGT retry, OP L2720-2721 (P2's).
- **Issue category:** Intended against actual (configuration and comment texts against code); Consistency across
  components. Examined also: flow and state, weakness.
- **Intended behaviour and source:** IS-038 (config/system_config.yaml L642: "master switch; if false, OrderPlacer
  skips SmartTgt wiring"; core/config_loader.py L1687: "master switch; if False, OrderPlacer skips register_trade");
  IS-003 (OP L433-434: "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES"); IS-039 (core/schema.sql
  L227-231: "Read at fill by _place_*_exits; NULL on recovered / pre-v35 trades -> fill falls back to
  order_placer._rr_ratio (2.0) + a WARNING"). HISTORICAL.
- **Actual code path:** as in the area; `git grep` of `smart_tgt\.enabled`, `smart_tgt_config.enabled`,
  `SmartTgtConfig` over `*.py` (exclusions on): no gate reads the key.
- **Actual behaviour and effective value:** (i) FACT: committed value `true` (FACT about the file); with `false` the
  manager would still be built and passed, and the registration of a CO entry would still run, while the alert would
  print "disabled"; on the committed wiring the registration is not reached at all (FP-18). Production value: UNKNOWN /
  NOT ESTABLISHED. (ii) FACT: OP's set adds REJECTED; the reconciler's has four members; the orders table's CHECK
  admits no 'REJECTED' (core/schema.sql L343-346, comment L336-338: the monitor maps REJECTED to FAILED), so the extra
  member matches no stored row and changes no result of P1's `_live` (OP L4257-4262). (iii) FACT: the first placement
  reads the in-memory ratio frozen at placement, the same value the column received at creation (OP L1014); after a
  restart no first placement runs for an entry (FP-16), so the two reads cannot differ on P1's routes.
- **Evidence and reasoning:** P1-S114, P1-S118, P1-S123, P1-S124, P1-M03 (lead: P1-S124).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: (i) the configuration texts state a
  gate that no code applies (intended against actual; the alert and the registration disagree on what the key means);
  (ii) and (iii) comments that do not describe the code. KNOWN DEFECT: not considered: (a) fails (no mechanism: the
  stated gate is not coded; (ii) and (iii) are wording).
- **Severity or impact:** (i) latent (needs the switch set to `false` and a CO_PLUS_TGT wiring). (ii) and (iii) minor:
  no protective order, exit, close, stored status or capital figure changes at the committed values, and no other
  operational impact (text only).
- **Owner:** A11 (the read site at OP L2204-2208, FH-05 call side; the comment texts in OP); A02 (the key's definition
  and comment: A11's read only); A03 (the schema comment: A11's own read only); A15 (the dashboard display, cited).
- **Cross-reference:** P1-S159 (j); FP-18; FP-35; FP-38; FP-13 (the alert line); A10 AX-04 (R-52) and A10 AS-11
  part (iii) (the `enabled` half, unchanged).
- **Depends on:** none.
- **Rama:** not needed for the record.

##### FP-11 — Docstring and class texts against code: CO's "tgt_order_type"; ExitLegsResult's "both legs are present" (not enforced); `_persist_sl_only_protected`'s "Does NOT ... HARD_KILL" beside its two hard kills; `_cancel_broker_orders`' "Never raises" (accurate for the body) (ISSUE, minor, with a MATCH part)

- **Area and flow:** CO.place_exits docstring (CO L186-188) against ExitLegsResult (LIM L73-109) and CO's result (CO
  L246-255); ExitLegsResult docstring (LIM L78) against its defaults (LIM L93-96 (`tgt_broker_order_id` L93, `tgt_internal_id` L94, `tgt_price` L95, `tgt_placed: bool = True` L96) (corrected at check: AU1 check A, FP-11; RESOLUTION 6 (AU1)) Draft wording: «L94-97») and CO's result; OP L2558-2565
  against OP L2579-2582 and L2611; OP L4581-4588 against the body (OP L4590-4635) and the call at OP L3267.
- **Issue category:** Intended against actual (texts against code). Examined also: consistency across components.
- **Intended behaviour and source:** IS-040 (CO L187: "ExitLegsResult with tgt_broker_order_id,
  tgt_order_type="LIMIT""); IS-023 (LIM L78: "On full success both legs are present and ``tgt_placed`` is True");
  IS-030 (OP L2560: "Does NOT emergency-exit or HARD_KILL"); IS-037 (OP L4587: "Never raises").
  HISTORICAL.
- **Actual code path:** CO L246-255; LIM L88-109; OP L2578-2583, L2601-2612; OP L4576-4635.
- **Actual behaviour and effective value:** FACT: ExitLegsResult has no `tgt_order_type` field; CO returns a result
  with empty SL fields and the default `tgt_placed=True`; the dataclass enforces neither leg's presence on
  `tgt_placed=True`. FACT: the SL-only helper fires the hard kill on resolver None and on a persist failure. FACT
  (MATCH part): `_cancel_broker_orders`' body cannot raise (adapter missing: CRITICAL and return; each cancel in its
  own `try`); the TypeError of FP-09 arises at the call, before the body.
- **Evidence and reasoning:** P1-S055, P1-S067, P1-S082, P1-S086, P1-S103 (lead: P1-S159 (k)).
- **Result and classification:** ISSUE, with a MATCH part (the "Never raises" text, accurate for the method body).
  FACT; HISTORICAL. KNOWN DEFECT: not considered: (a) fails (no mechanism; wording).
- **Severity or impact:** minor: no protective order, exit, close, stored status or capital figure changes, and no
  operator-facing text is involved (code documentation only).
- **Owner:** A11 (the exit-side texts; files A10's).
- **Cross-reference:** P1-S159 (k); FP-09; FP-03; FP-37.
- **Depends on:** none.
- **Rama:** not needed.

##### FP-12 — The TGT-retry flag: written through OrderManager's private store, its row count unread and "flagged" logged regardless; a trade whose status stayed outside OPEN/PARTIAL after a record failure is flagged but never selected by the retry query (ISSUE)

- **Area and flow:** OP `_persist_sl_only_protected` after a successful insert: `self._om._store.mark_needs_tgt_retry(
  trade_id)` (OP L2619-2620) → core/state_store.py L1639-1656 (`UPDATE trades SET needs_tgt_retry = 1, ...` with no
  status predicate; returns `cur.rowcount > 0`) → INFO "order_placer.tgt_retry_flagged" (OP L2621-2624) whatever the
  return; WARNING on an exception (OP L2625-2629) → scheduler query core/state_store.py L1687-1699 (`needs_tgt_retry =
  1 AND status IN ('OPEN', 'PARTIAL')`; TGTRetryManager is P2's). Earlier on the same route: `record_entry_fill` (OM
  L393-432, sets status OPEN) failed and was logged and swallowed (OP L2138-2150; L1866-1878; L2056-2068).
- **Issue category:** Flow and state (a flag whose effect is not checked); Failure handling; Weakness. Examined also:
  consistency across components (writing through a private attribute of OrderManager).
- **Intended behaviour and source:** IS-032 (OP L2614-2618: "Flag it for TGTRetryManager to re-attempt the TGT on a
  backoff schedule WITHOUT touching the live SL. Best-effort — a flag failure must not break the SL-protected path (the
  SL still protects; worst case the TGT is simply never retried)"); IS-065 (core/state_store.py L1640-1643:
  "Returns True if a row was updated"); IS-054 (OP L2094-2096, the continuation after a record failure, A10 AL-15).
  HISTORICAL.
- **Actual code path:** OP L2613-2629; core/state_store.py L1639-1656, L1687-1699; OM L393-432.
- **Actual behaviour and effective value:** FACT: the INFO line and the verdict's "TGT retry queued" (FP-03) follow a
  call whose boolean is discarded; a zero-row update is reported as flagged. FACT: when `record_entry_fill` failed, the
  trade's status is not OPEN, and the flagged row is not selected by the scheduling query. INTERPRETATION: the comment
  accepts "never retried" as the worst case of a flag failure, which it logs at WARNING; the same outcome after a
  record failure is silent. The write bypasses OrderManager's API (FACT); no intent source found states a rule against
  that (A10 AS-09's over-read source is not used here).
- **Evidence and reasoning:** P1-S015, P1-S089, P1-S147 (lead: P1-S089).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: a weakness the code demonstrates: the
  flag's effect is neither checked nor guaranteed, yet the route reports it as done (log and verdict). KNOWN DEFECT
  considered: (a) holds (flag and scheduler); (b) holds for the record-failure case (the query's predicate excludes the
  row, certain); (c) not established (whether a record failure precedes an SL-only placement under the documented set-up
  is not established); (d) fails (the comment accepts "never retried" as a worst case). Not given.
- **Severity or impact:** not minor (recovery: a target owed by the retry path is never retried, silently); the stop
  still protects.
- **Owner:** A11 (the write on P1's route; file A10's); P2 / AU2 (the retry manager); A03 (the columns and the query:
  A11's own predicate use only); A10 (the record failure's continuation, AL-15 unchanged).
- **Cross-reference:** P1-S159 (l); FP-03; FP-36; A10 AL-15 (L1-097).
- **Depends on:** none.
- **Rama:** not needed.

##### FP-13 — Alert texts against the protective state: the ORDER PLACED body marks the stop and target as done before any protective order exists, and the PARTIAL FILL body says "SL placed" whatever the placement did; the PARTIAL FILL call omits the required `severity`, so it is never sent (ISSUE)

- **Area and flow:** (1) ORDER PLACED (OP L1733-1763, body OP L844-869, tick marks at L867; FH-38, cited only) sent on
  acceptance of the entry, before the fill; P1's success route then sends no alert (OP L3104-3126: INFO log, and the
  after-check alerts only on a mismatch, OP L4358-4385). (2) PARTIAL FILL (OP L1898-1912): after the protective call
  on route (b) (OP L1880-1896), whose result is None and unread, the body says "SL placed for {qty_filled} shares |
  unfilled portion cancelled" (OP L1901-1905); the call `self._notifier.send(title=..., body=..., source_module=...)`
  (OP L1906-1910) has no `severity`, which `TelegramNotifier.send` requires (alerts/telegram_notifier.py L348-356; the
  notifier is built at main.py L2628 and passed at L3078), so a TypeError is raised, caught and logged ERROR (OP
  L1911-1912).
- **Issue category:** Intended against actual (alert content against state); Failure handling (an alert that cannot be
  sent). Examined also: consistency across components (no alert reports the result of the first protection).
- **Intended behaviour and source:** IS-041 (the alert texts as statements of state: OP L867 tick marks after SL and
  TGT; OP L1904 "SL placed for {qty_filled} shares"); IS-067 (OP L1898: "FIX-130 (Item 16): Telegram alert for
  partial fill"); IS-043 (OP-NS1, OP L116-120: SL and TGT "DEFERRED to fill time"); A10 AS-11's sources, notably
  docs/audit/audit_05jul2026.md L695 as A10 records it ("Make the ORDER PLACED alert honest"); a contradictory source:
  OP L213 ("Does not send Telegram alerts (alerts/ module's job)", IS-066; stale). HISTORICAL.
- **Actual code path:** OP L844-869, L1733-1763, L1880-1912, L3104-3126, L4358-4385; alerts/telegram_notifier.py
  L348-356; main.py L2628, L3078.
- **Actual behaviour and effective value:** FACT: at ORDER PLACED time no stop or target order exists; on P1's success
  route no alert reports the placed protection. FACT: the PARTIAL FILL text is built after a call whose outcome is not
  read, so it would say "SL placed" also after the generic route (emergency exit, hard kill), the SL-only failure routes
  or a zero-quantity skip; with the wired notifier it is never sent (A10 AL-04 part (i), not re-decided here).
- **Evidence and reasoning:** P1-S021, P1-S024, P1-S145, P1-M03 (lead: A10 AS-11, A10 AL-04). Records observation RO-01
  (section 11): P1-S021 and P1-S145 say the PARTIAL FILL alert is sent.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: alert texts that state a protective
  state the code has not established (intended against actual for the texts' own claims), on the A11 side of A10
  AS-11 and A10 AL-04. KNOWN DEFECT: for the texts, not considered: (a) fails (no mechanism); for the delivery, A10
  AL-04's consideration stands (a prior topic's KNOWN DEFECT consideration keeps that topic's record).
- **Severity or impact:** not minor: the operator's view of whether a position is protected is affected.
- **Owner:** A10 (the bodies and the PARTIAL FILL call: AS-11, AL-04 unchanged); A11 (the protective state the texts
  report; no A11 alert on the success route); A14 (delivery, cited).
- **Cross-reference:** P1-S159 (m); A10 AS-11 (L1-093); A10 AL-04; FP-10 part (i) (the smart-target line); FP-04.
- **Depends on:** none.
- **Rama:** not needed for the record (A10-31's treatment stays OPEN, unchanged).

##### FP-14 — Absent input checks before the first placement: fill price, stop side and sign, target sign, quantity type, existing exits (ISSUE, latent)

- **Area and flow:** the three handlers (OP L1808-1912, L1936-2087, L2089-2171) and the protective methods, whose only
  guard is `qty_filled <= 0` (OP L2863-2868, L3157-3162); LIM.place_exits (LIM L270-525), whose only price tests are
  inside the band clamp (LIM L323-367; FH-36, cited only).
- **Issue category:** Weakness (missing validation); Logic and calculation (a sentinel used as a price); Failure
  handling. Examined also: intended against actual (FIX-013's "actual fill price"), flow and state.
- **Intended behaviour and source:** IS-057 (OP L2870-2871: "Recalculate TGT from actual fill price to preserve
  R:R"); IS-025 (OP L2842-2845: "qty_filled is the ACTUAL filled qty"); IS-068 (LIM L281-282: `entry_fill`
  "0.0 -> fail open, no polarity check", which states the side check's fail-open, not a price for the target);
  IS-049 (the NOCIL gate: a stop on the wrong side "cannot be stopped"). No source found states that a missing price
  may be used as 0.0 (as A10 AL-08 records). HISTORICAL.
- **Actual code path:** OP L1831-1833 (route (b): event values unconverted), L2023-2024 (route (c): `float(
  event.avg_fill_price or 0.0)`), L2160-2161 (route (a): `int()`, `float()`); OP L2863-2868; orders/price_math.py
  L201-204 (`calc_sl_limit_price` ValueError for a trigger <= 0); broker/zerodha_adapter.py L2097-2100 (qty must be
  an int > 0), L2106-2115 (price and trigger > 0; A04's); orders/price_math.py L356-358 (side check only with
  `entry_fill > 0`; FH-36, cited only).
- **Actual behaviour and effective value:** FACT: (1) no `avg_fill_price > 0` test on any route; 0.0 reaches the
  target computation and `entry_fill` on routes (b) and (c) (FP-15 for LONG; SHORT: SL-only with band data, else FP-01).
  (2) No test that the stop lies on the protective side of the fill unless band data exists and the fill is positive; a
  non-positive stop raises in `calc_sl_limit_price` before any order (generic route: emergency exit, hard kill). (3) No
  target-sign test (FP-01 when there is no band data). (4) No quantity-type conversion on routes (b) and (c): a non-int
  makes the adapter raise ValueError at the SL, before any order (generic route). (5) No test for protective orders
  already existing for the trade; duplicates are prevented only by the fill-map pop (FP-22) and detected after the
  fact by the after-check's DUPLICATE test (OP L4278-4284). INTERPRETATION: the code-defined sources set side, direction
  and integer quantities at place() (FH-38, cited only), so (3) for a positive fill and (4) are not reached on the
  committed path; (1) depends on the monitor's figures (A04's).
- **Evidence and reasoning:** P1-S010, P1-S019, P1-S032, P1-S079, P1-S133, P1-S134, P1-S136 (lead: P1-S019).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: a weakness the code demonstrates,
  with consequences shown in FP-01 and FP-15: inputs that the code's own texts treat as actual fill values are used
  unchecked. KNOWN DEFECT: not considered for the absent checks: (a) fails (no mechanism); the consequences are
  considered in FP-01 and FP-15.
- **Severity or impact:** latent (needs a 0.0 or non-int figure from the monitor, a server answer whose form is not
  established, or a stop on the wrong side from the entry path). Not minor (protective orders and the detection of an
  unprotected position are affected when reached).
- **Owner:** A11 (the absent checks on P1's routes; files A10's); A10 (the values at the handoff, AL-08 unchanged);
  A04 (the monitor's figures and the adapter's checks, cited); A09 (formulas, cited only).
- **Cross-reference:** P1-S159 (n); FP-01; FP-15; FP-22; FP-08; A09 PD-04 (R-15, added side); A10 AL-08 (L1-095).
- **Depends on:** none.
- **Rama:** not needed.

##### FP-15 — A 0.0 fill price on a LONG entry gives a target of the stop times the ratio, and the after-check records `exits_verified = 1` ("ok", or a clamp note) (ISSUE, latent; KNOWN DEFECT considered, not given)

- **Area and flow:** route (b) OP L1833 → L1882-1888, or route (c) OP L2024 → L2072-2078 → `_place_limit_triple_exits(
  avg_fill_price=0.0)` → `calc_tgt_price` at OP L2872-2879 (FH-36, cited only: for LONG `entry + |entry - sl| x rr`,
  orders/price_math.py L113-116) → `place_deferred_exits(..., entry_fill=0.0)` (OP L2907) → LIM: side checks off
  (orders/price_math.py L356-358, cited only); with band data the target is clamped down only if above the band → rows
  (OP L2996-3025) → after-check (OP L3120-3126): intended target = the unclamped value; clamp price = `legs.tgt_price`
  if clamped.
- **Issue category:** Logic and calculation (a sentinel used as a fill price); Intended against actual (verification).
  Examined also: flow and state (the stored verdict), weakness.
- **Intended behaviour and source:** IS-057 (FIX-013, OP L2870-2871); IS-033 (OP L4225-4226: "verify the
  just-placed SL/TGT exits landed at the intended price + qty"); IS-068 (LIM L281-282: "0.0 -> fail open, no
  polarity check", the side check only). HISTORICAL.
- **Actual code path:** OP L1831-1833, L1880-1888, L2023-2024, L2070-2078, L2872-2879, L2896-2908, L2996-3025,
  L3120-3126, L4182-4211, L4300-4331.
- **Actual behaviour and effective value:** FACT: for a LONG entry with a 0.0 fill the target is `|sl| x rr` (with the
  committed `tgt_risk_reward` 1.5 in the strategy files, 1.5 times the stop price; FACT about the files); without band
  data it is sent as computed and the after-check compares the row with the same value: verdict 1, "ok"; with band
  data and a target above the band it is clamped and the difference is clamp-explained: verdict 1, a clamp note, no
  alert. INTERPRETATION: the verdict records verified for a target derived from a non-price. Occurrence: UNKNOWN /
  NOT ESTABLISHED (P1-S158 (5)).
- **Evidence and reasoning:** P1-S010, P1-S074, P1-S081, P1-S097, P1-S098, P1-S146 (lead: P1-S146; A10 AL-08).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: intended against actual (FIX-013's
  fill-based target and the after-check's verification against a target from 0.0 recorded as verified). KNOWN DEFECT
  considered: (a) holds; (b) holds (with 0.0 the target and the verdict follow by arithmetic, certain); (c) not
  established (a 0.0 average on a fill event is a server answer whose form is not established; A10 AL-08 is latent on
  the same ground); (d) holds (LIM's fail-open text covers the side check only). Not given.
- **Severity or impact:** latent (needs the monitor to publish a 0.0 average with a positive quantity). Not minor
  (a protective order far from the market and a verdict that asserts protection).
- **Owner:** A11 (the protective legs and the verdict); A10 (AL-08: the conversion, unchanged); A04 (the published
  figures, cited); A09 (`calc_tgt_price` with 0.0, cited only).
- **Cross-reference:** P1-S159 (o); FP-04; FP-14; FP-01 (the SHORT case); A10 AL-08 (L1-095); A09 PD-19 (R-49).
- **Depends on:** none.
- **Rama:** not needed.

##### FP-16 — After a restart an entry that fills reaches OP and gets no first protection from P1's code: ENTRY rows are re-tracked by the monitor but not rebuilt in the fill map (UNKNOWN / NOT ESTABLISHED)

- **Area and flow:** startup: `order_monitor.rehydrate_from_store(store)` (main.py L3952) re-tracks every non-terminal
  orders row (broker/order_monitor.py L386-440; core/state_store.py L1057-1075: statuses PENDING, SUBMITTED, OPEN,
  PARTIAL, TRIGGER_PENDING, no leg predicate; A04's), then `order_placer.rehydrate_fill_map(store)` (main.py L3955)
  rebuilds only SL, TGT and EOD rows (OP L818-820; FH-37, cited fact). A working ENTRY then fills: OrderFilled →
  `_on_order_filled` → `self._fill_map.get(...)` is None → return (OP L1776-1780); the partial and status routes return
  at OP L1813-1815 and L1945-1946.
- **Issue category:** Flow and state (restart); Failure handling (recovery). Examined also: intended against actual,
  consistency across components (monitor against fill map).
- **Intended behaviour and source:** IS-044 (OP L790-794: "ENTRY legs are intentionally skipped: their
  reservation_id is gone post-restart ... Re-entering ENTRY into _fill_map would route post-restart fills to
  _handle_entry_fill, which would call commit_to_used with an unknown reservation_id"); IS-043 (OP-NS1, OP
  L116-118: exits "DEFERRED to fill time"); IS-001 (OP-NS5, OP L144-145: "reconciler is the backstop"). No source
  found states what protects an entry that fills after a restart. HISTORICAL.
- **Actual code path:** main.py L3952, L3955; broker/order_monitor.py L386-440; core/state_store.py L1041-1075; OP
  L773-839, L1767-1786, L1808-1815, L1936-1946.
- **Actual behaviour and effective value:** FACT: P1's code places no protective order for such a fill; the ENTRY skip
  is deliberate and its stated reason is the capital path. INTERPRETATION: whether such a position is then protected
  rests on code outside P1 (the reconciler's adoption, A12's; P7's to establish).
- **Evidence and reasoning:** P1-S017, P1-S117 (lead: P1-S117; P7).
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. FACT (P1's side); INTERPRETATION. Basis: intent for this
  case is not established (the only source states the skip deliberately), and the UNKNOWN concerns what then protects the position (the backstop lies outside AU1); the static weakness that P1's code does demonstrate — the post-restart fill of OP's own ENTRY row discarded at OP L1778-1780 with no log at any level, under a comment that describes the branch as "Not our trade (could be from another component or already handled)" (L1779; route (b) L1814 "Not our trade or already handled"), while the trade and its ENTRY row are OP's and unhandled and OP's own texts call a live position without SL "a capital-protection breach" (OP L2852-2853) — is counted once, in LC-05 (FP-41's finding, not a separate record); the only other production subscriber of OrderFilled is orders/slippage_recorder.py L113 (records slippage; no protection) (corrected at check: AU1 check A, FP-16; RESOLUTION 4, 5.6, 6 (AU1): the check's "static part separated as proposed FP-41" read as "static part counted in LC-05") Draft wording: «and no defect is demonstrated by P1's code alone, since the backstop lies outside AU1».
- **Severity or impact:** no severity word (UNKNOWN).
- **Owner:** A11 (the receiving side: no first protection after a restart; AU7 consolidates restart, Q7); A12 (the
  reconciler, cited); A04 (the monitor's rehydration, fact relied on); A10 (FH-37, the fill-map rehydration, cited
  only).
- **Cross-reference:** P1-S159 (p); Q1 (a), (d); Q7; pointer to LC-05 (FP-41's evidence and finding, counted once there; the ID FP-41 retired) (added at check: AU1 check A, FP-16; RESOLUTION 4, 12 item 2); section 5 (handoff to AU7 and A12).
- **Depends on:** none.
- **Rama:** intent on what was meant to protect a post-restart entry fill would be needed (section 8, Q-04).

##### FP-17 — The exit fill-map rows carry a literal protocol and no intent, against the `_FillEntry` docstring's "populated for symmetry"; the exit side derives product MIS for every first-placement LIMIT_TRIPLE row (ISSUE, latent, with MATCH parts)

- **Area and flow:** exit rows built at OP L2633-2642 (SL-only), L3049-3058 and L3070-3079 (full), L3277-3286 (CO):
  `_FillEntry(trade_id, reservation_id, symbol, qty, leg=_LEG_SL|_LEG_TGT, order_protocol="LIMIT_TRIPLE"|"CO_PLUS_TGT",
  direction)`; `side`, `sl_price`, `tgt_price`, `intent`, `tgt_risk_reward` stay at their defaults (OP L514-518).
  Consumer: `_handle_exit_fill` (P4's) derives product by `_PROTOCOL_TO_PRODUCT` (OP L425-428) and intent from it.
- **Issue category:** Intended against actual (docstring against code); Consistency across components (the trade's
  intent against the derived one). Examined also: flow and state.
- **Intended behaviour and source:** IS-045 (OP L491-492: "On exit legs these fields are populated for symmetry but
  not consulted"); IS-004 (OP L421-424: "The trades table does not persist product/intent, so we recover them from
  the protocol cached on _FillEntry"). HISTORICAL.
- **Actual code path:** OP L505-536, L2633-2642, L3049-3079, L3277-3286, L425-428; FEE L151 (the DELIVERY gate: the
  fact relied on, AU5's branch); main.py L3027-3045 (the GTT placer always wired).
- **Actual behaviour and effective value:** FACT: the exit rows' `intent` is "", not the trade's; the protocol literal
  is their only carrier of product. FACT: on the committed wiring a DELIVERY intent takes the GTT branch and writes no
  exit fill-map row, so every first-placement LIMIT_TRIPLE exit row belongs to a non-DELIVERY entry, for which MIS is
  the product the entry used (INTERPRETATION for intents other than INTRADAY: P4's). MATCH parts: leg and protocol are
  written as the consumer expects (FP-38).
- **Evidence and reasoning:** P1-S111, P1-S119 (lead: P1-S119).
- **Result and classification:** ISSUE, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. Basis: the docstring
  states fields the code does not populate, and the derivation can differ from the trade's intent on a wiring other
  than the committed one (a DELIVERY entry without a GTT placer). KNOWN DEFECT: not considered for the docstring part:
  (a) fails (no mechanism); for the derivation, considered: (a) holds; (b) holds for the case (a literal protocol yields
  MIS whatever the intent); (c) fails (the documented set-up always wires the GTT placer); (d) holds. Not given.
- **Severity or impact:** latent (needs a wiring without the GTT placer, or a DELIVERY intent on a LIMIT_TRIPLE exit row
  by another route). What follows on the exit side is P4's.
- **Owner:** A11 (the rows written at the first placement); P4 / AU4 (the consumer); A10 (`_FillEntry`, the file's
  class).
- **Cross-reference:** P1-S159 (q); FP-38; FP-29; AU4 (exit fills); AU5 (the DELIVERY branch).
- **Depends on:** none.
- **Rama:** not needed.

##### FP-18 — A10 AS-01, A11 side: the strategies' declared CO_PLUS_TGT never reaches the receiving side; every first protection is LIMIT_TRIPLE, and the CO first protection and the CO-gated SmartTgt registration are unreachable on the committed wiring (ISSUE)

- **Area and flow:** OP L961 `order_protocol = self._default_protocol` (FH-38, cited only: the fact relied on) with the
  default "LIMIT_TRIPLE" (OP L572, L617) and no `default_order_protocol` in main.py (L3061-3088) → the fill-map ENTRY
  row's protocol → the handlers' branch (OP L2156-2171, L1880-1896, L2070-2086) → `_place_limit_triple_exits` always;
  `_place_co_tgt_exit`, CO.place_exits and the registration block (OP L2201-2240, gate L2204-2208) never reached.
- **Issue category:** Consistency across components (configuration against execution); Intended against actual. Examined
  also: flow and state (which protection is placed).
- **Intended behaviour and source:** IS-046 (OP9, OP L31-33; the strategy files' `order_protocol`, 13 of 16
  CO_PLUS_TGT, as A10 AS-01 records; docs/audit/trailing_stop_never_fired_2026-07-24.md L55: the field is "dead
  config", HISTORICAL account); IS-056 (OP L2201-2203, BL-7d: "register CO_PLUS_TGT trades with SmartTgtManager
  for SL trailing ... CO legs have a CO_TRIGGER that needs server-side trail updates"). The sources conflict (A10
  AS-01). HISTORICAL.
- **Actual code path:** as in the area; `git grep` of `default_order_protocol` and `default_protocol` (exclusions on):
  set only in OP and FEE, never in main.py.
- **Actual behaviour and effective value:** FACT: every first protection on the committed wiring is the LIMIT_TRIPLE
  pair (or the GTT for DELIVERY, AU5's); the CO route and its trail registration are dead on that wiring; the
  strategies' CO-specific trail settings have no effect at first protection. Production protocol: UNKNOWN / NOT
  ESTABLISHED (A10-U-06).
- **Evidence and reasoning:** P1-S012, P1-S143, P1-S160 (lead: A10 AS-01; P1-S143).
- **Result and classification:** ISSUE (A11 side of A10 AS-01). FACT; HISTORICAL; INTERPRETATION. Basis: a conflict
  between sources that the code resolves one way (the strategy field and BL-7d's CO registration against the unwired
  default), whose A11 consequence is which first protection is placed. KNOWN DEFECT: not considered: (a) fails (no
  protocol-selection mechanism exists).
- **Severity or impact:** not minor (it decides which protective orders are placed). No latent word (the committed
  wiring itself produces it).
- **Owner:** A10 (the selection and the absent reader, AS-01 unchanged); A11 (the receiving side: the protective route
  and the registration call); A02, A07 (as AS-01 records them).
- **Cross-reference:** B-091 L1-091 (A10 AS-01; also AU3); FP-09; FP-19; FP-10 part (i); FP-35; A10 AX-04 (R-52).
- **Depends on:** none.
- **Rama:** A10-17's history question stays OPEN, unchanged; no new question.

##### FP-19 — The CO route's target failure: a rejection or an empty id raises and OP fires the hard kill (no emergency exit) while the bracket stop protects, against FIX-190's "a missing TGT is an opportunity cost" on the LIMIT_TRIPLE route and, on one reading, OP-LM3's CO scope line (ISSUE, latent)

- **Area and flow:** CO.place_exits (CO L198-235): BrokerError → CRITICAL `CO_TGT_PLACEMENT_FAILED`, re-raise (CO
  L209-220); empty id → CRITICAL, OrderRejectedError (CO L222-235) → OP `_place_co_tgt_exit` `except Exception` (OP
  L3202-3220): CRITICAL "CO ENTRY filled but TGT placement raised; position has no take-profit protection", hard kill,
  return.
- **Issue category:** Consistency across components (two protocols, two treatments of a missing target); Intended
  against actual (conflicting sources). Examined also: failure handling.
- **Intended behaviour and source:** Added at check (AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1)): (1) OPC4, CO L30-35 (IS-415): "If TGT fails after CO: log ERROR (position at risk, no TGT); return success=False surfacing the CO broker_order_id via entry_broker_order_id so the caller (OrderPlacer, BL-8) can cancel the live CO" — an entry-time rule (no kill), which OP-LM3's CO line calls "identical"; (2) OP-BL8e/OP-BL8f, OP L77-87 (IS-416; IS-059 was cited only for FP-05): "CoPlusTgt soft failures (CO live, TGT dead) do NOT fire hard_kill" (L79-80) and "CoPlusTgt soft-failure path (success=False with CO live) now passes the live broker_order_ids to _handle_placement_failure so the CO is cancelled" (L82-86) — entry-time texts that treat a dead CO target without a kill; (3) the 2026-07-22 texts already in the draft but not used here: forensics document L140-143 (IS-424: "HARD_KILL is now the terminal for the genuinely-unprotectable case (SL cannot be placed) and for DB/broker-drift — not the immediate response to any rejection"), which conflicts with the CO kill on a target rejection, and the OP-NS5 update OP L152-157 (IS-001: the kill "RETAINED ... as an ANOMALY CIRCUIT-BREAKER" on "an exit-placement rejection"), which supports it; neither names the CO route; (4) the field-name evidence for reading (2): `success` is a field of EntryResult (orders/entry_engine.py L57) and not of ExitLegsResult (LIM L88-109), and CO.execute today returns exactly `EntryResult(success=True, ..., tgt_broker_order_id="")` with the target deferred (CO L155-165). Both readings stay tenable; the result, the latent basis and Q-05 stand. IS-036 (OP L3149-3153: "place_deferred_exits raises BrokerError → position is
  live with NO TGT. This is a capital-protection breach. Fire kill_switch.hard_kill"); CO L220 and L222 comments
  ("Propagate to OrderPlacer for hard_kill (position unprotected)"; "OP-LM3: empty tgt broker_order_id is a silent
  failure"; IS-069); IS-026 and IS-030 (FIX-190 Bug C, OP L2954-2960 and L2560-2561: "A missing TGT is an
  opportunity cost, not a protection breach", written for the LIMIT_TRIPLE route); IS-024 (docs/locked_decisions.yaml
  L687-688: "CO_PLUS_TGT TGT: soft success (return success=True, tgt_broker_order_id="") identical to OPC4 BrokerError
  on TGT path", and L674-675 (2026-07-22): "The LIMIT_TRIPLE ENTRY and CO_PLUS_TGT scope lines still hold"). Two
  readings of the last source are tenable: it covers the fill-time target (then it conflicts with the code), or only the
  entry-time CO sequence that predates OP-NS1 (then it does not apply). HISTORICAL.
- **Actual code path:** CO L198-255; OP L3190-3220.
- **Actual behaviour and effective value:** FACT: a missing CO target ends in the hard kill with no emergency exit; on
  the LIMIT_TRIPLE route a missing target ends in the SL-only route with no kill (FP-20). FACT: the route needs a
  CO_PLUS_TGT entry, which the committed wiring never selects (FP-18).
- **Evidence and reasoning:** P1-S050 to P1-S052, P1-S064 to P1-S066 (lead: P1-S052).
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: a conflict between sources that the
  code resolves one way (the CO texts treat a missing target as a breach to be killed; FIX-190 treats a missing target
  with a working stop as an opportunity cost; FIX-190 is later-dated but does not name the CO route, so it does not
  replace the CO text), and the inconsistency between the two protocols; the OP-LM3 part is contested (two readings,
  none given). KNOWN DEFECT considered: (a) holds; (b) fails (the code does what its nearest texts state). Not given.
- **Severity or impact:** latent (needs a CO_PLUS_TGT wiring).
- **Owner:** A11 (the CO first protection; files A10's); A13 (the kill: call and consequence).
- **Cross-reference:** FP-09; FP-18; FP-20; FP-07 (the label at the CO calls); FP-31.
- **Depends on:** none.
- **Rama:** intent on how a missing CO target was meant to be handled would be needed (section 8, Q-05).

##### FP-36 — Placement under the hard kill: after a commit or record failure each handler continues to the protective call and P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) the SL and TGT are placed, although the adjacent comment says "nothing new can be placed" and the kill's texts say it blocks all orders (ISSUE, with a MATCH part) (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1)

- **Area and flow:** A10 AL-15, A11 side: after a commit or record failure each handler continues to the protective call; P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) the first protection is still placed for the open position; the same holds for any entry that fills while a hard kill is already active.
- **Issue category:** Intended against actual (the adjacent comment and the kill's texts against P1's placement); Flow and state; consistency across components (the TGT retry path and OP's entry path consult the kill). Examined also: failure handling (the continuation), weakness.
- **Intended behaviour and source:** MATCH part: IS-054 (OP L2094-2096: "Exceptions in commit_to_used / record_entry_fill are logged but not re-raised: the trade is open at the broker; the reconciler is the backstop for capital/DB drift"; OP L1863: "commit_to_used has already fired hard_kill (BL-4)"); IS-043 (OP-NS2, OP L123-124: "commit-first so capital accounting matches broker truth even if exits placement raises"); A10 AL-15 (the continuation). ISSUE part: the cited comment OP L2129-2135 read in full: "commit_to_used has already fired kill_switch.hard_kill before re-raising, so the system is halting new orders and cancelling in-flight ones. ... the "continue" below is effectively a wind-down -- nothing new can be placed. DB recording of the fill still proceeds" (the draft quoted only the last sentence); the kill switch's own texts (A13's file; IS-420): `is_active` docstring capital/kill_switch.py L512-516 ("intent="exit" -> True only for HARD_KILL (soft_kill allows exits)"), `hard_kill` docstring L694-698 ("Activate HARD_KILL: block ALL orders ... is_active() blocks new orders the instant the caller regains control") and the module docstring L6 ("HARD_KILL (block ALL orders"); A10 AL-15 hands this point to A11 and A13 ("Whether the hard kill blocks the protective placement that follows is A13's and A11's (the comment's "nothing new can be placed")", A10_AUDIT_2026-12-09.md L1824, L1843). No source found says the first protection is to be placed under a hard kill; the M-C8 texts (capital/kill_switch.py L700-704 and L1223-1226, "hard_kill returns immediately; the fill/commit path is not blocked"; docs/audit/mc8_async_hardkill_16jul2026.md L26-37) concern the caller's thread not waiting for the flatten, not order permission, and neither support nor exclude the placement. All HISTORICAL.
- **Actual code path:** commit failures logged and swallowed on all three routes: route (a) OP L2116-2171 (L2117-2135); route (b) OP L1847-1896 (commit at L1849; comment L1863); route (c) OP L2038-2086 (commit at L2040); the handler continues to record and to the protective call; no kill-state read in P1's methods (OP L2825-3328: only the docstring mentions at L2853, L3150), nor in FEE, LIM or the adapter's `place_order`; the TGT retry consults the kill (orders/tgt_retry_manager.py L272-276, P2's), as does OP's own entry path (`is_active("entry")` at OP L1050 and L1335; "Last-Mile Gaps (locked 2026-04-16)" text OP L37-39; A10's, cited).
- **Actual behaviour and effective value:** FACT: after a HARD_KILL fired by `commit_to_used`, the SL and TGT (exit orders) are placed without consulting `is_active("exit")`. INTERPRETATION: the kill's flatten runs on its own thread (capital/kill_switch.py L1193-1201) and cancels each trade's resting exits once, from the orders table, before flattening (L1855-1858); legs that P1 inserts after that step would not be cancelled by it and could survive the flatten (FIX-190 Bug E's stated invariant); timing UNKNOWN / NOT ESTABLISHED.
- **Evidence and reasoning:** P1-S015, P1-S016, P1-S147 (lead: A10 AL-15); the facts re-proved by the check (AU1 check A, FP-36) and by Claude's resolution (RESOLUTION 2.1: KS L509-522, KS L694-698, OP L2129-2135, TRM L272-276).
- **Result and classification:** ISSUE, with a MATCH part (the continuation itself, as OP L2094-2096, OP-NS2 L121-124 and A10 AL-15 state). FACT (the routes, the absent kill-state read); HISTORICAL (the sources); INTERPRETATION (the flatten ordering). Basis: intended against actual: the adjacent comment and the kill's texts state that nothing new / no exit order can be placed under HARD_KILL, while P1 places both legs; inconsistency with the retry path. KNOWN DEFECT: not considered: (a) fails (no kill-state check at P1's placement). (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1)
- **Severity or impact:** no latent word (needs a hard kill active at the fill, an operating condition, not an input, configuration value, switch setting, wiring or server answer); not minor (protective orders placed during a kill; possible orphan exits after the flatten; recovery).
- **Owner:** A11 (P1's placement under a kill); A13 (KS6 semantics, the flatten and its resting-exit cancel: contract and consequence cited, not decided; whether a hard kill is meant to block protective orders, and the flatten's cancel order, stay A13's subject: pointer only); A10 (the continuation, AL-15 unchanged); A09 (BL-4, cited).
- **Cross-reference:** B-097 (L1-097, A10 AL-15; A10 AUDIT L1824, L1843); FP-12 (the record-failure consequence for the retry flag); FP-21; FP-22.
- **Depends on:** none.
- **Rama:** intent on whether the first protection is to be placed while a hard kill is active would be needed (section 8, Q-06; not asked).
- **Draft wording (the writer's MATCH row in draft section 4):** «FP-36 | A10 AL-15, A11 side: after a commit or record failure each handler continues to the protective call; P1's methods read no kill-switch state, so after the kill that `commit_to_used` fires (BL-4) the first protection is still placed for the open position | IS-054 (OP L2094-2096: "Exceptions in commit_to_used / record_entry_fill are logged but not re-raised: the trade is open at the broker; the reconciler is the backstop"; OP L2129-2135: "DB recording of the fill still proceeds so the trade row matches broker truth"; OP L1863); IS-043 (OP-NS2, OP L123-124: "commit-first so capital accounting matches broker truth even if exits placement raises") | route (a) OP L2116-2171; route (b) OP L1847-1896 (commit at L1849); route (c) OP L2038-2086 (commit at L2040); no kill-switch read in OP L2825-3126, L3128-3328 | P1-S015, P1-S016, P1-S147 | MATCH (the record-failure consequence for the retry flag: FP-12; what the kill then does: A13's); failure handling, flow and state; owner A11 (the receiving side), A10 (the continuation); B-097 L1-097»

##### FP-40 — A broker timeout at a protective leg is handled as a rejection: at the target call LIM returns the SL-only result ("TGT rejected"; "TGT retry queued") although the target may be working at the broker with no orders row; at the SL call OP runs the "no protection" route (emergency exit, hard kill) although the SL may be working with no row (ISSUE) (added at check: AU1 check C, proposed FP-40; RESOLUTION 4)

- **Area and flow:** adapter `place_order` SDK call in a `try` (broker/zerodha_adapter.py L638-661): on any exception the
  internal order is moved to FAILED (L655-660) and the exception is translated (L661); `_translate_kite_exception` maps
  `kex.NetworkException` (L307-311) and `TimeoutError`/`socket.timeout` (L325-327) to BrokerTimeoutError, a BrokerError
  (core/exceptions.py L215). (i) Target call (LIM L465-474) → `except BrokerError` (LIM L475-490): CRITICAL
  "limit_triple.tgt_failed_sl_standing", detail "TGT rejected; SL is live so the position remains protected; NOT
  escalating (FIX-190 Bug C)" → `_partial_sl_only()` → OP SL-only branch (OP L2961-2975) → `_persist_sl_only_protected`
  (SL row, retry flag OP L2619-2620, SL tracking) → verdict "TGT unplaced (SL standing; TGT retry queued)" (OP
  L2970-2972); no row, fill-map entry or tracking for the target. (ii) SL call (LIM L382-391) → `except BrokerError`
  (LIM L392-408): CRITICAL, re-raise → OP `except Exception` (OP L2909) → `_is_ltp_validation_error` false (OP
  L3344-3359: no code 16418, no trigger-price text) → CRITICAL "position has no protection" (OP L2922-2938) →
  `_emergency_market_exit` (OP L2940-2943; its Bug E cancel `_cancel_trade_resting_exits` selects orders rows, OP
  L3831-3858) → hard kill (OP L2944; the kill's own resting-exit cancel also reads the orders table, capital/
  kill_switch.py L1598-1669, L1855-1858; A13's). (iii) CO target call (CO L199-220): BrokerError re-raised → OP CO
  `except` (OP L3202-3220) → hard kill; latent (CO_PLUS_TGT not selected on the committed wiring, FP-18).
- **Issue category:** Failure handling (an unknown outcome handled as a known failure); Flow and state (broker state
  against local state: a possibly working order with no row); Intended against actual (log and verdict texts against
  the possible state). Examined also: consistency across components (OP's entry path treats the same exception as
  "unknown", OP L1433-1465), weakness.
- **Intended behaviour and source:** IS-418 (OP L1434-1437, FIX-068, the entry path: "Timeout during place_order
  -- we don't know if the order reached the broker. Do NOT mark FAILED, do NOT release capital. Transition to
  UNKNOWN_IN_FLIGHT and let reconciler poll the broker to determine actual state"); IS-419 (core/exceptions.py
  L216-218: "Broker API call did not respond within the configured timeout window. Caller should apply the G7 backoff
  sequence (1s / 5s / 30s / soft_kill)"); IS-421 (later-dated: orders/order_reconciler.py L2745-2755 and L2768-2770,
  A12's file: "STATE_UNKNOWN -- the submission may or may not have reached the broker. Retrying BLIND risks a double
  sell" and "A timeout on a PLACEMENT is ambiguous: the order may have landed"; tests/unit/test_t2_broker_error_
  classification.py L103-112, "T2, 03-Sep-2026": "A timeout on a PLACEMENT may mean the order landed. Retrying blind is
  the double-sell path"); IS-023 (LIM L80-83: the SL-only result is for "the SL is placed but the
  TGT is rejected"); IS-029 and IS-060 (FIX-190 Bug E, OP L3877-3878; capital/kill_switch.py L1599-1601, L1855-
  1857: cancel resting SL/TGT before a flatten "so ... we leave no orphan exit orders"); OP L432-434 (the TGT-retry
  idempotency guard "checks this to detect an already-live TGT", i.e. from orders rows). Contrary or neutral: forensics
  document L126-128 ("SLUnplaceableError ... or any other BrokerError → step 5 directly") and L129 ("TGT rejected/
  unplaceable" → SL-only), which do not single out timeouts. All HISTORICAL.
- **Actual code path:** broker/zerodha_adapter.py L290-330, L638-661 (A04's; OA-08 and OA-20 record that `place_order`
  marks FAILED on every SDK exception, timeouts included, A04 RECONCILED TOPIC RECORD L60, cited unchanged); LIM
  L382-408, L465-490; OP L2909-2945, L2961-2975, L3202-3220, L3831-3858.
- **Actual behaviour and effective value:** FACT: neither LIM nor OP distinguishes BrokerTimeoutError from a rejection
  on the exit legs. FACT (i): after a target timeout the trade is recorded as SL-only with a queued retry, and no row,
  fill-map entry or tracking exists for the target. FACT (ii): after an SL timeout the emergency exit and the kill run,
  and no row exists for the SL. INTERPRETATION: if the timed-out order did reach the broker, (i) leaves a working target
  that nothing tracks (its fill would publish no event that closes the trade; the queued retry may place a second
  target, P2's consequence, since its guard reads orders rows), and (ii) leaves a working SL that neither resting-exit
  cancel can see, which may later open a position in the other direction after the flatten (the outcome the Bug E
  texts name). Whether a timed-out exit order reaches the broker: UNKNOWN / NOT ESTABLISHED (runtime; A04's contract).
  No STUDY statement covers this route (EV-P1 has no timeout statement; grep).
- **Evidence and reasoning:** code lines above; A04 RTR L60 (OA-08, OA-20); FP-01 (the same orphan mechanism for a
  non-BrokerError); FP-20, FP-24 (the MATCH routes this narrows).
- **Result and classification:** ISSUE. FACT (the catch, the routes, the selects); HISTORICAL (sources);
  INTERPRETATION (the possibly working order's effect). Basis: a conflict between sources that the code resolves one
  way on the exit legs: the later-dated texts (FIX-068, 16-May-2026 as A04-16 records it; the reconciler classifier and
  the T2 test, 03-Sep-2026) treat a placement timeout as an unknown outcome to be resolved against the broker, while
  LIM's catch (FIX-190 Bug C, which speaks of a "rejected" target and does not name timeouts) treats it as a rejection;
  no later source names and replaces the "unknown" texts, so this is not a recorded-conflict MATCH; the SL-only verdict and the "no protection" CRITICAL state outcomes the code has not established;
  Bug E's stated purpose (no orphan exit after a flatten) is not met if the SL reached the broker. KNOWN DEFECT
  considered: (a) holds for the SL sub-case (the Bug E cancels are the mechanism against orphan exits) and fails for
  the target sub-case (no mechanism treats an unknown-state target differently from a rejection); (b) fails (whether a
  timed-out order reached the broker is not certain, so the outcome is not certain whenever the case occurs). Not
  given.
- **Severity or impact:** no latent word (a network timeout is an operating condition the adapter itself provides for,
  L307-311, L325-327, not an input, configuration value, switch setting, wiring or server answer form); sub-case (iii)
  latent (needs a CO_PLUS_TGT wiring). Not minor: protective orders possibly working without a row; detection of an
  orphan; recovery; the stored verdict and the CRITICAL text.
- **Owner:** A11 (the exit legs' exception handling in LIM and OP; files A10's); A04 (the adapter's FAILED marking and
  translation: OA-08, OA-20 unchanged, cited); AU2 / P2 (the TGT retry's duplicate risk and the emergency exit:
  consequence only); A13 (the kill: call and consequence).
- **Cross-reference:** FP-01; FP-20 (narrowed); FP-24 (narrowed); FP-03 (verdict); FP-19 (the CO route); A04 OA-08,
  OA-20 (RTR L60); STUDY 3.3, 3.8.
- **Depends on:** none (not a shutdown route; P7-S132 does not apply).
- **Rama:** A04's intent question on a timed-out placement (Open Issues Register A04-16, OA-08: "was the order's own
  record meant to say "failed", or "unknown until checked with the broker"?"; History: OPEN QUESTION, Rama answered
  OPEN on 13-Nov-2026) is A04's and is not answered, changed or relied on here; the A04 AUDIT records that the sources
  conflict and the code follows the earliest. Intent on how the exit legs were meant to treat a timeout would be needed
  (draft question; not asked).

### 5.4 MATCH records
STATUS: DONE (records FP-20 to FP-39)

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; categories examined; owner; cross-reference |
|---|---|---|---|---|---|
| FP-20 | Target failure after an accepted SL (BrokerError, empty id, or the NOCIL wrong-side target) on the LIMIT_TRIPLE route: SL-only result, then persist, flag and track the SL; no emergency exit, no kill | Later-dated: IS-023 (LIM L80-86, FIX-190 Bug C: "the protocol no longer raises ... The caller keeps the SL and must NOT treat this as POSITION_UNPROTECTED"); IS-024 (docs/locked_decisions.yaml L669-675, "[SUPERSEDED 2026-07-22, doc-only]", naming OP-LM3: "A TGT empty-id or BrokerError now returns a partial SL-only result ... it does NOT 'raise'"); IS-058 (OP L48-52, "[REFINED 2026-07-22, doc-only]"); IS-026 (OP L2955-2960); IS-053 (tests). Earlier, replaced (by LIM L80-86, FIX-190 Bug C, which describes the raise as former behaviour of the same subject, and by the subject identity with the 2026-07-22 notes; IS-024 and IS-058 name OP-LM3, not OPL3 or the place_exits docstring, which are undated): IS-021 (OPL3, LIM L32-35: "If TGT fails after SL: SL still stands; raise"); IS-022 (LIM L294-298). Not replaced: IS-025 (OP L2849-2857: "NO SL" at OP L2852-2853 still describes the SL-leg raise, FP-24, and L2857-2859 still describes any raise, FP-01) (corrected at check: AU1 check A, FP-20 (1), (2); RESOLUTION 6 (AU1)) Draft wording: «Earlier, replaced: IS-021 (OPL3, LIM L32-35: "If TGT fails after SL: SL still stands; raise"); IS-022 (LIM L294-298); IS-025 (OP L2849-2857, "NO SL")» | LIM L433-446 (`_partial_sl_only`), L452-463, L475-490, L492-502; OP L2961-2975 → `_persist_sl_only_protected` (SL row OP L2585-2600, flag L2619-2620, fill map and track L2631-2652); no kill on this success route | P1-S039, P1-S080, P1-S082, P1-S084 to P1-S090 | MATCH with a recorded conflict (the raise texts are replaced by LIM L80-86 and the subject identity; narrowed: a BrokerTimeoutError at the target call is a BrokerError and takes this SL-only route, "TGT rejected", retry flagged, although the target's broker state is unknown: FP-40) (corrected at check: AU1 check A, FP-20 (1), (3); RESOLUTION 4, 6 (AU1)) Draft wording: «MATCH with a recorded conflict (later-dated sources name and replace the raise texts)»; intended against actual, failure handling, consistency across components; owner A11; P1-S159 (a); FP-01 (a raise after an accepted SL), FP-03 (verdict), FP-06 (tracking failure), FP-12 (flag) |
| FP-21 | FH-01 route (a): OrderFilled on an ENTRY row → `_on_order_filled` → `_handle_entry_fill`: pop under the lock, `commit_to_used`, `record_entry_fill`, then the protective call with `int(event.filled_qty)`, `float(event.avg_fill_price)`, reason "entry_fill"; result unread; registrations after; synchronous on the publisher's thread | IS-043 (OP-NS1 and OP-NS2, OP L116-124: "Order: commit → record → exits → smart_tgt register"; FIX-016 comment OP L2152-2155: exits "DEFERRED to fill time and placed at the ACTUAL filled qty"); A10 AL-18 (MATCH; its sources OP:690-691) | OP L1767-1786, L2089-2171 (pop L2098-2100; commit L2116-2135; record L2137-2150; call L2156-2171); core/events.py L300-340 (handlers run inside `publish()`; their exceptions are collected, logged and raised as EventDispatchError) | P1-S001 to P1-S006, P1-S013, P1-S014, P1-S020, P1-S022, P1-S023, P1-S025, P1-S030 | MATCH; flow and state, failure handling; owner A11 (receiving side), A10 (call sites); B-098 L1-098 (A10 AL-18); FP-05, FP-09, FP-14 (exceptions that leave the method) |
| FP-22 | FH-01 routes (b) and (c), partial fills and duplicate deliveries: OrderPartiallyTerminated → pop; exit legs logged and skipped; commit and record with the filled quantity; protective call at the filled quantity, reason "partial_terminated_<reason>"; the OrderStatusChanged fallback (`qty_filled > 0`) does the same with reason "..._fallback"; a second delivery for the same id finds no row and returns; route (a) reads with `get` at its guard (OP L1775-1780) and `_handle_entry_fill` pops later without testing the result (OP L2098-2100, P1-S018), using the entry from the earlier `get`, so the docstring's "pops from _fill_map atomically, so OrderPartiallyTerminated and OrderFilled cannot double-process" (L1806-1807) holds for deliveries that do not interleave; an OrderFilled whose `get` precedes route (b)'s or (c)'s pop would also proceed (the occurrence stays UNKNOWN, P1-S158 (1), (2)) (corrected at check: AU1 check A, FP-22; RESOLUTION 6 (AU1)) Draft wording: «a second delivery for the same id finds no row and returns» | IS-042 (FIX-028 docstring OP L1790-1807, incl. "Idempotency: pops ... cannot double-process"; its retry and soft_kill sentence is A10 AL-09's, P2 side, not re-audited); OP-NS3 (OP L125-128: "ALSO places exits for any non-zero qty_filled"); the fallback comment OP L2017-2022 ("process it (safe fallback)") | OP L1808-1896 (pop L1810-1815), L1936-2087 (pop L1942-1946; fallback L2023-2087) | P1-S007 to P1-S012, P1-S017, P1-S018 | MATCH (static; occurrence UNKNOWN, P1-S158 (1), (2)); flow and state, failure handling; owner A11, A10; FP-14 and FP-15 (the values passed), FP-13 (the alert after route (b)) |
| FP-23 | Zero-quantity guard at the first placement: `qty_filled <= 0` → WARNING and return, in both protective methods | IS-025 (OP L2851: "qty_filled ≤ 0 → skip (nothing to protect)"); IS-036 (OP L3148, the same) | OP L2863-2868, L3157-3162 (WARNING "order_placer.limit_triple_exits_skipped_zero_qty" / "co_tgt_exit_skipped_zero_qty") | P1-S032, P1-S048 | MATCH; failure handling, logic; owner A11; FP-14 (the other inputs, unchecked) |
| FP-24 | LIM SL leg first: the SL is sent before the target; a BrokerError at the SL → CRITICAL "caller must hard_kill", re-raise, target not attempted; an empty SL id → OrderRejectedError; OP's generic route then runs the emergency exit and the hard kill | IS-021 (OPL3, LIM L33-35, the SL part: "if SL fails NO TGT is attempted — caller must escalate"); IS-022 (LIM L287-289: "SL-first order matters: if SL fails we do NOT attempt TGT"); IS-024 (OP-LM3 SL line, as replaced on 2026-07-22: "an SL failure escalates via order_placer (_emergency_market_exit + hard_kill), not 'cancel ENTRY'", docs/locked_decisions.yaml L673-674); IS-001 (OP-NS5 and its update, OP L141-160) | LIM L381-414 (call L382-391, except L392-408, empty id L410-414); OP L2909-2945 (emergency exit L2940-2943, hard kill L2944) | P1-S036, P1-S061, P1-S068 to P1-S070 | MATCH (narrowed: a BrokerTimeoutError at the SL call, broker/zerodha_adapter.py L307-311, L325-327, a BrokerError, core/exceptions.py L215, takes the same route although the SL may have reached the broker; the emergency exit's Bug E cancel reads only orders rows, OP L3831-3858, so a live SL with no row would not be cancelled: FP-40); failure handling, flow and state; owner A11 (files A10's), A13 (kill: call) (corrected at check: AU1 check A, FP-24; RESOLUTION 4, 6 (AU1)) Draft wording: «MATCH; failure handling, flow and state; owner A11 (files A10's), A13 (kill: call)»; FP-01 (a raise after the SL was accepted), FP-39 (LTP route) |
| FP-25 | SL order form and the key `capital.sl_limit_offset_pct` (Q8): order_type "SL"; limit = trigger x (1 - offset) for a SELL stop, x (1 + offset) for a BUY stop, tick-rounded away from the trigger (formula A09's, cited); the offset comes from configuration through main.py into LIM's constructor | IS-047 (OPL7, LIM L39-41: "ALL SL legs use order_type="SL" (stop-limit) with a limit price offset past the trigger by sl_limit_offset_pct (default 0.5%)"; config/system_config.yaml L204 comment) | config/system_config.yaml L204 `sl_limit_offset_pct: 0.005` (FACT about the file); core/config_loader.py L346 (default 0.005), L357-363 (validator: >= 0 and < 0.10); main.py L3018-3022 (passed to LIM); LIM L157, L167 (stored), L374-379 (used); no other read on P1's routes; production value UNKNOWN / NOT ESTABLISHED | P1-S075, P1-S123 | MATCH; logic and calculation, defaults and units (a fraction); owner A11 (the use), A02 (definition, loader), A09 (formula); P1-S158 (8); A09 PD-04 (R-15: the low-trigger case, added side) |
| FP-26 | Exit side and signs (LONG and SHORT): the exit side is the opposite of the entry side ("SELL" for "BUY", else "BUY") in every P1 place; the SL limit is offset in the exit side's direction; the target is computed by direction (FH-36, cited only) | IS-048 (OPL2, LIM L30-31: "SL/TGT side = opposite of signal side (always closing orders)") | LIM L135-137; CO L61-62; OP L2585, L2995, L3236, L3273 (rows and tracking); orders/price_math.py L209-213 (SELL stop rounds down, BUY stop rounds up; cited) | P1-S136 | MATCH (an empty or lower-case side would yield "BUY"; not reached on the committed path, FP-14); logic and calculation, signs; owner A11 |
| FP-27 | Band clamp and placeability gate at the caller (A10 AL-20's receiving side; the formula is FH-36, cited only): with band data the SL is clamped; an SL not placeable → CRITICAL and SLUnplaceableError (a BrokerError), which `_is_ltp_validation_error` excludes, so OP runs the emergency exit and the hard kill; a target not placeable → SL-only (FP-20); clamped values are the ones sent and stored, and the clamp flags reach the after-check | IS-049 (LIM L304-316: SL unplaceable "-> the position cannot be stopped -> raise SLUnplaceableError; OrderPlacer emergency-closes + hard_kills"; TGT unplaceable "-> benign, the SL still protects -> place SL only"); IS-001 (OP L158-159: "SLUnplaceableError ... is the residual truly-unprotectable case"); IS-050 (forensics document L126-128: SLUnplaceableError "→ step 5 directly (never the retry queue; explicitly guarded)") | LIM L319-367 (`placeable` read at L328, L352), L452-463, L504-525 (`sl_clamped`, `tgt_clamped`); OP L3337-3342, L2909-2945, L3120-3126 | P1-S071 to P1-S074, P1-S077, P1-S151 | MATCH; logic, failure handling, consistency across components; owner A11 (the use; file A10's), A09 (formula, cited only); B-099 L1-099 (A10 AL-20); FP-08 (no band data), FP-15 (0.0 fill) |
| FP-28 | Full-result persistence and its failure: product from the trade's intent; SL row (order type from the legs, price = SL limit, trigger) and TGT row (LIMIT, price) inserted in one transaction with status 'PENDING' and `qty_filled` 0; on failure CRITICAL, both broker ids cancelled with a reason, hard kill, return | IS-025 (OP L2860-2861: (corrected at check: AU1 check A, FP-28; RESOLUTION 6 (AU1)) Draft wording: «IS-025 (OP L2858-2860:» "Persist/track failures AFTER broker ack: cancel the broker orders best-effort, hard_kill, do not re-raise"); IS-070 (OM L347-349: "Either every row commits or none do. If any INSERT raises, the transaction rolls back and the exception propagates so the caller (order_placer) can cancel the corresponding broker orders"); IS-037 (OP-BL8d) | OP L2994-3043 (specs L2996-3018; insert L3024-3025; failure L3026-3043, cancel L3038-3041, kill L3042); OM L339-392 ('PENDING' and NULL for non-positive prices) | P1-S041, P1-S042, P1-S046, P1-S088 | MATCH (the resolver routes: FP-05; the CO persist failure: FP-09; a cancel that fails is logged CRITICAL and the kill still fires); failure handling, flow and state; owner A11 (files A10's), A03 (the rows: own writes only); FH-06, FH-17 |
| FP-29 | Registration for tracking after the rows persisted: per leg, the fill-map row first (under `_fill_map_lock`, held only around the dict write), then `order_monitor.track()`; keyed by the adapter's internal id; quantity = the filled quantity; expected price = the SL trigger / the target price; side = the exit side | IS-051 (OP-AR1, OP L163-169: "_fill_map insert MUST happen BEFORE order_monitor.track()"; OP L3045-3046); IS-043 (OP-NS1: exits "at the ACTUAL filled qty") | OP L3045-3089 (full), L2631-2652 (SL-only), L3271-3296 (CO); broker/order_monitor.py L252-293 (`track`, A04's contract) | P1-S043, P1-S047, P1-S115 | MATCH (the failure route: FP-06; the rows' fields: FP-17); flow and state, locks; owner A11 (files A10's), A04 (`track`); Q7 |
| FP-30 | FH-08 non-DELIVERY routing: LIMIT_TRIPLE → LIM.place_exits with stop, target and `entry_fill`; CO_PLUS_TGT → CO.place_exits without the stop; any other protocol → ValueError | IS-052 (FEE L136-144: "Routes to protocol-specific place_exits(): LIMIT_TRIPLE: places both SL + TGT ... CO_PLUS_TGT: places TGT only ... Raises: ValueError if order_protocol is not LIMIT_TRIPLE or CO_PLUS_TGT") | FEE L179-211 (selection L179-187, log L189-196, CO call L199-204, LIM call L205-211); the DELIVERY gate FEE L151 precedes it (AU5's) | P1-S061, P1-S062 | MATCH; flow, consistency across components; owner A11 (file A10's); DELIVERY branch AU5 |
| FP-31 | FH-09 CO.place_exits success and BrokerError routes: TGT LIMIT on the exit side at the filled quantity, tag truncated; a BrokerError is logged CRITICAL and re-raised; the result carries empty SL fields and the target's ids and price | IS-040 (CO L181-191: "this only places the TGT leg"; "Raises: BrokerError if TGT placement fails") | CO L169-255 (call L199-208, BrokerError L209-220, result L246-255); CO L61-62 | P1-S064 to P1-S067 | MATCH (the empty-id raise and OP's kill: FP-19; the docstring's field: FP-11); unreachable on the committed wiring (FP-18); failure handling; owner A11 (file A10's) |
| FP-32 | FH-15 price comparison: `_exit_price_mismatch` treats a missing or zero placed or intended price as a mismatch, else a difference above `max(0.05, 0.2% of intended)`; `_explained_by_clamp` is true only when a clamp price exists and the placed price matches it within the same tolerance | IS-033 (OP L4184-4188: "Tolerance = max(₹0.05, 0.2% of intended): absorbs tick rounding while still catching a real clamp ... A missing/zero placed price is a mismatch"; OP L4198-4207: "a placed price that matches NEITHER the intended NOR the band is a REAL mismatch ... This is NOT blind 'a clamp happened -> suppress'"); IS-035 (tests L372-456) | OP L4182-4211 | P1-S097 | MATCH (the literal floor and its effect on what the check can see: FP-04); logic and calculation; owner A11 |
| FP-33 | FH-16 `OM.record_exits_verification`: `UPDATE trades SET exits_verified = ?, exits_verify_detail = ?, updated_at = ? WHERE trade_id = ?` in one transaction; its P1 callers catch every exception (OP L4347-4353 logs ERROR; OP L2969-2974 passes) | IS-034 (OM L275-281: "persist the SL/TGT placement after-check verdict ... Best-effort UPDATE (the fill path must not break if this write fails)") | OM L272-287; OP L2969-2974, L4347-4353 | P1-S098, P1-S099 | MATCH (the row count is not read; on P1's routes the trade row exists, so no zero-row case arises there: INTERPRETATION; what the stored text asserts: FP-03, FP-04); flow and state; owner A11 (the use; file A10's), A03 (columns: own writes only) |
| FP-34 | FH-17 calls OP L2608 and L3038: best-effort per-id cancel with a reason; the adapter is reached through the protocols (A10 AS-09 part (i), unchanged); the default variety "regular" is the variety of every P1 exit leg; CRITICAL `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED` on a refusal or exception, then the next id; the body never raises | IS-037 (OP-BL8d, OP L72-76: "best-effort ... on result.success=False (or unexpected exception) logs CRITICAL ... It does NOT abort cleanup for the remaining orders"; OP L4581-4588) | OP L2608-2610, L3038-3041, L4576-4635; variety "regular" on P1's exit rows OP L2593, L3003, L3014, L3244; broker/zerodha_adapter.py `cancel_order` (A04's contract: refusals returned as `success=False`, A04 RECONCILED TOPIC RECORD L60) | P1-S088, P1-S103, P1-S110 | MATCH; failure handling, consistency across components; owner A11 (P1's calls), A10 (the lookup, AS-09 unchanged), A04 (`cancel_order`); B-092 L1-092; FP-09 (the call at L3267) |
| FP-35 | FH-05 call side (managers' side AU3): the BreakevenManager registration never runs (main.py passes no `breakeven_manager`; the guard's `strategy_obj` is not a `_FillEntry` slot, so it can never hold either); the SmartTgtManager registration is gated on CO_PLUS_TGT with a manager and its configuration, reads `trades.sl_initial`, the instrument token (0 on a cache miss) and the validated `trigger_pct`/`step_pct`; any exception is logged CRITICAL and not re-raised | IS-055 (A10 AX-07, as recorded there: the breakeven manager is "expected-absent" in config/expected_managers.yaml, and orders/breakeven_manager.py L395-397 says the reference "is always None and register_trade() is never called"; OP L577, L622: "FIX-132 Item 8 ... None = disabled"); IS-056 (BL-7d, OP L2201-2203; BL-7b, OP L597-603: "CO_PLUS_TGT protocol needs trigger_pct/step_pct at fill time"); core/config_loader.py L1687-1700 (both fractions required and validated, as A10 AX-04 records) | OP L2173-2199 (guard L2174-2179), L2201-2240 (gate L2204-2208; reads L2210-2221; register L2222-2232; CRITICAL L2233-2240); OP L498-503 (`__slots__`); main.py L3061-3088 (no `breakeven_manager`; `smart_tgt_manager` and `smart_tgt_config` passed, L3071-3072) | P1-S026 to P1-S029, P1-S120, P1-S143, P1-S154 | MATCH (as the later "expected-absent" texts and BL-7b state; the unread `enabled` key: FP-10; the protocol that keeps the gate shut: FP-18); flow and state, configuration; owner A11 (the call side), AU3 (the managers); R-52 (A10 AX-04), R-53 (A10 AX-07), A10 AL-06 (unchanged) |
| FP-37 | FH-11 ExitLegsResult, P1 side: a frozen dataclass with required SL fields, optional target fields, `tgt_placed` (default True) and clamp flags; LIM builds the full and the SL-only results from the values it sent (the stop after the clamp, the SL limit, the target after the clamp) and the adapter's ids | IS-023 (LIM L78-86 and the field comments L90-108: "False = SL live, TGT not placed"; "When True, the clamped band ceiling is the placed price") | LIM L73-109, L433-446, L504-525 | P1-S067, P1-S080, P1-S082 | MATCH (the docstring's "both legs are present": FP-11; the GTT fields: AU5); logic, flow and state; owner A11 (P1 side; file A10's), AU2 (TgtOnlyResult) |
| FP-38 | FH-35 where P1's code uses it: `_LEG_SL` / `_LEG_TGT` on the exit fill-map rows; `_TERMINAL_ORDER_STATUSES` in the after-check's `_live`; `_LEG_TO_EXIT_REASON` and `_PROTOCOL_TO_PRODUCT` not read by P1 (it writes the keys they are later read with: FP-17); the smart-target settings and the breakeven manager as in FP-35; `emergency_exit_buffer_pct` read only by the emergency exit (P2's) | The leg taxonomy comment (OP L392-405, IS-071: exit legs routed to the exit handler); IS-003 (FP-10 part (ii), the "Mirrors" comment) | OP L407-411, L415-419, L425-428, L435-437, L2633-2642, L3049-3079, L3277-3286, L4257-4262 | P1-S094, P1-S118, P1-S119 | MATCH (uses as the comments state; the comment's "Mirrors": FP-10 (ii)); consistency across components; owner A11 (uses; file A10's), AU2 and AU4 (their uses) |
| FP-39 | LTP-validation errors at the first placement: `_is_ltp_validation_error(exc)` (code 16418, or "trigger price" / "ltp cannot be validated" in the message or rejection reason; SLUnplaceableError excluded first) → `_add_to_exit_retry(...)` and return, with no CRITICAL, emergency exit or kill at that point | IS-050 (OP L2910: "FIX-061: Detect LTP validation errors and add to retry queue"; forensics document L121-128: "LTP-validation error ... → retry queue ... SLUnplaceableError ... → step 5 directly (never the retry queue; explicitly guarded)"); OP L3332-3340 docstring and comment | OP L2909-2919, L3330-3359; `_add_to_exit_retry` from OP L3361 (the retry itself is P2's) | P1-S036 | MATCH; failure handling; owner A11 (the routing), AU2 (the exit retry) |

Totals for section 4: 20 MATCH records (FP-20 to FP-39), of which one is "MATCH with a recorded conflict" (FP-20).

### 5.5 Handoffs to other topics
STATUS: DONE

Nothing in any other topic's record is changed, re-classified or re-decided here. Each row names what A11 (part AU1)
hands to the topic or cites from it, and the AU1 records concerned. Other parts of this AUDIT appear at the end.

| Topic | Their ID(s) | What A11 hands or cites (their record unchanged) | AU1 record(s) |
|---|---|---|---|
| A10 | AS-01 (B-091) | Cited: the selection at OP L961 and the absent reader stay A10's. A11 adds only the receiving side: the protective route is always LIMIT_TRIPLE on the committed wiring, so the CO exit path and its texts are unreachable | FP-18, FP-19, FP-31 |
| A10 | AS-09 (B-092) | Cited: the placer's cancel lookup and arguments stay A10's. A11 adds the one-argument cancel at OP L3267 on P1's CO route and the two calls at OP L2608 and L3038 | FP-09, FP-34 |
| A10 | AS-11 (B-093), AL-04 | Cited: the alert bodies and the PARTIAL FILL delivery stay A10's. A11 adds the protective state the texts claim (tick marks, "SL placed") against what P1 placed | FP-13 |
| A10 | AL-08 (B-095) | Cited: the 0.0 fill conversion and the absent check stay A10's. A11 adds the protective consequence (legs priced from 0.0; LONG verdict 1) | FP-14, FP-15 |
| A10 | AL-15 (B-097) | Cited: the continuation after a commit or record failure stays A10's MATCH. A11 adds that the protective call still runs and reads no kill-switch state, and this is now an A11-side ISSUE (FP-36, result changed at check): placement under HARD_KILL against the adjacent comment (OP L2129-2135) and the kill's texts (IS-420); the point A10 AL-15 hands to A11 and A13 (A10 AUDIT L1824, L1843) gets an A11-side answer; the kill's own consequence stays A13's (corrected at check: AU1 check F.5, A10 AL-15 (B-097); RESOLUTION 2.1) Draft wording: «A11 adds that the protective call still runs and reads no kill-switch state» | FP-36 |
| A10 | AL-18 (B-098), AL-10 | Cited: the call sites and the synchronous handoff stay A10's. A11 adds whether P1's methods raise into the handlers and the duration question (AL-10 stays UNKNOWN) | FP-21, FP-05, FP-09, FP-14 |
| A10 | AL-20 (B-099) | Cited: A10's calls against A10's texts stay A10's MATCH. A11 adds the band gate's use of `placeable` and the clamp flags on P1's side | FP-27, FP-37 |
| A10 | AL-06, AL-09 | Cited only, at the points named in FP-35 and FP-22 | FP-35, FP-22 |
| A10 | AX-04 (R-52), AX-07 (R-53) | A11 is an added side; disposition in AU3. A11 cites the call side of the manager registrations | FP-35 |
| A10 | (files; FH-38) | orders/order_placer.py and orders/limit_exit_placer.py are A10's files; A11's records concern the protective behaviour in them, not the files' ownership. FH-38 (the entry placement: OP.place L1563-1731, `_persist_entry_orders` L4677-4701, LIM.execute L239-248, CO.execute L123-133 and L156-165) is cited only (D-49, D-52 D1) | all FP records; FP-18, FP-13 (FH-38 cited) |
| A09 | PD-04 (R-15), PD-19 (R-49) | A11 is an added side; disposition in AU3 (R-15) and AU5 (R-49). A11 cites the callers' side: the SL limit price from the configured offset, and `calc_tgt_price` with the fill price. FH-36 (the A09 helpers at P1's call sites: `calc_tgt_price` at OP L2872 and L3166, `clamp_exit_into_band` at LIM L324 and L346) is cited only (D-49, D-52 D1) | FP-25, FP-15, FP-04, FP-27, FP-19 |
| A04 | (contracts cited) | The adapter's validation, snap and limiter acquire (place_order), `cancel_order` and its default, `track` and its duplicate-id ValueError, the order monitor's restart re-tracking, `get_quote`. A11 cites these contracts and does not re-decide them ; added: (1) FP-40: the adapter's FAILED marking of the internal order on every SDK exception and its translation of network errors and timeouts to BrokerTimeoutError (broker/zerodha_adapter.py L307-311, L325-327, L655-661); A04 OA-08 and OA-20 (A04 RTR L60) cited unchanged; OIR A04-16 (Rama answered OPEN) cited, not answered; (2) LC-05 (FP-41's finding): the monitor's restart re-tracking of ENTRY rows (fact relied on) (added at check: AU1 check F.5, A04; RESOLUTION 4)| FP-01, FP-02, FP-04, FP-06, FP-08, FP-09, FP-16, FP-29, FP-34 |
| A13 | (kill switch) | The kill switch's resting-exit cancel (capital/kill_switch.py L1598-1634) selects from the orders table; A11 hands the consequence that an unrecorded SL is not cancelled, and the hard kill called from P1's routes ; added: (1) FP-36's handed point: the KS6 / HARD_KILL texts (L6, L512-516, L694-698) against P1's placement under a kill; the flatten thread (L1193-1201) and its single resting-exit cancel per trade (L1855-1858) against legs inserted later; A11 cites the contract and the consequence and decides nothing for A13; (2) FP-40: the same cancel cannot see an SL that timed out and has no row; (3) the TGT retry consults the kill (orders/tgt_retry_manager.py L272-276, P2's), cited for the inconsistency (added at check: AU1 check F.5, A13; RESOLUTION 2.1, 4)| FP-01, FP-07, FP-19, FP-24, FP-36 |
| A12 | (reconciler) | The reconciler named as backstop in OP comments (cited only); the post-restart fill with no rebuilt fill-map entry (A12's adoption, P7's to establish); the comment "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES" against a reconciler set without REJECTED (no result changes) ; added: (1) FP-40: the reconciler's STATE_UNKNOWN classifier for a timed-out placement (orders/order_reconciler.py L2745-2755, L2768-2770; A12's; cited as a later-dated HISTORICAL source, IS-421); (2) LC-05 (FP-41's finding): the reconciler's adoption, as for FP-16 (added at check: AU1 check F.5, A12; RESOLUTION 4)| FP-06, FP-10, FP-16 |
| A01 | (wiring, event bus) | main.py wiring (resolver L2349 and L3070, OrderPlacer L3061-3088 with no default protocol and no breakeven manager, LIM offset L3018-3022) and the event bus's collect-and-raise (core/events.py L300-340), cited | FP-05, FP-18, FP-21, FP-35, FP-02 |
| A02 | (keys) | The definitions and loader of `smart_tgt.enabled` and `sl_limit_offset_pct` stay A02's; A11 cites the use only ; added: `tgt_retry.enabled` (config/system_config.yaml L486-487, A02's definition): FP-03's latent part cites its only read site (main.py L3153, TGTRetryManager), which P1's "TGT retry queued" verdict does not consult (added at check: AU1 check F.5, A02; RESOLUTION 6 (AU1))| FP-10, FP-25 |
| A03 | (columns) | The verdict column and the retry flag columns and query (state_store L1639-1656, L1687-1699); A11 records only its own writes | FP-03, FP-10, FP-12, FP-28, FP-33 |
| A14 | (delivery) | Telegram delivery of the texts named in FP-13 (alerts/telegram_notifier.py L348-356: the send signature the PARTIAL FILL call does not meet) stays A14's | FP-13 |
| A15 | (display) | The dashboard's read of `smart_tgt.enabled` (ops_dashboard/backend/services/capacity.py L127, L304) is A15's; cited only | FP-10 |
| AU2 (this AUDIT) | P2 | The exit retry manager, the emergency exit's own body and its limiter use during shutdown, LIM L557, the hard-kill calls at OP L3626, L3647 and L3702, the after-check caller at OP L3763 (FH-14), and `TgtOnlyResult` ; added: (1) FP-40: the TGT retry's guard reads orders rows (OP L432-434), so a timed-out but working target could be placed twice (a consequence only; P2's); the emergency exit's Bug E cancel reads orders rows (OP L3831-3858); (2) FP-36: the TGT retry checks `is_active("exit")` (orders/tgt_retry_manager.py L272-276); first protection does not; (3) FP-03: TGTRetryManager's own `enabled` flag (main.py L3153) (added at check: AU1 check F.5, AU2; RESOLUTION 2.1, 4)| FP-02, FP-07, FP-08, FP-12, FP-37, FP-39 |
| AU3 (this AUDIT) | P3 | The managers (breakeven, smart target) and the added-side records R-15, R-52 and R-53 | FP-10, FP-35, FP-14 |
| AU4 (this AUDIT) | P4 | Exit fills and the consumer of the exit rows' literal protocol and absent intent | FP-17, FP-38 |
| AU5 (this AUDIT) | P5 | The DELIVERY and GTT branch, and the added-side record R-49 | FP-30, FP-15, FP-04 |
| AU7 (this AUDIT) | P7 | Q7 and restart consolidation ; added: LC-05 (FP-41's finding: a post-restart ENTRY fill is dropped with no record); FP-16's UNKNOWN stays for AU7 to consolidate (Q7) (added at check: AU1 check F.5, AU7; RESOLUTION 4)| FP-16, FP-29 |

### 5.6 Totals
STATUS: DONE

**Records by result (40 records: FP-01 to FP-40; FP-41 retired, never a record, its finding counted in LC-05; no ID reused or renumbered; counted by tools/counts.py over the assembled section 5)** (corrected at resolution: RESOLUTION 13; recomputed at assembly) Draft wording: «**Records by result (39 records, FP-01 to FP-39; no ID reused or renumbered)**»

| Result | Count | Records |
|---|---|---|
| ISSUE | 20 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «18») | FP-01 to FP-15, FP-17, FP-18, FP-19, FP-36 (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1), FP-40 (added at check: AU1 check C, proposed FP-40; RESOLUTION 4) (of which "ISSUE with MATCH part(s)", counted as ISSUE: FP-04, FP-08, FP-11, FP-17, FP-36) |
| UNKNOWN / NOT ESTABLISHED | 1 | FP-16 |
| MATCH | 19 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «20») | FP-20 to FP-35, FP-37 to FP-39 (of which "MATCH with a recorded conflict": FP-20, its basis corrected at check: AU1 check A, FP-20) |
| Total | 40 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «39») | |

**KNOWN DEFECT (provisional)**
- Given: none.
- Contested: none. (FP-19 records a contested reading of OP-LM3's intent, two readings and none given; that is a
  contest about intent, not about the KNOWN DEFECT conditions, which FP-19 considers with (b) failing.)
- Considered and not given (12): FP-01 ((c) not established); FP-02 ((c) not established; depends on P7-S132);
  FP-03 ((c) fails for route (i), not established for route (ii)); FP-04 ((b) fails); FP-05 ((c) fails); FP-06
  ((b) fails); FP-08 ((b) fails); FP-09 ((a), (b), (d) hold, (c) fails: the STUDY's provisional label at P1-S055 is not
  supported); FP-12 ((d) fails; (c) not established); FP-15 ((c) not established); FP-17, derivation part ((c) fails);
  FP-19 ((b) fails). Added: FP-40 ((a) holds for the SL sub-case and fails for the TGT sub-case; (b) fails): 13 with FP-17 counted in both lists, 12 records by tools/counts.py (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(12)»).
- Not considered, "(a) fails (no mechanism)" (7): FP-07; FP-10; FP-11; FP-13 (the texts; for the delivery, A10
  AL-04's consideration stands); FP-14 (the absent checks; their consequences are considered in FP-01 and FP-15);
  FP-17, docstring part; FP-18. Added: FP-36 (no kill-state check at P1's placement): 8 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(7)»; AU1 check F.6).
- Not applicable: FP-16 (UNKNOWN / NOT ESTABLISHED) and the MATCH records.

**Severity words used (only with the basis stated in each record)**
- latent (10 records): FP-01, FP-02, FP-03 (route (i) only), FP-05, FP-09, FP-10 (part (i) only), FP-14, FP-15,
  FP-17, FP-19. Added: FP-07 (the label part at the four CO calls, reached only on a CO_PLUS_TGT wiring) and FP-40 (sub-case (iii), CO): 12 records (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «(10 records)»; AU1 check F.6).
- minor (2 records): FP-10 (parts (ii) and (iii) only), FP-11.
- No severity word, impact stated as "not minor": FP-03 (route (ii) and the log level), FP-04, FP-06, FP-07, FP-08,
  FP-12, FP-13, FP-18. FP-07's entry is now its docstring part; added: FP-36; FP-40 (sub-cases (i), (ii)) (corrected at resolution: RESOLUTION 13; recomputed at assembly; AU1 check F.6).
- No severity word (UNKNOWN): FP-16.
- "Not minor" is also stated, beside "latent", for FP-01, FP-02, FP-05, FP-09 (if reached), FP-14 and FP-15.

**Slice lines dispositioned per kind (against inputs/allocation/AU1_ALLOCATION.txt)**

| Kind | Slice count | Dispositioned | Where |
|---|---|---|---|
| A Points for the AUDIT | 17 | 17 (A-019 to A-035) | 2.1 |
| B Inherited items and records | 7 | 7 (B-091, B-092, B-093, B-095, B-097, B-098, B-099) | 2.3 |
| C Open Issues Register entries | 0 | 0 | none |
| D Consolidated UNKNOWN items | 0 | 0 (the part-level H34 list P1-S158 (1) to (14) is in 2.2) | 2.2 |
| E Functions and methods | 0 | 0 | 2.4 |
| F FH rows | 17 | 17 (FH-01, FH-05 to FH-17, FH-35, FH-36, FH-38), branch by branch for AU1's branches | 2.5 |
| G Areas, flows and statements | 13 | 13 (STUDY 3.1 to 3.12, and the statement range P1-S001 to P1-S164 with P1-M01 to P1-M04, 168 statements) | 2.6 |
| H STUDY section 19 | 0 | 0 | none |
| Total | 54 | 54 | |

Added-side items (manifest "also:" naming AU1, not counted in AU1's slice): R-15 (A09 PD-04), R-49 (A09 PD-19),
R-52 (A10 AX-04), R-53 (A10 AX-07); A11-side facts in 2.3, disposition in AU3 (R-15, R-52, R-53) and AU5 (R-49).

**E-IDs and FH rows with an outcome**
- E-IDs: none allocated (0 of 0).
- FH rows: 17 of 17 have an outcome. Branches: every AU1 branch of FH-01, FH-05 (call side), FH-06, FH-07, FH-09 to
  FH-17 and FH-35 has a record; FH-36 and FH-38: cited only (D-49, D-52 D1), with the citing records in 2.5; the FH-06
  GTT result and the FH-08 DELIVERY branch are AU5's (not audited here).

### 5.7 Could not establish
STATUS: DONE

Static reading of the legacy clone at 970aabf cannot decide the points below. Each stays UNKNOWN / NOT ESTABLISHED; no
runtime source, production configuration, log, database or broker was read or contacted (D-07, D-54; the common brief
section 7).

| # | What could not be established | Why static evidence cannot decide it | Record(s) |
|---|---|---|---|
| CE-01 | Whether any route occurred in production: route (c) with a positive filled quantity, a double delivery on route (a), a non-BrokerError after an accepted SL, a 0.0 fill reaching P1, a process stop leaving accepted orders unrecorded, R-15's low-trigger case, the R:R fallback (P1-S158 (1), (2), (4), (5), (9), (10), (11)) | The code shows only that each route is reachable; occurrence needs runtime logs or stored rows, which are out of scope | FP-22, FP-01, FP-02, FP-14, FP-15, FP-05; 2.2 |
| CE-02 | Production values of the keys P1 reads (`sl_limit_offset_pct`, `smart_tgt.enabled`, `trigger_pct`, `step_pct`) (P1-S158 (8)) | Only the committed file values are FACT (config/system_config.yaml); any local overlay is excluded from reading (the common brief section 7) | FP-25, FP-10, FP-35 |
| CE-03 | Whether the DEBUG record of a failed band fetch is emitted, and so whether any record exists | The effective logger level is set at runtime; the committed code logs at DEBUG (LIM L263-268) | FP-08 |
| CE-04 | The prices the adapter actually submitted after its tick snap, and what the broker did with each returned id (P1-S158 (7), (13), (14)) | The snap is inside the adapter (A04's, broker/zerodha_adapter.py L564-569) and its result is not written back to the rows; broker-side state needs the broker | FP-04 |
| CE-05 | Whether a non-BrokerError can follow an accepted SL under the documented set-up (KNOWN DEFECT condition (c)) | It rests on the form of a server answer (a 0.0 average price published by the monitor, A04's; A10 AL-08) or on an adapter-internal failure, neither established statically | FP-01, FP-14, FP-15 |
| CE-06 | Whether an entry fill can be handled while the shutdown event is set and the limiter waits | The documented shutdown sequence is P7-S132, OPEN FOR RAMA | FP-02 |
| CE-07 | Whether `track` can fail on P1's routes under the documented set-up | `track` raises only on a duplicate order id (order_monitor L281-293); whether the broker or a replay can present a duplicate id is not established | FP-06, FP-29 |
| CE-08 | Whether a database persist or record failure arises at the points P1 handles | The handlers exist; the conditions for a SQLite failure at those points are runtime facts | FP-03 (route (ii)), FP-12 |
| CE-09 | What protects an entry that fills after a restart | P1's code places nothing for it (the fill-map lookups return on no entry: OP L1776-1780, L1813-1815, L1945-1946); a protection by the reconciler's adoption is A12's code and P7's to establish | FP-16 |
| CE-10 | Whether any process outside the code watched the CRITICAL-only routes (P1-S158 (6)) | Operations outside the repository are not visible in the code | FP-03, FP-06 |
| CE-11 | The duration of the synchronous protective work on the publisher's thread (P1-S158 (3)) | Duration is a runtime measure (core/events.py L300-340 shows only that it is synchronous) | FP-21 |
| CE-12 | The runtime truth of the legacy claims about the verdict column (P1-S158 (12)) | The claims are HISTORICAL texts (docs/SYSTEM_MAP.md L1407; the incident note L184-185, L199-200) | FP-04 |
| CE-13 | Rama's intent for: a raise after an accepted SL; what the verdict was meant to prove; a tracking failure and a kill without an emergency exit; post-restart entry protection; a missing CO target (OP-LM3's CO reading is contested, two readings); placement under a hard kill (FP-36); an exit-leg timeout (FP-40) (added at check: AU1 check F.7, CE-13; RESOLUTION 6 (AU1)) | No source decides these; the sources found conflict or are silent (section 8, NOT asked) | FP-01, FP-04, FP-06, FP-07, FP-16, FP-19 |
| CE-14 | Whether a timed-out exit order (SL or TGT) reached the broker (FP-40) (added at check: AU1 check F.7, proposed CE-14; RESOLUTION 6 (AU1)) | A runtime and broker fact; A04's contract (OA-08, OA-20) is cited unchanged | FP-40 |
| CE-15 | The order of the hard kill's flatten against P1's later insert of the exit rows (FP-36) (added at check: AU1 check F.7, proposed CE-15; RESOLUTION 6 (AU1)) | The flatten runs on its own thread (capital/kill_switch.py L1193-1201) and cancels each trade's resting exits once, from the orders table (L1855-1858); whether P1's legs are inserted before or after that step is a runtime ordering | FP-36 |

### 5.8 Draft questions about intent for Rama (NOT asked)
STATUS: DONE

Draft wording only. None of these has been asked; nothing is raised at this stage. Each is tied to the record that
would use the answer. Existing open items (P7-S132; A10-17; A10-31) are not repeated here.

| # | Draft question (plain wording) | Record(s) |
|---|---|---|
| Q-01 | When the stop-loss order has been accepted by the broker and the target order then fails with an unexpected error (not a broker rejection), was the system meant to treat the position as unprotected, flatten it at market and stop trading, or to keep the accepted stop-loss and only retry the target? If it flattens, was the accepted stop-loss meant to be cancelled first? | FP-01 (and FP-02 for the same case during shutdown) |
| Q-02 | The "exits verified" mark on a trade: was it meant to prove that the stop-loss and target are actually working at the broker, or only that the system recorded the orders it sent, with the values it meant to send? | FP-04 (also FP-15, FP-03) |
| Q-03 | When the stop-loss and target are placed but the system cannot start watching them (tracking fails), what was meant to happen: cancel both and stop trading, keep them working and only alert, or something else? And when the system stops trading because the protective orders could not be recorded or watched, was it meant to flatten the position at market first? | FP-06, FP-07 |
| Q-04 | After a restart, if an entry order that was still working before the restart then fills, what was meant to place its stop-loss and target? | FP-16 |
| Q-05 | On the cover-order route, if the target order fails while the cover order's own stop-loss is working, was that meant to be treated as a breach (stop trading at once) or, as on the limit route under the FIX-190 change, as a missed target with the stop still protecting? | FP-19 |
| Q-06 | If the system has already stopped trading with a hard kill when an entry fill arrives (for example because recording the capital commitment failed), was the stop-loss and target for that position still meant to be placed, or was the kill meant to block them and leave the position to the kill's own flatten? (added at check: AU1 check F.8, proposed Q-06; RESOLUTION 9.2; not asked) | FP-36 |
| Q-07 | When placing a stop-loss or a target order times out, so that the system does not know whether the broker received it, was that meant to be handled like a rejection (today: flatten and stop trading for the stop-loss; mark the target for retry), or as an unknown outcome to be checked with the broker first? This is distinct from OIR A04-16, which asks about the order's own record; A04-16 stays OPEN (Rama answered OPEN) and is not repeated, answered or changed. (added at check: AU1 check F.8, proposed Q-07; RESOLUTION 9.2; not asked) | FP-40 |

### 5.9 Intent sources cited
STATUS: DONE

All sources are HISTORICAL (what a text said when written); every file:line was re-read at 970aabf for this section.
Quotes are exact except for "…" (omitted words). Abbreviations as in 1.1. The assembler numbers these for the AUDIT.

| ID | Source (file:lines, key or record) | Quoted words | Cited by |
|---|---|---|---|
| IS-021 | OPL3, LIM L32-35 (module docstring) | "place_exits() failure: SL-first, so if SL fails NO TGT is attempted — caller must escalate (position is live with no SL). If TGT fails after SL: SL still stands; raise." | FP-20, FP-24 |
| IS-022 | LIM `place_exits` docstring L284-298 (SL-first L287-289; Raises L294-298) | "SL-first order matters: if SL fails we do NOT attempt TGT (better to raise with no TGT than leave a naked TGT …)"; "Raises: BrokerError on any leg failure. Caller is responsible for escalating (position is live with no protection if SL failed; position has only SL if TGT failed)." | FP-01, FP-20, FP-24 |
| IS-023 | LIM `ExitLegsResult` docstring L78-86; field comments L90-108 | "On full success both legs are present and ``tgt_placed`` is True."; "if the SL is placed but the TGT is rejected … the protocol no longer raises — the position is STILL protected by the live stop. … The caller keeps the SL and must NOT treat this as POSITION_UNPROTECTED … A genuine SL failure (position truly unprotected) still raises."; L96: "tgt_placed: bool = True     # FIX-190 Bug C: False = SL live, TGT not placed" | FP-01, FP-02, FP-03, FP-11, FP-20, FP-37 |
| IS-024 | docs/locked_decisions.yaml L669-675 (note "[SUPERSEDED 2026-07-22, doc-only]") and OP-LM3 L676-691 (CO_PLUS_TGT TGT L687-688) — L669 names "the decision below", which is OP-LM3 (L676), not OPL3 or the place_exits docstring (added at check: AU1 check D and F.9, IS-024; RESOLUTION 6 (AU1)) | L669-673: "A TGT empty-id or BrokerError now returns a partial SL-only result (FIX-190 Bug C, …) — it does NOT "raise""; L686-688: "CO_PLUS_TGT CO: raise immediately (nothing placed) / CO_PLUS_TGT TGT: soft success (return success=True, tgt_broker_order_id="") identical to OPC4 BrokerError on TGT path" | FP-19, FP-20, FP-24 |
| IS-025 | OP `_place_limit_triple_exits` docstring L2834-2861 | L2842-2843: "qty_filled is the ACTUAL filled qty, not the requested qty."; L2851: "qty_filled ≤ 0 → skip (nothing to protect)."; L2852-2856: (corrected at check: AU1 check D and F.9, IS-025; RESOLUTION 6 (AU1)) Draft wording: «L2852-2857:» "place_deferred_exits raises BrokerError → position is live with NO SL. This is a capital-protection breach. Fire kill_switch.hard_kill …"; L2857-2859: "TGT succeeded after SL failure is not possible (corrected at check: AU1 check D and F.9, IS-025; RESOLUTION 6 (AU1)) Draft wording: «L2858-2860: "TGT succeeded after SL failure is not possible» …"; L2860-2861: "Persist/track failures AFTER broker ack: cancel the broker orders best-effort, hard_kill, do not re-raise." | FP-01, FP-02, FP-05, FP-06, FP-14, FP-20, FP-23, FP-28 |
| IS-026 | OP L2955-2960 (FIX-190 Bug C comment) | "The position IS protected by the live stop, so persist the SL only and DO NOT escalate. … A missing TGT is an opportunity cost, not a protection breach." | FP-19, FP-20 |
| IS-001 | OP-NS5, OP L141-160 (module docstring) | L141-145: "On exit placement failure AFTER ENTRY fill: position is live with no SL. … Do NOT re-raise inside the event handler; reconciler is the backstop."; L148-150: "_place_limit_triple_exits now runs _emergency_market_exit … BEFORE _fire_hard_kill_for_unprotected_position"; L151-157: "The hard_kill is RETAINED (Rama, Decision 7, 22-Jul) … as an ANOMALY CIRCUIT-BREAKER that halts the trading day" | FP-07, FP-16, FP-24, FP-27, FP-19 (the OP-NS5 update L152-157 supports the CO kill on a target rejection) (added at check: AU1 check D and F.9, IS-001; RESOLUTION 6 (AU1)) |
| IS-027 | OP `_fire_hard_kill_for_unprotected_position` docstring L3784-3793 | "Escalate: a position is live with broken exit protection."; "RATIONALE (updated 2026-07-22, behaviour unchanged): callers now run _emergency_market_exit BEFORE this, so at kill time the position is normally already flat" | FP-07 |
| IS-028 | docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L48-55, L133-138, L140 | L49: "Resolution (22-Jul, later — Rama, Decision 7): the day-halt STAYS."; L133: "Emergency flatten, then kill. `_emergency_market_exit` (FIX-148) runs first: cancels this trade's resting exits (Bug E) …"; L140: "a repair exists (emergency flatten before every kill)" (L141-143, IS-424, bear on FP-06, FP-07 and FP-19 and are not quoted here) (added at check: AU1 check F.9, IS-028; RESOLUTION 6 (AU1))| FP-01, FP-07 |
| IS-029 | OP L3877-3878 (Bug E comment) and L3832-3833 (`_cancel_trade_resting_exits` docstring) | L3877-3878: "cancel this trade's resting SL/TGT FIRST so they don't survive as orphans that later re-fire into a naked position."; L3832-3833: "cancel a trade's resting SL/TGT at the broker before an emergency flatten so they don't survive as orphans. Best-effort." | FP-01, FP-02 |
| IS-030 | OP `_persist_sl_only_protected` docstring L2558-2565 | "persist + track an SL-only protected position when the TGT could not be placed (the SL is live, so the position IS protected). Does NOT emergency-exit or HARD_KILL — a missing TGT is an opportunity cost, not a protection breach." | FP-03, FP-11, FP-19 |
| IS-031 | OP L2966-2968 | "Slice 1 Part B: record the verdict (readable). No fresh alert — the SL-only state is an expected, handled condition (FIX-190 Bug C: SL is standing, TGT is owed to TGTRetryManager)." | FP-03 |
| IS-032 | OP L2614-2618 | "Flag it for TGTRetryManager to re-attempt the TGT on a backoff schedule WITHOUT touching the live SL. Best-effort — a flag failure must not break the SL-protected path (the SL still protects; worst case the TGT is simply never retried)." | FP-12 |
| IS-033 | OP `_verify_exits_placed` docstring L4225-4247; `_exit_price_mismatch` docstring L4184-4188; `_explained_by_clamp` docstring L4198-4207 | L4225-4226: "verify the just-placed SL/TGT exits landed at the intended price + qty. ALERT-ONLY"; L4231-4232: "Ground truth = the persisted exit order rows (which mirror what was sent to the broker)."; L4243-4246: "a missing/wrong SL is a protection breach -> CRITICAL; a missing/wrong TGT with the SL intact -> WARN … A clamp-explained difference is neither — verified=1, no alert."; L4186-4188: "Tolerance = max(₹0.05, 0.2% of intended): absorbs tick rounding … A missing/zero placed price is a mismatch."; L4204-4207: "a placed price that matches NEITHER the intended NOR the band is a REAL mismatch … This is NOT blind 'a clamp happened -> suppress'." | FP-04, FP-15, FP-32 |
| IS-034 | OM `record_exits_verification` docstring L275-281 | "persist the SL/TGT placement after-check verdict. verified = 1 (SL+TGT landed ok) \| 0 (mismatch) … available for audit/reports. Best-effort UPDATE (the fill path must not break if this write fails)." | FP-03, FP-33, FP-04 (the verdict's own text "verified = 1 (SL+TGT landed ok)"; AU1C-IS-010 withdrawn as a new source) (added at check: AU1 check F.9, IS-034; RESOLUTION 6 (AU1)) |
| IS-035 | tests/unit/test_slice1_rr_aftercheck.py L245-456 (tests at L245, L258, L277, L297, L318, L338, L349, L372, L395, L415, L438, L456) | test names "test_missing_sl_raises_critical", "test_missing_tgt_warn_not_critical"; L350: "CO SL is broker-managed (bracket) -> after-check verifies TGT only."; L373-374: "TGT placed at the circuit band it was clamped to … -> VERIFIED, recorded as a clamp note, NO alert."; L418: "Proves we did not blindly suppress on 'a clamp happened'." | FP-04, FP-32 |
| IS-002 | LIM `_circuit_limits` docstring L253-254; LIM L317-318 | L253-254: "best-effort (upper, lower) circuit limits from a quote. Returns (None, None) if unavailable so the caller places prices as-is."; L317-318: "Best-effort on the band fetch: no circuit data -> place as-is (gate fails open) and Bug C still handles any broker-side TGT rejection." | FP-08 |
| IS-036 | OP `_place_co_tgt_exit` docstring L3137-3156 (failure policy L3148-3155) | "place_deferred_exits raises BrokerError → position is live with NO TGT. This is a capital-protection breach. Fire kill_switch.hard_kill …"; "Persist/track failures AFTER broker ack: cancel the broker order best-effort, hard_kill, do not re-raise." | FP-05, FP-06, FP-09, FP-19, FP-23 |
| IS-037 | OP `_cancel_broker_orders` docstring L4581-4588; OP-BL8d, OP L72-76 | L4586-4588: "Never raises; cleanup must reach the FAILED+release stage regardless of cancel outcome."; L72-76: "_cancel_broker_orders is best-effort. … It does NOT abort cleanup for the remaining orders." | FP-09, FP-11, FP-28, FP-34 |
| IS-038 | config/system_config.yaml L642 (`smart_tgt.enabled`); core/config_loader.py L1687 | L642: "master switch; if false, OrderPlacer skips SmartTgt wiring"; L1687: "master switch; if False, OrderPlacer skips register_trade" | FP-10 |
| IS-003 | OP L432-434 | "Terminal order statuses — an order in one of these is no longer live … Mirrors order_reconciler._TERMINAL_ORDER_STATUSES." | FP-10, FP-38 |
| IS-039 | core/schema.sql L227-231 | "FROZEN at placement so the fill-time TGT recalc honours THIS trade's configured R:R … Read at fill by _place_*_exits; NULL on recovered / pre-v35 trades -> fill falls back to order_placer._rr_ratio (2.0) + a WARNING." | FP-10 |
| IS-040 | CO `place_exits` docstring L180-191 | "this only places the TGT leg."; "Returns: ExitLegsResult with tgt_broker_order_id, tgt_order_type="LIMIT"."; "Raises: BrokerError if TGT placement fails." | FP-11, FP-31 |
| IS-041 | OP L867 (ORDER PLACED body); OP L1904 (PARTIAL FILL body) | L867: "SL: ₹{sl_price:,.2f} ✓ \| TGT: ₹{tgt_price:,.2f} ✓"; L1904: "SL placed for {qty_filled} shares \| unfilled portion cancelled" | FP-13 |
| IS-042 | OP FIX-028 docstring L1790-1807 | "Places exit legs (SL/TGT) at the filled qty to protect the position."; "Idempotency: pops from _fill_map atomically, so OrderPartiallyTerminated and OrderFilled cannot double-process." (the retry and soft_kill sentence, L1801-1803, is A10 AL-09's, not used) | FP-22 |
| IS-043 | OP-NS1 and OP-NS2, OP L116-124; FIX-016 comment OP L2152-2155 | L116-118: "SL + TGT are DEFERRED to fill time via engine.place_deferred_exits at the ACTUAL filled qty"; L121-123: "places exits AFTER commit_to_used + record_entry_fill. Order: commit → record → exits → smart_tgt register."; L2152-2155: "For both protocols, exits are DEFERRED to fill time … LIMIT_TRIPLE: places both SL + TGT / CO_PLUS_TGT: places TGT only (SL embedded in CO bracket)" | FP-13, FP-16, FP-21, FP-29, FP-36 |
| IS-044 | OP `rehydrate_fill_map` docstring L790-794 | "ENTRY legs are intentionally skipped: their reservation_id is gone post-restart … Re-entering ENTRY into _fill_map would route post-restart fills to _handle_entry_fill, which would call commit_to_used with an unknown reservation_id." | FP-16 |
| IS-045 | OP `_FillEntry` docstring L480-496 (L491-492) | "On exit legs these fields are populated for symmetry but not consulted." | FP-17 |
| IS-004 | OP L421-424 (BL-10a) | "order_protocol → broker product code, used to derive product for CostCalculator and intent for FundManager.release_used on exit. The trades table does not persist product/intent, so we recover them from the protocol cached on _FillEntry." | FP-17 |
| IS-046 | OP9, OP L31-33; the strategies' `order_protocol` field (13 of 16 files CO_PLUS_TGT, as A10 AS-01 records; lead: A10 AS-01); docs/audit/trailing_stop_never_fired_2026-07-24.md L55 | L31-32: "order_protocol determined by intent: "INTRADAY" → default_protocol (LIMIT_TRIPLE by default; overridable at construction)."; L55: "Why every trade is LIMIT_TRIPLE (the root)." (its line numbers are the document's own, HISTORICAL) | FP-18 |
| IS-047 | OPL7, LIM L39-41; config/system_config.yaml L204 | L39-40: "ALL SL legs use order_type="SL" (stop-limit) with a limit price offset past the trigger by sl_limit_offset_pct (default 0.5%)."; L204: "limit = trigger ± 0.5% so triggered stops fill" | FP-25 |
| IS-048 | OPL2, LIM L30-31 | "SL/TGT side = opposite of signal side (always closing orders)." | FP-26 |
| IS-049 | LIM L304-316 (placeability gate comment) | "SL unplaceable (clamp to/through fill = instant stop-out) -> the position cannot be stopped -> raise SLUnplaceableError; OrderPlacer emergency-closes + hard_kills (TGT not attempted; SL-first)."; "TGT unplaceable (clamp to wrong side of fill) -> benign, the SL still protects -> place SL only + hand the TGT to TGTRetryManager" | FP-08, FP-14, FP-27 |
| IS-050 | OP L2910; forensics document (as IS-028) L121-128 | L2910: "FIX-061: Detect LTP validation errors and add to retry queue"; L122-128: "LTP-validation error (code 16418 / "trigger price" / "ltp cannot be validated") → retry queue … SLUnplaceableError … or any other BrokerError → step 5 directly (never the retry queue; explicitly guarded)." | FP-27, FP-39 |
| IS-051 | OP-AR1, OP L163-169; OP L3045-3046 | L163: "Per leg, _fill_map insert MUST happen BEFORE order_monitor.track()."; L167-169: "cleanup on track-failure pops the just-inserted _fill_map row in addition to rolling back successfully_tracked legs."; L3045-3046: "_fill_map insert FIRST, track() SECOND for each leg." | FP-06, FP-29 |
| IS-052 | FEE `place_deferred_exits` docstring L136-144 | "Routes to protocol-specific place_exits(): LIMIT_TRIPLE: places both SL + TGT (two separate orders) / CO_PLUS_TGT: places TGT only (SL embedded in CO bracket)"; "Raises: ValueError if order_protocol is not LIMIT_TRIPLE or CO_PLUS_TGT. BrokerError on broker-side failure (SL or TGT)." | FP-30 |
| IS-053 | tests/unit/test_order_placer.py L565-581; tests/integration/test_fix190_incident_replay.py L80-95 | L566-568: "TGT failure with SL standing -> partial result (tgt_placed=False), NOT a raise. … the caller must not treat it as POSITION_UNPROTECTED / HARD_KILL."; L83-84: "No circuit data to clamp -> TGT rejected -> PARTIAL (SL stands), no raise -> caller never HARD_KILLs the book." (the omitted leading words state the test's condition, no band data) (corrected at check: AU1 check D and F.9, IS-053; RESOLUTION 6 (AU1)) Draft wording: «L83-84: "TGT rejected -> PARTIAL (SL stands), no raise -> caller never HARD_KILLs the book."» | FP-20 |
| IS-054 | OP L2094-2096; OP L2129-2135; OP L1863 | L2094-2096: "Exceptions in commit_to_used / record_entry_fill are logged but not re-raised: the trade is open at the broker; the reconciler is the backstop for capital/DB drift."; L2134-2135: "DB recording of the fill still proceeds so the trade row matches broker truth."; L1863: "commit_to_used has already fired hard_kill (BL-4)" ; omitted by the selection, L2129-2134: "commit_to_used has already fired kill_switch.hard_kill before re-raising, so the system is halting new orders and cancelling in-flight ones. ... the "continue" below is effectively a wind-down -- nothing new can be placed." (these words contradict FP-36's draft MATCH: FP-36's result changes) (added at check: AU1 check D and F.9, IS-054; RESOLUTION 2.1)| FP-12, FP-36 |
| IS-055 | A10 AX-07 (lead: A10 AX-07; the manager "expected-absent" as recorded there); orders/breakeven_manager.py L395-396 (A10 records L395-397); OP L577, L622 | breakeven_manager.py: "main.py never constructs a BreakevenManager, so order_placer's reference is always None and register_trade() is never called"; OP L622: "FIX-132 Item 8: None = disabled" | FP-35 |
| IS-056 | BL-7d, OP L2201-2203; BL-7b, OP L597-603 | L2201: "register CO_PLUS_TGT trades with SmartTgtManager for SL trailing."; L601-602: "CO_PLUS_TGT protocol needs trigger_pct/step_pct at fill time" | FP-18, FP-35 |
| IS-057 | FIX-013, OP L2870-2871 | "Recalculate TGT from actual fill price to preserve R:R. SL stays anchored to original strategy level." | FP-14, FP-15 |
| IS-058 | OP-LM3 module text, OP L45-52 ("[REFINED 2026-07-22, doc-only.]") | ""Raises" is the ENTRY/SL rule; an empty broker_order_id on the LIMIT_TRIPLE TGT leg now returns a partial SL-only result (FIX-190 Bug C), NOT a raise — the SL still protects." (the text names OP-LM3, OP L51, and covers the empty-id case only; it is not a text naming OPL3) (added at check: AU1 check D and F.9, IS-058; RESOLUTION 6 (AU1))| FP-20 |
| IS-059 | OP-BL8e, OP L77-81 | "hard_kill ONLY fires when DB persist fails AFTER broker accepted orders. Protocol-only failures (broker rejected cleanly) and CoPlusTgt soft failures (CO live, TGT dead) do NOT fire hard_kill" | FP-05, FP-19, FP-07 (the CO sentence at L79-80, IS-416) (added at check: AU1 check D and F.9, IS-059; RESOLUTION 6 (AU1)) |
| IS-060 | capital/kill_switch.py L1599-1601 | "cancel a trade's resting SL/TGT orders at the broker BEFORE flattening, so they don't survive as orphans that later re-fire into a naked position. Best-effort; broker truth > DB." | FP-01, FP-02 |
| IS-061 | core/exceptions.py L285-292 (`RateLimitAbortedError` docstring) | "Rate limiter acquire() was aborted because the shutdown event was set. … INFO (not WARN/ERROR): shutdown is an expected operation, not a failure." | FP-02 |
| IS-062 | docs/SYSTEM_MAP.md L1407; docs/incident/2026-09-03_naked_position_ANANTRAJ.md L184-185, L199-200 | SYSTEM_MAP L1407: "Slice-1's after-check (`order_placer._verify_exits_placed`) flagged … `exits_verified=0` …" (a clamp-caused mismatch); incident L184-185: "exits_verified = 1 / exits_verify_detail = ok"; L199-200: "`exits_verified=1 / "ok"` marks a trade that spent ~2.5 minutes without working exits as verified." | FP-04 |
| IS-063 | OP L2980-2982 | "Should never happen — OrderPlacer constructor could allow it for tests, but _persist_entry_orders also asserts this. Log CRITICAL so the exits-placed-but-not-persisted state is surfaced." | FP-05 |
| IS-064 | OP L3098-3100 | "Do NOT cancel here: persistence succeeded and reconciler will catch any monitor coverage gap on the next cycle. Escalate since the condition is unexpected." | FP-06 |
| IS-065 | core/state_store.py L1640-1643 (`mark_needs_tgt_retry` docstring) | "Flag a trade as owing a TGT placement (Bug C: SL live, TGT not placed). … Returns True if a row was updated." | FP-12 |
| IS-066 | OP L213 (module docstring) | "Does not send Telegram alerts (alerts/ module's job)" | FP-13 |
| IS-067 | OP L1898 | "FIX-130 (Item 16): Telegram alert for partial fill" | FP-13 |
| IS-068 | LIM L281-282 (`entry_fill` parameter comment) | "actual entry fill — the placeability gate's reference (0.0 -> fail open, no polarity check)" | FP-14, FP-15 |
| IS-069 | CO L220, L222 | L220: "raise  # Propagate to OrderPlacer for hard_kill (position unprotected)"; L222: "OP-LM3: empty tgt broker_order_id is a silent failure" | FP-19 |
| IS-070 | OM L347-349 (`insert_orders_atomic` docstring, OM L339) | "Either every row commits or none do. If any INSERT raises, the transaction rolls back and the exception propagates so the caller (order_placer) can cancel the corresponding broker orders." | FP-28 |
| IS-071 | OP L392-405 (leg taxonomy, BL-7a) | "The `leg` field on _FillEntry routes OrderFilled events to the correct handler inside _on_order_filled: ENTRY → _handle_entry_fill (commit capital, open position) / SL/TGT/EOD → _handle_exit_fill (release capital, close position)" | FP-38 |

Sources added at the check (AU1 check, section D; all HISTORICAL legacy texts; their words and citing records are in the intent-sources file): IS-415 (FP-19), IS-416 (FP-19, FP-07), IS-417 (FP-06), IS-418 (FP-40; FP-20, FP-24 narrowed), IS-419 (FP-40), IS-420 (FP-36), IS-421 (FP-40), IS-422 (FP-04), IS-423 (FP-03, FP-12), IS-424 (FP-19, FP-06, FP-07), IS-425 (FP-41's finding, now in LC-05); AU1C-IS-010 withdrawn by the check (retired; RESOLUTION 8.6). (added at check: AU1 check D; RESOLUTION 6 (AU1))
