The calls and events for which nothing is sent at the baseline, read again. For this AUDIT every call was compared, with Python's own syntax reader, with the parameters of the function that it names: four do not fit, the four of CS-S042 (FACT). "Held by" names the record that counts the point; what an earlier topic holds is not counted again.

| Place; event | What does not fit or is missing | What happens each time | What the operator gets for the event | Held by |
|---|---|---|---|---|
| MIS L1318-1322; a critical state of the square-off | `message` is no parameter; the text and the source module are missing | a type error before the function starts; caught; an ERROR line with the state, without the reason (L1323-1324) | the notices of MSN, called just before (L1309-1315) | A12 AM-02 |
| OPL L1906-1910; an order that ended partly filled | the severity is missing | a type error; caught; an ERROR line with the reason (L1911-1912) | nothing by this call | A10 AL-04, A11 FP-13 |
| `signals/signal_processor.py` L1227-1229; a signal that was too old | the notifier has no function `send_warning` | an attribute error; caught; nothing is written (L1230-1231) | nothing | NC-01 |
| OFF L800-802; the reports of the cron officer and of the pre-flight | `parse_mode` is no parameter | a type error; caught; the same text is sent without it (L803-805) | the text, with the marks of the other form as plain characters | A16 CW-07 |
| `data/live_feed.py` L398, L458; the feed connects again; tries used up outside market hours | the feed is given no notifier (L129) | the call is passed over | nothing | A05 LF-02 |
| `data/live_feed.py` L494; tries used up in market hours | the same | a record with the word `suppressed` | the messages of MAIN's callback and of the soft kill, which come before it (OW-35) | A05 LF-02 |
| `scripts/compute_strategy_metrics.py` L218; a strategy is to be taken out of trading | its caller gives no notifier (L322) | the call is passed over | nothing by this call | A07 SL-08 |
| `scripts/refresh_instruments.py` L279; the list of instruments is not valid | its caller gives no notifier (L410) | the call is passed over | the message about the failed job, without the reason | A05 IR-03 |
| `orders/smart_tgt_manager.py` L772-783, L876-890; a stop that cannot be moved | no callback and no notifier are given | a CRITICAL line in the log | nothing | A11 SB-16 |
| KSW L690-754; a hard kill as such | no call is written | a CRITICAL line in the log | messages about single positions only, when one cannot be closed | A13 BK-07 |
| `core/time_authority.py` L245-246; a clock that is wrong by more than the alert limit and less than the limit that halts | the function that would send is not given (MAIN L370-378), although a locked decision asks for the alert (IS-004; IS-190) | the step is passed over; not even a log line (SR-S040) | nothing | A01 C30 |

No program of A14 reads log lines, so a CRITICAL line in the log alerts nobody by itself (SR-S006, CS-S063). The places that rely on such an "alerter" are counted by their owners: A11 LC-08, A12 AR-21, A13 BK-07. A fault that goes out as INFO (`scripts/eod_verify.py` L225; CS-S064) is counted in A12 EJ-09 and A12 EJ-15; events of A12 without a message in A12 AR-51 and A12 EQ-25.

One difference is noted for A05 and not counted: the comment at `data/live_feed.py` L484 calls the message of L494 CRITICAL, the call gives it as ERROR (L496). It is never sent; MAIN's callback sends the event as CRITICAL.

A coverage observation without a result: for nine events two or three messages go out (CS-S061), some alerts repeat in every cycle or run (CS-S060), and one producer only lets a person set a mark against repetition (CS-S065). No source asks for one message for each event, and the texts at several of these places want the repetition (for example IS-209). Where a repetition is a fault, its owner holds it (A12 AR-15, A11 GT-24).
