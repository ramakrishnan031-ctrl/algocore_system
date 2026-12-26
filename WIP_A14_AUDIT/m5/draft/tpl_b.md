---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison.** The AUDIT compared what the STUDY established with the intended behaviour in the legacy sources: the locked decisions, the build instruction, the comments and settings of the files, the messages of the commits, the operator documents, audit notes and lists, and the tests as stated expectations. Every legacy source is HISTORICAL; where sources conflict, none is chosen (AUDIT 1.5, 1.6, 3).
- **Results.** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED, as in the earlier AUDITs. An item with a MATCH part and an ISSUE part counts as ISSUE. "Minor": the case changes no order, exit, close, stored status, capital figure or alert; for A14 an alert is changed when a message is lost, held up, sent twice, sent by another way or given another severity. "Latent": the case needs an input, a configuration, a wiring or a machine other than the committed or documented one (AUDIT 1.6).
- **No run.** No legacy code was run and no service was contacted. What Python's library, a mail server and the Telegram interface do comes from published texts, named at their place (AUDIT 1.5).
- **Check.** No independent helper checked the AUDIT; Claude did the fieldwork alone (D-74, D3) and read it against the code and the sources in three separate passes after the assembly. These passes changed the text of 40 of the 97 records and rows; no result changed, and one ISSUE (DV-07) was marked as minor (AUDIT 17.1). ChatGPT's step-7 review of 25-Dec-2026 passed it on its first submission, with one precision, which section 6.3 applies. The AUDIT says itself that a check by the writer finds fewer errors than one by a second reader; that limit stands.

### 9.2 Totals

From AUDIT 16.1, counted again by program for this record (step 9, check C1).

@@T_TOTALS@@

The four KNOWN DEFECT columns cover the ISSUE records (4 + 2 + 34 + 2 = 42).

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On %%DAYT%% Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only the files committed at `%%N%%`. All %%NCHK%% checks passed. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 47 record blocks and 50 MATCH rows against AUDIT 16.1: results, the eleven fields, the KNOWN DEFECT positions and the severity words, by part | agree |
| C2 | the 47 rows of AUDIT 15 and of the Audit Findings Register against the record blocks, cell by cell; its %%NREF%% "AUDIT line" references | agree |
| C3 | the 8 treatment groups: each ISSUE once; %%TSUM%%; the treatment and status cells of the rows, which never say plain "AGREED"; the Topic Completion Register's account of them | agree |
| C4 | the 4 Open Issues Register entries: the fields of Document 05, section 11.2; the two questions and the two contested readings word for word; the Topic Completion Register's list and figures; R-1 and R-2, which stand as OPEN in the three registers | agree |
| C5 | the 52 points and 16 UNKNOWN items: each disposed of, by records that exist, by an earlier topic's record or by a section of the AUDIT; the three ISSUE records that no point leads to; the nine question groups; the priorities A to G; the 22 places of OW-01's table | agree |
| C6 | the items of the hand-off ledger against AUDIT 4: 169 items, one disposition each; the 15 register entries; the 49 MATCH records among the items | agree |
| C7 | every statement, point, intent-source and record ID that is cited | exists; JN-05 is not used (AUDIT 1.7) |
| C8 | the 20 conflicts and the intent-source rows against the records they name; the eleven conflicts without a question, in the AUDIT and in the register | agree |
| C9 | the notes of AUDIT 12 on the STUDY: statements and records named | exist |
| C10 | the STUDY, the AUDIT and the eight evidence files at `%%N%%` against `8c7fcaa0` and `48c7d8ea` | unchanged |
| C11 | every statement of the STUDY is cited in the AUDIT, the 22 that AUDIT 2.9 names apart; the intent sources cited nowhere (section 6.3) | yes |
| C12 | the hand-off rows of AUDIT 13 against the Owner fields of the records, in both directions | agree; no pair is left over |
| C13 | the %%NLINE%% line references of the 97 records | lie inside the baseline files |

One more check read the versions of the four registers from the files (section 24).

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6, applied by AUDIT 1.6). An item is a KNOWN DEFECT only when all four conditions hold: (a) the code has a mechanism for the case; (b) that mechanism fails for certain whenever the case occurs; (c) the code or a source says it handles the case, and the case can arise under the documented set-up; (d) the outcome contradicts every source found.

### 10.1 Given: 4, provisional

"Provisional" is the word of the A01, A10 and A12 AUDITs: the label says nothing about whether the case ever occurred. ChatGPT's step-7 review agreed that the four labels stay provisional and are no final project decisions, and Rama was told of them on the issue sheet, with nothing to answer on them.

@@T_KDGIVEN@@

WT-01 is to be read with the precision of section 6.3.

### 10.2 Contested: 2, not given, OPEN

Each would be a KNOWN DEFECT on one reading and is not one on the other. Rama left both OPEN ("Do not choose Reading 1 or Reading 2. Keep both readings unresolved."), so none is chosen here, and the treatment does not settle them. Both records are an ISSUE on either reading.

@@T_KDCONT@@

### 10.3 Considered and not given: 34; not considered: 2

Each ISSUE record states the condition that fails. For NC-04 and TE-04 the rule was not applied, as their records say: no mechanism looks at the result, and a text is no mechanism (AUDIT 9.2, 11.2). Labels that A01 to A13, A16, A17 and A20 gave stay with their topics.

## 11. The ISSUEs by part

All 42, with the finding, the severity text and the owner in the AUDIT's own words and the result as its record states it. A finding says what the committed files are written to do, or what a text says; none of them establishes that the case occurred on the production machine (sections 1.2 and 12). The word "kept" in a cell means that the earlier topic keeps the item it names. "Group" is the treatment group of section 18; "Open" is an Open Issues Register entry of A14 that bears on the record. Section numbers and cross-references inside the quoted texts are the AUDIT's.

### 11.1 Part SV: severity and channels (4)

@@T_ISSUE_SV@@

### 11.2 Part DV: results and delivery state (8)

@@T_ISSUE_DV@@

### 11.3 Part WT: the watcher (10)

@@T_ISSUE_WT@@

### 11.4 Part OW: order and waiting (4)

@@T_ISSUE_OW@@

### 11.5 Part NC: calls that cannot send or that nobody checks (4)

@@T_ISSUE_NC@@

### 11.6 Part JN: job alerts and square-off notices (6)

@@T_ISSUE_JN@@

### 11.7 Part TE: traces, readers and texts (6)

@@T_ISSUE_TE@@

### 11.8 The 50 MATCH records, and the observations without a result

The MATCH records stay in the AUDIT and are not entered in the Audit Findings Register: SV-30 to SV-38 (AUDIT 5.3), DV-30 to DV-35 (6.3), WT-30 to WT-42 (7.3), OW-30 to OW-36 (8.3), NC-30 to NC-35 (9.3), JN-30 to JN-36 (10.3) and TE-30 and TE-31 (11.3).

The AUDIT describes four things for coverage without a result: one limiter counts the requests of all steps, so a CRITICAL can wait behind earlier INFO messages (AUDIT 8.1); some events give two or three messages or repeat (9.1); a critical state of the square-off gives a Telegram message and two e-mails (10.1); and the table `telegram_alerts` has no writer (11.4; A03 H-14 holds it). They are no findings, stand in no count and have no register entry.

## 12. The UNKNOWN / NOT ESTABLISHED records

Five records rest on facts that no surviving evidence settles. None receives a treatment (Audit Findings Register, A14 section). The words of a program, "delivered" or "accepted", settle none of them: that a provider took a message is not its arrival at a person (section 4.2).

@@T_UNKREC@@

## 13. Conflicts between the intent sources

The AUDIT recorded 20 conflicts and resolved none (AUDIT 14.3; intent-sources file, section 3). No side is chosen in any of them here.

- **Two carry a question:** IC-03 (Q-01, and beside it the reading KD-1) and IC-14 (Q-02).
- **In five a later text names the change itself and the code follows it,** so they stand with MATCH rows: IC-04, IC-06, IC-09, IC-15 and IC-20.
- **Two rest on what another record holds:** IC-11 on receipt (DV-10) and IC-16 on the table `telegram_alerts` (A03 H-14).
- **Eleven have no question of their own:** IC-01, IC-02, IC-05, IC-07, IC-08, IC-10, IC-12, IC-13, IC-17, IC-18 and IC-19. Each stood under its finding on the issue sheet with the words "Left open".

@@T_IC@@

**The eleven conflicts and the closing rule (Document 05, sections 11.2 and 11.3): point R-1, not decided.** The rule asks for an OPEN entry in the Open Issues Register for each unresolved issue. Whether these eleven are unresolved issues of their own, or parts of the findings that they stand with, is for Rama to say. On %%RDAY%% Rama answered: "Do not create or omit separate conflict entries yet. Keep the eleven conflicts visible under their associated findings with their source references and "Left open" wording. I will decide the register treatment after reviewing this point; do not assume the A20 treatment automatically applies." So this version makes no entry for them, rules none out, and does not call the closing rule met for them (section 23.2). They are visible in this section, in AUDIT 14.3 and the records of their findings, and in the A14 parts of the Audit Findings Register, the Open Issues Register and the Topic Completion Register. The options are in section 22.1.

## 14. The questions about intent

The AUDIT's two questions (AUDIT 14.1), put to Rama with their wording unchanged; "section 8.1" in Q-02 is the AUDIT's. Rama left both OPEN on %%RDAY%%; no choice, wish or legacy intent is inferred.

@@T_Q@@

## 15. Cross-topic handoffs

### 15.1 The inherited items

The approved records of earlier topics and the Open Issues Register handed items to A14. The ledger lists them in groups; without repetition they are 169 items and 15 register entries. The AUDIT gives each a disposition for A14's side: A, examined further (AUDIT 4.1: 65 items); R, read again beside the A14 record for the same code (AUDIT 4.2: 77 items); C, for context (AUDIT 4.4: 27 items). Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13).

@@T_INH@@

- **The 15 register entries** (ledger, section 3): A01-05, A01-10, A02-14, A03-04, A03-08, A03-11, A03-45, A03-49, A04-23, A05-03, A05-09, A05-46, A05-50, A05-51 and A05-53. AUDIT 4.3 says for each what A14's files do and names the A14 record beside it. They were not asked again, and each stays under its topic with its status unchanged.
- **49 of the 169 items are MATCH records** of earlier AUDITs (AUDIT 4.5). None is contradicted, and none changes its status.

### 15.2 What A14 records for other topics

AUDIT 13, by topic. The row names what the owner may examine; it changes no record of that topic, and no file changes its owner.

@@T_HANDOFF@@

The Owner field of a record governs (section 11).

The operator documents of the legacy project belong to no topic (index rule 11); synthesis item S3 collects them.

**One discrepancy with an approved record: A06, point R-2, not decided.** A06's AUDIT says in the MATCH part of PQ-03 that "worker-side expiries raise a Telegram warning limited to about one a minute", and A06's RECONCILED TOPIC RECORD (its section 4.4) says that the signal processor "sends at most one `send_warning` per 60 s". A14's NC-01 shows that at the baseline this warning cannot be sent: the notifier has no function `send_warning`, the call raises an error, and the error is swallowed without a line (section 4.5). Neither text of A06 is changed by A14; the ISSUE parts of A06 PQ-03, its other parts, its result, owner, treatment and status stand. On %%RDAY%% Rama answered on this point: "Do not amend A06's approved record yet. Retain the cross-topic discrepancy in the A14 record, and present the proposed A06 note and exact diff separately for my decision and approval." The options are in section 22.1.

**Boundaries that stay as they are.** What the switch does to the notifier's own critical alerts stays with A03 E-01 (beside SV-04); place 7 of the 22 places of OW-01 with A10 AS-08; two of the 23 calls of NC-02 with A11 XF-10 and A01 C37; three of the four calls that do not fit their function with A12 AM-02, A10 AL-04 (with A11 FP-13) and A16 CW-07; the feed without a notifier with A05 LF-02; the table `telegram_alerts` with A03 H-14.

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (24-Dec-2026, D-74):** Rama chose the order A14, A15, A18, A19 for the remaining topics; A20's working method, without helpers.
- **The STUDY and the AUDIT (25-Dec-2026):** committed as DRAFT after ChatGPT's reviews, each commit on Rama's approval (Topic Completion Register, entry A14).
- **The issue discussion (26-Dec-2026; step 8, D-74 M4):** one combined issue sheet in three parts, one line per finding, in 8 groups, reviewed by ChatGPT before Rama answered, with no answer preselected. %%ANSWERS%% The registers hold the result, committed at `%%N%%`, which ChatGPT verified (PUSH VERIFIED). The sheet, the reviews, the answers and the read-back are not kept (D-17).
- **R-1 and R-2:** two points about this project's own records, on the same sheet. Rama answered both OPEN on %%RDAY%% and asked to see them again before the package is approved. They were put to Rama again the same day, with the exact text and diff of the proposed A06 note, and stand in section 22.1 with their options.

## 17. Rama's statements about the legacy system

- **On what was meant: none was given for A14.** The two questions and the two contested readings were answered OPEN: "I prefer to answer the historical questions across A01 to A20 together during Phase 2. Do not infer or record an answer about what the old system was intended to do." No legacy intent, event or preference is inferred from these answers.
- **Earlier answers of Rama's on this subject** stand in the 15 register entries of section 15.1, under their topics, unchanged.
- **Statements that legacy files attribute to Rama** are HISTORICAL legacy texts, not decisions of this project (intent-sources file, section 4).

## 18. The treatments

Rama's choices of %%RDAY%%, by group (Audit Findings Register, "A14 treatment decisions", which governs):

%%TLIST%%

**What T1 means for A14.** In the register's words: "agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation". In the words of Rama's answer, read back and confirmed: "This means the 42 findings are agreed for the limited purpose of carrying them forward as inputs for Phase 2 consideration. It does NOT finally approve the underlying findings, interpretations, proposed future-system recommendations, requirements or design." The status of the 42 rows is therefore "T1 AGREED — CARRIED FORWARD TO PHASE 2".

T1 records an input to the Phase 2 proposal only. It is no V2 design decision, changes no legacy finding and makes no legacy behaviour a requirement of the new system. A treatment applies to a record's ISSUE part only, and it answers no question, no contested reading and no conflict between sources.

**The considerations.** With each group goes one consideration, ChatGPT's recommendation, quoted word for word from the register. Rama accepted them as inputs for consideration only: "These suggestions are NOT approved requirements, architecture or design decisions. They must be examined during Phase 2 and remain subject to the project's normal investigation, design and approval gates." Each is CARRIED FORWARD, NOT APPROVED, and authorises no work.

@@T_GROUPS@@

---

## Part D — Unresolved items

## 19. The open items: A14-01 to A14-04

Each entry of the Open Issues Register that A14 raised, with the fields that Document 05, section 11.2 asks for. The register holds the full text and governs. These parts are the same for all four:

- **Raised with Rama:** %%RDAY%%, on the combined issue sheet; Rama answered OPEN; the read-back was confirmed the same day.
- **Impact:** no result, classification, severity word, latent label, owner, status or count changes on the answer. For A14-03 and A14-04 the record is an ISSUE on either reading.
- **Owner:** Rama answers; Claude records.
- **Next action:** carried by this record as unresolved, and into Phase 2, where Rama prefers to answer the historical questions of all topics together; each changes only by a later decision of Rama's, recorded in the Decision Register (D-13), and any effect of a later answer on a record is settled after ChatGPT's review.

@@T_OIR@@

**One Phase 2 consideration for each question** (ChatGPT's suggestion, quoted word for word from the register; CARRIED FORWARD, NOT APPROVED; it is no answer to the question about the old system and no design decision):

@@T_QCONS@@

**Not A14's entries:** the 15 entries of earlier topics whose Owner field names A14 (section 15.1) stay as they are; they are not asked again here.

## 20. Treatments OPEN

None. Rama chose no T3 for A14: all 42 treatments are agreed (T1), so every open item of A14 in the Open Issues Register is in section 19. The eleven unresolved conflicts without a question stand with findings whose treatment is agreed; whether they get entries of their own is R-1 (sections 13 and 22.1).

## 21. UNKNOWN items carried forward

- **The five UNKNOWN / NOT ESTABLISHED records:** DV-10, WT-14, OW-10, JN-10 and TE-10 (section 12). They are in the Audit Findings Register, without treatment, and stay on record for Phase 2.
- **The STUDY's 16 UNKNOWN items** (section 8), each held by these five records.
- They could be settled only by evidence from outside the repository: the logs, alert files and unit states of the machine, the mailbox and the Telegram channel. None of the machine's evidence is known to survive, and no mailbox, channel or service was contacted. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package

Each with the evidence and the options. None is decided here.

- **P1. The 40 corrections and additions to the STUDY.** *Evidence:* section 6.2 lists them; 21 come from AUDIT 12, and 19 are further facts of the AUDIT that the STUDY does not give, gives without the condition, or leaves out in one of two statements, as this record's preparation found; 17 of the 40 (rows 1 to 13, 22, 27, 35 and 38) correct a part of a STUDY statement or give its condition. AUDIT 12 leaves them to this record. For A12, A13, A16, A17 and A20 Rama approved the same way of working (D-64, D-66, D-69, D-71 and D-73). *Options:* (a) keep the STUDY as committed; this record applies all 40, marked "[refined: ...]", and governs where the two differ, as section 1.1 and Part A already do; (b) also issue a revised STUDY, which needs another review of the document and changes no finding. *Claude's suggestion:* (a).
- **P2. Closing A14 with open items.** *Evidence:* four entries stay open (A14-01 to A14-04), five records stay UNKNOWN / NOT ESTABLISHED, and the eleven conflicts of section 13 stay unresolved with their findings. Document 05, section 11.2 allows a closure with open items when its four conditions hold (section 23.2); the second of them cannot be judged before R-1 is decided. *Options:* (a) A14 closes with these items open and visible; (b) A14 stays open until some of them are settled. *Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.
- **R-1. The eleven conflicts without a question.** *Evidence:* section 13. *Options, as put to Rama:* A, no separate entries: each conflict counts as part of the finding it stands with, stays visible as unresolved, and goes into Phase 2 with it, as Rama decided for A20's five (D-73); B, eleven OPEN entries of their own, A14-05 to A14-15, by a separate change of the registers before the package is approved. *ChatGPT's advice and Claude's suggestion:* A. Neither is Rama's answer.
- **R-2. The note in A06's approved record.** *Evidence:* section 15.2. *Options, as put to Rama:* A, add the short note at the sentence of A06's section 4.4, and one sentence in its revision history, as a change of its own with an exact diff, ChatGPT's review and Rama's approval of the commit; the note removes nothing, and no line number moves; B, leave A06's record as it is; the discrepancy then stands in this record and in the registers only. *ChatGPT's advice and Claude's suggestion:* A. Neither is Rama's answer.

### 22.2 Other points

- **The existing technical records** (section 7) are not changed. Whether a later annotation is wanted is a matter for the end of Phase 1, not for A14.
- **D-07** stays in force until Phase 1 is complete; this record opens no entry, warning or investigation on credentials.
- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's approval of the package (Document 07, section 6.3).

## 23. Closure position

The position on the date of this version, for the review and the decision. A14 is not approved and not closed.

### 23.1 The closure conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: the 8 files read in full; the nine question groups answered (STUDY 1.8) |
| The audit is complete for every area and flow in the scope | met: 97 records; every point, UNKNOWN item and inherited item disposed of (AUDIT 2, 4) |
| Every issue found is raised with Rama, with its agreed treatment or OPEN status recorded | met: 42 with the T1 treatment agreed, none OPEN; two questions and two readings OPEN (sections 14, 18, 19) |
| Study and audit are reconciled | met: section 9.3; the 40 corrections and additions applied (section 6.2) |
| Unknown and open questions are recorded | met: sections 8, 12, 13, 19 and 21 |
| ChatGPT has reviewed every file of the package | not yet: step 12 |
| Rama has approved the final document | not yet: step 13, after R-1 and R-2 are decided |
| The approved document is committed and ChatGPT has verified the commit | not yet |
| The topic status is updated | not yet: with the approval commit and the separate closure commit (D-61, clarification 5; D-74, D2) |

### 23.2 The four conditions of Document 05, section 11.2 (closing with open items)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, and Rama explicitly agrees that each unresolved one stays open | A14-01 to A14-04: answered OPEN on %%RDAY%%, with the read-back confirmed. The eleven conflicts without a question were shown on the same sheet with their findings; Rama keeps them unresolved and has not yet decided their place in the registers (R-1). The five UNKNOWN / NOT ESTABLISHED records were on the sheet the same day and stay unchanged. The closure as a whole: with Rama's decision on point P2 |
| Each is recorded OPEN in the Open Issues Register with its question, impact, evidence, owner and next action, and shown in this record | met for A14-01 to A14-04, which have their OPEN entries with these fields (section 19). Not decided for the eleven conflicts without a question: they have no entry, and whether the condition asks for one is what R-1 decides. This record does not call the condition met before that decision (sections 13 and 22.1) |
| The Topic Completion Register lists them | met: its A14 entry at `%%N%%` lists A14-01 to A14-04 as the open issues, names the eleven conflicts, and says that R-1 and R-2 are OPEN |
| Evidence and coverage are otherwise complete, and no material gap is bypassed | for ChatGPT's review. Claude's assessment: met. The 20 conflicts between sources are recorded, no side is chosen and none is hidden (section 13); the discrepancy with A06's record is shown (section 15.2). No independent helper checked the STUDY or the AUDIT (sections 2 and 9.1). What is missing is evidence from the machine, the mailbox and the channel, which the baseline does not hold (sections 8 and 21) |

## 24. Evidence index

All in this topic's folder, as committed at `%%N%%`; the hashes were computed by program from these files. The registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

@@T_HASH@@

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `%%FULL%%` |
