##### KE-14 — Seven texts of the kill switch's module and class do not describe its code (ISSUE (minor))
- **Area and flow:** the docstrings, comments and log texts of KS.
- **Issue category:** intended against actual (documented behaviour that the code does not implement); consistency across components.
- **Intended behaviour and source:** (1) "retried infinitely", "MARKET orders" (KS L1075-1081) against the limit of 2 hours and the LIMIT order with a buffer (KS L81-98, L1366-1383) (IC-03). (2) "Does not send Telegram alerts" (KS L62) against its five alert calls (IC-05). (3) "manual resume() only" (KS L61), "Operator must call resume() to clear" (KS L1008, L1045) and "Emergency kills ... require manual --resume" (KS L119-121) against the clear by date (IC-04). (4) The WARNING "re-running cancellation" (KS L738-742) while a running worker makes the second call do nothing (IC-16). (5) KS8, the event "on every state change including resume()" (KS L29-31), against the two automatic clears without an event (KE-17). (6) The class example `order_placer.cancel_all_open` (KS L245), a method that does not exist (A10 AX-06). (7) The comment that the old `_is_position_flat` is "subsumed" (KS L2087-2090), while the function stands unused (KS L1308-1343; A04 PR-13). HISTORICAL.
- **Actual code path:** the lines above; the note of 22-Jul-2026 (KS L44-54, L59-60) marks older texts as superseded, but none of these seven.
- **Actual behaviour and effective value:** FACT: the code follows the later source in each pair.
- **Evidence:** KW-S031, KW-S034, KW-S038, KW-S040, KW-S042, KW-S056, KW-S060, KW-S064, KW-S066, KW-S082.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT: not considered (texts, no failing mechanism).
- **Severity or impact:** minor: basis, no order, exit, state or alert changes.
- **Owner:** A13; A10 (AX-06) and A04 (PR-13) for the shared points, unchanged.
- **Cross-reference:** KW-P10; IC-03, IC-04, IC-05, IC-16; KE-09 (the texts on later positions, which concern an effect).
- **Rama:** not needed.

##### KE-15 — A position under the product NRML is "flattened" with a delivery order that does not offset it, and the alert names the intraday fallback (ISSUE (latent))
- **Area and flow:** the product of the exit in the first pass and the sweep (KS L1846-1852, L1978-1984) and the message for a product outside the known ones (KS L1385-1435).
- **Issue category:** logic and calculation; intended against actual; consistency across components.
- **Intended behaviour and source:** H-5: exit "under the SAME product the position is held in", because the broker nets per product, so that another product leaves the position "AND a fresh naked MIS short is created" (KS L1978-1983); "A KNOWN non-intraday product (NRML) exits under its own intent" (KS L1848-1851); the ruling: an unknown product is flattened with a CRITICAL, "never silently spare" (KS L1395-1407, IS-027, IS-118). HISTORICAL.
- **Actual code path:** CON L5-10 (NRML to DELIVERY); ZA L578-602 (DELIVERY to CNC under the committed settings); KS L1402-1408 (the text).
- **Actual behaviour and effective value:** FACT: the exit of an NRML position goes out as CNC, a third product; the message says "under the INTRADAY fallback". INTERPRETATION: by H-5's own reason the NRML position stays, and a sale opens a delivery sale beside it. With `force_intraday_only` on, every exit goes out as MIS (A04 PR-07).
- **Evidence:** KW-S048; A01 M-30 and A04 PR-07 (inherited).
- **Result and classification:** ISSUE (latent). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) fails: the documented set-up does not produce the product ("on this account NRML should not exist at all", KS L1746-1748). Not given.
- **Severity or impact:** latent: basis, no order of this system uses the product.
- **Owner:** A13 (the flatten's use of the table and the text); A04 (the mapping and the coercion, unchanged).
- **Cross-reference:** A04 PR-07 (disposition A for A13), A01 M-30; KW-S048.
- **Rama:** not needed.

##### KE-16 — Without a last price the flatten sends a MARKET order without market protection, which the broker's published rule says is refused (ISSUE)
- **Area and flow:** `_marketable_exit_params` and the three `place_order` calls of the flatten (KS L1366-1383, L1882-1890, L1994-2002, L2109-2117).
- **Issue category:** intended against actual (an external rule); failure handling (examined: consistency across components).
- **Intended behaviour and source:** FIX-181: a LIMIT order through the last price, "else MARKET" (IS-026, IS-051): MATCH part. FACT (web, read on 21-Dec-2026 for A12 and recorded there): market orders need a market protection from 1 April 2026; the design of 03-Sep-2026 for the end-of-day exits asks for a fallback that is not a bare MARKET order (IS-197). HISTORICAL apart from the web fact.
- **Actual code path:** KS L1377-1379; no caller of KS passes `market_protection`; ZA L639-654 leaves the field out.
- **Actual behaviour and effective value:** FACT: every failure of the price read, and a price of 0, gives a MARKET order without a price band; the failure itself is not logged (KW-S037). INTERPRETATION: under the published rule the order is refused, goes to the retry list and is tried again with a new price read after 5, 15 and then every 45 seconds; the position has lost its stop and target meanwhile (KE-10).
- **Evidence:** KW-S037, KW-S052, KW-S056; A04 OA-16; A12 EQ-08, AR-16.
- **Result and classification:** ISSUE, with a MATCH part. FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established: the broker's answer is known from a published page and legacy notes only (the A12 AUDIT's reading for EQ-08). Not given.
- **Severity or impact:** not minor: an emergency exit can be refused. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13 (the flatten's fallback); A04 (OA-16, the adapter's default, unchanged).
- **Cross-reference:** A04-17 (whose Owner field names A13); A12-03 (the same question for the exits of the end of the day and the reconciler; it does not name the kill switch).
- **Rama:** not needed to classify. A12-03, which Rama answered OPEN, is the same question for two other parts; it is not asked again here.

##### KE-17 — The ways in which a kill ends leave unequal traces: the automatic clears publish no event and send no message, and `resume` leaves no record of what it cleared (ISSUE)
- **Area and flow:** `clear_stale_state`, `auto_clear_scheduled_kill` (KS L315-429), `_record_cleared_kill` (KS L443-478) and `resume` (KS L756-789).
- **Issue category:** consistency across components; weakness (an incomplete trace); intended against actual.
- **Intended behaviour and source:** KS8: the event "on every state change including resume()" (IS-005; M18 L100-120, IS-075); the clear of an earlier day's kill rests on "the EOD report's analysis of what was cleared", for which the row in `system_events` is to give that report its data (IS-013); `resume` asks for a name "required for audit trail" (IS-015); the design asks for a message for each kind of resume (DS L614-638, IS-099). HISTORICAL.
- **Actual code path:** KS L343-363, L410-428 (row and log line, no event, no message); KS L778-789 (row overwritten, event and INFO line without the former reason).
- **Actual behaviour and effective value:** FACT: an automatic clear is kept in `system_events` with the former state, reason, actor and time. FACT: a clear by `resume` is not; the former reason is overwritten in the only row and stands in neither the event nor the log line (KW-S067). FACT: no route sends a message to the operator; the clear script prints to the console. FACT: no code of the baseline reads the `KILL_AUTO_CLEARED` rows (RR-S102).
- **Evidence:** KW-S003, KW-S066, KW-S067, KW-S080; RR-S095 to RR-S097, RR-S102.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: for the missing event (a) fails (the two clears hold no publish call). Not given.
- **Severity or impact:** not minor: the record on which the unattended restart rests (IS-013) has no reader, and after `resume.sh` the cause of the cleared kill is found in the log files only.
- **Owner:** A13; A16 and A18 (a reader of the rows, if one is wanted).
- **Cross-reference:** KW-P09; RR-P10; RV-01 (the clear itself); A03 Q-03 (the undocumented event name).
- **Rama:** not needed to classify.

##### KE-18 — At the two-hour limit only the first failed exit of the sweep is reported to the operator: all swept positions share one alert key (ISSUE)
- **Area and flow:** the escalation at the retry limit (KS L2022-2040, L1478-1519) for positions from the sweep (KS L2009-2011).
- **Issue category:** logic and calculation; failure handling (alerts).
- **Intended behaviour and source:** "escalate trades that could not be exited ... via CRITICAL Telegram, with a per-trade 5-min dedup" (KS L1479-1483, IS-028). HISTORICAL.
- **Actual code path:** KS L2010 (`"sweep"` as the trade ID of every swept position); KS L1492-1495 (the key is the trade ID).
- **Actual behaviour and effective value:** FACT: the second and every further swept position that still fails at the limit is skipped, because the key "sweep" was stamped a moment before; the alert is sent once, at the limit, so the skipped ones are not sent later. The log names all of them.
- **Evidence:** KW-S056.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) not established: no source names two positions without a local trade whose exits fail for two hours. Not given.
- **Severity or impact:** not minor: a CRITICAL message about an open position is lost. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13.
- **Cross-reference:** KW-P07 (KW-S056).
- **Rama:** not needed.

##### KE-19 — Whether a kill, a clear by an operator, a failed write or an unfilled flatten order ever happened in live use (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the runtime occurrence of every path of this part.
- **Issue category:** none (examined: failure handling).
- **Intended behaviour and source:** not applicable. The legacy records make claims that do not all agree: about 25 kills up to 25-Jul-2026 (IS-130; KS L950-951), "HARD_KILL has never fired" (A12 EQ-26, from `docs/MASTER_PENDING_01-Aug-2026.md` L1656), a planned pause on 16-Jul-2026 (IS-141). HISTORICAL.
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no database, log or broker record of the legacy period is in the baseline.
- **Evidence:** KW-U01, KW-U02, KW-U03; IV-S036.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** none claimed.
- **Owner:** A13.
- **Cross-reference:** BK-10, RV-16 (the same limit for the other parts).
- **Rama:** not needed; no recollection is asked for.

##### KE-20 — The flatten writes no order row and no closure source, although two texts name it as the writer of `OWN_KILL`; its closes are later booked as somebody else's (ISSUE (minor))
- **Area and flow:** the trace of the flatten's exits (KS L1521-1552, L1855-1909, L1985-2011) and the closure vocabulary (`core/closure_source.py` L46).
- **Issue category:** intended against actual (documented behaviour that the code does not implement); consistency across components.
- **Intended behaviour and source:** `OWN_KILL`: "kill-switch flatten / orphan sweep", written by `kill_switch` (IS-235, IS-241); the build order leaves it to the caller of `close_trade` to say so (IS-242). HISTORICAL. This answers A12's question whether a writer was intended: the texts name one.
- **Actual code path:** KS writes `EXITING` on the trade and CANCELLED on the resting legs only; no line of KS names `closure_source` or inserts an order.
- **Actual behaviour and effective value:** FACT: the trade that the flatten closes is found flat by the reconciler and booked there as CLOSED_MANUAL with the source EXTERNAL_UNATTRIBUTED and the message for a close by the broker or by hand (A12 AR-07, AR-08). FACT: a swept position has no row at all. INTERPRETATION: after a HARD_KILL the records and messages point to an operator or the broker, not to the kill.
- **Evidence:** KW-S054, KW-S057, KW-S089; A12 EQ-26, AR-07, AR-08, AR-26.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails (no code writes the value). Not given.
- **Severity or impact:** minor for A13's part, the missing value: basis, no order or exit changes and the column is read by the dashboard and the backfill only (A12 AR-08); the CRITICAL message with the wrong cause is A12 AR-07.
- **Owner:** A13 (the writer that the texts name); A12 (AR-08, the vocabulary and the booking, unchanged).
- **Cross-reference:** A12 AR-07, AR-08 (which hand the question to A13), EQ-26; A11-68 (the same text, context).
- **Rama:** not needed.
