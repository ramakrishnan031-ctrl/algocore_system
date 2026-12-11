#!/usr/bin/env python3
"""Build the A11 opening diff with Rama's read-back confirmation time, check it, and write the ChatGPT review request.
Usage: finalize_opening_package.py HH:MM   (the IST time of Rama's "CONFIRMED AS WRITTEN" on the read-back REV1)."""
import hashlib, os, re, subprocess, sys, datetime

conf = sys.argv[1]
assert re.fullmatch(r'[0-9]{2}:[0-9]{2}', conf), conf
W = '/home/user/a11_prep'
MAIN = '/home/user/algocore_system'
OUTD = '/home/user/a11_fieldwork/opening'
HERE = os.path.dirname(os.path.abspath(__file__))
REG = 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
TCR = REG + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md'
DR = REG + 'DECISION_REGISTER_2026-11-04.md'
BASE = '7b83e3792f8d7f12d3251370dd72c4420d2e4e89'
DIFF_NAME = 'A11_OPENING_REGISTER_CHANGES_DIFF_2026-12-11.txt'
REQ_NAME = 'A11_OPENING_REGISTER_CHANGES_REVIEW_REQUEST_2026-12-11.txt'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')


def run(cmd, cwd=None, check=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=env)
    if check and r.returncode != 0:
        sys.exit('FAIL: %s\n%s\n%s' % (' '.join(cmd), r.stdout, r.stderr))
    return r


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


# 1. remote main unchanged
run(['git', 'fetch', '-q', 'origin', 'main'], cwd=MAIN)
remote = run(['git', 'rev-parse', 'origin/main'], cwd=MAIN).stdout.strip()
assert remote == BASE, 'remote main moved: ' + remote
ist = lambda: datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).strftime('%H:%M')
main_checked = ist()

# 2. build
run(['python3', '-I', '-B', os.path.join(HERE, 'build_opening_diff.py'), conf])
diff = run(['git', 'diff'], cwd=W).stdout
assert 'PENDING' not in diff
diff_path = os.path.join(OUTD, DIFF_NAME)
open(diff_path, 'w', encoding='utf-8').write(diff)
diff_sha = sha(diff_path)
numstat = run(['git', 'diff', '--numstat'], cwd=W).stdout.split('\n')
ns = {}
for l in numstat:
    if l.strip():
        a, d, p = l.split('\t')
        ns[p] = (int(a), int(d))
staged = run(['git', 'diff', '--cached', '--name-only'], cwd=W).stdout.strip()
assert staged == '', 'something is staged: ' + staged
changed = sorted(ns)
assert changed == sorted([TCR, DR]), changed
f_sha = {p: sha(os.path.join(W, p)) for p in changed}

# 3. validator
val = run(['python3', '-I', '-B', REG.replace('04_PROJECT_REGISTERS/', '') +
           '02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py', '.'], cwd=W, check=False)
vtail = [l for l in val.stdout.split('\n') if l.startswith(('CHECKS RUN', 'RESULT'))]
assert val.returncode == 0 and 'RESULT: PASS (0 failed)' in vtail, val.stdout[-2000:]

# 4. identifier scan of the diff file
scan = run(['python3', '-I', '-B', '/home/user/a11_fieldwork/tools/scan_identifiers.py', diff_path], check=False)
assert scan.returncode == 0 and 'FINDINGS 0' in scan.stdout, scan.stdout

# 5. apply check on a clean worktree at the base
tmp = '/tmp/a11_applycheck'
run(['git', 'worktree', 'remove', '--force', tmp], cwd=MAIN, check=False)
run(['git', 'worktree', 'add', '-q', '--detach', tmp, BASE], cwd=MAIN)
run(['git', 'apply', '--check', diff_path], cwd=tmp)
run(['git', 'apply', diff_path], cwd=tmp)
for p in changed:
    assert sha(os.path.join(tmp, p)) == f_sha[p], 'apply mismatch ' + p
run(['git', 'worktree', 'remove', '--force', tmp], cwd=MAIN)

# 6. structure checks on added lines
added = [l[1:] for l in diff.split('\n') if l.startswith('+') and not l.startswith('+++')]
removed = [l[1:] for l in diff.split('\n') if l.startswith('-') and not l.startswith('---')]
rows = [l for l in added if l.startswith('| ') and not l.startswith(('| Field |',))]
bad = [l[:60] for l in rows if not re.fullmatch(r'\| [^|]+ \| [^|]+ \|', l)]
assert not bad, bad
tick_bad = [l[:60] for l in added if l.count('`') % 2]
assert not tick_bad, tick_bad
n_tcr = sum(1 for l in rows if l.split(' | ')[0][2:] in ('Topic ID', 'Topic name', 'Scope', 'Phase', 'STUDY', 'AUDIT',
            'RECONCILED TOPIC RECORD', 'Issues raised with Rama', 'Open issues', 'Reviewer', 'Approval',
            'Publication reference', 'Closure date'))
n_dr = sum(1 for l in rows if l.split(' | ')[0][2:] in ('Decision ID', 'Date', 'Subject', 'Exact decision', 'Rationale',
           'Evidence', 'Rama approval', 'Affected documents'))
n_status = sum(1 for l in rows if l.startswith('| Status |'))
assert (n_tcr, n_dr, n_status) == (13, 8, 2), (n_tcr, n_dr, n_status)
assert len(removed) == 3, removed

tcr_a, tcr_d = ns[TCR]
dr_a, dr_d = ns[DR]
now = ist()

req = f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A11 OPENING: PROPOSED REGISTER CHANGES (TOPIC COMPLETION REGISTER: A11 IN PROGRESS; DECISION REGISTER: D-52),
FOR CHATGPT'S REVIEW
Date: 11-Dec-2026, {now} IST
For: ChatGPT
Prepared by: Claude

1. WHAT IS SUBMITTED
Diff file: {DIFF_NAME}
  SHA-256 {diff_sha}
Base: algocore_system main {BASE[:7]} (confirmed as the remote main at {main_checked} IST). The changes are in the working
tree only: not staged, not committed. At commit time Claude will stage them and confirm that the staged diff is byte
for byte this one.
Basis: your A11 investigation direction (11-Dec-2026); your review of the opening package (a PASS for Rama's decision
stage, not an approval of fieldwork or of any commit); Rama's answer in the Claude chat (11:06 IST): "Select Option
A — all five decisions as recommended." (D1 (a), D2 (a), D3 (a), D4 (a), D5 (1)); his point of 10:53 IST on A10's
depth; and his confirmation of the read-back, Revision 1 ("CONFIRMED AS WRITTEN", 11-Dec-2026, {conf} IST). The
confirmation time was written only after that reply.
Resulting files (SHA-256):
  DECISION_REGISTER_2026-11-04.md            {f_sha[DR]}
  TOPIC_COMPLETION_REGISTER_2026-11-04.md    {f_sha[TCR]}

2. CHANGES
Topic Completion Register (hundred-and-twenty-eighth version; +{tcr_a} / -{tcr_d} lines)
  - Revision history: the 128th-version entry (A11 opened, D-52, A11 IN PROGRESS, the STUDY stage).
  - New entry "A11 — Position management, protection and trade exits", with the fourteen fields in the order of the
    A10 opening entry (commit ac94171):
    Scope: the index's scope and nine paths, no script (A15 and A19 scripts citable); coverage items 11 and 12 (for
      item 12, the position and exit side); prerequisites A08, A09 and A10, all CLOSED; the baseline (D-21); the
      index's boundary statements that name A11 (entries A11, A10, A08 and A04); D-49 Q1; D-52's D1 to D3 in brief.
    Status: IN PROGRESS since 2026-12-11, the STUDY stage, read-only helper pairs, wip/a11-fieldwork (D-52).
    STUDY, AUDIT, RECONCILED TOPIC RECORD: not started; topic folder
      A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS (D-28), not yet created.
    Open issues: none yet for A11; the 25 Open Issues Register entries whose Owner field names A11 and the 3 that
      mention A11 in other fields stay under their topics, unchanged.
  - "Topics not yet opened": "A11 to A17, A20, A18 and A19" becomes "A12 to A17, A20, A18 and A19".
Decision Register (thirty-fourth version; +{dr_a} / -{dr_d} lines)
  - Revision history: the 34th-version entry.
  - D-52, with the nine fields of Document 10, section 5: Exact decision (D1) to (D5) as Rama decided, with his
    10:53 caution recorded under D4 (A10's STUDY, AUDIT and evidence are leads only; every fact is proved again from
    the baseline code; each checker re-verifies every reference taken from A10's records); Rationale; Evidence (not
    kept as files, D-17); Rama approval (his words of 11:06, 10:53 and 09:43 IST quoted, and the read-back
    confirmation); Affected documents; Status APPROVED, recorded on his approval of this commit after your review.

3. FH-38: ONE ADDITION TO TABLE L3 OF THE OPENING LEDGER (for your separate review, as you asked)
Why: Rama's caution of 10:53 IST (A10 ran at high effort). Claude parsed all 80 functions of A10's six order files at
the baseline (order_placer.py 47, order_manager.py 16, full_entry_engine.py 4, order_protocol_co.py 4,
order_protocol_limit.py 7, entry_engine.py 2) and compared them with Table L3. Result: no protective or exit
function is missing from L3. The check found entry-path code that touches the stop-loss and target legs, which A10
studied as entry-side work. It becomes one row, FH-38, CITED ONLY (A11 points to it and does not study it again):
  orders/order_placer.py place() L1563-L1731: the SL and TGT legs are registered in the fill map and with the order
    monitor only when the entry engine returns their broker ids (A10 evidence P2-S060).
  orders/order_placer.py _persist_entry_orders() L4677-L4701: the SL and TGT order rows ("normally empty here; kept
    for safety").
  orders/order_protocol_limit.py execute() L239-L248 and orders/order_protocol_co.py execute() L156-L165: the entry
    result returns empty SL and TGT ids (deferred to place_exits).
  orders/order_protocol_co.py execute() L123-L133: the cover order's built-in stop-loss bracket (trigger_price =
    sl_price; A10 evidence P2-S027, P2-S032).
Parts that cite it: P1 (questions A3 and B5) and P3 (question C9: the cover-order stop-loss that the smart target
manager modifies).
Effect: Table L3 goes from 37 to 38 rows. No study scope is added, and no other row, count, finding, allocation or
decision option changes. The generic order-manager helpers used by the exit code (insert_order L289-L337,
update_order_status L726-L752, update_trade_status L709-L716) are cited at A11's call sites only and are not rows.
In the diff: D-52 (D1) names FH-38 with its line ranges; the TCR Scope names the cited branches without line numbers.
Line ranges: re-read by Claude at the baseline; the read-back's first version had three short ranges (L4677-L4698,
L240-L247, L157-L165), corrected in its Revision 1, which Rama confirmed.

4. THE MODEL AND EFFORT RECORDS STATED IN D-52 (Rationale)
Rama said A01 to A09 used max and A10 high. The records say: A10 STUDY high (D-48); A10 AUDIT high in rounds 1 to 3
and max in rounds 4 to 6 (D-50), so your summary "A10 AUDIT: Max" holds for rounds 4 to 6 only; A08 STUDY 5 of its 12
part-helper runs high (A08 STUDY 1.5: the P07, P01 and P06 writers and the P04 and P05 checkers); A08 AUDIT max (A08
AUDIT 1.5); A09 AUDIT max (A09 AUDIT 1.5; A09 record section 2); A09 RECONCILED TOPIC RECORD written and checked at
high (A09 record section 2); the A01 to A07 records and the A09 STUDY name no model. D-52 quotes Rama's words and
states the A10, A08 STUDY, A09 and A01 to A07 facts as the read-back gave them; no earlier record changes.

5. COUNTS (from the ledger's scripts on main {BASE[:7]}; the Open Issues Register scan re-run today)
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
  - Identifier scan of the diff file (e-mail, IP, client-style ID, absolute path, fingerprint, secret assignment,
    long token): 0 findings.
  - Lines removed: only the two revision-history lines and the "Topics not yet opened" line (3 in all).
  - git apply --check of the diff on a clean {BASE[:7]} worktree passes, and applying it reproduces the two file SHAs
    above.
  - Tables: the A11 entry has the fourteen fields of Document 10, section 3; D-52 has the nine fields of Document 10,
    section 5; every added table row has exactly two cells; backticks balance on every added line.
  - No other file, entry, topic, finding, classification, status or count changes. The Open Issues Register, the Audit
    Findings Register and the index are untouched.

7. REQUEST
Please return PASS or NOT PASS on this exact diff (SHA-256 {diff_sha[:12]}...), with FH-38 reviewed on its own.
After a PASS, Claude asks Rama for his one explicit approval on a card, then stages, re-checks (staged diff = this
SHA-256), commits and pushes, and sends you the post-push report for PUSH VERIFIED. No helper starts before that.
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
long = [i + 1 for i, l in enumerate(req.split('\n')) if len(l) > 118]
assert not long, long
scan2 = run(['python3', '-I', '-B', '/home/user/a11_fieldwork/tools/scan_identifiers.py', req_path], check=False)
assert scan2.returncode == 0 and 'FINDINGS 0' in scan2.stdout, scan2.stdout
print('DIFF', diff_sha)
print('TCR', f_sha[TCR], ns[TCR])
print('DR ', f_sha[DR], ns[DR])
print('VALIDATOR', vtail)
print('REQUEST', sha(req_path))
