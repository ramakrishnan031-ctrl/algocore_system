#!/usr/bin/env python3
"""Build the A11 inherited-handoff ledger (.txt) from the approved records at algocore_system main (read-only).
Inputs: extract.json (T1 owner rows, OIR scan), owners2.json (owner-text scan), related59.json, questions.py.
Output: path given as argv[1]."""
import json, re, sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from questions import Q
from afr_lookup import rows as AFR
from owner_lookup import owner as owner_of

TW = '/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/'
OUT = sys.argv[1]
d = json.load(open(os.path.join(HERE, 'extract.json')))
rel = [r for r in json.load(open(os.path.join(HERE, 'related59.json'))) if not re.match(r'^A\d\d$', r['id'])]

aud = {}
for f in glob.glob(TW + '*/*_AUDIT_*.md'):
    aud[os.path.basename(f)[:3]] = (os.path.basename(f), open(f, encoding='utf-8').read().split('\n'))
rtr = {}
for f in glob.glob(TW + '*/*_RECONCILED_TOPIC_RECORD_*.md'):
    rtr[os.path.basename(f)[:3]] = os.path.basename(f)

def recv_rows(topic, lines):
    """Keep only handoff rows whose receiving-topic column names A11."""
    keep = []
    t = aud[topic][1]
    for ln in lines:
        cells = [c.strip() for c in t[ln - 1].strip().strip('|').split('|')]
        col = cells[0] if re.match(r'^A\d\d', cells[0]) else (cells[1] if len(cells) > 1 else '')
        if re.search(r'\bA11\b', col):
            keep.append(ln)
    return keep

EXTRA_ROWS = {('A04', 'MO-05'): [4202], ('A04', 'MO-16'): [4202]}  # bullet-form handoff (A04 AUDIT L4202)

def short(s, n):
    s = ' '.join((s or '').split())
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'

def fact_block(no, topic, rid, title_hint=None, extra_src=''):
    o = owner_of(topic, rid)
    a = AFR.get((topic, rid))
    if a:
        cls, st, tr = a['cls'], a['status'], a['treat']
    else:
        cls, st, tr = 'MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)', 'n/a (MATCH)', 'n/a (MATCH)'
    title = (a['finding'] if a else (o['title'] if o else title_hint or ''))
    afile = aud[topic][0]
    if o and o['kind'] == 'record':
        aref = f"{afile} L{o['head']} (record), Owner L{o['line']}"
    elif o:
        aref = f"{afile} L{o['line']} (MATCH table row)"
    else:
        aref = f"{afile} (record not found by script)"
    own = o['owner'] if o and o.get('owner') else '(no Owner text found by script)'
    return title, own, cls, st, tr, aref, (f"AFR L{a['line']}" if a else 'not in AFR (MATCH)')

out = []
W = out.append

# ---------- L1 ----------
t1 = [x for x in d['T1'] if x.get('id')]
rtr_line = {}
for x in t1:
    rtr_line.setdefault(x['topic'], x['record_line'])
L1 = []
for n, x in enumerate(t1, 1):
    tp, rid = x['topic'], x['id']
    title, own, cls, st, tr, aref, afr = fact_block(n, tp, rid)
    rows = recv_rows(tp, x.get('handoff_rows', [])) + EXTRA_ROWS.get((tp, rid), [])
    part, q = Q[f'{tp}:{rid}']
    L1.append((n, tp, rid, title, own, cls, st, tr, aref, afr, rows, part, q))

# ---------- L2 ----------
L2keys = [('A05', 'IN-07', 'D-49'), ('A04', 'PR-10', 'D-49'), ('A04', 'PR-11', 'D-49'), ('A04', 'CG-02', 'D-49'),
          ('A04', 'CG-05', 'D-49'), ('A04', 'CG-07', 'D-49'), ('A09', 'FL-27', 'D-49'),
          ('A05', 'LF-13', 'A10 AUDIT pointer'), ('A05', 'LF-17', 'A10 AUDIT pointer')]
L2 = []
for n, (tp, rid, basis) in enumerate(L2keys, 1):
    title, own, cls, st, tr, aref, afr = fact_block(n, tp, rid)
    part, q = Q[f'{tp}:{rid}']
    L2.append((n, tp, rid, basis, title, own, cls, st, tr, aref, afr, part, q))

json.dump(dict(L1=[list(r) for r in L1], L2=[list(r) for r in L2]), open(os.path.join(HERE, 'ledger_data.json'), 'w'), indent=1, ensure_ascii=False)

def fmt_l1(r):
    n, tp, rid, title, own, cls, st, tr, aref, afr, rows, part, q = r
    rr = ', '.join(f'L{x}' for x in rows) if rows else 'none found'
    return (f"L1-{n:03d}  {tp} {rid} — {short(title, 170)}\n"
            f"   Original owner (AUDIT Owner text): {short(own, 230)}\n"
            f"   Classification: {short(cls, 150)}\n"
            f"   Status: {short(st, 150)}  |  Treatment: {short(tr, 120)}\n"
            f"   Sources: {tp} RTR ({rtr[tp]}) L{rtr_line[tp]} (A11 owner row); {aref}; {afr}; A11 handoff text in {tp} AUDIT {rr}\n"
            f"   A11 receiving-side question [{part}]: {q}\n")

def fmt_l2(r):
    n, tp, rid, basis, title, own, cls, st, tr, aref, afr, part, q = r
    return (f"L2-{n:02d}  {tp} {rid} ({basis}) — {short(title, 170)}\n"
            f"   Original owner (AUDIT Owner text): {short(own, 230)}\n"
            f"   Classification: {short(cls, 150)}\n"
            f"   Status: {short(st, 150)}  |  Treatment: {short(tr, 120)}\n"
            f"   Sources: {aref}; {afr}; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)\n"
            f"   A11 receiving-side question [{part}]: {q}\n")

open(os.path.join(HERE, 'ledger_L1.txt'), 'w').write('\n'.join(fmt_l1(r) for r in L1))
open(os.path.join(HERE, 'ledger_L2.txt'), 'w').write('\n'.join(fmt_l2(r) for r in L2))

# ---------- related records (owner text names A11; not on an A11 owner row) ----------
def fmt_rel(i, r):
    return (f"R-{i:02d}  {r['topic']} {r['id']} [{r['kind']} L{r['line']}; {('AFR L' + str(r['afr'])) if r['afr'] else 'not in AFR'}] "
            f"{short(r['cls'], 60)}{(' | ' + short(r['status'], 50)) if r['status'] else ''}\n"
            f"      {short(r['title'], 150)}\n      Owner text: {short(r['owner'], 220)}\n")
iss = [r for r in rel if r['afr']]
mat = [r for r in rel if not r['afr']]
open(os.path.join(HERE, 'ledger_related.txt'), 'w').write(
    f"(a) ISSUE or UNKNOWN records ({len(iss)})\n\n" + '\n'.join(fmt_rel(i, r) for i, r in enumerate(iss, 1)) +
    f"\n(b) MATCH records ({len(mat)})\n\n" + '\n'.join(fmt_rel(i, r) for i, r in enumerate(mat, len(iss) + 1)))

# parts summary
from collections import Counter
c = Counter()
for r in L1:
    for p in r[11].split(', '):
        c[p] += 1
for r in L2:
    for p in r[11].split(', '):
        c[p] += 1
print('L1', len(L1), 'L2', len(L2), 'related', len(rel), '(issue/unknown', len(iss), 'match', len(mat), ')')
print('allocation (items naming each part):', sorted(c.items()))
prim = Counter(r[11].split(', ')[0] for r in L1) + Counter(r[11].split(', ')[0] for r in L2)
print('primary part:', sorted(prim.items()))
