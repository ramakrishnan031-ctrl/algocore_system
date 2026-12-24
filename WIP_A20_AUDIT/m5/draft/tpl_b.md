---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison.** The AUDIT compared what the STUDY established with the intended behaviour in the legacy sources (the headers and comments of the files, the messages of the commits that built and changed the package, the guides, the runbooks, the map of the system, audit notes, designs and lists, and the tests as stated expectations). Every legacy source is HISTORICAL; where sources conflict, none is chosen (AUDIT 1.5, 1.6, 3).
- **Results.** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED, as in the earlier AUDITs. An item with a MATCH part and an ISSUE part counts as ISSUE. "Minor": the case changes no order, exit, close, stored status, capital figure or alert; for A20 the stored status is the result of a phase and of the day, and an alert is a message of the pre-flight. "Latent": it needs an input, a configuration, a wiring or a machine other than the committed or documented one (AUDIT 1.6).
- **No run.** No legacy code was run. Two small tests of the database library alone, with files of Claude's own, support NT-02 (AUDIT 1.5).
- **Check.** No independent helper checked the AUDIT: Rama named none ("None, Claude checks it alone"; D-72, D3). Claude read it against the code and the sources in three separate passes after the first assembled text; the text of 34 of its then 62 records changed, and no result did. ChatGPT's first step-7 review of 24-Dec-2026 did not pass it, with three required points, on CH-05, CH-06 and CH-07, and preferred a MATCH for FX-03. Revision 1 made CH-05 and FX-03 the MATCH rows CH-46 and FX-35, narrowed CH-06 and CH-07, and moved what no row looks at, and no source asks for, into a section without a result (AUDIT 7.6, 15.1). ChatGPT's fresh review of the same day passed it. The AUDIT says itself that a check by the writer finds fewer errors than one by a second reader; that limit stands.

### 9.2 Totals

From AUDIT 14.1, counted again by program for this record (step 9, check C1).

@@T_TOTALS@@

The four KNOWN DEFECT columns cover the ISSUE records (0 + 1 + 16 + 2 = 19).

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On %%DAYT%% Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only the files committed at `%%N%%`. All %%NCHK%% checks passed. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 22 record blocks and 42 MATCH rows against AUDIT 14.1: results, the eleven fields, the KNOWN DEFECT positions and the severity words, by part | agree |
| C2 | the 22 rows of AUDIT 13 and of the Audit Findings Register against the record blocks, cell by cell; its %%NREF%% "AUDIT line" references | agree |
| C3 | the 6 treatment groups: each ISSUE once; %%TSUM%%; the treatment and status cells of the rows, which never say plain "AGREED"; the Topic Completion Register's account of them | agree |
| C4 | the 4 Open Issues Register entries: the fields of Document 05, section 11.2; the three questions and the contested reading word for word; the Topic Completion Register's list and figures | agree |
| C5 | the 25 points and nine UNKNOWN items: each disposed of, by records that exist or by a section of the AUDIT; the two ISSUE records that no point names; the twelve questions; the 64 rows of checks, each once | agree |
| C6 | the items of the hand-off ledger against AUDIT 4 | agree |
| C7 | every statement, point, intent-source and record ID that is cited | exists; CH-05 and FX-03 are not used any more (AUDIT 1.7) |
| C8 | the nine conflicts and the intent-source rows against the records they name; the five conflicts without a question, in the AUDIT and in the register | agree |
| C9 | the notes of AUDIT 10 on the STUDY: statements and records named | exist |
| C10 | the STUDY, the AUDIT and the six evidence files at `%%N%%` against `10ee3054` and `2a64280b` | unchanged |
| C11 | every statement of the STUDY is cited in the AUDIT, the two that AUDIT 2.8 names apart | yes |
| C12 | the hand-off rows of AUDIT 11 against the Owner fields of the records | agree; in %%NPAIR%% pairs the topic stands in the table although the Owner field does not name it, as the introduction of AUDIT 11 explains; in %%NBACK%% the Owner field names a topic whose row does not list the record (section 15.2) |
| C13 | the %%NLINE%% line references of the 64 records | lie inside the baseline files |

One more check read the versions of the four registers from the files (section 24).

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6, applied by AUDIT 1.6). An item is a KNOWN DEFECT only when all four conditions hold: (a) the code has a mechanism for the case; (b) that mechanism fails for certain whenever the case occurs; (c) the code or a source says it handles the case, and the case can arise under the documented set-up; (d) the outcome contradicts every source found.

**Given: none.**

### 10.1 Contested: 1, not given, OPEN

It would be a KNOWN DEFECT on one reading of its source and is not one on the other. Rama left the reading OPEN ("Do not choose Reading 1 or Reading 2. Keep the label disputed and unresolved."), so none is chosen here, and the treatment does not settle it (Open Issues Register A20-04). TR-01 is an ISSUE on either reading.

@@T_KDCONT@@

What the briefing does with the result file is counted in A16 CW-05, and two phases that write at the same time in A03 G-06; both keep their results, owners and treatments. KD-1 concerns A20's record TR-01 only.

### 10.2 Considered and not given: 16; not considered: 2

Each ISSUE record states the condition that fails; for LG-03 and LG-04 the rule was not applied, as their records say (AUDIT 5.2, 6.2, 7.2, 8.2, 9.2). Labels that A01 to A13, A16 and A17 gave stay with their topics.

## 11. The ISSUEs by part

All 19, with the finding, the severity text and the owner in the AUDIT's own words and the result as its record states it. A finding says what the committed files are written to do, or what a text says; none of them establishes that the case occurred on the production machine (sections 1.2 and 12). The word "kept" in an owner's or a severity cell means that the earlier topic keeps the item it names. "Group" is the treatment group of section 18; "Open" is an Open Issues Register entry of A20 that bears on the record. Section numbers and cross-references inside the quoted texts are the AUDIT's.

### 11.1 Part TR: the trust in the readiness result (3)

@@T_ISSUE_TR@@

### 11.2 Part NT: what is hidden or not notified (2)

@@T_ISSUE_NT@@

### 11.3 Part CH: what the checks test (8)

@@T_ISSUE_CH@@

### 11.4 Part FX: repairs (2)

@@T_ISSUE_FX@@

### 11.5 Part LG: logs, declared times, texts and the predecessor (4)

@@T_ISSUE_LG@@

### 11.6 The 42 MATCH records, and the observations without a result

The MATCH records stay in the AUDIT and are not entered in the Audit Findings Register: TR-30 to TR-36 (AUDIT 5.3), NT-30 to NT-35 (6.3), CH-30 to CH-48 (7.3), FX-30 to FX-35 (8.3) and LG-30 to LG-33 (9.3).

AUDIT 7.6 lists ten things that no row looks at and that no source found asks the pre-flight for; one note recommends one of them. They are no findings, stand in no count and have no register entry. Each stays with the earlier record or the topic that the AUDIT names there.

## 12. The UNKNOWN / NOT ESTABLISHED records

Three records rest on facts that no surviving evidence settles. None receives a treatment (Audit Findings Register, A20 section).

@@T_UNKREC@@

## 13. Conflicts between the intent sources

The AUDIT recorded nine conflicts and resolved none (AUDIT 12.3; intent-sources file, section 3). IC-01 carries the contested reading KD-1; IC-04, IC-05 and IC-07 carry the questions Q-02, Q-03 and Q-01. The other five, IC-02, IC-03, IC-06, IC-08 and IC-09, have no question of their own. They were shown to Rama with their findings, and Rama's answer was: "Keep IC-02, IC-03, IC-06, IC-08 and IC-09 unresolved as stated in the sheet. Do not create separate Open Issues Register entries for these conflicts." So they stand here, unresolved, with their records; no side is chosen in any of the nine.

@@T_IC@@

**The five conflicts and the closing rule (Document 05, sections 11.2 and 11.3).** The rule asks for an OPEN entry in the Open Issues Register for each unresolved issue. By Rama's direction of 24-Dec-2026 (section 16) these five are not separate unresolved issues for that rule, for these reasons:

- Each belongs to one finding: IC-02 to TR-02 (G1), IC-03 to TR-03 (G1), IC-06 to CH-07 (G4), IC-08 to FX-01 (G6) and IC-09 to LG-03 (G6). The finding is the issue. It was raised with Rama, its T1 treatment is agreed, and it goes into Phase 2 with the conflict recorded in it.
- The conflict has no question and no treatment of its own. The AUDIT's words "stay open for Rama without a question of their own" (12.3) say that no side is chosen; they put no question, and the issue sheet asked none.
- They stay visible and traceable by number: in this section, in AUDIT 12.3 and the record of each finding, in the Audit Findings Register (the A20 section and the row of each finding), in the introduction of the A20 section of the Open Issues Register, and in the A20 entry of the Topic Completion Register.
- Rama approved the closure of A12, A13, A16 and A17 with conflicts in the same position (D-64, D-66, D-69 and D-71): 73 of their 91 recorded conflicts bear on no question to Rama; they stand in section 13 of those records, and no entry of the Open Issues Register was made for them.

The direction resolves none of the five. What the old sources meant stays unresolved, and neither the T1 treatment nor this direction answers it. The four conflicts that carry a question or a reading have it OPEN in the register (A20-01 to A20-04).

## 14. The questions about intent

The AUDIT's three questions (AUDIT 12.1), put to Rama with their wording unchanged. Rama left all three OPEN on %%RDAY%%; no choice, wish or legacy intent is inferred.

@@T_Q@@

## 15. Cross-topic handoffs

### 15.1 The inherited items

The approved records of earlier topics and the Open Issues Register handed items to A20. The ledger lists them in groups that overlap, so no grand total is given (D-72, A2). The AUDIT gives each a disposition for A20's side: A, a result of its own (AUDIT 4.1); R, the A20 record that concerns the same code (AUDIT 4.2); C, no result here (AUDIT 4.4). Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13).

@@T_INH@@

- **The ten register entries** (ledger, section 3): A01-15, A01-22, A03-10, A03-11, A03-17, A04-11, A04-13, A04-28, A05-23 and A06-10. AUDIT 4.3 says for each what A20's files do and names the A20 record beside it; A06-10 has none. They were not asked again, and each stays under its topic with its status unchanged.
- **Read beside these:** the 19 MATCH records of earlier AUDITs that describe A20's code (ledger, section 5; AUDIT 4.5). None is contradicted, and none changes its status.

### 15.2 What A20 records for other topics

AUDIT 11, by topic. The row names what the owner may examine; it changes no record of that topic, and no file changes its owner.

@@T_HANDOFF@@

The Owner field of a record governs (section 11). It names a further topic that the table does not show beside that record in these cases: %%BACK%%. No owner changes by this note.

The operator documents of the legacy project belong to no topic (index rule 11); synthesis item S3 collects them.

**Boundaries that stay as they are.** What the briefing does with the result file stays with A16 CW-05; two phases that write at the same time with A03 G-06; the records that are dropped from the log with A03 G-25; the tables that the dashboard reads and nobody writes with A03 H-15; the row on the receiver's queue, which can never warn, with A06 WD-13. What a check looks at stays with its topic, as section 5 names it.

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (24-Dec-2026, D-72):** A20 after A17, in the order of D-67; A17's working method; no helper unless Rama names the number for a check. Rama had first chosen three helpers and withdrew them the same day, before the entry was committed; for the check of the STUDY and again of the AUDIT Rama named none.
- **The STUDY and the AUDIT (24-Dec-2026):** committed as DRAFT after ChatGPT's reviews, each commit on Rama's approval (Topic Completion Register, entry A20).
- **The issue discussion (24-Dec-2026; step 8, D-72 M4):** one combined issue sheet in two parts, one line per finding, in 6 groups, reviewed by ChatGPT before Rama answered, with no answer preselected. %%ANSWERS%% The registers hold the result, committed at `%%N%%`, which ChatGPT verified (PUSH VERIFIED). The sheet, the reviews, the answers and the read-back are not kept (D-17).
- **The direction on the closing rule (24-Dec-2026, after ChatGPT's step-12 review of the first version of this record).** The review asked for Rama's direction on whether the five conflicts without a question need OPEN entries of their own under Document 05, sections 11.2 and 11.3. Claude put both readings to Rama in the Claude chat, with what each would mean, and recommended the first, "No separate entries, as you said before", with this meaning beside it: "They count as part of their findings, which have your T1, not as separate issues. They stay shown as unresolved." Rama answered there: "OPTION A — NO SEPARATE ENTRIES", and showed ChatGPT's advice for the same option with the answer. It confirms Rama's earlier answer (section 13) and changes no rule of Document 05. It is to be recorded in the Decision Register with the entry on the package. The review itself is not kept (D-17).

## 17. Rama's statements about the legacy system

- **On what was meant: none was given for A20.** The three questions and the contested reading were answered OPEN: "I prefer to consider and answer these A01–A20 legacy questions together in Phase 2. Do not infer or select an answer for any of them now. Keep each question OPEN." This agrees with the preference recorded with A13's answers: "I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available." (Audit Findings Register, A13 section). No legacy intent, event or preference is inferred from these answers.
- **On the five conflicts without a question:** no statement on what was meant; Rama asked that they stay unresolved, without entries of their own (sections 13 and 16).
- **Statements that legacy files attribute to Rama** are HISTORICAL legacy texts, not decisions of this project (intent-sources file, section 4).

## 18. The treatments

Rama's choices of %%RDAY%%, by group (Audit Findings Register, "A20 treatment decisions", which governs):

%%TLIST%%

**What T1 means for A20.** In the register's words: "agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation". In Rama's own words, read back and confirmed: "This is a treatment decision only. It does not mean that I have finally accepted every finding or its interpretation, and it does not approve a V2 design or make any recommendation an implementation requirement." The status of the 19 rows is therefore "T1 AGREED — CARRIED FORWARD TO PHASE 2". All 19 findings have the T1 treatment AGREED: they are carried forward as Phase 2 inputs for examination and resolution. This does not mean that the underlying findings, interpretations or proposed future-system treatments are finally accepted or approved.

T1 records an input to the Phase 2 proposal only. It is no V2 design decision, changes no legacy finding and makes no legacy behaviour a requirement of the new system. A treatment applies to a record's ISSUE part only, and it answers no question and no contested reading.

**The considerations.** With each group goes one consideration, ChatGPT's recommendation, quoted word for word from the register. Rama accepted them as inputs for consideration only: "They are NOT approved requirements, final architecture, or permission to begin design or development during Phase 1." Each is CARRIED FORWARD, NOT APPROVED, and authorises no work.

@@T_GROUPS@@

---

## Part D — Unresolved items

## 19. The open items: A20-01 to A20-04

Each entry of the Open Issues Register that A20 raised, with the fields that Document 05, section 11.2 asks for. The register holds the full text and governs. These parts are the same for all four:

- **Raised with Rama:** 24-Dec-2026, on the combined issue sheet; Rama answered OPEN; the read-back was confirmed on %%RDAY%%.
- **Impact:** no result, classification, severity word, latent label, owner, status or count changes on the answer. For A20-04 the record is an ISSUE on either reading.
- **Owner:** Rama answers; Claude records.
- **Next action:** carried by this record as unresolved, and into Phase 2, where Rama prefers to answer the historical questions of all topics together; each changes only by a later decision of Rama's, recorded in the Decision Register (D-13), and any effect of a later answer on a record is settled after ChatGPT's review.

@@T_OIR@@

**One Phase 2 consideration for each question** (ChatGPT's suggestion, quoted word for word from the register; CARRIED FORWARD, NOT APPROVED; it is no answer to the question about the old system and no design decision):

@@T_QCONS@@

**Not A20's entries:** the ten entries of earlier topics whose Owner field names A20 (section 15.1), and A03-04 to A03-06 as far as A03's records on the database rest on them (AUDIT 12.4), stay as they are; they are not asked again here.

## 20. Treatments OPEN

None. Rama chose no T3 for A20: all 19 treatments are agreed (T1), so every open item of A20 is in section 19. The five unresolved conflicts without a question belong to findings whose treatment is agreed; they are in section 13.

## 21. UNKNOWN items carried forward

- **The three UNKNOWN / NOT ESTABLISHED records:** NT-03, CH-10 and FX-04 (section 12). They are in the Audit Findings Register, without treatment, and stay on record for Phase 2.
- **The STUDY's nine UNKNOWN items** (section 8), each held by these three records.
- They could be settled only by evidence from the production machine: the logs, markers, result files and lines of the repairs of real mornings, the installed table and units, or the packages and stored values of the machine. None of it is known to survive. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package

Each with the evidence and the options. None is decided here.

- **P1. The 32 corrections and additions to the STUDY.** *Evidence:* section 6.2 lists them; 19 come from AUDIT 10, and 13 are further facts of the AUDIT that the STUDY does not give, gives without the condition, or leaves out in one of two statements, as this record's preparation found; 16 of the 32 (rows 1 to 11, 20, 22, 25, 28 and 30) correct a part of a STUDY statement or give its condition. AUDIT 10 leaves them to this record. For A12, A13, A16 and A17 Rama approved the same way of working (D-64, D-66, D-69 and D-71). *Options:* (a) keep the STUDY as committed; this record applies all 32, marked "[refined: ...]", and governs where the two differ, as section 1.1 and Part A already do; (b) also issue a revised STUDY, which needs another review of the document and changes no finding. *Claude's suggestion:* (a).
- **P2. Closing A20 with open items.** *Evidence:* four entries stay open (A20-01 to A20-04), three records stay UNKNOWN / NOT ESTABLISHED, and five conflicts between sources stay unresolved with their findings; by Rama's direction these five are not separate issues that need an entry (section 13). Document 05, section 11.2 allows a closure with open items when its four conditions hold (section 23.2). *Options:* (a) A20 closes with these items open and visible; (b) A20 stays open until some of them are settled. *Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.

### 22.2 Other points

- **The existing technical records** (section 7) are not changed. Whether a later annotation is wanted is a matter for the end of Phase 1, not for A20.
- **D-07** stays in force until Phase 1 is complete; this record opens no entry, warning or investigation on credentials.
- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's approval of the package (Document 07, section 6.3).

## 23. Closure position

The position on the date of this version, for the review and the decision. A20 is not approved and not closed.

### 23.1 The closure conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: 21 files read in full; the twelve questions answered (STUDY 1.8) |
| The audit is complete for every area and flow in the scope | met: 64 records; every point, row of checks and inherited item disposed of (AUDIT 2, 4) |
| Every issue found is raised with Rama, with its agreed treatment or OPEN status recorded | met: 19 with the T1 treatment agreed, none OPEN; three questions and one reading OPEN (sections 14, 18, 19) |
| Study and audit are reconciled | met: section 9.3; the 32 corrections and additions applied (section 6.2) |
| Unknown and open questions are recorded | met: sections 8, 12, 13, 19 and 21 |
| ChatGPT has reviewed every file of the package | the review of 24-Dec-2026 covered all nine files and passed the other eight; this record did not pass, on one point, which Revision 1 corrects. Not yet: the focused review of Revision 1 (step 12) |
| Rama has approved the final document | not yet: step 13 |
| The approved document is committed and ChatGPT has verified the commit | not yet |
| The topic status is updated | not yet: with the approval commit and the separate closure commit (D-61, clarification 5; D-72, D2) |

### 23.2 The four conditions of Document 05, section 11.2 (closing with open items)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, and Rama explicitly agrees that each unresolved one stays open | A20-01 to A20-04: answered OPEN on %%RDAY%%, with the read-back confirmed. These four are A20's unresolved issues. The five conflicts without a question were shown with their findings on the same sheet, and Rama asked that they stay unresolved; by Rama's direction they are not separate unresolved issues for these conditions (section 13). The three UNKNOWN / NOT ESTABLISHED records were on the sheet the same day and stay unchanged. The closure as a whole: with Rama's decision on point P2 |
| Each is recorded OPEN in the Open Issues Register with its question, impact, evidence, owner and next action, and shown in this record | met: each of the four unresolved issues, A20-01 to A20-04, has its OPEN entry with these fields (section 19). The condition asks for no entries for the five conflicts without a question, because they are not separate issues on which something is to be asked, decided or done. They are historical texts that disagree, and each is attached to one finding: IC-02 to TR-02, IC-03 to TR-03, IC-06 to CH-07, IC-08 to FX-01 and IC-09 to LG-03. The finding is the issue: it was raised with Rama, its T1 treatment is agreed, and it goes into Phase 2 with its conflict. An entry for the conflict would repeat it. Rama asked for no separate entries when answering the issue sheet, and confirmed it on 24-Dec-2026 for this condition (section 16). All five stay unresolved and visible; section 13 gives the reasons and the places |
| The Topic Completion Register lists them | met: its A20 entry at `%%N%%` lists A20-01 to A20-04 as the open issues, and names the five conflicts |
| Evidence and coverage are otherwise complete, and no material gap is bypassed | ChatGPT's review of 24-Dec-2026 passed the STUDY, the AUDIT and the six evidence files. Claude's assessment: met. The nine conflicts between sources are recorded, no side is chosen and none is hidden (section 13). No independent helper checked the STUDY or the AUDIT (sections 2 and 9.1). What is missing is evidence from the production machine, which is not known to survive (sections 8 and 21) |

## 24. Evidence index

All in this topic's folder, as committed at `%%N%%`; the hashes were computed by program from these files. The registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

@@T_HASH@@

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `%%FULL%%` |
