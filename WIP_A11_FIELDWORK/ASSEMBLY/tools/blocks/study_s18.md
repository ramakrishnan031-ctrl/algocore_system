## 18. Points for the AUDIT (consolidated; no classification)

Each point describes a fact pattern for the AUDIT to compare with intent; the facts are at the statements each point names. No point is classified here: no ISSUE, MATCH or KNOWN DEFECT (section 1.7). The points are copied from the parts' indexes and from P7-S118 in their final form (as corrected at check and at E4), each once, in the parts' order and under their own IDs; none is merged, dropped or renumbered. Where a part's point and a cross-part point of P7-S118 meet the same code, both stand, each with its own statements.

### 18.1 Cross-part points (P7-S118, as corrected at check; label OPEN QUESTION)

P7-S118 names, for each point, the P7 statements it rests on; the parts' own indexes stand as well (sections 18.2 to 18.7).

- **P7-S118 point 1** — An exception outside the exit-fill handler's tries leaves the trade open with no fill-map entry and no redelivery; the handler's failure policy names a None trade and a double close only (P7-S091 rows 1 and 2, P7-S095).
- **P7-S118 point 2** — One exception in a fired exit retry loses every entry collected in that batch (P7-S091 row 6).
- **P7-S118 point 3** — The emergency exit's price step lies outside its tries; an infinite LTP leaves no emergency order and, on the first-placement route, no hard kill (P7-S091 row 5, P7-S101 row 3, P7-S103).
- **P7-S118 point 4** — CGM's payload reads before the parse step's try abort the whole pass, against "Returns None if unparseable" (P7-S091 row 7, P7-S095).
- **P7-S118 point 5** — Rate-limit errors during shutdown route a first placement to the emergency exit and the hard kill when they come from the SL leg, or as RateLimitAbortedError from either leg, which on the TGT leg also leaves a live SL with no row (P7-M01); a BrokerRateLimitError on the TGT leg gives SL-only (LIM L475-490) (P7-S092).
- **P7-S118 point 6** — Logged-only handlers raise no operator alert in-process (P7-S093).
- **P7-S118 point 7** — CHECK9's cascade guard counts only EOD MARKET rows, while the emergency exit stores a LIMIT row when it has an LTP (P7-S044 row 8, P7-S048).
- **P7-S118 point 8** — A DELIVERY trade closed by an OP exit leg is costed and released as MIS/INTRADAY (P7-S056).
- **P7-S118 point 9** — GTT closes leave `closure_source` NULL (P7-S057).
- **P7-S118 point 10** — The recovery adopt's TGT flag is cleared by TRM's first attempt ("skipped_no_sl") before G5b places an SL (P7-S049).
- **P7-S118 point 11** — CHECK4 leaves a partially closed trade SL-only (P7-S047), unless the exit retry's TGT-only call (OP L3536-3541) places a TGT while an exit-retry entry is queued; exits placed by A12 close no trade on the A11 side until CHECK1 marks it CLOSED_MANUAL (P7-S046).
- **P7-S118 point 12** — The A11 managers stop before the order monitor and the feed; SR's queued tasks can run after `store.close()` (P7-S086).
- **P7-S118 point 13** — The raw EXITING writes carry no from-state predicate (P7-S009, P7-S021).
- **P7-S118 point 14** — The tick sources differ for NaN, infinite and unknown-symbol ticks, and two rounding implementations coexist (P7-S097 to P7-S099).
- **P7-S118 point 15** — No A11 exit path tests for a non-finite price (P7-S102).
- **P7-S118 point 16** — `smart_tgt.enabled`'s stated intent is not applied (P7-S068).
- **P7-S118 point 17** — Status sets written as literals differ between A11 modules (P7-S111; unreached modules).
- **P7-S118 point 18** — A broker action precedes its local record on every A11 placement, so a stop between them leaves an order the process does not know (P7-S031, P7-S087 row 2).

### 18.2 P1: handoff receipt and first protection (P1-S159, as corrected; label OPEN QUESTION)

- **P1-S159 (a)** — intent texts against code on a target failure: LIM's OPL3 and `place_exits` docstring say raise; the code returns the SL-only result; OP's `_place_limit_triple_exits` docstring says a protocol raise means "NO SL" (P1-S080)
- **P1-S159 (b)** — the CRITICAL "position has no protection" log and the emergency exit while an SL accepted by the same attempt may stand, unrecorded (P1-S036, P1-S037)
- **P1-S159 (c)** — the SL-only verdict "SL standing; TGT retry queued" written whatever the helper did (P1-S091), and the CRITICAL level of a log whose detail says "NOT escalating" (P1-S085)
- **P1-S159 (d)** — the after-check: it reads only the rows just written, from the same values; the docstring's "mirror what was sent to the broker" against the adapter's snap; `tgt_ok` set and never read; the literal tolerance (P1-S096, P1-S097, P1-S100); and the legacy documents' claims on the verdict (P1-S101)
- **P1-S159 (e)** — failure routes that leave accepted orders unrecorded and uncancelled (resolver None, tracking failure) or fill-map rows without tracking, and the SL-only tracking failure without escalation (P1-S040, P1-S044, P1-S053, P1-S056, P1-S086, P1-S090, P1-S109, P1-S116)
- **P1-S159 (f)** — the hard-kill helper: the "LIMIT_TRIPLE ... `_place_limit_triple_exits`" label at the CO calls (P1-S058) and its docstring's "callers now run _emergency_market_exit BEFORE this" against nine of P1's ten calls (P1-S137)
- **P1-S159 (g)** — `_circuit_limits` failing at DEBUG, leaving the legs unclamped and unchecked (P1-S083)
- **P1-S159 (h)** — the one-argument cancel call at OP L3267 (P1-S055; the KNOWN DEFECT (provisional) label is not supported, condition (c) fails; latent)
- **P1-S159 (i)** — LIM catching only BrokerError around the adapter calls, so a ValueError or RateLimitAbortedError from the target call leaves after the SL was accepted (P1-S037, P1-S078, P1-S131)
- **P1-S159 (j)** — configuration texts: `smart_tgt.enabled` described as a gate, read for the alert text (OP L1749) and the ops_dashboard display but not by the registration gate (P1-S124); the "mirrors" comment on `_TERMINAL_ORDER_STATUSES` (P1-S118); the frozen R:R column's "Read at fill by _place_*_exits" against the in-memory read (P1-S114)
- **P1-S159 (k)** — docstring and class texts: CO's "tgt_order_type" field (P1-S067); ExitLegsResult's "both legs are present" not enforced (P1-S082); `_persist_sl_only_protected`'s "Does NOT ... HARD_KILL" beside its resolver-None hard kill (P1-S086); `_cancel_broker_orders`' "Never raises" beside the call that cannot bind (P1-S055, P1-S103)
- **P1-S159 (l)** — the retry flag: written through a private attribute, its row count unread, and not selected by the retry query when the trade's status stayed non-OPEN after a record failure (P1-S089)
- **P1-S159 (m)** — alert texts against the protective state: "ORDER PLACED" tick marks before protection exists, "SL placed" in the PARTIAL FILL alert whatever the outcome (P1-S021, P1-S024, P1-S145)
- **P1-S159 (n)** — absent input checks before placement: fill price, stop side and sign, target sign, quantity type, existing exits (P1-S019, P1-S032, P1-S079, P1-S133, P1-S134, P1-S136)
- **P1-S159 (o)** — a 0.0 fill on a LONG trade can be recorded `exits_verified = 1` with a clamp note (P1-S146)
- **P1-S159 (p)** — after a restart an entry fill gets no first protection from OP because ENTRY rows are not rehydrated (P1-S117; P7's to establish)
- **P1-S159 (q)** — the exit rows carry a literal protocol and no intent, from which the exit side derives product and intent (P1-S119; P4's consumer).

### 18.3 P2: protection failure, retries and the emergency exit (P2-S208, as corrected; label FACT, an index without classification)

- **P2-S208 point 1** — The manager's kill-switch call passes no intent, so the default "entry" makes it skip under SOFT_KILL as well as HARD_KILL, against its docstring (TRM L273-278; KS L510-526; P2-S011 to P2-S013).
- **P2-S208 point 2** — The manager's market window uses module constants, with no weekend, holiday or special-session test (TRM L282-290; P2-S017).
- **P2-S208 point 3** — A failed candidate read is a "clean" cycle and never reaches the crash-loop alert (TRM L292-299; P2-S022, P2-S046).
- **P2-S208 point 4** — The flag writes have no status predicate and move updated_at (SS L1658-1685; P2-S034 to P2-S037).
- **P2-S208 point 5** — The wrong-side test of the TGT retry runs only when the quote returns a band (LIM L559; P2-S061, P2-S062).
- **P2-S208 point 6** — place_tgt_only's docstring says "NEVER raises"; it catches only BrokerError (LIM L544, L589; P2-S065).
- **P2-S208 point 7** — A queued exit retry whose symbol is missing from the cache blocks every queued exit retry (OP L3449-3453; P2-S085 to P2-S087).
- **P2-S208 point 8** — The tick-callback registration is an unlocked check-then-set, and the feed cannot de-duplicate or remove a bound method (OP L3407-3409; P2-S090 to P2-S093).
- **P2-S208 point 9** — The exit retry has no timer: the 180 s drop runs only when a tick fires, without escalation (OP L3510-3520; P2-S099, P2-S188).
- **P2-S208 point 10** — An exception in a fired retry loses the other collected entries (OP L3485-3489; P2-S097).
- **P2-S208 point 11** — The SL-exists branch discards retry_tgt_for_trade's result (OP L3536-3542; P2-S101, P2-S102).
- **P2-S208 point 12** — An SL-only result in the exit retry reaches insert_orders_atomic with price None, raises TypeError (INTERPRETATION, P2-S114), and the persist-failure branch cancels the live SL and fires the hard kill (OP L3686, L3692-3702; OM L387; P2-S113 to P2-S115).
- **P2-S208 point 13** — The soft_kill texts against the hard kill in the code (OP L1802-1804, L3496-3497; P2-S107).
- **P2-S208 point 14** — The exit retry and the emergency exit make no kill-switch check (P2-S125, P2-S126).
- **P2-S208 point 15** — EXITING is written after the emergency order; on the "already flat" branch the trade becomes EXITING with no exit order (OP L3889-3895, L3960; P2-S130, P2-S142).
- **P2-S208 point 16** — The resting-exit cancel query omits REJECTED (OP L3838; P2-S132).
- **P2-S208 point 17** — The emergency quantity is the symbol's net across products, sent under the trade's intent (OP L3886-3896, L3935; position_helpers L36-42; P2-S138, P2-S139).
- **P2-S208 point 18** — A failed positions read gives an unlogged fallback; only a non-dict payload, a missing or empty "net" list and rows lacking a quantity or the matching tradingsymbol read as flat, and other malformed payloads raise at ZA L1277-1288 and give the fallback (position_helpers L43-45, L62-68; P2-S140, P2-S141).
- **P2-S208 point 19** — The price helper is called outside any try, so an exception from it skips the caller's hard kill (OP L3904-3906; P2-S146, P2-S200).
- **P2-S208 point 20** — A SELL near one tick gives 0.0, which the adapter refuses, and no MARKET fallback follows (OP L3903-3947; price_math L149-150; ZA L2106-2109; P2-S147).
- **P2-S208 point 21** — The MARKET fallback is sent without the protection band (OP L3929-3937; ZA L505, L531-534; P2-S152).
- **P2-S208 point 22** — The emergency order is recorded with leg "EOD", whose exit reason is "EOD_SQUAREOFF" (OP L3982, L415-419; P2-S155, P2-S180).
- **P2-S208 point 23** — A failed emergency order sends no alert from P2's code (OP L3938-3947; P2-S150, P2-S194).
- **P2-S208 point 24** — _cancel_broker_orders passes a None id through, and no caller gets an outcome (OP L3698-3701, L4607-4609; P2-S162 to P2-S167).
- **P2-S208 point 25** — Two callers of retry_tgt_for_trade on different threads share no guard beyond the orders-table read (TRM L313; OP L3541, L2698-2700; P2-S173).
- **P2-S208 point 26** — Every retried TGT's fill-map entry says "LIMIT_TRIPLE" (OP L2792; P2-S074, P2-S181).
- **P2-S208 point 27** — The stored TGT and emergency prices are the values before the adapter's tick snap (P2-S195, P2-S197).
- **P2-S208 point 28** — A restart loses the exit-retry queue with no database trace (OP L650-653, L3361-3429; P2-S177, P2-S178).
- **P2-S208 point 29** — resolve() is called outside a try on both retry paths after the broker placement (OP L2757, L3664; P2-S069, P2-S070, P2-S111); not reachable at the committed product_map.

### 18.4 P3: smart target, breakeven and SL breach (EV-P3 section 11.2, P3-AP01 onward)

- **P3-AP01** — `smart_tgt.enabled` gates nothing (literal True, OP gate without the key) against the YAML and model comments that say it skips SmartTgt (P3-S001, P3-S097; L1-004, L1-015).
- **P3-AP02** — STM receives no trade on the committed wiring (OP's CO_PLUS_TGT gate, every entry LIMIT_TRIPLE) against the design that CO trades are trailed (CO L42; STM docstrings) (P3-S011, P3-S012; L1-091).
- **P3-AP03** — The trail's distance is an absolute value, so an adverse move can produce an advancing stop above entry (LONG) or below entry (SHORT), against "moves this fraction toward target" (config/system_config.yaml L643) (P3-S033).
- **P3-AP04** — A trailed stop lands within one step of the best high or low and can sit beyond the candle's close, with no comparison with the close or an LTP (P3-S032).
- **P3-AP05** — The reconnect recompute reads up to 390 candles, including candles before registration and synthetic ones (P3-S046; L1-059, L1-060).
- **P3-AP06** — Concurrent modifies of one trade (two executor workers, or a worker and the reconnect thread) with last-handled-success-wins in memory and in `smart_tgt_state`; the unlocked `_inflight_futures` list (P3-S049, P3-S100).
- **P3-AP07** — Terminal classification by eight reason substrings, including "invalid order", against the reconciler's own markers (P3-S039; L1-044).
- **P3-AP08** — Two rate-limiter tokens per trail, and the two wait failures handled differently (P3-S038; L1-047).
- **P3-AP09** — The trail goes out with variety "regular" against the cover order's entry id (P3-S037, P3-S112; L1-035).
- **P3-AP10** — The start-up LTP check writes and changes nothing and reads a 0.0 price as a price (LONG CRITICAL, SHORT "OK") (P3-S019 to P3-S021; L1-040).
- **P3-AP11** — The two rounding docstrings disagree; the code follows L731-732 (P3-S041; L1-053, L1-083).
- **P3-AP12** — Memory changes before unwrapped store calls at registration and unregistration; a swallowed persist failure after a trail (P3-S023, P3-S025, P3-S040; L1-026).
- **P3-AP13** — `smart_tgt_state` UPDATE and DELETE with no from-state predicate or row-count check; eod_cleanup step 3 removes rows of trades not OPEN or PARTIAL while STM keeps trailing (P3-S029, P3-S051; L1-025, L1-031).
- **P3-AP14** — The CRITICAL threshold has no wired callback and STM has no notifier: the alert exists only as a log line (P3-S043, P3-S052).
- **P3-AP15** — OP's comment "smart_tgt tolerates 0 (LTP lookup fallback)" against STM, which has no such fallback (P3-S014).
- **P3-AP16** — BEM: no instrument filter in `on_candle_close` (P3-S058, P3-S059), against BM5 (L16) and the per-trade design.
- **P3-AP17** — BEM: the SL lookup accepts PARTIAL, EXPIRED, UNKNOWN_IN_FLIGHT, PENDING and SUBMITTED rows, excludes a 'REJECTED' the CHECK does not allow, and has no ORDER BY (P3-S066, P3-S067; R-07).
- **P3-AP18** — BEM: the breakeven stop is the entry price exactly; the thresholds are unordered and unvalidated (P3-S054, P3-S061, P3-S062).
- **P3-AP19** — BEM: retries sleep on the calling thread; no terminal classification; comments about the adapter's symbol snapping and the BM8 call form do not match the code (P3-S064, P3-S065).
- **P3-AP20** — BEM: the registration gate cannot open (`strategy_obj` is not a `_FillEntry` slot) (P3-S055; L1-094, A10's).
- **P3-AP21** — BEM: no persistence and no restore (by its own design text, BM6 and L27) (P3-S068, P3-S069).
- **P3-AP22** — SBM: the breach test uses `sl_initial`, not the current stop (P3-S075).
- **P3-AP23** — SBM: the docstrings' `reconciliation_status` conditions are not in the SQL; its live-SL status list omits PARTIAL, UNKNOWN_IN_FLIGHT and TRIGGER_PENDING; CO trades and the LIMIT_TRIPLE window before the SL row count as exposed (P3-S073, P3-S074).
- **P3-AP24** — SBM: the alert says "fired" at ERROR severity before placement (docstring: CRITICAL), and the order is a marketable LIMIT (docstring: MARKET); the MARKET fallback is unreachable (P3-S077, P3-S079; R-09).
- **P3-AP25** — SBM: the writes set exit fields before any fill without a status change, and the orders row records 'MARKET' and 'MIS' literals with no price (P3-S080, P3-S081).
- **P3-AP26** — SBM: the de-duplication set is permanent for the process and lost on restart; a repeat after restart is possible (P3-S082, P3-S083).
- **P3-AP27** — SBM: no coordination with other exit paths, and no token map, so no price even if wired (P3-S072, P3-S087, P3-S088).
- **P3-AP28** — The per-strategy `smart_tgt_*` fields are read by no code while the `smart_tgt_state` comments name them as the source (P3-S095, P3-S097; L1-010).
- **P3-AP29** — Unused names: STM's `import math` and `_MAX_CONSECUTIVE_FAILURES` (P3-S052); OP's `new_trade_id` import (P3-S113, A10's file).

### 18.5 P4: structure exits, exit fills and position close (P4-S186, P4-S187, P4-S188)

P4-S186 — [FACT] Index of points for the AUDIT, structure exit (reachable only with structure_exit_enabled true, P4-S010; each point restates the statements named and adds nothing):

- **P4 AP-01** — the manager and the zone infrastructure are built only when structure_exit_enabled (for the zones, or wait_for_retest_enabled) is true, both false as committed (main.py L3549, L3807; SYS L529, L634) -> P4-S009, P4-S010
- **P4 AP-02** — a raise inside the wiring try after start() would leave the callback registered and the stop skipped (main.py L3833-3837, L1737) -> P4-S008; the census line reads "NEVER-CONSTRUCTED [expected]" whether or not the manager is built (core/effect_telemetry.py L248-256) -> P4-S018, P4-S019
- **P4 AP-03** — the EXITING mark has no from-state predicate and no re-read before it, and SEM reads no kill-switch, session or square-off state (SEM L192, L317, L351-356, L667-672) -> P4-S035, P4-S148, P4-S149
- **P4 AP-04** — the resting-exit cancel's result is not read and CANCELLED is written for each row whatever the broker answered (SEM L365-410, L389) -> P4-S037 to P4-S039, P4-S145
- **P4 AP-05** — a None or unexpected positions response is read as flat after the mark and the cancels, and the flatten is skipped (SEM L420-426, L620-632; ZA L1277) -> P4-S041, P4-S042
- **P4 AP-06** — the flatten quantity is the symbol's net MIS quantity at the broker, preferred to the trade's (SEM L420, L429) -> P4-S043
- **P4 AP-07** — the flatten's buffer is the literal EMERGENCY_EXIT_BUFFER_PCT, not capital.emergency_exit_buffer_pct (SEM L62, L438; PM L124; SYS L206) -> P4-S044, P4-S045
- **P4 AP-08** — the MARKET branch passes no market_protection (ZA L505, L531-534) -> P4-S047
- **P4 AP-09** — the flatten order is tracked before its row is inserted (SEM L462-477, L479-501) -> P4-S052
- **P4 AP-10** — the flatten order is not in the placer's fill map, so its fill closes no trade, releases nothing and publishes no PositionClosed, and the trade stays EXITING until A12's stuck-EXITING check (ORC L1500-1551) -> P4-S050, P4-S051, P4-S139, P4-S140
- **P4 AP-11** — the break alert is sent whatever the flatten's outcome, and a failed send leaves no log line (SEM L330-347) -> P4-S033, P4-S034
- **P4 AP-12** — the trail compares with the stored stop and writes neither the new stop nor an event, so a later, lower zone can lower the broker stop (SEM L531-537, L514-598) -> P4-S059, P4-S070, P4-S071
- **P4 AP-13** — the trail reads the oldest qualifying SL row; EXPIRED is not excluded and superseded_by is not read (SEM L606-611; core/schema.sql L343-346, L364) -> P4-S059, P4-S060
- **P4 AP-14** — the trail's limit can come out 0.0 and is not checked before the modify (SEM L565-567; PM L208-210; ZA L1111-1112) -> P4-S064, P4-S065
- **P4 AP-15** — the debounce map is never pruned, and candles without a ts share the key "" (SEM L517-522, L579-581, L658-665) -> P4-S055, P4-S056
- **P4 AP-16** — structure_exit.sl_buffer_pct is not tied to sr_detector.sl_buffer_pct (SEM L131; SYS L540) -> P4-S058; and neither sl_buffer_pct nor break_buffer_pct is range-checked (SEM L127-134; CL L1595-1607) -> P4-S013, P4-S168, P4-S181
- **P4 AP-17** — synthetic candles are not told apart: they drive the trail, and with a negative break_buffer_pct one could confirm a break (CS L331-347; SEM L281-298) -> P4-S031, P4-S073
- **P4 AP-18** — an open trade whose symbol has no zone set is passed over without a log line, after a restart or once the set has outlived its TTL (SEM L204-206) -> P4-S024, P4-S174.

P4-S187 — [FACT] Index of points for the AUDIT, exit-leg events, exit fill, close and OCO cancel (each point restates the statements named and adds nothing):

- **P4 AP-19** — a get_trade exception escapes the fill dispatch; the monitor skips its untrack, does not publish the fill again, and this path does not close the trade (OP L2314; EV L325-345; MON L623-630, L1252-1262) -> P4-S080
- **P4 AP-20** — the exit-leg branches of the partially-terminated and status handlers remove the entry and log only: no write, re-protection, release or alert (OP L1818-1829, L1948-1959) -> P4-S081, P4-S082, P4-S084, P4-S127 to P4-S129
- **P4 AP-21** — an exit leg that stays PARTIAL meets no timeout, re-placement or alert in the monitor or in this code (MON L943-944, L1085-1086) -> P4-S090
- **P4 AP-22** — a Kite REJECTED exit leg reaches OP as FAILED and a Kite EXPIRED one not at all (MON L782-790) -> P4-S083, P4-S130
- **P4 AP-23** — OM writes an exit leg's row with no status predicate, and a COMPLETE row carries qty_filled 0 and avg_fill_price NULL unless a PARTIAL was seen; nothing writes the fill to that row afterwards (OM L148-171, L741-752) -> P4-S085 to P4-S088
- **P4 AP-24** — OrderFilled does not mark a substituted quantity or price (MON L989-990, L1006-1007; EV L93-107) -> P4-S096, P4-S097
- **P4 AP-25** — the costing call carries no direction, so a SHORT is costed as a buy at the entry price (OP L2346-2353; broker/cost_calculator.py L272-290) -> P4-S098, P4-S099
- **P4 AP-26** — a costing failure is stored as charges 0.0 with a log line only (OP L2354-2360; OM L613) -> P4-S102
- **P4 AP-27** — an entry price of NULL or 0 becomes 0.0 and skips close_trade's ceiling (OP L2323; OM L588-593) -> P4-S101
- **P4 AP-28** — one WARNING "order_placer.exit_fill_already_closed" covers a lost compare-and-swap, a missing trade and the ceiling, the last two leaving the trade open (OP L2379-2385; OM L593-611) -> P4-S106, P4-S107, P4-S179
- **P4 AP-29** — an exit fill smaller than the trade's quantity closes the whole trade, with the WARNING at OM L574-577 as the only trace -> P4-S108, P4-S138
- **P4 AP-30** — a protocol outside the map is costed and released as MIS/INTRADAY with a WARNING (OP L2328-2337) -> P4-S094, P4-S095
- **P4 AP-31** — only TGT_HIT and SL_HIT closes send an alert (OP L2406) -> P4-S110, P4-S111
- **P4 AP-32** — the trail-count copy uses OM's private `_store`, outside a transaction, with no status predicate and a DEBUG-only failure (OP L2493-2506) -> P4-S115, P4-S116
- **P4 AP-33** — `_resolve_adapter` reaches the adapter through private attributes (OP L4568-4574) -> P4-S120
- **P4 AP-34** — the OCO helper's terminal set lacks EXPIRED, it never cancels EOD legs, and a refused or raised cancel is logged WARNING only (OP L4510, L4521-4528, L4531) -> P4-S121 to P4-S124
- **P4 AP-35** — a fill after the close is logged "already_closed" and its quantity, price and costs are recorded nowhere, and an EOD leg in flight is not cancelled when an SL or TGT fill wins (OP L2379-2385, L4521-4528) -> P4-S131, P4-S152
- **P4 AP-36** — an orphaned exit leg leads to a soft kill and a CRITICAL alert, its map entry and row left as they were (MON L705-709; main.py L820-843) -> P4-S091, P4-S133
- **P4 AP-37** — after a restart a structure-exit flatten row still OPEN is rehydrated and its fill closes the trade as EOD_SQUAREOFF, and a resting row marked CANCELLED while live is not rehydrated (OP L773-839; SS L1057-1077) -> P4-S173, P4-S175, P4-S176
- **P4 AP-38** — none of the routes that leave a trade open after its exit leg filled alerts the operator (OP L2314, L2379-2392; SEM L462-501) -> P4-S179
- **P4 AP-39** — the OCO cancels and the exit-fill writes run on the poll thread inside the OrderFilled dispatch (MON L618-630) -> P4-S126, P4-S171.

P4-S188 — [FACT] Index of points for the AUDIT, comments and line references that do not match the baseline code (intent sources only, BRIEF_COMMON section 6):

- **P4 AP-40** — SEM L460-461 says the flatten's fill "flows through to close the trade" -> P4-S051
- **P4 AP-41** — SEM's "mirror" references to kill_switch.py L956-1017 and breakeven_manager.py L382-398 (SEM L73-74, L350, L367) -> P4-S150
- **P4 AP-42** — OM L562 points to "order_placer.py:2249" for the ValueError mapping, which is OP L2379 at the baseline -> P4-S107
- **P4 AP-43** — the schema's comment on EXITING names only the kill switch (core/schema.sql L155-156) -> P4-S146
- **P4 AP-44** — `_FillEntry`'s exit-leg protocol and direction are described as "not consulted" (OP L491-492), and the exit-fill handler reads both (OP L2324, L2328, L2437, L2490) -> P4-S077.

### 18.6 P5: CNC GTT protection (P5-S118)

P5-S118 — FACT (index of points for the AUDIT; each point restates the statements named and adds nothing):

- **P5 AP-01** — the placer stores `delivery_enabled` and never reads it (CG L76); its texts tied to the flip, CG L72 and L111-112, describe a telemetry alarm before the flip, not a gate in the placer, and CG L9-12 is the "Phase 1 scope" text -> P5-S003
- **P5 AP-02** — the TGT leg's limit offset is the intraday stop-limit offset `capital.sl_limit_offset_pct` (main.py L3030) -> P5-S001, P5-S019
- **P5 AP-03** — no positivity or limit-against-trigger check follows calc_gtt_limit_price, so a SELL leg can be sent at 0.0; a non-positive trigger raises ValueError, not the BrokerError the docstring names (CG L109-121) -> P5-S020
- **P5 AP-04** — the straddle test requires sl < LTP < tgt whatever the exit side, so no GTT is placed for a short position (CG L253) -> P5-S022, P5-S023
- **P5 AP-05** — the placer's own refusals and the helper's ValueError are not classified as LTP-validation errors and lead, on the fill path and in the exit retry, to the emergency exit and the hard kill (OP L3345-3357; CG L247-262) -> P5-S036, P5-S037, P5-S039
- **P5 AP-06** — the CO_PLUS_TGT exit path has no `is_gtt` test (OP L3222-3326), not reached at the committed wiring -> P5-S038
- **P5 AP-07** — place_gtt's returned id is not checked; a non-numeric id cannot be persisted, the persist failure is logged only, and `exits_verified = 1` is written regardless (CG L134-149, L222-227; broker/zerodha_adapter.py L750; OP L2546-2552) -> P5-S025, P5-S026, P5-S028, P5-S029, P5-S040
- **P5 AP-08** — the leg update matches on gtt_id only although the docstring says "the existing ACTIVE row" (CG L194-206; core/state_store.py L2345-2368) -> P5-S028, P5-S092
- **P5 AP-09** — the placer's lock covers the cache only; no lock is shared by the fill path, the exit retry, the monitor and the adoption prepass (CG L120-149; CGM L224, L234) -> P5-S031, P5-S095, P5-S106
- **P5 AP-10** — OP's `_finalize_cnc_gtt` drops a failure of the verification write with no log, and its docstring's "lands in Phase 2" is intent text (OP L2536-2552) -> P5-S040, P5-S041
- **P5 AP-11** — the TGT-only retry route has no DELIVERY gate although FEE's comment calls its gate the single one for all call sites (FEE L146-150, L213-236; P2-M02) -> P5-S035, P5-S042
- **P5 AP-12** — empty broker answers are used as data although the docstrings state the Y4 no-data rule (CGM L24-26, L435-440) -> P5-S046, P5-S060
- **P5 AP-13** — `held` is the account's quantity of the symbol, not the trade's, and it drives the mismatch rung, the re-protect and the recreated quantity (CGM L453-482) -> P5-S048, P5-S049, P5-S075, P5-S086
- **P5 AP-14** — every broker GTT status other than "active" and "triggered" is treated as a missing GTT: a recreate with the old row marked EXPIRED, or a finalization as "GTT_EXIT" (CGM L500-541, L631) -> P5-S059
- **P5 AP-15** — the ladder compares neither the broker GTT's triggers, leg prices or leg quantities nor the trade's status with the row (CGM L486-541) -> P5-S050, P5-S051, P5-S101
- **P5 AP-16** — an external close with a resting GTT is finalised with exit_reason "GTT_EXIT", after a delete whose outcome is not checked (CGM L519-528) -> P5-S056, P5-S062
- **P5 AP-17** — the exit price is the last same-symbol, same-side fill of the day's list, else the LTP, else the entry price, with no source label and with broker errors swallowed unlogged; the exit time is the pass time (CGM L692-712; core/state_store.py L2439-2468) -> P5-S065, P5-S066, P5-S068
- **P5 AP-18** — P&L and release use `trades.qty_filled`, not the GTT's or the fired quantity, and a re-protect books and releases nothing for a part that filled (CGM L561, L615-621) -> P5-S064, P5-S072
- **P5 AP-19** — the close commits the CLOSED gate first and the release, the financials, the publication and the CLEANED write afterwards, each separately; no A11 path completes a trade left after the gate; the "Capital released." alert is sent whatever happened; with a 0.0 entry price nothing is released and P&L is 0.0 (CGM L552-612) -> P5-S063, P5-S067, P5-S069, P5-S070, P5-S071
- **P5 AP-20** — the GTT route writes neither closure axis (core/state_store.py L2432-2433, L2461-2464) -> P5-S091
- **P5 AP-21** — `_recreate` retires the old row before placing; on failure the `needs_review` latch lands on the retired row, and the trade leaves the monitor and the reconciler's delivery exclusion with only a CRITICAL alert (CGM L631-650) -> P5-S073, P5-S074
- **P5 AP-22** — the pre-open drain re-places with the queued quantity and re-reads neither the GTT list nor the holding (CGM L675-689) -> P5-S077
- **P5 AP-23** — no code clears `needs_review`, while the store's and CGM's texts describe a clear (core/state_store.py L2405; CGM L493-494) -> P5-S093, P5-S052
- **P5 AP-24** — a quantity mismatch deletes the broker GTT, latches the row and leaves it ACTIVE, so the position has no broker GTT and stays excluded from the reconciler's checks (CGM L652-666) -> P5-S086
- **P5 AP-25** — no gtt_state UPDATE carries a from-state predicate (core/state_store.py L2345-2421) -> P5-S090, P5-S092
- **P5 AP-26** — adoption binds a broker GTT to a trade by symbol only, writes no cache entry and stamps `last_verified_at` without a holding comparison (CGM L159-253; core/state_store.py L2338-2342) -> P5-S078, P5-S081
- **P5 AP-27** — the M2 soft kill with its CRITICAL alert, and the cap alerts at 45 and 50, repeat on every pass with no latch (CGM L134-147, L329-334, L720-728) -> P5-S061, P5-S083, P5-S087
- **P5 AP-28** — an exception inside a monitor pass abandons the remaining rows and the sweep, with an ERROR log at the reconciler and no alert (CGM L128-150; ORC L438-439, L688-689) -> P5-S045, P5-S110
- **P5 AP-29** — the hot cache keeps an entry for a trade closed by any route other than the monitor's GTT exit (CG L91-96; CGM L606, L632) -> P5-S030
- **P5 AP-30** — intent texts that differ from the code: CG L72 and L111-112 (a telemetry alarm before the flip; CG L9-12 is the "Phase 1 scope" text), CG L109-110 (BrokerError only), CG L194-195 ("ACTIVE row"), OP L2536-2537 ("Phase 2"), CGM L286-287 (at most one open trade per symbol), FEE L146-150 (the single gate), core/state_store.py L2405 and CGM L493-494 (a clear of the latch) -> P5-S003, P5-S020, P5-S028, P5-S041, P5-S080, P5-S035, P5-S093.

### 18.7 P6: slippage and shadow records (P6-S138, P6-S139)

P6-S138 — [FACT] Index of points for the AUDIT, shadow tracker (every point needs `enabled` true, false as committed, P6-S013; each point restates the statements named and adds nothing):

- **P6 AP-01** — the tracker is built and subscribed and reads the EOD log on every start whatever `enabled` says, against the docstring "enabled=False: all public methods are no-ops" (ST L34, L172-195) -> P6-S004, P6-S041
- **P6 AP-02** — the innings cap is the configuration value alone; the schema comment says "at most 3 innings" (core/schema.sql L738) while the loader accepts 1 to 5 (core/config_loader.py L1145-1150) -> P6-S113, P6-S114 (L1-017 item 8)
- **P6 AP-03** — the schema lists an exit reason "OPEN" (core/schema.sql L755) that the tracker never writes -> P6-S092
- **P6 AP-04** — the innings close has no from-state predicate and no row-count check, so a late or repeated close overwrites a closed row (ST L560-580; core/state_store.py L2836-2870); the KNOWN DEFECT test fails condition (c) -> P6-S057, P6-S093 (L1-025)
- **P6 AP-05** — the close holds the tracker's lock across the innings UPDATE, while the comment at ST L261 says hits are processed outside the lock to avoid that (ST L555-580) -> P6-S119, P6-S120
- **P6 AP-06** — a failed close keeps the inning in memory "for reconciler recovery" (ST L556-559, L574-575), which no code performs, and the EOD clear then drops it with its row still open -> P6-S058, P6-S062
- **P6 AP-07** — an inning with no tick closes at EOD at its entry price (ST L448), the mechanism the committed comment gives for the disabled component's rows (SYS L497-502, HISTORICAL) -> P6-S061, P6-S052
- **P6 AP-08** — `_eod_fired` is never reset, so after midnight in the same process no inning cascades (ST L164, L185, L440, L607) -> P6-S063, P6-S064
- **P6 AP-09** — at start-up an IN_PROGRESS eod_squareoff_log row sets `_eod_fired` as a COMPLETE row does (ST L172-191; core/state_store.py L1300-1308) -> P6-S099
- **P6 AP-10** — innings left open by an earlier process are neither loaded, closed nor updated (ST L119-195) -> P6-S100 (L1-027)
- **P6 AP-11** — the tick close uses the LTP even when the stop was found on the bid or ask, and in LTP mode bid and ask are always 0.0 (ST L248-249, L262-265, L789, L795; data/live_feed.py L191, L283-300) -> P6-S049, P6-S051 (L1-057)
- **P6 AP-12** — an exception in the tracker's tick path ends the dispatcher's batch for the candle store too (main.py L2964-2969; data/live_feed.py L602-618) -> P6-S123, P6-S124
- **P6 AP-13** — exceptions in the tracker's `PositionClosed` handler outside its insert and alert tries reach the publishers as `EventDispatchError` (ST L280-283, L304, L315-316, L405; core/events.py L321-345) -> P6-S048, P6-S123
- **P6 AP-14** — the strategy-derived stop and target (the FIXED_PCT copy and the two A09 calls) are unreachable on the committed wiring, and the docstrings name a `StrategySchema` type (ST L113, L660, L813-861) -> P6-S066 to P6-S068 (L1-010, L1-082)
- **P6 AP-15** — the effect-telemetry registry entry carries line numbers that do not match the baseline (config/expected_managers.yaml L205-211) -> P6-S070
- **P6 AP-16** — simulated stops and targets are neither rounded nor snapped to the tick (ST L678-683) -> P6-S126.

P6-S139 — [FACT] Index of points for the AUDIT, slippage recorder (always constructed, P6-S013):

- **P6 AP-17** — four silent failure routes: the enrichment reads (SR L283-284), the quote read (L173-174), the trade read (L298-299) and the three best-effort inserts, whose results are not read (SR L149, L175, L190; core/state_store.py L2554-2571) -> P6-S019, P6-S026, P6-S030, P6-S091, P6-S121 (L1-021)
- **P6 AP-18** — a 429 on the recorder's post-fill quote penalizes the "order" category (SR L159; broker/zerodha_adapter.py L1818, L2053-2056) -> P6-S134, P6-S135 (L1-038)
- **P6 AP-19** — a `slippage_pct` of 0.0 is stored as NULL and zero figures are read as absent (SR L123-126, L139, L141) -> P6-S024, P6-S127
- **P6 AP-20** — the `ltp` column holds the fill price, `captured_at` is the insert time, and `recent_range_pct` and `exchange_timestamp` are never written (SR L150, L171, L177; core/state_store.py L2536, L2548-2552) -> P6-S022, P6-S027, P6-S028
- **P6 AP-21** — the enrichment docstring "all None on any miss — never raises" against the values kept after a partial miss (SR L250, L270-273) -> P6-S020
- **P6 AP-22** — substituted fill figures reach the recorder unmarked (broker/order_monitor.py L989-990, L1006-1007; core/events.py L93-107) -> P6-S038, P6-S039 (L1-048)
- **P6 AP-23** — the roll-up measures stop and target slippage against `sl_initial` and `tgt_initial`, not the stop or target in force at the exit (SR L199, L205-208) -> P6-S033, P6-S037
- **P6 AP-24** — sources that can disagree: the roll-up's exit price from the trades row against inning 1's from the event, and the roll-up's band from `entry_target_price` against OP's from the trigger price (SR L198-200, L228; ST L277; OP L983-991) -> P6-S085, P6-S096
- **P6 AP-25** — the three slippage tables have no FOREIGN KEY and no UNIQUE, and `order_execution_log.order_id` holds the internal id (core/schema.sql TABLES 31 to 33; SR L119) -> P6-S018, P6-S090 (R-02)
- **P6 AP-26** — `market_execution_context` is written on every Live fill and read by no code (SR L175-182) -> P6-S087, P6-S131 (L1-018)
- **P6 AP-27** — `publish` submits to the recorder's executors with no try, so a `RuntimeError` at interpreter exit would come before the synchronous handlers (core/events.py L317-319) -> P6-S122
- **P6 AP-28** — events queued in the recorder's executors may be lost at a stop (P6-S103), and nothing calls `EventBus.shutdown` (core/events.py L347-351) -> P6-S103
- **P6 AP-29** — a failure of the recorder's construction is logged as non-fatal and the process runs on with no slippage records (main.py L3093-3101) -> P6-S008
- **P6 AP-30** — two of the store's innings readers have no non-test caller (core/state_store.py L2872-2887, L2906-2942) -> P6-S136 (R-04).

