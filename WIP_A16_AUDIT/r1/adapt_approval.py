T = "/home/user/a16_work/m5/approval/tools/"
def edit(p, reps):
    S = open(p, encoding="utf-8").read()
    for a, b in reps:
        assert S.count(a) == 1, (p, S.count(a), a[:100]); S = S.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(S)
edit(T + "build_approval.py", [
 ('(options (a) on P1 and P2; another', '(options (a) on P1, P2 and P3; another'),
 ('s = git(T + AUDIT)\n', 's = open(C["AUDIT_FILE"], encoding="utf-8").read(); assert sha(s) == C["AUDIT_SHA"]      # Revision 1, as ChatGPT passed it\n'),
 ('"**Status:** APPROVED — the AUDIT of topic A16 (Document 04, section 4, step 6; "\n            "D-67, M3), "', '"**Status:** APPROVED — the AUDIT of topic A16 (Document 04, section 4, step 6; "\n            "D-67, M3), Revision 1, "'),
 ('"independent helpers (D-68) and corrected (section 13.2); passed by ChatGPT\'s step-7 review (23-Dec-2026).")\ns = eol(s, 5, "**Revision history:**", " " + RH)',
  '"independent helpers (D-68) and corrected (section 13.2); passed by ChatGPT\'s step-7 review (23-Dec-2026), and Revision 1 by "\n            f"ChatGPT\'s package review (step 12, {REVDAY}).")\ns = eol(s, 5, "**Revision history:**", f" Approved by Rama on {ISO} with the A16 topic package (Decision Register, D-69): status marked APPROVED; "\n        "content of Revision 1 unchanged; Revision 1 is committed with this approval.")'),
 ('f" At the approval, {DAY}, after ChatGPT\'s package review of {REVDAY} (step 12) "\n        "had passed every file, with no required correction: Rama\'s approval and decisions on points P1 and P2 (D-69) recorded in "',
  'f" At the approval, {DAY}, after ChatGPT\'s final package review of {REVDAY} (step 12) "\n        "had passed every file, with no correction left: Rama\'s approval and decisions on points P1, P2 and P3 (D-69) recorded in "'),
 ('r = one(r, "(committed at `4e488a30` as DRAFT; passed by ChatGPT\'s step-7 review of 23-Dec-2026)",\n        "(committed at `4e488a30` as DRAFT; passed by ChatGPT\'s step-7 review of 23-Dec-2026; marked APPROVED with this record)")',
  'r = one(r, "read here in its Revision 1 of the same day, which is submitted and committed together with this record)",\n        f"read here in its Revision 1 of the same day, passed by ChatGPT\'s package review of {REVDAY}; marked APPROVED and committed together with this record)")'),
 ('f"Each with the evidence and the options as they were put to Rama. ChatGPT\'s package review of {REVDAY} advised option (a) "\n        f"on both. Rama',
  'f"Each with the evidence and the options as they were put to Rama. ChatGPT\'s final package review of {REVDAY} advised option (a) "\n        f"on all three. Rama'),
 ('r = one(r, "that work on the baseline could still fill.\\n", "that work on the baseline could still fill." + DEC +',
  'r = one(r, "the comparison with the approved samples, is closed (AUDIT 13.4).\\n", "the comparison with the approved samples, is closed (AUDIT 13.4)." + DEC +'),
 ('r = one(r, "- **Status after this package:**', 'r = one(r, "is already judged in CW-04, CW-05, CW-18 and CW-20.\\n", "is already judged in CW-04, CW-05, CW-18 and CW-20." + DEC +\n        ": it stays an observation under CW-44; no finding is added, and no count changes.\\n")\nr = one(r, "- **Status after this package:**'),
 ('| not yet: step 12 |",\n        f"| ChatGPT has reviewed every file of the package | met: step 12, {REVDAY}, every file passed, no required correction |")',
  '| not yet: its review of 23-Dec-2026 passed eight files and asked for one check, now made (AUDIT 13.4); the revised package is before it (step 12) |",\n        f"| ChatGPT has reviewed every file of the package | met: step 12, {REVDAY}: the first review passed eight files and asked for one check (AUDIT 13.4); the final review passed every file of the revised package, with no correction |")'),
 ('f"All in this topic\'s folder, as committed at `{N8}`; the hashes were computed by program from that commit. The "\n        "registers',
  'f"All in this topic\'s folder, as committed at `{N8}`, except the AUDIT: it is Revision 1, as submitted with this record; the hashes were computed by program from these files. The "\n        "registers'),
 ('f"The files this record was written from, as committed at `{N8}`; the hashes were computed by program from that commit. "',
  'f"The files this record was written from, as committed at `{N8}`, except the AUDIT: it is Revision 1, as ChatGPT reviewed it with this record; the hashes were computed by program from these files. "'),
 ('and committed at `4e488a30`)")\nST_OLD', 'and committed at `4e488a30`; its Revision 1 passed by ChatGPT\'s package review of " + REVDAY + " and committed with the approval)")\nST_OLD'),
 ('as committed at `4e488a30`; the approval keeps every line in place.")\n', 'as committed at `4e488a30`; Revision 1 and the approval keep these lines in place.")\ns = one(s, "the layouts were approved from samples (IS-250). HISTORICAL. (AUDIT line 917)",\n        "the layouts of the e-mails were approved from samples (IS-250); for the Telegram form the baseline holds none (section 13.1). HISTORICAL. (AUDIT line 917)")\n'),
 ('"wording only; " + GATE + "; no entry, treatment', '"in CW-07 the intended-behaviour cell follows the AUDIT\'s Revision 1, which says that the approved samples are of the e-mails only; wording only; " + GATE + "; no entry, treatment'),
 ('f"Rama\'s decisions on points P1 and P2 of the record\'s section 22.1), Rama\'s decision of {DAY}.")', 'f"Rama\'s decisions on points P1, P2 and P3 of the record\'s section 22.1), Rama\'s decision of {DAY}.")'),
 ('and the two points that the RECONCILED TOPIC RECORD put to Rama', 'and the three points that the RECONCILED TOPIC RECORD put to Rama'),
 ('with the STUDY (Revision 1), the AUDIT and the six evidence files (the', 'with the STUDY (Revision 1), the AUDIT (Revision 1) and the six evidence files (the'),
 ('On the two points: (P1)', 'On the three points: (P1)'),
 ('which stay without treatment. The STUDY, the AUDIT and the six evidence files are marked APPROVED with their content unchanged.',
  'which stay without treatment. (P3) option (a): what the officer\'s reports gained after their samples were approved stays an observation under CW-44 (AUDIT, section 13.4); it is no new finding. The STUDY, the AUDIT and the six evidence files are marked APPROVED with the content that ChatGPT reviewed in the package; Revision 1 of the AUDIT, which records the comparison of the officer\'s two e-mail reports with the approved samples, is committed with the approval.'),
 ('that work on the baseline could still fill. |', 'that work on the baseline could still fill; under P3 the approved parts of the reports stand, and what the additions tell the reader is already judged in CW-04, CW-05, CW-18 and CW-20. |'),
 ('| Evidence | ChatGPT\'s step-12 review and Claude\'s review request (not kept as files, D-17);', '| Evidence | ChatGPT\'s two step-12 reviews and Claude\'s review requests (not kept as files, D-17);'),
 ('the STUDY, the AUDIT and the six evidence files as committed at `{N8}` (their hashes,', 'the AUDIT, Revision 1, as reviewed, SHA-256 {C["AUDIT_SHA"]}, before the marking; the STUDY and the six evidence files as committed at `{N8}` (the hashes,'),
 ('f"{REVDAY}: every file passed, no required correction), with Rama\'s decisions on the two points of the record\'s section "\n            "22.1 (P1 and P2, option (a) each).',
  'f"{REVDAY}: the first review passed eight files and asked for one check, the comparison of the officer\'s two e-mail reports with the approved samples; the final review passed every file of the revised package, with no correction), with Rama\'s decisions on the three points of the record\'s section "\n            "22.1 (P1, P2 and P3, option (a) each).'),
 ('      "; the AUDIT is unchanged.", "; the AUDIT\'s content is unchanged."))',
  '      "; the AUDIT is unchanged.", f"; the AUDIT was unchanged by it. Revision 1 (23-Dec-2026; its sections 13.1, 13.2 and 13.4, CW-44 and one source of CW-07) records the comparison of the "\n      f"officer\'s two e-mail reports with the approved samples, which ChatGPT\'s first package review had asked for: MATCH, no result or count changed; read by independent read-only helpers until no finding was open, passed by ChatGPT\'s final package review ({REVDAY}) and committed with the approval."))'),
 ('f"submitted with the topic package for ChatGPT\'s review (step 12), which passed it on {REVDAY} with no required correction; "',
  'f"submitted with the topic package for ChatGPT\'s review (step 12), which asked for one check and, after it, passed the revised record on {REVDAY} with no correction; "'),
 ('Its section 22.1 put two points to "', 'Its section 22.1 put three points to "'),
 ('"decisions on points P1 and P2 of the record\'s section 22.1 (option (a) each);', '"decisions on points P1, P2 and P3 of the record\'s section 22.1 (option (a) each);'),
])
edit(T + "check_approval.py", [
 ('    f = p.split("/")[-1]; o, n = old(p), new(p); L, M = o.split("\\n"), n.split("\\n")\n',
  '    f = p.split("/")[-1]; o, n = old(p), new(p)\n    if p == A: rev1 = open(C["AUDIT_FILE"], encoding="utf-8").read(); ck("1 the AUDIT starts from Revision 1 as ChatGPT passed it", sha(rev1) == C["AUDIT_SHA"]); base_audit, o = o, rev1\n    L, M = o.split("\\n"), n.split("\\n")\n'),
 ('REC = T + C["REC"]\n', '''m = new(A).split("\\n"); q = base_audit.split("\\n"); dd = [x for x in difflib.SequenceMatcher(None, q, m, autojunk=False).get_opcodes() if x[0] != "equal"]
ck("1 AUDIT against main: lines 3, 5, 917, 1127 and 1282 replaced; one line (13.2) and section 13.4 inserted; nothing removed", [(x[1] + 1, x[2]) for x in dd if x[0] == "replace"] in ([(3, 3), (5, 5), (917, 917), (1127, 1127), (1282, 1282)],) and [x[0] for x in dd if x[0] != "replace"] == ["insert", "insert"] and not [x for x in dd if x[0] == "insert" and x[1] < 1290], dd)
REC = T + C["REC"]
'''),
 ('ck("2 record: 17 lines changed,', 'ck("2 record: 18 lines changed,'), ('len(lines) == 17 and', 'len(lines) == 18 and'),
 ('all(sha(old((G if "REGISTER" in f else T) + f)) == h for f, h in tab6.items()))', 'all(sha(rev1 if T + f == A else old((G if "REGISTER" in f else T) + f)) == h for f, h in tab6.items()))'),
 ('"2 record: 12 hashes at the base commit unchanged and right"', '"2 record: 11 hashes at the base commit and the hash of the AUDIT\'s Revision 1 unchanged and right"'),
 ('ck("2 record: two decisions of Rama, each option (a)"', 'ck("2 record: three decisions of Rama, each option (a)"'), ('% DAY, r)) == 2)', '% DAY, r)) == 3)'),
 ('((AF, [5] + at(AF, ("**Source:**", "**Entries:**")), "Eighty-fourth", 3)', '((AF, sorted([5] + at(AF, ("**Source:**", "**Entries:**", "| CW-07 | `scripts"))), "Eighty-fourth", 4)'),
])
edit(T + "mk_message.py", [
 ("ChatGPT's review of every package file (PASS, no required correction).", "ChatGPT's review of every package file (PASS, no correction left)."),
 ("marked APPROVED; the STUDY (Revision 1), the AUDIT and the six evidence files\nmarked APPROVED, their content unchanged.\n",
  "marked APPROVED; the STUDY, the AUDIT and the six evidence files marked\nAPPROVED. The AUDIT is Revision 1: the officer's two e-mail reports compared\nwith the approved samples (CW-44, MATCH; new section 13.4); no result or\ncount changed. The other files keep their content.\n"),
 ("A16 may close with A16-01 to A16-16 open and two records (SD-15, JR-17)\nUNKNOWN / NOT ESTABLISHED.\n", "A16 may close with A16-01 to A16-16 open and two records (SD-15, JR-17)\nUNKNOWN / NOT ESTABLISHED; P3 (a), the later additions to the reports stay an\nobservation under CW-44.\n"),
 ("(ninety-third version): the A16 source lines and the AFR entries line record\nthe approval.", "(ninety-third version): the A16 source lines and the AFR entries line record\nthe approval; the AFR's CW-07 cell follows the AUDIT's Revision 1."),
])
edit(T + "reading_copy.py", [
 ('The RECONCILED TOPIC RECORD is compared with the version ChatGPT reviewed ({C[\'DRAFT_SHA\'][:8]}); "\n     "in the exact diff it is a new file.',
  'The RECONCILED TOPIC RECORD and the AUDIT are compared with the versions ChatGPT reviewed ({C[\'DRAFT_SHA\'][:8]} and {C[\'AUDIT_SHA\'][:8]}); "\n     "in the exact diff the record is a new file, and the AUDIT also shows the changes of its Revision 1.'),
 ('if "RECONCILED" in f else\n', 'if "RECONCILED" in f else open(C["AUDIT_FILE"], encoding="utf-8").read() if f.startswith("A16_AUDIT_2026") else\n'),
])
edit(T + "build_package.sh", [('export A16_RECORD=$REC\n', 'export A16_RECORD=$REC A16_AUDIT_FILE=$(val AUDIT_FILE)\n')])
