#!/usr/bin/env python3
"""A11 opening diff: Topic Completion Register (128th version, A11 IN PROGRESS) and Decision Register (34th version,
D-52). Writes the two register files in the prep worktree (unstaged). Argument: Rama's read-back confirmation time
(HH:MM IST), or PENDING for a draft that must not be sent."""
import sys, subprocess

W = '/home/user/a11_prep/'
REG = 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
TCR = REG + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'
DR = REG + 'DECISION_REGISTER_2026-11-04.md'
conf = sys.argv[1] if len(sys.argv) > 1 else 'PENDING'

# start from the clean base every time
subprocess.run(['git', '-C', W, 'checkout', '--', TCR, DR], check=True)
head = subprocess.run(['git', '-C', W, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
assert head == '7b83e3792f8d7f12d3251370dd72c4420d2e4e89', head


def rd(p):
    return open(W + p, encoding='utf-8').read()


def wr(p, s):
    open(W + p, 'w', encoding='utf-8').write(s)


def once(s, old, new):
    assert s.count(old) == 1, (old[:80], s.count(old))
    return s.replace(old, new)


# ------------------------------------------------------------------ Topic Completion Register
t = rd(TCR)
old_rev_tail = ("A11 is not opened (D-23). No other entry or topic changed.\n")
new_rev_tail = ("A11 is not opened (D-23). No other entry or topic changed. Hundred-and-twenty-eighth version, 2026-12-11: "
                "topic A11 opened on ChatGPT's A11 investigation direction of 11-Dec-2026, issued after A10 closed (D-23), "
                "with Rama's decisions on the opening checkpoint (D-52: the protective and exit code in A10's files; the "
                "inherited items; the records that name A11; the working method; the helpers' model and effort), confirmed by "
                "him at the read-back on 11-Dec-2026; A11 IN PROGRESS, the STUDY stage. This version was submitted for "
                "ChatGPT's review of its exact diff and for Rama's separate approval of its commit. No other entry or topic "
                "changed.\n")
t = once(t, old_rev_tail, new_rev_tail)

scope = (
    "The open-position lifecycle, stop-loss and target management, breakeven, stop-loss breach handling, structure "
    "exits, retries, CNC GTT protection and post-entry trade state: `orders/smart_tgt_manager.py`, "
    "`orders/breakeven_manager.py`, `orders/sl_breach_monitor.py`, `orders/structure_exit_manager.py`, "
    "`orders/tgt_retry_manager.py`, `orders/slippage_recorder.py`, `orders/shadow_tracker.py`, `orders/cnc_gtt.py` and "
    "`orders/cnc_gtt_monitor.py`; the index assigns A11 no script (Master System Investigation Index, entry A11 and "
    "Appendix A). Document 08, section 3, coverage items 11 and 12 (for item 12, the position and exit side). "
    "Prerequisites A08, A09 "
    "and A10, all CLOSED. Study baseline: trading-system-prod-snapshot at `970aabf3c78d777d9d34549e021f7c8e756c7bdb` "
    "(D-21). Boundary: A11 owns per-position protection and exit decisions; A12 owns the session close, square-off "
    "orchestration and reconciliation; A11 may cite the trade-management data boundary of "
    "`scripts/reconstruct_excursions.py` (A15) and the CNC GTT behaviour under test in `scripts/t2_cnc_gtt_realtest.py` "
    "(A19) (index, entry A11); A10 ends at the accepted, working or filled order and its handoff to position management, "
    "and A11 owns post-entry protection and management (index, entry A10); A08 studies the S&R consumers in `orders/` "
    "at their call sites only, the owning logic staying with A11 where it is an exit manager (index, entry A08); A04 "
    "owns the broker protocol and broker-state mapping, and A10 to A12 own the system's order and position lifecycle "
    "decisions (index, entry A04); all protective-leg placement, including the first stop-loss and target orders placed "
    "right after an entry fills, is A11's to study, the files staying A10's (D-49, Q1). Opening decisions of "
    "11-Dec-2026, without any change to the index (D-52): (D1) A11 studies in full the protective and exit work inside "
    "A10's files `orders/order_placer.py`, `orders/order_protocol_limit.py`, `orders/order_manager.py`, "
    "`orders/full_entry_engine.py` and `orders/order_protocol_co.py` (about 3,000 lines), and cites, without studying "
    "them again, the D-49 carve-out calls, the fill-map rehydration and the entry-path branches there that touch the "
    "stop-loss and target legs; the files stay A10's, and no A10 record changes; (D2) A11 examines its own side of 109 inherited items: the 100 items of the "
    "A11 owner rows of the approved A01 to A10 records (A01 section 15, the others section 15.2: A01 9, A02 6, A03 17, "
    "A04 24, A05 12, A06 2, A07 none, A08 11, A09 9, A10 10) and nine items that A10 disposed of as pointers to A11; "
    "(D3) A11 examines its own side of the 54 AUDIT records of A01 to A10 whose Owner text names A11 and which no owner "
    "row hands to A11, and lists with pointers the six Audit Findings Register rows that name A11 in another field. Each "
    "item and record keeps its original owner, ID, classification, status and treatment, A11 recording its own side "
    "only.")

status = (
    "IN PROGRESS, since 2026-12-11: opened on ChatGPT's A11 investigation direction (dated 11-Dec-2026; Document 04, "
    "section 4, step 1), issued after A10 closed (D-23); after ChatGPT's review of Claude's opening checkpoint (the "
    "STUDY part plan and the inherited-handoff ledger), Rama decided the study scope inside A10's files, the inherited "
    "items, the records that name A11, the working method and the helpers' model and effort, and confirmed Claude's "
    "read-back of his decisions (D-52); this entry was submitted for ChatGPT's review of its exact diff and for Rama's "
    "separate approval of its commit. The STUDY stage: "
    "read-only work on the baseline, with read-only helper pairs and backups to the temporary branch "
    "`wip/a11-fieldwork` (D-52); no legacy file is run, imported or tested, and no broker, scanner, webhook or other "
    "endpoint is contacted.")

open_issues = (
    "None yet for A11. The open issues of earlier topics whose Owner field names A11 (A03-03, A03-17, A03-22, A03-30, "
    "A03-31, A03-33, A03-34, A03-36, A03-37, A03-38, A04-17, A04-19, A04-20, A04-26, A05-02, A05-12, A05-13, A05-14, "
    "A05-20, A05-21, A05-22, A05-55, A06-08, A08-22 and A08-31), and the three that mention A11 in other fields (A10-34, "
    "A10-37 and A10-40), stay in the Open Issues Register under their topics, with their IDs and statuses unchanged.")

a11_entry = "\n".join([
    "## A11 — Position management, protection and trade exits",
    "",
    "| Field | Entry |",
    "|---|---|",
    "| Topic ID | A11 |",
    "| Topic name | Position management, protection and trade exits |",
    "| Scope | " + scope + " |",
    "| Phase | Phase 1 (authorised by Rama, D-27) |",
    "| Status | " + status + " |",
    "| STUDY | Not started. The topic folder `A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS` (D-28) will be created "
    "with the first evidence file. |",
    "| AUDIT | Not started (step 6). |",
    "| RECONCILED TOPIC RECORD | Not started (step 10). |",
    "| Issues raised with Rama | None yet. |",
    "| Open issues | " + open_issues + " |",
    "| Reviewer | ChatGPT (Document 04, section 4, steps 5, 7 and 12). |",
    "| Approval | None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3). |",
    "| Publication reference | Topic folder: "
    "`doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/` "
    "(not yet created). |",
    "| Closure date | Not closed. |",
    "",
    "",
])
t = once(t, "\n## Topics not yet opened\n", "\n" + a11_entry + "## Topics not yet opened\n")
t = once(t, "\nA11 to A17, A20, A18 and A19, in that order ", "\nA12 to A17, A20, A18 and A19, in that order ")
wr(TCR, t)

# ------------------------------------------------------------------ Decision Register
d = rd(DR)
old_dr_tail = ("Thirty-third version, 2026-12-11: decision D-51 (the approval of the A10 topic package, with his decisions on "
               "the points of the record's section 22.1), Rama's decision of 10-Dec-2026.\n")
new_dr_tail = old_dr_tail[:-1] + (
    " Thirty-fourth version, 2026-12-11: decision D-52 (the A11 opening decisions: the protective and exit code in A10's "
    "files, the inherited items, the records that name A11, the A11 working method and the helpers' model and effort), "
    "Rama's decisions of 11-Dec-2026, recorded with the A11 opening commit.\n")
d = once(d, old_dr_tail, new_dr_tail)

subject = (
    "The A11 study scope inside A10's files, the A11 inherited items, the A11 examination of records that name A11 "
    "without an owner-row handoff, the A11 working method and the helpers' model and effort, decided on ChatGPT's review "
    "of Claude's A11 opening checkpoint, without any change to the Master System Investigation Index")

exact = (
    "(D1) Option (a): under D-49 Q1 (b), A11 studies in full, as its functional scope, the protective and exit work "
    "inside A10's files "
    "`orders/order_placer.py`, `orders/order_protocol_limit.py`, `orders/order_manager.py`, "
    "`orders/full_entry_engine.py` and `orders/order_protocol_co.py` at the baseline, about 3,000 lines: the "
    "protective-leg placement after an entry fill and its verification, the protection-failure handling, the exit "
    "retry, the emergency exit, the exit-fill path, the closing of the trade and the handoff to the CNC GTT placement "
    "(rows FH-01 to FH-35 of Claude's opening ledger, A10's handlers in rows FH-03 and FH-04 for their exit-leg "
    "branches only); it cites, without studying them again, the seven D-49 carve-out calls (row FH-36, whose "
    "caller-side facts A10 recorded; A09's formulas are not re-audited), A10's fill-map rehydration (row FH-37) and the "
    "entry-path branches that touch the stop-loss and target legs, which A10 studied as entry-side work (row FH-38: "
    "`orders/order_placer.py` L1563 to L1731 and L4677 to L4701; `orders/order_protocol_limit.py` L239 to L248; "
    "`orders/order_protocol_co.py` L123 to L133 and L156 to L165); the files stay A10's, and the index and A10's "
    "records are unchanged. (D2) Option (a): A11 examines its own side of 109 inherited items: the "
    "100 items of the A11 owner rows of the approved A01 to A10 RECONCILED TOPIC RECORDS (A01 section 15, the others "
    "section 15.2: A01 9, A02 6, A03 17, A04 24, A05 12, A06 2, A07 none, A08 11, A09 9, A10 10), and nine items that "
    "A10 disposed of as pointers to A11 and that no A11 owner row lists: seven of D-49's eleven items (A05 IN-07; A04 "
    "PR-10, PR-11, CG-02, CG-05 and CG-07; A09 FL-27) and A05 LF-13 and LF-17 (A10 AUDIT, section 8.2.3). (D3) Option "
    "(a), the form of D-42: A11 examines its own side of the 54 AUDIT records of A01 to A10 whose Owner text names A11 "
    "and which no owner row hands to A11 (16 ISSUE or UNKNOWN and 38 MATCH: A01 2, A02 8, A03 17, A04 11, A05 3, A07 1, "
    "A08 4, A09 3, A10 5), and lists with pointers the six Audit Findings Register rows that name A11 in another field "
    "(A04 CL-10 and OA-07; A05 CA-10 and HA-03; A08 FC-16; A09 PD-03). Under D2 and D3, every item and record keeps its "
    "original topic, ID, owner, classification, status and treatment; earlier topics' Open Issues Register entries stay "
    "with their topics; A11 records its own side only. (D4) Option (a), the working method: the STUDY is done in seven "
    "parts (P1, the first protection after a fill; P2, protection failures, retries and the emergency exit; P3, the "
    "smart target, breakeven and the stop-loss breach; P4, structure exits, exit fills and the closing of the trade; P5, "
    "the CNC GTT protection; P6, the slippage and shadow records; P7, the cross-part synthesis); each part is drafted by "
    "one read-only helper and checked line by line by a second against the repository code and evidence; one read-only "
    "helper assembles the STUDY from the checked parts, and a second checks the assembly against the parts, their "
    "checks, the evidence and the code; Claude then checks the result independently, applies the corrections that the "
    "evidence supports and remains accountable for the STUDY (D-45's method, as D-49 applied it to A10); read-only "
    "helpers on both repositories, at most two at a time, the next pair started only after both helpers of the current "
    "pair have returned (16 helper runs in 10 rounds); work and backups on the temporary branch `wip/a11-fieldwork`, "
    "never `main`, scanned for identifiers before every push, a stopped helper resuming from its last save; no legacy "
    "file is run, imported or tested, and no broker, scanner, webhook or other endpoint is contacted; the legacy "
    "baseline stays read-only. On Rama's caution about the depth of A10's work, A10's STUDY, AUDIT and evidence are used "
    "as leads only: every fact that A11 relies on is proved again from the baseline code, and each checker re-verifies "
    "every reference taken from A10's records. (D5) Option (1): the helpers run on Claude Opus 5.5 at max effort on 11 "
    "and 12-Dec-2026; for any round that starts on or after 13-Dec-2026, Rama chooses max or high effort before that "
    "round starts. A change to this method or to a scope boundary is brought to Rama and ChatGPT before it is applied.")

rationale = (
    "ChatGPT's A11 investigation direction of 11-Dec-2026 asked Claude for a STUDY part plan and an itemised "
    "inherited-handoff ledger, reviewed by ChatGPT, before any fieldwork. Claude's opening checkpoint of the same day "
    "found: the protective and exit code that D-49 Q1 (b) gives A11 to study, about 3,000 lines inside A10's files; nine "
    "A10 pointer items on no A11 owner row, two of them (A05 LF-13 and LF-17) named neither in A05's A11 owner row nor "
    "in D-49; and 54 AUDIT records whose Owner text names A11 without an owner-row handoff, the situation that D-42 "
    "settled for A08. ChatGPT's review of the same day passed the checkpoint for Rama's decision and recommended the "
    "options he chose. Rama noted that A10 ran at Opus 5.5 high while, in his words, A01 to A09 used max; the records "
    "show A10's STUDY at high (D-48), A10's AUDIT at high in rounds 1 to 3 and at max in rounds 4 to 6 (D-50), five of "
    "the twelve A08 STUDY part-helper runs at high (A08 STUDY, section 1.5), A09's AUDIT at max and A09's RECONCILED "
    "TOPIC RECORD written and checked at high (A09 record, section 2), and no model named in the A01 to A07 records. "
    "Claude's check of all 80 functions of A10's six order files, made on that caution, found no protective or exit "
    "function missing from the ledger and added the cited-only row FH-38. The owner of a named path studies it (index "
    "rule 1); a decision inside another topic's file is studied by the decision's owner while the file stays with its "
    "owner, as for D-39 P2, D-41 P1, D-44 P1 and D-49 Q1.")

evidence = (
    "ChatGPT's A11 investigation direction (11-Dec-2026); Claude's A11 opening checkpoint with the STUDY part plan and "
    "the inherited-handoff ledger (both in their Revision 1), the decision sheet given to Rama, the check of A10's files "
    "and the read-back of Rama's decisions (Revision 1), and ChatGPT's reviews of the checkpoint and of the read-back, "
    "all 11-Dec-2026 (not kept as files, D-17); the approved A01 to A10 RECONCILED TOPIC RECORDS, their "
    "A11 owner rows; the A01 to A10 AUDITs and the A10 STUDY; the Audit Findings Register; the Open Issues Register; the "
    "Topic Completion Register, entry A11.")

conf_text = ("\"CONFIRMED AS WRITTEN\" (" + conf + " IST)") if conf != 'PENDING' else "\"CONFIRMED AS WRITTEN\" (PENDING)"
approval = (
    "Rama's answer in the Claude chat on 11-Dec-2026 (11:06 IST): \"Select Option A — all five decisions as "
    "recommended.\" (the first option of Claude's decision card: D1 (a), D2 (a), D3 (a), D4 (a) and D5 (1), the options "
    "recommended in Claude's decision sheet and in ChatGPT's review); his point of the same "
    "day (10:53 IST): \"All topics A01-A09 used Opus 5.5 max, But used Opus 5.5 high for A10, so A10 might have slight "
    "less depth things, suppose if we use A10 as base for A11 so be cautious and act suitably\"; his permission of the "
    "same day (09:43 IST): \"One time information: Today & tomorrow you're allowed to use Opus 5.5 with max for you and "
    "agents/helpers\"; and his read-back confirmation in the Claude chat on 11-Dec-2026, " + conf_text + ".")

d52 = "\n".join([
    "## D-52 — A11 opening decisions: the protective and exit code in A10's files, the inherited items, the records "
    "that name A11, the A11 working method and the helpers' model and effort",
    "",
    "| Field | Entry |",
    "|---|---|",
    "| Decision ID | D-52 |",
    "| Date | 2026-12-11 |",
    "| Subject | " + subject + " |",
    "| Exact decision | " + exact + " |",
    "| Rationale | " + rationale + " |",
    "| Evidence | " + evidence + " |",
    "| Rama approval | " + approval + " |",
    "| Affected documents | The A11 investigation direction (not kept as a file, D-17); the A11 topic folder (when "
    "created); the Topic Completion Register, entry A11. |",
    "| Status | APPROVED: Rama's decisions of 11-Dec-2026 (D1 to D5), which he confirmed at the read-back the same "
    "day. Their entry in this register was submitted for ChatGPT's review of its exact diff and for Rama's separate "
    "approval of its commit. |",
    "",
    "",
])
d = once(d, "\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.", "\n" + d52 +
         "**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.")
wr(DR, d)
print('written; confirmation =', conf)
