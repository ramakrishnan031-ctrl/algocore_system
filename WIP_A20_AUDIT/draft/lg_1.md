##### LG-01 — Errors that the pre-flight catches leave a bare word in the log and nowhere their reason, that of an alert that could not be written among them (ISSUE)
- **Area and flow:** the warning and error records of ORC, AFX and DLV in a declared run.
- **Issue category:** failure handling.
- **Intended behaviour and source:** the pre-flight's own text wants an error of the delivery caught: "a delivery failure must never crash the run" (IS-026); that its reason may be lost is said nowhere. The logger wants "setup_logging() at startup first" (IS-159). For the repair engine logging "is best-effort" (AFX L26). HISTORICAL.
- **Actual code path:** ORC L34-39, L82-89, L228-233; AFX L26-31, L141-145; DLV L76-98; LOG L266-274; MAIN L2178.
- **Actual behaviour and effective value:** FACT: a declared run attaches no output to the logger; what that drops is counted in A03 G-25 (kept) and is not raised again. Left for A20 is what remains of its warnings and errors. FACT: A20 writes the reason, the path and the action into added fields of the record. By the rules of Python's logging library such a record is then printed as its message alone. So when a declared run cannot write the alert file of a critical phase, its log `logs/preflight.log` gets the words "preflight.deliver.email_failed" and not the cause; the exit code is 0, and the result file does not say that no alert went out. The same holds for Telegram, for a calendar that could not be read and for a repair that was refused.
- **Evidence:** PF-S042, PF-S045, PF-S046.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) and (b) hold; (d) fails, no source promises the reason, and one calls logging best-effort. Not given.
- **Severity or impact:** not minor: that a critical alert was not written shows only in one word of a log that no program reads (PD-S014). The banner of the briefing is not touched.
- **Owner:** A20; A15 (the logger).
- **Cross-reference:** PF-P05; NT-01, NT-32, FX-35; A03 G-25 (the dropped records) and A03 G-24 (phases that the hook started), both kept.
- **Rama:** not needed.

##### LG-02 — Phase A is written as the look before the program starts, but it is declared for 08:30, after the fetch of the token that is declared for 08:15 and starts the program; it does not ask whether that start took place, and two of its texts speak of a start still to come (ISSUE)
- **Area and flow:** the declared times of the token program (08:15), of the program's start that follows it, and of Phases A (08:30) and B (09:14).
- **Issue category:** flow and state (steps in another order than the texts); consistency across components.
- **Intended behaviour and source:** Phase A is "everything testable while the trading app is DOWN" (IS-005, IS-012, IS-200); the program "auto-starts on token arrival (~08:15-09:00), so being down at 08:30 is EXPECTED" (IS-072); the predecessor "Catches problems early — before token arrives and main system starts" (IS-131); three texts outside A20 put the start near 08:30 (IS-276). Against it: the opening line of the day is written at "08:15:2x–08:15:36" on five measured days (IS-229), and Phase A is "fifteen minutes AFTER the 08:15 boot" (IS-185, IS-233; IC-07). HISTORICAL.
- **Actual code path:** CRON L52, L58, L61; CKI L28-55; SVC L4-8, L85-92; DBC L85-88; STA L73-78.
- **Actual behaviour and effective value:** FACT: by the declared times the token is fetched fifteen minutes before Phase A, and a fresh token starts the program. HISTORICAL: it did so within a minute. INTERPRETATION: on a morning on which these lines ran and the fetch succeeded, Phase A looks at a machine on which the program already runs. FACT: no row of Phase A asks for the trading service or the opening line of the day; in the pre-flight a start that failed is first asked for in Phase B, by the declared times at 09:14, one minute before the market opens. HISTORICAL: by the note of 17-Jul-2026 the program started that day at 08:15:51 and stopped itself at 08:16:09 (IS-274); Phase A had no row that could say so. FACT: two texts then mislead: a kill of an earlier day "app auto-clears at startup" and "app will migrate … at startup" are warnings about a start to come, while on such a morning they mean that the start did not clear, did not migrate or did not take place. A repair of Phase A and the write lock of row 14 then meet a database in use.
- **Evidence:** PD-S005, PD-S015; RC-S005, RC-S026, RC-S036; `docs/audit/fix2_preflight_capital_checks_10aug2026.md` L139-143.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, no mechanism orders the two. Not given.
- **Severity or impact:** not minor: by the declared times a failed start stays unnamed by the pre-flight for about an hour, and the two signs of it that Phase A has are written as harmless. By these times Phase A comes too late to warn before the start.
- **Owner:** A20; A16 (the declared times); A01 and A04 (the start after the token).
- **Cross-reference:** RC-S026; CH-08; TR-30; IC-07; A13 RV-01 and A13 RV-10 (the liveness check from 09:00), both kept. Other monitors of the morning are A15's.
- **Rama:** Q-01 (section 12.1).

##### LG-03 — Texts of the pre-flight that the code has left behind or never followed, names that promise more than the check does, and fields that nobody reads (ISSUE, minor)
- **Area and flow:** the heads of the files, the names of rows, the check contract.
- **Issue category:** intended against actual (documentation against code); weakness (unused parts).
- **Intended behaviour and source:** the texts themselves: Phases B and C come "in the next build step" (IS-021); RPT is "This first cut" whose e-mail and Telegram texts "land with the dry-run step" (IS-039); the file is rewritten "after each auto-fix" (IS-034); "Broker calls go through broker/zerodha_adapter only" (IS-006); the screen text is "the per-day .log content" (IS-038). HISTORICAL.
- **Actual code path:** ORC L13-14, L195; RPT L4-12, L126; SNT L4-6; PKG L19-20; AFX L12-13; BRK L141-158; CIN L161-182; SEC L86-101; BAS L78-106; HOOK L65-66; OFF L800-805.
- **Actual behaviour and effective value:** FACT, texts: all three phases and all four texts are built; the file is written once per phase (A03 G-06, kept); the broker rows use a client of their own (A04 CL-01, kept; IC-09); one log file holds all days; the table named in AFX was never written (A03 H-15, kept). FACT, names: `long_strategies_enabled` looks at the direction, not at the switch; `auth_recovery_primed` tests that a file can be imported and has three functions; the text of row 62, "signals can arrive", rests on an answer on the machine itself (A06 CK-10, kept); the pre-flight's Telegram message is sent under the title "Cron Officer". FACT, unused: the expected duration of each check, the flag that the program is up, the numbers that checks return, and the hook's branch for Phase C are read or reached by nothing.
- **Evidence:** PF-S013, PF-S022, PF-S032, PF-S043, PF-S050; PD-S014; RC-S016, RC-S019, RC-S029, RC-S037.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT: not considered (texts and names).
- **Severity or impact:** minor: no result changes; a reader of the head of a file or of a row's name learns something that is not so.
- **Owner:** A20; A16 (the sender's title).
- **Cross-reference:** PF-P09, RC-P05; IC-09; A03 G-06, A03 H-15, A03 E-06 (the log without a limit), A04 CL-01, A06 CK-10, A16 SD-13 (all kept).
- **Rama:** not needed; IC-09 stays open (section 12.3).

##### LG-04 — The predecessor script was to be deleted after 23-Jun-2026 and is still in the repository; if it is started, it opens the database in the way that the new check was written to avoid (ISSUE, minor)
- **Area and flow:** `scripts/premarket_healthcheck.py`.
- **Issue category:** weakness (a file that no route starts); intended against actual.
- **Intended behaviour and source:** "Kept (NOT cron'd) as a 2-day rollback safety net; delete after the Monday 22-Jun + Tuesday 23-Jun live proof" (IS-130; IS-007, IS-179, IS-203); its first purpose (IS-131, IS-188). HISTORICAL: an audit of 05-Jul-2026 calls the deletion overdue (`docs/audit/audit_05jul2026.md` L104).
- **Actual code path:** PMH L1-252; REG and CRON (no entry); `tests/unit/test_preflight_parity.py` L20.
- **Actual behaviour and effective value:** FACT: no declaration, program or unit starts it; one test imports it to compare the two lists. FACT: its database test opens the program's own store, which writes when it is opened; it still sends its own Telegram message and ends with code 1 on a failure, against the rule of its successor. Its last change is of 21-Jun-2026.
- **Evidence:** PD-S020 to PD-S025.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT: not considered.
- **Severity or impact:** minor: no active route leads to it and it is no phase of the pre-flight; it takes a person to start it.
- **Owner:** A20; A03 (the way of opening, D-05, kept).
- **Cross-reference:** PD-P04; A02 F-12 (its own list of files, kept); A16 SD-13 (its printed crontab line, kept); A16 SD-14 (the runbooks that still name it at 08:30, kept; IS-280, IS-281); A16 JR-12 (its heartbeat name, kept).
- **Rama:** not needed.
