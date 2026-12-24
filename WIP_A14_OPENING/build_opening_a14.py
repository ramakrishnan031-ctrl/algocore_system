"""Builds the A14 opening edits in a throwaway clone: Decision Register 56th version (D-74), Topic Completion Register 179th
version and the Master System Investigation Index (study order A14, A15, A18, A19). One text only: the intended state after the
approved commit; the reviewed diff is the committed diff. Usage: python3 -I -B build_opening_a14.py CLONE"""
import os
import sys

root = sys.argv[1]
DAY, LDAY = "2026-12-24", "24-Dec-2026"
FOLDER = "A14_ALERTS_AND_NOTIFICATIONS"
REG = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
IDX = "doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md"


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


FILES = ("`alerts/telegram_notifier.py`, `alerts/critical.py`, `alerts/delivery.py`, `alerts/cron_alerts.py` and "
         "`alerts/mis_squareoff_notifier.py`; `deploy/systemd/alert-watcher.service`; and `scripts/alert_watcher.py` (Appendix A)")
ROWS = "A01 14, A02 7, A03 25, A04 5, A05 8, A06 11, A07 6, A09 4, A10 4, A12 2, A13 6, A16 7, A17 3, A20 2"
OWN = ("A01-05, A01-10, A02-14, A03-04, A03-08, A03-11, A03-45, A03-49, A04-23, A05-03, A05-09, A05-46, A05-50, A05-51 and A05-53")
D1 = ("(D1) The Phase 1 topics that remain are completed in this order: A14, A15, A18, A19. This replaces only the order that D-67 (D1) set for the "
      "topics after A20 (A18, A14, A15, A19). The text of D-67 is not changed, and its other decisions stay in force and are not reopened. A14, A15, "
      "A18 and A19 keep their approved scope, paths and ownership: no topic is removed, cancelled, merged, marked as completed or reduced in scope, and no "
      "prerequisite or ownership boundary changes. All four are completed before Phase 2. D-23 still applies: one topic at a time, and the next "
      "starts only after the preceding one is closed and on Rama's instruction. The index is changed to match (section 2 and the Order lines of A14, "
      "A15 and A18).")
D2 = ("(D2) A14 is opened, as the topic after A20. It follows the working method of A20: the sequence M1 to M5 of D-61 (D1), as D-65 (D1), D-67 "
      "(D2), D-70 (D2) and D-72 (D2) applied it, on A14's files. Six commits is a target, not a quota; no required gate is combined or omitted. The "
      "approval commit is verified first; then a separate closure commit is reviewed, approved, pushed and verified, and only then is A14 CLOSED.")
D3 = ("(D3) Unless Rama instructs otherwise later, Claude works alone, without independent helpers, on Opus 5.6: at max effort for the study and audit fieldwork in the legacy repository, and at xhigh effort for all "
      "other work, corrections after ChatGPT's reviews included. Before it submits the assembled STUDY, "
      "and again before it submits the assembled AUDIT, Claude checks the text against the baseline and the evidence in a separate pass, and the "
      "document states that no independent helper checked it. ChatGPT's reviews and every other gate stay as they are.")
A1 = (f"(A1) A14's scope is its index entry: the seven files that it names, namely {FILES}; and the alert call sites in other topics. "
      "`alerts/__init__.py` (one line) lies in the folder `alerts/`, but the index's list of that folder's files does not name it, and no other entry, S1 "
      "included, does. A14 records it as the folder's package marker; this entry gives it no owner, and its place in the complete repository map is "
      "left to S1. With it, the A14 inventory has 8 files, all present at the baseline. A14 owns alert creation, the delivery contracts and the alert lifecycle, with the watcher's logic and its unit "
      "file. The event stays with the topic that produces it, and that topic keeps its business meaning and the decision behind it. A14 examines "
      "its own side of each interface: startup, runtime and shutdown, with the call sites in `main.py`, with A01; the configuration, the alert "
      "settings included, with A02; the database contracts with A03; the broker side and the token scripts with A04; market data with A05; signal "
      "intake with A06; the trade decision with A07; technical analysis with A08; risk and capital with A09; order placement with A10; position "
      "management with A11; end-of-day, square-off and reconciliation, `orders/mis_autosquareoff.py` included, with A12; the kill switch and "
      "recovery with A13; the reports, logs and monitoring with A15; the scheduler declarations, registry entries and invocation with A16; "
      "deployment, environment and dependencies with A17; the V3 and shadow extensions with A18; the tests with A19; and the pre-flight, its own "
      "report and delivery files included, with A20. Another topic's file is read at the interface only, except where it holds logic that the approved "
      "boundaries assign to A14, which A14 then examines while the other topic keeps the rest of the file (D-61, D3). Code, a unit file or a schedule "
      "is a declaration, never proof that an alert was sent, received or acted on.")
A2 = (f"(A2) A14 examines its own side of these inherited groups, each item keeping its original owner, ID, classification, status and treatment: (a) "
      f"the 104 entries of the A14 owner rows of the approved records ({ROWS}), the A08 record leaving nothing to A14; and the A11 AUDIT's "
      "handoffs to A14 (its section 13.1), which name 20 A11 records; (b) the 15 Open Issues Register entries whose Owner field names A14; (c) the 15 "
      "finding rows of the Audit Findings Register that name A14; (d) the AUDIT records of the closed topics whose Owner text names A14 and which no "
      "such handoff covers, and any other reference in the approved records to A14's subjects, which the STUDY's inherited-items ledger lists and "
      "counts. These groups overlap and are not added into a grand total. A mention is not a handoff and transfers no ownership. No question that "
      "Rama has already answered or left open is asked again.")
A3 = ("(A3) D-07 stays in force. No credential file is opened or searched (`config/accounts.csv`, every `.env*` file, `*.local.yaml` and token "
      "files). No bot token, key, password, mail credential, authentication header or credential-bearing address is copied into a record, only the "
      "name of its key or variable, its type and its location. Destination and person identifiers (e-mail addresses, phone numbers, chat "
      "identifiers, user names) are replaced by neutral placeholders, such as `[EMAIL ADDRESS REDACTED]`, `[TELEGRAM CHAT ID REDACTED]` and `[RECIPIENT "
      "REDACTED]`. No legacy file is run, imported, installed or tested, and no messaging, mail, broker, VM, webhook or other endpoint is contacted.")
A4 = (f"(A4) The A14 STUDY, AUDIT and RECONCILED TOPIC RECORD go in the topic folder `{FOLDER}` (D-28), created with the first evidence file.")

D74 = f"""## D-74 — The order of the last four topics is A14, A15, A18, A19, and A14 is opened with its working method

| Field | Entry |
|---|---|
| Decision ID | D-74 |
| Date | {DAY} |
| Subject | The study order of the topics that remain (Master System Investigation Index, section 2), and the opening of A14 with its working method, with the application of the index and of ChatGPT's A14 opening investigation direction to A14's scope, inherited items, safety limits and topic folder |
| Exact decision | {D1} {D2} {D3} Application, with no change of ownership: {A1} {A2} {A3} {A4} |
| Rationale | Rama puts A14 and A15 first. The index's prerequisites allow it: A14 needs A01 and A03, and A15 needs A03 and A14; neither needs A18. A19 stays last, because its prerequisites include A18, so that the tests can be read after A18 has been studied. D-72 decided the method for A20 only, and Rama's instruction on helpers and effort of {LDAY} applies to all later work. ChatGPT reviewed the order change on {LDAY} (PASS) and asked that this entry state exactly what it replaces in D-67 and what stays in force. |
| Evidence | ChatGPT's review of the order change and A14 opening investigation direction of {LDAY} (one file, not kept in the repository, D-17); D-07, D-17, D-23, D-28, D-61, D-65, D-67, D-70, D-72 and D-73; the Master System Investigation Index, sections 1, 2 and 4, entries A14, A15, A18, A19 and A20 and Appendix A; the approved RECONCILED TOPIC RECORDS of A01 to A13, A16, A17 and A20 (their A14 owner rows) and the A11 AUDIT's section 13.1; the Open Issues Register, the Audit Findings Register and the Topic Completion Register at `3bca8347`; the file list of the baseline `970aabf3` (names, sizes, line counts and dates only). |
| Rama approval | D1: Rama's answer in the Claude chat of {LDAY} (20:37 IST), "OPTION A — A14 → A15 → A18 → A19.", to Claude's decision card "Which order of the last four topics should formally replace D-67?". The card's first option, "A14, A15, A18, then A19", said: "Your A14 and A15 come first. The tests topic A19 stays last, so it can use the results of all other topics, A18 included." D2 and D3: Rama's answer in the Claude chat of the same day (20:42 IST), which begins "Yes. Option - A (start it in new thread with applicable heading)" (the rest concerns ChatGPT's handover file), to Claude's decision card "Start A14 now, in a new thread, with ChatGPT's direction as written?". The card's first option, "Start A14 now", said: "A new thread prepares the exact opening change (D-74, index, topic register) for ChatGPT's review. I work alone. You approve before any commit." ChatGPT's direction names the working method of A20 without helpers, max effort for the STUDY and the AUDIT, and xhigh effort for the remaining stages. D3 also follows Rama's message in the Claude chat of the same day (16:50 IST): "Hereafter no more helpers and you can always continue in Opus 5.6 with xhigh or extra except while "studying and auditing" (2 exceptions)", which explains the exceptions as "doing those things in legacy repo (not chat involves correction, modification as referred by ChatGPT)". |
| Affected documents | The Master System Investigation Index (section 2; the Order lines of A14, A15 and A18); the Topic Completion Register (entry A14 and "Topics not yet opened"); the A14 topic folder (when created). D-23, D-61, D-65, D-67, D-70, D-72 and D-73 are not changed. The words of D-73 "The next topic, A18 (D-67)", and those of the Topic Completion Register's A20 entry and 178th version on A18 as the next topic, are read with this entry. |
| Status | APPROVED as to D1 to D3 (Rama's answers and message of {LDAY}). A1 to A4 apply the approved index, ChatGPT's direction, D-07 and D-28 and decide nothing new. This entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit. |
"""
rel = "**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.\n"
v55 = ("Fifty-fifth version, 2026-12-24: decision D-73 (the approval of the A20 topic package, with Rama's decisions on points P1 and P2 of the "
       "record's section 22.1 and Rama's direction on the five conflicts between sources without a question), Rama's decisions of 24-Dec-2026.")
edit(REG + "DECISION_REGISTER_2026-11-04.md", [
    (v55, v55 + f" Fifty-sixth version, {DAY}: decision D-74 (the order of the last four topics, A14, A15, A18 and A19, which replaces only that "
     f"part of D-67, D1; and A14 opened, with its working method and the reading of its scope and inherited items), Rama's decisions of {LDAY}, "
     "recorded with the A14 opening commit."),
    ("\n" + rel, "\n" + D74 + "\n" + rel)])

T = f"""## A14 — Alerts and notifications

| Field | Entry |
|---|---|
| Topic ID | A14 |
| Topic name | Alerts and notifications |
| Scope | Alert creation, delivery contracts, Telegram and e-mail delivery, critical alerts, cron alerts and MIS square-off notifications: the seven files that the index names, {FILES}; and the alert call sites in other topics (Master System Investigation Index, entry A14 and Appendix A). The package marker `alerts/__init__.py`, which the index's list of that folder does not name, is recorded with them; it is given no owner here (D-74, A1). Document 08, section 3, coverage item 14. Prerequisites A01, and A03 for persisted alert state, both CLOSED. Study baseline: trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` (D-21). Boundary: A14 owns alert creation, delivery and the alert lifecycle, with the watcher's logic and its unit file; the events, their business meaning and the decisions behind them stay with the topics that produce them (A01, with the startup orchestration and `main.py`, to A13, A15 to A18 and A20); the configuration stays with A02, the database contracts with A03, the reports, logs and monitoring with A15, the scheduler declarations and invocation with A16, the deployment with A17 and the tests with A19; whether an alert was sent, received or acted on is UNKNOWN / NOT ESTABLISHED without surviving evidence. The boundaries, the inherited items and the safety limits are in D-74 (A1 to A3). |
| Phase | Phase 1 (authorised by Rama, D-27) |
| Status | IN PROGRESS, opened by Rama's decision D-74, using ChatGPT's A14 opening investigation direction of {LDAY} (Document 04, section 4, step 1), after A20 closed (`3bca8347`, verified by ChatGPT on {LDAY}) and in the order of D-74 (D1; D-23). This entry was submitted for ChatGPT's review of its exact diff and for Rama's approval of its commit; the fieldwork starts only after ChatGPT has verified that commit. The STUDY stage: read-only work on the baseline by Claude alone, with its own separate check of the assembled STUDY (D-74, D3); no legacy file is run, installed, imported or tested, no credential file is opened, and no messaging, mail, broker, VM, webhook or other endpoint is contacted. |
| STUDY | Not committed yet. The topic folder `{FOLDER}` (D-28) will be created with the first evidence file. |
| AUDIT | Not started (step 6). |
| RECONCILED TOPIC RECORD | Not started (step 10). |
| Issues raised with Rama | None yet. |
| Open issues | No new A14 issue has been raised yet. The 15 entries of earlier topics whose Owner field names A14 ({OWN}) stay in the Open Issues Register under their topics, with their IDs and statuses unchanged; each of them has a part that is still open. |
| Reviewer | ChatGPT (Document 04, section 4, steps 5, 7 and 12). |
| Approval | None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3). |
| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/{FOLDER}/` (not yet created). |
| Closure date | Not closed. |

"""
v178 = ("closing resolves no open item. A18 is not opened: it may start only after ChatGPT has verified the pushed closure commit (D-23; D-67; "
        "D-73). This version was submitted for ChatGPT's review of its exact diff and for Rama's approval of its commit. No other entry or topic changed.")
edit(REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md", [
    (v178, v178 + f" Hundred-and-seventy-ninth version, {DAY}: topic A14 opened by Rama's decision D-74, using ChatGPT's A14 opening investigation "
     "direction, after A20 closed (D-23), with its working method (D-74); A14 IN PROGRESS, the STUDY stage; the list of topics not yet opened "
     "follows the new order A15, A18, A19 (D-74, D1). This version was submitted for ChatGPT's review of its exact diff and for Rama's approval of its "
     "commit. No other entry or topic changed."),
    ("## Topics not yet opened\n", T + "## Topics not yet opened\n"),
    ("A18, A14, A15 and A19, in that order (Master System Investigation Index, section 2, as changed by D-67)",
     "A15, A18 and A19, in that order (Master System Investigation Index, section 2, as changed by D-67 and D-74)")])

R18 = "| P8 | A18 V3, shadow and allocation extensions | 5, 6, 9 | A05, A07 to A09 |\n"
R14 = "| P8, after A18 | A14 Alerts and notifications | 14 | A01; A03 for persisted alert state |\n"
R15 = "| P8, after A14 | A15 Reports, logs, monitoring and evidence | 15 | A03, A14 |\n"
H = "### {} — {}\n\n- **Order:** {}\n"
v67 = ("section 2, the Order lines of A14 and A15 and the prerequisites of A20; no topic, scope, path or ownership changed.")
A14T, A15T, A18T = "Alerts and notifications", "Reports, logs, monitoring and evidence", "V3, shadow and allocation extensions"
edit(IDX, [
    (v67, v67 + f" Updated, {DAY}: the order of the last four topics changed by Rama to A14, A15, A18, A19 (Decision Register, D-74), which replaces "
     "only that part of the order of D-67; section 2 and the Order lines of A14, A15 and A18; no topic, scope, path, coverage, prerequisite or "
     "ownership changed."),
    (R18 + R14 + R15, R14.replace("after A18", "after A20") + R15 + R18.replace("| P8 |", "| P8, after A15 |")),
    (H.format("A14", A14T, "P8, after A18 (P6 until D-67)."), H.format("A14", A14T, "P8, after A20 and before A15 (P6 until D-67; after A18 until D-74).")),
    (H.format("A15", A15T, "P8, after A14 (P6 until D-67)."), H.format("A15", A15T, "P8, after A14 and before A18 (P6 until D-67; before A19 until D-74).")),
    (H.format("A18", A18T, "P8."), H.format("A18", A18T, "P8, after A15 and before A19 (before A14 from D-67 until D-74)."))])
print("BUILT", DAY)
