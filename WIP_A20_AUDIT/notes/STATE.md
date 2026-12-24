# A20 AUDIT: state (read this first after a restart)

- 24-Dec-2026, 14:05 IST. M3 AUDIT started after ChatGPT's PUSH VERIFIED for the STUDY commit 10ee3054 (sent by Rama 14:00 IST).
- Model Opus 5.6, effort max (Rama, 14:03 IST). NO helpers. Save after every small part (Rama, 12:59, 13:02 and 14:03 IST).
- Alarm 24-Dec-2026 16:15 IST stays set. During long work set the next one for the following 5-hour window.
- Baseline: trading-system-prod-snapshot at 970aabf3, read-only. No legacy check, script or test is run. No credential file is opened.
- Work folder: /home/user/a20/audit/au (copy /mnt/project-files/a20/audit/work; branch wip/a20-audit, folder WIP_A20_AUDIT).
- Save with: bash tools/ckpt.sh "message" (scan first, then push and compare with the remote).
- Pattern: A17 AUDIT (tools and templates in /mnt/project-files/a17/audit/work).
- ChatGPT's priorities for A20: 1 trust of the readiness result; 2 hidden or not notified critical failure; 3 do the checks test what
  their names promise; 4 repairs; 5 reporting, logs, declared schedule. Use the 12 groups of STUDY section 16 and the 25 points as a
  coverage list; do not turn every point into an ISSUE. Findings concise, evidence-led, within A20's ownership.
- Register follow-up in the AUDIT commit (TCR 175th): A20 Status field: Rama approved the STUDY commit (card 13:56 IST), PUSH VERIFIED.

## Steps
1. [in progress] method, prefixes, intent sources (is_src), conflicts (ic)
2. records by priority; 3. inherited items; 4. assembly and own checks; 5. ask Rama: helpers or none for the check; 6. package for ChatGPT.

## Plan of the records (written 24-Dec-2026, 14:12 IST; verify each at the code before writing)
Prefixes (0 uses before): TR trust of the result; NT hidden or not notified; CH what the checks test; FX repairs; LG reports, logs, times, predecessor, texts.
- TR-01 no joined result of the day (RPT L414-420; SNT L4-7). TR-02 SKIPPED used for "could not look", weight CRITICAL, READY (DD-02 of A17 kept).
  TR-03 Phase A never READY on a normal morning (row 17 before 09:00; row 30 LONG files).
- NT-01 the "09:20 final consolidated report" holds Phase C only. NT-02 second look raising ends the phase without result; import error too.
- CH-01 broker rows 20-23 skipped while the token is fresh. CH-02 failure sentence of get_public_ip taken as an address. CH-03 changed address: fails until file removed.
  CH-04 carried positions / resting orders make rows 41, 42, 56 CRITICAL. CH-05 log_rotation asks the calendar day before (minor).
  CH-06 rows that cannot turn red (55, 19, 48; 64 kept by A06 WD-13). CH-07 state checks promised for Phase B do not exist; uncovered dependencies.
  CH-08 row 53 is-active cannot tell today's start (check earlier records first); row 45 600 s vs briefing 300 s (check A16 CW-32).
- FX-01 two permitted repairs without a check (minor; A03 D-15). FX-02 no second evaluation after a repair. FX-03 reason of a failed repair not in the report (minor).
- LG-01 log records of phases without output. LG-02 Phase A at 08:30 after the program's normal start 08:15. LG-03 out-of-date texts (minor). LG-04 predecessor still there (minor).
- UNKNOWN: runs, durations, messages (PF-U01, U03, PD-U01, U02, FI-U01); values and packages (RC-U01-03); repairs on the machine (PF-U02).
- MATCH from number 30: alert-only; exit code; whitelist and dry-run; AUTOFIXED covers WARN; no kill of the worker; atomic file; ban window; hook window; final sample of
  Phase C; schema direction; instrument date; 401 accepted; NaN/INIT guard; deployment bound; cash floor; caps duplicate; five ported checks; fail-open calendar.
- Points: PF-P01 NT-02; P02 TR-01; P03 NT-01; P04 MATCH; P05 LG-01; P06 TR-02; P07 A03 G-06/NT-02; P08 FX-01; P09 LG-03; RC-P01 CH-02/03; P02 CH-01/FX-02; P03 CH-04;
  P04 TR-03; P05 CH-05/06/07; P06 MATCH/K-11/DD-02; P07 CH-07; P08 TR-02; P09 FX-02; PD-P01 TR-01; P02 MATCH/JR-09; P03 A03 H-15; P04 LG-04; P05 NT-01; PI-P01/P02 section 4.
- Intent sources: 2.1 PKG/BAS/CKI IS-001-019; 2.2 ORC/AFX/SNT/RPT 020-049; 2.3 DLV/HOOK/MAIN 050-064; 2.4 Phase A checks 070-109; 2.5 ENG/SIG 110-129; 2.6 PMH/REG/CRON/PFY 130-145;
  2.7 OFF/CRR/SCH/DBR/SYH/LOG 150-165; 2.8 commit messages 170-195; 2.9 SMAP/PTH/CGU 200-209; 2.10 approval folder 210-214; 2.11 audit notes 220-239; 2.12 tests 240-255; 2.13 Rama 260-275.
- Source short form `CM:<hash8>` = message of that commit, lines counted from the title (files in /home/user/a20/audit/cm).
- Notes for AUDIT section 9: FI's "last change" uses author dates; CW-05 handling; RC-U02 (a text names 10-Aug-2026).

## State 24-Dec-2026, 14:21 IST
- Done and saved: intent sources (186 rows, 0 problems; IS-101 still to add), part TR (TR-01 to TR-03, TR-30 to TR-36), part NT (NT-01, NT-02, NT-03 UNKNOWN, NT-30 to NT-35).
- UNKNOWN record on runs/messages is NT-03 (the drafts point to it). UNKNOWN record on values and packages is CH-09: renumber if needed (tr drafts name it).
- Conflicts used in drafts (write ic/ic.txt): IC-01 RPT comment "worst across the phases run so far" against "(this phase's view)" (IS-037, 034, 051);
  IC-02 SKIPPED "not applicable" (IS-010) against "could not look" (IS-070, 078, 248) and "UNKNOWN NEVER READS AS READY" (IS-155);
  IC-03 daily warnings wanted (IS-082, 088, 173, 212, 244) against "nag forever"/"alert fatigue"/"permanent WARN" (IS-221, 225, 182, 228);
  IC-04 where the Config Sanity rows are seen (IS-050, 091, 158, 181, 206, 207, 220) against "sentinel-only" (IS-051, 176, 232).
  Planned: Phase A "while the app is DOWN" (IS-005, 012, 072, 200) vs 08:15 start (IS-185, 229, 233, 115); "MIS should be flat overnight" (IS-095) vs carried positions
  (IS-118, 134, 183); memory checks "live in Phase B" (IS-096, 004) vs "not built" (IS-112); broker calls through the adapter only (IS-006) vs own probe (IS-027, 078);
  whitelist vs "ZERO implementers" (IS-033, 096, 237).
- Second look (NT-02), facts found at the code: AFX L150 has no try; row 13 db_journal_mode raises for a file that is no database (library alone tried on a scratch file);
  row 17 kite_instruments_fresh raises when nse_holidays_<year>.yaml is missing (BRK L96 outside the try; holiday_guard raises FileNotFoundError), so the promised
  fallback to calendar days (BRK L84-86) works only when the module cannot be imported. Record of its own in part CH. A02 L-01 (AUDIT L213-224) has the missing
  2027 file for load_all (ISSUE, (d) fails there: a required file must stop the boot).
- Broker, services etc. facts for CH: see STUDY evidence RC; carried positions: SYC L142, L198, L283; eod_squareoff L23, L34 (DELIVERY left open).
