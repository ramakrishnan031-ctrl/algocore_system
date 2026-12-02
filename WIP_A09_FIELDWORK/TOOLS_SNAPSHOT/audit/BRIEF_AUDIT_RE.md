A09 AUDIT HELPER BRIEF — RE (The risk engine and the processor's cap and direction rules); role: WRITER or CHECKER as named at launch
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
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_RE/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) 5:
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
- Part scope: capital/risk_engine.py in full; in signal_processor only _enforce_strategy_position_cap, _pipeline_for_intent, _enforce_one_trade_per_symbol_direction and the A09 semantics of the admission order under portfolio_lock (A06 keeps the in-flight counter, status writes, routing); the PLACEMENT_FAILED routing point (P02-S183/P03-S145) stays an OPEN boundary between A06 and A09: audit the A09 side (exception contract) only.
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: /home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_STUDY_2026-12-01.md, section(s) 5; evidence: A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md (P03).
- Allocated items (42; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
   [AP] A09-AP-32 — Code-carried descriptions that the engine's code does not match (RE2, RE3, RE14, "takes NO defaults", "stateless", the rule's "one COMPLETED trade" and the othe… (in scope)
   [AP] A09-AP-33 — Book scope of the caps: the global open-position cap is not portfolio-wide for delivery entries (5 to 8 concurrent positions by arrival order); delivery entries… (in scope)
   [AP] A09-AP-34 — Concurrency: no reservation term in the delivery branches; checks 9 and 10 and the direction rule read trade rows only; the legacy total's double count; 13 to 1… (in scope)
   [AP] A09-AP-35 — Units and thresholds: check 3 weaker than the reservation's buffered test; the sector cap in margin, mixing buffered and unbuffered margins and unreachable at t… (in scope)
   [AP] A09-AP-36 — Silent or permissive defaults and fallbacks (the switches' schema defaults, the sector-mode coercion, an absent count method giving 0, the private reads with de… (in scope)
   [AP] A09-AP-37 — Controls in observe or shadow mode at the committed files (the sector cap; the unrealized term), whose comments make Rama's explicit approval the condition for … (in scope)
   [AP] A09-AP-38 — Failure routing and logging: engine exceptions recorded `PLACEMENT_FAILED`; `RISK_BROKER_ERROR` unreachable; per-call WARNINGs not rate-limited (OPEN QUESTION, … (in scope)
   [AP] A09-AP-39 — The symbol-direction rule against A06 ET-05 and Ruling 2: on at the committed files, per book and day-scoped, beside the cooldown and check 10 (ET-05 already ma… (in scope)
   [AP] A09-AP-40 — Cross-part and cross-topic pointers (the strategy tag and the SL-M buffer, P04; the realized P&L and RESET_PNL, P05; the sizer's bucket, P02; the allocator's fr… (in scope)
   [U] A09-U-14 — The production distribution of the risk statuses and whether the engine's edge cases occurred (the double count, the delivery windows, a sector crossing, MTM fr… (in scope (carried as UNKNOWN unless evidence is found))
   [Q] A09-Q-07 — The open-position cap: `max_open_positions` (5) counts every position and reservation of both books for an intraday entry, while a delivery entry sees only the … (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-08 — Controls in observe and shadow mode: the sector cap logs only (`sector_cap_mode: observe`) and the daily-loss limit's unrealized term is computed in shadow (`da… (draft question; not asked before ChatGPT's AUDIT review)
   [INH] A03 P-07 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 P-12 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 P-13 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 P-14 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 Q-42 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A05 IR-06 — owner row A05 RTR L467 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 ET-05 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 XA-01 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [OIR] A03-32 — OIR L1201 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A03-33 — OIR L1216 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A05-47 — OIR L2824 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A06-02 — OIR L3030 (Owner) (in scope (A09 side only; entry unchanged))
   [REL] A03 P-22 — "A03; A09" (MATCH; A03 AUDIT L1778) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-23 — "A03; A09" (MATCH; L1779) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-25 — "A03; A09" (MATCH; L1781) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A06 EV-20 — "A06; A09 (the lock); A03" (MATCH; A06 AUDIT L4919) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 K-49 — "A09, A06, A10, A20" (MATCH (13); ISSUE K-08 for `price_drift_threshold`; A02 AUDIT L2316) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 L-42 — "A02" (MATCH; A02 AUDIT L524) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 F-20 — "A02." (A02 AUDIT L1630) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 F-41 — "A20; A02 (values)" (MATCH; A02 AUDIT L1740) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-16 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-17 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-19 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-24 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A05 IN-15 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A06 ET-06 — "A06 (the throttle's admission order); A07 and A09 (the admission decisions before it, decision B); A18 ..." (A06 AUDIT L5152) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 RP-04 — "A06 (ET-06; the throttle); A07 (...); A09 (the admission decisions after screening); A04 (the limiter); A03 (the store); A15 (the recorder)." (A07 AUDIT L3597) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 RP-14 — "A06 (the claim); A07 (no guard of its own, as designed); A09" (row L3734) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 SX-17 — "A07 (the executor); A06 (...); A09 (admission decisions after screening)." (A07 AUDIT L2053) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A06 EV-11 — L4743: "only the later admission checks (A09's) could stop a second order" (related record (not handed off; A09 side recorded in the owning part))
- Items owned elsewhere that cite this part (citations only, not counted here): A09-U-01 (owner PD), A09-U-11 (owner PS), A09-U-31 (owner XC), A09-Q-04 (owner PS), A09-Q-05 (owner PS), A01 C36d (owner PD), A02 K-08 (owner PS), A06 EV-10 (owner GA), A07 RP-18 (owner PD), A05-48 (owner XC), A01 S-27 (owner PS), A02 K-40 (owner XC), A02 K-41 (owner XC), A02 K-42 (owner XC), A03 R-42 (owner LR), A06 EV-19 (owner XC)

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_RE/A09_AUDIT_RE_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records (RE-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_RE/A09_AUDIT_RE_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.
