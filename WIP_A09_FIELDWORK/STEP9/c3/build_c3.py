"""C3 (A09 approval commit) builder. Working file; never committed (D-17). Run from anywhere: python3 -I build_c3.py"""
import os, re, json, hashlib, subprocess
P = '/home/claude/algocore_prep'; C3 = '/home/claude/a09_fieldwork/STEP9/c3'
TF = P + '/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/'
RG = P + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
D47 = "(Decision Register, D-47)"
def rd(p): return open(p, encoding='utf-8').read()
def wr(p, t): open(p, 'w', encoding='utf-8').write(t)
def once(t, o, n, cnt=1):
    assert t.count(o) == cnt, (o[:90], t.count(o)); return t.replace(o, n)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def set_status(p, new):
    L = rd(p).split('\n'); i = [k for k, l in enumerate(L) if l.startswith('**Status:** DRAFT')]; assert len(i) == 1, p
    L[i[0]] = new
    j = [k for k, l in enumerate(L) if l.startswith('**Revision history:**')]; assert len(j) == 1, p
    L[j[0]] = L[j[0]].rstrip() + " Approved by Rama on 2026-12-08 with the A09 topic package " + D47 + ": status marked APPROVED; content unchanged."
    wr(p, '\n'.join(L))
# 1. package files
old = {}
files = ['A09_STUDY_2026-12-01.md', 'A09_AUDIT_2026-12-06.md'] + ['evidence/' + f for f in sorted(os.listdir(TF + 'evidence'))]
assert len(files) == 12, files
for f in files: old[f] = sha(TF + f)
set_status(TF + 'A09_STUDY_2026-12-01.md', "**Status:** APPROVED — the STUDY of topic A09 (Document 04, section 4, step 4), Revision 1, approved by Rama on 2026-12-08 with the A09 topic package " + D47 + "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6)")
set_status(TF + 'A09_AUDIT_2026-12-06.md', "**Status:** APPROVED — the AUDIT of topic A09 (Document 04, section 4, step 6), Revision 1, approved by Rama on 2026-12-08 with the A09 topic package " + D47 + "; where it and the RECONCILED TOPIC RECORD differ, the record governs")
for f in files[2:]:
    if 'AUDIT_INTENT' in f:
        set_status(TF + f, "**Status:** APPROVED — evidence for the A09 AUDIT (Document 04, section 4, step 6), approved by Rama on 2026-12-08 with the A09 topic package " + D47)
    else:
        set_status(TF + f, "**Status:** APPROVED — evidence for the A09 STUDY, approved by Rama on 2026-12-08 with the A09 topic package " + D47)
hm = {old[f]: sha(TF + f) for f in files}
json.dump({'map': hm, 'files': {f: [old[f], sha(TF + f)] for f in files}}, open(C3 + '/hashes.json', 'w'), indent=1)
# 2. record
subprocess.run(['rm', '-rf', C3 + '/frag'], check=True)
subprocess.run(['cp', '-r', '/home/claude/a09_fieldwork/STEP9/scratch', C3 + '/frag'], check=True)
b = rd(C3 + '/frag/build.py')
b = b.replace("S='/home/claude/a09_fieldwork/STEP9/scratch/'", "S='" + C3 + "/frag/'").replace("OUT='/home/claude/a09_fieldwork/STEP9/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md'", "OUT='" + C3 + "/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md'")
wr(C3 + '/frag/build.py', b)
g = rd(C3 + '/frag/gen_tables.py'); wr(C3 + '/frag/gen_tables.py', g.replace("S='/home/claude/a09_fieldwork/STEP9/scratch/'", "S='" + C3 + "/frag/'"))
subprocess.run(['python3', '-I', C3 + '/frag/build.py'], check=True, cwd=C3 + '/frag')
assert sha(C3 + '/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md') == '7cdf030f0a55cc873cffd7853be170ec60ce390ef4a3f76573fccc44f1b620f1', 'draft rebuild differs'
subprocess.run(['python3', '-I', C3 + '/approve_record.py', C3 + '/frag', C3 + '/hashes.json'], check=True)
subprocess.run(['python3', '-I', C3 + '/frag/build.py'], check=True, cwd=C3 + '/frag')
subprocess.run(['cp', C3 + '/A09_RECONCILED_TOPIC_RECORD_2026-12-08.md', TF], check=True)
# 3. Decision Register
p = RG + 'DECISION_REGISTER_2026-11-04.md'; t = rd(p)
entry = """## D-47 — Approval of the A09 topic package

| Field | Entry |
|---|---|
| Decision ID | D-47 |
| Date | 2026-12-08 |
| Subject | The A09 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11), with Rama's decisions on the points of the RECONCILED TOPIC RECORD, section 22.1 |
| Exact decision | Rama approves the complete A09 topic package: the RECONCILED TOPIC RECORD (`A09_RECONCILED_TOPIC_RECORD_2026-12-08.md`, Revision 2) as A09's authoritative topic document, with the STUDY (Revision 1), the AUDIT (Revision 1) and the ten evidence files, and the register entries: the Audit Findings Register's 99 A09 entries and the A09 treatment decisions of batches 1 to 8, the Open Issues Register's entries A09-01 to A09-66 and the Topic Completion Register. The STUDY, the AUDIT and the ten evidence files are marked APPROVED with their substantive content unchanged. The RECONCILED TOPIC RECORD is marked APPROVED, with Rama's decisions on section 22.1 recorded and its closure wording and evidence index updated, as its revision history records. The registers receive the approval and status updates described here; the "Next action" cells of A09-01 to A09-12 record that he kept the readings OPEN, and the treatment clause of their Status cells names the finding's existing T3 treatment as OPEN instead of "treatment not yet raised (batches 2 to 8)", the reading status staying OPEN QUESTION (the record's section 22.1, point P5, item 1). No new decision or underlying issue-state change is made, and no finding, count, classification or treatment changes. A09 closes, with its open items still visible and carried forward (the 36 batch-1 entries answered OPEN, A09-01 to A09-36, with the 15 contested KNOWN DEFECT readings kept OPEN and none given: A09-01 to A09-12, A09-19 and A09-22, FL-13 and FL-15 following A08-01; the 30 treatment entries left OPEN by T3, A09-37 to A09-66, covering all 80 ISSUE findings; the design details of the accepted considerations left to Phase 2; the 19 UNKNOWN / NOT ESTABLISHED items; the RECONCILED TOPIC RECORD, Part D; Document 05, sections 11.2 and 11.3; D-24), once ChatGPT has verified the approval commit; closing resolves none of them, and no V2 requirement is created. On the points of section 22.1 he decided, on 08-Dec-2026: (P1) option A, the package approved, A09 closing under Document 05, section 11.2, with every unresolved item carried forward and kept visible; (P2) option (a), all 15 readings kept OPEN, no KNOWN DEFECT given, the ISSUE, MATCH and UNKNOWN counts unchanged; (P4) option (a), no OPEN item a material evidence gap or unreviewed contradiction that bars closure; (P3) and (P5) needed no separate decision. His statement recorded with these decisions: "we are in Phase-1, so recorded everything which means we are not going to solve anything, instead just record then while phase-2 we will re-open then discuss then solve or redesign". |
| Rationale | ChatGPT reviewed every file of the package. Its package review of 08-Dec-2026 did not pass the first version of the record (findings M-01 to M-04: the Topic Completion Register's STUDY and Status wording; point P5 limited to the register maintenance due at approval; A09-Q-04 reconciled by D-44, P1 and P5; point P4 realigned), and its fresh review did not pass Revision 1 (finding M-05: the batch-1 question count); it passed Revision 1 as corrected, with the Topic Completion Register's UNDER REVIEW update (committed at `6db86f3` on Rama's go-ahead), the same day, and gave its recommendation on points P1, P2 and P4 of section 22.1 (P1 option A, P2 option (a), P4 option (a)), which Rama followed. Every A09 issue has been raised with Rama and its treatment or OPEN status recorded, and Rama has left each unresolved item open (the RECONCILED TOPIC RECORD, sections 18 to 23). |
| Evidence | ChatGPT's package review, its fresh review and its review of the corrected package with every package file, all 08-Dec-2026, and its recommendation note on section 22.1 of the same day (not kept as files, D-17); the record reviewed with SHA-256 7cdf030f0a55cc873cffd7853be170ec60ce390ef4a3f76573fccc44f1b620f1 before the approval marking; the other files against GitHub main at `6db86f3d74aabc8da0dc3bdfbadbeba5ba469d48`; Claude's read-back of Rama's decisions, 08-Dec-2026 (not kept as a file, D-17). |
| Rama approval | Rama's answers in the Claude chat on 2026-12-08, after ChatGPT's PASS of the package: on section 22.1, "Refer above/below attached screenshot & .txt file", pointing to ChatGPT's recommendation note (P1 option A, P2 option (a), P4 option (a)) and to his statement in the ChatGPT chat quoted above; and, on Claude's read-back of those decisions, "Confirmed as written" (08-Dec-2026, 20:12 IST). |
| Affected documents | The A09 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the ten evidence files); the Audit Findings Register; the Open Issues Register; the Topic Completion Register. |
| Status | APPROVED. A09 closes when ChatGPT has verified the approval commit; the next topic, A10, may then start under D-23. |

"""
t = once(t, "\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.", "\n" + entry + "**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.")
t = once(t, "Rama's decision of 02-Dec-2026, recorded with the commit of the A09 AUDIT.\n",
         "Rama's decision of 02-Dec-2026, recorded with the commit of the A09 AUDIT. Twenty-ninth version, 2026-12-08: decision D-47 (the approval of the A09 topic package, with his decisions on the points of the record's section 22.1), Rama's decision of 08-Dec-2026.\n")
wr(p, t)
# 4. Open Issues Register
SRC_O = "`A09_AUDIT_2026-12-06.md` (DRAFT, Revision 1;"
SRC_N = "`A09_AUDIT_2026-12-06.md` (APPROVED, approved by Rama on 2026-12-08 with the A09 topic package " + D47 + "; Revision 1;"
p = RG + 'OPEN_ISSUES_REGISTER_2026-11-05.md'; t = rd(p)
t = once(t, SRC_O, SRC_N)
t = once(t, "Section and record references below without a file name are to that AUDIT. 66 entries so far:", "Section and record references below without a file name are to that AUDIT. 66 entries:")
i = t.index('\n## A09'); head, a9 = t[:i], t[i:]
NA_O = "| Next action | None in the intent discussion; the reading is taken up again in the RECONCILED TOPIC RECORD (step 10). |"
NA_N = "| Next action | None in the intent discussion; at the RECONCILED TOPIC RECORD (section 22.1, point P2) Rama kept the reading OPEN on 08-Dec-2026 " + D47 + "; it is carried forward OPEN (Document 05, sections 11.2 and 11.3; D-24). |"
assert head.count(NA_O) == 0 or True
# the twelve cells are those of A09-01 to A09-12 (finding, treatment as the Audit Findings Register's treatment cell records it)
TR = {1: ('PD-06', 'T3, OPEN (A09 batch 2, group PD-A; Open Issues Register A09-37)'),
      2: ('PD-11', 'T3 for part (i) and T3 for part (ii), OPEN (A09 batch 2, group PD-D; Open Issues Register A09-40)'),
      3: ('PD-14', 'T3, OPEN (A09 batch 2, group PD-E; Open Issues Register A09-41)'),
      4: ('RE-03', 'T3, OPEN (A09 batch 4, group RE-C; Open Issues Register A09-48)'),
      5: ('RE-04', 'T3, OPEN (A09 batch 4, group RE-C; Open Issues Register A09-48)'),
      6: ('RE-15', 'T3, OPEN (A09 batch 4, group RE-C; Open Issues Register A09-48)'),
      7: ('RE-28', 'T3, OPEN (A09 batch 4, group RE-C; Open Issues Register A09-48)'),
      8: ('FL-01', 'T3, OPEN (A09 batch 5, group FL-C; Open Issues Register A09-53)'),
      9: ('LR-06', 'T3, OPEN (A09 batch 6, group LR-B; Open Issues Register A09-58)'),
      10: ('FL-03', 'T3, OPEN (A09 batch 5, group FL-C; Open Issues Register A09-53)'),
      11: ('LR-17', 'T3, OPEN (A09 batch 6, group LR-C; Open Issues Register A09-59)'),
      12: ('GA-01', 'T3, OPEN (A09 batch 7, group GA-A; Open Issues Register A09-62)')}
blocks = re.split(r'(?=\n### A09-\d\d)', a9)
n = 0
for k, bl in enumerate(blocks):
    m = re.match(r'\n### (A09-\d\d)', bl)
    if m and NA_O in bl:
        num = int(m.group(1)[4:]); assert num <= 12, m.group(1)
        bl = bl.replace(NA_O, NA_N)
        fid, tr = TR[num]
        ST_O = "treatment not yet raised (batches 2 to 8)."
        assert bl.count(ST_O) == 1 and fid in bl.split('\n')[1], (m.group(1), fid)
        blocks[k] = bl.replace(ST_O, fid + "'s treatment " + tr + "."); n += 1
assert n == 12, n
assert 'treatment not yet raised (batches 2 to 8)' not in ''.join(blocks)
t = head + ''.join(blocks)
t = once(t, "for ChatGPT's review; A09-01 to A09-64 and every other entry unchanged.",
         "for ChatGPT's review; A09-01 to A09-64 and every other entry unchanged. Sixty-third version, 2026-12-08: A09's topic package approved by Rama (D-47): the A09 source line records the AUDIT as APPROVED and its count as final (\"66 entries\"); the \"Next action\" cells of A09-01 to A09-12 record that Rama kept the twelve readings OPEN at the RECONCILED TOPIC RECORD (section 22.1, point P2) and that each is carried forward OPEN; the treatment clause of their Status cells, \"treatment not yet raised (batches 2 to 8)\", out of date since batches 2 to 8, now names the finding's treatment, T3, OPEN, with its batch, group and treatment entry, as the Audit Findings Register records it (the record's section 22.1, point P5, item 1; ChatGPT's review of 08-Dec-2026); the KNOWN DEFECT reading stays OPEN QUESTION and no KNOWN DEFECT is given; A09's 66 entries stay as recorded and OPEN (Document 05, sections 11.2 and 11.3; D-24); no new decision or underlying issue-state change is made; no answer, reading, issue status, treatment decision or count changed.")
wr(p, t)
# 5. Audit Findings Register
p = RG + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'; t = rd(p)
t = once(t, SRC_O, SRC_N)
t = once(t, "**Entries:** 99, proposed: 80 ISSUE-category items", "**Entries:** 99, approved by Rama on 2026-12-08 with the A09 topic package (D-47): 80 ISSUE-category items")
t = once(t, "the six batch-1 UNKNOWN / NOT ESTABLISHED rows and every other entry unchanged.",
         "the six batch-1 UNKNOWN / NOT ESTABLISHED rows and every other entry unchanged. Fifty-eighth version, 2026-12-08: A09's topic package approved by Rama (D-47): the A09 source line records the AUDIT as APPROVED and the entries line the 99 A09 entries as approved; wording only; no new decision or underlying issue-state change is made, and no treatment, classification or count changed.")
wr(p, t)
# 6. Topic Completion Register
p = RG + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'; t = rd(p)
t = once(t, "| Status | UNDER REVIEW, since 2026-12-08: the topic package",
         "| Status | APPROVED BY RAMA, on 2026-12-08 " + D47 + ", after ChatGPT's review of every package file (its package review of 08-Dec-2026 did not pass the first version of the RECONCILED TOPIC RECORD, findings M-01 to M-04, and its fresh review did not pass Revision 1, finding M-05; it passed Revision 1 as corrected, with the UNDER REVIEW update committed at `6db86f3`, the same day), with Rama's decisions on the record's section 22.1 (P1 option A, P2 option (a), P4 option (a)), given on 08-Dec-2026; A09 closes once ChatGPT has verified the approval commit. UNDER REVIEW earlier on 2026-12-08: the topic package")
t = once(t, "| STUDY | `A09_STUDY_2026-12-01.md`, Revision 1, DRAFT, in the topic folder",
         "| STUDY | `A09_STUDY_2026-12-01.md`, Revision 1, APPROVED by Rama on 2026-12-08 with the topic package (D-47); where it and the RECONCILED TOPIC RECORD differ, the record governs; in the topic folder")
t = once(t, "(listed in the STUDY, section 17.2), all DRAFT.", "(listed in the STUDY, section 17.2), all APPROVED with the package (D-47).")
t = once(t, "| AUDIT | `A09_AUDIT_2026-12-06.md`, Revision 1, DRAFT, with its evidence file `evidence/A09_AUDIT_INTENT_SOURCES_2026-12-06.md`, DRAFT.",
         "| AUDIT | `A09_AUDIT_2026-12-06.md`, Revision 1, APPROVED by Rama on 2026-12-08 with the topic package (D-47), with its evidence file `evidence/A09_AUDIT_INTENT_SOURCES_2026-12-06.md`, APPROVED with it.")
t = once(t, "| RECONCILED TOPIC RECORD | `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md`, DRAFT, prepared on 08-Dec-2026 (steps 9 and 10) and submitted with the topic package for ChatGPT's review (step 12). As for A04 to A08, it is kept outside the repository until Rama's decision on the package and committed with his approval. |",
         "| RECONCILED TOPIC RECORD | `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md`, APPROVED by Rama on 2026-12-08 (D-47), the authoritative A09 document; prepared on 08-Dec-2026 (steps 9 and 10), submitted with the topic package for ChatGPT's review (step 12), Revision 1 of 08-Dec-2026 after its package review (findings M-01 to M-04) and its fresh review (finding M-05), passed the same day; Revision 2 recording Rama's decisions on its section 22.1 and the approval; committed with the approval. |")
i = t.index('## A09 — Entry price'); e = t.index('## Topics not yet opened', i); a9 = t[i:e]
a9 = once(a9, "| Approval | None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3). |",
          "| Approval | Approved by Rama on 2026-12-08 " + D47 + ": the complete A09 topic package, after ChatGPT's review of every file (Document 07, section 6.3). |")
a9 = once(a9, "with the STUDY and its evidence, and the AUDIT with its intent-sources evidence file. |",
          "with the STUDY and its evidence, and the AUDIT with its intent-sources evidence file. The approved topic document is `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md` in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3). |")
t = t[:i] + a9 + t[e:]
t = once(t, "instead of listing those two readings beside the 24 (ChatGPT's fresh review of 08-Dec-2026, M-05). No other field, entry or topic changed.",
         "instead of listing those two readings beside the 24 (ChatGPT's fresh review of 08-Dec-2026, M-05). No other field, entry or topic changed. Hundred-and-twelfth version, 2026-12-08: A09 APPROVED BY RAMA (Decision Register, D-47): the topic package approved with his decisions on the RECONCILED TOPIC RECORD's section 22.1 (P1 option A, P2 option (a), P4 option (a)); the Status, STUDY, AUDIT, RECONCILED TOPIC RECORD, Approval and Publication reference fields record the approval, the STUDY and AUDIT fields also the APPROVED evidence files; A09 closes once ChatGPT has verified the approval commit. No other entry or topic changed.")
wr(p, t)
print('C3 built'); print(json.dumps({f: v for f, v in json.load(open(C3 + '/hashes.json'))['files'].items()}, indent=0))
