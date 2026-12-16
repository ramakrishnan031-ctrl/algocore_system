## 1. Purpose, scope, exclusions and boundaries; baseline; method; results and the KNOWN DEFECT rule; record fields and IDs

### 1.1 Purpose

The comparison of what the legacy code actually does with what was intended, for the whole A11 topic (position management, protection and trade exits): Document 04, section 4, step 6 (the direction is the investigation brief for steps 6 and 7), under D-54 (the A11 AUDIT method) and ChatGPT's investigation direction of 13-Dec-2026 (PURPOSE: "Prepare and conduct the A11 technical AUDIT after the A11 STUDY passed ChatGPT's step-5 review and was committed as DRAFT ... It does not approve the STUDY, close A11, authorise V2 design, or authorise any legacy-system change"). This AUDIT records results; it decides nothing for the project, raises nothing with Rama and proposes no V2 requirement, repair or recommendation.

### 1.2 Scope

The direction's SCOPE, as audited: the open-position lifecycle and post-entry trade state; handoff receipt and first protection after entry fills; stop-loss and target placement, verification, protection failures and emergency exits; target retries, stop-loss retries, retry queues, retry persistence, stale entries and exception handling; smart target, breakeven and stop-loss breach management; structure exits, exit-leg events, exit fills, trade close and associated state updates; CNC GTT protection and its monitor; the slippage recorder and the shadow tracker; the cross-cutting states and transitions, event and order sequencing, races, concurrency, idempotency, sources of truth, configuration, threads and locks, restart and recovery, errors, alerts and boundary and handoff behaviour; and A11's own side of the inherited items and records allocated by D-52, their original IDs, owners, classifications, statuses and treatments preserved.

The work was split into seven parts by the allocation manifest (REV2; REV1 adopted by D-54, REV2 operative by Rama's decision of 13-Dec-2026 20:53 IST, RESOLUTION 10 item 8), each written by one read-only helper and checked by a second: AU1 handoff receipt and first protection (section 5; record prefix FP), AU2 protection failure, retries and the emergency exit (section 6; RQ), AU3 smart target, breakeven and SL breach (section 7; SB), AU4 structure exits, exit fills and position close (section 8; XF), AU5 CNC GTT protection (section 9; GT), AU6 slippage and shadow records (section 10; SH), AU7 lifecycle, concurrency, restart and the boundary map (section 11; LC). Every manifest line (the 197 points for the AUDIT, the 169 inherited items and records, the 29 Open Issues Register entries, the 18 UNKNOWN items, the 140 functions, the 38 FH rows, the STUDY areas, flows and statement lines, and the section 19 lines) has a disposition (section 2).

### 1.3 Exclusions and boundaries

- A11 owns per-position protection and exit decisions, from the receiving side of A10's handoff (the filled entry): first protection, verification, failure handling, retries, the emergency exit, the managers, structure exits, exit fills, the closing of the trade, CNC GTT protection and its monitor, and the slippage and shadow records (D-52; STUDY sections 1.2 and 14).
- Inside A10's files (orders/order_placer.py, orders/order_protocol_limit.py, orders/order_manager.py, orders/full_entry_engine.py, orders/order_protocol_co.py) A11 audits rows FH-01 to FH-35 (FH-03 and FH-04 for their exit-leg branches only); the files stay A10's. FH-36 (the seven D-49 carve-out calls, A09's formulas), FH-37 (A10's fill-map rehydration) and FH-38 (the entry-path branches touching the legs) are cited only (D-49, D-52 D1), with the record that cites them; A09's formulas and A10's entry side are not re-audited.
- A10 ends at the accepted, working or filled order and its handoff; A12 owns session close, square-off orchestration, closure classification and reconciliation; A04 the broker protocol, the adapter, the order monitor and broker-state mapping (A11 records the call, the arguments and the contract relied on); A13 the kill switch (call and consequence); A03 the schema (A11's own reads, writes and predicates only); A02 configuration definitions (A11's reads, defaults and fallbacks); A01 main.py (wiring and call sites); A05 the feed and caches; A08 zones; A09 prices and capital formulas; A14 alerting; A15 reports; A19 scripts. A crossing flow is audited on its A11 side and cross-referenced to the owner by topic and ID (section 13.1). No other topic's record or Open Issues Register entry is changed, reclassified, answered or closed.
- Live only: where the code branches on paper or live mode, the Live branch is audited.
- P7-S129, P7-S130 and P7-S132 stay OPEN FOR RAMA (STUDY section 19.1): not answered, given an owner topic, relabelled, turned into allocation notes, or used to broaden or narrow A11; records that audit their A11-side facts carry "Depends on" (section 12). P7-S131 stays answered; P7-S119 to P7-S128 and (F-17) P4-S191, P4-S193 and P5-S121 stay allocation notes, carried unchanged (section 12.4).
- A potentially material path outside the allocation is a scope note for Claude with file:line evidence (section 15.1), not an expansion of the audit.

### 1.4 Baseline

- Legacy (DEAD / REFERENCE ONLY): trading-system-prod-snapshot, branch main, commit 970aabf3c78d777d9d34549e021f7c8e756c7bdb (D-21; written 970aabf), read from the local read-only clone, statically only (read, grep, sed, awk, git grep, git show); nothing in it was written, run, imported, installed or tested. Every git grep in the clone carried the four D-07 exclusions: ':(exclude)config/accounts.csv' ':(exclude,glob)**/.env*' ':(exclude,glob)**/*.local.yaml' ':(exclude,glob)**/*token*.json'.
- Project records: algocore_system, branch main, commit 5537631d1fcfc732617cc02c9da02064518fbf51 (the D-54 state), read only: the A11 STUDY and its nine evidence files, the Decision Register, the Open Issues Register and Audit Findings Register (for the inherited items' original entries), Documents 04, 06 (section 4.2) and 08, the approved A01 to A10 AUDITs and RECONCILED TOPIC RECORDS, the Master System Investigation Index and the five existing legacy technical records.
- No other repository was opened (D-12). Each part's writer and checker recorded the clone checks (the clone's HEAD, its clean status and its write protection; algocore_system's HEAD and clean status) at its start and end (each part's section n.1.1; each check's section H); this assembly repeated them at its start, at every resume and at its end, with the SHA-256 of every pinned input (git status always with --no-optional-locks).

### 1.5 Method

The eight steps of D-54 (1), Document 04, sections 5.1 to 5.4, and Document 08, section 6, in every part: start from the STUDY statements (the STUDY classifies nothing; its OPEN QUESTION labels and point indexes are not pre-decided outcomes); seek intended behaviour in every Document 04 section 5.1 family and record how each was searched (each part's section n.1.3), keeping a source that states intent apart from evidence of actual behaviour (code is never an intent source for itself); find every place each value or key is read, set, overridden or defaulted; trace each flow end to end on every route (normal, rejection, exception, retry, timeout, restart, shutdown and flag branches); check defaults, fallbacks, hardcoded constants, units, signs (LONG and SHORT), rounding and ticks, time and precedence; consider every Document 04 section 5.3 category; record each result with every field; and re-prove at 970aabf every code fact relied on, with the part's own file:line ("lead: <ID>" where a STUDY statement or an earlier record led).

Each part's draft was checked record by record and line by line by a second read-only helper (level 2 of the three-level intent-source search; plan REV1 6.6, 7.2). Claude's consolidated resolution of the seven checks (the RESOLUTION, REV1 of 16-Dec-2026, accepted by ChatGPT on 16-Dec-2026 as the basis of this assembly) and its ANNEX A (one row per check verdict row and proposal) govern what was applied.

The assembly (AUDIT Round 9; the method of D-45 as D-46 and D-50 applied it) was made by a read-only helper, by script only, from the seven pinned drafts and checks:
- (A) Operations: every change to a draft's text is one line of ASSEMBLY_OPERATIONS.jsonl (op_id, part, target, reference to the check row and the RESOLUTION item, kind CORRECT, ADD, MOVE, POINTER, PLAIN or NOTE, old, new); each "old" occurs exactly once in the original pinned draft's sections 1 to 9; no two operations of a part overlap; an addition uses a unique anchor; the operations are applied by script to the original draft, which stops if an "old" is not found exactly once or two spans overlap.
- (B) Intent-source mapping: every local ID (AU<k>-IS-nnn, AU<k>C-IS-nnn) is replaced by script by its IS number from the intent-sources file's section 6; retired IDs are left as written.
- (C) Cut and renumber: the draft from its "## 1" heading to the line before its "## 10" heading; each numbered heading gains one "#" and the prefix n. (section n = k + 4 for part AU<k>), so draft section k.j is section n.k.j; other lines unchanged. (One exception, section 15.4 row 4: AU7's draft tables 2.6.1 to 2.6.5 are headed "11.2.6 (1)" to "11.2.6 (5)".)
- (D) Each part section is "## n. Part AU<k> — <title>", a short paragraph naming the draft, the check and the operations, then the product of steps A to C.
- Results that change (RESOLUTION 2 and 8.6) keep their IDs and move to the place of their new result: FP-36 to the ISSUE and UNKNOWN records; SB-02, XF-20 and SH-28 to the MATCH records. The 13 adopted proposals are added in full form under their proposed IDs (RESOLUTION 4); FP-41 is not a record (its evidence is in LC-05; the ID is retired). Nothing is dropped, merged or renumbered; one finding, one count (RESOLUTION 8.5).
- The header, section 1 and section 16 are the assembler's text, inserted by script. Sections 2 to 4 and 12 to 15 are made by scripts from the keys file, the assembled part sections, the STUDY, the drafts' sections 10 to 12 and the checks (quoted), and the RESOLUTION; section 14's counts are the scripts' (ASSEMBLY/tools/), never copied from the RESOLUTION. The ledger (ASSEMBLY_LEDGER.tsv) states what was done with every ANNEX A row and every RESOLUTION item.

### 1.6 Results, labels and the KNOWN DEFECT rule

- Results: MATCH (the code does what the sources intend); ISSUE (a difference from intended behaviour; a conflict between sources that the code resolves one way; or, where intent is not established, a defect or weakness of a Document 04 section 5.3 kind that the code itself demonstrates, the basis named); UNKNOWN / NOT ESTABLISHED (runtime evidence needed and not surviving, or intent not established and no defect demonstrated by the code). A lack of intent evidence alone is not an ISSUE. An item with a MATCH part and an ISSUE part counts as ISSUE ("with MATCH parts"). "MATCH with a recorded conflict": the sources conflict and a later-dated source, or one that names the earlier, replaces it; a dated legacy record of a decision on what the system is to be is an intent source (a HISTORICAL account of the decision), and a legacy audit's classification of a finding is a HISTORICAL assessment, weighed, not decisive (RESOLUTION 8.4).
- Labels (Document 04, section 6): FACT, INTERPRETATION, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION, UNKNOWN / NOT ESTABLISHED. All legacy intent sources are HISTORICAL; committed configuration values are FACT about the file only; production-effective values are UNKNOWN / NOT ESTABLISHED.
- The KNOWN DEFECT rule is the A01 AUDIT's, section 1.6, as the A09 and A10 AUDITs applied it (conjunctive): (a) the code implements a mechanism for the case; (b) by language or library semantics that mechanism fails for certain whenever the case occurs; (c) the case is one that the code or an intent source says it handles, and it can arise under the documented set-up; (d) the outcome contradicts every intent source found. The A09 readings, as the A10 AUDIT carries them (A10_AUDIT_2026-12-09.md L62; RESOLUTION 0.5): the single reading of (b) ((b) fails for unwired mechanisms, mechanisms that work as their sources intend, or outcomes that are not certain); "(c) not established" for a server answer whose form is not established; "(c) fails" for a wiring the documented set-up does not produce. A case that needs a wiring the committed set-up does not produce fails (c) (FP-09, SB-44, SB-45; LC-25 not established; RESOLUTION 8.3). Each record that considers the rule states which conditions hold and which fail; a record about wording or design with no mechanism says "not considered: (a) fails (no mechanism)". Where two readings are tenable, both are stated and none is given ("contested"). A prior topic's KNOWN DEFECT keeps that topic's record.
- After the RESOLUTION: KNOWN DEFECT given 0 in the whole AUDIT; contested (none given) RQ-06, RQ-26, XF-22, GT-13, GT-18 (RESOLUTION 3.6; recounted in section 14). No KNOWN DEFECT given means none was established under the rule, not that no defect exists; every count is provisional until the step-8 discussion.
- Severity words only with their basis stated in the record: "latent" (the case needs an input, a configuration value, a switch setting, a wiring or a server answer other than the committed or established ones; a case reachable only through a broker LTP-validation reject is latent in every part, RESOLUTION 8.2); "minor" only where the evidence shows that the case changes no protective order, exit, close, stored status or capital figure at the committed values and has no other material operational or control impact (not for findings that affect operator alerts or awareness, the detection of an unprotected position, recovery or restart, or the integrity of the audit trail); never for uncertainty.

### 1.7 Record fields, identifiers and conventions

- Record IDs: the part's prefix (FP, RQ, SB, XF, GT, SH, LC) and two digits; ISSUE and UNKNOWN records in n.3, MATCH records in n.4; no ID reused or renumbered; adopted proposals keep their proposed IDs (FP-40, RQ-50, RQ-51, SB-44 to SB-46, XF-60, XF-61, GT-51, SH-57 to SH-59, LC-25); FP-41 is retired. Another topic's ID always carries its topic (for example A10 AS-08, A09 PD-04); STUDY IDs as written.
- ISSUE and UNKNOWN records are blocks headed "##### <ID> — <subject> (<result note>)" with the fields: Area and flow; Issue category (and categories examined); Intended behaviour and source; Actual code path; Actual behaviour and effective value; Evidence and reasoning; Result and classification (the result its first word); Severity or impact; Owner; Cross-reference; Depends on; Rama. MATCH records are rows of the n.4 tables in short form (a MATCH that needs its block form is a block in n.4 whose result field begins with MATCH).
- Intent sources are cited by IS number (the intent-sources file); conflicts between sources by IC number; Rama's recorded intent by RS number.
- Short names (as the parts use them): OP orders/order_placer.py, LIM orders/order_protocol_limit.py, OM orders/order_manager.py, FEE orders/full_entry_engine.py, CO orders/order_protocol_co.py, CG orders/cnc_gtt.py, CGM orders/cnc_gtt_monitor.py, TRM orders/tgt_retry_manager.py, STM orders/smart_tgt_manager.py, SR orders/slippage_recorder.py, ST orders/shadow_tracker.py, SEM orders/structure_exit_manager.py, BEM orders/breakeven_manager.py, SBM orders/sl_breach_monitor.py, PM orders/price_math.py, KS capital/kill_switch.py, ORC orders/order_reconciler.py, MON broker/order_monitor.py, ZA broker/zerodha_adapter.py, LF data/live_feed.py, SS core/state_store.py, SCH core/schema.sql, EV core/events.py, CS data/candle_store.py, SYS config/system_config.yaml, CL core/config_loader.py; any other short name is defined in its part's section n.1.1. EV-P1 to EV-P7 are the STUDY's evidence files for parts P1 to P7 (section 16).
- Markers of the assembly (each part's text keeps the writer's words after a change as "Draft wording: «...»"): "(corrected at check: <check reference>)"; "(added at check: <reference>)"; "(result changed at check: <reference>; RESOLUTION 2.n)"; "(corrected at resolution: RESOLUTION <item>)" for a change the RESOLUTION makes without a check row; "(CONFLICT, to be resolved at Claude's independent check, section 15.2)" and "(POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)", each with a row in section 15.4. Working references (absolute machine paths, brief, prompt, log and working-notes file names) are in plain words (D-17; plan REV1 7.7).

### 1.8 Points for ChatGPT's review

As RESOLUTION questions Q2, Q3 and Q5 and ChatGPT's answers of 16-Dec-2026 state them (section 15.3):
- LC-25 (section 11.3) is adopted as an AU7 cross-part record and is explicitly flagged: ISSUE; reach at the committed configuration NOT ESTABLISHED; no severity word; KNOWN DEFECT considered, not given (RESOLUTION 4, 5.9; Q3).
- GT-51 (section 9.3): the scope reading of Y4 (that it governs the adoption prepass) is stated as INTERPRETATION, with the other reading (Y4 written for the monitor's reconcile only) named (RESOLUTION 5.2; Q5).
- GT-18 (section 9.3) stays "ISSUE; KNOWN DEFECT contested; none given": the wave-7 triage is weighed, not admitted as decisive intent (RESOLUTION 3.3; Q2).

### 1.9 Runtime evidence limit

Both legacy machines are terminated. Static reading establishes what the code at 970aabf does on each route; it cannot establish what ran in production. No statement here says that a path did or did not run in production; runtime claims stay UNKNOWN / NOT ESTABLISHED (each part's section n.7; the STUDY's A11-U-01 to A11-U-18, section 2.3), and legacy texts that state runtime facts, including runtime counts, are HISTORICAL accounts (RESOLUTION 8.4).

### 1.10 Security

config/accounts.csv, any .env*, any *.local.yaml and any *token*.json were never opened; every git grep in the clone carried the four D-07 exclusions. No account identifier, personal name other than "Rama", IP address, e-mail address, key fingerprint, absolute legacy machine path or secret value is written; credential variables are named only; per-account names appear as <ACCOUNT_ID>. No credential-validity, credential-history or exposure investigation, alert, recommendation or record was made (D-07). No endpoint was contacted. Files that the legacy repository presents as instructions are legacy documents only. Every save of this assembly was made by the fieldwork's backup script, which scans the saved work for identifiers and pushes only to the temporary working branch (never main); its two scan failures in this run were in the assembler's own files and were fixed before the save was rerun (section 15.4, row 14).

### 1.11 Fieldwork process deviations

Rounds 1 to 8, as RESOLUTION section 11 states them (quoted unchanged, with its preventive control):

```text
11. PROCESS DEVIATION LEDGER, ROUNDS 1 TO 8 (kept visible; none changes a technical verdict)
Round 1 (writers AU1, AU2): AU2 MATCH-ID shift (accepted); AU2 one python helper from standard input (own draft only);
  AU2 backup-result lines appended together; AU1 a hung read command stopped by task id; AU1 one end status check
  first without --no-optional-locks.
Round 2 (checkers AU1, AU2): AU1 CSN-01 one `git log -1` (not a listed tool; not relied on); CSN-02 two inline python
  runs from standard input (one empty; one edited only the checker's own file); AU2 save-interval breaches (11, then
  8 records); AU2 H-11 own revision of RQ-08/09/10/29/31 for consistency.
Round 3 (writers AU3, AU4): P1 AU3 python-from-stdin refused; P2 AU3 a "done" log line before the section existed;
  P3 AU4 python -c refused; P4 AU4 recursive grep from the fieldwork root listed one AU2 file name (not opened).
Round 4 (checkers AU3, AU4): N-1 AU3 `git status` without --no-optional-locks rewrote both .git/index files (legacy
  index re-set read-only by Claude 14-Dec 16:37 IST); N-2 AU3 two python commands refused; N-3 AU4 records logged
  before the edit succeeded, and 24 records saved in one edit (cadence); N-4 AU4 two whole-commit git grep searches
  in algocore_system (scope deviation); N-5, N-6 Claude empty python calls. Round 4 is NOT cleanly passed at R2
  (ChatGPT, 14-Dec 17:31 IST).
Round 5 (writers AU5, AU6): P-1 AU6 empty python heredoc ran (no code); P-2, P-3 save cadence; P-4 AU5 slice count
  self-corrected; P-5 AU5 in-run context compaction without stop (led to the compaction stop rule).
Round 6 (checkers AU5, AU6): Q-1 AU5 executed `python3 -c "print(1)"` (a real executed-code breach); Q-2
  `python3 -I -B /dev/null`; Q-3 AU6 python-from-stdin denied; Q-4 save cadence (GT-26 to GT-50; SH-40 to SH-56);
  Q-5 count and time-stamp quality; Q-6 three compaction stops each, controlled resumes. Claude C-1 (empty python
  heredoc), C-2 (misplaced option, git refused), C-3 (one grep without the D-07 exclusions). Round 6 is never an
  unqualified PASS.
Round 7 (writer AU7): W-1, W-2 empty python calls blocked; W-3 eight MATCH records saved in one save (Claude's
  finding); the draft's section 1.1 places W-2 in the wrong run (to be corrected transparently at assembly: section
  12, item 6). Claude C-4 (empty python heredoc), C-5 (own log wording tripped the identifier scan; L2 stopped and
  retried), C-6 (stray empty python). Three stops (two on compaction, one at an own-choice saved point), three
  controlled resumes.
Round 8 (checker AU7): K-1 one recursive grep in the legacy clone without the four D-07 flags, restricted to *.py: a
  real breach of the D-07 search procedure; no excluded-file exposure established (no tracked .py file matches an
  excluded pattern; the clone has 0 untracked and 0 ignored files); K-2 save cadence (14 records, no loss); K-3 one
  recursive grep refused before it ran (attempted, not a read). Claude C-7 (empty python heredoc, no code ran; a rule
  breach all the same); R4 run-1 coverage failure (tool heading form; REV1 accepted by ChatGPT); pins-scan false
  positive on a cut commit-id fragment in Claude's own output (moved out; not a secret exposure). One compaction stop,
  controlled resume. The prelaunch folder checks covered only the exact named folders (never a root scan).
Preventive control for Claude's repeated empty-python slips (C-1, C-4, C-6, C-7; ChatGPT: "command review has not yet
  prevented recurrence"): from now Claude (a) writes every Python step as a .py file under a tools/ folder and runs it
  only as `python3 -I -B <path>.py <args>`; (b) never puts `python3` and a here-document in the same command; (c)
  before every shell call that contains "python3", checks that the next argument after the flags is a path ending in
  .py. Optional stronger control, for Rama's choice (not set up): a PreToolUse hook in this environment's settings that
  refuses any shell command matching `python3( -[IB])* -( |$)` or `python3 .* -c `.
```

#### Round 9 preparation (Claude, before the assembler run)

- C-8, about 09:15 IST 16-Dec-2026: Claude ran an empty `python3 -` (python from standard input). It waited for input and was stopped by its task id before any code ran; the rest of that command did not run. It is the same slip as C-1, C-4, C-6 and C-7, so the written control (a) to (c) of RESOLUTION section 11 did not prevent it.
- C-9, about 09:05 to 09:15 IST 16-Dec-2026: four of Claude's commands wrote a Python script by here-document and ran it with `python3 -I -B <file>.py` in the same command; three of those scripts were placed under /tmp, not in a tools/ folder. This breaches control (b) of RESOLUTION section 11 and, for the three, control (a).

Round 9 assembler run and Round 10: to be completed by Claude
