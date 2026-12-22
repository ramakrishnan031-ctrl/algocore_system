import sys, re
sys.path.insert(0, "/home/user/a12_work/audit/tools")
from r1lib import Part
F = Part("front.md")
F.gsub("**Status:** DRAFT — Claude's A12 AUDIT (Document 04, section 4, step 6; D-61, M3); not yet checked by the independent checker, which runs only on Rama's GO (section 15.2); not reviewed by ChatGPT (step 7); not approved.",
"**Status:** DRAFT — Claude's A12 AUDIT (Document 04, section 4, step 6; D-61, M3), Revision 1; checked independently on 22-Dec-2026, every finding resolved in Revision 1 (section 15.2); not yet reviewed by ChatGPT (step 7); not approved.")
F.gsub("**Revision history:** First version, [DATE]: written by Claude alone",
"**Revision history:** First version, 21-Dec-2026: written by Claude alone")
F.gsub("Results: ISSUE 66, UNKNOWN / NOT ESTABLISHED 5, MATCH 54; KNOWN DEFECT (provisional) given 3 (section 14).",
"Its results: ISSUE 66, UNKNOWN / NOT ESTABLISHED 5, MATCH 54; KNOWN DEFECT (provisional) given 3. Revision 1, 22-Dec-2026: the 149 findings of the independent check and the 12 further points of its verification resolved by Claude, each re-verified at the baseline (section 15.2): 24 ISSUE records and three MATCH rows added, two MATCH rows changed to ISSUE, one MATCH row withdrawn; the labels, sources, inherited items, questions and tables corrected. Results now: ISSUE 92, UNKNOWN / NOT ESTABLISHED 5, MATCH 54; KNOWN DEFECT (provisional) given 4 and contested 9, so 4 to 13 (section 14).")
F.gsub("read on 21-Dec-2026 from the local read-only clone", "read on 21-Dec-2026 and 22-Dec-2026 from the local read-only clone")
F.gsub("D-61 (the A12 opening and its lean sequence M1 to M5) and D-62 (the STUDY's check and the count of 19)", "D-61 (the A12 opening and its lean sequence M1 to M5) and D-62 (the STUDY's check and the count of 19); Rama's instructions of 22-Dec-2026 on the check (section 15.2)")
F.gsub("the A01 to A11 AUDITs and RECONCILED TOPIC RECORDS, the Open Issues Register and the Audit Findings Register (read only; none changed).",
"the A01, A02, A03, A04, A08, A09, A10 and A11 AUDITs, opened at the records cited, and the other prior-topic records through the handoff ledger; the Open Issues Register and the Audit Findings Register (read only; none changed).")
F.gsub("Each has a disposition row (section 2).", "Each has a disposition row (section 2). For the six A11 rows, the A11 item IDs that they name are also answered one by one (section 4.2).")
F.gsub("At the assembly (21-Dec-2026, 23:33 IST), `git rev-parse HEAD` in the legacy clone (read-only since the STUDY) returned that commit and `git status --short` was empty; the project clone stood at `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a`, branch `main`, with no tracked change.",
"At the first assembly (21-Dec-2026, 23:33 IST) and at Revision 1 (22-Dec-2026, 13:10 IST), `git rev-parse HEAD` in the legacy clone (read-only since the STUDY) returned that commit and `git status --short` was empty; the project clone stood at `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a`, branch `main`, with no tracked change.")
F.gsub("no helper drafted any part (direction, section 7, tip 7). The independent checker, one helper, checks the assembled AUDIT and its evidence only after Rama's GO, from a brief and a SHA-256 list (direction, R3; section 15.2). ChatGPT's step-7 review is the gate",
"no helper drafted any part of the first version or of Revision 1 (direction, section 7, tip 7). The independent check ran on Rama's GO, from a brief and a SHA-256 list (direction, R3; section 15.2); the helpers wrote findings only. ChatGPT's step-7 review is the gate")
F.gsub("with the conflicts between sources (IC-01 to IC-13), Rama's recorded intent (its section 4)", "with the conflicts between sources (IC-01 to IC-28), Rama's recorded intent (its section 4)")
F.gsub("- **Counts** are the output of read-only scripts run on the drafts on 21-Dec-2026 (working files, not committed; D-17), labelled by step:", "- **Counts** are the output of read-only scripts run on the drafts, last on 22-Dec-2026 (working files, not committed; D-17), labelled by step:")
F.gsub("(117 IS rows; 4 cited by no record); A4, the record fields (71 ISSUE and UNKNOWN records, each with all eleven fields of section 1.7)", "([ISROWS] IS rows; [ISUNC] cited by no record or MATCH row); A4, the record fields (97 ISSUE and UNKNOWN records, each with all eleven fields of section 1.7)")
F.gsub("Where the sources conflict, the conflict is recorded (IC) and no source is chosen; where the conflict leaves the intent for Rama, the record says OPEN FOR RAMA.",
"Where the sources conflict, the conflict is recorded (IC) and no source is chosen; where the conflict leaves the intent for Rama, the record and the draft question say OPEN FOR RAMA (section 11 says why the other conflicts leave nothing to ask).")
F.gsub("Each ISSUE record states the test: given, with the four conditions; considered and not given, with the condition that fails; or not considered, where no mechanism exists to test (a missing guard is not a failing mechanism) or the sources conflict.",
"Each ISSUE record states the test: given, with the four conditions; contested (next bullet); considered and not given, with the condition that fails; or not considered, where no mechanism exists to test (a missing guard is not a failing mechanism). A conflict between the sources is one ground everywhere: condition (d) fails, so the label is considered and not given.\n- **Two readings, and the label \"KNOWN DEFECT contested\".** The approved rule leaves two points open for some A12 records. Condition (b): where the outcome needs a second event in a short time window (a fill during a cancel, a kill raised during the fire), this AUDIT reads (b) as failing, because the mechanism does not fail each time it runs; if the case is taken as \"the event has fallen in the window\", (b) holds. Condition (c): where the case is named by the code itself but the broker's answer is known from HISTORICAL records only, the A09 reading says \"(c) not established\"; if the code's own naming is enough, (c) holds. A record that meets all four conditions on the other reading is labelled contested: both outcomes are stated, the label is not given, and it is counted in its own column, so that the total is a range (sections 14 and 15.3). The choice of reading is put to ChatGPT's review and to Rama's issue discussion; the A11 AUDIT used the same label for its contested items.")
F.gsub("- **KNOWN DEFECT given: 3 (provisional):** AM-06 (the MIS stop-loss restore calls the adapter with an empty side on every failure path), EQ-02 (EOD's resume clears whatever kill is active at the end of the fire) and EQ-21 (a start after 15:30 with no log row leaves the day's flag unset, so the scheduler runs the full fire). Considered and not given: 43; not considered: 20 (section 14).",
"- **KNOWN DEFECT given: 4 (provisional):** AM-02 (the MIS unit's Telegram CRITICAL calls the notifier with a wrong keyword, so every call raises), AM-06 (the MIS stop-loss restore cannot place the stop on any failure path), EQ-13 (EOD's PASS 1 looks for working entries under a status that they no longer have) and EQ-21 (a start after 15:30 with no log row leaves the day's flag unset, so the scheduler runs the full fire). **Contested: 9:** AM-08, EQ-02, EQ-09 (its promotion part), EQ-19, EQ-28, AR-28, AR-29, AR-44 and AR-46. The total is 4 to 13. Considered and not given: 59; not considered: 20 (section 14). Five inherited items carry a KNOWN DEFECT label of their owner topic and are counted there (section 4.7).")
F.gsub("AM-01 to AM-12 and AM-20 to AM-30; EQ-01 to EQ-22 and EQ-30 to EQ-45; AR-01 to AR-24 and AR-30 to AR-45; EJ-01 to EJ-13 and EJ-30 to EJ-40. The IDs between the two groups are not used.",
"AM-01 to AM-16 and AM-20 to AM-30; EQ-01 to EQ-29 and EQ-30 to EQ-46; AR-01 to AR-29 and AR-30 to AR-52; EJ-01 to EJ-15 and EJ-30 to EJ-41. The IDs between the two groups are not used. Revision 1 kept every ID of the first version: EQ-32 is withdrawn and not used again, AR-42 and AR-44 are ISSUE records under their old numbers, and, no ID below 30 being free in part AR, its records AR-46 to AR-51 are ISSUE records with higher numbers.")
F.gsub("GM `orders/", "GM `orders/") if "GM `" in F.t else F.gsub("OP `orders/order_placer.py`; M22", "OP `orders/order_placer.py`; CGM or GM `orders/cnc_gtt_monitor.py`; M22")

# 2.1
F.gsub("| Records: ISSUE / UNKNOWN / MATCH | 10 / 2 / 11 | 21 / 1 / 16 | 23 / 1 / 16 | 12 / 1 / 11 | — | 66 / 5 / 54 |",
"| Records: ISSUE / UNKNOWN / MATCH | 14 / 2 / 11 | 28 / 1 / 16 | 36 / 1 / 15 | 14 / 1 / 12 | — | 92 / 5 / 54 |")
# 2.5
s = F.t.index("| 1 | Configured against effective timing"); e = F.t.index("### 2.6 The 13 files")
T = [
("1", "Configured against effective timing and cutoff values", "AM-04, AM-09, AM-10, AM-14, EQ-01, EQ-03, EQ-21, EQ-24, AR-42, EJ-05, EJ-06, EJ-10", "AM-20, AM-21, AM-29, EQ-30, EQ-42, AR-33, EJ-30"),
("2", "Quantity, side, product and order-type errors", "AM-01, AM-08, EQ-08, EQ-09, EQ-10, EQ-19, AR-01, AR-11, AR-15, AR-16, AR-17, AR-19, AR-29", "AM-23, AM-24, AM-26, EQ-34, EQ-35, EQ-36, EQ-37, AR-31, AR-37"),
("3", "Local and broker status disagreement; competing sources of truth", "AM-03, AM-05, AM-15, AM-16, EQ-29, AR-01, AR-09, AR-10, AR-13, AR-14, AR-20, AR-25, AR-28, AR-44, AR-46, EJ-02, EJ-03, EJ-04, EJ-05, EJ-06, EJ-14", "AR-36, AR-40, EJ-31, EJ-32, EJ-33"),
("4", "Premature closure or closure without a confirmed fill", "EQ-14, EQ-15, EQ-17, AR-04, AR-09, AR-14, AR-20, AR-22, AR-48", "AR-30, AR-36"),
("5", "Missing, duplicate or inconsistent state transitions", "AM-05, EQ-04, EQ-11, EQ-12, EQ-14, EQ-17, EQ-28, AR-05, AR-06, AR-12, AR-15, AR-28, AR-47, AR-50", "EQ-33, EQ-38, EQ-39, AR-30, AR-45"),
("6", "Partial-fill and residual-position handling", "AM-08, EQ-09, EQ-13, EQ-18, EQ-19, AR-11, AR-12, AR-47", "EQ-45, EJ-40"),
("7", "Repeated execution, idempotency and concurrency", "AM-04, EQ-04, EQ-05, EQ-06, EQ-20, EQ-21, AR-26, EJ-02", "AM-22, EQ-30, EQ-31, AR-32, AR-36"),
("8", "Retries that can duplicate orders or leave positions exposed", "AM-07, AM-15, EQ-04, EQ-11, EQ-18, EQ-19, EQ-26, EQ-27, AR-15, AR-17, AR-25, AR-26, AR-27", "AM-25, AM-28, EQ-44, AR-52"),
("9", "Swallowed exceptions and silent fallbacks", "AM-02, AM-06, AM-16, EQ-10, EQ-25, EQ-28, EQ-29, AR-02, AR-06, AR-09, AR-17, AR-22, AR-49, AR-51, EJ-15", "AM-27, AM-30, EQ-38"),
("10", "Mismatch between the MIS and EOD paths", "AM-03, AM-05, EQ-20, EQ-24, EQ-26, EQ-27, AR-07", "EQ-45"),
("11", "Incorrect closure-source attribution", "AM-05, EQ-17, AR-05, AR-07, AR-08, AR-28, EJ-11, EJ-12", "AR-38, AR-39"),
("12", "Reconciliation that misses or overwrites differences", "AR-01, AR-02, AR-13, AR-21, AR-42, AR-44, AR-46, AR-50, EJ-03, EJ-05, EJ-06, EJ-07, EJ-09, EJ-14", "AR-41, AR-43, EJ-32, EJ-34, EJ-35, EJ-37"),
("13", "Cleanup that removes or resets state prematurely", "EQ-07, AR-20, EJ-04", "EQ-40, EQ-46, EJ-36, EJ-41"),
("14", "Next-session handoff gaps", "EQ-05, EQ-23, AR-44, EJ-08, EJ-10, EJ-11", "EQ-41, EQ-43, AR-34, EJ-38, EJ-40"),
("15", "Missing guards, validation or failure handling", "AM-13, AM-14, EQ-02, EQ-03, EQ-06, EQ-23, EQ-25, EQ-26, AR-15, AR-18, AR-21, AR-23, AR-27, AR-48, AR-51, EJ-01, EJ-12, EJ-15", "AR-35, AR-40, EJ-39"),
("—", "Texts the code does not follow (Document 04, section 5.3: \"documented or stated behaviour that the code does not implement\")", "AM-01, AM-09, AM-11, AM-14, EQ-12, EQ-16, AR-03, AR-08, AR-47, EJ-01, EJ-04, EJ-05, EJ-08, EJ-10, EJ-12", "—"),
]
F.t = F.t[:s] + "\n".join("| " + " | ".join(x) + " |" for x in T) + "\n\n" + F.t[e:]; F.n += 1
# 2.6 : filled by the tool (placeholder)
s = F.t.index("| File | Records |\n|---|---|"); e = F.t.index("### 2.7 Records from the scope")
F.t = F.t[:s] + "[FILECOV]\n\n" + F.t[e:]; F.n += 1
# 2.7
s = F.t.index("Named in no disposition row"); e = F.t.index("### 2.8 The STUDY statements")
F.t = F.t[:s] + "[UNCITED]\n\n" + F.t[e:]; F.n += 1
F.gsub("Every statement of the EM (77), RC (74) and SN (76) files", "Every statement of the EM (77), RC (74) and SN (118) files") if False else None
# 3
F.gsub("lists 117 sources (step A3)", "lists [ISROWS] sources (step A3)")
F.gsub("| Code texts outside A12 at the interface (2.11) | IS-049, IS-180 | 2 |", "| Code texts outside A12 at the interface (2.11) | IS-049, IS-180 | 2 |\n| Rows added in Revision 1, all families (2.12) | IS-181 to IS-247 (IS-239 not used) | 66 |")
F.gsub("- Four rows were searched and are relied on by no record (IS-041, IS-062, IS-100, IS-160); they are kept so that the search is visible.", "- [ISUNCTEXT]")
s = F.t.index("- Thirteen conflicts between sources (IC-01 to IC-13"); e = F.t.index("- Rama's recorded intent (the file's section 4)")
F.t = F.t[:s] + "- Twenty-eight conflicts between sources (IC-01 to IC-28, the file's section 3; IC-14 to IC-28 added in Revision 1) are set side by side and none is chosen; each is recorded in the record named there. Those that leave the intent with Rama are in section 11 (IC-02 and IC-07 in Q-01, IC-03 in Q-02, IC-16 in Q-03, IC-08 and IC-22 in Q-04, IC-11 and IC-21 in Q-05); section 11.3 says why the others leave no question.\n" + F.t[e:]; F.n += 1
F.save()

A = Part("back_a.md")
A.gsub("- No other discrepancy in a project record or in the committed STUDY was found by the four parts. The facts of section 13 are facts that the STUDY does not state, not errors in it.",
"""- **STUDY statements that the check showed to be incomplete or wrong** (the STUDY at `b3bea6fd` is not changed; the correct facts are in the records named and in section 13):
  - SN-S073 ends "No surviving evidence in the baseline shows these figures or whether the script ran". The baseline holds the backfill's run record of 28-Jul-2026 with these figures (`docs/audit/w8_backfill_run_28jul2026.md` L3-8, L30-76; EJ-12).
  - The INTERPRETATIONs of EM-S044, EM-S045 and RC-S045 take a working or part-filled entry to be in PENDING_FILL or PARTIAL. At the baseline its trade is in PENDING (OP L1060-1071, FIX-071; EQ-13, AR-14). For the same reason EBR's count of pending entries in SN-S054 leaves out working entries (EJ-06).
- No other discrepancy in a project record was found. The other facts of section 13 are facts that the STUDY does not state, not errors in it.""")
A.gsub("| A01 | the boot order (the EOD recovery fire before the startup reconcile) and the unguarded `post_wire_init`, as A01 C13 and C15 record them; the restart route's process side | EQ-03; AM-04 |",
"| A01 | the boot order (the EOD recovery fire before the startup reconcile), the unguarded `post_wire_init` and the HALT gate before the recovery, as A01 C7b, C13 and C15 record them | EQ-03; EQ-23 |\n| A01 and A17 | the host time zone behind the clean-up's `localtime` stamp, as recorded (SN-U05) | EJ-04 |")
A.gsub("| A10 (with A01) | the in-flight entry recovery that the committed wiring does not reach | AR-23 |", "| A10 (with A01) | the in-flight entry recovery that the committed wiring does not reach, and the entry left PENDING or UNKNOWN_IN_FLIGHT | AR-23; AR-28 |")
A.gsub("the emergency-exit row that CHECK9's guard does not count; with A10, the fill-map rebuild after a restart (OIR A11-64) | AR-12; AR-17; AR-15; EJ-11 |",
"the emergency-exit row that CHECK9's guard does not count; the exit-fill handler's release after CHECK4 has already released a slice; the finalised GTT exit that CHECK2 meets as a negative CNC row; exit legs placed without an `orders` row; with A10, the fill-map rebuild after a restart (OIR A11-64) | AR-12; AR-17; AR-15; AR-29; AR-47; EJ-11 |")
A.gsub("whether a producer of `OWN_KILL` is intended; the restart clears and the HALT, and the operator documents' conflict on them | EQ-02; AR-08; EJ-10 |",
"whether a producer of `OWN_KILL` is intended; the HARD_KILL flatten that writes no row which EOD, MIS or the reconciler could see; the restart clears and the HALT, and the operator documents' conflict on them; the daily-loss alert \"Closing all positions\" | EQ-02; AR-08; EQ-26, AR-26; EJ-10; section 4.4, row 8 |")
A.gsub("| A14 | none new: the notifier's signature is unchanged; A12 records its own call | AM-02 |",
"| A14 | the alert watcher behind CHECK8's text (A11 LC-08 hands over the same point); the notifier's signature is unchanged and A12 records its own call | AR-21; AM-02 |\n| A15 | the dashboard's reading of `reconciliation_log.success` and of `exit_reason`; `/health` without an MIS entry (with A01) | AR-05, AR-50; AM-13 |")
A.gsub("| A16 | the jobs' declared `critical` flags against the absence of the heartbeat wrapper in EVF and EBR; the RPL and BF entries absent from the registry | EJ-09; EJ-01, EJ-12 |",
"| A16 | the jobs' declared `critical` flags against the absence of the heartbeat wrapper in EVF and EBR; EVF's exit status and SUCCESS heartbeat; the RPL and BF entries absent from the registry | EJ-09; EJ-15; EJ-01, EJ-12 |")
A.gsub("(SN section 12; direction, section 4, item 6)", "(SN section 12; direction, section 7, tip 6)")
A.gsub("one line per finding (section 12 gives the 71 lines). The items below need Rama's intent or decision; they are not asked here.",
"one line per finding (section 12 gives the 97 lines). A record that joins several points numbers them, or names them as parts, so that each can be answered apart on the issue sheet. The items below need Rama's intent or decision; they are not asked here.")
s = A.t.index("- **Q-01** (AM-03"); e = A.t.index("### 11.2 Items carried OPEN")
A.t = A.t[:s] + """- **Q-01** (AM-03, AR-10, and the sweep's side in EQ-18; IC-02, IC-07; OPEN FOR RAMA): Does the broker account the system uses also hold your own (manual) positions? For a position the system did not open, what should happen: at the close, square it off or leave it alone; during the day, only note it, alert you, or stop new trades (the reconciler's choice, AR-10)?
- **Q-02** (AM-10; IC-03; OPEN FOR RAMA): The broker's current page gives 3:25 PM for the MIS auto-square-off. The schedule was set early because the broker had given 15:10 or 15:12 for closing-auction (F&O-listed) stocks; the legacy notes give 15:25 for the others. Is the 15:03 / 15:06 / 15:09 schedule still what you intend, or should the passes be placed relative to the broker's time?
- **Q-03** (EQ-08, AR-16; IC-16; OPEN FOR RAMA): When an exit of the end of the day, or an emergency exit of the reconciler, cannot use a limit price (no price available, or a limit has not filled in time), what should happen: a market order with a protection band, or stop and alert you?
- **Q-04** (AR-17; IC-08, IC-22; OPEN FOR RAMA): When the system finds one of its trades without a stop-loss (after a crash or a partial close), (a) should the new stop use the trade's first stop-loss level or the latest one (after any trailing), and (b) should it put the stop back first and exit only if that fails, or exit at once?
- **Q-05** (AR-13, AR-42; IC-11, IC-21; OPEN FOR RAMA): When the broker shows more shares than the system has recorded, or a capital figure that differs from the system's by more than the allowed amount, should the system stop new trades (soft kill) and alert you, or only alert you?

""" + A.t[e:]; A.n += 1
A.gsub("carried; EQ-17 and EJ-11 record the A12-side facts and resolve nothing.", "carried; EQ-17 and EJ-11 record the A12-side facts and resolve nothing, and AM-05 bears on the same open point for the MIS exits.")
A.gsub("- **The three provisional KNOWN DEFECTs** (AM-06, EQ-02, EQ-21) go to Rama after ChatGPT's step-7 review (section 15.3).",
"- **The four provisional KNOWN DEFECTs** (AM-02, AM-06, EQ-13, EQ-21) and the nine contested records (section 1.6) go to Rama after ChatGPT's step-7 review (section 15.3).")
s = A.t.index("No conflict between project rules was met."); e = A.t.index("## 12. Audit Findings Register proposal")
A.t = A.t[:s] + """No conflict between project rules was met. The twenty-eight conflicts between sources (IC-01 to IC-28) are recorded, not resolved. Nine leave the intent with Rama (IC-02, IC-03, IC-07, IC-08, IC-11, IC-16, IC-21 and IC-22 in Q-01 to Q-05). The others leave no question of their own, for these reasons:

- a later, dated decision of the legacy states what was wanted, and the older text was not updated: IC-01 (the 10-Sep protected MARKET), IC-12 (LD RC5 (f)), IC-15 (Audit 5.2), IC-20 (the 05-Aug record), IC-23 (LD EOD8), IC-25 (EOD6 and the 03-Aug texts);
- the finding is the difference itself, and each record gives both sides for the issue sheet: IC-04, IC-05, IC-06, IC-13, IC-14, IC-17, IC-18, IC-19, IC-24, IC-26;
- the conflict is between a document and the code's fixed behaviour, or between figures of reports, and changes no trading decision: IC-09, IC-10, IC-27, IC-28.

""" + A.t[e:]; A.n += 1
A.gsub("one proposed register line for each ISSUE and UNKNOWN record (66 + 5 = 71)", "one proposed register line for each ISSUE and UNKNOWN record (92 + 5 = 97)")
A.save()
