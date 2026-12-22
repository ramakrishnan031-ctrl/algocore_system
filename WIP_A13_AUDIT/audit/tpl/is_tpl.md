# A13 evidence: intended-behaviour sources for the A13 AUDIT

**Status:** {{STATUS_IS}}
**Date:** 2026-12-22
**Revision history:** {{REVHIST_IS}}
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A13's kill switch, breakers, flatten, halt, resume and recovery code, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A13 behaviour.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone with grep, sed and read-only `git` commands; Claude excluded `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` from every search and opened none of them (D-07; for the helpers see the AUDIT, section 13.2); nothing in the clone was written, run, imported, tested or installed; no broker, scanner, webhook or other endpoint was contacted and no web page was read. Project records: algocore_system `main` at `42ea5a156b01ee3ff134f3d846686187193662d3` (written `42ea5a15`), read only.
**Related documents:** the A13 STUDY (`A13_STUDY_2026-12-22.md`) and its five evidence files, cited for what they record, never as intent; `A13_AUDIT_2026-12-22.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of near passages of one file, with one subject. Numbers have gaps between the families. Line numbers are at `970aabf3`; a path that begins with `NEW:` is a file of algocore_system at `42ea5a15`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines ({{N_IS}} rows, no difference left). In quotations the signs ₹, ≥, ⇒, arrows and long dashes can be written Rs, >=, =>, -> and --, and markup is left out. A Word file has no line numbers: "par." counts its paragraphs from 0, empty ones included.
- "Cited by" lists the AUDIT records and sections that name the row; a script filled it.
- Short names are those of the AUDIT, section 1.7. No account identifier, server address or machine path is reproduced: where a cited document contains one, the row says only what the passage is about.

## 2. Sources by family

{{IS_TABLES}}

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

{{IC_TABLE}}

Conflicts of earlier topics that A13 uses keep their numbers: A01 IC-27, IC-28, IC-43, IC-48, IC-56, IC-57, IC-59, IC-64, IC-65 (IS-193); A04 IC-19; A12 IC-07 to IC-21 (IS-194).

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama. They are HISTORICAL and are not decisions of this project.

{{RAMA_TABLE}}

What the Open Issues Register records of Rama's answers on A13's subject in this project stands in the entries of the AUDIT's section 10.3 (the rows IS-180 to IS-191 give the register lines of a part of them). Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/system_config.yaml` and the two files that A13's limits name; excluded: the files of D-07 | section {{S_CFG}} |
| Documents: manuals, legacy technical records, README files | the operator documents, `docs/SYSTEM_MAP.md`, the pending lists, the crash-test documents | sections {{S_DOC}} |
| Comments and docstrings | A13's three files, the callbacks, the start and stop steps, the texts of other topics that speak about a kill | sections {{S_COM}} |
| Function and variable names | `is_active`, `record_success`, `clear_stale_state`, `auto_clear_scheduled_kill`, `drain_flatten`, `auto_resume_kill_switch`: used where a text explains them | sections {{S_COM}} |
| Log and alert texts | the closing lines of the flatten, the messages of the callbacks, the answers of the two scripts | sections {{S_COM}} |
| Earlier recorded decisions | `docs/locked_decisions.yaml`, `docs/v2_design_spec.md`, `docs/decisions/`, the dated notes | sections {{S_DEC}} |
| Tests, read by name | `tests/unit/`, `tests/integration/`: names as stated expectations; none was run | section {{S_TST}} |
| Rama's answers in this project | the Open Issues Register, the Decision Register | section {{S_PRJ}} |
