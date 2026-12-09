OPEN = "(OPEN POINT — for Claude"
CONF = "(CONFLICT — reported to Claude"

OPS = [
# ---------------- D-17 clean-up of section AE.1 ----------------
("sub", "- **Inputs read (working inputs, not evidence; D-17):** the common brief, the common audit brief and the part AE brief; the A10 AUDIT part plan, Revision 3 (approved by Rama, 09-Dec-2026); the 52 manifest rows with part = AE; Document 04, section 5 (5.1 to 5.5).",
 "- **Inputs read (working inputs, not kept: D-17):** the A10 AUDIT part plan, Revision 3 (approved by Rama, 09-Dec-2026), and the 52 rows of its allocation manifest allocated to part AE; Document 04, section 5 (5.1 to 5.5)."),

# ---------------- AE.2 dispositions ----------------
("corr", "CONFIRMED; EXTENDED: Rama's RS-24 (24-Nov-2026) states that a rate-limit retry was meant to retry only the order",
 "CONFIRMED; EXTENDED: Rama's RS-24 (24-Nov-2026), an answer on the signal's screening, read as meaning that a rate-limit retry retries only the order (INTERPRETATION for A10's records)",
 "AE check A.1, AE-07"),
("corr", "No A10 result is counted: LR-22 is A09's records observation, and the timeout body is part AS's (A10-AP-24)",
 "No A10 result is counted: LR-22 is A09's records observation, and the timeout body is part AX's (A10-AP-24; AX-01)",
 "AE check A.1, row A09 LR-22"),

# ---------------- AE-02 ----------------
("corr", "whose holding is intended (MATCH part) and whose unwired recovery is A04 CS-08's and part AS's (A10-AP-24).",
 "whose holding is intended (MATCH part) and whose unwired recovery is A04 CS-08's and part AX's (A10-AP-24; AX-01).",
 "AE check E.2, pointer fixes"),
("sub", "(5) `FundManager.release` docstring (`capital/fund_manager.py` L637-647; A09's): returns `False` for an id \"not found (already released or unknown). Idempotent.\" All HISTORICAL.",
 "(5) `FundManager.release` docstring (`capital/fund_manager.py` L637-647; A09's): returns `False` for an id \"not found (already released or unknown). Idempotent.\" (6) For MATCH part (iv), A10's own FIX-068 comment, OP:1434-1437 (\"Do NOT mark FAILED, do NOT release capital\"), states the timeout route's holding inside the placer, alongside A-2 (added at check: AE check A.1, AE-02). All HISTORICAL."),
("sub", "(iv) the timeout route keeps the reservation, as A-2 (later than OP-LM2) states, replacing OP-LM2's \"every BrokerError\" for that route (MATCH with a recorded conflict);",
 "(iv) the timeout route keeps the reservation, as A-2 (later than OP-LM2) states, replacing OP-LM2's \"every BrokerError\" for that route (MATCH with a recorded conflict) " + CONF + ": AX-01 part (ii) records the same MATCH with a recorded conflict, OP-LM2 against the timeout route; no count changes) " + OPEN + ": the AX check, its section E open point 1, proposes keeping it in AX-01 and having this part cite AX-01);"),
("corr", "part AS for `_handle_placement_failure`'s body and the timeout queue (A10-AP-19, A10-AP-24).",
 "part AS for `_handle_placement_failure`'s body (A10-AP-19; AS-08) and part AX for the timeout queue (A10-AP-24; AX-01).",
 "AE check E.2, pointer fixes"),

# ---------------- AE-03 pointers ----------------
("sub", "AE-12 (the threshold's wiring); part AL for the fill-time target recomputed from the fill (P3A).",
 "AE-12 (the threshold's wiring); part AL for the fill-time target recomputed from the fill (P3A; AL-20)."),

# ---------------- AE-04 ----------------
("corr", "INTERPRETATION: a `release_ltp` of 0.0 would set a BUY limit of 0.0 and the trade row's entry to 0.0, after which the slippage guard (which takes `release_ltp` as its LTP) sees a 100 % move and rejects the order (OP:1103-1192), so the case ends REJECTED with a trades row whose entry is 0.0.",
 "INTERPRETATION: a `release_ltp` of 0.0 sets a BUY limit of 0.0 (a SELL limit is unaffected: `max(entry − buffer, 0.0)`) and the trade row's entry to 0.0; if the route-2 trigger is positive the slippage guard sees a 100 % move and rejects the order (trade REJECTED); if it is not, both guards are skipped and the adapter's `ValueError` ends the call outside `_handle_placement_failure` (trade left PENDING; the caller releases). (The guard takes `release_ltp` as its LTP only when the route-2 trigger `entry.trigger_price`, SP:2263, is positive, OP:1103-1104; with no positive trigger the drift block is skipped too, `original_entry_price` 0.0 being falsy, OP:1203; the adapter's ZA13 check raises `ValueError` for a LIMIT price ≤ 0, `broker/zerodha_adapter.py` L2106-2109, A04's.)",
 "AE check A.1, AE-04"),

# ---------------- AE-05 ----------------
("corr", "the adapter's `_validate_place_order` (`broker/zerodha_adapter.py` L510, L530; A04's, contract only).",
 "the adapter's validation (`broker/zerodha_adapter.py` L555-560 calling `_validate_place_order`, defined at L2080-2137; docstring \"Raises: ValueError: invalid inputs (ZA13)\" L539-540; A04's, contract only).",
 "AE check A.1, AE-05 (1)"),
("sub", "quantity 0 or negative and a non-positive price pass the gate when the ratio allows and reach `create_trade` and the engine (the adapter's own validation, A04's, then applies).",
 "quantity 0 or negative and a non-positive price pass the gate when the ratio allows and reach `create_trade` and the engine (the adapter's own validation, A04's, then applies). INTERPRETATION (SQLite semantics, not run): a NaN entry, stop or target never reaches the adapter: `trades.entry_target_price`, `sl_initial`, `tgt_initial`, `margin_reserved` and `risk_amount` are `NOT NULL` (`core/schema.sql` L130-137) and SQLite stores a bound NaN as NULL, so `create_trade` raises an integrity error before the link and the PENDING write (the store is SQLite, `core/state_store.py` L55); no trade row; the caller releases (added at check: AE check A.1, AE-05 (2))."),
("corr", "INTERPRETATION: on the entry path the first input validation therefore runs after A10 has inserted the trades row, linked the signal and written PENDING, so an invalid input ends through the adapter's raise and the loop's failure route (part AS's) rather than \"BEFORE any state change\".",
 "INTERPRETATION: on the entry path the first input validation therefore runs after A10 has inserted the trades row, linked the signal and written PENDING, so an invalid input that the adapter refuses (side, non-positive quantity, LIMIT price ≤ 0) ends with the adapter's `ValueError` escaping `place()` outside every handler: the trade row stays PENDING with no broker order, and only the caller releases (FACT from the code: `ValueError` is not a `BrokerError`, so it passes the protocol's `except BrokerError`, P2-S028, and none of the loop's handlers, OP:1358-1475; the route-1 caller does not call `record_api_failure`, SP:1537, and the generic handler writes `PLACEMENT_FAILED` and releases, SP:1233-1243; the escape route itself is part AS's A10-AP-13, AS-02), rather than \"BEFORE any state change\".",
 "AE check A.1, AE-05 (1)"),
("sub", "KNOWN DEFECT not considered: no validation mechanism exists, so (a) fails.\n- **Severity or impact where established:** latent: basis — every case needs an input the committed callers do not produce",
 "KNOWN DEFECT not considered: no validation mechanism exists, so (a) fails. The ISSUE part is strengthened, not weakened, by the check's correction: the invalid-input route leaves a non-terminal PENDING trade row (added at check: AE check A.1, AE-05; result unchanged).\n- **Severity or impact where established:** latent: basis — every case needs an input the committed callers do not produce"),
("corr", "A10-AP-06 (both parts, P1-S118 and P2-S136); A06 WA-06; AE-11; AE-16; part AS for the loop's failure route that an adapter refusal takes.",
 "A10-AP-06 (both parts, P1-S118 and P2-S136); A06 WA-06; A06 WA-07 and A08 RT-19 (part AS's pointers to this record, with A09 PD-14); AE-11; AE-16; part AS for the escape route that an adapter refusal takes (AS-02, A10-AP-13).",
 "AE check E.1 point 3 and A.1, AE-05 (1)"),

# ---------------- AE-06 ----------------
("corr", "the trigger and stop each route passes (SP:1457, 2265, 2558).",
 "the trigger and stop each route passes (SP:1457, 2263, 2558).",
 "AE check A.1, AE-06 (1)"),
("corr", "`docs/SYSTEM_MAP.md` L1676-1678 (20-Jun-2026):",
 "`docs/SYSTEM_MAP.md` L1678-1679 (20-Jun-2026):",
 "AE check A.1, AE-06"),
("corr", "SP:2265 (route 2: the entry's trigger)",
 "SP:2263 (route 2: the entry's trigger)",
 "AE check A.1, AE-06 (1)"),
("sub", "INTERPRETATION: the move from the original trigger to the retest-confirmation price is then measured against a tolerance built from the structure stop.",
 "INTERPRETATION: the move from the original trigger to the retest-confirmation price is then measured against a tolerance built from the structure stop. INTERPRETATION from the code (bears on A10-U-03 and AE-16): the \"exception\" cause of a `None` includes the client-side limiter's own timeout (`BrokerRateLimitError` after `acquire`'s 30 s wait, `broker/rate_limiter.py` L177-223; `get_quote_raw` acquires before the call, `broker/zerodha_adapter.py` L1818), so under quote-bucket pressure the call first waits up to 30 s and then skips the guard with only a DEBUG line (added at check: AE check A.1, AE-06 (3))."),
("corr", "the code resolves it to a skip with no log at all on three of the four `None` causes",
 "the code resolves it to a skip with no log at all on four of the five `None` causes",
 "AE check A.1, AE-06 (2)"),

# ---------------- AE-07 ----------------
("corr", "(1) Rama, RS-24 (A07 AUDIT intent sources, 24-Nov-2026; RAMA (STATED)): on a rate-limit retry, \"keep the first screening decision and retry only the order, because the screening had already been completed\".",
 "(1) Rama, RS-24 (A07 AUDIT intent sources, `A07_AUDIT_INTENT_SOURCES_2026-11-24.md` L842, 24-Nov-2026; question A07-Q15, recorded at A07 AUDIT L4648): \"option B: keep the first screening decision and retry only the order, because the screening had already been completed and repeating it on an order retry was considered unnecessary\"; its subject is the signal's screening: it does not state what should happen to A10's trades row, signal link or reservation on a retry, so its application to A10's records is INTERPRETATION, not RAMA (STATED) for A10's side.",
 "AE check A.1, AE-07"),
("corr", "FACT; RAMA (STATED); HISTORICAL; INTERPRETATION.",
 "FACT; HISTORICAL; INTERPRETATION (RS-24 as applied to A10's rows).",
 "AE check A.1, AE-07: label only"),
("corr", "against Rama's statement that only the order was meant to be retried (A10 side of RP-01's intent B) and against the \"idempotent\" reading of the comment for A10's own records (flow and state; duplicated trades rows per signal);",
 "against the reading of Rama's RS-24 (on screening) that only the order is retried (INTERPRETATION; A10 side of RP-01's intent B), and against the comment's \"idempotent\" for A10's own records (flow and state; duplicated trades rows per signal); the ISSUE stands on the flow-and-state weakness the code shows (duplicate trades rows, first attempt closed FAILED, link overwritten);",
 "AE check A.1, AE-07"),
("sub", "(d) fails: the code's outcome agrees with the comment's stated premise (nothing sent to the broker); the conflict with RS-24 is a conflict between sources; not given.",
 "(d) fails: the code's outcome agrees with the comment's stated premise (nothing sent to the broker); the conflict with RS-24 is a conflict between sources; not given. On the corrected reading RS-24 is not an intent source for A10's rows at all, so (c) rests only on the comment (added at check: AE check A.1, AE-07)."),

# ---------------- AE-08 pointers ----------------
("sub", "- **Cross-reference:** A10-AP-09; AE-07 (the link overwritten per attempt); part AL for A10-AP-35, A10-AP-36.",
 "- **Cross-reference:** A10-AP-09; AE-07 (the link overwritten per attempt); part AL for A10-AP-35, A10-AP-36 (AL-07, AL-19, which cite this record for the method facts and do not re-count them)."),

# ---------------- AE-09 pointers ----------------
("sub", "- **Cross-reference:** A10-AP-10; AE-01 (OP1 and the contract); part AS for OP9 against the protocol selection (A10-AP-03).",
 "- **Cross-reference:** A10-AP-10; AE-01 (OP1 and the contract); part AS for OP9 against the protocol selection (A10-AP-03; AS-01)."),

# ---------------- AE-10 pointers ----------------
("sub", "part AX for the consolidated concurrency map (P5-S030).",
 "part AX for the consolidated concurrency map (P5-S030; AX-09)."),

# ---------------- AE-11 ----------------
("sub", "(iii) latent: a NaN target, a non-positive SHORT target and an entry equal to the stop pass the gate (missing validation; A09 PD-09's and PD-14's A10 side).",
 "(iii) latent: a NaN target, a non-positive SHORT target and an entry equal to the stop pass the gate (missing validation; A09 PD-09's and PD-14's A10 side); a NaN target passes the gate but is refused at insert by the trades table's NOT NULL column (A03's schema), so it ends with no trade row (`tgt_initial REAL NOT NULL`, `core/schema.sql` L133; SQLite stores a bound NaN as NULL: INTERPRETATION, library semantics, not run; the caller releases and marks `PLACEMENT_FAILED`; a SHORT target of 0.0 is not NULL and is stored) (added at check: AE check A.1, AE-11: narrowing of part (iii))."),
("sub", "- **Cross-reference:** A10-AP-12; AE-02 (single release); AE-03 (the drift replacement); AE-05; part AL for the fill-time target (P3A).",
 "- **Cross-reference:** A10-AP-12; AE-02 (single release); AE-03 (the drift replacement); AE-05; part AL for the fill-time target (P3A; AL-20 and section 7.5)."),

# ---------------- AE-12 ----------------
("sub", "Counted once with the wiring point: A10-AP-04 (the same wiring, allocated to part AX) — open point for Claude (AE.7).",
 "Counted once with the wiring point: A10-AP-04 (allocated to part AX) is disposed by AX-04, which counts only its remainder (`trigger_pct`, `step_pct`); this record holds the liquidity and drift wiring half (the AE and AX checks agree: AE check E.1 point 2; AX check A.1, AX-04); the `smart_tgt.enabled` half is AL-06 (ii) and AS-11 (iii)."),
("sub", "- **Cross-reference:** A02 K-08, K-29; A07 XS-21; A09 XC-01; A10-AP-04 (part AX); AE-34 (the check's body as written).",
 "- **Cross-reference:** A02 K-08, K-29; A07 XS-21; A09 XC-01; A10-AP-04 (part AX; AX-04); AE-34 (the check's body as written)."),

# ---------------- AE-15 ----------------
("sub", "- **Intended behaviour and source:** as in AE-02 to AE-07 and AE-11; the comments calling routes 2 and 3 dormant (SP:2236-2240, SP:2539-2542) are runtime claims, UNKNOWN.",
 "- **Intended behaviour and source:** as in AE-02 to AE-07 and AE-11; the comments calling routes 2 and 3 dormant (SP:2236-2240, SP:2539-2542) are runtime claims, UNKNOWN. Beside them, HISTORICAL runtime claims of the legacy `docs/audit/integrity_audit_2026.md`: L1218-1220 for route 2 (\"dead branch ... measured `slippage_protection` lines = 0 ever\") and L1225-1227 (\"fail-open when no LTP\"; the liquidity check \"never runs — IA-P4-01\"), legacy records of measurements whose underlying logs do not survive in the material read: UNKNOWN / NOT ESTABLISHED stays correct (Document 06, section 4.2) (added at check: AE check A.1, AE-15)."),

# ---------------- AE-16 ----------------
("corr", "a client-side limiter timeout instead raises `BrokerRateLimitError`, and on route 1 the re-queued signal meets the test again on its next call.",
 "a client-side limiter timeout on the order token instead raises `BrokerRateLimitError` (a limiter timeout on a quote read does not raise out of `place()`: `_fetch_ltp` swallows it, OP:4059-4064, AE-06), and on route 1 the re-queued signal meets the test again on its next call.",
 "AE check A.1, AE-16 (2)"),
("sub", "FACT: on a trading holiday the test returns `True` and the decline text names the cut-off time (P1-S066).",
 "FACT: on a trading holiday the test returns `True` and the decline text names the cut-off time (P1-S066). The square-off comparison (added at check: AE check A.1, AE-16 (3)): the YAML states that 15:17 is \"NOT the primary MIS square-off\" (L49-53) and that the primary MIS square-off is 15:09 (L58-74, 28-Aug / 03-Sep-2026), with \"CAS also accepts NO orders 15:15-15:20\" (L72-73); the cut-off's value against the primary square-off is AE-36 (added at check: AE-M01). FACT (A10 side; added at check: AE check A.1, AE-16 (4)): at the committed wiring the kill switch itself turns on at 15:15: `main.py` L3009-3010 passes `circuit_breaker.force_close_time: \"15:15\"` (YAML L738-740) and a callback that calls `kill_switch.soft_kill(reason=\"circuit_breaker_force_close_15:15\")` (`main.py` L688-701, FIX-128 Fix C) to the order monitor (A04's; fired once a day from its loop, `broker/order_monitor.py` L180-248; firing latency is runtime, UNKNOWN); once the soft kill is active, `is_active(\"entry\")` is True and the A-3 re-check (OP:1335-1343) refuses every later loop iteration, so the quote waits and every 429 retry after 15:15 are already bounded by A-3. INTERPRETATION: the residual case is narrower than stated above: a submission after 15:15 is possible only when the last A-3 check ran before the soft kill took effect and the order-token wait and request inside `engine.execute` (adapter `acquire` ≤ 30 s, L622; HTTP timeouts) then carried it past 15:15, or when the monitor fires late. FACT (added at check: AE check A.1, AE-16 (1)): every route checks `is_entry_allowed` (`entry_end` 15:00) immediately before its placement path (SP:911, 2043, 2400; `core/market_windows.py` L143-150; YAML L47), and the per-strategy window too (SP:977, 2078, 2420), so a call reaches OP:1077 only if it passed a 15:00 window check."),
("corr", "while the kill switch, guarding the same window, was moved inside the loop by A-3 (intended against actual; time logic).",
 "while the kill switch, guarding the same window, was moved inside the loop by A-3 and shares the 15:15 bound through the force-close soft kill, so the ISSUE rests on the narrowed residual and on the stated \"before broker placement\" purpose (intended against actual; time logic).",
 "AE check A.1, AE-16 (4)"),
("sub", "All four hold on one reading; not given, as in the A09 AUDIT's treatment of contested readings (A09 AUDIT section 1.6) — for ChatGPT's review and Claude's decision.",
 "All four hold on one reading; not given, as in the A09 AUDIT's treatment of contested readings (A09 AUDIT section 1.6) — for ChatGPT's review and Claude's decision. The check agrees that it is not given but disagrees with the framing \"all four hold on one reading\": (a) holds; (b) holds only for the narrowed residual (a submission after 15:15 whose last A-3 check came before the soft kill took effect); (c) is not established on either reading: the texts name \"signals delayed in rate limiter\" (OP:1074; the test docstring L6) and \"rate limiter or entry gate\" (`core/market_windows.py` L182), whose subject is the signal, the entry gate lies before `place()`, and a pre-`place()` rate-limiter delay mechanism existed (FIX-007's re-queue of signals on an exhausted order bucket, SP:415-426, unwired at the baseline); \"absolute last moment to place order\" (YAML L48; `core/market_windows.py` L28, L181) states what the deadline means, not that this check handles a delay arising after it, the standard applied in AE-03 (c); and the case needs some 12 minutes or more between the 15:00 window check and the cut-off test, then an order-token wait that straddles the soft kill; (d) would hold on the strict reading but is moot. The check's suggested wording: \"KNOWN DEFECT considered: (a) holds; (b) holds for the residual case only; (c) not established (the sources name delays of the signal before placement, and 'absolute last moment' states the deadline's meaning); not given.\" (AE check E.1 point 1) " + OPEN + ": the KNOWN DEFECT reading and framing of AE-16)."),
("corr", "latent: basis — the case needs limiter waits or 429 answers in the minutes around 15:15 (server answers whose occurrence is not established); no runtime evidence read (A10-U-04, AE-15).",
 "latent: the case needs a delay of at least about 12 minutes between the 15:00 entry-window check and the cut-off test, followed by limiter waits or 429 answers (each quote ≤ 30 s plus HTTP timeouts 5 s + 10 s, `config/broker_limits.yaml` L31-33; each 429 penalty ≤ 5 s, L35-40); no runtime evidence read (A10-U-04, AE-15).",
 "AE check A.1, AE-16 (1)"),
("sub", "- **Owner:** A10 (the test's position); A04 (the limiter and its waits; RL-16, RD-34 unchanged); A01 (`MarketWindows`; B-36 unchanged); part AS (the loop's body).\n- **Cross-reference:** A01 B-36; AE-21 (the kill-switch re-check, MATCH); part AS (A10-AP-13, A10-AP-14 for the loop).",
 "- **Owner:** A10 (the test's position); A04 (the limiter and its waits; RL-16, RD-34 unchanged); A01 (`MarketWindows`; B-36 unchanged); part AS (the loop's body: AS-03, AS-22).\n- **Cross-reference:** A01 B-36; AE-21 (the kill-switch re-check, MATCH); part AS (A10-AP-13, A10-AP-14 for the loop: AS-02, AS-03); AE-36 (the cut-off's value against the primary MIS square-off; added at check: AE-M01)."),

# ---------------- MATCH rows ----------------
("sub", "MATCH (with a recorded conflict: module 21's mandatory kill switch against the locked optional parameter; the locked text governs by its own rule): OP-LM1's \"last thing before the adapter call\" is met by the A-3 re-check, the first check now preceding the quote I/O as A-3 explains (the stale \"~:944\" is AE-09).",
 "MATCH (with a recorded conflict: module 21's mandatory kill switch against the locked optional parameter; the locked text governs by its own rule): OP-LM1's \"last thing before the adapter call\" is met by the A-3 re-check, the first check now preceding the quote I/O as A-3 explains (the stale \"~:944\" is AE-09) " + CONF + ": AS-21 (part AS) counts the same A-3 re-check, OP:1320-1343, as a MATCH against OP-LM1)."),
("corr", "the V3 gap map: the order path \"never derives an SL — it accepts `sl_price` as an input parameter the whole way down\"",
 "the V3 gap map (`docs/v3/V3_STEP7_ENTRY_ENGINE_GAPMAP.md` L27): the order path \"never derives an SL — it accepts `sl_price` as an input parameter the whole way down\"",
 "AE check A.2, AE-32: the sentence is at L27, not L12-20"),
("sub", "MATCH: every parameter the engine needs is passed, from the sources P1-S084 names; the stop is passed unchanged, as the V3 gap map states; the unrounded prices are snapped at the adapter as the comment states (A09 PD-13 and A04 OA-37 keep their records).",
 "MATCH: every parameter the engine needs is passed, from the sources P1-S084 names; the stop is passed unchanged, as the V3 gap map states; the unrounded prices are snapped at the adapter as the comment states (A09 PD-13 and A04 OA-37 keep their records) " + CONF + ": AS-26 (part AS) counts the same finding, prices passed unrounded with the adapter as the sole snap point, OP:928-931, as a MATCH)."),
("sub", "MATCH (A10 side of PD-27): the order type and the values reach the engine as handed. The guard's trigger on this route is AE-06 (ii). Categories examined: intended against actual, flow and state. Owner A10; A09 (PD-27 unchanged); part AS (the protocol's MARKET handling) |",
 "MATCH (A10 side of PD-27): the order type and the values reach the engine as handed. The guard's trigger on this route is AE-06 (ii). Categories examined: intended against actual, flow and state. Owner A10; A09 (PD-27 unchanged); part AS (the protocol's MARKET handling: AS-15, AS-19) |"),
("sub", "Recorded elsewhere: the unpassed settings (AE-12; A10-AP-04, part AX); the unvalidated protocol default (part AS, A10-AP-03); the IC8 comments (AE-09).",
 "Recorded elsewhere: the unpassed settings (AE-12; A10-AP-04, part AX: AX-04); the unvalidated protocol default (part AS, A10-AP-03: AS-01); the IC8 comments (AE-09)."),

# ---------------- AE-36 (added at check: AE-M01), placed after AE-16 ----------------
("sub", "- **Rama:** a draft question (AE.8, Q5).\n\nSTATUS: DONE (AE-01 to AE-16)",
 "- **Rama:** a draft question (AE.8, Q5).\n\n"
 "##### AE-36 — The FIX-073 cut-off (15:15) now lies after the primary MIS square-off (15:09): its stated purpose, no position opened after the EOD square-off, was written against 15:17 and was not revisited when the primary square-off moved (latent; proposed ISSUE) (added at check: AE-M01) " + OPEN + ": whether it becomes a record, its classification and whether its draft question goes to Rama with Q5)\n"
 "- **Area and flow:** `place()`'s EOD cut-off (OP:1073-1097) as the last time guard of the entry; the value it reads (`trading_hours.eod_entry_cutoff`, through `MarketWindows`), against the square-off times in the same configuration section.\n"
 "- **Issue category:** Intended against actual (FIX-073's purpose); Consistency across components (two time keys whose relation no source reconciles after 28-Aug-2026).\n"
 "- **Intended behaviour and source (HISTORICAL):** OP:1073-1075 \"Prevents signals delayed in rate limiter from opening positions after EOD squareoff time (broker RMS penalty risk)\"; `core/market_windows.py` L28-30, L181-185 (\"after EOD squareoff has started\"; \"Default cutoff is 15:15 IST (2 minutes before EOD squareoff at 15:17)\"); YAML L48 \"absolute last moment to place order\". Later sources: YAML L49-53 (corrected 28-Aug-2026) \"15:17 ... NOT the primary MIS square-off ... Primary MIS safety is mis_squareoff_* below\"; YAML L58-74 `mis_squareoff_cutoff: \"15:09\"` (03-Sep-2026), \"CAS also accepts NO orders 15:15-15:20\". Earlier source accepting the value: YAML L46 (29-Jun) \"eod_entry_cutoff stays 15:15 (separate mechanism, out of scope)\", written before the MIS change.\n"
 "- **Actual code path and behaviour:** FACT: the cut-off test is `now.time() >= 15:15` (OP:1077; `core/market_windows.py` L190); nothing in `place()` reads `mis_squareoff_cutoff`. FACT: every route's entry window closes at 15:00 before `place()` is called (SP:911, 2043, 2400; per-strategy windows end at 15:00 or earlier). INTERPRETATION: a call that passed its 15:00 window check and reaches OP:1077 between 15:09 and 15:15 passes the cut-off and can open a MIS position after the primary MIS square-off has run; the 15:15 value no longer sits \"2 minutes before\" the square-off its comment names. The MIS module's own role labels (`orders/mis_autosquareoff.py` L26-35, 28-Aug / 03-Sep-2026; A12's file; HISTORICAL) place the two primary passes at 15:03 and 15:06 (cut-off 15:09 minus offsets), so on that text the gap opens at 15:06. The 15:15 force-close soft kill (`main.py` L688-701, L3009-3010) coincides with the cut-off and does not close the gap before 15:15. Production-effective values: UNKNOWN / NOT ESTABLISHED.\n"
 "- **Evidence:** the lines above; A02 K-36 (keys matched, values not compared; unchanged); A01 B-36 (unchanged).\n"
 "- **Result and classification (proposed at check):** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. Basis: a conflict between the cut-off's stated purpose and the later square-off configuration, which the code resolves by the older value. KNOWN DEFECT: (a) holds; (b) holds for the case; (c) arguable (the comment states the case; its arising needs an upstream delay not established); (d) fails (YAML L46 keeps 15:15 as a separate mechanism); not given.\n"
 "- **Severity or impact where established:** latent: the case needs a delay of about six to nine minutes or more between the 15:00 window check and the cut-off test (no runtime evidence).\n"
 "- **Owner:** A10 (its use of the cut-off and the FIX-073 comment); handoffs: A12 (the MIS square-off, receiving side), A02 (the keys; K-36 unchanged), A01 (`MarketWindows` docstring; B-36 unchanged).\n"
 "- **Cross-reference:** AE-16 (a separate mechanism: the value, not the test's position; AE-16's interpretation cites this record instead of comparing only with 15:17); A01 B-36; A02 K-36.\n"
 "- **Rama:** a draft question (AE.8, Q6).\n\nSTATUS: DONE (AE-01 to AE-16)"),

# ---------------- AE.5 handoffs ----------------
("sub", "| Part AS (within A10) | the loop's failure route taken by an adapter refusal of invalid inputs (AE-05); `_handle_placement_failure`'s body cited at AE-01, AE-02 (A10-AP-19); the protocol selection behind OP9 (AE-09; A10-AP-03) | AE-01, AE-02, AE-05, AE-09 |",
 "| A12 (square-off), A02 (configuration), A01 (`MarketWindows`) | the 15:15 cut-off against the 15:09 primary MIS square-off: A12 the square-off passes (`orders/mis_autosquareoff.py` L26-35), A02 the keys (`config/system_config.yaml` L46-74; K-36 unchanged), A01 the `MarketWindows` docstring (`core/market_windows.py` L28-30, L181-185; B-36 unchanged) (added at check: AE-M01) | AE-36 |\n"
 "| Part AS (within A10) | the escape route taken by an adapter refusal of invalid inputs (AE-05; AS-02, A10-AP-13); `_handle_placement_failure`'s body cited at AE-01, AE-02 (A10-AP-19; AS-08); the protocol selection behind OP9 (AE-09; A10-AP-03; AS-01) | AE-01, AE-02, AE-05, AE-09 |"),
("sub", "| Part AL (within A10) | the fill-time target recomputed from the fill (the carve-out, P3A), which bears on what the R:R gate's test of the signal-time target protects (AE-11 (ii)); `record_entry_fill`'s status guard and second transaction (A10-AP-35, A10-AP-36), whose method facts AE-08 records | AE-08, AE-11 |",
 "| Part AL (within A10) | the fill-time target recomputed from the fill (the carve-out, P3A; AL-20 and section 7.5), which bears on what the R:R gate's test of the signal-time target protects (AE-11 (ii)); `record_entry_fill`'s status guard and second transaction (A10-AP-35, A10-AP-36; AL-07, AL-19), whose method facts AE-08 records | AE-08, AE-11 |"),
("sub", "| Part AX (within A10) | A10-AP-04 (configuration wiring), which covers the same unpassed settings as AE-12: count once at assembly; the concurrency map for the sector counters (AE-10; P5-S030); A10-U-01 (production configuration) | AE-10, AE-12 |",
 "| Part AX (within A10) | A10-AP-04 (configuration wiring): AE-12 holds its liquidity and drift half and AX-04 its remainder, counted once; the concurrency map for the sector counters (AE-10; P5-S030; AX-09); A10-U-01 (production configuration; AX-03) | AE-10, AE-12 |"),
("sub", "No handoff to A11, A12 or A13: the pre-submission range reaches no protective-leg, square-off or reconciliation code; A13's kill switch is met only as calls (AE-21) and as the FIX-191 counter consequence (AE-01), which needs no action.",
 "No handoff to A11 or A13: the pre-submission range reaches no protective-leg, square-off or reconciliation code; A13's kill switch is met only as calls (AE-21) and as the FIX-191 counter consequence (AE-01), which needs no action. The one A12 handoff (above) belongs to AE-36 (added at check: AE-M01)."),

# ---------------- AE.6 totals ----------------
("sub", "- Records: 31 counted IDs: **ISSUE 15** (AE-01 to AE-14, AE-16), **UNKNOWN / NOT ESTABLISHED 1** (AE-15), **MATCH 15** (AE-21 to AE-35). Not used: AE-17 to AE-20.",
 "- Records: 32 counted IDs: **ISSUE 16** (AE-01 to AE-14, AE-16, and AE-36, added at check: AE-M01, proposed ISSUE (latent) " + OPEN + ": whether AE-36 becomes a record; without it, 31 IDs and ISSUE 15)), **UNKNOWN / NOT ESTABLISHED 1** (AE-15), **MATCH 15** (AE-21 to AE-35). Not used: AE-17 to AE-20. Re-counted by script at assembly."),
("sub", "carrying \"latent\" as the whole record's word: 6 (AE-04, AE-05, AE-06, AE-13, AE-14, AE-16);",
 "carrying \"latent\" as the whole record's word: 7 (AE-04, AE-05, AE-06, AE-13, AE-14, AE-16, AE-36 (added at check: AE-M01));"),
("sub", "AE-12 ((a) fails), AE-16 (contested: all four hold on one reading of \"rate limiter\" in FIX-073's comment; (c) fails on the other).",
 "AE-12 ((a) fails), AE-16 (contested: all four hold on one reading of \"rate limiter\" in FIX-073's comment; (c) fails on the other; the check: (c) not established on either reading " + OPEN + ": AE-16's KNOWN DEFECT framing)), AE-36 ((a), (b) hold; (c) arguable; (d) fails; added at check: AE-M01)."),
("sub", "- Draft questions for Rama: 5 (AE.8; not asked).",
 "- Draft questions for Rama: 5 (AE.8; not asked), and Q6 added at check (AE-M01) " + OPEN + ": whether Q6 is put with Q5).\n"
 "- The check (summary): 31 records checked, 24 CONFIRMED and 7 CORRECTED (AE-04, AE-05, AE-06, AE-07 (label only), AE-11 (narrowing of part (iii)), AE-16 (facts and severity basis), AE-32 (one citation)), none NOT SUPPORTED or OUT OF SCOPE; the inline A09 LR-22 row CONFIRMED with one pointer correction; 52 of 52 items disposed once (script); one missed issue, AE-M01, carried as AE-36; no correction changes a result class. The corrections are carried in place with the draft wording kept."),

# ---------------- AE.7 open points -> outcomes ----------------
("sub", "- **Open points for Claude:** (1) AE-12 holds A10's side of A02 K-08, K-29, A07 XS-21 and A09 XC-01 and overlaps A10-AP-04 (part AX): the assembly should count the wiring finding once and keep the inherited items' dispositions here; (2) AE-16 is a finding outside the STUDY's points, found while auditing A01 B-36's call site; B-36 is disposed by AE-16 (its MATCH part), not by a MATCH row; (3) AE-16's contested KNOWN DEFECT reading; (4) AE-08 records the OrderManager method facts of `update_order_status` and `record_entry_fill` because A10-AP-09 is allocated here, while their callers and A10-AP-35 and A10-AP-36 are part AL's: part AL should cite AE-08, not re-count; (5) AE-05 covers both parts of A10-AP-06 (`place()` and the protocols); part AS should not dispose of P2-S136 again; (6) AE-11 (ii) depends on part AL's account of the fill-time target (carve-out) for what the gate protects.",
 "- **Cross-part arrangements and their outcomes:** (1) AE-12 holds A10's side of A02 K-08, K-29, A07 XS-21 and A09 XC-01 and the liquidity and drift wiring half of A10-AP-04; AX-04 counts only the remainder (counted once); (2) AE-16 is a finding outside the STUDY's points, found while auditing A01 B-36's call site; B-36 is disposed by AE-16 (its MATCH part), not by a MATCH row; (3) AE-16's contested KNOWN DEFECT reading " + OPEN + ": the check's framing, AE-16); (4) AE-08 records the OrderManager method facts of `update_order_status` and `record_entry_fill` because A10-AP-09 is allocated here; part AL cites AE-08 and does not re-count (AL-07, AL-19); (5) AE-05 covers both parts of A10-AP-06 (`place()` and the protocols); part AS points A06 WA-07, A08 RT-19 and A09 PD-14 to AE-05 and does not dispose of P2-S136 again; (6) AE-11 (ii) rests on part AL's account of the fill-time target (AL-20; section 7.5, with the check's precisions)."),

# ---------------- AE.8 question Q6 ----------------
("sub", "Was 15:15 meant as the latest moment the order is sent to the broker, or the latest moment the system starts placing it?",
 "Was 15:15 meant as the latest moment the order is sent to the broker, or the latest moment the system starts placing it?\n"
 "- **Q6 (AE-36; added at check: AE-M01).** After the MIS square-off moved to 15:09, was 15:15 still meant as the last moment to send a new entry order? " + OPEN + ": whether Q6 is put with Q5)"),

# ---------------- AE.9 ----------------
("corr", "`docs/v3/V3_STEP7_ENTRY_ENGINE_GAPMAP.md` L12-20",
 "`docs/v3/V3_STEP7_ENTRY_ENGINE_GAPMAP.md` L12-20, L27",
 "AE check A.2, AE-32: the \"never derives an SL\" sentence is at L27"),
# ---------------- pointer IDs (assembly) ----------------
("sub", "as a lifecycle question (A10-AP-36, part AL).", "as a lifecycle question (A10-AP-36, part AL: AL-19)."),
("sub", "Production-effective values: UNKNOWN / NOT ESTABLISHED (A10-U-01, part AX).", "Production-effective values: UNKNOWN / NOT ESTABLISHED (A10-U-01, part AX: AX-03)."),
# ---------------- table bars escaped (formatting only) ----------------
("sub", "sl_fraction `min(|signal − sl| × frac, absolute_cap_rs)`", "sl_fraction `min(\\|signal − sl\\| × frac, absolute_cap_rs)`"),
("sub", "`SL_dist = |signal_trigger − sl_price|`; cap-only if SL missing; the guard compares", "`SL_dist = \\|signal_trigger − sl_price\\|`; cap-only if SL missing; the guard compares"),
# ---------------- another topic's IS number qualified (convention, section 1.7) ----------------
("sub", "(as A09 FL-25 records it, IS-593)", "(as A09 FL-25 records it, A09 IS-593)"),
]
