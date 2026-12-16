## 3. Intended-behaviour sources and conflicts (summary)

Made by script (ASSEMBLY/tools/sec3.py) from the intent-sources file, evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md, which holds every source in full (file:lines, key, record or decision; date; the quoted words; label; the parts and records citing it), the conflicts between sources (IC numbers), Rama's recorded intent (RS numbers), the coverage of the Document 04 section 5.1 families and the mapping of every local intent-source ID to its IS number. The records of sections 5 to 11 cite IS numbers. Every legacy source is HISTORICAL; a committed configuration value is FACT about the file only; code is never an intent source for itself; no source is chosen over another here beyond what a record states.

### Counts

| Subsection of the intent-sources file | IS numbers |
|---|---|
| 2.1 Sources cited by two or more parts | 20 |
| 2.2 AU1 | 51 |
| 2.3 AU2 | 65 |
| 2.4 AU3 | 48 |
| 2.5 AU4 | 80 |
| 2.6 AU5 | 60 |
| 2.7 AU6 | 46 |
| 2.8 AU7 | 44 |
| 2.9 Sources first found at the checks | 90 |
| Total (IS-001 onward, without gaps) | 504 |

IS numbers run from IS-001 to IS-504; gaps: none.

| Kind (as the file's rows give it) | IS rows |
|---|---|
| code text (comment, docstring or name) | 132 |
| docstring | 105 |
| document | 87 |
| configuration | 68 |
| comment | 53 |
| log or alert text | 31 |
| test (stated expectation) | 25 |
| earlier project record | 3 |

| Label (first label word of the row) | IS rows |
|---|---|
| HISTORICAL | 501 |
| project record | 3 |

| Part | Local IDs of the writer (AU<k>-IS-nnn) | Local IDs added at the check (AU<k>C-IS-nnn) | Retired |
|---|---|---|---|
| AU1 | 55 | 12 | AU1C-IS-010 |
| AU2 | 71 | 19 | AU2C-IS-011, AU2C-IS-015 |
| AU3 | 48 | 19 | none |
| AU4 | 88 | 6 | AU4-IS-069 |
| AU5 | 67 | 14 | none |
| AU6 | 47 | 16 | AU6-IS-040 |
| AU7 | 54 | 13 | none |
| Total | 430 | 99 | 5 |

Local IDs: 529 in all, each in one row of the intent-sources file's section 6. Retired (mapped to "retired" and left as written in the text): AU1C-IS-010, AU2C-IS-011 and AU2C-IS-015 (RESOLUTION 8.6), and AU4-IS-069 and AU6-IS-040, two numbers the AU4 and AU6 writers left unassigned (no source carries them; intent-sources file 1.2).

### Conflicts between sources and Rama's recorded intent

Conflicts between sources: 30 (IC-001 to IC-030), one per record whose text states a conflict between sources, side by side and none chosen (intent-sources file, section 3). By record: IC-001 FP-06 (AU1); IC-002 FP-18 (AU1); IC-003 FP-19 (AU1); IC-004 FP-40 (AU1); IC-005 FP-20 (AU1); IC-006 RQ-01 (AU2); IC-007 RQ-05 (AU2); IC-008 RQ-12 (AU2); IC-009 RQ-15 (AU2); IC-010 RQ-21 (AU2); IC-011 SB-03 (AU3); IC-012 SB-19 (AU3); IC-013 SB-27 (AU3); IC-014 SB-02 (AU3); IC-015 SB-46 (AU3); IC-016 XF-09 (AU4); IC-017 GT-33 (AU5); IC-018 SH-01 (AU6); IC-019 SH-02 (AU6); IC-020 SH-04 (AU6); IC-021 SH-09 (AU6); IC-022 SH-11 (AU6); IC-023 SH-14 (AU6); IC-024 SH-15 (AU6); IC-025 SH-16 (AU6); IC-026 SH-46 (AU6); IC-027 SH-47 (AU6); IC-028 LC-05 (AU7); IC-029 LC-08 (AU7); IC-030 LC-16 (AU7).

Rama's recorded intent: 15 rows (RS-01 to RS-15), the project's records of Rama's decisions and answers and the legacy texts that attribute a decision to Rama (HISTORICAL accounts), as the parts cite them (intent-sources file, section 4). No Rama statement was asked for or obtained in this AUDIT; draft questions for Rama stay in each part's section n.8, not asked.

Stale or contradictory sources are named in the records that rely on them (field "Intended behaviour and source"), with the later-dated or naming source where a record finds one ("MATCH with a recorded conflict"); RESOLUTION 8.4 governs legacy decision records (SB-02, SB-46) and legacy assessments (GT-18).

### Coverage of the Document 04 section 5.1 families

Every family was searched by every part and again by its check (level 2 of three; plan REV1 6.6); the search records are each part's section n.1.3 and each check's section D (summarised in the intent-sources file, section 5).

| Family | Parts with a search entry | IS numbers named in the checks' additions ("Added at the checks") |
|---|---|---|
| Configuration by key (YAML, schema comments, loaders) | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 7 |
| Environment variables (by name only) | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 0 |
| Strategy files | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 0 |
| Documents and legacy technical records | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 13 |
| Comments and docstrings | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 11 |
| Function and variable names | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 0 |
| Log and alert texts | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 1 |
| Tests (stated expectations only; never run) | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 9 |
| Earlier approved records and registers | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 3 |
| Rama's recorded intent | 7 (AU1, AU2, AU3, AU4, AU5, AU6, AU7) | 4 |

