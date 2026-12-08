"""C3: turn the DRAFT record fragments into the APPROVED record (Revision 2). Working file; never committed (D-17).
Usage: python3 -I approve_record.py <frag_dir> <hashes.json>"""
import sys, json, os
D = sys.argv[1]; H = json.load(open(sys.argv[2]))
def rep(fn, o, n, cnt=1):
    p = os.path.join(D, fn); t = open(p).read(); assert t.count(o) == cnt, (fn, o[:80], t.count(o)); open(p, 'w').write(t.replace(o, n))
DEC = "*Rama's decision, 08-Dec-2026 (Decision Register, D-47):*"
F1, F5 = 'f01_header.md', 'f05_partD.md'
# header
t = open(os.path.join(D, F1)).read()
i = t.index('**Status:** DRAFT'); j = t.index('\n', i)
t = t[:i] + ("**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A09 (Document 04, section 4, steps 9 and 10), the topic's "
             "authoritative document, approved by Rama on 2026-12-08 with the A09 topic package (Decision Register, D-47), after ChatGPT's "
             "review of every package file") + t[j:]
open(os.path.join(D, F1), 'w').write(t)
rep(F1, "instead of adding those two readings to the 24; wording only.",
    "instead of adding those two readings to the 24; wording only. Revision 2, 2026-12-08, after ChatGPT's PASS of Revision 1 as corrected "
    "and Rama's approval of the package: Rama's decisions of 08-Dec-2026 on section 22.1 (P1 option A, P2 option (a), P4 option (a); P3 "
    "and P5 needing no separate decision) recorded in that section and in section 19 (with the entries' \"Next action\" cells as the "
    "approval records them); sections 23 and 24 brought to the approved position (the closure wording; the hashes of the files as marked "
    "APPROVED); the Sources line notes that the STUDY and the AUDIT are marked APPROVED with this record; after ChatGPT's review of the approval commit of the same day, point P5, item 1, and section 19 distinguish the reading status of the Status cells of A09-01 to A09-12 (OPEN QUESTION, unchanged) from their treatment clause, corrected at approval to name the finding's T3 treatment as OPEN; status marked APPROVED; no finding, count, classification, treatment or open item changed.")
rep(F1, "D-44, D-45 and D-46; the A01 to A08 RECONCILED TOPIC RECORDS", "D-44, D-45, D-46 and D-47; the A01 to A08 RECONCILED TOPIC RECORDS")
rep(F1, "(Revision 1, DRAFT, committed at `14c9eaf`;", "(Revision 1, committed at `14c9eaf` as DRAFT and marked APPROVED with this record;")
rep(F1, "(Revision 1, DRAFT, committed at `1d6e62a`;", "(Revision 1, committed at `1d6e62a` as DRAFT and marked APPROVED with this record;")
# 22.1
rep(F5, "### 22.1 Points put to Rama with the package\n\nOPEN FOR RAMA.",
    "### 22.1 Points put to Rama with the package\n\nDecided by Rama on 08-Dec-2026 (Decision Register, D-47); his decision is recorded under each point. Before that, OPEN FOR RAMA.")
def after_line(fn, startswith, newline):
    p = os.path.join(D, fn); L = open(p).read().split('\n')
    idx = [k for k, l in enumerate(L) if l.startswith(startswith)]
    assert len(idx) == 1, (startswith, len(idx)); L.insert(idx[0] + 1, newline); open(p, 'w').write('\n'.join(L))
after_line(F5, "- *Options.* (A) Approve the package", "- " + DEC + " Option (A): the package approved; A09 closes under Document 05, section 11.2, once ChatGPT has verified the approval commit, every unresolved item of Part D carried forward and kept visible in the Open Issues Register (Document 05, section 11.3); closing resolves none of them. His statement recorded with the decision: \"we are in Phase-1, so recorded everything which means we are not going to solve anything, instead just record then while phase-2 we will re-open then discuss then solve or redesign\".")
after_line(F5, "- *Options* (for all 15 together", "- " + DEC + " Option (a), for all 15: each reading kept OPEN as recorded; no KNOWN DEFECT is given; the entries stay OPEN QUESTION and are carried forward under Document 05, sections 11.2 and 11.3; the \"Next action\" cells of A09-01 to A09-12 record this at approval (point P5, item 1). The ISSUE, MATCH and UNKNOWN counts are unchanged.")
after_line(F5, "- *Options.* For information;", "- " + DEC + " No separate decision (information).")
after_line(F5, "- *Options.* (a) Rama accepts that no OPEN item", "- " + DEC + " Option (a): no OPEN item bars closure.")
p = os.path.join(D, F5); t = open(p).read()
k = t.index("**P5. Register maintenance due at approval**"); e = t.index("\n\n### 22.2", k)
t = t[:e] + "\n\n" + DEC + (" No separate decision: item 1 made in the approval commit (each \"Next action\" cell: \"None in the intent discussion; at the "
    "RECONCILED TOPIC RECORD (section 22.1, point P2) Rama kept the reading OPEN on 08-Dec-2026 (Decision Register, D-47); it is carried "
    "forward OPEN (Document 05, sections 11.2 and 11.3; D-24).\"; each Status cell's treatment clause naming the finding's T3 treatment "
    "as OPEN, with its batch, group and Open Issues Register entry, for example \"PD-06's treatment T3, OPEN (A09 batch 2, group PD-A; Open "
    "Issues Register A09-37)\", the reading status OPEN QUESTION unchanged); item 2 made with the UNDER REVIEW update (`6db86f3`); the STUDY, the "
    "AUDIT and the ten evidence files marked APPROVED in the approval commit (status and revision lines only).") + t[e:]
open(p, 'w').write(t)
rep(F5, "Their Status cells, which record each reading as OPEN QUESTION, are not changed: the treatments raised in batches 2 to 8 (T3) decided no reading (section 10).",
    "Their Status cells record two things. The reading status, OPEN QUESTION, is not changed: the treatments raised in batches 2 to 8 (T3) decided no reading (section 10). Their treatment clause, \"treatment not yet raised (batches 2 to 8)\", is out of date, since each finding's treatment was raised and left OPEN (T3); at approval it is corrected, wording only, to name that treatment, T3, OPEN, with its batch, group and Open Issues Register entry (section 20); no treatment decision changes.")
# 19
rep(F5, "they are brought up to date after Rama's decision on point P2 (section 22.1, point P5).",
    "at approval they record that Rama kept the readings OPEN on 08-Dec-2026 (D-47) and that each is carried forward OPEN, and the treatment clause of their Status cells names the finding's T3 treatment, OPEN, the reading status staying OPEN QUESTION (section 22.1, points P2 and P5).")
# 23
p = os.path.join(D, F5); t = open(p).read()
k = t.index("## 23. Closure position\n\n") + len("## 23. Closure position\n\n"); e = t.index("\n\nDocument 04, section 11 (before closure):", k)
t = t[:k] + ("A09 was IN PROGRESS at commit `c31c79d` (Topic Completion Register, entry A09), and UNDER REVIEW from the submission of this "
    "package for ChatGPT's review on 08-Dec-2026 (recorded at `6db86f3`, reviewed by ChatGPT and committed on Rama's approval, as A08's "
    "was). ChatGPT's package review of 08-Dec-2026 did not pass the first version of this record (findings M-01 to M-04) and its fresh "
    "review did not pass Revision 1 (finding M-05); it passed Revision 1 as corrected, with the UNDER REVIEW update, the same day. Rama "
    "approved the package on 08-Dec-2026 with his decisions on section 22.1 (Decision Register, D-47). A09 closes when ChatGPT has verified "
    "the approval commit; A10 may then start (D-23).") + t[e:]
open(p, 'w').write(t)
rep(F5, "| Condition | Position at `c31c79d` |", "| Condition | Position at approval |")
rep(F5, "; the points of section 22.1 pending Rama's decision |", "; the points of section 22.1 decided by Rama on 08-Dec-2026 (D-47) |")
rep(F5, "| ChatGPT's review of every package file | pending (step 12) |",
    "| ChatGPT's review of every package file | done (step 12): the package review of 08-Dec-2026 (not passed: M-01 to M-04), the fresh review of Revision 1 (not passed: M-05) and the review of Revision 1 as corrected, with every package file (PASS, 08-Dec-2026) |")
rep(F5, "| Rama's approval of the topic document and package | pending (step 13); not approved |",
    "| Rama's approval of the topic document and package | given on 2026-12-08 (step 13; Decision Register, D-47) |")
rep(F5, "| committed, and the commit verified by ChatGPT | pending: this record is to be committed with the approval, with the STUDY, the AUDIT and the ten evidence files marked APPROVED in the same commit; ChatGPT's verification of that commit closes the topic |",
    "| committed, and the commit verified by ChatGPT | this record is committed with the approval, and the STUDY, the AUDIT and the ten evidence files are marked APPROVED in the same commit; ChatGPT's verification of that commit closes the topic |")
rep(F5, "| topic status updated | IN PROGRESS at `c31c79d`; UNDER REVIEW from the submission of the package; APPROVED BY RAMA at approval; CLOSED after ChatGPT's verification of the approval commit (Topic Completion Register) |",
    "| topic status updated | IN PROGRESS at `c31c79d`; UNDER REVIEW from 08-Dec-2026 (recorded at `6db86f3`); APPROVED BY RAMA at approval (2026-12-08, D-47); CLOSED after ChatGPT's verification of the approval commit (Topic Completion Register) |")
rep(F5, "and the points of section 22.1 as he decides them.", "and the points of section 22.1 as he decided them on 08-Dec-2026 (D-47).")
rep(F5, "the \"Next action\" cells of A09-01 to A09-12 would record, at approval, Rama's decision on point P2.",
    "the \"Next action\" cells of A09-01 to A09-12 record, at approval, that Rama kept the readings OPEN (point P2; D-47).")
rep(F5, "(section 22.1, point P4, for Rama's decision)", "(section 22.1, point P4; Rama agreed on 08-Dec-2026, D-47)")
# 24
p = os.path.join(D, F5); t = open(p).read()
k = t.index("SHA-256 hashes of the files as committed at `c31c79d`"); e = t.index("This record cannot carry its own hash.", k)
t = t[:k] + "SHA-256 hashes of the files as committed with the approval (status and revision lines marked APPROVED, content otherwise unchanged). " + t[e:]
t = t.replace("| SHA-256 (DRAFT, at `c31c79d`) |", "| SHA-256 (APPROVED, at the approval commit) |")
t = t.replace("| not yet committed (the approval commit) |", "| the approval commit |")
t = t.replace("the STUDY (DRAFT, Revision 1)", "the STUDY (APPROVED, Revision 1)").replace("the AUDIT (DRAFT, Revision 1)", "the AUDIT (APPROVED, Revision 1)")
t = t.replace("ISB-R1 to ISB-R4 (DRAFT, Revision 1 with its alignment)", "ISB-R1 to ISB-R4 (APPROVED; Revision 1 with its alignment)")
for old, new in H['map'].items():
    assert t.count(old) == 1, (old, t.count(old)); t = t.replace(old, new)
o = "as committed at `c31c79d47811ac6d2d627b8f8202e2389f806b51` (the Topic Completion Register's UNDER REVIEW update and the approval updates to follow)."
assert t.count(o) == 1
t = t.replace(o, "as committed at `c31c79d47811ac6d2d627b8f8202e2389f806b51`, with the Topic Completion Register's UNDER REVIEW update (`6db86f3`) and the approval updates of the approval commit (D-47).")
o = "and `c31c79d` (the 13 unraised UNKNOWN rows' wording)."
assert t.count(o) == 1
t = t.replace(o, "`c31c79d` (the 13 unraised UNKNOWN rows' wording) and `6db86f3` (A09 UNDER REVIEW).")
open(p, 'w').write(t)
print('record approved fragments ready')
