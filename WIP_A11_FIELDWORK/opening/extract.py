#!/usr/bin/env python3
"""A11 opening: extract every A11-directed handoff from the approved A01-A10 records and the registers.
Read-only on algocore_system (main). Writes JSON + TSV next to this script."""
import re, json, glob, os, sys
R = '/home/user/algocore_system/'
TW = R + 'doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
REG = R + 'doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/'
OUT = os.path.dirname(os.path.abspath(__file__))

def lines(p): return open(p, encoding='utf-8').read().split('\n')

# ---------- AFR ----------
afr_p = REG + 'AUDIT_FINDINGS_REGISTER_2026-11-06.md'
afr = lines(afr_p)
AFR = {}   # (topic,id) -> dict
AFR_ROWS = []  # all rows with topic
top = None
for i, l in enumerate(afr):
    m = re.match(r'^## (A\d\d) — ', l)
    if m: top = m.group(1); continue
    if top and l.startswith('| ') and not l.startswith(('| Finding ID', '|---')):
        c = [x.strip() for x in l.strip()[1:-1].split(' | ')]
        if len(c) == 15:
            d = dict(topic=top, id=c[0], component=c[1], area=c[2], finding=c[3], category=c[4], audit_record=c[5],
                     intended=c[6], path=c[7], actual=c[8], evidence=c[9], classification=c[10], severity=c[11],
                     raised=c[12], treatment=c[13], status=c[14], line=i + 1)
            AFR[(top, c[0])] = d
            AFR_ROWS.append(d)

# ---------- records: owner rows naming A11 ----------
recs = {}
for f in sorted(glob.glob(TW + '*/*_RECONCILED_TOPIC_RECORD_*.md')):
    recs[os.path.basename(f)[:3]] = f
T1 = []
for topic, f in recs.items():
    t = lines(f)
    rows = [(i, l) for i, l in enumerate(t) if re.match(r'^\|\s*A11\b', l)]
    # keep only rows inside section 15
    s15 = next(i for i, l in enumerate(t) if re.match(r'^## 15\.', l))
    e15 = next((i for i in range(s15 + 1, len(t)) if re.match(r'^## (1[6-9]|2\d)\.|^## Part', t[i])), len(t))
    rows = [(i, l) for i, l in rows if s15 < i < e15]
    if not rows:
        T1.append(dict(topic=topic, id=None, record=os.path.basename(f), record_line=None, note='no A11 owner row'))
        continue
    assert len(rows) == 1, (topic, rows)
    i, l = rows[0]
    cell = l.split('|')[2]
    # A10 form: "AS (AS-01, AS-09); AL (...)" ; others: "C11, C14; FC-05"
    inner = re.findall(r'\(([^)]*)\)', cell)
    ids = []
    if inner and topic in ('A09', 'A10'):
        for g in inner: ids += [x.strip() for x in g.split(',') if x.strip()]
    else:
        ids = [x.strip() for x in re.split(r'[,;]', cell) if x.strip()]
    for x in ids:
        T1.append(dict(topic=topic, id=x, record=os.path.basename(f), record_line=i + 1))

# ---------- AUDIT lookup for items not in AFR ----------
audits = {os.path.basename(f)[:3]: f for f in glob.glob(TW + '*/*_AUDIT_*.md')}
AUD = {k: lines(v) for k, v in audits.items()}
def audit_loc(topic, iid):
    t = AUD[topic]
    pat_head = re.compile(r'^#{3,6} ' + re.escape(iid) + r'\b')
    for i, l in enumerate(t):
        if pat_head.match(l): return ('record heading', i + 1, l[:300])
    pat_row = re.compile(r'^\|\s*' + re.escape(iid) + r'\s*\|')
    for i, l in enumerate(t):
        if pat_row.match(l): return ('table row', i + 1, l[:300])
    for i, l in enumerate(t):
        if re.search(r'\b' + re.escape(iid) + r'\b', l): return ('first mention', i + 1, l[:300])
    return (None, None, None)

for d in T1:
    if not d['id']: continue
    a = AFR.get((d['topic'], d['id']))
    d['in_afr'] = bool(a)
    if a:
        for k in ('classification', 'raised', 'treatment', 'status', 'finding', 'component'):
            d[k] = a[k]
        d['afr_line'] = a['line']
    kind, ln, txt = audit_loc(d['topic'], d['id'])
    d['audit'] = os.path.basename(audits[d['topic']]); d['audit_kind'] = kind; d['audit_line'] = ln; d['audit_text'] = txt

# ---------- handoff rows naming A11 in each AUDIT (per-part n.5 and consolidated) ----------
HROWS = []
for topic, t in AUD.items():
    cur = None
    for i, l in enumerate(t):
        if l.startswith('#'):
            cur = l if re.search(r'[Hh]andoff|Cross-topic ownership', l) else None
            continue
        if cur and l.startswith('|') and 'A11' in l and not l.startswith('|---'):
            HROWS.append(dict(topic=topic, line=i + 1, section=cur.strip('# ')[:80], text=l))
for d in T1:
    if not d['id']: continue
    d['handoff_rows'] = [h['line'] for h in HROWS if h['topic'] == d['topic'] and re.search(r'(?<![A-Za-z0-9-])' + re.escape(d['id']) + r'(?![0-9])', h['text'])]

# ---------- AFR rows (A01-A10) whose cells mention A11 ----------
AFR_A11 = []
for a in AFR_ROWS:
    cells = {k: v for k, v in a.items() if isinstance(v, str) and 'A11' in v}
    if cells:
        AFR_A11.append(dict(topic=a['topic'], id=a['id'], line=a['line'], cells=sorted(cells), classification=a['classification'], status=a['status']))

# ---------- OIR ----------
oir_p = REG + 'OPEN_ISSUES_REGISTER_2026-11-05.md'
oir = lines(oir_p)
OIR = []
cur = None
for i, l in enumerate(oir):
    m = re.match(r'^### (A\d\d-\d\d+) — (.*)', l)
    if m:
        cur = dict(id=m.group(1), title=m.group(2), line=i + 1, fields={}, flines={}); OIR.append(cur); continue
    if l.startswith('## '): cur = None; continue
    if cur and l.startswith('| ') and not l.startswith(('| Field', '|---')):
        c = l.strip()[1:-1].split(' | ', 1)
        if len(c) == 2:
            cur['fields'][c[0].strip()] = c[1].strip(); cur['flines'][c[0].strip()] = i + 1
OIR_OWNER = [o for o in OIR if 'A11' in o['fields'].get('Owner', '')]
OIR_OTHER = [o for o in OIR if o not in OIR_OWNER and (any('A11' in v for k, v in o['fields'].items()) or 'A11' in o['title'])]

json.dump(dict(T1=T1, HROWS=HROWS, AFR_A11=AFR_A11,
               OIR_OWNER=[dict(id=o['id'], title=o['title'], line=o['line'], owner=o['fields'].get('Owner'), status=o['fields'].get('Status'), topic=o['fields'].get('Topic')) for o in OIR_OWNER],
               OIR_OTHER=[dict(id=o['id'], title=o['title'], line=o['line'], fields=[k for k, v in o['fields'].items() if 'A11' in v], status=o['fields'].get('Status')) for o in OIR_OTHER],
               OIR_COUNT=len(OIR), AFR_COUNT=len(AFR_ROWS)),
          open(OUT + '/extract.json', 'w'), indent=1, ensure_ascii=False)
from collections import Counter
ids = [d for d in T1 if d['id']]
print('T1 items', len(ids), Counter(d['topic'] for d in ids))
print('T1 no row:', [d['topic'] for d in T1 if not d['id']])
print('not in AFR:', [(d['topic'], d['id'], d['audit_kind']) for d in ids if not d['in_afr']])
print('no handoff row match:', [(d['topic'], d['id']) for d in ids if not d['handoff_rows']])
print('AFR rows total', len(AFR_ROWS), 'mentioning A11', len(AFR_A11))
print('OIR entries', len(OIR), 'Owner names A11', len(OIR_OWNER), 'other fields', len(OIR_OTHER))
print('OIR owner:', [o['id'] for o in OIR_OWNER])
print('OIR other:', [o['id'] for o in OIR_OTHER])
