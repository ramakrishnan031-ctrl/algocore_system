# A11 AUDIT — PART AU1 (HANDOFF RECEIPT AND FIRST PROTECTION) — CHECKER'S CHECK (Round 2)

- Part: AU1 (record prefix FP). Round 2 (AUDIT checker run). Role: checker (fresh, read-only).
- Draft checked: /home/user/a11_audit_fieldwork/AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md, SHA-256 at checker start
  746fd9847deb6c56fe4e5efa42100717db4912ef765c8498c51690a20e207704 (MATCH with the pinned value).
- Baseline (legacy, DEAD / REFERENCE ONLY): trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf).
- Project records: algocore_system main at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631).
- Started: 13-Dec-2026 21:00 IST. Governing briefs: BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md, BRIEF_AU1.md, BRIEF_AU1_CHECK.md.

## Section A — Record verdicts
STATUS: IN PROGRESS

Method: every cited file:line of each record opened at 970aabf (legacy clone, static reading only; every `git grep`
with the D-07 exclusions) and every cited intent source opened; A04/A10/A13 contracts checked only as cited. Line
numbers below are the checker's own reading at 970aabf. "Result unchanged" means the record's result word and
classification stand.

| ID | Verdict | Note (file:line at 970aabf; for CORRECTED the exact change) |
|---|---|---|
| FP-01 | CORRECTED (result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Route, catch and selects verified: LIM SL call L381-391, empty-id test L410-414, TGT call L465-474, only `except BrokerError` at L475; OP `except Exception` L2909, `_is_ltp_validation_error` L3330-3359 (tests only BrokerError/OrderRejectedError instances, L3345), CRITICAL L2922-2938, emergency exit L2940-2943 whose first step `_cancel_trade_resting_exits` (call L3879; body L3831-3858) selects orders rows only, hard kill L2944; kill_switch.py `_cancel_trade_resting_exits` L1598-1669 selects from the orders table. Changes: (1) the intent cite "OP L2850-2857" for AU1-IS-005 is short: "place_deferred_exits raises BrokerError → position is live with NO SL" is at OP L2852-2853 and "TGT succeeded after SL failure is not possible ... If the protocol raises, either nothing or only SL is placed" is at OP L2857-2859; read L2850-2859. (2) Condition (c)'s "the code says it handles the case (OP L2856-2857)" should cite OP L2857-2859 (L2856 is "we are inside an event handler; the reconciler is the backstop."). (3) Precision to "the SL's ids are lost with its frame": the SL broker id survives only in LIM's INFO log `limit_triple.sl_placed` (LIM L416-426); the CRITICAL that names `sl_still_standing` (LIM L476-488) is not reached on this route. Severity basis ("latent": a 0.0 fill on a SHORT entry without band data is a server answer outside the established ones) holds; "not minor" holds (detection of an orphaned protective order, recovery). Depends on: none is right (see G-12). A BrokerTimeoutError at the TGT is a BrokerError and is caught at LIM L475; it is outside FP-01 and is proposed FP-40. |
| FP-02 | CONFIRMED | Adapter live path: `self._rl.acquire` at broker/zerodha_adapter.py L622, before the SDK `try` at L638 and after the OSM PENDING registration at L605-606; broker/rate_limiter.py L236-244 raises RateLimitAbortedError (raise at L239) when `shutdown_event.wait` returns true; core/exceptions.py L284 `class RateLimitAbortedError(TradingSystemError)` (not a BrokerError, L158), so LIM L475 does not catch it; quotes of L288-292 exact ("This allows graceful shutdown" is a prefix of L289-290's sentence); A04 RTR L101 cited as A04's. Labels, latent basis (an entry fill handled while the shutdown event is set), "Depends on: P7-S132 (OPEN FOR RAMA)" with no answer, owner or relabelling: right. |
| FP-03 | CONFIRMED | OP L2554-2658 verified line by line: `-> None` L2557; docstring L2558-2565 ("Does NOT emergency-exit or HARD_KILL — a missing TGT is an opportunity cost"); CRITICAL L2567-2577 with "NOT escalating" at L2575; resolver None L2578-2583 (hard kill L2579, no cancel); `resolve` L2584; insert L2599-2600; persist failure L2601-2612 (cancel with reason L2608-2610, kill L2611); flag L2619-2629 (WARNING on failure L2626); fill map and track L2631-2652; track failure L2653-2658 (CRITICAL only). Caller OP L2961-2975: verdict "TGT unplaced (SL standing; TGT retry queued)" written at L2970-2972 after the helper on every route; comment L2966-2968 quoted exactly. LIM L452-463 logs the NOCIL route at WARNING (L453) and L475-502 logs target failures CRITICAL "NOT escalating". OM L272-287. KNOWN DEFECT analysis ((c) fails for route (i): resolver wired at main.py L2349 and L3070; not established for (ii)) and severity (route (i) latent; route (ii) no severity word; not minor) hold. |
| FP-04 | CORRECTED (result unchanged: ISSUE with MATCH parts) | Reads, tolerance and unused flag verified: read OP L4248-4255 (OM L763-769 ORDER BY placed_at), `_live` L4257-4262, SL check L4270-4298, TGT check L4300-4324, `tgt_ok` set at L4301, L4305, L4310, L4321, L4324 and never read, verdict L4326-4332, alert severity from `sl_ok` (L4359), tolerance `max(0.05, abs(intended) * 0.002)` L4192; adapter snap after validation (broker/zerodha_adapter.py L560-562 then L567-569; PlacedOrder L669-682 carries the snapped values; LIM keeps only ids, L410, L492, L504-525). Changes: (1) the severity paragraph of the docstring is OP L4243-4246, not "L4244-4247"; (2) the SL limit's tick rounding is orders/price_math.py L208-213, not "L209-214" (L214 is `else:`); (3) incomplete statement "on the first placement it can detect only another non-terminal row of the same leg read first, or a quantity difference": the check also flags more than one live row of a leg as `DUPLICATE_SL` / `DUPLICATE_TGT` (OP L4278-4284, L4307-4310; comment "LAYER 4 (RAMCOIND fix, 25-Jun): >1 live SL = a same-path double place ... this is the cheap placement-time guard"), a further MATCH part and an uncited intent source (AU1C-IS-008); (4) a failed read logs ERROR and returns with no verdict written (OP L4250-4255), a route the record does not list among "routes with no after-check". KNOWN DEFECT ((b) fails) and "not minor" hold. |
| FP-05 | CORRECTED (result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Verified: resolver None OP L2979-2992 (comment L2980-2982; kill L2988), CO L3223-3233 (kill L3229), SL-only L2578-2583; `resolve` at OP L2994, L3235, L2584, each outside any `try`; the six handler calls (OP L1882, L1890, L2072, L2080, L2157, L2165) are not wrapped; core/events.py publish L300-345 runs sync handlers in the caller's thread, collects errors and raises EventDispatchError at L338-345. Changes: (1) the AU1-IS-005 sentence "Persist/track failures AFTER broker ack: cancel the broker orders best-effort, hard_kill, do not re-raise" is at OP L2860-2861, not "L2858-2860" (L2858-2859 is the "only SL" sentence); (2) the comment cited as "OP L2980-2983" is L2980-2982 (L2983 opens the log call); (3) broker/product_resolver.py `resolve` (L95) raises ValueError for an intent outside the four AND ProductNotSupportedError when the broker is not mapped or the code is empty (docstring L106-109); the record names ValueError only. The INTERPRETATION (the same resolver resolved the same intent in `_persist_entry_orders`, OP L4661) covers both classes, so (c) still fails and the latent basis holds. |

## Section B — Disposition verdicts (slice lines), E-ID and FH outcome check
STATUS: IN PROGRESS

## Section C — Proposed new records and missed items
STATUS: IN PROGRESS

## Section D — Intent-source re-search (level 2)
STATUS: IN PROGRESS

## Section E — Inherited and added-side items check
STATUS: IN PROGRESS

## Section F — Writer's sections 5 to 12; recomputed totals
STATUS: IN PROGRESS

## Section G — Open points of the checker brief
STATUS: IN PROGRESS

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: IN PROGRESS

## Section I — Records observations (not counted; nothing changed)
STATUS: IN PROGRESS
