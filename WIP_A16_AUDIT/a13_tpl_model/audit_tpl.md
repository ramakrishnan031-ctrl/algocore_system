# A13 — AUDIT: Kill switch, circuit breakers, failure and recovery

**Status:** {{STATUS}}
**Date:** 2026-12-22
**Revision history:** {{REVHIST}}
**Purpose and scope:** The comparison of what the legacy code does with what was intended, for the whole A13 scope of the Master System Investigation Index (entry A13): the kill switch, what raises and clears it, the circuit breakers, the flatten, and the halt, resume, restart and recovery steps that read or obey a kill. It audits all 41 points and 10 UNKNOWN items of the A13 STUDY and A13's side of the items that A01 to A12 handed over. It records MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED (Document 04, section 5.4). It decides no treatment and no intent.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 22 and 23-Dec-2026 from the local read-only clone with grep, sed and read-only `git` commands; nothing in it was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted; Claude excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` from every search and opened none of them (D-07; for the helpers see section 13.2). Project records: algocore_system `main` at `42ea5a156b01ee3ff134f3d846686187193662d3` (written `42ea5a15`).
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A13; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25 and D-65; ChatGPT's investigation direction for A13 (22-Dec-2026); the A13 STUDY (`A13_STUDY_2026-12-22.md`) and its five evidence files; `evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), the A09 AUDIT, section 1.6, and the A12 AUDIT, section 1.6 (their readings); the A01 to A12 AUDITs at the records cited; the Open Issues Register and the Audit Findings Register (read only; none changed).

Record IDs: KE-nn (the kill switch, section 5), BK-nn (triggers and breakers, section 6), RV-nn (halt, resume, restart and recovery, section 7). Statement IDs KW-, TB-, RR-, IV- and IH-Snnn, the points (-Pnn) and the UNKNOWN items (-Unn) are those of the STUDY's evidence files, unchanged. IS-nnn and IC-nn are rows of the intent-sources file. An ID of another topic carries its topic (A04 MO-07, OIR A11-04).

## 1. Purpose, scope, method and rules

### 1.1 Purpose

This is the AUDIT of topic A13 (Document 04, section 4, step 6). It classifies; it does not decide. No treatment, no repair and no design for the new system is proposed. Section 11 is the proposal for the Audit Findings Register; the register itself is not changed here.

### 1.2 Scope

- The three files of the index entry: `capital/kill_switch.py`, `deploy/resume.sh` and `scripts/clear_kill_switch.py`; the failure callbacks in `main.py`; the restart contract of `deploy/token_watcher.sh`; and, in the files of other topics, the fragments that raise, ask, obey or clear a kill (the inventory, section 2).
- The STUDY's 41 points and 10 UNKNOWN items (section 2.2), and the inherited items of the hand-off ledger (section 4).

### 1.3 Boundaries

- What another topic's code decides about its own subject stays with that topic: the detection behind each trigger (A01 for the clock, A04, A05, A09 to A12, A15 for the evening script), the start and the stop (A01), the store (A03), the messages (A14), the reports, the dashboard, the health server and the monitoring scripts (A15), the schedules (A16), the service files (A17), the pre-flight checks (A20). The legacy project's own documents belong to no topic (rule 11 of the Master System Investigation Index); synthesis item S3 collects them.
- **Findings of A01 to A12 keep their IDs, classifications, owners and statuses and are not raised again.** Where one of them touches A13, the A13 record names it and states A13's side only.
- The group TG10 of A12 (EQ-01, EQ-02, AR-13, AR-42, EJ-08, EJ-10) is a Phase 2 input. A12-05, A12-07 and A11-04 stay OPEN: they are not asked again, not inferred and not settled here (D-65).
- Paper mode is not audited (project rule 9). Tests are read by name as stated expectations and were not run.
- Credentials are outside this topic (D-07; section 1.8).

### 1.4 Baseline and runtime limit

All lines are at `970aabf3`. Which commit production ran is UNKNOWN / NOT ESTABLISHED. No database, log or broker record of the legacy period is in the baseline, so every occurrence is UNKNOWN / NOT ESTABLISHED, every committed configuration value is a FACT about the file only, and the deployed value is UNKNOWN / NOT ESTABLISHED.

### 1.5 Method

- The seven steps of Document 08, section 6: from the STUDY's statements to the sources of the intent in every family of Document 04, section 5.1; every route of a flow; defaults, limits and constants; every kind of Document 04, section 5.3; then a result with every field of section 5.4.
- Claude did the fieldwork and wrote this file and the intent-sources file. No helper drafted any part. Every record was saved to the temporary branch `wip/a13-audit` when it was written; that branch is never merged (D-17).
- The code lines on which a record rests were read at the baseline, for the STUDY or for this AUDIT, and the check of section 13.2 opened them again. Read-only scripts checked the {{N_IS}} rows of the intent-sources file against the lines they name and every quotation in the records against the text of the source files, and made the counts, the "Cited by" column and the tables of sections 2, 4, 11 and 12.
- Independent check: section 13.2.

### 1.6 Results, labels and the KNOWN DEFECT rule

- **MATCH:** the code does what the sources intend. **ISSUE:** a difference from the intent; a conflict between sources that the code resolves one way; or, without an established intent, a weakness of a kind of Document 04, section 5.3, that the code itself shows. **UNKNOWN / NOT ESTABLISHED:** the answer needs runtime evidence that does not survive. A missing source alone makes no ISSUE. A record with a MATCH part and an ISSUE part counts as ISSUE.
- Every legacy source of an intent is HISTORICAL. Where sources conflict, the conflict has a number (IC) and no source is chosen.
- **"Minor":** the case changes no order, exit, close, stored status, capital figure or alert. **"Latent":** the case needs an input, a configuration or a wiring other than the committed one, or a server answer whose form is not established. Each word is used only with its basis.
- **KNOWN DEFECT** (the A01 AUDIT's rule, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language semantics it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles and it can arise under the documented set-up; (d) the outcome contradicts every source found. The A09 readings apply, as the A12 AUDIT used them: (b) fails for unwired mechanisms, for mechanisms that work as their sources intend and for outcomes that are not certain; (c) fails for a case outside the documented set-up or one that neither the code nor a source says it handles; (c) is not established for a server answer or a price whose form is not established, and for a failure of the database or of a call that is not shown to arise under the documented set-up. A conflict between sources makes (d) fail.
- **Contested:** all four conditions hold on one reading and not on another. Both readings are stated and the label is not given.
- **Result: KNOWN DEFECT given 0; contested 3** (KE-04, KE-09, RV-10). Labels that A01 to A12 gave stay theirs.

### 1.7 Record fields and short names

- Each ISSUE or UNKNOWN record has the eleven fields of Document 04, section 5.4, as the A12 AUDIT used them. MATCH records are table rows with the same content in short form. In each part the ISSUE and UNKNOWN records come first; MATCH rows begin at 30; the numbers between are not used. KE-47 of the first version is withdrawn (its subject is KE-23) and is not used again.
- Short names are those of the STUDY's evidence files (KW, TB and RR files, section 0): KS `capital/kill_switch.py`; RSH `deploy/resume.sh`; CKS `scripts/clear_kill_switch.py`; MAIN `main.py`; SU `utils/startup_checks.py`; SS `core/state_store.py`; SCH `core/schema.sql`; CON `core/constants.py`; TA `core/time_authority.py`; FXT `core/effect_telemetry.py`; PH `broker/position_helpers.py`; ZA `broker/zerodha_adapter.py`; OM `broker/order_monitor.py`; TM `broker/token_monitor.py`; OP `orders/order_placer.py`; OMGR `orders/order_manager.py`; ORC `orders/order_reconciler.py`; EOD `orders/eod_squareoff.py`; MIS `orders/mis_autosquareoff.py` (the STUDY's MSQ); TRM `orders/tgt_retry_manager.py`; CGM `orders/cnc_gtt_monitor.py`; WHR `signals/webhook_receiver.py`; SP `signals/signal_processor.py`; RE `capital/risk_engine.py`; FM `capital/fund_manager.py`; DH `capital/drift_handler.py`; SG `capital/strategy_governor.py`; LF `data/live_feed.py`; HS `scripts/healthcheck_server.py`; LP `scripts/liveness_probe.py`; SM `scripts/system_manager.py`; DR `reports/daily_report.py`; PFS `scripts/preflight/checks/state.py`; PFA `scripts/preflight/autofix.py`; TW `deploy/token_watcher.sh`; UNIT `deploy/systemd/trading-system.service`; CFG `config/system_config.yaml`; LD `docs/locked_decisions.yaml`; DS `docs/v2_design_spec.md`; M18, M20, M22 and M33 the module instructions with these numbers. KS1 to KS13 are the rules of module 18.

### 1.8 Security

The project's rule, word for word: "Never write passwords, API secrets, tokens, TOTP secrets or other credential values into any file; name the type and location only." No credential value, account identifier, server address or machine path is written. No credential or security investigation was made (D-07).

## 2. Coverage

### 2.1 By part

{{T_PARTS}}

### 2.2 The 41 points and 10 UNKNOWN items of the STUDY

{{T_POINTS}}

IH-P01 and IH-P02 (the inherited items) are section 4. ISSUE records that no point names: {{NOPOINT}}. KE-15 and KE-20 come from inherited items (section 4.1); KE-21, KE-22, KE-23 and BK-11 come from the independent check, BK-12 from the comparison that followed it (section 13.2). The other records that a point does not list are MATCH rows for the rest of the scope.

### 2.3 The direction's 30 questions

The STUDY answers them as facts. This table shows where the AUDIT compares the answer with the intent.

{{T_QUESTIONS}}

### 2.4 The kinds of Document 04, section 5.3

{{T_KINDS}}

### 2.5 The statements of the STUDY

{{STMT_COUNT}}

## 3. Sources of the intent (summary)

- The intent-sources file holds {{N_IS}} rows in {{N_FAM}} groups, {{N_IC}} conflicts and Rama's recorded intent. Numbers between the groups are not used.
- **What the sources agree on:** a kill blocks new entries; an emergency kill survives a restart of the same day; exits go on under a SOFT_KILL; one failed entry call or one failed poll of an order or a session does not kill, three do (a protection that cannot be placed after a fill and the token check's first refusal raise a kill at once); before a clear by hand an operator fixes the cause.
- **Where they differ, and the code follows one side:** which orders a HARD_KILL blocks (IC-02); what it does with open positions (IC-20) and whether it also closes delivery (IC-10; the code follows Rama's decision of 30-Jul-2026); how a kill ends (IC-01, IC-04, IC-14, IC-19); the kind of kill for a rejected session (A01 IC-43); a halt or a managed start after an emergency (IC-15); a control for the operator (IC-09); how a HALT is noticed (IC-12).
- **Where no source was found:** what should happen to a second cause (KE-03), to a flatten that a restart cut off (RV-06), to a kill that could not be stored (BK-08), and to an entry that works while a HALT lasts (RV-07).

## 4. Inherited items: A13's side

The hand-off ledger (`evidence/A13_PRIOR_TOPIC_HANDOFFS_2026-12-22.md`) lists every item with its recorded classification and status. This section adds only the A13 record that answers it. No earlier record is changed, re-classified or counted again.

### 4.1 The 14 items that needed a result of their own (disposition A)

{{T_INHA}}

### 4.2 The other items (disposition R): the A13 record that concerns the same code

An item that the record itself does not name is context there and adds no result.

{{T_INHR}}

### 4.3 The A12 items named by the direction

| Item | Status, unchanged | A13's side |
|---|---|---|
| EQ-01, EQ-02 | group TG10, Phase 2 input; EQ-02's reading contested (A12-07, OPEN) | KE-02 states what `resume` accepts; nothing about the reading is added |
| AR-13, AR-42; A12-05 | TG10; A12-05 OPEN FOR RAMA | BK-33 states which differences raise a kill; whether they should stop new trades is not asked |
| EJ-08, EJ-10 | TG10 | BK-31, BK-09; RV-01, RV-09 |

### 4.4 Without a result here (disposition C)

A05 XC-06, A06 ET-03 and A06-08; the five entries that mention A13 in other fields and the fifteen on a shared subject (ledger, section 6), of which A11-04 stays OPEN FOR RAMA; the 41 MATCH records of the ledger's section 8.1, which were read beside the A13 result for the same code. None is contradicted. Two judge the call and not its effect, which is an ISSUE here: A03 U-41 (the evening script's write of the kill; BK-03) and A04 CS-22 (the flatten's call sites; KE-08, KE-10). Both keep their MATCH.

## 5. Part KE — The kill switch: states, enforcement, the counter, the flatten, the clears

### 5.1 Scope and search

The KW evidence file; `capital/kill_switch.py` whole; the callers at the interface. Families searched: the file's own texts, configuration, module 18 and the modules of its callers, the locked decisions, the design, the decision records of June to August 2026, the operator documents, the crash-test texts, the test names, the texts in the callers.

### 5.2 ISSUE and UNKNOWN records

{{KE_REC}}

### 5.3 MATCH records

{{KE_MATCH}}

### 5.4 Earlier findings that A13 leaves where they are

Every finding and open item of A01 to A12 that a record or row of this part names, listed by a script; each keeps its ID, result, owner and status: {{KE_EARLIER}}. A13 is co-owner of A04 CS-01 (the unread result of the cancel); its KNOWN DEFECT test was made there.

### 5.5 Hand-offs

A01: the start's check for a kill switch (KE-23). A03: the unreadable row (KE-06), the event types without a writer (KE-17). A10, A12: the recovery of an entry in flight, if it is ever wired (KE-22). A11: the trigger of a spared delivery position (KE-21), the legs that the flatten's cancel does not reach (KE-11). A12: check 2 as the only cover after a kill (KE-07), the booking of the flatten's closes (KE-20). A14: messages for the clears and for a spared delivery position without a trigger, if wanted (KE-17, KE-21). A15: the health page and the metrics show the stored row, which can differ from the state in force (KE-48); an evaluation of the clears, if one is wanted (KE-17).

## 6. Part BK — What raises a kill: triggers, callbacks and circuit breakers

### 6.1 Scope and search

The TB evidence file; the 23 raise calls and the seven callbacks (TB-S001, TB-S010); the breakers and limits beside the kill switch at the interface. Families as in section 5.1, and the texts of the modules that hold a trigger. The raise call of `scripts/reconcile_pnl.py`, which gets no kill switch (TB-S062), is A12 EJ-01. The SOFT_KILL that the end-of-day square-off raises when no kill is active (EOD L380-392; TB-S060) is A12 EQ-31 (MATCH), kept.

### 6.2 ISSUE and UNKNOWN records

{{BK_REC}}

### 6.3 MATCH records

{{BK_MATCH}}

### 6.4 Earlier findings that A13 leaves where they are

As in section 5.4, for this part: {{BK_EARLIER}}; and A12 EJ-01, EQ-31 (section 6.1).

### 6.5 Hand-offs

A04: the stop of the order monitor beside a HARD_KILL and the session (BK-01, BK-06). A05: the feed whose loss stops the entries (BK-11). A09: the callback that is not given (BK-07); the figure and the limit of the daily loss for two books (BK-12). A09, A10: a commit, a write or a protection that fails while the kill cannot be stored (BK-08). A14: the texts and the missing message (BK-02, BK-07, BK-08). A15: the evening script, the control screen, the later readers of the log (BK-03, BK-04, BK-07). A16: when the evening script runs (BK-03).

## 7. Part RV — Halt, resume, restart and recovery

### 7.1 Scope and search

The RR evidence file; `resume.sh`, the clear script; the kill steps of the start and the stop; the readers of the stored row. Families as in section 5.1, and the texts of the unit file, the watcher and the liveness check.

### 7.2 ISSUE and UNKNOWN records

{{RV_REC}}

### 7.3 MATCH records

{{RV_MATCH}}

### 7.4 Earlier findings that A13 leaves where they are

As in section 5.4, for this part: {{RV_EARLIER}}.

### 7.5 Hand-offs

A01: the ends of a start and of a stop (RV-04, RV-05), the other effects of `--resume` (RV-03), the plain stop (RV-14). A03: the restore (RV-12). A14: the messages for a HALT (RV-10). A15: the liveness check, the health server and the metrics (RV-10, RV-11), the reports and the dashboard (RV-15). A17: the unit (RV-04) and what was installed (RV-16). A20: the morning check and its permitted repair without code (RV-01, RV-11).

## 8. Notes on the STUDY

The STUDY is not changed here. For the RECONCILED TOPIC RECORD:

- **Two statements are wrong in one part.** KW-S028 says that the live start refuses a risk engine built without a kill switch. The check tests the object in `main.py`, not the engine (KE-23). RR-S102 says that the stored field "classification" is used by nothing. The dashboard's audit screen shows it, with the former state and reason; no code evaluates it (KE-17, RV-15).
- **Two statements are incomplete.** RR-S087 (STUDY, section 6.1) names one of the possible leftovers of a process that ends inside the daily-loss sequence; RV-13 names those that were found. IV-S036 (the legacy claims of what happened) lacks the hard kill at the start of 10-Aug-2026, the kill of 09-Sep-2026 with its clear on the next day, and the two kills of the order monitor's breaker of 16 and 18-Jun-2026 (KE-19, BK-10, RV-01).
- **Two statements need their condition:** RR-S050 and RR-S054 (STUDY, section 5.4: "a refused or failed clear leaves the service stopped") describe what the script does; whether the watcher starts the service afterwards is UNKNOWN (RR-S066, RV-08 (e)).
- **Facts that the STUDY does not state are used here,** among them: Rama's decision of 20-Jun-2026 names the evening script's kill among those that clear (IS-149; BK-03); the token message goes out before its kill is tried (BK-08); the daily report's own comment wants the clears shown in its kill section (IS-239; RV-15); the close in the reconciler's recovery reads a product that `trades` does not hold (KE-22); the breaker of the daily loss adds up both books (BK-12).

No other statement was found to be wrong.

## 9. Ownership and hand-offs, by topic

| Topic | What its owner may examine | A13 record |
|---|---|---|
| A01 | the clear by date (IC-27); `--resume` and its other effects (C5, B-05); the ends of a start with a kill and the ends without a wait (C4, C14, C17, C41, B-28); the plain stop; the start's check for a kill switch | RV-01, RV-03, RV-04, RV-05, RV-14, KE-23 |
| A03 | the restore and the kill row; the unreadable row; the event types without a writer (Q-03) | RV-12, KE-06, KE-17 |
| A04 | the stop of the order monitor beside a HARD_KILL (MO-07); the session (AU-10, AU-11); the watcher's message and its start of an inactive unit (TT-14, TT-19, TT-26) | BK-01, BK-06, RV-09, RV-14 |
| A05 | the kill for a feed to which nothing is subscribed at a start (LF-05, LF-17) | BK-11 |
| A09, A10 | a commit, a write or a protection that fails while the kill cannot be stored; the callback that the fund manager is not given, the figure and the limit of the daily loss for two books, the reset of the day's sum (A09 FL-10); the recovery of an entry in flight (A10) | BK-08, BK-07, BK-12, KE-22, RV-13 |
| A11 | the trigger of a spared delivery position; the legs that the flatten's cancel does not reach | KE-21, KE-11 |
| A12 | check 2 as the only cover after a kill; the booking of the flatten's closes (AR-07, AR-08); the recovery of an entry in flight (AR-23); the runs of the end of day (EQ-03, EQ-07, EQ-23) | KE-07, KE-20, KE-22, RV-04, RV-07, RV-13 |
| A14 | a message for a HARD_KILL, for a failed kill, for a clear, for a spared position; the message texts; the messages for a HALT | BK-02, BK-07, BK-08, KE-17, KE-21, RV-10 |
| A15 | the liveness check, the health server, the daily report, the dashboard, the evening script, the control screen, the later readers of the log | KE-17, KE-48, BK-03, BK-04, BK-07, RV-10, RV-11, RV-15 |
| A16 | when the evening script runs | BK-03 |
| A17 | the unit's restarts; what was installed | RV-04, RV-16 |
| A20 | the morning check and the permitted repair that no code carries out | RV-01, RV-11 |

The operator documents (BK-09, RV-09, RV-12, RV-14) belong to no topic (index rule 11); synthesis item S3 collects them.

## 10. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (D-65, M4). This section lists what needs Rama's word; nothing is preselected, and no recollection of events is asked for.

### 10.1 Questions about the intent (3)

- **Q-01 (RV-07; IC-15).** After an emergency kill, when a restart on the same day finds positions still open: was the system meant to stay stopped until you act, or to come up and look after the open positions without new entries? The legacy records registered this on 28-Jul-2026 and left it open for a time after 04-Aug-2026. Answers: stay stopped / come up for the open positions only / something else / OPEN.
- **Q-02 (RV-01, RV-15).** On 20-Jun-2026 you decided that every kill of an earlier day clears at the next start; the record says that a report would analyse the cleared kills, and that report was never built. Was the report a condition of the decision? Answers: a condition / a later addition / something else / OPEN.
- **Q-03 (BK-04, RV-14; IC-09).** On 16 and 21-Jul-2026 you had asked for a soft kill during a running session. By 25-Jul-2026 you had chosen an operator's kill inside the running process, and on that day you dropped it, because it would have needed a signed request, while a decision of 02-Jul-2026 and the control screen of 17-Aug-2026 contain an emergency halt. At the end, was such a control still wanted in the old system? Answers: still wanted / dropped / something else / OPEN.

### 10.2 Contested readings (3)

- **KD-1 (KE-04).** The counter whose reset is never called. If the reset is seen as a separate, unwired part: no label. If the counter as wired is the mechanism: KNOWN DEFECT (provisional).
- **KD-2 (KE-09).** Later positions that a running flatten does not see. If the later position is taken as a second event in the flatten's time (the A12 reading, made for short times; this one can last two hours): no label. If the case is a position that arises while a flatten runs, as the three texts name it: KNOWN DEFECT (provisional).
- **KD-3 (RV-10).** The liveness check that is silent under any stored kill. By its table, its comment and its design note: no label. By its purpose, its words "operator ... parked it" and the operator documents: KNOWN DEFECT (provisional).

### 10.3 Open items that are not asked again

A01-05 (RV-03), A01-11 (RV-05), A01-12 (BK-33), A01-13 (BK-02), A01-14 (the exact effect of the two kills; KE-01, RV-14), A01-19 (RV-04, RV-35), A03-32 (RV-02, RV-41), A03-34 (KE-44), A04-04 (KE-46), A04-09 (one policy for a rejected session; BK-01), A04-15 (RV-39), A04-17 (KE-16), A04-18 (KE-10), A04-20 (KE-13), A04-23 (BK-31), A04-25 (BK-38), A04-27 (BK-09, BK-43), A04-29 (KE-04, KE-35), A04-30 (RV-05), A04-32 (KE-08, KE-13), A04-33 (KE-39), A05-09, A05-10 and A05-15 (BK-39), A06-16 (KE-30), A09-12 (RV-41), A09-57 (BK-33, RV-04), A09-60 (BK-33, BK-34), A10-40 (BK-36), A11-04 (RV-05, BK-36), A11-09 (BK-36), A11-13, A11-18 and A11-33 (KE-01), A11-14 (KE-01, KE-33), A11-58 (BK-07), A11-68 (KE-20), A12-03 (KE-16), A12-05 (BK-33), A12-07 (KE-02), A12-10 (KE-07, BK-06). What this AUDIT found on the subject of each entry stands in the record beside it; no status changes.

## 11. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no register entry. The register's fields on the treatment are not shown here; they are filled only after the discussion with Rama.

{{T_AFR}}

## 12. Totals

{{T_TOTALS}}

## 13. Gaps, independent check and points for ChatGPT

### 13.1 Gaps

- Runtime: nothing of the legacy period survives, so no occurrence is established (KE-19, BK-10, RV-16).
- External: how the service manager reports a unit after a reset is UNKNOWN / NOT ESTABLISHED (RR-S066; RV-08 (e), RV-16). How the broker answers while a session is rejected is known from documentation or legacy notes only (BK-01).
- The intent of the ten texts of KE-14 and of the older module instructions was compared with the later sources; where a later source replaces an earlier one, the record names both.

### 13.2 The independent check

- **The check.** Two independent read-only helpers checked the first version (D-65), split by part: helper A the parts KE and BK, helper B the part RV, the intent-sources file and the other sections. They checked and did not draft. They reported 63 and 77 findings, together 140: 108 required corrections and 32 on wording.
- **What was done.** Claude read the evidence of every finding again at the baseline or in the record before it was applied; where a source line showed something else than the proposed text, the source was followed. The corrections add four ISSUE records (KE-21, KE-22, KE-23, BK-11), withdraw one MATCH row (KE-47, whose subject is KE-23), and correct conditions, line numbers, labels, owners, cross-references and lists.
- **The comparison.** Two helpers then compared the whole content of each of the 140 findings with the corrected text: 134 stood there in full, 5 in part, 1 was missing. They made 44 further remarks, 19 of them required corrections; eight of the 44 correct a point that a finding of the first check had itself given wrongly. Claude checked each at its source and completed the text.
- **One record came out of a remark.** A helper noted that BK-32 left out a requirement of Rama of 06-Aug-2026. Claude followed it, found more legacy text on the same subject and made it the ISSUE BK-12 with the conflict IC-21. BK-12 and the corrections made after the comparison were read by Claude and by the scripts, not by a helper.
- **Results before and after:** first version ISSUE 43, UNKNOWN / NOT ESTABLISHED 3, MATCH 53 (99 records); now ISSUE 48, UNKNOWN / NOT ESTABLISHED 3, MATCH 52 (103 records). KNOWN DEFECT given 0 and contested 3 in both.
- **Disclosures.** Three searches of helper A in the check ran without the exclusion of `*.local.yaml`, and one search of helper A in the comparison ran over all tracked files without the exclusion list; no file of an excluded kind was printed or opened. The name of the folder of the early drafts was seen in listings, and one search that prints file names only passed over it; nothing in it was opened or used.

### 13.3 Points for ChatGPT's review

1. Whether the three contested readings (section 10.2) are stated fairly on both sides.
2. BK-03 and RV-01: the code follows Rama's decision of 20-Jun-2026; they are ISSUEs because other texts differ and because a premise of the decision was not built. Is ISSUE the right result?
3. RV-01, RV-10, RV-11 and RV-15 concern what the stored kill means to code of A15 and A20. A13 records them with those topics as co-owners. Is that the right side of the boundary?
4. BK-01 and KE-01 touch A04-09 and A01-14, which stay OPEN; both records say that nothing is asked again.
5. Whether any record repeats an earlier finding that section 5.4, 6.4 or 7.4 leaves with its owner.
6. BK-12 (the daily-loss kill for both books) was written after the helpers' work. A09 FL-10 names the same effect as context, without a result. Is A13 the right place, and is ISSUE the right result beside the rule of 22-Aug-2026?

## 14. Evidence index

- The A13 STUDY and its five evidence files at `42ea5a15`: `A13_KILL_SWITCH_STATE_ENFORCEMENT_AND_FLATTEN_2026-12-22.md` (KW), `A13_TRIGGERS_CALLBACKS_AND_CIRCUIT_BREAKERS_2026-12-22.md` (TB), `A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md` (RR), `A13_SOURCE_FILE_INVENTORY_2026-12-22.md` (IV), `A13_PRIOR_TOPIC_HANDOFFS_2026-12-22.md` (IH).
- Made with this AUDIT: `evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `42ea5a15`.
- Working material (drafts, scripts, the helpers' findings) is not committed to `main` (D-17).
