##### OW-01 — At 13 places of the trading program the message stands before the action, so the action waits until the message is sent or given up (ISSUE)
- **Area and flow:** the order of message and action; the table of section 8.1.
- **Issue category:** flow and state; consistency across components (conflicting sources) (examined: failure handling, OW-30).
- **Intended behaviour and source:** no locked decision speaks of the order at these 13 places. The later texts want no waiting: "notification must never block the trading path" (IS-137); a failed notification "cannot skip, delay or alter the SOFT_KILL" (IS-220); at place 7 "Cancellation is first" (IS-200). Against them (IC-14): the sequence for the daily loss limit has the message as its first step (IS-198); the signal's message "fires before order placement" (IS-199); and the change of 25-Jul-2026 shortened the wait and left the order as it was on purpose, "ORDERING DELIBERATELY UNTOUCHED", with a move of the message as "a QUEUED OPTION" (IS-247). HISTORICAL.
- **Actual code path:** the table of section 8.1; MAIN L774-815; KSW L590-640, L1838-1844, L1969-1974; ORR L2185-2198; `orders/cnc_gtt_monitor.py` L349-356, L615-621, L714-718; `orders/eod_squareoff.py` L382-387.
- **Actual behaviour and effective value:** FACT: every send runs in the thread of its caller, and at these 13 calls the code goes on to the action only when `send()` has come back. In the ordinary case that is the time of one request; when Telegram does not answer, it is the limit of section 8.1 and more (OW-02). FACT: a failure changes nothing (OW-30); the waiting can. After the signal's message come the tests for a kill and a stop of the program and, in the order placer, the test for a moved price (place 10), so an entry that was announced may not be made; for a kill and a stop no second message says so. (For the throttle this is A06's ET-03, which leaves the kill and the stop to A13 and A14; A13's list of inherited items keeps them as context.) Place 13 calls an order "deleted" before the deletion is tried; when it fails, an ERROR line is all that follows. FACT, two more waits of the same kind: the soft kill sends its message inside its own call, after its state is stored, so whatever its caller does next waits as well, for example the cancelling and closing of the evening square-off; and where one pass sends several messages, their waits add up (CS-S053, CS-S054).
- **Evidence:** NS-S001, NS-S028, CS-S050 to CS-S054; the 13 calls and what follows each of them, read again. Sufficient for the order, the guards and the use of the result; how long callers really waited is not established (OW-10).
- **Result and classification:** ISSUE: the sources conflict, and the code has the older order at these places. FACT; INTERPRETATION (the last but one column of the table); HISTORICAL. KNOWN DEFECT considered: (d) fails, two sources want the message first and a third leaves the order open. For place 7 the label given in A10 AS-08 stays there. Not given.
- **Severity or impact:** not minor: at places 1, 4, 5, 6, 7, 12 and 13 a closing, a halt, a cancellation or a protective order waits for a message. The size is up to 8 seconds for each message at the committed settings, more for a CRITICAL (OW-02).
- **Owner:** A14 (the length of a send; the contract in DEL); for the order at each place A13 (MAIN L782, KSW), A06 (the signal), A10 (OPL), A04 (the token monitor) and A11 (the protective orders).
- **Cross-reference:** CS-P01; OW-02, OW-04, OW-30; A10 AS-08, A06 ET-03, A09 FL-10, A11 SB-27 (a part that nothing builds) (all kept); IC-14.
- **Rama:** Q-02 (section 14.1).

##### OW-02 — The limit of 8 seconds "for a whole send" leaves out the alert file, the failed-alerts line, the mail route and part of a request, so a CRITICAL can hold its caller longer (ISSUE)
- **Area and flow:** the time limit of `send()`.
- **Issue category:** intended against actual; consistency across components (conflicting sources).
- **Intended behaviour and source:** "ONE wall-clock budget for a whole send()" (IS-076); "hard wall-clock cap on ONE send(), shared across channels" (IS-177); "this is what stops a hung Telegram endpoint from holding an order/kill/signal path" (IS-187). Against them the text of the same change: "The CRITICAL email fallback is not in that budget", because without its variables the mail function "returns at the missing-credentials branch before any socket op" (IS-245; IC-12). The locked decision knows a limit for one request and a number of tries (IS-026). HISTORICAL.
- **Actual code path:** TN L450-531, L597-643, L654-758, L764-851; SYC L393-412.
- **Actual behaviour and effective value:** FACT: the 8 seconds begin when the text of the message is ready, and they cover the wait at the limiter, the requests and the pauses between tries. Before them stands the alert file of a CRITICAL with its forced write to the disk. After them stand the line in the failed-alerts log and, for a CRITICAL of the trading program that no target took, the e-mail, with up to 15 seconds for each step of the mail exchange. HISTORICAL: the reason of July 2026 for leaving the mail out was that its three variables were missing on the machine; a commit of 29-Aug-2026 says that they had been set (IS-263), and the comment in the settings file was not changed. INTERPRETATION, by the library's text (NS-S024): a request gets the rest of the time as one number, which holds for the connection and again for each wait for data, and the search for the address is not covered; so a single request can last longer than the rest. FACT: the tests of the limit use a clock of their own and a substitute for the request (IS-332); they show the reckoning, not the library.
- **Evidence:** NS-S023, NS-S024, NS-S026, NS-S050 to NS-S053; the lines and the tests read again. Sufficient for the code; whether the three variables were set at the baseline (NS-U01) and how long sends took (OW-10) is not established.
- **Result and classification:** ISSUE: the sources conflict, and the code follows the narrower one. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (d) fails, the text of the change itself names the mail as outside the limit. Not given.
- **Severity or impact:** not minor: five of the 13 calls of section 8.1 send a CRITICAL, among them the closing at the daily loss limit and in a hard kill. With the mail route at work, a Telegram that does not answer makes them wait for the 8 seconds and then for the mail.
- **Owner:** A14.
- **Cross-reference:** NS-P07, NS-P10; OW-01, OW-10; WT-04 (the end of the mail exchange), TE-04; IC-12.
- **Rama:** not needed.

##### OW-03 — After an answer 429 the notifier tries up to three more times, although the decision allows one more try (ISSUE, minor)
- **Area and flow:** the further tries inside one send.
- **Issue category:** intended against actual (conflicting sources).
- **Intended behaviour and source:** the locked decision TG6: "HTTP 429: sleep min(Retry-After, 5s), retry once" (IS-031; so also IS-055, and the header of the program, IS-071). Later texts name one number for every kind: "retry attempts per channel" (IS-176); "Rate limited: respect Retry-After, retry (TG6 / FIX-097)" (IS-092). IC-05. HISTORICAL.
- **Actual code path:** TN L654-758; SYC L390-391.
- **Actual behaviour and effective value:** FACT: a 429 is counted like a time limit or a 5xx: up to `max_retries` more tries, three at the committed settings, each after the waiting time that Telegram names, at most 5 seconds. With the 8 seconds for the whole, two to four requests fit, depending on that time. The test of this case, "test_http_429_sleeps_and_retries_once" (IS-322), gives one 429 and then a good answer; it does not show what follows a second 429.
- **Evidence:** NS-S021, NS-S022; the lines and the test read again. Sufficient.
- **Result and classification:** ISSUE (minor: within the same limit one or two requests more). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, later texts name further tries without the limit of one. Not given.
- **Severity or impact:** minor: the message has more chances; the requests use places of the limiter of 20 a minute, which is short just then.
- **Owner:** A14.
- **Cross-reference:** NS-P08, NS-P12; OW-32, OW-33; TE-04; IC-05.
- **Rama:** not needed.

##### OW-04 — Each critical state of the MIS square-off holds the pass for up to 10 seconds while its notice is sent, also before the exits and when the time is already short (ISSUE)
- **Area and flow:** the square-off notices (MSN) inside a pass of the MIS square-off.
- **Issue category:** failure handling; flow and state; intended against actual.
- **Intended behaviour and source:** no locked decision speaks of these notices; their own texts do: "NON-BLOCKING BY CONSTRUCTION" (IS-261); "A blocking SMTP retry or telegram timeout here could BY ITSELF push the pass past the 15:12 cutoff", therefore "the caller is never held beyond it" (IS-140); "notification must never block the trading path" (IS-137). HISTORICAL.
- **Actual code path:** MSN L159, L290-310, L339-412; MIS L486-501, L739-922, L1216-1256, L1295-1324; MAIN L3343-3353, L3377-3378; SYC L59, L90-102, L271.
- **Actual behaviour and effective value:** FACT: MIS calls the notice in the thread of its pass. The two sendings run in threads of their own, but one after the other, and the pass waits for each, at most 5 seconds; one state can so hold it for up to 10 seconds. FACT, where: before the first exit, when the time left is less than the estimate (MIS L490-497), and in the loop over the symbols, for a cancellation that failed, a position that could not be read again or an exit that the broker refused (L773, L790, L819, L852, L907); each time the next symbols wait. After the last exit of a pass a wait holds back only the next look of the loop. FACT: the limit holds for one sending; for the sum of a pass there is none. The estimate of a pass (0.4 seconds and 0.8 for each symbol) and the margin of 20 seconds, whose parts the settings file lists, leave the notices out (MIS L270-275; SYC L96-100). INTERPRETATION: with two slow ways and the committed cap of five open positions, up to about 40 seconds can stand before the fifth exit, of the 180 between the second pass (15:06) and the end (15:09). The notice that the time is short comes when less than the estimate is left, 4.4 seconds for five symbols; its own wait can be longer than that.
- **Evidence:** CM-S022, CM-S024, CM-S027, CM-S030, CM-S031; the lines read again. Sufficient for the code; whether such a state met slow ways is not established (CM-U02).
- **Result and classification:** ISSUE. FACT; INTERPRETATION; HISTORICAL. KNOWN DEFECT considered: (b) fails: the limit of each sending works as written, and whether the sum reaches the end of the window depends on the number of states. Not given.
- **Severity or impact:** not minor: what waits is the closing of the remaining intraday positions, just when something has already gone wrong.
- **Owner:** A14 (the notices); A12 (the pass and the places at which it reports).
- **Cross-reference:** CM-P02; OW-01, OW-36; DV-01, DV-34; JN-06; A12 AM-02 and A12 AM-12 (both kept).
- **Rama:** not needed.

##### OW-10 — How long callers really waited for a message, and how often a send was given up (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the length of sends on the machine.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** 8 seconds as the most that the way to an order may lose (IS-177, IS-178). HISTORICAL.
- **Actual code path:** TN L398-444, L677-704; MSN L395-412.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: the baseline holds no log. FACT: the notifier's audit line has no length of the send, so even with the logs only the two warnings, for the end of the 8 seconds and for a full limiter, would tell of a long one; the square-off notices do keep the time of each sending. HISTORICAL: the texts of July 2026 work the length out from the settings, "computed from the SHIPPED config by execution" (`MSG:488e7e3f`), and name no time taken on the machine; by a comment of that month the mail route had been entered seven times (SYC L429), so at least that often Telegram had not taken a CRITICAL.
- **Evidence:** NS-U02, CS-U02; NS-S030, CM-S035; a search of the legacy documents for such times.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2).
- **Severity or impact:** how much time OW-01, OW-02 and OW-04 cost on a given day cannot be stated.
- **Owner:** A14.
- **Cross-reference:** OW-01, OW-02, OW-04; A10 AS-08 (its part on the length, kept).
- **Rama:** not needed; no recollection is asked for.
