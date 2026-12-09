# A10 P1 CHECKER (read tools/BRIEF_COMMON.md, then tools/BRIEF_CHECK_COMMON.md)
Draft: /home/claude/a10_fieldwork/P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md (P1-S001 to P1-S131; S081-S082 sit
after section 4 by design). Writer brief: P1/BRIEF_P1.md.
Writer's open points to check:
1. "Possible double release" (S014, S054, S059, S079-S080, S112, S114): verify each path's caller-side release and
   placer-side release from the code; you may read P2's draft section 6 (_handle_placement_failure) for the placer side,
   but verify against the code yourself. A09 owns release semantics: facts at the call sites only.
2. S079: the schema's GLOB clause for REJECTED* statuses was cited from a comment; find the actual clause (core/schema.sql)
   and confirm or correct.
3. Inherited-item partition (7.2: 57 in P1 scope; 7.3: 83 out of scope): re-check the 140 IDs total, no overlap; give a
   view on edge cases B-36, L-14 and PS-09.
4. S005-S006 and S021: the dormancy statements rest on committed config values (allocator_mode "shadow",
   wait_for_retest_enabled false): confirm the committed values and that production values are labelled UNKNOWN.
5. S045-S046, S075: liquidity_check_enabled not passed by main.py: confirm the constructor call and defaults.
6. S060, S072, S074: the drift top-up replaces the entry after the trade row, R:R gate, target and size are fixed: confirm
   the order of operations line by line.
