# A11 AUDIT — PART AU1 (HANDOFF RECEIPT AND FIRST PROTECTION) — CHECKER'S CHECK (Round 2)

- Part: AU1 (record prefix FP). Round 2 (AUDIT checker run). Role: checker (fresh, read-only).
- Draft checked: /home/user/a11_audit_fieldwork/AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md, SHA-256 at checker start
  746fd9847deb6c56fe4e5efa42100717db4912ef765c8498c51690a20e207704 (MATCH with the pinned value).
- Baseline (legacy, DEAD / REFERENCE ONLY): trading-system-prod-snapshot at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (970aabf).
- Project records: algocore_system main at 5537631d1fcfc732617cc02c9da02064518fbf51 (5537631).
- Started: 13-Dec-2026 21:00 IST. Governing briefs: BRIEF_AUDIT_COMMON.md, BRIEF_AUDIT_CHECK_COMMON.md, BRIEF_AU1.md, BRIEF_AU1_CHECK.md.

## Section A — Record verdicts
STATUS: DONE (13-Dec-2026 21:30 IST)

Method: every cited file:line of each record opened at 970aabf (legacy clone, static reading only; every `git grep`
with the D-07 exclusions) and every cited intent source opened; A04/A10/A13 contracts checked only as cited. Line
numbers below are the checker's own reading at 970aabf. "Result unchanged" means the record's result word and
classification stand.

| ID | Verdict | Note (file:line at 970aabf; for CORRECTED the exact change) |
|---|---|---|
| FP-01 | CORRECTED (result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Route, catch and selects verified: LIM SL call L381-391, empty-id test L410-414, TGT call L465-474, only `except BrokerError` at L475; OP `except Exception` L2909, `_is_ltp_validation_error` L3330-3359 (tests only BrokerError/OrderRejectedError instances, L3345), CRITICAL L2922-2938, emergency exit L2940-2943 whose first step `_cancel_trade_resting_exits` (call L3879; body L3831-3858) selects orders rows only, hard kill L2944; kill_switch.py `_cancel_trade_resting_exits` L1598-1669 selects from the orders table. Changes: (1) the intent cite "OP L2850-2857" for AU1-IS-005 is short: "place_deferred_exits raises BrokerError → position is live with NO SL" is at OP L2852-2853 and "TGT succeeded after SL failure is not possible ... If the protocol raises, either nothing or only SL is placed" is at OP L2857-2859; read L2850-2859. (2) Condition (c)'s "the code says it handles the case (OP L2856-2857)" should cite OP L2857-2859 (L2856 is "we are inside an event handler; the reconciler is the backstop."). (3) Precision to "the SL's ids are lost with its frame": the SL broker id survives only in LIM's INFO log `limit_triple.sl_placed` (LIM L416-426); the CRITICAL that names `sl_still_standing` (LIM L476-488) is not reached on this route. Severity basis ("latent": a 0.0 fill on a SHORT entry without band data is a server answer outside the established ones) holds; "not minor" holds (detection of an orphaned protective order, recovery). Depends on: none is right (see G-12). A BrokerTimeoutError at the TGT is a BrokerError and is caught at LIM L475; it is outside FP-01 and is proposed FP-40. |
| FP-02 | CONFIRMED | Adapter live path: `self._rl.acquire` at broker/zerodha_adapter.py L622, before the SDK `try` at L638 and after the OSM PENDING registration at L605-606; broker/rate_limiter.py L236-244 raises RateLimitAbortedError (raise at L239) when `shutdown_event.wait` returns true; core/exceptions.py L284 `class RateLimitAbortedError(TradingSystemError)` (not a BrokerError, L158), so LIM L475 does not catch it; quotes of L288-292 exact ("This allows graceful shutdown" is a prefix of L289-290's sentence); A04 RTR L101 cited as A04's. Labels, latent basis (an entry fill handled while the shutdown event is set), "Depends on: P7-S132 (OPEN FOR RAMA)" with no answer, owner or relabelling: right. |
| FP-03 | CORRECTED (result unchanged: ISSUE; adds a latent part) | Change (incomplete; missed configuration read site, AU1C-IS-009): the verdict text "TGT retry queued" (OP L2970-2972) and the INFO "tgt_retry_flagged" are also false for every SL-only trade when `tgt_retry.enabled` is false: the key (config/system_config.yaml L486-487, committed `true`; comment "standalone TGT retry — re-place a TGT left unplaced by FIX-190 Bug C (SL still protects)") is passed only to TGTRetryManager (main.py L3143-3155, `enabled=tgt_cfg.enabled` L3153; orders/tgt_retry_manager.py L81, L103) and is not read by P1, which flags and writes "retry queued" regardless; latent (needs the switch set to `false`). Everything else verified as follows. OP L2554-2658 verified line by line: `-> None` L2557; docstring L2558-2565 ("Does NOT emergency-exit or HARD_KILL — a missing TGT is an opportunity cost"); CRITICAL L2567-2577 with "NOT escalating" at L2575; resolver None L2578-2583 (hard kill L2579, no cancel); `resolve` L2584; insert L2599-2600; persist failure L2601-2612 (cancel with reason L2608-2610, kill L2611); flag L2619-2629 (WARNING on failure L2626); fill map and track L2631-2652; track failure L2653-2658 (CRITICAL only). Caller OP L2961-2975: verdict "TGT unplaced (SL standing; TGT retry queued)" written at L2970-2972 after the helper on every route; comment L2966-2968 quoted exactly. LIM L452-463 logs the NOCIL route at WARNING (L453) and L475-502 logs target failures CRITICAL "NOT escalating". OM L272-287. KNOWN DEFECT analysis ((c) fails for route (i): resolver wired at main.py L2349 and L3070; not established for (ii)) and severity (route (i) latent; route (ii) no severity word; not minor) hold. |
| FP-04 | CORRECTED (result unchanged: ISSUE with MATCH parts) | Reads, tolerance and unused flag verified: read OP L4248-4255 (OM L763-769 ORDER BY placed_at), `_live` L4257-4262, SL check L4270-4298, TGT check L4300-4324, `tgt_ok` set at L4301, L4305, L4310, L4321, L4324 and never read, verdict L4326-4332, alert severity from `sl_ok` (L4359), tolerance `max(0.05, abs(intended) * 0.002)` L4192; adapter snap after validation (broker/zerodha_adapter.py L560-562 then L567-569; PlacedOrder L669-682 carries the snapped values; LIM keeps only ids, L410, L492, L504-525). Changes: (1) the severity paragraph of the docstring is OP L4243-4246, not "L4244-4247"; (2) the SL limit's tick rounding is orders/price_math.py L208-213, not "L209-214" (L214 is `else:`); (3) incomplete statement "on the first placement it can detect only another non-terminal row of the same leg read first, or a quantity difference": the check also flags more than one live row of a leg as `DUPLICATE_SL` / `DUPLICATE_TGT` (OP L4278-4284, L4307-4310; comment "LAYER 4 (RAMCOIND fix, 25-Jun): >1 live SL = a same-path double place ... this is the cheap placement-time guard"), a further MATCH part and an uncited intent source (AU1C-IS-008); (4) a failed read logs ERROR and returns with no verdict written (OP L4250-4255), a route the record does not list among "routes with no after-check". KNOWN DEFECT ((b) fails) and "not minor" hold. |
| FP-05 | CORRECTED (result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Verified: resolver None OP L2979-2992 (comment L2980-2982; kill L2988), CO L3223-3233 (kill L3229), SL-only L2578-2583; `resolve` at OP L2994, L3235, L2584, each outside any `try`; the six handler calls (OP L1882, L1890, L2072, L2080, L2157, L2165) are not wrapped; core/events.py publish L300-345 runs sync handlers in the caller's thread, collects errors and raises EventDispatchError at L338-345. Changes: (1) the AU1-IS-005 sentence "Persist/track failures AFTER broker ack: cancel the broker orders best-effort, hard_kill, do not re-raise" is at OP L2860-2861, not "L2858-2860" (L2858-2859 is the "only SL" sentence); (2) the comment cited as "OP L2980-2983" is L2980-2982 (L2983 opens the log call); (3) broker/product_resolver.py `resolve` (L95) raises ValueError for an intent outside the four AND ProductNotSupportedError when the broker is not mapped or the code is empty (docstring L106-109); the record names ValueError only. The INTERPRETATION (the same resolver resolved the same intent in `_persist_entry_orders`, OP L4661) covers both classes, so (c) still fails and the latent basis holds. |
| FP-06 | CORRECTED (result unchanged: ISSUE; KNOWN DEFECT considered, not given) | Verified: full route fill map and `track` in one `try` OP L3048-3089, except L3090-3102 (CRITICAL text "exits may not update DB on fill" L3095; comment L3098-3100 quoted exactly; kill L3101; no cancel, no fill-map pop); CO OP L3271-3306 (except L3297-3306: CRITICAL, kill L3305, no cancel, no pop); SL-only OP L2631-2658 (CRITICAL only); broker/order_monitor.py `track` raises ValueError on a watched id (L281-282, L290-293). Changes: (1) the AU1-IS-005 sentence is at OP L2860-2861, not "L2858-2860"; (2) missed intent sources (AU1C-IS-003): OP-EF2a to OP-EF2c (OP L176-199, "EF-2 (locked 2026-04-19, Phase E.6)"), the entry-side rule for the same failure: cleanup "1. Pop any _fill_map entries this trade added pre-raise. 2. untrack() every successfully-tracked leg ... 4. Delegate to _handle_placement_failure (BL-8 helper): cancel broker orders + mark trade FAILED + release reservation" and OP-EF2b "Does NOT fire kill_switch.hard_kill ... This is "protocol-only failure" class per OP-BL8e; hard_kill is reserved for DB/broker drift scenarios"; OP L3045-3046 ("Symmetric to the place() flow above") points to that flow. These are entry-side and older than the exit-side texts, so they are a further (stale, entry-side) conflicting source, not a replacement; (3) OP-EF2c (OP L195-199: "Trigger today is near-impossible (new_order_id uses UUID4, collision probability ~0)") is a HISTORICAL source on the occurrence that the record calls "not established"; the record's "not established" stands (a source's expectation is not a runtime fact). (4) Add forensics L141-143 (AU1-IS-009 document): "HARD_KILL is now the terminal for the genuinely-unprotectable case (SL cannot be placed) and for DB/broker-drift" as a source for the kill on these routes. Severity (no latent word; not minor) holds. |
| FP-07 | CORRECTED (result unchanged: ISSUE; KNOWN DEFECT not considered, (a) fails) | Count verified by `git grep` over OP (exclusions on): hard-kill calls L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305 (P1's ten) plus L3626, L3647, L3702 (P2's); emergency exits at L2940, L3622, L3643 only; so exactly one of P1's ten (L2944, after L2940-2943) is preceded by an emergency exit (G-7). Helper OP L3780-3815: kill switch None CRITICAL L3795-3801; `hard_kill(reason="LIMIT_TRIPLE exits failed after ENTRY filled: <type>: <exc>", triggered_by="order_placer._place_limit_triple_exits")` L3802-3809; docstring L3788-3793 quoted exactly; OP-NS5 update L146-160 and forensics L140 quoted exactly. Change: "the kill's record names a method and a protocol that did not fire it on six of the ten calls" and "wrong for six calls" overstate: the SL-only helper's two calls (L2579, L2611) are on the LIMIT_TRIPLE route and `_persist_sl_only_protected`'s only caller is `_place_limit_triple_exits` (OP L2962), so their protocol and `triggered_by` are right; the misattribution (protocol and method) holds for the four CO calls (L3219, L3229, L3268, L3305), which are reached only on a wiring that selects CO_PLUS_TGT (FP-18), so the label part is latent; the docstring part ("callers now run _emergency_market_exit BEFORE this", false for nine of ten) stands with no latent word for the persist and tracking routes (L2611, L3042, L3101). Severity "not minor" holds (audit-trail integrity; the stated "normally already flat" rationale is false where the position is open). |
| FP-08 | CONFIRMED | LIM `_circuit_limits` L252-268: `get_quote` in a `try`, DEBUG "limit_triple.circuit_limits_fetch_failed" on any exception (L263-267) and `(None, None)`; a missing or None quote returns `(None, None)` with no log; caller L319, test `if upper_c or lower_c:` L323; SL clamp and side test L324-345 and TGT L346-367 skipped without band data; docstring L253-254 and gate comment L304-318 quoted exactly. MATCH part (fail-open as stated), INTERPRETATION (no INFO-or-above record; logger level UNKNOWN), KNOWN DEFECT (b) fails, "not minor" (awareness of a disabled protective check): right. |
| FP-09 | CORRECTED (result unchanged: ISSUE, latent; KNOWN DEFECT (provisional) not supported, (c) fails) | Verified (G-1): `self._cancel_broker_orders(broker_ids_to_cancel)` at OP L3267 inside `except Exception` (L3254-3269) against `def _cancel_broker_orders(self, broker_order_ids: List[str], reason: str) -> None` (OP L4576-4580, no default) — TypeError at the call by language semantics, so the kill at L3268 is not reached; the other P1 calls pass `reason` (OP L2608-2610, L3038-3041). Reachability: OP L961 `order_protocol = self._default_protocol`; default "LIMIT_TRIPLE" at OP L572 and L617; main.py OrderPlacer construction L3061-3087 passes no `default_order_protocol` (no occurrence of `default_order_protocol` or `default_protocol` in main.py); FEE default "LIMIT_TRIPLE" L61, main.py L3040-3045 passes none. Change (incomplete route): the TypeError leaves `_place_co_tgt_exit` into whichever of the three handlers called it — `_handle_entry_fill` (L2165) / `_on_order_filled`, `_on_order_partially_terminated` (L1890; the PARTIAL FILL alert block L1898-1912 is then skipped) or `_on_order_status_changed` (L2080) — then the bus (core/events.py L300-345, EventDispatchError L338-345); the record names route (a) only. Conditions (a), (b), (d) hold; (c) fails; latent basis (needs a wiring that selects CO_PLUS_TGT) holds. |
| FP-10 | CONFIRMED | (i) config/system_config.yaml L642 and core/config_loader.py L1687 comments quoted exactly; main.py L2973-2988 builds SmartTgtManager with `enabled=True` hardcoded (L2979) and L3071-3072 passes the manager and the whole config; OP gate L2204-2208 tests protocol, manager and config only; the key's reader on OP is L1746-1750 (`getattr(self._smart_tgt_config, "enabled", False)` at L1749, alert text only); ops_dashboard capacity.py L127/L304 (display, A15's). Precision (not a correction): the key reaches neither the gate nor the manager, whose own flag is the literal at main.py L2979. (ii) OP L432-437 (five members incl. REJECTED) against order_reconciler.py L107-110 (four) and the orders CHECK core/schema.sql L343-346 (no 'REJECTED'; comment L336-338). (iii) core/schema.sql L227-232 against OP L2877-2878 and L3171-3172 (`fill_entry.tgt_risk_reward`), L1014 (column written at creation) and the retry read L2720-2721 (P2's). Severity: (i) latent (switch `false` plus CO_PLUS_TGT wiring) and (ii), (iii) minor (text only; no order, exit, close, stored status, capital figure, alert, detection, recovery or audit-trail effect at the committed values) hold (G-6). |
| FP-11 | CORRECTED (result unchanged: ISSUE, minor, with a MATCH part) | Verified: CO docstring L186-188 (quote L187 exact); CO result L246-255 (empty SL fields, `tgt_placed` left at its default); ExitLegsResult L73-109 has no `tgt_order_type` field and no check tying `tgt_placed=True` to either leg; LIM L78 quoted exactly; OP L2560 vs hard kills L2579-2582 and L2611; OP L4587 "Never raises" vs the body L4590-4635 (adapter missing: CRITICAL and return L4596-4605; each cancel in its own `try`, L4607-4635). Change: the ExitLegsResult defaults are LIM L93-96 (`tgt_broker_order_id` L93, `tgt_internal_id` L94, `tgt_price` L95, `tgt_placed: bool = True` L96), not "L94-97". "Minor" holds (G-6): code documentation only; no protective order, exit, close, stored status, capital figure, alert, detection, recovery or audit-trail effect. |
| FP-12 | CONFIRMED | OP L2613-2629 (`self._om._store.mark_needs_tgt_retry(trade_id)` L2620; INFO "order_placer.tgt_retry_flagged" L2621-2624 regardless of the return; WARNING on exception L2625-2629); comment L2614-2618 quoted exactly; core/state_store.py L1639-1656 (UPDATE with `WHERE trade_id = ?` only; `return cur.rowcount > 0` L1656; docstring L1640-1643 "Returns True if a row was updated") and L1687-1699 (`needs_tgt_retry = 1 AND status IN ('OPEN', 'PARTIAL')`); record failure logged and swallowed at OP L2138-2150 (also L1866-1878, L2056-2068); OM `record_entry_fill` L393-432; continuation docstring OP L2094-2096. KNOWN DEFECT analysis ((c) not established; (d) fails because the comment accepts "never retried" as a worst case) is defensible; "not minor" (recovery) holds. |
| FP-13 | CONFIRMED | (G-2) PARTIAL FILL block OP L1898-1912: body L1901-1905 contains "SL placed for {qty_filled} shares | unfilled portion cancelled" (L1904) built after the protective call (L1881-1896) whose result is None and unread; `self._notifier.send(title=..., body=..., source_module="order_placer")` L1906-1910 with no `severity`; alerts/telegram_notifier.py `def send(self, severity: str, title: str, body: str, source_module: str, context=None, write_sentinel=True)` L348-356 (no default for `severity`) → TypeError at the call, caught at L1911, ERROR log L1912; notifier built unconditionally at main.py L2628-2642 (Phase 0e, no surrounding condition) and passed at L3078. ORDER PLACED: body L844-869, tick marks after SL and TGT at L867, sent at entry acceptance (OP L1742-1763, `severity="INFO"`), before any protective order (OP-NS1 L116-120). Stale contradictory source OP L213 correctly named. Owner split (A10 AS-11/AL-04 unchanged; A11 the protective state) and RO-01 (section F) right. |
| FP-14 | CONFIRMED | Verified: route (b) values unconverted OP L1832-1833; route (c) `float(event.avg_fill_price or 0.0)` L2024 under `if event.qty_filled > 0` L2023; route (a) `int()`/`float()` L2160-2161; only guard `qty_filled <= 0` L2863-2868 / L3157-3162; `calc_sl_limit_price` ValueError for a trigger <= 0 (orders/price_math.py L201-204) runs at LIM L375-379 before the SL call; adapter `_validate_place_order` qty int > 0 L2097-2100, price L2106-2109, trigger L2110-2115; side check only with `entry_fill > 0` price_math L356-358; AU1-IS-052 LIM L281-282 quoted exactly. Note (not a correction): route (a)'s OrderFilled cannot carry 0.0 by the monitor's own substitution (broker/order_monitor.py L990 `final_price = avg_price if avg_price > 0 else entry.expected_price`, A04's), while route (c)'s OrderStatusChanged carries None when the monitor has no average (order_monitor.py L1324-1326), which OP turns into 0.0 — consistent with the record naming routes (b) and (c). Latent basis and "not minor" hold (G-6). |
| FP-15 | CONFIRMED | `calc_tgt_price` orders/price_math.py L100-116 (LONG `entry + abs(entry - sl) * rr`, L113-115) gives `sl * rr` for a 0.0 entry; all 16 strategy files carry `tgt_risk_reward: 1.5` (git grep over config/strategies/, exclusions on); `entry_fill=0.0` disables the side checks (price_math L356-358); rows from `legs` (OP L2996-3025); after-check call OP L3120-3126 with intended TGT = `actual_tgt_price` and the clamp price from `legs.tgt_price` when clamped, so without band data the row equals the intended value ("ok") and with a clamp the difference is clamp-explained (OP L4313-4318). Route (c)'s 0.0 arises from the monitor's None (order_monitor.py L1324-1326; A04's), route (b) passes the event value unconverted. KNOWN DEFECT ((c) not established, A10 AL-08's ground), latent basis and "not minor" hold (G-6). |
| FP-16 | CORRECTED (result unchanged: UNKNOWN / NOT ESTABLISHED for what protects the position; a static part separated as proposed FP-41) | Verified (G-5): main.py L3952 `order_monitor.rehydrate_from_store(store)` and L3955 `order_placer.rehydrate_fill_map(store)`; core/state_store.py L1041-1078 (statuses L1074-1075, no leg predicate; A04/A03's); OP L773-839 with the leg filter L818-820 (SL, TGT, EOD only; FH-37 cited only) and docstring L790-794 quoted exactly (also L786-788: rehydrated legs' events carry the broker id as internal id); route (a) `get` L1775-1780, route (b) pop L1810-1815, route (c) pop L1942-1946. Change: the basis "no defect is demonstrated by P1's code alone" is too wide. P1's code does demonstrate a static weakness independent of the backstop: the post-restart fill of OP's own ENTRY row is discarded at OP L1778-1780 with no log at any level, under a comment that describes the branch as "Not our trade (could be from another component or already handled)" (L1779; route (b) L1814 "Not our trade or already handled"), while the trade and its ENTRY row are OP's and unhandled, and OP's own texts call a live position without SL "a capital-protection breach" (OP L2852-2853). That part is proposed as FP-41 (ISSUE). The UNKNOWN on whether the position is then protected (reconciler adoption, A12's; P7's) stands, as do the owner split, Q-04 and the handoff. The only other production subscriber of OrderFilled is orders/slippage_recorder.py L113 (records slippage; no protection). |
| FP-17 | CONFIRMED | Exit rows OP L2633-2642, L3049-3058, L3070-3079, L3277-3286 pass only trade_id, reservation_id, symbol, qty, leg, protocol literal and direction; defaults OP L514-518 (`intent=""`, `tgt_risk_reward=0.0`); docstring L491-492 and comment L421-424 quoted exactly; `_PROTOCOL_TO_PRODUCT` L425-428 ("LIMIT_TRIPLE" → "MIS"); FEE L151 `if intent == "DELIVERY" and self._cnc_gtt is not None`; main.py L3027-3039 builds CncGttPlacer unconditionally and passes it at L3044. KNOWN DEFECT ((c) fails: the GTT placer is always wired) and latent basis hold (G-6). |
| FP-18 | CONFIRMED | OP L961 `order_protocol = self._default_protocol`; defaults OP L572/L617 and FEE L61; `git grep` of `default_order_protocol|default_protocol` over production `*.py` (exclusions on): OP L555, L572, L617, L961 and FEE L61, L67, L84, L93 only, none in main.py; 13 of the 16 strategy files declare CO_PLUS_TGT (git grep count over config/strategies/); OP9 L31-33 and docs/audit/trailing_stop_never_fired_2026-07-24.md L55 ("dead config" account; its OP line numbers 949-950 are an older numbering of today's L960-961, HISTORICAL) as cited; BL-7d gate L2201-2208. No latent word and "not minor" right. |
| FP-19 | CORRECTED (result unchanged: ISSUE, latent; KNOWN DEFECT considered, not given) | Verified: CO BrokerError L209-220 (CRITICAL `CO_TGT_PLACEMENT_FAILED` L212, `raise` L220 with comment "Propagate to OrderPlacer for hard_kill (position unprotected)"); empty id L222-235 (OrderRejectedError L232-235); OP `except Exception` L3202-3220 (CRITICAL text L3207 exact; kill L3219; no emergency exit); AU1-IS-018 OP L3149-3153; Bug C OP L2955-2960; docs/locked_decisions.yaml L669-675 and L687-688 quoted exactly. Changes (missed sources; G-4): (1) OPC4, CO L30-35 (AU1C-IS-001): "If TGT fails after CO: log ERROR (position at risk, no TGT); return success=False surfacing the CO broker_order_id via entry_broker_order_id so the caller (OrderPlacer, BL-8) can cancel the live CO" — an entry-time rule (no kill), which OP-LM3's CO line calls "identical"; (2) OP-BL8e/OP-BL8f, OP L77-87 (AU1-IS-043 is cited only for FP-05): "CoPlusTgt soft failures (CO live, TGT dead) do NOT fire hard_kill" (L79-80) and "CoPlusTgt soft-failure path (success=False with CO live) now passes the live broker_order_ids to _handle_placement_failure so the CO is cancelled" (L82-86) — entry-time texts that treat a dead CO target without a kill; (3) the 2026-07-22 texts already in the draft but not used here: forensics document L140-143 ("HARD_KILL is now the terminal for the genuinely-unprotectable case (SL cannot be placed) and for DB/broker-drift — not the immediate response to any rejection"), which conflicts with the CO kill on a target rejection, and the OP-NS5 update OP L152-157 (the kill "RETAINED ... as an ANOMALY CIRCUIT-BREAKER" on "an exit-placement rejection"), which supports it; neither names the CO route. (4) The field-name evidence for reading (2): `success` is a field of EntryResult (orders/entry_engine.py L57) and not of ExitLegsResult (LIM L88-109), and CO.execute today returns exactly `EntryResult(success=True, ..., tgt_broker_order_id="")` with the target deferred (CO L155-165). Both readings stay tenable (see G-4); the result, the latent basis and Q-05 stand. |
| FP-20 | CORRECTED (result unchanged: MATCH with a recorded conflict; narrowed by proposed FP-40) | Verified: LIM `_partial_sl_only` L433-446, NOCIL route L452-463, BrokerError L475-490, empty id L492-502; OP L2961-2975 → `_persist_sl_only_protected` (insert L2599-2600, flag L2619-2620, fill map and track L2631-2652); no kill on the success route. Changes (G-3): (1) the "later-dated sources that name them" are not the ones named: docs/locked_decisions.yaml L669-675 ("[SUPERSEDED 2026-07-22, doc-only]") names "the decision below" (OP-LM3, L676-700) and OP L48-52 ("[REFINED 2026-07-22, doc-only.]") names OP-LM3 and covers the empty-id case only; neither names OPL3 (LIM L32-35, undated) nor the place_exits docstring (LIM L295-298, undated). The replacement of those two texts rests on LIM L80-86 (FIX-190 Bug C: "the protocol no longer raises ... raising used to make the caller HARD_KILL the whole book — the 19-Jun incident"), which describes the raise as former behaviour of the same subject and is therefore later, and on the subject identity with the 2026-07-22 notes ("A TGT empty-id or BrokerError now returns a partial SL-only result ... it does NOT "raise""). The MATCH-with-conflict result stands on that basis. (2) AU1-IS-005 (OP L2849-2857) is mischaracterised as "earlier, replaced": "place_deferred_exits raises BrokerError → position is live with NO SL" (OP L2852-2853) still describes the SL-leg raise (FP-24), and L2857-2859 still describes any raise (FP-01); it is not replaced. (3) Narrowed: a BrokerTimeoutError at the target call is a BrokerError, so it takes this SL-only route ("TGT rejected", retry flagged) although the broker state of the target is unknown; that sub-case is proposed FP-40 (ISSUE). |
| FP-21 | CONFIRMED | OP L1767-1786 (`get` under the lock L1775-1776; dispatch L1783-1786); `_handle_entry_fill` L2089-2171 (pop L2098-2100; commit L2116-2135; record L2137-2150; FIX-016 comment L2152-2155 quoted exactly; call L2156-2171 with `int(event.filled_qty)`, `float(event.avg_fill_price)`, reason "entry_fill"); registrations after (L2173-2240); OP-NS1/NS2 L116-124 quoted exactly; subscription OP L693 without `async_dispatch` (sync; contrast orders/slippage_recorder.py L113 `async_dispatch=True`); core/events.py publish L300-345 (EventDispatchError L338-345). |
| FP-22 | CORRECTED (result unchanged: MATCH, static; occurrence UNKNOWN) | Verified: route (b) pop L1810-1815, exit legs skipped L1818-1829, commit/record, calls L1881-1896 with reason "partial_terminated_<reason>"; route (c) pop L1942-1946, fallback L2023-2087 with reason "..._fallback"; FIX-028 docstring L1790-1807, OP-NS3 L125-128 and the fallback comment L2017-2022 quoted exactly. Change (incomplete mechanism): route (a) does not pop at its guard — it reads with `get` (OP L1775-1780) and `_handle_entry_fill` later pops without testing the result (OP L2098-2100, P1-S018), using the entry from the earlier `get`; so the docstring's "pops from _fill_map atomically, so OrderPartiallyTerminated and OrderFilled cannot double-process" (L1806-1807) holds for deliveries that do not interleave; an OrderFilled whose `get` precedes route (b)'s or (c)'s pop would also proceed. The record's MATCH is right for sequential deliveries; the interleaving case is the occurrence the record already leaves UNKNOWN (P1-S158 (1), (2)), and it should be stated with the get/pop fact. |
| FP-23 | CONFIRMED | OP L2863-2868 (WARNING "order_placer.limit_triple_exits_skipped_zero_qty") and L3157-3162 (WARNING "order_placer.co_tgt_exit_skipped_zero_qty"); docstrings OP L2851 and L3148 quoted exactly. |
| FP-24 | CORRECTED (result unchanged: MATCH; narrowed by proposed FP-40) | Verified: LIM SL call L382-391, `except BrokerError` L392-408 (CRITICAL "limit_triple.sl_failed_position_unprotected", detail "... caller must hard_kill and cancel any live position" L403-404, re-raise L408), empty id L410-414; OP generic route L2909-2945 (emergency exit L2940-2943, kill L2944); OPL3 LIM L33-35, LIM L287-289, docs/locked_decisions.yaml L673-674 and OP-NS5 L141-160 quoted exactly; forensics L126-128 ("SLUnplaceableError ... or any other BrokerError → step 5 directly"). Narrowed: a BrokerTimeoutError at the SL call (broker/zerodha_adapter.py L307-311, L325-327 map network errors and timeouts to it; it is a BrokerError, core/exceptions.py L215) takes the same route although the SL may have reached the broker; the emergency exit's Bug E cancel reads only orders rows (OP L3831-3858), so a live SL with no row would not be cancelled. That sub-case is proposed FP-40. |
| FP-25 | CONFIRMED | OPL7 LIM L39-41 quoted exactly; config/system_config.yaml L204 `sl_limit_offset_pct: 0.005`; core/config_loader.py L346 (default 0.005) and validator L357-363 (`v < 0 or v >= 0.10` refused); main.py L3018-3022 (L3021 passes it); LIM L157, L167, L374-379. Precision (not a correction): the same key is also read at main.py L3030 as the GTT placer's target offset (AU5's branch, not a P1 route), consistent with "no other read on P1's routes". |
| FP-26 | CONFIRMED | LIM `_exit_side` L135-137 and CO L61-62 (`"SELL" if entry_side == "BUY" else "BUY"`); OP exit sides at L2585, L2995, L3236, L3273; price_math L208-213 (SELL stop rounds down, BUY stop rounds up; the cited "L209-213" spans the computing lines); OPL2 LIM L30-31 quoted exactly; the note that a lower-case or empty side yields "BUY" is right and not reached on the committed path. |
| FP-27 | CONFIRMED | LIM gate comment L304-318 quoted exactly; band fetch L319; `if upper_c or lower_c` L323; SL `placeable` read L328 → CRITICAL L329-340 and SLUnplaceableError L341-345; TGT `placeable` L352; clamp flags into the results (LIM L444-445, L523-524); OP `_is_ltp_validation_error` excludes SLUnplaceableError first (OP L3341-3342) → generic route L2921-2945; OP L158-159 and forensics L126-128 quoted exactly; after-check receives the clamp prices (OP L3120-3126). |
| FP-28 | CORRECTED (result unchanged: MATCH) | Verified: `resolve` OP L2994; specs L2996-3018 (variety "regular" L3003, L3014); insert L3024-3025; failure L3026-3043 (cancel with reason L3038-3041, kill L3042); OM `insert_orders_atomic` L339-391 (docstring L347-349 quoted exactly; 'PENDING', 0, NULL at L377; NULL for non-positive price/trigger L387-388). Change: the AU1-IS-005 sentence "Persist/track failures AFTER broker ack: cancel the broker orders best-effort, hard_kill, do not re-raise" is at OP L2860-2861, not "L2858-2860" (same line error as FP-05, FP-06). |
| FP-29 | CONFIRMED | Full route OP L3045-3089 (fill map under `_fill_map_lock` L3049/L3070 around the dict write only; `track` L3059-3068, L3080-3089); SL-only L2631-2652 (`expected_price=legs.sl_trigger_price` L2649, `side=exit_side` L2647, `qty=qty_filled` L2648); CO L3271-3296; OP-AR1 L163-169 and comment L3045-3046 quoted exactly; broker/order_monitor.py `track` from L252 (A04's contract). |
| FP-30 | CONFIRMED | FEE docstring L135-145 (quote L136-144 exact); selection L179-187 (ValueError for any other protocol L183-187); INFO log L189-196; CO call L199-204 (no stop); LIM call L205-211 (stop, target, `entry_fill`); DELIVERY gate FEE L151 precedes it (AU5's). |
| FP-31 | CONFIRMED | CO `place_exits` L169-255: keyword-only signature without a stop (L169-179); tag truncated L195-196; TGT LIMIT on the exit side at `qty` L199-208; BrokerError CRITICAL and re-raise L209-220; result L246-255 with empty SL fields and the target's ids and price; docstring L181-191 quoted exactly; unreachable on the committed wiring (FP-18). |
| FP-32 | CONFIRMED | OP `_exit_price_mismatch` L4182-4193 (`if not placed or not intended: return True` L4190; `eps = max(0.05, abs(intended) * 0.002)` L4192) and `_explained_by_clamp` L4195-4211 (False when `clamp_price is None or not placed`, else the same tolerance); docstrings L4184-4188 and L4198-4207 quoted exactly. |
| FP-33 | CONFIRMED | OM `record_exits_verification` L272-287 (one UPDATE in a transaction; row count not read; docstring L275-281 quoted exactly); P1 callers OP L4347-4353 (ERROR "order_placer.exits_verify_record_failed") and L2969-2974 (`except Exception: pass`). Precision: the docstring's "verified = 1 (SL+TGT landed ok)" (OM L277) is one more text for what FP-04 records (the verdict asserts landing). |
| FP-34 | CONFIRMED | Calls OP L2608-2610 and L3038-3041 pass `reason`; `_cancel_broker_orders` L4576-4635 (adapter reached through the protocols L4592-4595; no adapter → CRITICAL and return L4596-4605; per-id `cancel_order(bid)` in a `try`, CRITICAL `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED` on exception L4610-4620 or `success=False` L4622-4630, INFO otherwise); adapter `cancel_order` default `variety="regular"` (broker/zerodha_adapter.py L1021-1024) and P1's exit rows carry "regular" (OP L2593, L3003, L3014, L3244); OP-BL8d L72-76 quoted exactly; A04 RTR L60 as cited. |
| FP-35 | CONFIRMED | Breakeven guard OP L2173-2179 (`getattr(fill_entry, "strategy_obj", None)`; no such slot in `__slots__` L498-503); OrderPlacer construction main.py L3061-3087 passes no `breakeven_manager` (no "breakeven" in main.py); OP L577, L622 comments; orders/breakeven_manager.py L394-396 (quote at L395-396, within the cited L395-397: "main.py never constructs a BreakevenManager, so order_placer's reference is always None and register_trade() is never called"); config/expected_managers.yaml L335-338 (`state: expected-absent`); SmartTgt block L2201-2240 (gate L2204-2208; `sl_initial`, token 0 on a cache miss L2214-2221; register L2222-2232; CRITICAL, not re-raised L2233-2240); BL-7b ValueError L597-603; SmartTgtConfig L1686-1701 (validator L1693-1701). |
| FP-36 | CORRECTED — RESULT CHANGES TO ISSUE (with a MATCH part) | Facts verified: commit failures logged and swallowed on all three routes (route (a) OP L2117-2135, route (b) L1848-1863 with comment L1863 "commit_to_used has already fired hard_kill (BL-4)", route (c) L2039 onward); the handler continues to record and to the protective call; no kill-state read in P1's methods (awk over OP L2825-3328 finds only the docstring mentions L2853, L3150), nor in FEE, LIM or the adapter's `place_order` (grep: no kill-switch reference in those placement paths). MATCH part (stands): the continuation itself, as OP L2094-2096, OP-NS2 L121-124 and A10 AL-15 state. Change: the intent sources are quoted selectively and contrary texts are omitted. (1) The cited comment OP L2129-2135 reads in full: "commit_to_used has already fired kill_switch.hard_kill before re-raising, so the system is halting new orders and cancelling in-flight ones. ... the "continue" below is effectively a wind-down -- nothing new can be placed. DB recording of the fill still proceeds"; the record quotes only the last sentence. (2) The kill switch's own texts (A13's file; HISTORICAL; AU1C-IS-006): `is_active` docstring capital/kill_switch.py L512-516 ("intent="exit" -> True only for HARD_KILL (soft_kill allows exits)") and `hard_kill` docstring L694-698 ("Activate HARD_KILL: block ALL orders ... is_active() blocks new orders the instant the caller regains control"). (3) A10 AL-15 hands exactly this point to A11 and A13 ("Whether the hard kill blocks the protective placement that follows is A13's and A11's (the comment's "nothing new can be placed")", A10_AUDIT_2026-12-09.md L1824, L1843). The code places SL and TGT (exit orders) after a HARD_KILL without consulting `is_active("exit")`, while the TGT retry path does consult the kill (orders/tgt_retry_manager.py L272-276, P2's). No source found says the first protection is to be placed under a hard kill; the M-C8 texts (capital/kill_switch.py L700-704 and L1223-1226, "hard_kill returns immediately; the fill/commit path is not blocked"; docs/audit/mc8_async_hardkill_16jul2026.md L26-37) concern the caller's thread not waiting for the flatten, not order permission, and neither support nor exclude the placement; the module docstring capital/kill_switch.py L6 repeats "HARD_KILL (block ALL orders". New basis: ISSUE (intended against actual: the adjacent comment and the kill's texts state that nothing new / no exit order can be placed under HARD_KILL; P1 places both legs; inconsistency with the retry path). INTERPRETATION: the kill's flatten runs on its own thread (capital/kill_switch.py L1193-1201) and cancels each trade's resting exits once, from the orders table, before flattening (L1855-1858); legs that P1 inserts after that step would not be cancelled by it and could survive the flatten (FIX-190 Bug E's stated invariant); timing UNKNOWN / NOT ESTABLISHED. The same holds for any entry that fills while a hard kill is already active. KNOWN DEFECT: not considered: (a) fails (no kill-state check at P1's placement). Severity: no latent word (needs a hard kill active at the fill, an operating condition, not an input, configuration value, switch setting, wiring or server answer); not minor (protective orders placed during a kill; possible orphan exits after the flatten; recovery). Owner: A11 (P1's placement under a kill); A13 (KS6 semantics, the flatten and its resting-exit cancel: contract and consequence cited, not decided); A10 (the continuation, AL-15 unchanged); A09 (BL-4, cited). Depends on: none. Rama: intent on whether the first protection is to be placed while a hard kill is active would be needed (draft question; not asked). |
| FP-37 | CONFIRMED | ExitLegsResult LIM L73-109 (frozen; required SL fields L88-92; optional target fields and `tgt_placed=True` L93-96; clamp flags L102-103; GTT fields L108-109); SL-only result `_partial_sl_only` L433-446 and full result L514-525 built from `sl_price` (after the clamp, L350), `sl_limit_price`, `tgt_price` (after the clamp, L354) and the adapter's ids; docstring L78-86 and field comments L90-108 quoted exactly. |
| FP-38 | CONFIRMED | `grep` over OP: `_LEG_TO_EXIT_REASON` read only at L2299 and `_PROTOCOL_TO_PRODUCT` only at L2328 (both `_handle_exit_fill`, P4's); `_TERMINAL_ORDER_STATUSES` read at L2699 (TGT retry, P2's) and L4261 (P1's `_live`); `_emergency_exit_buffer_pct` read only at L3905 (emergency exit, P2's); leg taxonomy comment L393-405 and constants L407-411 as cited; exit fill-map rows as in FP-17. |
| FP-39 | CONFIRMED | OP L2909-2919 (comment L2910 quoted exactly; `_add_to_exit_retry(...)` then `return`, no CRITICAL, emergency exit or kill); `_is_ltp_validation_error` L3330-3359 (SLUnplaceableError excluded L3341-3342; code 16418, then "trigger price" / "ltp cannot be validated" in the message or `rejection_reason`, tested only for BrokerError/OrderRejectedError instances L3345); docstring/comment L3332-3340; forensics L121-128. Precision (not a correction): by LIM's order such an error can reach OP only from the SL call (a target rejection is caught at LIM L475 and gives SL-only), so on this route the position has neither leg until the retry (P2's). |

Section A totals: 39 records; CONFIRMED 24 (FP-02, FP-08, FP-10, FP-12, FP-13, FP-14, FP-15, FP-17, FP-18,
FP-21, FP-23, FP-25, FP-26, FP-27, FP-29 to FP-35, FP-37, FP-38, FP-39); CORRECTED 15 (FP-01, FP-03, FP-04, FP-05,
FP-06, FP-07, FP-09, FP-11, FP-16, FP-19, FP-20, FP-22, FP-24, FP-28, FP-36); NOT SUPPORTED 0; OUT OF SCOPE 0. FP-03
was revised from CONFIRMED to CORRECTED during the section D re-search (the `tgt_retry.enabled` read site). Result
changes: 1 (FP-36: MATCH → ISSUE). Every record carries all fields of BRIEF_AUDIT_COMMON section 6 (section 3 blocks:
twelve fields each; section 4 rows: area, intent, code, evidence, result with categories, owner and
cross-reference; their Severity, Depends on and Rama are implicit as "none / not needed" for MATCH rows, which the
writer's section 6 states).
STATUS: DONE (13-Dec-2026 21:30 IST)

## Section B — Disposition verdicts (slice lines), E-ID and FH outcome check
STATUS: DONE (13-Dec-2026 21:31 IST)

Checked against the draft's section 2, the records as verified in section A, the code at 970aabf, EV-HO
(evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md L1412-1530), the A10 AUDIT (A10_AUDIT_2026-12-09.md L1185, L1301,
L1329, L1780, L1824) and the Open Issues Register (OPEN_ISSUES_REGISTER_2026-11-05.md L5931, L5944, L5945, L5951).

| Manifest ID | STUDY or item ID | Verdict | Note |
|---|---|---|---|
| A-019 | P1-S159 (a) | CORRECTED | Disposition word (CONFIRMED with an EXTENDED part) and record FP-20 stand, but the stated basis is wrong in part: docs/locked_decisions.yaml L669-675 and OP L48-52 (both 2026-07-22) name OP-LM3, not LIM's OPL3 (L32-35) or the `place_exits` docstring (L295-298), which are undated; the replacement of those two texts rests on LIM L80-86 (FIX-190 Bug C: "the protocol no longer raises ... raising used to ...") and the subject identity (see FP-20, G-3). NARROWED: the BrokerTimeoutError sub-case of a target failure is proposed FP-40. OP's "NO SL" text (OP L2852-2853) still describes the SL-leg raise and is not replaced. |
| A-020 | P1-S159 (b) | CORRECTED | The finding and FP-01 stand (the two resting-exit cancels select orders rows: OP L3831-3858; capital/kill_switch.py L1598-1669). EXTENDED by proposed FP-40: a BrokerTimeoutError at the SL call takes the same generic route (CRITICAL "position has no protection", emergency exit, kill) while the SL's broker state is unknown and it has no row. Line note: FP-01's intent cite is OP L2852-2859 (see FP-01). |
| A-021 | P1-S159 (c) | CONFIRMED | FP-03 verified line by line (OP L2554-2658, L2961-2975; OM L272-287). |
| A-022 | P1-S159 (d) | CONFIRMED | Disposition words right; FP-04's line corrections (docstring L4243-4246; price_math L208-213) and the omitted DUPLICATE test (OP L4278-4284, L4307-4310) do not change the disposition. |
| A-023 | P1-S159 (e) | CONFIRMED | NARROWED for the resolver-None routes (main.py L2349, L3070) right. Record corrections: AU1-IS-005's sentence is OP L2860-2861 (FP-05, FP-06); `resolve` also raises ProductNotSupportedError (FP-05); missed entry-side sources OP-EF2a to OP-EF2c for FP-06. |
| A-024 | P1-S159 (f) | CONFIRMED | Count re-proved by git grep (one of P1's ten calls, L2944, follows an emergency exit, L2940). FP-07's "six of ten" for the misattributed label is corrected to the four CO calls (the SL-only helper's calls name the right protocol and the helper's only caller, OP L2962). |
| A-025 | P1-S159 (g) | CONFIRMED | LIM L252-268, L319-323; fail-open intended (L253-254, L317-318). |
| A-026 | P1-S159 (h) | CONFIRMED | OP L3267 against L4576-4580; (a), (b), (d) hold, (c) fails; latent (G-1). |
| A-027 | P1-S159 (i) | CONFIRMED | Split right: ValueError and other non-BrokerError exceptions FP-01; RateLimitAbortedError FP-02 (P7-S132). The converse of the same catch — a BrokerTimeoutError (a BrokerError) treated as a target rejection — is not in the STUDY point; it is proposed FP-40. |
| A-028 | P1-S159 (j) | CONFIRMED | FP-10 verified; main.py L2979 hardcodes the manager's own `enabled=True` (precision). |
| A-029 | P1-S159 (k) | CONFIRMED | FP-11 verified; its "LIM L94-97" is L93-96 (record line only). |
| A-030 | P1-S159 (l) | CONFIRMED | FP-12 verified (core/state_store.py L1639-1656, L1687-1699). |
| A-031 | P1-S159 (m) | CONFIRMED | EXTENDED part verified (G-2): `send` requires `severity` (alerts/telegram_notifier.py L348-356); the call OP L1906-1910 omits it; notifier always built (main.py L2628-2642). |
| A-032 | P1-S159 (n) | CONFIRMED | FP-14 verified. |
| A-033 | P1-S159 (o) | CONFIRMED | FP-15 verified (price_math L113-115; strategy files' 1.5; OP L3120-3126). |
| A-034 | P1-S159 (p) | CORRECTED | "dropped at the pop (OP L1778-1780)": route (a) has no pop at that point; it reads with `get` (OP L1775-1776) and returns at L1778-1780 (routes (b) and (c) return after their pops at L1813-1815, L1945-1946). The EXTENDED facts (monitor re-tracks non-terminal ENTRY rows; state_store L1041-1078, no leg predicate) stand. The silent drop with a comment that does not describe this case is a static ISSUE separated as proposed FP-41; FP-16's UNKNOWN stands for what then protects the position (G-5). |
| A-035 | P1-S159 (q) | CONFIRMED | NARROWED right (FEE L151; main.py L3027-3039, L3044). |
| B-091 | L1-091 A10 AS-01 | CONFIRMED | Owner, classification, status and treatment quoted exactly as EV-HO L1414-1416 (A10 AUDIT Owner L1185; OIR L5931 A10-17: History OPEN QUESTION (AS-Q1), Treatment OPEN QUESTION (T3)); A11 side right (FP-18; FP-35; FP-10; FP-09, FP-19 latent); "also AU3" kept. |
| B-092 | L1-092 A10 AS-09 | CONFIRMED | Quotes exact (EV-HO L1430-1432; A10 AUDIT L1301; OIR L5944 A10-30); P1's lookup OP L4592-4595, default variety (adapter L1024) and "regular" exit rows verified; L3267 cannot bind (FP-09). |
| B-093 | L1-093 A10 AS-11 | CONFIRMED | Quotes exact as EV-HO L1446-1448 (the corrected fields; A10 AUDIT L1329; OIR L5945 A10-31); A11 side right (no protective order at ORDER PLACED; no A11 alert on the success route; the smart-target line, OP L860-863, announces a registration not reached on LIMIT_TRIPLE). |
| B-095 | L1-095 A10 AL-08 | CONFIRMED | Quotes exact (EV-HO L1472-1474; A10 AUDIT L1780; OIR L5951 A10-37); A11 side verified (FP-15, FP-14, FP-01). |
| B-097 | L1-097 A10 AL-15 | CORRECTED | Quotes exact (EV-HO L1498-1500; A10 AUDIT L1824). The A11-side facts are right (placement runs after a commit or record failure; no kill-state read; the retry query misses the record-failure case), but the disposition "FP-36 (MATCH)" changes: FP-36 RESULT CHANGES TO ISSUE (with a MATCH part), because the adjacent comment OP L2129-2135 ("nothing new can be placed") and the kill's own texts (capital/kill_switch.py L512-516, L694-698) state that no exit order can be placed under HARD_KILL, while P1 places both legs (see FP-36). A10's AL-15 classification (MATCH, A10's continuation) is not changed. |
| B-098 | L1-098 A10 AL-18 | CONFIRMED | Quotes as EV-HO L1512-1517; raise points verified (before the `try`: OP L2872-2894, L3166-3188; `resolve` L2994, L3235; L3267); bus EventDispatchError (core/events.py L338-345). |
| B-099 | L1-099 A10 AL-20 | CONFIRMED | Quotes as EV-HO L1525-1530; `placeable` read at LIM L328, L352; SL-unplaceable to the generic route (OP L3341-3342), TGT-unplaceable to SL-only (LIM L452-463). |
| F | FH-01 | CORRECTED | The six calls and their routes are right (OP L2157, L2165; L1882, L1890; L2072, L2080; results unread; exceptions into the handlers: FP-21, FP-05, FP-09, FP-14). Missing outcome for the receiving side's lookup-miss branches (OP L1778-1780, L1813-1815, L1945-1946: return with no log): proposed FP-41 (static part of FP-16). Route (a)'s guard is the `get` (L1775-1780), not a pop (see FP-22, A-034). |
| F | FH-05 | CONFIRMED | Breakeven OP L2173-2199 and SmartTgt OP L2201-2240 call side → FP-35 (managers' side AU3); FP-18, FP-10. |
| F | FH-06 | CORRECTED | Every branch has an outcome and the cited-only target recalculation is marked "cited only (D-49, D-52 D1)" with FP-15. Missing: the BrokerTimeoutError sub-cases of the placement call (generic route for an SL timeout; SL-only route for a target timeout) → proposed FP-40; the SL-only branch outcome FP-20 is narrowed accordingly. |
| F | FH-07 | CONFIRMED | Guard FP-23; L3166 cited only (FP-19); exception route FP-19; resolver None FP-05; persist failure FP-09 and FP-28; tracking FP-06; after-check FP-04. (A target timeout on the CO route takes FP-19's route; noted in proposed FP-40 as a latent sub-case.) |
| F | FH-08 | CONFIRMED | FEE L179-211 → FP-30; DELIVERY branch FEE L146-177 AU5's, the gate L151 relied on in FP-17. |
| F | FH-09 | CONFIRMED | CO L169-255, L61-62 → FP-31, FP-19, FP-11, FP-26. |
| F | FH-10 | CORRECTED | Band and clamps FP-27, FP-08; SL leg FP-24, FP-25; TGT leg FP-20, FP-01, FP-02; full result FP-37, FP-26. Missing: a BrokerTimeoutError at either leg (the `except BrokerError` at LIM L392 and L475 treats it as a rejection) → proposed FP-40. |
| F | FH-11 | CONFIRMED | LIM L73-109 → FP-37, FP-11. |
| F | FH-12 | CONFIRMED | LIM L252-268 at L319 → FP-08. |
| F | FH-13 | CONFIRMED | OP L2554-2658 → FP-20 (MATCH part), FP-03, FP-05, FP-06, FP-11, FP-12. |
| F | FH-14 | CONFIRMED | OP L4213-4385 at L3120 and L3322 → FP-04, FP-15. |
| F | FH-15 | CONFIRMED | OP L4182-4211 → FP-32. |
| F | FH-16 | CONFIRMED | OM L272-287 → FP-33. |
| F | FH-17 | CONFIRMED | Calls L2608, L3038 → FP-34; call L3267 → FP-09. |
| F | FH-35 | CONFIRMED | Uses by P1 → FP-38, FP-10, FP-35 (grep-verified, FP-38). |
| F | FH-36 | CONFIRMED | "cited only (D-49, D-52 D1)" with citing records FP-27, FP-15, FP-19 (LIM L324, L346; OP L2872, L3166). |
| F | FH-38 | CONFIRMED | "cited only (D-49, D-52 D1)" with citing records FP-18 and FP-13; the range "_persist_entry_orders L4677-4701" is the ledger's (the SL and TGT blocks inside the method L4637-4706, as EV-P1 L1628-1629 and L1633 record). |
| G | STUDY 3.1 | CORRECTED | Records listed are right; add proposed FP-41 (the receiving side's silent lookup miss after a restart) and note FP-36's result change (the receipt after a commit failure under a hard kill). |
| G | STUDY 3.2 | CONFIRMED | FP-35, FP-10, FP-18. |
| G | STUDY 3.3 | CORRECTED | Records listed are right; add proposed FP-40 (BrokerTimeoutError at a protective leg). |
| G | STUDY 3.4 | CONFIRMED | FP-03, FP-04, FP-15, FP-32, FP-33. |
| G | STUDY 3.5 | CONFIRMED | FP-34, FP-09, FP-28. |
| G | STUDY 3.6 | CONFIRMED | FP-29, FP-06, FP-17. |
| G | STUDY 3.7 | CONFIRMED | FP-38, FP-10, FP-25, FP-35. |
| G | STUDY 3.8 | CORRECTED | Records listed are right; add proposed FP-40 (errors: the timeout class) and FP-41 (restart), and FP-36 (threads: P1's placement concurrent with the kill's flatten thread, ISSUE after correction). |
| G | STUDY 3.9 | CONFIRMED | Cited only (2.5), as FH-36 and FH-38 above. |
| G | STUDY 3.10 | CORRECTED | Section 2.3 is right except B-097's disposition (FP-36 now ISSUE). |
| G | STUDY 3.11 | CONFIRMED | Sections 2.1 and 2.2 cover P1-S158 (1) to (14) and P1-S159 (a) to (q); the corrections to A-019, A-020, A-034 and to 2.2 row (2) are given in this section and below. |
| G | STUDY 3.12 | CONFIRMED | Section 5 (handoffs) and section 12 (scope notes) carry the boundary pointers; see section F for item verdicts. |
| G | P1-S001..P1-S164 + P1-M01..P1-M04 (168) | CONFIRMED (with a note) | The writer's claim "read in full" cannot be re-proved from the draft; the checker read the statements the records and dispositions cite (among them P1-S004, P1-S017, P1-S018, P1-S117, P1-S147 and the section 10.1 L1-0xx blocks) and checked RO-01 to RO-04 (section F). No further statement found wrong at 970aabf; P1-S147's INTERPRETATION (protection placed after a kill as otherwise) is right as fact, and its classification consequence is FP-36's correction (section I). |

Draft section 2.2 (part-level H34 list, P1-S158 (1) to (14)): rows (1), (3) to (14) CONFIRMED. Row (2) CORRECTED: the
static side "the pop under the lock makes a second delivery return (OP L2098-2100; L1810-1815; L1942-1946)" mis-states
route (a): its guard is the `get` at OP L1775-1780 and the pop at L2098-2100 is untested (P1-S018), so a second
delivery returns only if it arrives after the first `_handle_entry_fill` popped the row; the item stays UNKNOWN / NOT
ESTABLISHED (FP-22's correction).

E-ID check: none allocated (slice section E: 0 lines); the draft's 2.4 "None allocated" is right. FH check: the 17 FH
lines each have an outcome; FH-36 and FH-38 are "cited only (D-49, D-52 D1)" with citing records; FH-37 (not a slice
line of AU1) is cited only in FP-16 (OP L818-820). Missing outcomes: FH-01 (FP-41), FH-06 and FH-10 (FP-40), above.

Section B totals: 54 slice lines; CONFIRMED 43, CORRECTED 11 — A lines 14 / 3 (A-019, A-020, A-034); B lines 6 / 1
(B-097); F lines 14 / 3 (FH-01, FH-06, FH-10); G lines 9 / 4 (STUDY 3.1, 3.3, 3.8, 3.10). Draft 2.2 row (2) CORRECTED
(not a slice line).
STATUS: DONE (13-Dec-2026 21:31 IST)

## Section C — Proposed new records and missed items
STATUS: DONE (13-Dec-2026 21:32 IST)

##### proposed FP-40 — A broker timeout at a protective leg is handled as a rejection: at the target call LIM returns the SL-only result ("TGT rejected"; "TGT retry queued") although the target may be working at the broker with no orders row; at the SL call OP runs the "no protection" route (emergency exit, hard kill) although the SL may be working with no row (ISSUE)

- **Area and flow:** adapter `place_order` SDK call in a `try` (broker/zerodha_adapter.py L638-661): on any exception the
  internal order is moved to FAILED (L655-660) and the exception is translated (L661); `_translate_kite_exception` maps
  `kex.NetworkException` (L307-311) and `TimeoutError`/`socket.timeout` (L325-327) to BrokerTimeoutError, a BrokerError
  (core/exceptions.py L215). (i) Target call (LIM L465-474) → `except BrokerError` (LIM L475-490): CRITICAL
  "limit_triple.tgt_failed_sl_standing", detail "TGT rejected; SL is live so the position remains protected; NOT
  escalating (FIX-190 Bug C)" → `_partial_sl_only()` → OP SL-only branch (OP L2961-2975) → `_persist_sl_only_protected`
  (SL row, retry flag OP L2619-2620, SL tracking) → verdict "TGT unplaced (SL standing; TGT retry queued)" (OP
  L2970-2972); no row, fill-map entry or tracking for the target. (ii) SL call (LIM L382-391) → `except BrokerError`
  (LIM L392-408): CRITICAL, re-raise → OP `except Exception` (OP L2909) → `_is_ltp_validation_error` false (OP
  L3344-3359: no code 16418, no trigger-price text) → CRITICAL "position has no protection" (OP L2922-2938) →
  `_emergency_market_exit` (OP L2940-2943; its Bug E cancel `_cancel_trade_resting_exits` selects orders rows, OP
  L3831-3858) → hard kill (OP L2944; the kill's own resting-exit cancel also reads the orders table, capital/
  kill_switch.py L1598-1669, L1855-1858; A13's). (iii) CO target call (CO L199-220): BrokerError re-raised → OP CO
  `except` (OP L3202-3220) → hard kill; latent (CO_PLUS_TGT not selected on the committed wiring, FP-18).
- **Issue category:** Failure handling (an unknown outcome handled as a known failure); Flow and state (broker state
  against local state: a possibly working order with no row); Intended against actual (log and verdict texts against
  the possible state). Examined also: consistency across components (OP's entry path treats the same exception as
  "unknown", OP L1433-1465), weakness.
- **Intended behaviour and source:** AU1C-IS-004 (OP L1434-1437, FIX-068, the entry path: "Timeout during place_order
  -- we don't know if the order reached the broker. Do NOT mark FAILED, do NOT release capital. Transition to
  UNKNOWN_IN_FLIGHT and let reconciler poll the broker to determine actual state"); AU1C-IS-005 (core/exceptions.py
  L216-218: "Broker API call did not respond within the configured timeout window. Caller should apply the G7 backoff
  sequence (1s / 5s / 30s / soft_kill)"); AU1C-IS-007 (later-dated: orders/order_reconciler.py L2745-2755 and L2768-2770,
  A12's file: "STATE_UNKNOWN -- the submission may or may not have reached the broker. Retrying BLIND risks a double
  sell" and "A timeout on a PLACEMENT is ambiguous: the order may have landed"; tests/unit/test_t2_broker_error_
  classification.py L103-112, "T2, 03-Sep-2026": "A timeout on a PLACEMENT may mean the order landed. Retrying blind is
  the double-sell path"); AU1-IS-003 (LIM L80-83: the SL-only result is for "the SL is placed but the
  TGT is rejected"); AU1-IS-010 and AU1-IS-044 (FIX-190 Bug E, OP L3877-3878; capital/kill_switch.py L1599-1601, L1855-
  1857: cancel resting SL/TGT before a flatten "so ... we leave no orphan exit orders"); OP L432-434 (the TGT-retry
  idempotency guard "checks this to detect an already-live TGT", i.e. from orders rows). Contrary or neutral: forensics
  document L126-128 ("SLUnplaceableError ... or any other BrokerError → step 5 directly") and L129 ("TGT rejected/
  unplaceable" → SL-only), which do not single out timeouts. All HISTORICAL.
- **Actual code path:** broker/zerodha_adapter.py L290-330, L638-661 (A04's; OA-08 and OA-20 record that `place_order`
  marks FAILED on every SDK exception, timeouts included, A04 RECONCILED TOPIC RECORD L60, cited unchanged); LIM
  L382-408, L465-490; OP L2909-2945, L2961-2975, L3202-3220, L3831-3858.
- **Actual behaviour and effective value:** FACT: neither LIM nor OP distinguishes BrokerTimeoutError from a rejection
  on the exit legs. FACT (i): after a target timeout the trade is recorded as SL-only with a queued retry, and no row,
  fill-map entry or tracking exists for the target. FACT (ii): after an SL timeout the emergency exit and the kill run,
  and no row exists for the SL. INTERPRETATION: if the timed-out order did reach the broker, (i) leaves a working target
  that nothing tracks (its fill would publish no event that closes the trade; the queued retry may place a second
  target, P2's consequence, since its guard reads orders rows), and (ii) leaves a working SL that neither resting-exit
  cancel can see, which may later open a position in the other direction after the flatten (the outcome the Bug E
  texts name). Whether a timed-out exit order reaches the broker: UNKNOWN / NOT ESTABLISHED (runtime; A04's contract).
  No STUDY statement covers this route (EV-P1 has no timeout statement; grep).
- **Evidence and reasoning:** code lines above; A04 RTR L60 (OA-08, OA-20); FP-01 (the same orphan mechanism for a
  non-BrokerError); FP-20, FP-24 (the MATCH routes this narrows).
- **Result and classification:** ISSUE. FACT (the catch, the routes, the selects); HISTORICAL (sources);
  INTERPRETATION (the possibly working order's effect). Basis: a conflict between sources that the code resolves one
  way on the exit legs: the later-dated texts (FIX-068, 16-May-2026 as A04-16 records it; the reconciler classifier and
  the T2 test, 03-Sep-2026) treat a placement timeout as an unknown outcome to be resolved against the broker, while
  LIM's catch (FIX-190 Bug C, which speaks of a "rejected" target and does not name timeouts) treats it as a rejection;
  no later source names and replaces the "unknown" texts, so this is not a recorded-conflict MATCH; the SL-only verdict and the "no protection" CRITICAL state outcomes the code has not established;
  Bug E's stated purpose (no orphan exit after a flatten) is not met if the SL reached the broker. KNOWN DEFECT
  considered: (a) holds for the SL sub-case (the Bug E cancels are the mechanism against orphan exits) and fails for
  the target sub-case (no mechanism treats an unknown-state target differently from a rejection); (b) fails (whether a
  timed-out order reached the broker is not certain, so the outcome is not certain whenever the case occurs). Not
  given.
- **Severity or impact:** no latent word (a network timeout is an operating condition the adapter itself provides for,
  L307-311, L325-327, not an input, configuration value, switch setting, wiring or server answer form); sub-case (iii)
  latent (needs a CO_PLUS_TGT wiring). Not minor: protective orders possibly working without a row; detection of an
  orphan; recovery; the stored verdict and the CRITICAL text.
- **Owner:** A11 (the exit legs' exception handling in LIM and OP; files A10's); A04 (the adapter's FAILED marking and
  translation: OA-08, OA-20 unchanged, cited); AU2 / P2 (the TGT retry's duplicate risk and the emergency exit:
  consequence only); A13 (the kill: call and consequence).
- **Cross-reference:** FP-01; FP-20 (narrowed); FP-24 (narrowed); FP-03 (verdict); FP-19 (the CO route); A04 OA-08,
  OA-20 (RTR L60); STUDY 3.3, 3.8.
- **Depends on:** none (not a shutdown route; P7-S132 does not apply).
- **Rama:** A04's intent question on a timed-out placement (Open Issues Register A04-16, OA-08: "was the order's own
  record meant to say "failed", or "unknown until checked with the broker"?"; History: OPEN QUESTION, Rama answered
  OPEN on 13-Nov-2026) is A04's and is not answered, changed or relied on here; the A04 AUDIT records that the sources
  conflict and the code follows the earliest. Intent on how the exit legs were meant to treat a timeout would be needed
  (draft question; not asked).

##### proposed FP-41 — The receiving side drops a fill of OP's own ENTRY row after a restart without any record, under a comment that describes the branch as "Not our trade ... or already handled" (ISSUE)

- **Area and flow:** startup: `order_monitor.rehydrate_from_store(store)` (main.py L3952) re-tracks every non-terminal
  orders row, ENTRY rows included (core/state_store.py L1041-1078, statuses L1074-1075, no leg predicate; A04's), then
  `order_placer.rehydrate_fill_map(store)` (main.py L3955) rebuilds only SL, TGT and EOD rows (OP L818-820; FH-37,
  cited only). A working ENTRY that then fills publishes OrderFilled (internal id = broker id for rehydrated rows, OP
  L786-788) → `_on_order_filled` `get` returns None → return with no log (OP L1775-1780, comment L1779 "Not our trade
  (could be from another component or already handled)"); route (b) returns at L1813-1815 (comment L1814 "Not our
  trade or already handled"); route (c) at L1945-1946 (no comment). The only other production subscriber of
  OrderFilled is orders/slippage_recorder.py L113 (slippage only).
- **Issue category:** Weakness (a protective-relevant event discarded without a record); Intended against actual (the
  comment against the case that reaches the branch); Failure handling (restart). Examined also: flow and state,
  consistency across components (monitor against fill map).
- **Intended behaviour and source:** OP L1779 and L1814 (the comments above); AU1-IS-027 (OP L790-794: the ENTRY skip is
  deliberate for the capital path, "their reservation_id is gone post-restart"); OP L2852-2853 ("position is live with
  NO SL. This is a capital-protection breach"); AU1-IS-007 (OP-NS5 L141-145: "reconciler is the backstop"). No source
  found states that a post-restart entry fill is to be discarded silently. HISTORICAL.
- **Actual code path:** main.py L3952, L3955; core/state_store.py L1041-1078; OP L773-839, L1767-1786, L1808-1815,
  L1936-1946.
- **Actual behaviour and effective value:** FACT: for such a fill OP writes no log, no alert, no row update and places
  no protection; the handler's comment classifies it as not OP's or already handled, while the trade and its ENTRY
  row were written by OP's own place() and the fill is unhandled. INTERPRETATION: the receiving side discards the one
  event that tells it a new position exists; whether the position is then protected (the reconciler's adoption, A12's;
  P7's) stays FP-16's UNKNOWN. Occurrence (a working ENTRY across a restart): UNKNOWN / NOT ESTABLISHED. Statements:
  P1-S004 ("a missing row returns without a log"), P1-S017, P1-S117 (facts stated; not classified).
- **Evidence and reasoning:** code lines above; FP-16 (the UNKNOWN this separates from); P1-S004, P1-S017, P1-S117.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: a weakness the code demonstrates
  (an unprotected-position event dropped with no record at any level) and a comment that does not describe the case
  that reaches its branch, against OP's own statement that a live position without SL is a capital-protection breach.
  KNOWN DEFECT: not considered: (a) fails (no mechanism for the case; the branch is the generic not-ours return).
- **Severity or impact:** no latent word (a restart with a working entry needs no input, configuration value, switch
  setting, wiring or server answer outside the committed ones); not minor (detection of an unprotected position;
  recovery after restart; operator awareness).
- **Owner:** A11 (the receiving side; files A10's); A04 (the monitor's rehydration, fact relied on); A10 (FH-37, cited
  only); A12 (the reconciler, cited); AU7 consolidates restart (Q7).
- **Cross-reference:** FP-16 (UNKNOWN stands); FP-22; Q1 (a), (d); Q7; STUDY 3.1, 3.8.
- **Depends on:** none. (The same lookup, OP L1775-1780, is the subject of P7-S132 P7-SQ1 for exits that A12 places, where the comment's "another component" is accurate; FP-41 concerns OP's own ENTRY row after a restart, a different case, and does not depend on that question, which stays OPEN FOR RAMA and is not answered here.)
- **Rama:** covered by the draft's Q-04 (what was meant to protect a post-restart entry fill); no new question.

Missed items without a new record (each placed in an existing record's correction): the DUPLICATE_SL/DUPLICATE_TGT
test and the read-failure route of the after-check (FP-04); OP-EF2a to OP-EF2c (FP-06); the CO-route misattribution
count (FP-07); the route (b)/(c) exits of FP-09's TypeError (FP-09); route (a)'s get/untested-pop (FP-22, 2.2 row (2));
the kill-state texts and the full L2129-2135 comment (FP-36, result change).
STATUS: DONE (13-Dec-2026 21:32 IST)

## Section D — Intent-source re-search (level 2)
STATUS: DONE (13-Dec-2026 21:38 IST)

All legacy searches by `git grep` with the four D-07 exclusions (`':(exclude)config/accounts.csv'
':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'`) or by `awk`/`sed` on
named files; no recursive grep in the legacy clone; algocore_system read by `grep`/`sed` on named files only.

| Family (Document 04 section 5.1) | How searched (checker) | What was found | Sources added |
|---|---|---|---|
| Configuration by key | `git grep -n -i 'timeout\|tgt_retry\|exit_retry\|circuit\|protocol\|kill'` over config/system_config.yaml; P1's keys by name in core/config_loader.py (L344-363, L1686-1701), core/schema.sql (L227-232, L334-346), main.py (L3018-3045, L3061-3087, L3143-3155) | As the writer found, plus: `tgt_retry.enabled` (L486-487, committed `true`, comment "re-place a TGT left unplaced by FIX-190 Bug C (SL still protects)"; `max_attempts` "give up after 5 (position stays SL-protected)") is read only by TGTRetryManager (main.py L3153), not by P1, whose SL-only verdict says "TGT retry queued" (FP-03 latent part). `circuit_proximity_reject_enabled` (L661, NOCIL entry gate) is A10's entry side, not a P1 read. No key selects the exit-leg treatment of a timeout. | AU1C-IS-009 |
| Environment variables (by name) | `git grep -n 'os\.environ\|getenv'` over OP, LIM, CO, FEE, OM, price_math, core/events.py, broker/product_resolver.py | None (as the writer found). | — |
| Strategy files | `git grep` of `tgt_risk_reward` and `order_protocol` over config/strategies/ | 16 files `tgt_risk_reward: 1.5`; 13 declare CO_PLUS_TGT (as the writer and A10 AS-01 record). | — |
| Documents and the five existing legacy technical records | `git grep -n -i` over docs/ for `BrokerTimeoutError\|state_unknown\|may have landed`, `post-restart.*entry\|rehydrate_fill_map`, `nothing new can be placed\|fill/commit path`, `hard.kill.*block`; docs/locked_decisions.yaml L660-702; forensics document L119-143; docs/audit/mc8_async_hardkill_16jul2026.md L20-37; docs/audit/full_system_audit_04july2026.md L49-53; algocore_system 00_EXISTING_LEGACY_TECHNICAL_RECORDS/*.md by grep (`place_exits`, `protective`, `SL-only`, `hard.kill`, `after-check`, `exits_verified`, `BrokerTimeout`, `rehydrate_fill_map`) and 02_REPOSITORY_AND_FILE_MAP.md L1659, L1884-1900 | Docs: the "A-2 ambiguity class" (a placement timeout may mean the order is live) is a recurring legacy concept (docs/audit/secondary_filtration_execution_pipeline_audit.md L315; docs/audit/full_system_audit_04july2026.md L51, about the kill's retry), applied to the entry path only; forensics L140-143 (kill "not the immediate response to any rejection") bears on FP-19 and FP-06; M-C8 texts are about the caller thread (FP-36, neutral). Existing technical records: descriptive only (as SN-01); 02_REPOSITORY_AND_FILE_MAP.md L1659 describes the kill switch as "the last-mile gate before any order" whose importers "call is_active(intent) ... to block entries/exits" (descriptive; consistent with FP-36's correction; not used as intent). RO-04 verified: L1896 lists OP 1906 among "Telegram sends via notifier.send" (see section F). | AU1C-IS-011 |
| Comments and docstrings | OP module docstring L1-214 (BL-8, EF-2, AR-1, NS blocks), CO L25-38, LIM L20-43, ExitLegsResult/EntryResult docstrings, P1 method docstrings and inline comments re-read; capital/kill_switch.py L1-40, L510-526, L690-720; orders/order_reconciler.py L2728-2772 (A12's) | Missed: OPC4 (CO L30-35); OP-BL8f (OP L82-86) and OP-BL8e's CO sentence (L79-80) for FP-19; OP-EF2a to OP-EF2c (OP L175-199) for FP-06; FIX-068 (OP L1433-1437) for FP-40; the after-check's LAYER 4 comments (OP L4278-4284, L4307-4310) for FP-04; the handlers' "Not our trade" comments (OP L1779, L1814) for FP-41; the kill switch's KS6/HARD_KILL texts (A13's) for FP-36; the reconciler's STATE_UNKNOWN classifier (A12's) for FP-40. | AU1C-IS-001 to AU1C-IS-008, AU1C-IS-012 |
| Function and variable names | P1's names re-read with the exception classes: `limit_triple.tgt_failed_sl_standing`, `_partial_sl_only`, `_is_ltp_validation_error`, `_fire_hard_kill_for_unprotected_position`, `BrokerTimeoutError` | "unprotected position" names the helper on CO calls where the bracket stop protects (FP-19, FP-07); the target catch's log name and "TGT rejected" detail apply to timeouts too (FP-40). | — |
| Log and alert texts | Re-read every log/alert on P1's routes incl. LIM L394-405, L476-499 and OP L1779 (none) | Added: the target-failure CRITICAL "TGT rejected" for a timeout (FP-40); no log at all on the post-restart lookup miss (FP-41). | — |
| Tests (stated expectations only; never run) | `git grep -l` over tests/ for `_persist_sl_only_protected\|_verify_exits_placed\|place_deferred_exits\|tgt_failed_sl_standing\|BrokerTimeoutError`; read tests/unit/test_t2_broker_error_classification.py L1-112, tests/unit/test_order_placer.py L3677-3712, tests/unit/test_order_placer_fix061.py L418-432, tests/integration/test_fix190_incident_replay.py L80-86 | Added: T2 (03-Sep-2026) "A timeout on a PLACEMENT may mean the order landed. Retrying blind is the double-sell path" (L103-112) for FP-40; test_order_placer L3677-3712 states the entry-side FIX-068 expectation (timeout → UNKNOWN_IN_FLIGHT); no test states an exit-leg timeout expectation. AU1-IS-037 misquoted (below). | AU1C-IS-007 (with the classifier) |
| Earlier approved records | A10 AUDIT L1185, L1301, L1329, L1780, L1824, L1843; A10 RTR L101, L197; A04 RTR L60; Open Issues Register A04-16 (L1772-1784), A04-18 (L1526), A10-17/-30/-31/-37 (L5931-L5951) | A10 AL-15 hands "whether the hard kill blocks the protective placement that follows" to A11 and A13 (A10 AUDIT L1824, L1843) (FP-36); A04-16 records Rama's OPEN answer on the timed-out placement's record and that the sources conflict (FP-40, cited, not answered). | — (records cited, not intent sources) |
| Rama's recorded intent (Decision Register, Open Issues Register answers) | `grep -n -i 'timeout\|hard kill\|hard_kill\|first protection'` over DECISION_REGISTER_2026-11-04.md; OIR rows above | No Decision Register entry on P1's protective behaviour, timeouts or placement under a kill (as the writer found). A04-16 and A04-18: History OPEN QUESTION (Rama answered OPEN) — A04's, unchanged. | — |

Sources added (checker's IDs; all HISTORICAL legacy texts):

| ID | File:lines | Quoted words | Records affected |
|---|---|---|---|
| AU1C-IS-001 | orders/order_protocol_co.py L30-35 (OPC4) | "If CO placement fails: raise immediately, do not place TGT. If TGT fails after CO: log ERROR (position at risk, no TGT); return success=False surfacing the CO broker_order_id via entry_broker_order_id so the caller (OrderPlacer, BL-8) can cancel the live CO before marking the trade FAILED. Reconciler is the backstop, not the primary recovery path." (entry-time rule; stale since FIX-016 moved the target to the fill, CO L155-163) | FP-19 (G-4) |
| AU1C-IS-002 | orders/order_placer.py L77-86 (OP-BL8e, OP-BL8f; BL-8 "locked 2026-04-19") | L77-81: "hard_kill ONLY fires when DB persist fails AFTER broker accepted orders. Protocol-only failures (broker rejected cleanly) and CoPlusTgt soft failures (CO live, TGT dead) do NOT fire hard_kill: the protocol or place() already cancelled the broker side, so capital tracking is intact."; L82-86: "CoPlusTgt soft-failure path (success=False with CO live) now passes the live broker_order_ids to _handle_placement_failure so the CO is cancelled." (entry-side; AU1-IS-043 already cites L77-81 for FP-05) | FP-19, FP-07 (G-9) |
| AU1C-IS-003 | orders/order_placer.py L175-199 (OP-EF2a to OP-EF2c, "EF-2 (locked 2026-04-19, Phase E.6)") | L182-187: "1. Pop any _fill_map entries this trade added pre-raise. 2. untrack() every successfully-tracked leg (idempotent). 3. Emit CRITICAL log ... 4. Delegate to _handle_placement_failure (BL-8 helper): cancel broker orders + mark trade FAILED + release reservation."; L189-192: "Does NOT fire kill_switch.hard_kill. ... This is "protocol-only failure" class per OP-BL8e; hard_kill is reserved for DB/broker drift scenarios"; L195-196: "Trigger today is near-impossible (new_order_id uses UUID4, collision probability ~0)." (entry-side) | FP-06 |
| AU1C-IS-004 | orders/order_placer.py L1433-1437 (FIX-068, entry path) | "FIX-068: Timeout during place_order -- we don't know if the order reached the broker. Do NOT mark FAILED, do NOT release capital. Transition to UNKNOWN_IN_FLIGHT and let reconciler poll the broker to determine actual state." | proposed FP-40; FP-20, FP-24 (narrowed) |
| AU1C-IS-005 | core/exceptions.py L215-218 (BrokerTimeoutError docstring) | "Broker API call did not respond within the configured timeout window. Caller should apply the G7 backoff sequence (1s / 5s / 30s / soft_kill)." | proposed FP-40 |
| AU1C-IS-006 | capital/kill_switch.py L6, L512-516, L694-698 (A13's file) | L6: "HARD_KILL (block ALL orders, attempt broker cancellation)"; L514-516: "intent="entry" -> True for SOFT_KILL or HARD_KILL / intent="exit" -> True only for HARD_KILL (soft_kill allows exits)"; L694-698: "Activate HARD_KILL: block ALL orders, attempt to cancel open broker orders. The kill STATE is tripped synchronously before this returns, so is_active() blocks new orders the instant the caller regains control" | FP-36 (result change) |
| AU1C-IS-007 | orders/order_reconciler.py L2745-2755, L2768-2770 (A12's file); tests/unit/test_t2_broker_error_classification.py L103-112 ("T2, 03-Sep-2026", file header L2) | L2748-2752: "STATE_UNKNOWN -- the submission may or may not have reached the broker. Retrying BLIND risks a double sell, so it is not retried here either."; L2768: "A timeout on a PLACEMENT is ambiguous: the order may have landed."; test L104-105: "A timeout on a PLACEMENT may mean the order landed. Retrying blind is the double-sell path" | proposed FP-40 |
| AU1C-IS-008 | orders/order_placer.py L4278-4284, L4307-4310 (after-check, "LAYER 4 (RAMCOIND fix, 25-Jun)") | ">1 live SL = a same-path double place. ... this is the cheap placement-time guard."; ">1 live TGT = a same-path double place." | FP-04 (MATCH part) |
| AU1C-IS-009 | config/system_config.yaml L486-490 (`tgt_retry`); main.py L3153 | "standalone TGT retry — re-place a TGT left unplaced by FIX-190 Bug C (SL still protects)"; "give up after 5 (position stays SL-protected)"; `enabled=tgt_cfg.enabled` | FP-03 (latent part), FP-12 |
| AU1C-IS-010 | orders/order_manager.py L277 (record_exits_verification docstring) | "verified = 1 (SL+TGT landed ok)" — WITHDRAWN AS A NEW SOURCE at section F (21:44 IST): these words are already quoted in AU1-IS-015 (OM L275-281). The finding is a missed use only: AU1-IS-015 bears on FP-04 (what the verdict asserts) and is cited there by FP-04's cross-reference to FP-33 but not as FP-04's intent source. The ID is kept and not reused. | FP-04 (missed use of AU1-IS-015) |
| AU1C-IS-011 | docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L141-143 (the document is AU1-IS-009, which quotes L140 "a repair exists (emergency flatten before every kill)"; L141-143 are not quoted) | "HARD_KILL is now the terminal for the genuinely-unprotectable case (SL cannot be placed) and for DB/broker-drift — not the immediate response to any rejection." | FP-19, FP-06, FP-07 |
| AU1C-IS-012 | orders/order_placer.py L1779, L1814 | "Not our trade (could be from another component or already handled)"; "Not our trade or already handled" | proposed FP-41 |

Corrections to cited sources (writer's IDs):

| Writer's ID | Problem | Correct reading |
|---|---|---|
| AU1-IS-005 | Misplaced lines in the records: FP-01 cites "OP L2850-2857" (and "L2856-2857" in (c)) for the "only SL" sentence; FP-05, FP-06, FP-28 cite "L2858-2860" for the persist/track sentence; section 9 gives "L2858-2860" for "TGT succeeded after SL failure is not possible". Mischaracterised in FP-20 as "earlier, replaced". | "only SL" sentence OP L2857-2859; persist/track sentence OP L2860-2861 (section 9's own second range is right); the BrokerError bullet L2852-2856. The text is not replaced: it still describes the SL-leg raise and any raise. |
| AU1-IS-004, AU1-IS-042 | Characterised in A-019 and FP-20 as later-dated sources that "name" OPL3 and the place_exits docstring | Both name OP-LM3 (docs/locked_decisions.yaml L669 "the decision below" = OP-LM3 L676; OP L51 "See locked_decisions.yaml OP-LM3"); OP L48-52 covers the empty-id case only. OPL3/L295-298 are replaced by LIM L80-86 (FIX-190) and subject identity (G-3). |
| AU1-IS-014 | FP-04 cites the docstring's severity paragraph as "L4244-4247" | L4243-4246 (section 9's entry is right). |
| AU1-IS-037 | Quote of tests/integration/test_fix190_incident_replay.py L83-84 omits the leading words without an ellipsis | L83: "No circuit data to clamp -> TGT rejected -> PARTIAL (SL stands), no raise"; the omitted words state the test's condition (no band data). |
| AU1-IS-038 | Selective quote of OP L2129-2135 in FP-36 | In full the comment says the system "is halting new orders and cancelling in-flight ones" and "nothing new can be placed" before "DB recording of the fill still proceeds"; the omitted words contradict FP-36's MATCH (FP-36 result change). |
| AU1-IS-043 | Used for FP-05 only; its CO sentence (L79-80) bears on FP-19 | See AU1C-IS-002; SN-02 (G-9). |
| AU1-IS-047 | FP-05 cites "OP L2980-2983" | L2980-2982 (section 9's entry is right). |
| AU1-IS-007 | Not used for FP-19 | OP-NS5's update OP L152-157 (kill retained "as an ANOMALY CIRCUIT-BREAKER" on "an exit-placement rejection") supports the CO kill on a target rejection, against AU1C-IS-011; neither names the CO route. |
STATUS: DONE (13-Dec-2026 21:38 IST)

## Section E — Inherited and added-side items check
STATUS: DONE (13-Dec-2026 21:41 IST)

Original fields checked against EV-HO (algocore_system evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md: B-091 to
B-099 at L1412-1530; R-15 L1856-1870, R-49 L2248-2262, R-52 L2287-2298, R-53 L2301-2312), the A10 AUDIT and the Open
Issues Register rows A10-17, A10-30, A10-31, A10-37 (L5931-L5951), and the manifest lines B-124, B-158, B-161, B-162
(primary part and "also:"). Every other topic's record, classification, status and treatment is cited unchanged here.

| Item | Verdict | Note (file:line at 970aabf) |
|---|---|---|
| B-091 A10 AS-01 (AU1 primary; also AU3) | CONFIRMED | Topic, ID, owner, classification "ISSUE ...", status "OPEN QUESTION" and treatment (A10 batch 4, item 1, T3; OIR A10-17) quoted unchanged with EV-HO's own "…". A11-side facts: OP L961 `order_protocol = self._default_protocol`, defaults OP L572/L617 and FEE L61, no default passed by main.py (L3040-3045, L3061-3087) → LIMIT_TRIPLE on every first protection; CO exit path and CO-gated SmartTgt registration (OP L2204-2208) unreachable; the gate does not test `smart_tgt.enabled` (read only at OP L1749 for alert text). Records FP-18, FP-35, FP-10, FP-09/FP-19 as stated. A10-17 not answered or changed. |
| B-092 A10 AS-09 (AU1 primary; also AU4) | CONFIRMED | Fields quoted unchanged (status "OPEN QUESTION"; OIR A10-30). A11-side facts: P1's three cancel calls OP L2608-2610, L3038-3041, L3267 all reach `_cancel_broker_orders` (adapter lookup through the protocols OP L4592-4595); `cancel_order` default `variety="regular"` (broker/zerodha_adapter.py L1021-1024) is the variety of every P1 exit row (OP L2593, L3003, L3014, L3244); the one-argument call L3267 cannot bind (OP L4576-4580; FP-09). A10's part (i) and A04's OA-22 / CS-11 cited unchanged. |
| B-093 A10 AS-11 | CONFIRMED | Fields quoted unchanged (OIR A10-31). A11-side facts: ORDER PLACED sent at entry acceptance (OP L1742-1763) with tick marks after SL and TGT (body OP L844-869, L867) while exits are deferred to the fill (OP-NS1 L116-120); the smart-target line announces a registration the CO gate never reaches on the committed wiring (FP-18). A14 delivery and A10 body unchanged. |
| B-095 A10 AL-08 | CONFIRMED | Fields quoted unchanged (OIR A10-37). A11-side facts: `entry_fill` 0.0 disables the side checks (orders/price_math.py L356-358; LIM L281-282); LONG target `sl * rr` (price_math L113-115) verified 1 (FP-15); SHORT target negative → with band data the TGT-unplaceable route to SL-only (LIM L346-367, L452-463), without band data the adapter's ValueError (broker/zerodha_adapter.py L2106-2109) after the SL was accepted (LIM L465-474 not caught at L475 → FP-01). |
| B-097 A10 AL-15 (AU1 primary; also AU2) | CORRECTED | Original fields quoted unchanged (A10 AL-15: "MATCH (an AUDIT MATCH record ...)"; status and treatment "n/a (MATCH)"); A10's MATCH, owner and treatment stay A10's and are not changed. Change on the A11 side only: the record column "FP-36 (MATCH)" becomes "FP-36 (ISSUE, with a MATCH part)" (section A, RESULT CHANGES TO ISSUE): the facts in the A11 column ("protective placement still runs after a commit or record failure; P1's code reads no kill-switch state before placing") are right (OP L2116-2171, L1847-1896, L2038-2086; no kill-state read in OP L2825-3328), but read against the adjacent comment OP L2129-2135 ("nothing new can be placed") and the kill switch's texts (capital/kill_switch.py L6, L512-516, L694-698; AU1C-IS-006), the placement under HARD_KILL is an ISSUE on the A11 side; the point A10 AL-15 hands to A11 and A13 (A10 AUDIT L1824, L1843) is answered as an A11-side ISSUE with the kill's own consequence left to A13. The record-failure consequence (FP-12) stands. |
| B-098 A10 AL-18 | CONFIRMED | Fields quoted unchanged (MATCH; n/a). A11-side facts verified: work before the `try` OP L2872-2894 (`try` L2896) and L3166-3188 (`try` L3190), including `_resolve_fill_rr` (L2877, L3171); unwrapped `resolve` and exit side at L2994-2995 and L3235-3236; the TypeError at L3267; the bus collects and raises EventDispatchError (core/events.py L300-345, raise at L338-345; the draft's "L300-340" stops inside the raise statement — precision, not a correction). AL-10 (duration) stays UNKNOWN, A10's. |
| B-099 A10 AL-20 (AU1 primary; also AU2) | CONFIRMED | Fields quoted unchanged (MATCH; n/a). A11-side facts: LIM reads `placeable` for SL (L328) and TGT (L352); SL-unplaceable → SLUnplaceableError (L341-345) → OP generic route (L3341-3342, L2921-2945); TGT-unplaceable → SL-only (L452-463); the clamped prices are the ones sent (L350, L354) and stored in the results (L444-445, L523-524). FH-36 cited only. |
| R-15 A09 PD-04 (added side; manifest B-124: AU3 primary, also AU1, AU4) | CONFIRMED | Original quoted unchanged (EV-HO L1856: "ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION."; status "OPEN QUESTION"; owner text EV-HO L1859); "disposition in AU3" right. A11-side facts: LIM L374-379 calls `calc_sl_limit_price` with the clamped trigger and the offset (main.py L3021, 0.005); a trigger <= 0 raises ValueError in the helper (price_math L201-204) before the SL call. Precision (not a correction): a limit that rounds to 0.0 (SELL, price_math L208-210, trigger below about 0.0503) is refused inside the SL call by the adapter's validation (broker/zerodha_adapter.py L2106-2109, ValueError, before the internal order registration L605-606 and the SDK call), not before the call; both ValueErrors pass LIM's `except BrokerError` (L392) and reach OP's generic route (L2909-2945). |
| R-49 A09 PD-19 (added side; B-158: AU5 primary, also AU1, AU2) | CONFIRMED | Original quoted unchanged (EV-HO L2248, L2252; MATCH; not in AFR); "disposition in AU5" right. A11-side facts: `calc_tgt_price` at OP L2872 and L3166 with the fill price and `_resolve_fill_rr` (L2877, L3171); result passed as `tgt_price` and used as the after-check's intended TGT (OP L3120-3126). |
| R-52 A10 AX-04 (added side; B-161: AU3 primary, also AU1) | CONFIRMED | Original quoted unchanged (EV-HO L2287, L2292); "disposition in AU3" right. A11-side facts: `trigger_pct` / `step_pct` read at OP L2230-2231 only inside the CO-gated block (gate L2204-2208), unreachable on the committed wiring (FP-18). |
| R-53 A10 AX-07 (added side; B-162: AU3 primary, also AU1) | CONFIRMED | Original quoted unchanged (EV-HO L2301, L2306); "disposition in AU3" right. A11-side facts: main.py's OrderPlacer construction (L3061-3087; the draft's "L3061-3088" includes the next statement, L3088 `set_instrument_cache`) passes no `breakeven_manager`, so the guard (comment L2173, condition L2174-2179) never holds; `strategy_obj` is not a `_FillEntry` slot (OP L498-503). |

Section E totals: 11 rows; CONFIRMED 10, CORRECTED 1 (B-097, A11-side record result only; A10 AL-15 unchanged).

## Section F — Writer's sections 5 to 12; recomputed totals
STATUS: DONE (13-Dec-2026 21:44 IST)

### F.5 Draft section 5 (handoffs), row by row

| Draft row | Verdict | Note |
|---|---|---|
| A10 AS-01 (B-091) | CONFIRMED | As section E. |
| A10 AS-09 (B-092) | CONFIRMED | As section E. |
| A10 AS-11 (B-093), AL-04 | CONFIRMED | As section E; FP-13. |
| A10 AL-08 (B-095) | CONFIRMED | As section E. |
| A10 AL-15 (B-097) | CORRECTED | A10's MATCH stays A10's. The A11 addition changes: the protective call runs and reads no kill-switch state, and this is now an A11-side ISSUE (FP-36, RESULT CHANGES TO ISSUE): placement under HARD_KILL against the adjacent comment (OP L2129-2135) and the kill's texts (AU1C-IS-006). The point A10 AL-15 hands to A11 and A13 (A10 AUDIT L1824, L1843) gets an A11-side answer. The kill's own consequence stays A13's. |
| A10 AL-18 (B-098), AL-10 | CONFIRMED | As section E (core/events.py raise at L338-345). |
| A10 AL-20 (B-099) | CONFIRMED | As section E. |
| A10 AL-06, AL-09 | CONFIRMED | Cited only, as FP-35 and FP-22 state. |
| A10 AX-04 (R-52), AX-07 (R-53) | CONFIRMED | "disposition in AU3" right (manifest B-161, B-162). |
| A10 (files; FH-38) | CONFIRMED | The FH-38 lines were verified in section B. |
| A09 PD-04 (R-15), PD-19 (R-49) | CONFIRMED | AU3 and AU5 primary (manifest B-124, B-158). FH-36 cited only. |
| A04 (contracts cited) | CORRECTED | Add two items. (1) Proposed FP-40: the adapter's FAILED marking of the internal order on every SDK exception and its translation of network errors and timeouts to BrokerTimeoutError (broker/zerodha_adapter.py L307-311, L325-327, L655-661). A04 OA-08 and OA-20 (A04 RTR L60) are cited unchanged. OIR A04-16 (Rama answered OPEN) is cited, not answered. (2) Proposed FP-41: the monitor's restart re-tracking of ENTRY rows (fact relied on). |
| A13 (kill switch) | CORRECTED | The kill switch's resting-exit cancel (capital/kill_switch.py L1598-1634, body to L1669) is right as cited. Three additions. (1) FP-36's handed point: the KS6 / HARD_KILL texts (L6, L512-516, L694-698) against P1's placement under a kill; the flatten thread (L1193-1201) and its single resting-exit cancel per trade (L1855-1858) against legs inserted later. A11 cites the contract and the consequence and decides nothing for A13. (2) Proposed FP-40: the same cancel cannot see an SL that timed out and has no row. (3) The TGT retry consults the kill (orders/tgt_retry_manager.py L272-276, P2's), cited for the inconsistency. |
| A12 (reconciler) | CORRECTED | Add two items. (1) Proposed FP-40: the reconciler's STATE_UNKNOWN classifier for a timed-out placement (orders/order_reconciler.py L2745-2755, L2768-2770; A12's; cited as a later-dated HISTORICAL source, AU1C-IS-007). (2) Proposed FP-41: the reconciler's adoption, as for FP-16. |
| A01 (wiring, event bus) | CONFIRMED | Precision only. The OrderPlacer construction is main.py L3061-3087 (L3088 is the next statement). EventDispatchError is raised at core/events.py L338-345. |
| A02 (keys) | CORRECTED | Add `tgt_retry.enabled` (config/system_config.yaml L486-487, A02's definition). FP-03's latent part cites its only read site (main.py L3153, TGTRetryManager), which P1's "TGT retry queued" verdict does not consult. |
| A03 (columns) | CONFIRMED | As cited. |
| A14 (delivery) | CONFIRMED | The send signature is alerts/telegram_notifier.py L348-356. |
| A15 (display) | CONFIRMED | Cited only. |
| AU2 (P2) | CORRECTED | Add three items. (1) Proposed FP-40: the TGT retry's guard reads orders rows (OP L432-434), so a timed-out but working target could be placed twice. This is a consequence only and stays P2's. The emergency exit's Bug E cancel reads orders rows (OP L3831-3858). (2) FP-36: the TGT retry checks `is_active("exit")` (tgt_retry_manager.py L272-276); first protection does not. (3) FP-03: TGTRetryManager's own `enabled` flag (main.py L3153). |
| AU3 (P3) | CONFIRMED | As cited. |
| AU4 (P4) | CONFIRMED | As cited. |
| AU5 (P5) | CONFIRMED | As cited. |
| AU7 (P7) | CORRECTED | Add proposed FP-41 (restart: a post-restart ENTRY fill is dropped with no record). FP-16's UNKNOWN stays for AU7 to consolidate (Q7). |

### F.6 Draft section 6 (totals), recomputed

| Item | Writer | Checker (verdicts of section A) | With proposed FP-40, FP-41 adopted |
|---|---|---|---|
| ISSUE | 18 (FP-01 to FP-15, FP-17, FP-18, FP-19) | 19 (adds FP-36). Of these, "ISSUE with MATCH part(s)": FP-04, FP-08, FP-11, FP-17, FP-36 | 21 |
| UNKNOWN / NOT ESTABLISHED | 1 (FP-16) | 1 (FP-16, narrowed; static part as proposed FP-41) | 1 |
| MATCH | 20 (FP-20 to FP-39) | 19 (FP-20 to FP-35, FP-37 to FP-39; recorded conflict: FP-20, basis corrected per G-3) | 19 |
| Total | 39 | 39 | 41 |

KNOWN DEFECT (provisional):
- Given: none. Contested: none. Agreed.
- Considered and not given (writer: 12): agreed for all 12. Each record's stated condition was checked against A01 AUDIT section 1.6. FP-09's provisional label (P1-S055) is not supported because (c) fails. With FP-40 adopted the count is 13: (a) holds for the SL sub-case and fails for the TGT sub-case; (b) fails.
- Not considered, "(a) fails (no mechanism)" (writer: 7): agreed. FP-36 adds one: no kill-state check at P1's placement (8). With FP-41 adopted the count is 9.
- Not applicable: FP-16 and the MATCH records (19).

Severity:
- latent: the writer gives 10 records. The checker gives 11. FP-07 gains a latent label part: the four CO calls are reached only on a CO_PLUS_TGT wiring. FP-03 gains a second latent basis, `tgt_retry.enabled` false, but is already counted. With FP-40 adopted the count is 12 (sub-case (iii), CO).
- minor: 2 records (FP-10 (ii), (iii); FP-11). Agreed.
- No severity word, "not minor": the writer lists FP-03 (route (ii) and the log level), FP-04, FP-06, FP-07, FP-08, FP-12, FP-13 and FP-18. FP-07's entry is now its docstring part. FP-36 is added. With the proposals, FP-40 (sub-cases (i), (ii)) and FP-41 are added.
- No severity word (UNKNOWN): FP-16.
- The "not minor" list beside "latent" (FP-01, FP-02, FP-05, FP-09, FP-14, FP-15) is agreed. FP-07's label part adds to it.

Slice lines:
- 54 of 54 dispositioned (A 17, B 7, C 0, D 0, E 0, F 17, G 13, H 0). The counts were verified against inputs/allocation/AU1_ALLOCATION.txt.
- Checker verdicts: 43 CONFIRMED, 11 CORRECTED (section B).
- E-IDs: 0 of 0.
- FH rows: 17 of 17 have an outcome. FH-01 adds proposed FP-41; FH-06 and FH-10 add proposed FP-40 (section B). FH-36 and FH-38 are "cited only (D-49, D-52 D1)", which is right.
- Added-side items: R-15, R-49, R-52, R-53, with the primary parts right (section E).

### F.7 Draft section 7 (could not establish)

| Item | Verdict | Note |
|---|---|---|
| CE-01 | CONFIRMED | Each route is reachable statically; occurrence is runtime. |
| CE-02 | CONFIRMED | Committed values are FACT; overlays are excluded (D-07). |
| CE-03 | CONFIRMED | DEBUG at LIM L263-267. |
| CE-04 | CONFIRMED | The adapter snap is at broker/zerodha_adapter.py L564-569 (comment L564, call L567-569), after validation (L560-562). |
| CE-05 | CONFIRMED | As FP-01 (c). |
| CE-06 | CONFIRMED | P7-S132 OPEN FOR RAMA; not answered. |
| CE-07 | CONFIRMED | order_monitor L281-293. |
| CE-08 | CONFIRMED | |
| CE-09 | CONFIRMED (narrowed) | The protection question stays UNKNOWN. The static silent drop is separated as proposed FP-41 and is not a could-not-establish item. |
| CE-10 | CONFIRMED | |
| CE-11 | CONFIRMED | core/events.py L300-345. |
| CE-12 | CONFIRMED | docs/SYSTEM_MAP.md L1407; incident note L184-185, L199-200 (HISTORICAL; broker order numbers not copied). |
| CE-13 | CORRECTED | Add Rama's intent for placement under a hard kill (FP-36) and for an exit-leg timeout (proposed FP-40). |
| proposed CE-14 | ADDED | Whether a timed-out exit order (SL or TGT) reached the broker (proposed FP-40). This is a runtime and broker fact; A04's contract (OA-08, OA-20) is cited unchanged. |
| proposed CE-15 | ADDED | The order of the hard kill's flatten against P1's later insert of the exit rows (FP-36): the flatten runs on its own thread (capital/kill_switch.py L1193-1201) and cancels each trade's resting exits once, from the orders table (L1855-1858). Whether P1's legs are inserted before or after that step is a runtime ordering. |

### F.8 Draft section 8 (draft Rama questions; NOT asked)

| Item | Verdict | Note |
|---|---|---|
| Q-01 | CONFIRMED | Neutral wording; tied to FP-01 (and FP-02 without asking the P7-S132 shutdown sequence). |
| Q-02 | CONFIRMED | Tied to FP-04, FP-15, FP-03. It also serves FP-33 (OM L277 "SL+TGT landed ok"). |
| Q-03 | CONFIRMED | FP-06, FP-07. |
| Q-04 | CONFIRMED | FP-16. It also covers proposed FP-41. |
| Q-05 | CONFIRMED | FP-19. The added sources (G-4) do not settle it. |
| proposed Q-06 | ADDED (draft only; not asked) | "If the system has already stopped trading with a hard kill when an entry fill arrives (for example because recording the capital commitment failed), was the stop-loss and target for that position still meant to be placed, or was the kill meant to block them and leave the position to the kill's own flatten?" (FP-36) |
| proposed Q-07 | ADDED (draft only; not asked) | "When placing a stop-loss or a target order times out, so that the system does not know whether the broker received it, was that meant to be handled like a rejection (today: flatten and stop trading for the stop-loss; mark the target for retry), or as an unknown outcome to be checked with the broker first?" (proposed FP-40). This is distinct from OIR A04-16, which asks about the order's own record. A04-16 stays OPEN (Rama answered OPEN) and is not repeated, answered or changed. |

### F.9 Draft section 9 (intent sources AU1-IS-001 to AU1-IS-055)

Every entry was opened at 970aabf, mostly while checking the records in section A. In addition, these were re-read here: AU1-IS-005 (OP L2848-2862), AU1-IS-009 (forensics L46-56, L131-143), AU1-IS-016 (test names at L245-456 and L350, L373-374, L418), AU1-IS-022 (core/schema.sql L227-232) and AU1-IS-044 (capital/kill_switch.py L1598-1601).

- CONFIRMED (quote, lines, label HISTORICAL and "Cited by" right): 46 entries. These are AU1-IS-001 to 003, 006, 008, 010 to 014, 016 to 036, 039 to 041 and 044 to 055. The draft's AU1-IS-014 and AU1-IS-047 entries are right; the line errors are in the records citing them (FP-04, FP-05; section A).
- CORRECTED: 9 entries. The table below gives each correction.

| ID | Correction |
|---|---|
| AU1-IS-004 | The quote is right. Its use in A-019, FP-20 and RO-02 as a text that "names" OPL3 or the place_exits docstring is wrong: L669 names "the decision below", which is OP-LM3 (L676). See G-3. |
| AU1-IS-005 | Line ranges. The BrokerError bullet is L2852-2856, not "L2852-2857". The "TGT succeeded after SL failure is not possible" sentence is L2857-2859, not "L2858-2860". "L2860-2861" is right. The text is not "replaced" (FP-20). |
| AU1-IS-007 | "Cited by" omits FP-19. The OP-NS5 update (L152-157) supports the CO kill on a target rejection (G-4). |
| AU1-IS-009 | The entry is right for L48-55, L133-138 and L140. L141-143 (AU1C-IS-011) bear on FP-06, FP-07 and FP-19 and are not quoted. |
| AU1-IS-015 | The entry is right. "Cited by" omits FP-04, the verdict's own text "verified = 1 (SL+TGT landed ok)" (AU1C-IS-010 withdrawn as a new source). |
| AU1-IS-037 | The L83-84 quote drops the leading words "No circuit data to clamp ->" without "…". |
| AU1-IS-038 | The quote of L2134-2135 is exact, but the selection omits L2129-2133 ("the system is halting new orders and cancelling in-flight ones ... nothing new can be placed"), which contradict FP-36's MATCH. |
| AU1-IS-042 | The quote is right. It names OP-LM3 (OP L51) and covers the empty-id case only. It is not a text naming OPL3 (G-3). |
| AU1-IS-043 | "Cited by" omits FP-19 and FP-07: the CO sentence at L79-80 (AU1C-IS-002, G-9). |

Net intent-source additions by the checker: 11 new (AU1C-IS-001 to 009, 011, 012); AU1C-IS-010 withdrawn as a duplicate of AU1-IS-015.

### F.10 Draft section 10 (records depending on P7-S129 / S130 / S132)

CONFIRMED (see G-12):
- FP-02 is the only record that depends on P7-S132 (OPEN FOR RAMA). No answer, owner or relabelling is given.
- No AU1 record depends on P7-S129 or P7-S130. FP-09, FP-17, FP-18 and FP-19 rest on the committed wiring.
- FP-36 (corrected) depends on none.
- Proposed FP-40 and FP-41 depend on none. FP-40 is not a shutdown route; FP-41's restart is not the P7-S132 shutdown sequence.

### F.11 Draft section 11 (records observations)

| Item | Verdict | Note |
|---|---|---|
| RO-01 | CONFIRMED | EV-P1 P1-S021 is at L283-288 and P1-S145 at L1723-1731 (both say "sends"). OP L1906-1910 omit `severity`; telegram_notifier.py L348-356 has no default for it. The notifier is built at main.py L2628-2642 and passed at L3078. The TypeError is caught at OP L1911-1912. A10 AL-04 part (i) is as cited. |
| RO-02 | CORRECTED | The omission stands: `grep -c locked_decisions` over EV-P1 = 0, and the tests are not cited. The characterisation is wrong: docs/locked_decisions.yaml L669-675 and OP L45-52 do not "name the earlier rule" (OPL3, LIM L295-298); they name OP-LM3. The replacement of OPL3 and L295-298 rests on LIM L80-86 (FIX-190, "no longer raises ... raising used to") and on subject identity (G-3; FP-20 basis corrected). |
| RO-03 | CONFIRMED | EV-P1 P1-S117 is at L1264-1269. The re-tracking is at main.py L3952 before L3955, through core/state_store.py L1041-1078 (no leg predicate). The finding is extended in proposed FP-41. |
| RO-04 | CONFIRMED | 02_REPOSITORY_AND_FILE_MAP.md L1896 lists OP 1906 among "Telegram sends via notifier.send (750, 1174, 1756, 1906, ...)". |
| "Statements without a source: none found" | CONFIRMED with an addition | No EV-P1 statement covers the exit-leg timeout (proposed FP-40; grep of EV-P1 for timeout statements on P1's exit legs found none). That is a coverage gap, not a statement without a source. P1-S147's fact (no kill-state read) is right, and its classification consequence is FP-36 (section I). |

### F.12 Draft section 12 (scope notes and open points)

| Item | Verdict | Note |
|---|---|---|
| SN-01 | CONFIRMED | The checker read the five existing technical records under the same reading (grep of named files only; descriptive; no intent source taken). Section H repeats this for Claude. |
| SN-02 | CORRECTED (extended; the open point stays for Claude) | OP-BL8e is a BL-8 text ("locked 2026-04-19", OP L54) about place(). Its reason "the protocol or place() already cancelled the broker side" (L80-81) holds only at entry. It predates OP-NS1 ("locked 2026-04-24", OP L115-116), which moved SL and TGT to fill time. The legacy itself marks a sibling BL-19 example as superseded for exactly that reason: OP L106-111, "[EXAMPLE SUPERSEDED 2026-07-22, doc-only ...] ... predates OP-NS1 (two-phase, 2026-04-24)". No such note is on OP-BL8e. OP-EF2b (OP L189-192) also invokes OP-BL8e. On the LIMIT_TRIPLE route the 2026-07-22 OP-NS5 update (L146-160) replaces it by date and subject. On the CO route a replacement is not established (G-9). FP-19 now carries OPC4 and OP-BL8f (AU1C-IS-001, -002) as entry-time texts. |
| SN-03 | CORRECTED | The emergency exit's adapter call `self._adapter.place_order(` is at OP L3929, not L3928. The boundary note is otherwise right. |
| SN-04 | CONFIRMED | The `git grep` counts of G-7. The after-check callers are OP L3120 and L3322 (P1) and L3763 (P2's). |
| SN-05 | CONFIRMED (extended) | The added sources (OPC4, OP-BL8e/f, forensics L141-143, OP-NS5 update L152-157) leave both readings tenable (G-4). |
| SN-06 | CONFIRMED (narrowed) | The UNKNOWN on the protection stays. The static silent drop rests on OP's own handler code in AU1's slice (FH-01, OP L1775-1780, L1813-1815, L1945-1946) and is proposed as FP-41. |
| SN-07 | CONFIRMED | The checker also copies no broker order numbers from that document. |
| SN-08 | NOT VERIFIABLE BY THE CHECKER (no verdict on the facts) | AU1/PROGRESS_LOG.md is outside the checker's read list. The note is taken as the writer's statement and has no effect on any record. |
| SN-09 | CONFIRMED | With the precision of section E, R-15: the 0.0-limit case is refused inside the SL call by the adapter's validation (L2106-2109). |

Section F totals:
- Section 5: 24 rows; CONFIRMED 17, CORRECTED 7.
- Section 6: totals recomputed (above).
- Section 7: 13 items; CONFIRMED 12, CORRECTED 1; 2 added.
- Section 8: 5 items; CONFIRMED 5; 2 added.
- Section 9: 55 entries; CONFIRMED 46, CORRECTED 9.
- Section 10: CONFIRMED.
- Section 11: 4 observations; CONFIRMED 3, CORRECTED 1.
- Section 12: 9 notes; CONFIRMED 6, CORRECTED 2, not verifiable 1.

STATUS: DONE (13-Dec-2026 21:44 IST)

## Section G — Open points of the checker brief
STATUS: IN PROGRESS

## Section H — Summary counts, clone checks at the end, scope notes for Claude
STATUS: IN PROGRESS

## Section I — Records observations (not counted; nothing changed)
STATUS: IN PROGRESS
