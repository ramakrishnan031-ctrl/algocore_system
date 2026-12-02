# A09 AUDIT FL — lead's notes on the writer's open points (Claude, 02-Dec-2026 17:43 IST)
1. FL-01 contested condition (d): both outcomes stay stated; flagged for ChatGPT; no KNOWN DEFECT given. The checker re-tests.
2. FL-20 (leverage model, UNKNOWN on two readings of FER L101) and candidate question FL-R1: FL-R1 stays a candidate until after
   ChatGPT's AUDIT review (as PS-R1, PS-R2). The checker confirms the two readings and the IC-537 treatment.
3. IC-524 recorded as ISSUE part FL-09 (viii) and FL-27 MATCH for arithmetic only: the checker tests this split on the dated sources.
4. IC-530 counted in FL-11, lookup MATCH in FL-33: the checker confirms no double counting.
5. Corrections on NaN vs inf (NOT NULL IntegrityError before any change; +inf passes the global check, -inf trips the per-bucket
   guard; top-up NaN closed by _fetch_ltp ltp > 0): the checker re-verifies every line cited.
6. The two candidate records observations on the STUDY (P04-S112, P04-S066): the checker confirms or rejects.
7. Ownership calls (AP-41 counted here though the replay code is LR's; A02 K-08 FM side in FL-02; cap formula is RE's): the checker
   confirms against the manifest and the LR part's allocation, so nothing is counted twice across FL and LR.
