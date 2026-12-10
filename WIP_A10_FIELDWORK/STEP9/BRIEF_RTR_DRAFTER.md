# A10 STEPS 9 AND 10 — DRAFTING HELPER (read STEP9/BRIEF_RTR_COMMON.md first; all its rules apply)

Role: the drafting helper. You do step 9 (the reconciliation checks) and write the first draft of the A10 RECONCILED TOPIC
RECORD (step 10). A second helper then checks your draft statement by statement, and Claude checks it after that. Write
for that checker: cite precisely, so every sentence can be traced.

## Reading strategy (the AUDIT is about 700 KB)
Do not try to hold everything at once. Read the AUDIT by section (sections 1, 2, 3, 4, 9 to 15 first: they summarise the
records), then the record blocks you need. Use small read-only scripts (python3 over the committed files) to extract and
count IDs, rows and quotations; keep such scripts in STEP9/draft/work/. Save often: your context may be compacted during
a long run, and your saved files and PROGRESS_LOG.md are what you resume from.

## Output 1 — STEP9/draft/A10_STEP9_RECONCILIATION_RESULTS_2026-12-10.txt (step 9)
Model: STEP9/model/A09_STEP9_RECONCILIATION_RESULTS_2026-12-08.txt (its form: numbered checks, each PASS or DISCREPANCY,
with the evidence; a closing list of discrepancies and points; limits). At least these checks, by script where possible:
- C1. AUDIT result records against the Audit Findings Register's A10 section: the record blocks and match tables by part
  (AE, AS, AL, AX); counts of ISSUE, UNKNOWN / NOT ESTABLISHED, MATCH, not-counted items, against AUDIT section 14
  (Totals); the register's 45 A10 rows exactly the 40 ISSUE and 5 UNKNOWN records, one to one; each row's status.
- C2. ISSUE treatments against the Open Issues Register: each of the 40 ISSUE rows points to its entry (A10-01 to A10-40,
  batch and item as recorded), each entry names exactly the rows that point to it; A10-41 is part AX's Q2 on the MATCH
  AX-06, question only, with no Audit Findings Register row; 41 entries and 41 summary rows.
- C3. KNOWN DEFECTs: AS-08 part (i)'s provisional KNOWN DEFECT and its register disposition; AE-16's contested reading
  (A10-01); every record where a KNOWN DEFECT was considered and not given (AUDIT sections 5 to 8 and 14), unchanged.
- C4. The twelve intent questions (AUDIT sections 5.8, 6.8, 7.8, 8.8 and 11): each asked in its batch, with its wording
  unchanged and its answer OPEN in its entry; which entries hold two answer fields; Q2 of part AL asked once for AL-02 and
  AL-03.
- C5. STUDY refinements by the AUDIT: Appendix A (the A10-AP points and their dispositions), section 2.3 (the 24 UNKNOWN
  items), section 13 (STUDY corrections for a later STUDY revision): none changes a result; the STUDY stays as committed.
- C6. Earlier topics' records: the registers' content outside A10 is unchanged between 62d3e5e (the commit before A10
  opened) and 0899107, revision-history lines aside (Audit Findings Register A01 to A09 sections; Open Issues Register
  entries of A01 to A09; Decision Register D-01 to D-47 identical, D-48 to D-50 added); the 140 inherited items (AUDIT
  sections 2.4 and 4.1) and the 26 + 6 register entries naming or mentioning A10 (section 4.2) keep their IDs, owners,
  classifications, treatments and statuses (D-48).
- C7. Cross-topic handoffs (AUDIT section 10): by receiving topic; for A11 onward these are interface notes only.
- C8. Topic Completion Register entry A10, every field: current after batch 8 and 0899107? Look for stale wording of the
  kind A09's step 10 found (for example a STUDY field saying no question was raised, a Status ending with an earlier
  stage). Also look in the Open Issues Register's A10 entries (Status, Next action, Resolution fields) and the Audit
  Findings Register's A10 section header lines for wording that the end of the issue discussion has made stale.
- C9. The future-system considerations: one per finding (and AX-06's), each recorded in the Audit Findings Register and
  the Open Issues Register with the same text and the batch's carry-forward wording; Rama's answers quoted as recorded.
- C10. Open points inside the AUDIT itself: section 15 (coverage gaps; the independent check; points for ChatGPT's review;
  the assembler's conflicts and open points, each resolved in section 15.2) and any remaining "OPEN POINT", "POINT FOR
  CLAUDE" or "CONFLICT" marker: state how each stands.
List DISCREPANCIES and POINTS at the end, each with both sides and references. Do not fix anything; Claude decides how a
register discrepancy is handled (by a separate reviewed change or as a point in the record).

## Output 2 — STEP9/draft/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md (step 10, first draft)
Follow the approved A09 record's structure, header fields and style closely, adapted to A10:
- Header: Status "DRAFT — the RECONCILED TOPIC RECORD of topic A10 (Document 04, section 4, steps 9 and 10), for ChatGPT's
  package review"; Date 2026-12-10; Revision history "First version, 2026-12-10, prepared after the eighth and last
  issue-discussion batch (`60550d9`) and the wording of the five unraised UNKNOWN / NOT ESTABLISHED rows (`0899107`) were
  recorded and committed, from the committed STUDY, AUDIT, evidence files and registers at `0899107` only; drafted by one
  read-only helper and checked statement by statement by a second read-only helper, each started on Rama's decision of
  10-Dec-2026 (Claude Opus 5.5, xhigh effort), then checked by Claude [results of the check to be added]."; Purpose and
  scope; Sources (the files and the commits at which each was committed; "No legacy file was opened for this record");
  Related documents.
- Sections, as A09's: 1 How to read this record (1.1 Parts and labels; 1.2 Baseline and the runtime-evidence limit; 1.3
  Security); 2 Scope and coverage (D-48 B1 and B2, Rama's Q1 (b) on protective placement, D-49, D-50; the 40 points for
  the AUDIT, 24 UNKNOWN items and 140 inherited items).
  Part A — Study findings (reconciled): 3 A10 in brief; 4 Key study facts by area (one subsection per STUDY section 3 to
  10, naming its part P1, P2, P3/P3A or P5, each fact cited to statement IDs); 5 Cross-topic boundaries; 6 Refinements that
  the AUDIT made to the STUDY (as "[refined: ...]" notes, from Appendix A and section 13); 7 The existing technical records
  (Document 08, section 9), as A09's section 7; 8 What the study could not establish (A10-U-01 to A10-U-24).
  Part B — Audit conclusions: 9 Method and totals (D-50; AUDIT section 14); 10 KNOWN DEFECTs (given, provisional, and
  considered and not given; AE-16's contested reading); 11 The ISSUEs, by part (AE, AS, AL, AX), each with its result and
  severity wording exactly as the AUDIT gives it and its Open Issues Register entry; 12 UNKNOWN / NOT ESTABLISHED items (the
  five records and their points); 13 Intent-source conflicts (AUDIT section 3 and the records' recorded conflicts); 14 The
  STUDY's draft questions and the AUDIT's questions (the twelve intent questions, verbatim); 15 Cross-topic handoffs (15.1
  the inherited items and the register entries that name A10; 15.2 A10 items handed to other topics, by receiving topic,
  from AUDIT section 10, in A09 section 15.2's form, since the next topic's direction will list them).
  Part C — Rama's decisions: 16 How the decisions were made (batches 1 to 8 of 10-Dec-2026; the answer sheets with blank
  answer fields; Rama's five-step process for considerations from batch 4 and his batch-5 rule on additional suggestions;
  the read-backs he confirmed; batch 7's answers-file T1 replaced by T3 at his decision; ChatGPT's reviews; as the
  registers record them); 17 Rama's statements about the legacy system (only what the registers record; if none, say so);
  18 Treatments and accepted considerations (Phase 2 input only): every question and reading answered OPEN, every
  treatment T3, each consideration's text and its wording source as recorded, and what the acceptances change and do not.
  Part D — Unresolved OPEN items, each with the Document 05, section 11.2 fields as A09's Part D gives them: 19 intent
  questions and KNOWN DEFECT readings OPEN; 20 treatments OPEN (all 40 ISSUE findings); 21 UNKNOWN / NOT ESTABLISHED items
  carried forward; 22 points carried forward (22.1 points put to Rama with the package, each with options and none
  preselected; it must include the AE-16 / AE-36 "latent" point and any step-9 discrepancy that needs his decision; 22.2
  other points carried forward); 23 Closure position (A10 IN PROGRESS; nothing approved by this record; Document 05,
  section 11.2; D-23 and D-24); 24 Evidence index (each file with its SHA-256 computed with
  `git -C /home/claude/algocore_system show 0899107:<path> | sha256sum`).
- Every count in the record must agree with the AUDIT and the registers; state where any source disagrees.
- Keep lines readable (no hard limit), Markdown as A09's. No backticks around text that is not a file name, code name,
  commit or identifier.

## Order of work and saving
1. Skeletons of both outputs, log, backup (SAVED AND VERIFIED).
2. Step 9 checks C1 to C10, saving after each check.
3. The record, section by section, saving after each section.
4. A final self-check by script: every quotation in the record found verbatim in its cited source; every ID in the record
   exists in the AUDIT, STUDY or registers; counts restated consistently. Record the results at the end of the step-9 file
   under "DRAFTER'S SELF-CHECK".
5. Final backup; hand back as the common brief says, listing the step-9 discrepancies and points and anything you could
   not settle from the committed files.
