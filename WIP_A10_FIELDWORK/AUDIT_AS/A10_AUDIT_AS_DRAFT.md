# A10 AUDIT — PART AS (Protocols, entry engines and broker submission) — WRITER DRAFT

Prepared by the AUDIT AS writer helper, 09-Dec-2026 (IST). Baseline: legacy trading-system-prod-snapshot at 970aabf
(read only); project records algocore_system main at 2a43913 (read only). Authority: A10 AUDIT part plan Revision 3;
D-48 (B1, B2); D-49. STUDY section 4 (evidence file 2, part P2).

## AS.1 Scope, method and the intent-source search record
STATUS: IN PROGRESS, continues at the intent-source search record (families 5.1 (c) onward)

- **Scope (FACT).** STUDY section 4 and evidence file 2 (part P2, `A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md`):
  `EntryResult` and `EntryEngine` (`orders/entry_engine.py`); protocol selection (`orders/full_entry_engine.py` L56 to L119 and the
  OrderPlacer default, `orders/order_placer.py` L572, L617, L960 to L961); the CO and LIMIT entry `execute` methods
  (`orders/order_protocol_co.py` L91 to L165; `orders/order_protocol_limit.py` L171 to L248); `place()` from the engine call on
  (`orders/order_placer.py` L1307 to L1763); `_handle_placement_failure`, `_resolve_adapter` and `_cancel_broker_orders` (L4391 to
  L4466, L4568 to L4635); `_persist_entry_orders` (L4637 to L4706); OrderManager `create_trade`, `insert_order`,
  `insert_orders_atomic`, `update_trade_status`, `link_signal_trade` (`orders/order_manager.py` L66 to L391, L700 to L724); the
  adapter calls as calls (A04's internals not audited). Allocated items: the 65 manifest rows with part = AS (13 AUDIT points,
  9 UNKNOWNs, 43 inherited items). `place_exits`, `place_tgt_only`, `place_deferred_exits` / `_tgt_only` and every exit-side caller
  of `_cancel_broker_orders` are A11 pointers (Q1 (b); D-49).
- **Clone checks before the work** (09-Dec-2026, 17:13 IST; FACT): legacy clone `git rev-parse HEAD` =
  `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git status --short` printed nothing, shallow `true`, one commit; algocore_system
  clone `git rev-parse HEAD` = `2a4391357ff594a36077670da774dae2d0ade8be`, branch `main`, `git status --short` printed nothing.
- **Inputs read (working inputs, not kept: D-17):** the common brief, the common AUDIT brief, the part AS brief, the AUDIT part
  plan Revision 3 and the 65 AS rows of the allocation manifest.
- **Model of form:** the approved A09 AUDIT (`A09_AUDIT_2026-12-06.md`), sections 1.5 to 1.7 and section 5 (part PD); the KNOWN
  DEFECT rule of the A01 AUDIT, section 1.6, as the A09 AUDIT section 1.6 applies it (the single reading of condition (b), the
  VO-04 test, the clarified reading of condition (c)).
- **Factual baseline read:** the STUDY sections 1 to 4, 7, 9 to 12 in full; evidence file 2 in full (P2-S001 to P2-S144,
  P2-M01 to P2-M07, with every check verdict); evidence file 5, map rows of the 43 inherited items; the direction Revision 1,
  section 5 entries of those items.
- **Method.** The eight steps of the common AUDIT brief (Document 04, sections 5.1 to 5.4; Document 08, section 6), for every
  allocated item and every component and flow of STUDY section 4. Code re-read at the baseline with `git show HEAD:<path> | nl -ba`
  (lines named in each record). Every repository-wide `git grep -n -I` carried
  `':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'`.
  Tests read as documents only. Nothing in either clone was written, run or imported; no endpoint contacted.

## AS.2 Disposition of every allocated item
STATUS: IN PROGRESS

## AS.3 ISSUE and UNKNOWN records
STATUS: IN PROGRESS, continues after AS-04

Conventions: OP = `orders/order_placer.py`; OM = `orders/order_manager.py`; FEE = `orders/full_entry_engine.py`; EE =
`orders/entry_engine.py`; CO = `orders/order_protocol_co.py`; LIM = `orders/order_protocol_limit.py`; ZA =
`broker/zerodha_adapter.py` (A04's; signature, docstring and contract only); LD = `docs/locked_decisions.yaml`; M21 =
`docs/web_claude/01_module_instructions/module_21_order_placer.txt`; AUD05 = `docs/audit/audit_05jul2026.md`; IA26 =
`docs/audit/integrity_audit_2026.md`. Lines are at the baseline `970aabf` ("L123"). Every legacy intent source is HISTORICAL;
code is never an intent source for itself. "Latent" means that the case needs an input value, a configuration value or a switch
setting other than the committed ones (or a wiring other than `main.py`'s), or a server answer whose form is not established.
"Minor" is used only where the record shows that the case changes no admission decision, size, capital figure or stored status
at the committed values (A09 AUDIT section 1.6). KNOWN DEFECT: the A01 AUDIT section 1.6 rule, conditions (a) to (d), with the
A09 AUDIT's readings of (b) and (c).

##### AS-01 — Protocol selection: the strategy files' `order_protocol` (13 of 16 CO_PLUS_TGT) is validated but read by no placement code; every entry takes the OrderPlacer's unwired default LIMIT_TRIPLE; the sources conflict on which protocol was meant, and OP9's "determined by intent" has no intent branch

- **Area and flow:** strategy YAML `order_protocol` → schema validation (A02's) → [no reader] ; `main.py` L3061 to L3087 (no
  `default_order_protocol`) → OP L572, L617 (`self._default_protocol = "LIMIT_TRIPLE"`) → OP L960 to L961 (`order_protocol =
  self._default_protocol`) → `create_trade(order_protocol=...)` (OP L1006) and `self._engine.execute(order_protocol=...)` (OP L1354)
  → FEE L93 to L103 (routing) → LIM `execute` (the CO `execute` never reached).
- **Issue category:** Intended against actual; Consistency across components (configuration against execution); Flow and state.
- **Intended behaviour and source (HISTORICAL):** (1) Per-strategy selection with CO as default: LD P8_P13 L304 to L315
  ("order_protocol field per strategy YAML: 'CO_PLUS_TGT' default, 'LIMIT_TRIPLE' fallback when stock has CO blocked";
  affects "config/strategies/*.yaml (order_protocol field)"); CO L12 ("Per P8/P13: CO is the default protocol for intraday
  strategies"), OPC1 L26; FEE3 L15 to L16 ("Caller selects the protocol string per-call (allows per-strategy override)"); the
  thirteen strategy files that declare `order_protocol: "CO_PLUS_TGT"` and the three that declare LIMIT_TRIPLE (P2-S017), with the
  schema that validates the field as required (`strategies/schema.py` L57 to L60, L161 to L167; A02's). (2) LIMIT_TRIPLE as the
  default, per-strategy selection future: OP9 (OP L31 to L33: "order_protocol determined by intent: "INTRADAY" -> default_protocol
  (LIMIT_TRIPLE by default; overridable at construction). Future: per-strategy config via scanner_configs"); LIM L10 to L11 ("the
  P8/P13 fallback protocol used when Cover Orders are not available for a stock, or as the v2 default before CO is validated").
  (3) Legacy records that name the divergence: `docs/MASTER_PENDING_28-Jul-2026.txt` L462 to L468 (X6: the placer "sets
  order_protocol = self._default_protocol UNCONDITIONALLY, discarding the 13/16 strategies declaring CO_PLUS_TGT");
  `config/expected_managers.yaml` L198 to L204 (co_protocol "expected-dormant"); CO L86 and L112 (comments: "CO never used",
  "discarded at :949 (X6)"); AUD05 L632 to L639 ("ADJUDICATION — SETTLED: every live entry executes LIMIT_TRIPLE; the YAML
  `order_protocol` field is dead config"), L668 ("[HIGH] Config-vs-execution divergence on the protocol axis"), L696 ("Either
  delete `order_protocol` from YAMLs (single source: code) or wire it through place() behind a preflight check — the half-state
  is the risk"); IA26 L1253 to L1260 (re-measured: the default "decides every trade"; "the YAML `order_protocol` field ... remains
  dead config"). No project record (Decision Register, Open Issues Register) states Rama's intent on the protocol (search of
  `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/` for `order_protocol` and `LIMIT_TRIPLE`; only A02 T-09's and A04 OA-22's own
  texts mention it).
- **Actual code path:** FEE L56 to L70 (`default_protocol="LIMIT_TRIPLE"`), L93 to L103; OP L572, L617, L960 to L961, L1006,
  L1354; `main.py` L3040 to L3045 (no `default_protocol`), L3061 to L3087 (no `default_order_protocol`); `git grep -n
  order_protocol` over non-test `*.py` (with the four exclusions): no read of a strategy object's `order_protocol` in `orders/`,
  `signals/` or `main.py` (P2-S018, confirmed).
- **Actual behaviour and effective value:** FACT: the code-effective protocol of every entry on the committed wiring is
  "LIMIT_TRIPLE" (code default, no key; P2-S110); the strategy value has no effect (INTERPRETATION of P2-S018, confirmed by the
  search). FACT: OP L961 does not branch on intent, so OP9's "determined by intent" describes no code: a DELIVERY intent takes the
  same protocol (P2-S015, P2-S020). FACT: the trade row stores the default (OP L1006), not the strategy's declared value.
  Production-effective protocol: UNKNOWN / NOT ESTABLISHED (A10-U-06; the legacy counts 423/423, 478/478 and 805/805 are legacy
  statements, HISTORICAL, not runtime evidence here). Consequences recorded at the interface: the CO protocol's entry, its CO
  cancel variety (AS-09), the CO product/variety row (AS-06) and the smart-target registration gated on CO_PLUS_TGT (OP L2204 to
  L2208; A04 RL-04's A10 side; A11's) are not reached under this wiring.
- **Evidence:** P2-S011 to P2-S021, P2-S110, P2-S123; P1-S055; the code and source lines above.
- **Result and classification:** ISSUE. FACT (the wiring and the absent reader); HISTORICAL (the sources); INTERPRETATION (no
  effect of the strategy field). Basis: the sources conflict — group (1) intends per-strategy selection with CO as default; group
  (2) intends LIMIT_TRIPLE as the default with per-strategy selection deferred — and no later-dated source names and replaces the
  other in a way that settles it (the 05-Jul and integrity audits are findings records that call the half-state the risk and leave
  the choice open); the code resolves the conflict one way (group (2)), while the schema keeps validating a required field that
  no placement code reads. Part (ii): OP9's "determined by intent" against an assignment with no intent test (documentation
  against code). KNOWN DEFECT considered and not given: (a) fails — no mechanism reads the strategy's protocol (an absence, not a
  failing mechanism).
- **Severity or impact where established:** none stated: every entry is placed and protected by the LIMIT protocol's path, which
  is the path the code exercises; the size of any difference against a CO entry is not established (CO broker behaviour,
  A10-U-11).
- **Owner:** A10 (the selection, OP L961, and the absent reader); A02 (the field's definition, A02 T-14 unchanged); A07 (the
  field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the adapter, OA-22 unchanged); A11 (the smart-target
  registration, RL-04's A10 side).
- **Cross-reference:** A10-AP-03; A10-U-06 (AS-14 point 1); A04 OA-22 (CO activation part), A04 RL-04 (consequence), A04 PR-09
  (AS-06); A02 T-14, A07 XS-19 (cited, not allocated here).
- **Rama:** OPEN FOR RAMA for the treatment (which protocol was intended for the strategies and whether the field was meant to
  be read); not needed to classify (the conflict is recorded). Draft question AS.8 Q1.

##### AS-02 — Exceptions that are not `BrokerError` subclasses (an unknown protocol's `ValueError`, the limiter's `RateLimitAbortedError`, a raising kill-switch check or margin-cache call) leave `place()` with no failure handling: trade status unchanged (PENDING), the placer's release not run, no cancel, no alert from `place()`

- **Area and flow:** the submission loop, OP L1319 to L1475: the kill-switch check before the `try` (L1335), the engine call
  (L1345 to L1356), the four handlers (L1358, L1403, L1433, L1466), the `invalidate_margin_cache` call inside handler 1 (L1374 to
  L1375); no enclosing `try` around the loop; the caller (A06) at the interface.
- **Issue category:** Failure handling; Intended against actual; Flow and state.
- **Intended behaviour and source (HISTORICAL):** (1) LD OP-LM2 L648 to L667 (locked 2026-04-16): "Every path in
  OrderPlacer.place() that cannot complete order placement MUST call fund_manager.release(reservation_id, reason) before
  returning or raising"; rationale: "Any missed release leaks margin from the capital model permanently (within the session).
  There is no background process to reclaim leaked reservations"; its "Covers" list names BrokerError, soft failure and the
  OP-LM1 abort. (2) OP7 (OP L28 to L29): "On entry placement failure: set trade=FAILED, release reservation, cancel any partially
  placed orders best-effort". (3) The H-10 comment, OP L1477 to L1491: an exception that is "not a BrokerError" means
  "_handle_placement_failure never runs -> the trade stays PENDING and the fund-manager reservation is leaked for the session"; it
  routes its own case (a `None` result) through the handler so that "No AttributeError path remains". (4) FEE2 (FEE L12 to L14):
  "Unknown protocol → ValueError at execute() time" (the raise itself is intended). (5) `RateLimitAbortedError`'s docstring
  (`core/exceptions.py` L284 to L298): an abort "because the shutdown event was set", "INFO (not WARN/ERROR): shutdown is an
  expected operation, not a failure"; it states nothing about a placement in progress. No source intends a non-`BrokerError`
  exit from `place()` to skip the placer's cleanup.
- **Actual code path:** OP L1319 to L1475 (handlers catch `OrderRejectedError`, `BrokerRateLimit429Error`, `BrokerTimeoutError`,
  `BrokerError` only; every one a `BrokerError` subclass, `core/exceptions.py` L158 to L281); `RateLimitAbortedError` subclasses
  `TradingSystemError`, not `BrokerError` (L284); FEE L99 to L103 (the `ValueError`); ZA docstring L539 to L545 lists `ValueError`
  among the raises (A04's).
- **Actual behaviour and effective value:** FACT: any non-`BrokerError` exception raised in the loop — from the engine, a
  protocol, the adapter, the pre-`try` kill-switch call or the margin-cache call — propagates out of `place()` with no handler, so
  `_handle_placement_failure` does not run: the trade keeps PENDING (or PENDING_FILL if the L1065 write failed), the placer's
  release is not called, nothing is cancelled and `place()` sends no alert (P2-S054, P2-M04, P2-M07). FACT (interface; A06's):
  the caller's outer handler marks the signal PLACEMENT_FAILED and releases a reservation when its local id is set (A04 CS-05;
  P1-S013 to P1-S015); the trade row is not changed by the caller. INTERPRETATION: on the committed wiring the unknown-protocol
  `ValueError` cannot arise (the default is a valid name; latent); the limiter abort can arise only if a shutdown overlaps a
  placement waiting for an `order` token, whose sequencing is A01's (A01 C14) and A06's (PQ-02); whether the kill-switch check or
  the cache call can raise, or the adapter can raise a non-`BrokerError` after submission, is UNKNOWN / NOT ESTABLISHED
  (A10-U-09). `place()` contains no shutdown check of its own (P1-S049 list; A06 PQ-02's A10 side).
- **Evidence:** P2-S054, P2-S124, P2-M04, P2-M07; P2-S067 (route table row "Non-BrokerError"); the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION (reachability). Basis: OP-LM2's "every path" and the
  H-10 comment intend that no exit from `place()` skips the cleanup; the handler set covers `BrokerError` subclasses only.
  KNOWN DEFECT considered and not given: (a) holds (the loop's handlers and `_handle_placement_failure` are the mechanism for
  placement failures); (b) holds (by Python's `except` semantics no clause on the path matches a non-`BrokerError`, so the cleanup
  is skipped for certain whenever such an exception is raised); (c) not established: the case OP-LM2 says it handles ("every
  path") can arise under the documented set-up only through the limiter abort in a shutdown (sequencing A01's and A06's, not
  established) or through calls whose raising is not established; the unknown-protocol case needs a non-committed constructor
  value; (d) holds (OP-LM2, OP7 and the H-10 comment are contradicted; no source intends the skip) — consistent with A04 CS-05's
  own test (its (c) not shown).
- **Severity or impact where established:** not established: the reservation may still be released by the caller (A06); the
  trade row stays PENDING with no orders row, matched by the orphaned-PENDING query whose readers are detect-only or unwired
  (P5-S051; A12's).
- **Owner:** A10 (the handler set); A06 (the caller's release, PQ-02 and EV-05 unchanged); A01 (shutdown sequencing, A01 C14
  unchanged); A04 (the adapter's raises, CS-05 and OA-18 unchanged); A13 (the kill-switch call).
- **Cross-reference:** A10-AP-13; A10-U-09 (AS-14 point 4); A04 CS-05, A06 PQ-02 (A10 side here); AS-08 (the handler); A10-AP-02
  (part AE: reservation ownership).
- **Rama:** not needed to classify.

##### AS-03 — The submission loop's own texts: three in-code comments still claim protocol-side cancels that neither protocol performs; OP-BL19a and the configuration comment call the loop "429-only" while FIX-072 adds a 16388 retry on the same budget; OP-BL19c's "optional hard_kill" (with MATCH parts: the 16388 retry added by a source that names the loop; the shared budget named and accepted by H-10)

- **Area and flow:** OP L1307 to L1319 (the loop and its comment), L1320 to L1334 (A-3 comment), L1358 to L1432 (handlers 1
  and 2), L1466 to L1475 (handler 4 and its comment), L1477 to L1501 (H-10); the module docstring OP-BL19a to OP-BL19d (OP L88 to
  L113); `config/broker_limits.yaml` L38.
- **Issue category:** Intended against actual (documentation against code); Consistency across components.
- **Intended behaviour and source (HISTORICAL):** OPL3 (LIM L32 to L33): "execute() failure: raise immediately; no cleanup needed
  (nothing else placed)"; the protocols' class docstrings (CO L73 to L75 FIX-016; LIM L148 to L150): `execute` places the entry
  only; OP-BL19d's note (OP L106 to L113, "[EXAMPLE SUPERSEDED 2026-07-22, doc-only]"): the "LimitTriple cancels ENTRY on SL fail"
  example "predates OP-NS1"; "The duplicate-safety CLAIM still holds — a 429 raises pre-placement". OP-BL19a (OP L89 to L93,
  locked 2026-04-19): the loop is "scoped ONLY to BrokerRateLimit429Error"; `config/broker_limits.yaml` L38: "OrderPlacer retry
  cap for 429-only failures". FIX-072 (OP L1314 to L1315): "Also retry once on 16388 (insufficient margin)". H-10 (OP L1477 to
  L1491): the 16388 branch is "borrowing an iteration of the SHARED 429 attempt budget"; a first 16388 on the final attempt is
  failed "without the (best-effort) fresh-margin retry", which "is safe". OP-BL19c (OP L98 to L101): on exhaustion "FAILED +
  release + optional hard_kill -- identical to any other BrokerError"; OP-BL8e (OP L77 to L81, same date): "hard_kill ONLY fires
  when DB persist fails AFTER broker accepted orders". M21 OP8 (L90 to L98): "Place is NOT auto-retried (audit explicit:
  place_order is non-idempotent)".
- **Actual code path:** OP L1307 to L1313, L1327 to L1329, L1467 to L1471 (the three comments); L1316 to L1319 (one budget,
  `range(max_placer_retries + 1)`); L1361 to L1377 (16388 retry: `continue`); L1403 to L1432 (429 retry, no sleep); L1404 to
  L1419, L1466 to L1475 (no `hard_kill` on any loop route; the only `hard_kill` is L1545); CO L91 to L165 and LIM L171 to L248
  (one `place_order` each, no cancel).
- **Actual behaviour and effective value:** FACT: neither protocol `execute` cancels anything (each places one order), so the
  comments at L1307 to L1309 ("the protocol has already cancelled any legs it placed"), L1327 to L1329 ("BL-19 already cancelled the
  prior attempt's legs") and L1467 to L1471 ("The protocol's own cleanup already cancelled any in-flight legs") describe no code
  (P2-S055, P2-M03). FACT: the loop also re-executes once on a 16388 rejection; 16388 and 429 retries share one budget of
  `max_placer_retries + 1` executions (committed 3, so up to 4), and a first 16388 on the last iteration ends the loop with no
  result, which H-10 routes to FAILED (P2-S056). FACT: no loop route calls `hard_kill` (P2-M02 (b)). Duplicate-safety of the
  retries rests on the premise that a 429 or a 16388 answer means no broker order was created (P2-S102); that premise is broker
  behaviour, UNKNOWN / NOT ESTABLISHED (A10-U-08).
- **Evidence:** P2-S055, P2-S056, P2-S101, P2-S102, P2-S125, P2-M02, P2-M03; the lines above.
- **Result and classification:** ISSUE (minor), with MATCH parts. FACT; HISTORICAL. ISSUE parts: (i) the three cancel comments
  against OPL3, the protocols' FIX-016 / OP-NS1 texts and OP-BL19d's own superseded note (documentation against code; the note of
  2026-07-22 updated the docstring but not the comments); (ii) OP-BL19a's "ONLY" and the configuration comment's "429-only" against
  the code's 16388 retry (not updated after FIX-072); (iii) OP-BL19c's "optional hard_kill" against OP-BL8e of the same date, which
  the code follows (same-date conflict resolved one way). MATCH parts: the 16388 retry itself (FIX-072's comment names the loop,
  "Also retry once", so the later source extends OP-BL19a: MATCH with a recorded conflict); the shared budget and its starved
  case (H-10 names FIX-072's case and accepts failing without the retry: MATCH with a recorded conflict); the 429 retry without a
  sleep (OP-BL19b; AS-22); the retry policy against M21 OP8 ("NOT auto-retried"), which OP-BL19d's duplicate-safety rationale and
  H-10's "16388 == order REJECTED ... NO open position" address (later sources; MATCH with a recorded conflict, the premise
  UNKNOWN, A10-U-08). Basis of "minor": the texts change no admission decision, size, capital figure or stored status — the code
  places one order per execution and the routes' outcomes are those of the code (P2-S067 table). The comparison of OP-LM2 with
  the timeout route (P2-M02 (c)) is A10-AP-24's subject (part AX); it is not counted here. KNOWN DEFECT not considered (wording
  and design texts; no failing mechanism).
- **Severity or impact where established:** minor, basis above.
- **Owner:** A10.
- **Cross-reference:** A10-AP-14; A10-U-08 (AS-14 point 2); AS-22 (the 429 loop), AS-13 (the 16388 branch); A04 OA-07 (who repeats;
  AS-22).
- **Rama:** not needed.

##### AS-04 — The EntryEngine soft-failure contract (EE2, EE3, OPC4, OP-BL8f, `rejection_reason`) against code in which no `execute` returns `success=False`; the soft-failure branch in `place()` is unreachable (with a MATCH part: FIX-016 replaces the CO soft-failure path)

- **Area and flow:** `EntryResult` (EE L37 to L71), the abstract and concrete `execute` (EE L85 to L119; FEE L72 to L119; CO
  L91 to L165; LIM L171 to L248); the soft-failure branch in `place()` (OP L1503 to L1521).
- **Issue category:** Intended against actual (documentation against code); Flow and state (unreachable branch).
- **Intended behaviour and source (HISTORICAL):** EE3 (EE L16 to L18): "Returns EntryResult(success=False) only for soft
  rejections (e.g. invalid params that don't warrant an exception)"; EE L55: `rejection_reason` "Non-empty string on soft
  failure"; EE2 (L12 to L15) and the attribute text L48 to L49: "tgt is empty if TGT was not placed"; OPC4 (CO L30 to L35): "If TGT
  fails after CO ... return success=False surfacing the CO broker_order_id"; OP-BL8f (OP L82 to L86) and the branch comment (OP
  L1504 to L1506): the soft failure "CoPlusTgt: CO live, TGT dead"; LD OP-LM3 L687 to L688 ("CO_PLUS_TGT TGT: soft success"). Later
  source: FIX-016 (CO L73 to L75, L106 to L110: "Phase 1: execute() places CO entry only ... TGT is NOT placed here"); the test
  docstring `tests/unit/test_order_placer.py` L2809 to L2815 (a stated expectation, read as a document): "Pre-FIX-016: TGT failure
  during execute() → cancel CO (OP-BL8f). Post-FIX-016: execute() places CO only, always succeeds or raises".
- **Actual code path:** the only `EntryResult` constructions are CO L156 and LIM L239, both `success=True` with no
  `rejection_reason` (P2-S008, P2-S010); `__post_init__` refuses `success=True` without an entry broker id or protocol (EE L67
  to L71); OP L1503 to L1521 (the branch; `symbol` not passed to the handler).
- **Actual behaviour and effective value:** FACT: every non-raising path of both protocols returns success; nothing validates
  parameters softly (P2-S044); INTERPRETATION: the branch at OP L1503 is unreachable with the baseline protocols (P2-S057).
- **Evidence:** P2-S002 to P2-S010, P2-S031, P2-S057, P2-S126; the lines above.
- **Result and classification:** ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION (reachability). MATCH part:
  the absence of a CO soft failure is what FIX-016 and the test docstring, the later sources, state (they name OP-BL8f and replace
  it). ISSUE part: EE3, the `rejection_reason` text, OPC4 in the CO module docstring, OP-BL8f and the branch comment still describe
  the replaced contract, and the unreachable branch is kept (documentation against code). Basis of "minor": no admission decision,
  size, capital figure or stored status changes — the branch never runs. KNOWN DEFECT not considered (no failing mechanism).
- **Severity or impact where established:** minor, basis above.
- **Owner:** A10.
- **Cross-reference:** A10-AP-15; AS-08 (the soft route's omitted symbol, part (v)); AS-16 (`__post_init__`, MATCH).
- **Rama:** not needed.


## AS.4 MATCH records
STATUS: IN PROGRESS

## AS.5 Handoffs to other topics
STATUS: IN PROGRESS

## AS.6 Totals
STATUS: IN PROGRESS

## AS.7 Could not establish
STATUS: IN PROGRESS

## AS.8 Draft questions about intent for Rama
STATUS: IN PROGRESS

## AS.9 Intent sources cited
STATUS: IN PROGRESS
