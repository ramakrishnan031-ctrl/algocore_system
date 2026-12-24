---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison.** The AUDIT compared what the STUDY established with the intended behaviour in the legacy sources (the headers and comments of the files, the guides, the runbooks, the practices, the system map, decision records, audits and commit messages). Every legacy source is HISTORICAL; where sources conflict, none is chosen (AUDIT 1.5, 1.6, 3).
- **Results.** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED, as in the earlier AUDITs. An item with a MATCH part and an ISSUE part counts as ISSUE. "Minor": the case changes no order, exit, close, stored status, capital figure or alert. "Latent": it needs an input, a configuration, a wiring or a machine other than the committed or documented one (AUDIT 1.6).
- **Outside sources.** Where the effect of a setting depends on a program that is not in the repository, the AUDIT read its published source or manual, for the versions of Ubuntu 24.04 (AUDIT 14.1), and marks the reading INTERPRETATION.
- **Check.** Three independent helpers (D-70, D3) checked the first version: 106 findings, 89 required and 17 minor. In four further rounds helpers compared the findings with the corrected text and read the changed text again, until the fifth round left no required point. ChatGPT's first step-7 review of 24-Dec-2026 did not pass the AUDIT, with one required point, on UN-08; Claude corrected it, and in a sixth round an independent helper had no finding on the correction and eight elsewhere, all applied (Revision 1). ChatGPT's second review of the same day passed it. AUDIT 14.2 also discloses that some searches of the helpers ran without the exclusion options or in a folder that they were not to use, with other slips; no excluded file was opened. That disclosure stands as it is written there: the process did not follow every search rule without exception.

### 9.2 Totals

From AUDIT 13.1, counted again by program for this record (step 9, check C1).

@@T_TOTALS@@

The four KNOWN DEFECT columns cover the ISSUE records (0 + 5 + 19 + 17 = 41).

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On %%DAYT%% Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only the files committed at `%%N%%`. All %%NCHK%% checks passed. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 45 record blocks and 31 MATCH rows against AUDIT 13.1: results, the eleven fields, the KNOWN DEFECT positions and the severity words, by part | agree |
| C2 | the 45 rows of AUDIT 12 and of the Audit Findings Register against the record blocks, cell by cell; its %%NREF%% "AUDIT line" references | agree |
| C3 | the 11 treatment groups: each ISSUE once; %%TSUM%%; the treatment and status cells of the rows, which never say plain "AGREED" | agree |
| C4 | the 10 Open Issues Register entries: the fields of Document 05, section 11.2; the five questions and the five contested readings word for word; the Topic Completion Register's list and figures | agree |
| C5 | the 44 points and 19 UNKNOWN items: each disposed of, by records that exist; the five ISSUE records that no point names; the ten questions | agree |
| C6 | the items of the hand-off ledger against AUDIT 4 | agree |
| C7 | every statement, point, intent-source and record ID that is cited | exists; UN-01 was withdrawn during the check of the AUDIT and is not used (AUDIT 14.2) |
| C8 | the 18 conflicts and the intent-source rows against the records they name | agree |
| C9 | the notes of AUDIT 9 on the STUDY: statements named | exist |
| C10 | the STUDY, the AUDIT and the seven evidence files at `%%N%%` against `6984ced2` and `7b4de24b` | unchanged |
| C11 | every statement of the STUDY is cited in the AUDIT, the 14 that AUDIT 2.6 names apart | yes |
| C12 | the hand-off rows of AUDIT 10 against the Owner fields of the records | agree; in %%NPAIR%% pairs the topic stands in the table although the Owner field does not name it, as the introduction of AUDIT 10 explains |
| C13 | the %%NLINE%% line references of the 76 records | lie inside the baseline files |

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6, applied by AUDIT 1.6). An item is a KNOWN DEFECT only when all four conditions hold: (a) the code has a mechanism for the case; (b) that mechanism fails for certain whenever the case occurs; (c) the code or a source says it handles the case, and the case can arise under the documented set-up; (d) the outcome contradicts every source found.

**Given: none.**

### 10.1 Contested: 5, none given, all OPEN

Each would be a KNOWN DEFECT on one reading of the rule and is not one on the other. Rama left all five readings OPEN, so none is chosen here, and the treatments do not settle them (Open Issues Register A17-06 to A17-10). All five are ISSUEs on either reading.

@@T_KDCONT@@

The removal of the logs is counted in A03 E-05, which keeps its result, owner and treatment; KD-1 concerns A17's record UN-06 only.

### 10.2 Considered and not given: 19; not considered: 17

Each ISSUE record states the condition that fails, or that no mechanism exists to test (AUDIT 5.2, 6.2, 7.2, 8.2). Labels that A01 to A13 and A16 gave stay with their topics.

## 11. The ISSUEs by part

All 41, with the finding, the severity text and the owner in the AUDIT's own words and the result as its record states it. The word "kept" in an owner's or a severity cell means that the earlier topic keeps the item it names. "Group" is the treatment group of section 18; "Open" is an Open Issues Register entry of A17 that bears on the record. Section numbers and cross-references inside the quoted texts are the AUDIT's.

**Three findings whose title is shorter than their text.** The title is the AUDIT's and stays unchanged; the record's own text, which the Audit Findings Register gives in full, governs:

- **DH-01** speaks of the market-hours guard. With the hook's dry-run switch at 1, which its header advises as a first step and no file sets, the second check only writes a line and the guard still refuses. That the second check, as committed, would refuse each push without the override text is A16 SD-07's finding, whose KNOWN DEFECT reading is contested and stays OPEN (A16-06).
- **DH-05:** the "unreadable files" of the title are files that git does not hand over; a workbook that the scanner cannot read stops the commit. The "renamed files" are those that are renamed in the same commit and keep at least half of their content, with git's default detection of renames; one that changes more is read.
- **SE-06:** the gate's message is neither sent nor written only when three conditions meet: the switch for Telegram is off, the shell holds the sender's two names, and the command is typed in `PROJ`. The committed switch is on, so this case is latent.

### 11.1 Part UN: the units, the installer, the log rotation and the outside monitor (8)

@@T_ISSUE_UN@@

### 11.2 Part DH: the hooks, the deploy checks and the routes (11)

@@T_ISSUE_DH@@

### 11.3 Part SE: the security controls (13)

@@T_ISSUE_SE@@

### 11.4 Part DD: the packages, the environment names, the guide and the clock (9)

@@T_ISSUE_DD@@

### 11.5 The 31 MATCH records

They stay in the AUDIT and are not entered in the Audit Findings Register: UN-30 to UN-37 (AUDIT 5.3), DH-30 to DH-36 (6.3), SE-30 to SE-41 (7.3) and DD-30 to DD-33 (8.3).

## 12. The UNKNOWN / NOT ESTABLISHED records

Four records rest on facts that no surviving evidence settles. None receives a treatment (Audit Findings Register, A17 section).

@@T_UNKREC@@

## 13. Conflicts between the intent sources

The AUDIT recorded 18 conflicts and resolved none (intent-sources file, section 3). Three bear on a question to Rama: IC-07 and IC-08 on Q-02, and IC-17 on Q-05. In the others the record named in the last column states what the files do and which source they follow, without choosing one.

@@T_IC@@

## 14. The questions about intent

The AUDIT's five questions (AUDIT 11.1), put to Rama with their wording unchanged. Rama left all five OPEN on %%RDAY%%; no choice, wish or legacy intent is inferred.

@@T_Q@@

## 15. Cross-topic handoffs

### 15.1 The inherited items

A01 to A13, A16 and the Open Issues Register handed items to A17. The ledger lists them in groups that overlap, so no total is given (D-70, A2). The AUDIT gives each a disposition for A17's side: A, a result of its own (AUDIT 4.1); R, the A17 record that concerns the same file (AUDIT 4.2); C, no result here (AUDIT 4.3). Each item keeps its own topic's ID, owner, classification, status and treatment (Document 05, section 5; D-13).

@@T_INH@@

Read beside these: the 19 MATCH records of earlier AUDITs whose row names A17 (ledger, section 5), the 36 further records that name a file or a subject of A17 (5.1), and the six register entries on a shared subject whose Owner field does not name A17 (3.1). None changes its status.

20 entries of the Open Issues Register that earlier topics raised touch A17's subject; AUDIT 11.3 names each, most with the A17 record beside it. They are not asked again.

### 15.2 What A17 records for other topics

AUDIT 10, by topic. The row names what the owner may examine; it changes no record of that topic, and no file changes its owner.

@@T_HANDOFF@@

The operator documents other than `DEPLOYMENT.md` belong to no topic (index rule 11); synthesis item S3 collects them.

**Boundaries that stay as they are.** The removal of the logs stays counted in A03 E-05 (section 10.1). The second start after code 5 stays in A01 C4 and A04 TT-15; A17 has the MATCH row UN-37 and, for the unit's comment, UN-09. The crontab part of the hook that is not installed by default stays with A16 SD-07 and its contested reading A16-06. The database and its refusal of an older version stay with A03, the delivery of messages with A14, the evening check, the control tower, the dashboard and the page `/health` with A15, and the network path of the webhook with A06.

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (23-Dec-2026, D-70):** A17 after A16, in the order of D-67; A16's working method for A17; up to three helpers at a time on Opus 5.6 at max effort for the checks, on the condition that nothing is lost in data or quality; the reading of A17's scope, the inherited items, the security limits and the topic folder.
- **The STUDY and the AUDIT (24-Dec-2026):** committed as DRAFT after ChatGPT's reviews, each commit on Rama's approval (Topic Completion Register, entry A17).
- **The issue discussion (24-Dec-2026; step 8, D-70 M4):** one combined issue sheet in three parts, one line per finding, in 11 groups, reviewed by ChatGPT before Rama answered, with no answer preselected. %%ANSWERS%% The registers hold the result, committed at `%%N%%`, which ChatGPT verified (PUSH VERIFIED). The sheet, the reviews and the read-back are not kept (D-17).

## 17. Rama's statements about the legacy system

- **On what was meant: none was given for A17.** The five questions and the five readings were answered OPEN. With the answer Rama showed what Rama had written to ChatGPT the same day: "What I want is need to solve all the open to things in phase-2 untill that accumulate it". This agrees with the preference recorded with A13's answers: "I prefer to answer the historical questions across A01 to A20 together during Phase 2, when the full system context is available." (Audit Findings Register, A13 section). No legacy intent, event or preference is inferred from these answers.
- **On the machine:** on 24-Dec-2026 Rama said in the Claude chat that the old machine was deleted about three months ago. This agrees with Rama's report of 05-Oct-2026 (Document 06, section 4.2; section 1.2 above) and changes no result.
- **Statements that legacy files attribute to Rama** are HISTORICAL legacy texts, not decisions of this project.

## 18. The treatments

Rama's choices of %%RDAY%%, by group (Audit Findings Register, "A17 treatment decisions", which governs):

%%TLIST%%

**What T1 means for A17.** In the register's words: "agree to carry the finding forward as a Phase 2 input for examination and resolution; this is agreement to the treatment only and does not finally accept the underlying finding or its interpretation". The status of the 41 rows is therefore "T1 AGREED — CARRIED FORWARD TO PHASE 2". All 41 findings have the T1 treatment AGREED: they are carried forward as Phase 2 inputs for examination and resolution. This does not mean that the underlying findings, interpretations or proposed future-system treatments are finally accepted or approved.

T1 records an input to the Phase 2 proposal only. It is no V2 design decision, changes no legacy finding and makes no legacy behaviour a requirement of the new system. A treatment applies to a record's ISSUE part only, and it answers no question and no contested reading.

**The considerations.** With each group goes one consideration, ChatGPT's recommendation, quoted word for word from the register. Each is CARRIED FORWARD, NOT APPROVED: a Phase 2 consideration only, which authorises no work.

@@T_GROUPS@@

---

## Part D — Unresolved items

## 19. The open items: A17-01 to A17-10

Each entry of the Open Issues Register that A17 raised, with the fields that Document 05, section 11.2 asks for. The register holds the full text and governs. These parts are the same for all ten:

- **Raised with Rama:** 24-Dec-2026, on the combined issue sheet; Rama answered OPEN; the read-back was confirmed on %%RDAY%%.
- **Impact:** no result, classification, severity word, latent label, owner, status or count changes on the answer. For A17-06 to A17-10 the record is an ISSUE on either reading.
- **Owner:** Rama answers; Claude records.
- **Next action:** carried by this record as unresolved, and into Phase 2, where Rama prefers to answer the historical questions of all topics together; each changes only by a later decision of Rama's, recorded in the Decision Register (D-13), and any effect of a later answer on a record is settled after ChatGPT's review.

@@T_OIR@@

**One Phase 2 consideration for each question** (ChatGPT's suggestion, quoted word for word from the register; CARRIED FORWARD, NOT APPROVED; it is no answer to the question about the old system and no design decision):

@@T_QCONS@@

**Not A17's entries:** the open entries of earlier topics that touch A17's subject (AUDIT 11.3) stay as they are; they are not asked again here (section 15.1).

## 20. Treatments OPEN

None. Rama chose no T3 for A17: all 41 treatments are agreed (T1), so every open item of A17 is in section 19.

## 21. UNKNOWN items carried forward

- **The four UNKNOWN / NOT ESTABLISHED records:** UN-10, DH-12, SE-13 and DD-10 (section 12). They are in the Audit Findings Register, without treatment, and stay on record for Phase 2.
- **The STUDY's 19 UNKNOWN items** (section 8), each held by these four records.
- They could be settled only by evidence from the production machine: a copy of the installed files, the output of its own programs, its journal, git's own log on the server or the package list of the environment (STUDY 14). None of it is known to survive. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package

Each with the evidence and the options. None is decided here.

- **P1. The 23 corrections and additions to the STUDY.** *Evidence:* section 6.2 lists them; 15 come from AUDIT 9, and eight are further facts of the AUDIT's records that this record's preparation found; 13 of the 23 (rows 1, 3 to 10, 17 to 19 and 21) correct a part of a STUDY statement or give its condition. AUDIT 9 leaves them to this record. For A12, A13 and A16 Rama approved the same way of working (D-64, D-66 and D-69). *Options:* (a) keep the STUDY as committed; this record applies all 23, marked "[refined: ...]", and governs where the two differ, as section 1.1 and Part A already do; (b) also issue a revised STUDY, which needs another review of the document and changes no finding. *Claude's suggestion:* (a).
- **P2. Closing A17 with open items.** *Evidence:* 10 entries stay open (A17-01 to A17-10) and four records stay UNKNOWN / NOT ESTABLISHED. Document 05, section 11.2 allows a closure with open items when its four conditions hold (section 23.2). Rama answered all ten OPEN (section 17). *Options:* (a) A17 closes with these items open and visible; (b) A17 stays open until some of them are settled. *Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.

### 22.2 Other points

- **The existing technical records** (section 7) are not changed. Whether a later annotation is wanted is a matter for the end of Phase 1, not for A17.
- **D-07** stays in force until Phase 1 is complete; this record opens no entry, warning or investigation on credentials.
- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's approval of the package (Document 07, section 6.3).

## 23. Closure position

The position on the date of this version, for the review and the decision. A17 is not closed.

### 23.1 The closure conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: 31 files read in full; the ten questions answered (STUDY 1.8) |
| The audit is complete for every area and flow in the scope | met: 76 records; every point and inherited item disposed of (AUDIT 2, 4) |
| Every issue found is raised with Rama, with its agreed treatment or OPEN status recorded | met: 41 with the T1 treatment agreed, none OPEN; five questions and five readings OPEN (sections 14, 18, 19) |
| Study and audit are reconciled | met: section 9.3; the 23 corrections and additions applied (section 6.2) |
| Unknown and open questions are recorded | met: sections 8, 12, 19 and 21 |
| ChatGPT has reviewed every file of the package | not yet complete: step 12. The first version was reviewed on 24-Dec-2026 and not passed on one point of this record (M5-01); the nine other files passed. Revision 1 corrects the point and goes back for the review |
| Rama has approved the final document | not yet: step 13 |
| The approved document is committed and ChatGPT has verified the commit | not yet |
| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5; D-70, D2) |

### 23.2 The four conditions of Document 05, section 11.2 (closing with open items)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, and Rama explicitly agrees that each unresolved one stays open | A17-01 to A17-10: answered OPEN on %%RDAY%%, with the read-back confirmed. The four UNKNOWN / NOT ESTABLISHED records were on the sheet the same day and stay unchanged. The closure as a whole: with Rama's decision on point P2 |
| Each is recorded OPEN in the Open Issues Register with its question, impact, evidence, owner and next action, and shown in this record | met: section 19 |
| The Topic Completion Register lists them | met: its A17 entry at `%%N%%` |
| Evidence and coverage are otherwise complete, and no material gap is bypassed | For ChatGPT's review of the package. Claude's assessment: met. The 18 conflicts between sources are recorded and none is hidden (section 13). What is missing is evidence from the production machine, which is not known to survive (sections 8 and 21) |

## 24. Evidence index

All in this topic's folder, as committed at `%%N%%`; the hashes were computed by program from these files. The registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

@@T_HASH@@

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `%%FULL%%` |
