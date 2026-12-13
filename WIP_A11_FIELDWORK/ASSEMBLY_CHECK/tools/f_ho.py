"""Section F: EV-HO against ledger Revision 3 (counts, fields, ledger lines) and against the evidence files
(cited statements exist; labels; correction marks)."""
import sys, re
sys.path.insert(0, '/home/user/a11_fieldwork/ASSEMBLY_CHECK/tools')
from acparse import *
G = lines('inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt')
E = lines('ASSEMBLY/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md')
SECT = {'2': 'L1', '3': 'L2', '5': 'L4', '7': 'M1'}
led = {}; order = []; sec = None
rxid = re.compile(r'^(L1-\d{3}|L2-\d\d|R-\d\d|A\d\d-\d\d)\b')
i = 0
while i < len(G):
    m = re.match(r'^(\d+)\. ', G[i])
    if m and i > 0 and G[i - 1].startswith('====='): sec = m.group(1)
    m = rxid.match(G[i])
    if m and sec in SECT:
        j = i + 1
        while j < len(G) and G[j].startswith(' ') and G[j].strip(): j += 1
        if m.group(1) in led: print('DUPLICATE in ledger', m.group(1))
        led[m.group(1)] = (SECT[sec], i + 1, [G[i]] + G[i + 1:j]); order.append(m.group(1)); i = j; continue
    i += 1
ev = {}; esec = None; eorder = []
for k, l in enumerate(E):
    m = re.match(r'^## (\d+)\. ', l)
    if m: esec = m.group(1)
    m = re.match(r'^### (\S+)', l)
    if m:
        j = k + 1
        while j < len(E) and not E[j].startswith('### ') and not E[j].startswith('## '): j += 1
        ev.setdefault(m.group(1), []).append((esec, k + 1, E[k:j])); eorder.append(m.group(1))
from collections import Counter
print('ledger counts', Counter(v[0] for v in led.values()))
print('EV-HO entries per section', Counter(v[0][0] for v in ev.values()), '| entries appearing more than once:', [k for k, v in ev.items() if len(v) > 1])
missing = [k for k in order if k not in ev]; extra = [k for k in ev if k not in led]
print('ledger IDs missing from EV-HO:', missing); print('EV-HO IDs not in ledger sections 2, 3, 5, 7:', extra)
eo = [k for k in eorder if k in led]; print('ledger order kept:', eo == [k for k in order if k in ev])
bad = 0
for k in order:
    if k not in ev: continue
    s, l0, blk = ev[k][0]
    t = norm(' '.join(re.sub(r'^- ', '', x.strip()) for x in blk))
    hdr = norm(blk[0][4:])
    probs = []
    if hdr != norm(led[k][2][0]): probs.append('header')
    for x in led[k][2][1:]:
        for piece in x.split('  |  '):
            if norm(piece) not in t: probs.append('field: ' + norm(piece)[:80])
    m = re.search(r'Ledger: Revision 3 L(\d+)', t)
    if not m or int(m.group(1)) != led[k][1]: probs.append('ledger line %s vs %d' % (m.group(1) if m else None, led[k][1]))
    if probs: bad += 1; print('FIELD', k, 'EV-HO L%d' % l0, probs)
print('items with a field difference:', bad)
# statements
EVS = {}
for p in PARTS:
    for i2, l0, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk)
        ft = norm(' '.join(fin))
        lab = re.match(r'^- P\d-(?:S\d{3}|M\d\d) \[?([A-Z /;,]+?)\]?(?: \(|$| [A-Z][a-z]|: )', ft)
        EVS[i2] = (lab.group(1).strip() if lab else '?', any(x[0] == 'mark' for x in segs))
def expand(s):
    out = []
    for a, b in re.findall(r'(P\d-S\d{3})(?: to (?:P\d-)?S?(\d{3}))?', s):
        if b: out += ['%sS%03d' % (a[:3], n) for n in range(int(a[4:]), int(b) + 1)]
        else: out.append(a)
    return out + re.findall(r'P\d-M\d\d', s)
nid = 0; badref = []; markdiff = []; disp = Counter()
for k, v in ev.items():
    for s, l0, blk in v:
        t = '\n'.join(blk)
        for m in re.finditer(r'Statements holding the A11 side: ([^\n]*)', t):
            for id_ in expand(m.group(1)):
                nid += 1
                if id_ not in EVS: badref.append((k, id_))
        for m in re.finditer(r'A11-side disposition: ([^\n]*)', t):
            d = m.group(1); disp[d.split(' ')[0] + (' ' + d.split(' ')[1] if d.startswith(('stays', 'pointer')) else '')] += 1
            mm = re.search(r'cited statements corrected at check or at E4: ([^;.]*(?:\.\S[^;.]*)*)', d)
            listed = set(expand(mm.group(1))) if mm else set()
            # the part block for this disposition: the nearest preceding "Statements holding" line
            pre = t[:m.start()]
            sh = re.findall(r'Statements holding the A11 side: ([^\n]*)', pre)
            cited = set(expand(sh[-1])) if sh else set()
            should = set(x for x in cited if x in EVS and EVS[x][1])
            if listed != should: markdiff.append((k, l0, sorted(listed - should), sorted(should - listed)))
print('cited statement IDs', nid, '| not in the evidence files:', badref)
print('dispositions:', dict(disp))
print('dispositions whose "corrected at check or at E4" list differs from the cited statements with a marker:', len(markdiff))
for x in markdiff[:40]: print('  ', x)
a = [k for k in eorder if k in led]; b = [k for k in order if k in ev]
for n, (x, y) in enumerate(zip(a, b)):
    if x != y:
        print('first order difference at position', n, ': EV-HO', a[n:n+4], '| ledger', b[n:n+4]); break
print(len(a), len(b))
for typ in ('L1', 'L2', 'M1', 'L4'):
    a = [k for k in eorder if k in led and led[k][0] == typ]; b = [k for k in order if led[k][0] == typ and k in ev]
    print(typ, 'order within type kept:', a == b, len(a))
print('--- disposition tests')
for k, v in ev.items():
    for s, l0, blk in v:
        t = '\n'.join(blk)
        ds = re.findall(r'A11-side disposition: ([^\n]*)', t)
        if k in led:
            lt = ' '.join(x for x in led[k][2] if x.strip().startswith(('Classification:', 'Status:'))) if led[k][0] != 'M1' else led[k][2][0]
            unk = 'UNKNOWN' in lt
        else:
            unk = None
        for d in ds:
            kind = 'U' if d.startswith('stays UNKNOWN') else ('P' if d.startswith('pointer') else 'A')
            if (unk is True and kind != 'U') or (unk is False and kind == 'U') or (k not in led and kind != 'P') or (k in led and kind == 'P'):
                print('  KIND', k, 'L%d' % l0, 'ledger UNKNOWN' if unk else ('ledger not UNKNOWN' if unk is False else 'M2'), '->', d[:150])
        # labels
        for m in re.finditer(r'Statements holding the A11 side: ([^\n]*)\n(?:.*\n)*?\s*A11-side disposition: ([^\n]*)', t):
            ids = [x for x in expand(m.group(1)) if x in EVS]
            labs = set()
            for x in ids:
                for w in ('FACT', 'INTERPRETATION', 'UNKNOWN / NOT ESTABLISHED', 'OPEN QUESTION', 'TABLE'):
                    if w in EVS[x][0]: labs.add(w)
            mm = re.search(r'labels of the statements cited: ([^)]*)\)', m.group(2))
            if mm:
                got = set(x.strip() for x in mm.group(1).split(','))
                if got != labs: print('  LABELS', k, 'L%d' % l0, 'listed', sorted(got), 'from statements', sorted(labs))
print('--- label test 2: each listed label occurs in a cited statement; each leading label is listed')
FT = {}
for p in PARTS:
    for i2, l0, blk in blocks(lines(PARTS[p][2]), p):
        fin, segs = split_ev(blk); FT[i2] = norm(' '.join(fin))
nb = 0
for k, v in ev.items():
    for s, l0, blk in v:
        t = '\n'.join(blk)
        for m in re.finditer(r'Statements holding the A11 side: ([^\n]*)\n(?:.*\n)*?\s*A11-side disposition: ([^\n]*)', t):
            ids = [x for x in expand(m.group(1)) if x in FT]
            mm = re.search(r'labels of the statements cited: ([^)]*)\)', m.group(2))
            if not mm: continue
            got = set(x.strip() for x in mm.group(1).split(','))
            alltext = ' '.join(FT[x] for x in ids)
            lead = set()
            for x in ids:
                for w in ('FACT', 'INTERPRETATION', 'UNKNOWN / NOT ESTABLISHED', 'OPEN QUESTION', 'HISTORICAL'):
                    if w in EVS[x][0]: lead.add(w)
            p1 = [g for g in got if g not in alltext]
            p2 = [g for g in lead if g not in got]
            if p1 or p2: nb += 1; print('  ', k, 'L%d' % l0, 'listed but absent:', p1, '| leading label not listed:', p2)
print('label problems', nb)
print('--- cited statements equal the IDs of the part entry (final text only)')
EVL = {p: lines(PARTS[p][2]) for p in PARTS}
nd = 0; nt = 0
for k, v in ev.items():
    for s, l0, blk in v:
        t = '\n'.join(blk)
        for m in re.finditer(r'- P(\d): EV-P\d s\.[\d.]+ \(L(\d+)(?:, within (P\d-S\d{3}))?\)\. Statements holding the A11 side: ([^\n]*)', t):
            p, ln, within, cited = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
            L = EVL[p]; first = L[ln - 1]
            ind = len(first) - len(first.lstrip())
            seg = [first]
            j = ln
            while j < len(L):
                x = L[j]
                if x.startswith('#') or x.startswith('**') or (p != 1 and x.strip() and len(x) - len(x.lstrip()) <= ind and x.lstrip().startswith('- ')): break
                if p != 1 and x.strip() == '' and j + 1 < len(L) and L[j + 1].lstrip().startswith(('- ', '#')) and len(L[j + 1]) - len(L[j + 1].lstrip()) <= ind: break
                seg.append(x); j += 1
            keep = [x for x in seg if not re.match(r'^\s+(Check \(|Resolution \(|Draft wording|>)', x)]
            # drop everything after a Check/Resolution line inside the segment
            out = []
            for x in seg:
                if re.match(r'^\s+(Check \(|Resolution \(|Draft wording|>)', x): continue
                out.append(x)
            ids = list(dict.fromkeys(expand(norm(' '.join(out)))))
            got = list(dict.fromkeys(expand(cited)))
            if within: ids = [within] + [x for x in ids if x != within]
            nt += 1
            if set(ids) != set(got):
                nd += 1
                if nd <= 15: print('  ', k, 'EV-HO L%d' % l0, 'P%d L%d' % (p, ln), 'only in EV-HO:', sorted(set(got) - set(ids))[:8], '| only in part entry:', sorted(set(ids) - set(got))[:8])
print('part blocks tested', nt, 'with a difference', nd)
