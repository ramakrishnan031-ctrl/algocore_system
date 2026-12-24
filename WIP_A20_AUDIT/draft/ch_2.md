##### CH-06 — Two rows cannot turn red when they are run as declared, and a third passes with zeros when the program could not read its own numbers (ISSUE)
- **Area and flow:** row 19 (`holiday_today_check`), row 48 (`time_lock_window`), row 55 (`app_metrics`).
- **Issue category:** weakness; failure handling.
- **Intended behaviour and source:** row 55: "200 (signal pipeline queryable; surfaces signals/positions)" (IS-111), weight CRITICAL. Row 48: "pre-flight at 08:30 should be OUTSIDE the 18:00-08:00 copy time-lock. WARN (informational) if inside" (IS-098). Row 19: the holiday, weight CRITICAL (IS-079). Row 64: "no 503 backpressure building" (IS-124). The project's own measure for such rows: "a tautological one leaves you WRONGLY certain" (IS-119); "it could not have gone non-green for any input" (IS-183). HISTORICAL.
- **Actual code path:** ORC L184-187; BRK L286-300; SEC L104-127; ENG L63-77; HCS L133-261; `config/security.yaml` L150-151.
- **Actual behaviour and effective value:** FACT, row 19: ORC ends the run before the first check on a day without trading, with the same function and the same calendar, so the row's FAIL is never reached. FACT, row 48: 08:30 lies outside the committed hours 18 to 8 every day; only a run by hand before 08:00 or from 18:00 on can warn. FACT, row 55: the program answers 200 also when its queries fail. Its counts start at zero; when a query fails, that count and those after it keep the zero, and one line goes into the program's own log. The row passes all the same and can report 0 signals and 0 open positions. What it tests is that the port answers, which row 54 has just tested. Row 54 also asks the database, with two of these queries, the trades of the day and the kill switch: a database that cannot be read at all turns that row red, an error in the other queries does not. Row 63 of Phase C reads the same zero as "no signals received yet". Row 64 cannot warn either (A06 WD-13, kept).
- **Evidence:** RC-S014, RC-S029, RC-S032, RC-S038, RC-S039; HCS read again for this AUDIT.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered for row 55: (a), (b) and (d) hold; (c) is not established, no source shows a failed query. Not given. Rows 19 and 48 have no failing mechanism.
- **Severity or impact:** not minor for row 55: a critical row stays green when the numbers could not be read, and row 54 covers only a part of the case. Rows 19 and 48 change nothing; they fill the count of passed checks.
- **Owner:** A20; A15 (the metrics answer).
- **Cross-reference:** RC-P05; A06 WD-13 (kept); TR-02.
- **Rama:** not needed.

##### CH-07 — Checks that the texts place in Phase B do not exist, those of the program's memory and that of the watchman service, and neither the report nor a text of A20 says which dependencies no check looks at (ISSUE)
- **Area and flow:** Phase B; what the 64 rows leave out.
- **Issue category:** intended against actual; weakness.
- **Intended behaviour and source:** "The IN-MEMORY state checks (entry throttle / reservation counter / stuck-signal nudge) live in Phase B and are alert-only" (IS-096); "in-memory app state (…) is ALERT-ONLY" (IS-004). Of the two "app-lifecycle services (trading-system, trading-watchman)", which Phase A leaves out: "those are checked in Phase B" (IS-073). Against it: a look into the program's parts "would need an app-side /readyz; not built" (IS-112, IS-174; IC-06). HISTORICAL.
- **Actual code path:** STA L12-15; ENG L5-17, L333-339; SVC L4-8, L84-94; CKI L42-57.
- **Actual behaviour and effective value:** FACT: no row of Phase B asks for the entry throttle, the reservations or stuck signals. FACT: of the two services Phase B asks for the trading service alone; no row asks for `trading-watchman.service`, whose unit is in the repository. FACT: no row of any phase looks at the soundness of the database; at `analytics.db`, without which the program does not start (A03 Y-04); at the public tunnel and the way from the scanner to the receiver (A06 CK-10, A06 WI-08); at the names of the broker's credentials; at the agreement of the scanner map with the strategy files (A02 T-02); at the timer that watches the scheduler (`cron-watchdog.timer`); at the broker's own list of permitted addresses; or at the log-in for the e-mail that carries the pre-flight's own reports: rows 5 and 51 ask only whether the alert watcher runs and whether more than 50 alert files wait. HISTORICAL: on 15-Jul-2026 that log-in had failed since 03:20, none of the day's alert files had been delivered when the text was written, Telegram still worked, and the three phases had left their markers (IS-238, IS-270, IS-271). A monitor of its own, declared for 08:20 every day, tests the log-in (IS-273). The state of the price feed is in the answer of `/health` and is left out of the verdict on purpose (HCS L110-111). The report gives the number of passed checks and a percentage; it names none of these gaps.
- **Evidence:** PF-S007, PF-S008; RC-S005 to RC-S007, RC-S017, RC-S027, RC-S031, RC-S035, RC-S037; the lists of the three phases and the unit files, read again for this AUDIT.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, there is no mechanism. Not given.
- **Severity or impact:** not minor: a phase without findings can be taken for more than was looked at. For the e-mail the texts name a day, 15-Jul-2026; what the phases reported that morning is not established (NT-03).
- **Owner:** A20; the owners of the parts: A03 (the database files), A06 (the way of a signal), A04 (the credentials), A14 (the e-mail), A15 (the watchman, the monitor of 08:20).
- **Cross-reference:** RC-P05, RC-P07; IC-06; A02 F-12, A02 F-13, A02 T-02, A03 Y-04, A06 CK-10 and A06 WI-08 (all kept); NT-30.
- **Rama:** not needed.

##### CH-08 — The rows on running programs show a sign of life, not a start of today: a trading program left from the day before passes, and a service that is started over and over can pass (ISSUE)
- **Area and flow:** rows 5 to 10 and row 53 (services), row 45 (the security watcher's file), row 56 (the opening line of the day).
- **Issue category:** weakness; consistency across components.
- **Intended behaviour and source:** Phase B states that "the app is UP (token-watcher started it)" (IS-013, IS-110). The project's note of 06-Aug-2026 names the gap itself: "which cannot tell a fresh Thursday boot from Wednesday's process still running", "A green pre-flight at 09:14 is NOT evidence a boot happened" (IS-235). `activating` is healthy because the security watcher "spends most of its time in" it (IS-075, IS-172); a restart loop of the alert watcher is left to another monitor since 16-Jul-2026 (IS-075, IS-272). The watcher's file: "10 min => clearly down" (IS-097). HISTORICAL.
- **Actual code path:** SVC L23-41, L65-69; CKI L47-48; ENG L58, L169-175, L264-272; SEC L17, L54-62; OFF L75-97.
- **Actual behaviour and effective value:** FACT: the question to the service manager has the answer "active" for a process of any age. The age stands in the text of row 54 as seconds, without a test. When a program of the day before is still running, only the two rows that need an opening line of today notice that it was not started today. Row 56 warns "app may still be initialising", while the comment beside it says that at 09:14 this "means the app has not seeded today at all" (IS-115); row 57 warns that the deployed share is not available. FACT: `activating` counts as healthy for all seven services, although its reason speaks of one; a service that never stays up can pass at the moment of the question. HISTORICAL: on 15-Jul-2026 the alert watcher ended with an error and was started again without end (IS-271); the state between two starts, `activating`, is healthy for row 5. A repair is judged by the same answer (PF-S024). FACT: for the same file of the security watcher row 45 allows 600 seconds and the 09:20 briefing 300 (A16 CW-32); for the waiting alert files row 51 allows 50 and the monitor of 08:20 allows 20 (`scripts/monitoring_canary.py` L70).
- **Evidence:** RC-S001, RC-S002, RC-S028, RC-S034; PD-S032. No earlier topic has recorded it (search in the AUDITs of A01 to A17).
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, nothing in the code asks for the time of the start. Not given.
- **Severity or impact:** not minor: on a morning on which a program of the day before is still running and was not started anew, the service row, the health row and the metrics row can be green, and the only signs are two warnings, of which the first gives another reason. How often this happened is not established (NT-03).
- **Owner:** A20; A01 (the start and its opening line); A17 (the units).
- **Cross-reference:** RC-P05, RC-P06; A16 CW-15 (the row on `cron`, kept); LG-02.
- **Rama:** not needed.

##### CH-09 — When the calendar file of the year is missing, the check of the instrument file raises an error instead of falling back to calendar days as its text says (ISSUE, latent)
- **Area and flow:** row 17, the count of trading days since the last refresh.
- **Issue category:** intended against actual; failure handling.
- **Intended behaviour and source:** "Falls back to calendar days if the holiday calendar is unavailable" (IS-101). The other three readers of the calendar in A20 handle the case: ORC runs the phase (IS-023), row 19 warns "holiday calendar unavailable", and the start hook goes by the weekday (HOOK L43-48). HISTORICAL.
- **Actual code path:** BRK L83-98, L219-247, L292-300; `utils/holiday_guard.py` L25-49, L85-95; ORC L82-113; HOOK L43-48; AFX L147-153.
- **Actual behaviour and effective value:** FACT: the fallback covers a failed import only. The calendar function raises an error when the file of the year is absent, and it is called outside the try block. With an instrument file of an earlier day the row is then FAIL "check raised"; its repair starts the instrument program; if that brings a file of today within 30 seconds, the row is AUTOFIXED, otherwise the second look raises again and Phase A ends without a result (NT-02), before row 24, which would name the missing file. FACT: the repository holds the calendar of 2026 only.
- **Evidence:** PF-S005, PF-S018 (the error); the sentence on the fallback and the list of the committed files, read for this AUDIT.
- **Result and classification:** ISSUE (latent). FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold; (c) fails for the committed files, which hold the year in question. Not given.
- **Severity or impact:** latent: it needs a year whose file was not added. On such a day the trading program does not start either (A02 L-01), and the phase that should say why sends nothing, unless the repair brings a file of today in time.
- **Owner:** A20; A05 (the calendar file and its reader).
- **Cross-reference:** NT-02; TR-34; A02 L-01 and A16 JR-03 (both kept; the second counts the pre-flight among the reporters of a missing file, which holds when row 24 is reached).
- **Rama:** not needed.

##### CH-10 — Which values the checks met on the machine, and whether the packages they need were there (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the inputs of the 64 rows on the machine.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** the rows assume a machine with the clock package, the broker library, the six services, a stored address, a token and an instrument file (IS-070, IS-074, IS-078, IS-081). HISTORICAL.
- **Actual code path:** VMH, SVC, BRK, ENG; the declared lines (CRON L57-64).
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: memory, disk, services, the stored address, the dates of token and instrument file, the cash and the carried positions of the period; whether the clock package and the broker library were installed for the Python of the declared lines; whether the broker key's name had a value there. HISTORICAL: on 21-Jun-2026 the clock package was not installed (IS-213); a text of 10-Aug-2026 names the cash of that morning (IS-233).
- **Evidence:** RC-U01 to RC-U03; A17 DD-02.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2).
- **Severity or impact:** how often CH-01 to CH-04 took effect cannot be said.
- **Owner:** A20; A17 (the packages).
- **Cross-reference:** TR-02, CH-01, CH-03, CH-04; NT-03.
- **Rama:** not needed.
