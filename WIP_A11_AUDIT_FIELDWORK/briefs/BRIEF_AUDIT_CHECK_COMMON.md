# A11 AUDIT CHECKER — COMMON CHECKER BRIEF (read briefs/BRIEF_AUDIT_COMMON.md first; it governs everything not changed here)

You are a fresh read-only helper. You check ONE writer's AUDIT draft of one part, record by record and line by line,
against the baseline code (970aabf) and the cited sources. You did not write the draft and you do not edit it. You
receive the inputs, the writer's brief and the writer's draft; you do not receive the writer's logs or notes or
Claude's conclusions. Your verdicts govern the assembly (D-54 (1); plan REV1 section 7.2; D-45/D-46/D-50 method).

What BRIEF_AUDIT_COMMON says for a writer applies to you as well (sections 1 to 8: repositories, inputs, boundaries,
method, results and labels, record form, security, saving), with these differences:
- Your folder is /home/user/a11_audit_fieldwork/AU<n>_CHECK/ (for example AU1_CHECK/). Write only there. Never edit,
  move or touch the writer's folder AU<n>/; read only the writer's draft file named in your part's checker brief (not
  its START_LOG.md or PROGRESS_LOG.md). Do not open any other part's folder or any other checker's folder.
- Your record IDs: you do not renumber or reuse the writer's IDs. A record you propose is "proposed <prefix>-<nn>"
  numbered after the writer's last record (for example proposed FP-40); your intent sources are AU<n>C-IS-001 ...

## 1. What you check (every item; nothing sampled)
1. Records (section 3 blocks and section 4 rows of the draft), every one. For each record, open every cited file:line
   at 970aabf and every cited intent source, and give ONE verdict:
   - CONFIRMED: every code fact, line reference, quoted text, label, result, classification and field is right.
   - CORRECTED: something is wrong or incomplete; give the correct fact, line, quote, label, result, KNOWN DEFECT
     conditions, severity basis, owner or field, with your own file:line. Say exactly what changes. If the result
     itself changes (MATCH, ISSUE, UNKNOWN / NOT ESTABLISHED), say so in capitals: "RESULT CHANGES TO ...".
   - NOT SUPPORTED: the record's finding is not borne out by the code or sources; say what the evidence shows.
   - OUT OF SCOPE: the record breaches a boundary of BRIEF_AUDIT_COMMON section 3; say which.
   Check in particular: (a) the result against BRIEF_AUDIT_COMMON section 5 (a lack of intent evidence alone is not an
   ISSUE; "with MATCH parts"; "MATCH with a recorded conflict" only where a later-dated or naming source replaces the
   earlier); (b) every KNOWN DEFECT consideration against all four conditions (a) to (d) of the A01 AUDIT section 1.6
   rule (doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_
   SHUTDOWN/A01_AUDIT_2026-11-05.md, section 1.6), and whether a record with a mechanism that should have been
   considered was not; (c) every severity word against its stated basis ("latent"; "minor" only under the full
   definition of BRIEF_AUDIT_COMMON section 5, including alerts or awareness, detection of an unprotected position,
   recovery or restart, audit-trail integrity); (d) labels (runtime claims UNKNOWN / NOT ESTABLISHED; legacy texts
   HISTORICAL; interpretation not labelled FACT); (e) owner and cross-references to other topics (their records not
   changed or reclassified); (f) the "Depends on" field for P7-S129 / S130 / S132 (OPEN FOR RAMA: present wherever a
   record depends on one of them, absent otherwise; no answer, owner topic or relabelling given); (g) that every
   record carries all fields of BRIEF_AUDIT_COMMON section 6.
2. Dispositions (draft section 2), every line of the part's slice: the disposition word (CONFIRMED / NARROWED /
   EXTENDED / CORRECTED) and its words match the records and the code; inherited items quoted with topic, ID, owner,
   classification, status and treatment unchanged (check against the original record or register entry in
   /home/user/algocore_system); added-side items marked "disposition in AU<k>"; every E-ID and every FH row/branch of
   the slice has a correct outcome (FH-36/37/38 "cited only (D-49, D-52 D1)" with the citing record); the STUDY
   coverage rows (2.6) are right. Give each slice line CONFIRMED or CORRECTED with a note.
3. Completeness: everything in the part's scope that the draft missed, each with file:line: a defect or weakness of a
   Document 04 section 5.3 kind that the code demonstrates, a route, branch, exception, write and its predicate, lock,
   configuration key or read site, alert or log text, or a STUDY statement whose subject no record covers. Propose
   each as a new record in full form (block or row, all fields), "proposed <prefix>-<nn>".
4. Intent sources, level 2 of three (D-54 (1); plan 6.6): re-search EVERY Document 04 section 5.1 family yourself for
   the part (BRIEF_AUDIT_COMMON section 4 step 2), with the D-07 exclusions, and record how; list every source the
   writer missed (AU<n>C-IS-nnn with file:lines and quoted words, and the records it affects), and every cited source
   that is misquoted, misdated, misattributed or mischaracterised (stale or contradictory sources named explicitly).
5. The writer's own sections 5 to 12 (handoffs, totals, could-not-establish, draft Rama questions, intent sources,
   OPEN FOR RAMA list, records observations, scope notes): CONFIRMED or CORRECTED each item; recompute the totals.
6. The open points listed in your part's checker brief: a verdict with evidence on each.

## 2. Output
/home/user/a11_audit_fieldwork/AU<n>_CHECK/A11_AU<n>_AUDIT_CHECK.md with:
- Header: part, Round 2, the draft file and its SHA-256 at your start, baseline 970aabf, algocore_system 5537631,
  IST times.
- Section A: record verdicts, one row per record (ID | verdict | note with file:line; for CORRECTED the exact change).
- Section B: disposition verdicts, one row per slice line (manifest ID | STUDY or item ID | verdict | note), then the
  E-ID and FH outcome check.
- Section C: proposed new records (full form) and missed items.
- Section D: intent-source re-search: one row per 5.1 family (how searched | what found | sources added); then the
  added sources (AU<n>C-IS-nnn) and the corrections to cited sources.
- Section E: inherited and added-side items check (one row each).
- Section F: the writer's sections 5 to 12, item by item; recomputed totals.
- Section G: the open points of your checker brief, one verdict each.
- Section H: summary counts (records CONFIRMED / CORRECTED / NOT SUPPORTED / OUT OF SCOPE; results that change;
  KNOWN DEFECT verdicts; severity corrections; slice lines CONFIRMED / CORRECTED; proposed new records; sources added);
  your clone checks at the end; your scope notes for Claude.
- Section I: records observations (STUDY statements or other records found wrong; not counted; nothing changed).

## 3. Saving and hand-back
Saving, logging and backup exactly as BRIEF_AUDIT_COMMON section 8, in your folder (START_LOG.md, PROGRESS_LOG.md):
save, log and back up after every 5 records checked, every section, and at least every 15 minutes. End with a short
hand-back: files written; counts of section H; results that change; KNOWN DEFECT verdicts; proposed records; clone
checks at the end; the last "SAVED AND VERIFIED" line.
