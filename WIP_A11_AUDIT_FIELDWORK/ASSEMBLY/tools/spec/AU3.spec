@@ PLAIN AU3/START_LOG.md => the part's start log
@@ PLAIN briefs/BRIEF_AUDIT_COMMON.md => the common brief
@@ PLAIN briefs/BRIEF_AU3.md => the writer's brief
@@ PLAIN BRIEF_AUDIT_COMMON => the common brief
@@ PLAIN BRIEF_AU3 => the writer's brief

@@ OP
target: SB-02
ref: AU3 check A, SB-02; RESOLUTION 2.2, 8.6
kind: MOVE
find: scope
mark: none
@@ NEW
@@ END

@@ OP
target: SB-02
ref: AU3 check A, SB-02; RESOLUTION 2.2, 8.4, 8.6
kind: ADD
pos: after
scope: SB-43
nl_before: 2
@@ FIND
SB-04, SB-18, SB-24, SB-29 |
@@ NEWFILE AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md 323-371
@@ SUB no restart route adds one (ISSUE) => no restart route adds one (MATCH with a recorded conflict) (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2; the block moved from draft section 3 to this table's section, ID kept) Draft wording: «(ISSUE)»
@@ SUB running-but-starved"). => running-but-starved"). Added at check (the decisive later sources; AU3 check A, SB-02; RESOLUTION 2.2): AU3C-IS-005, docs/audit/forward_shadow_scoping_2026-07-24.md L17-19 ("§1 — Exits thread CLOSED"; "Agreed by Rama + ChatGPT, 24-Jul. No further exit test / mechanism / Cover-Order / order-modification work; the trailing stop, breakeven manager, and structure-exit manager all stay exactly as-is"), later-dated than every activation source (AU3C-IS-001, P8_P13 of 14-Apr-2026; ST1; BL-7d; the strategy fields; audit L706 of 5-Jul; D4 of 19-Jul, AU3C-IS-007; the v2 design specification, AU3C-IS-017) and naming the trailing stop and Cover-Order work; AU3C-IS-006 (the same day: the trailing stop is unreachable by construction, so "as-is" meant starved); AU3C-IS-009 (25-Jul: smart_tgt named among the starved consumers; "THIS DOES NOT REOPEN THE EXITS THREAD"); AU3C-IS-010 L204-L206 (the registry's `reason:` encodes "dormant-by-decision" or "dormant-by-registered-finding"; STM's reason, EM L190, cites the closure: "exits thread CLOSED"); AU3C-IS-012 (STM L118-L120 "Starved today"). A dated record of a decision on what the system is to be is an intent source (documents family; RESOLUTION 8.4). (added at check: AU3 check A, SB-02; RESOLUTION 2.2)
@@ SUB (section 12). => (section 12). Corrected at check (AU3 check A, SB-02; RESOLUTION 2.2): the writer's ground for ISSUE (the registry waits for "the decision that makes the new behaviour intended", EM L11-L13) does not hold once the 24-Jul decision is found: the decision keeps the starved state, and rule 3 governs a future activation, not the present dormancy; a later-dated source that names the subject replaces the earlier: MATCH with a recorded conflict (conflict: P8_P13, ST1, BL-7d and the committed `enabled: true` and 13 `CO_PLUS_TGT` files against the 24-Jul closure and the 01-Aug registry). The writer's ISSUE reading is recorded as the conflict: if the closure is read as a freeze on work rather than a statement of intended behaviour, the ISSUE reading would stand; the check finds that reading weaker, because the closure names order-modification and Cover-Order work expressly and the same-day record defines the state kept. SB-01 (the "ACTIVE" text) is unaffected and stays ISSUE.
@@ SUB - Result and classification: ISSUE. FACT (the wiring) => - Result and classification: MATCH with a recorded conflict (result changed at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «ISSUE». FACT (the wiring)
@@ SUB (d) contested (EM L184-L190 records dormancy as expected). Not given. => (d) fails (the later sources intend the dormancy: AU3C-IS-005; EM L184-L190) (corrected at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «(d) contested (EM L184-L190 records dormancy as expected)». Not given.
@@ SUB   SB-01, SB-17, SB-14, SB-31. =>   SB-01, SB-17, SB-14, SB-31; A10 AS-01 (an ISSUE on a related subject that cites neither record; A10's record is unchanged; pointer for the step-8 discussion only) (added at check: AU3 check H.4-1; RESOLUTION 2.2).
@@ SUB - Rama: whether stop trailing was intended on the live system would need Rama's intent (section 8, Q2). => - Rama: the 24-Jul record is a HISTORICAL account of a Rama decision, so no new intent question is needed for the dormancy itself; Q2 stays only as a confirmation question (section 8; not asked) (corrected at check: AU3 check A, SB-02; RESOLUTION 2.2) Draft wording: «whether stop trailing was intended on the live system would need Rama's intent (section 8, Q2)».
@@ END

@@ OP
target: SB-44
ref: AU3 check C, proposed SB-44; RESOLUTION 4
kind: ADD
pos: after
nl_before: 2
scope: SB-33
@@ FIND
- Rama: not needed as a question of intent; the production facts are evidence, not intent (section 7).
@@ NEWFILE AU3_CHECK/A11_AU3_AUDIT_CHECK.md 261-312
@@ SUB ##### proposed SB-44 — => ##### SB-44 —
@@ SUB no guard for a NaN or infinite price (ISSUE; Latent) => no guard for a NaN or infinite price (ISSUE; Latent) (added at check: AU3 check C, proposed SB-44; RESOLUTION 4)
@@ END

@@ OP
target: SB-45
ref: AU3 check C, proposed SB-45; RESOLUTION 4
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 4. MATCH records
@@ NEWFILE AU3_CHECK/A11_AU3_AUDIT_CHECK.md 316-369
@@ SUB ##### proposed SB-45 — => ##### SB-45 —
@@ SUB with no handler of its own (ISSUE; Latent) => with no handler of its own (ISSUE; Latent) (added at check: AU3 check C, proposed SB-45; RESOLUTION 4)
@@ END

@@ OP
target: SB-46
ref: AU3 check C, proposed SB-46; RESOLUTION 4, 8.4, 9.2
kind: ADD
pos: before
scope: all
nl_after: 2
@@ FIND
## 5. Handoffs to other topics
@@ NEWFILE AU3_CHECK/A11_AU3_AUDIT_CHECK.md 373-425
@@ SUB ##### proposed SB-46 — => ##### SB-46 —
@@ SUB (MATCH with a recorded conflict; the alternative reading is ISSUE) => (MATCH with a recorded conflict; the alternative reading is ISSUE) (added at check: AU3 check C, proposed SB-46; RESOLUTION 4)
@@ END

@@ OP
target: SB-03
ref: AU3 check A, SB-03; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
and main.py L3944 (`_persist_candle`);
@@ NEW
and main.py L3944 (`_persist_candle`), and orders/structure_exit_manager.py L150 (`register_on_candle_close(self.on_1m_close)`), which runs only when that manager is built (SYS L634 `structure_exit_enabled: false`);
@@ END

@@ OP
target: SB-03
ref: AU3 check A, SB-03; RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
(A10 AX-07 reads the same texts for OP's reference).
@@ NEW
 Added at check, as the decisive later naming sources for the MATCH part: AU3C-IS-005 (the 24-Jul-2026 closure naming the breakeven manager), AU3C-IS-007 (D4 Option B, earlier, OPEN), AU3C-IS-008, AU3C-IS-009 and AU3C-IS-010 (C6 set: BEM "exits thread CLOSED", register IDs "X6, IA-P4-01 family"); they strengthen the writer's PATHS.md L408 (27-Jun) and EM L335-L338. (added at check: AU3 check A, SB-03; RESOLUTION 6 (AU3))
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
never constructed (MATCH with a recorded conflict), its "wired into the tick dispatcher" docstring is stale, and without a token map it would cache no price even if registered (ISSUE with a MATCH part)
@@ NEW
never constructed, its "wired into the tick dispatcher" docstring is stale, and without a token map it would cache no price even if registered (ISSUE)
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
Absence: the later registry (frozen 01-Aug-2026) names the module and records its absence as expected, replacing the docstring's wiring claim as to intended state: MATCH with a recorded conflict.
@@ NEW
Absence: the later registry (frozen 01-Aug-2026) names the module but gives only a registered finding ("zero importers repo-wide (IA-P4-01b)", EM L339-L342), which AU3C-IS-010 L204-L206 distinguishes from "dormant-by-decision"; on the same date (01-Aug) the integrity audit records "OQ-P4-2: FIX-134 wire-or-delete, per half (IA-P4-01) — Rama's; the SL-monitor half is tick-feed-gated" (AU3C-IS-011), an open question, not a replacement; the 24-Jul closure (AU3C-IS-005) names the trailing stop, the breakeven manager and the structure-exit manager, not SBM; the 25-Jul feed decision (AU3C-IS-009) does not name SBM. So the docstring's intended wiring (SBM L13) is not replaced, and the absence is a difference from it: ISSUE part, unresolved in the legacy records (OQ-P4-2 open; governed, per that line, by the feed decision's reopen trigger (a), a matter for Claude and Rama). A further stale text: AU3C-IS-014 (EM L22-L23 "NOT YET BUILT").
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
- Result and classification: ISSUE with a MATCH part. FACT (no importer;
@@ NEW
- Result and classification: ISSUE. FACT (no importer;
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
(d) fails (the later registry intends SBM absent). Not given.
@@ NEW
(d) holds (no source intends an empty map; the registry reason is a finding, not intent). Not given.
@@ END

@@ OP
target: SB-04
ref: AU3 check A, SB-04; AU3 check H.4-3; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
- Rama: not needed for the static facts (section 8, Q3 covers whether either dormant class was meant to run).
@@ NEW
- Rama: whether SBM was meant to be wired is a Rama question (OQ-P4-2 shows it was open on 01-Aug-2026; section 8, Q3 as split at check; not asked).
@@ END

@@ OP
target: SB-06
ref: AU3 check A, SB-06; RESOLUTION 6 (AU3)
kind: CORRECT
@@ FIND
a stop with `best_price - new_sl < step_pct x entry_price`
@@ NEW
a stop with `best_price - new_sl <= step_pct x entry_price` (within one step, inclusive; in exact arithmetic the stop could equal the best price)
@@ END

@@ OP
target: SB-06
ref: AU3 check A, SB-06; RESOLUTION 6 (AU3)
kind: ADD
pos: after
@@ FIND
The formula itself is ST4's (MATCH part, SB-36).
@@ NEW
 Added at check (P3-M02, not cited in the draft): STM L518 truncates a binary floating-point quotient, so when (distance − trigger)/step is a whole number the step count can come out one short (entry 100.0, best 100.8 → (0.0079999…−0.005)/0.003 = 0.999… → steps 0 → stop 100.5, a full step below the best). This is a further ISSUE part of this record (logic and calculation: at an exact step multiple the stop is one step less advanced than ST4's formula gives in exact arithmetic; the error is on the side of a less advanced stop; latent); SB-36 excludes it. (added at check: AU3 check A, SB-06; RESOLUTION 6 (AU3))
@@ END
