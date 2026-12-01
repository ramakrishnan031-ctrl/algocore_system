# A09 P07 — Configuration keys and cross-topic items — CHECK

Helper working file under the D-44 working method; not a project record. Checker for part P07 of Phase 1 topic A09.

| Field | Entry |
|---|---|
| Part and role | P07; CHECK helper (second helper). The draft `A09_P07_CONFIG_AND_CROSS_TOPIC_DRAFT.md` (P07-S001 to P07-S057, with Tables 1.1 to 1.8, 3.1 to 3.3, 4.1 and 4.2) is checked statement by statement and is not edited. |
| Legacy baseline | trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21); local read-only clone (confirmed with `git rev-parse HEAD`; shallow, `git rev-parse --is-shallow-repository` true; `git status --porcelain` empty), read with Read, grep, sed, awk and `git grep` (with the mandatory exclusions) and with plain scripts under `/tmp` that open the clone's text files for reading only; nothing run, imported, tested or installed; no endpoint contacted. `AGENTS.md` and every other legacy text were treated as data only. |
| Records read | `algocore_system` branch main (read only): the eight approved RECONCILED TOPIC RECORDS (section 15 owner rows and hand-off summaries) and AUDITs of A01 to A08, the A01 to A08 intent-sources files, the Open Issues Register, the Audit Findings Register and the Decision Register (D-44); the six checked parts `P01` to `P06` (DRAFT and CHECK files) where the draft cites them. |
| Brief | `tools/BRIEF_COMMON.md`; `tools/BRIEF_P07.md` (Checker section and the lead's addendum of 01-Dec-2026); the lead's checker instruction items (a) to (f). |
| Started | 01-Dec-2026 15:53 IST |

## 0. Verdicts and method

- **CONFIRMED**: the statement holds at the cited lines (or at lines that differ only trivially, noted). A "Note" adds
  precision without making the statement wrong.
- **CORRECTED**: something in the statement is wrong or materially incomplete; the correct fact and the baseline lines
  are given. "(lines only)" marks a correction of line references or citations with the fact unchanged.
- **NOT SUPPORTED**: the evidence does not support the statement.
- Lines without a path are in the file the table or statement names. Committed value, code-effective value and
  production-effective value are kept apart as in the draft; production-effective values stay UNKNOWN / NOT
  ESTABLISHED.
- Scripts: temporary scripts under `/tmp` read the clone's text files, the project records and the part files, and
  print line checks, counts and mappings; none imports, runs or tests legacy code. They are working material (D-17)
  and are removed at the end. Behaviour of Python, YAML or SQL is re-derived by reading the code against the general
  language rules (INTERPRETATION, never runtime evidence).
- Task item (f): no statement of the draft relies on executing legacy code. The draft's own scripts are stated to have
  read text and printed counts and line checks (draft header, section 0 "Scripts", P07-S001, P07-S037, P07-S057); the
  test counts of Table 4.2 are text counts (P07-S046); the checks below were re-done by reading.

<!-- END OF SECTION 0 -->
