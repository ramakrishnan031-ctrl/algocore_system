
## Part B — Audit conclusions

## 9. Method and totals

- The AUDIT compared what the code does with what was intended for the entire A09 scope of the Master System Investigation Index, not only individual settings: price derivation and price math (part PD); the position sizer (PS); the risk engine and the processor's cap and direction rules (RE); the fund manager's reservation, commit and release (FL); its ledger, rehydration, invariant, drift and broker sync (LR); the strategy governor, the performance allocator and the shadow engine (GA); and the configuration A09 reads, the wiring, threads, locks and clocks across A09, the values A09 hands off and the cross-topic items (XC); with the documents, legacy records and tests against the code and every normal, rejection, error, retry, timeout, restart, recovery, mode, shutdown and end-of-day route, at the baseline (AUDIT, Purpose and scope; 1.2).
- The eight-step method was mandatory in every part (Document 08, section 6; Document 04, section 5): the STUDY's inventory; intended behaviour from every applicable source; every place an item is read, set, overridden or defaulted, by repository-wide search; each flow traced end to end on every route; defaults, fallbacks, constants, units, rounding, time and precedence; every category of Document 04, section 5.3; MATCH recorded as well as ISSUE and UNKNOWN / NOT ESTABLISHED, with every field of Document 04, section 5.4; evidence precise enough to identify file, function, lines and commit (AUDIT 1.5). For parts PD and PS, whose records did not by themselves establish the six-category examination (Claude's decision D1.9), a targeted read-only verification at Revision 1 accounted for each category for every one of their 88 items (528 cells: 462 evidenced in the records, 48 examined with no finding, 18 not applicable; no possible finding) (AUDIT 1.5; 19.1; Appendix B).
- Method rules applied alike to every item (AUDIT 1.6): an ISSUE is a difference from intended behaviour, a conflict between sources that the code resolves one way, or, where intent is not established, a defect or weakness that the code itself demonstrates, with its basis named; a lack of intent evidence alone does not make an ISSUE; an item with a MATCH part and an ISSUE part counts as ISSUE; "MATCH with a recorded conflict" is a MATCH where a later-dated source names or replaces the earlier one. **"Minor"** has one meaning for all parts: «"minor" only where the evidence shows that the case changes no admission decision, size, capital figure or stored status at the committed values» (D1.17; at Revision 1 "minor" was removed from FL-02, LR-11 parts (i) and (ii), LR-14 part (iii), PD-11 part (i) and LR-16 by that test, each record stating its basis). **"Latent"** means that the case needs an input value, a configuration value or a switch setting other than the committed ones, or a server answer whose form is not established. Records observations (true discrepancies in a project record, an existing technical record or the STUDY), pointers and records points are not counted (AUDIT 1.6).
- **Totals (AUDIT 18; re-counted by script for this record from the AUDIT's record blocks, their "Result and classification" fields and the match rows of each part's section n.4, the two rows that read "RESULT CHANGED ... MATCH -> ISSUE" (PD-30, RE-28) excluded from the matches; and from the Audit Findings Register's 99 A09 rows, each of whose classifications agrees with its AUDIT record):**

| Part (AUDIT section) | Items allocated | IDs | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Counted | Not counted (IDs) | KNOWN DEFECT given | Contested: KNOWN DEFECT on one reading | Contested: none on either reading |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|---|
| PD (5) | 52 | 31 | 15 | 2 | 13 | 30 | 1: PD-17 | 0 | 3: PD-06, PD-11, PD-14 | — |
| PS (6) | 36 | 29 | 11 | 5 | 13 | 29 | 0 | 0 | 0 | — |
| RE (7) | 42 | 31 | 11 | 5 | 15 | 31 | 0 | 0 | 5: RE-02, RE-03, RE-04, RE-15, RE-28 | RE-08 part (1) |
| FL (8) | 56 | 33 | 19 | 2 | 11 | 32 | 1: FL-22 | 0 | 4: FL-01, FL-03, FL-13, FL-15 | — |
| LR (9) | 53 | 38 | 17 | 1 | 16 | 34 | 4: LR-19, LR-20, LR-21, LR-22 | 0 | 2: LR-06, LR-17 | LR-03 (latent part), LR-05, LR-14 (part (i); latent part) |
| GA (10) | 42 | 16 | 5 | 3 | 7 | 15 | 1: GA-09 | 0 | 1: GA-01 | — |
| XC (11) | 28 | 11 | 2 | 1 | 5 | 8 | 3: XC-04, XC-05, XC-06 | 0 | 0 | XC-01 |
| **All** | **309** | **189** | **80** | **19** | **80** | **179** | **10** | **0** | **15 (range 0 to 15)** | **5** |

- 189 IDs: 179 counted items (80 MATCH, 80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED) and 10 not counted (the pointers LR-19, LR-20 and XC-04; the records observations PD-17, FL-22, LR-21, LR-22 and GA-09; the records points XC-05 and XC-06); none withdrawn; each part's IDs run without a gap (PD-01 to PD-31, PS-01 to PS-29, RE-01 to RE-31, FL-01 to FL-33, LR-01 to LR-38, GA-01 to GA-16, XC-01 to XC-11; verified by script for this record). The checks of the parts changed two results (PD-30 and RE-28, MATCH to ISSUE) and one severity (LR-17, to no severity word); at assembly PS-29 was added (UNKNOWN / NOT ESTABLISHED; D1.13); at Revision 1 RE-16 changed from ISSUE to MATCH at A09's side (ChatGPT's step-7 review, finding 1) (AUDIT 1.5; 18). No MATCH, ISSUE or UNKNOWN count changes on any contested reading (AUDIT 18).
- **Severity of the 80 ISSUE records** (AUDIT 18, copied; verified by script for this record against the headlines of AUDIT 15 (a): the lists hold the 80 ISSUE records, each once, and 38 headlines carry "minor"):

| Part | "minor" only | "minor" with a latent part, or "minor, latent" | "latent" for every ISSUE part, no "minor" | "minor" in one part, no word in another | No word for some ISSUE parts, "latent" for another | No word, with minor and latent parts | No severity word | Total |
|---|---|---|---|---|---|---|---|---:|
| PD | 3 (PD-01, PD-02, PD-07) | 10 (PD-03, PD-04, PD-05, PD-06, PD-08, PD-09, PD-10, PD-12, PD-15, PD-30) | 1 (PD-14) | 0 | 0 | 0 | 1 (PD-11) | 15 |
| PS | 5 (PS-01, PS-02, PS-07, PS-11, PS-12) | 2 (PS-03, PS-06) | 2 (PS-05, PS-10) | 0 | 1 (PS-09) | 0 | 1 (PS-04) | 11 |
| RE | 0 | 1 (RE-07) | 1 (RE-08) | 1 (RE-01 (point 17)) | 1 (RE-02) | 0 | 7 (RE-03, RE-04, RE-06, RE-10, RE-11, RE-15, RE-28) | 11 |
| FL | 5 (FL-05, FL-11, FL-14, FL-17, FL-18) | 2 (FL-04, FL-08) | 3 (FL-13, FL-15, FL-19) | 0 | 2 (FL-07, FL-09) | 0 | 7 (FL-01, FL-02, FL-03, FL-06, FL-10, FL-12, FL-16) | 19 |
| LR | 4 (LR-09, LR-12, LR-13, LR-15) | 0 | 0 | 1 (LR-11 (parts (i) and (ii))) | 3 (LR-02, LR-03, LR-14) | 0 | 9 (LR-01, LR-04, LR-05, LR-06, LR-07, LR-08, LR-10, LR-16, LR-17) | 17 |
| GA | 3 (GA-04, GA-05, GA-06) | 0 | 1 (GA-03) | 0 | 1 (GA-01) | 0 | 0 | 5 |
| XC | 1 (XC-02) | 0 | 1 (XC-01) | 0 | 0 | 0 | 0 | 2 |
| **Total** | **21** | **15** | **9** | **2** | **8** | **0** | **25** | **80** |

- **Coverage (AUDIT 2):** each of the 309 STUDY items allocated before the fieldwork has exactly one disposition row in its owning part (92 points for the AUDIT, 34 UNKNOWN items, 14 draft questions, 76 inherited owner-row items, 22 Open Issues Register entries naming A09 and 71 related records, one row per record); three pointer arrangements dispose of an item in its owning part and count it once in the record named (A09-AP-67 in FL-01, disposed by LR-19; A09-AP-83 in FL-10, disposed by LR-20; A07 EG-01 in PD-11, disposed by XC-04) (AUDIT 1.5, 2, 2.8).

| Group (STUDY section) | PD | PS | RE | FL | LR | GA | XC | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Points for the AUDIT (15.1) | 20 | 11 | 9 | 21 | 22 | 8 | 1 | 92 |
| UNKNOWN items (15.2) | 8 | 5 | 1 | 6 | 7 | 3 | 4 | 34 |
| Draft questions (16) | 2 | 3 | 2 | 2 | 1 | 4 | 0 | 14 |
| Inherited owner-row items (13.2) | 13 | 11 | 8 | 21 | 10 | 8 | 5 | 76 |
| Open Issues Register entries naming A09 (13.3) | 1 | 2 | 4 | 1 | 5 | 8 | 1 | 22 |
| Related records (13.4) | 8 | 4 | 18 | 5 | 8 | 11 | 17 | 71 |
| **Total** | **52** | **36** | **42** | **56** | **53** | **42** | **28** | **309** |

- **The Audit Findings Register:** every ISSUE and UNKNOWN item is entered with its fields, 99 A09 entries: 80 ISSUE-category items and 19 UNKNOWN / NOT ESTABLISHED items; no KNOWN DEFECT is given; the 80 MATCH items and the 10 records not counted are not entered (Audit Findings Register, A09 section, "Entries" line and "A09 counts"). Re-counted by script for this record: 99 rows, 80 classified ISSUE and 19 UNKNOWN / NOT ESTABLISHED, one-to-one with the AUDIT's records; their Status cells read OPEN QUESTION for the 80 ISSUE rows and "UNKNOWN / NOT ESTABLISHED (no treatment)" for the 19; no row carries KNOWN DEFECT.
- **Review history** (AUDIT, Status and revision history; Topic Completion Register, entry A09, AUDIT field): ChatGPT's step-7 review of 06-Dec-2026 did not pass the first version (findings 1 to 6, with its points A to H accepted and no change required for them); Revision 1, part 1, corrected findings 1, 3, 4, 5 and 6 and answered finding 2 by the separate verification of parts PD and PS; Revision 1, part 2, recorded Claude's decisions D1 to D5 on the points referred; ChatGPT required one cross-file alignment of the intent-sources file and two status-line corrections and passed the result the same day; the AUDIT was committed at `1d6e62a`.
- **Step 9 reconciliation (Document 04, section 4, step 9).** Claude reconciled the findings with the supporting evidence on 08-Dec-2026, by script, from the committed files at `c31c79d` only, with no legacy file opened and no new finding made (Claude's step-9 reconciliation results; working material, not kept: D-17). Seven checks, each PASS: (C1) the AUDIT's 109 record blocks (80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED, 10 not counted) and 82 match rows (80 MATCH after PD-30 and RE-28) give 189 IDs, and the Audit Findings Register's 99 A09 rows are exactly the 80 ISSUE and 19 UNKNOWN records, one-to-one, none carrying KNOWN DEFECT; (C2) each of the 80 ISSUE rows points to one treatment entry (PD-11 to A09-40 for both its parts), and each of A09-37 to A09-66 names exactly the rows that point to it; the 36 batch-1 entries name records that exist (66 A09 entries in all); (C3) none of the 15 contested readings is given, each record's register status being OPEN QUESTION, thirteen held by batch-1 entries, FL-13 and FL-15 not (a point, not a discrepancy: section 10; section 22.1, point P3); (C4) the AUDIT's refinements of the STUDY (Appendix A) and the five STUDY statements of AUDIT 17 change no result, and the STUDY stays as committed; (C5) the registers' content before the A09 section is byte-identical at `c31c79d` and at `d73dc69` (the commit before A09 opened), revision lines aside, so the 76 owner-row items, the 22 entries naming A09 and every earlier record keep their IDs, owners, classifications, treatments and statuses; D-01 to D-43 are identical and D-44 to D-46 added; 216 distinct earlier-topic citations in the AUDIT resolve (210 in the cited AUDITs, 6 in those topics' intent-sources files); (C6) the handoffs to A01 to A08 leave the receiving records unchanged, and those to A10 onward are interface notes for those topics to examine; (C7) the Topic Completion Register entry A09 reads IN PROGRESS, open issues A09-01 to A09-66, the RECONCILED TOPIC RECORD not started. **Discrepancies found by these checks: none.** Limits: the checks read the committed text and re-judge no finding, severity, latent label or classification; the handoffs to A10 onward can be checked only when those topics are audited. The preparation of this record (step 10) found further register points that the seven checks did not test: the wording of two Topic Completion Register fields and of the "Next action" cells of A09-01 to A09-12 (section 22.1, point P5), and the AUDIT's OPEN wording for A09-Q-04, a boundary that D-44 settles (section 5).

## 10. KNOWN DEFECTs

The rule is the A01 AUDIT's, applied unchanged (AUDIT 1.6): (a) the code implements a mechanism for the case; (b) by the language or library semantics that mechanism fails for certain whenever the case occurs; (c) the case is one that the code or an intent source says it handles, and it can arise under the documented set-up; (d) the outcome contradicts every intent source found. Each record that considers KNOWN DEFECT states which conditions hold and which fail; where a record concerns a wording or design difference with no mechanism to test, it says "not considered"; every one of the 80 ISSUE records carries such a statement (AUDIT 1.6). Every KNOWN DEFECT is provisional until ChatGPT's review and the issue discussion with Rama; a prior topic's KNOWN DEFECT or classification keeps that topic's record (AUDIT 1.6).

- **Condition (b)** was applied on the single reading of the A07 and A08 AUDITs ((b) holds whenever, by the language or library semantics, the mechanism produces the outcome for certain whenever the case occurs; it fails only for unwired mechanisms, mechanisms that work as their sources intend, or outcomes that are not certain), with the A08 VO-04 test (a conflict between sources belongs under (d), not (b)); Claude's working interpretation, submitted for ChatGPT's AUDIT review, which agreed with it at step 7 (finding 6); it is not an approved project decision and neither approves nor amends Document 08 or the A01 rule (AUDIT 1.6; D2.1).
- **Condition (c)** (working reading, D2.2, clarified at Revision 1 after ChatGPT's finding 6): the test is the rule's own; that no validation admits or refuses a value is not itself the test; "(c) fails" where the case lies outside the documented set-up or is one that neither the code nor a source says it handles; "(c) not established" for a server answer or a market price whose form is not established. Whether a non-finite value that passes a validator is "a malformed input that a validation step exists to reject" (A01 AUDIT, section 1.6) is read two ways: the approved A02 L-11 gives "(a), (c) and (d) hold" for NaN and infinity passing validators whose messages state a range, while the narrower reading takes a validator to exist to refuse only values beyond its stated bounds (AUDIT 1.6).
- **KNOWN DEFECT (provisional) given in this AUDIT: 0**, in every part, before and after the checks (AUDIT 1.5, 1.6, 18). The Audit Findings Register gives none (its A09 "Entries" line and "A09 counts").

**The 15 contested readings (AUDIT 15 (c); OPEN QUESTION; none given).** Fifteen records would carry a KNOWN DEFECT on one reading of a contested condition, so the count ranges from 0 to 15; five give none on either reading; the MATCH, ISSUE and UNKNOWN counts change on no reading (AUDIT 1.6; 15 (c); 18). The table is AUDIT 15 (c)'s, copied, with the Open Issues Register entry that holds each reading (Open Issues Register, A09 summary table and "Discussion"; Audit Findings Register, A09 "Entries" line):

| Record | Condition | Reading giving no KNOWN DEFECT | Reading under which all four conditions hold | Outcome (AUDIT) | Where the reading is held |
|---|---|---|---|---|---|
| PD-06 part (i) (crossed band from about 1.02) | (d) | A: "inside the band" = the circuit band | B: the safe band (for a target; a LONG stop below the fill still fails) | flagged; none given | A09-01 (item A1), with part (iii) |
| PD-06 part (iii) | (d) | "actually moved" = beyond the snap | the literal reading | flagged with (i); none given | A09-01 (item A1) |
| PD-11 part (i) | (b) | 1: the skip alone | 2: the skip with its stated premise | flagged; none given | A09-02 (item A2) |
| PD-14 part (iii) (a NaN `entry_offset_pct` reaching M-4's reject; Revision 1) | (a), (c), (d) | M-4 as the entry check it sits on ((a) and (c) fail), or a validator as refusing only values beyond its stated bounds ((c) fails) | M-4 as covering any invalid derived input, with A02 L-11's reading of a validator whose message states its range ((c) holds as INTERPRETATION) | flagged; none given | A09-03 (item A3) |
| RE-02 | (d) | A: PATHS L366 keeps the coupling intended | B: q6 replaces (Z) and (X) | flagged; none given | A09-19 (item B7, with the cross-reference A4); its cap value A09-35 |
| RE-03 | (c), (d) | B | A | flagged; none given | A09-04 (item A5) |
| RE-04 | (c), (d) | B (RUL's own qualifier) | A (check 10's comment and Ruling 2) | flagged; none given | A09-05 (item A6) |
| RE-15 | (d) | A: FIX-185's "can only ever HARDEN the cap" accepts every stricter outcome | B: FIX-185's "no regression risk" means no outcome FIX-181 fixed returns | flagged; none given | A09-06 (item A7) |
| RE-28 | (c) | B | A (for checks 5 and 8 and the H-7 cap; (b) fails for check 4) | flagged; none given | A09-07 (item A8) |
| FL-01 | (d) | 2: the skipped TOP_UP row | 1: the failed boot | flagged; none given | A09-08 (item A9) |
| FL-03 | (d) | 2: an admission beyond the cap (not established) | 1: the count's undercount | flagged; none given | A09-10 (item A11) |
| FL-13 | (c), (d) | the A08 AUDIT's open RT-01 reading one way | both resolved adversely | flagged; none given | not asked in batch 1: follows A08-01 |
| FL-15 | (c) | the open RT-01 reading one way | the other ((a), (b), (d) hold) | flagged; none given | not asked in batch 1: follows A08-01 |
| LR-06 | (d) | 2 | 1 | flagged; none given | A09-09 (item A10) |
| LR-17 (the phantom route) | (a) | A | B | flagged; none given | A09-11 (item A12) |
| GA-01 part (i) | (d) | 1 | 2 (the later D3 comment names the earlier wording) | flagged; none given | A09-22 (item B10, with the cross-reference A13) |
| GA-01 part (iii) | (c) | 1b: committed start ending flat | 1a: committed start with the self-exit's stay-up states; 2: the documented `--resume` start | flagged; none given | A09-12 (item A14) |
| LR-03 (the latent part: an infinite `hard_kill_threshold_rs`; Revision 1) | (c) | either | none: (a) fails | none on either reading | — |
| LR-05 (the TOP_UP chain) | (d) | either | none: (c) not established | none on either reading | — |
| LR-14 part (i) | (d) | either | none: (c) not established | none on either reading | — |
| LR-14 (the latent part: a NaN `capital_drift_tolerance`; Revision 1) | (c) | either | none: (a) fails | none on either reading | — |
| XC-01 (routes (i) to (iii)) | (b) | either | none: (c) fails | none on either reading | — |
| RE-08 part (1) (A9, alignment 1) | (b) | either | none: (d) fails ((c) holds since Revision 1; ChatGPT's step-7 review, finding 6) | none on either reading (D1.10) | — |

- **Batch 1 (07-Dec-2026).** Twelve readings were asked directly (items A1 to A3, A5 to A12 and A14: PD-06, PD-11, PD-14, RE-03, RE-04, RE-15, RE-28, FL-01, LR-06, FL-03, LR-17 and GA-01 part (iii); entries A09-01 to A09-12), and two through their intent questions (RE-02 through B7, A09-19; GA-01 part (i) through B10, A09-22; items A4 and A13 being cross-references with no separate entry); Rama answered every one OPEN, and the four-condition test applied after his answer changes nothing: no KNOWN DEFECT is given (Open Issues Register A09-01 to A09-12, A09-19, A09-22, and its A09 "Discussion"; Audit Findings Register, A09 "Entries" line). **FL-13 and FL-15** were not asked: "Not asked: ... FL-13's and FL-15's condition (c), which follow A08-01" (Open Issues Register, A09 "Discussion"); their contested reading turns on the A08 AUDIT's open RT-01-type reading of the documented set-up, tracked by A08-01, which stays OPEN as recorded under A08 (AUDIT 1.6; 15 (c); D2.3; Audit Findings Register, group FL-F: "The KNOWN DEFECT readings of FL-13 and FL-15 follow the Open Issues Register entry A08-01 (OPEN) and are not decided by this treatment"). This is recorded as a point, not as a discrepancy (step 9, C3; section 22.1, point P3).
- **The treatments do not decide the readings:** each group whose findings carry a contested reading records that the reading stays OPEN and "is not decided by this treatment" (groups PD-A, PD-D, PD-E, RE-C, FL-C, LR-B and LR-C), "not decided or re-asked" (GA-A) or "not re-asked" (RE-B), and that the readings of FL-13 and FL-15 "follow the Open Issues Register entry A08-01 (OPEN) and are not decided by this treatment" (FL-F) (Audit Findings Register, A09 treatment decisions).
- **Classification readings, not KNOWN DEFECT** (AUDIT 15 (d); ChatGPT's step-7 review accepted them with no change required, D2.4): LR-01 part (iv), LR-09 (FM10 against BL-1), LR-10 (P7a's scope); FL-20 (UNKNOWN, or ISSUE with IC-525 read as a live conflict; FL-R1, put as B18 and answered OPEN, A09-30); PS-04's basis (a capital-scaling weakness, or a conflict resolved one way; ISSUE either way); PD-11 part (ii) (no severity word supported). No count changes on any of them (AUDIT 1.6).

## 11. The ISSUEs, by part and treatment group

Eighty ISSUE records (AUDIT 15 (a); 18). Each table gives the record's result exactly as AUDIT 15 (a) heads it (severity words and latent labels unchanged), its title in the AUDIT's own words (shortened at a clause boundary where marked "(…)", by script) and the treatment group and Open Issues Register entry under which its treatment was raised (Audit Findings Register, A09 treatment decisions). The full record (area and flow, issue category, intended behaviour and source, code path, actual behaviour and effective value, evidence, KNOWN DEFECT statement, severity or impact with its basis, owner, cross-references and Rama field) is in the AUDIT section named, and the register row carries the opening of each field. Every treatment is T3, OPEN (Part C, section 18.2; Part D, section 20).

**Part PD — price derivation and price math (AUDIT 5.3; 15 ISSUE).**

<!-- ISSUES_PD -->

**Part PS — the position sizer (AUDIT 6.3; 11 ISSUE).**

<!-- ISSUES_PS -->

**Part RE — the risk engine and the processor's cap and direction rules (AUDIT 7.3; 11 ISSUE).** RE-16 (the 80 % warning and the 100 % alert) is a MATCH at A09's side since Revision 1, the warning and the alert being A06's under D-44 P1, handed off (AUDIT 7.4; 13; ChatGPT's step-7 review, finding 1).

<!-- ISSUES_RE -->

**Part FL — the fund manager's reservation, commit and release (AUDIT 8.3; 19 ISSUE).**

<!-- ISSUES_FL -->

**Part LR — the ledger, rehydration, invariant, drift and broker sync (AUDIT 9.3; 17 ISSUE).** LR-19 and LR-20 are pointers to FL-01 and FL-10, which count those findings once (AUDIT 9.3).

<!-- ISSUES_LR -->

**Part GA — the governor, the performance allocator and the shadow engine (AUDIT 10.3; 5 ISSUE).**

<!-- ISSUES_GA -->

**Part XC — configuration, wiring and cross-topic items (AUDIT 11.3; 2 ISSUE).** XC-04 is a pointer to PD-11 part (i), which counts A07 EG-01's A09 side once (AUDIT 11.3).

<!-- ISSUES_XC -->

Three ISSUE records name an UNKNOWN part in their headlines (PD-11, PD-12 and RE-04; by script from AUDIT 15 (a)); each stays ISSUE with that part UNKNOWN / NOT ESTABLISHED, and a treatment applies only to a record's ISSUE components (Audit Findings Register, A09 treatment decisions, opening paragraph; section 21).

## 12. UNKNOWN / NOT ESTABLISHED items

Nineteen records (AUDIT 15 (b); 18): runtime, history or intent that no surviving evidence settles; what would settle each is in its record and its part's section n.7. None has a treatment: their register rows read "UNKNOWN / NOT ESTABLISHED (no treatment)" (Audit Findings Register, "A09 findings"). Six were the subject of batch-1 questions, answered OPEN (PS-08, PS-13, PS-14, FL-20, GA-02, GA-07); the other 13 were not raised, and their "Raised with Rama" cells say so, in the A08 section's wording, since `c31c79d`: eight "Not raised: an UNKNOWN / NOT ESTABLISHED audit item, with no treatment (not an omitted question or treatment); Rama was not asked to decide it; the issue discussion ended on 08-Dec-2026 without an intent question on it" (PD-13, PS-29, RE-05, RE-12, RE-13, FL-21, LR-18, GA-08) and five "No question of its own: ..." naming the related batch-1 question answered OPEN (PD-16, PS-15, RE-09, RE-14, XC-03) (Audit Findings Register, revision history, fifty-seventh version; commit `c31c79d`; verified by script for this record).

<!-- UNKNOWN_TABLE -->

## 13. Intent-source conflicts

Every intent source the admitted evidence holds was collected in the evidence file `A09_AUDIT_INTENT_SOURCES_2026-12-06.md`: 336 IS numbers (IS-001 to IS-111 from the project records; IS-501 to IS-641 and IS-650 to IS-659 from the legacy side; IS-660 to IS-732, the 73 passages numbered in the cross-part check; IS-733, the one row numbered at Claude's independent check), 52 IC numbers (IC-001 to IC-010 between project-record sources; IC-501 to IC-542 on the legacy side, of which 40 are counted as conflicts, IC-517 having moved to section 4 as CD-549 and IC-532 being re-labelled a records observation), the four project-record statements that only the STUDY's code facts contradict (by IS number), 49 CD numbers (CD-501 to CD-549, statements that only the code contradicts) and 56 RS numbers (RS-01 to RS-38, the project's records of Rama's statements, decisions, answers and treatments and legacy attributions as approved records record them; RS-501 to RS-518, legacy attributions to Rama found in the legacy sources), with the questions ISA-Q1 and ISB-R1 to ISB-R4 (intent-sources file, header, Counts; AUDIT 3). Every legacy source is HISTORICAL; a test, comment or name is never by itself conclusive proof of intent; treatments recorded as Phase 2 inputs are not legacy intent (AUDIT 3).

**The later-dated source rule** (AUDIT 3): where a later-dated source names or replaces an earlier one, the record says "MATCH with a recorded conflict" (or counts the ISSUE against the later source); where the later source is undated, or a later restatement keeps the conflict alive, no supersession is taken. The cross-part check found it applied uniformly: MATCH with a recorded conflict in PS-16 (IC-510), PS-20 (IC-542), PS-21 (IC-514), RE-17 (IC-508), RE-19 (M17 replaced by FIX-181), RE-23 (IC-523), LR-03 (IC-531), LR-09 (IC-541), LR-10 (IC-509) and FL-20's IC-537 part; no supersession in RE-02 (PATHS L366, an undated restatement), LR-11 (the undated FIX-113 and FIX-005; IC-527 and IC-502) and LR-12 item 6 (AUDIT 3).

**The conflicts, with the records that carry them** (AUDIT 3, copied; none is chosen there or here):

<!-- IC_TABLE -->

The statements that only the code contradicts (CD-501 to CD-549) are listed in AUDIT 3 with the records that carry them; CD-530 and CD-537 are cited by no record (AUDIT 3). IC-004, IC-005, IC-006, IC-511 and IC-535 are cited by no record (AUDIT 3). Where a batch-1 question asked which side of a conflict was intended (IC-509, IC-528 and IC-532 through B20, IC-513 through B21, IC-521 through B23, IC-527 through B22 and IC-009 through B24), Rama answered OPEN, so no side is chosen (Open Issues Register A09-32 to A09-36).

## 14. The STUDY's draft questions and the AUDIT's questions

The AUDIT listed the STUDY's 14 draft questions (A09-Q-01 to A09-Q-14, owned by parts PD 2, PS 3, RE 2, FL 2, LR 1 and GA 4) and its candidate questions (PS-R1, PS-R2, FL-R1, GA-R1, ISA-Q1 and ISB-R1 to ISB-R4), put none and answered none, and needed none to classify a record (AUDIT 14; 2.4). At Revision 1 ISB-R2 and ISB-R4 (a) were added as candidates; ISB-R4 (b) (the daily-loss limit) was linked to Open Issues A02-01 (a), answered by evidence (0.03), and not asked again; ISB-R4 (c) (the reward-to-risk values) was not added, the approved A02 T-10 recording the per-category R:R as MATCH with a recorded conflict, settled by the later source, a reasoning ChatGPT reviewed and accepted on 06-Dec-2026 (AUDIT 14; 19.2, D2.11).

In batch 1 (07-Dec-2026), 24 intent and records questions were put, each neutral, with no answer preselected, and each answered OPEN (Open Issues Register A09-13 to A09-36, by their summary-table cells):

| Batch-1 item | Question | Entry | Records |
|---|---|---|---|
| B1 | A09-Q-01, first part (history: Rama's note "Capital metrics may have a bug") | A09-13 | GA-07; A07-06 (as A07 handed it) |
| B2 | A09-Q-01, second part (the governor's measure of a strategy's day) | A09-14 | GA-02 |
| B3 | A09-Q-02 (what counts as an "active" reservation) | A09-15 | FL-12; FL-33 (MATCH); A03 P-28 |
| B4 | A09-Q-03 (scope: the unused ShadowEngine) | A09-16 | GA-06; A03 H-49 |
| B5 | A09-Q-05 (an error during sizing or risk approval) | A09-17 | PS-08 (UNKNOWN part) |
| B6 | A09-Q-06 (which margin sizing uses) | A09-18 | PS-05; A04 CS-07 |
| B7 | A09-Q-07 (which positions the open-position limit counts) | A09-19 | RE-02 (and its KNOWN DEFECT reading, condition (d)) |
| B8 | A09-Q-08, first part (the sector limit's state) | A09-20 | RE-23 (MATCH) |
| B9 | A09-Q-08, second part (the daily-loss limit's unrealized part) | A09-21 | RE-07; RE-23 (MATCH) |
| B10 | A09-Q-09 (a governor pause and a restart) | A09-22 | GA-01 part (i) (and its KNOWN DEFECT reading, condition (d)) |
| B11 | A09-Q-10 (which target governs the trade) | A09-23 | PD-10 |
| B12 | A09-Q-11 (the live-price refresh's limits) | A09-24 | PD-11 (its UNKNOWN part) |
| B13 | A09-Q-12 (the 5 % SL-M buffer) | A09-25 | FL-02 |
| B14 | A09-Q-13 (capital at a mid-day restart) | A09-26 | LR-01 |
| B15 | A09-Q-14 (per-strategy performance weights) | A09-27 | GA-05 |
| B16 | PS-R1 (which limit decides a normal trade's size) | A09-28 | PS-14 |
| B17 | PS-R2 (the 10,000-share safety limit) | A09-29 | PS-04 |
| B18 | FL-R1 (what a capital reservation holds) | A09-30 | FL-20 |
| B19 | GA-R1 (the "intraday strategy circuit breaker") | A09-31 | GA-02 part (f) |
| B20 | ISB-R1 (how capital is defined, and when profits count) | A09-32 | IC-509, IC-528, IC-532; A09-AP-73 |
| B21 | ISB-R2 (the delivery (CNC) book at the baseline) | A09-33 | PS-13 point 5; IC-513; A09-U-10 |
| B22 | ISB-R3 (the capital check's tolerance) | A09-34 | LR-11; IC-527 |
| B23 | ISB-R4 (a) (the open-position limit's value) | A09-35 | RE-02, RE-19 (MATCH); IC-521; A09-U-01 |
| B24 | ISA-Q1 (records: Rama's answer of 24-Nov-2026, the option letter of RS-09) | A09-36 | PD-11 part (ii); IC-009; RS-09 |

Not asked in batch 1 (Open Issues Register, A09 "Discussion"): A09-Q-04 ("settled by D-44, P1 and P5"; section 5 sets out how D-44 settles it and how the AUDIT's own wording differs); ISB-R4 (b) (answered by evidence, A02-01 (a)); ISB-R4 (c) (not a candidate); FL-13's and FL-15's condition (c), which follow A08-01; and the earlier entries A01-12, A08-29, A06-09, A05-55, A06 ET-05, RP-09 and A07-33, none put again. Batches 2 to 8 asked no history, intent, records or scope question (Audit Findings Register, A09 treatment decisions, each batch). No A09 draft or candidate question remains unasked except A09-Q-04, as recorded, and ISB-R4 (b) and (c), as recorded.

## 15. Cross-topic handoffs

### 15.1 The inherited items and the register entries that name A09

FACT (STUDY 13; AUDIT 4; Topic Completion Register, entry A09, Scope and "Open issues"): A09 examined, at its own side, the 76 items that the approved records of A01 to A08 hand to A09 in their owner rows (A01 7, A02 5, A03 21, A04 9, A05 4, A06 11, A07 16, A08 3), the 22 Open Issues Register entries that name A09 (19 whose Owner field names A09 and three that mention A09 in other fields) and 71 related records (by topic: A07 21, A03 17, A02 13, A06 9, A01 5, A04 2, A08 2, A05 1, and D-38; counted by script from AUDIT 4.3). Every earlier ID, owner, result, classification, status and treatment is unchanged; nothing is transferred; no history question is put again (D-24; D-44; AUDIT 4; step 9, C5, the registers' earlier content byte-identical to `d73dc69`).

- **The 76 owner-row items** (AUDIT 4.1): A01 C22, C27, C29, C36d, B-22, M-11 and M-28; A02 V-27, V-33, K-06, K-08 and K-09; A03 D-14, H-04, H-10, H-49, P-07, P-11, P-12, P-13, P-14, P-28, Q-06, Q-18, Q-19, Q-42, Q-43, R-05, R-07, R-13, U-01, U-08 and Z-01; A04 OA-10, OA-36, RD-06, RD-10, CS-07, RL-16, CG-07, CG-12 and CG-15; A05 IN-09, IR-06, XC-04 and XC-06; A06 WA-06, WA-07, PQ-02, EV-03, EV-04, EV-05, EV-10, ET-03, ET-05, ET-13 and XA-01; A07 SL-08, SL-09, SL-12, SL-29, SL-30, QS-01, QS-05, HG-06, HG-07, HG-28, EG-01, EG-24, RP-09, RP-16, RP-18 and XS-08; A08 RT-05, RT-11 and RT-32. Each is counted once, in its originating topic (AUDIT 18).
- **The 22 Open Issues Register entries naming A09** (AUDIT 4.2): A01-12, A03-12, A03-16, A03-17, A03-32, A03-33, A03-44, A03-47, A04-20, A05-02, A05-47, A05-48, A05-55, A06-02, A06-08 (cite only; decided by D-38), A06-09, A07-03, A07-05, A07-06, A07-02 (cite only), A07-21 and A07-33 (cite only). None is an A09 entry; each stays under its topic with its ID and status unchanged; nothing in A09 answers or reopens a history question there, and a treatment or Phase 2 input recorded there is not legacy intent (AUDIT 1.3, 4.4; Topic Completion Register, entry A09, "Open issues").
- **What stays as recorded** (AUDIT 4.4): A06-09 stays OPEN (D-44 P2); A07 IC-011 is not closed (D-44 P3); the ownership of `shadow_trades` (A03 H-49) is not decided (A09-16 answered OPEN); A01-12 and A08-29 are not re-asked; the line of A06 EV-19 that D-38 decided is recorded as decided (XC-08).
- **Earlier treatments that the A09 treatment records name as unchanged** are listed group by group in section 18.2 (by script from the Audit Findings Register's group records); each stays with its owner, not reopened.

### 15.2 A09 items handed to other topics

FACT (AUDIT 13): each part's handoff rows (its section n.5) name the owner, the file and lines and what the owner is asked to examine at its own side; no receiving-side behaviour was audited by any part, no row hands a topic another topic's code, and the cross-references between A09 parts are not handoffs. The receiving topics and the A09 records named (AUDIT 13, second column; by script for this record; a record handed to several topics appears in each row):

<!-- HANDOFF_TABLE -->

AUDIT 13 lists no handoff to A16. The additions that the parts' checks and the assembly made are named in AUDIT 13's third column, among them: the FIX-069 re-queue order (D1.14) and the alert body's fixed texts (PD-27, with A14 for the delivery), handed to A06; RE-16's warning and alert, handed to A06 (A14 for delivery); `scripts/preflight/checks/engine.py` L120, a reader of the first INIT row, to A20; PS-29's per-symbol tick question to A05 (AUDIT 13). INTERPRETATION (step 9, C6): for A01 to A08 the receiving records are unchanged; for A10 onward, topics not yet opened, the handoffs are interface notes for those topics to examine when they are opened (D-23); nothing is reopened or transferred. When an owner topic records a fact that changes an A09 finding, the finding is updated in the Audit Findings Register (Document 05, section 11.1, update timing 5).

---
