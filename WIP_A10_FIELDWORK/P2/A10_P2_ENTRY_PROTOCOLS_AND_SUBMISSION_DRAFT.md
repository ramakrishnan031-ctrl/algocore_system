# A10 PART P2 — ENTRY PROTOCOLS, ENGINES AND BROKER SUBMISSION (WRITER DRAFT)

Prepared by: A10 P2 writer helper (Claude Opus 5.5), 09-Dec-2026 (IST). Working draft for the lead; not a project record.
Baseline: trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read-only, static reading only;
nothing run, imported or tested; no endpoint contacted). Project records: algocore_system main ac94171.
Labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
No ISSUE / MATCH classification in this STUDY draft; points for the AUDIT are listed in section 11.
File references are repository-relative, at the baseline commit.

## 1. EntryResult and EntryEngine (orders/entry_engine.py)
STATUS: DONE

P2-S001 FACT. orders/entry_engine.py is 119 lines; it imports only the standard library (abc, dataclasses) and nothing
from the codebase (entry_engine.py:27-30; module docstring EE1/EE5 at :11, :21).

P2-S002 FACT. EntryResult is a mutable @dataclass (not frozen) with nine fields: success: bool (no default);
entry_broker_order_id, sl_broker_order_id, tgt_broker_order_id, entry_internal_id, sl_internal_id, tgt_internal_id,
order_protocol, rejection_reason, all str defaulting to "" (entry_engine.py:37-65).

P2-S003 FACT. EntryResult.__post_init__ raises ValueError when success is True and entry_broker_order_id is empty, and
raises ValueError when success is True and order_protocol is empty (entry_engine.py:67-71). It performs no check when
success is False, no check that order_protocol is one of "CO_PLUS_TGT" / "LIMIT_TRIPLE", and no check of
entry_internal_id (absent checks; entry_engine.py:67-71).

P2-S004 FACT. The docstring states the intended contract: success means "all required orders were placed";
sl_broker_order_id is "" for CO_PLUS_TGT; tgt is "" if no target was placed; entry_internal_id is the internal ord_ ID
"used by order_monitor for fill tracking"; rejection_reason is "Non-empty string on soft failure"
(entry_engine.py:39-56). Intent source (docstring), not proof of behaviour.

P2-S005 FACT. EntryEngine is an ABC with one @abstractmethod, execute, keyword-only, with parameters symbol, side
("BUY" | "SELL"), qty, entry_price, sl_price, tgt_price, intent, trade_id, tag="" and return type EntryResult
(entry_engine.py:78-98). The body is "..." (entry_engine.py:119).

P2-S006 FACT. The abstract signature does not include order_protocol or entry_order_type; the concrete
FullEntryEngine.execute adds order_protocol="" and entry_order_type="LIMIT" (full_entry_engine.py:84-85), and both
protocol classes add entry_order_type="LIMIT" (order_protocol_co.py:103; order_protocol_limit.py:183).

P2-S007 FACT. The module docstring states EE3: "execute(**kwargs) raises on hard failures (BrokerError subclass).
Returns EntryResult(success=False) only for soft rejections" (entry_engine.py:16-18); the execute docstring lists
"Raises: BrokerError subclass on hard broker failure" (entry_engine.py:116-117). Intent source.

P2-S008 FACT. Neither concrete protocol execute (order_protocol_co.py:91-165; order_protocol_limit.py:171-248) nor
FullEntryEngine.execute (full_entry_engine.py:72-119) contains a statement that returns EntryResult(success=False); on
every non-raising path they return EntryResult(success=True, ...) (order_protocol_co.py:156-165;
order_protocol_limit.py:239-248). A search of the A10 scope files for "success=False" is recorded in section 5 for the
caller's handling (P2-S0xx cross-reference at section 5).

P2-S009 FACT. The docstring EE2 states "tgt is empty if TGT was not placed" and the module-level wording of OPC4 in
order_protocol_co.py describes a "success=False surfacing the CO broker_order_id" path when the target fails after the
CO (order_protocol_co.py:30-35). The CO execute at the baseline does not place a target at all (FIX-016 Phase 1 only;
order_protocol_co.py:106-109, 155-165), so the OPC4 target-failure branch has no code in execute. HISTORICAL /
intent text against current code; recorded for the AUDIT (section 11).

P2-S010 FACT. EntryResult.rejection_reason is never set by any EntryResult construction in orders/entry_engine.py,
orders/full_entry_engine.py, orders/order_protocol_co.py or orders/order_protocol_limit.py (the only constructions are
order_protocol_co.py:156 and order_protocol_limit.py:239, neither passes rejection_reason). Reader side: see section 5.

## 2. Protocol selection (orders/full_entry_engine.py)
STATUS: DONE

P2-S011 FACT. FullEntryEngine.__init__ takes co_protocol, limit_protocol, logger, default_protocol: str = "LIMIT_TRIPLE"
and cnc_gtt_placer: Optional[CncGttPlacer] = None, and stores them as self._co, self._limit, self._log,
self._default_protocol, self._cnc_gtt (full_entry_engine.py:56-70). No validation of default_protocol is done at
construction (absent check; full_entry_engine.py:64-70).

P2-S012 FACT. The single production construction is main.py:3040-3045: FullEntryEngine(co_protocol=co_protocol,
limit_protocol=limit_protocol, logger=..., cnc_gtt_placer=cnc_gtt_placer). default_protocol is not passed, so the code
default "LIMIT_TRIPLE" (full_entry_engine.py:61) is the engine's effective default in this wiring (A01's file; call site
only). Production-effective value: UNKNOWN / NOT ESTABLISHED beyond the committed wiring.

P2-S013 FACT. FullEntryEngine.execute (full_entry_engine.py:72-119) computes protocol = order_protocol or
self._default_protocol (:93). "CO_PLUS_TGT" selects self._co (:95-96); "LIMIT_TRIPLE" selects self._limit (:97-98);
any other value raises ValueError("Unknown order_protocol ...; expected 'CO_PLUS_TGT' or 'LIMIT_TRIPLE'") (:99-103).
The comparison is exact and case-sensitive (no .upper()/.strip()) (:95, :97).

P2-S014 FACT. After selection, execute logs "full_entry_engine.execute" at INFO with trade_id, symbol, side, qty,
entry_price, sl_price, tgt_price, protocol (:105-113), then returns selected.execute(symbol, side, qty, entry_price,
sl_price, tgt_price, intent, trade_id, tag, entry_order_type) unchanged (:114-119). order_protocol is not forwarded to
the protocol (each protocol hard-codes its own EntryResult.order_protocol; P2-S024, P2-S037). execute contains no
try/except: every exception raised by the selected protocol propagates to the caller (absent handler; :72-119).

P2-S015 FACT. execute does not read intent to choose a protocol and does not consult self._cnc_gtt; the DELIVERY / CNC
GTT gate exists only in place_deferred_exits (full_entry_engine.py:151) (A11 pointer, section 12). An entry with
intent "DELIVERY" therefore goes through the same protocol selection as "INTRADAY" (:93-103, :114-119).

P2-S016 FACT. The only caller of FullEntryEngine.execute in non-test code is OrderPlacer.place() via
self._engine.execute(...) (order_placer.py:1350 call; arguments recorded in section 5). OrderPlacer passes
order_protocol=order_protocol where order_protocol = self._default_protocol (order_placer.py:961, :1354), and
self._default_protocol is set from the constructor parameter default_order_protocol: str = "LIMIT_TRIPLE"
(order_placer.py:572, :617). main.py:3061-3087 constructs OrderPlacer without default_order_protocol, so the code
default "LIMIT_TRIPLE" applies (A01 call site only; P1 owns the pre-choice part of place()).

P2-S017 FACT. The strategy attribute order_protocol is declared in strategies/schema.py:60 and validated to be
"CO_PLUS_TGT" or "LIMIT_TRIPLE" (strategies/schema.py:161-167). Committed strategy files declare it: 13 files
"CO_PLUS_TGT" (first_pullback_long/short, gap_fade_long/short, gap_go_long/short, open_high_breakdown_short,
open_low_breakout_long, pb01_breakout_retest, range_breakout_long/short, vwap_bounce_long, vwap_rejection_short) and 3
files "LIMIT_TRIPLE" (positional_momentum_long, positional_sector_rotation, positional_swing_long)
(config/strategies/*.yaml, line 11/12; pb01_breakout_retest.yaml:31).

P2-S018 FACT. git grep of "order_protocol" in non-test *.py files (with the security exclusions) finds no read of a
strategy object's order_protocol attribute in orders/, signals/ or main.py. The readers found are: the schema
validator (strategies/schema.py:161-167); the ops dashboard config reader (ops_dashboard/backend/readers/config_reader.py:79,
display only); trade-row column reads (core/state_store.py:1048-1069, 1212-1237; orders/eod_squareoff.py:809, 1157;
orders/structure_exit_manager.py:245; orders/order_placer.py:830); and the OrderPlacer default (order_placer.py:961).
INTERPRETATION: at the baseline, the strategy-file order_protocol value has no effect on protocol selection; every
place() call passes the OrderPlacer default ("LIMIT_TRIPLE" in the committed wiring) to the engine.

P2-S019 FACT. Consequence of P2-S013 and P2-S016 for the direction question 6: when the strategy omits order_protocol
the strategy schema decides (A02 owner of the definition; strategies/schema.py:57-60 declares it under
"# --- Direction & Product (required) ---" with no default, so INTERPRETATION: an omitted field fails schema
validation at load); when it gives an unsupported value the validator raises ValueError at load
(strategies/schema.py:26, :161-167); all 16 committed strategy files declare it (P2-S017); in neither case does the A10
path read the strategy value. Inside A10 the only "unsupported value" path is the engine's ValueError at
full_entry_engine.py:99-103, reachable only if OrderPlacer is constructed with a default_order_protocol other than the
two names (or an empty string together with an engine default other than the two names). How place() handles that
ValueError: section 5.

P2-S020 FACT. The OrderPlacer module docstring states "OP9 -- order_protocol determined by intent: "INTRADAY" ->
default_protocol (LIMIT_TRIPLE by default; overridable at construction). Future: per-strategy config via
scanner_configs" (order_placer.py:31-33); the code comment at order_placer.py:960 is "# OP9: choose protocol". The
code does not branch on intent at :961. Intent source vs code fact; for the AUDIT.

P2-S021 HISTORICAL. Legacy intent sources state a per-strategy protocol with CO as default: docs/locked_decisions.yaml
P8_P13 (:302-316: "order_protocol field per strategy YAML: 'CO_PLUS_TGT' default, 'LIMIT_TRIPLE' fallback when stock
has CO blocked"); order_protocol_co.py:12 ("CO is the default protocol for intraday strategies"); the FullEntryEngine
docstring FEE3 ("Caller selects the protocol string per-call (allows per-strategy override)", full_entry_engine.py:15-16).
docs/MASTER_PENDING_28-Jul-2026.txt:462-468 (item X6) records that order_placer "sets order_protocol =
self._default_protocol UNCONDITIONALLY, discarding the 13/16 strategies declaring CO_PLUS_TGT" and "423/423 orders were
LIMIT_TRIPLE"; config/expected_managers.yaml:199-204 marks co_protocol "expected-dormant" ("CO never used - 805/805
variety=regular; 12/15 YAMLs declare it, :949 discards (X6)"); orders/order_reconciler.py:2287-2289 repeats it. These
cite line :949 for the assignment now at order_placer.py:961 (line drift). The order counts are legacy statements;
their runtime basis is UNKNOWN / NOT ESTABLISHED in this study.

P2-S022 FACT. place_deferred_exits (full_entry_engine.py:121-211) and place_deferred_tgt_only (:213-236) are not
studied here (A11, Rama Q1 (b)); pointers in section 12.

## 3. CO entry (orders/order_protocol_co.py)
STATUS: IN PROGRESS

## 4. LIMIT entry (orders/order_protocol_limit.py)
STATUS: IN PROGRESS

## 5. OrderPlacer.place() from submission on (orders/order_placer.py L1345-1763)
STATUS: IN PROGRESS

## 6. Placement failure and cancels (orders/order_placer.py L4391-4635)
STATUS: IN PROGRESS

## 7. OrderManager writes (orders/order_manager.py)
STATUS: IN PROGRESS

## 8. Adapter contract and duplicate submission
STATUS: IN PROGRESS

## 9. Configuration keys read in scope
STATUS: IN PROGRESS

## 10. Inherited items in scope
STATUS: IN PROGRESS

## 11. UNKNOWNs and points for the AUDIT (no ISSUE / MATCH)
STATUS: IN PROGRESS

## 12. Boundary pointers met (A04, A09, A11, A12, A13)
STATUS: IN PROGRESS
