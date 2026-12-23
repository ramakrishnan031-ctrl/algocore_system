---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison.** The AUDIT compared what the STUDY established with the intended behaviour in the legacy sources (docstrings and comments, the registry's own texts, configuration, module instructions, decision records, investigation notes, operator documents, crash-test documents). Every legacy source is HISTORICAL; where sources conflict, none is chosen (AUDIT 1.5, 1.6, 3).
- **Results.** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED, as in the A01 to A13 AUDITs. An item with a MATCH part and an ISSUE part counts as ISSUE. "Minor": the case changes no order, exit, close, stored status, capital figure or alert. "Latent": it needs an input, a configuration or a wiring other than the committed one (AUDIT 1.6).
- **Check.** Three independent helpers (D-68, one time only) checked the first version: 150 findings, 110 required and 40 minor. They then compared each finding with the corrected text, in as many rounds as were needed, until none of them had an open finding on the text committed at `4e488a30`; Claude read the source of each before it was applied. AUDIT 13.2 also discloses that some searches of all three helpers ran without the exclusion options of D-07, with other slips; no excluded file was opened. That disclosure stands as it is written there: the process did not follow every search rule without exception. ChatGPT's step-7 review passed the AUDIT on 23-Dec-2026.
- **Revision 1 of the AUDIT.** ChatGPT's review of the topic package (23-Dec-2026) asked for the one comparison that the AUDIT had left open. It is recorded in AUDIT 13.4: the three approved samples equal what the present renderer builds, in structure and in every fixed word that it writes itself; what was added after the samples, and the one note line and the one row that no longer appear, are named there. CW-44 stays MATCH, and no result or count changed. Independent helpers, one at a time, made the comparison again and read the changed text until no finding was open; AUDIT 13.2 also says that not every search rule was kept in these rounds.

### 9.2 Totals

From AUDIT 12, counted again by program for this record (step 9, check C1).

@@T_TOTALS@@

The four KNOWN DEFECT columns cover the ISSUE records (0 + 11 + 32 + 9 = 52).

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On %%DAYT%% Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only the files committed at `%%N%%` and, for the AUDIT, its Revision 1 as submitted with this record. All %%NCHK%% checks passed; the known differences in the names of owners are recorded below the table. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 54 record blocks and 46 MATCH rows against AUDIT 12: results, the eleven fields, the KNOWN DEFECT positions and the severity words, by part | agree |
| C2 | the 54 rows of AUDIT 11 and of the Audit Findings Register against the record blocks, cell by cell; its %%NREF%% "AUDIT line" references | agree; in CW-07 the register's source cell still holds the text committed at `4e488a30`, which Revision 1 of the AUDIT made more exact (the samples are of the e-mails only), and it follows with the approval commit |
| C3 | the 10 treatment groups: each ISSUE once; %%TSUM%%; the treatment and status cells of the rows | agree |
| C4 | the 16 Open Issues Register entries: the fields of Document 05, section 11.2; the five questions and the eleven contested readings word for word; the Topic Completion Register's list and figures | agree |
| C5 | the 41 points and 4 UNKNOWN items: each disposed of, by records that exist; the six ISSUE records that no point names; the nine questions | agree |
| C6 | the items of the hand-off ledger against AUDIT 4 | agree |
| C7 | every statement, point, intent-source and record ID that is cited | exists |
| C8 | the 24 conflicts and the intent-source rows against the records they name | agree |
| C9 | the notes of AUDIT 8 on the STUDY: statements named | exist |
| C10 | the STUDY and the six evidence files at `%%N%%` against `7696aa92` and `4e488a30`; Revision 1 of the AUDIT against the text committed at `4e488a30` | the seven files unchanged; the AUDIT differs only in the places that its revision history names |
| C11 | every DG, HB and OF statement is cited in the AUDIT, DG-S032 apart (AUDIT 2.5) | yes |
| C12 | the hand-off rows of AUDIT 9 against the Owner fields of the records | agree, with the known differences below |
| C13 | the %%NLINE%% line references of the 100 records | lie inside the baseline files |

%%C12TEXT%%

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6, applied by AUDIT 1.6). An item is a KNOWN DEFECT only when all four conditions hold: (a) the code has a mechanism for the case; (b) that mechanism fails for certain whenever the case occurs; (c) the code or a source says it handles the case, and the case can arise; (d) the outcome contradicts every intent source found.

**Given: none.**

### 10.1 Contested: 11, none given, all OPEN

Each would be a KNOWN DEFECT on one reading of the rule and is not one on the other. Rama left all eleven readings OPEN, so none is chosen here, and the treatments do not settle them (Open Issues Register A16-06 to A16-16). All eleven are ISSUEs on either reading.

@@T_KDCONT@@

CW-20 records the test for A16's side only, the officer's reading of the strategy table. The question that A07 IC-009 carries forward stays with A07: this record does not close it and changes neither its result nor its status.

### 10.2 Considered and not given: 32; not considered: 9

Each ISSUE record states the condition that fails, or that no mechanism exists to test (AUDIT 5.2, 6.2, 7.2). Labels that A01 to A13 gave stay with their topics.

## 11. The ISSUEs by part

All 52, with the finding, the severity text and the owner in the AUDIT's own words and the result as its record states it. The word "kept" in an owner's or a severity cell means that the earlier topic keeps the item it names. "Group" is the treatment group of section 18; "Open" is an Open Issues Register entry of A16 that bears on the record. Section numbers and cross-references inside the quoted texts are the AUDIT's.

### 11.1 Part SD: the declaration, the generated crontab and its installation (14)

@@T_ISSUE_SD@@

### 11.2 Part JR: the runs, their guards and the signs they leave (17)

@@T_ISSUE_JR@@

### 11.3 Part CW: the officer, the drift check, the watchdog and the other readers (21)

@@T_ISSUE_CW@@

### 11.4 The 46 MATCH records

They stay in the AUDIT and are not entered in the Audit Findings Register: SD-30 to SD-46 (AUDIT 5.3), JR-30 to JR-43 (6.3), CW-30 to CW-44 (7.3). For CW-44, the layouts of the officer's two reports, AUDIT 13.4 holds the full comparison with the approved samples; what no source settles about the later additions is point P3 (section 22.1).

## 12. The UNKNOWN / NOT ESTABLISHED records

Two records rest on facts that no surviving evidence settles. Neither receives a treatment (Audit Findings Register, A16 section).

@@T_UNKREC@@

## 13. Conflicts between the intent sources

The AUDIT recorded 24 conflicts and resolved none (intent-sources file, section 3). Five bear on a question to Rama: IC-04 on Q-01, IC-10 on Q-02, IC-13 and IC-14 on Q-03, and IC-23 on Q-04. In the others the record named in the last column states what the code does and which source it follows, without choosing one.

@@T_IC@@

## 14. The questions about intent

The AUDIT's five questions (AUDIT 10.1), put to Rama with their wording unchanged. Rama left all five OPEN on %%RDAY%%; no choice, wish or legacy intent is inferred.

@@T_Q@@

## 15. Cross-topic handoffs

### 15.1 The inherited items

A01 to A13 and the Open Issues Register handed items to A16. The ledger lists them in groups that overlap, so no total is given (D-67, A2). The AUDIT gives each a disposition for A16's side: A, a result of its own (AUDIT 4.1); R, the A16 record that concerns the same code (AUDIT 4.2); C, no result here (AUDIT 4.3). Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13).

@@T_INH@@

AUDIT 4.1 (A), 4.2 (R) and 4.3 (C) and the ledger name every item by the ID of its own topic. No item changes its ID, its owner or its status here: a disposition A gives A16's side a result of its own, and a disposition R only names the A16 record beside the item. The points in the ledger's section 6, which earlier AUDITs handed over without a record of their own, are disposed of by the same AUDIT sections.

Read as context and without a disposition: the eight register entries on a shared subject whose Owner field does not name A16, and the 22 MATCH records of earlier AUDITs whose row names A16 (ledger, sections 3.1 and 5; AUDIT 4.3). 27 open entries of earlier topics touch A16's subject; AUDIT 10.3 names each with the A16 record beside it, where there is one. They are not asked again, and none changes its status.

### 15.2 What A16 records for other topics

AUDIT 9, by topic. The row names what the owner may examine; it changes no record of that topic, and no file changes its owner. For the pairs that the Owner fields do not name see section 9.3.

@@T_HANDOFF@@

The operator documents (SD-14, CW-15, CW-19) belong to no topic (index rule 11); synthesis item S3 collects them.

**Boundaries that stay as they are.** The question that A07 IC-009 carries forward stays with A07 (section 10.1). The failed heartbeat write that is swallowed and the answer that nobody reads stay counted in A03 Q-20; JR-04 adds only what the officer makes of the missing row (AUDIT 4.2 and 6.2). The hooks and the units, and what is installed of them, stay with A17; the delivery of alerts with A14; the reports, the control tower, the dashboard and the canary's own audit with A15; the pre-flight run with A20 (section 2).

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (23-Dec-2026, D-67):** A16 before A14 and A15; A13's working method for A16, two helpers at a time on Opus 5.6 at max effort for the checks; the reading of A16's scope, the inherited items and the topic folder.
- **One change for the AUDIT's check (23-Dec-2026, D-68):** up to three helpers at a time, one time only.
- **The STUDY and the AUDIT (23-Dec-2026):** committed as DRAFT after ChatGPT's reviews, each commit on Rama's approval (Topic Completion Register, entry A16).
- **The issue discussion (23-Dec-2026; step 8, D-67 M4):** one combined issue sheet in three files, one line per finding, in 10 groups, reviewed by ChatGPT before Rama answered, with no answer preselected. %%ANSWERS%% The registers hold the result, committed at `%%N%%`, which ChatGPT verified (PUSH VERIFIED). The sheet, the reviews and the read-back are not kept (D-17).

## 17. Rama's statements about the legacy system

- **None was given for A16.** The five questions and the eleven readings were answered OPEN. Rama's preference on such questions is recorded with A13's answers: "I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available." (Audit Findings Register, A13 section). No legacy intent, event or preference is inferred from these answers.
- **Statements that legacy files attribute to Rama** (the intent-sources file, section 4, lists them) are HISTORICAL legacy texts, not decisions of this project.

## 18. The treatments

Rama's choices of %%RDAY%%, by group (Audit Findings Register, "A16 treatment decisions", which governs):

%%TLIST%%

T1 records an input to the Phase 2 proposal only. It is no V2 design decision, changes no legacy finding and makes no legacy behaviour a requirement of the new system. A treatment applies to a record's ISSUE part only, and it answers no question and no contested reading.

**The considerations.** With each group goes one consideration, ChatGPT's recommendation, quoted word for word from the register%%CONSNOTE%%. Each is CARRIED FORWARD, NOT APPROVED: a Phase 2 consideration only, which authorises no work.

@@T_GROUPS@@

---

## Part D — Unresolved items

## 19. The open items: A16-01 to A16-16

Each entry of the Open Issues Register that A16 raised, with the fields that Document 05, section 11.2 asks for. The register holds the full text and governs. These parts are the same for all sixteen:

- **Raised with Rama:** 23-Dec-2026, on the combined issue sheet; Rama answered OPEN; the read-back was confirmed on %%RDAY%%.
- **Impact:** no result, classification, severity word, latent label, owner, status or count changes on the answer. For A16-06 to A16-16 the record is an ISSUE on either reading.
- **Owner:** Rama answers; Claude records.
- **Next action:** carried by this record as unresolved, and into Phase 2, where Rama prefers to answer the historical questions of all topics together; each changes only by a later decision of Rama's, recorded in the Decision Register (D-13), and any effect of a later answer on a record is settled after ChatGPT's review.

@@T_OIR@@

**One Phase 2 consideration for each question** (ChatGPT's suggestion, quoted word for word from the register; CARRIED FORWARD, NOT APPROVED; it is no answer to the question about the old system and no design decision):

@@T_QCONS@@

**Not A16's entries:** the open entries of earlier topics that touch A16's subject (AUDIT 10.3), A08-02 among them, and A07's open question IC-009 stay as they are; they are not asked again here (section 15.1).

## 20. Treatments OPEN

%%T3TEXT%%

## 21. UNKNOWN items carried forward

- **The two UNKNOWN / NOT ESTABLISHED records:** SD-15 and JR-17 (section 12). They are in the Audit Findings Register, without treatment.
- **The STUDY's 4 UNKNOWN items** (section 8), each held by these two records.
- They could be settled only by runtime evidence of the legacy period, which is not known to survive; the one saved report that the project holds, the officer's evening report of 01-Oct-2026, is not used (question Q-05, A16-05). No further action is open in Phase 1. What was installed is also A17's subject; that topic may examine it from its own files.

## 22. Points carried forward

### 22.1 Points put to Rama with the package

Each with the evidence and the options. None is decided here.

- **P1. The 17 corrections and additions to the STUDY.** *Evidence:* section 6.2 lists them; twelve are the notes of AUDIT 8, and five are further facts of the AUDIT's records that this record's preparation found; seven of the 17 (rows 1 to 3, 5 to 7 and 16) correct a part of a STUDY statement or give its condition. AUDIT 8 leaves them to this record. For A12 and A13, Rama approved the same way of working (D-64, D-66). *Options:* (a) keep the STUDY as committed; this record applies all 17, marked "[refined: ...]", and governs where the two differ, as section 1.1 and Part A already do; (b) also issue a revised STUDY, which needs another review of the document and changes no finding. *Claude's suggestion:* (a).
- **P2. Closing A16 with open items.** *Evidence:* 16 entries stay open (A16-01 to A16-16) and two records stay UNKNOWN / NOT ESTABLISHED. Document 05, section 11.2 allows a closure with open items when its four conditions hold (section 23.2). Rama answered all sixteen OPEN (section 17). *Options:* (a) A16 closes with these items open and visible; (b) A16 stays open until some of them are settled. *Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill. The one such gap that ChatGPT's review of the package named, the comparison with the approved samples, is closed (AUDIT 13.4).
- **P3. What the officer's reports gained after their samples were approved.** *Evidence:* every part that the samples show is still built in the same form, except one note line and the row "⏸ Pending", which stated changes of 29-Aug-2026 took away. The briefing has two later blocks, the pre-flight banner (21-Jun-2026) and the table "STRATEGY STATUS" (24-Jun-2026), and the evening report has one more status and more note lines. The README of the samples asks for a new dated folder with its own samples for a "redesign" of the officer; the baseline holds none, and no source found says whether that rule covers added blocks and lines, or whether they were approved in another way (AUDIT 13.4; CW-44). *Options:* (a) keep this as an observation under CW-44, without a new finding; (b) enter it as a separate minor finding with a treatment of its own, which changes the counts of the AUDIT and the registers. *Claude's suggestion:* (a), because the approved parts stand, and what the additions tell the reader is already judged in CW-04, CW-05, CW-18 and CW-20.

### 22.2 Other points

- **The existing technical records** (section 7) are not changed. Whether a later annotation is wanted is a matter for the end of Phase 1, not for A16.
- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's approval of the package (Document 07, section 6.3).

## 23. Closure position

The position on the date of this version, for the review and the decision. A16 is not closed.

### 23.1 The closure conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: nine files read in full; the nine questions answered (STUDY 1.8) |
| The audit is complete for every area and flow in the scope | met: 100 records; every point and inherited item disposed of (AUDIT 2, 4); the comparison that ChatGPT's review of the package asked for is made (AUDIT 13.4) |
| Every issue found is raised with Rama, with its agreed treatment or OPEN status recorded | met: %%T23%%; five questions and eleven readings OPEN (sections 14, 18, 19) |
| Study and audit are reconciled | met: section 9.3; the 17 corrections and additions applied (section 6.2) |
| Unknown and open questions are recorded | met: sections 8, 12, 19 and 21 |
| ChatGPT has reviewed every file of the package | not yet: its review of 23-Dec-2026 passed eight files and asked for one check, now made (AUDIT 13.4); the revised package is before it (step 12) |
| Rama has approved the final document | not yet: step 13 |
| The approved document is committed and ChatGPT has verified the commit | not yet |
| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5; D-67) |

### 23.2 The four conditions of Document 05, section 11.2 (closing with open items)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, and Rama explicitly agrees that each unresolved one stays open | A16-01 to A16-16: answered OPEN on %%RDAY%%, with the read-back confirmed. The two UNKNOWN / NOT ESTABLISHED records were on the sheet the same day and stay unchanged. The closure as a whole: with Rama's decision on point P2 |
| Each is recorded OPEN in the Open Issues Register with its question, impact, evidence, owner and next action, and shown in this record | met: section 19 |
| The Topic Completion Register lists them | met: its A16 entry at `%%N%%` |
| Evidence and coverage are otherwise complete, and no material gap is bypassed | Assessed again after ChatGPT's review of the package. Claude's assessment: met. The one check on the baseline that was still open, the comparison of the officer's two e-mail reports with the approved samples, is made: the approved parts agree, and what differs is named (AUDIT 13.4; point P3). The 24 conflicts between sources are recorded and none is hidden (section 13). What is missing is runtime evidence that does not survive, and approved samples that the baseline does not hold (sections 8 and 21) |

## 24. Evidence index

All in this topic's folder, as committed at `%%N%%`, except the AUDIT: it is Revision 1, as submitted with this record; the hashes were computed by program from these files. The registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

@@T_HASH@@

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `%%FULL%%` |
