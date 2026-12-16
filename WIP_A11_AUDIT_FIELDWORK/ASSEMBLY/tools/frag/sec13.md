## 13. Cross-topic handoffs and records observations

Made by script (ASSEMBLY/tools/sec13.py). Nothing in another topic's records is changed, reclassified, answered or closed.

### 13.1 Handoffs by owner topic

The rows of each part's section n.5 (with the checks' corrections, applied by operations in the part sections), grouped by the owner topic(s) the row's first cell names; a row naming two topics is listed under each. The row is carried in full, its cells after the first separated by " ‖ ".

#### Owner topic A01

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A01 | AU1, 5.5 | (wiring, event bus) ‖ main.py wiring (resolver L2349 and L3070, OrderPlacer L3061-3088 with no default protocol and no breakeven manager, LIM offset L3018-3022) and the event bus's collect-and-raise (core/events.py L300-340), cited ‖ FP-05, FP-18, FP-21, FP-35, FP-02 |
| A01 | AU2, 6.5 | main.py call sites: TRM construction, start, stop and health wiring (main.py L3143-3155, L3977, L1756-1760, L4080); the market-hours rule beside the shared calendar and the holiday guard at boot (main.py L2098-2102); the shutdown order (FIX-060 event first, main.py L1628-1629) on the rate-limit abort route; restart and boot order for the exit-retry queue ‖ RQ-02, RQ-27, RQ-29, RQ-36, RQ-43; RQ-06 (shutdown part) ‖ call sites; P7-S132 SQ2 open for RQ-29's shutdown part only (RQ-06's shutdown part, a TGT-only abort that reaches neither the emergency exit nor the hard kill, stays a pointer without the open-question form) (corrected at check: AU2 check F.1, A01; RESOLUTION 6 (AU2), 9.1) Draft wording: «call sites; P7-S132 SQ2 open» |
| A01 main.py (wiring and call sites) | AU3, 7.5 | C36a (L1-004), C37 (L1-005), M-44 (L1-009, MATCH) ‖ the literal `enabled=True` at main.py L2979 (SB-01); the wiring of STM, BEM and SBM and their consumers (SB-02, SB-03, SB-04, SB-42); the reconnect lambda L2992-L2994 (SB-07); the start and shutdown order L1753, L3960-L3976 (SB-13); the constructor with no `on_critical_failure` (SB-16); the start-up guard's call site L3436-L3443 (SB-30, cross-reference only); the tick dispatcher's wiring, main.py L2964-L2969 (SB-45), and no boot subscription of an open position's token (SB-46) (added at check: AU3 check F.1, A01 (if accepted); RESOLUTION 4) |
| A01 (main.py) | AU4, 8.5 | M-28, M-31 ‖ Cites M-28 for the shared `_PRODUCT_TO_INTENT` constant and A11's posture at its site (XF-53, XF-57). Cites M-31: the unused import it names is in orders/shadow_tracker.py L56, a P6 file (AU6), and SEM has none (XF-57). Hands the main.py side of these: the wiring try, where a raise after SEM.start() leaves the callback registered and skips the stop (XF-01); the census line in the same block (XF-02); the arguments passed to SEM (XF-07, XF-47); the soft-kill callback for an orphan exit leg (main.py L834-837, XF-55); the construction, boot guard and shutdown call sites (XF-39 to XF-41) ‖ XF-01, XF-02, XF-07, XF-39, XF-40, XF-41, XF-47, XF-53, XF-55, XF-57 |
| A01 (main.py wiring and start-up order) | AU5, 9.5 | A01 C36d (through A04 CL-10 and A09 PD-29) ‖ Placer, FEE and monitor construction (main.py L3027-3045, L3109-3136); hydration before FEE and before `order_monitor.start()` (main.py L3039, L3960); the live feed and order monitor started before `order_reconciler.start()` (main.py L3947, L3960-3961), so the start-up pass can overlap the fill path; OrderPlacer built without `default_order_protocol` (main.py L3061). GT-36, GT-39, GT-06, GT-32, GT-03 |
| A01 (main.py, the bus, time) | AU6, 10.5 | L1-057 owner text (the dispatcher) ‖ The tracker built with no try and without `strategies` (main.py L2946-2958; SH-11); the dispatcher loop with no try (main.py L2964-2969; SH-10); the recorder's non-fatal construction (main.py L3093-3101; SH-33); `EventBus.publish` submitting with no try and no non-test call of `EventBus.shutdown` (core/events.py L317-319, L347-351; SH-26, SH-27); the bus's EV4 behaviour cited as MATCH (SH-32) |
| A01 | AU7, 11.5 | C14, C15 (L1-002, L1-003); S-28, S-29 (R-17, R-18); C20 (cited); M2 A05 CA-10's call sites ‖ The A11 effects of the start-up and shutdown order (LC-04, LC-06, LC-07; section 2.6.3); the signal-handler placement and the unguarded late steps are A01's (cited, not changed) |

#### Owner topic A02

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A02 | AU1, 5.5 | (keys) ‖ The definitions and loader of `smart_tgt.enabled` and `sl_limit_offset_pct` stay A02's; A11 cites the use only ; added: `tgt_retry.enabled` (config/system_config.yaml L486-487, A02's definition): FP-03's latent part cites its only read site (main.py L3153, TGTRetryManager), which P1's "TGT retry queued" verdict does not consult (added at check: AU1 check F.5, A02; RESOLUTION 6 (AU1)) ‖ FP-10, FP-25 |
| A02 | AU2, 6.5 | `tgt_retry` keys (R-21); `capital.emergency_exit_buffer_pct` (L1-011); no key exists for the exit retry's TTL or MAX_RETRIES, the emergency order type or the TGT retry's market window ‖ RQ-32, RQ-41 ‖ key definitions; L1-011 disposition in AU4 |
| A02 configuration definitions | AU3, 7.5 | K-28 (L1-015), K-67 (R-24, MATCH), T-14 (L1-010) ‖ the `smart_tgt` keys, their reads and effect (SB-01, SB-40); the per-strategy `smart_tgt_*` fields with no reader (SB-19); BEM's `trailing_sl_*` fields with no validator (SB-24); the loader's volume comment (SB-20); config_auditor finding A4 (SB-30, cross-reference only); SB-40's SBM buffer key `capital.emergency_exit_buffer_pct` (SYS L206; CL L351, L374-L379; not passed to SBM); the registry file `config/expected_managers.yaml`, which the index's path rule gives to A02 (index L66, "`config/` (all YAML and CSV, except `config/cron_registry.yaml`)"), cross-reference only (added at check: AU3 check F.1, A02; RESOLUTION 6 (AU3)) |
| A02 (configuration) | AU4, 8.5 | K-07, K-22, K-66 ‖ Cites K-07: capital.emergency_exit_buffer_pct is not read by SEM, which uses the literal constant (XF-07); the sl_limit_offset part of the same point reaches SEM and takes effect (XF-47). Cites K-22: no range or sign check on the structure_exit keys, and structure_exit.sl_buffer_pct is not tied to sr_detector.sl_buffer_pct (XF-15). Cites K-66 (R-23) for the committed structure_exit values, which are FACT about the file only (XF-39, XF-43 to XF-45). Hands the config auditor's owner rule as SEM's subject (XF-40) ‖ XF-07, XF-15, XF-39, XF-40, XF-43, XF-44, XF-45, XF-47 |
| A02 (configuration keys) | AU5, 9.5 | A02 K-42 (R-19); K-40, K-41 through A09 XC-10 (R-50) ‖ The keys of Q8 at their readers, defaults, validators and committed values; the stale P1 gate texts (CL L2031-2036, SYS L151-154) against the P2 guard split. GT-48, GT-33, GT-34 |
| A02 (configuration definitions) | AU6, 10.5 | K-60, K-69, T-14 ‖ The three `shadow_tracker` keys and `slippage_bands` as A11 reads them (SH-38, SH-39, MATCH); the strategy fields the tracker never receives (SH-11; L1-010, disposition in AU3); the effect-telemetry registry file config/expected_managers.yaml (SH-12), which A11_SOURCE_FILE_INVENTORY L116 gives to A02 (added at check: AU6 check F.1, A02; RESOLUTION 6 (AU6)) |
| A02 | AU7, 11.5 | K-12, K-21, T-07, K-47 (L1-012, L1-013, R-01, R-20) ‖ A11's reads, floors, casts and units per key (section 2.6.1; LC-20, LC-21); the definitions and key names stay A02's |

#### Owner topic A03

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A03 | AU1, 5.5 | (columns) ‖ The verdict column and the retry flag columns and query (state_store L1639-1656, L1687-1699); A11 records only its own writes ‖ FP-03, FP-10, FP-12, FP-28, FP-33 |
| A03 | AU2, 6.5 | the flag setters' missing status predicate and `updated_at` moves (L1-020); the reads (R-28) and the setters' contract (R-29); the stuck-EXITING reader that meets P2's EXITING writes; the SL lookup's five statuses against the cancel's four ‖ RQ-04, RQ-14, RQ-15, RQ-34, RQ-35 ‖ schema and SQL; L1-090 remains UNKNOWN (no AU2 finding changes it) |
| A03 schema (A11's own reads, writes and predicates) | AU3, 7.5 | Q-09 (L1-025, added side; disposition in AU5), Q-12 (L1-026), Q-32 (R-30, MATCH), R-14 (R-07, UNKNOWN kept), R-34 (L1-030, MATCH), U-06 (L1-031) ‖ STM's `smart_tgt_state` writes and predicates (SB-14, SB-15); BEM's SL lookup against the status CHECK (SB-23); SBM's exposure query and its trades and orders writes against the schema comments (SB-26, SB-28); R-07 stays UNKNOWN / NOT ESTABLISHED (SB-33) |
| A03 (schema) | AU4, 8.5 | R-02, R-03, R-14 ‖ Cites R-02, the trigger: SEM's EXITING mark has no from-state predicate (XF-03), while close_trade has its own predicate (XF-50). Cites R-03, no guard on orders.status (XF-04, XF-22, XF-29). Cites R-14, multiplicity, kept UNKNOWN (XF-12; added side, disposition in AU3). Hands the schema comment on EXITING, which names only the kill switch (XF-35, A03's text), and the product scope of get_open_intraday_positions as SEM relies on it (XF-42) ‖ XF-03, XF-04, XF-12, XF-22, XF-29, XF-35, XF-42, XF-50 |
| A03 (schema and store methods) | AU5, 9.5 | A03 H-05, Q-06, Q-07, Q-08, Q-09, U-28, H-47, Q-33, Q-34, Q-35 ‖ A11 sides only: H-05 stays UNKNOWN (GT-27, with the static ISSUEs GT-06, GT-23, GT-24); Q-06 commit order (GT-16); Q-07 recreate (GT-18); Q-08 latch never cleared (GT-20); Q-09 GTT part (GT-22, GT-05); U-28 stays UNKNOWN (GT-28); H-47 six statuses, four written (GT-44, GT-11); Q-33 inserts and reads (GT-44); Q-34 close gate (GT-41); Q-35 financials (GT-42, GT-16). The plain INSERT on a duplicate gtt_id (SS L2314-2343) is cited in GT-04 |
| A03 (store and schema) | AU6, 10.5 | H-10, H-17, P-01, Q-04, Q-25, H-03, Q-22, Q-44, Q-09 ‖ A11 sides: cap comment and "OPEN" (SH-01, SH-02); `market_execution_context` write-only (SH-25); EOD learning (SH-34); silent inserts (SH-16); open innings at restart (SH-08, SH-29); keys and duplicates (SH-24); unused innings readers (SH-28); innings writes (SH-40); the innings close setter (SH-03; L1-025, disposition in AU5). The store's own thread safety under the recorder's two workers is A03's (SH-53, pointer). The `leg` comment at core/schema.sql L1057 is stale against the recorder's writes (SH-19; section 11) |
| A03 | AU7, 11.5 | H-09, H-28, R-01, R-09, R-25, R-42 (R-03, R-26, R-05, R-06, R-35, R-36); OIR A03-03, A03-17, A03-22, A03-30, A03-31, A03-33, A03-34, A03-36, A03-37, A03-38 ‖ A11's own writes, reads and predicates on `trades`, `orders` and `gtt_state` (LC-01, LC-14, LC-15, LC-19, LC-24); the GTT close's trades predicate as consumed (SS L2433, `AND status IN ('OPEN', 'PARTIAL')`; LC-25) (added at check: AU7 check F.5, A03; RESOLUTION 4); the trigger, the CHECK constraints and the store methods stay A03's |

#### Owner topic A04

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A04 | AU1, 5.5 | (contracts cited) ‖ The adapter's validation, snap and limiter acquire (place_order), `cancel_order` and its default, `track` and its duplicate-id ValueError, the order monitor's restart re-tracking, `get_quote`. A11 cites these contracts and does not re-decide them ; added: (1) FP-40: the adapter's FAILED marking of the internal order on every SDK exception and its translation of network errors and timeouts to BrokerTimeoutError (broker/zerodha_adapter.py L307-311, L325-327, L655-661); A04 OA-08 and OA-20 (A04 RTR L60) cited unchanged; OIR A04-16 (Rama answered OPEN) cited, not answered; (2) LC-05 (FP-41's finding): the monitor's restart re-tracking of ENTRY rows (fact relied on) (added at check: AU1 check F.5, A04; RESOLUTION 4) ‖ FP-01, FP-02, FP-04, FP-06, FP-08, FP-09, FP-16, FP-29, FP-34 |
| A04 | AU2, 6.5 | adapter contract: tick snap (ZA L567-569, L1383-1463), product resolution and the delivery lock, validation ValueErrors, the limiter's BrokerRateLimitError and RateLimitAbortedError outside the adapter's try, cancel_order's result, get_positions' netting and silent failure classes, MARKET without market_protection (R-09), get_quote_raw keys (R-38); M2 A04 OA-07; A04 OA-04 (IS-427): what `kite_status_code` holds decides whether the LTP-validation classifier's numeric half can match (OP L3345-3348) and so the reachability basis of the exit-retry records (RQ-07 to RQ-11, RQ-24, RQ-29, RQ-31) and RQ-51; contract only (added at check: AU2 check F.1, A04; RESOLUTION 6 (AU2)) ‖ RQ-06, RQ-11, RQ-16, RQ-17, RQ-19, RQ-20, RQ-22, RQ-23, RQ-25, RQ-26, RQ-28, RQ-29, RQ-41, RQ-49 ‖ contract only; L1-045 disposition in AU4, R-38 in AU6, R-09 later sides in AU3 and AU4 |
| A04 broker protocol, adapter, rate limiter, order monitor | AU3, 7.5 | OA-16 (R-09, added side; disposition in AU2), OA-20, OA-22 (L1-035), RD-12 (L1-040), CS-04 (L1-044), RL-04 (L1-047), CG-11 (L1-053), CS-28 (R-40, MATCH), CG-27 (R-42, MATCH) ‖ the trail's call and its variety (SB-11; broker answer SB-31); the 0.0 quote (SB-12); the substring classification (SB-09, SB-25); the two tokens (SB-10); rounding and the adapter's snap (SB-18); BEM's modify with `symbol` (SB-25); SBM's `place_order` without `market_protection` (SB-27); the status mapping behind SBM's live-stop set (SB-26); the broker's answers to BEM's and SBM's orders (SB-32) |
| A04 (adapter, monitor, costs) | AU4, 8.5 | OA-12, OA-16, CS-01, CS-10, MO-05, MO-16, RD-05, CG-02, CG-05, CG-06, CG-07, CG-23 ‖ Cites each as kept. Hands the A04-side facts that A11's records rest on (A04 decides on them): the Kite REJECTED-to-FAILED mapping, with EXPIRED never mapped (XF-21); the event figures written to exit-leg orders rows (XF-22); no mark on a substituted quantity or price (XF-23); the monitor's conflicting texts on exit-leg timeouts (A04 MO-16's own subject, cited; XF-20 MATCH on the A11 side) (corrected at check: AU4 check F, section 5, A04; RESOLUTION 2.3) Draft wording: «the monitor's conflicting texts on exit-leg timeouts (XF-20)»; a round-trip contract that carries no direction (XF-24); the contract for a zero price (XF-25); get_positions returning [] for an unexpected response (XF-05); the cancel result contract (XF-04, XF-29); MARKET sent without market_protection (XF-46, with OA-16 as added side, disposition in AU2); get_quote's last price taken without a finite test (XF-60, pointer) (added at check: AU4 check F, section 5, A04 (if accepted); RESOLUTION 4); costing fail-open (XF-52); the poll thread (XF-56); the orphan exit leg (XF-55); the monitor loop's lack of redelivery after a raise (XF-18); modify's snap (XF-13, XF-45); get_quote and get_positions as SEM's helpers call them (XF-59); the adapter reached through a private attribute (XF-54); runtime exit-leg reports (XF-37) ‖ XF-04, XF-05, XF-07, XF-13, XF-18, XF-20 to XF-25, XF-29, XF-37, XF-45, XF-46, XF-52, XF-54, XF-55, XF-56, XF-59 |
| A04 (broker adapter) | AU5, 9.5 | A04 OA-17, OA-24, OA-25, RD-05, RD-08, RD-12, RD-16, RD-22, RD-29, CS-12, PR-01, PR-13, CG-06, CG-15, CG-23, CL-10 ‖ A11 callers' handling: OA-17 (GT-04, GT-09); OA-24 tag unused (GT-38, GT-04, GT-23, GT-43); OA-25 no validation in GTT actions (GT-46, GT-35, GT-01); RD-05 empty answers (GT-09, disposition in AU4); RD-08 list order stays UNKNOWN (GT-29, GT-14); RD-12 0.0 quote (GT-49, disposition in AU3); RD-16 stays UNKNOWN (GT-30, GT-10); RD-22 holdings in `held` (GT-10); RD-29 `get_trades` caller (GT-45, GT-14); CS-12 untranslated GTT payload (GT-12, GT-25, GT-23); PR-01 literal "CNC" (GT-38, GT-42); PR-13 position rule (GT-10); CG-06 and CG-23 the GTT close's "CNC" (GT-42, GT-14); CG-15 stays UNKNOWN (GT-31, GT-14); CL-10 private tick function (GT-36). The rate limiter at ZA L739 and L787 is cited in GT-50; the broker's GTT statuses and refusal texts in GT-11, GT-02 |
| A04 (adapter and monitor) | AU6, 10.5 | RD-01, MO-05, CG-26, RD-34 ‖ The recorder's quote read and the 429 category (SH-17; RD-01's KNOWN DEFECT stays A04's); substituted fill figures received unmarked (SH-21); the slippage settings the recorder does not read (SH-35); the raw quote contract as used (SH-41); the monitor's `slippage_pct` convention (broker/order_monitor.py L136-142) as SH-18 relies on it |
| A04 | AU7, 11.5 | CG-12, CL-17, RD-07, MO-25, CS-18 (L1-054, R-08, R-11, R-12, R-39); OIR A04-17, A04-19, A04-20, A04-26 ‖ The adapter calls and arguments at A11's call sites (LC-22), the absence of any A11 `get_open_orders` caller (LC-17), the status sets A11 copies (LC-14), the rate limiter's abort as A11 meets it (LC-07); the adapter, the monitor, the limiter and the mapping stay A04's |

#### Owner topic A05

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A05 | AU2, 6.5 | feed subscription and callback registration (L2-08, L2-09); the instrument cache's raising get_by_symbol inside the tick callback (L2-01) ‖ RQ-07, RQ-08, RQ-44, RQ-45 ‖ feed and cache contract |
| A05 feed and caches | AU3, 7.5 | CA-01 (L1-058), CA-05 (L1-059), CA-11 (L1-060), CA-14 (R-13), CA-25 (R-43, MATCH), IN-03 (L1-062), XC-06 (L1-068), HA-03 (M2 pointer) ‖ candle volume (SB-20); the reconnect history and synthetic candles (SB-07); the store's callback and read API (SB-38); the tick values in the instrument cache (SB-18, SB-33); the feed consumers documented for BEM and SBM (SB-03, SB-04); BEM's unfiltered candle callback (SB-22); the hollow-tick filter, data/live_feed.py L580, which passes NaN and infinity (SB-44); the consumer thread and its queue (SB-45); the subscription (SB-46) (added at check: AU3 check F.1, A05 (if accepted); RESOLUTION 4) |
| A05 (candle feed) | AU4, 8.5 | CA-05, CA-25, HA-03, HA-16 ‖ Cites CA-05 (synthetic candles), CA-25 (the read API) and HA-03, all added side, disposition in AU3 (XF-16, XF-41, XF-43), and HA-16 (XF-43). Hands two points: a NaN close, which passes the trail's wrong-side guard when the quote fails (XF-16); and whether 1-minute closes reach SEM at the baseline while the tick-to-candle feed is dormant (section 12) ‖ XF-16, XF-41, XF-43 |
| A05 (feed) | AU6, 10.5 | LF-12 ‖ Bid and ask used only for the stop test, LTP close (SH-09); no owner subscribes the innings' symbols (SH-06); the SDK payload and invalid prices stay UNKNOWN (SH-29 items (f), (g)) |
| A05 | AU7, 11.5 | FB-01, FB-02, FB-07, FB-14, XC-04, IN-09, CA-10 (L1-063 to L1-067, R-14, M2); OIR A05-02, A05-12 to A05-14, A05-20 to A05-22, A05-55 ‖ No A11 reader of the F&O ban list (LC-23); A11's tick getters, quote keys and literals (LC-12); the feed's callback isolation as A11 relies on it (section 2.6.2); IN-09 stays UNKNOWN |

#### Owner topic A06

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A06 or A10 (DUPLICATE_SYMBOL) | AU5, 9.5 | none ‖ The guarantee that adoption's symbol match relies on (CGM L286-287) is cited, not verified. GT-23; section 12 |
| A06, A07, A18 (signal processor guard and resume paths) | AU6, 10.5 | PQ-12, PQ-13 ‖ `is_tracking` as the guard calls it on the three entry paths (SH-36, SH-37, MATCH); the lock wait at SH-04 |
| A06, A07 | AU7, 11.5 | OIR A06-08 (C-23) ‖ No direct crossing: A11 receives a trade only through A10's fill handling |

#### Owner topic A07

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A07 strategies | AU3, 7.5 | XS-19 (R-44, MATCH) ‖ the strategy files' `order_protocol` and `smart_tgt_*` values (SB-02, SB-19) |
| A06, A07, A18 (signal processor guard and resume paths) | AU6, 10.5 | PQ-12, PQ-13 ‖ `is_tracking` as the guard calls it on the three entry paths (SH-36, SH-37, MATCH); the lock wait at SH-04 |
| A06, A07 | AU7, 11.5 | OIR A06-08 (C-23) ‖ No direct crossing: A11 receives a trade only through A10's fill handling |

#### Owner topic A08

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A08 (zones) | AU4, 8.5 | CZ-01, CZ-12, FC-05, FC-06, FC-11, FC-16, FC-24, VO-11, RT-02, XW-01, XW-02, XW-12, XW-15, XW-18, XW-20, XW-22 ‖ Cites each as kept. Hands: SEM's direct import of A08's private `_strong_close` (SEM L70), recorded within A08 XW-20's point (L1-081), with no separate ISSUE (XF-44); a zone set that is missing or past its TTL leaves an open trade unmanaged with no log line (XF-17, SEM side); the census entry (XF-02, with XW-02); the Phase A buffer key, which is not tied to SEM's key (XF-15) ‖ XF-02, XF-15, XF-17, XF-39, XF-40, XF-43, XF-44, XF-45, XF-47 |
| A08 | AU7, 11.5 | OIR A08-22, A08-31 (C-24, C-25) ‖ SEM's import of `_strong_close` and its zone reads (unreached); pointers to AU4's XF-44 and XF-17 |

#### Owner topic A09

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A09 | AU1, 5.5 | PD-04 (R-15), PD-19 (R-49) ‖ A11 is an added side; disposition in AU3 (R-15) and AU5 (R-49). A11 cites the callers' side: the SL limit price from the configured offset, and `calc_tgt_price` with the fill price. FH-36 (the A09 helpers at P1's call sites: `calc_tgt_price` at OP L2872 and L3166, `clamp_exit_into_band` at LIM L324 and L346) is cited only (D-49, D-52 D1) ‖ FP-25, FP-15, FP-04, FP-27, FP-19 |
| A09 | AU2, 6.5 | calc_tgt_price and clamp_exit_into_band as called (FH-36 cited only: LIM L560, OP L2715, OP L3565); the cost calculation and capital release that a retried TGT's fill makes under MIS / INTRADAY; marketable_limit_price's result at about one tick (L1-084); R-49 ‖ RQ-05, RQ-19, RQ-25, RQ-26, RQ-29 ‖ call, inputs, value and use only; L1-084 and R-49 dispositions in AU5 |
| A09 prices and capital formulas | AU3, 7.5 | PD-02 (L1-083), PD-04 (R-15), PD-28 (L1-087, MATCH) ‖ `DEFAULT_TICK` and the tick fallbacks (SB-18); BEM's use of `calc_sl_limit_price` and the non-positive limit (SB-25, SB-32); the helper calls in the dormant classes (SB-41); A09's formulas are not re-audited (D-49) |
| A09 (formulas) | AU4, 8.5 | PD-04, PD-20, FL-09, FL-27 ‖ Cites PD-04: calc_sl_limit_price can return 0.0 and SEM does not check it (XF-13; added side, disposition in AU3). Cites PD-20: SEM uses the EMERGENCY_EXIT_BUFFER_PCT constant (XF-07), while the sl_limit_offset reaches SEM (XF-47). Cites FL-09 (added side, disposition in AU5) and FL-27 (D-49) for release_used on the exit side (XF-25, XF-49). Cites DEFAULT_TICK as SEM's fallback (XF-59); marketable_limit_price documents only ValueError while Decimal rounding raises InvalidOperation on +inf (XF-60, call only) (added at check: AU4 check F, section 5, A09 (if accepted); RESOLUTION 4) ‖ XF-07, XF-13, XF-25, XF-47, XF-49, XF-59 |
| A09 (price helpers, capital) | AU5, 9.5 | A09 PD-05, PD-19, PD-29, FL-09, XC-10 ‖ PD-05 unchecked helper result on the GTT legs (GT-01, GT-02; AU2 records its side); PD-19 `calc_gtt_limit_price` calls (GT-46, GT-01); PD-29 positive tick on this route (GT-36); FL-09 `release_used` once per trade through the close gate only (GT-15, GT-16, GT-41; AU4 records its side); XC-10 delivery switches (GT-33) |
| A09 (price math) | AU6, 10.5 | PD-01 ‖ The tracker's unreachable copy and A09 calls (SH-11); `calc_tgt_price`'s R:R form used, not re-audited, to size SH-22's bias; capital/fund_manager.py's lock on the daily-loss path (L1261, L1361), which SH-04 cites; the file is A09's (inventory L112), not A13's (added at check: AU6 check F.1, A09; RESOLUTION 6 (AU6)) |
| A09 | AU7, 11.5 | PD-14, PD-03 (L1-085, M2) ‖ The exit callers' handling of non-finite prices (LC-13) and the rounding implementations A11 uses (LC-12); the release arithmetic and FH-36's formulas stay A09's (cited only) |

#### Owner topic A10

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A10 | AU1, 5.5 | AS-01 (B-091) ‖ Cited: the selection at OP L961 and the absent reader stay A10's. A11 adds only the receiving side: the protective route is always LIMIT_TRIPLE on the committed wiring, so the CO exit path and its texts are unreachable ‖ FP-18, FP-19, FP-31 |
| A10 | AU1, 5.5 | AS-09 (B-092) ‖ Cited: the placer's cancel lookup and arguments stay A10's. A11 adds the one-argument cancel at OP L3267 on P1's CO route and the two calls at OP L2608 and L3038 ‖ FP-09, FP-34 |
| A10 | AU1, 5.5 | AS-11 (B-093), AL-04 ‖ Cited: the alert bodies and the PARTIAL FILL delivery stay A10's. A11 adds the protective state the texts claim (tick marks, "SL placed") against what P1 placed ‖ FP-13 |
| A10 | AU1, 5.5 | AL-08 (B-095) ‖ Cited: the 0.0 fill conversion and the absent check stay A10's. A11 adds the protective consequence (legs priced from 0.0; LONG verdict 1) ‖ FP-14, FP-15 |
| A10 | AU1, 5.5 | AL-15 (B-097) ‖ Cited: the continuation after a commit or record failure stays A10's MATCH. A11 adds that the protective call still runs and reads no kill-switch state, and this is now an A11-side ISSUE (FP-36, result changed at check): placement under HARD_KILL against the adjacent comment (OP L2129-2135) and the kill's texts (IS-420); the point A10 AL-15 hands to A11 and A13 (A10 AUDIT L1824, L1843) gets an A11-side answer; the kill's own consequence stays A13's (corrected at check: AU1 check F.5, A10 AL-15 (B-097); RESOLUTION 2.1) Draft wording: «A11 adds that the protective call still runs and reads no kill-switch state» ‖ FP-36 |
| A10 | AU1, 5.5 | AL-18 (B-098), AL-10 ‖ Cited: the call sites and the synchronous handoff stay A10's. A11 adds whether P1's methods raise into the handlers and the duration question (AL-10 stays UNKNOWN) ‖ FP-21, FP-05, FP-09, FP-14 |
| A10 | AU1, 5.5 | AL-20 (B-099) ‖ Cited: A10's calls against A10's texts stay A10's MATCH. A11 adds the band gate's use of `placeable` and the clamp flags on P1's side ‖ FP-27, FP-37 |
| A10 | AU1, 5.5 | AL-06, AL-09 ‖ Cited only, at the points named in FP-35 and FP-22 ‖ FP-35, FP-22 |
| A10 | AU1, 5.5 | AX-04 (R-52), AX-07 (R-53) ‖ A11 is an added side; disposition in AU3. A11 cites the call side of the manager registrations ‖ FP-35 |
| A10 | AU1, 5.5 | (files; FH-38) ‖ orders/order_placer.py and orders/limit_exit_placer.py are A10's files; A11's records concern the protective behaviour in them, not the files' ownership. FH-38 (the entry placement: OP.place L1563-1731, `_persist_entry_orders` L4677-4701, LIM.execute L239-248, CO.execute L123-133 and L156-165) is cited only (D-49, D-52 D1) ‖ all FP records; FP-18, FP-13 (FH-38 cited) |
| A10 | AU2, 6.5 | the texts of FIX-028 (L1-096, OIR A10-40 cited only); the exit-reason taxonomy in OM (four values); OM.insert_orders_atomic's `price > 0` on a None TGT price; the files OP, FEE and LIM, whose A11 paths AU2 audited ‖ RQ-11, RQ-12, RQ-21, RQ-45 ‖ the files stay A10's |
| A10 entry and exit legs (OP, CO) | AU3, 7.5 | AL-06 (L1-094), AS-01 (L1-091, added side; disposition in AU1), AX-04 (R-52, MATCH), AX-07 (R-53, MATCH) ‖ OP's CO_PLUS_TGT and `trailing_sl_enabled` gates (SB-02, SB-03); OP's token-0 comment (SB-17); OP's unregistration handlers (SB-14, SB-30); OP's unused `new_trade_id` import (SB-21); the fill handling of SBM's 'EOD' row (SB-28); row multiplicity (SB-23, SB-33); FH-05 branches 1 and 2 (section 2.5); FH-38 cited only (SB-11); the fill price as STM's entry, interface (SB-44); the registration site subscribes nothing, interface (SB-46) (added at check: AU3 check F.1, A10 (if accepted); RESOLUTION 4) |
| A10 (placer and OM, entry side and file owner) | AU4, 8.5 | AL-10, AS-09, AS-28 ‖ Cites AL-10 for the runtime of exit-leg events, kept (XF-37); AS-09 for the OCO helper's adapter route (XF-54; added side, disposition in AU1; whether A11's site should carry its own ISSUE is a section 12 point); AS-28 (XF-53). Hands A10's own texts: close_trade's stale "order_placer.py:2249" pointer (XF-34) and `_FillEntry`'s "populated for symmetry" (XF-36 as corrected) (corrected at check: AU4 check F, section 5, A10; RESOLUTION 6 (AU4)) Draft wording: «`_FillEntry`'s "not consulted" (XF-36)». Hands, call side only: OM.get_trade raising (XF-18); close_trade's raises, ceiling and partial-exit WARNING (XF-26, XF-27); OM's private `_store` (XF-28); an entry price of NULL or 0 at fill (XF-25); SL-row multiplicity at placement (XF-12); the entry branches of the handlers, not audited here (XF-19, XF-48); close_trade's read-back after the commit (XF-61, call side) (added at check: AU4 check F, section 5, A10 (if accepted); RESOLUTION 4) ‖ XF-12, XF-18, XF-19, XF-22, XF-25 to XF-28, XF-31, XF-34, XF-36, XF-37, XF-48 to XF-54, XF-56 to XF-58 |
| FH-37 (rehydration; P7 and A10) | AU4, 8.5 | FH-37 ‖ Cited only (D-49, D-52 D1): the rehydration of a SEM flatten row that is still OPEN (XF-31) ‖ XF-31 |
| A06 or A10 (DUPLICATE_SYMBOL) | AU5, 9.5 | none ‖ The guarantee that adoption's symbol match relies on (CGM L286-287) is cited, not verified. GT-23; section 12 |
| A10 (OP, FEE, OM files) | AU5, 9.5 | FH-08 non-DELIVERY branches (AU1's); FH-37 ‖ The callers' handling of the placer's exceptions (GT-02); `_place_co_tgt_exit` with no `is_gtt` test and the LIMIT_TRIPLE default (GT-03); the exit retry's TGT-only route and its memory-only queue and TTL (GT-08, GT-32); FH-34 `_finalize_cnc_gtt` inside A10's file (GT-07); OM L284's `exits_verified` UPDATE (GT-07); FH-37 `rehydrate_fill_map` cited only (GT-03); a late fill event for a closed trade (GT-26, not traced) |
| A10 (order placer) | AU6, 10.5 | none ‖ OP's `PositionClosed` publish and catch (SH-32, SH-50); FIX-013's target recalculation from the fill (orders/order_placer.py L2846-2848, L2870-2878, L3164-3172) as the reference SH-22 compares with; OP's band from the trigger price (SH-23, SH-39); OP L3404 as the only feed subscription (SH-29 item (b)) |
| A10 | AU7, 11.5 | AX-10, AL-10 (R-54, R-16 added side); FH-36, FH-37, FH-38 ‖ The receiving side of the filled entry (LC-05, LC-16; section 2.6.5 A10 row); FH-37 cited only (section 2.5); the entry side and the rebuild stay A10's |

#### Owner topic A11

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A03 schema (A11's own reads, writes and predicates) | AU3, 7.5 | Q-09 (L1-025, added side; disposition in AU5), Q-12 (L1-026), Q-32 (R-30, MATCH), R-14 (R-07, UNKNOWN kept), R-34 (L1-030, MATCH), U-06 (L1-031) ‖ STM's `smart_tgt_state` writes and predicates (SB-14, SB-15); BEM's SL lookup against the status CHECK (SB-23); SBM's exposure query and its trades and orders writes against the schema comments (SB-26, SB-28); R-07 stays UNKNOWN / NOT ESTABLISHED (SB-33) |
| Other A11 parts (each disposition there; AU4 gives only its side) | AU4, 8.5 | as listed ‖ AU1: L1-092 (A10 AS-09). AU2: R-09 (A04 OA-16); L1-011 and L1-045 (also AU2). AU3: L1-059 (A05 CA-05), R-07 (A03 R-14), R-15 (A09 PD-04), R-43 (A05 CA-25), M2 A05 HA-03; the P3 managers' side of the unregistrations and the trail-count copy (XF-28, XF-49). AU5: L1-052 (A04 CG-06), L1-089 (A09 FL-09), R-41 (A04 CG-23); R-10 (also AU5). AU6: L1-048 (A04 MO-05); the shadow-tracker import of A01 M-31. AU7: L1-028 and R-16 (also AU7); Q7 consolidation (states and sources of truth, section 1.4); the restart route (XF-31); the P7-S132 dependencies (section 10); for AU7, P7-S101 row 9 and P7-S118 point 15 (L1-085 as P7-S101 answers it) as the cross-part side of XF-60 (added at check: AU4 check F, section 5, other A11 parts (if accepted); RESOLUTION 4, 12 item 2) ‖ XF-12, XF-13, XF-16, XF-23, XF-25, XF-28, XF-31, XF-37, XF-41, XF-43, XF-46, XF-49, XF-50, XF-52, XF-53, XF-54, XF-57 |
| AU2, AU3, AU4, AU5 (other A11 parts) | AU6, 10.5 | R-38, L1-010, L1-048, L1-025 ‖ AU2: the other `get_quote_raw` callers (R-38). AU3: L1-010's disposition. AU4: L1-048's exit-fill side; stop moves that SH-22's stop part depends on (with P3). AU5: L1-025's disposition; the GTT monitor as a `PositionClosed` publisher |
| AU7 (A11 consolidation) | AU6, 10.5 | none ‖ Races and threads (SH-03, SH-04, SH-10, SH-53); sources of truth (SH-19, SH-21 to SH-24, SH-50, SH-52); lost events at a stop (SH-26, SH-27) |

#### Owner topic A12

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A12 | AU1, 5.5 | (reconciler) ‖ The reconciler named as backstop in OP comments (cited only); the post-restart fill with no rebuilt fill-map entry (A12's adoption, P7's to establish); the comment "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES" against a reconciler set without REJECTED (no result changes) ; added: (1) FP-40: the reconciler's STATE_UNKNOWN classifier for a timed-out placement (orders/order_reconciler.py L2745-2755, L2768-2770; A12's; cited as a later-dated HISTORICAL source, IS-421); (2) LC-05 (FP-41's finding): the reconciler's adoption, as for FP-16 (added at check: AU1 check F.5, A12; RESOLUTION 4) ‖ FP-06, FP-10, FP-16 |
| A12 | AU2, 6.5 | recovery adoption's needs_tgt_retry flag with no protocol test (ORC L4458-4463); G5b's recovery SL against a queued exit retry; finding broker orders with no local row; closure classification of an emergency fill stored as EOD_SQUAREOFF; recovery after a restart; the stuck-EXITING reader ‖ RQ-14, RQ-21, RQ-23, RQ-24, RQ-25, RQ-27, RQ-28, RQ-29, RQ-35, RQ-40 ‖ pointer; P7-S130 open for the DELIVERY case |
| A12 session close, square-off, closure, reconciliation | AU3, 7.5 | U-06's EOD rule (via L1-031, A03's item); check 8 and check 9 of the reconciler (cited, no ID in the slice) ‖ eod_cleanup step 3 and the `smart_tgt_state` rows (SB-13, SB-15) (scripts/eod_cleanup.py, whose step 3 this is, is A12's by the index, Appendix A L311; see the A19 row) (added at check: AU3 check F.1, A12; RESOLUTION 6 (AU3)); the reconciler's terminal markers (SB-09); check 8 CO_SL_DRIFT (SB-08); the FIX-155 guard that counts SBM's 'EOD' MARKET row (SB-28, SB-30); closure of a trade after an emergency exit (SB-29) |
| A12 (square-off, CHECK1, reconciliation, closure classification) | AU4, 8.5 | none cited ‖ Hands these as pointers; A12 decides on each: stuck-EXITING resolution of a SEM flatten whose fill closes no trade (XF-09; allocation note P7-S126 / P4-S191) (corrected at check: AU4 check F, section 5, A12; RESOLUTION 6 (AU4), 9.1) Draft wording: «(XF-09; P7-S132 SQ1)»; the remainder after a partial exit fill (XF-27); the reverse position left by a fill after the close (XF-30); CHECK1 classification of a rehydrated SEM flatten row (XF-31); the backstop for routes that leave a trade open (XF-18, XF-19, XF-32); the EOD square-off doing the same steps in the same order (XF-08); SEM reading no session-close or square-off state (XF-03); the orders/eod_squareoff.py header text against OP L403-404 (XF-48, section 12); OWN_KILL never passed to close_trade (XF-58, section 12); the restart split of A12's own EOD rows: after a restart they are rehydrated and a fill closes the trade through OP as EOD_SQUAREOFF (XF-48 as corrected; P7-S132 SQ1 not answered); the docs/closure_source_contract.md writer columns for OWN_EOD and OWN_KILL (IS-465; with XF-58); the stuck-EXITING re-protection after a raise in the flatten (XF-60) and the capital backstop after a skipped release (XF-61) (added at check: AU4 check F, section 5, A12; RESOLUTION 4, 5.7, 6 (AU4)) ‖ XF-03, XF-05, XF-08, XF-09, XF-18, XF-19, XF-20, XF-24, XF-27, XF-30, XF-31, XF-32, XF-48, XF-58 |
| A12 (order reconciler) | AU5, 9.5 | none (call sites and checks cited) ‖ Monitor call sites ORC L437, L687, L705 and cadence ORC L335, L663, L683-684 (GT-36, GT-48); the delivery exclusion and "spurious" SL comment ORC L860-870 and the G5b and CHECK9 consequences (GT-04, GT-08, GT-18); CHECK1's classification of a closed carried trade and the "mirrors CHECK1" exit-price claim (GT-13, GT-45; not compared); `_check_cnc_overnight_positions` at start-up (ORC L428, cited in GT-32); added: A12's in-flight entry recovery flags `needs_tgt_retry` and relies on G5b for the SL (ORC L4453-4463), and the G5b/CHECK9 working set excludes only trades with an ACTIVE gtt_state row (ORC L975-981), so a DELIVERY entry recovered in flight can reach the TGT-only route (orders/tgt_retry_manager.py L313) (GT-08; pointer, no owner assigned); the adoption prepass's result is discarded and its deferral is an ERROR log only (ORC L691-707, L833; CGM L173-177) (GT-51) (added at check: AU5 check F.1, A12; RESOLUTION 4, 6 (AU5)) |
| A12 (reconciler and EOD) | AU6, 10.5 | none ‖ The reconciler's and the GTT monitor's publishes after a failed financials write (SH-23, pointers); the EOD module's write-ahead row, step-6 publish and recovery fire (SH-31, SH-34, SH-55) |
| A12 | AU7, 11.5 | the fourteen handoff points (lead P7-S044); P7-S132 SQ1 ‖ CHECK9's guard against A11's emergency-exit row (LC-09), the adoption flag and TRM's first attempt (LC-10), CHECK4 and CHECK1 on A11 trades (LC-11) (CHECK1 ends a trade that A12's exit closed before a restart only: after a restart, A12 'EOD' and G5b 'SL' rows still non-terminal are rehydrated by FH-37 and close the trade through OP's exit-fill handler, LC-11 as corrected), CHECK1 and the stuck-EXITING check ending an EXITING delivery trade whose GTT close was refused (LC-25) (added at check: AU7 check F.5, A12; RESOLUTION 4, 5.7), the stuck-EXITING check (LC-01), the GTT reconcile call sites and their discarded result (section 2.6.4 row 7); A12's decisions stay A12's |

#### Owner topic A13

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A13 | AU1, 5.5 | (kill switch) ‖ The kill switch's resting-exit cancel (capital/kill_switch.py L1598-1634) selects from the orders table; A11 hands the consequence that an unrecorded SL is not cancelled, and the hard kill called from P1's routes ; added: (1) FP-36's handed point: the KS6 / HARD_KILL texts (L6, L512-516, L694-698) against P1's placement under a kill; the flatten thread (L1193-1201) and its single resting-exit cancel per trade (L1855-1858) against legs inserted later; A11 cites the contract and the consequence and decides nothing for A13; (2) FP-40: the same cancel cannot see an SL that timed out and has no row; (3) the TGT retry consults the kill (orders/tgt_retry_manager.py L272-276, P2's), cited for the inconsistency (added at check: AU1 check F.5, A13; RESOLUTION 2.1, 4) ‖ FP-01, FP-07, FP-19, FP-24, FP-36 |
| A13 | AU2, 6.5 | is_active() semantics under SOFT_KILL; the hard kill's state, event and cancellation as P2 calls it; whether its cancellation reaches an SL with no orders row; the flatten's status set against EXITING; the persisted triggered_by label; the hard kill's broker-position sweep (KS L1911-2010; IS-437), which acts on a non-zero broker position of a symbol not handled in the trade pass, whatever the local status, i.e. on an EXITING trade's position (RQ-14, RQ-17) (added at check: AU2 check F.1, A13; RESOLUTION 6 (AU2)) ‖ RQ-01, RQ-13, RQ-14, RQ-17 (added at check: AU2 check F.1, A13; RESOLUTION 6 (AU2)), RQ-29, RQ-31, RQ-37, RQ-38, RQ-39 ‖ call and consequence |
| A13 kill switch | AU3, 7.5 | none in the slice ‖ the managers read no kill-switch state (SB-30); the queue-full soft kill as a consequence, interface (SB-45) (added at check: AU3 check F.1, A13 (if accepted); RESOLUTION 4) |
| A13 (kill switch) | AU4, 8.5 | none cited ‖ Hands: SEM reads no kill-switch state before its mark and flatten (XF-03, call side only); the kill switch's helper, set against SEM's cancel write as a contrast (XF-04); soft kill and the orphan exit leg (XF-55); kill-path exits, classified by the filled leg (XF-58) ‖ XF-03, XF-04, XF-55, XF-58 |
| A13 (kill switch) | AU5, 9.5 | none ‖ The hard kill reached through the fill path's emergency exit (GT-02); the M2 soft kill, call and consequence (CGM L723; GT-24, GT-40) |
| A13 (kill switch) | AU6, 10.5 | none ‖ The daily-loss kill sequence that reaches the EOD path while FundManager's lock is held (main.py L774-817, L797; SH-04, pointer); the kill switch's forced-exit quote read (capital/kill_switch.py L1355; SH-58, pointer) (added at check: AU6 check F.1, A13; RESOLUTION 4, 6 (AU6)) |
| A13 | AU7, 11.5 | none ‖ The hard kill after the emergency exit and its shutdown-window route (LC-07), A13's conditional EXITING write as the comparison source (LC-01); the hard kill's flatten skips a trade whose ENTRY product is CNC (capital/kill_switch.py L1748-1760, IS-499), so it is no route to an EXITING delivery trade (LC-25, reach) (added at check: AU7 check F.5, A13; RESOLUTION 4); the kill switch stays A13's |

#### Owner topic A14

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A14 | AU1, 5.5 | (delivery) ‖ Telegram delivery of the texts named in FP-13 (alerts/telegram_notifier.py L348-356: the send signature the PARTIAL FILL call does not meet) stays A14's ‖ FP-13 |
| A14 | AU2, 6.5 | send_alert_recorded (alerts/delivery.py L74) as the emergency exit's alert path; the failure and flat-skip cases send nothing from P2's code ‖ RQ-22, RQ-48 ‖ contract only |
| A14 alerting | AU3, 7.5 | none in the slice ‖ STM's CRITICAL with no callback or notifier (SB-16); OP's "Smart TGT monitoring" text (SB-01); SBM's alert severity and timing (SB-27); cross-reference only; the send's duration under SBM's lock (SB-45) (added at check: AU3 check F.1, A14 (if accepted); RESOLUTION 4) |
| A14 (alerts) | AU4, 8.5 | none cited ‖ Hands: the break alert is sent whatever the flatten's outcome, and a failed send leaves no log line (XF-10, notifier call side); no route that leaves a trade open after its exit leg filled alerts the operator (XF-32); the exit alert's gate (XF-51, MATCH); no break alert when the flatten raises (XF-60) and no exit alert after a committed close whose read-back raised (XF-61) (added at check: AU4 check F, section 5, A14 (if accepted); RESOLUTION 4) ‖ XF-10, XF-32, XF-51 |
| A14 (alerts) | AU5, 9.5 | none ‖ Alert delivery on the calling thread and a silent return with no notifier (CGM L742-750; GT-40, GT-50); alert wording in GT-13, GT-16, GT-21, GT-24 |
| A14 (notifier) | AU6, 10.5 | none ‖ The inning alert's content is A11's (SH-15); the channel is A14's |
| A14 | AU7, 11.5 | none ‖ Whether A11's logged-only failures reach the operator (LC-08; O-02); the alert watcher relays `.flag` sentinel files by SMTP e-mail, not log lines to Telegram (IS-502) (added at check: AU7 check F.5, A14; RESOLUTION 6 (AU7)) |

#### Owner topic A15

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A15 | AU1, 5.5 | (display) ‖ The dashboard's read of `smart_tgt.enabled` (ops_dashboard/backend/services/capacity.py L127, L304) is A15's; cited only ‖ FP-10 |
| A15 | AU2, 6.5 | the TGT retry's health snapshot as an endpoint input; reports that read the stored exit reason and the orders rows' prices; effect telemetry counters (TRM L312, OP L3873) ‖ RQ-21, RQ-26, RQ-36 ‖ pointer |
| A15 reports | AU3, 7.5 | none in the slice ‖ the expected-managers registry's consumer core/effect_telemetry.py (A15, index L183) and the registry file config/expected_managers.yaml (A02, by the index's path rule, index L66) (SB-03, SB-04; cross-reference only) (corrected at check: AU3 check F.1, A15; AU3 check G point 9; RESOLUTION 6 (AU3)) Draft wording: «the expected-managers registry entries for the three classes, read by core/effect_telemetry.py (SB-03, SB-04; cross-reference only; the topic of the registry's reader is an open point, section 12)» |
| A15 (telemetry, census) | AU4, 8.5 | none cited ‖ Hands: the census line reads "NEVER-CONSTRUCTED [expected]" for the structure exit whether or not it is built (XF-02; the census mechanism is A15's) ‖ XF-02 |
| A15 (daily trade review) | AU5, 9.5 | none ‖ The report's reading of `exits_verified` (reports/daily_trade_review.py L489, L550), cited in GT-07 |
| A15 (registry, dashboard, reports) | AU6, 10.5 | none ‖ The readers of the four tables (SH-54, SH-25, SH-28); the census that reads the registry (core/effect_telemetry.py L279-300; SH-12, pointer); the registry file is A02's; (corrected at check: AU6 check F.1, A15; RESOLUTION 6 (AU6)) Draft wording: «the effect-telemetry registry entry (SH-12);» the db_reader join note (IS-367) cited as consistent with SH-24 |
| A15 | AU7, 11.5 | OIR A03-36, A03-37's A15 side (pointers) ‖ Readers of A11 state; the logger as the final destination of A11's escaping errors (LC-08) |

#### Owner topic A16

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A16, A17, A19, A20 | AU7, 11.5 | none ‖ No crossing relied on (section 2.6.5) |

#### Owner topic A17

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A16, A17, A19, A20 | AU7, 11.5 | none ‖ No crossing relied on (section 2.6.5) |

#### Owner topic A18

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A06, A07, A18 (signal processor guard and resume paths) | AU6, 10.5 | PQ-12, PQ-13 ‖ `is_tracking` as the guard calls it on the three entry paths (SH-36, SH-37, MATCH); the lock wait at SH-04 |
| A18 | AU7, 11.5 | none ‖ Its runners stop before STM at shutdown (section 2.6.3); nothing relied on |

#### Owner topic A19

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A19 scripts | AU3, 7.5 | none in the slice ‖ none (scripts/eod_cleanup.py is A12's by the index, L311, not A19's, whose subject is testing, L224-L228; its step 3 is in the A12 row) (corrected at check: AU3 check F.1, A19; AU3 check G point 9; RESOLUTION 6 (AU3)) Draft wording: «scripts/eod_cleanup.py step 3 (SB-15, cross-reference only)» |
| A19 (T2 script) | AU5, 9.5 | OIR T2 entry (A19's) ‖ What scripts/t2_cnc_gtt_realtest.py constructs and calls in A11 code (GT-28); its CANCELLED write at script L345 (GT-11, GT-27) |
| A16, A17, A19, A20 | AU7, 11.5 | none ‖ No crossing relied on (section 2.6.5) |

#### Owner topic A20

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| A16, A17, A19, A20 | AU7, 11.5 | none ‖ No crossing relied on (section 2.6.5) |

#### Other part of this AUDIT: AU1

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| AU1 | AU5, 9.5 | FH-08 non-DELIVERY branches; R-49 ‖ AU1 records FH-08's other branches and its side of R-49 (A09 PD-19); AU5's side is GT-46 |

#### Other part of this AUDIT: AU2

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| AU2 (this AUDIT) | AU1, 5.5 | P2 ‖ The exit retry manager, the emergency exit's own body and its limiter use during shutdown, LIM L557, the hard-kill calls at OP L3626, L3647 and L3702, the after-check caller at OP L3763 (FH-14), and `TgtOnlyResult` ; added: (1) FP-40: the TGT retry's guard reads orders rows (OP L432-434), so a timed-out but working target could be placed twice (a consequence only; P2's); the emergency exit's Bug E cancel reads orders rows (OP L3831-3858); (2) FP-36: the TGT retry checks `is_active("exit")` (orders/tgt_retry_manager.py L272-276); first protection does not; (3) FP-03: TGTRetryManager's own `enabled` flag (main.py L3153) (added at check: AU1 check F.5, AU2; RESOLUTION 2.1, 4) ‖ FP-02, FP-07, FP-08, FP-12, FP-37, FP-39 |
| AU2 | AU5, 9.5 | P2-M02; L1-084; R-49 ‖ P2-M02's side of the TGT-only retry (GT-08); AU2's sides of A09 PD-05 and PD-19 (AU5: GT-01, GT-02, GT-46) |
| AU2, AU3, AU4, AU5 (other A11 parts) | AU6, 10.5 | R-38, L1-010, L1-048, L1-025 ‖ AU2: the other `get_quote_raw` callers (R-38). AU3: L1-010's disposition. AU4: L1-048's exit-fill side; stop moves that SH-22's stop part depends on (with P3). AU5: L1-025's disposition; the GTT monitor as a `PositionClosed` publisher |

#### Other part of this AUDIT: AU3

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| AU3 (this AUDIT) | AU1, 5.5 | P3 ‖ The managers (breakeven, smart target) and the added-side records R-15, R-52 and R-53 ‖ FP-10, FP-35, FP-14 |
| AU3 | AU5, 9.5 | L1-025; L1-040 (disposition in AU3) ‖ AU3 records its part of A03 Q-09 (AU5: GT-22, GT-05); AU5's added side of A04 RD-12 is GT-49 |
| AU2, AU3, AU4, AU5 (other A11 parts) | AU6, 10.5 | R-38, L1-010, L1-048, L1-025 ‖ AU2: the other `get_quote_raw` callers (R-38). AU3: L1-010's disposition. AU4: L1-048's exit-fill side; stop moves that SH-22's stop part depends on (with P3). AU5: L1-025's disposition; the GTT monitor as a `PositionClosed` publisher |

#### Other part of this AUDIT: AU4

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| AU4 (this AUDIT) | AU1, 5.5 | P4 ‖ Exit fills and the consumer of the exit rows' literal protocol and absent intent ‖ FP-17, FP-38 |
| Other A11 parts (each disposition there; AU4 gives only its side) | AU4, 8.5 | as listed ‖ AU1: L1-092 (A10 AS-09). AU2: R-09 (A04 OA-16); L1-011 and L1-045 (also AU2). AU3: L1-059 (A05 CA-05), R-07 (A03 R-14), R-15 (A09 PD-04), R-43 (A05 CA-25), M2 A05 HA-03; the P3 managers' side of the unregistrations and the trail-count copy (XF-28, XF-49). AU5: L1-052 (A04 CG-06), L1-089 (A09 FL-09), R-41 (A04 CG-23); R-10 (also AU5). AU6: L1-048 (A04 MO-05); the shadow-tracker import of A01 M-31. AU7: L1-028 and R-16 (also AU7); Q7 consolidation (states and sources of truth, section 1.4); the restart route (XF-31); the P7-S132 dependencies (section 10); for AU7, P7-S101 row 9 and P7-S118 point 15 (L1-085 as P7-S101 answers it) as the cross-part side of XF-60 (added at check: AU4 check F, section 5, other A11 parts (if accepted); RESOLUTION 4, 12 item 2) ‖ XF-12, XF-13, XF-16, XF-23, XF-25, XF-28, XF-31, XF-37, XF-41, XF-43, XF-46, XF-49, XF-50, XF-52, XF-53, XF-54, XF-57 |
| AU4 | AU5, 9.5 | L1-052, L1-089, R-41; R-10 (disposition in AU4) ‖ AU4 records the exit-fill sides; AU5's GTT sides: GT-42, GT-14 (L1-052, R-41), GT-15, GT-16, GT-41 (L1-089), GT-09 (R-10) |
| AU2, AU3, AU4, AU5 (other A11 parts) | AU6, 10.5 | R-38, L1-010, L1-048, L1-025 ‖ AU2: the other `get_quote_raw` callers (R-38). AU3: L1-010's disposition. AU4: L1-048's exit-fill side; stop moves that SH-22's stop part depends on (with P3). AU5: L1-025's disposition; the GTT monitor as a `PositionClosed` publisher |

#### Other part of this AUDIT: AU5

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| AU5 (this AUDIT) | AU1, 5.5 | P5 ‖ The DELIVERY and GTT branch, and the added-side record R-49 ‖ FP-30, FP-15, FP-04 |
| AU2, AU3, AU4, AU5 (other A11 parts) | AU6, 10.5 | R-38, L1-010, L1-048, L1-025 ‖ AU2: the other `get_quote_raw` callers (R-38). AU3: L1-010's disposition. AU4: L1-048's exit-fill side; stop moves that SH-22's stop part depends on (with P3). AU5: L1-025's disposition; the GTT monitor as a `PositionClosed` publisher |

#### Other part of this AUDIT: AU6

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| AU6 | AU5, 9.5 | L1-025 ‖ AU6 records its part of A03 Q-09 (AU5: GT-22) |

#### Other part of this AUDIT: AU7

| Owner topic (row's first cell) | Part, place | The part's row |
|---|---|---|
| AU7 (this AUDIT) | AU1, 5.5 | P7 ‖ Q7 and restart consolidation ; added: LC-05 (FP-41's finding: a post-restart ENTRY fill is dropped with no record); FP-16's UNKNOWN stays for AU7 to consolidate (Q7) (added at check: AU1 check F.5, AU7; RESOLUTION 4) ‖ FP-16, FP-29 |
| AU7 (Round 3 part that consolidates the races across parts, P7) | AU3, 7.5 | none in the slice (the writer's brief section 2 item 7 and section 3: "AU7 consolidates") ‖ STM's concurrent modifies (SB-08); the managers' lack of coordination with other exit paths (SB-30); SBM's unlocked LTP cache (SB-43); precision and invalid values (SB-44); a lock held on a shared thread (SB-45) (added at check: AU3 check F.1, AU7 (if accepted); RESOLUTION 4) |
| AU7 (P7 consolidation) | AU5, 9.5 | P7-S129, P7-S130 (OPEN FOR RAMA) ‖ Races and interleavings on the GTT route are handed for consolidation (GT-06, GT-32, GT-23, GT-05 (a stale leg update against a recreate), GT-22 (status setters without a from-state predicate, runtime UNKNOWN) and GT-27 (L1-016, more than one ACTIVE row)) (corrected at check: AU5 check F.1, AU7; RESOLUTION 6 (AU5)) Draft wording: «(GT-06, GT-32, GT-23)»; the records that depend on the two open questions are listed in section 10 |
| AU7 (A11 consolidation) | AU6, 10.5 | none ‖ Races and threads (SH-03, SH-04, SH-10, SH-53); sources of truth (SH-19, SH-21 to SH-24, SH-50, SH-52); lost events at a stop (SH-26, SH-27) |

### 13.2 Records observations (not counted)

Per part: the draft's section 11, the check's rows on it (its section F) and the check's section I, quoted unchanged except for plain words for working references and the IS mapping (both by script, counted at the end of 13.2). No record of any topic and no STUDY statement is changed by them; they are for Claude and for the AUDIT commit (RESOLUTION section 10).

#### Part AU1

The draft's section 11 (draft line 1211 onward):

> ## 11. Records observations (not counted)
> STATUS: DONE
>
> No record is changed by these observations; they are for the assembler and Claude. EV-P1 =
> evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md (algocore_system at 5537631, read-only).
>
> | # | Record and place | Observation | Basis at 970aabf | Effect on AU1 |
> |---|---|---|---|---|
> | RO-01 | EV-P1 P1-S021 (EV-P1 L283-288, as corrected at check) and P1-S145 (EV-P1 L1723-1731) | Wrong at the baseline on one point: both say route (b) "sends" the PARTIAL FILL alert when a notifier is wired (P1-S145: the alert "says "SL placed" whenever the protective call returns"). With the wired notifier the call cannot bind: it passes `title`, `body` and `source_module` by keyword and no `severity` (OP L1906-1910), while `TelegramNotifier.send(self, severity, title, body, source_module, ...)` requires it (alerts/telegram_notifier.py L348-356; notifier built at main.py L2628 and passed at L3078). The TypeError is caught and logged at ERROR (OP L1911-1912), so the alert is never sent. A10 AL-04 part (i) already records this; the STUDY's statements, including the check's correction, do not reflect it. | OP L1898-1912; alerts/telegram_notifier.py L348-356; main.py L2628, L3078 | FP-13 records the A11 side; 2.1 A-031 (P1-S159 (m)) is dispositioned CONFIRMED and EXTENDED on this ground |
> | RO-02 | EV-P1 P1-S080 (EV-P1 L799-805) and P1-S159 (a) (EV-P1 L1948-1949) | Source omission: the statement lists the earlier intent texts that say "raise" (OPL3 LIM L32-35; LIM L295-298; OP L2850-2861) and FIX-190's ExitLegsResult docstring, but not the later-dated texts that name the earlier rule and replace it for the TGT leg: docs/locked_decisions.yaml L669-675 ("[SUPERSEDED 2026-07-22, doc-only] … it does NOT "raise"") and OP-LM3's module text OP L45-52 ("[REFINED 2026-07-22, doc-only.]"), nor the tests that pin the behaviour (tests/unit/test_order_placer.py L565-581; tests/integration/test_fix190_incident_replay.py L80-95). EV-P1 has no citation of docs/locked_decisions.yaml at all. What P1-S080 states is correct. | IS-024, IS-058, IS-053 | FP-20 is "MATCH with a recorded conflict" on these sources |
> | RO-03 | EV-P1 P1-S117 (EV-P1 L1264-1269) | Incomplete INTERPRETATION: it states that after a restart the handlers return for an entry with no ENTRY fill-map row, but does not cite why the fill event reaches the handlers at all: the monitor's rehydration (main.py L3952, before the fill-map rebuild at L3955) re-tracks every non-terminal orders row with no leg predicate (core/state_store.py L1057-1078; broker/order_monitor.py L386-440, A04's), ENTRY rows included. What P1-S117 states is correct. | main.py L3952, L3955; core/state_store.py L1057-1078; broker/order_monitor.py L386-440 | FP-16 cites the re-tracking; 2.1 A-034 (P1-S159 (p)) is dispositioned CONFIRMED and EXTENDED |
> | RO-04 | Existing legacy technical record 02_REPOSITORY_AND_FILE_MAP.md (algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/), L1896, the order_placer entry | Incomplete: it lists OP line 1906 among "Telegram sends via notifier.send" without noting that this call omits the required `severity` argument and so never sends (RO-01). Descriptive record; no intent source taken from it. | OP L1906-1912; alerts/telegram_notifier.py L348-356 | none (scope note SN-01 on these records) |
>
> Statements without a source: none found in the 168 statements read beyond RO-02's omission; every other statement
> used by an AU1 record carried a file:line that was re-proved at 970aabf (corrections made at the STUDY's check were
> taken as corrected).

The check's section F (F.11) on draft section 11:

> ### F.11 Draft section 11 (records observations)
>
> | Item | Verdict | Note |
> |---|---|---|
> | RO-01 | CONFIRMED | EV-P1 P1-S021 is at L283-288 and P1-S145 at L1723-1731 (both say "sends"). OP L1906-1910 omit `severity`; telegram_notifier.py L348-356 has no default for it. The notifier is built at main.py L2628-2642 and passed at L3078. The TypeError is caught at OP L1911-1912. A10 AL-04 part (i) is as cited. |
> | RO-02 | CORRECTED | The omission stands: `grep -c locked_decisions` over EV-P1 = 0, and the tests are not cited. The characterisation is wrong: docs/locked_decisions.yaml L669-675 and OP L45-52 do not "name the earlier rule" (OPL3, LIM L295-298); they name OP-LM3. The replacement of OPL3 and L295-298 rests on LIM L80-86 (FIX-190, "no longer raises ... raising used to") and on subject identity (G-3; FP-20 basis corrected). |
> | RO-03 | CONFIRMED | EV-P1 P1-S117 is at L1264-1269. The re-tracking is at main.py L3952 before L3955, through core/state_store.py L1041-1078 (no leg predicate). The finding is extended in proposed FP-41. |
> | RO-04 | CONFIRMED | 02_REPOSITORY_AND_FILE_MAP.md L1896 lists OP 1906 among "Telegram sends via notifier.send (750, 1174, 1756, 1906, ...)". |
> | "Statements without a source: none found" | CONFIRMED with an addition | No EV-P1 statement covers the exit-leg timeout (proposed FP-40; grep of EV-P1 for timeout statements on P1's exit legs found none). That is a coverage gap, not a statement without a source. P1-S147's fact (no kill-state read) is right, and its classification consequence is FP-36 (section I). |

The check's section I:

> ## Section I — Records observations (not counted; nothing changed)
> STATUS: DONE (13-Dec-2026 21:48 IST)
>
> These observations change no record of this or any other topic. They are for the assembler and Claude. EV-P1 is evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md (algocore_system at 5537631).
>
> | # | Record and place | Observation | Basis at 970aabf | Effect |
> |---|---|---|---|---|
> | CI-01 | EV-P1 P1-S147 (L1787-1800) | Right as fact: no kill-state read in the handlers, the protective methods or the adapter's `place_order`. Its INTERPRETATION "P1's code places the same protection as otherwise" is also right. Source omission: the statement cites the comments at OP L1863 and L2129-2135 only for attributing the kill to `commit_to_used`. It omits the same comment's "nothing new can be placed" (L2133-2134), the kill switch's own texts (capital/kill_switch.py L6, L512-516, L694-698), and the contrast with OP's entry gate (L1050, L1335) and the TGT retry (tgt_retry_manager.py L272-276), all of which consult the kill. | OP L2129-2135, L1050, L1335; capital/kill_switch.py L6, L512-516, L694-698 | The classification consequence is FP-36 (RESULT CHANGES TO ISSUE) |
> | CI-02 | EV-P1 (whole file) | Coverage gap: no statement covers a BrokerTimeoutError at a protective leg. grep for "timeout" in EV-P1 finds only entry-side and monitor lines (L73, L150, L223, L234). The adapter translates network errors and timeouts to a BrokerError subclass (broker/zerodha_adapter.py L307-311, L325-327), which LIM catches as a target "rejection" (L475) or re-raises from the SL call (L408). | broker/zerodha_adapter.py L307-311, L325-327, L638-661; LIM L392-408, L475-490 | Proposed FP-40 |
> | CI-03 | EV-P1 P1-S004 (L124 onward), P1-S117 (L1264-1269) | Right as fact: a missing fill-map row returns without a log, and post-restart ENTRY rows are not rebuilt. Neither statement records that the returning branch's comment ("Not our trade (could be from another component or already handled)", OP L1779) does not describe a post-restart fill of OP's own ENTRY row. | OP L1775-1780, L1813-1815, L1945-1946; main.py L3952, L3955 | Proposed FP-41; FP-16's UNKNOWN stands |
> | CI-04 | Draft section 2.2, part-level row (2) | The draft describes route (a) as popping at its guard. EV-P1 P1-S018 (L260-266) states it correctly: `get()` at L1775-1776 and an untested pop at L2099-2100. The draft, not the STUDY, is wrong here (section B, CORRECTED). | OP L1775-1780, L2098-2100 | FP-22 corrected |
> | CI-05 | Draft A-019, FP-20, RO-02 | The 2026-07-22 notes (docs/locked_decisions.yaml L669-675; OP L48-52) are characterised as naming OPL3 and the place_exits docstring. They name OP-LM3. | docs/locked_decisions.yaml L669, L676; OP L51 | FP-20's basis corrected (G-3); the result stands |
> | CI-06 | Legacy technical record 02_REPOSITORY_AND_FILE_MAP.md L1659 (algocore_system 00_EXISTING_LEGACY_TECHNICAL_RECORDS/) | Descriptive and incomplete for P1. It describes the kill switch as "the last-mile gate before any order" whose importers, orders.order_placer among them, call `is_active(intent)` "to block entries/exits". OP calls `is_active("entry")` only (L1050, L1335) and never `is_active("exit")` before the first protection. | OP L1050, L1335 | None (descriptive record; no intent source taken); consistent with FP-36 |
> | CI-07 | Legacy document docs/audit/trailing_stop_never_fired_2026-07-24.md L55 | Uses an older OP numbering (949-950 for today's L960-961). HISTORICAL; the draft (FP-18, IS-046) already notes it. | OP L960-961 | None |
> | CI-08 | Legacy forensics document L140 (IS-028) | "a repair exists (emergency flatten before every kill)" is a second legacy text for the claim FP-07 finds true for 1 of P1's 10 kill calls. It has the same wrong premise as the helper's docstring (OP L3788-3793). | OP L2579 to L3305 (G-7) | FP-07: a further HISTORICAL source for the docstring part; no result change |
> | CI-09 | Legacy module text OP L106-111 (BL-19 example) | The legacy itself marks a BL-era example as superseded because it "predates OP-NS1 (two-phase, 2026-04-24)". The same reasoning would apply to OP-BL8e's entry-only rationale, which carries no such note. | OP L54, L77-81, L106-111, L115-116 | G-9, SN-02 (open point for Claude) |

#### Part AU2

The draft's section 11 (draft line 1570 onward):

> ## 11. Records observations (not counted)
> STATUS: DONE
>
> | # | Source | Observation at 970aabf | Effect |
> |---|---|---|---|
> | 1 | config/expected_managers.yaml L193 (IS-115; HISTORICAL census text) | "ctor: main.py:2722" is stale: TGTRetryManager is constructed at main.py L3144 | none on any record |
> | 2 | config/expected_managers.yaml L195 (IS-115) | "effect_point: orders/tgt_retry_manager.py:306" is stale: the effect counter is incremented at TRM L312 (the call at L313); L306 is the _is_due test | none on any record |
> | 3 | AU2 allocation, A-060 lead "OP L2698-2700" | Guard 2 starts with its comment at OP L2697; the code read is L2697-2700 | line note only |
> | 4 | EV-P2 statements relied on | every statement used as a lead was re-proved at 970aabf; none was found wrong or stale in a way that changes a record (the check's corrections already in EV-P2 were read with each statement) | none |
> | 5 | EV-P2's index of points (P2-S208) | it does not list two subjects that its own statements state as FACT: the "(DEBUG only)" comment over an INFO log (P2-S031, RQ-30) and the shared triggered_by literal (P2-S120, RQ-31) | recorded as AU2 records; see section 12, point 4 |

The check's section F (F.7) on draft section 11:

> ### F.7 Section 11 (records observations; 5 rows)
> | # | Verdict | Note |
> |---|---|---|
> | 1 | CONFIRMED | config/expected_managers.yaml L193 "main.py:2722"; TGTRetryManager is constructed at main.py L3144. |
> | 2 | CONFIRMED | L195 "tgt_retry_manager.py:306"; TRM L306 is the `_is_due` test, L312 the counter, L313 the call. |
> | 3 | CONFIRMED | Guard 2's comment is OP L2697; code L2698-2700. |
> | 4 | CONFIRMED | No EV-P2 statement was found wrong in this check either (section I). |
> | 5 | CONFIRMED | P2-S208 (EV-P2 L1800 onward) does not index P2-S031's or P2-S120's subject. |
> | missing 6 | CORRECTED | Add: the same census file's emergency row, config/expected_managers.yaml L310-316 (IS-438), has stale line references too ("main.py:2639", actual OrderPlacer construction main.py L3061; effect point "order_placer.py:3849", actual method start OP L3860, counter L3873); and the SLICE2.5-P1 comment over `delivery_enabled` (SYS L151-155, IS-436) is stale against the committed value `true`. No effect on any record. |

The check's section I:

> ## Section I — Records observations (not counted; nothing changed)
> STATUS: DONE (7 observations; no STUDY statement or approved record found wrong)
>
> | # | Source | Observation at 970aabf / 5537631 | Effect |
> |---|---|---|---|
> | I-1 | EV-P2 statements used as leads in this check (P2-S031, P2-S080 to P2-S082, P2-S085 to P2-S087, P2-S119, P2-S120, P2-S154, P2-S185, P2-S206 to P2-S208, P2-M01, P2-M02, P2-M04, P2-M05) | None found wrong. P2-S154 (EV-P2 L1177-1184: the emergency exit's persist, fill-map and track step in one try, ERROR "order_placer.emergency_market_exit_track_failed", True returned) is right and is the lead of proposed RQ-50; P2-S080 to P2-S082 (EV-P2 L571-586) are right and lead proposed RQ-51; P2-S081's "the only caller of _add_to_exit_retry is OP L2912" is right and supports the latent basis added in section A. | none |
> | I-2 | EV-P2 P2-S208 (index of points) | Does not index the subjects of P2-S031 and P2-S120 (as the writer's section 11, row 5, says), nor the failure branch of P2-S154 or the numeric half of P2-S080; the index is a lead list, not a record. | none |
> | I-3 | EV-HO (A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md) entries for AU2's 16 inherited and 7 added-side items | Fields as the draft quotes them (section E); nothing wrong found. | none |
> | I-4 | config/expected_managers.yaml L310-316 (legacy census row, HISTORICAL) | "ctor: main.py:2639" and "effect_point: orders/order_placer.py:3849" are stale at 970aabf (OrderPlacer at main.py L3061; `_emergency_market_exit` at OP L3860, its counter at L3873), like L193 and L195 of the same file (the writer's section 11). | none on any record |
> | I-5 | config/system_config.yaml L151-155 (legacy comment and value) | The SLICE2.5-P1 comment says the CNC/delivery lock is "(default false)" and "Stays false until the Slice 2.5 lifecycle + the market-hours real-API proof (T2) pass", while the committed value is `delivery_enabled: true` (L155): a stale text in the committed file (IS-436). | none (bears only on the wording of RQ-16 and RQ-25) |
> | I-6 | STUDY P7-S132 SQ2 (STUDY L975) | SQ2 is worded for "a first placement" routed to the emergency exit and the hard kill by a rate-limit abort; the exit retry's re-placement (RQ-29) reaches the same ending with the same TGT-leg outcome (P7-M01). Not an error in the STUDY; the dependency of RQ-29 rests on the route's ending (section G, point 7). | none |
> | I-7 | A04 OA-04 (A04 AUDIT L2115-2127) and A10 AS-13 (AFR L1876), approved records | Consistent with each other and with the code at 970aabf (ZA L313-318; OP L3345-3348); this check relies on them unchanged for the latent bases and proposed RQ-51. | none |

#### Part AU3

The draft's section 11 (draft line 1633 onward):

> ## 11. Records observations (not counted)
> STATUS: DONE (14-Dec-2026 13:38 IST)
>
> No record of any topic is changed by these notes.
>
> STUDY statements (EV-P3, 123 read):
> 1. No statement was found without a source or wrong at 970aabf; every code fact used was re-proved with its own
>    file:line in the records.
> 2. Reading note, P3-S113 (EV-P3 L1352-L1368): the statement as corrected at check says OP4 (OP L21) is "right about
>    the function and the outer call, and only omits that OM makes the call"; the superseded "Draft wording" quoted
>    under the check says OP4 "does not describe where the id is assigned". The AUDIT follows the corrected text
>    (SB-21: OP4 not recorded as wrong; only the unused import is).
>
> Existing technical records (algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/):
> 3. 02_REPOSITORY_AND_FILE_MAP.md L2028 lists as unknown "Whether SmartTgtManager is constructed at all in production
>    and with which flags". At 970aabf the construction is unconditional and the flags are fixed in code (main.py
>    L2973-L2988, `enabled=True`, `async_modify=True`; SB-01, SB-42); only the production half stays UNKNOWN (SB-33).
> 4. 02_REPOSITORY_AND_FILE_MAP.md L3515 ("`orders` | 2 | 714 | not import-reachable from an entry point") agrees with
>    the two dormant files' sizes at 970aabf (BEM 419 lines, SBM 295 lines; SB-41).
>
> Legacy documents with line references or counts stale at 970aabf (legacy text, not records; noted because records
> quote them):
> 5. config/expected_managers.yaml L186 `ctor: "main.py:2551"` and L188 `effect_point: "orders/smart_tgt_manager.py:588
>    adapter.modify_order("`: at 970aabf the constructor is at main.py L2973 and the call at STM L596. The file states
>    it is frozen against another commit (L4), so this is drift from that baseline, not an error at it.
> 6. orders/order_protocol_co.py L111-L112 "CO is declared by 12/15 YAMLs": at 970aabf 13 of 16 strategy files declare
>    CO_PLUS_TGT (IS-037, IS-038).
> 7. docs/audit/integrity_audit_2026.md L1267 "`main.py:2557`" and L1268 "(:2193-2197)", and docs/audit/
>    audit_05jul2026.md L669 "order_placer.py:2036-2040": at 970aabf the literal is main.py L2979 and the gate OP
>    L2204-L2208 (SB-01, SB-02). Older baselines; the documents are cited for their statements, not their line numbers.
>
> Other topics' records (as quoted in EV-HO):
> 8. None found wrong at A11's side. The eight MATCH-table records of the slice (R-24, R-30, R-40, R-42, R-43, R-44,
>    R-52, R-53) are consistent with the code at 970aabf as far as A11's side reaches (section 2.3; SB-34 to SB-43).

The check's section F (F.7) on draft section 11:

> ### F.7 Draft section 11 (records observations)
> | Item | Verdict | Note |
> |---|---|---|
> | 1 | CONFIRMED | No EV-P3 statement found wrong by the checker either; 16 statements are cited by no record (B.6), which is not an error in them. |
> | 2 | CONFIRMED | EV-P3 L1352-L1368 read: the corrected text and the superseded "Draft wording" are as the draft describes. |
> | 3 | CONFIRMED | main.py L2973 constructor, `enabled=True` (L2979), `async_modify=True` (L2982). |
> | 4 | CONFIRMED | |
> | 5 | CONFIRMED | EM L186, L188 drift; the same holds for the reason text's "order_placer.py:949" (D.3). |
> | 6 | CONFIRMED | |
> | 7 | CONFIRMED | |
> | 8 | CONFIRMED | |

The check's section I:

> ## Section I — Records observations (not counted; nothing changed)
> STATUS: DONE (14-Dec-2026 16:33 IST); 9 observations
>
> No record of any topic and no STUDY statement is changed by these notes.
>
> STUDY statements (EV-P3):
> 1. None found wrong. Incomplete, not wrong: P3-S035 treats NaN only; an infinite price also passes L500-L516 and raises
>    OverflowError at L518 and sticks (proposed SB-44). P3-S102 cites data/live_feed.py L602-L618; at 970aabf the loop
>    is L602, the comment L603-L604 and the handler L605-L618 (the citation's range holds).
> 2. The 16 statements cited by no draft record or range (B.6) are correct as statements; four of their subjects become
>    the proposed records SB-44 to SB-46 and the corrections of SB-06, SB-24, SB-36.
>
> Other topics' records (as quoted in EV-HO):
> 3. A05 XC-06 (L1-068) gives "A15 (the registry)" and A05 CA-14 (R-13) "A15 (the registry's references)". By the index,
>    the registry's consumer is A15's (L183) and the registry file A02's by path (L66) (open point 9). Their owner texts
>    are A05's records and are not changed; noted for Claude's consistency check only.
>
> Legacy documents (HISTORICAL texts, not records; noted because the draft or this check quote them):
> 4. docs/SYSTEM_MAP.md L83 and docs/audit/tick_candle_dormancy_25jul2026.md L191-L192 say that BEM's
>    `_get_sl_broker_order_id` "selects a `broker_order_id` column that does not exist"; at 970aabf it selects `order_id`
>    (BEM L406-L412) and its comment records the change (BEM L394-L403, IS-161). Stale at this baseline.
> 5. config/expected_managers.yaml: besides L186 and L188 (draft section 11 item 5), the reason text at L190 cites
>    "order_placer.py:949" (OP L961 at 970aabf), and L22-L23 "Consumer: core/effect_telemetry (Phase B — NOT YET
>    BUILT ...)" is stale: core/effect_telemetry.py exists and STM imports it (STM L58), and PATHS.md L177 records it
>    "`<BUILT>` 01-Aug `132e571`" (IS-455).
> 6. core/schema.sql L304-L311 describe trail updates as new SL orders that supersede old ones (cancel-replace); STM
>    modifies the CO trigger in place and writes no orders row (ST1; IS-442, IS-454). Stale at this baseline.
> 7. docs/SYSTEM_MAP.md L83 cites `live_feed.py:182` for the MODE_LTP hard-code and "`main.py:2547`" for the
>    dispatcher; at 970aabf they are data/live_feed.py L191 and main.py L2971 (older tree; cited for statements only).
> 8. docs/SYSTEM_MAP.md L82 "Nothing subscribes; nothing ever has" (`live_feed.subscribe()` "never called in any boot
>    path") is right for boot paths; the exit-retry caller (OP L3404) exists and is named by data/live_feed.py
>    L178-L179 and docs/MASTER_PENDING_01-Aug-2026.md L1874 ("dormancy is UN-ENFORCED"). Not wrong, but partial.
>
> Draft (form only):
> 9. SB-11 gives FH-38's range as CO L122-L135, draft 2.5 and the slice cell as CO L123-L133; harmonise SB-11 to
>    L123-L133 (B.5).

#### Part AU4

The draft's section 11 (draft line 1814 onward):

> ## 11. Records observations (not counted)
> STATUS: DONE (no statement wrong; 5 precision notes; no error found in another topic's record)
>
> STUDY statements: P4-S001 to P4-S193 and P4-M01 to P4-M03 (196) were read in full. Each lead was re-proved at 970aabf in
> the record that cites it. No statement was found without a source, mis-sourced, or wrong at the baseline.
>
> Precision notes (no record changed):
> 1. EV-HO (evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md) shortens some quoted owner and treatment texts with "…": the
>    rows for L1-011, L1-072, L1-079, L1-080, L1-081, L1-086, L1-089, L1-092, L2-07 and the M1 owner texts. Section 2.3
>    quotes them unchanged, "…" included. The full texts are in the original topics' records and are not reproduced
>    here.
> 2. P4-S069 (INTERPRETATION) was re-checked at SEM L650-656 and ZA L1395-1406 and holds as written. For a NaN tick, SEM
>    falls back to DEFAULT_TICK (L654: `t if t and t > 0`), while ZA's test `tick is None or tick <= 0` (L1397) is False
>    for NaN. So the two ticks differ only there, as the statement says, and the adapter's result stays A04's and A09's.
> 3. P4-S145, in BC-02's applied text, was re-checked at SEM L386-405 and holds. A raised cancel skips the CANCELLED write
>    (L389-395). The write has no status predicate and does not read the returned result (L396-402). Its own failure is
>    passed over (L403-404).
> 4. P4-S191 and P4-S193 (F-17 allocation notes) and P7-S126 to P7-S128 were checked against the code at 970aabf and
>    carried unchanged. There is no new evidence and no clear contradiction. XF-09 audits SEM's hand-off (A11's side)
>    and leaves the end of a structure exit to A12, as P4-S191's note does. XF-21 records the EXPIRED mapping and leaves
>    the leg's end to A04 and A12, as P4-S193's note does.
> 5. The stale references in config/expected_managers.yaml L346 ("yaml:532; ctor guard main.py:3296; import
>    main.py:3292") are in a legacy text and are recorded in XF-02. This is
>    not an error in a project record.
>
> Errors in existing technical records or other topics' records: none found. Every other topic's record cited in
> sections 2.3 and 5 matched the code at 970aabf for the A11 side examined, and none is changed.

The check's section F (lines naming section 11) on draft section 11:

(the check's section F has no separate entry on draft section 11)

The check's section I:

> ## Section I — Records observations (not counted; nothing changed)
> STATUS: DONE (4 observations, I-1 to I-4; not counted in any total; no project file, STUDY, evidence file or register
> changed by this checker)
>
> I-1. P4-S077's last clause and AP-44 misread OP L491-492. The A11 evidence file
>    A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md (algocore_system at 5537631) says at L659-661 that
>    `_FillEntry`'s "exit-leg `order_protocol` and `direction` fields are described as "populated for symmetry but not
>    consulted" (OP L491-492), though `_handle_exit_fill` reads both". AP-44 at L1879-1880 says the same. Both P4 CHECK A
>    notes accept it: L662 says CONFIRMED and L1882 says "read as stated". At the legacy clone (970aabf), OP L484-486
>    name `order_protocol` / `direction` as cached "so entry-fill handling can branch". L487-492 then say that for
>    LIMIT_TRIPLE the ENTRY leg also caches `side`, `sl_price`, `tgt_price`, `intent`, and that "On exit legs these fields
>    are populated for symmetry but not consulted". So "these fields" means those four fields. The handler does not read
>    any of the four. The false part is "populated for symmetry": no exit-leg construction populates them (section A,
>    XF-36).
>    Label: FACT about the texts and about the code.
>    Effect on the draft:
>    - XF-36's basis is CORRECTED (section A).
>    - A-137's disposition is CORRECTED (section B).
>    - Section 2.6's G cell and section 11's "No statement was found ... wrong at the baseline" should name P4-S077's
>      last clause (section B, the G statements line; section F, the section 11 row).
>    Whether the STUDY or its evidence file needs a records note is Claude's to decide (section H, scope note 10).
> I-2. IS-218 (KS L1600-1603, L1642-1648): the quoted words are at KS L1642-1646. Already recorded as section D,
>    correction 3; repeated here only as a records pointer. No result changes.
> I-3. IS-222 (OP L432-437) quotes the comment "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES." The two sets
>    differ at the baseline:
>    - OP L435-437 holds "COMPLETE", "CANCELLED", "FAILED", "EXPIRED", "REJECTED".
>    - ORC L107-110, under the comment "Terminal order statuses — never overwritten by a cancel/sweep (FIX-186).", holds
>      "COMPLETE", "CANCELLED", "FAILED", "EXPIRED", without "REJECTED".
>    So the comment's "Mirrors" is not literal. Label: HISTORICAL for the comment; FACT for the set contents. The draft
>    cites IS-222 for XF-12 and XF-29 and does not mention the difference.
>    No result changes:
>    - OP uses its set only at L2699 and L4261 (XF-57, MATCH). Both test the status of stored `orders` rows:
>      L2698 reads them through SS L1731 `get_orders_for_trade` and L4249 through OM L763-769 (`SELECT * FROM orders`).
>      And "REJECTED" is not an allowed stored orders status (core/schema.sql L343-346,
>      the CHECK list; the draft's XF-21 trace). So the result is the same whichever set is used. A Kite REJECTED also
>      reaches OP as "FAILED" (MON L782-783).
>    - ORC's set is A10 / A12 text (reconciliation). It is noted only; no record is proposed.
> I-4. SEM `_flatten_one`'s docstring (L413-418) ends "Best-effort — never raises.". The raise after the mark and the
>    cancels (SEM L436-438; L644 outside the try) contradicts that sentence. It is already the intent side of proposed
>    XF-60 (section C) and of the E-055 correction (section B), and is repeated here only as a pointer.

#### Part AU5

The draft's section 11 (draft line 1657 onward):

> ## 11 Records observations (not counted)
> STATUS: DONE (14-Dec-2026 IST)
>
> No record of the STUDY, of another topic or of this audit's inputs is changed; these are observations only.
>
> 1. EV-P5 header line 6 gives FH-08's DELIVERY branch as "FEE L150-175". At 970aabf the branch's test is FEE L151 and
>    its `ExitLegsResult` closes at FEE L177 (the comment is L146-150). The statements themselves (P5-S032 to P5-S034)
>    cite the correct lines; the header range is off by one to two lines. Used here: FEE L146-177 (GT-37).
> 2. STUDY section 7's opening line (STUDY L448) names the placer file `orders/cnc_gtt_placer.py`; the file at 970aabf is
>    `orders/cnc_gtt.py` (the effect-telemetry handle is named "cnc_gtt_placer", CG L73). EV-P5 and the slice use the
>    correct file. Mis-sourced name; no effect on the statements.
> 3. CGM L472 (comment inside `_gather`) says "`held == 0` (:489) is the SOLE door to _finalize_gtt_exit"; at 970aabf
>    the `held == 0` tests are at CGM L505 (triggered and flat) and CGM L519 (flat), and both lead to
>    `_finalize_gtt_exit`. An intent text with a stale internal line citation; the reasoning it states (the same-day sale clamped to zero, CGM L482) holds; GT-10
>    records the held figure itself.
> 4. P5 CHECK A's correction of AP-01 and AP-30 (CG L9-12 is the "Phase 1 scope" text, not a gate) is carried into
>    GT-33 and IS-265 as corrected; no further correction found.
> 5. P7-S129's statement that KNOWN DEFECT conditions (a) and (c) fail for the CO path agrees with GT-03's own
>    consideration ((a) fails; (c) fails at the committed wiring). Consistent; noted only because GT-03 depends on
>    P7-S129.
> 6. Legacy texts whose internal line references predate 970aabf (HISTORICAL; not technical records of this project):
>    config/expected_managers.yaml L321 and docs/audit/effect_verification_contract_01aug2026.md L177 cite
>    "orders/cnc_gtt.py:94 place_for_fill" (the method starts at CG L98); docs/audit/full_system_audit_04july2026.md
>    L61 cites CGM lines of an earlier version (IS-316); docs/audit/reconciliation_redesign_design_30jul2026.txt
>    L113-116 cites main.py and ORC lines of an earlier version (IS-323). Used only for their words.
> 7. Statements without a source or wrong at the baseline in EV-P5 (128 statements read): none found beyond item 1;
>    every statement this audit relied on was re-proved from the code at the lines cited in the records.

The check's section F (F.7) on draft section 11:

> ### F.7 Draft section 11 (records observations; 7 items)
> | Item | Verdict | Note |
> |---|---|---|
> | 1 EV-P5 header "FEE L150-175" | CONFIRMED | Comment FEE L146-150, test L151, `ExitLegsResult` closes L177. The A10 AUDIT repeats the same range (Section I item 2). |
> | 2 STUDY L448 `orders/cnc_gtt_placer.py` | CONFIRMED | The file is orders/cnc_gtt.py (CG L2); the telemetry handle "cnc_gtt_placer" is at CG L73. |
> | 3 CGM L472 ":489" | CONFIRMED | `held == 0` tests at CGM L505 and L519. |
> | 4 P5 CHECK A's correction of AP-01 and AP-30 | CONFIRMED | CG L9-12 is the scope text (Section A GT-33). |
> | 5 P7-S129's KNOWN DEFECT statement | CONFIRMED | Agrees with GT-03 ((a) and (c) fail). |
> | 6 legacy texts with older line references | CONFIRMED | config/expected_managers.yaml L321 and docs/audit/effect_verification_contract_01aug2026.md L177 cite "orders/cnc_gtt.py:94" (`place_for_fill` starts at CG L98); IS-316, IS-323 as stated. Further such texts found by this checker: Section I item 3. |
> | 7 no further EV-P5 statement wrong | CONFIRMED | No further statement relied on is wrong at the baseline (Section G point 13). |

The check's section I:

> ## Section I — Records observations (not counted; nothing changed)
> STATUS: DONE (6 observations; no STUDY statement, other topic's record or existing technical record is changed)
>
> The draft's own observations (its section 11, items 1 to 7) are checked in Section F.7 and Section G point 13. The
> items below are this checker's further observations. Each is an observation only.
>
> 1. The five existing legacy technical records (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/)
>    state their evidence basis as a different commit with an uncommitted change set, evidence date 18-Sep-2026
>    (01_SYSTEM_OVERVIEW.md L3-4; 02_REPOSITORY_AND_FILE_MAP.md L3-4; 03_STARTUP_RUNTIME_AND_SCHEDULER.md L3-6), not
>    970aabf. Their line numbers therefore differ from the baseline: 03 L109 cites main.py `:3008` to `:3154` for the
>    construction sequence (at 970aabf: placer main.py L3027-3036, hydration L3039, order placer L3061, GTT monitor L3109-3121); 02 L1775
>    places the placer's three constructor kwargs at "lines 61-63" (at 970aabf: CG L62-64; L61 is `*,`). Their facts
>    agree with 970aabf where checked (`delivery_enabled` "stored at line 76 and never referenced again", CG L76; the
>    construction order). 02 L1794 leaves open whether `get_gtt_state_by_id` tolerates the raw id; SS L2384-2392 (int key
>    with a fallback) answers it at 970aabf. Not errors against their own basis; usable as HISTORICAL leads only.
> 2. The approved A10 AUDIT (A10_AUDIT_2026-12-09.md L491 and L1983, pointer rows for A03 Q-06) repeats EV-P5's header
>    range "FEE L150-L175 DELIVERY branch"; at 970aabf the comment is FEE L146-150, the test L151 and the
>    `ExitLegsResult` closes at L177 (as the draft's section 11 item 1 states for EV-P5). A10's record is not changed.
> 3. Legacy texts (HISTORICAL; not technical records of this project) with internal line references or code quotations
>    that predate 970aabf, beyond those the draft names: docs/audit/integrity_audit_2026.md L1304 places the monitor's
>    deletes at ":344 heal / :497 / :632 wrong-qty" (at 970aabf: CGM L356, L525, L660);
>    docs/design/f6_delivery_exit_predicate_design_06aug2026.md L51 quotes `held[sym] = held.get(sym, 0) + abs(int(qty))`
>    at ":464" (at 970aabf the positions sum is `max(0, ...)`, CGM L466-482, comment dated 27-Aug-2026); CGM L27
>    ("It is TRUE (:102)"), main.py L3106 ("it is TRUE (:102)") and main.py L2916 ("force_intraday_only is FALSE (:89)") cite configuration
>    lines; at 970aabf `delivery_enabled` is SYS L155 and `force_intraday_only` SYS L142. Used only for their words.
> 4. The A02 AUDIT table row for K-42 (A02_AUDIT_2026-11-08.md L2309) reads, in its result column, "NO MATCH PART:
>    K-05"; the ledger copy (evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md, R-19) and the manifest's M1 line carry R-19
>    as "MATCH (AUDIT table; not in AFR)", and the draft's 2.3 quotes the ledger exactly (its stated method). The rows
>    K-40 and K-41 (L2307-2308) read the same. The A11-side result (GT-33) is unaffected; whether R-19's line should
>    name K-05 is for Claude (Section H scope note H-4). No record is changed.
> 5. STUDY section 19.1's P7-S129 and P7-S130 facts are right at 970aabf: OP L2951, L3652 (the `is_gtt` tests), OP
>    L3128 onward (`_place_co_tgt_exit`), OP L650 (`_pending_exit_retry`), CGM L159-253 (prepass), CGM L339-346 (sweep's
>    unknown-GTT branch), ORC L755-756 (`_check_cnc_overnight_positions` reads broker positions). No STUDY statement
>    that this check relied on is wrong at the baseline beyond the draft's section 11 items.
> 6. The legacy wave-7 triage (docs/audit/wave7_triage_21jul2026.md L82, IS-470) lists "M-O7 _finalize_gtt_exit
>    skips release on missing entry" as NEEDS INVESTIGATION with the question "confirm whether the skip now ALERTS"; at
>    970aabf the skip (CGM L567 false) is followed by the same WARNING alert that ends "Capital released." (CGM
>    L610-612), as GT-16 records. Noted because the legacy question is answered by the baseline code (HISTORICAL source;
>    no record changed).

#### Part AU6

The draft's section 11 (draft line 814 onward):

> ## 11. Records observations (not counted)
>
> STUDY statements:
> - No P6 statement was found without a source or wrong at the baseline beyond the corrections the STUDY's own check already made and records: P6-S004 (the check's note that `_store` and `_bus` are stored at ST L134-135, before L138), P6-S048, P6-S051, P6-S053, P6-S087 and P6-S102 ("as corrected" in the records that rely on them), and the answer corrections of L1-019 and L1-025 (evidence file section 11). Each was re-proved at 970aabf where a record relies on it.
> - The line references the STUDY gives for broker/zerodha_adapter.py (L1818, L1821-1825, L2053-2056) were confirmed at the baseline (SH-17); AP-18's subject line in the slice gives "L1818, L2053-2056", consistent with them.
>
> Existing technical records and legacy texts (HISTORICAL; nothing changed):
> - docs/audit/tick_candle_dormancy_25jul2026.md L135-143 gives tracker line references from an earlier code version: ":343-351" (inning 1 from the trade record; baseline L347-355), ":259" (the tick path's hit test; baseline L263), ":445" (the EOD close price; baseline L448), ":398" and ":598" (the cascade tests; baseline L402 and L605).
> - core/schema.sql L1057 (`order_execution_log.leg`, "ENTRY / SL / TGT") does not list "EOD" or "UNKNOWN", which the recorder writes (SH-19); it is an A11-side instance of the kind of difference A03 H-10 groups.
> - Spec L44 (SH1) lists "OPEN" as an exit reason while spec L103 (SH4) creates a new inning with `exit_reason=None`: an inconsistency inside the legacy spec (SH-02).
> - orders/shadow_tracker.py L321-323 (H-8) says the old key "never ran" the recalculation, implying the fix makes it run; on the committed wiring it still never runs (SH-11).
> - config/system_config.yaml L503 "RE-ENABLE ONLY once ticks actually flow; nothing else is required." is contradicted by the static code: no owner subscribes the innings' symbols (SH-06).
> - config/expected_managers.yaml L205-211: line numbers and key name stale (SH-12).
> - tests/unit/test_shadow_tracker.py L1010 (docstring) states that the alert contains the entry price, which `_send_alert` omits (SH-15).
> - tests/unit/test_slippage_recorder.py L174-177 and L192-193 carry production-like counts in comments; HISTORICAL, not used as evidence.
> - ops_dashboard/backend/readers/db_reader.py L3039-3044 (A15's file): its statement that the execution log's `order_id` is the internal id and `orders.order_id` the broker id is consistent with the baseline (SH-24); no error found.
>
> STATUS: DONE

The check's section F (F.7) on draft section 11:

> ### F.7 Draft section 11 (records observations)
>
> | Item | Verdict | Note |
> |---|---|---|
> | "No P6 statement was found without a source or wrong at the baseline beyond the corrections the STUDY's own check already made" | CORRECTED | Two more: P6-S120 (evidence file L1198) and P6-S140 (L1678) call capital/fund_manager.py's lock A13's (the file is A09's, inventory L112); P6-S123 (3) lists ST L245 and L248-249 as reachable raise points, which ticks from the committed feed cannot reach (data/live_feed.py L293-300, L576-586). Section I. |
> | broker/zerodha_adapter.py references | CONFIRMED | L1818, L1821-1825, L2052-2056. |
> | tick_candle_dormancy L135-143 line references | CONFIRMED | The document's ":343-351", ":259", ":445", ":398", ":598" map to baseline L347-355, L263, L448, L402 and L605 (checker's `cat -n`). |
> | core/schema.sql L1057 `leg` comment | CONFIRMED | "-- ENTRY / SL / TGT". |
> | Spec L44 against L103 | CONFIRMED | |
> | ST L321-323 (H-8) | CONFIRMED | |
> | SYS L503 | CONFIRMED (with a note) | The SYS comment itself ties re-enabling to the tick path being wired (L494-497); the contradiction SH-06 states rests on its INTERPRETATION that ticks for other symbols would still miss innings' symbols; IS-489 L162 and IS-490 (the feed "DORMANT BY DECISION") add that the tick path was decided dormant. |
> | config/expected_managers.yaml L205-211 | CONFIRMED (with a note) | IS-489 explains the lines: measured on the 01-Aug-2026 tree. |
> | tests/unit/test_shadow_tracker.py L1010 | CONFIRMED | With section A's SH-15 correction on L1032-1035. |
> | tests/unit/test_slippage_recorder.py counts | CONFIRMED | L174-177 ("262/262 live rows"), L192-193 ("155 ENTRY + 79 SL + 50 TGT + 21 EOD"): HISTORICAL. |
> | db_reader L3039-3044 | CONFIRMED | |

The check's section I:

> ## Section I — Records observations (not counted; nothing changed)
>
> Running notes (superseded by the items below; kept as written except the statement ID): (1) P6-S120 and P6-S140 call capital/fund_manager.py's lock A13's code; the file is A09's
> (A11_SOURCE_FILE_INVENTORY L112), the daily-loss kill sequence A13's (from SH-04). (2) P6-S123 (3) lists ST L245 and
> L248-249 among the tick path's uncaught raise points; for ticks from the committed feed these cannot raise
> (data/live_feed.py L293-300, L576-586) (from SH-10).
>
> Final list (every item re-opened on the resumed run of 15-Dec-2026; nothing in any STUDY statement, record or register is
> changed; none of these items is counted in section H):
>
> | # | Statement or record | What is wrong or incomplete at the baseline | Evidence (file:line) | Draft records that repeat it |
> |---|---|---|---|---|
> | I-1 | STUDY evidence file (A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md) P6-S120 (L1192-1200: "capital/fund_manager.py L1261, L1356-1361; A13's", L1198) and P6-S140 (begins L1644; "A13 (capital): `release_used` and its daily-loss callback under FundManager's lock (capital/fund_manager.py L1204, ...", L1678) | Owner attribution: capital/fund_manager.py is A09's; only the daily-loss kill sequence that its callback reaches is A13's subject. P6-S120's check line (L1201, "CONFIRMED") confirms the code facts, not the attribution. | A11_SOURCE_FILE_INVENTORY_2026-12-12.md L112 (`capital/fund_manager.py` "A09 (index L129)"); main.py L774-817 (the daily-loss callback calls `fire_now`, L797) | SH-04 (Evidence and Owner; CORRECTED in section A) |
> | I-2 | P6-S123 (3) (L1246-1250) | Lists `float(tick["last_price"])` (ST L245) and the `float` of `bid`/`ask` (L248-249) among `on_tick`'s uncaught raise points. For ticks from the committed feed, the dispatcher's only producer, these cannot raise: the feed builds `last_price`, `bid` and `ask` as floats and drops any tick whose `last_price` is None or 0.0 before dispatch. The rest of item (3) holds (`_close_inning`'s cascade read L611-615, `is_market_open` L608, `_start_simulated_inning` outside its insert try). | data/live_feed.py L293-300, L576-586 (FIX-079); main.py L2964-2969 | SH-10 (CORRECTED), SH-48 (note), and the A-179 row (note) |
> | I-3 | Existing legacy technical record 02_REPOSITORY_AND_FILE_MAP.md L1983 (basis `e7bf477`, whose orders/shadow_tracker.py is 970aabf's) | `_on_position_closed` "builds inning 1 from the trades row (recalculating a RISK_REWARD TGT from the actual fill)": the recalculation runs only when a strategies mapping was injected (ST L327), and main.py builds the tracker with no `strategies` argument, so on the committed wiring inning 1 keeps the trades row's `tgt_initial` (ST L344-346); the comment ST L321-323 (H-8) itself records that the recalculation "never ran" before the column fix. | orders/shadow_tracker.py L318-346; main.py L2946-2958 | none (the draft did not open the technical records; SH-11 states the code fact) |
> | I-4 | Open Issues Register A03-37, Evidence (OPEN_ISSUES_REGISTER_2026-11-05.md L1283), as put to Rama in A03's batch 3 | "No source says whether they are kept or retired." For `get_inning_summary_by_date`, three legacy documents state that it is kept as the backfill path of the deferred multi-inning view (docs/report_data_contract.md L418-422, docs/phase_c_cutover_runbook.md L141-142, docs/SYSTEM_MAP.md L196; IS-483; HISTORICAL). Rama's OPEN answers (A03-37 Status L1288 and Resolution (2) L1289) stand; A03 Q-22's ISSUE, classification and treatment (TG7, AGREED) stay A03's. Correction of the checker's own wording in section G point 14: the statement is in A03-37's Evidence, not in the Q-22 record, whose "Intended behaviour" cites core/state_store.py L2912-2913 as the deferral source (A03_AUDIT_2026-11-10.md L2187). | as stated | SH-28 (NOT SUPPORTED in section A; its search list named two of the three documents without using them) |
> | I-5 | core/events.py L253-259 (the bus docstring; a legacy code comment, HISTORICAL) | Its example of an async subscriber, "OrderPlacer._on_order_filled called from the paper-synth thread" (L256-257), is stale at 970aabf: OP subscribes `OrderFilled` synchronously, and the only `async_dispatch=True` subscribers are the recorder's two. | orders/order_placer.py L693 (`self._bus.subscribe(OrderFilled, self._on_order_filled)`, no `async_dispatch`); orders/slippage_recorder.py L113-114 | none relies on it (side note at SH-26) |
> | I-6 | Stale legacy intent sources named in section D.3 item 9 | config/expected_managers.yaml L207, L209 and the effect-verification contract L53, L161 give lines of the 01-Aug-2026 tree; modules_38_39_40_final.txt SH3 L282-284 is replaced by the re-issued spec; the SYS comment L493-502 "nothing else is required" is contradicted by the dormant feed. | section D.2 (IS-488, IS-489, IS-490) | SH-12, SH-46, SH-06 (section A and A.2) |
>
> Not an error, noted for completeness: 02_REPOSITORY_AND_FILE_MAP.md L2009 lists among its "Unknowns" whether the recorder's
> `order_id` "is meant to be the internal or broker id"; at the code it is the internal id when the event carries one, else the
> broker id (orders/slippage_recorder.py L119), which SH-24 and SH-52 record as FACT.
>
> STATUS: DONE

#### Part AU7

The draft's section 11 (draft line 1359 onward):

> ## 11. Records observations (not counted)
>
> STATUS: DONE
>
> No record of another topic, no STUDY statement and no technical record is changed by these notes.
>
> | ID | Where | Observation |
> |---|---|---|
> | O-01 | AU4 section 10 (writer) and the AU4 check (section B, row H) | The writer lists XF-09 under P7-S132 SQ1; the check drops it (the end of a structure exit is the allocation note P7-S126 / P4-S191). AU7 section 10 follows the corrected list (SQ1: XF-48; SQ3: XF-18, XF-32); nothing in AU4 is changed. |
> | O-02 | orders/order_reconciler.py L4088-4089 (A12's file) against alerts/critical.py L65 and scripts/alert_watcher.py (A14's) | The comment says alert_watcher relays CRITICAL log lines to Telegram; the relay writes and reads sentinel files (alerts/critical.py L65), as the STUDY's section 14 lead already notes (Round 4 record, section 6). Used by LC-08; for the topic that owns alerting. |
> | O-03 | EV-P7 P7-S083 and P7-S091 row 12; P7-S091 row 7 | One-line differences at 970aabf, no fact changed: the `__main__` block runs from main.py L4286 (`if __name__ == "__main__":`) to L4293, cited as L4285-4293; CGM's first unguarded payload read is `g.get("condition")` at CGM L261 (then `cond.get` L262 and `len` L265), cited as L262-265 (P7-S133 point 1 cites L261-267). AU7 cites the lines it re-proved. |
> | O-04 | doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/03_STARTUP_RUNTIME_AND_SCHEDULER.md L284 (an existing technical record) | Its teardown order lists the flatten drain, the census, the webhook, the ENTRY cancel, the order monitor and the feed, but not the smart-target, TGT-retry and reconciler stops that `_shutdown` runs before the monitor (main.py L1753, L1758, L1762), which are the subject of LC-06; and its line numbers do not match 970aabf (`:1776` for the ENTRY cancel, at L1768; `:1836` for `store.close()`, at L1828). Its start row (L117, `main.py:3957`–`3999`) gives the start sequence in the order found (section 2.6.3) with lines that likewise differ. No record changed. |

The check's section F (F.11) on draft section 11:

> ### F.11 Section 11 (records observations O-01 to O-04)
>
> | Item | Verdict | Note |
> |---|---|---|
> | O-01 | CONFIRMED | AU4 check L253 and L512 drop XF-09 from P7-S132; AU7 follows the corrected list. |
> | O-02 | CONFIRMED (with an addition) | ORC L4088-4089 against alerts/critical.py L65 right; the watcher also sends by SMTP e-mail, not to Telegram (scripts/alert_watcher.py L7-8; IS-502; I-02). |
> | O-03 | CORRECTED | First half NOT SUPPORTED: `if __name__ == "__main__":` is main.py L4285 (main.py has 4293 lines), so the STUDY's "L4285-4293" (EV-P7 L1093, L1096, L1195) is exact, not a one-line difference; the draft itself cites L4286-4293 in 2.6.4 row 12 and O-03, which is the inexact form. Second half CONFIRMED: CGM's first unguarded read `g.get("condition")` is L261; EV-P7 L1190 cites `cond.get` and `len` at L262-265, which is right for those two reads and omits L261. |
> | O-04 | CONFIRMED | Record 03 L284: the teardown omits the STM, TRM and ORC stops (main.py L1753, L1758, L1762); `:1776` for the ENTRY cancel (L1768 at 970aabf) and `:1836` for `store.close()` (L1828); record 03 L117 gives the start as `main.py:3957`–`3999` while the steps run from L3922 (candle store) to L3977 (TRM start). No record changed. |

The check's section I:

> ## Section I — Records observations (not counted; nothing changed)
> STATUS: DONE (I-01 to I-06)
>
> No STUDY statement, part record, other topic's record or technical record is changed by these notes.
>
> | ID | Where | Observation |
> |---|---|---|
> | I-01 | orders/structure_exit_manager.py L350 (SEM `_mark_exiting` docstring, legacy text) | It says the write mirrors "kill_switch.py:956-963"; at 970aabf those lines of capital/kill_switch.py are KS9's persist-first docstring and a store transaction, and the EXITING write is L1521-1557, now conditional (L1540). A stale legacy cross-reference, which the draft cites as IS-373 without naming it stale (Section A, LC-01; Section D correction 1). |
> | I-02 | orders/order_reconciler.py L4088-4089 (A12's file) | The comment says the alert watcher relays CRITICAL log lines to Telegram; scripts/alert_watcher.py L7-8 says the watcher finds `.flag` sentinel files written by alerts/critical.py and sends each by SMTP e-mail, so the comment is wrong on the source (sentinel files, not log lines; the draft's O-02) and on the channel (e-mail, not Telegram). For A12 and A14; used by LC-08 only for the in-process fact. |
> | I-03 | orders/order_placer.py L432-437 (A10's file, A11 row) | The comment "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES" is inexact: OP's set has five values including REJECTED, ORC L108-110 has four without it (Section A, LC-14). |
> | I-04 | EV-P7 P7-S117 (L1767-1769) | Its list of the parts' H34 statements (P1-S158; P2-S206, P2-S207; P3-S115 to P3-S118; P4-S185; P5-S117; P6-S137) omits P3-S112 and P4-S135, which the STUDY's H34 coverage row (STUDY L130) and the manifest's part-level H34 note (manifest L436) name. The draft carries P7-S117 as its text reads (right); the omission is the STUDY's. |
> | I-05 | STUDY 19.1, P7-S132 SQ1 (STUDY L975) and P7-S046 | "exits that A12 places ... close an A11 trade only through CHECK1 as CLOSED_MANUAL (P7-S046; OP L1775-1780)" holds before a restart only: after a restart, A12's still non-terminal 'EOD' rows (orders/eod_squareoff.py L1336-1343; ORC L3098) and G5b's 'SL' row (ORC L3339-3350) are rebuilt into OP's fill map by FH-37 (OP L818-832, cited only), and their fill closes the trade through OP's exit-fill handler, as the AU4 check's correction of XF-48 records. A fact bearing on an OPEN FOR RAMA item's statement; the item is not answered or re-worded here (Section H, H-3). |
> | I-06 | Draft O-03 against EV-P7 L1093, L1096, L1195 | The draft's O-03 says the STUDY's "L4285-4293" for `__main__` is one line off; `if __name__ == "__main__":` is main.py L4285 (the file has 4293 lines), so the STUDY is exact and the draft's own L4286 (2.6.4 row 12, O-03) is the inexact form (Section F, O-03). |

#### RESOLUTION section 10 (records observations for the AUDIT commit), quoted unchanged

> 10. RECORDS OBSERVATIONS FOR THE AUDIT COMMIT (no project record changed during fieldwork; Rama decides each)

Quoted material in sections 13.2 and 15.1, by script: 25 working references put in plain words; 45 local intent-source IDs mapped to IS numbers.

