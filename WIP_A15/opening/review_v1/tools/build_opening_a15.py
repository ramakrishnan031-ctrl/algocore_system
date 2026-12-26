"""Builds the A15 opening edits in a throwaway clone: Decision Register 58th version (D-76) and Topic Completion Register
185th version. One text only: the intended state after the approved commit. Usage: python3 -I -B build_opening_a15.py CLONE"""
import os
import sys

root = sys.argv[1]
DAY, LDAY = "2026-12-26", "26-Dec-2026"
FOLDER = "A15_REPORTS_LOGS_MONITORING_AND_EVIDENCE"
REG = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"


def once(s, old, new):
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"expected 1 occurrence, found {n}: {old[:90]}")
    return s.replace(old, new)


def edit(path, pairs):
    p = os.path.join(root, path)
    s = open(p, encoding="utf-8").read()
    for a, b in pairs:
        s = once(s, a, b)
    open(p, "w", encoding="utf-8").write(s)


PATHS = ("`reports/`; `core/logger.py`; `core/evidence_contract.py`; `core/effect_telemetry.py`; `core/daily_stats.py`; "
         "`core/evidence_artefact_manifest.txt`; `ops/`; `ops_dashboard/`; `deploy/systemd/trading-watchman.service`; and the 17 files of "
         "`scripts/` that Appendix A gives A15")
ROWS = "A01 16, A02 23, A03 58, A04 11, A05 22, A06 14, A07 28, A08 14, A09 18, A10 6, A12 3, A13 8, A14 15, A16 17, A17 11, A20 5"
OWN = ("A01-17, A01-21, A03-08, A03-10, A03-11, A03-12, A03-17, A03-19, A03-20, A03-22, A03-40, A03-41, A03-42, A03-48, A03-51, A04-01, "
       "A04-28, A04-35, A05-11, A05-15, A05-17, A05-18, A05-19, A05-50, A05-51, A05-53, A05-54, A05-55, A06-04, A07-30 and A08-03")
D1 = "(D1) A15 is opened, as the topic after A14 in the order of D-74 (D1)."
D2 = ("(D2) A15 follows the working method of A14: the sequence M1 to M5 of D-61 (D1), as D-65 (D1), D-67 (D2), D-70 (D2), D-72 (D2) and "
      "D-74 (D2) applied it, on A15's files. Six commits is a target, not a quota; no required gate is combined or omitted. The STUDY and the AUDIT "
      "are each written in six parts, each saved to a temporary branch as it is finished: (1) the five core files and the watchman's unit; (2) the "
      "reports; (3) the 17 scripts; (4) the Control Tower; (5) the dashboard's backend and its unit file; (6) the dashboard's pages, documents and "
      "tests. The parts are consolidated into one STUDY and one AUDIT, each with its evidence; they are not separate topics or separate approvals. "
      "The approval commit is verified first; then a separate closure commit is reviewed, approved, pushed and verified, and only then is A15 CLOSED.")
D3 = ("(D3) Depth of reading. The 89 programs and declarations are read in full: the five core files and the watchman's unit (6 files, 1,710 "
      "lines); the 17 scripts (6,388); the five Python files of `reports/`, its empty package marker included (5,144); the 14 files of `ops/` "
      "(1,335); the 46 files of `ops_dashboard/backend/`, 44 Python files, `config/gui_config.yaml` and `requirements.txt` (20,692); and "
      "`ops_dashboard/deployment/gui-dashboard.service` (26). The 33 pages (`ops_dashboard/frontend/templates/`, 17,276 lines) and the script "
      "file `ops_dashboard/frontend/static/components.js` are read for what each page shows, where each value comes from, its refresh, cache and "
      "fallback, and what a user can view, request, trigger, acknowledge, change or export. The two other script files of that folder, "
      "`alpine.min.js` and `htmx.min.js`, are listed by name, path and provenance only; their third-party status is UNKNOWN / NOT ESTABLISHED "
      "unless the repository establishes it. The 23 documents (19 in `ops_dashboard/`, 2,803 lines, and 4 in `reports/`, 293 lines) are read as "
      "HISTORICAL intent sources, on the principle of index rule 11. The style sheet `style.css` (6,813 lines), the 2 images, the `.gitignore` and "
      "the 29 folder markers (28 empty, and `reports/output/.gitkeep` with one comment line) are listed by name, type and path only. The 49 test "
      "files of `ops_dashboard/tests/` (20,153 lines) are listed and read only for the A15 behaviour and intent that they test; they are not run, "
      "not audited and not treated as passed, and their investigation as tests is left to A19. A coverage ledger gives each of the 230 files one "
      "category (FULL READ; PAGE/FUNCTIONAL READ; HISTORICAL/INTENT READ; TEST-INTENT READ; INVENTORY ONLY; THIRD-PARTY INVENTORY ONLY) with its "
      "reason and limits, reconciled to the 230 files and to the index's paths, and the STUDY and the AUDIT state every limit of the reading. A "
      "first-party executable file in scope that this reading does not cover is brought to Rama before it is excluded.")
D4 = ("(D4) Claude works alone, without independent helpers, at max effort for the study and audit fieldwork in the legacy repository and at "
      "xhigh effort for all other work, corrections after ChatGPT's reviews included, on Opus 5.6 or on the model that Rama names (on "
      f"{LDAY} he named Opus 5.5 until midnight IST). Before it submits the assembled STUDY, and again before it submits the assembled AUDIT, "
      "Claude checks the text against the baseline and the evidence in a separate pass, and the document states that no independent helper "
      "checked it. ChatGPT's reviews and every other gate stay as they are.")
A1 = (f"(A1) A15's scope is its index entry: {PATHS}; with the 230 files at the baseline (82,867 text lines) as D3 divides them, all present "
      "at the baseline. A15 owns the observability and reporting outputs: the daily reports, the trade review, the signal-status reporting and "
      "the journal; the logger and the A15 logging components; the evidence contract, the artefact manifest and the evidence outputs; the "
      "telemetry and daily statistics; the Control Tower; the dashboard; the Gemini jobs and the watchman; the monitoring probes and the health "
      "endpoint's implementation; and the watchman's unit. Displaying, reporting, logging or monitoring another topic's data does not transfer "
      "the business logic, decision, calculation or record behind it. A15 examines its own side of each interface: the startup import of the "
      "health endpoint with A01, which keeps the orchestration; its own consumers of the configuration with A02; its readers, writers and "
      "reporting queries with A03, which keeps the schema and the database; broker-derived values with A04; market data and instruments with "
      "A05; the signal-status outputs with A06, which keeps the signal and its intake; the strategy decisions with A07; the technical analysis "
      "with A08; price, risk, sizing and capital with A09; the orders with A10; the position management and exits with A11, its handoffs to A15 "
      "and the data boundary of the MFE/MAE reconstruction preserved; end-of-day and reconciliation with A12; the kill switch and recovery with "
      "A13; alert creation and delivery with A14, its records, A14's TE-05 included (A14 owns the alert log record; A15 owns the readers and "
      "what they hand over), kept unchanged; the schedule declarations and invocation with A16; deployment and security with A17; the V3, "
      "shadow and allocation extensions with A18; the tests with A19; and the pre-flight's own reports and checks with A20. Another topic's "
      "file is read at the interface only (D-61, D3), and no closed topic's record is reopened or changed. A committed unit, schedule, page, "
      "job, probe or test is a declaration, never proof that it ran, was installed, produced, displayed, sent or was acted on.")
A2 = (f"(A2) A15 examines its own side of these inherited groups, each item keeping its original owner, ID, classification, status and "
      f"treatment: (a) the 269 entries of the A15 owner rows of 16 approved records ({ROWS}), and the 7 handoff rows to A15 of the A11 "
      "AUDIT (its section 13.1, lines 12152 to 12158), to which the A11 record points, and which name 14 A11 records; (b) the 31 Open Issues Register entries whose Owner "
      "field names A15; (c) the 60 finding rows of the Audit Findings Register that name A15; (d) the 114 AUDIT records of the closed topics "
      "whose Owner text names A15 and which no owner-row entry or handoff covers, and any other reference in the approved records and registers "
      "to A15's subjects, which the STUDY's inherited-items ledger lists and counts. These groups overlap and are not added into a grand total. "
      "A mention is not a handoff and transfers no ownership or ID. No question that Rama has already answered or left open is asked again; a "
      "new A15 issue receives a new A15 ID through the registers' process.")
A3 = ("(A3) D-07 stays in force. No credential file is opened or searched (`config/accounts.csv`, every `.env*` file, `*.local.yaml`, "
      "`*token*.json` and `docs/web_claude/05_deployment/step2_cleanup_env_files.txt`). No token, key, password, authentication header or "
      "other secret is copied into a record, only the name of its key or variable, its type and its location. Account identifiers, e-mail "
      "addresses, phone numbers, chat identifiers, user names, IP addresses, private host names and absolute machine paths are replaced by "
      "neutral placeholders, such as `[EMAIL ADDRESS REDACTED]` and `[IP ADDRESS REDACTED]`; no raw log line, sample message, report content, "
      "prompt text, model instruction, model answer or payload that holds them is copied. The two programs that hand log lines to a language "
      "model, `scripts/gemini_watchman.py` and `scripts/gemini_log_review.py`, are studied as source files, and their model-facing handoff is "
      "recorded by program, path, lines, input categories, selection rules and destination only; what a model answered, and whether a further "
      "alert followed, is UNKNOWN / NOT ESTABLISHED. For the dashboard's access protection only the names and source locations of the declared "
      "mechanisms and the application's entry points and routes are recorded; their strength or adequacy is not assessed, and a declaration "
      "such as a loopback address behind a private network is not proof of installation or of an actual restriction. No legacy file is run, "
      "imported, installed or tested; no broker, VM, database service, dashboard, network address, webhook, messaging, mail, model service or "
      "other endpoint is contacted; and no security or credential-leak investigation, warning or register entry about a suspected leak is made "
      "before Phase 1 is complete.")
A4 = (f"(A4) The A15 STUDY, AUDIT and RECONCILED TOPIC RECORD go in the topic folder `{FOLDER}` (D-28), created with the first evidence file.")

D76 = f"""## D-76 — A15 is opened: its working method, its depth of reading, and the reading of its scope and inherited items

| Field | Entry |
|---|---|
| Decision ID | D-76 |
| Date | {DAY} |
| Subject | The opening of A15, its working method and depth of reading, with the application of the index and of ChatGPT's A15 opening investigation direction to A15's scope, inherited items, safety limits and topic folder |
| Exact decision | {D1} {D2} {D3} {D4} Application, with no change of ownership: {A1} {A2} {A3} {A4} |
| Rationale | A15 is next in the order of D-74 (D1), and its prerequisites, A03 and A14, are closed. A15 is much larger than A14 (230 files and 82,867 text lines, against 8 files and 2,671 lines), so the depth of reading and the staging in parts are decided at the opening. ChatGPT's direction recommends reading every first-party program in full and the other files by purpose, with every limit disclosed, rather than an equal full reading of all 230 files, and the method of A14 and A20. Rama's words of 23-Dec-2026 that A14 and A15 are not core to the system's operation do not reduce the approved scope or the audit standard (ChatGPT's direction, section 7). |
| Evidence | ChatGPT's A15 opening investigation direction of {LDAY} (one file, not kept in the repository, D-17); D-07, D-17, D-21, D-23, D-28, D-61, D-65, D-67, D-70, D-72, D-74 and D-75; the Master System Investigation Index, section 1 (rule 11), entries A15 and A19 and Appendix A; the approved RECONCILED TOPIC RECORDS of A01 to A10, A12 to A14, A16, A17 and A20 (their A15 owner rows) and the A11 AUDIT's section 13.1; the AUDITs of the closed topics (their Owner texts); the Open Issues Register, the Audit Findings Register and the Topic Completion Register at `9a5c4ca3`; the file list of the baseline `970aabf3` (names, sizes, kinds and line counts only). |
| Rama approval | D1: Rama's answer in the Claude chat of {LDAY} (12:17 IST), "Open A15 in a new thread", to Claude's decision card "Open the next topic, A15 (reports, logs and monitoring), now?". That option said: "I write the start note and a request for ChatGPT's A15 opening direction, and ask for a thread "Discussion - 31 (A15 to A15)"." D2 to D4: Rama's answer in the Claude chat of the same day (13:15 IST), "ChatGPT's direction as written", to Claude's decision card "Which reading depth and method should D-76 record for A15?". That option said: "89 programs in full, 33 pages and own script for what they show, documents as history, tests for intent, the rest listed only. Six parts, M1 to M5, I work alone." D4 also follows Rama's message in the Claude chat of 24-Dec-2026 (16:50 IST), "Hereafter no more helpers and you can always continue in Opus 5.6 with xhigh or extra except while "studying and auditing" (2 exceptions)", which explains the exceptions as "doing those things in legacy repo (not chat involves correction, modification as referred by ChatGPT)", and his message of {LDAY} (13:04 IST): "Additional Note: Hereafter till today midnight use Opus 5.5 instead of Opus 5.6". |
| Affected documents | The Topic Completion Register (entry A15 and "Topics not yet opened"); the A15 topic folder (when created). The Master System Investigation Index is not changed. D-23, D-61, D-65, D-67, D-70, D-72, D-74 and D-75 are not changed. |
| Status | APPROVED as to D1 to D4 (Rama's answers and messages named above). A1 to A4 apply the approved index, ChatGPT's direction, D-07 and D-28 and decide nothing new. This entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit. |
"""
rel = "**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.\n"
v57 = ("Fifty-seventh version, 2026-12-26: decision D-75 (the approval of the A14 topic package, with Rama's decisions on the points R-1, R-2, "
       "P1 and P2 of the record's section 22.1: the eleven conflicts between sources without a question, the note in A06's approved record, the "
       "STUDY, and the closure with open items), Rama's decisions of 26-Dec-2026.")
edit(REG + "DECISION_REGISTER_2026-11-04.md", [
    (v57, v57 + f" Fifty-eighth version, {DAY}: decision D-76 (A15 opened, with its working method, its depth of reading and the reading of its "
     f"scope and inherited items), Rama's decisions of {LDAY}, recorded with the A15 opening commit."),
    ("\n" + rel, "\n" + D76 + "\n" + rel)])

T = f"""## A15 — Reports, logs, monitoring and evidence

| Field | Entry |
|---|---|
| Topic ID | A15 |
| Topic name | Reports, logs, monitoring and evidence |
| Scope | Daily reports, trade review, signal-status reporting, structured logging, evidence contracts, telemetry, the Control Tower, the dashboard, the Gemini jobs and watchman, and the monitoring probes: {PATHS} (Master System Investigation Index, entry A15 and Appendix A); 230 files at the baseline, read to the depth of D-76 (D3). Document 08, section 3, coverage item 15. Prerequisites A03 and A14, both CLOSED. Study baseline: trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21). Boundary: A15 owns the observability and reporting outputs; the trading decisions and business records that it reports, logs, monitors or displays stay with the topics that produce them; the configuration stays with A02, the database schema with A03, alert creation and delivery with A14, the schedule declarations and invocation with A16, deployment and security with A17, the investigation of the tests with A19, and the pre-flight's own reports and checks with A20; whether a report, log, page or probe was produced, displayed, read or acted on is UNKNOWN / NOT ESTABLISHED without surviving evidence. The boundaries, the inherited items and the safety limits are in D-76 (A1 to A3). |
| Phase | Phase 1 (authorised by Rama, D-27) |
| Status | IN PROGRESS, opened by Rama's decision D-76, using ChatGPT's A15 opening investigation direction of {LDAY} (Document 04, section 4, step 1), after A14 closed (`9a5c4ca3`, verified by ChatGPT on {LDAY}) and in the order of D-74 (D1; D-23). This entry was submitted for ChatGPT's review of its exact diff and for Rama's approval of its commit; the fieldwork starts only after ChatGPT has verified that commit. The STUDY stage: read-only work on the baseline by Claude alone, in six parts, with its own separate check of the assembled STUDY (D-76, D2 and D4); no legacy file is run, installed, imported or tested, no credential file is opened, and no broker, VM, database service, dashboard, messaging, mail, model service, webhook or other endpoint is contacted. |
| STUDY | Not committed yet. The topic folder `{FOLDER}` (D-28) will be created with the first evidence file. |
| AUDIT | Not started (step 6). |
| RECONCILED TOPIC RECORD | Not started (step 10). |
| Issues raised with Rama | None yet. |
| Open issues | No new A15 issue has been raised yet. The 31 entries of earlier topics whose Owner field names A15 ({OWN}) stay in the Open Issues Register under their topics, with their IDs and statuses unchanged; each of them has a part that is still open. |
| Reviewer | ChatGPT (Document 04, section 4, steps 5, 7 and 12). |
| Approval | None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3). |
| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/{FOLDER}/` (not yet created). |
| Closure date | Not closed. |

"""
v184 = ("closing resolves no open item. A15 is not opened: it may start only after ChatGPT has verified the pushed closure commit, on Rama's "
        "instruction (D-23; D-74, D1; D-75). This version was submitted for ChatGPT's review of its exact diff and for Rama's separate approval "
        "of its commit. No other entry or topic changed.")
edit(REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md", [
    (v184, v184 + f" Hundred-and-eighty-fifth version, {DAY}: topic A15 opened by Rama's decision D-76, using ChatGPT's A15 opening "
     "investigation direction, after A14 closed (D-23), with its working method and depth of reading (D-76); A15 IN PROGRESS, the STUDY stage; "
     "the list of topics not yet opened is A18 and A19 (D-74, D1). This version was submitted for ChatGPT's review of its exact diff and for "
     "Rama's approval of its commit. No other entry or topic changed."),
    ("## Topics not yet opened\n", T + "## Topics not yet opened\n"),
    ("A15, A18 and A19, in that order (Master System Investigation Index, section 2, as changed by D-67 and D-74)",
     "A18 and A19, in that order (Master System Investigation Index, section 2, as changed by D-67 and D-74)")])
print("BUILT", DAY)
