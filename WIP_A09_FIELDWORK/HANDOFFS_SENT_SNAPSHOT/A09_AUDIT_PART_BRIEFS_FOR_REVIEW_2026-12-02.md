A09 AUDIT — INTENT-SOURCE COLLECTION (IS; preparatory; not a technical part) — two halves, each a writer then a checker
Read also BRIEF_COMMON.md and sections 1, 3 and 4 of any part brief below (restrictions, labels, boundary): they apply.
(a) Project-records half: approved A01-A08 records and registers, the Master System Investigation Index, Documents 01-10,
    Decision Register items, and Rama's statements of intended behaviour (date, exact source or wording), for every A09
    area (STUDY sections 3-11). Rows IS-001.., IC-001.. (conflicts), RS-01.. (Rama's statements).
(b) Legacy-side half: configuration by key (YAML, JSON, CSV; env-var NAMES only); manuals, technical records, README and
    legacy docs; comments and docstrings; function and variable names; log and alert texts; dated labels and commit text
    (shallow clone: where available); tests stating expected behaviour (text only, never run). Start from the STUDY's
    section 12 and the P07 evidence file's intent-source list; rows IS-501.., IC-501.. (conflicts), CD-501.. (code-carried
    descriptions).
Each row: source (file:line or record and date), the A09 item(s) it bears on (manifest IDs), what it says, and whether
it STATES intended behaviour or only gives implementation evidence or historical context (a test, comment or name is
never by itself proof of intent). Conflicts side by side, none chosen; absence recorded as "not established".
Output: /home/claude/a09_fieldwork/AUDIT_IS/A09_AUDIT_INTENT_SOURCES_<half>_DRAFT.md; checker: ..._CHECK.md. Provenance:
algocore_system main 14c9eaf03bbc9e7657a426c69f4536b7d26294cf; legacy 970aabf3c78d777d9d34549e021f7c8e756c7bdb.


A09 AUDIT HELPER BRIEF — PD (Price derivation and price math); role: WRITER or CHECKER as named at launch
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
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_PD/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) 3:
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
- Part scope: orders/price_math.py in full; in A06's signals/signal_processor.py only the A09 decision content of D-44 P1: _derive_prices, _derive_target, the live-quote re-anchor price basis, A09's use of A08's retest band and buffer; A08 keeps the meaning of its values (A08-29 not reopened); A07 keeps the pre-fill circuit rule, A09 audits DEFAULT_CIRCUIT_MARGIN_PCT and clamp_exit_into_band's math only (D-44 P4); A10 keeps the post-fill clamp use.
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: /home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_STUDY_2026-12-01.md, section(s) 3; evidence: A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md (P01).
- Allocated items (52; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
   [AP] A09-AP-01 — The module's "single source of truth" claim against the inline copies of the stop, target and marketable-exit formulas (in scope)
   [AP] A09-AP-02 — `DEFAULT_TICK`'s comment ("only the fallback ... recovery paths, tests") against its explicit and default use on live exit paths (in scope)
   [AP] A09-AP-03 — `round_to_tick`: the unvalidated, case-sensitive mode; non-finite inputs; no documented exception (in scope)
   [AP] A09-AP-04 — `calc_sl_limit_price`'s "Always > 0" against sub-tick triggers; no upper bound on the offset or the buffer inside the helpers (in scope)
   [AP] A09-AP-05 — `marketable_limit_price`'s docstring, which omits the negative-buffer error, and the unchecked result (in scope)
   [AP] A09-AP-06 — `clamp_exit_into_band`: crossed edges in a narrow band; an unclamped price returned unsnapped against the "tick-snapped" note; the half-tick `was_clamped` thres… (in scope)
   [AP] A09-AP-07 — `ClampResult`'s "cannot be silently ignored" claim against what freezing does (in scope)
   [AP] A09-AP-08 — `_derive_prices`: the docstring omits three rejects; the gap buffer after the bounds and unbounded; the buffer on the price, not the distance; its percent unit;… (in scope)
   [AP] A09-AP-09 — `_derive_target`: the guard tests size, not side; `tgt_pct` has no upper bound; on FCFS and enforce a target reject arises after the reservation, on the retest … (in scope)
   [AP] A09-AP-10 — The two target formulas: the 2.0 ratio fallback, a FIXED_PCT strategy's fill-time ratio, the guard at signal time only, the ATR fallback mismatch (in scope)
   [AP] A09-AP-11 — The re-anchor: no deviation bound, no quote age, no re-check; the pullback strategies placed on the trigger basis; the diverter on the trigger basis (in scope)
   [AP] A09-AP-12 — Retest pricing: no strategy stop bounds; the silent band-edge fallback; the estimate against the MARKET fill; the buffer as a percent; the parameter name agains… (in scope)
   [AP] A09-AP-13 — The gate path: stored prices sized, reserved and placed without A09-side checks (in scope)
   [AP] A09-AP-14 — Unrounded prices for sizing, reservation and target against the snapped order price (in scope)
   [AP] A09-AP-15 — Non-finite inputs through every A09-side function (in scope)
   [AP] A09-AP-16 — The alert's fixed "(LIMIT)" label on the retest path's MARKET entry (in scope)
   [AP] A09-AP-17 — `screening/secondary_screener.py` imports the margin constant without another reference (in scope)
   [AP] A09-AP-18 — Helper calls inside classes that no non-test code constructs (in scope)
   [AP] A09-AP-19 — The double-prefixed status REJECTED_REJECTED_NO_ATR_DATA (in scope)
   [AP] A09-AP-20 — The shadow tracker's third derivation, not reached under the committed wiring (in scope)
   [U] A09-U-01 — The production-effective value of every A09 key and strategy field, the deployed configuration tree, the `--mode` the process ran with, and whether any producti… (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-02 — Whether any signal reached an ATR branch, a ZERO_SL, INVALID_DERIVED_PRICE, TGT_DISTANCE_TOO_SMALL or RETEST_BAD_STRUCTURE reject, a bounds adjustment or the ga… (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-03 — How often the re-anchor took the live price, how often it fell back, and the size of the differences; how old the trigger prices were (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-04 — Whether the allocator ran in shadow or enforce mode in production, and the delay between prepare and admission (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-05 — Whether a non-finite price ever reached `_derive_prices` or the sizer (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-06 — Whether rehydrated `gate_state` rows existed, so whether the gate path ever placed stored prices; whether the pullback strategies traded on the trigger basis (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-07 — The instrument ticks met and how often the 0.05 fallback applied (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-08 — Whether the clamp's crossed-edge case or its half-tick `was_clamped` case occurred (in scope (carried as UNKNOWN unless evidence is found))
   [Q] A09-Q-10 — The target: the target sent with the order is fixed at signal time from the derived entry and stop (formula A, with a minimum-distance guard), while A10 recompu… (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-11 — The re-anchor: for strategies without pullback wait, entry and stop are re-derived from any positive live price, with no bound against the trigger, no quote-age… (draft question; not asked before ChatGPT's AUDIT review)
   [INH] A01 C36d — owner row A01 RTR L305 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 OA-36 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 CG-12 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A05 XC-04 — owner row A05 RTR L467 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 WA-07 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 HG-06 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 HG-07 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 HG-28 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 EG-24 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 RP-09 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 RP-16 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A07 RP-18 — owner row A07 RTR L544 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A08 RT-32 — owner row A08 RTR L508 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [OIR] A06-09 — OIR L3135 (Owner) (in scope (A09 side only; entry unchanged))
   [REL] A06 EV-22 — "MATCH ... Owner A06; A04 (RD-14 ...); A09 (the re-anchor decision)" (row L4921) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 HG-22 — "A07 (the rule); A05 (the reference data the quote carries); A09 (the margin constant)." (A07 AUDIT L2966) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 HG-26 — "MATCH ... Owner A07; A09 (the margin constant)" (row L2987) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 HG-27 — "MATCH ... Owner A07; A06 (...). That the unchecked price reaches A09's and A10's ..." (row L2988) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 RP-12 — "A07; A06, A08, A09, A10 (their steps of each path)." (A07 AUDIT L3709) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A08 RT-19 — "A08 (...); A06 and A07 (...); A03 (...); A09 and A10 (sizing, placement and the slippage guard, interface)." (A08 AUDIT L2484) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A02 T-26 — row L1273: "the inverted SL arithmetic is the consumer's (`signal_processor.py` L1836 to L1839; A06, A09)" (related record (not handed off; A09 side recorded in the owning part))
   [REL] A07 SR-19 — L1607: "the heartbeat, then A09's `_derive_prices`" (related record (not handed off; A09 side recorded in the owning part))
- Items owned elsewhere that cite this part (citations only, not counted here): A09-Q-05 (owner PS), A06 WA-06 (owner XC), A07 EG-01 (owner XC), A02 K-47 (owner XC), A07 RP-21 (owner XC)

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_PD/A09_AUDIT_PD_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records (PD-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_PD/A09_AUDIT_PD_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.


====================================================================================================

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


====================================================================================================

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


====================================================================================================

A09 AUDIT HELPER BRIEF — FL (Fund manager: reservation, commit and release); role: WRITER or CHECKER as named at launch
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
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_FL/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) 6:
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
- Part scope: capital/fund_manager.py lifecycle methods (module level, constructor, locks, buckets, reserve, release, release_slm_buffer, top_up_reservation, commit_to_used and the adopted-entry methods, release_used, _committed_release_margin, live counts, snapshot, MTM, reset); callers' sequencing (A06, A10, A11, A12, A18, A01) not audited (D-44 P5).
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: /home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_STUDY_2026-12-01.md, section(s) 6; evidence: A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md (P04).
- Allocated items (56; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
   [AP] A09-AP-41 — A topped-up reservation's chain (RESERVE, TOP_UP, COMMIT) replayed without the TOP_UP row while the COMMIT excess includes it: an offset equal to the top-up and… (in scope)
   [AP] A09-AP-42 — The SL-M buffer: levied on every reservation; its named release has no caller; the key is not passed; the buffer returns only through the commit's excess or a r… (in scope)
   [AP] A09-AP-43 — The strategy tag lost on a top-up, a restore and a replay, against H-7's "no overlap and no gap" (in scope)
   [AP] A09-AP-44 — `reserve`'s validation: no positivity or upper bound, negative inputs ending in a hard kill, undocumented exceptions, the unreachable `except TypeError`; a viol… (in scope)
   [AP] A09-AP-45 — The result dataclasses' field comments against the failure returns; `ReleaseResult.reservation_id` always empty (in scope)
   [AP] A09-AP-46 — `commit_to_used` single-shot per reservation: a commit for an absent record is treated as corruption (hard kill); partial fills; a fill after a release (in scope)
   [AP] A09-AP-47 — A negative commit excess beyond the bucket's slack ending in a per-bucket violation and a hard kill (in scope)
   [AP] A09-AP-48 — The restored record's intent derived from the bucket (COVER_ORDER or BRACKET_ORDER committed at INTRADAY leverage); the restore not testing for RELEASE or COMMI… (in scope)
   [AP] A09-AP-49 — `release_used`: the bucket from the caller's intent, unchecked against the commit; exit quantity above the committed one; no exactly-once guard; the recompute f… (in scope)
   [AP] A09-AP-50 — The post-trade daily-loss limit taken on the current total; the callback (full EOD sequence and `reset_daily_pnl`) run inside the fund manager's lock; the day's… (in scope)
   [AP] A09-AP-51 — Stated design against code: FM2 "before commit"; FM17 and "does not deduct broker costs"; "first RESERVE row" against the latest; "frozen" and "in-place" commen… (in scope)
   [AP] A09-AP-52 — Reservations held with no holder and no sweep, against the counts' "authoritative" claim (in scope)
   [AP] A09-AP-53 — The placer treating a `ValueError` or `CapitalInvariantViolation` from the top-up as a failed quote and placing anyway (in scope)
   [AP] A09-AP-54 — The unrealized MTM: one freshness stamp for the whole map; gross MTM beside a net realized figure; two methods with no caller (in scope)
   [AP] A09-AP-55 — Dead code: `release_slm_buffer`, `_bucket_reserved`, `_bucket_used`, `remove_unrealized_mtm`, `get_total_unrealized_mtm` (in scope)
   [AP] A09-AP-56 — `resolve_bucket_allocation` ignoring `intraday_pct` on the enabled two-book branch; the sum checked only on the disabled branch (dormant at the committed files) (in scope)
   [AP] A09-AP-57 — Database I/O and the breach callback inside the capital lock (in scope)
   [AP] A09-AP-58 — The standalone EOD script reading the latest `balance_after` as the total (in scope)
   [AP] A09-AP-59 — A03 P-11 points (1) and (2): realized P&L missing from the day's sum after a CHECK1 stop; a replayed RESERVE without COMMIT for an adopted OPEN trade (in scope)
   [AP] A09-AP-60 — The intent sets held in two files and imported privately by a third (in scope)
   [AP] A09-AP-61 — `reset_daily_pnl` and `get_snapshot` without the initialization guard (in scope)
   [U] A09-U-16 — Whether any reservation was left held with no holder, and for how long (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-17 — Whether a top-up occurred and was followed by a restart while its trade was open (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-18 — Whether a commit had a negative excess beyond its bucket's slack, and whether BL-4 ever fired (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-19 — Whether the post-trade daily-loss callback fired, and how long the lock was held (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-20 — Whether two commit paths ran for one reservation, the adopted-entry path re-created a closed reservation, or `release_used` ran with the other bucket's intent o… (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-21 — Whether the recompute fallback of `_committed_release_margin` was taken (in scope (carried as UNKNOWN unless evidence is found))
   [Q] A09-Q-02 — Active reservations (focused question; A03 P-28): the ledger lookup by signal returns the latest RESERVE row's ID whether or not a RELEASE or COMMIT row followe… (draft question; not asked before ChatGPT's AUDIT review)
   [Q] A09-Q-12 — The SL-M buffer: every reservation holds 5 % more than its margin, whatever the intent or protection, the key that sets it is not passed (the constructor defaul… (draft question; not asked before ChatGPT's AUDIT review)
   [INH] A03 H-04 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 P-11 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 P-28 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 Q-06 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 Q-18 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 Q-43 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 R-05 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 R-07 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 U-01 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 U-08 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 OA-10 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 RL-16 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 CG-07 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 CG-15 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 PQ-02 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 EV-03 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 EV-04 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 EV-05 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 ET-03 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A06 ET-13 — owner row A06 RTR L532 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A08 RT-05 — owner row A08 RTR L508 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [OIR] A03-12 — OIR L901 (Owner) (in scope (A09 side only; entry unchanged))
   [REL] A03 H-36 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A06 EV-06 — "A06; A09 (the release)." (A06 AUDIT L4520) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A06 EV-08 — "A06 (the statuses the pipeline leaves); A12 ...; A03 (retention); A09, A10 and ..." (A06 AUDIT L4597) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 R-02 — L2429: "a lost race would leave a held position recorded CANCELLED or FAILED (the capital consequence is A09's and A12's)"; also the Audit Findings Register (L4… (related record (not handed off; A09 side recorded in the owning part))
   [REL] A04 CS-05 — L3089: "which reservation, if any, is then released is A06's and A09's to establish" (related record (not handed off; A09 side recorded in the owning part))
- Items owned elsewhere that cite this part (citations only, not counted here): A09-AP-67 (owner LR), A09-AP-68 (owner LR), A09-AP-83 (owner LR), A09-U-01 (owner PD), A09-U-15 (owner LR), A01 C27 (owner LR), A01 M-28 (owner PS), A02 V-33 (owner PS), A02 K-06 (owner PS), A02 K-08 (owner PS), A03 D-14 (owner LR), A03 H-10 (owner GA), A03 P-12 (owner RE), A06 XA-01 (owner RE), A03-16 (owner LR), A03-17 (owner GA), A02 K-47 (owner XC), A03 H-03 (owner LR), A07 RP-14 (owner RE), A06 EV-11 (owner RE)

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_FL/A09_AUDIT_FL_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records (FL-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_FL/A09_AUDIT_FL_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.


====================================================================================================

A09 AUDIT HELPER BRIEF — LR (Fund manager: ledger, rehydration, invariant, drift and broker sync); role: WRITER or CHECKER as named at launch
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
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_LR/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) 7:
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
- Part scope: fund_manager initialize, sync_from_broker, ledger writes, rehydration and replay, _check_invariant; capital/invariant.py and capital/drift_handler.py in full; the seed and the broker funds read at the interface (A01 B-22; A04 RD-06, A04-20 unchanged); A01-12's history not re-asked; the kill switch is A13's (interface only).
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: /home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/A09_STUDY_2026-12-01.md, section(s) 7; evidence: A09_LEDGER_REHYDRATION_INVARIANT_AND_DRIFT_2026-12-01.md (P05).
- Allocated items (53; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
   [AP] A09-AP-62 — The live seed and the meaning of broker net: two legacy readings that cannot both hold; under one of them a mid-day restart moves `_total` by the day's realized… (in scope)
   [AP] A09-AP-63 — A zero funds read: no guard at the seed or at the sync; at the sync a zero, or the FIX-164 premise case of a zero boot read, reaches the HARD tier; G3 has a zer… (in scope)
   [AP] A09-AP-64 — The drift ladder on the sync's delta: single-sample, absolute, sign discarded, no distinction between a deposit, a withdrawal, a charge or a default (in scope)
   [AP] A09-AP-65 — `main.py`'s 09:15 message and log use a delta that differs from the fund manager's by the carry (in scope)
   [AP] A09-AP-66 — The intraday bucket at a mid-day restart: the carry forced to 0.0 and the end-of-replay guard; the "fail-safe" comment against a boot failure (in scope)
   [AP] A09-AP-67 — The TOP_UP row skipped by the replay while the COMMIT excess includes it (from P04 point 1) (in scope)
   [AP] A09-AP-68 — Replayed live records (RESERVE-only chains) against check 7's chain sum: a TOP_UP or a RELEASE in the chain becomes a drift event, up to a hard kill (in scope)
   [AP] A09-AP-69 — Partial closes invisible to the replay; the released slice back in `used` until the process ends (in scope)
   [AP] A09-AP-70 — The open-trade read's join: a trade with two ENTRY rows replayed twice (in scope)
   [AP] A09-AP-71 — Anomalies never stop the boot; a skipped trade's later close deducts margin `used` does not hold; retention of old chains (in scope)
   [AP] A09-AP-72 — The write-ahead promise against what the replay re-applies; no row for the carry, Phase 2, the replay or the restore; the INIT row's meaning; the readers that t… (in scope)
   [AP] A09-AP-73 — The invariant: per-bucket equality unreachable; global guards sum the buckets; P7a inert; tolerance 1.0 against the module's 0.01; INV7 against the guard's docs… (in scope)
   [AP] A09-AP-74 — Legacy texts against code: the sync's docstring ("NOT net of positions") against its body ("CASH"); the SYNC row's purpose; FM9; FM18; FM19; the rehydrate docst… (in scope)
   [AP] A09-AP-75 — The overflow event always comes with an invariant violation (its tier changes little); the zero-expected warning on every overflow event (in scope)
   [AP] A09-AP-76 — The DH4 counter: events, not cycles; shared by three sources; reset by a NOISE event from any; not reset after an escalation; no lock (in scope)
   [AP] A09-AP-77 — The event's payload: no reservation, trade, bucket, unit or cause; five publishers with four meanings and two sign conventions (in scope)
   [AP] A09-AP-78 — Exceptions other than the invariant's in the replay take the generic boot route; a second COMMIT row would raise `KeyError` (in scope)
   [AP] A09-AP-79 — The carry fields kept after a carried position closes, and their readers (the sync's bases, the snapshot, G3's CHECK 2) (in scope)
   [AP] A09-AP-80 — The boot message and banner show the seed, not the total after rehydrate (in scope)
   [AP] A09-AP-81 — Unused code: `compute_tradable_balance`; `get_consecutive_cycles` (no non-test caller); `_guard_non_negative`'s unused parameter (in scope)
   [AP] A09-AP-82 — The boot order around the A08 threads, the startup reconcile and the replayed phantoms (A08 RT-11, A09 side) (in scope)
   [AP] A09-AP-83 — The lock held through the EOD checkpoint on the daily-loss route (A03 D-14, A09 side) (in scope)
   [U] A09-U-15 — The runtime contents of `fm_ledger` and `orders` that the lifecycle and the replay depend on (entry types, TOP_UP rows, chains without a closing row, two ENTRY … (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-22 — What the broker's equity `net` contains during the session (today's realized P&L, the blocked margin, a carried position's proceeds) (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-23 — Whether any boot was seeded with 0.0 and whether a 09:15 sync produced a drift event or a kill (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-24 — Whether any boot ended with `CapitalStateInconsistent` and exit 3, and from which cause (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-25 — Whether check 7 published, the drift handler called the kill switch, or a bucket overflow or invariant violation occurred (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-26 — Whether malformed broker funds data occurred (in scope (carried as UNKNOWN unless evidence is found))
   [U] A09-U-27 — Whether a restart happened with a trade in EXITING (in scope (carried as UNKNOWN unless evidence is found))
   [Q] A09-Q-13 — Capital at a mid-day restart: the live seed is broker net minus the day's realized P&L, and two legacy texts disagree on whether broker net already includes tha… (draft question; not asked before ChatGPT's AUDIT review)
   [INH] A01 C22 — owner row A01 RTR L305 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A01 C27 — owner row A01 RTR L305 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A01 C29 — owner row A01 RTR L305 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A01 B-22 — owner row A01 RTR L305 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A01 M-11 — owner row A01 RTR L305 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 D-14 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 Q-19 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A03 Z-01 — owner row A03 RTR L406 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A04 RD-06 — owner row A04 RTR L415 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [INH] A08 RT-11 — owner row A08 RTR L508 (in scope (A09 side only; ID, owner, classification, treatment and status unchanged))
   [OIR] A01-12 — OIR L219 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A03-16 — OIR L961 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A03-44 — OIR L1381 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A03-47 — OIR L1426 (Owner) (in scope (A09 side only; entry unchanged))
   [OIR] A04-20 — OIR L1832 (Owner) (in scope (A09 side only; entry unchanged))
   [REL] A01 R16 — row L2263 of A01's question table: "Needed by A09 to classify C22's handed-off consequence" (related record (not handed off; A09 side recorded in the owning part))
   [REL] A01 W-08 — "A01; A09, A12" (row L529) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 H-03 — "A03; A09 (`fm_ledger` meaning), A11 (slippage tables), A20 (pre-flight tables)." (A03 AUDIT L756) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 H-30 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 P-09 — "A03 (the joins); A10 (the multiplicity, P04-S212); A09, A12 (consumers)." (A03 AUDIT L1687) (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 R-32 — "MATCH with a recorded conflict (replaced by the later source); FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A03 R-42 — "MATCH; FACT \ (related record (not handed off; A09 side recorded in the owning part))
   [REL] A01 S-07 — L1293: "crash recovery is done scenario-independently by the startup reconcile and the rehydrates (A12, A09, A04)" (related record (not handed off; A09 side recorded in the owning part))
- Items owned elsewhere that cite this part (citations only, not counted here): A09-U-01 (owner PD), A09-U-19 (owner FL), A09-U-31 (owner XC), A09-Q-02 (owner FL), A01 M-28 (owner PS), A03 H-04 (owner FL), A03 P-28 (owner FL), A06 EV-04 (owner FL), A01 S-27 (owner PS), A02 K-71 (owner XC), A06 EV-08 (owner FL), A03 R-02 (owner FL)

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_LR/A09_AUDIT_LR_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records (LR-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_LR/A09_AUDIT_LR_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.


====================================================================================================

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


====================================================================================================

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
