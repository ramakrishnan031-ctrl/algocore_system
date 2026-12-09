# A10 AUDIT PART AS — CHECKER REPORT

Draft checked: AUDIT_AS/A10_AUDIT_AS_DRAFT.md (SHA-256 at start: 3a54d606faff818795547a13c1e33e76990c2f43fae4239f383ba7c821ccd085)
Checker start: 09-Dec-2026 17:38 IST; finished 17:50 IST. Draft SHA-256 unchanged at finish. Clone checks at finish: both clones at the baselines, working trees clean. Baselines: legacy 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read only); algocore_system 2a4391357ff594a36077670da774dae2d0ade8be (read only).
The checker did not write the draft. The draft was not edited.

## A. Verdicts (records AS-01 to AS-32 and inline dispositions)
STATUS: DONE

Method: every record re-read statement by statement against the baseline (`git show HEAD:<path> | nl -ba`, 970aabf) and the cited
records (algocore_system 2a43913). Lines named below are at the baseline. Clone checks at start (17:40 IST): legacy HEAD 970aabf3...,
`git status --short` empty; algocore_system HEAD 2a439135..., `git status --short` empty. Nothing was written, run or imported in
either clone; no endpoint contacted. Abbreviations as in the draft (OP, OM, FEE, EE, CO, LIM, ZA, LD, M21, AUD05, IA26).

### A.1 Records

| Record | Verdict | Note (evidence at 970aabf unless stated) |
|---|---|---|
| AS-01 | CONFIRMED (two sources to add, see C.2 and D) | Wiring re-read: OP L572 default "LIMIT_TRIPLE", L617, L961 `order_protocol = self._default_protocol` (no intent test), L1006, L1354; FEE L61, L93 to L103; `main.py` L3040 to L3045, L3061 to L3087 pass no protocol. Repository search (four exclusions) for `order_protocol` in non-test `*.py`: no reader of a strategy object's field in `orders/`, `signals/` or `main.py`; the only other reader of the YAML field is the ops dashboard (`ops_dashboard/backend/readers/config_reader.py` L79, display only; AS-M01). Strategy files: 13 "CO_PLUS_TGT", 3 "LIMIT_TRIPLE". **Ruling on the writer's point:** each source sits on the side stated. Group (1): LD P8_P13 L306 ("'CO_PLUS_TGT' default, 'LIMIT_TRIPLE' fallback"), CO L12, OPC1 L26, FEE3 L15 to L16, the strategy files and `strategies/schema.py` L60, L161 to L167 — all verified. Group (2): OP9 L31 to L33 and LIM L10 to L11 ("or as the v2 default before CO is validated") — verified. Group (3): X6 (`docs/MASTER_PENDING_28-Jul-2026.txt` L462 to L468), `config/expected_managers.yaml` L198 to L204, CO L86, L112, AUD05 L632 to L639, L668, L696 (and L704, which recommends removing the field: a legacy recommendation, not a decision), IA26 L1253 to L1260 — verified, each a findings record that names the divergence without settling it. The code follows group (2) (default, no per-strategy read) and not OP9's intent clause (part (ii)), as stated. Labels correct: production protocol UNKNOWN (A10-U-06); legacy counts kept HISTORICAL. KNOWN DEFECT test ((a) fails: an absence) correct. |
| AS-02 | CONFIRMED | Handlers OP L1358, L1403, L1433, L1466 catch only `BrokerError` subclasses (`core/exceptions.py` L158 to L281); `RateLimitAbortedError` subclasses `TradingSystemError` (L284); FEE L99 to L103 `ValueError`; the kill-switch check L1335 is outside the `try`; the `invalidate_margin_cache` call L1374 to L1375 runs inside handler 1, so its own exception propagates unhandled; no enclosing `try`. Sources verified: LD OP-LM2 L651 to L658 ("Every path ... MUST call fund_manager.release"; its "Covers" list names BrokerError, soft failure and the OP-LM1 abort), OP7 L28 to L29, H-10 L1477 to L1491, FEE2 L12 to L14, the `RateLimitAbortedError` docstring L286 to L292. Note: the module-docstring version of OP-LM2 (OP L42 to L44: "Every BrokerError and soft-failure path") is narrower than LD's "Every path"; it does not intend the skip, so (d) is unaffected. **Ruling on the KNOWN DEFECT test:** (a), (b), (d) hold as stated; (c) "not established" is correctly reasoned and consistent with A04 CS-05's own test (A04 AUDIT L3083 onward: "(c) is not shown: no source establishes that an input failing ZA13 can reach `place_order` from the placer's Live path, and the abort arises only in a shutdown, whose sequencing is A01's"). Not given: CONFIRMED. |
| AS-03 | CONFIRMED | The three comments OP L1307 to L1309, L1327 to L1329, L1467 to L1471 verified against CO L91 to L165 and LIM L171 to L248 (one `place_order` each, no cancel). OP-BL19a L89 to L93 ("ONLY to BrokerRateLimit429Error"), OP-BL19c L98 to L101 ("optional hard_kill"), OP-BL19d note L106 to L113, OP-BL8e L77 to L81, FIX-072 L1314 to L1315, H-10 L1480 to L1491, `config/broker_limits.yaml` L38 ("429-only failures"), M21 OP8 L90 to L98: all quoted accurately. Budget `range(max_placer_retries + 1)` (L1316 to L1319; committed 3, so up to 4 executions); the starved 16388 case leaves `result` None and H-10 routes it to FAILED (L1492 to L1501). No `hard_kill` on any loop route (only L1545). Duplicate-safety premise correctly UNKNOWN (A10-U-08). "Minor" basis stated. |
| AS-04 | CORRECTED (one source mis-assigned) | Facts confirmed: the only `EntryResult` constructions are CO L156 and LIM L239, both `success=True`; `__post_init__` EE L67 to L71; branch OP L1503 to L1521 unreachable with the baseline protocols (INTERPRETATION, correctly labelled); test docstring `tests/unit/test_order_placer.py` L2809 to L2815 quoted accurately and kept as a stated expectation. **Correction:** LD OP-LM3 L687 to L688 is cited among the sources of the success=False soft-failure contract, but it states the opposite: "CO_PLUS_TGT TGT: soft success (return success=True, tgt_broker_order_id="") identical to OPC4 BrokerError on TGT path". It is a third, conflicting reading (success=True) against OPC4 (CO L30 to L35) and OP-BL8f (OP L82 to L86, success=False), and LD's 2026-07-22 header (LD L669 to L675) says the "CO_PLUS_TGT scope lines still hold". Corrected text for the intended-behaviour field: "LD OP-LM3 L687 to L688 states a soft SUCCESS (success=True, empty TGT id) for a CO TGT failure, conflicting with OPC4 and OP-BL8f (success=False); FIX-016 (CO L73 to L75, L106 to L110) moves the TGT out of `execute`, so neither reading applies to `execute` at the baseline." Result unchanged: ISSUE (minor), with a MATCH part; the conflict among the stale texts is wider than stated (HISTORICAL). |
| AS-05 | CONFIRMED | EE L85 to L98 (nine parameters), FEE L84 to L85, CO L103 (comment quoted accurately), LIM L183, OP L564 (`entry_engine: FullEntryEngine`), L238 (import), L1354 to L1355, L1625, L1738; EE L6 to L8, EE4 L19 to L20 verified. Latent part: retest route off at the committed configuration (P1-S021, cited). KNOWN DEFECT test for part (ii) correct. |
| AS-06 | CONFIRMED | OP L4661 to L4675 (product from resolver, `co_variety`, ENTRY spec with no price or trigger, `order_type="SL"` for CO_PLUS_TGT else "LIMIT"); OM L66 to L83 (spec defaults 0.0), L360, L377 ('PENDING'), L387 to L388 (NULL unless > 0); schema L320 to L342; ZA7 (ZA L22 to L23), PlacedOrder.status ZA L150; OSM L9 to L16, L101; ST14 `core/state_store.py` L2219 to L2224; M21 OP5 L54 to L75 — all verified. **Ruling on the writer's point (order of local writes against the broker call):** M21 OP5 steps 3 to 6 (L58 to L68) write the orders row with PENDING before `place_order` and update it to SUBMITTED after success; the code writes the first orders row only after the broker returns (OP L1524 to L1525) with status 'PENDING'. The record states this correctly and treats M21 as the earlier, replaced design (INTERPRETATION, labelled). |
| AS-07 | CONFIRMED | Write order verified: trades INSERT via `create_trade` (OM L208 to L262, no broker-id column), link L1027 to L1037, trades PENDING L1064 to L1071, engine call L1345 to L1356, orders INSERT L1524 to L1525 → L4706, fill map and `track` L1588 to L1621; timeout route L1433 to L1465 writes no orders row; persist failure L1526 to L1561 (rollback, cancel, FAILED, release, `hard_kill`). **Ruling on the reconciler comment:** OP L1527 to L1531 reads "Capital tracking is broken (orders live, no DB rows) ... a capital-tracking breakdown the reconciler cannot detect (no DB rows to compare against)" — quoted accurately; it is a code comment, used correctly as an intent/description source and not as proof of runtime. M21 OP8 L93 to L96 ("The orders table row exists. Reconciler ... resolves ambiguous state") verified. Routes (a) to (f) and their labels correct; KNOWN DEFECT test correct. |
| AS-08 | CORRECTED (intent source missed; KNOWN DEFECT basis for part (i)) | Facts confirmed: OP L4422 (log), L4425 to L4437 (alert), L4440 to L4445 (cancel), L4447 to L4454 (status, release), L4462 to L4466 (MIS record); docstring L4402 to L4408 ("Cancellation is first"); 15 call sites (grep: L1030, L1055, L1092, L1186, L1254, L1300, L1340, L1391, L1399, L1416, L1472, L1498, L1517, L1539, L1727; L44 docstring, L1505 comment); the five without `symbol` are L1030, L1254, L1517, L1539, L1727; broker ids passed only at L1517, L1539, L1727; `_cancel_broker_orders` L4607 to L4635 returns nothing and moves no orders-row state; ZA L1026 to L1030 ("transition is the CALLER's responsibility"). **Correction (missed source, Document 04 5.1 configuration and comment families):** `config/system_config.yaml` L393 to L396 (`alerts.telegram.send_deadline_seconds: 8`, "M-A2: hard wall-clock cap on ONE send() ... Alert sends are synchronous on live threads ... a hung endpoint must not hold them") and `core/config_loader.py` L989 to L996 (code default 8.0; "Sends are synchronous on live threads, so this is what stops a hung Telegram endpoint from holding an order/kill/signal path"); interface fact (A14's): `alerts/telegram_notifier.py` `send` L348 to L396 runs in the caller's thread, under the whole-send deadline L249 to L256, L610 to L615. These later texts bound TG6's retries. Corrected INTERPRETATION for part (i): "`notifier.send` is a synchronous call (A14's; stated by M-A2), so on the three routes that pass broker ids the cancel always waits for the send to return, up to the configured deadline (committed 8 s; code default 8.0; production-effective UNKNOWN); the duration in any case is runtime (A10-U-13, narrowed)." Consequence for the KNOWN DEFECT test of part (i): the stated basis for (b) ("that the alert delays the cancel is not certain: it depends on the notifier") no longer holds as written — the wait is certain whenever the route runs; only its length is runtime. Whether a bounded wait counts as the mechanism "failing" under (b) is a reading question: OPEN POINT for Claude (E.3, point 2). The ISSUE parts, MATCH parts and the other KNOWN DEFECT tests are confirmed. |
| AS-09 | CORRECTED (one intent source over-read; two sources missed) | Facts confirmed: `_resolve_adapter` L4568 to L4574 and the duplicated inline lookup L4592 to L4595; `self._adapter` L662 (`main.py` L3081); the same instance under `main.py` L3014 to L3022, L3081; `adapter.cancel_order(bid)` L4609 with no variety; ZA L1021 to L1033 ("Default stays "regular""). **Correction:** the H-3 comment (OP L966 to L970) is quoted accurately, but its subject is FundManager's leverage map (it replaces a hard-coded 0.20 with `required_margin`); reading it as a file-wide rule against `_engine._co._adapter` is an INTERPRETATION and must be labelled so; the record presents it as "the file's own" rule. Missed sources that bear directly on part (i): OP L3927 to L3928 ("Bug B (P0 2026-06-15): FullEntryEngine has no `adapter` attribute; OrderPlacer holds the broker adapter directly as self._adapter"), which contradicts the comment at L4590 to L4591 in the same file and confirms it stale; and, for part (ii), the Open Issues Register entry A04-26 (Resolution, external context checked 13-Nov-2026: Kite's modify and cancel "carry the variety in the request, and the documentation says it is important to send the right one"), an earlier approved record that states the expectation without establishing the broker's answer (A10-U-11 stays UNKNOWN). Result unchanged: ISSUE (minor, with a latent part); KNOWN DEFECT test unchanged. |
| AS-10 | CONFIRMED | OP L1588 condition with no `else`; CO L138, LIM L224 test only the broker id; EE L50 to L51, OP5 L24 to L25, OP-AR1 L163 to L169, OP L1566 comment, ZA7 and PlacedOrder L142 verified. KNOWN DEFECT ((c) fails under ZA7) correct. |
| AS-11 | CONFIRMED | **Ruling on the writer's point:** P2-S066 (evidence file 2, L508 to L511) says the body "not studied in detail here; P1/P3 may record it", and no STUDY statement records it (search of the STUDY and evidence for `_format_order_placed_body`, "Smart TGT monitoring" and "Fill:" finds only P2-S065/S066). The body facts are correct: OP L859 to L868 ("Fill: ₹{entry_price}", "SL ... ✓ | TGT ... ✓", the smart line), `smart_on` L1746 to L1750 from configuration only, sent after persist and registration (L1733 to L1763); `smart_tgt.enabled: true` (`config/system_config.yaml` L642); the registration gate OP L2204 to L2208. Within A10's scope: the alert is the last step of `place()`'s entry success route (STUDY section 4, P2-S065/S066); the record counts only A10's alert text, with the protective orders and the registration as A11 pointers. Intent sources (AUD05 L669, L695, L705; IA26 L1269 to L1271, L2897, L3915; `docs/MASTER_PENDING_01-Aug-2026.md` L1662) verified and kept HISTORICAL, apart from the code facts. Overlap to watch: AP-04 (part AX) includes "`smart_tgt.enabled` is read only to word an alert"; part (iii) here counts the alert's truth. OPEN POINT for assembly (E.3, point 4). |
| AS-12 | CONFIRMED | OP L961, L1006, L1596 (local value), L1625, L1738, L4662, L4671 (result's value); FEE L93; CO L164, LIM L247. The divergence scenario is viable: `trades.order_protocol` is `TEXT NOT NULL` with no CHECK (`core/schema.sql` L166), so "" is stored. KNOWN DEFECT test correct. |
| AS-13 | CONFIRMED | OP L1358 to L1402; ZA L316 (`kite_status_code=getattr(exc, "code", None)`); A04 OA-04 and CS-07 read at their records (A04 AUDIT): the field is "an HTTP status by the adapter's own comments"; the invalidation "always deletes nothing" under `main.py`. Facts and labels correct. |
| AS-14 | CORRECTED (point 8, consequential on AS-08) | Points 1 to 7 and 9 confirmed. Point 8 to read: "how long the synchronous `notifier.send` call (bounded by the configured whole-send deadline, committed 8 s) delays the broker cancel at runtime (A10-U-13; AS-08 (i); the notifier is A14's)". |
| AS-15 | CONFIRMED (one source to add) | LIM L183, L206 to L219 (no `market_protection`); ZA L494 to L506 (`market_protection: Optional[float] = None`). Add, as a HISTORICAL source in A10's own file on the A04 OA-16 side of the conflict: OP-NS4's superseded note, OP L134 to L140, which records the broker's rejection text "Market orders without market protection are not allowed" (the 15-Jun rejection; there about SL-M orders). It does not establish the broker's answer to a MARKET entry; result and KNOWN DEFECT test unchanged. |
| AS-16 | CONFIRMED | EE L37 to L71; LD OP-LM3 L676 to L693. |
| AS-17 | CONFIRMED | FEE L11 to L17, L93 to L119; test L735 to L760 (stated expectation). |
| AS-18 | CONFIRMED | CO L113 to L165; OPC2 L27 to L28; LD OP-LM3 L686. |
| AS-19 | CONFIRMED | LIM L198 to L248; `core/ids.py` L106 to L112; EE L96. |
| AS-20 | CONFIRMED | CO L137 to L142, LIM L223 to L228; LD OP-LM3 L679 to L694 (its 2026-07-22 header, LD L669 to L675, keeps the ENTRY and CO scope lines, which supports the MATCH); M21 OP6 L77 to L82. |
| AS-21 | CONFIRMED | OP L1320 to L1343; LD OP-LM1 L626 to L640; test name `tests/unit/test_a3_entry_kill_recheck.py` L155. |
| AS-22 | CONFIRMED | OP L1403 to L1432, L1466 to L1475; `core/exceptions.py` L243 to L281; OP-BL19a to c. |
| AS-23 | CONFIRMED | OP L1524 to L1561, L1676 to L1731; OP-BL8b, OP-BL8e, OP-EF2a/b (L62 to L81, L176 to L194); LD L620 to L621, L635 to L636; M21 OP2 L22, L27 to L28; `main.py` L3069. Treating M21 as the "ad-hoc spec" of LD's header is an INTERPRETATION (the draft says so in AS.7); acceptable. |
| AS-24 | CONFIRMED | OP L4637 to L4706, OM L339 to L391, OM L208; OP L1588 to L1621. |
| AS-25 | CONFIRMED | OM L175 to L270: ten sizing-audit columns counted (tier_multiplier_mode to actual_position_value_rs). |
| AS-26 | CONFIRMED | OP L928 to L931; CO L127, L131; LIM L210, L215. |
| AS-27 | CONFIRMED | OP L625 to L628; `core/config_loader.py` L2205, L2226 to L2233; `main.py` L3073; `config/broker_limits.yaml` L38. |
| AS-28 | CONFIRMED | OP L4658 to L4661; `core/exceptions.py` L228 to L240. The adapter-side resolution is cited from the ZA docstring (L510 to L511) and its consequence is labelled INTERPRETATION: acceptable. |
| AS-29 | CONFIRMED | The status per route matches the code at the 15 call sites (FAILED default; REJECTED L1391; UNKNOWN_IN_FLIGHT L1449; unchanged on a non-`BrokerError`). |
| AS-30 | CONFIRMED | OM L718 to L724; OP L1018 to L1037. |
| AS-31 | CORRECTED (recorded conflict missed) | Facts confirmed (OP L1433 to L1465; OSM L101). **Correction:** an earlier source states the opposite handling: M21 OP5 step 7 (L69 to L75: on any adapter exception, orders row FAILED, `fund_manager.release`) and M21's test list L183 ("Adapter raises BrokerTimeoutError -> same handling"). FIX-068 (OP L1434 to L1437: "Do NOT mark FAILED, do NOT release capital") names and reverses that handling, so the result reads "MATCH, with a recorded conflict (M21 OP5 step 7 replaced by FIX-068)". Consequence for AS.6: MATCH records with a recorded conflict are three (AS-19, AS-23, AS-31), not two. |
| AS-32 | CORRECTED (line reference) | Record 02's `orders.order_placer` Outputs line is L1895, not L1891 (algocore_system 2a43913; the entry starts at L1884). L1798 and L1808 are correct. The observation's content is confirmed. |

### A.2 Inline dispositions and pointers in AS.2 (rulings on the writer's points)

All 65 rows were checked against the record they name. 64 rows are CONFIRMED (the record named covers the item's A10 side, and the
A10-side fact stated is right at the baseline). One row is CORRECTED:

| Item | Verdict | Note |
|---|---|---|
| A04 CL-17 | CORRECTED (disposition form) | The A10-side facts are right (CO L49, L80; LIM L56, L155 annotate `ZerodhaAdapter`; OP L1361, L1378 test 16388). But the pointer back to A04 is not a proper disposition: A04 CL-17's own Owner field gives "the consumers' owners for their annotations and branches (A10, A11, A12, A13 ...)" and the A04 RECONCILED TOPIC RECORD hands CL-17 to A10 (owner row A10, L416); evidence file 5 map row 27 maps P2-S024 and P2-S036 with no "pointer only" note (contrast RD-01, row 36). A10's side therefore needs an A10 result, not a return pointer. Suggested text: "A10 side recorded inline: the protocols' `ZerodhaAdapter` annotations and the placer's Kite-code test bind A10 to the one adapter, against the broker abstraction CL-17's sources state (FACT; HISTORICAL); the finding is CL-17's, unchanged, and is not recounted here; the reachability of the 16388 branch is AS-13." Whether this inline result is counted as an A10 ISSUE or as a non-counted A10-side note is for Claude (E.3, point 1). |
| A04 RD-01 | CONFIRMED (proper pointer) | Evidence file 5 row 36 maps RD-01 to A10 as "entry pacing pointer only"; A04 RD-01's owner is A04. Note: the draft says A10's own quote reads before submission are part AE's (P1-S070), but RD-01 is allocated only to AS and part AE's draft cites P1-S070/P1-S100 without RD-01 (AUDIT_AE draft L186, L275 to L276). The P1 side is a factual pre-submission call sequence with no A10 mechanism, so no result is lost; Claude should confirm at assembly that no A10 result is expected for it (E.3, point 3). |
| A06 WA-07, A08 RT-19, A09 PD-14 | CONFIRMED (proper pointers) | Part AE's record for A10-AP-06 is AE-05 (AE draft L53, L167 to L177), which covers both `place()` and the two protocols' `execute` (P2-S044, P2-S136). |
| A06 ET-01 | CONFIRMED (proper pointer) | Part AE's record for A10-AP-01 is AE-01 (AE draft L50, L115 to L125), the decline contract of `place()`; the A10-side fact (P2-S067: no return statement; every decline raises) verified at OP L871 to L1763. |
| A08 VO-04 (recovery side), AS-03/AS-31 references to A10-AP-24 | CONFIRMED (proper pointer, pending) | The manifest allocates A10-AP-24 to part AX (the timeout route, the queue, its unwired reader, the backoff docstring). Part AX is not yet written; the pointer stays valid only if AX's record covers the recovery side of VO-04 — to be confirmed when AX is checked. |
| A06 ET-07 | CONFIRMED (inline) | Static part answered as FACT (P2-S067); runtime part UNKNOWN / NOT ESTABLISHED with AS-14 point 5. |
| A06 EV-05 (two-release pattern), A04 RD-01, the other inherited rows | CONFIRMED | Classifications, treatments and statuses checked by script against direction Revision 1 section 5: every quoted value matches (section B). |

## B. Dispositions (script check against the manifest)
STATUS: DONE

Script (`python3 -I`, standard library, outside both clones; reads only the manifest, the draft and the direction file; not kept,
D-17) parsed the first column of every table row in draft section AS.2 and compared it with the manifest rows whose `part` = AS.
Inherited IDs were matched in both forms ("A04 CL-17" and "CL-17 (A04)").

- Manifest rows with part = AS: 65 (13 AP, 9 U, 43 INH). Draft AS.2 table rows: 65. Missing: none. Duplicated: none. Extra: none.
  Every item is also mentioned elsewhere in the draft. Result: each allocated item disposed exactly once — CONFIRMED.
- Record IDs: AS-01 to AS-32, contiguous, each defined once; every record ID cited in AS.2 is defined. Records not cited in AS.2:
  AS-16 to AS-19, AS-21 (components of STUDY section 4) and AS-32 (records observation), as the draft's AS.6 states — CONFIRMED.
- Inherited classifications, treatments and statuses: every quoted value in AS.2.3 compared by script with direction Revision 1
  section 5 (`A10_INVESTIGATION_DIRECTION_REV1_2026-12-09.txt` L121 to L303): all 43 match (the A09 entries shortened with "..." match
  the direction's own shortened text). No owner, ID, classification, treatment or status was changed — CONFIRMED.
- Document 04 section 5.4 fields: script check of AS-01 to AS-15 — every record carries Area and flow, Issue category, Intended
  behaviour and source, Actual code path, Actual behaviour and effective value, Evidence, Result and classification, Severity,
  Owner, Cross-reference (handoffs) and Rama. AS-14 (an aggregate UNKNOWN record) gives the intended behaviour and code path "as in
  the records cited by point", acceptable for that record. The MATCH table AS-16 to AS-31 carries the same fields in short form —
  CONFIRMED.
- Document 04 section 5.3 categories: named in each ISSUE/UNKNOWN record; the MATCH section states that all six were examined per
  row — CONFIRMED.
- KNOWN DEFECT tests: every test re-checked (A.1). Correct except the basis of (b) for AS-08 part (i), which the missed M-A2 source
  changes (A.1, AS-08; E.3 point 2). None given; no provisional label is due on the draft's facts as corrected, subject to that
  reading.
- Boundaries: no record audits A04 adapter or monitor internals, A09 formulas, A11 protective placement (the seven carve-out calls are
  not in this part), A12 reconciliation or A13 kill-switch logic; receiving-side facts are cited from the owners' records or left as
  handoffs. No OUT OF SCOPE verdict.
- Totals (AS.6) after the corrections in A: ISSUE 13, UNKNOWN 2, MATCH 16 (three with a recorded conflict: AS-19, AS-23, AS-31),
  records observation 1; unchanged otherwise. If Claude counts the A04 CL-17 inline result as an A10 ISSUE (A.2), the ISSUE count
  becomes 14.

## C. Intent-source re-check
STATUS: DONE

Every Document 04 section 5.1 family was re-searched for part AS's scope. Every `git grep` in the legacy clone carried the four
mandatory exclusions. Legacy sources are HISTORICAL; sources that state intent are kept apart from evidence of actual behaviour.

### C.1 Families re-searched

| Family | How re-searched | Result |
|---|---|---|
| (a) Configuration (YAML, JSON, CSV) | `git grep -n -I` for `order_protocol`, `max_placer_retries`, `placer`, `cover.?order`, `smart_tgt`, `send_deadline`, `bot_token_env`, `chat_id_env` over `config/` | The writer's sources verified (`config/broker_limits.yaml` L25 to L40; `config/system_config.yaml` L159 to L162, L207 to L210, L641 to L642; `config/expected_managers.yaml` L83 to L94, L186 to L204). **Missed:** `config/system_config.yaml` L386 to L396 (`alerts.telegram`: `enabled: true`, `max_retries: 3`, `retry_backoff_seconds: 2.0`, `send_deadline_seconds: 8` with the M-A2 comment that alert sends are synchronous on live threads), with `core/config_loader.py` L987 to L996 (code defaults; the same statement). Bears on AS-08 (i) and A10-U-13 (A.1). |
| (a) Environment variables, by key (names only) | `git grep -n -I -E "os\.environ|getenv"` over the six A10 files, `core/exceptions.py`, `core/mis_blocklist.py`, `core/ids.py`: none. Repository-wide over non-test `*.py`, filtered for protocol, placer, order, retry, kill, notifier, alert terms | The writer's statement "no environment variable decides any behaviour in this part's scope" holds for A10's own logic. CORRECTED in one respect: whether the two alerts of this part (ORDER PLACED, ORDER REJECTED) are sent depends on the notifier that `main.py` L2628 to L2640 builds from the environment key named by `alerts.telegram.bot_token_env` (TELEGRAM_BOT_TOKEN, `config/system_config.yaml` L388; read as `os.environ[...]` at `main.py` L2629) and the channel keys TELEGRAM_CHANNEL_PRIMARY and TELEGRAM_CHANNEL_SECONDARY (L416, L419; read per send, `alerts/telegram_notifier.py` L622), with `telegram.enabled`. Names only; no value read. These are A14's; for part AS they decide only alert delivery (AS-08, AS-11), not any placement route. |
| (b) Strategy files | `git grep` of `order_protocol` in `config/strategies/` | 13 "CO_PLUS_TGT", 3 "LIMIT_TRIPLE": CONFIRMED. No other strategy key is read by this part's code. |
| (c) Documents and legacy technical records | `git grep -l -I` over `docs/**`, `*.md`, `*.txt` for `order_protocol`, `16388`, `_handle_placement_failure`, `max_placer_retries`, `ORDER REJECTED`, `insert_orders_atomic`; each hit relevant to the part read in its line | The writer's sources verified (LD P8_P13, OP-LM header, OP-LM1 to OP-LM3, G7, TG6, RC18; M21 L1 to L212; AUD05; IA26; MASTER_PENDING X6 and item 9; record 02 entries). **Missed for AS-01:** `docs/CONFIG_GUIDE.md` L301 to L304 ("order protocol (per-strategy)": "CO_PLUS_TGT (Cover Order with broker SL + our target — intraday), LIMIT_TRIPLE (... positional)") and `docs/02_strategy_yaml_guide.md` L15 ("`order_protocol` ... Order placement method") and L124 (example "CO_PLUS_TGT"): operator guides on the group (1) side. They widen the conflict's group (1) and do not change AS-01's result. Also AUD05 L668's "displayed by dashboards" (cited by the writer for L668 but without its dashboard clause): see AS-M01. Other document hits (SYSTEM_MAP, PATHS, `docs/04_db_schema_reference.md`, the legacy audits on 16388 or the handler) repeat facts or describe other topics; none adds intent for this part's subjects. |
| (d) Comments and docstrings | Re-read the docstrings and comments the draft cites; read the whole of OP L1 to L214, CO L1 to L170, LIM L1 to L250, FEE L1 to L125, EE L1 to L119, OM L1 to L45 | All citations accurate except as corrected in A. **Missed:** OP L3927 to L3928 (OrderPlacer "holds the broker adapter directly as self._adapter"; AS-09); OP L134 to L140 (the broker's "Market orders without market protection are not allowed"; AS-15); LD L669 to L675 (OP-LM3's 2026-07-22 header; AS-04, AS-20); the narrower module-docstring OP-LM2, OP L42 to L44 (AS-02, no effect). The H-3 comment (OP L966 to L970) is about FundManager's leverage map; its use as a file-wide rule is an INTERPRETATION (AS-09). |
| (e) Names | `max_429_retries`, `retried_16388`, `rejection_reason`, `suppress_alert`, `_resolve_adapter`, `_persist_entry_orders`, `insert_orders_atomic` | Read as weak intent, as the draft does: CONFIRMED. |
| (f) Log and alert texts | The log names and alert titles cited (OP L1364, L1381, L1407, L1421, L1439, L1715, L4429, L4598, L4613, L4624, L1758) | Accurate: CONFIRMED. |
| (g) Earlier approved records | A04 AUDIT records CS-05, OA-04, CS-07, CL-17, RD-01 read in full at their fields; A04 RECONCILED TOPIC RECORD handoff table (L416); direction Revision 1 section 5 | Cited accurately, except that CL-17's Owner field gives A10 its annotations and branches (A.2). **Missed:** Open Issues Register A04-26 (Resolution: Kite documentation, checked 13-Nov-2026, says cancel and modify carry the variety and "it is important to send the right one"; "question 28 stays deferred to A10"); bears on AS-09 (ii) and AS-06 (v), results unchanged. |
| (h) Rama's recorded intent | `grep -rn -i` for `order_protocol`, `LIMIT_TRIPLE`, `cover order`, `CO_PLUS_TGT` over `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/` | No statement of Rama's intent on the protocol or on any other subject of this part. A04-26 records Rama's answer on the legacy system as OPEN (no statement, none inferred): this supports the draft's "not established" and AS-Q1. CONFIRMED. |
| Tests as stated expectations | `tests/unit/test_order_placer.py` L735 to L760, L2689 to L2692, L2727 to L2730, L2808 to L2816, L2997 to L3000, L3107 to L3110; `tests/unit/test_a3_entry_kill_recheck.py` L152 to L157; `tests/unit/test_alert_direction_eod_29jun.py` L149 to L161 (cited) | Read as documents only, never run; quoted accurately; kept apart from behaviour: CONFIRMED. |

### C.2 Rulings on the intent sources the writer found outside the STUDY inventory

| Source | Cited accurately? | Kept apart from actual behaviour? | Ruling |
|---|---|---|---|
| M21 in full (`docs/web_claude/01_module_instructions/module_21_order_placer.txt` L1 to L212) | Yes: OP2 L16 to L28, OP5 L54 to L75, OP6 L77 to L82, OP7 L84 to L88, OP8 L90 to L98 | Yes (HISTORICAL; "partly replaced" stated as INTERPRETATION in AS.7) | CONFIRMED; one use missed: OP5 step 7 and test list L183 conflict with FIX-068 (AS-31, A.1). M21 OP5 step 1 (L55 to L56, input pre-check) is part AE's subject (AE-05 cites it). |
| LD L620 to L621 (OP-LM header, "locked wins") | Yes | Yes | CONFIRMED; that M21 is the "ad-hoc spec" meant is an INTERPRETATION, stated in AS.7. |
| LD TG6 (L1936 to L1949) | Yes (POST with timeout; 429 sleep up to 5 s, retry once; 5xx retries) | Yes (A14's design) | CONFIRMED as quoted, but incomplete for the use made of it: the later M-A2 deadline (C.1 (a)) bounds the whole send; AS-08 corrected. |
| H-3 comment (OP L966 to L970) | Quote accurate | Yes | CORRECTED in use: its scope is FundManager's leverage map; as a file-wide rule it is an INTERPRETATION (AS-09). |
| H-10 comment (OP L1477 to L1491) | Yes | Yes (a comment that states intended outcomes; not used as proof of runtime) | CONFIRMED (AS-02, AS-03, AS-13). |
| Test docstring `tests/unit/test_order_placer.py` L2809 to L2815 | Yes | Yes (stated expectation; never run) | CONFIRMED (AS-04). |
| ST14 (`core/state_store.py` L2219 to L2224) | Yes | Yes (A03's reader; cited at the interface) | CONFIRMED (AS-06 (v)). |
| Legacy audits' ORDER PLACED findings (AUD05 L669, L695, L705; IA26 L1269 to L1272, L2897, L3915; MASTER_PENDING_01-Aug L1662) | Yes | Yes (HISTORICAL; their production counts are legacy statements, not runtime evidence) | CONFIRMED (AS-11). |

## D. Missed issues
STATUS: DONE

Only one item meets the bar (not cosmetic, changes what is recorded). The other gaps found are corrections to existing records and are
listed in section A (AS-04, AS-08, AS-09, AS-14, AS-31, AS-32; A04 CL-17's disposition) and in section C (missed intent sources).

- **AS-M01 — A15 handoff (interface fact; not an A10 ISSUE; not counted): the ops dashboard displays the strategy files' declared
  `order_protocol`.** FACT: `ops_dashboard/backend/readers/config_reader.py` L60 to L88 loads each `config/strategies/*.yaml` and returns
  `"order_protocol": s.get("order_protocol")` (L79) for display, while every entry is placed with the OrderPlacer default LIMIT_TRIPLE
  (AS-01). HISTORICAL: AUD05 L668 names this ("12/15 YAMLs declare CO_PLUS_TGT (validated by schema, displayed by dashboards) while the
  machine runs LIMIT_TRIPLE unconditionally"). This is the only non-placement reader of the field found, so AS-01's "read by no
  placement code" stays true, but the draft's AS.5 handoff to A15 (readers of the entry row) should also name this reader. Owner A15
  (what the dashboard shows and to whom); A10's side is AS-01. Suggested addition to AS.5, A15 row: "the ops dashboard reads and shows
  the declared `order_protocol` of each strategy file (`ops_dashboard/backend/readers/config_reader.py` L79), which no placement code
  reads (AS-01; AUD05 L668)".

## E. Summary
STATUS: DONE

### E.1 Counts
- Records checked: 32 (AS-01 to AS-32). CONFIRMED 26; CORRECTED 6 (AS-04, AS-08, AS-09, AS-14 point 8, AS-31, AS-32); NOT SUPPORTED 0;
  OUT OF SCOPE 0.
- Allocated items: 65 of 65 disposed exactly once (script). Dispositions CONFIRMED 64; CORRECTED 1 (A04 CL-17: pointer back to the owner
  is not a proper disposition of A10's side).
- Missed issues: 1 (AS-M01, an A15 handoff, not counted). Missed intent sources: 8 (C.1: the M-A2 notifier deadline in configuration and
  loader; CONFIG_GUIDE and the strategy guide; OP L3927 to L3928; OP L134 to L140; LD L669 to L675; Open Issues Register A04-26; M21
  OP5 step 7 / L183 against FIX-068); environment keys bearing on alert delivery named (TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_PRIMARY,
  TELEGRAM_CHANNEL_SECONDARY; names only).
- No classification of an earlier topic's item changed; the draft was not edited.

### E.2 Rulings on the writer's points
1. AS-01: each cited source is on the side stated; the code follows group (2) and not OP9's intent clause — CONFIRMED (two operator
   guides to add to group (1); AS-M01).
2. AS-02: the KNOWN DEFECT test is right; (c) not established, consistent with A04 CS-05's own (c) — CONFIRMED.
3. AS-06 and AS-07: the order of local writes against the broker call and the reconciler comment (OP L1527 to L1531) are cited
   accurately against M21 OP5 and the code — CONFIRMED.
4. AS-11: the ORDER PLACED body facts are correct, read for the first time here (P2-S066 left it unstudied), and within A10's scope (the
   last step of `place()`'s success route; only the alert text counted) — CONFIRMED.
5. Pointers: A04 RD-01 to A04 — proper; A06 WA-07, A08 RT-19, A09 PD-14 to part AE's AE-05 — proper; A06 ET-01 to AE-01 — proper;
   A10-AP-24 to part AX — proper, pending AX's record; A04 CL-17 to A04 — CORRECTED (A10 owns its annotations and branches under CL-17's
   Owner field).
6. Intent sources outside the STUDY inventory: cited accurately and kept apart from actual behaviour, except the H-3 comment's scope
   (AS-09) and TG6's use without the later M-A2 deadline (AS-08).

### E.3 Open points for Claude
1. A04 CL-17: choose whether A10's inline result (A.2) is counted as an A10 ISSUE (ISSUE total 14) or recorded as a non-counted A10-side
   note under CL-17 (total 13).
2. AS-08 part (i), KNOWN DEFECT condition (b): with the synchronous send now stated (M-A2) and confirmed at the call contract, the
   cancel always waits for the alert, up to 8 s at the committed value. Decide the reading of (b) — "the mechanism fails for certain"
   (cancellation is never first) or "the material outcome (a harmful delay) is runtime" — under the A09 AUDIT's single reading of (b);
   if (b) holds, test (c) (persist and registration failures, documented as handled) and (d) (the docstring "Cancellation is first" is
   the only source on the order) explicitly. This checker does not decide it.
3. A04 RD-01: the draft attributes A10's pre-submission quote reads to part AE, but AE holds no RD-01 disposition; confirm at assembly
   that no A10 result is expected for the P1 side (STUDY map row 36: "entry pacing pointer only").
4. Possible double count between AS-11 part (iii) (the alert's "Smart TGT monitoring: ACTIVE" text) and part AX's record for A10-AP-04
   ("`smart_tgt.enabled` is read only to word an alert"): count the divergence once at assembly.
5. A10-AP-24 (part AX): when AX is checked, confirm that its record covers A08 VO-04's recovery side, on which AS-31's pointer depends.
