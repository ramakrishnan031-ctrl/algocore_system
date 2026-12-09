# A10 evidence: entry protocols, engines and broker submission (part P2)

**Status:** DRAFT — evidence for the A10 STUDY (Document 04, section 4; Document 07, section 5; D-25); checked by the assembly checker and independently by Claude, 09-Dec-2026; reviewed with the STUDY by ChatGPT at step 5 (Document 04, section 4, step 5): the first version, Revision 1 and Revision 2 not passed (M-01 to M-07), Revision 3 submitted for re-review on 2026-12-09; not approved by Rama
**Date:** 2026-12-09
**Revision history:** First version, 2026-12-09: assembled from part P2 of the A10 fieldwork (D-48 helper-pair method; assembly under D-49). The part was written by one read-only helper and checked statement by statement against the baseline by a second read-only helper; where the check corrects or adds, the check governs (D-49 assembly rule 1). 144 draft statements are carried with their original IDs and labels, in part order, each followed by the check's verdict and note: 140 as written; 4 in corrected form, marked "(corrected at check: <check reference>)", with the draft wording kept below as "Draft wording:" (P2-S016, P2-S082, P2-S093, P2-S108). 7 items that the check found missing are carried as statements under their own IDs in the section they belong to, marked "(added at check)" (P2-M01, P2-M02, P2-M03, P2-M04, P2-M05, P2-M06, P2-M07). Total: 151 statements. Nothing dropped, merged or renumbered. Revision 2, 09-Dec-2026 16:29 (IST), after ChatGPT's step-5 re-review of 09-Dec-2026 (not passed; M-05, M-06): Status line only (M-05); nothing else changed. Revision 3, 09-Dec-2026 16:36 (IST), after ChatGPT's step-5 re-review of Revision 2, 09-Dec-2026 (not passed; M-07): Status line only; nothing else changed.
**Purpose and scope:** Part P2 of the A10 STUDY fieldwork: `EntryResult` and `EntryEngine` (orders/entry_engine.py); protocol selection in `FullEntryEngine` (orders/full_entry_engine.py); the CO and LIMIT entry execution (`CoPlusTgtProtocol.execute`, `LimitTripleProtocol.execute`, with `_circuit_limits` only as far as the entry uses it); `place()` from submission on (OP:1345-1763); `_handle_placement_failure` and the entry-side cancels; `_persist_entry_orders` and the OrderManager writes (`create_trade`, `insert_orders_atomic`, `insert_order`, `update_trade_status`, `link_signal_trade`); each entry `place_order` call into the A04 adapter as a call and its return/exception contract; duplicate submission; configuration keys read; the A10 side of the inherited items in P2 scope; UNKNOWNs and points for the AUDIT; boundary pointers. `place_exits`, `place_tgt_only` and `place_deferred_exits` / `_tgt_only` are not studied (A11 pointers in evidence file 4). Direction questions 6-8, 11, 14-16, 19, 21-22.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read on 09-Dec-2026 from the local read-only clone with Read, grep, `git grep` and sed; every repository-wide search excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json`, none of which was opened. Nothing in the clone was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted. Project records: algocore_system `main` at `ac941714a5b32bc8b991731e3c9097c69e6ce814` (written `ac94171`), read only.
**Related documents:** the A10 STUDY (`A10_STUDY_2026-12-09.md`); the Decision Register, D-21 (baseline), D-25 (topic document names), D-28 (topic folder names), D-44 P4 (A09/A10 boundary), D-48 (A10 opening decisions: the inherited handoff list, boundaries B1 and B2, the working method) and D-49 (Q1 (b), the post-fill carve-out, the eleven inherited exit-code items, the STUDY assembly method); the Master System Investigation Index, entries A10, A11 and A12; the Topic Completion Register, entry A10; Documents 04, 06 (section 4.2), 07 and 08; the approved A01 to A09 RECONCILED TOPIC RECORDS and AUDITs (cited by ID); the other A10 evidence files (listed in the STUDY, section 13).

## 0. Conventions

- **Legacy baseline:** `trading-system-prod-snapshot` at commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (local read-only
  clone). DEAD / REFERENCE ONLY: static reading only; nothing run, imported, tested or installed.
- **Governing:** Decision Register D-48 (handoff list, B1, B2, working method) and D-49 (Q1 (b), the post-fill
  carve-out of plan section 3a, the eleven items of plan section 3b, the assembly method); D-44 P4; Master System
  Investigation Index entries A10, A11 and A12; the A10 investigation direction, Revision 1; the A10 STUDY part plan,
  Revision 2 (sections 3, 3a and 3b); the approved A01 to A09 RECONCILED TOPIC RECORDS; Document 08 (method).
- **Scope of this file:** part P2 as above (plan section 4, P2).
- **Boundaries:** A10 = the entry order up to the accepted, working or filled entry order and its handoff. All protective
  stop-loss and target placement, including the first protective orders after an entry fill, is A11's (Q1 (b)); A10
  records the handoff point only, plus the caller-side facts at the seven clamp_exit_into_band / fill-time calc_tgt_price
  calls (plan section 3a). B1: broker/order_monitor.py and its mechanics are A04's; A10 records the entry-side consequences
  of cancelling an unfilled entry. B2: exit work in orders/order_placer.py is A11's, square-off and reconciliation A12's
  (pointers only). A09 owns prices, sizing, risk and capital formulas; A04 the adapter; A03 the database; A01 main.py; A06
  signals/signal_processor.py; A02 configuration definitions (call sites, keys read and code defaults only).
- **Labels:** FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION.
  Line references are file:line at the baseline. Committed value, code-effective value and production-effective value are
  kept apart; production-effective values and runtime behaviour without surviving evidence are UNKNOWN / NOT ESTABLISHED
  (Document 06, section 4.2). Comments, docstrings and names are intent sources, not proof of behaviour.
- **Abbreviations:** file references are repository-relative at the baseline (for example `order_placer.py:1345`; `:1345` = the file named last).
- **No classification:** statements describe facts; points for the AUDIT are listed separately and carry no ISSUE / MATCH /
  KNOWN DEFECT classification.
- **How the check is shown:** every draft statement is followed by a line "Check (<part> CHECK <section>): <verdict> — <note>"
  copied from the checker's verdict table. A corrected statement shows the corrected text, the marker "(corrected at check:
  <reference>)", the verdict line and "Draft wording:" with the writer's text (for tables and lists, only the changed lines).
  An item the check found missing carries its check ID (Pn-Mnn) and "(added at check: ...)".
- **Security:** no credential value, account identifier, personal name other than Rama's, IP address, e-mail address, key
  fingerprint or absolute legacy machine path is written; credential variables by name only (D-07).
- **Working sources (not kept, D-17):** `A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md` (SHA-256 `2235e22cf66f2df7b0825262580738f923b396868ee0130e331f95be03c8d6ff`) and its check `A10_P2_CHECK.md` (SHA-256 `b2e4826dcc17abec5171496fb6457e5a01236f4f4db26a25aa800221d9ea14ba`)

## 1. EntryResult and EntryEngine (orders/entry_engine.py)

P2-S001 FACT. orders/entry_engine.py is 119 lines; it imports only the standard library (abc, dataclasses) and nothing
from the codebase (entry_engine.py:27-30; module docstring EE1/EE5 at :11, :21).
Check (P2 CHECK A): CONFIRMED — entry_engine.py 119 lines; imports :27-30 are stdlib only (__future__, abc, dataclasses).

P2-S002 FACT. EntryResult is a mutable @dataclass (not frozen) with nine fields: success: bool (no default);
entry_broker_order_id, sl_broker_order_id, tgt_broker_order_id, entry_internal_id, sl_internal_id, tgt_internal_id,
order_protocol, rejection_reason, all str defaulting to "" (entry_engine.py:37-65).
Check (P2 CHECK A): CONFIRMED — :37-65.

P2-S003 FACT. EntryResult.__post_init__ raises ValueError when success is True and entry_broker_order_id is empty, and
raises ValueError when success is True and order_protocol is empty (entry_engine.py:67-71). It performs no check when
success is False, no check that order_protocol is one of "CO_PLUS_TGT" / "LIMIT_TRIPLE", and no check of
entry_internal_id (absent checks; entry_engine.py:67-71).
Check (P2 CHECK A): CONFIRMED — :67-71; the absent checks are as stated.

P2-S004 FACT. The docstring states the intended contract: success means "all required orders were placed";
sl_broker_order_id is "" for CO_PLUS_TGT; tgt is "" if no target was placed; entry_internal_id is the internal ord_ ID
"used by order_monitor for fill tracking"; rejection_reason is "Non-empty string on soft failure"
(entry_engine.py:39-56). Intent source (docstring), not proof of behaviour.
Check (P2 CHECK A): CONFIRMED — :39-56; intent source.

P2-S005 FACT. EntryEngine is an ABC with one @abstractmethod, execute, keyword-only, with parameters symbol, side
("BUY" | "SELL"), qty, entry_price, sl_price, tgt_price, intent, trade_id, tag="" and return type EntryResult
(entry_engine.py:78-98). The body is "..." (entry_engine.py:119).
Check (P2 CHECK A): CONFIRMED — :78-98 (keyword-only via "*" at :88), body "..." :119.

P2-S006 FACT. The abstract signature does not include order_protocol or entry_order_type; the concrete
FullEntryEngine.execute adds order_protocol="" and entry_order_type="LIMIT" (full_entry_engine.py:84-85), and both
protocol classes add entry_order_type="LIMIT" (order_protocol_co.py:103; order_protocol_limit.py:183).
Check (P2 CHECK A): CONFIRMED — full_entry_engine.py:84-85; order_protocol_co.py:103; order_protocol_limit.py:183.

P2-S007 FACT. The module docstring states EE3: "execute(**kwargs) raises on hard failures (BrokerError subclass).
Returns EntryResult(success=False) only for soft rejections" (entry_engine.py:16-18); the execute docstring lists
"Raises: BrokerError subclass on hard broker failure" (entry_engine.py:116-117). Intent source.
Check (P2 CHECK A): CONFIRMED — entry_engine.py:16-18, :116-117.

P2-S008 FACT. Neither concrete protocol execute (order_protocol_co.py:91-165; order_protocol_limit.py:171-248) nor
FullEntryEngine.execute (full_entry_engine.py:72-119) contains a statement that returns EntryResult(success=False); on
every non-raising path they return EntryResult(success=True, ...) (order_protocol_co.py:156-165;
order_protocol_limit.py:239-248). The caller's soft-failure branch is recorded at P2-S057.
Check (P2 CHECK A): CONFIRMED — Only constructions: order_protocol_co.py:156, order_protocol_limit.py:239, both success=True.

P2-S009 FACT. The docstring EE2 states "tgt is empty if TGT was not placed" and the module-level wording of OPC4 in
order_protocol_co.py describes a "success=False surfacing the CO broker_order_id" path when the target fails after the
CO (order_protocol_co.py:30-35). The CO execute at the baseline does not place a target at all (FIX-016 Phase 1 only;
order_protocol_co.py:106-109, 155-165), so the OPC4 target-failure branch has no code in execute. HISTORICAL /
intent text against current code; recorded for the AUDIT (section 11).
Check (P2 CHECK A): CONFIRMED — OPC4 at order_protocol_co.py:30-35; execute places no TGT (:106-109, :155-165). Mixed FACT/HISTORICAL label acceptable.

P2-S010 FACT. EntryResult.rejection_reason is never set by any EntryResult construction in orders/entry_engine.py,
orders/full_entry_engine.py, orders/order_protocol_co.py or orders/order_protocol_limit.py (the only constructions are
order_protocol_co.py:156 and order_protocol_limit.py:239, neither passes rejection_reason). Reader side: see section 5.
Check (P2 CHECK A): CONFIRMED — No rejection_reason argument at either construction.

## 2. Protocol selection (orders/full_entry_engine.py)

P2-S011 FACT. FullEntryEngine.__init__ takes co_protocol, limit_protocol, logger, default_protocol: str = "LIMIT_TRIPLE"
and cnc_gtt_placer: Optional[CncGttPlacer] = None, and stores them as self._co, self._limit, self._log,
self._default_protocol, self._cnc_gtt (full_entry_engine.py:56-70). No validation of default_protocol is done at
construction (absent check; full_entry_engine.py:64-70).
Check (P2 CHECK A): CONFIRMED — full_entry_engine.py:56-70.

P2-S012 FACT. The single production construction is main.py:3040-3045: FullEntryEngine(co_protocol=co_protocol,
limit_protocol=limit_protocol, logger=..., cnc_gtt_placer=cnc_gtt_placer). default_protocol is not passed, so the code
default "LIMIT_TRIPLE" (full_entry_engine.py:61) is the engine's effective default in this wiring (A01's file; call site
only). Production-effective value: UNKNOWN / NOT ESTABLISHED beyond the committed wiring.
Check (P2 CHECK A): CONFIRMED — git grep (exclusions applied): the only non-test construction is main.py:3040-3045 (plus the docstring example at full_entry_engine.py:46).

P2-S013 FACT. FullEntryEngine.execute (full_entry_engine.py:72-119) computes protocol = order_protocol or
self._default_protocol (:93). "CO_PLUS_TGT" selects self._co (:95-96); "LIMIT_TRIPLE" selects self._limit (:97-98);
any other value raises ValueError("Unknown order_protocol ...; expected 'CO_PLUS_TGT' or 'LIMIT_TRIPLE'") (:99-103).
The comparison is exact and case-sensitive (no .upper()/.strip()) (:95, :97).
Check (P2 CHECK A): CONFIRMED — :93, :95-103.

P2-S014 FACT. After selection, execute logs "full_entry_engine.execute" at INFO with trade_id, symbol, side, qty,
entry_price, sl_price, tgt_price, protocol (:105-113), then returns selected.execute(symbol, side, qty, entry_price,
sl_price, tgt_price, intent, trade_id, tag, entry_order_type) unchanged (:114-119). order_protocol is not forwarded to
the protocol (each protocol hard-codes its own EntryResult.order_protocol; P2-S024, P2-S037). execute contains no
try/except: every exception raised by the selected protocol propagates to the caller (absent handler; :72-119).
Check (P2 CHECK A): CONFIRMED — :105-119; no try/except.

P2-S015 FACT. execute does not read intent to choose a protocol and does not consult self._cnc_gtt; the DELIVERY / CNC
GTT gate exists only in place_deferred_exits (full_entry_engine.py:151) (A11 pointer, section 12). An entry with
intent "DELIVERY" therefore goes through the same protocol selection as "INTRADAY" (:93-103, :114-119).
Check (P2 CHECK A): CONFIRMED — CNC gate only at :151 (place_deferred_exits).

P2-S016 FACT. The only caller of FullEntryEngine.execute in non-test code is OrderPlacer.place() via
self._engine.execute(...) (order_placer.py:1345 call, `result = self._engine.execute(`; arguments recorded in section 5). OrderPlacer passes
order_protocol=order_protocol where order_protocol = self._default_protocol (order_placer.py:961, :1354), and
self._default_protocol is set from the constructor parameter default_order_protocol: str = "LIMIT_TRIPLE"
(order_placer.py:572, :617). main.py:3061-3087 constructs OrderPlacer without default_order_protocol, so the code
default "LIMIT_TRIPLE" applies (A01 call site only; P1 owns the pre-choice part of place()).
(corrected at check: P2 CHECK A, P2-S016; D1)
Check (P2 CHECK A): CORRECTED — The engine call starts at order_placer.py:1345 (`result = self._engine.execute(`), not :1350 (:1350 is the sl_price argument line). FACT. All other citations confirmed (:572, :617, :961, :1354; main.py:3061-3087 passes no default_order_protocol).
Draft wording:
> P2-S016 FACT. The only caller of FullEntryEngine.execute in non-test code is OrderPlacer.place() via
> self._engine.execute(...) (order_placer.py:1350 call; arguments recorded in section 5). OrderPlacer passes
> order_protocol=order_protocol where order_protocol = self._default_protocol (order_placer.py:961, :1354), and
> self._default_protocol is set from the constructor parameter default_order_protocol: str = "LIMIT_TRIPLE"
> (order_placer.py:572, :617). main.py:3061-3087 constructs OrderPlacer without default_order_protocol, so the code
> default "LIMIT_TRIPLE" applies (A01 call site only; P1 owns the pre-choice part of place()).

P2-S017 FACT. The strategy attribute order_protocol is declared in strategies/schema.py:60 and validated to be
"CO_PLUS_TGT" or "LIMIT_TRIPLE" (strategies/schema.py:161-167). Committed strategy files declare it: 13 files
"CO_PLUS_TGT" (first_pullback_long/short, gap_fade_long/short, gap_go_long/short, open_high_breakdown_short,
open_low_breakout_long, pb01_breakout_retest, range_breakout_long/short, vwap_bounce_long, vwap_rejection_short) and 3
files "LIMIT_TRIPLE" (positional_momentum_long, positional_sector_rotation, positional_swing_long)
(config/strategies/*.yaml, line 11/12; pb01_breakout_retest.yaml:31).
Check (P2 CHECK A): CONFIRMED — 16 files in config/strategies/; 13 CO_PLUS_TGT, 3 LIMIT_TRIPLE; lines 11/12 and pb01:31 verified; schema.py:60, :161-167.

P2-S018 FACT. git grep of "order_protocol" in non-test *.py files (with the security exclusions) finds no read of a
strategy object's order_protocol attribute in orders/, signals/ or main.py. The readers found are: the schema
validator (strategies/schema.py:161-167); the ops dashboard config reader (ops_dashboard/backend/readers/config_reader.py:79,
display only); trade-row column reads (core/state_store.py:1048-1069, 1212-1237; orders/eod_squareoff.py:809, 1157;
orders/structure_exit_manager.py:245; orders/order_placer.py:830); and the OrderPlacer default (order_placer.py:961).
INTERPRETATION: at the baseline, the strategy-file order_protocol value has no effect on protocol selection; every
place() call passes the OrderPlacer default ("LIMIT_TRIPLE" in the committed wiring) to the engine.
Check (P2 CHECK A): CONFIRMED — Note: the same grep also returns ops_dashboard/backend/services/system_logs.py:83 (a logger-name list) and scripts/t2_cnc_gtt_realtest.py:237 (an SQL column list in a script); neither reads a strategy attribute, so the conclusion and the INTERPRETATION label stand.

P2-S019 FACT. Consequence of P2-S013 and P2-S016 for the direction question 6: when the strategy omits order_protocol
the strategy schema decides (A02 owner of the definition; strategies/schema.py:57-60 declares it under
"# --- Direction & Product (required) ---" with no default, so INTERPRETATION: an omitted field fails schema
validation at load); when it gives an unsupported value the validator raises ValueError at load
(strategies/schema.py:26, :161-167); all 16 committed strategy files declare it (P2-S017); in neither case does the A10
path read the strategy value. Inside A10 the only "unsupported value" path is the engine's ValueError at
full_entry_engine.py:99-103, reachable only if OrderPlacer is constructed with a default_order_protocol other than the
two names (or an empty string together with an engine default other than the two names). How place() handles that
ValueError: section 5.
Check (P2 CHECK A): CONFIRMED — schema.py:57-60 (no default), :26, :161-167. INTERPRETATION on omission correctly labelled.

P2-S020 FACT. The OrderPlacer module docstring states "OP9 -- order_protocol determined by intent: "INTRADAY" ->
default_protocol (LIMIT_TRIPLE by default; overridable at construction). Future: per-strategy config via
scanner_configs" (order_placer.py:31-33); the code comment at order_placer.py:960 is "# OP9: choose protocol". The
code does not branch on intent at :961. Intent source vs code fact; for the AUDIT.
Check (P2 CHECK A): CONFIRMED — order_placer.py:31-33, :960-961.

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
Check (P2 CHECK A): CONFIRMED — HISTORICAL label right. Minor line precision: the P8_P13 entry is docs/locked_decisions.yaml:304-315 (:302-303 belong to the preceding entry); the co_protocol entry is config/expected_managers.yaml:198-204. The same ":949" / "805/805" wording also appears in order_protocol_co.py:86 and :112 (comments). MASTER_PENDING:462-468 and order_reconciler.py:2287-2289 verified. Open point 8: see section D.

P2-S022 FACT. place_deferred_exits (full_entry_engine.py:121-211) and place_deferred_tgt_only (:213-236) are not
studied here (A11, Rama Q1 (b)); pointers in section 12.
Check (P2 CHECK A): CONFIRMED — place_deferred_exits :121-211; place_deferred_tgt_only :213-236 (end of file).

## 3. CO entry (orders/order_protocol_co.py)

P2-S023 FACT. _exit_side(entry_side) returns "SELL" if entry_side == "BUY" else "BUY" (order_protocol_co.py:61-62); any
value other than "BUY" (including lower case or an invalid string) maps to "BUY". In this file it is used only outside
execute (place_exits; A11). execute does not call it (order_protocol_co.py:91-165).
Check (P2 CHECK A): CONFIRMED — :61-62; used only at :197 (place_exits).

P2-S024 FACT. CoPlusTgtProtocol subclasses EntryEngine (order_protocol_co.py:69). __init__(adapter, logger) stores
self._adapter and self._log and resolves self._fx_execute = _effect_handle("co_protocol") (:78-87). main.py:3014-3017
constructs it with the shared broker_adapter (A01 call site only).
Check (P2 CHECK A): CONFIRMED — :69, :78-87; main.py:3014-3017.

P2-S025 FACT. CoPlusTgtProtocol.execute (order_protocol_co.py:91-165) accepts symbol, side, qty, entry_price, sl_price,
tgt_price, intent, trade_id, tag="" and entry_order_type="LIMIT"; the comment states entry_order_type is "accepted for
engine symmetry; CO ignores it (CO entry is always order_type="SL")" (:103). tgt_price is accepted and not used in
execute (no reference after :99 inside :104-165). INTERPRETATION: a MARKET entry request (entry_order_type="MARKET",
P1 scope for where it is set) would be placed as an SL-type CO at entry_price if the CO protocol were selected.
Check (P2 CHECK A): CONFIRMED — :103; tgt_price unreferenced in :104-165. INTERPRETATION correctly labelled.

P2-S026 FACT. Order of operations in execute: (1) self._fx_execute.inc() (:113; EffectCounter.inc is a plain integer
increment, core/effect_telemetry.py:84-87); (2) order_tag = truncate_tag_for_broker(tag or trade_id) (:115), which
returns tag[:16] or "" (core/ids.py:104-124); (3) a DEBUG log "co_plus_tgt.order_tag_truncated" (:116-119); (4) the
adapter call (:122-133); (5) the empty-id check (:138-142); (6) an INFO log (:144-153); (7) return (:156-165).
Check (P2 CHECK A): CONFIRMED — :113, :115, :116-119, :122-133, :138-142, :144-153, :156-165; effect_telemetry.py:84-87; ids.py:104-124.

P2-S027 FACT. The entry CO adapter call is self._adapter.place_order(symbol=symbol, side=side, qty=qty,
price=entry_price, order_type="SL", intent=intent, tag=order_tag, trigger_price=sl_price, variety="co")
(order_protocol_co.py:123-133). market_protection is not passed (adapter default None; zerodha_adapter.py:505). No
product is passed; the adapter resolves the product from intent (adapter docstring, zerodha_adapter.py:510-511; A04).
side, qty, entry_price, sl_price and intent are passed exactly as received; execute performs no validation,
rounding or transformation of them (absent checks; :91-133).
Check (P2 CHECK A): CONFIRMED — :123-133; zerodha_adapter.py:505, :510-511.

P2-S028 FACT. Exception handling at the CO call: "except BrokerError: raise" (:134-135), which re-raises unchanged; any
non-BrokerError exception (for example ValueError, which the adapter docstring lists for invalid inputs,
zerodha_adapter.py:540) is not caught here either and propagates. INTERPRETATION: the try/except is a no-op for
behaviour; every adapter exception reaches FullEntryEngine.execute and then OrderPlacer.place() (section 5).
Check (P2 CHECK A): CONFIRMED — :134-135; adapter docstring ValueError :540.

P2-S029 FACT. If place_order returns a PlacedOrder whose broker_order_id is falsy, execute raises
OrderRejectedError("adapter returned empty broker_order_id for CO order", symbol, trade_id, leg="CO") (:137-142).
OrderRejectedError subclasses BrokerError (core/exceptions.py:158, :166). No cancel and no log is issued on this path
inside execute (absent; :137-142). The adapter's PlacedOrder.internal_order_id is not checked (absent check).
Check (P2 CHECK A): CONFIRMED — :137-142; exceptions.py:158, :166.

P2-S030 FACT. On success execute logs "co_plus_tgt.co_placed phase1_only" at INFO with trade_id, symbol,
broker_order_id, entry_price, sl_price, tgt_deferred=True (:144-153) and returns EntryResult(success=True,
entry_broker_order_id=co_placed.broker_order_id, sl_broker_order_id="", tgt_broker_order_id="",
entry_internal_id=co_placed.internal_order_id, sl_internal_id="", tgt_internal_id="", order_protocol="CO_PLUS_TGT")
(:156-165). The returned order_protocol is the literal "CO_PLUS_TGT", independent of the engine argument.
Check (P2 CHECK A): CONFIRMED — :144-153, :156-165.

P2-S031 FACT. The module docstring (:5-23, :26-36) describes a two-order protocol (CO + TGT LIMIT) and OPC4's
"If TGT fails after CO ... return success=False" path; the class docstring and execute docstring describe FIX-016
two-phase placement where execute places the CO only and the TGT is placed by place_exits after the entry fills
(:73-75, :106-109). Two intent texts in one file describe different behaviour; the code follows the FIX-016 text.
For the AUDIT (section 11).
Check (P2 CHECK A): CONFIRMED — :5-23, :26-36, :73-75, :106-109.

P2-S032 FACT. Intent text at :18-20 states that for a BUY CO "The broker places a buy limit at entry_price with a
built-in SL at sl_price"; the call passes order_type="SL" with price=entry_price and trigger_price=sl_price (:127-131).
How Zerodha interprets variety="co" with order_type="SL" and these two prices is broker behaviour: UNKNOWN / NOT
ESTABLISHED in this study (A04 owns the adapter and broker mechanics; no broker documentation was consulted).
Check (P2 CHECK A): CONFIRMED — :18-20, :127-131; broker behaviour UNKNOWN correctly labelled.

P2-S033 INTERPRETATION. With the committed wiring (P2-S012, P2-S016, P2-S018) CoPlusTgtProtocol.execute is not reached
from OrderPlacer.place(); config/expected_managers.yaml:199-204 records the same expectation ("expected-dormant").
Runtime occurrence: UNKNOWN / NOT ESTABLISHED.
Check (P2 CHECK A): CONFIRMED — INTERPRETATION; expected_managers.yaml:198-204 ("expected-dormant"); runtime UNKNOWN stated.

P2-S034 FACT. place_exits (order_protocol_co.py:169-255) is not studied (A11; pointer in section 12).
Check (P2 CHECK A): CONFIRMED — Pointer only.

## 4. LIMIT entry (orders/order_protocol_limit.py)

P2-S035 FACT. ExitLegsResult (order_protocol_limit.py:73-109) and TgtOnlyResult (:112-128) are the return types of
place_exits / place_tgt_only; they are not used by execute (pointer only, A11). _exit_side (:135-137) has the same
body as the CO helper (P2-S023) and is not called by execute (:171-248).
Check (P2 CHECK A): CONFIRMED — ExitLegsResult :73-109 (decorator :73), TgtOnlyResult :112-128; _exit_side :135-137 used at :302, :550 only.

P2-S036 FACT. LimitTripleProtocol.__init__(adapter, logger, sl_limit_offset_pct=DEFAULT_SL_LIMIT_OFFSET_PCT) stores
self._adapter, self._log, self._fx_execute = _effect_handle("limit_protocol") and self._sl_limit_offset_pct
(:153-167); DEFAULT_SL_LIMIT_OFFSET_PCT = 0.005 (orders/price_math.py:159). sl_limit_offset_pct is not used by execute
(it is an exit-leg parameter; A11). main.py:3018-3022 constructs it with the shared broker_adapter and
sl_limit_offset_pct=app_config.system.capital.sl_limit_offset_pct (A01 call site; key recorded in section 9).
Check (P2 CHECK A): CONFIRMED — :153-167; price_math.py:159; main.py:3018-3022.

P2-S037 FACT. LimitTripleProtocol.execute (:171-248) accepts symbol, side, qty, entry_price, sl_price, tgt_price,
intent, trade_id, tag="" and entry_order_type="LIMIT" (comment: "SNR-V2: "MARKET" for the retest entry", :183). The
docstring states sl_price and tgt_price "are accepted here for signature symmetry ... but are NOT used — the caller
must forward them to place_exits() at fill time" (:192-194); the body does not reference them (:196-248).
Check (P2 CHECK A): CONFIRMED — :171-195; sl/tgt unreferenced in :196-248.

P2-S038 FACT. Order of operations: (1) self._fx_execute.inc() (:198); (2) order_tag = truncate_tag_for_broker(tag or
trade_id) (:200; tag[:16], core/ids.py:124); (3) DEBUG log "limit_triple.order_tag_truncated" (:201-204); (4)
_entry_order_price = 0.0 if entry_order_type == "MARKET" else entry_price (:210); (5) the adapter call (:211-219); (6)
the empty-id check (:224-228); (7) INFO log (:230-237); (8) return (:239-248).
Check (P2 CHECK A): CONFIRMED — :198, :200, :201-204, :210, :211-219, :224-228, :230-237, :239-248.

P2-S039 FACT. The entry LIMIT adapter call is self._adapter.place_order(symbol=symbol, side=side, qty=qty,
price=_entry_order_price, order_type=entry_order_type, intent=intent, tag=order_tag) (:211-219). trigger_price,
variety and market_protection are not passed, so the adapter defaults apply: trigger_price=0.0, variety="regular",
market_protection=None (zerodha_adapter.py:503-505). For entry_order_type "LIMIT" the price is entry_price unchanged;
for "MARKET" the price is 0.0 (:210). Any other entry_order_type value (for example "SL") is passed through to the
adapter as order_type with price=entry_price and trigger_price=0.0; execute does not validate entry_order_type (absent
check; :183, :210-216). The adapter docstring states trigger_price is "required > 0 for SL/SL-M" and that inputs are
validated (ValueError, ZA13) (zerodha_adapter.py:521, :540); A04 owns that validation.
Check (P2 CHECK A): CONFIRMED — :210-219; adapter defaults :503-505; docstring :521, :540.

P2-S040 FACT. The comment at :207-209 states "a MARKET entry ... passes price=0 — kite and the tick-snap both ignore
price for MARKET, and the fill (live or paper synth) lands at LTP". Intent source; broker and adapter behaviour are
A04's and runtime UNKNOWN / NOT ESTABLISHED here.
Check (P2 CHECK A): CONFIRMED — :207-209; intent source.

P2-S041 FACT. Exception handling: "except BrokerError: raise" (:220-221) re-raises unchanged; non-BrokerError exceptions
are not caught and propagate (same structure as P2-S028). If the PlacedOrder has a falsy broker_order_id, execute
raises OrderRejectedError("adapter returned empty broker_order_id for ENTRY order", symbol, trade_id, leg="ENTRY")
(:223-228). No cancel and no log on that path inside execute (absent).
Check (P2 CHECK A): CONFIRMED — :220-221, :223-228.

P2-S042 FACT. On success execute logs "limit_triple.entry_placed" at INFO with trade_id, symbol, broker_order_id and
"price": entry_price (:230-237) — the logged price is entry_price even when a MARKET order was sent with price 0.0
(:210 vs :235). It returns EntryResult(success=True, entry_broker_order_id=entry_placed.broker_order_id, all sl_/tgt_
fields "", entry_internal_id=entry_placed.internal_order_id, order_protocol="LIMIT_TRIPLE") (:239-248).
Check (P2 CHECK A): CONFIRMED — log price :235 = entry_price; :239-248.

P2-S043 FACT. _circuit_limits (:252-268) is called only at :319 (place_exits) and :557 (place_tgt_only); execute does
not call it (git grep "_circuit_limits", security exclusions applied: definitions/calls at order_protocol_limit.py:252,
:319, :557 only, plus a comment in orders/price_math.py:322 and a test comment). It therefore plays no part in the
entry order (pointer only, A11). For completeness of the A04-call record: it calls self._adapter.get_quote([symbol]),
catches every Exception, logs DEBUG "limit_triple.circuit_limits_fetch_failed" and returns (None, None) (:255-268).
Check (P2 CHECK A): CONFIRMED — git grep: def :252, calls :319, :557; price_math.py:322 comment; tests/unit/test_tgt_retry.py:87 comment; body :255-268.

P2-S044 FACT. Neither protocol execute checks that side is "BUY"/"SELL", that qty > 0, that prices are positive or
finite, that sl_price is on the correct side of entry_price, or that intent is a known value (absent checks;
order_protocol_co.py:91-142; order_protocol_limit.py:171-228). Such checks, where they exist, are upstream (P1 scope,
place() before L1345) or in the adapter (A04, _validate_place_order per its docstring line "Validates inputs",
zerodha_adapter.py:510).
Check (P2 CHECK A): CONFIRMED — Absent checks verified; adapter docstring :510 and :530 (_validate_place_order).

P2-S045 FACT. place_exits (:270-525) and place_tgt_only (:527-622) are not studied (A11; pointers in section 12).
Check (P2 CHECK A): CONFIRMED — Pointer only.

## 5. OrderPlacer.place() from submission on (orders/order_placer.py L1345-1763)

Context needed for this section (P1 owns L871-1306; recorded here only as the state on arrival at the loop):
P2-S046 FACT. place() is declared "-> None" (order_placer.py:871-889). Before the submission loop it has already:
created the trade row via self._om.create_trade(...) with order_protocol=order_protocol (:996-1015); linked the signal
(:1027-1037); run the OP-LM1 kill-switch check (:1050-1058); set the trade to "PENDING" with a non-fatal update whose
failure is only logged (:1064-1071). So on reaching L1319 a trades row exists (status PENDING if that update
succeeded) and a fund-manager reservation identified by reservation_id is held (A09 owns the reservation). No orders
row exists yet (orders rows are written only by _persist_entry_orders, :1525; section 7).
Check (P2 CHECK A): CONFIRMED — :871-889, :996-1015, :1027-1037, :1050-1058, :1064-1071.

The submission loop (L1307-1475):
P2-S047 FACT. max_429_retries = self._rl_backoff.max_placer_retries (:1316), where self._rl_backoff =
rate_limit_backoff or RateLimitBackoffConfig() (:626-628); main.py:3073 passes app_config.broker_limits.rate_limit_backoff.
The loop is "for attempt in range(max_429_retries + 1)" (:1319), so up to max_placer_retries + 1 engine executions.
result starts None (:1317) and retried_16388 False (:1318). Key and defaults: section 9.
Check (P2 CHECK A): CONFIRMED — :1316-1319, :626-628; main.py:3073.

P2-S048 FACT. At the top of every iteration, if self._kill_switch is not None and self._kill_switch.is_active("entry"),
place() builds OrderRejectedError("kill_switch_active_last_mile_presubmit"), calls
_handle_placement_failure(trade_id, reservation_id, signal_id, ks_exc, symbol=symbol) and raises it (:1335-1343). The
raise is outside the try, so the loop's handlers do not catch it (comment :1329-1330; structure :1335-1344). On a
second or later iteration no broker order is cancelled by this path (broker_order_ids not passed) (:1340-1342).
Check (P2 CHECK A): CONFIRMED — :1335-1344. Note: the A-3 comment cites stale lines "OP-LM1 (~:944)" (:1321) and "set ~:959" (:1331); the code is now at :1050 and :1065.

P2-S049 FACT. The engine call is self._engine.execute(symbol=symbol, side=side, qty=qty, entry_price=entry_price,
sl_price=sl_price, tgt_price=tgt_price, intent=intent, trade_id=trade_id, order_protocol=order_protocol,
entry_order_type=entry_order_type) (:1345-1356). tag is not passed, so FullEntryEngine uses tag="" and each protocol
uses truncate_tag_for_broker(trade_id), i.e. the first 16 characters of trade_id, as the broker tag
(full_entry_engine.py:83; order_protocol_co.py:115; order_protocol_limit.py:200; core/ids.py:124). On a normal return
the loop breaks (:1357). The values passed are those held by place() at that point (entry_price possibly adjusted by
the P1-scope slippage/drift logic; tgt_price either the caller's or self._compute_tgt; P1 scope).
Check (P2 CHECK A): CONFIRMED — :1345-1357; tag not passed; full_entry_engine.py:83; truncation core/ids.py:124.

P2-S050 FACT. Handler 1: "except OrderRejectedError as rej_exc" (:1358). It reads kite_code =
rej_exc.context.get("kite_status_code") (:1360). (a) kite_code == 16388 and not retried_16388: set retried_16388 =
True, log WARNING "order_placer.16388_margin_rejection_retry", call self._adapter.invalidate_margin_cache(symbol,
intent) if self._adapter is not None, and "continue" to the next iteration (:1361-1377). (b) kite_code == 16388 and
retried_16388: log ERROR "order_placer.16388_margin_still_insufficient", call _handle_placement_failure(...,
final_status="REJECTED", symbol=symbol) and re-raise (:1378-1396). (c) any other OrderRejectedError (including the
protocols' empty-broker_order_id OrderRejectedError, whose context has no kite_status_code; P2-S029, P2-S041):
_handle_placement_failure(..., symbol=symbol) with default final_status "FAILED", then re-raise (:1397-1402).
Check (P2 CHECK A): CONFIRMED — :1358-1402; exceptions carry context via TradingSystemError.__init__ (core/exceptions.py:47-49).

P2-S051 FACT. Handler 2: "except BrokerRateLimit429Error as rl_exc" (:1403). If attempt == max_429_retries: log ERROR
"order_placer.429_retries_exhausted", _handle_placement_failure(..., symbol=symbol), re-raise (:1404-1419). Otherwise
log WARNING "order_placer.429_retry" and fall through to the next iteration without sleeping (:1420-1432).
BrokerRateLimit429Error subclasses BrokerError, not OrderRejectedError (core/exceptions.py:158, :261).
Check (P2 CHECK A): CONFIRMED — :1403-1432; exceptions.py:158, :261.

P2-S052 FACT. Handler 3: "except BrokerTimeoutError as timeout_exc" (:1433). It logs CRITICAL
"order_placer.place_timeout_UNKNOWN_IN_FLIGHT" (:1438-1447), attempts self._om.update_trade_status(trade_id,
"UNKNOWN_IN_FLIGHT") with any exception logged and swallowed (:1448-1455), adds trade_id ->
{signal_id, reservation_id, symbol, added_at} to self._timeout_recovery_queue under self._timeout_recovery_lock
(:1457-1463), then re-raises (:1465). It does NOT call _handle_placement_failure, does not release the reservation,
does not cancel, writes no orders row, inserts no _fill_map entry and calls no order_monitor.track (absent on this
path; :1433-1465). The comment states the intent: "we don't know if the order reached the broker. Do NOT mark FAILED,
do NOT release capital ... let reconciler poll the broker" (:1434-1437). The consumer of the queue is A12's
reconciler (pointer, section 12); P3 records the entry-side timeout recovery.
Check (P2 CHECK A): CONFIRMED — :1433-1465 (log_exception + CRITICAL on status-update failure :1450-1455).

P2-S053 FACT. Handler 4: "except BrokerError as exc" (:1466) catches every other BrokerError subclass that reaches
place() from the engine, for example ProductNotSupportedError, BrokerAuthError, BrokerRateLimitError (client-side
bucket timeout), SLUnplaceableError and InvalidTransitionError (core/exceptions.py:180-301 class list). It calls
_handle_placement_failure(..., symbol=symbol) (final_status "FAILED") and re-raises (:1472-1475). No retry.
Check (P2 CHECK A): CONFIRMED — :1466-1475; the BrokerError subclasses listed exist at exceptions.py:180, :203, :228, :243, :301.

P2-S054 FACT. Exceptions not caught by the loop: any exception that is not a BrokerError subclass. These include
ValueError (raised by FullEntryEngine.execute for an unknown protocol, full_entry_engine.py:99-103, and listed by the
adapter docstring for invalid inputs, zerodha_adapter.py:540), RateLimitAbortedError (a TradingSystemError, not a
BrokerError, core/exceptions.py:284), and any other non-BrokerError exception from the engine, protocol or adapter.
place() has no enclosing try around the loop (the "for" at :1319 is at method-body level), so such an exception leaves
place() immediately without _handle_placement_failure: the trade row keeps its prior status (PENDING if :1065
succeeded), the reservation is not released by place(), and no cancel is issued (absent handling; :1319-1475).
Runtime occurrence: UNKNOWN / NOT ESTABLISHED. What the caller (signal_processor, A06) does with it: P1 / A06 call
sites only.
Check (P2 CHECK A): CONFIRMED — Open point 2 (section D). See also P2-M04 for two further unguarded calls with the same consequence.

P2-S055 FACT. The comments justifying the retry loop state that "the protocol has already cancelled any legs it
placed (OP7 / OP-BL8e), so re-executing is safe w.r.t. duplicate orders" (:1307-1309) and, for handler 4, "The
protocol's own cleanup already cancelled any in-flight legs (LimitTriple cancels ENTRY on SL fail; CoPlusTgt has no
inter-leg state on raise)" (:1467-1471). At the baseline neither protocol execute contains a cancel call
(order_protocol_co.py:91-165; order_protocol_limit.py:171-248): each places one order only. The module docstring marks
the LimitTriple example as superseded ("[EXAMPLE SUPERSEDED 2026-07-22, doc-only ...] engine.execute now places the
ENTRY LIMIT only ... The duplicate-safety CLAIM still holds — a 429 raises pre-placement", order_placer.py:102-113).
The in-code comments at :1307-1309 and :1467-1471 were not updated. HISTORICAL comment text vs code; for the AUDIT.
Check (P2 CHECK A): CONFIRMED — :1307-1309, :1467-1471; docstring :102-113. A third comment with the same stale claim is not cited: P2-M03.

P2-S056 FACT. The H-10 guard: if the loop ends with result None, place() builds BrokerError("Entry engine produced no
result: retry budget exhausted before any placement outcome (16388 margin retry starved on the final attempt)"), calls
_handle_placement_failure(..., symbol=symbol) and raises it (:1492-1501). The comment states the reachable case: the
first 16388 arriving on the final attempt, whose "continue" ends the range (:1477-1491). Code fact: the 16388 retry
and the 429 retries share one attempt budget (:1319, :1377, :1431).
Check (P2 CHECK A): CONFIRMED — :1477-1501; shared budget :1319, :1377, :1431.

P2-S057 FACT. Soft-failure branch: if not result.success, place() builds BrokerError("Entry engine returned
success=False: " + result.rejection_reason), collects the non-empty entry/sl/tgt broker IDs, calls
_handle_placement_failure(trade_id, reservation_id, signal_id, soft_err, broker_order_ids=soft_ids) — symbol is not
passed — and raises soft_err (:1503-1521). INTERPRETATION: with the baseline protocols this branch is not reachable,
because no execute returns success=False (P2-S008) and EntryResult(success=True) without an entry_broker_order_id
cannot be constructed (P2-S003). The comment names the case it was written for ("CoPlusTgt: CO live, TGT dead",
:1504), which the FIX-016 CO execute no longer produces (P2-S031).
Check (P2 CHECK A): CONFIRMED — :1503-1521; symbol not passed. INTERPRETATION on reachability correctly labelled.

Persistence and its failure route (L1523-1561):
P2-S058 FACT. place() calls self._persist_entry_orders(trade_id, result, symbol, qty, side, intent) (:1525) inside
"try ... except Exception as persist_exc" (:1524-1526). On any exception: it collects the non-empty broker IDs from
result (:1532-1538), calls _handle_placement_failure(trade_id, reservation_id, signal_id, persist_exc,
broker_order_ids=placed_ids) — symbol not passed (:1539-1542) — then, if self._kill_switch is not None, calls
self._kill_switch.hard_kill(reason="persist_entry_orders failed after broker success: <type>: <exc>",
triggered_by="order_placer.place") inside its own try; a hard_kill exception is logged (log_exception + CRITICAL
"order_placer.hard_kill_failed") and swallowed (:1543-1560); finally the original persist exception is re-raised
(:1561). A13 owns the kill switch: call and consequence only (section 12). If self._kill_switch is None no hard_kill is
attempted and nothing is logged about its absence (:1543).
Check (P2 CHECK A): CONFIRMED — :1524-1561.

P2-S059 FACT. Ordering on this route: cancel of the broker entry (inside _handle_placement_failure) happens before
hard_kill (:1539-1545). The trade status written is "FAILED" (default final_status, :4398, :4448).
Check (P2 CHECK A): CONFIRMED — :1539-1545; FAILED default :4398, written at :4448.

Fill-tracking registration (L1563-1731):
P2-S060 FACT. After persistence succeeds, place() computes exit_side and now = now_ist() (:1574-1575) and, inside
"try ... except Exception as track_exc" (:1582, :1676): for the entry leg, if result.entry_internal_id and
result.entry_broker_order_id are both non-empty, it inserts self._fill_map[entry_internal_id] = _FillEntry(trade_id,
reservation_id, symbol, qty, leg=_LEG_ENTRY, order_protocol=order_protocol, direction, side, sl_price, tgt_price,
intent, tgt_risk_reward=(tgt_risk_reward or 0.0)) under self._fill_map_lock (:1588-1607), records it in
successfully_inserted (:1608), then calls self._order_monitor.track(internal_order_id=entry_internal_id,
broker_order_id=entry_broker_order_id, symbol, side, qty, expected_price=entry_price, placed_at=now, leg="ENTRY",
tgt_price=tgt_price, sl_price=sl_price) (:1609-1620) and records successfully_tracked (:1621). The _FillEntry content
and its later use are P3's (handoff to the fill handlers); track() is A04's (signature broker/order_monitor.py:252-264).
Check (P2 CHECK A): CONFIRMED — :1574-1621; order_monitor.py:252-264.

P2-S061 FACT. The _FillEntry order_protocol stored is place()'s local order_protocol (the OrderPlacer default), not
result.order_protocol (:1596); the SL-leg condition and the place_complete log use result.order_protocol (:1625,
:1738). With the baseline protocols both are the same string when the default is a valid name (P2-S030, P2-S042).
Check (P2 CHECK A): CONFIRMED — :1596 vs :1625, :1738.

P2-S062 FACT. If the entry_internal_id is empty (PlacedOrder.internal_order_id falsy) while entry_broker_order_id is
non-empty, the entry leg is neither inserted in _fill_map nor tracked, and no error is raised or logged on that
condition (absent check; :1588). The protocols do not check internal_order_id (P2-S029, P2-S041). INTERPRETATION: such
a live entry would have an orders row (written from entry_broker_order_id, section 7) but no fill tracking in place().
Check (P2 CHECK A): CONFIRMED — :1588. INTERPRETATION labelled.

P2-S063 FACT. The SL block (:1623-1650) runs only if result.order_protocol != "CO_PLUS_TGT" and sl_internal_id and
sl_broker_order_id are non-empty; the TGT block (:1652-1675) only if tgt_internal_id and tgt_broker_order_id are
non-empty. Both protocols' execute return those fields as "" (P2-S030, P2-S042), so INTERPRETATION: at the baseline
only the ENTRY block executes at placement time; the SL/TGT blocks are residual for an EntryResult that carries exit
legs (comment :1564-1566 and :1652 describe a TGT "both LIMIT_TRIPLE and CO_PLUS_TGT place", which is HISTORICAL
relative to FIX-016 / OP-NS1).
Check (P2 CHECK A): CONFIRMED — :1623-1650, :1652-1675; comments :1564-1566, :1652.

P2-S064 FACT. On any exception in the registration block: pop every successfully_inserted id from _fill_map under the
lock (:1693-1695); call self._order_monitor.untrack(iid) for each successfully_tracked id, with each untrack exception
logged and swallowed (:1696-1705); collect all non-empty broker IDs (:1707-1713); log CRITICAL
"order_placer.ef2_track_failure_cleanup EF2_TRACK_FAILURE_CLEANUP ..." (:1714-1725); call
_handle_placement_failure(trade_id, reservation_id, signal_id, track_exc, broker_order_ids=all_broker_ids) — symbol
not passed (:1727-1730); re-raise (:1731). No hard_kill on this path (comment :1683-1688). The orders rows written by
_persist_entry_orders are not deleted or updated by place() on this path; _handle_placement_failure updates only the
trade status (section 6). The A04 order_monitor is constructed as a required parameter (order_monitor: OrderMonitor,
no default; order_placer.py:569; main.py:3067 passes it).
Check (P2 CHECK A): CONFIRMED — :1676-1731; comment :1683-1688; order_placer.py:569; main.py:3067.

P2-S065 FACT. Success completion: log INFO "order_placer.place_complete" with trade_id, entry_broker_id, protocol
(:1733-1740). Then, if self._notifier is not None, inside try: build a body via self._format_order_placed_body(direction,
entry_price, qty, now_hm, sl_price, tgt_price, smart_on) and call self._notifier.send(severity="INFO",
title="[<mode>] ✅ ORDER PLACED — <symbol>", body, source_module="order_placer"); any exception is logged at ERROR
and swallowed (:1742-1763). smart_on is true only if smart_tgt_manager and smart_tgt_config are set and
smart_tgt_config.enabled (:1746-1750).
Check (P2 CHECK A): CONFIRMED — :1733-1763; smart_on :1746-1750.

P2-S066 FACT. The "ORDER PLACED" alert is sent when the entry order has been accepted by the adapter (broker ID
returned), persisted and registered — not when it has filled (:1733-1763 follow the persist and track steps; no fill
check). The alert text says "ORDER PLACED"; the body content is built by _format_order_placed_body (not studied in
detail here; P1/P3 may record it).
Check (P2 CHECK A): CONFIRMED — Ordering verified.

P2-S067 FACT. Return value of place() on each route: on the success route place() falls off the end and returns None
(:889 annotation; no return statement in :871-1763 — awk search for "return" in that range finds none). Every
failure route in L1319-1731 raises: OrderRejectedError (kill switch pre-submit; 16388 second; other rejections),
BrokerRateLimit429Error (exhausted), BrokerTimeoutError (UNKNOWN_IN_FLIGHT), other BrokerError, BrokerError (H-10 None
guard; soft failure), the persist exception (any type), the registration exception (any type), and uncaught
non-BrokerError exceptions (P2-S054). place() never returns a "declined" value: every decline is an exception.
Check (P2 CHECK A): CONFIRMED — awk over :871-1764 finds no `return`; every failure route raises. Route table after S067 verified row by row; note for the "Success" row: the status is PENDING, or PENDING_FILL if the :1065 update failed.

Summary table of the routes from L1335 (all FACT, references above):
| Route | Trade status written | Reservation | Broker cancel | hard_kill | Raised |
| Kill switch pre-submit (:1335) | FAILED | release | none | no | OrderRejectedError |
| 16388 first (:1361) | none | held | none | no | (retry) |
| 16388 second (:1378) | REJECTED | release | none | no | OrderRejectedError |
| Other OrderRejectedError (:1397) | FAILED | release | none | no | OrderRejectedError |
| 429 not last (:1420) | none | held | none | no | (retry) |
| 429 last (:1404) | FAILED | release | none | no | BrokerRateLimit429Error |
| BrokerTimeoutError (:1433) | UNKNOWN_IN_FLIGHT (best effort) | held; queued | none | no | BrokerTimeoutError |
| Other BrokerError (:1466) | FAILED | release | none | no | the BrokerError |
| Non-BrokerError from engine (P2-S054) | unchanged | held | none | no | the exception |
| result None (:1492) | FAILED | release | none | no | BrokerError |
| success=False (:1503) | FAILED | release | non-empty IDs | no | BrokerError |
| Persist failure (:1526) | FAILED | release | non-empty IDs | yes, if kill_switch | the persist exception |
| Registration failure (:1676) | FAILED | release | non-empty IDs | no | the registration exception |
| Success | (unchanged: PENDING) | held | none | no | returns None |
("release" means _handle_placement_failure calls self._fm.release; each step there is best effort, section 6.)

P2-M02 FACT (intent text vs code). Three OrderPlacer module-docstring rules differ from the code and are not recorded:
(a) OP-BL19a (order_placer.py:89-93): the retry loop is "scoped ONLY to BrokerRateLimit429Error", while the code also
retries once on OrderRejectedError with kite_status_code 16388 (FIX-072; :1314-1315, :1361-1377); (b) OP-BL19c (:98-101):
on 429 exhaustion "FAILED + release + optional hard_kill -- identical to any other BrokerError", while no hard_kill is
called on the 429-exhausted route or on any loop handler (:1404-1419, :1466-1475; hard_kill only at :1545 on persist
failure); (c) OP-LM2 (:42-44): "Every BrokerError and soft-failure path calls fund_manager.release(reservation_id, reason)
before returning/raising", while the BrokerTimeoutError route keeps the reservation by design (FIX-068 comment
:1434-1437; no release in :1433-1465). For the AUDIT list (P2-S125, P2-S135).
(added at check: P2 CHECK section B)

P2-M03 FACT (HISTORICAL comment). A third in-code comment repeats the superseded cancel claim: the A-3 comment says "BL-19
already cancelled the prior attempt's legs, so re-check-then-reject is safe" (order_placer.py:1327-1329). P2-S055 cites
only :1307-1309 and :1467-1471. Neither protocol execute cancels (P2-S055).
(added at check: P2 CHECK section B)

P2-M04 FACT. Two calls in the submission loop can raise outside any failure handling, with the same consequence class as
P2-S054 (trade keeps PENDING, reservation not released by place(), no cancel): (a) self._kill_switch.is_active("entry")
at order_placer.py:1335 runs before the try (:1344) on every iteration; (b) self._adapter.invalidate_margin_cache(symbol,
intent) at :1374-1375 runs inside the OrderRejectedError handler with no try; an exception raised there propagates out
of place() instead of continuing the retry. Whether either call can raise is outside A10 (A13 kill switch; A04 adapter,
zerodha_adapter.py:1668 by signature only): UNKNOWN / NOT ESTABLISHED. For the AUDIT list (P2-S124).
(added at check: P2 CHECK section B)

## 6. Placement failure and cancels (orders/order_placer.py L4391-4635)

P2-S068 FACT. _handle_placement_failure(trade_id, reservation_id, signal_id, exc, broker_order_ids=(),
final_status="FAILED", symbol="", suppress_alert=False) -> None (order_placer.py:4391-4401). signal_id is accepted
and not used in the body (:4422-4466). The docstring states: cancel live broker orders, mark the trade final_status,
release the reservation; "Each step is best-effort with its own try/except. Cancellation is first" (:4402-4421).
Check (P2 CHECK A): CONFIRMED — :4391-4421; signal_id unused in :4422-4466.

P2-S069 FACT. Step order in the body: (1) log_exception(self._log, exc) (:4422; level from exc.SEVERITY for a
TradingSystemError, else ERROR; core/logger.py:316-336); (2) if self._notifier is not None and not suppress_alert:
notifier.send(severity="WARNING", title="[<mode>] ORDER REJECTED — <symbol or 'unknown'>", body "Status:
<final_status>\nReason: <str(exc)[:200]>", source_module="order_placer"), exception logged at ERROR and swallowed
(:4425-4437); (3) ids = non-empty broker_order_ids; if any, self._cancel_broker_orders(ids,
reason="placement_failure: <exception type name>") (:4440-4445); (4) self._om.update_trade_status(trade_id,
final_status), exception logged and swallowed (:4447-4450); (5) self._fm.release(reservation_id, "placement_failed:
<exc>"), exception logged and swallowed (:4451-4454); (6) if self._mis_blocklist is not None and symbol and
is_mis_block_rejection(exc): self._mis_blocklist.record_block(symbol), exception logged and swallowed (:4462-4466).
Check (P2 CHECK A): CONFIRMED — :4422-4466; core/logger.py:316-338. See P2-M01 (alert before cancel against the docstring) and P2-M05 (blocklist criterion).

P2-S070 FACT. The alert is titled "ORDER REJECTED" for every final_status, including FAILED from a DB persist failure,
a registration failure or a kill-switch decline (:4429). For the three place() routes that do not pass symbol (soft
failure :1517, persist failure :1539, registration failure :1727) the title reads "unknown" and step (6) is skipped
because symbol is "" (:4429, :4462).
Check (P2 CHECK A): CONFIRMED — Note: in place() as a whole, :1030 (link failure) and :1254 (price drift), both P1 scope, also omit symbol, so five routes in all give "unknown".

P2-S071 FACT. Step (4) issues "UPDATE trades SET status = ?, updated_at = ? WHERE trade_id = ?" in its own
transaction (orders/order_manager.py:709-716). The UPDATE has no status precondition in the WHERE clause and the
method does not check the affected row count (absent checks; :709-716). The database trigger
trg_trades_terminal_status_guard aborts a status change away from CLOSED, CLOSED_MANUAL, FAILED, CANCELLED or any
REJECTED* status with an IntegrityError (core/schema.sql:291-300; A03 owns it); in _handle_placement_failure that
error would be caught and logged by step (4)'s handler (:4449-4450). No orders-row status is changed by
_handle_placement_failure (no update_order_status call in :4391-4466): on the persist, registration and soft routes the
entry order row (if written) keeps its inserted status after the broker cancel request (section 7 for the inserted
status). INTERPRETATION: any later orders-row update after the cancel depends on the order_monitor / reconciler paths
(A04 / A12 / P3), not on this method.
Check (P2 CHECK A): CONFIRMED — order_manager.py:709-716; schema.sql:291-300. Note: of the persist / registration / soft routes, only the registration route leaves a committed orders row (soft raises at :1521 before :1525; persist rolls back or never inserts); "(if written)" covers this. See P2-S093.

P2-S072 FACT. Step (5) calls the A09 method FundManager.release(reservation_id, reason) whose signature is
release(self, reservation_id: str, reason: str = "") -> bool and whose docstring says it returns False when the
reservation_id is not found ("Idempotent") (capital/fund_manager.py:637-643). _handle_placement_failure ignores the
return value (:4452). A09 owns release semantics (call site only).
Check (P2 CHECK A): CONFIRMED — fund_manager.py:637-643 (docstring also lists CapitalInvariantViolation as raised, :645-646; caught at :4453-4454).

P2-S073 FACT. The ordering cancel -> trade status -> release means that a reservation is released whether or not the
broker cancel succeeded: _cancel_broker_orders never raises and does not report its result back (P2-S076), and
_handle_placement_failure does not condition steps (4)-(5) on the cancel outcome (:4440-4454). INTERPRETATION: on the
persist / registration / soft routes, a failed cancel leaves a possibly live broker entry whose trade row is FAILED and
whose reservation is released; recovery would depend on other components (reconciler; A12) and on the CRITICAL log tag
(P2-S076). Runtime occurrence: UNKNOWN / NOT ESTABLISHED.
Check (P2 CHECK A): CONFIRMED — INTERPRETATION labelled; runtime UNKNOWN stated.

P2-S074 FACT. Callers of _handle_placement_failure (all in place(); grep of "_handle_placement_failure(" in
orders/order_placer.py; no caller outside this file in non-test code): pre-submission routes recorded by P1 —
:1030 (link_signal_trade failure, broker_order_ids=()), :1055 (OP-LM1 kill switch), :1092 (EOD entry cutoff,
final_status="REJECTED"), :1186 (slippage guard, final_status="REJECTED", suppress_alert=True), :1254 (price drift,
final_status="REJECTED_PRICE_DRIFT", symbol not passed), :1300 (liquidity, final_status="CANCELLED"); submission-side
routes recorded in section 5 — :1340, :1391 (REJECTED), :1399, :1416, :1472, :1498, :1517, :1539, :1727. (:1505 is a
comment, not a call.)
Check (P2 CHECK A): CONFIRMED — grep "_handle_placement_failure(": :1030, :1055, :1092, :1186, :1254, :1300, :1340, :1391, :1399, :1416, :1472, :1498, :1505 (comment), :1517, :1539, :1727; no caller outside order_placer.py in non-test code. Arguments at :1092, :1186, :1254, :1300 verified.

P2-S075 FACT. _resolve_adapter() returns getattr(self._engine, "_co", None)._adapter if present, else
getattr(getattr(self._engine, "_limit", None), "_adapter", None) (:4568-4574). It reads private attributes of the
engine and protocol objects. Its only caller is _cancel_oco_siblings (:4501). _cancel_broker_orders duplicates the same
lookup inline rather than calling it (:4590-4595). Neither uses self._adapter (the broker_adapter injected into
OrderPlacer, :662).
Check (P2 CHECK A): CONFIRMED — :4568-4574; sole caller :4501; inline duplicate :4590-4595; self._adapter :662.

P2-S076 FACT. _cancel_broker_orders(broker_order_ids, reason) (:4576-4635): if no adapter is reachable, logs CRITICAL
"order_placer.cancel_no_adapter CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" and returns (:4596-4605). Otherwise for
each ID it calls adapter.cancel_order(bid) — no variety argument, so the adapter default variety="regular" applies
(broker/zerodha_adapter.py:1021-1025) — and: on exception logs CRITICAL "order_placer.cancel_raised
CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" and continues (:4608-4620); on a result whose success is falsy logs
CRITICAL "order_placer.cancel_rejected CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED" (:4622-4630); else INFO
"order_placer.cancel_ok" (:4631-4635). It never raises and returns None. The adapter docstring states cancel_order
"does not raise on kite-level rejection (returns success=False instead). State machine transition is the CALLER's
responsibility after inspecting the result" (zerodha_adapter.py:1026-1030); _cancel_broker_orders performs no state
transition and no orders-row update (absent; :4607-4635). A04 owns cancel_order.
Check (P2 CHECK A): CONFIRMED — :4576-4635; zerodha_adapter.py:1021-1030.

P2-S077 FACT. For a CO_PLUS_TGT entry (variety "co"), the entry-failure cancel path calls cancel_order without
variety="co" (:4609), while the adapter docstring states the variety parameter exists "so callers can cancel CO bracket
orders (variety="co")" (zerodha_adapter.py:1031-1033) and _cancel_oco_siblings passes variety (:4531). INTERPRETATION:
with the committed wiring the CO entry is not reached (P2-S033), so this is latent; broker behaviour for a "regular"
cancel of a CO order is UNKNOWN / NOT ESTABLISHED (A04).
Check (P2 CHECK A): CONFIRMED — :4609 vs :4531; adapter docstring :1031-1033. INTERPRETATION labelled.

P2-S078 FACT. _cancel_oco_siblings (:4468-4566) is called only from _handle_exit_fill (:2434, enclosing method
_handle_exit_fill at :2275). The entry route (place() and _handle_placement_failure) does not reach it. Exit-only:
pointer to A11 (section 12); not studied.
Check (P2 CHECK A): CONFIRMED — Only call :2434, inside _handle_exit_fill (def :2275). Open point 9.

P2-S079 FACT. Other callers of _cancel_broker_orders outside the entry-failure route are in exit-side methods
(:2608, :2753, :2776, :3038, :3267, :3698, :3856) (grep). Pointers only (A11); not studied. Observed in passing for A11:
the call at :3267 (inside _place_co_tgt_exit, :3128) passes one argument, self._cancel_broker_orders(broker_ids_to_cancel),
while the signature requires broker_order_ids and reason (:4576-4580). Not investigated further here (A11).
Check (P2 CHECK A): CONFIRMED — Open point 7. Enclosing methods: :2608 _persist_sl_only_protected (:2554); :2753, :2776 retry_tgt_for_trade (:2660); :3038 _place_limit_triple_exits (:2825); :3267 _place_co_tgt_exit (:3128); :3698 _retry_limit_triple_exits (:3491); :3856 _cancel_trade_resting_exits (:3831, called from _emergency_market_exit :3879). All exit-side.

P2-M01 FACT (intent text vs code). _handle_placement_failure's docstring says "Cancellation is first because once we've
decided to roll back, leaving live orders at the broker is the worst outcome" (order_placer.py:4406-4408), but the body runs
log_exception (:4422) and the notifier.send "ORDER REJECTED" alert (:4425-4437, a notifier call whose exceptions are
swallowed) before the broker cancel (:4440-4445). The draft records the step order (P2-S069) and quotes the docstring
(P2-S068) but does not record the divergence; for the AUDIT list (P2-S130). Whether the notifier call can delay the cancel
is UNKNOWN / NOT ESTABLISHED (notifier implementation outside A10).
(added at check: P2 CHECK section B)

P2-M05 FACT. The MIS-blocklist condition in _handle_placement_failure step (6) is not described: is_mis_block_rejection
(core/mis_blocklist.py:38-55) returns True when the lower-cased text of str(exc) plus the exception context's
rejection_reason / reason / message contains "mis orders are currently blocked" (:35). Step (6) is evaluated on every
route that passes symbol, whatever final_status, and is skipped where symbol is "" (P2-S070). main.py:3055-3059 constructs
the shared MisLearnedBlocklist and :3085 passes it (A01 call site). The blocklist's later reader is the screener (A07;
pointer).
(added at check: P2 CHECK section B)

P2-M07 FACT. Alert coverage by route is not stated: the BrokerTimeoutError route (:1433-1465) and the uncaught
non-BrokerError route (P2-S054, P2-M04) send no Telegram alert (no _handle_placement_failure, no notifier call; CRITICAL
log only on the timeout route, nothing from place() on the uncaught route), while every route through
_handle_placement_failure sends "ORDER REJECTED" unless suppress_alert (P2-S069, P2-S070). What the caller (A06) alerts:
outside P2.
(added at check: P2 CHECK section B)

## 7. OrderManager writes (orders/order_manager.py)

A03 owns the schema and StateStore; tables and columns are named only.

P2-S080 FACT. OrderInsertSpec is a frozen dataclass with broker_order_id, leg, transaction_type, order_type, product,
variety, qty_requested (no defaults) and price=0.0, trigger_price=0.0, leg_index=0 (order_manager.py:66-83).
Check (P2 CHECK A): CONFIRMED — order_manager.py:66-83.

P2-S081 FACT. OrderManager.__init__(state_store, logger, bus=None) stores them and, if bus is not None, subscribes
self._on_order_status_changed to OrderStatusChanged (order_manager.py:124-144). main.py:3046-3050 constructs it with
bus=event_bus (A01 call site). The handler (:148-171) calls update_order_status for the broker-reported snapshot and
swallows exceptions; it is the A04-fed orders-row status writer (P3 records the entry-side consequences).
Check (P2 CHECK A): CONFIRMED — :124-144, :148-171; main.py:3046-3050.

P2-S082 FACT. create_trade (order_manager.py:175-270) assigns trade_id = new_trade_id() ("trd_" + uuid4 hex,
core/ids.py:55-57), takes now = now_ist().isoformat(), and in one self._store.transaction() executes one INSERT INTO
trades with columns trade_id, signal_id, symbol, direction, strategy, sector, qty_planned, qty_filled (literal 0),
entry_target_price, entry_actual_price (NULL), sl_initial, tgt_initial, margin_reserved, risk_amount, created_at,
updated_at, status (literal 'PENDING_FILL'), entry_mode (literal 'FULL'), order_protocol, recovered_flag (literal 0),
reservation_id, mode, tolerance_fraction_used, tolerance_source, ten sizing-audit columns from sizing_breakdown
(tier_multiplier_mode, tier_weight_applied, perf_weight_applied, flat_value_rs_used, qty_by_risk, qty_by_capital,
qty_by_concentration, qty_by_flat, binding_constraint, actual_position_value_rs; order_manager.py:224-227, values
:256-259; NULL when absent), and tgt_risk_reward_applied (:208-262). It
logs INFO "trade_created" (:263-269) and returns trade_id (:270). It performs no validation of its inputs and catches
no exception (absent; :175-270): a DB error propagates to place() at :996, which has no handler around that call
(P1 scope for the consequence).
(corrected at check: P2 CHECK A, P2-S082; D1)
Check (P2 CHECK A): CORRECTED — The sizing-audit columns from sizing_breakdown are TEN, not nine: tier_multiplier_mode, tier_weight_applied, perf_weight_applied, flat_value_rs_used, qty_by_risk, qty_by_capital, qty_by_concentration, qty_by_flat, binding_constraint, actual_position_value_rs (order_manager.py:224-227; values :256-259). FACT. Everything else confirmed (:208-270; ids.py:55-57; no try).
Draft wording:
> P2-S082 FACT. create_trade (order_manager.py:175-270) assigns trade_id = new_trade_id() ("trd_" + uuid4 hex,
> core/ids.py:55-57), takes now = now_ist().isoformat(), and in one self._store.transaction() executes one INSERT INTO
> trades with columns trade_id, signal_id, symbol, direction, strategy, sector, qty_planned, qty_filled (literal 0),
> entry_target_price, entry_actual_price (NULL), sl_initial, tgt_initial, margin_reserved, risk_amount, created_at,
> updated_at, status (literal 'PENDING_FILL'), entry_mode (literal 'FULL'), order_protocol, recovered_flag (literal 0),
> reservation_id, mode, tolerance_fraction_used, tolerance_source, nine sizing-audit columns from sizing_breakdown
> (tier_multiplier_mode ... actual_position_value_rs; NULL when absent), and tgt_risk_reward_applied (:208-262). It
> logs INFO "trade_created" (:263-269) and returns trade_id (:270). It performs no validation of its inputs and catches
> no exception (absent; :175-270): a DB error propagates to place() at :996, which has no handler around that call
> (P1 scope for the consequence).

P2-S083 FACT. StateStore.transaction() issues BEGIN IMMEDIATE, yields a cursor, COMMITs on normal exit and ROLLBACKs
on any exception; nested transactions are not supported (core/state_store.py:506-536; A03). Each OrderManager write
method opens its own transaction (create_trade :211; insert_order :309; insert_orders_atomic :361;
update_trade_status :712; link_signal_trade :720).
Check (P2 CHECK A): CONFIRMED — state_store.py:506-536; :211, :309, :361, :712, :720.

P2-S084 FACT. insert_order (order_manager.py:289-337) inserts one orders row: order_id=broker_order_id, trade_id, leg,
leg_index, transaction_type, order_type, product, variety, qty_requested, price (NULL unless > 0), trigger_price (NULL
unless > 0), status literal 'PENDING', qty_filled 0, avg_fill_price NULL, placed_at=now, updated_at=now. It is not
called on the entry route: its callers are order_placer.py:3965 (inside _emergency_market_exit, A11) and
orders/order_reconciler.py:3095, :3339, :4584 (A12) (git grep, non-test). Pointer only.
Check (P2 CHECK A): CONFIRMED — :289-337; git grep callers order_placer.py:3965, order_reconciler.py:3095, :3339, :4584.

P2-S085 FACT. insert_orders_atomic(trade_id, order_specs) (order_manager.py:339-391): returns without writing if
order_specs is empty (:358-359); otherwise takes one now and, inside one transaction, executes one INSERT INTO orders
per spec with the same columns and literals as insert_order (status 'PENDING', qty_filled 0, avg_fill_price NULL,
placed_at = updated_at = now; price / trigger_price NULL unless > 0) (:360-391). Any exception rolls back every row
and propagates (docstring :347-349; StateStore behaviour P2-S083). No exception is caught in the method.
Check (P2 CHECK A): CONFIRMED — :339-391.

P2-S086 FACT. _persist_entry_orders (order_placer.py:4637-4706) builds the specs: it raises RuntimeError("OrderPlacer
requires product_resolver") if self._product_resolver is None (:4659-4660); product =
self._product_resolver.resolve(intent) (:4661); co_variety = "co" if result.order_protocol == "CO_PLUS_TGT" else
"regular" (:4662). If result.entry_broker_order_id is non-empty it appends OrderInsertSpec(broker_order_id=entry ID,
leg="ENTRY", transaction_type=side, order_type="SL" if CO_PLUS_TGT else "LIMIT", product, variety=co_variety,
qty_requested=qty) (:4666-4675); SL and TGT specs follow only for non-empty sl_/tgt_broker_order_id (:4680-4701;
always empty at the baseline, P2-S063). It then calls self._om.insert_orders_atomic(trade_id, specs) (:4706). All
exceptions propagate to place() (:4653-4654 docstring; no try in the body).
Check (P2 CHECK A): CONFIRMED — order_placer.py:4637-4706.

P2-S087 FACT. Fields not passed by _persist_entry_orders: price and trigger_price (so both are stored NULL for the
entry row, including the LIMIT price and the CO trigger) and leg_index (0) (:4667-4675 vs OrderInsertSpec defaults
:81-83 and the NULL rule :387-388). The schema comments describe price as "LIMIT price; null for MARKET" and
trigger_price as "SL/SL-M trigger" (core/schema.sql:331-332). INTERPRETATION: the entry orders row does not record the
price sent to the broker.
Check (P2 CHECK A): CONFIRMED — :4667-4675; OrderInsertSpec :81-83; :387-388; schema.sql:331-332 (and :325 "Order parameters as sent to broker").

P2-S088 FACT. The entry orders row's order_type is derived from result.order_protocol only: "LIMIT" for LIMIT_TRIPLE
(:4671). When place() was called with entry_order_type="MARKET" (the retest route; P1 scope), the broker order was
placed as MARKET with price 0.0 (order_protocol_limit.py:210-216), but the row records order_type "LIMIT"
(order_placer.py:4671). The leg is "ENTRY" for a CO entry too; the schema permits a "CO" leg value described as the
"CO-bracket entry leg (order_protocol_co)" (core/schema.sql:320-322); _persist_entry_orders never writes "CO" (:4669).
Check (P2 CHECK A): CONFIRMED — :4669, :4671; order_protocol_limit.py:210-216; schema.sql:320-322.

P2-S089 FACT. The product stored is self._product_resolver.resolve(intent) computed in OrderPlacer (:4661), not a
value returned by the adapter. The adapter's PlacedOrder carries its own product field ("broker code e.g. MIS",
broker/zerodha_adapter.py:149), which A10 does not read (the protocols return only broker_order_id and
internal_order_id in EntryResult; P2-S030, P2-S042). The adapter-side intent handling (force_intraday_only coercion
noted at zerodha_adapter.py:571-584) is A04's. INTERPRETATION: if the adapter resolved a different product from the
one OrderPlacer resolves, the orders row would not reflect the broker product; whether that can happen is for A04 /
the AUDIT. Runtime UNKNOWN / NOT ESTABLISHED.
Check (P2 CHECK A): CONFIRMED — :4661; zerodha_adapter.py:149, :571-584. INTERPRETATION and UNKNOWN labelled.

P2-S090 FACT. placed_at on the entry row is the time of the DB insert (now_ist() inside insert_orders_atomic,
order_manager.py:360), taken after the broker call returned, not a broker timestamp (:4706 runs after :1345-1356).
Check (P2 CHECK A): CONFIRMED — order_manager.py:360.

P2-S091 FACT. Write order on the entry route (direction question 22). Sequence: (1) trades row INSERT
status 'PENDING_FILL' (order_placer.py:996; order_manager.py:236); (2) signals.trade_id UPDATE (:1028;
order_manager.py:718-724); (3) trades status UPDATE 'PENDING' (non-fatal) (:1065); (4) broker submission
(:1345-1356 -> protocol place_order); (5) orders row INSERT for the entry (:1525 -> :4706); (6) _fill_map insert and
order_monitor.track (:1588-1621). No intent or "about to submit" record is written to the orders table before (4);
the only durable pre-submission record is the trades row (status PENDING/PENDING_FILL) with qty_planned and
entry_target_price and no broker order ID (order_manager.py:214-244 has no broker-ID column).
Check (P2 CHECK A): CONFIRMED — Sequence verified; trades table has no broker-ID column (state_store.py:1238 derives entry_broker_order_id from orders by join).

P2-S092 FACT / INTERPRETATION. Code paths on which a broker order can exist without a local orders row (runtime
occurrence UNKNOWN / NOT ESTABLISHED for each): (a) the window between (4) and (5) on every successful placement
(INTERPRETATION: a crash or a fill in that window finds no orders row); (b) BrokerTimeoutError (P2-S052): no orders
row is ever written by place(); recovery is queue-based (A12); (c) persist failure (P2-S058): the INSERT rolled back,
the cancel is best effort; if it fails, the live order has no row (CRITICAL "CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED"
logged); (d) an adapter that submitted an order but raised, or returned an empty broker_order_id (P2-S029/P2-S041),
would leave an order without a row and without a cancel (adapter behaviour is A04's; whether it can occur is UNKNOWN /
NOT ESTABLISHED); (e) a non-BrokerError raised after submission inside the adapter (P2-S054): no row, no cancel, no
failure handling. Also: the orders row is keyed by broker order ID only; internal_order_id is not stored
(order_manager.py:14-16, :305-306).
Check (P2 CHECK A): CONFIRMED — Open point 5. Additions: (f) on a 429 or 16388 retry, if the earlier attempt had in fact created a broker order (premise UNKNOWN, P2-S102 / P2-S118), that order gets no row and no cancel, because only the final result is persisted (:1345 loop; :1525). (c) nuance: when product_resolver is None the RuntimeError (:4659-4660) precedes any INSERT (no row, nothing to roll back).

P2-S093 FACT / INTERPRETATION. Code paths on which local state claims more than the broker has: (a) the trades row
is 'PENDING' before submission (:1065), so a trade in 'PENDING' with no orders row is the normal state between (3)
and (5), and remains if place() exits via a non-BrokerError exception (P2-S054); (b) after a successful cancel on the
persist / registration / soft routes the trades row is FAILED; on the soft route no orders row exists (it raises at :1521
before _persist_entry_orders at :1525) and on the persist route the INSERT is rolled back or never made, so only the
registration-failure route (:1676-1731) leaves the inserted 'PENDING' entry orders row beside a FAILED trade, unless
another component updates it (P2-S071); (c) an orders row with status
'PENDING' is written only after the adapter returned a non-empty broker_order_id (:4666), so A10 writes no orders row
claiming submission without a broker call. Runtime occurrence: UNKNOWN / NOT ESTABLISHED.
(corrected at check: P2 CHECK A, P2-S093; D5)
Check (P2 CHECK A): CORRECTED — Part (b) is wrong for the soft route: it raises at :1521 before _persist_entry_orders (:1525), so no orders row exists; on the persist route the INSERT is rolled back or never made. Only the registration-failure route (:1676-1731) leaves the inserted 'PENDING' entry row beside a FAILED trade. FACT. Parts (a) and (c) confirmed.
Draft wording:
> P2-S093 FACT / INTERPRETATION. Code paths on which local state claims more than the broker has: (a) the trades row
> is 'PENDING' before submission (:1065), so a trade in 'PENDING' with no orders row is the normal state between (3)
> and (5), and remains if place() exits via a non-BrokerError exception (P2-S054); (b) after a successful cancel on the
> persist / registration / soft routes the trades row is FAILED but, on the registration and soft routes, the orders row
> inserted at (5) keeps status 'PENDING' unless another component updates it (P2-S071); (c) an orders row with status
> 'PENDING' is written only after the adapter returned a non-empty broker_order_id (:4666), so A10 writes no orders row
> claiming submission without a broker call. Runtime occurrence: UNKNOWN / NOT ESTABLISHED.

P2-S094 FACT. A duplicate broker_order_id INSERT would violate the orders primary key (order_id TEXT PRIMARY KEY,
core/schema.sql:316) and raise inside insert_orders_atomic, taking the persist-failure route including hard_kill
(P2-S058). Whether the broker can return a duplicate ID is UNKNOWN / NOT ESTABLISHED.
Check (P2 CHECK A): CONFIRMED — schema.sql:316; persist route :1524-1561.

P2-M06 FACT. The entry orders row is inserted with status literal 'PENDING' (order_manager.py:377), while the adapter's
own contract says a successful live place_order leaves its internal order "SUBMITTED" (ZA7, zerodha_adapter.py:22-23;
PlacedOrder.status "SUBMITTED" | "PENDING" (paper), :150). A10 does not read PlacedOrder.status (P2-S098), so the row's
first status does not reflect the acknowledged state; later updates come from the A04-fed OrderStatusChanged handler
(P2-S081). Relevant to open point 6 and A03 P-06 (stored vocabulary; owner field names A10 for the placer). For the AUDIT
list (P2-S128).
(added at check: P2 CHECK section B)

## 8. Adapter contract and duplicate submission

Entry submission call sites (A04 owns broker/zerodha_adapter.py; cited by signature, docstring and raised exceptions):
P2-S095 FACT. The place_order calls in the A10 files are: order_protocol_co.py:123 (CO entry, execute), :200
(place_exits, A11); order_protocol_limit.py:211 (LIMIT entry, execute), :382 and :466 (place_exits, A11), :580
(place_tgt_only, A11); order_placer.py:3929 (grep "place_order(" over orders/order_placer.py, order_manager.py,
full_entry_engine.py, entry_engine.py and the two protocol files). The call at order_placer.py:3929 is inside
_emergency_market_exit (method starts :3860) and places a closing order with tag truncate_tag_for_broker(f"EXIT_{trade_id}")
(:3936): exit-only, pointer to A11. The entry submissions are therefore exactly two: order_protocol_co.py:123 and
order_protocol_limit.py:211.
Check (P2 CHECK A): CONFIRMED — grep over the six files: co :123, :200; limit :211, :382, :466, :580; order_placer.py:3929 only. _emergency_market_exit def :3860, tag :3936. Open point 9.

P2-S096 FACT. Adapter signature: place_order(self, symbol: str, side: str, qty: int, price: float, order_type: str,
intent: str, tag: Optional[str] = None, trigger_price: float = 0.0, variety: str = "regular",
market_protection: Optional[float] = None) -> PlacedOrder (broker/zerodha_adapter.py:494-506). Docstring: "Validates
inputs, acquires rate limit token, resolves product code, registers with state machine, calls kite, transitions state"
(:510-511); price "> 0 for LIMIT/SL; may be 0 for MARKET" (:517); trigger_price "required > 0 for SL/SL-M" (:521);
variety "default "regular"; "co" for CO orders" (:522); market_protection None omits the field (:523-534). Returns
"PlacedOrder with internal_order_id and broker_order_id" (:536-537). Raises ValueError (invalid inputs, ZA13),
ProductNotSupportedError (ZA4), BrokerAuthError and BrokerTimeoutError (ZA5), OrderRejectedError ("kite rejected the
order", ZA5), BrokerError ("any other kite error", ZA5) (:539-545). PlacedOrder fields: internal_order_id ("ord_<hex32>"),
broker_order_id, symbol, side, qty, price, order_type, product, status ("SUBMITTED" | "PENDING" (paper)), ts,
trigger_price, variety (zerodha_adapter.py:141-153).
Check (P2 CHECK A): CONFIRMED — zerodha_adapter.py:494-545, :141-153. Note: the docstring's Raises list omits BrokerRateLimit429Error and BrokerRateLimitError, both of which place() handles (:1403, :1466); A04's docstring.

P2-S097 FACT. Arguments A10 passes, by call: CO entry — symbol, side, qty, price=entry_price, order_type="SL",
intent, tag=trade_id[:16], trigger_price=sl_price, variety="co" (P2-S027). LIMIT entry — symbol, side, qty,
price=entry_price (0.0 for MARKET), order_type=entry_order_type ("LIMIT" default, "MARKET" on the retest route), intent,
tag=trade_id[:16]; trigger_price, variety and market_protection omitted (P2-S039). A10 applies no rounding or tick snap
to any price before the call (comment order_placer.py:928-931: "the adapter is now the sole snap point"); the snap is
A04's (A04 OA-37 at the interface; A09 PD-13).
Check (P2 CHECK A): CONFIRMED — :928-931.

P2-S098 FACT. Return contract A10 relies on: only PlacedOrder.broker_order_id (truthiness checked; copied to
EntryResult.entry_broker_order_id) and PlacedOrder.internal_order_id (copied without check to entry_internal_id)
(order_protocol_co.py:138, :158, :161; order_protocol_limit.py:224, :241, :244). PlacedOrder.price, trigger_price,
product, status, variety and ts are not read by A10 (absent reads in the protocols and in place()). A non-empty but
meaningless broker_order_id string would pass the check (A04 OA-17 records the adapter's str() of the order id; A04's).
Check (P2 CHECK A): CONFIRMED — co :138, :158, :161; limit :224, :241, :244.

P2-S099 FACT. Exception contract A10 relies on: the protocols re-raise BrokerError unchanged and let every other
exception through (P2-S028, P2-S041); place() distinguishes OrderRejectedError with context["kite_status_code"] == 16388,
BrokerRateLimit429Error, BrokerTimeoutError and other BrokerError (P2-S050 to P2-S053). The ZA6 docstring lists
kite_status_code among the OrderRejectedError context keys (zerodha_adapter.py:20-21); the value is set from the SDK
exception's code attribute (zerodha_adapter.py:316; A04's implementation). Whether that attribute ever carries 16388 is
the subject of A04 OA-04 (inherited; P2-S050). OPEN QUESTION (A10 side of OA-04): whether the 16388 branches at
order_placer.py:1361 and :1378 are reachable at runtime; UNKNOWN / NOT ESTABLISHED from static evidence in A10's files.
Check (P2 CHECK A): CONFIRMED — Open point 4. ZA6 :20-21; :316. Minor: :316 is adapter implementation (beyond signature/docstring); acceptable as a one-line pointer, or cite it through A04 OA-04. OPEN QUESTION stated.

P2-S100 FACT. BrokerTimeoutError's own docstring says "Caller should apply the G7 backoff sequence (1s / 5s / 30s /
soft_kill)" (core/exceptions.py:215-221); place() instead marks the trade UNKNOWN_IN_FLIGHT and re-raises with no retry
or backoff (P2-S052). Intent text vs code; for the AUDIT (A04 RL-01 is the inherited item on the G7 ladder).
Check (P2 CHECK A): CONFIRMED — exceptions.py:215-221 (text at :218).

Duplicate submission (direction question 14):
P2-S101 FACT. A10 code paths that call the adapter's place_order a second time for the same trade_id within one
place() call: (a) the FIX-072 16388 retry (one extra execute; order_placer.py:1361-1377); (b) the BL-19 429 retries (up
to max_placer_retries extra executes; :1403-1432). Each re-execution calls the protocol execute again with the same
arguments and therefore the same broker tag trade_id[:16] (P2-S049). No other path in place() re-invokes the engine:
BrokerTimeoutError, other OrderRejectedError and other BrokerError are single attempt (:1397-1402, :1433-1475).
Check (P2 CHECK A): CONFIRMED — :1361-1377, :1403-1432, :1397-1402, :1433-1475. Open point 3.

P2-S102 FACT / INTERPRETATION. Duplicate-safety of (a) and (b) rests on the premise that the previous attempt created
no broker order: for (a) the broker rejected it (16388 classified as a rejection, OrderRejectedError); for (b) the
docstring states "a 429 raises pre-placement, so a re-executed ENTRY-only protocol places nothing twice"
(order_placer.py:108-113), and BrokerRateLimit429Error's docstring says "we DID reach the broker and got a 429 back"
(core/exceptions.py:262-268). A10 performs no broker-side check (no order lookup by tag) before a retry (absent;
:1319-1432) and the adapter docstring states no idempotency or tag de-duplication for place_order (zerodha_adapter.py:507-545).
Whether a broker 429 or 16388 can accompany an accepted order is broker behaviour: UNKNOWN / NOT ESTABLISHED.
Check (P2 CHECK A): CONFIRMED — order_placer.py:108-113; exceptions.py:262-268; adapter docstring :507-545 has no idempotency statement.

P2-S103 FACT. The broker tag is the first 16 characters of the trade_id ("trd_" + 12 hex characters) (core/ids.py:55-57,
:104-124). The core/ids.py docstring states "Internal deduplication still uses the full trade_id" (:111-112). A10's
entry route does not use the tag for any de-duplication (no read of the tag in place() or the protocols). INTERPRETATION:
the tag is a traceability aid only on the A10 side.
Check (P2 CHECK A): CONFIRMED — ids.py:55-57, :104-124 (":111-112" docstring).

P2-S104 FACT. Across place() calls: place() creates a new trade_id for every call (order_manager.py:208), so A10 has no
mechanism of its own that would recognise a second place() call for the same signal_id as a duplicate (no signal_id
check against existing trades in :871-1763 — P1 records the pre-submission checks; the A06/A07 callers own signal-level
de-duplication). The FIX-069 re-queue that re-runs a signal after a client-side limit is A06's (A06 PQ-04, EV-05; A07
RP-01; inherited). Runtime occurrence of duplicate entries: UNKNOWN / NOT ESTABLISHED.
Check (P2 CHECK A): CONFIRMED — No signal-level duplicate check in :871-1306 (only create_trade :996, link :1028, status :1065 touch the DB).

P2-S105 FACT. After BrokerTimeoutError the trade is queued for the reconciler and place() re-raises (P2-S052); A10 does
not resubmit. Whether any later component resubmits an entry for that trade or signal is outside A10's files (A06 / A12;
A04 CS-08 records that main.py builds the reconciler without the order placer; inherited). Runtime: UNKNOWN / NOT
ESTABLISHED.
Check (P2 CHECK A): CONFIRMED — Reconciler reader order_reconciler.py:4179, :4261.

P2-S106 FACT. Kill-switch interaction with retries: the pre-submit kill-switch check runs at the top of every loop
iteration (P2-S048), so a kill activated during a 429 or 16388 retry stops the next submission.
Check (P2 CHECK A): CONFIRMED — :1335 inside the loop.

## 9. Configuration keys read in scope

A02 owns the definitions. Committed value, code-effective value and production-effective value are kept apart;
production-effective values are UNKNOWN / NOT ESTABLISHED throughout (no VM evidence in this study).

P2-S107 FACT. broker_limits.rate_limit_backoff.max_placer_retries — committed 3 (config/broker_limits.yaml:38); model
default 3 with validator >= 0 (core/config_loader.py:2205, :2226-2233); the block itself defaults to
RateLimitBackoffConfig() if omitted (:2254-2256). Read path: main.py:3073 passes app_config.broker_limits.rate_limit_backoff
to OrderPlacer; OrderPlacer falls back to RateLimitBackoffConfig() if None (order_placer.py:626-628); read at
order_placer.py:1316. Code-effective value on the committed files: 3, i.e. up to 4 engine executions (P2-S047). The
other fields of the block (initial_delay_sec, max_delay_sec, multiplier, jitter_sec) are not read in P2 scope (A04's
adapter uses them).
Check (P2 CHECK A): CONFIRMED — broker_limits.yaml:38; config_loader.py:2205, :2226-2233, :2254-2256.

P2-S108 FACT. system.smart_tgt.enabled — committed true (config/system_config.yaml:642); required field with no default
(core/config_loader.py:1687; :1686 is `model_config = ConfigDict(extra="forbid")`). Read in P2 scope only for the ORDER PLACED alert's smart_on flag via
getattr(self._smart_tgt_config, "enabled", False) (order_placer.py:1746-1750); main.py:3072 passes
app_config.system.smart_tgt. (A02 K-28 records that the switch reaches no acting consumer; inherited; the acting side is
A11's.)
(corrected at check: P2 CHECK A, P2-S108; D1)
Check (P2 CHECK A): CORRECTED — The required field `enabled: bool` is at core/config_loader.py:1687; :1686 is `model_config = ConfigDict(extra="forbid")`. FACT. Rest confirmed (system_config.yaml:642; order_placer.py:1746-1750; main.py:3072).
Draft wording:
> P2-S108 FACT. system.smart_tgt.enabled — committed true (config/system_config.yaml:642); required field with no default
> (core/config_loader.py:1686). Read in P2 scope only for the ORDER PLACED alert's smart_on flag via
> getattr(self._smart_tgt_config, "enabled", False) (order_placer.py:1746-1750); main.py:3072 passes
> app_config.system.smart_tgt. (A02 K-28 records that the switch reaches no acting consumer; inherited; the acting side is
> A11's.)

P2-S109 FACT. system.capital.sl_limit_offset_pct — committed 0.005 (config/system_config.yaml:204); model default 0.005,
validator 0 <= v < 0.10 (core/config_loader.py:346, :357-362). main.py:3021 passes it to LimitTripleProtocol (stored at
order_protocol_limit.py:167; constructor default DEFAULT_SL_LIMIT_OFFSET_PCT = 0.005, orders/price_math.py:159). Not read
by the entry execute; used only by the exit legs (A11). Recorded because it is the only configuration value injected
into an A10 protocol constructor.
Check (P2 CHECK A): CONFIRMED — system_config.yaml:204; config_loader.py:346, :357-362; main.py:3021.

P2-S110 FACT. Protocol choice has no configuration key: OrderPlacer.default_order_protocol (code default
"LIMIT_TRIPLE", order_placer.py:572) and FullEntryEngine.default_protocol (code default "LIMIT_TRIPLE",
full_entry_engine.py:61) are not passed by main.py (P2-S012, P2-S016), and the strategy key order_protocol is not read
(P2-S018). Code-effective protocol for every entry on the committed wiring: "LIMIT_TRIPLE".
Check (P2 CHECK A): CONFIRMED

P2-S111 FACT. No other configuration key is read inside the P2 scope (orders/entry_engine.py, orders/full_entry_engine.py,
the two protocol execute methods, order_placer.py:1307-1763 and :4391-4706, order_manager.py:66-391). Keys used by the
adapter during place_order (for example force_intraday_only, delivery_enabled, the product map, tick data) are A04's /
A02's; keys read in place() before L1307 (for example entry_gate.min_effective_rr, slippage settings, market windows)
are P1's.
Check (P2 CHECK A): CONFIRMED

P2-S112 FACT. Non-key constants in scope that affect behaviour: the 16-character broker tag limit (core/ids.py:124);
the literal kite code 16388 (order_placer.py:1361, :1378); the trade status literals 'PENDING_FILL'
(order_manager.py:236), "PENDING" (order_placer.py:1065), "UNKNOWN_IN_FLIGHT" (:1449), "FAILED" / "REJECTED" defaults
(:4398, :1393); the orders status literal 'PENDING' (order_manager.py:377).
Check (P2 CHECK A): CONFIRMED — order_manager.py:236, :377; order_placer.py:1065, :1449, :4398, :1393.

## 10. Inherited items in scope

Authority: direction Revision 1 section 5 (140 items). Each item keeps its original owner, ID, classification, status
and treatment; nothing below reclassifies or reopens it. The column "P2 statements" lists where this draft records
A10's side of the code facts the item touches. Item titles were read from the owning topic's AUDIT headings
(algocore_system main ac94171) only to locate the A10 side; no record was changed.

P2-S113 FACT. Items whose A10 side falls in P2 scope:
| Item (owner) | Subject as titled in the owner's AUDIT | P2 statements |
| A02 T-14 | strategy fields nothing reads, incl. order_protocol (OPEN QUESTION for A10) | P2-S016 to P2-S021, P2-S110 |
| A07 XS-19 | order_protocol and A07 (A04 OA-22's A07 side) | P2-S017, P2-S018 |
| A02 L-44 | consumers building models from code defaults (order_placer.py:626-628) | P2-S047, P2-S107 |
| A02 K-28 | smart_tgt.enabled reaches no acting consumer | P2-S065, P2-S108 |
| A04 CL-17 | no broker-adapter interface; callers bound to the Zerodha adapter | P2-S024, P2-S036 (protocols type-annotated ZerodhaAdapter, order_protocol_co.py:49, :80; order_protocol_limit.py:56, :155) |
| A04 OA-01 | unwrapped HTTP timeouts become plain BrokerError, not BrokerTimeoutError | P2-S052, P2-S053 (a plain BrokerError takes the FAILED + release route, not UNKNOWN_IN_FLIGHT) |
| A04 OA-04 | kite_status_code is an HTTP status while the placer tests 16388 | P2-S050, P2-S099 |
| A04 OA-07 | who repeats an action after a broker 429 | P2-S047, P2-S051, P2-S101, P2-S102 |
| A04 OA-08 | place_order marks FAILED on every SDK exception; UNKNOWN_IN_FLIGHT never entered (adapter side) | P2-S052 (trade-level UNKNOWN_IN_FLIGHT on BrokerTimeoutError only) |
| A04 OA-16 | protection band opt-in; MARKET requests leave without it | P2-S039 (the MARKET entry passes no market_protection) |
| A04 OA-17 | broker answers taken unchecked (str() of the order id) | P2-S029, P2-S041, P2-S098 |
| A04 OA-22 | cancel_order defaults to "regular" | P2-S076, P2-S077 |
| A04 OA-37 | adapter tick-snap rules (MATCH) | P2-S097 (A10 passes unrounded prices) |
| A04 RD-28 | margin cache lifetime; invalidate_margin_cache | P2-S050 |
| A04 CS-03 | callers answer the same adapter exceptions differently | P2-S050 to P2-S054, table after P2-S067 |
| A04 CS-05 | entry placement handles only BrokerError subclasses (ValueError, shutdown abort skip the failure path) | P2-S054 |
| A04 CS-07 | the placer's 16388 invalidation clears an empty cache | P2-S050 |
| A04 CS-08 | reconciler built without the order placer; timeout queue never read | P2-S052, P2-S105 |
| A04 CS-11 | the placer reaches the adapter by two routes, one via private attributes | P2-S075, P2-S076 |
| A04 RL-01 | no escalation of sustained 429s to soft kill | P2-S051, P2-S100 |
| A04 RL-02 | client-side bucket timeout vs broker 429 counted differently | P2-S051, P2-S053 (A10 side: 429 retried; BrokerRateLimitError single attempt, FAILED) |
| A04 MO-14 | the monitor's cancels pass no variety (UNKNOWN) | P2-S077 (A10's own entry-failure cancel also passes none) |
| A04 PR-08 | one order, two product resolutions; orders rows ignore PlacedOrder.product | P2-S089 |
| A04 PR-09 | variety and product never checked against each other (CO) | P2-S086, P2-S088 |
| A03 H-02 | TEXT primary keys accept NULL | P2-S086, P2-S094 (A10 writes an orders row only for a non-empty broker ID) |
| A03 H-10 | comments/defaults differing from DDL or writers | P2-S087, P2-S088 (entry row price/trigger NULL; order_type "LIMIT" for MARKET; leg "ENTRY" not "CO") |
| A03 P-09 | ENTRY-leg multiplicity | P2-S086 (one ENTRY spec per place() call) |
| A03 R-01 | OrderManager documented as sole owner of trades/orders SQL | P2-S082 to P2-S085 (A10's own writes go through OrderManager) |
| A06 EV-05 | two release calls for one reservation after a BrokerError from place() | P2-S069, P2-S072 (place() releases before re-raising; release returns False when absent, ignored) |
| A06 EV-12 | a broker 429 and a client-side limit take different processor branches (MATCH) | P2-S051, P2-S053 |
| A06 ET-07 | UNKNOWN incl. "a place() that declines without raising" | P2-S067 (no non-raising decline route in code) |
| A08 VO-04 | an ambiguous placement time-out never reaches the seam | P2-S052 |
| A08 RT-19 | non-finite prices on the V2 path passed to the placer | P2-S044 (no finiteness check in the protocols) |
| A08 RT-32 | retest values incl. the MARKET entry type reaching continue_from_retest | P2-S039, P2-S042, P2-S088 |
| A09 PD-13 | sizing on unrounded prices while the adapter snaps (UNKNOWN) | P2-S097 |
| A09 PD-14 | non-finite inputs not refused A09-side | P2-S044 |
| A09 RE-03 | delivery checks need the CNC ENTRY row written only after the broker answers | P2-S091 |
| A09 LR-07 | replay trusts the open-trade read (two ENTRY rows) | P2-S086 |
Check (P2 CHECK A): CONFIRMED — All 37 IDs exist in direction Revision 1 section 5 under the stated topic; titles match the owners' AUDIT headings. Two mappings missed: section C.

P2-S114 FACT. Items of section 5 not mapped above are outside P2's scope as far as this static read shows (pre-submission
checks, fill and lifecycle, exits, costs, monitor internals, capital lifecycle, signal pipeline), for example A04
CS-10, RL-04, PR-10, PR-11, CG-*; A04 MO-02/03/04/11/12/13/26 (P3); A09 PD-10 and the FL-*/LR-05 capital lifecycle
items (P3); A01, A05 and most A06/A07 items (P1/P5). This is a writer's scoping note, not a determination; P5 owns the
complete map.
Check (P2 CHECK A): CONFIRMED — Labelled as a writer's scoping note; IDs exist.

P2-S115 FACT. Section 5 A10-specific leads met in P2 scope: (1) A01's "whether place() can decline an entry without
raising and which exceptions the placer lets through" — code facts at P2-S054 and P2-S067; runtime answer UNKNOWN /
NOT ESTABLISHED. (2) A02's "order_protocol as a field with no non-test strategy-attribute reader" — confirmed as code
fact at P2-S018; caller-side behaviour P2-S016, P2-S019, P2-S110. The trailing_sl_* guard is not in P2 scope (A11/P5).
Check (P2 CHECK A): CONFIRMED — Direction section 5 leads, lines 299-300.

## 11. UNKNOWNs and points for the AUDIT (no ISSUE / MATCH)

UNKNOWN / NOT ESTABLISHED (static evidence cannot settle):
P2-S116 UNKNOWN / NOT ESTABLISHED. Which protocol production entries actually used, and on which code and wiring
(legacy texts claim 423/423 or 805/805 LIMIT_TRIPLE / variety regular; P2-S021).
Check (P2 CHECK A): CONFIRMED — UNKNOWN appropriate.
P2-S117 UNKNOWN / NOT ESTABLISHED. Whether the SDK exception's code attribute ever equals 16388, i.e. whether the FIX-072
branches run (P2-S050, P2-S099; A04 OA-04).
Check (P2 CHECK A): CONFIRMED — UNKNOWN appropriate.
P2-S118 UNKNOWN / NOT ESTABLISHED. Whether a broker 429 or a 16388 rejection can coexist with an accepted order (the
premise of retry duplicate-safety, P2-S102).
Check (P2 CHECK A): CONFIRMED — UNKNOWN appropriate.
P2-S119 UNKNOWN / NOT ESTABLISHED. Whether the adapter can raise a non-BrokerError after submission, or return an empty or
placeholder broker_order_id for a submitted order (P2-S054, P2-S092 (d)-(e); A04 OA-17).
Check (P2 CHECK A): CONFIRMED — UNKNOWN appropriate.
P2-S120 UNKNOWN / NOT ESTABLISHED. Whether any persist failure, registration failure, failed cancel, UNKNOWN_IN_FLIGHT
timeout or uncaught non-BrokerError ever occurred in production, and what the broker state was afterwards.
Check (P2 CHECK A): CONFIRMED — UNKNOWN appropriate.
P2-S121 UNKNOWN / NOT ESTABLISHED. Broker interpretation of a CO with order_type "SL", price=entry and trigger=sl
(P2-S032), and of a "regular" cancel of a CO order (P2-S077).
Check (P2 CHECK A): CONFIRMED — UNKNOWN appropriate.
P2-S122 UNKNOWN / NOT ESTABLISHED. Whether the adapter's resolved product ever differed from OrderPlacer's stored
product (P2-S089; A04 PR-08).
Check (P2 CHECK A): CONFIRMED — UNKNOWN appropriate.

Points for the AUDIT (descriptions only; no classification):
P2-S123 AUDIT POINT (INTERPRETATION; facts at the cited statements). Protocol selection: strategy-file order_protocol (13 of 16 CO_PLUS_TGT) has no effect; OrderPlacer default
LIMIT_TRIPLE always (P2-S016 to P2-S021); OP9 docstring says "determined by intent" while code does not branch on intent
(P2-S020); intent sources P8_P13 / FEE3 state per-strategy selection.
Check (P2 CHECK A): CONFIRMED — AUDIT POINT, no classification.
P2-S124 AUDIT POINT (INTERPRETATION; facts at the cited statements). Exceptions outside BrokerError (ValueError incl. unknown protocol, RateLimitAbortedError) leave place() with no
failure handling: trade stays PENDING, reservation held (P2-S054).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT; add P2-M04's two calls.
P2-S125 AUDIT POINT (INTERPRETATION; facts at the cited statements). Retry-loop comments claim protocol-side cancellation that the protocols no longer perform (P2-S055); 16388 and
429 share one attempt budget (P2-S056).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT; add P2-M02 and P2-M03.
P2-S126 AUDIT POINT (INTERPRETATION; facts at the cited statements). EntryEngine contract texts (EE3 soft failure; OPC4 TGT-after-CO; rejection_reason) vs code where no execute
returns success=False; the soft-failure branch in place() is unreachable with the baseline protocols (P2-S003, P2-S008 to
P2-S010, P2-S031, P2-S057).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S127 AUDIT POINT (INTERPRETATION; facts at the cited statements). Abstract execute signature lacks order_protocol and entry_order_type (P2-S006); CO execute ignores
entry_order_type, so a MARKET request through CO would be an SL-type CO at entry_price (P2-S025).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S128 AUDIT POINT (INTERPRETATION; facts at the cited statements). Entry orders row: price and trigger_price stored NULL; order_type "LIMIT" for a MARKET entry; leg "ENTRY" for a
CO entry; product resolved by OrderPlacer not the adapter; placed_at = DB insert time (P2-S087 to P2-S090).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT; see P2-M06 (row status 'PENDING' vs adapter "SUBMITTED").
P2-S129 AUDIT POINT (INTERPRETATION; facts at the cited statements). Durable intent before submission: only the trades row; no orders row until after the broker returns; windows in
which a broker order has no local row (P2-S091 to P2-S093).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S130 AUDIT POINT (INTERPRETATION; facts at the cited statements). _handle_placement_failure: releases the reservation regardless of cancel outcome; does not update the orders row;
alert always titled "ORDER REJECTED"; symbol omitted on three routes (alert "unknown", MIS blocklist skipped); signal_id
unused (P2-S068 to P2-S073).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT; add P2-M01.
P2-S131 AUDIT POINT (INTERPRETATION; facts at the cited statements). Entry-failure cancels pass no variety (P2-S076, P2-S077); adapter reached through protocol private attributes by
two duplicated lookups rather than self._adapter (P2-S075).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S132 AUDIT POINT (INTERPRETATION; facts at the cited statements). Persist-failure route fires hard_kill; registration-failure route does not, by design comment (P2-S058,
P2-S064); a missing kill switch on the persist route is silent (P2-S058).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S133 AUDIT POINT (INTERPRETATION; facts at the cited statements). Empty internal_order_id with a valid broker ID would silently skip fill tracking (P2-S062).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S134 AUDIT POINT (INTERPRETATION; facts at the cited statements). The "ORDER PLACED" alert fires on acceptance, not fill (P2-S066); the LIMIT protocol logs price=entry_price for a
MARKET order sent at 0.0 (P2-S042).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S135 AUDIT POINT (INTERPRETATION; facts at the cited statements). BrokerTimeoutError docstring prescribes G7 backoff; place() uses UNKNOWN_IN_FLIGHT and the reconciler queue
(P2-S052, P2-S100); A04 CS-08 states the queue's reader is not wired (inherited; A12 side).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S136 AUDIT POINT (INTERPRETATION; facts at the cited statements). No validation in the protocols of side, qty, price sign/finiteness, stop side or intent (P2-S044); reliance on
upstream (P1) and adapter (A04) checks.
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.
P2-S137 AUDIT POINT (INTERPRETATION; facts at the cited statements). _FillEntry.order_protocol taken from place()'s local value while other uses take result.order_protocol
(P2-S061).
Check (P2 CHECK A): CONFIRMED — AUDIT POINT.

## 12. Boundary pointers met (A04, A09, A11, A12, A13)

P2-S138 FACT. A04 (call and contract only): ZerodhaAdapter.place_order (broker/zerodha_adapter.py:494-546) from
order_protocol_co.py:123 and order_protocol_limit.py:211; cancel_order (zerodha_adapter.py:1021-1033) from
order_placer.py:4609; invalidate_margin_cache (zerodha_adapter.py:1668) from order_placer.py:1375; get_quote from
order_protocol_limit.py:256 (_circuit_limits, exit-only); OrderMonitor.track / untrack (broker/order_monitor.py:252) from
order_placer.py:1609, :1640, :1665, :1698; the exception classes in core/exceptions.py. Adapter internals (validation,
tick snap, product coercion, rate limiting, state machine) not studied.
Check (P2 CHECK A): CONFIRMED — Minor: OrderMonitor.untrack is at broker/order_monitor.py:484 (only track's :252 is cited).
P2-S139 FACT. A09 (call sites only): FundManager.release(reservation_id, reason) from order_placer.py:4452
(capital/fund_manager.py:637); the reservation held through the BrokerTimeoutError route (P2-S052); the prices
(entry_price, sl_price, tgt_price) and qty passed to the engine are consumed unchanged (P2-S049, P2-S097).
Check (P2 CHECK A): CONFIRMED
P2-S140 FACT. A11 (pointers only, Rama Q1 (b)): FullEntryEngine.place_deferred_exits (full_entry_engine.py:121-211) and
place_deferred_tgt_only (:213-236); CoPlusTgtProtocol.place_exits (order_protocol_co.py:169-255);
LimitTripleProtocol.place_exits (order_protocol_limit.py:270-525), place_tgt_only (:527-622), _circuit_limits
(:252-268), ExitLegsResult / TgtOnlyResult (:73-128); OrderPlacer._emergency_market_exit with its place_order at
order_placer.py:3929 and insert_order at :3965; _cancel_oco_siblings (:4468-4566, called from _handle_exit_fill :2434);
the exit-side _cancel_broker_orders callers (:2608, :2753, :2776, :3038, :3267, :3698, :3856), including the
one-argument call at :3267 noted at P2-S079; the SL/TGT blocks of place() registration (:1623-1675) if an EntryResult
ever carried exit legs (P2-S063). The protective-placement trigger after an entry fill is P3's to record.
Check (P2 CHECK A): CONFIRMED
P2-S141 FACT. A12 (pointers only): the timeout recovery queue written at order_placer.py:1457-1463 and its reconciler reader
(orders/order_reconciler.py, per the plan L4179; A04 CS-08); OrderManager.insert_order callers in
orders/order_reconciler.py:3095, :3339, :4584; reconciler as "backstop" for failed cancels (comments order_placer.py:4488-4489,
P2-S073).
Check (P2 CHECK A): CONFIRMED — order_reconciler.py:4179 (get_timeout_recovery_trades), :4261; order_placer.py:4488-4489.
P2-S142 FACT. A13 (call and consequence only): self._kill_switch.is_active("entry") at order_placer.py:1335 (pre-submit, every
loop iteration) and self._kill_switch.hard_kill(reason=..., triggered_by="order_placer.place") at :1545 on persist failure;
a hard_kill exception is logged and swallowed (:1552-1560). Kill-switch semantics not studied.
Check (P2 CHECK A): CONFIRMED — :1335, :1545, :1552-1560.
P2-S143 FACT. A03 (writes named only): trades INSERT (order_manager.py:212-262), trades status UPDATE (:712-716), signals
trade_id UPDATE (:721-724), orders INSERT (:363-391); StateStore.transaction (core/state_store.py:506-536); the
trades terminal-status trigger (core/schema.sql:291-300); the orders primary key (core/schema.sql:316).
Check (P2 CHECK A): CONFIRMED
P2-S144 FACT. A06 / A01 (call sites only): place() callers in signals/signal_processor.py (L1446, L2251, L2553 per the plan;
P1 records them); construction of the protocols, engine, OrderManager and OrderPlacer at main.py:3014-3087.
Check (P2 CHECK A): CONFIRMED — signal_processor.py:1446, :2251, :2553 verified as self._placer.place( calls.
