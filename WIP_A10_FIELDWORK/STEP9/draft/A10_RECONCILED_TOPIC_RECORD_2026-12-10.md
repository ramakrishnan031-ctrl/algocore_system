# A10 — RECONCILED TOPIC RECORD: Order creation, placement and entry protocols

**Status:** DRAFT — the RECONCILED TOPIC RECORD of topic A10 (Document 04, section 4, steps 9 and 10), for ChatGPT's package review
**Date:** 2026-12-10
**Revision history:** First version, 2026-12-10, prepared after the eighth and last issue-discussion batch (`60550d9`) and the wording of the five unraised UNKNOWN / NOT ESTABLISHED rows (`0899107`) were recorded and committed, from the committed STUDY, AUDIT, evidence files and registers at `0899107` only; drafted by one read-only helper and checked statement by statement by a second read-only helper, each started on Rama's decision of 10-Dec-2026 (Claude Opus 5.5, xhigh effort), then checked by Claude [results of the check to be added].
**Purpose and scope:** The authoritative topic document of A10 (Document 07, section 5; Decision Register, D-25), prepared under Document 04, section 4, steps 9 to 11. It combines the STUDY and the AUDIT in distinct parts and keeps distinct the study findings (Part A), the audit conclusions (Part B), Rama's decisions (Part C) and the unresolved OPEN items (Part D). It applies the refinements that the AUDIT made to the STUDY, records the topic's check of the existing technical records, and carries forward every open item and cross-topic handoff, each unresolved item with the fields of Document 05, section 11.2 (D-24). It adds no finding and changes no result, classification, severity word, latent label, KNOWN DEFECT disposition, count, ID, treatment or status. It records the legacy system as it is; it does not repair it, and it is not a V2 design.
**Sources:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (the baseline; Decision Register, D-21), through `A10_STUDY_2026-12-09.md` (Revision 3, committed at `2a43913` as DRAFT; passed by ChatGPT's step-5 review of 09-Dec-2026, after its reviews of the first version, Revision 1 and Revision 2 the same day had not passed them), `A10_AUDIT_2026-12-09.md` (Revision 4, committed at `c1785df` as DRAFT; passed by ChatGPT's step-7 review of 09-Dec-2026, after its reviews of the first version, Revision 2 and Revision 3 had not passed them; its check of the pushed commit passed on 10-Dec-2026) and the seven evidence files in this topic's `evidence/` folder (the six STUDY evidence files, committed at `2a43913`; the intent-sources file, committed at `c1785df`; section 24) (Topic Completion Register, entry A10, STUDY and AUDIT fields); the Audit Findings Register (`AUDIT_FINDINGS_REGISTER_2026-11-06.md`, 67th version, last changed at `0899107`: its 45 A10 entries, its "A10 treatment decisions" of batches 1 to 8 and its "A10 counts"), the Open Issues Register (`OPEN_ISSUES_REGISTER_2026-11-05.md`, 71st version, last changed at `60550d9`: the A10 source line, discussion note, summary table and entries A10-01 to A10-41), the Topic Completion Register (`TOPIC_COMPLETION_REGISTER_2026-11-04.md`, 124th version, last changed at `60550d9`: entry A10) and the Decision Register (`DECISION_REGISTER_2026-11-04.md`, 32nd version, last changed at `c1785df`: D-48, D-49 and D-50, and the decisions they cite), all as committed at algocore_system `main` `0899107697e614d3838b1e6ec6f341b0ef15ebbb`; the drafting helper's step-9 reconciliation results of 10-Dec-2026 (ten checks, C1 to C10, by script, from the same committed files; working material, not kept: D-17; section 9). No legacy file was opened for this record: every legacy fact is restated from the STUDY and the AUDIT, with their references.
**Related documents:** Documents 04, 05, 06 (section 4.2), 07, 08 and 10; the Master System Investigation Index (entries A10, A11 and A12); the Decision Register, D-07, D-12, D-13, D-17, D-21, D-23 to D-25, D-44 (P4), D-45, D-46, D-48, D-49 and D-50; the A01 to A09 RECONCILED TOPIC RECORDS and AUDITs (section 15); the Open Issues Register, the Audit Findings Register and the Topic Completion Register.

## 1. How to read this record

### 1.1 Parts and labels

- **Part A, study findings (reconciled):** what the code, the configuration and the wiring at the baseline do on A10's side, from the STUDY, with the AUDIT's refinements applied (section 6) and each marked "[refined: ...]". The STUDY is kept as committed (Document 07, section 3); where a STUDY statement and this record differ, this record governs.
- **Part B, audit conclusions:** what the AUDIT found when it compared the code with the intended behaviour. The AUDIT records each item in full; this record summarises and cites it, copying each result, severity word and latent label exactly as the AUDIT gives it (AUDIT 1.6, 11, 14). Where the AUDIT itself words a record's severity in two ways (AE-16 and AE-36), both are given and the difference is put to Rama (section 22.1, point P1); no severity is chosen here.
- **Part C, Rama's decisions:** his answers on the legacy system, his treatment choices and the future-system considerations he accepted for carry-forward as Phase 2 considerations, as recorded in the Open Issues Register and the Audit Findings Register, which quote his words and the considerations in full and govern; this record summarises and points to them. A consideration is a Phase 2 consideration only: it is not a V2 requirement, design decision, architecture or implementation instruction, it authorises no Phase 2 work, it changes no legacy finding, and no legacy behaviour is carried forward automatically (Audit Findings Register, A10 treatment decisions; Document 04, section 5.5; Document 08, section 12).
- **Part D, unresolved OPEN items:** every item that is not settled, with where it is tracked, and the points put to Rama with the package (section 22.1).
- Labels (Document 04, section 6): FACT, INTERPRETATION, HISTORICAL, KNOWN DEFECT (provisional), OPEN QUESTION and UNKNOWN / NOT ESTABLISHED; anything that only Rama can decide is OPEN FOR RAMA (AUDIT 1.6). All legacy intent sources are HISTORICAL; committed values are FACT about the file only; production-effective values are UNKNOWN / NOT ESTABLISHED (AUDIT 1.6; STUDY 1.6, 1.7). **A10 gives one KNOWN DEFECT, provisional:** AS-08 part (i); Rama kept it OPEN, so it stays provisional (section 10; Open Issues Register A10-28). One further record, AE-16, is a contested reading, none given (section 10; A10-01).
- References: "STUDY 3.4" and "AUDIT 5.3, AE-01" are sections and records of those documents; "A10-AP-nn" and "A10-U-nn" are the STUDY's points for the AUDIT and UNKNOWN items (STUDY 12 and 11); "P1-Snnn", "P2-Snnn", "P3-Snnn", "P3A-Snnn" and "P5-Snnn" are statements of the STUDY evidence files ("Pn-Mnn" an item a check added) and "INV-Snn" of the source file inventory (STUDY, statement-ID note); "IS-", "IC-" and "RS-" numbers are rows of the intent-sources file (`evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`: IS-001 to IS-214, IC-001 to IC-028, RS-01 to RS-12), except RS-24, the A07 AUDIT's intent source (AUDIT 1.7); "CD-n" is a decision of Claude's independent check of the AUDIT (AUDIT 15.2); "A10-nn" is an Open Issues Register entry; "batch n" is one of the eight issue-discussion batches of 10-Dec-2026. The AUDIT's record prefixes are its four parts: AE (entry handoff and order construction; STUDY 3, part P1), AS (protocols, entry engines and broker submission; STUDY 4, part P2), AL (acknowledgement, fill and entry lifecycle; STUDY 5, parts P3 and P3A) and AX (boundary map, configuration, concurrency and restart; STUDY 6 to 8, part P5) (AUDIT 1.5, 1.7). A bare ID is always A10's; every other topic's ID carries its topic (A04 CS-08, A09 PD-10) (AUDIT 1.7). AE-17 to AE-20 are not used (AUDIT 1.7; 5.4). Short names (AUDIT 1.7): OP = `orders/order_placer.py`; OM = `orders/order_manager.py`; SP = `signals/signal_processor.py`; FEE = `orders/full_entry_engine.py`; EE = `orders/entry_engine.py`; CO = `orders/order_protocol_co.py`; LIM = `orders/order_protocol_limit.py`; MON = `broker/order_monitor.py`; LD = `docs/locked_decisions.yaml`; M21 = module 21's build instruction. The legacy labels in the code and documents (OP1 to OP11, OP-LM1 to OP-LM3, OP-BL8, OP-BL19, OP-NS, OP-EF2, OMgr1 to OMgr11, EE, FEE, OPC, OPL, FIX-nnn, P8_P13, P11b, H-10, A-2, A-3 and the like) are not project IDs.

### 1.2 Baseline and the runtime-evidence limit

Every code statement is about commit `970aabf` (D-21), read from the local read-only clone (shallow: one commit); before and after every writer's and checker's work and at the AUDIT's assembly the clone returned that commit with a clean working tree (STUDY 1.3; AUDIT 1.4). Which commit production ran is UNKNOWN / NOT ESTABLISHED (AUDIT 1.4; A10-U-01, AX-03).

Both legacy machines were terminated, and no backup of their databases, logs or crontab is known (Document 06, section 4.2; AUDIT 1.9). No production database, log, configuration snapshot, broker record or thread dump of the legacy period was examined, so every committed configuration value is FACT about the file only and every production-effective value is UNKNOWN / NOT ESTABLISHED (AUDIT 1.9; STUDY 1.6, 7). Every statement about what was placed, declined, retried, filled, cancelled, recovered or written in production is UNKNOWN / NOT ESTABLISHED (AUDIT 1.9: AE-15, AS-14, AL-10, AX-03). Legacy comments, documents and tests that state runtime facts (for example the integrity audit's counts) are accounts, HISTORICAL, not surviving evidence (AUDIT 1.9). Tests belong to A19 and are cited only as stated expectations, never run (AUDIT 1.3).

### 1.3 Security

Credential values, tokens, account identifiers, personal names other than Rama's, IP addresses, e-mail addresses, key fingerprints and absolute machine paths are not written here; credential variables would appear by name only (Document 08, section 11; D-07; AUDIT 1.10; STUDY 1.9). FACT: no A10 file reads an environment variable; the names met outside A10's code reach no OrderPlacer setting (AUDIT 3, families covered). `config/accounts.csv`, `.env*` files, `*.local.yaml` files and `*token*.json` files were never opened in this topic, and every repository-wide search of the legacy clone excluded them by pathspec; legacy files that address instructions to their readers (for example `AGENTS.md`) were read as legacy documents only (STUDY 1.9; AUDIT 1.10). By D-07 neither the STUDY nor the AUDIT investigated credential validity, history or exposure or raised a security alert, issue or recommendation; no credential or security issue, alert or register entry is made (AUDIT 1.3, 1.10).

## 2. Scope and coverage

- **Index entry A10:** order construction, entry orchestration, order placement, the CO and limit protocols, broker submission, acknowledgements and entry-stage state transitions, in `orders/order_placer.py`, `orders/order_manager.py`, `orders/order_protocol_co.py`, `orders/order_protocol_limit.py`, `orders/entry_engine.py`, `orders/full_entry_engine.py` and the broker submission call sites (A04 owns the adapter implementation); the index assigns A10 no script. Boundary: A10 ends at the accepted, working or filled order and its handoff to position management; A04 owns the broker protocol, and A11 owns post-entry protection and management; A09 owns the price, sizing, risk and capital decisions (Master System Investigation Index, entries A10, A09 and A04; Document 08, section 3, coverage item 10; Topic Completion Register, entry A10, Scope). Prerequisites A04 and A09, both CLOSED (Topic Completion Register, entry A10, Scope).
- **Rama's opening decisions of 09-Dec-2026, without any change to the index (D-48):** (1) the A10 investigation direction's Revision 1 lists exactly the 140 items of the A10 owner rows of the approved A01 to A09 records (A01 7, A02 9, A03 10, A04 40, A05 12, A06 12, A07 7, A08 4, A09 39); no earlier record, ID, owner, classification, status or treatment changes, and A10 records only its own side of each item; (B1) A04 keeps `broker/order_monitor.py` and its broker mechanics, and A10 studies only the entry-order consequences when an unfilled entry order is cancelled (the trigger as relevant to the entry flow, the resulting order and trade-record states, and the capital consequences); (B2) A10 studies the entry-side work in `orders/order_placer.py`, exit work found there being handed to A11 and square-off or reconciliation work to A12, as factual pointers; and the working method (read-only helper pairs, at most two at a time, backups to `wip/a10-fieldwork`, never `main`, scanned for identifiers before every push; no legacy file run, imported or tested; no endpoint contacted; Claude Opus 5.5, high, for the STUDY fieldwork; a change to the method or a boundary brought to Rama and ChatGPT before it is applied) (D-48).
- **Rama's STUDY-stage decisions of 09-Dec-2026 (D-49):** (Q1) option (b): all protective-leg placement, including the first stop-loss and target orders placed right after an entry fills, is A11's; A10 records only the handoff point; (carve-out) option (ii): D-44 P4 unchanged, A10 records only the caller-side facts at the calls of `clamp_exit_into_band` (LIM L324, L346, L560) and `calc_tgt_price` (OP L2872, L3166, L3565, L2715); (eleven items) A05 IN-07, A04 CS-10, PR-10, PR-11, CG-02, CG-05, CG-06, CG-07, A09 PD-05, FL-09 and FL-27 are "A11 pointers, explained", their owner rows unchanged; (assembly) the STUDY assembled by one read-only helper, checked by a second and then independently by Claude (D-45's method) (D-49; STUDY 1.2; AUDIT 1.3).
- **The AUDIT method (D-50):** the A10 AUDIT part plan, Revision 3, approved by Rama on 09-Dec-2026 after ChatGPT's PASS: four parts (AE, AS, AL, AX) following the STUDY's parts, 204 items each allocated to exactly one part before the fieldwork (ten of the eleven D-49 items in part AX and A04 CG-02 in part AL); six rounds of read-only helpers, at most two at a time, each checker different from its writer; then Claude's independent check; intent-source completeness checked at three levels. Rounds 1 to 3 ran on Claude Opus 5.5 at high effort, as D-48 and D-49 provide; Rounds 4 to 6 ran at max effort by Rama's decision of 09-Dec-2026, a change brought to Rama and applied before ChatGPT had reviewed it, "a deviation from D-48's sequence, not compliance with it", which D-50 records and which Rama accepted with his approval of the commit that records it (D-50; AUDIT 1.5; 15.3, point 5).
- **Excluded:** callers' and callees' logic, which belongs to the owner topics: `main.py` (A01; call sites only); the configuration definitions (A02; keys read, readers and code defaults only); the schema (A03; A10's writes and reads named only); the broker adapter and the order monitor's mechanics (A04; B1: A10 only the entry-side consequences); A09's formulas and capital semantics (call sites, inputs, returns and A10's use only); A06's `signals/signal_processor.py` (call sites only); all protective-leg placement and exits (A11, except the carve-out's caller-side facts); square-off and reconciliation (A12); the kill switch (A13; calls and consequences only); tests (A19; stated expectations only); paper-only paths (the project is live-only) (STUDY 1.2; AUDIT 1.3). A finding inside another topic's code is a handoff and is not counted as an A10 ISSUE (AUDIT 1.3).
- **Study:** the read-only fieldwork was done in four parts (P1 entry handoff and construction; P2 protocols and submission; P3 acknowledgement, fill and lifecycle; P5 boundary map, configuration, concurrency, restart and inherited items) on 09-Dec-2026, each written by one helper and checked statement by statement by a second, with Claude's carve-out addendum (P3A) checked with P3 (522 statements and 28 added at check: 550); the former part P4 was removed by Q1 (b); the STUDY was assembled by a helper, checked by a second and then independently by Claude (D-49) (STUDY 1.4; Topic Completion Register, entry A10, STUDY field). ChatGPT's step-5 review of 09-Dec-2026 did not pass the first version (M-01 to M-04), Revision 1 (M-05, M-06) or Revision 2 (M-07) and passed Revision 3 the same day; it was committed at `2a43913` (Topic Completion Register, entry A10, STUDY and Status fields). The STUDY classifies nothing; it carries 40 points for the AUDIT (A10-AP-01 to A10-AP-40, STUDY 12) and 24 UNKNOWN items (A10-U-01 to A10-U-24, STUDY 11), and the A10 side of the 140 inherited items (STUDY 9; evidence file 5); it holds no draft questions for Rama (its section 1.8 maps the direction's questions to the sections that answer them) (STUDY 1.7, 1.8).
- **Audit:** the fieldwork was done on 09-Dec-2026 in four parts (AE, AS, AL, AX), each written by one read-only helper and checked by a second (records after the checks: AE 32 IDs, AS 32, AL 20, AX 10); the AUDIT was assembled by a helper (Round 5), checked by a second (Round 6: 204 items and 94 IDs reconciled by its own scripts; 58 record statements re-opened at the baseline, all confirmed; 17 corrections) and checked independently by Claude (09-Dec-2026, 21:00 to 21:15 IST), whose decisions CD-1 to CD-22 resolved the assembler's 20 conflicts and open points (AUDIT 1.5; 15.2; 15.4). ChatGPT's step-7 review did not pass the first version (M-01: AS-08 part (i)'s KNOWN DEFECT; M-02: the method deviation, for D-50; M-03: AL-M02, a handoff to A03 and A09 without change to their records), Revision 2 (M-01 to M-04: section 15.4's rows and part AS's MATCH count) or Revision 3 (D-50's references); it passed Revision 4 on 09-Dec-2026, and its check of the pushed commit `c1785df` passed on 10-Dec-2026 (AUDIT, revision history; Topic Completion Register, entry A10, AUDIT field). Results: 204 items, each disposed of once; 94 IDs: ISSUE 40, UNKNOWN / NOT ESTABLISHED 5, MATCH 47 (92 counted) and 2 not counted; KNOWN DEFECT given 1 (provisional: AS-08 part (i)), considered and not given 24, of which 1 is a contested reading (AE-16) (AUDIT 14; section 9).
- **The 204 items** (AUDIT 2.1): the 40 points for the AUDIT (AE 10, AS 13, AL 13, AX 4), the 24 UNKNOWN items (AE 5, AS 9, AL 4, AX 6) and the 140 inherited items (AE 37, AS 43, AL 38, AX 22); each has exactly one disposition row in its part (checked by script at the AUDIT's assembly; re-counted by script for this record's step-9 checks C1, C5 and C6). The 26 + 6 Open Issues Register entries that name or mention A10 are not allocated items; what stays as recorded for them is stated in AUDIT 4.2, 4.3 and 8.2.4 (section 15.1).
- **Rama's answers and treatments:** the issue discussion was held in eight batches on 10-Dec-2026, covering the 40 ISSUE findings and the AUDIT's twelve intent questions (part AX's Q2, on the MATCH AX-06, in batch 8 as a question only); every question was answered OPEN, AE-16's contested reading and AS-08's provisional KNOWN DEFECT were kept OPEN, and every treatment is T3, OPEN; one Phase 2 consideration per finding and one for AX-06's question were carried forward, not approved (Open Issues Register, A10 section, "Discussion"; Audit Findings Register, A10 treatment decisions; sections 16 to 18). The five UNKNOWN / NOT ESTABLISHED records received no treatment and were not raised; their "Raised with Rama" cells say so since `0899107` (Audit Findings Register, A10 findings; section 12).
- **This record:** drafted by one read-only helper, started on Rama's decision of 10-Dec-2026 under D-48's working method, with the model and effort named by Rama (Claude Opus 5.5, xhigh), from the committed STUDY, AUDIT, evidence files and registers at `0899107` only, with the approved A09 RECONCILED TOPIC RECORD as the model and saved progress backed up to `wip/a10-fieldwork`; it is then to be checked statement by statement against those sources by a second read-only helper and then by Claude [results of the check to be added]. The drafting helper's step-9 reconciliation (ten checks by script, C1 to C10, on the committed files at `0899107`; section 9) found two discrepancies between the AUDIT and the registers (section 22.1, points P3 and P4) and recorded further points (section 22). No legacy file was opened for this record. Every count that this record marks as verified, re-counted or counted by script was recomputed by script from the committed files for this record (the scripts are working material, not kept: D-17); the other figures are copied from the source named.
- **What could not be covered (AUDIT 15.1 and each part's section n.7, summarised):** every runtime fact (what was placed, declined, retried, filled, cancelled, recovered or written; which configuration values, wiring and commit were in force; which interleavings, restarts and publishing threads occurred); broker behaviour outside the repository (whether the status "PARTIAL" is ever returned, how a CO "SL" entry or a "regular" cancel of a CO is read, what `kite_status_code` carries); and the internals of the owner topics' code that A10's contracts reach, handed to their owners: A11's protective methods, A12's recovery feeds and checks, A04's status vocabulary and publishing threads, A14's notifier timing and A13's kill switch after a `hard_kill` (AUDIT 15.1; 5.7, 6.7, 7.7, 8.7; section 15.2).

---

## Part A — Study findings (reconciled)

## 3. A10 in brief
STATUS: IN PROGRESS

## 4. Key study facts by area
STATUS: IN PROGRESS

## 5. Cross-topic boundaries
STATUS: IN PROGRESS

## 6. Refinements that the AUDIT made to the STUDY
STATUS: IN PROGRESS

## 7. The existing technical records (Document 08, section 9)
STATUS: IN PROGRESS

## 8. What the study could not establish
STATUS: IN PROGRESS

## Part B — Audit conclusions

## 9. Method and totals
STATUS: IN PROGRESS

## 10. KNOWN DEFECTs
STATUS: IN PROGRESS

## 11. The ISSUEs, by part
STATUS: IN PROGRESS

## 12. UNKNOWN / NOT ESTABLISHED items
STATUS: IN PROGRESS

## 13. Intent-source conflicts
STATUS: IN PROGRESS

## 14. The STUDY's draft questions and the AUDIT's questions
STATUS: IN PROGRESS

## 15. Cross-topic handoffs
STATUS: IN PROGRESS

## Part C — Rama's decisions

## 16. How the decisions were made
STATUS: IN PROGRESS

## 17. Rama's statements about the legacy system
STATUS: IN PROGRESS

## 18. Treatments and accepted considerations (Phase 2 input only)
STATUS: IN PROGRESS

## Part D — Unresolved OPEN items

## 19. Intent questions and KNOWN DEFECT readings OPEN
STATUS: IN PROGRESS

## 20. Treatments OPEN
STATUS: IN PROGRESS

## 21. UNKNOWN / NOT ESTABLISHED items carried forward
STATUS: IN PROGRESS

## 22. Points carried forward
STATUS: IN PROGRESS

## 23. Closure position
STATUS: IN PROGRESS

## 24. Evidence index
STATUS: IN PROGRESS
