# A14 evidence: intended-behaviour sources for the A14 AUDIT

**Status:** {{STATUS_IS}}
**Date:** 2026-12-25
**Revision history:** {{REVHIST_IS}}
**Purpose and scope:** The inventory of the admitted sources that state or imply the intended behaviour of the legacy alerts: the severity steps and the ways of sending, the alert files, the record of a send, the alerts about scheduled jobs, the notices of the MIS square-off, the watcher that mails alert files and its service, the settings of all of them, and the words at the places that call them, as the AUDIT found and cited them; the conflicts between those sources, side by side, none chosen; and Rama's recorded intent on A14 subjects.
**Source:** trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (written `970aabf3`), read from the local read-only clone and from a plain copy of it without the excluded files, with text searches, scripts that read the files as text, and read-only `git` commands; `config/accounts.csv`, `.env*`, `*.local.yaml`, `*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt` were excluded from every search and none of them was opened (D-07); nothing in the clone was written, run, imported, tested or installed; no machine, broker, webhook, mail or messaging service was contacted and no web page was read for this file. Project records: algocore_system `main` at `8c7fcaa09e99034b4bfea082ab860d86d216f700` (written `8c7fcaa0`), read only.
**Related documents:** the A14 STUDY (`A14_STUDY_2026-12-24.md`) and its seven evidence files, cited for what they record, never as intent; `A14_AUDIT_2026-12-25.md`, which cites these rows as IS-nnn and IC-nn.

## 1. Scope and method

- One IS number stands for one passage, or a group of passages with one subject. Numbers have gaps between the groups. Line numbers are at `970aabf3`. A path that begins with `MSG:` is the message of the commit with that short hash, its lines counted from the title; a path that begins with `NEW:` is a file of algocore_system at `8c7fcaa0`.
- Every legacy source is HISTORICAL as a source of intent: it says what someone intended at the time. A comment or docstring describes intent; the code itself is the actual behaviour. A sentence that a legacy file attributes to Rama is a HISTORICAL legacy attribution, not a decision of this project (section 4). The groups 2.11 to 2.13 also hold passages that tell what was done or seen; they are taken where the question is what was wanted, or what arrived (IC-11), and they prove nothing about the baseline.
- Quoted words stand in the named file at the named lines. A script compared every row with those lines ({{N_IS}} rows, no difference left). In quotations long dashes, arrows and line breaks can be written in a simpler form, and markup is left out. Three dots in a quotation stand for left-out words.
- The word "alert" also names other things in the legacy texts: the signals that the scanner sends to the trading program, and the price alerts of the broker. Passages about those were not taken. Texts on A14's subject were looked for by the names of A14's files, functions, settings and variables, by "Telegram", "sentinel", "e-mail", "SMTP", "notify", "severity" and the names of the severity steps, and by the numbers of the locked decisions.
- "Cited by" lists the AUDIT records that name the row, the conflicts (IC), the sections of the AUDIT that name it beside its records, and "section 4" where the table of section 4 of this file does; a script filled it. A row without a record says why it has none.
- Short names are those of the AUDIT, section 1.7. Those that only this file uses: LDC `docs/locked_decisions.yaml`; M24 `docs/web_claude/01_module_instructions/module_24_alerts_trio.txt` (the build instruction of the alert files); TWL `docs/web_claude/04_post_build_ops/task2b_telegram_whitelist.txt` (the instruction on the channels); CGU `docs/CONFIG_GUIDE.md`; EXA `docs/expected_alarms.md`; MPC `docs/monitoring_prevention_checklist.md`; V2S `docs/v2_design_spec.md`; SMAP `docs/SYSTEM_MAP.md`; PTH `PATHS.md`; DPL `DEPLOYMENT.md`; SCH `core/schema.sql`; REG `config/cron_registry.yaml`; LVP `scripts/liveness_probe.py`.
- No account label, address, chat identifier or machine path is reproduced: where a cited text contains one, the row leaves it out or says only what the passage is about. Texts that hold or describe credential values were not looked for and are not cited (D-07).

## 2. Sources by group

{{IS_TABLES}}

## 3. Conflicts between sources (IC)

No source is chosen here. "Recorded in" names the AUDIT records.

{{IC_TABLE}}

## 4. Rama's recorded intent

The legacy files attribute these statements to Rama or name Rama in them. They are HISTORICAL and are not decisions of this project.

{{RAMA_TABLE}}

What the Open Issues Register records of Rama's answers on A14's subject in this project stands in the rows IS-345 to IS-358 and in the AUDIT, section 4.3. Those entries keep their status.

## 5. Coverage of the families of Document 04, section 5.1

| Family | Searched | Rows |
|---|---|---|
| Configuration (YAML, JSON, CSV, environment variables by key) | the alert part of `config/system_config.yaml` with its comments and the settings classes behind it; the times of the square-off; the list of jobs with its comments; excluded: the files of D-07 | sections {{S_CFG}} |
| Documents: manuals, legacy technical records, README files | the locked decisions; the build instructions; the map of the system, the list of places, the guide to the configuration, the deployment guide, the incident guide, the foundation rules, the assumptions, the list of expected alarms, the checklist against silent failures and the first design of a second version; the operator's own documents belong to no topic (index rule 11) and are cited only through these texts | sections {{S_DOC}} |
| Comments and docstrings | A14's eight files; the places of other files that call them, start them or read what they leave | sections {{S_COM}} |
| Function and variable names | `write_sentinel`, `email_fallback`, `from_env`, `delivered`: used where a text explains them | sections {{S_COM}} |
| Log and alert texts | the texts of the calls, of the alert files and of the mails; the lines that record a send | sections {{S_LOG}} |
| Earlier recorded decisions | the locked decisions G8, CR1 to CR10, TG1 to TG8, TG10 to TG12 and AW1 to AW11 (TG9 is on the paper mode, which this project does not study); the messages of 25 commits; the audit notes, designs, hand-overs and lists of July and August 2026 | sections {{S_DEC}} |
| Tests, read and not run | the test files on A14's files, by name and at the lines cited, as stated expectations | section {{S_TST}} |
| Rama's answers in this project | the Open Issues Register | section {{S_PRJ}} |
