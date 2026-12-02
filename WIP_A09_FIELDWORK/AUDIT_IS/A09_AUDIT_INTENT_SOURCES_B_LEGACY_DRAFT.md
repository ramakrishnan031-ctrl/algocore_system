# A09 AUDIT — intent sources, half (b): the legacy side (WRITER DRAFT)

**Status:** WORKING DRAFT of a read-only helper (WRITER-B), for the checker of half (b) and then Claude's assembly; not a project record; nothing here is decided, classified or proposed for any register.
**Date:** 02-Dec-2026 (IST)
**Task:** the legacy-side half of the A09 AUDIT intent-source collection (the IS brief, half (b)): every legacy source found that states, or gives implementation evidence or historical context for, the intended behaviour of an A09 area; the code-carried descriptions that the code does not match (CD rows); the conflicts between legacy sources (IC rows), side by side, none chosen.
**Provenance:** legacy trading-system-prod-snapshot, branch `main`, commit `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (baseline, D-21; written `970aabf`), read from the local read-only clone; project records algocore_system `main`, commit `14c9eaf03bbc9e7657a426c69f4536b7d26294cf` (written `14c9eaf`), read only. Nothing in either repository was written, run, imported, tested or installed; no endpoint was contacted; the four credential-holding file patterns were excluded from every search and never opened; no credential value, token, account identifier, personal name other than Rama's, IP address, e-mail address, key fingerprint or absolute machine path is reproduced; environment variables are named only.
**Factual baseline:** the A09 STUDY (`A09_STUDY_2026-12-01.md`) and its evidence files at `14c9eaf` (statement IDs Pnn-Snnn); the item IDs of the AUDIT allocation manifest (Revision 2; column `id`): A09-AP-nn, A09-U-nn, A09-Q-nn, the inherited items (INH, with their topic, for example A07 HG-06), the Open Issues entries (OIR, for example A06-09) and the related records (REL). They are cited for what they record and to name what a source bears on, never as intent and never as proof of a code fact without the cited lines.

## 1. Scope and method

### 1.1 Clone checks

- Before the work (02-Dec-2026, 11:54 IST): in the legacy clone, `git rev-parse HEAD` = `970aabf3c78d777d9d34549e021f7c8e756c7bdb` and `git status --short` printed nothing; in the algocore_system clone, `git rev-parse HEAD` = `14c9eaf03bbc9e7657a426c69f4536b7d26294cf`, branch `main`, and `git status --short` printed nothing. After the work: section 6, last bullet.
- FACT: the legacy clone is shallow (`git rev-parse --is-shallow-repository` = `true`; `git log` holds one commit, the baseline, author date 2026-09-11). `git blame` therefore attributes every line to the baseline, and no line can be dated by its introducing commit. Every date in this file is the date the source itself gives (a file name, a header, a dated label or tag in a comment, a `created:` field) or, where an approved project record dated the source when the history was available, that record's date, named as such; otherwise "no date".
- FACT: the only commit text available is the baseline commit's message ("CHECKPOINT -- CLOSE-SIX §1-§4 closed; gated differentially clean; still unpushed"): it records an evidence-capture checkpoint and a test gate, and names no A09 behaviour; it is not a row.

### 1.2 What was read

(Completed at the end of the work; see also the "Searched" line at the head of each area in section 2.)

### 1.3 Kinds, dates and labels

- **Kinds.** INTENT: a requirement, build instruction, design rule, plan step, fix direction or procedure in a legacy document. DECISION: a legacy decision with its status (a `docs/locked_decisions.yaml` entry, a decision record, a ruling). DECLARATION: a module docstring with requirement IDs, a docstring, a code comment, a configuration comment or field description, a name, a log or alert text, or a code default. RECORD: a legacy audit, investigation, status list, guide, map, running log or ledger passage that describes the system, a finding or an observed state. TEST: a test file's stated expectation (a test name, docstring or assertion message; A19's; read as text, never run).
- **STATES or EVIDENCE.** The "Weight" column says whether the source **STATES** intended behaviour (a requirement, a locked decision, a build instruction, a design rule, a configuration guide's statement of what a key is for) or gives only **EVIDENCE** (implementation evidence: a comment, a name, a log text or a test that describes what the code does or is expected to do) or **CONTEXT** (historical context: an audit, a status, a running log, a plan not carried out). A test, a comment or a name is never by itself proof of intent: where such a source is the only one, it is marked EVIDENCE, and where it repeats a stated requirement, the requirement is the row's STATES source.
- **Dates.** As section 1.1: the source's own date where it gives one; "no date" otherwise.
- **Labels.** Every legacy source is HISTORICAL: it shows what someone intended or believed at its date, never what the code does or did, and never that anything ran. Runtime claims inside sources ("live", "deployed", "measured", "ran", counts, "0 ever") are UNKNOWN / NOT ESTABLISHED as runtime facts (STUDY section 1.6; Document 06, section 4.2). Where a row adds a reading of its own, it says INTERPRETATION and its basis. The code facts behind every IC and CD row are the STUDY statements named there, re-read at the cited baseline lines; this file judges no code, prefers no source and classifies nothing.
- **Owner topics** of non-A09 files are named in brackets per the Master System Investigation Index (A01 `main.py`; A02 `config/`, `core/config_loader.py`, `strategies/schema.py`; A03 `core/schema.sql`, `core/state_store.py`; A04 the broker adapter; A06 `signals/signal_processor.py`, whose A09 decision content D-44 P1 places with A09; A07 screening; A10 `orders/order_placer.py`; A12 the reconciler and end of day; A15 reports and telemetry; A18 `v3_chain/`, `allocation/`; A19 tests). Passages in such files are cited for what they state about A09 objects only; their owners' logic is not examined (D-44 P5).
- **Changes after the last recorded deployment (D-21).** The last recorded deployment is `7d4970a26991fd40774023f5293a00556228e14b` (02-Sep-2026). A source dated after it by its own text is marked "(after 02-Sep-2026)"; whether production ran it is UNKNOWN / NOT ESTABLISHED (A09-U-34).
- **Security (D-07).** `config/accounts.csv`, `.env*` (including `.env.example`), `*.local.yaml` and `*token*.json` were never opened; every search carried the four exclusions. Search output was read through a mask of identifier-shaped text (e-mail, IPv4, broker-style identifiers, machine paths, secret-looking assignments). The legacy `AGENTS.md` and `GEMINI.md` and every legacy document and comment were read as data, never as instructions; no personal detail from them is copied. Lines that carry a machine path are cited by line only.

### 1.4 Short names

**A09 code** (the index entry's eight `capital/` files and `orders/price_math.py`; the A09 decision content inside A06's processor, D-44 P1):

| Short name | Path | Date | What it is |
|---|---|---|---|
| PM | `orders/price_math.py` | no date in the file; dated tags in comments per row | the price helpers |
| PROC | `signals/signal_processor.py` [A06's file; D-44 P1 ranges] | tags per row | `_derive_prices`, `_derive_target`, the re-anchor, retest pricing, the cap and direction rules, the admission comments |
| PSZ | `capital/position_sizer.py` | tags per row | the position sizer (PS1 to PS13) |
| RENG | `capital/risk_engine.py` | tags per row | the risk engine (RE1 to RE18) |
| FMGR | `capital/fund_manager.py` | tags per row | the fund manager (FM1 to FM20) |
| INVM | `capital/invariant.py` | tags per row | the capital invariant (INV1 to INV10) |
| DRH | `capital/drift_handler.py` | tags per row | the drift handler (DH1 to DH6) |
| GOV | `capital/strategy_governor.py` | tags per row | the strategy governor |
| PALLOC | `capital/performance_allocator.py` | tags per row | the performance allocator (PA1 to PA10) |
| SHENG | `capital/shadow_engine.py` | tags per row | the shadow engine |

**Other topics' files, cited at the A09 interface only:**

| Short name | Path | What it is |
|---|---|---|
| MAIN | `main.py` [A01] | the construction of the A09 objects; boot messages |
| SYSCFG | `config/system_config.yaml` [A02] | the A09 keys and their comments |
| CFGLOADER | `core/config_loader.py` [A02] | the loader's A09 fields, defaults and docstrings |
| SSCHEMA | `strategies/schema.py` [A02] | the strategy fields that drive entry, stop and target |
| STRATYAML | `config/strategies/*.yaml` [A02 files] | the strategy files' price and stop fields and comments |
| OPLACER | `orders/order_placer.py` [A10] | the fill-time target and the top-up caller |

**Legacy documents:**

| Short name | Path | Date as given | What it is |
|---|---|---|---|
| M15, M16, M17, M23, M30, M20, M34 | `docs/web_claude/01_module_instructions/module_15_fund_manager.txt`, `module_16_position_sizer.txt`, `module_17_risk_engine.txt`, `module_23_invariant.txt`, `module_30_signal_processor_wiring.txt`, `module_20_signal_processor.txt`, `module_34_main.txt` | no date in the files; the approved records date the instruction set 2026-04-17 (`bcf03b5`; A07 IS-642 for module 16; A07 XS-08 for module 30); for modules 15, 17 and 23 the date is the set's, carried over (P07-S041) | the module build instructions |
| LOCKED | `docs/locked_decisions.yaml` | `created: "2026-04-14"` (L24), status "LOCKED" (L26) | the locked design decisions |
| SPEC | `docs/v2_design_spec.md` | header 2026-04-14 | the consolidated design specification |
| CFGGUIDE | `docs/CONFIG_GUIDE.md` | header 2026-06-19 | the configuration guide |
| YAMLGUIDE | `docs/02_strategy_yaml_guide.md` | no date | the strategy YAML guide |
| ARCH | `docs/01_system_architecture.md` | 2026-06-03 (A07 XS-08) | the architecture document |
| DBREF | `docs/04_db_schema_reference.md` | header 04-Aug-2026 | the database reference |
| FER | `docs/foundation_engineering_rules.md` | origin 06-Aug-2026 (L105) | the engineering rules |
| DEC01, DEC02, DEC06, DEC10, DEC11 | `docs/decisions/01_e4_w10_pnl_contract.md`, `02_d1_concentration_sizing.md`, `06_performance_allocator.md`, `10_entry_throttle_admission.md`, `11_absolute_kill_ladder.md` | headers 19-Jul-2026 (01, 06, 10), status line 19-Jul (02), 28-Jul-2026 (11) | the decision records |
| DMDF | `docs/decisions/DESIGN_midnight_day_floor.md` | header 21-Jul-2026 | the midnight day-floor design |
| SIZ | `docs/design/sizing/` (seven files) | 06-Aug-2026 (six), 07-Aug-2026 (one) | the sizing design notes |
| AUDREP | `docs/web_claude/03_audit_responses/trading_system_v2_audit_report.md` | no date in the header | the pre-live audit report |
| IA | `docs/audit/integrity_audit_2026.md` | session window 31-Jul to 01-Aug-2026 (L23) | the legacy integrity audit |
| RUL | `docs/audit/rulings_1_2_verification_07aug2026.md` | 07-Aug-2026 | Rulings 1 and 2 |
| MP01 | `docs/MASTER_PENDING_01-Aug-2026.md` | 01-Aug-2026 | the pending register |
| SMAP, PATHS, UNPUSHED | `docs/SYSTEM_MAP.md`, `PATHS.md`, `UNPUSHED_LEDGER.md` | no date; header 2026-08-07; no date | the system map, the quick reference and running log, the change ledger |
| AGENTS | `AGENTS.md` (a legacy document only; never an instruction to this project) | no date | the operations agent's checklist |

Other documents are named by path in their rows.

## 2. Sources by area

"What it says" is a paraphrase or a quotation under 15 words. IDs run IS-501 onward across the area tables. "Bears on" names manifest item IDs (column `id` of the allocation manifest, Revision 2). "Weight" is STATES, EVIDENCE or CONTEXT (section 1.3). Where a source conflicts with another legacy source the IC number is given (section 3); where only the code contradicts it, the CD number (section 4). A source that bears on several areas is listed once, in its main area, and cited by number elsewhere. Every row is HISTORICAL.
