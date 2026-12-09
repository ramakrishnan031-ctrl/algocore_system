# A10 AUDIT HELPER — COMMON AUDIT BRIEF (read tools/BRIEF_COMMON.md first: security, boundaries, saving rules apply)

Authority: the A10 AUDIT part plan, Revision 3 (/home/claude/a10_fieldwork/A10_AUDIT_PART_PLAN_FOR_CHATGPT_AND_RAMA_2026-12-09.txt),
passed by ChatGPT and approved by Rama on 09-Dec-2026; D-48 (B1, B2); D-49 (Q1 (b), the seven-call carve-out, the eleven items).
Project records: algocore_system main at 2a4391357ff594a36077670da774dae2d0ade8be (read only). The committed STUDY and evidence are
in doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/. Legacy baseline
970aabf (read only; never run, import or test). Your allocated items: AUDIT_PLAN/A10_AUDIT_ALLOCATION_MANIFEST.tsv, rows whose
"part" column is your part. Model of form (not content): the approved A09 AUDIT (doc/.../A09_.../A09_AUDIT_2026-12-06.md), a part
section such as section 5; its section 1.6 and the A01 AUDIT section 1.6 for results and the KNOWN DEFECT rule.

## Method (Document 04, sections 5.1-5.4; Document 08, section 6) — for EVERY allocated item and every component and flow of
## your STUDY sections
1. Start from the STUDY's statements for your sections and your allocated items.
2. Intended behaviour: search EVERY Document 04 section 5.1 source family for your scope: configuration sources (YAML, JSON and
   CSV files, and environment variables identified by key — names only, never a value, D-07); strategy files; documents and the
   legacy technical records; comments and docstrings; function and variable names; log and alert texts; earlier approved records
   (A01-A09 RECONCILED TOPIC RECORDS, AUDITs, registers); Rama's recorded intent (registers, decisions). The STUDY's inventory
   (P5-S063 to P5-S075, evidence file 4 section 8) is a starting point, not a limit. Record which families you searched and how.
   Keep apart a source that STATES intent and evidence of ACTUAL behaviour (code is never an intent source for itself).
3. Search every place each value is read, set, overridden or defaulted (git grep with the mandatory exclusions).
4. Trace each flow on every route: normal, rejection, exception, retry, timeout, restart, shutdown, flag branches.
5. Check defaults, fallbacks, constants, units, rounding, time, precedence between sources.
6. Consider every Document 04 section 5.3 category for each item and state which you examined.
7. Record MATCH, ISSUE and UNKNOWN / NOT ESTABLISHED, each with every section 5.4 field: area and flow; category; intended
   behaviour and its source (file:line and date, or "not established"); code path (file, function, lines, 970aabf); actual
   behaviour and effective value; evidence; result; classification; owner; handoffs.
Results and labels: MATCH; ISSUE (minor / latent / KNOWN DEFECT (provisional), the basis named); UNKNOWN / NOT ESTABLISHED (runtime
without surviving evidence is never a defect or a match). KNOWN DEFECT only when the A01 AUDIT section 1.6 conditions (a)-(d)
are all met, each tested and stated; the label stays provisional. Records observations are separate and not counted. No
severity, impact or runtime claim without evidence. No V2 design, recommendation or fix.

## Boundaries (unchanged)
A10 audits its own code, configuration consumption, wiring and decisions, and the values it hands off. No receiving-side behaviour
of another topic is audited: write a precise handoff note (owner, file:line, what to examine) instead — A04 adapter and monitor
mechanics (B1: A10 only the entry-side consequences); A09 formulas and capital semantics (call sites, inputs, returns, A10's use
only); A11 all protective-leg placement and exits (Q1 (b)), except the seven carve-out calls, where A10 audits only the
caller-side facts (inputs, result, use of `placeable`, sequence); A12 square-off/reconciliation; A13 kill switch; A03 schema; A06
and A01 files as call sites only. The eleven D-49 items are A11 pointers, explained. Inherited items keep their ID, owner,
classification, status and treatment: you record A10's audit result on A10's side only; nothing is transferred or reclassified.

## Output: /home/claude/a10_fieldwork/AUDIT_<part>/A10_AUDIT_<part>_DRAFT.md
Sections: n.1 Scope, method and the intent-source search record (families searched, how, what was found); n.2 Disposition of
every allocated item (exactly once each: the record ID that covers it, or MATCH/ISSUE/UNKNOWN inline, or "pointer to <owner>"
with reason); n.3 ISSUE and UNKNOWN records (IDs <part>-01, <part>-02 ...; all 5.4 fields); n.4 MATCH records; n.5 Handoffs to
other topics; n.6 Totals (allocated items, records by result); n.7 Could not establish; n.8 Draft questions about intent for Rama
(plain wording; not asked here); n.9 Intent sources cited (file:line, family, what it states).
Save and back up: skeleton first; then after every section and at least every 15 minutes (BRIEF_COMMON).

## Checker role (a different helper from the writer; never your own work)
Read the writer's draft and check EVERY record and disposition statement by statement against the baseline code and the cited
sources: CONFIRMED / CORRECTED (correct text and evidence) / NOT SUPPORTED / OUT OF SCOPE. Also check: every allocated item
disposed of exactly once (script it against the manifest); the 5.4 fields present; the 5.3 categories considered; the KNOWN
DEFECT tests; the intent-source search (re-search every 5.1 family, environment variables by key included; add any relevant
source missed; check that intent and actual-behaviour evidence are kept apart); boundaries. Output
/home/claude/a10_fieldwork/AUDIT_<part>/A10_AUDIT_<part>_CHECK.md (A verdicts; B dispositions; C intent-source re-check; D missed
issues as <part>-M01 ...; E summary). Do not edit the draft.
