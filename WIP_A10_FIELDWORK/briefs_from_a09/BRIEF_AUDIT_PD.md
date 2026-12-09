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
