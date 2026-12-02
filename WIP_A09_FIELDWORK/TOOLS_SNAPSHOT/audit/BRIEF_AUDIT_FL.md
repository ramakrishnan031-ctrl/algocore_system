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
