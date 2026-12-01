#!/usr/bin/env python3
"""A09 assembly - corrections helper: integrity checks after the corrections (working file, D-17).
Usage: python3 -I verify_integrity.py"""
import os, re, glob
from collections import Counter

A = '/home/claude/a09_fieldwork/ASSEMBLY'
EV = sorted(glob.glob(A + '/evidence/*.md'))
STUDY = A + '/A09_STUDY_2026-12-01.md'
FOREIGN = {  # earlier topics' own statement IDs quoted inside records (not A09 statements)
    'P02-S321': "A04's own statement",
    'P04-S212': "A03 P-09's owner cell",
}
DEF = re.compile(r'^(?:- )?\*\*((?:P0\d-S\d{3})|(?:INV-S\d\d))\*\*', re.M)
CIT = re.compile(r'\b(P0\d-S\d{3}|INV-S\d\d)\b')
RANGE = re.compile(r'\b(P0\d)-S(\d{3}) to (?:(P0\d)-)?S(\d{3})\b')

def read(p):
    return open(p, encoding='utf-8').read()

ok = True
defs = {}
print('== Per-file statement counts (defined IDs; gaps; duplicates)')
for p in EV:
    t = read(p)
    ids = DEF.findall(t)
    c = Counter(ids)
    dup = [k for k, v in c.items() if v > 1]
    by = {}
    for i in c:
        by.setdefault(i.split('-')[0] if i.startswith('P0') else 'INV', []).append(int(i.split('S')[-1]))
    for k, nums in sorted(by.items()):
        nums = sorted(nums)
        gaps = sorted(set(range(1, nums[-1] + 1)) - set(nums))
        print('  %-58s %s: %d statements, S%03d to S%03d, gaps %s, duplicates %s' % (
            os.path.basename(p), k, len(nums), nums[0], nums[-1], gaps or 'none', dup or 'none'))
        ok &= not gaps and not dup
    for i in c:
        defs[i] = os.path.basename(p)
parts = Counter(i.split('-')[0] for i in defs if i.startswith('P0'))
print('  part totals:', dict(sorted(parts.items())), 'sum', sum(parts.values()), '| INV', sum(1 for i in defs if i.startswith('INV')))

def check_citations(path, label):
    global ok
    t = read(path)
    cited = set(CIT.findall(t))
    for m in RANGE.finditer(t):
        p1, a, p2, b = m.group(1), int(m.group(2)), m.group(3) or m.group(1), int(m.group(4))
        if p1 == p2:
            cited.update('%s-S%03d' % (p1, n) for n in range(a, b + 1))
    bad = sorted(i for i in cited if i not in defs and i not in FOREIGN)
    foreign = sorted(i for i in cited if i in FOREIGN)
    print('  %-58s cited %d distinct; unresolved %s; foreign (records) %s' % (label, len(cited), bad or 'none', foreign or 'none'))
    ok &= not bad
    return cited

print('== Every statement ID cited resolves')
cs = check_citations(STUDY, 'STUDY')
for p in EV:
    check_citations(p, os.path.basename(p))
# foreign IDs only in their record context
for fid, ctx in FOREIGN.items():
    for p in EV + [STUDY]:
        for ln, l in enumerate(read(p).split('\n'), 1):
            if fid in l:
                good = ("A04's own statement P02-S321" in l) if fid == 'P02-S321' else ('A03 P-09' in l)
                print('  foreign %s at %s L%d: %s' % (fid, os.path.basename(p), ln, 'in record context' if good else 'CHECK CONTEXT'))
                ok &= good

print('== Every evidence statement cited in the STUDY body (outside 1.9 and 17.2)')
st = read(STUDY)
body = re.sub(r'### 1\.9 .*?(?=### 1\.10)', '', st, flags=re.S)
body = re.sub(r'### 17\.2 .*', '', body, flags=re.S)
cb = set(CIT.findall(body))
for m in RANGE.finditer(body):
    p1, a, p2, b = m.group(1), int(m.group(2)), m.group(3) or m.group(1), int(m.group(4))
    if p1 == p2:
        cb.update('%s-S%03d' % (p1, n) for n in range(a, b + 1))
missing = sorted(i for i in defs if i.startswith('P0') and i not in cb)
only15 = sorted(i for i in missing)
print('  part statements', sum(parts.values()), '; not cited in the body (outside 1.9 and 17.2):', missing or 'none')
new17 = ['P02-S196', 'P02-S197', 'P04-S144', 'P04-S145', 'P04-S146', 'P04-S147', 'P05-S096', 'P05-S097', 'P05-S098',
         'P05-S099', 'P05-S100', 'P05-S101', 'P06-S133', 'P06-S134', 'P06-S135', 'P06-S136', 'P07-S061']
for i in new17:
    secs = []
    cur = None
    for l in st.split('\n'):
        if l.startswith('#'):
            cur = l.split(' ')[1]
        if re.search(r'\b%s\b' % i, l):
            secs.append(cur)
    print('  %s cited in STUDY sections %s' % (i, sorted(set(secs))))
    ok &= bool(secs)

print('== Points, unknowns and questions defined once, without gaps')
for pre, n in (('A09-AP', 92), ('A09-U', 34), ('A09-Q', 14)):
    ids = re.findall(r'^\| (%s-\d\d) \|' % pre, st, re.M)
    c = Counter(ids)
    want = ['%s-%02d' % (pre, k) for k in range(1, n + 1)]
    good = sorted(c) == want and all(v == 1 for v in c.values())
    print('  %s: %d defined, expected %d, %s' % (pre, len(ids), n, 'OK' if good else 'MISMATCH'))
    ok &= good

print('== STUDY 13.2 / 13.3 against P07 Tables 3.1 / 3.2 (Primary and Check cells)')
p7 = read(A + '/evidence/A09_CONFIGURATION_AND_CROSS_TOPIC_ITEMS_2026-12-01.md')
def rows(t, a, b):
    seg = t.split(a, 1)[1].split(b, 1)[0]
    return [l for l in seg.split('\n') if l.startswith('| ') and not l.startswith('| Item') and not l.startswith('| Entry')]
s132 = rows(st, '### 13.2 The 76 owner-row items', '### 13.3'); s133 = rows(st, '### 13.3 The 22', '### 13.4')
t31 = rows(p7, '### 3.1 The 76 owner-row items', '### 3.2'); t32 = rows(p7, '### 3.2 The 22 Open Issues Register entries naming A09', '### 3.3')
def cells(l): return [c.strip() for c in l.strip('|').split('|')]
m1 = [(cells(a)[0], cells(a)[1], cells(a)[2]) == (cells(b)[0], cells(b)[2], cells(b)[4]) for a, b in zip(s132, t31)]
m2 = [(cells(a)[0], cells(a)[1], cells(a)[2], cells(a)[3]) == (cells(b)[0], cells(b)[1], cells(b)[2], cells(b)[4]) for a, b in zip(s133, t32)]
print('  13.2: %d rows, P07 3.1: %d rows, identical %d' % (len(s132), len(t31), sum(m1)))
print('  13.3: %d rows, P07 3.2: %d rows, identical %d' % (len(s133), len(t32), sum(m2)))
ok &= len(s132) == len(t31) == sum(m1) == 76 and len(s133) == len(t32) == sum(m2) == 22

print('== Labels and classifications in the STUDY')
for w in ('MATCH', 'ISSUE', 'KNOWN DEFECT'):
    hits = [(n, l) for n, l in enumerate(st.split('\n'), 1) if re.search(r'\b%s\b' % w, l)]
    print('  %s: %d line(s)' % (w, len(hits)))
    for n, l in hits:
        for m in re.finditer(r'\b%s\b' % w, l):
            print('     L%d: ...%s...' % (n, l[max(0, m.start() - 70):m.end() + 40]))

print('== References to check notes or check files that remain')
pat = re.compile(r"CHECK note|CHECK point|CHECK on S|CHECK precision|CHECK's (?:note|correction|line|wording)|its CHECK|their CHECK|"
                 r"P0\d CHECK|_CHECK\.md|CHECK section|\(CHECK,|check of P0\d-S|check's note|CHECK files|DRAFT and CHECK|CHECK governs")
for p in EV + [STUDY]:
    for n, l in enumerate(read(p).split('\n'), 1):
        for m in pat.finditer(l):
            print('  %s L%d: ...%s...' % (os.path.basename(p)[:40], n, l[max(0, m.start() - 50):m.end() + 40]))

print('ALL CHECKS', 'PASSED' if ok else 'FAILED')
