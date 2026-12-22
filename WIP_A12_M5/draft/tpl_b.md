
---

## Part B — Audit conclusions

## 9. Method and totals

### 9.1 How the AUDIT was made

- **Comparison.** The AUDIT compared what the STUDY established with the intended behaviour in the legacy sources (docstrings and comments, configuration, module instructions, locked decisions, design notes, runbooks) and, for the broker's rules, the broker's current pages. Every legacy source is HISTORICAL; where sources conflict, none is chosen (AUDIT 1.5, 1.6, 3).
- **Results.** MATCH, ISSUE or UNKNOWN / NOT ESTABLISHED, as in the A01 to A11 AUDITs. An item with a MATCH part and an ISSUE part counts as ISSUE. "Minor": the case changes no order, exit, close, stored status or capital figure and no alert. "Latent": it needs an input, a setting or a wiring other than the committed ones, or a server answer whose form is not established (AUDIT 1.6).
- **Check.** One helper read the first version against the baseline (149 findings); Rama stopped it before its closing part because of the delay, and two further helpers verified its findings on AUDIT sections 5 to 8, with 12 further points; Claude verified the other 29. All 161 points were accepted and applied (AUDIT 15.2; D-63). ChatGPT's step-7 review passed Revision 2 on 22-Dec-2026.

### 9.2 Totals

From AUDIT 14, counted again by program for this record (step 9, check C1).

@@T_TOTALS@@

The four KNOWN DEFECT columns cover the ISSUE records (4 + 9 + 59 + 20 = 92).

### 9.3 Step 9: the reconciliation checks

Document 04, section 4, step 9. On 22-Dec-2026 Claude checked by program that the STUDY, the AUDIT, their evidence files and the registers agree, reading only the files committed at `6a25b997`. All 44 checks passed; no difference was found. The scripts are working material (D-17).

| Check | What was compared | Result |
|---|---|---|
| C1 | the 97 record blocks and 54 MATCH rows against AUDIT 14: results, the eleven fields, the KNOWN DEFECT positions and the severity words, by part | agree |
| C2 | the 97 rows of AUDIT 12 and of the Audit Findings Register against the record blocks, cell by cell; every "AUDIT line" reference | agree |
| C3 | the 14 treatment groups: each ISSUE once; T1 87 and T2 5; the treatment and status cells of the rows | agree |
| C4 | the 15 Open Issues Register entries: the fields of Document 05, section 11.2; the five questions word for word; the nine contested readings; the Topic Completion Register's list | agree |
| C5 | the 72 points and 25 UNKNOWN items: each disposed of, by records that exist, with the records' results | agree |
| C6 | the 148 inherited items (6 + 80 + 33 + 29) against the handoff ledger | agree |
| C7 | every statement, point, intent-source, conflict and record ID that is cited | exists |
| C8 | the 28 conflicts against the records they name, and the eight left to Rama against Q-01 to Q-05 | agree |
| C9 | the 29 STUDY corrections: records and statements named | exist |
| C10 | the SHA-256 of the STUDY and its five evidence files against AUDIT 16.1 | agree |
| C11 | every EM, RC and SN statement is cited in the AUDIT | yes |
| C12 | the eleven handoff rows of AUDIT 10: records named | exist |
| C13 | the 947 line references of the 151 records | lie inside the baseline files |

The quotations of the intent-sources file were checked again the same day: all 183 rows give their quoted text at the baseline lines named.

## 10. KNOWN DEFECTs

**The rule** (the A01 AUDIT's, section 1.6, applied by AUDIT 1.6). An item is a KNOWN DEFECT only when all four conditions hold: (a) the code has a mechanism for the case; (b) that mechanism fails for certain whenever the case occurs; (c) the code or a source says it handles the case, and the case can arise; (d) the outcome contradicts every intent source found.

### 10.1 Given: 4 (provisional)

@@T_KDGIVEN@@

Rama agreed on 22-Dec-2026 that these four keep the label the AUDIT gives (KD-0; Audit Findings Register, A12 section). That agreement changes no result, count or classification. The register leaves the word "provisional" to this record: section 22.1, point P2. Whether any of the four occurred in production is UNKNOWN / NOT ESTABLISHED.

### 10.2 Contested: 9, none given, all OPEN

Each would be a KNOWN DEFECT on one reading of the rule and is not one on the reading that the AUDIT applies. Rama left all nine readings OPEN, so none is chosen here, and the T1 treatments do not settle them (Open Issues Register A12-06 to A12-14). All nine are ISSUEs on either reading. The total is therefore 4 given, and at most 13.

@@T_KDCONT@@

### 10.3 Considered and not given: 59; not considered: 20

Each ISSUE record states the condition that fails, or that no mechanism exists to test (AUDIT 5.3, 6.3, 7.3, 8.3).

## 11. The ISSUEs by part

All 92, with the finding and the severity text in the AUDIT's own words and the result as its record states it. "Group" is the treatment group of section 18; "Open" is an Open Issues Register entry that bears on the record. Section numbers and cross-references inside the quoted texts are the AUDIT's.

### 11.1 Part AM: the MIS square-off, its timing and the blocklist (14)

@@T_ISSUE_AM@@

### 11.2 Part EQ: the end-of-day square-off (28)

@@T_ISSUE_EQ@@

### 11.3 Part AR: the order reconciler and the closure classification (36)

@@T_ISSUE_AR@@

### 11.4 Part EJ: the jobs after the close, the force close and the next session (14)

@@T_ISSUE_EJ@@

### 11.5 The 54 MATCH records

They stay in the AUDIT and are not entered in the Audit Findings Register: AM-20 to AM-30 (AUDIT 5.4), EQ-30, EQ-31 and EQ-33 to EQ-46 (6.4), AR-30 to AR-41, AR-43, AR-45 and AR-52 (7.4), EJ-30 to EJ-41 (8.4).

## 12. The UNKNOWN / NOT ESTABLISHED records

Five records rest on facts that no surviving evidence settles. Rama gave no recollection for them, and none receives a treatment (Audit Findings Register, A12 section).

@@T_UNKREC@@

## 13. Conflicts between the intent sources

The AUDIT recorded 28 conflicts and resolved none (intent-sources file, section 3; AUDIT 11.3). Eight leave the intent with Rama (Q-01 to Q-05). For the others the AUDIT gives its reason: a later dated decision states what was wanted (IC-01, IC-12, IC-15, IC-20, IC-23, IC-25), the finding is the difference itself (IC-04, IC-05, IC-06, IC-13, IC-14, IC-17, IC-18, IC-19, IC-24, IC-26), or the conflict changes no trading decision (IC-09, IC-10, IC-27, IC-28).

@@T_IC@@

## 14. The questions about intent

The AUDIT's five questions (AUDIT 11.1), put to Rama with their wording unchanged. Rama left every part OPEN on 22-Dec-2026; no choice, wish or legacy intent is inferred.

@@T_Q@@

A further OPEN QUESTION, in record EJ-07, is for the broker's documentation and was not asked: whether the broker's `realised` figure is before or after charges (A12-15).

## 15. Cross-topic handoffs

### 15.1 The inherited items

A01 to A11 and the Open Issues Register handed items to A12. The AUDIT disposed of A12's side of the 148 items marked for a disposition; each item keeps its own topic's ID, classification, status and treatment (AUDIT 4; Document 05, D-13).

@@T_INH@@

Items marked "carried" or "context" in the handoff ledger (91 and 11) are carried as recorded, with the 19 Open Issues Register entries that mention A12 only in other fields (AUDIT 4.7; D-62).

### 15.2 The seven A11 leads

| Lead | Subject | A12's answer | Where |
|---|---|---|---|
| 1 | a trade left EXITING after an A11 flatten (XF-09) | re-proved; after 30 minutes the reconciler closes it or returns it to OPEN | AR-30 |
| 2 | A12's exits close no trade until CHECK1 (LC-11) | re-proved in one process; after a restart A11's rebuilt fill map can close it directly | EQ-17; EJ-11 |
| 3 | CHECK4 leaves the trade with at most a stop (LC-11) | re-proved | AR-12 |
| 4 | CHECK9's guard counts market 'EOD' rows only (LC-09) | re-proved | AR-15 |
| 5 | a delivery trade reaching target-only placement through A12 | the recovery flag is not reached at the committed wiring; G5b's path is re-proved, its occurrence UNKNOWN | AR-23; AR-17 |
| 6 | who follows the exits that A12 places (Open Issues Register A11-03) | the A12 side is recorded; the entry stays OPEN FOR RAMA under A11, unchanged and not asked again | EQ-17; EJ-11; AM-05 |
| 7 | which mechanisms acted on which days (A11-U-05) | stays UNKNOWN / NOT ESTABLISHED | HO-U01 |

### 15.3 What A12 hands to other topics

AUDIT 10, by owner. A handoff names what the owner may examine; it changes no record of that topic and is not an A12 ISSUE.

@@T_HANDOFF@@

---

## Part C — Rama's decisions

## 16. How the decisions were made

- **Opening (21-Dec-2026, D-61):** the lean sequence, the scope and boundary rules, the inherited items and the topic folder.
- **The STUDY's check (21-Dec-2026, D-62):** two helpers, split by file, instead of one; the count of mention-only entries recorded as 19, not 20.
- **The AUDIT's check (22-Dec-2026, D-63):** one helper on Rama's GO; then, on Rama's instruction, two more at a time as an added verification; the models (Opus 5.6).
- **The issue discussion (22-Dec-2026; step 8, D-61 M4):** one combined issue sheet, one line per finding, in 14 groups, reviewed by ChatGPT before Rama answered, with no answer preselected. Rama answered in the Claude chat the same day: on the treatments, "Option A", the first option of Claude's card and ChatGPT's advice; on the questions and the labels, "Agreed", sent with ChatGPT's advice to choose "Leave all five OPEN" and "Agree with the four; nine OPEN". The read-back was confirmed: "Confirmed as written". The registers hold the result, committed at `6a25b997`, which ChatGPT verified (PUSH VERIFIED). The sheet, the reviews and the read-back are not kept (D-17).

## 17. Rama's statements about the legacy system

- **None was given for A12.** The five questions were answered OPEN, and for the five UNKNOWN records Rama gave no recollection. No legacy intent, event or preference is inferred from these answers.
- **What the answers on the KNOWN DEFECT labels concern** is how this project records the findings, not what the legacy system did in production.
- **Sentences in legacy files that claim to report Rama's wishes** (for example the two opposite notes behind Q-01) are HISTORICAL legacy texts, not project decisions (intent-sources file, section 4; Open Issues Register A12-01).

## 18. The treatments

Rama's choices of 22-Dec-2026, by group (Audit Findings Register, "A12 treatment decisions", which governs):

- **T1, agreed and carried forward as a Phase 2 input:** groups TG1 to TG13, 87 findings.
- **T2, agreed and not carried forward:** group TG14, 5 findings (AM-01, AM-09, AM-11, EQ-16, AR-03).
- **T3, treatment left OPEN:** none. No finding was split out of its group.

T1 records an input to the Phase 2 proposal only. It is no V2 design decision, changes no legacy finding and makes no legacy behaviour a requirement of the new system. A treatment applies to a record's ISSUE part only, and it answers no question and no contested reading.

**The thirteen considerations.** With each T1 group goes one consideration, ChatGPT's recommendation, quoted word for word from the register. Each is CARRIED FORWARD, NOT APPROVED: a Phase 2 consideration only, which authorises no work. Where one refers to an answer of Rama's (Q-01 to Q-05), that answer is OPEN.

@@T_GROUPS@@

---

## Part D — Unresolved items

## 19. The open items: A12-01 to A12-15

Each entry of the Open Issues Register that A12 raised, with the fields that Document 05, section 11.2 asks for. The register holds the full text and governs. These parts are the same for the entries named:

- **Raised with Rama (A12-01 to A12-14):** 22-Dec-2026, on the combined issue sheet; Rama answered OPEN; read-back confirmed the same day. A12-15 was named to Rama as a question that is not asked.
- **Impact (A12-01 to A12-14):** no result, classification, severity word, owner, status or count changes on the answer. For A12-06 to A12-14 the record is an ISSUE on either reading.
- **Owner (A12-01 to A12-14):** Rama answers; Claude records.
- **Next action (A12-01 to A12-14):** carried by this record as unresolved; each changes only by a later decision of Rama's, recorded in the Decision Register (D-13), and any effect of a later answer on a record is settled after ChatGPT's review.

@@T_OIR@@

**A12-15 in full.** Impact: until it is settled, a difference between the broker's figure and the local net P&L cannot be read as an error of either. Owner: Claude, for the broker's documentation, if the new system compares the two figures (Phase 2); Rama decides any treatment. Next action: settled only from the broker's documentation or the broker's own answer; no basis is inferred.

**Not A12's entry:** A11-03 (who follows the exits that A12 places) stays OPEN FOR RAMA under A11.

## 20. Treatments OPEN

None. Every one of the 92 ISSUE findings has an agreed treatment (T1 or T2).

## 21. UNKNOWN items carried forward

- **The five UNKNOWN / NOT ESTABLISHED records:** AM-10, AM-12, EQ-22, AR-24 and EJ-13 (section 12). They are in the Audit Findings Register, without treatment. AM-10 is also the subject of question Q-02 (A12-02).
- **The STUDY's 25 UNKNOWN items** (section 8): 24 in full and SN-U02 for RPL only. Each is held by the records named in section 8, in particular those five.
- They could be settled only by runtime evidence of the legacy period, which is not known to survive, or, for the broker's rules, by the broker's own documentation of that period. No further action is open in Phase 1.

## 22. Points carried forward

### 22.1 Points put to Rama with the package

Each with the evidence and the options. None is decided here.

- **P1. The 29 corrections and additions to the STUDY.** *Evidence:* AUDIT 13 lists them; two of them (rows 6 and 7) correct STUDY statements. ChatGPT's step-7 review said that they go into a revised STUDY only if the package review and Rama's approval support it (AUDIT 15.4), and asked that the committed STUDY and its history be kept and nothing be silently rewritten. A10 applied such refinements in its record and kept the STUDY as committed. *Options:* (a) keep the STUDY as committed; this record applies all 29, marked "[refined: ...]", and governs where the two differ, as section 1.1 and Part A already do; (b) also issue a revised STUDY, which needs another review of a 413-line document and changes no finding. *Claude's suggestion:* (a).
- **P2. The word "provisional" on the four KNOWN DEFECT labels** (AM-02, AM-06, EQ-13, EQ-21). *Evidence:* the AUDIT calls every KNOWN DEFECT provisional until ChatGPT's review and Rama's issue discussion (AUDIT 1.6). ChatGPT kept the four as given, and Rama agreed with the labels, provisional as recorded; the register leaves to this record what that settles. Every earlier topic that gave such a label from A02 on kept the word in its approved record (A02, A03, A04, A06, A07, A08 and A10); A01 wrote its eight labels without it. *Options:* (a) the labels stay as they are, "KNOWN DEFECT (provisional)", as in A02 to A10; Rama's agreement is recorded beside them; (b) the word is dropped for these four. Neither changes a result or a count. *Claude's suggestion:* (a).
- **P3. Closing A12 with open items.** *Evidence:* fifteen entries stay open (A12-01 to A12-15) and five records stay UNKNOWN / NOT ESTABLISHED. Document 05, section 11.2 allows a closure with open items when its four conditions hold (section 23.2). Rama has agreed that A12-01 to A12-14 stay open; A12-15 was named to Rama as not asked, so its staying open is part of this decision. *Options:* (a) A12 closes with these items open and visible; (b) A12 stays open until some of them are settled. *Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.

### 22.2 Other points

- **Wording only, with the approval:** the AUDIT's "Related documents" line lacks a comma before "D-62". It is corrected when the AUDIT is marked APPROVED; no content changes.
- **The existing technical records** (section 7) are not changed. Whether a later annotation is wanted is a matter for the end of Phase 1, not for A12.
- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's approval of the package (Document 07, section 6.3).

## 23. Closure position

The position on the date of this version, for the review and the decision. A12 is not closed.

### 23.1 The closure conditions of Document 04, section 11

| Condition | Position |
|---|---|
| The investigation is complete | met: 13 files read in full; the forty questions answered (STUDY 1.7) |
| The audit is complete for every area and flow in the scope | met: 151 records; every allocated item disposed of (AUDIT 2) |
| Every issue found is raised with Rama, with its agreed treatment or OPEN status recorded | met: 92 findings T1 or T2; five questions and nine readings OPEN (sections 14, 18, 19) |
| Study and audit are reconciled | met: section 9.3; the 29 corrections applied (section 6.2) |
| Unknown and open questions are recorded | met: sections 8, 12, 19 and 21 |
| ChatGPT has reviewed every file of the package | not yet: step 12 |
| Rama has approved the final document | not yet: step 13 |
| The approved document is committed and ChatGPT has verified the commit | not yet |
| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5) |

### 23.2 The four conditions of Document 05, section 11.2 (closing with open items)

| Condition | Position |
|---|---|
| Every issue was raised and discussed with Rama, and Rama explicitly agrees that each unresolved one stays open | A12-01 to A12-14: agreed on 22-Dec-2026 ("Confirmed as written"). The five UNKNOWN / NOT ESTABLISHED records were put to Rama the same day and stay unchanged. A12-15 and the closure as a whole: with Rama's decision on point P3 |
| Each is recorded OPEN in the Open Issues Register with its question, impact, evidence, owner and next action, and shown in this record | met: section 19 |
| The Topic Completion Register lists them | met for A12-01 to A12-15 (its A12 entry at `6a25b997`) |
| Evidence and coverage are otherwise complete, and no material gap is bypassed | Claude's assessment: met. The 28 conflicts between sources are recorded and none is hidden (section 13). What is missing is runtime evidence that does not survive, and the broker's own rules for 2026 (sections 8 and 21) |

## 24. Evidence index

All in this topic's folder, as committed at `6a25b997`; the hashes were computed by program from that commit. The registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.

@@T_HASH@@

| Baseline | Commit |
|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` |
| algocore_system, branch `main` | `6a25b99744e2df001f29653a8c1c884e29cb6efe` |
