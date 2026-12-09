# A10 AUDIT PART AX — CHECKER REPORT

Draft checked: AUDIT_AX/A10_AUDIT_AX_DRAFT.md (263 lines), SHA-256 at start
ed9eab843882315722c35b159eca54c83513379364048aeb5f1fb4789a48fe0d (unchanged during the check). Check started 09-Dec-2026 18:24 IST.
Checker: a different helper from the writer. The draft was not edited.
Baselines: legacy trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read only, never run; `git status`
clean); algocore_system at 2a4391357ff594a36077670da774dae2d0ade8be (read only; clean). Static reading only; the four security
exclusions carried on every repository-wide `git grep`; no excluded file opened; no endpoint contacted. The legacy AGENTS.md text
met while reading was treated as a legacy document, not as an instruction. Scratch scripts were run with `python3 -I` on the
manifest, the draft and the register only (no legacy file run), kept outside the fieldwork tree and not kept (D-17).
Abbreviations as in the draft: OP = `orders/order_placer.py`; OR = `orders/order_reconciler.py`; SS = `core/state_store.py`;
FM = `capital/fund_manager.py`; MON = `broker/order_monitor.py`; LD = `docs/locked_decisions.yaml`; CL = `core/config_loader.py`.

## A. Verdicts (records AX-01 to AX-10; inline and pointer dispositions)
STATUS: DONE

### A.1 Records

#### AX-01 (A10-AP-24) — CORRECTED (three points; result, classification and counts unchanged)
Confirmed against the code:
- FACT: the timed-out trade goes only to an in-memory queue: OP L1433-L1465 (CRITICAL log L1438-L1447; best-effort
  `update_trade_status(trade_id, "UNKNOWN_IN_FLIGHT")` L1448-L1455, failure logged and swallowed; dict write under
  `_timeout_recovery_lock` L1457-L1463 with `{signal_id, reservation_id, symbol, added_at}`; `raise` L1465; no notifier call, no
  release, no orders row, no fill-map row, no `track()`); the queue is a plain dict created in `__init__` (OP L658-L659) with no
  persistence or rebuild code.
- FACT: nothing on the committed wiring reads it: the only non-test reader and remover are OR L4179 and OR L4261 (repository-wide
  `git grep`, tests and docs aside), both inside the prepass that runs only `if self._order_placer is not None` (OR L844-L845);
  `order_placer` defaults to `None` (OR L301) and its only assignment is OR L321; the only non-test construction, `main.py`
  L3124-L3139, passes no `order_placer=`; no setter or other assignment exists (`git grep "_order_placer"`).
- FACT: a restart empties it (a fresh process builds an empty dict at OP L658); the durable UNKNOWN_IN_FLIGHT trades row has no
  orders row, so `get_open_orders_for_rehydration` (SS L1041-L1078, orders rows only) cannot return it, and
  `get_orphaned_pending_trades` selects `t.status = 'PENDING'` only (SS L1080-L1110); the sub-case P5-M02 (status write failed,
  trade still PENDING, matched by the orphan query) is stated correctly.
- Conflicts recorded: the G7 docstring (`core/exceptions.py` L217-L218) and OP-LM2 (LD L648-L667, locked 2026-04-16; module copy
  OP L42-L44, "Every BrokerError ...", which literally covers `BrokerTimeoutError(BrokerError)`, exceptions L215). MATCH parts (i)
  and (ii) apply the A01 AUDIT section 1.6 rule correctly: the A2 design (dated 02-Jul-2026 in its own header,
  `docs/design/a2_timeout_retry_design_02jul2026.md` L3) states "order_placer itself does NOT retry (correct)" (L34),
  "BrokerTimeoutError ... NOT retry-safe" (L58) and "do NOT retry ... let the reconciler own it" (L77), and keeps the reservation
  ("FIX-068 (reservation retention — now honoured on both ends)", L98; test row 5, L130). FIX-068's dating 2026-05-16 is as A04
  CS-08 records it (A04 AUDIT L3119, for the OP L655-L657 comment and OR L301). OP-LM2 against the timeout route (P2-M02 (c)),
  left here by AS-03 (AS draft L344-L345), is held by part (ii): CONFIRMED.
- A08 VO-04's recovery side (Owner field "A10 (the recovery of an ambiguous placement, interface)", A08 AUDIT VO-04 block): held by
  part (iv) (no A10-reachable path resolves an ambiguous placement on the committed wiring), as AS-31's pointer expects: CONFIRMED.
- AX-01 (iv) and part AL's pointer for A04 CS-08 count the wiring fact once: AL disposes of CS-08 by a pointer that counts
  nothing in AL ("pointer: counted in part AX's record for A10-AP-24", AL draft L81; AL.6 L295), and AX-01 (iv) counts it. CONFIRMED.
  The writer's open point (2) is therefore already met by AL's draft (pending AL's own check).

Correction 1 (intent source for part (v); the (d) test's parenthesis): the draft says "the A2 design's 'until restart' concerns a
dead thread and names no restart path". NOT SUPPORTED as written: the A2 design names the start-up path, "`main.py:2712` runs a
synchronous `reconcile_once()` at startup ... Each cycle runs `_reconcile` → `_recover_in_flight_entries` ... — startup AND
mid-session" (L66), and section 5 expects a dead-thread case to be resolved at a restart ("stays `UNKNOWN_IN_FLIGHT` unprotected
until restart", L107). Corrected text for (5) and (d): "(5) Restart: A09's capital comments FM L1042-L1050, L2238-L2241 ... and the
A2 design L66 and L107 (02-Jul-2026), which expect the start-up reconcile's prepass to resolve a timed-out entry ('startup AND
mid-session'; 'until restart'); no source states that the queue itself survives a restart." and "(d) holds for the queue's stated
purpose: no intent source found accepts that the queue is never read or is lost at a restart; the A2 design (L66, L107) expects the
reverse." Effect: strengthens part (v) and (d); no result changes. INTERPRETATION (the design's expectation); HISTORICAL.

Correction 2 (the KNOWN DEFECT test's basis for (b), and part (v)): the outcome (KNOWN DEFECT not given; (b) fails on A10's side)
is CONFIRMED, but its stated ground and the matching AX.5 text need correcting.
- The A10 AUDIT applies the KNOWN DEFECT rule as the approved A09 AUDIT section 1.6 does (part AS states it, AS draft L25-L27): the
  single reading of (b), "(b) fails only for unwired mechanisms, mechanisms that work as their sources intend, or outcomes that are
  not certain", with the VO-04 test. Under it (b) fails here on two valid grounds: A10's route works as FIX-068 and the A2 design
  state (mark UNKNOWN_IN_FLIGHT, keep the reservation, queue, re-raise; those sources do not conflict on what A10 does), and the
  queue's reader is an unwired mechanism on the committed wiring (`main.py` L3124-L3139; OR L844-L845). "A10's write succeeds by
  language semantics" alone is a "the code does what it is written to do" argument, which the single reading says does not by itself
  fail (b); and "what fails for certain is the read" is not accurate: the read is never made (unwired).
- Part (v): the restart loss is latent ("reached only on a wiring that passes the placer"); on the A09 AUDIT's clarified condition
  (c), a case that needs a wiring the documented set-up does not produce fails (c) (A09 AUDIT section 1.6, RE-08 parts (2) and (3)).
  State "(v): (c) fails (latent: needs a placer-passing wiring)".
- AX.5's A01 line, "(b) holds for the read on this wiring", contradicts the single reading (an unwired reader fails (b)) and would
  read as all four conditions holding against A01's wiring. Corrected AX.5 A01 text: "the only `OrderReconciler` construction passes
  no `order_placer` (`main.py` L3124-L3139), so the placer's timeout queue (OP L1457-L1463) has no running reader; A10's test of the
  four conditions: (a) holds; (b) fails (A10's route works as its sources state; the reader is unwired on this wiring); (c) holds;
  (d) holds for the queue's stated purpose. A04 CS-08's own reading ('(b) holds', '(d) is not shown on the A04 side', A04 AUDIT
  L3123) stays as recorded." The closing words of AX-01 "the KNOWN DEFECT reading, if any, belongs to the owner of the failing
  read" should read "the conditions are handed to A01 and A12 as facts (AX.5); A04 CS-08 unchanged".
- This is the re-examination A04 CS-08 asks of A10 ("A10 and A12 re-examine the four conditions"; CS-08's open part is (d) and
  "whether another path resolves it", A04 AUDIT L3121, L3123): the draft tests all four and answers the A10 part of "another path"
  (A10's files hold none, P5-S052; CHECK9 and the operator are A12's). CONFIRMED with the corrected basis above.

Correction 3 (dating of the G7 docstring; MATCH part (i) and AX.7): the draft says the `BrokerTimeoutError` docstring has "no date
in the file" and AX.7 lists its date as not established. The approved A04 AUDIT dates it: "`core/exceptions.py` ... L217 to L218
(2026-04-17): on `BrokerTimeoutError` the 'Caller should apply the G7 backoff sequence ...'" (A04 AUDIT L3059; again L3861). Corrected
(4): "... `core/exceptions.py` L217-L218 (2026-04-17, as A04 OA records date it) ...", and MATCH part (i) then rests on a dated
comparison: the A2 design (2026-07-02) is later than the docstring (2026-04-17). AX.7's second bullet should drop the
`BrokerTimeoutError` docstring from the "could not date" list. Effect: supports the draft's reading; no result change.

Checked and not raised (no change of meaning): the value-shape and "3 cycles (45s)" texts are handled correctly (the reader takes
keys only, OR L4179, and ignores the removed value, OR L4261; the committed reconciler poll is 15 s, `config/system_config.yaml`
L469, so "45s" agrees with the absence budget, OR L211-L213); the KNOWN DEFECT (c) facts (`broker/zerodha_adapter.py` L307-L311
NetworkException, L325-L329 TimeoutError/socket.timeout → `BrokerTimeoutError`) are right; the 5.4 fields are all present; the 5.3
categories are named.

#### AX-02 (A10-AP-26) — CONFIRMED
- FACT: `_on_order_filled` decides on a `get` under the lock (OP L1775-L1776) and returns only on `None` (L1778-L1780);
  `_handle_entry_fill` pops later with the result ignored (OP L2098-L2100; "Safe to call once per internal_id", L2093); the partial
  and status handlers pop and return on `None` in one lock section (OP L1810-L1815; L1943-L1946). The texts OP L1806-L1807 and
  L1935-L1936 are quoted correctly. Every A10-side acquisition is a non-reentrant `threading.Lock` (OP L646-L647) at L813, L1589,
  L1629, L1654, L1693, L1775, L1810, L1943, L2099 (grep).
- Duplicate `OrderFilled` rests on the monitor (MON L992-L994: publish only after a successful COMPLETE transition): right; the
  second-commit consequence is A09's stated contract (FM L1083-L1087: "the second commit_to_used finds no reservation, raises
  ValueError, and BL-4 fires hard_kill").
- KNOWN DEFECT test: (a) holds; (b) fails (the double processing needs one interleaving: an outcome that is not certain, a valid
  ground on the single reading); (c) not established (A10-U-24); (d) not reached. CONFIRMED. "Latent" with its basis named: CONFIRMED.
- Note (no result change): the STUDY already records a second publishing thread, P3-S068 (the shutdown cancel route R1,
  `cancel_all_entry_orders` MON L530-L566, called from `main.py` `_shutdown()` L1768 before `order_monitor.stop()` L1775, publishes
  `OrderStatusChanged` through `_safe_transition`, MON L564 → L1334, on the shutdown thread while the poll thread may still
  publish). At the interface, that publication follows a successful terminal transition, and the state machine's transitions are
  lock-guarded (`broker/order_state_machine.py` L29 OSM5, L192), so R1's event and an `OrderFilled` for the same id exclude each
  other; R1 therefore does not open the get-then-pop window. AX-02's evidence list should cite P3-S068 and P3-S112; (c) stays not
  established for any other route (A04's).

#### AX-03 (UNKNOWN: A10-U-01, U-17, U-20, U-22, U-23, U-24; A05 IN-06, IR-01, DC-09) — CORRECTED (point (6) only)
- Points (1) to (5) and (7): the static facts beside each UNKNOWN are cited correctly (`main.py` L3061-L3087, L3124-L3139; `worker_count`
  `main.py` L3590; the INFO log OP L835-L838; P1-S049 and P1-S100; P5-S034; OM L718-L724). Labels right: runtime without surviving
  evidence is UNKNOWN / NOT ESTABLISHED; KNOWN DEFECT correctly not considered. CONFIRMED.
- Point (6), A10-U-24: the draft gives the monitor's publish sites and poll thread only and leaves "whether every live publication ran
  on the poll thread" wholly UNKNOWN. The STUDY's static facts already answer part of it: P3-S068 (shutdown route R1:
  `cancel_all_entry_orders`, MON L530-L566, called from `main.py` `_shutdown()` L1768 before `order_monitor.stop()` L1775, publishes
  `OrderStatusChanged` through `_safe_transition`, MON L564 → L1334, on the shutdown path while the poll thread may still publish).
  Corrected point (6): "the live publishers are in the monitor (MON L1000, L1038, L1334; poll thread L503-L508); one publication route
  is off the poll thread: R1's `OrderStatusChanged` at graceful shutdown (P3-S068); on which thread each live publication actually ran,
  and any interleaving: UNKNOWN / NOT ESTABLISHED, A04's subject (P5-S033, P5-S077, P3-S112)". No result change.

#### AX-04 (A10-AP-04 remainder) — CONFIRMED
- FACT: `trigger_pct` and `step_pct` are read only at OP L2230-L2231, inside the block guarded by `order_protocol == "CO_PLUS_TGT"`, a
  manager and a non-`None` configuration (OP L2204-L2208); the schema makes both fields required with the validator `0 < v < 1`
  (CL L1688-L1689, L1693-L1700; `extra="forbid"`, CL L1686); committed 0.005 and 0.003 (YAML L643-L644); BL-7b refuses a manager
  without its configuration (OP L597-L603); `main.py` L3072 passes the whole object. MATCH (consumer side), INTERPRETATION labelled.
- Nothing counted twice, nothing left uncounted, across the four elements of A10-AP-04: (1) `liquidity_check_enabled` not honoured and
  (2) drift threshold, spread and depth equal only by default coincidence → AE-12 (AE check row AE-12 and point 2: counted there, not
  touching the rest); (3) `smart_tgt.enabled` read only to word an alert → the registration that ignores the switch is AL-06 (ii)
  (AL draft L193, A10-AP-34) and the alert's "Smart TGT monitoring: ACTIVE" text is AS-11 (iii) ("here only the alert text is
  counted", AS draft L659-L661); the only non-test reader of the switch is OP L1749 (`git grep`; `main.py` L2978 builds the manager
  with `enabled=True`, a literal); (4) `trigger_pct` / `step_pct` → AX-04 (MATCH). AS-11 (iii) points "the configuration-consumption
  side of `smart_tgt.enabled`" to part AX; AX-04 sends it on to AL-06 (ii): a chain, not a gap, provided AL's check keeps AL-06 (ii)
  (the writer's open point (3) states the fallback). For the assembler: AS-11's pointer should resolve to AL-06 (ii) through AX-04.

#### AX-05 (configuration consolidated) — CORRECTED (classification of the note; facts confirmed)
- The three default differences are FACT: `min_effective_rr` 0.0 (OP L592) against 1.0 (CL L1808); `slippage_bands` `None` → `[]`
  (OP L588, L680) against the six labels (CL L2027-L2029); `liquidity_check_enabled` False (OP L589) against True (CL L1807; AE-12,
  where it is effective). No fourth difference with an effect: `slippage_control` `None` (OP L587) and the schema's default object
  with `enabled: False` (CL L1765) take the same legacy branch (OP L984-L985, L1113-L1114); `RateLimitBackoffConfig()` (OP L626-L628)
  carries the schema's 3 (CL L2205). The other wiring statements and the indirect keys' homes are right (P5-S023 to P5-S027; AE-16,
  AE-23, AS-06, AS-08, AS-28 subjects checked).
- Leaving it uncounted is right: `main.py` passes both values (L3077, L3083), so the two constructor defaults never apply at the one
  construction site; they would apply only to a caller that omits them, a wiring that the documented set-up does not produce.
- Correction: it is not a "records observation". In the A09 AUDIT's sense (section 1.6; section 12) a records observation is a
  discrepancy in a project record, an existing technical record or the STUDY; this is a fact about the legacy code. Keep it as a
  not-counted note inside AX-05 (as parts AE, AS and AL do for no-effect points) and change AX.6 "Records observations (not counted):
  1" to 0.

#### AX-06 (A10-AP-40) — CORRECTED (one cross-reference; both rulings CONFIRMED)
- (6) Module 21's "(lock; ordered)": CONFIRMED as a locked-decision marker, not a thread lock. The file opens its rules with "LOCK
  BEFORE BUILD:" (`module_21_order_placer.txt` L9) and the marker is used the same way across the module instructions for items that
  cannot be thread locks: "Category map (lock)" (module 13 L48), "ZA6 — OrderRejectedError context (lock)" (L69), "Leverage by intent
  (lock; from system_config)" (module 15 L42), "PS2 — Risk-based sizing formula (lock)" (module 16 L17), "WR5 — Response codes (lock)"
  (module 19 L49), "SP6 — Pipeline (lock; ordered, ...)" (module 20 L61), "EOD5 — Fire sequence (lock; ordered)" (module 22 L129),
  "TG4 — Tier routing (lock per G8)" (module 24 L169), "IT5 — Required scenarios (lock; all 7 must pass)" (module 37 L46). Rejecting
  P5-S088's lock reading is a STUDY-concern disposition the A01 AUDIT section 1.6 provides for (REJECTED, with the reason): CONFIRMED.
- Cross-reference correction: "OP5's pipeline content (pre-check; orders row before the adapter call) is superseded and recorded by
  AE-05 and AS-06, AS-07" is not accurate for the pre-check: AE-05 uses OP5 step 1 as a live intent source and records its absence as
  an ISSUE (AE draft L53, L41: "module 21 OP5 step 1 states validation before any state change"); AS-06 and AS-07 treat steps 3 to 7
  as the earlier design (AS draft L431, L483, L891). Corrected: "OP5's step 1 (pre-check) is AE-05's intent source (ISSUE there);
  steps 3 to 7 (orders row before the call) are AS-06's and AS-07's earlier-design source".
- (1) P11b against FIX-028: CONFIRMED as a MATCH with a recorded conflict under the A01 AUDIT section 1.6 rule. P11b (LD L325-L332;
  the file's `created: 2026-04-14`, LD L23-L24) and the v2 spec's "force-exit partials (P11b)" (`docs/v2_design_spec.md` L192,
  2026-04-17 as A04 MO-12 dates it) are earlier; FIX-028 (2026-05-14 as A04 MO-12 dates the FIX-028 texts, A04 AUDIT L3931) addresses
  the same case (a partly filled entry that terminates: commit the filled quantity, record OPEN, protect it; OP L1789-L1807) and later
  texts follow it (FIX-169 F27, MON L966-L967, 2026-06-13 per A04 MO-12; the FIX-130 partial-fill alert, OP L1898). No later source
  names or reasserts P11b (`git grep P11b`: only LD, the v2 spec and its copies, and configuration headers that list it). The locked
  file's "locked wins" (LD L620-L621) is dated with the OP-LM block (2026-04-16), earlier than FIX-028; precedent exists for a
  later-dated source replacing a LOCKED value under the same rule (the approved A02 T-10, as cited in the A09 AUDIT intent file L982).
  AL-14 (A10-AP-28) reads the OPEN status after a partial the same way (AL draft L44): consistent. Draft question Q2 is appropriate.
- (2) OP4 → AE-09; (3) `capital/kill_switch.py` L245 names `order_placer.cancel_all_open`, which OrderPlacer does not define, and no
  non-test code passes `on_hard_kill_cancel_fn` (`main.py` L2243 onward; `git grep`): A13's text, handed off; (4) OP L403-L404
  (MATCH); (5) MON L341-L356 against L399-L403, A04 IC-14 within CS-08 (A04 AUDIT L298): CONFIRMED.

#### AX-07 (A05 XC-06, A10 side) — CONFIRMED
OP L577 (`breakeven_manager=None`, FIX-132 Item 8) and L622 ("None = disabled"); `main.py` L3061-L3087 does not pass it;
`orders/breakeven_manager.py` L394-L396 ("main.py never constructs a BreakevenManager, so order_placer's reference is always None");
`config/expected_managers.yaml` L335-L342 (`breakeven_manager` expected-absent), as A05 XC-06 records (A05 AUDIT L3187-L3197, which
names OP L577, L622 as A10's). MATCH on the later texts; the guard's `strategy_obj` half correctly left to A10-AP-34 (AL-06 (i)).

#### AX-08 (A01 M-44, A10 side) — CONFIRMED
OP L232 imports `new_trade_id`; it appears in OP only at L21 (OP4) and L232; the id is minted in `OrderManager.create_trade` (OM L208;
OMgr2 OM L12-L13). As A01 M-44 records (A01 AUDIT L2030). OP4's text is AE-09's.

#### AX-09 (locks and contexts) — CONFIRMED
Three non-reentrant locks (OP L647, L651, L659), A10-side acquisitions around single dict operations (P5-S028); synchronous
subscriptions OP L693, L697, L700 with the OP6 comment OP L691-L692; OrderManager's handler registered first (P5-S035); the only
`transaction()` in OP is L3821 inside `_mark_trade_exiting` (L3817; A11); `place()` holds no lock across its body; rehydration before
the threads at the committed configuration (P5-S038, P5-M07). Counted-elsewhere list right (AE-10 sector counters; AX-02; AL-18 for
A10-AP-39; the A11 flag). See section C for one intent text not cited here (`core/events.py` L252-L258, FIX-003).

#### AX-10 (restart, entry side) — CONFIRMED
`rehydrate_fill_map` docstring OP L774-L801 (B.1, 2026-04-25) against OP L802-L838: fetch failure logged and 0 returned (L802-L810);
SL/TGT/EOD rows only, non-empty broker id, not already present, under the lock (L812-L833), defaults for side, prices, intent and
ratio; ENTRY skipped by the leg test (L819-L820); one call at `main.py` L3955 in the stated order (P5-S045 to P5-S047). MATCH.

### A.2 Inline and pointer dispositions (AX.2.3)

Common to every pointer row: the AX.2.3 header states the reason once ("the owner of the exit code is A11 under D-48 B2 and Q1 (b)
(D-49); the owner row and record stay as approved; A10 records the handoff point only"), and the handoff points are defined (P5-S001 =
OP L1882/L1890, L2072/L2080, L2157/L2165; P5-S006 = OP L1785-L1786): CONFIRMED.

| Item | Disposition | Verdict | Note (A10-side fact re-checked) |
|---|---|---|---|
| A01 M-31 | inline | CONFIRMED | OP L421-L424 comment above `_PROTOCOL_TO_PRODUCT` (L425-L428); only non-test reader OP L2328 (`_handle_exit_fill`); both files import the one constant (OP L429-L430; OR L103; FIX-166); A01 M-31 (ISSUE minor; A01 AUDIT L1718-L1729) already counts the OP L424 text; no separate A10 result is right (wording; counted once). |
| A09 PS-01 | inline | CONFIRMED | `capital/position_sizer.py` L296, L490 premise; no `entry_offset_pct` in any `orders/` file; the two entry changes are AE-03 (drift) and AE-04 (FIX-025); A09's text, counted by A09 (PS-01; Owner A09, A09 AUDIT L1367). |
| A03 Q-06 | pointer to A11 | CONFIRMED | Q-06's Owner names A11, A09, A03 (A03 AUDIT L1979); A10 files touch CNC GTT only below the handoff: FEE L150-L156 (DELIVERY branch) and `_finalize_cnc_gtt` (OP L2530; called L2952, L3653, inside A11 methods). |
| A04 CS-10 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | facts right: `_emergency_market_exit` OP L3860-L4024; tick L3902 (`_tick_for` L4026-L4034), buffer L3905; called only at OP L2940, L3622, L3643 (A11 methods). See the D-49 note below. |
| A04 PR-10 | pointer to A11 (D-49) | CORRECTED (D-49 row content; one cross-reference) | facts right (emergency exit as above). "counted with the absent validation by AE-05" is not accurate: P1-S049 lists no position or product check and AE-05 counts none (AE draft AE-05, actual-behaviour field); the map row states the fact as context ("duplicate-symbol refusal is A09's risk engine", evidence file 5 row 59). Corrected: "context fact; not an A10 result". |
| A04 PR-11 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | the A10-file position helper is `determine_close_direction` (import OP L224, call OP L3886), inside `_emergency_market_exit`; none on OP L871-L1763. |
| A04 CG-05 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | `round_trip_breakdown` OP L2347-L2352, the only cost call in the A10 files, in `_handle_exit_fill` (P5-S006). |
| A04 CG-06 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | OP L2328-L2338 (product from protocol, "MIS" default with WARNING, intent from the constant); `_FillEntry` carries `order_protocol` and `intent` (OP L498-L503); AS-01 for selection. |
| A04 CG-07 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | costing branch in the exit path only. |
| A04 CG-12 | pointer to A11 | CONFIRMED (pointer justified) | every tick function and tick literal in the six A10 files is exit code: `_tick_for` (OP L4026-L4034, `DEFAULT_TICK` imported L241 and used only there) has one caller, OP L3902 (`_emergency_market_exit`); the 0.05 in `_exit_price_mismatch` (OP L4192) serves `_verify_exits_placed` / `_explained_by_clamp` (A11); the other 0.05 in OP (L284, `extreme_lo`) is a slippage-fraction warning bound, not a tick; the protocol files and engines define none (grep). Entry side: no tick function; AE-32's MATCH holds the adapter snap (AE draft L341). CG-12 is not a D-49 item (its Owner names "A10 and A11", A04 AUDIT L4892), so D-48 B2 and Q1 (b) are the basis, as the header states. |
| A05 LF-13 | pointer to A11 | CONFIRMED | the only non-test bound-method registration in the code base is OP L3408 (`main.py` L2971 registers a plain function), guarded by `_ltp_callback_registered` (OP L3407-L3409), below P5-S001. |
| A05 LF-17 | pointer to A11 | CONFIRMED | `_add_to_exit_retry` (OP L3361-L3429; subscribe L3404), called at OP L2912 inside `_place_limit_triple_exits`. |
| A05 IN-07 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | OP L3361-L3489 exit-retry machinery; callback registered OP L3408. |
| A05 DC-08 | pointer to A06 | CONFIRMED | no A10 file contains `triggered_at` (grep of the six files); OM L718-L724 writes `signals.trade_id` only; the writer `signals/webhook_receiver.py` L958 is in A06's paths (index entry A06, MASTER_SYSTEM_INVESTIGATION_INDEX L102), although the A05 record labels it "A10's, interface only" (A05 AUDIT DC-08, code path). A10 side stated; owner row unchanged. |
| A09 PD-05 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | the only A10-file call of `marketable_limit_price` is OP L3904-L3906, in `_emergency_market_exit`. |
| A09 FL-09 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | the 0.0 default OP L2323 and the exit quantity OP L2341 (`int(event.filled_qty)`), both in `_handle_exit_fill`. |
| A09 FL-27 | pointer to A11 (D-49) | CORRECTED (D-49 row content) | the only A10-file `release_used` call is OP L2449, in `_handle_exit_fill`. |

D-49 note (applies to the ten D-49 rows): each row has its handoff point and, through the header, the A11 explanation, but only CS-10
and IN-07 give the AUDIT line and none carries the owner text verbatim, while the STUDY (evidence file 5, section 2 and map rows) and
part AL's CG-02 row (AL draft L90) do. Corrected row texts to add (owner text verbatim, with its AUDIT line):
- A05 IN-07 (A05_AUDIT_2026-11-15.md L1910): "A10 (the consumer's code and its classification); A05 (the cache's contract, which the
  record finds kept)." Handoff P5-S001.
- A04 CS-10 (A04_AUDIT_2026-11-13.md L3143): "A13 (the kill switch's builder) and A10, A11, A12 for their builders' tick sources
  (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36)." Handoff P5-S001.
- A04 PR-10 (L4483): "A04 (the helper's symbol-net contract); A13 (the kill switch's flatten and retry decisions; boundary); A10 (the
  emergency exit; boundary)." Handoff P5-S001.
- A04 PR-11 (L4497): "A04 (the helpers; the adapter's unlogged failure classes are parts RD and RL); A13 and A10 (the callers' logs;
  boundary)." Handoff P5-S001.
- A04 CG-05 (L4794): "A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades without a direction)." Handoff P5-S006.
- A04 CG-06 (L4808): "A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04
  side: one calculator with three input contracts." Handoff P5-S006.
- A04 CG-07 (L4822): "A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers)." Handoff
  P5-S006.
- A09 PD-05 (A09_AUDIT_2026-12-06.md L971): "A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04
  (the adapter's refusal of a price of 0 or less, interface)." Handoff P5-S001.
- A09 FL-09 (L2423): "A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0
  default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (the invariant's
  treatment of non-finite values)." Handoff P5-S006.
- A09 FL-27 (L2625): a MATCH row, "owner A09"; its A10 link is the A09 RECONCILED TOPIC RECORD's A10 handoff list (and A04 CG-07's
  "A10 (the normal path's branch)"), as evidence file 5 row 135 records. Handoff P5-S006.
Each with: "The code is exit work that D-48 B2 and Q1 (D-49) give to A11; A11 records its substance; the owner row and record are
unchanged." All texts re-read at 2a43913.

### A.3 AX.2.4 (Open Issues Register entries: what stays as recorded) — CORRECTED (status wording of three entries)
- Script over the register at 2a43913 (unchanged since 3d46edb, an ancestor of ac94171; `git diff` ac94171..2a43913 empty): 363
  entries parsed; Owner field names A10 in 26 (A01-13; A03-17, -30, -33, -34; A04-16, -17, -18, -25, -26, -27, -32, -33, -34; A05-02,
  -07, -11, -33, -34, -35, -37, -38, -43, -44, -45; A08-19); another field (or the heading) mentions A10, the Owner field not, in 6
  (A04-37; A09-09, heading L5037 and Resolution; A09-23; A09-39; A09-44; A09-65). The draft's 32 rows match exactly: none missing,
  none extra, every summary-row line and every cited field line correct. A03-51 and A08-36 contain no "A10" text: right. Entries
  unchanged; nothing transferred or re-decided: CONFIRMED.
- Correction: the draft's general status sentence ("a History or treatment OPEN QUESTION with the treatment AGREED in part ... except
  where noted") does not fit A09-39, A09-44 and A09-65, whose summary rows read "Treatment: OPEN QUESTION (T3); new-system input:
  AGREED in part (the Phase 2 input as recorded); OPEN QUESTION in part (its design details)" (register L4888, L4893, L4914). Add the
  three to the noted exceptions with that wording. (A09-23's "History / intent: OPEN QUESTION ...; new-system input: AGREED in part"
  fits the sentence's sense.)

### A.4 AX.5 to AX.9 (other statements)
- AX.5: lines checked; the A01 line is corrected under AX-01 (correction 2); the A12 line should add IA-P5-04 with the CHECK2
  in-flight tuple (section C, item 2) and CS-08's fallback half (AX-M01); the AE line's "part AS → part AX" note is right (AE check
  row LR-22). CONFIRMED otherwise.
- AX.6 totals: CONFIRMED (15 / 15 / 2; ISSUE 2, UNKNOWN 1, MATCH 7; KNOWN DEFECT given 0), except "Records observations (not counted):
  1" → 0 (AX-05 correction) and the AX-01 KNOWN DEFECT wording (AX-01 correction 2).
- AX.7: correct the docstring-dating bullet (AX-01 correction 3); open points (1) and (2) are resolved (section E).
- AX.8: Q1 and Q2 plain and not leading; CONFIRMED.
- AX.9: entries 4 and 6 to be completed as in AX-01 corrections 1 and 3; add the sources of section C.

## B. Dispositions: script check against the manifest
STATUS: DONE

Script (scratch, `python3 -I`, not kept, D-17) over `AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv` (CRLF line ends handled) and the
draft's AX.2.1 to AX.2.3 tables; both item forms ("A04 CS-10" and "CS-10 (A04)") normalised to one key.
- Manifest: 204 rows; part AX: 32 (AP 4, U 6, INH 22); 13 AX rows marked "(A11 pointer)" (A03 Q-06; A04 CS-10, PR-10, PR-11, CG-05,
  CG-06, CG-07; A05 LF-13, LF-17, IN-07; A09 PD-05, FL-09, FL-27).
- Draft: 32 disposition rows; missing 0; extra 0; duplicated 0. Each of the 32 items disposed of exactly once: CONFIRMED.
- By kind of disposition: by an AX record 15 (A10-AP-04 → AX-04; AP-24 → AX-01; AP-26 → AX-02; AP-40 → AX-06; U-01, U-17, U-20, U-22,
  U-23, U-24 → AX-03; A05 IN-06, IR-01, DC-09 → AX-03; A01 M-44 → AX-08; A05 XC-06 → AX-07); pointers 15 (14 to A11: the 13 marked
  items and A04 CG-12; 1 to A06: A05 DC-08); inline 2 (A01 M-31, A09 PS-01). Agrees with AX.6.
- D-49 items: 10 in AX (A05 IN-07; A04 CS-10, PR-10, PR-11, CG-05, CG-06, CG-07; A09 PD-05, FL-09, FL-27); A04 CG-02 is part AL's
  (manifest row "A04 CG-02 INH AL"), as the lead's correction states. AX's 13 A11/A12 pointer items are those ten plus A03 Q-06,
  A05 LF-13 and A05 LF-17: CONFIRMED (the writer's open point (1) is resolved by the lead's correction).
- Every manifest-marked A11 pointer is disposed as a pointer; the two pointer dispositions without the manifest mark are A04 CG-12
  (A11) and A05 DC-08 (A06), each with its A10 side and reason stated (verdicts in A.2).
- Records: AX-01 to AX-10, each defined once, contiguous; every AX-nn the draft mentions is defined.
- Section 5.4 fields: present in AX-01 to AX-03 (blocks) and in each MATCH row (short form, as the A09 model allows). Section 5.3
  categories: named in every record.

## C. Intent-source re-check (Document 04 section 5.1 families; environment variables by key, NAME only)
STATUS: DONE

Every family re-searched for AX's scope with `git grep` (four exclusions) and direct reads; the writer's AX.1.3 record is confirmed
except where stated. Intent and actual behaviour are kept apart in the draft (every legacy text is cited as intent, HISTORICAL; the
behaviour is from the code); the additions below keep the same separation.

| Family | Re-check | Result |
|---|---|---|
| Configuration: YAML | `config/system_config.yaml` L641-L646 (smart_tgt; L642 "master switch; if false, OrderPlacer skips SmartTgt wiring"), L643-L644, entry-gate keys, L7 header; `config/broker_limits.yaml` L38; `config/expected_managers.yaml` L335-L342; CL L1686-L1700, L1765-L1811, L2027-L2029, L2203-L2207 | CONFIRMED. One supporting value not cited: `order_reconciler.poll_interval_sec: 15` (YAML L469), the basis of the FIX-068 comment's "3 cycles (45s)" (reader-side, A12's key). |
| Configuration: JSON, CSV | tracked `config/` files listed (accounts.csv, `.env*`, `*.local.yaml`, `*token*.json` excluded, never opened); CSV headers of `accounts_multi_example.csv`, `reference_data/security_master_file.csv`, `index_members/fno_symbols.csv` tested for A10 column names (no content printed); no tracked JSON mentions OrderPlacer | CONFIRMED: no JSON or CSV file holds an A10 key. |
| Environment variables (by key, NAME only) | the six A10 files and the modules they call at run time (`core/time_authority.py`, `core/market_windows.py`, `core/ids.py`, `orders/price_math.py`, `core/events.py`, `broker/product_resolver.py`, `core/mis_blocklist.py`): no `environ`/`getenv`; `main.py`: TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_PRIMARY, TS_IGNORE_MARKET_WINDOW (L2159, L4132 only), WEBHOOK_SECRET, ZERODHA_ACCESS_TOKEN, ZERODHA_API_KEY, and names taken from configuration (`api_key_env`, `api_secret_env`, `bot_token_env` at L2629) | CONFIRMED: no A10 file reads an environment variable; none supplies an OrderPlacer setting; TS_IGNORE_MARKET_WINDOW does not reach `MarketWindows` (`main.py` L2320-L2329); `mode` comes from the CLI (`main.py` L2241, refreshed L2644, passed L3079). Completeness only: the configured name `bot_token_env` (L2629) is missing from the writer's list; it builds the notifier's credential, not an A10 setting. |
| Strategy files | `config/strategies/*.yaml` (16): `order_protocol` 13 CO_PLUS_TGT, 3 LIMIT_TRIPLE; `smart_tgt_enabled` in all 16; no `trailing_sl_*` | CONFIRMED: no strategy key is read by A10 code (grep of OP and FEE). |
| Documents and legacy technical records | writer's list re-read (A2 design; LD P11b L325-L332, G7 L135-L138, OP-LM block L615-L667 with "locked wins" L620-L621; module 21; the "(lock" markers; v2 spec L192); then `git grep` of `docs/` for UNKNOWN_IN_FLIGHT, `timeout_recovery`, P11b | Two relevant sources missed (items 1, 2 below); module 34 (`module_34_main.txt` L170-L176, an early construction without `order_placer`) predates FIX-068 and states nothing on that wiring (considered, not needed). |
| Comments and docstrings | writer's list re-read; STUDY inventory P5-S073 re-checked | One inventoried text not used (item 3 below). |
| Function and variable names | as the writer | CONFIRMED (no name used as proof). |
| Log and alert texts | OP L1438-L1447, L1453; no notifier call in OP L1433-L1465; no `logging.Handler` subclass in non-test code that forwards records | CONFIRMED: the timeout route logs CRITICAL and alerts nothing. |
| Earlier approved records | writer's list; A04 OA rows; A09 AUDIT section 1.6; A04 MO-12; A08 VO-04; A02 T-10 (via the A09 intent file) | Two used sources missed: A04's dating of the G7 docstring (2026-04-17, A04 AUDIT L3059, L3861; AX-01 correction 3) and the A09 AUDIT section 1.6 single reading of (b) (AX-01 correction 2). |
| Rama's recorded intent | Decision Register (D-48, D-49), Open Issues Register, Topic Completion Register searched for P11b, UNKNOWN_IN_FLIGHT, timeout recovery, `_fill_map`, `order_placer=` | CONFIRMED: no recorded Rama decision on the timeout route, the idempotency texts, P11b or the reconciler wiring (the register's UNKNOWN_IN_FLIGHT mentions are A03 status-set history questions). |

Sources to add (no result changes; each bears on AX-01):
1. `docs/design/a1_e1_orphan_fix_design_02jul2026.md` (02-Jul-2026; Documents): L82 "The reconciler's recovery processes both sources
   ...: (a) `order_placer.get_timeout_recovery_trades()` (UNKNOWN_IN_FLIGHT) and (b) `state_store.get_orphaned_pending_trades()`
   (crash PENDING-no-rows)"; L99 "Wire the recovery prepass into the startup + 15-min reconcile". Intent for AX-01 (iv) (the queue is
   the timeout feed); for (v) it gives a timed-out trade after a restart no feed (silent), while FM L1042-L1050 and the A2 design
   L66, L107 expect a restart to recover it. HISTORICAL. (A04 CS-08 cites it as A1E1-DESIGN.)
2. `docs/audit/integrity_audit_2026.md` IA-P5-04 (L1738-L1756; summary L1588-L1590; 2026-08-01 as A04 dates IA26; legacy technical
   record, a DESCRIPTION, not intent): "UNKNOWN_IN_FLIGHT (place-timeout) recovery is not restart-durable: the recovery queue is
   in-memory only ..., the crash feed selects `status='PENDING'` only ..., and CHECK2's in-flight dispatch lists
   `("PENDING_FILL","PENDING")` only ... so a restart between the timeout and its resolution strands the trade in a state no feed
   re-produces"; root cause given as "FIX-068 pre-dates the A-1/E-1 unification; the crash feed was never widened"; recommendation
   described, not applied. Its counts ("0 ever") are runtime claims: UNKNOWN / NOT ESTABLISHED (Document 06, section 4.2). It treats
   the mid-session recovery as running, which the committed wiring contradicts (as A04 CS-08 found for the records of 02-Jul). It is
   the legacy owner's own description of AX-01 (v); it does not accept the loss, so (d) still holds. Reader-side facts for the A12
   handoff (A12's code, not audited): CHECK2's in-flight tuple is OR L938-L940 at the baseline and omits UNKNOWN_IN_FLIGHT; the
   reconciler's own `_RECOVERY_STATES` includes it (OR L214). Cited nowhere in the STUDY, the parts or the approved records.
3. `core/events.py` L252-L258 (FIX-003; Comments; in the STUDY inventory, P5-S073): async dispatch is for "handlers that must not
   block the publisher thread (e.g. OrderPlacer._on_order_filled called from the paper-synth thread)". Considered for AX-09: the
   example is the paper-synth thread (paper mode: outside the live-only scope), the OP6 comment (OP L691-L692) answers that case, and
   it states nothing for the live monitor thread; no result change. Not cited by AX-09 or by AL-18 (A10-AP-39), which may wish to.

## D. Missed issues (AX-M01 onward)
STATUS: DONE

- **AX-M01 — coverage: A04 CS-08's second half (the reconciler's SL-check fallback into A10's private `_fill_map`) has no stated A10
  side.** Part AL disposes of all of A04 CS-08 by a pointer to AX's record for A10-AP-24 (AL draft L81: "the reconciler's private
  `_fill_map` read (P3-M04) is unreached under the `main.py` wiring | pointer: counted in part AX's record for A10-AP-24"), but AX-01
  mentions only the queue. FACT: A12's `_already_has_live_sl` falls back to `order_placer._fill_map`, reading it under
  `getattr(op, "_fill_map_lock", None)` when the broker-orders source is unwired or raises (OR L3425-L3466, fallback L3447-L3465;
  P5-S016 corrected, P3-M04); on the committed wiring `op` is `None` (no placer passed), so the fallback is never reached. Result:
  no separate A10 ISSUE (A12's code; A01 C36d's A10/A12 side and A04 CS-08 unchanged). Fix to the draft: add to AX-01's
  cross-reference and to the AX.5 A12 line: "CS-08's second half: A12's fallback read of A10's private `_fill_map` and
  `_fill_map_lock` (OR L3447-L3465; P5-S016, P3-M04), unreached on the same wiring; no separate A10 result." No count changes.

No other missed issue found in AX's scope (configuration keys read in the A10 files, every lock and thread context, the restart
rebuild and its failure route, the A11 and A12 pointers, the six UNKNOWNs). Points examined and not raised: the rehydrate fetch
failure (ERROR log, 0 returned, return value unused; needs a store failure at start-up, which would also stop the other start-up
reads; no source states another handling); `entry_gate.force_intraday_only` (read by the adapter, A04; its A10 effect is part AS's
A10-U-12); the second 0.05 literal in OP (L284, a slippage-fraction bound).

## E. Summary
STATUS: DONE

**Counts by verdict.** Records (10): CONFIRMED 6 (AX-02, AX-04, AX-07, AX-08, AX-09, AX-10); CORRECTED 4 (AX-01, AX-03, AX-05,
AX-06); NOT SUPPORTED 0; OUT OF SCOPE 0. Inline and pointer dispositions (17): CONFIRMED 7 (A01 M-31, A09 PS-01 inline; A03 Q-06,
A04 CG-12, A05 LF-13, A05 LF-17 to A11; A05 DC-08 to A06); CORRECTED 10 (the ten D-49 rows: add the verbatim owner text with its
AUDIT line; PR-10 also drops "counted ... by AE-05"); NOT SUPPORTED 0; OUT OF SCOPE 0. AX.2.4: CORRECTED (status wording of A09-39,
A09-44, A09-65). Dispositions script: 32 of 32, each once. No result, classification or count changes, except AX.6's records
observations 1 → 0.

**Rulings asked for.**
- AX-01: the timed-out trade goes only to an in-memory queue; nothing on the committed wiring reads it; a restart empties it:
  CONFIRMED. The conflicts with the G7 docstring and OP-LM2 are correctly MATCH with recorded conflicts; the A2 design is dated
  02-Jul-2026 in its own header, FIX-068 2026-05-16 as A04 CS-08 records it, and the G7 docstring 2026-04-17 as A04's OA records date
  it (correction 3). KNOWN DEFECT test: outcome CONFIRMED (not given; (b) fails), basis CORRECTED to the A09 AUDIT's single reading
  (A10's route works as its sources state; the queue's reader is an unwired mechanism), AX.5's "(b) holds for the read" corrected,
  and part (v) given "(c) fails" (latent wiring); this is the re-examination A04 CS-08 asks of A10. AX-01 (iv) and AL's CS-08 pointer
  count the wiring fact once: CONFIRMED (AL L81), with CS-08's fallback half to be stated (AX-M01). A08 VO-04's recovery side and
  OP-LM2 against the timeout route are held: CONFIRMED. The A2 design does name a restart path (correction 1).
- AX-02: the get-then-unchecked-pop on the `OrderFilled` path; (b) fails, (c) not established: CONFIRMED (P3-S068 to be cited).
- AX-04: nothing counted twice, nothing left uncounted (AE-12; AL-06 (ii); AS-11 (iii); AX-04): CONFIRMED.
- AX-06: "(lock; ordered)" is a locked-decision marker, not a thread lock (module instruction texts): CONFIRMED; P11b against FIX-028
  under the later-dated-source rule: CONFIRMED (A01 AUDIT section 1.6; A02 T-10 precedent); one cross-reference corrected.
- The 15 pointers and 2 inline items are proper dispositions; A04 CG-12's pointer to A11 is justified; the ten D-49 rows need the
  verbatim owner texts (given in A.2).
- AX-05: the three default differences are facts and are correctly uncounted; the note is not a records observation.
- AX.2.4: entries unchanged; 26 + 6 reconciled by script against the register at 2a43913.

**Open points for Claude (assembly).**
1. OP-LM2 against the timeout route is recorded twice as a MATCH with a recorded conflict: AE-02 part (iv) (AE draft L135) and AX-01
   part (ii). AS-03 directs it to A10-AP-24; keep it in AX-01 and have AE-02 (iv) cite AX-01 (no count changes: both are MATCH parts
   inside ISSUE records).
2. KNOWN DEFECT reading for an unwired reader: A10 should state (b) once, on the A09 AUDIT's single reading (fails), as part AS does;
   A04 CS-08's own "(b) holds" stays as recorded (a prior topic's classification keeps its record).
3. The chain AS-11 (iii) → AX-04 → AL-06 (ii) holds only if AL's check keeps AL-06 (ii); otherwise AX-04 takes the registration
   (the writer's open point 3).
4. A05 DC-08's record labels `signals/webhook_receiver.py` L958 "A10's, interface only" while the index places the file under A06; the
   draft states the fact. That is a discrepancy in a project record, the kind the A09 AUDIT counts as a records observation; whether
   to list it as one (in place of the AX-05 note) is Claude's choice.
5. The writer's open points: (1) resolved by the lead's correction (ten D-49 items in AX; A04 CG-02 in AL); (2) already met by AL's
   draft (CS-08 pointer, L81), pending AL's check; (3) see point 3; (4) the "(lock)" rejection is confirmed; (5) agreed: the A01 AUDIT
   section 1.6 rule governs and AE-21 and AX-06 (1) are consistent; state the rule once; (6) record IDs for part AS's pointers:
   A10-AP-24 → AX-01, A10-AP-04 → AX-04 (with AE-12, AL-06 (ii) and AS-11 (iii)).

Check finished 09-Dec-2026 (IST time in the progress log); draft SHA-256 unchanged at the end
(ed9eab843882315722c35b159eca54c83513379364048aeb5f1fb4789a48fe0d); both clones clean.
