# A09 ASSEMBLY — THE STUDY AND ITS EVIDENCE FILES (task brief; read BRIEF_COMMON.md first)

Rama decided on 01-Dec-2026 that a helper assembles, a second helper checks the assembly, and Claude then checks it
independently (a clarification of D-44's working method, to be recorded at the next register commit).

## Inputs
- The seven checked parts in /home/claude/a09_fieldwork/P01 to P07: each a DRAFT and a CHECK file. Where a CHECK
  marks a statement CORRECTED, the CHECK's wording and lines govern; NOT SUPPORTED statements are dropped (none
  expected); each CHECK's omissions are added as new statements.
- Governing records in /home/claude/algocore_system (read only): Decision Register D-44 (boundaries P1-P5 and method);
  Master System Investigation Index entry A09; Document 04 (section 4), Document 07 (sections 3, 5), Document 08; the
  Topic Completion Register entry A09; the approved A01-A08 RECONCILED TOPIC RECORDS. Model documents (form only, not
  content): the approved A08 STUDY and its evidence files in
  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A08_TECHNICAL_ANALYSIS_SR_AND_RETEST_CONTEXT/ (and the
  A07 ones). Follow their header fields (Status, Date, Revision history, Purpose and scope, Source, Related documents),
  section pattern, labels and evidence-index style.
- Claude's first checkpoint (inventory and call-site map): /home/claude/work/CLAUDE_A09_FIRST_CHECKPOINT_2026-12-01.txt
  and its addendum CLAUDE_A09_FIRST_CHECKPOINT_REV1_ADDENDUM_2026-12-01.txt (read only).

## Outputs (all in /home/claude/a09_fieldwork/ASSEMBLY/; status DRAFT; date = the IST date when written)
1. evidence/ files, one per part, each the part's statements with the CHECK applied (corrected wording in place, each
   corrected statement marked "(corrected at check)"; omissions added as new statements numbered after the last, marked
   "(added at check)"); same statement IDs as the parts so cross-references hold:
   A09_PRICE_DERIVATION_AND_PRICE_MATH_<date>.md (P01); A09_POSITION_SIZER_<date>.md (P02);
   A09_RISK_ENGINE_AND_PROCESSOR_CAPS_<date>.md (P03); A09_FUND_MANAGER_LIFECYCLE_<date>.md (P04);
   A09_LEDGER_REHYDRATION_INVARIANT_AND_DRIFT_<date>.md (P05); A09_GOVERNOR_ALLOCATOR_AND_SHADOW_ENGINE_<date>.md (P06);
   A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_<date>.md (P07); plus A09_SOURCE_FILE_INVENTORY_<date>.md (from the
   checkpoint's sections 2-3, re-verified against the code) and A09_PRIOR_TOPIC_HANDOFFS_<date>.md (the 76 owner-row
   items, the 22 Open Issues entries and the related records, from P07's matrix as checked).
   Each evidence file: header (Status DRAFT, Date, Purpose, Source = baseline 970aabf3c78d777d9d34549e021f7c8e756c7bdb,
   Related documents), then the statements. Drop working notes addressed to "the lead".
2. A09_STUDY_<date>.md, on the A08 STUDY's form: 1 purpose, scope (index entry A09 and D-44 P1-P5), exclusions, fixed
   baseline, method (parts, helpers, checks; the assembly method as Rama decided), runtime evidence limit, labels,
   changes after the last recorded deployment, where the direction's requirements are answered, security restriction;
   2 A09 in brief; 3 price derivation and price math; 4 the position sizer; 5 the risk engine and the processor's cap and
   direction rules; 6 the fund manager's reservation, commit and release; 7 ledger, rehydration, invariant, drift and
   broker sync; 8 governor, performance allocator and shadow engine; 9 configuration (committed, code default,
   production UNKNOWN); 10 wiring, threads, locks, failure, missing or invalid data, restart across A09; 11 the values
   A09 hands to A10, A11, A12, A13, A18 (interface only); 12 documents, legacy records and tests against the code; intent
   sources and their conflicts; 13 inherited items (76 items, 22 open issues, related records; nothing re-owned or
   reclassified; A06-09 OPEN; A08-29 not answered; A01-12 facts only; shadow_trades ownership OPEN); 14 cross-topic
   boundaries and handoffs (incl. the PLACEMENT_FAILED routing point P02-S183/P03-S145 left open between A06 and A09);
   15 points the AUDIT may examine, and what cannot be established (with the evidence that would settle it); 16 draft
   questions about intent for Rama (neutral, no preselected answer; incl. the focused questions of ChatGPT's direction
   REV3 section 6 where facts now exist: A07-06 capital metrics; active reservations; shadow_trades ownership; RP-09 is
   settled by D-44 P4; A01-12 and A08-29 not re-asked); 17 evidence index (the A09 paths at the baseline; the evidence
   files). No finding is classified MATCH/ISSUE in the STUDY (that is the AUDIT's job). Every sentence traces to part
   statement IDs (cite them, e.g. "(P04-S062)").
3. A short ASSEMBLY_NOTES.md: counts per part (statements kept, corrected, added), any conflict between parts and how
   the text states it, and residual doubts for the checker.

## Rules
- No new facts beyond the checked parts except where you re-read the code to resolve a conflict between parts; then
  cite the lines and list it in ASSEMBLY_NOTES.md.
- Keep FACT / INTERPRETATION / HISTORICAL / UNKNOWN / OPEN QUESTION labels; production values UNKNOWN.
- Save and back up after each evidence file and after each STUDY section (backup_wip.sh "ASSEMBLY <item>").

## Checker of the assembly (second helper)
Checks every STUDY sentence against the evidence files and part statements it cites (and the code where a sentence
re-reads it), runs completeness scripts (every part statement either cited in the STUDY or deliberately left to the
evidence files; every CORRECTED wording carried; every ID resolves; counts), and writes ASSEMBLY/A09_ASSEMBLY_CHECK.md:
per section CONFIRMED / CORRECTED (exact replacement text) / NOT SUPPORTED, plus omissions and residual doubts. The
checker does not edit the STUDY; Claude applies the corrections in the independent check.
