# A20 evidence: intended-behaviour sources for the A20 AUDIT

**Status:** {{STATUS_IS}}
**Date:** 2026-12-24
**Revision history:** {{REVHIST_IS}}
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of the legacy pre-flight: its three phases, its 64 checks, its repairs, its result file, its reports and their delivery, the hook that starts a missed phase, its declared times and the script that it replaced, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A20 subjects.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone and from a plain copy of it without the excluded files, with text searches, scripts that read the files as text, and read-only `git` commands; `config/accounts.csv`, `.env*`, `*.local.yaml` and `*token*.json` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no machine, broker, scanner, webhook, mail or messaging service was contacted and no web page was read for this file. Project records: algocore_system `main` at `10ee3054d00cd3d2ab1895ae59ee04c49599a4d8` (written `10ee3054`), read only.
**Related documents:** the A20 STUDY (`A20_STUDY_2026-12-24.md`) and its five evidence files, cited for what they record, never as intent; `A20_AUDIT_2026-12-24.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the groups. Line numbers are at `970aabf3`. A path that begins with `CM:` is the message of the commit with that short hash, its lines counted from the title; a path that begins with `NEW:` is a file of algocore_system at `10ee3054`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4).
- Quoted words stand in the named file at the named lines. A script compared every row with those lines ({{N_IS}} rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out.
- The word "pre-flight" also names other things in the legacy texts: A06's scanner script (`scripts/preflight_scanner_check.py`), the first steps that the trading program takes for each signal, its checks at the start, A17's `scripts/deploy_preflight.py`, and the steps before a stop or a deployment. Passages about those were not taken. Texts on A20's subject that do not use the word were looked for by the hours (08:30, 09:14, 09:15, 09:20), by "readiness", "healthcheck", "sentinel" and the name of the result file.
- "Cited by" lists the AUDIT records that name the row, the conflicts (IC), "AUDIT 4.3" where the AUDIT's table of register entries names it, "AUDIT 7.6" where its observations do, and "section 4" where the table of section 4 of this file does; a script filled it. A row without a record says so.
- Short names are those of the AUDIT, section 1.7; those that only this file uses: SMAP `docs/SYSTEM_MAP.md`, PTH `PATHS.md`, CGU `docs/CONFIG_GUIDE.md`. No account label, address or machine path is reproduced: where a cited text contains one, the row leaves it out or says only what the passage is about.

## 2. Sources by group

{{IS_TABLES}}

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

{{IC_TABLE}}

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them. They are HISTORICAL and are not decisions of this project.

{{RAMA_TABLE}}

What the Open Issues Register records of Rama's answers on A20's subject in this project stands in the rows IS-260 to IS-269 and in the AUDIT, section 4.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | `config/preflight.yaml` and the three entries of `config/cron_registry.yaml` with their comments; the settings that rows of checks read, at the lines cited in the AUDIT; excluded: the files of D-07 | section {{S_CFG}} |
| Documents: manuals, legacy technical records, README files | `docs/SYSTEM_MAP.md`, `PATHS.md`, `docs/CONFIG_GUIDE.md`, the two README files of the samples of 21-Jun-2026; the runbooks, the guides for deployment, incidents and recovery and the list of expected alarms, none of which uses the word | sections {{S_DOC}} |
| Comments and docstrings | A20's 21 files; the readers of the result, the schema, the health answer, the auditor and the logger at the interface; the monitor of 08:20; the messages of the commits that built and changed the package | sections {{S_COM}} |
| Function and variable names | `open_positions_at_start`, `long_strategies_enabled`, `log_rotation`, `overall_status`, `SAFE_FIX_ACTIONS`: used where a text explains them | sections {{S_COM}} |
| Log and alert texts | the texts of the results of the checks, the subjects and the banner | sections {{S_COM}} |
| Earlier recorded decisions | the audit notes, designs and lists of July and August 2026; two notes on the watchman service, of 03-Jul and 03-Sep-2026; the samples of 21-Jun-2026 | sections {{S_DEC}} |
| Tests, read and not run | the test files that name the package: names, and the text at the lines cited, as stated expectations | section {{S_TST}} |
| Rama's answers in this project | the Open Issues Register | section {{S_PRJ}} |
