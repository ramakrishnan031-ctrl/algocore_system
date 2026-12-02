A09 AUDIT HELPER BRIEF — GA (Governor, performance allocator and shadow engine); role: WRITER or CHECKER as named at launch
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
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_GA/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) 8:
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
- Part scope: capital/strategy_governor.py, performance_allocator.py, shadow_engine.py in full; the builder and its call site are A01's (D-44 P3; A07 IC-011 not closed); shadow_trades ownership (A03 H-49) not decided; A07-06 groundwork: facts and the A09 side only, no defect invented; compute_strategy_metrics.py is A07's (cite only; A07-33 cite only).
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: /home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_STUDY_2026-12-01.md, section(s) 8; evidence: A09_GOVERNOR_ALLOCATOR_AND_SHADOW_ENGINE_2026-12-01.md (P06).
- Allocated items (42; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
   [AP] A09-AP-84 — The governor's stated lifetime against the code: a set never cleared; the cutoff's two jobs; the D3 ruling (the pause "should PERSIST") and the "INTERIM WORDING… (in scope)
   [AP] A09-AP-85 — The governor's measures: the `updated_at` day key; gross P&L; realised results only; the average over losing dates only; a calendar-date lookback; no mode filte… (in scope)
   [AP] A09-AP-86 — The governor's failure and edge handling: fail-open beyond database errors; a silent 12:00; unbounded parameters; no lock (two checks can each pause and alert);… (in scope)
   [AP] A09-AP-87 — The builder's `None` branch, not reached through the loader, against A01 W-23's record (A01's reading; W-23 unchanged) (in scope)
   [AP] A09-AP-88 — The allocator's texts against its code, and the configuration and comments that describe it as working although it is never constructed (in scope)
   [AP] A09-AP-89 — The shadow engine's texts against its code and wiring, and its behaviour if it were built (in scope)
   [AP] A09-AP-90 — The capital-metrics populations of the governor, the allocator and the metrics script (groundwork for A07-06; not a finding) (in scope)
   [AP] A09-AP-91 — Records points: A03 H-10 item 3's method name; the effect registry's older line reference for the governor (in scope)
   [U] A09-U-28 — Whether, when and for which strategies the governor paused or rejected; whether its alerts were delivered; whether two checks made the same pause; whether the p… (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-29 — Whether closed rows had `updated_at` moved later, CLOSED_MANUAL rows existed, money fields stayed NULL, PAPER and LIVE rows shared a database; the host's time z… (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-30 — Whether any deployed variant built `ShadowEngine` or `PerformanceAllocator`; whether `shadow_trades` held rows; whether the gate and retest governor and strateg… (in scope (carried as UNKNOWN unless evidence is found))
   [Q] A09-Q-01 — Capital metrics (focused question; Open Issues A07-06): your note of 24-Nov-2026 says "Capital metrics may have a bug". The governor, the performance allocator … (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-03 — The shadow engine and `shadow_trades` (focused question; A03 H-49): the index gives `capital/shadow_engine.py` to A09 and gives A18 the shadow and allocation ex… (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-09 — The governor's pause: the pause is held in memory only, so a restart drops it; the alert says so ("UNLESS the service restarts"), the docstring says "for the re… (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-14 — The performance weighting: the configuration says `dynamic_by_winrate: true` and the boot print shows "x perf_weights", while the performance allocator is never… (draft question; not asked before ChatGPT's AUDIT review)
   [INH] A03 H-10 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 H-49 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 R-13 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A05 XC-06 — owner row A05 RTR L467 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 EV-10 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 SL-08 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 SL-09 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 SL-12 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [OIR] A03-17 — OIR L976 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A05-55 — OIR L2944 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A06-08 — OIR L3120 (Owner) (cite only (decided by Rama, D-38); entry unchanged)
   [OIR] A07-03 — OIR L3792 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A07-05 — OIR L3822 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A07-06 — OIR L3837 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A07-02 — OIR L3777 (other field) (cite only (A07's own entry; A07-33 names A09 outside its Owner field, A07-02's Owner names A07 only); entry unchanged)
   [OIR] A07-33 — OIR L4242 (other field) (cite only (A07's own entry; A07-33 names A09 outside its Owner field, A07-02's Owner names A07 only); entry unchanged)
   [REL] A03 R-12 — "A12, A09; A03 (storage format of the time stamps)" (ISSUE (latent); L2560-2572) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 R-15 — withdrawn; pointers only, not counted (L2599 onward) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A06 PQ-20 — "Owner A06 (call sites); A01 (the class ...)" (MATCH; A06 AUDIT L3997) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 K-72 — "A09" (MATCH (4); A02 AUDIT L2339; the display default handed to A15, L2383) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 L-12 (items 3 and 4) — "A02." (ISSUE; A02 AUDIT L366-387) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 SL-13 — "A07 (the script); A03 and the writers' owners (the updates)." (A07 AUDIT L958) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 IC-011 — IC-011: OPEN QUESTION on the owner cells of A01 W-23, A01 S-53 and A04 CS-31 (A07 intent-sources file L720); XS-17: records observation (A07 AUDIT L4290) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 XS-17 — IC-011: OPEN QUESTION on the owner cells of A01 W-23, A01 S-53 and A04 CS-31 (A07 intent-sources file L720); XS-17: records observation (A07 AUDIT L4290) (related record (not handed off; A09 side recorded in the owning part))
   [REL] D-38 — Open Issues A06-08, Decision AGREED (D-38, reading (b)); its Owner field names A09 (the strategy governor) among the calls before the screening call (context only (Decision Register decision; owner: Rama's decision, A06/A07 boundary))
   [REL] A01 W-23 — "A01 (call site); A09, A07" (row L532); MATCH (L2006) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-05 — "A03 (the setters); A11 (the retry manager); A12 (stuck-EXITING reader); A09 (governor windows)." (A03 AUDIT L1632) (related record (not handed off; A09 side recorded in the owning part))
- Items owned elsewhere that cite this part (citations only, not counted here): A09-U-01 (owner PD), A09-U-11 (owner PS), A09-U-31 (owner XC), A02 K-09 (owner PS), A03 H-04 (owner FL), A07 SL-30 (owner XC), A07 EG-01 (owner XC)

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_GA/A09_AUDIT_GA_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records (GA-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_GA/A09_AUDIT_GA_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.
