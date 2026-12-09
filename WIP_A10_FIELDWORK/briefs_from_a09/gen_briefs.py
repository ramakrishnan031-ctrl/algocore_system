import csv,collections
M="/home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv"
R=list(csv.reader(open(M,encoding="utf-8",newline=""),delimiter="\t"))[1:]
SHA_A="14c9eaf03bbc9e7657a426c69f4536b7d26294cf"; SHA_L="970aabf3c78d777d9d34549e021f7c8e756c7bdb"
TD="/home/claude/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION"
P={"PD":("Price derivation and price math","3","A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md (P01)","orders/price_math.py in full; in A06's signals/signal_processor.py only the A09 decision content of D-44 P1: _derive_prices, _derive_target, the live-quote re-anchor price basis, A09's use of A08's retest band and buffer; A08 keeps the meaning of its values (A08-29 not reopened); A07 keeps the pre-fill circuit rule, A09 audits DEFAULT_CIRCUIT_MARGIN_PCT and clamp_exit_into_band's math only (D-44 P4); A10 keeps the post-fill clamp use"),
"PS":("The position sizer","4","A09_POSITION_SIZER_2026-12-01.md (P02)","capital/position_sizer.py in full; the sizer call contract at the three signal_processor call sites (A06 keeps routing); main.py construction at the interface only (A01)"),
"RE":("The risk engine and the processor's cap and direction rules","5","A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md (P03)","capital/risk_engine.py in full; in signal_processor only _enforce_strategy_position_cap, _pipeline_for_intent, _enforce_one_trade_per_symbol_direction and the A09 semantics of the admission order under portfolio_lock (A06 keeps the in-flight counter, status writes, routing); the PLACEMENT_FAILED routing point (P02-S183/P03-S145) stays an OPEN boundary between A06 and A09: audit the A09 side (exception contract) only"),
"FL":("Fund manager: reservation, commit and release","6","A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md (P04)","capital/fund_manager.py lifecycle methods (module level, constructor, locks, buckets, reserve, release, release_slm_buffer, top_up_reservation, commit_to_used and the adopted-entry methods, release_used, _committed_release_margin, live counts, snapshot, MTM, reset); callers' sequencing (A06, A10, A11, A12, A18, A01) not audited (D-44 P5)"),
"LR":("Fund manager: ledger, rehydration, invariant, drift and broker sync","7","A09_LEDGER_REHYDRATION_INVARIANT_AND_DRIFT_2026-12-01.md (P05)","fund_manager initialize, sync_from_broker, ledger writes, rehydration and replay, _check_invariant; capital/invariant.py and capital/drift_handler.py in full; the seed and the broker funds read at the interface (A01 B-22; A04 RD-06, A04-20 unchanged); A01-12's history not re-asked; the kill switch is A13's (interface only)"),
"GA":("Governor, performance allocator and shadow engine","8","A09_GOVERNOR_ALLOCATOR_AND_SHADOW_ENGINE_2026-12-01.md (P06)","capital/strategy_governor.py, performance_allocator.py, shadow_engine.py in full; the builder and its call site are A01's (D-44 P3; A07 IC-011 not closed); shadow_trades ownership (A03 H-49) not decided; A07-06 groundwork: facts and the A09 side only, no defect invented; compute_strategy_metrics.py is A07's (cite only; A07-33 cite only)"),
"XC":("Configuration, wiring and cross-topic items","9, 10, 11, 13, 14","A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md (P07), A09_SOURCE_FILE_INVENTORY_2026-12-01.md, A09_PRIOR_TOPIC_HANDOFFS_2026-12-01.md","the configuration A09 reads (committed, code default, effective; production UNKNOWN), threads/locks/clocks across A09, the values A09 produces or hands off (A09 side only), the inherited items and related records allocated here, records observations")}
COMMON=f"""A09 AUDIT HELPER BRIEF — {{part}} ({{name}}); role: {{role}}
Read also: /home/claude/a09_fieldwork/tools/BRIEF_COMMON.md (security, saving, backup) — mandatory.

1. REPOSITORIES AND RESTRICTIONS (verbatim, mandatory)
- Only two repositories: algocore_system (project records; READ ONLY; branch main at {SHA_A}) at /home/claude/algocore_system,
  and trading-system-prod-snapshot (the legacy system; READ ONLY; fixed baseline {SHA_L}, D-21) at
  /home/claude/ramakrishnan031-ctrl/trading-system-prod-snapshot. No other repository is opened, cloned, searched or used.
- The legacy system is never written to, run, imported, tested, installed, repaired, tuned, deployed or operated. Tests are
  read as text only. No broker, scanner, webhook or other endpoint is contacted.
- config/accounts.csv, any .env*, any *.local.yaml, any *token*.json are never opened; every git grep carries
  ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'.
  No secret value, account identifier, personal name (other than Rama), e-mail, IP address, key fingerprint or absolute
  machine path is written; environment variables by NAME only.
- Work is saved only to /home/claude/a09_fieldwork/AUDIT_{{part}}/ and backed up after every section with
  /home/claude/a09_fieldwork/tools/backup_wip.sh (temporary branch wip/a09-fieldwork; identifier scan before every push;
  never merged into main). The task is complete only when the last save prints SAVED AND VERIFIED.
- At most two helpers run at a time (the lead controls this).

2. MANDATORY AUDIT METHOD (Document 08, section 6; Document 04, section 5) — for EVERY allocated item and every
   component and flow of STUDY section(s) {{secs}}:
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
 8. evidence precise enough to identify file, function/class, lines and the fixed commit {SHA_L}.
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
- Part scope: {{scope}}.
- Inherited records keep their ID, owner, classification, treatment and status; nothing is transferred; A06-09 stays OPEN;
  A07 IC-011 not closed; A03 H-49 ownership not decided; A01-12 and A08-29 not re-asked. No V2 design or recommendation.

5. STARTING EVIDENCE
- STUDY: {TD}/A09_STUDY_2026-12-01.md, section(s) {{secs}}; evidence: {{ev}}.
- Allocated items ({{n}}; each to be disposed of exactly once in section n.2). Titles are shortened here at 160
  characters; the full text of every item is in /home/claude/a09_fieldwork/AUDIT_PLAN/A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv:
{{items}}
- Items owned elsewhere that cite this part (citations only, not counted here): {{cites}}

6. OUTPUT (writer): /home/claude/a09_fieldwork/AUDIT_{{part}}/A09_AUDIT_{{part}}_DRAFT.md with: n.1 scope and method (incl.
   sources read and their dates); n.2 dispositions of every allocated item (ID -> record IDs); n.3 ISSUE and UNKNOWN
   records ({{part}}-01, ...); n.4 MATCH records; n.5 handoffs to other topics; n.6 totals; n.7 could not establish; n.8
   questions about intent for Rama (neutral, no preselected answer); n.9 sources beyond the intent-sources file.
   CHECKER: /home/claude/a09_fieldwork/AUDIT_{{part}}/A09_AUDIT_{{part}}_CHECK.md: per record CONFIRMED / CORRECTED /
   RESULT CHANGED (with reasons and lines), the KNOWN DEFECT re-test for every ISSUE, omissions (items or routes), totals;
   the checker does not edit the draft.
"""
own=collections.defaultdict(list); cites=collections.defaultdict(list)
for g,i,t,o,c,s,n in R:
    own[o].append(f"   [{g}] {i} — {t[:160]}{'…' if len(t)>160 else ''} ({s})")
    for x in [y for y in c.split(";") if y]: cites[x].append(f"{i} (owner {o})")
out=[]
for k,(name,secs,ev,scope) in P.items():
    out.append(COMMON.format(part=k,name=name,role="WRITER or CHECKER as named at launch",secs=secs,scope=scope,ev=ev,n=len(own[k]),items="\n".join(own[k]),cites=", ".join(cites[k]) or "none"))
IS="""A09 AUDIT — INTENT-SOURCE COLLECTION (IS; preparatory; not a technical part) — two halves, each a writer then a checker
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
"""
open("A09_AUDIT_BRIEFS_ALL.md","w",encoding="utf-8").write(IS+"\n\n"+("\n\n"+"="*100+"\n\n").join(out))
print({k:len(own[k]) for k in P}, sum(len(v) for v in own.values()))
