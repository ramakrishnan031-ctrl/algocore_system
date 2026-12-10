# Builds the A10 approval changes (D-51) in the working tree of /home/claude/algocore_system, UNSTAGED.
# Base: every repository file is read from HEAD (90c9bc9), so the script can be re-run; the record from
# STEP9/rev1 (Revision 1, sha 63ee15ac...). Nothing is staged or committed here.
# Usage: READBACK='<Rama's words>' READBACK_WHEN='10-Dec-2026, 23:59 IST' python3 build_approval.py
import hashlib, os, subprocess, sys

REPO = '/home/claude/algocore_system'
TOPIC = 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/'
REG = 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
AUDIT = TOPIC + 'A10_AUDIT_2026-12-09.md'
STUDY = TOPIC + 'A10_STUDY_2026-12-09.md'
IS = TOPIC + 'evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md'
EV = [TOPIC + 'evidence/' + n for n in (
    'A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md',
    'A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md',
    'A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md',
    'A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md',
    'A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md',
    'A10_SOURCE_FILE_INVENTORY_2026-12-09.md')]
AFR = REG + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
OIR = REG + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
TCR = REG + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'
DR = REG + 'DECISION_REGISTER_2026-11-04.md'
REC_SRC = '/home/claude/a10_fieldwork/STEP9/rev1/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
REC = TOPIC + 'A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
REC_REV1_SHA = '63ee15ac9367a07805be46f33ac0022d756880647c028a42a6c01536a3c255a2'

READBACK = os.environ.get('READBACK', '<<READBACK>>')
READBACK_WHEN = os.environ.get('READBACK_WHEN', '<<READBACK_WHEN>>')


def head(path):
    return subprocess.run(['git', '-C', REPO, 'show', 'HEAD:' + path], check=True,
                          capture_output=True).stdout.decode('utf-8')


def write(path, s):
    with open(os.path.join(REPO, path), 'w', encoding='utf-8', newline='') as f:
        f.write(s)


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


class Doc:
    def __init__(self, text, name):
        self.s, self.name, self.n0 = text, name, text.count('\n')

    def rep(self, old, new, count=1):
        n = self.s.count(old)
        assert n == count, (self.name, n, old[:120])
        self.s = self.s.replace(old, new)

    def line(self, k):
        return self.s.split('\n')[k - 1]

    def setline(self, k, new):
        L = self.s.split('\n')
        L[k - 1] = new
        self.s = '\n'.join(L)

    def append_line(self, k, tail):
        self.setline(k, self.line(k) + tail)

    def same_lines(self):
        assert self.s.count('\n') == self.n0, (self.name, 'line count changed', self.n0, self.s.count('\n'))


D51 = '(Decision Register, D-51)'
APPR = 'approved by Rama on 2026-12-10 with the A10 topic package ' + D51

# ---------------------------------------------------------------- the AUDIT (Revision 5, APPROVED)
A = Doc(head(AUDIT), 'AUDIT')
assert A.line(3) == "**Status:** DRAFT — the AUDIT of topic A10 (Document 04, section 4, step 6), for ChatGPT's review; not approved by Rama"
A.setline(3, "**Status:** APPROVED — the AUDIT of topic A10 (Document 04, section 4, step 6), Revision 5, " + APPR +
          "; where it and the RECONCILED TOPIC RECORD differ, the record governs")
assert A.line(5).startswith('**Revision history:** First version, 2026-12-09')
A.append_line(5, " Revision 5, 2026-12-11, at the approval of the A10 topic package " + D51 + ", by Rama's decision of 10-Dec-2026 on point P1 of"
              " the RECONCILED TOPIC RECORD (its section 22.1, option (b)): the wording of AE-16 and AE-36 aligned with Claude's"
              " independent check (CD-11: no severity word; CD-6: AE-36 a counted ISSUE): \"latent\" removed from AE-16's title and"
              " result field (section 5.3) and from the two disposition cells that repeat its result (sections 4.1 and 5.2.3), and"
              " from AE-36's title and result field; AE-36's \"proposed\" wording replaced by its count as an ISSUE (its title, its"
              " result field's heading and section 5.6); both titles aligned where section 11.1 repeats them; the check's draft"
              " wording (section 5.3, AE-16), section 15.4's row 6 and CD-11 kept as history; every line kept in place; no result,"
              " classification, KNOWN DEFECT disposition, treatment or count changed (\"latent\" stays 21). Approved by Rama on"
              " 2026-12-10 with the A10 topic package " + D51 + ": status marked APPROVED; content otherwise unchanged.")
AE16_OLD_T = '(latent; with MATCH parts; KNOWN DEFECT contested, not given)'
AE16_NEW_T = '(with MATCH parts; KNOWN DEFECT contested, not given)'
AE36_OLD_T = '(latent; proposed ISSUE) (added at check: AE-M01)'
AE36_NEW_T = "(counted as ISSUE: Claude's independent check, CD-6) (added at check: AE-M01)"
# lines 356 and 633: the two disposition cells
A.rep('| AE-16 (ISSUE (latent), with MATCH parts; the IST `now` a MATCH part) |',
      '| AE-16 (ISSUE, with MATCH parts; the IST `now` a MATCH part) |', count=2)
# lines 882 and 2244: AE-16's title, and its repetition in section 11.1
A.rep(AE16_OLD_T, AE16_NEW_T, count=2)
# line 890: AE-16's result field
A.rep('- **Result and classification:** ISSUE (latent), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE part: the cut-off that FIX-073',
      '- **Result and classification:** ISSUE, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE part: the cut-off that FIX-073')
# lines 898 and 2245: AE-36's title, and its repetition in section 11.1
A.rep(AE36_OLD_T, AE36_NEW_T, count=2)
# line 904: AE-36's result field
A.rep('- **Result and classification (proposed at check):** ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. Basis: a conflict',
      "- **Result and classification (added at check; counted as ISSUE at Claude's independent check, CD-6):** ISSUE. FACT; HISTORICAL; INTERPRETATION. Basis: a conflict")
# line 961: part AE's totals
A.rep('and AE-36, added at check: AE-M01, proposed ISSUE (latent) (POINT FOR CLAUDE,',
      "and AE-36, added at check: AE-M01, counted as ISSUE at Claude's independent check, CD-6 (POINT FOR CLAUDE,")
A.same_lines()
L = A.s.split('\n')
for k in (356, 633, 882, 890, 898, 904, 961, 2244, 2245):
    seg = L[k - 1]
    assert 'proposed' not in seg, k
    if k in (356, 633):
        assert '(ISSUE, with MATCH parts; the IST' in seg
for k in (882, 898, 904, 2244, 2245):
    assert 'latent' not in L[k - 1], k
assert L[889].count('latent') == 0 and L[960].count('latent') == 0
assert 'latent' in L[892] and 'latent' in L[2382] and 'latent' in L[2419]  # history lines 893, 2383, 2420 kept
AUDIT_S = A.s

# ---------------------------------------------------------------- the intent-sources file (APPROVED; IC-011)
I = Doc(head(IS), 'IS')
assert I.line(3) == "**Status:** DRAFT — evidence for the A10 AUDIT (Document 04, section 4, step 6), for ChatGPT's review with the AUDIT; not approved by Rama"
I.setline(3, "**Status:** APPROVED — evidence for the A10 AUDIT (Document 04, section 4, step 6), " + APPR)
I.append_line(5, " Approved by Rama on 2026-12-10 with the A10 topic package " + D51 + ": IC-011's last cell aligned with the"
              " AUDIT's Revision 5 (CD-6 and CD-11: AE-36 a counted ISSUE with no severity word), wording only, by Rama's decision"
              " on point P1 of the RECONCILED TOPIC RECORD (its section 22.1, option (b)); status marked APPROVED; no source,"
              " conflict, record of Rama's decisions or count changed.")
IC011_OLD = '| AE-36 (added at check: AE-M01): ISSUE (latent) proposed (POINT FOR CLAUDE, resolved at Claude\'s independent check of the AUDIT, its section 15.2) |'
IC011_NEW_CELL = ("AE-36 (added at check: AE-M01): ISSUE, counted, with no severity word (the AUDIT, section 15.2: CD-6, CD-11)"
                  " (POINT FOR CLAUDE, resolved at Claude's independent check of the AUDIT, its section 15.2)")
I.rep(IC011_OLD, '| ' + IC011_NEW_CELL + ' |')
I.same_lines()
IS_S = I.s

# ---------------------------------------------------------------- the STUDY and its six evidence files (APPROVED)
S = Doc(head(STUDY), 'STUDY')
assert S.line(3).startswith('**Status:** DRAFT — the STUDY of topic A10 (Document 04, section 4, step 4), assembled')
S.setline(3, "**Status:** APPROVED — the STUDY of topic A10 (Document 04, section 4, step 4), Revision 3, " + APPR +
          "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6)")
S.append_line(5, " Approved by Rama on 2026-12-10 with the A10 topic package " + D51 + ": status marked APPROVED; content"
              " unchanged; the SHA-256 values in section 13 are those of the six evidence files as committed at `2a43913`,"
              " before their status lines were marked APPROVED (the RECONCILED TOPIC RECORD, section 24, gives both).")
S.same_lines()
STUDY_S = S.s
EV_S = {}
for p in EV:
    e = Doc(head(p), p)
    assert e.line(3).startswith('**Status:** DRAFT — evidence for the A10 STUDY'), p
    assert e.line(5).startswith('**Revision history:**'), p
    e.setline(3, "**Status:** APPROVED — evidence for the A10 STUDY, " + APPR)
    e.append_line(5, " Approved by Rama on 2026-12-10 with the A10 topic package " + D51 + ": status marked APPROVED; content unchanged.")
    e.same_lines()
    EV_S[p] = e.s

# ---------------------------------------------------------------- Audit Findings Register (68th version)
F = Doc(head(AFR), 'AFR')
F.append_line(5, " Sixty-eighth version, 2026-12-11: A10's topic package approved by Rama on 10-Dec-2026 (D-51): the A10 source line records the"
              " AUDIT as APPROVED, with its Revision 5, and the entries line the 45 A10 entries as approved; by his decision on"
              " point P1 of the RECONCILED TOPIC RECORD (option (b)), the Finding and Classification cells of AE-16 and AE-36 quote"
              " the AUDIT's Revision 5, whose wording follows Claude's independent check (CD-11: no severity word; CD-6: AE-36 a"
              " counted ISSUE), and the section's note on that wording records the alignment (it said the difference was kept for"
              " the RECONCILED TOPIC RECORD); wording only; no new decision or underlying issue-state change is made, and no"
              " treatment, classification or count changed; no entry of A01 to A09 changed.")
F.rep("**Source:** `A10_AUDIT_2026-12-09.md` (DRAFT, Revision 4; passed by ChatGPT's step-7 review of 09-Dec-2026, Document 04, section 4, step 7, after its reviews of the first version, Revision 2 and Revision 3 had not passed them; committed at `c1785df`; not approved by Rama), with its evidence file `evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`, and the STUDY (`A10_STUDY_2026-12-09.md`, Revision 3; committed at `2a43913`), all in `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/`. \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `c1785df`.",
      "**Source:** `A10_AUDIT_2026-12-09.md` (APPROVED, approved by Rama on 2026-12-10 with the A10 topic package (Decision Register, D-51); its Revision 4 passed by ChatGPT's step-7 review of 09-Dec-2026, Document 04, section 4, step 7, after its reviews of the first version, Revision 2 and Revision 3 had not passed them, and committed at `c1785df`; Revision 5, which aligns the wording of AE-16 and AE-36 with Claude's independent check, made at the approval), with its evidence file `evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`, and the STUDY (`A10_STUDY_2026-12-09.md`, Revision 3; committed at `2a43913`), all in `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/`. \"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `c1785df`; Revision 5 keeps every line in place.")
F.rep("**Entries:** 45, proposed: 40 ISSUE-category items",
      "**Entries:** 45, approved by Rama on 2026-12-10 with the A10 topic package (D-51): 40 ISSUE-category items")
F.rep("AE-16's and AE-36's cells quote their records as committed: their result fields, and AE-16's title, say \"latent\", while the AUDIT's sections 11.1 and 14 and CD-11 give them no severity word; the difference is kept for the RECONCILED TOPIC RECORD (ChatGPT's step-8 review of 10-Dec-2026).",
      "AE-16's and AE-36's cells quote the AUDIT's Revision 5: as committed at `c1785df`, both records' titles and result fields said \"latent\" (AE-36's also \"proposed\"), while the AUDIT's sections 11.1 and 14 and CD-11 gave them no severity word, a difference kept for the RECONCILED TOPIC RECORD (ChatGPT's step-8 review of 10-Dec-2026); by Rama's decision on its point P1 (option (b); D-51) their wording was aligned with CD-11 and CD-6 at the approval, wording only, and no classification or count changed.")
L = F.s.split('\n')
r16 = [i for i, l in enumerate(L) if l.startswith('| AE-16 | ')]
r36 = [i for i, l in enumerate(L) if l.startswith('| AE-36 | ')]
assert len(r16) == 1 and len(r36) == 1
l16, l36 = L[r16[0]], L[r36[0]]
assert l16.count(AE16_OLD_T) == 1 and l16.count('| ISSUE (latent), with MATCH parts. FACT;') == 1
l16 = l16.replace(AE16_OLD_T, AE16_NEW_T).replace('| ISSUE (latent), with MATCH parts. FACT;', '| ISSUE, with MATCH parts. FACT;')
assert l36.count(AE36_OLD_T) == 1 and l36.count('| ISSUE (latent). FACT;') == 1
l36 = l36.replace(AE36_OLD_T, AE36_NEW_T).replace('| ISSUE (latent). FACT;', '| ISSUE. FACT;')
L[r16[0]], L[r36[0]] = l16, l36
F.s = '\n'.join(L)
F.same_lines()
AFR_S = F.s

# ---------------------------------------------------------------- Open Issues Register (72nd version)
O = Doc(head(OIR), 'OIR')
O.append_line(5, " Seventy-second version, 2026-12-11: A10's topic package approved by Rama on 10-Dec-2026 (D-51): the A10 source line records the"
              " AUDIT as APPROVED, with its Revision 5; the discussion note records that AL-M02 was shown to Rama with the topic"
              " package and that he took note of it for awareness only (the RECONCILED TOPIC RECORD, section 22.1, point P4, option"
              " (a)); A10-01's \"Next action\" records that Rama kept the KNOWN DEFECT reading OPEN at the RECONCILED TOPIC RECORD"
              " (point P2, option (a)) and that it is carried forward OPEN; the \"Question or discrepancy\" cells of A10-03, A10-04,"
              " A10-06 and A10-07 state that the question was put to Rama in the answer sheet's wording, beside the AUDIT's (point P3,"
              " option (b)); wording only; A10's 41 entries stay as recorded and OPEN (Document 05, sections 11.2 and 11.3; D-24); no"
              " new decision or underlying issue-state change is made; no answer, reading, issue status, treatment decision or count"
              " changed.")
O.rep("**Source:** `A10_AUDIT_2026-12-09.md` (DRAFT, Revision 4; passed by ChatGPT's step-7 review of 09-Dec-2026, Document 04, section 4, step 7, after its reviews of the first version, Revision 2 and Revision 3 had not passed them; committed at `c1785df`; not approved by Rama), with its evidence file `evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`, and the STUDY (`A10_STUDY_2026-12-09.md`, Revision 3; committed at `2a43913`), all in `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/`. Section and record references below without a file name are to that AUDIT. 41 entries:",
      "**Source:** `A10_AUDIT_2026-12-09.md` (APPROVED, approved by Rama on 2026-12-10 with the A10 topic package (Decision Register, D-51); its Revision 4 passed by ChatGPT's step-7 review of 09-Dec-2026, Document 04, section 4, step 7, after its reviews of the first version, Revision 2 and Revision 3 had not passed them, and committed at `c1785df`; Revision 5, which aligns the wording of AE-16 and AE-36 with Claude's independent check, made at the approval), with its evidence file `evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`, and the STUDY (`A10_STUDY_2026-12-09.md`, Revision 3; committed at `2a43913`), all in `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/`. Section and record references below without a file name are to that AUDIT. 41 entries:")
O.rep("With batch 8, all 40 ISSUE findings and the AUDIT's twelve intent questions have been raised.",
      "With batch 8, all 40 ISSUE findings and the AUDIT's twelve intent questions have been raised. AL-M02 (the AUDIT, section 15.2, CD-13:"
      " after `commit_to_used` pops the reservation, a 'PENDING' trade is counted by neither the state-store floors nor the"
      " reservation term; unclassified and not counted on A10's side; a handoff to A03, P-07 and P-17, and to A09, RE-11, RE-28"
      " and A09-07), which Claude's step-8 manifest scheduled for Rama's awareness in batch 8 but no batch sheet carried, was shown"
      " to Rama with the A10 topic package (the RECONCILED TOPIC RECORD, sections 15.2 and 22.1, point P4); on 10-Dec-2026 he took"
      " note of it for awareness only (Decision Register, D-51): no question was asked, A09-07 was not reopened, no A10 entry, issue"
      " or classification was created, and no A03 or A09 record changed.")
O.rep("they change only by Rama's later decision, recorded in the Decision Register (D-13). The KNOWN DEFECT reading is taken up again in the RECONCILED TOPIC RECORD (step 10). |",
      "they change only by Rama's later decision, recorded in the Decision Register (D-13). At the RECONCILED TOPIC RECORD (section 22.1, point P2) Rama kept the KNOWN DEFECT reading OPEN on 10-Dec-2026 (Decision Register, D-51): neither reading selected, no KNOWN DEFECT given; it is carried forward OPEN (Document 05, sections 11.2 and 11.3; D-24). |")
TQ = "; (c) the treatment: what treatment does the finding receive? T1, agree with the finding and carry it forward as a Phase 2 input; T2, agree with the finding but do not carry it forward; T3, leave the treatment OPEN. |"
O.rep("| Question or discrepancy | Batch 1, item 3 (AE-11): (a) intent (the AUDIT's question Q4, section 11.1): \"Was a trade record meant to exist for an R:R refusal too, as for every other refusal?\"" + TQ,
      "| Question or discrepancy | Batch 1, item 3 (AE-11): (a) intent: the AUDIT's question Q4 (section 11.1), put to Rama in the answer sheet's wording, \"Was a trade record meant to exist for an R:R refusal too, as for every other refusal?\" (the AUDIT's wording: \"The reward-to-risk check before an order is the only pre-order check that leaves no trade record when it refuses an order; every other refusal leaves a REJECTED, FAILED or CANCELLED trade record. Was a trade record meant to exist for a reward-to-risk refusal too?\")" + TQ)
O.rep("| Question or discrepancy | Batch 1, item 4 (AE-06): the AUDIT's question Q3 (section 11.1), presented as two answer fields, its question and source wording unchanged: (a) order behaviour: \"When the system could not obtain a current price, was the order meant to proceed without the slippage check, or should the order have been stopped until the check could be completed?\"; (b) operator visibility: \"When the slippage check could not be completed, was the operator meant to be notified that the check had been skipped?\"" + TQ,
      "| Question or discrepancy | Batch 1, item 4 (AE-06): the AUDIT's question Q3 (section 11.1), put to Rama in the answer sheet's wording, as two answer fields: (a) order behaviour: \"When the system could not obtain a current price, was the order meant to proceed without the slippage check, or should the order have been stopped until the check could be completed?\"; (b) operator visibility: \"When the slippage check could not be completed, was the operator meant to be notified that the check had been skipped?\" (the AUDIT's wording: \"The slippage check (how far the price has moved from the alert price) is skipped when the system cannot get a current price, and nothing is logged when that happens. Was the order meant to go ahead without the check in that case, and should a skipped check have been visible to you?\")" + TQ)
O.rep("| Question or discrepancy | Batch 1, item 6 (AE-05): (a) intent (the AUDIT's question Q2, section 11.1): \"The early build note said the order step should refuse an order with a zero quantity, a zero or negative price, or an unknown intent before writing anything. Was that early check still wanted?\"" + TQ,
      "| Question or discrepancy | Batch 1, item 6 (AE-05): (a) intent: the AUDIT's question Q2 (section 11.1), put to Rama in the answer sheet's wording, \"The early build note said the order step should refuse an order with a zero quantity, a zero or negative price, or an unknown intent before writing anything. Was that early check still wanted?\" (the AUDIT's wording: \"An early build note for the order placer said it should refuse an order with a zero quantity, a zero or negative price, or an unknown intent before writing anything. The final system writes the trade record first and leaves the checking to the broker connection. Was the early check still wanted?\")" + TQ)
O.rep("| Question or discrepancy | Batch 2, item 1 (AE-03): the AUDIT's question Q1 (section 11.1), presented as two answer fields, its question and source wording unchanged: (a) trade record: \"Was the trade record meant to show the price actually sent?\"; (b) stop, target and size: \"Were the stop, target or size meant to follow the new price, or stay as calculated at the signal?\"; the sheet quoted the AUDIT's context and added that it describes the position when the order is sent, the target worked out again after the fill (AL-20) being a separate later step" + TQ,
      "| Question or discrepancy | Batch 2, item 1 (AE-03): the AUDIT's question Q1 (section 11.1), put to Rama in the answer sheet's wording, which splits its last sentence into two answer fields, its words otherwise kept: (a) trade record: \"Was the trade record meant to show the price actually sent?\"; (b) stop, target and size: \"Were the stop, target or size meant to follow the new price, or stay as calculated at the signal?\"; the sheet quoted the AUDIT's context and added that it describes the position when the order is sent, the target worked out again after the fill (AL-20) being a separate later step (the AUDIT's wording: \"When the price moved more than 0.5 % between the signal and the order and the system topped up the reserved money, it sent the order at the new market price but kept the old entry price on the trade record, with the old stop, target and size. Was the trade record meant to show the price actually sent, and were the stop, target or size meant to follow the new price, or stay as calculated at the signal?\")" + TQ)
O.same_lines()
OIR_S = O.s

# ---------------------------------------------------------------- Topic Completion Register (126th version)
T = Doc(head(TCR), 'TCR')
T.append_line(5, " Hundred-and-twenty-sixth version, 2026-12-11: ChatGPT's check of the pushed commit `90c9bc9` (the"
              " hundred-and-twenty-fifth version: A10 UNDER REVIEW), PUSH VERIFIED on 10-Dec-2026, now recorded; A10 APPROVED BY"
              " RAMA on 10-Dec-2026 (Decision Register, D-51): the topic package approved with his decisions on the RECONCILED TOPIC RECORD's"
              " section 22.1 (P1 option (b), P2 option (a), P3 option (b), P4 option (a), P5 option (A)); the Status, STUDY, AUDIT,"
              " RECONCILED TOPIC RECORD, Approval and Publication reference fields record the approval, the STUDY and AUDIT fields"
              " also the APPROVED evidence files and the AUDIT field the AUDIT's Revision 5 (P1); \"Issues raised with Rama\" records"
              " that AL-M02 was shown with the package (P4); A10 closes once ChatGPT has verified the approval commit. No other"
              " entry or topic changed.")
T.rep("| Status | UNDER REVIEW, since 2026-12-10: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the STUDY, the AUDIT and the seven committed evidence files) submitted for ChatGPT's review of every package file (Document 04, section 4, step 12), after the eighth and last issue-discussion batch (`60550d9`)",
      "| Status | APPROVED BY RAMA, on 2026-12-10 (Decision Register, D-51), after ChatGPT's review of every package file (its package review of 10-Dec-2026 passed the core package and the UNDER REVIEW update, committed at `90c9bc9` on Rama's approval and PUSH VERIFIED by ChatGPT the same day, and did not pass point P1 of Rama's points sheet, whose patch scope did not name the intent-sources file's IC-011; its focused review passed P1's Revision 1 and the RECONCILED TOPIC RECORD's Revision 1, which name the complete scope, the same day), with Rama's decisions on the record's section 22.1 (P1 option (b), P2 option (a), P3 option (b), P4 option (a), P5 option (A)), given on 10-Dec-2026; A10 closes once ChatGPT has verified the approval commit. UNDER REVIEW earlier on 2026-12-10: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the STUDY, the AUDIT and the seven committed evidence files) submitted for ChatGPT's review of every package file (Document 04, section 4, step 12), after the eighth and last issue-discussion batch (`60550d9`)")
T.rep("| STUDY | `A10_STUDY_2026-12-09.md`, Revision 3, DRAFT, in the topic folder `A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS` (D-28), with six evidence files in its `evidence/` subfolder (listed in the STUDY, section 13), all DRAFT.",
      "| STUDY | `A10_STUDY_2026-12-09.md`, Revision 3, APPROVED by Rama on 2026-12-10 with the topic package (D-51); where it and the RECONCILED TOPIC RECORD differ, the record governs; in the topic folder `A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS` (D-28), with six evidence files in its `evidence/` subfolder (listed in the STUDY, section 13), all APPROVED with the package (D-51).")
T.rep("| AUDIT | `A10_AUDIT_2026-12-09.md`, Revision 4, DRAFT, with its evidence file `evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`, DRAFT.",
      "| AUDIT | `A10_AUDIT_2026-12-09.md`, Revision 5, APPROVED by Rama on 2026-12-10 with the topic package (D-51), with its evidence file `evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`, APPROVED with it; Revision 5, made at the approval by Rama's decision on point P1 of the RECONCILED TOPIC RECORD (option (b)), aligns the wording of AE-16 and AE-36, and the intent-sources file IC-011's, with Claude's independent check (CD-11: no severity word; CD-6: AE-36 a counted ISSUE), wording only, every line in place and no count changed.")
T.rep("| RECONCILED TOPIC RECORD | `A10_RECONCILED_TOPIC_RECORD_2026-12-10.md`, DRAFT, prepared on 10-Dec-2026 (steps 9 and 10) and submitted with the topic package for ChatGPT's review (step 12). As for A04 to A09, it is kept outside the repository until Rama's decision on the package and committed with his approval. |",
      "| RECONCILED TOPIC RECORD | `A10_RECONCILED_TOPIC_RECORD_2026-12-10.md`, APPROVED by Rama on 2026-12-10 (D-51), the authoritative A10 document; prepared on 10-Dec-2026 (steps 9 and 10), submitted with the topic package for ChatGPT's review (step 12), Revision 1 of 10-Dec-2026 after its package review (point P1's patch scope: IC-011), passed the same day; Revision 2 recording Rama's decisions on its section 22.1 and the approval; committed with the approval. |")
T.rep("All 40 ISSUE findings and the AUDIT's twelve intent questions have now been raised. |",
      "All 40 ISSUE findings and the AUDIT's twelve intent questions have now been raised. With the topic package, 10-Dec-2026:"
      " AL-M02 (the AUDIT's section 15.2, CD-13; a handoff to A03 and A09, unclassified and not counted on A10's side), scheduled"
      " for Rama's awareness in batch 8 but carried by no batch sheet, was shown to Rama (the RECONCILED TOPIC RECORD, section"
      " 22.1, point P4), and he took note of it for awareness only (D-51); no question was asked, A09-07 was not reopened and no"
      " A03 or A09 record changed. |")
T.rep("| Approval | None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3). |\n| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/` with the STUDY and its evidence, and the AUDIT with its intent-sources evidence file. |",
      "| Approval | Approved by Rama on 2026-12-10 (Decision Register, D-51): the complete A10 topic package, after ChatGPT's review of every file (Document 07, section 6.3). |\n| Publication reference | Topic folder: `doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/` with the STUDY and its evidence, and the AUDIT with its intent-sources evidence file. The approved topic document is `A10_RECONCILED_TOPIC_RECORD_2026-12-10.md` in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3). |")
T.same_lines()
TCR_S = T.s

# ---------------------------------------------------------------- Decision Register (33rd version; D-51)
R = Doc(head(DR), 'DR')
R.append_line(5, " Thirty-third version, 2026-12-11: decision D-51 (the approval of the A10 topic package, with his decisions on the"
              " points of the record's section 22.1), Rama's decision of 10-Dec-2026.")
D51_ENTRY = (
    "## D-51 — Approval of the A10 topic package\n\n"
    "| Field | Entry |\n|---|---|\n"
    "| Decision ID | D-51 |\n"
    "| Date | 2026-12-10 |\n"
    "| Subject | The A10 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11), with Rama's decisions on the points of the RECONCILED TOPIC RECORD, section 22.1 |\n"
    "| Exact decision | Rama approves the complete A10 topic package: the RECONCILED TOPIC RECORD (`A10_RECONCILED_TOPIC_RECORD_2026-12-10.md`, Revision 2) as A10's authoritative topic document, with the STUDY (Revision 3), the AUDIT (Revision 5) and the seven evidence files, and the register entries: the Audit Findings Register's 45 A10 entries and the A10 treatment decisions of batches 1 to 8, the Open Issues Register's entries A10-01 to A10-41 and the Topic Completion Register. The STUDY, the AUDIT and the seven evidence files are marked APPROVED with their substantive content unchanged, except the wording alignment that point P1 below makes in the AUDIT (its Revision 5) and in the intent-sources file. The RECONCILED TOPIC RECORD is marked APPROVED, with Rama's decisions on section 22.1 recorded and its closure wording and evidence index updated, as its revision history records. The registers receive the approval and status updates described here. On the points of section 22.1 he decided, on 10-Dec-2026: (P1) option (b): AE-16 and AE-36 follow Claude's independent check of the AUDIT (CD-11: no severity word; CD-6: AE-36 a counted ISSUE); a wording-only patch over the complete scope that the record's Revision 1 lists removes \"latent\" from both records' titles and result fields, from the two AUDIT disposition cells that repeat AE-16's result and from the intent-sources file's IC-011, replaces AE-36's leftover \"proposed\" wording, and aligns the Audit Findings Register's AE-16 and AE-36 rows and its note; the AUDIT's history lines (the check's draft wording, section 15.4's row 6 and CD-11) are kept, and every line stays in place; the \"latent\" total stays 21; (P2) option (a): AE-16's contested KNOWN DEFECT reading stays OPEN, neither reading is selected and no KNOWN DEFECT is given; A10-01 stays OPEN QUESTION, and only its \"Next action\" wording is updated; (P3) option (b): the \"Question or discrepancy\" cells of A10-03, A10-04, A10-06 and A10-07 state that the question was put to Rama in the answer sheet's wording, beside the AUDIT's; (P4) option (a): he has been shown AL-M02 (the AUDIT's section 15.2, CD-13; the record's section 15.2) and takes note of it for awareness only; A09-07 is not reopened, no A10 issue or classification is created, and no A03 or A09 record changes; the Open Issues Register's A10 discussion note and the Topic Completion Register's entry A10 record that AL-M02 was shown with the A10 package; (P5) option (A): the package approved for closure under Document 05, section 11.2. A10 closes, once ChatGPT has verified the approval commit, with its open items still visible and carried forward (the 41 Open Issues Register entries A10-01 to A10-41: the twelve intent questions answered OPEN, AE-16's contested reading kept OPEN with no KNOWN DEFECT given and AS-08 part (i)'s provisional KNOWN DEFECT kept OPEN, the 40 treatments left OPEN by T3, and A10-41, a question only; the design details of the accepted considerations left to Phase 2; the five UNKNOWN / NOT ESTABLISHED items, AE-15, AS-13, AS-14, AL-10 and AX-03, which stay separately classified and visible; the RECONCILED TOPIC RECORD, Part D; Document 05, sections 11.2 and 11.3; D-24); closing resolves none of them, and no V2 requirement is created. Under P1 to P5 no answer, reading, issue status, treatment, result, classification, KNOWN DEFECT disposition or count changes, and no other new decision or underlying issue-state change is made. No new future-system suggestion is introduced; the accepted Phase 2 considerations stay as recorded. |\n"
    "| Rationale | ChatGPT reviewed every file of the package. Its package review of 10-Dec-2026 passed the core package and the Topic Completion Register's UNDER REVIEW update (committed at `90c9bc9` on Rama's approval; PUSH VERIFIED the same day) and did not pass point P1 of Rama's points sheet, whose patch scope did not name the intent-sources file's IC-011; its focused review passed the sheet's Revision 1 and the record's Revision 1, which name the complete scope, the same day. Every A10 issue has been raised with Rama and its treatment or OPEN status recorded, AL-M02 has been shown to him with the package, and he has left each unresolved item open (the RECONCILED TOPIC RECORD, sections 16 to 23). |\n"
    "| Evidence | ChatGPT's package review and its focused review of P1's Revision 1 and the record's Revision 1, both 10-Dec-2026 (not kept as files, D-17); the record reviewed with SHA-256 " + REC_REV1_SHA + " (Revision 1) before the approval marking; the other files against GitHub main at `90c9bc90580f952372dafbd3e15be567118dff47`; Rama's decisions file and Claude's read-back of his decisions, 10-Dec-2026 (not kept as files, D-17). |\n"
    "| Rama approval | Rama's decisions file of 10-Dec-2026, prepared by ChatGPT, \"reflecting Rama's stated decisions\", after ChatGPT's PASS of the package, and given by Rama to Claude in the Claude chat the same day (23:43 IST): \"P1 — Option (b): Follow CD-11.\"; \"P2 — Option (a): Keep AE-16's KNOWN DEFECT reading OPEN.\"; \"P3 — Option (b): Correct the wording attribution.\"; \"P4 — Option (a): Record AL-M02 as noted with the package.\"; \"P5 — Option (A): APPROVE the A10 package.\"; and, on Claude's read-back of those decisions, \"" + READBACK + "\" (" + READBACK_WHEN + "). |\n"
    "| Affected documents | The A10 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the seven evidence files); the Audit Findings Register; the Open Issues Register; the Topic Completion Register. |\n"
    "| Status | APPROVED. A10 closes when ChatGPT has verified the approval commit; the next topic, A11, may then start under D-23. |\n\n")
R.rep("\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.", "\n" + D51_ENTRY + "**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.")
DR_S = R.s

# ---------------------------------------------------------------- the RECONCILED TOPIC RECORD (Revision 2)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_approval_record import build_record  # noqa: E402
hashes = {'AUDIT': sha(AUDIT_S), 'STUDY': sha(STUDY_S), 'IS': sha(IS_S)}
for p in EV:
    hashes[p.split('/')[-1]] = sha(EV_S[p])
lines = {'AUDIT': AUDIT_S.count('\n'), 'STUDY': STUDY_S.count('\n'), 'IS': IS_S.count('\n')}
REC_S = build_record(open(REC_SRC, encoding='utf-8').read(), hashes, AUDIT_S, IS_S, IC011_NEW_CELL)

for p, s in [(AUDIT, AUDIT_S), (IS, IS_S), (STUDY, STUDY_S), (AFR, AFR_S), (OIR, OIR_S), (TCR, TCR_S), (DR, DR_S), (REC, REC_S)] + list(EV_S.items()):
    write(p, s)
print('written; placeholders left:', sum(s.count('<<') for s in (DR_S, REC_S)))
for k, v in hashes.items():
    print(k, v)
