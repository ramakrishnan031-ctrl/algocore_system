"""Step 9 reconciliation checks for A09 (working file; never committed, D-17). Reads committed files only."""
import re, sys, collections, os
ROOT = sys.argv[1]
T = ROOT + '/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
A9 = T + 'A09_ENTRY_PRICE_RR_SIZING_RISK_AND_CAPITAL_ALLOCATION/'
R = ROOT + '/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
aud = open(A9 + 'A09_AUDIT_2026-12-06.md').read()
afr = open(R + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md').read()
oir = open(R + 'OPEN_ISSUES_REGISTER_2026-11-05.md').read()
tcr = open(R + 'TOPIC_COMPLETION_REGISTER_2026-11-04.md').read()
out = []; disc = []
def P(s=''): out.append(s)

# C1 AUDIT records
recs = {}
for m in re.finditer(r'^##### ([A-Z]{2}-\d\d) — (.*?)(?=^##### |^### |^## )', aud, re.S | re.M):
    rid = m.group(1); body = m.group(0)
    rc = re.search(r'^- \*\*Result and classification:\*\*\s*(.*)$', body, re.M)
    first = rc.group(1) if rc else ''
    if re.match(r'(Pointer|Records point|Records observation)', m.group(2)) or 'not counted' in m.group(2)[:40].lower():
        kind = 'NOT COUNTED'
    elif first.startswith('UNKNOWN') or m.group(2).startswith('UNKNOWN'):
        kind = 'UNKNOWN'
    elif first.startswith('ISSUE'):
        kind = 'ISSUE'
    elif first.startswith('UNKNOWN') or 'UNKNOWN / NOT ESTABLISHED' in first[:40]:
        kind = 'UNKNOWN'
    else:
        kind = 'OTHER:' + first[:40]
    recs[rid] = kind
# MATCH records: rows of n.4 tables "| XX-NN |" within "### n.4" sections
match = set()
for m in re.finditer(r'^### \d+\.4 Match records(.*?)(?=^### )', aud, re.S | re.M):
    for r in re.findall(r'^\| (?:\*\*)?([A-Z]{2}-\d\d)', m.group(1), re.M):
        match.add(r)
cnt = collections.Counter(recs.values())
P('C1. AUDIT result records (record blocks of sections 5.3 to 11.3 and the match tables of sections 5.4 to 11.4)')
P('  record blocks: %d; by result: %s; MATCH rows in n.4 tables: %d; total IDs: %d' % (len(recs), dict(cnt), len(match), len(recs) + len(match)))
others = [k for k, v in recs.items() if v.startswith('OTHER')]
if others: disc.append('C1: records with unrecognised result: %s' % others)
# AFR A09 rows
sec = afr[afr.index('\n## A09 '):]
rows = {}
for l in sec.split('\n'):
    mm = re.match(r'\| ([A-Z]{2}-\d\d) \|', l)
    if mm:
        c = l.rsplit(' | ', 3); rows[mm.group(1)] = (c[2], c[3].rstrip(' |'), c[1])
iss = {k for k, v in recs.items() if v == 'ISSUE'}; unk = {k for k, v in recs.items() if v == 'UNKNOWN'}
P('  Audit Findings Register A09 rows: %d (ISSUE status OPEN QUESTION: %d; UNKNOWN status: %d)' % (len(rows),
  sum(1 for v in rows.values() if v[1] == 'OPEN QUESTION'), sum(1 for v in rows.values() if v[1].startswith('UNKNOWN'))))
a = set(rows); b = iss | unk
P('  AUDIT ISSUE+UNKNOWN %d; in register not in AUDIT: %s; in AUDIT not in register: %s' % (len(b), sorted(a - b), sorted(b - a)))
if a != b: disc.append('C1: register/AUDIT ID mismatch')
bad = [k for k in iss if rows.get(k, ('', ''))[1] != 'OPEN QUESTION'] + [k for k in unk if not rows.get(k, ('', ''))[1].startswith('UNKNOWN')]
P('  status consistent with result: %s' % ('yes' if not bad else bad))
if bad: disc.append('C1: status inconsistent: %s' % bad)
ov = match & set(recs)
if ov: disc.append('C1: IDs both MATCH row and record block: %s' % sorted(ov))

# C2 ISSUE -> OIR
P(''); P('C2. ISSUE treatments and the Open Issues Register')
blocks = {m.group(1): m.group(0) for m in re.finditer(r'^### (A09-\d\d) — .*?(?=^### |\Z)', oir, re.S | re.M)}
P('  A09 Open Issues entries: %d (A09-01 to A09-%s)' % (len(blocks), max(blocks)[-2:]))
tre = collections.defaultdict(set); badt = []
for k in iss:
    m = re.search(r'A09 batch (\d), group ([A-Z]{2}-[A-Z]), T3: treatment OPEN \(Open Issues Register (A09-\d\d)\)', rows[k][0])
    if not m: badt.append(k); continue
    tre[m.group(3)].add(k)
P('  ISSUE rows with a parsable T3 treatment pointer: %d of %d; unparsable: %s' % (len(iss) - len(badt), len(iss), badt))
if badt: disc.append('C2: unparsable treatment cells %s' % badt)
P('  distinct treatment entries: %d (%s to %s)' % (len(tre), min(tre), max(tre)))
mism = []
for e, ids in sorted(tre.items()):
    q = re.search(r'\| Question or discrepancy \| (.*?) \|\n', blocks[e])
    named = set(re.findall(r'\b([A-Z]{2}-\d\d)\b', q.group(1))) & (iss | unk)
    if named != ids: mism.append((e, sorted(ids), sorted(named)))
P('  entries whose question names exactly the rows pointing to them: %d of %d%s' % (len(tre) - len(mism), len(tre), (' ; mismatches: %s' % mism) if mism else ''))
if mism: disc.append('C2: treatment entry/row mismatch %s' % mism)
# batch-1 entries back to records
P(''); P('C3. Batch-1 entries A09-01 to A09-36 back to their records')
tab = {m.group(1): m.group(2) for m in re.finditer(r'^\| (A09-\d\d) \| (.*?) \|', oir, re.M)}
miss = []
for e in ['A09-%02d' % i for i in range(1, 37)]:
    ids = set(re.findall(r'\b([A-Z]{2}-\d\d)\b', tab[e]))
    for i in ids:
        if i not in recs and i not in match: miss.append((e, i))
P('  table-row record references not found among the AUDIT IDs: %s' % (miss or 'none'))
if miss: disc.append('C3: %s' % miss)

# C4 contested readings
P(''); P('C4. The 15 contested KNOWN DEFECT readings and the batch-1 entries')
cont = ['PD-06', 'PD-11', 'PD-14', 'RE-02', 'RE-03', 'RE-04', 'RE-15', 'RE-28', 'FL-01', 'FL-03', 'FL-13', 'FL-15', 'LR-06', 'LR-17', 'GA-01']
kd = []
for c in cont:
    hits = [e for e in ['A09-%02d' % i for i in range(1, 37)] if re.search(r'\b' + c + r'\b', tab[e])]
    st = rows[c][1]
    kd.append((c, hits, st))
    P('  %s: batch-1 entries %s; register status %s' % (c, ', '.join(hits) or 'none', st))
    if not hits: disc.append('C4: contested %s has no batch-1 entry' % c)
P('  "KNOWN DEFECT" as a status anywhere in the A09 rows: %s' % ('none' if not any('KNOWN DEFECT' in v[1] for v in rows.values()) else 'FOUND'))

# C5 TCR
P(''); P('C5. Topic Completion Register entry A09')
e = tcr[tcr.index('| A09 |'):]; e = e[:e.index('\n\n')] if '\n\n' in e else e
P('  "Open issues | A09-01 to A09-66": %s; "IN PROGRESS": %s' % ('| Open issues | A09-01 to A09-66' in tcr, 'IN PROGRESS' in e[:4000]))

# C6 earlier-topic citations exist
P(''); P('C6. Earlier-topic records cited by the AUDIT (A01 to A08): each found as an ID in its topic\'s AUDIT')
cites = set(re.findall(r'\b(A0[1-8]) ([A-Z]{1,3}-\d{1,3}[a-z]?)\b', aud))
missing = []
for t, i in sorted(cites):
    fs = [f for f in os.listdir(T) if f.startswith(t + '_')]
    d = T + fs[0] + '/'
    au = [x for x in os.listdir(d) if '_AUDIT_' in x]
    txt = open(d + au[0]).read()
    if not re.search(r'(?<![A-Za-z0-9-])' + re.escape(i) + r'(?![0-9])', txt):
        missing.append(t + ' ' + i)
P('  distinct citations: %d; not found in the cited topic\'s AUDIT text: %d %s' % (len(cites), len(missing), missing[:40]))
open(sys.argv[2], 'w').write('\n'.join(out) + '\n\nDISCREPANCIES (raw):\n' + ('\n'.join(disc) if disc else 'none') + '\n')
print('\n'.join(out)); print('DISC', disc)
