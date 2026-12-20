# A11 STEP 9 — CHECKING HELPER START LOG (step9-checker)

Role: step9-checker (read-only checking helper; Claude Opus 5.5, max effort).
Check report file name (IST date of the skeleton): check/A11_STEP9_CHECK_2026-12-20.txt (kept on any resume).

Before the pin checks: the three briefs were read in full in the prompt's order (BRIEF_STEP9_COMMON.md,
BRIEF_STEP9_CHECKER.md, BRIEF_STEP9_DRAFTER.md sections 2 to 4), and tools/backup_wip_step9.sh and
tools/scan_identifiers.py were read (read-only, with cat). At 20-Dec-2026 12:56 IST the folder check/ did not exist
(`ls -la /home/user/a11_step9_fieldwork/check` gave "No such file or directory"): this is a first run, not a resume.

## Pin checks (a), (b), (c) — run at 20-Dec-2026 12:56 IST

Command (one shell call; `id` shows the account the commands ran under):

```
id; echo "---a"; git -C /home/user/a11_step9_ro/algocore_system rev-parse HEAD; echo "exit=$?"; git -C /home/user/a11_step9_ro/wip_drafter rev-parse HEAD; echo "exit=$?"; echo "---b"; sha256sum /home/user/a11_step9_fieldwork/tools/backup_wip_step9.sh /home/user/a11_step9_fieldwork/tools/scan_identifiers.py /home/user/a11_step9_fieldwork/briefs/BRIEF_STEP9_COMMON.md /home/user/a11_step9_fieldwork/briefs/BRIEF_STEP9_CHECKER.md /home/user/a11_step9_fieldwork/briefs/BRIEF_STEP9_DRAFTER.md; echo "---c"; sha256sum /home/user/a11_step9_fieldwork/inputs/COMMITTED_PINS.tsv /home/user/a11_step9_fieldwork/inputs/PROVENANCE_PINS.tsv /home/user/a11_step9_fieldwork/inputs/checker/DRAFTER_OUTPUT_PINS.tsv /home/user/a11_step9_fieldwork/inputs/checker/DRAFTER_HANDBACK_2026-12-20.txt
```

Full output:

```
uid=0(root) gid=0(root) groups=0(root)
---a
35a0516495c0ed0992ceed86247fefc7bac04f56
exit=0
5e0d9262f7a4ddace35dc4b15785561f46bf2e26
exit=0
---b
550f806d310039217ea93298074b09c5f6797af4a1aa24cba4ed3ab6312df9e4  /home/user/a11_step9_fieldwork/tools/backup_wip_step9.sh
67acaae52a5dedaa91516bb10cbc1a8815671b05d115bb22262d97afb95b96d5  /home/user/a11_step9_fieldwork/tools/scan_identifiers.py
c9d44ccb6b8640a0c5ded99102ec3e27d74278fb0ec4be1870cc3fd6a7373192  /home/user/a11_step9_fieldwork/briefs/BRIEF_STEP9_COMMON.md
c863037fe24cf1d13ef63b308d030def67409de7b39ab7a74c8fb2148e545adc  /home/user/a11_step9_fieldwork/briefs/BRIEF_STEP9_CHECKER.md
1026abb8f4091aa958e59aee8aba9ce0ca27359dc97e02f1c9351fd511a15ddf  /home/user/a11_step9_fieldwork/briefs/BRIEF_STEP9_DRAFTER.md
---c
681084a4cdd11708d221298809ca152708d6c2d24de44e3d9414ed617d6ddbde  /home/user/a11_step9_fieldwork/inputs/COMMITTED_PINS.tsv
3539234aa7d47b29d97022f94a1d5eca340800b26dacc8fa20fbc3f6e824f38d  /home/user/a11_step9_fieldwork/inputs/PROVENANCE_PINS.tsv
2a81c60a7d5131db9ae666b1184e8843fcf8e681d3411f79222e9c066690d936  /home/user/a11_step9_fieldwork/inputs/checker/DRAFTER_OUTPUT_PINS.tsv
fdc5034d4429aec86153f97e5c1b1613c1e8e7126ac5537ad672f524de7c6762  /home/user/a11_step9_fieldwork/inputs/checker/DRAFTER_HANDBACK_2026-12-20.txt
```

Result: (a) both heads equal the prompt's values; (b) all five files equal the prompt's SHA-256 values; (c) all four
input lists equal the prompt's SHA-256 values (each also compared by script in V00 below: all MATCH).

## Pin check (d) — run at 20-Dec-2026 12:58 IST

Script: check/work/v00_pins.py (written with the Write tool; SHA-256
30437468da009f8bc82d6a5aab20776930a7cc07cc99bf17a33a813807feeb59). It re-checks (a) to (c) by script and then
checks (d): every line of inputs/COMMITTED_PINS.tsv (SHA-256 and bytes of `git -C REPO show 35a0516:<path>`, and the
last commit by `git -C REPO log -1 --format=%H 35a0516 -- <path>`), every line of inputs/PROVENANCE_PINS.tsv
(SHA-256 and bytes of inputs/<copied path>; plus a list of unlisted files under inputs/provenance/), and every line of
inputs/checker/DRAFTER_OUTPUT_PINS.tsv (each draft/ file, SHA-256, bytes and link count; the file set of draft/ against
the list, none missing and none extra; the first 55 lines of PROGRESS_LOG.md).

Command:

```
ls -la /home/user/a11_step9_fieldwork/check/work/v00_pins.py && python3 -I -B /home/user/a11_step9_fieldwork/check/work/v00_pins.py; echo "exit=$?"
```

Full output (identical to check/raw/V00_pins.txt, 158 lines, SHA-256
8b65b515cea299245c71dcdb05f56ed73d1f940960acf562ad266d2d9a674acd; the `ls` line first):

```
-rw-r--r-- 1 root root 8616 Dec 20 07:28 /home/user/a11_step9_fieldwork/check/work/v00_pins.py
V00 PIN CHECKS (step9-checker) - scripted; prompt items (a) to (c) cross-checked, item (d) in full

== (a) heads (git rev-parse HEAD) ==
MATCH  /home/user/a11_step9_ro/algocore_system  expected 35a0516495c0ed0992ceed86247fefc7bac04f56  35a0516495c0ed0992ceed86247fefc7bac04f56
MATCH  /home/user/a11_step9_ro/wip_drafter  expected 5e0d9262f7a4ddace35dc4b15785561f46bf2e26  5e0d9262f7a4ddace35dc4b15785561f46bf2e26

== (b), (c) sha256 of tools, briefs and input lists ==
MATCH  550f806d310039217ea93298074b09c5f6797af4a1aa24cba4ed3ab6312df9e4  tools/backup_wip_step9.sh
MATCH  67acaae52a5dedaa91516bb10cbc1a8815671b05d115bb22262d97afb95b96d5  tools/scan_identifiers.py
MATCH  c9d44ccb6b8640a0c5ded99102ec3e27d74278fb0ec4be1870cc3fd6a7373192  briefs/BRIEF_STEP9_COMMON.md
MATCH  c863037fe24cf1d13ef63b308d030def67409de7b39ab7a74c8fb2148e545adc  briefs/BRIEF_STEP9_CHECKER.md
MATCH  1026abb8f4091aa958e59aee8aba9ce0ca27359dc97e02f1c9351fd511a15ddf  briefs/BRIEF_STEP9_DRAFTER.md
MATCH  681084a4cdd11708d221298809ca152708d6c2d24de44e3d9414ed617d6ddbde  inputs/COMMITTED_PINS.tsv
MATCH  3539234aa7d47b29d97022f94a1d5eca340800b26dacc8fa20fbc3f6e824f38d  inputs/PROVENANCE_PINS.tsv
MATCH  2a81c60a7d5131db9ae666b1184e8843fcf8e681d3411f79222e9c066690d936  inputs/checker/DRAFTER_OUTPUT_PINS.tsv
MATCH  fdc5034d4429aec86153f97e5c1b1613c1e8e7126ac5537ad672f524de7c6762  inputs/checker/DRAFTER_HANDBACK_2026-12-20.txt

== (d1) inputs/COMMITTED_PINS.tsv: sha256 and bytes of git show 35a0516:<path>; last commit by git log -1 ==
MATCH  sha256 =  bytes 2300224 =  last e00a1e4 =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/A11_AUDIT_2026-12-16.md
MATCH  sha256 =  bytes 174681 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/A11_STUDY_2026-12-12.md
MATCH  sha256 =  bytes 327012 =  last 84749ee =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md
MATCH  sha256 =  bytes 248845 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md
MATCH  sha256 =  bytes 232746 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md
MATCH  sha256 =  bytes 324134 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md
MATCH  sha256 =  bytes 260791 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md
MATCH  sha256 =  bytes 206787 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md
MATCH  sha256 =  bytes 192775 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md
MATCH  sha256 =  bytes 187882 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md
MATCH  sha256 =  bytes 56285 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md
MATCH  sha256 =  bytes 230727 =  last 5b97a5a =  doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md
MATCH  sha256 =  bytes 3233379 =  last 8a9c161 =  doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md
MATCH  sha256 =  bytes 2104803 =  last 35a0516 =  doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/OPEN_ISSUES_REGISTER_2026-11-05.md
MATCH  sha256 =  bytes 214043 =  last 35a0516 =  doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md
MATCH  sha256 =  bytes 179530 =  last 35a0516 =  doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/DECISION_REGISTER_2026-11-04.md
MATCH  sha256 =  bytes 22034 =  last dcdc0c5 =  doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/SOURCE_INVENTORY_2026-11-04.md
MATCH  sha256 =  bytes 13508 =  last 08b3bcb =  doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/04_TOPIC_INVESTIGATION_WORKFLOW_AND_AI_CONTINUITY_PROTOCOL_2026-11-03.md
MATCH  sha256 =  bytes 9801 =  last 08b3bcb =  doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/05_PROJECT_GOVERNANCE_AND_DECISION_CONTROL_2026-11-03.md
MATCH  sha256 =  bytes 17114 =  last 08b3bcb =  doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/07_REPOSITORY_DOCUMENTATION_AND_RECORD_MANAGEMENT_2026-11-03.md
MATCH  sha256 =  bytes 9064 =  last 08b3bcb =  doc/00_PROJECT_CONTROL/01_PROJECT_FOUNDATION/08_LEGACY_STUDY_AND_AUDIT_METHODOLOGY_2026-11-03.md
committed pins: 21 lines, 21 match

== (d2) inputs/PROVENANCE_PINS.tsv: sha256 and bytes of inputs/<copied path> ==
MATCH  bytes 33838  provenance/step8/b00/A11_STEP8_BATCH_B00_FOR_RAMA_REV1_2026-12-17.txt
MATCH  bytes 8985  provenance/step8/b00/A11_STEP8_BATCH_B00_READBACK_FOR_RAMA_2026-12-17.txt
MATCH  bytes 3178  provenance/step8/b00/rama/883c10a9-RAMA_REPLY_TO_CLAUDE_A11_B00_ALL_OPEN_PHASE2_SUGGESTIONS_ACCEPTED_2026-12-17.txt
MATCH  bytes 16360  provenance/step8/b00/rama/cd76991d-A11_B00_PROPOSED_ANSWERS_AND_PHASE2_CONSIDERATIONS_2026-12-17.txt
MATCH  bytes 45845  provenance/step8/b01/A11_STEP8_BATCH_B01_FOR_RAMA_REV1_2026-12-17.txt
MATCH  bytes 6931  provenance/step8/b01/A11_STEP8_BATCH_B01_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 5444  provenance/step8/b01/rama/7b30b434-A11_B01_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 29599  provenance/step8/b01/rama/daadc62a-A11_B01_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_CHATGPT_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 53494  provenance/step8/b02/A11_STEP8_BATCH_B02_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 7263  provenance/step8/b02/A11_STEP8_BATCH_B02_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 4632  provenance/step8/b02/rama/c147834d-A11_B02_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 22175  provenance/step8/b02/rama/d513b4ef-A11_B02_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_CHATGPT_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 53249  provenance/step8/b03/A11_STEP8_BATCH_B03_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 7589  provenance/step8/b03/A11_STEP8_BATCH_B03_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 3031  provenance/step8/b03/rama/a4157618-A11_B03_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 29271  provenance/step8/b03/rama/cb71c2ff-A11_B03_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_FUTURE_SYSTEM_SUGGESTIONS_2026-12-18.txt
MATCH  bytes 59363  provenance/step8/b04/A11_STEP8_BATCH_B04_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 7992  provenance/step8/b04/A11_STEP8_BATCH_B04_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 26912  provenance/step8/b04/rama/42282176-A11_B04_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_CHATGPT_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 2677  provenance/step8/b04/rama/a4afc7ad-A11_B04_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 56194  provenance/step8/b05/A11_STEP8_BATCH_B05_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 8976  provenance/step8/b05/A11_STEP8_BATCH_B05_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 27090  provenance/step8/b05/rama/43b1290e-A11_B05_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_CHATGPT_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 2995  provenance/step8/b05/rama/7ceaf4ed-A11_B05_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 54178  provenance/step8/b06/A11_STEP8_BATCH_B06_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 9785  provenance/step8/b06/A11_STEP8_BATCH_B06_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 4744  provenance/step8/b06/rama/df16d08f-A11_STEP8_BATCH_B06_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 28247  provenance/step8/b06/rama/e912abe5-A11_B06_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_FUTURE_SYSTEM_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 52107  provenance/step8/b07/A11_STEP8_BATCH_B07_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 7443  provenance/step8/b07/A11_STEP8_BATCH_B07_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 11660  provenance/step8/b07/rama/3710fdbf-A11_B07_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_CHATGPT_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 2457  provenance/step8/b07/rama/e611a307-A11_B07_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 62538  provenance/step8/b08/A11_STEP8_BATCH_B08_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 9474  provenance/step8/b08/A11_STEP8_BATCH_B08_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 3954  provenance/step8/b08/rama/126144b2-A11_B08_RAMA_ANSWERS_AND_INSTRUCTIONS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 2254  provenance/step8/b08/rama/48327f68-A11_B08_READBACK_CONFIRMATION_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 15259  provenance/step8/b08/rama/ef4a50bf-A11_B08_PROPOSED_ANSWERS_TREATMENTS_AND_FUTURE_SYSTEM_SUGGESTIONS_2026-12-18.txt
MATCH  bytes 142407  provenance/step8/au4/A11_STEP8_PART_AU4_B09_TO_B12_SHEET_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 11189  provenance/step8/au4/A11_STEP8_PART_AU4_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 2103  provenance/step8/au4/rama/887cf7f1-A11_AU4_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 27683  provenance/step8/au4/rama/d2c4a6b1-A11_AU4_RAMA_PROPOSED_ANSWERS_AND_FUTURE_SYSTEM_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 132943  provenance/step8/au5/A11_STEP8_PART_AU5_B13_TO_B15_SHEET_FOR_RAMA_REV1_2026-12-18.txt
MATCH  bytes 15196  provenance/step8/au5/A11_STEP8_PART_AU5_READBACK_FOR_RAMA_2026-12-18.txt
MATCH  bytes 3938  provenance/step8/au5/rama/6a1a4d0e-A11_AU5_RAMA_ANSWERS_FOR_CLAUDE_2026-12-18.txt
MATCH  bytes 31637  provenance/step8/au5/rama/a6bbb56d-A11_AU5_PLAIN_ENGLISH_MARKET_EXAMPLES_AND_CHATGPT_RECOMMENDATIONS_2026-12-18.txt
MATCH  bytes 148476  provenance/step8/au6/A11_STEP8_PART_AU6_B16_TO_B19_SHEET_FOR_RAMA_REV1_2026-12-19.txt
MATCH  bytes 16267  provenance/step8/au6/A11_STEP8_PART_AU6_READBACK_FOR_RAMA_2026-12-19.txt
MATCH  bytes 26556  provenance/step8/au6/rama/A11_AU6_RAMA_ANSWER_GUIDE_AND_FUTURE_SYSTEM_RECOMMENDATIONS_2026-12-19.txt
MATCH  bytes 2541  provenance/step8/au6/rama/REPLY_TO_CLAUDE_A11_AU6_RAMA_DECISIONS_2026-12-19.txt
MATCH  bytes 107814  provenance/step8/au7/A11_STEP8_PART_AU7_B20_AND_B21_SHEET_FOR_RAMA_REV1_2026-12-19.txt
MATCH  bytes 16504  provenance/step8/au7/A11_STEP8_PART_AU7_READBACK_FOR_RAMA_2026-12-19.txt
MATCH  bytes 20538  provenance/step8/au7/rama/A11_AU7_RAMA_ANSWER_GUIDE_MARKET_EXAMPLES_FUTURE_SYSTEM_RECOMMENDATIONS_2026-12-19.txt
MATCH  bytes 3091  provenance/step8/au7/rama/REPLY_TO_CLAUDE_A11_AU7_RAMA_DECISIONS_2026-12-19.txt
MATCH  bytes 12980  provenance/step8/b22/A11_STEP8_BATCH_B22_READBACK_FOR_RAMA_2026-12-19.txt
MATCH  bytes 51213  provenance/step8/b22/A11_STEP8_BATCH_B22_SHEET_FOR_RAMA_REV1_2026-12-19.txt
MATCH  bytes 28913  provenance/step8/b22/rama/A11_STEP8_BATCH_B22_RAMA_ANSWER_GUIDE_MARKET_EXAMPLES_FUTURE_SYSTEM_2026-12-19.txt
MATCH  bytes 4181  provenance/step8/b22/rama/REPLY_TO_CLAUDE_A11_STEP8_B22_RAMA_ANSWERS_2026-12-19.txt
MATCH  bytes 976  provenance/step8/b22/rama/REPLY_TO_CLAUDE_A11_STEP8_B22_READBACK_CONFIRMED_2026-12-19.txt
MATCH  bytes 1116  provenance/step8/b22/tcr142/rama/A11_STEP8_STRAY_COMMAND_EVENTS_RAMA_DECISION_2026-12-19.txt
MATCH  bytes 18007  provenance/step9/plan/A11_STEP9_PLAN_REV1_FOR_CHATGPT_REVIEW_2026-12-19.txt
MATCH  bytes 4549  provenance/step9/plan/chatgpt/27d67988-REPLY_TO_CLAUDE_A11_STEP9_PLAN_REV1_CHATGPT_PASS_2026-12-19.txt
MATCH  bytes 10523  provenance/step9/plan/chatgpt/REPLY_TO_CLAUDE_A11_STEP9_PLAN_REVIEW_AND_RECOMMENDATIONS_2026-12-19.txt
MATCH  bytes 1360  provenance/step9/plan/rama/A11_STEP9_PLAN_RAMA_DECISION_2026-12-19.txt
MATCH  bytes 75250  provenance/model/A10_STEP9_RESULTS_AND_CHECK_REPORT_2026-12-10.txt
provenance pins: 64 lines, 64 match
files under inputs/provenance/: 64; not listed in PROVENANCE_PINS.tsv: 0

== (d3) inputs/checker/DRAFTER_OUTPUT_PINS.tsv: every draft/ file (none missing, none extra) and PROGRESS_LOG.md lines 1 to 55 ==
MATCH  bytes 112859  links 1  draft/A11_STEP9_RESULTS_2026-12-19.txt
MATCH  bytes 12035  links 1  draft/START_LOG.md
MATCH  bytes 12937  links 1  draft/raw/C00_pins.txt
MATCH  bytes 33157  links 1  draft/raw/C01_records.txt
MATCH  bytes 21280  links 1  draft/raw/C02_treatments.txt
MATCH  bytes 33432  links 1  draft/raw/C03_explore.txt
MATCH  bytes 26559  links 1  draft/raw/C03_severity.txt
MATCH  bytes 10137  links 1  draft/raw/C04_questions.txt
MATCH  bytes 14944  links 1  draft/raw/C05_unknown.txt
MATCH  bytes 52830  links 1  draft/raw/C06_study_refined.txt
MATCH  bytes 25563  links 1  draft/raw/C07_inherited.txt
MATCH  bytes 14633  links 1  draft/raw/C08_handoffs.txt
MATCH  bytes 11328  links 1  draft/raw/C09_records_b22.txt
MATCH  bytes 55754  links 1  draft/raw/C10_deviations.txt
MATCH  bytes 219424  links 1  draft/raw/C11_phase2.txt
MATCH  bytes 27909  links 1  draft/raw/C12_evidence_refs.txt
MATCH  bytes 56877  links 1  draft/raw/C13_stated.txt
MATCH  bytes 65508  links 1  draft/raw/C13_table.txt
MATCH  bytes 317599  links 1  draft/raw/C14_registers.txt
MATCH  bytes 47055  links 1  draft/raw/C15_denominator.txt
MATCH  bytes 35968  links 1  draft/raw/C50_step10.txt
MATCH  bytes 86994  links 1  draft/raw/C99_selfcheck.txt
MATCH  bytes 2433  links 1  draft/work/c00_pins.py
MATCH  bytes 14699  links 1  draft/work/c01_records.py
MATCH  bytes 12976  links 1  draft/work/c02_treatments.py
MATCH  bytes 1060  links 1  draft/work/c03_explore.py
MATCH  bytes 9494  links 1  draft/work/c03_severity.py
MATCH  bytes 9802  links 1  draft/work/c04_questions.py
MATCH  bytes 8480  links 1  draft/work/c05_unknown.py
MATCH  bytes 21126  links 1  draft/work/c06_study_refined.py
MATCH  bytes 13336  links 1  draft/work/c07_inherited.py
MATCH  bytes 7151  links 1  draft/work/c08_handoffs.py
MATCH  bytes 9826  links 1  draft/work/c09_records_b22.py
MATCH  bytes 22527  links 1  draft/work/c10_deviations.py
MATCH  bytes 14573  links 1  draft/work/c11_phase2.py
MATCH  bytes 34368  links 1  draft/work/c12_evidence_refs.py
MATCH  bytes 5767  links 1  draft/work/c13_counts.py
MATCH  bytes 35641  links 1  draft/work/c13_table.py
MATCH  bytes 57147  links 1  draft/work/c14_registers.py
MATCH  bytes 23075  links 1  draft/work/c15_denominator.py
MATCH  bytes 4148  links 1  draft/work/c50_step10.py
MATCH  bytes 36357  links 1  draft/work/c99_selfcheck.py
MATCH  bytes 11512  links 1  draft/work/lib.py
MATCH  first 55 lines: bytes 14779  (file now 14779 bytes, 55 lines)  PROGRESS_LOG.md
drafter output pins: 44 lines, 44 match
files under draft/: 43; listed: 43; extra (not listed): 0; missing: 0; links/special: 0

RESULT: ALL PIN CHECKS MATCH
exit=0
```

## Outcome of the pin checks

All pin checks (a) to (d) pass. Work continues with the skeleton of check/A11_STEP9_CHECK_2026-12-20.txt, a
PROGRESS_LOG.md line and the first backup.

## Deviations noted during the run (for the hand-back)

1. 20-Dec-2026, about 13:14 IST (during C03): I ran one shell command that began with an in-place edit,
   `sed -i.x '<substitutions renaming a dictionary key in my own script>' /dev/null 2>&1; grep -n 'given?' work/v03_severity.py`
   (the sed part was meant as a note to myself and should not have been run; the common brief, section 4, forbids
   `sed -i` anywhere). sed refused: "sed: couldn't edit /dev/null: not a regular file". Checked at 13:14 IST:
   /dev/null is still the character device (crw-rw-rw-, 1, 3); no /dev/null.x and no *.x or hidden file exists in
   check/; check/ holds only the 11 files I wrote with the Write/Edit tools or by my scripts' own output;
   work/v03_severity.py unchanged by it (SHA-256 0f948403 before my next Edit). Nothing was edited or created. The
   key was then renamed with the Edit tool.
2. Log-line times: the PROGRESS_LOG.md line for C01 was first written as "13:09 IST" while the date command had
   given 13:08 (corrected to 13:08 after the C01 backup had saved it), and the next backup line was first written as
   "13:10 IST" without running the date command (it gave 13:08; corrected before any backup). No other content
   changed.
3. Context compactions: at about 13:17 IST and again at about 13:41 IST my working context was summarised and the
   work resumed from the saved files (PROGRESS_LOG.md, this log, the report and the raw files), without re-running
   anything already saved; recorded in PROGRESS_LOG.md (C04 line). No file content came from a reconstructed context
   without being re-read or re-computed.
4. 20-Dec-2026, about 14:03 IST (during C10): the foreground command `ls -la .../check/work/v10_deviations.py &&
   python3 -I -B /home/user/a11_step9_fieldwork/check/work/v10_deviations.py && ...` ran past the tool's 300-second
   time limit, and the harness moved it to the background (task bolivwexf) on its own; the common brief allows
   foreground commands only. I stopped it at 14:08 IST by its process id (kill 25945; the task ended with exit code
   143). It had written nothing: no raw/V10 file existed afterwards, and it writes only at its end. The script was
   made faster (heading look-ups by bisection, regions computed only for lines that name a C-number) and rerun in
   the foreground at 14:09 IST in 3 seconds.
5. More context compactions, at about 14:10, 14:40, 15:12, 15:37 and 16:06 IST, and one stop of the session's server
   at about 16:49 IST (resumed automatically at 16:50 IST; every file of mine intact, the last save then being
   16:42 IST, af23499e). Each time the work resumed from the saved files; nothing saved was redone from memory.
6. About 14:33 IST one read-only pipeline held `> /dev/stdout` (a redirection to the terminal, not to a file); it
   wrote no file, but the common brief (Revision 4) counts any redirection as a write. Not repeated.
7. Two backups failed the identifier scan on my own files and were fixed and rerun the same minute, each then
   SAVED AND VERIFIED: 14:09 IST (windows_path: a time pattern in a regular expression in work/v10_deviations.py
   line 152, the colon rewritten as [:], raw output unchanged) and 14:39 IST (long_token: a 37-character fragment of
   a SHA-256 value in raw/V12_references.txt line 243; my script now prints such fragments as <value>); both are in
   PROGRESS_LOG.md (14:17 and 14:39 IST lines).
8. Log-line time: the PROGRESS_LOG.md line for the part-D backup was first typed "15:56 IST" before the date command
   was run; the command gave 15:55 and the line was corrected to 15:55 before any backup saved it.
9. Notes, not deviations: I used `cd` before read-only commands (git show, log, diff and grep on a commit in REPO and
   DWIP; grep, sed and awk in check/ and draft/); for part F I ran `ls -la /tmp/step9_raw_before.sha` (read-only;
   the file does not exist) and read lines 60 to 111 of tools/backup_wip_step9.sh to see when it commits (nothing of
   it copied into my files beyond line numbers and a commit-message suffix).
   At 17:09 IST I compared the closing pin output with the 12:58 output above by a read-only
   `diff <(sed -n '64,222p' START_LOG.md) raw/V00_pins.txt` (process substitution: a pipe that is read, no file
   written).

## Closing pin re-run — 20-Dec-2026 17:09 IST

Command (foreground, the `ls` line first):

```
ls -la /home/user/a11_step9_fieldwork/check/work/v00_pins.py && timeout 280 python3 -I -B /home/user/a11_step9_fieldwork/check/work/v00_pins.py
```

Result: "RESULT: ALL PIN CHECKS MATCH" — (a) both heads, (b) and (c) all 9 files, (d1) 21 of 21, (d2) 64 of 64 and 0
unlisted, (d3) 44 of 44 with 43 draft/ files, none extra, none missing.
The script writes only check/raw/V00_pins.txt, so this run rewrote it: now 158 lines, SHA-256
d73251bd92335458d6a8ff1ee17661649e62a36d49c07522040fade08566b903 (the 8b65b515 value above is the 12:58 run's).
Against the 12:58 output above, the only changed line is line 154, PROGRESS_LOG.md's present size: then "(file now
14779 bytes, 55 lines)", now "(file now 37593 bytes, 128 lines)", the growth being my own log lines appended since;
its first 55 lines (the drafter's) still MATCH at 14779 bytes. The report cites neither value.
