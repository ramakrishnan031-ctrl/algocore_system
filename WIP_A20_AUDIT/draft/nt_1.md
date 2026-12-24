##### NT-01 — The "09:20 final consolidated report" consolidates nothing: it holds the three signal checks of Phase C, so warnings of Phases A and B, the seven Config Sanity rows among them, stand in no message (ISSUE)
- **Area and flow:** which phase sends what (DLV, RPT); where the operator is told that he sees the results.
- **Issue category:** intended against actual; consistency across components.
- **Intended behaviour and source:** Phase C sends "the 09:20 final consolidated report" (IS-050); the configuration rows go into "the consolidated 09:20 email + Telegram" (IS-091; so also IS-158, IS-181, IS-206, IS-220); the operator's guide: "Where you see it: the 09:20 pre-flight email + Telegram, in a section titled Config Sanity with 7 rows", so that "you SEE what's active each morning" (IS-207, IS-208). The other rule, "Phase A/B clean runs are sentinel-only" (IS-051, IS-176; test IS-242), speaks of clean runs and of the banner (IC-04). HISTORICAL.
- **Actual code path:** DLV L57-73; ORC L226-233; RPT L193-394; CKI L28-61; CSN.
- **Actual behaviour and effective value:** FACT: a phase sends its own report when it is critical or when it is Phase C, and each report holds the checks of that run only; nothing in DLV or RPT reads another phase. The Config Sanity rows belong to Phase A; they stand in a message only on a morning on which Phase A is critical. A Phase A or B with warnings sends nothing; the banner of the briefing, which the text names as their place, shows counts without texts, and by then those of Phase C (TR-01). What is left is the text log, which no program reads (PD-S014). The subject of Phase C says "Pre-flight READY" also when Phase A was critical that morning. HISTORICAL: a subject of 24-Jul-2026 was "Pre-flight READY (1 warnings)" (IS-232); by TR-03 Phase A alone has two.
- **Evidence:** PF-S039 to PF-S041; PD-S011, PD-S014, PD-S035; a search for "consolidated" and for the readers of the three phases.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, no step that would join the phases was written. Not given.
- **Severity or impact:** not minor: an alert that the guide promises every morning is not sent. A warning about the configuration, a deleted key that came back or an override with a wrong symbol, reaches nobody unless he opens the log.
- **Owner:** A20; A02 (the guide's passage on the auditor); A16 (the banner).
- **Cross-reference:** PF-P03, PD-P05; TR-01, TR-03; A16 CW-05 (kept); IC-04.
- **Rama:** Q-02 (section 12.1).

##### NT-02 — "A buggy check can NEVER crash the whole pre-flight" holds for the first look only: an error in the second look after a repair, or while the check files are loaded, ends the phase without report, result file and message (ISSUE)
- **Area and flow:** `run_phase` and `attempt`: a repairable check whose test raises an error; the loading of the eleven check files.
- **Issue category:** failure handling; intended against actual.
- **Intended behaviour and source:** "a buggy check can NEVER crash the whole pre-flight -- a raised exception is converted to a FAIL CheckResult" (IS-008); "run() must never crash the whole pre-flight" (IS-024); the test looks at the first call only, with a check that cannot be repaired (IS-240). HISTORICAL.
- **Actual code path:** ORC L104-113, L202, L211-233; AFX L147-153; DBC L35-40, L104-126; BRK L83-98, L219-247; CKI L13-25.
- **Actual behaviour and effective value:** FACT: the first error becomes FAIL with the text of the error; a repairable check then goes to `attempt`, whose second look (AFX L150) stands in no try block, nor does the call in `run_phase` or in `main`. When the error comes again, the program ends there: the results gathered so far are lost, nothing is written to the result file, no message is sent. Two checks can come to this by their code. (1) Row 13, the journal mode of the database: the file is asked outside any try block, and for a file that is damaged so that the library no longer takes it for a database every question is an error (tried with the library alone on a scratch file); the repair cannot heal it, so Phase A ends at this row. (2) Row 17, the instrument file, when the calendar of the year is missing: an error in the first look (CH-09), and again in the second unless the repair has brought a file of today within 30 seconds. FACT, loading: an error in any of the eleven files, or in what they load at their head, ends every phase before the first check, B and C as well. The declared line still writes the error text into the log and a code other than 0 into the marker, which makes the briefing CRITICAL without a reason (A16 CW-04); a phase that the hook started leaves nothing at all.
- **Evidence:** PF-S002, PF-S010, PF-S014, PF-S018, PF-S023; PD-S013; the code of all eleven repairable checks, read again for this AUDIT: the six service rows, row 16 and rows 49 and 50 catch or avoid the errors of their own steps, apart from a path that the account may not look at.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (a), (b) and (d) hold for a repairable check that raises twice; (c) is not established, because no source shows that one did so under the documented set-up. Not given.
- **Severity or impact:** not minor: a damaged database, one of the gravest states of a morning, is the state in which Phase A reports nothing of what it found. The end code is the only sign of it. Whether it ever happened is not established (NT-03).
- **Owner:** A20.
- **Cross-reference:** PF-P01, PF-P07; A03 G-07 (an error of the result file skips the message, kept) and A03 G-24 (the hook's output, kept); A16 CW-04; CH-09; LG-01.
- **Rama:** not needed.

##### NT-03 — Whether, when and with what result the phases ran, how long they took and which messages went out (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the three declared lines, the hook and the delivery on the machine.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** three runs on every trading day (IS-001, IS-002, IS-132, IS-205); a second route after a missed one (IS-054). HISTORICAL.
- **Actual code path:** CRON L57-64; HOOK L58-96; DLV L76-98.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: no log, marker, result file or alert file of the period is in the baseline (FI-S031). HISTORICAL: legacy texts speak of runs: a result "READY" on 24-Jun-2026 (IS-187); the markers of all three phases on 15-Jul-2026 (IS-238); thirteen days of a good answer of the receiver to 16-Jul-2026 and false critical results after it (IS-224, IS-227); Phase A critical on 10-Aug-2026 (IS-185, IS-233); critical messages of "Phase B/C" counted in July (IS-231). They were written from output that does not survive. From the texts no rate, no duration and no complete day can be built.
- **Evidence:** PF-U01, PF-U03, PD-U01, PD-U02, FI-U01; PD-S008, PD-S030 to PD-S034.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2).
- **Severity or impact:** no statement on how often a finding of this AUDIT took effect is possible.
- **Owner:** A20; A16 (the installed table); A14 (the sending).
- **Cross-reference:** TR-01, NT-02, CH-04; A16's records on the installed table (kept).
- **Rama:** not needed.
