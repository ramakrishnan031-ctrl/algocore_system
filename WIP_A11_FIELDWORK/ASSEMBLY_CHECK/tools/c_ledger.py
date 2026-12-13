"""Section C: parse the ledger, test completeness against check verdicts and M items, and show each row's target state.
Usage: c_ledger.py complete | c_ledger.py rows <first> <last>   (1-based row numbers)"""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
LOG = lines('ASSEMBLY/A11_ASSEMBLY_LOG.md')
ROWS = []
for n, ln in enumerate(LOG, 1):
    if re.match(r'^\| C\d{3} \|', ln):
        c = [x.strip() for x in ln.strip().strip('|').split(' | ')]
        ROWS.append((n, c))
EV = {}
for p in PARTS:
    for id_, l0, blk in blocks(lines(PARTS[p][2]), p):
        EV[id_] = (p, l0, blk)
def ids_in(s):
    return re.findall(r'P\d-(?:S\d{3}|M\d{2})', s)
def expand(s):
    out = []
    for a, b in re.findall(r'(P\d-S\d{3})(?:\s*(?:to|-|–)\s*(?:P\d-)?S?(\d{3}))?', s):
        if b:
            pp = a[:3]; out += ['%sS%03d' % (pp, k) for k in range(int(a[4:]), int(b) + 1)]
        else:
            out.append(a)
    return out + re.findall(r'P\d-M\d{2}', s)
mode = sys.argv[1]
if mode == 'complete':
    print('rows', len(ROWS), 'ids', [r[1][0] for r in ROWS][:1], [r[1][0] for r in ROWS][-1:])
    nums = [int(r[1][0][1:]) for r in ROWS]
    print('sequence ok', nums == list(range(1, len(ROWS) + 1)))
    for p in PARTS:
        V = check_verdicts(p)
        corr = [i for i, v in V.items() if v[0].startswith('CORRECTED') or v[0].startswith('UPHELD')]
        cov = set()
        for n, c in ROWS:
            if 'P%d CHECK A' % p in c[1]:
                cov |= set(expand(c[2]))
        miss = [i for i in corr if i not in cov]
        extra = [i for i in cov if i not in V or not (V[i][0].startswith('CORRECTED') or V[i][0].startswith('UPHELD'))]
        verds = {}
        for i, v in V.items(): verds[v[0]] = verds.get(v[0], 0) + 1
        print('P%d verdicts %s; CORRECTED-type %d; without CHECK A row: %s; CHECK A rows on non-CORRECTED: %s' % (p, verds, len(corr), miss, sorted(extra)))
        ms = sorted(i for i in EV if i.startswith('P%d-M' % p))
        mcov = set()
        for n, c in ROWS:
            mcov |= set(re.findall(r'P\d-M\d{2}', c[2]))
        print('   M items', ms, 'without row:', [m for m in ms if m not in mcov])
    # changed statements without a ledger row
    allt = set()
    for n, c in ROWS: allt |= set(expand(c[2]))
    for p in PARTS:
        ch = []
        for id_, (pp, l0, blk) in EV.items():
            if pp != p: continue
            fin, segs = split_ev(blk)
            if any(s[0] in ('mark', 'dw', 'res') for s in segs) and id_ not in allt:
                ch.append(id_)
        print('P%d statements with marker/DW/Resolution but no ledger row: %s' % (p, sorted(ch)))
elif mode == 'rows':
    a, b = int(sys.argv[2]), int(sys.argv[3])
    for n, c in ROWS[a - 1:b]:
        print('=== %s (log L%d) | %s | %s | %s' % (c[0], n, c[1], c[2], c[3]))
        print('  WHAT:', c[4]); print('  STATUS:', c[5])
        for id_ in dict.fromkeys(expand(c[2])):
            if id_ not in EV: print('  !! %s not in evidence' % id_); continue
            p, l0, blk = EV[id_]
            fin, segs = split_ev(blk)
            mk = [norm(' '.join(s[1])) for s in segs if s[0] == 'mark']
            rs = [norm(' '.join(s[1]))[:260] for s in segs if s[0] == 'res']
            print('  %s %s L%d marks=%s' % (id_, EVSHORT[p], l0, mk))
            for r in rs: print('     RES:', r)
if mode == 'mech':
    # for each row: STATUS names EV-Pn s.X and IDs; test that the evidence section holding each ID is s.X,
    # and that a CHECK A source has a check marker, a CHECK B source an added-at-check marker, an R-source a marker or Resolution.
    HEAD = {}
    for p in PARTS:
        L = lines(PARTS[p][2]); cur = None; h = []
        for i, ln in enumerate(L, 1):
            m = re.match(r'^#{2,4} (\d+(?:\.\d+)*)[. ]', ln)
            if m: cur = m.group(1)
            h.append(cur)
        HEAD[p] = h
    RN = {'R2': 'Round 2 record', 'R4': 'Round 4 record', 'R6': 'Round 6 record', 'R8A': 'addendum', 'R8': 'Round 8 record', 'BCR': 'binding'}
    for n, c in ROWS:
        st = c[5]; probs = []
        secs = re.findall(r'EV-P(\d) s\.(\d+(?:\.\d+)*)', st)
        tids = list(dict.fromkeys(expand(c[2])))
        for id_ in tids:
            if id_ not in EV: probs.append('%s not in EV' % id_); continue
            p, l0, blk = EV[id_]
            hs = HEAD[p][l0 - 1]
            if secs and not any(int(a) == p and (hs == b or (hs or '').startswith(b + '.')) for a, b in secs):
                probs.append('%s in s.%s, status says %s' % (id_, hs, secs))
            fin, segs = split_ev(blk)
            mk = ' '.join(norm(' '.join(s[1])) for s in segs if s[0] == 'mark')
            rs = ' '.join(norm(' '.join(s[1])) for s in segs if s[0] == 'res')
            if re.search(r'P\d CHECK A', c[1]) and '-S' in id_ and 'corrected at check: P%d CHECK A, %s' % (p, id_) not in mk:
                probs.append('%s no CHECK A marker' % id_)
            if re.search(r'P\d CHECK B', c[1]) and '-M' in id_ and 'added at check' not in mk:
                probs.append('%s no added-at-check marker' % id_)
            for key in ('R2', 'R4', 'R6', 'R8A', 'R8', 'BCR'):
                if re.search(r'\b%s\b' % key, c[1]):
                    if key == 'R8' and re.search(r'\bR8 s', c[1]) is None: continue
                    name = RN[key]
                    if key == 'R8A': ok = 'addendum' in mk.lower() or 'addendum' in rs.lower()
                    elif key == 'BCR': ok = 'binding' in mk.lower()
                    else: ok = name in mk or name in rs
                    if not ok: probs.append('%s: %s neither in marker nor in Resolution' % (id_, key))
        if c[5].startswith('DONE') is False: probs.append('status not DONE')
        if probs: print(c[0], '|', c[1], '|', c[2], '|', '; '.join(probs))
    print('rows tested', len(ROWS))
