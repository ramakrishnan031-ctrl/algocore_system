# A10 AUDIT — PART AS (Protocols, entry engines and broker submission) — WRITER DRAFT

Prepared by the AUDIT AS writer helper, 09-Dec-2026, 17:12 to 17:36 IST. STATUS: COMPLETE (writer draft; for the AS checker). Baseline: legacy trading-system-prod-snapshot at 970aabf
(read only); project records algocore_system main at 2a43913 (read only). Authority: A10 AUDIT part plan Revision 3;
D-48 (B1, B2); D-49. STUDY section 4 (evidence file 2, part P2).

## AS.1 Scope, method and the intent-source search record
STATUS: DONE

- **Scope (FACT).** STUDY section 4 and evidence file 2 (part P2, `A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md`):
  `EntryResult` and `EntryEngine` (`orders/entry_engine.py`); protocol selection (`orders/full_entry_engine.py` L56 to L119 and the
  OrderPlacer default, `orders/order_placer.py` L572, L617, L960 to L961); the CO and LIMIT entry `execute` methods
  (`orders/order_protocol_co.py` L91 to L165; `orders/order_protocol_limit.py` L171 to L248); `place()` from the engine call on
  (`orders/order_placer.py` L1307 to L1763); `_handle_placement_failure`, `_resolve_adapter` and `_cancel_broker_orders` (L4391 to
  L4466, L4568 to L4635); `_persist_entry_orders` (L4637 to L4706); OrderManager `create_trade`, `insert_order`,
  `insert_orders_atomic`, `update_trade_status`, `link_signal_trade` (`orders/order_manager.py` L66 to L391, L700 to L724); the
  adapter calls as calls (A04's internals not audited). Allocated items: the 65 manifest rows with part = AS (13 AUDIT points,
  9 UNKNOWNs, 43 inherited items). `place_exits`, `place_tgt_only`, `place_deferred_exits` / `_tgt_only` and every exit-side caller
  of `_cancel_broker_orders` are A11 pointers (Q1 (b); D-49).
- **Clone checks before the work** (09-Dec-2026, 17:13 IST; FACT): legacy clone `git rev-parse HEAD` =
  `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git status --short` printed nothing, shallow `true`, one commit; algocore_system
  clone `git rev-parse HEAD` = `2a4391357ff594a36077670da774dae2d0ade8be`, branch `main`, `git status --short` printed nothing.
- **Inputs read (working inputs, not kept: D-17):** the common brief, the common AUDIT brief, the part AS brief, the AUDIT part
  plan Revision 3 and the 65 AS rows of the allocation manifest.
- **Model of form:** the approved A09 AUDIT (`A09_AUDIT_2026-12-06.md`), sections 1.5 to 1.7 and section 5 (part PD); the KNOWN
  DEFECT rule of the A01 AUDIT, section 1.6, as the A09 AUDIT section 1.6 applies it (the single reading of condition (b), the
  VO-04 test, the clarified reading of condition (c)).
- **Factual baseline read:** the STUDY sections 1 to 4, 7, 9 to 12 in full; evidence file 2 in full (P2-S001 to P2-S144,
  P2-M01 to P2-M07, with every check verdict); evidence file 5, map rows of the 43 inherited items; the direction Revision 1,
  section 5 entries of those items.
- **Method.** The eight steps of the common AUDIT brief (Document 04, sections 5.1 to 5.4; Document 08, section 6), for every
  allocated item and every component and flow of STUDY section 4. Code re-read at the baseline with `git show HEAD:<path> | nl -ba`
  (lines named in each record). Every repository-wide `git grep -n -I` carried
  `':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'`.
  Tests read as documents only. Nothing in either clone was written, run or imported; no endpoint contacted.
- **The intent-source search record (Document 04 section 5.1 families; method step 2).** Every legacy source is HISTORICAL; a source
  that STATES intent is kept apart from evidence of ACTUAL behaviour (code is never an intent source for itself; tests are read as
  stated expectations only, never as proof of runtime). The STUDY's inventory (P5-S063 to P5-S075) was the starting point:
  - (a) *Configuration sources, by key.* YAML: `config/broker_limits.yaml` L25 to L40 read (the G7 `backoff_sequence_sec`, the BL-6
    block, L38 `max_placer_retries` "BL-19: OrderPlacer retry cap for 429-only failures"); `config/system_config.yaml` L161, L209,
    L642 (COVER_ORDER product and leverage; `smart_tgt.enabled` "if false, OrderPlacer skips SmartTgt wiring"), found by
    `git grep -n -I -i -E "order_protocol|max_placer_retries|placer|cover.?order"` over `config/*.yaml`, `config/*.json`,
    `config/*.csv`, `config/**/*.json` with the four exclusions; `config/expected_managers.yaml` L83 to L94, L190, L198 to L204
    (the managers' expected states: co_protocol "expected-dormant", the starved smart target). JSON and CSV: the committed JSON and
    CSV files under `config/` are reference data (index members) and an example accounts file; none names a placement key (file list
    only; no account file opened). Environment variables, by key: `git grep -n -E "os\.environ|getenv"` over the six A10 files,
    `core/mis_blocklist.py` and `core/ids.py` found none; a repository-wide search of non-test `*.py` for environment reads whose
    line names a protocol, placer, order, retry or kill switch found none. No environment variable decides any behaviour in this
    part's scope (names only would be recorded; there are none to record).
  - (b) *Strategy files.* `config/strategies/*.yaml`, the `order_protocol` lines (P2-S017, confirmed by the search above restricted
    to `config/strategies/`): 13 CO_PLUS_TGT, 3 LIMIT_TRIPLE; no other strategy key is read by the code of this part.
  - (c) *Documents and legacy technical records.* `docs/locked_decisions.yaml` searched for `OP-LM`, `P8_P13`, `BL-19`, `BL-8`,
    `order_protocol`, soft failure, `16388`, `UNKNOWN_IN_FLIGHT`, `429`, failure-table and `RC18`: read P8_P13 (L304 to L315), the
    OP-LM header and OP-LM1 to OP-LM3 (L612 to L700), the G7 rate-limit entry (L137 to L138), TG6 (L1936 to L1949, the notifier's
    retries, A14's) and RC18 (L2374 to L2382, A12's); `docs/web_claude/01_module_instructions/module_21_order_placer.txt` in full
    (L1 to L212; the earliest placer design, partly replaced); `docs/audit/audit_05jul2026.md` searched for `order_protocol`,
    `LIMIT_TRIPLE`, `CO_PLUS` and `ORDER PLACED` (L356, L632 to L643, L668 to L705 read); `docs/audit/integrity_audit_2026.md`
    (L1 to L12, L1228 to L1275, L2897, L3915); `docs/MASTER_PENDING_28-Jul-2026.txt` L462 to L468 (X6, through P2-S021) and
    `docs/MASTER_PENDING_01-Aug-2026.md` L1662 (item 9); a repository-wide search for `_format_order_placed_body` and `ORDER PLACED`
    (35 hits, each read in its line). The project's copies of the existing legacy technical records (Document 08 section 9):
    `02_REPOSITORY_AND_FILE_MAP.md` entries for `orders.entry_engine` (L1796 to L1808), `orders.full_entry_engine` (L1829 to
    L1845), `orders.order_manager` (L1866 to L1883), `orders.order_placer` (L1884 to L1903), `orders.order_protocol_co` (L1904 to
    L1920) and `orders.order_protocol_limit` (L1921 to L1938), checked against the code: AS-32 (records observation, not counted).
  - (d) *Comments and docstrings.* The module docstrings of `orders/entry_engine.py` (EE1 to EE5), `orders/full_entry_engine.py`
    (FEE1 to FEE5), `orders/order_protocol_co.py` (OPC1 to OPC7, FIX-016), `orders/order_protocol_limit.py` (OPL1 to OPL7, the
    naked-short and SL-M notes), `orders/order_placer.py` L1 to L214 (OP1 to OP11, OP-LM1 to OP-LM3, OP-BL8a to f, OP-BL19a to d,
    OP-NS1 to NS5, OP-AR1 and 2, OP-EF2a to d), `orders/order_manager.py` L1 to L40 (OMgr1 to OMgr11); the method docstrings and
    in-code comments of every function in scope (cited in the records); `core/exceptions.py` L150 to L298 (the class docstrings);
    `core/mis_blocklist.py` L1 to L55; `core/schema.sql` L286 to L362 (the trigger and the `orders` table comments); the adapter's
    ZA rules, `PlacedOrder` and the `place_order` and `cancel_order` docstrings at the interface (A04's); `broker/order_state_machine.py`
    OSM1 and the transition table (A04's).
  - (e) *Function and variable names.* Read as weak intent only: `max_429_retries` (OP L1316; the name says 429 while the budget also
    carries the 16388 retry: AS-03), `retried_16388`, `_handle_placement_failure`, `suppress_alert`, `_cancel_broker_orders`,
    `_persist_entry_orders`, `insert_orders_atomic`, `_resolve_adapter`, `EntryResult.rejection_reason`.
  - (f) *Log and alert texts.* `order_placer.16388_margin_rejection_retry`, `.16388_margin_still_insufficient`, `.429_retry`,
    `.429_retries_exhausted`, `.place_timeout_UNKNOWN_IN_FLIGHT`, `.hard_kill_failed`, `.ef2_track_failure_cleanup
    EF2_TRACK_FAILURE_CLEANUP`, `.place_complete`, the `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED` family, `full_entry_engine.execute`,
    `co_plus_tgt.co_placed phase1_only`, `limit_triple.entry_placed`; the alerts "ORDER PLACED" (title and body, OP L844 to L869,
    L1758) and "ORDER REJECTED" (OP L4429 to L4433).
  - (g) *Earlier approved records.* The owner AUDITs' record blocks of the 43 inherited items (A01 M-28; A02 L-44; A03 H-02, H-10,
    Q-24; A04 CL-17, OA-01, OA-04, OA-07, OA-08, OA-16, OA-17, OA-22, OA-37, RD-01, RD-28, CS-03, CS-05, CS-07, CS-11, RL-01, RL-02,
    RL-04, RL-16, PR-08, PR-09; A06 WA-07, PQ-02, EV-05, EV-07, EV-12, ET-01, ET-07; A07 XS-17; A08 VO-04, RT-19, RT-32; A09 PD-13,
    PD-14, PS-06, RE-03, RE-10, LR-07), read at their Owner, Result and Rama fields and, where needed, their text; the A01 AUDIT
    section 1.6 and the A09 AUDIT sections 1.5 to 1.7.
  - (h) *Rama's recorded intent.* The Decision Register (D-48, D-49: scope and boundaries only), the Open Issues Register and the
    Audit Findings Register searched for `order_protocol`, `LIMIT_TRIPLE` and protocol: no statement of Rama's intent on any subject
    of this part was found (only A02 T-09's and A04 OA-22's own register texts name the protocol). No question is put to Rama here
    (section AS.8 drafts only).
- **Clone checks after the work:** section AS.7, last bullet.

## AS.2 Disposition of every allocated item
STATUS: DONE (65 of 65; checked by script against the manifest, section AS.6)

All 65 items allocated to part AS (the manifest's rows with part = AS) are disposed below, each exactly once. Dispositions of the
STUDY's points: CONFIRMED (the STUDY's facts hold at the baseline), NARROWED, EXTENDED, SPLIT, NOT CONFIRMED (as a difference).
Inherited items keep their owners, IDs, classifications, treatments and statuses, quoted unchanged from the direction Revision 1,
section 5; only A10's side is recorded. A "pointer" disposes of an item here and counts nothing; the finding is counted once in
the record named (another A10 part's record where so stated, its ID assigned by that part).

#### AS.2.1 STUDY points for the AUDIT allocated to AS (13)

| Item | Subject in brief | Disposition | Records |
|---|---|---|---|
| A10-AP-03 | the strategy `order_protocol` has no effect; every entry uses the unwired default LIMIT_TRIPLE; OP9, P8_P13 and FEE3 | CONFIRMED (re-read; search repeated); EXTENDED: LIM L10 to L11 ("the v2 default before CO is validated") sides with OP9's default, and the 05-Jul and integrity audits call the half-state the risk without settling it, so the sources conflict | AS-01 (ISSUE) |
| A10-AP-13 | non-Broker exceptions leave `place()` with no failure handling | CONFIRMED; EXTENDED: OP-LM2's "Every path ... MUST call fund_manager.release" and the H-10 comment's own statement of the outcome ("the trade stays PENDING and the fund-manager reservation is leaked") state the intent | AS-02 (ISSUE; KNOWN DEFECT considered, not given) |
| A10-AP-14 | retry-loop comments and docstring rules against the code; 16388 and 429 share one budget | CONFIRMED; EXTENDED: the configuration comment `config/broker_limits.yaml` L38 ("429-only"); NARROWED: the 16388 retry and the shared budget are MATCH with recorded conflicts (FIX-072 names the loop; H-10 names the starved case and accepts it); OP-LM2 against the timeout route left to A10-AP-24 (part AX) | AS-03 (ISSUE (minor), with MATCH parts) |
| A10-AP-15 | the soft-failure contract against code where no `execute` returns `success=False` | CONFIRMED; NARROWED: the absence of a CO soft failure is what FIX-016 and the test docstring, the later sources, state (MATCH part); the stale texts and the dead branch remain | AS-04 (ISSUE (minor), with a MATCH part) |
| A10-AP-16 | the abstract signature lacks `order_protocol` and `entry_order_type`; CO ignores `entry_order_type` | CONFIRMED; SPLIT: the interface against EE's "protocol-agnostic" text (minor); the silent MARKET-to-SL conversion (latent) | AS-05 (ISSUE (minor, with a latent part)) |
| A10-AP-17 | the entry orders row: no price or trigger, "LIMIT" for MARKET, "ENTRY" for CO, product, `placed_at`, first status 'PENDING' | CONFIRMED; SPLIT: ISSUE parts (no price or trigger; "LIMIT" for MARKET, latent; 'PENDING' after acceptance); MATCH parts (the product from the resolver, HIGH #7; leg "ENTRY" for CO, as ST14 filters; `placed_at` after success, as M21) | AS-06 (ISSUE, with MATCH parts) |
| A10-AP-18 | durable intent before submission is only the trades row; windows with no local orders row | CONFIRMED; EXTENDED: the code's own text (OP L1527 to L1531) calls "orders live, no DB rows" undetectable by the reconciler; M21's earlier pre-submission row replaced by OMgr3 and BL-8 | AS-07 (ISSUE, with MATCH parts) |
| A10-AP-19 | `_handle_placement_failure`: alert before cancel, release regardless, no orders-row update, "ORDER REJECTED" for every status, symbol omitted, `signal_id` unused, MIS by text match | CONFIRMED; SPLIT: ISSUE parts (alert before cancel; title for every status; "unknown"; no orders-row transition); MATCH parts (cancel → status → release, OP-BL8c; release whatever the cancel, OP-BL8d; the MIS phrase match; REJECTED for 16388); UNKNOWN parts (A10-U-13; `signal_id`) | AS-08 (ISSUE, with MATCH and UNKNOWN parts) |
| A10-AP-20 | entry-failure cancels pass no variety and reach the adapter through private attributes | CONFIRMED; EXTENDED: the same file's H-3 "No cross-module private attribute access" and the stale comment at OP L4590 | AS-09 (ISSUE (minor, with a latent part)) |
| A10-AP-21 | the persist-failure route fires `hard_kill`, the registration-failure route does not; a missing kill switch is silent | CONFIRMED as fact; NOT CONFIRMED as a difference: OP-BL8b, OP-BL8e and OP-EF2b state exactly this asymmetry, and OP-LM1 makes the kill switch optional ("None = disabled"); `main.py` always passes one | AS-23 (MATCH, with a recorded conflict) |
| A10-AP-22 | an empty internal order id with a valid broker id silently skips fill tracking | CONFIRMED | AS-10 (ISSUE (latent)) |
| A10-AP-23 | the "ORDER PLACED" alert fires on acceptance; the LIMIT log's price for a MARKET order | CONFIRMED; NARROWED: the timing and title match OP2 (MATCH part); EXTENDED: the body's "Fill", its tick marks after SL and TGT and its smart-target line (read here; P2-S066 had left the body unstudied) | AS-11 (ISSUE (minor), with a MATCH part) |
| A10-AP-25 | the `_FillEntry` protocol from `place()`'s local value, other uses from the result | CONFIRMED (equal on the committed wiring) | AS-12 (ISSUE (latent)) |

#### AS.2.2 STUDY UNKNOWN items allocated to AS (9)

| Item | Subject in brief | Disposition | Records |
|---|---|---|---|
| A10-U-06 | which protocol production entries used | UNKNOWN / NOT ESTABLISHED | AS-14 point 1; AS-01 |
| A10-U-07 | whether `kite_status_code` ever carries 16388 | UNKNOWN / NOT ESTABLISHED | AS-14 point 3; AS-13 |
| A10-U-08 | whether a 429 or a 16388 can accompany an accepted order | UNKNOWN / NOT ESTABLISHED | AS-14 point 2; AS-03, AS-07 |
| A10-U-09 | non-`BrokerError` after submission; empty or placeholder broker id; a raising kill-switch check or cache call | UNKNOWN / NOT ESTABLISHED | AS-14 point 4; AS-02, AS-10 |
| A10-U-10 | whether persist, registration, cancel, timeout or uncaught failures occurred, and the broker state after | UNKNOWN / NOT ESTABLISHED | AS-14 point 5; AS-07, AS-08 |
| A10-U-11 | the broker's reading of the CO "SL" entry and of a "regular" cancel of a CO | UNKNOWN / NOT ESTABLISHED | AS-14 point 6; AS-09 |
| A10-U-12 | whether the adapter's product ever differed from the stored one | UNKNOWN / NOT ESTABLISHED | AS-14 point 7; AS-06 |
| A10-U-13 | whether the notifier call can delay the broker cancel | UNKNOWN / NOT ESTABLISHED | AS-14 point 8; AS-08 |
| A10-U-14 | whether the broker can return a duplicate broker order id | UNKNOWN / NOT ESTABLISHED | AS-14 point 9; AS-24 |

#### AS.2.3 Inherited items allocated to AS (43; IDs, owners, classifications, treatments and statuses quoted unchanged)

| Prior item | Classification; treatment; status (unchanged, as direction Revision 1 section 5 lists them) | A10 side at the baseline | Records |
|---|---|---|---|
| A01 M-28 | "ISSUE; FACT, INTERPRETATION"; "AGREED"; "Group I (AGREED, 06-Nov-2026, with its exceptions); A01's part only; the site postures are their owners'" | confirmed: the entry row's product is `product_resolver.resolve(intent)` with no fallback (HIGH #7); a resolution failure takes the persist-failure route; the exit-side "MIS" fallback is an A11 pointer | AS-28 (MATCH, A10 side) |
| A02 L-44 | "MATCH for the A02 part; FACT; consumer parts handed off (A02 AUDIT, item L-44)"; —; — | confirmed: `main.py` passes the loaded `rate_limit_backoff`; the model-default fallback is reached only by other constructors | AS-27 (MATCH, A10 side) |
| A03 H-02 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A03 treatment group TG4 (AGREED, 11-Nov-2026)" | confirmed: A10 writes an orders row only for a non-empty broker id; a missing id raises in the protocol before persistence (OP-LM3); whether the adapter's conversion can turn a missing id into text is A04 OA-17's | AS-24 (MATCH, A10 side); AS-20 |
| A03 H-10 | "ISSUE; FACT; HISTORICAL"; "AGREED"; "A03 treatment group TG13 (AGREED, 11-Nov-2026)" | confirmed for item 9's values: price and trigger NULL; "LIMIT" for a MARKET entry; leg "ENTRY" (not "CO") for a CO entry, as ST14's reader filters | AS-06 (parts (i), (ii), (v)) |
| A03 Q-24 | "UNKNOWN / NOT ESTABLISHED"; "UNKNOWN / NOT ESTABLISHED (no treatment)"; "OPEN" | confirmed: one ENTRY spec per `place()` call and a new trade id per call, so A10's writer gives no trade two ENTRY rows; other writers are A12's | AS-24 (MATCH, A10 side) |
| A04 CL-17 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG1 (AGREED, 13-Nov-2026)" | confirmed: the protocols are annotated `ZerodhaAdapter` (CO L49, L80; LIM L56, L155) and the placer tests the Kite code 16388 (OP L1361, L1378) | pointer to A04 (CL-17): the absence of an adapter interface is the adapter contract's; A10's annotations follow the only adapter that exists; the 16388 branch's reachability is AS-13 |
| A04 OA-01 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG10 (AGREED, 13-Nov-2026)" | confirmed: a plain `BrokerError` takes handler 4 (FAILED, release), not UNKNOWN_IN_FLIGHT | AS-22 (MATCH, A10 side); AS-31 |
| A04 OA-04 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A04 treatment group TG10 (AGREED, 13-Nov-2026)" | confirmed: the placer reads `context["kite_status_code"]` and compares it with 16388 | AS-13 (UNKNOWN, with a MATCH part) |
| A04 OA-07 | "ISSUE; FACT; HISTORICAL"; "AGREED"; "A04 treatment group TG11 (AGREED, 13-Nov-2026)" | confirmed: the only 429-specific repeat is the placer's BL-19 loop | AS-22 (MATCH, A10 side) |
| A04 OA-08 | "ISSUE; FACT; INTERPRETATION; OPEN QUESTION"; "AGREED"; "A04 treatment group TG12 (AGREED, 13-Nov-2026)" | confirmed: the trade is set UNKNOWN_IN_FLIGHT on `BrokerTimeoutError` only | AS-31 (MATCH, A10 side) |
| A04 OA-16 | "ISSUE; FACT; INTERPRETATION; OPEN QUESTION"; "AGREED"; "A04 treatment group TG14 (AGREED, 13-Nov-2026)" | confirmed: the MARKET entry passes no `market_protection` (latent: retest route not constructed) | AS-15 (ISSUE (latent), with MATCH parts) |
| A04 OA-17 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A04 treatment group TG10 (AGREED, 13-Nov-2026)" | confirmed: A10's check is the OP-LM3 truthiness test on the broker id; the internal id is not checked | AS-20 (MATCH, A10 side); AS-10 |
| A04 OA-22 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A04 treatment group TG14 (AGREED, 13-Nov-2026)" | confirmed: the entry-failure cancel passes no variety; no new entry takes the CO protocol under `main.py`'s wiring (the selection is A10's) | AS-09 (cancel part); AS-01 (CO activation) |
| A04 OA-37 | "MATCH; FACT (A04 AUDIT)"; —; — | confirmed: A10 passes unrounded prices; the adapter is the sole snap point | AS-26 (MATCH, A10 side) |
| A04 RD-01 | "ISSUE; KNOWN DEFECT (provisional); FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG11 (AGREED, 13-Nov-2026)" | confirmed at the interface: the entry `place_order` acquires the `order` bucket that a quote-read 429 freezes (P2 CHECK C4, pacing pointer); A10's own quote reads before submission are part AE's (P1-S070) | pointer to A04 (RD-01): the bucket chosen and its pacing are the limiter's and the adapter's; no A10 mechanism is involved on the submission side |
| A04 RD-28 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG28 (AGREED, 13-Nov-2026)" | confirmed: the placer calls `invalidate_margin_cache(symbol, intent)` before the 16388 retry | AS-13 |
| A04 CS-03 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A04 treatment group TG17 (AGREED, 13-Nov-2026)" | confirmed: the placer's outcomes per class (route table after P2-S067) | AS-22 (MATCH, A10 side); AS-02, AS-31 |
| A04 CS-05 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A04 treatment group TG17 (AGREED, 13-Nov-2026)" | confirmed: `ValueError` and `RateLimitAbortedError` skip `_handle_placement_failure` | AS-02 (ISSUE) |
| A04 CS-07 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A04 treatment group TG18 (AGREED, 13-Nov-2026)" | confirmed: the invalidation before the retry; the retry re-submits identical arguments | AS-13 |
| A04 CS-11 | "ISSUE; FACT; INTERPRETATION"; "AGREED"; "A04 treatment group TG18 (AGREED, 13-Nov-2026)" | confirmed: two routes to one instance; the stale comment at OP L4590 | AS-09 (part (i)) |
| A04 RL-01 | "ISSUE; FACT; INTERPRETATION; HISTORICAL; OPEN QUESTION"; "AGREED"; "A04 treatment group TG19 (AGREED, 13-Nov-2026)" | confirmed: the placer escalates nothing after exhausted 429 retries (FAILED and release only) | AS-22 (MATCH, A10 side: BL-19) |
| A04 RL-02 | "ISSUE; FACT; INTERPRETATION; HISTORICAL; OPEN QUESTION"; "AGREED"; "A04 treatment group TG19 (AGREED, 13-Nov-2026)" | confirmed: a 429 is retried; a client-side `BrokerRateLimitError` is a single attempt (FAILED) | AS-22 (MATCH, A10 side) |
| A04 RL-04 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG19 (AGREED, 13-Nov-2026)" | confirmed: the smart-target registration (OP L2204 to L2208) is not reached while every entry is LIMIT_TRIPLE | AS-01 (consequence recorded); the manager's tokens are A11's |
| A04 RL-16 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG28 (AGREED, 13-Nov-2026)" | confirmed: the 429 retry's pacing relies on the blocking `acquire` (OP-BL19b) | AS-22 (MATCH, A10 side) |
| A04 PR-08 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG24 (AGREED, 13-Nov-2026)" | confirmed: the stored product is the placer's resolution, `PlacedOrder.product` unread | AS-06 (part (iv), MATCH); AS-14 point 7 |
| A04 PR-09 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A04 treatment group TG24 (AGREED, 13-Nov-2026)" | confirmed: a CO entry row would carry variety "co" with the resolver's MIS/CNC product, as sent (latent) | AS-06 (part (v)); AS-01 |
| A06 WA-07 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A06 treatment group TG1 (AGREED, 19-Nov-2026)" | confirmed: neither protocol checks finiteness; prices pass unchecked to the adapter (P2-S044) | pointer: counted in part AE's record for A10-AP-06 (absent validation in `place()` and in the protocols, P2-S136) |
| A06 PQ-02 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A06 treatment group TG7 (AGREED, 19-Nov-2026)" | confirmed: `RateLimitAbortedError` leaves `place()` without failure handling; `place()` has no shutdown check | AS-02 (ISSUE) |
| A06 EV-05 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A06 treatment group TG10 (AGREED, 19-Nov-2026)" | confirmed: the handler releases before re-raising and ignores `release`'s return | AS-08 (the release step, MATCH part); the two-release pattern counted in part AE's record for A10-AP-02 |
| A06 EV-07 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A06 treatment group TG9 (AGREED, 19-Nov-2026)" | confirmed: A10 sets `signals.trade_id` and writes no signal status | AS-30 (MATCH, A10 side) |
| A06 EV-12 | "MATCH (A06 AUDIT)"; —; — | confirmed: a 429 reaches the caller only after the placer's retries; a client-side limit is a single attempt | AS-22 (MATCH, A10 side) |
| A06 ET-01 | "ISSUE; FACT; INTERPRETATION; HISTORICAL"; "AGREED"; "A06 treatment group TG12 (AGREED, 19-Nov-2026)" | confirmed: `place()` returns nothing and raises on every decline, a pre-submission decline and a broker refusal alike (P2-S067) | pointer: the contract of `place()` against its texts is counted in part AE's record for A10-AP-01; A10 side recorded here as FACT |
| A06 ET-07 | "UNKNOWN / NOT ESTABLISHED"; "UNKNOWN / NOT ESTABLISHED (no treatment)"; "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)" | static part answered: no route of `place()` declines without raising (P2-S067); runtime part UNKNOWN / NOT ESTABLISHED | UNKNOWN / NOT ESTABLISHED inline (runtime); AS-14 point 5 |
| A07 XS-17 | "records observation, not counted (A07 AUDIT, item XS-17; IC-011 OPEN QUESTION)"; —; — | confirmed: the placer records a broker MIS-block by the module's phrase on routes that carry a symbol (P2-M05, P2-S070) | AS-08 (MATCH part); XS-17 stays A07's records observation, unchanged |
| A08 VO-04 | "ISSUE (minor); FACT; HISTORICAL; INTERPRETATION"; "AGREED"; "A08 batch 4, group VO-B, T1: carried forward as a Phase 2 input" | confirmed: on a placement timeout the placer writes UNKNOWN_IN_FLIGHT, queues the trade and re-raises; the queue's reader is unwired (A10-AP-24, part AX) | AS-31 (MATCH, A10 side: the trade status); the recovery path is counted in part AX's record for A10-AP-24 |
| A08 RT-19 | "UNKNOWN / NOT ESTABLISHED, with a MATCH part; FACT; HISTORICAL; INTERPRETATION"; "UNKNOWN / NOT ESTABLISHED (no treatment)"; "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)" | confirmed: no finiteness check in the protocols (P2-S044) | pointer: counted in part AE's record for A10-AP-06 |
| A08 RT-32 | "MATCH (A08's side) (A08 AUDIT)"; —; — | confirmed: the MARKET entry reaches the LIMIT protocol as order type MARKET at price 0.0; the row stores "LIMIT"; the log shows the estimate | AS-15 (MATCH part); AS-06 (ii), AS-11 (iv) |
| A09 PD-13 | "UNKNOWN / NOT ESTABLISHED, with a MATCH part ..."; "UNKNOWN / NOT ESTABLISHED (no treatment)"; "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)" | confirmed: A10 passes the unrounded prices it holds; no rounding before the adapter | AS-26 (MATCH, A10 side) |
| A09 PD-14 | "ISSUE (latent), with MATCH parts ..."; "OPEN QUESTION"; "A09 batch 2, group PD-E, T3: treatment OPEN (Open Issues Register A09-41)" | confirmed: the protocols do not refuse a non-finite price (P2-S044) | pointer: counted in part AE's record for A10-AP-06 |
| A09 PS-06 | "ISSUE (minor), with a latent part ..."; "OPEN QUESTION"; "A09 batch 3, group PS-D, T3: treatment OPEN (Open Issues Register A09-45)" | confirmed: `create_trade` stores the ten sizing-audit columns as given | AS-25 (MATCH, A10 side) |
| A09 RE-03 | "ISSUE ..."; "OPEN QUESTION"; "A09 batch 4, group RE-C, T3: treatment OPEN (Open Issues Register A09-48)" | confirmed: the ENTRY row is written only after the broker answers (write order) | AS-07 (ISSUE, with MATCH parts) |
| A09 RE-10 | "ISSUE, with MATCH parts ..."; "OPEN QUESTION"; "A09 batch 4, group RE-E, T3: treatment OPEN (Open Issues Register A09-50)" | confirmed: the final status on each submission-side route | AS-29 (MATCH, A10 side); AS-08 |
| A09 LR-07 | "ISSUE ..."; "OPEN QUESTION"; "A09 batch 6, group LR-B, T3: treatment OPEN (Open Issues Register A09-58)" | confirmed: A10's writer produces one ENTRY row per trade | AS-24 (MATCH, A10 side) |


## AS.3 ISSUE and UNKNOWN records
STATUS: DONE (AS-01 to AS-15; records observation AS-32)

Conventions: OP = `orders/order_placer.py`; OM = `orders/order_manager.py`; FEE = `orders/full_entry_engine.py`; EE =
`orders/entry_engine.py`; CO = `orders/order_protocol_co.py`; LIM = `orders/order_protocol_limit.py`; ZA =
`broker/zerodha_adapter.py` (A04's; signature, docstring and contract only); LD = `docs/locked_decisions.yaml`; M21 =
`docs/web_claude/01_module_instructions/module_21_order_placer.txt`; AUD05 = `docs/audit/audit_05jul2026.md`; IA26 =
`docs/audit/integrity_audit_2026.md`. Lines are at the baseline `970aabf` ("L123"). Every legacy intent source is HISTORICAL;
code is never an intent source for itself. "Latent" means that the case needs an input value, a configuration value or a switch
setting other than the committed ones (or a wiring other than `main.py`'s), or a server answer whose form is not established.
"Minor" is used only where the record shows that the case changes no admission decision, size, capital figure or stored status
at the committed values (A09 AUDIT section 1.6). KNOWN DEFECT: the A01 AUDIT section 1.6 rule, conditions (a) to (d), with the
A09 AUDIT's readings of (b) and (c).

##### AS-01 — Protocol selection: the strategy files' `order_protocol` (13 of 16 CO_PLUS_TGT) is validated but read by no placement code; every entry takes the OrderPlacer's unwired default LIMIT_TRIPLE; the sources conflict on which protocol was meant, and OP9's "determined by intent" has no intent branch

- **Area and flow:** strategy YAML `order_protocol` → schema validation (A02's) → [no reader] ; `main.py` L3061 to L3087 (no
  `default_order_protocol`) → OP L572, L617 (`self._default_protocol = "LIMIT_TRIPLE"`) → OP L960 to L961 (`order_protocol =
  self._default_protocol`) → `create_trade(order_protocol=...)` (OP L1006) and `self._engine.execute(order_protocol=...)` (OP L1354)
  → FEE L93 to L103 (routing) → LIM `execute` (the CO `execute` never reached).
- **Issue category:** Intended against actual; Consistency across components (configuration against execution); Flow and state.
- **Intended behaviour and source (HISTORICAL):** (1) Per-strategy selection with CO as default: LD P8_P13 L304 to L315
  ("order_protocol field per strategy YAML: 'CO_PLUS_TGT' default, 'LIMIT_TRIPLE' fallback when stock has CO blocked";
  affects "config/strategies/*.yaml (order_protocol field)"); CO L12 ("Per P8/P13: CO is the default protocol for intraday
  strategies"), OPC1 L26; FEE3 L15 to L16 ("Caller selects the protocol string per-call (allows per-strategy override)"); the
  thirteen strategy files that declare `order_protocol: "CO_PLUS_TGT"` and the three that declare LIMIT_TRIPLE (P2-S017), with the
  schema that validates the field as required (`strategies/schema.py` L57 to L60, L161 to L167; A02's). (2) LIMIT_TRIPLE as the
  default, per-strategy selection future: OP9 (OP L31 to L33: "order_protocol determined by intent: "INTRADAY" -> default_protocol
  (LIMIT_TRIPLE by default; overridable at construction). Future: per-strategy config via scanner_configs"); LIM L10 to L11 ("the
  P8/P13 fallback protocol used when Cover Orders are not available for a stock, or as the v2 default before CO is validated").
  (3) Legacy records that name the divergence: `docs/MASTER_PENDING_28-Jul-2026.txt` L462 to L468 (X6: the placer "sets
  order_protocol = self._default_protocol UNCONDITIONALLY, discarding the 13/16 strategies declaring CO_PLUS_TGT");
  `config/expected_managers.yaml` L198 to L204 (co_protocol "expected-dormant"); CO L86 and L112 (comments: "CO never used",
  "discarded at :949 (X6)"); AUD05 L632 to L639 ("ADJUDICATION — SETTLED: every live entry executes LIMIT_TRIPLE; the YAML
  `order_protocol` field is dead config"), L668 ("[HIGH] Config-vs-execution divergence on the protocol axis"), L696 ("Either
  delete `order_protocol` from YAMLs (single source: code) or wire it through place() behind a preflight check — the half-state
  is the risk"); IA26 L1253 to L1260 (re-measured: the default "decides every trade"; "the YAML `order_protocol` field ... remains
  dead config"). No project record (Decision Register, Open Issues Register) states Rama's intent on the protocol (search of
  `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/` for `order_protocol` and `LIMIT_TRIPLE`; only A02 T-09's and A04 OA-22's own
  texts mention it).
- **Actual code path:** FEE L56 to L70 (`default_protocol="LIMIT_TRIPLE"`), L93 to L103; OP L572, L617, L960 to L961, L1006,
  L1354; `main.py` L3040 to L3045 (no `default_protocol`), L3061 to L3087 (no `default_order_protocol`); `git grep -n
  order_protocol` over non-test `*.py` (with the four exclusions): no read of a strategy object's `order_protocol` in `orders/`,
  `signals/` or `main.py` (P2-S018, confirmed).
- **Actual behaviour and effective value:** FACT: the code-effective protocol of every entry on the committed wiring is
  "LIMIT_TRIPLE" (code default, no key; P2-S110); the strategy value has no effect (INTERPRETATION of P2-S018, confirmed by the
  search). FACT: OP L961 does not branch on intent, so OP9's "determined by intent" describes no code: a DELIVERY intent takes the
  same protocol (P2-S015, P2-S020). FACT: the trade row stores the default (OP L1006), not the strategy's declared value.
  Production-effective protocol: UNKNOWN / NOT ESTABLISHED (A10-U-06; the legacy counts 423/423, 478/478 and 805/805 are legacy
  statements, HISTORICAL, not runtime evidence here). Consequences recorded at the interface: the CO protocol's entry, its CO
  cancel variety (AS-09), the CO product/variety row (AS-06) and the smart-target registration gated on CO_PLUS_TGT (OP L2204 to
  L2208; A04 RL-04's A10 side; A11's) are not reached under this wiring.
- **Evidence:** P2-S011 to P2-S021, P2-S110, P2-S123; P1-S055; the code and source lines above.
- **Result and classification:** ISSUE. FACT (the wiring and the absent reader); HISTORICAL (the sources); INTERPRETATION (no
  effect of the strategy field). Basis: the sources conflict — group (1) intends per-strategy selection with CO as default; group
  (2) intends LIMIT_TRIPLE as the default with per-strategy selection deferred — and no later-dated source names and replaces the
  other in a way that settles it (the 05-Jul and integrity audits are findings records that call the half-state the risk and leave
  the choice open); the code resolves the conflict one way (group (2)), while the schema keeps validating a required field that
  no placement code reads. Part (ii): OP9's "determined by intent" against an assignment with no intent test (documentation
  against code). KNOWN DEFECT considered and not given: (a) fails — no mechanism reads the strategy's protocol (an absence, not a
  failing mechanism).
- **Severity or impact where established:** none stated: every entry is placed and protected by the LIMIT protocol's path, which
  is the path the code exercises; the size of any difference against a CO entry is not established (CO broker behaviour,
  A10-U-11).
- **Owner:** A10 (the selection, OP L961, and the absent reader); A02 (the field's definition, A02 T-14 unchanged); A07 (the
  field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the adapter, OA-22 unchanged); A11 (the smart-target
  registration, RL-04's A10 side).
- **Cross-reference:** A10-AP-03; A10-U-06 (AS-14 point 1); A04 OA-22 (CO activation part), A04 RL-04 (consequence), A04 PR-09
  (AS-06); A02 T-14, A07 XS-19 (cited, not allocated here).
- **Rama:** OPEN FOR RAMA for the treatment (which protocol was intended for the strategies and whether the field was meant to
  be read); not needed to classify (the conflict is recorded). Draft question AS.8 Q1.

##### AS-02 — Exceptions that are not `BrokerError` subclasses (an unknown protocol's `ValueError`, the limiter's `RateLimitAbortedError`, a raising kill-switch check or margin-cache call) leave `place()` with no failure handling: trade status unchanged (PENDING), the placer's release not run, no cancel, no alert from `place()`

- **Area and flow:** the submission loop, OP L1319 to L1475: the kill-switch check before the `try` (L1335), the engine call
  (L1345 to L1356), the four handlers (L1358, L1403, L1433, L1466), the `invalidate_margin_cache` call inside handler 1 (L1374 to
  L1375); no enclosing `try` around the loop; the caller (A06) at the interface.
- **Issue category:** Failure handling; Intended against actual; Flow and state.
- **Intended behaviour and source (HISTORICAL):** (1) LD OP-LM2 L648 to L667 (locked 2026-04-16): "Every path in
  OrderPlacer.place() that cannot complete order placement MUST call fund_manager.release(reservation_id, reason) before
  returning or raising"; rationale: "Any missed release leaks margin from the capital model permanently (within the session).
  There is no background process to reclaim leaked reservations"; its "Covers" list names BrokerError, soft failure and the
  OP-LM1 abort. (2) OP7 (OP L28 to L29): "On entry placement failure: set trade=FAILED, release reservation, cancel any partially
  placed orders best-effort". (3) The H-10 comment, OP L1477 to L1491: an exception that is "not a BrokerError" means
  "_handle_placement_failure never runs -> the trade stays PENDING and the fund-manager reservation is leaked for the session"; it
  routes its own case (a `None` result) through the handler so that "No AttributeError path remains". (4) FEE2 (FEE L12 to L14):
  "Unknown protocol → ValueError at execute() time" (the raise itself is intended). (5) `RateLimitAbortedError`'s docstring
  (`core/exceptions.py` L284 to L298): an abort "because the shutdown event was set", "INFO (not WARN/ERROR): shutdown is an
  expected operation, not a failure"; it states nothing about a placement in progress. No source intends a non-`BrokerError`
  exit from `place()` to skip the placer's cleanup.
- **Actual code path:** OP L1319 to L1475 (handlers catch `OrderRejectedError`, `BrokerRateLimit429Error`, `BrokerTimeoutError`,
  `BrokerError` only; every one a `BrokerError` subclass, `core/exceptions.py` L158 to L281); `RateLimitAbortedError` subclasses
  `TradingSystemError`, not `BrokerError` (L284); FEE L99 to L103 (the `ValueError`); ZA docstring L539 to L545 lists `ValueError`
  among the raises (A04's).
- **Actual behaviour and effective value:** FACT: any non-`BrokerError` exception raised in the loop — from the engine, a
  protocol, the adapter, the pre-`try` kill-switch call or the margin-cache call — propagates out of `place()` with no handler, so
  `_handle_placement_failure` does not run: the trade keeps PENDING (or PENDING_FILL if the L1065 write failed), the placer's
  release is not called, nothing is cancelled and `place()` sends no alert (P2-S054, P2-M04, P2-M07). FACT (interface; A06's):
  the caller's outer handler marks the signal PLACEMENT_FAILED and releases a reservation when its local id is set (A04 CS-05;
  P1-S013 to P1-S015); the trade row is not changed by the caller. INTERPRETATION: on the committed wiring the unknown-protocol
  `ValueError` cannot arise (the default is a valid name; latent); the limiter abort can arise only if a shutdown overlaps a
  placement waiting for an `order` token, whose sequencing is A01's (A01 C14) and A06's (PQ-02); whether the kill-switch check or
  the cache call can raise, or the adapter can raise a non-`BrokerError` after submission, is UNKNOWN / NOT ESTABLISHED
  (A10-U-09). `place()` contains no shutdown check of its own (P1-S049 list; A06 PQ-02's A10 side).
- **Evidence:** P2-S054, P2-S124, P2-M04, P2-M07; P2-S067 (route table row "Non-BrokerError"); the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION (reachability). Basis: OP-LM2's "every path" and the
  H-10 comment intend that no exit from `place()` skips the cleanup; the handler set covers `BrokerError` subclasses only.
  KNOWN DEFECT considered and not given: (a) holds (the loop's handlers and `_handle_placement_failure` are the mechanism for
  placement failures); (b) holds (by Python's `except` semantics no clause on the path matches a non-`BrokerError`, so the cleanup
  is skipped for certain whenever such an exception is raised); (c) not established: the case OP-LM2 says it handles ("every
  path") can arise under the documented set-up only through the limiter abort in a shutdown (sequencing A01's and A06's, not
  established) or through calls whose raising is not established; the unknown-protocol case needs a non-committed constructor
  value; (d) holds (OP-LM2, OP7 and the H-10 comment are contradicted; no source intends the skip) — consistent with A04 CS-05's
  own test (its (c) not shown).
- **Severity or impact where established:** not established: the reservation may still be released by the caller (A06); the
  trade row stays PENDING with no orders row, matched by the orphaned-PENDING query whose readers are detect-only or unwired
  (P5-S051; A12's).
- **Owner:** A10 (the handler set); A06 (the caller's release, PQ-02 and EV-05 unchanged); A01 (shutdown sequencing, A01 C14
  unchanged); A04 (the adapter's raises, CS-05 and OA-18 unchanged); A13 (the kill-switch call).
- **Cross-reference:** A10-AP-13; A10-U-09 (AS-14 point 4); A04 CS-05, A06 PQ-02 (A10 side here); AS-08 (the handler); A10-AP-02
  (part AE: reservation ownership).
- **Rama:** not needed to classify.

##### AS-03 — The submission loop's own texts: three in-code comments still claim protocol-side cancels that neither protocol performs; OP-BL19a and the configuration comment call the loop "429-only" while FIX-072 adds a 16388 retry on the same budget; OP-BL19c's "optional hard_kill" (with MATCH parts: the 16388 retry added by a source that names the loop; the shared budget named and accepted by H-10)

- **Area and flow:** OP L1307 to L1319 (the loop and its comment), L1320 to L1334 (A-3 comment), L1358 to L1432 (handlers 1
  and 2), L1466 to L1475 (handler 4 and its comment), L1477 to L1501 (H-10); the module docstring OP-BL19a to OP-BL19d (OP L88 to
  L113); `config/broker_limits.yaml` L38.
- **Issue category:** Intended against actual (documentation against code); Consistency across components.
- **Intended behaviour and source (HISTORICAL):** OPL3 (LIM L32 to L33): "execute() failure: raise immediately; no cleanup needed
  (nothing else placed)"; the protocols' class docstrings (CO L73 to L75 FIX-016; LIM L148 to L150): `execute` places the entry
  only; OP-BL19d's note (OP L106 to L113, "[EXAMPLE SUPERSEDED 2026-07-22, doc-only]"): the "LimitTriple cancels ENTRY on SL fail"
  example "predates OP-NS1"; "The duplicate-safety CLAIM still holds — a 429 raises pre-placement". OP-BL19a (OP L89 to L93,
  locked 2026-04-19): the loop is "scoped ONLY to BrokerRateLimit429Error"; `config/broker_limits.yaml` L38: "OrderPlacer retry
  cap for 429-only failures". FIX-072 (OP L1314 to L1315): "Also retry once on 16388 (insufficient margin)". H-10 (OP L1477 to
  L1491): the 16388 branch is "borrowing an iteration of the SHARED 429 attempt budget"; a first 16388 on the final attempt is
  failed "without the (best-effort) fresh-margin retry", which "is safe". OP-BL19c (OP L98 to L101): on exhaustion "FAILED +
  release + optional hard_kill -- identical to any other BrokerError"; OP-BL8e (OP L77 to L81, same date): "hard_kill ONLY fires
  when DB persist fails AFTER broker accepted orders". M21 OP8 (L90 to L98): "Place is NOT auto-retried (audit explicit:
  place_order is non-idempotent)".
- **Actual code path:** OP L1307 to L1313, L1327 to L1329, L1467 to L1471 (the three comments); L1316 to L1319 (one budget,
  `range(max_placer_retries + 1)`); L1361 to L1377 (16388 retry: `continue`); L1403 to L1432 (429 retry, no sleep); L1404 to
  L1419, L1466 to L1475 (no `hard_kill` on any loop route; the only `hard_kill` is L1545); CO L91 to L165 and LIM L171 to L248
  (one `place_order` each, no cancel).
- **Actual behaviour and effective value:** FACT: neither protocol `execute` cancels anything (each places one order), so the
  comments at L1307 to L1309 ("the protocol has already cancelled any legs it placed"), L1327 to L1329 ("BL-19 already cancelled the
  prior attempt's legs") and L1467 to L1471 ("The protocol's own cleanup already cancelled any in-flight legs") describe no code
  (P2-S055, P2-M03). FACT: the loop also re-executes once on a 16388 rejection; 16388 and 429 retries share one budget of
  `max_placer_retries + 1` executions (committed 3, so up to 4), and a first 16388 on the last iteration ends the loop with no
  result, which H-10 routes to FAILED (P2-S056). FACT: no loop route calls `hard_kill` (P2-M02 (b)). Duplicate-safety of the
  retries rests on the premise that a 429 or a 16388 answer means no broker order was created (P2-S102); that premise is broker
  behaviour, UNKNOWN / NOT ESTABLISHED (A10-U-08).
- **Evidence:** P2-S055, P2-S056, P2-S101, P2-S102, P2-S125, P2-M02, P2-M03; the lines above.
- **Result and classification:** ISSUE (minor), with MATCH parts. FACT; HISTORICAL. ISSUE parts: (i) the three cancel comments
  against OPL3, the protocols' FIX-016 / OP-NS1 texts and OP-BL19d's own superseded note (documentation against code; the note of
  2026-07-22 updated the docstring but not the comments); (ii) OP-BL19a's "ONLY" and the configuration comment's "429-only" against
  the code's 16388 retry (not updated after FIX-072); (iii) OP-BL19c's "optional hard_kill" against OP-BL8e of the same date, which
  the code follows (same-date conflict resolved one way). MATCH parts: the 16388 retry itself (FIX-072's comment names the loop,
  "Also retry once", so the later source extends OP-BL19a: MATCH with a recorded conflict); the shared budget and its starved
  case (H-10 names FIX-072's case and accepts failing without the retry: MATCH with a recorded conflict); the 429 retry without a
  sleep (OP-BL19b; AS-22); the retry policy against M21 OP8 ("NOT auto-retried"), which OP-BL19d's duplicate-safety rationale and
  H-10's "16388 == order REJECTED ... NO open position" address (later sources; MATCH with a recorded conflict, the premise
  UNKNOWN, A10-U-08). Basis of "minor": the texts change no admission decision, size, capital figure or stored status — the code
  places one order per execution and the routes' outcomes are those of the code (P2-S067 table). The comparison of OP-LM2 with
  the timeout route (P2-M02 (c)) is A10-AP-24's subject (part AX); it is not counted here. KNOWN DEFECT not considered (wording
  and design texts; no failing mechanism).
- **Severity or impact where established:** minor, basis above.
- **Owner:** A10.
- **Cross-reference:** A10-AP-14; A10-U-08 (AS-14 point 2); AS-22 (the 429 loop), AS-13 (the 16388 branch); A04 OA-07 (who repeats;
  AS-22).
- **Rama:** not needed.

##### AS-04 — The EntryEngine soft-failure contract (EE2, EE3, OPC4, OP-BL8f, `rejection_reason`) against code in which no `execute` returns `success=False`; the soft-failure branch in `place()` is unreachable (with a MATCH part: FIX-016 replaces the CO soft-failure path)

- **Area and flow:** `EntryResult` (EE L37 to L71), the abstract and concrete `execute` (EE L85 to L119; FEE L72 to L119; CO
  L91 to L165; LIM L171 to L248); the soft-failure branch in `place()` (OP L1503 to L1521).
- **Issue category:** Intended against actual (documentation against code); Flow and state (unreachable branch).
- **Intended behaviour and source (HISTORICAL):** EE3 (EE L16 to L18): "Returns EntryResult(success=False) only for soft
  rejections (e.g. invalid params that don't warrant an exception)"; EE L55: `rejection_reason` "Non-empty string on soft
  failure"; EE2 (L12 to L15) and the attribute text L48 to L49: "tgt is empty if TGT was not placed"; OPC4 (CO L30 to L35): "If TGT
  fails after CO ... return success=False surfacing the CO broker_order_id"; OP-BL8f (OP L82 to L86) and the branch comment (OP
  L1504 to L1506): the soft failure "CoPlusTgt: CO live, TGT dead"; LD OP-LM3 L687 to L688 ("CO_PLUS_TGT TGT: soft success"). Later
  source: FIX-016 (CO L73 to L75, L106 to L110: "Phase 1: execute() places CO entry only ... TGT is NOT placed here"); the test
  docstring `tests/unit/test_order_placer.py` L2809 to L2815 (a stated expectation, read as a document): "Pre-FIX-016: TGT failure
  during execute() → cancel CO (OP-BL8f). Post-FIX-016: execute() places CO only, always succeeds or raises".
- **Actual code path:** the only `EntryResult` constructions are CO L156 and LIM L239, both `success=True` with no
  `rejection_reason` (P2-S008, P2-S010); `__post_init__` refuses `success=True` without an entry broker id or protocol (EE L67
  to L71); OP L1503 to L1521 (the branch; `symbol` not passed to the handler).
- **Actual behaviour and effective value:** FACT: every non-raising path of both protocols returns success; nothing validates
  parameters softly (P2-S044); INTERPRETATION: the branch at OP L1503 is unreachable with the baseline protocols (P2-S057).
- **Evidence:** P2-S002 to P2-S010, P2-S031, P2-S057, P2-S126; the lines above.
- **Result and classification:** ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION (reachability). MATCH part:
  the absence of a CO soft failure is what FIX-016 and the test docstring, the later sources, state (they name OP-BL8f and replace
  it). ISSUE part: EE3, the `rejection_reason` text, OPC4 in the CO module docstring, OP-BL8f and the branch comment still describe
  the replaced contract, and the unreachable branch is kept (documentation against code). Basis of "minor": no admission decision,
  size, capital figure or stored status changes — the branch never runs. KNOWN DEFECT not considered (no failing mechanism).
- **Severity or impact where established:** minor, basis above.
- **Owner:** A10.
- **Cross-reference:** A10-AP-15; AS-08 (the soft route's omitted symbol, part (v)); AS-16 (`__post_init__`, MATCH).
- **Rama:** not needed.

##### AS-05 — The abstract `execute` signature lacks `order_protocol` and `entry_order_type`, and the placer depends on the concrete engine and on the protocol name, against EE's "protocol-agnostic" interface; the CO protocol ignores `entry_order_type`, so a MARKET request would be sent as an SL-type cover order at the entry estimate (latent)

- **Area and flow:** EE L85 to L98 (abstract signature) → FEE L72 to L86 (adds `order_protocol`, `entry_order_type`) → CO L91 to
  L103 / LIM L171 to L183 (add `entry_order_type`); OP L564 (`entry_engine: FullEntryEngine`), OP L1354 to L1355, L1625, L1738
  (protocol passed and read); the retest route's `entry_order_type="MARKET"` (P1-S023; route not constructed at the committed
  `wait_for_retest_enabled: false`, P1-S021).
- **Issue category:** Intended against actual (design text against code); Consistency across components; Weakness (silent
  conversion, latent).
- **Intended behaviour and source (HISTORICAL):** EE L6 to L8: "Defines the interface that FullEntryEngine (and future
  ScalingEntryEngine) must implement. Callers depend only on this interface, not the concrete implementation"; EE4 (L19 to L20):
  "Protocol-agnostic interface: callers don't know whether CO or LIMIT_TRIPLE is used underneath". For the MARKET entry: OP L888
  and LIM L183 (SNR-V2: "MARKET" for the WAIT_FOR_RETEST confirm entry) and LIM L207 to L209 (the fill "lands at LTP"); for the
  CO: CO L103 ("accepted for engine symmetry; CO ignores it (CO entry is always order_type="SL")"), OPC2 (CO L27): "CO uses
  variety="co", order_type="SL"".
- **Actual code path:** EE L85 to L98; FEE L84 to L85, L114 to L119; CO L103, L122 to L133 (`order_type="SL"`, `price=entry_price`);
  LIM L183, L210 to L219; OP L564, L1345 to L1356, L1596, L1625, L1738.
- **Actual behaviour and effective value:** FACT: the abstract contract has nine parameters; the concrete engine and both protocols
  add parameters the abstract one lacks (P2-S005, P2-S006); the placer is typed to the concrete engine, passes the protocol name
  and branches on the protocol name in the result and, after a fill, in the handoff (P5-S001 to P5-S006, AL's subject). FACT: the
  CO `execute` accepts `entry_order_type` and does not read it (P2-S025). INTERPRETATION: a MARKET request routed to the CO protocol
  would be sent as an SL-type CO with `price=entry_price` (the retest path's estimate) and `trigger_price=sl_price`; at the committed
  wiring neither the CO protocol (AS-01) nor the retest route (P1-S021) is reached, so the conversion is latent.
- **Evidence:** P2-S005, P2-S006, P2-S025, P2-S027, P2-S127; the lines above.
- **Result and classification:** ISSUE (minor, with a latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): EE's stated
  interface (callers depend only on it; protocol-agnostic) against a caller bound to the concrete engine and to the protocol
  name (design text against code). Part (ii), latent: the SNR-V2 texts intend a MARKET entry filling at the LTP, while the CO's own
  comment intends that CO ignores the order type; the two meet only if the retest route and the CO protocol are both active, and
  then a MARKET request would be sent silently as an SL-type CO (a conflict the code resolves one way, unwarned). Basis of "minor"
  (part (i)): no admission decision, size, capital figure or stored status changes at the committed values. KNOWN DEFECT
  considered for part (ii) and not given: (a) holds (the CO's fixed `order_type="SL"`); (b) holds (the parameter is never read,
  so the conversion is certain whenever the case occurs); (c) fails (the case needs the CO protocol, which no committed wiring
  selects, together with the retest route, which the committed configuration does not construct); (d) fails (the CO comment
  intends exactly this). Part (i): not considered (design text).
- **Severity or impact where established:** minor for part (i), basis above; part (ii) latent.
- **Owner:** A10.
- **Cross-reference:** A10-AP-16; AS-01; AS-15 (the MARKET entry at the LIMIT protocol); A08 RT-32 (AS-15).
- **Rama:** not needed.

##### AS-06 — The entry `orders` row: no price or trigger price, order type "LIMIT" for a MARKET entry, first status 'PENDING' written after the broker accepted the order (against the write vocabulary in which PENDING precedes submission); with MATCH parts (the product from OrderPlacer's resolver, the leg "ENTRY" for a CO entry as the CO reader filters, `placed_at` after the broker's return)

- **Area and flow:** `_persist_entry_orders` (OP L4637 to L4706) → `OrderInsertSpec` (OM L66 to L83) → `insert_orders_atomic`
  (OM L339 to L391), after the engine returned (OP L1524 to L1526); the reader `get_co_entry_order_for_trade` (`core/state_store.py`
  L2216 to L2230, A03's) at the interface.
- **Issue category:** Intended against actual; Consistency across components (stored row against the order sent); Flow and state.
- **Intended behaviour and source (HISTORICAL):** `core/schema.sql` L325 ("Order parameters as sent to broker"), L331 (`price`:
  "LIMIT price; null for MARKET"), L332 (`trigger_price`: "SL/SL-M trigger; null for LIMIT/MARKET"), L327 (`order_type`:
  "LIMIT/MARKET/SL-M/SL"), L320 to L322 (`leg` ... "O2 (v25): CO = CO-bracket entry leg (order_protocol_co)"), L335 to L342
  (`status`: "OSM STATES ... OrderStateMachine.STATES is the write vocabulary"); `broker/order_state_machine.py` L9 to L13 and
  L101 to L102 (A04's): PENDING → SUBMITTED on a successful submission; ZA7 (ZA L22 to L23): "registers with state_machine in
  PENDING. Success -> SUBMITTED"; PlacedOrder.status "SUBMITTED" (ZA L150); M21 OP5 (L54 to L68): the orders row written with
  status PENDING before the adapter call and updated to SUBMITTED on success. For the product: OP L4658 (HIGH #7: "product code
  must come from injected resolver; no hardcoded fallback"). For the CO leg: ST14 (`core/state_store.py` L2220 to L2224): "Return
  the CO ENTRY order row ... Filters: leg='ENTRY' AND variety='co'". For `placed_at`: M21 OP5 step 6 (`placed_at=now_ist()` after
  the adapter's success).
- **Actual code path:** OP L4661 (product), L4662 (variety), L4666 to L4675 (the ENTRY spec: no `price`, no `trigger_price`,
  `order_type="SL"` for CO_PLUS_TGT else "LIMIT", leg "ENTRY"); OM L360 (`now`), L377 ('PENDING'), L387 to L388 (NULL unless > 0);
  LIM L210 to L216 (MARKET sent at price 0.0).
- **Actual behaviour and effective value:** FACT (P2-S087 to P2-S090, P2-M06, confirmed): (i) the entry row's `price` and
  `trigger_price` are NULL for every entry, including the LIMIT price sent (committed wiring: every entry); (ii) its `order_type`
  is "LIMIT" whenever the result's protocol is LIMIT_TRIPLE, so a MARKET entry (retest route; not constructed at the committed
  configuration) is stored as "LIMIT"; (iii) its first status is 'PENDING', written after the adapter returned a broker id, while
  by the adapter's own contract (ZA7) the same order is SUBMITTED; A10 does not read `PlacedOrder.status` (P2-S098); the status is next
  written by OrderManager's OrderStatusChanged handler from the monitor's polls (P2-S081; A04's). FACT: (iv) the product is
  `product_resolver.resolve(intent)`, not `PlacedOrder.product` (P2-S089); at the file values (`force_intraday_only: false`) the
  adapter resolves the same intent with the same map (A04 PR-08, FACT recorded there), and even with the coercion on, strategy
  entries are not affected (PR-08's corrected reading); (v) a CO entry would be stored with leg "ENTRY", variety "co" and the
  resolver's product for the strategy's intent ("MIS" or "CNC"), as sent (A04 PR-09; latent, AS-01); (vi) `placed_at` is the
  insert time after the broker's return (P2-S090).
- **Evidence:** P2-S080, P2-S085 to P2-S090, P2-M06, P2-S098, P2-S128; A04 PR-08 and PR-09 (FACT as recorded there); the lines
  above.
- **Result and classification:** ISSUE, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) the row does not
  record the price or trigger sent, against the schema's "Order parameters as sent to broker" (intended against actual; A03 H-10
  item 9's A10 side); (ii) "LIMIT" stored for a MARKET entry, against the schema's order-type list and the SNR-V2 MARKET intent
  (latent: the retest route is not constructed at the committed configuration); (iii) 'PENDING' written after acceptance, against
  the write vocabulary the schema names, in which PENDING precedes submission and SUBMITTED follows success (ZA7, the state
  machine; M21 wrote PENDING before the call and SUBMITTED after) — the row's first status names a stage the order has passed.
  MATCH parts: (iv) the product from the injected resolver, as HIGH #7 states (and equal to the sent product at the file values,
  per A04 PR-08); (v) leg "ENTRY" with variety "co" for a CO entry, as ST14's reader filters (the schema's O2 comment naming a
  "CO" leg is A03 H-10's comment side, latent here); (vi) `placed_at` taken after the broker's success, as M21 OP5 places it.
  KNOWN DEFECT not considered for (i) and (iii) (field and status choices; no failing mechanism); considered for (ii) and not given:
  (a) holds (the protocol-keyed `order_type` expression), (b) holds (MARKET is stored as "LIMIT" for certain), (c) fails (the
  retest route is not constructed under the committed configuration), (d) holds.
- **Severity or impact where established:** not established: which readers use the entry row's `price`, `order_type` or first
  status is outside A10 (A12, A15); the stored status differs from the adapter's until the monitor's first update.
- **Owner:** A10 (the specs it builds); A03 (the schema comments, H-10 unchanged; the DDL); A04 (the adapter's product and
  status; PR-08 and PR-09 unchanged).
- **Cross-reference:** A10-AP-17; A10-U-12 and A10-U-14 (AS-14 points 7 and 9); A03 H-10, A04 PR-08, A04 PR-09 (A10 side here);
  AS-24 (atomicity, H-02); AS-15 (the MARKET entry).
- **Rama:** not needed.

##### AS-07 — The only durable record before submission is the trades row: the entry `orders` row is written only after the broker answers, so on every placement there is a window, and on four failure routes a path, in which a broker order can exist with no local `orders` row; the code's own text calls that state undetectable by the reconciler (with MATCH parts: the trades row before any broker call; the post-acceptance atomic persist as BL-8 designs it)

- **Area and flow:** the write order of `place()`: trades INSERT (OP L996), signals link (L1028), trades PENDING (L1065), broker
  submission (L1345 to L1356), orders INSERT (L1525 → L4706), fill map and `track` (L1588 to L1621); the timeout, persist-failure
  and retry routes.
- **Issue category:** Flow and state (durability); Failure handling; Weakness.
- **Intended behaviour and source (HISTORICAL):** OP4 (OP L21 to L23): "DB row created before any broker call"; OP-BL8a and
  OP-BL8b (OP L55 to L67, locked 2026-04-19): `_persist_entry_orders` atomic, after the broker accepted the orders; on its failure
  "cancels every broker order it placed ... then fires kill_switch.hard_kill (capital tracking has broken: orders live at broker,
  no DB rows)"; the place() comment OP L1527 to L1531: "orders live, no DB rows ... a capital-tracking breakdown the reconciler
  cannot detect (no DB rows to compare against)"; BL-8's "reconciler is a backstop, not a primary recovery mechanism" (OP L60 to
  L61); OMgr3 (OM L14 to L16): "broker_order_id is the PK for the orders table (schema v4)". Earlier design: M21 OP5 steps 3 to 7
  (L58 to L72): an orders row written with PENDING before the adapter call, updated after (replaced, as INTERPRETATION, by OMgr3's
  broker-id key, which cannot exist before submission, and by BL-8's post-acceptance persist). M21 OP8 (L93 to L96): "If placer
  raises mid-dispatch ... The orders table row exists. Reconciler ... resolves ambiguous state". No later source states a durable
  record of the broker order before or during submission.
- **Actual code path:** OP L996, L1028, L1065, L1345 to L1356, L1433 to L1465 (timeout: no orders row), L1524 to L1561 (persist
  failure), L1588 to L1621; OM L208 to L262 (the trades row has no broker-id column; P2-S091).
- **Actual behaviour and effective value:** FACT (P2-S091 to P2-S093, with the check's additions): a broker order can exist with no
  local orders row (a) between the broker's acceptance and the INSERT on every successful placement; (b) on the timeout route
  (no orders row is ever written by `place()`; the recovery queue's reader is unwired, A10-AP-24, part AX); (c) after a persist
  failure whose cancel also failed (CRITICAL `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED`; `hard_kill`, AS-23); (d) if the adapter
  submitted an order and then raised, or returned an empty broker id (A04's; A10-U-09); (e) for a non-`BrokerError` raised after
  submission (AS-02); (f) on a 429 or 16388 retry, if the earlier attempt had in fact created an order (premise UNKNOWN, A10-U-08),
  since only the final result is persisted. FACT: A10 writes no orders row claiming a submission without a broker call (P2-S093
  (c)). FACT: the trades row exists before any broker call (OP L996) and carries no broker id. The delivery checks that need the
  CNC ENTRY row (A09 RE-03) therefore cannot see an entry in window (a) (FACT at the interface; A09's subject).
- **Evidence:** P2-S086, P2-S091 to P2-S093, P2-S129; P2 CHECK note on P2-S092 ((f) and the resolver nuance); the lines above.
- **Result and classification:** ISSUE, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. MATCH parts: the trades row before
  any broker call (OP4); the post-acceptance atomic persist with cancel, FAILED, release and `hard_kill` on its failure (OP-BL8a,
  OP-BL8b; AS-23, AS-24); the design change from M21's pre-submission orders row to the broker-id key (OMgr3) is a later source
  replacing the earlier (INTERPRETATION; recorded conflict). ISSUE part: intent for a durable record of the broker order before
  or during submission is not established, but the code's own text (OP L1527 to L1531; OP-BL8b) states that "orders live, no DB
  rows" is a capital-tracking breakdown "the reconciler cannot detect", and the code leaves exactly that state in window (a) on a
  crash, on route (b) by design, and on routes (c) to (f) (a weakness the code demonstrates, Document 04 section 5.3). KNOWN DEFECT
  considered and not given: (a) fails for the crash window and route (f) (no mechanism records the order before the INSERT);
  route (b) is A10-AP-24's (part AX); routes (d) and (e) rest on adapter behaviour not established ((c) not established).
- **Severity or impact where established:** not established (every case's occurrence is UNKNOWN / NOT ESTABLISHED, A10-U-10).
- **Owner:** A10 (the write order); A12 (orphan detection and recovery, interface); A04 (the adapter's answers); A09 (RE-03's
  delivery checks, unchanged).
- **Cross-reference:** A10-AP-18; A10-U-08, A10-U-10 (AS-14 points 2 and 5); A09 RE-03 (A10 side here); AS-02, AS-23, AS-24;
  A10-AP-24 (part AX).
- **Rama:** not needed to classify.

##### AS-08 — `_handle_placement_failure`: the "ORDER REJECTED" alert runs before the broker cancel, against the docstring's "Cancellation is first"; the alert is titled "ORDER REJECTED" for every final status and reads "unknown" on five routes; the cancel's outcome is not fed back and no orders-row state is moved, against the adapter's statement that the transition is the caller's (with MATCH parts: cancel, then status, then release, as OP-BL8c orders them; release whatever the cancel outcome, as OP-BL8d intends; the MIS-block record by the broker's phrase; the REJECTED status for a second 16388)

- **Area and flow:** OP L4391 to L4466 (the six steps), its fifteen call sites (P2-S074: six before the loop, nine in
  and after it; the soft, persist and registration routes pass broker ids), `_cancel_broker_orders` (L4576 to L4635);
  `core/mis_blocklist.py` L33 to L55 (A12's module; the matcher read at the call); the notifier (A14's) at the interface.
- **Issue category:** Failure handling; Intended against actual; Consistency across components (alert texts).
- **Intended behaviour and source (HISTORICAL):** the docstring (OP L4402 to L4408): "cancel any live broker orders, mark trade
  as final_status (default FAILED), release capital reservation. Each step is best-effort with its own try/except. Cancellation is
  first because once we've decided to roll back, leaving live orders at the broker is the worst outcome"; OP-BL8c (OP L68 to L71,
  2026-04-19): `_cancel_broker_orders` "before the existing FAILED+release flow"; OP-BL8d (L72 to L76) and the method's docstring
  (OP L4581 to L4589): "Never raises; cleanup must reach the FAILED+release stage regardless of cancel outcome"; LD OP-LM2 (L650 to
  L658): log, FAILED, release; OP7 (OP L28 to L29): "set trade=FAILED, release reservation, cancel any partially placed orders
  best-effort"; FIX-129 (OP L4418 to L4420, L4399): "sends Telegram WARNING when an order is rejected", `symbol` "for Telegram alert
  body"; FIX-072 (OP L4414 to L4416): REJECTED "for known rejection scenarios like 16388"; ZA's `cancel_order` docstring (ZA L1026
  to L1030, A04's): "State machine transition is the CALLER's responsibility after inspecting the result"; for the MIS record:
  `core/mis_blocklist.py` L5 to L19, L33 to L35 (the broker's literal phrase, "Case-insensitive substring match"), OP L4456 to
  L4461 and `main.py` L3052 to L3054 (the placer records "broker MIS-blocks"); the notifier's own design LD TG6 (L1936 to L1945,
  A14's): a POST with a timeout, a 429 sleep of up to 5 s and retries on 5xx.
- **Actual code path:** OP L4422 (log), L4425 to L4437 (alert), L4440 to L4445 (cancel), L4447 to L4450 (status), L4451 to L4454
  (release, return ignored), L4462 to L4466 (MIS record); L4607 to L4635 (no state transition, no result returned); call sites
  OP L1030, L1254 (P1 range, no symbol), L1517, L1539, L1727 (no symbol).
- **Actual behaviour and effective value:** FACT (P2-S068 to P2-S073, P2-M01, P2-M05, confirmed): the alert precedes the cancel;
  the alert title is "ORDER REJECTED" for FAILED, REJECTED, REJECTED_PRICE_DRIFT and CANCELLED alike (the persist failure, the
  registration failure, the kill-switch decline and the exhausted 429 included); five routes pass no symbol, so the title reads
  "unknown" and the MIS step is skipped; none of those five can carry a broker rejection text (link and drift failures, the
  unreachable soft route, a database or monitor exception) (INTERPRETATION from the routes, P2-S070); the release runs whatever
  the cancel outcome; no orders-row status is changed, so on the registration route the inserted 'PENDING' row stays beside a
  FAILED trade (P2-S093 corrected); `signal_id` is accepted and unused. INTERPRETATION: if `notifier.send` follows TG6
  synchronously, the cancel on the three routes that pass broker ids can wait for its timeouts and retries; the notifier's
  behaviour is A14's (A10-U-13).
- **Evidence:** P2-S068 to P2-S077, P2-S130, P2-M01, P2-M05, P2-M07; P1-M03; the lines above.
- **Result and classification:** ISSUE, with MATCH and UNKNOWN parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) alert
  before cancel against the docstring's "Cancellation is first" and its reason (intended against actual); (ii) "ORDER REJECTED" for
  every final status against FIX-129's "when an order is rejected" (alert text); (iii) "unknown" in the title on five routes
  against FIX-129's `symbol` "for Telegram alert body" (two of the five call sites, L1030 and L1254, are in part AE's range;
  their call-site facts are P1's, the handler's default is counted here); (iv) no orders-row transition after the cancel, against
  the adapter's statement that the transition is the caller's (the registration route leaves a 'PENDING' row beside a FAILED
  trade). MATCH parts: the order cancel → status → release, as OP-BL8c (the later source, naming "the existing FAILED+release flow")
  sets it against OP7 and OP-LM2 (MATCH with a recorded conflict); the release whatever the cancel outcome (OP-BL8d, the method's
  docstring); the MIS record by the broker's literal phrase, case-insensitive, on routes that carry a symbol (the module's design;
  no broker-rejection route lacks the symbol); REJECTED for a second 16388 (FIX-072). UNKNOWN parts: whether the alert can delay
  the cancel (A10-U-13); `signal_id` unused (no source names a use; no weakness shown). Parts (ii) and (iii) are "minor" (alert
  wording: no admission decision, size, capital figure or stored status changes); parts (i) and (iv) carry no severity word ((i)
  could delay a cancel, not established; (iv) leaves a stored status). KNOWN DEFECT considered for (i) and not given: (a) holds (the
  step order), (b) fails (that the alert delays the cancel is not certain: it depends on the notifier, A14's); (ii) to (iv) not
  considered (texts; for (iv) no mechanism for the transition exists, (a) fails).
- **Severity or impact where established:** minor for (ii) and (iii), basis above; not established for (i) and (iv).
- **Owner:** A10 (the handler); A14 (the notifier's timing); A04 (the cancel contract); A12 (the MIS blocklist module; the
  reconciler as backstop for failed cancels); A06 (the caller's second release, EV-05 unchanged).
- **Cross-reference:** A10-AP-19; A10-U-13 (AS-14 point 8); A06 EV-05 (the handler's release step here; the two-release pattern in
  part AE's record for A10-AP-02); A07 XS-17 (A10 side: the MIS record, part (MATCH)); A09 RE-10 (AS-29); AS-04, AS-09, AS-23.
- **Rama:** not needed.

##### AS-09 — The entry-failure cancels reach the adapter through the protocols' private attributes by a duplicated lookup, beside the injected `self._adapter` that the comment says the placer does not hold, and they pass no variety, so a cover-order entry would be cancelled as "regular" (latent)

- **Area and flow:** `_cancel_broker_orders` (OP L4576 to L4635) and `_resolve_adapter` (L4568 to L4574) against `self._adapter`
  (L662, `main.py` L3081); the entry-failure routes that pass broker ids (soft, persist, registration).
- **Issue category:** Consistency across components; Weakness (latent variety).
- **Intended behaviour and source (HISTORICAL):** the H-3 comment in `place()` (OP L966 to L970): "No cross-module private attribute access -- FundManager.required_margin() encapsulates its leverage map internally";
  FIX-072 (OP L661 to L662): the injected broker adapter; the comment at OP L4590 to L4591: "The adapter lives on the protocol
  objects, not on OrderPlacer"; ZA `cancel_order` docstring (ZA L1031 to L1033, A04's): the variety parameter exists "so callers can
  cancel CO bracket orders (variety="co")", "Default stays "regular" for existing callers"; ZA17 (CO L132): cover orders have
  variety "co".
- **Actual code path:** OP L4592 to L4595 (inline lookup of `_engine._co._adapter`, else `_engine._limit._adapter`), L4609
  (`adapter.cancel_order(bid)`, no variety); `_cancel_oco_siblings` passes a variety (L4531; A11's).
- **Actual behaviour and effective value:** FACT (P2-S075 to P2-S077): the cancel reaches the adapter through private attributes;
  under `main.py`'s wiring the protocols and `self._adapter` hold the same instance (`main.py` L3015, L3019, L3081), so there is no
  behavioural difference (A04 CS-11, FACT recorded there); the comment at L4590 is stale since FIX-072 injected the adapter. FACT:
  no variety is passed, so a cancel is sent as "regular"; a CO entry is not reached under the committed wiring (AS-01), so the
  cover-order case is latent; the broker's answer to a "regular" cancel of a cover order is UNKNOWN / NOT ESTABLISHED (A10-U-11).
- **Evidence:** P2-S075 to P2-S077, P2-S131; A04 CS-11, OA-22; the lines above.
- **Result and classification:** ISSUE (minor, with a latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): two routes to one
  adapter, one through private attributes, against the file's own "No cross-module private attribute access" and with a stale
  comment (A04 CS-11's A10 side); "minor": no behavioural effect under `main.py`'s wiring (the same instance). Part (ii), latent:
  the cancel of a CO entry without `variety="co"`, against the adapter docstring's stated purpose of the parameter. KNOWN DEFECT
  considered for (ii) and not given: (a) holds (the cancel call), (b) not established (the broker's answer to a "regular" cancel of
  a CO order is outside the repository), (c) fails (no CO entry under the committed wiring); (i) not considered (no failing
  mechanism).
- **Severity or impact where established:** minor for (i); (ii) latent.
- **Owner:** A10 (the placer's holdings, comment and cancel arguments); A04 (the cancel's default, OA-22 unchanged; the injection
  contract, CS-11 unchanged).
- **Cross-reference:** A10-AP-20; A10-U-11 (AS-14 point 6); A04 CS-11, A04 OA-22 (cancel part) (A10 side here); AS-01; AS-08.
- **Rama:** not needed.

##### AS-10 — An entry whose broker id is returned but whose internal order id is empty is persisted, then silently left out of the fill map and the monitor: no error, no log (latent)

- **Area and flow:** the protocols' return (CO L156 to L165, LIM L239 to L248: `entry_internal_id` copied unchecked) →
  `_persist_entry_orders` (OP L4666: the row keyed by the broker id) → the registration block (OP L1588: both ids required).
- **Issue category:** Failure handling (silent skip); Flow and state; Weakness.
- **Intended behaviour and source (HISTORICAL):** EE L50 to L51: `entry_internal_id` is the "Internal ord_ ID for the entry order
  (used by order_monitor for fill tracking)"; OP5 (OP L24 to L25): "In-memory fill map: internal_order_id → {...}"; OP-AR1 (OP
  L163 to L169): per leg the fill-map insert "MUST happen BEFORE order_monitor.track()"; the block comment OP L1566: "Empty
  broker_order_id → skip (handles soft-fail legs gracefully)" (it names the broker id, not the internal id); ZA7 (ZA L22 to L23):
  "place_order calls new_order_id()" (the adapter always assigns one; PlacedOrder L142 "ord_<hex32>"); LD OP-LM3's rationale
  (L690 to L693): an order with "no recoverable broker reference" must not be tracked as success (the analogous case for the broker
  id). No source states the handling of an empty internal id.
- **Actual code path:** OP L1588 (`if result.entry_internal_id and result.entry_broker_order_id:`), with no `else`; CO L138, LIM
  L224 (only the broker id is tested).
- **Actual behaviour and effective value:** FACT (P2-S062): with an empty internal id and a non-empty broker id the entry is
  persisted ('PENDING' row), not inserted in the fill map, not tracked, and `place()` returns normally with the "ORDER PLACED"
  alert; nothing is logged about the skip. INTERPRETATION: such an entry's fills would produce no event for A10 and the trade
  would stay PENDING until another component acts (P3 / A12). Whether the adapter can return an empty internal id is A04's: by
  ZA7 it always assigns one (the case needs an adapter answer whose form the documented adapter does not produce).
- **Evidence:** P2-S029, P2-S041, P2-S060, P2-S062, P2-S098, P2-S133; the lines above.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. Basis: intent for the case is not established;
  the code itself demonstrates the weakness — a live, persisted entry dropped from fill tracking with no signal, where the
  comment's stated purpose of the skip is the soft-fail legs (empty broker id). KNOWN DEFECT considered and not given: (a) holds
  (the two-id condition), (b) holds (the skip is certain whenever the case occurs), (c) fails (the documented adapter always
  assigns an internal id, ZA7, so the case does not arise under the documented set-up), (d) holds.
- **Severity or impact where established:** latent; not established.
- **Owner:** A10 (the condition); A04 (the adapter's answer).
- **Cross-reference:** A10-AP-22; A10-U-09 (AS-14 point 4); AS-20 (OP-LM3); A04 OA-17 (AS-20).
- **Rama:** not needed.

##### AS-11 — The "ORDER PLACED" alert: sent on acceptance, as OP2's synchronous placement intends, but its body states a "Fill" price and marks the stop and the target as done when nothing has filled and no protective order exists (exits are deferred to the fill), and states the smart-target monitoring as active on configuration alone; the LIMIT protocol logs the entry price for a MARKET order sent at 0.0 (latent)

- **Area and flow:** OP L1733 to L1763 (success log and alert), `_format_order_placed_body` OP L844 to L869; LIM L230 to L237 (the
  "limit_triple.entry_placed" log); the notifier (A14's) at the interface.
- **Issue category:** Intended against actual (alert and log content against state); Consistency across components.
- **Intended behaviour and source (HISTORICAL):** OP2 (OP L15 to L16): "place() is synchronous: creates trade, places orders,
  registers with order_monitor, returns. Fill handling is async"; M21 OP7 (L88): "This module's job ends at successful dispatch";
  OP L633: "wiring for ORDER PLACED / TGT HIT / SL HIT"; OP-NS1 (OP L116 to L120) and LIM L5 to L8, L186 to L190: SL and TGT
  "DEFERRED to fill time"; the body's own labels ("Fill:", the tick marks after SL and TGT; OP L864 to L868); the 29-Jun body
  docstring (OP L854 to L858) and its test (`tests/unit/test_alert_direction_eod_29jun.py` L149 to L161, the direction line only);
  AUD05 L669 ("[HIGH] No SL trailing of any kind executes live, while config and alerts claim otherwise"), L695 ("Make the ORDER
  PLACED alert honest: derive `smart_on` from actual registration"), L705; IA26 L1269 to L1271 and L3915 ("STILL FALSE");
  `docs/MASTER_PENDING_01-Aug-2026.md` L1662 (item 9, "Alert fatigue / false-safety claims ("Smart TGT ACTIVE" ...)", its code half
  "NOT BUILT"). For the log: LIM L207 to L210 (a MARKET entry "passes price=0").
- **Actual code path:** OP L1743 to L1761: after persistence and registration, title "[<mode>] (check mark) ORDER PLACED —
  <symbol>", body from L864 to L868: "Direction", "Fill: Rs <entry_price> | Qty | <HH:MM> IST", "SL: Rs <sl_price> (tick) | TGT: Rs
  <tgt_price> (tick)", "Smart TGT monitoring: ACTIVE (FIXED mode)" when `smart_tgt_manager`, `smart_tgt_config` and
  `smart_tgt_config.enabled` are set (L1746 to L1750), else "disabled"; LIM L235 (`"price": entry_price`).
- **Actual behaviour and effective value:** FACT: the alert is sent when the adapter has accepted the entry and it has been
  persisted and registered, not on a fill (P2-S066). FACT (read here; P2-S066 left the body unstudied): the body labels the
  pre-fill entry price as "Fill" (for a MARKET entry, the estimate), and marks the stop and the target with tick marks although,
  at that point, no stop or target order exists (both are placed only after a fill, A11's) and the target shown is the signal-time
  target, which the fill handlers recompute from the fill price (P3A-S004 to P3A-S012); the smart-target line reads "ACTIVE" at the
  committed values (`smart_tgt.enabled: true`, manager wired, `main.py` L3071 to L3072) although the registration is gated on
  CO_PLUS_TGT (OP L2204 to L2208), which no entry takes (AS-01). FACT: the LIMIT log records `price` = `entry_price` even when a
  MARKET order was sent with price 0.0 (P2-S042); the retest route is not constructed at the committed configuration (latent).
- **Evidence:** P2-S042, P2-S065, P2-S066, P2-S134; P3A-S004 to P3A-S012 (cited); the lines above.
- **Result and classification:** ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing
  and title (sent at successful dispatch, "ORDER PLACED"), as OP2 and M21 OP7 intend. ISSUE parts: (i) "Fill" for an unfilled
  order, against the state; (ii) tick marks after SL and TGT before any protective order exists, against OP-NS1's deferral; (iii) "Smart TGT monitoring: ACTIVE" on configuration
  alone, against AUD05 L695 and IA26 (the configuration-consumption side of `smart_tgt.enabled` is A10-AP-04, part AX, and the
  registration gate is A10-AP-34, part AL; here only the alert text is counted); (iv) the LIMIT log's `price` for a MARKET order
  (latent). Basis of "minor": alert and log texts change no admission decision, size, capital figure or stored status. KNOWN DEFECT
  not considered (texts; no failing mechanism).
- **Severity or impact where established:** minor, basis above.
- **Owner:** A10 (the body and the log); A14 (delivery); A11 (the protective orders and the smart-target registration, unchanged).
- **Cross-reference:** A10-AP-23; A10-AP-04 (part AX), A10-AP-34 (part AL); AS-15 (the MARKET entry); A02 K-28 (cited).
- **Rama:** not needed.

##### AS-12 — The `_FillEntry` records `place()`'s local protocol, while the SL block and the completion log read the result's; they can differ only on a wiring with an empty OrderPlacer default (latent)

- **Area and flow:** OP L961 (local `order_protocol`) → FEE L93 (`order_protocol or self._default_protocol`) → the protocol's literal
  in `EntryResult` (CO L164, LIM L247) → OP L1596 (`_FillEntry.order_protocol` from the local value), L1006 (trade row from the
  local value), L1625 and L1738 (result's value), L4662 and L4671 (`_persist_entry_orders`: result's value).
- **Issue category:** Consistency across components (one fact, two sources); Weakness (latent).
- **Intended behaviour and source (HISTORICAL):** OPL6 (LIM L38): "order_protocol = "LIMIT_TRIPLE" on the EntryResult"; OPC7 (CO
  L38): "order_protocol = "CO_PLUS_TGT""; EE L54: `order_protocol` "CO_PLUS_TGT" | "LIMIT_TRIPLE" on the result; FEE L84 and L91: an
  empty `order_protocol` "uses default". No source states which value the fill map or the trade row should carry.
- **Actual code path:** the lines above.
- **Actual behaviour and effective value:** FACT: on the committed wiring the local value is "LIMIT_TRIPLE", the engine routes on
  it, and the result carries the same literal, so all uses agree (P2-S061). INTERPRETATION: if OrderPlacer were constructed with
  an empty `default_order_protocol` and the engine with a valid default, the broker order and the orders row would follow the
  engine's protocol while the trade row and the `_FillEntry` held "", and the fill-time handoff's if/elif would find no branch
  (A10-AP-33, part AL).
- **Evidence:** P2-S013, P2-S061, P2-S137; the lines above.
- **Result and classification:** ISSUE (latent). FACT; INTERPRETATION. Basis: intent is not established; the code demonstrates a
  weakness — two sources for one fact that agree only because the committed default is a valid name. KNOWN DEFECT considered and
  not given: (a) holds (the local assignment), (b) holds (the divergence is certain in the case), (c) fails (no documented wiring
  passes an empty default), (d) not tested (no source states the intended carrier).
- **Severity or impact where established:** latent.
- **Owner:** A10.
- **Cross-reference:** A10-AP-25; A10-AP-33 (part AL); AS-01.
- **Rama:** not needed.

##### AS-13 — The FIX-072 16388 retry: the A10 code does what its comment states (invalidate the margin cache, retry once, REJECTED on the second), but whether the branch can run at all depends on what the adapter's `kite_status_code` holds, and the invalidation clears a cache no wired path fills (UNKNOWN, with a MATCH part)

- **Area and flow:** OP L1358 to L1402 (handler 1), L1374 to L1375 (`invalidate_margin_cache`, ZA L1668 by signature; A04's);
  the adapter's `kite_status_code` (ZA6, ZA L20 to L21; set from the SDK's `code`, ZA L316, A04's).
- **Issue category:** Failure handling; Consistency across components (a Kite error-code literal in A10).
- **Intended behaviour and source (HISTORICAL):** FIX-072 (OP L1314 to L1315): "Also retry once on 16388 (insufficient margin) after
  invalidating the margin cache to force a fresh fetch"; OP L1359, L1373, L1376, L1379, L1390 (comments); the handler's docstring
  (OP L4414 to L4416): REJECTED "for known rejection scenarios like 16388 (insufficient margin after retry with fresh broker data)";
  H-10 (OP L1490 to L1491): "16388 == order REJECTED by the broker, so there is NO open position".
- **Actual code path:** OP L1360 (`rej_exc.context.get("kite_status_code")`), L1361 to L1377, L1378 to L1396, L1397 to L1402.
- **Actual behaviour and effective value:** FACT: a first 16388 invalidates the cache (when an adapter is injected; `main.py` L3081
  injects one) and re-executes with the same arguments; a second 16388 ends REJECTED with release; any other rejection ends FAILED
  (P2-S050, P2-S101). FACT as recorded by A04 (unchanged): `kite_status_code` is the exception's `code`, an HTTP status by the
  adapter's own comments (A04 OA-04), and under `main.py`'s wiring the cache that the invalidation clears is always empty (A04
  CS-07; the cache's lifetime A04 RD-28). INTERPRETATION: the retry is an identical re-submission whose outcome depends on the
  broker's own margin check; whether either 16388 branch is reachable is UNKNOWN / NOT ESTABLISHED (A10-U-07).
- **Evidence:** P2-S050, P2-S099, P2-S101, P2-S117; A04 OA-04, CS-07, RD-28 (as recorded there); the lines above.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED, with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the
  A10 branch does what FIX-072 and the handler's docstring state (one invalidation, one retry, REJECTED after the second, FAILED for
  other rejections). UNKNOWN part: whether the branch runs (what the field holds is A04 OA-04's subject, not established); the
  "fresh fetch" premise against a cache no wired path fills is A04 CS-07's conflict, counted there. The shared-budget starvation is
  AS-03's MATCH part. KNOWN DEFECT not considered (reachability not established).
- **Severity or impact where established:** not established.
- **Owner:** A10 (the branches and the literal); A04 (the field's value, OA-04; the cache, CS-07 and RD-28; the Zerodha binding,
  CL-17).
- **Cross-reference:** A04 OA-04, CS-07, RD-28 (A10 side here); A04 CL-17 (the 16388 literal as a Zerodha binding; pointer in
  AS.2); A10-U-07 (AS-14 point 3); AS-03.
- **Rama:** not needed.

##### AS-14 — Runtime of the protocols, the submission loop, persistence and the failure handler that does not survive (A10-U-06 to A10-U-14)

- **Area and flow:** every route of STUDY section 4 at runtime.
- **Issue category:** Flow and state; Failure handling (runtime only).
- **Intended behaviour and source:** as in the records cited by point.
- **Actual code path:** as in the records cited.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED, by point (no production database, log, broker or VM
  evidence is admitted; Document 06, section 4.2): (1) which protocol production entries used (A10-U-06; the legacy counts are
  HISTORICAL; AS-01); (2) whether a broker 429 or a 16388 rejection can accompany an accepted order, the premise of the retries'
  duplicate-safety (A10-U-08; AS-03, AS-07 (f)); (3) whether `kite_status_code` ever carries 16388 (A10-U-07; AS-13; A04 OA-04);
  (4) whether the adapter can raise a non-`BrokerError` after submission or return an empty or placeholder broker id, and whether
  the kill-switch check or `invalidate_margin_cache` can raise in the loop (A10-U-09; AS-02, AS-07 (d), AS-10; A04 OA-17);
  (5) whether any persist failure, registration failure, failed cancel, UNKNOWN_IN_FLIGHT timeout or uncaught non-`BrokerError`
  occurred, and the broker state afterwards (A10-U-10; AS-02, AS-07, AS-08, AS-23); (6) the broker's reading of a CO with order
  type "SL", price = entry and trigger = stop, and of a "regular" cancel of a CO (A10-U-11; AS-09; A04 OA-22); (7) whether the
  adapter's resolved product ever differed from the stored one (A10-U-12; AS-06 (iv); A04 PR-08); (8) whether the notifier call
  in `_handle_placement_failure` can delay the broker cancel (A10-U-13; AS-08 (i); the notifier is A14's); (9) whether the broker
  can return a duplicate broker order id (A10-U-14; AS-24; it would take the persist-failure route through the orders primary key,
  P2-S094).
- **Evidence:** P2-S116 to P2-S122, P2-M01, P2-S094; STUDY section 11.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. Settling evidence: the legacy period's `trades` and `orders` rows
  (protocol, statuses, variety), the placer's and adapter's log lines (`order_placer.16388_*`, `order_placer.429_*`,
  `place_timeout_UNKNOWN_IN_FLIGHT`, `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED`, `ef2_track_failure_cleanup`), the broker's order
  book and the SDK's documentation; none is admitted evidence. KNOWN DEFECT not considered (runtime).
- **Severity or impact where established:** not established.
- **Owner:** A10; A04 (points 2 to 4, 6, 7, 9: broker and adapter behaviour); A14 (point 8).
- **Cross-reference:** A10-U-06 to A10-U-14; the records named per point.
- **Rama:** not needed.

##### AS-15 — The MARKET entry at the LIMIT protocol (the dormant retest route): price 0.0 as SNR-V2 states, but no `market_protection`, against the adapter change that states the broker refuses a bare MARKET order (latent; with MATCH parts)

- **Area and flow:** the retest route's `entry_order_type="MARKET"` (P1-S023) → `place()` → FEE L85, L118 → LIM L183, L210 to L219
  → `place_order(price=0.0, order_type="MARKET")` with `market_protection` omitted (ZA default None, ZA L505; A04's).
- **Issue category:** Intended against actual (sources conflict); Consistency across components.
- **Intended behaviour and source (HISTORICAL):** SNR-V2 (LIM L183, L207 to L209): a MARKET entry "passes price=0 — kite and the
  tick-snap both ignore price for MARKET, and the fill ... lands at LTP"; OP L888; as A08 RT-32 recorded its sources (PATHS.md
  L390 to L391, "MARKET route ... (MARKET→price=0)"; IS-580: MARKET "only for the SNR-V2 retest-confirm (fills at LTP, off by
  default)"). Against it, as A04 OA-16 recorded its source: the 10-Sep adapter change "states that the broker refuses every bare
  MARKET order" and adds an opt-in protection band used only by the MIS auto-square-off (A04's record, unchanged; not re-read here
  beyond the record).
- **Actual code path:** LIM L210 to L219 (no `market_protection`, no `variety`, no `trigger_price` passed); ZA L494 to L506
  (signature, A04's).
- **Actual behaviour and effective value:** FACT: a MARKET entry is sent with price 0.0 and no protection band (P2-S039). FACT: the
  retest route is not constructed at the committed `wait_for_retest_enabled: false` (P1-S021), so no MARKET entry is sent on the
  committed configuration (latent). How the broker answers a bare MARKET order is UNKNOWN / NOT ESTABLISHED (A04 OA-16; A04's
  STUDY question 12). The stored row ("LIMIT") is AS-06 (ii); the log's price is AS-11 (iv).
- **Evidence:** P2-S039, P2-S040, P2-S097; P1-S021, P1-S023 (cited); A04 OA-16 and A08 RT-32 (as recorded there).
- **Result and classification:** ISSUE (latent), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. MATCH parts: price 0.0 and
  order type MARKET reach the adapter as SNR-V2 and A08 RT-32's sources state (A08 RT-32's A10 side). ISSUE part: the sources
  conflict on whether a bare MARKET order is placeable, and A10's caller passes no protection band (A04 OA-16's A10 side; the
  chokepoint's default is A04's). KNOWN DEFECT considered and not given: (a) holds (the MARKET call without a band), (b) not
  established (broker behaviour outside the repository), (c) fails (the route is not constructed under the committed
  configuration), (d) fails (SNR-V2 intends exactly this call).
- **Severity or impact where established:** latent.
- **Owner:** A10 (the caller's arguments); A04 (the chokepoint's default and the broker rule, OA-16 unchanged); A06 and A08 (the
  retest route, RT-32 unchanged).
- **Cross-reference:** A04 OA-16, A08 RT-32 (A10 side here); AS-05, AS-06, AS-11.
- **Rama:** not needed to classify.

##### AS-32 — Records observation (not counted): existing technical record 02's entries for the six A10 modules checked against the code at their P2 statements

- **Record concerned:** `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md`
  L1796 to L1938 (algocore_system `2a43913`).
- **What the record says and what the code does:** (1) L1798: `orders.entry_engine` is "The abstract entry-placement interface
  (G10) that orders.order_placer and the protocol modules depend on instead of a concrete class"; FACT: the placer imports and is
  typed to the concrete `FullEntryEngine` (OP L238, L564) and branches on the protocol name (AS-05). (2) L1891 (`orders.order_placer`,
  Outputs): `place()` "raises OrderRejectedError / BrokerError / BrokerTimeoutError after cleanup"; FACT: this holds for the
  routes through `_handle_placement_failure`; the timeout route keeps the reservation by design (P2-S052) and a non-`BrokerError`
  leaves with no cleanup (AS-02). (3) Agreement: the record's accounts of the two `execute` methods (one order each; empty broker id
  rejected; MARKET price 0.0), the engine's `ValueError`, the `EntryResult` invariants and EE3's being "documentation only" (L1808)
  agree with the code (AS-04, AS-16 to AS-19).
- **Classification:** records observation, not counted; no record, register or STUDY text is changed.
- **Cross-reference:** AS-02, AS-04, AS-05, AS-16 to AS-19.

## AS.4 MATCH records
STATUS: DONE (AS-16 to AS-31)

The same fields in short form. Intended-behaviour sources are HISTORICAL; the actual behaviour is FACT unless marked. Every row was
examined under the six Document 04 section 5.3 categories (intended against actual; logic and calculation; flow and state; failure
handling; consistency across components; weakness); the column "Result" names the categories in which the row's comparison lies,
the others having been examined with no finding. KNOWN DEFECT is not considered for a MATCH.

| ID | Area and flow | Intended behaviour and source (HISTORICAL) | Actual code path and behaviour (FACT unless marked) | Evidence | Result; categories; owner; cross-reference |
|---|---|---|---|---|---|
| AS-16 | `EntryResult` and its invariant (component of STUDY 4.1) | EE2 (EE L12 to L15) and the attributes (L42 to L56): success with an entry broker id and a protocol name; LD OP-LM3 (L676 to L693): an empty broker id is a failure, never a success | EE L37 to L71: nine fields; `__post_init__` raises `ValueError` when `success` is True with an empty entry broker id or protocol; no check on failure or on the internal id (P2-S002, P2-S003) | P2-S002 to P2-S004; EE L37 to L71 | MATCH; intended against actual, consistency; owner A10; AS-04, AS-10 |
| AS-17 | `FullEntryEngine` routing (STUDY 4.2) | FEE1 to FEE4 (FEE L11 to L17): "CO_PLUS_TGT" → CO, "LIMIT_TRIPLE" → LIMIT, "Unknown protocol → ValueError at execute() time", "a thin router. No business logic inside"; the tests' stated expectations (`tests/unit/test_order_placer.py` L735 to L760, FEE2) | FEE L93 to L119: `order_protocol or self._default_protocol`, exact and case-sensitive comparison, `ValueError` otherwise, one INFO log, the selected protocol's `execute` returned unchanged, no `try` (P2-S013, P2-S014); intent not read (P2-S015; the CNC gate is in `place_deferred_exits`, A11's) | P2-S011 to P2-S015; the lines above | MATCH; intended against actual, flow and state; owner A10; the placer's handling of the `ValueError` is AS-02 |
| AS-18 | The CO entry call (STUDY 4.3; dormant) | OPC2 (CO L27 to L28): variety "co", order type "SL", `trigger_price=sl_price`, entry side = signal side; CO L15 to L20 (Kite CO mechanics); ZA17 (CO L132); LD OP-LM3 L686 ("CO_PLUS_TGT CO: raise immediately"); FIX-016 (CO L73 to L75): `execute` places the CO only | CO L113 to L165: tag truncated, one `place_order(..., price=entry_price, order_type="SL", trigger_price=sl_price, variety="co")`, `except BrokerError: raise`, empty broker id → `OrderRejectedError` (leg "CO"), success with "CO_PLUS_TGT" and empty SL/TGT ids (P2-S026 to P2-S030); not reached under the committed wiring (AS-01) | P2-S024 to P2-S033; the lines above | MATCH (code against its texts); intended against actual; owner A10; the broker's reading UNKNOWN (AS-14 point 6); AS-01, AS-05 |
| AS-19 | The LIMIT entry call and the broker tag (STUDY 4.4) | OPL1, OPL2, OPL6 (LIM L29 to L31, L38): `execute` = ENTRY, entry side = signal side, `order_protocol="LIMIT_TRIPLE"` on the result; OPL3 (L32 to L33): raise, no cleanup; OPL4 (L36): "tag = trade_id passed to zerodha_adapter for all orders"; FIX-093 (LIM L199; CO L114): "Truncate tag to 16 chars for Kite API compliance" (the later fix names the tag); EE L96: trade id "used as order tag for traceability"; `core/ids.py` L111 to L112: "Internal deduplication still uses the full trade_id" | LIM L198 to L248: one `place_order` with price `entry_price` (0.0 for MARKET), `order_type=entry_order_type`, tag `trade_id[:16]`; `except BrokerError: raise`; empty broker id → `OrderRejectedError` (leg "ENTRY"); success with "LIMIT_TRIPLE" (P2-S037 to P2-S042); `place()` passes no `tag`, so the tag is the trade id's first 16 characters (P2-S049, P2-S103) | P2-S035 to P2-S042, P2-S049, P2-S103; the lines above | MATCH, with a recorded conflict (OPL4's full trade id replaced by FIX-093's truncation); intended against actual; owner A10; AS-11 (iv) (the log), AS-15 (MARKET) |
| AS-20 | Empty broker id checks (OP-LM3) and the answers A10 relies on (A04 OA-17's A10 side) | LD OP-LM3 (L676 to L700): "After every adapter.place_order() call in both protocol files, validate ... raise OrderRejectedError"; "Validating at the protocol layer (not the adapter) keeps the adapter thin"; OP-LM3 in the module docstring (OP L45 to L52); M21 OP6 (L77 to L82) | CO L137 to L142, LIM L223 to L228: the truthiness test on `PlacedOrder.broker_order_id`; A10 reads only the broker id and the internal id (P2-S098). FACT as recorded by A04 (unchanged): the adapter converts the SDK's answer with `str()`, so a `None` answer would pass the test as text (A04 OA-17, latent) | P2-S029, P2-S041, P2-S098; A04 OA-17 | MATCH (A10 side: the check is where and what OP-LM3 specifies); failure handling, consistency; owner A10; the conversion is A04's (OA-17 unchanged); AS-10, AS-14 point 4 |
| AS-21 | The kill-switch checks before submission (OP-LM1 and A-3) (STUDY 4.5) | LD OP-LM1 (L626 to L640): "Immediately before engine.execute() ... mark trade FAILED ... release capital reservation ... raise OrderRejectedError ... adapter.place_order() is NEVER called"; "The check must be the last thing before the adapter call"; the A-3 comment (OP L1320 to L1334): re-check inside the loop, outside the `try`; the test `tests/unit/test_a3_entry_kill_recheck.py` L155 (a kill during a 429 backoff rejects on the retry; stated expectation) | OP L1335 to L1343: at the top of every iteration, `is_active("entry")` → `OrderRejectedError("kill_switch_active_last_mile_presubmit")` through `_handle_placement_failure` (FAILED, release) and raised outside the `try`; no broker ids passed (P2-S048, P2-S106) | P2-S048, P2-S106; the lines above | MATCH; flow and state, failure handling; owner A10 (the call); A13 (the switch); the stale "~:944" / "~:959" references in the comment are A10-AP-10's (part AE); AS-02 (a raising check) |
| AS-22 | The BL-19 429 retry and the per-class handlers (STUDY 4.5; A04 OA-07, RL-16, RL-02, RL-01, CS-03 and OA-01, A06 EV-12: A10 side) | OP-BL19a and OP-BL19b (OP L89 to L97): the 429 retry; "The retry loop does NOT sleep ... the next iteration's acquire() blocks until the bucket thaws"; `BrokerRateLimit429Error`'s docstring (`core/exceptions.py` L270 to L273): "No caller-side sleep is required or recommended"; OP-BL19c (L98 to L101): exhaustion through `_handle_placement_failure`; ZA11 / OP7 (OP L1313, L1398): every other `BrokerError` a single attempt; `BrokerRateLimitError` (L243 to L258): client-side, "never reached the broker" (A06 EV-12, MATCH: re-queued by the caller) | OP L1403 to L1432: 429 retried without sleep until `attempt == max_placer_retries` (committed 3), then FAILED and release; OP L1466 to L1475: any other `BrokerError` (client-side `BrokerRateLimitError`, `BrokerAuthError`, `ProductNotSupportedError`, an unwrapped timeout delivered as a plain `BrokerError`, A04 OA-01) → FAILED and release, re-raised, no retry; no escalation of repeated 429s by the placer (P2-S051, P2-S053) | P2-S047, P2-S051, P2-S053, P2-S101; the lines above | MATCH (A10 side); flow and state, failure handling, consistency; owner A10 (the loop); A04 for who repeats (OA-07), the 30 s bound (RL-16), the breakers (RL-02), the missing G7 ladder (RL-01), the classes delivered (OA-01) and the cross-caller comparison (CS-03), each unchanged; the 16388 retry and the comments are AS-13 and AS-03 |
| AS-23 | The persist-failure and registration-failure routes; `hard_kill` on one, not the other; a missing kill switch (A10-AP-21) (STUDY 4.6) | OP-BL8b (OP L62 to L67): on persist failure "cancels every broker order it placed ... mark the trade FAILED + release the reservation, then fires kill_switch.hard_kill"; OP-BL8e (L77 to L81): "hard_kill ONLY fires when DB persist fails AFTER broker accepted orders"; OP-EF2a and OP-EF2b (L176 to L194): the registration cleanup "Does NOT fire kill_switch.hard_kill ... Documented inline so future maintainers do not "helpfully add hard_kill for symmetry""; the comments OP L1527 to L1531, L1683 to L1688; LD OP-LM1 (L635 to L636): the kill switch "optional parameter, default None = disabled", OP L41, L618; M21 OP2 (L22, L27 to L28): "kill_switch is REQUIRED", against which LD's OP-LM header (L620 to L621) states "locked_decisions.yaml is authoritative; conflicts with ad-hoc spec must be flagged, locked wins" | OP L1524 to L1561: broker ids collected, `_handle_placement_failure` (cancel → FAILED → release), then `hard_kill` if a kill switch exists (its exception logged and swallowed), the persist exception re-raised; OP L1676 to L1731: fill-map pop, `untrack`, CRITICAL `EF2_TRACK_FAILURE_CLEANUP`, `_handle_placement_failure`, re-raise, no `hard_kill`; with no kill switch nothing is logged about its absence (P2-S058, P2-S059, P2-S064); `main.py` L2243 and L3069 construct and pass a kill switch unconditionally, so the silent case needs a non-committed wiring | P2-S058, P2-S059, P2-S064, P2-S132; tests (stated expectations) `tests/unit/test_order_placer.py` L2691, L2729, L2999, L3109; the lines above | MATCH, with a recorded conflict (M21's mandatory kill switch replaced by OP-LM1 under LD's "locked wins"); failure handling, flow and state; owner A10; A13 (the switch); the cancel's own handling is AS-08 (iv) |
| AS-24 | Atomic persistence, registration order and the writer's multiplicity (STUDY 4.6, 4.8; A03 H-02, A03 Q-24, A09 LR-07: A10 side) | OP-BL8a (OP L55 to L61) and OMgr11 (OM L33 to L40): "ENTRY + SL + TGT in ONE state_store.transaction. Either every row commits or none do"; OP-AR1 and OP-AR2 (OP L163 to L173): fill-map insert before `track()`, cleanup pops both sets; OP-EF2a (L176 to L188); G10 (schema L323): `leg_index` 0 for a FULL entry; LD OP-LM3: no row for an empty broker id | OP L4637 to L4706 and OM L339 to L391: one transaction, rollback of every row on any error, specs only for non-empty broker ids (so A10 writes no NULL or empty `order_id`; A03 H-02's A10 side); a duplicate broker id would violate the primary key and take the persist-failure route (P2-S094; AS-14 point 9); OP L1588 to L1621: insert, then `track`; one ENTRY spec per `place()` call and a new trade id per call (OM L208), so A10's writer cannot give one trade two ENTRY rows (A03 Q-24's and A09 LR-07's A10 side; other writers are A12's) | P2-S083 to P2-S086, P2-S091, P2-S094, P2-S104; P2-S060, P2-S064 | MATCH (A10 side); flow and state, failure handling, consistency; owner A10; A03 H-02 and Q-24, A09 LR-07 unchanged (the DDL, the query and the replay are theirs) |
| AS-25 | `create_trade` (STUDY 4.8; A09 PS-06's A10 side) | OMgr1 and OMgr2 (OM L10 to L13): "No business logic; callers supply every field value"; `create_trade` assigns the trade id and inserts with PENDING_FILL; the sizing-audit purpose (OP L886, L1013: "Diary #4 ... the trades sizing audit") | OM L175 to L270: trade id `new_trade_id()`, one INSERT in one transaction, status 'PENDING_FILL', entry mode 'FULL', the ten sizing-audit columns copied from `sizing_breakdown` (NULL when absent), no validation, no `try` (P2-S082 corrected, P2-S083); `binding_constraint` stored as A09's sizer reports it | P2-S082, P2-S083; A09 PS-06 (as recorded there) | MATCH (A10 side: stores what it is given); consistency; owner A10 (the writer); A09 (the reported constraint, PS-06 unchanged); the stale OP4 "inside place()" is A01 M-44 / A10-AP-10 (part AE) |
| AS-26 | Prices passed to the adapter unrounded (A04 OA-37; A09 PD-13: A10 side) | OP L928 to L931: entry, SL and TGT tick-snapping "moved to the SINGLE adapter chokepoint", "the adapter is now the sole snap point"; A04 OA-37 (MATCH) records the adapter's rules | CO L127, L131 and LIM L210, L215: `entry_price` and `sl_price` passed as received; A10 applies no rounding before the call (P2-S097) | P2-S097; P1-S051 (cited) | MATCH (A10 side); logic and calculation (rounding), consistency; owner A10 (the caller); A04 (the snap, OA-37 unchanged); A09 (the unrounded basis, PD-13 unchanged); FIX-025's adjustment is part AE's |
| AS-27 | The retry budget's configuration (A02 L-44's A10 side) | OP L625 to L628 (BL-19): "Defaults apply if caller omits the config"; `config/broker_limits.yaml` L38 (committed 3); the model default 3, validator ≥ 0 (`core/config_loader.py` L2205, L2226 to L2233; A02's) | OP L626 to L628: `rate_limit_backoff or RateLimitBackoffConfig()`; `main.py` L3073 passes the loaded `app_config.broker_limits.rate_limit_backoff`, so the fallback is reached only by a non-`main.py` constructor; read at OP L1316 (P2-S047, P2-S107) | P2-S047, P2-S107; P1-S092 (cited) | MATCH (A10 side); consistency; owner A10 (the consumer); A02 (L-44 unchanged) |
| AS-28 | The entry row's product posture for an unknown product (A01 M-28's A10 side) | OP L4658: "HIGH #7: product code must come from injected resolver; no hardcoded fallback"; OP-BL8b (the persist-failure cleanup) | OP L4659 to L4661: no resolver → `RuntimeError`; otherwise `resolve(intent)`, whose failure (`ProductNotSupportedError`, `core/exceptions.py` L228 to L240) propagates to `place()`'s persist-failure route (cancel, FAILED, release, `hard_kill`); the adapter resolves the same intent before submission (ZA L510 to L511), so on the committed wiring a resolution that fails at persistence would already have failed at submission (INTERPRETATION) | P2-S086, P2-S089; P5 map row 5 (the exit-side site, an A11 pointer) | MATCH (A10 side: no fallback, as HIGH #7 states); failure handling; owner A10 (the entry site); A01 (M-28 unchanged); A11 (the exit site's "MIS" fallback) |
| AS-29 | Final trade status on each submission-side route (A09 RE-10's A10 side) | LD OP-LM2 (L655): `update_trade_status(trade_id, "FAILED")`; OP7; FIX-072 (OP L4414 to L4416): "REJECTED" for 16388 after the retry; OP-LM1: FAILED on the kill-switch decline; FIX-068 (OP L1434 to L1437): UNKNOWN_IN_FLIGHT on a timeout | the route table after P2-S067: FAILED (kill switch pre-submit, other rejection, 429 exhausted, other `BrokerError`, `None` result, soft, persist, registration), REJECTED (second 16388), UNKNOWN_IN_FLIGHT (timeout, best effort), unchanged (non-`BrokerError`, AS-02); every value passes the trades CHECK and the terminal-status trigger (P1-S079, P1-M02; A03's) | P2-S067 table, P2-S059, P2-S071 | MATCH (A10 side); the non-`BrokerError` route's difference is counted once, in AS-02; flow and state; owner A10; A09 (how the symbol-direction rule counts these statuses, RE-10 unchanged); the pre-submission statuses are part AE's (A10-AP-01, P1-S079) |
| AS-30 | The signal-to-trade link (A06 EV-07's A10 side) | OMgr6 (OM L22 to L23): "link_signal_trade(signal_id, trade_id) → None. Sets signals.trade_id"; the H-21 / M-5 comment (OP L1018 to L1026): the link runs before `execute()`, its failure is a hard failure | OM L718 to L724: one UPDATE of `signals.trade_id` in its own transaction; A10 writes no signal status (P2-S083, P2-S143); the link's call site and its unchecked row count are part AE's (P1-S063; A10-AP-09) | P2-S083, P2-S143; P1-S063 (cited) | MATCH (A10 side: the link column is set by A10's order manager, as EV-07 records); consistency; owner A10 (the writer); A06 (the status vocabulary, EV-07 unchanged); A15 (readers) |
| AS-31 | The trade-level status on a placement timeout (A04 OA-08's A10 side) | FIX-068 (OP L1434 to L1437): "we don't know if the order reached the broker. Do NOT mark FAILED, do NOT release capital. Transition to UNKNOWN_IN_FLIGHT"; the state machine's `PENDING → UNKNOWN_IN_FLIGHT` "FIX-068: timeout on place" (`broker/order_state_machine.py` L101; A04's) | OP L1433 to L1465: on `BrokerTimeoutError` only, the trade is set UNKNOWN_IN_FLIGHT (best effort; a failed write logged CRITICAL and swallowed), the reservation kept, the trade queued, the exception re-raised (P2-S052); the adapter's own internal order goes FAILED on every SDK exception (A04 OA-08, unchanged); an unwrapped timeout reaches the placer as a plain `BrokerError` and takes FAILED (A04 OA-01; AS-22) | P2-S052; A04 OA-08, OA-01 (as recorded there) | MATCH (A10 side: the trade status as FIX-068 states); flow and state; owner A10; A04 (the adapter's transition, OA-08 unchanged); the queue, its unwired reader and the G7 docstring are A10-AP-24 (part AX) |


## AS.5 Handoffs to other topics
STATUS: DONE

Interface facts only; each owner keeps its logic, IDs, classifications, treatments and statuses. Nothing here is counted as an A10
ISSUE inside another topic's code, and no receiving-side behaviour is classified; each note names the owner, the place at the
baseline and what to examine.

| To | What part AS records at the interface (what to examine) | Records |
|---|---|---|
| A01 (`main.py`) | `main.py` L3040 to L3045 and L3061 to L3087 pass no `default_protocol` or `default_order_protocol` (every entry LIMIT_TRIPLE); L2243 and L3069 construct and pass a kill switch unconditionally; L3081 injects the adapter that the protocols also hold (L3015, L3019); the shutdown sequencing in which a placement can meet the limiter's abort (A01 C14 unchanged) | AS-01, AS-02, AS-09, AS-23 |
| A02 (configuration, strategy schema) | the strategy field `order_protocol` is required and validated (`strategies/schema.py` L57 to L60, L161 to L167) but read by no placement code (A02 T-14 unchanged); `config/broker_limits.yaml` L38's "429-only" comment against the shared 16388/429 budget | AS-01, AS-03 |
| A03 (database) | the `orders` table comments that A10's entry rows do not follow: price and trigger "as sent to broker" (`core/schema.sql` L325, L331, L332), the "CO" leg (L320 to L322; the reader ST14 filters `leg='ENTRY' AND variety='co'`), the OSM write vocabulary (L335 to L336); the primary key a duplicate broker id would violate (L316) | AS-06, AS-24 |
| A04 (adapter, monitor) | what `kite_status_code` holds (ZA L20 to L21, L316; OA-04); the `str()` conversion that could defeat OP-LM3's check (OA-17); the "regular" cancel default met by the entry-failure cancel (ZA L1021 to L1033; OA-22); the bare MARKET entry (ZA L505; OA-16); the `place_order` raises list, which omits the two rate-limit classes the placer handles and lists `ValueError` (ZA L539 to L545; OA-18); whether a non-`BrokerError` can follow a submission; the product coercion (PR-08); the margin cache the 16388 retry invalidates (CS-07, RD-28) | AS-02, AS-06, AS-09, AS-13, AS-14, AS-15, AS-20 |
| A06 (signal processor) | the caller's outer handler for a non-`BrokerError` from `place()`: PLACEMENT_FAILED and a release only when its local id is set; the trade row left PENDING (`signals/signal_processor.py` L1233 to L1246, as A04 CS-05 records); PQ-02's drain and the SHUTDOWN reject before `place()` | AS-02 |
| A07 (strategies, screening) | thirteen strategy files declaring CO_PLUS_TGT that no code reads (A07 XS-19 unchanged); the screener's MIS pre-drop, which reads the blocklist the placer writes (A07 SR-20 unchanged) | AS-01, AS-08 |
| A09 (capital) | `FundManager.release`'s return, ignored by the handler (`capital/fund_manager.py` L637 to L646); the delivery checks that cannot see an entry before its ENTRY row exists (RE-03 unchanged); the reported binding constraint stored as given (PS-06 unchanged); the symbol-direction rule's reading of the placer's final statuses (RE-10 unchanged) | AS-07, AS-08, AS-25, AS-29 |
| A11 (protective orders, smart target) | the smart-target registration gated on CO_PLUS_TGT (OP L2204 to L2208), never reached while every entry is LIMIT_TRIPLE; the "ORDER PLACED" body's tick marks after SL and TGT before any protective order exists; `_cancel_oco_siblings`, which passes a variety (OP L4531); the exit-side `_cancel_broker_orders` call with one argument (OP L3267, P2-S079), noted in passing | AS-01, AS-09, AS-11 |
| A12 (reconciler, MIS blocklist module) | PENDING trades with no ENTRY row after a crash in the submission window or a non-`BrokerError` exit (the orphaned-PENDING query, P5-S051); a live order whose cancel failed after a persist or registration failure (CRITICAL `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED`; OP L4488 to L4489 call the reconciler the backstop); the registration route's 'PENDING' ENTRY row left beside a FAILED trade after `untrack`; the blocklist module `core/mis_blocklist.py` (record and TTL) | AS-02, AS-07, AS-08 |
| A13 (kill switch) | whether `is_active("entry")` can raise (OP L1335, outside the `try`); `hard_kill` on the persist-failure route (OP L1545) and its swallowed exception | AS-02, AS-23 |
| A14 (notifications) | whether `notifier.send` is synchronous and can delay the broker cancel that follows it in `_handle_placement_failure` (LD TG6: timeouts and retries); delivery of "ORDER PLACED" and "ORDER REJECTED" | AS-08, AS-11 |
| A15 (reports, dashboard) | readers of the entry row's `price`, `order_type` and first status; the "ORDER PLACED — <symbol>" title parsed by `scripts/generate_screened_stocks_csv.py` L9 and L183 and described in `docs/symbol_logging_audit_2026-05-09.md` L31 to L96 | AS-06, AS-11 |
| A19 (tests) | `tests/unit/test_order_placer.py` L2808 to L2816: the test named `test_co_plus_tgt_soft_fail_cancels_co` now verifies that `place()` succeeds with a CO only (its docstring); `tests/unit/test_alert_direction_eod_29jun.py` L149 to L161 pins the ORDER PLACED body's direction line only | AS-04, AS-11 |
| Other A10 parts | part AE: the contract of `place()` (A10-AP-01; A06 ET-01), reservation ownership and the two releases (A10-AP-02; A06 EV-05), the absent validation in `place()` and the protocols (A10-AP-06; A06 WA-07, A08 RT-19, A09 PD-14), unchecked writes (A10-AP-09), the stale texts before submission incl. "does not send Telegram alerts" and the A-3 comment's line references (A10-AP-10); part AL: the unknown protocol at the handoff (A10-AP-33), the smart-target registration (A10-AP-34); part AX: `smart_tgt.enabled` consumption (A10-AP-04), the timeout route, its queue and the G7 docstring (A10-AP-24; A08 VO-04's recovery side) | AS-01, AS-02, AS-08, AS-11, AS-12, AS-21, AS-31 |

## AS.6 Totals
STATUS: DONE (counted by script over sections AS.2 to AS.4 and the manifest; the script read only this draft and the manifest and
was deleted after use, not kept: D-17)

- **Allocated items:** 65 (13 AUDIT points, 9 UNKNOWN items, 43 inherited items); disposed in AS.2: 65, each exactly once (none
  missing, none extra, none twice). Of the 43 inherited items, 36 are disposed by an AS record, 6 by a pointer that counts
  nothing here, and 1 inline (A06 ET-07): A04 CL-17 and A04 RD-01 (to A04, reason stated); A06 WA-07, A08 RT-19 and A09 PD-14 (to part AE's record for
  A10-AP-06); A06 ET-01 (to part AE's record for A10-AP-01). A06 ET-07 is disposed inline (UNKNOWN / NOT ESTABLISHED for its runtime
  part; its static part answered as FACT) with AS-14 point 5; A06 EV-05 and A08 VO-04 are disposed by AS records with a further
  pointer for the part counted elsewhere (part AE, A10-AP-02; part AX, A10-AP-24).
- **Records:** 32 IDs, AS-01 to AS-32, contiguous, each defined once: 31 result records and one records observation (AS-32).

| Result | Count | IDs |
|---|---:|---|
| ISSUE | 13 | AS-01, AS-02, AS-03, AS-04, AS-05, AS-06, AS-07, AS-08, AS-09, AS-10, AS-11, AS-12, AS-15 |
| UNKNOWN / NOT ESTABLISHED | 2 | AS-13 (with a MATCH part), AS-14 |
| MATCH | 16 | AS-16 to AS-31 (AS-19 and AS-23 with a recorded conflict) |
| KNOWN DEFECT given | 0 | considered and not given in nine records: AS-02 ((a), (b), (d) hold; (c) not established); AS-05 part (ii) ((a), (b) hold; (c), (d) fail); AS-06 part (ii) ((a), (b), (d) hold; (c) fails); AS-07 ((a) fails for the crash window and route (f); (c) not established for routes (d), (e)); AS-08 part (i) ((a) holds; (b) fails); AS-09 part (ii) ((a) holds; (b) not established; (c) fails); AS-10 ((a), (b), (d) hold; (c) fails); AS-12 ((a), (b) hold; (c) fails; (d) not tested); AS-15 ((a) holds; (b) not established; (c), (d) fail). No contested reading arises in this part. |
| Records observations (not counted) | 1 | AS-32 |
| Withdrawn | 0 | none |

- **Severity words:** "minor" (with its basis) for AS-03, AS-04, AS-05 (part (i)), AS-09 (part (i)) and AS-11, and for AS-08 parts
  (ii) and (iii); no severity word for AS-01, AS-02, AS-06, AS-07, AS-08 (as a whole) and AS-13; "latent" for the whole of AS-10,
  AS-12 and AS-15, and for AS-02's unknown-protocol case, AS-05 part (ii), AS-06 part (ii), AS-09 part (ii) and AS-11 part (iv).
- **Records not tied to a single allocated item** (components of STUDY section 4 audited under method step 1): AS-16 to AS-19, AS-21
  (and the components also carried by inherited items in AS-20, AS-22, AS-24 to AS-31).
- **Not counted here, cited only:** A10-AP-01, AP-02, AP-04, AP-06, AP-09, AP-10, AP-24, AP-33, AP-34 (other parts); earlier topics'
  records cited without change: A02 K-28, T-14; A04 OA-18; A07 XS-19, SR-20; A01 C14, M-44; and the inherited items'
  owner records in AS.2.3.

## AS.7 Could not establish
STATUS: DONE

- Every point of AS-14: which protocol production used; whether a 429 or 16388 can accompany an accepted order; what
  `kite_status_code` holds; the adapter's post-submission raises and empty or placeholder ids; whether persist, registration, cancel,
  timeout or uncaught failures occurred and the broker state after; the broker's reading of the CO entry and of a "regular" cancel of
  a CO; product divergence; the notifier's timing; duplicate broker ids (A10-U-06 to A10-U-14). Would settle them: the legacy
  period's `trades` and `orders` rows, the placer's and adapter's logs, the broker's order book and SDK documentation; none is
  admitted.
- Rama's intent on the protocol (AS-01) and on a durable record of the broker order before submission (AS-07): not stated in any
  project record; drafted in AS.8, not asked.
- Whether M21's pre-submission orders row and its "NOT auto-retried" rule were replaced by OMgr3, BL-8, BL-19 and FIX-072 is an
  INTERPRETATION (AS-03, AS-06, AS-07, AS-23): no source says in words that M21 is superseded, except LD's OP-LM header ("locked
  wins") for the kill switch's optionality.
- Dates: the clone holds one commit, so no line could be dated with `git blame` or `git log`; FIX-016, FIX-072, FIX-093, SNR-V2 and
  H-10 carry no date in the lines read; the later-source judgements in AS-03, AS-04, AS-08 and AS-19 rest on a source naming the
  earlier one, not on dates.
- Production-effective configuration (A10-U-01, part AX's): every committed value cited here is FACT about the file only.
- **Clone checks after the work** (09-Dec-2026, 17:35 IST; FACT): legacy clone `git rev-parse HEAD` =
  `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git status --porcelain --ignored` printed nothing, shallow `true`; algocore_system
  clone `git rev-parse HEAD` = `2a4391357ff594a36077670da774dae2d0ade8be`, branch `main`, `git status --short` printed nothing.
  Nothing in either clone was written, run or imported; no endpoint was contacted; the only scripts run were the counting and
  extraction scripts of sections AS.2 and AS.6 (`python3 -I`, standard library, outside both clones, reading only project records
  and this draft; deleted after use).

## AS.8 Draft questions about intent for Rama
STATUS: DONE

Drafts only; not asked here; each stays OPEN FOR RAMA. Neither is needed to classify a record.

- **AS-Q1 (AS-01).** The strategy files say which order type each strategy should use (most say "cover order with a separate
  target"), but the system ignores that setting and places every entry as a plain limit order, with the stop-loss and target placed
  only after the entry fills. Which did you intend: every strategy using the plain limit-order method, each strategy using the method
  its file names, or something else?
- **AS-Q2 (AS-07).** The system writes the order to its own records only after the broker has accepted it; if the program stops in
  between, or the broker does not answer in time, the system can have a live order at the broker with no order record of its own. Was
  a record of the order meant to be saved before it is sent (as the first placer design said), or was the current order of steps
  intended?

## AS.9 Intent sources cited
STATUS: DONE

Family: CFG configuration (by key); STR strategy files; DOC documents and legacy technical records; CMT comments and docstrings;
NAM names; LOG log and alert texts; REC earlier approved records; RAMA Rama's recorded intent; TST tests as stated expectations.
Every legacy source is HISTORICAL.

| # | Source (file:line at `970aabf` unless stated) | Family | What it states | Used in |
|---|---|---|---|---|
| 1 | `docs/locked_decisions.yaml` L304 to L315 (P8_P13) | DOC | per-strategy `order_protocol`, CO_PLUS_TGT default, LIMIT_TRIPLE fallback | AS-01 |
| 2 | `docs/locked_decisions.yaml` L615 to L621 (OP-LM header) | DOC | locked decisions authoritative; "locked wins" over ad-hoc spec | AS-23 |
| 3 | `docs/locked_decisions.yaml` L626 to L646 (OP-LM1) | DOC | kill-switch check immediately before execute; FAILED, release, raise; optional, None = disabled | AS-21, AS-23, AS-29 |
| 4 | `docs/locked_decisions.yaml` L648 to L667 (OP-LM2) | DOC | every failure path of `place()` must release; leaks are permanent within the session | AS-02, AS-08, AS-29 |
| 5 | `docs/locked_decisions.yaml` L676 to L700 (OP-LM3) | DOC | empty broker id is a failure, validated in the protocols; CO TGT soft success (pre-FIX-016) | AS-04, AS-10, AS-16, AS-18, AS-20 |
| 6 | `docs/locked_decisions.yaml` L137 to L138 (G7 rate limits) | DOC | 4-step 429 backoff to soft kill | AS.1 (searched; A04 RL-01's) |
| 7 | `docs/locked_decisions.yaml` L1936 to L1945 (TG6) | DOC | notifier POST with timeout, 429 sleep up to 5 s, retries | AS-08 |
| 8 | `docs/web_claude/01_module_instructions/module_21_order_placer.txt` L16 to L28 (OP2) | DOC | kill switch mandatory | AS-23 |
| 9 | same file L54 to L75 (OP5) | DOC | orders row PENDING before the call, SUBMITTED after; FAILED and release on exception | AS-06, AS-07 |
| 10 | same file L77 to L82 (OP6) | DOC | empty broker id treated as failure | AS-20 |
| 11 | same file L84 to L88 (OP7) | DOC | the placer's job ends at successful dispatch | AS-11 |
| 12 | same file L90 to L98 (OP8) | DOC | place is not auto-retried; verify with broker first | AS-03, AS-07 |
| 13 | `docs/audit/audit_05jul2026.md` L632 to L639, L668, L696, L704 | DOC | LIMIT_TRIPLE executes every entry; YAML field dead config; the half-state is the risk | AS-01 |
| 14 | `docs/audit/audit_05jul2026.md` L669, L695, L705 | DOC | alerts claim trailing that does not run; make the ORDER PLACED alert honest | AS-11 |
| 15 | `docs/audit/integrity_audit_2026.md` L1253 to L1260 | DOC | the default decides every trade; YAML field dead config | AS-01 |
| 16 | `docs/audit/integrity_audit_2026.md` L1269 to L1271, L2897, L3915 | DOC | every ORDER PLACED alert claims smart-target monitoring active; "STILL FALSE" | AS-11 |
| 17 | `docs/MASTER_PENDING_28-Jul-2026.txt` L462 to L468 (X6) | DOC | the placer discards the strategies' CO_PLUS_TGT | AS-01 |
| 18 | `docs/MASTER_PENDING_01-Aug-2026.md` L1662 (item 9) | DOC | alert false-safety claims; code half not built | AS-11 |
| 19 | `config/expected_managers.yaml` L198 to L204 | CFG | co_protocol expected-dormant | AS-01 |
| 20 | `config/broker_limits.yaml` L38 | CFG | `max_placer_retries` "for 429-only failures" | AS-03, AS-27 |
| 21 | `config/system_config.yaml` L642 | CFG | `smart_tgt.enabled` master switch for OrderPlacer's SmartTgt wiring | AS-11 |
| 22 | `config/strategies/*.yaml` (`order_protocol` lines; P2-S017) | STR | 13 CO_PLUS_TGT, 3 LIMIT_TRIPLE | AS-01 |
| 23 | `orders/entry_engine.py` L6 to L8, L12 to L20 (EE2 to EE4), L42 to L56, L96 | CMT | interface callers depend on; soft failures; protocol-agnostic; tag for traceability | AS-04, AS-05, AS-10, AS-16, AS-19 |
| 24 | `orders/full_entry_engine.py` L11 to L17 (FEE1 to FEE4), L84, L91 | CMT | routing, ValueError on unknown, per-call selection, thin router | AS-01, AS-12, AS-17 |
| 25 | `orders/order_protocol_co.py` L12, L26 to L38 (OPC1 to OPC7), L73 to L75 (FIX-016), L86, L103, L106 to L112, L114, L132 | CMT | CO default; CO mechanics; soft failure (OPC4); CO entry only; ignores entry type; tag truncation | AS-01, AS-04, AS-05, AS-09, AS-12, AS-18, AS-19 |
| 26 | `orders/order_protocol_limit.py` L5 to L11, L29 to L38 (OPL1 to OPL6), L148 to L150, L183, L186 to L194, L199, L207 to L210 | CMT | ENTRY only; v2 default before CO validated; no cleanup on execute failure; tag = trade id; MARKET at price 0 | AS-01, AS-03, AS-05, AS-11, AS-12, AS-15, AS-19 |
| 27 | `orders/order_placer.py` L15 to L16 (OP2), L21 to L23 (OP4), L24 to L25 (OP5), L28 to L29 (OP7), L31 to L33 (OP9), L41 | CMT | synchronous placement; DB row before broker call; fill map; failure cleanup; protocol by intent; kill switch optional | AS-01, AS-02, AS-07, AS-08, AS-10, AS-11, AS-23 |
| 28 | `orders/order_placer.py` L42 to L52 (OP-LM2, OP-LM3 in the docstring) | CMT | every BrokerError and soft path releases; empty broker id raises | AS-03, AS-20 |
| 29 | `orders/order_placer.py` L55 to L86 (OP-BL8a to f) | CMT | atomic persist after acceptance; cancel, FAILED, release, hard_kill on persist failure; hard_kill only there; best-effort cancel | AS-03, AS-04, AS-07, AS-08, AS-23, AS-24 |
| 30 | `orders/order_placer.py` L89 to L113 (OP-BL19a to d) | CMT | 429-only retry; no sleep; exhaustion cleanup; duplicate safety, superseded example | AS-03, AS-22 |
| 31 | `orders/order_placer.py` L116 to L120 (OP-NS1) | CMT | SL and TGT deferred to fill time | AS-11 |
| 32 | `orders/order_placer.py` L163 to L173 (OP-AR1, OP-AR2), L176 to L194 (OP-EF2a, OP-EF2b) | CMT | insert before track; registration cleanup without hard_kill | AS-10, AS-23, AS-24 |
| 33 | `orders/order_placer.py` L618, L625 to L628, L633, L661 to L662 | CMT | kill switch may be None; defaults if no backoff config; ORDER PLACED wiring; adapter injected for 16388 | AS-09, AS-11, AS-23, AS-27 |
| 34 | `orders/order_placer.py` L854 to L858, L864 to L868 | CMT/LOG | the ORDER PLACED body and its labels | AS-11 |
| 35 | `orders/order_placer.py` L886, L1013 | CMT | sizing audit stored on the trades row | AS-25 |
| 36 | `orders/order_placer.py` L928 to L931 | CMT | the adapter is the sole snap point | AS-26 |
| 37 | `orders/order_placer.py` L966 to L970 (H-3) | CMT | no cross-module private attribute access | AS-09 |
| 38 | `orders/order_placer.py` L1018 to L1026 (H-21 / M-5) | CMT | link before execute; hard failure on link error | AS-30 |
| 39 | `orders/order_placer.py` L1307 to L1315, L1320 to L1334, L1467 to L1471 | CMT | retry comments (protocol cancels; FIX-072 addition; A-3 re-check) | AS-03, AS-21 |
| 40 | `orders/order_placer.py` L1434 to L1437 (FIX-068) | CMT | timeout: do not mark FAILED or release; UNKNOWN_IN_FLIGHT | AS-29, AS-31 |
| 41 | `orders/order_placer.py` L1477 to L1491 (H-10) | CMT | shared budget; non-BrokerError leaves the trade PENDING and leaks the reservation; 16388 means no position | AS-02, AS-03, AS-13 |
| 42 | `orders/order_placer.py` L1504 to L1506, L1527 to L1531, L1566, L1683 to L1688 | CMT | soft failure comment; orders live with no DB rows undetectable by the reconciler; empty broker id skip; no hard_kill on registration failure | AS-04, AS-07, AS-10, AS-23 |
| 43 | `orders/order_placer.py` L4402 to L4421 | CMT | handler steps; "Cancellation is first"; REJECTED for 16388; alert on rejection | AS-08, AS-13, AS-29 |
| 44 | `orders/order_placer.py` L4456 to L4461, L4581 to L4591, L4646 to L4655, L4658 | CMT | MIS record; cancel never raises, release regardless; adapter on the protocols; persist propagates; product from the resolver | AS-06, AS-08, AS-09, AS-28 |
| 45 | `orders/order_manager.py` L10 to L40 (OMgr1 to OMgr11) | CMT | thin DB layer; trade id and PENDING_FILL; broker id as orders key; link; atomic entry sequence | AS-07, AS-24, AS-25, AS-30 |
| 46 | `core/exceptions.py` L215 to L221, L243 to L258, L261 to L281, L284 to L298 | CMT | timeout backoff; client-side limit; 429 retry without caller sleep; shutdown abort is not a failure | AS-02, AS-22 |
| 47 | `core/mis_blocklist.py` L5 to L19, L33 to L35 | CMT | observe the broker's MIS-blocked phrase; case-insensitive substring match | AS-08 |
| 48 | `core/schema.sql` L320 to L342 | CMT | orders row as sent; price, trigger, CO leg, OSM status vocabulary | AS-06 |
| 49 | `core/state_store.py` L2220 to L2224 (ST14) | CMT | the CO ENTRY row filtered `leg='ENTRY' AND variety='co'` | AS-06 |
| 50 | `core/ids.py` L111 to L112 | CMT | internal deduplication uses the full trade id | AS-19 |
| 51 | `broker/zerodha_adapter.py` L20 to L23 (ZA6, ZA7), L142, L150, L1026 to L1033 (A04's) | CMT | context keys; PENDING then SUBMITTED; internal id always assigned; caller owns the transition; variety for CO cancels | AS-06, AS-08, AS-09, AS-10, AS-13 |
| 52 | `broker/order_state_machine.py` L9 to L13, L101 to L102 (A04's) | CMT | PENDING precedes submission; UNKNOWN_IN_FLIGHT for a timeout on place | AS-06, AS-31 |
| 53 | `main.py` L3052 to L3054 (A01's) | CMT | the placer records broker MIS-blocks | AS-08 |
| 54 | `tests/unit/test_order_placer.py` L735 to L760, L2809 to L2815 | TST | unknown protocol ValueError; post-FIX-016 no CO soft failure | AS-04, AS-17 |
| 55 | `tests/unit/test_order_placer.py` L2691, L2729, L2999, L3109 (names) | TST | persist failure cancels and fires hard_kill; protocol reject does not; registration cleanup | AS-23 |
| 56 | `tests/unit/test_a3_entry_kill_recheck.py` L155 (name) | TST | a kill during a 429 backoff rejects on the retry | AS-21 |
| 57 | `tests/unit/test_alert_direction_eod_29jun.py` L149 to L161 | TST | ORDER PLACED body: direction line first | AS-11 |
| 58 | log texts `order_placer.16388_*`, `.429_*`, `.place_timeout_UNKNOWN_IN_FLIGHT`, `.ef2_track_failure_cleanup`, `CANCEL_FAILED_MANUAL_INTERVENTION_REQUIRED` (OP L1364, L1381, L1407, L1421, L1439, L1715, L4598, L4613, L4624) | LOG | the outcome each route announces | AS-03, AS-08, AS-14 |
| 59 | names `max_429_retries`, `retried_16388`, `rejection_reason`, `suppress_alert` (OP L1316, L1318; EE L65; OP L4400) | NAM | weak intent: a 429 budget; one 16388 retry; soft-failure reason; caller-sent alert | AS-03, AS-04, AS-08 |
| 60 | A01 to A09 AUDIT records of the 43 inherited items (algocore_system `2a43913`) | REC | the owners' findings and what each asks of A10 | AS.2.3 and the records named there |
| 61 | Decision Register D-48, D-49; Open Issues Register; Audit Findings Register (searched) | RAMA | scope and boundaries; no statement on this part's subjects | AS.1 (h) |
| 62 | `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/02_REPOSITORY_AND_FILE_MAP.md` L1796 to L1938 (algocore_system) | DOC | existing technical record's account of the six modules | AS-32 |
