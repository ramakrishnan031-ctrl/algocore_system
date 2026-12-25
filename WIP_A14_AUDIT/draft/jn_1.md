##### JN-01 — When a Telegram variable is missing, the message about a failed job is dropped, and nine of the ten jobs write no word about it (ISSUE, latent)
- **Area and flow:** the alert at the end of a job (CRA) when no notifier can be made; the factory of the notifier.
- **Issue category:** failure handling; consistency across components.
- **Intended behaviour and source:** no locked decision speaks of the job alerts; their own texts do. A failed job always gives a message: "FAILED always" (IS-217, IS-259). When a broken list of jobs had weakened such a message "silently, precisely when the config was broken", that was called a fault and repaired (IS-123). "A notification failure must ALWAYS remain observable" (IS-107, IS-256). For a missing variable the texts of two callers differ: "log a WARNING but do not crash" against "silently skips the push" (IS-194). The test of this case looks for a crash only (IS-336). HISTORICAL.
- **Actual code path:** CRA L109-115; TN L288-291; HBT L156-171; LOG L266-274; `scripts/trade_journal.py` L153.
- **Actual behaviour and effective value:** FACT: without the bot's token or the channel's variable the factory answers with nothing and writes no line. CRA then writes the INFO line `cron_alerts.telegram_unconfigured` and returns: no message and no alert file, also for a failed critical job. The ten jobs attach no output for an INFO line, `trade_journal` apart, so the loss of the message leaves no sign; what remains is the word FAILED in the job's heartbeat. FACT: the 33 places that make a notifier in this way do not agree about a missing one: 15 pass over it without a word, five write an INFO or DEBUG line (CRA among them; for the reports of the cron officer a file stands beside it in the evening and for a CRITICAL one), two write a WARNING, two print an error, the watcher keeps its file, and eight have an alert file of their own, one of them for CRITICAL only.
- **Evidence:** CM-S009, NS-S002, NS-S003, NS-S005, NS-S007, NS-S033; the 33 places read for this point. Sufficient for the code. CM-S009 says of all ten jobs that an INFO line has no output; at `trade_journal` it has one (section 12).
- **Result and classification:** ISSUE (latent: it needs a missing variable). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails, the documented set-up has both variables. Not given.
- **Severity or impact:** none in the documented set-up. When a variable is lost, the messages of all jobs stop together, and only what reads the heartbeats later still tells of a failed job (A16).
- **Owner:** A14; the owners of the other places.
- **Cross-reference:** CM-P08; NC-02, DV-07; A03 E-01 (the missing alert file) and A02 K-15 (no mail route), A04 TT-06, A04 TT-07, A16 CW-06 and A16 CW-11 (the same silence in the token refresh, in the officer and in the drift check), all kept; TE-04 (the header of CRA, which promises a direct mail).
- **Rama:** not needed.

##### JN-02 — Each e-mail of the square-off notices says that it is a critical alert and that Telegram failed, the daily self-tests included; at that moment Telegram has not been tried (ISSUE)
- **Area and flow:** the mail half of the square-off notices (MSN).
- **Issue category:** intended against actual; consistency across components.
- **Intended behaviour and source:** no locked decision speaks of these notices; their own texts do. A self-test is to be "INFO and unmistakably distinct from the four CRITICAL conditions: a line Rama learns to ignore would be worse than nothing" (IS-142; so also IS-136). The two channels are driven apart and give "two independent results" (IS-134). The mail function was written for another use, the mail "when Telegram fails" (IS-180). HISTORICAL.
- **Actual code path:** MSN L314-350; MAIN L3343-3350; TN L797-822.
- **Actual behaviour and effective value:** FACT: MAIN gives MSN the notifier's private function for the mail after a failed Telegram. This function puts "[CRITICAL]" before every subject and begins every text with "CRITICAL ALERT -- Telegram delivery failed". The self-test of the start therefore has the subject of a critical alert, and so has the one before the pass, while the same self-tests go out by Telegram as INFO (MAIN L3349). FACT: the mail is sent first and Telegram after it (MSN L349-350); when the sentence about Telegram is written, nothing is known about Telegram.
- **Evidence:** CM-S021, CM-S030, CM-S041, NS-S054; the lines read again. Sufficient for the code; which of these mails went out is not established (CM-U02).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails: the step that tells a self-test from a critical state stands in the Telegram half only; for the mail none was written. Not given.
- **Severity or impact:** not minor: the words of an alert are wrong. When the mail route works, every trading day on which the program runs until 15:01 brings at least two mails that call a good self-test a critical alert. A real one begins with the same word and the same sentence; only the rest of the subject and the text tell them apart.
- **Owner:** A14; A01 (the wiring).
- **Cross-reference:** CM-P03; SV-03 (another mail with the wrong word); DV-01; A01 C36d (the use of a private function, kept).
- **Rama:** not needed.

##### JN-03 — The number that is to prove that the parts of one event belong together is never handed over; it joins only the two sendings of one notice (ISSUE, minor)
- **Area and flow:** the number `correlation_id` of a square-off notice.
- **Issue category:** intended against actual.
- **Intended behaviour and source:** one number is to make the event of the square-off, the attempt and the result of both channels "provably the same incident", because "Log adjacency is not identity" (IS-133); test "test_E2_correlation_id_ties_the_whole_chain_together" (IS-333). HISTORICAL.
- **Actual code path:** MSN L109-116, L290-306, L339-346, L361-368; MAIN L3377-3378; MIS L1301-1310.
- **Actual behaviour and effective value:** FACT: MIS hands over a state and a text, and MAIN's link between the two takes no more, so every notice gets a new random number (MSN L344). It stands in the line `F_NOTIFY` and, after a time limit or an error, in the line `F_NOTIFY_DEGRADED`. It stands neither in the e-mail nor in the Telegram message, nor in the CRITICAL line of MIS, nor in the notifier's own lines about the two sendings. So the event and its notice are joined by time and words only. The test gives a number itself; it shows the function and not the wiring.
- **Evidence:** CM-S035, CM-S037; the places and the test read again. Sufficient.
- **Result and classification:** ISSUE (minor: no message and no order is changed). FACT; HISTORICAL. KNOWN DEFECT considered: (b) fails, the number works when it is given, and nobody gives it. Not given.
- **Severity or impact:** when a pass reports several states one after the other, the log cannot prove which notice belongs to which.
- **Owner:** A14; A01 (the link), A12 (the call).
- **Cross-reference:** CM-P06; DV-01; TE-01 (no number leads from an alert to its trade).
- **Rama:** not needed.

##### JN-04 — What the notices keep for a reader has no reader, and the reason that they note for a failure stands in no log line (ISSUE, minor)
- **Area and flow:** the lists of self-tests and notices inside MSN.
- **Issue category:** intended against actual; failure handling.
- **Intended behaviour and source:** "The result is still recorded and readable via self_tests()" (IS-137); "Callers read WHEN it happened and decide for themselves whether that is recent enough to mean anything" (IS-141); "Attempt AND result" are to be kept (IS-139). A watcher over the self-tests is left out on purpose: "There is deliberately no watchdog" (IS-130). HISTORICAL.
- **Actual code path:** MSN L124-135, L184-185, L283-286, L308-309, L335-336, L361-368, L384-431; MAIN L3343-3378.
- **Actual behaviour and effective value:** FACT: no production code calls `self_tests()`, `incidents()`, `last_self_test()` or `is_alive()`; the lists end with the process. What lasts is the line `F_NOTIFY`, with the state and the duration of each way. The reason of an error or of a time limit is kept in the field `detail` of the lists, and neither log line of MSN writes it; what the notifier itself finds out about a failed mail or message stands in the notifier's own lines (TN L810-812, L847-850; DV-01). A self-test that ran into the time limit or into an error so shows in one ERROR line of MSN that names the state and not the reason, and nothing follows from it.
- **Evidence:** CM-S023, CM-S035, CM-S036; the four names searched again outside the tests. Sufficient.
- **Result and classification:** ISSUE (minor: no message is changed). FACT; HISTORICAL. KNOWN DEFECT considered: (b) fails, the functions work and nobody calls them. Not given.
- **Severity or impact:** that a way was dead in the morning is known only to who reads the log before 15:03; and MSN's own line comes for two causes only (DV-01).
- **Owner:** A14; A01 (the wiring).
- **Cross-reference:** CM-P04; DV-01, DV-05; JN-34 (one self-test for each start, as written); A12 AM-13 and A01 C25 (the same for the threads of the pass, both kept).
- **Rama:** not needed.

##### JN-06 — When a pass of the MIS square-off breaks off by an error, only the log says so; the notices carry what a pass finds, not that it failed (ISSUE)
- **Area and flow:** an error that leaves a pass of the MIS square-off.
- **Issue category:** weakness; failure handling; consistency across components.
- **Intended behaviour and source:** MSN exists because of states that are "log-only", of which "nobody learns until someone next looks" (IS-126; so also IS-261). At other places the project says that a bare CRITICAL line "would NOT have reached anyone" (IS-223) and that such an event "must reach the operator, not just the log" (IS-205). No source names the pass that breaks off. HISTORICAL.
- **Actual code path:** MIS L344-385, L401-408, L1301-1310; MAIN L3377-3380; SYC L361.
- **Actual behaviour and effective value:** FACT: an error that a pass does not catch itself ends it. The first pass is tried up to three times, with one CRITICAL line for each. The second has no limit: its mark is taken back, the error is logged twice, and the next look, five seconds later, tries again. None of these lines goes to MSN or to the notifier, and no program of A14 reads log lines (SR-S006). Positions that the broker does not give are reported, because there the pass catches the error itself (L445-456). FACT: that the second pass takes over from a first one that never ended well is an INFO line only, although the comment says that it "must be VISIBLE" (L345-348).
- **Evidence:** CM-S024, CM-S025; the lines read again. Sufficient for the code; whether a pass ever broke off is not established (JN-10).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, no step that would report a broken pass was written. Not given.
- **Severity or impact:** not minor: while the second pass keeps breaking off, the intraday positions stay open, up to the evening square-off at 15:17, and this unit tells the operator nothing.
- **Owner:** A12 (the pass); A14 (the notices).
- **Cross-reference:** CM-P05; OW-04, DV-01; section 9.1; A12 AM-02, AM-07 and AM-13 (kept); TE-05 (a program of A15 that reads such lines).
- **Rama:** not needed.

##### JN-07 — The notices know no calendar: in a process that runs on into a weekend or a holiday the message that the pass is due goes out although no pass runs (ISSUE, latent)
- **Area and flow:** the self-test before the pass.
- **Issue category:** consistency across components; logic and calculation.
- **Intended behaviour and source:** an announcement that is not true "is worse than no line at all" (IS-136); the window was built for that. No source speaks of a day without trading. HISTORICAL.
- **Actual code path:** MSN L209-228, L266-278, L314-319; MIS L329-331; MAIN L1489-1560, L2098-2150, L3343-3365.
- **Actual behaviour and effective value:** FACT: MAIN gives the calendar to MIS and not to MSN. A program that is started on a day without trading ends before either is built, unless the list of holidays is missing (MAIN L2151-2152). INTERPRETATION: when it stays up past its closing time because a position needs it (MAIN L1527-1556), and the next day is without trading, MSN says at 15:01 that the pass is due at 15:03 and that alerting is live, and MIS does nothing.
- **Evidence:** CM-S043; the lines read again. Sufficient for the code; whether it happened is not established (CM-U02).
- **Result and classification:** ISSUE (latent: it needs a process that runs on into such a day). FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (a) fails, nothing was written for such a day. Not given.
- **Severity or impact:** small: an untrue message; no pass and no order is touched.
- **Owner:** A14; A01 (the wiring).
- **Cross-reference:** CM-P07; JN-33; TE-04 (older times in the texts); A12 AM-29 (the pass itself, which keeps the days without trading; kept).
- **Rama:** not needed.

##### JN-10 — Which job alerts and which square-off notices were sent, and with what result (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the two ways of this part on the machine.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** a message for every failed job (IS-217); a notice "SAME-DAY" for every critical state (IS-127). HISTORICAL.
- **Actual code path:** CRA L109-115; HBT L147-171; MSN L339-369.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: the baseline holds no heartbeat, no log and no alert file of a day on which jobs or the square-off ran. FACT: for job alerts even the log would not tell: nine of the ten jobs print no line about a message that went out, and the line of the tenth is a bare word (DV-07, JN-01).
- **Evidence:** CM-U02, CM-U03; A12 AM-12 (whether an alert of the unit arrived, kept).
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2).
- **Severity or impact:** no statement is possible on whether the operator was told of a given failed job or of a critical state of the square-off.
- **Owner:** A14; A16 (the jobs), A12 (the passes).
- **Cross-reference:** DV-10, OW-10; A12 AM-12.
- **Rama:** not needed.
