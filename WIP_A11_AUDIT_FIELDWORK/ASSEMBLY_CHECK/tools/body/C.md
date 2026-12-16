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
