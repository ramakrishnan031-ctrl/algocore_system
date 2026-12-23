# A16 evidence: intended-behaviour sources for the A16 AUDIT

**Status:** {{STATUS_IS}}
**Date:** 2026-12-23
**Revision history:** {{REVHIST_IS}}
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A16's scheduler, registry, heartbeats, markers and watchers, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A16 behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone with grep, sed and read-only `git` commands; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no broker, scanner, webhook or other endpoint was contacted and no web page was read for this file. Project records: algocore_system `main` at `7696aa926c598c6e69f93499576c0dd7fbd2ddc8` (written `7696aa92`), read only.
**Related documents:** the A16 STUDY (`A16_STUDY_2026-12-23.md`) and its five evidence files, cited for what they record, never as intent; `A16_AUDIT_2026-12-23.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the families; rows from IS-323 on were added after the independent check and stand at the end of their family. Line numbers are at `970aabf3`; a path that begins with `NEW:` is a file of algocore_system at `7696aa92`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines ({{N_IS}} rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out.
- "Cited by" lists the AUDIT records that name the row, and "section 4" where the table of section 4 of this file names it; a script filled it. A row without a record says so.
- Short names are those of the AUDIT, section 1.7. No account identifier, server address or machine path is reproduced: where a cited document contains one, the row says only what the passage is about.

## 2. Sources by family

{{IS_TABLES}}

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

{{IC_TABLE}}

Conflicts of earlier topics that A16 uses keep their numbers: A04 IC-18 (the days on which the token file is deleted; IC-09 here) and A07 IC-009 (the claims about the strategy table; CW-20).

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them. They are HISTORICAL and are not decisions of this project.

{{RAMA_TABLE}}

What the Open Issues Register records of Rama's answers on A16's subject in this project stands in the rows IS-310 to IS-322 and in the entries of the AUDIT's section 10.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/cron_registry.yaml` with its comments; the settings that the officer reads; excluded: the files of D-07 | section {{S_CFG}} |
| Documents: manuals, legacy technical records, README files | the configuration guide, `docs/SYSTEM_MAP.md`, `PATHS.md`, the project description, the runbooks for operation, deployment and recovery, the crash-test documents, the engineering rules | sections {{S_DOC}} |
| Comments and docstrings | A16's nine files, the hooks and units, the entries of the scheduled programs, the schema and the store | sections {{S_COM}} |
| Function and variable names | `critical_miss`, `expected_heartbeat_jobs`, `eod_report_time`, `effective_detection_method`, `skip_if_non_trading_day`: used where a text explains them | sections {{S_COM}} |
| Log and alert texts | the drift check's good message, the watchdog's line, the officer's fixed lines, the hook's output | sections {{S_COM}} |
| Earlier recorded decisions | the notes of July and August 2026, `docs/decisions/`, the approval of the layouts; no locked decision speaks about the scheduler (SI-S041) | sections {{S_DEC}} |
| Tests, read by name | `tests/unit/`: names and texts as stated expectations; none was run | section {{S_TST}} |
| Rama's answers in this project | the Open Issues Register; the A07 record | section {{S_PRJ}} |
