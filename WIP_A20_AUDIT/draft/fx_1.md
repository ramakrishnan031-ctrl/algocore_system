##### FX-01 — The list of permitted repairs allows the cancelling of an order and the clearing of a kill, which no check carries out, and a critical message promises the first (ISSUE, minor)
- **Area and flow:** the fixed list of repairs; row 42 (`open_orders_at_start`).
- **Issue category:** intended against actual; weakness.
- **Intended behaviour and source:** "ONLY a fixed whitelist of DB/OS-level fix actions may run" (IS-028); the list names `cancel_stale_orphan_order` and `kill_switch_prior_day_clear` (IS-033); "The orphan-order CANCEL fix belongs with the broker group" (IS-096). The project's list of 01-Aug-2026 knows it: "have ZERO implementers", "pre-authorises a kill-switch mutation that nothing performs", "Inert today" (IS-237; IC-08). HISTORICAL.
- **Actual code path:** AFX L34-43, L141-145; STA L14-15, L118-119; BRK L417-428.
- **Actual behaviour and effective value:** FACT: eight actions are permitted, five are named by a check. The cancel of an order goes to the broker and is neither a database nor a system repair, so the list is wider than its own rule. The clearing of a kill would change the program's stored state, which the text of row 40 leaves to the program ("app auto-clears at startup"). FACT: the text of row 42 tells the operator "orphan? (cancel-fix lands with the broker group)"; the broker group has no such repair. The third name without a check, `wal_checkpoint_passive`, is A03 D-15 (kept).
- **Evidence:** PF-S016; RC-S024.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT considered: (a) fails, names without a mechanism. Not given.
- **Severity or impact:** minor: nothing happens by it. A later check that names one of the two would be allowed to act without a change of the list.
- **Owner:** A20; A13 (the clearing of a kill); A04 (the cancel).
- **Cross-reference:** PF-P08; A03 D-15, A13 RV-01 (kept); IC-08.
- **Rama:** not needed.

##### FX-02 — After a repair only the repaired check is asked again; the rows before and after it keep their first answer, so a phase stays critical for a fault that was put right (ISSUE)
- **Area and flow:** `attempt` and the order of the rows; the token rows 15 and 16; the broker rows 20 to 23.
- **Issue category:** flow and state; consistency across components.
- **Intended behaviour and source:** "After a fix, the SAME check is re-run; the CRITICAL only clears if the re-check returns PASS or WARN" (IS-030); "token file exists/fresh (+auto-refresh fix)" names one repair for both token rows (IS-079). No source speaks of the rows that rest on the same thing. HISTORICAL.
- **Actual code path:** ORC L102-134; AFX L147-153; BRK L166-205, L417-428.
- **Actual behaviour and effective value:** FACT: row 15 asks whether the token file is there, row 16 whether it is of today; only row 16 has the repair. By the declared lines the file is removed at 05:00 every day and fetched anew at 08:15; when that fetch fails, the file is missing at 08:30, not old. Row 15 is then FAIL with weight CRITICAL; row 16 may bring the file and is AUTOFIXED; row 15 is not asked again. Phase A is `CRITICAL_FAILURE`, and its message says "token file missing" about a file that is there. Rows 20 to 23 stay without a session in the same way (CH-01).
- **Evidence:** RC-S008, RC-S010, RC-S047; PF-S017; CRON L43; A04 TT-27.
- **Result and classification:** ISSUE. FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, the contract asks for the same check only. Not given.
- **Severity or impact:** not minor: a false critical message on the very morning on which the repair worked, and a status that cannot be told from a morning on which it did not. Phase B asks for the token again and can then be clean.
- **Owner:** A20; A04 (the token's file and its clean-up).
- **Cross-reference:** RC-P02, RC-P09; CH-01; A03 D-03 (rows 11 and 13 in the same way, kept).
- **Rama:** not needed.

##### FX-03 — The report shows that a repair failed, not why, and shows nothing at all when a repair was refused (ISSUE, minor)
- **Area and flow:** from the result of a repair to the report.
- **Issue category:** failure handling (examined: weakness).
- **Intended behaviour and source:** "Every attempt is audited" (IS-031); a repair that is too slow is reported as "FAILED(timeout)" (IS-032). HISTORICAL.
- **Actual code path:** ORC L112-134; AFX L67-86, L137-153; RPT L33-42, L146-150, L228-234, L268-277, L346-350.
- **Actual behaviour and effective value:** FACT: after a failed repair the row keeps its first text, with a mark that a repair was tried and failed; the Telegram text has no such mark, the plain text none for a warning. The reason and the state after the repair are in the audit file alone, which no program reads (A03 G-17); the text of the second look is kept nowhere. FACT: a refusal, in a dry run or for an action that is not on the list, is in no text of the report; for the second the log keeps the bare words "preflight.autofix.refused" (LG-01), for a dry run nothing.
- **Evidence:** PF-S020, PF-S022.
- **Result and classification:** ISSUE (minor). FACT; HISTORICAL. KNOWN DEFECT considered: (d) fails, no source promises the reason in the report. Not given.
- **Severity or impact:** minor: status and alert are the same; the reader does not see whether the time ran out or the program failed.
- **Owner:** A20.
- **Cross-reference:** LG-01; A03 G-17, A04 TT-05 (kept).
- **Rama:** not needed.

##### FX-04 — Whether the repairs could work on the machine, and whether one ever ran (UNKNOWN / NOT ESTABLISHED)
- **Area and flow:** the five kinds of repair under the declared lines and under HOOK.
- **Issue category:** not applicable (runtime evidence).
- **Intended behaviour and source:** "`sudo -n systemctl start <svc>` (idempotent; ubuntu has NOPASSWD sudo on the VM)" (IS-074); the token and instrument repairs start `python` by its name. HISTORICAL.
- **Actual code path:** SVC L44-46; BRK L101-110; AFX L67-86.
- **Actual behaviour and effective value:** UNKNOWN / NOT ESTABLISHED: whether the account could start a service without a password; which program the name `python` finds in the environment of the declared lines, which set no search path (A16 SD-11, A04 TT-05, both kept); whether any audit line of a repair was ever written.
- **Evidence:** PF-U02, PF-S021, PF-S024.
- **Result and classification:** UNKNOWN / NOT ESTABLISHED. It stays so (Document 06, section 4.2).
- **Severity or impact:** if the name is not found, the second chance of the morning for the token does not exist (A16 SD-11).
- **Owner:** A20; A17 (the account's rights); A16 (the lines).
- **Cross-reference:** A16 SD-11, JR-14 (kept); FX-02.
- **Rama:** not needed.
