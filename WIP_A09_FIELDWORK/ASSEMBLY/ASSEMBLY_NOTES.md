# A09 ASSEMBLY NOTES

Working note from the read-only assembly helper to the assembly checker and to Claude, 01-Dec-2026 (IST). Not a
project record: it is kept on the temporary branch `wip/a09-fieldwork` only and is not to be committed (D-17).
Legacy baseline: `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21). Project records were read from algocore_system
`main` @ `a4a2c12`, read only. Inputs:
- the seven parts' DRAFT and CHECK files;
- BRIEF_COMMON and BRIEF_ASSEMBLY;
- sections 2 and 3 of Claude's first checkpoint, with its REV1 addendum.

Every step is in `ASSEMBLY/PROGRESS_LOG.md`. Nothing was written to, run in or imported from the legacy clone, nothing
was written to algocore_system, and no endpoint was contacted. Every backup scan found 0 identifier findings.

## 1. Files written

| File (under `ASSEMBLY/`) | Lines | Bytes | Holds |
|---|---|---|---|
| `A09_STUDY_2026-12-01.md` | 904 | 219,130 | Sections 1 to 17. Points A09-AP-01 to AP-92, UNKNOWNs A09-U-01 to U-34 and questions A09-Q-01 to Q-14 |
| `evidence/A09_PRICE_DERIVATION_AND_PRICE_MATH_2026-12-01.md` | 1,147 | 116,708 | P01-S001 to P01-S166 |
| `evidence/A09_POSITION_SIZER_2026-12-01.md` | 1,421 | 121,628 | P02-S001 to P02-S195 |
| `evidence/A09_RISK_ENGINE_AND_PROCESSOR_CAPS_2026-12-01.md` | 1,523 | 140,888 | P03-S001 to P03-S155 |
| `evidence/A09_FUND_MANAGER_LIFECYCLE_2026-12-01.md` | 1,224 | 129,462 | P04-S001 to P04-S143 |
| `evidence/A09_LEDGER_REHYDRATION_INVARIANT_AND_DRIFT_2026-12-01.md` | 991 | 107,177 | P05-S001 to P05-S095 |
| `evidence/A09_GOVERNOR_ALLOCATOR_AND_SHADOW_ENGINE_2026-12-01.md` | 1,144 | 103,774 | P06-S001 to P06-S132 |
| `evidence/A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md` | 1,345 | 183,990 | P07-S001 to P07-S060 |
| `evidence/A09_SOURCE_FILE_INVENTORY_2026-12-01.md` | 89 | 20,109 | INV-S01 to INV-S13 |
| `evidence/A09_PRIOR_TOPIC_HANDOFFS_2026-12-01.md` | 267 | 34,903 | 165 rows (see below) |

The handoffs file's 165 rows are:
- 76 inherited owner-row items: A01 7, A02 5, A03 21, A04 9, A05 4, A06 11, A07 16, A08 3;
- 22 Open Issues Register entries;
- 63 related records, plus 4 more from P07-S058.

All these rows were built by script from P07's checked matrix, and the counts are asserted in the script.

STUDY self-check, re-run after the last STUDY edit:
- all 946 part statements are cited (ranges counted);
- no cited statement ID or INV ID fails to resolve;
- "MATCH" and "ISSUE" occur 0 times.

## 2. Counts per part

The counts below were checked by script against each evidence file and each check's totals table.

| Part | Written | Kept as written | Corrected at check | Added at check | In the evidence file |
|---|---|---|---|---|---|
| P01 | 157 | 146 | 11 | 9 (S158 to S166) | 166 |
| P02 | 188 | 178 | 10 | 7 (S189 to S195) | 195 |
| P03 | 148 | 135 | 13 | 7 (S149 to S155) | 155 |
| P04 | 136 | 124 | 12 | 7 (S137 to S143) | 143 |
| P05 | 92 | 86 | 6 | 3 (S093 to S095) | 95 |
| P06 | 128 | 126 | 2 | 4 (S129 to S132) | 132 |
| P07 | 57 | 47 | 10 | 3 (S058 to S060) | 60 |
| Total | 906 | 842 | 64 | 40 | 946 |

- **Integrity.** No part has a gap or a duplicate, and nothing was dropped (no check found a statement NOT SUPPORTED).
- **Additions inside corrected statements.** Two corrected statements also carry rows or mentions that their check added, each marked "(added at check)" in place:
  - P05-S029: two reader rows;
  - P07-S032: 11 mentions in the last column of Table 3.1.
- **Other assembly edits (wording or layout only).** Each evidence file's revision history lists them:
  - Notes addressed to the lead or the checker were dropped or made neutral.
  - Cross-references to a check's omissions were rewritten as the statements added for them, by one rule: omission O-0k of a part becomes that part's last written ID + k, "(added at the P0n check)".
  - P01 points table: pointers added in rows 5, 12 and 15, as its check pointed.
  - P04 points table: row 22, a note to the lead, was dropped; its fact stays in P04-S115. Point 18's owner is written as "the script's owner (A12, index Appendix A)".
  - P05: pointers added at points 2 and 10, as its check asked. The label of P05-S041 now names P04-S140.
  - P06: section 8.3 renamed "Method".
  - P07: section 5 headings renamed; the date cells of Table 4.1 adjusted.
  - P02: section 0 built from the draft's header bullets.

## 3. Conflicts between parts, and how the text states them

1. **No conflict between two checked parts.** None was found.
   - The P07 check compared P07 with the six other checked parts and recorded no conflict beyond its own corrections.
   - The assembly also cross-read facts that several parts share, and they agree. Examples: the processor's `perf_weight` lines L1120, L2116 and L2458; the 21 `release` lines in the processor (P04-S112); the call-site maps; the line counts of the files.
2. **The same point raised twice, not a conflict: the routing of PLACEMENT_FAILED.**
   - P02-S183 and P03-S145 both raise it and both leave it open, and the P02 and P03 checks keep it open.
   - The STUDY states it once, in section 14, as an OPEN QUESTION between A06 and A09 (D-44 P1, P5). It is not decided.
3. **P01-S110 against D-44 P2.**
   - The P01 check (its point (c)) CONFIRMED the statement. As a wording point for the lead, not a correction, it suggested a neutral pointer instead of "agrees with A02 T-07's own INTERPRETATION".
   - The evidence file keeps P01-S110 as written: confirmed statements are not reworded at assembly.
   - STUDY section 3.7 uses the neutral pointer: "A02 T-07's own INTERPRETATION, unchanged, says ...".
   - Whether the evidence statement should take the same wording is for Claude.
4. **A count inside the P07 check.** The check says the last column of Table 3.1 "misses 11 mentions in 10 rows", but it names 11 rows. All 11 named mentions exist in the cited part statements, and all 11 were added (P07-S032).
5. **The first checkpoint (Claude's working file) against the code and the checked parts.** Three differences were found. INV-S11 states them, and the inventory follows the code and the parts:
   - Governor calls: the checkpoint's L985, L2088 and L2427 are the starts of the `if` blocks. The `check(` calls are at L986, L2089 and L2428.
   - Reconciler: the checkpoint counts "11 calls". P04-S112 lists 18 call lines over ten methods.
   - Manifest: the module files of the allocator and the shadow engine are also named in `core/evidence_artefact_manifest.txt` (L30 and L33; P06-S061, P06-S080).

## 4. Re-reads at assembly (read-only)

All re-reads were done on the local clone with `git ls-tree`, `git cat-file -s`, `git show` (piped to `wc -l` and `sha256sum`), `git rev-parse`, and `git grep` with the four mandatory exclusions.
- None was needed to settle a conflict between parts, since none was found.
- No code fact beyond the checked parts was added to the STUDY, except the inventory's re-verified file data, which BRIEF_ASSEMBLY asks for.

- **Inventory (INV-S01 to INV-S09, INV-S11).** Re-read:
  - the lines, bytes, mode, blob and SHA-256 of the nine A09 files, `capital/kill_switch.py` and `capital/__init__.py`;
  - the top-level contents of the files;
  - the `main.py` wiring:

    | Object | `main.py` lines |
    |---|---|
    | `FundManager` | L2718-2736 |
    | `PositionSizer` | L2840 |
    | `RiskEngine` | L2896-2925 |
    | `_build_strategy_governor` | L846-862 (construction L856; passed to the processor at L3618) |
    | `CapitalDriftHandler` | L3853 (subscription L3858) |

  - the call sites of INV-S09;
  - the shallow clone: `true`, with 1 commit.
- **Verification only.** Each of these confirmed a checked statement that the STUDY's wording rests on:
  - `ops_dashboard/backend/services/` readers of `position_sizing` (P02-S161 as corrected).
  - `capital/fund_manager.py` L2214-2224 and L2002: `_resolve_reservation_id` and the replay's lookup (P04 and P05 statements).
  - The processor's def lines (INV-S06).
  - The processor's `portfolio_lock` (P04-S112): three `with` statements at L1307, L2138 and L2474, plus docstring or comment mentions at L747, L825, L1073, L1309, L2139 and L2475.
  - `orders/order_placer.py`: the `required_margin` calls at L971, L1224 and L1225 (P04-S112).
  - `capital/invariant.py`: imported at L85 of the fund manager and called at L2430, L2444 and L2455 (P04-S001, P05-S055, P05-S058).
- **Records.** Read:
  - the approved A06 RECONCILED TOPIC RECORD, lines 23 to 27, for the last recorded deployment and the changes after it (STUDY 1.4 and 1.8; INV-S10);
  - D-44 (Decision Register L611-626), including its working method;
  - the Topic Completion Register, entry A09;
  - the index, entry A09;
  - Document 06, section 4.2;
  - the A08 STUDY, inventory and handoffs, as models of form.

## 5. Residual doubts for the checker

1. **References to CHECK notes.** The CHECK files are working files and are not kept (D-17). These references remain wherever a part or P07's matrix carries them, and they do not resolve to any evidence statement. Keep them as provenance or rewrite them: for Claude. Where they are:
   - P07 evidence file: lines 71, 75, 90, 144, 187, 239, 286, 287, 289 ("the CHECK files named"), 457, 527, 551, 622 and 817;
   - P05 evidence file: lines 461, 462, 479 and 619;
   - P06 evidence file: line 1068;
   - handoffs file: lines 26, 64, 151 and 170;
   - STUDY line 545 (A01 C36d, "P01 CHECK note on S137");
   - STUDY line 569 (A03 R-05, "P04 CHECK on S124"; P04-S124 as corrected holds it);
   - STUDY line 640 (A06-09, "P01 CHECK point (c)"; reflected in section 3.7).
2. **The checks' confirming notes are not carried.** Statements that a check CONFIRMED with a note are carried as written, without the note. Some notes add supporting facts that no evidence file holds. One example: the P01 check's note on P01-S137 says the GTT-leg conclusion holds without `_resolve_tick`, because `_safe_tick` returns `DEFAULT_TICK` unless the tick is above 0 (`orders/cnc_gtt.py` L231-232). Whether any note should be carried is for Claude.
3. **Changes after deployment rest on one record.** STUDY 1.4 and 1.8 and INV-S10 rely on the A06 RECONCILED TOPIC RECORD. The shallow clone cannot verify them, and no endpoint was contacted to fetch the history.
4. **The investigation direction was not available.** ChatGPT's direction (Revision 3) could not be read by the assembly. STUDY 1.9 maps instead the index entry's scope, D-44 P1 to P5 and the focused questions named in BRIEF_ASSEMBLY.
5. **Section 1.5 times and wording were corrected after the first self-check.**
   - The pair times now come from the parts' headers as well as their logs: P03 and P04 from 13:08, per the P04 header; P07 from 15:30 to 16:25. The earlier text had 13:19 and 15:36.
   - The sentence on models and effort is restated to D-44's wording; the parts do not record them.
   - Please verify against the parts' headers and `PROGRESS_LOG.md` files.
6. **Two omission references were missed by the first, line-based mapping.** A full-text scan found them, and they were fixed:
   - P03-S040: "P02 CHECK O-04" across a line break, now P02-S192;
   - P07-S016: "and O-09", now P01-S166.

   The checker may re-run a scan for "O-0" and "CHECK" in all files.
7. **Two mistakes in the progress log.** Both are corrected by later lines:
   - the section 15 line says U-01 to U-33 (it is U-34);
   - the line for the fix in point 6 names P03-S112 (it is P03-S040).
8. **A09-Q-14 may repeat A02 K-09's record:** the allocator's weights are passed nowhere. Check against A02 before the question goes to Rama.
9. **Editorial choices of the assembler, to be checked:**
   - the IDs A09-AP, A09-U and A09-Q;
   - the mapping in section 15 of the statements added at check to the points;
   - the question set and its neutral wording;
   - the summary in section 2;
   - the choice to cite the method and count statements only in section 1.5 (P06-S128, P07-S057, P02-S188 and P03-S148).
10. **Rama's assembly decision of 01-Dec-2026.** STUDY 1.5 states it as a clarification of D-44's working method, "to be recorded at the next register commit". The wording comes from the launching brief; confirm that the decision is recorded.
