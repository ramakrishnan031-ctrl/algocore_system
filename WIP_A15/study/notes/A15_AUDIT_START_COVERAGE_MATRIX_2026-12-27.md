# A15 - AUDIT-START COVERAGE MATRIX (planning only)

Date: 27-Dec-2026, 09:56 IST. From: Claude. For: ChatGPT and Rama.
Answers: CHATGPT_A15_RETAINED_SCOPE_STUDY_REVIEW_2026-12-27.txt, section 7, NEXT 1. This is not an AUDIT, not a scope amendment and not a repository document.

## 0. Acknowledgement

- I apply the treatment of that review as written: GUI and Excel generator set aside; five more scripts set aside; excursion run in part; dashboard kept as a declared reader only; no inherited ID, owner, status or treatment changed.
- CL-U011 and SP-U003 are carried as retained UNKNOWN items (units 3 and 5). G2: DP-S118 and DB-S154 are not relied on. G3 and G5 stay stated as limits.
- STUDY, evidence files, D-76, index and registers are unchanged. No AUDIT and no commit to main has started (main = 5b4adb07).
- Effort (Rama, 27-Dec-2026, 09:53 IST): Opus 5.6 xhigh for auditing the legacy code only; high for all other work. No helpers.

L = line of the submitted file; file letters as in STUDY L654-668. `*` = mixed: only the retained part is examined.

## 1. Counts after the new boundary (preliminary; final in the AUDIT's own ledger)

| | Retained | Mixed | Set aside | Total |
|---|---|---|---|---|
| Files | 31 | 1 (`reconstruct_excursions.py`) | 198 | 230 |
| Lines | 7,533 | 538 | 74,796 | 82,867 |
| Points for the AUDIT | 34 | 15 | 95 | 144 |
| UNKNOWN items | 5 | 3 | 5 | 13 |
| Inherited rows (PI 2.1 to 2.3, 3, 4, 5.1) | 229 | 62 | 143 | 437, with 3 that touch no A15 file |

## 2. The matrix: ten units

"Rows to examine" are the inherited rows with the working note A. "Other rows" need no new work but are checked before a finding is opened (PI-P002).

**Unit 1. Log files and their retention**
- Files: `core/logger.py` (472). STUDY: 5; 7.1-7.3. Evidence: CL L19-40, L87-102, L104-116; CH L18.
- Points: CL-P002, P003, P004, P009. UNKNOWN: CL-U001.
- Rows to examine (5): A01 C14, A01 C34, A03 G-25, A17 UN-06, A03 E-05. Other rows: 29.
- Intent: log texts (FI L488).

**Unit 2. Evidence contract and frozen list**
- Files: `core/evidence_contract.py` (700), `core/evidence_artefact_manifest.txt` (110). STUDY: 6.1. Evidence: CL L42-59, L76-79; CH L19, L22.
- Points: CL-P005, P006; FI-P001*. UNKNOWN: CL-U010.
- Rows to examine (1): A06 EV-09. Other rows: 19.
- Intent: program's own text and commit messages only (G3; FI L497-498).

**Unit 3. Effect telemetry; daily statistics**
- Files: `core/effect_telemetry.py` (320), `core/daily_stats.py` (74). STUDY: 6.2, 6.3. Evidence: CL L61-74; CH L20-21.
- Points: CL-P007, P008. UNKNOWN: CL-U011.
- Rows to examine (5): A07 HG-14, A07 RP-07, A08 XW-02, A11 XF-02, A03 E-09. Other rows: 42.
- Intent: telemetry texts (FI L489).

**Unit 4. Watchman, log review, check of the candles**
- Files: `gemini_watchman.py` (388), `trading-watchman.service` (34), `gemini_log_review.py` (341), `gemini_data_integrity_check.py` (393), `agy_runner.py` (245). STUDY: 12; 7.1. Evidence: CL L81-85; SP L45-81, L99-107, L117-120; CH L23, L34-36, L39.
- Points: SP-P001, P002, P004; SP-P003*, P005*, P013*. UNKNOWN: SP-U001*.
- Rows to examine (6): A01 C11*, A03 U-15, A14 TE-05, A16 JR-05*, A16 JR-08*, A14 DV-32. Other rows: 23.
- Intent: model texts (FI L493).

**Unit 5. Health endpoint and probes**
- Files: `healthcheck_server.py` (326), `liveness_probe.py` (313), `monitoring_canary.py` (354), `check_vm_state.py` (202). STUDY: 13; 10. Evidence: SP L124-161; CH L41-44.
- Points: SP-P006, P007, P010, P014, P015, P017; SP-P011*. UNKNOWN: SP-U003.
- Rows to examine (15): A01 W-13, A03 G-10, A05 LF-05, A06 WD-13*, A07 SL-12*, A13 RV-10, A13 RV-11*, A14 DV-02, A14 WT-08, A16 JR-18, A20 CH-06, A02 K-54*, A03 U-01, A03 G-23*, A09 FL-12. Other rows: 42.
- Intent: probe texts (FI L494).

**Unit 6. Metrics and disk**
- Files: `capture_metrics_baseline.py` (359), `disk_monitor.py` (212). STUDY: 8; 13.2. Evidence: SP L165-182; CH L45-46, L156-171.
- Points: SP-P008, P009; PI-P004; DB-P018*. UNKNOWN: -.
- Rows to examine (4): A03 G-20, A03 D-07, A03 D-09, A03 Y-08. Other rows: 9.
- Intent: probe texts (FI L494).

**Unit 7. Excursion run (in part, see Q1)**
- Files: `reconstruct_excursions.py` (538). STUDY: 4.3, 4.4. Evidence: SP L204-213; CH L49, L197.
- Points: SP-P020*. UNKNOWN: -.
- Rows to examine (0): -. Other rows: 8.
- Intent: `docs/audit/silent_failure_gaps_2026-07-25.md`; A11 record for the handoff.

**Unit 8. System Manager**
- Files: `system_manager.py` (1,355). STUDY: 10.1, 10.2, 13.2. Evidence: SP L215-247; CH L50.
- Points: SP-P012*. UNKNOWN: -.
- Rows to examine (9): A02 T-15*, A02 K-20*, A13 BK-03, A13 RV-15*, A16 SD-12*, A03 U-17*, A03 U-18*, A03 U-41, A09 GA-07*. Other rows: 24.
- Intent: System Manager texts (FI L495).

**Unit 9. Control Tower**
- Files: `ops/`, 14 files (1,335). STUDY: 9; 10. Evidence: CT L10-121; CH L52-63, L173-179.
- Points: CT-P002 to P013, P015; CT-P014*. UNKNOWN: CT-U001.
- Rows to examine (10): A02 K-02*, A03 H-17*, A03 H-39, A03 E-48, A03 E-50, A05 DC-02, A16 CW-16*, A17 SE-05, A03 H-10, A03 E-36. Other rows: 36.
- Intent: tower texts (FI L491).

**Unit 10. Across the units**
- Files: no file of its own. STUDY: 7, 14-16. Evidence: SP L36-41; PI files.
- Points: SP-P019; SP-P016*, P018*; PI-P001*, P002*, P005*, P006*. UNKNOWN: SP-U002*, FI-U001*.
- Rows to examine (0): -. Other rows: 4.
- Intent: index, D-76, closed records.

Every unit is also audited beyond its points: each function, input, output and failure path is compared with its intent (Document 04, section 5), with one record for each checked item: MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED.
Unit 3: `daily_stats.py` is audited as an A15 function; its caller is an A18 handoff fact only.

## 3. What moved since the navigation note

- Files set aside: `generate_screened_stocks_csv.py` (357 lines), `trade_journal.py` (180), `gemini_premarket_brief.py` (309), `gemini_trade_coach.py` (307), `gemini_weekly_patterns.py` (209). Evidence: SP L83-97, L109-115, L186-202; CH L37, L38, L40, L47, L48, L198; STUDY L176-179, L182.
- Points: retained to mixed: SP-P005, P013, P016, P020. Mixed to set aside: DP-P027. In SP-P003 only SP-S072 stays; in SP-P011 only the health endpoint.
- UNKNOWN: SP-U001 and SP-U002 are now mixed (they also speak of the five scripts).
- Inherited rows, now set aside: PI part 1 no. 64, 65, 67, 156, 168; part 2 no. 207, A03-19, A03-42; part 3 no. 26.
- Inherited rows, now mixed: part 1 no. 48, 69, 150; part 2 no. 246; part 3 no. 21, 38, 39, 42, 50, 71, 104.
- Of the 79 rows marked A, 37 are retained, 18 mixed and 24 set aside. Set aside, with status unchanged in their own records: A02 K-05, A02 K-17, A02 K-27, A03 H-14, A03 H-15, A03 Q-03, A03 R-04, A03 U-12, A03 U-13, A03 U-14, A04 CG-13, A06 WI-18, A06 XA-01, A07 EG-27, A08 VO-10, A09 RE-16, A09 RE-21, A09 RE-22, A09 RE-31, A13 BK-04, A11 SH-24, A02 V-10, A03 H-13, A03 H-41.

## 4. Boundary questions (my proposed reading; please correct)

- **Q1, excursion run.** Kept: run record, four classes, alert file, heartbeat, lock, dry run (SP-S160, S164, S189, S193) and the failure handling of the broker access (SP-S163). Not clean: which trades it takes (SP-S161), the candles it fetches and stores (S162), whether a day's candles were complete (S204). Proposal: examine these only as the handoff into `trade_excursions`, that is, whether the record shows that something was missing; no judgement of the MFE/MAE values.
- **Q2, signs left by the set-aside jobs.** Their heartbeats and end marks are examined only as the tower and the System Manager read them, not as defects of those five scripts.
- **Q3, common model runner** (`agy_runner.py`). It serves six programs. Proposal: kept, for the three that stay.
- **Q4, the tower's and the System Manager's checks on report files.** The check is audited; the workbook is not (SP-S174, A16 SD-12).

## 5. Order of work and gates

1. Rama's explicit approval of the STUDY gate. Nothing below starts before it.
2. AUDIT preparation: the exact proposal for the wording that no longer fits: D-76 (parts 2, 5 and 6 of D2; the effort in D4; A1), the A15 entry of the Topic Completion Register and, if you see a need, the index. ChatGPT reviews, Rama approves; only then is anything changed.
3. AUDIT fieldwork by units 1 to 10 (all inside the approved scope of D-76; what is left out is recorded in step 2 before the AUDIT is submitted), each saved to the temporary branch; then a separate check of the whole text by me; then ChatGPT's step-7 review.

**One open point on the STUDY commit.** The STUDY is not on main, and its exact diff (73f43739) has no PASS. In the earlier topics the STUDY was committed before the AUDIT; Document 04, section 4 asks only for ChatGPT's step-5 review. Proposal: the STUDY goes to main together with the proposal of step 2, as one reviewed diff, and the fieldwork may start after Rama's approval in step 1. Please say if you want the commit first.

END OF MATRIX
