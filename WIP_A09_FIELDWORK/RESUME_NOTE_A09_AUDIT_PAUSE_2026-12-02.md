# RESUME NOTE — A09 AUDIT paused for the day (02-Dec-2026 18:17 IST)

## Where things stand
- algocore_system main: 14c9eaf03bbc9e7657a426c69f4536b7d26294cf (unchanged today; A09 STUDY committed; AUDIT not yet committed).
- Legacy baseline: 970aabf3c78d777d9d34549e021f7c8e756c7bdb (read-only, D-21).
- All AUDIT working files: branch wip/a09-fieldwork (folder WIP_A09_FIELDWORK/), temporary, never merged into main.
- AUDIT plan: REV2 approved by Rama (manifest AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv, 309 items).
- Model and effort for every helper: Opus 5.5, Max (Rama's choice). At most 2 helpers at a time.
- Rama's rule from 02-Dec 17:53 IST: LR and GA writers were NOT started today; continue tomorrow from step 1 below.

## Parts finished (writer + checker + lead decisions; the CHECK and LEAD_NOTES govern each DRAFT)
| Part | Items | After check | Notes |
|---|---|---|---|
| IS (intent sources) | — | A and B halves checked | AUDIT_IS/LEAD_DECISIONS.md |
| PD price derivation | 52 | ISSUE 15, UNKNOWN 2, MATCH 13, 1 obs | PD-30 MATCH->ISSUE; PD-06 (i), PD-11 (i) contested KD readings; PD-11 (ii) no severity word |
| PS position sizer | 36 | ISSUE 11, UNKNOWN 4, MATCH 13 | PS-04 not "latent"; tick-size place unexamined (to cross-part check) |
| RE risk engine | 42 | ISSUE 12, UNKNOWN 5, MATCH 14 | RE-28 MATCH->ISSUE; contested RE-02, 03, 04, 15, 28; RE-16 ownership A09/A06 |
| FL fund manager | 56 | ISSUE 19, UNKNOWN 2, MATCH 11, 1 obs | contested FL-01, 03, 13, 15; FL-20 UNKNOWN + candidate FL-R1 |
No KNOWN DEFECT given anywhere; every contested reading has both outcomes stated, flagged for ChatGPT.

## Remaining steps (in order)
1. LR writer + GA writer (pair 5). Tell the LR writer at launch: A09-AP-67 = A09-AP-41 (counted in FL-01) and A09-AP-83 overlaps
   FL-10's lock scope — count each once; LR records cross-references and does not re-count (see AUDIT_FL/LEAD_NOTES.md point 3).
2. LR checker + GA checker.
3. XC writer, then XC checker.
4. Cross-part check (one helper). Carried points: PS tick-size place (global 0.05 vs per-symbol tick_size); PD routes not examined
   (FIX-069 retry, non-finite config/strategy values, A02 L-11); RE non-finite gap (NaN capital switches off checks 7, 8; NaN
   availability passes check 3) with FL-19's NaN gate route; RE-06 vs PS-09 severity basis; RE section 9 eight unlisted passages;
   FL/LR double counts; uncited sources listed in the PD CHECK; quotations copied from half (b) prose test names.
5. Assembly helper -> assembly checker -> Claude's independent check (D-45 pattern).
6. ChatGPT's step-7 review of the AUDIT (all contested readings, ownership points, records observations and candidate questions
   PS-R1, PS-R2, FL-R1 go to it).
7. Commit the AUDIT as DRAFT with D-46 (AUDIT assembly method, Rama's choice) and the TCR update, after ChatGPT's PASS on the
   exact diff and Rama's one approval.
Then: step 8 issue discussion in batches, RECONCILED TOPIC RECORD, package approval, combined RTR rebuild (A01 to A09).

## How to launch a helper (template used today)
Writer: read tools/BRIEF_COMMON.md, tools/audit/BRIEF_AUDIT_<P>.md (role WRITER, section 6), AUDIT_IS/LEAD_DECISIONS.md,
AUDIT_PLAN/LESSONS_FROM_PD_PS_CHECKS.md; may read finished parts for form; write AUDIT_<P>/A09_AUDIT_<P>_DRAFT.md incrementally;
log + tools/backup_wip.sh after each section; hand-back summary.
Checker: same, role CHECKER; plus AUDIT_<P>/LEAD_NOTES.md; write A09_AUDIT_<P>_CHECK.md incrementally, save every ~8 records.
Before launching a checker, write AUDIT_<P>/LEAD_NOTES.md on the writer's open points.

## If the container was reset
Working tools are in TOOLS_SNAPSHOT/ on the WIP branch (backup_wip.sh, scan_identifiers.py, briefs, gen_briefs.py). Restore:
clone algocore_system (read-only, main), the legacy repo (read-only, checkout 970aabf), the WIP branch into
/home/claude/a09_backup_clone, copy WIP_A09_FIELDWORK/ to /home/claude/a09_fieldwork and TOOLS_SNAPSHOT/ to
/home/claude/a09_fieldwork/tools/. Handoff files already sent to ChatGPT are in HANDOFFS_SENT_SNAPSHOT/ (diff files omitted:
they are reproducible from main).

SUPERSEDED on 03-Dec-2026 17:07 IST by RESUME_NOTE_A09_AUDIT_PAUSE_2026-12-03.md
