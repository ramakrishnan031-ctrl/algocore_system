---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison.** The AUDIT compared what the STUDY established with the intended behaviour in the legacy sources (docstrings and comments, configuration, module instructions, locked decisions, decision records, investigation notes, operator documents, crash-test documents). Every legacy source is HISTORICAL; where sources conflict, none is chosen (AUDIT 1.5, 1.6, 3).
- **Results.** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED, as in the A01 to A12 AUDITs. An item with a MATCH part and an ISSUE part counts as ISSUE. "Minor": the case changes no order, exit, close, stored status, capital figure or alert. "Latent": it needs an input, a configuration or a wiring other than the committed one, or a server answer whose form is not established (AUDIT 1.6).
- **Check.** Two independent helpers checked the first version (140 findings) and then compared each finding with the corrected text (44 further remarks); Claude read the source of each before it was applied. One record, BK-12, came out of a remark and was read by Claude and by the scripts, not by a helper (AUDIT 13.2). AUDIT 13.2 also discloses how some of the helpers' searches ran without the full list of exclusions; it says that no file of an excluded kind was printed or opened, and nothing is concluded here about such files. ChatGPT's step-7 review passed Revision 1 on 23-Dec-2026.

### 9.2 Totals

From AUDIT 12, counted again by program for this record (step 9, check C1).

@@T_TOTALS@@

The four KNOWN DEFECT columns cover the ISSUE records (0 + 3 + 34 + 11 = 48).

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On 23-Dec-2026 Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only the files committed at `0feddade`. All 53 checks passed; one known difference in the names of owners is recorded below the table. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 51 record blocks and 52 MATCH rows against AUDIT 12: results, the eleven fields, the KNOWN DEFECT positions and the severity words, by part | agree |
| C2 | the 51 rows of AUDIT 11 and of the Audit Findings Register against the record blocks, cell by cell; its 306 "AUDIT line" references | agree |
| C3 | the 11 treatment groups: each ISSUE once; T1 47 and T2 1 (KE-14); the treatment and status cells of the rows | agree |
| C4 | the six Open Issues Register entries: the fields of Document 05, section 11.2; the three questions and the three contested readings word for word; the Topic Completion Register's list and figures | agree |
| C5 | the 41 points and 10 UNKNOWN items: each disposed of, by records that exist; the seven ISSUE records that no point names; the thirty questions | agree |
| C6 | the 153 items of the hand-off ledger against AUDIT 4 | agree |
| C7 | every statement, point, intent-source and record ID that is cited | exists |
| C8 | the 21 conflicts and the intent-source rows against the records they name | agree |
| C9 | the notes of AUDIT 8 on the STUDY: statements named | exist |
| C10 | the STUDY, the AUDIT and their six evidence files at `0feddade` against `42ea5a15` and `8ff645b0` | unchanged |
| C11 | every KW, TB and RR statement is cited in the AUDIT | yes |
| C12 | the twelve hand-off rows of AUDIT 9 against the Owner fields of the records | agree, with the known difference below |
| C13 | the 521 line references of the 103 records | lie inside the baseline files |

**The known difference (C12).** AUDIT 9 names A14 for BK-08 and KE-17, which the Owner fields of these two records do not name; and it has one common row for A09 and A10, so KE-22 stands beside A09, and BK-12 and RV-13 beside A10, although the Owner fields name only the other of the two. The Owner field of each record governs. No result, count, owner or status changes.

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6, applied by AUDIT 1.6). An item is a KNOWN DEFECT only when all four conditions hold: (a) the code has a mechanism for the case; (b) that mechanism fails for certain whenever the case occurs; (c) the code or a source says it handles the case, and the case can arise; (d) the outcome contradicts every intent source found.

**Given: none.**

### 10.1 Contested: 3, none given, all OPEN

Each would be a KNOWN DEFECT on one reading of the rule and is not one on the other. Rama left all three readings OPEN, so none is chosen here, and the T1 treatments do not settle them (Open Issues Register A13-04 to A13-06). All three are ISSUEs on either reading.

@@T_KDCONT@@

### 10.2 Considered and not given: 34; not considered: 11

Each ISSUE record states the condition that fails, or that no mechanism exists to test (AUDIT 5.2, 6.2, 7.2). Labels that A01 to A12 gave stay with their topics.

## 11. The ISSUEs by part

All 48, with the finding, the severity text and the owner in the AUDIT's own words and the result as its record states it. The word "unchanged" in an owner's cell means that the earlier topic keeps the item it names. "Group" is the treatment group of section 18; "Open" is an Open Issues Register entry of A13 that bears on the record. Section numbers and cross-references inside the quoted texts are the AUDIT's.

### 11.1 Part KE: the kill switch, its states, enforcement, counter, flatten and clears (22)

@@T_ISSUE_KE@@

### 11.2 Part BK: what raises a kill, the triggers, callbacks and breakers (11)

@@T_ISSUE_BK@@

### 11.3 Part RV: halt, resume, restart and recovery (15)

@@T_ISSUE_RV@@

### 11.4 The 52 MATCH records

They stay in the AUDIT and are not entered in the Audit Findings Register: KE-30 to KE-46, KE-48 and KE-49 (AUDIT 5.3), BK-30 to BK-45 (6.3), RV-30 to RV-46 (7.3). KE-47 is not in use: the AUDIT withdrew it before its Revision 1, and its subject is the ISSUE KE-23 (AUDIT 13.2).

## 12. The UNKNOWN / NOT ESTABLISHED records

Three records rest on facts that no surviving evidence settles. None receives a treatment (Audit Findings Register, A13 section).

@@T_UNKREC@@

## 13. Conflicts between the intent sources

The AUDIT recorded 21 conflicts and resolved none (intent-sources file, section 3). Two bear on a question to Rama: IC-15 on Q-01 and IC-09 on Q-03. In the others the record named in the last column states what the code does and which source it follows, without choosing one.

@@T_IC@@

## 14. The questions about intent

The AUDIT's three questions (AUDIT 10.1), put to Rama with their wording unchanged. Rama left all three OPEN on 23-Dec-2026; no choice, wish or legacy intent is inferred.

@@T_Q@@

## 15. Cross-topic handoffs

### 15.1 The inherited items

A01 to A12 and the Open Issues Register handed items to A13. The ledger lists 153, and the AUDIT gives each a disposition for A13's side: A, a result of its own (AUDIT 4.1); R, the A13 record that concerns the same code (AUDIT 4.2); C, no result here (AUDIT 4.4). Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13).

@@T_INH@@

AUDIT 4.1 (A), 4.2 (R) and 4.4 (C) and the ledger name every item by the ID of its own topic. No item changes its ID, its owner or its status here: a disposition A gives A13's side a result of its own, and a disposition R only names the A13 record beside the item.

Read as context and without a disposition: the five register entries that mention A13 only in other fields, fifteen on a shared subject, and the 41 MATCH records of earlier AUDITs whose row names A13 (ledger, sections 6 and 8.1; AUDIT 4.4). 41 open entries of earlier topics touch A13's subject; AUDIT 10.3 names each with the A13 record beside it. They are not asked again, and none changes its status.

### 15.2 The A12 items named by A13's direction

From AUDIT 4.3, in its words.

@@T_A12@@

A12-05 and A12-07 stay OPEN under A12 and A11-04 under A11. A13 adds nothing to a reading, infers no answer, and assigns the route of A11-04 to no topic (D-65).

### 15.3 What A13 hands to other topics

AUDIT 9, by topic. A handoff names what the owner may examine; it changes no record of that topic. For BK-08, KE-17, KE-22, BK-12 and RV-13 see the known difference in section 9.3.

@@T_HANDOFF@@

The operator documents (BK-09, RV-09, RV-12, RV-14) belong to no topic (index rule 11); synthesis item S3 collects them.

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (22-Dec-2026, D-65):** A12's working method for A13, two helpers at a time on Opus 5.6 at max effort for the checks, the reading of A13's scope, the inherited items and the topic folder.
- **The STUDY and the AUDIT (22 and 23-Dec-2026):** committed as DRAFT after ChatGPT's reviews, each commit on Rama's approval (Topic Completion Register, entry A13).
- **The issue discussion (23-Dec-2026; step 8, D-65 M4):** one combined issue sheet, one line per finding, in 11 groups, reviewed by ChatGPT before Rama answered, with no answer preselected. Rama answered in the Claude chat the same day with a file that ChatGPT had prepared on Rama's instruction: T1 for G1 to G11, and OPEN for the three questions and the three contested readings. Claude's read-back named one difference, KE-14, and Rama confirmed: "KE-14 = T2, read-back confirmed". The registers hold the result, committed at `0feddade`, which ChatGPT verified (PUSH VERIFIED). The sheet, the reviews and the read-back are not kept (D-17).

## 17. Rama's statements about the legacy system

- **None was given for A13.** The three questions and the three readings were answered OPEN. The reason, as the register gives it: "I am leaving every historical question and every contested KNOWN DEFECT reading OPEN deliberately. I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available." No legacy intent, event or preference is inferred from these answers.
- **Statements that legacy files attribute to Rama** (the intent-sources file, section 4, lists them, among them the decision of 20-Jun-2026 on kills of an earlier day and that of 30-Jul-2026 on delivery positions) are HISTORICAL legacy texts, not decisions of this project.

## 18. The treatments

Rama's choices of 23-Dec-2026, by group (Audit Findings Register, "A13 treatment decisions", which governs):

- **T1, agreed and carried forward as a Phase 2 input:** 47 findings across G1 to G11, excluding KE-14.
- **T2, agreed and not carried forward:** one finding, KE-14 (group G11).
- **T3, treatment left OPEN:** none.

T1 records an input to the Phase 2 proposal only. It is no V2 design decision, changes no legacy finding and makes no legacy behaviour a requirement of the new system. A treatment applies to a record's ISSUE part only, and it answers no question and no contested reading.

**The eleven considerations.** With each group goes one consideration, ChatGPT's recommendation, quoted word for word from the register; that of G11 is carried forward for BK-05 and KE-23 only. Each is CARRIED FORWARD, NOT APPROVED: a Phase 2 consideration only, which authorises no work.

@@T_GROUPS@@

---

## Part D — Unresolved items

## 19. The open items: A13-01 to A13-06

Each entry of the Open Issues Register that A13 raised, with the fields that Document 05, section 11.2 asks for. The register holds the full text and governs. These parts are the same for all six:

- **Raised with Rama:** 23-Dec-2026, on the combined issue sheet; Rama answered OPEN; read-back confirmed the same day.
- **Impact:** no result, classification, severity word, latent label, owner, status or count changes on the answer. For A13-04 to A13-06 the record is an ISSUE on either reading.
- **Owner:** Rama answers; Claude records.
- **Next action:** carried by this record as unresolved, and into Phase 2, where Rama prefers to answer the historical questions of all topics together; each changes only by a later decision of Rama's, recorded in the Decision Register (D-13), and any effect of a later answer on a record is settled after ChatGPT's review.

@@T_OIR@@

**One Phase 2 consideration for each question** (ChatGPT's suggestion in the answer file, quoted word for word from the register; CARRIED FORWARD, NOT APPROVED; it is no answer to the question about the old system and no design decision):

@@T_QCONS@@

**Not A13's entries:** A11-04 (OPEN FOR RAMA, under A11), A12-05 and A12-07 (under A12) stay as they are; they are not asked again here (section 15.2).

## 20. Treatments OPEN

None. Every one of the 48 ISSUE findings has an agreed treatment (T1 or T2).

## 21. UNKNOWN items carried forward

- **The three UNKNOWN / NOT ESTABLISHED records:** KE-19, BK-10 and RV-16 (section 12). They are in the Audit Findings Register, without treatment.
- **The STUDY's 10 UNKNOWN items** (section 8), each held by one of these three records.
- They could be settled only by runtime evidence of the legacy period, which is not known to survive. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package

Each with the evidence and the options. None is decided here.

- **P1. The 14 corrections and additions to the STUDY.** *Evidence:* section 6.2 lists them; ten are the notes of AUDIT 8, and four are further facts of the AUDIT's records that this record's preparation found; two of the 14 (rows 1 and 2) correct one part of a STUDY statement. AUDIT 8 leaves them to this record. For A12, Rama approved the same way of working (D-64). *Options:* (a) keep the STUDY as committed; this record applies all 14, marked "[refined: ...]", and governs where the two differ, as section 1.1 and Part A already do; (b) also issue a revised STUDY, which needs another review of the document and changes no finding. *Claude's suggestion:* (a).
- **P2. Closing A13 with open items.** *Evidence:* six entries stay open (A13-01 to A13-06) and three records stay UNKNOWN / NOT ESTABLISHED. Document 05, section 11.2 allows a closure with open items when its four conditions hold (section 23.2). Rama answered all six OPEN and gave the reason (section 17). *Options:* (a) A13 closes with these items open and visible; (b) A13 stays open until some of them are settled. *Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.

### 22.2 Other points

- **The existing technical records** (section 7) are not changed. Whether a later annotation is wanted is a matter for the end of Phase 1, not for A13.
- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's approval of the package (Document 07, section 6.3).

## 23. Closure position

The position on the date of this version, for the review and the decision. A13 is not closed.

### 23.1 The closure conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: three files read in full; the thirty questions answered (STUDY 1.8) |
| The audit is complete for every area and flow in the scope | met: 103 records; every point and inherited item disposed of (AUDIT 2, 4) |
| Every issue found is raised with Rama, with its agreed treatment or OPEN status recorded | met: 48 findings T1 or T2; three questions and three readings OPEN (sections 14, 18, 19) |
| Study and audit are reconciled | met: section 9.3; the 14 corrections and additions applied (section 6.2) |
| Unknown and open questions are recorded | met: sections 8, 12, 19 and 21 |
| ChatGPT has reviewed every file of the package | not yet: step 12 |
| Rama has approved the final document | not yet: step 13 |
| The approved document is committed and ChatGPT has verified the commit | not yet |
| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5; D-65, D1) |

### 23.2 The four conditions of Document 05, section 11.2 (closing with open items)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, and Rama explicitly agrees that each unresolved one stays open | A13-01 to A13-06: answered OPEN on 23-Dec-2026, with the read-back confirmed. The three UNKNOWN / NOT ESTABLISHED records were on the sheet the same day and stay unchanged. The closure as a whole: with Rama's decision on point P2 |
| Each is recorded OPEN in the Open Issues Register with its question, impact, evidence, owner and next action, and shown in this record | met: section 19 |
| The Topic Completion Register lists them | met: its A13 entry at `0feddade` |
| Evidence and coverage are otherwise complete, and no material gap is bypassed | Claude's assessment: met. The 21 conflicts between sources are recorded and none is hidden (section 13). What is missing is runtime evidence that does not survive (sections 8 and 21) |

## 24. Evidence index

All in this topic's folder, as committed at `0feddade`; the hashes were computed by program from that commit. The registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

@@T_HASH@@

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `0feddade8b6707a0acc054424549c3f8cc2d2589` |
