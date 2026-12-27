## 13. Probes, disk and the health endpoint (group F, questions 22 to 24)

### 13.1 The probes

| Probe | Declared start | Asks | Silent when | What it proves | What it does not see |
|---|---|---|---|---|---|
| Liveness `scripts/liveness_check.py` | every 5 minutes, 09:00 to 15:55 Mon-Fri | the service manager: is the trading unit active? | no trading day, outside the hours, kill switch on, same incident already told | the main process exists | a program that hangs, threads that ended, the feed, the database |
| Self-test of the alert ways `scripts/canary_healthcheck.py` | 08:20 daily | mail sign-in, Telegram's answer about the bot, waiting alert files, two units | all in order | the services accept a sign-in or a question | whether a message reaches a person; a watcher that does not run, until 21 files wait |
| Health endpoint `monitoring/healthcheck_server.py` | with the trading program | database, token, kill switch, retries, three threads | answers only when asked | what the program knows about itself at that moment | a program that does not answer at all; the feed, which is always given as in order |
| Disk `scripts/disk_monitor.py` | hourly | used share of the disk | below 75 % | the measured share | - |
| Metrics `scripts/capture_metrics_baseline.py` | every 5 minutes; 16:16 | machine and its own process | no drift | sizes, load of the machine | any value of the trading program |
| System Manager `scripts/system_manager.py` | 18:45 Mon-Fri | twelve checks of the day | never | the state of rows, files and units in the evening | missing heartbeats; what a check cannot measure is often in order |
| State check `scripts/check_vm_state.py` | by hand | the trading database | - | counts and lists | - |

- FACT: the table rests on SP-S090 to SP-S093, SP-S100 to SP-S105, SP-S110 to SP-S115, SP-S202, SP-S001, SP-S130, SP-S131, SP-S170, SP-S175, SP-S182, SP-S120.
- INTERPRETATION (question 23): no probe of A15 tests whether the trading program does the right thing. Liveness rests on the existence of the process; "healthy" on four or more simple states; the System Manager compares counts with limits after the day (SP-S105, SP-S091, SP-S172).

### 13.2 What the probes change

- FACT: the disk monitor removes files from 86 % use, a tenth of the old files in each run; the only trace is the number in its message (SP-S002, SP-S006).
- FACT: the System Manager can set a soft kill for the next day. The next start of the trading program clears every kill of an earlier day, so it has no effect there (SP-S183, SP-S184; the kill switch belongs to A13).
- FACT: the state check is called read-only, but two of its flags change rows of trades and orders (SP-S120, SP-S121).
- FACT: the metrics job, the self-test and the liveness probe write their own samples or state files; the liveness probe marks an incident as told before the message is sent (SP-S103, SP-S113, SP-S130).

### 13.3 The health endpoint and the boundary with A01

- FACT: `monitoring/healthcheck_server.py` (A15) holds the server and its answers. MAIN (A01) starts it, gives it three functions, and decides what the state of the threads is (SP-S090). The start is not tested: the log says "started" also when the port is taken (SP-S188; A01 W-13).
- FACT, three addresses: `/health` (200 or 503), `/metrics` (always 200, values that cannot be read are 0 or INACTIVE), `/metrics/prometheus` (five numbers) (SP-S091, SP-S092). Three values of `/metrics` are always 0 (SP-S196).
- FACT, readers: the pre-flight of A20 reads the first two, the dashboard the first; the third has none. None of the other probes asks the endpoint (SP-S094).
- FACT: the file names no access protection; a comment calls the answer unauthenticated (SP-S090; name and place only).
