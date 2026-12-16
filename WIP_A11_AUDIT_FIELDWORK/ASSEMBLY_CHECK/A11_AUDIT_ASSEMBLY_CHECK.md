# A11 — AUDIT ASSEMBLY CHECK (AUDIT Round 10, run 16 of 16)

Status: Working check for Claude (AUDIT Round 10, run 16); not reviewed by ChatGPT; not approved.

- Checker: a fresh read-only helper (the assembly checker); it did not write, check or assemble any part.
- Baselines: legacy clone at 970aabf3c78d777d9d34549e021f7c8e756c7bdb (static, read-only, the four D-07 exclusions in every git grep); algocore_system at 5537631d1fcfc732617cc02c9da02064518fbf51 (read-only).
- Started: 16-Dec-2026 16:54 IST (first START_LOG line 16-Dec-2026 16:53 IST). Finished: (to be written at the end).
- Governing briefs: BRIEF_AUDIT_COMMON, BRIEF_AUDIT_CHECK_COMMON, BRIEF_AUDIT_ASSEMBLY (REV1), BRIEF_AUDIT_ASSEMBLY_CHECK (Round 10).

## Files checked, with their SHA-256 at the checker's start (all MATCH the prompt's pins)

| file | SHA-256 at start |
|---|---|
| briefs/BRIEF_AUDIT_COMMON.md | b5e996c2a0fc9970d29751838cff05de65b3d85b0c51c5a90edfaec9aa7d4014 |
| briefs/BRIEF_AUDIT_CHECK_COMMON.md | e516e8678105609a3960349d8e4b1a8934b2e5db7b9d799c88215679b6df6a8b |
| briefs/BRIEF_AUDIT_ASSEMBLY.md | 9127766ae83f2fa15e3f5abc829b3cbcea6655ef87ada715983a629771365a51 |
| briefs/BRIEF_AUDIT_ASSEMBLY_CHECK.md | 635d8b02d55eff3363542b440460cb4b718b235ef39ddf45738462c4f7377d45 |
| briefs/BRIEF_AU1.md | 0b951a91a38c49fac309524ae2438f763d0ef4d28bdf89991dd86d2a4aab87f5 |
| briefs/BRIEF_AU1_CHECK.md | 46852e0e34919830f2924375bbd6a8354c40162318195f98c733068f218769af |
| briefs/BRIEF_AU2.md | 6b264fb76e43d6edcbdbd200ce4dac4c60952fe0efb4d7bccd5d25400a3d4330 |
| briefs/BRIEF_AU2_CHECK.md | 6bedb77070b9160e72402c6268f66802f31d18f2ed09ef2a1253c99b9470de41 |
| briefs/BRIEF_AU3.md | 65a29c7b4f478a8fe6ce1abcc37b6ca4a67f324a537fea7dc9dabe4441ca7095 |
| briefs/BRIEF_AU3_CHECK.md | fd99c814ed1a2ceb3b3a1313af889f2a68e6e8992b79bdd671251f8038d11936 |
| briefs/BRIEF_AU4.md | ef9d37f715717d9b37802c65eb99d21bb4efa4d329f3ba4e0f3babf152a6a592 |
| briefs/BRIEF_AU4_CHECK.md | b3d05728bbab02ea3d29df864a3f4e0ced02ff200abb44a561af88b0adc193b5 |
| briefs/BRIEF_AU5.md | c930564a7733e17a84223d786a28b5a0316ee44f8c58ce80fdf64453d0f25102 |
| briefs/BRIEF_AU5_CHECK.md | e831a579b734716131e43553d9348bb6928b8605b6c81b68e57f34d886509a41 |
| briefs/BRIEF_AU6.md | fa5fc78c09855d714f69772652b7c0e2fe0df5896ec9fd3ede35161fe8ae7d61 |
| briefs/BRIEF_AU6_CHECK.md | 68c9bf37430b25e1521629b726e33a60e704c2667101510c8c97b47e80458cd1 |
| briefs/BRIEF_AU7.md | 08977700f1ac16c71293d7c605f83cf5eb43899beff8745cfb03ed27f0e6063b |
| briefs/BRIEF_AU7_CHECK.md | 6e01c5e5f680520be460eaabd5a54446c346315379e63b860f640e47b471a4c8 |
| inputs/A11_AUDIT_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-13.txt | 39c65e0ea6d6a15b75fa6960405605e30c77d8a0fc1c9761b86ca9519808cfe1 |
| inputs/A11_AUDIT_PLAN_CHECKPOINT_REV1_FOR_CHATGPT_2026-12-13.txt | f250f4effd1292589499638cc070f84ceeff5fc113e4d9203d9544f0b933bae8 |
| inputs/A11_AUDIT_ALLOCATION_MANIFEST_REV2_2026-12-13.txt | 6eeaf114865793a8661c410bda409d4652964fa239de40df84e23a325f27c49b |
| inputs/allocation/AU1_ALLOCATION.txt | 2bcb25478d8a4c7e74a9e443df0f6a8acbcea1826cd89495b21042f75afe22c0 |
| inputs/allocation/AU2_ALLOCATION.txt | df26704445fe84a0b315d4345c075fa9c648e5df49163c67dc49f32509339040 |
| inputs/allocation/AU3_ALLOCATION.txt | ae206183f6642c2e86ab238819ed7f7862e83697c917c79e1b03ff1d43963468 |
| inputs/allocation/AU4_ALLOCATION.txt | 38907fa93bdc20e4512ced10201909458ad73d4e18bf57b26db03eee48f156eb |
| inputs/allocation/AU5_ALLOCATION.txt | dba8eba32211b13a9da642b1685e170ec75d951ccd523415e479f7a174343ada |
| inputs/allocation/AU6_ALLOCATION.txt | 57f2c004cdd5aef62853a3a30124c387af18707e37cbd3abc35667ca03e291fa |
| inputs/allocation/AU7_ALLOCATION.txt | b957b905a0c086e1f183b579793f87616889c1451da911f322ee8201f81916a9 |
| inputs/assembly/A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt | 32285c26c0882966f622b012d7fa23e6f85c510d38ba1b4e8f247c38389b17a8 |
| inputs/assembly/A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv | 16f734c1ca3e5dc4a6b1f6c5418f1b83d4922081542340347aa1f0f56b344177 |
| inputs/assembly/A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt | 5638c6bc6e539ee0014a271948a37bc29574e9eb0b8af65487fec892a6e53e9f |
| AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md | 746fd9847deb6c56fe4e5efa42100717db4912ef765c8498c51690a20e207704 |
| AU1_CHECK/A11_AU1_AUDIT_CHECK.md | 43c1f534b1be4112bf08c92c11636e2fa5b60b462ab8b698fa6e3f2cc9514e80 |
| AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md | 09d9f2de712acd586f61549093cec01850d28da83dd7c7245c9379cc483c0ff8 |
| AU2_CHECK/A11_AU2_AUDIT_CHECK.md | 4075a5d5bde7ac7f35dcc8e663d73f0db091c8643fee09e223c60fa006d70086 |
| AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md | c116205c487e7e541d4a4763a157f48ddf057ab7a5df0e6f1e8b51fb372f461f |
| AU3_CHECK/A11_AU3_AUDIT_CHECK.md | 0c500371ac34dd2ede242e4d648d4e577cdd84803032a876a4a4a7490c076bb7 |
| AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md | 3997fead5afecfbedf4a317480a99d8fa23a0b8b9ceacc16aed4c7218d783ea4 |
| AU4_CHECK/A11_AU4_AUDIT_CHECK.md | f7d80f90ec263da4e170a5b3e97951b700b10ea4e98a3629269f23c488bd7617 |
| AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md | 84fe85d81667d45966e626dc4a718bd3e0a322f3dd3602d2b096bc8b62d21059 |
| AU5_CHECK/A11_AU5_AUDIT_CHECK.md | e4ae6d787321d1361b73708d9f5ecd6bb7cafa664d9565adaace66727ad06401 |
| AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md | f36cac56153828c9dd669bc31418ef651ec3fda5a35ff4d0fdaed331b24f7f52 |
| AU6_CHECK/A11_AU6_AUDIT_CHECK.md | 2c0804dd119f2df40a5c77de44efd1eae6f0761191ca545ccebeaae3c63563a5 |
| AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md | b93f445afe120ff22fed853dce22d9be2f469eb2c2430bd760db6d1ab126061d |
| AU7_CHECK/A11_AU7_AUDIT_CHECK.md | d0d092921f85d44d97f9e3d61d031d20fd0d15b4246fdd4cba5aac5c8610504d |
| ASSEMBLY/A11_AUDIT_2026-12-16.md | 6a72101cc70feb6a3d55ebe75d86aacaae15baa36d0a2e688a022244cf279bd9 |
| ASSEMBLY/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md | a802f62d030534563659da706cd7ae48fda222dcba875b146faca79ec126074a |
| ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl | b08cd8881cae73717c59f46d85dfa8036d99ce9c4d0febbab1ad5fe6d68d37cc |
| ASSEMBLY/ASSEMBLY_LEDGER.tsv | 7a1f54925b3065acedccf76bd94ce6743923186e4f0275d3e786f6347191ffe3 |
| ASSEMBLY/START_LOG.md | 68a88b1bb47809ac23fd44bf7c16d43ac65eae62adc53d6252aff6bcb9f106d7 |
| ASSEMBLY/PROGRESS_LOG.md | 1a539db5d1e7fd7432fa56dce0c09cd5b58cef9d535c0f45fffe074a3e2a541b |
| tools/backup_wip_audit.sh | 7bc3c0fa06ddd59f6fb875073ee8affd785ee4373c9aa695b85ec0f3569db024 |
| tools/scan_identifiers.py | 085afe6c92da93b1550bc838c9ad7c305455ea7fdf29849bfceb1c7413867667 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/A11_STUDY_2026-12-12.md | fc61ea519f8a12e940900a04d0942d2252052ef4658b63b104251932ff0e7026 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md | 1da6457cfb4172cb628eb3876de49d500a84f8ca08cc8c020b0594503cb388af |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md | 89b6dad658f7181a4dc97f65774d12e342f515ecd6150c422832474c476859a4 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md | 88c976d29393e23d3f55bb41467b75a44e6ff96346ca49524fc704666c14ce45 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md | b5e40992669394c71e73174522b79c118724a788873c3dba3ffd5fdd0b698555 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md | 443a50e52bda451f9e5e71875438911259b1017da79ca0337645f136bc88a9ae |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md | baa1a988ebda4578672437cf2a03fc04ad80ebdf607a1a5a56dace8caf81049f |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md | e4ac2bd18311e99c48abd953d42703326b527e290d9231ecda139e286519d3c9 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md | 1a90301c1c7091ccb304b37f79a3fcd8b98fb6eaefb01554af7c82c2f4a224b1 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md | 46e9fb80f1bce9f2b91f50fb59716723ed0e92acf5f8b3177d87b627dbc0a1f1 |
| algocore_system doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/DECISION_REGISTER_2026-11-04.md | fc4183101ef7f8cf5289a443ed9004d63ee0783fc0e486e5c1d09cc17e9a5ac3 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/A01_AUDIT_2026-11-05.md | d71307d4a39fbcbd39bbf664448d21e7ad559cc353a569bdd3a4f61b40f40ea3 |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/A10_AUDIT_2026-12-09.md | e4010c16886449ed74d57b6f1c9a2a29f355a64549c23b5b2eba01f2eb8c32bf |
| algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md | 7e2f6603ccdfffef5fda68abd9996c86b64c06d03b91e9b2babc71c18939c47d |

## Section A — integrity and start checks

STATUS: DONE (16-Dec-2026 16:55 IST)

A.1 The checker's own start checks (START_LOG.md of this folder, 16-Dec-2026 16:53 IST): all 67 pinned files MATCH their prompt values (53 fieldwork files and 14 algocore_system files; the full list with SHA-256 is in the header of this file); (i) algocore_system HEAD 5537631d1fcfc732617cc02c9da02064518fbf51 MATCH; (ii) algocore_system `git --no-optional-locks status --short` empty MATCH; (iii) legacy clone HEAD 970aabf3c78d777d9d34549e021f7c8e756c7bdb MATCH; (iv) legacy clone status empty MATCH; (v) no file or folder of the legacy clone carries a write bit MATCH; (vi) no file of ASSEMBLY/ carries a write bit MATCH (the six assembly files are mode -r--r--r--). The three launch tools named in the prompt as an identity record were not opened, hashed, run or logged.

A.2 The assembler's start checks (ASSEMBLY/START_LOG.md, 520 lines, read by script and by eye; 520 lines contain "MATCH", none "DIFFER"):

| block | IST time in the log | SHA-256 lines (MATCH) | checks (i) to (v) (MATCH) | log lines |
|---|---|---|---|---|
| start | 16-Dec-2026 10:20 | 60 (60) | 5 (5) | L1-L65 |
| resume 1 | 16-Dec-2026 10:49 | 60 (60) | 5 (5) | L66-L130 |
| resume 2 | 16-Dec-2026 11:12 | 60 (60) | 5 (5) | L131-L195 |
| resume 3 | 16-Dec-2026 11:33 (pins) and 11:34 (checks) | 60 (60) | 5 (5) | L196-L260 |
| resume 4 | 16-Dec-2026 11:55 | 60 (60) | 5 (5) | L261-L325 |
| resume 5 | 16-Dec-2026 12:18 | 60 (60) | 5 (5) | L326-L390 |
| resume 6 | 16-Dec-2026 12:46 | 60 (60) | 5 (5) | L391-L455 |
| end | 16-Dec-2026 12:54 | 60 (60) | 5 (5) | L456-L520 |

The assembler's 60 pinned files are the 3 common briefs (COMMON, CHECK_COMMON, ASSEMBLY), the 14 part briefs, the 13 inputs (direction, plan REV1, manifest REV2, 7 allocations, RESOLUTION REV1, ANNEX A, KEYS), the 14 drafts and checks, the 2 tools and the 14 algocore_system files; every expected value the assembler logged equals this checker's pin for the same file (60 of 60 SAME, compared by script). Result: the assembler recorded MATCH for its 60 pins and checks (i) to (v) at its start, at each of its six resumes and at its end. CONFIRMED.

A.3 Nothing differs; no AC finding arises in this section.

A.4 Resume checks of this checker (START_LOG.md of this folder): at each resume after a context-compaction stop (16-Dec-2026 17:16, 17:33, 17:51 and 18:10 IST) all 67 pinned files MATCH and checks (i) to (vi) MATCH; the end checks are in section K.

## Section B — the 515 operations, one row each

STATUS: DONE (16-Dec-2026 18:14 IST; 515 rows)

Method. The table was made by script from ASSEMBLY_OPERATIONS.jsonl (tools/ops_dossier.py: one row per op_id in file order; basis lookup of every check row, ANNEX A row and RESOLUTION item named in "reference"; "old" counted in the original pinned draft and inside its sections 1 to 9 (tools/rebuild.py); overlaps; marking; "Draft wording" against "old"; the added content against the check file and the RESOLUTION) and completed by reading each operation against its check row, ANNEX A row and RESOLUTION item. Code: every file:line and quoted text the operation's added content states was extracted (tools/out/refs.tsv) and opened at 970aabf with sed and grep only (tools/verify_refs.sh, tools/peek.sh; no Python on legacy files; every git grep with the four D-07 exclusions); quotes were matched in the cited range, the rest read by eye. "Draft wording is the replaced part of old" means the operation kept the unchanged context of "old" outside the marked change (the replaced words equal the draft's). Basis FOUND means the check row (or proposal) and the ANNEX A row or RESOLUTION item exist and decide what the operation applies.

| op_id | kind | target | basis | text | code | verdict | note |
|---|---|---|---|---|---|---|---|
| AU1-OP-001 | CORRECT | FP-01 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-01 change (1); ANNEX A UPHELD; RESOLUTION 6 (AU1). Opened OP L2850-2859: quotes at L2852-2853 and L2857-2859 verified. |
| AU1-OP-002 | CORRECT | FP-01 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-01 change (2); RESOLUTION 6 (AU1). OP L2856 and L2857-2859 opened; the L2856 quote verified. |
| AU1-OP-003 | ADD | FP-01 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-01 change (3); RESOLUTION 6 (AU1). LIM L416-426 (`limit_triple.sl_placed`) and L476-488 (`sl_still_standing`) verified. |
| AU1-OP-004 | ADD | FP-01 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-01 last sentence; RESOLUTION 4 (FP-40 adopted). LIM L475 is `except BrokerError as exc:`. |
| AU1-OP-005 | ADD | FP-03 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-03 (AU1C-IS-009 part); RESOLUTION 6 (AU1). OP L2970-2972 "TGT retry queued", config/system_config.yaml L486-487, main.py L3143-3155 and L3153, TRM L81 and L103 verified. |
| AU1-OP-006 | CORRECT | FP-04 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-04 (1); RESOLUTION 6 (AU1). OP L4243-4246 is the docstring's severity paragraph (L4247 closes it). |
| AU1-OP-007 | CORRECT | FP-04 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-04 (2); RESOLUTION 6 (AU1). orders/price_math.py L208-213 tick rounding, L214 `else:` verified. |
| AU1-OP-008 | CORRECT | FP-04 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-04 (3), (4); RESOLUTION 6 (AU1). OP L4278-4284, L4307-4310 (`DUPLICATE_SL` / `DUPLICATE_TGT`, LAYER 4 comment) and L4250-4255 (except, ERROR `order_placer.exits_verify_read_failed`, return at L4255) opened. |
| AU1-OP-009 | CORRECT | FP-05 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-05 (1); RESOLUTION 6 (AU1). OP L2860-2861 holds the "Persist/track failures AFTER broker ack" sentence; L2858-2859 ends the "only SL" sentence. Draft wording is the replaced part of old; the unchanged rest of old follows it. |
| AU1-OP-010 | CORRECT | FP-05 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-05 (2); RESOLUTION 6 (AU1). OP L2980-2982 is the comment; L2983 opens `self._log.critical(`. |
| AU1-OP-011 | CORRECT | FP-05 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-05 (3); RESOLUTION 6 (AU1). broker/product_resolver.py L95 `def resolve`, docstring L106-109 (ValueError; ProductNotSupportedError); OP L4661 `self._product_resolver.resolve(intent)` in `_persist_entry_orders`. |
| AU1-OP-012 | CORRECT | FP-06 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-06 (1); RESOLUTION 6 (AU1). OP L2860-2861 as AU1-OP-009. Draft wording is the replaced part of old. |
| AU1-OP-013 | ADD | FP-06 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-06 changes (2) to (4); RESOLUTION 6 (AU1). OP L176-199 (EF-2 texts), OP L195-199, OP L141-143 (OP-NS5; the forensics quote is the document's) opened; lead-in "Added at check (...)" plus the closing "(added at check: AU1 check A, FP-06; RESOLUTION 6 (AU1))". |
| AU1-OP-014 | CORRECT | FP-07 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-07; RESOLUTION 6 (AU1). OP hard-kill calls at L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305 (git grep); `_persist_sl_only_protected` (def L2554) called only at L2962 in `_place_limit_triple_exits`. |
| AU1-OP-015 | CORRECT | FP-07 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-07 (docstring part); RESOLUTION 6 (AU1). OP L3788-3790 "callers now run _emergency_market_exit BEFORE this" (wrapped over two lines); calls L2611, L3042, L3101 verified. |
| AU1-OP-016 | ADD | FP-09 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-09 (incomplete route); RESOLUTION 3.2. `_place_co_tgt_exit` called at OP L2165, L1890, L2080; PARTIAL FILL alert block L1898-1912; core/events.py L300-345 `publish`, EventDispatchError L338-345. |
| AU1-OP-017 | CORRECT | FP-11 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-11; RESOLUTION 6 (AU1). LIM L93 `tgt_broker_order_id`, L94 `tgt_internal_id`, L95 `tgt_price`, L96 `tgt_placed: bool = True`. |
| AU1-OP-018 | CORRECT | FP-16 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-16; ANNEX A "UPHELD; the separated static part is counted in LC-05"; RESOLUTION 4, 5.6. The check's FP-41 wording read as "counted once, in LC-05", as the RESOLUTION requires. OP L1778-1780, L1779 and L1814 comments, L2852-2853, orders/slippage_recorder.py L113 verified. |
| AU1-OP-019 | POINTER | FP-16 | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 and 12 item 2 (FP-16 -> LC-05); names the real record LC-05 (section 11.3). |
| AU1-OP-020 | ADD | FP-19 | FOUND | DIFFERS | AGREES | CORRECTED | AU1 check A FP-19 (1) to (4); RESOLUTION 6 (AU1). Content as the check states it; CO L30-35, OP L77-87 (L79-80, L82-86), OP L140-143, LIM L88-109, orders/entry_engine.py L57, CO L155-165 opened. Marking: only a lead-in "Added at check (AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1)):", no "(added at check: ...)" marker: AC-002. |
| AU1-OP-021 | ADD | FP-36 | FOUND | DIFFERS | AGREES | CORRECTED | AU1 check A FP-36; ANNEX A UPHELD (RESULT CHANGES TO ISSUE with a MATCH part); RESOLUTION 2.1. Block composed from the draft row and the check row, both read in full; result field begins with ISSUE; heading and result field marked "(result changed at check: ...)"; the writer's row kept as "Draft wording". Code opened: OP L2094-2096, L1863, L123-124, L2129-2135, L1050, L1335, L37-39, L2853, L3150; KS L6, L512-516, L694-698, L700-704, L1223-1226, L1193-1201, L1855-1858; TRM L272-276; A10 AUDIT L1824, L1843. The Cross-reference field adds FP-21 and FP-22, which neither the check row, the draft row nor RESOLUTION 2.1 names: AC-003. |
| AU1-OP-022 | ADD | FP-40 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check C proposed FP-40; ANNEX A ADOPTED: ISSUE; RESOLUTION 4. Word diff against the check's proposal: identical except the heading's "proposed" removed and "(added at check: AU1 check C, proposed FP-40; RESOLUTION 4)" added; anchor "## 4. MATCH records" kept after it. Spot-opened: ZA L638-661, L307-311, L325-327, L661; core/exceptions.py L215; LIM L382-408, L475; OP L2909-2945, L3344-3359, L1434-1437, L3877-3878, L2619-2620; KS L1598-1601, L1855-1858; tests/unit/test_t2_broker_error_classification.py L103-112; ORC L2748. |
| AU1-OP-023 | MOVE | FP-36 | FOUND | DIFFERS | NONE | CORRECTED | RESOLUTION 2.1, 8.6: the writer's MATCH row is removed from 5.4 and placed as a block by AU1-OP-021 (pair right, ID kept). The MOVE's "new" is empty and carries no marking at the old place: AC-004. |
| AU1-OP-024 | CORRECT | FP-20 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-20 (1), (2); RESOLUTION 6 (AU1). LIM L32-35, L80-86, L294-298; OP L2849-2857, L2852-2853, L2857-2859 opened. |
| AU1-OP-025 | CORRECT | FP-20 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-20 (1), (3); RESOLUTION 4 (narrows FP-20). LIM L80-86 opened. |
| AU1-OP-026 | CORRECT | FP-22 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-22; RESOLUTION 6 (AU1). OP L1775-1780 (`get` under the lock), L2098-2100 (pop, result untested), docstring L1806-1807 verified. |
| AU1-OP-027 | CORRECT | FP-24 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-24; RESOLUTION 4 (narrows FP-24). ZA L307-311, L325-327 (BrokerTimeoutError), core/exceptions.py L215 (`class BrokerTimeoutError(BrokerError)`), OP L3831-3858 verified. |
| AU1-OP-028 | CORRECT | FP-28 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check A FP-28; RESOLUTION 6 (AU1). OP L2860-2861 verified; Draft wording is the replaced part of old. |
| AU1-OP-029 | CORRECT | A-019 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B A-019; RESOLUTION 4, 6 (AU1). LIM L32-35, L295-298, L80-86; OP L48-52; docs/locked_decisions.yaml L669-675 verified. |
| AU1-OP-030 | CORRECT | A-019 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B A-019; RESOLUTION 6 (AU1). OP L2852-2853 verified. |
| AU1-OP-031 | ADD | A-020 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B A-020; RESOLUTION 4. OP L2852-2859 opened (FP-01's intent cite); the CRITICAL text "position has no protection" is OP L2922-2938's. |
| AU1-OP-032 | CORRECT | A-034 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B A-034; RESOLUTION 4 (FP-41's finding counted in LC-05, as the RESOLUTION reads the check's "proposed FP-41"). OP L1775-1776, L1778-1780, L1813-1815, L1945-1946 opened. |
| AU1-OP-033 | CORRECT | P1-S158 (2) | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B, draft 2.2 row (2) (and CI-04); RESOLUTION 6 (AU1). OP L1775-1780, L2098-2100, L1810-1815, L1942-1946 opened. |
| AU1-OP-034 | CORRECT | B-097 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B and E, B-097; RESOLUTION 2.1. OP L2129-2135; KS L6, L512-516, L694-698 opened; A10's AL-15 fields stated unchanged. |
| AU1-OP-035 | ADD | FH-01 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B FH-01; RESOLUTION 4 (outcome LC-05 for FP-41's finding). OP L1778-1780, L1813-1815, L1945-1946, L1775-1780 opened. |
| AU1-OP-036 | ADD | FH-06 | FOUND | EXACT | NONE | CONFIRMED | AU1 check B FH-06; RESOLUTION 4 (FP-40). |
| AU1-OP-037 | ADD | FH-06 | FOUND | EXACT | NONE | CONFIRMED | AU1 check B FH-06 ("FP-20 is narrowed accordingly"); RESOLUTION 4. |
| AU1-OP-038 | ADD | FH-10 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B FH-10; RESOLUTION 4. LIM L392 `except BrokerError` verified. |
| AU1-OP-039 | ADD | FH-10 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check B FH-10; RESOLUTION 4. LIM L475 `except BrokerError` verified. |
| AU1-OP-040 | ADD | STUDY 3.1 | FOUND | EXACT | NONE | CONFIRMED | AU1 check B, G row STUDY 3.1; RESOLUTION 2.1, 4 (FP-41 as LC-05). |
| AU1-OP-041 | ADD | STUDY 3.3 | FOUND | EXACT | NONE | CONFIRMED | AU1 check B, G row STUDY 3.3; RESOLUTION 4. |
| AU1-OP-042 | ADD | STUDY 3.8 | FOUND | EXACT | NONE | CONFIRMED | AU1 check B, G row STUDY 3.8; RESOLUTION 2.1, 4. |
| AU1-OP-043 | ADD | STUDY 3.10 | FOUND | EXACT | NONE | CONFIRMED | AU1 check B, G row STUDY 3.10; RESOLUTION 2.1. |
| AU1-OP-044 | CORRECT | section 5, A10 AL-15 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check F.5, row A10 AL-15 (B-097); RESOLUTION 2.1. OP L2129-2135 and A10 AUDIT L1824, L1843 opened. |
| AU1-OP-045 | ADD | section 5, A04 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check F.5, row A04; RESOLUTION 4. ZA L307-311, L325-327, L655-661 (FAILED on any SDK exception, translation at L661) opened; "A04 RTR L60" is A04's record, cited. |
| AU1-OP-046 | ADD | section 5, A13 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check F.5, row A13; RESOLUTION 2.1, 4. KS L6, L512-516, L694-698, L1193-1201, L1855-1858; TRM L272-276 opened. |
| AU1-OP-047 | ADD | section 5, A12 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check F.5, row A12; RESOLUTION 4. ORC L2745-2755 (STATE_UNKNOWN classifier docstring) and L2768-2770 (BrokerTimeoutError -> `_BROKER_STATE_UNKNOWN`) opened. |
| AU1-OP-048 | ADD | section 5, A02 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check F.5, row A02; RESOLUTION 6 (AU1). config/system_config.yaml L486-487 (`tgt_retry: enabled: true`), main.py L3153 `enabled=tgt_cfg.enabled` opened. |
| AU1-OP-049 | ADD | section 5, AU2 | FOUND | EXACT | DIFFERS | CORRECTED | AU1 check F.5, row AU2 (P2); RESOLUTION 2.1, 4. Text as the check states it. Code: OP L432-434, L3831-3858 agree; but TRM L275 calls `self._kill_switch.is_active()` with no argument (KS L510 `def is_active(self, intent: str = "entry")`), not `is_active("exit")` as stated: AC-005. |
| AU1-OP-050 | ADD | section 5, AU7 | FOUND | EXACT | NONE | CONFIRMED | AU1 check F.5, row AU7 (P7); RESOLUTION 4 (FP-41's finding in LC-05). |
| AU1-OP-051 | ADD | CE-13 | FOUND | EXACT | NONE | CONFIRMED | AU1 check F.7 CE-13; RESOLUTION 6 (AU1). |
| AU1-OP-052 | ADD | CE-14, CE-15 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check F.7, proposed CE-14 and CE-15; RESOLUTION 6 (AU1). KS L1193-1201, L1855-1858 opened. |
| AU1-OP-053 | ADD | Q-06, Q-07 | FOUND | EXACT | NONE | CONFIRMED | AU1 check F.8, proposed Q-06 and Q-07; RESOLUTION 9.2 (Q-06, Q-07 added by the check; not asked); each marked "(added at check: ...; not asked)". |
| AU1-OP-054 | ADD | AU1-IS-004 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-004; RESOLUTION 6 (AU1). docs/locked_decisions.yaml L669-670 ("in the / decision below") and L676 `OP-LM3:` opened. |
| AU1-OP-055 | CORRECT | AU1-IS-005 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-005 ("The BrokerError bullet is L2852-2856"); RESOLUTION 6 (AU1). OP L2852-2856 opened. |
| AU1-OP-056 | CORRECT | AU1-IS-005 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-005 ("TGT succeeded ..." sentence is L2857-2859); RESOLUTION 6 (AU1). OP L2857-2859 opened. |
| AU1-OP-057 | ADD | AU1-IS-007 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-007 (cited by omits FP-19); RESOLUTION 6 (AU1). OP L152-157 (kill retained as "ANOMALY CIRCUIT-BREAKER" on "an exit-placement rejection") opened. |
| AU1-OP-058 | ADD | AU1-IS-009 | FOUND | EXACT | NONE | CONFIRMED | AU1 check F.9, AU1-IS-009; RESOLUTION 6 (AU1). Lines L141-143 are the forensics document's, AU1C-IS-011 (cited, not a code fact). |
| AU1-OP-059 | ADD | AU1-IS-015 | FOUND | EXACT | NONE | CONFIRMED | AU1 check F.9, AU1-IS-015; RESOLUTION 6 (AU1), 8.6 (AU1C-IS-010 withdrawn). |
| AU1-OP-060 | CORRECT | AU1-IS-037 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-037; RESOLUTION 6 (AU1). tests/integration/test_fix190_incident_replay.py L83-84 opened; the full quote matches. |
| AU1-OP-061 | ADD | AU1-IS-038 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-038; RESOLUTION 2.1. OP L2129-2134 opened; the quoted words with the ellipsis match. |
| AU1-OP-062 | ADD | AU1-IS-042 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-042; RESOLUTION 6 (AU1). OP L51 names "locked_decisions.yaml OP-LM3". |
| AU1-OP-063 | ADD | AU1-IS-043 | FOUND | EXACT | AGREES | CONFIRMED | AU1 check D and F.9, AU1-IS-043; RESOLUTION 6 (AU1). OP L79-80 (CoPlusTgt sentence) opened. |
| AU1-OP-064 | CORRECT | section 6 totals (records) | FOUND | EXACT | NONE | CONFIRMED | BRIEF_AUDIT_ASSEMBLY section 5 item 3; RESOLUTION 13. 40 records FP-01 to FP-40, FP-41 retired: equals this checker's count (section C). |
| AU1-OP-065 | CORRECT | section 6 totals (ISSUE row) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 13; recomputed at assembly. ISSUE 20 (FP-01 to FP-15, FP-17 to FP-19, FP-36, FP-40) equals this checker's count. "draft wording: «18»" is the replaced cell; the rest of the row is the draft's, with FP-36 and FP-40 marked. |
| AU1-OP-066 | CORRECT | section 6 totals (MATCH row) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 13; recomputed at assembly. MATCH 19 (FP-20 to FP-35, FP-37 to FP-39) and Total 40 equal this checker's count. |
| AU1-OP-067 | ADD | section 6 totals (KNOWN DEFECT considered) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 13. FP-40's consideration as its block states it ((a) holds for the SL sub-case, fails for the target; (b) fails); 13 entries with FP-17 in both lists, 12 records once each (FP-17 counted once, under "not considered", as AUDIT 14.2's AU1 row 12/8/1 shows). |
| AU1-OP-068 | ADD | section 6 totals (KNOWN DEFECT not considered) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 13; AU1 check F.6 (FP-36 adds one: 8). Equals FP-36's block ("not considered: (a) fails"). |
| AU1-OP-069 | ADD | section 6 totals (latent) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 13. 12 latent records equal AUDIT 14.2 (AU1) and the records (FP-07's label part, FP-40 sub-case (iii)). |
| AU1-OP-070 | ADD | section 6 totals (not minor) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 13. FP-36 ("not minor") and FP-40 sub-cases (i), (ii) as their blocks state. |
| AU1-OP-071 | ADD | section 9 (sources added at the check) | FOUND | EXACT | NONE | CONFIRMED | AU1 check D (AU1C-IS-001 to 009, 011, 012 added; 010 withdrawn); RESOLUTION 6 (AU1), 8.6. Each source's citing records as the check's section D gives them; AU1C-IS-012 now LC-05 (RESOLUTION 4). |
| AU1-OP-072 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | BRIEF_AUDIT_ASSEMBLY section 3 (PLAIN), D-17, plan REV1 7.7: "briefs/BRIEF_AUDIT_COMMON.md" -> "the common brief" (a brief file name; nothing else changed). |
| AU1-OP-073 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-072: "briefs/BRIEF_AU1.md" -> "the writer's brief". |
| AU1-OP-074 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-072: "BRIEF_AUDIT_COMMON section 4" -> "the common brief section 4". |
| AU1-OP-075 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-072: "BRIEF_AUDIT_COMMON section 6;" -> "the common brief section 6;". |
| AU1-OP-076 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-072: "BRIEF_AUDIT_COMMON section" -> "the common brief section". |
| AU1-OP-077 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-072: "BRIEF_AUDIT_COMMON section 7)" -> "the common brief section 7)". |
| AU1-OP-078 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-072: "START_LOG.md):" -> "the part's start log):" (a log file name). |
| AU1-OP-079 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-078: "START_LOG.md)." -> "the part's start log).". |
| AU1-OP-080 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-078: "START_LOG.md and" -> "the part's start log and". |
| AU1-OP-081 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU1-OP-078: "PROGRESS_LOG.md" -> "the part's progress log" (occurrence inside sections 1 to 9; see AC-001). |
| AU2-OP-001 | CORRECT | RQ-01 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-01 (lines); RESOLUTION 6 (AU2), 7.3. TRM L134-137 (`else: self._record_cycle_success()` at L136-137), L142-162; main.py L3147 `notifier=notifier,`, L3148 `kill_switch=kill_switch,` opened. |
| AU2-OP-002 | ADD | RQ-01 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-01 (2) (AU2C-IS-001); RESOLUTION 6 (AU2). KS L565 "Activate SOFT_KILL: block new entry orders; allow exits and monitoring." verified. Lead-in "Added at check:" plus closing marker. |
| AU2-OP-003 | ADD | RQ-01 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-01 (2), (3); RESOLUTION 6 (AU2). TRM L29, L272; docs/SYSTEM_MAP.md L1872-1873 ("skip while the kill switch is active or outside market hours"); ORC L2030, L4220 `is_active("exit")` opened. |
| AU2-OP-004 | CORRECT | RQ-01 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-01 (3); RESOLUTION 6 (AU2). KS L514-515, L565; TRM L29, L272; SYSTEM_MAP L1872-1873 opened. |
| AU2-OP-005 | CORRECT | RQ-01 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-01 (3) ((d) fails also for the conflict); RESOLUTION 6 (AU2). TRM L29, L272 opened. |
| AU2-OP-006 | CORRECT | RQ-03 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-03 (line only); RESOLUTION 6 (AU2). TRM L132-137 opened. |
| AU2-OP-007 | CORRECT | RQ-04 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-04 (lines only); RESOLUTION 6 (AU2). TRM L346-348, L355 (comment), L356, L357-358 opened. |
| AU2-OP-008 | CORRECT | RQ-05 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-05 (1); RESOLUTION 6 (AU2). OP L2723-2724 (`if tgt_price <= 0:` fallback), PM L113-116 opened. |
| AU2-OP-009 | CORRECT | RQ-05 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-05 (1) ("for a non-zero risk"; entry equal to SL); RESOLUTION 6 (AU2). PM L100-116, L113-115 opened. |
| AU2-OP-010 | CORRECT | RQ-05 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-05 (2) (latent basis; note); RESOLUTION 6 (AU2). LIM L317-318 ("gate fails open"), L253-254 (`_circuit_limits` docstring) opened. |
| AU2-OP-011 | CORRECT | RQ-06 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-06 (1); RESOLUTION 6 (AU2). core/exceptions.py L158, L166, L228, L243, L261 (BrokerRateLimit429Error) opened: all BrokerError subclasses. |
| AU2-OP-012 | ADD | RQ-06 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-06 (2) and G point 2; RESOLUTION 3.5 (contested kept). TRM L310-311, L314-320; LIM L116-118 opened. |
| AU2-OP-013 | CORRECT | RQ-06 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-06 (3), G point 7; ANNEX A "Depends on -> none"; RESOLUTION 6 (AU2), 9.1. TRM L314-320 opened. |
| AU2-OP-014 | CORRECT | RQ-06 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-06 (3) (Rama field's last clause dropped); RESOLUTION 6 (AU2). |
| AU2-OP-015 | CORRECT | RQ-07 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-07 (heading "ISSUE (latent)"); ANNEX A KNOWN DEFECT not supported, latent; RESOLUTION 3.1. |
| AU2-OP-016 | CORRECT | RQ-07 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-07 (default protocol lines); RESOLUTION 6 (AU2), 3.2. OP L572 (`default_order_protocol: str = "LIMIT_TRIPLE"`), L617, L961 (`order_protocol = self._default_protocol`) opened; L555 is the docstring example. |
| AU2-OP-017 | CORRECT | RQ-07 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-07 (KNOWN DEFECT considered, (c) not established); RESOLUTION 3.1. IC L223-236, OP L2912, L3590-3595, L3344-3357, L3401, L3404; tick_candle_dormancy L11-14, L49-52, L65-68; ZA L1383-1390; capital/position_sizer.py L309-313, docs/SYSTEM_MAP.md L1415 (tick fail-safe entry) opened; A04 AUDIT and AFR lines are cited as the check gives them. |
| AU2-OP-018 | ADD | RQ-07 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-07 (severity "latent"); RESOLUTION 3.1, 8.2. The insertion sits inside the anchor ("- Severity or impact: " ... "not minor: every"), whose words are all kept. |
| AU2-OP-019 | CORRECT | RQ-08 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-08 (heading "ISSUE (latent)"); RESOLUTION 6 (AU2), 8.2. |
| AU2-OP-020 | ADD | RQ-08 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-08 (latent basis); RESOLUTION 6 (AU2), 8.2. OP L2912, L3590-3595 opened ("draft L1198" is the writer's draft line, not code). |
| AU2-OP-021 | CORRECT | RQ-09 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-09 (heading "ISSUE (latent)"); ANNEX A UPHELD; RESOLUTION 6 (AU2), 8.2. |
| AU2-OP-022 | CORRECT | RQ-09 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-09 (1); RESOLUTION 6 (AU2). The method's three `try:` lines are OP L3574, L3690, L3706 (awk over L3500-3720). |
| AU2-OP-023 | ADD | RQ-09 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-09 (2); RESOLUTION 6 (AU2). OP L3565-3572 (`calc_tgt_price`, `_resolve_fill_rr`) and L3652-3653 (`_finalize_cnc_gtt`) opened. |
| AU2-OP-024 | ADD | RQ-09 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-09 (3) (latent basis); RESOLUTION 6 (AU2), 8.2. OP L2911-2912 (only `_add_to_exit_retry` call), L3590-3595 (re-queue) opened; "draft L1198" is the AU2 draft's line (quote present there), not code. |
| AU2-OP-025 | CORRECT | RQ-10 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-10 (heading "ISSUE (latent)"); RESOLUTION 6 (AU2), 8.2. |
| AU2-OP-026 | ADD | RQ-10 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-10 (latent basis); RESOLUTION 6 (AU2), 8.2. OP L2911-2912, L3590-3595 opened; draft L1198 as AU2-OP-024. |
| AU2-OP-027 | CORRECT | RQ-11 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-11 (1); RESOLUTION 6 (AU2). docs/audit/exit_rejection_hard_kill_forensics_22jul2026.md L129-132 (step 4, SL-only, "single most common single-position failure") and L134-137 (step 5) opened. |
| AU2-OP-028 | CORRECT | RQ-11 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-11 (1); RESOLUTION 6 (AU2). OP L2961 `if not legs.tgt_placed:` (only occurrence in OP), L2962 `self._persist_sl_only_protected(`. |
| AU2-OP-029 | CORRECT | RQ-11 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-11 (2) (severity "latent" replaces "Not latent"); RESOLUTION 6 (AU2), 8.2. OP L2911-2912 opened. |
| AU2-OP-030 | ADD | RQ-13 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-13 (completeness); RESOLUTION 6 (AU2). OP L3523-3530, L2679-2681 (status re-read), KS L1882-1898 (L1898 `_mark_trade_exiting`), KS L1521-1545, OP L3860-3901, KS L1911-2010, L1927-1933 (CNC spared) opened. |
| AU2-OP-031 | CORRECT | RQ-14 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-14; RESOLUTION 6 (AU2). KS L93 (`_FLATTEN_LIVE_TRADE_STATUSES`), OP L2944, L3626, L3647 (hard-kill calls), KS L1911-1921 (quote verified), L1975-2002, L1927-1933 opened. |
| AU2-OP-032 | CORRECT | RQ-14 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-14; RESOLUTION 6 (AU2). KS L93, L1911-2010 opened; "double exit" labelled INTERPRETATION as the check gives it. |
| AU2-OP-033 | ADD | RQ-14 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-14; RESOLUTION 6 (AU2). KS L1911-2010 opened; the added sentence states the check's limitation of "outside the flatten set". |
| AU2-OP-034 | CORRECT | RQ-15 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-15; RESOLUTION 6 (AU2). OM L324, L377 ('PENDING'), L144, L148 (`_on_order_status_changed`), L726 (`update_order_status`); broker/order_monitor.py L780-783 (REJECTED -> FAILED), L930, L968, L1113, L1123, L1334-1342; ORC L4593, L507, L1775; KS L1651; orders/eod_squareoff.py L902, L997; SEM L399; SS L1125 opened. |
| AU2-OP-035 | CORRECT | RQ-15 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-15 (KNOWN DEFECT (c) "fails"); RESOLUTION 6 (AU2). |
| AU2-OP-036 | CORRECT | RQ-17 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-17 (1); RESOLUTION 6 (AU2). ZA L1277 quote verified; L1276 is its comment. |
| AU2-OP-037 | CORRECT | RQ-17 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-17 (2); RESOLUTION 6 (AU2). KS L93, L1911-2010 opened. |
| AU2-OP-038 | CORRECT | RQ-17 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-17 (2); RESOLUTION 6 (AU2). KS L93, L1911-2010 opened. |
| AU2-OP-039 | ADD | RQ-20 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-20 (AU2C-IS-004, AU2C-IS-017); RESOLUTION 6 (AU2). docs/design/2026-09-03_exit_path_design.md L1-3 (DRAFT FOR RED-TEAM, 03-Sep-2026), L10-19 (scope; order_placer out of scope at L16-17), L80-90 (quotes) opened; forensics L261 "LATENT, narrow"; A04 AUDIT (algocore_system, A04_AUDIT_2026-11-13.md) L2286 quote verified. |
| AU2-OP-040 | ADD | RQ-20 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-20 (note); RESOLUTION 6 (AU2). Forensics L261 "**LATENT**, narrow." opened. |
| AU2-OP-041 | ADD | RQ-21 | FOUND | EXACT | DIFFERS | CORRECTED | AU2 check A RQ-21 (AU2C-IS-007); RESOLUTION 6 (AU2). Text as the check states it; OM L95-97 and system_audit L36 agree; but the quoted F09 heading and the "Used `_LEG_SL` ..." line are docs/audit/system_audit_14jun2026.md L112 and L114, not "L111-113" (L111 is blank): AC-006. |
| AU2-OP-042 | CORRECT | RQ-21 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-21 ((d) fails on the dated record); RESOLUTION 6 (AU2). |
| AU2-OP-043 | CORRECT | RQ-22 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-22 (AU2C-IS-013); RESOLUTION 6 (AU2). core/logger.py L33, L431-433, L439-452; scripts/alert_watcher.py L5-9, L479; git grep addHandler (non-test, D-07 exclusions): core/logger.py L452 and scripts/alert_watcher.py L479 only. |
| AU2-OP-044 | CORRECT | RQ-23 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-23; RESOLUTION 6 (AU2). ZA L1056 (paper return), L1058 (acquire), L1060-1067 (try, SDK call), L1068-1074 (except -> CancelResult success False) opened. |
| AU2-OP-045 | CORRECT | RQ-24 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-24 (heading "ISSUE (latent)"); RESOLUTION 6 (AU2), 8.2. |
| AU2-OP-046 | ADD | RQ-24 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-24 (latent basis); RESOLUTION 6 (AU2), 8.2. OP L3491, L3541, L2912, L3590-3595 opened; A04 AUDIT L2115-2127 (OA-04 block) and exit_path_design L164 ("NOT STATED") opened. |
| AU2-OP-047 | ADD | RQ-27 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-27 (H-3 TTL rationale weighed); RESOLUTION 6 (AU2). OP L444-449 opened; the quote matches. |
| AU2-OP-048 | CORRECT | RQ-29 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-29 (1) ((d) at most contested; not given); RESOLUTION 3.5. OP L3833 "Best-effort", L3877-3878 quote verified. |
| AU2-OP-049 | ADD | RQ-29 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-29 (2) (latent basis completed); RESOLUTION 6 (AU2), 8.2. OP L2912, L3590-3595 opened. |
| AU2-OP-050 | CORRECT | RQ-31 | FOUND | EXACT | NONE | CONFIRMED | AU2 check A RQ-31 (heading "ISSUE (latent)"); RESOLUTION 6 (AU2), 8.2. |
| AU2-OP-051 | ADD | RQ-31 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-31 (latent basis); RESOLUTION 6 (AU2), 8.2. OP L3626, L3647, L3702 (hard-kill calls), L3488-3489 (`_retry_limit_triple_exits` from the tick handler), L2912, L3590-3595 opened; draft L1198 as AU2-OP-024. |
| AU2-OP-052 | CORRECT | RQ-48 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check A RQ-48 (line only); RESOLUTION 6 (AU2). OP L3870-3872 opened (telemetry comment begins at L3870). |
| AU2-OP-053 | ADD | RQ-50, RQ-51 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check C proposed RQ-50 and RQ-51; ANNEX A ADOPTED (RQ-50 ISSUE, not minor; RQ-51 UNKNOWN / NOT ESTABLISHED with a MATCH part); RESOLUTION 4. Word diff against the check (L208-294): identical except "proposed" removed and one "(added at check: AU2 check C, proposed RQ-5n; RESOLUTION 4)" per heading; the check's "Missed items" table not carried (not records); anchor "## 4. MATCH records" kept. Opened: OP L3926-3947, L3960, L3962-3999 (resolve L3964, insert_order L3965-3975, fill map L3976-3985, track L3986-3995, ERROR L3996-3999), L2770-2779, L3692-3703, L2921-2944, L3629-3648, L3341-3346, L3373; OM L289-337; SS L1475-1477, L1694-1696; ORC L1506-1512; KS L93; tests/unit/test_h2_exiting_close_release.py L1-18. |
| AU2-OP-054 | CORRECT | A-036 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B A-036; RESOLUTION 6 (AU2) (slice lines UPHELD). TRM L29, L272, KS L565 opened. |
| AU2-OP-055 | CORRECT | A-040 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B A-040; RESOLUTION 6 (AU2). PM L100-116, L113-115, L116; OP L2723-2724 opened. |
| AU2-OP-056 | CORRECT | A-045 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B A-045; RESOLUTION 6 (AU2). OP L3523, L3536 (reads), L3574, L3690, L3706 (tries) opened. |
| AU2-OP-057 | CORRECT | A-048 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B A-048 (line only); RESOLUTION 6 (AU2). OP L3496, L3497 quotes verified; L1802-1804, L141-160 opened. |
| AU2-OP-058 | CORRECT | A-050 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B A-050; RESOLUTION 6 (AU2). KS L93, L1911-2010, L1927-1933 opened. |
| AU2-OP-059 | CORRECT | FH-25 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B FH-25; RESOLUTION 4 (RQ-51 adopted). OP L3341-3342 (`SLUnplaceableError` first), L3343-3346 (`kite_status_code`, 16418) opened. Draft wording is the replaced part of old. |
| AU2-OP-060 | ADD | FH-29 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B FH-29; RESOLUTION 4 (RQ-50 adopted). OP L3996-3999 ERROR "order_placer.emergency_market_exit_track_failed" verified. |
| AU2-OP-061 | CORRECT | FH-36 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B FH-36; RESOLUTION 6 (AU2) ("FH-36 and STUDY 4.10 pointers corrected to RQ-26"). LIM L557-577 (L560 `clamp_exit_into_band`), OP L2715, L3565 (`calc_tgt_price`) opened. |
| AU2-OP-062 | ADD | STUDY 4.3 | FOUND | EXACT | NONE | CONFIRMED | AU2 check B STUDY 4.3; RESOLUTION 4 (RQ-51 adopted). |
| AU2-OP-063 | ADD | STUDY 4.5 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check B STUDY 4.5; RESOLUTION 4 (RQ-50 adopted). OP L3962-3999 opened. |
| AU2-OP-064 | CORRECT | STUDY 4.10 | FOUND | EXACT | NONE | CONFIRMED | AU2 check B STUDY 4.10; RESOLUTION 6 (AU2). |
| AU2-OP-065 | ADD | statements line | FOUND | EXACT | NONE | CONFIRMED | AU2 check B (G) statements line (214), check L191; RESOLUTION 4, 6 (AU2). The check's script name is not carried (working reference). |
| AU2-OP-066 | CORRECT | H (P7-S129, P7-S130, P7-S132) | FOUND | EXACT | NONE | CONFIRMED | AU2 check B H line (L192) and section E (L460); RESOLUTION 6 (AU2), 9.1. P7-S132 kept OPEN FOR RAMA; nothing answered. |
| AU2-OP-067 | CORRECT | section 5, A01 | FOUND | EXACT | NONE | CONFIRMED | AU2 check F.1 row A01 (L405); RESOLUTION 6 (AU2), 9.1. |
| AU2-OP-068 | ADD | section 5, A04 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check F.1 row A04 (L408); RESOLUTION 6 (AU2). OP L3343-3348 (`kite_status_code`, 16418) opened. |
| AU2-OP-069 | CORRECT | section 5, A13 | FOUND | DIFFERS | AGREES | CORRECTED | AU2 check F.1 row A13 (L413); RESOLUTION 6 (AU2). Content as the check states it; KS L1911-2010 opened. Kind CORRECT, but "new" carries two "(added at check: ...)" markers and no "(corrected at check: ...)" with "Draft wording: «...»" (old is kept whole; the change is two insertions, an ADD): AC-007. |
| AU2-OP-070 | CORRECT | section 6 totals (6.1 heading) | FOUND | EXACT | NONE | CONFIRMED | BRIEF_AUDIT_ASSEMBLY section 5 item 3; RESOLUTION 13. 51 records RQ-01 to RQ-51 equal this checker's count (32/1/18). The added clause names the assembler's script (tools/counts.py): see section I. |
| AU2-OP-071 | CORRECT | section 6 totals (ISSUE and UNKNOWN rows) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4, 13. ISSUE 32 (RQ-01 to RQ-31, RQ-50) and UNKNOWN 1 (RQ-51, MATCH part) equal this checker's count; each "draft wording" is the replaced cell. |
| AU2-OP-072 | CORRECT | section 6 totals (6.2 given) | FOUND | EXACT | NONE | CONFIRMED | AU2 check F.2 row 6.2 (L421) item (1); RESOLUTION 3.1, 13. |
| AU2-OP-073 | CORRECT | section 6 totals (6.2 considered) | FOUND | EXACT | NONE | CONFIRMED | AU2 check F.2 row 6.2 items (1) to (4); RESOLUTION 3.1, 4, 13. 20 records; each entry equals the assembled block's KNOWN DEFECT field (RQ-07 moved to considered; RQ-50 "(a) holds, (b) fails" as its block states). |
| AU2-OP-074 | ADD | section 6 totals (6.2 not considered) | FOUND | EXACT | NONE | CONFIRMED | AU2 check C proposed RQ-51; RESOLUTION 4, 13. Equals RQ-51's block ("not considered ... (b) and (c) fail, as in A04 OA-04"). |
| AU2-OP-075 | CORRECT | section 6 totals (6.3 latent) | FOUND | EXACT | NONE | CONFIRMED | AU2 check F.2 row 6.3 (L422); RESOLUTION 6 (AU2), 8.2, 13. The 15 records equal this checker's scan of the assembled severity fields (RQ-01 "Not latent" excluded). |
| AU2-OP-076 | ADD | section 6 totals (6.3 no severity word) | FOUND | EXACT | NONE | CONFIRMED | AU2 check C proposed RQ-51; RESOLUTION 4, 13. RQ-51's block carries no severity word. |
| AU2-OP-077 | CORRECT | section 6 totals (6.3 not minor) | FOUND | EXACT | NONE | CONFIRMED | AU2 check F.2 row 6.3; RESOLUTION 6 (AU2), 13. The 14 records with "not minor" and no other word (RQ-01, RQ-03, RQ-04, RQ-06, RQ-13, RQ-14, RQ-16, RQ-17, RQ-20 to RQ-23, RQ-26, RQ-50) equal this checker's scan; 15 latent + 14 + 2 minor (RQ-12, RQ-30) + 2 no word (RQ-15, RQ-51) = 33 ISSUE and UNKNOWN records. |
| AU2-OP-078 | ADD | section 1.3 (stale sources) | FOUND | EXACT | AGREES | CONFIRMED | AU2 check D.3 (SYS L151-155, AU2C-IS-012); RESOLUTION 6 (AU2). config/system_config.yaml L151-155 (comment "master CNC/delivery capability lock (default false)") and L155 `delivery_enabled: true` opened. |
| AU2-OP-079 | CORRECT | section 7, item 6 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check F.3 item 6; RESOLUTION 6 (AU2). OP L3870-3872 opened. Draft wording is the replaced part of old. |
| AU2-OP-080 | ADD | section 7, item 16 | FOUND | EXACT | NONE | CONFIRMED | AU2 check F.3 (missing item 16); RESOLUTION 6 (AU2). |
| AU2-OP-081 | ADD | section 8, D-01 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check F.4 D-01 and H-2; RESOLUTION 6 (AU2) ("RQ-01's draft question D-01 to carry KS L565"). KS L565 and TRM L272 quotes verified. |
| AU2-OP-082 | ADD | section 8, D-05 and D-06 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check F.4 D-05 and missing D-06, H-3; RESOLUTION 6 (AU2), 9.2 (not asked). OP L444-449 quote verified. |
| AU2-OP-083 | ADD | section 9, AU2-IS-012 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check F.5 and D.3, AU2-IS-012; RESOLUTION 6 (AU2). OP L156-158 quote verified. |
| AU2-OP-084 | ADD | section 9, AU2-IS-046 | FOUND | EXACT | AGREES | CONFIRMED | AU2 check F.5 and D.3, AU2-IS-046; RESOLUTION 6 (AU2). Forensics L257-261 ("**LATENT**, narrow" at L261) and L262 opened. |
| AU2-OP-085 | CORRECT | section 9, AU2-IS-068 | FOUND | DIFFERS | AGREES | CORRECTED | AU2 check F.5 and D.3, AU2-IS-068; RESOLUTION 4, 6 (AU2). Content as the check states it; OP L2811-2812 quote verified. Kind CORRECT with two "(added at check: ...)" markers and no "Draft wording" (old kept whole; two insertions): AC-007. |
| AU2-OP-086 | ADD | section 9 (sources added at the check) | FOUND | EXACT | AGREES | CONFIRMED | AU2 check D.2, D.3 and F.5; RESOLUTION 6 (AU2), 8.6 (AU2C-IS-011, AU2C-IS-015 retired). Each source's records as check D.2 gives them, widened only where the check's own section A, F.1, F.3 or F.4 rows cite the source (AU2C-IS-002 in the latent bases; AU2C-IS-007 in D-06; AU2C-IS-012 in section 1.3; AU2C-IS-014 in section 5 A13). OP L3982 (`leg=_LEG_EOD`, FIX-165h) opened. |
| AU2-OP-087 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | D-17, plan REV1 7.7: "AU2/START_LOG.md" -> "the part's start log"; nothing else changed (word diff, tools/plaincheck.py). |
| AU2-OP-088 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU2-OP-087 (the end-of-run table). |
| AU2-OP-089 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON.md" -> "the common brief"; nothing else changed. |
| AU2-OP-090 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief"; old is unique only within sections 1 to 9 (AC-001). |
| AU2-OP-091 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief"; nothing else changed. |
| AU2-OP-092 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU2.md" -> "the writer's brief"; nothing else changed. |
| AU2-OP-093 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU2):" -> "the writer's brief):"; nothing else changed. |
| AU2-OP-094 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU2" -> "the writer's brief"; nothing else changed. |
| AU3-OP-001 | MOVE | SB-02 | FOUND | DIFFERS | NONE | CORRECTED | AU3 check A SB-02; ANNEX A UPHELD (RESULT CHANGES TO MATCH with a recorded conflict); RESOLUTION 2.2, 8.6. The draft's n.3 block is removed and placed in n.4 by AU3-OP-002 (pair right, ID kept); the MOVE's "new" is empty and carries no marking: AC-004. |
| AU3-OP-002 | ADD | SB-02 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-02 (L21); ANNEX A UPHELD; RESOLUTION 2.2 (with the owner note AU3 H.4-1: A10 AS-01 pointer), 8.4, 8.6. Word diff against the draft block (AU3-OP-001 old): every draft word kept; heading and Result marked "(result changed at check: ...)" with draft wording; result field begins with MATCH; (d) "fails"; sources AU3C-IS-001, -005, -006, -007, -009, -010, -012, -017 added as the check lists them; Rama field and Q2 as RESOLUTION 2.2; block placed at the end of the n.4 table. Opened: forward_shadow_scoping_2026-07-24.md L17-19; effect_verification_contract_01aug2026.md L204-206; EM L11-13, L184-190 (L190 "exits thread CLOSED"); STM L118-120; OP L2201-2240, L810-825, L818-820; main.py L3061-3087, L2973, L3976; SYS L642; CO L11-13, L184-190; integrity_audit_2026.md L1266-1269. |
| AU3-OP-003 | ADD | SB-44 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check C proposed SB-44 (L261-313); ANNEX A ADOPTED: ISSUE, latent; RESOLUTION 4. Word diff: identical except "proposed" removed and "(added at check: AU3 check C, proposed SB-44; RESOLUTION 4)"; anchor kept before it (end of n.3). Spot-opened: data/live_feed.py L577-586; main.py L2964-2969; CS L57-61, L362-368; STM L65, L372-373, L405-413, L504-518, L580, L646-651, L802, L825. |
| AU3-OP-004 | ADD | SB-45 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check C proposed SB-45 (L316-370); ANNEX A ADOPTED: ISSUE, latent; RESOLUTION 4. Word diff: identical except "proposed" removed and the marker; anchor "## 4. MATCH records" kept. Spot-opened: data/live_feed.py L13, L36, L50, L89, L99, L110-111, L563-618, L602-618; SBM L65, L100, L103, L183-203, L221-229. |
| AU3-OP-005 | ADD | SB-46 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check C proposed SB-46 (L373-426); ANNEX A ADOPTED: MATCH with a recorded conflict (alternative ISSUE recorded); RESOLUTION 4, 8.4, 9.2. Word diff: identical except "proposed" removed and the marker; the check's C.4 missed-items table not carried; placed as an n.4 block before "## 5. Handoffs". Spot-opened: docs/SYSTEM_MAP.md L82-83 (25-Jul decision), docs/web_claude/00_source_documents/v2_design_spec.md L3, L9 (AU3C-IS-017 path per the check's D.2), docs/audit/tick_candle_dormancy_25jul2026.md L193-195. |
| AU3-OP-006 | CORRECT | SB-03 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-03; RESOLUTION 6 (AU3). SEM L150 `register_on_candle_close(self.on_1m_close)`, SYS L634 `structure_exit_enabled: false`, main.py L3944 opened. |
| AU3-OP-007 | ADD | SB-03 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-03; RESOLUTION 6 (AU3). PATHS.md L408 opened; AU3C-IS-005/007/008/009/010 named as the check names them. |
| AU3-OP-008 | CORRECT | SB-04 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-04 (subject note "(ISSUE)"; the MATCH part becomes an ISSUE part); RESOLUTION 6 (AU3). |
| AU3-OP-009 | CORRECT | SB-04 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-04; RESOLUTION 6 (AU3). EM L339-342 ("zero importers repo-wide (IA-P4-01b)"), L22-23; effect_verification_contract_01aug2026.md L204-206; integrity_audit_2026.md L1452-1453 (OQ-P4-2); SBM L13 opened. |
| AU3-OP-010 | CORRECT | SB-04 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-04 (Result "ISSUE"); RESOLUTION 6 (AU3). |
| AU3-OP-011 | CORRECT | SB-04 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-04 (KNOWN DEFECT for the token map: (d) holds; not given); RESOLUTION 6 (AU3). |
| AU3-OP-012 | CORRECT | SB-04 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-04 (Rama field) and H.4-3 (Q3 split); RESOLUTION 6 (AU3) ("Draft question Q3 split as AU3 H.4-3"). Not asked. |
| AU3-OP-013 | CORRECT | SB-06 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-06; RESOLUTION 6 (AU3) ("SB-06 gains an ISSUE part, P3-M02"). STM L518 (`int(...)` truncation) opened. |
| AU3-OP-014 | ADD | SB-06 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-06 (P3-M02 added); RESOLUTION 6 (AU3). STM L518 opened; the arithmetic example is the check's. |
| AU3-OP-015 | ADD | SB-07 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-07 (AU3C-IS-004); RESOLUTION 3.5, 6 (AU3). module_32_smart_tgt_manager.txt L81-82, L143 quotes verified; STM L25-26 (ST7 docstring), L65; docs/locked_decisions.yaml L2551-2552 (LF14 "In-memory candle history (deque, max 390)") opened. |
| AU3-OP-016 | ADD | SB-07 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-07 (failure part); RESOLUTION 6 (AU3). data/live_feed.py L416-424 (G6/LF7 "gap > 10 min" CRITICAL) opened. |
| AU3-OP-017 | CORRECT | SB-07 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-07 ((d) holds; (c) fails; not given); ANNEX A UPHELD; RESOLUTION 3.5, 6 (AU3) ("SB-07 ((d) contested -> holds; (c) fails, not given)"). module_32 L81-82, L143 opened. |
| AU3-OP-018 | ADD | SB-08 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-08 (2); RESOLUTION 6 (AU3). module_32 L171-174 (ST9 locks) and L317-318 (test list) quotes verified. |
| AU3-OP-019 | ADD | SB-08 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-08 (1) (AU3C-IS-015); RESOLUTION 6 (AU3). STM L210-213 docstring and L219 `shutdown(wait=False, cancel_futures=True)` opened. |
| AU3-OP-020 | CORRECT | SB-12 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-12 (1); RESOLUTION 6 (AU3). STM L870-873 (L872 `direction == "SHORT"`), L892-896 (INFO "startup check OK") opened. |
| AU3-OP-021 | ADD | SB-12 | FOUND | EXACT | DIFFERS | CORRECTED | AU3 check A SB-12 (2) (AU3C-IS-004); RESOLUTION 6 (AU3). module_32 L160-162 and L304-305 quotes verified; but the CRITICAL words "flagging for reconciler review" are at STM L879 (the call L876-880; the writer's draft has L877-L879), not "L878" as the check and the operation state: AC-008. |
| AU3-OP-022 | CORRECT | SB-12 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-12 ((c) split); RESOLUTION 3.5, 6 (AU3) ("SB-12 ((c) split)"). |
| AU3-OP-023 | CORRECT | SB-15 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-15 and G point 9; RESOLUTION 6 (AU3) ("SB-15 (owner: scripts/eod_cleanup.py is A12's, index L311)"). Master System Investigation Index (algocore_system) L311 (A12 `eod_cleanup.py`) and L224-228 (A19 testing) opened. |
| AU3-OP-024 | ADD | SB-16 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-16 (AU3C-IS-004); RESOLUTION 6 (AU3). module_32 L326-327 quote verified. |
| AU3-OP-025 | ADD | SB-16 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-16 (intended-against-actual part); RESOLUTION 6 (AU3). |
| AU3-OP-026 | ADD | SB-18 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-18 (consequences); RESOLUTION 6 (AU3). broker/slippage_engine.py L154-158, L168-172 (Decimal divide and quantize); STM L571-574, L470-478, L756-757, L827-828; ZA L1113 (`trigger_price > 0`) opened. |
| AU3-OP-027 | CORRECT | SB-18 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-18 (KNOWN DEFECT for the NaN tick: (a) fails, not given); RESOLUTION 6 (AU3). |
| AU3-OP-028 | CORRECT | SB-19 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-19 (Result "ISSUE with a MATCH part"); RESOLUTION 6 (AU3) ("SB-19 (gains a MATCH part)"). |
| AU3-OP-029 | ADD | SB-19 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-19; RESOLUTION 6 (AU3). module_32 L65-66 (ST3 "# from strategy.smart_tgt_trail_trigger_pct"), SCH L722-723, docs/locked_decisions.yaml L2624-2637 (S3), orders/cnc_gtt.py L10-11 quote opened. |
| AU3-OP-030 | CORRECT | SB-19 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-19 (MATCH part; ISSUE part for `smart_tgt_enabled`); RESOLUTION 6 (AU3). CL L1675-1679 (BL-7b) quote verified; SCH L722-723 opened. |
| AU3-OP-031 | CORRECT | SB-20 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-20; RESOLUTION 6 (AU3). CS L48, L63; main.py L2966-2967; data/live_feed.py L191, L353 (`MODE_LTP`), L299 (`raw.get("volume_traded")`) opened; SYSTEM_MAP L83 labelled HISTORICAL. |
| AU3-OP-032 | CORRECT | SB-24 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-24 (1); RESOLUTION 6 (AU3). BEM L248-252 (entry ± sl_pct/100 × distance) opened. |
| AU3-OP-033 | ADD | SB-24 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-24 (2) (P3-S056); RESOLUTION 6 (AU3). OP L2189; SCH L133 (`tgt_initial REAL NOT NULL`); BEM L128, L209, L214-217 opened. |
| AU3-OP-034 | CORRECT | SB-33 | FOUND | EXACT | DIFFERS | CORRECTED | AU3 check A SB-33 (L52); RESOLUTION 6 (AU3). OP L3404 (only non-test `subscribe` caller) and data/live_feed.py L173-192 agree; but the legacy records' "smart_tgt_state = 0 rows" is at docs/audit/trailing_stop_never_fired_2026-07-24.md L13 (not "AU3C-IS-006 L11") and the integrity audit's "`smart_tgt_state` 0 rows ever" at docs/audit/integrity_audit_2026.md L1262-1263 (not "L1268"): AC-009. |
| AU3-OP-035 | ADD | SB-33 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-33 (NaN price case of SB-44 added to the data shapes); RESOLUTION 4, 6 (AU3). |
| AU3-OP-036 | CORRECT | SB-36 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-36 (P3-M02 to the evidence); RESOLUTION 6 (AU3). STM L518 opened. |
| AU3-OP-037 | CORRECT | SB-36 | FOUND | EXACT | NONE | CONFIRMED | AU3 check A SB-36 (exclusion: the exact-multiple case is an ISSUE part of SB-06); RESOLUTION 6 (AU3). |
| AU3-OP-038 | CORRECT | SB-40 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check A SB-40 (AU3C-IS-018); RESOLUTION 6 (AU3). SBM L51; orders/price_math.py L123-124; SYS L206 (0.01, FIX-181 comment); CL L351, L374-379; main.py L2250, L3084 opened. |
| AU3-OP-039 | CORRECT | A-066 | FOUND | EXACT | NONE | CONFIRMED | AU3 check B A-066; RESOLUTION 2.2, 6 (AU3). Draft wording is the replaced part of old. |
| AU3-OP-040 | ADD | A-082 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check B A-082 (third EXTENDED part, P3-S056); RESOLUTION 6 (AU3). OP L2189; BEM L128, L209, L214-217 opened. |
| AU3-OP-041 | CORRECT | A-092 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check B A-092; RESOLUTION 6 (AU3). CL L1675-1679 opened. Draft wording is the replaced part of old. |
| AU3-OP-042 | ADD | E-011 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check B E-011; RESOLUTION 4 (SB-44, SB-46 adopted). STM L372-373 (loop, no `try`) opened. |
| AU3-OP-043 | ADD | E-012 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check B E-012; RESOLUTION 4, 6 (AU3). STM L404-413 opened. |
| AU3-OP-044 | ADD | E-016 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check B E-016; RESOLUTION 4. STM L500-518 (no NaN or infinity test; `int(...)` at L518) opened. |
| AU3-OP-045 | ADD | E-037 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check B E-037; RESOLUTION 4 (SB-45). SBM L96-100 (`with self._lock:` ... `_check_breaches()`) opened. |
| AU3-OP-046 | ADD | E-038 | FOUND | EXACT | NONE | CONFIRMED | AU3 check B E-038; RESOLUTION 4 (SB-45). |
| AU3-OP-047 | ADD | STUDY 5.1 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check B (G) STUDY 5.1; RESOLUTION 4 (SB-46). OP L3404 opened. |
| AU3-OP-048 | ADD | STUDY 5.2 | FOUND | EXACT | NONE | CONFIRMED | AU3 check B (G) STUDY 5.2; RESOLUTION 4 (SB-44). |
| AU3-OP-049 | ADD | STUDY 5.4 | FOUND | EXACT | NONE | CONFIRMED | AU3 check B (G) STUDY 5.4; RESOLUTION 4 (SB-45). |
| AU3-OP-050 | ADD | STUDY 5.8 | FOUND | EXACT | NONE | CONFIRMED | AU3 check B (G) STUDY 5.8; RESOLUTION 4 (SB-44, SB-45). |
| AU3-OP-051 | ADD | statements line | FOUND | EXACT | NONE | CONFIRMED | AU3 check B (G) statements row (123), check L241; RESOLUTION 4, 6 (AU3). The 16 statements and their coverage as the check gives them, "proposed" replaced by the adopted IDs. |
| AU3-OP-052 | ADD | section 1.3 (configuration by key) | FOUND | EXACT | AGREES | CONFIRMED | AU3 check D.1 row "Configuration by key" (AU3C-IS-013, -014, -018); RESOLUTION 6 (AU3). STM L58 (import of core.effect_telemetry), L596 (`modify_order`); EM L188, L190, L22-23; OP L961; SYS L206; CL L351, L374-379; SBM L51 opened. |
| AU3-OP-053 | ADD | section 1.3 (documents) | FOUND | EXACT | NONE | CONFIRMED | AU3 check D.1 row "Documents and legacy technical records" and D.3; RESOLUTION 2.2, 6 (AU3). The source list equals the check's (AU3C-IS-001 to -011, -016, -017). |
| AU3-OP-054 | ADD | section 1.3 (comments and docstrings) | FOUND | EXACT | AGREES | CONFIRMED | AU3 check D.1 row "Comments and docstrings" (AU3C-IS-012, -015); RESOLUTION 6 (AU3). STM L118-120, L593-595, L210-213, L219 opened. |
| AU3-OP-055 | ADD | section 1.3 (tests) | FOUND | EXACT | AGREES | CONFIRMED | AU3 check D.1 row "Tests" (AU3C-IS-004 part); RESOLUTION 6 (AU3). module_32 L304-305, L317-318, L326-327 opened. |
| AU3-OP-056 | CORRECT | section 1.3 (Rama's recorded intent) | FOUND | EXACT | NONE | CONFIRMED | AU3 check D.1 row "Rama's recorded intent" and D.3; RESOLUTION 2.2, 6 (AU3). Legacy decisions labelled HISTORICAL accounts; nothing answered. |
| AU3-OP-057 | ADD | section 5, A01 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.1 row A01 ("If accepted: SB-45 ..., SB-46"), check L576; RESOLUTION 4 (adopted). main.py L2964-2969 opened. |
| AU3-OP-058 | ADD | section 5, A02 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.1 row A02 (L577) and G point 9; RESOLUTION 6 (AU3). SYS L206; CL L351, L374-379 opened; "index L66" is the Master System Investigation Index's A02 "Paths" line (opened; quote matches). |
| AU3-OP-059 | ADD | section 5, A05 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.1 row A05 (L580); RESOLUTION 4. data/live_feed.py L580 opened. |
| AU3-OP-060 | ADD | section 5, A10 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.1 row A10 (L583); RESOLUTION 4. |
| AU3-OP-061 | ADD | section 5, A12 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.1 row A12 (L584); RESOLUTION 6 (AU3). Index L311 opened (A12 `eod_cleanup.py`). |
| AU3-OP-062 | ADD | section 5, A13 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.1 row A13 (L585); RESOLUTION 4. |
| AU3-OP-063 | ADD | section 5, A14 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.1 row A14 (L586); RESOLUTION 4. |
| AU3-OP-064 | CORRECT | section 5, A15 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.1 row A15 (L587) and G point 9; RESOLUTION 6 (AU3). Index L183 (A15 paths include `core/effect_telemetry.py`) and L66 (A02 `config/`) opened. |
| AU3-OP-065 | CORRECT | section 5, A19 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.1 row A19 (L588: remove; "delete it or keep it"); RESOLUTION 6 (AU3). Index L311, L224-228 opened. The row kept with "none (...)" is within the check's option. |
| AU3-OP-066 | ADD | section 5, AU7 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.1 row AU7 (L589); RESOLUTION 4. |
| AU3-OP-067 | CORRECT | section 6 totals (6.1 heading) | FOUND | EXACT | NONE | CONFIRMED | BRIEF_AUDIT_ASSEMBLY section 5 item 3; RESOLUTION 13. 46 records SB-01 to SB-46 equal this checker's count (31/3/12). Names the assembler's script (section I). Draft wording is the replaced part of old. |
| AU3-OP-068 | CORRECT | section 6 totals (6.1 table) | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.2 row 6.1; RESOLUTION 2.2, 4, 13. ISSUE 19 + ISSUE with MATCH parts 12 = 31, UNKNOWN 3, MATCH 12 (SB-02, SB-34 to SB-43, SB-46), Total 46: equal this checker's count; PATHS.md L408 and CL L1675-1679 opened. Each draft wording is the replaced cell. |
| AU3-OP-069 | ADD | section 6 totals (6.1 UNKNOWN parts) | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.2 row 6.1; RESOLUTION 4, 13 (SB-44, SB-45 UNKNOWN parts as their blocks state). |
| AU3-OP-070 | CORRECT | section 6 totals (6.2 considered) | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.2 row 6.2; RESOLUTION 2.2, 3.5, 4, 13. 26 records; (d) contested 5, holds-with-(c)-fails 7, fails 2 (SB-02 out; SB-04 and SB-07 moved to "holds" as corrected); SB-44, SB-45 and SB-46 as their blocks state (this checker's scan of the KNOWN DEFECT fields). |
| AU3-OP-071 | CORRECT | section 6 totals (6.2 latent) | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.2 row 6.2; RESOLUTION 4, 13. 29 latent records equal this checker's scan of the assembled severity fields. |
| AU3-OP-072 | ADD | section 6 totals (6.2 none at the committed wiring) | FOUND | EXACT | NONE | CONFIRMED | AU3 check C proposed SB-46; ANNEX A ADOPTED; RESOLUTION 4, 13. The marker "added at check: AU3 check C, proposed SB-46; RESOLUTION 4, 13; recomputed at assembly" sits inside the parenthesis with the qualifier "under either reading"; anchor kept. |
| AU3-OP-073 | ADD | section 7, item 3 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.3 item 3; RESOLUTION 6 (AU3). |
| AU3-OP-074 | ADD | section 7, item 4 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.3 item 4; RESOLUTION 6 (AU3). |
| AU3-OP-075 | ADD | section 7, item 5 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.3 item 5 ("if accepted"); RESOLUTION 4 (SB-45 adopted). |
| AU3-OP-076 | CORRECT | section 8, Q2 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.4 Q2; RESOLUTION 2.2, 9.2 (Q2 confirmation only; not asked). |
| AU3-OP-077 | CORRECT | section 8, Q3 | FOUND | EXACT | NONE | CONFIRMED | AU3 check F.4 Q3 and H.4-3 (split into Q3a and Q3b); RESOLUTION 6 (AU3), 9.2. Not asked. |
| AU3-OP-078 | CORRECT | section 8, Q5 and the added SB-46 question | FOUND | EXACT | AGREES | CONFIRMED | AU3 check F.4 Q5; RESOLUTION 6 (AU3), 9.2 ("a confirmation question on SB-46 (whether the 25-Jul tick-feed decision was Rama's)"); Q6 marked "(corrected at resolution: RESOLUTION 9.2, question added)". CL L1675-1679 opened; docs/SYSTEM_MAP.md L82 opened ("THIS IS A DECISION"). Not asked. |
| AU3-OP-079 | ADD | section 9 (Rama's recorded intent) | FOUND | EXACT | NONE | CONFIRMED | AU3 check D.1 and D.3 (Rama's recorded intent); RESOLUTION 6 (AU3). |
| AU3-OP-080 | ADD | section 9, AU3-IS-032 | FOUND | EXACT | AGREES | CONFIRMED | AU3 check D.3 and F.5, AU3-IS-032; RESOLUTION 2.2, 6 (AU3). OP L961; STM L596; EM L22-23, L188; effect_verification_contract L204-206 opened. |
| AU3-OP-081 | ADD | section 9 (sources added at the check) | FOUND | EXACT | NONE | CONFIRMED | AU3 check D.2, D.3, D.4 and F.5; RESOLUTION 6 (AU3). The records named for AU3C-IS-001 to -019 equal the check's D.2 cells (AU3C-IS-004: SB-05, SB-07, SB-08, SB-12, SB-16, SB-38; "proposed" replaced by the adopted IDs; open points not listed as records). |
| AU3-OP-082 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "AU3/START_LOG.md" -> "the part's start log"; nothing else changed (tools/plaincheck.py). |
| AU3-OP-083 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "AU3/START_LOG.md" -> "the part's start log"; nothing else changed. |
| AU3-OP-084 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "briefs/BRIEF_AUDIT_COMMON.md" -> "the common brief"; nothing else changed. |
| AU3-OP-085 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "briefs/BRIEF_AU3.md" -> "the writer's brief"; nothing else changed. |
| AU3-OP-086 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief"; nothing else changed. |
| AU3-OP-087 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU3" -> "the writer's brief"; old unique only within sections 1 to 9 (AC-001). |
| AU4-OP-001 | MOVE | XF-20 | FOUND | DIFFERS | NONE | CORRECTED | AU4 check A XF-20 (AU4_CHECK L41); ANNEX A UPHELD (RESULT CHANGES TO MATCH, A11 side); RESOLUTION 2.3, 8.6. The draft's n.3 block (AU4 draft section 3) is removed and placed as a block in n.4 by AU4-OP-002 (anchor: the last MATCH row XF-59, draft L1585; pair right, ID kept); the MOVE's "new" is empty and carries no marking at the old place: AC-004. |
| AU4-OP-002 | ADD | XF-20 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-20; RESOLUTION 2.3, 8.6. Word diff against the moved draft block: only the heading's result note and the Result field change, each marked "(result changed at check: AU4 check A, XF-20; RESOLUTION 2.3 ...)" with the draft wording; Result begins with MATCH and carries the check's words (A04 MO-16, L1-049, AU4-IS-065); severity "no severity word" kept, as the check's "severity none"; anchor row XF-59 kept. Opened: MON L889-893 (L891-892 quote), L942-945 (L942 and L944 quotes), L979, L1079-1086 (L1079-1080 quote); OP L1937-1940; OM L148-152. |
| AU4-OP-003 | CORRECT | XF-09 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-09 (L30) field text verbatim; ANNEX A UPHELD (Depends on -> none); RESOLUTION 6 (AU4), 9.1. Draft wording equals old. OP L1775-1780 (fill-map lookup; "Not our trade" return) opened. |
| AU4-OP-004 | ADD | XF-22 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-22 (L43: add AU4-IS-068 and AU4C-IS-004 to "Intended behaviour and source"); ANNEX A UPHELD (contested on attribution); RESOLUTION 3.4. Anchor kept. MON L988 ("Update fill data with final values"), L992; ops_dashboard/backend/readers/db_reader.py L2465-2471 (the measured comment; states no intent for the row) opened. |
| AU4-OP-005 | ADD | XF-22 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-22 (add to "Evidence"); RESOLUTION 3.4. Anchor kept; MON L988 opened. |
| AU4-OP-006 | CORRECT | XF-22 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-22 and G point 1; RESOLUTION 3.4 (basis changes to attribution). The (d) sentence replaced by the check's two readings; "(a), (b), (c) hold as recorded" stays from the draft; Draft wording equals old. OM L149-150, MON L988-992, L1221-1225 (L1221-1223 quotes), L1322-1326 opened. |
| AU4-OP-007 | CORRECT | XF-26 | FOUND | DIFFERS | AGREES | CORRECTED | AU4 check A XF-26 (L47) changes (1) and (2); RESOLUTION 6 (AU4). Content as the check; OM L568-570 and L676-677 quotes verified (each spans two lines). The check's replacement reads "(the intended double-close guard, MATCH part)"; the operation writes "(the skip is the intended double-close guard, MATCH part)", keeping three draft words in the check's text: AC-010. |
| AU4-OP-008 | CORRECT | XF-35 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-35 (L56) replacement verbatim; RESOLUTION 6 (AU4). KS L1541 (the EXITING tuple), OP L3817-3825 (`_mark_trade_exiting`, L3824), SS L1600-1603 (`SET status = 'EXITING'`, L1602), SEM L351-356 opened. |
| AU4-OP-009 | CORRECT | XF-36 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-36 (L57: replace title); RESOLUTION 6 (AU4). Heading corrected, marked, draft wording kept, "(ISSUE, minor)" kept as the check says. OP L484-492 opened. |
| AU4-OP-010 | CORRECT | XF-36 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-36 ("Actual behaviour" and basis); RESOLUTION 6 (AU4). Text from the check row. Opened: OP L484-492; the eleven constructions L824-832, L1630-1638, L1655-1663, L2634-2642, L2786-2794, L3050-3058, L3071-3079, L3278-3286, L3708-3716, L3729-3737, L3977-3985 (none passes side, sl_price, tgt_price or intent); L2324, L2328, L2437, L2490. |
| AU4-OP-011 | ADD | XF-48 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check A XF-48 (L69) addition after "close nothing here", with the evidence lines the same check row states; ANNEX A UPHELD; RESOLUTION 5.7, 6 (AU4). Opened: orders/eod_squareoff.py L1336-1343 and L1686-1693 (INSERT leg 'EOD', status 'OPEN'), SS L1057-1077 (selects OPEN rows), OP L819-822 (EOD leg rehydrated), L2299, OM L105-109 (EOD_SQUAREOFF -> OWN_EOD). |
| AU4-OP-012 | ADD | XF-54 | FOUND | EXACT | AGREES | CONFIRMED | RESOLUTION 8.7 (design note, not a finding; XF-54 stays MATCH; noted beside XF-28 and A10 AS-09); AU4 check G point 6 (L532), note 5 (L611). Marked "(corrected at resolution: RESOLUTION 8.7)", the brief's form for a resolution change with no check row; anchor kept. OP L4568-4572 (`_resolve_adapter` docstring L4569); XF-28's route `self._om._store` (AU4 draft L1265-1266) confirmed. |
| AU4-OP-013 | ADD | XF-60 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check C proposed XF-60 (AU4_CHECK L259 onward); ANNEX A ADOPTED in AU4: ISSUE, latent (switch only); RESOLUTION 4, 7.2. Word diff against the proposal: identical except the heading's "proposed" removed with "(added at check: AU4 check C, proposed XF-60; RESOLUTION 4)" added, and the Severity field: strategy-set clause dropped per 7.2 (marked "(corrected at resolution: RESOLUTION 4, 7.2 ...)" with the proposal's wording kept) and the quote clause kept under a POINT FOR CLAUDE marker, which has AUDIT 15.4 row 1 and ledger CONFLICT rows AU4 XF-60 and RES 7.2 (section E). Placed after the last n.3 record (anchor, AU4 draft L1554, kept). Opened: SEM L179-185, L301-302, L317, L324-325, L328, L331-333, L346-347, L351-356, L365-368, L408-410, L413-418 ("never raises" L418), L436-438, L444-446, L456-458, L635-640, L644-645; PM L46-57, L141-145, L150-152; ZA L1741-1745, L1785-1787; SS L1207-1250 (OPEN, PARTIAL only); ORC L1500-1506, L1540-1545, L1553; config/system_config.yaml L474 (30). The text names the check's script path (section I). |
| AU4-OP-014 | ADD | XF-61 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check C proposed XF-61; ANNEX A ADOPTED (ISSUE; runtime part UNKNOWN); RESOLUTION 4. Word diff: identical except "proposed" removed, "(added at check: AU4 check C, proposed XF-61; RESOLUTION 4)" added and "BRIEF_AUDIT_COMMON" put as "the common brief" (plain words). Placed before "## 4. MATCH records" (anchor kept), i.e. in n.3. Opened: OP L2277-2282 (AU4-IS-046), L2386-2392, L2427-2428 (AU4-IS-051); OM L640-641, L673-674, L695-696, L705-707 ("read-back for caller (persisted truth)"), L756-761 (`get_trade`, `fetch_one`, no try). |
| AU4-OP-015 | CORRECT | A-103 | FOUND | EXACT | NONE | CONFIRMED | AU4 check B A-103 (AU4_CHECK L107) replacement verbatim; RESOLUTION 6 (AU4: slice lines 125 (117/8) UPHELD), 9.1. Draft wording equals old. |
| AU4-OP-016 | CORRECT | A-114 | FOUND | EXACT | NONE | CONFIRMED | AU4 check B A-114 (L118) replacement verbatim; RESOLUTION 2.3, 6 (AU4). |
| AU4-OP-017 | CORRECT | A-137 | FOUND | EXACT | NONE | CONFIRMED | AU4 check B A-137 (L141) disposition verbatim; RESOLUTION 6 (AU4). Draft wording is the replaced cell ("CONFIRMED"); the record cell "XF-36" kept. |
| AU4-OP-018 | CORRECT | section 2.1 count | FOUND | EXACT | NONE | CONFIRMED | AU4 check B A-137 (count sentence) and A-114; RESOLUTION 2.3, 6 (AU4). CONFIRMED 37 (8 to MATCH), EXTENDED 6 (1 to MATCH, A-114), NARROWED 0, CORRECTED 1 as the check states. |
| AU4-OP-019 | ADD | E-052 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check B E-052 (L204); RESOLUTION 4. The check's parenthesis verbatim with the row's result word "ISSUE" (the row's own form). SEM L328 (no try around the call), L331-347 opened. |
| AU4-OP-020 | ADD | E-055 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check B E-055 (L207); RESOLUTION 4. SEM L436-438 (outside the try at L444), L418 "never raises" opened. |
| AU4-OP-021 | ADD | FH-30 (close_trade: other exception) | FOUND | EXACT | AGREES | CONFIRMED | AU4 check B F FH-30 (L228); RESOLUTION 4. Check words with "; ISSUE"; OP L2386-2392 and OM L707 opened (as AU4-OP-014). |
| AU4-OP-022 | CORRECT | G statements line | FOUND | EXACT | AGREES | CONFIRMED | AU4 check B G line (L252) and F section 11 row (L513); RESOLUTION 6 (AU4), 10 item 2. Evidence file A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md L659-661 (quote at L659-660) and OP L484-492 opened. |
| AU4-OP-023 | CORRECT | H P7-S129, P7-S130, P7-S132 | FOUND | EXACT | NONE | CONFIRMED | AU4 check B H P7 line (L253: drop XF-09, three records); RESOLUTION 6 (AU4), 9.1. The reason clause is the check's XF-09 row (L30). |
| AU4-OP-024 | ADD | section 1.3 (documentation) | FOUND | EXACT | AGREES | CONFIRMED | AU4 check D documentation row (L372); RESOLUTION 6 (AU4). docs/closure_source_contract.md L41-48 (the value table), OM L101 and L627 (both name the contract) opened. |
| AU4-OP-025 | ADD | section 1.3 (comments and docstrings) | FOUND | EXACT | AGREES | CONFIRMED | AU4 check D comments row (L373) and rows AU4C-IS-001 to -005 (L384-388); RESOLUTION 6 (AU4). Opened: core/effect_telemetry.py L14-15, L24-26; orders/eod_squareoff.py L11-13, L37; db_reader.py L2465-2471; alerts/delivery.py L5-6, L32-38 (all quotes found). |
| AU4-OP-026 | ADD | section 1.3 (names) | FOUND | EXACT | AGREES | CONFIRMED | AU4 check D names row (L374); RESOLUTION 4, 6 (AU4). The CRITICAL name at OP L2389 (L2386-2392) opened. |
| AU4-OP-027 | CORRECT | section 5, A04 | FOUND | EXACT | NONE | CONFIRMED | AU4 check F section 5 row A04 (L468); RESOLUTION 2.3. |
| AU4-OP-028 | ADD | section 5, A04 (XF-60) | FOUND | EXACT | AGREES | CONFIRMED | AU4 check F row A04 (if accepted; accepted by RESOLUTION 4). ZA L1785-1787 (`float(...)`, no finite test) and SEM L644-645 opened. |
| AU4-OP-029 | ADD | section 5, A09 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check F row A09 (L471, if accepted); RESOLUTION 4. PM L141-142 (documents ValueError only) and L48-56 (Decimal, quantize) opened. |
| AU4-OP-030 | CORRECT | section 5, A10 | FOUND | EXACT | NONE | CONFIRMED | AU4 check F row A10 (L472); RESOLUTION 6 (AU4). |
| AU4-OP-031 | ADD | section 5, A10 (XF-61) | FOUND | EXACT | NONE | CONFIRMED | AU4 check F row A10 (if XF-61 accepted); RESOLUTION 4. |
| AU4-OP-032 | CORRECT | section 5, A12 | FOUND | EXACT | NONE | CONFIRMED | AU4 check F row A12 (L473); RESOLUTION 6 (AU4), 9.1. |
| AU4-OP-033 | ADD | section 5, A12 (additions) | FOUND | EXACT | AGREES | CONFIRMED | AU4 check F row A12 additions; RESOLUTION 4, 5.7, 6 (AU4). The restart clause restates the check's XF-48 correction; facts as verified for AU4-OP-011 (eod_squareoff.py L1336-1343, L1686-1693; OP L819-822, L2299). |
| AU4-OP-034 | ADD | section 5, A14 | FOUND | EXACT | NONE | CONFIRMED | AU4 check F row A14 (L475, if accepted); RESOLUTION 4. |
| AU4-OP-035 | ADD | section 5, other A11 parts | FOUND | EXACT | NONE | CONFIRMED | AU4 check F row "Other A11 parts" (L478); RESOLUTION 4, 12 item 2 (AU7 -> XF-60). |
| AU4-OP-036 | CORRECT | section 6 totals (records) | FOUND | EXACT | NONE | CONFIRMED | BRIEF_AUDIT_ASSEMBLY section 5 item 3; RESOLUTION 13. 61 records XF-01 to XF-61 equal this checker's count (37/2/22). Names the assembler's script (section I). |
| AU4-OP-037 | CORRECT | section 6 totals (table) | FOUND | EXACT | NONE | CONFIRMED | AU4 check F section 6; RESOLUTION 2.3, 4, 13. ISSUE 37, UNKNOWN 2, MATCH 22 equal this checker's count; MATCH-part list without XF-20 (12) and UNKNOWN-part list with XF-60, XF-61 (10) agree with the blocks. Each draft wording is the replaced cell. |
| AU4-OP-038 | CORRECT | section 6 totals (KNOWN DEFECT) | FOUND | EXACT | NONE | CONFIRMED | AU4 check F section 6; RESOLUTION 3.4, 4, 13. Contested 1 (XF-22, attribution), considered-not-given 14 (XF-60, XF-61 "(c) not established", as their blocks state), not considered 22 (37 - 1 - 14). The draft wording joins the replaced fragments with "...", every draft word kept in "new". |
| AU4-OP-039 | CORRECT | section 6 totals (severity) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4, 7.2, 13. 22 latent records equal this checker's scan of the severity fields (XF-61's "no 'latent' word" excluded). |
| AU4-OP-040 | CORRECT | section 6 totals (not minor and no severity word) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 2.3, 4, 13. XF-61 "not minor" as its block; no severity word: XF-20 (now MATCH), XF-37, XF-38. |
| AU4-OP-041 | CORRECT | section 6 totals (kinds A) | FOUND | EXACT | NONE | CONFIRMED | AU4 check B A-137 (count) and F kinds table; RESOLUTION 6 (AU4), 13. 44 = CONFIRMED 37 + EXTENDED 6 + CORRECTED 1, as AU4-OP-018. |
| AU4-OP-042 | ADD | section 7, rows 12 and 13 | FOUND | EXACT | NONE | CONFIRMED | AU4 check F row "7 Could not establish" (AU4_CHECK L508: if accepted, add the two questions); RESOLUTION 4. The questions are the check's; the "why" cells restate the check's "a runtime, broker or intent fact the code cannot decide" in the table's form. The check's optional "Point 1 may cite AU4C-IS-004" is not a required change. |
| AU4-OP-043 | CORRECT | section 9, AU4-IS-037 | FOUND | EXACT | AGREES | CONFIRMED | AU4 check D correction 3 (L397) verbatim; RESOLUTION 6 (AU4). KS L1600-1603 (docstring, M-C8 comment) and L1642-1648 opened: the quoted words are at L1642 and L1645-1646. |
| AU4-OP-044 | CORRECT | section 9, AU4-IS-043 | FOUND | EXACT | NONE | CONFIRMED | AU4 check D correction 1 (L392-394) verbatim; RESOLUTION 6 (AU4). Draft wording is the replaced cell. |
| AU4-OP-045 | ADD | section 9, AU4-IS-068 | FOUND | EXACT | NONE | CONFIRMED | AU4 check D correction 2 (L395); RESOLUTION 3.4, 6 (AU4). |
| AU4-OP-046 | ADD | section 9 (sources added at the check) | FOUND | EXACT | NONE | CONFIRMED | AU4 check D rows AU4C-IS-001 to -006 (L384-389), correction 4 (L398), F section 9 row; RESOLUTION 6 (AU4). Each source listed with the records its check row names (AU4C-IS-006 names XF-31, XF-58 and XF-48). |
| AU4-OP-047 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "AU4/START_LOG.md" -> "the part's start log"; only the working reference changes. |
| AU4-OP-048 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "briefs/BRIEF_AUDIT_COMMON.md" -> "the common brief". |
| AU4-OP-049 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "briefs/BRIEF_AU4.md" -> "the writer's brief". |
| AU4-OP-050 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief" (section 6 reference kept). |
| AU4-OP-051 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief" (section 5 reference kept). |
| AU4-OP-052 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief". |
| AU4-OP-053 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "PROGRESS_LOG" -> "the part's progress log". |
| AU4-OP-054 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "PROGRESS_LOG" -> "the part's progress log". |
| AU4-OP-055 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | Absolute machine path "/home/user/a11_audit_fieldwork" -> "the fieldwork root folder". |
| AU4-OP-056 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "(AU4/tools/ not created)" -> "(no tools folder of the part was created)": the working folder name put in plain words, the statement unchanged. |
| AU5-OP-001 | CORRECT | GT-01 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-01 (AU5_CHECK L24) line changes; ANNEX A UPHELD; RESOLUTION 6 (AU5). PM L248-249 (SELL formula, mode "down"), L52-57 (ROUND_FLOOR L53, quantize L56; L58 blank) opened. |
| AU5-OP-002 | CORRECT | GT-01 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-01 ("PM L243-244" -> L244-245); RESOLUTION 6 (AU5). PM L244-245 (ValueError for a non-positive trigger) opened. |
| AU5-OP-003 | CORRECT | GT-06 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-06 (L29) KNOWN DEFECT conditions added; RESOLUTION 3.5, 6 (AU5). The draft's (b) wording "(..., not certain)" kept, the check's (a), (c), (d) added. CG L123-124, L140-141; CGM L336-340, L355-357 opened. |
| AU5-OP-004 | CORRECT | GT-06 | FOUND | EXACT | NONE | CONFIRMED | AU5 check A GT-06 and G point 2 (part (4) only); F.6; RESOLUTION 8.1 (rule wording), 9.1 (GT-06 among "the rest audit facts it names"). Marked "(corrected at resolution: ...)", draft wording equals old. |
| AU5-OP-005 | ADD | GT-08 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-08 change (1) (L31), C-M2; RESOLUTION 6 (AU5: H-2, "A12's side is a pointer, no owner assigned"). The check's "scope note H-2" put as the RESOLUTION's "no owner assigned". Opened: ORC L4434-4436, L4458-4463 (comment L4458-4459, `mark_needs_tgt_retry`), L975-981 with L864-869 (`delivery_trade_ids` from `get_active_gtt_states`, SS L2379-2382, ACTIVE only); orders/tgt_retry_manager.py L313. |
| AU5-OP-006 | CORRECT | GT-08 | FOUND | EXACT | NONE | CONFIRMED | AU5 check A GT-08 change (3); ANNEX A UPHELD; RESOLUTION 6 (AU5: GT-08 latent for the exit-retry reach only). |
| AU5-OP-007 | CORRECT | GT-08 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-08 change (2), G point 2, F.6; RESOLUTION 8.1, 9.1 (the exit-retry part of GT-08 turns on P7-S130). FEE L146-151 (DELIVERY gate on `place_deferred_exits`) opened. |
| AU5-OP-008 | ADD | GT-09 | FOUND | DIFFERS | AGREES | CORRECTED | AU5 check A GT-09 changes (1), (2) (L32), D.2 AU5C-IS-001 and AU5C-IS-013 (L340); RESOLUTION 6 (AU5). Opened: CGM L24-25, L366-374, L383-391, L435-436; tests/unit/test_paper_carry_blind_spot.py L127-130 (all quotes found). The check reads "book a P&L, release capital and mark the row CLEANED"; the operation writes "release the reservation" (closer to CGM L373 "releases the delivery reservation", but not the check's words): AC-010. |
| AU5-OP-009 | ADD | GT-09 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-09 change (3), C-M3; RESOLUTION 6 (AU5). CGM L336-357 (the sweep: a row not ACTIVE, GTT still live, deleted as orphan) and L453-458 (holdings summed) opened. |
| AU5-OP-010 | CORRECT | GT-09 | FOUND | EXACT | NONE | CONFIRMED | AU5 check A GT-09 change (2), last sentence ((d) "not reached" notes AU5C-IS-001); RESOLUTION 6 (AU5). |
| AU5-OP-011 | CORRECT | GT-10 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-10 change (1) (L33); RESOLUTION 6 (AU5). CGM L491 (`held = int(held_qty.get(symbol, 0))`), L492 blank, opened. |
| AU5-OP-012 | ADD | GT-10 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-10 change (2), C-M3; RESOLUTION 6 (AU5). CGM L515, L519, L531, L541 (rung tests and the "noop" return) opened. |
| AU5-OP-013 | CORRECT | GT-10 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-10 change (3); RESOLUTION 6 (AU5). CGM L95-99 ("benign human GTTs that match the 0-trades case"), L318-319, L341-342 opened. |
| AU5-OP-014 | ADD | GT-18 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-18 (L41: L646 latch "itself unguarded inside the except"; "if it raises, also ends the pass (GT-25)"); ANNEX A "other precisions UPHELD"; RESOLUTION 3.3, 6 (AU5). CGM L623-650 (status L631, latch L646 inside the except) opened. |
| AU5-OP-015 | ADD | GT-18 | FOUND | EXACT | AGREES | CONFIRMED | RESOLUTION 3.3 (REV1 chain; KNOWN DEFECT stays contested; AU5C-IS-004 weighed for reading 2, not decisive), 8.4; ANNEX A "NOT UPHELD for the KNOWN DEFECT change". The text follows 3.3 point by point and keeps "Contested; none given." Opened: docs/audit/wave7_triage_21jul2026.md L1-3, L55, L60; CGM L623-650 (L631 status before the place, L646 latch), L159, L185-191; SS L2379-2382; ORC L827-833, L860-863, L864-869, L882-888, L1194. |
| AU5-OP-016 | CORRECT | GT-22 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-22 (L45) conditions added; RESOLUTION 3.5, 6 (AU5). Draft's (b) wording kept. SS L2395-2396 (the setter docstring naming the transitions) opened. |
| AU5-OP-017 | POINTER | GT-22 | FOUND | EXACT | AGREES | CONFIRMED | RESOLUTION 4 (LC-25: "GT-22 gains a pointer to it"), 8.5 (shared facts, not a finding), 12 item 2. Names the real record LC-25 (AUDIT 11.3, adopted from AU7 check C). SS L2428-2436 (`AND status IN ('OPEN', 'PARTIAL')`) opened. |
| AU5-OP-018 | CORRECT | GT-23 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-23 change (1) (L46); RESOLUTION 6 (AU5). CGM L214-220 (the more-than-one-candidate branch) opened. |
| AU5-OP-019 | CORRECT | GT-23 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-23 change (2); RESOLUTION 6 (AU5). The check's text, then the draft's consequence kept for the cache-miss case. Opened: CG L140-141 (cache write) before L145-149 (`_persist_state`); main.py L3039 (`hydrate_from_store`), L3880 (`reconcile_once`); ZA L789-791 (`int(gtt_id)` in the modify). |
| AU5-OP-020 | CORRECT | GT-23 | FOUND | EXACT | NONE | CONFIRMED | AU5 check A GT-23 change (3); RESOLUTION 6 (AU5). |
| AU5-OP-021 | CORRECT | GT-23 | FOUND | EXACT | NONE | CONFIRMED | AU5 check A GT-23 (latent basis) verbatim; RESOLUTION 6 (AU5: "GT-23 (latent basis narrowed) UPHELD"). |
| AU5-OP-022 | CORRECT | GT-23 | FOUND | EXACT | NONE | CONFIRMED | AU5 check A GT-23 (audit-of-facts mark), G point 2, F.6; RESOLUTION 8.1 (rule wording), 9.1. |
| AU5-OP-023 | CORRECT | GT-25 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-25 (L48) conditions added; RESOLUTION 3.5, 6 (AU5). Draft's (b) wording kept. ORC L438-439, L688-689, L706-707 (the callers' except clauses, ERROR) opened. |
| AU5-OP-024 | CORRECT | GT-02 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check G point 2 (L605: exit-retry half; fill-path half OP L2909-2945 stands without it), F.6; RESOLUTION 8.1, 9.1 (exit-retry part turns on P7-S130). OP L2909-2912, L2943-2945 opened. |
| AU5-OP-025 | NOTE | GT-03 | FOUND | EXACT | AGREES | CONFIRMED | RESOLUTION 8.1, 9.1 (GT-03 under P7-S129, kind not stated); AU5 check G point 2 (L604). Field carried as the writer wrote it with the POINT FOR CLAUDE marker; AUDIT 15.4 row 2 and ledger row AU5 GT-03 (CONFLICT) exist (section E). OP L2951 and L3652 (`is_gtt` branches) opened; OP L3128-3326 holds no GTT or DELIVERY test (intent passed through only). |
| AU5-OP-026 | CORRECT | GT-04 | FOUND | EXACT | NONE | CONFIRMED | AU5 check G point 2 (L606: insert-failure route only), F.6; RESOLUTION 8.1, 9.1 (audit of facts). |
| AU5-OP-027 | CORRECT | GT-28 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-28 (L51) line changes; RESOLUTION 6 (AU5). scripts/t2_cnc_gtt_realtest.py L566-592 opened with line numbers: `_build_live_adapter` L568, offsets L570-571 (L567 blank). |
| AU5-OP-028 | CORRECT | GT-28 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-28; RESOLUTION 6 (AU5). Same script: import L583, store L584, constructor L586-591. |
| AU5-OP-029 | CORRECT | GT-32 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-32 (L55); RESOLUTION 6 (AU5). OP L649 (comment), L650 (`self._pending_exit_retry`) opened. |
| AU5-OP-030 | CORRECT | GT-32 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-32 (the exit-retry half only), G point 2, F.6; RESOLUTION 8.1, 9.1. CG L166-187 (`hydrate_from_store`) opened. |
| AU5-OP-031 | ADD | GT-51 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check C.1 proposed GT-51; ANNEX A ADOPTED (ISSUE with a MATCH part, latent; Y4 scope as INTERPRETATION); RESOLUTION 4, 5.2, 8.1, 9.1. Word diff: identical except "proposed" removed with "(added at check: ...)", the 5.2 scope reading added as INTERPRETATION with the other reading named, Depends on in rule 8.1 form, "BRIEF_AU5" -> "the writer's brief", Rama field qualified, each change marked "(corrected at resolution: RESOLUTION 5.2 ...)" with draft wording (abbreviated with "..." for the replaced fragments). Placed before "## 4 MATCH records" (n.3). Opened: CGM L24-26, L164-177, L436-445; ORC L335, L682-687, L691-707 (call L705, except L706-707, quote L695-696), L833, L864-870; docs/audit/integrity_audit_2026.md L1302-1303; docs/SYSTEM_MAP.md L1388. |
| AU5-OP-032 | CORRECT | GT-33 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-33 (L56) line change; RESOLUTION 6 (AU5). CG L71-72 (comment), L73 (code) opened. |
| AU5-OP-033 | CORRECT | GT-33 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-33 ("CG L8-12" -> L9-12); RESOLUTION 6 (AU5). CG L8 blank, L9-12 "Phase 1 scope" opened. |
| AU5-OP-034 | CORRECT | GT-33 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-33 and G point 7; RESOLUTION 6 (AU5). Opened: config/system_config.yaml L151-154; core/config_loader.py L2031-2036; ZA L722-725 ("SLICE2.5-P2 (R2 guard split)"); PATHS.md L351 ("**P2 guard split:**"); docs/SYSTEM_MAP.md L1388 ("STEP 1.5 (R2 guard split)"); CG L2 and CGM L2 (both 25-Jun-2026). |
| AU5-OP-035 | CORRECT | GT-35 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check A GT-35 (L58) wording verbatim with its reasons; RESOLUTION 6 (AU5). Opened: PM L236, L238, L250-251; FEE L152; ZA L694, L718; core/schema.sql L1223. |
| AU5-OP-036 | CORRECT | GT-43 | FOUND | EXACT | AGREES | CONFIRMED | ANNEX A ACCEPTED (CONFIRMED); the field change is RESOLUTION 8.1 (rule wording) and 9.1 (GT-43 audits facts P7-S130 names), with AU5 check G point 2; marked "(corrected at resolution: ...)". CGM L339-346 ("unknown_gtt_left_alone") opened. |
| AU5-OP-037 | CORRECT | GT-47 | FOUND | EXACT | NONE | CONFIRMED | As AU5-OP-036 for GT-47 (RESOLUTION 8.1, 9.1). |
| AU5-OP-038 | POINTER | GT-48 | FOUND | EXACT | DIFFERS | CORRECTED | AU5 check C.2 C-M1 (L285-295) verbatim; RESOLUTION 6 (AU5: "C-M1 adds the pointer line in GT-48"), 12 item 2. Each reader range opened and holds its key (main.py L2406, L2695-2698, L2697-2701, L3161-3179, L3190-3211; core/config_auditor.py L192-201, L271-296, L300-313; signals/signal_processor.py L959-963; strategies/control.py L76-116; strategies/loader.py L134-149); but the A5 BLOCK's "exit 3" (`return 3`) is main.py L3465, outside the cited L3458-3464: AC-011. |
| AU5-OP-039 | CORRECT | section 1.3 (comments and docstrings row) | FOUND | EXACT | AGREES | CONFIRMED | AU5 check D.3 (CG L71-73 -> L71-72); RESOLUTION 6 (AU5). CG L71-72, L111-112 opened. |
| AU5-OP-040 | CORRECT | A-138 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B A-138 (L95) line change; RESOLUTION 6 (AU5). CG L71-73 opened. |
| AU5-OP-041 | CORRECT | A-141 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B A-141 (AU5_CHECK L98); RESOLUTION 6 (AU5). Opened: PM L236, L238, L250-251; ZA L694, L718; FEE L152; core/schema.sql L1223. |
| AU5-OP-042 | CORRECT | A-142 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B A-142 (L99) replacement, with the evidence lines the same row gives; C-M4; RESOLUTION 6 (AU5). Opened: PM L244-247, L252 (ValueErrors); ZA L739 (`self._rl.acquire`); broker/rate_limiter.py L191, L215 (`raise BrokerRateLimitError(`); core/exceptions.py L243 (`class BrokerRateLimitError(BrokerError)`). |
| AU5-OP-043 | CORRECT | A-148 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B A-148 (L105) changes (1), (2); RESOLUTION 6 (AU5). ORC L4434-4463, L975-981 (with L864-869), TRM L313 opened (as AU5-OP-005). |
| AU5-OP-044 | CORRECT | A-149 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B A-149 (L106); RESOLUTION 6 (AU5). CGM L519-533 (rungs 4 and 5), L336-357, L24-25, L435-436, L366-374, L383-391 opened. |
| AU5-OP-045 | CORRECT | A-163 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B A-163 (L120); RESOLUTION 6 (AU5). main.py L3039, L3880; CG L140-141, L145-149 opened. |
| AU5-OP-046 | CORRECT | A-167 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B A-167 (as A-138); RESOLUTION 6 (AU5). CG L71-72 opened. |
| AU5-OP-047 | CORRECT | B-016 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check B B-016 (L129) and E B-016 (L373, which keeps the failed-boot-hydration route and adds main.py L3039 before L3880 and CG L140-141 before L145-149); RESOLUTION 6 (AU5). Lines opened as AU5-OP-045. |
| AU5-OP-048 | ADD | section 5 (A12 row) | FOUND | EXACT | AGREES | CONFIRMED | AU5 check F.1 row A12 (L420) additions (1), (2); RESOLUTION 6 (AU5: H-2 "no owner assigned"). Opened: ORC L4453-4463 (the `needs_tgt_retry` flag and G5b comment at L4458-4463), L975-981, L691-707, L833; TRM L313; CGM L173-177. |
| AU5-OP-049 | CORRECT | section 5 (AU7 row) | FOUND | EXACT | NONE | CONFIRMED | AU5 check F.1 row AU7 (L428); RESOLUTION 6 (AU5). |
| AU5-OP-050 | CORRECT | section 6 totals (records) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4, 13. 51 records GT-01 to GT-51 equal this checker's count (27/6/18). Names the assembler's script (section I). |
| AU5-OP-051 | CORRECT | section 6 totals (table, ISSUE rows) | FOUND | EXACT | NONE | CONFIRMED | AU5 check F.2; RESOLUTION 4, 13. ISSUE 27 and "with MATCH parts" 16 (GT-51 added: "ISSUE, with a MATCH part") equal this checker's count. |
| AU5-OP-052 | CORRECT | section 6 totals (KNOWN DEFECT contested) | FOUND | DIFFERS | NONE | CORRECTED | RESOLUTION 3.3 (GT-18 stays contested; the AU5 F.2 count change not upheld), 13. Content right (contested 2: GT-13, GT-18). Kind CORRECT, but "new" keeps old whole, adds a clause and says "draft wording unchanged" instead of "Draft wording: «...»": AC-007. |
| AU5-OP-053 | CORRECT | section 6 totals (KNOWN DEFECT not considered) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4, 13. 6 records with GT-51 ("KNOWN DEFECT not considered: (a) fails"), as its block states. |
| AU5-OP-054 | CORRECT | section 6 totals (severity) | FOUND | EXACT | NONE | CONFIRMED | AU5 check A GT-08, GT-23, F.2; RESOLUTION 4, 6 (AU5), 13. Latent 17 (with GT-51; GT-08 exit-retry reach only; GT-23 narrowed) and "not minor" in all 27 ISSUE records equal this checker's scan. |
| AU5-OP-055 | CORRECT | section 6 totals (OPEN FOR RAMA) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4, 8.1, 9.1, 13. 10 records (P7-S129 GT-03; P7-S130 nine with GT-51) equal RESOLUTION 9.1's AU5 list; the two kinds as 9.1 states; GT-03's kind under the POINT FOR CLAUDE (AUDIT 15.4 row 2). |
| AU5-OP-056 | ADD | section 7 (checker additions 12, 13) | FOUND | EXACT | NONE | CONFIRMED | AU5 check F.3 checker additions 12 and 13 (AU5_CHECK F.3 rows) verbatim ("proposed GT-51" as "GT-51"); RESOLUTION 4, 6 (AU5). Two "(added at check: ...)" markers; anchor (item 11) kept. |
| AU5-OP-057 | CORRECT | AU5-IS-016 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check F.5 AU5-IS-016 (L508) and D.3; RESOLUTION 6 (AU5). PM L236 ("BUY  leg (exits a SHORT) ...", two spaces as in the source) opened. |
| AU5-OP-058 | CORRECT | AU5-IS-058 | FOUND | EXACT | AGREES | CONFIRMED | AU5 check F.5 AU5-IS-058 (L512); RESOLUTION 3.3 (the triage weighed, not decisive, in place of D.3's "changes GT-18's KNOWN DEFECT consideration", which 3.3 does not uphold), 6 (AU5). CGM L459-482, L631, L646; wave7 triage L55, L60 opened. |
| AU5-OP-059 | ADD | section 9 (sources added at the check) | FOUND | EXACT | NONE | CONFIRMED | AU5 check D.2 rows AU5C-IS-001 to -014 (records as each row names them), D.3 (AU5-IS-027 scope), F.5; RESOLUTION 3.3 (AU5C-IS-004 weighed for reading 2), 5.2 (GT-51's scope reading as INTERPRETATION), 6 (AU5). |
| AU5-OP-060 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "AU5/START_LOG.md" -> "the part's start log" (start checks); the long "old" only makes the string unique; nothing else changes. |
| AU5-OP-061 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | As AU5-OP-060 (end checks). |
| AU5-OP-062 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief". |
| AU5-OP-063 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief" (section 4). |
| AU5-OP-064 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief" (section 6). |
| AU5-OP-065 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief" (section 5). |
| AU5-OP-066 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU5" -> "the writer's brief". |
| AU5-OP-067 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU5" -> "the writer's brief". |
| AU6-OP-001 | CORRECT | SH-01 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-01 (AU6_CHECK L22) and A.2 SH-01 (L103), D.3 effect note (L489: kickoff L15, earlier SH10 L371), D.4 AU6C-IS-016 (L495); RESOLUTION 6 (AU6). Opened: core/schema.sql L735-738, L743-763 (no CHECK), L761; ST L70, L114; full spec L18-19, L34, L228; SYS L505; CL L1142; kickoff_module_39.txt L15; modules_38_39_40_final.txt L267, L371, L377, L404: quotes exact. |
| AU6-OP-002 | CORRECT | SH-04 (Evidence) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-04 (L25), A.2 SH-04 (L104), D.3 item 2 (L466); RESOLUTION 6 (AU6). A11_SOURCE_FILE_INVENTORY L112 (`capital/fund_manager.py` "A09 (index L129)") opened. |
| AU6-OP-003 | CORRECT | SH-04 (Owner) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-04 (L25: Owner "A09 (FundManager's lock, capital/fund_manager.py; pointer only); A13 (the daily-loss kill sequence, pointer only)") verbatim; A.2 (L104); RESOLUTION 6 (AU6). Inventory L112 opened. |
| AU6-OP-004 | CORRECT | SH-06 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-06 (L28), D.3 item 1 (L464); RESOLUTION 6 (AU6). docs/audit/tick_candle_dormancy_25jul2026.md L146 ("This is worse than a silent no-op."), L286 ("worse than absent"), L292 ("no owner is defined for subscription") opened. |
| AU6-OP-005 | CORRECT | SH-09 (Result) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-09 (L31), D.2 AU6C-IS-002, D.3 item 6 (L475); RESOLUTION 6 (AU6). Basis as the check gives it ("BRIEF_AUDIT_COMMON" as "the common brief", D-17); result ISSUE with MATCH part unchanged. Full spec L119-126 (L123-126 the quoted lines), ST L779-780, L784-785 opened: quotes exact. |
| AU6-OP-006 | CORRECT | SH-10 (Actual path) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-10 (L32); RESOLUTION 6 (AU6). ST L245, L248-249, L543, L551, L608, L611-615, L481-513; data/live_feed.py L293-300 (floats), L576-586 (hollow-tick drop of None or 0.0) opened. |
| AU6-OP-007 | CORRECT | SH-11 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-11 (L34), D.3 item 3 (L468); RESOLUTION 6 (AU6). strategies/schema.py L90 (`sl_gap_buffer_pct: float = 0.0`) opened. |
| AU6-OP-008 | CORRECT | SH-12 (Area) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-12 (L35), D.3 item 2 (L466); RESOLUTION 6 (AU6). Inventory L116 (config/expected_managers.yaml "A02 (index L66)") and L129 (core/effect_telemetry.py "A15 (index L183)") opened. |
| AU6-OP-009 | CORRECT | SH-12 (Owner) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-12 (L35) Owner text verbatim; RESOLUTION 6 (AU6: config/expected_managers.yaml A02's by path). Inventory L116, L129 opened. |
| AU6-OP-010 | CORRECT | SH-13 (heading) | FOUND | EXACT | NONE | CONFIRMED | AU6 check A SH-13 (L36: "minor" not supported, "latent" kept); ANNEX A UPHELD; RESOLUTION 6 (AU6: SH-13 "minor" withdrawn). "(ISSUE, latent, minor)" to "(ISSUE, latent)"; the next line kept as context. |
| AU6-OP-011 | CORRECT | SH-13 (Severity) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-13 (L36); RESOLUTION 6 (AU6). The field now reads "latent (`enabled: true`); impact: ..." (AUDIT L9868) with the check's impact words and reasons. ST L263-265, L580; signals/signal_processor.py L1992-1997 (SHADOW_INNING_ACTIVE) opened. |
| AU6-OP-012 | CORRECT | SH-14 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-14 (L37); ANNEX A UPHELD; RESOLUTION 6 (AU6). ST L358-361 (inning 1 naive), L483 (`prev_inning.exit_ts or self._now()`), L553 (`now.isoformat()`) opened. |
| AU6-OP-013 | CORRECT | SH-15 (intent source, test asserts) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-15 change (1) (L38), D.3 item 4 (L470); ANNEX A UPHELD for the facts and the source; RESOLUTION 5.4, 6 (AU6). tests/unit/test_shadow_tracker.py L147 (`entry_actual: float = 2500.0`), L1032-1036 (L1035 the four alternatives) opened. |
| AU6-OP-014 | CORRECT | SH-15 (Result) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-15 change (2) (L38), H.4 point 2 (L723); ANNEX A (writer's ISSUE kept, second reading noted); RESOLUTION 5.4 (second reading noted, not adopted, as ChatGPT R6 6.2). Test L1032 quoted exactly. |
| AU6-OP-015 | CORRECT | SH-18 (KNOWN DEFECT) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A.2 SH-18 (L105, supersedes L42); ANNEX A addendum UPHELD as the check states it; RESOLUTION 3.5 (AU6 SH-18 added consideration), 6 (AU6). The check's replacement text verbatim, "the record's reading" rendered "the reading" inside the record itself. SR L139, broker/order_monitor.py L141, L143-144, core/schema.sql L1043 opened. |
| AU6-OP-016 | MOVE | SH-28 | FOUND | DIFFERS | NONE | CORRECTED | AU6 check A SH-28 (L54); ANNEX A UPHELD: RESULT CHANGES TO MATCH, A11 side; RESOLUTION 2.4, 8.6. The draft's n.3 block is removed and placed as a block in n.4 by AU6-OP-022 (pair right, ID kept); the MOVE's "new" is empty and carries no marking at the old place: AC-004. |
| AU6-OP-017 | CORRECT | SH-19 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-19 (L43: line reference and completeness note), D.3 item 3 (L468); RESOLUTION 6 (AU6). ops_dashboard/backend/readers/db_reader.py L1841-1845; SR L133 (`leg or _LEG_UNKNOWN`), L150, L177 (raw `leg`); core/schema.sql L1128 (nullable `leg TEXT`) opened. |
| AU6-OP-018 | ADD | SH-31 (code column) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A SH-31 (L58), G open point 8; ANNEX A UPHELD; RESOLUTION 6 (AU6: SH-31 plain MATCH). The FACT sentence the check puts in the code column; anchor kept; marker present. orders/eod_squareoff.py L358-362 ("treats as "recover""), ST L169-171 opened. |
| AU6-OP-019 | CORRECT | SH-31 (Result) | FOUND | EXACT | NONE | CONFIRMED | AU6 check A SH-31 (L58), F.2; RESOLUTION 6 (AU6: "SH-31 plain MATCH"). |
| AU6-OP-020 | CORRECT | SH-46 (Result) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A.2 SH-46 (L106, supersedes the CONFIRMED row), D.2 AU6C-IS-009, D.4; ANNEX A addendum UPHELD; RESOLUTION 6 (AU6: SH-46 "MATCH with a recorded conflict"). modules_38_39_40_final.txt L282-284, L331-333; kickoff_module_39.txt L7-11 (L11 quote); full spec L5-7, L83-85; ST L401-406, L604-609 opened: quotes exact. |
| AU6-OP-021 | CORRECT | SH-47 (Result) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check A.2 SH-47 (L107), D.2, D.4, H.4 point 2; ANNEX A addendum UPHELD; RESOLUTION 6 (AU6: SH-47 "MATCH with a recorded conflict"; second readings recorded as stated). modules_38_39_40_final.txt L299-301; full spec L5-7, L54, L106, L166-168; ST L150-152, L216, L256-257, L442, L527, L580, L632-638, L401-406 opened. |
| AU6-OP-022 | ADD | SH-28 (block in n.4) | FOUND | DIFFERS | AGREES | CORRECTED | AU6 check A SH-28 (L54); ANNEX A UPHELD: RESULT CHANGES TO MATCH, A11 side; RESOLUTION 2.4, 8.6. Word diff against the moved draft block: heading, Result and Severity marked "(result changed at check: ...)" with the draft wording; Result begins with MATCH; A03 Q-22 and OIR A03-37 stay A03's. The added paragraph omits the check's clause that A03 Q-22 "counts as "docstrings that describe a wiring that does not exist" only the `daily_symbol_stats` pair": AC-012. Opened: core/state_store.py L2912-2913; docs/report_data_contract.md L418-422; docs/phase_c_cutover_runbook.md L141-142; docs/SYSTEM_MAP.md L196; reports/daily_report.py L127; ST L30-31; A03 AUDIT (5537631) L2183-2196 (Q-22). |
| AU6-OP-023 | ADD | SH-57, SH-58, SH-59 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check C proposed SH-57 to SH-59 (AU6_CHECK L282-409); ANNEX A ADOPTED (SH-57 ISSUE, latent, thread proof 5.3; SH-58 ISSUE, runtime effect UNKNOWN; SH-59 ISSUE, latent); RESOLUTION 4 (table rows L161-163), 5.3. Word diff: identical except "proposed" removed, one "(added at check: ...)" per heading, "BRIEF_AUDIT_COMMON" as "the common brief", and four "(corrected at resolution: ...)" additions (SH-57 thread proof as 5.3 states it and "the delay's length is UNKNOWN / NOT ESTABLISHED"; SH-58 "no claim is made that an exit was delayed in production"; SH-59 "No production occurrence is claimed"); the check's "Other items examined" paragraph not carried (not records). Spot-opened: main.py L2964-2971, L3080; OP L3407-3409; data/live_feed.py L30-32, L142-147, L526-528, L594-596, L600-618; config/broker_limits.yaml L13-15; ST L599. |
| AU6-OP-024 | CORRECT | section 1.3 (documents row) | FOUND | EXACT | NONE | CONFIRMED | AU6 check D.3 item 7 (L477-478), F.8 item 6 (L637); RESOLUTION 6 (AU6). "(section I)" rendered "(records observations)" for the AUDIT. |
| AU6-OP-025 | CORRECT | section 1.3 (Rama row) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check D.3 item 8 (L479-480); RESOLUTION 6 (AU6). Decision Register (5537631) `grep -n -i` of "shadow", "slippage", "innings": five hits, L298, L576, L577, L618, L730. |
| AU6-OP-026 | CORRECT | A-183 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check B A-183 (L147) verbatim; RESOLUTION 6 (AU6: slice lines UPHELD). ST L263-265, L580; signals/signal_processor.py L1992-1997 opened. |
| AU6-OP-027 | CORRECT | A-197 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check B A-197 (L161) verbatim; RESOLUTION 2.4 ("R-04, A-197 and the AU6 totals follow"). Lines as opened for AU6-OP-022 (core/state_store.py L2912-2913, reports/daily_report.py L127, the three documents, ST L30-31). |
| AU6-OP-028 | CORRECT | B-113 (R-04, A11 side) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check B B-113 (L183) verbatim, with "and Open Issues Register A03-37" from check E row R-04 (L525: "Q-22's ISSUE and Open Issues Register A03-37 (Rama's OPEN answers) stay A03's"), which the reference names; RESOLUTION 2.4. reports/daily_report.py L127 opened. |
| AU6-OP-029 | CORRECT | E-096 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check B E-096 (L226); RESOLUTION 6 (AU6). ST L403 (`and 1 < self._max_innings`) opened. |
| AU6-OP-030 | CORRECT | E-099 | FOUND | EXACT | AGREES | CONFIRMED | AU6 check B E-099 (L229; SH-57 as the proposed record adopted); RESOLUTION 4, 6 (AU6). ST L606 (`and inning.inning_number < self._max_innings`) opened. |
| AU6-OP-031 | CORRECT | G statement range (2.6) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check B statement-range row (L257) verbatim, F.7 row 1 (L616), section I items I-1 and I-2 (L772-773); RESOLUTION 6 (AU6), 10. Evidence file (A11_SLIPPAGE_AND_SHADOW_RECORDS) L1198 and L1678 ("A13's", "A13 (capital)"); inventory L112; data/live_feed.py L293-300, L576-586 opened. "(pointers in section 11)" is the draft's own wording, kept. |
| AU6-OP-032 | ADD | section 5 (A02 row) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check F.1 A02 (L544); RESOLUTION 6 (AU6). Inventory L116 opened. Anchor kept; marker present. |
| AU6-OP-033 | ADD | section 5 (A09 row) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check F.1 A09 (L549); RESOLUTION 6 (AU6). capital/fund_manager.py L1261 (`with self._lock:`), L1361 (`self._on_loss_breach()`); inventory L112 opened. |
| AU6-OP-034 | ADD | section 5 (A13 row) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check F.1 A13 (L552, "row missing"); RESOLUTION 4 (SH-58 adopted), 6 (AU6). New table row placed after the A12 row (anchor kept); "proposed SH-58" as "SH-58". main.py L774 (`_on_daily_loss_breach`), L797 (`eod_instance.fire_now(`), L817; capital/kill_switch.py L1355 (`get_quote_raw`) opened. |
| AU6-OP-035 | CORRECT | section 5 (A15 row) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check F.1 A15 (L554) verbatim; RESOLUTION 6 (AU6). core/effect_telemetry.py L279-284, L293-300 (census log lines only) opened. |
| AU6-OP-036 | CORRECT | section 6 totals | FOUND | EXACT | NONE | CONFIRMED | AU6 check F.2 (L558-575), H.2 (L695-708: the later recompute, with SH-18's added consideration and the three proposals); RESOLUTION 2.4, 4, 6 (AU6), 13. Every figure equals H.2 "if Claude adopts the three proposed records" and this checker's count (section C: AU6 30/1/28, 59); each cell marked "(corrected at resolution: RESOLUTION ...; recomputed at assembly; draft wording: «...»)" with the replaced cell. Names the assembler's script (section I). |
| AU6-OP-037 | CORRECT | section 8, question 2 (SH-06) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check F.4 question 2 (L592), H.4 point 5 (L739-740); RESOLUTION 6 (AU6: "Draft question 2 (SH-06) narrowed as AU6 H.4-5 (not asked)"), 9.2. modules_38_39_40_final.txt L299-300 opened. |
| AU6-OP-038 | ADD | section 9 (sources added at the check) | FOUND | EXACT | AGREES | CONFIRMED | AU6 check D.2 (L442-461, records affected per row), D.4 (AU6C-IS-016 and the erratum "L83-85"), F.5 (L597-607, the three characterisation notes); RESOLUTION 6 (AU6). "proposed SH-57/58" as "SH-57/58". Full spec L83-85 opened (step 6). |
| AU6-OP-039 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "AU6/START_LOG.md" -> "the part's start log". |
| AU6-OP-040 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "AU6/PROGRESS_LOG.md" -> "the part's progress log". |
| AU6-OP-041 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "briefs/BRIEF_AUDIT_COMMON.md" -> "the common brief". |
| AU6-OP-042 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "briefs/BRIEF_AU6.md" -> "the writer's brief". |
| AU6-OP-043 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief" (section 4). |
| AU6-OP-044 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON" -> "the common brief" (section 5). |
| AU6-OP-045 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU6" -> "the writer's brief" (section 3). |
| AU6-OP-046 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU6" -> "the writer's brief" (section 1). |
| AU6-OP-047 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU6" -> "the writer's brief" (section 1, second place). |
| AU7-OP-001 | CORRECT | section 1.1 (process chronology) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 12 item 6 (W-2 belongs to the writer's first resume, 15:43 IST; W-3 stated; writer logs stay outside the AUDIT), 11 (Round 7: W-1, W-2, W-3; three stops, three controlled resumes). The new text states exactly these facts. "Draft wording" equals "old" with its line breaks joined and the log file name in plain words (D-17), as the PLAIN rule requires for the AUDIT text. |
| AU7-OP-002 | CORRECT | section 1.1 (code read, __main__) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check F.11 O-03, B.2 STUDY section 13 (2); RESOLUTION 6 (AU7). main.py L4285 (`if __name__ == "__main__":`) to L4293 opened. |
| AU7-OP-003 | CORRECT | section 1.3 (documents row) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check D correction 7 (L303: the quoted words run to L1077); RESOLUTION 6 (AU7). docs/SYSTEM_MAP.md L1075-1077 opened. |
| AU7-OP-004 | CORRECT | LC-01 (AU7-IS-001 lines) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-01 change (3) (L21), D correction 2; ANNEX A UPHELD; RESOLUTION 6 (AU7: "M-C8 line range"). KS L1526-1531 (M-C8 text), L1532 ("(every decision is re-derived ...") opened. |
| AU7-OP-005 | ADD | LC-01 (AU7-IS-003 stale) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-01 change (2) (L21), D correction 1, I-01; ANNEX A UPHELD; RESOLUTION 6 (AU7: "stale SEM-to-kill_switch cross-reference"). Anchor kept; marker present. KS L954-964 (KS9 docstring and `self._store.transaction()`), L1521-1557 (`_mark_trade_exiting`, M-C8 conditional); SEM L350 opened. |
| AU7-OP-006 | CORRECT | LC-01 (fix citations) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-01 change (1) (L21); ANNEX A UPHELD; RESOLUTION 6 (AU7). OP L3818, L3958 ("FIX-190 (Bug A)"), KS L1522 ("FIX-190"), SEM L350 (no fix), core/schema.sql L155 ("FIX-179 (v29)") opened. |
| AU7-OP-007 | CORRECT | LC-02 (OCO statement) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-02 (L22); ANNEX A UPHELD; RESOLUTION 6 (AU7: "OCO statement narrowed to the non-CO / reached LIMIT_TRIPLE path"). OP L4518-4528 (CO ENTRY cancel L4520-4523; SL/TGT test L4524-4526; terminal skip L4527-4528) opened. |
| AU7-OP-008 | CORRECT | LC-02 (SB-45 cross-reference) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (table L156: SB-45 ADOPTED, ISSUE, latent), 8.5; no check row (the draft's "proposed SB-45 (AU3 check; unresolved)" became stale on adoption); marked "(corrected at resolution: ...)" as BRIEF_AUDIT_ASSEMBLY section 3 provides. |
| AU7-OP-009 | ADD | LC-04 (KNOWN DEFECT (b)) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-04 (L24: add "(b) not reached ((a) fails)"); ANNEX A UPHELD; RESOLUTION 3.5 (LC-04 completed list), 6 (AU7). Anchor kept; marker present. |
| AU7-OP-010 | CORRECT | LC-05 (Issue category) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-05 change (1) (L25: primary category failure handling / weakness; AU7-IS-012 not an intent source for an ENTRY fill); ANNEX A UPHELD; RESOLUTION 5.6, 6 (AU7). |
| AU7-OP-011 | CORRECT | LC-05 (FP-41 overlap and evidence) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-05 change (3) (L25), H-1 (L500); RESOLUTION 4 (FP-41 row L152: not adopted, counted once in LC-05, its evidence added: route (b) OP L1810-1815, no log, SR L113), 5.6, 8.5, 8.6 (ID retired). OP L1810-1815 (pop; "Not our trade or already handled"), L1775-1780; SR L113 (`bus.subscribe(OrderFilled, ..., async_dispatch=True)`) opened. |
| AU7-OP-012 | CORRECT | LC-05 (Result) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-05 change (1) (L25), D AU7C-IS-008, AU7C-IS-009; ANNEX A UPHELD; RESOLUTION 5.6 (ISSUE basis (i) and (ii) as stated there). OP L1779 (comment), L2852-2853 (quote across the two lines), L790-794 (FH-37 docstring, cited only) opened. |
| AU7-OP-013 | CORRECT | LC-05 (Severity) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-05 change (2) (L25), G point 7 (L453: main.py L1575-1579); RESOLUTION 5.6 ("latent" only for the failed entry-cancel branch at shutdown; not minor). main.py L1575-1579 (SIGINT, SIGTERM handlers only) opened. |
| AU7-OP-014 | CORRECT | LC-05 (Cross-reference) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-05 change (3); RESOLUTION 4 (FP-41 not adopted), 5.6, 8.6 (ID retired), 12 item 2 (FP-16 -> LC-05). Marker "(corrected at resolution: AU7 check A, LC-05 (3); RESOLUTION ...)" names the check row as well; the change is the resolution's. |
| AU7-OP-015 | CORRECT | LC-06 (MATCH-part FACT) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-06 change (1) (L26), D AU7C-IS-004, AU7C-IS-013, H-6 (L505); ANNEX A UPHELD; RESOLUTION 5.8 (MAIN15 states the stop order; A01 C20 pointer). docs/web_claude/01_module_instructions/module_34_main.txt L299-317 (quotes exact); main.py L3947, L3960, L3961, L3976, L3977, L1753, L1758; A01 AUDIT (5537631) L298 (IC-55), L391 (C20) opened. |
| AU7-OP-016 | CORRECT | LC-06 (Result) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-06 change (2) (L26: "(b) not reached ((a) fails); (c) holds ..."), D AU7C-IS-004; ANNEX A UPHELD; RESOLUTION 3.5 (LC-06 completed list), 5.8 (ordering ISSUE on the weakness, not on an intended order). |
| AU7-OP-017 | CORRECT | LC-06 (Depends on) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A.2 LC-06 change (3) (L50), H-4 (L503); ANNEX A addendum UPHELD (P7-S130 clause-level mark); RESOLUTION 5.8, 8.1, 9.1 (LC-06: the queued-exit-retry clause for a DELIVERY trade). Nothing answered. STUDY (5537631) L973 (P7-S130 facts) opened. |
| AU7-OP-018 | ADD | LC-08 (relay channel) | FOUND | EXACT | AGREES | CONFIRMED | ANNEX A LC-08 ACCEPTED (CONFIRMED); the addition is the check's added fact (A row L28: "makes AU7-IS-019 wrong on the channel as well"), D AU7C-IS-011 and correction 3, H-7 (erratum: L5-8, quoted words L7-8), I-02; RESOLUTION 6 (AU7: "LC-08 (the watcher relays sentinel files by SMTP e-mail, not Telegram; ... H-7: L5-8, quoted words L7-8)"). scripts/alert_watcher.py L5-8 opened. |
| AU7-OP-019 | ADD | LC-10 (KNOWN DEFECT (d)) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-10 (L30: add "(d) not reached ((b) not established)"); ANNEX A UPHELD; RESOLUTION 3.5 (LC-10), 6 (AU7). Anchor kept; marker present. |
| AU7-OP-020 | CORRECT | LC-11 (FACT and MATCH part) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-11 (L31), D correction 5 (L299-301) and AU7C-IS-010 (L286), H-3 (L502); ANNEX A UPHELD (restart boundary, 5.7); RESOLUTION 5.7 (P7-S132 SQ1 not answered). OP L403-404, L818-832 (FH-37, cited only); orders/eod_squareoff.py L11-13, L37 (quotes exact), L1336-1343 (leg 'EOD', status 'OPEN'); ORC L3098 (leg "EOD"), L3339-3350 (`insert_order(... leg="SL" ...)`) opened. |
| AU7-OP-021 | CORRECT | LC-11 (Cross-reference) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-11 ("XF-48 as corrected by the AU4 check"), G point 1; RESOLUTION 5.7. |
| AU7-OP-022 | ADD | LC-11 (heading MATCH part) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-11; RESOLUTION 5.7 ("LC-11 and A-011 carry this boundary"). ", before a restart" inserted inside the parenthesis with its marker (AUDIT L11299); anchor kept. |
| AU7-OP-023 | CORRECT | LC-12 (Decimal step) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-12 change (1) (L32; its tool name given as "the checker" in plain words, D-17); ANNEX A UPHELD; RESOLUTION 6 (AU7: "with an infinite tick the division gives 0 and the InvalidOperation arises at the multiplication by Infinity, PM L56; with an infinite price it arises at `.quantize`"). orders/price_math.py L46-57 (L56 the quoted form); broker/slippage_engine.py L157, L161 (`_round_down_to_tick`) opened. |
| AU7-OP-024 | ADD | LC-12 (KNOWN DEFECT (d)) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-12 change (2) (L32: add "(d) not reached"); ANNEX A UPHELD; RESOLUTION 3.5 (LC-12), 6 (AU7). |
| AU7-OP-025 | CORRECT | LC-12 (SB-44 cross-reference) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (table L155: SB-44 ADOPTED, ISSUE, latent), 8.5; no check row (the draft's "unresolved" became stale on adoption); marked "(corrected at resolution: ...)". |
| AU7-OP-026 | POINTER | LC-13 (XF-60, SB-44) | FOUND | EXACT | AGREES | CONFIRMED | RESOLUTION 4 (table L158: XF-60 ADOPTED in AU4, SEM L434-439, PM L46-57; L155 SB-44), 8.5 (XF-60 with LC-13: shared facts, not a finding), 12 item 2 (AU7 -> XF-60). The pointer names a real record (AUDIT L7446, XF-60; SB-44 at L5524). SEM L430-445 (`if ltp and ltp > 0:` at L437, price helper before the try at L444); PM L46-57 opened. |
| AU7-OP-027 | POINTER | LC-13 (Cross-reference) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4, 8.5, 12 item 2; pointer to XF-60 (exists). |
| AU7-OP-028 | ADD | LC-14 (KNOWN DEFECT (d)) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-14 (L34: add "(d) not reached ((b) fails on the reached path, (c) fails on the unreached ones)"); ANNEX A UPHELD; RESOLUTION 3.5 (LC-14), 6 (AU7). |
| AU7-OP-029 | ADD | LC-15 (KNOWN DEFECT (b)) | FOUND | EXACT | NONE | CONFIRMED | AU7 check A LC-15 (add "(b) not reached ((a) fails for the OP routes)"); ANNEX A UPHELD; RESOLUTION 3.5 (LC-15), 6 (AU7). Anchor kept; marker present. |
| AU7-OP-030 | ADD | LC-25 (block) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check C proposed LC-25 (AU7_CHECK L195-244), H-2 (L501); ANNEX A ADOPTED (flagged, Q3: ISSUE; reach NOT ESTABLISHED; no severity word; no KNOWN DEFECT); RESOLUTION 4 (table L164), 8.3 ("(c) not established"), 9.2 (nothing asked on LC-25), 14 Q3 (ChatGPT: YES). Word diff: identical except "proposed" removed with the marker, "Section" as "the AU7 check, section", "BRIEF_AUDIT_COMMON" as "the common brief", and two "(corrected at resolution: ...)" sentences that state the RESOLUTION 4 row and 9.2 (route NOT ESTABLISHED, never a KNOWN DEFECT, flagged, placed in AU7, GT-22 pointer; no question). Opened: orders/cnc_gtt_monitor.py L544-558 (L552, L555, L556); core/state_store.py L2428-2436 (`AND status IN ('OPEN', 'PARTIAL')`), L1818; OM L661; KS L1748-1760 (CNC spared); SYS L634. |
| AU7-OP-031 | CORRECT | LC-17 (caller list) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check A LC-17 (L37); ANNEX A UPHELD with Claude's precision 7.1; RESOLUTION 7.1 (list completed; MATCH unchanged). `git grep -n get_open_orders` (non-test *.py, D-07 exclusions): main.py L3134, MON L122, orders/mis_autosquareoff.py L628, L999, ORC L4108; ORC L958, L985, L1992-1999 (`self._broker_orders_fn`) opened. |
| AU7-OP-032 | CORRECT | A-011 | FOUND | EXACT | NONE | CONFIRMED | AU7 check B A-011 (L73), C missed item 1; RESOLUTION 5.7 (LC-11 and A-011 carry the restart boundary). Code lines as opened for AU7-OP-020. |
| AU7-OP-033 | POINTER | A-015 | FOUND | EXACT | AGREES | CONFIRMED | RESOLUTION 4 (XF-60 row), 8.5, 12 item 2 (AU7 -> XF-60); pointer names a real record (AUDIT L7446). Description as RESOLUTION 4 states it (SEM L437, PM L56 opened for AU7-OP-026). |
| AU7-OP-034 | ADD | C-08 | FOUND | EXACT | NONE | CONFIRMED | AU7 check B C-08 (L117, form note: SH-28 MATCH on A11's side); RESOLUTION 2.4 (A03 Q-22 and OIR A03-37 stay A03's). Anchor kept; markers present. |
| AU7-OP-035 | CORRECT | C-18 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B C-18 (L127), G point 2; RESOLUTION 6 (AU7). Open Issues Register (5537631) A05-14 (heading L2359; Owner L2368: "A11 (the shadow tracker's use of `bid` and `ask`)", "A11 (the volume-dependent trail, switched off)") opened. |
| AU7-OP-036 | CORRECT | C-b1 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B C-b1 (L135); RESOLUTION 6 (AU7). Manifest REV2 L410 ("A09-10 (false match; not an A11 handoff)"); EV-HO L2598-2600 opened. |
| AU7-OP-037 | CORRECT | C-b2 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B C-b2 (L136); RESOLUTION 6 (AU7). Manifest L411; EV-HO L2601-2603 opened. |
| AU7-OP-038 | CORRECT | C-b3 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B C-b3 (L137); RESOLUTION 6 (AU7). Manifest L412; EV-HO L2604-2605 opened. |
| AU7-OP-039 | CORRECT | C-b4 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B C-b4 (L138); RESOLUTION 6 (AU7). Manifest L413; EV-HO L2606-2607 opened. |
| AU7-OP-040 | CORRECT | STUDY section 11 (2.6 row) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (SH-57 ADOPTED, ISSUE, latent), 5.3; no check row (stale "unresolved"); marked "(corrected at resolution: ...)". |
| AU7-OP-041 | ADD | 2.6.1 row 4 (STUDY section 10) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B STUDY section 10 change (2) (L161), C missed item 3, D AU7C-IS-006; RESOLUTION 6 (AU7). orders/cnc_gtt.py (CG) L71-72, L111-112 (quotes exact); SYS L155 (`delivery_enabled: true`) opened. Anchor kept; marker present. |
| AU7-OP-042 | CORRECT | 2.6.1 row 13 (STUDY section 10) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B STUDY section 10 change (1) (L161), C missed item 2, D AU7C-IS-005 and correction 6 (L302); RESOLUTION 6 (AU7). core/config_auditor.py L231-237 (`Severity.BLOCK` at L232); main.py L3428-3435 (comment), L3436-3443 (CRITICAL, `store.close()`, `return 3`); SYS L634 (`false`) opened. |
| AU7-OP-043 | ADD | 2.6.1 row 24 (STUDY section 10) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B STUDY section 10 change (3) (L161), C missed item 4; RESOLUTION 6 (AU7). core/market_windows.py L25-26 (09:15, 15:30); TRM L287-288; SYS L27 (`trading_hours:`) opened. |
| AU7-OP-044 | ADD | 2.6.1 row 24 (records) | FOUND | EXACT | NONE | CONFIRMED | AU7 check B STUDY section 10 change (3) ("add RQ-02 (AU2; CONFIRMED by the AU2 check) to its records"); RESOLUTION 6 (AU7). Anchor kept; marker present. |
| AU7-OP-045 | CORRECT | 2.6.2 row 2 | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (SH-57 ADOPTED), 5.3; no check row (stale "unresolved"); marked "(corrected at resolution: ...)". |
| AU7-OP-046 | CORRECT | 2.6.3 (restart table, ENTRY leg row) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (FP-41 not adopted; counted once in LC-05), 5.6, 8.6; marked "(corrected at resolution: ...)"; the trailing cell border kept as context. |
| AU7-OP-047 | CORRECT | 2.6.4 row 7 (STUDY section 13) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B.2 STUDY section 13 change (1) (L176, supersedes the main row's CONFIRMED), H-5 (L504); RESOLUTION 6 (AU7). orders/cnc_gtt_monitor.py L122-125, L173-177 (ERROR, `["adopt_deferred:broker_unavailable"]`, no alert), L436-445 (ERROR L441, WARNING alert L442-443); ORC L705 (result discarded) opened. |
| AU7-OP-048 | CORRECT | 2.6.4 row 7 (records) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (GT-51 ADOPTED), 5.2; no check row (stale "unresolved"); "ERROR-only deferral" as the B.2 row and GT-51 state it; marked "(corrected at resolution: ...)". |
| AU7-OP-049 | CORRECT | 2.6.4 row 12 (STUDY section 13) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check B.2 STUDY section 13 change (2) (L176), F.11 O-03; RESOLUTION 6 (AU7). main.py L4285 opened. |
| AU7-OP-050 | CORRECT | 2.6.5 A12 row | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (GT-51 ADOPTED), 5.2; marked "(corrected at resolution: ...)"; trailing cell border kept as context. |
| AU7-OP-051 | ADD | section 5 (A03 row) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check F.5 A03 (L355: "Proposed LC-25 adds A03's predicate as consumed (SS L2433)"); RESOLUTION 4 (LC-25 adopted). core/state_store.py L2433 (`AND status IN ('OPEN', 'PARTIAL')`) opened. |
| AU7-OP-052 | ADD | section 5 (A12 row) | FOUND | EXACT | NONE | CONFIRMED | AU7 check F.5 A12 (L364: LC-11's restart limit and, if adopted, LC-25); RESOLUTION 4 (LC-25 adopted), 5.7. Code facts as opened for AU7-OP-020 and AU7-OP-030. |
| AU7-OP-053 | ADD | section 5 (A13 row) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check F.5 A13 (note: A13's flatten excludes CNC trades, KS L1748-1760), F.12 item 3, D AU7C-IS-007; RESOLUTION 4 (LC-25 adopted). capital/kill_switch.py L1748-1760 opened. |
| AU7-OP-054 | ADD | section 5 (A14 row) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check F.5 A14 (note: e-mail, not Telegram), I-02, D AU7C-IS-011; RESOLUTION 6 (AU7). scripts/alert_watcher.py L5-8 opened. |
| AU7-OP-055 | CORRECT | section 6 totals (records to severity) | FOUND | EXACT | NONE | CONFIRMED | AU7 check F.6 (L376-391), H.1; RESOLUTION 4 (LC-25 adopted), 5.6, 6 (AU7), 13. Records 25 and ISSUE 17 (LC-01 to LC-16, LC-25) equal this checker's count (section C: AU7 17/0/8); each cell marked with its draft wording. Names the assembler's script (section I). |
| AU7-OP-056 | CORRECT | section 6 totals (KNOWN DEFECT considered) | FOUND | EXACT | NONE | CONFIRMED | AU7 check F.6 (15, "proposed LC-25 would add 1"), G point 6; RESOLUTION 3.5, 4, 13. 16 with LC-25 ("KNOWN DEFECT considered, not given" in its block). |
| AU7-OP-057 | CORRECT | section 6 totals (severity) | FOUND | EXACT | NONE | CONFIRMED | AU7 check F.6 severity row (CORRECTED: LC-05 basis), G point 7; RESOLUTION 5.6, 13. |
| AU7-OP-058 | ADD | section 6 totals (severity: LC-25) | FOUND | EXACT | NONE | CONFIRMED | RESOLUTION 4 (LC-25: no severity word), 13. Agrees with LC-25's own Severity field (AU7-OP-030: "no severity word ... (not minor)"). Anchor kept; marker present. |
| AU7-OP-059 | CORRECT | section 6 totals (OPEN FOR RAMA) | FOUND | EXACT | NONE | CONFIRMED | AU7 check F.6 (4 with LC-06), F.10, A.2 LC-06; RESOLUTION 5.8, 9.1 (AU7: LC-03, LC-06, LC-07, LC-11), 13. |
| AU7-OP-060 | CORRECT | section 6 totals (intent sources) | FOUND | EXACT | NONE | CONFIRMED | AU7 check F.6 (54 cited; 13 added, AU7C-IS-001 to -013), D; RESOLUTION 6 (AU7), 13. |
| AU7-OP-061 | ADD | section 7 (item 14, LC-25) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check F.7 (L395-399, addition for LC-25); RESOLUTION 4 (LC-25). KS L1748-1760; SYS L634 opened. New row placed after item 13 (anchor kept). |
| AU7-OP-062 | CORRECT | section 9, AU7-IS-001 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check D correction 2 (L292), F.9; RESOLUTION 6 (AU7). KS L1526-1532 opened (as AU7-OP-004). |
| AU7-OP-063 | ADD | section 9, AU7-IS-003 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check D correction 1 (L290-291), I-01; RESOLUTION 6 (AU7). KS L954-964, L1521-1557, L1540 (`AND status IN ({placeholders})`) opened. |
| AU7-OP-064 | ADD | section 9, AU7-IS-019 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check D correction 3 (L293-294), I-02; RESOLUTION 6 (AU7). scripts/alert_watcher.py L5-8 opened. |
| AU7-OP-065 | ADD | section 9, AU7-IS-027 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check D correction 5 (L299-301); RESOLUTION 5.7, 6 (AU7). OP L403-404, L818-832 opened (as AU7-OP-020). |
| AU7-OP-066 | ADD | section 9, AU7-IS-032 | FOUND | EXACT | AGREES | CONFIRMED | AU7 check D correction 4 (L295-296), I-03; RESOLUTION 6 (AU7). OP L432-437 (five values with REJECTED); ORC L108-110 (four) opened. |
| AU7-OP-067 | ADD | section 9 (sources added at the check) | FOUND | EXACT | AGREES | CONFIRMED | AU7 check D (L277-289, the 13 added sources; corrections 1 to 7, L290-303), F.9 (L407-411); RESOLUTION 6 (AU7) ("13 added sources, 7 cited-source corrections ... UPHELD"). Each source's records equal its check D row (AU7C-IS-007 "section 5, A13 row" is where AU7-OP-053 places the check's F.5/F.12 item 3 note); the corrections are applied by AU7-OP-062 to AU7-OP-066 (rows), AU7-OP-003 (1.3, correction 7) and AU7-OP-042 (2.6.1 row 13, correction 6). config/system_config.yaml L155 `delivery_enabled: true` opened. Anchor kept; marker present. |
| AU7-OP-068 | NOTE | heading 2.6.1 (number form) | FOUND | EXACT | NONE | CONFIRMED | Section 9 marker "(POINT FOR CLAUDE, ...)" added; AUDIT 15.4 row 4 and ledger row RES 6 (AU7) (CONFLICT) exist (section E). Besides the marker the operation writes the heading number "2.6 (1)" for "2.6.1" (the draft number kept in words): this is the method deviation that row 4 itself records as open (step C would give a four-part heading number, section 11 followed by 2.6.1, which the identifier scan's IPv4 pattern, tools/scan_identifiers.py L15, matches; assembler's progress log 12:07 IST backup FAIL). Heading words otherwise equal the draft's. Not resolved here. |
| AU7-OP-069 | NOTE | heading 2.6.2 (number form) | FOUND | EXACT | NONE | CONFIRMED | As AU7-OP-068 ("2.6 (2)" for 2.6.2; marker present; 15.4 row 4; ledger RES 6 (AU7) CONFLICT); heading words otherwise unchanged. |
| AU7-OP-070 | NOTE | heading 2.6.3 (number form) | FOUND | EXACT | NONE | CONFIRMED | As AU7-OP-068 ("2.6 (3)" for 2.6.3; marker present; 15.4 row 4; ledger RES 6 (AU7) CONFLICT); heading words otherwise unchanged. |
| AU7-OP-071 | NOTE | heading 2.6.4 (number form) | FOUND | EXACT | NONE | CONFIRMED | As AU7-OP-068 ("2.6 (4)" for 2.6.4; marker present; 15.4 row 4; ledger RES 6 (AU7) CONFLICT); heading words otherwise unchanged. |
| AU7-OP-072 | NOTE | heading 2.6.5 (number form) | FOUND | EXACT | NONE | CONFIRMED | As AU7-OP-068 ("2.6 (5)" for 2.6.5; marker present; 15.4 row 4; ledger RES 6 (AU7) CONFLICT); heading words otherwise unchanged. |
| AU7-OP-073 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | D-17, plan REV1 7.7: "START_LOG.md" -> "the part's start log" (a log file name); nothing else changed (tools/plaincheck.py); old once in the whole draft. |
| AU7-OP-074 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON section 7:" -> "the common brief section 7:"; nothing else changed. |
| AU7-OP-075 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON section 4," -> "the common brief section 4,"; nothing else changed. |
| AU7-OP-076 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON section 5;" -> "the common brief section 5;"; nothing else changed. |
| AU7-OP-077 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON section 6." -> "the common brief section 6."; nothing else changed. |
| AU7-OP-078 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON section 6 (short" -> "the common brief section 6 (short"; nothing else changed. |
| AU7-OP-079 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AUDIT_COMMON section 5)" -> "the common brief section 5)"; nothing else changed. |
| AU7-OP-080 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU7 section 1)." -> "the writer's brief section 1)."; nothing else changed. |
| AU7-OP-081 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU7 section 3:" -> "the writer's brief section 3:"; nothing else changed. |
| AU7-OP-082 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | "BRIEF_AU7 section 2)" -> "the writer's brief section 2)"; nothing else changed. |
| AU7-OP-083 | PLAIN | plain words | FOUND | EXACT | NONE | CONFIRMED | An absolute machine path "/home/user/a11_audit_fieldwork" -> "the fieldwork root folder"; nothing else changed. |

B summary (by script over the 515 rows above, tools/out/b_cols.tsv; rows in the file order of ASSEMBLY_OPERATIONS.jsonl, checked against its op_id list): kinds ADD 182, CORRECT 255, MOVE 4, NOTE 6, PLAIN 62, POINTER 6. Basis FOUND 515, PARTIAL 0, NOT FOUND 0. Text EXACT 503, DIFFERS 12. Code AGREES 290, DIFFERS 5, NONE 220. Verdicts CONFIRMED 498, CORRECTED 17, NOT SUPPORTED 0. Findings named in the rows: AC-001 (six operations whose "old" is unique only within sections 1 to 9; rows CONFIRMED with the note, product unaffected), AC-002 to AC-012. Every row with text DIFFERS or code DIFFERS is CORRECTED and names its AC number. The five NOTE operations AU7-OP-068 to AU7-OP-072 change the heading number form besides adding the marker; that is the deviation AUDIT 15.4 row 4 records as open (section E), not resolved here.

STATUS: DONE (16-Dec-2026 18:14 IST; 515 rows)

## Section C — carry, structure and the part sections

STATUS: DONE (16-Dec-2026 18:17 IST)

C.1 Independent rebuild (tools/rebuild.py, this checker's own script; the assembler's scripts were not run). For each part AU<k> the script takes the pinned draft, applies that part's operations of ASSEMBLY_OPERATIONS.jsonl at the position of their "old" (from the end of the draft, so no offset shifts), keeps the text from the draft's "## 1" heading to the line before its "## 10" heading, replaces every local intent-source ID by its IS number from the mapping table of the intent-sources file (section 6; 529 rows, no local ID twice; "retired" entries left as written), applies the heading rule of BRIEF_AUDIT_ASSEMBLY section 3 (C) ("## k", "## k.", "### k.j", "#### k.j.l" gain one "#" and the prefix n.; unnumbered "##" to "####" headings gain one "#"; "#####" headings and all other lines unchanged), and compares the product byte for byte with the AUDIT from the part's first "### n.1" heading to the next "## " heading.

| part | AUDIT section | operations | "old" once inside sections 1 to 9 | "old" once in the whole draft | overlaps | unmapped local IDs | product equal byte for byte |
|---|---|---|---|---|---|---|---|
| AU1 | 5 | 81 | 81 | 78 (AU1-OP-021, AU1-OP-072, AU1-OP-081: AC-001) | none | none | yes |
| AU2 | 6 | 94 | 94 | 93 (AU2-OP-090: AC-001) | none | none | yes |
| AU3 | 7 | 87 | 87 | 86 (AU3-OP-087: AC-001) | none | none | yes |
| AU4 | 8 | 56 | 56 | 56 | none | none | yes |
| AU5 | 9 | 67 | 67 | 67 | none | none | yes |
| AU6 | 10 | 47 | 47 | 46 (AU6-OP-040: AC-001) | none | none | yes |
| AU7 | 11 | 83 | 83 | 83 | none | none | yes |

Result: AUDIT sections 5 to 11 are, after each part's heading line and short paragraph, exactly the product of steps A to C (515 operations, the mapping, the heading rule); no difference. The six operations of AC-001 were applied at their occurrence inside sections 1 to 9 (the first occurrence in each draft lies inside sections 1 to 9), so the product is unaffected. The five headings "11.2.6 (1)" to "11.2.6 (5)" are the product of the NOTE operations AU7-OP-068 to AU7-OP-072 under the heading rule; by step C alone they would carry four-part numbers (AUDIT 15.4 row 4, open; section E).

C.2 The part headings and paragraphs. Each part section opens "## n. Part AU<k> — <title>" with a paragraph that names the draft and check SHA-256 (all 14 equal the pins), the number of operations (81, 94, 87, 56, 67, 47, 83: equal to the operations file by part, 515 in all), the mapping and the renumbering, and where draft sections 10 to 12 go (sections 12, 13.2 and 15.1). CONFIRMED.

C.3 Each part's n.6 totals against this checker's own count (tools/count_records.py over the assembled AUDIT: blocks in n.3 and n.4 by their "Result and classification" field; rows of n.4 tables; three n.4 rows, RQ-49, SB-41 and SH-43, carry a "|" inside code so their result cell is a later cell, read by eye: each begins "MATCH").

| part | own count ISSUE / UNKNOWN / MATCH (records) | n.6 total as assembled | verdict |
|---|---|---|---|
| AU1 | 20 / 1 / 19 (40) | 40 records; ISSUE 20, UNKNOWN 1, MATCH 19 (5.6) | CONFIRMED |
| AU2 | 32 / 1 / 18 (51) | 51; 32, 1, 18 (6.6.1) | CONFIRMED |
| AU3 | 31 / 3 / 12 (46) | 46; ISSUE 19 plus ISSUE with a MATCH part 12 = 31, UNKNOWN 3, MATCH 12 (7.6.1) | CONFIRMED |
| AU4 | 37 / 2 / 22 (61) | 61; 37, 2, 22 (8.6) | CONFIRMED |
| AU5 | 27 / 6 / 18 (51) | 51; 27, 6, 18 (9.6) | CONFIRMED |
| AU6 | 30 / 1 / 28 (59) | 59; 30, 1, 28 (10.6) | CONFIRMED |
| AU7 | 17 / 0 / 8 (25) | 25; 17, 0, 8 (11.6) | CONFIRMED |
| all | 194 / 14 / 125 (333) | RESOLUTION 13: 333; 194, 14, 125 | CONFIRMED |

The n.6 cells name "tools/counts.py", the assembler's script (working material; see section I).

C.4 Every record ID the AUDIT cites exists (tools/ids_cited.py over the whole AUDIT). Records defined in sections 5 to 11 (block headings in n.3 and n.4, first cells of n.4 rows): FP-01 to FP-40, RQ-01 to RQ-51, SB-01 to SB-46, XF-01 to XF-61, GT-01 to GT-51, SH-01 to SH-59, LC-01 to LC-25 (333; no gap, no ID defined twice). Every FP, RQ, SB, XF, GT, SH or LC ID cited anywhere in the AUDIT is one of these, except FP-41 (47 mentions). FP-41 is never a record heading or row, and the mentions say it is retired, not adopted or counted in LC-05, or quote the drafts' and checks' "proposed FP-41" (13.2, 15.1); one mention does not: the coverage-matrix row A-034 (AUDIT L190) lists "LC-05, FP-41, FP-16" in its record-ID cell, as if FP-41 were a record (AC-013; section F).

## Section D — the ledger, one row per data row (LR-001 to LR-395)

STATUS: IN PROGRESS

## Section E — AUDIT 15.4, one row per table row (R-01 to R-17)

STATUS: IN PROGRESS

## Section F — the coverage matrix, one row per key (694 keys)

STATUS: IN PROGRESS

## Section G — the intent-sources file (IS-001 to IS-504)

STATUS: IN PROGRESS

## Section H — the assembler's own text

STATUS: IN PROGRESS

## Section I — labels, prohibitions and security

STATUS: IN PROGRESS

## Section J — the assembler's run and deviations

STATUS: IN PROGRESS

## Section K — summary counts

STATUS: IN PROGRESS

## Section L — findings (AC-nnn)

STATUS: IN PROGRESS (findings are added as the sections are checked)

### AC-001
- Place: ASSEMBLY_OPERATIONS.jsonl, operations AU1-OP-021, AU1-OP-072, AU1-OP-081, AU2-OP-090, AU3-OP-087, AU6-OP-040 (method; section C).
- Source: BRIEF_AUDIT_ASSEMBLY section 3 (A): ""old" occurs EXACTLY ONCE in the ORIGINAL pinned draft, inside its sections 1 to 9".
- What is wrong: for these six operations "old" occurs once inside sections 1 to 9 but also elsewhere in the draft (the title and status lines before "## 1" or sections 10 to 12): counts in the whole draft 2, 2, 3, 2, 2, 2. The assembler's uniqueness test was evidently made within sections 1 to 9 only. The rebuild (section C) shows that every one of the six was applied at its occurrence inside sections 1 to 9, so the product is unaffected.
- Right text: none needed for the AUDIT; for the method record, these six "old" strings are unique only within sections 1 to 9 (the operations could have been given a longer, draft-unique "old").

### AC-002
- Place: AUDIT section 5.3, record FP-19, field "Intended behaviour and source" (operation AU1-OP-020, ASSEMBLY_OPERATIONS.jsonl line 20).
- Source: BRIEF_AUDIT_ASSEMBLY section 3, Marking: every ADD operation's "new" carries "(added at check: <reference>)".
- What is wrong: the added text opens with "Added at check (AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1)):" and has no "(added at check: ...)" marker; the content itself is as the AU1 check states it.
- Right text: the same addition carrying "(added at check: AU1 check A, FP-19 (1) to (4); RESOLUTION 6 (AU1))".

### AC-003
- Place: AUDIT section 5.3, block FP-36, field "Cross-reference" (operation AU1-OP-021): "B-097 (L1-097, A10 AL-15; A10 AUDIT L1824, L1843); FP-12 (the record-failure consequence for the retry flag); FP-21; FP-22."
- Source: AU1 check, Section A row FP-36 (AU1_CHECK file L55); the writer's MATCH row FP-36 (AU1 draft L1003); RESOLUTION 2.1. None names FP-21 or FP-22 as a cross-reference of FP-36.
- What is wrong: "FP-21; FP-22" are the assembler's own addition, with no basis in the check row, the draft row or the RESOLUTION (BRIEF_AUDIT_ASSEMBLY section 5: the check's text gives the content).
- Right text: "B-097 (L1-097, A10 AL-15; A10 AUDIT L1824, L1843); FP-12 (the record-failure consequence for the retry flag)." (or a basis for the two IDs stated by Claude).

### AC-004
- Place: operations AU1-OP-023 (FP-36), AU3-OP-001 (SB-02), AU4-OP-001 (XF-20), AU6-OP-016 (SH-28) (kind MOVE); AUDIT sections 5.4, 7.3, 8.3 and 10.3 (the places the records left).
- Source: BRIEF_AUDIT_ASSEMBLY section 3, Marking: "every CORRECT, ADD, MOVE and POINTER operation's "new" carries one".
- What is wrong: each MOVE's "new" is empty, so the record's old place carries no marking; the paired ADD at the new place carries "(result changed at check: ...)", so the trace exists only at the new place.
- Right text: at each old place a marked line, for example "FP-36: moved to section 5.3 (result changed at check: AU1 check A, FP-36; RESOLUTION 2.1)"; or Claude records this method deviation at the independent check.

### AC-005
- Place: AUDIT section 5.5 (Handoffs), row AU2 (P2), item (2) (operation AU1-OP-049): "FP-36: the TGT retry checks `is_active("exit")` (orders/tgt_retry_manager.py L272-276); first protection does not".
- Source: AU1 check, F.5 row "AU2 (P2)" (AU1_CHECK file L373), which the operation copies; code at 970aabf: orders/tgt_retry_manager.py L272-276 (`if self._kill_switch.is_active():` at L275, no argument) and capital/kill_switch.py L510 (`def is_active(self, intent: str = "entry") -> bool:`), L512-516 (intent "entry" is True for SOFT_KILL or HARD_KILL).
- What is wrong (code fact; the assembly applied the check as written): the TGT retry calls `is_active()` with the default intent "entry", so it stops on a soft or a hard kill; it does not call `is_active("exit")`. The FP-36 block itself says only that the TGT retry "consults the kill", which is right.
- Right text (for Claude to decide): "FP-36: the TGT retry consults the kill (`is_active()`, default intent "entry", orders/tgt_retry_manager.py L272-276; capital/kill_switch.py L510); first protection does not".

### AC-006
- Place: AUDIT section 6.3, record RQ-21, field "Intended behaviour and source" (operation AU2-OP-041); the same citation in the intent-sources row that maps AU2C-IS-007.
- Source: AU2 check, Section A row RQ-21 and Section D row AU2C-IS-007 ("docs/audit/system_audit_14jun2026.md L36, L111-113"), which the operation copies; code at 970aabf: docs/audit/system_audit_14jun2026.md L111 is blank, L112 "### F09 — FIX-165h: Emergency exit wrong leg label *(P1 BUG — FIXED)*", L113 the "File:" line, L114 "- Used `_LEG_SL` in fill_map but `"EOD"` in DB/monitor → exit_reason would be `SL_HIT` instead of `EOD_SQUAREOFF`."
- What is wrong (code fact; the assembly applied the check as written): the quoted passage is at L112-114, not L111-113; the second quoted sentence (L114) lies outside the cited range.
- Right text (for Claude to decide): "docs/audit/system_audit_14jun2026.md L36 (...) and L112-114 (...)".

### AC-007
- Place: ASSEMBLY_OPERATIONS.jsonl, operations AU2-OP-069 (AUDIT section 6.5, row A13), AU2-OP-085 (AUDIT section 6.9, row AU2-IS-068) and AU5-OP-052 (AUDIT section 9.6, KNOWN DEFECT contested) (kind CORRECT).
- Source: BRIEF_AUDIT_ASSEMBLY section 3, Marking: a CORRECT operation's "new" carries "(corrected at check: <check reference>)" (or "(corrected at resolution: ...)") with the draft wording kept directly after it as "Draft wording: «...»".
- What is wrong: these three operations are of kind CORRECT but their "new" carries no "Draft wording: «...»"; AU2-OP-069 is marked "(added at check: ...)" twice. In each case "old" survives whole inside "new" (the change is an insertion), so the product carries every draft word and the content is as the check states it; the defect is the kind and marking, not the text.
- Right text: either kind ADD with "(added at check: <reference>)" (the anchor kept), or kind CORRECT with "(corrected at check: <reference>) Draft wording: «<old>»".

### AC-008
- Place: AUDIT section 7.3, record SB-12, field "Intended behaviour and source" (operation AU3-OP-021): "the CRITICAL text "flagging for reconciler review" (L878)".
- Source: AU3 check, Section A row SB-12 (AU3_CHECK file L31), which the operation copies; the writer's draft (AU3 draft L707: "CRITICAL text L877-L879"); code at 970aabf: orders/smart_tgt_manager.py L876-880 (the `self._log.critical(` call), L878 "past current_sl=... on wrong side; ", L879 "flagging for reconciler review -- NOT modifying CO".
- What is wrong (code fact; the assembly applied the check as written): the quoted words are at STM L879, not L878.
- Right text (for Claude to decide): "(L879)" or "(L877-L879)".

### AC-009
- Place: AUDIT section 7.3, record SB-33, field "Actual behaviour and effective value" (operation AU3-OP-034): "The legacy records' "smart_tgt_state = 0 rows" (AU3C-IS-006 L11; integrity_audit L1268) are HISTORICAL accounts only."
- Source: AU3 check, Section A row SB-33 (AU3_CHECK file L52), which the operation copies; code at 970aabf: docs/audit/trailing_stop_never_fired_2026-07-24.md L13 ("... → `smart_tgt_state` = 0 rows → nothing to trail."; L11 is the explanation-2 line); docs/audit/integrity_audit_2026.md L1262-1263 ("`smart_tgt_state` 0 rows ever"; L1268 is the CO_PLUS_TGT gate line).
- What is wrong (code fact; the assembly applied the check as written): both line references miss the quoted words.
- Right text (for Claude to decide): "(AU3C-IS-006 L13; integrity_audit L1262-L1263)".

### AC-010
- Place: ASSEMBLY_OPERATIONS.jsonl, operations listed below (AUDIT text produced by each).
- Source: BRIEF_AUDIT_ASSEMBLY section 3 (A) and section 5 item 2 (the check's own text gives the content of a correction); BRIEF_AUDIT_ASSEMBLY_CHECK section 5 ("new" applies exactly the decided correction and changes nothing else).
- What is wrong: the operation's corrected text departs in wording from the replacement text the check row gives, without a change of meaning (words of the draft kept inside the check's text, or the check's words re-ordered). The content is as the check states it.
- Operations: AU4-OP-007 (XF-26: check AU4_CHECK L47 "(the intended double-close guard, MATCH part)"; operation "(the skip is the intended double-close guard, MATCH part)"); AU5-OP-008 (GT-09: check AU5_CHECK L32 "book a P&L, release capital and mark the row CLEANED"; operation "release the reservation", which is closer to the source, CGM L373 "releases the delivery reservation": either text for Claude).
- Right text: the check's replacement words as written (listed per operation above).

### AC-011
- Place: AUDIT section 9.4, MATCH row GT-48, the pointer line (AUDIT L9244; operation AU5-OP-038): "`delivery_enabled` at main.py ... L3458-3464 (the config auditor's A5 BLOCK, exit 3; ...)".
- Source: AU5 check C.2 item C-M1 (AU5_CHECK L285-295), which the operation copies; RESOLUTION 6 (AU5) and 12 item 2; code at 970aabf: main.py L3458-3464 hold the `delivery_enabled` test, the A5 audit call and the CRITICAL log line with `store.close()`; the `return 3` is at main.py L3465.
- What is wrong (code fact; the assembly applied the check as written): the cited range ends one line before the "exit 3" it names.
- Right text (for Claude to decide): "L3458-3465 (the config auditor's A5 BLOCK, exit 3 at L3465; ...)".

### AC-012
- Place: AUDIT section 10.4, block SH-28, the paragraph "Added at check: ..." (operation AU6-OP-022).
- Source: AU6 check, Section A row SH-28 (AU6_CHECK L54), point (2): "The approved A03 AUDIT Q-22 (A03_AUDIT_2026-11-10.md L2183-2196) treats L2912-2913 as a deferral source; it counts as "docstrings that describe a wiring that does not exist" only the `daily_symbol_stats` pair, and records the uncalled innings readers as unused code under A03's own ISSUE, which stays A03's." The A03 AUDIT (5537631) Q-22 bears the clause out (its "Actual behaviour" and "Result" bullets: the ISSUE is the `daily_symbol_stats` docstrings).
- What is wrong: the operation carries the check's sentence without its middle clause ("it counts as ... only the `daily_symbol_stats` pair"), and renders "(same; missed by the record's search list)" as "(the same)". The result (MATCH, A11 side) is unaffected; part of the check's reasoning for it is not carried (BRIEF_AUDIT_ASSEMBLY section 5 item 2: the check's own text gives the content of a correction).
- Right text: "The approved A03 AUDIT Q-22 (A03_AUDIT_2026-11-10.md L2183-2196) treats L2912-2913 as a deferral source; it counts as "docstrings that describe a wiring that does not exist" only the `daily_symbol_stats` pair, and records the uncalled innings readers as unused code under A03's own ISSUE, which stays A03's, as does Open Issues Register A03-37".

### AC-013
- Place: AUDIT section 2.2, row A-034 (AUDIT L190), last cell: "LC-05, FP-41, FP-16".
- Source: RESOLUTION 4 and 12 item 2 (FP-41 is not a record; its evidence goes into LC-05; the ID is retired); BRIEF_AUDIT_ASSEMBLY section 3 ("FP-41 is not a record ... the ID is retired and never reused") and section 4 (the cells give "the record ID(s) or outcome as the checked parts state them"); the part's own row (AUDIT section 5.2.1, P1-S159 (p)) names "LC-05 (FP-41's finding, counted once there ...)".
- What is wrong: the record-ID cell names the retired ID FP-41 as a record of A-034 (taken by script from the words "FP-41's finding" in the part's row).
- Right text: "LC-05 (FP-41's finding, counted once there), FP-16" or "LC-05, FP-16".

