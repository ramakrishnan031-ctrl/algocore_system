# A09 AUDIT — intent sources, half (b): the legacy side — CHECK (CHECKER-B)

**Status:** WORKING CHECK of a read-only helper (CHECKER-B) on the writer's draft `A09_AUDIT_INTENT_SOURCES_B_LEGACY_DRAFT.md` (WRITER-B, final save 02-Dec-2026 13:05 IST); for Claude's assembly; not a project record. The draft was not edited. Nothing here is decided, classified or proposed for any register; no conflict between legacy sources is resolved and no source is preferred.
**Date:** 02-Dec-2026 (IST)
**Task:** the checker's role of half (b) of the A09 AUDIT intent-source collection (the IS brief): every row (IS-501 to IS-641, IC-501 to IC-536, CD-501 to CD-548, RS-501 to RS-514, ISB-P1 to ISB-P10, ISB-R1 to ISB-R4) re-read against the legacy source at its cited file and lines; the writer's points and open points resolved by evidence; omissions searched; section 6.1 verified.
**Provenance:** legacy trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read from the local read-only clone with `git show` and `git grep` only (the four credential-file exclusions on every `git grep`; output read through a mask of identifier-shaped text); project records algocore_system `main` at `14c9eaf03bbc9e7657a426c69f4536b7d26294cf` (written `14c9eaf`), read only; the AUDIT allocation manifest, Revision 2 (`A09_AUDIT_ALLOCATION_MANIFEST_REV2.tsv`, 309 items). Nothing was written to, run, imported, tested or installed in either repository; no endpoint was contacted; no test was run (tests read as text only); the legacy `AGENTS.md` is a legacy document only and no personal detail from it or from any legacy text is copied.

## 1. Method

### 1.1 Clone checks

- Before the check (02-Dec-2026, 13:07 IST): legacy clone `git rev-parse HEAD` = `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git status --short` printed nothing, `git rev-parse --is-shallow-repository` = `true`, one commit in `git log` (the baseline); algocore_system clone `git rev-parse HEAD` = `14c9eaf03bbc9e7657a426c69f4536b7d26294cf`, branch `main`, `git status --short` printed nothing. After the check: section 7.

### 1.2 What each verdict means

- **CONFIRMED**: the location is right; the paraphrase or quotation is faithful (quotations under 15 words); the date is the one the source gives (or the approved record's, named); the manifest item IDs exist in the manifest and fit; the Kind and the Weight follow the draft's own section 1.3 (a test, a comment or a name never by itself proof of intent). A "note" after CONFIRMED records a precision that changes nothing of substance.
- **CORRECTED**: a location, quotation, date, ID or statement is wrong or incomplete; the exact corrected text and location are given.
- **NOT SUPPORTED**: the cited source does not say what the row says.
- **RE-LABELLED**: the Kind or the Weight is changed (with the reason under section 1.3).
- **MOVED (IC<->CD)**: the row belongs in the other section (the draft's rule, ISB-P7: section 3 only where another legacy source states a different intent; section 4 where only the code contradicts the source).
- « » marks text this check proposes as a replacement (not a quotation of a source); quotations of sources are in double quotes, each under 15 words.
- Where a row needs both a correction and a re-label, both are given; the row is counted once, under its first-named verdict, in section 6.

### 1.3 How the rows were checked

- Every cited legacy line range was printed from `git show 970aabf:<path>` with line numbers and compared with the row; code facts in IC and CD rows were re-read in the code at the cited lines (and the STUDY statements named were read where the code reading depended on them); manifest IDs were checked by script against column `id` of the manifest (every `A09-AP-nn`, `A09-U-nn`, `A09-Q-nn` and every `A0n XX-nn` the draft cites); topic-record IDs not in the manifest were checked to be cited as context only.
- Script check of the manifest IDs: all 127 distinct `A09-…` IDs the draft cites exist; every `INH`, `OIR` and `REL` citation exists in the manifest except **`REL A06 EV-07`** (CD-510), which is A06's AUDIT record of the double prefix and is not a manifest item (section 2, CD-510). The other non-manifest IDs (A02 T-07, Open Issues A02-03, A06 RS-12, A07 IS-642, A08 IC-502, A08-29) are cited as context or as unchanged records, correctly.
- The draft's Weight column was checked against its own section 1.3: STATES only for a requirement, a locked decision, a build instruction, a design rule (a code comment may state one: "must", "never", "do not", a requirement ID) or a guide's statement of what a key is for; EVIDENCE for a comment, docstring, name, log text or test that describes what the code does or is expected to do; CONTEXT for audits, status lists, running logs and plans not carried out. Rows whose sources include test files but whose Weight names no EVIDENCE for them are RE-LABELLED (the test part only).

## 2. Verdicts per row

### 2.1 Block 1: IS-501 to IS-525

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IS-501 | CONFIRMED | SPEC L3 to L11 (status, authority, version 2026-04-14 L9), L148 to L154 (the capital file tree) | — |
| IS-502 | CONFIRMED | SPEC L66 to L79 | The row lists five of the six principles (it omits "No encryption" and "Pre-check before change", neither A09's); faithful. |
| IS-503 | CORRECTED | LOCKED L1 to L26; the category keys L32 to L416 | The FACT lists P10 among the locks beyond SPEC's 31, but P10 (L404) sits in LOCKED's `architecture_review` category with P1 to P18, which SPEC L10 counts ("31 (10 G + 3 Q + 18 P)"). Corrected FACT: «SPEC L10 counts 31 decisions (10 G + 3 Q + 18 P), among them P10 and P11a (LOCKED `architecture_review`, L218 to L416); LOCKED counts 181 (L25): it also holds module-level and strategy locks such as OP-LM1, EOD11, INV1 to INV10 and S3 to S13». |
| IS-504 | CONFIRMED | M15 L1 to L17; M16 L1 to L15; M17 L1 to L15; M23 L1 to L18; M20 L1 to L15; M30 L1 to L17; M34 L1 to L16 | Note: M23 and M30 head their lists "LOCKED DECISIONS (verbatim from locked_decisions.yaml)" (M23 L12) and "LOCKED DECISIONS REFERENCED" (M30 L12), M34 "LOCK (MAIN1-MAIN25)" (L15); the quotations M15 L6 to L7, M17 L5 and M20 L14 to L15 are exact. Dating as P07-S041 (the set's 2026-04-17 carried over for modules 15, 17 and 23). |
| IS-505 | CONFIRMED | `docs/trading_system_project_specific_rules.md` L7 to L33, L54 to L59, L142 to L146 | — |
| IS-506 | CONFIRMED | FER L1 to L7, L267; the dated sections L94, L105 | A09-AP-28 fits ("the intent sets held twice" is in its title). |
| IS-507 | CONFIRMED | ARCH L66 to L68, L82 to L88, L97 to L101 | — |
| IS-508 | CONFIRMED | README L30 to L49, L96 to L101 | The date note is right: the approved A08 intent-sources file (L142, L204) dates README L74 2026-07-16. |
| IS-509 | CONFIRMED | PM L1 to L15; SMAP L210 | — |
| IS-510 | CORRECTED | `tests/unit/test_price_math.py` L4, L65, L77; OPLACER L4388 | Quotation: L4 reads "Validates orders/price_math.py (FIX-004)." — not "Validate". Corrected text: the tests' docstring "Validates orders/price_math.py (FIX-004)" (L4) … |
| IS-511 | CONFIRMED | PM L23 to L27 | — |
| IS-512 | CONFIRMED | PATHS L1 to L2 (header 2026-08-07), L294 to L306; SMAP L1127 to L1145, L1414 to L1415 | The quotations ("the sole snap point", "was removed", "The only 3 clamp call sites", "Never-clamp exceptions (test-enforced)") are the text with the bold markup removed. |
| IS-513 | CONFIRMED | PM L30 to L57 | — |
| IS-514 | CONFIRMED | PM L65 to L72 | — |
| IS-515 | CONFIRMED | PM L89 to L116; M30 L120 to L122, L138 to L144 | — |
| IS-516 | CONFIRMED | PM L119 to L124; SYSCFG L206; CFGLOADER L351, L374 to L380; CFGGUIDE L238 to L239; P07-S005 (the constant used instead at A11's and A12's sites; `orders/eod_squareoff.py` L1543, `orders/order_reconciler.py` L2324) | — |
| IS-517 | CONFIRMED | PM L127 to L153 | — |
| IS-518 | CONFIRMED | PM L156 to L159; SYSCFG L204; CFGLOADER L346, L357 to L363; CFGGUIDE L236 to L237; `orders/order_reconciler.py` L3159, L3297, L3314 | — |
| IS-519 | CONFIRMED | PM L162 to L217 | — |
| IS-520 | CONFIRMED | PM L220 to L252; SYSCFG L205 (the comment carries "so an overnight gap-down still fills within the floor"); CFGLOADER L347 to L350, L365 to L372 | — |
| IS-521 | CONFIRMED | PM L255 to L256; `screening/secondary_screener.py` L21 to L26; IA L966 to L972 | — |
| IS-522 | CONFIRMED | PM L259 to L281 | — |
| IS-523 | CONFIRMED | PM L284 to L329; SMAP L1127 to L1140, L1458 to L1467 | — |
| IS-524 | CONFIRMED | PROC L1740 to L1774, L1744 to L1746 | — |
| IS-525 | CONFIRMED | PROC L1786 to L1798, L1840 to L1846 | — |

### 2.2 Block 2: IS-526 to IS-550

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IS-526 | CONFIRMED | PROC L1813 to L1835 | — |
| IS-527 | CONFIRMED | PROC L1771 to L1773, L1873 to L1893; SSCHEMA L90; the four gap files (L26, L25, L26, L26); YAMLGUIDE L36, L85; `tests/unit/test_fix130_sl_gap_buffer.py` L1 to L10, L113 to L125 (expected `sl * (1 - 0.003)`), L157 to L158 | — |
| IS-528 | CONFIRMED | LOCKED S3 L2624 to L2646, S4 L2648 to L2664, S5 L2666 to L2674 | — |
| IS-529 | CONFIRMED | LOCKED S6 L2676 to L2688, S13 L2757 to L2769; the three positional files L21; YAMLGUIDE L90 | — |
| IS-530 | CORRECTED | M30 SPW4 L113 to L134, SPW5 L136 to L150, SPW7 L165 to L174 | Quotation: "adjust sl to min/max" merges two quotations; M30 L130 to L131 read "adjust sl to min" and "adjust sl to max". Corrected text: bounds: "adjust sl to min", "adjust sl to max", "Log WARNING on adjustment" (L130 to L132). The rest is exact. |
| IS-531 | CONFIRMED | PROC L1897 to L1953 | The INTERPRETATION holds: `tgt_pct` 0.0 in all 16 files (P07-S003) against `tgt_min_pct` 0.003 (L1945). |
| IS-532 | CONFIRMED | PROC L1943 to L1951; CFGLOADER L573 to L575; SYSCFG L348; CFGGUIDE L351 to L353 | — |
| IS-533 | CONFIRMED | CFGLOADER L569 to L572 (in the processor's configuration class, beside `worker_count`); SYSCFG L344 to L353 (no `atr_fallback_mode`); `phase_g_medium_fixes.txt` L110 to L123; `second_audit_response.txt` L178 to L179; `mega_memory_and_fix_plan.txt` L284 to L290 | — |
| IS-534 | CONFIRMED | PROC L1058 to L1106; `tests/unit/test_fix067_ms1_fresh_anchor.py` L1 to L15; `docs/audit/full_system_audit_04july2026.md` L134; SMAP L1348 | — |
| IS-535 | CONFIRMED | IA L23 (session window), L575 to L610, L828 to L840 | — |
| IS-536 | CONFIRMED | LOCKED P11a L317 to L323; `gap_fade_long.yaml`, `gap_go_long.yaml`, `gap_go_short.yaml`, `range_breakout_long.yaml` L3; YAMLGUIDE L84, L94 | — |
| IS-537 | RE-LABELLED | PROC L2010 to L2026 | Weight STATES (code text) → **EVIDENCE**: the docstring describes what `continue_from_gate` does (bypasses steps 1 to 4, re-checks the kill switch and window, passes `release_ltp`); under the draft's section 1.3 a docstring that describes the code is implementation evidence, the weight the draft itself gives the `_derive_prices` and `_derive_target` docstrings (IS-524, IS-531). Location, quotations and date are right. |
| IS-538 | CONFIRMED | PROC L2375 to L2384, L188, L2432 to L2447, L2642 to L2643; SYSCFG L528 to L540; CFGLOADER L1182, L1211; PATHS L390; A08 intent-sources file IC-502 (L615) | Note: the STATES part rests on the rule-like comment L2446 ("Entry must sit on the profitable side of the structure SL") and the configuration comment (SYSCFG L540); the docstring and the parameter comment are descriptive. |
| IS-539 | CONFIRMED | PROC L2536 to L2562; SYSCFG L529; A08 intent-sources file L387 (IS-574: L2539 to L2542 dated 2026-09-10, `3fc1d2e`) | — |
| IS-540 | CONFIRMED | PROC L486, L530 to L542 (`_emit_signal_alert`; called at L1371, L2192 and, on the retest path, L2514) | — |
| IS-541 | CONFIRMED | `tests/unit/test_sr_v2_continue.py` L150, L164, L182, L226; `tests/unit/test_fix067_ms1_fresh_anchor.py` L46, L167, L184, L217, L244; `tests/unit/test_signal_processor.py` L1160 to L1180 | — |
| IS-542 | CONFIRMED | `tests/unit/test_price_math.py` L148 to L277 (L252 to L258: TGT 505 against a LONG fill 480); `tests/unit/test_nocil_clamp_fix.py` L214, L287; `tests/unit/test_tick_failsafe_snap.py` L60, L88 | — |
| IS-543 | CONFIRMED | PSZ L1 to L33 | — |
| IS-544 | CONFIRMED | M16 L17 to L127, L136 to L162 | Note for IC-538 (proposed, section 4): M16 PS8 (L86) lists `sl_price == entry_price` among the `ValueError` cases. |
| IS-545 | CONFIRMED | LOCKED P10 L404 to L411; SPEC L151 | — |
| IS-546 | CORRECTED | LOCKED QS5 L2829 to L2837, QS7 L2839 to L2846; `config/scoring_weights.yaml` L24 to L27 | Date: the scoring-file comment carries its own date. Corrected Date cell: «2026-04-14 (LOCKED); the scoring comment BUILD 1 (#4, 24-Jun; no year)». |
| IS-547 | CONFIRMED | PSZ L71 to L93 | — |
| IS-548 | CONFIRMED | PSZ L108 to L133, L245 to L252, L254 to L306 | — |
| IS-549 | CONFIRMED | PSZ L139 to L177; `tests/unit/test_ni5_position_sizer_policy_required.py` L77, L94, L105, L132 | — |
| IS-550 | CONFIRMED | PSZ L216 to L225; `docs/trading_system_project_specific_rules.md` L133 to L138; LOCKED PR10 L1385 to L1390 | — |

### 2.3 Block 3: IS-551 to IS-575

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IS-551 | CONFIRMED | PSZ L361 to L384; SYSCFG L244 to L259; `tests/unit/test_position_sizer_delivery_contract.py` L65, L77; `tests/unit/test_ni19_segment_split_is_partial_by_design.py` L48, L56; `tests/unit/test_delivery_config_independence.py` L338, L357, L536 | — |
| IS-552 | CONFIRMED | LOCKED S7 L2690 to L2698; PSZ L21, L341 to L353; M16 L105 to L109 | — |
| IS-553 | CORRECTED | PSZ L386 to L423; `config/expected_managers.yaml` L1 to L4, L233 to L239; `docs/design/sizing/current_sizing_chain_06aug2026.md` L134 to L136 | Date: "the registry entry IA-P3-02" is a tag, not a date; the registry gives its own ("Frozen 01-Aug-2026 against deployed code 297b587", L4). Corrected Date cell: «FIX-072 (no date); the registry frozen 01-Aug-2026 (L4; entry tag IA-P3-02); the note 06-Aug-2026». Quotations exact. |
| IS-554 | CONFIRMED | PSZ L426 to L428, L459 to L460, L641 to L655; SYSCFG L229 to L230 | — |
| IS-555 | CONFIRMED | PSZ L489 to L492; `tests/unit/test_fix066_entry_offset_margin.py` L88, L167, L226 | — |
| IS-556 | CONFIRMED | PSZ L502 to L512; `config/expected_managers.yaml` L226 to L232; `docs/audit/effect_verification_contract_01aug2026.md` L164; `tests/integration/test_q9_sizing_floors_caps_wired.py` L357 to L363 | — |
| IS-557 | CONFIRMED | PSZ L541 to L564, L602 to L615, L621 to L628; `tests/unit/test_mc6_zero_multiplier_skip.py` L64, L145; `tests/unit/test_fix133_dynamic_sizing.py` L92; `tests/unit/test_ni18_constraint_reports_multiplier.py` L61, L91; `tests/integration/test_q9_sizing_floors_caps_wired.py` L607, L645, L804 | — |
| IS-558 | CONFIRMED | PSZ L686 to L687, L707 to L720; SYSCFG L228, L231 to L236; CFGGUIDE L112 to L124 | — |
| IS-559 | CONFIRMED | PSZ L307 to L313 | — |
| IS-560 | CONFIRMED | PSZ L813 to L820; `tests/unit/test_position_sizer.py` L454, L509, L551, L565 | — |
| IS-561 | CONFIRMED | CFGGUIDE L95 to L110, L149 to L155; SYSCFG L219 to L243 | — |
| IS-562 | CONFIRMED | `current_sizing_chain_06aug2026.md` L1 to L5, L126 to L132, L196 to L213, L217 to L230, L241 to L256; `config_surface_review_06aug2026.md` L3 to L7; `tier_multiplier_measurement_06aug2026.md` L1 to L17, L56 to L71 | Note for IC-517: the tier measurement note (L16 to L17) records that every FIX-133 lift is "modifier-induced, never cap-induced" and holds "structurally" — a third legacy account on IC-517's question (section 2.6, IC-517). |
| IS-563 | CONFIRMED | `docs/v3/V3_STEP5_RISK_SIZING_GAPMAP.md` L3 to L5, L13 to L24, L28, L32 to L37, L57 to L60 | — |
| IS-564 | CONFIRMED | `docs/audit/q9_batch4_sizing_floors_caps_18jul2026.md` L1 to L29 | — |
| IS-565 | CORRECTED | `tests/unit/test_position_sizer.py` (names L144 to L1062); `tests/unit/test_diary4_tier_multiplier.py` L63, L70, L119, L148; `tests/integration/test_q9_sizing_floors_caps_wired.py` L874, L924, L937 | Not supported in part: "the ValueError cases (entry 0, stop equal to entry, intent, tier, lot, side)". The stop-equal-to-entry test is `test_sl_equals_entry_returns_failure` (L629; its docstring: "MED #8 / FIX-041: sl_price == entry_price -> SizingResult failure, no ValueError"; constraint `INVALID_SL_DISTANCE`, L634). Corrected text: «the ValueError cases (entry 0, intent, tier, lot, side: L618, L640, L651, L662, L673); a stop equal to the entry "returns failure" (L629)». Bears on also IC-538 (proposed, section 4). |
| IS-566 | CONFIRMED | RENG L1 to L56 | — |
| IS-567 | CONFIRMED | M17 L1 to L65, L95 to L185, L198 to L223 | — |
| IS-568 | CONFIRMED | M17 L67 to L93; MP01 L1, L371 to L392, L426 to L431; RUL L1 to L31, L69, L123 to L131, L392 to L397, L705 to L744 | Note: the verbatim sentence "One symbol may have only ONE SIMULTANEOUS OPEN position …" is MP01 L375's (M17 L71 has it in lower case); RUL L123 says "GATES 2 AND 3 ALREADY IMPLEMENT RULING 2" — the row's "checks 9 and 10" is the right mapping (RUL L719 to L720: gate 2 `CONTRARY_POSITION`, gate 3 `DUPLICATE_SYMBOL`). |
| IS-569 | CONFIRMED | PROC L781 to L800, L802 to L864; SYSCFG L285 to L302; CFGLOADER L778 to L784; RENG L175 to L180; `docs/audit/senco_double_entry_27jul2026.md` L1 to L13 | — |
| IS-570 | CONFIRMED | `tests/unit/test_one_trade_per_symbol_direction.py` L84, L98, L110, L137, L152, L181, L209, L221; `tests/unit/test_tick2_pipeline_scoped_daily_gate.py` L102, L110, L139, L148, L181, L198, L227 | — |
| IS-571 | CONFIRMED | PROC L745 to L760, L1289 to L1312 | — |
| IS-572 | CONFIRMED | `tests/unit/test_h7_strategy_cap_toctou.py` L103, L179, L194, L202, L213, L226 | — |
| IS-573 | CONFIRMED | RENG L543 to L563, L572 to L604, L620 to L651; SYSCFG L261 to L284; CFGLOADER L747 to L777; CFGGUIDE L126 to L133 | Note for CD-536: RENG L591 to L597 (FIX-185) carries the same "no overlap and no gap" partition claim as FMGR L1579 to L1587 (section 2.8, CD-536). |
| IS-574 | CONFIRMED | LOCKED Q1 L187 to L193, P4 L270 to L277, P5 L278 to L284 | Note for CD-529: P5 applies "Same enforcement as P4" to `max_open_positions` as well (L280). |
| IS-575 | CONFIRMED | RENG L345 to L350, L673 to L675, L805 to L812; CFGGUIDE L141 to L147; SYSCFG L315; `docs/audit/consecutive_losses_gate_wired_19jul2026.md` L1 to L22; `ops_dashboard/docs/G2a_capacity_inventory.md` L55 | — |

### 2.4 Block 4: IS-576 to IS-600

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IS-576 | RE-LABELLED | RENG L168 to L170, L684 to L701; SYSCFG L316 to L317, L324; CFGLOADER L801 to L806; CFGGUIDE L60 to L77; `docs/design/b1_daily_loss_unrealized_mtm_design_02jul2026.md` L1 to L27; `tests/unit/test_risk_engine.py` L786, L812, L1363, L1385, L1403 | Weight "STATES (code text, configuration and design)" → **"STATES (code text, configuration and design); EVIDENCE (tests)"**: the row quotes two test names, which the draft's section 1.3 makes EVIDENCE. Everything else is exact. |
| IS-577 | RE-LABELLED | DEC01 L1 to L37 (L3 the hold quoted from 17-Jul; L7 "UPDATE 19-Jul-2026"); FMGR L1234 to L1239, L1294 to L1298; `core/state_store.py` L2649 to L2661; `tests/unit/test_e4_w10_pnl_contract.py` L1 to L23 | Weight → **"CONTEXT (an open decision); STATES (code text); EVIDENCE (test)"** (the test's docstring is quoted). |
| IS-578 | RE-LABELLED | RENG L171 to L173, L352 to L358, L425 to L446, L733 to L745; SYSCFG L313 to L314, L318 to L323; CFGLOADER L808 to L815; `docs/audit/f1_trades_sector_16jul2026.md` L1 to L11; `tests/unit/test_risk_engine.py` L913, L985, L1030; `tests/unit/test_gate8_sector_toctou.py` L85, L107, L131 | Weight → **"STATES (code text and configuration); CONTEXT; EVIDENCE (tests)"**. |
| IS-579 | RE-LABELLED | RENG L765 to L794; M17 L77 to L91; `tests/unit/test_risk_engine.py` L1057, L1075, L1097, L1122, L1145 | Weight → **"STATES (code text); EVIDENCE (tests)"**. |
| IS-580 | CORRECTED | RENG L157 to L167, L181 to L190, L223 to L231, L322 to L341; CFGLOADER L762 to L777; `tests/unit/test_ni9_delivery_count_caps_required.py` L52, L61, L74; `tests/unit/test_ni3_delivery_count_caps_are_live.py` L56, L75, L92 | Quotation length: the row's quotation from L158 to L159 (beginning "carried silent defaults" and ending "takes NO defaults") is one continuous quotation of 16 words; the draft's length check counted the nested quotation separately. Corrected text: the delivery count caps "carried silent defaults of 3 / 5" (L158), against the class docstring's "takes NO defaults" (L159). |
| IS-581 | CONFIRMED | RENG L85 to L100, L112 to L143, L248 to L253, L267 to L291, L295 to L309, L543, L684 | — |
| IS-582 | CONFIRMED | DEC02 L1 to L29 (L12: "the risk sizer is dead by algebra") | — |
| IS-583 | CONFIRMED | DEC10 L1 to L14, L28 | — |
| IS-584 | CONFIRMED | `docs/v3/V3_STEP5_RISK_SIZING_GAPMAP.md` L18, L44 to L55 | — |
| IS-585 | CONFIRMED | `tests/unit/test_risk_engine.py` (the eleven quoted names, L296 to L1294); `tests/integration/test_q9_consecutive_losses_wired.py` L217, L312, L351, L389; `tests/integration/test_q9_daily_loss_limit_wired.py` L267; `tests/unit/test_phase3_delivery_caps_conditional_capital.py` L177, L203; `tests/unit/test_delivery_config_independence.py` L284, L300 | — |
| IS-586 | CONFIRMED | FMGR L1 to L75 | — |
| IS-587 | CONFIRMED | M15 L1 to L195, L208 to L251 | — |
| IS-588 | CONFIRMED | FMGR L118 to L146; SYSCFG L196 to L199; CFGGUIDE L79 to L84 | — |
| IS-589 | CONFIRMED | FMGR L254 to L268, L426 to L443, L503 to L519; FER L96 to L105; `current_sizing_chain_06aug2026.md` L199 to L203 | — |
| IS-590 | CONFIRMED | FMGR L183 to L204, L229 to L241, L530 to L539, L560 to L563; SYSCFG L203; CFGGUIDE L235 | — |
| IS-591 | RE-LABELLED | FMGR L689 to L702, L739 to L756; `docs/audit/system_security_audit_02jul2026.md` L152; IA L2047 to L2053; `ops_dashboard/backend/readers/db_reader.py` L501 to L504; `tests/unit/test_phase19_batch2.py` L83, L177, L181 | Weight → **"STATES (code text); CONTEXT; EVIDENCE (tests)"** (the Kind names TEST; the tests are cited as the only callers). Quotations exact. |
| IS-592 | CONFIRMED | FMGR L636 to L687; LOCKED OP-LM1 L626 to L646, OP-LM2 L648 to L668 | — |
| IS-593 | CONFIRMED | FMGR L787 to L871; `orders/order_placer.py` L1224 to L1272; SYSCFG L325 | — |
| IS-594 | CONFIRMED | FMGR L900 to L1005 | — |
| IS-595 | RE-LABELLED | FMGR L1042 to L1205 (L1045, L1070, L1089, L1187); `docs/design/a1_e1_orphan_fix_design_02jul2026.md` L1 to L5, L38 to L43; `docs/design/a2_timeout_retry_design_02jul2026.md` L1 to L4, L16, L51, L70 to L77, L91; `tests/unit/test_mc5_commit_adopted_cas.py` L101, L175, L245 | Weight → **"STATES (code text and design); EVIDENCE (tests)"**. |
| IS-596 | CORRECTED | FMGR L1213 to L1298, L1337 to L1344, L1383 to L1395; `tests/unit/test_mc7_release_committed_margin.py` L122, L183 | Quotation: "a full close frees exactly M1" drops a parenthesis without marking it; L1273 to L1274 read "a full close (sum of exit_qty == committed_qty) frees exactly M1" (L1385 to L1386: "a full close frees exactly the committed M1"). Corrected text: "a full close … frees exactly M1" (L1273 to L1274). Also RE-LABELLED: Weight → "STATES (code text); EVIDENCE (tests)". |
| IS-597 | CONFIRMED | FMGR L1544 to L1595, L1688 to L1712 | — |
| IS-598 | CONFIRMED | FMGR L414 to L422, L1649 to L1685 | — |
| IS-599 | CONFIRMED | LOCKED EOD11 L1542 to L1555; FMGR L1729 to L1731, L1993 to L1996, L2215 to L2217; `core/state_store.py` L1281 to L1298; `core/schema.sql` L171, L1622 | — |
| IS-600 | CONFIRMED | `tests/unit/test_fund_manager.py` (names L112 to L2359; the BL-4 kills L2084 to L2176); `tests/unit/test_unit3a_leverage_validation.py` L98, L165, L200, L229 | — |

### 2.5 Block 5: IS-601 to IS-625

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IS-601 | CONFIRMED | SPEC L42 to L43, L48 to L49, L690 to L700, L761 to L770, L823 to L829 | — |
| IS-602 | CONFIRMED | LOCKED G3 L69 to L78, P7a L295 to L302, INV1 L1578 to L1590, INV2 L1592 to L1604, RC8 L2278 to L2287 | — |
| IS-603 | CORRECTED | INVM L1 to L50, L76 to L105, L124 to L153, L180 to L184, L224 to L231; M23 L12 to L109, L125 to L150 | Quotation: M23 L96 to L97 read "tolerance is parameter, not config — invariant tolerance is mathematical constant" (no "a"). Corrected text: M23: the tolerance "is parameter, not config — invariant tolerance is mathematical constant" (L96 to L97). Note: the module docstring lists INV1 to INV9 (L10 to L36) and cites INV10 only at L39. |
| IS-604 | CONFIRMED | FMGR L149 to L157, L2389 to L2470, L2476 to L2489; LOCKED INV7 L1661 to L1674 | — |
| IS-605 | CONFIRMED | `docs/pending_skipped_items.txt` L28 to L35, L41 to L44 | — |
| IS-606 | CONFIRMED | FMGR L25 to L30, L1433 to L1436, L2518 to L2550; `core/schema.sql` L505 to L538; DBREF L1 to L6, L160 to L206, L245 to L262 | Note for CD-540 and ISB-P7: DBREF L258 to L260 records that the replay walks OPEN/PARTIAL trades only, so unterminated reservations "do NOT affect live capital" — a second legacy account (besides IS-639) that treats the narrow replay as protective (section 3). |
| IS-607 | CONFIRMED | FMGR L23 to L24, L1411 to L1419, L1424 to L1431, L1450 to L1461, L1474 to L1486 | — |
| IS-608 | CONFIRMED | FMGR L1938 to L1957; `orders/order_reconciler.py` L3700 to L3724; M15 L19 to L20 | — |
| IS-609 | CONFIRMED | FMGR L377 to L396, L1779 to L1830, L1852 to L1871, L1874 to L1877; `tests/unit/test_fix1_carried_position_rehydrate.py` L195, L258, L283, L325, L381 | — |
| IS-610 | CONFIRMED | FMGR L39 to L50, L1724 to L1766, L1972 to L1982, L1993 to L1996, L2096 to L2136 | — |
| IS-611 | CONFIRMED | DRH L1 to L51, L66 to L70, L96 to L98, L164 to L166, L240 to L250; CFGLOADER L1868 to L1873; `main.py` L3849 to L3852 | — |
| IS-612 | CONFIRMED | SYSCFG L726 to L730; CFGGUIDE L402 to L409; DEC11 L1 to L11, L85 to L97, L175 to L182 | — |
| IS-613 | CONFIRMED | DMDF L1 to L27; `docs/audit/mc1_live_seed_rederivation_20jul2026.md` L1 to L11; `main.py` L2747 to L2752; `tests/unit/test_mc1_live_seed_rehydrate.py` L140, L248, L296, L353, L423; `tests/integration/test_q9_live_seed_mc1_wired.py` L244, L282, L383 | — |
| IS-614 | CONFIRMED | `main.py` L982 to L986, L1015 to L1034, L4189 to L4205; `orders/order_reconciler.py` L3841 to L3848 | — |
| IS-615 | CONFIRMED | the test lines named (all names present; `test_rehydrate_uses_entry_actual_price_over_target` at `tests/unit/test_fund_manager.py` L1606) | — |
| IS-616 | CONFIRMED | GOV L1 to L10, L18 to L24, L42, L49 to L56, L63, L72 to L77 | — |
| IS-617 | CONFIRMED | GOV L144 to L185 | — |
| IS-618 | CONFIRMED | SYSCFG L732 to L736; CFGLOADER L1838 to L1844; CFGGUIDE L411 to L414; `main.py` L846 to L854 | — |
| IS-619 | CORRECTED | MP01 L1 (title date), L1660 | Date: "01-Aug-2026 (file; entries to 04-Aug)" — the line carries entries to 05-Aug-2026 ("SUPERSEDED 05-Aug (§G4)"; "A FOURTH MEMBER REGISTERED 05-Aug"), and the "net of blocked margin" statement this row cites for IC-501 sits in that 05-Aug sub-entry. Corrected Date cell: «01-Aug-2026 (file); the H4 item 04-Aug, the drift sub-entry ("net of blocked margin") 05-Aug-2026». Note: the same line also records "Rama's target architecture" (a legacy attribution; proposed RS-515) and the H1, H3, H5 and H7 coupling records (proposed IS-655, section 4). |
| IS-620 | CONFIRMED | `tests/unit/test_fix130_strategy_governor.py` L90, L100, L110, L145, L161, L201, L222 | — |
| IS-621 | CONFIRMED | PALLOC L1 to L19, L37 to L50, L64 to L69, L78 to L86 | — |
| IS-622 | CONFIRMED | SYSCFG L241 to L243; CFGLOADER L476 to L478; CFGGUIDE L149 to L155; `main.py` L2866 to L2873; PSZ L561 to L563; `ops_dashboard/docs/G2a_capacity_inventory.md` L76; `tests/unit/test_fix133_dynamic_sizing.py` L45, L56, L67, L92, L105; `tests/unit/test_mc6_zero_multiplier_skip.py` L145 | — |
| IS-623 | CONFIRMED | DEC06 L1 to L30; `tests/integration/test_q9_sizing_floors_caps_wired.py` L60 to L70, L874; `core/config_auditor.py` L446 to L452 | — |
| IS-624 | CONFIRMED | SHENG L1 to L20, L69, L105 to L108, L143, L168 | — |
| IS-625 | CONFIRMED | `tests/unit/test_fix135_shadow_engine.py` L55, L66, L82, L92, L111 to L170, L207, L227; DBREF L62, L367 | — |

### 2.6 Block 6: IS-626 to IS-641 and IC-501 to IC-509

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IS-626 | CONFIRMED | `allocation/portfolio_allocator.py` L179 to L181 | — |
| IS-627 | CONFIRMED | SYSCFG L207, L212, L236, L271, L316, L727 to L729; LOCKED CL3 L751 to L754; README L98 to L101 | — |
| IS-628 | CONFIRMED | SYSCFG L203, L229, L230, L325; `main.py` L2718 to L2736, L2839 to L2863 (none of the four keys occurs anywhere in `main.py`) | — |
| IS-629 | CONFIRMED | `docs/temp_config_tracker.md` L1 to L23; AGENTS L97 (read through a mask; a legacy document only) | — |
| IS-630 | CONFIRMED | `docs/SYSTEM_ASSUMPTIONS.md` L1 to L3, L9, L18, L28 | — |
| IS-631 | CONFIRMED | `docs/SSOT_AUDIT.md` L1 to L11 | — |
| IS-632 | CONFIRMED | `config/expected_managers.yaml` L1 to L12, L38 to L56, L163 to L168, L226 to L295, L380 | — |
| IS-633 | CONFIRMED | `core/config_auditor.py` L171 to L180, L392 to L396, L434 to L452, L468 to L477 | — |
| IS-634 | CONFIRMED | `config_surface_review_06aug2026.md` L1 to L8, L65 to L70, L78, L87 to L100 | — |
| IS-635 | CONFIRMED | PROC L2376 to L2379; SYSCFG L127 | — |
| IS-636 | CORRECTED | PATHS L283 to L292; PROC L2375 to L2418; A07 AUDIT SL-29, SL-30 (L1175 to L1176) | Location of the FACT: "the retest resumption also re-checks strategy control (PROC L2377 to L2378)" cites the docstring; the code fact is at L2411 to L2418 (`strategy_will_trade(...)`, reject `STRATEGY_CONTROL`), the lines A07 SL-30 cites. Corrected text: «(PROC L2411 to L2418; the docstring L2377 to L2378 says the same)». |
| IS-637 | CONFIRMED | `sizing_thread_conclusions_06aug2026.md` L1 to L8, L100 to L130; `margin_calibration_07aug2026.md` L1 to L28 | — |
| IS-638 | CONFIRMED | `delivery_config_surface_06aug2026.md` L1 to L13, L64 to L131 | — |
| IS-639 | CORRECTED | `docs/audit/q9_batch5_post_restart_capital_18jul2026.md` L1 to L28, L129 to L153, L174 to L187; also L30, L209, L236 | Location: the runtime statements the row names lie outside its cited ranges — "Production runs `--mode live`" is at L30 and L209, the measured zero counts at L236. Corrected Source cell: «… L1 to L28, L30, L129 to L153, L174 to L187, L209, L236». |
| IS-640 | CONFIRMED | `docs/audit/q9_batch3_capital_invariant_18jul2026.md` L1 to L20, L35 to L43 | — |
| IS-641 | CONFIRMED | `docs/audit/q9_batch1_daily_loss_wired_18jul2026.md` L1 to L8, L44 to L60, L71 to L73 | — |
| IC-501 | CORRECTED | FMGR L1944 to L1949, L1424 to L1431; M15 L20; SPEC L697; `orders/order_reconciler.py` L3710 to L3712, L3721; MP01 L1660 | Date: the MP01 statement "net of blocked margin" is in the sub-entry "REGISTERED 05-Aug" of L1660, so Y's date is "MP01 05-Aug", not "MP01 to 04-Aug" (as IS-619). The order of dates is unchanged (Y later). Note: on side X, M-C1 speaks to today's realized P&L, while M15 FM2 ("broker net (cash + holdings)") and SPEC C.5 speak to whether `net` is the total; the heading would cover all six sources as "What broker `net` contains (today's realized P&L; blocked margin; cash or total)". Sources stay side by side, none chosen. |
| IC-502 | CONFIRMED | INVM L25 to L33, L224 to L233; `tests/unit/test_invariant.py` L583, L604 | — |
| IC-503 | CONFIRMED | GOV L4 to L9, L42 (the set is only added to, L132; never cleared), L60 to L63, L144 to L174 | — |
| IC-504 | CONFIRMED | LOCKED S4 L2662; SSCHEMA L90; the gap files; PROC L1877 to L1883; the FIX-130 tests | — |
| IC-505 | CONFIRMED | LOCKED S6 L2676 to L2688; the positional files L21, L27; V3S5 L57 to L60 | — |
| IC-506 | CONFIRMED | LOCKED S3 L2635, S13 L2761, L2764; SSCHEMA L95; YAMLGUIDE L43, L90; `orders/order_placer.py` L4153 to L4178 | — |
| IC-507 | CONFIRMED | M30 L149 to L150; `orders/order_placer.py` L2870 to L2878 | — |
| IC-508 | CONFIRMED | M17 L52 to L63, L77 to L81; RENG L20 to L23 | — |
| IC-509 | CONFIRMED | SPEC L49; LOCKED G3 L71, P7a L297, INV2 L1595 to L1599, INV7 L1661 to L1671; INVM L12 to L15, L76 to L88; README L40 to L41; FMGR L12 to L13, L2397 to L2398, L2459 to L2460; q9 batch-3 L39 to L41 | — |

### 2.7 Block 7: IC-510 to IC-534

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IC-510 | CONFIRMED | LOCKED P10 L404 to L406; SPEC L151; M16 L17 to L30; PSZ L11, L266 to L285 | — |
| IC-511 | CONFIRMED | M16 L36 to L37; PSZ L139 to L148, L154; `tests/unit/test_ni5_position_sizer_policy_required.py` L77 | — |
| IC-512 | CONFIRMED | M16 L56 to L57; PSZ L80 to L90; the code's `constraint=` values (eleven distinct, no "TIER") | — |
| IC-513 | CONFIRMED | V3S5 L34 to L37; SMAP L1390 to L1391 (entry 2026-06-25); CFGGUIDE L83 to L84; PATHS L292; PSZ L366 to L373; SYSCFG L142, L149, L155, L244 to L252, L276 to L277; RENG L557 to L563; CFGLOADER L754 to L760 | Notes (nothing chosen): the guide's line carries no date of its own (header 2026-06-19; the same guide has BUILD 1 sections of 24-Jun); the X sources are dated status descriptions (19-Jun to 12-Jul), and PATHS L292 itself marks the parking as a stage ("Delivery (CNC) parked → Slice 2.5"); MP01 L1660 records "THE FIRST DELIVERY FILL HAS OCCURRED" in its 05-Aug sub-entry (operator-reported; a runtime claim, UNKNOWN / NOT ESTABLISHED); RENG L312 to L315 still carries a conditional clause of the kind NI-3 removed elsewhere ("ALWAYS while force_intraday_only coerces every strategy to INTRADAY"). Bears on ISB-R2 (section 3). |
| IC-514 | CONFIRMED | LOCKED S7 L2695; PSZ L21, L341 to L353; M16 L105 to L109; M30 L120 to L122; PROC L1836 to L1839 | — |
| IC-515 | CONFIRMED | `current_sizing_chain_06aug2026.md` L134 to L136; PSZ L387; `config/expected_managers.yaml` L4, L233 to L239; `main.py` L2840 to L2863 (no adapter passed) | — |
| IC-516 | CONFIRMED | SYSCFG L241; CFGGUIDE L153 to L155; `main.py` L2873; G2a L76; PSZ L561 to L563; the M-C6 test L145; batch-4 L26 to L28; DEC06 L13, L17; the q9 test L874; `core/config_auditor.py` L449; DEC02 L18 | — |
| IC-517 | MOVED (IC→CD) | `current_sizing_chain_06aug2026.md` L249 to L251; `tests/integration/test_q9_sizing_floors_caps_wired.py` L607, L645; `sizing_thread_conclusions_06aug2026.md` L123 to L129; `tier_multiplier_measurement_06aug2026.md` L16 to L17; PSZ L524, L602 to L615 | Neither side states intent: X (the note's open question 4) describes what the floor "can" do; Y holds two tests (EVIDENCE) and a ladder that "takes no ruling" (IS-637, CONTEXT); the tier measurement note (L16 to L17) also describes the code: every FIX-133 lift is "modifier-induced, never cap-induced". Under the draft's own rule (ISB-P7) a description that only the code contradicts belongs in section 4. Proposed section-4 row (number at assembly): Source `current_sizing_chain_06aug2026.md` L249 to L251 (IS-562; 06-Aug-2026); states: the floor "can raise a delivery position above what risk, capital and concentration jointly allowed"; code: the floor (PSZ L605) runs only after the exit for `raw_qty <= 0` (L524), so with a multiplier of 1.0 or less it cannot exceed `raw_qty`; a multiplier above 1.0 lifts the size above the rung, up to 2× (P02-S189); the q9 tests and the tier note describe the same code. The draft's INTERPRETATION is kept: the note's example ("one share and none") matches a lift above the tier-weighted size. |
| IC-518 | CONFIRMED | RENG L175; SYSCFG L285; CFGLOADER L778; PROC L804, L821 to L823, L862 to L863 | Stays IC: the docstring states the counting rule as a rule (L821 to L823: a REJECTED or FAILED entry "must not consume the day's slot"), as STUDY 12.3 lists it. |
| IC-519 | CONFIRMED | SYSCFG L267 to L271; CFGGUIDE L130; RENG L545 to L556 | — |
| IC-520 | CONFIRMED | CFGLOADER L782 to L783; MP01 L377 to L380; M17 L86 to L89; RUL L394; SYSCFG L290 to L293, L302; PROC L841 to L846 | — |
| IC-521 | CONFIRMED | LOCKED Q1 L189 to L190; SYSCFG L271; SMAP L1412 to L1413 (entry 2026-06-24) | — |
| IC-522 | CONFIRMED | RENG L30, L345 to L348, L805 to L812; CFGGUIDE L145; G2a L1 to L6, L55 | — |
| IC-523 | CONFIRMED | CFGGUIDE L60 to L69; B-1 design L4; SYSCFG L324; CFGLOADER L801 to L805; DEC01 L9 | — |
| IC-524 | CONFIRMED | DEC01 L3, L14 to L16, L23; FMGR L1234 to L1239, L1294 to L1298; `core/state_store.py` L2651 to L2661; the E4/W10 test L1 to L23; batch-1 L44 to L46 | — |
| IC-525 | CONFIRMED | FER L96 to L105 (L101 in full: "… and the system is unaware of leverage by design"); FMGR L16 to L17; M15 L38 to L46; CFGGUIDE L91; `sizing_thread_conclusions_06aug2026.md` L107 to L114 | Stays IC (ISB-P7): FER L101 states leverage-unawareness as a design property ("by design"), and M15 FM4 states leverage by intent as a lock; two statements of intent. The draft's INTERPRETATION is apt: L101's surrounding rule is the reservation invariant, which `current_sizing_chain_06aug2026.md` L199 records as "RECORDED, NOT IMPLEMENTED". |
| IC-526 | CONFIRMED | FMGR L38, L73, L1225 to L1239, L1285; M15 L83 to L85, L189 to L194 | Stays IC (ISB-P7): M15 itself states both (FM5 subtracts costs; FM17 "receives net values from caller"). |
| IC-527 | CONFIRMED | M15 L132; INVM L15, L49; LOCKED INV2 L1597; PSI L35, L42; M23 L96 to L97; FMGR L149 to L157 (`_INVARIANT_TOLERANCE = 1.0`) | Note: PSI L42 ("Make _INVARIANT_TOLERANCE configurable") and M23 L96 to L97 ("tolerance is parameter, not config") sit on a second axis, configurability, not on the 0.01-against-1.0 axis the two columns are headed with; nothing chosen. |
| IC-528 | CONFIRMED | LOCKED P7a L297, INV2 L1599, INV7 L1667 to L1668; M23 L128 to L131; INVM L15, L76 to L80; M15 L83; FMGR L1325 | — |
| IC-529 | CONFIRMED | FMGR L560 to L561, L689 to L694; `ops_dashboard/backend/readers/db_reader.py` L501 to L503; security audit L152; IA L2049 to L2052; PM L171 to L172; no non-test caller of `release_slm_buffer` (`git grep`) | Note: CD-532 is the same matter (section 2.8). |
| IC-530 | CONFIRMED | FMGR L1729 to L1731, L1993 to L1996, L2215 to L2217; LOCKED EOD11 L1547 to L1548; `core/state_store.py` L1281 to L1298 | — |
| IC-531 | CONFIRMED | SPEC L763 to L766; DRH L22 to L28; SYSCFG L727 to L729; CFGGUIDE L404; ARCH L88; DEC11 L3 | — |
| IC-532 | RE-LABELLED | LOCKED INV7 L1661 to L1674; M23 L83 to L89; FMGR L2389, L2394; INVM L25 to L33 | Not a conflict of intended behaviour: two different legacy decisions share the identifier "INV7" (LOCKED INV7, the delegation; INVM INV7, rounding to paise), and both are in the code (as the row says). The row itself calls it "A records point". Suggested: carry it as a records observation outside the IC count (the approved A07 and A08 files keep records observations separate); IC-509, IC-528 and ISB-R1 keep their references unchanged. |
| IC-533 | CONFIRMED | CFGGUIDE L407 to L408; DRH L29 to L40; DEC11 L85 to L90 | — |
| IC-534 | CONFIRMED | `allocation/portfolio_allocator.py` L179 to L181; SYSCFG L318 to L322; RENG L171 to L173, L743 to L745; F1 record L1 to L11 | — |

### 2.8 Block 8: IC-535, IC-536 and CD-501 to CD-523

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| IC-535 | CONFIRMED | `docs/temp_config_tracker.md` L3, L16 to L18; PSI L31 to L32; SYSCFG L200 to L202, L316; CFGGUIDE L72 | Note: the two X sources also differ from each other on the absolute key's production value (tracker 1250.0, L16; PSI "100000 -> 10000", L32); both are X, nothing chosen. |
| IC-536 | CONFIRMED | `docs/SSOT_AUDIT.md` L3, L7; SPEC L42 to L43; project rules L22; DBREF L245 to L250; q9 batch-5 L176 to L182 | Stays IC (ISB-P7): SSOT_AUDIT names the ledger as the "Truth source" (a statement of design), SPEC principle 1 names the broker; the batch-5 record and DBREF are accounts of the code. |
| CD-501 | CONFIRMED | PM L4 to L8; PROC L1836 to L1839, L1924 to L1936; `orders/shadow_tracker.py` L848 to L853; `capital/kill_switch.py` L1380 to L1383 | Note: PM's own scope sentence (L6 to L8) names only the placer's and the shadow tracker's formulas; M30 SPW4 and SPW5 (2026-04-17) had specified the stop and target formulas inside the processor's own methods (context only; no intent on centralisation). |
| CD-502 | CONFIRMED | PM L23 to L26; `orders/eod_squareoff.py` L1542 to L1544; `orders/order_reconciler.py` L2323 to L2325, L3297, L3314; `orders/order_protocol_limit.py` L324 to L327, L346 to L349, L375 to L379, L560 to L563; PATHS L306 | — |
| CD-503 | CONFIRMED | PM L141 to L153; CFGLOADER L374 to L380 | — |
| CD-504 | CORRECTED | PM L187 to L189, L197 to L198, L201 to L213; P01-S030, P01-S032 | Last sentence (ISB-P4): the raise for `offset_pct < 0` is in the STUDY — P01-S030 records it as a FACT ("`offset_pct < 0` raises `ValueError`"); only its absence from the docstring's "Raises" is this half's reading. Corrected text: «FACT (P01-S030): L205 to L206 also raise for `offset_pct < 0`; that "Raises" (L197 to L198) does not list it is this half's own comparison (the STUDY does not make it; the same omission as CD-503).» The re-computation (0.05 and 0.04 give 0.0; 0.10 gives 0.05) was re-done and holds. |
| CD-505 | CONFIRMED | PM L264 to L265; `orders/order_protocol_limit.py` L328, L352, L564 | — |
| CD-506 | CONFIRMED | PM L268 to L269, L341 to L354 (99.97 against upper 102: upper_safe 99.95, `was_clamped` False — re-computed) | — |
| CD-507 | CONFIRMED | PM L306 to L307, L317 to L320, L341 to L373; `orders/order_protocol_limit.py` L323, L559; `tests/unit/test_price_math.py` L252 to L258 | — |
| CD-508 | CONFIRMED | PROC L1754 to L1774, L1786 to L1798, L1803 to L1807, L1825 to L1835, L1840 to L1846, L1901 to L1951 | — |
| CD-509 | CONFIRMED | LOCKED S4 L2662, S5 L2666 to L2672; SSCHEMA L90, L94, L322 to L326; P07-S003 (four files carry the field) | — |
| CD-510 | CORRECTED | CFGLOADER L571; `phase_g_medium_fixes.txt` L119 to L120; PROC L1201, L1805, L1916; `tests/unit/test_signal_processor.py` L1162, L1178 | Bears on: "REL A06 EV-07" is not a manifest item (the manifest's REL list has A06 EV-06, EV-08, EV-11, EV-19, EV-20, EV-22). A06 EV-07 is A06's AUDIT record of the double prefix (A06 AUDIT L371, L4204). Corrected cell: «A09-AP-19, A09-U-02; A06 EV-07 (A06's AUDIT record of the double prefix; not a manifest item; context, unchanged)». |
| CD-511 | CONFIRMED | PROC L1074 to L1075, L2236 to L2238; IA L586 | Note: PROC L2236 to L2238 is dated 2026-09-10 by the approved A06 AUDIT (L4720) — after 02-Sep-2026; it has no row of its own (proposed IS-650, section 4). |
| CD-512 | CONFIRMED | PROC L537, L2514, L2561 | — |
| CD-513 | CONFIRMED | PSZ L5 to L7, L10, L32, L251, L357, L396, L510; P02-S122 | — |
| CD-514 | CONFIRMED | PSZ L80 to L90; the eleven `constraint=` values | — |
| CD-515 | CONFIRMED | PSZ L246 to L249; nine `return SizingResult(` (L441, L474, L530, L592, L669, L696, L738, L770, L800) | — |
| CD-516 | CONFIRMED | PSZ L295 to L297, L489 to L491; no file under `orders/` contains `entry_offset_pct`; the three non-test call sites (PROC L1112, L2108, L2455) pass no `entry_offset_pct` | Note: M30 SPW4 (L116 to L118) applies the offset in `_derive_prices`, below the trigger for a LONG — context for the premise, not a contrary statement about the placer. |
| CD-517 | MOVED (in part, CD→IC) | PSZ L266 to L306, L429 to L454, L238 to L242; M16 L83 to L91; `phase_g_medium_fixes.txt` L63 to L71; `phase_i_final_verdict.txt` L39, L117; `tests/unit/test_position_sizer.py` L629 to L636 | The clause "a stop equal to the entry is returned as a failed result … not raised" is a matter on which another legacy source states a different intent: M16 PS8 (L86) and the docstring's "Raises" (L303 to L305) say `ValueError`; the MED #8 fix instruction (L67 to L71) says "Reject with SizingResult(success=False, reason="SL_DISTANCE_ZERO")"; that clause moves to section 3 as proposed **IC-538** (section 4). The rest of the row (the formula omissions and the unlisted `_require_delivery` raise) stays in section 4, CONFIRMED. |
| CD-518 | CONFIRMED | PSZ L155 to L160, L602 to L607; CFGLOADER L453 to L457 (bare floats, P07-S006); the ladder (`sizing_thread_conclusions_06aug2026.md` L128) | — |
| CD-519 | CONFIRMED | PSZ L459 to L474, L602 to L605, L641 to L656 (2,117 × 2 = 4,234, re-computed) | — |
| CD-520 | CONFIRMED | `config/expected_managers.yaml` L232; PSZ L502 to L512, L524 to L538 (both cases re-derived: a 0/0 tie reports RISK; at `sl_max_pct` 0.08 the risk and concentration quantities can floor to the same integer) | — |
| CD-521 | CONFIRMED | PSZ L549 to L551, L605, L639 (raw 100 shares in lots of 50, × 0.3 = 30, 0 lots — re-computed) | — |
| CD-522 | CONFIRMED | ARCH L66 to L68, L97 to L101; P07-S026 | — |
| CD-523 | CONFIRMED | RENG L12 to L13, L278 to L279; the engine reads `sizing_result.success`, `.reason`, `.bucket`, `.margin_required` only (`git show` + grep) | — |

### 2.9 Block 9: CD-524 to CD-548

Placement test applied (the draft's own rule, ISB-P7, the approved A08 practice): a matter stays in section 4 where only the code contradicts the source, and moves to section 3 where another legacy source states a different intent — including a later design statement in the code itself that names or replaces the earlier text (for example C.1's "It no longer fires hard_kill … inline"). Where a row moves, its sources are laid out side by side in section 4 of this check, none chosen.

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| CD-524 | CONFIRMED | RENG L14 to L19, L34 to L36, L41, L57 to L63 (imports: `core.effect_telemetry`, `core.time_authority`; neither `core.logger` nor `core.exceptions`), L114, L145 to L190 (seventeen parameters), L265 | — |
| CD-525 | CONFIRMED | RENG L125 to L126, L145 to L190 | Note: RE8 (L27 to L28) accepts `kill_switch=None` by design; the draft's INTERPRETATION (the statement holds for the caps) covers it. |
| CD-526 | CONFIRMED | RENG L7, L10 to L11, L116 to L117, L255 | — |
| CD-527 | CONFIRMED | RENG L93, L229, L250 to L251, L270, L285, L302, L543, L684; PROC L720 ("live_test override aware"); SYSCFG L276 to L277 (":89", ":102", ":96" against L142, L155, L149); `main.py` L2914 to L2917 (NI-12, 23-Aug-2026) | — |
| CD-528 | CONFIRMED | RUL L397, L719 to L720; RENG L765 to L794; M17 L82 to L85 | Note: M17's note of the same date (L82 to L85) describes the two checks as partitioning "one condition by direction", which agrees with the code order; it is a description, not a contrary intent. |
| CD-529 | CORRECTED | LOCKED P4 L270 to L277, P5 L278 to L284; RENG L620 to L660; `git grep` as in section 3 (ISB-P4) | Search statement incomplete: the draft's search left out `ops_dashboard/`, where A15's capacity monitor marks the `max_daily_trades` row "WARNING" at 80 % of the limit (`ops_dashboard/backend/services/capacity.py` L30, L40 to L41, L135 to L136; its test `ops_dashboard/tests/test_capacity.py` L19 to L22: 8 of 10 is "WARNING"). That is a dashboard status, not P4's "Telegram warning"; no Telegram warning at 80 % was found by this check either. Corrected text to add: «A15's dashboard shows a WARNING status at 80 % of the daily trade cap (capacity.py L30, L135 to L136); no Telegram warning at 80 % was found; the dashboard is A15's and was not examined further.» Notes: P5 applies "Same enforcement as P4" to `max_open_positions` too (L280); P4's "Blocking alert" at 100 % was not examined. |
| CD-530 | MOVED (CD→IC) | FMGR L12 to L13, L25 to L30, L42 to L45, L2399 to L2408; M15 L24 to L25, L121 to L132; SPEC L49; `core/exceptions.py` L108 | Another legacy source states a different intent in the same docstring: FM18 gives the public mutators' order as "validate -> ledger -> apply -> invariant" (L43 to L44) and FM10/BL-5 writes the ledger row "BEFORE the in-memory mutation" (L25 to L30), against FM2's "Checked inside EVERY mutation before commit" and SPEC's "rolled back"; C.1 (L2401 to L2408) states the deferred kill. Moves to section 3 as proposed **IC-539** (with CD-544's first two parts). |
| CD-531 | CONFIRMED | FMGR L521 to L566, L536 to L538, L554 to L555 | — |
| CD-532 | MOVED (CD→IC) | FMGR L560 to L561, L689 to L694 | Same matter as IC-529, where the later sources (the P0 stop-limit decision, PM L171 to L172; the audits) already sit; a matter is not in both sections. Merge into IC-529 (its "Code" column already states the code fact). |
| CD-533 | CONFIRMED | FMGR L183 to L188, L543 to L553, L565 to L590 (the insufficient-capital return carries `margin=total_margin`, `bucket=bucket`) | — |
| CD-534 | CONFIRMED | FMGR L229 to L241 (plain `@dataclass`), L743 to L756, L856 to L869 (both rebuilt records omit `strategy`), L1551 to L1553 | — |
| CD-535 | CONFIRMED | `orders/order_placer.py` L1224 to L1272; FMGR L254 to L268 | — |
| CD-536 | CORRECTED | FMGR L1562 to L1589; RENG L587 to L602 | Source incomplete: RENG L594 to L597 (FIX-185) carries the same claim — "partition all in-flight/open positions with no overlap and no gap" (IS-573). Corrected Source cell: «FMGR L1563 to L1574, L1579 to L1587; RENG L591 to L597 (IS-597, IS-573; FIX-185, H-7)». |
| CD-537 | MOVED (CD→IC) | LOCKED EOD11 L1542 to L1555; `core/schema.sql` L168 to L171; FMGR L1993 to L1996, L2215 to L2217; `orders/order_manager.py` L201 to L203 | Another legacy source states a different design: EOD11 records the trades table as having no `reservation_id` and lists "Add reservation_id column to trades table (rejected: violates FM6)" (L1551), while EF-5 (schema v11, L168 to L170: "capital reservation that funds this trade … Populated at create_trade() time") adds it and the fund manager prefers it. Moves to section 3 as proposed **IC-540**. |
| CD-538 | MOVED (CD→IC) | FMGR L23, L1418, L1424 to L1431 | Same matter as IC-501: FIX 1's body comment ("`broker_balance` is CASH … the account is cash + carry", L1424 to L1426) is a later design statement already on IC-501's Y side; the docstring (L1418) and FM9 (L23) belong on IC-501's X side. Merge into IC-501. |
| CD-539 | CONFIRMED | FMGR L1433 to L1436, L726 to L731 (the buffer release writes `RELEASE` with a positive amount), L948 to L968 (COMMIT row without `trade_id`); `core/schema.sql` L525 to L537 | — |
| CD-540 | MOVED (CD→IC) | FMGR L25 to L30, L39 to L50, L1729 to L1744, L1976 to L1981, L2541 to L2546; `core/schema.sql` L509 to L512; q9 batch-5 L129 to L140, L174 to L182; DBREF L258 to L260 | Another legacy source states a different (narrower) design: the replay docstring's "Per BL-1 spec, ONLY RESERVE and COMMIT are replayed for an OPEN/PARTIAL trade" (L1976 to L1977) and FM18's reconstruction "from the persistence triangle" (L39 to L41), against BL-5's "rehydrate replays fm_ledger to rebuild in-memory state". The q9 batch-5 record and DBREF L258 to L260 are accounts of the code (CONTEXT). Moves to section 3 as proposed **IC-541** (resolves ISB-P7 for CD-540). |
| CD-541 | CONFIRMED | FMGR L39 to L50, L1740 to L1744, L1852 to L1870 | Note: the inline comment (L1852 to L1858) agrees with the code and says the margin legs (reserved/used) are untouched; the docstring's "does NOT touch buckets" reads as imprecise rather than as a second intent; nothing chosen. |
| CD-542 | CONFIRMED | FMGR L1976 to L1981, L2096 to L2140 (the `else` branch takes every other entry type, TOP_UP included) | — |
| CD-543 | CONFIRMED | DRH L15 to L40, L66 to L70; CFGLOADER L1870 to L1872; `main.py` L3849 to L3852; the event's publishers (`fund_manager`, `fund_manager_bucket_overflow`, `fund_manager_self_check`, and `order_reconciler` at two sites) | — |
| CD-544 | MOVED (in part, CD→IC) | FMGR L51 to L59, L2399 to L2408, L2466 to L2471; `core/exceptions.py` L101 to L135 | FM19's "calls kill_switch.hard_kill BEFORE … re-raising" is replaced by name in C.1's later docstring ("this method ONLY raises … It no longer fires hard_kill or on_critical inline", L2401 to L2408), and the exception's "Caller must roll back the transaction" (L108) is the CD-530 matter: both parts move into proposed **IC-539**. The context-field part (INV4's twelve fields; `CapitalStateInconsistent`'s `anomalies`, `replayed_trades`, `replayed_pnl_rows`) stays in section 4, CONFIRMED. |
| CD-545 | CONFIRMED | GOV L1 to L10, L49 to L56, L64 to L70 (`except Exception`), L91 to L123 (no intent or product condition); CFGLOADER L1839; SYSCFG L732 | — |
| CD-546 | CONFIRMED | PALLOC L10 to L18, L64 to L86, L144 (`status IN ('CLOSED', 'CLOSED_MANUAL')`); `CapitalAllocationConfig` occurs only at PALLOC L17 (`git grep`); `main.py` has no construction | — |
| CD-547 | CONFIRMED | SHENG L6 to L19; `set_shadow_engine` occurs only in SHENG L14; `ShadowEngine(` only in a test; no report reads `shadow_trades` (`git grep`) | — |
| CD-548 | CONFIRMED | SYSCFG L203, L229, L230, L325; SPEC L73; `main.py` L2718 to L2736, L2839 to L2863; `orders/order_placer.py` L585 | — |

### 2.10 Block 10: RS-501 to RS-514

All are legacy attributions (HISTORICAL), checked only for location and fidelity; none was compared with the project's records of Rama's statements (half (a)'s and the assembly's, ISB-P5).

| Row | Verdict | Checked at `970aabf` | Correction or note |
|---|---|---|---|
| RS-501 | CONFIRMED | SPEC L11; CFGGUIDE L3 | — |
| RS-502 | CONFIRMED | README L96 to L101 | — |
| RS-503 | CONFIRMED | FER L101; `current_sizing_chain_06aug2026.md` L199 to L203 | — |
| RS-504 | CONFIRMED | `current_sizing_chain_06aug2026.md` L128 to L131, L217 to L230, L245 to L246; `sizing_thread_conclusions_06aug2026.md` L116 to L119 | — |
| RS-505 | CONFIRMED | `delivery_config_surface_06aug2026.md` L10, L79, L95, L103, L123, L126 to L131 (L127: "Qty = capital allocated per trade ÷ stop-loss distance per share") | — |
| RS-506 | CONFIRMED | `config_surface_review_06aug2026.md` L7, L24, L30, L72 | — |
| RS-507 | CONFIRMED | MP01 L371 to L392; M17 L67 to L93; RUL L23 to L27, L394, L395 ("needs one sentence from Rama") | — |
| RS-508 | CONFIRMED | SYSCFG L290 to L299 | — |
| RS-509 | CONFIRMED | RENG L171 to L173; SYSCFG L318 to L321; CFGLOADER L808 to L812 | — |
| RS-510 | CONFIRMED | RENG L637 to L642 | — |
| RS-511 | CONFIRMED | DEC01 L3, L24; `docs/decisions/RUNBOOK_e4_w10_deploy.md` L1, L12 to L13 | — |
| RS-512 | CONFIRMED | DEC02 L3; DEC06 L3; DEC10 L3; `docs/decisions/00_INDEX.md` L3 | — |
| RS-513 | CONFIRMED | DEC11 L7, L21, L35 to L36 | — |
| RS-514 | CONFIRMED | PSZ L216 to L221 | — |

Section 5's search, re-run (`git grep -n -I Rama`, four exclusions) over the nine A09 files, SYSCFG, CFGLOADER, `config/expected_managers.yaml`, README, CFGGUIDE, SPEC and FER, found every row above and the non-row lines the draft lists, plus two attributions bearing on A09 items that are neither rowed nor listed: SYSCFG L565 (the portfolio allocator's enforce mode "gated on ≥5 shadow sessions + regret review + Rama + an off-market cutover"; A18's key, bearing on A09-U-04) and, inside IS-619's own passage, MP01 L1660 ("Rama's target architecture: one command centre, TWO independent execution pipelines"). Proposed RS-515 and RS-516 (section 4). `capital/kill_switch.py` L318 ("Rama's 2026-06-20 decision") is A13's file and is rightly not a row.

## 3. The writer's points and candidate questions

| Point | Verdict | Resolution by evidence (nothing chosen between intent sources) |
|---|---|---|
| ISB-P1 (dating) | CORRECTED | The method holds (shallow clone, one commit; dates are the sources' own or an approved record's). One approved dating was missed: the A06 AUDIT (L4720) dates PROC L2236 to L2238 ("This path is DORMANT today: nothing calls EntryGate.add()") to 2026-09-10 (`3fc1d2e`), after the last recorded deployment. The draft cites those lines in CD-511 as a code fact and gives them no row; section 6.4's "one A09 source is dated after 02-Sep-2026" should read two (PROC L2236 to L2238 and L2539 to L2542). Proposed IS-650. A09-U-11 stays unsettled. |
| ISB-P2 (the invariant's form) | CONFIRMED | IC-509 and IC-528 lay the anchored and the total forms side by side; the q9 batch-3 record (IS-640) is a reviewer's account. By evidence IC-532 is an identifier collision (two decisions called INV7), not a third intended behaviour: re-labelled a records observation (section 2.7). A related conflict the draft lacks: P7a's and SPEC's fixed `× 0.20` margin against the per-intent leverage map (proposed IC-537). |
| ISB-P3 (the symbol-direction rule) | CONFIRMED | IC-520 holds; A06 ET-05 states "the intended rule is OPEN FOR RAMA" (A06 AUDIT, ET-05 block, from L5138) and A06 RS-12 (A06 intent-sources file L452) is the project-record row; both unchanged, nothing re-asked. |
| ISB-P4 (own search: CD-529, CD-504) | CORRECTED | CD-504: the `offset_pct < 0` raise is a STUDY FACT (P01-S030); only the comparison with the docstring's "Raises" is the half's reading (section 2.8). CD-529: a wider search (adding `ops_dashboard/`) finds A15's capacity monitor marking the `max_daily_trades` row "WARNING" at 80 % (`ops_dashboard/backend/services/capacity.py` L30, L40 to L41, L135 to L136; test L19 to L22) — a dashboard status, not P4's Telegram warning; no Telegram warning at 80 % found (`git grep` for `80 ?%`, `0.8`, `0.80` and approach-of-cap wording over all non-test `.py` files). |
| ISB-P5 (attributions) | CONFIRMED | Not checked against the project records (half (a)'s and the assembly's). Two omitted attributions found (RS-515, RS-516, section 4). |
| ISB-P6 (other topics' files) | CORRECTED | The list is accurate and no receiving-side behaviour is examined in any row. One manifest-ID error at an other-topic citation: CD-510's "REL A06 EV-07" is not a manifest item (section 2.8). This check adds two other-topic citations, both as texts only: A15's dashboard capacity service (CD-529) and A06's AUDIT dating (ISB-P1). |
| ISB-P7 (IC or CD) | CORRECTED | Resolved under the draft's own rule: IC-525, IC-526 and IC-536 stay in section 3 (each side holds a statement of intent: FER L101 against M15 FM4; M15 FM5 against FM17; SSOT_AUDIT L7 against SPEC principle 1). IC-517 moves to section 4 (neither side states intent). CD-540 moves to section 3 (BL-1's "ONLY RESERVE and COMMIT" against BL-5's "replays fm_ledger"; proposed IC-541). Further moves found by the same test: CD-530 and two parts of CD-544 (FM18's order and C.1's deferral against FM2's "before commit" and "rolled back"; proposed IC-539), CD-537 (EF-5 against EOD11's rejected alternative; proposed IC-540), CD-532 (merge into IC-529), CD-538 (merge into IC-501), and CD-517's stop-equals-entry clause (MED #8 against M16 PS8; proposed IC-538). IC-532 is re-labelled a records observation. |
| ISB-P8 (rows added at the end) | CONFIRMED | IS-637 to IS-641 re-read (section 2.6); their cross-references in IC-509, IC-517, IC-524, IC-525, IC-528, IC-536, CD-518 and CD-540 are present. |
| ISB-P9 (search limits) | CORRECTED | Accurate as a list, but the targeted sampling below (section 4) found sources the draft does not row in areas outside its reads: the Phase G and Phase I instruction files beyond MED #12 (`docs/web_claude/02_phase_instructions/`), the pre-Phase-C audit bundle, the schema's `× 0.20` margin comments and the integrity audit's IA-P3-06, MP01 L1660's coupling records, the 2026-09-10 processor comment, and the dashboard capacity service. Section 6.3 should name the phase-instruction folder (read only at MED #12) among the areas not read. |
| ISB-P10 (records unchanged) | CONFIRMED | No row changes an inherited record's ID, owner, classification, treatment or status; A06-09 stays OPEN; A07 IC-011 not closed; A03 H-49's ownership not decided; A01-12 and A08-29 not re-asked. The rows proposed in section 4 change none either. |
| ISB-R1 | CONFIRMED | Neutral and history-shaped. With IC-532 re-labelled, its basis is IC-509 and IC-528; proposed IC-537 (the `× 0.20` margin inside P7a's `margin_used`) bears on the same identity and may be cited with it. |

| Point | Verdict | Resolution by evidence (nothing chosen between intent sources) |
|---|---|---|
| ISB-R2 | CONFIRMED | Neutral. For the lead (nothing chosen): IC-513's X sources are dated status descriptions (19-Jun to 12-Jul-2026); PATHS L292 marks delivery "parked → Slice 2.5" and q6 (proposed IS-653) defers to "Slice 2.5 (delivery activation)", i.e. they record a stage with a plan, and MP01 L1660 records a first delivery fill in its 05-Aug sub-entry (a runtime claim). Whether this remains a question of intent at the baseline is the lead's call. |
| ISB-R3 | CONFIRMED | Neutral; see the configurability note at IC-527. |
| ISB-R4 | CONFIRMED | Neutral; A02-03 correctly left out. Note: IC-535's two X sources differ on the deleted absolute key (1250.0 against 10000), which R4 does not need, as it asks only the percentage. The proposed IC-537 to IC-542 could support history questions of the same shape; none is drafted here. |

## 4. Omissions: proposed added rows

Found by targeted sampling of the areas the draft lists as not read in full (section 6.3) and of areas outside its reads, with A09 terms and intent and attribution patterns (`must|should|intended|by design|ruling|decid|Rama`); every `git grep` with the four exclusions; nothing run. Numbering continues past A07's IS-642 as instructed (IS-650 onward), IC-537 onward and CD-549 onward; RS-515 onward continues the half's RS numbers (the assembly may renumber). Rows moved from the other section (section 2) are laid out here too. Every row is HISTORICAL.

### 4.1 Proposed IS rows

| ID | Source (path and lines) | Date | Kind | What it says | Weight | Bears on |
|---|---|---|---|---|---|---|
| IS-650 | PROC L2236 to L2240 [A06's file] | 2026-09-10 (as dated by the approved A06 AUDIT, L4720, `3fc1d2e`) (after 02-Sep-2026) | DECLARATION | the gate path "is DORMANT today: nothing calls EntryGate.add()"; only rehydrated `gate_state` rows can reach it; "M-S1 never runs here". "Today" is a runtime claim, UNKNOWN / NOT ESTABLISHED (cited by the draft only inside CD-511) | CONTEXT | A09-AP-13, A09-AP-11, A09-U-06, A09-U-34; INH A07 EG-24 |
| IS-651 | `docs/audit/ADDENDUM_capital_drift_05-Aug-2026.md` L1, L334 to L359 | 05-Aug-2026 | RECORD | the G3 alert compares the system's total with `margins.net`, called the broker's "FREE CASH"; "The mechanism is RAMA'S, in his words" (RS-517): the broker deducts the CNC purchase from free cash and the system does not, and in MIS the two "reconverge" by 15:30; the record's own refinement: the blocked figure is the raw scrip value, without costs. Its alert figures are runtime claims, UNKNOWN / NOT ESTABLISHED | CONTEXT | A09-AP-62, A09-AP-64, A09-U-22, A09-Q-13; INH A04 RD-06; IC-501 (side Y) |
| IS-652 | `docs/web_claude/02_phase_instructions/phase_g_medium_fixes.txt` L1 to L12, L54 to L56 (MED #6), L63 to L71 (MED #8), L73 to L84 (MED #9); `consolidated_pre_phase_c.txt` L163 to L166, L394 to L399, L407 to L416; `phase_i_final_verdict.txt` L37 to L42, L109, L114 to L122 | no date in the files (Phase G, the pre-Phase-C bundle, Phase I) | INTENT (fix instructions); RECORD | MED #8: "Reject with SizingResult(success=False, reason="SL_DISTANCE_ZERO")", its test "sl == entry -> SizingResult.success=False" (IC-538); MED #9: "Always populate all 9 snapshot fields before any return path"; MED #6: the negative-price guard "ALREADY_FIXED in Phase B"; the audit dump: ATR strategies "silently degrade without alert", the snapshot docstring "promises all 9 fields always"; Phase I: "sl_distance=0 now REJECTS (was warning)", "risk_engine snapshot verified complete (already lock RE11)", and the engine listed with "6 checks" (a count at its date; RE5 holds ten) | STATES (document) for MED #8 and MED #9; CONTEXT for the dump and the verdict | A09-AP-21, A09-AP-27, A09-AP-08, A09-AP-19, A09-AP-32 |
| IS-653 | `docs/audit/q6_two_pipeline_design_14jul2026.md` L1 to L33 | 14-Jul-2026 | DECISION (a legacy record); RECORD | "Decision (Rama + Web Claude + ChatGPT)" (RS-518); "The intended model (ratified, V3 03.05)": concentration and sector exposure "SHARED across pipelines"; capital bucket, max open positions, max daily orders and long/short balance "PER-PIPELINE"; the A5 asymmetry is "The one DEFERRED gap", fail-safe, to be folded "into Slice 2.5 (delivery activation)"; "do not reopen the capital path for a pipeline that does not run" | STATES (legacy record of a ratified model); CONTEXT for its status lines | A09-AP-33, A09-AP-34, A09-AP-56, A09-AP-29, A09-Q-07; IC-519 (a third source), IC-542 |
| IS-654 | `core/schema.sql` L134 to L137, L413 to L417 [A03]; IA L966 to L972, L1112 to L1121 (IA-P3-06 (b), (c)) | schema no date; IA session 31-Jul to 01-Aug-2026 | DECLARATION (column comments); RECORD | `trades.margin_reserved` "qty * entry * 0.20"; `capital_snapshot.margin_used` "sum of (qty * entry * 0.20) over open positions"; the integrity audit: the comment "hardcodes an old 5× assumption in prose"; margin "is computed at three sites from one function" | EVIDENCE (comments); CONTEXT (audit) | A09-AP-44, A09-AP-51, A09-AP-73, A09-AP-92; IC-537 |
| IS-655 | MP01 L1660 (item 7: the coupling records H1, H3, H5, H7) | the 04-Aug-2026 two-pipeline measurement and its 05-Aug sub-entries | RECORD | H1: the daily-loss limit is global (3 % of total), so a delivery loss soft-kills the whole day, "10% OF THE DELIVERY BUCKET" at any capital; H3: the bucket split "derived once at 09:15"; H5: shared per-symbol state, a held CNC symbol blocks intraday entries as `DUPLICATE_SYMBOL`; H7: delivery "sized by intraday risk appetite at 1× leverage" (the state before the 22-Aug per-book split); "Rama's target architecture" (RS-515). Runtime statements in it: UNKNOWN / NOT ESTABLISHED | CONTEXT | A09-AP-35, A09-AP-50, A09-AP-56, A09-AP-34, A09-AP-29, A09-AP-33 |
| IS-656 | `docs/audit/audit_05jul2026.md` L1 to L2, L337, L554, L563, L568, L572, L596 (its header lines L3 onward carry a machine path and an address and are not cited) | 05-Jul-2026 | RECORD | the breach sequence "correctly ordered", the soft kill landing before the capital lock releases; "[MED]" the breach callback "executes the entire flatten while holding" the fund manager's lock; recommendation: "Move the breach callback out of the capital lock"; a RESERVE left by a crash before the trade row "not replayed by BL-1 (only OPEN/PARTIAL chains)" | CONTEXT | A09-AP-50, A09-AP-57, A09-U-19, A09-AP-52, A09-AP-72 |
| IS-657 | SYSCFG L564 to L566 [A18's key] | no date (the comment's "SHADOW 12-Jul") | DECLARATION (configuration) | `allocator_mode: "shadow"`, a "non-blocking regret observer" that "NEVER reserves/places"; enforce "gated on ≥5 shadow sessions + regret review + Rama + an off-market cutover" (RS-516); `enforce_scope: "v3_only"`, under which enforce "governs nothing even if flipped" | STATES (configuration) | A09-U-04 |
| IS-658 | `docs/audit/ledger_3a_9_5_step1_03aug2026.md` L1 to L6, L350 to L356, L436 to L450; MP01 L1662 (item 9, sub-item 4) | 03-Aug-2026 | RECORD | the measurement before the D3 ruling (IS-617): the alert's "paused for the rest of today" is "CONTRADICTED BY ITS OWN CODE" (MP01), the alert "faithfully reproducing" the module's headline, which disagrees with its own implementation note; the lifetime is "CONDITIONALLY wrong — the condition is the cutoff". "fired live ×2 on 03-Aug" is a runtime claim, UNKNOWN / NOT ESTABLISHED | CONTEXT | A09-AP-84, A09-Q-09, A09-U-28; IC-503 |
| IS-659 | `ops_dashboard/backend/services/capacity.py` L30 to L42, L135 to L136; `ops_dashboard/tests/test_capacity.py` L19 to L22 [A15] | no date | DECLARATION; TEST | the capacity monitor's status rule "used ≥ 80% of limit → WARNING", applied to the `max_daily_trades` row; the test: 8 of 10 is "WARNING" (a dashboard status, not a Telegram warning) | EVIDENCE | A09-AP-33, A09-AP-38; CD-529 |

### 4.2 Proposed IC rows (new matters, and rows moved from the draft's section 4)

| ID | Behaviour or key | Source X says | Source Y says | Dates | Later; code | Bears on |
|---|---|---|---|---|---|---|
| IC-537 (new) | The margin a position holds | a fixed 0.20 of the entry value: LOCKED P7a `margin_used` "(sum of qty × entry × 0.20 across open positions)" (L297); SPEC W.5 and R.5.3 recompute it with "× 0.20" (L768, L825); the schema comments (`core/schema.sql` L136, L416 [A03]) (IS-602, IS-601, IS-654) | leverage by intent: M15 FM4 "Leverage by intent (lock; from system_config)", INTRADAY 5.0, COVER_ORDER 6.0, DELIVERY 1.0 (L38 to L46); FMGR FM4 "required_margin = qty * price / leverage" (L16); SYSCFG `leverage_map`, DELIVERY "PINNED to exactly 1.0" (L207 to L211) (IS-587, IS-586) | X: 2026-04-14 (LOCKED, SPEC), schema no date; Y: 2026-04-17 (M15), FMGR and SYSCFG no date | Neither names the other; the integrity audit (31-Jul/01-Aug-2026) calls the schema comment "an old 5× assumption" (IS-654). Code: margin = qty × price ÷ the map's leverage for the intent (FMGR L254 to L268; P04-S013); 0.20 equals only the INTRADAY case | A09-AP-44, A09-AP-51, A09-AP-73, A09-Q-06 |
| IC-538 (new; from CD-517 in part) | A stop equal to the entry | `ValueError`: M16 PS8 lists "sl_price == entry_price (zero SL distance, infinite size)" (L86); the `_calculate` docstring's "Raises" (PSZ L303 to L305) (IS-544, IS-548) | a failed sizing result: MED #8 "Reject with SizingResult(success=False, reason="SL_DISTANCE_ZERO")" (phase G L63 to L71); Phase I "sl_distance=0 now REJECTS (was warning)" (L117); the code comment "MED #8 enhanced" (PSZ L428); the test `test_sl_equals_entry_returns_failure` (L629 to L634) (IS-652, IS-565) | X: 2026-04-17 (M16), the docstring no date; Y: Phase G and Phase I (no date) | Neither names the other. Code: a failed result with constraint `INVALID_SL_DISTANCE` (not the instructed reason name) (PSZ L429 to L454; P02-S025) | A09-AP-21, A09-AP-27 |
| IC-539 (moved: CD-530 and CD-544 in part) | When the invariant is checked, and what a violation does | before commit and rolled back: FMGR FM2 "Checked inside EVERY mutation before commit" (L12 to L13); M15 FM2 (L25) and FM11 "After every mutation, before commit" (L131); SPEC principle 3 "the transaction is rolled back" (L49); M15 FM10 "mutation rolled back" (L127); FM19 (BL-9) hard kill "BEFORE" the callback and re-raise (L51 to L54); `core/exceptions.py` "Caller must roll back the transaction and halt trading" (L108) | write-ahead, then check: FM10/BL-5 the row "written BEFORE the in-memory mutation" (L25 to L30); FM18 "validate -> ledger -> apply -> invariant" (L43 to L44); C.1 (2026-04-25): `_check_invariant` "ONLY raises", "no longer fires hard_kill or on_critical inline" (L2401 to L2408) | X: SPEC 2026-04-14, M15 2026-04-17, BL-9 no date; Y: BL-5, BL-1 no date, C.1 2026-04-25 | C.1 names FM19's inline kill as replaced. Code: the check runs after the ledger commit and the in-memory change; nothing is rolled back; the kill and callback run after the lock is released (P04-S026; P05-S064 (a), (d)) | A09-AP-44, A09-AP-47, A09-AP-51, A09-AP-73, A09-AP-74 |
| IC-540 (moved: CD-537) | Whether the trades table carries the reservation ID | no: LOCKED EOD11 "The trades table has no reservation_id column (FM6 …)" (L1545 to L1546), and "Add reservation_id column to trades table (rejected: violates FM6)" (L1551) | yes: EF-5 `trades.reservation_id`, "capital reservation that funds this trade" (`core/schema.sql` L168 to L171, v11 [A03]); FMGR "EF-5: prefer the reservation_id column on trades" (L1993 to L1996, L2215 to L2217); `orders/order_manager.py` L201 to L203 [A10] | X: 2026-04-14; Y: schema v11 (no date) | Neither names the other. Code: the column exists and the fund manager tries it first (P04-S125) | A09-AP-51, A09-Q-02; INH A03 P-28 |
| IC-541 (moved: CD-540) | What rehydration replays from the ledger | the ledger: FM10/BL-5 "rehydrate replays fm_ledger to rebuild in-memory state" (FMGR L27 to L29; L2544 to L2546; `core/schema.sql` L511 to L512 [A03]); SSOT_AUDIT "replay all entries to reconstruct" (L7) (IS-606, IS-631) | the open trades' chains only: "Per BL-1 spec, ONLY RESERVE and COMMIT are replayed for an OPEN/PARTIAL trade" (FMGR L1976 to L1977); FM18's reconstruction "from the persistence triangle" (L39 to L41); accounts of the code: q9 batch-5 "This is correct, and it is the safer direction" (L135) and DBREF L258 to L260 (IS-610, IS-639, IS-606) | X: BL-5 (schema v10, no date), SSOT_AUDIT 05-Jun-2026; Y: BL-1 (no date), batch-5 18-Jul-2026, DBREF 04-Aug-2026 | Neither names the other. Code: only the RESERVE and COMMIT rows of trades OPEN or PARTIAL at the restart, plus the day's RELEASE_USED `pnl_delta`, on a new broker seed; INIT, SYNC, RESET_PNL, TOP_UP and RELEASE rows never applied (P05-S027) | A09-AP-72, A09-AP-71, A09-U-15, A09-U-24 |
| IC-542 (new) | Whether concentration and sector exposure are shared across the two books | shared: q6 "The intended model (ratified, V3 03.05)": concentration and sector exposure "SHARED across pipelines" (L10, L13) (IS-653) | per book: PSZ fix item 1, "The two books do not share a number" (L361 to L364), `eff_conc_pct` per book (L374 to L384); RENG RE18 "DAILY_LOSS and SECTOR_EXPOSURE are PER BOOK" (L41 to L48); SYSCFG the delivery twins (L254, L314) (IS-551, IS-566) | X: 14-Jul-2026; Y: 22-Aug-2026 | Y is later; neither names q6 (the 06-Aug note had asked "Should concentration get a delivery twin?", `current_sizing_chain_06aug2026.md` L247). Code: Y — per-book concentration and sector limits, the committed delivery values equal to the global ones | A09-AP-33, A09-AP-35, A09-AP-37, A09-AP-26 |

Additions to existing rows (no new number): **IC-519** — add q6 as a third source: max open positions intended "PER-PIPELINE", and the A5 asymmetry "The one DEFERRED gap", to be fixed "into Slice 2.5" (L11, L23 to L30; IS-653; 14-Jul-2026). **IC-501** — add to side Y the 05-Aug addendum (IS-651; `margins.net` as the broker's "FREE CASH"; the attributed mechanism, RS-517), and to side X the sync docstring (FMGR L1418) and FM9 (L23) moved from CD-538. **IC-529** — absorbs CD-532 (same matter).

### 4.3 Proposed CD row (moved from the draft's section 3)

| ID | Source (IS; date) | What it states | What the code does at `970aabf` | Bears on |
|---|---|---|---|---|
| CD-549 (moved: IC-517) | `docs/design/sizing/current_sizing_chain_06aug2026.md` L249 to L251 (IS-562; 06-Aug-2026) | the floor "can raise a delivery position above what risk, capital and concentration jointly allowed" | the floor (PSZ L605) runs only after the exit for `raw_qty <= 0` (L524), so with a multiplier of 1.0 or less it cannot exceed `raw_qty`; a multiplier above 1.0 lifts the size above the rung, up to 2× (P02-S189). The q9 tests (L607, L645) and the tier measurement note (L16 to L17: every lift "modifier-induced, never cap-induced") describe the same code; the ladder (IS-637) is a proposal that takes no ruling. INTERPRETATION (the draft's, kept): the note's own example ("one share and none") matches a lift above the tier-weighted size | A09-AP-24, A09-AP-26 |

### 4.4 Proposed RS rows

| ID | Source and lines | Date | What is attributed | Kind | Bears on |
|---|---|---|---|---|---|
| RS-515 | MP01 L1660 (IS-619, IS-655) | the 04-Aug-2026 measurement | "Rama's target architecture": "one command centre, TWO independent execution pipelines"; intended-shared services (placement, SL/TGT execution, broker connectivity, database, logging and alerting, the kill switch's existence, scheduling); unintended: one pipeline changing "the other's behaviour or resources beyond the configured capital split" | a design target | A09-AP-33, A09-AP-35, A09-AP-56; IC-542 |
| RS-516 | SYSCFG L565 [A18's key] (IS-657) | no date ("SHADOW 12-Jul") | the allocator's enforce mode "gated on ≥5 shadow sessions + regret review + Rama + an off-market cutover" | an approval condition | A09-U-04 |
| RS-517 | `docs/audit/ADDENDUM_capital_drift_05-Aug-2026.md` L334 to L343 (IS-651) | 05-Aug-2026 | "The mechanism is RAMA'S, in his words": "the broker deducts the CNC purchase value from free cash; the system does not"; the record adds its own refinement (raw scrip value, no costs) | an account of broker behaviour | A09-AP-62, A09-U-22, A09-Q-13; IC-501 |
| RS-518 | `docs/audit/q6_two_pipeline_design_14jul2026.md` L3 (IS-653) | 14-Jul-2026 | "Decision (Rama + Web Claude + ChatGPT)": the two-pipeline model "already ratified by the V3 03.05 design"; "do not reopen the capital path for a pipeline that does not run" | a decision (a deferral) | A09-AP-33, A09-AP-34; IC-519, IC-542 |

### 4.5 Areas sampled with no new row

The pre-live audit report (its A09 matches give lifecycle fix directions, BL-7 and BL-10, cited elsewhere); the handoff notes (no A09 intent or attribution matched); `UNPUSHED_LEDGER.md` (L3046 to L3066: a per-book account consistent with the code); the q9 batch-2 record, coverage matrix and money-path map (coverage records describing the code); `docs/crash_test_info_04jun2026.md` (no A09 intent statement matched); the system map's and PATHS's "Rama" lines (operational, or repeats of RS-509 and IS-639); `docs/audit/fix2_preflight_capital_checks_10aug2026.md` (an attribution on a pre-flight cash minimum, A20's, not A09's); `docs/audit/sizing_interaction_impact_report_13jul2026.md` (the concentration decision "is Rama's (GATE 2)", already DEC02's subject, IS-582, RS-512).

## 5. Section 6 of the draft

- **6.1 (no legacy source of intent).** Verified against the sampling above. It stands, with three refinements, none of which supplies a statement of intent: (a) FL, the breach callback inside the capital lock — the 05-Jul audit (proposed IS-656) praises the ordering and recommends moving the callback out of the lock, an audit's recommendation (CONTEXT), so "not established" stands but the bullet should name it; (b) PD, the re-anchor's missing deviation bound and re-check — the integrity audit's account of the gap (IA L835 to L838, inside IS-535's range) should be named beside IS-534; (c) RE, the reservation term in the delivery branches — q6 (proposed IS-653) states the per-pipeline scope of the count caps, not the reservation term, so "not established" stands. The PS, LR, GA and XC bullets were checked against the same searches and stand.
- **6.2 (runtime claims).** Stands; the added rows carry their own runtime claims as UNKNOWN / NOT ESTABLISHED (IS-650, IS-651, IS-655, IS-658).
- **6.3 (search limits).** Add the phase-instruction folder (read only at MED #12) and `ops_dashboard/` beyond the rows named (ISB-P9).
- **6.4 (dates).** Corrected: two A09-bearing sources are dated after 02-Sep-2026 by approved records — PROC L2539 to L2542 (A08) and PROC L2236 to L2238 (A06 AUDIT L4720), both 2026-09-10 (ISB-P1, proposed IS-650).

## 6. Totals

| Rows | Checked | CONFIRMED | CORRECTED | NOT SUPPORTED | RE-LABELLED | MOVED (IC↔CD) |
|---|---|---|---|---|---|---|
| IS-501 to IS-641 | 141 | 122 | 12 | 0 | 7 | 0 |
| IC-501 to IC-536 | 36 | 33 | 1 | 0 | 1 | 1 |
| CD-501 to CD-548 | 48 | 37 | 4 | 0 | 0 | 7 |
| RS-501 to RS-514 | 14 | 14 | 0 | 0 | 0 | 0 |
| ISB-P1 to ISB-P10 | 10 | 5 | 5 | 0 | 0 | 0 |
| ISB-R1 to ISB-R4 | 4 | 4 | 0 | 0 | 0 | 0 |
| **All** | **253** | **215** | **22** | **0** | **8** | **8** |

- A row with two verdicts is counted once, under its first (IS-596: CORRECTED, also re-labelled). IS-565's untrue clause is counted as CORRECTED. CD-517 and CD-544 moved in part (their remainders stay in section 4, CONFIRMED); CD-532 and CD-538 merge into IC-529 and IC-501.
- **Substantive corrections:** IS-565 (a test expectation misreported), CD-529 (search incomplete), CD-504 (STUDY attribution), CD-510 (a non-manifest ID), CD-536 (a second carrier of the claim), IS-503 (P10's category), IS-619 and IC-501 (the 05-Aug date of "net of blocked margin"), IS-636 and IS-639 (locations), and ISB-P1, P4, P6, P7, P9. **Minor (wording, date or length):** IS-510, IS-530, IS-546, IS-553, IS-580, IS-596, IS-603. **Re-labels:** IS-537 (STATES → EVIDENCE); IS-576, IS-577, IS-578, IS-579, IS-591, IS-595 (EVIDENCE added for their tests); IC-532 (a records observation).
- **Proposed added rows:** IS-650 to IS-659 (10); IC-537 to IC-542 (6: three new matters, IC-537, IC-538 and IC-542, and three from moved CD rows); CD-549 (1, from IC-517); RS-515 to RS-518 (4); additions to IC-519, IC-501 and IC-529.

## 7. Clone check after the check; points for the lead

- After the check (02-Dec-2026, 13:58 IST): in the legacy clone `git rev-parse HEAD` = `970aabf3c78d777d9d34549e021f7c8e756c7bdb` and `git status --short` printed nothing; in the algocore_system clone `git rev-parse HEAD` = `14c9eaf03bbc9e7657a426c69f4536b7d26294cf`, branch `main`, and `git status --short` printed nothing. Neither clone was changed.
- For the lead (nothing decided here): (1) the placement moves of section 2 follow the draft's own rule and are evidence-based suggestions for the assembly; (2) the brief's "open points 2, 4 and 6" are not numbered in the draft — this check took them as the IC/CD placement (ISB-P7), the half's own searches (ISB-P4) and the search limits with section 6.1 (ISB-P9, section 5); (3) no statement attributed to Rama was compared with the project's records of his words (half (a)'s and the assembly's); (4) no inherited record's ID, owner, classification, treatment or status is changed by any verdict or proposed row.
