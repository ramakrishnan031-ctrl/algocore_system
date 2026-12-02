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
