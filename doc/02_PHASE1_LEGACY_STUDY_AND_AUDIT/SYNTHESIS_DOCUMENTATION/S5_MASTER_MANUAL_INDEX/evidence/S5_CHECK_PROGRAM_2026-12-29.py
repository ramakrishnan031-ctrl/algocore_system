"""S5 check program (2026-12-29). Read-only: it writes no file. It starts only Git, and only the reading commands
ls-tree, show, rev-parse, log and status, with optional locks switched off; it uses no network and no legacy source.
It is written apart from the program that built the index and reads everything again from Git.

Use:  python3 -I S5_CHECK_PROGRAM_2026-12-29.py <full clone of algocore_system> [<S5 folder>]
Without the second value the S5 folder is the one above this file's folder. The result goes to standard output.
All topic documents and registers are read at the source commit, not from the working files.
"""
import csv
import io
import posixpath
import re
import subprocess
import sys
from pathlib import Path

REPO = sys.argv[1]
S5 = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent
SRC = 'b77d20ed50d1c7a1601e44596c61ca2ad8840467'
P1 = 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT'
TOP = P1 + '/TOPIC_WISE_DOCUMENTATION/'
HERE = P1 + '/SYNTHESIS_DOCUMENTATION/S5_MASTER_MANUAL_INDEX'
REG = 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
T19 = [f'A{n:02d}' for n in range(1, 21) if n != 18]
A06 = TOP + 'A06_SIGNAL_INTAKE_AND_WEBHOOK_LIFECYCLE/A06_RECONCILED_TOPIC_RECORD_2026-11-20.md'
NOTE = '2ca17e1317bb6adc585e3fc0061dd3aa3d9009c4'
NOMARK = {'A19_INVENTORY_PROGRAM_2026-12-27.txt', 'A19_MANIFEST_TWELVE_AREAS_2026-12-27.md'}
WORDS = dict(zip('six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen'.split(), range(6, 17)))
SKIP = 'SKIPPED BY RAMA — SKIPPED / NOT EXAMINED (D-79)'
KIND = {'RECONCILED_TOPIC_RECORD': 'RECONCILED TOPIC RECORD', 'STUDY': 'STUDY', 'AUDIT': 'AUDIT'}
MON = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def git(*a):
    return subprocess.run(['git', '--no-optional-locks', '-C', REPO, *a], capture_output=True, check=True).stdout.decode()


def tree(c, *where):
    return {ln.split('\t')[1]: ln.split()[2] for ln in git('ls-tree', '-r', c, *where).splitlines()}


def fields(t):
    return dict(re.findall(r'^\| ([^|]+?) \| (.*) \|$', t, re.M))


def parts(t, pat):
    m = list(re.finditer(pat, t, re.M))
    return {x[1]: (x[2], t[x.end():(m[i + 1].start() if i + 1 < len(m) else len(t))]) for i, x in enumerate(m)}


def ind(d):
    return f'{d[8:]}-{MON[int(d[5:7]) - 1]}-{d[:4]}'


STATE = (git('rev-parse', 'HEAD'), git('status', '--porcelain'))
ALL = tree(SRC)
SRCF = {p: b for p, b in ALL.items() if p.startswith(TOP)}
DIRS = {posixpath.dirname(p) for p in ALL} | {posixpath.dirname(posixpath.dirname(p)) for p in ALL}
TXT = {p: git('show', f'{SRC}:{p}') for p in SRCF}
TCR = {k: (a, fields(b)) for k, (a, b) in parts(git('show', f'{SRC}:{REG}TOPIC_COMPLETION_REGISTER_2026-11-04.md'),
                                               r'^## (A\d\d) — (.*)$').items()}
DEC = {k: (a, fields(b)) for k, (a, b) in parts(git('show', f'{SRC}:{REG}DECISION_REGISTER_2026-11-04.md'),
                                               r'^## (D-\d+) — (.*)$').items()}
IDX = dict(re.findall(r'^### (A\d\d) — (.*)$', git('show', f'{SRC}:doc/01_PRE_PHASE/04_MASTER_SYSTEM_INVESTIGATION_INDEX/'
                                                  'MASTER_SYSTEM_INVESTIGATION_INDEX_2026-11-04.md'), re.M))
APC = {t: re.search(r'approved and published at commit `([0-9a-f]{40})`', TCR[t][1]['Publication reference'])[1] for t in T19}
APT = {t: tree(APC[t], TOP) for t in T19}
NOTET = tree(NOTE, TOP)
FOLDER = {t: next(p for p in SRCF if p.startswith(TOP + t + '_')).split('/')[3] for t in T19}
LATER = {t: git('log', '--format=%H', f'{APC[t]}..{SRC}', '--', TOP + FOLDER[t]).split() for t in T19}


def kind(p):
    n = p.split('/')
    if n[4] == 'evidence' and len(n) == 6:
        return 'EVIDENCE'
    m = re.fullmatch(r'A\d\d_(STUDY|AUDIT|RECONCILED_TOPIC_RECORD)_\d{4}-\d\d-\d\d\.md', n[4])
    return KIND[m[1]] if m and len(n) == 5 else 'UNEXPECTED'


def dec_of(t):
    return re.search(r'^Approved by Rama on \S+ \(Decision Register, (D-\d+)\)', TCR[t][1]['Approval'])[1]


def closed(t):
    return re.match(r'CLOSED, on (\d{4}-\d\d-\d\d)', TCR[t][1]['Status'])[1]


def status_line(p):
    m = re.search(r'^\*\*Status:\*\* (.*)$', '\n'.join(TXT[p].split('\n')[:15]), re.M)
    return m[1] if m else ''


# ---- facts of the repository (they do not depend on the S5 files) ----
def repo_checks():
    def folders():
        for t in T19:
            f = {p.split('/')[3] for p in SRCF if p.startswith(TOP + t + '_')}
            ks = [kind(p) for p in SRCF if p.startswith(TOP + t + '_')]
            if len(f) != 1 or any(ks.count(k) != 1 for k in KIND.values()) or 'UNEXPECTED' in ks or 'EVIDENCE' not in ks:
                return False
        return {p.split('/')[3][:3] for p in SRCF} == set(T19) and all(p.split('/')[-1].startswith(p.split('/')[3][:4]) for p in SRCF)

    def register():
        for t in T19:
            fl = TCR[t][1]
            ev = [p for p in SRCF if p.startswith(TOP + t) and kind(p) == 'EVIDENCE']
            docs = {kind(p): p for p in SRCF if p.startswith(TOP + t) and kind(p) != 'EVIDENCE'}
            if any(f'`{p.split("/")[-1]}`' not in fl[k] for k, p in docs.items()):
                return False
            named = set(re.findall(t + r'_[A-Z0-9_]+_\d{4}-\d\d-\d\d\.\w+', ' '.join(fl.values())))
            if not named <= {p.split('/')[-1] for p in SRCF}:
                return False
            m = re.search(r'the (\w+) evidence files', DEC[dec_of(t)][1]['Exact decision'])
            if WORDS[m[1]] != len(ev) or any(p.split('/')[-1] not in TXT[docs['RECONCILED TOPIC RECORD']] for p in ev):
                return False
        return True

    def titles():
        for t in T19:
            if not IDX[t] == TCR[t][0] == TCR[t][1]['Topic name']:
                return False
            for p in SRCF:
                if p.startswith(TOP + t) and kind(p) != 'EVIDENCE':
                    h = TXT[p].split('\n')[0]
                    want = f'# {t} — {kind(p)}: {IDX[t]}'
                    if h != want and not (t == 'A11' and h.lower() == f'# a11 reconciled topic record — {IDX[t]}'.lower()):
                        return False
        return True

    def status():
        for t in T19:
            d = dec_of(t)
            if DEC[d][1]['Decision ID'] != d or not DEC[d][0].startswith(f'Approval of the {t} topic package'):
                return False
            if not DEC[d][1]['Status'].startswith('APPROVED') or not TCR[t][1]['Closure date'].startswith(closed(t)):
                return False
            for p in SRCF:
                if p.startswith(TOP + t):
                    ok = status_line(p).startswith('APPROVED') and f'{d})' in status_line(p)
                    if ok == (p.split('/')[-1] in NOMARK):
                        return False
        return True

    def versions():
        for t in T19:
            for p, b in SRCF.items():
                if p.startswith(TOP + t) and (APT[t][p] == b) == (p == A06):
                    return False
            if LATER[t] != ([NOTE] if t == 'A06' else []):
                return False
            if {p for p in APT[t] if p.startswith(TOP + t)} != {p for p in SRCF if p.startswith(TOP + t)}:
                return False
        return True

    def a06():
        old = git('show', f'{NOTE}^:{A06}').split('\n')
        new = git('show', f'{NOTE}:{A06}').split('\n')
        ch = [(a, b) for a, b in zip(old, new) if a != b]
        return (tree(NOTE + '^', TOP)[A06] == APT['A06'][A06] and NOTET[A06] == SRCF[A06] and len(old) == len(new)
                and len(ch) == 2 and all(b.startswith(a) for a, b in ch)
                and git('show', '--name-only', '--format=', NOTE).split() == [A06]
                and "is added to A06's approved RECONCILED TOPIC RECORD" in DEC['D-75'][1]['Exact decision'])

    def a18():
        f = TCR['A18'][1]
        return (f['Status'].startswith('SKIPPED BY RAMA') and 'D-79' in f['Status'] and f['Closure date'].startswith('None')
                and all(f[k].startswith('None') for k in KIND.values()) and not any('/A18' in p for p in ALL)
                and TCR['A18'][0].startswith(IDX['A18']))
    return [('each of the 19 topic folders holds one STUDY, one AUDIT, one RECONCILED TOPIC RECORD and evidence files, and nothing else', folders),
            ('register and folders agree both ways: the three names; every file name in the register entry exists; the evidence count of the '
             'approval decision; every evidence file is named in its topic record', register),
            ('the title is the same in the Master System Investigation Index, the register and the first line of all 57 documents '
             '(A11 record: same words, other form)', titles),
            ('every topic is CLOSED in the register, with the same closure date in both fields; its approval decision exists and is APPROVED; '
             'every file carries APPROVED with that decision, except the two A19 files of note N-4', status),
            ('244 of the 245 files have the same Git blob ID as in the approval commit of their topic, no topic folder was changed later, '
             'and the one exception is the A06 record', versions),
            ('A06 record: before commit 2ca17e13 it equals the approved file; that commit changes this file only and adds words at the end of '
             'two lines; its result equals the current file; D-75 (R-2) decides the addition', a06),
            ('A18 is SKIPPED BY RAMA (D-79) in the register, without documents, and no A18 file exists in the repository', a18)]


# ---- the S5 files against these facts ----
def s5_checks(doc, table_csv, tail=False):
    rows = list(csv.DictReader(io.StringIO(table_csv)))
    sec2 = doc.split('\n## 2. ')[1].split('\n## 3. ')[0]
    sec3 = doc.split('\n## 3. ')[1].split('\n## 4. ')[0]
    lines = [[c.strip() for c in ln.strip('|').split(' | ')] for ln in sec2.splitlines() if re.match(r'\| A\d\d ', ln)]
    blocks = parts(sec3, r'^### (A\d\d) — (.*)$')
    link = r'\[([^\]]+)\]\(([^)]+)\)'

    def full(u):
        return posixpath.normpath(posixpath.join(HERE, u))

    def listing():
        return len(rows) == 245 and len({r['repository_path'] for r in rows}) == 245 and {r['repository_path'] for r in rows} == set(SRCF)

    def cells():
        for r in rows:
            t, p = r['topic_id'], r['repository_path']
            k, d = kind(p), dec_of(t)
            same = APT[t][p] == SRCF[p]
            want = {'topic_id': p.split('/')[3][:3], 'topic_title': IDX[t], 'topic_status': 'CLOSED ' + closed(t), 'kind': k,
                    'authority': {'RECONCILED TOPIC RECORD': 'AUTHORITATIVE', 'EVIDENCE': 'EVIDENCE'}.get(k, 'SUPPORTING'), 'repository_path': p,
                    'document_status': 'no mark in the file; approved with the package' if p.split('/')[-1] in NOMARK else 'APPROVED in the file',
                    'approval_decision': d, 'approval_date': DEC[d][1]['Date'], 'approval_commit': APC[t], 'blob_at_approval_commit': APT[t][p],
                    'blob_at_source_commit': SRCF[p], 'identity': 'IDENTICAL' if same else 'CHANGED UNDER D-75',
                    'later_decision': '' if same else 'D-75', 'later_commit': '' if same else NOTE, 'blob_at_later_commit': '' if same else NOTET[p]}
            if dict(r) != want:
                return False
        return True

    def table():
        if [c[0] for c in lines] != [f'A{n:02d}' for n in range(1, 21)]:
            return False
        for c in lines:
            t = c[0]
            if len(c) != 9:
                return False
            if t == 'A18':
                if c != ['A18', IDX['A18'], SKIP] + ['None'] * 5 + ['None: D-79 records the skip']:
                    return False
                continue
            d = dec_of(t)
            docs = {kind(p): p for p in SRCF if p.startswith(TOP + t) and kind(p) != 'EVIDENCE'}
            n = sum(1 for p in SRCF if p.startswith(TOP + t) and kind(p) == 'EVIDENCE')
            for k, x in zip(('RECONCILED TOPIC RECORD', 'STUDY', 'AUDIT'), c[4:7]):
                m = re.fullmatch(r'(\*\*AUTHORITATIVE:\*\* )?' + link, x)
                if not m or m[2] != f'`{docs[k].split("/")[-1]}`' or full(m[3]) != docs[k] or bool(m[1]) != (k == 'RECONCILED TOPIC RECORD'):
                    return False
            e = re.fullmatch(link, c[7])
            note = {'A06': ' (note N-1)', 'A11': ' (note N-3)', 'A19': ' (note N-4)'}.get(t, '')
            if (c[1] != IDX[t] + note or c[2] != 'CLOSED, ' + ind(closed(t)) or c[3] != 'APPROVED' or e[1] != f'{n} files'
                    or full(e[2]) != posixpath.dirname(docs['STUDY']) + '/evidence'
                    or c[8] != f'{d}, {ind(DEC[d][1]["Date"])}' + ('; note of 26-Dec-2026: D-75' if t == 'A06' else '')):
                return False
        return True

    def block():
        if list(blocks) != [f'A{n:02d}' for n in range(1, 21)] or any(blocks[t][0] != IDX[t] for t in blocks):
            return False
        if re.search(link, blocks['A18'][1]) or SKIP not in blocks['A18'][1]:
            return False
        for t in T19:
            ls = [ln for ln in blocks[t][1].splitlines() if ln.strip()]
            ps = {kind(p): p for p in SRCF if p.startswith(TOP + t) and kind(p) != 'EVIDENCE'}
            ev = sorted(p for p in SRCF if p.startswith(TOP + t) and kind(p) == 'EVIDENCE')
            d = posixpath.dirname(ps['STUDY']) + '/evidence/'
            want = [('- **AUTHORITATIVE** — RECONCILED TOPIC RECORD: ', ps['RECONCILED TOPIC RECORD']), ('- Supporting — STUDY: ', ps['STUDY']),
                    ('- Supporting — AUDIT: ', ps['AUDIT']), (f'- Evidence, {len(ev)} files in ', d)]
            if len(ls) != 4 + len(ev):
                return False
            for ln, (head, p) in zip(ls, want):
                m = re.fullmatch(re.escape(head) + link + ':?', ln)
                if not m or m[1] != f'`{p}`' or full(m[2]) != p.rstrip('/'):
                    return False
            for ln, p in zip(ls[4:], ev):
                m = re.fullmatch('  - ' + link, ln)
                if not m or m[1] != f'`{p.split("/")[-1]}`' or full(m[2]) != p:
                    return False
        return True

    def links():
        us = [m[2] for m in re.finditer(link, doc)]
        return len(us) == 340 and all((full(u) in ALL and not u.endswith('/')) or (full(u) in DIRS and u.endswith('/')) for u in us)

    def notes():
        return ('LEGACY_SYSTEM_MANUAL_INDEX' not in sec2 + sec3 and 'SYNTHESIS_DOCUMENTATION' not in sec2 + sec3
                and all(p.startswith(TOP) for p in (r['repository_path'] for r in rows)) and '19 approved topics, 57 topic documents and 188 evidence files' in doc
                and all(f'**N-{i}, ' in doc for i in range(1, 6)))

    def clean():
        t = doc + table_csv
        return not re.search(r'[\w.+-]+@[\w-]+\.\w|\b\d{1,3}(?:\.\d{1,3}){3}\b|/home/|/Users/|[A-Z]:[\\/]', t)
    return [('the file list has 245 rows and holds exactly the files of the topic folders: none missing, none extra', listing),
            ('all 16 columns of every row of the file list equal the values read again from Git and the registers', cells),
            ('the index table has A01 to A20 once each; titles, status, dates, file names, link targets, evidence counts and decisions are right; '
             'AUTHORITATIVE stands on the RECONCILED TOPIC RECORD only; A18 has no document', table),
            ('section 3 shows the full path of each document and evidence folder, with a link to it, and every evidence file; A18 has no link', block),
            ('all 340 links lead to an existing file or folder at the source commit', links),
            ('the older manual index, S1 to S4 and the registers are not listed as topic documents; the counts and the five notes are there', notes),
            ('no e-mail address, IP address or personal machine path in the index and the file list', clean)]


def run(checks):
    out = []
    for name, f in checks:
        try:
            out.append((name, bool(f())))
        except Exception as e:  # a damaged file must give FAIL, not a stop
            out.append((f'{name} [{type(e).__name__}]', False))
    return out


doc = (S5 / 'S5_MASTER_MANUAL_INDEX_2026-12-29.md').read_text(encoding='utf-8')
lst = (S5 / 'evidence/S5_FILE_LIST_2026-12-29.csv').read_text(encoding='utf-8')
print('PART A. AUTOMATED CHECKS')
print(f'Source commit read: {SRC}\n')
res = run(repo_checks()) + run(s5_checks(doc, lst))
R1 = 'A01_RECONCILED_TOPIC_RECORD_2026-11-06.md'
PLANT = [
    ('a file missing in the list', doc, re.sub(r'^A09,.*evidence.*\n', '', lst, count=1, flags=re.M)),
    ('a wrong blob ID in the list', doc, lst.replace(SRCF[A06], '0' * 40, 1)),
    ('the A06 change hidden as IDENTICAL', doc, lst.replace('CHANGED UNDER D-75', 'IDENTICAL')),
    ('a topic row missing in the table', re.sub(r'^\| A07 .*\n', '', doc, flags=re.M), lst),
    ('a topic row twice', re.sub(r'^(\| A07 .*\n)', r'\1\1', doc, flags=re.M), lst),
    ('A18 shown as CLOSED', doc.replace(f'| {SKIP} |', '| CLOSED, 27-Dec-2026 |'), lst),
    ('a wrong closure date', doc.replace('CLOSED, 11-Dec-2026', 'CLOSED, 10-Dec-2026'), lst),
    ('a wrong approval decision', doc.replace('| D-60, 21-Dec-2026 |', '| D-59, 21-Dec-2026 |'), lst),
    ('a STUDY marked as AUTHORITATIVE', doc.replace('| [`A03_STUDY', '| **AUTHORITATIVE:** [`A03_STUDY'), lst),
    ('a link to a file that does not exist', doc.replace(f'/{R1})', '/A01_RECONCILED_TOPIC_RECORD_2026-11-07.md)', 1), lst),
    ('a link to another topic', doc.replace('](../../TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/A14_AUDIT_2026-12-25.md)',
                                            '](../../TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/A14_STUDY_2026-12-24.md)', 1), lst),
    ('an evidence file missing in section 3', re.sub(r'^  - \[`A12_.*\n', '', doc, count=1, flags=re.M), lst)]
caught = [(n, not all(ok for _, ok in run(s5_checks(d, c))) and (d, c) != (doc, lst)) for n, d, c in PLANT]
res.append(('the repository is as before the run: same commit, no changed file', STATE == (git('rev-parse', 'HEAD'), git('status', '--porcelain'))))
for i, (n, ok) in enumerate(res, 1):
    print(f'{i:2d}. {"PASS" if ok else "FAIL"}  {n}')
print('\nPlanted errors (made in memory only; each must be found)')
for n, ok in caught:
    print(f'    {"FOUND " if ok else "MISSED"}  {n}')
good = sum(ok for _, ok in res)
print(f'\nRESULT OF PART A: {good} of {len(res)} checks PASS; {sum(ok for _, ok in caught)} of {len(caught)} planted errors found')
sys.exit(0 if good == len(res) and all(ok for _, ok in caught) else 1)
