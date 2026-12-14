# A11 AUDIT — PART AU5 — CNC GTT PROTECTION — WRITER'S DRAFT

- Topic: A11 (position management, protection and trade exits), Phase 1 AUDIT, Round 5, part AU5 (writer).
- STUDY part audited: P5 (STUDY section 7; evidence file evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md).
- Baselines: legacy clone at 970aabf (970aabf3c78d777d9d34549e021f7c8e756c7bdb, read-only, static reading only);
  algocore_system at 5537631 (5537631d1fcfc732617cc02c9da02064518fbf51, read-only).
- Record prefix: GT. Governing method: D-54; BRIEF_AUDIT_COMMON; BRIEF_AU5.
- This is a helper's draft: it decides nothing for the project; Claude checks and assembles it.

## 1 Scope, method and intent-source search record
STATUS: DONE (14-Dec-2026 IST; the end-of-work clone checks are in 1.1 (b))

Abbreviations (as BRIEF_AU5): CG orders/cnc_gtt.py; CGM orders/cnc_gtt_monitor.py; FEE orders/full_entry_engine.py;
OP orders/order_placer.py; ORC orders/order_reconciler.py (A12); SS core/state_store.py (A03); ZA
broker/zerodha_adapter.py (A04); PM orders/price_math.py (A09); SYS config/system_config.yaml; CL core/config_loader.py
(A02); EV-P5 the evidence file A11_CNC_GTT_PROTECTION_2026-12-12.md; STUDY A11_STUDY_2026-12-12.md. All code line
numbers are at 970aabf and were re-read by this writer.

### 1.1 Clone checks, inputs read, code read, searches run

(a) At start (14-Dec-2026 17:48 IST; AU5/START_LOG.md holds the full lines):
- legacy clone HEAD = 970aabf3c78d777d9d34549e021f7c8e756c7bdb: MATCH; `git --no-optional-locks status --short`:
  nothing: MATCH; read-only check (find for any write bit, `-print -quit`): no output: MATCH.
- algocore_system HEAD = 5537631d1fcfc732617cc02c9da02064518fbf51: MATCH; `git --no-optional-locks status --short`:
  nothing: MATCH.
- Nineteen pinned inputs (briefs, direction, plan REV1, manifest REV2, AU5 slice, the two tools, the STUDY and its
  nine evidence files, the Decision Register): SHA-256 all MATCH. Tool pins re-checked on resume after a context
  compaction (14-Dec-2026 17:56 IST): both MATCH.

(b) At end: see the final lines of this subsection (filled at the end of the work).

Inputs read: BRIEF_AUDIT_COMMON and BRIEF_AU5 in full; the direction (SCOPE, AUDIT METHOD, COVERAGE A to G, FOCUSED
AUDIT QUESTIONS 1 to 8, EVIDENCE AND OUTPUT, SAFETY); plan REV1 sections 2 to 7; manifest REV2 (the AU5 lines and the
counts); inputs/allocation/AU5_ALLOCATION.txt (128 lines, every line dispositioned in section 2); STUDY sections 1, 7,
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

### 1.2 Method as applied
The eight steps of BRIEF_AUDIT_COMMON section 4 were applied to every allocated item and to each flow of STUDY
section 7: (1) every EV-P5 statement was read, and the STUDY's OPEN QUESTION labels and point index were treated as
leads, not outcomes; (2) intended behaviour was sought in every Document 04 section 5.1 family (1.3), keeping intent
sources (section 9, AU5-IS-001 onward) apart from code; stale and contradictory sources are named in the records
(GT-33 for the delivery gate texts; GT-05, GT-07, GT-08, GT-20, GT-23 for the others of AP-30); (3) each key and
each gtt_state method was found by name (1.1), not only by following callers; (4) each flow was traced on the normal,
rejection, exception, retry, restart, shutdown and flag routes; (5) defaults, fallbacks, constants, signs (LONG and
SHORT), rounding and ticks were checked; (6) the Document 04 section 5.3 categories examined are named in each
record; (7) each record carries every field of BRIEF_AUDIT_COMMON section 6; (8) every code fact relied on was
re-proved at 970aabf with this writer's own file:line; where a STUDY statement led, the record says "lead: <ID>";
differences from STUDY statements are in section 11. The Live branch was audited where the code branches on paper
or live (ZA place_gtt L739-754 and modify_gtt L786-801; CGM L393-394 returns no action outside PAPER). Results,
labels, the KNOWN DEFECT test and severity words follow BRIEF_AUDIT_COMMON section 5. Runtime facts stay UNKNOWN /
NOT ESTABLISHED; legacy texts that state runtime facts (for example CGM L26-28 "delivery has traded", the flip notes
of config/expected_managers.yaml L321-324) are HISTORICAL accounts.

### 1.3 Intent-source search record (one row per Document 04 section 5.1 family)
| Family | How searched | What was found (intent-source IDs, section 9) |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | SYS L138-162, L190-212, L462-472 read; CL L336-374, L2024-2046 read; core/schema.sql L1205-1246 read; key names grepped (1.1) | SYS L151-154 delivery-gate comment (AU5-IS-010); CL L2031-2036 (AU5-IS-011); SYS L204-205 and CL L346-350, L357-371 offset comments and validators (AU5-IS-060, AU5-IS-061); schema comment L1205-1213 (AU5-IS-044). Stale: AU5-IS-010 and AU5-IS-011 say the OCO-GTT is gated on delivery_enabled; replaced by the later P2 guard split (AU5-IS-012, AU5-IS-013; GT-33) |
| Environment variables (by name only) | `environ`, `getenv` in CG and CGM | none read by P5 code |
| Strategy files | `intent: DELIVERY` and `order_protocol` grepped in config/strategies; the three DELIVERY files read L1-20 | three DELIVERY strategies, each `direction: "LONG"`, `order_protocol: "LIMIT_TRIPLE"` (AU5-IS-018); docs/locked_decisions.yaml S6 "CO not available for CNC" (AU5-IS-017) |
| Documents and legacy technical records (docs/, the existing technical records) | hits of the caller and key searches in docs/, PATHS.md, config/expected_managers.yaml opened at the cited lines; docs/closure_source_contract.md searched | PATHS.md L351-355 (AU5-IS-013, AU5-IS-014, AU5-IS-051); docs/SYSTEM_MAP.md L1386, L1388 (AU5-IS-050, AU5-IS-049); config/expected_managers.yaml L321-324 (AU5-IS-052); docs/audit/effect_verification_contract_01aug2026.md L177 (AU5-IS-053, earlier and stale); docs/closure_source_contract.md L14-20, L30-37, L61 (AU5-IS-054); docs/audit/reconciliation_redesign_design_30jul2026.txt L112-116 (AU5-IS-066); docs/audit/full_system_audit_04july2026.md L60-64 (AU5-IS-058, a HISTORICAL legacy finding); docs/audit/flip_push_plan_04aug2026.md L236-240 and docs/audit/holdings_blind_readers_verdicts_04aug2026.md L38-50 (HISTORICAL accounts of the no-ACTIVE-row gap; cited as leads only) |
| Comments and docstrings | CG, CGM, FEE L121-236, OP at the cited ranges, ORC at the cited ranges, SS L2310-2470, PM L220-252, main.py L3014-3140 read in full | AU5-IS-001 to AU5-IS-009, AU5-IS-019 to AU5-IS-048, AU5-IS-059, AU5-IS-062 to AU5-IS-065. Stale or contradictory, named: CG L71-73 and L111-112 (AU5-IS-002; GT-33), CG L109-110 (AU5-IS-003; GT-01, GT-02), CG L194-197 (AU5-IS-007; GT-05, GT-04), OP L2536-2537 (AU5-IS-023; GT-07), FEE L146-150 (AU5-IS-019; GT-08, GT-03), SS L2405-2406 and CGM L493-494 (AU5-IS-040, AU5-IS-031; GT-20), CGM L472 cites ":489" (section 11), main.py L3103-3106 and CGM L26-28 (NI-12 notes) |
| Function and variable names | names of CG and CGM functions, `_finalize_gtt_exit`, `_reprotect`, `_safe_delete_gtt`, `_MIN_TRIGGER_DISTANCE_PCT`, `_GTT_CAP_WARN`, `_GTT_CAP_MAX`, `needs_review`, `mark_trade_closed_gtt` | names agree with the docstrings; `_finalize_gtt_exit` used for the external close (GT-13) and `_reprotect` for any non-zero `held` (GT-15, GT-18) are named in the records |
| Log and alert texts | every `_alert`, `_log.error`, `_log.critical` and forensic text in CG and CGM read | alert texts compared with behaviour: "Capital released." (CGM L610-612; GT-16), "Wrong-qty GTT cancelled" (CGM L662-665; GT-21), "closed via GTT" for an external close (GT-13), "Manual intervention required." (CGM L647-649; GT-18) |
| Tests (stated expectations only; never run) | function names of six GTT test files; bodies of four tests read | tests/unit/test_cnc_gtt_monitor.py L206-221 and L291-305 (AU5-IS-055); test_cnc_gtt_slice25_p2.py L125-140 (AU5-IS-056); test_cnc_gtt_slice25_p1.py L197-208 (AU5-IS-057) |
| Earlier approved records (A01 to A10 AUDITs and RECONCILED TOPIC RECORDS, the registers) | the inherited items' entries as copied in EV-HO and EV-P5 section 12 (ledger Revision 3); OIR A03-03 read | A03 H-05 and OIR A03-03; A03 Q-06 to Q-09; A04 OA-17, OA-24, OA-25, RD-05, RD-08, RD-12, RD-16, RD-22, CS-12, PR-01, PR-13, CG-06, CG-15, CL-10; A09 PD-05, PD-19, PD-29, FL-09, XC-10; A02 K-42; A03 H-47, Q-33 to Q-35; A04 RD-29, CG-23 (quoted in section 2.3; none changed) |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | Decision Register searched for GTT and CNC; OIR searched for GTT | no Rama statement of intent about the legacy GTT route; OIR A03-03: Rama answered OPEN on the legacy rule "at most one ACTIVE gtt_state row per open trade" (10-Nov-2026), and the fresh-placement question stays with A11 (answered statically in GT-27) |

### 1.4 Focused questions (direction, FOCUSED AUDIT QUESTIONS) and the records that answer them
- Q5 (a) CNC selection and eligibility gates aligned with intent: GT-33 (the placer holds no gate; MATCH with a
  recorded conflict), GT-36 (construction and reachability), GT-37 (FEE's DELIVERY test), GT-03 (CO path, Depends on
  P7-S129).
- Q5 (b) SL/TGT construction (offsets, rounding, validation): GT-34, GT-35, GT-46, GT-01, GT-02.
- Q5 (c) GTT placement and the hand-back to A10's code: GT-37, GT-38, GT-04, GT-07, GT-08, GT-02, GT-03.
- Q5 (d) state persistence: GT-04, GT-05, GT-22, GT-44, GT-39, GT-32.
- Q5 (e) monitoring: GT-40, GT-41, GT-09, GT-10, GT-11, GT-12, GT-13, GT-21, GT-24, GT-25.
- Q5 (f) a GTT at the broker without a local row, or a row without a broker GTT; adoption and orphan handling:
  GT-04 (row-less GTT after a persist failure), GT-23 and GT-47 (adoption), GT-43 (sweep), GT-21 (row kept ACTIVE
  with no broker GTT after a mismatch), GT-18 (no row and no GTT after a failed recreate), GT-09 (an empty answer
  read as "no GTT"), GT-11 (a non-active broker status read as missing).
- Q5 (g) modify, cancel, trigger and reconcile paths under duplicate events, partial failures, restart and concurrent
  exits: GT-41 (idempotent close gate), GT-16 (partial failure after the gate), GT-18 (recreate), GT-19 (pre-open
  drain), GT-06 and GT-22 (concurrency and predicates), GT-32 (restart), GT-27 (more than one ACTIVE row).
- Q5 (h) product-specific values, tick snapping, offsets and configuration sources consistent: GT-34, GT-36, GT-38,
  GT-42, GT-46, GT-48, GT-14.
- Q7 (AU5's share: the GTT route's states and sources of truth): placer cache (GT-26, GT-23, GT-32), gtt_state (GT-04,
  GT-05, GT-22, GT-20), the trades row (GT-07, GT-16, GT-17), the broker GTT list (GT-09, GT-11, GT-12), holdings and
  positions (GT-10, GT-09); divergence points are named in those records; AU7 consolidates.
- Q8 (AU5's keys): GT-48 (definitions, defaults, validators, read sites, overrides, hardcoded constants), GT-33
  (`delivery_enabled`, `force_intraday_only`, `trade_type` at A11's side), GT-34 (`capital.sl_limit_offset_pct` as the
  TGT offset); production values UNKNOWN / NOT ESTABLISHED (P5-S117 (a)).

## 2 Disposition of every allocated item
STATUS: IN PROGRESS

## 3 ISSUE and UNKNOWN records
STATUS: IN PROGRESS

## 4 MATCH records
STATUS: IN PROGRESS

## 5 Handoffs to other topics
STATUS: IN PROGRESS

## 6 Totals
STATUS: IN PROGRESS

## 7 Could not establish
STATUS: IN PROGRESS

## 8 Draft questions about intent for Rama (NOT asked)
STATUS: IN PROGRESS

## 9 Intent sources cited
STATUS: IN PROGRESS

## 10 Records depending on P7-S129, P7-S130 or P7-S132
STATUS: IN PROGRESS

## 11 Records observations (not counted)
STATUS: IN PROGRESS

## 12 Scope notes and open points for Claude
STATUS: IN PROGRESS
