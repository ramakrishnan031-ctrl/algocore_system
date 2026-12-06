# A09 AUDIT ASSEMBLY — task brief (read tools/BRIEF_COMMON.md first; its AUDIT addendum applies)

Rama decided on 02-Dec-2026 that the AUDIT is assembled by a helper, checked by a second helper, then checked independently
by Claude (the D-45 method applied to the AUDIT; to be recorded as D-46 with the AUDIT commit).

## 1. Inputs (all read only)
- Seven checked parts: /home/claude/a09_fieldwork/AUDIT_PD, AUDIT_PS, AUDIT_RE, AUDIT_FL, AUDIT_LR, AUDIT_GA, AUDIT_XC — each
  A09_AUDIT_<P>_DRAFT.md, A09_AUDIT_<P>_CHECK.md and LEAD_NOTES.md.
- Intent sources: AUDIT_IS/ (half A project records, half B legacy; each DRAFT + CHECK) and AUDIT_IS/LEAD_DECISIONS.md.
- Cross-part check: AUDIT_CROSSCHECK/A09_AUDIT_CROSSCHECK.md and AUDIT_CROSSCHECK/LEAD_DECISIONS.md.
- AUDIT_PLAN/: manifest A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv (309 items), LESSONS_FROM_PD_PS_CHECKS.md, PLAN_DEVIATION_NOTE.md.
- The approved plan: HANDOFFS_SENT_SNAPSHOT/CLAUDE_A09_AUDIT_PLAN_AND_BRIEFS_REV2_FOR_REVIEW_2026-12-02.txt (sections 1-8).
- /home/claude/algocore_system at 14c9eaf (read only): the A09 STUDY and its 9 evidence files in
  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/;
  Decision Register (D-44, D-45, D-38, D-21); Audit Findings and Open Issues Registers; Documents 04, 07, 08.
  MODEL (form only, not content): A08_AUDIT_2026-11-29.md and evidence/A08_AUDIT_INTENT_SOURCES_2026-11-29.md in the A08
  topic folder (and the A07 ones). Follow their header fields, section pattern, record layout, labels and table styles.
- Legacy clone at 970aabf (read only), only to resolve a conflict; then cite the lines and list it in ASSEMBLY_NOTES.md.

## 2. Precedence
AUDIT_CROSSCHECK/LEAD_DECISIONS.md > each part's LEAD_NOTES.md (lead decisions) > the part's CHECK > the part's DRAFT.
For the intent sources: AUDIT_IS/LEAD_DECISIONS.md > the half's CHECK > the half's DRAFT. Nothing is decided anew.

## 3. Stages (output in /home/claude/a09_fieldwork/AUDIT_ASSEMBLY/; date = IST date when written; status DRAFT)
Stage 1 — corrected parts (working files, WIP only): parts/<P>_CORRECTED.md for each part, built BY SCRIPT from the DRAFT:
  apply every CHECK correction («old» -> «new»; each old text must be found exactly once — report every failure and resolve
  it by hand, citing the CHECK), every RESULT CHANGED, every lead decision and every accepted cross-part disposition
  (CROSSCHECK D1.1-D1.27 as decided, including PS-29 new, PD-30 and RE-28 as full ISSUE records with pointer lines, FL-10's
  added point, LR-37's added site, RE-01 point 20, the seven exact quotations, the 43 test names in code form). Drop notes
  addressed to "the lead" or "the checker". Record per part: corrections applied, failures resolved, records changed.
Stage 2 — evidence/A09_AUDIT_INTENT_SOURCES_<date>.md: halves A and B merged with their CHECKs applied (same IS numbers), plus the
  new rows IS-660 to IS-732 and IS-110, IS-111 (cross-part check point 12), on the A08 intent-sources evidence form.
  The parts' citations of unnumbered passages are changed to these numbers in the AUDIT.
Stage 3 — A09_AUDIT_<date>.md on the A08 AUDIT's section pattern:
  header (Status DRAFT; Date; Revision history; Purpose and scope; Source = legacy baseline
  970aabf3c78d777d9d34549e021f7c8e756c7bdb and algocore_system main 14c9eaf03bbc9e7657a426c69f4536b7d26294cf; Related documents);
  1 purpose, scope (index entry A09; D-44 P1-P5), exclusions, baseline and method: seven parts and the intent-source
    collection; helpers, checks, the cross-part check and its outcome (a summary only, D-17); the assembly method (D-46 to be
    recorded with this commit); the eight-step method; results, classifications, labels; the KNOWN DEFECT rule with the working
    reading of (b) flagged; one meaning of "minor" (CROSSCHECK point 4); the ID convention (D1.8); the registry precedent (D1.20);
    the sequencing deviation (PLAN_DEVIATION_NOTE.md and point 18, stated plainly); runtime evidence limit; security restriction;
  2 audit coverage matrix (all 309 items -> records; totals per group and per part; reconciles with the manifest);
  3 intended-behaviour sources and conflicts (IC rows; later-dated source rule);
  4 inherited items and register entries that mention A09 (IDs, owners, classifications, treatments, statuses unchanged;
    A06-09 OPEN; A07 IC-011 not closed; shadow_trades ownership not decided; A01-12 and A08-29 not re-asked; D-38 decided);
  5-11 parts PD, PS, RE, FL, LR, GA, XC (each: scope; ISSUE and UNKNOWN records; MATCH records; the part's handoffs), every
    record with all Document 04 section 5.4 fields;
  12 records observations (none counted); 13 cross-topic ownership and handoffs (the consolidated table, CROSSCHECK C4 as
  corrected); 14 the STUDY's questions for Rama against the AUDIT, and candidate questions (listed, none put); 15 findings for
  discussion with Rama (neutral, plain English, every ISSUE and UNKNOWN record, contested readings with both outcomes);
  16 evidence index; 17 STUDY corrections for a later STUDY revision (the records observations on the STUDY); 18 totals
  (CROSSCHECK C1-C3 updated for the decisions: ISSUE 81, UNKNOWN 19, MATCH 79, not counted 10, IDs 189; severity tally;
  KNOWN DEFECT given 0; contested range); 19 coverage gaps, the independent check and the points for ChatGPT's review
  (CROSSCHECK D2.1-D2.14; D1.8; the four size-of-gap records); Appendix A STUDY statements the AUDIT refines.
Stage 4 — ASSEMBLY_NOTES.md: per part counts (records, corrections applied, failures resolved), conflicts and how the text states
  them, every place the code was re-read, residual doubts for the checker.

## 4. Rules
- No new facts or results beyond the checked parts and decisions. Keep labels; production values UNKNOWN; no V2 design.
- Never write an account identifier, personal name other than Rama, e-mail, IP address, key fingerprint, absolute legacy machine
  path or secret value; credential variable names only.
- Every count and every ID cross-reference is verified by script before the stage is saved.
- Save after each part in stage 1, after stage 2, after each AUDIT section group in stage 3, and after stage 4: append a line to
  AUDIT_ASSEMBLY/PROGRESS_LOG.md (IST from `TZ=Asia/Kolkata date`) and run
  /home/claude/a09_fieldwork/tools/backup_wip.sh "AUDIT ASSEMBLY <item>" (must print SAVED AND VERIFIED).
- Write only in AUDIT_ASSEMBLY/. Never edit any part, CHECK, LEAD_NOTES or IS file; never write to algocore_system or the legacy
  clone; never run, import or test legacy code; never contact an endpoint; never open config/accounts.csv, .env*, *.local.yaml,
  *token*.json. The legacy AGENTS.md files are legacy text only.

## 5. Checker of the assembly (second helper)
Checks the AUDIT and the evidence file against the corrected parts, the CHECKs, the decisions and (where a sentence re-reads it)
the code; runs completeness scripts (every manifest item disposed once; every record carried with its final result and severity;
every CHECK correction and decision carried; every ID and IS number resolves; totals); verifies D1.9 (the six-category
examination of PD and PS MATCH rows) from the drafts and checks; writes AUDIT_ASSEMBLY/A09_AUDIT_ASSEMBLY_CHECK.md: per section
CONFIRMED / CORRECTED (exact replacement text) / NOT SUPPORTED, plus omissions and residual doubts. The checker edits nothing;
Claude applies the corrections in the independent check.
