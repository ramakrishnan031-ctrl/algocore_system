"""Section E.4: coverage matrix A (140 functions) and B (38 FH rows) of EV-INV against plan annex 1, the evidence files and the ledger."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
P = lines('inputs/A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt')
i0 = next(i for i, l in enumerate(P) if l.startswith('ANNEX 1'))
ABBR = {'orders/smart_tgt_manager.py': 'STM', 'orders/breakeven_manager.py': 'BEM', 'orders/sl_breach_monitor.py': 'SBM',
        'orders/structure_exit_manager.py': 'SEM', 'orders/tgt_retry_manager.py': 'TRM', 'orders/slippage_recorder.py': 'SR',
        'orders/shadow_tracker.py': 'ST', 'orders/cnc_gtt.py': 'CG', 'orders/cnc_gtt_monitor.py': 'CGM'}
funcs = []; cur = None; part = None; buf = ''
for l in P[i0 + 2:]:
    m = re.match(r'^(orders/\S+\.py) — (\d+) lines, (\d+) functions and methods — (P\d)', l)
    if m:
        cur = m.group(1); part = m.group(4); continue
    if l.startswith('====') or l.startswith('ANNEX 2'): break
    if cur and l.startswith('   '):
        for item in l.strip().rstrip(';').split('; '):
            item = item.strip().rstrip(';')
            if not item or item.startswith('class '): continue
            mm = re.match(r'^(\S+) L(\d+)-(\d+)$', item)
            if mm: funcs.append((ABBR[cur], mm.group(1), int(mm.group(2)), int(mm.group(3)), part))
            else: print('UNPARSED', repr(item))
E = lines('ASSEMBLY/evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md')
rows = []
for n, l in enumerate(E, 1):
    m = re.match(r'^\| (\d+) \| (\w+) \| `([^`]+)` \(L(\d+)-(\d+)\) \| (P\d) \| (.*?) \| (.*?) \|$', l)
    if m: rows.append((n, int(m.group(1)), m.group(2), m.group(3), int(m.group(4)), int(m.group(5)), m.group(6), m.group(7), m.group(8)))
print('annex functions', len(funcs), '| matrix A rows', len(rows))
EV = {}; SEC = {}
for p in PARTS:
    L = lines(PARTS[p][2]); cur_s = None; heads = []
    for k, l in enumerate(L, 1):
        mm = re.match(r'^#{2,4} (\d+(?:\.\d+)*)[. ]', l)
        if mm: cur_s = mm.group(1)
        heads.append(cur_s)
    for id_, l0, blk in blocks(L, p):
        fin, segs = split_ev(blk); EV[id_] = norm(' '.join(fin)); SEC[id_] = heads[l0 - 1]
def study_sec(id_):
    p = int(id_[1]); s = SEC[id_]
    if p <= 6:
        parts = s.split('.'); return str(p + 2) + ('.' + parts[1] if len(parts) > 1 else '')
    top = int(s.split('.')[0]); return str(top + 7)
def refs(text, ab):
    out = []
    for m in re.finditer(r'\b%s ((?:L\d+(?:-\d+)?(?:,? (?:and )?|/)?)+)' % ab, text):
        for a, b in re.findall(r'L(\d+)(?:-(\d+))?', m.group(1)):
            out.append((int(a), int(b or a)))
    return out
issues = 0; unverified = []
for k, (n, num, ab, name, a, b, part, st, ss) in enumerate(rows):
    f = funcs[k] if k < len(funcs) else None
    if not f or (f[0], f[1], f[2], f[3], f[4]) != (ab, name, a, b, part) or num != k + 1:
        issues += 1; print('ROW MISMATCH L%d' % n, (num, ab, name, a, b, part), f)
    ids = [x.strip() for x in st.split(',') if x.strip()]
    short = name.split('.')[-1]
    for id_ in ids:
        if id_ not in EV: issues += 1; print('L%d %s: %s not in evidence' % (n, name, id_)); continue
        t = EV[id_]
        ok = (name in t) or re.search(r'(?<![\w.])`?%s`?(?![\w])' % re.escape(short), t) is not None or any(x <= b and y >= a for x, y in refs(t, ab))
        if not ok: unverified.append((n, name, id_))
    secs = sorted(set(study_sec(i) for i in ids if i in EV), key=lambda s: [int(x) for x in s.split('.')])
    col = [x.strip() for x in ss.split(',')]
    if False: print('L%d %s STUDY sections: column %s, from statements %s' % (n, name, col, secs))
print('matrix A issues', issues, '| statement-function pairs not matched by name or abbreviated line:', len(unverified))
for u in unverified: print('  UNMATCHED L%d %s %s' % u)
