## 16. Evidence index

Made by script (ASSEMBLY/tools/sec16.py). Each SHA-256 of the project files was computed from the file at algocore_system main 5537631 and checked against its pin; each SHA-256 of the assembly's own files is the file as it stands at the end of the Round 9 assembly, to be recomputed at commit.

### 16.1 The STUDY and its nine evidence files (this topic's folder at algocore_system 5537631)

| File | Short name | Used for | SHA-256 |
|---|---|---|---|
| A11_STUDY_2026-12-12.md | the A11 STUDY (DRAFT at algocore_system main 5537631; 1110 statements) | the factual baseline of every record (the STUDY classifies nothing): sections 3 to 14 (the parts' leads), 15 (the inherited items; section 4), 16 (intent sources as the parts recorded them), 17 (the 18 UNKNOWN items; section 2.3), 18 (the 197 points; section 2.2), 19 (scope questions; sections 2.9 and 12), 20 (this index) | fc61ea519f8a12e940900a04d0942d2252052ef4658b63b104251932ff0e7026 |
| evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md | EV-P1 (P1; STUDY section 3) | part AU1 (section 5) | 1da6457cfb4172cb628eb3876de49d500a84f8ca08cc8c020b0594503cb388af |
| evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md | EV-P2 (P2; STUDY section 4) | part AU2 (section 6) | 89b6dad658f7181a4dc97f65774d12e342f515ecd6150c422832474c476859a4 |
| evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md | EV-P3 (P3; STUDY section 5) | part AU3 (section 7) | 88c976d29393e23d3f55bb41467b75a44e6ff96346ca49524fc704666c14ce45 |
| evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md | EV-P4 (P4; STUDY section 6) | part AU4 (section 8) | b5e40992669394c71e73174522b79c118724a788873c3dba3ffd5fdd0b698555 |
| evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md | EV-P5 (P5; STUDY section 7) | part AU5 (section 9) | 443a50e52bda451f9e5e71875438911259b1017da79ca0337645f136bc88a9ae |
| evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md | EV-P6 (P6; STUDY section 8) | part AU6 (section 10) | baa1a988ebda4578672437cf2a03fc04ad80ebdf607a1a5a56dace8caf81049f |
| evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md | EV-P7 (P7; STUDY sections 9 to 14 and 17 to 19) | part AU7 (section 11); the cross-part tables; the OPEN FOR RAMA items (section 12) | e4ac2bd18311e99c48abd953d42703326b527e290d9231ecda139e286519d3c9 |
| evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md | the source-file inventory | the legacy files cited, the FH rows and coverage matrices A (140 functions) and B (38 FH rows): sections 2.6, 2.7 and each part's section n.2.4 and n.2.5 | 1a90301c1c7091ccb304b37f79a3fcd8b98fb6eaefb01554af7c82c2f4a224b1 |
| evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md | the prior-topic handoffs | the inherited items and records and the register entries: sections 2.4, 2.5, 4 and each part's section n.2.3 | 46e9fb80f1bce9f2b91f50fb59716723ed0e92acf5f8b3177d87b627dbc0a1f1 |

### 16.2 Made with this AUDIT

| File | Content | SHA-256 at the end of the assembly |
|---|---|---|
| evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md | every intent source (IS-001 to IS-504), conflict between sources (IC-001 to IC-030) and record of Rama's intent (RS-01 to RS-15) cited in this AUDIT; the coverage of the Document 04 section 5.1 families; the mapping of every local intent-source ID to its IS number (section 3) | b20249857a322ef05ebcb535fdb639b8e4b734ffd3901d77fb1f1df877f571ba |

### 16.3 Baselines

| Repository | Commit | Use |
|---|---|---|
| trading-system-prod-snapshot (legacy; DEAD / REFERENCE ONLY), branch main | 970aabf3c78d777d9d34549e021f7c8e756c7bdb (D-21) | every code fact of every record, re-proved by each part at its own file:line and checked by its checker; read-only clone, static reading only, every git grep with the four D-07 exclusions; its HEAD, clean status and write protection checked at the assembler's start, at every resume and at the end |
| algocore_system, branch main | 5537631d1fcfc732617cc02c9da02064518fbf51 (the D-54 state) | the STUDY and its evidence files, the Decision Register, the Open Issues Register and Audit Findings Register (read only), Documents 04, 06 and 08, the approved A01 to A10 AUDITs and RECONCILED TOPIC RECORDS, the Master System Investigation Index and the five existing legacy technical records; read only; HEAD and clean status checked at the assembler's start, at every resume and at the end |

### 16.4 Working material (not committed; D-17)

The seven writers' drafts and the seven checks (their SHA-256 are in each part section's opening paragraph), the helpers' instructions and logs, the allocation files of the seven parts and the assembly's working files are working material and are not committed (D-17). The assembly relied on the inputs below (each checked against its pin at the assembler's start and at every resume) and states what it did in two files of its own:

| File | Content | SHA-256 |
|---|---|---|
| A11_AUDIT_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-13.txt | ChatGPT's investigation direction | 39c65e0ea6d6a15b75fa6960405605e30c77d8a0fc1c9761b86ca9519808cfe1 |
| A11_AUDIT_PLAN_CHECKPOINT_REV1_FOR_CHATGPT_2026-12-13.txt | the AUDIT plan, Revision 1 | f250f4effd1292589499638cc070f84ceeff5fc113e4d9203d9544f0b933bae8 |
| A11_AUDIT_ALLOCATION_MANIFEST_REV2_2026-12-13.txt | the allocation manifest REV2 (694 item lines, one coverage key each) | 6eeaf114865793a8661c410bda409d4652964fa239de40df84e23a325f27c49b |
| A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt | Claude's consolidated resolution of the checks, REV1 (the RESOLUTION) | 32285c26c0882966f622b012d7fa23e6f85c510d38ba1b4e8f247c38389b17a8 |
| A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv | its ANNEX A (verdict index) | 16f734c1ca3e5dc4a6b1f6c5418f1b83d4922081542340347aa1f0f56b344177 |
| A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt | the coverage keys (694; section 2) | 5638c6bc6e539ee0014a271948a37bc29574e9eb0b8af65487fec892a6e53e9f |
| ASSEMBLY_OPERATIONS.jsonl | every change made to a draft's text: 515 operations (section 14.5) | b08cd8881cae73717c59f46d85dfa8036d99ce9c4d0febbab1ad5fe6d68d37cc |
| ASSEMBLY_LEDGER.tsv | what was done with every ANNEX A row and every RESOLUTION item: 395 rows (section 14.6) | 7a1f54925b3065acedccf76bd94ce6743923186e4f0275d3e786f6347191ffe3 |

The code paths, functions and lines of each item are in its record (sections 5 to 11).
