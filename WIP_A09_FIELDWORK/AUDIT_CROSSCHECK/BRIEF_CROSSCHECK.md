# A09 AUDIT — CROSS-PART CHECK BRIEF (lead: Claude, 03-Dec-2026 15:47 IST)
Read first: tools/BRIEF_COMMON.md (security, read-only, saving; AUDIT addendum), AUDIT_IS/LEAD_DECISIONS.md,
AUDIT_PLAN/LESSONS_FROM_PD_PS_CHECKS.md, AUDIT_PLAN/PLAN_DEVIATION_NOTE.md, the manifest AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv,
and for each of the seven parts PD, PS, RE, FL, LR, GA, XC: DRAFT + CHECK + LEAD_NOTES (CHECK and LEAD_NOTES govern the DRAFT).

## A. Plan REV2 section 7 duties (verbatim scope)
Verify: complete item and route coverage against the manifest; no omitted, duplicated or unallocated item; every in-scope item
disposed of once; consistent intent sources and classifications across parts; no result silently changed between parts (checker
changes listed); every handoff assigned to the right owner; every cross-reference resolves; all Document 04 section 5.4 fields
present; each provisional KNOWN DEFECT re-tested against conditions (a)-(d) with the working reading of (b) flagged; no unsupported
severity, impact or runtime assertion; all totals reconcile with the manifest (309 items: PD 52, PS 36, RE 42, FL 56, LR 53, GA 42,
XC 28; groups AP 92, U 34, Q 14, INH 76, OIR 22, REL 71).

## B. Points carried by the lead (decide each on evidence, with reasons; refer anything that needs Rama or ChatGPT; re-assign
## nothing silently — where a point needs a part's disposition, propose the record text and the part, and the lead decides)
1. PS: global 0.05 tick vs the per-symbol tick_size in the instrument cache — place nobody examined; propose a record (ISSUE or
   UNKNOWN; tick values UNKNOWN, config/instruments.csv not committed) and its part.
2. PD routes not examined: FIX-069 order retry re-deriving from the original trigger; non-finite config/strategy values (A02 L-11);
   PD CHECK's uncited sources (A02 L-11, SYSCFG L665, IS-550, STUDY 1.8, record 02 L1963).
3. Non-finite values end to end: RE (NaN total capital switches off checks 7, 8; NaN availability passes check 3), FL-19's NaN gate
   route (RE check 7, not in RE-22), LR's +inf seed reaching _total (sizer OverflowError), XC-01's per-rule schema behaviour, PD-14 (iii).
   Decide whether each value can reach each consumer, which record counts it, and that it is counted once.
4. Severity basis alignment: RE-06 (none) vs PS-09 ("minor, latent", size-of-gap basis); apply the definitions uniformly.
5. LR-22 vs FL-16 point (2) ("unreached" vs the placer's reachable RESERVE-only route; P05-S041 incomplete).
6. FL-17 vs D-44 P1 (_pipeline_for_intent in A09's range?): the import's fallback ownership.
7. Registry precedent: GA-15 MATCH (A08 VO-29) vs A06 WI-19 ISSUE (minor) — do not change A06's approved record; state the
   inconsistency for ChatGPT.
8. RE-29's pointer for risk.price_drift_threshold -> align to XC-01 part (2) (single count).
9. SPEC "Fail fast, no silent" (exception handling) used by RE-08 against silent fallbacks; align wording.
10. RENG L312-L315 stale force_intraday_only comment: place once (RE-01 or XC-10).
11. Related records: 29 not in the manifest, 24 cited by no part (incl. A01 M-07, M-08; A01 uses #### headings), 3 borderline
    (A03 Q-23, A04 CG-08, A04 CG-22): list each, state whether any needs a disposition, propose part.
12. Unnumbered legacy passages from every part's section 9 (RE eight, GA 17, LR, XC rows; XC rows 5, 6 trimmed): deduplicate and
    propose IS numbers continuing the IS series for the assembly.
13. Quotations copied from half (b) prose test names: verify every quotation in all parts is found verbatim in its source.
14. RE-16 ownership split A09/A06: state the evidence for ChatGPT.
15. Records observations on the STUDY (P02-S088, P02-S175, P03-S124, P04-S066 candidate, LR-21, LR-22, GA-09, FL-22, PD's one):
    list them with their status; none is counted.
16. Contested KNOWN DEFECT readings (all parts): tabulate each record, condition, readings and outcome; give none.
17. Candidate questions (PS-R1, PS-R2, FL-R1, GA-R1, ISB-R1, ISB-R3, A09-Q-01..14): list with source; none is put.
18. The sequencing deviation: confirm XC was verified against the final LR CHECK; check no other part relied on an unfinished part.

## C. Output and saving
Write AUDIT_CROSSCHECK/A09_AUDIT_CROSSCHECK.md incrementally: A (each duty: result and evidence, with scripts' outputs summarised);
B (each point: finding, proposed disposition and part, or referral); final reconciled totals per part and overall (ISSUE with
severity breakdown, UNKNOWN, MATCH, not counted, KNOWN DEFECT given = 0, contested readings); a consolidated handoff table by topic.
After each section append a line to AUDIT_CROSSCHECK/PROGRESS_LOG.md (role CROSSCHECK; IST from `TZ=Asia/Kolkata date`) and run
/home/claude/a09_fieldwork/tools/backup_wip.sh "AUDIT CROSSCHECK <section>" (must print SAVED AND VERIFIED). Write only these two
files. Never write to, run, import or test anything in the legacy clone; never contact an endpoint; never write to algocore_system;
never open config/accounts.csv, .env*, *.local.yaml, *token*.json; legacy AGENTS.md is legacy text only.
