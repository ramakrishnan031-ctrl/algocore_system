# N4 area 9: signal intake (4 files, 51 selected tests; read in full with helpers)
## Findings
F|A09 PQ-07|NO|test_gate8_sector_toctou.py:45-50|The test gives the risk engine its own sector function that answers one fixed sector; the processor tests pass no sector lookup. No read test uses the real instrument cache for the sector.
F|A14 NC-01|NO|test_signal_processor.py:572; test_alert_delivery_contract.py:73-79|The expired-signal test checks the stored status only and passes no notifier. The delivery test uses the missing function name as sample error text, but no test drives the place that calls it.
F|A06 WI-03|NO|test_signal_processor.py:469, 1809|Only the processor's stop is tested; no read test stops the receiver.
F|A06 WD-04|PINS|test_webhook_receiver.py:434|A repeat after QUEUE_FULL is asserted to be accepted, with the same price and time; a new alert with another price in the same slot is not tested.
F|A06 WD-07|PINS|test_webhook_receiver.py:878, 841|IN_PROCESS with code 200 is asserted for a repeat of the same scanner. In the two-scanner test the claim is released by hand between the two posts.
F|A09 PQ-04|PINS|test_signal_processor.py:2324|The immediate re-queue is asserted; waiting time and number of repeats are not asked.
F|A13 EV-04|NO|test_signal_processor.py:2301, 2347|The kill switch call and the status write always succeed in these tests.
## Files
T|test_webhook_receiver.py|17|real receiver, Flask test client, real store|L914, L1338 and L1373 ("sweeper evicts") run a copy of the sweeper's loop written in the test, not the production sweeper. L1294 checks numbers that it set itself. L1373 is named "can be readmitted" and asserts DUPLICATE. L755 checks nothing decisive when the two posts fall into different time slots. L677 removes the cache entry by hand to stand for expiry.
T|test_signal_processor.py|19|real processor and store; screener, sizer, engine, placer and money hand-made|L687 accepts either of two statuses. L1557 uses one worker, so its counter can only be 1. L2369 sets the mode twice on the same path, so both halves run the same code.
T|test_gate8_sector_toctou.py|3|real FundManager, RiskEngine and store|Would catch a second position admitted over the sector limit.
T|test_alert_delivery_contract.py|12|real helper; stand-in senders|L209, L226 and L242 check source text only.
