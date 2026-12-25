##### DV-01 — The square-off notices are recorded as accepted by the provider although nothing was sent, and the line for a failed notice cannot come from a failed sending (ISSUE; KNOWN DEFECT (provisional))
- **Area and flow:** the result of each channel in the notices of the MIS square-off (MSN), the self-tests included.
- **Issue category:** intended against actual; failure handling.
- **Intended behaviour and source:** no locked decision speaks of these notices; their own texts do. "A delivery failure is recorded as a delivery failure" (IS-138); "Attempt AND result, never collapsed into sent = yes" (IS-139); `ACCEPTED_BY_PROVIDER` is "the strongest thing a transport can tell us" (IS-132); "PARTIAL is not success" (IS-261); the self-test at the start "proves the transport was wired and working at startup" (IS-129); tests "test_both_failed_is_recorded_and_never_reads_as_sent" (IS-333) and "test_F2_timeout_is_recorded_not_silently_dropped" (IS-334). HISTORICAL.
- **Actual code path:** MSN L73-82, L153-154, L339-369, L371-412; MAIN L3343-3353; TN L348-396, L797-851.
- **Actual behaviour and effective value:** FACT: a channel gets the state `ACCEPTED_BY_PROVIDER` whenever its function comes back without an error (MSN L384-387); what the function answers is not looked at, and by the declared form it should answer nothing (L153-154). The two functions that MAIN gives report a failure by their answer, not by an error: the mail function answers false when its route is off, when a variable is missing and after every mail error (TN L801-813, L846-851); `send()` answers with a result that says no success, and with the switch off with one that says success. So a mail that was never tried and a Telegram message that was refused both stand in the line `F_NOTIFY` as accepted, together as `BOTH_ACCEPTED`. The ERROR line `F_NOTIFY_DEGRADED` can come only from the limit of 5 seconds or from an unexpected error; the state `REJECTED` is never set. A self-test that nobody could receive is recorded as a good one. FACT: TN's own lines of the same moment say the opposite, without the number of the notice.
- **Evidence:** CM-S032, CM-S033, CM-S035, NS-S016, NS-S051; the places read again. HISTORICAL: the old project's own text of 29-Aug-2026 names it under "STILL OPEN, deliberately not fixed here" (IS-264; CM-S034). Sufficient for the code; which notices went out is not established (CM-U02).
- **Result and classification:** ISSUE; KNOWN DEFECT (provisional). FACT; HISTORICAL. KNOWN DEFECT test (A01 AUDIT section 1.6): (a) holds: there are states for a time limit, a rejection and an error, and a line for a notice that was not accepted twice; (b) holds: the answer of the two functions is never read, and it is their way of reporting a failure; (c) holds: "a delivery failure" is the case that the text names, and the settings file itself describes a set-up in which the mail function fails every time, because its three variables are absent (IS-181); (d) holds: every source found wants a failure recorded as one; the text that names the gap calls it open, not wanted. Given (provisional), for ChatGPT's review.
- **Severity or impact:** not minor: this line was made to say whether a warning about open positions at the square-off was taken by a provider, and it says yes when it was not. The notifier's own lines beside it say the opposite, but only the time connects them with the notice. No order and no position is touched.
- **Owner:** A14; A01 (the wiring).
- **Cross-reference:** CM-P01, SR-P06; DV-02; JN-04; A12 AM-02 (the other call for the same event, kept); A12 AM-12 (kept).
- **Rama:** not needed.

##### DV-02 — With the switch off a message that nobody sent counts as delivered: the watcher marks waiting files as delivered, and two watching programs take the way as good (ISSUE, latent; KNOWN DEFECT contested)
- **Area and flow:** the answer `success` of a switched-off notifier and its readers: the watcher's way by Telegram, DEL's record, the canary, the liveness probe.
- **Issue category:** failure handling; consistency across components; intended against actual (conflicting sources).
- **Intended behaviour and source:** for the watcher: "None if telegram is unconfigured/disabled → the caller leaves the sentinel .flag for the next pass (never silently drops it)" (IS-154); for the probe: "if Telegram is down too, a CRITICAL sentinel rides the F1 fallback" (IS-227; so also IS-290); in general "we tried and it arrived are different facts" (IS-084), and one set of words for both records, because "A second vocabulary would split one trail into two" (IS-112). For the notifier a test wants success (IS-323, "test_disabled_returns_success_true"), and the texts of the switch want that nothing goes out at all (IS-081, IS-122, IS-270; IC-03). HISTORICAL.
- **Actual code path:** TN L375-382; AW L376-385, L419-431; DEL L119-125; `scripts/monitoring_canary.py` L297-306; `scripts/liveness_probe.py` L276-286.
- **Actual behaviour and effective value:** FACT: `from_env` gives no notifier only when a variable is missing; with the switch off it gives one whose `send()` answers success with an empty list of targets. After a refused sign-in at the mail server the watcher then renames every waiting file to `.delivered` although neither mail nor Telegram had it; seven days later the declared job deletes it. DEL's record of that call says `delivered`, the notifier's own line `suppressed_disabled`. The canary and the probe read success as sent and write no file of their own. The notices of DV-01 count it as accepted.
- **Evidence:** NS-S012, NS-S016, NS-S063, SW-S037, SW-S062, CS-S080; the places read again. Sufficient for the code; the committed switch is on.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. KNOWN DEFECT contested, on (d). On one reading all four hold: the watcher has a step for a Telegram that cannot send, its text names the word "disabled", the outcome is certain, and the text is contradicted. On the other reading (d) fails: the sources of the switch want that nothing goes out, and a test wants the answer success. The label is not given.
- **Severity or impact:** none at the committed value. With the switch off and a refused sign-in, alerts are lost for good under the name "delivered"; with the switch off alone, an alarm of the canary or of the probe goes out on no way.
- **Owner:** A14; A15 (the canary and the probe).
- **Cross-reference:** SW-P03, CS-P04, NS-P09; SV-04, DV-01; A17 SE-06 (the copy gate, kept), A03 E-01 (kept); IC-03.
- **Rama:** Q-01 and KD-1 (section 14).

##### DV-03 — `send()` can end with an error for CRITICAL and ERROR, although the decision says that it never does (ISSUE, latent)
- **Area and flow:** unexpected errors inside a send.
- **Issue category:** intended against actual; failure handling.
- **Intended behaviour and source:** the locked decision TG3: "send() never raises (all exceptions caught internally)"; a caller should not need "complex try/except" (IS-027). For INFO and WARNING the code's own words keep to it (IS-088). HISTORICAL.
- **Actual code path:** TN L386-393, L450-565, L858-890; CRT L98-128.
- **Actual behaviour and effective value:** FACT: the ways of INFO and WARNING catch every error (L580-584); those of CRITICAL and ERROR catch the file error of the alert file and what the request layer knows, and nothing else. A title or a text that is not a string, or a value in the context that JSON cannot hold, leaves `send()` as an error; for the context this happens before the file and before the request (A03 E-03). FACT: the calls of the production code were read for the STUDY; one gives a context (ORR L3924), and none was found that gives a title or text of another kind. In the trading program every call has a guard, uses the recorder of DEL or is caught one step above (counted again for this AUDIT with Python's own syntax reader), so what is lost is the alert and the notifier's audit line, not the caller.
- **Evidence:** NS-S011, NS-S014, NS-S041, CS-S004. Sufficient for the code; no committed call that raises here is known, apart from A03's case.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. KNOWN DEFECT considered: (c) is not established, no call was found that brings such a value under the documented set-up. Not given.
- **Severity or impact:** none known at the baseline; the two steps that matter most are the two without the protection.
- **Owner:** A14.
- **Cross-reference:** NS-P04; A03 E-03 (the context, kept); calls that do not fit the function at all: section 9.1, NC-01.
- **Rama:** not needed.

##### DV-04 — When the alert file of a CRITICAL cannot be written, the answer is success if Telegram took the message; the decision asks for the opposite (ISSUE, latent)
- **Area and flow:** the result of a CRITICAL send without its file.
- **Issue category:** intended against actual.
- **Intended behaviour and source:** the locked decision TG5: "If sentinel write raises OSError: log.error(), attempt Telegram anyway, return SendResult success=False" (IS-030); the build instruction says the same (IS-054). The test of this case looks at the log line only (IS-321). HISTORICAL.
- **Actual code path:** TN L493-502, L525-531; `scripts/liveness_probe.py` L276-286.
- **Actual behaviour and effective value:** FACT: the error is logged and Telegram is tried, as decided; the result then says success when a target took the message. That the file is missing shows only in an empty path of the result and in the line of the log. Two programs send a CRITICAL and read the result: `scripts/security_monitor.py` looks at the path and then writes a file of its own; the probe looks at the success and writes none.
- **Evidence:** NS-S014, NS-S016, CS-S080. Sufficient for the code.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) is not established: the decision names the case, but nothing shows that the file could not be written under the documented set-up. Not given.
- **Severity or impact:** small: the message itself went out by Telegram; the lasting copy and the mail are missing, and the answer does not say so.
- **Owner:** A14.
- **Cross-reference:** NS-P04; A03 E-02 (a file left half written, kept).
- **Rama:** not needed.

##### DV-05 — A failed send leaves who was not reached, but for most causes not why (ISSUE, minor)
- **Area and flow:** the failed-alerts log and the notifier's log lines after a failure.
- **Issue category:** failure handling.
- **Intended behaviour and source:** the locked decision TG8 gives the failed-alerts log a field `telegram_error`, "for full audit trail" (IS-033); "ERROR failures need an audit trail" (IS-029). When a refused message had left no trace of the reason, the old project called that a fault and wrote the answer's text into the log (IS-093, IS-244). HISTORICAL.
- **Actual code path:** TN L515, L555, L677-758.
- **Actual behaviour and effective value:** FACT: the field `telegram_error` holds the words "failed to deliver to" and the target, which the next field holds as well. A reason stands in the log only for an answer with a code other than 200, 429 and 5xx, for the end of the 8 seconds and for a full limiter. For a connection that is refused, a name that is not found, and the last try after a time limit, 429 or 5xx nothing says why. HISTORICAL: about 278 alerts that had failed in June 2026 the old project could later only suppose why, "the bot was most likely not yet a member of a freshly-created channel" (`docs/audit/backup_retention_and_telegram_delivery_22jul2026.md` L65-66); a refusal of that kind has been explained in the log since 14-Jul-2026 (IS-244), the other causes have not.
- **Evidence:** NS-S021, NS-S034, NS-S035; SR-S060. Sufficient.
- **Result and classification:** ISSUE (minor: no alert is changed, only what is known of its loss). FACT; HISTORICAL. KNOWN DEFECT considered: (d) is not certain, because the decision names the field and not its content. Not given.
- **Severity or impact:** after a failure one cannot tell from the records whether the network, the interface or the settings were the cause.
- **Owner:** A14.
- **Cross-reference:** NS-P06; SV-33; DV-07; A16 CW-06 and A16 CW-11 (which lines stand after a sending that failed; both kept).
- **Rama:** not needed.

##### DV-06 — An ERROR alert for which no target is set is lost with its text: no line in the failed-alerts log (ISSUE, latent)
- **Area and flow:** a send while the target's variable is not set, or no channel is enabled.
- **Issue category:** failure handling; intended against actual.
- **Intended behaviour and source:** the locked decision G8: "ERROR writes to failed_alerts.log on Telegram failure" (IS-001; IS-028, IS-029). The instruction on the channels wants for a missing variable: "WARNING logged, skipped" (IS-063; test IS-324); it does not say what follows when no channel is left. HISTORICAL.
- **Actual code path:** TN L508, L522, L548, L617-643.
- **Actual behaviour and effective value:** FACT: a target without its variable is left out before anything is tried, so it is neither reached nor failed. The result is failure, but the line in the failed-alerts log and the way by mail ask whether a target failed, and none did. An ERROR then leaves the title in the audit line and a warning about the variable; its text is gone. A CRITICAL keeps its alert file, and no line in the failed-alerts log. The case is that of the trading program's notifier, which takes its targets from the settings; the factory of the scripts makes no notifier at all without the variable (JN-01).
- **Evidence:** NS-S004, NS-S005, NS-S008, NS-S017, NS-S074. Sufficient for the code. The committed settings have one channel whose variable the documented set-up sets; the start check of the trading program does not ask for it, the pre-flight does.
- **Result and classification:** ISSUE (latent: it needs a missing variable). FACT; HISTORICAL. KNOWN DEFECT considered: (c) fails, the case lies outside the documented set-up. Not given.
- **Severity or impact:** none in the documented set-up; otherwise the record that is meant for lost ERROR alerts stays empty just then.
- **Owner:** A14.
- **Cross-reference:** NS-P05; TE-03; A01 C12 and A02 L-15 (kept).
- **Rama:** not needed.

##### DV-07 — The record of what was sent exists for the trading program only; in the watcher and in the scripts the same lines are bare words or nothing (ISSUE)
- **Area and flow:** the lines `alert_send` and `alert_send_caller` outside the trading program.
- **Issue category:** consistency across components; failure handling.
- **Intended behaviour and source:** "ALWAYS leave a machine-readable record" (IS-114); "A notification failure must ALWAYS remain observable" (IS-107, IS-256); "The alert stream could not be audited below CRITICAL" (IS-248), which the audit line was to end (IS-083, IS-084). The place that the texts name for the record is the log of the trading program (IS-110). HISTORICAL.
- **Actual code path:** TN L398-444; DEL L74-125; LOG L179-219, L399-402; AW L462-480; the log set-ups named in NS-S033.
- **Actual behaviour and effective value:** FACT: both lines carry all they know in added fields. Only the trading program's log set-up prints such fields. The watcher's own set-up prints time, level and the bare word (AW L478), so for its way by Telegram the record says neither which alert nor which result, apart from the level. In the scripts, 31 of the 33 places that make a notifier in this way, the line is a bare word or is not written at all; a WARNING or INFO that Telegram did not take then leaves no trace in A14's records.
- **Evidence:** NS-S003, NS-S033, NS-S036, SW-S060. Sufficient.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) is not established: the texts that want the record name the trading program's log as its place, and no source was found that names the watcher's or the scripts' output. Not given.
- **Severity or impact:** minor in itself, since no message is changed; but the question whether a script's alert went out cannot be answered from the system's records.
- **Owner:** A14; A15 (the logger).
- **Cross-reference:** NS-P09; A03 G-25, A07 SL-15, A20 LG-01, A16 CW-11, A17 SE-05 (the same loss in single programs, all kept); TE-01.
- **Rama:** not needed.

##### DV-08 — For a CRITICAL alert the record says that no line was written in the failed-alerts log, also when it was (ISSUE, minor)
- **Area and flow:** the field `failed_log_written` of the result and of the audit line.
- **Issue category:** consistency across components.
- **Intended behaviour and source:** the locked decision TG3 gives the result this field (IS-027); since 30-May-2026 "CRITICAL alerts now also write failed_alerts.log on Telegram failure" (IS-240; IS-086). HISTORICAL.
- **Actual code path:** TN L508-517, L525-531, against L548-565; L439-440.
- **Actual behaviour and effective value:** FACT: the function that writes the line answers whether it could; the way of ERROR passes the answer on, the way of CRITICAL drops it. The field is therefore always false for CRITICAL, in the result and in the line `alert_send`.
- **Evidence:** NS-S031. Sufficient.
- **Result and classification:** ISSUE (minor: only the record of a lost message is wrong). FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, no step that would pass the answer on was written when the line for CRITICAL was added. Not given.
- **Severity or impact:** who follows a lost CRITICAL by the audit line is told that the failed-alerts log does not hold it. No program reads the field.
- **Owner:** A14.
- **Cross-reference:** NS-P09; SV-33.
- **Rama:** not needed.

##### DV-10 — Whether any alert, by whatever way, reached a person (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the last step of every way: from the provider to the reader.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** the operator should learn of a CRITICAL event also when the trading program or Telegram is down (IS-003, IS-050); acceptance by a provider "is NOT delivery to a human" (IS-132). HISTORICAL.
- **Actual code path:** TN L717-718; AW L297, L584; MSN L386-387. No step asks for a person's answer (NS-S019).
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: the baseline holds no log, no alert file, no channel and no mailbox. HISTORICAL, in the order of time and in conflict (IC-11). 13-Jul-2026: a CRITICAL mail about a research job, "proven end-to-end by the recipient, not merely by a log line" (IS-317). 15-Jul: the mails of the evening did not arrive, the mail server had refused the sign-in (`docs/audit/system_health_audit_15jul2026.md` L21-23). 22-Jul: the Telegram alerts of the day before were received (IS-317). 25-Jul: one note says at its head that a CRITICAL mail was received, and further down that only the acceptance by the mail server is proven and that the arrival is "the one hop I cannot observe from here" (IS-303); the settings file took over "has delivered 82 CRITICALs; verified end-to-end 25-Jul" (IS-182). 27-Jul: three placements failed and "Rama saw one"; whether the other two gave a message "is still unknown" (IS-248). 01-Aug: an audit calls the delivery to the mailbox "provable only for CRITICAL", by the file mark (IS-319), although the mark proves the acceptance only (section 6.1). 05-Aug: three CRITICAL mails "arrived today" (IS-317). 29-Aug: mails sent on purpose, to try both ways, were "received in the new inbox", confirmed (IS-263, IS-314). 30-Aug: "ZERO alerts have reached either address" and "delivery is unverified in BOTH directions"; the receipt of one alert by a person was made the condition for the first run of the square-off notices the next day (IS-313). Whether it was confirmed stands in no text of the baseline.
- **Evidence:** NS-U03, SW-U02, CM-U01, CM-U03, SR-U01; SR-S060, SR-S061.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2); no side of IC-11 is chosen.
- **Severity or impact:** no statement is possible on whether the operator was reached on a given day.
- **Owner:** A14.
- **Cross-reference:** IC-11; WT-14, JN-10, TE-10; the words of section 6.1.
- **Rama:** not needed; no recollection is asked for.
