#!/usr/bin/env python3
"""Revision 1 of the A11 opening register-change package, after ChatGPT's NOT PASS (11-Dec-2026). Builds the diff with
Rama's read-back confirmation time (11:23), checks it, re-verifies the FH-38 ranges at the legacy baseline (static
parse; nothing imported or run), checks that every file states the same FH-38 ranges, and writes the review request.
Usage: finalize_rev1.py"""
import ast, hashlib, os, re, subprocess, sys, datetime

CONF = '11:23'
W = '/home/user/a11_prep'
MAIN = '/home/user/algocore_system'
LEG = '/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot'
OUTD = '/home/user/a11_fieldwork/opening'
HERE = os.path.dirname(os.path.abspath(__file__))
REG = 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
TCR = REG + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'
DR = REG + 'DECISION_REGISTER_2026-11-04.md'
BASE = '7b83e3792f8d7f12d3251370dd72c4420d2e4e89'
LEG_BASE = '970aabf3c78d777d9d34549e021f7c8e756c7bdb'
DIFF_NAME = 'A11_OPENING_REGISTER_CHANGES_DIFF_REV1_2026-12-11.txt'
REQ_NAME = 'A11_OPENING_REGISTER_CHANGES_REVIEW_REQUEST_REV1_2026-12-11.txt'
LED1 = os.path.join(OUTD, 'A11_INHERITED_HANDOFF_LEDGER_REV1_2026-12-11.txt')
PLN1 = os.path.join(OUTD, 'A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt')
RB1 = os.path.join(OUTD, 'A11_OPENING_READBACK_FOR_RAMA_REV1_2026-12-11.txt')
OLD_DIFF_SHA = '31400a5e7cdec678e22ab245688a1f5b5ba3868a162bcc98653624e379ad1e26'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')


def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env)
    if check and r.returncode != 0:
        sys.exit('FAIL: %s\n%s\n%s' % (' '.join(cmd), r.stdout, r.stderr))
    return r


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def ist():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).strftime('%H:%M')


# 1. remote main unchanged; legacy clone at the baseline
run(['git', 'fetch', '-q', 'origin', 'main'], cwd=MAIN)
remote = run(['git', 'rev-parse', 'origin/main'], cwd=MAIN).stdout.strip()
assert remote == BASE, 'remote main moved: ' + remote
assert run(['git', 'rev-parse', 'HEAD'], cwd=LEG).stdout.strip() == LEG_BASE
main_checked = ist()

# 2. build the diff
run(['python3', '-I', '-B', os.path.join(HERE, 'build_opening_diff.py'), CONF])
diff = run(['git', 'diff'], cwd=W).stdout
assert 'PENDING' not in diff
diff_path = os.path.join(OUTD, DIFF_NAME)
open(diff_path, 'w', encoding='utf-8').write(diff)
diff_sha = sha(diff_path)
ns = {}
for l in run(['git', 'diff', '--numstat'], cwd=W).stdout.split('\n'):
    if l.strip():
        a, d, p = l.split('\t')
        ns[p] = (int(a), int(d))
assert run(['git', 'diff', '--cached', '--name-only'], cwd=W).stdout.strip() == ''
assert sorted(ns) == sorted([TCR, DR]), ns
f_sha = {p: sha(os.path.join(W, p)) for p in ns}

# 3. validator
val = run(['python3', '-I', '-B', 'doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/'
           'validate_algocore_workspace_2026-11-04.py', '.'], cwd=W, check=False)
vtail = [l for l in val.stdout.split('\n') if l.startswith(('CHECKS RUN', 'RESULT'))]
assert val.returncode == 0 and 'RESULT: PASS (0 failed)' in vtail, val.stdout[-2000:]

# 4. identifier scan of the diff and of the supporting files
scan = run(['python3', '-I', '-B', '/home/user/a11_fieldwork/tools/scan_identifiers.py', diff_path, LED1, PLN1, RB1],
           check=False)
assert scan.returncode == 0 and 'FINDINGS 0' in scan.stdout, scan.stdout

# 5. apply check on a clean worktree at the base
tmp = '/tmp/a11_applycheck'
run(['git', 'worktree', 'remove', '--force', tmp], cwd=MAIN, check=False)
run(['git', 'worktree', 'add', '-q', '--detach', tmp, BASE], cwd=MAIN)
run(['git', 'apply', '--check', diff_path], cwd=tmp)
run(['git', 'apply', diff_path], cwd=tmp)
for p in ns:
    assert sha(os.path.join(tmp, p)) == f_sha[p], 'apply mismatch ' + p
run(['git', 'worktree', 'remove', '--force', tmp], cwd=MAIN)

# 6. structure checks on added lines
added = [l[1:] for l in diff.split('\n') if l.startswith('+') and not l.startswith('+++')]
removed = [l[1:] for l in diff.split('\n') if l.startswith('-') and not l.startswith('---')]
rows = [l for l in added if l.startswith('| ') and not l.startswith('| Field |')]
assert all(re.fullmatch(r'\| [^|]+ \| [^|]+ \|', l) for l in rows)
assert not [l for l in added if l.count('`') % 2]
first = lambda l: l.split(' | ')[0][2:]
n_tcr = sum(1 for l in rows if first(l) in ('Topic ID', 'Topic name', 'Scope', 'Phase', 'STUDY', 'AUDIT',
            'RECONCILED TOPIC RECORD', 'Issues raised with Rama', 'Open issues', 'Reviewer', 'Approval',
            'Publication reference', 'Closure date'))
n_dr = sum(1 for l in rows if first(l) in ('Decision ID', 'Date', 'Subject', 'Exact decision', 'Rationale', 'Evidence',
           'Rama approval', 'Affected documents'))
assert (n_tcr, n_dr, sum(1 for l in rows if l.startswith('| Status |'))) == (13, 8, 2)
assert len(removed) == 3
# new text makes no claim that the commit is already approved
new_text = '\n'.join(added)
hist_tcr = [l for l in added if l.startswith('**Revision history:**') and 'Hundred-and-twenty-eighth' in l][0]
new_parts = [hist_tcr.split('Hundred-and-twenty-eighth version')[1]] + [l for l in added if not l.startswith(
    '**Revision history:**')]
for bad in ('approval of this opening commit', 'approved this opening', "Recorded on Rama's approval",
            'approval of this commit', 'pending'):
    assert not any(bad in x for x in new_parts), bad

# 7. FH-38: re-verify ranges at the baseline (static parse) and check that every file states the same ranges
def stmt_span(path, line, fn_name):
    src = open(os.path.join(LEG, path), encoding='utf-8').read()
    tree = ast.parse(src)
    lines = src.split('\n')
    fn = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == fn_name
          and n.lineno <= line <= n.end_lineno]
    assert len(fn) == 1, (path, fn_name)
    best = None
    for n in ast.walk(fn[0]):
        if isinstance(n, ast.stmt) and n.lineno == line:
            best = n
            break
    return fn[0], best, lines


V = []
fn, st, ln = stmt_span('orders/order_placer.py', 1582, 'place')
assert (st.lineno, st.end_lineno) == (1582, 1731) and ln[1562].strip().startswith('# ── Register for fill tracking')
assert ln[1561].strip() == '' and ln[1730].strip().startswith('raise')
V.append(('orders/order_placer.py', 'place()', fn.lineno, fn.end_lineno, '1563-1731',
          'comment block L1563-L1573 opens the registration step; statements L1574-L1580; try L1582-L1731, ending '
          '"raise  # propagate to signal_processor" (L1731); L1733 is the next statement (log)',
          'P2-S060 (:1574-1621), P2-S063 (SL block :1623-1650, TGT block :1652-1675; comment :1564-1566), '
          'P2-S064 (:1693-1731)'))
fn, st1, ln = stmt_span('orders/order_placer.py', 4680, '_persist_entry_orders')
_, st2, _ = stmt_span('orders/order_placer.py', 4692, '_persist_entry_orders')
assert (st1.lineno, st1.end_lineno, st2.lineno, st2.end_lineno) == (4680, 4689, 4692, 4701)
assert ln[4676].strip().startswith('# SL order (LIMIT_TRIPLE defers SL to place_exits') and ln[4700].strip() == '))'
assert ln[4705].strip().startswith('self._om.insert_orders_atomic')
V.append(('orders/order_placer.py', '_persist_entry_orders()', fn.lineno, fn.end_lineno, '4677-4701',
          'comment L4677-L4679; "if result.sl_broker_order_id:" L4680-L4689; "if result.tgt_broker_order_id:" '
          'L4692-L4701, whose spec closes with "))" at L4701 (the first range, L4677-L4698, stopped three lines short)',
          'P2-S086 (SL and TGT specs :4680-4701)'))
fn, st, ln = stmt_span('orders/order_protocol_limit.py', 239, 'execute')
assert isinstance(st, ast.Return) and (st.lineno, st.end_lineno) == (239, 248)
V.append(('orders/order_protocol_limit.py', 'execute()', fn.lineno, fn.end_lineno, '239-248',
          'the return statement "return EntryResult(" L239 to ")" L248, with sl_/tgt_broker_order_id "" (L242-L243); '
          'the function ends at L248 (the first range, L240-L247, left out its first and last lines)',
          'P2-S008, P2-S038, P2-S042 (:239-248)'))
fn, st, ln = stmt_span('orders/order_protocol_co.py', 156, 'execute')
assert isinstance(st, ast.Return) and (st.lineno, st.end_lineno) == (156, 165)
V.append(('orders/order_protocol_co.py', 'execute()', fn.lineno, fn.end_lineno, '156-165',
          'the return statement "return EntryResult(" L156 to ")" L165, with sl_/tgt_broker_order_id "" (L159-L160); '
          'the function ends at L165 (the first range, L157-L165, left out its first line)',
          'P2-S008, P2-S030 (:156-165)'))
fn, st, ln = stmt_span('orders/order_protocol_co.py', 123, 'execute')
assert isinstance(st, ast.Assign) and (st.lineno, st.end_lineno) == (123, 133)
assert 'trigger_price=sl_price' in ln[130] and 'variety="co"' in ln[131]
V.append(('orders/order_protocol_co.py', 'execute()', fn.lineno, fn.end_lineno, '123-133',
          'the statement "co_placed = self._adapter.place_order(" L123 to ")" L133, with order_type="SL" (L128), '
          'trigger_price=sl_price (L131) and variety="co" (L132)', 'P2-S027 (:123-133), P2-S032 (:127-131)'))

norm = lambda s: re.sub(r'\s+', ' ', s)
d52 = [l for l in added if l.startswith('| Exact decision |')][0]
want = {
    'D-52 (diff)': (d52, ['`orders/order_placer.py` L1563 to L1731 and L4677 to L4701',
                          '`orders/order_protocol_limit.py` L239 to L248',
                          '`orders/order_protocol_co.py` L123 to L133 and L156 to L165']),
    'ledger Revision 1': (norm(open(LED1, encoding='utf-8').read()),
                          ['OP:1563-1731', 'OP:4677-4701', 'LIM:239-248', 'CO:156-165', 'CO:123-133']),
    'plan Revision 1': (norm(open(PLN1, encoding='utf-8').read()),
                        ['OP place L1563 to L1731', 'OP _persist_entry_orders L4677 to L4701',
                         'LIM execute L239 to L248', 'CO execute L123 to L133 and L156 to L165',
                         'CO execute L123 to L133']),
    'read-back Revision 1': (norm(open(RB1, encoding='utf-8').read()),
                             ['place(), L1563-L1731', '_persist_entry_orders(), L4677-L4701', 'execute(), L239-L248',
                              'execute(), L123-L133', 'and L156-L165']),
}
for k, (txt, pats) in want.items():
    for pt in pats:
        assert pt in txt, (k, pt)
for k in ('D-52 (diff)', 'ledger Revision 1', 'plan Revision 1'):
    txt = want[k][0]
    for old in ('4698', '240 to L247', '157 to L165', 'LIM:240-247', 'CO:157-165', 'L240-L247', 'L157-L165'):
        assert old not in txt, (k, old)
assert 'FH-38' in want['ledger Revision 1'][0] and want['ledger Revision 1'][0].count('38 rows') == 2
assert '38 L3 rows' in want['plan Revision 1'][0] and '37 L3 rows' not in want['plan Revision 1'][0]

tcr_a, tcr_d = ns[TCR]
dr_a, dr_d = ns[DR]
vt = []
for path, fname, f0, f1, rng, what, ev in V:
    import textwrap
    vt.append('  %s %s (the function spans L%d-L%d): L%s\n%s\n%s' % (
        path, fname, f0, f1, rng.replace('-', '-L'),
        textwrap.fill(what + '.', width=116, initial_indent='    ', subsequent_indent='    '),
        textwrap.fill('A10 evidence: ' + ev + '.', width=116, initial_indent='    ', subsequent_indent='    ')))
verif = '\n'.join(vt)
now = ist()

req = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A11 OPENING: PROPOSED REGISTER CHANGES, REVISION 1 (TOPIC COMPLETION REGISTER: A11 IN PROGRESS; DECISION REGISTER:
D-52), FOR CHATGPT'S REVIEW
Date: 11-Dec-2026, {now} IST
For: ChatGPT
Prepared by: Claude
Replaces: A11_OPENING_REGISTER_CHANGES_REVIEW_REQUEST_2026-12-11.txt and its diff (SHA-256 {OLD_DIFF_SHA[:12]}...),
which your review of 11-Dec-2026 did not pass.

0. YOUR FOUR POINTS AND WHAT CHANGED
Point 1 (FH-38 missing from the ledger): accepted. The ledger's Revision 1
  (A11_INHERITED_HANDOFF_LEDGER_REV1_2026-12-11.txt) now has row FH-38 in Table L3, marked CITED ONLY, with its code
  ranges, its A10 evidence and its parts (P1 cites all of it for questions A3 and B5; P3 cites CO L123-L133 for
  question C9). The L3 count is 38 rows in the summary; the size note says FH-36 to FH-38 are cited only and are not
  in the 3,000-line count. The part plan's Revision 1 (A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt)
  adds FH-38 in B6, D1, P1, P3 and annex 2, and its assembly instruction E3 now says 38 L3 rows (37 was the count
  before FH-38; E3 needs the final count). Both files are working files for review and are not kept in the repository
  (D-17); D-52's Evidence field names them as Revision 1. The first review request said Table L3 "goes from 37 to 38
  rows" before the ledger had been revised; that was wrong, and the revised ledger now carries the row.
Point 2 (FH-38 ranges): accepted. Attached is the exact read-back Rama confirmed
  (A11_OPENING_READBACK_FOR_RAMA_REV1_2026-12-11.txt; "CONFIRMED AS WRITTEN", 11-Dec-2026, {CONF} IST), and section 3
  below re-verifies every range at the baseline by statement boundaries. One identical set of ranges is now in D-52,
  the ledger, the plan and the read-back; a script checked all four, and none of them except the read-back's
  correction note still contains an old range.
Point 3 (the TCR said the opening commit was approved): accepted. The 128th-version entry and the A11 Status now
  record only what has happened: Rama's decisions D1 to D5, his confirmation at the read-back, and that the entry
  "was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit". They no
  longer say that he approved the commit.
Point 4 (D-52 Status): accepted. The Status now separates the two facts: "APPROVED: Rama's decisions of 11-Dec-2026
  (D1 to D5), which he confirmed at the read-back the same day. Their entry in this register was submitted for
  ChatGPT's review of its exact diff and for Rama's separate approval of its commit."
  One point for your consideration: Claude has not written "pending" in the registers. A register text that says the
  commit is pending would become untrue the moment the commit lands, because it can land only after your PASS and
  Rama's approval, and correcting it would need another commit. "Was submitted for ... review and ... approval" says
  the same thing now (nothing is claimed as approved) and stays true after the commit. The commit message ("Rama's
  one approval of this commit after ChatGPT's review of the exact diff") is written only at commit time, after his
  approval, as for the A10 opening commit ac94171.

1. WHAT IS SUBMITTED
Diff file: {DIFF_NAME}
  SHA-256 {diff_sha}
Base: algocore_system main {BASE[:7]} (confirmed as the remote main at {main_checked} IST). The changes are in the working
tree only: not staged, not committed. At commit time Claude will stage them and confirm that the staged diff is byte
for byte this one.
Resulting files (SHA-256):
  DECISION_REGISTER_2026-11-04.md            {f_sha[DR]}
  TOPIC_COMPLETION_REGISTER_2026-11-04.md    {f_sha[TCR]}
Supporting files (working files for review; not part of the diff, D-17), with their SHA-256:
  A11_INHERITED_HANDOFF_LEDGER_REV1_2026-12-11.txt
    {sha(LED1)}
  A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt
    {sha(PLN1)}
  A11_OPENING_READBACK_FOR_RAMA_REV1_2026-12-11.txt
    {sha(RB1)}

2. CHANGES
Topic Completion Register (hundred-and-twenty-eighth version; +{tcr_a} / -{tcr_d} lines)
  - Revision history: the 128th-version entry (A11 opened; D-52; read-back confirmed; A11 IN PROGRESS, the STUDY
    stage; submitted for your review of the exact diff and for Rama's separate approval of the commit).
  - New entry "A11 — Position management, protection and trade exits", with the fourteen fields in the order of
    the A10 opening entry (commit ac94171): Scope (the index's scope and nine paths, no script; coverage items 11
    and 12, for item 12 the position and exit side; prerequisites A08, A09 and A10, all CLOSED; the baseline; the
    index's boundary statements that name A11, entries A11, A10, A08 and A04; D-49 Q1; D-52's D1 to D3 in brief);
    Status IN PROGRESS since 2026-12-11 (wording as in point 3); STUDY, AUDIT and RECONCILED TOPIC RECORD not
    started, topic folder A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS (D-28) not yet created; Open issues:
    none yet for A11, with the 25 Open Issues Register entries whose Owner field names A11 and the 3 that mention A11
    in other fields staying under their topics, unchanged.
  - "Topics not yet opened": "A11 to A17, A20, A18 and A19" becomes "A12 to A17, A20, A18 and A19".
Decision Register (thirty-fourth version; +{dr_a} / -{dr_d} lines)
  - Revision history: the 34th-version entry.
  - D-52, with the nine fields of Document 10, section 5: Exact decision (D1) to (D5) as Rama decided, with his
    10:53 caution recorded under D4 (A10's STUDY, AUDIT and evidence are leads only; every fact is proved again from
    the baseline code; each checker re-verifies every reference taken from A10's records); Rationale; Evidence (the
    working files named with their Revision 1; not kept as files, D-17); Rama approval (his words of 11:06, 10:53
    and 09:43 IST quoted, and the read-back confirmation at {CONF} IST); Affected documents; Status (wording as in
    point 4).
  - Unchanged from the first submission: everything else in both registers' added text.

3. FH-38: THE DEFINITIVE RANGES, RE-VERIFIED AT THE BASELINE (for your separate review)
How: Python's ast module parsed each file at the legacy baseline {LEG_BASE[:7]} (read-only; nothing imported or run),
and each range was set to whole statements of the named function; the boundary lines were read.
{verif}
What FH-38 is: the entry-path code that touches the stop-loss and target legs, which A10 studied as entry-side work.
It is CITED ONLY: A11 points to it and does not study it again, A10 keeps the files, and no A10 record or finding
changes. Why it was added: Rama's caution of 10:53 IST (A10 ran at high effort). Claude parsed all 80 functions of
A10's six order files (order_placer.py 47, order_manager.py 16, full_entry_engine.py 4, order_protocol_co.py 4,
order_protocol_limit.py 7, entry_engine.py 2) and compared them with Table L3: no protective or exit function is
missing; FH-38 is the one addition. The generic order-manager helpers used by the exit code (insert_order L289-L337,
update_order_status L726-L752, update_trade_status L709-L716) are cited at A11's call sites only and are not rows.
Effect: Table L3 goes from 37 to 38 rows (ledger Revision 1). No study scope is added, and no other row, count,
finding, allocation or decision option changes.

4. THE MODEL AND EFFORT RECORDS STATED IN D-52 (Rationale; unchanged)
Rama said A01 to A09 used max and A10 high; D-52 quotes that as his words. The records say: A10 STUDY high (D-48);
A10 AUDIT high in rounds 1 to 3 and max in rounds 4 to 6 (D-50); A08 STUDY 5 of its 12 part-helper runs high (A08
STUDY 1.5); A08 AUDIT max (A08 AUDIT 1.5); A09 AUDIT max (A09 AUDIT 1.5; A09 record section 2); A09 RECONCILED TOPIC
RECORD written and checked at high (A09 record section 2); the A01 to A07 records and the A09 STUDY name no model.
D-52 states the A10, A08 STUDY, A09 and A01 to A07 facts as the read-back gave them; no earlier record changes.

5. COUNTS (unchanged; from the ledger's scripts on main {BASE[:7]}; the Open Issues Register scan re-run today)
  - 100 owner-row items (A01 9, A02 6, A03 17, A04 24, A05 12, A06 2, A07 none, A08 11, A09 9, A10 10) and 9 A10
    pointer items (A05 IN-07; A04 PR-10, PR-11, CG-02, CG-05, CG-07; A09 FL-27; A05 LF-13, LF-17): 109.
  - 54 records whose Owner text names A11 without an owner-row handoff: A01 2, A02 8, A03 17, A04 11, A05 3, A07 1,
    A08 4, A09 3, A10 5 (16 ISSUE or UNKNOWN, 38 MATCH). 6 AFR rows naming A11 in another field: A04 CL-10, OA-07;
    A05 CA-10, HA-03; A08 FC-16; A09 PD-03.
  - Open Issues Register (404 entries): Owner field names A11: 25. Other fields mention A11: 4, of which A09-10 is a
    false match ("A11" there is the item label of your guide of 07-Dec-2026, in its heading and Resolution), so the
    TCR lists 3: A10-34, A10-37 and A10-40.

6. VALIDATION
  - {vtail[0]}; {vtail[1]} (validate_algocore_workspace_2026-11-04.py on the changed tree).
  - Identifier scan of the diff and the three supporting files: 0 findings.
  - Lines removed: only the two revision-history lines and the "Topics not yet opened" line (3 in all).
  - git apply --check of the diff on a clean {BASE[:7]} worktree passes, and applying it reproduces the two file SHAs
    above.
  - Tables: the A11 entry has the fourteen fields of Document 10, section 3; D-52 has the nine fields of Document 10,
    section 5; every added table row has exactly two cells; backticks balance on every added line.
  - The new text contains none of "approval of this opening commit", "approved this opening", "Recorded on Rama's
    approval", "approval of this commit" or "pending" (the revision-history lines keep the earlier versions' own
    words, unchanged).
  - FH-38: the same ranges in D-52, the ledger, the plan and the read-back (script check); no old range in D-52, the
    ledger or the plan.
  - No other file, entry, topic, finding, classification, status or count changes. The Open Issues Register, the Audit
    Findings Register and the index are untouched.

7. REQUEST
Please return PASS or NOT PASS on this exact diff (SHA-256 {diff_sha[:12]}...), with FH-38 and the supporting
files. After a PASS, Claude asks Rama for his one explicit approval on a card, then stages, re-checks (staged diff =
this SHA-256), commits and pushes, and sends you the post-push report for PUSH VERIFIED. No helper starts before that.
Proposed commit message (then a blank line and the Co-Authored-By line only; no session link):
  A11 opened: Topic Completion Register (IN PROGRESS) and D-52

  Topic Completion Register: the A11 entry (IN PROGRESS, the STUDY stage),
  opened on ChatGPT's A11 investigation direction of 11-Dec-2026 after A10
  closed. Decision Register: D-52, Rama's decisions of 11-Dec-2026 on the
  protective and exit code in A10's files, the inherited items, the records
  that name A11, the A11 working method and the helpers' model and effort.
  Rama's one approval of this commit after ChatGPT's review of the exact
  diff. No other file changed.
"""
req_path = os.path.join(OUTD, REQ_NAME)
open(req_path, 'w', encoding='utf-8').write(req)
long = [(i + 1, len(l)) for i, l in enumerate(req.split('\n')) if len(l) > 118]
assert not long, long
scan2 = run(['python3', '-I', '-B', '/home/user/a11_fieldwork/tools/scan_identifiers.py', req_path], check=False)
assert scan2.returncode == 0 and 'FINDINGS 0' in scan2.stdout, scan2.stdout
print('DIFF', diff_sha)
print('TCR', f_sha[TCR], ns[TCR])
print('DR ', f_sha[DR], ns[DR])
print('VALIDATOR', vtail)
print('REQUEST', sha(req_path))
for f in (LED1, PLN1, RB1):
    print(os.path.basename(f), sha(f))
