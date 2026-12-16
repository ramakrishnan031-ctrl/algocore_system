## 9. Part AU5 — CNC GTT protection

Made by script from the AU5 writer's draft (SHA-256 84fe85d81667d45966e626dc4a718bd3e0a322f3dd3602d2b096bc8b62d21059) and its check (SHA-256 e4ae6d787321d1361b73708d9f5ecd6bb7cafa664d9565adaace66727ad06401), with the consolidated resolution applied: 67 operations (AU5-OP-001 onward, ASSEMBLY_OPERATIONS.jsonl), the local intent-source IDs mapped to IS numbers (intent-sources file, section 6), the draft's sections 1 to 9 kept and their headings renumbered (draft section k is section 9.k). The draft's sections 10 to 12 feed sections 12, 13.2 and 15.1.

### 9.1 Scope, method and intent-source search record
STATUS: DONE (14-Dec-2026 IST; the end-of-work clone checks are in 1.1 (b))

Abbreviations (as the writer's brief): CG orders/cnc_gtt.py; CGM orders/cnc_gtt_monitor.py; FEE orders/full_entry_engine.py;
OP orders/order_placer.py; OM orders/order_manager.py (A10; added by this writer); ORC orders/order_reconciler.py (A12); SS core/state_store.py (A03); ZA
broker/zerodha_adapter.py (A04); PM orders/price_math.py (A09); SYS config/system_config.yaml; CL core/config_loader.py
(A02); EV-P5 the evidence file A11_CNC_GTT_PROTECTION_2026-12-12.md; STUDY A11_STUDY_2026-12-12.md. All code line
numbers are at 970aabf and were re-read by this writer.

#### 9.1.1 Clone checks, inputs read, code read, searches run

(a) At start (14-Dec-2026 17:48 IST; the part's start log holds the full lines):
- legacy clone HEAD = 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH; `git --no-optional-locks status --short`:
  nothing: MATCH; read-only check (find for any write bit, `-print -quit`): no output: MATCH.
- algocore_system HEAD = 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH; `git --no-optional-locks status --short`:
  nothing: MATCH.
- Nineteen pinned inputs (briefs, direction, plan REV1, manifest REV2, AU5 slice, the two tools, the STUDY and its
  nine evidence files, the Decision Register): SHA-256 all MATCH. Tool pins re-checked on resume after a context
  compaction (14-Dec-2026 17:56 IST): both MATCH.

(b) At end (14-Dec-2026 18:41 IST; the part's start log holds the full lines):
- legacy clone HEAD = 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH; `git --no-optional-locks status --short`:
  nothing: MATCH; read-only check (find for any write bit, `-print -quit`): no output: MATCH.
- algocore_system HEAD = 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH; `git --no-optional-locks status --short`:
  nothing: MATCH.
- Tool pins: tools/backup_wip_audit.sh and tools/scan_identifiers.py SHA-256 both MATCH the pinned values.

Inputs read: the common brief and the writer's brief in full; the direction (SCOPE, AUDIT METHOD, COVERAGE A to G, FOCUSED
AUDIT QUESTIONS 1 to 8, EVIDENCE AND OUTPUT, SAFETY); plan REV1 sections 2 to 7; manifest REV2 (the AU5 lines and the
counts); inputs/allocation/AU5_ALLOCATION.txt (128 lines: 111 slice lines under headings A to H, every one dispositioned in section 2); STUDY sections 1, 7,
18.6, 19 and 20; EV-P5 in full (L1-2112: 128 statements P5-S001 to P5-S123 and P5-M01 to P5-M05, with every check
note); the EV-HO entries of the 32 inherited items and records of the slice (original owner, classification, status
and treatment as copied unchanged from ledger Revision 3) and EV-P5 section 12; EV-INV rows for CG, CGM, FH-08 and
FH-34; EV-P7 statement P7-S004; Decision Register (searched for GTT and CNC: only D-52's scope text names A11's GTT
work, DR L730); Open Issues Register entry A03-03 (OIR L766-782, Rama's OPEN answer of 10-Nov-2026 on H-05) and the
T2 entry (OIR L1628-1635, A19's; pointer only).

Code read at 970aabf (static reading only): CG L1-262 (whole file); CGM L1-753 (whole file); FEE L56-70, L121-236;
OP L572, L617, L961, L1872-1896, L2525-2556, L2660-2760, L2825-2960, L3128-3365, L3361-3440, L3480-3660; main.py
L1686-1792 (stop calls), L3010-3050, L3061-3088, L3100-3142, L3876-3884, L3952-3961; SYS L138-162, L190-212,
L462-472; CL L336-374, L2024-2046; ZA L686-805, L932-1000; SS L1428-1468, L1772-1793, L2310-2470; core/schema.sql
L1205-1246; ORC L318-337, L424-452, L636-710, L740-800, L824-890, L970-985; PM L27-57, L220-252;
scripts/t2_cnc_gtt_realtest.py L555-600 (A19's file, mapped only, never run); the three DELIVERY strategy files
config/strategies/positional_momentum_long.yaml, positional_sector_rotation.yaml, positional_swing_long.yaml (L1-20).

Searches run (every `git grep` in the legacy clone carried ':(exclude)config/accounts.csv'
':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'; no recursive grep
was used; in algocore_system only the named register and evidence files were searched by file name):
- callers: `place_for_fill`, `\.forget(`, `gtt_for(`, `hydrate_from_store`, `adopt_orphan_gtts`, `CncGttMonitor(`,
  `CncGttPlacer(` (all files); `_place_co_tgt_exit`, `_place_limit_triple_exits(`, `retry_tgt_for_trade`,
  `set_trade_closure_axes` (non-test .py).
- gtt_state methods (non-test .py): `set_gtt_state_needs_review`, `set_gtt_state_status`, `update_gtt_state_legs`,
  `insert_gtt_state`, `touch_gtt_state`, `mark_trade_closed_gtt`, `record_gtt_close_financials`,
  `get_active_gtt_for_trade`, `get_active_gtt_states`, `get_gtt_state_by_id`, `is_gtt`.
- configuration keys (.py, .yaml, .yml, .sql, tests excluded): `delivery_enabled`, `gtt_sl_limit_offset_pct`,
  `gtt_tgt_limit_offset_pct`, `force_intraday_only`; `sl_limit_offset_pct` in CL; `intent:\s*"?DELIVERY` and
  `order_protocol` in strategy YAML files.
- environment variables: `environ` and `getenv` in CG and CGM: none.
- documents: the `place_for_fill`, `hydrate_from_store` and `adopt_orphan_gtts` hits in docs/, PATHS.md and
  config/expected_managers.yaml were opened at the cited lines; `gtt|cnc|delivery` in docs/closure_source_contract.md.
- tests (stated expectations only): test function names in tests/unit/test_cnc_gtt_monitor.py,
  test_cnc_gtt_slice25_p1.py, test_cnc_gtt_slice25_p2.py, test_cnc_gtt_adoption_fix183.py,
  test_f6_leg_held_qty_predicate.py, test_cnc_gtt_step4_wiring.py; four bodies read (section 9).

#### 9.1.2 Method as applied
The eight steps of the common brief section 4 were applied to every allocated item and to each flow of STUDY
section 7: (1) every EV-P5 statement was read, and the STUDY's OPEN QUESTION labels and point index were treated as
leads, not outcomes; (2) intended behaviour was sought in every Document 04 section 5.1 family (1.3), keeping intent
sources (section 9, IS-265 onward) apart from code; stale and contradictory sources are named in the records
(GT-33 for the delivery gate texts; GT-05, GT-07, GT-08, GT-20, GT-23 for the others of AP-30); (3) each key and
each gtt_state method was found by name (1.1), not only by following callers; (4) each flow was traced on the normal,
rejection, exception, retry, restart, shutdown and flag routes; (5) defaults, fallbacks, constants, signs (LONG and
SHORT), rounding and ticks were checked; (6) the Document 04 section 5.3 categories examined are named in each
record; (7) each record carries every field of the common brief section 6; (8) every code fact relied on was
re-proved at 970aabf with this writer's own file:line; where a STUDY statement led, the record says "lead: <ID>";
differences from STUDY statements are in section 11. The Live branch was audited where the code branches on paper
or live (ZA place_gtt L739-754 and modify_gtt L786-801; CGM L393-394 returns no action outside PAPER). Results,
labels, the KNOWN DEFECT test and severity words follow the common brief section 5. Runtime facts stay UNKNOWN /
NOT ESTABLISHED; legacy texts that state runtime facts (for example CGM L26-28 "delivery has traded", the flip notes
of config/expected_managers.yaml L321-324) are HISTORICAL accounts.

#### 9.1.3 Intent-source search record (one row per Document 04 section 5.1 family)
| Family | How searched | What was found (intent-source IDs, section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | SYS L138-162, L190-212, L462-472 read; CL L336-374, L2024-2046 read; core/schema.sql L1205-1246 read; key names grepped (1.1) | SYS L151-154 delivery-gate comment (IS-272); CL L2031-2036 (IS-273); SYS L204-205 and CL L346-350, L357-371 offset comments and validators (IS-318, IS-319); schema comment L1205-1213 (IS-303). Stale: IS-272 and IS-273 say the OCO-GTT is gated on delivery_enabled; replaced by the later P2 guard split (IS-274, IS-275; GT-33) |
| Environment variables (by name only) | `environ`, `getenv` in CG and CGM | none read by P5 code |
| Strategy files | `intent: DELIVERY` and `order_protocol` grepped in config/strategies; the three DELIVERY files read L1-20 | three DELIVERY strategies, each `direction: "LONG"`, `order_protocol: "LIMIT_TRIPLE"` (IS-280); docs/locked_decisions.yaml S6 "CO not available for CNC" (IS-279) |
| Documents and legacy technical records (docs/, the existing technical records) | hits of the caller and key searches in docs/, PATHS.md, config/expected_managers.yaml opened at the cited lines; docs/closure_source_contract.md searched | PATHS.md L351-355 (IS-275, IS-276, IS-309); docs/SYSTEM_MAP.md L1386, L1388 (IS-308, IS-007); config/expected_managers.yaml L321-324 (IS-310); docs/audit/effect_verification_contract_01aug2026.md L177 (IS-311, earlier and stale); docs/closure_source_contract.md L14-20, L30-37, L61 (IS-312); docs/audit/reconciliation_redesign_design_30jul2026.txt L112-116 (IS-323); docs/audit/full_system_audit_04july2026.md L60-64 (IS-316, a HISTORICAL legacy finding); docs/audit/flip_push_plan_04aug2026.md L236-240 and docs/audit/holdings_blind_readers_verdicts_04aug2026.md L38-50 (HISTORICAL accounts of the no-ACTIVE-row gap; cited as leads only) |
| Comments and docstrings | CG, CGM, FEE L121-236, OP at the cited ranges, ORC at the cited ranges, SS L2310-2470, PM L220-252, main.py L3014-3140 read in full | IS-265 to IS-271, IS-006 to IS-307, IS-317, IS-020 to IS-322. Stale or contradictory, named: CG L71-72 and L111-112 (corrected at check: AU5 check D.3; RESOLUTION 6 (AU5)) Draft wording: «Stale or contradictory, named: CG L71-73 and L111-112» (IS-016; GT-33), CG L109-110 (IS-266; GT-01, GT-02), CG L194-197 (IS-269; GT-05, GT-04), OP L2536-2537 (IS-284; GT-07), FEE L146-150 (IS-006; GT-08, GT-03), SS L2405-2406 and CGM L493-494 (IS-300, IS-291; GT-20), CGM L472 cites ":489" (section 11), main.py L3103-3106 and CGM L26-28 (NI-12 notes) |
| Function and variable names | names of CG and CGM functions, `_finalize_gtt_exit`, `_reprotect`, `_safe_delete_gtt`, `_MIN_TRIGGER_DISTANCE_PCT`, `_GTT_CAP_WARN`, `_GTT_CAP_MAX`, `needs_review`, `mark_trade_closed_gtt` | names agree with the docstrings; `_finalize_gtt_exit` used for the external close (GT-13) and `_reprotect` for any non-zero `held` (GT-15, GT-18) are named in the records |
| Log and alert texts | every `_alert`, `_log.error`, `_log.critical` and forensic text in CG and CGM read | alert texts compared with behaviour: "Capital released." (CGM L610-612; GT-16), "Wrong-qty GTT cancelled" (CGM L662-665; GT-21), "closed via GTT" for an external close (GT-13), "Manual intervention required." (CGM L647-649; GT-18) |
| Tests (stated expectations only; never run) | function names of six GTT test files; bodies of four tests read | tests/unit/test_cnc_gtt_monitor.py L206-221 and L291-305 (IS-313); test_cnc_gtt_slice25_p2.py L125-140 (IS-314); test_cnc_gtt_slice25_p1.py L197-208 (IS-315) |
| Earlier approved records (A01 to A10 AUDITs and RECONCILED TOPIC RECORDS, the registers) | the inherited items' entries as copied in EV-HO and EV-P5 section 12 (ledger Revision 3); OIR A03-03 read | A03 H-05 and OIR A03-03; A03 Q-06 to Q-09; A04 OA-17, OA-24, OA-25, RD-05, RD-08, RD-12, RD-16, RD-22, CS-12, PR-01, PR-13, CG-06, CG-15, CL-10; A09 PD-05, PD-19, PD-29, FL-09, XC-10; A02 K-42; A03 H-47, Q-33 to Q-35; A04 RD-29, CG-23 (quoted in section 2.3; none changed) |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | Decision Register searched for GTT and CNC; OIR searched for GTT | no Rama statement of intent about the legacy GTT route; OIR A03-03: Rama answered OPEN on the legacy rule "at most one ACTIVE gtt_state row per open trade" (10-Nov-2026), and the fresh-placement question stays with A11 (answered statically in GT-27) |

#### 9.1.4 Focused questions (direction, FOCUSED AUDIT QUESTIONS) and the records that answer them
- Q5 (a) CNC selection and eligibility gates aligned with intent: GT-33 (the placer holds no gate; MATCH with a
  recorded conflict), GT-36 (construction and reachability), GT-37 (FEE's DELIVERY test), GT-03 (CO path, Depends on
  P7-S129).
- Q5 (b) SL/TGT construction (offsets, rounding, validation): GT-34, GT-35, GT-46, GT-49 (fresh LTP), GT-01, GT-02.
- Q5 (c) GTT placement and the hand-back to A10's code: GT-37, GT-38, GT-04, GT-07, GT-08, GT-02, GT-03.
- Q5 (d) state persistence: GT-04, GT-05, GT-22, GT-44, GT-39, GT-32.
- Q5 (e) monitoring: GT-40, GT-41, GT-09, GT-10, GT-11, GT-12, GT-13, GT-21, GT-24, GT-25.
- Q5 (f) a GTT at the broker without a local row, or a row without a broker GTT; adoption and orphan handling:
  GT-04 (row-less GTT after a persist failure), GT-23 and GT-47 (adoption), GT-43 (sweep), GT-21 (row kept ACTIVE
  with no broker GTT after a mismatch), GT-18 (no row and no GTT after a failed recreate), GT-09 (an empty answer
  read as "no GTT"), GT-11 (a non-active broker status read as missing).
- Q5 (g) modify, cancel, trigger and reconcile paths under duplicate events, partial failures, restart and concurrent
  exits: GT-41 (idempotent close gate), GT-16 (partial failure after the gate), GT-18 (recreate), GT-19 (pre-open
  drain), GT-06 and GT-22 (concurrency and predicates), GT-50 (lock scopes and threads), GT-32 (restart), GT-27 (more
  than one ACTIVE row).
- Q5 (h) product-specific values, tick snapping, offsets and configuration sources consistent: GT-34, GT-36, GT-38,
  GT-42, GT-46, GT-48, GT-14.
- Q7 (AU5's share: the GTT route's states and sources of truth): placer cache (GT-26, GT-23, GT-32), gtt_state (GT-04,
  GT-05, GT-22, GT-20), the trades row (GT-07, GT-16, GT-17), the broker GTT list (GT-09, GT-11, GT-12), holdings and
  positions (GT-10, GT-09); divergence points are named in those records; AU7 consolidates.
- Q8 (AU5's keys): GT-48 (definitions, defaults, validators, read sites, overrides, hardcoded constants), GT-33
  (`delivery_enabled`, `force_intraday_only`, `trade_type` at A11's side), GT-34 (`capital.sl_limit_offset_pct` as the
  TGT offset); production values UNKNOWN / NOT ESTABLISHED (P5-S117 (a)).

### 9.2 Disposition of every allocated item
STATUS: DONE (every one of the 111 slice lines (the file has 128 lines: 111 slice lines plus its title, section headings and blank lines) is dispositioned once below: section A 30 in 2.1; section B 30 in
2.3; sections C and D 0 lines (2.2); section E 32 in 2.4; section F 2 in 2.5; section G 15 in 2.6; section H 2 in
2.6 (c))

#### 9.2.1 Points for the AUDIT (slice section A; 30 lines A-138 to A-167 = P5 AP-01 to AP-30, as indexed in P5-S118)
| Item | Subject in brief | Disposition (with words) | Record(s) |
|---|---|---|---|
| A-138 AP-01 | placer stores `delivery_enabled`, never reads it | CONFIRMED (CG L76; no read in CG). Result: the absence of a gate in the placer is what the later P2 sources intend (MATCH with a recorded conflict); CG L9-12 is the "Phase 1 scope" text, not a gate text (as P5 CHECK A corrected); CG L71-72 and L111-112 are stale texts (corrected at check: AU5 check B, A-138; AU5 check D.3; RESOLUTION 6 (AU5)) Draft wording: «CG L71-73 and L111-112 are stale texts», named | GT-33 |
| A-139 AP-02 | TGT limit offset = `capital.sl_limit_offset_pct` | CONFIRMED (main.py L3030). Result MATCH: three intent sources say the TGT leg reuses the small intraday offset | GT-34 |
| A-140 AP-03 | no positivity / limit-vs-trigger check after calc_gtt_limit_price; ValueError vs "Raises BrokerError" | CONFIRMED (CG L115-121; PM L243-252). EXTENDED: the helper's ValueError leaves place_for_fill before any broker call and is handled by the callers as a non-LTP error (GT-02) | GT-01 |
| A-141 AP-04 | straddle requires sl < LTP < tgt whatever the side; no GTT for a short | CONFIRMED (CG L253). Result MATCH: every source that describes the route (PM L238; ZA L694, L718; core/schema.sql L1223) describes it as long; PM L236 and L250-251 state and compute a generic BUY leg "(exits a SHORT)", and FEE L152 can pass a BUY exit side, but the helper's generic BUY leg is not a route source (corrected at check: AU5 check B, A-141; RESOLUTION 6 (AU5)) Draft wording: «Result MATCH: every intent source found describes a long-only delivery route» | GT-35 |
| A-142 AP-05 | placer refusals and helper ValueError not LTP-classified; emergency exit and hard kill | CONFIRMED (OP L3330-3359; CG L246-262). EXTENDED: any exception other than BrokerError or OrderRejectedError (for example A09's ValueError, PM L244-247, L252), and any BrokerError without code 16418 or the two keywords (for example the limiter's BrokerRateLimitError raised before the adapter's try, ZA L739, broker/rate_limiter.py L191, L215, a BrokerError by core/exceptions.py L243; A04's), takes the same route. (corrected at check: AU5 check B, A-142; AU5 check C, C-M4; RESOLUTION 6 (AU5)) Draft wording: «any exception other than BrokerError or OrderRejectedError (for example one raised before the adapter's try, ZA L739; A04's) takes the same route.» MATCH part: the straddle refusal reaching the emergency exit is what its own message intends | GT-02 |
| A-143 AP-06 | CO_PLUS_TGT exit path has no `is_gtt` test | CONFIRMED (OP L3190-3326). NARROWED as to reachability: no trade entered by this process reaches `_place_co_tgt_exit` (OP L572, L961; main.py L3061; lead: P7-S004); Depends on P7-S129 | GT-03 |
| A-144 AP-07 | returned id unchecked; non-numeric id; persist failure logged only; `exits_verified = 1` regardless | CONFIRMED (CG L131-149, L222-227; ZA L750; OP L2546-2552). EXTENDED: a failed leg UPDATE after a modify leaves the row's old quantity, which the next pass can read as a quantity mismatch and answer by deleting the broker GTT, against CG L196-197 "the reconcile adopts/heals it" | GT-04 |
| A-145 AP-08 | leg update matches gtt_id only vs "the existing ACTIVE row" | CONFIRMED (CG L194-215; SS L2345-2368) | GT-05 |
| A-146 AP-09 | placer lock covers the cache only; no shared lock across the four paths | CONFIRMED (CG L123-124, L140-141; CGM L190, L224-245; ORC L640) | GT-06 |
| A-147 AP-10 | `_finalize_cnc_gtt` drops a verification-write failure with no log; "lands in Phase 2" | CONFIRMED (OP L2532-2552) | GT-07 |
| A-148 AP-11 | TGT-only retry route has no DELIVERY gate vs FEE's "SINGLE centralized gate" | CONFIRMED (FEE L146-150, L213-236). EXTENDED: the route is stopped for a GTT-protected trade by Guard 1 (OP L2687-2695) unless an SL order row exists for it; with such a row the exit retry's diversion (OP L3532-3542) reaches it; a second reach does not pass through the exit-retry queue: A12's in-flight entry recovery flags `needs_tgt_retry` and relies on G5b for the SL (ORC L4434-4463), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach `retry_tgt_for_trade` (orders/tgt_retry_manager.py L313) with an SL row (INTERPRETATION; A12's code a pointer); Depends on P7-S130 for the exit-retry reach only (corrected at check: AU5 check B, A-148; AU5 check G point 2; RESOLUTION 6 (AU5)) Draft wording: «reaches it; Depends on P7-S130» | GT-08 |
| A-149 AP-12 | empty broker answers used as data vs the Y4 no-data rule | CONFIRMED (CGM L437-440). EXTENDED: three routes, as GT-09: with holdings empty and the GTT listed, rung 4 deletes the live GTT and finalises the open trade (CGM L519-526); with both empty, rung 4 finalises it and the live GTT is deleted by the next pass's sweep as a leak (L527-528, L336-357); with the GTT list empty and the holding intact, rung 5 recreates a second GTT (L531-533). The Y4 texts (CGM L24-25, L435-436) govern squarely a None answer, a genuine empty list only under a reading, and IS-466 (CGM L366-374, L383-391) states the all-empty outcome knowingly for paper (corrected at check: AU5 check B, A-149; RESOLUTION 6 (AU5)) Draft wording: «EXTENDED: the ladder then deletes a live GTT (rung 4) or finalises the trade and leaves its live GTT to the next pass's sweep (CGM L519-528, L347-357)» | GT-09 |
| A-150 AP-13 | `held` is the account's quantity, not the trade's | CONFIRMED (CGM L453-482). EXTENDED: after a full GTT exit, shares of the symbol outside the trade make `held` > 0 and the ladder re-protects them (CGM L504-507) | GT-10 |
| A-151 AP-14 | any broker status other than "active"/"triggered" treated as missing | CONFIRMED (CGM L498-541, L631) | GT-11 |
| A-152 AP-15 | ladder compares no triggers, leg prices, leg quantities or trade status | CONFIRMED (CGM L486-541) | GT-12 |
| A-153 AP-16 | external close finalised as "GTT_EXIT" after an unchecked delete | CONFIRMED (CGM L519-526, L714-718). EXTENDED: the operator alert is a WARNING "closed via GTT ... Capital released." (CGM L610-612), and a failed delete is retried only by the next pass's sweep | GT-13 |
| A-154 AP-17 | exit price: last same-symbol same-side fill, else LTP, else entry; no label; errors swallowed; exit time = pass time | CONFIRMED (CGM L692-712; SS L2459-2465). EXTENDED: the trades match has no product or order-id filter (CGM L697-700) | GT-14 |
| A-155 AP-18 | P&L and release use `trades.qty_filled`; a re-protect books nothing for the filled part | CONFIRMED (CGM L561, L615-621) | GT-15 |
| A-156 AP-19 | close commits the CLOSED gate first, then release, financials, publication, CLEANED separately; unconditional alert; 0.0 entry | CONFIRMED (CGM L552-612) | GT-16 |
| A-157 AP-20 | GTT route writes neither closure axis | CONFIRMED (SS L2430-2434, L2459-2465; SS L1772-1792 has one non-script caller, ORC L1340) | GT-17 |
| A-158 AP-21 | `_recreate` retires the old row first; latch on the retired row; trade leaves monitor and reconciler exclusion | CONFIRMED (CGM L623-650; ORC L866-870). EXTENDED: on the F6 route the re-placement reuses the fired triggers (CGM L633-635), so the straddle test refuses it whenever the LTP is still beyond the fired trigger (CG L253-257) | GT-18 |
| A-159 AP-22 | pre-open drain re-places with the queued quantity; no re-read of GTT list or holding | CONFIRMED (CGM L675-689). MATCH part: the row is re-fetched as the docstring says | GT-19 |
| A-160 AP-23 | no code clears `needs_review` while texts describe a clear | CONFIRMED (SS L2404-2412; CGM L493-496; callers CGM L646, L661 only) | GT-20 |
| A-161 AP-24 | quantity mismatch deletes the GTT, latches, leaves the row ACTIVE | CONFIRMED as fact. NARROWED as to result: delete, latch, no recreate, no soft kill and the row kept ACTIVE are what the sources describe (MATCH parts); the ISSUE part is the alert text, which says the GTT was cancelled whether or not one was present or deleted | GT-21 |
| A-162 AP-25 | no gtt_state UPDATE carries a from-state predicate | CONFIRMED (SS L2345-2421) | GT-22 |
| A-163 AP-26 | adoption binds by symbol only; no cache entry; `last_verified_at` without holding comparison | CONFIRMED (CGM L159-253; SS L2338-2342). NARROWED: binding by symbol with the 0 / >1 / already-ACTIVE refusals is the documented design (MATCH part). EXTENDED: a second GTT follows only where this process's cache lacks the trade's entry (a restart between the placement and the adoption, main.py L3039 before L3880; or a GTT not placed by this process's placer); there a later place_for_fill for the adopted trade places a second GTT and inserts a second ACTIVE row; after an in-process persist failure the cache already holds the id (CG L140-141 before L145-149), so a later `place_for_fill` modifies the adopted GTT; (corrected at check: AU5 check B, A-163; RESOLUTION 6 (AU5)) Draft wording: «EXTENDED: with no cache entry, a later place_for_fill for the adopted trade places a second GTT and inserts a second ACTIVE row;» Depends on P7-S130 | GT-23 |
| A-164 AP-27 | M2 soft kill and cap alerts repeat every pass, no latch | CONFIRMED (CGM L134-142, L329-334, L720-728) | GT-24 |
| A-165 AP-28 | an exception in a pass abandons later rows and the sweep; ERROR log only | CONFIRMED (CGM L108-156; ORC L435-439, L684-689). EXTENDED (lead: P5-M03): an unexpected payload shape raises outside the try at CGM L261-266 and at CGM L738 | GT-25 |
| A-166 AP-29 | hot cache keeps an entry for a trade closed by another route | CONFIRMED (CG L91-96; `forget` only at CGM L606, L632). Result UNKNOWN / NOT ESTABLISHED: no defect demonstrated | GT-26 |
| A-167 AP-30 | intent texts that differ from the code | CONFIRMED; each text dispositioned with its subject: CG L71-72 and L111-112 (GT-33) (corrected at check: AU5 check B, A-167; AU5 check D.3; RESOLUTION 6 (AU5)) Draft wording: «CG L71-73 and L111-112 (GT-33)», CG L109-110 (GT-01), CG L194-197 (GT-05), OP L2536-2537 (GT-07), CGM L286-287 (GT-23), FEE L146-150 (GT-08), SS L2405-2406 and CGM L493-494 (GT-20) | GT-33, GT-01, GT-05, GT-07, GT-23, GT-08, GT-20 |

#### 9.2.2 UNKNOWN items allocated to AU5, and the part-level H34 list
- Consolidated UNKNOWN items (slice section D): none allocated (0 lines). Open Issues Register entries (slice section
  C): none allocated (0 lines).
- The inherited items that are themselves UNKNOWN (L1-016, L1-032, L1-039, L1-041, L1-055) stay UNKNOWN / NOT
  ESTABLISHED (no new admissible evidence exists): records GT-27, GT-28, GT-29, GT-30, GT-31, each with any separate
  static ISSUE named.
- Part-level H34 list, P5-S117 (a) to (m), item by item (each result kept UNKNOWN / NOT ESTABLISHED):

| Item | Static side checked (FACT at 970aabf) | Result | Separate static record(s) |
|---|---|---|---|
| (a) production values of the keys and gates; whether a DELIVERY trade reached the GTT route | committed SYS L142 `force_intraday_only: false`, L149 `trade_type: BOTH`, L155 `delivery_enabled: true`, L204-205 offsets; three DELIVERY strategy files with `enabled: true` (FACT about the files) | UNKNOWN / NOT ESTABLISHED (production values) | GT-33, GT-48, GT-36 |
| (b) empty or None broker answers while GTTs or positions existed | ZA turns a None answer into `[]` (ZA L945 `list(res or [])`; holdings L993; A04 RD-05); CGM adds `or []` (CGM L438-440) and uses the result as data | UNKNOWN / NOT ESTABLISHED (server behaviour) | GT-09 (ISSUE) |
| (c) broker answer to a 0.0 leg or non-positive quantity; a dict without "trigger_id" | CG sends unchecked legs (CG L115-138); ZA L750 makes "None" of a missing trigger_id | UNKNOWN / NOT ESTABLISHED | GT-01, GT-04 (ISSUE) |
| (d) rejection texts and codes for place_gtt and modify_gtt | OP L3344-3357 classifies only code 16418 and two texts | UNKNOWN / NOT ESTABLISHED | GT-02 (ISSUE) |
| (e) a place_gtt raise after the broker accepted the GTT | ZA L739 (limiter before the try), L741-748 (translation); CG has no retry (CG L131-138); such a GTT is met by adoption or left alone by the sweep | UNKNOWN / NOT ESTABLISHED | GT-04, GT-23, GT-43, GT-38 |
| (f) order of the trades list; trigger_values-to-orders correspondence | CGM L696 walks `reversed(get_trades())`; CGM L267-269 pairs triggers and orders by index, then sorts by trigger | UNKNOWN / NOT ESTABLISHED (L1-039 stays UNKNOWN) | GT-14, GT-29, GT-23 |
| (g) same shares in holdings and positions; negative holdings totals | CGM L453-458 sums every holdings row as given; L459-482 clamps positions at 0 | UNKNOWN / NOT ESTABLISHED (L1-041 stays UNKNOWN) | GT-10, GT-30 |
| (h) broker GTT statuses other than "active" and "triggered" | CGM L498-501 tests only those two strings | UNKNOWN / NOT ESTABLISHED | GT-11 (ISSUE) |
| (i) whether the interleavings occurred (two ACTIVE rows, overwritten status, stale leg update) | no shared lock (GT-06); no from-state predicate (GT-22); three static routes to a second ACTIVE row (GT-27) | UNKNOWN / NOT ESTABLISHED (L1-016 stays UNKNOWN) | GT-06, GT-22, GT-27 |
| (j) a stop inside a finalisation or recreate; CLOSED "GTT_EXIT" trades lacking financials or release | separate commits CGM L552, L582-593, L605; recreate L631-636 | UNKNOWN / NOT ESTABLISHED | GT-16, GT-18 |
| (k) which exit-price source each GTT close used | none stored or logged (CGM L564, L607-609) | UNKNOWN / NOT ESTABLISHED (L1-055 stays UNKNOWN) | GT-14, GT-31 |
| (l) how long broker calls and store writes held the threads | blocking calls named in GT-50 | UNKNOWN / NOT ESTABLISHED | GT-50 |
| (m) whether scripts/t2_cnc_gtt_realtest.py was run and which database its store opened | script L583-592 builds the placer on `_open_throwaway_store` (A19's) | UNKNOWN / NOT ESTABLISHED (L1-032 stays UNKNOWN; OIR T2 entry is A19's) | GT-28 |

#### 9.2.3 Inherited items and records (slice section B; 30 lines), then the added side
Original entries are quoted unchanged as EV-P5 section 12 copies them from ledger Revision 3 (an ellipsis "…" is in
that copy). Nothing in another topic's record is changed, reclassified, answered or closed; a prior topic's KNOWN
DEFECT (none here) would keep that topic's record. Where the manifest names other parts ("also:"), AU5 gives the
disposition below and the other parts record their own sides.

| Item (slice line) | Original topic, ID, owner, classification, status and treatment (quoted unchanged) | A11's side (this audit) | Record(s) |
|---|---|---|---|
| B-016 L1-016 | A03 H-05 — "UNKNOWN: whether more than one ACTIVE `gtt_state` row can exist for an open trade". Owner: "A11 (the flows); A03 (the DDL)." Classification: "UNKNOWN / NOT ESTABLISHED; FACT". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)" Treatment: "OPEN" | Stays UNKNOWN / NOT ESTABLISHED. Static: no uniqueness on trade_id; three A11 routes to a second ACTIVE row, each needing an interleaving or a prior state (a cache miss after a failed boot hydration or after adoption of a GTT that this process's cache does not hold, namely a restart between placement and adoption, main.py L3039 before L3880, or a GTT not placed by this process's placer (after an in-process persist failure the cache already holds the id, CG L140-141 before L145-149); (corrected at check: AU5 check B, B-016; AU5 check E, B-016; RESOLUTION 6 (AU5)) Draft wording: «a cache miss after a failed boot hydration or after adoption;» two concurrent placements; adoption against a placement); M2 detects it afterwards | GT-27; static ISSUEs GT-06, GT-23, GT-24 |
| B-022 L1-022 | A03 Q-06 — "The GTT exit is a sequence of separate commits: a stop or a failure after the CLOSED gate leaves a closed trade without financials or capital release, which no later pas…". Owner: "A11 (sequence and alert); A09 (capital release); A03 (the separate transactions and the guard predicates); the closure-axis wiring with part P (`set_trade_closure_axes`)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A03 treatment group TG2 (AGREED, 11-Nov-2026)" | A11 side ISSUE: the sequence, the unconditional "Capital released." alert and the absence of a completing path re-proved | GT-16; GT-17 (closure axes) |
| B-023 L1-023 | A03 Q-07 — "The GTT recreate commits the old row's status before the new GTT is placed; a persist failure of the new row is only logged; the failure mark can land on a row the recon…". Owner: "A11; A03 (the separate transactions)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A03 treatment group TG2 (AGREED, 11-Nov-2026)" | A11 side ISSUE (KNOWN DEFECT contested): the latch lands on the retired row; on the F6 route the re-placement reuses the fired triggers | GT-18 |
| B-024 L1-024 | A03 Q-08 — "The `needs_review` latch has a clear operation in the API but no code path clears it". Owner: "A11; A03 (the setter)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A03 treatment group TG5 (AGREED, 11-Nov-2026)" | A11 side ISSUE: no A11 path clears; CGM's "or the state changes" is not implemented | GT-20 |
| B-025 L1-025 (also AU3, AU6) | A03 Q-09 — "Status setters without a from-state predicate or a match check (GTT, PB-01, retest, innings, order reconciliation), and the GTT legs update against its caller's "ACTIVE"…". Owner: "A03 (setters); A11 (GTT, innings, smart target), A18 (PB-01), A08 (retest), A12 (order reconciliation status)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A03 treatment group TG5 (AGREED, 11-Nov-2026)" | AU5 disposition for the GTT part: ISSUE re-proved for every gtt_state UPDATE and for the legs update; the innings and smart-target parts are AU3's and AU6's sides | GT-22, GT-05 |
| B-032 L1-032 | A03 U-28 — "UNKNOWN: whether modules imported by `t2_cnc_gtt_realtest.py` open the live database". Owner: "A19 (A11 for the placer)." Classification: "UNKNOWN / NOT ESTABLISHED". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)" Treatment: "OPEN" | Stays UNKNOWN / NOT ESTABLISHED. Static: the script builds the placer with a store from `_open_throwaway_store` and calls hydrate_from_store and place_for_fill; the placer opens no database itself | GT-28 |
| B-034 L1-034 | A04 OA-17 — "Broker answers taken unchecked: `str()` of the order id, `place_gtt`'s "trigger_id" fallback and `get_gtts`' `list(res or [])` hide a missing answer from the callers' ow…". Owner: "A04 (the conversions); A10, A11 (the callers' checks)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A04 treatment group TG10 (AGREED, 13-Nov-2026)" | A11 side ISSUE: the placer checks no id form; the monitor uses an empty list as data against its Y4 rule | GT-04, GT-09 |
| B-036 L1-036 | A04 OA-24 — "`place_gtt` accepts a `tag` and uses it nowhere, so the callers' tags are dropped and a GTT placed under an unknown outcome carries no caller-chosen identifier". Owner: "A04 (the parameter); A11 (the GTT placer and monitor)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A04 treatment group TG13 (AGREED, 13-Nov-2026)" | A11 side: CG passes `tag` (CG L137) and CGM passes "recreate" (CGM L636); no A11 path relies on a tag; a GTT accepted under a raise is either adopted by symbol or left standing (no retry in CG) | GT-38; GT-04, GT-23, GT-43 |
| B-037 L1-037 | A04 OA-25 — "No validation in the GTT, cancel and modify actions, and no tick snapping in the GTT actions, although FIX-181 calls the snap the net for "ALL placements"". Owner: "A04." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A04 treatment group TG13 (AGREED, 13-Nov-2026)" | A11 side: the placer snaps triggers (nearest) and limits (down for SELL), fetches a fresh LTP and validates straddle and distance; it checks no limit for positivity or against its trigger | GT-46, GT-35, GT-01 |
| B-039 L1-039 | A04 RD-08 — "UNKNOWN: the order of the broker's order-history and trades lists, on which "the last element is the latest" rests". Owner: "A04 (part RD); part MO, A11 and A12 for the callers' reading." Classification: "UNKNOWN / NOT ESTABLISHED". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)" Treatment: "OPEN" | Stays UNKNOWN / NOT ESTABLISHED. Static: one reliance, `reversed(get_trades())` in `_resolve_exit_price` | GT-29; static ISSUE GT-14 |
| B-041 L1-041 | A04 RD-16 — "UNKNOWN: holdings rows with a negative total, a non-CNC product or a repeated symbol are passed through as they come". Owner: "A04 (part RD); A11 for the GTT monitor's use." Classification: "UNKNOWN / NOT ESTABLISHED". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)" Treatment: "OPEN" | Stays UNKNOWN / NOT ESTABLISHED. Static: every holdings row summed whatever its product or sign; a negative total reaches the F6 re-protect with that value when the GTT is triggered | GT-30; static ISSUE GT-10 |
| B-042 L1-042 | A04 RD-22 — "`get_holdings`: translation and the carried-holdings design". Owner: "A04; A11 (caller)". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)" Treatment: "n/a (MATCH)" | A11 side: `held` = holdings (all rows) + same-day CNC positions clamped at 0; the A04 record keeps its MATCH; the A11 use of the account-level figure is an A11 ISSUE | GT-10 |
| B-046 L1-046 | A04 CS-12 — "`get_gtts` hands the SDK's own GTT payload to the CNC GTT monitor, which parses the broker's schema itself". Owner: "A04 (the GTT reads' untranslated return) and A11 (the monitor's parsing); boundary." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A04 treatment group TG17 (AGREED, 13-Nov-2026)" | A11 side ISSUE: id and status only in the ladder; legs parsed only by adoption; two unexpected shapes raise outside any try | GT-12, GT-25, GT-23 |
| B-050 L1-050 | A04 PR-01 — "The resolver is declared the single source of product codes, but two A04 order paths act on the literal "CNC": the delivery lock compares it and every OCO-GTT sends it (…". Owner: "A04 (the adapter's lock and GTT default); A02 (the keys, K-06); A11 (`orders/cnc_gtt.py`, which passes no product)." Classification: "ISSUE; FACT; INTERPRETATION; HISTORICAL". Status: "AGREED" Treatment: "A04 treatment group TG24 (AGREED, 13-Nov-2026)" | A11 side: CG passes no product (both GTT actions carry ZA's default "CNC", ZA L713, L768); CGM passes the literal "CNC" to costs and maps it to DELIVERY for the release; agrees with SYS L157-160 at the committed values | GT-38, GT-42 |
| B-051 L1-051 | A04 PR-13 — "A symbol's broker position is derived by at least four rules: the helper sums every row, end of day keeps the last intraday row's absolute quantity, the reconciler keeps…". Owner: "A04 (the helper's docstring and its role); A13 (`_is_position_flat`, unused; the sweep); A12 (end of day's map; the reconciler's snapshot; the two reconcile scripts' maps); A11 (the CNC GTT monitor)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A04 treatment group TG25 (AGREED, 13-Nov-2026)" | A11 side ISSUE: a fifth rule (holdings summed as given plus CNC positions clamped at 0), account-level | GT-10 |
| B-052 L1-052 (also AU4) | A04 CG-06 — "One calculator, three sources for its `product`: the normal exit path derives it from the order protocol (never "CNC"; an unknown protocol defaults to "MIS"), the reconc…". Owner: "A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A04 treatment group TG26 (AGREED, 13-Nov-2026)" | AU5 disposition for the GTT side: the literal "CNC" (CGM L577) is correct for the only trades this path closes (MATCH part, GT-42); the exit price it costs is unlabelled (GT-14); the exit-fill side is AU4's | GT-42, GT-14 |
| B-055 L1-055 | A04 CG-15 — "UNKNOWN: in Live every stored charge is an estimate from configured rates (on CHECK1, CHECK4 and GTT closes sometimes on an estimated exit price), never a broker-reporte…". Owner: "A04 (the estimate); A09 and A13 (its use in capital and the daily-loss limit); A12 and A11 (the exit-price resolution and its label)." Classification: "UNKNOWN / NOT ESTABLISHED; HISTORICAL; OPEN QUESTION". Status: "UNKNOWN / NOT ESTABLISHED (no treatment)" Treatment: "OPEN" | Stays UNKNOWN / NOT ESTABLISHED. Static: the exit price source is not stored or logged; charges are the estimate with product "CNC" | GT-31; static ISSUE GT-14 |
| B-084 L1-084 (also AU2) | A09 PD-05 — "`marketable_limit_price`'s "Raises" omits the negative-buffer error, and its result is not checked: a SELL at an LTP of about one tick, like a GTT SELL leg at a trigger…". Owner: "A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface)." Classification: "ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISSUE parts: the "Raises" omits the negative-buffer error (wording) (…) (AUDIT line 970)". Status: "OPEN QUESTION" Treatment: "A09 batch 2, group PD-A, T3: treatment OPEN (Open Issues Register A09-37)" | AU5 disposition for the GTT placer side: the placer does not check the helper's result (a 0.0 SELL limit can be sent) and its ValueError is handled as a non-LTP error; the emergency-exit side is AU2's | GT-01, GT-02 |
| B-088 L1-088 | A09 PD-29 — "A01 C36d's A09 side: the adapter's private `_resolve_tick` as the GTT placer's tick function, and the risk engine's private `_max_open`". Owner: "MATCH (A09 side): the private tick function hands the helpers a positive tick, so their contracts hold on this route; the coupling itself is A01's (C36d: ISSUE (minor; a design coupling); group I, AGREED; unchanged); the risk eng…". Classification: "MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)". Status: "n/a (MATCH)" Treatment: "n/a (MATCH)" | A11 side MATCH: `_safe_tick` keeps a positive tick and falls back to 0.05 on a non-positive result or an exception | GT-36 |
| B-089 L1-089 (also AU4) | A09 FL-09 — "`release_used` frees the committed margin of the caller's bucket and quantity, with no check against the commit, no exactly-once guard of its own and no validation of it…". Owner: "A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (th…". Classification: "ISSUE, with MATCH parts and latent parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (viii) a conflict between sources that the code resolves one…". Status: "OPEN QUESTION" Treatment: "A09 batch 5, group FL-D, T3: treatment OPEN (Open Issues Register A09-54)" | AU5 disposition for the GTT close side: entry price and `qty_filled` from the trades row; release only when both are positive; once per trade only by the close gate; the exit-fill side is AU4's | GT-15, GT-16, GT-41 |
| B-128 R-19 | A02 K-42 "[table L2309; not in AFR] MATCH (AUDIT table; not in AFR)" — "`delivery_enabled` (L155; 1)". Owner text: "A04, A09, A11" | A11 side MATCH (with a recorded conflict): the placer receives and never reads it; GTT ops are deliberately not gated | GT-33 |
| B-136 R-27 | A03 H-47 "[table L1075; not in AFR] MATCH (AUDIT table; not in AFR)" — "Status CHECKs of three newer tables". Owner text: "A11, A08, A18; A03" | A11 side: the gtt_state CHECK admits six statuses; A11 code writes four (ACTIVE, TRIGGERED, EXPIRED, CLEANED); the record keeps its MATCH; the unwritten CANCELLED and REJECTED are part of GT-11 | GT-44, GT-11 |
| B-140 R-31 | A03 Q-33 "[table L2260; not in AFR] MATCH (AUDIT table; not in AFR)" — "GTT row insert and reads". Owner text: "A11; A03" | A11 side MATCH: inserts CG L210-221, CGM L234-240; reads CG L174, CGM L128, L190, L224, L339, L683 | GT-44 |
| B-141 R-32 | A03 Q-34 "[table L2261; not in AFR] MATCH (AUDIT table; not in AFR)" — "GTT close gate". Owner text: "A11; A03" | A11 side MATCH: `mark_trade_closed_gtt` gate and the dup branch | GT-41 (commit order: GT-16) |
| B-142 R-33 | A03 Q-35 "[table L2262; not in AFR] MATCH (AUDIT table; not in AFR)" — "GTT close financials". Owner text: "A11; A03" | A11 side MATCH for the call and its predicate; its run only inside the release's try and only when entry price and quantity are positive is part of GT-16 | GT-42, GT-16 |
| B-146 R-37 | A04 RD-29 "[table L2881; not in AFR] MATCH (AUDIT table; not in AFR)" — "`get_trades`: translation of the day's fills". Owner text: "A04 (A11, A12 callers)" | A11 side: one caller, `_resolve_exit_price`; the record keeps its MATCH; the match rule's weaknesses are A11's (GT-14) | GT-45, GT-14 |
| B-150 R-41 (also AU4) | A04 CG-23 "[table L4963; not in AFR] MATCH (AUDIT table; not in AFR)" — "The backstop wiring of `round_trip_costs_or_zero` (E4) and the GTT close's "CNC"". Owner text: "A04 (the wrapper); A12, A11 (the calls)" | AU5 disposition for the GTT side: MATCH (CGM L572-580 with the shared calculator, main.py L3120); the exit-fill side is AU4's | GT-42 |
| B-158 R-49 (also AU1, AU2) | A09 PD-19 "[table L1156; not in AFR] MATCH (AUDIT table; not in AFR)" — "`calc_sl_price`, `calc_tgt_price` and `calc_gtt_limit_price`: formulas and contracts (components of STUDY section 3.1)". Owner text: "MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (the GTT helper's "Raises" is complete, unlike PD-04's and PD-05's). Owner A09; A10 and A11 (the callers, interface). The copies of t…" | AU5 disposition for the GTT placer side: MATCH for the calls (rounded triggers, configured offsets); the unchecked result is GT-01; `calc_tgt_price` at OP L2872-2879 and L3565 is a D-49 carve-out call, cited only (D-49, D-52 D1) | GT-46, GT-01 |
| B-159 R-50 | A09 XC-10 "[table L3807; not in AFR] MATCH (AUDIT table; not in AFR)" — "The three delivery switches `force_intraday_only` (SYSCFG L142, false), `trade_type` (L149, BOTH) and `delivery_enabled` (L155, true) at A09's side (…". Owner text: "MATCH (A09 side of K-40 to K-42): the switches gate strategies and the broker boundary, as their comments state, and A09 code does not read them; K-05's ISSUE (the readers' predicates and defaults) has no A09 reader amo…" | A11 side: no P5 code reads the three switches as a gate | GT-33 |
| B-164 M2 A04 CL-10 | "CL-10 (main.py L3034 gives the adapter's private _resolve_tick to CncGttPlacer, "A11")" (D-42 (2) form: list with a pointer; no extra fieldwork) | pointer: main.py L3034 `tick_fn=broker_adapter._resolve_tick`; its use through `_safe_tick` | GT-36 |

Added side only (manifest "also: AU5"; the primary part gives the disposition):
| Item | Original entry (quoted unchanged) | A11-side facts (this audit) | Record(s) |
|---|---|---|---|
| L1-040 A04 RD-12 (disposition in AU3) | "`get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some callers read the 0.0 as a price; a requested symbol missing from the answer…". Owner: "A04 (part RD, the convention); A11 (smart-target manager), A12 (G5b) and A07 (screener) for the callers' handling (boundary; part CS maps the callers)." Classification: "ISSUE; FACT; INTERPRETATION". Status: "AGREED" Treatment: "A04 treatment group TG15 (AGREED, 13-Nov-2026)" | the placer treats a 0.0 or missing LTP as no LTP and raises (CG L240-248); `_resolve_exit_price` takes the quote only when truthy and positive, else the entry price (CGM L703-712) | GT-49 (disposition in AU3) |
| R-10 A04 RD-05 (disposition in AU4) | "[record L2670; AFR L796] ISSUE; FACT; INTERPRETATION | AGREED" — "`get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no ord…". Owner text: "A04 (part RD); A11, A12, A13 and part PR for the consumers' decisions (boundary)." | the monitor adds `or []` and uses the empty list as data; through the ladder an empty holdings or GTT list can delete a live GTT or finalise an open trade | GT-09 (disposition in AU4) |

#### 9.2.4 Function coverage (slice section E; 32 lines E-109 to E-140)
| E-ID | Function (lines at 970aabf) | Outcome (record IDs) |
|---|---|---|
| E-109 | `CncGttPlacer.__init__` (CG L58-85) | audited: `delivery_enabled` stored, never read (GT-33); quote and tick defaults, store optional, cache and lock (GT-36, GT-50) |
| E-110 | `CncGttPlacer.gtt_for` (CG L87-89) | audited: no non-test caller (git grep; only tests/unit/test_cnc_gtt_slice25_p2.py L116, L118) (GT-38) |
| E-111 | `CncGttPlacer.forget` (CG L91-96) | audited: callers CGM L606 and L632 only (GT-26, GT-18) |
| E-112 | `CncGttPlacer.place_for_fill` (CG L98-164) | audited: GT-01, GT-02, GT-04, GT-34, GT-35, GT-38, GT-46 |
| E-113 | `CncGttPlacer.hydrate_from_store` (CG L166-187) | audited: GT-39 (MATCH), GT-32 (failure dropped after ERROR) |
| E-114 | `CncGttPlacer._persist_state` (CG L190-227) | audited: GT-04, GT-05 |
| E-115 | `CncGttPlacer._safe_tick` (CG L229-234) | audited: GT-36 |
| E-116 | `CncGttPlacer._fresh_ltp` (CG L236-248) | audited: GT-02, GT-49 |
| E-117 | `CncGttPlacer._validate_trigger_distance` (CG L250-262) | audited: GT-35, GT-02 |
| E-118 | `CncGttMonitor.__init__` (CGM L58-105) | audited: GT-36, GT-50 |
| E-119 | `CncGttMonitor.reconcile` (CGM L108-156) | audited: GT-40, GT-24, GT-25 |
| E-120 | `CncGttMonitor.adopt_orphan_gtts` (CGM L159-253) | audited: GT-23, GT-47 |
| E-121 | `CncGttMonitor._reconstruct_from_broker_gtt` (CGM L255-282) | audited: GT-23, GT-25 |
| E-122 | `CncGttMonitor._delivery_open_trades_by_symbol` (CGM L284-302) | audited: GT-23 |
| E-123 | `CncGttMonitor._warn_adopt_once` (CGM L304-311) | audited: GT-47 |
| E-124 | `CncGttMonitor._orphan_sweep_and_cap` (CGM L314-358) | audited: GT-43, GT-24 |
| E-125 | `CncGttMonitor._announce_paper_carry_blind_spot` (CGM L362-432) | audited for the Live branch: returns no action outside PAPER (CGM L393-394) (GT-40) |
| E-126 | `CncGttMonitor._gather` (CGM L434-483) | audited: GT-09, GT-10, GT-40 |
| E-127 | `CncGttMonitor._handle_row` (CGM L486-541) | audited: GT-11, GT-12, GT-13, GT-21, GT-41, GT-10, GT-19 |
| E-128 | `CncGttMonitor._finalize_gtt_exit` (CGM L544-613) | audited: GT-14, GT-15, GT-16, GT-17, GT-41, GT-42 |
| E-129 | `CncGttMonitor._reprotect` (CGM L615-621) | audited: GT-15, GT-18 |
| E-130 | `CncGttMonitor._recreate` (CGM L623-650) | audited: GT-18 |
| E-131 | `CncGttMonitor._qty_mismatch` (CGM L652-666) | audited: GT-21 |
| E-132 | `CncGttMonitor._queue_preopen` (CGM L668-673) | audited: GT-19, GT-32 |
| E-133 | `CncGttMonitor._drain_preopen` (CGM L675-689) | audited: GT-19 |
| E-134 | `CncGttMonitor._resolve_exit_price` (CGM L692-712) | audited: GT-14, GT-49 |
| E-135 | `CncGttMonitor._safe_delete_gtt` (CGM L714-718) | audited: GT-13, GT-21 |
| E-136 | `CncGttMonitor._soft_kill` (CGM L720-728) | audited: GT-24, GT-40 |
| E-137 | `CncGttMonitor._forensic_log` (CGM L730-734) | audited: GT-43, GT-13 |
| E-138 | `CncGttMonitor._forensic_log_gtt` (CGM L736-740) | audited: GT-43, GT-25 (a truthy non-dict `condition` raises at L738) |
| E-139 | `CncGttMonitor._alert` (CGM L742-750) | audited: GT-40 (no notifier: silent return; a send failure is logged) |
| E-140 | `CncGttMonitor._now` (CGM L752-753) | audited: GT-14 (the pass time is the exit time), GT-50 |

#### 9.2.5 FH coverage (slice section F; 2 lines)
| FH row, branch | Outcome (record IDs) |
|---|---|
| FH-08, DELIVERY branch only: the test `intent == "DELIVERY" and self._cnc_gtt is not None` (FEE L151) | GT-37 (MATCH); FEE L68-69 "None → the CNC gate is inert" |
| FH-08, DELIVERY branch: exit side and the call to place_for_fill (FEE L152-156) | GT-37, GT-35 (long-only), GT-02 (exceptions propagate: no try) |
| FH-08, DELIVERY branch: log and the `ExitLegsResult` with `is_gtt=True` and "gtt:<id>" order ids (FEE L157-177) | GT-37, GT-04 (the id is not checked) |
| FH-08, DELIVERY branch: its comment FEE L146-150 ("SINGLE centralized gate — all order_placer call sites (full / partial / retry)") | GT-08 (the TGT-only route bypasses it), GT-03 (the CO path does not test `is_gtt`) |
| FH-08, non-DELIVERY branches (FEE L179-211) | AU1's (not audited here) |
| FH-34 `OP._finalize_cnc_gtt` (OP L2530-2552) and its calls at OP L2951-2953 (fill path) and OP L3650-3654 (exit retry) | GT-07 (ISSUE with MATCH parts) |
| Cited only, not in the slice: FH-36 (`calc_tgt_price` at OP L2872-2879 and L3565, a D-49 carve-out call) and FH-37 (`rehydrate_fill_map`, OP L830, A10's) | "cited only (D-49, D-52 D1)": FH-36 cited by GT-46; FH-37 cited by GT-03 |

#### 9.2.6 STUDY coverage (slice sections G and H)
(a) Subsections of STUDY section 7 (slice section G, 14 lines):
| STUDY subsection | Records |
|---|---|
| 7.1 Construction, wiring, reachability and selection of the GTT route (F22) | GT-36, GT-33, GT-37, GT-03, GT-48 |
| 7.2 The placer: prices, validation, broker calls, result, cache and durable state | GT-01, GT-02, GT-04, GT-05, GT-34, GT-35, GT-38, GT-46, GT-49 |
| 7.3 The hand-back to A10's code: FH-08's DELIVERY branch and FH-34 | GT-37, GT-07, GT-08, GT-02, GT-03 |
| 7.4 The monitor: each reconcile pass (F21, F23, F24) | GT-40, GT-09, GT-10, GT-11, GT-12, GT-13, GT-21, GT-41, GT-24, GT-25 |
| 7.5 The GTT exit finalization | GT-14, GT-15, GT-16, GT-17, GT-41, GT-42 |
| 7.6 Recreate, re-protect, pre-open queue, adoption, sweep and cap, soft kill | GT-18, GT-19, GT-23, GT-47, GT-43, GT-24 |
| 7.7 Guards and status writes (A4 input) | GT-22, GT-20, GT-05, GT-16, GT-41, GT-11 |
| 7.8 Tracking and restart (A3, H31, P5 side) | GT-32, GT-39, GT-26, GT-23 |
| 7.9 Configuration keys read (H29) | GT-48, GT-33, GT-34 |
| 7.10 Threads, locks, errors and precision (H30, H32, C11) | GT-50, GT-06, GT-25, GT-01, GT-02 |
| 7.11 The A19 boundary (F25) | GT-28 |
| 7.12 Inherited items, M1 records and the M2 pointer (P5 side) | section 2.3 |
| 7.13 UNKNOWNs and points for the AUDIT | sections 2.1 and 2.2 |
| 7.14 Boundary pointers and scope questions | sections 5, 10 and 12 |

(b) Statements (slice section G, line 15): the statement range P5-S001 to P5-S123 and P5-M01 to P5-M05 (128
statements, EV-P5 L1-2112) was read in full, with every check note. Statements without a source or wrong at the
baseline, and other records observations: section 11 (pointers: EV-P5's header line range of the DELIVERY branch;
STUDY section 7's opening file name; CGM L472's internal line citation as intent text).

(c) STUDY section 19 lines (slice section H, 2 lines):
- "P7-S129, P7-S130, P7-S132 | OPEN FOR RAMA, preserved": preserved; nothing answered, relabelled or turned into an
  allocation note. AU5 audits the static facts of P7-S129 (GT-03) and its share of P7-S130 (GT-02, GT-04, GT-06,
  GT-08, GT-23, GT-32, GT-43, GT-47); P7-S132 is not audited in AU5. Dependent records: section 10; reasons:
  section 12.
- "P4-S191, P4-S193, P5-S121 | allocation notes accepted at the STUDY review (F-17), carried unchanged": P5-S121
  carried unchanged as an allocation note (AU5); P4-S191 and P4-S193 are AU4's. No new evidence or clear
  contradiction found (section 12 would hold one).

### 9.3 ISSUE and UNKNOWN records
STATUS: DONE (records GT-01 to GT-32: 26 ISSUE, 6 UNKNOWN / NOT ESTABLISHED)

##### GT-01 — The GTT leg prices are sent unchecked, and the placer's docstring omits the helper's ValueError (ISSUE, latent)
- Area and flow: STUDY 7.2; the placer's price construction in place_for_fill (fill path, exit retry, monitor's
  recreate).
- Issue category (and categories examined): logic and calculation; failure handling; intended against actual
  (docstring). Examined also: consistency across components (the A09 helper's contract), weakness.
- Intended behaviour and source: the placer's docstring says place_for_fill "Raises BrokerError on a missing LTP or a
  C8 distance/straddle violation." (IS-266); the A09 helper's docstring states its own "Raises: ValueError:
  exit_side not BUY/SELL, trigger_price <= 0, or offset_pct < 0." and the SELL formula "limit = trigger * (1 -
  offset_pct), round DOWN" (IS-278); the C8 comment says the validation exists "so we surface a clear error
  instead of a broker reject" (CG L30-32). No source states that a computed leg price may be 0.0 or that a leg
  limit may sit above its SELL trigger.
- Actual code path: CG `place_for_fill` L114-121 (tick L114, triggers rounded "nearest" L115-116, limits
  `calc_gtt_limit_price` L117-118, LTP L120, `_validate_trigger_distance` L121); PM `round_to_tick` L30-57 and
  `calc_gtt_limit_price` L220-252; ZA place_gtt L702-754 (A04's).
- Actual behaviour and effective value: FACT: nothing between L117-118 and the broker call (L131-138) checks a limit
  for positivity, finiteness, or its position against its trigger. A SELL limit is `trigger * (1 - offset)` floored to
  the tick (PM L248-249); when that product is below one tick the floor gives 0.0 (PM L52-57: ROUND_FLOOR at L53, quantize at L56) (corrected at check: AU5 check A, GT-01; RESOLUTION 6 (AU5)) Draft wording: «(PM L247-248); when that product is below one tick the floor gives 0.0 (PM L53-58, ROUND_FLOOR)», and the
  0.0 limit is passed to place_gtt. A non-positive trigger (a `sl_price` or `tgt_price` that rounds to 0.0 or below)
  makes the helper raise ValueError (PM L244-245) (corrected at check: AU5 check A, GT-01; RESOLUTION 6 (AU5)) Draft wording: «(PM L243-244)» before any broker call; ValueError is not BrokerError. The
  straddle and distance tests compare triggers with the LTP only (CG L253-262), so a positive trigger with a 0.0
  limit passes them. Committed values (FACT about the file): `gtt_sl_limit_offset_pct: 0.03` (SYS L205),
  `sl_limit_offset_pct: 0.005` (SYS L204); production values UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P5-S019, P5-S020, P5-S027; CG L109-121; PM L230-252. INTERPRETATION: with the
  committed offsets a SELL limit floors to 0.0 only for a trigger below about one tick divided by (1 - offset) (about
  0.05 for a 0.05 tick), so the case needs a price input far below the committed instruments' normal range; the
  ValueError route needs a non-positive SL or target from the fill path. The docstring's "Raises BrokerError" is
  incomplete: the callers' handling of the ValueError is GT-02. The broker's answer to a 0.0 leg is UNKNOWN / NOT
  ESTABLISHED (P5-S117 (c); A04).
- Result and classification: ISSUE (latent). FACT (code); INTERPRETATION (reach). KNOWN DEFECT considered: (a) holds
  (the placer computes and sends leg prices); (b) fails (a 0.0 leg is sent, but whether it fails depends on the
  broker's answer, not certain); (c) not established (a server answer whose form is not established; no source says
  the placer handles a sub-tick trigger); (d) not reached. Not given.
- Severity or impact: latent: the case needs a trigger near one tick or a non-positive trigger, inputs other than the
  committed or established ones. Not minor: if reached it changes the protective order sent (a 0.0 SELL limit) or
  sends the position to the emergency exit (GT-02).
- Owner: A11 (the placer's checks); A09 (the helper's contract, unchanged); A04 (the broker's refusal of a price of 0
  or less, interface).
- Cross-reference: AP-03; AP-30 (CG L109-110); L1-084 (A09 PD-05, AU5's GTT placer side); L1-037 (A04 OA-25, A11
  side); R-49 (A09 PD-19, A11 side; GT-46); GT-02.
- Depends on: none.
- Rama: Rama's intent would be needed only on whether the placer was meant to check its leg prices; nothing is raised.

##### GT-02 — The placer's own refusals and the helper's ValueError go to the emergency exit and the hard kill, while broker LTP rejections go to the retry (ISSUE, with MATCH parts)
- Area and flow: STUDY 7.3; the hand-back of a place_for_fill exception to OP's fill path (`_place_limit_triple_exits`)
  and to the exit retry (`_retry_limit_triple_exits`), on a DELIVERY trade.
- Issue category (and categories examined): failure handling; consistency across components. Examined also: intended
  against actual, flow and state.
- Intended behaviour and source: the straddle refusal's own text says "(SL/TGT already breached at fill — handle via
  emergency exit)" (IS-270); OP's failure policy says "place_deferred_exits raises BrokerError → position is live
  with NO SL. This is a capital-protection breach. Fire kill_switch.hard_kill" (IS-282); FIX-061's classifier is
  meant for broker LTP validation errors, "error code 16418 or message contains "Trigger price" or "LTP cannot be
  validated"", and keeps SL-unplaceable errors on "the emergency-close + hard_kill path (position cannot be stopped)"
  (IS-283); the distance refusal's text says it pre-empts a broker reject: "a trigger is within 0.25% of LTP ...
  Kite rejects" (CG L258-262; IS-270). No source states which route a missing LTP or a distance refusal in the
  placer should take.
- Actual code path: CG `_fresh_ltp` L236-248, `_validate_trigger_distance` L250-262; FEE L151-156 (no try); OP
  `_place_limit_triple_exits` L2896-2945 and `_is_ltp_validation_error` L3330-3359; OP `_retry_limit_triple_exits`
  L3575-3648; OP `_add_to_exit_retry` L3361-3429.
- Actual behaviour and effective value: FACT: the placer raises `BrokerError` built from a message only, for no LTP
  (CG L247-248), a straddle failure (CG L254-257) or a distance failure (CG L259-262); none of the three messages
  contains "trigger price" or "ltp cannot be validated" (they say "no LTP", "OCO triggers must straddle LTP", "a
  trigger is within"), and none carries a `kite_status_code`; the helper's ValueError (GT-01) and any exception other
  than BrokerError or OrderRejectedError are not tested at all (OP L3345). So `_is_ltp_validation_error` returns False
  and the fill path logs CRITICAL, runs `_emergency_market_exit` and the hard kill (OP L2921-2945); in the exit retry
  the same exceptions take the non-LTP branch, also to the emergency exit and the hard kill (OP L3630-3648). A broker
  rejection carrying code 16418 or the two texts (OP L3346-3357) goes to the memory-only retry queue instead (OP
  L2911-2919, L3386-3395).
- Evidence and reasoning: lead: P5-S036, P5-S037, P5-S039. MATCH part: a straddle refusal at fill reaching the
  emergency exit is what its own text intends (IS-270), and BrokerError leading to the hard kill is what OP's
  failure policy states (IS-282). ISSUE part (INTERPRETATION): the same condition is routed two ways by its
  origin: the placer's distance refusal, written to pre-empt a broker reject, sends the position to the emergency exit
  and the hard kill, while the broker's own rejection of a trigger too near the LTP, if worded with "trigger price" or
  coded 16418, would be retried; and the placer's "no LTP" refusal, a transient absence of a quote, is not treated as
  the LTP-validation case FIX-061 retries. Which texts and codes the broker returns for GTT actions is UNKNOWN / NOT
  ESTABLISHED (P5-S117 (d)).
- Result and classification: ISSUE, with MATCH parts. FACT (routes); INTERPRETATION (inconsistency). KNOWN DEFECT
  considered: (a) holds (the classifier); (b) holds for the routing (by the classifier's code the placer's messages
  never match); (c) holds (the refusals arise under the committed set-up whenever a DELIVERY fill meets no quote or a
  trigger within 0.25% of the LTP); (d) fails: OP's failure policy (IS-282) and the straddle text (IS-270)
  support the emergency route. Not given.
- Severity or impact: not minor: the route decides between a retry of the protection and a market exit plus a hard
  kill of the system. No severity word beyond that.
- Owner: A11 (the hand-back handling inside A10's file, FH-08 and the fill-path branches as audited by A11); A10 (the
  files); A04 (the broker's texts and the translation); A13 (the hard kill, call and consequence).
- Cross-reference: AP-05; GT-01; GT-08; L1-084 (A11 side); the exit retry's memory-only queue (GT-32).
- Depends on: P7-S130 (OPEN FOR RAMA): the exit-retry half part (the memory-only exit-retry queue as it affects a DELIVERY trade); the fill-path half (OP L2909-2945) stands without it. (corrected at resolution: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1) Draft wording: «- Depends on: P7-S130 (OPEN FOR RAMA), for the exit-retry half only (the memory-only exit-retry queue as it affects a DELIVERY trade).»
- Rama: Rama's intent would be needed on which route a missing quote or a too-near trigger at a DELIVERY fill was
  meant to take; nothing is raised.

##### GT-03 — The CO_PLUS_TGT exit path does not test `is_gtt`; no trade entered by this process reaches it (ISSUE, latent)
- Area and flow: STUDY 7.3; OP `_place_co_tgt_exit` after FEE's DELIVERY branch.
- Issue category (and categories examined): consistency across components; flow and state. Examined also: intended
  against actual, failure handling.
- Intended behaviour and source: FEE's comment calls its DELIVERY test "the SINGLE centralized gate — all order_placer
  call sites (full / partial / retry) flow through here" (IS-006); docs/locked_decisions.yaml S6 says the
  positional strategies use "order_protocol: LIMIT_TRIPLE (CO not available for CNC)" (IS-279); the three
  DELIVERY strategy files declare `order_protocol: "LIMIT_TRIPLE"` (IS-280).
- Actual code path: OP `_place_co_tgt_exit` L3128-3326 (FEE call L3190-3201, except L3202-3220, product resolver
  L3223-3234, TGT row and tracking after it); callers OP L1889-1890, L2079-2080, L2164-2165 (only when
  `fill_entry.order_protocol == "CO_PLUS_TGT"`); OP L572 (`default_order_protocol: str = "LIMIT_TRIPLE"`), L617, L961
  (`order_protocol = self._default_protocol`); main.py L3061 (OrderPlacer built without `default_order_protocol`).
- Actual behaviour and effective value: FACT: `_place_co_tgt_exit` has no `is_gtt` test, unlike OP L2951 and L3652;
  if FEE returned a GTT result here, the path would go on to persist and track a TGT row built from "gtt:<id>"
  values. FACT: every trade entered by this process carries LIMIT_TRIPLE (OP L961 with the default L572, main.py
  L3061), so the CO dispatch is not reached by a new trade; a CO_PLUS_TGT fill-map entry could come only from A10's
  rehydration of a stored row (OP L830; FH-37, cited only (D-49, D-52 D1)), which needs a row from an earlier
  configuration (UNKNOWN / NOT ESTABLISHED).
- Evidence and reasoning: lead: P5-S038, P7-S129, P7-S004 (re-proved above). INTERPRETATION: two of the three callers
  of FEE that can receive a GTT result test it and one does not, against FEE's comment; at the committed wiring the
  untested caller is not reached.
- Result and classification: ISSUE (latent). FACT; INTERPRETATION. KNOWN DEFECT considered: (a) fails (the CO path has
  no GTT handling); (c) fails at the committed wiring (a wiring the documented set-up does not produce); whether any
  documented option could produce it is the question of P7-S129, not decided here. Not given.
- Severity or impact: latent: needs a CO_PLUS_TGT fill-map entry for a DELIVERY trade, a wiring other than the
  committed one. Not minor if reached (protective rows and tracking would be wrong).
- Owner: A11 (the hand-back handling); A10 (OP, the protocol default and the rehydration).
- Cross-reference: AP-06; AP-30 (FEE L146-150); GT-37; GT-08.
- Depends on: P7-S129 (OPEN FOR RAMA). (POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2: rule 8.1 asks the field to name whether the result turns on the open question or the record audits facts the item names; RESOLUTION 9.1 lists GT-03 under P7-S129 without saying which, and the AU5 check, section G point 2 and F.6, reads the whole record as auditing P7-S129's facts (OP L2951, L3652; no test in OP L3128-3326); the field is carried as the writer wrote it)
- Rama: whether the plan checks if any documented option can set CO_PLUS_TGT for a DELIVERY strategy is P7-S129's
  open question (Rama); nothing is raised.

##### GT-04 — The broker's GTT id is used unchecked; a failed persist is only logged, while `exits_verified = 1` is written and the "reconcile heals" claim does not hold for a failed leg update (ISSUE, latent)
- Area and flow: STUDY 7.2 and 7.3; place_for_fill's result, cache write and persist; FEE's result; OP's verdict.
- Issue category (and categories examined): failure handling; intended against actual; flow and state. Examined also:
  consistency across components (A04's conversion, A03's key), weakness.
- Intended behaviour and source: "persist to the durable gtt_state (best-effort — the broker GTT is the authority; a
  lagging local mirror is healed by the reconcile)" (IS-017); "Best-effort: the broker GTT already stands, so a
  persist failure logs ERROR (the reconcile adopts/heals it) rather than failing the entry-fill path" (IS-269);
  "The BROKER GTT is the authority; ``gtt_state`` is the durable local mirror." (IS-018); the adoption design
  names "persist-failure at placement" as the row-less case it heals (IS-308); the test
  `test_persist_is_best_effort_on_store_error` expects "broker GTT placed despite persist failure" and "no row, but no
  crash" (IS-314).
- Actual code path: ZA place_gtt L750 (`str(resp.get("trigger_id") if isinstance(resp, dict) else resp)`), modify_gtt
  L791, L801 (A04's); CG place_for_fill L131-149, L161-164; CG `_persist_state` L190-227; core/schema.sql L1220
  (`gtt_id INTEGER PRIMARY KEY`); FEE L165-177; OP `_finalize_cnc_gtt` L2546-2552; CGM L183-191, L515-516, L652-666;
  ORC L833, L866-870.
- Actual behaviour and effective value: FACT: the placer checks neither the form nor the truthiness of the id that
  place_gtt or modify_gtt returns (CG L134-138); it caches it raw (CG L140-141), persists it (CG L145-149) and returns
  `str(gtt_id)` (CG L162); FEE builds "gtt:<id>" order ids from it (FEE L166-174). ZA returns the string "None" for a
  dict answer without "trigger_id" (ZA L750). By SQLite semantics an INTEGER PRIMARY KEY accepts only a value
  convertible to an integer, so a non-numeric id makes the INSERT fail; the failure is caught and logged at ERROR
  (CG L222-227) and place_for_fill returns normally; OP then writes `exits_verified = 1` with "GTT placed (CNC
  overnight protection); gtt_id=<id>" (OP L2547-2550). FACT: for a modify, a failed `update_gtt_state_legs` is
  likewise only logged, so the row keeps its earlier quantity and legs while the broker GTT carries the new ones.
- Evidence and reasoning: lead: P5-S025, P5-S026, P5-S028, P5-S029, P5-S040. INTERPRETATION: (1) INSERT failure (any
  cause): the trade has no ACTIVE row, so the reconciler's delivery exclusion (ORC L866-870) does not cover it; the
  next reconcile_once's adoption prepass (ORC L833) can adopt the broker GTT, found by its broker id, if exactly one
  open DELIVERY trade of the symbol has no ACTIVE row (CGM L203-245); this is the documented heal (IS-308), and it
  matches CG L196-197 for the insert case (MATCH part). Until then, ORC's own comment says CHECK1 "would wrongly mark it
  CLOSED_MANUAL and G5b/CHECK9 would place a spurious SL" (IS-304; A12's). The cached non-numeric id is what a
  later partial fill would pass to modify_gtt, whose `int(gtt_id)` (ZA L791) raises inside the adapter's try (its
  translation is A04's), and the resulting exception takes the non-LTP route of GT-02. (2) Leg UPDATE failure after a
  modify: adoption does not touch the GTT (its row exists, CGM L190-191); at the next pass, with the GTT active and
  `held` equal to the new cumulative quantity, `held != row_qty` takes the quantity-mismatch rung (CGM L515-516), which
  deletes the broker GTT and latches the row (CGM L658-661): the "reconcile adopts/heals it" of IS-269 does not
  hold for this case; the mirror's stale quantity overrides the authority (IS-018). Whether the broker can answer a
  dict without "trigger_id" is UNKNOWN / NOT ESTABLISHED (P5-S117 (c)).
- Result and classification: ISSUE, latent (with a MATCH part: the insert-failure heal by adoption). FACT;
  INTERPRETATION. KNOWN DEFECT considered: (a) holds (best-effort persist plus a reconcile heal); (b) fails: for the
  non-numeric id the insert fails for certain, but the outcome depends on the adoption that follows; for the leg update
  the deletion needs `held` to equal the new quantity at the next pass and no successful modify in between (not
  certain); (c) not established (the non-numeric id needs a server answer whose form is not established; a store write
  failure is not shown to arise under the documented set-up); (d) not reached. Not given.
- Severity or impact: latent (needs a server answer without "trigger_id" or a store write failure). Not minor: the
  failed-update route removes a position's broker GTT; the insert route leaves a DELIVERY trade outside the
  reconciler's exclusion until adoption, and `exits_verified = 1` is written without a durable row (audit trail).
- Owner: A11 (the placer's checks and the monitor's reaction); A04 (the id conversion; A04 OA-17, unchanged); A03 (the
  key and the store methods); A10 (OP's verdict write, file); A12 (CHECK1, G5b, CHECK9 consequences, pointer).
- Cross-reference: AP-07; L1-034 (A11 placer side); GT-07; GT-09; GT-21; GT-23; GT-02.
- Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (a GTT placed without its gtt_state row, met by CGM's adoption prepass: the insert-failure route only; the leg-update route and the `exits_verified` write stand without it); the result does not turn on it. (corrected at resolution: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1) Draft wording: «- Depends on: P7-S130 (OPEN FOR RAMA): a GTT placed without its gtt_state row is the case P7-S130's facts name (met by CGM's adoption prepass).»
- Rama: Rama's intent would be needed on whether a failed persist was meant to block the "verified" verdict; nothing
  is raised.

##### GT-05 — The leg update matches on gtt_id only, while the placer's texts say it updates "the existing ACTIVE row" (ISSUE, latent)
- Area and flow: STUDY 7.2 and 7.7; `_persist_state`'s modify branch and A03's `update_gtt_state_legs`.
- Issue category (and categories examined): intended against actual; flow and state (predicates). Examined also:
  consistency across components, weakness.
- Intended behaviour and source: "A modify (same gtt_id) UPDATEs the existing ACTIVE row; a fresh place INSERTs a new
  ACTIVE row." (IS-269, CG L194-195) and the fallback comment "cache said "existing" but no ACTIVE row to update
  (e.g. mirror lost): fall back to an INSERT so the durable row exists." (CG L208-209, IS-269); the store's
  docstring: "Update an existing gtt_state row after a modify_gtt ... Keeps the SAME gtt_id." (IS-302).
- Actual code path: CG `_persist_state` L201-215; SS `update_gtt_state_legs` L2345-2368 (`WHERE gtt_id = ?`, L2364);
  CGM `_orphan_sweep_and_cap` L323, L337-357.
- Actual behaviour and effective value: FACT: the UPDATE carries no status predicate, so a modify whose gtt_id names a
  TRIGGERED, EXPIRED or CLEANED row updates that row (rowcount 1) and the fallback INSERT does not run; the trade then
  has no ACTIVE row for the live, modified GTT. FACT: the sweep deletes a broker-active GTT whose id is not in the
  pass's ACTIVE ids and has a row of any status (CGM L337-357).
- Evidence and reasoning: lead: P5-S028, P5-S092. INTERPRETATION: a modify reaches a non-ACTIVE row only if the cache
  still holds the id after the row left ACTIVE: the dup branch of the close (CGM L555) cleans the row without
  `forget`, for a trade already closed; `_recreate` sets the old status (CGM L631) before `forget` (CGM L632), so a
  fill-path place_for_fill running between the two reads the old id (GT-06). In either case the next pass's sweep would
  delete the live GTT as a "leak". The code's predicate is wider than its texts' "ACTIVE row".
- Result and classification: ISSUE (latent). FACT; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the update);
  (b) holds (by SQL semantics the update matches any status whenever the id names a non-ACTIVE row); (c) not
  established (no source or committed set-up shows a place_for_fill for an id whose row is non-ACTIVE, other than an
  interleaving or a call for a closed trade); (d) not reached. Not given.
- Severity or impact: latent (needs an interleaving with a recreate or a placement for a closed trade). Not minor if
  reached (a live protective GTT is deleted by the sweep).
- Owner: A11 (the caller's expectation); A03 (the method and its predicate).
- Cross-reference: AP-08; AP-30 (CG L194-195); L1-025 (A03 Q-09, the GTT legs part); GT-22; GT-06.
- Depends on: none.
- Rama: no; the texts state the intent.

##### GT-06 — No lock is shared by the fill path, the exit retry, the monitor and the adoption prepass; the sweep's "leak" test reads the pass's earlier row set (ISSUE; runtime UNKNOWN / NOT ESTABLISHED)
- Area and flow: STUDY 7.10 and 7.7; concurrency between CG on the fill path and exit retry and CGM on the reconciler.
- Issue category (and categories examined): weakness (concurrency); flow and state. Examined also: consistency across
  components, intended against actual (the sweep docstring).
- Intended behaviour and source: one GTT per trade: "One GTT per trade (C3): a later partial fill MODIFIES the existing
  GTT to the new cumulative qty rather than leaking a second trigger." (IS-268); "at most ONE ACTIVE row per open
  trade at any time" (IS-303); the sweep deletes "a LEAKED system GTT (still ACTIVE at the broker but its
  gtt_state row is non-ACTIVE / the trade is closed)" and never "a still-ACTIVE system GTT (the per-row ladder owns
  it)" (IS-290). No source states a locking design across the paths.
- Actual code path: CG `_lock` L85, held only at L88-89, L95-96, L123-124, L140-141, L179-185; CGM `_lock` L105, held only at
  L669-673, L678-680; ORC `_lock` L640-656 (reconcile_once only), poll loop L660-667, `_maybe_run_cnc_monitor`
  L669-689, start L435-451; main.py L3880, L3961; CGM reconcile L122-150, sweep L323-357; CGM adoption L183-245.
- Actual behaviour and effective value: FACT: the placer's lock covers single reads and writes of the cache, not the
  read-place-write-persist sequence (CG L123-149); the monitor's lock covers only the pre-open queue; the reconciler's
  lock makes reconcile_once non-reentrant, and the monitor runs after it on the same poll thread (ORC L666-667), so the
  prepass and the monitor do not overlap each other; nothing serialises them with the fill path or the exit retry,
  which run on other threads (lead: P5-S106). FACT: the monitor gathers the broker list first (CGM L122) and the
  ACTIVE rows second (CGM L128); the sweep skips ids in that row set and deletes any other broker-active GTT that has a
  row of any status (CGM L337-357), without testing the row's current status.
- Evidence and reasoning: lead: P5-S031, P5-S095, P5-S106. INTERPRETATION, each needing an interleaving: (1) two
  place_for_fill calls for one trade that both miss the cache place two GTTs and insert two ACTIVE rows (M2 then soft
  kills on every pass, GT-24); (2) a fill-path placement whose broker call precedes the monitor's gather and whose
  INSERT lands after the monitor's row read leaves a live GTT that the sweep, finding its new ACTIVE row at L339,
  deletes as a "leak", against IS-290; (3) a fill-path place_for_fill between `_recreate`'s status write and its
  `forget` modifies the retired GTT (GT-05); (4) adoption's tests (CGM L190, L224) against a concurrent placement for
  the same trade. Whether any of these occurred is UNKNOWN / NOT ESTABLISHED (P5-S117 (i)); AU7 consolidates the races.
- Result and classification: ISSUE (a weakness the code demonstrates), with the runtime part UNKNOWN / NOT
  ESTABLISHED. FACT; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the cache check-then-act of CG L123-141, the one-GTT-per-trade mechanism, and the sweep's leak test CGM L336-357); (b) fails (each outcome depends on timing, not certain); (c) not established (no evidence that the interleavings arise under the documented set-up beyond the existence of the threads); (d) not reached. Not given. (corrected at check: AU5 check A, GT-06; RESOLUTION 6 (AU5)) Draft wording: «KNOWN DEFECT considered: (b) fails (each outcome depends on timing, not certain). Not given.»
- Severity or impact: not minor: outcomes include a deleted live protective GTT and a soft kill; no frequency is
  established. No other severity word.
- Owner: A11 (the paths and their locks); A12 (the reconciler's thread and lock, call sites); A04 (the order monitor's
  thread, pointer); AU7 consolidates.
- Cross-reference: AP-09; L1-016 (static side, GT-27); GT-05; GT-22; GT-24; GT-43.
- Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (the adoption prepass, part (4) only; parts (1) to (3) stand without it); the result does not turn on it. (corrected at resolution: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1) Draft wording: «- Depends on: P7-S130 (OPEN FOR RAMA), for the adoption-prepass part (4) only.»
- Rama: no.

##### GT-07 — FH-34: `_finalize_cnc_gtt` swallows a failed verification write with no log, writes "verified" without regard to the durable row, and keeps a stale "Phase 2" text (ISSUE, with MATCH parts)
- Area and flow: STUDY 7.3; FH-34, OP `_finalize_cnc_gtt` at its calls OP L2951-2953 (fill path) and OP L3650-3654
  (exit retry).
- Issue category (and categories examined): failure handling; intended against actual (stale docstring); consistency
  across components. Examined also: flow and state.
- Intended behaviour and source: the docstring: "Unlike the LIMIT_TRIPLE path there are NO day-leg order rows to
  persist, NO _fill_map OCO siblings (the GTT IS the OCO at the broker), and the day-leg after-check does not apply.
  We log the gtt_id and record a verified exit. DURABLE gtt_id persistence (carry-state columns) lands in Phase 2 — P1
  is schema-neutral." (IS-284); the except comment "never break the fill path" (IS-285); the test expects the
  verification recorded with value 1 and the gtt_id in the detail (IS-315); PATHS.md: "`order_placer._finalize_cnc_gtt`
  (logs gtt_id; no day legs)" (IS-309, PATHS.md L358).
- Actual code path: OP L2530-2552 (INFO log L2538-2545; `self._om.record_exits_verification(trade_id, 1, ...)`
  L2546-2550 inside `try`, `except Exception: pass` L2551-2552); OM L284 (A10's UPDATE of `exits_verified`); readers:
  reports/daily_trade_review.py L489, L550 (A15's).
- Actual behaviour and effective value: FACT: the function writes no orders row, registers nothing in the fill map and
  tracks nothing, as its docstring says (MATCH part); it records `exits_verified = 1` whatever the placer's persist
  outcome (GT-04); a failure of that write is swallowed with no log at any level. FACT: durable persistence did land,
  through the placer's gtt_state writes (CG L80-83, L145-149; IS-007 STEP 2), not through "carry-state columns",
  so the "lands in Phase 2" sentence is stale.
- Evidence and reasoning: lead: P5-S040, P5-S041. INTERPRETATION: the comment's intent (not breaking the fill path) is
  met; nothing intends a silent loss; the daily review reads `exits_verified == 0` as a mismatch (reports L489, L550),
  so a swallowed write leaves the trade's verdict at its earlier value with no trace, and a "1" written while the
  gtt_state INSERT failed hides the missing row from that review.
- Result and classification: ISSUE, with MATCH parts (no day-leg rows, fill-map entries or tracking, as intended; the
  INFO log of the gtt_id). FACT; INTERPRETATION; the docstring's "Phase 2" sentence HISTORICAL and stale. KNOWN DEFECT
  considered: (a) holds (try/except); (b) holds (a raised write is lost without a log, by Python semantics); (c)
  holds only for "never break the fill path", which the code achieves; (d) fails (the outcome, no break, matches the
  comment). Not given.
- Severity or impact: not minor: it affects the integrity of the audit trail (a verdict lost silently, or "verified"
  without a durable row). No other severity word.
- Owner: A11 (FH-34, the protective branch inside A10's file); A10 (OP and OM, files); A15 (the report's reading,
  pointer).
- Cross-reference: AP-10; AP-30 (OP L2536-2537); FH-34; GT-04; GT-37.
- Depends on: none.
- Rama: no.

##### GT-08 — The TGT-only retry route has no DELIVERY gate although FEE's comment calls its gate the single one for all call sites (ISSUE, latent)
- Area and flow: STUDY 7.3; FEE `place_deferred_tgt_only` and its callers OP `retry_tgt_for_trade` (from A11's TGT
  retry manager) and the exit retry's SL-row diversion.
- Issue category (and categories examined): consistency across components; intended against actual (comment). Examined
  also: flow and state, failure handling.
- Intended behaviour and source: "This is the SINGLE centralized gate — all order_placer call sites (full / partial /
  retry) flow through here, so the MIS/CO path below is byte-for-byte unchanged." (IS-006); Guard 1's comment "A
  retry must NEVER leave a naked TGT ... If the SL is gone the reconciler (CHECK9 / G5b) owns recovery, not this path."
  (IS-020); the exit retry's comment: "if a non-terminal SL already exists (e.g. a G5b recovery SL placed while
  this retry waited for a tick), do NOT place a second SL ... place only the genuinely-missing TGT via
  retry_tgt_for_trade" (IS-321).
- Actual code path: FEE L213-236 (no intent test; calls `self._limit.place_tgt_only` with the given intent); OP
  `retry_tgt_for_trade` L2660-2760 (Guard 1 L2687-2695; intent from `_PRODUCT_TO_INTENT` L2709; call L2736-2740); OP
  `_retry_limit_triple_exits` L3532-3542 (SL-row diversion); OrderPlacer callers of `retry_tgt_for_trade`: OP L3541
  and orders/tgt_retry_manager.py L313.
- Actual behaviour and effective value: FACT: `place_deferred_tgt_only` has no `intent == "DELIVERY"` test and would
  place a day-validity TGT LIMIT through the LIMIT_TRIPLE protocol for any intent. FACT: the GTT route writes no orders
  row (OP L2532-2537), so for a GTT-protected trade Guard 1 (`get_sl_order_for_trade(trade_id) is None`, OP L2690)
  returns "skipped_no_sl" before the call.
- Evidence and reasoning: lead: P5-S035, P5-S042, P2-M02 (AU2's side). INTERPRETATION: the route reaches FEE with
  intent DELIVERY only for a DELIVERY trade that has an SL order row; the exit retry queues a DELIVERY trade only after
  an LTP-classified failure of its GTT placement (GT-02), when the trade has no ACTIVE gtt_state row, so it is not
  covered by the reconciler's delivery exclusion (ORC L866-870); whether A12's G5b or CHECK9 then places an SL order
  row for it is A12's (ORC L860-864 itself calls such an SL "spurious"); if one exists, the diversion (OP L3536-3542)
  calls `retry_tgt_for_trade`, which passes Guard 1 and places a day TGT for the CNC position. FEE's comment is
  therefore wider than the code. A second reach does not pass through the exit-retry queue: A12's in-flight entry recovery adopts a filled entry, flags `needs_tgt_retry` and relies on G5b for the SL in the same cycle (ORC L4434-4463, comment L4458-4459), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach `retry_tgt_for_trade` through orders/tgt_retry_manager.py L313 with an SL order row and intent DELIVERY (INTERPRETATION; A12's recovery code is a pointer, STUDY P7-S119 allocation note; no owner assigned) (added at check: AU5 check A, GT-08; AU5 check C, C-M2; RESOLUTION 6 (AU5)).
- Result and classification: ISSUE (latent). FACT; INTERPRETATION. KNOWN DEFECT: not considered: (a) fails (no
  DELIVERY mechanism on this call site).
- Severity or impact: latent for the exit-retry reach only (needs an SL order row for a DELIVERY trade and a TGT retry, a state the GTT route does not produce; it rests on an LTP-classified broker answer to a GTT placement, a server answer whose form is not established, P5-S117 (d)); for the A12 in-flight recovery reach no latent basis is shown (an entry recovered in flight is a runtime event the committed wiring does not exclude; whether it occurred is UNKNOWN / NOT ESTABLISHED). (corrected at check: AU5 check A, GT-08; RESOLUTION 6 (AU5)) Draft wording: «latent (needs an SL order row for a DELIVERY trade and a TGT retry, a state the GTT route does not produce).» Not minor if reached (a protective order of the wrong kind for a CNC position).
- Owner: A11 (the gate's coverage); A10 (FEE and OP, files); A12 (G5b and CHECK9, pointer); AU2 (P2-M02's side).
- Cross-reference: AP-11; AP-30 (FEE L146-150); GT-02; GT-03; GT-32.
- Depends on: P7-S130 (OPEN FOR RAMA): the exit-retry reach part (the reach that goes through the memory-only exit-retry queue for a DELIVERY trade); the finding (no DELIVERY test on the TGT-only route; FEE L146-150 wider than the code) and the A12 recovery reach stand without it. (corrected at check: AU5 check A, GT-08; AU5 check G point 2; AU5 check F.6; RESOLUTION 6 (AU5), 8.1, 9.1) Draft wording: «- Depends on: P7-S130 (OPEN FOR RAMA): the reach goes through the memory-only exit-retry queue for a DELIVERY trade.»
- Rama: no.

##### GT-09 — Empty broker answers are used as data, against the Y4 no-data rule; through the ladder they can delete a live GTT or close an open trade (ISSUE, latent)
- Area and flow: STUDY 7.4; `_gather` and the ladder; A04's list reads at their call sites.
- Issue category (and categories examined): intended against actual; failure handling; flow and state. Examined also:
  consistency across components (A04 RD-05), weakness.
- Intended behaviour and source: "Y4: a broker gather failure DEFERS the cycle + alerts — it never crashes and never
  treats "no data" as "no positions"." and "(Y4: defer + alert, never treat no-data as no-positions)" (IS-287);
  ORC's start-up comment "never treat no-data as flat" (IS-305); SYSTEM_MAP: "**Y4** broker-gather failure →
  defer+alert (never crash / never treat no-data as flat)" (IS-007); the test expects an exception to give
  "deferred:broker_unavailable", a WARNING and nothing acted on (IS-313). The Y4 texts are scoped to "a broker gather failure" (CGM L24-25, L435-436): they apply squarely to a None answer (no data, converted to "no positions"); for a genuine empty list they apply only under the reading that an empty answer while positions exist is "no data"; the record keeps the two apart. Missed source (HISTORICAL): the paper blind-spot docstring (IS-466, CGM L366-374, L383-391) states that `_gather()` returning "empty/empty/empty against a live ACTIVE row" makes `_handle_row` fall to rung 4 and `_finalize_gtt_exit` book a P&L, release the reservation and mark the row CLEANED, that "In live the premise is false anyway" and that "It does NOT change what the reconcile then does"; with its test (IS-478, tests/unit/test_paper_carry_blind_spot.py L127-142), the designers state the all-empty outcome knowingly and leave it unchanged (paper premise; the live premise is a HISTORICAL claim) (added at check: AU5 check A, GT-09; AU5 check D.2; RESOLUTION 6 (AU5)).
- Actual code path: CGM `_gather` L434-483 (`or []` at L438-440, exception branch L441-445); `_handle_row` L497-528;
  `_finalize_gtt_exit` L544-613; `_orphan_sweep_and_cap` L323-357; ZA get_gtts L945 and get_holdings L993 (A04's
  `res or []`).
- Actual behaviour and effective value: FACT: only an exception defers (MATCH part, as the test expects); a `None` or
  empty answer from any of the three reads becomes an empty list and is used: an empty GTT list makes every row's
  broker GTT absent; an empty holdings and positions answer makes every `held` 0.
- Evidence and reasoning: lead: P5-S046, P5-S060; R-10 (A04 RD-05). INTERPRETATION through the ladder: (1) GTT list
  present, holdings and positions empty: a healthy row's GTT is active and `held == 0`, so rung 4 forensic-logs,
  deletes the live GTT (CGM L521-525) and finalises the trade as "GTT_EXIT" with capital release (CGM L526); (2) all
  three empty: `held == 0` and no broker GTT, so the trade is finalised (CGM L527-528) and its row CLEANED (CGM L605);
  at the next pass with a full GTT list, the still-live GTT, absent from the ACTIVE set and having a row, is deleted by
  the sweep (CGM L347-357); (3) GTT list empty, holdings intact: rung 5 recreates in hours (CGM L531-533), placing a
  second GTT while the first is still live. In route (3) the next pass's sweep deletes the first (still live) GTT as a "leak", since its row is now EXPIRED (CGM L336-357), so the two-GTT state lasts until that pass; and a holdings-only empty answer gives the same rung-4 outcome for a carried position (held 0, CGM L453-458) (added at check: AU5 check A, GT-09; AU5 check C, C-M3; RESOLUTION 6 (AU5)). Whether the broker or the SDK ever answered empty or None while GTTs or
  positions existed is UNKNOWN / NOT ESTABLISHED (P5-S117 (b)).
- Result and classification: ISSUE (latent), with a MATCH part (the exception branch). FACT; INTERPRETATION. KNOWN
  DEFECT considered: (a) holds (the Y4 rule's code); (b) holds for the conversion (by the code an empty answer is read
  as no data for certain); (c) not established (a server answer whose form is not established); (d) not reached (for the all-empty case IS-466 does not contradict the outcome). Not given. (corrected at check: AU5 check A, GT-09; RESOLUTION 6 (AU5)) Draft wording: «(c) not established (a server answer whose form is not established); (d) not reached. Not given.»
- Severity or impact: latent (needs an empty or None broker answer while GTTs or holdings exist). Not minor: if reached,
  live protective GTTs are deleted and open trades closed with capital released.
- Owner: A11 (the monitor's use); A04 (the conversions, RD-05 and OA-17, unchanged).
- Cross-reference: AP-12; R-10 (A04 RD-05, added side; disposition in AU4); L1-034 (A11 monitor side); GT-13; GT-16;
  GT-43.
- Depends on: none.
- Rama: no; the texts state the intent.

##### GT-10 — `held` is the account's quantity of the symbol, not the trade's, and drives the mismatch rung, the re-protect and the recreated quantity (ISSUE, latent)
- Area and flow: STUDY 7.4 and 7.6; `_gather`'s held figure and its uses in `_handle_row`, `_reprotect`, `_recreate`
  and `_queue_preopen`.
- Issue category (and categories examined): logic and calculation; weakness; consistency across components (the
  fifth position rule of A04 PR-13). Examined also: intended against actual, flow and state.
- Intended behaviour and source: the header defines the figure as "the held qty (holdings + same-day CNC positions)"
  and the rungs on it (IS-286); the mismatch rung is for "held > 0 and != row.qty, not explained by a clean exit"
  and cancels "the wrong-qty GTT" (IS-296; CGM L660 "a wrong-qty GTT would mis-sell on trigger"); the sweep never
  touches "a human/external GTT" (IS-290); DUPLICATE_SYMBOL keeps at most one open system trade per symbol
  (IS-289). No source addresses shares of the symbol held outside the trade.
- Actual code path: CGM `_gather` L453-482 (holdings summed per symbol whatever product or sign, L453-458; positions
  only when the upper-cased product is "CNC", each `max(0, qty)`, L459-482); `_handle_row` L491 (`held = int(held_qty.get(symbol, 0))`), (corrected at check: AU5 check A, GT-10; RESOLUTION 6 (AU5)) Draft wording: «`_handle_row` L492,» L504-507, L510,
  L515-516, L519, L531-539; `_reprotect` L615-621; `_recreate` L633-636 (`qty=held`); `_queue_preopen` L668-673.
- Actual behaviour and effective value: FACT: `held` is the sum over the account for the symbol; it is compared with the
  row's quantity and passed as the quantity of a recreated or re-protecting GTT. Same-day positions of another product
  (for example MIS) are excluded (MATCH part, CGM L461-462).
- Evidence and reasoning: lead: P5-S048, P5-S049, P5-S075, P5-S086; L1-051; L1-042. INTERPRETATION: with E further
  shares of the symbol in the account (a holding outside the trade or a residual of an earlier one): (1) at the first
  pass after placement `held = row_qty + E`, so the mismatch rung deletes the trade's correct GTT and latches the row
  (GT-21), leaving the position without a broker GTT; (2) after a full GTT exit `held = E != 0`, so the triggered rung
  calls `_reprotect`, which places a GTT for E shares that the trade never held (CGM L504-507, L633-636), subject to the
  straddle test (GT-18); (3) a negative holdings total (L1-041) lowers `held` and, on a triggered GTT, reaches the
  re-protect with that value. Whether the broker reports the same shares both in holdings and in positions on the day
  after a buy, and whether holdings can be negative, are UNKNOWN / NOT ESTABLISHED (P5-S117 (g)). (4) With a negative `held` and no trigger, rungs 3 to 5 all fail and the row returns "noop" every pass (CGM L515, L519, L531, L541), so it is neither stamped healthy nor flagged (added at check: AU5 check A, GT-10; AU5 check C, C-M3; RESOLUTION 6 (AU5)).
- Result and classification: ISSUE (latent), with a MATCH part (the CNC product filter on positions). FACT;
  INTERPRETATION. KNOWN DEFECT considered: (a) holds (the held figure); (b) holds (by the code the sum includes every
  holdings row of the symbol, so with E > 0 the comparison fails for certain); (c) not established (no source says the
  monitor handles shares outside the trade, and such shares are not part of the documented set-up); (d) not reached.
  Not given.
- Severity or impact: latent (needs shares of the symbol outside the trade, an input other than the established ones: the code's texts do contemplate shares and GTTs of a person in the account, CGM L95-99 "benign human GTTs that match the 0-trades case", L318-319, L341-342, but only for symbols with no open system trade; no source contemplates them in the trade's own symbol, so "an input other than the established ones" stands with that qualification). (corrected at check: AU5 check A, GT-10; RESOLUTION 6 (AU5)) Draft wording: «latent (needs shares of the symbol outside the trade, an input other than the established ones).»
  Not minor: a position loses its GTT, or a GTT sells shares outside the trade.
- Owner: A11 (the monitor's figure and its uses); A04 (the holdings and positions translation; RD-16, RD-22, PR-13
  unchanged).
- Cross-reference: AP-13; L1-051 (A11 side); L1-042 (A11 side); L1-041 (static side; GT-30); GT-15; GT-18; GT-21.
- Depends on: none.
- Rama: Rama's intent would be needed on whether shares of a symbol outside the system's trade were expected in the
  account; nothing is raised.

##### GT-11 — Every broker GTT status other than "active" and "triggered" is read as a missing GTT; the CANCELLED and REJECTED statuses the schema names are never written (ISSUE, latent)
- Area and flow: STUDY 7.4 and 7.7; `_handle_row`'s status test and the statuses written by the recreate and the close.
- Issue category (and categories examined): intended against actual; flow and state. Examined also: consistency across
  components (schema), weakness.
- Intended behaviour and source: the schema comment: "status lifecycle: ACTIVE -> TRIGGERED (broker fired the OCO) ->
  CLEANED (exit finalised / orphan swept); or ACTIVE -> CANCELLED|EXPIRED|REJECTED (broker-side end states)."
  (IS-303); the store docstring: "Transition a gtt_state row's status (ACTIVE->TRIGGERED->CLEANED, or
  ACTIVE->CANCELLED/EXPIRED/REJECTED)." (IS-299); the column CHECK admits the six values (core/schema.sql
  L1229-1231); the header's rung "GTT missing + holding + qty match -> AUTO-RECREATE" (IS-286).
- Actual code path: CGM `_handle_row` L498-501 (`triggered` and `present_active` only), L519-539; `_recreate` L631
  (`old_status`), callers L533 ("EXPIRED"), L621 ("TRIGGERED"), L687 ("EXPIRED"); `_finalize_gtt_exit` L555, L605
  ("CLEANED"); adoption L185 and sweep L326 (only "active").
- Actual behaviour and effective value: FACT: a broker GTT listed with any other status, or a non-dict entry, gives
  `triggered` and `present_active` both False, the same as a GTT absent from the list: with `held == row_qty` it is
  recreated in hours and the old row marked EXPIRED (or queued pre-open); with `held == 0` the trade is finalised as
  "GTT_EXIT"; with another positive `held` the mismatch rung runs with `gtt_present=False` (no delete). A11 code writes
  ACTIVE, TRIGGERED, EXPIRED and CLEANED; CANCELLED and REJECTED are written by no A11 code (CANCELLED only by A19's
  scripts/t2_cnc_gtt_realtest.py L345).
- Evidence and reasoning: lead: P5-S059, P5-S090, P5-S094. INTERPRETATION: a broker-side cancellation or rejection is
  stored as EXPIRED, or, when the holding is flat, closes the trade with exit_reason "GTT_EXIT"; a GTT cancelled at
  the broker by a person is re-placed by the system if the holding is intact. Which statuses the broker sends in
  practice is UNKNOWN / NOT ESTABLISHED (P5-S117 (h)).
- Result and classification: ISSUE (latent). FACT; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the status
  mapping); (b) holds (by the code any other value takes the missing branch); (c) not established (the statuses the
  broker sends are a server answer whose form is not established); (d) not reached. Not given.
- Severity or impact: latent (needs a broker status other than the two). Not minor: it affects stored statuses and
  closure labels (audit trail) and can re-place protection a person removed.
- Owner: A11 (the mapping and the writes); A03 (the CHECK and the lifecycle text); A04 (the payload, CS-12 unchanged).
- Cross-reference: AP-14; R-27 (A03 H-47, A11 side; GT-44); L1-016 (status writers); GT-13; GT-12.
- Depends on: none.
- Rama: no.

##### GT-12 — The ladder compares neither the broker GTT's triggers, leg prices or leg quantities nor the trade's status with the row, yet stamps the row verified (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 7.4; matching a row with the broker GTT (F23) and the healthy rung.
- Issue category (and categories examined): weakness; intended against actual. Examined also: flow and state,
  consistency across components (A04 CS-12).
- Intended behaviour and source: the header: the routine "keeps a delivery position's ONE broker-side OCO GTT in sync
  with reality" and applies "the M1 (qty) + M2 (one ACTIVE GTT) invariants" (IS-286); PATHS.md: "re-verifies each
  GTT vs broker (get_gtts + holdings + positions)" (IS-309); the store's touch: "Stamp last_verified_at after a
  healthy broker re-verify (no other change)." (SS L2415); CGM L660: "a wrong-qty GTT would mis-sell on trigger"
  (IS-296).
- Actual code path: CGM `_handle_row` L489-516 (id lookup L497, status L498-501, healthy L510-512 on `present_active
  and held == row_qty`); trades read nowhere in `_handle_row`.
- Actual behaviour and effective value: FACT: a row is matched to a broker GTT by id only; the broker GTT's
  `trigger_values`, its orders' prices and quantities, and the trade's status are not read in the ladder; a GTT whose
  legs were changed at the broker, or a row whose trade is already closed, is "healthy" and its `last_verified_at`
  touched whenever the holding equals the row's quantity. M1 (holding against row) and M2 (more than one ACTIVE row)
  are implemented (MATCH parts).
- Evidence and reasoning: lead: P5-S050, P5-S051, P5-S101; L1-046. INTERPRETATION: the case the mismatch rung exists
  for, a GTT whose quantity would mis-sell, is detected only through the holding, never through the GTT's own leg
  quantity; the verification stamp records a check of status and holding only. A row whose trade was closed by
  another route keeps driving the ladder until a close attempt meets the gate (CGM L552-556).
- Result and classification: ISSUE, with MATCH parts (M1, M2). FACT; INTERPRETATION. KNOWN DEFECT: not considered:
  (a) fails (no mechanism compares the legs or the trade's status).
- Severity or impact: latent (needs a broker GTT changed outside the system, or a trade closed by another route while
  its row stays ACTIVE). Not minor: a wrong broker GTT stays in place stamped verified.
- Owner: A11 (the ladder); A04 (the untranslated payload, CS-12 unchanged).
- Cross-reference: AP-15; L1-046 (A11 side); GT-11; GT-21; GT-25.
- Depends on: none.
- Rama: no.

##### GT-13 — An external close with a resting GTT is finalised as "GTT_EXIT", announced as "closed via GTT", after a delete whose outcome is not checked (ISSUE; KNOWN DEFECT contested)
- Area and flow: STUDY 7.4 and 7.5; rung 4 of `_handle_row` (GTT active, holding flat) into `_finalize_gtt_exit`.
- Issue category (and categories examined): intended against actual (closure label and alert); consistency across
  components (the store's and the closure contract's vocabulary); failure handling (the delete). Examined also: flow
  and state.
- Intended behaviour and source: CGM's comment "orphan: GTT still resting but position gone (external close) ->
  forensic-log + delete the now-pointless GTT + finalise the trade." (IS-292) and the header "GTT active +
  holding FLAT -> orphan: forensic-log + delete_gtt + finalise" (IS-286); SYSTEM_MAP "orphan-active-flat
  (delete+finalise)" (IS-007); the header's "GTT triggered + holding FLAT -> GTT_EXIT: finalise trade (3.5) — the
  PRIMARY delivery exit path, SYSTEM-OWNED (not human)" (IS-286); the store: "Distinct from CLOSED_MANUAL: a GTT
  exit is SYSTEM-OWNED, not an external/human close." (IS-019); the closure contract (dated 2026-07-26, later than
  CGM's 25-Jun-2026 text): "Suppress the CRITICAL only on POSITIVE evidence that one of our own legs accounts for the
  close" and `EXTERNAL_UNATTRIBUTED` "nothing of ours accounts for it" (IS-312); the contract does not list the GTT
  monitor among its writers.
- Actual code path: CGM `_handle_row` L519-526 (forensic log L523-524, `_safe_delete_gtt` L525, finalise with
  `reason="GTT_EXIT"` L526); `_safe_delete_gtt` L714-718 (an exception is logged at ERROR only); `_finalize_gtt_exit`
  L552 (`mark_trade_closed_gtt(trade_id, exit_reason="GTT_EXIT")`), L597-603 (PositionClosed from
  "cnc_gtt_monitor"), L610-612 (WARNING alert); sweep L347-357.
- Actual behaviour and effective value: FACT: a broker GTT still active while `held == 0` (the shares left the account
  without the GTT firing) leads to a WARNING forensic log line, a delete whose failure is only logged, and a close
  with exit_reason "GTT_EXIT", a SYSTEM-OWNED PositionClosed, capital release and the WARNING alert "Delivery position
  <symbol> closed via GTT (trade <id>); ... Capital released."; no CRITICAL alert is sent on this route. If the delete
  failed, the row is CLEANED and the next pass's sweep deletes the still-live GTT as a leak (CGM L347-357), with a
  WARNING.
- Evidence and reasoning: lead: P5-S056, P5-S062. INTERPRETATION: on the code's own evidence (an active, unfired GTT
  and a flat holding) none of the system's legs accounts for the close, yet it is labelled and announced as the
  system's GTT exit. The finalisation itself (close, release, CLEANED) is what CGM's comment and the header intend;
  the label and the alert are what the store's docstring and the later closure contract contradict.
- Result and classification: ISSUE. FACT; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the finalisation with a
  reason); (b) holds (the label "GTT_EXIT" and the alert text are fixed, so they are wrong for certain whenever the case
  occurs); (c) holds (CGM L521-522 says the route handles an external close, which can arise whenever the shares are
  sold outside the system); (d) contested: one tenable reading takes CGM L521-522 and the header, which send the
  external close through `_finalize_gtt_exit` (whose only reason is "GTT_EXIT"), as intending the outcome; the other
  takes SS L2424-2428 and the later closure contract as stating that an external close is not a GTT exit and must
  reach the operator at CRITICAL. Contested; none given.
- Severity or impact: latent (needs a sale outside the system while the GTT rests). Not minor: the stored exit reason
  and the closure publication are wrong for the case (audit trail), and the operator is told the system closed the
  position.
- Owner: A11 (the rung, the label and the alert); A03 (the store method and its docstring); A12 (closure
  classification, pointer); A14 (alert delivery, pointer).
- Cross-reference: AP-16; GT-17 (closure axes); GT-09 (an empty holdings answer reaches the same rung); GT-11; GT-43.
- Depends on: none.
- Rama: Rama's intent would be needed on how an external close of a GTT-protected delivery position was meant to be
  labelled and alerted; nothing is raised.

##### GT-14 — The GTT close's exit price is the last same-symbol, same-side fill of the day, else the LTP, else the entry price, with no product or order filter, no source label and silent errors (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 7.5; `_resolve_exit_price` and the exit time of `record_gtt_close_financials`.
- Issue category (and categories examined): logic and calculation; failure handling (silent swallow); weakness.
  Examined also: intended against actual, consistency across components (A04 RD-08, CG-15).
- Intended behaviour and source: "Best-effort exit price: broker trades (matching the exit side) -> LTP -> entry
  proxy. Mirrors the reconciler's CHECK1 resolution." (IS-298). No source states a product or order-id filter, a
  stored source label, or an exit time.
- Actual code path: CGM `_resolve_exit_price` L692-712 (trades loop L696-701, swallow L702-703, quote L704-709,
  swallow L710-711, entry proxy L712); `_finalize_gtt_exit` L564, L591-593 (no `exit_time` passed); SS
  `record_gtt_close_financials` L2456 (`ts = exit_time or _now_ist_iso()`), L2462 (`exit_time = COALESCE(exit_time,
  ?)`).
- Actual behaviour and effective value: FACT: the order of the three sources is the docstring's (MATCH part). The
  trades match takes the first entry from the end of the day's list with the same symbol and side and a positive
  quantity and price, whatever its product, order id or quantity (CGM L696-701); an exception from either broker read
  is swallowed with no log (CGM L702-703, L710-711); a 0.0, None or absent quote falls through to the entry price; the
  source used is neither stored nor logged (the INFO log at CGM L607-609 records the price only); the exit time is the
  time of the write at the pass, unless one is already stored.
- Evidence and reasoning: lead: P5-S065, P5-S066, P5-S068; L1-039; L1-055. INTERPRETATION: a later same-day SELL of the
  symbol on another product or another trade is taken as the GTT's exit price; with no fill and no quote the gross P&L
  is zero by construction; the stored exit time can be up to one monitor interval (60 polls of 15 s, ORC L335 and SYS
  L469) after the fill. Whether "Mirrors the reconciler's CHECK1 resolution" holds is A12's side and not compared here.
  The broker list's order is UNKNOWN / NOT ESTABLISHED (L1-039; P5-S117 (f)), as is the source each recorded close
  used (P5-S117 (k)).
- Result and classification: ISSUE, with MATCH parts (the stated order of sources). FACT; INTERPRETATION. KNOWN DEFECT
  considered: (a) holds (the resolution); (b) fails (the price chosen depends on the list's content and order, not
  certain); (c) not established; (d) not reached. Not given.
- Severity or impact: latent (needs another same-symbol same-side fill that day, a list order other than the
  assumed one, or no fill and no quote). Not minor: the exit price sets the P&L and the capital figures of the close,
  and the missing label weakens the audit trail.
- Owner: A11 (the resolution and its use); A04 (the trades and quote reads, RD-08, RD-29, RD-12, CG-15 unchanged); A12
  (CHECK1's resolution, pointer).
- Cross-reference: AP-17; L1-052 (A11 GTT side); L1-039 (GT-29); L1-055 (GT-31); R-37 (GT-45); L1-040 (GT-49).
- Depends on: none.
- Rama: no.

##### GT-15 — P&L and release use `trades.qty_filled` and one exit price; a re-protect books and releases nothing for the part a GTT sold (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 7.5 and 7.6; `_finalize_gtt_exit`'s quantity and the F6 re-protect.
- Issue category (and categories examined): logic and calculation; flow and state. Examined also: intended against
  actual, consistency across components (A09 FL-09).
- Intended behaviour and source: `_reprotect`: "F6: the GTT triggered but the holding is NOT flat (partial / no fill /
  gap through). Re-protect the REMAINING qty + CRITICAL. Do NOT close the trade." (IS-294); the close
  "Releases the delivery-bucket reservation, records financials, publishes PositionClosed" (IS-293). No source
  states how a GTT exit filled in parts is booked.
- Actual code path: CGM `_finalize_gtt_exit` L558-564 (entry price L560, `qty = int(trade["qty_filled"] or 0)` L561, the
  row's qty only without a trade row), L567-593; `_reprotect` L615-621; `_recreate` L623-650.
- Actual behaviour and effective value: FACT: the release and the P&L use the trade's `qty_filled` and the single exit
  price of GT-14, not the GTT row's quantity nor the quantities the GTT sold; `_reprotect` books, releases and records
  nothing for the shares the fired GTT sold, and does not close the trade (MATCH part, as its docstring says).
- Evidence and reasoning: lead: P5-S064, P5-S072; L1-089. INTERPRETATION: after a partial GTT fill and a successful
  re-protect, the final close prices every share of `qty_filled` at the last same-side fill; if the re-protect fails
  (GT-18) nothing is booked for either part and the trade leaves the monitor. When `held` (GT-10) differs from
  `qty_filled`, the recreated GTT's quantity and the quantity booked differ.
- Result and classification: ISSUE, with MATCH parts (re-protect does not close the trade). FACT; INTERPRETATION.
  KNOWN DEFECT considered: (a) holds; (b) fails (whether the figures are wrong depends on the fills, not certain); (c)
  not established (no source states the booking of a partial GTT exit). Not given.
- Severity or impact: latent (needs a GTT exit filled in parts, a broker event not established). Not minor: it changes
  the P&L and capital figures of the close.
- Owner: A11 (the quantities chosen); A09 (`release_used`, FL-09 unchanged).
- Cross-reference: AP-18; L1-089 (A11 GTT close side); GT-14; GT-16; GT-18; GT-10.
- Depends on: none.
- Rama: no.

##### GT-16 — The GTT close commits its CLOSED gate first and the release, financials, publication and CLEANED write separately; no path completes a trade left after the gate, and "Capital released." is sent whatever happened (ISSUE, with MATCH parts)
- Area and flow: STUDY 7.5 and 7.7; `_finalize_gtt_exit` from the gate to the alert.
- Issue category (and categories examined): failure handling; flow and state (commit order); intended against actual
  (alert text). Examined also: consistency across components (A03's transactions, A09's release), weakness.
- Intended behaviour and source: "Idempotent (3.5e): the OPEN/PARTIAL->CLOSED transition is the single gate; a
  duplicate observer gets False and does NOT double-release capital. Releases the delivery-bucket reservation,
  records financials, publishes PositionClosed (SYSTEM-OWNED), and marks the gtt_state row CLEANED." (IS-293);
  SYSTEM_MAP: "idempotent via the OPEN→CLOSED gate so a double-observe never double-releases" (IS-007). No source
  states that the steps after the gate are atomic or retried.
- Actual code path: CGM `_finalize_gtt_exit` L552-556 (gate; dup branch CLEANED), L558-559 (trade read, unguarded),
  L567 (`if entry_price > 0 and qty > 0`), L572-580 (costs), L581-596 (one try: `release_used` L582-588, then
  `record_gtt_close_financials` L591-593; except logs ERROR L594-596), L597-603 (publish, own try), L605 (CLEANED,
  unguarded), L606 (`forget`), L610-612 (alert); SS L2423-2437 and L2439-2468 (each in its own transaction).
- Actual behaviour and effective value: FACT: the CLOSED gate commits on its own; a duplicate call gets False and only
  cleans the row (MATCH part: no double release). After the gate, a stop or an exception from an unguarded step (the
  trade read, the CLEANED write) leaves a CLOSED trade with an ACTIVE row; the next pass reaches the gate again, gets
  False and only cleans the row, so no A11 path releases capital or records financials for it. A failed release skips
  the financials (same try) and is logged at ERROR only. With a 0.0 entry price or quantity nothing is released, P&L
  stays 0.0, and the trade is still CLOSED and published with `realized_pnl` 0.0. In every case the WARNING alert ends
  "Capital released." (CGM L610-612).
- Evidence and reasoning: lead: P5-S063, P5-S067, P5-S069, P5-S070, P5-S071; L1-022; L1-089. INTERPRETATION: the gate
  achieves exactly-once release only in the sense of at most once; a partial finalisation is permanent, and the
  operator's alert asserts a release that may not have happened. How many CLOSED "GTT_EXIT" trades lack financials or
  a release is UNKNOWN / NOT ESTABLISHED (P5-S117 (j)).
- Result and classification: ISSUE, with MATCH parts (idempotency against a duplicate observer; publication isolated
  by its own try). FACT; INTERPRETATION. KNOWN DEFECT considered (for the alert): (a) holds (the alert); (b) holds (its
  text is fixed and sent after a failed or skipped release); (c) not established (a release failure or a 0.0 entry
  price is not shown to arise under the documented set-up); (d) not reached. Not given.
- Severity or impact: not minor: capital may stay committed with no alert that says so, financials may be missing, and
  the alert misstates the outcome (operator awareness, audit trail).
- Owner: A11 (the sequence and the alert); A09 (the release); A03 (the separate transactions and the predicates).
- Cross-reference: AP-19; L1-022 (A11 side); L1-089 (A11 side); R-32 (GT-41); R-33 (GT-42); GT-15; GT-17; GT-25.
- Depends on: none.
- Rama: no.

##### GT-17 — The GTT route writes neither closure axis although the closure vocabulary names "GTT" as the delivery exit mechanism (ISSUE)
- Area and flow: STUDY 7.5 and 7.7; the trades writes of the GTT close.
- Issue category (and categories examined): consistency across components; intended against actual. Examined also:
  flow and state.
- Intended behaviour and source: the closure contract (2026-07-26): two axes, `closure_source` ("WHO/WHAT closed it")
  and `exit_mechanism` ("HOW the order reached the broker"), with "A GTT leg *is* an SL or a TGT for classification;
  that it was broker-managed is a mechanism. Merging them means that in Slice 2.5 — where **every** CNC exit runs
  through a GTT — delivery exits become unattributable by reason", and `exit_mechanism` values including "`GTT`
  (broker-managed OCO, delivery)" (IS-312). The store's setter: "record WHO closed the trade (and HOW) on a row
  the reconciler finalized" (SS L1776-1777). The contract's writer list does not name the GTT monitor.
- Actual code path: SS `mark_trade_closed_gtt` L2423-2437 (sets status, exit_reason, updated_at); SS
  `record_gtt_close_financials` L2439-2468 (sets exit_price, exit_time, gross_pnl, charges, net_pnl, updated_at); SS
  `set_trade_closure_axes` L1772-1792; its callers: ORC L1340 and scripts/backfill_closure_source_w8.py L246 only.
- Actual behaviour and effective value: FACT: no A11 GTT code writes `closure_source` or `exit_mechanism`; after a GTT
  close both stay as they were (NULL unless written elsewhere).
- Evidence and reasoning: lead: P5-S091; L1-022 (owner text names "the closure-axis wiring ... (`set_trade_closure_axes`)").
  INTERPRETATION: the later contract foresees delivery exits attributed by reason with the mechanism GTT; the GTT
  route records only exit_reason "GTT_EXIT", which merges reason and mechanism, the collision the contract describes.
- Result and classification: ISSUE. FACT; INTERPRETATION. KNOWN DEFECT: not considered: (a) fails (no mechanism writes
  the axes on this route).
- Severity or impact: not minor: closure attribution of every GTT close is missing (audit trail). No other severity
  word.
- Owner: A11 (the GTT close's writes); A12 (closure classification, the contract's writer); A03 (the setter).
- Cross-reference: AP-20; L1-022; GT-13; GT-16.
- Depends on: none.
- Rama: no.

##### GT-18 — `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row and the trade leaves the monitor and the reconciler's exclusion; the F6 re-placement reuses the fired triggers (ISSUE; KNOWN DEFECT contested)
- Area and flow: STUDY 7.6 and 7.7; `_recreate` from the in-hours recreate (old status EXPIRED), the pre-open drain
  (EXPIRED) and the F6 re-protect (TRIGGERED).
- Issue category (and categories examined): failure handling; flow and state (commit order, latch); intended against
  actual. Examined also: consistency across components (ORC's exclusion), logic (triggers reused).
- Intended behaviour and source: "T1: mark the old row done, drop the placer cache, and place a FRESH GTT for the
  held qty (Y3: place_for_fill fetches a fresh LTP). On failure -> CRITICAL + needs_review (do not crash, do not leave
  it silently unprotected)." (IS-295); Y2: "an anomaly already flagged for manual review -> stand down (no
  re-alert, no auto-act) until the operator clears it or the state changes" (IS-291); the schema: needs_review
  "latches a qty-mismatch / ownership anomaly so its CRITICAL alert fires ONCE per state" (IS-303); ORC's
  exclusion comment: delivery trades with an ACTIVE row are excluded because "CHECK1 would wrongly mark it
  CLOSED_MANUAL and G5b/CHECK9 would place a spurious SL" (IS-304). HISTORICAL legacy finding: the 04-Jul audit
  H-6 says `_recreate` "flips the row to TRIGGERED first, then place_for_fill fails the C8 straddle (LTP is now beyond
  the fired trigger by definition), so the row lands in needs_review and get_active_gtt_states() never returns it
  again" (IS-316).
- Actual code path: CGM `_recreate` L623-650 (old status L631, `forget` L632, place L633-636 with
  `sl_price=float(r["sl_trigger"])`, `tgt_price=float(r["tgt_trigger"])`, except L645, latch on `r["gtt_id"]` L646
  (unguarded), CRITICAL alert L647-649); `_reprotect` L615-621 (a CRITICAL alert first); SS
  `get_active_gtt_states` L2379-2382 (`status = 'ACTIVE'`); ORC L866-870; CG L253-262.
- Actual behaviour and effective value: FACT: the old row leaves ACTIVE before the placement; when place_for_fill
  raises, the latch is written on that retired row, which `get_active_gtt_states` no longer returns, so the latch is
  never read; the trade then has no ACTIVE row, is not reconciled by the monitor and is not excluded by ORC (ORC
  L866-870). The CRITICAL "GTT re-protect FAILED — <symbol> ... Manual intervention required." is sent (not silent).
  FACT: on the F6 route the new GTT reuses the fired triggers; the straddle test needs `sl_trigger < LTP <
  tgt_trigger` with 0.25% distance (CG L253-262), so it refuses whenever the LTP is still at or beyond the fired
  trigger. If the placement succeeds but its INSERT fails, the new live GTT has no row and the trade no ACTIVE row
  until the adoption prepass adopts it (CGM L159-253). If the status write at L631 itself raises, the latch lands on
  the still-ACTIVE row, which then stands down (GT-20). The latch write at L646 is itself unguarded inside the except: if it raises, it also ends the pass (GT-25) (added at check: AU5 check A, GT-18; RESOLUTION 3.3, 6 (AU5)).
- Evidence and reasoning: lead: P5-S073, P5-S074; L1-023. INTERPRETATION: the needs_review stand-down the docstring
  names does not take effect on the failure route; the trade passes from the GTT monitor to the reconciler's MIS-path
  checks, which ORC's own comment calls wrong for a carried CNC holding (A12's consequences, pointer). On the F6 route
  the failure is the common case, not an exception, because the triggers are those that just fired.
- Result and classification: ISSUE. FACT; INTERPRETATION. KNOWN DEFECT considered: (a) holds (the latch on failure);
  (b) holds (by the code the latch is written on the retired row for certain, and the ACTIVE-only read never returns
  it); (c) holds (the docstring says the failure is handled; placement failures arise under the committed set-up, and
  on the F6 route whenever the LTP is beyond the fired trigger); (d) contested: one tenable reading takes the outcome as
  contradicting the Y2 stand-down (IS-291) and ORC's exclusion intent (IS-304); the other takes the docstring's
  literal terms, "CRITICAL + needs_review" and "do not leave it silently unprotected", as met (the CRITICAL is sent and
  the latch is written, as an audit mark on the retired row). Contested; none given. A later legacy source, IS-469 (docs/audit/wave7_triage_21jul2026.md L55, L60, 21-Jul-2026, after the 04-Jul finding IS-316: "NOT A DEFECT — latent / mitigated / clamped"; "Fail-loud now — on failure sets `needs_review` + CRITICAL alert (no longer silent permanent-retire); residual flip-before-place window is alerted"), is a HISTORICAL assessment of an audit item, not a statement of intended behaviour: it weighs for the second reading and is not decisive. Its ground assumes that the latch acts, but the code writes the latch on the row it has just retired (CGM L631 status first; L646 latch), which `get_active_gtt_states` (SS L2379-2382, ACTIVE only) never returns; and it says nothing on the reconciler consequence: ORC builds `delivery_trade_ids` from the ACTIVE rows (ORC L866-869) and skips CHECKs 1, 3, 4 and 5 only for those trades (ORC L882-884); the trade, now outside that set, enters the loop and, where the broker positions snapshot holds no position for its symbol (`bp is None`, ORC L886-888), is passed to CHECK1, `_check1_manual_close` (ORC L1194 onward), which ORC's own comment says would wrongly mark a carried CNC holding CLOSED_MANUAL (ORC L860-863; INTERPRETATION; whether a carried holding is absent from positions() at run time is UNKNOWN / NOT ESTABLISHED; what CHECK1 then does is A12's, pointer). The FIX-183 adoption prepass that runs first (ORC L827-833 calling CGM `adopt_orphan_gtts`, CGM L159 onward) adopts only a LIVE broker GTT that has no gtt_state row (CGM L185-191), so where the replacement placement failed it does not restore the exclusion (whether a placement that raised after the broker accepted it leaves an adoptable GTT is NOT ESTABLISHED). The KNOWN DEFECT stays contested, none given; the AU5 check's change to "considered, not given" is not upheld (corrected at resolution: RESOLUTION 3.3, 8.4).
- Severity or impact: not minor: it affects the detection and recovery of an unprotected delivery position and hands
  it to checks its own reconciler says are wrong for it.
- Owner: A11 (the recreate and the latch); A03 (the separate transactions); A12 (CHECK1, G5b, CHECK9, pointer).
- Cross-reference: AP-21; L1-023 (A11 side); GT-15; GT-20; GT-10; GT-19; GT-23.
- Depends on: none.
- Rama: Rama's intent would be needed on whether a failed re-protect was meant to keep the trade under the GTT
  monitor; nothing is raised.

##### GT-19 — The pre-open drain re-places with the queued quantity and re-reads neither the GTT list nor the holding (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 7.6; Y1 pre-open queue: `_queue_preopen` and `_drain_preopen` at the first in-hours pass.
- Issue category (and categories examined): flow and state; intended against actual. Examined also: failure handling,
  weakness.
- Intended behaviour and source: "Y1: recreate every queued pre-open GTT on the first in-hours cycle, fetching a fresh
  row each time (state may have changed since queuing)." (IS-297); the pass comment: drain "BEFORE the broker
  gather, so the main loop sees the freshly-recreated GTTs as healthy rather than "missing" off a now-stale snapshot."
  (CGM L116-118); the header "QUEUE pre-open (Y1) + WARN" (IS-286).
- Actual code path: CGM `_queue_preopen` L668-673 (queued `qty = held`); `_drain_preopen` L675-689 (queue copied and
  cleared under the lock L678-680; `get_active_gtt_for_trade` L683; skip if None L684-686; `_recreate(r,
  int(spec["qty"]), old_status="EXPIRED", ...)` L687-688); `reconcile` L119-122 (drain before the gather).
- Actual behaviour and effective value: FACT: the drain runs before the gather and re-fetches only the row (MATCH
  part: the row is re-read and a gone row is skipped, as the docstring says); it does not re-read the broker GTT list or
  the holding, and places a fresh GTT for the quantity queued before the open, retiring the row as EXPIRED. The queue
  is in memory only (CGM L94).
- Evidence and reasoning: lead: P5-S077. INTERPRETATION: (1) if the GTT that looked missing before the open is listed
  again, the drain places a second GTT and retires the row of the live first one; the same pass's sweep then finds the
  first GTT active with a non-ACTIVE row and deletes it (CGM L347-357), so two GTTs stand briefly; (2) if the holding
  changed since queuing, the new GTT carries the old quantity and the next pass's mismatch rung deletes it and latches
  the row (GT-21). The docstring's "state may have changed" is honoured for the row only.
- Result and classification: ISSUE, with MATCH parts (row re-fetch; drain before the gather). FACT; INTERPRETATION.
  KNOWN DEFECT considered: (a) holds (the re-fetch); (b) fails (the outcome depends on whether the GTT reappears or the
  holding changes, not certain); (c) not established. Not given.
- Severity or impact: latent (needs a GTT listed again, or a holding change, between the pre-open pass and the first
  in-hours pass). Not minor if reached (a duplicate GTT, or a GTT deleted by the mismatch rung).
- Owner: A11.
- Cross-reference: AP-22; GT-18; GT-21; GT-32 (the queue's loss at a restart).
- Depends on: none.
- Rama: no.

##### GT-20 — No code clears `needs_review`, while the store's and CGM's texts describe a clear "until the operator clears it or the state changes" (ISSUE)
- Area and flow: STUDY 7.6 and 7.7; the Y2 latch on a gtt_state row.
- Issue category (and categories examined): intended against actual; flow and state. Examined also: weakness
  (detection and recovery).
- Intended behaviour and source: "Y2: latch (1) / clear (0) the needs_review flag so an anomaly alerts ONCE per state
  rather than every reconcile cycle." (IS-300); "Y2: an anomaly already flagged for manual review -> stand down
  (no re-alert, no auto-act) until the operator clears it or the state changes." (IS-291); the test expects a
  second pass to return "needs_review:<symbol>" with no new CRITICAL (IS-313).
- Actual code path: SS `set_gtt_state_needs_review` L2404-2412; callers (git grep, non-test .py, .sh, .sql): CGM L646
  and L661, both with 1; CGM `_handle_row` L495-496 (returns before any comparison); readers: CGM L495 and the ops
  dashboard's display read (ops_dashboard/backend/readers/db_reader.py L972, not A11's).
- Actual behaviour and effective value: FACT: no code path writes 0; a latched ACTIVE row returns "needs_review" on every
  pass before the status or holding is read, so a change of state never clears it; the row stays ACTIVE, so the trade
  stays excluded from the reconciler's checks (ORC L866-870). The once-only alert matches the test (MATCH part).
- Evidence and reasoning: lead: P5-S093, P5-S052; L1-024. INTERPRETATION: after a quantity mismatch (GT-21) the
  position has no broker GTT, is not reconciled by the monitor and is excluded from the reconciler, with no repeat
  alert, until a manual database change; "or the state changes" is not implemented. Whether an operator procedure
  outside the code cleared rows is UNKNOWN / NOT ESTABLISHED.
- Result and classification: ISSUE, with a MATCH part (alert once). FACT; INTERPRETATION. KNOWN DEFECT: not considered:
  (a) fails (no clearing mechanism exists).
- Severity or impact: not minor: it affects recovery and the detection of an unprotected position. No other severity
  word.
- Owner: A11 (the stand-down and the absent clear); A03 (the setter, unchanged).
- Cross-reference: AP-23; AP-30 (SS L2405-2406, CGM L493-494); L1-024 (A11 side); GT-21; GT-18; GT-24.
- Depends on: none.
- Rama: Rama's intent would be needed on how a latched row was meant to be cleared; nothing is raised.

##### GT-21 — A quantity mismatch deletes the GTT, latches the row and keeps it ACTIVE, as designed; the alert says "Wrong-qty GTT cancelled" whether or not a GTT was present or deleted (ISSUE, with MATCH parts)
- Area and flow: STUDY 7.4 and 7.6; rung 3 of `_handle_row` into `_qty_mismatch`.
- Issue category (and categories examined): intended against actual (alert text); failure handling (unchecked
  delete). Examined also: flow and state, weakness.
- Intended behaviour and source: the header "QTY MISMATCH (held != row.qty, > 0) -> CRITICAL ONCE (Y2 needs_review) +
  cancel the wrong-qty GTT + NO recreate + NO soft-kill" (IS-286); the docstring "held > 0 and != row.qty, not
  explained by a clean exit. CRITICAL ONCE (Y2 needs_review) + cancel the wrong-qty GTT (forensic-log first) + NO
  recreate + NO soft-kill + intraday UNAFFECTED." (IS-296); SYSTEM_MAP "qty-mismatch (CRITICAL ONCE via Y2
  needs_review + cancel wrong-qty GTT + NO recreate + NO soft-kill + intraday unaffected)" (IS-007); the test
  expects the latch, no GTT left, no soft kill and one CRITICAL (IS-313).
- Actual code path: CGM `_handle_row` L515-516; `_qty_mismatch` L652-666 (forensic log L657-658; delete only `if
  gtt_present` L659-660; latch L661; CRITICAL alert L662-665); `_safe_delete_gtt` L714-718.
- Actual behaviour and effective value: FACT: forensic log, delete when the GTT is listed active, latch, CRITICAL,
  no recreate, no soft kill; the row stays ACTIVE (MATCH parts: what all four sources state). The alert text says
  "Wrong-qty GTT cancelled; flagged for manual review." in every case, including `gtt_present=False` (no delete was
  attempted) and a delete that failed (logged at ERROR only).
- Evidence and reasoning: lead: P5-S086, P5-S055. INTERPRETATION: the design leaves the position with no broker GTT and,
  because the row stays ACTIVE, excluded from the reconciler's checks until the latch is cleared, which no code does
  (GT-20); with an account-level `held` (GT-10) this rung also runs when the trade's own GTT was correct. The text
  error tells the operator a cancellation happened when none did, or when the GTT is still live.
- Result and classification: ISSUE, with MATCH parts (the designed rung). FACT; INTERPRETATION. KNOWN DEFECT considered
  (for the alert): (a) holds; (b) holds (the text is fixed); (c) holds (the rung runs with `gtt_present=False` under
  the committed set-up when a mismatched row's GTT is not listed active); (d) fails: the sources describe the rung for a
  present wrong-qty GTT and say nothing on the absent case, so the outcome does not contradict every source. Not given.
- Severity or impact: not minor: it affects operator awareness of whether a live GTT remains. No other severity word.
- Owner: A11.
- Cross-reference: AP-24; GT-10; GT-20; GT-12; GT-19.
- Depends on: none.
- Rama: no.

##### GT-22 — No gtt_state UPDATE carries a from-state predicate (ISSUE; runtime UNKNOWN / NOT ESTABLISHED)
- Area and flow: STUDY 7.7 (A4 input); every gtt_state write by A11 code with its predicate.
- Issue category (and categories examined): flow and state (guards); consistency across components (the trades gate
  has a predicate); weakness. Examined also: intended against actual.
- Intended behaviour and source: the store's lifecycle "Transition a gtt_state row's status (ACTIVE->TRIGGERED->CLEANED,
  or ACTIVE->CANCELLED/EXPIRED/REJECTED)" (IS-299) and the schema's lifecycle (IS-303) name the transitions;
  no source requires a predicate. The trades gate of the same route does test the from-state ("WHERE trade_id = ? AND
  status IN ('OPEN', 'PARTIAL')", SS L2433).
- Actual code path: SS `update_gtt_state_legs` L2345-2368, `set_gtt_state_status` L2394-2402,
  `set_gtt_state_needs_review` L2404-2412, `touch_gtt_state_verified` L2414-2421, each `WHERE gtt_id = ?` only; A11
  callers CG L203, CGM L511, L555, L605, L631, L646, L661.
- Actual behaviour and effective value: FACT: every UPDATE matches by id alone, so a late or repeated call overwrites
  whatever status, legs, latch or stamp the row has: the dup branch cleans a row of any status (CGM L555), `_recreate`
  writes its old status whatever the row's current one (CGM L631), the fill path's leg update rewrites a retired row
  (GT-05), a touch stamps a row retired after the pass's read (CGM L511).
- Evidence and reasoning: lead: P5-S090, P5-S092; L1-025. INTERPRETATION: the transitions named by the texts are not
  enforced; with no shared lock (GT-06) an interleaving can move a row backwards or stamp a retired row. Whether this
  occurred is UNKNOWN / NOT ESTABLISHED (P5-S117 (i)).
- Result and classification: ISSUE (a weakness the code demonstrates), runtime part UNKNOWN / NOT ESTABLISHED. FACT;
  INTERPRETATION. KNOWN DEFECT considered: (a) holds (the setters are the transition mechanism the texts name, SS L2395-2396); (b) fails (each outcome needs an interleaving, not certain); (c) not established; (d) not reached. Not given. (corrected at check: AU5 check A, GT-22; RESOLUTION 6 (AU5)) Draft wording: «KNOWN DEFECT considered: (b) fails (each outcome needs an interleaving, not certain). Not given.»
- Severity or impact: not minor if reached (stored statuses and the latch, audit trail and detection). No other
  severity word.
- Owner: A11 (the callers); A03 (the setters, Q-09 unchanged).
- Cross-reference: AP-25; L1-025 (A03 Q-09, GT part; AU3 and AU6 record their parts); GT-05; GT-06; GT-11. Pointer: LC-25 (AU7; the trades gate SS L2428-2436 admits only OPEN and PARTIAL, so a delivery trade in EXITING with an ACTIVE GTT is not closed by the GTT exit; reach at the committed configuration NOT ESTABLISHED); the two records share facts, not a finding, and each keeps its own subject (corrected at resolution: RESOLUTION 4, 8.5, 12 item 2; LC-25 is AU7 check C's proposed record, adopted).
- Depends on: none.
- Rama: no.

##### GT-23 — Adoption binds a broker GTT to a trade by symbol, as designed, but writes no cache entry, so a later placement for the adopted trade places a second GTT; its row is stamped verified without a holding comparison (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 7.6 and 7.8; FIX-183 adoption prepass at the top of reconcile_once (start-up and poll), and the
  placer's cache.
- Issue category (and categories examined): consistency across components (durable state and hot cache); flow and
  state. Examined also: intended against actual, weakness.
- Intended behaviour and source: adoption docstring: "Reconstruct any LIVE broker GTT (status 'active') that has NO
  gtt_state row, correlating it to its open delivery trade ... Adoption ONLY ever INSERTs a gtt_state row or WARNs —
  it NEVER deletes a live GTT" (IS-288); SYSTEM_MAP and PATHS.md: correlate by symbol, "**exactly 1** open CNC trade
  with no existing ACTIVE row → ADOPT ... **0** trades → ... WARN; **>1** ... WARN, no adopt; **1 but already has an
  ACTIVE row** → WARN, no adopt" (IS-308, IS-309); the placer: "durable gtt_state is the source of truth;
  _trade_gtts is a hot cache rebuilt from it on boot" (IS-267); "One GTT per trade (C3)" (IS-268); main.py:
  hydration "so a restart MODIFIES (never duplicates) a surviving GTT" (IS-307); the insert's stamp "last_verified_at
  = created_at, since a fresh place is confirmed at the broker" (IS-301); "DUPLICATE_SYMBOL guarantees ≤1 open
  trade per symbol, so each list is normally 0 or 1" (IS-289).
- Actual code path: CGM `adopt_orphan_gtts` L159-253 (status L185-186, existing row by id L190-191, reconstruct L193,
  candidates L203-205, refusals L207-231, insert L233-245); `_reconstruct_from_broker_gtt` L255-282;
  `_delivery_open_trades_by_symbol` L284-302; SS `insert_gtt_state` L2314-2343 (stamp L2338-2342); CG place_for_fill
  L123-138 (cache read only); CG `hydrate_from_store` L166-187 (boot only, main.py L3039); ORC L691-707, L833.
- Actual behaviour and effective value: FACT: binding is by exact symbol among open DELIVERY trades, with the three
  refusals and a once-per-id warning (MATCH parts, as IS-308 states); the code handles more than one candidate
  without relying on the DUPLICATE_SYMBOL guarantee its docstring cites (CGM L214-220) (corrected at check: AU5 check A, GT-23; RESOLUTION 6 (AU5)) Draft wording: «(L215-221)». FACT: adoption writes the row only;
  no cache entry is made (the placer is not called), and the cache is rebuilt only at boot. FACT: the inserted row's
  `last_verified_at` is the insert time; adoption compares no holding (the next pass's M1 does).
- Evidence and reasoning: lead: P5-S078, P5-S080, P5-S081. INTERPRETATION: a row-less GTT arises from a failed persist
  at placement (GT-04), which can happen while the entry is still filling; in the in-process persist-failure case of GT-04 the placer writes its cache before persisting (CG L140-141 precede L145-149), so after adoption the next `place_for_fill` for the trade finds the id and MODIFIES the adopted GTT (its leg update then matches the adopted row, which carries the same broker id): no second GTT. The cache misses only when the adopted GTT was never in this process's cache: a restart between the placement and the adoption (boot hydration main.py L3039 runs before the first `reconcile_once` at main.py L3880 and before ORC `start`, so the adopted row is not hydrated), or a GTT placed outside this process's placer (a GTT predating the table, IS-308); then the next place_for_fill for that trade (a further partial fill, or the exit retry) misses the cache and places a second GTT, whose INSERT gives the trade a second ACTIVE row; M2 then soft kills on every pass (GT-24). With a non-numeric id (GT-04) the cache holds the unusable id and the later modify fails at ZA L791. (corrected at check: AU5 check A, GT-23; RESOLUTION 6 (AU5)) Draft wording: «after adoption, the next place_for_fill for that trade (a further partial fill, or the exit retry) misses the cache and places a second GTT, whose INSERT gives the trade a second ACTIVE row; M2 then soft kills on every pass (GT-24).» This contradicts the "source of truth" and
  "never duplicates" texts, since the placer consults only the cache. The stamp claims a broker confirmation that, for
  adoption, covers the GTT's status only.
- Result and classification: ISSUE, with MATCH parts (binding rule, refusals, no deletion, warn once). FACT;
  INTERPRETATION. KNOWN DEFECT considered: (a) holds (the hot cache as the durable state's mirror); (b) holds only where the cache lacks the entry (a restart between placement and adoption, or a foreign GTT): there, after adoption, a place_for_fill for the trade misses the cache for certain; (corrected at check: AU5 check A, GT-23; RESOLUTION 6 (AU5)) Draft wording: «(b) holds for the cache miss (after adoption, a place_for_fill for the trade misses the cache for certain);» (c) not established (an
  adoption followed by another placement for the same trade needs a persist failure during the entry's fills, not
  shown to arise under the documented set-up); (d) not reached. Not given.
- Severity or impact: latent (a failed persist followed by a restart before adoption, or a foreign GTT, and a further placement for the same trade). (corrected at check: AU5 check A, GT-23; RESOLUTION 6 (AU5)) Draft wording: «latent (needs a failed persist and a further placement for the same trade).» Not minor if reached
  (two live GTTs, a soft kill on every pass).
- Owner: A11 (adoption and the cache); A12 (the prepass's call site, unchanged); A06 or A10 (DUPLICATE_SYMBOL, cited
  only as the docstring's claim, not verified here).
- Cross-reference: AP-26; AP-30 (CGM L286-287); GT-04; GT-24; GT-27; GT-47; GT-32.
- Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (CGM's adoption prepass, part of AU5's share of P7-S130); the result does not turn on it. (corrected at check: AU5 check A, GT-23; AU5 check G point 2; AU5 check F.6; RESOLUTION 6 (AU5), 8.1, 9.1) Draft wording: «- Depends on: P7-S130 (OPEN FOR RAMA): CGM's adoption prepass is part of AU5's share of P7-S130.»
- Rama: no.

##### GT-24 — The M2 soft kill with its CRITICAL alert, and the cap alerts at 45 and 50, repeat on every pass with no latch; the M2 trade's rows are never reconciled while the condition lasts (ISSUE, latent)
- Area and flow: STUDY 7.4 and 7.6; M2 in `reconcile`, `_soft_kill`, the cap alerts in `_orphan_sweep_and_cap`.
- Issue category (and categories examined): intended against actual (alert de-duplication); flow and state. Examined
  also: weakness, consistency across components (A13's soft kill, pointer).
- Intended behaviour and source: the schema: "needs_review (Y2) latches a qty-mismatch / ownership anomaly so its
  CRITICAL alert fires ONCE per state rather than every reconcile cycle." (IS-303); the header ">1 ACTIVE GTT for
  one trade -> SOFT-KILL (ownership ambiguity)" (IS-286); SYSTEM_MAP: "**>1 ACTIVE → SOFT-KILL**" and "Y2 de-dup"
  (IS-007); the 50-cap: "WARNING as the active-GTT count nears the 50 broker cap" (IS-290). No source asks the
  cap alert to fire once.
- Actual code path: CGM `reconcile` L134-147 (M2 on every pass; the trade's rows skipped at L145-146); `_soft_kill`
  L720-728 (`soft_kill` call and a CRITICAL alert each time); `_orphan_sweep_and_cap` L328-334 (cap alert every pass
  while `n >= 45`; CRITICAL at 50); caps L49-51.
- Actual behaviour and effective value: FACT: while a trade has more than one ACTIVE row, every pass (start-up, and each
  in-hours monitor pass) calls the soft kill and sends a CRITICAL; no needs_review latch is set on those rows; the
  ladder skips them, so their GTTs are neither verified, recreated nor finalised. The cap alert repeats each pass while
  the count stays at 45 or more.
- Evidence and reasoning: lead: P5-S061, P5-S083, P5-S087. INTERPRETATION: "ownership anomaly" in the schema's latch
  sentence covers the M2 case ("ownership ambiguity", CGM L141, L727), yet the latch is applied only to the quantity
  mismatch and the failed recreate; the repetition contradicts the stated once-per-state purpose. While M2 lasts, a
  fired GTT of that trade is not finalised by the monitor. The soft kill's effect on repetition is A13's.
- Result and classification: ISSUE (latent). FACT; INTERPRETATION. KNOWN DEFECT: not considered: (a) fails (no
  de-duplication mechanism is applied on the M2 path). The cap-alert repetition is recorded as fact, with no intent
  source against it.
- Severity or impact: latent (needs more than one ACTIVE row for a trade, GT-27, or 45 or more active GTTs). Not minor:
  repeated CRITICAL alerts and soft kills affect operator awareness and control, and the M2 trade's protection is not
  reconciled.
- Owner: A11 (the M2 path and its alerts); A13 (the soft kill, call and consequence); A14 (alert delivery, pointer).
- Cross-reference: AP-27; L1-016 (GT-27); GT-06; GT-20; GT-23.
- Depends on: none.
- Rama: no.

##### GT-25 — An exception inside a monitor pass abandons the remaining rows and the sweep, with an ERROR log at the reconciler and no alert; two payload shapes raise outside any try (ISSUE, with MATCH parts)
- Area and flow: STUDY 7.4 and 7.10 (H32); `reconcile`'s steps, the adoption prepass, and their callers in ORC.
- Issue category (and categories examined): failure handling; weakness. Examined also: intended against actual,
  consistency across components (A04 CS-12's payload).
- Intended behaviour and source: ORC: "startup must never crash" and "never kill the poll thread" (IS-305); the
  prepass "Never raises — a prepass failure must not stop the reconcile's own safety checks from running"
  (IS-306); Y4 "it never crashes" for a gather failure (IS-287). No source states per-row isolation inside a
  pass.
- Actual code path: CGM `reconcile` L108-156 (no try around L128, the M2 loop, the row loop L144-147 or the sweep
  L150); unguarded store calls in the ladder and actions (CGM L511, L552, L555, L558-559, L605, L646 inside the except,
  L661, L339); `_reconstruct_from_broker_gtt` L261-266 (before its try L267-275); `_forensic_log_gtt` L738; callers ORC
  L435-439 (start-up), L684-689 (poll), L704-707 (prepass).
- Actual behaviour and effective value: FACT: an exception from any step propagates out of `reconcile`; the reconciler
  logs it at ERROR and goes on (MATCH part: no crash, as intended); the rows after the failing one and the sweep are
  not handled in that pass, and no alert is sent. FACT (lead: P5-M03): a broker GTT whose `condition` is truthy but not
  a dict, or whose `trigger_values` or `orders` has no length, raises at CGM L262 or L265, outside the try at L267-275,
  and ends the adoption prepass (ORC L704-707, logged); the same `condition` shape read at CGM L738 in the sweep ends the
  monitor pass.
- Evidence and reasoning: lead: P5-S045, P5-S110, P5-M03; L1-046. INTERPRETATION: a persistent exception, for example
  one odd GTT payload listed at the broker (a GTT without a row, which the sweep forensic-logs on every pass), repeats
  on every pass and silently stops the work after it; a transient store error stops one pass. The intent texts are met
  in their own terms (nothing crashes), while monitoring of later rows is lost without an operator alert.
- Result and classification: ISSUE, with MATCH parts (no crash; the prepass wrapper catches). FACT; INTERPRETATION.
  KNOWN DEFECT considered: (a) holds (the callers' except clauses ORC L438-439, L688-689, L706-707 are the mechanism for an exception in a pass); (b) fails (the loss needs an exception, not certain); (c) not established; (d) not reached. Not given. (corrected at check: AU5 check A, GT-25; RESOLUTION 6 (AU5)) Draft wording: «KNOWN DEFECT considered: (b) fails (the loss needs an exception, not certain). Not given.»
- Severity or impact: not minor: it affects the detection of unprotected positions for the rows not reached. No other
  severity word.
- Owner: A11 (the pass's structure); A12 (the callers' handling, unchanged); A04 (the payload, CS-12 unchanged).
- Cross-reference: AP-28; L1-046 (A11 side); GT-12; GT-16; GT-43.
- Depends on: none.
- Rama: no.

##### GT-26 — The placer's hot cache keeps the entry of a trade closed by any route other than the monitor's GTT exit (UNKNOWN / NOT ESTABLISHED)
- Area and flow: STUDY 7.8; the cache `_trade_gtts` and `forget`.
- Issue category (and categories examined): flow and state; weakness (examined, none demonstrated). Examined also:
  intended against actual.
- Intended behaviour and source: `forget`: "drop the hot-cache entry for a trade so the NEXT place_for_fill PLACES a
  fresh GTT instead of MODIFYing the old gtt_id. Used by the reconcile when a GTT vanished at the broker and must be
  recreated." (CG L92-94); the cache is "a hot cache rebuilt from it on boot" (IS-267). No source states that the
  cache is cleaned when a trade closes by another route.
- Actual code path: CG `forget` L91-96; callers CGM L606 (after a GTT close) and L632 (recreate) only (git grep);
  the dup branch CGM L552-556 cleans the row without `forget`; OP's emergency exit and A12's closes do not call it.
- Actual behaviour and effective value: FACT: an entry stays for a trade closed by the dup branch, the emergency exit
  after a failed modify, or any A12 close, until the process restarts.
- Evidence and reasoning: lead: P5-S030. INTERPRETATION: a stale entry is read only by a later place_for_fill for the
  same trade_id; the exit retry re-reads the trade and returns for a closed one (OP L3522-3530), and `_recreate` calls
  `forget` first; a late fill event for a closed trade is A10's (not traced here). No defect is demonstrated, and no
  intent for cleaning the cache on other closes is established.
- Result and classification: UNKNOWN / NOT ESTABLISHED (intent not established; no defect demonstrated by the code).
  FACT; INTERPRETATION. KNOWN DEFECT: not considered (no defect shown).
- Severity or impact: none established.
- Owner: A11.
- Cross-reference: AP-29; GT-05; GT-23; GT-32.
- Depends on: none.
- Rama: no.

##### GT-27 — L1-016 (A03 H-05): whether more than one ACTIVE gtt_state row can exist for an open trade (UNKNOWN / NOT ESTABLISHED, kept)
- Area and flow: STUDY 7.7, 7.8 and 7.12; every A11 path that inserts a gtt_state row, and the status writers.
- Issue category (and categories examined): flow and state; consistency across components (the DDL's rule). Examined
  also: weakness.
- Intended behaviour and source: "at most ONE ACTIVE row per open trade at any time (not one row ever)" (IS-303);
  "M2: at most one ACTIVE per open trade." (SS L2371-2372, IS-324); Rama's recorded answer on the legacy rule: OPEN
  (OIR A03-03, 10-Nov-2026), "the question whether the fresh-placement path can create a second ACTIVE row stays with
  A11" (OIR L777).
- Actual code path: core/schema.sql L1220 (`gtt_id INTEGER PRIMARY KEY`), L1240-1244 (non-unique indexes on trade_id
  and status); inserts CG L210-221, CGM L234-240; status writers CGM L555, L605 (CLEANED), L631 (old status: EXPIRED
  from L533 and L687, TRIGGERED from L621); CANCELLED only in A19's script L345; REJECTED never.
- Actual behaviour and effective value: FACT: nothing in the DDL prevents a second ACTIVE row for a trade. FACT
  (answering OIR A03-03's A11 question statically): the fresh-placement path inserts a new ACTIVE row whenever the
  placer's cache has no entry for the trade (CG L123-124, L136-138, L216-221), whether or not the trade already has an
  ACTIVE row; adoption refuses a trade that has one (CGM L224-231), and `_recreate` retires the old row first (CGM
  L631). Routes to a second ACTIVE row: (1) two concurrent placements that both miss the cache (GT-06); (2) a placement
  for a trade whose ACTIVE row is not cached, after a failed boot hydration (CG L173-177, logged at ERROR) or after
  adoption (GT-23); (3) adoption against a concurrent placement (GT-06). M2 detects the state afterwards (GT-24).
- Evidence and reasoning: lead: L1-016's P5 answer; P5-S031, P5-S078, P5-S081, P5-S090, P5-S095, P5-S097. Each route
  needs an interleaving or a prior failure; whether any occurred is UNKNOWN / NOT ESTABLISHED (P5-S117 (i)); no
  admissible new evidence exists.
- Result and classification: UNKNOWN / NOT ESTABLISHED (kept, as the inherited item). FACT for the static routes. The
  static weaknesses are recorded separately as ISSUE: GT-06, GT-23, GT-24. KNOWN DEFECT: not considered (no defect demonstrated; the runtime fact stays UNKNOWN).
- Severity or impact: none given here (see the separate records).
- Owner: A11 (the flows); A03 (the DDL).
- Cross-reference: L1-016; OIR A03-03; GT-06; GT-23; GT-24; GT-11.
- Depends on: none.
- Rama: Rama answered OPEN on the legacy rule (OIR A03-03); nothing further is raised.

##### GT-28 — L1-032 (A03 U-28) and the A19 boundary: what scripts/t2_cnc_gtt_realtest.py constructs and calls in A11 code (UNKNOWN / NOT ESTABLISHED, kept; mapped only)
- Area and flow: STUDY 7.11 (F25); A19's script at its A11 call sites; never run.
- Issue category (and categories examined): consistency across components (mapping only). Examined also: flow and
  state (the store the placer is given).
- Intended behaviour and source: the script's own framing (that the T2 proof precedes delivery) is HISTORICAL and is
  A19's; its comment at L579-582 says the throwaway store makes the lifecycle "verifiable without ever touching the
  live trading_system.db" (HISTORICAL, A19's).
- Actual code path: scripts/t2_cnc_gtt_realtest.py L568 (`_build_live_adapter`), L570-571 (corrected at check: AU5 check A, GT-28; RESOLUTION 6 (AU5)) Draft wording: «L567 (`_build_live_adapter`), L569-570» (offsets read from
  `gtt_sl_limit_offset_pct` and `sl_limit_offset_pct`, as main.py does), import L583, store L584, constructor L586-591 (`CncGttPlacer( (corrected at check: AU5 check A, GT-28; RESOLUTION 6 (AU5)) Draft wording: «L583-590 (`CncGttPlacer(»adapter, ...,
  delivery_enabled=True, quote_fn=adapter.get_quote, tick_fn=adapter._resolve_tick, store=store)` with `store` from
  `_open_throwaway_store`, L584), L592 (`hydrate_from_store`), L377 and L492 (`place_for_fill`), L345
  (`set_gtt_state_status(..., "CANCELLED", ...)`), L394, L499 (`get_active_gtt_for_trade`), L500, L522
  (`get_active_gtt_states`). The script constructs no CncGttMonitor (git grep `CncGttMonitor(`: main.py and tests only).
- Actual behaviour and effective value: FACT: the placer opens no database itself; it uses the store it is given; the
  script gives it the store returned by its own `_open_throwaway_store` (A19's). Which database that store, or any
  module the script imports, opens at run time is not decided by A11 code.
- Evidence and reasoning: lead: P5-S114, P5-S115, P5-S116; L1-032; OIR T2 entry (A19's, pointer). Whether the script
  was ever run and which database its store opened is UNKNOWN / NOT ESTABLISHED (P5-S117 (m)); no admissible new
  evidence exists.
- Result and classification: UNKNOWN / NOT ESTABLISHED (kept, as the inherited item); the A11 call sites are mapped
  only. FACT (map); HISTORICAL (the script's framing). KNOWN DEFECT: not considered (no defect demonstrated; the runtime fact stays UNKNOWN).
- Severity or impact: none given.
- Owner: A19 (the script); A03 (the store); A11 (the placer's side only).
- Cross-reference: L1-032; STUDY 7.11; GT-11 (the CANCELLED status only this script writes).
- Depends on: none.
- Rama: no (the OIR T2 entry is A19's and stays as it is).

##### GT-29 — L1-039 (A04 RD-08): the order of the broker's trades list, on which the GTT close's exit price rests (UNKNOWN / NOT ESTABLISHED, kept)
- Area and flow: STUDY 7.5 and 7.12; `_resolve_exit_price` and adoption's leg pairing.
- Issue category (and categories examined): flow and state (list-order reliance). Examined also: logic.
- Intended behaviour and source: "Best-effort exit price: broker trades (matching the exit side) -> LTP -> entry
  proxy." (IS-298); adoption: "trigger_values and orders are parallel (index i ↔ leg i)" (CGM L259-260).
- Actual code path: CGM L696 (`for t in reversed(self._adapter.get_trades() or [])`, first match returned); CGM
  L267-269 (triggers and orders paired by index, then sorted by trigger); P5 code reads no order history.
- Actual behaviour and effective value: FACT: the exit price is the first match from the end of the list, which is the
  latest fill only if the list is in ascending time order; the adoption pairing takes the broker's index order as leg
  order.
- Evidence and reasoning: lead: P5-S065, P5-S066, P5-S079; L1-039. The list order and the trigger-to-order
  correspondence are server behaviour: UNKNOWN / NOT ESTABLISHED (P5-S117 (f)); no admissible new evidence exists.
- Result and classification: UNKNOWN / NOT ESTABLISHED (kept). The static weaknesses of the price choice are the
  separate ISSUE GT-14. KNOWN DEFECT: not considered (no defect demonstrated; the runtime fact stays UNKNOWN).
- Severity or impact: none given here.
- Owner: A04 (part RD); A11 (the reading).
- Cross-reference: L1-039; GT-14; GT-23.
- Depends on: none.
- Rama: no.

##### GT-30 — L1-041 (A04 RD-16): holdings rows with a negative total, a non-CNC product or a repeated symbol, as the GTT monitor uses them (UNKNOWN / NOT ESTABLISHED, kept)
- Area and flow: STUDY 7.4 and 7.12; `_gather`'s holdings sum.
- Issue category (and categories examined): logic and calculation (sign, product, repetition). Examined also: flow and
  state.
- Intended behaviour and source: "the held qty (holdings + same-day CNC positions)" (IS-286); no source states
  how a negative, non-CNC or repeated holdings row is treated.
- Actual code path: CGM L453-458 (each holdings row's `qty` added per symbol as given; no product or sign test);
  L459-482 (positions: CNC only, `max(0, qty)`); L504-507 (a triggered GTT with `held != 0` goes to `_reprotect`
  with `held`); L633-636 (that value becomes `qty=held`).
- Actual behaviour and effective value: FACT: every holdings row is summed whatever its product or sign; a repeated
  symbol is summed; a negative total lowers `held`, reaches the fall-through when the GTT is not triggered, and on a
  triggered GTT reaches the re-protect with that negative quantity.
- Evidence and reasoning: lead: P5-S048, P5-S049, P5-S053, P5-S058, P5-S072; L1-041. Whether such rows occur is server
  behaviour: UNKNOWN / NOT ESTABLISHED (P5-S117 (g)); no admissible new evidence exists.
- Result and classification: UNKNOWN / NOT ESTABLISHED (kept). The account-level `held` and its consequences are the
  separate ISSUE GT-10. KNOWN DEFECT: not considered (no defect demonstrated; the runtime fact stays UNKNOWN).
- Severity or impact: none given here.
- Owner: A04 (part RD); A11 (the monitor's use).
- Cross-reference: L1-041; GT-10; GT-18.
- Depends on: none.
- Rama: no.

##### GT-31 — L1-055 (A04 CG-15): the GTT close's exit-price source and estimated charges (UNKNOWN / NOT ESTABLISHED, kept)
- Area and flow: STUDY 7.5 and 7.12; the costs and financials of `_finalize_gtt_exit`.
- Issue category (and categories examined): logic and calculation; consistency across components. Examined also:
  intended against actual.
- Intended behaviour and source: "E4 (2026-07-17): real CNC round-trip costs (was hardcoded 0.0 — no CostCalculator
  was wired here) so this close's pnl_delta is NET like every other row. product is CNC by construction: this path
  only ever handles delivery GTT exits." (CGM L568-571); "E4: pnl is NET now, so gross/charges must be passed
  explicitly" (CGM L589-590).
- Actual code path: CGM L564 (exit price, GT-14), L572-580 (`round_trip_costs_or_zero(..., product="CNC", ...)` with the
  shared calculator, main.py L3120), L591-593 (`net_pnl=pnl`, `gross_pnl=pnl + charges`, `charges=charges`).
- Actual behaviour and effective value: FACT: the charges are the calculator's estimate on the resolved exit price;
  which exit-price source was used is neither stored nor logged; the function name says it yields zero when the
  calculator fails (A04's wrapper, not re-audited).
- Evidence and reasoning: lead: P5-S065, P5-S066, P5-S067, P5-S068; L1-055. Whether each stored charge rests on a fill
  price, the LTP or the entry price is UNKNOWN / NOT ESTABLISHED (P5-S117 (k)); no admissible new evidence exists.
- Result and classification: UNKNOWN / NOT ESTABLISHED (kept). The unlabelled price choice is the separate ISSUE GT-14;
  the "CNC" product and the costs call are MATCH (GT-42). KNOWN DEFECT: not considered (no defect demonstrated; the runtime fact stays UNKNOWN).
- Severity or impact: none given here.
- Owner: A04 (the estimate); A11 (the exit-price resolution and its label); A09, A13 (use in capital and the daily-loss
  limit, pointer).
- Cross-reference: L1-055; GT-14; GT-42.
- Depends on: none.
- Rama: no.

##### GT-32 — Restart and tracking: the cache is rebuilt at boot, but a failed hydration is only logged, and a DELIVERY trade waiting in the memory-only exit-retry queue at a stop, or dropped from it by its TTL, is found by no A11 code (ISSUE, with MATCH parts, latent)
- Area and flow: STUDY 7.8 (A3, H31, P5 side); boot hydration, the start-up order, what a restart loses; shutdown.
- Issue category (and categories examined): flow and state (restart); failure handling; weakness. Examined also:
  intended against actual, consistency across components (A12's start-up checks, pointer).
- Intended behaviour and source: main.py: "rebuild the one-GTT-per-trade hot cache from the durable gtt_state so a
  restart MODIFIES (never duplicates) a surviving GTT. Never blocks startup." (IS-307); the placer: "never raises
  (a hydrate failure must not block startup)" (CG L169-170); the start-up pass "re-verify every overnight GTT against
  the broker ... recreate a vanished one, finalise a GTT-fired exit" (ORC L430-434, IS-305); the exit retry's TTL
  comment: a stale entry is dropped because "G5b (~15-30s recovery SL) + the reconciler duplicate-exit/CHECK defense
  have already protected the position" (OP L444-449); ORC's exclusion comment says G5b's SL is "spurious" for a carried
  CNC holding (IS-304).
- Actual code path: main.py L3027-3039 (placer and hydration), L3880 (first reconcile_once, main thread: adoption
  prepass ORC L833, then the checks with the delivery exclusion), L3952, L3960 (order monitor), L3961
  (`order_reconciler.start()`: ORC L428 overnight check, L435-439 monitor start-up pass, L442 second reconcile_once,
  L446-451 poll thread); L1762 (`order_reconciler.stop()` at shutdown); CG `hydrate_from_store` L166-187; CGM queue
  L94, L531-539; OP `_pending_exit_retry` L650 (memory) (corrected at check: AU5 check A, GT-32; RESOLUTION 6 (AU5)) Draft wording: «OP `_pending_exit_retry` L649 (memory)», `_add_to_exit_retry` L3361-3429, TTL L450 (180.0 s) and drop
  L3510-3520 (WARNING log, return).
- Actual behaviour and effective value: FACT: hydration rebuilds the cache from ACTIVE rows (MATCH part); a read
  failure is logged at ERROR and leaves the cache empty (CG L173-177). The pre-open queue is in memory; the start-up
  pass re-derives it, because a missing GTT with an intact holding is queued again before the open (CGM L531-539;
  MATCH part). The `_adopt_warned` latch is lost, so each unadoptable GTT warns once per process. The exit-retry queue
  is in memory only; a DELIVERY trade in it has no gtt_state row and no exit order rows; after a stop, or after its
  entry is dropped at the TTL with a WARNING log only (OP L3513-3520), no A11 code retries its protection: the monitor
  reads ACTIVE rows only and adoption finds no broker GTT. Nothing at boot re-verifies the cache against the broker. At
  shutdown the monitor has no stop of its own; the reconciler's stop (main.py L1762) ends the poll thread, and a pass
  cut by the process exit leaves what GT-16 and GT-18 describe.
- Evidence and reasoning: lead: P5-S096, P5-S097, P5-S098, P5-M05, P7-S130 (facts re-proved). INTERPRETATION: (1) after a
  failed hydration, a placement for a trade whose ACTIVE row survived inserts a second ACTIVE row (GT-27); (2) the
  DELIVERY trade left by the exit retry is handed, by default, to A12's start-up and poll checks, which ORC's own comment
  says act wrongly on a carried CNC holding, and A12's `_check_cnc_overnight_positions` reads broker positions only
  (ORC L756); whether A12 examines the case is the question of P7-S130, not decided here. The TTL comment's premise (a
  G5b recovery SL) is not a GTT for a CNC position.
- Result and classification: ISSUE, with MATCH parts (hydration; the pre-open queue re-derived by the start-up pass);
  latent. FACT; INTERPRETATION. KNOWN DEFECT considered: (a) holds for hydration (logged failure); (b) fails (the
  consequence needs a later placement for the trade); for the exit-retry case (a) fails (no A11 mechanism tracks a
  queued DELIVERY trade across a stop). Not given.
- Severity or impact: latent (needs a stop or a silent feed while a DELIVERY trade waits in the exit retry, or a failed
  hydration followed by a placement). Not minor: a DELIVERY position can be left without a GTT and outside every A11
  check.
- Owner: A11 (hydration, the exit retry's DELIVERY case on A11's side); A10 (OP, file); A12 (start-up checks, the
  overnight check and G5b, pointer); A01 (the start-up order, call sites).
- Cross-reference: STUDY 7.8; GT-02; GT-08; GT-19; GT-23; GT-26; GT-27.
- Depends on: P7-S130 (OPEN FOR RAMA): the exit-retry part (the memory-only exit-retry queue as it affects a DELIVERY trade); the hydration half (CG L166-187) stands without it. (corrected at resolution: AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1) Draft wording: «- Depends on: P7-S130 (OPEN FOR RAMA): the memory-only exit-retry queue as it affects a DELIVERY trade.»
- Rama: no.

##### GT-51 — The adoption prepass defers on a broker failure with an ERROR log and no alert, and the reconciler discards its result, while the module's Y4 text says a gather failure defers and alerts (ISSUE, with a MATCH part, latent) (added at check: AU5 check C, proposed GT-51; RESOLUTION 4)
- Area and flow: STUDY 7.6 (adoption of orphan GTTs, FIX-183 prepass) and 7.4 (Y4); `adopt_orphan_gtts` at its call
  site in A12's reconcile cycle.
- Issue category (and categories examined): failure handling; alerting (log and alert texts). Examined also: intended
  against actual; consistency across components (the monitor's own gather, CGM L441-445, does alert).
- Intended behaviour and source: "Y4: a broker gather failure DEFERS the cycle + alerts — it never crashes and never
  treats "no data" as "no positions"." (CGM L24-25; IS-287); SYSTEM_MAP's P2 entry: "**Y4** broker-gather
  failure → defer+alert (never crash / never treat no-data as flat)" (docs/SYSTEM_MAP.md L1388; IS-007) (the CGM
  quote spans CGM L24-26: "Y4: a broker" L24, "gather failure DEFERS ..." L25, "as "no positions"." L26); the
  prepass's own text: "Fail-safe: a broker gather failure defers (never crashes, never treats no-data as no-GTTs)"
  (CGM L170-171; IS-288), which names no alert; the reconciler's: "Never raises — a prepass failure must not stop
  the reconcile's own safety checks from running." (ORC L695-696; IS-306). A later legacy finding (HISTORICAL):
  "One blemish: `cnc_gtt_adoption: get_gtts failed: ReadTimeout` **1× (08-Jul), ERROR-swallowed, no alert**
  (IA-P4-05b)" (docs/audit/integrity_audit_2026.md L1302-1303; IS-477; its runtime count is a HISTORICAL account).
- Actual code path: CGM `adopt_orphan_gtts` L173-177 (`get_gtts()` in a try; on any exception an ERROR log
  "cnc_gtt_adoption: get_gtts failed" and the label "adopt_deferred:broker_unavailable"; no `_alert` call); ORC
  `_run_gtt_adoption_prepass` L691-707 (calls `adopt_orphan_gtts()` at L705 and discards the returned labels; its own
  except L706-707 logs ERROR only); call site ORC L833, before the delivery-exclusion build (ORC L866-870) and CHECK1.
- Actual behaviour and effective value: FACT: a failed GTT read in the prepass leaves only an ERROR log; no alert is
  sent and the label is dropped; the reconcile cycle then builds its exclusion and runs CHECK1 without the prepass's
  adoption. FACT: the monitor's own pass alerts on the same kind of failure (CGM L441-445, WARNING "GTT reconcile
  deferred"), but runs only at start-up and on every 60th in-hours poll (ORC L335, L682-687), while the prepass runs on
  every reconcile cycle (ORC L833). Production behaviour of the broker read: UNKNOWN / NOT ESTABLISHED.
- Evidence and reasoning: lead: P5-S078, P5-S079 (adoption), P5-S045 (no try per step), IS-288. INTERPRETATION: the
  prepass exists to adopt a row-less carried GTT "before CHECK1 can mis-close it" (ORC L692-695; CGM L164-167); when
  its GTT read fails but the cycle's later broker reads succeed, CHECK1 runs on that cycle without the adoption and
  the only trace of the skipped prepass is an ERROR log line. The deferral itself (no crash, no action on missing
  data, the cycle continues) is what CGM L170-171 and ORC L695-696 state: a MATCH part. The missing alert differs from
  the module's Y4 text "+ alerts" (CGM L24-25), which governs "a broker gather failure" without excepting the prepass. INTERPRETATION (the scope reading): Y4 is a module-level statement of how "a broker gather failure" is handled (CGM L24-26: "DEFERS the cycle + alerts"); the prepass is in the same module; its own docstring (CGM L170-171) restates the deferral and is silent on the alert; silence in the narrower text does not replace the general one, and no source excepts the prepass; so on its words Y4 governs the prepass. The other reading is named: Y4 was written for the monitor's reconcile only, and then no source states that the prepass alerts. The conflict is therefore not presented as a confirmed intent (corrected at resolution: RESOLUTION 5.2).
  Test tests/unit/test_cnc_gtt_adoption_fix183.py L223-232 (`test_broker_unavailable_defers`) asserts only the label
  (HISTORICAL; not run).
- Result and classification: ISSUE, with a MATCH part (the deferral). FACT; INTERPRETATION; HISTORICAL (the integrity
  audit's account). KNOWN DEFECT not considered: (a) fails (no alert mechanism on this path).
- Severity or impact: latent (needs a failed `get_gtts` read in the prepass, a server answer other than the established
  ones). Not minor: it affects operator awareness of a skipped protection step, namely the adoption that keeps a
  row-less carried trade out of CHECK1 (ORC L692-695).
- Owner: A11 (CGM L173-177); A12 (the prepass call site and the discarded result, ORC L691-707, L833; CHECK1's own
  consequence is A12's, pointer); A14 (alert delivery: none here).
- Cross-reference: GT-47 (MATCH for the prepass's warnings and fail-safe; this record adds the missing alert); GT-40
  (the monitor's own deferral alert); GT-09 (the Y4 texts); GT-23; L1-046 (A04 CS-12, the GTT payload); IS-477.
- Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (a mark in the same sense as GT-23 and GT-47: the adoption
  prepass is AU5's share of P7-S130 under the writer's brief section 4); the result does not turn on it (corrected at resolution: RESOLUTION 5.2, 8.1, 9.1). Draft wording: «P7-S130 (OPEN FOR RAMA), as an audit-of-facts mark ...; the result does not turn on the open question.»
- Rama: no; the Y4 text states the intent on the scope reading above (INTERPRETATION, the other reading named) (corrected at resolution: RESOLUTION 5.2). Draft wording: «no; the Y4 text states the intent.»

### 9.4 MATCH records
STATUS: DONE (records GT-33 to GT-50: 18 MATCH, one of them (GT-33) MATCH with a recorded conflict)

Each row: ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless
marked) | Evidence | Result; categories examined; owner; cross-reference. KNOWN DEFECT: not considered for MATCH rows
(no defect). Depends on: none unless stated in the row.

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; categories examined; owner; cross-reference |
|---|---|---|---|---|---|
| GT-33 | STUDY 7.1, 7.9: the delivery gate at the placer (AP-01; R-19; R-50) | Later (P2, R2 guard split): "GTT ops are NOT gated on delivery_enabled — protection MUST survive disablement. With delivery off there are no new CNC entries (place_order blocks them)" (IS-274); "gates ONLY the CNC **entry** ... protective GTT ops ... are NOT gated — protection survives disablement" (IS-275); SYSTEM_MAP STEP 1.5 (IS-007). Earlier, conflicting (P1): "A REAL CNC order or its OCO-GTT is placed ONLY when delivery_enabled=true AND force_intraday_only=false AND trade_type in {DELIVERY,BOTH}" (IS-272); "zerodha_adapter refuses CNC/GTT when false" (IS-273). Stale: CG L71-72 "dormant tripwire (corrected at check: AU5 check A, GT-33; AU5 check D.3; RESOLUTION 6 (AU5)) Draft wording: «Stale: CG L71-73 "dormant tripwire» until the 4-Aug flip" and L111-112 "any call before the flip is an alarm (delivery_enabled=false today)" (IS-016), against the later flip notes "delivery_enabled=true from the 04-Aug flip" (IS-310) and the earlier contract "delivery OFF ... acted>0 BEFORE the 4-Aug flip = an alarm" (IS-311); CG L9-12 is the "Phase 1 scope" text (corrected at check: AU5 check A, GT-33; AU5 check D.3; RESOLUTION 6 (AU5)) Draft wording: «CG L8-12 is the "Phase 1 scope" text», not a gate (IS-265) | CG L76 stores `delivery_enabled`; git grep finds it in CG only at L64, L76, L112 (no read); ZA L593 refuses only a CNC place_order when it is false; ZA place_gtt and modify_gtt are not gated (ZA L722-725, L773); the GTT route is selected by FEE's intent test alone (FEE L151); no P5 code reads `delivery_enabled`, `force_intraday_only` or `trade_type` as a gate. Committed (FACT about the file): SYS L142 false, L149 BOTH, L155 true; production UNKNOWN / NOT ESTABLISHED | lead: P5-S003, P5-S010, P5-S102; P5 CHECK A's correction of AP-01 | MATCH with a recorded conflict, on the "names the earlier" limb, not the date limb (the P1 texts, SYS L151-154 and CL L2031-2036, and the P2 texts, ZA L722-725, PATHS.md L351 and docs/SYSTEM_MAP.md L1388, carry no different calendar dates, CG L2 and CGM L2 both saying 25-Jun-2026; the P2 texts name the `delivery_enabled` lock they split, so they replace the P1 texts): the later P2 sources, which name the guard split, replace the P1 texts; stale texts named: CG L71-72, (corrected at check: AU5 check A, GT-33; AU5 check G point 7; RESOLUTION 6 (AU5)) Draft wording: «MATCH with a recorded conflict: the later P2 sources, which name the guard split, replace the P1 texts; stale texts named: CG L71-73,» L111-112, SYS L151-154, CL L2031-2036, the effect contract L177. Categories: intended against actual; consistency across components. Owner: A11 (placer); A04 (adapter lock); A02 (keys). Xref: AP-01, AP-30, R-19, R-50, GT-48 |
| GT-34 | STUDY 7.2: the TGT leg's limit offset (AP-02) | "gtt_tgt offset reuses the small intraday sl_limit_offset_pct; gtt_sl offset is the dedicated deep 3% protective floor" (IS-277); "TGT limit = trigger − `sl_limit_offset_pct`" (IS-276); "the offset is supplied explicitly by the caller (gtt_sl_limit_offset_pct for SL, sl_limit_offset_pct for TGT)" (IS-278); "the TGT leg's LIMIT sits a SMALL offset below its trigger" (IS-271) | main.py L3029-3030 pass `gtt_sl_limit_offset_pct` and `sl_limit_offset_pct`; CG L74-75 store them; CG L117-118 use them for the SL and TGT legs. Committed: SYS L204 `sl_limit_offset_pct: 0.005` (its comment names the intraday SL legs, IS-319), L205 `gtt_sl_limit_offset_pct: 0.03`; validators CL L357-363 (>= 0 and < 0.10) and L365-372 (> 0 and < 0.20) | lead: P5-S001, P5-S019 | MATCH: three sources state the reuse. Categories: intended against actual; configuration consistency. Owner: A11 (use); A02 (keys); A01 (wiring). Xref: AP-02, GT-48 |
| GT-35 | STUDY 7.2: the straddle test, long only (AP-04) | "C8: SL must be below LTP, TGT above" (IS-270); "SELL leg (exits a LONG) ... Both OCO legs of a LONG delivery position are SELL" (IS-278); schema "SELL (both OCO legs exit a long)" (core/schema.sql L1223); the three DELIVERY strategies are `direction: "LONG"` (IS-280) | CG L253 requires `sl_trigger < ltp < tgt_trigger` whatever `exit_side`; FEE L152 derives the exit side from the entry side; for a SHORT (BUY exit) the test fails and GT-02's route applies. No committed strategy declares a SHORT DELIVERY trade | lead: P5-S022, P5-S023 | MATCH: every source that describes the route describes it as long; the helper's generic BUY leg is not a route source (A09's helper docstring, IS-278, whose ellipsis passes over PM L236, states "BUY  leg (exits a SHORT): limit = trigger * (1 + offset_pct), round UP" and the helper computes it, PM L250-251; FEE L152 can hand the placer a BUY exit side; no source states that a SHORT DELIVERY trade is expected; the route texts, PM L238, ZA L694 "The two SELL LIMIT legs", ZA L718 "ascending: SL below, TGT above" and core/schema.sql L1223, describe a long one). (corrected at check: AU5 check A, GT-35; AU5 check D.3; RESOLUTION 6 (AU5)) Draft wording: «MATCH: every source found describes a long-only delivery route.» Categories: logic (signs LONG and SHORT); intended against actual. Owner: A11. Xref: AP-04, GT-02, L1-037 |
| GT-36 | STUDY 7.1: construction, wiring and the tick function (L1-088; M2 A04 CL-10 pointer) | "OCO-GTT placer — overnight protection for DELIVERY (CNC) trades ... Inert until a DELIVERY intent flows" (IS-277); the monitor "Wired into the reconciler (startup [4a] + 15-min in-hours cadence [4b])" (IS-322); PATHS.md "Wired into `order_reconciler` (startup [4a] + 15-min in-hours [4b])" (IS-309); L1-088's A09 side: the private tick function hands the helpers a positive tick | main.py L3027-3036 builds the placer with no enclosing condition and passes it to FEE (L3040-3045); `tick_fn=broker_adapter._resolve_tick` (main.py L3034, the CL-10 coupling, A01's and A04's, unchanged); `_safe_tick` keeps a positive result and falls back to `DEFAULT_TICK` 0.05 on a non-positive one or an exception (CG L229-234; PM L27); the monitor is built at main.py L3109-3121 and handed only to ORC (main.py L3136); its callers: ORC L437 (start-up), L687 (first in-hours poll, then every 60th poll, L683-684), L705 (prepass) | lead: P5-S001, P5-S017, P5-S004 to P5-S009 | MATCH: wiring and cadence as stated; the tick contract holds on this route. Categories: flow; consistency across components. Owner: A11; A01 (main.py); A12 (ORC call sites); A04 (CL-10). Xref: L1-088, CL-10, GT-48 |
| GT-37 | STUDY 7.3: FH-08's DELIVERY branch (FEE L146-177) | "a DELIVERY (CNC) trade is protected by ONE broker-side OCO GTT ... Gate is inert when intent != DELIVERY or no GTT placer is wired." (IS-006); "None → the CNC gate is inert" (IS-320); "Raises: ... BrokerError on broker-side failure (SL or TGT)." (IS-281); PATHS.md "`place_deferred_exits` (intent==DELIVERY → GTT, `ExitLegsResult.is_gtt`)" (IS-309) | FEE L151 tests `intent == "DELIVERY" and self._cnc_gtt is not None`; L152 exit side from the entry side; L153-156 `place_for_fill` with symbol, side, qty, SL, target, trade_id, tag (`entry_fill` not passed; the placer fetches its own LTP, CG L120); L157-164 INFO log; L165-177 `ExitLegsResult` with "gtt:<id>" order ids, `sl_order_type="GTT"`, `tgt_placed=True`, `is_gtt=True`, `gtt_id`; no try, so the placer's exceptions reach the callers, which test `is_gtt` at OP L2951 and L3652 | lead: P5-S032 to P5-S035 | MATCH for the branch's own behaviour. The comment's "all call sites" claim: GT-08 and GT-03; the unlisted ValueError: GT-01; the callers' exception handling: GT-02; the unchecked id: GT-04. Categories: flow; failure handling; intended against actual. Owner: A11 (FH-08 DELIVERY branch); A10 (file). Xref: FH-08, GT-07 |
| GT-38 | STUDY 7.2: place or modify, one GTT per trade, tag and product (L1-036 and L1-050, A11 sides) | "One GTT per trade (C3): a later partial fill MODIFIES the existing GTT to the new cumulative qty rather than leaking a second trigger." (IS-268); PATHS.md "ONE GTT/trade" (IS-276); committed `product_map` DELIVERY "CNC" (SYS L157-160) | CG L123-124 reads the cache under the lock; L131-138 calls `modify_gtt(gtt_id=existing, ...)` when an entry exists, else `place_gtt(tag=tag, ...)`; L140-141 writes the cache; neither call passes a product, so ZA's default "CNC" applies (ZA L713, L768), agreeing with SYS L157-160; the tag reaches ZA, which does not use it (A04 OA-24); `gtt_for` (CG L87-89) has no non-test caller | lead: P5-S024, P5-S025, P5-S032 | MATCH. The failure, race and adoption cases are GT-04, GT-06 and GT-23. Categories: logic; consistency across components. Owner: A11; A04 (the adapter's parameters). Xref: L1-036, L1-050, E-110 |
| GT-39 | STUDY 7.8: boot hydration of the hot cache | "rebuild the one-GTT-per-trade hot cache from the durable gtt_state so a restart MODIFIES (never duplicates) a surviving GTT. Never blocks startup." (IS-307); "durable gtt_state is the source of truth; _trade_gtts is a hot cache rebuilt from it on boot (hydrate_from_store)" (IS-267); CG L167-170 docstring "never raises (a hydrate failure must not block startup)" | `hydrate_from_store` (CG L166-187): no store returns 0 (CG L171-172); `get_active_gtt_states()` in a try, an exception logs ERROR and returns 0 (CG L173-177); under the lock (CG L179) each ACTIVE row with a trade_id and a non-None gtt_id is mapped `str(trade_id)` to `str(gtt_id)` (CG L180-185); INFO "cnc_gtt.hydrated" with the count (CG L186). main.py L3039 calls it on the main thread after the placer is built and before FEE is built (main.py L3040) and before `order_monitor.start()` (main.py L3960), so no fill callback can reach the placer before the cache is filled. Two ACTIVE rows for one trade leave the later row read in the cache; that state is the M2 rung's (GT-24) | lead: P5-S004, P5-S097, P5-S098 | MATCH: the cache is rebuilt from the durable rows before any fill path runs, as stated. The read-failure case (start-up continues with an empty cache) is part of GT-32. Categories: restart; flow; consistency across components. Owner: A11; A01 (start-up order). Xref: GT-32, GT-26, GT-23 |
| GT-40 | STUDY 7.4: the order of a reconcile pass, Y4 and alerting (F21, F23) | K6 ladder header (IS-286); "The BROKER GTT is the authority; ``gtt_state`` is the durable local mirror." (IS-018); Y4 "defer + alert, never act on no-data" (IS-287; CGM L122-123 comment); Y1 "drain the pre-open re-placement queue on the FIRST in-hours cycle, BEFORE the broker gather" (CGM L116-118); SYSTEM_MAP P2 entry: Y4 defer+alert, STEP 5 sweep, STEP 6 alerting (IS-007) | `reconcile` (CGM L108-156): the drain runs first when in hours and the queue is not empty (CGM L119-120); then `_gather` (CGM L122); a gather exception logs ERROR, sends WARNING "GTT reconcile deferred" (CGM L441-445) and the pass returns "deferred:broker_unavailable" with no row action (CGM L123-125; test L291-305, IS-313); the ACTIVE rows are read once (CGM L128); the paper announcement returns no action outside PAPER (CGM L393-394); M2 soft-kills each trade with more than one ACTIVE row (CGM L135-142) and those rows skip the ladder (CGM L144-146); each other row goes through `_handle_row` (CGM L147); the sweep runs last (CGM L150). `_alert` returns silently with no notifier and logs ERROR when the send fails (CGM L742-750); severities as the SYSTEM_MAP entry names (WARNING defer, adoption and cap warning; CRITICAL mismatch, re-protect, cap, soft kill) | lead: P5-S043, P5-S044, P5-S046, P5-S061, P5-S087, P5-S088 | MATCH for the pass order, the Y4 exception branch and the alert helper. Empty answers (not an exception) are GT-09; repeats each pass are GT-24; an exception inside the rows or sweep is GT-25. Categories: flow; failure handling; alerting. Owner: A11; A14 (notifier). Xref: GT-09, GT-24, GT-25, GT-19 |
| GT-41 | STUDY 7.4, 7.5, 7.7: the healthy rung, the fired-and-flat rung and the close gate's once-only branch (R-32, A11 side) | "1) GTT fired" and "2) Healthy" in the K6 ladder (IS-286; CGM L503, L509 comments); the close gate "SYSTEM-OWNED, not an external/human close" and only from an open state (IS-019, SS L2424-2428); "already finalised by another observer (or already terminal) — just ensure the gtt_state row is cleaned so it stops being reconciled" (IS-293, CGM L545-549 and L553-554) | Healthy: broker "active" and `held == row_qty` touches `last_verified_at` (SS L2414 setter) and returns "healthy:<symbol>" (CGM L510-512); fired and flat: broker "triggered" and `held == 0` calls `_finalize_gtt_exit(r, reason="GTT_EXIT")` (CGM L504-506). `_finalize_gtt_exit` first calls `mark_trade_closed_gtt` (CGM L552), whose UPDATE carries `WHERE trade_id = ? AND status IN ('OPEN', 'PARTIAL')` (SS L2430-2434, predicate L2433); a 0-row result marks the gtt_state row CLEANED and returns "gtt_exit_dup:<symbol>" with no release, costs or publication (CGM L552-556). Tests: `test_healthy_touches_verified_no_action` (L113), `test_gtt_exit_idempotent_under_double_observe` (L145) | lead: P5-S053, P5-S054, P5-S062, P5-S063 | MATCH: a second observer cannot close or release twice through this path. The commit order after the gate is GT-16; held at account level is GT-10; the exit price is GT-14. Categories: logic; idempotency; guards. Owner: A11; A03 (setter and predicate). Xref: R-32, GT-16, GT-10 |
| GT-42 | STUDY 7.5: costs, release intent and the financials write of a GTT close (R-41, R-33, L1-052 and R-41's A11 sides) | "E4 (2026-07-17): real CNC round-trip costs (was hardcoded 0.0 — no CostCalculator was wired here) so this close's pnl_delta is NET like every other row. product is CNC by construction: this path only ever handles delivery GTT exits." (CGM L568-571); "E4: real costs on GTT closes" (main.py L3120 comment); "E4: pnl is NET now, so gross/charges must be passed explicitly" (CGM L589-590); committed `product_map` DELIVERY "CNC" (SYS L157-160) | Only when `entry_price > 0 and qty > 0` (CGM L567): `round_trip_costs_or_zero(self._cost_calculator, ..., product="CNC", ...)` (CGM L572-580; literal L577) with the calculator main.py hands the monitor (main.py L3120); `release_used(..., intent=PRODUCT_TO_INTENT.get("CNC", "DELIVERY"), costs=charges, trade_id=trade_id)` (CGM L582-588; L584); `record_gtt_close_financials(net_pnl=pnl, gross_pnl=pnl + charges, charges=charges)` (CGM L591-593), whose UPDATE carries `WHERE trade_id = ? AND status = 'CLOSED' AND exit_reason LIKE 'GTT%'` (SS L2459-2465, predicate L2464); the close gate wrote `exit_reason="GTT_EXIT"` just before (CGM L506, L552), so the predicate admits this row | lead: P5-S067, P5-S068 | MATCH: costs carry the delivery product, the release carries the DELIVERY intent and the financials carry net, gross and charges consistently. The run only inside the release's try, the order of writes and the "Capital released." text are GT-16; the exit price is GT-14; quantities are GT-15; `round_trip_costs_or_zero` itself is not re-audited (AU4's and A04's). Categories: logic; consistency across components; financial bookkeeping. Owner: A11; A04 (calculator); A03 (setter). Xref: R-41, R-33, L1-052, GT-16 |
| GT-43 | STUDY 7.6: the orphan sweep and the 50-cap guard (FIX-182) | "Forensic-log-then-delete a LEAKED system GTT (still ACTIVE at the broker but its gtt_state row is non-ACTIVE / the trade is closed); never touch a human/external GTT (no gtt_state row — FIX-182 discipline) nor a still-ACTIVE system GTT (the per-row ladder owns it). WARNING as the active-GTT count nears the 50 broker cap." (IS-290); SYSTEM_MAP P2 entry STEP 5 (IS-007); "50-cap guard (Step 5): Kite allows ~50 active GTTs per account." (CGM L49) | `_orphan_sweep_and_cap` (CGM L314-358): `active_broker` keeps only broker GTTs whose status is "active" (CGM L324-327); with 45 or more it alerts WARNING below 50 and CRITICAL at 50 or more (CGM L329-334; constants `_GTT_CAP_MAX = 50` L50, `_GTT_CAP_WARN = 45` L51); a GTT whose id is among the pass's ACTIVE row ids is skipped (CGM L337-338); a GTT with no gtt_state row is logged "unknown_gtt_left_alone" and never deleted (CGM L339-346); a GTT with a row is forensic-logged first, then a WARNING "Orphan GTT cleaned" alert, then `_safe_delete_gtt` (CGM L347-357; delete exception logged, CGM L714-718). Tests: `test_orphan_leaked_system_gtt_forensic_then_deleted` (L237), `test_unknown_human_gtt_left_alone` (L250), `test_50_cap_warning` (L264) | lead: P5-S083, P5-S085 | MATCH for the stated rules (unknown left alone, forensic before delete, cap thresholds). Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (the sweep's unknown-GTT branch, CGM L339-346, is one of the facts P7-S130 names: a GTT placed without its gtt_state row is logged by the orphan sweep); the result does not turn on it. (corrected at resolution: AU5 check A, GT-43; AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1) Draft wording: «Depends on: P7-S130 (OPEN FOR RAMA): the sweep's unknown-GTT branch (CGM L339-346) is one of the facts P7-S130 names (a GTT placed without its gtt_state row is logged by the orphan sweep).» The pre-ladder row set and the missing row-status test are GT-06; the repetition each pass is GT-24. Categories: logic; guards; alerting. Owner: A11; A04 (`delete_gtt`). Xref: GT-06, GT-24, GT-13 |
| GT-44 | STUDY 7.7, 7.8: gtt_state inserts, reads and the status CHECK (R-31, R-27 A11 sides) | Schema header: "at most ONE ACTIVE row per open trade at any time (not one row ever)" and the status lifecycle (IS-303); "Insert a new gtt_state row (ACTIVE by default; last_verified_at = created_at, since a fresh place is confirmed at the broker)." (IS-301); "M2: at most one ACTIVE per open trade." (IS-324); "All ACTIVE gtt_state rows. Hydrates the placer's hot cache on boot; also read by the Phase-2 reconcile + the 50-cap guard." (SS L2380-2381) | Inserts: CG L210-215 (modify with no ACTIVE row to update) and CG L217-221 (fresh place), CGM L234-240 (adoption); all through `insert_gtt_state` (SS L2314-2343), a plain INSERT with `needs_review` 0 and `last_verified_at = created_at` (SS L2338-2342). Reads: `get_active_gtt_states` (SS L2379-2382) at CG L174, CGM L128 and ORC L866; `get_gtt_state_by_id` (any status, SS L2384-2392) at CGM L190, L339; `get_active_gtt_for_trade` (newest ACTIVE row, SS L2370-2377) at CGM L224, L683. CHECK admits ACTIVE, TRIGGERED, CANCELLED, EXPIRED, REJECTED, CLEANED (core/schema.sql L1229-1231) | lead: P5-S090, P5-S094, P5-S096 | MATCH: every A11 insert and read uses the store's named methods with the statuses the CHECK admits. The unwritten CANCELLED and REJECTED and the unnamed broker statuses are GT-11; a duplicate gtt_id on insert and the persist failure are GT-04; adoption binding by symbol is GT-23; updates by id with no from-state test are GT-05 and GT-22. Categories: persistence; consistency across components. Owner: A11; A03 (schema and setters). Xref: R-31, R-27, GT-11, GT-04 |
| GT-45 | STUDY 7.5: the `get_trades` caller in A11 code (R-37, A11 side) | "Best-effort exit price: broker trades (matching the exit side) -> LTP -> entry proxy. Mirrors the reconciler's CHECK1 resolution." (IS-298); A04 RD-29's owner text names A11 as a caller of the day's fills translation | A git grep of `get_trades` over CG and CGM finds one call, CGM L696 (L372 is a docstring); `_resolve_exit_price` walks `reversed(self._adapter.get_trades() or [])` and returns the first `average_price` whose row has the symbol, `transaction_type == exit_side`, a positive quantity and a positive average price (CGM L696-701); an exception there is swallowed and the quote step follows (CGM L702-703) | lead: P5-S065 | MATCH for the call and its use of A04's translated fields (`tradingsymbol`, `transaction_type`, `quantity`, `average_price`). What the match ignores (order id, quantity, time) is GT-14; the quote step's 0.0 handling is GT-49; whether the CHECK1 "mirror" claim holds is not compared (section 12). Categories: consistency across components; contract use. Owner: A11; A04 (RD-29). Xref: R-37, GT-14, GT-29 |
| GT-46 | STUDY 7.2: the calls to `calc_gtt_limit_price` (R-49, A11 side; FH-36 cited only) | "the offset is supplied explicitly by the caller (gtt_sl_limit_offset_pct for SL, sl_limit_offset_pct for TGT)", the SELL formula, "Raises ValueError" (IS-278, PM L229-241); "C8: SL must be below LTP, TGT above" on tick-rounded triggers (IS-270) | CG L114 resolves the tick (GT-36); CG L115-116 round both triggers to the tick (`mode="nearest"`); CG L117-118 call `calc_gtt_limit_price(exit_side, <rounded trigger>, <configured offset>, tick)` for the SL and TGT legs (offsets as GT-34); the limits are therefore computed from the rounded triggers, as A09 PD-19's contract expects. Cited only (D-49, D-52 D1; not in the slice): FH-36 `calc_tgt_price` at OP L2872-2879 and L3565, an exit-path call outside P5 | lead: P5-S018, P5-S019, P5-S111 | MATCH for the calls (arguments, order and offsets). The unchecked results (no positivity or limit-against-trigger test) and the ValueError the FEE comment does not list are GT-01. Categories: logic; contract use; precision. Owner: A11; A09 (PD-19). Xref: R-49, GT-01, GT-34, FH-36 |
| GT-47 | STUDY 7.6: the adoption prepass's warnings, fail-safe and "never deletes" rule (FIX-183) | "Adoption ONLY ever INSERTs a gtt_state row or WARNs — it NEVER deletes a live GTT and never touches an intraday position. Fail-safe: a broker gather failure defers (never crashes, never treats no-data as no-GTTs)." (IS-288); FIX-183 adoption outcomes and "warn once per gtt_id" (IS-308); "WARN about an unadoptable orphan GTT ONCE per gtt_id per process (the prepass runs every cycle — this prevents alert spam ...)" (CGM L305-307) | `adopt_orphan_gtts` (CGM L159-253): `get_gtts()` in a try; an exception logs ERROR and returns "adopt_deferred:broker_unavailable" (CGM L173-177); only dict GTTs with status "active", an id and no gtt_state row of any status are considered (CGM L182-191); an unreadable GTT, no open delivery trade, more than one candidate and a trade already holding an ACTIVE row each return a label through `_warn_adopt_once` and create nothing (CGM L194-199, L207-230); `_warn_adopt_once` alerts WARNING (source "cnc_gtt_adoption") only the first time a gtt_id is seen in the process (CGM L304-311; set L100); a successful insert discards the id from the warned set (CGM L246); no delete call exists in the method. A `None` answer from `get_gtts` becomes `[]` (CGM L174) and adopts nothing, which is the safe direction | lead: P5-S078, P5-S080, P5-S082 | MATCH for the warnings, the defer branch and the absence of deletes. Depends on: P7-S130 (OPEN FOR RAMA): audit of facts the item names (the adoption prepass, CGM L159-253, is the mechanism P7-S130's facts name for a GTT placed without its gtt_state row); the result does not turn on it. (corrected at resolution: AU5 check A, GT-47; AU5 check G point 2; AU5 check F.6; RESOLUTION 8.1, 9.1) Draft wording: «Depends on: P7-S130 (OPEN FOR RAMA): the adoption prepass (CGM L159-253) is the mechanism P7-S130's facts name for a GTT placed without its gtt_state row.» The symbol-only binding and the missing cache entry are GT-23. Categories: failure handling; alerting; guards. Owner: A11; A12 (prepass call site, ORC L705). Xref: GT-23, GT-43 |
| GT-48 | STUDY 7.9: configuration keys read by P5 code and fixed values (Q8; H29) | The two offsets and their bounds: CL L346-350 comments ("DEEP protective limit offset for a CNC OCO-GTT SL leg (separate from the 0.5% intraday offset)") and validators L357-372 (IS-318); SYS L204-205 comments (IS-319); "gtt_tgt offset reuses the small intraday sl_limit_offset_pct" (IS-277); the monitor "Wired into the reconciler (startup [4a] + 15-min in-hours cadence [4b])" (IS-322); the gate texts of GT-33 | Keys at their readers: `system.capital.gtt_sl_limit_offset_pct` (CL L350 default 0.03; validator 0 < v < 0.20, CL L365-372; SYS L205 0.03) read at main.py L3029 into CG L74, used CG L117, also read by the T2 script L570; `system.capital.sl_limit_offset_pct` (CL L346 default 0.005; validator 0 <= v < 0.10, CL L357-363; SYS L204 0.005) read at main.py L3021 (intraday limit protocol) and L3030 into CG L75, used CG L118, script L571; `system.delivery_enabled` (CL L2037 default False; SYS L155 true) read at main.py L3031 into CG L76 and never read there (GT-33), and by ZA (L420, gate L593); `system.force_intraday_only` (CL L2030 default True; SYS L142 false) and `system.trade_type` (CL L2044 default "INTRADAY"; SYS L149 BOTH) are not read by P5 code; `order_reconciler.poll_interval_sec` (SYS L469 15; ORC L663) with `_cnc_monitor_every = 60` (ORC L335) gives the in-hours pass about every 15 minutes (INTERPRETATION, P5-S008; the exact spacing depends on each cycle's run time). Fixed in code: `_MIN_TRIGGER_DISTANCE_PCT = 0.0025` (CG L33); `_GTT_CAP_MAX = 50`, `_GTT_CAP_WARN = 45` (CGM L50-51); `DEFAULT_TICK = 0.05` (PM L27); product "CNC" (ZA L713, L768 defaults; CGM L577, L584); the monitor's in-hours default `lambda: True` (CGM L91), replaced by main.py's market-hours predicate (main.py L3107-3108, passed L3119). No other configuration read in CG or CGM (P5-S103). Production values: UNKNOWN / NOT ESTABLISHED | lead: P5-S008, P5-S010, P5-S102, P5-S103, P5-S104 | MATCH: each key reaches the use its sources state, with defaults and bounds as written; the committed values are FACT about the files only. The gate conflict for `delivery_enabled`, `force_intraday_only` and `trade_type` is recorded in GT-33. Pointer (other topics' readers of the three delivery switches, cited, not audited here): `delivery_enabled` at main.py L2406 (adapter), L2695-2698 (bucket split, A09's), L3190-3211 (boot summary and delivery-lock log, A01's) and L3458-3464 (the config auditor's A5 BLOCK, exit 3; core/config_auditor.py L271-296, A01's and A02's); `force_intraday_only` and `trade_type` at main.py L2697-2701 and L3161-3179 (handed to the signal processor and the boot "will trade" summary) and in the strategy and signal gates (signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149; A07's); core/config_auditor.py L192-201 (the A1 contradiction rule for `force_intraday_only` with `trade_type` DELIVERY) and L300-313 (the silenced-strategy rule). No result changes: at the committed values none of these readers blocks a DELIVERY trade (P5-M01's check, INTERPRETATION) (added at check: AU5 check C, C-M1; RESOLUTION 6 (AU5), 12 item 2). Categories: configuration consistency; intended against actual. Owner: A11 (use); A02 (keys and validators); A01 (wiring); A12 (cadence). Xref: GT-33, GT-34, GT-36, R-19, R-50 |
| GT-49 | STUDY 7.2, 7.5: a 0.0 or missing LTP on the GTT route (L1-040, added side, disposition in AU3) | "Fresh LTP — MANDATORY for a GTT (Kite needs last_price)." (CG L237); "Raises BrokerError on a missing LTP or a C8 distance/straddle violation." (IS-266); "Best-effort exit price: broker trades (matching the exit side) -> LTP -> entry proxy." (IS-298) | Placer: `_fresh_ltp` takes the quote's `last_price` only when it is truthy and `float(ltp) > 0` (CG L243-244); a quote exception logs WARNING (CG L245-246); otherwise it raises `BrokerError("... no LTP ... last_price is mandatory")` (CG L247-248), so a 0.0 or missing LTP never reaches the straddle test or the broker. Monitor: `_resolve_exit_price`'s quote step returns the LTP only when truthy and positive (CGM L708-709), else falls to the entry price (CGM L712) | lead: P5-S021, P5-S065 | MATCH: on both A11 GTT paths a zero or missing LTP is treated as no price, as stated. Where the BrokerError then goes is GT-02; the entry-price fallback's effect on P&L is part of GT-14. Categories: invalid values; failure handling. Owner: A11 (this side); the L1-040 item's disposition is AU3's. Xref: L1-040, GT-02, GT-14 |
| GT-50 | STUDY 7.10: threads, locks and blocking calls of P5 code (H30, H32) | The hot cache "rebuilt from it on boot" behind its own lock (IS-267; CG L84-85); the pre-open queue "keyed by trade_id" (CGM L92-94); the warn-once sets "once per gtt_id per process" (CGM L95-104); the start-up pass and poll thread (IS-305) | CG `_lock` (CG L85) is taken only around the cache: L88-89, L95-96, L123-124, L140-141, L179-185; CGM `_lock` (CGM L105) only around the pre-open queue (CGM L669-673, L678-680); no P5 lock is held across a broker call, a store write or an alert (CG L120-149; CGM L119-156). `_adopt_warned` and `_paper_carry_warned` are used without a lock (CGM L246, L308-309, L405-407), but only from the monitor's own calls, which run on one thread at a time: the start-up pass and the start-up `reconcile_once` on the main thread (ORC L435-442) end before the poll thread "order_reconciler_poll" starts (ORC L446-451). In Live each GTT broker call of P5 code waits on the adapter's rate limiter (ZA L739 `place_gtt`, L787 `modify_gtt`; other reads at the ZA lines P5-S107 lists); every alert is sent on the calling thread (CGM L746-748); `_now` is IST ISO (CGM L752-753) | lead: P5-S031, P5-S105, P5-S106, P5-S107 | MATCH for the lock scopes and thread placement as the sources state them. The absence of any lock shared by the fill path, the exit retry and the monitor (and the races that follow) is GT-06; how long the blocking calls hold a thread is UNKNOWN / NOT ESTABLISHED (P5-S117 (l); section 7). Categories: concurrency; flow. Owner: A11; A12 (threads); A04 (rate limiter); A14 (notifier). Xref: GT-06, GT-25, GT-32 |

### 9.5 Handoffs to other topics
STATUS: DONE (14-Dec-2026 IST)

Each row names what A11 hands to, or cites from, another topic or part. Nothing in another topic's record is changed,
reclassified, answered or closed; another part's disposition stays with that part.

| Topic or part | Their ID(s), where any | What A11 hands or cites (AU5 records) |
|---|---|---|
| A01 (main.py wiring and start-up order) | A01 C36d (through A04 CL-10 and A09 PD-29) | Placer, FEE and monitor construction (main.py L3027-3045, L3109-3136); hydration before FEE and before `order_monitor.start()` (main.py L3039, L3960); the live feed and order monitor started before `order_reconciler.start()` (main.py L3947, L3960-3961), so the start-up pass can overlap the fill path; OrderPlacer built without `default_order_protocol` (main.py L3061). GT-36, GT-39, GT-06, GT-32, GT-03 |
| A02 (configuration keys) | A02 K-42 (R-19); K-40, K-41 through A09 XC-10 (R-50) | The keys of Q8 at their readers, defaults, validators and committed values; the stale P1 gate texts (CL L2031-2036, SYS L151-154) against the P2 guard split. GT-48, GT-33, GT-34 |
| A03 (schema and store methods) | A03 H-05, Q-06, Q-07, Q-08, Q-09, U-28, H-47, Q-33, Q-34, Q-35 | A11 sides only: H-05 stays UNKNOWN (GT-27, with the static ISSUEs GT-06, GT-23, GT-24); Q-06 commit order (GT-16); Q-07 recreate (GT-18); Q-08 latch never cleared (GT-20); Q-09 GTT part (GT-22, GT-05); U-28 stays UNKNOWN (GT-28); H-47 six statuses, four written (GT-44, GT-11); Q-33 inserts and reads (GT-44); Q-34 close gate (GT-41); Q-35 financials (GT-42, GT-16). The plain INSERT on a duplicate gtt_id (SS L2314-2343) is cited in GT-04 |
| A04 (broker adapter) | A04 OA-17, OA-24, OA-25, RD-05, RD-08, RD-12, RD-16, RD-22, RD-29, CS-12, PR-01, PR-13, CG-06, CG-15, CG-23, CL-10 | A11 callers' handling: OA-17 (GT-04, GT-09); OA-24 tag unused (GT-38, GT-04, GT-23, GT-43); OA-25 no validation in GTT actions (GT-46, GT-35, GT-01); RD-05 empty answers (GT-09, disposition in AU4); RD-08 list order stays UNKNOWN (GT-29, GT-14); RD-12 0.0 quote (GT-49, disposition in AU3); RD-16 stays UNKNOWN (GT-30, GT-10); RD-22 holdings in `held` (GT-10); RD-29 `get_trades` caller (GT-45, GT-14); CS-12 untranslated GTT payload (GT-12, GT-25, GT-23); PR-01 literal "CNC" (GT-38, GT-42); PR-13 position rule (GT-10); CG-06 and CG-23 the GTT close's "CNC" (GT-42, GT-14); CG-15 stays UNKNOWN (GT-31, GT-14); CL-10 private tick function (GT-36). The rate limiter at ZA L739 and L787 is cited in GT-50; the broker's GTT statuses and refusal texts in GT-11, GT-02 |
| A06 or A10 (DUPLICATE_SYMBOL) | none | The guarantee that adoption's symbol match relies on (CGM L286-287) is cited, not verified. GT-23; section 12 |
| A09 (price helpers, capital) | A09 PD-05, PD-19, PD-29, FL-09, XC-10 | PD-05 unchecked helper result on the GTT legs (GT-01, GT-02; AU2 records its side); PD-19 `calc_gtt_limit_price` calls (GT-46, GT-01); PD-29 positive tick on this route (GT-36); FL-09 `release_used` once per trade through the close gate only (GT-15, GT-16, GT-41; AU4 records its side); XC-10 delivery switches (GT-33) |
| A10 (OP, FEE, OM files) | FH-08 non-DELIVERY branches (AU1's); FH-37 | The callers' handling of the placer's exceptions (GT-02); `_place_co_tgt_exit` with no `is_gtt` test and the LIMIT_TRIPLE default (GT-03); the exit retry's TGT-only route and its memory-only queue and TTL (GT-08, GT-32); FH-34 `_finalize_cnc_gtt` inside A10's file (GT-07); OM L284's `exits_verified` UPDATE (GT-07); FH-37 `rehydrate_fill_map` cited only (GT-03); a late fill event for a closed trade (GT-26, not traced) |
| A12 (order reconciler) | none (call sites and checks cited) | Monitor call sites ORC L437, L687, L705 and cadence ORC L335, L663, L683-684 (GT-36, GT-48); the delivery exclusion and "spurious" SL comment ORC L860-870 and the G5b and CHECK9 consequences (GT-04, GT-08, GT-18); CHECK1's classification of a closed carried trade and the "mirrors CHECK1" exit-price claim (GT-13, GT-45; not compared); `_check_cnc_overnight_positions` at start-up (ORC L428, cited in GT-32); added: A12's in-flight entry recovery flags `needs_tgt_retry` and relies on G5b for the SL (ORC L4453-4463), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach the TGT-only route (orders/tgt_retry_manager.py L313) (GT-08; pointer, no owner assigned); the adoption prepass's result is discarded and its deferral is an ERROR log only (ORC L691-707, L833; CGM L173-177) (GT-51) (added at check: AU5 check F.1, A12; RESOLUTION 4, 6 (AU5)) |
| A13 (kill switch) | none | The hard kill reached through the fill path's emergency exit (GT-02); the M2 soft kill, call and consequence (CGM L723; GT-24, GT-40) |
| A14 (alerts) | none | Alert delivery on the calling thread and a silent return with no notifier (CGM L742-750; GT-40, GT-50); alert wording in GT-13, GT-16, GT-21, GT-24 |
| A15 (daily trade review) | none | The report's reading of `exits_verified` (reports/daily_trade_review.py L489, L550), cited in GT-07 |
| A19 (T2 script) | OIR T2 entry (A19's) | What scripts/t2_cnc_gtt_realtest.py constructs and calls in A11 code (GT-28); its CANCELLED write at script L345 (GT-11, GT-27) |
| AU1 | FH-08 non-DELIVERY branches; R-49 | AU1 records FH-08's other branches and its side of R-49 (A09 PD-19); AU5's side is GT-46 |
| AU2 | P2-M02; L1-084; R-49 | P2-M02's side of the TGT-only retry (GT-08); AU2's sides of A09 PD-05 and PD-19 (AU5: GT-01, GT-02, GT-46) |
| AU3 | L1-025; L1-040 (disposition in AU3) | AU3 records its part of A03 Q-09 (AU5: GT-22, GT-05); AU5's added side of A04 RD-12 is GT-49 |
| AU4 | L1-052, L1-089, R-41; R-10 (disposition in AU4) | AU4 records the exit-fill sides; AU5's GTT sides: GT-42, GT-14 (L1-052, R-41), GT-15, GT-16, GT-41 (L1-089), GT-09 (R-10) |
| AU6 | L1-025 | AU6 records its part of A03 Q-09 (AU5: GT-22) |
| AU7 (P7 consolidation) | P7-S129, P7-S130 (OPEN FOR RAMA) | Races and interleavings on the GTT route are handed for consolidation (GT-06, GT-32, GT-23, GT-05 (a stale leg update against a recreate), GT-22 (status setters without a from-state predicate, runtime UNKNOWN) and GT-27 (L1-016, more than one ACTIVE row)) (corrected at check: AU5 check F.1, AU7; RESOLUTION 6 (AU5)) Draft wording: «(GT-06, GT-32, GT-23)»; the records that depend on the two open questions are listed in section 10 |

### 9.6 Totals
STATUS: DONE (14-Dec-2026 IST)

Records by result (51 records, GT-01 to GT-51; no ID reused or renumbered; counted by tools/counts.py over the assembled section 9) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «50 records, GT-01 to GT-50»):
| Result | Count | Records |
|---|---|---|
| ISSUE | 27 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «26») | GT-01 to GT-25, GT-32, GT-51 (added at check: AU5 check C, proposed GT-51; RESOLUTION 4) |
| of which "with MATCH parts" (or with a MATCH part) | 16 (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «15») | GT-02, GT-04, GT-07, GT-09, GT-10, GT-12, GT-14, GT-15, GT-16, GT-19, GT-20, GT-21, GT-23, GT-25, GT-32, GT-51 |
| of which with the runtime part UNKNOWN / NOT ESTABLISHED | 2 | GT-06, GT-22 |
| UNKNOWN / NOT ESTABLISHED | 6 | GT-26 (new: intent not established, no defect shown); GT-27, GT-28, GT-29, GT-30, GT-31 (inherited items kept UNKNOWN) |
| MATCH | 18 | GT-33 to GT-50 |
| of which "MATCH with a recorded conflict" | 1 | GT-33 |
| NOT ESTABLISHED as a separate result | 0 | none |

KNOWN DEFECT:
- Given: 0 (none).
- Contested (two tenable readings stated, none given): 2: GT-13 ((d) contested), GT-18 ((d) contested); the AU5 check's F.2 change (contested 1, considered and not given 20) is not upheld, GT-18 stays contested (corrected at resolution: RESOLUTION 3.3, 13; recomputed at assembly; draft wording unchanged).
- Considered and not given (conditions stated in each record): 19: GT-01, GT-02, GT-03, GT-04, GT-05, GT-06, GT-07,
  GT-09, GT-10, GT-11, GT-14, GT-15, GT-16, GT-19, GT-21, GT-22, GT-23, GT-25, GT-32.
- Not considered, "(a) fails (no mechanism)": 6: GT-08, GT-12, GT-17, GT-20, GT-24, GT-51 (added at check: AU5 check C, proposed GT-51; RESOLUTION 4) (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «5: GT-08, GT-12, GT-17, GT-20, GT-24»).
- Not considered (no defect demonstrated; UNKNOWN): 6: GT-26 to GT-31. MATCH rows: not considered (no defect).
- Prior topics' KNOWN DEFECTs met in the slice: none.

Severity words used (each with its basis in the record): "latent" in 17 records (GT-01, GT-03, GT-04, GT-05, GT-08 (for the exit-retry reach only), GT-09, GT-10, GT-11, GT-12, GT-13, GT-14, GT-15, GT-19, GT-23 (basis narrowed), GT-24, GT-32, GT-51); "not minor" (as a statement that "minor" does not apply, with the basis) in all 27 ISSUE records (GT-01 to GT-25, GT-32, GT-51; some "if reached") (corrected at resolution: RESOLUTION 13; recomputed at assembly; draft wording: «"latent" in 16 records (GT-01, GT-03, GT-04, GT-05, GT-08, GT-09, GT-10, GT-11, GT-12, GT-13, GT-14, GT-15, GT-19, GT-23, GT-24, GT-32); "not minor" ... in all 26 ISSUE records (GT-01 to GT-25, GT-32; some "if reached")»);
"minor": never used. UNKNOWN records: "none given". MATCH rows: no severity.

Slice lines dispositioned per kind (inputs/allocation/AU5_ALLOCATION.txt; each against the slice count):
| Kind | Slice count | Dispositioned | Where |
|---|---|---|---|
| A Points for the AUDIT | 30 | 30 (A-138 to A-167) | 2.1 |
| B Inherited items and records | 30 (L1 20; M1 9; M2 1) | 30 | 2.3 |
| C Open Issues Register entries | 0 | 0 | 2.2 (none allocated; OIR A03-03 and the T2 entry cited as context only) |
| D Consolidated UNKNOWN items | 0 | 0 | 2.2 (none allocated; the part-level H34 list P5-S117 (a) to (m) is in 2.2) |
| E Functions and methods | 32 | 32 (E-109 to E-140) | 2.4 |
| F FH rows | 2 | 2 (FH-08 DELIVERY branch in four parts; FH-34) | 2.5 |
| G Areas, flows and statements | 15 | 15 (STUDY 7.1 to 7.14; the statement range P5-S001 to P5-S123 and P5-M01 to P5-M05, 128 statements, read in full) | 2.6 |
| H STUDY section 19 | 2 | 2 (P7-S129, P7-S130, P7-S132 preserved OPEN; P4-S191, P4-S193, P5-S121 carried unchanged) | 2.6 (c) |
| Total | 111 | 111 | |

Added sides (manifest "also: AU5"; disposition in the primary part): 2: L1-040 (A04 RD-12; disposition in AU3; GT-49)
and R-10 (A04 RD-05; disposition in AU4; GT-09).

E-IDs with an outcome: 32 of 32 (2.4). FH rows and branches with an outcome: FH-08's DELIVERY branch, four parts
(GT-37, GT-35, GT-02, GT-04, GT-08, GT-03); FH-08's non-DELIVERY branches are AU1's; FH-34 (GT-07); FH-36 and FH-37
cited only (D-49, D-52 D1) by GT-46 and GT-03.

Records depending on OPEN FOR RAMA items: 10 (P7-S129 1: GT-03; P7-S130 9: GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47, GT-51; P7-S132 0). Under rule 8.1 the exit-retry parts of GT-02, GT-08 and GT-32 turn on P7-S130, and GT-04, GT-06, GT-23, GT-43, GT-47 and GT-51 audit facts it names, their results not turning on it; GT-03's kind is a POINT FOR CLAUDE (its field); AUDIT section 12 lists the two kinds (corrected at resolution: RESOLUTION 4, 8.1, 9.1, 13; recomputed at assembly; draft wording: «9 (section 10)»).

### 9.7 Could not establish
STATUS: DONE (14-Dec-2026 IST)

Static reading at 970aabf cannot decide the following; each stays UNKNOWN / NOT ESTABLISHED. Both legacy machines are
terminated, so no statement here says that a path did or did not run in production.

1. Production values of every key and gate of GT-48 and GT-33 (`delivery_enabled`, `force_intraday_only`,
   `trade_type`, the two offsets, the reconciler's poll interval), and whether any DELIVERY trade reached the GTT route
   (P5-S117 (a)). Why: only committed files survive; they are FACT about the files only.
2. The broker's answers that several KNOWN DEFECT (c) conditions rest on: empty or `None` lists while GTTs, holdings
   or positions existed (GT-09; (b)); the answer to a 0.0 leg, a non-positive quantity or a dict without
   "trigger_id" (GT-01, GT-04; (c)); the rejection texts and codes for `place_gtt` and `modify_gtt` beyond code 16418
   and the two texts OP L3344-3357 tests (GT-02; (d)); a raise after the broker had accepted a GTT (GT-04, GT-23,
   GT-43; (e)); the order of the trades list and the correspondence of trigger values to orders (GT-14, GT-29, GT-23;
   (f)); the same shares in holdings and positions and negative totals (GT-10, GT-30; (g)); GTT statuses other than
   "active" and "triggered" (GT-11; (h)). Why: server behaviour; no broker documentation or capture is an admissible
   input of this audit, and no endpoint may be contacted.
3. Whether the interleavings that GT-06, GT-22, GT-05 and GT-27 describe occurred (two ACTIVE rows for one trade, an
   overwritten status, a stale leg update, a sweep deleting a just-recreated GTT) (P5-S117 (i)). Why: timing and
   thread scheduling; no runtime log or database of the legacy system is an input.
4. Whether a stop fell inside a GTT finalisation or recreate, and whether CLOSED "GTT_EXIT" trades exist without
   financials or a release (GT-16, GT-18; (j)). Why: needs the production database.
5. Which exit-price source each GTT close used (trades list, LTP or entry price) and whether the charges were
   estimated on an estimated price (GT-14, GT-31; (k)). Why: the source is neither stored nor logged (CGM L564,
   L607-609).
6. How long broker calls, store writes and alert sends held the fill path, the exit retry and the poll thread
   (GT-50; (l)). Why: runtime durations; the rate limiter's waits and the notifier's timeout are configuration and
   network dependent.
7. Whether scripts/t2_cnc_gtt_realtest.py was run and which database its store opened (GT-28; (m)). Why: A19's
   script; the OIR T2 entry is A19's; a run leaves no artefact in the clone.
8. Whether an operator ever cleared `needs_review` by a direct database edit (GT-20). Why: no code path does it; a
   manual edit leaves no trace in the code.
9. Whether a DELIVERY trade was ever waiting in the memory-only exit-retry queue at a stop, or was dropped by its TTL
   (GT-32; P7-S130's first case). Why: memory-only state; no runtime evidence.
10. Whether alerts were delivered (Telegram enabled, network reachable) when the monitor sent them (GT-40, GT-16,
    GT-21, GT-24). Why: runtime configuration and network; the notifier returns silently when disabled.
11. The intent for the placer's cache after a close by a route other than the monitor's GTT exit (GT-26). Why: no
    intent source found states it, and the code demonstrates no defect.
12. Whether the adoption prepass's GTT read failed, and how often (GT-51); the legacy count "1× (08-Jul)" (IS-477) is a HISTORICAL account (added at check: AU5 check F.3, checker addition 12; RESOLUTION 4).
13. Whether a DELIVERY entry was ever recovered in flight by A12 and then reached the TGT-only route (GT-08's recovery reach); runtime, and A12's recovery code is a pointer (added at check: AU5 check F.3, checker addition 13; RESOLUTION 6 (AU5)).

### 9.8 Draft questions about intent for Rama (NOT asked)
STATUS: DONE (14-Dec-2026 IST)

Plain wording; none of these has been asked or raised. Each is tied to the record whose "Rama" field names it. P7-S129
and P7-S130 are OPEN FOR RAMA already and are not restated as new questions.

| No. | Draft question (NOT asked) | Record |
|---|---|---|
| Q-1 | When the legacy system placed the overnight protection (GTT) for a delivery trade, was it meant to check the two exit prices it computed (for example, that each was above zero and on the right side of its trigger) before sending them? | GT-01 |
| Q-2 | When a delivery trade filled but the protection could not be placed because no live price was available or a trigger was too close to the price, was the system meant to try again, or to exit the position at once and stop all trading? | GT-02 |
| Q-3 | If the protection was placed at the broker but the system failed to save its own record of it, was the trade still meant to be marked as "exits verified"? | GT-04 |
| Q-4 | Was it expected that the trading account could hold shares of a symbol outside the system's own delivery trade (for example, bought by hand)? If so, how was the overnight check meant to count them? | GT-10 |
| Q-5 | If a delivery position protected by a GTT was sold outside the system (for example, by hand), how was the close meant to be labelled and alerted: as a GTT exit, or as an outside close that needs the operator's attention? | GT-13 |
| Q-6 | When the system failed to put the protection back on a delivery position, was the trade meant to stay under the overnight check (with a flag for review), or to leave it for the operator to handle? | GT-18 |
| Q-7 | Once a protection record was flagged for review after an anomaly, how was the flag meant to be cleared: by the operator, by the system when the situation changed, or by some other step? | GT-20 |
| (pointer) | Whether any documented option could set the CO_PLUS_TGT protocol for a delivery strategy: P7-S129, OPEN FOR RAMA, not restated | GT-03 |
| (pointer) | Whether A12 examines a delivery trade lost from the memory-only exit-retry queue at the handoff, or P7's record is enough: P7-S130, OPEN FOR RAMA, not restated | GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47 |

### 9.9 Intent sources cited
STATUS: DONE (67 intent sources, IS-265 to IS-324, all HISTORICAL)

Every legacy intent source is HISTORICAL. Quotes are exact at 970aabf ("..." marks an omission). "Stale" marks a text
that a later source or the code at the baseline contradicts, named in the record that cites it.

| ID | Source (file:lines at 970aabf) | Quoted words | Note |
|---|---|---|---|
| IS-265 | CG L9-12 (module docstring) | "Phase 1 scope: place / modify ONE GTT per trade (in-memory map; durable cross-restart persistence + a leak/health monitor are Phase 2). Static SL/TGT only — the delivery strategies have smart_tgt_enabled=false, so no trailing." | HISTORICAL; the "Phase 2" parts are stale (Phase 2 code is present); a scope text, not a gate (P5 CHECK A's correction of AP-01/AP-30); GT-33 |
| IS-016 | CG L71-72; CG L111-112 | "dormant tripwire until the 4-Aug flip"; "a CNC OCO-GTT placement enacted — any call before the flip is an alarm (delivery_enabled=false today)." | HISTORICAL; stale against IS-310 and SYS L155; GT-33 |
| IS-266 | CG L109-110 (`place_for_fill` docstring) | "Place (or modify, if a GTT already exists for this trade) the OCO GTT. Raises BrokerError on a missing LTP or a C8 distance/straddle violation." | HISTORICAL; incomplete (omits the helper's ValueError); GT-01, GT-02, GT-49 |
| IS-267 | CG L80-82 | "SLICE2.5-P2: durable gtt_state is the source of truth; _trade_gtts is a hot cache rebuilt from it on boot (hydrate_from_store)." | HISTORICAL; GT-39, GT-50, GT-23, GT-26 |
| IS-268 | CG L132-133 | "One GTT per trade (C3): a later partial fill MODIFIES the existing GTT to the new cumulative qty rather than leaking a second trigger." | HISTORICAL; GT-38, GT-23 |
| IS-017 | CG L143-144 | "SLICE2.5-P2: persist to the durable gtt_state (best-effort — the broker GTT is the authority; a lagging local mirror is healed by the reconcile)." | HISTORICAL; the "healed" claim does not hold for a failed leg update (GT-04) |
| IS-269 | CG L194-197; CG L208-209 | "A modify (same gtt_id) UPDATEs the existing ACTIVE row; a fresh place INSERTs a new ACTIVE row. Best-effort: the broker GTT already stands, so a persist failure logs ERROR (the reconcile adopts/heals it) rather than failing the entry-fill path."; "cache said "existing" but no ACTIVE row to update (e.g. mirror lost): fall back to an INSERT so the durable row exists." | HISTORICAL; "the existing ACTIVE row" is not what the update matches (GT-05); "adopts/heals" partly holds (GT-04) |
| IS-270 | CG L251-252; CG L257; CG L262 | "C8: SL must be below LTP, TGT above, each at least _MIN_TRIGGER_DISTANCE_PCT away. Raises a clear BrokerError otherwise (vs an opaque Kite reject)."; "(SL/TGT already breached at fill — handle via emergency exit)"; "Kite rejects" | HISTORICAL; GT-02, GT-35, GT-46 |
| IS-271 | CG L50-55 (class docstring) | "Reuses the EXACT SL/TGT prices the LIMIT_TRIPLE path computes ... The SL leg's LIMIT sits a DEEP gtt_sl_limit_offset_pct (3%) below its trigger so an overnight gap-down still fills within the floor; the TGT leg's LIMIT sits a SMALL offset below its trigger so it fills at/just-below target." | HISTORICAL; GT-34, GT-18 |
| IS-272 | SYS L151-154 (comment) | "SLICE2.5-P1: master CNC/delivery capability lock (default false). A REAL CNC order or its OCO-GTT is placed ONLY when delivery_enabled=true AND force_intraday_only=false AND trade_type in {DELIVERY,BOTH}. Stays false until the Slice 2.5 lifecycle + the market-hours real-API proof (T2) pass. Enforced at the broker boundary." | HISTORICAL, earlier (P1); stale: replaced by the P2 guard split (IS-274, IS-275); the value below it is true (L155); GT-33 |
| IS-273 | CL L2031-2036 (comment) | "SLICE2.5-P1: master CNC/delivery capability lock. A REAL CNC order or its OCO-GTT is placed ONLY when delivery_enabled=true AND force_intraday_only=false AND trade_type in {DELIVERY,BOTH}. ... The lock is enforced at the broker boundary (zerodha_adapter refuses CNC/GTT when false)." | HISTORICAL, earlier (P1); stale for GTT ops (ZA L722-725); GT-33 |
| IS-274 | ZA L722-725 (`place_gtt` docstring) | "SLICE2.5-P2 (R2 guard split): GTT ops are NOT gated on delivery_enabled — protection MUST survive disablement. With delivery off there are no new CNC entries (place_order blocks them), so a GTT op only ever touches a PRE-EXISTING holding (strand-prevention); the entry lock lives on place_order." | HISTORICAL, later (P2); names the earlier lock; GT-33 |
| IS-275 | PATHS.md L351 | "**P2 guard split:** gates ONLY the CNC **entry** (`zerodha_adapter.place_order`); protective GTT ops (`place_gtt`/`modify_gtt`/`delete_gtt`/`get_gtt(s)`/`get_holdings`) are NOT gated — protection survives disablement." | HISTORICAL, later (P2); GT-33 |
| IS-276 | PATHS.md L352 | "OCO legs (SL limit = trigger − `capital.gtt_sl_limit_offset_pct` 3%; TGT limit = trigger − `sl_limit_offset_pct`), C8 validate, ONE GTT/trade. **P2:** persists to `gtt_state` (durable), `hydrate_from_store()` rebuilds the hot cache on boot, `forget()` for recreate" | HISTORICAL; GT-34, GT-38 |
| IS-277 | main.py L3023-3026 (comment) | "SLICE2.5-P1: OCO-GTT placer — overnight protection for DELIVERY (CNC) trades. gtt_tgt offset reuses the small intraday sl_limit_offset_pct; gtt_sl offset is the dedicated deep 3% protective floor. Inert until a DELIVERY intent flows (gated by delivery_enabled + force_intraday_only)." | HISTORICAL; the "gated by" clause is the P1 framing (GT-33); GT-34, GT-36 |
| IS-278 | PM L229-241 (`calc_gtt_limit_price` docstring) | "the offset is supplied explicitly by the caller (gtt_sl_limit_offset_pct for SL, sl_limit_offset_pct for TGT): SELL leg (exits a LONG): limit = trigger * (1 - offset_pct), round DOWN ... Both OCO legs of a LONG delivery position are SELL (SL sells low, TGT sells high). Raises: ValueError: exit_side not BUY/SELL, trigger_price <= 0, or offset_pct < 0." | HISTORICAL; GT-01, GT-34, GT-35, GT-46; the helper is generic: the ellipsis passes over L236 ("BUY  leg (exits a SHORT): limit = trigger * (1 + offset_pct), round UP"), so GT-35's former "every intent source found describes a long-only delivery route" does not follow from this source (GT-35 as corrected) (corrected at check: AU5 check F.5, IS-278; AU5 check D.3; RESOLUTION 6 (AU5)) Draft wording: «HISTORICAL; GT-01, GT-34, GT-35, GT-46» |
| IS-279 | docs/locked_decisions.yaml L2676-2681 (S6) | "Positional strategy differences from intraday ... intent: DELIVERY / order_protocol: LIMIT_TRIPLE (CO not available for CNC)" | HISTORICAL; GT-03 |
| IS-280 | config/strategies/positional_momentum_long.yaml, positional_sector_rotation.yaml, positional_swing_long.yaml, each L3 and L9-12 | "S6: DELIVERY intent, LIMIT_TRIPLE protocol, ATR-based SL/TGT, no smart_tgt"; `direction: "LONG"`, `intent: "DELIVERY"`, `enabled: true`, `order_protocol: "LIMIT_TRIPLE"` | HISTORICAL (comment); the keys are committed values, FACT about the files; GT-35, GT-03 |
| IS-006 | FEE L146-150 (comment) | "SLICE2.5-P1: a DELIVERY (CNC) trade is protected by ONE broker-side OCO GTT (survives EOD/overnight), NOT day-validity legs. This is the SINGLE centralized gate — all order_placer call sites (full / partial / retry) flow through here, so the MIS/CO path below is byte-for-byte unchanged. Gate is inert when intent != DELIVERY or no GTT placer is wired." | HISTORICAL; the "all call sites" claim does not hold for the TGT-only route and the CO path (GT-08, GT-03); GT-37 |
| IS-281 | FEE L142-144 (docstring) | "Raises: ValueError if order_protocol is not LIMIT_TRIPLE or CO_PLUS_TGT. BrokerError on broker-side failure (SL or TGT)." | HISTORICAL; does not list the GTT branch's ValueError (GT-01); GT-37 |
| IS-282 | OP L2850-2856 (failure policy) | "place_deferred_exits raises BrokerError → position is live with NO SL. This is a capital-protection breach. Fire kill_switch.hard_kill (if injected) and log CRITICAL ... Do NOT re-raise: we are inside an event handler; the reconciler is the backstop." | HISTORICAL; GT-02 |
| IS-283 | OP L3330-3342 (`_is_ltp_validation_error`) | "FIX-061: Detect LTP validation errors from broker. Returns True if exception is error code 16418 or message contains "Trigger price" or "LTP cannot be validated". ... SL-unplaceable is NOT an LTP-validation reject: it must route to the emergency-close + hard_kill path" | HISTORICAL; GT-02 |
| IS-284 | OP L2532-2537 (`_finalize_cnc_gtt` docstring) | "Unlike the LIMIT_TRIPLE path there are NO day-leg order rows to persist, NO _fill_map OCO siblings (the GTT IS the OCO at the broker), and the day-leg after-check does not apply. We log the gtt_id and record a verified exit. DURABLE gtt_id persistence (carry-state columns) lands in Phase 2 — P1 is schema-neutral." | HISTORICAL; the "Phase 2" sentence is stale (gtt_state exists); GT-07 |
| IS-285 | OP L2551 | "never break the fill path" | HISTORICAL; GT-07 |
| IS-286 | CGM L8-21 (module docstring, K6 ladder; SYSTEM-OWNED at L13-14) | "Per ACTIVE gtt_state row it gathers the live broker GTT (get_gtts) + the held qty (holdings + same-day CNC positions) and applies the M1 (qty) + M2 (one ACTIVE GTT) invariants, then acts per the K6 ladder: GTT active + holding + qty match -> healthy (touch last_verified_at) / GTT triggered + holding FLAT -> GTT_EXIT: finalise trade (3.5) — the PRIMARY delivery exit path, SYSTEM-OWNED (not human) / GTT triggered + holding STILL > 0 -> F6 CRITICAL re-protect the remaining qty / GTT missing + holding + qty match -> AUTO-RECREATE in-hours (Y3 fresh LTP) / QUEUE pre-open (Y1) + WARN / QTY MISMATCH (held != row.qty, > 0) -> CRITICAL ONCE (Y2 needs_review) + cancel the wrong-qty GTT + NO recreate + NO soft-kill / GTT active + holding FLAT -> orphan: forensic-log + delete_gtt + finalise / >1 ACTIVE GTT for one trade -> SOFT-KILL (ownership ambiguity)" | HISTORICAL (dated 25-Jun-2026, CGM L2); GT-09 to GT-13, GT-18, GT-21, GT-24, GT-40, GT-41 |
| IS-018 | CGM L5-6 | "The BROKER GTT is the authority; ``gtt_state`` is the durable local mirror." | HISTORICAL; GT-11, GT-12, GT-40 |
| IS-287 | CGM L24-26; CGM L435-436 | "Y4: a broker gather failure DEFERS the cycle + alerts — it never crashes and never treats "no data" as "no positions"."; "(Y4: defer + alert, never treat no-data as no-positions)." | HISTORICAL; GT-09, GT-40 |
| IS-288 | CGM L160-172 (`adopt_orphan_gtts` docstring) | "Reconstruct any LIVE broker GTT (status 'active') that has NO gtt_state row, correlating it to its open delivery trade ... Adoption ONLY ever INSERTs a gtt_state row or WARNs — it NEVER deletes a live GTT and never touches an intraday position. Fail-safe: a broker gather failure defers (never crashes, never treats no-data as no-GTTs)." | HISTORICAL; GT-23, GT-47 |
| IS-289 | CGM L286-287 | "DUPLICATE_SYMBOL guarantees ≤1 open trade per symbol, so each list is normally 0 or 1." | HISTORICAL; the guarantee is not verified here (section 12); GT-23 |
| IS-290 | CGM L316-321 (`_orphan_sweep_and_cap` docstring) | "Forensic-log-then-delete a LEAKED system GTT (still ACTIVE at the broker but its gtt_state row is non-ACTIVE / the trade is closed); never touch a human/external GTT (no gtt_state row — FIX-182 discipline) nor a still-ACTIVE system GTT (the per-row ladder owns it). WARNING as the active-GTT count nears the 50 broker cap. A gtt_state GTT is a LIVE protective leg — only delete_gtt (deliberate close / dedupe / confirmed orphan) ever removes one; NO sweep does." | HISTORICAL; the last sentence conflicts with the sweep's own delete (GT-06); GT-43 |
| IS-291 | CGM L493-494 | "Y2: an anomaly already flagged for manual review -> stand down (no re-alert, no auto-act) until the operator clears it or the state changes." | HISTORICAL; no clear exists (GT-20); GT-18 |
| IS-292 | CGM L521-522; CGM L527 | "orphan: GTT still resting but position gone (external close) -> forensic-log + delete the now-pointless GTT + finalise the trade."; "GTT gone + flat -> the GTT did its job (fired + aged out) / was removed." | HISTORICAL; GT-13 |
| IS-293 | CGM L545-549 (`_finalize_gtt_exit` docstring); CGM L553-554 | "3.5c: finalise a delivery trade closed by its GTT. Idempotent (3.5e): the OPEN/PARTIAL->CLOSED transition is the single gate; a duplicate observer gets False and does NOT double-release capital. Releases the delivery-bucket reservation, records financials, publishes PositionClosed (SYSTEM-OWNED), and marks the gtt_state row CLEANED."; "already finalised by another observer (or already terminal) — just ensure the gtt_state row is cleaned so it stops being reconciled." | HISTORICAL; GT-16, GT-41 |
| IS-294 | CGM L616-617 (`_reprotect` docstring) | "F6: the GTT triggered but the holding is NOT flat (partial / no fill / gap through). Re-protect the REMAINING qty + CRITICAL. Do NOT close the trade." | HISTORICAL; GT-15, GT-18 |
| IS-295 | CGM L625-627 (`_recreate` docstring) | "T1: mark the old row done, drop the placer cache, and place a FRESH GTT for the held qty (Y3: place_for_fill fetches a fresh LTP). On failure -> CRITICAL + needs_review (do not crash, do not leave it silently unprotected)." | HISTORICAL; GT-18 |
| IS-296 | CGM L653-655 (`_qty_mismatch` docstring); CGM L660 | "held > 0 and != row.qty, not explained by a clean exit. CRITICAL ONCE (Y2 needs_review) + cancel the wrong-qty GTT (forensic-log first) + NO recreate + NO soft-kill + intraday UNAFFECTED."; "a wrong-qty GTT would mis-sell on trigger" | HISTORICAL; GT-21 |
| IS-297 | CGM L676-677 (`_drain_preopen` docstring) | "Y1: recreate every queued pre-open GTT on the first in-hours cycle, fetching a fresh row each time (state may have changed since queuing)." | HISTORICAL; GT-19 |
| IS-298 | CGM L693-694 (`_resolve_exit_price` docstring) | "Best-effort exit price: broker trades (matching the exit side) -> LTP -> entry proxy. Mirrors the reconciler's CHECK1 resolution." | HISTORICAL; the "mirrors" claim is not compared (section 12); GT-14, GT-45, GT-49 |
| IS-299 | SS L2395-2396 (`set_gtt_state_status` docstring) | "Transition a gtt_state row's status (ACTIVE->TRIGGERED->CLEANED, or ACTIVE->CANCELLED/EXPIRED/REJECTED). Returns rows affected." | HISTORICAL; no from-state test (GT-22); GT-11 |
| IS-300 | SS L2405-2406 (`set_gtt_state_needs_review` docstring) | "Y2: latch (1) / clear (0) the needs_review flag so an anomaly alerts ONCE per state rather than every reconcile cycle. Returns rows affected." | HISTORICAL; the clear has no caller (GT-20) |
| IS-019 | SS L2424-2428 (`mark_trade_closed_gtt` docstring) | "SLICE2.5-P2: idempotency gate for a GTT-fired exit. OPEN/PARTIAL -> CLOSED with a GTT exit_reason. Returns True iff THIS call transitioned the row — a duplicate observer (postback + reconcile, 3.5e) gets False and MUST NOT double-release capital. Distinct from CLOSED_MANUAL: a GTT exit is SYSTEM-OWNED, not an external/human close." | HISTORICAL; GT-13, GT-41 |
| IS-301 | SS L2329-2330 (`insert_gtt_state` docstring) | "Insert a new gtt_state row (ACTIVE by default; last_verified_at = created_at, since a fresh place is confirmed at the broker)." | HISTORICAL; GT-23, GT-44 |
| IS-302 | SS L2356-2357 (`update_gtt_state_legs` docstring) | "Update an existing gtt_state row after a modify_gtt (a partial fill grew the qty / legs changed). Keeps the SAME gtt_id. Returns rows affected." | HISTORICAL; GT-05 |
| IS-303 | core/schema.sql L1205-1213 (comment) | "Y6 (active-row invariant): a trade may accumulate MULTIPLE rows over its life — each recreate is a NEW broker gtt_id = a new row = history. The one-GTT-per-trade invariant (M2) is therefore on status='ACTIVE' rows: at most ONE ACTIVE row per open trade at any time (not one row ever). ... status lifecycle: ACTIVE -> TRIGGERED (broker fired the OCO) -> CLEANED (exit finalised / orphan swept); or ACTIVE -> CANCELLED\|EXPIRED\|REJECTED (broker-side end states). needs_review (Y2) latches a qty-mismatch / ownership anomaly so its CRITICAL alert fires ONCE per state rather than every reconcile cycle." | HISTORICAL; no index enforces the invariant (GT-27); GT-11, GT-44 |
| IS-304 | ORC L860-864 (comment) | "SLICE2.5-P2: delivery (CNC) trades with an ACTIVE overnight GTT are managed by CncGttMonitor (holdings + GTT aware), NOT by the position/SL/exit checks below — a carried CNC holding lives in holdings() not positions(), so CHECK1 would wrongly mark it CLOSED_MANUAL and G5b/CHECK9 would place a spurious SL." | HISTORICAL (A12's file); GT-04, GT-08, GT-18 |
| IS-305 | ORC L430-434 (comment); ORC L438; ORC L688 | "SLICE2.5-P2 (4a): re-verify every overnight GTT against the broker (now seeing HOLDINGS, not just same-day positions) — recreate a vanished one, finalise a GTT-fired exit. The monitor's Y4 guard handles a stale/delayed token at 08:15 (defer + alert, never crash, never treat no-data as flat); the next in-hours poll retries."; "startup must never crash"; "never kill the poll thread" | HISTORICAL (A12's file); GT-25, GT-32, GT-50 |
| IS-306 | ORC L692-701 (`_run_gtt_adoption_prepass` docstring) | "FIX-183: run the CncGttMonitor orphan-GTT adoption pass as a NARROW prepass at the top of every reconcile cycle, so an adopted gtt_state row excludes its carried CNC trade from CHECK1 before CHECK1 can mis-close it (the C2.1 gap). No-op when no monitor is wired. Never raises — a prepass failure must not stop the reconcile's own safety checks from running." | HISTORICAL (A12's file); GT-23, GT-25 |
| IS-307 | main.py L3037-3038 (comment) | "SLICE2.5-P2: rebuild the one-GTT-per-trade hot cache from the durable gtt_state so a restart MODIFIES (never duplicates) a surviving GTT. Never blocks startup." | HISTORICAL; GT-39, GT-32 |
| IS-007 | docs/SYSTEM_MAP.md L1388 (the SLICE2.5-P2 entry) | "P2 makes it durable + self-healing." ... "**STEP 1.5 (R2 guard split):** `delivery_enabled` gates ONLY the CNC **entry** (`place_order`); GTT ops are NOT gated — protection survives disablement" ... "**STEP 2 (persist):** `CncGttPlacer` gains a store — `place_for_fill` writes/updates the `gtt_state` row (best-effort; broker GTT is the authority)" ... "**Y4** broker-gather failure → defer+alert (never crash / never treat no-data as flat)" ... "**STEP 5 (leak/cap/exempt 8b):** orphan sweep = forensic-log FIRST then delete a LEAKED system GTT (still ACTIVE at broker, row non-ACTIVE); human/external GTT (no row) NEVER deleted (FIX-182); 50-cap WARNING/CRITICAL" ... "**STEP 6 (alerting):** ... WARNING (info/50-cap) vs CRITICAL (qty-mismatch/soft-kill/F6/re-protect-fail ...), Y2 de-dup." | HISTORICAL (an account dated 25-Jun; its runtime statements are HISTORICAL accounts); GT-33, GT-40, GT-43, GT-24 |
| IS-308 | docs/SYSTEM_MAP.md L1386 (the FIX-183 entry) | "Completes the locked SLICE2.5-P2 principle "**broker GTT = authority, `gtt_state` = self-healing mirror**" ... A row-less GTT (persist-failure at placement, or a GTT predating the table) therefore had no self-healing path." ... "**Adoption ONLY ever INSERTs a row or WARNs — it NEVER deletes a live GTT.** Unadoptable WARNs are de-duped **once per gtt_id per process**" | HISTORICAL; GT-23, GT-47, GT-04 |
| IS-309 | PATHS.md L354-358 | "re-verifies each GTT vs broker (get_gtts + holdings + positions), K6 ladder ... Wired into `order_reconciler` (startup [4a] + 15-min in-hours [4b])" (L354); "0/>1/already-ACTIVE → WARN-once, never adopt; never deletes a live GTT" (L355); "Paper gtt ids are **NUMERIC** (`_PAPER_GTT_ID_BASE`) since gtt_state.gtt_id is INTEGER PK" (L356); "`calc_gtt_limit_price` (dedicated; not the intraday 0.5% path)" (L357); "`place_deferred_exits` (intent==DELIVERY → GTT, `ExitLegsResult.is_gtt`); `order_placer._finalize_cnc_gtt` (logs gtt_id; no day legs). INTRADAY unchanged" (L358) | HISTORICAL; GT-36, GT-37, GT-04, GT-07 |
| IS-310 | config/expected_managers.yaml L321-324 | "acted_means: "a CNC OCO-GTT placed at broker"" ... "delivery_enabled=true from the 04-Aug flip — fires only on a CNC entry fill" ... "EXECUTED in the 04-Aug-2026 evening flip push; first effective at the 05-Aug 08:15 boot." | HISTORICAL (a later text; its runtime statements are HISTORICAL accounts); GT-33 |
| IS-311 | docs/audit/effect_verification_contract_01aug2026.md L177 | "delivery OFF (`delivery_enabled: false`); acted>0 BEFORE the 4-Aug flip = an alarm." | HISTORICAL, earlier (dated 01-Aug-2026 by its name); stale after the flip (IS-310); GT-33 |
| IS-312 | docs/closure_source_contract.md L3, L14-20, L30-37, L61 | "**Created:** 2026-07-26"; "Suppress the CRITICAL only on POSITIVE evidence that one of our own legs accounts for the close. NEVER on absence of evidence." ... "Every unknown resolves *towards* the alert."; "`closure_source` ... **WHO/WHAT** closed it (the reason)"; "`exit_mechanism` ... **HOW** the order reached the broker (the venue) ... `GTT`"; "A GTT leg *is* an SL or a TGT for classification; that it was broker-managed is a mechanism. ... in Slice 2.5 — where **every** CNC exit runs through a GTT — delivery exits become unattributable by reason"; "`GTT` (broker-managed OCO, delivery)" | HISTORICAL, later than the P2 code (25-Jun-2026); whether it was meant to bind the GTT monitor is not stated (section 12); GT-13, GT-17 |
| IS-313 | tests/unit/test_cnc_gtt_monitor.py L206-221; L291-305 | `test_qty_mismatch_critical_once_no_recreate_no_softkill`: "held 3 != protected 1" ... "wrong-qty GTT cancelled" ... "NO soft-kill" ... "Y2: a second cycle does NOT re-alert (needs_review latched)"; `test_broker_unavailable_defers_no_crash`: "assert out == ["deferred:broker_unavailable"]" ... "nothing acted on: trade still OPEN, GTT row still ACTIVE" | HISTORICAL (a test states intended behaviour; it was not run here); GT-21, GT-40, GT-09 |
| IS-314 | tests/unit/test_cnc_gtt_slice25_p2.py L125-140 | `test_persist_is_best_effort_on_store_error`: "broker GTT placed despite persist failure" ... "no row, but no crash" | HISTORICAL (not run); GT-04 |
| IS-315 | tests/unit/test_cnc_gtt_slice25_p1.py L197-207 | `test_finalize_cnc_gtt_records_verification`: asserts that `record_exits_verification` is called with the trade id and 1 and that the gtt id is in the detail | HISTORICAL (not run); GT-07 |
| IS-316 | docs/audit/full_system_audit_04july2026.md L60-64 (finding H-6) | "CNC GTT exit-day is broken end-to-end (held-qty double-count → false F6 → row retired → trade never finalized)" ... "`_recreate` flips the row to TRIGGERED **first**, then `place_for_fill` fails the C8 straddle (LTP is now beyond the fired trigger by definition), so the row lands in `needs_review` and `get_active_gtt_states()` never returns it again." ... "make `_recreate` failure keep the row ACTIVE so the ladder retries." | HISTORICAL legacy finding (04-Jul-2026); its line numbers predate 970aabf; the netting part is fixed at the baseline (CGM L459-482), the recreate part is not (GT-18); the later docs/audit/wave7_triage_21jul2026.md L55, L60 (IS-469, 21-Jul-2026) classifies the recreate-first behaviour as "Fail-loud now" under "NOT A DEFECT", a HISTORICAL assessment weighed in GT-18, not decisive (RESOLUTION 3.3); the H-6 recommendation (keep the row ACTIVE) was not taken at 970aabf (CGM L631, L646) (corrected at check: AU5 check F.5, IS-316; AU5 check D.3; RESOLUTION 3.3, 6 (AU5)) Draft wording: «the netting part is fixed at the baseline (CGM L459-482), the recreate part is not (GT-18)» |
| IS-317 | CGM L26-28 (NI-12) | "NI-12 (23-Aug-2026): the Phase-2 sentence here said delivery_enabled stays false. It is TRUE (:102) and delivery has traded; this routine now runs against a live book, which is the whole reason its GTT lifecycle matters." | HISTORICAL account (its runtime statement is not verified); GT-33 |
| IS-318 | CL L346-350 (comments); CL L357-372 (validators) | "sl_limit_offset_pct: float = 0.005 # P0 2026-06-15: limit offset past trigger for SL (stop-limit) legs"; "SLICE2.5-P1: DEEP protective limit offset for a CNC OCO-GTT SL leg (separate from the 0.5% intraday offset). A wider offset (default 3%) so an overnight gap-down still fills within the floor instead of resting unfilled."; "sl_limit_offset_pct must be >= 0 and < 0.10 (10%)"; "a 0% GTT SL limit risks resting unfilled on a gap" ... "gtt_sl_limit_offset_pct must be > 0 and < 0.20 (20%)" | HISTORICAL (comments); defaults and bounds are code, FACT; GT-34, GT-48 |
| IS-319 | SYS L204-205 (comments) | "P0 2026-06-15: SL legs are SL (stop-limit); limit = trigger ± 0.5% so triggered stops fill (Zerodha rejects SL-M via API)"; "SLICE2.5-P1: DEEP protective limit offset for a CNC OCO-GTT SL leg (3%); separate from the 0.5% intraday offset so an overnight gap-down still fills within the floor" | HISTORICAL; the L204 comment names the intraday SL legs only (GT-34); GT-48 |
| IS-020 | OP L2687-2689 (comment, TGT-only retry) | "Guard 1: the SL must still be standing. A retry must NEVER leave a naked TGT — a TGT fill with no SL is an unprotected reverse. If the SL is gone the reconciler (CHECK9 / G5b) owns recovery, not this path." | HISTORICAL; GT-08 |
| IS-320 | FEE L68-69 (comment) | "SLICE2.5-P1: places the OCO GTT for DELIVERY (CNC) trades. None → the CNC gate is inert (no delivery; existing INTRADAY behaviour fully preserved)." | HISTORICAL; GT-37 |
| IS-321 | OP L3532-3535 (comment, exit retry) | "H-3: if a non-terminal SL already exists (e.g. a G5b recovery SL placed while this retry waited for a tick), do NOT place a second SL. The SL leg is covered; place only the genuinely-missing TGT via retry_tgt_for_trade, which re-guards status/SL/idempotency and no-ops if a TGT already exists." | HISTORICAL; GT-08 |
| IS-322 | main.py L3103-3106 (comment) | "SLICE2.5-P2: overnight CNC-GTT reconcile — re-verifies / recreates / finalises the OCO GTT that protects a delivery position. Wired into the reconciler (startup [4a] + 15-min in-hours cadence [4b]). NI-12 (23-Aug-2026): the Phase-2 "delivery_enabled=false / no activation" note is stale — it is TRUE (:102)." | HISTORICAL; GT-36, GT-48 |
| IS-323 | docs/audit/reconciliation_redesign_design_30jul2026.txt L112-116 | "Slice-2.5 delivery scaffolding already built: ... `CncGttMonitor` built unconditionally (`main.py:2686`, NOT gated on delivery_enabled), `adopt_orphan_gtts()` as a prepass on every reconcile cycle ... GTT ops ungated by design ("protection must survive" | HISTORICAL (30-Jul-2026; its line numbers predate 970aabf); GT-33 |
| IS-324 | SS L2371-2372 (`get_active_gtt_for_trade` docstring) | "Return the single ACTIVE gtt_state row for a trade (None if none). M2: at most one ACTIVE per open trade." | HISTORICAL; the query takes the newest row when several exist (SS L2373-2377; GT-27); GT-44 |

Also cited in records without a local ID (comments read as context, HISTORICAL): CG L30-32 (C8 comment), CG L92-94
(`forget` docstring), CG L167-170 (hydrate docstring), CGM L49 (cap comment), CGM L116-118 (Y1 drain comment), CGM
L259-260, CGM L305-307 (warn-once docstring), CGM L568-571 and L589-590 (E4 comments), main.py L3120 (E4 comment), SS
L1776-1777, SS L2380-2381, SS L2415, OP L444-449 (TTL comment), script L579-582.

Sources added at the check (AU5 check, section D.2; HISTORICAL legacy texts; their words are in the intent-sources file; each is listed with the records it bears on, and where a record's verdict was CONFIRMED its text is unchanged): IS-466 (GT-09; E-125), IS-467 (GT-16, GT-31, GT-42), IS-468 (GT-11), IS-469 (GT-18, weighed for its second reading, not decisive: RESOLUTION 3.3; GT-32), IS-470 (GT-16), IS-471 (GT-36, GT-37), IS-472 (GT-33, GT-44), IS-473 (GT-39, GT-36), IS-474 (GT-16, GT-10, GT-15; design intent only, stale in its code quotation), IS-475 (GT-23, GT-10; a legacy file's account of a legacy ruling, not a Decision Register entry), IS-476 (GT-02), IS-477 (GT-51, GT-47), IS-478 (GT-09), IS-479 (GT-31, GT-42, GT-16). IS-287's scope: "a broker gather failure" governs a None answer squarely and a genuine empty list only under a reading (GT-09); that it also governs the adoption prepass's own GTT read is the INTERPRETATION of GT-51, the other reading named (RESOLUTION 5.2) (added at check: AU5 check D.2, D.3, F.5; RESOLUTION 5.2, 6 (AU5))
