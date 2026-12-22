# A13 — AUDIT: Kill switch, circuit breakers, failure and recovery

**Status:** {{STATUS}}
**Date:** 2026-12-22
**Revision history:** {{REVHIST}}
**Purpose and scope:** The comparison of what the legacy code does with what was intended, for the whole A13 scope of the Master System Investigation Index (entry A13): the kill switch, what raises and clears it, the circuit breakers, the flatten, and the halt, resume, restart and recovery steps that read or obey a kill. It audits all 41 points and 10 UNKNOWN items of the A13 STUDY and A13's side of the items that A01 to A12 handed over. It records MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED (Document 04, section 5.4). It decides no treatment and no intent.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21; written `970aabf3`), read on 22-Dec-2026 from the local read-only clone with grep, sed and read-only `git` commands; nothing in it was written, run, imported, tested or installed, and no broker, scanner, webhook or other endpoint was contacted; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and not opened (D-07). Project records: algocore_system `main` at `42ea5a156b01ee3ff134f3d846686187193662d3` (written `42ea5a15`).
**Related documents:** Documents 04 (sections 4 to 6), 05, 06 (section 4.2), 07 and 08 (section 6); the Master System Investigation Index, entry A13; the Decision Register, D-07, D-12, D-13, D-17, D-21, D-25 and D-65; ChatGPT's investigation direction for A13 (22-Dec-2026); the A13 STUDY (`A13_STUDY_2026-12-22.md`) and its five evidence files; `evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md`; the A01 AUDIT, section 1.6 (the KNOWN DEFECT rule), the A09 AUDIT, section 1.6, and the A12 AUDIT, section 1.6 (their readings); the A01 to A12 AUDITs at the records cited; the Open Issues Register and the Audit Findings Register (read only; none changed).

Record IDs: KE-nn (the kill switch, section 5), BK-nn (triggers and breakers, section 6), RV-nn (halt, resume, restart and recovery, section 7). Statement IDs KW-, TB-, RR-, IV- and IH-Snnn, the points (-Pnn) and the UNKNOWN items (-Unn) are those of the STUDY's evidence files, unchanged. IS-nnn and IC-nn are rows of the intent-sources file. An ID of another topic carries its topic (A04 MO-07, OIR A11-04).

## 1. Purpose, scope, method and rules

### 1.1 Purpose

This is the AUDIT of topic A13 (Document 04, section 4, step 6). It classifies; it does not decide. No treatment, no repair and no design for the new system is proposed. Section 11 is the proposal for the Audit Findings Register; the register itself is not changed here.

### 1.2 Scope

- The three files of the index entry: `capital/kill_switch.py`, `deploy/resume.sh` and `scripts/clear_kill_switch.py`; the failure callbacks in `main.py`; the restart contract of `deploy/token_watcher.sh`; and, in the files of other topics, the fragments that raise, ask, obey or clear a kill (the inventory, section 2).
- The STUDY's 41 points and 10 UNKNOWN items (section 2.2), and the inherited items of the hand-off ledger (section 4).

### 1.3 Boundaries

- What another topic's code decides about its own subject stays with that topic: the detection behind each trigger (A04, A05, A09, A10, A11, A12), the start and the stop (A01), the store (A03), the messages (A14), the health server and the checks (A15), the reports (A16), the service files (A17).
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
- **KNOWN DEFECT** (the A01 AUDIT's rule, unchanged) needs all four: (a) the code has a mechanism for the case; (b) by the language semantics it fails for certain whenever the case occurs; (c) the case is one that the code or a source says it handles and it can arise under the documented set-up; (d) the outcome contradicts every source found. The A09 readings apply: (b) fails for unwired mechanisms and for outcomes that are not certain; (c) is not established for a case that no source or record shows. A conflict between sources makes (d) fail.
- **Contested:** all four conditions hold on one reading and not on another. Both readings are stated and the label is not given.
- **Result: KNOWN DEFECT given 0; contested 3** (KE-04, KE-09, RV-10). Labels that A01 to A12 gave stay theirs.

### 1.7 Record fields and short names

- Each ISSUE or UNKNOWN record has the eleven fields of Document 04, section 5.4, as the A12 AUDIT used them. MATCH records are table rows with the same content in short form. In each part the ISSUE and UNKNOWN records come first; MATCH rows begin at 30; the numbers between are not used.
- Short names are those of the STUDY's evidence files (KW, TB and RR files, section 0): KS `capital/kill_switch.py`; RSH `deploy/resume.sh`; CKS `scripts/clear_kill_switch.py`; MAIN `main.py`; SU `utils/startup_checks.py`; SS `core/state_store.py`; SCH `core/schema.sql`; CON `core/constants.py`; TA `core/time_authority.py`; FXT `core/effect_telemetry.py`; PH `broker/position_helpers.py`; ZA `broker/zerodha_adapter.py`; OM `broker/order_monitor.py`; TM `broker/token_monitor.py`; OP `orders/order_placer.py`; OMGR `orders/order_manager.py`; ORC `orders/order_reconciler.py`; EOD `orders/eod_squareoff.py`; MIS `orders/mis_autosquareoff.py` (the STUDY's MSQ); TRM `orders/tgt_retry_manager.py`; CGM `orders/cnc_gtt_monitor.py`; WHR `signals/webhook_receiver.py`; SP `signals/signal_processor.py`; RE `capital/risk_engine.py`; FM `capital/fund_manager.py`; DH `capital/drift_handler.py`; SG `capital/strategy_governor.py`; LF `data/live_feed.py`; HS `scripts/healthcheck_server.py`; LP `scripts/liveness_probe.py`; SM `scripts/system_manager.py`; DR `reports/daily_report.py`; PFS `scripts/preflight/checks/state.py`; PFA `scripts/preflight/autofix.py`; TW `deploy/token_watcher.sh`; UNIT `deploy/systemd/trading-system.service`; CFG `config/system_config.yaml`; LD `docs/locked_decisions.yaml`; DS `docs/v2_design_spec.md`; M18, M20, M22 and M33 the module instructions with these numbers. KS1 to KS13 are the rules of module 18.

### 1.8 Security

The project's rule, word for word: "Never write passwords, API secrets, tokens, TOTP secrets or other credential values into any file; name the type and location only." No credential value, account identifier, server address or machine path is written. No credential or security investigation was made (D-07).

## 2. Coverage

### 2.1 By part

{{T_PARTS}}

### 2.2 The 41 points and 10 UNKNOWN items of the STUDY

{{T_POINTS}}

IH-P01 and IH-P02 (the inherited items) are section 4. ISSUE records that no point names: {{NOPOINT}}, which come from inherited items (section 4.1). The other records that a point does not list are MATCH rows for the rest of the scope.

### 2.3 The direction's 30 questions

The STUDY answers them as facts. This table shows where the AUDIT compares the answer with the intent.

{{T_QUESTIONS}}

### 2.4 The kinds of Document 04, section 5.3

{{T_KINDS}}

### 2.5 The statements of the STUDY

{{STMT_COUNT}}

## 3. Sources of the intent (summary)

- The intent-sources file holds {{N_IS}} rows in {{N_FAM}} groups, {{N_IC}} conflicts and Rama's recorded intent. Numbers between the groups are not used.
- **What the sources agree on:** a kill blocks new entries and survives a restart; exits go on under a SOFT_KILL; a HARD_KILL closes the intraday book; delivery is spared (Rama, 30-Jul-2026); one failure of connection does not kill, three do; an operator fixes the cause before a clear.
- **Where they differ, and the code follows one side:** which orders a HARD_KILL blocks (IC-02); how a kill ends (IC-01, IC-04, IC-14, IC-19); the kind of kill for a rejected session (A01 IC-43); a halt or a managed start after an emergency (IC-15); a control for the operator (IC-09); how a HALT is noticed (IC-12).
- **Where no source was found:** what should happen to a second cause (KE-03), to a flatten that a restart cut off (RV-06), to a kill that could not be stored (BK-08), and to an entry that works while a HALT lasts (RV-07).

## 4. Inherited items: A13's side

The hand-off ledger (`evidence/A13_PRIOR_TOPIC_HANDOFFS_2026-12-22.md`) lists every item with its recorded classification and status. This section adds only the A13 record that answers it. No earlier record is changed, re-classified or counted again.

### 4.1 The 14 items that needed a result of their own (disposition A)

{{T_INHA}}

### 4.2 The other items (disposition R): the A13 record in which each is used

{{T_INHR}}

### 4.3 The A12 items named by the direction

| Item | Status, unchanged | A13's side |
|---|---|---|
| EQ-01, EQ-02 | group TG10, Phase 2 input; EQ-02's reading contested (A12-07, OPEN) | KE-02 states what `resume` accepts; nothing about the reading is added |
| AR-13, AR-42; A12-05 | TG10; A12-05 OPEN FOR RAMA | BK-33 states which differences raise a kill; whether they should stop new trades is not asked |
| EJ-08, EJ-10 | TG10 | BK-31, BK-09; RV-01, RV-09 |

### 4.4 Without a result here (disposition C)

A05 XC-06, A06 ET-03 and A06-08; the five entries that mention A13 in other fields and the fifteen on a shared subject (ledger, section 6), of which A11-04 stays OPEN FOR RAMA; the 41 MATCH records of the ledger's section 8.1, which were read beside the A13 result for the same code: none of them is contradicted by a record of this AUDIT.

## 5. Part KE — The kill switch: states, enforcement, the counter, the flatten, the clears

### 5.1 Scope and search

The KW evidence file; `capital/kill_switch.py` whole; the callers at the interface. Families searched: the file's own texts, configuration, module 18 and the modules of its callers, the locked decisions, the design, the decision records of June to August 2026, the operator documents, the crash-test texts, the test names, the texts in the callers.

### 5.2 ISSUE and UNKNOWN records

{{KE_REC}}

### 5.3 MATCH records

{{KE_MATCH}}

### 5.4 Earlier findings that A13 leaves where they are

A04 CS-01 (the unread result of the cancel; A13 is co-owner; its KNOWN DEFECT test was made there), CS-10, PR-10 with A04-33, PR-11 with A04-32, PR-13, RD-01, OA-16; A11-13, A11-14, A11-18, A11-33 (answered OPEN); A12 EQ-01, EQ-02, AR-07, AR-08, AR-26, AR-28, EQ-26.

### 5.5 Hand-offs

A15: the health page and the metrics show the stored row, which can differ from the state in force (KE-48). A14: messages for the clears, if wanted (KE-17). A12: none new.

## 6. Part BK — What raises a kill: triggers, callbacks and circuit breakers

### 6.1 Scope and search

The TB evidence file; the 23 raise calls and the seven callbacks (TB-S001, TB-S010); the breakers and limits beside the kill switch at the interface. Families as in section 5.1, and the texts of the modules that hold a trigger. The raise call of `scripts/reconcile_pnl.py`, which gets no kill switch (TB-S062), is A12 EJ-01.

### 6.2 ISSUE and UNKNOWN records

{{BK_REC}}

### 6.3 MATCH records

{{BK_MATCH}}

### 6.4 Earlier findings that A13 leaves where they are

A01 C3, C23, C30; A02 K-14, K-30; A04 AU-09, AU-10, AU-11, CS-03, MO-07, MO-13, MO-17, MO-19, MO-46, RL-01, RL-02, RL-03; A05 LF-01, LF-02, LF-05, LF-16; A07 RP-01; A09 FL-06, FL-07, FL-10, LR-02, LR-03, LR-11, LR-14, GA-01; A10 AL-02, AL-03, AL-09, AL-15; A11 FP-27, FP-36, RQ-11, RQ-12, SB-16, LC-07; A12 EQ-07, EJ-01, EJ-08.

### 6.5 Hand-offs

A14: the texts and the missing message (BK-02, BK-07). A15: the evening script and the control screen (BK-03, BK-04). A20: the documents (BK-09).

## 7. Part RV — Halt, resume, restart and recovery

### 7.1 Scope and search

The RR evidence file; `resume.sh`, the clear script; the kill steps of the start and the stop; the readers of the stored row. Families as in section 5.1, and the texts of the unit file, the watcher and the liveness check.

### 7.2 ISSUE and UNKNOWN records

{{RV_REC}}

### 7.3 MATCH records

{{RV_MATCH}}

### 7.4 Earlier findings that A13 leaves where they are

A01 C4, C5, C7b, C14, C17, C25, C41, B-05, B-19, B-28; A03 N-08, Q-03, E-47; A04 TT-13, TT-14, TT-17, TT-18, TT-19, TT-42, TT-43; A09 LR-08; A12 EQ-03, EQ-04, EQ-23, EJ-10.

### 7.5 Hand-offs

A15: the liveness check and the readers of the row (RV-10, RV-11); the permitted repair that no code carries out (RV-01). A16: the reports (RV-15). A17: the unit and the deployment script (RV-04, RV-08). A03 and A20: the recovery guide (RV-12).

## 8. Notes on the STUDY

No statement of the STUDY was found to be wrong. Three facts that it does not state are used here and are kept for the RECONCILED TOPIC RECORD: Rama's decision of 20-Jun-2026 names the evening script's kill among those that clear (IS-149; BK-03); the token message goes out before its kill is tried (BK-08); the daily report's own comment expects no other kill event than the clear (IS-239; RV-15).

## 9. Ownership and hand-offs, by topic

| Topic | What its owner may examine | A13 record |
|---|---|---|
| A01 | the ends of a start with a kill and the three ends without a wait, as C4, C14, C17, C41, B-28 record them | RV-04, RV-05 |
| A03 | the restore and the kill row; the event types without a writer (Q-03) | RV-12, KE-17 |
| A04 | the stop of the order monitor beside a HARD_KILL (MO-07); the session (AU-10, AU-11) | BK-01, BK-06 |
| A09, A10 | a commit, a write or a protection that fails while the kill cannot be stored | BK-08 |
| A12 | check 2 as the only cover after a kill; the booking of the flatten's closes (AR-07, AR-08) | KE-07, KE-20 |
| A14 | a message for a HARD_KILL, for a failed kill, for a clear | BK-07, BK-08, KE-17 |
| A15 | the liveness check, the health server, the evening script, the control screen | RV-10, RV-11, BK-03, BK-04 |
| A16 | the daily report's section on the kill switch | RV-15 |
| A17 | the unit's restarts and `resume.sh` as a deployed script | RV-04, RV-08 |
| A20 | the incident guide, the runbooks, the recovery guide | BK-09, RV-09, RV-12 |

## 10. For the discussion with Rama

Every ISSUE goes to Rama in one combined issue sheet after ChatGPT's review of this AUDIT (D-65, M4). This section lists what needs his word; nothing is preselected, and no recollection of events is asked for.

### 10.1 Questions about the intent (3)

- **Q-01 (RV-07; IC-15).** After an emergency kill, when a restart on the same day finds positions still open: was the system meant to stay stopped until you act, or to come up and look after the open positions without new entries? The legacy records left this open on 04-Aug-2026. Answers: stay stopped / come up for the open positions only / something else / OPEN.
- **Q-02 (RV-01, RV-15).** On 20-Jun-2026 you decided that every kill of an earlier day clears at the next start; the record says that a report would analyse the cleared kills, and that report was never built. Was the report a condition of the decision? Answers: a condition / a later addition / something else / OPEN.
- **Q-03 (BK-04, RV-14; IC-09).** An operator's kill was dropped on 25-Jul-2026, while a decision of 02-Jul-2026 and the control screen of 17-Aug-2026 contain an emergency halt. At the end, was such a control still wanted in the old system? Answers: still wanted / dropped / something else / OPEN.

### 10.2 Contested readings (3)

- **KD-1 (KE-04).** The counter whose reset is never called. If the reset is seen as a separate, unwired part: no label. If the counter as wired is the mechanism: KNOWN DEFECT (provisional).
- **KD-2 (KE-09).** Later positions that a running flatten does not see. If two events in one period are seen as chance: no label. If the case is a position that arises while a flatten runs: KNOWN DEFECT (provisional).
- **KD-3 (RV-10).** The liveness check that is silent under any stored kill. By the letter of its table: no label. By its purpose and the operator documents: KNOWN DEFECT (provisional).

### 10.3 Open items that are not asked again

A01-14 (the exact effect of the two kills; KE-01), A04-09 (one policy for a rejected session; BK-01), A04-27, A04-29, A04-30, A05-09, A05-10, A11-04, A11-13, A11-14, A11-18, A11-33, A11-58 (BK-07), A12-03, A12-05, A12-07, A12-10. Their evidence here is in the records named beside them; no status changes.

## 11. Proposal for the Audit Findings Register

One line for each ISSUE and UNKNOWN record. MATCH records have no register entry. The treatment column is filled only after the discussion with Rama.

{{T_AFR}}

## 12. Totals

{{T_TOTALS}}

## 13. Gaps, independent check and points for ChatGPT

### 13.1 Gaps

- Runtime: nothing of the legacy period survives, so no occurrence is established (KE-19, BK-10, RV-16).
- External: how the service manager reports a unit after a reset (RR-S066) and how the broker answers while a session is rejected are known from documentation or legacy notes only.
- The intent of the seven texts of KE-14 and of the older module instructions was compared with the later sources; where a later source replaces an earlier one, the record names both.

### 13.2 The independent check

{{CHECK}}

### 13.3 Points for ChatGPT's review

1. Whether the three contested readings (section 10.2) are stated fairly on both sides.
2. BK-03 and RV-01: the code follows Rama's decision of 20-Jun-2026; they are ISSUEs because other texts differ and because a premise of the decision was not built. Is ISSUE the right result?
3. RV-10, RV-11 and RV-15 concern what the stored kill means to code of A15 and A16. A13 records them with those topics as co-owners. Is that the right side of the boundary?
4. BK-01 and KE-01 touch A04-09 and A01-14, which stay OPEN; both records say that nothing is asked again.
5. Whether any record repeats an earlier finding that section 5.4, 6.4 or 7.4 leaves with its owner.

## 14. Evidence index

- The A13 STUDY and its five evidence files at `42ea5a15`: `A13_KILL_SWITCH_STATE_ENFORCEMENT_AND_FLATTEN_2026-12-22.md` (KW), `A13_TRIGGERS_CALLBACKS_AND_CIRCUIT_BREAKERS_2026-12-22.md` (TB), `A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md` (RR), `A13_SOURCE_FILE_INVENTORY_2026-12-22.md` (IV), `A13_PRIOR_TOPIC_HANDOFFS_2026-12-22.md` (IH).
- Made with this AUDIT: `evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md`.
- Baselines: trading-system-prod-snapshot at `970aabf3`; algocore_system at `42ea5a15`.
- Working material (drafts, scripts, the helpers' findings) is not committed to `main` (D-17).
