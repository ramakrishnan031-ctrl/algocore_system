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
STATUS: IN PROGRESS (AX-01 and AX-02 written; continues at AX-03)

### A.1 Records

#### AX-01 (A10-AP-24) — CORRECTED (two points; result, classification and counts unchanged)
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
STATUS: IN PROGRESS

## D. Missed issues (AX-M01 onward)
STATUS: IN PROGRESS

## E. Summary
STATUS: IN PROGRESS
