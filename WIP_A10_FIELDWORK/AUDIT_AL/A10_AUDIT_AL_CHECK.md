# A10 AUDIT — PART AL CHECK (checker; Round 4)

Draft checked: AUDIT_AL/A10_AUDIT_AL_DRAFT.md (369 lines), SHA-256 at start
be8a68df1ea39a703fe521bece15de5e50da19d353f561d20d53662f5f60172b; writer's log AUDIT_AL/PROGRESS_LOG.md.
Check started: 09-Dec-2026 18:25 IST. Baselines: legacy 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read only, never run);
algocore_system 2a4391357ff594a36077670da774dae2d0ade8be (read only).
Checker role: tools/BRIEF_AUDIT_COMMON.md "Checker role"; tools/BRIEF_CHECK_COMMON.md; AUDIT_AL/BRIEF_AUDIT_AL.md with
the correction that A04 CG-02 is allocated to part AL (A11 pointer, explained; D-49).

## A. Verdicts (AL-01 to AL-20; inline and pointer dispositions)

STATUS: DONE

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
| AL-07 | CORRECTED (KNOWN DEFECT statement; facts confirmed) | Facts confirmed: OM:148-171 (docstring L150 "Persist the broker-reported status snapshot"), OM:736-752 (unconditional status, quantity, price), MON:989-1012 (final figures only in `OrderFilled`). CORRECTED: "KNOWN DEFECT not considered on A10's side: the writer works as designed" contradicts the approved A03 R-04, whose condition (a) names the OMgr10 subscriber as the mechanism that fails and whose Owner field gives "A10 (the writer)". Corrected, after the A04 MO-04 precedent (A04 AUDIT L381, L4226): "A03 R-04's KNOWN DEFECT (provisional) is carried on A10's side (the writer) as A03 records it; it is not counted as a new A10 KNOWN DEFECT." AL.6's "KNOWN DEFECT not considered" line to read the same. Result (ISSUE, with MATCH parts) unchanged. |
| AL-08 | CORRECTED (two precisions; one extension; result unchanged) | Extension (FACT; caller side under carve-out (ii)): the 0.0 also reaches a gate through the stored price: `retry_tgt_for_trade` reads `entry_price = float(trade["entry_actual_price"] or 0.0)` (OP:2706) and passes it as `entry_fill` to the target-retry clamp (OP:2739 → OPL:560; P3A-S011, P3A-S012, P3A-S018), so a stored 0.0 (this record) or a NULL left by a failed record (AL-15) arrives there as 0.0; the target computation itself is skipped by the caller's `entry_price > 0` guard (OP:2714) and `tgt_initial` is used. OPL:281-282 states "0.0 -> fail open, no polarity check" for the same gate; what the clamp does with 0.0 is A09's. Same latent ISSUE, not a new record. (1) Condition (c): the 0.0 requires a PARTIAL poll (a broker status string whose return is not established, A04 P06-S276) whose average is falsy (MON:765, 895-897); the "direct-route cancel" alternative is not independent, since a direct-route event carries `None`, and so 0.0 at OP:2024, only when the stored average is not positive (MON:1324-1326). "(c) not established" stands. (2) Severity line: "which follow a failed R3 cancel" is inexact: a refused R3 cancel untracks the order (MON:931-939), so no direct route follows it; the direct routes meet a stored fill only when the entry stayed watched after its first PARTIAL (the R3 cancel raised, A04 MO-13; or the R3 publish raised, P3-S062 R4 note, A04 MO-26). "Latent" unchanged. |
| AL-09 | CORRECTED (narrowed to one text) | NOT SUPPORTED as meaning-changing: the rehydrate docstring's "broker-order-id-keyed _fill_map" (OP:780). The same docstring states at OP:784-788 that the original key is the ord_-prefixed internal id and that the broker id is the post-restart synthetic key; read whole, the phrase describes the post-restart lookup (wording only; not raised). The FIX-028 text stands: its "on final failure, trigger soft_kill (not hard_kill)" (OP:1802-1804) conflicts with OP-NS5 (OP:141-160), whose update of 22-Jul-2026 keeps `hard_kill` (Rama, Decision 7): a later-dated source on the same behaviour; whether the protective methods retry is inside A11's code (pointer). Corrected title: "The FIX-028 docstring states a retry and a soft_kill for exit-placement failure, against OP-NS5's later-dated hard_kill (ISSUE (minor))". |
| AL-10 | CONFIRMED | Add as HISTORICAL context for point 1 only: IA26 L1548 and L1693 ("no PARTIAL has ever been observed" live; not admitted runtime evidence). |
| AL-11 | CONFIRMED | OM constructed with the bus at `main.py` L3046-3049 before OrderPlacer (L3061); subscribers appended in order (EV:297-298). |
| AL-12 | CORRECTED (handoff text; facts confirmed) | OP:1849→1866, 2040→2057, 2118→2139; OP:1065 writes 'PENDING'. The handoff wording is corrected in A.2.5. |
| AL-13 | CONFIRMED | OP:1809-1912. |
| AL-14 | CORRECTED (sources); result unchanged | Source added for "PENDING while working": FIX-071 Part A, OP:1061-1063 ("Transition trade to PENDING before broker call"); none of the cited sources states it. The other side recorded: texts in other topics' files describe the placed-but-unfilled status as PENDING_FILL (`core/state_store.py` L630-631, L641-642; `capital/fund_manager.py` L1565-1569); they define their own counts and state nothing about what A10 writes, and the inconsistency is already counted on the readers' side (A03 P-07, ISSUE; A09 RE-11), not re-counted. MATCH (A10 side) stands. See A.2.8. |
| AL-15 | CONFIRMED | See A.2.8 (the sources state the behaviour). |
| AL-16 | CONFIRMED | P3-S062 to P3-S064, P3-S067 re-read at MON:530-590, 794-867, 883-978, 1074-1126, 1128-1207. |
| AL-17 | CONFIRMED | OM:473-476 (`fetch_one`, no ORDER BY). |
| AL-18 | CONFIRMED | See A.2.8. |
| AL-19 | CONFIRMED, basis precision | A10-AP-36's NOT CONFIRMED is right (A.2.7). Precision: "EXITING trades have no fill-map entry for these callers (P3-S015)": P3-S015 covers only the timeout route. Basis (FACT, A13's file read as interface): the hard-kill flatten marks EXITING only rows with a non-zero `trades.qty_filled` (`capital/kill_switch.py` L1734-1739), which A10 writes only after popping the entry (OP:2098-2100, 2139-2144); a row whose quantity another component wrote while A10's entry was still mapped is outside A10's files (A12, A13). |
| AL-20 | CONFIRMED (caller-side only; see A.2.4) | OP:2872-2879, 3166-3173, 3565-3572, 2706-2724; OP:4153-4178 (`_resolve_fill_rr`), OP:571/616 (`rr_ratio` 2.0, not passed by `main.py`); OPL:319-368 (precondition L323, `placeable` read L328 and L352), OPL:557-577 (L564); `orders/price_math.py` L256, L284-294 (signature defaults `tick`, `margin_pct`); `screening/hard_gate.py` L60-61. One caller input to add (FACT, carve-out (ii)): at the target retry the clamp's `entry_fill` is `float(trades.entry_actual_price or 0.0)` (OP:2706, 2739 → OPL:560; P3A-S011, P3A-S012, P3A-S018), i.e. 0.0 when the stored price is NULL (a failed record, AL-15) or 0.0 (AL-08); see AL-08's extension in A.2.2. |


### A.2 Rulings requested by the lead

#### A.2.1 AL-04 part (i): the PARTIAL FILL alert's missing `severity` — KNOWN DEFECT test, each condition independently

Verifications (all FACT at `970aabf`, static reading):
- The call: OP:1906-1910 calls `self._notifier.send(title=..., body=..., source_module="order_placer")`; no `severity`.
  Every other A10 notifier call passes one (OP:751, 1175, 1757, 1979, 2417, 4111, 4137, 4373, 4428; OP:4010-4012 uses
  `send_alert_recorded(..., severity="CRITICAL")`).
- The signature: `alerts/telegram_notifier.py` L348-356, `def send(self, severity: str, title: str, body: str,
  source_module: str, context=None, write_sentinel=True)`: `severity` positional-or-keyword with no default; no `*args`
  or `**kwargs`. No decorator on `send` (L344-347 are comments), no second `send` or class-level `send =` in the class, no
  `__getattr__`, `__getattribute__`, `__new__`, `__init_subclass__` or metaclass in the file; no subclass of
  `TelegramNotifier` anywhere in the repository (git grep, the four exclusions applied); no code rebinds `.send` or an
  OrderPlacer's `_notifier` (git grep for `._notifier =`, `.send =`, `setattr(..., "send")`: only each class's own
  constructor assignment).
- The wiring: `main.py` L42 imports `TelegramNotifier` from `alerts/telegram_notifier.py`; the only construction in
  `_main_locked` (L2193) is L2628-2642, at function-body level with no enclosing branch; the only `OrderPlacer(` is
  L3061-3087 in the same function, passing `notifier=notifier` (L3078); no assignment to `notifier` lies between them (the
  other assignment, L331, is in the separate boot-abort function). OrderPlacer stores it unwrapped (OP:634
  `self._notifier = notifier`). `kill_switch.set_notifier` (L2648) and `effect_telemetry.assert_composition` (L4244;
  `core/effect_telemetry.py` L152-215, calls `send_critical` only) do not wrap or rebind it. The construction reads the bot
  token through the environment variable named by `alerts.telegram.bot_token_env` (L2629, `os.environ[...]`): if the
  variable were absent the boot would stop with `KeyError` before OrderPlacer exists, so in any run that reaches the
  handler the notifier is this `TelegramNotifier`. Argument binding precedes the body, so `telegram.enabled: false`
  (L375-382) does not prevent the error.
- The catch: the call sits inside `try:` (OP:1900); `except Exception as exc:` (OP:1911) catches `TypeError`; OP:1912 logs
  `self._log.error("order_placer: partial_fill notifier.send failed: %s", exc)` and the handler returns normally. As the
  writer says. (The body is built first, OP:1901-1905; a `None` price would raise `TypeError` in the f-string inside the
  same `try`; the monitor never sends `None` on this event, MON:1045.)
- No other sender: `OrderPartiallyTerminated` has one non-test subscriber, OP:697; the monitor holds no notifier (no
  `notifier` or `.send(` in `broker/order_monitor.py`); git grep for "PARTIAL FILL", "FIX-130" and "Item 16" in
  non-test code finds the alert only at OP:1898-1912. No other code sends the FIX-130 partial-fill alert.
- Tests: `tests/unit/test_fix130_partial_fill.py` exercises the monitor only (its header L1-8); no test reaches the
  placer's alert step. As the writer says.

The four conditions (A01 AUDIT section 1.6):
- (a) HOLDS: the code implements a mechanism for the case: the notifier call at OP:1906-1910.
- (b) HOLDS (INTERPRETATION, Python call semantics): with the wired notifier, binding a call that omits a required
  positional-or-keyword parameter raises `TypeError` for certain each time the step runs; no other notifier, wrapper,
  adapter, default or `**kwargs` path exists (verifications above).
- (c) NOT ESTABLISHED. First limb holds: the code says it handles the case (FIX-028 docstring OP:1788-1800; FIX-130
  comment OP:1898; the monitor's FIX-130 Option A, MON:891-892, 910-930). Second limb (the case can arise under the
  documented set-up) is not established: the step is reached only through `OrderPartiallyTerminated` for an in-session
  ENTRY with a fill-map entry; the monitor publishes that event only when `entry.filled_qty > 0` (MON:1033), and
  `entry.filled_qty` is assigned only in `_handle_partial` (MON:895-897; its only other value is the default 0, MON:67),
  which runs only when the polled broker status is the literal "PARTIAL" (MON:86, 773-774). Whether the broker returns
  that string is UNKNOWN / NOT ESTABLISHED: the approved A04 AUDIT lists "which status strings the broker returned
  (transitional, PARTIAL, EXPIRED, SUBMITTED)" among the facts that need "the broker API documentation for the SDK
  version in use, or captured `order_history` responses" (A04 AUDIT L4239; P06-S276), and on the same dependency A04
  MO-02 gave "KNOWN DEFECT considered and not given: (c) not established" (A04 AUDIT L3795). The A09 AUDIT's approved
  working reading of (c) gives "(c) not established" for "a server answer ... whose form is not established" (A09 AUDIT
  L75). HISTORICAL only, not admitted runtime evidence: the legacy integrity audit records "no PARTIAL has ever been
  observed" over 205 entry fills (`docs/audit/integrity_audit_2026.md` L1548; also L1693). The writer's (c) ("a LIMIT
  entry partly filled at the broker; no non-committed option or input is needed") does not address this dependency; the
  monitor comment "These are the exact Zerodha order status strings as documented in the SDK" (MON:84) is a legacy
  claim that A04 had and did not accept as establishing the broker's vocabulary.
- (d) HOLDS: no intent source found accepts the suppression; FIX-130 Item 16 states the alert (comment OP:1898; and the
  commit message as the approved A04 AUDIT quotes it, commit `0cc0009`, 2026-05-30: "ENTRY leg cancelled immediately on
  first PARTIAL; Telegram alert", A04 MO-13 at L3945); the notifier contract requires a tier (L357-363); added sources
  (section C): the locked principle `fail_fast_no_silent` (LD L434-437) and the legacy record of the same missing-argument
  pattern at another site as "a lost circuit-breaker ALERT" with a "one-line fix queued" (`docs/SYSTEM_MAP.md` L1409,
  HISTORICAL).

Ruling: I do NOT agree that the KNOWN DEFECT should be given. Corrected classification for AL-04 part (i): "ISSUE.
FACT; INTERPRETATION. KNOWN DEFECT considered and not given: (a), (b) and (d) hold; (c) not established: the alert step
is reached only after a broker status 'PARTIAL', whose return under the documented set-up is not established (A04
P06-S276; A04 MO-02's precedent; A09 AUDIT section 1.6 reading of (c))." The ISSUE stands with no severity word (the
alert is lost whenever the step runs; occurrence UNKNOWN). For ChatGPT's review, the writer's reading is recorded: if the
broker's return of "PARTIAL" were treated as an ordinary case of the documented set-up, all four conditions would hold;
on the A04 and A09 readings (c) is not established. AL.6 then shows KNOWN DEFECT given 0 and "considered and not given"
5 (adding AL-04 (i)); the ISSUE count (9) is unchanged.

#### A.2.2 The four considered-not-given readings (and AL-08's extension)

| Record | Writer's reading | Ruling |
|---|---|---|
| AL-01 (d) | (a), (b), (c) hold; (d) fails: the outcome agrees with the comment's action and with the rehydrate docstring's choice | CONFIRMED. The rehydrate docstring states the choice not to route post-restart ENTRY events (OP:790-794: re-entering ENTRY rows "would route post-restart fills to _handle_entry_fill, which would call commit_to_used with an unknown reservation_id"), so at least one intent source agrees with the drop and (d) fails. With part (i) narrowed to the restart route (A.1), the reading is, if anything, firmer. No KNOWN DEFECT. |
| AL-02 (b) | (a) holds; (b) fails: the outcome is wrong only if the order is live or later fills | CONFIRMED. A refused cancel (MON:1107-1126) can meet an order already ended at the broker; release and FAILED are then not wrong, so the actions do not fail for certain. The alert's "Broker rejected" text is false on this route, but a text is not a failing mechanism (A01 AUDIT section 1.6: a comment mismatch is an ISSUE). No KNOWN DEFECT. |
| AL-06 (i) (c) | (a), (b) hold; (c) fails: no strategy sets `trailing_sl_enabled`; `main.py` passes no manager, "None = disabled" | CONFIRMED. No committed strategy file sets any `trailing_sl_*` field (git grep: none); `main.py` L3061-3087 passes no `breakeven_manager` (default None, OP:577, 622). The A09 AUDIT's reading gives "(c) fails" for "a wiring that the documented set-up does not produce" (A09 AUDIT L75, RE-08 parts (2), (3)). No KNOWN DEFECT. |
| AL-08 (c) | (a), (b) hold; (c) not established (broker history) | CONFIRMED, with the precision in A.1 (both routes need a PARTIAL poll whose average is falsy; the direct-route alternative is not independent). The same broker-answer dependency (A04 P06-S276) applies; consistent with A.2.1. No KNOWN DEFECT. |

#### A.2.3 A04 CG-02 in AL.2.3 (A11 pointer, explained; D-49)

CONFIRMED. (1) Owner text: the draft's quotation "A04 (the calculator's contract); A10 (the normal exit path's 0.0
default and the gross P&L against it)." is identical, character for character, to the A04 AUDIT at L4752 (block CG-02,
L4742-4755) and to the committed map row 61 (evidence file `A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md` L117, and its D-49
table row L283: "| 61 | CG-02 | A04 | A04_AUDIT_2026-11-13.md L4752 | P5-S006 |"). (2) Handoff point P5-S006: the
dispatcher `_on_order_filled` (OP:1767-1786) sends ENTRY legs to `_handle_entry_fill` (L1783-1784) and every other leg to
`_handle_exit_fill` (L1785-1786); the CG-02 code (OP:2323 `float(trade_row.get("entry_actual_price") or 0.0)`; OM:588-593)
lies below that point, in exit work that D-48 B2 and Q1 give to A11. (3) Nothing in the draft audits A11 code for CG-02.
(4) Not counted twice: AL-08 cites CG-02 only as a cross-reference ("an A11 pointer under D-49 ... its entry-side fact
cites this record"); AL-15 names it in its owner cell as "CG-02 unchanged; disposed as an A11 pointer under D-49 in
AL.2.3"; neither counts it, and AL.6 counts CG-02 among the two pointers that count nothing. The entry-side fact quoted
(`trades.entry_actual_price` set only by `record_entry_fill`, OM:409-421; NULL after a failed record; 0.0 when 0.0 is
passed) is right (P3-S076). The correction to the lead's brief (CG-02 in AL, ten D-49 items in AX) is applied
consistently in AL.1.1, AL.2.3, AL.5 and AL.6.

#### A.2.4 AL-20 and what AE-11 (ii) relies on

CONFIRMED: every AL-20 statement and the AL.5 paragraph for AE-11 (ii) are caller-side facts within D-49 carve-out (ii)
("the inputs passed, the result returned and how the caller uses it (including whether `placeable` is read), and the
caller sequence and handoff") and D-44 P4 ("A10 owns the post-fill use and the caller sequence"): the inputs of the four
`calc_tgt_price` calls (OP:2872-2879, 3166-3173, 3565-3572, 2715-2722), the ratio resolution (OP:4153-4178), the result's
use (log, `tgt_price`, `intended_tgt`, no write-back; P3A-S006 to S009), the caller's absent checks, the clamp
precondition, the three reads of `placeable` and the argument lists (no margin, no tick, so the signature defaults apply,
`orders/price_math.py` L292-293). No formula, clamp internal, protocol internal or retry implementation is described;
`DEFAULT_CIRCUIT_MARGIN_PCT` and formula A against B are left to A09 (PD-02, PD-10; Rama OPEN, A09-23). AE-11 (ii) can rely
on AL.5's account, with two precisions: (1) "the caller makes no R:R or minimum-ratio test" rests on the code (OP:2863-2907
contains no ratio test), P3A-S008 covering only sign, finiteness, side and rounding; (2) "the target sent is not the
signal-time target that the R:R gate tested" means a separate computation from the fill (OP:2872-2879) whose value equals
the gate-tested target only when the fill price, the carried stop and the ratio reproduce it; the gate tests the
placement-time target (OP:933-958, AE-11). Add the target-retry input of A.1 (AL-20 row).

#### A.2.5 The PENDING handoff (`core/state_store.py` L635, L654, L706, L734-736 against OP:1064-1071)

Facts CONFIRMED: OP:1065 writes 'PENDING' before the broker call (FIX-071 Part A, comment OP:1061-1063; failure logged,
L1066-1071, leaving 'PENDING_FILL' from `create_trade`, OMgr2 L12-13); `count_in_flight_orders` counts 'PENDING_FILL' only
(L635); `count_active_positions` and `get_active_positions_with_identity` count OPEN, PARTIAL, PENDING_FILL (L654, L706);
`_EXECUTED_TRADE_STATUSES` is PENDING_FILL, OPEN, PARTIAL, EXITING, CLOSED, CLOSED_MANUAL (L734-736). None includes 'PENDING'.
Readers: `capital/risk_engine.py` L303-306 (A09's) and `allocation/portfolio_allocator.py` (A18's, as the A09 AUDIT's handoff row L2100 records).
Owners CONFIRMED as A03 (the sets, `core/state_store.py`) and A09 (their use in the caps), with two corrections to the
handoff text (AL.5 rows A03 and A09; AL-12's result cell):
1. Part of the fact is already recorded: A03 P-07 ("The 'active' trade set excludes EXITING, PENDING and
   UNKNOWN_IN_FLIGHT, although its docstring claims all live exposure", A03 AUDIT L1660) and its A09 side RE-11 (whose
   point (c) leaves "whether a PENDING trade holds a live reservation" to A10 and A12, A09 AUDIT L1968-1976). What is new
   from A10's side: (a) the executed set (L734-736), which A03 P-17 records as MATCH against FIX-181's text (A03 AUDIT
   L1773), also omits 'PENDING', although FIX-181's comment counts a trade that "reached the broker as a live (or
   live-bound) position" (L729-733); (b) A09 RE-28's analysis takes a committed-but-not-yet-OPEN row to be PENDING_FILL
   (A09 AUDIT L2045-2051), while A10 leaves it 'PENDING'. The handoff should name A03 P-07 and P-17 and A09 RE-11 and
   RE-28; A03 P-13 (the lock and write-order UNKNOWN) is not the record that bears on the sets.
2. "the commit-to-OPEN window and the whole working stage are seen only through the reservation term" is wrong for the
   window: `commit_to_used` pops the reservation (`capital/fund_manager.py` L2206, `_apply_commit`; A09 RE-28's code path
   says the same), so between the commit and the OPEN write a 'PENDING' trade is counted by neither the floors nor the
   reservation term; the same holds for a trade left 'PENDING' after a committed but failed record (AL-15) for the rest of
   the session. Only the working stage (reservation held) is seen through the reservation term. AL-12's "(or 'PENDING_FILL'
   only if the FIX-071 write failed), a status the floors do not count": the floors do count PENDING_FILL; only 'PENDING'
   is uncounted.
Left unclassified on A10's side: CORRECT. A10 writes 'PENDING' as its own FIX-071 text states; the sets and the
docstrings that presume PENDING_FILL for a placed entry (L630-631, L641-642; `capital/fund_manager.py` L1565-1569) are
other topics' texts about their own counts; the inconsistency is counted on the readers' side (A03 P-07) and the new parts
go to A03 and A09 by handoff. No inherited record is changed.

#### A.2.6 A04 CS-08: pointer to part AX

CONFIRMED. A04 CS-08's Owner field gives A10 "the queue and the trade status" (A04 AUDIT block CS-08) and asks A10 and
A12 to re-examine the four conditions. AX-01 part (iv) holds the wiring fact (the queue's only reader runs behind the
reconciler's placer gate, OR L844-845, which `main.py` L3124-3139 never satisfies) and AX-01's "Result" holds A10's
re-examination of (a) to (d); the trade-status side is AS-31's (cited by AX-01 (iii)); the AX draft states the
count-once arrangement (AX.5 row "Part AL": "A04 CS-08 (allocated to AL) and AX-01 (iv) hold the same wiring fact: count
once"). CS-08's G5b fallback to the placer's private `_fill_map` (OR L3449-3465) is A12's read of A10's attribute,
unreached on the committed wiring (P3-M04); it gives no A10-side finding to count. The wiring fact is counted once. At
assembly the pointer should name "AX-01 (iv)" (the draft says "part AX's record for A10-AP-24").

#### A.2.7 A10-AP-36: the claimed conflict with OMgr4

CONFIRMED (NOT CONFIRMED as a difference). OMgr4 (OM:17-19) names `status=OPEN, entry_actual_price, entry_time,
qty_filled in one transaction`; the first UPDATE (OM:409-421) writes exactly those four (with `updated_at`) in one
`transaction()`; the latency columns are written afterwards in a second, best-effort transaction (OM:487-495), which the
method's own docstring announces (OM:404-406: "also computes and stores signal-to-fill latency metrics ... best-effort").
OMgr4 does not name the latency columns, so the second transaction does not contradict it. The latency definitions name
local columns (OM:438-440; `core/schema.sql` L186-188), as AL-19 says.

#### A.2.8 A10-AP-28, AP-29, AP-39 given as MATCH: do the cited sources state the behaviour?

- A10-AP-28 (AL-14): partly. FIX-017 (OP:1922-1924) states release and FAILED for every zero-fill terminal status; LD
  P11b (L327) states FAILED on timeout; FIX-028 (OP:1799) states OPEN after a partial termination; M14 OM5 maps a broker
  rejection to FAILED. None of the cited sources states "PENDING while working"; FIX-071 Part A does (OP:1061-1063). CORRECTED
  in A.1 (source added; the readers' PENDING_FILL texts recorded as the other side, counted in A03 P-07 / A09 RE-11). MATCH
  stands.
- A10-AP-29 (AL-15): yes. The handler docstring (OP:2093-2096) and the BL-4 comment (OP:2129-2135) state the continuation
  on the full-fill path ("logged but not re-raised", "DB recording of the fill still proceeds"); OP-NS3 (OP:125-130) states
  that both paths are symmetric ("fill → commit → record → place_exits"), which carries the same order to the partial and
  fallback paths (OP:1863 states only that the kill has fired). The locked principle LD L434-437 accepts a swallowed
  exception "explicitly handled with documented recovery", and the docstring documents the recovery (the reconciler). The
  comment's "nothing new can be placed" (OP:2134) is the open point the draft hands to A13 and A11. CONFIRMED.
- A10-AP-39 (AL-18): yes. OP:691-692 states the synchronous OrderFilled subscription; LD EV4 (L570-572) states that the bus
  invokes every subscriber within the publish call; OP-NS1 to NS3 (OP:116-130) and FIX-016 (OP:2152-2155) state the handoff
  point and order; OP-NS5 (OP:141-145) states that exit-placement failure must not be re-raised inside the event handler,
  which places the no-raise duty on the protective methods (A11). CONFIRMED.

### A.3 Inline and pointer dispositions; inherited rows

| Disposition | Verdict | Note |
|---|---|---|
| A03 R-06, inline FACT | CONFIRMED | OP:1948-1959 (non-ENTRY skip); OP:814-833 with the rehydration query `core/state_store.py` L1041-1078 (status filter only, no leg or date filter): an OPEN marker row with leg EOD is re-inserted after a restart; CO activation off (OP:961, AS-01). |
| A04 CS-08, pointer to part AX | CONFIRMED | A.2.6. |
| A04 CG-02, A11 pointer (D-49) | CONFIRMED | A.2.3. |
| A02 T-14, further pointer to AS-01 | CONFIRMED | the protocol selection is AS-01's; the guard's A10 side is AL-06 (i). |
| A07 XS-19, further pointer to AS-01 | CONFIRMED | handlers branch on `fill_entry.order_protocol` (OP:1881, 2071, 2156), set from `place()`'s default (OP:961, 1596). |
| A09 FL-02, further pointer to AE-03 | CONFIRMED | no capital call on an OPEN or acceptance event (OP:1767-2240); the drift top-up is AE-03's. |

Inherited rows (38): the quoted classification, status and treatment of every row equals direction Revision 1 section 5
(script comparison of the quoted fields: 38 of 38 equal). The A10-side statements were re-read at the code; all are
CONFIRMED except where A.1 or A.2 corrects the record they point to (A04 MO-11 and MO-13 through AL-01 and AL-03's
precisions; A09 RE-28 through A.2.5's wording; A03 R-04 and A04 MO-04 through AL-07's KNOWN DEFECT wording). Checked
specifically: C36a and K-28 (OP:1746-1750 and 2204-2208: `enabled` read only for the ORDER PLACED wording); M-07 and M-08
(OP:693-700; the six unwrapped protective calls); P-06 (OP:1939; orders CHECK `core/schema.sql` L343-346 lacks REJECTED;
MON:783 maps REJECTED to FAILED; no EXPIRED mapping); P-09 and R-14 (OM:473-476); MO-02 and MO-03 (OP:1963, 1977); MO-11
(query with no date filter, L1074-1076); MO-14 (no cancel call in OP:1767-2240); MO-26 (pops at OP:1811, 1944); IN-02
(OP:2214-2221); RP-09, RP-16, PD-02, PD-06, PD-07, PD-10 (A.2.4); VO-12 (trigger `core/schema.sql` L291-300 refuses the
OPEN write on FAILED); FL-06 (pops OP:1811, 1944, 2100 before commits OP:1849, 2040, 2118); FL-07, FL-16, LR-05 (OP:1854-1878,
2045-2068, 2123-2150); GA-02 (OM:408, 417; OM:714).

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

STATUS: DONE

Families as Document 04 section 5.1 lists them: configuration (YAML, JSON, CSV, environment variables named by key);
documents (manuals, legacy technical records, README files); comments and docstrings; function and variable names; log and
alert texts; earlier records; Rama's statements. Each was re-searched independently for part AL's scope (STUDY section 5;
OP:1767-2240, the OM entry-lifecycle methods, the carve-out calls), with `git grep` and the four mandatory exclusions.
Intent (a source that states it) is kept apart from actual behaviour (the code). The writer's table (AL.1.3) is CONFIRMED
for what it lists; the additions below are sources it did not list. None changes a result except where section A says so.

| Family | Re-search (how) | Result |
|---|---|---|
| Configuration: YAML | `config/system_config.yaml` keys read in range and the B1 trigger keys: `grep -n -i "fill_timeout\|partial_fill\|force_close\|min_pending_rr\|smart_tgt"` | As the writer lists (L194, L641-646, L660, L739-740). The trigger comments ("cancel unfilled OPEN/SUBMITTED order after 60s"; "cancel stuck PARTIAL-fill entry orders"; "force-cancel all pending entries") state the A04 triggers only; none states what A10 holds when a cancel fails (supports AL-02, AL-03 "no source"). |
| Configuration: JSON, CSV | `git ls-files 'config/*.json'` (none outside the excluded token files); `config/accounts.csv` not opened (security exclusion) | No JSON or CSV key bears on the range. As the writer says. |
| Configuration: environment variables (by key, NAME only) | `git grep -n -E "os\.environ\|getenv\|environ\["` over OP, OM, OPL, `orders/full_entry_engine.py`, `core/events.py`, `broker/order_state_machine.py`; the notifier wiring in `main.py` | No A10 file reads an environment variable (as the writer says). ADDED for AL-04's wiring: `main.py` L2629 builds the notifier from the credential variable named by key `alerts.telegram.bot_token_env` (committed name TELEGRAM_BOT_TOKEN, `config/system_config.yaml` L388) and L2622 the channel variables named by `chat_id_env` (TELEGRAM_CHANNEL_PRIMARY, TELEGRAM_CHANNEL_SECONDARY, L416-419); names only, no value read. A missing token variable stops the boot (`os.environ[...]`, KeyError) before OrderPlacer exists. No variable changes the `send` signature. |
| Strategy files (YAML) | `config/strategies/*.yaml`: `order_protocol`, `smart_tgt_enabled`, `trailing_sl_*`, `tgt_method`, `tgt_risk_reward`; `strategies/schema.py` | As the writer lists, plus ADDED for AL-20: `strategies/schema.py` L95 (`tgt_risk_reward: float = 2.0`) and L229-233 (validator: "tgt_risk_reward must be > 0"); every one of the 16 committed files sets `tgt_method: "RISK_REWARD"` and `tgt_risk_reward: 1.5`, carried to the fill entry (`signals/signal_processor.py` L1459, L2265, L2560; OP:1606). So at the committed files the fill-time ratio is 1.5 and `_resolve_fill_rr`'s 2.0 fallback is reached only for a trade with no stored ratio (OP:4156-4164 docstring: "reconciler-recovered / pre-v35"). Useful to AE-11 (ii); no result changes. |
| Documents and legacy technical records | `docs/locked_decisions.yaml` (whole file for "fail_fast", "EV4", "P11b"); `docs/web_claude/03_audit_responses/*` for `notifier.send`; `docs/SYSTEM_MAP.md`, `docs/audit/*`, `docs/expected_alarms.md` for "PARTIAL", "severity", "orphan", "FAILED+orphan"; the project's copies `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/*` for fill-lifecycle terms | ADDED: (1) LD L434-437 `fail_fast_no_silent` (locked principle, scope "Every .py file"): "Every exception must either be logged with full traceback AND raised, OR explicitly handled with documented recovery. NO ... try/except/log/continue patterns that swallow errors" — bears on AL-04 (the `TypeError` swallowed with no documented recovery; supports (d)) and AL-15 (the commit/record swallow has its documented recovery, the reconciler: consistent with MATCH). (2) BL-14, `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` L2251-2320 (legacy pre-live audit): `notifier.send()` called with wrong parameter names makes alerts "silently fail" (`TypeError`, "silently eaten", L2092), rated BLOCKER, fix: `severity=` and `source_module=` at every call site, plus a signature regression test — states the call-site contract; supports AL-04 (d). (3) `docs/SYSTEM_MAP.md` L1409 (HISTORICAL): the same missing-`severity` `TypeError` at another call site recorded as "a lost circuit-breaker ALERT", "one-line fix queued" — supports AL-04 (d) and (b). (4) `docs/audit/integrity_audit_2026.md` L1548 and L1693 (HISTORICAL counts, not runtime evidence): "no PARTIAL has ever been observed" — context for AL-04 (c) and AL-10 point 1. (5) `docs/audit/full_system_audit_04july2026.md` L173 and `docs/audit/batch_classification_16jul2026.md` L139 (HISTORICAL descriptions, no intent): the R5 refused cancel "marks FAILED+orphan without re-checking whether the order just filled (backstop catches it)", rated LOW; in-memory-only `_fill_map` — describe AL-02 and AL-03's routes; no change. The legacy technical records' copies describe code only (P5-S069 stands). `docs/expected_alarms.md` lists no PARTIAL FILL alert. |
| Comments and docstrings | re-read OP:8-160, 476-536, 616-700, 773-839, 1061-1071, 1767-2240, 2825-2910, 4153-4178; OM:8-40, 148-171, 393-506, 726-752; OPL:270-370, 527-580; reader-side texts in `core/state_store.py` L618-756 and `capital/fund_manager.py` L1562-1576 | As the writer lists, plus ADDED: (1) FIX-071 Part A, OP:1061-1063 ("Transition trade to PENDING before broker call") — the source for "PENDING while working" (AL-14, A10-AP-28). (2) OP:784-788 (the rehydrate docstring's statement of the in-session ord_ key and the post-restart synthetic broker key) — decides AL-09's second text. (3) OP-NS3, OP:129-130 ("Post-NS1 both paths are symmetric: fill → commit → record → place_exits") — carries AL-15's continuation to the partial and fallback paths. (4) Other topics' texts that presume PENDING_FILL for a placed, unfilled entry: `core/state_store.py` L630-631, L641-642, and FIX-181's "live (or live-bound) position" (L729-733); `capital/fund_manager.py` L1565-1569 ("reserved-but-not-placed plus PENDING_FILL") — the other side of A.2.5 (handoff; counted by A03 P-07). (5) MON:84 ("These are the exact Zerodha order status strings as documented in the SDK", A04's file) — a legacy claim bearing on AL-04 (c), not accepted by A04 as establishing the vocabulary. |
| Function and variable names | handler, method and event names in range | As the writer says; nothing added. |
| Log and alert texts | OP alert bodies and log events in range; the notifier's tier text (L357-363) | As the writer says; nothing added. |
| Earlier records | the A01 to A09 AUDITs for the items cited by part AL; the Open Issues Register entries on RE-28 and PD-10 | ADDED: (1) A04 MO-13 (A04 AUDIT L3945) quoting the FIX-130 Item 16 commit message (`0cc0009`, 2026-05-30): "ENTRY leg cancelled immediately on first PARTIAL; Telegram alert" — the alert's dated intent (AL-04 (d)); the snapshot holds one commit, so the A04 quotation is the admissible form. (2) A04 AUDIT L4239 and MO-02 (L3787-3799): the broker's status vocabulary, PARTIAL included, not established; "(c) not established" on that dependency — decides AL-04 (c) and supports AL-08 (c). (3) A09 AUDIT section 1.6, L75: the working reading of (c) ("(c) not established" for a server answer whose form is not established; "(c) fails" for a wiring the documented set-up does not produce). (4) A03 P-07 (L1660), A03 P-17 (L1773), A09 RE-11 (L1968) and Open Issues Register A09-07 (Rama OPEN, 07-Dec-2026; its evidence describes RE-28's moment-of-fill and restart cases with PENDING_FILL rows) — the records the PENDING handoff must name (A.2.5). (5) A03 R-04's Owner field ("A10 (the writer)") and condition (a), and A04 MO-04's carrying of that KNOWN DEFECT (A04 AUDIT L381, L4226) — decide AL-07's KNOWN DEFECT wording. |
| Rama's statements | Decision Register at `2a43913` (D-44 P4, D-48, D-49) and the Open Issues Register: `grep -n -i "partial fill\|PARTIAL FILL\|severity\|'PENDING'"` | As the writer says: no recorded Rama statement on the fill lifecycle's statuses, alerts or partial-fill semantics; Rama's answers on A09-07 and A09-23 are OPEN. Nothing added. |

Separation of intent and actual behaviour: CONFIRMED throughout, with one note: in AL-04 (c) the writer cites the monitor's
FIX-130 Option A cancel (code) for the first limb ("the code itself ... says it handles"), which the rule allows; it does
not establish the second limb (A.2.1). No record uses code as an intent source for itself.


## D. Missed issues (AL-M01 onward)

STATUS: DONE

The draft covers every component of STUDY section 5 and every allocated item (section B); every STUDY point of evidence
section 12.2 maps to an allocated item (P3-S115 is A10-AP-26, part AX's; P3-S116 to S128 are A10-AP-27 to AP-39). No new
ISSUE, MATCH or UNKNOWN record is needed. Two in-scope facts are missing and are added here (no new count):

| ID | Missed item (FACT unless marked) | Where it belongs |
|---|---|---|
| AL-M01 | The 0.0 also reaches a protective gate through the stored price: `retry_tgt_for_trade` reads `entry_price = float(trade["entry_actual_price"] or 0.0)` (OP:2706) and passes it as `entry_fill` to the target-retry clamp (OP:2736-2740 → `orders/full_entry_engine.py` L213-235 → OPL:560-563; P3A-S011, P3A-S012, P3A-S018). A stored 0.0 (AL-08) or a NULL left by a failed `record_entry_fill` (AL-15) therefore arrives at that clamp as 0.0; the caller's `entry_price > 0` guard (OP:2714) skips only the target computation and falls back to `tgt_initial` (OP:2723-2724). OPL:281-282 states "0.0 -> fail open, no polarity check" for the same gate; what the clamp does with 0.0 is A09's (handoff). Caller-side fact within D-49 carve-out (ii). | AL-08 (extension of the same latent ISSUE; no new record) and AL-20's caller inputs; handoffs A09 and A11. |
| AL-M02 | The PENDING handoff omits the records it bears on and misstates the commit-to-OPEN window (A.2.5): the executed set (`core/state_store.py` L734-736), recorded by A03 P-17 as MATCH against FIX-181's "live (or live-bound) position" (L729-733), omits 'PENDING'; A09 RE-28's examples, and the evidence of Open Issues Register A09-07 put to Rama on 07-Dec-2026 (answered OPEN), take an in-flight or committed-not-yet-OPEN row to be PENDING_FILL, while A10 writes 'PENDING' (OP:1065); after the commit pops the reservation (`capital/fund_manager.py` L2206) such a row is counted by neither the floors nor the reservation term, and after a restart a 'PENDING' row whose reservation was lost is counted by no floor. A03 P-07 and A09 RE-11 already record PENDING's absence from the three-value active set. | AL.5 rows A03 and A09 and AL-12's result cell (handoff to A03: P-07, P-17; to A09: RE-11, RE-28, Open Issues A09-07); no A10 count; inherited records unchanged. |

Considered and not raised (no meaning-changing difference, or counted elsewhere): the status-change fallback's partial
branch sends no PARTIAL FILL alert (OP:2023-2087): the alert's dated intent is tied to the first-PARTIAL cancel path (the
FIX-130 Item 16 commit as A04 MO-13 quotes it), so no clear difference; `orders.filled_at` stays NULL for a partially
terminated entry (OM:155 sets it only on COMPLETE): a facet of AL-07's two records; the monitor's rehydrate docstring
(MON:390-398: re-watching "simply restores fill-polling"; "the reconciler remains the authoritative backstop") supports
AL-01's (d) reading; no further missing `severity` in A10's files (all nine other OP notifier calls pass one).


## E. Summary

STATUS: DONE

**Verdicts (section A).** Records AL-01 to AL-20: CONFIRMED 13 (AL-02, AL-03, AL-05, AL-06, AL-10, AL-11, AL-13, AL-15,
AL-16, AL-17, AL-18, AL-19, AL-20; AL-03 and AL-19 with a precision); CORRECTED 7 (AL-01 scope narrowed to the restart
route; AL-04 KNOWN DEFECT not given; AL-07 KNOWN DEFECT wording after A04 MO-04; AL-08 two precisions and one extension;
AL-09 narrowed to one text; AL-12 handoff wording; AL-14 source added); NOT SUPPORTED 0 as whole records (two parts inside
corrected records: AL-01's timeout-queue and lost-attempt routes; AL-09's rehydrate-key text); OUT OF SCOPE 0.
Inline and pointer dispositions: 6 of 6 CONFIRMED (A03 R-06 inline; A04 CS-08 to part AX; A04 CG-02 to A11 under D-49;
the further pointers of A02 T-14, A07 XS-19, A09 FL-02). AL.2.1 dispositions affected: A10-AP-27 (scope), AP-28 (source),
AP-32 (KNOWN DEFECT not given), AP-37 (one text, not two); the other 51 dispositions stand.

**Dispositions (section B).** PASS: 55 of 55 allocated items disposed exactly once; both ID forms matched; 20 record IDs
defined once; the 38 inherited rows' quoted classification, status and treatment equal direction Revision 1 section 5.

**Intent sources (section C).** Every Document 04 section 5.1 family re-searched; no A10 file reads an environment
variable; additions: LD L434-437 `fail_fast_no_silent`; BL-14 (legacy pre-live audit, the `notifier.send` call-site
contract); `docs/SYSTEM_MAP.md` L1409 (the same missing-`severity` defect elsewhere); A04 MO-13's quotation of the FIX-130
Item 16 commit ("Telegram alert"); A04 L4239 and MO-02 on the broker's status vocabulary; FIX-071 Part A (OP:1061-1063);
OP:784-788; OP-NS3's symmetry; the strategies' `tgt_risk_reward: 1.5` (schema L95, L229-233); the reader-side PENDING_FILL
texts. Intent and actual-behaviour evidence are kept apart in the draft.

**Missed items (section D).** AL-M01 (the stored 0.0 or NULL price reaching the target-retry clamp's `entry_fill`;
extension of AL-08) and AL-M02 (the PENDING handoff's missing records and window statement). No new count.

**Totals if the corrections are applied.** 20 IDs: ISSUE 9, UNKNOWN / NOT ESTABLISHED 1, MATCH 10 (unchanged). KNOWN DEFECT
given 0 (draft: 1); considered and not given 5 (AL-01, AL-02, AL-04 (i), AL-06 (i), AL-08); not considered 4 (AL-03,
AL-05, AL-06 (ii), AL-09); carried from A03 R-04 on A10's side, not a new KNOWN DEFECT, 1 (AL-07).

**Rulings asked for.**
1. AL-04 part (i): (a) holds; (b) holds (one `TelegramNotifier`, built unconditionally at `main.py` L2628 in
   `_main_locked` and passed at L3078; stored unwrapped at OP:634; `send` has a required `severity`, no default, no
   `**kwargs`, no decorator, subclass, wrapper or rebinding; the `TypeError` is caught at OP:1911 and logged at OP:1912;
   no other code sends the FIX-130 alert); (c) NOT ESTABLISHED (the step is reached only after a broker status "PARTIAL",
   whose return is not established: A04 L4239, P06-S276; A04 MO-02's precedent; A09 AUDIT section 1.6 reading); (d)
   holds. I do not agree that the KNOWN DEFECT should be given; the ISSUE stands. The writer's reading (all four hold) is
   recorded for ChatGPT's review.
2. The four considered-not-given readings (AL-01 (d), AL-02 (b), AL-06 (i) (c), AL-08 (c)): all CONFIRMED.
3. A04 CG-02: CONFIRMED (owner text verbatim against A04 L4752 and map row 61; handoff point P5-S006; counted nowhere in
   AL-08 or AL-15).
4. AL-20 and AE-11 (ii): CONFIRMED, caller-side only, within D-49 carve-out (ii) and D-44 P4; two precisions for AE-11 (ii)
   (the "no R:R test" rests on OP:2863-2907; the recomputed target is a separate computation, equal to the gate-tested
   value only by coincidence of inputs); at the committed files the fill-time ratio is 1.5.
5. The PENDING handoff: facts CONFIRMED; owners A03 and A09 CONFIRMED; correctly left unclassified on A10's side; wording
   CORRECTED (the commit-to-OPEN window is counted by neither term; name A03 P-07 and P-17, A09 RE-11 and RE-28, and Open
   Issues Register A09-07).
6. A04 CS-08: CONFIRMED; AX-01 part (iv) holds the wiring fact once, with A10's re-examination of the four conditions.
7. A10-AP-36: CONFIRMED (no conflict with OMgr4).
8. A10-AP-28: the cited sources state FAILED and OPEN but not "PENDING while working" (FIX-071 Part A does; source added);
   A10-AP-29 and AP-39: the cited sources state the behaviour.

**Open points for Claude.**
1. Decide AL-04 (i)'s KNOWN DEFECT at assembly (this check: not given, (c) not established; the writer: given). The
   progress-log line of 18:22 IST records Claude's confirmation of OP:1906-1910 against L348-351, which settles (a) and
   (b) only.
2. Apply AL-07's KNOWN DEFECT wording (A04 MO-04 precedent) and the AL.6 tallies above.
3. AL-M02 bears on Open Issues Register A09-07 (Rama answered OPEN on 07-Dec-2026 on a premise of PENDING_FILL rows) and
   on A03 P-17's MATCH; whether and how to put this to Rama through ChatGPT is for Claude (records unchanged; no
   reclassification here).
4. Assembly cross-references: name "AX-01 (iv)" in the CS-08 pointer; carry the AE-11 (ii) precisions; correct AL.5 row
   A01 ("arises on every run" → each time the step is reached).

Check finished: 09-Dec-2026, 18:57 IST. Draft unchanged
(SHA-256 at the end equal to the value at the start, verified before the final backup).

