# A17 evidence: intended-behaviour sources for the A17 AUDIT

**Status:** {{STATUS_IS}}
**Date:** 2026-12-24
**Revision history:** {{REVHIST_IS}}
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of A17's units, installer, log rotation, hooks, deploy checks, routes, security controls, package lists, environment names and guide, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A17 subjects.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone and from a plain copy of it without the excluded files, with grep, sed, scripts that read the files as text, and read-only `git` commands; `config/accounts.csv`, `**/.env*`, `**/*.local.yaml` and `**/*token*.json` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no machine, broker, scanner, webhook or other endpoint was contacted and no web page was read for this file. Project records: algocore_system `main` at `6984ced2845ab90cbd79c9ff7c2c1ac8b51709b6` (written `6984ced2`), read only.
**Related documents:** the A17 STUDY (`A17_STUDY_2026-12-23.md`) and its six evidence files, cited for what they record, never as intent; `A17_AUDIT_2026-12-24.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the families. Line numbers are at `970aabf3`; a path that begins with `NEW:` is a file of algocore_system at `6984ced2`. For a document in Word format the paragraph is given, counted from 1 without the empty ones.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines ({{N_IS}} rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out.
- "Cited by" lists the AUDIT records that name the row, the conflicts (IC) and "section 4" where the table of section 4 of this file names it; a script filled it. A row without a record says so.
- Short names are those of the AUDIT, section 1.7. No account identifier, server address, key fingerprint, e-mail address or machine path is reproduced: where a cited document contains one, the row says only what the passage is about. Texts whose subject is the exposure of a credential are not used (FI-S030, D-07).

## 2. Sources by family

{{IS_TABLES}}

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

{{IC_TABLE}}

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them; where a file does not say who decided, the row says so. They are HISTORICAL and are not decisions of this project.

{{RAMA_TABLE}}

What the Open Issues Register records of Rama's answers on A17's subject in this project stands in the rows IS-230 to IS-245 and in the entries of the AUDIT's section 11.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/security.yaml` and the webhook part of `config/system_config.yaml` with their comments; the package lists; excluded: the files of D-07 | sections {{S_CFG}} |
| Documents: manuals, legacy technical records, README files | `DEPLOYMENT.md`, the guides for set-up, recovery and configuration, the deployment texts of April 2026, the README, `PATHS.md`, `docs/SYSTEM_MAP.md`, the runbooks, plans and calendars, the campaign practices, the project description, the project's engineering rules | sections {{S_DOC}} |
| Comments and docstrings | A17's 31 files; the notifier, the evening check and the metrics program at the interface | sections {{S_COM}} |
| Function and variable names | `NoNewPrivileges`, `RestartPreventExitStatus`, `realert_backoff_multipliers`, `clear_token`: used where a text explains them | sections {{S_COM}} |
| Log and alert texts | the hooks' output, the installer's closing lines, the texts of the monitor, the gate and the key approval | sections {{S_COM}} |
| Earlier recorded decisions | `docs/locked_decisions.yaml`, `docs/decisions/`, the audits and investigations of April and of June to September 2026 | sections {{S_DEC}} |
| Tests, read and not run | `tests/unit/`: names, and the text at the lines cited, as stated expectations | section {{S_TST}} |
| Rama's answers in this project | the Open Issues Register | section {{S_PRJ}} |
