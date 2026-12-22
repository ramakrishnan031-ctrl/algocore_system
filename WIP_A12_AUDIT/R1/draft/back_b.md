
## 13. STUDY additions found by the AUDIT (for a later STUDY revision; no STUDY file changed)

Facts read at the baseline during the AUDIT that the committed STUDY does not state. Each is recorded in full in the record named; the STUDY's statements stay as committed (D-62 state) until a later revision, if Rama and ChatGPT want one.

| # | Fact (FACT unless marked) | Lines at `970aabf3` | Record | Nearest STUDY statements |
|---|---|---|---|---|
| 1 | The restart recovery's late branch (a start after 15:30 with no log row) returns without setting the day's `_fired_for_date` flag, and the always-started scheduler's next poll then runs the full fire, because the due test has no upper bound | EOD L1824-1877, L1763, L1884-1886, L202-236; MAIN L3866, L4094-4100; MW L194-205 | EQ-21 | EM-S007, EM-S036, EM-S038, EM-S064 |
| 2 | CHECK8's "alert_watcher relays to Telegram" has no path: the watcher reads sentinel files written through `write_critical_sentinel` and sends e-mail; ORC writes no sentinel and the logger has only file and stdout handlers | ORC L4087-4091, L4139-4156; `scripts/alert_watcher.py` L4-8; `core/logger.py` | AR-21 | RC-S037, RC-S062 |
| 3 | A `None` or non-dictionary positions answer becomes an empty list in the adapter (A04 RD-05), and CHECK1 then claims every open non-delivery trade, with no bound on how many trades one cycle may close | ZA L1277; ORC L877-889 | AR-09 | RC-S006, RC-S011, RC-S013, RC-S014 |
| 4 | The trailed stop is stored in `smart_tgt_state.current_sl` (A11's), which G5b does not read; G5b's placement failures give `log.error` only, with no alert and no kill | ORC L3186, L3350-3404; SS L2240-2300 | AR-17 | RC-S047, RC-S052 to RC-S057 |
| 5 | INTERPRETATION from static reading (HO-P02, lead 2's restart route, re-proved on the A12 side): after a restart, A12's non-terminal 'EOD' and 'SL' rows are rebuilt into A11's fill map, so their fills then close the trade through the order placer's exit-fill handler as OWN_EOD or OWN_SL, whereas in the same process they close nothing until CHECK1 | MAIN L3952, L3955; SS L1041-1078; OP L816-834, L415-419, L2299; `orders/order_manager.py` L99-109 | EJ-11 | RC-S071, RC-S074; SN-S113 to SN-S117 |

## 14. Totals

Counted by script from the records (steps A2 and A4).

| Part | ISSUE | UNKNOWN / NOT ESTABLISHED | MATCH | Records | KNOWN DEFECT (provisional) given | considered, not given | not considered | minor | latent | OPEN FOR RAMA |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AM (section 5) | 10 | 2 | 11 | 23 | 1 | 4 | 5 | 3 | 0 | 1 |
| EQ (section 6) | 21 | 1 | 16 | 38 | 2 | 15 | 4 | 3 | 5 | 1 |
| AR (section 7) | 23 | 1 | 16 | 40 | 0 | 18 | 5 | 3 | 5 | 1 |
| EJ (section 8) | 12 | 1 | 11 | 24 | 0 | 6 | 6 | 2 | 0 | 1 |
| **Total** | **66** | **5** | **54** | **125** | **3** | **43** | **20** | **11** | **10** | **4** |

- The KNOWN DEFECT columns cover the ISSUE records (3 + 43 + 20 = 66). "minor" and "latent" count the records whose result carries the word (some carry both, or carry it for a part only). OPEN FOR RAMA: AM-03 and AR-10 (Q-01), EQ-17 and EJ-11 (OIR A11-03, carried).
- Allocated items disposed of: 72 points, 25 UNKNOWN items, 148 inherited A items, 7 leads, 14 handoff points (section 2). Intent sources: 117 IS rows, 13 conflicts (section 3). STUDY additions: 5 (section 13). Records observations: 1 (section 9). Questions for Rama: 4 (section 11).

## 15. Coverage gaps, the independent check and the points for ChatGPT's review

### 15.1 Coverage gaps

- Runtime: nothing that only runtime evidence could decide is decided here (section 1.9); the four runtime records (AM-12, EQ-22, AR-24, EJ-13) hold it.
- Could not be established from static evidence (each part's section n.7): the broker's answer to a protected MARKET exit placed after 15:25 or after 15:30 (AM-04) and to regular orders placed after 15:30 (EQ-21); the broker's answer to unprotected MARKET orders on particular days (EQ-08, AR-16; SN-U03); which broker rule applied to closing-auction stocks in 2026 (AM-10; EM-U01); whether the admission rules allow two open trades or two products in one symbol (EQ-09, AR-01; EM-U04: A07, A09 and A10's); whether the broker's `realised` is before or after charges (EJ-07; SN-S096); the runtime of the jobs and of the restart route (EJ-13).
- Receiving-side behaviour of other topics is not audited (section 1.3); section 10 lists what each owner may examine.

### 15.2 The independent check

Not yet run. Under D-61 M3 and the direction's R3, one independent checker checks this assembled AUDIT and its intent-sources file against the baseline and the committed STUDY, statement by statement, only after Rama's explicit GO, from one short brief and a SHA-256 list of its inputs; it writes findings only and prepares no replacement document. Claude resolves each finding, re-verified at the baseline, in a Revision of this AUDIT, which records the check and its result here.

### 15.3 Points for ChatGPT's review

1. The three KNOWN DEFECTs given (provisional): AM-06, EQ-02 and EQ-21, each with its (a) to (d) test in the record. EQ-21 was found at the AUDIT (section 13, row 1).
2. "Not considered" is used where no mechanism exists to test (a missing guard is not a failing mechanism) or where the sources conflict, so condition (d) cannot be assessed (20 records; section 14).
3. Section 12's register proposal gives the finding, result, category, owner and Rama columns, and leaves the remaining register fields to the register update (D-61, M5), so that the register's line numbers are taken from the AUDIT as committed.
4. The five STUDY additions (section 13) are recorded here and in their records only; no STUDY file is changed in this AUDIT.
5. EM-P04, EM-P07 and EM-U05 are disposed of in both AM and EQ, each for its own side (section 2.1).
6. The four questions of section 11.1 are drafts for step 8; their wording may change in the combined issue sheet.

## 16. Evidence index

### 16.1 The STUDY and its five evidence files (this topic's folder at algocore_system `b3bea6fd`)

| File | Lines | SHA-256 | Statement IDs |
|---|---:|---|---|
| `A12_STUDY_2026-12-21.md` | 413 | `5af84260224ed8336f87b4f4f372767a3fc28c5a737c867b1fc44a1b6d83a37a` | sections 1 to 16 |
| `evidence/A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md` | 153 | `6a237b5de0f1efe873526099ef85451a476c7093c1abef16116ec02325fc13b0` | EM-S001 to EM-S077; EM-U01 to EM-U09; EM-P01 to EM-P26 |
| `evidence/A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md` | 165 | `ab1ea3217a2a0860b93cae5bac17e47a3ff888daaa475666d252eb5c30530c7b` | RC-S001 to RC-S074; RC-U01 to RC-U08; RC-P01 to RC-P25 |
| `evidence/A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md` | 186 | `fc60ec432cb391b269f6daed720c11458da9784fa2c68ce2fe1c8d5046b623c7` | SN-S001 to SN-S118; SN-U01 to SN-U06; SN-P01 to SN-P17 |
| `evidence/A12_SOURCE_FILE_INVENTORY_2026-12-21.md` | 70 | `437021d28c8a71232a0d572bfe492c8ea2dafdf38b138b93f89f7a795dbf906c` | INV-S001 to INV-S025 |
| `evidence/A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md` | 381 | `6bb7180d3c636e3073e309cdf1e4b26fb4f5b61c26b4c3a6fa8946256285308c` | HO-S001 to HO-S074; HO-U01, HO-U02; HO-P01 to HO-P04 |

### 16.2 Made with this AUDIT

- `evidence/A12_AUDIT_INTENT_SOURCES_[DATE].md`: IS-001 to IS-180 (117 rows), IC-01 to IC-13, Rama's recorded intent, family coverage.

### 16.3 Baselines

| Repository | Commit | Read |
|---|---|---|
| trading-system-prod-snapshot, branch `main` | `970aabf3c78d777d9d34549e021f7c8e756c7bdb` | the 13 A12 files, their callers and callees at the interface, configuration, documents and tests (read only) |
| algocore_system, branch `main` | `b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a` | the A12 STUDY and its evidence files, the Decision Register, the Open Issues Register and the Audit Findings Register, Documents 04 and 08, the A01, A09, A10 and A11 AUDITs (read only) |

### 16.4 Working material (not committed; D-17)

The four part drafts, the inherited-items draft and the intent-source notes, checkpointed on the temporary branch `wip/a12-fieldwork` (never merged into `main`), and the read-only counting scripts of steps A1 to A5.
