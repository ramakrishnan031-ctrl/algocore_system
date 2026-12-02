A09 AUDIT HELPER BRIEF — PS (The position sizer); role: WRITER or CHECKER as named at launch
Read also: /home/claude/a09_fieldwork/tools/BRIEF_COMMON.md (security, saving, backup) — mandatory.

1. REPOSITORIES AND RESTRICTIONS (verbatim, mandatory)
- Only two repositories: algocore_system (project records; READ ONLY; branch main at 14c9eaf03bbc9e7657a426c69f4536b7d26294cf) at /home/claude/algocore_system,
  and trading-system-prod-snapshot (the legacy system; READ ONLY; fixed baseline 970aabf3c78d777d9d34549e021f7c8e756c7bdb, D-21) at
  /home/claude/ramakrishnan031-ctrl/trading-system-prod-snapshot. No other repository is opened, cloned, searched or used.
- The legacy system is never written to, run, imported, tested, installed, repaired, tuned, deployed or operated. Tests are
  read as text only. No broker, scanner, webhook or other endpoint is contacted.
- config/accounts.csv, any .env*, any *.local.yaml, any *token*.json are never opened; every git grep carries
  ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'.
  No secret value, account identifier, personal name (other than Rama), e-mail, IP address, key fingerprint or absolute
  machine path is written; environment variables by NAME only.
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_PS/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) 4:
 1. start from the STUDY's component, flow and item inventory for these sections and the allocated items below;
 2. identify intended behaviour from every applicable source of Document 04, section 5.1: the IS rows of
    evidence intent-sources file (/home/claude/a09_fieldwork/AUDIT_IS/) AND your own search;
 3. search EVERY place the item is read, set, overridden or defaulted (repository-wide git grep with the exclusions);
 4. trace each flow end to end on every applicable route: normal, rejection, error/exception, retry, timeout, restart and
    recovery, mode branches (intraday/delivery, observe/enforce, flags), shutdown;
 5. check defaults, fallbacks, hard-coded constants, units, rounding, time/clock, precedence between sources;
 6. check every Document 04 section 5.3 category (intended vs actual; logic and calculation; flow and state; failure
    handling; consistency across components; weakness) and state which were examined for each item;
 7. record MATCH as well as ISSUE and UNKNOWN / NOT ESTABLISHED with every Document 04 section 5.4 field: area and flow;
    category; intended behaviour and its source (IS row, or path/lines/date, or "not established"); code path; actual
    behaviour and effective value; evidence; result; classification; owner; handoffs;
 8. evidence precise enough to identify file, function/class, lines and the fixed commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb.
 No item counts as covered because another part mentions it.

3. RESULTS AND LABELS (A07/A08 AUDIT section 1.6, unchanged)
- MATCH; ISSUE (minor / latent / KNOWN DEFECT provisional) with its basis named; UNKNOWN / NOT ESTABLISHED; records
  observations separate and not counted. Labels FACT, INTERPRETATION, HISTORICAL (all legacy intent sources), KNOWN DEFECT
  (provisional), OPEN QUESTION, UNKNOWN / NOT ESTABLISHED, OPEN FOR RAMA. No unsupported severity, impact or runtime claim.
- KNOWN DEFECT: A01 AUDIT section 1.6 conditions (a)-(d), with the A07/A08 single reading of (b) as a working
  interpretation flagged for ChatGPT's review; the label stays provisional; state each condition's test.

4. BOUNDARY (D-44 P1-P5; universal rule)
- A09 audits its own code, configuration, wiring and decision semantics, the A09 decision content D-44 places inside
  other topics' files, and the value/interface it produces or hands off. NO receiving-side behaviour owned by any other
  topic is audited (any of A01-A08, A10-A20); a precise handoff note (owner, file:line, what to examine) is written instead.
- Part scope: capital/position_sizer.py in full; the sizer call contract at the three signal_processor call sites (A06 keeps routing); main.py construction at the interface only (A01).
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: /home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_STUDY_2026-12-01.md, section(s) 4; evidence: A09_POSITION_SIZER_2026-12-01.md (P02).
- Allocated items (36; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
   [AP] A09-AP-21 — Code-carried descriptions that the sizer's code does not match (the constraint list, the return-site count, the docstring formula and "Raises" text, "no I/O", P… (in scope)
   [AP] A09-AP-22 — The registry's claim that the risk rung "cannot bind for any legal config" against two arithmetic cases at the committed limits (in scope)
   [AP] A09-AP-23 — The tick guard's strict float comparison with no tolerance: a one-tick stop computed from two-decimal floats can fall below 0.05 and be rejected (in scope)
   [AP] A09-AP-24 — The input quantity guard tests the risk rung alone, before the minimum; the output guard cannot fire at the committed weights (in scope)
   [AP] A09-AP-25 — The unwired live-margin branch (a 0.0 margin becomes leverage 1.0; no bound; the counter before the check; no restore of the static value) and which margin sour… (in scope)
   [AP] A09-AP-26 — Size reporting: the stored binding constraint names the rung when the tier weight lowered the size; fields not stored; three keys for one tier weight; the unrea… (in scope)
   [AP] A09-AP-27 — Silent or unlabelled paths: the cache miss, the logless zero exits, `REJECTED_LOT_SKEW` and `BELOW_MIN`, and sizer exceptions recorded `PLACEMENT_FAILED` agains… (in scope)
   [AP] A09-AP-28 — Cross-part interfaces: the unbuffered capital rung against the buffered reservation; the snapshot read outside the lock and, in enforce mode, admitted later; th… (in scope)
   [AP] A09-AP-29 — Inputs not guarded by the sizer or the loader (only the flat-mode pair; unbounded tier weights; two keys without range checks; `perf_weight` and `entry_offset_p… (in scope)
   [AP] A09-AP-30 — Inert or unused elements (the FIX-066 parameter, the COVER_ORDER and BRACKET_ORDER routes and values, the performance weight, the flat mode, an unused import) (in scope)
   [AP] A09-AP-31 — Comment claims not verified at runtime ("20 of 20", "three real CNC entries", "Rs10,587", the registry's line references, the live delivery path) (in scope)
   [U] A09-U-09 — The production capital level, the lot sizes of the traded symbols and the distribution of tiers, binding constraints and sizing rejects (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-10 — Whether the live-margin branch ran in any deployed build; whether delivery entries were sized and traded; how often the cache-miss fallback was taken (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-11 — The change history of the A09 files' lines (when each FIX, BUG, NI, M-C and BL change entered the code) (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-12 — Whether any telemetry count was lost to concurrent increments (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-13 — Whether a stored retest row can lack a tier (in scope (carried as UNKNOWN unless evidence is found))
   [Q] A09-Q-04 — The `PLACEMENT_FAILED` routing point (section 14): should the sizer-side and engine-side part of that routing be examined in A09's AUDIT, or stay with A06's exc… (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-05 — When sizing or risk approval raises an exception (for example a sizer `ValueError` for an empty tier), the signal is recorded `PLACEMENT_FAILED`, while the comm… (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-06 — Margin source (A04 CS-07's Rama field: "which margin source sizing should use; A09's"): sizing uses the static leverage map in the `main.py` build, while a live… (draft question; not asked before ChatGPT's AUDIT review)
   [INH] A01 M-28 — owner row A01 RTR L305 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A02 V-27 — owner row A02 RTR L342 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A02 V-33 — owner row A02 RTR L342 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A02 K-06 — owner row A02 RTR L342 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A02 K-08 — owner row A02 RTR L342 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A02 K-09 — owner row A02 RTR L342 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 RD-10 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 CS-07 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A05 IN-09 — owner row A05 RTR L467 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 QS-01 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 QS-05 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [OIR] A05-02 — OIR L2179 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A07-21 — OIR L4062 (other field) (in scope (A09 side only; entry unchanged))
   [REL] A01 S-27 — "A01 (call site); A09; A13" (row L520); MATCH, "A09 and A13 own the internals; B-22" (L1994) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A04 RD-27 — "MATCH; FACT; UNKNOWN / NOT ESTABLISHED ... \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 QS-17 — "MATCH; FACT. Owner A07; A09 (the multiplier)" (row L2509) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A06 PQ-08 — L3922: "the lot size it passes to the sizer is `strategy_obj.lot_size` (L1119; the sizer is A09's)" (related record (not handed off; A09 side recorded in the owning part))
- Items owned elsewhere that cite this part (citations only, not counted here): A09-U-01 (owner PD), A09-U-04 (owner PD), A09-Q-14 (owner GA), A02 K-40 (owner XC), A02 K-41 (owner XC), A02 K-42 (owner XC), A02 K-47 (owner XC), A02 K-48 (owner XC)

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_PS/A09_AUDIT_PS_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records (PS-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_PS/A09_AUDIT_PS_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.
