# A10 AUDIT — PART AL CHECK (checker; Round 4)

Draft checked: AUDIT_AL/A10_AUDIT_AL_DRAFT.md (369 lines), SHA-256 at start
be8a68df1ea39a703fe521bece15de5e50da19d353f561d20d53662f5f60172b; writer's log AUDIT_AL/PROGRESS_LOG.md.
Check started: 09-Dec-2026 18:25 IST. Baselines: legacy 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read only, never run);
algocore_system 2a4391357ff594a36077670da774dae2d0ade8be (read only).
Checker role: tools/BRIEF_AUDIT_COMMON.md "Checker role"; tools/BRIEF_CHECK_COMMON.md; AUDIT_AL/BRIEF_AUDIT_AL.md with
the correction that A04 CG-02 is allocated to part AL (A11 pointer, explained; D-49).

## A. Verdicts (AL-01 to AL-20; inline and pointer dispositions)

STATUS: IN PROGRESS, continues at AL-20 (carve-out caller facts) and A.3 (inherited rows)

Every cited line was re-opened at `970aabf` (static reading only). Abbreviations as in the draft (OP, OM, OPL, MON, FM, LD).
Labels: FACT unless marked; Python semantics INTERPRETATION (A01 AUDIT section 1.6).

### A.1 Record verdicts

| Record | Verdict | Note (corrected text and evidence where CORRECTED) |
|---|---|---|
| AL-01 | CORRECTED (scope of ISSUE part (i); basis wording) | FACT: the restart route stands: MON:419-475 re-watches every non-terminal row with a broker id, ENTRY included, and every event of such an entry is dropped by the bare returns at OP:1778-1780, 1813-1815, 1945-1946 (P3-S019, P3-S021, P3-M03, P5-S049). NOT SUPPORTED: that the silent return also acts "on the timeout-queue and lost-attempt routes". No event reaches A10's handlers there: the timeout route raises at OP:1465 before the orders-row insert (OP:1525, `_persist_entry_orders`, reached only after a successful return) and before the fill-map insert and `track()` (OP:1588-1620) (P3-S015 check; P5-S050 (e)); an earlier retry-loop attempt that raised has neither row nor watch (P3-S088); at restart the monitor skips rows without a broker id (MON:421-422). Corrected part (i): "after a restart, every fill, partial termination or zero-fill end of a still-working ENTRY order reaches the three handlers and is dropped with no log, commit, record, release, status write or protective handoff, under a comment whose 'not our trade' premise does not hold for it; the timeout-queue and lost-attempt routes produce no event at A10 (no orders row, no watch) and are part AX's (AX-01) and P2-S092 (d)'s (UNKNOWN), not instances of the silent return." Basis: LD L572 (EV4) concerns subscriber exceptions on the bus and LD L434-437 (`fail_fast_no_silent`) concerns exceptions; neither covers a lookup miss, so the ISSUE rests on the weakness the code demonstrates (A09 AUDIT section 1.6 ISSUE definition), not on a contradiction of LD. Result (ISSUE, with the MATCH part (ii)) unchanged. KNOWN DEFECT reading: see A.2.2. |
| AL-02 | CONFIRMED | MON:1107-1126 (refused cancel: `_safe_transition(FAILED)` L1123, untrack L1124, on_orphan L1125-1126); OP:1962-2015 (alert L1975-1989 with "Broker rejected entry order after placement.", release L1990-2003, FAILED L2004-2014); `main.py` L825-842 (soft kill and CRITICAL alert). KNOWN DEFECT reading: see A.2.2. |
| AL-03 | CONFIRMED, one factual precision | Precision (FACT): on R3 the monitor first publishes `OrderStatusChanged(PARTIAL)` carrying the stored quantity (MON:908; publish MON:1334-1342), which A10's status handler ignores as non-terminal (OP:1938-1940) and OrderManager writes (orders row PARTIAL, OM:154-163); only the refused-cancel branch itself publishes nothing (MON:931-939, `_fire_orphan` MON:871-875). So "A10 has no code on this route: no handler is invoked (no event)" holds for the failure branch only: A10 receives the partial quantity once and discards it by design (FIX-017's handler acts only on terminal statuses, OP:1916-1920; FIX-028 commits at termination). The ISSUE (weakness: A10 waits for a termination that never comes; stale fill-map entry, held reservation, PENDING, no protection) is unchanged; its cause stays A04 MO-13 (Owner: "A04 (A10 for the placer's partial-fill handling ...)"). |
| AL-04 | CORRECTED (part (i): KNOWN DEFECT not given; part (ii) CONFIRMED) | Part (i) stays ISSUE, FACT; INTERPRETATION, with "KNOWN DEFECT considered and not given: (a), (b) and (d) hold; (c) not established". Full test in A.2.1. Part (ii) (the fixed body, minor) CONFIRMED. Also CORRECTED in AL.5 (row A01): "the PARTIAL FILL call's `TypeError` therefore arises on every run" is a runtime overstatement; corrected: "would arise each time the step is reached (each partial termination of an in-session entry), whatever the notifier's `enabled` setting (argument binding precedes the body, `alerts/telegram_notifier.py` L348-375)". |
| AL-05 | CONFIRMED | OP:961 (`order_protocol = self._default_protocol`), OP:572/617 (default "LIMIT_TRIPLE"), `orders/full_entry_engine.py` L93-103 (`order_protocol or self._default_protocol`; any other value raises `ValueError`); OP:1881-1896, 2071-2086, 2156-2171 (no `else`). |
| AL-06 | CONFIRMED | OP:498-503 (`__slots__` without `strategy_obj`), OP:2174-2179, OP:2204-2208 (no `enabled` test), OP:2189 and 2213 (pre-fill `tgt_initial` / `sl_initial`), OP:2214-2221; `config/system_config.yaml` L642; `core/config_loader.py` L1687; `strategies/schema.py` L103-108; no committed strategy file sets `trailing_sl_*` (git grep: no hit); `main.py` L3061-3087 passes no `breakeven_manager`. KNOWN DEFECT reading for (i): see A.2.2. |
| AL-07 | CONFIRMED, one correction to the KNOWN DEFECT statement | Facts confirmed: OM:148-171 (docstring L150 "Persist the broker-reported status snapshot"), OM:736-752 (unconditional status, quantity, price), MON:989-1012 (final figures only in `OrderFilled`). CORRECTED: "KNOWN DEFECT not considered on A10's side: the writer works as designed" contradicts the approved A03 R-04, whose condition (a) names the OMgr10 subscriber as the mechanism that fails and whose Owner field gives "A10 (the writer)". Corrected, after the A04 MO-04 precedent (A04 AUDIT L381, L4226): "A03 R-04's KNOWN DEFECT (provisional) is carried on A10's side (the writer) as A03 records it; it is not counted as a new A10 KNOWN DEFECT." AL.6's "KNOWN DEFECT not considered" line to read the same. Result (ISSUE, with MATCH parts) unchanged. |
| AL-08 | CONFIRMED, two precisions | (1) Condition (c): the 0.0 requires a PARTIAL poll (a broker status string whose return is not established, A04 P06-S276) whose average is falsy (MON:765, 895-897); the "direct-route cancel" alternative is not independent, since a direct-route event carries `None`, and so 0.0 at OP:2024, only when the stored average is not positive (MON:1324-1326). "(c) not established" stands. (2) Severity line: "which follow a failed R3 cancel" is inexact: a refused R3 cancel untracks the order (MON:931-939), so no direct route follows it; the direct routes meet a stored fill only when the entry stayed watched after its first PARTIAL (the R3 cancel raised, A04 MO-13; or the R3 publish raised, P3-S062 R4 note, A04 MO-26). "Latent" unchanged. |
| AL-09 | CORRECTED (narrowed to one text) | NOT SUPPORTED as meaning-changing: the rehydrate docstring's "broker-order-id-keyed _fill_map" (OP:780). The same docstring states at OP:784-788 that the original key is the ord_-prefixed internal id and that the broker id is the post-restart synthetic key; read whole, the phrase describes the post-restart lookup (wording only; not raised). The FIX-028 text stands: its "on final failure, trigger soft_kill (not hard_kill)" (OP:1802-1804) conflicts with OP-NS5 (OP:141-160), whose update of 22-Jul-2026 keeps `hard_kill` (Rama, Decision 7): a later-dated source on the same behaviour; whether the protective methods retry is inside A11's code (pointer). Corrected title: "The FIX-028 docstring states a retry and a soft_kill for exit-placement failure, against OP-NS5's later-dated hard_kill (ISSUE (minor))". |
| AL-10 | CONFIRMED | Add as HISTORICAL context for point 1 only: IA26 L1548 and L1693 ("no PARTIAL has ever been observed" live; not admitted runtime evidence). |
| AL-11 | CONFIRMED | OM constructed with the bus at `main.py` L3046-3049 before OrderPlacer (L3061); subscribers appended in order (EV:263-295). |
| AL-12 | CONFIRMED (facts); handoff text CORRECTED | OP:1849→1866, 2040→2057, 2118→2139; OP:1065 writes 'PENDING'. The handoff wording is corrected in A.2.5. |
| AL-13 | CONFIRMED | OP:1809-1912. |
| AL-14 | CORRECTED (sources); result unchanged | Source added for "PENDING while working": FIX-071 Part A, OP:1061-1063 ("Transition trade to PENDING before broker call"); none of the cited sources states it. The other side recorded: texts in other topics' files describe the placed-but-unfilled status as PENDING_FILL (`core/state_store.py` L630-631, L641-642; `capital/fund_manager.py` L1565-1569); they define their own counts and state nothing about what A10 writes, and the inconsistency is already counted on the readers' side (A03 P-07, ISSUE; A09 RE-11), not re-counted. MATCH (A10 side) stands. See A.2.8. |
| AL-15 | CONFIRMED | See A.2.8 (the sources state the behaviour). |
| AL-16 | CONFIRMED | P3-S062 to P3-S064, P3-S067 re-read at MON:530-590, 794-867, 883-978, 1074-1126, 1128-1207. |
| AL-17 | CONFIRMED | OM:473-476 (`fetch_one`, no ORDER BY). |
| AL-18 | CONFIRMED | See A.2.8. |
| AL-19 | CONFIRMED, basis precision | A10-AP-36's NOT CONFIRMED is right (A.2.7). Precision: "EXITING trades have no fill-map entry for these callers (P3-S015)": P3-S015 covers only the timeout route. Basis (FACT, A13's file read as interface): the hard-kill flatten marks EXITING only rows with a non-zero `trades.qty_filled` (`capital/kill_switch.py` L1734-1739), which A10 writes only after popping the entry (OP:2098-2100, 2139-2144); a row whose quantity another component wrote while A10's entry was still mapped is outside A10's files (A12, A13). |
| AL-20 | IN PROGRESS | |


## B. Dispositions (script check against the manifest)

STATUS: DONE

Script (read only the draft and the manifest; kept outside the fieldwork folder and not retained, D-17): the manifest rows
with part = AL against the first cell of every disposition row in draft section AL.2 (AL.2.1 to AL.2.3), each item
matched in both forms ("A04 CS-10" and "CS-10 (A04)").

| Check | Result |
|---|---|
| Manifest rows with part = AL | 55 (13 AP, 4 U, 38 INH) |
| Disposition rows in AL.2 | 55 |
| Missing | none |
| Disposed more than once | none |
| Extra rows (not an AL item) | none |
| Another part's item disposed as a row here | none |
| Records cited in AL.2 that are not defined | none |
| Record IDs defined (headings and MATCH rows) | AL-01 to AL-20, each exactly once, contiguous; no ID above AL-20 anywhere in the draft |
| Record defined but cited by no AL.2 row | AL-13 only (a component record of STUDY 5.2, as AL.6 states) |
| Inherited items by disposition type | 35 by an AL record (A02 T-14, A07 XS-19 and A09 FL-02 also with a pointer to part AS or AE); 2 pointers (A04 CS-08 to part AX; A04 CG-02 to A11 under D-49); 1 inline (A03 R-06) |
| Document 04 section 5.4 fields in AL-01 to AL-10 (script over the eleven bold field names) | all present in all ten |
| MATCH rows AL-11 to AL-20 | short-form table with the same fields (area and flow; intended behaviour and source; code path and behaviour; evidence; result, categories, owner, cross-reference); classification stated by the table's preamble (FACT unless marked) |

Result: PASS. Every allocated item is disposed exactly once and the totals in draft AL.6 (55; 35 / 2 / 1; 20 IDs)
reconcile. The correctness of individual dispositions is ruled in section A.

## C. Intent-source re-check (Document 04 section 5.1 families; environment variables by key, NAME only)

STATUS: IN PROGRESS

## D. Missed issues (AL-M01 onward)

STATUS: IN PROGRESS

## E. Summary

STATUS: IN PROGRESS
