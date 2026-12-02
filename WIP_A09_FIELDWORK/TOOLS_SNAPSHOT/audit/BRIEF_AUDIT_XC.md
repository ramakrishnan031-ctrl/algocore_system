A09 AUDIT HELPER BRIEF — XC (Configuration, wiring and cross-topic items); role: WRITER or CHECKER as named at launch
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
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_XC/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) 9, 10, 11, 13, 14:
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
- Part scope: the configuration A09 reads (committed, code default, effective; production UNKNOWN), threads/locks/clocks across A09, the values A09 produces or hands off (A09 side only), the inherited items and related records allocated here, records observations.
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: /home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_STUDY_2026-12-01.md, section(s) 9, 10, 11, 13, 14; evidence: A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md (P07), A09_SOURCE_FILE_INVENTORY_2026-12-01.md, A09_PRIOR_TOPIC_HANDOFFS_2026-12-01.md.
- Allocated items (28; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
   [AP] A09-AP-92 — Configuration and records points: the schema defaults that differ from committed values and the values passed nowhere (A02 K-08, K-09, L-42); the legacy attribu… (in scope)
   [U] A09-U-31 — The runtime figures that legacy documents give for A09 behaviour (pauses, rejections, "0 ever" counts, trade counts) (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-32 — Whether any signal's total fell on a rounding boundary that changed its tier and so its weight (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-33 — The completeness of the intent-source collection and of the related-records check (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-34 — Whether any A09 file changed after the last recorded deployment, whether the processor's evidence-capture commits touch the A09 decision content, and which comm… (in scope (carried as UNKNOWN unless evidence is found))
   [INH] A06 WA-06 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 SL-29 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 SL-30 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 EG-01 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 XS-08 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [OIR] A05-48 — OIR L2839 (Owner) (in scope (A09 side only; entry unchanged))
   [REL] A02 K-40 — "NO MATCH PART: K-05 \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 K-41 — "NO MATCH PART: K-05 \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 K-42 — "NO MATCH PART: K-05 \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 K-47 — "MATCH (9), FACT; ISSUE K-07 (2), K-08 (`slm_margin_buffer_pct`), K-10 (`max_allowed`) ... \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 K-48 — "MATCH (12), FACT; ISSUE K-08 (2), K-09 (3) \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 K-71 — "MATCH (4), FACT ... \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 RP-11 — "A02 (the configuration); A07 (its readers); A01, A06, A09, A18 (their keys)." (A07 AUDIT L3695) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 RP-21 — MATCH (row L3741): "the stages added later (the per-strategy window, the governor, the retest diverter, the re-anchor, ...)" (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 SX-30 — "MATCH. Owner A07; A09 (the decisions not taken here)" (row L2118) (context only (owner as written: "MATCH. Owner A07; A09 (the decisions not taken here)" (row L2118)))
   [REL] A06 EV-19 — row L4918: "strategy control (A07), per-strategy window (A01), governor (A09), each added later between the lookup and the screener" (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 QS-04 — L2369: "the tier's sizing effect is A09's"; also the Audit Findings Register (L1372) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 RP-01 — L3561: "after a pass, A06's and A09's later statuses" (context only (owner as written: L3561: "after a pass, A06's and A09's later statuses"))
   [REL] A08 XW-07 — L3237: records observation that lists A07 EG-01's Owner as naming A09 (context only (owner as written: L3237: records observation that lists A07 EG-01's Owner as naming A09))
   [REL] A07 focused question Q15 — L487 (section 2.6, "By focused question (Q1 to Q26)", L467): "The exact decision handed to A09; what A07 does not decide" (context only (owner as written: L487 (section 2.6, "By focused question (Q1 to Q26)", L467): "The exact decision handed to A09; what A07 does not decide"))
   [REL] A07 focused question Q18 — L490: "... the handoff to A09" (context only (owner as written: L490: "... the handoff to A09"))
   [REL] A07-SP-162 — L288, repeated L3534: "the multiplier is A09's" (context only (owner as written: L288, repeated L3534: "the multiplier is A09's"))
   [REL] A07-SP-167 — L293, repeated L3539: "a placement constraint A09 or A10 owns" (context only (owner as written: L293, repeated L3539: "a placement constraint A09 or A10 owns"))
- Items owned elsewhere that cite this part (citations only, not counted here): A09-AP-91 (owner GA), A09-U-01 (owner PD), A09-U-03 (owner PD), A09-U-06 (owner PD), A09-U-30 (owner GA), A09-Q-02 (owner FL), A09-Q-14 (owner GA), A02 V-33 (owner PS), A02 K-06 (owner PS), A02 K-08 (owner PS), A02 K-09 (owner PS), A05 IR-06 (owner RE), A06 PQ-02 (owner FL), A07 EG-24 (owner PD), A03-12 (owner FL), A03-17 (owner GA), A06-09 (owner PD), A07-21 (owner PS), A02 K-49 (owner RE), A02 K-72 (owner GA), A02 L-42 (owner RE), A07 RP-12 (owner PD), A06 PQ-08 (owner PS)

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_XC/A09_AUDIT_XC_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records (XC-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_XC/A09_AUDIT_XC_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.
