# A09 ASSEMBLY — CHECK OF THE ASSEMBLY (second helper)

Working file of the read-only assembly checker, 01-Dec-2026 (IST), under Rama's assembly decision of 01-Dec-2026 (a
helper assembles, a second helper checks the assembly, Claude then checks it independently). Not a project record: it is
kept on the temporary branch `wip/a09-fieldwork` only and is not to be committed (D-17). The checker edits nothing it
checks; Claude applies the corrections in the independent check.

| Field | Entry |
|---|---|
| Role | CHECK of the assembly (BRIEF_ASSEMBLY.md, last section) |
| Checked | `ASSEMBLY/A09_STUDY_2026-12-01.md` (904 lines); the nine files in `ASSEMBLY/evidence/`; `ASSEMBLY/ASSEMBLY_NOTES.md` |
| Against | the seven checked parts (`P01` to `P07`: each a DRAFT and a CHECK; the CHECK governs); the legacy code where a STUDY sentence re-reads it (local read-only clone at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read with Read, grep, `git grep` with the four mandatory exclusions, sed and `wc`); the governing records in algocore_system `main` @ `a4a2c12` (read only); ChatGPT's A09 direction, Revision 3 (`tools/CHATGPT_A09_DIRECTION_REV3.txt`) |
| Method | Scripts (Python, `python3 -I`, in `/tmp`, removed at the end) parse every statement of the 7 DRAFT, 7 CHECK and 7 evidence files and every citation of the STUDY; each STUDY unit (bullet, paragraph or table row) was read against the full text of the statements it cites; flagged units were re-read by hand. Nothing in the legacy clone was written, run, imported or tested; no endpoint was contacted; nothing was written to algocore_system |
| Started | 01-Dec-2026 17:37 IST |

Verdict key: **CONFIRMED** (the sentence or group is supported by the statements or records it cites, with the label they
carry); **CORRECTED** (exact replacement text given; Claude applies it); **NOT SUPPORTED** (the cited evidence does not
support it). "Minor" marks a correction of wording, pointer or count that leaves the substance; "substantive" marks a
wrong fact, label or boundary.

## 1. The STUDY, section by section

(pending)

## 2. The evidence files

(pending)

## 3. Completeness scripts

(pending)

## 4. The assembler's doubts 1 to 7 (ASSEMBLY_NOTES, section 5)

(pending)

## 5. Labels and records

(pending)

## 6. Identifiers

(pending)

## 7. Residual doubts for Claude

(pending)
