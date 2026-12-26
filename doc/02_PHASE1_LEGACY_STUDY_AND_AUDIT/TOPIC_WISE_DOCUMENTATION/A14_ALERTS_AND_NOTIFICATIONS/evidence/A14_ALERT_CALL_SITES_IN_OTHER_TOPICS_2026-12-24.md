# A14 evidence: the alert call sites in the files of other topics

**Status:** APPROVED — evidence for the A14 STUDY, approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75). Checked by Claude against its sources in a separate pass; no independent helper checked it (D-74, D3); passed, with the STUDY, by ChatGPT's step-5 review (25-Dec-2026).
**Date:** 2026-12-24
**Revision history:** First version, 2026-12-24: written by Claude from static reading of the fixed baseline after the A14 opening commit was verified (D-74). Approved by Rama on 2026-12-26 with the A14 topic package (Decision Register, D-75): status marked APPROVED; content unchanged.
**Purpose and scope:** Every place outside A14's own files that hands an alert to A14's code or sends a message by its own way: the producer, the event, the data passed, the entry point, and what the producer does around the call (question group 7 of the A14 opening direction, and the producer side of groups 2, 4 and 6). The events and the decisions behind them stay with the topics that own them; this file records the handoff only.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read on 24-Dec-2026 as text only. No file was run, imported or tested; no service was contacted.
**Related documents:** `A14_SEND_PATH_AND_SETTINGS_2026-12-24.md` (section 0: labels, short names, placeholders; NS statements); the other A14 evidence files; the approved records of A01 to A13, A16, A17 and A20, named where they already hold a point.

## 1. How the places were found

- CS-S001 FACT, method: all Python files outside `tests/` were read with Python's own syntax reader (as text, nothing was run) for calls of the notifier's methods, of `send_alert_recorded`, `write_critical_sentinel` and `alert_job_result`, and for the making of a notifier. Shell files, unit files and the cron file were searched by word. The places were then read.
- CS-S002 FACT, counts outside A14's own files:

| Way into A14's code | Calls |
|---|---|
| `send` of a notifier | 85 |
| `send_alert`, `send_info`, `send_critical` of a notifier | 5, 3, 1 |
| `send_warning` (does not exist, CS-S042) | 1 |
| `send_alert_recorded` (DEL) | 6 |
| `write_critical_sentinel` (CRT), called directly | 16 |
| `alert_job_result` (CRA) | 1 (HBT L160) |
| MSN, made and wired | 1 (MAIN L3343) |
| inline program in a shell file | 1 (`deploy/token_watcher.sh` L74-90) |
| own request, without A14's code | 1 (MAIN L264-285) |

- CS-S003 FACT: the parts of the trading program share the one notifier that MAIN makes (L2628) and hands over. The programs of the tables 2.4 and 2.5 make their own by `from_env` (30 places) or `from_config` (1 place).
- CS-S004 FACT, reading of the tables. "Owner" is the topic to which the index gives the file; for MAIN it is A01, and A13 for the failure callbacks (L657-843). In brackets stands the topic of the event when it is another one. Unless the remark says otherwise: the part has a notifier, the caller catches every error of the call, writes an ERROR log line and goes on, and it does not read the result of the send. The six calls of `send_alert_recorded` stand without a guard, because that function raises nothing (DEL).
- CS-S005 FACT, the 118 calls of the first six rows of CS-S002 by the owner of the place, counted by a script over the tables of section 2; they stand in 53 Python files:

| A01 | A03 | A04 | A05 | A06 | A07 | A09 | A10 | A11 | A12 | A13 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 2 | 2 | 5 | 2 | 3 | 1 | 11 | 6 | 25 | 10 | 22 | 7 | 5 | 1 | 2 |

  A01's 14 include the `send` inside MSN's wiring (MAIN L3348). With the 118 come MSN itself and MAIN's own request (A01) and the inline program of `deploy/token_watcher.sh` (A04). A02 and A08 hold no call; the tests (A19) were left out.

## 2. The places

### 2.1 `main.py`

| Lines | Owner | Way; severity | Event; data passed | Remark |
|---|---|---|---|---|
| L264-285 | A01 | own request; none | start on a weekend or holiday; reason, date, next trading day | once per date by a marker file, written also when no message went out (L2133-2149); errors swallowed |
| L333, L347 | A01 (A07) | own `send` without alert file, then a file; CRITICAL | start ended by invalid strategy files; file names, reasons | once per start; notifier made for it (L331) |
| L674 | A13 | `send`; CRITICAL | critical failure reported by a part; source, reason | after the soft kill (L669). MAIN gives this callback to the live feed only (L2930; CS-S061) |
| L704 | A13 | `send`; WARNING | force close at 15:15; fixed text | after the soft kill (L698); once a day by its caller |
| L744 | A13 | `send`; CRITICAL | three failed broker calls; reason | after the hard kill (L736) |
| L782 | A13 (A09) | `send`; CRITICAL | daily loss limit; fixed text | before the closing (L797) and the soft kill (L811) |
| L832 | A13 (A04) | `send`; CRITICAL | order whose cancellation failed; two order identifiers | after the soft kill (L827) |
| L920 | A01 (A12) | `send`; WARNING | 14:45, positions open before the square-off; symbol, direction, quantity, price | once a day; none when nothing is open; logs "sent" without reading the result (L926) |
| L1024 | A01 (A09) | `send`; INFO | capital read again at 09:15, changed by more than 1 rupee; old, new, difference | WARNING log line after an error |
| L1434, L1459 | A01 (A12) | recorded; CRITICAL | evening exit held back: identity conflict; delivery position without protection; symbol, trade, status, strategy, product | once per trade and kind in a process |
| L1513 | A01 | `send`; INFO | evening exit; time | errors swallowed |
| L1545 | A01 (A12) | recorded; WARNING | evening exit deferred; count, time | once per process |
| L1797 | A01 | `send`; INFO | program stops; version, time | |
| L2668 | A01 (A02) | `send`; `WARN` | settings files changed since the last session; file names | once per start |
| L3270 | A01 (A15) | `send`; CRITICAL | evidence recorder not built; error | errors swallowed |
| L3343-3357, L3377 | A01 (A12) | MSN | square-off notices | CM file, sections 3 and 4 |
| L4039 | A01 (A06) | file | webhook not reachable after the start; address, detail | no Telegram message; default folder |
| L4191 | A01 | `send`; INFO | program active; account, capital, market state, time | once per start |

### 2.2 `capital/`, `broker/`, `data/`, `core/`

| Lines | Owner | Way; severity | Event; data passed | Remark |
|---|---|---|---|---|
| KSW L637 | A13 | `send`; WARNING for two scheduled reasons, else CRITICAL | soft kill; reason, fixed text | only when the state changes |
| KSW L917 | A13 (A04) | `send`; CRITICAL | the broker refuses the machine's network address; address, broker's text | at most once an hour, marked before the send (L909); before the message up to two outside services are asked for the address |
| KSW L1412, L1460 | A13 | `send`; CRITICAL | hard kill: unknown product; cover order not closed; symbol, quantity, trade, detail | no limit at the place |
| KSW L1508 | A13 | recorded; CRITICAL | hard kill: position not closed in the retry time; symbol, side, quantity, trade | once per trade in 300 s, marked before the send (L1495) |
| `capital/strategy_governor.py` L175 | A09 | `send`; WARNING | strategy paused after a daily loss; loss, limit, time | once per pause |
| `broker/token_monitor.py` L203 | A04 | `send`; CRITICAL | broker session no longer valid; error text | before the soft kill (L218); once per episode, marked before the send (L199) |
| `data/live_feed.py` L398, L458 | A05 | `send`; WARNING | feed connects again; tries used up outside market hours; counts | never sent: no notifier (CS-S040); errors swallowed |
| `data/live_feed.py` L494 | A05 | recorded; ERROR | tries used up in market hours; counts | never sent (CS-S040); the record says `suppressed` |
| `core/effect_telemetry.py` L212 | A15 | `send_critical` | the parts built at the start differ from the expected list (missing, unexpected or unknown); one line | once per start |
| `core/evidence_contract.py` L354 | A15 | `send`; CRITICAL | first evidence failure of a day; state, detail | the error goes to the recorder, which swallows it |
| `core/state_store.py` L345 | A03 | file | change of the database version refused; versions, two flags | folder of the database file; the error then goes up to the program (L355) |

### 2.3 `orders/`, `signals/`

| Lines | Owner | Way; severity | Event; data passed | Remark |
|---|---|---|---|---|
| OPL L750 | A10 | `send`; WARNING | sector unknown for too many trades; counts | once per session, marked before the send (L742); errors swallowed |
| OPL L1174 | A10 | `send`; WARNING | slippage guard stops an order; side, reason, prices | before the reservation is released (L1186) |
| OPL L1756 | A10 | `send`; INFO | order placed; direction, prices, quantity | per order |
| OPL L1906 | A10 | `send` without severity | order ended partly filled; symbol, quantities, price | cannot be sent (CS-S042) |
| OPL L1978 | A10 | `send`; WARNING | broker refused the entry; status, trade, reason | per order |
| OPL L2416 | A10 (A11) | `send`; INFO | exit by target or stop; symbol, price, result | per exit |
| OPL L4010 | A10 (A11) | recorded; CRITICAL | emergency exit after a failed stop; trade, side, quantity, price, reason | per event |
| OPL L4110, L4136 | A10 | `send`; WARNING | low liquidity (spread; depth); numbers | per order; errors swallowed |
| OPL L4372 | A10 | `send`; CRITICAL when the stop is wrong, else WARNING | stop or target not as expected after a fill; trade, detail | per fill |
| OPL L4427 | A10 | `send`; WARNING | placing failed; status, reason | before live orders are cancelled (L4440-4445); left out when the caller has sent its own message |
| ORR L525 | A12 | `send`; WARNING | old order rows closed; count | per sweep |
| ORR L801 | A12 | `send`; WARNING | delivery position without a local trade; symbol, quantity | per position at each start |
| ORR L1441, L1454 | A12 | `send`; INFO for an own leg, CRITICAL for an outside close | position found closed; leg, trade, prices, quantity, result, evidence | per close |
| ORR L1581 | A12 | `send`; WARNING | position stuck in closing set back to open; symbol, trade, quantity | per event |
| ORR L1855 | A12 | `send`; WARNING | position without local trade and without a stop; symbol, quantity, price | once per symbol and day |
| ORR L1968 | A12 | `send`; CRITICAL | too much sold by the system, covered; text | once per symbol and day (the list is emptied daily, L1788-1794) |
| ORR L2161 | A12 | `send`; CRITICAL | cover position that cannot be closed; text | no limit at the place; the code's own comment expects about three, or an unlimited row for a trade still pending (L2135-2145) |
| ORR L2513 | A12 | `send`; WARNING | position partly closed outside; trade, quantities | per event |
| ORR L2931 | A12 | `send`; CRITICAL | stop missing at the broker; order, trade, result of the emergency exit | every cycle, by decision (`bypass_backoff`, L2872-2875) |
| ORR L3131 | A12 | `send`; CRITICAL | emergency exit refused, no further try; symbol, trade, verdict, broker's text | once per trade and process |
| ORR L3597 | A12 | `send`; CRITICAL or WARNING | double exit leg cancelled; text | per event |
| ORR L3924 | A12 (A09) | `send` with `context`; CRITICAL | capital differs from the broker's; twelve values | at most once per setting (1,800 s), counted in cycles, marked before the send (L612) |
| ORR L4545 | A12 | `send`; CRITICAL | entry found twice under one tag; trade, symbol | every cycle, no limit (L4284-4285) |
| ORR L4609 | A12 | `send`; WARNING | entry recovered; trade, symbol, quantity, price | once per recovery |
| `orders/eod_squareoff.py` L682, L703 | A12 (A15) | `send`; INFO | daily summary; trades, results, symbols | the caller catches (L560-565) |
| `orders/eod_squareoff.py` L1802, L1866 | A12 | `send`; CRITICAL | recovery at the start failed; square-off missed with open positions; date, error, symbols | once per start |
| MIS L1318 | A12 | `send` with `message`; CRITICAL | critical square-off states; state, detail | cannot be sent (CS-S042); the same event goes to MSN first (L1309-1315) |
| `orders/cnc_gtt_monitor.py` L747 | A11 | `send`; WARNING or CRITICAL | twelve places call it: orders at the broker that protect delivery positions; symbol, trade, order identifier, quantity | one kind once per order (L310), one once a day and only in paper mode (L393-407, L428), others in each cycle while the state lasts (L332, L443, L536, L727) |
| `orders/tgt_retry_manager.py` L389 | A11 | `send`; INFO, WARNING or CRITICAL | four places call it: target placed, given up, loop fails, loop works again; text | loop failure at most once per setting, marked before the send (L195) |
| `orders/shadow_tracker.py` L737 | A11 | `send`; INFO | a simulated round ended; price, result | off at the baseline (`shadow_tracker.enabled: false`) |
| `orders/structure_exit_manager.py` L333 | A11 | `send`; WARNING | exit on a break of structure; trade, prices | not built at the baseline (`structure_exit_enabled: false`); errors swallowed |
| `orders/breakeven_manager.py` L365 | A11 | `send`; WARNING | stop could not be moved; symbol, trade, stop, error | built nowhere (A11 SB-03) |
| `orders/sl_breach_monitor.py` L185 | A11 | `send`; ERROR | price past the stop, stop missing; prices, quantity, side | built nowhere (A11 SB-04); the message stands before the order (L221) |
| `signals/signal_processor.py` L545 | A06 | `send`; INFO | signal accepted; strategy, score, prices, quantity | per signal; three lines of the text hold fixed words (L536, L537, L543; A09's AUDIT, referral R3) |
| `signals/signal_processor.py` L1227 | A06 | `send_warning` | signal too old; symbol, age | cannot be sent (CS-S042); errors swallowed |

### 2.4 `scripts/`

All of these make their own notifier. The times are the declared ones of REG (A16's).

| File, lines | Owner | Way; severity | Event; data passed | Remark |
|---|---|---|---|---|
| `auto_refresh_token.py` L288 | A04 | `send_alert`; CRITICAL, INFO on success | account not found; credentials missing (names); renewal failed; renewed; account name, error | 08:15; WARNING log line after an error |
| `backup_retention.py` L240 | A03 | `send`; WARNING | copies removed or skipped, or run ended; counts | DEBUG log line after an error |
| `capture_metrics_baseline.py` L304 | A15 | `send`; WARNING | measured values moved; summary | 16:16; DEBUG |
| `check_cron_drift.py` L208 | A16 | `send_alert`; CRITICAL or WARNING | schedule differs or a job gave no sign; names | 18:00 |
| `compute_strategy_metrics.py` L218 | A07 | `send`; ERROR | strategy taken out of trading; name, reasons | never sent: the caller gives no notifier (CS-S041) |
| `copy_gate.py` L286, L295 (L319); `request_copy.py` L58, L75, L91, L110 | A17 | `send`, then a file; WARNING or INFO | copy pass denied, given or withdrawn, a copy blocked; reason, sign-in name, arguments of the command | reads the result (CS-S080) |
| `approve_ssh_keys.py` L64 | A17 | `send`; WARNING | keys approved; number and fingerprints | an error becomes a line of its output; reports "sent" without reading the result |
| `cron_watchdog.py` L60 | A16 | file | one of two watching jobs gave no sign today; names | prints "written" also after an error |
| OFF L764 | A16 | `send`; WARNING | the machine's schedule differs from the registry; the differences | only with the option `--check-change` (L888-898), which no declared job, unit or script gives |
| OFF L800, L804, L845 | A16 | `send` without alert file, twice; file; INFO, `WARN` or CRITICAL | briefing and evening report; jobs, health | L800 cannot be sent, L804 follows (CS-S042); 09:20 and 18:50 |
| `disk_monitor.py` L174 | A15 | `send`; WARNING or CRITICAL | disk space; numbers | each hourly run while the state lasts; WARNING log line after an error |
| `eod_broker_reconcile.py` L416, L418 | A12 | `send_alert` CRITICAL; `send_info` | evening comparison with the broker; summary | 15:58; WARNING log line after an error |
| `eod_verify.py` L225 | A12 | `send_info` | evening check; summary, also when it lists faults | 15:55; WARNING log line after an error |
| `fetch_fno_ban.py` L268 | A05 | `send_alert`; WARNING | list not fetched or old; reason | 08:35; WARNING log line after an error |
| `forward_shadow_record.py` L275 | A18 | file | job ended by an error; error | 18:15; default folder; errors swallowed |
| `gemini_data_integrity_check.py` L247; `gemini_premarket_brief.py` L174; `gemini_trade_coach.py` L205; `gemini_weekly_patterns.py` L131 | A15 | `send`; WARNING for the first, INFO | text of a language model, shortened | DEBUG log line after an error |
| `gemini_log_review.py` L251, L269, L284 | A15 | `send` INFO; file; `send` `WARN` | review text; review failed: date | 16:20; after an error L251 leaves a DEBUG log line, L284 nothing |
| `gemini_watchman.py` L252 | A15 | `send`; ERROR | words of alarm in a model's text; shortened text | each batch; what the model gets can hold the records of other alerts (SR-S034); DEBUG log line after an error |
| `liveness_probe.py` L276, L285 | A15 | `send` CRITICAL, then a file | trading service not running; state of the unit | once per incident, marked before the send (L242-243); reads the result; for the file only file errors are caught |
| `monitoring_canary.py` L297, L305 | A15 | `send` WARNING, then a file | a watching path failed; names | 08:20; reads the result; for the file only file errors are caught |
| `premarket_healthcheck.py` L242 | A20 | `send_alert`; CRITICAL | check failed; names | no schedule |
| `reconcile_pnl.py` L259; `reconcile_positions.py` L308 | A12 | `send`; ERROR or WARNING; ERROR | difference to the broker; numbers, symbols | the first has no schedule; 15:45 |
| `reconstruct_excursions.py` L402, L505 | A15 | file | reconstruction failed, a trade vanished, or more than five windows shorter than a minute (L81, L389-401); ended by an error; counts, error | 15:50; default folder; L505 swallows errors |
| `refresh_instruments.py` L279 | A05 | `send`; ERROR | instrument list not valid; errors | never sent: the caller gives no notifier (CS-S041); errors swallowed |
| `security_monitor.py` L1205, L1217 | A17 | `send` by finding; file for CRITICAL | ten checks; finding | own list of repeats; reads the path of the alert file (CS-S080) |
| `strategy_registry_officer.py` L201, L210 | A07 | `send` WARNING or INFO; file always | new or conflicting strategies; names | 16:22 |
| `system_manager.py` L926, L932 | A15 | `send` without alert file; file always; INFO or CRITICAL (L1337) | evening report; whole report | 18:45 |
| `preflight/deliver.py` L78 | A20 | file (HTML); INFO, `WARN` or CRITICAL | pre-flight report; report | its Telegram half uses OFF's function (CS-S042) |

### 2.5 `reports/`, `ops/`, `utils/`, `deploy/`

| File, lines | Owner | Way; severity | Event; data passed | Remark |
|---|---|---|---|---|
| `reports/daily_report.py` L1918 | A15 | `send_info` | report written; file name | only with an option; WARNING log line after an error; nothing on failure |
| `ops/control_tower/reporter.py` L55 | A15 | `send`; CRITICAL or WARNING | open findings: a CRITICAL at every daily run, a HIGH only when it is new or came back (L25-37); groups, reasons | 17:05; a finding that the operator has marked is left out (CS-S065); errors go up to the runner, which ends with 1 |
| HBT L160 | A16 | `alert_job_result` | end of a job with `alert=True`; job, times, error text | CM file, section 1; errors swallowed |
| `deploy/token_watcher.sh` L85 | A04 | `send_alert`; WARNING | service stopped after 3 kinds of exit; fixed text | once per kind and day, marked before the send (L97-98); the marks are removed as soon as the service runs (L103, L140-141) |

## 3. Calls that send nothing at the baseline

- CS-S040 FACT, the market-data feed has no notifier: `data/live_feed.py` L129 starts with none and says "set via set_notifier() from main.py"; no production code calls that function for the feed (MAIN's one call, L2648, is for the kill switch). Its two warnings are skipped and its third alert ends as a record with the word `suppressed` (DEL L95-100). A05's AUDIT holds this as LF-02. A lost feed reaches the operator through MAIN's callback instead (CS-S061).
- CS-S041 FACT, two scripts give their alert function no notifier: `scripts/compute_strategy_metrics.py` L322 (a demotion leaves a CRITICAL log line only; A07 SL-08) and `scripts/refresh_instruments.py` L410 (A05 IR-03). For the second, the job's end still gives an alert, because the job ends with 1 (L429-442; CM file, section 1).
- CS-S042 FACT, four calls do not fit the notifier's function (NS-S040, NS-S018):

| Place | What does not fit | What follows |
|---|---|---|
| MIS L1318-1322 | `message` instead of `body`; no source module | ERROR log line; MSN has had the event before (A12 AM-02) |
| OPL L1906-1910 | no severity | ERROR log line; the operator gets nothing (A10 AL-04) |
| `signals/signal_processor.py` L1227 | the method `send_warning` does not exist | nothing, the error is swallowed (L1230-1231); the 60-second mark is set before it (L1225; A06 PQ-03) |
| OFF L800-802 | `parse_mode` is unknown | caught; sent again without it (L803-805), so the text goes out with its marks as plain characters (A16 CW-07) |

- CS-S043 FACT, four parts that hold a call are not at work at the committed settings: two are switched off (`orders/shadow_tracker.py`, `orders/structure_exit_manager.py`) and two are built by no production code (`orders/breakeven_manager.py`, `orders/sl_breach_monitor.py`).
- CS-S044 HISTORICAL, the same kind of mistake at other places, by the code's own comments: a missing severity lost the alert for a paused strategy until 24-Jun-2026 (`capital/strategy_governor.py` L176-181); a missing source module kept the evidence alert from ever being sent, "while every test (all of them used a fake sink) stayed green" (`core/evidence_contract.py` L342-349). The commit texts of 09-Aug-2026 leave the call of `send_warning` open under the name N9-14 (SR file).

## 4. The message and the action: order and waiting

- CS-S050 FACT: a send runs in the thread of its caller, which waits until it ends (NS-S001, NS-S023 to NS-S026, NS-S028). At these places the message stands before an action of the trading program, so the action waits for it:

| Message | Severity | What waits |
|---|---|---|
| daily loss limit, MAIN L782 | CRITICAL | the closing of the positions (L797) and the soft kill (L811) |
| signal accepted, `signals/signal_processor.py` L545, called at L1371, L2192 and L2514 | INFO | the entry order (L1446, L2251, L2553), with the capital already reserved (A06 ET-03) |
| exit by target or stop, OPL L2416 | INFO | the cancellation of the other exit order (L2434) and the release of the capital (L2449) |
| hard kill, unknown product, KSW L1412, called at L1841 and L1971, and from ORR L2192 | CRITICAL | the closing order for that position |
| hard kill, cover order, KSW L1460 | CRITICAL | the next positions of the same pass |
| broker session invalid, `broker/token_monitor.py` L203 | CRITICAL | the soft kill (L218) |
| placing failed, OPL L4427 | WARNING | the cancellation of live orders (L4440-4445) and the release of the capital |
| low liquidity, slippage, refused entry: OPL L4110, L4136, L1174, L1978 | WARNING | the release of the capital (L1300, L1186, L1991) |
| delivery position: protection to be renewed; leaked order: `orders/cnc_gtt_monitor.py` L618, L353 | CRITICAL; WARNING | the new protective order (L621); the deletion of the old one (L356) |

- CS-S051 FACT: at the other places of tables 2.1 to 2.3 that are at work and announce an action, the action comes first. (Of the parts of CS-S043 that are not at work, `orders/sl_breach_monitor.py` also sends before its order, L185 and L221, although its text and its comment, L191 and L197, say that the exit has gone out.) Comments at KSW L1496-1507, OPL L4002-4009, `data/live_feed.py` L485-493 and MAIN L1536-1544 call this an invariant: no safety step may depend on a message.
- CS-S052 HISTORICAL: the old project knew of the wait on the way to an order. The settings file says that the signal message "fires BEFORE placement, capital already reserved" and that for this reason the limit went from 30 to 8 seconds on 25-Jul-2026 (SYC L396-409). Commit `488e7e3f` of that day leaves the order of the two steps as it was and records a change as "a QUEUED OPTION, not a todo".
- CS-S053 FACT, a soft kill sends its message inside its own call, after the state is stored (KSW L590-637). Every caller that acts after a soft kill waits for that message too, for example the evening square-off, when no kill is active before it (`orders/eod_squareoff.py` L382-387).
- CS-S054 FACT, several sends in one pass add up: the hard kill's message per position that it could not close (KSW L1491-1519); the reconciler, whose checks send inside one cycle; the messages of MIS (CM file). Each has its own 8 seconds, and all share one limiter of 20 requests a minute (NS-S025).

## 5. Several messages for one event, and events without one

- CS-S060 FACT, repeated by design or without a limit: ORR L2931 and L4545 each cycle; `orders/cnc_gtt_monitor.py` L332, L443, L536 and L727 each cycle; ORR L2161 for a trade still pending; `disk_monitor.py` and `gemini_watchman.py` each run; `ops/control_tower/reporter.py` at each daily run while a CRITICAL finding is open and not marked (CS-S065).
- CS-S061 FACT, two or three messages for one event:

| Event | Messages |
|---|---|
| lost feed (gap over 600 s, tries used up in market hours, no price for too long) | soft-kill alert (KSW L637), "Critical Failure" (MAIN L674) |
| order whose cancellation failed | soft-kill alert, MAIN L832 |
| 15:15 force close | soft-kill message, MAIN L704; both WARNING |
| daily loss limit | MAIN L782, soft-kill alert |
| broker session invalid | `broker/token_monitor.py` L203, soft-kill alert |
| stop missing at the broker | emergency exit refused (ORR L3131), soft-kill alert, ORR L2931 |
| two protective orders active for one delivery position | soft-kill alert, `orders/cnc_gtt_monitor.py` L727 |
| low liquidity before an entry | OPL L4110 or L4136, then OPL L4427 (L1300-1304 does not leave it out); both WARNING |
| positions differ from the broker's in the evening | `reconcile_positions.py` L308 (ERROR), then the job alert (CRITICAL; CM-S005) |

  A soft-kill alert comes only when the state changes (KSW L572-584): under a kill that is already active only the other message is sent.
- CS-S062 FACT, one CRITICAL alert can also reach the operator twice: by Telegram, and by e-mail from its alert file (SW file).
- CS-S063 FACT, events that write a CRITICAL log line and hand no alert over: a hard kill as such (KSW L690-754; A13 BK-07), and so a capital error that ends in one (`capital/fund_manager.py` L1010-1034, L2490-2503), whose second route, a callback, MAIN does not give (L2718-2736); three failed changes of a stop, or a price past it, in `orders/smart_tgt_manager.py` (L772-783, L876-890), whose callback MAIN does not give either (L2973-2988). Production code outside A14's files holds 237 calls that write a CRITICAL log line (counted with the syntax reader). The project's log set-up hands none of them to the alert code (LOG; SR file).
- CS-S064 FACT, a fault sent as INFO: `eod_verify.py` sends its summary with `send_info` for every result, also for "EOD ISSUES FOUND" (L208-227), so it is dropped without a trace when Telegram is down (NS-S011). `eod_broker_reconcile.py` chooses between CRITICAL and INFO (L415-418).
- CS-S065 FACT, a mark set by a person: only one producer was found that has one (word search "acknowledg", "acked" and reading). With a command of the control tower (A15) the operator marks a finding (`ops/control_tower/cli.py` L1-8, L48-57), and `ops/control_tower/reporter.py` L25-37 then leaves this finding out of its messages. The mark belongs to the finding, not to a message, and nothing asks whether a message was read.

## 6. Direct use of the alert file

- CS-S070 FACT, 16 calls write an alert file without the notifier (table 2, "file"). AW reads the word of severity from `context.severity` and takes CRITICAL when it is missing (AW L192, L253). Six calls give it: `copy_gate.py`, OFF, `cron_watchdog.py`, `gemini_log_review.py`, `system_manager.py` and `preflight/deliver.py`. Ten do not: three give a `context` without it (MAIN L4039, `core/state_store.py`, `reconstruct_excursions.py` L402), seven give no `context`. So the e-mail calls these ten CRITICAL: in the subject and in the line under the text, or, where the caller gives a subject of its own (MAIN L351, `strategy_registry_officer.py` L213), in that line. That differs from the place's own word at two of them: the Telegram message of `monitoring_canary.py` is a WARNING (L297), that of `strategy_registry_officer.py` a WARNING or INFO (L201). `gemini_log_review.py` gives its file CRITICAL (L276) and its Telegram message `WARN` (L285) on purpose (L261-266).

| Folder given | Places |
|---|---|
| none: `data_store` under the current folder (CRT) | MAIN L4039; `forward_shadow_record.py` L275; `reconstruct_excursions.py` L402, L505; `liveness_probe.py` L285; `monitoring_canary.py` L305 |
| `data_store`, written in the code | MAIN L347; `cron_watchdog.py` L60; `gemini_log_review.py` L269; `strategy_registry_officer.py` L210 (the last three under the program's own root) |
| from a setting | OFF L845 (with a fallback, L777-783); `system_manager.py` L932; `copy_gate.py` L295 and `security_monitor.py` L1217 (`config/security.yaml`) |
| folder of the database file | `core/state_store.py` L345 |
| given by its caller | `preflight/deliver.py` L78 |

- CS-S071 FACT: AW looks in one folder, `alerts.sentinel_dir` (NS-S070). All of these name `data_store` at the committed settings; if the setting changed, the places of the first, second and fourth row would go on writing elsewhere (A02 K-20, A03 E-04).
- CS-S072 FACT: direct writers do not pass the switch (NS-S013) and give no failed-alerts line. When the file cannot be written, a log line remains, or nothing (`forward_shadow_record.py`, `reconstruct_excursions.py` L505).
- CS-S073 FACT: at six of the 16 places the file is the only message of the event: MAIN L4039, `core/state_store.py` L345, `cron_watchdog.py` L60, `forward_shadow_record.py` L275, `reconstruct_excursions.py` L402 and L505 (whose text at L387 names Telegram as well). At the other ten the same event also has a Telegram message; four programs write the file only under the condition of CS-S080.

## 7. How the callers learn the result

- CS-S080 FACT: four programs outside MAIN read the result of a send; every other call of the tables ignores it, and so do the six users of `send_alert_recorded`:

| Program | Test | When Telegram fails | When the switch is off |
|---|---|---|---|
| `copy_gate.py` L290-299 | neither path nor success | writes its own file | success: no file, no message; its text says that this case is covered (L276-277) |
| `liveness_probe.py` L276-286 | success | writes its own file, although the notifier has written one: two e-mails (A03 G-10) | success: nothing goes out |
| `monitoring_canary.py` L297-306 | success | writes its own file | success: nothing goes out |
| `security_monitor.py` L1205-1219 | path of the alert file | the notifier's file is enough | no path: writes its own file |

- CS-S081 FACT, texts that say "sent" without a look at the result: KSW L923-926; MAIN L926; ORR L3962 ("CRITICAL alert sent", kept in the reconciler's table); `approve_ssh_keys.py` L57-67; `premarket_healthcheck.py` L235-246; `cron_watchdog.py` L72 (also after an error).
- CS-S082 FACT, marks against repetition that are set before the result is known, so a failed message also uses up the place of the next one: KSW L909 (one hour), KSW L1495 (300 s), ORR L612 (1,800 s), `broker/token_monitor.py` L199 (whole episode), OPL L742 (session), `signals/signal_processor.py` L1225 (60 s), `orders/tgt_retry_manager.py` L195, `liveness_probe.py` L242-243 (whole incident), `deploy/token_watcher.sh` L97-98 (day), MAIN's holiday marker (day). The commit texts of 09-Aug-2026 name "five stamp-before-send limiters" as left for later (SR file). `security_monitor.py` stores its list after the sends (L1384-1391).

## 8. Unknown

- CS-U01 UNKNOWN / NOT ESTABLISHED: which of these events happened, which of the calls ran, and what was delivered. The tables describe the code.
- CS-U02 UNKNOWN / NOT ESTABLISHED: how long a caller really waited at the places of CS-S050.
- CS-U03 UNKNOWN / NOT ESTABLISHED: whether a program outside the repository also used the bot or the mail account.

## 9. Points for the AUDIT

- CS-P01: messages before the action they announce, INFO messages among them (CS-S050 to CS-S054), against the texts that call the opposite an invariant.
- CS-P02: calls that never fit the notifier, and parts without a notifier (CS-S040 to CS-S044); with A05 LF-02 and IR-03, A06 PQ-03, A07 SL-08, A10 AL-04, A12 AM-02, A16 CW-07.
- CS-P03: marks against repetition set before the result (CS-S082).
- CS-P04: results that nobody reads, texts that say "sent", and the switch that looks like success to two programs that watch the system (CS-S080, CS-S081).
- CS-P05: several messages for one event, and messages without a limit (CS-S060 to CS-S062); the only mark with which a person can stop a repetition (CS-S065).
- CS-P06: events without an alert (CS-S063; with A13 BK-07), and faults reported as INFO (CS-S064).
- CS-P07: the severity words of direct alert files, and their folders (CS-S070, CS-S071; with A02 K-20 and A03 E-04).
- CS-P08: the word `WARN` (NS-S010; SW-S032), and ERROR where the text says CRITICAL: `data/live_feed.py` L484-496, `refresh_instruments.py` L275-280 (with A05 IR-02), `compute_strategy_metrics.py` L8-9 and L219 (with A07 SL-10).
