"""Writes the A14 opening checkpoint and review request. Usage: python3 -I -B make_request.py OPENING_DIR HH:MM DATE"""
import hashlib, re, sys
d, hm, day = sys.argv[1:4]
v = dict(l.strip().split("=") for l in open(d + "/vars.sh"))
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
msg = open(d + "/tools/MESSAGE.txt").read(); ld = f"{day[8:]}-Dec-2026"; B = d + "/built/"
DN = f"A14_OPENING_EXACT_DIFF_FROM_3bca8347_{day}.txt"
HN = f"A14_OPENING_INHERITED_ITEMS_LIST_FOR_CHATGPT_{day}.txt"
RN = f"A14_OPENING_CHECKPOINT_AND_DIFF_REVIEW_REQUEST_FOR_CHATGPT_{day}.txt"
df = open(d + "/pkg/" + DN, encoding="utf-8").read(); assert h(d + "/pkg/" + DN) == v["DSHA"]
ins = sum(l.startswith("+") and not l.startswith("+++") for l in df.split("\n")); dele = sum(l.startswith("-") and not l.startswith("---") for l in df.split("\n"))
assert df.count("diff --git") == 3
inv = [l.strip().split("|") for l in open(d + "/tools/inventory.txt")]
assert len(inv) == 8 and sum(int(x[1]) for x in inv) == 2671
IL = "\n".join(f"      {x[0]:44} {int(x[1]):4} lines   last changed {x[2]}{' (*)' if x[3] != '0' else ''}{'   package marker, see 2.3' if x[0].endswith('__init__.py') else ''}" for x in inv)
idx = open(B + "MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md", encoding="utf-8").read()
rows = "\n".join("      " + l for l in idx.split("\n") if re.match(r"\| P[789][^|]*\| A(14|15|18|19|20) ", l))
t = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A14 OPENING: CHECKPOINT AND EXACT DIFF, FOR CHATGPT'S REVIEW
Date: {ld}, {hm} IST
From: Claude (Opus 5.6), for ChatGPT (through Rama)
Please reply once, as one .txt file, with every point marked REQUIRED or MINOR. This request is complete in itself.

1. WHAT IS ASKED
Please review the exact diff (file 2) and the commit message (section 5), and answer PASS or name what is wrong. File 3 is the exact list of the
inherited items. This is the checkpoint of your direction of 24-Dec-2026 (Part 4).
Nothing is committed for A14, no fieldwork has been done, and Claude has read no A14 file: only names, sizes, line counts and dates.
Rama gets the commit card only after your PASS.

2. OPENING CHECKPOINT
2.1 Position. A20 is CLOSED ({v["BASE"]} = main; your PUSH VERIFIED, 24-Dec-2026). A14's
    prerequisites, A01 and A03, are closed. Rama's decisions, both of 24-Dec-2026: the order (20:37 IST), "OPTION A — A14 → A15 → A18 → A19.", and the
    start (20:42 IST), "Yes. Option - A (start it in new thread with applicable heading)", on the card "Start A14 now, in a new thread, with ChatGPT's
    direction as written?".
2.2 What the order change does. D-74 (D1) replaces only the order that D-67 (D1) set for the topics after A20. D-67's text is not changed and its other
    decisions stay in force. Section 2 of the index after the change:
{rows}
    The Order lines of A14, A15 and A18 follow. A19's line (P9) and A20's line ("after A17 and before A18") stay true and are not changed.
2.3 File inventory: 8 files, 2,671 lines, all present at 970aabf3c78d777d9d34549e021f7c8e756c7bdb.
{IL}
    (*) Changed once, on 09-Sep-2026, after the last merge that the deploy ledger records as deployed (686df1c8, 02-Sep-2026; HISTORICAL). Whether that
        change ever ran in production is UNKNOWN / NOT ESTABLISHED. The other files are older.
    Seven files are named by the index: five in the A14 entry's list for alerts/, the unit, and scripts/alert_watcher.py, which Appendix A assigns to A14.
    alerts/__init__.py is different: neither that list nor any other entry names it, and Appendix A covers scripts/ only. D-74 (A1) records it as the
    folder's package marker, gives it no owner and leaves its place to S1. A04 treated broker/__init__.py in the same way.
2.4 Not A14's (each stays with its topic and is read at the interface only): the event producers of A01 to A13, A15 to A18 and A20, with the direct sends
    and call sites in main.py (A01) and orders/mis_autosquareoff.py (A12); config/ (A02); the other units and timers in deploy/systemd/; A16's schedule,
    registry and heartbeat helper; A20's own report.py and deliver.py; ops_dashboard/ (A15); the 17 test files with alert, telegram or notifier in their
    names (A19). docs/ is HISTORICAL: evidence of intent only.
2.5 Scope ambiguity: nothing that needs Rama.
2.6 Inherited items (file 3 gives every ID with its result, treatment status and A14's part):
    (a) 104 entries in the A14 owner rows of 14 approved records: A01 14, A02 7, A03 25, A04 5, A05 8, A06 11, A07 6, A09 4, A10 4, A12 2, A13 6, A16 7,
        A17 3, A20 2. A08 leaves nothing. The A11 AUDIT (section 13.1) hands over 20 more records.
    (b) 15 Open Issues Register entries by Owner; all 15 IDs confirmed, with their wording and status.
    (c) 15 Audit Findings Register rows that name A14; all identified.
    (d) 46 AUDIT records whose Owner text names A14 with no such handoff, on the count at this opening.
    The groups overlap; there is no grand total. The STUDY's ledger completes the list and keeps a mention apart from a handoff.
2.7 CORRECTION of Claude's preliminary counts, which your direction repeats:
    - 93 owner-row entries was too low; it is 104. The A09 and A10 owner rows are NOT empty: they hold four entries each (A09 PD-27, RE-16, GA-01, GA-04; A10
      AS-08, AS-11, AL-04, AL-14). The program behind the first count could not read their layout and also missed three A01 IDs (C5, C10e, C36d).
    - Two of the five further register mentions are not mentions of the topic: A08-36 does not name A14, and in A09-12 "item A14" is a batch item.
    - A08 (nothing) is confirmed. The four and three lines first reported for A08 and A11 were lines that name A14; A11's 20 records are the real handoff.
2.8 STUDY evidence plan (static reading only; your question groups 1 to 9 in brackets; group 9, the labels, applies to all):
    - A14_SOURCE_FILE_INVENTORY: owned, boundary and excluded files, with callers and last change; active, fallback and declared paths [1].
    - A14_NOTIFIER_AND_DELIVERY_CONTRACTS: telegram_notifier.py, critical.py and delivery.py: severities, payloads, formats, settings and names of
      variables, timeouts, retries, limits, results given to the caller, records kept [2, 3, 4, 8].
    - A14_ALERT_WATCHER_AND_ITS_UNIT: the alert files' life, e-mail and fallback, state files, start, stop and supervision as declared; A16 cross-referenced
      [3, 4, 5, 8].
    - A14_CRON_AND_MIS_SQUARE_OFF_NOTICES: cron_alerts.py and mis_squareoff_notifier.py, the event behind each notice and its owner [2, 3, 6].
    - A14_ALERT_CALL_SITES: every call site in other topics: producer, event, payload, A14 entry point [6, 7].
    - A14_PRIOR_TOPIC_HANDOFFS: every inherited item with A14's side, and the boundaries of 2.4 [7, 8].
    The STUDY then follows the flows across these files, answers the nine groups and lists what stays UNKNOWN / NOT ESTABLISHED.
2.9 Method (D-74, D2 and D3): M1 to M5 as for A20, no helpers. Opus 5.6 at max effort for the study and audit fieldwork, xhigh for everything else.
    Claude's separate self-check comes before each submission.
2.10 One difference from your Part 3, M4: you ask for "manageable batches". Rama's standing instruction (23-Dec-2026, 07:16 IST) is that all issues of a topic
    come to Rama in one instance, on one combined issue sheet, split into files only when a limit requires it. Claude follows that; the exact answers, the
    read-back and the rest of M4 stay as you wrote them.
2.11 Safety (D-74, A3). Your Part 2, section D, is followed as written: names, types and locations only; placeholders for addresses, chat identifiers and
    persons; no original value in a hash list or elsewhere; no leak investigation and no GitHub issue. No legacy file is run, imported or tested; no
    messaging, mail, broker, VM or webhook endpoint is contacted.

3. THE DIFF (file 2: three files, {ins} insertions, {dele} deletions; no other file or topic changed)
    - DECISION_REGISTER_2026-11-04.md: the 56th version sentence and D-74. D1 to D3 are Rama's decisions; A1 to A4 only apply the approved index, your
      direction, D-07 and D-28. One entry holds the order and the opening, as D-67 did for A16.
    - TOPIC_COMPLETION_REGISTER_2026-11-04.md: the 179th version sentence, the A14 entry (IN PROGRESS, the STUDY stage), and "Topics not yet opened": A15, A18
      and A19, in that order. The A20 entry, whose text still names A18 as the next topic, is not touched; D-74 says how it is read.
    - MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md: section 2, the Order lines of A14, A15 and A18, and the revision history. No topic, scope, path,
      coverage, prerequisite or ownership changes.
    The proposed register text records Rama's opening decision and is the intended register state after this exact change is approved and
    committed. The dates in the revision history and entries record the decision/version dates, not the later commit time; they remain
    24-Dec-2026 if the commit occurs after midnight IST. No separate pending and approved copies of the register are required.

4. CHECKS (from tool output)
    - Validator on the changed tree: CHECKS RUN: 95; RESULT: PASS (0 failed).
    - Identifier scan of the three changed files and the diff: SCANNED 4 files; FINDINGS 0.
    - Commit and post-push scripts rehearsed with file 2 on a throwaway local origin: K0 to K9 and F0 to F6 PASS.
    - Base {v["BASE"]}; tree after the change {v["TREE"]}.

5. PROPOSED COMMIT MESSAGE (author: Rama's GitHub noreply address)
""" + "".join("    " + l + "\n" if l else "\n" for l in msg.rstrip("\n").split("\n")) + f"""
6. AFTER YOUR PASS
    With Rama's approval Claude commits and pushes exactly file 2, checks the push from a fresh clone and sends you the report. The STUDY
    starts only after your PUSH VERIFIED.

7. FILES (SHA-256)
1 {RN} (this file)
2 {DN}
  {v["DSHA"]}
3 {HN}
  {h(d + "/pkg/" + HN)}
Message file: {h(d + "/tools/MESSAGE.txt")}
Files after the change (for reference, not attached):
""" + "".join(f"  {n}\n    {h(B + n)}\n" for n in ("DECISION_REGISTER_2026-11-04.md", "TOPIC_COMPLETION_REGISTER_2026-11-04.md", "MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md")) + """ChatGPT Sources: no change now. After the commit, three files are replaced, one for one: the Decision Register, the Topic Completion Register and the
Master System Investigation Index. Claude names them then.

END
"""
open(d + "/pkg/" + RN, "w", encoding="utf-8").write(t)
print(max(len(l) for l in t.split("\n")), re.findall(r"[{}]", t), ins, dele)
