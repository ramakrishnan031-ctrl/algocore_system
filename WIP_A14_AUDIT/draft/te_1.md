##### TE-01 — Alerts about a trade do not carry the three numbers that the foundation rule asks for: none has the signal's number, and the messages of an ordinary trade have no number at all (ISSUE)
- **Area and flow:** the way back from an alert to the signal, the trade and the order that it is about.
- **Issue category:** intended against actual (examined: consistency across components).
- **Intended behaviour and source:** a locked foundation rule: "Every log line and report row that involves a trade activity must carry signal_id, trade_id, and order_id (when applicable)"; its scope names "all Telegram alerts referencing trades" (IS-009). The design text says the same (IS-283). HISTORICAL.
- **Actual code path:** the title and the text of every call that makes an alert, read for this point with Python's own syntax reader and by eye; TN L858-890 (what a message holds), L430-442 (what the audit line holds).
- **Actual behaviour and effective value:** FACT: no alert carries the number of the signal, and so none carries all three. 27 messages name the trade's number in their text: three of KSW, two of MAIN, three of OPL, ten of ORR, seven of `orders/cnc_gtt_monitor.py` and two of `orders/tgt_retry_manager.py`; two of the ten also name an order number of the broker (ORR L1968, L2931). Two more name order numbers and no trade number (MAIN L832, ORR L3597). FACT: the seven messages of the ordinary course name the symbol only: signal accepted (`signals/signal_processor.py` L545), order placed (OPL L1756), exit by target or stop (L2416), order refused (L4427), slippage guard (L1174), low liquidity (L4110, L4136). OPL has the trade's number at hand there; it writes it into its own log line (L4105, L4131). FACT: `send()` offers a field `context`, whose values are printed under the text and kept in the alert file; one call uses it, and not for these numbers (ORR L3924). Nothing asks for the numbers or notes that they are missing, and the audit line has no place for them.
- **Evidence:** NS-S032, SR-S002; the 131 calls read again. Sufficient.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, no step that adds the numbers, or asks for them, was written. Not given.
- **Severity or impact:** not minor: the alert itself lacks what the rule asks of it. When a symbol is traded more than once on a day, the message about its entry or exit can be joined to the trade by the time only; the rule was made because "debugging a losing day requires this".
- **Owner:** A14 (the form of an alert); the text of each message belongs to its producer: A06, A10, A11, A12, A13, A01.
- **Cross-reference:** SR-P03; JN-03, DV-07, WT-07; A12 AM-05 (the MIS notices, which know no trade number, kept).
- **Rama:** not needed.

##### TE-02 — The three short forms of an alert give a heading that names neither the event nor the program, and repeat the severity in it (ISSUE, minor)
- **Area and flow:** `send_alert`, `send_critical` and `send_info` of the notifier and their ten users.
- **Issue category:** consistency across components.
- **Intended behaviour and source:** the header of a message is "<b>[SEVERITY] title</b>" (IS-032); the two arguments are to be a "Short alert title" and the "Module that raised the alert" (IS-117); the audit line of July 2026 is there to tell whether each event "produced a message" (IS-083). The short forms themselves promise only a "simple text alert at the given severity" (IS-078). HISTORICAL.
- **Actual code path:** TN L317-342, L880-886; the users: `deploy/token_watcher.sh` L85; `scripts/check_cron_drift.py` L208; `scripts/eod_verify.py` L225; `scripts/eod_broker_reconcile.py` L416, L418; `scripts/fetch_fno_ban.py` L268; `scripts/premarket_healthcheck.py` L242; `scripts/auto_refresh_token.py` L288; `reports/daily_report.py` L1918; `core/effect_telemetry.py` L212.
- **Actual behaviour and effective value:** FACT: the titles are the fixed words "[WARNING] Alert" (with the severity given), "CRITICAL Alert" and "Info", and the module is always "script". So the header reads "[WARNING] [WARNING] Alert", and the subject of the mail for a CRITICAL holds the word twice as well. The event stands in the text only. The audit line and the watcher's lines name the title, so there such an alert cannot be told from another. One of the ten users belongs to the trading program itself: the start check of the parts that were built (`core/effect_telemetry.py`), whose CRITICAL comes from "script".
- **Evidence:** NS-S018, NS-S042; the ten calls read again. Sufficient.
- **Result and classification:** ISSUE (minor: every one of these messages goes out, and its text tells the event). FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, the short forms have no argument for a title or a module. Not given.
- **Severity or impact:** the reader has to open the message to see what it is about; two such mails cannot be told apart by their subjects.
- **Owner:** A14; A15, A16, A04, A05, A12, A20 (their texts).
- **Cross-reference:** WT-06 (a digest shows the first line of the text as well, so the event can still be seen there); TE-01.
- **Rama:** not needed.

##### TE-03 — No check before trading asks whether the ways of alerting that are switched on can be used: nobody looks at the three mail names of the notifier's own route, and the watcher's password is tried by one job only, once a day (ISSUE)
- **Area and flow:** the checks of the start, of the morning and of the day on what the alert ways need.
- **Issue category:** intended against actual; weakness.
- **Intended behaviour and source:** the locked decision TG12: "Pydantic validation at startup catches misconfigured alert delivery before trading begins" (IS-036). The start's own list holds the names that "MUST be set before startup" (IS-195). The watcher's password is to be asked for "at alert_watcher boot rather than at first send" (IS-184). The canary "proves the alerting/observability plumbing actually works and FAILS LOUDLY" (IS-225). An audit of 05-Jul-2026 named the gap: "Dead safety net: email_fallback enabled but unfed" (IS-310). HISTORICAL.
- **Actual code path:** MAIN L219-232; `scripts/preflight/checks/config_integrity.py` L27-31; CFL L884-968, L971-1003; CAN L75-110; OFF L588-617; TN L620-628, L805-813.
- **Actual behaviour and effective value:** FACT: the models look at the form of the settings: port, time limit, at least one recipient and one channel. That a variable whose name stands there has a value is not looked at (A02 F-13, kept). What the program and the checks ask instead: the token at the start of the trading program; the token and the name of the first channel in the pre-flight; the token, by a question to the Telegram service, in the canary and in the officer's evening report; the sign-in at the mail server with the watcher's password in the canary, declared for 08:20. FACT: `ALERT_EMAIL_USER`, `ALERT_EMAIL_PASSWORD` and `ALERT_EMAIL_TO` are named by no check, although the route that needs them is switched on (SYC L441). When one is empty, a WARNING line at the moment of a failed CRITICAL is the only sign (TN L809-813). FACT: no check asks whether the bot may write to the channel; canary and officer prove the token only, on purpose, so that the channel gets no test messages (CAN L97, OFF L589-590). They take the token from the environment file of the jobs (CRON L46, L55, L142), which the committed unit of the trading program reads as well (`deploy/systemd/trading-system.service` L13). HISTORICAL: the system map names a second place for the token of that service, a file beside its unit (IS-296). A note of 03-Jul-2026 reports that the two tokens differed: the trading program's was refused since the day before, that of the jobs was good, and the INFO and WARNING messages of the trading program failed "invisibly (no log trail)" (IS-318); by 05-Jul the file was gone (`docs/audit/audit_05jul2026.md` L169). In such a case the checks report a good way, and the start asks only whether a value is there.
- **Evidence:** NS-S008, NS-S051, NS-S073, NS-S074; SR-S030, SR-S032, SR-S060; the lines read again. Sufficient for the code. Which variables were set is not established (NS-U01), nor whether the service had a token of its own (SR-U03).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails: no step that asks for these three names, or for a message that arrives, was written. Not given.
- **Severity or impact:** not minor: a trading day can begin with one or both mail ways dead, and nothing before trading says so except the canary, for the watcher's way. HISTORICAL: the settings text of 25-Jul-2026 reports just this for the notifier's own route, seven warnings in production (SYC L428-429).
- **Owner:** A14; A01 (the start's list), A20 (the pre-flight's list), A15 (the canary), A16 (the officer).
- **Cross-reference:** NS-P11, SR-P07; WT-01 (what the watcher does without its password); DV-06 (no channel set); IC-10; A01 C12, A02 L-15, A02 F-13, A02 F-14, A16 CW-01 (the officer's "ALIVE" with a dead mail way), all kept.
- **Rama:** not needed.

##### TE-04 — Texts in A14's files and settings describe something that the program does no longer, or never did (ISSUE, minor)
- **Area and flow:** the headers, comments and settings texts that a reader takes as the description of the alert system.
- **Issue category:** intended against actual (documented behaviour that is no longer the program's).
- **Intended behaviour and source:** the texts themselves; the table of section 11.1 names each with its place, 17 rows. Two pairs of them contradict other texts openly: whether a send that is given up costs an alert (IC-13), and whether the notifier's own way by mail works (IC-10). HISTORICAL.
- **Actual code path:** the places of the table.
- **Actual behaviour and effective value:** FACT: in the 17 rows of the table the text and the program differ; the program is what runs. For IC-13: TN L666-668 and SYC L406-408 say that giving up a send costs "no alert" and "never a warning", because a CRITICAL has its file and an ERROR its line in the failed-alerts log. An INFO or a WARNING has neither and is lost (SV-31), as other texts say plainly (IS-277, IS-305). For IC-10: the settings file calls the route "INERT IN PRODUCTION" (25-Jul-2026); the text of a later commit says that its variables were set on 29-Aug-2026 and that a mail by this route arrived (IS-263). The settings text was not changed; which state held at the baseline is not established (NS-U01).
- **Evidence:** NS-S022, NS-S053, NS-S062, NS-S063; SW-S014, SW-S054; CM-S024, CM-S044; the places read again. Sufficient.
- **Result and classification:** ISSUE (minor: texts only; the program does not read them). FACT; HISTORICAL. KNOWN DEFECT: not considered, a text is no mechanism.
- **Severity or impact:** whoever relies on these texts expects a code, a time, a file name or a mail subject that is no longer so, takes a lost WARNING as saved, or cannot tell whether the notifier's own way by mail works.
- **Owner:** A14; A02 (the settings file).
- **Cross-reference:** NS-P12, SW-P12, CM-P05, CM-P07; IC-10, IC-13; the records named in the table; A12 AM-09 (the same older times in other files, among them the comment at MAIN L3323-3327, kept).
- **Rama:** not needed.

##### TE-05 — The INFO line that records an alert is taken up by two programs that look for bad lines, so a delivered alert can be reported a second time (ISSUE)
- **Area and flow:** the line `alert_send` in the trading program's log and its two readers, `scripts/gemini_watchman.py` and `scripts/gemini_log_review.py`.
- **Issue category:** consistency across components; flow and state.
- **Intended behaviour and source:** of the line: "THIS IS A LOG, NOT AN ALERT", and it must not add to the noise of the alerts (IS-084; "THE RECORD IS A LOG, NEVER AN ALERT", IS-110). Of the readers: one "batches WARNING+ entries", the other is to "Extract WARNING/ERROR/CRITICAL lines" (IS-237). HISTORICAL.
- **Actual code path:** TN L430-442; LOG L186-219; `scripts/gemini_watchman.py` L48, L137-158, L236-257, L301-334; `scripts/gemini_log_review.py` L91, L116-140.
- **Actual behaviour and effective value:** FACT: the line has the level INFO and carries the severity of the alert as a field. The readers do not look at the level; they take every line in which one of the three words stands. So the record of each WARNING, ERROR and CRITICAL alert is among the lines that they give to a language model, also when the alert was delivered. FACT: the watchman sends an alert of its own, as ERROR, when the model's answer holds one of seven words, "CRITICAL" among them, and not the words "all clear". INTERPRETATION: one alert can therefore lead to a second message about the same event some minutes later; basis: these places. The second message does not feed the first way again, because the watchman's own lines do not go into that log (NS-S033).
- **Evidence:** SR-S034; the two programs read again. Sufficient for what is handed over; what a model answered is not established (CS-U01).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (b) fails, the second message depends on the model's answer. Not given.
- **Severity or impact:** not minor by the definition of section 1.6: an extra message can go out, in the step ERROR, for something that was already reported. No order is touched.
- **Owner:** A15 (the two readers and what they send); A14 (the form of the line).
- **Cross-reference:** DV-07, DV-30; A03 G-21 (which file the two programs take when the system log is missing, kept).
- **Rama:** not needed.

##### TE-06 — When a limit of the alert settings itself is reached, no alert says so and no row of the daily report shows it, although the principle for all limits asks for both (ISSUE, minor)
- **Area and flow:** the limits of the section `alerts`: 20 requests a minute, 8 seconds for a send, three further tries, five passes of the watcher, 30 seconds for the mail server.
- **Issue category:** intended against actual.
- **Intended behaviour and source:** a locked decision: "Every numeric/boolean limit in config MUST have: (a) runtime check that enforces it, (b) Telegram alert when reached or breached, (c) daily report row showing whether it was hit" (IS-006; so also IS-007, IS-061, IS-283); the head of the settings file says that this is so for every limit in it (IS-191). Against it stands the text of August 2026: an alert about a failed alert "on the channel that just failed, is circular" (IS-110). The conflict (IC-19) stays open. HISTORICAL.
- **Actual code path:** TN L677-713, L733-743; AW L502-506, L602-614, L654-696; CFL L986-996, L1104-1105.
- **Actual behaviour and effective value:** FACT: the program enforces every one of these limits. What a limit leaves when it is reached: a WARNING line in the log for the 8 seconds and for the wait at the limiter; nothing for the further tries; in the watcher's own log an ERROR line at each try that fails or passes the 30 seconds. That a mail was given up after the fifth try is said only for a single mail that ended with an error (AW L665-668); a digest and a mail past the 30 seconds are set aside without such a line. No alert and no row of a report names any of these limits. The daily report's sheet on Telegram is built from trades and signals and has fixed words in its delivery columns (SR-S033).
- **Evidence:** NS-S023, NS-S025, NS-S035, SW-S063, SR-S033; a search for the five settings' names in the reports. Sufficient.
- **Result and classification:** ISSUE (minor: what is lost when a limit is reached is counted elsewhere: SV-31, WT-03, DV-05). FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, no such alert or row was written; (d) fails too, because of IC-19. Not given.
- **Severity or impact:** how often messages were held back or given up on a day can be learned only from the log of the trading program.
- **Owner:** A14; A15 (the daily report).
- **Cross-reference:** IC-19; WT-03, OW-02, OW-10, DV-05.
- **Rama:** not needed.

##### TE-10 — What the machine, the mail account and the channel held (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** everything about alerts that only the machine or the two outside services could show.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** the traces are to answer afterwards what was sent, with what result (IS-083, IS-114). HISTORICAL.
- **Actual code path:** none; the traces of SR-S001 are written on the machine and not kept in the repository.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: which variables were set at the baseline (NS-U01); which events happened and which of the calls ran (CS-U01); whether a program outside the repository used the bot or the mail account (CS-U03); what was sent, delivered or lost in any period (SR-U01); whether the declared removal and backup jobs ran (SR-U02); whether the service had settings of its own for the token or the channels, as a note of 03-Jul-2026 reports (SR-U03; IS-318); files, sends, messages, units and packages of the machine (FI-U01).
- **Evidence:** the seven statements named. No earlier topic established any of it.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2).
- **Severity or impact:** the findings of this AUDIT say what the program does in a case, not how often the case came.
- **Owner:** A14; A15, A16, A17 for their jobs and units.
- **Cross-reference:** DV-10, WT-14, OW-10, JN-10.
- **Rama:** not needed; no recollection is asked for.
