BC01 = open("/home/user/a11_fieldwork/ASSEMBLY/A11_STUDY_2026-12-12.md", encoding="utf-8").read()
_L = BC01.split("\n")
_i1 = [i for i, l in enumerate(_L) if l.startswith("> INTERPRETATION (adverse moves)")][0]
_i2 = [i for i, l in enumerate(_L) if l.startswith("> [INTERPRETATION] (L1-029)")][0]


def _q(i):
    out = []
    while _L[i].startswith("> "):
        out.append("  " + _L[i])
        i += 1
    return "\n".join(out)


Q1, Q2 = _q(_i1), _q(_i2)
OUT = open("/home/user/a11_fieldwork/ASSEMBLY/tools/blocks/selfcheck_out.txt", encoding="utf-8").read().rstrip("\n")

EDITS = [
("## 2. BC table (binding record, section 4)\n\nSTATUS: IN PROGRESS\n",
 "## 2. BC table (binding record, section 4)\n\nSTATUS: DONE (12-Dec-2026 02:44 IST)\n\n"
 "| Entry | STUDY section | STUDY statement ID | Applied text = section 1 or 2 | Verified by R10 | Claude's final check |\n"
 "|---|---|---|---|---|---|\n"
 "| BC-01 | 5.2 (block quote after the bullet on P3-S030 to P3-S032; STUDY line " + str(_i1 + 1) + "); evidence: EV-P3 s.2.4, P3-S033 | P3-S033 | YES: equal to section 1 \"as it must read after the change\", [[ ]] removed, character for character with the record's line breaks (self-check; marker \"(binding correction BC-01, binding record Rev 1)\") | | |\n"
 "| BC-02 | 6.8 (block quote after the bullet on P4-S143, P4-S144 and P4-S146; STUDY line " + str(_i2 + 1) + "); evidence: EV-P4 s.8.3, P4-S145 | P4-S145 | YES: equal to section 2 \"as it must read after the change\", [[ ]] removed, character for character with the record's line breaks (self-check; marker \"(binding correction BC-02, binding record Rev 1)\") | | |\n\n"
 "Applied text, BC-01 (STUDY 5.2 and EV-P3 P3-S033; in the evidence file the first line carries the prefix \"- P3-S033 \" and the others a two-space indent):\n\n" + Q1 + "\n\n"
 "Applied text, BC-02 (STUDY 6.8 and EV-P4 P4-S145; same form, prefix \"- P4-S145 \"):\n\n" + Q2 + "\n\n"
 "No part checker's verdict changed either statement (P3 CHECK A: CONFIRMED for P3-S033; P4 CHECK A: CONFIRMED for\n"
 "P4-S145), so no checker correction meets a binding text; the Resolution lines in EV-P3 and EV-P4 say so.\n"),
("## 3. Notes for Claude\n\nSTATUS: IN PROGRESS\n",
 "## 3. Notes for Claude\n\nSTATUS: DONE (N-01 to N-29; 12-Dec-2026 02:44 IST)\n"),
("  sentence.\n\n## 4. Self-check\n\nSTATUS: IN PROGRESS\n",
 "  sentence.\n"
 "- N-23 (\"approved\" outside \"not approved\"; BRIEF_ASSEMBLY section 11). Literal occurrences remain: the STUDY's Related\n"
 "  documents line names \"the approved A01 to A10 records\" as BRIEF_ASSEMBLY section 8 requires (STUDY L8); the STUDY\n"
 "  section 1.5 notes (L52, L57) and P7-S131 in 19.2 (L978) quote \"answered by the approved index\" (P-6, H5-1). In the\n"
 "  evidence files the occurrences are carried texts (P6-S142, P7-S131 and the P7 revision history, the D-52 quotation\n"
 "  and the ledger's texts in EV-HO) and the evidence files' Related documents lines. None says that the STUDY or any\n"
 "  evidence file is approved. Counts per file in section 4 (INFO lines). Reported to Claude; also STUDY 1.5.\n"
 "- N-24 (STUDY section 17). The A11-U-01 to A11-U-18 numbering and grouping by subject are the assembler's: U-01 to\n"
 "  U-11 follow P7-S116 (1) to (11); U-12 to U-18 gather the parts' items P7-S116 does not name; a map at the end of\n"
 "  section 17 places every item of P1-S158, P2-S206/S207, P3-S112/S115-S118, P4-S135/S185, P5-S117 and P6-S137. No\n"
 "  item is new. Reported to Claude; also STUDY 1.5.\n"
 "- N-25 (STUDY section 18). The 197 AUDIT points (P7-S118 18, P1-S159 17, P2-S208 29, P3-AP01 to AP29 29, P4 AP-01 to\n"
 "  AP-44 44, P5 AP-01 to AP-30 30, P6 AP-01 to AP-30 30) are copied from their final texts by tools/gen_s18.py under\n"
 "  their own IDs, without an A11-AP numbering (A10's STUDY used A10-AP-nn); nothing is merged. Reported to Claude;\n"
 "  also STUDY 1.5.\n"
 "- N-26 (STUDY 1.8). The statements per question come from P1-S156 (P1's index), EV-P2 s.11.5 (P2's) and, for P3 to\n"
 "  P7, the parts' sections whose headings name the question (for A4 the inputs P4 s.8.3, P5 s.7, P6 s.6). The plan's\n"
 "  question map gives the parts. Reported to Claude; also STUDY 1.5.\n"
 "- N-27 (STUDY sections 2, 15, 16 and the 1.7 table). These are the assembler's summaries of the cited statements;\n"
 "  each sentence cites its statements; the 1.7 table's \"Result as carried\" column summarises the tests in final texts,\n"
 "  check notes and Resolution lines. Reported to Claude for the independent check.\n"
 "- N-28 (P1-S164 and P7-S133, the writers' open points). Carried as written; listed in STUDY 1.5 and named in the\n"
 "  section 19 introduction, not treated as scope questions. Reported to Claude.\n"
 "- N-29 (writes outside ASSEMBLY/). A find for files newer than A11_ASSEMBLY_START_LOG.md outside ASSEMBLY/ lists only\n"
 "  /home/user/a11_fieldwork/tools/.backup.lock (the backup script's lock) and, in /tmp, the environment's own\n"
 "  env-manager logs; /tmp's directory time changed during the run (last about 02:42 IST). The assembler's own commands\n"
 "  wrote no file there (its files were written with the Write tool or with small here-documents, which bash 5.2 passes\n"
 "  through pipes). Reported to Claude.\n\n"
 "## 4. Self-check\n\n"
 "STATUS: DONE (12-Dec-2026 02:44 IST; tools/selfcheck.py, output below, 38 PASS, 0 FAIL)\n\n"
 "```\n" + OUT + "\n```\n\n"
 "Not checkable by script and checked by reading: nothing was written outside ASSEMBLY/ by the assembler (N-29); the\n"
 "STUDY's ISSUE/MATCH lines 66 and 724 are the negations of sections 1.7 and 18; the OPEN FOR RAMA at STUDY line 55 is\n"
 "the 1.5 note on P7-S119 to P7-S128 and P7-S131; the \"approved\" occurrences are as N-23.\n"),
("## 5. Counts\n\nSTATUS: IN PROGRESS",
 "## 5. Counts\n\nSTATUS: DONE (12-Dec-2026 02:44 IST)\n\n"
 "| Evidence file | Draft statements carried | As written | Corrected | Added at check (adopted) | Not adopted | Total |\n"
 "|---|---|---|---|---|---|---|\n"
 "| EV-P1 | 164 | 133 | 31 | 4 (P1-M01 to M04) | 0 | 168 |\n"
 "| EV-P2 | 210 | 193 | 17 | 4 (P2-M01, M02, M04, M05) | 1 (P2-M03, paper mode) | 214 |\n"
 "| EV-P3 | 118 | 106 | 12 (incl. BC-01) | 5 (P3-M01 to M05) | 0 | 123 |\n"
 "| EV-P4 | 193 | 181 | 12 (incl. BC-02) | 3 (P4-M01 to M03) | 0 | 196 |\n"
 "| EV-P5 | 123 | 103 | 20 | 5 (P5-M01 to M05) | 0 | 128 |\n"
 "| EV-P6 | 143 | 130 | 13 | 3 (P6-M01 to M03) | 0 | 146 |\n"
 "| EV-P7 | 133 | 82 | 51 (39 at check, 12 at E4 only) | 2 (P7-M01, M02) | 0 | 135 |\n"
 "| Total | 1,084 | 928 | 156 | 26 | 1 | 1,110 |\n\n"
 "EV-INV: INV-S01 to INV-S10; 107 legacy files (9 A11 paths, 4,886 lines, 219,589 bytes; 98 others); 38 FH rows; 4\n"
 "unresolved names (INV-S06); matrix A 140 functions, 140 covered; matrix B 38 rows, 38 cited.\n"
 "EV-HO: 100 L1, 9 L2, 54 M1, 6 M2, 25 L4 (a), each once, and the 4 L4 (b) entries; 200 part entries (P1 11, P2 23,\n"
 "P3 36, P4 47, P5 32, P6 20, P7 31): 179 answered, 14 stays UNKNOWN (12 items), 7 pointer to; 15 with answer text or\n"
 "fields changed; 5 precision notes (C130).\n"
 "Correction ledger: 205 rows, 205 DONE, 0 CONFLICT. BC table: 2 entries applied (section 2).\n"
 "STUDY: 20 sections, 1,018 lines; 34 questions mapped (1.8); A11-U-01 to A11-U-18 (section 17); 197 AUDIT points\n"
 "(section 18); 19.1 = P7-S129, P7-S130, P7-S132.\n\n"
 "## 6. Deviations from the brief and the launch instructions\n\n"
 "- D-1 (scripts run only as `python3 -I -B .../tools/<script>.py`). Six stray interpreter invocations ran no code and\n"
 "  wrote no file: `python3 -` with empty standard input at about 01:52 IST (without -I -B), and `python3 -I -B -` with\n"
 "  an empty here-document at about 01:58, 01:59, 02:07 and 02:27 IST; and, at about 02:43 IST,\n"
 "  `python3 -I -B /home/user/a11_fieldwork/ASSEMBLY/show.py`, a path that does not exist (the script is in tools/),\n"
 "  which failed without running anything.\n"
 "- D-2 (a batch of more than 25 correction-ledger rows between saves). EV-P2: rows C039 to C066 (28) between the saves\n"
 "  of 01:35 and 01:40 IST; EV-P5: rows C104 to C129 and C131 (27) between the saves of 01:45 and 01:52 IST. No\n"
 "  15-minute gap between saves (PROGRESS_LOG.md).\n"
 "- D-3 (reading). Directory listings (`ls`) of P1/ and P7/ printed the names of the parts' start and progress logs, and\n"
 "  a listing of /tmp printed the names of files that are not the assembler's; none of those files was opened.\n"
 "- No loss of work; no write outside ASSEMBLY/ by the assembler (N-29); no change to any repository; every backup\n"
 "  printed SAVED AND VERIFIED (FINDINGS 0)."),
]
