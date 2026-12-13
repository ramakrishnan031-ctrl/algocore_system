# A11 — ASSEMBLY CHECK (Round 10, run 16)

Status: Working check for Claude (Round 10, run 16); not reviewed by ChatGPT; not approved.
Started: 13-Dec-2026 12:23 IST
Checker: A11 assembly checker (fresh helper; read-only on every repository, input and assembled file).
Files checked: see section A (SHA-256 of every input and assembled file at start).

## A. Integrity
STATUS: DONE (13-Dec-2026 12:25 IST)

A.1 SHA-256 at the checker's start (13-Dec-2026 12:21 IST; A11_ASSEMBLY_CHECK_START_LOG.md). All 40 files MATCH the
values the launch prompt gives; recomputed at the time of this section, every file is unchanged (tools/a_hashes.py).
Heads: algocore_system main 1c164c94082b37d2eb473807416bcba953c5b878 MATCH (branch main); legacy clone
trading-system-prod-snapshot 970aabf3c78d777d9d34549e021f7c8e756c7bdb MATCH. Verdict: CONFIRMED (42 of 42).

| # | File (relative to /home/user/a11_fieldwork/) | SHA-256 at start | Expected | Now |
|---|---|---|---|---|
| 1 | briefs/BRIEF_ASSEMBLY_CHECK.md | 203aed646a4d5bb509830b71c82152f3df38c5914830511e37d2f50b80db1335 | MATCH | unchanged |
| 2 | briefs/BRIEF_ASSEMBLY.md | 11314ac9a7a539247bf36e86226e6bb4f7610f70c0a2c299cef2ff6bde083820 | MATCH | unchanged |
| 3 | briefs/BRIEF_COMMON.md | ea7f30e1cc912c03513ac2a5c04a68bbcd0f6b5e797146c92a0440eeb5e02f04 | MATCH | unchanged |
| 4 | P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md | b44a1652eaf81de63e09fd03ee72b3ed5a81c3917f1b9b7b825bb645587ca06b | MATCH | unchanged |
| 5 | P1/A11_P1_CHECK.md | 77169b7e5d89d92b4136edb7ee7a37ec0d256de0ed054572b5ff8a6b1cc17822 | MATCH | unchanged |
| 6 | P2/A11_P2_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_DRAFT.md | 9bdb348787715c30687aaa1c1efa75c1ed2cebfcf605116141e8b37bc5715393 | MATCH | unchanged |
| 7 | P2/A11_P2_CHECK.md | cfc076f6e9da6b256045b12763609069ae805d69c37a264888d35b346edbba67 | MATCH | unchanged |
| 8 | P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md | 0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4 | MATCH | unchanged |
| 9 | P3/A11_P3_CHECK.md | 9e960214bc14bb2f2c357ee07b482347791e1db908dae9c2e2319d125f0f8f65 | MATCH | unchanged |
| 10 | P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md | 2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27 | MATCH | unchanged |
| 11 | P4/A11_P4_CHECK.md | 1cbc02e65a77f603c6cde0fe2f095cdc87669b03d67a541c598005536fa43a1c | MATCH | unchanged |
| 12 | P5/A11_P5_CNC_GTT_PROTECTION_DRAFT.md | 738b1ff17f227a6e0f4efbbafdc0174b9e750c4bca7cf84192b7b73e75aee6c5 | MATCH | unchanged |
| 13 | P5/A11_P5_CHECK.md | f61c0145236930e467bb54208193b712cf4b2eba226a3607bdb9a505c4c1c6ef | MATCH | unchanged |
| 14 | P6/A11_P6_SLIPPAGE_AND_SHADOW_RECORDS_DRAFT.md | a82ef1bb0f14d5f269d3a046e846ada0e2dbf42a490642e72196ca89c3e9e5f5 | MATCH | unchanged |
| 15 | P6/A11_P6_CHECK.md | 2da686b8e632f7c0da4648d865b6442a1c5e18fc44633dab81ed2521493c7704 | MATCH | unchanged |
| 16 | P7/A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md | e5f4b469a252346390f7b2f6fb5416765abf56fc0e6b031facd76a1697b5a43d | MATCH | unchanged |
| 17 | P7/A11_P7_CHECK.md | 4e90ae588e95324069edb4c86aa378e68d0f90efd0b40d7e468ae14daf1a67d3 | MATCH | unchanged |
| 18 | inputs/assembly/A11_ROUND2_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt | e9db97db06f5f4cc18ec12cd0561555f80e941190894d38c0413e319bf3066e4 | MATCH | unchanged |
| 19 | inputs/assembly/A11_ROUND4_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt | d85b706ff08a482eb0a9c2b73e83a48a215f5b9a5cd0911aa324f303f38962d7 | MATCH | unchanged |
| 20 | inputs/assembly/A11_ROUND6_CLAUDE_RESOLUTION_RECORD_2026-12-11.txt | 2fc0ccf33cfd3cd767dd1592b1a2ffe85ea47f0d61565f1a7a9a1ad138127b44 | MATCH | unchanged |
| 21 | inputs/assembly/A11_ROUND8_CLAUDE_RESOLUTION_RECORD_2026-12-12.txt | ece22f037e6039eabf7af0f284985af7c769012aa6299217d6fe27d48befe287 | MATCH | unchanged |
| 22 | inputs/assembly/A11_ROUND8_E4_ADDENDUM_SCOPE_QUESTIONS_FOR_ASSEMBLY_REV1_2026-12-12.txt | beab272adcf87701cce2b33ed9da3fa5459919e56a727bfabd7e5fd784f1d48c | MATCH | unchanged |
| 23 | inputs/assembly/A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD_REV1.md | 2856aca58a83752c3e344a0720fa5e2cf2ee408505110269d4af797ba75165d9 | MATCH | unchanged |
| 24 | inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt | b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad | MATCH | unchanged |
| 25 | inputs/A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt | 83f89fab95087f0752842751080d49b4e32b3761c23b77d824315d501419e082 | MATCH | unchanged |
| 26 | inputs/A11_INVESTIGATION_DIRECTION_CHATGPT_TO_CLAUDE_2026-12-11.txt | 7226a8415dd176d72c8661a92bcf9c7219a176d00ed360f5102d2afe2e4d8e81 | MATCH | unchanged |
| 27 | inputs/A10_FILES_SWEEP_NOTE_2026-12-11.txt | 58a429476f36c6de2308e28aa9cf6943831212a7e2d4059d598d8e2c7402c28a | MATCH | unchanged |
| 28 | ASSEMBLY/A11_STUDY_2026-12-12.md | 17c8b7b29c140d6f5a14900830a81be9d24e2072d0652c594a3cbc1ee6866df2 | MATCH | unchanged |
| 29 | ASSEMBLY/evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md | b8c110312b78f0e81fb13dd03fcacfc35569788d7514421e267503ddfa3bbd2d | MATCH | unchanged |
| 30 | ASSEMBLY/evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md | 167415d65c76134566cc74d8703c83ad4a1913f784539f38b54d449a3ef90eed | MATCH | unchanged |
| 31 | ASSEMBLY/evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md | 5df2f4a5404cc37a1460dfeff4f2b6815de450969bac246b6818fb6526c8f78d | MATCH | unchanged |
| 32 | ASSEMBLY/evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md | 405a56df9e7a170eb88df781594211e7f069e49a9702246a88bda024be01aab9 | MATCH | unchanged |
| 33 | ASSEMBLY/evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md | 3762db7b1790b5c69a1c2e2ab945181506c6943e2a6e30b03be5b43d0f2f83fa | MATCH | unchanged |
| 34 | ASSEMBLY/evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md | c9097f277d790b8a9e743712334cacbaa5ef426bb314068fcc7f210b3076936a | MATCH | unchanged |
| 35 | ASSEMBLY/evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md | 876800a9be3c5fecd9d332d849a0625e6abb583dd199e5c6ceafd323e5dac4b0 | MATCH | unchanged |
| 36 | ASSEMBLY/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md | 5652332d27dca70e0e41c2ea7e1ccaf6fca177c319a1cf4b18850d8f31ee568d | MATCH | unchanged |
| 37 | ASSEMBLY/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md | 42ef74a92543750a9cf0d7a0987735f4c192b8437296aa7de0f8ef1f6ad71c49 | MATCH | unchanged |
| 38 | ASSEMBLY/A11_ASSEMBLY_LOG.md | 334c5c18da3c663ee0124e47b233cd1b2c5b029aa8d7ec90dd3bf37ecc1843e5 | MATCH | unchanged |
| 39 | ASSEMBLY/A11_ASSEMBLY_START_LOG.md | 3bf86c1aa391126a9ffd6ed308e528d07e7bb6decfc205d7d565d1483a28d4ae | MATCH | unchanged |
| 40 | ASSEMBLY/PROGRESS_LOG.md | 21e4c11a315db5639b8364ee191b85027130c99abd5b4acf9eb43a8fe134eae9 | MATCH | unchanged |

A.2 The assembler's start log (ASSEMBLY/A11_ASSEMBLY_START_LOG.md L3-30, 12-Dec-2026 01:17 IST): 26 input lines, each
MATCH and each equal to the value at this check's start (BRIEF_ASSEMBLY, BRIEF_COMMON, the 14 drafts and checks, the
six inputs/assembly files, the four inputs files), and both heads MATCH (L29, L30). Verdict: CONFIRMED. Observation
(not a finding): the 26 lines cover exactly BRIEF_ASSEMBLY section 2's and section 1's inputs; the part briefs
BRIEF_P1.md to BRIEF_P7.md, which BRIEF_ASSEMBLY section 1 lists as "read as needed", are not hashed there.

A.3 Counts: CONFIRMED 43 (40 files, 2 heads, the assembler's start log); CORRECTED 0; MISSED 0.

## B. The seven part evidence files, statement by statement
STATUS: IN PROGRESS, continues at EV-P7 (saved 13-Dec-2026 12:28 IST)

Working notes (to be replaced by the final section):
- Mechanical tests (tools/b_mech.py) run on all seven parts: IDs, order, Check lines, unchanged texts, Draft wording quotes.
- Read so far: EV-P1 35; EV-P2 21; EV-P3 17; EV-P4 15; EV-P5 25; EV-P6 13 changed + 3 added (16).
  Candidate findings: E4 line precisions on adopted MISSED items kept only in Resolution lines (P1-M01, P4-M01,
  P4-M02); P2-S044 follows R2's L264-267 without an E4 marker or Resolution line; P6-S142 (N-13): label OPEN QUESTION
  and "Which topic holds them?" kept although R6 H5-1 says not a scope question; inserted clause beyond the one phrase
  the record names, while its Resolution line says only that phrase changed. Observation: P3-M03 path broken.

## C. The correction ledger
STATUS: IN PROGRESS

## D. BC-01, BC-02 and the Round 8 and addendum controls
STATUS: IN PROGRESS

## E. Source file inventory and coverage matrices
STATUS: IN PROGRESS

## F. Prior-topic handoffs
STATUS: IN PROGRESS

## G. The STUDY
STATUS: IN PROGRESS

## H. Labels, prohibitions, scope and security
STATUS: IN PROGRESS

## I. Code sample
STATUS: IN PROGRESS

## J. The assembler's notes, deviations and limitations
STATUS: IN PROGRESS

## K. Summary counts
STATUS: IN PROGRESS

## L. Findings for Claude
STATUS: IN PROGRESS
