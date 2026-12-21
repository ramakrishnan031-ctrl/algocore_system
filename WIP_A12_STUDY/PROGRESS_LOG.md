# WIP A12 STUDY: progress log (temporary branch; never merged into main)

Branch wip/a12-fieldwork holds A12 working files under Rama's rules of 21-Dec-2026 20:05 IST
(checkpoint to GitHub WIP; a helper's task is complete only when its output is verified on the remote).
Nothing here is a project record; main holds the records.

## Checkpoint 1 (21-Dec-2026, about 21:05 IST)
- draft_v1/: STUDY v1 and 5 evidence files, frozen (SHA-256 first 8: STUDY 9dedfda4; EM df903c5f; RC 545839c7;
  SN ff4e3650; INV b79233c3; HO 4f4491ab). Validator 95 PASS, identifier scan 0, check_refs 0 undefined on v1.
- checker/input/: checker brief (f3a3259e), two-helper addendum (279a2fc9), SHA list (2f108c4a), direction copy.
- checker/output/: helper A findings (70: 41 REQUIRED, 29 MINOR; EM, RC, STUDY 2-6, leads 1-5) and helper B
  findings (45: 24 REQUIRED, 21 MINOR; SN, INV, HO, STUDY 1 and 7-16, counts C1 and C3-C5 re-derived equal,
  leads 6-7), with their count scripts. Both helpers finished before this branch existed, so this push is their
  WIP record (rule 4).
- chatgpt/: ChatGPT preliminary review (7 REQUIRED flags), Claude's two responses, ChatGPT's two reviews
  (all 7 flags resolved; minor None-case wording).
- tools/: count and build scripts (C1, C3, C4, C5, HO tables, check_refs).
- prep/: preparation notes N1-N11, function map, HO table drafts.

## Next
- Resolve all 115 findings and the 7 agreed flag texts into STUDY v2 (re-verify each against the code at 970aabf).
- Checkpoint v2 sections here as they are done; then ChatGPT step-5 review; then the STUDY commit to main.

## Checkpoint 2 (21-Dec-2026, v2 in progress)
- draft_v2/evidence/: EM file revised (helper A findings re-verified and applied; EM-S075 to EM-S077 added).

## Checkpoint 3 (21-Dec-2026, about 21:17 IST)
- draft_v2/evidence/: RC, SN, INV and HO files revised (each finding re-verified against the code or the records
  before it was applied). RC adds RC-S072 to RC-S074; SN adds SN-S085 (paper-mode crash-test reports, HISTORICAL).
- HO: 20 MATCH rows now carry their AUDIT classification; row 68 (A04 CL-29) C -> A (B-029); row 38 of section 6
  C -> R (B-033); recount script tools/v2/recount_ho.py gives section 5 R 70 A 80 C 6, section 6 R 18 A 33 C 2
  (v1 recount gives the original R 70 A 79 C 7 and R 17 A 33 C 3, so the script agrees with the generator).
- Next: STUDY v2 edits (A-042 to A-070, B-036 to B-045, flags), global 8-character commit IDs, checks.
