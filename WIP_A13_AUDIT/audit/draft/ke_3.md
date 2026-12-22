##### KE-14 — Ten texts of the kill switch's module and class do not describe its code (ISSUE (minor))
- **Area and flow:** the docstrings, comments and log texts of KS.
- **Issue category:** intended against actual (documented behaviour that the code does not implement); consistency across components.
- **Intended behaviour and source:** (1) "retried infinitely", "MARKET orders" (KS L1075-1081) against the limit of 2 hours and the LIMIT order with a buffer (KS L81-98, L1366-1383) (IC-03). (2) "Does not send Telegram alerts" (KS L62) against its five alert calls (IC-05). (3) "manual resume() only" (KS L61), "Operator must call resume() to clear" (KS L1008, L1045) and "Emergency kills ... require manual --resume" (KS L119-121) against the clear by date (IC-04). (4) The WARNING "re-running cancellation" (KS L738-742) while a running worker makes the second call do nothing (IC-16). (5) KS8, the event "on every state change including resume()" (KS L29-31), against the two automatic clears without an event (A01 M-12, C29 (a), kept; KE-17). (6) The class example `order_placer.cancel_all_open` (KS L245), a method that does not exist (A10 AX-06). (7) The comment that the reverse-aware close "SUBSUMES" the old `_is_position_flat` (KS L2087-2090), while the function stands unused (KS L1308-1343; A04 PR-13). (8) "The RLock (KS4) prevents deadlock when soft_kill() re-acquires the lock" (KS L796-797), against the kill outside the lock since M-C4 (KS L233-238, L852-879). (9) "A HARD_KILL must leave NO live broker position" (KS L1911-1913), against the delivery positions that the same method spares (KS L1923-1937). (10) "Last-mile gate per Project Rule 13" beside "block ALL orders" (KS L6-7), which the pre-live review of April 2026 (H-10) asked to correct (IS-266; KE-01). HISTORICAL.
- **Actual code path:** the lines above; the note of 22-Jul-2026 (KS L44-54, L59-60) marks older texts as superseded, but none of these ten; the check of the rules KS1 to KS13 behind that note calls KS3, KS7 and KS8 "CURRENT" (IS-247).
- **Actual behaviour and effective value:** FACT: the code follows the later source in each pair.
- **Evidence:** KW-S020, KW-S031, KW-S034, KW-S038, KW-S040, KW-S042, KW-S046, KW-S056, KW-S060, KW-S064, KW-S066, KW-S082, KW-S085.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT: not considered (texts, no failing mechanism).
- **Severity or impact:** minor: basis, no order, exit, state or alert changes.
- **Owner:** A13; A10 (AX-06) and A04 (PR-13) for the shared points, unchanged.
- **Cross-reference:** KW-P10; IC-03, IC-04, IC-05, IC-16; KE-09 (the texts on later positions, which concern an effect).
- **Rama:** not needed.

##### KE-15 — A position under the product NRML is "flattened" with a delivery order that does not offset it, while the log line names the intraday fallback and the message only says that the position is being flattened (ISSUE (latent))
- **Area and flow:** the product of the exit in the first pass and the sweep (KS L1846-1852, L1978-1984) and the message for a product outside the known ones (KS L1385-1435).
- **Issue category:** logic and calculation; intended against actual; consistency across components.
- **Intended behaviour and source:** H-5: exit "under the SAME product the position is held in", because the broker nets per product, so that another product leaves the position "AND a fresh naked MIS short is created" (KS L1978-1983); "A KNOWN non-intraday product (NRML) exits under its own intent" (KS L1848-1851); the ruling: an unknown product is flattened with a CRITICAL, "never silently spare" (KS L1395-1407, IS-027, IS-118). HISTORICAL.
- **Actual code path:** CON L5-10 (NRML to DELIVERY); ZA L578-602 (DELIVERY to CNC under the committed settings); KS L1402-1408 (the log line), L1412-1421 (the message).
- **Actual behaviour and effective value:** FACT: the exit of an NRML position goes out as CNC, a third product; the CRITICAL log line says "under the INTRADAY fallback" (KS L1402-1408), and the message to the operator says only that the position "IS being flattened" (KS L1412-1421). INTERPRETATION: by H-5's own reason the NRML position stays, and a sale opens a delivery sale beside it. With `force_intraday_only` on, every exit goes out as MIS (A04 PR-07).
- **Evidence:** KW-S048; A01 M-30 and A04 PR-07 (inherited).
- **Result and classification:** ISSUE (latent). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) fails: the documented set-up does not produce the product ("on this account NRML should not exist at all", KS L1746-1748). Not given.
- **Severity or impact:** latent: basis, no order of this system uses the product.
- **Owner:** A13 (the flatten's use of the table and its two texts); A04 (the mapping and the coercion, unchanged).
- **Cross-reference:** A04 PR-07 (disposition A for A13), A01 M-30; KW-S048.
- **Rama:** not needed.

##### KE-16 — Without a last price the flatten sends a MARKET order without market protection, which the broker's published rule says is refused (ISSUE)
- **Area and flow:** `_marketable_exit_params` and the three `place_order` calls of the flatten (KS L1366-1383, L1882-1890, L1994-2002, L2109-2117).
- **Issue category:** intended against actual (an external rule); failure handling (examined: consistency across components).
- **Intended behaviour and source:** FIX-181: a LIMIT order through the last price, "else MARKET" (IS-026, IS-051): MATCH part. FACT (web, read on 21-Dec-2026 for A12 and recorded there): market orders need a market protection from 1 April 2026; the design of 03-Sep-2026 for the end-of-day exits asks for a fallback that is not a bare MARKET order (IS-197); on 03-Sep-2026 the broker refused the reconciler's MARKET exit eight times with "Market orders without market protection are not allowed via API" (ORC L2712-2719; A12 SN-S092). HISTORICAL apart from the web fact.
- **Actual code path:** KS L1377-1379; no caller of KS passes `market_protection`; ZA L639-654 leaves the field out.
- **Actual behaviour and effective value:** FACT: every failure of the price read, and a price of 0, gives a MARKET order without a price band; the failure itself is not logged (KW-S037). INTERPRETATION: under the published rule the order is refused, goes to the retry list and is tried again with a new price read after 5, 15 and then every 45 seconds; the position has lost its stop and target meanwhile (KE-10). FACT: the reconciler has treated this answer as final since 03-Sep-2026 (ORC L2704-2736); the flatten does not read the text of a refusal and repeats for two hours.
- **Evidence:** KW-S037, KW-S052, KW-S056; A04 OA-16; A12 EQ-08, AR-16; ORC L2704-2736; `tests/unit/test_t2_broker_error_classification.py` L44-60 (the broker's answer word for word).
- **Result and classification:** ISSUE, with a MATCH part. FACT; FACT (web); HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (c) not established: the broker's answer is known from a published page and from the legacy code and notes of 03-Sep-2026 only (the A12 AUDIT's reading for EQ-08). Not given.
- **Severity or impact:** not minor: an emergency exit can be refused. Occurrence for an order of the flatten: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13 (the flatten's fallback); A04 (OA-16, the adapter's default, unchanged).
- **Cross-reference:** KW-P07; A04-17 (OPEN, not asked again; its Owner field names A13); A12-03 (the same question for the exits of the end of the day and the reconciler; it does not name the kill switch); A02 K-07 (the buffer's key; the constants beside it are A02's), A04 CS-10 and A09 PD-01, PD-20 (the price of such an exit, built in more than one place), A04 RD-01 (a 429 on the price read freezes the bucket of the orders, so the exit that follows waits; KW-S037): kept.
- **Rama:** not needed to classify. A12-03, which Rama answered OPEN, is the same question for two other parts; it is not asked again here.

##### KE-17 — The ways in which a kill ends leave unequal traces: the automatic clears publish no event and send no message, and `resume` leaves no record of the cause that it cleared (ISSUE)
- **Area and flow:** `clear_stale_state`, `auto_clear_scheduled_kill` (KS L315-429), `_record_cleared_kill` (KS L443-478) and `resume` (KS L756-789).
- **Issue category:** consistency across components; weakness (an incomplete trace); intended against actual.
- **Intended behaviour and source:** KS8: the event "on every state change including resume()" (IS-005; M18 L100-120, IS-075); the clear of an earlier day's kill rests on "the EOD report's analysis of what was cleared", for which the row in `system_events` is to give that report its data (IS-013); `resume` asks for a name "required for audit trail" (IS-015); the design asks for a message for each kind of resume (DS L614-638, IS-099). A note of 24-Jul-2026 already states that the one row of the table keeps no history (IS-246). HISTORICAL.
- **Actual code path:** KS L343-363, L410-428 (row and log line, no event, no message); KS L778-789 (row overwritten, event and INFO line without the former reason).
- **Actual behaviour and effective value:** FACT: an automatic clear is kept in `system_events` with the former state, reason, actor and time. FACT: a clear by `resume` is not; the former reason is overwritten in the only row and stands in neither the event nor the log line (KW-S067). FACT: no route sends a message to the operator; the clear script prints to the console. FACT: no code evaluates the `KILL_AUTO_CLEARED` rows: the daily report only counts them under "Kill Switch Events" and takes them out of its critical count as routine, the dashboard shows them, its audit screen with the stored former state, reason and classification (`ops_dashboard/backend/services/audit.py` L211-255), the evening report does not read them (SM L465-478), and the analysis that IS-013 names was not built (RR-S102).
- **Evidence:** KW-S003, KW-S066, KW-S067, KW-S080; RR-S095 to RR-S097, RR-S102.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: for the missing event (a) fails (the two clears hold no publish call). Not given.
- **Severity or impact:** not minor: the analysis on which the unattended restart rests (IS-013) does not exist: the cleared kill is counted and shown as routine, and after `resume.sh` the cause of the cleared kill is found in the log files only.
- **Owner:** A13; A15 (an evaluation of the rows, if one is wanted).
- **Cross-reference:** KW-P09; RR-P10; A01 M-12 and C29 (a) (that the two automatic clears publish no event was found there and is not counted again; this record adds the missing message, the clear by `resume` without its cause and the rows that no code evaluates); RV-01 (the clear itself); RV-15 (what the reports show); A03 Q-03 (the undocumented event name).
- **Rama:** not needed to classify.

##### KE-18 — At the two-hour limit only the first failed exit of the sweep is reported to the operator: all swept positions share one alert key (ISSUE)
- **Area and flow:** the escalation at the retry limit (KS L2022-2040, L1478-1519) for positions from the sweep (KS L2009-2011).
- **Issue category:** logic and calculation; failure handling (alerts).
- **Intended behaviour and source:** "escalate trades that could not be exited ... via CRITICAL Telegram, with a per-trade 5-min dedup" (KS L1479-1483, IS-028); the rule is written for messages "every retry cycle" and "during the retry loop" (KS L293-295, L1480-1483); the alert delivery contract of 09-Aug-2026: "A notification failure must ALWAYS remain observable" (IS-257). HISTORICAL.
- **Actual code path:** KS L2010 (`"sweep"` as the trade ID of every swept position); KS L1492-1495 (the key is the trade ID).
- **Actual behaviour and effective value:** FACT: the second and every further swept position that still fails at the limit is skipped, because the key "sweep" was stamped a moment before; the alert is sent once, at the limit, so the skipped ones are not sent later. FACT: the loop itself sends no message (KS L2031 is the only call), so for a trade with its own ID the five-minute rule never acts, and its only effect is this loss. FACT: the log names the symbols only when the exits first fail (KS L1985-1989, L2006-2008); the retry lines give "sweep" as the trade, the line at the limit gives a number, and the closing line lists "sweep" once for each position (KS L2026-2040, L2133-2135, L1239-1244).
- **Evidence:** KW-S056.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) fails: neither the code nor a source names several positions without a local trade at the limit. Not given.
- **Severity or impact:** not minor: a CRITICAL message about an open position is lost. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13.
- **Cross-reference:** KW-P07 (KW-S056).
- **Rama:** not needed.

##### KE-19 — Whether a kill, a clear by an operator, a failed write or an unfilled flatten order ever happened in live use (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the runtime occurrence of every path of this part.
- **Issue category:** none (examined: failure handling).
- **Intended behaviour and source:** not applicable. The legacy records make claims that do not all agree (IV-S036). Hard kills: five kills of June 2026, read from the service journal, three HARD_KILLs by the order placer after a refused leg (15-Jun 11:35:20, 16-Jun 10:00:22, 19-Jun 10:00:36) and two by the order monitor's breaker before the market opened (16-Jun 04:30, 18-Jun 07:59; soft or hard is not said) (`docs/audit/orphan_adoption_forensics_22jul2026.md` L148-152, L262-273); "every live firing (15/16/19-Jun) was a multi-position storm" (`docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md` L50-51; IS-127, IS-220). Two texts say the opposite: "HARD_KILL has never fired" (A12 EQ-26, from `docs/MASTER_PENDING_01-Aug-2026.md` L1656), which rests on the logs of 29-Jun to 31-Jul-2026 only, and the same as late as 05-Aug-2026 (`docs/audit/ADDENDUM_capital_drift_05-Aug-2026.md` L201). After both, a HARD_KILL came at the live start of 10-Aug-2026, 08:15:25, when the capital replay counted two carried delivery positions twice (`docs/audit/fix2_preflight_capital_checks_10aug2026.md` L20-21, L138-142; `tests/unit/test_fix1_carried_position_rehydrate.py` L3-17; FM L389-391). Clears by an operator: with `--resume` on 18-Jun-2026 (`docs/SYSTEM_MAP.md` L895-902); on 19-Jun-2026 at 13:24 with `deploy/resume.sh --force` (L341); on 21-Jul-2026 with `deploy/resume.sh`, after a SOFT_KILL set by hand had ended the start of 11:37:53 in HALT (IS-244). A planned pause on 16-Jul-2026 (IS-141, IS-245). Up to 24-Jul-2026 23 automatic clears, and no clear inside a running process (IS-246). About 25 kills up to 25-Jul-2026 without a failed write (IS-130; KS L949-951). HISTORICAL. No text was found on an unfilled flatten order.
- **Actual code path:** not applicable.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no database, log or broker record of the legacy period is in the baseline.
- **Evidence:** KW-U01, KW-U02, KW-U03; IV-S036.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED.
- **Severity or impact:** none claimed.
- **Owner:** A13.
- **Cross-reference:** BK-10, RV-16 (the same limit for the other parts; the values in force on the machine are RV-16).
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
- **Cross-reference:** A12 AR-07, AR-08 (which hand the question to A13), EQ-26; A11-68 (the same text, context); A03 R-01 (the writers of the trade status) and A09 GA-02 (the governor counts closed trades; the flatten writes none, only EXITING), kept.
- **Rama:** not needed.

##### KE-21 — Nothing checks at a HARD_KILL that a spared delivery position has a live trigger at the broker, although the decision that spares it asks for this check and for a CRITICAL (ISSUE)
- **Area and flow:** the two places of the flatten that spare delivery (KS L1748-1760, L1927-1937) and the reconciler's (ORC L2048-2087).
- **Issue category:** intended against actual (a designed step that was not built); failure handling (alerts) (examined: weakness).
- **Intended behaviour and source:** delivery survives a HARD_KILL because its positions are "intentionally protected by their GTT" (Rama, 30-Jul-2026; `docs/audit/q4_hard_kill_delivery_decision_30jul2026.md` L27-31); the same document calls this an assumption and says that a HARD_KILL "MUST VERIFY that every delivery holding carries a live protective GTT, and raise CRITICAL for any that does not", the quantity in both directions; status "DESIGNED", to ship "with or shortly after" the product filter (IS-118). The integrity audit lists it as "NOT built" (`docs/audit/integrity_audit_2026.md` L2292). HISTORICAL.
- **Actual code path:** the lines above; no line of KS reads a trigger or a holding.
- **Actual behaviour and effective value:** FACT: a spared position gives CRITICAL log lines only, which say that it was spared, with or without a trigger: one from the first pass for its trade and, on the day of the purchase, one from the sweep (from the next day the broker's position list no longer holds it, as the same decision document measures, L64-73). Only a position whose entry has filled while its trade is still PENDING or PENDING_FILL gets a line and a row in `reconciliation_log` from the reconciler's check 2, in every cycle while that lasts (ORC L926-946, L2064-2087, L1069-1083). No message goes out. FACT: a HARD_KILL can have as its cause that the trigger of a delivery entry could not be placed (`orders/full_entry_engine.py` L151-164; OP L2896-2944); the emergency exit goes out before the kill, and when it is refused only a log line is left (OP L3938-3947) and the flatten spares this very position. INTERPRETATION: what can still protect it on that day is the reconciler's recovery stop, a day order (ORC L999-1005, L3159-3404).
- **Evidence:** KW-S046; the lines above.
- **Result and classification:** ISSUE. FACT; HISTORICAL; INTERPRETATION. KNOWN DEFECT considered: (a) fails (the check was never built). Not given.
- **Severity or impact:** not minor: a delivery position without protection can stay open under a HARD_KILL while the log only says that it was spared. Occurrence: UNKNOWN / NOT ESTABLISHED.
- **Owner:** A13; A11 (the trigger: GT-02; the refused emergency exit without an alert: RQ-22; both unchanged); A14 (the message).
- **Cross-reference:** KE-39 (the sparing itself), BK-36; A11 GT-02, RQ-22; A12 AR-31.
- **Rama:** not needed to classify.

##### KE-22 — The recovery of an entry in flight would answer a filled delivery entry under a HARD_KILL with an intraday sale, although delivery is to survive (ISSUE (latent))
- **Area and flow:** the late recovery by the reconciler of an entry whose submit timed out or that a crash left in flight (ORC L4177-4200, L4428-4432, L4482-4526) and its emergency close (ORC L3019-3100).
- **Issue category:** intended against actual; consistency across components (examined: logic and calculation).
- **Intended behaviour and source:** Rama's rule Q4: "HARD_KILL flattens ONLY MIS/intraday. Delivery (CNC) positions SURVIVE HARD_KILL" (IS-117); check 2 of the reconciler has the test and calls itself the third place of the rule: a delivery position survives a HARD_KILL (ORC L2035-2087, IS-224). HISTORICAL.
- **Actual code path:** ORC L4220 (the question "exit"), L4428-4432 (the branch under a HARD_KILL), L4482-4526 (the mark EXITING, L4493-4496, and the trade read by `SELECT * FROM trades`, L4509-4512), L3035-3039 (the product of the close); SCH L117-255 (no product column in `trades`).
- **Actual behaviour and effective value:** FACT: the method has no product test; the close reads the product from a row without that column and falls back to "MIS" (ORC L3035-3039), also when the broker's product has just been stored in the order row. FACT: the step does not run at the committed wiring (KW-S024; A12 AR-23, A10 AX-01, kept).
- **Evidence:** KW-S024; TB-S064; the lines above.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. KNOWN DEFECT considered: (b) fails, the mechanism is not wired. Not given.
- **Severity or impact:** latent: basis, the wiring. Where it ran, an intraday sale would stand beside the delivery position and leave that position open, by the reason that the flatten itself gives for its own rule (H-5, KS L1978-1983).
- **Owner:** A13 (the kill choice); A10, A12 (the recovery, unchanged).
- **Cross-reference:** KE-39, KE-07; A12 AR-23, AR-28; A10 AX-01.
- **Rama:** not needed.

##### KE-23 — The live start's check for a kill switch tests the object in `main.py`, not the risk engine that is built after it, so the missing wiring it names would pass (ISSUE (latent))
- **Area and flow:** `check_kill_switch_present` (SU L1017-1064) and its call (MAIN L2881-2889).
- **Issue category:** failure handling (a check that cannot see its case); intended against actual (examined: flow and state).
- **Intended behaviour and source:** a live start must refuse a missing kill switch, because a wiring fault "would run LIVE fully unprotected while only whispering a warning" (IS-234). HISTORICAL.
- **Actual code path:** MAIN L2243-2251 (the object), L2884-2889 (the check; exit code 3), L2896-2926 (the engine, built afterwards); RE L216-220, L516 (an engine without a kill switch).
- **Actual behaviour and effective value:** FACT: the call passes the variable that MAIN L2243 has just filled, so it is never empty; nothing asks the engine, which is built later, whether it has a kill switch. FACT: at the committed wiring the engine gets the object (MAIN L2913), so entries are checked. FACT: an engine built without it would skip its first check and write one WARNING (RE L216-220, L516).
- **Evidence:** KW-S028; the lines above.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) fails: the case needs another wiring than the committed one. Not given.
- **Severity or impact:** latent: basis, the wiring. The webhook, the two questions of the signal processor and the two checks of the order placer would still refuse an entry (KE-30).
- **Owner:** A13; A01 (the start, unchanged); A09 (RE-18, the engine's WARNING, unchanged).
- **Cross-reference:** KE-30; A09 RE-18 (a MATCH that names this check and does not look at what it tests); section 8 (KW-S028).
- **Rama:** not needed.
